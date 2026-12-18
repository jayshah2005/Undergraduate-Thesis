"""Mean-spectra figures for the paper, each sized to one column (86 mm).

Writes two figures next to this script:
  spectra_variety.pdf  SNV leaf-mean spectrum per variety, mean ± 1 SD.
  spectra_disease.pdf  infected minus not-infected mean spectrum per variety, with 95% bands.
"""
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
WIDTH = 3.35  # inches; one column of the OUP "large" layout is (178 mm - 6 mm) / 2 = 86 mm


def snv(x: torch.Tensor) -> torch.Tensor:
    """Standard normal variate over each leaf's 204 bands: (n, 204) -> (n, 204)."""
    return (x - x.mean(1, keepdim=True)) / x.std(1, keepdim=True)


def save(fig: plt.Figure, name: str) -> None:
    """Save a figure as PDF (for LaTeX) and PNG (for previews) next to this script."""
    out = Path(__file__).with_name(f"{name}.pdf")
    fig.savefig(out, bbox_inches="tight")
    fig.savefig(out.with_suffix(".png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


def variety_figure(meta, wl: torch.Tensor, S: torch.Tensor) -> plt.Figure:
    """Mean ± 1 SD of the SNV spectrum for each variety, one line per variety."""
    fig, ax = plt.subplots(figsize=(WIDTH, 2.3))
    for v, c in COL.items():
        s = S[torch.as_tensor((meta.variety == v).to_numpy())]
        m, sd = s.mean(0), s.std(0)
        ax.fill_between(wl, m - sd, m + sd, color=c, alpha=0.15, lw=0)
        ax.plot(wl, m, color=c, lw=1.2, label=f"{NAME.get(v, v)} (n={len(s)})")
    ax.set(xlabel="Wavelength (nm)", ylabel="SNV reflectance")
    ax.legend(frameon=False, loc="upper left")
    return fig


def disease_figure(meta, wl: torch.Tensor, S: torch.Tensor) -> plt.Figure:
    """Infected minus not-infected mean spectrum per variety (2 x 2 panels), 95% CI by normal approximation.

    All panels share one y-scale so the size of the disease effect can be compared across varieties.
    Leaf counts per group are given in the LaTeX caption, not on the panels.
    """
    fig, axes = plt.subplots(2, 2, figsize=(WIDTH, 2.9), sharex=True, sharey=True)
    for v, ax in zip(COL, axes.flat):
        sel = (meta.variety == v).to_numpy()
        s = S[torch.as_tensor(sel)]
        for col, (lab, c) in DIS.items():
            y = torch.as_tensor(meta.loc[sel, col].to_numpy())
            if min(int(y.sum()), int((1 - y).sum())) < 5:
                continue                                        # Cab Franc leafroll: 1 positive leaf
            a, b = s[y == 1], s[y == 0]
            d = a.mean(0) - b.mean(0)
            se = (a.var(0) / len(a) + b.var(0) / len(b)).sqrt()
            ax.fill_between(wl, d - 1.96 * se, d + 1.96 * se, color=c, alpha=0.2, lw=0)
            ax.plot(wl, d, color=c, lw=1.0, label=lab)
        ax.axhline(0, color="#9c9c9c", lw=0.5)
        ax.set_title(NAME.get(v, v), fontsize=7)
    for ax in axes[1]:
        ax.set_xlabel("Wavelength (nm)")
        ax.set_xticks([400, 600, 800, 1000])
    fig.supylabel("Difference in SNV reflectance\n(infected − not infected)", fontsize=7)
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(h_pad=0.6, w_pad=0.6)
    return fig


def main() -> None:
    meta, wl, X, _ = load_dataset()
    S = snv(torch.as_tensor(X, dtype=torch.float64))
    wl = torch.as_tensor(wl)
    plt.rcParams.update({"font.size": 7, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#9c9c9c", "axes.linewidth": 0.6})
    save(variety_figure(meta, wl, S), "spectra_variety")
    save(disease_figure(meta, wl, S), "spectra_disease")


if __name__ == "__main__":
    main()
