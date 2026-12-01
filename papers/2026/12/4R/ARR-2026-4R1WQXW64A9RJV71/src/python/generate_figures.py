#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality figures for Frontier F65 (ARR-2026-4R1WQXW64A9RJV71).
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


def fig1_phase_transition_and_bipartite_persistence() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Normalized max spread s_max(n) / n across unsigned, bipartite, and quantum (R,C,H)
    ax = axes[0]
    ns = np.arange(4, 41)
    frob = np.sqrt(2 * ns * (ns - 1)) / ns
    real_lb = np.where(ns % 2 == 0, np.sqrt(2 * ns**2 - 4 * ns + 4), np.sqrt(2 * ns**2 - 4 * ns + 3)) / ns
    unsign_asymp = np.full_like(ns, 2.0 / np.sqrt(3.0), dtype=float)
    bip = np.where(ns % 2 == 0, ns, np.sqrt(ns**2 - 1)) / ns

    ax.plot(ns, frob, color="#7c3aed", lw=1.9, ls="--", label=r"Universal Frobenius ceiling $\sqrt{2n(n-1)}/n \to \sqrt{2}$")
    ax.plot(ns, real_lb, color="#dc2626", lw=2.1, label=r"Real signed $M_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$ ($\to \sqrt{2} \approx 1.4142$)")
    ax.plot(ns, unsign_asymp, color="#2563eb", lw=1.9, ls="-.", label=r"Unsigned BRTU (2022) ceiling $2/\sqrt{3} \approx 1.1547$")
    ax.plot(ns, bip, color="#15803d", lw=1.8, ls=":", label=r"Bipartite persistence (u = $\mathbb{R} = \mathbb{C} = \mathbb{H} \to 1$)")
    ax.fill_between(ns, unsign_asymp, real_lb, color="#fecaca", alpha=0.35, label=r"Phase transition $+(\sqrt{2} - 2/\sqrt{3})n$")
    ax.set_xlabel(r"Graph Order $n$")
    ax.set_ylabel(r"Normalized Maximum Spread $s_{\max}(n) / n$")
    ax.set_ylim(0.92, 1.46)
    ax.set_title(r"(a) Phase Transition $2/\sqrt{3} \to \sqrt{2}$ & Bipartite Persistence", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="lower right", frameon=True)

    # Panel (b): Tight additive gap sqrt(2n(n-1)) - s(M_n) <= 1/sqrt(2)
    ax2 = axes[1]
    gap_even = np.array([np.sqrt(2*n*(n-1)) - np.sqrt(2*n*n - 4*n + 4) for n in range(4, 41, 2)])
    gap_odd = np.array([np.sqrt(2*n*(n-1)) - np.sqrt(2*n*n - 4*n + 3) for n in range(5, 41, 2)])
    ax2.plot(range(4, 41, 2), gap_even, color="#2563eb", marker="o", ms=4.0, lw=1.8, label=r"Even $n = 2k$: $\sqrt{2n(n-1)} - \sqrt{2n^2 - 4n + 4}$")
    ax2.plot(range(5, 41, 2), gap_odd, color="#dc2626", marker="s", ms=4.0, lw=1.8, label=r"Odd $n = 2k+1$: $\sqrt{2n(n-1)} - \sqrt{2n^2 - 4n + 3}$")
    ax2.axhline(1.0 / np.sqrt(2.0), color="#111111", ls="--", lw=1.4, label=r"Asymptotic pinning limit $1/\sqrt{2} \approx 0.7071$")
    ax2.set_xlabel(r"Graph Order $n$")
    ax2.set_ylabel(r"Additive Gap to Frobenius Ceiling")
    ax2.set_ylim(0.40, 0.76)
    ax2.set_title(r"(b) Additive Constant Pinning Across $\mathbb{R}, \mathbb{C}, \mathbb{H}$", fontweight="bold", pad=8)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="lower right", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_phase_transition_and_bipartite_persistence.png")
    plt.close(fig)


