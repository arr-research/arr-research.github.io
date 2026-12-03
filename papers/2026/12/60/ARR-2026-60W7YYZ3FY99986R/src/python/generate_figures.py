#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF figures for Frontier F97
(ARR-2026-60W7YYZ3FY99986R): Universal Signless Laplacian Smith Normal Forms.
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
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.4,
    "ytick.labelsize": 8.4,
    "legend.fontsize": 8.0,
    "pdf.fonttype": 42,
})


def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def cheb_u(k: int) -> int:
    if k == 0:
        return 1
    if k == 1:
        return 3
    a, b = 1, 3
    for _ in range(k - 1):
        a, b = b, 4 * b - a
    return b


def cheb_v(m: int) -> int:
    if m == 0:
        return 0
    if m == 1:
        return 1
    a, b = 0, 1
    for _ in range(m - 1):
        a, b = b, 4 * b - a
    return b


def fig1_incidence_and_turan() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Panel A: Schematic of Unoriented Incidence SNF -> 2-adic obstruction (Theorem 2.1)
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 7)
    ax1.axis("off")
    ax1.set_title("(a) Unoriented Incidence $2$-Adic Obstruction (Theorem 2.1)", fontweight="bold", pad=8)

    box_a = dict(boxstyle="round,pad=0.35", edgecolor="#1f4e79", facecolor="#e8f1fa", lw=1.3)
    box_b = dict(boxstyle="round,pad=0.35", edgecolor="#1b6e4b", facecolor="#e6f6ee", lw=1.3)
    box_c = dict(boxstyle="round,pad=0.35", edgecolor="#8b1e3f", facecolor="#fdecef", lw=1.4)

    ax1.text(5.0, 6.1, r"Connected non-bipartite $G$: $Q(G) = B(G) B(G)^T$" + "\n" + r"$\mathrm{SNF}_{\mathbb{Z}}(B(G)) = \mathrm{diag}(1^{N-1}, 2)$",
             ha="center", va="center", fontsize=8.8, bbox=box_a)
    ax1.annotate("", xy=(5.0, 4.65), xytext=(5.0, 5.45),
                 arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333"))
    ax1.text(5.2, 5.05, r"Unimodular $U \in \mathrm{SL}_N(\mathbb{Z})$", fontsize=8.0, color="#333333")
    ax1.text(5.0, 3.6,
             r"$U B(G) = [X;\; 2 y^T] \;\Longrightarrow\; U Q(G) U^T = [X X^T,\; 2 X y;\; 2 y^T X^T,\; 4 y^T y]$",
             ha="center", va="center", fontsize=8.3, bbox=box_b)
    ax1.annotate("", xy=(5.0, 2.2), xytext=(5.0, 2.95),
                 arrowprops=dict(arrowstyle="->", lw=1.5, color="#8b1e3f"))
    ax1.text(5.0, 1.3,
             r"Universal Consequences:"
             + "\n" + r"$4 \mid \det Q(G)$, $\mathrm{rank}_{\mathbb{F}_2}(Q) = \mathrm{rank}_{\mathbb{F}_2}(L) \leq N - 1$,"
             + "\n" + r"and $s_{N-1}(Q)$ odd $\Longrightarrow\; 4 \mid s_N(Q)$",
             ha="center", va="center", fontsize=8.4, bbox=box_c)

    # Panel B: Six-tier staircase of Uniform Turan Q(K_{m^n}) for n=3,4,5 at m=4
    for n, col in [(3, "#2b6cb0"), (4, "#2f855a"), (5, "#c53030")]:
        m = 4
        snf = sorted(
            [1] * (n - 1)
            + [n - 1]
            + [(n - 1) * m] * (n * (m - 2))
            + [(n - 1) * m * m]
            + [(n - 1) * (n - 2) * m * m] * (n - 2)
            + [2 * (n - 1) * (n - 2) * m * m]
        )
        xs = [i / (len(snf) - 1) for i in range(len(snf))]
        ys = [math.log10(v) for v in snf]
        ax2.step(xs, ys, where="post", lw=1.8, color=col, label=rf"$K_{{4^{n}}}$ ($N={4*n}$)")
    ax2.set_xlabel(r"Normalized index $(i - 1) / (N - 1)$")
    ax2.set_ylabel(r"$\log_{10} s_i(Q(K_{4^n}))$")
    ax2.set_title("(b) Uniform Turan $Q(K_{4^n})$ Invariant-Factor Staircase (Theorem 3.1)", fontweight="bold", pad=8)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(frameon=True, loc="upper left")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_incidence_and_turan.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_fibonacci_wheels() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    ns = list(range(3, 21))
    fns = [fib(n) for n in ns]
    hns = [math.gcd(4 * n, f) for n, f in zip(ns, fns)]
    tops = [(4 * n * f) // h for n, f, h in zip(ns, fns, hns)]

    ax1.semilogy(ns, tops, "o-", color="#8b1e3f", lw=1.7, markersize=5, label=r"$s_{n+1} = 4n F_n / h_n$")
    ax1.semilogy(ns, fns, "s--", color="#1f4e79", lw=1.6, markersize=5, label=r"$s_n = F_n$")
    ax1.semilogy(ns, hns, "^:", color="#1b6e4b", lw=1.5, markersize=5, label=r"$s_{n-1} = h_n = \gcd(4n, F_n)$")
    ax1.set_xlabel(r"Rim cycle length $n$ in wheel $W_{n+1} = K_1 + C_n$")
    ax1.set_ylabel("Non-unit invariant factor")
    ax1.set_title("(a) Exact Fibonacci Wheel Invariant Factors (Theorem 4.1)", fontweight="bold", pad=8)
    ax1.grid(True, which="both", linestyle="--", alpha=0.35)
    ax1.legend(frameon=True, loc="upper left")

    # Panel B: Resonant gcd spikes h_n = gcd(4n, F_n)
    cols = ["#c53030" if h > 1 else "#a0aec0" for h in hns]
    ax2.bar(ns, hns, color=cols, edgecolor="#222222", lw=0.6)
    ax2.set_xlabel(r"Rim length $n$")
    ax2.set_ylabel(r"$h_n = \gcd(4n, F_n)$")
    ax2.set_title(r"(b) Pisano Resonance Spikes $h_n = \gcd(4n, F_n) > 1$ ($n = 3,\dots,20$)", fontweight="bold", pad=8)
    ax2.set_xticks(range(3, 21, 2))
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_fibonacci_wheels.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_prism_mobius_chebyshev() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Panel A: Odd Prisms det Q = 24 u_k^2 and s_N = 24 u_k
    ks = list(range(1, 11))
    us = [cheb_u(k) for k in ks]
    ax1.semilogy(ks, [24 * u * u for u in us], "o-", color="#8b1e3f", lw=1.7, label=r"$\det Q(C_{2k+1} \times K_2) = 24 u_k^2$")
    ax1.semilogy(ks, [24 * u for u in us], "s--", color="#1f4e79", lw=1.6, label=r"$s_N = 24 u_k$")
    ax1.semilogy(ks, us, "^:", color="#1b6e4b", lw=1.5, label=r"$s_{N-1} = u_k$ (always odd)")
    ax1.set_xlabel(r"Prism index $k$ ($N = 4k + 2$)")
    ax1.set_ylabel("Invariant value")
    ax1.set_title("(a) Chebyshev-Pell Odd Prism Laws (Theorem 5.1)", fontweight="bold", pad=8)
    ax1.grid(True, which="both", linestyle="--", alpha=0.35)
    ax1.legend(frameon=True, loc="upper left")

    # Panel B: Even Mobius Ladders M_{4m} parity split (even m vs odd m)
    ms = list(range(2, 10))
    vs = [cheb_v(m) for m in ms]
    s_top = [12 * v for v in vs]
    s_mid = [4 * v if m % 2 == 0 else 2 * v for m, v in zip(ms, vs)]
    s_low = [1 if m % 2 == 0 else 2 for m in ms]

    ax2.semilogy(ms, s_top, "o-", color="#c53030", lw=1.7, label=r"$s_{4m} = 12 v_m$")
    ax2.semilogy(ms, s_mid, "s--", color="#2b6cb0", lw=1.6, label=r"$s_{4m-1} = 4v_m$ ($m$ even) or $2v_m$ ($m$ odd)")
    ax2.semilogy(ms, s_low, "^:", color="#2f855a", lw=1.6, label=r"$s_{4m-2} = 1$ ($m$ even) or $2$ ($m$ odd)")
    ax2.set_xlabel(r"Half-rung index $m$ in $M_{4m}$ ($N = 4m$)")
    ax2.set_ylabel("Invariant factor")
    ax2.set_title(r"(b) Even Mobius Ladder $M_{4m}$ Parity Alternation (Theorem 5.1)", fontweight="bold", pad=8)
    ax2.grid(True, which="both", linestyle="--", alpha=0.35)
    ax2.legend(frameon=True, loc="upper left", fontsize=7.6)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_prism_mobius_chebyshev.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_incidence_and_turan()
    fig2_fibonacci_wheels()
    fig3_prism_mobius_chebyshev()
    print("GENERATED_3_F97_FIGURES_OK")
