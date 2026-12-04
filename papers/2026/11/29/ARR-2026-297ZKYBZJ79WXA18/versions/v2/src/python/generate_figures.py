"""
Generate 2 publication-grade vector PDF figures for ARR-2026-297ZKYBZJ79WXA18 v2:
  1. paper/figures/fig1_staircase_circuit_imbalance.pdf
  2. paper/figures/fig2_architecture_and_mpg.pdf

All curves are computed from exact analytical formulas (explicitly correcting v1's
10x vertical-axis error on n^2 * log2(M) = 16 * log2(M) at n=4).
"""

from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

OUT_DIR = Path(__file__).resolve().parent.parent.joinpath("paper", "figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.07, right=0.98, top=0.88, bottom=0.14)

    # Panel (a): Exact log2 kappa(H_n(M)) = (n-1) * log2(M)
    log10_M = np.linspace(1.0, 12.0, 200)
    log2_M = log10_M * math.log2(10.0)
    ns = [4, 8, 12, 16, 20]
    colors = ["#4c72b0", "#55a868", "#dd8452", "#8172b3", "#c44e52"]

    for n, col in zip(ns, colors):
        y = (n - 1) * log2_M
        ax1.plot(log10_M, y, color=col, lw=2.0, label=f"$n={n}$ ($\\kappa = M^{{{n-1}}}$)")

    # Mark IEEE-754 float64 53-bit significand barrier
    ax1.axhline(53.0, color="#222222", ls="--", lw=1.25)
    ax1.text(1.2, 66.0, "IEEE-754 float64 exact integer ceiling (53 bits)",
             fontsize=8.0, color="#222222", style="italic")

    # Mark exact verified points from Suite B
    pts = [(4, 12), (8, 1), (12, 4), (16, 6), (20, 12)]
    for n_p, exp10 in pts:
        yv = (n_p - 1) * exp10 * math.log2(10.0)
        ax1.scatter([exp10], [yv], color="#111111", s=26, zorder=5)
    ax1.annotate("Verified $(n{=}20, M{=}10^{12})$\n$\\kappa = 10^{228}$ (758 bits)",
                 xy=(12.0, 19.0 * 12.0 * math.log2(10.0)),
                 xytext=(6.2, 660.0),
                 fontsize=8.0,
                 bbox=dict(boxstyle="round,pad=0.3", fc="#fff8f0", ec="#c44e52", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#c44e52", lw=1.1))

    ax1.set_title("(a) Exact Circuit-Imbalance Amplification $\\log_2 \\kappa(H_n(M))$")
    ax1.set_xlabel("$\\log_{10} M$ (staircase amplification factor)")
    ax1.set_ylabel("Exact bit-length $\\log_2 \\kappa(H_n(M)) = (n-1)\\log_2 M$")
    ax1.set_xlim(1.0, 12.3)
    ax1.set_ylim(0, 820)
    ax1.grid(True, alpha=0.25, ls=":")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Corrected exact scaling comparison at n=4 (log-scale y-axis)
    # Explicitly shows exact 16 * log2(M) (at M=10^12: 637.8, fixing v1's 10x error!)
    n_fix = 4
    exact_n2_log2M = (n_fix ** 2) * log2_M                      # 16 * log2(M) -> 637.8 at M=10^12
    exact_log2_kappa = (n_fix - 1) * log2_M                     # 3 * log2(M)  -> 119.6 at M=10^12
    dhnv_bound = (n_fix ** 2) * np.log2(np.power(10.0, 3.0 * log10_M) + n_fix)  # n^2 * log2(kappa + n)
    # Wait: for M^3 = 10^36, 10^36 fits in float64 easily (max ~ 10^308)!
    ax2.plot(log10_M, dhnv_bound, color="#8172b3", lw=2.0, ls="-.",
             label="DHNV scaling $n^2 \\log_2(\\kappa + n)$ ($n=4$)")
    ax2.plot(log10_M, exact_n2_log2M, color="#c44e52", lw=2.2,
             label="Exact $n^2 \\log_2 M = 16 \\log_2 M$ (at $10^{12}$: $637.8$)")
    ax2.plot(log10_M, exact_log2_kappa, color="#2b6cb0", lw=2.0, ls="--",
             label="Circuit bit-length $\\log_2 \\kappa = 3 \\log_2 M$ (at $10^{12}$: $119.6$)")

    # Plot verified n=4 sweep points on exact_n2_log2M and exact_log2_kappa
    sweep_exp = [1.0, 2.0, 4.0, 6.0, 12.0]
    for e in sweep_exp:
        ax2.scatter([e], [16.0 * e * math.log2(10.0)], color="#c44e52", s=22, zorder=5)
        ax2.scatter([e], [3.0 * e * math.log2(10.0)], color="#2b6cb0", s=22, zorder=5)

    ax2.annotate("$16 \\log_2(10^{12}) = 637.8$",
                 xy=(12.0, 16.0 * 12.0 * math.log2(10.0)),
                 xytext=(7.0, 820.0),
                 fontsize=8.0, color="#c44e52",
                 arrowprops=dict(arrowstyle="->", color="#c44e52", lw=1.0))
    ax2.annotate("$3 \\log_2(10^{12}) = 119.6$",
                 xy=(12.0, 3.0 * 12.0 * math.log2(10.0)),
                 xytext=(7.3, 250.0),
                 fontsize=8.0, color="#2b6cb0",
                 arrowprops=dict(arrowstyle="->", color="#2b6cb0", lw=1.0))

    ax2.set_title("(b) Corrected Exact Bit-Complexity Scaling at $n = 4$")
    ax2.set_xlabel("$\\log_{10} M$ (staircase amplification factor)")
    ax2.set_ylabel("Exact complexity measure (linear scale)")
    ax2.set_xlim(1.0, 12.4)
    ax2.set_ylim(0, 2150)
    ax2.grid(True, alpha=0.25, ls=":")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    out = OUT_DIR.joinpath("fig1_staircase_circuit_imbalance.pdf")
    fig.savefig(out, format="pdf", bbox_inches="tight")
    plt.close(fig)
    print("Saved:", out)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.45), dpi=300,
                                   gridspec_kw={"width_ratios": [1.08, 1.0]})
    fig.subplots_adjust(wspace=0.26, left=0.06, right=0.98, top=0.88, bottom=0.14)

    # Panel (a): Complete classification of all C(5,2)=10 circuits of H_4(2) = [L_4(2) | I_4]
    n = 4
    M = 2
    intervals = [(p, q) for p in range(n) for q in range(p, n)]
    mat = np.zeros((len(intervals), 2 * n))
    labels = []
    for idx, (p, q) in enumerate(intervals):
        labels.append(f"$[{p},{q}]$")
        for j in range(p, q + 1):
            mat[idx, j] = M ** (j - p)
        mat[idx, n + p] = -1.0
        if q + 1 < n:
            mat[idx, n + q + 1] = M ** (q + 1 - p)

    # Visualize signed log-magnitude so +/- entries and powers of M are crystal clear
    disp = np.sign(mat) * np.log2(np.abs(mat) + 1.0)
    im = ax1.imshow(disp, cmap="RdBu_r", aspect="auto", vmin=-3.5, vmax=3.5)

    for r in range(len(intervals)):
        for c in range(2 * n):
            val = int(round(mat[r, c]))
            if val != 0:
                txt_col = "white" if abs(val) >= 4 else "#111111"
                ax1.text(c, r, f"{val:+d}" if val < 0 else f"{val}",
                         ha="center", va="center", fontsize=8.0, fontweight="bold", color=txt_col)
            else:
                ax1.text(c, r, "0", ha="center", va="center", fontsize=7.0, color="#aaaaaa")

    # Highlight the spanning circuit [0, 3] (row 3) that attains kappa = M^(n-1) = 8!
    span_row = intervals.index((0, 3))
    rect = mpatches.Rectangle((-0.48, span_row - 0.48), 2 * n - 0.04, 0.96,
                              fill=False, edgecolor="#d62728", lw=2.2)
    ax1.add_patch(rect)
    ax1.axvline(n - 0.5, color="#222222", lw=1.6, ls="--")

    col_labels = [f"$u_{j}$" for j in range(n)] + [f"$v_{j}$" for j in range(n)]
    ax1.set_xticks(range(2 * n))
    ax1.set_xticklabels(col_labels)
    ax1.set_yticks(range(len(intervals)))
    ax1.set_yticklabels(labels)
    ax1.set_title("(a) All $\\binom{5}{2}=10$ Circuits of $H_4(2)=[L_4(2)\\mid I_4]$ (Thm 9)")
    ax1.set_xlabel("Coordinates $(u_0,\\dots,u_3 \\mid v_0,\\dots,v_3)$; red box attains $\\kappa = 2^3 = 8$")
    ax1.set_ylabel("Interval support $[p, q]$")

    # Panel (b): Multi-Value MPG 3-Stratum Architecture (Suite E2: nu in {-7/2, 0, 11/3})
    ax2.set_xlim(-0.2, 10.2)
    ax2.set_ylim(-0.3, 6.5)
    ax2.axis("off")
    ax2.set_title("(b) Multi-Value MPG Strata & Saddle Certificate (Thms 15-19)")

    # Three stratum shaded boxes
    strata = [
        (0.2, 4.35, 9.6, 1.75, "#e8f5e9", "#2e7d32", "Stratum $\\nu = +11/3$ (Max bridge $v_7$ locks in here)"),
        (0.2, 2.25, 9.6, 1.75, "#e3f2fd", "#1565c0", "Stratum $\\nu = 0$ (Min bridge $v_8$ locks in here)"),
        (0.2, 0.15, 9.6, 1.75, "#ffebee", "#c62828", "Stratum $\\nu = -7/2$ (lowest cycle stratum)"),
    ]
    for x0, y0, w, h, fc, ec, title in strata:
        box = mpatches.FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.12",
                                      fc=fc, ec=ec, lw=1.2)
        ax2.add_patch(box)
        ax2.text(x0 + 0.25, y0 + h - 0.28, title, fontsize=8.0, fontweight="bold", color=ec)

    # Nodes: (x, y, label, is_max, color) — ordered so bridge edges (7->4, 7->2, 8->2, 8->4) are crisp and crossing-free!
    nodes = {
        6: (1.5, 5.0, "$v_6$", True, "#2e7d32"),
        5: (3.8, 5.0, "$v_5$", False, "#2e7d32"),
        4: (6.1, 5.0, "$v_4$", True, "#2e7d32"),
        7: (8.6, 5.0, "$v_7$", True, "#2e7d32"),
        3: (2.2, 2.9, "$v_3$", True, "#1565c0"),
        2: (5.6, 2.9, "$v_2$", False, "#1565c0"),
        8: (8.6, 2.9, "$v_8$", False, "#1565c0"),
        1: (2.2, 0.8, "$v_1$", False, "#c62828"),
        0: (5.6, 0.8, "$v_0$", True, "#c62828"),
    }

    for nid, (nx, ny, lbl, is_m, col) in nodes.items():
        if is_m:
            # Circle for Max
            circ = mpatches.Circle((nx, ny), 0.38, fc="white", ec=col, lw=1.8, zorder=4)
            ax2.add_patch(circ)
        else:
            # Square for Min
            sq = mpatches.Rectangle((nx - 0.35, ny - 0.35), 0.70, 0.70, fc="white", ec=col, lw=1.8, zorder=4)
            ax2.add_patch(sq)
        ax2.text(nx, ny, lbl, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#111111", zorder=5)

    def draw_edge(u, v, lbl, color="#222222", rad=0.0, ls="-", lw=1.4, tx_off=(0, 0)):
        x1, y1 = nodes[u][0], nodes[u][1]
        x2, y2 = nodes[v][0], nodes[v][1]
        ax2.annotate("", xy=(x2, y2), xytext=(x1, y1),
                     arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, ls=ls,
                                     shrinkA=14, shrinkB=14,
                                     connectionstyle=f"arc3,rad={rad}"),
                     zorder=3)
        mx = 0.5 * (x1 + x2) + tx_off[0]
        my = 0.5 * (y1 + y2) + tx_off[1]
        ax2.text(mx, my, lbl, ha="center", va="center", fontsize=7.5, color=color,
                 bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85), zorder=6)

    # Optimal same-level cycle & bridge edges (solid) — exact match to Suite E2 edges_e2!
    draw_edge(4, 5, "$+4$", "#2e7d32", rad=0.0, tx_off=(0, 0.24))
    draw_edge(5, 6, "$+4$", "#2e7d32", rad=0.0, tx_off=(0, 0.24))
    draw_edge(6, 4, "$+3$", "#2e7d32", rad=0.25, tx_off=(0, -0.52))
    draw_edge(7, 4, "$+10$", "#2e7d32", rad=0.0, tx_off=(0, 0.24))

    draw_edge(2, 3, "$+5$", "#1565c0", rad=-0.16, tx_off=(0, 0.28))
    draw_edge(3, 2, "$-5$", "#1565c0", rad=-0.16, tx_off=(0, -0.28))
    draw_edge(8, 2, "$0$", "#1565c0", rad=0.0, tx_off=(0, 0.24))

    draw_edge(0, 1, "$-3$", "#c62828", rad=-0.16, tx_off=(0, 0.28))
    draw_edge(1, 0, "$-4$", "#c62828", rad=-0.16, tx_off=(0, -0.28))

    # Suboptimal cross-stratum transitions (dashed gray) — exact match to Suite E2 edges_e2!
    draw_edge(7, 2, "$+50$ (down)", "#666666", rad=-0.08, ls="--", lw=1.1, tx_off=(-0.45, 0.36))
    draw_edge(7, 0, "$+99$ (down)", "#666666", rad=-0.28, ls="--", lw=1.0, tx_off=(0.75, -0.55))
    draw_edge(8, 4, "$-99$ (up)", "#666666", rad=0.10, ls="--", lw=1.1, tx_off=(0.55, 0.36))

    # Legend note at bottom
    ax2.text(5.0, -0.18, "Circle = Max vertex, Square = Min vertex; solid = optimal same-level ($\\nu$-preserving), dashed = strict cross-stratum",
             ha="center", va="center", fontsize=7.6, color="#333333", style="italic")

    out = OUT_DIR.joinpath("fig2_architecture_and_mpg.pdf")
    fig.savefig(out, format="pdf", bbox_inches="tight")
    plt.close(fig)
    print("Saved:", out)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
