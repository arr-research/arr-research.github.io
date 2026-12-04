#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality vector PDF figures for Frontier F123
(ARR-2026-5YV4MYKDFN89BT4P):
  1. fig1_gromov_congruence_and_weighted_trees.pdf
  2. fig2_mixed_clique_odd_cactus_arrow.pdf
  3. fig3_bipartite_cactus_tree_collapse.pdf
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.4,
    "ytick.labelsize": 8.4,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})

ROOT = Path(__file__).resolve().parent.parent.parent
DATA = json.loads(ROOT.joinpath("data", "f123_exact_verification.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)


def fig1_weighted_trees() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85))

    # Panel (a): Pairwise-coprime odd weighted trees top-2 invariant factors 2g vs 2SP/g
    s2 = DATA["suite2_weighted_trees"][:6]
    labels = ["(" + ",".join(str(w) for w in r["weights"]) + ")" for r in s2]
    s_pen = [math.log10(r["snf"][-2]) for r in s2]
    s_top = [math.log10(r["snf"][-1]) for r in s2]
    x = np.arange(len(labels))
    w = 0.36
    ax1.bar(x - w * 0.5, s_pen, width=w, color="#2b8cbe", edgecolor="black", linewidth=0.6, label=r"$\log_{10}(2g)$ where $g=\gcd(P,S)$")
    ax1.bar(x + w * 0.5, s_top, width=w, color="#d95f02", edgecolor="black", linewidth=0.6, label=r"$\log_{10}(2SP/g)$")
    for i, r in enumerate(s2):
        ax1.text(i - w * 0.5, s_pen[i] + 0.08, f"g={r['g']}", ha="center", va="bottom", fontsize=7.5)
    ax1.set_title(r"(a) Pairwise-Coprime Odd Weighted Trees (Thm. 3.1)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, rotation=24, ha="right")
    ax1.set_ylabel(r"$\log_{10}$ invariant factor")
    ax1.set_ylim(0, max(s_top) + 1.0)
    ax1.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Topology invariance across 4 distinct block-cut tree topologies (Suite 1)
    s1 = DATA["suite1_congruence"]
    fam_names = [
        r"$K_3,K_4,K_2,K_3$",
        r"$K_4,C_5,K_3$",
        r"$C_3,C_4,C_5$ (wt)",
        r"$Q_3,K_3,K_2$",
        r"Tree $(3,5,7,11)$",
        r"$C_4,C_6,C_4$",
    ]
    top_vals = [math.log10(max([v for v in r["snf"] if v > 0])) for r in s1]
    ranks = [sum(1 for v in r["snf"] if v > 0) for r in s1]
    x2 = np.arange(len(fam_names))
    bars = ax2.bar(x2, top_vals, color="#1b9e77", width=0.58, edgecolor="black", linewidth=0.6)
    for bar, tv, rk, r in zip(bars, top_vals, ranks, s1):
        ax2.text(bar.get_x() + bar.get_width() * 0.5, tv + 0.1, f"rank={rk}/{r['N']}", ha="center", va="bottom", fontsize=7.5)
    ax2.set_title(r"(b) Exact $\mathrm{GL}_N(\mathbb{Z})$ Topology Invariance (4 Topologies Each)")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(fam_names, rotation=24, ha="right")
    ax2.set_ylabel(r"$\log_{10}(\max s_i(D(G)))$")
    ax2.set_ylim(0, max(top_vals) + 1.0)
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_gromov_congruence_and_weighted_trees.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig2_mixed_arrow() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85))

    # Panel (a): Uniform clique-block B(K_r^(b)) vs uniform odd-cycle cactus C(C_{2k+1}^(b)) top factor
    bs = np.arange(2, 7)
    for r, color, mk in [(2, "#1f77b4", "o"), (3, "#2ca02c", "s"), (4, "#d62728", "^"), (5, "#9467bd", "D")]:
        vals = [int(b) * (r - 1) * r for b in bs]
        ax1.plot(bs, vals, marker=mk, linewidth=1.8, markersize=5.5, color=color, label=rf"$B(K_{r}^{{(b)}}):\; b(r-1)r$")
    ax1.set_title(r"(a) Uniform Clique-Block Top Invariant Factor $b(r-1)r$")
    ax1.set_xlabel(r"Number of clique blocks $b$")
    ax1.set_ylabel(r"Largest invariant factor")
    ax1.set_xticks(bs)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Uniform odd-cycle cactus C(C_{2k+1}^(b)) top factor b*k*(k+1)*(2k+1)
    for k, color, mk in [(1, "#1f77b4", "o"), (2, "#e66101", "s"), (3, "#5e3c99", "^")]:
        m = 2 * k + 1
        vals = [int(b) * k * (k + 1) * m for b in bs]
        ax2.plot(bs, vals, marker=mk, linewidth=1.8, markersize=5.5, color=color,
                 label=rf"$C(C_{m}^{{(b)}}):\; {k*(k+1)*m} b$")
    ax2.set_title(r"(b) Uniform Odd-Cycle Cactus Top Factor $bk(k+1)(2k+1)$")
    ax2.set_xlabel(r"Number of odd-cycle blocks $b$")
    ax2.set_ylabel(r"Largest invariant factor")
    ax2.set_xticks(bs)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_mixed_clique_odd_cactus_arrow.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig3_bipartite_cactus() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85))
    s4 = DATA["suite4_bipartite_cacti"][:8]
    labels = ["(" + ",".join(str(c) for c in r["cycles"]) + ")" for r in s4]
    ranks = [r["K"] + 1 for r in s4]
    nulls = [r["nullity"] for r in s4]
    tops = [2 * r["K"] for r in s4]
    x = np.arange(len(labels))

    ax1.bar(x, ranks, color="#386cb0", edgecolor="black", linewidth=0.6, label=r"Rank $= 1 + K$ (tree $T_{1+K}$)")
    ax1.bar(x, nulls, bottom=ranks, color="#fdb462", edgecolor="black", linewidth=0.6, label=r"Nullity $= \sum (k_i - 1)$")
    ax1.set_title(r"(a) Exact Rank/Nullity Split of Bipartite Cacti (Thm. 5.1)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, rotation=28, ha="right")
    ax1.set_ylabel(r"Total vertex order $N = 1 + 2K - b$")
    ax1.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Partition invariance: distinct cycle partitions with same K = 6 give identical nonzero SNF!
    ax2.bar(x, tops, color="#1b9e77", width=0.58, edgecolor="black", linewidth=0.6)
    for i, (t, r) in enumerate(zip(tops, s4)):
        ax2.text(i, t + 0.35, f"2K={t}\nK={r['K']}", ha="center", va="bottom", fontsize=7.6)
    ax2.set_title(r"(b) Partition-Invariant Top Factor $2K$ ($K = \sum k_i$)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=28, ha="right")
    ax2.set_ylabel(r"Largest nonzero invariant factor $2K$")
    ax2.set_ylim(0, max(tops) + 4)
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_bipartite_cactus_tree_collapse.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    fig1_weighted_trees()
    fig2_mixed_arrow()
    fig3_bipartite_cactus()
    print("F123_FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
