#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF figures for Frontier F111
(ARR-2026-0SPKZHRP9H917BHH): Universal Integral Smith Normal Forms of Seidel
Matrices and Two-Graphs.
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


def v2(x: int) -> int:
    if x == 0:
        return 9  # sentinel for singular (v_2 = +infty) plotted strictly above finite valuations
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def make_fig1(fig_dir: Path, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): Observed 2-adic valuation v_2(s_n) across all 36 random graphs in Suite 1 (n=4..15)
    by_n: dict[int, list[int]] = {}
    for row in data["suite1"]:
        by_n.setdefault(row["n"], []).append(v2(row["last_factor"]))
    ns = sorted(by_n.keys())
    colors = []
    for n in ns:
        if n % 2 == 0:
            colors.append("#1f5a8a")
        elif n % 4 == 3:
            colors.append("#2d7d46")
        else:
            colors.append("#c04c2f")
    for idx, n in enumerate(ns):
        vals = by_n[n]
        for j, val in enumerate(vals):
            ax1.scatter(n + (j - 1) * 0.14, val, color=colors[idx], s=42, zorder=4, edgecolors="#222222", lw=0.6)
    ax1.axhline(0, color="#1f5a8a", lw=0.9, ls=":", alpha=0.7)
    ax1.axhline(1, color="#2d7d46", lw=0.9, ls="--", alpha=0.7)
    ax1.axhline(2, color="#c04c2f", lw=0.9, ls="-.", alpha=0.7)
    ax1.axhline(9, color="#444444", lw=0.8, ls=":", alpha=0.6)
    ax1.set_xticks(ns)
    ax1.set_yticks([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
    ax1.set_yticklabels(["0", "1", "2", "3", "4", "5", "6", "7", "8", r"$\infty$"])
    ax1.set_ylim(-0.5, 9.7)
    ax1.set_xlabel(r"Graph order $n$")
    ax1.set_ylabel(r"2-adic valuation $v_2(s_n(S(G)))$")
    ax1.set_title(r"(a) Theorem 2.1: Universal Mod-4 2-Adic Trichotomy")
    ax1.grid(True, axis="y", alpha=0.22, lw=0.6)
    # Custom legend patches
    from matplotlib.lines import Line2D
    handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#1f5a8a", markeredgecolor="#222", ms=6.5, label=r"$n \equiv 0,2\ (\mathrm{mod}\ 4)$: $v_2 = 0$"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#2d7d46", markeredgecolor="#222", ms=6.5, label=r"$n \equiv 3\ (\mathrm{mod}\ 4)$: $v_2 = 1$"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#c04c2f", markeredgecolor="#222", ms=6.5, label=r"$n \equiv 1\ (\mathrm{mod}\ 4)$: $v_2 \geq 2$ or $\infty$"),
    ]
    ax1.legend(handles=handles, loc="upper left", frameon=True, framealpha=0.92, fontsize=7.4)

    # Panel (b): True entrywise Seidel matrix S(P(5)) vs switched conference matrix C_6
    q = 5
    qr = set((x * x) % q for x in range(1, q))
    SP = np.array([[0 if i == j else (-1 if ((i - j) % q) in qr else 1) for j in range(q)] for i in range(q)])
    C6 = np.zeros((6, 6), dtype=int)
    C6[0, 1:] = 1
    C6[1:, 0] = 1
    C6[1:, 1:] = SP
    ax2.imshow(C6, cmap="coolwarm", vmin=-1.3, vmax=1.3, interpolation="nearest", aspect="equal")
    for i in range(6):
        for j in range(6):
            val = int(C6[i, j])
            ax2.text(j, i, f"{val:+d}" if val != 0 else "0", ha="center", va="center", fontsize=8.8, color="#111111", fontweight="bold" if val != 0 else "normal")
    ax2.axhline(0.5, color="#111111", lw=1.3, ls="--")
    ax2.axvline(0.5, color="#111111", lw=1.3, ls="--")
    ax2.set_xticks(range(6))
    ax2.set_yticks(range(6))
    ax2.set_xticklabels([r"$\infty$", "0", "1", "2", "3", "4"])
    ax2.set_yticklabels([r"$\infty$", "0", "1", "2", "3", "4"])
    ax2.set_title(r"(b) Paley Conference Matrix $C_6$ ($C_6^2 = 5 I_6$)")
    ax2.set_xlabel(r"$\mathrm{SNF}(C_6) = (1^3, 5^3)$, $\mathrm{SNF}(S(P(5))) = (1^3, 5, 0)$")

    fig.tight_layout()
    fig.savefig(fig_dir / "fig1_seidel_trichotomy_paley.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig2(fig_dir: Path, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): Complete multipartite Seidel SNF top factor s_max = (2m-1)*((k-2)*m + 1) for uniform K_{m,...,m}
    ms = list(range(1, 11))
    for k, color, mk in [(2, "#1f5a8a", "o"), (3, "#c04c2f", "s"), (4, "#2d7d46", "^"), (5, "#7b4397", "D")]:
        # For k=2: SNF = (1^{2m-1}, 2m-1); for k>=3: s_max = (2m-1)*((k-2)*m + 1)
        tops = [(2 * m - 1) if k == 2 else (2 * m - 1) * ((k - 2) * m + 1) for m in ms]
        ax1.plot(ms, tops, color=color, marker=mk, lw=1.7, ms=4.5, label=rf"$K_{{m,\dots,m}}$ ($k = {k}$ parts)")
    ax1.set_yscale("log")
    ax1.set_xlabel(r"Uniform part size $m \geq 1$")
    ax1.set_ylabel(r"Largest invariant factor $s_{\max}(S(K_{m,\dots,m}))$")
    ax1.set_title(r"(a) Theorem 4.1: Uniform Multipartite Seidel Law")
    ax1.grid(True, which="both", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Heterogeneous complete multipartite Seidel SNF from f111_exact_verification.json
    s3_map = {tuple(row["parts"]): row["non1"] for row in data["suite3"]}
    wanted = [
        ((2, 2, 2), r"$K_{2,2,2}$"),
        ((2, 3, 4), r"$K_{2,3,4}$"),
        ((3, 3, 3), r"$K_{3,3,3}$"),
        ((2, 5, 5), r"$K_{2,5,5}$"),
        ((2, 2, 5, 5), r"$K_{2,2,5,5}$"),
        ((5, 5, 5, 5), r"$K_{5,5,5,5}$"),
    ]
    xs = np.arange(len(wanted))
    s_top = [s3_map[p][-1] for p, _ in wanted]
    s_pen = [s3_map[p][-2] if len(s3_map[p]) >= 2 else 1 for p, _ in wanted]
    w = 0.36
    ax2.bar(xs - w / 2, s_pen, width=w, color="#5a8bbd", edgecolor="#1f5a8a", lw=0.8, label=r"Penultimate factor $d_{k-2}$")
    b2 = ax2.bar(xs + w / 2, s_top, width=w, color="#d96b43", edgecolor="#8c2d19", lw=0.8, label=r"Top factor $W / \prod_{i=1}^{k-2} d_i$")
    ax2.set_yscale("log")
    ax2.set_xticks(xs)
    ax2.set_xticklabels([lbl for _, lbl in wanted], rotation=20, ha="right")
    ax2.set_ylabel(r"Invariant factor value (log scale)")
    ax2.set_title(r"(b) Theorem 4.1: Heterogeneous Multipartite Seidel Torsion")
    ax2.grid(True, axis="y", which="both", alpha=0.22, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    for rect, val in zip(b2, s_top):
        ax2.text(rect.get_x() + rect.get_width() / 2, val * 1.15, str(val), ha="center", va="bottom", fontsize=7.5)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig2_multipartite_seidel_law.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig3(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): Paley P(q) & Conference C_{q+1} exact invariant-factor multiplicities for primes q = 1 mod 4
    qs = [5, 13, 17, 29, 37, 41, 53, 61]
    xs = np.arange(len(qs))
    p_ones = [(q + 1) // 2 for q in qs]
    p_qs = [(q - 3) // 2 for q in qs]
    p_zeros = [1 for _ in qs]
    ax1.bar(xs, p_ones, color="#1f5a8a", label=r"Multiplicity of $1$: $(q+1)/2$")
    ax1.bar(xs, p_qs, bottom=p_ones, color="#c04c2f", label=r"Multiplicity of $q$: $(q-3)/2$")
    ax1.bar(xs, p_zeros, bottom=[a + b for a, b in zip(p_ones, p_qs)], color="#333333", label=r"Nullity ($0$): $1$")
    ax1.set_xticks(xs)
    ax1.set_xticklabels([f"q={q}" for q in qs])
    ax1.set_ylabel(r"Invariant-factor multiplicity count")
    ax1.set_title(r"(a) Theorem 5.1(ii): Paley Graph $\mathrm{SNF}(S(P(q)))$")
    ax1.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.5)

    # Panel (b): Twin-module unconditional Z-compression N -> k across mixed blow-ups & lexicographic products
    ms = list(range(1, 13))
    for k, color, mk in [(4, "#1f5a8a", "o"), (5, "#c04c2f", "s"), (6, "#2d7d46", "^")]:
        ax2.plot(ms, [k * m for m in ms], color=color, marker=mk, lw=1.7, ms=4.3, label=rf"Ambient $N = {k}m$ ($k={k}$ quotient)")
        ax2.axhline(k, color=color, lw=1.2, ls="--", alpha=0.7)
    ax2.text(7.2, 8.5, r"Theorem 3.1: ALL $N - k$ internal twin modes" + "\n" + r"extract as exact unit pivots $I_{N-k}$ over $\mathbb{Z}$",
             ha="center", va="center", fontsize=8.0,
             bbox=dict(boxstyle="round,pad=0.35", fc="#f7f8fa", ec="#666666", lw=0.8))
    ax2.set_xlabel(r"Module / fiber multiplicity $m$")
    ax2.set_ylabel(r"Matrix dimension")
    ax2.set_title(r"(b) Theorem 3.1: Unconditional Twin Contraction over $\mathbb{Z}$")
    ax2.grid(True, alpha=0.25, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.5)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig3_paley_and_twin_compression.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    setup_style()
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "data" / "f111_exact_verification.json").read_text(encoding="utf-8"))
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir, data)
    make_fig2(fig_dir, data)
    make_fig3(fig_dir)
    print("F111_FIGURES_GENERATED=True")


if __name__ == "__main__":
    main()
