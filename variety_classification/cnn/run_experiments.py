"""Train the variety CNN on held-out field rows, for one choice of input bands."""
from __future__ import annotations

import argparse
import copy
import json
import os
import sys
import time
from dataclasses import asdict, dataclass, replace
from pathlib import Path

# Needed by cuBLAS for deterministic matrix products; must be set before CUDA starts.
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import torch  # noqa: E402
import torch.nn.functional as F  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in (ROOT, HERE.parent / "logistic_regression", HERE):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
from helpers.backbones import BACKBONES, DEFAULT_BACKBONE, masked_norms  # noqa: E402
from helpers.cnn_common import PIXEL_NORM, augment, normalize_pixels, pad_to_canvas  # noqa: E402
from helpers.data import load_cubes, load_dataset  # noqa: E402
from helpers.log import get_logger  # noqa: E402
from logistic_regression import BANDS, fold_split, rgb_bands  # noqa: E402
from model import VarietyCNN  # noqa: E402
from helpers.pca_common import VARIETIES, get_device, np_  # noqa: E402

RESULTS, LOGS = HERE / "results", HERE / "logs"
SEEDS = (0, 1, 2, 3, 4)   # 5 seeds per model (seed 100 · s + fold); 0-2 were run first, 3-4 added


@dataclass(frozen=True)
class Config:
    """What the network sees; SNV per pixel is always applied, over the bands kept."""

    bands: str = "all"    # "all": 204 bands; "rgb": the bands nearest 640 / 550 / 460 nm

    @property
    def name(self) -> str:
        """Folder name of this configuration."""
        return self.bands


@dataclass(frozen=True)
class TrainConfig:
    """Training settings shared by every configuration; the same as the disease CNN."""

    batch: int = 8
    lr: float = 1e-3
    weight_decay: float = 1e-2
    max_epochs: int = 80
    patience: int = 15     # epochs without a lower validation loss
    dropout: float = 0.5
    augment: bool = True   # random 90° rotations and flips while training; no brightness or band jitter
    backbone: str = DEFAULT_BACKBONE   # a key of helpers.backbones.BACKBONES; the same settings for every backbone
    pooling: str = "mean"  # "mean" or "attention" (gated attention, Ilse et al. 2018)


def load(device: torch.device, bands: str = "all") -> dict:
    """Put every leaf of every variety on one square canvas, keeping only the chosen bands on the device.

    n: the number of leaves (998). S: canvas side, set by the largest leaf.

    :param device: GPU or CPU.
    :type device: torch.device
    :param bands: "all" or "rgb". RGB keeps only the 3 RGB bands on the device (since 2026-12-17; before, all
        204 were kept and sliced per batch, the same values); the mask comes from all 204 either way.
    :type bands: str
    :return: meta, X (n, d, S, S) float16 with d = 204 or 3, mask (n, 1, S, S), y (n,), the input band indices
        into X (all of X's channels), canvas side.
    :rtype: dict
    """
    metas, cubes = [], []
    for variety in VARIETIES:
        m, c = load_cubes(variety)
        metas.append(m.assign(variety=variety))
        cubes += c
    meta = pd.concat(metas, ignore_index=True)
    all_meta, wavelengths, _means, _glint = load_dataset()
    # The report pairs these leaves with the logistic-regression leaves, so check the order.
    assert list(all_meta.path) == list(meta.path), "cube and mean-spectrum order differ"
    keep = rgb_bands(wavelengths) if bands == "rgb" else None
    X, mask, side = pad_to_canvas(cubes, device, keep=keep)
    y = torch.tensor([VARIETIES.index(v) for v in meta.variety], device=device)
    return {"meta": meta, "X": X, "mask": mask, "y": y, "side": side}


