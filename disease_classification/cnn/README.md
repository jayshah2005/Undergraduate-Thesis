# Whole-leaf CNN, pooled varieties

Does one small CNN trained on the leaves of several varieties find disease better than the mean-spectrum baseline
(`../logistic_regression/`)? Leaves, labels, folds, baseline and scoring all come from that folder. The network and
training code here are also used by `../within_variety_disease_cnn/`.

| file | what it is |
|---|---|
| `model.py` | `LeafCNN`: a backbone (below) → mean or attention pooling over leaf pixels → one output |
| `train.py` | SNV per pixel, rotations and flips, training one fold (early stopping on the validation row); `CANVAS = 212` |
| `run_experiments.py` | trains every task × pooling × seed × fold of one pool; skips folds already saved; writes `logs/<run>.log` |
| `plot_architecture.py` | poster schematics of the network → `figures/architecture.png` (small CNN) and `figures/architecture_<backbone>.png` for each other backbone, drawn at the same scale |
| `run_pooled_998.py` | pooled leafroll on all 998 leaves: `run_experiments.py` with Cab Franc kept, into `results/all998[...]`; it edits no other file, because the six-head runner checks their hashes |
| `results/<run>/` | `final_report.md` and `metrics.md` (written by `report_runs.py` at the repo root), `config.json`, saved test and validation predictions per fold |

**Pooled = all 998 leaves, trained and scored, for both diseases** (since 2026-12-08). `run_experiments.py` drops a
variety with fewer than 5 positive or negative leaves from a task, so on its own it trains pooled leafroll on 748
leaves (Cab Franc has 1 leafroll leaf in 250). Pooled leafroll therefore runs through `run_pooled_998.py`, which
keeps every leaf and writes to `results/all998[...]`; pooled red blotch keeps using `run_experiments.py --task
red_blotch` (it already uses all 998). The older 748-leaf leafroll runs (`results/all[...]/runs/leafroll`) and the
`baco_chardonnay_vidal` runs stay on disk but are no longer on the pages.

**Models.** Each pixel's spectrum is SNV-normalised, as in the variety CNN, on a 212 × 212 canvas. Two models per task:
mean pooling or gated attention pooling (Ilse et al. 2018, "Attention-based Deep Multiple Instance
Learning", ICML) over leaf pixels. Each is trained with 5 seeds; the score uses their average probability.

**Score.** Balanced accuracy at P ≥ 0.5, as for the baseline, with a 95% interval, the paired difference (Δ) to the
baseline, and the score on each variety's leaves. ECA and CBAM also get a paired Δ against the same model
without the module (same backbone and pooling), on the same resamples. Rule, set before the runs: a change helps only where that 95% interval excludes 0, and
the count of such intervals is read against the 1 in 20 expected by chance.

**Run names.** `<pool>[_rgb][_no_augmentation][_<backbone>]`, e.g. `all`, `baco_chardonnay_vidal_rgb`.

## Backbones

The layers before the pooling come from `helpers/backbones.py` and are picked with `--backbone`. Every backbone uses masked batch norm and puts leaves on a grid of its total stride (4×: two 2×2 max pools), so the padding check still passes; the check runs in float64 so it tests the masking, not rounding. All train with the same settings. `small_resnet` won a validation-row screen against three other published backbones (HybridSN 3D CNN, 1D spectral CNN, ImageNet ResNet-18), which were then removed; they are in git history at `fb310b9`. The small ResNet without max pooling
and the full ResNet-18 from scratch were tested and removed too (git history at `0538fdd`, results in `../../TESTED.md`).

| `--backbone` | from | changed for whole leaves |
|---|---|---|
| `small_cnn` (default) | this repo's own design | — |
| `small_resnet` | residual blocks, He et al. 2016, "Deep Residual Learning for Image Recognition", CVPR | 4 basic blocks (32, 64, 64, 64 channels) instead of ResNet-18's 8 |
| `small_cnn_eca`, `small_resnet_eca` | ECA, Wang et al. 2020, "ECA-Net: Efficient Channel Attention for Deep Convolutional Neural Networks", CVPR: average per channel → a 1D conv across channels (k = 3 here, from the paper's rule) → sigmoid → reweight channels | the average is over leaf positions only; in the small ResNet the module sits on each block's residual branch before the skip is added (SE-Net's placement, which ECA follows); in the small CNN after each 3×3 conv layer (neither paper has a plain 4-conv net, so this is the repo's choice); never on the 1×1 spectral stem |
| `small_cnn_cbam`, `small_resnet_cbam` | CBAM, Woo et al. 2018, "CBAM: Convolutional Block Attention Module", ECCV: channel attention (shared MLP on average and max per channel, r = 16), then spatial attention (average and max over channels → 7×7 conv → sigmoid) | the same placement as ECA; average and max over leaf positions only; the MLP keeps at least 1 hidden unit (r = 16 gives 1–4 here); no BN after the 7×7 conv (the paper's text has none, the authors' code adds one) |

```bash
cd disease_classification/cnn
../../.venv/bin/python -u run_experiments.py                                     # all 998 leaves, leafroll + red blotch
../../.venv/bin/python -u run_experiments.py --variety baco_chardonnay_vidal --bands rgb
../../.venv/bin/python -u plot_architecture.py                                   # figures/architecture*.png
../../.venv/bin/python -u run_experiments.py --backbone small_cnn_eca                 # ECA inside the small CNN
# also: --no-augmentation (no rotations/flips), --dropout <value>, --backbone <name>, --pooling <names>, --smoke (quick check)
```
