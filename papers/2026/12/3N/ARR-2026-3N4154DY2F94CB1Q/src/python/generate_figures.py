#!/usr/bin/env python3
"""Generate 3 vector PDF figures for F137 from f137_exact_verification.json."""
from __future__ import annotations

import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
FIG_DIR = ROOT.joinpath("figures")
DATA_JSON = ROOT.joinpath("data", "f137_exact_verification.json")


def fig1_spoke_companion_schema() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.9))
    ax = axes[0]
    ax.set_title(r"(a) Unit-Spoke Elimination and $2(j+k)$-Companion Collapse on $I(n, j, k)$", fontsize=8.9, fontweight="bold")
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)

    b1 = patches.FancyBboxPatch((0.5, 2.75), 3.7, 1.8, boxstyle="round,pad=0.12", fc="#DCE8F7", ec="#2C5AA0", lw=1.6)
    b2 = patches.FancyBboxPatch((5.8, 2.75), 3.7, 1.8, boxstyle="round,pad=0.12", fc="#FBE5D6", ec="#C55A11", lw=1.6)
    ax.add_patch(b1)
    ax.add_patch(b2)
    ax.text(2.35, 3.65, "$2n \\times 2n$ Block Circulant\n$A, L, Q$ of $I(n, j, k)$\nunit spokes $\\pm I_n$",
            ha="center", va="center", fontsize=8.1, fontweight="bold")
    ax.text(7.65, 3.65, "$2(j+k) \\times 2(j+k)$ Companion\n$C_{op}(j, k)^n - I_{2(j+k)}$\n$O(\\log n)$ matrix power",
            ha="center", va="center", fontsize=8.1, fontweight="bold")
    ax.annotate("", xy=(5.75, 3.65), xytext=(4.25, 3.65), arrowprops=dict(arrowstyle="->", lw=2.0, color="#333333"))
    ax.text(5.0, 3.85, r"$\mathrm{GL}_{2n}(\mathbf{Z})$", ha="center", va="bottom", fontsize=8.2)

    ax.text(5.0, 1.25,
            r"$A(I(n,j,k)) \sim_{\mathbb{Z}} I_n \oplus (C_n(j)C_n(k) - I_n)$" + "\n" +
            r"$L(I(n,j,k)) \sim_{\mathbb{Z}} I_{2n - 2(j+k)} \oplus (C_L^n - I_{2(j+k)})$" + "\n" +
            r"$L \sim_{\mathbb{Z}} Q \Leftrightarrow v_2(n) > v_2(j) = v_2(k)$",
            ha="center", va="center", fontsize=8.0,
            bbox=dict(boxstyle="round,pad=0.35", fc="#F7F7F7", ec="#888888", lw=0.9))

    ax2 = axes[1]
    ax2.set_title(r"(b) Verified Top Torsion Factor Growth in $\mathrm{GP}(n, 2)$ ($6 \times 6$ Core)", fontsize=9.0, fontweight="bold")
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    ns = [5, 6, 7, 8, 9, 10, 11, 12]
    top_L = [data["gpn2_series"][str(n)]["top_L"] for n in ns]
    top_Q = [data["gpn2_series"][str(n)]["top_Q"] for n in ns]
    x = np.arange(len(ns))
    w = 0.35
    ax2.bar(x - w/2, top_L, width=w, color="#2C5AA0", label=r"Max finite factor of $L(\mathrm{GP}(n,2))$")
    ax2.bar(x + w/2, top_Q, width=w, color="#C55A11", label=r"Max factor of $Q(\mathrm{GP}(n,2))$")
    ax2.set_yscale("log")
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"n={n}" for n in ns], fontsize=7.6)
    ax2.set_ylabel("Largest Finite Invariant Factor", fontsize=8.5)
    ax2.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_spoke_companion_schema.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig2_bipartite_reciprocal() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.85))
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    ax = axes[0]
    ax.set_title(r"(a) Exact Bipartiteness Condition $v_2(n) > v_2(j) = v_2(k)$ ($L \sim_{\mathbb{Z}} Q$)", fontsize=8.8, fontweight="bold")
    bseries = data["bipartite_series"]
    cats = [
        f"{'GP' if r['j']==1 else 'I'}({r['n']},{r['k']})\nv2:{(r['n']&-r['n']).bit_length()-1},{(r['j']&-r['j']).bit_length()-1},{(r['k']&-r['k']).bit_length()-1}"
        if r["j"] == 1
        else f"I({r['n']},{r['j']},{r['k']})\nv2:{(r['n']&-r['n']).bit_length()-1},{(r['j']&-r['j']).bit_length()-1},{(r['k']&-r['k']).bit_length()-1}"
        for r in bseries
    ]
    bip = [r["bip"] for r in bseries]
    cols = ["#C55A11" if b == 0 else "#2E7D32" for b in bip]
    x = np.arange(len(cats))
    ax.bar(x, [1 if b else 0.45 for b in bip], width=0.52, color=cols)
    ax.set_xticks(x)
    ax.set_xticklabels(cats, fontsize=7.2)
    ax.set_yticks([0.45, 1.0])
    ax.set_yticklabels(["Non-bipartite\n($Q$ nonsingular)", "Bipartite\n($L \\sim_{\\mathbb{Z}} Q$)"], fontsize=7.5)
    ax.set_ylim(0, 1.25)
    for i, b in enumerate(bip):
        ax.text(x[i], (1.03 if b else 0.48), r"$L \sim_{\mathbb{Z}} Q$" if b else r"$Q \not\sim_{\mathbb{Z}} L$", ha="center", fontsize=7.4, fontweight="bold")
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) $n$-Independent Core Dimension $2(j+k)$ Across Large $n$", fontsize=9.0, fontweight="bold")
    ns_large = data["core_orders"]
    ambient = [2 * n for n in ns_large]
    core = [
        data["large_n_cores"][f"GP({n},2)"]["core_dim"]
        if f"GP({n},2)" in data["large_n_cores"]
        else data["showcases"][f"GP({n},2)"]["core_dim"]
        for n in ns_large
    ]
    xl = np.arange(len(ns_large))
    w = 0.35
    ax2.bar(xl - w/2, ambient, width=w, color="#78909C", label=r"Ambient order $2n$")
    ax2.bar(xl + w/2, core, width=w, color="#2C5AA0", label=r"Exact companion core $2(j+k)=6$")
    ax2.set_xticks(xl)
    ax2.set_xticklabels([f"GP({n},2)" for n in ns_large], fontsize=7.9)
    ax2.set_ylabel("Matrix Order", fontsize=8.5)
    for i in range(len(ns_large)):
        ax2.text(xl[i] - w/2, ambient[i] + 3, str(ambient[i]), ha="center", fontsize=7.6)
        ax2.text(xl[i] + w/2, core[i] + 3, str(core[i]), ha="center", fontsize=7.6)
    ax2.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_bipartite_reciprocal.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig3_cyclotomic_rank_split() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.85))
    ax = axes[0]
    ax.set_title(r"(a) Rank Splitting in $\mathrm{GP}(n,2)$ Jacobian via $\Phi_4,\Phi_6,\Phi_{10}$ Collisions", fontsize=8.7, fontweight="bold")
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    ns = [5, 6, 7, 8, 9, 10, 11, 12]
    rank_5 = [data["gpn2_series"][str(n)]["rank_5"] for n in ns]
    rank_7 = [data["gpn2_series"][str(n)]["rank_7"] for n in ns]
    x = np.arange(len(ns))
    w = 0.35
    ax.bar(x - w/2, rank_5, width=w, color="#C55A11", label=r"# finite factors divisible by $5$")
    ax.bar(x + w/2, rank_7, width=w, color="#2C5AA0", label=r"# finite factors divisible by $7$")
    ax.set_xticks(x)
    ax.set_xticklabels([f"n={n}" for n in ns], fontsize=7.6)
    ax.set_ylabel("Torsion Generator Count", fontsize=8.5)
    ax.set_ylim(0, max(max(rank_5), max(rank_7)) * 1.25)
    ax.legend(fontsize=7.1, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Adjacency Nullity Surge Across $\mathrm{GP}(n, 2)$ ($30 \mid n \Rightarrow \nu=6$)", fontsize=8.8, fontweight="bold")
    ns_a = [5, 6, 7, 8, 9, 10, 12, 30]
    null_a = [data["gpn2_series"][str(n)]["null_A"] if n != 30 else data["null_A_gp30"] for n in ns_a]
    xa = np.arange(len(ns_a))
    ax2.bar(xa, null_a, width=0.55, color="#7B1FA2")
    ax2.set_xticks(xa)
    ax2.set_xticklabels([f"n={n}" for n in ns_a], fontsize=7.6)
    ax2.set_ylabel(r"Nullity $\nu(A(\mathrm{GP}(n,2)))$", fontsize=8.5)
    ax2.set_ylim(0, 7.2)
    for i, val in enumerate(null_a):
        ax2.text(xa[i], val + 0.15, str(val), ha="center", fontsize=7.8)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_cyclotomic_rank_split.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    assert data["total_passed"] >= 100
    fig1_spoke_companion_schema()
    fig2_bipartite_reciprocal()
    fig3_cyclotomic_rank_split()
    print("F137_FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
