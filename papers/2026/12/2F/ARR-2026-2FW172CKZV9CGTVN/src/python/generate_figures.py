# SPDX-License-Identifier: MIT
"""JSON-driven vector PDF figure generator for F158 (Generalized Petersen Graphs GP(n,2) & GP(n,3))."""
from __future__ import annotations

import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = json.loads(ROOT.joinpath("data", "f158_verification_results.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)


def make_fig1() -> None:
    rows = DATA["rows"]
    ns = [r["n"] for r in rows]
    null_a2 = [dict(r["snf_A2"]).get(0, 0) for r in rows]
    rk_a2 = [r["v"] - z for r, z in zip(rows, null_a2)]
    null_d2 = [r["null_D2"] for r in rows]

    rows3 = [r for r in rows if r["n"] >= 7]
    ns3 = [r["n"] for r in rows3]
    null_d3 = [r["null_D3"] for r in rows3]
    null_a3 = [dict(r["snf_A3"]).get(0, 0) for r in rows3]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 3.6))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Adjacency Nullity Resonance across GP(n,2) and GP(n,3)
    ax1.bar([n - 0.18 for n in ns], null_a2, width=0.36, color="#1f77b4",
            label=r"$A(GP(n,2))$ nullity: $2\mathbf{1}_{3\mid n}+4\mathbf{1}_{10\mid n}$")
    ax1.bar([n + 0.18 for n in ns3], null_a3, width=0.36, color="#ff7f0e",
            label=r"$A(GP(n,3))$ nullity ($n\geq 7$; zero across $7\leq n\leq 24$)")
    ax1.set_xticks(ns[::2])
    ax1.set_ylim(0, 6.2)
    ax1.set_xlabel(r"Rim order $n$ ($v=2n$ vertices)")
    ax1.set_ylabel(r"Adjacency nullity $\mathrm{nullity}(A)$")
    ax1.set_title(r"(a) Mod-30 $\Phi_3\Phi_{10}$ Nullity Resonance in $GP(n,2)$", fontsize=9.2)
    ax1.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax1.grid(axis="y", alpha=0.25, linestyle="--")

    # Panel (b): Distance Nullity and Rank Collapse (GP(n,2) vs GP(n,3))
    ax2.plot(ns, [r["rk_D2"] for r in rows], "o-", color="#2ca02c", linewidth=1.7,
             label=r"$\mathrm{rk}\,D(GP(n,2))$ ($5\leq n\leq 24$)")
    ax2.plot(ns3, [r["rk_D3"] for r in rows3], "s--", color="#d62728", linewidth=1.7,
             label=r"$\mathrm{rk}\,D(GP(n,3))$ (dip at $n=10$: $\mathrm{rk}=6$)")
    ax2.plot(ns, [2 * n for n in ns], ":", color="#7f7f7f", linewidth=1.3, label=r"Full rank $v=2n$")
    ax2.annotate(r"Desargues $GP(10,3)$:" "\n" r"$\mathrm{rk}\,D = 6$",
                 xy=(10, 6), xytext=(11.4, 3.0),
                 arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.0),
                 fontsize=7.2, color="#d62728", bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#d62728", lw=0.7))
    ax2.set_xticks(ns[::2])
    ax2.set_ylim(0, 52)
    ax2.set_xlabel(r"Rim order $n$")
    ax2.set_ylabel(r"Distance matrix rank $\mathrm{rk}(D)$")
    ax2.set_title(r"(b) Distance Rank Collapse vs. Full-Rank Windows", fontsize=9.2)
    ax2.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    fig.tight_layout(pad=1.1)
    fig.savefig(FIG_DIR.joinpath("fig1_gp_adjacency_distance_ranks.pdf"), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def make_fig2() -> None:
    rows = DATA["rows"]
    ns = [r["n"] for r in rows]
    sn2 = [r["s_n_gp2"] for r in rows]
    topL2 = [r["top_L2"] for r in rows]
    topQ2 = [r["top_Q2"] for r in rows]

    rows3 = [r for r in rows if r["n"] >= 7]
    ns3 = [r["n"] for r in rows3]
    topL3 = [r["top_L3"] for r in rows3]
    topQ3 = [r["top_Q3"] for r in rows3]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 3.6))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): GP(n,2) Spanning-Tree Root s_n and Top Laplacian / Signless Factors
    ax1.semilogy(ns, topL2, "o-", color="#1f77b4", linewidth=1.7, label=r"$s_{\mathrm{top}}(L(GP(n,2)))$")
    ax1.semilogy(ns, topQ2, "s--", color="#d62728", linewidth=1.7, label=r"$s_{\mathrm{top}}(Q(GP(n,2)))$ ($24 q_n$ off $5\mid n$)")
    ax1.semilogy(ns, sn2, "^:", color="#2ca02c", linewidth=1.6, label=r"Critical factor $s_n$ ($\tau = n s_n^2$)")
    ax1.set_xticks(ns[::2])
    ax1.set_xlabel(r"Rim order $n$")
    ax1.set_ylabel(r"Invariant magnitude (log scale)")
    ax1.set_title(r"(a) Critical Growth $s_n$ and Signless $Q$ Scaling ($k=2$)", fontsize=9.2)
    ax1.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax1.grid(alpha=0.25, linestyle="--", which="both")

    # Panel (b): GP(n,3) Bipartite Coincidence (Q=L on even n) vs Odd Divergence
    even_r = [r for r in rows3 if r["n"] % 2 == 0]
    odd_r = [r for r in rows3 if r["n"] % 2 == 1]
    ax2.semilogy(ns3, topL3, "o-", color="#9467bd", linewidth=1.7, label=r"$s_{\mathrm{top}}(L(GP(n,3)))$")
    ax2.semilogy([r["n"] for r in even_r], [r["top_Q3"] for r in even_r], "s", markersize=5.5,
                 color="#2ca02c", label=r"Even $n$ bipartite: $Q \sim_{\pm} L$ exact match")
    ax2.semilogy([r["n"] for r in odd_r], [r["top_Q3"] for r in odd_r], "^--",
                 color="#ff7f0e", linewidth=1.5, label=r"Odd $n$: non-bipartite $Q \neq L$")
    ax2.set_xticks(ns3[::2])
    ax2.set_xlabel(r"Rim order $n \geq 7$")
    ax2.set_ylabel(r"Top invariant factor (log scale)")
    ax2.set_title(r"(b) Bipartite Parity Dichotomy $Q(GP(2m,3)) \simeq L$", fontsize=9.2)
    ax2.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax2.grid(alpha=0.25, linestyle="--", which="both")

    fig.tight_layout(pad=1.1)
    fig.savefig(FIG_DIR.joinpath("fig2_gp_critical_bipartite_growth.pdf"), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def main() -> int:
    make_fig1()
    make_fig2()
    print("F158_FIGURES_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
