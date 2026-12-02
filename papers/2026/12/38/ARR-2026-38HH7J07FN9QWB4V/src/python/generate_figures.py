#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF figures for Frontier F95
(ARR-2026-38HH7J07FN9QWB4V): Distance Laplacian Critical Groups.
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
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.2,
    "pdf.fonttype": 42,
})


def fig1_multipartite_and_join_compression() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Panel A: Schematic of 1 (+) D^L(K_{m1,...,mn}) -> I_r (+) (N+m_u)I_{m_u-2} (+) L_{n+1}
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 7)
    ax1.axis("off")
    ax1.set_title(r"(a) Universal Multipartite Core Compression (Theorem 3.1)", fontweight="bold", pad=8)

    box_style = dict(boxstyle="round,pad=0.35", edgecolor="#1f4e79", facecolor="#e8f1fa", lw=1.3)
    core_style = dict(boxstyle="round,pad=0.35", edgecolor="#8b1e3f", facecolor="#fdecef", lw=1.4)
    dec_style = dict(boxstyle="round,pad=0.35", edgecolor="#1b6e4b", facecolor="#e6f6ee", lw=1.3)

    ax1.text(5.0, 6.2, r"$1 \oplus D^L(K_{m_1,\dots,m_n}) \;\; ((N+1)\times(N+1))$",
             ha="center", va="center", fontsize=9.8, bbox=box_style)
    ax1.annotate("", xy=(5.0, 4.9), xytext=(5.0, 5.75),
                 arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333"))
    ax1.text(5.2, 5.32, r"Unimodular augmentation + cluster differences", fontsize=8.0, color="#333333")

    ax1.text(2.1, 4.15, r"$I_r$" + "\n" + r"($r = |\{m_u \geq 2\}|$)", ha="center", va="center", fontsize=8.8, bbox=dec_style)
    ax1.text(5.0, 4.15, r"$\bigoplus_{m_u \geq 2}(N+m_u)I_{m_u-2}$" + "\n(decoupled interior)", ha="center", va="center", fontsize=8.4, bbox=dec_style)
    ax1.text(8.15, 4.15, r"$\mathcal{L}_{n+1}$" + "\n" + r"$(n+1)\times(n+1)$ core", ha="center", va="center", fontsize=8.8, bbox=core_style)
    ax1.text(3.45, 4.15, r"$\oplus$", ha="center", va="center", fontsize=12)
    ax1.text(6.65, 4.15, r"$\oplus$", ha="center", va="center", fontsize=12)

    ax1.annotate("", xy=(8.15, 2.75), xytext=(8.15, 3.55),
                 arrowprops=dict(arrowstyle="->", lw=1.5, color="#8b1e3f"))
    ax1.text(5.0, 1.95,
             r"Core arrowhead: $\mathcal{L}_{n+1}[0,0]=1+r,\; \mathcal{L}_{n+1}[0,u]=b_u,\; \mathcal{L}_{n+1}[u,u]=N b_u$"
             + "\n" + r"Cauchy-Binet minors: $D_1 = d = \gcd(1+r, g_1),\; D_k = N^{k-2} g_1 \cdots g_k$"
             + "\n" + r"$\mathrm{SNF}_{\mathbb{Z}}(\mathcal{L}_{n+1}) = \mathrm{diag}(d,\; g_1 g_2 / d,\; N g_3,\; \dots,\; N g_n,\; 0)$",
             ha="center", va="center", fontsize=8.3, bbox=core_style)

    # Panel B: Log10(|K_D|) across complete multipartite families at fixed N = 12
    families = [
        r"$K_{12}$",
        r"$K_{2^6}$",
        r"$K_{3^4}$",
        r"$K_{4^3}$",
        r"$K_{6,6}$",
        r"$K_{2,4,6}$",
        r"$K_{1,11}$ ($S_{12}$)",
    ]
    tuples = [
        [1]*12, [2]*6, [3]*4, [4]*3, [6, 6], [2, 4, 6], [1, 11]
    ]
    log_orders = []
    for parts in tuples:
        N = sum(parts)
        n = len(parts)
        tau = (N ** (n - 2))
        for m in parts:
            tau *= (N + m) ** (m - 1)
        log_orders.append(math.log10(tau))

    colors = ["#2b6cb0", "#3182ce", "#2f855a", "#38a169", "#d69e2e", "#dd6b20", "#c53030"]
    bars = ax2.barh(families, log_orders, color=colors, edgecolor="#222222", linewidth=0.7)
    ax2.set_xlabel(r"$\log_{10} |\mathcal{K}_D(G)| = \log_{10} \tau_D(G)$  (fixed $N = 12$)")
    ax2.set_title(r"(b) Distance Critical-Group Size Spectrum at $N = 12$", fontweight="bold", pad=8)
    ax2.grid(axis="x", linestyle="--", alpha=0.4)
    ax2.set_xlim(0, max(log_orders) * 1.18)
    for bar, val in zip(bars, log_orders):
        ax2.text(val + 0.18, bar.get_y() + bar.get_height() / 2.0, f"{val:.2f}",
                 va="center", ha="left", fontsize=8.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_multipartite_join_compression.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_u_tensor_block_decomposition() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Panel A: Block diagonal matrix heatmap of U^{-1} D^L(K_3 [] K_4) U
    dims = [3, 4]
    N = 12
    # Order indices by block: Core (0,0),(0,1),(1,0),(1,1); B_{0,2}: (2,0),(2,1);
    # B_{1,2}: (0,2),(1,2); B_{1,3}: (0,3),(1,3); Rem: (2,2),(2,3)
    blocks = [
        ("Core $C(3,4)$\n($4\\times 4$)", 0, 4, "#fdecef", "#8b1e3f"),
        ("$B_{1,2}$", 4, 2, "#e8f1fa", "#1f4e79"),
        ("$B_{2,2}$", 6, 2, "#e6f6ee", "#1b6e4b"),
        ("$B_{2,3}$", 8, 2, "#e6f6ee", "#1b6e4b"),
        ("$T I_2$", 10, 2, "#fff5e6", "#b7791f"),
    ]
    ax1.set_xlim(0, 12)
    ax1.set_ylim(12, 0)
    ax1.set_aspect("equal")
    ax1.set_title(r"(a) Exact Block Decomposition of $U^{-1} D^L(K_3 \times K_4) U$ (Cartesian)", fontweight="bold", pad=8)
    ax1.set_xlabel("Reordered tensor-basis column index")
    ax1.set_ylabel("Reordered tensor-basis row index")
    ax1.add_patch(patches.Rectangle((0, 0), 12, 12, facecolor="#f8f9fa", edgecolor="#444444", lw=1.0))
    for label, start, size, fc, ec in blocks:
        ax1.add_patch(patches.Rectangle((start, start), size, size, facecolor=fc, edgecolor=ec, lw=1.8))
        ax1.text(start + size / 2.0, start + size / 2.0, label,
                 ha="center", va="center", fontsize=8.0, color=ec, fontweight="bold")
    ax1.text(8.5, 2.3, r"$\mathbf{0}$ (strictly zero off-block)", ha="center", va="center", fontsize=8.8, color="#666666")
    ax1.text(3.2, 9.2, r"$\mathbf{0}$ (strictly zero off-block)", ha="center", va="center", fontsize=8.8, color="#666666")
    ax1.set_xticks([0, 4, 6, 8, 10, 12])
    ax1.set_yticks([0, 4, 6, 8, 10, 12])

    # Panel B: Core compression ratio (2d+1)/q^d vs q^d for H(d, q)
    ds = [3, 4, 5, 6, 7, 8]
    for q, marker, col in [(2, "o", "#1f4e79"), (3, "s", "#1b6e4b"), (4, "^", "#8b1e3f"), (5, "D", "#b7791f")]:
        ns = [q ** d for d in ds]
        ratios = [(2 * d + 1) / (q ** d) for d in ds]
        ax2.loglog(ns, ratios, marker=marker, color=col, lw=1.6, markersize=5.5, label=rf"$q = {q}$ ($d = 3,\dots,8$)")
    ax2.set_xlabel(r"Graph order $N = q^d$")
    ax2.set_ylabel(r"Reduced core fraction $(2d + 1) / q^d$")
    ax2.set_title(r"(b) Exponential Core Compression for $H(d, q)$ (Theorem 5.2)", fontweight="bold", pad=8)
    ax2.grid(True, which="both", linestyle="--", alpha=0.35)
    ax2.legend(frameon=True, loc="lower left")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_u_tensor_block_decomposition.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_hamming_snf_profile() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Panel A: Staircase of log10(s_i) across normalized index i/(N-1) for Q_3, Q_4, Q_5, Q_6
    for d, col in [(3, "#2b6cb0"), (4, "#2f855a"), (5, "#d69e2e"), (6, "#c53030")]:
        T = d * (2 ** (d - 1))
        top = d * (d + 1) * (2 ** (2 * d - 3))
        snf = [1, 1] + [2] * (d - 2) + [2 * d] + [T] * (2 ** d - 2 * d - 2) + [top] * d
        xs = [i / (len(snf) - 1) for i in range(len(snf))]
        ys = [math.log10(v) for v in snf]
        ax1.step(xs, ys, where="post", lw=1.8, color=col, label=rf"$Q_{d}$ ($N = {2**d}$)")
    ax1.set_xlabel(r"Normalized nonzero factor index $(i - 1) / (N - 2)$")
    ax1.set_ylabel(r"$\log_{10} s_i(D^L(Q_d))$")
    ax1.set_title(r"(a) Exact Hypercube $Q_d$ Invariant-Factor Staircase (Theorem 5.2)", fontweight="bold", pad=8)
    ax1.grid(True, linestyle="--", alpha=0.4)
    ax1.legend(frameon=True, loc="lower right")

    # Panel B: 6-tier invariant-factor multiplicity breakdown for H(3, q) (q = 2..6)
    qs = [2, 3, 4, 5, 6]
    d = 3
    m1 = [d * (q - 2) + 2 for q in qs]
    mq = [d - 2 for q in qs]
    mdq = [1 for _ in qs]
    mT = [q ** d - 2 * d * (q - 1) - 2 for q in qs]
    mhi1 = [d for _ in qs]
    mhi2 = [d * (q - 2) for q in qs]

    # Plot fractional shares of nonzero factors (N - 1)
    totals = [q ** d - 1 for q in qs]
    f_low = [(a + b + c) / t for a, b, c, t in zip(m1, mq, mdq, totals)]
    f_T = [x / t for x, t in zip(mT, totals)]
    f_hi = [(a + b) / t for a, b, t in zip(mhi1, mhi2, totals)]

    x = list(range(len(qs)))
    ax2.bar(x, f_low, color="#3182ce", edgecolor="#222222", lw=0.6, label=r"Low tiers $\{1, q, d(q-1)q\}$")
    ax2.bar(x, f_T, bottom=f_low, color="#38a169", edgecolor="#222222", lw=0.6, label=r"Bulk plateau $T = d(q-1)q^{d-1}$")
    b2 = [a + b for a, b in zip(f_low, f_T)]
    ax2.bar(x, f_hi, bottom=b2, color="#c53030", edgecolor="#222222", lw=0.6, label=r"Top tiers $\{TMq^{d-2}, TMq^{d-1}\}$")
    ax2.set_xticks(x)
    ax2.set_xticklabels([rf"$H(3,{q})$" + "\n" + rf"($N={q**3}$)" for q in qs])
    ax2.set_ylabel("Fraction of nonzero invariant factors")
    ax2.set_ylim(0, 1.05)
    ax2.set_title(r"(b) Bulk $T$-Plateau Dominance in $H(3, q)$ ($q = 2,\dots,6$)", fontweight="bold", pad=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(frameon=True, loc="upper right")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_hamming_snf_profile.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_multipartite_and_join_compression()
    fig2_u_tensor_block_decomposition()
    fig3_hamming_snf_profile()
    print("GENERATED_3_FIGURES_OK")
