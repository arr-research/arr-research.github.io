#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF figures for Frontier F112
(ARR-2026-2ABEW49D1Y8R7SS7): Universal Integral Smith Normal Forms of
Signed-Graph Laplacians.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def setup_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.2,
        "axes.labelsize": 9.5,
        "legend.fontsize": 7.8,
        "xtick.labelsize": 8.4,
        "ytick.labelsize": 8.4,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def make_fig1(fig_dir: Path, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1), dpi=300)

    # Panel (a): Theorem 2.1 — Universal Edge-Laplacian SNF(B^T B) across all 40 graphs in Suite 1
    bal_n, bal_val = [], []
    odd_n, odd_val = [], []
    even_n, even_val = [], []
    for row in data["suite1"]:
        n = row["n"]
        nz = row["snf_edge_nz"]
        if row["balanced"]:
            bal_n.append(n)
            bal_val.append(nz[-1])
        elif n % 2 == 1:
            odd_n.append(n)
            odd_val.append(nz[-1])
        else:
            even_n.append(n)
            even_val.append(nz[-1])
    ax1.scatter([x - 0.14 for x in bal_n], bal_val, color="#1f5a8a", marker="o", s=46, edgecolors="#111", lw=0.6, label=r"Balanced: $\mathrm{SNF}=(1^{n-2}, n, 0^{m-n+1})$", zorder=4)
    ax1.scatter([x + 0.0 for x in odd_n], odd_val, color="#c04c2f", marker="s", s=50, edgecolors="#111", lw=0.6, label=r"Unbalanced, odd $n$: $(1^{n-1}, 4, 0^{m-n})$", zorder=4)
    ax1.scatter([x + 0.14 for x in even_n], even_val, color="#2d7d46", marker="^", s=54, edgecolors="#111", lw=0.6, label=r"Unbalanced, even $n$: $(1^{n-2}, 2, 2, 0^{m-n})$", zorder=4)
    xs_line = np.arange(3, 9)
    ax1.plot(xs_line, xs_line, color="#1f5a8a", lw=1.0, ls=":", alpha=0.7)
    ax1.axhline(4, color="#c04c2f", lw=1.0, ls="--", alpha=0.7)
    ax1.axhline(2, color="#2d7d46", lw=1.0, ls="-.", alpha=0.7)
    ax1.set_xticks(range(3, 9))
    ax1.set_yticks(range(1, 10))
    ax1.set_ylim(0.5, 9.2)
    ax1.set_xlabel(r"Graph order $n$")
    ax1.set_ylabel(r"Largest nonzero factor of $B(\Sigma)^T B(\Sigma)$")
    ax1.set_title(r"(a) Theorem 2.2: Universal Edge-Laplacian Dichotomy")
    ax1.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Theorem 3.1 — Pure-2-Power Prefix Length (2n - m) vs observed 2-power prefix in Suite 2
    s2 = data["suite2"]
    guar = [row["prefix_len"] for row in s2]
    obs = []
    for row in s2:
        cnt = 0
        for v in row["snf_L"]:
            if v > 0 and (v & (v - 1)) == 0:
                cnt += 1
            else:
                break
        obs.append(cnt)
    idx = np.arange(1, len(s2) + 1)
    ax2.bar(idx - 0.18, guar, width=0.36, color="#5a8bbd", edgecolor="#1f5a8a", lw=0.7, label=r"Guaranteed pure-$2$-power prefix $2n - m$")
    ax2.bar(idx + 0.18, obs, width=0.36, color="#d96b43", edgecolor="#8c2d19", lw=0.7, label=r"Observed pure-$2$-power prefix in $\mathrm{SNF}(L(\Sigma))$")
    ax2.set_xlabel(r"Unbalanced signed graph instance (Suite 2, $n \leq m < 2n$)")
    ax2.set_ylabel(r"Number of leading $2$-power invariant factors")
    ax2.set_title(r"(b) Theorem 3.1: Pure-$2$-Power Prefix Law ($0$ Violations)")
    ax2.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig1_edge_laplacian_and_prefix.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig2(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1), dpi=300)

    # Panel (a): Theorem 4.1(iii) — Signless Laplacian Q(S_k(G)) Parity Bifurcation on K_4, K_5, K_4-e
    ks = [1, 2, 3, 4, 5, 6, 7]
    # Nonzero top invariant factor of Q(S_k(G)):
    # K_4: Q=(1,2,2,12), L=(1,4,4,0) -> odd k: 12*k; even k: 4*k
    # K_5: Q=(1,3,3,3,24), L=(1,5,5,5,0) -> odd k: 24*k; even k: 5*k
    # K_4-e: Q=(1,1,4,4), L=(1,1,8,0) -> odd k: 4*k; even k: 8*k
    k4_top = [12 * k if k % 2 == 1 else 4 * k for k in ks]
    k5_top = [24 * k if k % 2 == 1 else 5 * k for k in ks]
    k4me_top = [4 * k if k % 2 == 1 else 8 * k for k in ks]
    ax1.plot(ks, k5_top, color="#c04c2f", marker="s", lw=1.7, ms=5.0, label=r"$Q(S_k(K_5))$: $24k$ (odd) vs $5k$ (even, sing.)")
    ax1.plot(ks, k4_top, color="#1f5a8a", marker="o", lw=1.7, ms=5.0, label=r"$Q(S_k(K_4))$: $12k$ (odd) vs $4k$ (even, sing.)")
    ax1.plot(ks, k4me_top, color="#2d7d46", marker="^", lw=1.7, ms=5.0, label=r"$Q(S_k(K_4-e))$: $4k$ (odd) vs $8k$ (even, sing.)")
    for k in ks:
        if k % 2 == 0:
            ax1.axvline(k, color="#888888", lw=0.7, ls=":", alpha=0.55)
    ax1.set_xticks(ks)
    ax1.set_xlabel(r"Subdivision parameter $k \geq 1$")
    ax1.set_ylabel(r"Largest nonzero invariant factor of $Q(S_k(G))$")
    ax1.set_title(r"(a) Theorem 4.1(iii): Signless Subdivision Parity Sawtooth")
    ax1.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Theorem 4.1(ii) — Exponent map of k in Q(S_k(G)) across sparse (n<=m<=2n) vs dense (m>2n)
    # Show number of factors multiplied by k: min(m-n, n) + max(0, m-2n) = m - n!
    # Plot stacked decomposition of the m+n block M_k(Sigma) for n=6, m=6..18
    n_fix = 6
    ms = list(range(6, 19))
    u_ones = [min(m, 2 * n_fix) for m in ms]
    k_only = [max(0, m - 2 * n_fix) for m in ms]
    s_unscaled = [max(0, 2 * n_fix - m) for m in ms]
    ks_scaled = [min(m - n_fix, n_fix) for m in ms]
    xs = np.arange(len(ms))
    ax2.bar(xs, u_ones, color="#1f5a8a", label=r"Unit pivots $1$: $\min(m, 2n)$")
    ax2.bar(xs, s_unscaled, bottom=u_ones, color="#5a8bbd", label=r"Unscaled $2$-power $s_i$: $\max(0, 2n-m)$")
    b2 = [a + b for a, b in zip(u_ones, s_unscaled)]
    ax2.bar(xs, k_only, bottom=b2, color="#d9a043", label=r"Pure-$k$ factors $k$: $\max(0, m-2n)$")
    b3 = [a + b for a, b in zip(b2, k_only)]
    ax2.bar(xs, ks_scaled, bottom=b3, color="#c04c2f", label=r"Scaled factors $k s_i$: $\min(m-n, n)$")
    ax2.axvline(6, color="#222222", lw=1.2, ls="--")
    ax2.text(6.15, 22.0, r"$m = 2n$ threshold", fontsize=8.0, fontweight="bold")
    ax2.set_xticks(xs[::2])
    ax2.set_xticklabels([str(m) for m in ms[::2]])
    ax2.set_xlabel(r"Edge count $m$ (fixed $n = 6$)")
    ax2.set_ylabel(r"Block dimension $m + n$ of $\mathcal{M}_k(\Sigma)$")
    ax2.set_title(r"(b) Theorem 4.1(ii): Sparse vs.\ Dense Regime Transition")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.4)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig2_subdivision_bifurcation.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig3(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1), dpi=300)

    # Panel (a): Theorem 5.1(ii) — Uniform Complete Multipartite Q(K_{m,...,m}) top factor 2(k-2)(k-1)m^2
    ms = list(range(1, 11))
    for k, color, mk in [(3, "#1f5a8a", "o"), (4, "#c04c2f", "s"), (5, "#2d7d46", "^"), (6, "#7b4397", "D")]:
        tops = [2 * (k - 2) * (k - 1) * (m * m) for m in ms]
        ax1.plot(ms, tops, color=color, marker=mk, lw=1.7, ms=4.5, label=rf"$Q(K_{{m,\dots,m}})$, $k={k}$: $2(k-2)(k-1)m^2$")
    ax1.set_yscale("log")
    ax1.set_xlabel(r"Uniform part size $m \geq 1$")
    ax1.set_ylabel(r"Top invariant factor $s_{\max}(Q(K_{m,\dots,m}))$")
    ax1.set_title(r"(a) Theorem 5.1(ii): Uniform Multipartite Signless Law")
    ax1.grid(True, which="both", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Theorem 5.1(i) — Signed Blow-Up Compression: N -> 2k core + sum(m_i - 2) decoupled d_i
    ms_c = list(range(2, 13))
    for k, color, mk in [(4, "#1f5a8a", "o"), (5, "#c04c2f", "s"), (6, "#2d7d46", "^")]:
        ax2.plot(ms_c, [k * m for m in ms_c], color=color, marker=mk, lw=1.7, ms=4.3, label=rf"Ambient $N = {k}m$ ($2k = {2*k}$ core)")
        ax2.axhline(2 * k, color=color, lw=1.2, ls="--", alpha=0.7)
    ax2.text(8.0, 14.5, r"Theorem 5.1(i): $N - 2k$ internal modes" + "\n" + r"decouple as exact $\bigoplus_i d_i I_{m_i - 2}$ over $\mathbb{Z}$",
             ha="center", va="center", fontsize=8.0,
             bbox=dict(boxstyle="round,pad=0.35", fc="#f7f8fa", ec="#666666", lw=0.8))
    ax2.set_xlabel(r"Uniform independent-set size $m \geq 2$")
    ax2.set_ylabel(r"Matrix dimension")
    ax2.set_title(r"(b) Theorem 5.1(i): $(k+r_2)$-Core Compression ($r_2 = k$)")
    ax2.grid(True, alpha=0.25, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.5)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig3_multipartite_and_blowup.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    setup_style()
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "data" / "f112_exact_verification.json").read_text(encoding="utf-8"))
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir, data)
    make_fig2(fig_dir)
    make_fig3(fig_dir)
    print("F112_FIGURES_GENERATED=True")


if __name__ == "__main__":
    main()