def preprocess(x: torch.Tensor, m: torch.Tensor, norm: str) -> torch.Tensor:
    """Normalize each pixel over its own bands (helpers.cnn_common.normalize_pixels), as in the disease CNN.

    B: batch size. d: input bands. S: canvas side.

    :param x: Reflectance, shape (B, d, S, S).
    :type x: torch.Tensor
    :param m: Leaf mask, shape (B, 1, S, S).
    :type m: torch.Tensor
    :param norm: "snv" (204 bands) or "chromaticity" (RGB): PIXEL_NORM[bands].
    :type norm: str
    :return: Input, shape (B, d, S, S) float32, 0 off the leaf.
    :rtype: torch.Tensor
    """
    return normalize_pixels(x, m, norm)


def _logits(model, X, mask, idx, bands, norm: str, batch: int = 16) -> torch.Tensor:
    """Logits for the given leaves (eval mode)."""
    out = []
    with torch.no_grad():
        for s in range(0, len(idx), batch):
            j = idx[s:s + batch]
            out.append(model(preprocess(X[j][:, bands], mask[j], norm), mask[j]))
    return torch.cat(out)


def train_fold(d: dict, bands: torch.Tensor, tc: TrainConfig, split: tuple, seed: int, norm: str) -> dict:
    """Train one network, keep the weights with the lowest validation loss, and score the test row.

    k: the number of test leaves.

    :param d: Output of :func:`load`.
    :type d: dict
    :param bands: Indices of the input bands, length d.
    :type bands: torch.Tensor
    :param tc: Training settings.
    :type tc: TrainConfig
    :param split: (train, validation, test) index arrays from :func:`fold_split`.
    :type split: tuple
    :param seed: Seed for weights, batch order and augmentation.
    :type seed: int
    :param norm: Pixel normalization, PIXEL_NORM[bands].
    :type norm: str
    :return: test probabilities (k, 4), validation probabilities (from the kept weights), best epoch,
        epochs run, per-epoch train and validation losses.
    :rtype: dict
    """
    X, mask, y = d["X"], d["mask"], d["y"]
    dev = X.device
    tr, va, te = (torch.as_tensor(s, device=dev) for s in split)
    torch.manual_seed(seed)
    g = torch.Generator(device=dev).manual_seed(seed)

    model = VarietyCNN(len(bands), tc.dropout, tc.backbone, tc.pooling).to(dev)
    opt = torch.optim.AdamW(model.parameters(), lr=tc.lr, weight_decay=tc.weight_decay)
    best, hist_tr, hist_va = (float("inf"), 0, None), [], []
    for epoch in range(1, tc.max_epochs + 1):
        model.train()
        order = tr[torch.randperm(len(tr), generator=g, device=dev)]
        total = 0.0
        for s in range(0, len(order), tc.batch):
            j = order[s:s + tc.batch]
            x, m = preprocess(X[j][:, bands], mask[j], norm), mask[j]
            if tc.augment:
                x, m = augment(x, m, g)
            loss = F.cross_entropy(model(x, m), y[j])
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            total += loss.item() * len(j)
        hist_tr.append(total / len(tr))

        model.eval()
        vloss = F.cross_entropy(_logits(model, X, mask, va, bands, norm), y[va]).item()
        hist_va.append(vloss)
        if vloss < best[0]:
            best = (vloss, epoch, copy.deepcopy(model.state_dict()))
        elif epoch - best[1] >= tc.patience:
            break

    model.load_state_dict(best[2])
    model.eval()
    prob = torch.softmax(_logits(model, X, mask, te, bands, norm), 1)
    # Kept so backbones can be compared without the test rows.
    val_prob = torch.softmax(_logits(model, X, mask, va, bands, norm), 1)
    return {"prob": prob, "val_prob": val_prob, "best_epoch": best[1], "epochs": len(hist_tr),
            "train_loss": hist_tr, "val_loss": hist_va}


