#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality figures for Frontier F64 (ARR-2026-7A2WZF6ER18X3BT0).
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
    "legend.fontsize": 7.8,
    "figure.dpi": 240,
    "savefig.dpi": 240,
    "savefig.bbox": "tight",
})


def fig1_four_tier_separation_K4_K5() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Exact four-tier separation on K_4 (all 4 tiers in exact closed form!)
    ax = axes[0]
    tiers = ["Unsigned\n(u)", r"Real Signed" + "\n" + r"($\mathbb{R} = \{\pm 1\}$)", r"Complex" + "\n" + r"($\mathbb{C}$ / $\mu_4$)", r"Quaternionic" + "\n" + r"($\mathbb{H}$)"]
    vals_k4 = [1.0, 5.0, 3.0 + 2.0 * np.sqrt(2.0), 6.0]
    labels_k4 = [r"$1$", r"$5$", r"$3+2\sqrt{2} \approx 5.828$", r"$6 = m$"]
    colors = ["#64748b", "#dc2626", "#2563eb", "#7c3aed"]
    x = np.arange(4)
    bars = ax.bar(x, vals_k4, width=0.58, color=colors, edgecolor="#1e293b", zorder=3)
    for b, lbl in zip(bars, labels_k4):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.14, lbl,
                ha="center", va="bottom", fontsize=8.3, fontweight="bold", color="#111827")
    ax.axhline(6.0, color="#7c3aed", ls="--", lw=1.3, label=r"Frobenius rank-2 ceiling $m = 6$")
    ax.set_xticks(x)
    ax.set_xticklabels(tiers)
    ax.set_ylabel(r"Squared Symmetric Extremity $(\mu^{\mathbb{F}}(K_4))^2$")
    ax.set_ylim(0, 7.1)
    ax.set_title(r"(a) Exact Four-Tier Closed-Form Separation on $K_4$", fontweight="bold", pad=8)
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(loc="lower right", frameon=True)

    # Panel (b): Strict four-tier separation on K_5 (Frobenius ceiling m = 10)
    ax2 = axes[1]
    vals_k5 = [1.0, (9.0 + np.sqrt(17.0)) / 2.0, 5.0 + 2.0 * np.sqrt(5.0), 10.0]
    labels_k5 = [r"$1$", r"$\frac{9+\sqrt{17}}{2} \approx 6.562$", r"$\geq 5+2\sqrt{5} \approx 9.472$", r"$10 = m$"]
    bars2 = ax2.bar(x, vals_k5, width=0.58, color=colors, edgecolor="#1e293b", zorder=3)
    for b, lbl in zip(bars2, labels_k5):
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.22, lbl,
                ha="center", va="bottom", fontsize=8.1, fontweight="bold", color="#111827")
    ax2.axhline(10.0, color="#7c3aed", ls="--", lw=1.3, label=r"Frobenius rank-2 ceiling $m = 10$ (4-simplex in $S^3$)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(tiers)
    ax2.set_ylabel(r"Squared Symmetric Extremity $(\mu^{\mathbb{F}}(K_5))^2$")
    ax2.set_ylim(0, 11.7)
    ax2.set_title(r"(b) Strict Four-Tier Separation on $K_5$", fontweight="bold", pad=8)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    ax2.legend(loc="lower right", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_four_tier_separation_K4_K5.png")
    plt.close(fig)


def fig2_tang_elphick_quadratic_breakdown() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Quadratic vs 3/2-power breakdown on real signed M_{2k}
    ax = axes[0]
    ks = np.arange(2, 21)
    lhs = 4 * ks**2 - 2 * ks
    rhs = ks + np.sqrt(8 * ks**3 - 15 * ks**2 + 8 * ks)
    ax.plot(ks, lhs, color="#dc2626", marker="o", ms=4.3, lw=2.1,
            label=r"True $\chi(\chi - 1) = 4k^2 - 2k = \Theta(\chi^2)$")
    ax.plot(ks, rhs, color="#2563eb", marker="s", ms=4.3, lw=1.9,
            label=r"Symmetric Tang--Elphick RHS $= k + \sqrt{8k^3 - 15k^2 + 8k}$")
    ax.fill_between(ks, rhs, lhs, color="#fecaca", alpha=0.45,
                    label=r"Unbounded breakdown ($\mathrm{LHS}/\mathrm{RHS} \sim \sqrt{2k}$)")
    ax.set_xlabel(r"Half-Order $k$ of Real Signed Complete Graph $M_{2k}$ ($\chi = 2k$)")
    ax.set_ylabel(r"Value of $\chi(\chi - 1)$ vs.\ Tang--Elphick RHS")
    ax.set_title(r"(a) Real Signed Breakdown on $M_{2k}$ ($k \geq 2$)", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper left", frameon=True)

    # Panel (b): Ratio LHS / RHS and mu^2 / m -> 1
    ax2 = axes[1]
    ratio = lhs / rhs
    mu2_over_m = (2 * ks**2 - 2 * ks + 1) / (2 * ks**2 - ks)
    ax2.plot(ks, ratio, color="#dc2626", marker="o", ms=4.3, lw=2.0,
             label=r"Violation ratio $\chi(\chi-1) / \mathrm{TE}(m, \mu^2)$")
    ax2.plot(ks, np.sqrt(2 * ks), color="#64748b", ls="--", lw=1.5,
             label=r"Asymptotic slope $\sqrt{2k} = \sqrt{\chi}$")
    ax2.axhline(1.0, color="#111111", ls=":", lw=1.3, label=r"Tang--Elphick validity ceiling $= 1$")
    ax2.set_xlabel(r"Half-Order $k$ ($n = 2k$)")
    ax2.set_ylabel(r"Violation Ratio $\chi(\chi-1) / \mathrm{TE}(m, \mu^2)$")
    ax2.set_title(r"(b) Unbounded $\Theta(\sqrt{\chi})$ Violation Ratio", fontweight="bold", pad=8)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_tang_elphick_quadratic_breakdown.png")
    plt.close(fig)


def fig3_minkowski_light_cone_dichotomy() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.1))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Exact Minkowski-Sylvester rank-2 dichotomy r <= d + 1 across R, C, H
    ax = axes[0]
    algs = [r"Real $\mathbb{R}$ ($d=1$)", r"Complex $\mathbb{C}$ ($d=2$)", r"Quaternions $\mathbb{H}$ ($d=4$)"]
    max_r = [2, 3, 5]
    obs_r = [3, 4, 6]
    y = np.arange(3)
    ax.barh(y - 0.18, max_r, height=0.34, color="#16a34a", edgecolor="#14532d",
            label=r"Max rank-2 clique $r_{\max} = d + 1$ (regular $d$-simplex)")
    ax.barh(y + 0.18, obs_r, height=0.34, color="#dc2626", edgecolor="#7f1d1d", alpha=0.82,
            label=r"First obstructed clique $r = d + 2$ ($\mathrm{sig}(J_r-I_r)=(1,0,d+1)$)")
    for i in range(3):
        ax.text(max_r[i] + 0.12, y[i] - 0.18, f"K_{max_r[i]} (attained)", va="center", fontsize=8.2, fontweight="bold", color="#14532d")
        ax.text(obs_r[i] + 0.12, y[i] + 0.18, f"K_{obs_r[i]} (obstructed)", va="center", fontsize=8.2, color="#991b1b")
    ax.set_yticks(y)
    ax.set_yticklabels(algs)
    ax.set_xlim(0, 8.2)
    ax.set_xlabel(r"Clique Order $r$")
    ax.set_title(r"(a) Minkowski--Sylvester Dichotomy $r \leq \dim_{\mathbb{R}}(\mathbb{F}) + 1$", fontweight="bold", pad=8)
    ax.grid(axis="x", ls="--", alpha=0.35)
    ax.legend(loc="lower right", frameon=True)

    # Panel (b): Proof pipeline diagram (Non-commutative right factorization -> R^{1,d} Gram -> Sylvester)
    ax2 = axes[1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.axis("off")
    ax2.set_title(r"(b) Non-Commutative Light-Cone Proof Architecture", fontweight="bold", pad=8)

    boxes = [
        (0.35, 4.45, 9.3, 1.35, "#eff6ff", "#1d4ed8",
         r"Rank-2 ceiling $\mu(H) = \sqrt{m}$: $H = \sqrt{m}(u u^* - v v^*)$, $|u_a| = |v_a| = w_a > 0$" + "\n"
         + r"Right-multiplication $v_a = u_a q_a$ ($q_a \in S(\mathbb{F})$) $\Rightarrow H_{ab} = \sqrt{m}\,u_a(1 - q_a \bar{q}_b)\bar{u}_b$"),
        (0.35, 2.40, 9.3, 1.50, "#f0fdf4", "#15803d",
         r"Light-cone lift $X_a := (w_a^2,\; w_a^2 q_a) \in \mathbb{R}^{1, d}$ ($d = \dim_{\mathbb{R}}\mathbb{F}$)" + "\n"
         + r"Minkowski Gram matrix: $\langle X_a, X_b \rangle_{1,d} = \frac{1}{2m}(J_r - I_r)_{ab}$ (exact over $\mathbb{H}$!)"),
        (0.35, 0.35, 9.3, 1.50, "#faf5ff", "#7e22ce",
         r"Sylvester's Law of Inertia: $\mathrm{In}(J_r - I_r) = (1, 0, r - 1)$ embeds in $\mathbb{R}^{1, d}$" + "\n"
         + r"$\Leftrightarrow r - 1 \leq d \Leftrightarrow r \leq d + 1$ ($K_2/\mathbb{R}$, $K_3/\mathbb{C}$, $K_5/\mathbb{H}$)!"),
    ]
    for bx, by, bw, bh, fc, ec, txt in boxes:
        rect = plt.Rectangle((bx, by), bw, bh, facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=2)
        ax2.add_patch(rect)
        ax2.text(bx + bw / 2, by + bh / 2, txt, ha="center", va="center", fontsize=7.8, color="#111111", zorder=3)
    for y_start, y_end in [(4.45, 3.95), (2.40, 1.90)]:
        ax2.annotate("", xy=(5.0, y_end), xytext=(5.0, y_start),
                     arrowprops=dict(arrowstyle="->", lw=1.7, color="#334155"))

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_minkowski_light_cone_dichotomy.png")
    plt.close(fig)


def main() -> int:
    fig1_four_tier_separation_K4_K5()
    fig2_tang_elphick_quadratic_breakdown()
    fig3_minkowski_light_cone_dichotomy()
    print("GENERATED 3 F64 FIGURES OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
