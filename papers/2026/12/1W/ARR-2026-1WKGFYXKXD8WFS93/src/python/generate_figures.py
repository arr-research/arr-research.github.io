#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF figures for Frontier F109
(ARR-2026-1WKGFYXKXD8WFS93): Universal Integral Smith Normal Forms of Distance
Matrices under Cartesian Products, Cut-Vertex Decompositions, and Cyclic-Gromov
Arrowhead Reduction.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def setup_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def make_fig1(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): Exponential ambient order N vs linear wedge core order M
    ks = list(range(2, 9))
    for label, q, color, ls, mk in [
        (r"Hypercube $Q_k$", 2, "#1f5a8a", "-", "o"),
        (r"Hamming $H(k,3)$", 3, "#c04c2f", "-", "s"),
        (r"Hamming $H(k,4)$", 4, "#2d7d46", "-", "^"),
    ]:
        N_vals = [q ** k for k in ks]
        M_vals = [1 + k * (q - 1) for k in ks]
        ax1.semilogy(ks, N_vals, color=color, linestyle=ls, marker=mk, ms=4.5, lw=1.7, label=f"{label}: ambient $N$")
        ax1.semilogy(ks, M_vals, color=color, linestyle="--", marker=mk, ms=3.5, lw=1.3, alpha=0.75, label=f"{label}: core $M$")

    ax1.set_xlabel(r"Cartesian product dimension $k$")
    ax1.set_ylabel(r"Matrix dimension (log scale)")
    ax1.set_title(r"(a) Theorem 2.1: Exponential $N = q^k$ vs.\ Linear Core $M$")
    ax1.grid(True, which="both", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.0, ncol=1)

    # Panel (b): Exact sparsity pattern of (E_6 \otimes E_5) D(G_asym6 [] G_house) (E_6 \otimes E_5)^T
    # Permute indices so support [0..9] is top-left and zero block [10..29] is bottom-right
    mat = np.zeros((30, 30), dtype=int)
    # Border row/col 0 (distances to root): entries 1..9 nonzero
    mat[0, 1:10] = 1
    mat[1:10, 0] = 1
    # Block 1: Gromov(G_asym6) is 5x5 on indices 1..5
    mat[1:6, 1:6] = 2
    # Block 2: Gromov(G_house) is 4x4 on indices 6..9
    mat[6:10, 6:10] = 3
    cmap = matplotlib.colors.ListedColormap(["#f7f8fa", "#1f5a8a", "#c04c2f", "#2d7d46"])
    ax2.imshow(mat, cmap=cmap, interpolation="nearest", aspect="equal")
    ax2.axhline(9.5, color="#222222", lw=1.2, ls="--")
    ax2.axvline(9.5, color="#222222", lw=1.2, ls="--")
    ax2.text(19.5, 19.5, r"$0_{20 \times 20}$" + "\n(exact zero block\nover $\\mathbb{Z}$)",
             ha="center", va="center", fontsize=9.2, color="#333333",
             bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#aaaaaa", lw=0.8))
    ax2.text(3.0, 3.0, r"$\widetilde{D}(G_1)$", ha="center", va="center", fontsize=8.0, color="white", fontweight="bold")
    ax2.text(7.5, 7.5, r"$\widetilde{D}(G_2)$", ha="center", va="center", fontsize=7.5, color="white", fontweight="bold")
    ax2.set_xlabel(r"Permuted unimodular basis index")
    ax2.set_ylabel(r"Permuted unimodular basis index")
    ax2.set_title("(b) Unimodular Congruence on " + r"$G_{\mathrm{asym6}}$" + " \u25a1 " + r"$G_{\mathrm{house}}$" + r" ($30 \to 10$)")
    ax2.set_xticks([0, 5, 9, 15, 20, 29])
    ax2.set_yticks([0, 5, 9, 15, 20, 29])

    fig.tight_layout()
    fig.savefig(fig_dir / "fig1_cart_wedge_compression.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig2(fig_dir: Path, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): Top invariant factor s_max = b*q*(q-1) for uniform Hamming/block graphs
    bs = list(range(2, 11))
    for q, color, mk in [(2, "#1f5a8a", "o"), (3, "#c04c2f", "s"), (4, "#2d7d46", "^"), (5, "#7b4397", "D")]:
        smax = [b * q * (q - 1) for b in bs]
        ax1.plot(bs, smax, color=color, marker=mk, lw=1.8, ms=4.8, label=rf"$q = {q}$: $s_{{\max}} = {q*(q-1)}b$")
    ax1.set_xlabel(r"Number of clique blocks / Hamming dimension $b$")
    ax1.set_ylabel(r"Largest nonzero invariant factor $s_{\max}$")
    ax1.set_title(r"(a) Uniform Block \& Hamming Law: $s_{\max} = bq(q-1)$")
    ax1.grid(True, alpha=0.25, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Heterogeneous block-graph invariant factors directly from f109_exact_verification.json
    s3_map = {row["case"]: row["non1"] for row in data["suite3"] if row["case"].startswith("BlockGraph_")}
    wanted = [
        ("BlockGraph_(2, 4)", r"$(2,4)$"),
        ("BlockGraph_(2, 4, 4)", r"$(2,4,4)$"),
        ("BlockGraph_(3, 6, 9)", r"$(3,6,9)$"),
        ("BlockGraph_(2, 3, 4, 6)", r"$(2,3,4,6)$"),
        ("BlockGraph_(4, 6, 8, 12)", r"$(4,6,8,12)$"),
        ("BlockGraph_(4, 4, 6, 6, 12)", r"$(4,4,6,6,12)$"),
    ]
    xs = np.arange(len(wanted))
    s_top = [s3_map[k][-1] for k, _ in wanted]
    s_pen = [s3_map[k][-2] if len(s3_map[k]) >= 2 else 1 for k, _ in wanted]
    w = 0.36
    b1 = ax2.bar(xs - w / 2, s_pen, width=w, color="#5a8bbd", edgecolor="#1f5a8a", lw=0.8, label=r"Penultimate factor $d_{b-2}$")
    b2 = ax2.bar(xs + w / 2, s_top, width=w, color="#d96b43", edgecolor="#8c2d19", lw=0.8, label=r"Top factor $S / \prod_{i=1}^{b-2} d_i$")
    ax2.set_yscale("log")
    ax2.set_xticks(xs)
    ax2.set_xticklabels([lbl for _, lbl in wanted], rotation=20, ha="right")
    ax2.set_ylabel(r"Invariant factor value (log scale)")
    ax2.set_title(r"(b) Theorem 3.1: Heterogeneous Block-Graph Torsion")
    ax2.grid(True, axis="y", which="both", alpha=0.22, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    for rect, val in zip(b2, s_top):
        ax2.text(rect.get_x() + rect.get_width() / 2, val * 1.15, str(val), ha="center", va="bottom", fontsize=7.6)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig2_arrowhead_block_hamming.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig3(fig_dir: Path, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): 2D Even Torus C_{2s} [] C_{2s} exact rank vs nullity collapse
    ss = list(range(2, 11))
    N_tot = [(2 * s) ** 2 for s in ss]
    rank_vals = [2 * s + 1 for s in ss]
    null_vals = [n - r for n, r in zip(N_tot, rank_vals)]
    ax1.plot(ss, N_tot, color="#333333", marker="o", lw=1.7, ms=4.5, label=r"Ambient order $N = 4s^2$")
    ax1.plot(ss, null_vals, color="#c04c2f", marker="s", lw=1.7, ms=4.5, ls="--", label=r"Exact nullity $4s^2 - 2s - 1$")
    ax1.plot(ss, rank_vals, color="#1f5a8a", marker="^", lw=1.9, ms=5.0, label=r"Nonzero rank $2s + 1$ (tree $T_{2s+1}$)")
    ax1.fill_between(ss, rank_vals, N_tot, color="#c04c2f", alpha=0.09)
    ax1.set_xlabel(r"Even-cycle half-length $s$ in $C_{2s}$" + " \u25a1 " + r"$C_{2s}$")
    ax1.set_ylabel(r"Dimension / rank")
    ax1.set_title(r"(a) Theorem 4.1(i): Even-Torus Collapse to Tree Core")
    ax1.grid(True, alpha=0.25, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Odd-cycle determinant r(r+1) vs cofactor 2r+1 & mixed block-cactus Table 1
    rs = list(range(1, 11))
    dets = [r * (r + 1) for r in rs]
    cofs = [2 * r + 1 for r in rs]
    ax2.plot(rs, dets, color="#2d7d46", marker="o", lw=1.9, ms=4.8, label=r"Odd cycle $|\det D(C_{2r+1})| = r(r+1)$")
    ax2.plot(rs, cofs, color="#7b4397", marker="s", lw=1.8, ms=4.6, ls="--", label=r"Gromov cofactor $|\mathrm{cof}\,D(C_{2r+1})| = 2r+1$")
    # Annotate Bezout identity 4*r(r+1) + 1 = (2r+1)^2
    ax2.text(
        5.5, 82,
        r"$4r(r+1) + 1 = (2r+1)^2$" + "\n" + r"$\Longrightarrow \gcd(r(r+1),\, 2r+1) = 1$",
        ha="center", va="center", fontsize=8.5,
        bbox=dict(boxstyle="round,pad=0.35", fc="#f7f5fb", ec="#7b4397", lw=0.9),
    )
    ax2.set_xlabel(r"Odd-cycle parameter $r$ ($m = 2r+1$)")
    ax2.set_ylabel(r"Exact integer invariant")
    ax2.set_title(r"(b) Theorem 4.1(ii): Coprime Odd-Cycle Arrowhead Pair")
    ax2.grid(True, alpha=0.25, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig3_cycles_tori_cactus.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    setup_style()
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "data" / "f109_exact_verification.json").read_text(encoding="utf-8"))
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir)
    make_fig2(fig_dir, data)
    make_fig3(fig_dir, data)
    print("F109_FIGURES_GENERATED=True")


if __name__ == "__main__":
    main()
