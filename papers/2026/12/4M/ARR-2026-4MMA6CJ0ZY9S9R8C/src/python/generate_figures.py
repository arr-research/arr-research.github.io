#!/usr/bin/env python3
"""
generate_figures.py
Frontier F61 (ARR-2026-4MMA6CJ0ZY9S9R8C) — Generate 3 publication-grade 300-DPI figures.
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIG_DIR = Path(__file__).resolve().parent.parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 7.8,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def fig1_hadamard_fourier_and_mantel_gap() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.3))

    # Panel (a): Exact Complex Fourier Capacity r - sqrt(r) vs Real Popoviciu/Mantel Upper Ceilings
    ax1 = axes[0]
    rs_odd = np.array([3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31], dtype=float)
    rs_mod2 = np.array([6, 10, 14, 18, 22, 26, 30], dtype=float)

    gap_odd_lb = np.sqrt(rs_odd + 1.0 - 1.0 / rs_odd) - np.sqrt(rs_odd)
    gap_odd_ub = np.sqrt(rs_odd + 1.0) - np.sqrt(rs_odd)
    gap_mod2_lb = np.sqrt(rs_mod2 + 2.0 - 4.0 / rs_mod2) - np.sqrt(rs_mod2)
    gap_mod2_ub = np.sqrt(rs_mod2 + 2.0) - np.sqrt(rs_mod2)

    ax1.fill_between(rs_mod2, gap_mod2_lb, gap_mod2_ub, color="#dc2626", alpha=0.22)
    ax1.plot(rs_mod2, gap_mod2_lb, "s-", color="#dc2626", lw=1.8, ms=5.0,
             label=r"$r \equiv 2\;(\mathrm{mod}\;4)$ Mantel LB: $\sqrt{r + 2 - 4/r} - \sqrt{r}$")
    ax1.plot(rs_mod2, gap_mod2_ub, "s--", color="#991b1b", lw=1.3, ms=4.0,
             label=r"$r = 2^t - 2, q-1$ deletion UB: $\sqrt{r+2} - \sqrt{r}$")

    ax1.fill_between(rs_odd, gap_odd_lb, gap_odd_ub, color="#2563eb", alpha=0.22)
    ax1.plot(rs_odd, gap_odd_lb, "o-", color="#2563eb", lw=1.8, ms=4.5,
             label=r"$r$ odd Popoviciu LB: $\sqrt{r + 1 - 1/r} - \sqrt{r}$")
    ax1.plot(rs_odd, gap_odd_ub, "o--", color="#1e3a8a", lw=1.3, ms=3.8,
             label=r"$r = 2^t - 1, q$ deletion UB: $\sqrt{r+1} - \sqrt{r}$")

    ax1.set_xlabel(r"Part Size $r$ of Complete Bipartite Graph $K_{r, r}$")
    ax1.set_ylabel(r"Real-vs-Complex Gap $\lambda_{\mathrm{frust}}^{\mathbb{C}} - \lambda_{\mathrm{frust}}^{\mathbb{R}}$")
    ax1.set_title(r"(a) Sharp Mantel & Popoviciu Gap Bands on $K_{r, r}$", fontweight="bold", pad=8)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", frameon=True, fontsize=7.2)

    # Panel (b): Rescaled gap sqrt(r) * (lambda_C - lambda_R) converging to 1/2 (odd 3 mod 4) and 1 (2 mod 4)!
    ax2 = axes[1]
    r_cont = np.linspace(3, 64, 200)
    r_m2 = np.linspace(6, 64, 200)
    ax2.axhline(1.0, color="#dc2626", ls=":", lw=1.6, label=r"Asymptotic limit $1$ ($r \equiv 2\;(\mathrm{mod}\;4)$)")
    ax2.axhline(0.5, color="#2563eb", ls=":", lw=1.6, label=r"Asymptotic limit $1/2$ ($r \equiv 3\;(\mathrm{mod}\;4)$)")
    ax2.plot(r_m2, np.sqrt(r_m2) * (np.sqrt(r_m2 + 2.0 - 4.0 / r_m2) - np.sqrt(r_m2)),
             color="#dc2626", lw=2.0, label=r"Mantel lower bound ($r \equiv 2\;(\mathrm{mod}\;4)$)")
    ax2.plot(r_m2, np.sqrt(r_m2) * (np.sqrt(r_m2 + 2.0) - np.sqrt(r_m2)),
             color="#991b1b", ls="--", lw=1.5, label=r"Hadamard $s=2$ deletion upper bound")
    ax2.plot(r_cont, np.sqrt(r_cont) * (np.sqrt(r_cont + 1.0 - 1.0 / r_cont) - np.sqrt(r_cont)),
             color="#2563eb", lw=2.0, label=r"Popoviciu lower bound (odd $r$)")
    ax2.plot(r_cont, np.sqrt(r_cont) * (np.sqrt(r_cont + 1.0) - np.sqrt(r_cont)),
             color="#1e3a8a", ls="--", lw=1.5, label=r"Hadamard $s=1$ deletion upper bound")

    ax2.set_xlabel(r"Part Size $r$")
    ax2.set_ylabel(r"Rescaled Gap $\sqrt{r}\,(\lambda_{\mathrm{frust}}^{\mathbb{C}} - \lambda_{\mathrm{frust}}^{\mathbb{R}})$")
    ax2.set_ylim(0.35, 1.15)
    ax2.set_title(r"(b) Exact Leading Constants $1/2$ vs. $1$ (2x Mantel Factor)", fontweight="bold", pad=8)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="lower right", frameon=True, fontsize=7.0)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_hadamard_fourier_and_mantel_gap.png")
    plt.close(fig)


def fig2_finite_benchmarks_and_p3_ceiling() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.3))

    # Panel (a): Real vs Complex Frustration Capacity on K_{3,3}, K_4-e, K_5-e, Prism, Octahedron
    ax1 = axes[0]
    labels = [r"$K_4 - e$", r"$K_{3,3}$", r"Prism" + "\n" + r"$K_3 \times K_2$", r"$K_5 - e$", r"Octahedron" + "\n" + r"$K_{2,2,2}$"]
    real_vals = [3 - math.sqrt(5), 1.0, 1.0, (9 - math.sqrt(33)) / 2, 2.0]
    comp_vals = [1.0, 3 - math.sqrt(3), (5 - math.sqrt(5)) / 2, 2.0, 4 - math.sqrt(2)]
    x = np.arange(len(labels))
    w = 0.34
    ax1.bar(x - w / 2, real_vals, w, label=r"Exact Real $\lambda_{\mathrm{frust}}^{\mathbb{R}}(G)$", color="#dc2626", edgecolor="#7f1d1d", zorder=3)
    ax1.bar(x + w / 2, comp_vals, w, label=r"Exact $\lambda_{\mathrm{frust}}^{\mathbb{C}}(G) = \lambda_{\mathrm{frust}}^{\mathbb{H}}(G)$", color="#2563eb", edgecolor="#1e3a8a", zorder=3)
    for i, (rv, cv) in enumerate(zip(real_vals, comp_vals)):
        ax1.text(i - w / 2, rv + 0.05, f"{rv:.2f}", ha="center", va="bottom", fontsize=7.8, color="#991b1b")
        ax1.text(i + w / 2, cv + 0.05, f"{cv:.2f}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#1e3a8a")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.4)
    ax1.set_ylabel(r"Frustration Capacity $\lambda_{\mathrm{frust}}(G)$")
    ax1.set_ylim(0, 3.05)
    ax1.set_title(r"(a) Exact Real-vs-Complex Separation Benchmarks (Thm 1.3)", fontweight="bold", pad=8)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True, fontsize=8.0)

    # Panel (b): Tree-Induced Ceiling Saturation across K_4-e, K_5-e, Octahedron, Prism
    ax2 = axes[1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.8)
    ax2.axis("off")
    ax2.set_title(r"(b) Exact Cyclotomic Saturation of Induced-Tree Ceilings (Thm 1.1a & 1.3)", fontweight="bold", pad=8)

    boxes = [
        (0.3, 4.75, 9.4, 1.65, "#eff6ff", "#1d4ed8",
         r"$K_4 - e$ ($\mu_6$): $\mathrm{spec}(L) = \{1, 1, 3, 5\}$ saturates $P_3$ ceiling $1$" + "\n"
         + r"Strictly beats $\lambda_{\mathrm{frust}}^{\mathbb{R}}(K_4 - e) = 3 - \sqrt{5} \approx 0.764$"),
        (0.3, 2.55, 9.4, 1.75, "#f0fdf4", "#15803d",
         r"$K_5 - e$ ($\mu_6$): $\mathrm{spec}(L) = \{2, 2, 2, 6, 6\}$ saturates $P_3$ ceiling $2$" + "\n"
         + r"Strictly beats BOTH $\mathbb{R}$ and $\mu_4$: exact $\lambda_{\mathrm{frust}}^{\mathbb{R}} = \lambda_{\mathrm{frust}}^{\mu_4} = \frac{9-\sqrt{33}}{2} \approx 1.628$"),
        (0.3, 0.35, 9.4, 1.75, "#faf5ff", "#7e22ce",
         r"Octahedron $K_{2,2,2}$ ($\mu_8$, $P_3$): $\lambda_{\mathrm{frust}}^{\mathbb{R}}=2 < 4-\sqrt{2} = \lambda_{\mathrm{frust}}^{\mathbb{C}} = \lambda_{\mathrm{frust}}^{\mathbb{H}}$" + "\n"
         + r"Prism $K_3 \times K_2$ ($\mu_5$, $P_4$): $\lambda_{\mathrm{frust}}^{\mathbb{R}}=1 < \frac{5-\sqrt{5}}{2} = \lambda_{\mathrm{frust}}^{\mathbb{C}} = \lambda_{\mathrm{frust}}^{\mathbb{H}}$"),
    ]
    for bx, by, bw, bh, fc, ec, txt in boxes:
        rect = plt.Rectangle((bx, by), bw, bh, facecolor=fc, edgecolor=ec, linewidth=1.6, zorder=2)
        ax2.add_patch(rect)
        ax2.text(bx + bw / 2, by + bh / 2, txt, ha="center", va="center", fontsize=8.0, color="#111111", zorder=3)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_finite_benchmarks_and_p3_ceiling.png")
    plt.close(fig)


def fig3_mantel_orthogonality_graph_and_r_mod4() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.2))

    # Panel (a): Proof mechanism of Mantel's Theorem for r == 2 (mod 4) on G_perp (r = 6 -> K_{3,3} extremal!)
    ax = axes[0]
    ax.set_xlim(-1.6, 4.6)
    ax.set_ylim(-1.3, 2.3)
    ax.axis("off")
    ax.set_title(r"(a) Mantel Proof Mechanism on $G_\perp$ ($r = 6 \equiv 2\;\mathrm{mod}\;4$)", fontweight="bold", pad=8)

    left_pts = [(-0.8, 1.5), (-0.8, 0.5), (-0.8, -0.5)]
    right_pts = [(1.6, 1.5), (1.6, 0.5), (1.6, -0.5)]
    # Triangle-free max edges: K_{3,3} orthogonal pairs (dashed green)
    for lx, ly in left_pts:
        for rx, ry in right_pts:
            ax.plot([lx, rx], [ly, ry], color="#16a34a", ls="--", lw=1.2, alpha=0.75, zorder=1)
    # Forced non-orthogonal triangles (solid red: |M_{ab}| >= 2!)
    for pts in (left_pts, right_pts):
        for i in range(3):
            for j in range(i + 1, 3):
                p1, p2 = pts[i], pts[j]
                if abs(p1[1] - p2[1]) > 1.5:
                    # curved arc
                    ys = np.linspace(p2[1], p1[1], 40)
                    dx = -0.45 if p1[0] < 0 else 0.45
                    xs = p1[0] + dx * np.sin(np.pi * (ys - p2[1]) / (p1[1] - p2[1]))
                    ax.plot(xs, ys, color="#dc2626", lw=2.4, zorder=2)
                else:
                    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color="#dc2626", lw=2.4, zorder=2)

    for idx, (x, y) in enumerate(left_pts + right_pts):
        ax.scatter([x], [y], s=260, facecolor="#dbeafe", edgecolor="#1e3a8a", lw=1.6, zorder=4)
        ax.text(x, y, f"$h_{idx+1}$", ha="center", va="center", fontsize=8.4, fontweight="bold", zorder=5)

    ax.text(2.35, 1.75,
            "Hadamard $4$-divisibility:\n"
            + r"$r \equiv 2\;(\mathrm{mod}\;4) \Rightarrow$ no $K_3$ in $G_\perp$" + "\n\n"
            + "Mantel's Theorem:\n"
            + r"$e(G_\perp) \leq r^2 / 4$ (green dashed)" + "\n"
            + r"$\Rightarrow \geq \frac{r(r-2)}{4}$ non-orth. pairs (red)" + "\n"
            + r"Each has $|M_{ab}| \geq 2 \Rightarrow M_{ab}^2 \geq 4$" + "\n"
            + r"$\Rightarrow \sum_{a \neq b} M_{ab}^2 \geq 2 r (r - 2)$",
            fontsize=7.6, va="top", bbox=dict(boxstyle="round,pad=0.38", fc="#f8fafc", ec="#94a3b8"))

    # Panel (b): Frustration capacity across all r = 2..16 showing 4-periodicity!
    ax2 = axes[1]
    rs = np.arange(2, 17)
    cap_C = rs - np.sqrt(rs)
    cap_R_ub = []
    cols = []
    for r in rs:
        if r == 2 or r % 4 == 0:
            cap_R_ub.append(r - math.sqrt(r))
            cols.append("#16a34a")
        elif r % 4 == 2:
            cap_R_ub.append(r - math.sqrt(r + 2.0 - 4.0 / r))
            cols.append("#dc2626")
        else:
            cap_R_ub.append(r - math.sqrt(r + 1.0 - 1.0 / r))
            cols.append("#2563eb")
    ax2.plot(rs, cap_C, "k-", lw=1.5, alpha=0.65, label=r"Exact $\lambda_{\mathrm{frust}}^{\mathbb{C}}(K_{r,r}) = r - \sqrt{r}$")
    ax2.scatter(rs, cap_R_ub, c=cols, s=55, zorder=5, edgecolor="#111111")
    # Dummy scatter for legend
    ax2.scatter([], [], color="#16a34a", s=45, label=r"$r = 2$ or $4 \mid r$: $\mathbb{R}$ hits $r - \sqrt{r}$")
    ax2.scatter([], [], color="#2563eb", s=45, label=r"$r$ odd: $\mathbb{R}$ strictly below (Popoviciu)")
    ax2.scatter([], [], color="#dc2626", s=45, label=r"$r \equiv 2\;(\mathrm{mod}\;4)$: $2\times$ Mantel penalty")
    ax2.set_xlabel(r"Part Size $r$ of $K_{r, r}$")
    ax2.set_ylabel(r"Frustration Capacity $\lambda_{\mathrm{frust}}(K_{r, r})$")
    ax2.set_title(r"(b) Four-Class Mod-4 Structure on $K_{r, r}$ ($r = 2..16$)", fontweight="bold", pad=8)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True, fontsize=7.4)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_mantel_orthogonality_graph_and_r_mod4.png")
    plt.close(fig)


if __name__ == "__main__":
    fig1_hadamard_fourier_and_mantel_gap()
    fig2_finite_benchmarks_and_p3_ceiling()
    fig3_mantel_orthogonality_graph_and_r_mod4()
    print("GENERATED 3 F61 FIGURES OK")
