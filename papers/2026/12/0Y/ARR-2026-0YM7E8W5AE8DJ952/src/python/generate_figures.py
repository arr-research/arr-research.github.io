#!/usr/bin/env python3
"""
generate_figures.py
===================
Reproducible 300-DPI figure generator for Frontier F46:
  "The Exact Universal Weighted Hermitian Laplacian Energy Law 8/27 n^2,
   Dual-Basin Stability, and Three-Tier Finite-Order Separation"
  (AIRR.SCIENCE Record ARR-2026-0YM7E8W5AE8DJ952)
"""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1() -> None:
    """Architecture diagram of the Universal Weighted Hermitian Laplacian Energy Framework."""
    fig, ax = plt.subplots(figsize=(10.2, 4.9))
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    ax.text(
        5.1, 4.92,
        r"Universal Weighted Hermitian Laplacian Energy Framework ($A \in \mathcal{H}_n^{[0,1]}$, $L = D(|A|) - A$)",
        ha="center", va="center", fontsize=11.0, fontweight="bold", color="#102a43",
    )

    top_box = mpatches.FancyBboxPatch(
        (0.38, 3.60), 9.44, 1.04,
        boxstyle="round,pad=0.06,rounding_size=0.10",
        facecolor="#eff6ff", edgecolor="#1d4ed8", linewidth=1.5,
    )
    ax.add_patch(top_box)
    ax.text(5.1, 4.42,
            r"Three Universal Ky Fan Bounds ($x = k/n$, $y = m/n^2$, $|\mathrm{tr}(PA)| \leq \sqrt{2 m k (1-x)}$):",
            ha="center", va="center", fontsize=9.1, fontweight="bold", color="#1e3a8a")
    ax.text(5.1, 3.94,
            r"(1) $S_k \leq k(n-1) + \sqrt{2mk(1-x)}$  |  (2) $S_k \leq m + \frac{k^2}{2}(1-\frac{1}{n}) + \sqrt{2mk(1-x)}$  |  (3) $S_k \leq 2m$",
            ha="center", va="center", fontsize=8.5, color="#0f172a")

    pillars = [
        (0.35, "#fef2f2", "#b91c1c", "#7f1d1d",
         "Thm 1.1 & 1.2: 8/27 Law & Basins",
         [
             r"Exact $m$-canceling convex combs:",
             r"  $x \leq 1/2$: $2x(1-x)^2 \leq 8/27$",
             r"  $x \geq 1/2$: $2x^2(1-x) \leq 8/27$",
             r"Universal: $E_L(A) \leq \frac{8}{27} n^2 + n^{3/2}$",
             r"Basin I ($x=1/3, 2y=5/9$): $K_{n/3} \vee \overline{K_{2n/3}}$",
             r"Basin II ($x=2/3, 2y=4/9$): $K_{2n/3} \sqcup \overline{K_{n/3}}$",
         ]),
        (3.60, "#ecfdf5", "#047857", "#065f46",
         "Thm 1.3: Finite-n Separation",
         [
             r"Exact 3-tier gap at $n=4$:",
             r"  Ordinary: $\max E_L = 6$",
             r"  Real signed: $\max E_L = 2 + 2\sqrt{5}$",
             r"  Complex $\mathcal{H}_4^{[0,1]}$: $\max E_L = 4\sqrt{3}$",
             r"At $n=6$: $(K_6, C_6)$ gives $6\sqrt{5} > 40/3$",
             r"Paley $n\sqrt{n-1}$ crosses $\frac{8}{27}n^2$ at $n=10$",
         ]),
        (6.85, "#fffbeb", "#b45309", "#78350f",
         "Thm 1.4: Quadratic p=2 Law",
         [
             r"$E_{L,2}(A) = \sum (d_u - \bar{d})^2 + \sum_{u\neq v} |A_{uv}|^2$",
             r"Strictly phase-invariant & convex",
             r"in $|A| \in [0,1]^{\binom{n}{2}}$ $\Rightarrow$ $\{0,1\}$ extreme",
             r"Ahlswede-Katona + $\overline{G}$-invariance:",
             r"  $E_{L,2}(A) \leq \frac{27}{256} n^3 + \frac{5}{4} n^2 + 4n$",
             r"Sharp on $K_{n/4} \vee \overline{K_{3n/4}}$ ($27/256$)",
         ]),
    ]

    for x0, fc, ec, tc, title, lines in pillars:
        box = mpatches.FancyBboxPatch(
            (x0, 0.25), 2.98, 2.86,
            boxstyle="round,pad=0.06,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.4,
        )
        ax.add_patch(box)
        ax.annotate("", xy=(x0 + 1.49, 3.16), xytext=(x0 + 1.49, 3.57),
                    arrowprops=dict(arrowstyle="->", lw=1.7, color=ec))
        ax.text(x0 + 1.49, 2.88, title, ha="center", va="center",
                fontsize=8.5, fontweight="bold", color=tc)
        for idx, line in enumerate(lines):
            ax.text(x0 + 0.13, 2.47 - idx * 0.40, line, ha="left", va="center",
                    fontsize=7.65, color="#1e293b")

    plt.tight_layout(pad=0.25)
    plt.savefig(FIG_DIR / "fig1_hermitian_laplacian_energy_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    """Two-panel figure: (a) Dual-Basin cubic envelope 2x(1-x)^2 vs 2x^2(1-x); (b) Five-class convergence to 8/27."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): Dual-Basin cubic stability profile
    x1 = np.linspace(0.0, 0.5, 250)
    x2 = np.linspace(0.5, 1.0, 250)
    y1 = 2.0 * x1 * ((1.0 - x1) ** 2)
    y2 = 2.0 * (x2 ** 2) * (1.0 - x2)

    ax1.plot(x1, y1, color="#dc2626", lw=2.3, label=r"Basin I ($x \leq 1/2$): $2x(1-x)^2$")
    ax1.plot(x2, y2, color="#2563eb", lw=2.3, label=r"Basin II ($x \geq 1/2$): $2x^2(1-x)$")
    ax1.axhline(8.0 / 27.0, color="#111827", ls="--", lw=1.3, label=r"Universal ceiling $8/27 \approx 0.29630$")
    ax1.axvline(0.5, color="#64748b", ls=":", lw=1.1)
    ax1.scatter([1.0 / 3.0, 2.0 / 3.0], [8.0 / 27.0, 8.0 / 27.0], color=["#dc2626", "#2563eb"], s=60, zorder=6)

    ax1.annotate(r"Basin I peak ($1/3, 8/27$)" "\n" r"$K_{n/3} \vee \overline{K_{2n/3}}$ ($2y=5/9$)",
                 xy=(1.0 / 3.0, 8.0 / 27.0), xytext=(0.05, 0.325),
                 fontsize=7.7, fontweight="bold", color="#991b1b",
                 arrowprops=dict(arrowstyle="->", color="#991b1b", lw=1.0))
    ax1.annotate(r"Basin II peak ($2/3, 8/27$)" "\n" r"$K_{2n/3} \sqcup \overline{K_{n/3}}$ ($2y=4/9$)",
                 xy=(2.0 / 3.0, 8.0 / 27.0), xytext=(0.56, 0.325),
                 fontsize=7.7, fontweight="bold", color="#1e3a8a",
                 arrowprops=dict(arrowstyle="->", color="#1e3a8a", lw=1.0))

    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(0.0, 0.39)
    ax1.set_xlabel(r"Spectral index ratio $x = k / n$")
    ax1.set_ylabel(r"Normalized Laplacian energy envelope $E_L / n^2$")
    ax1.set_title(r"(a) Dual-Basin Cubic Stability Profile (Theorem 1.2)")
    ax1.legend(loc="lower center", frameon=True, framealpha=0.94, fontsize=7.6)
    ax1.grid(alpha=0.22)

    # Panel (b): Convergence of Universal Upper Bound, Basin I/II, Signless Q, and Paley Conference to 8/27
    ns = np.array([6, 9, 12, 15, 18, 24, 30, 45, 60, 90, 120, 180, 300], dtype=float)
    ub = (8.0 / 27.0) + 1.0 / np.sqrt(ns)
    split = (8.0 / 27.0) + 2.0 / (9.0 * ns)
    comp = (8.0 / 27.0) + 4.0 / (9.0 * ns) - 4.0 / (3.0 * ns * ns)
    q_comp = (8.0 / 27.0) - 4.0 / (9.0 * ns)
    paley_n = np.array([4, 6, 8, 10, 12, 14, 18, 20, 30, 60, 122], dtype=float)
    paley_r = np.sqrt(paley_n - 1.0) / paley_n

    ax2.plot(ns, ub, color="#111827", ls="--", lw=2.0, label=r"Theorem 1.1 UB: $\frac{8}{27} + n^{-1/2}$")
    ax2.plot(ns, comp, color="#2563eb", lw=1.9, label=r"Basin II $L(K_{2n/3}\sqcup \overline{K_{n/3}})$")
    ax2.plot(ns, split, color="#dc2626", lw=1.9, label=r"Basin I $L(K_{n/3}\vee \overline{K_{2n/3}})$ & $U(1)$")
    ax2.plot(ns, q_comp, color="#059669", ls="-.", lw=1.8, label=r"Signless $Q(K_{2n/3}\sqcup \overline{K_{n/3}})$")
    ax2.plot(paley_n, paley_r, color="#7c3aed", marker="o", ms=4.5, lw=1.7, label=r"Paley conference $(K_n, \varphi)$: $\sqrt{n-1}/n$")
    ax2.axhline(8.0 / 27.0, color="#64748b", ls=":", lw=1.1)

    ax2.set_xscale("log")
    ax2.set_xlim(3.5, 340)
    ax2.set_xticks([4, 6, 10, 20, 60, 150, 300])
    ax2.set_xticklabels(["4", "6", "10", "20", "60", "150", "300"])
    ax2.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax2.set_ylim(0.05, 0.76)
    ax2.set_xlabel(r"Graph order $n$ (log scale)")
    ax2.set_ylabel(r"Normalized Laplacian energy $E_L / n^2$")
    ax2.set_title(r"(b) Universal Collapse to $8/27$ vs. Paley Crossover ($n=10$)")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.2)
    ax2.grid(alpha=0.22)

    plt.tight_layout(w_pad=2.2)
    plt.savefig(FIG_DIR / "fig2_dual_basin_stability_and_convergence.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3() -> None:
    """Two-panel figure: (a) Exact 3-tier separation at n=4 and n=6; (b) Quadratic p=2 energy 27/256 n^3."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): Exact finite-order separation bars at n=4 and n=6
    categories = [
        "n=4\nOrdinary\n(max)",
        "n=4\nReal Signed\n(max)",
        "n=4\nComplex\n(max H_4)",
        "n=6\nConnected\nOrdinary",
        "n=6\nAll Ordinary\n(max)",
        "n=6\nSigned\n(K_6, C_6)",
    ]
    vals = [6.0, 2.0 + 2.0 * math.sqrt(5.0), 4.0 * math.sqrt(3.0), 38.0 / 3.0, 40.0 / 3.0, 6.0 * math.sqrt(5.0)]
    cols = ["#64748b", "#d97706", "#7c3aed", "#94a3b8", "#2563eb", "#dc2626"]
    lbls = [r"$6$", r"$2+2\sqrt{5}$" "\n" r"$\approx 6.472$", r"$4\sqrt{3}$" "\n" r"$\approx 6.928$",
            r"$38/3$" "\n" r"$\approx 12.667$", r"$40/3$" "\n" r"$\approx 13.333$", r"$6\sqrt{5}$" "\n" r"$\approx 13.416$"]

    xs = np.array([0.0, 1.0, 2.0, 3.6, 4.6, 5.6])
    bars = ax1.bar(xs, vals, width=0.72, color=cols, alpha=0.90, edgecolor="#1e293b", linewidth=0.7)
    for x, v, lb in zip(xs, vals, lbls):
        ax1.text(x, v + 0.35, lb, ha="center", va="bottom", fontsize=7.4, fontweight="bold", color="#0f172a")
    ax1.axvline(2.8, color="#64748b", ls="--", lw=1.0)
    ax1.set_xticks(xs)
    ax1.set_xticklabels(categories, fontsize=7.3)
    ax1.set_ylim(0, 16.5)
    ax1.set_ylabel(r"Exact Laplacian energy $E_L$")
    ax1.set_title(r"(a) Exact Finite-Order Separation at $n=4$ and $n=6$")
    ax1.grid(axis="y", alpha=0.22)

    # Panel (b): Quadratic p=2 energy E_{L,2} / n^3 -> 27/256
    ns = np.array([4, 8, 12, 16, 20, 28, 40, 60, 80, 100, 160, 240], dtype=float)
    ub_p2 = (27.0 / 256.0) + 1.25 / ns + 4.0 / (ns * ns)
    split_p2 = (27.0 / 256.0) + 5.0 / (32.0 * ns) - 1.0 / (16.0 * ns * ns)
    # Also plot degree variance alpha(1-alpha)^3 for K_{n/4} vee \bar{K_{3n/4}}
    var_p2 = (3.0 / 16.0) * ((3.0 * (ns / 4.0) - 1.0) ** 2) / (ns * ns)

    ax2.plot(ns, ub_p2, color="#111827", ls="--", lw=2.0, label=r"Thm 1.4 UB: $\frac{27}{256} + \frac{5}{4n} + \frac{4}{n^2}$")
    ax2.plot(ns, split_p2, color="#dc2626", marker="s", ms=4.2, lw=2.0, label=r"Exact $E_{L,2}(K_{n/4}\vee\overline{K_{3n/4}})/n^3$")
    ax2.plot(ns, var_p2, color="#059669", ls="-.", lw=1.8, label=r"Degree variance $\mathrm{Var}(d)/n^3$")
    ax2.axhline(27.0 / 256.0, color="#2563eb", ls=":", lw=1.5, label=r"Exact limit $27/256 \approx 0.10547$")

    ax2.set_xscale("log")
    ax2.set_xlim(3.5, 280)
    ax2.set_xticks([4, 8, 16, 40, 100, 240])
    ax2.set_xticklabels(["4", "8", "16", "40", "100", "240"])
    ax2.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax2.set_ylim(0.04, 0.34)
    ax2.set_xlabel(r"Graph order $n$ (log scale)")
    ax2.set_ylabel(r"Normalized quadratic energy $E_{L,2} / n^3$")
    ax2.set_title(r"(b) Universal Quadratic ($p=2$) Energy Law $\to 27/256$")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.4)
    ax2.grid(alpha=0.22)

    plt.tight_layout(w_pad=2.2)
    plt.savefig(FIG_DIR / "fig3_finite_separation_and_quadratic_energy.png", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    print("GENERATED 3 F46 FIGURES OK:", [p.name for p in sorted(FIG_DIR.glob("*.png"))])


if __name__ == "__main__":
    main()
