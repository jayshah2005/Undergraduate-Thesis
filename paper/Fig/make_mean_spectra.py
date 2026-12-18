"""Mean-spectra figure for the paper: SNV leaf-mean spectra per variety, and infected minus not infected per variety."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import torch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from helpers.data import load_dataset  # noqa: E402

COL = {"Baco": "#257de0", "Chardonnay": "#f47230", "Cab Franc": "#00b894", "Vidal": "#d28e05"}
DIS = {"red_blotch": ("Red blotch", "#ee7fac"), "leafroll3": ("Leafroll", "#257de0")}
NAME = {"Cab Franc": "Cabernet Franc"}


def snv(x: torch.Tensor) -> torch.Tensor:
    """Standard normal variate over each leaf's 204 bands: (n, 204) -> (n, 204)."""
    return (x - x.mean(1, keepdim=True)) / x.std(1, keepdim=True)


def main() -> None:
    meta, wl, X, _ = load_dataset()
    S = snv(torch.as_tensor(X, dtype=torch.float64))
    wl = torch.as_tensor(wl)
    plt.rcParams.update({"font.size": 7, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#9c9c9c", "axes.linewidth": 0.6})
    fig = plt.figure(figsize=(7.0, 3.0))
    gs = fig.add_gridspec(2, 3, width_ratios=[1.35, 1, 1], wspace=0.35, hspace=0.45)
    # (a) mean ± 1 SD per variety
    ax = fig.add_subplot(gs[:, 0])
    for v, c in COL.items():
        s = S[torch.as_tensor((meta.variety == v).to_numpy())]
        m, sd = s.mean(0), s.std(0)
        ax.fill_between(wl, m - sd, m + sd, color=c, alpha=0.15, lw=0)
        ax.plot(wl, m, color=c, lw=1.2, label=f"{NAME.get(v, v)} (n={len(s)})")
    ax.set(xlabel="Wavelength (nm)", ylabel="SNV reflectance", title="(a) Mean ± 1 SD by variety")
    ax.legend(frameon=False, loc="upper left")
    # (b) infected minus not infected, 95% CI (normal approx.), per variety
    for k, v in enumerate(COL):
        ax = fig.add_subplot(gs[k // 2, 1 + k % 2])
        sel = (meta.variety == v).to_numpy()
        ns = []
        for col, (lab, c) in DIS.items():
            y = torch.as_tensor(meta.loc[sel, col].to_numpy())
            s = S[torch.as_tensor(sel)]
            if min(int(y.sum()), int((1 - y).sum())) < 5:
                continue                                        # Cab Franc leafroll: 1 positive leaf
            a, b = s[y == 1], s[y == 0]
            d = a.mean(0) - b.mean(0)
            se = (a.var(0) / len(a) + b.var(0) / len(b)).sqrt()
            ax.fill_between(wl, d - 1.96 * se, d + 1.96 * se, color=c, alpha=0.2, lw=0)
            ax.plot(wl, d, color=c, lw=1.0, label=lab)
            ns.append(f"{lab[0]}{'B' if lab[0] == 'R' else 'R'} {len(a)}/{len(b)}")
        ax.axhline(0, color="#9c9c9c", lw=0.5)
        ax.set_title(f"(b) {NAME.get(v, v)}  ({', '.join(ns)})", fontsize=6.5)
        if k == 1:
            ax.legend(frameon=False, fontsize=6, loc="lower right", bbox_to_anchor=(1.0, 1.12), ncol=2)
        if k // 2 == 1:
            ax.set_xlabel("Wavelength (nm)")
        if k % 2 == 0:
            ax.set_ylabel("Infected − not (SNV)")
    out = Path(__file__).with_name("mean_spectra.pdf")
    fig.savefig(out, bbox_inches="tight")
    fig.savefig(out.with_suffix(".png"), dpi=200, bbox_inches="tight")


if __name__ == "__main__":
    main()
