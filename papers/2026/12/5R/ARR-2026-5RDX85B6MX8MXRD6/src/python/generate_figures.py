#!/usr/bin/env python3
"""Generate publication-grade vector PDF figures for F135 (Halved & Folded Cubes)."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "figures"
DATA_JSON = ROOT / "data" / "f135_exact_verification.json"

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    show = data["showcases"]

    # Figure 1: Exponential Nullity Contrast between HQ_d and FQ_d
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ds = [3, 4, 5, 6, 7]
    amb = [2 ** (d - 1) for d in ds]
    hq_rank = [d + 1 for d in ds]
    hq_null = [a - r for a, r in zip(amb, hq_rank)]

    ax1.semilogy(ds, amb, "k--", lw=1.4, label=r"Ambient $N = 2^{d-1}$ ($\operatorname{rank} D(FQ_d)$)")
    ax1.semilogy(ds, hq_null, "s-", color="#a93226", lw=1.8, label=r"$\operatorname{nullity}(D(\frac{1}{2}Q_d)) = 2^{d-1} - d - 1$")
    ax1.plot(ds, hq_rank, "o-", color="#117864", lw=2.0, label=r"$\operatorname{rank}(D(\frac{1}{2}Q_d)) = d + 1$")
    ax1.set_xlabel(r"Hypercube dimension $d$")
    ax1.set_ylabel("Matrix rank / nullity (log scale)")
    ax1.set_title(r"(a) Exact Collapse of $\frac{1}{2}Q_d$ vs. Full Rank $FQ_d$")
    ax1.set_xticks(ds)
    ax1.grid(True, alpha=0.3, which="both")
    ax1.legend(loc="upper left", fontsize=7.8, frameon=True)

    # Panel (b): Top nonzero invariant factors of D(HQ_d) vs D(FQ_d)
    hq_top = list(ds)
    fq_top = data["fq_top_D"]
    ax2.semilogy(ds, fq_top, "o-", color="#1b4f72", lw=2.0, label=r"$s_{\mathrm{top}}(D(FQ_d))$")
    ax2.semilogy(ds, hq_top, "d--", color="#d35400", lw=1.8, label=r"$s_{\mathrm{top}}(D(\frac{1}{2}Q_d)) = d$")
    ax2.set_xlabel(r"Hypercube dimension $d$")
    ax2.set_ylabel("Top invariant factor (log scale)")
    ax2.set_title(r"(b) Exponential Torsion in $D(FQ_d)$ vs. Linear $d$")
    ax2.set_xticks(ds)
    ax2.grid(True, alpha=0.3, which="both")
    ax2.legend(loc="upper left", fontsize=7.8, frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_hq_vs_fq_collapse.pdf")
    plt.close(fig)

    # Figure 2: Walsh-Hadamard Signed Spectrum of D(FQ_d)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    dims = [4, 5, 6, 7, 8]
    colors = ["#2980b9", "#8e44ad", "#16a085", "#d35400", "#c0392b"]
    for d, col in zip(dims, colors):
        rs = list(range(1, d // 2 + 1))
        vals = data["walsh_D"][str(d)]
        ax1.plot(rs, vals, "o-", color=col, lw=1.6, label=rf"$d={d}$")
    ax1.axhline(0, color="k", lw=0.9, ls="--")
    ax1.set_xlabel(r"Even Walsh frequency index $r = |S|/2$")
    ax1.set_ylabel(r"Walsh eigenvalue $\lambda_{2r}(D(FQ_d))$")
    ax1.set_title(r"(a) Alternating-Sign Nonzero Spectrum $(-1)^r \lambda_{2r} > 0$")
    ax1.set_xticks([1, 2, 3, 4])
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="lower right", fontsize=8.0, frameon=True)

    fq_ds = [3, 4, 5, 6, 7]
    mult_ratio = data["fq_perron_multipliers"]
    ax2.bar(fq_ds, mult_ratio, color="#2e86c1", edgecolor="#1c2833", width=0.55)
    ax2.set_xlabel(r"Folded cube dimension $d$")
    ax2.set_ylabel(r"Cofactor multiplier $s_{\mathrm{top}} / \lambda_0$")
    ax2.set_title(r"(b) Exact Perron Multiplier $s_{\mathrm{top}} / \lambda_0$ Across $FQ_d$")
    ax2.set_xticks(fq_ds)
    ax2.set_ylim(0, max(mult_ratio) * 1.18)
    for d_v, m_v in zip(fq_ds, mult_ratio):
        ax2.text(d_v, m_v + 0.4, str(m_v), ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax2.grid(True, axis="y", alpha=0.3)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_fq_walsh_spectrum.pdf")
    plt.close(fig)

    # Figure 3: HQ_4 == CP(4) & Clebsch FQ_5 Bipartite vs Non-Bipartite Jump
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    labels = [r"$FQ_4$ ($A$)", r"$FQ_4$ ($L=Q$)", r"$FQ_5$ ($A$)", r"$FQ_5$ ($L$)", r"$FQ_5$ ($Q$)", r"$FQ_6$ ($L=Q$)"]
    tops = [
        show["FQ_4"]["top_A"],
        show["FQ_4"]["top_L"],
        show["FQ_5"]["top_A"],
        show["FQ_5"]["top_L"],
        show["FQ_5"]["top_Q"],
        show["FQ_6"]["top_L"],
    ]
    cols = ["#16a085", "#16a085", "#c0392b", "#2980b9", "#c0392b", "#16a085"]
    bars = ax.bar(labels, tops, color=cols, edgecolor="#1c2833", width=0.58)
    ax.set_ylabel(r"Largest nonzero invariant factor $s_{\mathrm{top}}$")
    ax.set_title(r"Even-$d$ Bipartite Rigidity ($L \cong_\mathbb{Z} Q$) vs. Odd-$d$ Split ($FQ_5$)")
    ax.set_ylim(0, max(tops) * 1.16)
    ax.grid(True, axis="y", alpha=0.3)
    for b, t in zip(bars, tops):
        ax.text(b.get_x() + b.get_width() / 2, t + 1.8, str(t), ha="center", va="bottom", fontsize=8.5, fontweight="bold")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_bipartite_fq_lq.pdf")
    plt.close(fig)

    print("F135_FIGURES_GENERATED_OK")


if __name__ == "__main__":
    main()
