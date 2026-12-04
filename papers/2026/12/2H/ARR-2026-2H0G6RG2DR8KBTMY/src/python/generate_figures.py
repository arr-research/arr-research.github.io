#!/usr/bin/env python3
"""Generate 3 publication-grade vector PDF figures for Frontier F125."""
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

    # Figure 1: Universal Seidel Cyclicity — Pell P_{k-1} (m_j=1) & Every-Third Fibonacci F_{3k-1} (m_j=2)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    ks = np.arange(1, 11)
    pell = [0, 1]
    for _ in range(10):
        pell.append(2 * pell[-1] + pell[-2])
    pell_vals = [pell[k - 1] for k in ks]

    kf = np.arange(1, 8)
    fib = [0, 1]
    for _ in range(25):
        fib.append(fib[-1] + fib[-2])
    fib3_vals = [fib[3 * k - 1] for k in kf]

    ax1.semilogy(ks[1:], pell_vals[1:], "o-", color="#1b4f72", lw=2.0, ms=6, label=r"$m_j=1$: $P_{k-1}$ (Pell)")
    ax1.semilogy(kf, fib3_vals, "s-", color="#b03a2e", lw=2.0, ms=6, label=r"$m_j=2$: $F_{3k-1}$ (Fibonacci)")
    ax1.set_title(r"(a) Exact Cyclic Seidel Top Factor $\Delta_S(m^k)$")
    ax1.set_xlabel(r"Number of alternating twin blocks $k$")
    ax1.set_ylabel(r"$|\det S(G)| = s_n(S(G))$ (log scale)")
    ax1.grid(True, which="both", ls=":", alpha=0.5)
    ax1.legend(loc="upper left")

    # (b) Exact cyclic Seidel top factor across diverse multi-stage signatures
    labels = ["[2,1]", "[3,2]", "[2,2,2,1]", "[3,2,2,3]", "[2,1,3,2,2,2]", "[1,3,3,4,2,2,4,3]"]
    vals = [2, 8, 34, 233, 1283, 129467]
    xpos = np.arange(len(labels))
    bars = ax2.bar(xpos, vals, color="#2e86c1", edgecolor="#1b4f72", width=0.6)
    ax2.set_yscale("log")
    ax2.set_xticks(xpos)
    ax2.set_xticklabels(labels, rotation=22, ha="right")
    ax2.set_title(r"(b) Continuant Law $\Delta_S(m_1,\dots,m_k)$")
    ax2.set_ylabel(r"Exact $|\det S(G)|$ (all $s_1=\dots=s_{n-1}=1$)")
    ax2.grid(True, axis="y", ls=":", alpha=0.5)
    for b, v in zip(bars, vals):
        ax2.text(b.get_x() + b.get_width() / 2, v * 1.18, str(v), ha="center", va="bottom", fontsize=7.8)

    fig.tight_layout()
    fig.savefig(out_dir / "fig1_threshold_seidel_continuant.pdf")
    plt.close(fig)

    # Figure 2: Adjacency SNF Invariance (Theorem 3.1) & Twin-Module Core Collapse (Theorem 2.1)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    # (a) Compare n vs rank(A) vs nullity(A) as a_j scales for fixed b=(2,3)
    a_scales = np.arange(1, 7)
    n_vals = [2 * a + 5 for a in a_scales]
    rank_vals = [7 for _ in a_scales]  # B + r = 5 + 2 = 7 invariant!
    null_vals = [2 * a - 2 for a in a_scales]
    ax1.plot(a_scales, n_vals, "o-", color="#34495e", lw=2, label=r"Order $n = 2a + 5$")
    ax1.plot(a_scales, rank_vals, "s-", color="#1e8449", lw=2.2, label=r"$\operatorname{rank}(A) = B + r = 7$ (invariant)")
    ax1.plot(a_scales, null_vals, "^--", color="#d35400", lw=2, label=r"$\operatorname{nullity}(A) = 2a - 2$")
    ax1.set_title(r"(a) Theorem 3.1: $a_j$-Invariance on $T((a,2),(a,3))$")
    ax1.set_xlabel(r"Independent-block size $a$")
    ax1.set_ylabel("Dimension count")
    ax1.grid(True, ls=":", alpha=0.5)
    ax1.legend(loc="upper left")

    # (b) Core dimension collapse in Theorem 2.1 across modular blowups
    m_names = ["P4[2,3,3,2]", "P4[3,2,4,3]", "C5[2,2,3,1,3]", "C5[3,4,2,2,3]", "Paw[3,3,2,4]"]
    n_full = [10, 12, 11, 14, 12]
    k_AS = [4, 4, 5, 5, 4]
    k_D = [6, 6, 7, 8, 6]
    k_L = [8, 8, 9, 10, 8]
    x = np.arange(len(m_names))
    w = 0.2
    ax2.bar(x - 1.5 * w, n_full, w, label=r"Full order $n$", color="#7f8c8d")
    ax2.bar(x - 0.5 * w, k_AS, w, label=r"$A, S$ core ($k$)", color="#1f618d")
    ax2.bar(x + 0.5 * w, k_D, w, label=r"$D$ core ($k+b_0$)", color="#b7950b")
    ax2.bar(x + 1.5 * w, k_L, w, label=r"$L$ core ($k+b_{\geq 2}$)", color="#922b21")
    ax2.set_xticks(x)
    ax2.set_xticklabels(m_names, rotation=18, ha="right")
    ax2.set_title("(b) Theorem 2.1: Twin-Module Core Collapse")
    ax2.set_ylabel("Reduced core dimension")
    ax2.grid(True, axis="y", ls=":", alpha=0.5)
    ax2.legend(loc="upper left", ncol=2, fontsize=7.5)

    fig.tight_layout()
    fig.savefig(out_dir / "fig2_adjacency_and_twin_collapse.pdf")
    plt.close(fig)

    # Figure 3: Complete Split Distance SNF Phase Map & Unique Singularity Locus (Theorem 5.1)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    A_grid = np.arange(1, 8)
    B_grid = np.arange(1, 8)
    Z = np.zeros((len(A_grid), len(B_grid)), dtype=int)
    for i, a in enumerate(A_grid):
        for j, b in enumerate(B_grid):
            Z[i, j] = abs((a - 2) * (b - 2) - 2)
    im = ax1.imshow(Z, origin="lower", cmap="YlGnBu", aspect="equal")
    ax1.set_xticks(np.arange(len(B_grid)))
    ax1.set_xticklabels(B_grid)
    ax1.set_yticks(np.arange(len(A_grid)))
    ax1.set_yticklabels(A_grid)
    ax1.set_xlabel(r"Clique size $b$")
    ax1.set_ylabel(r"Independent-set size $a$")
    ax1.set_title(r"(a) Split Factor $\delta(a,b) = |(a-2)(b-2)-2|$")
    for i in range(len(A_grid)):
        for j in range(len(B_grid)):
            txt = "0*" if Z[i, j] == 0 else str(Z[i, j])
            col = "red" if Z[i, j] == 0 else ("white" if Z[i, j] >= 12 else "black")
            weight = "bold" if Z[i, j] == 0 else "normal"
            ax1.text(j, i, txt, ha="center", va="center", color=col, fontsize=8.5, fontweight=weight)

    # (b) Mod-2 Distance odd-factor parity split (odd b vs even b) at a = 5
    bs = np.arange(1, 8)
    units = [b + 1 if b % 2 == 1 else b for b in bs]
    twos = [5 - 2 if b % 2 == 1 else 5 - 1 for b in bs]
    ax2.bar(bs - 0.18, units, 0.35, color="#1f618d", label=r"Unit factors ($1^{b+1}$ odd $b$, $1^b$ even $b$)")
    ax2.bar(bs + 0.18, twos, 0.35, color="#ca6f1e", label=r"Factor-$2$ multiplicity ($2^{a-2}$ vs $2^{a-1}$)")
    ax2.set_xticks(bs)
    ax2.set_xlabel(r"Clique size $b$ (fixed $a = 5$)")
    ax2.set_ylabel("Invariant-factor multiplicity")
    ax2.set_title(r"(b) Mod-$2$ Parity Shift in $\mathrm{SNF}(D(K_b \vee \overline{K}_5))$")
    ax2.grid(True, axis="y", ls=":", alpha=0.5)
    ax2.legend(loc="upper left", fontsize=7.6)

    fig.tight_layout()
    fig.savefig(out_dir / "fig3_split_distance_singularity.pdf")
    plt.close(fig)
    print("F125_FIGURES_GENERATED_OK")


if __name__ == "__main__":
    main()
