#!/usr/bin/env python3
"""Generate 3 publication-grade figures (300 DPI) for Frontier F53 (ARR-2026-7BEZVJMZVH9X9RAH)."""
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
    "legend.fontsize": 7.4,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def Q_d(d: int, t: np.ndarray) -> np.ndarray:
    u0 = math.sqrt((d - 1.0) / (2.0 * d))
    denom = 2.0 * u0 * ((1.0 + u0) ** 2)
    C2 = 1.0 + 2.0 * u0 + 3.0 * u0 * u0
    C0 = u0 * u0 * (1.0 + 2.0 * u0)
    u2 = 0.5 * (1.0 + t)
    return (C0 + C2 * u2 - u2 * u2) / denom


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
            "Exact Real, Complex, and Quaternionic Ky Fan Adjacency Laws",
            ha="center", va="center", fontsize=10.8, fontweight="bold", color="white")
    ax.text(5.40, 4.08,
            r"6-Line Delsarte-Bessel Stability Proof   |   "
            r"4-Tier Separation $\frac{8}{7} < \frac{4}{3} < \frac{1+\sqrt{3}}{2} < \frac{1+\sqrt{10}}{3} < \sqrt{2}$   |   "
            r"SIC-POVM Rigidity",
            ha="center", va="center", fontsize=8.1, color="#cbd5e1")

    pillars = [
        (0.16, "#eff6ff", "#2563eb", "#1e3a8a",
         "Theorem 1.1\nDelsarte-Bessel on $S^{d-1}$",
         [
             r"Quadratic majorant $Q_d(t) \geq \sqrt{\frac{1+t}{2}}$:",
             r"  double root at $t_0 = -\frac{1}{d}$, hit at $1$",
             r"Bessel orthogonality ($u_0 \perp u_1$):",
             r"  $S_0^2 + \|v_1\|^2 \leq 2n$ (0 div!)",
             r"4-term nonnegative defect:",
             r"  bound $\frac{2+\sqrt{2d(d-1)}}{d+1} = \frac{1+2u_0}{1+u_0}$",
         ]),
        (2.81, "#f0fdf4", "#16a34a", "#14532d",
         "Theorem 1.2\nExact $k=2$ Separation",
         [
             r"Real $[-1,1]$ ($d=2$): $\frac{4}{3}n - 2$",
             r"  iff $3 \mid n$, $-K_3$ blow-up",
             r"Complex $\mathbb{C}$ ($d=3$): $\frac{1+\sqrt{3}}{2}n - 2$",
             r"  iff $4 \mid n$, $\mathbb{Z}[i]$ SIC-POVM",
             r"Quaternionic $\mathbb{H}$ ($d=5$):",
             r"  $\frac{1+\sqrt{10}}{3}n - 2$ ($S^4$ 6-simplex)",
         ]),
        (5.46, "#fefce8", "#ca8a04", "#713f12",
         "Theorem 1.3\nHigher-$k$ ETF & SIC-POVM",
         [
             r"Universal ETF blow-up ($n_0$ lines):",
             r"  $\frac{k + \sqrt{k(n_0-1)(n_0-k)}}{n_0}\,n - k$",
             r"Finite-$n$ saturation: $\sqrt{k(n-1)(n-k)}$",
             r"Complex $k^2$-SIC: $\frac{1+(k-1)\sqrt{k+1}}{k}n - k$",
             r"At $k=3$: Hesse SIC ($\mathbb{Z}[\omega]$) $\frac{5}{3}$",
             r"  strictly beats real $C_6$ ($\frac{1+\sqrt{5}}{2}$)",
         ]),
        (8.11, "#fdf2f8", "#db2777", "#831843",
         "Theorem 1.4\nLean 4 & Zero-Float Audit",
         [
             r"Lean 4.36.0: 7 thms (342 L)",
             r"0 Classical.choice, 0 sorry",
             r"All 33,864 signed $K_n^\pm$ ($n \leq 6$)",
             r"Exact $n=6$: 15 classes (480)",
             r"Exact $\mathbb{Z}[i]$ $A_{\mathrm{sic}}^2=3I$, $\mathbb{Z}[\omega]$ Hesse",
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
                fontsize=8.3, fontweight="bold", color=tc)
        ax.plot([x0 + 0.14, x0 + 2.38], [2.90, 2.90], color=ec, lw=0.9, alpha=0.55)
        y = 2.66
        for ln in lines:
            ax.text(x0 + 0.12, y, ln, ha="left", va="center", fontsize=7.25, color="#1e293b")
            y -= 0.345

    bot = mpatches.FancyBboxPatch(
        (0.16, 0.12), 10.48, 0.44,
        boxstyle="round,pad=0.04,rounding_size=0.08",
        facecolor="#f8fafc", edgecolor="#94a3b8", linewidth=1.1,
    )
    ax.add_patch(bot)
    ax.text(5.40, 0.34,
            r"Extends Paulin (arXiv:2609.37980, $[0,1]\to\frac{8}{7}$) to Real ($\frac{4}{3}$), "
            r"Complex ($\frac{1+\sqrt{3}}{2}$), Quaternionic ($\frac{1+\sqrt{10}}{3}$), and $k \geq 3$ SIC-POVMs",
            ha="center", va="center", fontsize=7.4, color="#334155")

    fig.savefig(FIG_DIR / "fig1_ky_fan_delsarte_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): Exact Delsarte quadratic majorants Q_d(t) kissing sqrt((1+t)/2) at t_0 = -1/d and t = 1
    ts = np.linspace(-1.0, 1.0, 500)
    g = np.sqrt(0.5 * (1.0 + ts))
    ax1.plot(ts, g, color="#0f172a", lw=2.3, label=r"Exact kernel $g(t) = \sqrt{\frac{1+t}{2}}$")

    for d, col, ls, lbl in [
        (2, "#2563eb", "--", r"$Q_2(t)$ (Real $S^1$, $t_0 = -\frac{1}{2}$)"),
        (3, "#dc2626", "-.", r"$Q_3(t)$ (Complex $S^2$, $t_0 = -\frac{1}{3}$)"),
        (5, "#7c3aed", ":", r"$Q_5(t)$ (Quat. $S^4$, $t_0 = -\frac{1}{5}$)"),
    ]:
        qd = Q_d(d, ts)
        ax1.plot(ts, qd, color=col, ls=ls, lw=1.85, label=lbl)
        t0 = -1.0 / d
        ax1.scatter([t0], [math.sqrt(0.5 * (1.0 + t0))], color=col, s=38, zorder=5,
                    edgecolor="white", linewidth=0.7)

    ax1.scatter([1.0], [1.0], color="#0f172a", s=40, zorder=6)
    ax1.annotate(r"Double tangency $t_0 = -\frac{1}{d}$", xy=(-0.5, 0.5), xytext=(-0.86, 0.78),
                 fontsize=7.6, color="#1e3a8a",
                 arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.0))

    ax1.set_xlim(-1.03, 1.04)
    ax1.set_ylim(-0.02, 1.08)
    ax1.set_xlabel(r"Bloch / sphere inner product $t = \langle q_u, q_v \rangle$")
    ax1.set_ylabel(r"Kernel & Delsarte majorant value")
    ax1.set_title(r"(a) Exact Delsarte Quadratic Majorants $Q_d(t) \geq \sqrt{\frac{1+t}{2}}$")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=7.0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): 4-tier strict separation staircase for (lambda_1 + lambda_2 + 2) / n
    labels = [
        "Unsigned\n$[0,1]$\n(Paulin 2026)",
        "Real\n$[-1,1]$\n($-K_3$, $d=2$)",
        "Complex\n$\\mathbb{C}$ SIC\n($S^2$, $d=3$)",
        "Quatern.\n$\\mathbb{H}$ 6-simp\n($S^4$, $d=5$)",
        "Octonionic\n$\\mathbb{O}$ 10-simp\n($S^8$, $d=9$)",
        "Cauchy-\nSchwarz\n($d \\to \\infty$)",
    ]
    vals = [
        8.0 / 7.0,
        4.0 / 3.0,
        (1.0 + math.sqrt(3.0)) / 2.0,
        (1.0 + math.sqrt(10.0)) / 3.0,
        7.0 / 5.0,
        math.sqrt(2.0),
    ]
    exact_txts = [
        r"$\frac{8}{7}$" + f"\n{8/7:.4f}",
        r"$\frac{4}{3}$" + f"\n{4/3:.4f}",
        r"$\frac{1+\sqrt{3}}{2}$" + f"\n{(1+math.sqrt(3))/2:.4f}",
        r"$\frac{1+\sqrt{10}}{3}$" + f"\n{(1+math.sqrt(10))/3:.4f}",
        r"$\frac{7}{5}$" + f"\n{7/5:.4f}",
        r"$\sqrt{2}$" + f"\n{math.sqrt(2):.4f}",
    ]
    colors = ["#64748b", "#2563eb", "#dc2626", "#7c3aed", "#0d9488", "#334155"]
    x = np.arange(len(labels))
    bars = ax2.bar(x, vals, width=0.60, color=colors, edgecolor="#0f172a", linewidth=0.8)
    for bar, txt in zip(bars, exact_txts):
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2.0, h + 0.011, txt,
                 ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#0f172a")

    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=7.2)
    ax2.set_ylim(1.05, 1.505)
    ax2.set_ylabel(r"Sharp asymptotic constant $\lim_{n \to \infty} (\lambda_1 + \lambda_2 + 2) / n$")
    ax2.set_title(r"(b) Strict Quantum/Field Hierarchy for $k = 2$")
    ax2.grid(True, axis="y", alpha=0.22)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig2_delsarte_majorants_and_hierarchy.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): Exhaustive zero-float Sturm audit over ALL 33,864 signed K_n^+- (n = 3..6)
    per_n = summary["suite1_all_signed_complete_n3_to_n6"]["per_order"]
    ns = [3, 4, 5, 6]
    exact_bound = [(4 * n - 6) / 3.0 for n in ns]
    max_achieved = []
    non_ext = []
    for n in ns:
        row = per_n[str(n)]
        a, b = map(int, row["max_sum_ub"].split("/"))
        max_achieved.append(a / b)
        c, d = map(int, row["strict_non_extremal_ub"].split("/"))
        non_ext.append(c / d)

    x = np.arange(len(ns))
    w = 0.27
    ax1.bar(x - w, exact_bound, width=w, color="#94a3b8", edgecolor="#334155",
            label=r"Exact bound $\frac{4}{3}n - 2$ (Thm 1.2(a))")
    ax1.bar(x, max_achieved, width=w, color="#dc2626", edgecolor="#7f1d1d",
            label=r"Exact max over all signed $K_n^\pm$")
    ax1.bar(x + w, non_ext, width=w, color="#2563eb", edgecolor="#1e3a8a",
            label=r"Strict Sturm UB on non-extremals")

    ax1.set_xticks(x)
    ax1.set_xticklabels([
        "$n=3$\n(8 signed;\n4 exact)",
        "$n=4$\n(64 signed;\n0 exact)",
        "$n=5$\n(1,024 signed;\n0 exact)",
        "$n=6$\n(32,768 signed;\n480 exact)",
    ], fontsize=7.3)
    ax1.set_ylim(0, 6.85)
    ax1.set_ylabel(r"Ky Fan sum $\lambda_1(A) + \lambda_2(A)$")
    ax1.set_title(r"(a) Zero-Float Audit: All $33{,}864$ Signed $K_n^\pm$ ($n=3..6$)")
    ax1.grid(True, axis="y", alpha=0.22)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.9)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Higher-k ETF & SIC-POVM normalized constant (sum_{i=1}^k lambda_i + k) / (n * sqrt(k))
    ks = np.arange(2, 13, dtype=float)
    sic_ratio = (1.0 + (ks - 1.0) * np.sqrt(ks + 1.0)) / (ks * np.sqrt(ks))
    # Gerzon upper template for real ETFs: n0 = k(k+1)/2 (exists at k=2,3,7,23; benchmark curve)
    n0_real = ks * (ks + 1.0) / 2.0
    real_gerzon = (ks + np.sqrt(ks * (n0_real - 1.0) * (n0_real - ks))) / (n0_real * np.sqrt(ks))

    ax2.axhline(1.0, color="#334155", ls="--", lw=1.4, label=r"Cauchy-Schwarz ceiling $\sqrt{k}\,n$")
    ax2.plot(ks, sic_ratio, "o-", color="#dc2626", lw=2.0, ms=5.0,
             label=r"Complex $k^2$-SIC blow-up $\frac{1+(k-1)\sqrt{k+1}}{k\sqrt{k}}$")
    ax2.plot(ks, real_gerzon, "s--", color="#2563eb", lw=1.9, ms=4.6,
             label=r"Real Gerzon template $n_0 = \binom{k+1}{2}$ (realized $k \in \{2,3,7,23\}$)")

    # Highlight verified real ETFs (k=2,3,7) and complex SICs (k=2,3,4)
    ax2.annotate(r"Hesse SIC ($k=3$): $\frac{5}{3\sqrt{3}} \approx 0.9623$" + "\n" + r"(raw $S_3(A+I)/n = \frac{5}{3}$)",
                 xy=(3, 5.0 / (3.0 * math.sqrt(3.0))),
                 xytext=(3.7, 0.980), fontsize=7.1, color="#991b1b", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.0))
    ax2.annotate(r"Icosahedron $C_6$ ($k=3$): $\frac{1+\sqrt{5}}{2\sqrt{3}} \approx 0.9342$" + "\n" + r"(raw $S_3(A+I)/n = \frac{1+\sqrt{5}}{2}$)",
                 xy=(3, (1.0 + math.sqrt(5.0)) / (2.0 * math.sqrt(3.0))),
                 xytext=(2.0, 0.945), fontsize=7.0, color="#1e3a8a",
                 arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.0))

    ax2.set_xticks(np.arange(2, 13))
    ax2.set_xlim(1.6, 12.4)
    ax2.set_ylim(0.915, 1.012)
    ax2.set_xlabel(r"Ky Fan rank $k$")
    ax2.set_ylabel(r"Normalized efficiency $\frac{S_k(A + I_n)}{n \sqrt{k}}$")
    ax2.set_title(r"(b) Higher-$k$ Quantum SIC-POVM vs. Real ETF Separation")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=6.8)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig3_signed_sturm_audit_and_higher_k.png", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    summary = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    make_fig1()
    make_fig2()
    make_fig3(summary)
    print("GENERATED 3 F53 FIGURES OK:", sorted(p.name for p in FIG_DIR.glob("*.png")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