def fig2_turan_blowup_exactness() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Turan-Frobenius ceiling sqrt(2(k-1)/k) across k = 2..7 with division-algebra exactness
    ax = axes[0]
    ks = np.arange(2, 8)
    ceils = np.sqrt(2.0 * (ks - 1.0) / ks)
    colors = ["#15803d", "#2563eb", "#7c3aed", "#7c3aed", "#dc2626", "#dc2626"]
    labels = [r"$\mathbb{R}$ exact", r"$\mathbb{C}$ exact", r"$\mathbb{H}$ exact", r"$\mathbb{H}$ exact", r"Obstructed", r"Obstructed"]
    bars = ax.bar(ks, ceils, width=0.58, color=colors, edgecolor="#1e293b", zorder=3)
    for b, v, lbl in zip(bars, ceils, labels):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.025, f"{v:.3f}\n({lbl})", ha="center", va="bottom", fontsize=7.3, fontweight="bold")
    ax.axhline(np.sqrt(2.0), color="#111111", ls="--", lw=1.3, label=r"Complete-graph limit $\sqrt{2} \approx 1.414$")
    ax.set_xticks(ks)
    ax.set_xticklabels([f"k={k}\nT({k}a,{k})" for k in ks])
    ax.set_ylabel(r"Normalized Turan--Frobenius Ceiling $\sqrt{2(k-1)/k}$")
    ax.set_ylim(0.85, 1.56)
    ax.set_title(r"(a) Exact Attainment Threshold $k \leq \dim_{\mathbb{R}}(\mathbb{F}) + 1$", fontweight="bold", pad=8)
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(loc="lower right", frameon=True)

    # Panel (b): Infinite-family blowup separation on T(4a, 4) (H exact vs C mu4 blowup)
    ax2 = axes[1]
    aa = np.arange(1, 11)
    h4 = 2.0 * np.sqrt(6.0) * aa
    c4_mu4 = 2.0 * (1.0 + np.sqrt(2.0)) * aa
    r4_m4 = 2.0 * np.sqrt(5.0) * aa
    u4 = 4.0 * aa
    ax2.plot(aa, h4, color="#7c3aed", marker="o", ms=4.5, lw=2.1, label=r"Exact $\mathbb{H}$ ($H_4 \otimes J_a$): $2\sqrt{6}\,a = \sqrt{3/2}\,n$")
    ax2.plot(aa, c4_mu4, color="#2563eb", marker="^", ms=4.3, lw=1.8, label=r"$\mu_4$ blowup ($A_{\mathrm{tour},4} \otimes J_a$): $2(1+\sqrt{2})a$")
    ax2.plot(aa, r4_m4, color="#dc2626", marker="s", ms=4.2, lw=1.8, label=r"Real blowup ($M_4 \otimes J_a$): $2\sqrt{5}\,a$")
    ax2.plot(aa, u4, color="#64748b", ls="--", lw=1.6, label=r"Unsigned $T(4a, 4)$: $4a = n$")
    ax2.set_xlabel(r"Part Size $a$ (Order $n = 4a$)")
    ax2.set_ylabel(r"Spectral Spread $s(H)$ on $T(4a, 4)$")
    ax2.set_title(r"(b) Blowup Spread Hierarchy on $T(4a, 4)$ ($s^{\mathbb{C}} < s^{\mathbb{H}}$)", fontweight="bold", pad=8)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_turan_blowup_exactness.png")
    plt.close(fig)


def fig3_exact_n4_and_n5_four_tier() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    tiers = ["Unsigned\n(u)", r"Real Signed" + "\n" + r"($\mathbb{R}$)", r"Complex" + "\n" + r"($\mathbb{C}$)", r"Quaternionic" + "\n" + r"($\mathbb{H}$)"]
    colors = ["#64748b", "#dc2626", "#2563eb", "#7c3aed"]
    x = np.arange(4)

    # Panel (a): n = 4 exact closed-form four-tier max spread across all 64 labeled graphs
    ax = axes[0]
    v4 = [np.sqrt(17.0), 2.0 * np.sqrt(5.0), 2.0 + 2.0 * np.sqrt(2.0), 2.0 * np.sqrt(6.0)]
    l4 = [r"$\sqrt{17} \approx 4.123$", r"$2\sqrt{5} \approx 4.472$", r"$2+2\sqrt{2} \approx 4.828$", r"$2\sqrt{6} \approx 4.899$"]
    bars = ax.bar(x, v4, width=0.56, color=colors, edgecolor="#1e293b", zorder=3)
    for b, lbl in zip(bars, l4):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.14, lbl, ha="center", va="bottom", fontsize=7.9, fontweight="bold")
    ax.axhline(2.0 * np.sqrt(6.0), color="#7c3aed", ls="--", lw=1.2, alpha=0.75, label=r"Frobenius ceiling $2\sqrt{6}$")
    ax.set_xticks(x)
    ax.set_xticklabels(tiers)
    ax.set_ylabel(r"Maximum Spread $s_{\max}^{\mathbb{F}}(4)$")
    ax.set_ylim(0, 5.85)
    ax.set_title(r"(a) Exact Four-Tier Max Spread at $n = 4$ (All 64 Graphs)", fontweight="bold", pad=8)
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(loc="lower right", frameon=True)

    # Panel (b): n = 5 strict four-tier max spread across all 1024 labeled graphs
    ax2 = axes[1]
    v5 = [2.0 * np.sqrt(7.0), np.sqrt(33.0), 2.0 * np.sqrt(5.0 + 2.0 * np.sqrt(5.0)), 2.0 * np.sqrt(10.0)]
    l5 = [r"$2\sqrt{7} \approx 5.292$", r"$\sqrt{33} \approx 5.745$", r"$\geq 6.155$ ($\mu_4$)", r"$2\sqrt{10} \approx 6.325$"]
    bars2 = ax2.bar(x, v5, width=0.56, color=colors, edgecolor="#1e293b", zorder=3)
    for b, lbl in zip(bars2, l5):
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.16, lbl, ha="center", va="bottom", fontsize=7.9, fontweight="bold")
    ax2.axhline(2.0 * np.sqrt(10.0), color="#7c3aed", ls="--", lw=1.2, alpha=0.75, label=r"Frobenius ceiling $2\sqrt{10}$")
    ax2.set_xticks(x)
    ax2.set_xticklabels(tiers)
    ax2.set_ylabel(r"Maximum Spread $s_{\max}^{\mathbb{F}}(5)$")
    ax2.set_ylim(0, 7.55)
    ax2.set_title(r"(b) Strict Four-Tier Max Spread at $n = 5$ (All 1024 Graphs)", fontweight="bold", pad=8)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    ax2.legend(loc="lower right", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_exact_n4_and_n5_four_tier.png")
    plt.close(fig)


def main() -> int:
    fig1_phase_transition_and_bipartite_persistence()
    fig2_turan_blowup_exactness()
    fig3_exact_n4_and_n5_four_tier()
    print("GENERATED 3 F65 FIGURES OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
