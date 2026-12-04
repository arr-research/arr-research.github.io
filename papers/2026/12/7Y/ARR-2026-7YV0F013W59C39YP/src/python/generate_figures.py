#!/usr/bin/env python3
"""Generate 3 publication-grade vector PDF figures for Frontier F120."""

import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from verify_f120_signed_dn_lattice import (
    signed_L, canonical_double_cover_L, unsigned_L_and_Aneg,
    signed_cartesian_path_L, snf_diag, det_bareiss,
)

FIG_DIR = pathlib.Path(__file__).resolve().parents[2].joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "pdf.fonttype": 42,
})


def make_fig1():
    """(a) Exact switching-symmetric negative-star parabola r(n-1-r) on K_9 and K_8; (b) Odd vs even D_n 2-torsion split."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): Largest invariant factor of L(K_n, S_r^-) vs r for n=8 (even) and n=9 (odd)
    r8 = list(range(1, 7))
    s8 = [r * (7 - r) * 8 for r in r8]
    r9 = list(range(1, 8))
    s9 = [4 * r * (8 - r) * 9 for r in r9]

    ax1.plot(r9, s9, "-o", color="#2b5c8f", lw=2.0, ms=6, label=r"$L(K_9, S_r^-)$ (odd): $4r(8-r)\cdot 9$")
    ax1.plot(r8, s8, "--s", color="#d95f02", lw=2.0, ms=6, label=r"$L(K_8, S_r^-)$ (even): $r(7-r)\cdot 8$")
    ax1.set_xticks(range(1, 8))
    ax1.set_xlabel(r"Negative star size $r$ (symmetric under $r \leftrightarrow n-1-r$)")
    ax1.set_ylabel(r"Largest invariant factor $s_n$")
    ax1.set_title(r"(a) Switching-Symmetric Negative-Star Law (Thm. 4.1)")
    ax1.legend(loc="lower center", frameon=True)
    ax1.grid(alpha=0.25, linestyle="--")

    # Panel (b): Parity-controlled 2-Sylow signature across n=4..9 for (K_n, S_1^-)
    ns = [4, 5, 6, 7, 8, 9]
    top_fac = [r * (n - 1 - r) * n if n % 2 == 0 else 4 * r * (n - 1 - r) * n for n in ns for r in [1]]
    unit_cnt = [1 if n % 2 == 0 else 3 for n in ns]
    two_cnt = [2 if n % 2 == 0 else 0 for n in ns]

    x = np.arange(len(ns))
    w = 0.35
    ax2.bar(x - w / 2, unit_cnt, w, color="#1b9e77", label=r"Unit pivots ($1^3$ odd vs $1^1$ even)")
    ax2.bar(x + w / 2, two_cnt, w, color="#d95f02", label=r"Extra $2$-torsion ($0$ odd vs $2^2$ even)")
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"$K_{n}$\n({'even' if n%2==0 else 'odd'})" for n in ns])
    ax2.set_ylabel("Invariant-factor count in low block")
    ax2.set_ylim(0, 3.8)
    ax2.set_title(r"(b) $D_n$ Parity Splitting in $L(K_n, S_r^-)$ (Thms. 2.1, 4.1)")
    ax2.legend(loc="upper right", frameon=True)
    ax2.grid(axis="y", alpha=0.25, linestyle="--")

    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_neg_star_and_dn_parity.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    """Exact factor-2 canonical double-cover spanning-tree law 2*tau(Sigma~) = tau(G)*det L(Sigma) (Thm 3.1)."""
    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    specs = [
        (r"$C_4^-$", 4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, -1)]),
        (r"$C_5^-$", 5, [(0, 1, 1), (1, 2, -1), (2, 3, 1), (3, 4, 1), (0, 4, 1)]),
        (r"$\mathrm{Paw}^-$", 4, [(0, 1, 1), (1, 2, 1), (0, 2, -1), (2, 3, 1)]),
        (r"$(K_4, S_1^-)$", 4, [(i, j, -1 if (i == 0 and j == 1) else 1) for i in range(4) for j in range(i + 1, 4)]),
        (r"$(K_5, S_2^-)$", 5, [(i, j, -1 if (i == 0 and 1 <= j <= 2) else 1) for i in range(5) for j in range(i + 1, 5)]),
        (r"$(K_5, -)$", 5, [(i, j, -1) for i in range(5) for j in range(i + 1, 5)]),
    ]
    labels, naive, exact_cov = [], [], []
    for name, n, edges in specs:
        LS, _ = signed_L(n, edges)
        LG, _ = unsigned_L_and_Aneg(n, edges)
        Lcov = canonical_double_cover_L(n, edges)
        tG = 1
        for v in snf_diag(LG):
            if v > 0:
                tG *= v
        tC = 1
        for v in snf_diag(Lcov):
            if v > 0:
                tC *= v
        dL = abs(det_bareiss(LS))
        labels.append(name)
        naive.append(tG * dL)
        exact_cov.append(tC)

    x = np.arange(len(labels))
    w = 0.35
    ax.bar(x - w / 2, naive, w, color="#2b5c8f", label=r"Product $\tau(G)\det L(\Sigma)$")
    ax.bar(x + w / 2, exact_cov, w, color="#d95f02", label=r"Exact $\tau(\widetilde{\Sigma}) = \frac{1}{2}\tau(G)\det L(\Sigma)$")
    ax.set_yscale("log")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("Spanning-tree / critical-group order (log)")
    ax.set_title(r"Canonical Signed Double-Cover Factor-$2$ Law Across Unbalanced $\Sigma$ (Thm. 3.1)")
    ax.legend(loc="upper left", frameon=True)
    ax.grid(axis="y", alpha=0.25, linestyle="--")

    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_signed_double_cover.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    """Signed Chebyshev path collapse L(Sigma x P_m) on C_5^- and (K_4, S_1^-) (Theorem 5.1)."""
    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    ms = [1, 2, 3, 4]
    e_C5 = [(0, 1, 1), (1, 2, -1), (2, 3, 1), (3, 4, 1), (0, 4, 1)]
    e_K4 = [(i, j, -1 if (i == 0 and j == 1) else 1) for i in range(4) for j in range(i + 1, 4)]
    e_C4 = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, -1)]

    for label, n, edges, col, mk in [
        (r"$L(C_4^- \times P_m)$", 4, e_C4, "#1b9e77", "o"),
        (r"$L(C_5^- \times P_m)$", 5, e_C5, "#2b5c8f", "s"),
        (r"$L((K_4, S_1^-) \times P_m)$", 4, e_K4, "#d95f02", "^"),
    ]:
        max_fac = [max(snf_diag(signed_cartesian_path_L(n, edges, m))) for m in ms]
        ax.plot(ms, max_fac, f"-{mk}", color=col, lw=2.0, ms=6.5, label=label)

    ax.set_yscale("log")
    ax.set_xticks(ms)
    ax.set_xlabel(r"Balanced path length $m$ in $\Sigma \times P_m$")
    ax.set_ylabel("Largest invariant factor (log scale)")
    ax.set_title(r"Chebyshev Growth of Largest Invariant Factor in Signed Path Products (Thm. 5.1)")
    ax.legend(loc="upper left", frameon=True)
    ax.grid(alpha=0.25, linestyle="--")

    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_signed_chebyshev_paths.pdf"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("F120_FIGURES_GENERATED=True")
