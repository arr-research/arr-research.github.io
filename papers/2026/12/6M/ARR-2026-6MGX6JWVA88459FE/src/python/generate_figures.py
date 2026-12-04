#!/usr/bin/env python3
"""Generate 3 publication-grade vector PDF figures for Frontier F127."""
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
        "legend.fontsize": 8.4,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
    })

    # Figure 1: 4-Periodic Adjacency SNF across k=1..8 for K_4 and K_5
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    ks = np.arange(1, 9)
    # K_4 (n=4, m=6, c_b=0, c_o=1): non-unit 2-factors and nullity vs k
    k4_twos = [0 if k % 2 == 1 else (2 if k % 4 == 2 else 0) for k in ks]
    k4_zeros = [0 if k % 2 == 1 else (2 if k % 4 == 2 else 4) for k in ks]
    w = 0.34
    ax1.bar(ks - w / 2, k4_twos, w, label=r"$2$-factors (torsion)", color="#b03a2e")
    ax1.bar(ks + w / 2, k4_zeros, w, label=r"$0$-factors (nullity)", color="#1f618d")
    ax1.set_xticks(ks)
    ax1.set_title(r"(a) Mod-$4$ Periodicity of $A(\mathrm{Sub}_k(K_4))$")
    ax1.set_xlabel(r"Subdivision parameter $k$")
    ax1.set_ylabel("Invariant-factor count")
    ax1.grid(True, axis="y", ls=":", alpha=0.5)
    ax1.legend(loc="upper left")

    # (b) Unit-factor rank growth across K_3, K_4, K_5 for k=1..6
    ks6 = np.arange(1, 7)
    for label, n, m, c_b, c_o, col, mk in [
        (r"$K_3$ ($n=3,m=3$)", 3, 3, 0, 1, "#1e8449", "^-"),
        (r"$K_4$ ($n=4,m=6$)", 4, 6, 0, 1, "#1f618d", "o-"),
        (r"$K_5$ ($n=5,m=10$)", 5, 10, 0, 1, "#b03a2e", "s-"),
    ]:
        ones_cnt = []
        for k in ks6:
            if k % 2 == 1:
                ones_cnt.append((k - 1) * m + (n - 1))
            elif k % 4 == 2:
                ones_cnt.append((k - 2) * m + 2 * (n - c_b - c_o))
            else:
                ones_cnt.append((k - 2) * m + 2 * (n - (c_b + c_o)))
        ax2.plot(ks6, ones_cnt, mk, color=col, lw=2.0, ms=6, label=label)
    ax2.set_xticks(ks6)
    ax2.set_title(r"(b) Unit-Factor Multiplicity $1^u$ in $A(\mathrm{Sub}_k(G))$")
    ax2.set_xlabel(r"Subdivision parameter $k$")
    ax2.set_ylabel(r"Count of $1$-factors")
    ax2.grid(True, ls=":", alpha=0.5)
    ax2.legend(loc="upper left")

    fig.tight_layout()
    fig.savefig(out_dir / "fig1_subdivision_adj_periodicity.pdf")
    plt.close(fig)

    # Figure 2: Universal Laplacian k-Subdivision Scaling (Theorem 3.2)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    ks = np.arange(1, 7)
    # Top invariant factor s_{N-c}(L(Sub_k(G))) = k * top(L(G))
    for lbl, top0, col, mk in [
        (r"$\mathrm{Sub}_k(K_3)$ ($3k$)", 3, "#1f618d", "o-"),
        (r"$\mathrm{Sub}_k(K_5)$ ($5k$)", 5, "#1e8449", "^-"),
        (r"$\mathrm{Sub}_k(\Theta_{222}+e)$ ($10k$)", 10, "#b03a2e", "s-"),
    ]:
        ax1.plot(ks, [top0 * k for k in ks], mk, color=col, lw=2.0, ms=6, label=lbl)
    ax1.set_xticks(ks)
    ax1.set_title(r"(a) Exact Linear Cycle Scaling $k \cdot s_{r}(L(G))$")
    ax1.set_xlabel(r"Subdivision parameter $k$")
    ax1.set_ylabel(r"Top nonzero factor of $L(\mathrm{Sub}_k(G))$")
    ax1.grid(True, ls=":", alpha=0.5)
    ax1.legend(loc="upper left")

    # (b) Multiplicity comparison of non-unit factors in L(Sub_3(K_5)) vs L(K_5)
    vals = [1, 3, 5, 15, 0]
    cats = ["1", "3", "5", "15", "0"]
    k5_base = [1, 0, 3, 0, 1]
    k5_sub3 = [18, 3, 0, 3, 1]
    x = np.arange(len(cats))
    w = 0.35
    ax2.bar(x - w / 2, k5_base, w, label=r"$L(K_5)$ ($N=5$)", color="#7f8c8d")
    ax2.bar(x + w / 2, k5_sub3, w, label=r"$L(\mathrm{Sub}_3(K_5))$ ($N=25$)", color="#1f618d")
    ax2.set_xticks(x)
    ax2.set_xticklabels(cats)
    ax2.set_title(r"(b) Factor Shift $(1,5^3) \to (1^{18}, 3^3, 15^3)$ ($\beta_1=6$)")
    ax2.set_xlabel("Invariant factor")
    ax2.set_ylabel("Multiplicity")
    ax2.grid(True, axis="y", ls=":", alpha=0.5)
    ax2.legend(loc="upper right")

    fig.tight_layout()
    fig.savefig(out_dir / "fig2_subdivision_laplacian_scaling.pdf")
    plt.close(fig)

    # Figure 3: Signless Laplacian Parity Dichotomy (Even vs Odd k) & B^T B Contrast
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    ks = np.arange(1, 7)
    # Odd vs even k top factor for Q(Sub_k(C4+e)) (top Q(C4+e)=4, Q(G) odd k -> 4k, even k -> 8k)
    top_q_c4e = [8 * k if k % 2 == 0 else 4 * k for k in ks]
    top_q_k3 = [3 * k if k % 2 == 0 else 4 for k in ks]
    ax1.plot(ks, top_q_c4e, "o-", color="#b03a2e", lw=2.0, ms=6, label=r"$C_4+e$ ($4k$ odd vs $8k$ even)")
    ax1.plot(ks, top_q_k3, "s--", color="#1f618d", lw=2.0, ms=6, label=r"$K_3$ ($4$ invariant odd vs $3k$ even)")
    ax1.set_xticks(ks)
    ax1.set_title(r"(a) Theorem 4.1: Odd-$k$ Rigidity vs Even-$k$ Switch")
    ax1.set_xlabel(r"Subdivision parameter $k$")
    ax1.set_ylabel(r"Top nonzero factor of $Q(\mathrm{Sub}_k(G))$")
    ax1.grid(True, ls=":", alpha=0.5)
    ax1.legend(loc="upper left")

    # (b) Top nonzero invariant factor contrast: Q(G)=B B^T vs B^T B = A(L(G))+2I
    gnames = [r"$K_2$", r"$K_3$", r"$K_4$", r"$K_5$", r"$K_3\sqcup K_4$"]
    top_Q = [1, 4, 12, 24, 12]
    top_BTB = [2, 4, 2, 4, 4]
    x = np.arange(len(gnames))
    w = 0.35
    ax2.bar(x - w / 2, top_Q, w, label=r"$\mathrm{top}(Q(G)) = \mathrm{top}(B B^T)$", color="#1e8449")
    ax2.bar(x + w / 2, top_BTB, w, label=r"$\mathrm{top}(A(\mathcal{L}(G)) + 2I) = \mathrm{top}(B^T B)$", color="#d35400")
    ax2.set_xticks(x)
    ax2.set_xticklabels(gnames)
    ax2.set_title(r"(b) Vertex $Q(G)$ vs Edge-Line Dual $B^T B$ Top Factors")
    ax2.set_ylabel("Top nonzero invariant factor")
    ax2.grid(True, axis="y", ls=":", alpha=0.5)
    ax2.legend(loc="upper right", fontsize=7.8)

    fig.tight_layout()
    fig.savefig(out_dir / "fig3_signless_parity_and_dual_contrast.pdf")
    plt.close(fig)
    print("F127_FIGURES_GENERATED_OK")


if __name__ == "__main__":
    main()
