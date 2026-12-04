#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality vector PDF figures for Frontier F121
(ARR-2026-7N8HJQ55F390EBV4):
  1. fig1_subdivision_scaling_and_inhom.pdf
  2. fig2_bip_nonbip_subdiv_line_rigidity.pdf
  3. fig3_qgraph_duality_and_closed_forms.pdf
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
    "legend.fontsize": 8.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})

ROOT = Path(__file__).resolve().parent.parent.parent
DATA = json.loads(ROOT.joinpath("data", "f121_exact_verification.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)


def fig1_subdivision_scaling() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): log10(tau(S_k(G))) = c * log10(k) + log10(tau(G)) for k = 1..6
    ks = np.arange(1, 7)
    families = [
        (r"$C_5\;(c=1,\;\tau=5)$", 1, 5, "#1f77b4", "o"),
        (r"$\mathrm{House}\;(c=2,\;\tau=11)$", 2, 11, "#2ca02c", "s"),
        (r"$K_4\;(c=3,\;\tau=16)$", 3, 16, "#d62728", "^"),
        (r"$K_{3,3}\;(c=4,\;\tau=81)$", 4, 81, "#9467bd", "D"),
        (r"$K_5\;(c=6,\;\tau=125)$", 6, 125, "#ff7f0e", "v"),
    ]
    for label, c, tau0, color, mk in families:
        vals = [math.log10((int(k) ** c) * tau0) for k in ks]
        ax1.plot(ks, vals, marker=mk, linewidth=1.8, markersize=5.5, color=color, label=label)
    ax1.set_title(r"(a) Exact $k$-Subdivision Scaling $\tau(S_k(G)) = k^c \tau(G)$")
    ax1.set_xlabel(r"Uniform subdivision length $k$")
    ax1.set_ylabel(r"$\log_{10} \tau(S_k(G))$")
    ax1.set_xticks(ks)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(frameon=True, facecolor="white", framealpha=0.9, loc="upper left")

    # Panel (b): Critical group non-unit invariant factors under inhomogeneous vs uniform subdivision of K_4
    labels = [
        r"$K_4$" + "\n" + r"$\mathbf{k}=(1^6)$",
        r"$S_2(K_4)$" + "\n" + r"$\mathbf{k}=(2^6)$",
        r"$S_3(K_4)$" + "\n" + r"$\mathbf{k}=(3^6)$",
        r"$S_{\mathbf{k}}(K_4)$" + "\n" + r"$\mathbf{k}=(2,3,2,4,2,3)$",
    ]
    orders = [16, 128, 432, 286]
    inv_str = [
        r"$\mathbb{Z}/4 \oplus \mathbb{Z}/4$",
        r"$\mathbb{Z}/2 \oplus (\mathbb{Z}/8)^2$",
        r"$\mathbb{Z}/3 \oplus (\mathbb{Z}/12)^2$",
        r"$\mathbb{Z}/286$ (cyclic!)",
    ]
    colors = ["#4c78a8", "#72b7b2", "#f58518", "#e45756"]
    x = np.arange(len(labels))
    bars = ax2.bar(x, orders, color=colors, width=0.58, edgecolor="black", linewidth=0.7)
    for bar, s, val in zip(bars, inv_str, orders):
        ax2.text(
            bar.get_x() + bar.get_width() * 0.5,
            val + 14,
            f"{val}\n{s}",
            ha="center",
            va="bottom",
            fontsize=8.0,
        )
    ax2.set_title(r"(b) Uniform vs. Inhomogeneous Collapse on $K_4$ ($c=3$)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylabel(r"Critical-group order $|K(S_{\mathbf{k}}(K_4))|$")
    ax2.set_ylim(0, 520)
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_subdivision_scaling_and_inhom.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig2_bip_nonbip_rigidity() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): Largest non-zero invariant factor of A(L(G)) + 2I across Suite 2 graphs
    s2 = DATA["suite2_subdiv_line"]
    names = [r["graph"].replace("_", ",") for r in s2]
    bips = [r["bipartite"] for r in s2]
    top_inv = [max([x for x in r["snf_AL_plus_2I"] if x > 0]) for r in s2]
    n_vals = [r["n"] for r in s2]
    x = np.arange(len(names))
    colors = ["#2b8cbe" if b else ("#d95f02" if (n % 2 == 1) else "#7570b3") for b, n in zip(bips, n_vals)]
    bars = ax1.bar(x, top_inv, color=colors, width=0.65, edgecolor="black", linewidth=0.6)
    for bar, val, b, n in zip(bars, top_inv, bips, n_vals):
        tag = f"n={n}" if b else ("4" if n % 2 == 1 else "2,2")
        ax1.text(bar.get_x() + bar.get_width() * 0.5, val + 0.15, tag, ha="center", va="bottom", fontsize=7.5)
    ax1.set_title(r"(a) Universal Rigidity of $A(\mathcal{L}(G)) + 2I_m = B^T B$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, rotation=38, ha="right")
    ax1.set_ylabel(r"Largest nonzero invariant factor")
    ax1.set_ylim(0, 11.2)
    ax1.grid(True, axis="y", linestyle="--", alpha=0.35)
    # Custom legend
    from matplotlib.patches import Patch
    ax1.legend(
        handles=[
            Patch(facecolor="#2b8cbe", edgecolor="black", label=r"Bipartite ($A_{n-1}$: top $= n$)"),
            Patch(facecolor="#d95f02", edgecolor="black", label=r"Non-bipartite odd $n$ ($D_n$: top $= 4$)"),
            Patch(facecolor="#7570b3", edgecolor="black", label=r"Non-bipartite even $n$ ($D_n$: top $= 2,2$)"),
        ],
        loc="upper right",
        fontsize=7.6,
        frameon=True,
    )

    # Panel (b): Subdivision adjacency A(S(G)) 2-torsion count vs nullity across Suite 2
    two_cnt = [sum(1 for v in r["snf_AS"] if v == 2) for r in s2]
    null_cnt = [sum(1 for v in r["snf_AS"] if v == 0) for r in s2]
    w = 0.36
    ax2.bar(x - w * 0.5, two_cnt, width=w, color="#e66101", edgecolor="black", linewidth=0.6, label=r"Multiplicity of $2$ in $\mathrm{SNF}(A(S(G)))$")
    ax2.bar(x + w * 0.5, null_cnt, width=w, color="#5e3c99", edgecolor="black", linewidth=0.6, label=r"Nullity $\mathrm{nullity}(A(S(G)))$")
    ax2.set_title(r"(b) Subdivision Adjacency $A(S(G))$: $2$-Torsion vs. Nullity")
    ax2.set_xticks(x)
    ax2.set_xticklabels(names, rotation=38, ha="right")
    ax2.set_ylabel("Invariant-factor count")
    ax2.set_ylim(0, max(null_cnt) + 2)
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", fontsize=7.8, frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_bip_nonbip_subdiv_line_rigidity.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig3_qgraph_duality() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): Non-bipartite Q-graph determinant law log10(|det A(Q_op(G))|) vs log10(2^{m-n} det Q(G))
    s3 = [r for r in DATA["suite3_qgraph"] if not r["bipartite"]]
    g_names = [r["graph"].replace("_", ",") for r in s3]
    det_vals = []
    for r in s3:
        p = 1
        for v in r["snf_AQ"]:
            p *= v
        det_vals.append(math.log10(p))
    exps = [r["m"] - r["n"] for r in s3]
    two_part = [e * math.log10(2) for e in exps]
    q_part = [d - t for d, t in zip(det_vals, two_part)]
    x = np.arange(len(g_names))
    ax1.bar(x, q_part, color="#1b9e77", edgecolor="black", linewidth=0.6, label=r"$\log_{10} \det Q(G)$")
    ax1.bar(x, two_part, bottom=q_part, color="#d95f02", edgecolor="black", linewidth=0.6, label=r"$(m - n)\log_{10} 2$")
    for i, d in enumerate(det_vals):
        ax1.text(i, d + 0.12, f"{d:.2f}", ha="center", va="bottom", fontsize=8.0)
    ax1.set_title(r"(a) Non-Bipartite $Q$-Graph Law $|\det A(Q_{\mathrm{op}}(G))| = 2^{m-n}\det Q(G)$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(g_names, rotation=20, ha="right")
    ax1.set_ylabel(r"$\log_{10} |\det A(Q_{\mathrm{op}}(G))|$")
    ax1.set_ylim(0, max(det_vals) + 1.0)
    ax1.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Bipartite Q-graph Q_op(K_{p,q}) = S_2(K_{p,q}) non-unit invariant factors
    bip_pairs = [(2, 2), (2, 3), (2, 4), (3, 3), (3, 4)]
    pair_labels = [rf"$K_{{{p},{q}}}$" for p, q in bip_pairs]
    c_vals = [(p - 1) * (q - 1) for p, q in bip_pairs]
    top_vals = [2 * p * q for p, q in bip_pairs]
    x2 = np.arange(len(bip_pairs))
    bars = ax2.bar(x2, top_vals, color="#386cb0", width=0.55, edgecolor="black", linewidth=0.7)
    for bar, (p, q), c, tv in zip(bars, bip_pairs, c_vals, top_vals):
        ax2.text(
            bar.get_x() + bar.get_width() * 0.5,
            tv + 0.8,
            f"top={tv}\nc={c}",
            ha="center",
            va="bottom",
            fontsize=8.0,
        )
    ax2.set_title(r"(b) Exact Bipartite $Q$-Graph $A(Q_{\mathrm{op}}(K_{p,q})) \sim_{\mathbb{Z}} L(S_2(K_{p,q}))$")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(pair_labels)
    ax2.set_ylabel(r"Top invariant factor $2pq$")
    ax2.set_ylim(0, 31)
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_qgraph_duality_and_closed_forms.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    fig1_subdivision_scaling()
    fig2_bip_nonbip_rigidity()
    fig3_qgraph_duality()
    print("F121_FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
