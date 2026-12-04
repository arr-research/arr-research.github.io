#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality vector PDF figures for Frontier F122:
  1. fig1_cutflow_coupling_and_rak_regimes.pdf
  2. fig2_rgraph_adjacency_rigidity.pdf
  3. fig3_generalized_mycielskian_congruence.pdf
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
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
DATA = json.loads(ROOT.joinpath("data", "f122_exact_verification.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

NICE_LABELS = {
    "P5": r"$P_5$",
    "C4": r"$C_4$",
    "C6": r"$C_6$",
    "K23": r"$K_{2,3}$",
    "K33": r"$K_{3,3}$",
    "C5": r"$C_5$",
    "Paw": r"$\mathrm{Paw}$",
    "House": r"$\mathrm{House}$",
    "K4": r"$K_4$",
    "W5": r"$W_5$",
    "Prism3": r"$\mathrm{Prism}_3$",
    "K5": r"$K_5$",
}


def fig1_cutflow_and_rak() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85))

    # Panel (a): Two regimes of L(R_op(G)): c < n-1 (K_{3,3}, c=4, n-1=5) vs c > n-1 (K_5, c=6, n-1=4)
    # Plot non-zero invariant factors (log10) of L(R_op(K_{3,3})) and L(R_op(K_5))
    snf_k33 = [1]*9 + [3, 6, 18, 18, 54]
    snf_k5 = [1]*8 + [2, 2, 6, 30, 30, 30]
    idx = np.arange(1, 15)
    ax1.plot(idx, [math.log10(x) for x in snf_k33], marker="o", linewidth=1.8, markersize=5.2,
             color="#1f77b4", label=r"$L(R_{\mathrm{op}}(K_{3,3}))\;[c=4 < n-1=5:\; 3^1\text{ step}]$")
    ax1.plot(idx, [math.log10(x) for x in snf_k5], marker="s", linewidth=1.8, markersize=5.2,
             color="#d62728", label=r"$L(R_{\mathrm{op}}(K_5))\;[c=6 > n-1=4:\; 2^2\text{ step}]$")
    ax1.annotate(r"$3^{(n-1)-c}=3^1$", xy=(10, math.log10(3)), xytext=(6.2, 0.88),
                 arrowprops=dict(arrowstyle="->", color="#1f77b4", lw=0.9), fontsize=8.2, color="#1f77b4")
    ax1.annotate(r"$2^{c-(n-1)}=2^2$", xy=(9.5, math.log10(2)), xytext=(4.8, 0.42),
                 arrowprops=dict(arrowstyle="->", color="#d62728", lw=0.9), fontsize=8.2, color="#d62728")
    ax1.set_title(r"(a) Exact Regime Switch in $L(R_{\mathrm{op}}(G))$ ($N = 15$)")
    ax1.set_xlabel(r"Nonzero invariant-factor index $i \in \{1, \dots, 14\}$")
    ax1.set_ylabel(r"$\log_{10} s_i(L(R_{\mathrm{op}}(G)))$")
    ax1.set_xticks(idx)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.9)

    # Panel (b): Spanning-tree growth log10(tau(R_{a,k}(G))) across (a,k) for K_4 and K_{3,3}
    params = [(1, 2), (1, 3), (2, 2), (2, 3), (3, 2), (3, 3)]
    p_labels = [f"({a},{k})" for a, k in params]
    x = np.arange(len(params))
    w = 0.36
    # K_4: n=4, c=3, tau=16; K_{3,3}: n=6, c=4, tau=81
    t_k4 = [math.log10((k ** 3) * ((a * k + 1) ** 3) * 16) for a, k in params]
    t_k33 = [math.log10((k ** 4) * ((a * k + 1) ** 5) * 81) for a, k in params]
    ax2.bar(x - w * 0.5, t_k4, width=w, color="#2ca02c", edgecolor="black", linewidth=0.6, label=r"$K_4\;(n=4,c=3)$")
    ax2.bar(x + w * 0.5, t_k33, width=w, color="#9467bd", edgecolor="black", linewidth=0.6, label=r"$K_{3,3}\;(n=6,c=4)$")
    ax2.set_title(r"(b) Tree Law $\tau(R_{a,k}(G)) = k^c (ak+1)^{n-1}\tau(G)$")
    ax2.set_xticks(x)
    ax2.set_xticklabels(p_labels)
    ax2.set_xlabel(r"Parallel-subdivision parameters $(a, k)$")
    ax2.set_ylabel(r"$\log_{10} \tau(R_{a,k}(G))$")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_cutflow_coupling_and_rak_regimes.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig2_rgraph_adjacency() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85))
    s3 = DATA["suite3_r_adj"]
    labels = [NICE_LABELS[r["graph"]] for r in s3]
    bips = [r["bipartite"] for r in s3]
    top_inv = [max([x for x in r["snf_ARop"] if x > 0]) for r in s3]
    null_cnt = [sum(1 for x in r["snf_ARop"] if x == 0) for r in s3]
    x = np.arange(len(labels))

    colors = ["#2b8cbe" if b else "#e66101" for b in bips]
    bars = ax1.bar(x, top_inv, color=colors, width=0.64, edgecolor="black", linewidth=0.6)
    for bar, val, b in zip(bars, top_inv, bips):
        tag = f"2m={val}" if b else "2,2"
        ax1.text(bar.get_x() + bar.get_width() * 0.5, val + 0.35, tag, ha="center", va="bottom", fontsize=7.3)
    ax1.set_title(r"(a) Universal Dichotomy of $\mathrm{SNF}(A(R_{\mathrm{op}}(G)))$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, rotation=32, ha="right")
    ax1.set_ylabel(r"Largest nonzero invariant factor")
    ax1.set_ylim(0, max(top_inv) + 3.2)
    ax1.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax1.legend(
        handles=[
            Patch(facecolor="#2b8cbe", edgecolor="black", label=r"Bipartite: $(1^{2(n-1)}, 2m, 0^{m-n+1})$"),
            Patch(facecolor="#e66101", edgecolor="black", label=r"Non-bipartite: $(1^{2(n-1)}, 2^2, 0^{m-n})$"),
        ],
        loc="upper right",
        fontsize=7.6,
        frameon=True,
    )

    # Panel (b): Nullity comparison A(R_op(G)) vs A(S(G)): bipartite drops nullity by 1, non-bipartite identical!
    null_sub = [(r["m"] - r["n"] + 2) if r["bipartite"] else (r["m"] - r["n"]) for r in s3]
    w = 0.36
    ax2.bar(x - w * 0.5, null_sub, width=w, color="#7570b3", edgecolor="black", linewidth=0.6, label=r"$\mathrm{nullity}(A(S(G)))$")
    ax2.bar(x + w * 0.5, null_cnt, width=w, color="#1b9e77", edgecolor="black", linewidth=0.6, label=r"$\mathrm{nullity}(A(R_{\mathrm{op}}(G)))$")
    ax2.set_title(r"(b) Nullity Shift: Bipartite Drops by $1$, Non-Bipartite Rigid")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=32, ha="right")
    ax2.set_ylabel("Nullity")
    ax2.set_ylim(0, max(null_sub) + 1.8)
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_rgraph_adjacency_rigidity.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig3_mycielskian() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85))

    # Panel (a): Determinant growth log10(|det A(M_r(K_n))|) = (r-1)*log10(n-1) + log10(n)
    rs = np.arange(2, 7)
    for n, color, mk in [(3, "#1f77b4", "o"), (4, "#2ca02c", "s"), (5, "#d62728", "^"), (6, "#9467bd", "D")]:
        vals = [math.log10(((n - 1) ** (int(r) - 1)) * n) for r in rs]
        ax1.plot(rs, vals, marker=mk, linewidth=1.8, markersize=5.5, color=color,
                 label=rf"$K_{n}\;(\det = n(n-1)^{{r-1}})$")
    ax1.set_title(r"(a) Exact Clique Mycielskian Determinant $|\det A(M_r(K_n))|$")
    ax1.set_xlabel(r"Generalized Mycielskian level $r$")
    ax1.set_ylabel(r"$\log_{10} |\det A(M_r(K_n))|$")
    ax1.set_xticks(rs)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Exact nullity law nullity(A(M_r(G))) = r*(p+q-2) for M_r(K_{p,q})
    pairs = [(2, 2), (2, 3), (3, 3), (2, 4)]
    for (p, q), color, mk in zip(pairs, ["#4c78a8", "#f58518", "#e45756", "#72b7b2"], ["o", "s", "^", "D"]):
        nulls = [int(r) * (p + q - 2) for r in rs]
        ax2.plot(rs, nulls, marker=mk, linewidth=1.8, markersize=5.5, color=color,
                 label=rf"$M_r(K_{{{p},{q}}})\;(\mathrm{{null}} = {p+q-2}r)$")
    ax2.set_title(r"(b) Exact Nullity Conservation in $M_r(K_{p,q})$ (Thm. 5.1)")
    ax2.set_xlabel(r"Generalized Mycielskian level $r$")
    ax2.set_ylabel(r"$\mathrm{nullity}(A(M_r(K_{p,q})))$")
    ax2.set_xticks(rs)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_generalized_mycielskian_congruence.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    fig1_cutflow_and_rak()
    fig2_rgraph_adjacency()
    fig3_mycielskian()
    print("F122_FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
