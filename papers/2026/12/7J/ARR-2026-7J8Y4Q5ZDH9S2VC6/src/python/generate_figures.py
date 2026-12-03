#!/usr/bin/env python3
"""
generate_figures.py
Generates 3 publication-quality vector PDF figures for Frontier F99 (ARR-2026-7J8Y4Q5ZDH9S2VC6).
"""
from __future__ import annotations

import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

HERE = Path(__file__).resolve()
FIG_DIR = HERE.parent.parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.3,
    "figure.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1))

    # Panel (a): Universal 4-term exact sequence & Sylvester duality schematic
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title("(a) Universal Four-Term Line-Graph Exact Sequence", fontweight="bold", pad=8)

    boxes = [
        (0.4, 7.6, 9.2, 1.8, "#E8F0FE", "#1A56DB",
         "Line-Graph Adjacency $A(L(G)) = B(G)^T B(G) - 2 I_M$\n"
         "Odd-Prime Duality ($\\mathbb{Z}[1/2]$): $I_N \\oplus (-A(L(G))) \\sim I_M \\oplus (Q(G) - 2 I_N)$"),
        (0.4, 4.3, 9.2, 2.3, "#E6F4EA", "#137333",
         "Canonical Exact Sequence ($M \\geq N$, $\\det(Q(G)-2I_N) \\neq 0$, map $B^T$):\n"
         "$0 \\to \\mathbb{Z}/2\\mathbb{Z} \\to \\mathbb{Z}^N/(Q(G)-2I_N)\\mathbb{Z}^N "
         "\\to \\mathbb{Z}^M/A(L(G))\\mathbb{Z}^M \\to (\\mathbb{Z}/2\\mathbb{Z})^{M-N+1} \\to 0$"),
        (0.4, 0.9, 4.3, 2.4, "#FEF3C7", "#B45309",
         "Exact $\\mathbb{F}_2$-Rank Law\n"
         "$\\mathrm{rank}_{\\mathbb{F}_2}(A(L(G))) = 2\\lfloor(N-1)/2\\rfloor$\n"
         "Odd $N$: $N-1$  |  Even $N$: $N-2$"),
        (5.3, 0.9, 4.3, 2.4, "#F3E8FF", "#6D28D9",
         "Integer Exponent Bounds\n"
         "$T(n)$ even: $s_M \\mid (n-2)(n-4)$\n"
         "$K_m \\times K_m$: $s_{m^2} \\mid 2(m-1)(m-2)$"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.16", facecolor=fc, edgecolor=ec, linewidth=1.3)
        ax1.add_patch(rect)
        ax1.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8.0, color="#111827")

    ax1.annotate("", xy=(5.0, 6.75), xytext=(5.0, 7.55), arrowprops=dict(arrowstyle="->", color="#1A56DB", lw=1.4))
    ax1.annotate("", xy=(2.55, 3.45), xytext=(3.8, 4.25), arrowprops=dict(arrowstyle="->", color="#137333", lw=1.3))
    ax1.annotate("", xy=(7.45, 3.45), xytext=(6.2, 4.25), arrowprops=dict(arrowstyle="->", color="#137333", lw=1.3))

    # Panel (b): Triangular graph T(n) = L(K_n) invariant-factor staircases (n = 5, 6, 7, 8)
    colors = ["#1A56DB", "#DC2626", "#059669", "#7C3AED"]
    markers = ["o", "s", "^", "D"]
    for idx, n in enumerate([5, 6, 7, 8]):
        M = n * (n - 1) // 2
        if n % 2 == 1:
            diag = [1] * (n - 1) + [2] * (M - 2 * n + 2) + [2 * (n - 4)] * (n - 2) + [2 * (n - 2) * (n - 4)]
        else:
            diag = [1] * (n - 2) + [2] * (M - 2 * n + 3) + [2 * (n - 4)] * (n - 2) + [(n - 2) * (n - 4)]
        diag.sort()
        xs = list(range(1, M + 1))
        ys = [math.log10(x) for x in diag]
        ax2.step(xs, ys, where="mid", color=colors[idx], lw=1.7, label=f"$T({n})$ ($M={M}$)")
        ax2.scatter(xs, ys, color=colors[idx], marker=markers[idx], s=18, zorder=4)

    ax2.set_title("(b) Triangular Graph Staircases $\\log_{10} s_i(A(T(n)))$ ($5 \\leq n \\leq 8$)", fontweight="bold", pad=8)
    ax2.set_xlabel("Invariant-factor index $i$")
    ax2.set_ylabel("$\\log_{10} s_i(A(T(n)))$")
    ax2.set_ylim(-0.08, 1.65)
    ax2.grid(True, alpha=0.25, linestyle="--")
    ax2.legend(loc="upper left", frameon=True)

    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig1_duality_and_triangular.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    # Panel (a): Symmetric Rook graph K_m x K_m staircases (m = 3, 4, 5, 6)
    colors = ["#1A56DB", "#D97706", "#059669", "#7C3AED"]
    for idx, m in enumerate([3, 4, 5, 6]):
        M = m * m
        diag = [1] * (2 * m - 2) + [2] * ((m - 2) ** 2) + [2 * (m - 2)] * (2 * m - 3) + [2 * (m - 1) * (m - 2)]
        diag.sort()
        xs = [i / M for i in range(1, M + 1)]
        ys = [math.log10(x) for x in diag]
        ax1.step(xs, ys, where="mid", color=colors[idx], lw=1.8, label=f"$K_{m} \\times K_{m}$ ($M={M}$)")

    ax1.set_title("(a) Symmetric Rook Staircases $A(K_m \\times K_m)$ ($3 \\leq m \\leq 6$)", fontweight="bold", pad=8)
    ax1.set_xlabel("Normalized index $i / m^2$")
    ax1.set_ylabel("$\\log_{10} s_i$")
    ax1.set_ylim(-0.08, 1.75)
    ax1.grid(True, alpha=0.25, linestyle="--")
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Ladder Rook K_2 x K_b = L(K_{2,b}) rank, nullity, and top nonzero factor (2 <= b <= 10)
    bs = list(range(2, 11))
    top_nz = [b - 2 for b in bs]
    nulls = [b - 1 for b in bs]
    x = list(range(len(bs)))
    w = 0.36
    ax2.bar([i - w / 2 for i in x], nulls, width=w, color="#DC2626", alpha=0.85, label="Nullity $= b - 1$")
    ax2.bar([i + w / 2 for i in x], top_nz, width=w, color="#1A56DB", alpha=0.85, label="Non-unit factor $b - 2$")
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"$b={b}$" for b in bs])
    ax2.set_ylabel("Value / Multiplicity")
    ax2.set_title("(b) Ladder Rook $A(K_2 \\times K_b)$ Nullity & Torsion ($2 \\leq b \\leq 10$)", fontweight="bold", pad=8)
    ax2.grid(True, axis="y", alpha=0.25, linestyle="--")
    ax2.legend(loc="upper left", frameon=True)

    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig2_rook_classifications.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    # Panel (a): Period-6 Wheel Line-Graph top nonzero invariant factor s_top (3 <= n <= 20)
    ns = list(range(3, 21))
    s_top = []
    cols = []
    for n in ns:
        rem = n % 6
        if rem == 0:
            s_top.append(4 * (n // 6) - 2)
            cols.append("#DC2626")
        elif rem == 3:
            s_top.append(max(2 * ((n - 3) // 6), 2 if n == 3 else 0))
            cols.append("#F59E0B")
        elif rem in (2, 4):
            s_top.append(2 * (n - 3))
            cols.append("#1A56DB")
        else:
            s_top.append(n - 3)
            cols.append("#059669")

    ax1.bar(ns, s_top, color=cols, edgecolor="#1F2937", linewidth=0.6)
    ax1.set_title("(a) Largest Nonzero Factor of $A(L(W_{n+1}))$ ($3 \\leq n \\leq 20$)", fontweight="bold", pad=8)
    ax1.set_xlabel("Rim length $n$ in $W_{n+1} = K_1 + C_n$")
    ax1.set_ylabel("Largest nonzero invariant factor")
    ax1.set_xticks(range(3, 21, 2))
    ax1.grid(True, axis="y", alpha=0.25, linestyle="--")
    legend_handles = [
        patches.Patch(color="#1A56DB", label="$n \\equiv 2, 4$ (mod 6): $2(n-3)$"),
        patches.Patch(color="#059669", label="$n \\equiv 1, 5$ (mod 6): $n-3$"),
        patches.Patch(color="#DC2626", label="$n \\equiv 0$ (mod 6): $4r-2$ (nullity 2)"),
        patches.Patch(color="#F59E0B", label="$n \\equiv 3$ (mod 6): $2r$ (nullity 2/3)"),
    ]
    ax1.legend(handles=legend_handles, loc="upper left", frameon=True, fontsize=7.6)

    # Panel (b): Nullity & F2-rank vs M = 2n across 3 <= n <= 20
    rk2 = [2 * (n // 2) for n in ns]
    nulls = [3 if n == 3 else (2 if n % 3 == 0 else 0) for n in ns]
    even_nz = [2 * n - rk2[i] - nulls[i] for i in range(len(ns))]

    ax2.plot(ns, rk2, "o-", color="#1A56DB", lw=1.6, ms=4.5, label="Unit mult $= \\mathrm{rank}_{\\mathbb{F}_2} = 2\\lfloor n/2\\rfloor$")
    ax2.plot(ns, even_nz, "s-", color="#059669", lw=1.6, ms=4.5, label="Even nonzero mult")
    ax2.plot(ns, nulls, "^--", color="#DC2626", lw=1.5, ms=5.0, label="Nullity ($0$, $2$, or $3$ at $n=3$)")
    ax2.set_title("(b) Period-3 Nullity Resonance & $\\mathbb{F}_2$-Rank of $A(L(W_{n+1}))$", fontweight="bold", pad=8)
    ax2.set_xlabel("Rim length $n$")
    ax2.set_ylabel("Multiplicity (out of $M = 2n$)")
    ax2.set_xticks(range(3, 21, 2))
    ax2.grid(True, alpha=0.25, linestyle="--")
    ax2.legend(loc="upper left", frameon=True, fontsize=8.0)

    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig3_wheel_line_period6.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("GENERATED_3_F99_FIGURES_OK")
