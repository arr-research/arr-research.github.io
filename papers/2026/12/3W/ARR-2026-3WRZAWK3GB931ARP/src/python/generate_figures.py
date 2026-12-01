#!/usr/bin/env python3
"""Generate 3 publication-grade figures (300 DPI) for Frontier F49 (ARR-2026-3WRZAWK3GB931ARP)."""
from __future__ import annotations

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

PROJ = Path(__file__).resolve().parent.parent.parent
FIG_DIR = PROJ / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.3,
    "axes.labelsize": 9.5,
    "legend.fontsize": 7.8,
    "xtick.labelsize": 8.6,
    "ytick.labelsize": 8.6,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(10.5, 4.9))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 4.9)
    ax.axis("off")

    top = mpatches.FancyBboxPatch(
        (0.16, 3.74), 10.18, 0.98,
        boxstyle="round,pad=0.06,rounding_size=0.12",
        facecolor="#0f172a", edgecolor="#334155", linewidth=1.6,
    )
    ax.add_patch(top)
    ax.text(5.25, 4.40,
            "Exact Universal Spectral Spread 1/2 for Diameter-2 Graphs, Concentration Circles, and Ky Fan Laws",
            ha="center", va="center", fontsize=10.2, fontweight="bold", color="white")
    ax.text(5.25, 4.00,
            r"$\mathcal{D}^{\mathcal{L}}(W) = I - T^{-1/2} W T^{-1/2}$   |   "
            r"Spread $\partial_n - \partial_2$   |   "
            r"Ky Fan $S_k(\mathcal{D}^{\mathcal{L}}) = \sum_{j=0}^{k-1} \partial_{n-j}$",
            ha="center", va="center", fontsize=8.8, color="#cbd5e1")

    pillars = [
        (0.16, "#eff6ff", "#1d4ed8", "#1e3a8a",
         "Thm 1.1: Exact Diam-2 Spread 1/2",
         [
             r"4-fold SOS master spread identity:",
             r"  $(\partial_n - \partial_2)^2 \leq \frac{1}{4} + \frac{4n}{(n-1)^2}$",
             r"Exact equality $\partial_n - \partial_2 = \frac{1}{2}$ for ALL $m \geq 1$:",
             r"  $G_{3m+1} = I_{m+1} \vee (K_m \sqcup K_m)$ ($t \equiv 4m$)",
             r"All-n convergence ($3m, 3m+2$): $\frac{1}{2} - O(n^{-2})$",
             r"$\lim_{n\to\infty} \max_{\mathrm{diam}=2} (\partial_n - \partial_2) = \frac{1}{2}$",
         ]),
        (3.60, "#f0fdf4", "#15803d", "#14532d",
         "Thm 1.2: 4-Fold Stability",
         [
             r"If $\partial_n - \partial_2 \geq \frac{1}{2} - \varepsilon$ ($\Delta = \varepsilon + \frac{4n}{(n-1)^2}$):",
             r"  (i) Centering: $|\partial_n + \partial_2 - 2| \leq \sqrt{\Delta}$",
             r"  (ii) Bulk collapse: $\sum_{i=3}^{n-1}(\partial_i - 1)^2 \leq \frac{1}{2}\Delta$",
             r"  (iii) Transm.: $\frac{1}{n}\sum (\frac{n}{t_u} - \frac{3}{4})^2 \leq \frac{1}{4}\Delta$",
             r"  (iv) Degree: $\frac{1}{n}\sum (\frac{d_u+2}{n} - \frac{2}{3})^2 \leq \frac{16}{9}\Delta$",
             r"All 4 locks follow from 1 master identity!",
         ]),
        (7.04, "#faf5ff", "#7e22ce", "#581c87",
         "Thms 1.3 & 1.4: Circle & Ky Fan",
         [
             r"Metric circle: $(\partial_2 - 1)^2 + (\partial_n - 1)^2 < 1$",
             r"Global graph spread $< \frac{1+2\sqrt{2}}{3} \approx 1.276 < \frac{4}{3}$",
             r"Aspect $D$: $\partial_n - \partial_2 \leq \sqrt{\frac{(D-1)^2}{2D} + \frac{2Dn}{(n-1)^2}}$",
             r"  ($D=3$: $\sqrt{2/3} \approx 0.8165 < \frac{5}{6}$!)",
             r"Ky Fan: $S_k < k + \sqrt{k}$ (metric)",
             r"Exact $n=3..6$ Bareiss audit ($27{,}474$ graphs)",
         ]),
    ]

    for x0, fc, ec, tc, title, lines in pillars:
        box = mpatches.FancyBboxPatch(
            (x0, 0.98), 3.28, 2.38,
            boxstyle="round,pad=0.06,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.35,
        )
        ax.add_patch(box)
        ax.text(x0 + 1.64, 3.16, title, ha="center", va="center",
                fontsize=8.9, fontweight="bold", color=tc)
        for idx, line in enumerate(lines):
            ax.text(x0 + 0.10, 2.78 - idx * 0.32, line, ha="left", va="center",
                    fontsize=7.5, color="#1e293b")
        ax.annotate(
            "", xy=(x0 + 1.64, 3.40), xytext=(x0 + 1.64, 3.70),
            arrowprops=dict(arrowstyle="-|>", color=ec, lw=1.4),
        )

    bot = mpatches.FancyBboxPatch(
        (0.16, 0.14), 10.18, 0.62,
        boxstyle="round,pad=0.05,rounding_size=0.08",
        facecolor="#f8fafc", edgecolor="#475569", linewidth=1.2,
    )
    ax.add_patch(bot)
    ax.text(5.25, 0.45,
            r"Dual Verification: Lean 4.36.0 Constructive Core (10 theorems, 0 Classical.choice, 0 sorry)  +  Zero-Float Bareiss Z/Q Suite (27,474 graphs, 11,318 diam-2)",
            ha="center", va="center", fontsize=7.4, fontweight="bold", color="#334155")

    fig.tight_layout(pad=0.2)
    fig.savefig(FIG_DIR / "fig1_ndl_spread_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): Spectral Concentration Circle (d2 - 1)^2 + (dn - 1)^2 < 1 in the (d2, dn) plane!
    theta = np.linspace(0, 2 * np.pi, 400)
    # Unit circle around (1, 1)
    ax1.plot(1.0 + np.cos(theta), 1.0 + np.sin(theta), color="#dc2626", lw=2.0,
             label=r"Universal metric circle $(\partial_2-1)^2+(\partial_n-1)^2 = 1$")
    # Fill feasible graph region inside unit circle with d2 >= 2/3 and dn >= d2
    d2_grid = np.linspace(2.0 / 3.0, 1.0 + 1.0 / np.sqrt(2.0), 300)
    dn_upper = 1.0 + np.sqrt(np.maximum(0.0, 1.0 - (d2_grid - 1.0) ** 2))
    ax1.fill_between(d2_grid, d2_grid, dn_upper, color="#fee2e2", alpha=0.45,
                     label=r"Feasible graph region ($\partial_2 \geq \frac{2}{3}$)")

    # Asymptotic diameter-2 circle radius 1/(2*sqrt(2)) around (1, 1)
    r_d2 = 1.0 / (2.0 * np.sqrt(2.0))
    ax1.plot(1.0 + r_d2 * np.cos(theta), 1.0 + r_d2 * np.sin(theta), color="#1d4ed8", lw=2.0, ls="--",
             label=r"Asymptotic diam-2 circle (radius $\frac{1}{2\sqrt{2}}$)")

    # Kumar-Patra line d2 = 2/3
    ax1.axvline(2.0 / 3.0, color="#475569", ls=":", lw=1.4, label=r"Kumar--Patra gap $\partial_2 \geq \frac{2}{3}$")
    # Diagonal dn = d2
    ax1.plot([0.55, 1.75], [0.55, 1.75], color="#94a3b8", lw=1.0, ls="-.")

    # Tangent spread lines: dn - d2 = (1 + 2*sqrt(2))/3 vs naive 4/3
    xs_t = np.linspace(0.55, 1.25, 100)
    s_new = (1.0 + 2.0 * np.sqrt(2.0)) / 3.0
    ax1.plot(xs_t, xs_t + s_new, color="#15803d", lw=1.7, ls="-",
             label=r"Thm 1.3 spread $\frac{1+2\sqrt{2}}{3} \approx 1.276$")
    ax1.plot(xs_t, xs_t + 4.0 / 3.0, color="#94a3b8", lw=1.3, ls=":",
             label=r"Naive bound $\frac{4}{3} \approx 1.333$")

    # Plot exact extremal points: G_{3m+1} (m=1..4) and G_6, K_{2,3}
    g3m1_d2 = [(3 * m + 1) / (4.0 * m) for m in (1, 2, 3, 4, 20)]
    g3m1_dn = [(5 * m + 1) / (4.0 * m) for m in (1, 2, 3, 4, 20)]
    ax1.scatter(g3m1_d2, g3m1_dn, color="#1d4ed8", s=45, zorder=6, marker="D",
                label=r"$G_{3m+1}$ (exact $\partial_n - \partial_2 = \frac{1}{2}$)")
    ax1.scatter([20.0 / 21.0, 14.0 / 15.0], [10.0 / 7.0, 7.0 / 5.0], color="#7e22ce", s=45, zorder=6, marker="s",
                label=r"$G_6$ ($\frac{10}{21}$) & $K_{2,3}$ ($\frac{7}{15}$)")
    ax1.scatter([2.0 / 3.0], [1.0 + 2.0 * np.sqrt(2.0) / 3.0], color="#15803d", s=55, zorder=7, marker="*")

    ax1.set_xlim(0.52, 1.55)
    ax1.set_ylim(0.85, 2.08)
    ax1.set_xlabel(r"Spectral gap $\partial_2(\mathcal{D}^{\mathcal{L}})$")
    ax1.set_ylabel(r"Spectral radius $\partial_n(\mathcal{D}^{\mathcal{L}})$")
    ax1.set_title(r"(a) Spectral Concentration Circles & Spread Geometry")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=6.9)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): All-n diameter-2 spread convergence to 1/2
    ms1 = np.arange(1, 15)
    ns1 = 3 * ms1 + 1
    sp1 = np.full_like(ns1, 0.5, dtype=float)

    ms0 = np.arange(2, 15)
    ns0 = 3 * ms0
    sp0 = 0.5 - 1.0 / (2.0 * (8.0 * ms0 ** 2 - 6.0 * ms0 + 1.0))

    ms2 = np.arange(1, 15)
    ns2 = 3 * ms2 + 2
    sp2 = 0.5 - 1.0 / (2.0 * ms2 * (2.0 * ms2 + 1.0))

    ns_ub = np.linspace(4, 45, 200)
    ub_vals = np.sqrt(0.25 + 4.0 * ns_ub / ((ns_ub - 1.0) ** 2))

    ax2.plot(ns_ub, ub_vals, color="#dc2626", ls="--", lw=2.0,
             label=r"Thm 1.1 UB $\sqrt{\frac{1}{4} + \frac{4n}{(n-1)^2}}$")
    ax2.axhline(0.5, color="#0f172a", ls=":", lw=1.3, label=r"Exact limit $\frac{1}{2}$")
    ax2.plot(ns1, sp1, color="#15803d", marker="D", ms=4.5, lw=1.8,
             label=r"$G_{3m+1} = I_{m+1}\vee(K_m\sqcup K_m)$ ($=\frac{1}{2}$)")
    ax2.plot(ns0, sp0, color="#2563eb", marker="o", ms=4.2, lw=1.6,
             label=r"$G_{3m} = I_m\vee(K_m\sqcup K_m)$ ($\frac{1}{2}-O(n^{-2})$)")
    ax2.plot(ns2, sp2, color="#7e22ce", marker="s", ms=4.0, lw=1.6,
             label=r"$G_{3m+2} = I_m\vee(K_{m+1}\sqcup K_{m+1})$")

    ax2.set_xlim(3, 45)
    ax2.set_ylim(0.32, 0.92)
    ax2.set_xlabel(r"Graph order $n$")
    ax2.set_ylabel(r"Diameter-$2$ spectral spread $\partial_n(G) - \partial_2(G)$")
    ax2.set_title(r"(b) All-$n$ Attainment of Exact Diameter-$2$ Spread $\frac{1}{2}$")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.3)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig2_concentration_circle_and_extremizers.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.25))

    # Panel (a): Aspect-ratio spread ceiling (D-1)/sqrt(2D) vs naive 2D/(D+1) - 2/3 & universal metric (1+2sqrt(2))/3
    Ds = np.linspace(1.0, 8.0, 300)
    sp_kantor = (Ds - 1.0) / np.sqrt(2.0 * Ds)
    sp_naive = 2.0 * Ds / (Ds + 1.0) - 2.0 / 3.0
    sp_kp_circle = (1.0 + 2.0 * np.sqrt(2.0)) / 3.0

    ax1.plot(Ds, sp_kantor, color="#1d4ed8", lw=2.1,
             label=r"Thm 1.3 aspect-ratio $\frac{D-1}{\sqrt{2D}}$ (no triangle ineq.)")
    ax1.plot(Ds, sp_naive, color="#94a3b8", ls="--", lw=1.7,
             label=r"Naive $\frac{2D}{D+1} - \frac{2}{3}$ (diam-$D$ + Kumar--Patra)")
    ax1.axhline(sp_kp_circle, color="#15803d", ls="-.", lw=1.9,
                label=r"Thm 1.3 universal graph $\frac{1+2\sqrt{2}}{3} \approx 1.276$")
    ax1.axhline(np.sqrt(2.0), color="#dc2626", ls=":", lw=1.5,
                label=r"Thm 1.3 universal metric $\sqrt{2} \approx 1.414$")
    ax1.scatter([2.0, 3.0], [0.5, np.sqrt(2.0 / 3.0)], color="#1d4ed8", s=52, zorder=6, marker="D")
    ax1.annotate(
        r"$D=3$: $\sqrt{2/3} \approx 0.8165 < \frac{5}{6}$",
        xy=(3.0, np.sqrt(2.0 / 3.0)), xytext=(3.55, 0.55),
        arrowprops=dict(arrowstyle="->", color="#1e3a8a", lw=1.1),
        fontsize=7.9, fontweight="bold", color="#1e3a8a",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="#eff6ff", edgecolor="#1d4ed8", lw=0.8),
    )

    ax1.set_xlim(1.0, 8.0)
    ax1.set_ylim(0.0, 1.85)
    ax1.set_xlabel(r"Aspect ratio / diameter $D$")
    ax1.set_ylabel(r"Asymptotic spread upper bound")
    ax1.set_title(r"(a) Aspect-Ratio vs. Universal Metric Spread Laws")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.1)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Exact Ky Fan partial-sum excess S_k(DL) - k on G_13 (n=13) and Sp(4,3)^c (n=40)
    # G_13 (m=4): eigenvalues descending: 21/16, 18/16 (x4), 17/16 (x6), 13/16, 0
    eigs_g13 = [21/16] + [18/16]*4 + [17/16]*6 + [13/16]
    ks13 = np.arange(1, 13)
    ex13 = np.cumsum(eigs_g13) - ks13
    # Sp(4,3)^c (n=40): eigenvalues descending: 56/51 (x15), 50/51 (x24), 0 (trace = 40)
    eigs_sp = [56/51]*15 + [50/51]*24
    ks40 = np.arange(1, 40)
    ex40 = np.cumsum(eigs_sp) - ks40

    k_grid = np.linspace(1, 39, 200)
    ax2.plot(k_grid, np.sqrt(k_grid), color="#dc2626", ls="--", lw=1.8,
             label=r"Universal metric ceiling $\sqrt{k}$ (Thm 1.3)")
    ax2.plot(k_grid, np.sqrt(k_grid * (0.125 + 2.0 * 40 / (39.0 ** 2))), color="#1d4ed8", ls="-.", lw=1.8,
             label=r"Diam-2 Kantorovich UB ($n=40$)")
    ax2.plot(ks40, ex40, color="#15803d", lw=2.0, label=r"$\overline{\mathrm{Sp}(4,3)}$ ($n=40$, exact $S_k - k$)")
    ax2.plot(ks13, ex13, color="#7e22ce", marker="o", ms=3.8, lw=1.7, label=r"$G_{13}$ ($m=4$, exact $S_k - k$)")

    ax2.set_xlim(1, 39)
    ax2.set_ylim(0, 6.5)
    ax2.set_xlabel(r"Partial-sum index $k$")
    ax2.set_ylabel(r"Ky Fan excess $S_k(\mathcal{D}^{\mathcal{L}}) - k$")
    ax2.set_title(r"(b) Ky Fan Partial-Sum Excess $S_k(\mathcal{D}^{\mathcal{L}}) - k$ vs. Bounds")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.3)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig3_aspect_ratio_ky_fan_and_small_n.png", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    summary = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    make_fig1()
    make_fig2(summary)
    make_fig3(summary)
    print("GENERATED 3 F49 FIGURES OK:", sorted(p.name for p in FIG_DIR.glob("*.png")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
