#!/usr/bin/env python3
"""
Generate three publication-grade vector PDF figures for Frontier F116
(ARR-2026-4VWXFNAN3D8TQA96) directly from data/f116_exact_verification.json.
"""

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    data = json.loads(root.joinpath("data", "f116_exact_verification.json").read_text(encoding="utf-8"))
    fig_dir = root.joinpath("figures")
    fig_dir.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.0,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    # ------------------------------------------------------------------
    # Figure 1: Dimension Collapse Across Path/Cycle/Star/Clique Products
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.1))

    # Panel (a): Unit-pivot fraction across Cartesian factors on G = C_5 (n = 5)
    ms = [3, 4, 5]
    x = np.arange(len(ms))
    w = 0.20
    path_u = [5 * (m - 1) for m in ms]
    cyc_u = [5 * (m - 2) for m in ms]
    star_u = [10 for _ in ms]
    clq_u = [5 for _ in ms]
    tot_n = [5 * m for m in ms]

    ax1.bar(x - 1.5 * w, path_u, width=w, color="#1f4e79", label=r"Path $G \times P_m$: $(m-1)n$")
    ax1.bar(x - 0.5 * w, cyc_u, width=w, color="#27ae60", label=r"Cycle $G \times C_m$: $(m-2)n$")
    ax1.bar(x + 0.5 * w, star_u, width=w, color="#d35400", label=r"Star $G \times S_m$: $2n$")
    ax1.bar(x + 1.5 * w, clq_u, width=w, color="#8e44ad", label=r"Clique $G \times K_m$: $n$")
    ax1.plot(x, tot_n, "ko--", lw=1.2, ms=4.5, label=r"Full order $mn$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"m = {m}\n(mn = {5*m})" for m in ms])
    ax1.set_ylabel("Guaranteed unit pivots")
    ax1.set_ylim(0, 29)
    ax1.set_title(r"(a) Exact unit-pivot collapse on $C_5 \times H_m$ (Thms. 2.1--4.1)")
    ax1.legend(frameon=False, loc="upper left", fontsize=7.2)
    ax1.grid(axis="y", linestyle=":", alpha=0.45)

    # Panel (b): Grid adjacency nullity gcd(a+1, b+1) - 1 across P_a [] P_b
    a_vals = [2, 3, 4, 5, 6]
    b_vals = [3, 5, 7]
    mat_null = np.zeros((len(a_vals), len(b_vals)), dtype=int)
    for r in data["suite1_grids"]:
        mat_null[a_vals.index(r["a"]), b_vals.index(r["b"])] = r["nullity"]
    im = ax2.imshow(mat_null, cmap="YlOrRd", vmin=0, vmax=4, aspect="auto")
    ax2.set_xticks(range(len(b_vals)))
    ax2.set_xticklabels([f"b = {b}" for b in b_vals])
    ax2.set_yticks(range(len(a_vals)))
    ax2.set_yticklabels([f"a = {a}" for a in a_vals])
    ax2.set_title(r"(b) Grid nullity $\mathrm{nullity}(A(P_a \times P_b)) = \gcd(a{+}1, b{+}1)-1$")
    for i in range(len(a_vals)):
        for j in range(len(b_vals)):
            v = mat_null[i, j]
            col = "white" if v >= 3 else "#111111"
            ax2.text(j, i, str(v), ha="center", va="center", color=col, fontsize=9.5, fontweight="bold")
    cbar = fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.04)
    cbar.set_ticks([0, 1, 2, 3])
    cbar.set_label("Nullity")

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig1_collapse_and_grids.pdf"), bbox_inches="tight")
    plt.close(fig)

    # ------------------------------------------------------------------
    # Figure 2: Generalized Ladders L(K_a [] P_m) & Clique-Stars L(K_a [] S_m)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.1))

    # Panel (a): Growth of Chebyshev factor U_{m-1}(a+2) in L(K_a [] P_m)
    for a_val, col, mk in [(2, "#1f4e79", "o-"), (3, "#27ae60", "s-"), (4, "#d35400", "^-"), (5, "#8e44ad", "d-")]:
        rows_a = [r for r in data["suite4_ladder"] if r["a"] == a_val]
        ms_a = [r["m"] for r in rows_a]
        us_a = [r["U_val"] for r in rows_a]
        ax1.plot(ms_a, [math.log10(u) for u in us_a], mk, color=col, lw=1.7, ms=5.0, label=f"$a={a_val}$ ($U_{{m-1}}({a_val+2})$)")
    ax1.set_xticks([2, 3, 4, 5])
    ax1.set_xlabel(r"Path length $m$")
    ax1.set_ylabel(r"$\log_{10}(U_{m-1}(a+2))$")
    ax1.set_title(r"(a) Generalized ladder critical factor $U_{m-1}(a+2)$ (Thm. 5.1(ii))")
    ax1.legend(frameon=False, loc="upper left", fontsize=7.8)
    ax1.grid(True, linestyle=":", alpha=0.45)

    # Panel (b): Showcase profiles for Rook's graph K_3 [] K_4 (A, L, Q) and K_4 [] S_5 (L)
    s5 = {r["label"]: r["snf"] for r in data["suite5_showcase"]}
    prof_specs = [
        ("K_3 [] K_4, A", r"$K_3 \times K_4,\ A$", "#1f4e79", "o-"),
        ("K_3 [] K_4, L", r"$K_3 \times K_4,\ L$", "#27ae60", "s-"),
        ("K_3 [] K_4, Q", r"$K_3 \times K_4,\ Q$", "#c0392b", "^-"),
        ("K_4 [] S_5, L", r"$K_4 \times S_5,\ L$", "#8e44ad", "d-"),
    ]
    for key, lbl, col, fmt in prof_specs:
        nz = [v for v in s5[key] if v > 0]
        xnorm = np.linspace(0.0, 1.0, len(nz))
        ax2.plot(xnorm, [math.log10(v) for v in nz], fmt, color=col, lw=1.6, ms=4.5, label=lbl)
    ax2.set_xlabel(r"Normalized nonzero factor index $j / \mathrm{rank}$")
    ax2.set_ylabel(r"$\log_{10}(s_j)$")
    ax2.set_title(r"(b) Rectangular Rook ($A, L, Q$) & clique-star profiles")
    ax2.legend(frameon=False, loc="upper left", fontsize=7.6)
    ax2.grid(True, linestyle=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig2_ladders_and_rook.pdf"), bbox_inches="tight")
    plt.close(fig)

    # ------------------------------------------------------------------
    # Figure 3: Torus C_5 [] C_4, K_4 [] K_6, and Rook's Graph Critical Orders
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.1))

    # Panel (a): Nonzero SNF staircases of K_4 [] K_6 (L), C_5 [] C_4 (L), and K_3 [] P_4 (L)
    stair_specs = [
        ("K_4 [] K_6, L", r"$K_4 \times K_6,\ L$ ($n{=}24$)", "#1f4e79", "o-"),
        ("C_5 [] C_4, L (Torus)", r"$C_5 \times C_4,\ L$ ($n{=}20$)", "#c0392b", "s-"),
        ("K_3 [] P_4, L", r"$K_3 \times P_4,\ L$ ($n{=}12$)", "#27ae60", "^-"),
    ]
    for key, lbl, col, fmt in stair_specs:
        nz = [v for v in s5[key] if v > 0]
        ax1.plot(range(1, len(nz) + 1), [math.log10(v) for v in nz], fmt, color=col, lw=1.6, ms=4.5, label=lbl)
    ax1.set_xlabel(r"Nonzero invariant factor index $j$")
    ax1.set_ylabel(r"$\log_{10}(s_j(L))$")
    ax1.set_title(r"(a) Exact Laplacian SNFs: Rook, Torus, and Generalized Ladder")
    ax1.legend(frameon=False, loc="upper left", fontsize=7.8)
    ax1.grid(True, linestyle=":", alpha=0.45)

    # Panel (b): Spanning-tree count log10(kappa(K_a [] K_b)) = log10(|K(K_a [] K_b)|) over 2<=a,b<=5
    # Exact formula: kappa(K_a [] K_b) = (a+b)^{(a-1)(b-1)} * a^{a-2} * b^{b-2}
    grid_k = np.zeros((4, 4))
    for i, a in enumerate(range(2, 6)):
        for j, b in enumerate(range(2, 6)):
            kap = ((a + b) ** ((a - 1) * (b - 1))) * (a ** (a - 2)) * (b ** (b - 2))
            grid_k[i, j] = math.log10(kap)
    im2 = ax2.imshow(grid_k, cmap="YlGnBu", aspect="auto")
    ax2.set_xticks(range(4))
    ax2.set_xticklabels([f"b = {b}" for b in range(2, 6)])
    ax2.set_yticks(range(4))
    ax2.set_yticklabels([f"a = {a}" for a in range(2, 6)])
    ax2.set_title(r"(b) Rook critical group order $\log_{10}|K(K_a \times K_b)|$")
    for i in range(4):
        for j in range(4):
            val = grid_k[i, j]
            col = "white" if val > 10.0 else "#111111"
            ax2.text(j, i, f"{val:.1f}", ha="center", va="center", color=col, fontsize=8.5, fontweight="bold")
    cbar2 = fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)
    cbar2.set_label(r"$\log_{10} |K(K_a \times K_b)|$")

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig3_torus_and_critical_orders.pdf"), bbox_inches="tight")
    plt.close(fig)
    print("F116_FIGURES_GENERATED=True")


if __name__ == "__main__":
    main()
