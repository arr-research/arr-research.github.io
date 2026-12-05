# SPDX-License-Identifier: MIT
"""JSON-driven vector PDF figure generator for F152 (Generalized Quadrangles SNF)."""
from __future__ import annotations

import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = json.loads(ROOT.joinpath("data", "f152_verification_results.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)


def make_fig1() -> None:
    recs = {r["name"]: r for r in DATA["records"]}
    names = ["W(2)", "Q-(5,2)", "W(3)", "Q(4,3)", "GQ(4,2)", "T2*(O4)", "W(4)", "GQ(5,3)", "Q-(5,3)", "W(5)", "Q(4,5)"]
    labels = ["W(2)\n15", "Q-(5,2)\n27", "W(3)\n40", "Q(4,3)\n40", "GQ(4,2)\n45", "T2*(O4)\n64", "W(4)\n85", "GQ(5,3)\n96", "Q-(5,3)\n112", "W(5)\n156", "Q(4,5)\n156"]
    sA = [recs[n]["s_top_A"] for n in names]
    sD = [recs[n]["s_top_D"] for n in names]
    sQ = [recs[n]["s_top_Q"] for n in names]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.6))
    x = np.arange(len(names))
    w = 0.26
    ax1.bar(x - w, sA, w, label=r"$s_{\mathrm{top}}(A)$", color="#1f77b4")
    ax1.bar(x, sD, w, label=r"$s_{\mathrm{top}}(D)$", color="#d62728")
    ax1.bar(x + w, sQ, w, label=r"$s_{\mathrm{top}}(Q)$", color="#2ca02c")
    ax1.set_yscale("log")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=6.5)
    ax1.set_ylabel("Top invariant factor (log scale)", fontsize=8.5)
    ax1.set_title("(a) Top Invariant Factor Scaling (A, D, Q)", fontsize=9)
    ax1.legend(fontsize=7.5, loc="upper left", frameon=True)
    ax1.grid(axis="y", alpha=0.25, linestyle="--")

    # Panel (b): Isospectral W(q) vs Q(4,q) unit-rank and 2-adic splitting across q=3,5 (A,L,Q,D)
    q_labels = ["q=3 (v=40)\nW(3) vs Q(4,3)", "q=5 (v=156)\nW(5) vs Q(4,5)"]
    w_units = [recs["W(3)"]["rk_2_A"], recs["W(5)"]["rk_2_A"]]
    q4_units = [recs["Q(4,3)"]["rk_2_A"], recs["Q(4,5)"]["rk_2_A"]]
    gap_2 = [w - q4 for w, q4 in zip(w_units, q4_units)]
    xx = np.arange(2)
    bw = 0.25
    b1 = ax2.bar(xx - bw, w_units, bw, label=r"$W(q)$ unit count $g+1$", color="#1f77b4")
    b2 = ax2.bar(xx, q4_units, bw, label=r"$Q(4,q)$ unit count $q^2+1$", color="#ff7f0e")
    b3 = ax2.bar(xx + bw, gap_2, bw, label=r"$Q(4,q)$ extra $2^1$ shift", color="#9467bd")
    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax2.annotate(f"{int(h)}", (bar.get_x() + bar.get_width() / 2, h), ha="center", va="bottom", fontsize=7.5)
    ax2.set_ylim(0, 82)
    ax2.set_xticks(xx)
    ax2.set_xticklabels(q_labels, fontsize=8)
    ax2.set_ylabel("Invariant factor multiplicity", fontsize=8.5)
    ax2.set_title(r"(b) 2-Adic Separation Across Isospectral $(W(q), Q(4,q))$", fontsize=9)
    ax2.legend(fontsize=7.2, loc="upper left", frameon=True)
    ax2.grid(axis="y", alpha=0.25, linestyle="--")

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_gq_hierarchy_isospectral_split.pdf"))
    plt.close(fig)


def make_fig2() -> None:
    recs = {r["name"]: r for r in DATA["records"]}
    names = ["W(2)", "Q-(5,2)", "W(3)", "Q(4,3)", "GQ(4,2)", "T2*(O4)", "W(4)", "GQ(5,3)", "Q-(5,3)", "W(5)", "Q(4,5)"]
    labels = ["W(2)", "Q-(5,2)", "W(3)", "Q(4,3)", "GQ(4,2)", "T2*(O4)", "W(4)", "GQ(5,3)", "Q-(5,3)", "W(5)", "Q(4,5)"]
    vs = [recs[n]["v"] for n in names]
    units_A = [recs[n]["unit_A"] for n in names]
    ratios = [100.0 * u / v for u, v in zip(units_A, vs)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.5))
    x = np.arange(len(names))
    colors = ["#ff7f0e" if n in ("Q(4,3)", "Q(4,5)") else "#1f77b4" for n in names]
    bars = ax1.bar(x, ratios, color=colors, width=0.62)
    for bar, r in zip(bars, ratios):
        ax1.annotate(f"{r:.1f}%", (bar.get_x() + bar.get_width() / 2, r), ha="center", va="bottom", fontsize=6.5, rotation=30)
    ax1.set_ylim(0, 92)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=6.8, rotation=22)
    ax1.set_ylabel("Unit invariant fraction (%)", fontsize=8.5)
    ax1.set_title(r"(a) Adjacency Unit Fraction $u(A)/v$ Across Classical GQs", fontsize=9)
    ax1.grid(axis="y", alpha=0.25, linestyle="--")

    # Panel (b): Kirchhoff tree index drop in L vs full product on v <= 156
    l_names = ["W(2)\nv=15", "Q-(5,2)\nv=27", "W(3)\nv=40", "GQ(4,2)\nv=45", "T2*(O4)\nv=64", "W(4)\nv=85", "GQ(5,3)\nv=96", "Q-(5,3)\nv=112", "W(5)\nv=156"]
    r_keys = ["W(2)", "Q-(5,2)", "W(3)", "GQ(4,2)", "T2*(O4)", "W(4)", "GQ(5,3)", "Q-(5,3)", "W(5)"]
    top_L = [recs[n]["s_top_L"] for n in r_keys]
    top_Q = [recs[n]["s_top_Q"] for n in r_keys]
    xx = np.arange(len(r_keys))
    ax2.plot(xx, top_L, "o-", label=r"$s_{\mathrm{top}}(L)$", color="#1f77b4", linewidth=1.6)
    ax2.plot(xx, top_Q, "s--", label=r"$s_{\mathrm{top}}(Q)$", color="#2ca02c", linewidth=1.6)
    ax2.set_yscale("log")
    ax2.set_xticks(xx)
    ax2.set_xticklabels(l_names, fontsize=6.4)
    ax2.set_ylabel("Top invariant factor (log scale)", fontsize=8.5)
    ax2.set_title("(b) Laplacian vs Signless Laplacian Scaling", fontsize=9)
    ax2.legend(fontsize=7.8, loc="lower right", frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_unit_fraction_and_lq_scaling.pdf"))
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("F152_FIGS_OK: 2 JSON-driven vector PDFs generated")
