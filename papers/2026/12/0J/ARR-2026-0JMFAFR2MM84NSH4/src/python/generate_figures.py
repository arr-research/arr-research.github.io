#!/usr/bin/env python3
"""Generate 3 publication-grade figures (300 DPI) for Frontier F55 (ARR-2026-0JMFAFR2MM84NSH4)."""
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
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.2,
    "legend.fontsize": 7.1,
    "xtick.labelsize": 8.4,
    "ytick.labelsize": 8.4,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def C_F(beta: float, r: np.ndarray) -> np.ndarray:
    return 1.0 + (r - 1.0) / (1.0 + np.sqrt(r + 2.0 / beta))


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
            r"Non-Perron Ky Fan Eigenvalue Laws, Galois-Balancing Rigidity, and Mohar Improvements",
            ha="center", va="center", fontsize=10.3, fontweight="bold", color="white")
    ax.text(5.40, 4.11,
            r"Interlacing on $\mathbf{1}^\perp$   |   "
            r"$\sum_{i=2}^{k}\lambda_i(G) \leq \frac{C_{\mathbb{R}}(k-1)}{2}n-(k-1)$   |   "
            r"$S_k(G) \leq \frac{1+C_{\mathbb{R}}(k)}{2}n - k$   |   "
            r"Disk-Hermitian Separation",
            ha="center", va="center", fontsize=7.8, color="#cbd5e1")

    pillars = [
        (0.16, "#eff6ff", "#2563eb", "#1e3a8a",
         "Theorem 1.1\nNon-Perron Ky Fan & Rigidity",
         [
             r"$\sum_{i=2}^k \lambda_i(G) \leq \frac{C_{\mathbb{R}}(k-1)}{2}n - (k-1)$",
             r"Implies Hong $\lambda_k(G)$ in 1 line!",
             r"Balancing eq: $\sum r_a \ell_a = 0$",
             r"$k=3$: full family $G(m,s)$ ($3 \mid n$)",
             r"$k=4$: $\sqrt{5}\notin\mathbb{Q}\Rightarrow 12 \mid n$, unique $I_{12}$",
             r"$k=8$: $T(8)$ + 3 Chang SRGs ($28 \mid n$)",
         ]),
        (2.81, "#f0fdf4", "#16a34a", "#14532d",
         "Theorem 1.2\nMohar & Nordhaus–Gaddum",
         [
             r"$S_k(G) \leq \frac{1+C_{\mathbb{R}}(k)}{2}n - k < \frac{1+\sqrt{k}}{2}n$",
             r"Strict Mohar gain $\forall k \geq 2$!",
             r"Strict non-attainment: $k=2,3$ + non-Gerzon",
             r"Coupled $d$-regular ceiling $\forall k \geq 3$",
             r"Exact non-Perron Nordhaus–Gaddum:",
             r"  $\leq \sqrt{\frac{k-1}{2}n(n-1)}-(k-1)$ (Paley!)",
         ]),
        (5.46, "#fefce8", "#ca8a04", "#713f12",
         "Theorem 1.3\nDisk-Hermitian Separation",
         [
             r"$|B_{ij} - \frac{1}{2}| \leq \frac{1}{2}$ over $\mathbb{R},\mathbb{C},\mathbb{H}$:",
             r"  $\sum_{i=2}^k \lambda_i(B) \leq \frac{C_{\mathbb{F}}(k-1)}{2}n-(k-1)$",
             r"Strict 3-tier gap $\forall k \geq 3$:",
             r"  $\mathbb{R} < \mathbb{C} < \mathbb{H} < \frac{\sqrt{k-1}}{2}$",
             r"$k=3$: 8v $\mathbb{Z}[i]$ SIC beats $\frac{2}{3}n-2$",
             r"$k=4$: 9v $\mathbb{Z}[\omega]$ Hesse beats $\frac{1+\sqrt{5}}{4}n-3$",
         ]),
        (8.11, "#fdf2f8", "#db2777", "#831843",
         "Theorem 1.4\nLean 4 & Zero-Float Audit",
         [
             r"Lean 4.36.0: 10 thms (415 L)",
             r"0 Classical.choice, 0 sorry",
             r"Constructive $\sqrt{5}\notin\mathbb{Q}$ in Lean!",
             r"All 33,856 unsigned graphs ($n=4..6$)",
             r"Exact $75$ $k=3$ ($15\,3K_2+60\,C_6$), $12\,C_5$",
             r"Exact $G(3,1), I_{12}, T(8)+3$ Chang, $P_{13}$",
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
                fontsize=8.1, fontweight="bold", color=tc)
        ax.plot([x0 + 0.14, x0 + 2.38], [2.93, 2.93], color=ec, lw=0.9, alpha=0.55)
        y = 2.68
        for ln in lines:
            ax.text(x0 + 0.11, y, ln, ha="left", va="center", fontsize=6.95, color="#1e293b")
            y -= 0.345

    bot = mpatches.FancyBboxPatch(
        (0.16, 0.12), 10.48, 0.44,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        facecolor="#f8fafc", edgecolor="#94a3b8", linewidth=1.1,
    )
    ax.add_patch(bot)
    ax.text(5.40, 0.34,
            "Unifies & extends Mohar (2009), Sivashankar–Tang–Wakhare (2026), Kumar–Mohar–Mojallal–Pragada (2026), and Paulin (2026)",
            ha="center", va="center", fontsize=7.7, color="#334155")

    fig.tight_layout(pad=0.2)
    fig.savefig(FIG_DIR / "fig1_nonperron_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.7, 4.35))

    # Panel (a): Strict all-k improvement over Mohar (2009) normalized by (1 + sqrt(k))/2
    ks = np.arange(2, 17, dtype=float)
    mohar = 0.5 * (1.0 + np.sqrt(ks))
    ours = 0.5 * (1.0 + C_F(1.0, ks))
    savings = 100.0 * (mohar - ours) / mohar

    ax1.plot(ks, mohar, "o--", color="#64748b", lw=1.8, ms=4.5, label=r"Mohar (2009): $\frac{1+\sqrt{k}}{2}$")
    ax1.plot(ks, ours, "s-", color="#2563eb", lw=2.1, ms=4.8, label=r"Theorem 1.2(a): $\frac{1+C_{\mathbb{R}}(k)}{2}$ (strictly smaller $\forall k\geq 2$)")
    ax1.fill_between(ks, ours, mohar, color="#bfdbfe", alpha=0.5, label="Guaranteed asymptotic improvement")
    ax1.scatter([2.0], [8.0 / 7.0], s=68, marker="*", color="#dc2626", edgecolor="#0f172a", zorder=6,
                label=r"Exact $k=2$ optimum $\frac{8}{7}$ (Kumar et al. / Paulin)")

    ax1.annotate(r"$k=3$: $\frac{3+\sqrt{5}}{4} \approx 1.309$" + "\n" + r"vs. Mohar $1.366$ ($-4.2\%$)",
                 xy=(3, ours[1]), xytext=(4.8, 1.18), fontsize=7.1, color="#1e3a8a", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.0))
    ax1.annotate(r"$k=7$: $\frac{7}{4}=1.750$" + "\nvs. Mohar $1.823$",
                 xy=(7, 1.75), xytext=(9.3, 1.54), fontsize=7.1, color="#1e3a8a", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.0))

    ax1.set_xlim(1.5, 16.5)
    ax1.set_ylim(1.05, 2.60)
    ax1.set_xlabel(r"Ky Fan rank $k$")
    ax1.set_ylabel(r"Asymptotic coefficient of $S_k(G) / n$")
    ax1.set_title(r"(a) Universal Strict Improvement on Mohar's Bound ($k=2..16$)")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.6)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Three-tier disk-Hermitian non-Perron Ky Fan ceiling C_F(k-1)/2 normalized by sqrt(k-1)/2
    ks2 = np.arange(3, 25, dtype=float)
    r = ks2 - 1.0
    tR = C_F(1.0, r) / np.sqrt(r)
    tC = C_F(2.0, r) / np.sqrt(r)
    tH = C_F(4.0, r) / np.sqrt(r)

    ax2.axhline(1.0, color="#1e293b", ls="--", lw=1.3, label=r"Cauchy–Schwarz ceiling $\frac{\sqrt{k-1}}{2}$")
    ax2.plot(ks2, tH, "^-", color="#7c3aed", lw=1.9, ms=4.1, label=r"Quaternionic disk $\mathbb{H}$: $C_{\mathbb{H}}(k-1)/\sqrt{k-1}$")
    ax2.plot(ks2, tC, "o-", color="#dc2626", lw=2.0, ms=4.3, label=r"Complex disk $\mathbb{C}$: $C_{\mathbb{C}}(k-1)/\sqrt{k-1}$")
    ax2.plot(ks2, tR, "s--", color="#2563eb", lw=1.9, ms=4.1, label=r"Real unsigned $[0,1]$: $C_{\mathbb{R}}(k-1)/\sqrt{k-1}$")

    exact_k = np.array([3.0, 4.0, 8.0, 24.0])
    ax2.scatter(exact_k, C_F(1.0, exact_k - 1.0) / np.sqrt(exact_k - 1.0),
                s=72, marker="*", color="#1d4ed8", edgecolor="#0f172a", zorder=6,
                label=r"Exact unsigned realizations ($k \in \{3,4,8,24\}$)")

    ax2.annotate(r"$k=4$ Hesse disk ($\frac{5}{6}$)", xy=(4, (5.0 / 3.0) / math.sqrt(3.0)),
                 xytext=(6.6, 0.961), fontsize=7.1, color="#991b1b", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.0))
    ax2.annotate(r"$k=8$ $T(8)$+3 Chang ($\frac{5}{4}$)", xy=(8, 2.5 / math.sqrt(7.0)),
                 xytext=(3.2, 0.927), fontsize=7.0, color="#1e3a8a", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.0))

    ax2.set_xlim(2.5, 24.6)
    ax2.set_ylim(0.922, 1.008)
    ax2.set_xlabel(r"Rank $k$ in non-Perron sum $\sum_{i=2}^{k}\lambda_i(B)$")
    ax2.set_ylabel(r"Normalized non-Perron ceiling $C_{\mathbb{F}}(k-1)/\sqrt{k-1}$")
    ax2.set_title(r"(b) Disk-Hermitian Three-Tier Non-Perron Separation ($k=3..24$)")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=6.4)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig2_mohar_improvement_and_disk_hierarchy.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.7, 4.3))

    # Panel (a): Exhaustive audit over ALL 33,856 labeled unsigned graphs (n = 4, 5, 6)
    per_n = summary["suite1_all_unsigned_graphs_n4_to_n6"]["per_order"]
    ns = [4, 5, 6]
    b3 = [(2.0 / 3.0) * n - 2.0 for n in ns]
    b4 = [((1.0 + math.sqrt(5.0)) / 4.0) * n - 3.0 for n in ns]
    m3 = []
    m4 = []
    for n in ns:
        row = per_n[str(n)]
        a, b = map(int, row["k3_nonperron_max_ub"].split("/"))
        m3.append(a / b)
        c, d = map(int, row["k4_nonperron_max_ub"].split("/"))
        m4.append(c / d)

    x = np.arange(len(ns))
    w = 0.20
    ax1.bar(x - 1.5 * w, b3, width=w, color="#94a3b8", edgecolor="#334155", label=r"$k=3$ bound $\frac{2}{3}n-2$")
    ax1.bar(x - 0.5 * w, m3, width=w, color="#2563eb", edgecolor="#1e3a8a", label=r"Max $\lambda_2+\lambda_3$ (all graphs)")
    ax1.bar(x + 0.5 * w, b4, width=w, color="#cbd5e1", edgecolor="#475569", hatch="//", label=r"$k=4$ bound $\frac{1+\sqrt{5}}{4}n-3$")
    ax1.bar(x + 1.5 * w, m4, width=w, color="#dc2626", edgecolor="#7f1d1d", label=r"Max $\lambda_2+\lambda_3+\lambda_4$ (strict!)")

    ax1.set_xticks(x)
    ax1.set_xticklabels([
        "$n=4$\n(64 graphs;\n0 exact)",
        "$n=5$\n(1,024 graphs;\n12 $C_5$ NG-exact)",
        "$n=6$\n(32,768 graphs;\n75 $k=3$ exact)",
    ], fontsize=7.5)
    ax1.set_ylim(0, 2.65)
    ax1.set_ylabel(r"Non-Perron Ky Fan sum")
    ax1.set_title(r"(a) Exhaustive Zero-Float Audit: All $33{,}856$ Graphs ($n=4..6$)")
    ax1.grid(True, axis="y", alpha=0.22)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.6)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): k = 4 Galois 12 | n uniqueness vs. 9-vertex Hesse complex disk-Hermitian quantum gap!
    ns_q = np.array([6, 9, 12, 18, 24, 27, 36], dtype=float)
    real_ub = ((1.0 + math.sqrt(5.0)) / 4.0) * ns_q - 3.0
    hesse_ub = (5.0 / 6.0) * ns_q - 3.0

    ax2.plot(ns_q, hesse_ub, "--", color="#dc2626", lw=1.7, label=r"Complex disk ceiling $\frac{5}{6}n - 3$")
    ax2.plot(ns_q, real_ub, "-", color="#2563eb", lw=1.9, label=r"Real unsigned ceiling $\frac{1+\sqrt{5}}{4}n - 3$")
    ax2.fill_between(ns_q, real_ub, hesse_ub, color="#fecaca", alpha=0.42, label="Forbidden real unsigned gap")

    # Mark exact realizations: Hesse at 9, 18, 27, 36; Icosahedron I_12 at 12, 24, 36!
    hesse_ns = np.array([9.0, 18.0, 27.0, 36.0])
    ico_ns = np.array([12.0, 24.0, 36.0])
    ax2.scatter(hesse_ns, (5.0 / 6.0) * hesse_ns - 3.0, s=52, color="#dc2626", edgecolor="#0f172a", zorder=6,
                label=r"Exact Hesse $\mathbb{Z}[\omega]$ disk ($9 \mid n$)")
    ax2.scatter(ico_ns, ((1.0 + math.sqrt(5.0)) / 4.0) * ico_ns - 3.0, s=64, marker="s", color="#1d4ed8", edgecolor="#0f172a", zorder=6,
                label=r"Unique $I_{12}$ blow-up ($12 \mid n$)")
    ax2.scatter([6.0], [math.sqrt(2.0)], s=55, marker="X", color="#0f172a", zorder=6,
                label=r"$n=6$ max $\sqrt{2}$ (Galois blocked!)")

    ax2.annotate(r"$n=9$: Hesse $\frac{9}{2}=4.5$" + "\nvs. real UB $4.281$",
                 xy=(9, 4.5), xytext=(15.5, 5.2), fontsize=7.1, color="#991b1b", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.0))

    ax2.set_xticks([6, 9, 12, 18, 24, 27, 36])
    ax2.set_xlabel(r"Order $n$")
    ax2.set_ylabel(r"Non-Perron 3-sum $\lambda_2 + \lambda_3 + \lambda_4$")
    ax2.set_title(r"(b) $k=4$ Galois $12 \mid n$ Uniqueness & Disk Quantum Gap")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.2)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig3_sturm_audit_and_galois_gap.png", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    summary = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    make_fig1()
    make_fig2()
    make_fig3(summary)
    print("GENERATED 3 F55 FIGURES OK:", sorted(p.name for p in FIG_DIR.glob("*.png")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