def invariance_check(d: dict, bands: torch.Tensor, norm: str, backbone: str = DEFAULT_BACKBONE,
                    pooling: str = "mean") -> float:
    """Check that padding and position don't change a leaf's score (untrained network, eval mode).

    :param d: Output of :func:`load`.
    :type d: dict
    :param bands: Indices of the input bands, length d.
    :type bands: torch.Tensor
    :param norm: Pixel normalization, PIXEL_NORM[bands].
    :type norm: str
    :param backbone: A key of BACKBONES.
    :type backbone: str
    :param pooling: "mean" or "attention".
    :type pooling: str
    :return: Largest logit change from shifting a leaf by 8 px or enlarging the canvas by 32 px.
    :rtype: float
    """
    torch.manual_seed(0)
    m = d["mask"][:4]
    # In float64, as the disease check: it tests the masking, not float32 rounding.
    x = preprocess(d["X"][:4][:, bands], m, norm).double()
    m = m.double()
    model = VarietyCNN(len(bands), backbone=backbone, pooling=pooling).to(x.device).eval()
    for bn in masked_norms(model):   # non-trivial running statistics, so eval mode is exercised
        bn.running_mean.normal_()
        bn.running_var.uniform_(0.5, 2.0)
    model = model.double()
    with torch.no_grad():
        base = model(x, m)
        return max((model(F.pad(x, p), F.pad(m, p)) - base).abs().max().item()
                   for p in ((8, 0, 8, 0), (16, 16, 16, 16), (0, 32, 0, 32)))


def run_name(bands: str, augment: bool = True, backbone: str = DEFAULT_BACKBONE, pooling: str = "mean",
             lr: float = TrainConfig.lr, weight_decay: float = TrainConfig.weight_decay,
             dropout: float = TrainConfig.dropout) -> str:
    """Results folder of one run: the bands, plus _dropout/_lr/_wd<value> for a tuning-grid setting, plus
    _no_augmentation when trained without rotations and flips, plus _attention for attention pooling, plus
    _<backbone> for a backbone other than the default."""
    grid = (("" if dropout == TrainConfig.dropout else f"_dropout{dropout:g}")
            + ("" if lr == TrainConfig.lr else f"_lr{lr:g}")
            + ("" if weight_decay == TrainConfig.weight_decay else f"_wd{weight_decay:g}"))
    return (bands + grid + ("" if augment else "_no_augmentation") + ("" if pooling == "mean" else f"_{pooling}")
            + ("" if backbone == DEFAULT_BACKBONE else f"_{backbone}"))


def check_settings(root: Path, tc: TrainConfig, norm: str) -> None:
    """Refuse to resume into a folder whose runs used other training settings.

    :param root: Results folder of this run.
    :type root: Path
    :param tc: Training settings of this run.
    :type tc: TrainConfig
    :raises RuntimeError: if root/config.json lists different training settings.
    """
    if (root / "config.json").exists():
        saved = json.loads((root / "config.json").read_text())
        # Runs made before the normalization was recorded all used SNV.
        if saved.get("pixel_norm", "snv") != norm:
            raise RuntimeError(f"{root} holds runs with {saved.get('pixel_norm', 'snv')} pixel normalization, "
                               f"not {norm}; move or delete it first")
        # A setting added after a run was made took its default value in that run.
        old = {**asdict(TrainConfig()), **saved["training"]}
        if old != asdict(tc):
            raise RuntimeError(f"{root} holds runs made with {old}, not {asdict(tc)}; move or delete it first")


