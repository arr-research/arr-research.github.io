#!/usr/bin/env python3
"""Generate 3 publication-grade vector PDF figures for Frontier F126."""
from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    out_dir = Path(__file__).resolve().parent.parent.parent / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
    })

    # Figure 1: Balanced Turan Signless Laplacian Q(K_a[E_m]) Invariant Factor Spectrum
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    ms = np.arange(2, 6)
    for a, col, mk in [(3, "#1b4f72", "o-"), (4, "#b03a2e", "s-"), (5, "#1e8449", "^-")]:
        tops = [2 * (a - 2) * (a - 1) * (m ** 2) for m in ms]
        ax1.semilogy(ms, tops, mk, color=col, lw=2.0, ms=6, label=rf"$a = {a}$: $2(a-2)(a-1)m^2$")
    ax1.set_xticks(ms)
    ax1.set_title("(a) Tur\u00e1n Top Factor " + r"$s_{am}(Q(K_a[\overline{K}_m]))$")
    ax1.set_xlabel(r"Part size $m$")
    ax1.set_ylabel(r"Top invariant factor (log scale)")
    ax1.grid(True, which="both", ls=":", alpha=0.5)
    ax1.legend(loc="upper left")

    # (b) Multiplicity distribution in K_4[E_3] (n=12): 1^3, 3, 9^4, 27, 54^2, 108
    labels = ["1", "3", "9", "27", "54", "108"]
    mults = [3, 1, 4, 1, 2, 1]
    colors = ["#2e86c1", "#5dade2", "#1e8449", "#d35400", "#b03a2e", "#7d3c98"]
    ax2.bar(labels, mults, color=colors, edgecolor="#1c2833", width=0.6)
    ax2.set_title(r"(b) Factor Profile of $Q(K_4[\overline{K}_3])$ ($n = 12$)")
    ax2.set_xlabel("Invariant factor value")
    ax2.set_ylabel("Multiplicity in SNF")
    ax2.grid(True, axis="y", ls=":", alpha=0.5)
    for i, v in enumerate(mults):
        ax2.text(i, v + 0.1, str(v), ha="center", va="bottom", fontsize=8.5)

    fig.tight_layout()
    fig.savefig(out_dir / "fig1_turan_signless_laplacian.pdf")
    plt.close(fig)

    # Figure 2: Unoriented Incidence B(G) 2-Adic Separation & Pendant Tree Invariance
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    cats = ["P_5", "K_{3,4}", "C_5", "K_5", "C_3+C_4", "C_3+C_5+C_4"]
    ones = [4, 6, 4, 4, 5, 9]
    twos = [0, 0, 1, 1, 1, 2]
    zeros = [0, 1, 0, 0, 1, 1]
    x = np.arange(len(cats))
    w = 0.25
    ax1.bar(x - w, ones, w, label=r"$1$-factors ($n-c_b-c_o$)", color="#1f618d")
    ax1.bar(x, twos, w, label=r"$2$-factors ($c_o$)", color="#b03a2e")
    ax1.bar(x + w, zeros, w, label=r"$0$-factors (rank def.)", color="#7f8c8d")
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, rotation=18, ha="right")
    ax1.set_title(r"(a) Proposition 2.1: $\mathrm{SNF}(B(G))$ Factors by Component")
    ax1.set_ylabel("Invariant-factor count")
    ax1.grid(True, axis="y", ls=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=7.6)

    # (b) Unicyclic Q(G) tree-attachment invariance across k=3..8
    ks = np.arange(3, 9)
    top_q = [4 if k % 2 == 1 else k for k in ks]
    cols_u = ["#b03a2e" if k % 2 == 1 else "#1f618d" for k in ks]
    bars = ax2.bar(ks, top_q, color=cols_u, edgecolor="#1c2833", width=0.6)
    ax2.set_xticks(ks)
    ax2.set_title(r"(b) Unicyclic $C_k + T$ Top Nonzero Factor")
    ax2.set_xlabel(r"Cycle length $k$ (with $5$-vertex tree)")
    ax2.set_ylabel(r"Top nonzero factor ($4$ odd vs $k$ even)")
    ax2.grid(True, axis="y", ls=":", alpha=0.5)
    for b_rect, v in zip(bars, top_q):
        lbl = f"{v} (odd)" if v == 4 and b_rect.get_facecolor()[0] > 0.5 else f"{v} (det=0)"
        ax2.text(b_rect.get_x() + b_rect.get_width() / 2, v + 0.18, str(v), ha="center", va="bottom", fontsize=8.5)

    fig.tight_layout()
    fig.savefig(out_dir / "fig2_incidence_and_unicyclic_q.pdf")
    plt.close(fig)

    # Figure 3: Odd-Cycle Flower / Wedge & Bicyclic Bridge Linear Growth
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    bs = np.arange(2, 7)
    for l_val, col, mk in [(3, "#1b4f72", "o-"), (5, "#b03a2e", "s-"), (7, "#1e8449", "^-")]:
        ax1.plot(bs, [4 * b * l_val for b in bs], mk, color=col, lw=2.0, ms=6, label=rf"$W(C_{l_val}^b)$: $4b \cdot {l_val}$")
    ax1.set_xticks(bs)
    ax1.set_title(r"(a) Uniform Flower Top Factor $4 b \ell$")
    ax1.set_xlabel(r"Number of odd petals $b$")
    ax1.set_ylabel(r"Top factor $s_n(Q(W(C_\ell^b)))$")
    ax1.grid(True, ls=":", alpha=0.5)
    ax1.legend(loc="upper left")

    ds = np.arange(0, 6)
    for a, b, col, mk in [(3, 3, "#1b4f72", "o-"), (3, 5, "#d35400", "s-"), (5, 5, "#7d3c98", "^-")]:
        ax2.plot(ds, [4 * (a + b + 4 * d) for d in ds], mk, color=col, lw=2.0, ms=6, label=rf"$C_{a}-P_d-C_{b}$: $4({a+b}+4d)$")
    ax2.set_xticks(ds)
    ax2.set_title(r"(b) Bicyclic Odd-Odd Bridge $4(a + b + 4d)$")
    ax2.set_xlabel(r"Bridge length $d$ edges")
    ax2.set_ylabel(r"Exact cyclic $\det Q = s_n(Q)$")
    ax2.grid(True, ls=":", alpha=0.5)
    ax2.legend(loc="upper left")

    fig.tight_layout()
    fig.savefig(out_dir / "fig3_odd_flower_and_bicyclic_q.pdf")
    plt.close(fig)
    print("F126_FIGURES_GENERATED_OK")


if __name__ == "__main__":
    main()
