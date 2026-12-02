#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality figures for Frontier F66 (ARR-2026-4S6ZFJ4KAE8BTSYM).
"""
from __future__ import annotations

import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIG_DIR = pathlib.Path(__file__).resolve().parent.parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.2,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.2,
    "legend.fontsize": 7.7,
    "figure.dpi": 240,
    "savefig.dpi": 240,
    "savefig.bbox": "tight",
})


def fig1_kumar_patra_half_and_quarter_breakdown() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Exact half-gap breakdown on K_{2k, 2k} and quarter-gap breakdown on T(3a, 3)
    ax = axes[0]
    ts = np.linspace(6, 50, 200)
    kp = 2.0 / 3.0 + 4.0 / (3.0 * ts)
    half = 1.0 / 3.0 + 2.0 / (3.0 * ts)
    qtr = 1.0 / 4.0 + 1.0 / (2.0 * ts)

    ks = np.arange(2, 9)
    t_kmm = 6 * ks - 2
    d_kmm = 2 * ks / t_kmm
    aa = np.arange(2, 13)
    t_3a = 4 * aa - 2
    d_3a = aa / t_3a

    ax.plot(ts, kp, color="#2563eb", lw=2.0, label=r"Unsigned Kumar--Patra (2026): $\frac{2}{3} + \frac{4}{3 t_{\max}}$")
    ax.plot(ts, half, color="#dc2626", lw=1.9, ls="--", label=r"Signed $K_{2k,2k}$ (exact half): $\frac{1}{3} + \frac{2}{3 t_{\max}}$")
    ax.scatter(t_kmm, d_kmm, color="#dc2626", s=34, zorder=4)
    ax.plot(ts, qtr, color="#7c3aed", lw=2.0, label=r"Signed $K_{a,a,a}$ ($T(3a,3)$): $\frac{1}{4} + \frac{1}{2 t_{\max}}$")
    ax.scatter(t_3a, d_3a, color="#7c3aed", s=34, zorder=4)
    ax.axhline(2.0 / 3.0, color="#2563eb", ls=":", lw=1.1, alpha=0.65)
    ax.axhline(0.25, color="#7c3aed", ls=":", lw=1.1, alpha=0.65)
    ax.set_xlabel(r"Maximum Vertex Transmission $t_{\max}$")
    ax.set_ylabel(r"Second Eigenvalue $\partial_2(G, \sigma)$")
    ax.set_ylim(0.20, 0.96)
    ax.set_title(r"(a) Real Signed Breakdown Below Kumar--Patra Ceiling", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper right", frameon=True)

    # Panel (b): Complete graph K_n Bloch-sphere universal bound vs actual division-algebra gaps
    ax2 = axes[1]
    ns = np.arange(3, 11)
    lb = 1.0 - np.sqrt((ns - 2.0) / (2.0 * (ns - 1.0)))
    ax2.plot(ns, lb, color="#111111", lw=1.9, ls="--", label=r"Universal $\mathbb{H}$ lower bound $1 - \sqrt{\frac{n-2}{2(n-1)}}$")
    ax2.scatter([3], [0.5], color="#dc2626", s=70, zorder=5, label=r"Attained over $\mathbb{R}$ ($n \leq 3$: $K_3$)")
    ax2.scatter([4], [1 - 1/np.sqrt(3)], color="#2563eb", s=70, zorder=5, label=r"Attained over $\mathbb{C}$ ($n \leq 4$: $S_4$ on $K_4$)")
    ax2.scatter([5, 6], [1 - np.sqrt(6)/4, 1 - np.sqrt(2/5)], color="#7c3aed", s=80, marker="D", zorder=6,
                label=r"Attained over $\mathbb{H}$ only ($n = 5, 6$: $\mathrm{ETF}(2, n)$)")
    ax2.scatter([7, 8, 9, 10], lb[4:], color="#94a3b8", s=45, marker="x", zorder=4,
                label=r"Lower bound strictly unattained even over $\mathbb{H}$ ($n \geq 7$)")
    ax2.axhline(1.0 - 1.0 / np.sqrt(2.0), color="#64748b", ls=":", lw=1.2, label=r"Asymptotic limit $1 - 1/\sqrt{2} \approx 0.293$")
    ax2.set_xlabel(r"Complete Graph Order $n$")
    ax2.set_ylabel(r"Normalized Distance Laplacian Gap $\partial_2^{\mathbb{F}}(K_n)$")
    ax2.set_ylim(0.26, 0.56)
    ax2.set_title(r"(b) Bloch-Sphere Equiangular Attainment $n \leq d + 2$", fontweight="bold", pad=8)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="upper right", frameon=True, fontsize=7.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_kumar_patra_breakdown_and_bloch_bound.png")
    plt.close(fig)


def fig2_division_algebra_separations_K4_K5_K6() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): K_4, K_5, K_6 comparison across unsigned, R, C, H
    ax = axes[0]
    labels = [r"$K_4$ ($n=4$)", r"$K_5$ ($n=5$)", r"$K_6$ ($n=6$)"]
    u_vals = [4/3, 5/4, 6/5]
    r_vals = [2/3, 1 - np.sqrt(5)/4, 2/5]  # All three exact over ALL real switching classes!
    h_vals = [1 - 1/np.sqrt(3), 1 - np.sqrt(6)/4, 1 - np.sqrt(2/5)]
    x = np.arange(3)
    w = 0.24
    ax.bar(x - w, u_vals, w, color="#64748b", edgecolor="#1e293b", label=r"Unsigned $\partial_2^{\mathrm{u}}(K_n) = \frac{n}{n-1}$", zorder=3)
    ax.bar(x, r_vals, w, color="#dc2626", edgecolor="#7f1d1d", label=r"Exact Real $\partial_2^{\mathbb{R}}(K_n)$ ($2/3$, $1-\frac{\sqrt{5}}{4}$, $2/5$)", zorder=3)
    ax.bar(x + w, h_vals, w, color="#7c3aed", edgecolor="#4c1d95", label=r"Exact $\mathbb{H}$ $\mathrm{ETF}(2, n)$: $1 - \sqrt{\frac{n-2}{2(n-1)}}$", zorder=3)
    for i in range(3):
        ax.text(i - w, u_vals[i] + 0.03, f"{u_vals[i]:.3f}", ha="center", va="bottom", fontsize=7.6)
        ax.text(i, r_vals[i] + 0.03, f"{r_vals[i]:.3f}", ha="center", va="bottom", fontsize=7.6, color="#991b1b")
        ax.text(i + w, h_vals[i] + 0.03, f"{h_vals[i]:.3f}", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#4c1d95")
    ax.axhline(2/3, color="#2563eb", ls="--", lw=1.2, label=r"Unsigned threshold $2/3$")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel(r"Normalized Distance Laplacian $\partial_2^{\mathbb{F}}(K_n)$ (lower is tighter)")
    ax.set_ylim(0, 1.56)
    ax.set_title(r"(a) Exact Quaternionic Gap Drops on $K_4, K_5, K_6$", fontweight="bold", pad=8)
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(loc="upper right", frameon=True, fontsize=7.3)

    # Panel (b): Bloch sphere Hopf-simplex proof diagram
    ax2 = axes[1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.axis("off")
    ax2.set_title(r"(b) Hopf--Bloch Equiangular Obstruction Architecture", fontweight="bold", pad=8)

    boxes = [
        (0.35, 4.45, 9.3, 1.35, "#eff6ff", "#1d4ed8",
         r"Universal Cauchy--Schwarz bound on $K_n$: $\partial_2(K_n, \omega) \geq 1 - \sqrt{\frac{n-2}{2(n-1)}}$" + "\n"
         + r"Equality $\Leftrightarrow$ 2-eigenvalue matrix $\Leftrightarrow$ rank-2 projector $P = \frac{2}{n} V^* V$ ($\mathrm{ETF}(2, n)$)"),
        (0.35, 2.40, 9.3, 1.50, "#f0fdf4", "#15803d",
         r"Hopf--Bloch map $v_a v_a^* = \frac{1}{2}\binom{1+z_a \;\; w_a}{\bar{w}_a \;\; 1-z_a} \mapsto x_a = (z_a, w_a) \in S^d \subset \mathbb{R}^{d+1}$" + "\n"
         + r"$\sum x_a = 0$, $\langle x_a, x_b \rangle = -\frac{1}{n-1}$ (regular $(n-1)$-simplex in $\mathbb{R}^{d+1}$)"),
        (0.35, 0.35, 9.3, 1.50, "#faf5ff", "#7e22ce",
         r"Rank$(nI_n - J_n) = n - 1 \leq d + 1 \Leftrightarrow n \leq d + 2$:" + "\n"
         + r"$\mathbb{R}$: $n \leq 3$ ($K_3$); $\mathbb{C}$: $n \leq 4$ ($S_4$); $\mathbb{H}$: $n \leq 6$ ($M_5 \in \mathbb{Z}[\sqrt{6}]\otimes\mathbb{H}$ & $K_6$)!"),
    ]
    for bx, by, bw, bh, fc, ec, txt in boxes:
        rect = plt.Rectangle((bx, by), bw, bh, facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=2)
        ax2.add_patch(rect)
        ax2.text(bx + bw / 2, by + bh / 2, txt, ha="center", va="center", fontsize=7.6, color="#111111", zorder=3)
    for y_start, y_end in [(4.45, 3.95), (2.40, 1.90)]:
        ax2.annotate("", xy=(5.0, y_end), xytext=(5.0, y_start),
                     arrowprops=dict(arrowstyle="->", lw=1.7, color="#334155"))

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_bloch_separations_and_architecture.png")
    plt.close(fig)


def fig3_metric_frobenius_ceiling() -> None:
    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    names = [r"$K_2$", r"$P_3$", r"$P_6$", r"$C_6$", r"$K_{4,4}$", r"$K_{3,3,3}$"]
    # Exact rational values from verify_bloch_quantum_distance_laplacian.py (bloch_quantum_distance_laplacian_verification.json):
    # K_2: 2, P_3: 14/9, P_6: 68362/49005, C_6: 38/27, K_{4,4}: 32/25, K_{3,3,3}: 63/50
    vals = [2.0, 14/9, 68362/49005, 38/27, 32/25, 63/50]
    colors = ["#dc2626", "#2563eb", "#2563eb", "#2563eb", "#7c3aed", "#7c3aed"]
    x = np.arange(len(names))
    bars = ax.bar(x, vals, width=0.55, color=colors, edgecolor="#1e293b", zorder=3)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.04, f"{v:.3f}", ha="center", va="bottom", fontsize=8.3, fontweight="bold")
    ax.axhline(2.0, color="#dc2626", ls="--", lw=1.4, label=r"Universal metric-space ceiling $\|W(G, \omega)\|_F^2 \leq 2$ (equality iff $n = 2$)")
    ax.set_xticks(x)
    ax.set_xticklabels(names)
    ax.set_ylabel(r"Normalized Distance Frobenius Norm $\|W(G, \omega)\|_F^2$")
    ax.set_ylim(0, 2.35)
    ax.set_title(r"Universal Metric-Space Frobenius Ceiling $\|W(G, \omega)\|_F^2 \leq 2$ (Theorem 1.1a)", fontweight="bold", pad=8)
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(loc="upper right", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_metric_frobenius_ceiling.png")
    plt.close(fig)


def main() -> int:
    fig1_kumar_patra_half_and_quarter_breakdown()
    fig2_division_algebra_separations_K4_K5_K6()
    fig3_metric_frobenius_ceiling()
    print("GENERATED 3 F66 FIGURES OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
