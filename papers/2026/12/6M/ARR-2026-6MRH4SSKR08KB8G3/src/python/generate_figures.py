#!/usr/bin/env python3
"""Generate 3 vector PDF figures for F129."""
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
DATA_JSON = ROOT.joinpath("data", "f129_exact_verification.json")


def fig1_unbalanced_multipartite() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ax = axes[0]
    ax.set_title(r"(a) Unbalanced $K_{m_1,\dots,m_a}$ Reduction Schema", fontsize=9.8, fontweight="bold")
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)

    parts = [(1.2, 3.3, "$m_1=2$\n$d_1=15$", "#DCE8F7"),
             (3.4, 3.3, "$m_2=3$\n$d_2=14$", "#DCE8F7"),
             (5.6, 3.3, "$m_3=5$\n$d_3=12$", "#FBE5D6"),
             (7.8, 3.3, "$m_4=7$\n$d_4=10$", "#FBE5D6")]
    for x0, y0, lbl, col in parts:
        box = patches.FancyBboxPatch((x0, y0), 1.55, 1.35, boxstyle="round,pad=0.1", fc=col, ec="#2C5AA0", lw=1.4)
        ax.add_patch(box)
        ax.text(x0 + 0.775, y0 + 0.675, lbl, ha="center", va="center", fontsize=8.3, fontweight="bold")

    ax.text(5.0, 1.55,
            r"$A(K_{m_1,\dots,m_a}) \sim_{\mathbf{Z}} I_{a-1} \oplus (a-1) \oplus 0_{n-a}$ (order-invariant)" + "\n" +
            r"$L(K_{\mathbf{m}}) \sim_{\mathbf{Z}} (\bigoplus_{m_i > 2} d_i I_{m_i-2}) \oplus C_L(\mathbf{m}),\quad "
            r"Q(K_{\mathbf{m}}) \sim_{\mathbf{Z}} (\bigoplus_{m_i > 2} d_i I_{m_i-2}) \oplus C_Q(\mathbf{m})$",
            ha="center", va="center", fontsize=8.1,
            bbox=dict(boxstyle="round,pad=0.35", fc="#F7F7F7", ec="#888888", lw=0.9))

    ax2 = axes[1]
    ax2.set_title(r"(b) Largest Torsion Factors Across Unbalanced Multipartite Families", fontsize=9.6, fontweight="bold")
    names = [r"$K_{1,2,3}$", r"$K_{2,3,4}$", r"$K_{1,2,3,4}$", r"$K_{2,3,5,7}$"]
    top_A = [2, 2, 3, 3]
    top_L = [72, 1890, 1680, 7140]
    top_Q = [72, 10080, 33936, 1410780]
    x = np.arange(len(names))
    w = 0.25
    ax2.bar(x - w, top_A, width=w, color="#2C5AA0", label=r"$\max d_i(A) = a - 1$")
    ax2.bar(x, top_L, width=w, color="#2E7D32", label=r"Max finite $d_i(L)$")
    ax2.bar(x + w, top_Q, width=w, color="#C55A11", label=r"Max finite $d_i(Q)$")
    ax2.set_yscale("log")
    ax2.set_xticks(x)
    ax2.set_xticklabels(names)
    ax2.set_ylabel("Largest Invariant Factor (log scale)", fontsize=8.8)
    for i in range(len(names)):
        ax2.text(x[i] - w, top_A[i] * 1.15, str(top_A[i]), ha="center", fontsize=7.5)
        ax2.text(x[i], top_L[i] * 1.15, str(top_L[i]), ha="center", fontsize=7.2)
        ax2.text(x[i] + w, top_Q[i] * 1.15, str(top_Q[i]), ha="center", fontsize=6.9)
    ax2.legend(fontsize=7.6, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_unbalanced_multipartite.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig2_cones_and_joins() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ax = axes[0]
    ax.set_title(r"(a) True-Twin $K_r \vee G$ Shelf and Join Rank-1 Collapse", fontsize=9.7, fontweight="bold")
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)

    b1 = patches.FancyBboxPatch((0.8, 2.7), 3.3, 1.8, boxstyle="round,pad=0.12", fc="#DCE8F7", ec="#2C5AA0", lw=1.6)
    b2 = patches.FancyBboxPatch((5.9, 2.7), 3.3, 1.8, boxstyle="round,pad=0.12", fc="#FBE5D6", ec="#C55A11", lw=1.6)
    ax.add_patch(b1)
    ax.add_patch(b2)
    ax.text(2.45, 3.6, r"$K_r$ Apex Clique" + "\n" + r"($r \geq 2$ true twins)" + "\n" + r"Shelf: $(n+r)^{r-2}$ / $(n+r-2)^{r-2}$",
            ha="center", va="center", fontsize=8.2, fontweight="bold")
    ax.text(7.55, 3.6, r"Arbitrary Base $G$" + "\n" + r"($n$ vertices)" + "\n" + r"$M(G) + r I_n$ block",
            ha="center", va="center", fontsize=8.2, fontweight="bold")
    ax.annotate("", xy=(5.85, 3.6), xytext=(4.15, 3.6),
                arrowprops=dict(arrowstyle="<->", lw=1.8, color="#333333"))
    ax.text(5.0, 3.9, r"Dense border $\pm \mathbf{1}_n$" + "\n(rank-1 after collapse)", ha="center", va="bottom", fontsize=7.6)

    ax.text(5.0, 1.3,
            r"$L(K_1 \vee G) \sim_{\mathbf{Z}} (L(G) + I_n) \oplus 0_1$" + "\n" +
            r"$L(K_r \vee G) \sim_{\mathbf{Z}} (n+r)I_{r-2} \oplus M_L(G, r),\quad "
            r"Q(K_r \vee G) \sim_{\mathbf{Z}} (n+r-2)I_{r-2} \oplus M_Q(G, r)$",
            ha="center", va="center", fontsize=8.1,
            bbox=dict(boxstyle="round,pad=0.35", fc="#F7F7F7", ec="#888888", lw=0.9))

    ax2 = axes[1]
    ax2.set_title(r"(b) Cone Torsion Growth on $K_r \vee C_4$ and $K_r \vee C_5$ ($r=1..3$)", fontsize=9.5, fontweight="bold")
    rs = [1, 2, 3]
    l_c4 = [15, 24, 35]
    q_c4 = [48, 56, 660]
    l_c5 = [11, 133, 232]
    q_c5 = [20, 1760, 2736]
    x = np.arange(len(rs))
    w = 0.2
    ax2.bar(x - 1.5*w, l_c4, width=w, color="#2C5AA0", label=r"$K_r \vee C_4$ max $d_i(L)$")
    ax2.bar(x - 0.5*w, q_c4, width=w, color="#5B9BD5", label=r"$K_r \vee C_4$ max $d_i(Q)$")
    ax2.bar(x + 0.5*w, l_c5, width=w, color="#2E7D32", label=r"$K_r \vee C_5$ max $d_i(L)$")
    ax2.bar(x + 1.5*w, q_c5, width=w, color="#C55A11", label=r"$K_r \vee C_5$ max $d_i(Q)$")
    ax2.set_yscale("log")
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"$r={r}$" for r in rs])
    ax2.set_ylabel("Largest Nonzero Invariant Factor", fontsize=8.8)
    ax2.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_cones_and_joins.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig3_line_graph_zp_duality() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ax = axes[0]
    ax.set_title(r"(a) Universal $\mathbf{Z}_{(p)}$ Line-Graph Duality ($A$ general; $L,Q$ $k$-reg.)", fontsize=9.1, fontweight="bold")
    families = [r"$K_4$" + "\n($k=3$)", r"$K_{3,3}$" + "\n($k=3$)", r"Petersen" + "\n($k=3$)", r"$K_5$" + "\n($k=4$)", r"$K_6$" + "\n($k=5$)"]
    n_vals = [4, 6, 10, 5, 6]
    m_vals = [6, 9, 15, 10, 15]
    x = np.arange(len(families))
    w = 0.34
    ax.bar(x - w/2, n_vals, width=w, color="#2C5AA0", label=r"Vertices $n$ (base $G$)")
    ax.bar(x + w/2, m_vals, width=w, color="#C55A11", label=r"Edges $m = nk/2$ (line graph $\mathcal{L}(G)$)")
    ax.set_xticks(x)
    ax.set_xticklabels(families)
    ax.set_ylabel("Ambient Matrix Order", fontsize=8.8)
    for i in range(len(families)):
        ax.text(x[i] - w/2, n_vals[i] + 0.3, str(n_vals[i]), ha="center", fontsize=8)
        ax.text(x[i] + w/2, m_vals[i] + 0.3, str(m_vals[i]), ha="center", fontsize=8)
    ax.legend(fontsize=7.6, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Triangular Graphs $T(a)=\mathcal{L}(K_a)$ Exact Factor Growth", fontsize=9.6, fontweight="bold")
    as_ = [3, 4, 5, 6]
    top_A = [2, 2, 6, 8]
    top_L = [3, 24, 40, 60]
    top_Q = [4, 16, 84, 240]
    xa = np.arange(len(as_))
    w2 = 0.25
    ax2.bar(xa - w2, top_A, width=w2, color="#2C5AA0", label=r"Max finite $d_i(A(T(a)))$")
    ax2.bar(xa, top_L, width=w2, color="#2E7D32", label=r"Max finite $d_i(L(T(a)))$")
    ax2.bar(xa + w2, top_Q, width=w2, color="#7B1FA2", label=r"Max finite $d_i(Q(T(a)))$")
    ax2.set_yscale("log")
    ax2.set_xticks(xa)
    ax2.set_xticklabels([f"$a={a}$" for a in as_])
    ax2.set_ylabel("Largest Nonzero Invariant Factor", fontsize=8.8)
    for i in range(len(as_)):
        ax2.text(xa[i] - w2, top_A[i] * 1.15, str(top_A[i]), ha="center", fontsize=7.6)
        ax2.text(xa[i], top_L[i] * 1.15, str(top_L[i]), ha="center", fontsize=7.6)
        ax2.text(xa[i] + w2, top_Q[i] * 1.15, str(top_Q[i]), ha="center", fontsize=7.6)
    ax2.legend(fontsize=7.5, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_line_graph_zp_duality.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    _ = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    fig1_unbalanced_multipartite()
    fig2_cones_and_joins()
    fig3_line_graph_zp_duality()
    print("F129 figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
