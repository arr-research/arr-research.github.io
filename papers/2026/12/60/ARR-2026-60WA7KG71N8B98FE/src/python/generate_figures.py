#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF figures for Frontier F110
(ARR-2026-60WA7KG71N8B98FE): Universal Integral Smith Normal Forms of Graph
Joins, Complete Multipartite Graphs, Generalized Wheels, and Lexicographic Products.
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
        "axes.titlesize": 10.3,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.0,
        "xtick.labelsize": 8.4,
        "ytick.labelsize": 8.4,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def make_fig1(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): TRUE entrywise matrix values of V D(K_2 v G_house) V^T (7x7)
    # G_house on 5 vertices: edges (0,1),(1,2),(2,3),(3,0),(2,4),(3,4)
    A = np.zeros((5, 5), dtype=int)
    for u, v in [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]:
        A[u, v] = 1
        A[v, u] = 1
    C = np.zeros((7, 7), dtype=int)
    C[0, 1] = 1
    C[1, 0] = 1
    C[2:, 2:] = -A - 2 * np.eye(5, dtype=int)

    im = ax1.imshow(C, cmap="RdBu_r", vmin=-2.2, vmax=2.2, interpolation="nearest", aspect="equal")
    for i in range(7):
        for j in range(7):
            val = int(C[i, j])
            color = "white" if abs(val) >= 2 else "#111111"
            ax1.text(j, i, str(val), ha="center", va="center", fontsize=8.5, color=color, fontweight="bold" if val != 0 else "normal")
    ax1.axhline(1.5, color="#111111", lw=1.4, ls="--")
    ax1.axvline(1.5, color="#111111", lw=1.4, ls="--")
    ax1.set_xticks(range(7))
    ax1.set_yticks(range(7))
    ax1.set_xticklabels([r"$c_1$", r"$c_2$", r"$v_0$", r"$v_1$", r"$v_2$", r"$v_3$", r"$v_4$"])
    ax1.set_yticklabels([r"$c_1$", r"$c_2$", r"$v_0$", r"$v_1$", r"$v_2$", r"$v_3$", r"$v_4$"])
    ax1.set_title(r"(a) Theorem 2.1(ii): Exact $V D(K_2 \vee G_{\mathrm{house}}) V^T$")
    ax1.set_xlabel(r"Exact entries: $H_2 \oplus (-A(G_{\mathrm{house}}) - 2 I_5)$")

    # Panel (b): Universal (-1)-augmented congruence block-decoupling schematic vs k-fold join order
    ks = list(range(2, 9))
    # For K_{m,...,m} (k parts of size 4): ambient N = 4k vs reduced arrowhead core k+1
    N_mp = [4 * k for k in ks]
    core_mp = [k + 1 for k in ks]
    N_lex = [5 * k for k in ks]  # G_house[K_m] for m=k
    core_lexK = [5 for _ in ks]
    core_lexE = [10 for _ in ks]
    ax2.plot(ks, N_mp, color="#1f5a8a", marker="o", lw=1.8, ms=4.6, label=r"$K_{4,\dots,4}$ ($k$ parts): ambient $N = 4k$")
    ax2.plot(ks, core_mp, color="#1f5a8a", marker="o", lw=1.5, ms=3.8, ls="--", label=r"Theorem 3.1 core $\mathcal{B}$: size $k+1$")
    ax2.plot(ks, N_lex, color="#c04c2f", marker="s", lw=1.8, ms=4.6, label=r"Lexicographic $G_{\mathrm{house}}[H_m]$ ($m=k$): $N = 5m$")
    ax2.plot(ks, core_lexE, color="#2d7d46", marker="^", lw=1.6, ms=4.2, ls="-.", label=r"Theorem 5.1(ii) $G_{\mathrm{house}}[\overline{K_m}]$ core: $2n = 10$")
    ax2.plot(ks, core_lexK, color="#c04c2f", marker="s", lw=1.5, ms=3.8, ls="--", label=r"Theorem 5.1(i) $G_{\mathrm{house}}[K_m]$ core: $n = 5$")
    ax2.set_xlabel(r"Number of parts $k$ / fiber size $m$")
    ax2.set_ylabel(r"Matrix dimension")
    ax2.set_title("(b) Unimodular Core Compression across Joins & Blow-Ups")
    ax2.grid(True, alpha=0.25, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.2)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig1_join_2cone_duality.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig2(fig_dir: Path, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): Uniform complete multipartite K_{m,...,m} (k parts) largest invariant factor vs m
    ms = list(range(3, 13))
    for k, color, mk in [(2, "#1f5a8a", "o"), (3, "#c04c2f", "s"), (4, "#2d7d46", "^"), (5, "#7b4397", "D")]:
        # kappa = -k - 1; a = (m-2,...,m-2)
        # W = |(k+1)(m-2)^k + 2k(m-2)^{k-1}| = (m-2)^{k-1} * ((k+1)(m-2) + 2k) = (m-2)^{k-1} * ((k+1)m - 2)
        # If k+1 is odd (k even): kappa odd => top factor = 2*W / prod(dt[:k-1])
        #   if m even => m-2 even, dt = [2, m-2,...,m-2], prod(dt[:k-1]) = 2*(m-2)^{k-2} => top = (m-2)*((k+1)m - 2)
        #   if m odd  => m-2 odd, dt = [1, m-2,...,m-2, 2(m-2)] => prod(dt[:k-1]) = (m-2)^{k-2} => top = 2*(m-2)*((k+1)m - 2)
        # If k+1 is even (k odd): kappa even => top factor = W / (m-2)^{k-2} = (m-2)*((k+1)m - 2)
        tops = []
        for m in ms:
            a = m - 2
            val = a * ((k + 1) * m - 2)
            if (k % 2 == 0) and (m % 2 == 1):
                val *= 2
            tops.append(val)
        ax1.plot(ms, tops, color=color, marker=mk, lw=1.7, ms=4.5, label=rf"$K_{{m,\dots,m}}$ ($k = {k}$ parts)")
    ax1.set_yscale("log")
    ax1.set_xlabel(r"Uniform part size $m \geq 3$ (note $m=2$ drops to nullity $k-1$)")
    ax1.set_ylabel(r"Largest invariant factor $s_{\max}$ (log scale)")
    ax1.set_title(r"(a) Theorem 3.1: Parity Oscillations in $K_{m,\dots,m}$")
    ax1.grid(True, which="both", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Exact non-unit invariant factors across Table 1 multipartite regimes from JSON
    t1 = {row["label"]: row for row in data["table1"] if row["kind"] == "mp"}
    ordered = [
        ("K_{2,2,4,6}", r"$K_{2,2,4,6}$" + "\n($r_2=2$, null=1)"),
        ("K_{2,4,6}", r"$K_{2,4,6}$" + "\n($r_2=1$, even $\\kappa$)"),
        ("K_{3,5,7}", r"$K_{3,5,7}$" + "\n($r_2=0$, even $\\kappa$)"),
        ("K_{4,4,4}", r"$K_{4,4,4}$" + "\n($r_2=0$, even $\\kappa$)"),
        ("K_4 v bar{K_3} (W=0)", r"$K_4 \vee \overline{K_3}$" + "\n($W=0$, null=1)"),
        ("K_7 v K_{4,4,4} (W=0)", r"$K_7 \vee K_{4,4,4}$" + "\n($W=0$, null=1)"),
    ]
    xs = np.arange(len(ordered))
    s_max_nz = [t1[k]["non_trivial"][-1] for k, _ in ordered]
    zeros = [t1[k]["zeros"] for k, _ in ordered]
    colors = ["#2d7d46" if z == 0 else "#c04c2f" for z in zeros]
    bars = ax2.bar(xs, s_max_nz, width=0.55, color=colors, edgecolor="#222222", lw=0.8)
    ax2.set_yscale("log")
    ax2.set_xticks(xs)
    ax2.set_xticklabels([lbl for _, lbl in ordered], fontsize=7.3)
    ax2.set_ylabel(r"Largest nonzero invariant factor (log scale)")
    ax2.set_title(r"(b) Exact Multipartite Regimes (Green: Nonsing., Red: Sing.)")
    ax2.grid(True, axis="y", which="both", alpha=0.22, lw=0.6)
    for rect, val, z in zip(bars, s_max_nz, zeros):
        tag = f"{val}" if z == 0 else f"{val} (0^{z})"
        ax2.text(rect.get_x() + rect.get_width() / 2, val * 1.15, tag, ha="center", va="bottom", fontsize=7.4)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig2_multipartite_parity_law.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig3(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): Generalized wheel K_a v C_m (a=1..8, m=3..12) Diophantine resonance phase map
    a_vals = list(range(1, 9))
    m_vals = list(range(3, 13))
    # Categories: 0 = regular nonsingular odd, 1 = unimodular odd (det=+-1), 2 = unique singular odd (K6 v C5),
    # 3 = regular even (nullity 1), 4 = nullity-2 even (K3 v C8, K4 v C6)
    grid = np.zeros((len(a_vals), len(m_vals)), dtype=int)
    labels = [["" for _ in m_vals] for _ in a_vals]
    for ia, a in enumerate(a_vals):
        for im, m in enumerate(m_vals):
            if m % 2 == 1:
                top = abs((a - 2) * m - 4 * (a - 1))
                labels[ia][im] = str(top)
                if top == 0:
                    grid[ia, im] = 2
                elif top == 1:
                    grid[ia, im] = 1
                else:
                    grid[ia, im] = 0
            else:
                s = m // 2
                g = math.gcd(s, a - 1)
                val = abs((a - 2) * s - 2 * (a - 1))
                sec = (s // g) * val
                if sec == 0:
                    grid[ia, im] = 4
                    labels[ia][im] = f"{g},0"
                else:
                    grid[ia, im] = 3
                    labels[ia][im] = f"{sec}" if g == 1 else f"{g},{sec}"

    cmap = matplotlib.colors.ListedColormap(["#dce8f5", "#2d7d46", "#c04c2f", "#f4ecd8", "#7b4397"])
    ax1.imshow(grid, cmap=cmap, vmin=0, vmax=4, aspect="auto", origin="lower")
    for ia in range(len(a_vals)):
        for im in range(len(m_vals)):
            cat = grid[ia, im]
            fg = "white" if cat in (1, 2, 4) else "#111111"
            ax1.text(im, ia, labels[ia][im], ha="center", va="center", fontsize=7.0, color=fg,
                     fontweight="bold" if cat in (1, 2, 4) else "normal")
    ax1.set_xticks(range(len(m_vals)))
    ax1.set_xticklabels([str(m) for m in m_vals])
    ax1.set_yticks(range(len(a_vals)))
    ax1.set_yticklabels([str(a) for a in a_vals])
    ax1.set_xlabel(r"Cycle length $m$ in $K_a \vee C_m$")
    ax1.set_ylabel(r"Cone size $a$")
    ax1.set_title(r"(a) Theorem 4.1: Generalized Wheel Resonances ($K_a \vee C_m$)")

    # Panel (b): Legend / summary of the 3 Diophantine families + odd/even determinant trajectories for a=1..6
    ms_odd = [3, 5, 7, 9, 11, 13]
    for a, color, mk in [(1, "#1f5a8a", "o"), (2, "#555555", "s"), (3, "#2d7d46", "^"), (4, "#c04c2f", "D"), (6, "#7b4397", "v")]:
        vals = [abs((a - 2) * m - 4 * (a - 1)) for m in ms_odd]
        ax2.plot(ms_odd, vals, color=color, marker=mk, lw=1.7, ms=4.8, label=rf"$a = {a}$: $|{a-2}m - {4*(a-1)}|$")
    ax2.scatter([7, 9], [1, 1], s=75, facecolors="none", edgecolors="#2d7d46", lw=1.8, zorder=5)
    ax2.scatter([5], [0], s=85, facecolors="none", edgecolors="#7b4397", lw=1.8, zorder=5)
    ax2.annotate(r"Unique odd sing. $K_6 \vee C_5$", xy=(5, 0), xytext=(6.2, 5.5),
                 arrowprops=dict(arrowstyle="->", color="#7b4397", lw=1.0), fontsize=7.8, color="#7b4397")
    ax2.annotate(r"Unimodular $K_3 \vee C_7, K_3 \vee C_9$", xy=(8, 1), xytext=(8.2, 11.5),
                 arrowprops=dict(arrowstyle="->", color="#2d7d46", lw=1.0), fontsize=7.8, color="#2d7d46")
    ax2.set_xlabel(r"Odd cycle length $m$")
    ax2.set_ylabel(r"Top invariant factor $|(a-2)m - 4(a-1)|$")
    ax2.set_title("(b) Odd Wheel Trajectories: Unimodular & Singular Points")
    ax2.grid(True, alpha=0.25, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.4)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig3_gen_wheels_and_lex.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    setup_style()
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "data" / "f110_exact_verification.json").read_text(encoding="utf-8"))
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir)
    make_fig2(fig_dir, data)
    make_fig3(fig_dir)
    print("F110_FIGURES_GENERATED=True")


if __name__ == "__main__":
    main()
