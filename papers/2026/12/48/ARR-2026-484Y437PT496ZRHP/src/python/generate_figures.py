#!/usr/bin/env python3
"""Generate 3 publication-grade figures (300 DPI) for Frontier F54 (ARR-2026-484Y437PT496ZRHP)."""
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
    "font.size": 9.3,
    "axes.titlesize": 10.1,
    "axes.labelsize": 9.3,
    "legend.fontsize": 7.2,
    "xtick.labelsize": 8.4,
    "ytick.labelsize": 8.4,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def C_F(beta: float, k: np.ndarray) -> np.ndarray:
    return 1.0 + (k - 1.0) / (1.0 + np.sqrt(k + 2.0 / beta))


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(10.8, 5.05))
    ax.set_xlim(0, 10.8)
    ax.set_ylim(0, 5.05)
    ax.axis("off")

    top = mpatches.FancyBboxPatch(
        (0.16, 3.86), 10.48, 0.98,
        boxstyle="round,pad=0.06,rounding_size=0.12",
        facecolor="#0f172a", edgecolor="#334155", linewidth=1.6,
    )
    ax.add_patch(top)
    ax.text(5.40, 4.52,
            r"Universal Higher-$k$ Ky Fan and Hong Eigenvalue Laws over $\mathbb{R}, \mathbb{C}, \mathbb{H}$",
            ha="center", va="center", fontsize=10.6, fontweight="bold", color="white")
    ax.text(5.40, 4.11,
            r"Unified Formula $C_{\mathbb{F}}(k) = 1 + \frac{k-1}{1 + \sqrt{k + 2/\beta}}$   |   "
            r"8-Line Projective 2-Design Proof   |   "
            r"Gerzon ETF & Zauner SIC-POVM Rigidity",
            ha="center", va="center", fontsize=8.0, color="#cbd5e1")

    pillars = [
        (0.16, "#eff6ff", "#2563eb", "#1e3a8a",
         "Theorem 1.1\nProjective 2-Design Stability",
         [
             r"Quartic majorant $Q_{\mathbb{F},k}(u^2) \geq u$:",
             r"  double root $s_0 = \frac{\beta}{\beta k + 2}$, hit $1$",
             r"2-line Bessel bound: $\|M_1\|_F^2 \leq n$",
             r"3-line isotropic tensor CS:",
             r"  $T_{\mathbb{R}}, T_{\mathbb{C}}, T_{\mathbb{H}} \Rightarrow \|M_2\|_F^2 \geq \frac{\beta+2}{k(\beta k+2)} S_0^2$",
             r"Exact 4-term defect $\Rightarrow C_{\mathbb{F}}(k)$",
         ]),
        (2.81, "#f0fdf4", "#16a34a", "#14532d",
         "Theorem 1.2\nKy Fan & Hong Rigidity",
         [
             r"$S_k(A) \leq C_{\mathbb{F}}(k)\,n - k$, $\lambda_k \leq \frac{C_{\mathbb{F}}(k)}{k}n - 1$",
             r"iff $D_{\mathbb{F}}(k) \mid n$, monomial ETF blow-up",
             r"Real $k=3$: $\frac{1+\sqrt{5}}{2}n-3$ (iff $C_6$)",
             r"Complex $k=3$: $\frac{5}{3}n-3$ (iff SIC)",
             r"Real $k=7$: $\frac{5}{2}n-7$ ($T(8)$ Seidel)",
             r"Strict non-attainment: $k \in \{4,5,6,\dots\}$",
         ]),
        (5.46, "#fefce8", "#ca8a04", "#713f12",
         "Theorem 1.3\nAll-$k$ Quantum Separation",
         [
             r"One-line monotonicity in $\beta \in \{1,2,4\}$:",
             r"  $C_{\mathbb{R}}(k) < C_{\mathbb{C}}(k) < C_{\mathbb{H}}(k) < \sqrt{k}$",
             r"4-tier Hong separation $\forall k \geq 2$:",
             r"  $[0,1] < \mathbb{R} < \mathbb{C} < \mathbb{H} < \frac{1}{\sqrt{k}}$",
             r"Unconditional $\sup_{\mathbb{C}} > \sup_{\mathbb{R}}$ at $k=3$",
             r"  Hesse $\frac{5}{3} > \frac{1+\sqrt{5}}{2}$ (all $n$!)",
         ]),
        (8.11, "#fdf2f8", "#db2777", "#831843",
         "Theorem 1.4\nLean 4 & Zero-Float Audit",
         [
             r"Lean 4.36.0: 9 thms (542 L)",
             r"0 Classical.choice, 0 sorry",
             r"All 33,856 signed $K_n^\pm$ ($n=4..6$)",
             r"Exact $k=3, n=6$: $12 = \frac{6!}{|A_5|}$ $C_6$",
             r"Exact $T(8)$ $A_{28}$, $\mathbb{Z}[\omega]$ Hesse",
             r"AST: 0 floats, 0 '/' ops",
         ]),
    ]

    for x0, fc, ec, tc, title, lines in pillars:
        box = mpatches.FancyBboxPatch(
            (x0, 0.72), 2.52, 2.90,
            boxstyle="round,pad=0.05,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.4,
        )
        ax.add_patch(box)
        ax.text(x0 + 1.26, 3.27, title, ha="center", va="center",
                fontsize=8.2, fontweight="bold", color=tc)
        ax.plot([x0 + 0.14, x0 + 2.38], [2.93, 2.93], color=ec, lw=0.9, alpha=0.55)
        y = 2.68
        for ln in lines:
            ax.text(x0 + 0.11, y, ln, ha="left", va="center", fontsize=7.05, color="#1e293b")
            y -= 0.345

    bot = mpatches.FancyBboxPatch(
        (0.16, 0.12), 10.48, 0.44,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        facecolor="#f8fafc", edgecolor="#94a3b8", linewidth=1.1,
    )
    ax.add_patch(bot)
    ax.text(5.40, 0.34,
            "Unifies & extends König–Tomczak-Jaegermann (1994) and Sivashankar–Tang–Wakhare (2026) to all "
            r"$k \geq 2$ over $\mathbb{R}, \mathbb{C}, \mathbb{H}$",
            ha="center", va="center", fontsize=7.8, color="#334155")

    fig.tight_layout(pad=0.2)
    fig.savefig(FIG_DIR / "fig1_projective_2design_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.7, 4.35))

    # Panel (a): Normalized Ky Fan efficiency C_F(k) / sqrt(k) across k = 2..24
    ks = np.arange(2, 25, dtype=float)
    cR = C_F(1.0, ks) / np.sqrt(ks)
    cC = C_F(2.0, ks) / np.sqrt(ks)
    cH = C_F(4.0, ks) / np.sqrt(ks)

    ax1.axhline(1.0, color="#1e293b", ls="--", lw=1.3, label=r"Cauchy–Schwarz ceiling $\sqrt{k}$")
    ax1.plot(ks, cH, "^-", color="#7c3aed", lw=1.9, ms=4.2, label=r"Quaternionic $\mathbb{H}$ ($\beta=4$): $C_{\mathbb{H}}(k)/\sqrt{k}$")
    ax1.plot(ks, cC, "o-", color="#dc2626", lw=2.0, ms=4.4, label=r"Complex $\mathbb{C}$ ($\beta=2$, SIC-POVM): $C_{\mathbb{C}}(k)/\sqrt{k}$")
    ax1.plot(ks, cR, "s--", color="#2563eb", lw=1.9, ms=4.2, label=r"Real $\mathbb{R}$ ($\beta=1$, Gerzon ETF): $C_{\mathbb{R}}(k)/\sqrt{k}$")

    # Mark exact realized Gerzon real ETFs (k=2,3,7,23) with solid blue stars
    real_exact = np.array([2.0, 3.0, 7.0, 23.0])
    ax1.scatter(real_exact, C_F(1.0, real_exact) / np.sqrt(real_exact),
                s=72, marker="*", color="#1d4ed8", edgecolor="#0f172a", zorder=6,
                label=r"Exact real Gerzon ETFs ($k \in \{2,3,7,23\}$)")

    ax1.annotate(r"$k=3$ Hesse SIC ($\frac{5}{3}$)", xy=(3, (5.0 / 3.0) / math.sqrt(3.0)),
                 xytext=(5.2, 0.961), fontsize=7.2, color="#991b1b", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.0))
    ax1.annotate(r"$k=7$ $T(8)$ Seidel ($\frac{5}{2}$)", xy=(7, 2.5 / math.sqrt(7.0)),
                 xytext=(1.8, 0.927), fontsize=7.1, color="#1e3a8a", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.0))

    ax1.set_xlim(1.5, 24.5)
    ax1.set_ylim(0.922, 1.008)
    ax1.set_xlabel(r"Ky Fan rank $k$")
    ax1.set_ylabel(r"Normalized ceiling $C_{\mathbb{F}}(k) / \sqrt{k}$")
    ax1.set_title(r"(a) Universal Strict Separation $C_{\mathbb{R}}(k) < C_{\mathbb{C}}(k) < C_{\mathbb{H}}(k) < \sqrt{k}$")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=6.6)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): 4-tier Hong lambda_k(A)/n hierarchy at k = 2, 3, 4, 5, 7
    k_bars = np.array([2, 3, 4, 5, 7], dtype=float)
    hong_01 = ((k_bars - 2.0) * np.sqrt(k_bars + 1.0) + 2.0) / (2.0 * k_bars * (k_bars - 1.0))
    hong_R = C_F(1.0, k_bars) / k_bars
    hong_C = C_F(2.0, k_bars) / k_bars
    hong_H = C_F(4.0, k_bars) / k_bars

    x = np.arange(len(k_bars))
    w = 0.19
    ax2.bar(x - 1.5 * w, hong_01, width=w, color="#64748b", edgecolor="#334155", label=r"Unsigned $[0,1]$ (Sivashankar et al.)")
    ax2.bar(x - 0.5 * w, hong_R, width=w, color="#2563eb", edgecolor="#1e3a8a", label=r"Real $[-1,1]$: $C_{\mathbb{R}}(k)/k$")
    ax2.bar(x + 0.5 * w, hong_C, width=w, color="#dc2626", edgecolor="#7f1d1d", label=r"Complex $\mathbb{C}$: $C_{\mathbb{C}}(k)/k$")
    ax2.bar(x + 1.5 * w, hong_H, width=w, color="#7c3aed", edgecolor="#4c1d95", label=r"Quaternionic $\mathbb{H}$: $C_{\mathbb{H}}(k)/k$")

    ax2.set_xticks(x)
    ax2.set_xticklabels([f"$k={int(k)}$" for k in k_bars], fontsize=8.3)
    ax2.set_ylim(0.0, 0.78)
    ax2.set_ylabel(r"Sharp Hong asymptotic slope $\lim (\lambda_k + 1)/n$")
    ax2.set_title(r"(b) Four-Tier Hong $\lambda_k(A)$ Separation for $k \in \{2,3,4,5,7\}$")
    ax2.grid(True, axis="y", alpha=0.22)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=6.7)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig2_universal_hierarchy_and_hong.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.7, 4.3))

    # Panel (a): Exhaustive k=3 Sturm audit over ALL 33,856 signed K_n^+- (n=4..6)
    per_n = summary["suite1_signed_k3_audit_n4_to_n6"]["per_order"]
    ns = [4, 5, 6]
    bound = [((1.0 + math.sqrt(5.0)) / 2.0) * n - 3.0 for n in ns]
    max_ach = []
    non_ext = []
    for n in ns:
        row = per_n[str(n)]
        if n == 6:
            max_ach.append(3.0 * math.sqrt(5.0))
        else:
            a, b = map(int, row["max_s3_ub"].split("/"))
            max_ach.append(a / b)
        c, d = map(int, row["strict_non_ext_s3_ub"].split("/"))
        non_ext.append(c / d)

    x = np.arange(len(ns))
    w = 0.26
    ax1.bar(x - w, bound, width=w, color="#94a3b8", edgecolor="#334155",
            label=r"Exact bound $\frac{1+\sqrt{5}}{2}n - 3$ (Thm 1.2)")
    ax1.bar(x, max_ach, width=w, color="#dc2626", edgecolor="#7f1d1d",
            label=r"Max $S_3(A)$ over all signed $K_n^\pm$")
    ax1.bar(x + w, non_ext, width=w, color="#2563eb", edgecolor="#1e3a8a",
            label=r"Strict Sturm UB on non-extremals")

    ax1.set_xticks(x)
    ax1.set_xticklabels([
        "$n=4$\n(64 signed;\n0 exact)",
        "$n=5$\n(1,024 signed;\n0 exact)",
        "$n=6$\n(32,768 signed;\n384 $C_6$ exact)",
    ], fontsize=7.6)
    ax1.set_ylim(0, 7.6)
    ax1.set_ylabel(r"Ky Fan 3-sum $S_3(A) = \lambda_1 + \lambda_2 + \lambda_3$")
    ax1.set_title(r"(a) Zero-Float $k=3$ Audit: All $33{,}856$ Signed $K_n^\pm$ ($n=4..6$)")
    ax1.grid(True, axis="y", alpha=0.22)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.9)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Exact k=3 unconditional quantum separation at n = 9m (Hesse SIC vs real ceiling)
    ms = np.arange(1, 7, dtype=float)
    ns_q = 9.0 * ms
    real_ub = ((1.0 + math.sqrt(5.0)) / 2.0) * ns_q - 3.0
    hesse_exact = (5.0 / 3.0) * ns_q - 3.0
    quat_ub = ((1.0 + 2.0 * math.sqrt(14.0)) / 5.0) * ns_q - 3.0

    ax2.plot(ns_q, quat_ub, "^--", color="#7c3aed", lw=1.7, ms=4.5,
             label=r"Quaternionic ceiling $\frac{1+2\sqrt{14}}{5}n - 3$")
    ax2.plot(ns_q, hesse_exact, "o-", color="#dc2626", lw=2.1, ms=5.0,
             label=r"Complex Hesse SIC blow-up $\frac{5}{3}n - 3$ (exact!)")
    ax2.plot(ns_q, real_ub, "s-", color="#2563eb", lw=2.0, ms=4.8,
             label=r"Real universal upper bound $\frac{1+\sqrt{5}}{2}n - 3$")
    ax2.fill_between(ns_q, real_ub, hesse_exact, color="#fecaca", alpha=0.45,
                     label=r"Forbidden real gap $(\frac{5}{3} - \frac{1+\sqrt{5}}{2})n$")

    ax2.annotate(r"$n=9$: Hesse $S_3 = 12$" + "\n" + r"vs. real UB $\approx 11.56$",
                 xy=(9, 12.0), xytext=(24.0, 15.0), fontsize=7.3, color="#991b1b", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.0))

    ax2.set_xticks(ns_q)
    ax2.set_xlabel(r"Matrix order $n = 9 m$")
    ax2.set_ylabel(r"Ky Fan 3-sum $S_3(A)$")
    ax2.set_title(r"(b) Unconditional $k=3$ Quantum Separation ($\sup_{\mathbb{C}} > \sup_{\mathbb{R}}$)")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.7)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig3_sturm_k3_and_quantum_gap.png", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    summary = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    make_fig1()
    make_fig2()
    make_fig3(summary)
    print("GENERATED 3 F54 FIGURES OK:", sorted(p.name for p in FIG_DIR.glob("*.png")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
