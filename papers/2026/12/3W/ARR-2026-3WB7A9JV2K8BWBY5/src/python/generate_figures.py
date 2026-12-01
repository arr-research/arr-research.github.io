#!/usr/bin/env python3
"""Generate 3 publication-grade figures (300 DPI) for Frontier F52 (ARR-2026-3WB7A9JV2K8BWBY5)."""
from __future__ import annotations

import json
import math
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
    "font.size": 9.4,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.4,
    "legend.fontsize": 7.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def E_r(r: int, k: float) -> float:
    k_star = 1.0 + 2.0 * r * (r + 1.0) / ((r - 1.0) ** 2)
    if k <= k_star:
        return 0.5 * k * (k - 1.0) + (r * (r + 1.0) / (2.0 * (r - 1.0))) * k
    a = math.sqrt((r + 1.0) * k / 4.0)
    b = math.sqrt(0.5 * k * (k - 1.0) + (r + 1.0) * k / 4.0)
    return ((r + 1.0) / (2.0 * r)) * ((a + b) ** 2)


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(10.8, 5.0))
    ax.set_xlim(0, 10.8)
    ax.set_ylim(0, 5.0)
    ax.axis("off")

    top = mpatches.FancyBboxPatch(
        (0.16, 3.82), 10.48, 0.98,
        boxstyle="round,pad=0.06,rounding_size=0.12",
        facecolor="#0f172a", edgecolor="#334155", linewidth=1.6,
    )
    ax.add_patch(top)
    ax.text(5.40, 4.48,
            "Vertex-Count-Free Simplicial and Hermitian Brouwer Inequalities",
            ha="center", va="center", fontsize=10.8, fontweight="bold", color="white")
    ax.text(5.40, 4.08,
            r"Eliminating $f_{r-2}(K)$ for All $r \geq 2$   |   "
            r"Exact Thresholds $k_*(r) = 1 + \frac{2r(r+1)}{(r-1)^2}$   |   "
            r"Pinned $r=2$ Corridor $[\frac{1}{4}, \frac{3}{8}]$",
            ha="center", va="center", fontsize=8.4, color="#cbd5e1")

    pillars = [
        (0.16, "#eff6ff", "#2563eb", "#1e3a8a",
         "Theorem 1.1\nMaster Vertex-Free Law",
         [
             r"$\sum_{i=1}^k d_{(i)} \leq f_r + \binom{k}{2}$",
             r"$\|A_{r-1}^{\mathrm{up}}(K,\phi)\|_F^2 = r(r+1)f_r$",
             r"Invariance for ALL $\phi \in \mathbb{T}$",
             r"$S_k \leq \min((r+1)f_r,$",
             r"  $f_r + \binom{k}{2} + \sqrt{r(r+1)f_r k})$",
             r"Exact $k=1$: $\lambda_1 \leq f_r + r$",
         ]),
        (2.81, "#f0fdf4", "#16a34a", "#14532d",
         "Theorem 1.2\nZero-$f_{r-2}$ Elimination",
         [
             r"ALL $r \geq 2$, ALL $K$, ALL $\phi$:",
             r"$S_k \leq \frac{r+1}{2}f_r + E_r(k)$",
             r"$k \leq k_*(r)$: $\binom{k}{2} + \frac{r(r+1)}{2(r-1)}k$",
             r"$k > k_*(r)$: crossing root $y_*$",
             r"$E_r(k) \sim \frac{r+1}{4r} k^2$",
             r"Cuts ZSF by $\Theta(f_{r-2}(K))$",
         ]),
        (5.46, "#fefce8", "#ca8a04", "#713f12",
         "Theorem 1.3\nDual Cones & Corridor",
         [
             r"$M_r(\Delta_{s-1}*H) = sI + M_{r-s}(H)$",
             r"Cone $v_0 * K_{k+1}$ ($r=2$):",
             r"Excess $= \frac{1}{4}k^2 + \frac{5}{4}k$",
             r"Pins $c_2 \in [\frac{1}{4}, \frac{3}{8}]$",
             r"Cones $v_0 * \Delta_{m-1}^{(r-1)}$ ($r \geq 2$):",
             r"$\Theta_r(k^{1+1/(r-1)})$ beats $\Delta_{n-1}^{(r)}$",
         ]),
        (8.11, "#fdf2f8", "#db2777", "#831843",
         "Theorem 1.4\nLean 4 & Zero-Float Audit",
         [
             r"Lean 4.36.0: 13 thms (278 L)",
             r"0 Classical.choice, 0 sorry",
             r"All 1,023 $n=5$ 2-complexes",
             r"8,960 $(K,k)$ pairs via Sturm",
             r"$\mathbb{Z}[i]$ Hermitian flux audit",
             r"AST: 0 floats, 0 '/' ops",
         ]),
    ]

    for x0, fc, ec, tc, title, lines in pillars:
        box = mpatches.FancyBboxPatch(
            (x0, 0.72), 2.52, 2.86,
            boxstyle="round,pad=0.05,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.4,
        )
        ax.add_patch(box)
        ax.text(x0 + 1.26, 3.24, title, ha="center", va="center",
                fontsize=8.5, fontweight="bold", color=tc)
        ax.plot([x0 + 0.14, x0 + 2.38], [2.90, 2.90], color=ec, lw=0.9, alpha=0.55)
        y = 2.66
        for ln in lines:
            ax.text(x0 + 0.14, y, ln, ha="left", va="center", fontsize=7.45, color="#1e293b")
            y -= 0.345

    bot = mpatches.FancyBboxPatch(
        (0.16, 0.12), 10.48, 0.44,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        facecolor="#f8fafc", edgecolor="#94a3b8", linewidth=1.1,
    )
    ax.add_patch(bot)
    ax.text(5.40, 0.34,
            r"Gains vs. Zhang-Song-Fan (arXiv:2607.20910):  "
            r"$v_0 * K_{100}$ ($r=2$): $53.7\times$ univ. / $61.1\times$ direct   |   "
            r"$\Delta_{19}^{(3)}$ ($r=3$): $86.9\times$ univ. / $3{,}071.7\times$ direct",
            ha="center", va="center", fontsize=7.0, color="#334155")

    fig.savefig(FIG_DIR / "fig1_simplicial_brouwer_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3))

    # Panel (a): Normalized excess E_r(k) / k^2 vs k and pinned r=2 corridor [1/4, 3/8]
    ks = np.arange(2, 161, dtype=float)
    for r, col, ls, k_star, asym in [
        (2, "#2563eb", "-", 13.0, 3.0 / 8.0),
        (3, "#16a34a", "--", 7.0, 1.0 / 3.0),
        (4, "#9333ea", "-.", 49.0 / 9.0, 5.0 / 16.0),
    ]:
        vals = np.array([E_r(r, k) / (k * k) for k in ks])
        ax1.plot(ks, vals, color=col, ls=ls, lw=2.0,
                 label=rf"$E_{r}(k)/k^2$ (limit $\frac{{{r+1}}}{{{4*r}}}={asym:.4f}$)")
        ax1.scatter([k_star], [E_r(r, k_star) / (k_star * k_star)],
                    color=col, s=34, zorder=5, edgecolor="white", linewidth=0.7)

    # Exact cone v_0 * K_{k+1} lower bound for r=2: (1/4) + 5/(4k)
    cone_r2 = 0.25 + 1.25 / ks
    ax1.plot(ks, cone_r2, color="#dc2626", lw=2.0, ls=":",
             label=r"Cone $v_0 * K_{k+1}$ ($r=2$): $\frac{1}{4} + \frac{5}{4k}$")
    ax1.axhspan(0.25, 0.375, color="#fef3c7", alpha=0.55, zorder=0,
                label=r"Pinned $r=2$ corridor $[\frac{1}{4}, \frac{3}{8}]$")
    ax1.axhline(0.375, color="#1d4ed8", lw=1.0, ls="--", alpha=0.6)
    ax1.axhline(0.25, color="#b91c1c", lw=1.0, ls="--", alpha=0.6)

    ax1.annotate(r"$k_*(2)=13$", xy=(13, E_r(2, 13) / 169.0), xytext=(28, 0.86),
                 fontsize=7.7, color="#1e3a8a",
                 arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.0))
    ax1.annotate(r"$k_*(3)=7$", xy=(7, E_r(3, 7) / 49.0), xytext=(28, 0.72),
                 fontsize=7.7, color="#14532d",
                 arrowprops=dict(arrowstyle="->", color="#16a34a", lw=1.0))

    ax1.set_xlim(2, 160)
    ax1.set_ylim(0.20, 1.12)
    ax1.set_xlabel(r"Partial-sum index $k$")
    ax1.set_ylabel(r"Normalized excess $E_r(k) / k^2$")
    ax1.set_title(r"(a) Exact Threshold Crossing & $r=2$ Corridor $[\frac{1}{4}, \frac{3}{8}]$")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=6.9)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Log-scale excess comparison on cones v_0 * K_m (r=2, k = m-1) vs ZSF
    ms = np.arange(8, 102, 2, dtype=float)
    ks_c = ms - 1.0
    f0s = ms + 1.0
    f2s = ms * (ms - 1.0) / 2.0
    zsf = (f0s / 2.0) * (ks_c * (ks_c + 1.0) / 2.0)
    univ = np.array([E_r(2, k) for k in ks_c])
    direct = np.minimum(1.5 * f2s, 0.5 * ks_c * (ks_c - 1.0) - 0.5 * f2s + np.sqrt(6.0 * f2s * ks_c))
    exact_cone = 0.25 * ks_c * ks_c + 1.25 * ks_c

    ax2.semilogy(ms, zsf, color="#64748b", lw=2.0, ls="--",
                 label=r"Zhang-Song-Fan: $\frac{f_0}{2}\binom{k+1}{2} = \Theta(k^3)$")
    ax2.semilogy(ms, univ, color="#2563eb", lw=2.1,
                 label=r"Our universal $E_2(k) = \Theta(k^2)$")
    ax2.semilogy(ms, direct, color="#0d9488", lw=1.9, ls="-.",
                 label=r"Our direct Master bound (Thm 1.1)")
    ax2.semilogy(ms, exact_cone, color="#dc2626", lw=2.0, ls=":",
                 label=r"Exact cone excess $\frac{1}{4}k^2 + \frac{5}{4}k$")

    # Annotate factor at m = 100
    ax2.annotate(r"$53.7\times$ tighter" "\n" r"(universal)",
                 xy=(100, univ[-1]), xytext=(60, 2.2e4),
                 fontsize=7.6, color="#1e3a8a", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.1))
    ax2.annotate(r"$61.1\times$ direct",
                 xy=(100, direct[-1]), xytext=(69, 460),
                 fontsize=7.6, color="#115e59", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#0d9488", lw=1.1))

    ax2.set_xlim(8, 104)
    ax2.set_ylim(20, 4.5e5)
    ax2.set_xlabel(r"Base clique size $m$ in cone $v_0 * K_m$ ($k = m - 1$, $f_0 = m + 1$)")
    ax2.set_ylabel(r"Excess over $\frac{3}{2} f_2(K)$ (log scale)")
    ax2.set_title(r"(b) Eliminating $f_0$ on Cones $v_0 * K_m$ ($r=2$)")
    ax2.grid(True, which="both", alpha=0.20)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=6.9)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.1)
    fig.savefig(FIG_DIR / "fig2_threshold_corridor_and_zsf_gains.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3))

    # Panel (a): Exhaustive n=5 Sturm audit across all 1,023 nonempty 2-complexes
    per_k = summary["suite1_all_n5_2complexes"]["per_k_max_excess"]
    ks = [int(k) for k in sorted(per_k.keys(), key=int)]
    exact_max = []
    amgm_b = []
    zsf_b = []
    for k in ks:
        row = per_k[str(k)]
        n1, d1 = map(int, row["max_excess_ub"].split("/"))
        n2, d2 = map(int, row["amgm_excess_bound"].split("/"))
        n3, d3 = map(int, row["zsf_excess_at_maximizer"].split("/"))
        exact_max.append(n1 / d1)
        amgm_b.append(n2 / d2)
        zsf_b.append(n3 / d3)

    ax1.plot(ks, zsf_b, "s--", color="#64748b", lw=1.8, ms=4.8,
             label=r"Zhang-Song-Fan $\frac{f_0}{2}\binom{k+1}{2}$ at maximizer")
    ax1.plot(ks, amgm_b, "o-", color="#2563eb", lw=2.0, ms=5.0,
             label=r"Our vertex-free $E_2(k) = \binom{k}{2} + 3k$")
    ax1.plot(ks, exact_max, "^-", color="#dc2626", lw=2.1, ms=5.5,
             label=r"Exact max excess over all $1{,}023$ $n=5$ complexes")
    ax1.fill_between(ks, exact_max, amgm_b, color="#dbeafe", alpha=0.45)

    ax1.set_xticks(ks)
    ax1.set_ylim(0, 148)
    ax1.set_xlabel(r"Partial-sum index $k$")
    ax1.set_ylabel(r"Excess $\sum_{i=1}^k \lambda_{1,i} - \frac{3}{2} f_2$")
    ax1.set_title(r"(a) Zero-Float Sturm Audit: All $1{,}023$ $2$-Complexes ($n=5$)")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Higher-dimensional scaling log-log: E_r(k) vs generalized cones vs Delta_{n-1}^{(r)}
    k_grid = np.logspace(1.0, 3.8, 120)
    ax2.loglog(k_grid, [E_r(2, k) for k in k_grid], color="#2563eb", lw=2.1,
               label=r"Universal $E_2(k) \sim \frac{3}{8}k^2$")
    ax2.loglog(k_grid, [E_r(3, k) for k in k_grid], color="#16a34a", lw=1.9, ls="--",
               label=r"Universal $E_3(k) \sim \frac{1}{3}k^2$")

    # Cone v0 * K_{k+1} (r=2): k^2/4 + 5k/4
    ax2.loglog(k_grid, 0.25 * k_grid ** 2 + 1.25 * k_grid, color="#dc2626", lw=2.0, ls=":",
               label=r"$v_0 * K_{k+1}$ ($r=2$): $\Theta(k^2)$")

    # Generalized cone v0 * Delta_{m-1}^{(2)} (r=3): k = C(m-1,2), exc = (m+3)(m-1)(m-2)/6
    ms3 = np.arange(6, 120)
    k_c3 = (ms3 - 1) * (ms3 - 2) / 2.0
    exc_c3 = (ms3 + 3) * (ms3 - 1) * (ms3 - 2) / 6.0
    ax2.loglog(k_c3, exc_c3, color="#ea580c", lw=2.0, ls="-.",
               label=r"$v_0 * \Delta_{m-1}^{(2)}$ ($r=3$): $\Theta(k^{3/2})$")

    # Complete skeleton Delta_{n-1}^{(3)} (r=3): k = C(n-1,3), exc = 2 * C(n,4) = (n/2)*k
    ns3 = np.arange(7, 36)
    k_s3 = (ns3 - 1) * (ns3 - 2) * (ns3 - 3) / 6.0
    exc_s3 = 0.5 * ns3 * k_s3
    ax2.loglog(k_s3, exc_s3, color="#7c3aed", lw=1.8, marker="o", ms=3.2, markevery=4,
               label=r"$\Delta_{n-1}^{(3)}$ ($r=3$): $\Theta(k^{4/3})$")

    ax2.set_xlim(10, 6500)
    ax2.set_ylim(15, 2.5e7)
    ax2.set_xlabel(r"Partial-sum index $k$ (log scale)")
    ax2.set_ylabel(r"Excess over $\frac{r+1}{2} f_r$ (log scale)")
    ax2.set_title(r"(b) Dimension Phase Transition: $k^2$ vs. $k^{1+1/(r-1)}$ vs. $k^{1+1/r}$")
    ax2.grid(True, which="both", alpha=0.20)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.8)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.1)
    fig.savefig(FIG_DIR / "fig3_n5_sturm_audit_and_dimension_scaling.png", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    summary = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    make_fig1()
    make_fig2()
    make_fig3(summary)
    print("GENERATED 3 F52 FIGURES OK:", sorted(p.name for p in FIG_DIR.glob("*.png")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
