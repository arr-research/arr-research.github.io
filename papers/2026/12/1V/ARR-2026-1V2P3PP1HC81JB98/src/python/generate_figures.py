#!/usr/bin/env python3
"""Generate 3 publication-grade figures (300 DPI) for Frontier F51 (ARR-2026-1V2P3PP1HC81JB98)."""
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
    "font.size": 9.5,
    "axes.titlesize": 10.3,
    "axes.labelsize": 9.5,
    "legend.fontsize": 7.6,
    "xtick.labelsize": 8.6,
    "ytick.labelsize": 8.6,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(10.6, 5.0))
    ax.set_xlim(0, 10.6)
    ax.set_ylim(0, 5.0)
    ax.axis("off")

    top = mpatches.FancyBboxPatch(
        (0.16, 3.82), 10.28, 0.98,
        boxstyle="round,pad=0.06,rounding_size=0.12",
        facecolor="#0f172a", edgecolor="#334155", linewidth=1.6,
    )
    ax.add_patch(top)
    ax.text(5.30, 4.48,
            "Exact Signed, Hermitian, and Negative-Eigenvalue Bollobas-Nikiforov Laws",
            ha="center", va="center", fontsize=10.6, fontweight="bold", color="white")
    ax.text(5.30, 4.08,
            r"Perfect Graphs ($\chi = \omega$) Obey BN (Ando-Lin + Stability)   |   "
            r"Every Odd Antihole $\overline{C_{2r+1}}$ ($r \geq 2$) Breaks BN   |   "
            r"Exact $C_5$ Constant $\frac{3+\sqrt{5}}{5}$",
            ha="center", va="center", fontsize=8.0, color="#cbd5e1")

    pillars = [
        (0.16, "#fef2f2", "#dc2626", "#991b1b",
         "Thm 1.1: Odd-Antihole Breakdown",
         [
             r"Every $K_{r+1}$-free $\overline{C_{2r+1}}$ ($r \geq 2$):",
             r"  Bezout step $4 d_0 \equiv \pm 1\ (\mathrm{mod}\ 2r+1)$",
             r"  $A_{uv} = \cos(2\pi(u-v)/(2r+1))$, $n_+(A)=2$",
             r"Exact ratio $\beta_{\mathrm{odd}}(r) > \frac{2(r-1)}{r}$:",
             r"  $\frac{2}{2r+1}(2r-3+2\cos\frac{\pi}{2r+1})$",
             r"At $r=2$: unweighted $-A(C_5) \to \frac{3+\sqrt{5}}{5} > 1$!",
         ]),
        (3.64, "#f0fdf4", "#15803d", "#14532d",
         "Thm 1.2: Light-Cone & Perfect Graphs",
         [
             r"Rank-$k$ PSD Cauchy-Schwarz reduction:",
             r"  $k=2 \Rightarrow$ Bloch sphere $\Phi(G; w, q)$",
             r"All $k \geq 1$, all $A \in \mathrm{Herm}(G)$:",
             r"  $\sum_{i=1}^k (\lambda_i^+)^2 \leq \frac{2(\chi-1)}{\chi}\cdot\frac{\|A\|_F^2}{2}$",
             r"All perfect / $\chi = \omega$ graphs:",
             r"  Weighted Hermitian BN holds $\forall k \geq 1$!",
         ]),
        (7.12, "#eff6ff", "#1d4ed8", "#1e3a8a",
         "Thms 1.3 & 1.4: C5 Quintic & Audit",
         [
             r"Exact weighted Hermitian $C_5$ law:",
             r"  $(\lambda_1^+)^2 + (\lambda_2^+)^2 \leq \frac{3+\sqrt{5}}{5}\cdot\frac{\|A\|_F^2}{2}$",
             r"Newton identity $c = ps(T-5) \leq 2$ + $\mathbb{Z}[\sqrt{5}]$",
             r"All triangle-free ($\forall \chi, \forall k \geq 1$):",
             r"  $\sum_{i=1}^k (\lambda_i^+)^2 \leq \frac{2k^{1/3}}{k^{1/3}+1}\cdot\frac{\|A\|_F^2}{2}$",
             r"Exact Sturm audit: $139{,}726$ TF + $6{,}533$ signed",
         ]),
    ]

    for x0, fc, ec, tc, title, lines in pillars:
        box = mpatches.FancyBboxPatch(
            (x0, 0.98), 3.32, 2.46,
            boxstyle="round,pad=0.06,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.35,
        )
        ax.add_patch(box)
        ax.text(x0 + 1.66, 3.24, title, ha="center", va="center",
                fontsize=8.7, fontweight="bold", color=tc)
        for idx, line in enumerate(lines):
            ax.text(x0 + 0.10, 2.86 - idx * 0.32, line, ha="left", va="center",
                    fontsize=7.3, color="#1e293b")
        ax.annotate(
            "", xy=(x0 + 1.66, 3.48), xytext=(x0 + 1.66, 3.78),
            arrowprops=dict(arrowstyle="-|>", color=ec, lw=1.4),
        )

    bot = mpatches.FancyBboxPatch(
        (0.16, 0.14), 10.28, 0.62,
        boxstyle="round,pad=0.05,rounding_size=0.08",
        facecolor="#f8fafc", edgecolor="#475569", linewidth=1.2,
    )
    ax.add_patch(bot)
    ax.text(5.30, 0.45,
            r"Dual Verification: Lean 4.36.0 Constructive Core (11 theorems, 0 Classical.choice, 0 sorry)  +  Zero-Float Faddeev-LeVerrier & Sturm Suite (146,259 exact audits)",
            ha="center", va="center", fontsize=7.25, fontweight="bold", color="#334155")

    fig.tight_layout(pad=0.2)
    fig.savefig(FIG_DIR / "fig1_signed_bn_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): Odd-antihole breakdown beta_odd(r) vs unsigned BN 2(r-1)/r and chromatic bound 2r/(r+1)
    rs = np.arange(2, 13)
    bn = 2.0 * (rs - 1.0) / rs
    chi_ub = 2.0 * rs / (rs + 1.0)
    beta_odd = (2.0 / (2 * rs + 1.0)) * (2 * rs - 3.0 + 2.0 * np.cos(np.pi / (2 * rs + 1.0)))

    ax1.plot(rs, chi_ub, color="#64748b", ls=":", lw=1.7, marker="^", ms=4.0,
             label=r"Chromatic ceiling $\frac{2r}{r+1}$ ($\chi = r+1$, Thm 1.2)")
    ax1.plot(rs, beta_odd, color="#dc2626", lw=2.1, marker="o", ms=5.0,
             label=r"Odd antihole $\overline{C_{2r+1}}$: $\beta_{\mathrm{odd}}(r)$ (Thm 1.1)")
    ax1.plot(rs, bn, color="#1d4ed8", ls="--", lw=1.8, marker="s", ms=4.0,
             label=r"Classical / perfect-graph BN $\frac{2(r-1)}{r}$")
    ax1.fill_between(rs, bn, beta_odd, color="#fecaca", alpha=0.55,
                     label=r"Strict BN violation $\beta_{\mathrm{odd}}(r) > \frac{2(r-1)}{r}$")

    ax1.annotate(r"$C_5^-$: $\frac{3+\sqrt{5}}{5}$" "\n" r"($+0.0472$)",
                 xy=(2, beta_odd[0]), xytext=(3.1, 1.04),
                 arrowprops=dict(arrowstyle="->", color="#991b1b", lw=1.1),
                 fontsize=7.6, color="#991b1b", fontweight="bold")
    ax1.annotate(r"$\overline{C_7}$: $1.3720$" "\n" r"($+0.0386$)",
                 xy=(3, beta_odd[1]), xytext=(4.4, 1.32),
                 arrowprops=dict(arrowstyle="->", color="#991b1b", lw=1.1),
                 fontsize=7.6, color="#991b1b")

    ax1.set_xlim(1.7, 12.3)
    ax1.set_ylim(0.95, 1.92)
    ax1.set_xticks(rs)
    ax1.set_xlabel(r"Clique number $r = \omega(\overline{C_{2r+1}})$")
    ax1.set_ylabel(r"Ratio $((\lambda_1^+)^2 + (\lambda_2^+)^2) \,/\, (\frac{1}{2}\|A\|_F^2)$")
    ax1.set_title(r"(a) Universal Odd-Antihole Breakdown Across All $r \geq 2$")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=7.0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): C_5 real-rooted quintic landscape (m2, c) showing dT/dc > 0, dT/dm2 < 0, unique corner (5, 2)
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    ys = np.linspace(0.0, 1.0 / phi, 200)
    m2_lo = 15.0 * ys**2 - 5.0 * ys**4
    c_lo = 10.0 * ys**3 - 4.0 * ys**5

    xs = np.linspace(math.sqrt(2.5), phi, 200)
    m2_hi = 15.0 * xs**2 - 5.0 * xs**4
    c_hi = 4.0 * xs**5 - 10.0 * xs**3

    # Build dense contour grid of T = l1^2 + l2^2 inside real-rooted region
    m2_grid = np.linspace(0.0, 6.3, 180)
    c_grid = np.linspace(0.0, 2.0, 120)
    Z = np.full((len(c_grid), len(m2_grid)), np.nan)
    for ic, cv in enumerate(c_grid):
        for im, mv in enumerate(m2_grid):
            rts = np.roots([1.0, 0.0, -5.0, 0.0, mv, cv])
            if np.max(np.abs(np.imag(rts))) < 1e-6:
                rr = np.sort(np.real(rts))[::-1]
                Z[ic, im] = max(rr[0], 0.0)**2 + max(rr[1], 0.0)**2

    cf = ax2.contourf(m2_grid, c_grid, Z, levels=np.linspace(5.0, 5.24, 15), cmap="YlOrRd", alpha=0.88)
    cb = fig.colorbar(cf, ax=ax2, pad=0.02, shrink=0.92)
    cb.set_label(r"$T = \lambda_1^2 + \lambda_2^2$ (norm. $\frac{1}{2}\|A\|_F^2 = 5$)", fontsize=8.0)

    ax2.plot(m2_lo, c_lo, color="#1d4ed8", lw=2.0, label=r"Lower boundary $\mu_2=\mu_3=y$")
    ax2.plot(m2_hi, c_hi, color="#15803d", lw=2.0, ls="--", label=r"Upper boundary $\lambda_1=\lambda_2=x$")
    ax2.scatter([5.0], [2.0], color="#0f172a", marker="*", s=130, zorder=8,
                label=r"Unique max $(m_2, c)=(5,2)$: $T = 3+\sqrt{5}$")
    ax2.annotate(r"$\partial T/\partial c > 0$" "\n" r"$\partial T/\partial m_2 < 0$",
                 xy=(4.0, 1.0), xytext=(2.1, 1.32),
                 arrowprops=dict(arrowstyle="->", color="#0f172a", lw=1.2),
                 fontsize=7.7, fontweight="bold", color="#0f172a")

    ax2.set_xlim(0.0, 6.35)
    ax2.set_ylim(0.0, 2.15)
    ax2.set_xlabel(r"Matching invariant $m_2$")
    ax2.set_ylabel(r"Holonomy constant $c = -2\cos\psi \prod r_k$")
    ax2.set_title(r"(b) Exact $C_5$ Real-Rooted Quintic Region (Thm 1.3(a))")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="lower left", frameon=True, framealpha=0.94, fontsize=6.9)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=1.8)
    fig.savefig(FIG_DIR / "fig2_odd_antihole_and_c5_quintic.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.25))

    # Panel (a): Cubic-trace k-eigenvalue law 2*k^(1/3)/(k^(1/3)+1) vs classic triangle-free SRGs & C5^-
    ks = np.arange(1, 23)
    ub_cubic = 2.0 * (ks ** (1.0 / 3.0)) / ((ks ** (1.0 / 3.0)) + 1.0)
    ax1.plot(ks, ub_cubic, color="#1d4ed8", lw=2.1, marker="o", ms=3.8,
             label=r"Universal triangle-free ceiling $\frac{2k^{1/3}}{k^{1/3}+1}$ (Thm 1.3(b))")
    ax1.axhline(2.0, color="#64748b", ls=":", lw=1.4, label=r"Trace ceiling $2$ ($\sum \lambda_i^2 = 2m$)")
    ax1.axhline((3.0 + math.sqrt(5.0)) / 5.0, color="#dc2626", ls="--", lw=1.6,
                label=r"$C_5^-$ exact $k=2$ value $\frac{3+\sqrt{5}}{5} \approx 1.0472$")

    # Plot classic SRG exact points (k = n_+ for s^+/m) and k=1,2!
    pts = [
        (1, 1.0, r"$K_{a,b}$ ($k=1$)", (2.2, 0.91), "#15803d"),
        (2, (3.0 + math.sqrt(5.0)) / 5.0, r"$C_5^-$ ($k=2$)", (1.6, 1.24), "#dc2626"),
        (4, 16.0 / 15.0, r"$-\mathrm{Pet}$ ($k=4$)", (5.4, 0.94), "#7e22ce"),
        (5, 9.0 / 8.0, r"$-\mathrm{Clebsch}$ ($k=5$)", (6.8, 1.13), "#ea580c"),
        (21, 27.0 / 25.0, r"$-\mathrm{HoSi}$ ($k=21$)", (14.6, 0.96), "#0f766e"),
        (22, 32.0 / 25.0, r"$-\mathrm{HiSi}$ ($k=22$)", (14.5, 1.30), "#b45309"),
    ]
    for kx, yv, lbl, xy_txt, col in pts:
        ax1.scatter([kx], [yv], color=col, s=55, zorder=7)
        ax1.annotate(lbl, xy=(kx, yv), xytext=xy_txt,
                     arrowprops=dict(arrowstyle="->", color=col, lw=0.9),
                     fontsize=7.2, color=col, fontweight="bold")

    ax1.set_xlim(0.5, 23.0)
    ax1.set_ylim(0.85, 2.08)
    ax1.set_xlabel(r"Number of positive eigenvalues $k$")
    ax1.set_ylabel(r"Ratio $\sum_{i=1}^k (\lambda_i^+)^2 \,/\, (\frac{1}{2}\|A\|_F^2)$")
    ax1.set_title(r"(a) Universal Cubic-Trace $k$-Eigenvalue Law (Triangle-Free)")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.8)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Exhaustive zero-float Sturm audit across all 139,726 triangle-free graphs (n=3..7)
    per = summary["suite1_triangle_free_neg_bn_n3_to_n7"]["per_order"]
    orders = [3, 4, 5, 6, 7]
    c5_val = (3.0 + math.sqrt(5.0)) / 5.0
    non_c5 = []
    max_all = []
    for n in orders:
        num, den = map(int, per[str(n)]["non_c5_strict_upper_bound_ratio"].split("/"))
        val = num / den
        non_c5.append(val)
        max_all.append(c5_val if n >= 5 else val)

    x = np.arange(len(orders))
    w = 0.34
    ax2.bar(x - w / 2, non_c5, width=w, color="#2563eb", edgecolor="#1e3a8a",
            label=r"Strict Sturm UB on all non-$C_5$ graphs")
    ax2.bar(x + w / 2, max_all, width=w, color="#dc2626", edgecolor="#7f1d1d",
            label=r"Global max ($C_5$ for $n \geq 5$)")
    ax2.axhline(c5_val, color="#991b1b", ls="--", lw=1.6, label=r"Exact $C_5$ constant $\frac{3+\sqrt{5}}{5} \approx 1.0472$")
    ax2.axhline(1.0, color="#15803d", ls=":", lw=1.5, label=r"Unsigned Lin-Ning-Wu bound $1$")

    ax2.set_xticks(x)
    ax2.set_xticklabels([
        "$n=3$\n(7 graphs)",
        "$n=4$\n(41 graphs)",
        "$n=5$\n(388 graphs;\n12 $C_5$)",
        "$n=6$\n(5,789 graphs;\n72 $C_5$)",
        "$n=7$\n(133,501 graphs;\n252 $C_5$)",
    ], fontsize=7.3)
    ax2.set_ylim(0.95, 1.075)
    ax2.set_ylabel(r"Negative BN ratio $(\lambda_n^2 + \lambda_{n-1}^2) / m$")
    ax2.set_title(r"(b) Exact Zero-Float Sturm Audit ($139{,}726$ TF Graphs, $n=3..7$)")
    ax2.grid(True, axis="y", alpha=0.22)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.9)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig3_cubic_trace_and_sturm_audit.png", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    summary = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    make_fig1()
    make_fig2()
    make_fig3(summary)
    print("GENERATED 3 F51 FIGURES OK:", sorted(p.name for p in FIG_DIR.glob("*.png")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
