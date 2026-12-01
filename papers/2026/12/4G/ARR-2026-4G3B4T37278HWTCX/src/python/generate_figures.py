#!/usr/bin/env python3
"""Generate 3 publication-grade figures (300 DPI) for Frontier F50 (ARR-2026-4G3B4T37278HWTCX)."""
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
    "legend.fontsize": 7.7,
    "xtick.labelsize": 8.6,
    "ytick.labelsize": 8.6,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(10.5, 4.95))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 4.95)
    ax.axis("off")

    top = mpatches.FancyBboxPatch(
        (0.16, 3.78), 10.18, 0.98,
        boxstyle="round,pad=0.06,rounding_size=0.12",
        facecolor="#0f172a", edgecolor="#334155", linewidth=1.6,
    )
    ax.add_patch(top)
    ax.text(5.25, 4.44,
            "Universal Constant-Window Collapse of Kemeny's Constant for Distance Random Walks",
            ha="center", va="center", fontsize=10.5, fontweight="bold", color="white")
    ax.text(5.25, 4.04,
            r"Distance walk $P = T^{-1}W$   |   "
            r"$K(W) = \sum_{i=2}^n \frac{1}{\partial_i} = (n - 2) + \sum_{i=2}^n \frac{(\partial_i - 1)^2}{\partial_i}$   |   "
            r"Exact $K(W) \in \mathbb{Q}$",
            ha="center", va="center", fontsize=8.7, color="#cbd5e1")

    pillars = [
        (0.16, "#eff6ff", "#1d4ed8", "#1e3a8a",
         "Thm 1.1: Negative-Type Sharp Ceiling",
         [
             r"Universal equilateral minimum:",
             r"  $K(W) \geq n - 2 + \frac{1}{n}$ ($= \Leftrightarrow$ equilat.)",
             r"Exact $n_+(D)=1$ ($\ell_2^2$, trees) identity:",
             r"  $(n - \frac{3}{2}) - K = \sum \frac{(\partial_i-1)(2-\partial_i)}{2\partial_i} \geq 0$",
             r"Sharp ceiling $K(X,d) \leq n - \frac{3}{2}$ ($= \Leftrightarrow n=2$)",
             r"Attained as $\lim$ by $B_{a,p,b}$ ($p=\lfloor\sqrt{n}\rfloor$)!",
         ]),
        (3.60, "#f0fdf4", "#15803d", "#14532d",
         "Thm 1.2 & Cor 1.3: Universal Collapse",
         [
             r"Unconditional metric Cheeger ($n \geq 3$):",
             r"  $h(X,d) > \frac{1}{3} \Rightarrow \partial_2 > 1 - \frac{2\sqrt{2}}{3}$",
             r"  $K(X,d) < n + 7 + 6\sqrt{2}$ (ALL metrics!)",
             r"No-triangle gap: $\partial_2 \geq \frac{n w_{\min}}{t_{\max}}$ (exact $K_{m,m}$)",
             r"Cor 1.3 (cond. Kumar-Patra): graphs $<\frac{3}{2}$,",
             r"  diam-2 $\leq \frac{3}{16} + \frac{3n}{(n-1)^2}$ (vs. $\Theta(n^3)$ std)",
         ]),
        (7.04, "#faf5ff", "#7e22ce", "#581c87",
         "Thms 1.4 & 1.5: Exact Q & Audit",
         [
             r"Pure-integer group-inverse formula:",
             r"  $M_K = \tau(T - W) + t t^\top \succ 0$",
             r"  $K(W) = \mathrm{tr}(M_K^{-1} (\tau T)) - 1 \in \mathbb{Q}$",
             r"Closed form: $K(K_{m,m}) = 2m - 2 + \frac{m+2}{6m}$",
             r"Exact $n=3..6$ Jordan-Bareiss audit:",
             r"  $27{,}474$ graphs (max diam-2: $K_{\lfloor n/2\rfloor,\lceil n/2\rceil}$!)",
         ]),
    ]

    for x0, fc, ec, tc, title, lines in pillars:
        box = mpatches.FancyBboxPatch(
            (x0, 0.98), 3.28, 2.42,
            boxstyle="round,pad=0.06,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.35,
        )
        ax.add_patch(box)
        ax.text(x0 + 1.64, 3.20, title, ha="center", va="center",
                fontsize=8.8, fontweight="bold", color=tc)
        for idx, line in enumerate(lines):
            ax.text(x0 + 0.10, 2.82 - idx * 0.32, line, ha="left", va="center",
                    fontsize=7.35, color="#1e293b")
        ax.annotate(
            "", xy=(x0 + 1.64, 3.44), xytext=(x0 + 1.64, 3.74),
            arrowprops=dict(arrowstyle="-|>", color=ec, lw=1.4),
        )

    bot = mpatches.FancyBboxPatch(
        (0.16, 0.14), 10.18, 0.62,
        boxstyle="round,pad=0.05,rounding_size=0.08",
        facecolor="#f8fafc", edgecolor="#475569", linewidth=1.2,
    )
    ax.add_patch(bot)
    ax.text(5.25, 0.45,
            r"Dual Verification: Lean 4.36.0 Constructive Core (11 theorems, 0 Classical.choice, 0 sorry)  +  Zero-Float Jordan-Bareiss Z/Q Suite (27,474 exact rationals)",
            ha="center", va="center", fontsize=7.35, fontweight="bold", color="#334155")

    fig.tight_layout(pad=0.2)
    fig.savefig(FIG_DIR / "fig1_kemeny_collapse_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    ns = np.arange(4, 51)
    k_std_p = []
    for n in ns:
        P = np.zeros((n, n))
        for i in range(n):
            if i == 0:
                P[i, 1] = 1.0
            elif i == n - 1:
                P[i, n - 2] = 1.0
            else:
                P[i, i - 1] = P[i, i + 1] = 0.5
        eigs = np.sort(np.real(np.linalg.eigvals(P)))[:-1]
        k_std_p.append(np.sum(1.0 / (1.0 - eigs)))
    k_dist_lb = (ns - 1.0) ** 2 / ns
    k_dist_neg = ns - 1.5
    k_dist_metric = ns + 7.0 + 6.0 * np.sqrt(2.0)

    ax1.plot(ns, k_std_p, color="#dc2626", lw=2.1, ls="--", label=r"Standard walk $K_{\mathrm{std}}(P_n) = \Theta(n^2)$")
    ax1.fill_between(ns, k_dist_lb, k_dist_metric, color="#bbf7d0", alpha=0.48,
                     label=r"Uncond. metric window $[n-2+\frac{1}{n},\, n+7+6\sqrt{2})$ (Thm 1.2)")
    ax1.plot(ns, k_dist_metric, color="#15803d", lw=1.6, ls="-.")
    ax1.plot(ns, k_dist_neg, color="#1d4ed8", lw=1.8, label=r"Neg.-type / tree ceiling $n - \frac{3}{2}$ (Thm 1.1)")
    ax1.plot(ns, k_dist_lb, color="#0f172a", lw=1.6, label=r"Equilateral floor $K(K_n) = n - 2 + \frac{1}{n}$")

    ax1.set_xlim(4, 50)
    ax1.set_ylim(0, 420)
    ax1.set_xlabel(r"Order $n$")
    ax1.set_ylabel(r"Kemeny's constant $K$")
    ax1.set_title(r"(a) Universal Metric Collapse vs. Standard Random Walk")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.1)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Zoomed Kemeny excess K(X, d) - (n - 2) using exact p = floor(sqrt(n))!
    ms = np.arange(2, 26)
    ns_kmm = 2 * ms
    exc_kmm = (ms + 2.0) / (6.0 * ms)

    tree_pts_n = [16, 25, 36, 49, 81, 121]
    tree_pts_exc = []
    for r in summary["suite2_exact_families_trees_nonmetric"]["double_star_trees"]:
        tree_pts_exc.append(int(r["excess_rounded_6"].split("e")[0]) * 1e-6)
    for n_t in (81, 121):
        p_t = math.isqrt(n_t)
        a_t = (n_t - p_t) // 2
        b_t = n_t - p_t - a_t
        pos = list(range(p_t)) + [-1] * a_t + [p_t] * b_t
        D = np.zeros((n_t, n_t))
        for i in range(n_t):
            for j in range(n_t):
                if i == j:
                    continue
                if i >= p_t and j >= p_t and ((i < p_t + a_t) == (j < p_t + a_t)):
                    D[i, j] = 2.0
                else:
                    D[i, j] = abs(pos[i] - pos[j])
        t = D.sum(axis=1)
        isq = 1.0 / np.sqrt(t)
        eigs = np.linalg.eigvalsh(np.eye(n_t) - D * isq[:, None] * isq[None, :])
        tree_pts_exc.append(float(np.sum(1.0 / eigs[1:]) - (n_t - 2)))

    u10_1000 = [r for r in summary["suite2_exact_families_trees_nonmetric"]["two_cluster_ultrametrics"]
                if r["n"] == 10 and r["L"] == 1000][0]
    u10_val = int(u10_1000["excess_rounded_6"].split("e")[0]) * 1e-6

    ax2.axhline(0.5, color="#dc2626", ls="--", lw=1.9, label=r"Neg.-type ceiling $\frac{1}{2}$ (Thm 1.1)")
    ax2.axhline(3.0 / 16.0, color="#1d4ed8", ls="-.", lw=1.7, label=r"Diam-2 UB $\frac{3}{16}$ (Cor 1.3)")
    ax2.axhline(1.0 / 6.0, color="#15803d", ls=":", lw=1.5, label=r"$K_{m,m}$ limit $\frac{1}{6}$")
    ax2.plot(ns_kmm, exc_kmm, color="#15803d", marker="o", ms=3.8, lw=1.8,
             label=r"$K_{m,m}$: $\frac{1}{6} + \frac{1}{3m}$")
    ax2.plot(tree_pts_n, tree_pts_exc, color="#7e22ce", marker="D", ms=4.5, lw=1.8,
             label=r"Trees $B_{a,p,b}$ ($p=\lfloor\sqrt{n}\rfloor$)")
    ax2.scatter([10], [u10_val], color="#ea580c", marker="*", s=85, zorder=7,
                label=rf"2-cluster ($n=10$: {u10_val:.4f})")

    ax2.set_xlim(3, 126)
    ax2.set_ylim(0.0, 0.72)
    ax2.set_xlabel(r"Order $n$")
    ax2.set_ylabel(r"Kemeny excess $K(X, d) - (n - 2)$")
    ax2.set_title(r"(b) Extremal Kemeny Excess Across Families & Ceilings")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="upper center", frameon=True, framealpha=0.95, fontsize=6.5, ncol=2)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig2_kemeny_collapse_and_extremal_excess.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.25))

    per = summary["suite1_exhaustive_n3_to_n6"]["per_order"]
    orders = np.array([3, 4, 5, 6])
    lb = [1.0 / n for n in orders]
    d2_max = [int(per[str(n)]["diam2_max_excess_rounded_6"].split("e")[0]) * 1e-6 for n in orders]
    g_max = [int(per[str(n)]["global_max_excess_rounded_6"].split("e")[0]) * 1e-6 for n in orders]

    x = np.arange(len(orders))
    w = 0.25
    ax1.bar(x - w, lb, width=w, color="#94a3b8", edgecolor="#334155", label=r"Min $K_n$: $\frac{1}{n}$")
    ax1.bar(x, d2_max, width=w, color="#2563eb", edgecolor="#1e3a8a", label=r"Diam-2 max ($K_{\lfloor n/2\rfloor,\lceil n/2\rceil}$!)")
    ax1.bar(x + w, g_max, width=w, color="#dc2626", edgecolor="#7f1d1d", label=r"Global max ($P_3, C_4, K_{2,3}, C_6$)")
    ax1.axhline(0.5, color="#991b1b", ls="--", lw=1.5, label=r"Negative-type ceiling $\frac{1}{2}$")

    ax1.set_xticks(x)
    ax1.set_xticklabels([
        "$n=3$\n($P_3$: $7/20$)",
        "$n=4$\n($C_4$: $1/3$)",
        "$n=5$\n($K_{2,3}$: $2/7$)",
        "$n=6$\n($C_6$: $37/130$,\n$K_{3,3}$: $5/18$)",
    ], fontsize=7.5)
    ax1.set_ylim(0.0, 0.56)
    ax1.set_ylabel(r"Exact rational excess $K(G) - (n - 2)$")
    ax1.set_title(r"(a) Exact Jordan-Bareiss Audit ($27{,}474$ Graphs, $n=3..6$)")
    ax1.grid(True, axis="y", alpha=0.22)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.2)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Non-metric blow-up vs. metric collapse (with exact finite-n UB curve at n = 4(D+1)!)
    nm = summary["suite2_exact_families_trees_nonmetric"]["nonmetric_aspect_ratio"]
    Ds = [r["D"] for r in nm]
    nm_exc = [int(r["excess_rounded_6"].split("e")[0]) * 1e-6 for r in nm]
    nm_ub = [int(r["ub_excess_rounded_6"].split("e")[0]) * 1e-6 for r in nm]
    D_cont = np.linspace(1.0, 6.5, 200)
    asymp_nm = (D_cont - 1.0) ** 2 / (2.0 * (D_cont + 1.0))
    n_cont = 4.0 * (D_cont + 1.0)
    fin_ub = (D_cont - 1.0) ** 2 / 4.0 + (D_cont ** 2) / (n_cont - 1.0)

    ax2.plot(D_cont, fin_ub, color="#1d4ed8", ls="--", lw=1.8,
             label=r"Thm 1.2(a) UB $\frac{(D-1)^2}{4}+\frac{D^2}{n-1}$ ($n=4(D+1)$)")
    ax2.plot(D_cont, asymp_nm, color="#ea580c", lw=2.0,
             label=r"Non-metric block family $\frac{(D-1)^2}{2(D+1)} \to \infty$")
    ax2.scatter(Ds, nm_exc, color="#ea580c", s=55, zorder=6, marker="^",
                label=r"Verified non-metric $K - (n-2)$ (Suite 2)")
    ax2.scatter(Ds, nm_ub, color="#1d4ed8", s=40, zorder=6, marker="s",
                label=r"Exact Thm 1.2(a) $t_{\max}$-UB (Suite 2)")
    ax2.axhline(1.5, color="#15803d", ls="-.", lw=1.6, label=r"Cor 1.3 graph ceiling $\frac{3}{2}$")
    ax2.axhline(0.5, color="#dc2626", ls=":", lw=1.5, label=r"Negative-type metric ceiling $\frac{1}{2}$")

    ax2.set_xlim(1.0, 6.5)
    ax2.set_ylim(0.0, 8.2)
    ax2.set_xlabel(r"Aspect ratio $D = w_{\max} / w_{\min}$")
    ax2.set_ylabel(r"Kemeny excess $K(W) - (n - 2)$")
    ax2.set_title(r"(b) Non-Metric Blow-Up vs. Metric Collapse (Triangle Ineq. Essential)")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=6.7)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig3_small_n_audit_and_nonmetric_blowup.png", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    summary = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    make_fig1()
    make_fig2(summary)
    make_fig3(summary)
    print("GENERATED 3 F50 FIGURES OK:", sorted(p.name for p in FIG_DIR.glob("*.png")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