def run(cfg: Config, tc: TrainConfig, root: Path, log, seeds: tuple = SEEDS, folds=range(5)) -> None:
    """Check, then train every (seed, test row) of one configuration not already on disk.

    :param cfg: Input bands.
    :type cfg: Config
    :param tc: Training settings, including the backbone.
    :type tc: TrainConfig
    :param root: Results folder of this run.
    :type root: Path
    :param log: Logger from get_logger.
    :type log: logging.Logger
    :param seeds: Seeds to train.
    :type seeds: tuple
    :param folds: Test folds to train.
    :type folds: Iterable[int]
    """
    norm = PIXEL_NORM[cfg.bands]
    check_settings(root, tc, norm)

    torch.backends.cudnn.benchmark = False
    # warn_only: max-pool backward has no deterministic CUDA kernel; everything else is.
    torch.use_deterministic_algorithms(True, warn_only=True)
    device = get_device()

    d = load(device, cfg.bands)
    bands = torch.arange(d["X"].shape[1], device=device)   # X holds only the chosen bands
    rows = d["meta"].row.to_numpy().astype(str)
    log.info("%s: %d leaves, %d bands, canvas %d", root.name, len(rows), len(bands), d["side"])
    change = invariance_check(d, bands, norm, tc.backbone, tc.pooling)
    if change > 1e-3:
        raise RuntimeError(f"padding leaks into the prediction: {change}")

    root.mkdir(parents=True, exist_ok=True)
    (root / "config.json").write_text(json.dumps({**asdict(cfg), "training": asdict(tc), "seeds": list(seeds),
                                                  "canvas": d["side"], "pixel_norm": norm}, indent=2))
    for seed in seeds:
        out = root / f"seed{seed}"
        out.mkdir(exist_ok=True)
        epochs, t_seed = [], time.time()
        for k in folds:
            f = out / f"fold{k}.npz"
            if f.exists():
                continue
            split = fold_split(rows, k)
            r = train_fold(d, bands, tc, split, 100 * seed + k, norm)
            np.savez(f, test_idx=split[2], prob=np_(r["prob"]), val_idx=split[1], val_prob=np_(r["val_prob"]),
                     best_epoch=r["best_epoch"], epochs=r["epochs"],
                     train_loss=np.array(r["train_loss"]), val_loss=np.array(r["val_loss"]))
            epochs.append(r["best_epoch"])
        if epochs:
            log.info("seed %d: %d folds, median best epoch %.0f, %.0f s", seed, len(epochs), np.median(epochs),
                     time.time() - t_seed)


def main() -> None:
    """Train one configuration (bands, augmentation, pooling, backbone) into results/<run>/."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--bands", choices=BANDS, default=Config.bands, help="all 204 bands, or only the 3 RGB bands")
    ap.add_argument("--smoke", action="store_true", help="first test row, seed 0, 3 epochs, into results/smoke/")
    ap.add_argument("--no-augmentation", action="store_true",
                    help="train without rotations and flips; results go to results/<bands>_no_augmentation/")
    ap.add_argument("--backbone", choices=list(BACKBONES), default=DEFAULT_BACKBONE,
                    help="the CNN before the pooling (helpers/backbones.py); another than the default adds "
                         "_<backbone> to the folder name")
    ap.add_argument("--pooling", choices=("mean", "attention"), default=TrainConfig.pooling,
                    help="pool leaf positions by a plain mean or by gated attention; attention adds _attention "
                         "to the folder name")
    ap.add_argument("--lr", type=float, default=TrainConfig.lr,
                    help="AdamW learning rate (tuning grid); a non-default value adds _lr<value> to the folder name")
    ap.add_argument("--weight-decay", type=float, default=TrainConfig.weight_decay,
                    help="AdamW weight decay (tuning grid); a non-default value adds _wd<value> to the folder name")
    ap.add_argument("--dropout", type=float, default=TrainConfig.dropout,
                    help="dropout before the last layer (tuning grid); a non-default value adds _dropout<value>")
    args = ap.parse_args()

    cfg = Config(args.bands)
    tc = TrainConfig(max_epochs=3, patience=3) if args.smoke else TrainConfig()
    tc = replace(tc, augment=not args.no_augmentation, backbone=args.backbone, pooling=args.pooling, lr=args.lr,
                 weight_decay=args.weight_decay, dropout=args.dropout)
    seeds, folds = ((0,), (0,)) if args.smoke else (SEEDS, range(5))
    name = run_name(cfg.bands, tc.augment, tc.backbone, tc.pooling, tc.lr, tc.weight_decay, tc.dropout)
    root = (RESULTS / "smoke" if args.smoke else RESULTS) / name
    log = get_logger("variety_cnn", log_file=None if args.smoke else LOGS / f"{name}.log")
    run(cfg, tc, root, log, seeds, folds)
    log.info("[done] %s", root.relative_to(HERE))


if __name__ == "__main__":
    main()
