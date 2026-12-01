#!/usr/bin/env python3
"""
generate_figures.py — Deterministic 3-figure generator for Frontier F33
(ARR-2026-4A0ZVFDF8H8MWA0S). Reads data/verification_summary.json and outputs
three publication-grade 300-DPI PNG figures in figures/.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

PROJ = Path(__file__).resolve().parents[2]
DATA = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
FIG_DIR = PROJ / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.5,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(11.2, 4.7), dpi=300)
    ax.set_xlim(0, 11.2)
    ax.set_ylim(0, 4.7)
    ax.axis("off")

    ax.text(
        5.6, 4.42,
        "Good Slopes over Finite Commutative Rings: Rigidity & Breakout Architecture",
        ha="center", va="center", fontsize=12.0, fontweight="bold", color="#102542"
    )
    ax.text(
        5.6, 4.10,
        "Overcoming the vanishing power-sum barrier  $\\sum_{x\\in R} x^{q-1} = 0$  (Prop. 2.2) across local and product rings",
        ha="center", va="center", fontsize=9.3, color="#334E68"
    )

    pillars = [
        (
            0.25, "#EBF4FF", "#2B6CB0",
            "PILLAR 1 — Theorem 1.1\nUniversal Local Ring Rigidity",
            "Every finite local ring (R, m), R/m = F_q\n(any char., any e >= 1, chain or non-chain)\n\n"
            "1. Affine-plane Radon equidistribution\n"
            "   on F_q^2: n_{a,b} = |m|/q\n"
            "2. Composition-series nested pigeonhole:\n"
            "   0 = J_0 < ... < J_d = m, density > 1 - 1/q\n"
            "3. Bottom-up ideal invariance induction\n\n"
            "Sharp Dichotomy:\n"
            "Misses a coset OR <= (1 - 1/q)|m| per coset\n"
            "=>  |G_R(f)| <= (q - 1)|m| = |R*|"
        ),
        (
            3.90, "#F0FFF4", "#2F855A",
            "PILLAR 2 — Theorem 1.2\nUnit-Difference Clique Breakout",
            "Every equicharacteristic local ring (R, m)\nwith R/m = F_q and m != 0 (dim_{F_q} R = e >= 2)\n\n"
            "1. Adapted flag basis v_0=1, ..., v_{e-1}\n"
            "   with v_{e-1} in ann_R(m)\n"
            "2. Cyclic flag shift F: cofactor along\n"
            "   entry (e-1, 0) is lower-triangular (det = 1)\n"
            "3. det(F + L_m) = (-1)^{e-1}(m_{e-1}+1) + P\n\n"
            "Exact Partition into (1 - 1/q)|m| q-cliques:\n"
            "omega_unit(G_R(f)) = q > q - 1\n"
            "(breaks Z_{p^e} ceiling p - 1; Cor. 1.4: q MOLS)"
        ),
        (
            7.55, "#FFF5F5", "#C53030",
            "PILLAR 3 — Theorem 1.3\nProduct-Ring Rigidity vs. Breakout",
            "Sharp separation for finite ring products\nR = R_1 x ... x R_k\n\n"
            "(a) Coprime-char. prod Z_{p_i^{e_i}} x prod F_{q_j}:\n"
            "    |G_R(f)| <= |R*|, omega_unit <= min(p_i-1, q_j-1)\n"
            "(b) Equal local powers R_0^k (k >= 2):\n"
            "    cyclic shift gives |R_0|^k(1 - (q-1)^{k-1}/q^k)\n"
            "    > |R*|  (Boolean F_2^k hits |R| - 1 = 2^k - 1!)\n"
            "(c) Any F_q-algebra product R_1 x F_q:\n"
            "    cross-projection gives |G| >= |R*| + N_1 > |R*|"
        ),
    ]

    for x0, fc, ec, title, body in pillars:
        box = patches.FancyBboxPatch(
            (x0, 0.25), 3.40, 3.60,
            boxstyle="round,pad=0.06,rounding_size=0.14",
            facecolor=fc, edgecolor=ec, linewidth=1.6
        )
        ax.add_patch(box)
        hdr = patches.FancyBboxPatch(
            (x0, 3.22), 3.40, 0.63,
            boxstyle="round,pad=0.06,rounding_size=0.12",
            facecolor=ec, edgecolor=ec, linewidth=1.0
        )
        ax.add_patch(hdr)
        ax.text(x0 + 1.70, 3.53, title, ha="center", va="center",
                fontsize=9.2, fontweight="bold", color="white")
        ax.text(x0 + 0.14, 3.07, body, ha="left", va="top",
                fontsize=7.85, color="#1A202C", linespacing=1.34)

    fig.tight_layout(pad=0.2)
    fig.savefig(FIG_DIR / "fig1_ring_rigidity_phase_architecture.png", dpi=300)
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 5.1), dpi=300,
                                   gridspec_kw={"width_ratios": [1.5, 1.0]})

    # Panel (a): Exhaustive atlas of ALL 19 composite-order commutative unital rings (orders 4, 6, 8, 9)
    # (the 4 prime fields F_2, F_3, F_5, F_7 are also verified in Suite 1, giving all 23 rings 2 <= |R| <= 9)
    s1 = DATA["suite1_exhaustive_small_rings"]
    order_names = [
        "F_4", "Z_4", "F_2[eps]/(eps^2)",
        "F_8", "Z_8", "F_2[eps]/(eps^3)", "F_2[x,y]/(x,y)^2",
        "Z_4[x]/(2x, x^2)", "Z_4[x]/(2x, x^2 - 2)",
        "F_9", "Z_9", "F_3[eps]/(eps^2)",
        "F_2 x F_3 (= Z_6)",
        "F_2 x F_2", "F_2^3", "F_4 x F_2", "Z_4 x F_2", "F_2[eps]/(eps^2) x F_2", "F_3 x F_3"
    ]
    by_name = {r["ring"]: r for r in s1}
    rows = [by_name[nm] for nm in order_names]
    short_labels = [
        r"$\mathbb{F}_4$", r"$\mathbb{Z}_4$", r"$\mathbb{F}_2[\varepsilon]/\varepsilon^2$",
        r"$\mathbb{F}_8$", r"$\mathbb{Z}_8$", r"$\mathbb{F}_2[\varepsilon]/\varepsilon^3$",
        r"$\mathbb{F}_2[x,y]/\mathfrak{m}^2$",
        r"$\mathbb{Z}_4[x]/(2x,x^2)$", r"$\mathbb{Z}_4[x]/(2x,x^2{-}2)$",
        r"$\mathbb{F}_9$", r"$\mathbb{Z}_9$", r"$\mathbb{F}_3[\varepsilon]/\varepsilon^2$",
        r"$\mathbb{Z}_6$",
        r"$\mathbb{F}_2^2$", r"$\mathbb{F}_2^3$", r"$\mathbb{F}_4{\times}\mathbb{F}_2$",
        r"$\mathbb{Z}_4{\times}\mathbb{F}_2$", r"$\mathbb{F}_2[\varepsilon]/\varepsilon^2{\times}\mathbb{F}_2$",
        r"$\mathbb{F}_3^2$"
    ]
    y = np.arange(len(rows))
    units = [r["unit_group_size"] for r in rows]
    maxg = [r["max_good_slopes"] for r in rows]
    bar_colors = ["#2B6CB0" if r["is_local"] else ("#718096" if r["super_totient_gap"] == 0 else "#C53030")
                  for r in rows]

    h = 0.38
    ax1.barh(y + h / 2, units, height=h, color="#CBD5E0", edgecolor="#4A5568", linewidth=0.65, label=r"Unit group $|R^\times|$")
    ax1.barh(y - h / 2, maxg, height=h, color=bar_colors, edgecolor="#1A202C", linewidth=0.65, label=r"Exhaustive $\max|\mathcal{G}_R(f)|$")
    ax1.axhline(12.5, color="#C53030", linestyle="--", linewidth=1.1, alpha=0.85)
    ax1.text(8.95, 12.2, "Rigid regime ($\\max|\\mathcal{G}| = |R^\\times|$)", ha="right", va="bottom", fontsize=7.6, color="#2B6CB0", fontweight="bold")
    ax1.text(8.95, 12.85, "Super-totient breakout ($\\max|\\mathcal{G}| > |R^\\times|$)", ha="right", va="top", fontsize=7.6, color="#C53030", fontweight="bold")

    for i, (u, g) in enumerate(zip(units, maxg)):
        if g > u:
            ax1.text(g + 0.12, i - h / 2, f"+{g - u}", va="center", ha="left", fontsize=7.4, color="#C53030", fontweight="bold")

    ax1.set_yticks(y)
    ax1.set_yticklabels(short_labels, fontsize=7.6)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 9.2)
    ax1.set_xlabel("Number of slopes")
    ax1.set_title("(a) All 19 Composite-Order Rings ($|R| \\in \\{4,6,8,9\\}$; plus 4 primes)", fontweight="bold", fontsize=9.8)
    ax1.grid(axis="x", linestyle=":", alpha=0.5)
    ax1.legend(loc="upper right", frameon=True, fontsize=7.6)

    # Panel (b): Unit-difference 3-clique partition on F_3[eps]/(eps^2)
    ax2.set_xlim(-0.55, 2.55)
    ax2.set_ylim(-0.55, 2.75)
    for m0 in range(3):
        for m1 in range(3):
            forb = (m0 * m0 - 1) % 3
            if m1 == forb:
                ax2.scatter([m0], [m1], s=260, marker="x", color="#A0AEC0", linewidths=2.5, zorder=3)
                ax2.text(m0, m1 - 0.23, "bad", ha="center", va="top", fontsize=7.5, color="#718096")
            elif m1 == (forb + 1) % 3:
                ax2.scatter([m0], [m1], s=280, marker="o", color="#2F855A", edgecolor="#1A202C", linewidth=1.2, zorder=4)
            else:
                ax2.scatter([m0], [m1], s=280, marker="s", color="#DD6B20", edgecolor="#1A202C", linewidth=1.2, zorder=4)

    c1 = [(0, 0), (1, 1), (2, 1)]
    c2 = [(0, 1), (1, 2), (2, 2)]
    for i in range(3):
        for j in range(i + 1, 3):
            ax2.plot([c1[i][0], c1[j][0]], [c1[i][1], c1[j][1]], color="#2F855A", linewidth=1.8, alpha=0.85, zorder=2)
            ax2.plot([c2[i][0], c2[j][0]], [c2[i][1], c2[j][1]], color="#DD6B20", linewidth=1.8, linestyle="--", alpha=0.85, zorder=2)

    ax2.scatter([], [], s=85, marker="o", color="#2F855A", edgecolor="#1A202C", label=r"3-clique $K_1$ ($c=1$)")
    ax2.scatter([], [], s=85, marker="s", color="#DD6B20", edgecolor="#1A202C", label=r"3-clique $K_2$ ($c=2$)")
    ax2.scatter([], [], s=85, marker="x", color="#A0AEC0", linewidths=2.0, label=r"Forbidden $m_1 = m_0^2 - 1$")
    ax2.set_xticks([0, 1, 2])
    ax2.set_yticks([0, 1, 2])
    ax2.set_xlabel(r"Residue class $m_0 \in \mathbb{F}_3$ (distinct $m_0 \Leftrightarrow$ unit diff.)")
    ax2.set_ylabel(r"Nilpotent coordinate $m_1 \in \mathbb{F}_3$")
    ax2.set_title(r"(b) $\mathbb{F}_3[\varepsilon]/(\varepsilon^2)$: Two Disjoint 3-Cliques ($\omega_{\mathrm{unit}}=3 > 2$)", fontweight="bold", fontsize=9.8)
    ax2.grid(True, linestyle=":", alpha=0.45)
    ax2.legend(loc="upper center", ncol=1, fontsize=7.6, frameon=True)

    fig.tight_layout(pad=0.9)
    fig.savefig(FIG_DIR / "fig2_clique_breakout_and_coset_atlas.png", dpi=300)
    plt.close(fig)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.4), dpi=300)

    # Panel (a): Super-totient breakout ratio on R_0^k
    ks = np.arange(2, 9)
    styles = [
        (2, "#C53030", "o", r"$q=2$ ($\mathbb{F}_2^k$: $(2^k-1)/1$, hits $|R|-1$)"),
        (3, "#DD6B20", "s", r"$q=3$ ($R_0^k$ over $\mathbb{F}_3$)"),
        (4, "#2F855A", "^", r"$q=4$ ($R_0^k$ over $\mathbb{F}_4$)"),
        (5, "#2B6CB0", "D", r"$q=5$ ($R_0^k$ over $\mathbb{F}_5$)"),
    ]
    for q, col, mk, lbl in styles:
        ratios = [(q ** int(k) - (q - 1) ** (int(k) - 1)) / ((q - 1) ** int(k)) for k in ks]
        ax1.plot(ks, ratios, marker=mk, color=col, linewidth=2.0, markersize=5.5, label=lbl)

    ax1.axhline(1.0, color="#4A5568", linestyle="--", linewidth=1.2, label=r"Totient ceiling $|\mathcal{G}|/|R^\times| = 1$")
    ax1.set_yscale("log")
    ax1.set_xticks(ks)
    ax1.set_xlabel("Product power $k$ in $R_0^k$")
    ax1.set_ylabel(r"Breakout ratio $|\mathcal{G}_{R_0^k}(f)| / |(R_0^k)^\times|$ (log scale)")
    ax1.set_title(r"(a) Equal-Factor Super-Totient Breakout on $R_0^k$ (Thm. 1.3b)", fontweight="bold")
    ax1.grid(True, which="both", linestyle=":", alpha=0.45)
    ax1.legend(loc="upper left", fontsize=7.6, frameon=True)

    # Panel (b): Suite 4 F_q-algebra cross-projection excess across all 10 certified families
    s4 = DATA["suite4_fq_algebra_cross_projection"]
    labels = [
        r"$\mathbb{F}_4{\times}\mathbb{F}_2$", r"$\mathbb{F}_8{\times}\mathbb{F}_2$",
        r"$\mathbb{F}_{16}{\times}\mathbb{F}_2$", r"$\mathbb{F}_{16}{\times}\mathbb{F}_4$",
        r"$\mathbb{F}_9{\times}\mathbb{F}_3$", r"$\mathbb{F}_{27}{\times}\mathbb{F}_3$",
        r"$\mathbb{F}_{25}{\times}\mathbb{F}_5$",
        r"$\mathbb{F}_2[\varepsilon]/\varepsilon^2{\times}\mathbb{F}_2$",
        r"$\mathbb{F}_2[\varepsilon]/\varepsilon^3{\times}\mathbb{F}_2$",
        r"$\mathbb{F}_3[\varepsilon]/\varepsilon^2{\times}\mathbb{F}_3$"
    ]
    x = np.arange(len(s4))
    n1s = [r["N1"] for r in s4]
    excess = [r["super_totient_excess"] for r in s4]

    w = 0.38
    ax2.bar(x - w / 2, n1s, width=w, color="#90CDF4", edgecolor="#2B6CB0", linewidth=0.9, label=r"Guaranteed excess $N_1$ (Thm. 1.3c)")
    ax2.bar(x + w / 2, excess, width=w, color="#2B6CB0", edgecolor="#1A202C", linewidth=0.9, label=r"Exact excess $|\mathcal{G}(f)| - |R^\times|$")
    for i, ex in enumerate(excess):
        ax2.text(i + w / 2, ex + 0.25, f"+{ex}", ha="center", va="bottom", fontsize=7.5, color="#1A202C", fontweight="bold")

    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=32, ha="right", fontsize=7.7)
    ax2.set_ylim(0, max(excess) + 2.2)
    ax2.set_ylabel(r"Super-totient excess over $|R^\times|$")
    ax2.set_title(r"(b) Universal $\mathbb{F}_q$-Algebra Cross-Projection on $R_1 \times \mathbb{F}_q$ (Thm. 1.3c)", fontweight="bold")
    ax2.grid(axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", fontsize=7.8, frameon=True)

    fig.tight_layout(pad=0.9)
    fig.savefig(FIG_DIR / "fig3_super_totient_breakout_curves.png", dpi=300)
    plt.close(fig)


def main() -> int:
    make_fig1()
    make_fig2()
    make_fig3()
    print("[F33 FIGURES OK] Generated 3 publication-grade figures in", FIG_DIR)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
