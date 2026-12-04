#!/usr/bin/env python3
"""Generate 3 publication-grade vector PDF figures for Frontier F117."""

import math
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from verify_f117_corona_snf import (
    adj_complete, adj_cycle, adj_empty, adj_path, adj_bipartite,
    corona, nbhd_corona, edge_corona, L_of, Q_of, snf_diag,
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
    """(a) Iterated corona tower C_5 o K_3^{o r} multiplicity growth; (b) Unit-pivot collapse across families."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): r = 0, 1, 2, 3 for C_5 o K_3^{o r}
    rs = [0, 1, 2, 3]
    total_n = [5 * (4 ** r) for r in rs]
    mult_4 = [2 * 5 * ((4 ** r - 1) // 3) for r in rs]  # L(K_3)+I has SNF (1, 4, 4) -> two 4s per satellite copy
    unit_pivs = [total_n[i] - mult_4[i] - 2 for i in range(len(rs))]  # L(C_5) has (1,1,1,5,0) -> two non-unit (5,0)

    x = np.arange(len(rs))
    w = 0.28
    ax1.bar(x - w, total_n, w, label=r"Total order $N = 5 \cdot 4^r$", color="#2b5c8f")
    ax1.bar(x, mult_4, w, label=r"Satellite $4$-torsion ($2 \cdot 5(4^r-1)/3$)", color="#d95f02")
    ax1.bar(x + w, unit_pivs, w, label=r"Unit pivots ($s_j = 1$)", color="#1b9e77")
    ax1.set_yscale("log")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"$r={r}$" for r in rs])
    ax1.set_ylabel("Invariant-factor count (log scale)")
    ax1.set_title(r"(a) Iterated Corona Tower $L(C_5 \circ K_3^{\circ r})$ (Cor. 2.2)")
    ax1.legend(loc="upper left", frameon=True)
    ax1.grid(axis="y", alpha=0.25, linestyle="--")

    # Panel (b): Guaranteed unit-pivot collapse vs total order N on C_5 (n=5, m=5) for k=2..6
    ks = [2, 3, 4, 5, 6]
    n, m = 5, 5
    N_corona = [n * (k + 1) for k in ks]
    u_AoK = [n * k for k in ks]          # Thm 3.1: A(G o K_k) -> nk unit pivots
    u_QoE = [n * k for k in ks]          # Thm 3.1: Q(G o E_k) -> nk unit pivots
    u_AsK = [n * (k - 1) for k in ks]    # Thm 4.1: A(G * K_k) -> n(k-1) unit pivots
    u_AdK = [m * (k - 1) for k in ks]    # Thm 5.1: A(G <> K_k) -> m(k-1) unit pivots

    ax2.plot(ks, N_corona, "k--o", lw=1.6, ms=5, label=r"Total order $N = 5(k+1)$")
    ax2.plot(ks, u_AoK, "-s", color="#1b9e77", lw=2.0, ms=6, label=r"$A(C_5 \circ K_k)$ & $Q(C_5 \circ \overline{K}_k)$: $nk$ units")
    ax2.plot(ks, u_AsK, "-^", color="#7570b3", lw=2.0, ms=6, label=r"$A(C_5 \star K_k)$ & $A(C_5 \diamond K_k)$: $n(k-1)$ units")
    ax2.fill_between(ks, u_AsK, u_AoK, color="#1b9e77", alpha=0.10)
    ax2.set_xticks(ks)
    ax2.set_xlabel(r"Satellite order $k$")
    ax2.set_ylabel("Guaranteed unit pivots / order")
    ax2.set_title(r"(b) Guaranteed Unit-Pivot Collapse on $C_5$ (Thms. 3.1--5.1)")
    ax2.legend(loc="upper left", frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_corona_congruence_and_towers.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    """Exact parity-controlled 2-torsion dichotomy in edge coronas L(G <> E_k) and Q(G <> E_k) (Thm 5.1)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))
    ks = [1, 2, 3, 4, 5, 6]
    AG = adj_cycle(5)
    m = 5

    # Track exact count of invariant factors equal to 2 and count of even nonzero invariant factors
    cnt2_L, cnt2_Q, max_L, max_Q = [], [], [], []
    for k in ks:
        dL = snf_diag(L_of(edge_corona(AG, adj_empty(k))))
        dQ = snf_diag(Q_of(edge_corona(AG, adj_empty(k))))
        cnt2_L.append(dL.count(2))
        cnt2_Q.append(dQ.count(2))
        max_L.append(max(dL))
        max_Q.append(max(dQ))

    colors = ["#2b5c8f" if k % 2 == 1 else "#d95f02" for k in ks]
    x = np.arange(len(ks))
    ax1.bar(x - 0.18, cnt2_L, 0.34, color=colors, alpha=0.9, edgecolor="black", lw=0.6, label=r"$L(C_5 \diamond \overline{K}_k)$")
    ax1.bar(x + 0.18, cnt2_Q, 0.34, color=colors, alpha=0.45, edgecolor="black", lw=0.6, hatch="//", label=r"$Q(C_5 \diamond \overline{K}_k)$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"$k={k}$\n({'odd' if k%2 else 'even'})" for k in ks])
    ax1.set_ylabel(r"Multiplicity of invariant factor $s_j = 2$")
    ax1.set_title(r"(a) Exact $2$-Torsion Multiplicity in $C_5 \diamond \overline{K}_k$")
    ax1.legend(loc="upper left", frameon=True)
    ax1.grid(axis="y", alpha=0.25, linestyle="--")

    # Panel (b): Largest nonzero invariant factor vs k for P_4 <> E_k, C_5 <> E_k, K_4 <> E_k
    for label, G, col, mk in [
        (r"$L(P_4 \diamond \overline{K}_k)$", adj_path(4), "#1b9e77", "o"),
        (r"$L(C_5 \diamond \overline{K}_k)$", adj_cycle(5), "#2b5c8f", "s"),
        (r"$L(K_4 \diamond \overline{K}_k)$", adj_complete(4), "#d95f02", "^"),
    ]:
        vals = [max(snf_diag(L_of(edge_corona(G, adj_empty(k))))) for k in ks]
        ax2.plot(ks, vals, f"-{mk}", color=col, lw=1.9, ms=6, label=label)
    ax2.set_yscale("log")
    ax2.set_xticks(ks)
    ax2.set_xlabel(r"Satellite size $k$ (blue=odd $2r+1$, orange=even $2r$)")
    ax2.set_ylabel("Largest nonzero invariant factor (log)")
    ax2.set_title(r"(b) Parity-Modulated Max Invariant Factor (Thm. 5.1)")
    ax2.legend(loc="upper left", frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_parity_torsion_dichotomy.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    """Exact gcd(k, d) coprimality obstruction grid for neighborhood coronas L(G * E_k) (Thm 4.1)."""
    fig, ax = plt.subplots(figsize=(7.6, 3.7))
    families = [
        (r"$C_5$ ($d=2$)", 2, adj_cycle(5)),
        (r"$K_4$ ($d=3$)", 3, adj_complete(4)),
        (r"$K_{3,3}$ ($d=3$)", 3, adj_bipartite(3, 3)),
        (r"$K_5$ ($d=4$)", 4, adj_complete(5)),
    ]
    ks = [2, 3, 4, 5, 6, 7]
    grid = np.zeros((len(families), len(ks)), dtype=int)
    annots = []
    for i, (name, d, AG) in enumerate(families):
        row_txt = []
        for j, k in enumerate(ks):
            g = math.gcd(k, d)
            grid[i, j] = 1 if g == 1 else 0
            row_txt.append(f"gcd={g}\n" + ("2n collapse" if g == 1 else "3n coupled"))
        annots.append(row_txt)

    cmap = matplotlib.colors.ListedColormap(["#f4a582", "#92c5de"])
    ax.imshow(grid, cmap=cmap, aspect="auto", vmin=0, vmax=1)
    for i in range(len(families)):
        for j in range(len(ks)):
            ax.text(j, i, annots[i][j], ha="center", va="center", fontsize=8.0, color="#111111", fontweight="bold")
    ax.set_xticks(range(len(ks)))
    ax.set_xticklabels([f"$k={k}$" for k in ks])
    ax.set_yticks(range(len(families)))
    ax.set_yticklabels([f[0] for f in families])
    ax.set_xlabel(r"Empty satellite order $k$ in $L(G \star \overline{K}_k)$")
    ax.set_title(r"Exact Coprimality Obstruction Map for Theorem 4.1: Extra $\Delta(G)$ Decouples iff $\gcd(k, d) = 1$")
    for x in np.arange(-0.5, len(ks), 1):
        ax.axvline(x, color="white", lw=1.8)
    for y in np.arange(-0.5, len(families), 1):
        ax.axhline(y, color="white", lw=1.8)

    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_coprimality_obstruction.pdf"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("F117_FIGURES_GENERATED=True")
