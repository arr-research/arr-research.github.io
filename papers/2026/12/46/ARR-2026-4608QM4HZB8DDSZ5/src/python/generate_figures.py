#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality figures for Frontier F62 (ARR-2026-4608QM4HZB8DDSZ5).
"""
from __future__ import annotations

import math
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
    "legend.fontsize": 8.0,
    "figure.dpi": 240,
    "savefig.dpi": 240,
    "savefig.bbox": "tight",
})


def fig1_linear_breakdown_and_3_5_ratio() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Linear excess over Mojallal's unsigned pineapple maximum
    ax = axes[0]
    ms = np.arange(2, 21)
    ns_c = 12 * ms
    ks_c = 4 * ms
    le_c = (2 * ks_c**2 - ks_c) / 3.0 + ks_c * np.sqrt(4 * ks_c**2 + 5 * ks_c)
    moj_c = (8 * ks_c**2 + 2 * ks_c + 2) / 3.0
    diff_c = le_c - moj_c

    # Pure-real Sylvester Hadamard family: (p, a, b1, b2)
    real_pts = [(3, 6, 4, 8), (4, 13, 10, 16), (5, 26, 20, 32), (6, 51, 38, 64)]
    ns_r, diff_r = [], []
    for p, a, b1, b2 in real_pts:
        x = a * b1 + b2
        le_r = (2 * a * a - a) / 3.0 + math.sqrt(a * a + 4 * x) + (a - 1) * math.sqrt(4 * a * a + 4 * b2)
        moj_r = (8 * a * a + 2 * a + 2) / 3.0
        ns_r.append(3 * a)
        diff_r.append(le_r - moj_r)

    ax.plot(ns_c, diff_c, "b-o", markersize=3.8, lw=1.8, label=r"Complex $3:5$ Bordered-DFT ($n = 12m$)")
    ax.scatter(ns_r, diff_r, color="#dc2626", s=58, marker="s", zorder=5, edgecolor="#7f1d1d",
               label=r"Pure-Real Sylvester Hadamard ($\mathbb{R} = \{\pm 1\}$)")
    ax.plot(ns_c, ns_c / 12.0 - 203.0 / 192.0, "k--", lw=1.3, alpha=0.8,
            label=r"Asymptote $\frac{n}{12} - \frac{203}{192}$")
    ax.axhline(0, color="#64748b", lw=0.9, ls=":")
    ax.set_xlabel(r"Graph Order $n$")
    ax.set_ylabel(r"Excess $\mathcal{LE}(S, H) - \mathcal{LE}(\mathrm{PA}_{n, 1+\lfloor 2n/3 \rfloor})$")
    ax.set_title(r"(a) Linear $+n/12$ Breakdown of Pineapple Max", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper left", frameon=True)

    # Panel (b): Concave optimization curve g(beta) = sqrt(1 + 4*beta) - beta - 1
    ax2 = axes[1]
    betas = np.linspace(0.0, 1.0, 400)
    gvals = np.sqrt(1.0 + 4.0 * betas) - betas - 1.0
    ax2.plot(betas, gvals, color="#1d4ed8", lw=2.2, label=r"$g(\beta) = \sqrt{1 + 4\beta} - \beta - 1$")
    ax2.axvline(0.75, color="#dc2626", ls="--", lw=1.4, label=r"Unique optimum $\beta^* = 3/4$ ($b_1 : b_2 = 3 : 5$)")
    ax2.scatter([0.75], [0.25], color="#dc2626", s=65, zorder=5)
    ax2.annotate(r"Peak $g(3/4) = 1/4$" + "\n" + r"$\Rightarrow$ gap $+n/12$",
                 xy=(0.75, 0.25), xytext=(0.35, 0.19),
                 arrowprops=dict(arrowstyle="->", color="#991b1b", lw=1.2),
                 fontsize=8.4, fontweight="bold", color="#991b1b")
    ax2.axhline(0, color="#64748b", lw=0.9, ls=":")
    ax2.set_xlabel(r"All-Ones Border Ratio $\beta = b_1 / k \in [0, 1]$")
    ax2.set_ylabel(r"Linear Excess Coefficient $g(\beta) = 3 \cdot \Delta_{\mathrm{lin}}$")
    ax2.set_title(r"(b) Exact Optimal $3:5$ Bordered-Orthogonal Ratio", fontweight="bold", pad=8)
    ax2.set_ylim(-0.02, 0.30)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="lower right", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_linear_breakdown_and_3_5_ratio.png")
    plt.close(fig)


def fig2_finite_three_tier_and_witnesses() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Finite-order breakdown at n = 4, 5, 6
    ax = axes[0]
    labels = [r"$n = 4$" + "\n(All graphs)", r"$n = 5$" + "\n" + r"($K_5$ vs $\mathrm{PA}_{5,4}$)", r"$n = 6$" + "\n" + r"($K_6$ vs $\mathrm{PA}_{6,5}$)"]
    u_vals = [6.0, 9.2, 38.0 / 3.0]
    r_vals = [2.0 + 2.0 * math.sqrt(5), 9.1231, 6.0 * math.sqrt(5)]
    c_vals = [4.0 * math.sqrt(3), 6.0 + 2.0 * math.sqrt(3), 6.0 * math.sqrt(5)]
    x = np.arange(len(labels))
    w = 0.25
    ax.bar(x - w, u_vals, w, label="Unsigned Max (Mojallal)", color="#64748b", edgecolor="#334155", zorder=3)
    ax.bar(x, r_vals, w, label=r"Real Signed ($\mathbb{R}$)", color="#dc2626", edgecolor="#7f1d1d", zorder=3)
    ax.bar(x + w, c_vals, w, label=r"Complex / Quat. ($\mathbb{C}, \mathbb{H}$)", color="#2563eb", edgecolor="#1e3a8a", zorder=3)
    for i in range(len(labels)):
        ax.text(i - w, u_vals[i] + 0.18, f"{u_vals[i]:.2f}", ha="center", va="bottom", fontsize=7.6, color="#334155")
        r_lbl = "<9.2" if i == 1 else f"{r_vals[i]:.2f}"
        ax.text(i, r_vals[i] + 0.18, r_lbl, ha="center", va="bottom", fontsize=7.6, color="#991b1b")
        ax.text(i + w, c_vals[i] + 0.18, f"{c_vals[i]:.2f}", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#1e3a8a")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel(r"Laplacian Energy $\mathcal{LE}(G, \omega)$")
    ax.set_ylim(0, 15.6)
    ax.set_title(r"(a) Exact Small-Order Quantum Separation ($n = 4, 5, 6$)", fontweight="bold", pad=8)
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(loc="upper left", frameon=True)

    # Panel (b): Lean 4.36.0 rfl witness summary cards
    ax2 = axes[1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.8)
    ax2.axis("off")
    ax2.set_title(r"(b) Constructive Lean 4.36.0 Witnesses (Thms 4--6)", fontweight="bold", pad=8)

    boxes = [
        (0.25, 4.75, 9.5, 1.7, "#eff6ff", "#1d4ed8",
         r"$n = 4$ Three-Tier Separation (Thm 1.3a, Lean Thm 4):" + "\n"
         + r"$6 < 2 + 2\sqrt{5} \approx 6.47 < 4\sqrt{3} \approx 6.93$ ($S_4^2 = 3I_4$ over $\mathbb{Z}[i]$)"),
        (0.25, 2.55, 9.5, 1.75, "#f0fdf4", "#15803d",
         r"$n = 5$ Single Imaginary Triangle on $K_5$ (Thm 1.3b, Lean Thm 5):" + "\n"
         + r"$\mathrm{spec}(L) = \{1, 4-\sqrt{3}, 5, 4+\sqrt{3}, 6\} \Rightarrow \mathcal{LE} = 6+2\sqrt{3} > 9.2$"),
        (0.25, 0.35, 9.5, 1.75, "#faf5ff", "#7e22ce",
         r"$n = 6$ Paley $C_6$ & $n = 18$ Sylvester $H_{18}$ (Lean Thm 6):" + "\n"
         + r"$C_6^2 = 5I_6$ ($\mathcal{LE}=6\sqrt{5}>12.67$); $H_{18}H_{18}^T=4J_6+8I_6$ ($101.14>100.67$)"),
    ]
    for bx, by, bw, bh, fc, ec, txt in boxes:
        rect = plt.Rectangle((bx, by), bw, bh, facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=2)
        ax2.add_patch(rect)
        ax2.text(bx + bw / 2, by + bh / 2, txt, ha="center", va="center", fontsize=8.0, color="#111111", zorder=3)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_finite_three_tier_and_witnesses.png")
    plt.close(fig)


def fig3_universal_8_27_persistence() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.2))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Normalized LE / n^2 showing universal 8/27 persistence
    ax = axes[0]
    ns = np.arange(24, 241, 12)
    ks = ns // 3
    moj_norm = ((8 * ks**2 + 2 * ks + 2) / 3.0) / (ns**2)
    split_norm = ((2 * ks**2 - ks) / 3.0 + ks * np.sqrt(4 * ks**2 + 5 * ks)) / (ns**2)
    ub_norm = 8.0 / 27.0 + math.sqrt(2.0) / np.sqrt(ns)
    ax.plot(ns, ub_norm, color="#7e22ce", ls="--", lw=1.6, label=r"Universal $\mathbb{H}$ ceiling $\frac{8}{27} + \sqrt{2}\,n^{-1/2}$ (Thm 1.1)")
    ax.plot(ns, split_norm, color="#2563eb", lw=2.0, label=r"$3:5$ Bordered Split $\frac{8}{27} + \frac{11}{36n}$ (Thm 1.2)")
    ax.plot(ns, moj_norm, color="#dc2626", lw=1.6, ls=":", label=r"Mojallal Unsigned Max $\frac{8}{27} + \frac{2}{9n}$")
    ax.axhline(8.0 / 27.0, color="#111111", lw=1.1, ls="-.", label=r"Universal quadratic limit $8/27 \approx 0.2963$")
    ax.set_xlabel(r"Graph Order $n = 12m$")
    ax.set_ylabel(r"Normalized Energy $\mathcal{LE}(G, \omega) / n^2$")
    ax.set_title(r"(a) Universal $8/27$ Persistence Across $\mathbb{R}, \mathbb{C}, \mathbb{H}$", fontweight="bold", pad=8)
    ax.set_ylim(0.290, 0.52)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper right", frameon=True, fontsize=7.5)

    # Panel (b): Block structure diagram of the 3:5 Bordered-Orthogonal Split Graph
    ax2 = axes[1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.6)
    ax2.axis("off")
    ax2.set_title(r"(b) $3:5$ Bordered-Orthogonal Split Architecture $S(12m, 4m)$", fontweight="bold", pad=8)

    # Clique K_{4m}
    r1 = plt.Rectangle((0.4, 1.2), 2.5, 4.4, facecolor="#dbeafe", edgecolor="#1d4ed8", lw=1.8)
    ax2.add_patch(r1)
    ax2.text(1.65, 3.4, r"Clique $K_{4m}$" + "\n" + r"All $+1$ edges" + "\n" + r"$\deg = 12m - 1$" + "\n" + r"($a = 4m$)",
             ha="center", va="center", fontsize=8.3, fontweight="bold", color="#1e3a8a")

    # Independent set split into b1 = 3m and b2 = 5m
    r2 = plt.Rectangle((5.8, 3.8), 3.7, 1.8, facecolor="#dcfce7", edgecolor="#15803d", lw=1.8)
    ax2.add_patch(r2)
    ax2.text(7.65, 4.7, r"Border $\overline{K_{3m}}$ ($b_1 = 3m$)" + "\n" + r"All $+1$ block $J_{4m \times 3m}$",
             ha="center", va="center", fontsize=8.1, color="#14532d", fontweight="bold")

    r3 = plt.Rectangle((5.8, 1.2), 3.7, 2.1, facecolor="#fee2e2", edgecolor="#b91c1c", lw=1.8)
    ax2.add_patch(r3)
    ax2.text(7.65, 2.25, r"Orthogonal $\overline{K_{5m}}$ ($b_2 = 5m$)" + "\n" + r"DFT / Hadamard $W_{4m \times 5m}$" + "\n" + r"$W\mathbf{1}=0,\; W W^* = 5m I_{4m}$",
             ha="center", va="center", fontsize=8.0, color="#7f1d1d", fontweight="bold")

    ax2.annotate("", xy=(5.75, 4.7), xytext=(2.95, 4.2), arrowprops=dict(arrowstyle="<->", color="#15803d", lw=2.0))
    ax2.annotate("", xy=(5.75, 2.25), xytext=(2.95, 2.6), arrowprops=dict(arrowstyle="<->", color="#b91c1c", lw=2.0))
    ax2.text(4.35, 0.45, r"$H H^* = 3m J_{4m} + 5m I_{4m} \Rightarrow$ exact stationary point $x^* = \frac{3k^2+5k}{4}$",
             ha="center", va="center", fontsize=8.0, bbox=dict(boxstyle="round,pad=0.3", fc="#f8fafc", ec="#94a3b8"))

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_universal_8_27_persistence.png")
    plt.close(fig)


if __name__ == "__main__":
    fig1_linear_breakdown_and_3_5_ratio()
    fig2_finite_three_tier_and_witnesses()
    fig3_universal_8_27_persistence()
    print("GENERATED 3 F62 FIGURES OK")
