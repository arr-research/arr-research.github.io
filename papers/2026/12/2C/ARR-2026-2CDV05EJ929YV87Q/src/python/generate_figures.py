#!/usr/bin/env python3
"""
generate_figures.py — Deterministic 3-figure generator for AIRR Frontier F36
(ARR-2026-2CDV05EJ929YV87Q). Reads data/verification_summary.json and outputs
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
    "mathtext.fontset": "dejavusans",
    "font.size": 9.0,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.0,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.8,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(11.4, 4.9), dpi=300)
    ax.set_xlim(0, 11.4)
    ax.set_ylim(0, 4.9)
    ax.axis("off")

    ax.text(
        5.7, 4.62,
        "Universal Properness of Conference–Design Rank-5 Symmetric Jordan Schemes",
        ha="center", va="center", fontsize=12.0, fontweight="bold", color="#102542"
    )
    ax.text(
        5.7, 4.30,
        r"Complete dichotomy for $\mathcal{J}(G,\bar{G};N)$: forced commutation, Seidel-commutator kill-shot, four prime-parameterized families, and 2-WL fiber splitting",
        ha="center", va="center", fontsize=8.4, color="#334E68"
    )

    pillars = [
        (
            0.22, "#EBF4FF", "#2B6CB0",
            "PILLAR 1 — Theorem 1.1\nCharacterization & Commutation",
            r"Bipartite block partition on $2v$ vertices:" + "\n"
            r"$A_1 = \mathrm{diag}(G, \bar{G})$, $A_3 = \mathrm{offdiag}(N, N^T)$" + "\n\n"
            r"For any regular graph $G$ ($0<r<v-1$) and" + "\n"
            r"symmetric $(v,k,\lambda)$-design $N$ ($1\leq k\leq v-1$):" + "\n\n"
            r"$\mathcal{J}(G,\bar{G};N)$ is a rank-5 Jordan scheme" + "\n"
            r"$\Longleftrightarrow$ $G$ is a conference graph ($v\equiv 1\ (\mathrm{mod}\ 4)$)" + "\n"
            r"AND $GN = NG$ (forced by $\mathrm{tr}(N^T[G,N])=0$!)"
        ),
        (
            3.96, "#FFF5F5", "#C53030",
            "PILLAR 2 — Theorem 1.2\nComplete Properness Dichotomy",
            r"Let $K = [A_1, A_3] \in \mathrm{Skew}(\mathcal{A})$ have upper-right" + "\n"
            r"block $M = CN$, $MM^T = d(vI - J)$ ($d = k-\lambda$)." + "\n\n"
            r"$\bullet$ $v$ odd $\Rightarrow$ $A_{\mathrm{odd}}$ cannot split; $M = cE$ ($c\in\mathbb{Z}\setminus\{0\}$)." + "\n"
            r"$\bullet$ Off-diag: $c^2 \mid d$; Diag: $k_{\mathrm{even}} c^2 = d(v-1)$." + "\n"
            r"$\Rightarrow k_{\mathrm{even}} = (d/c^2)(v-1) \geq v - 1$!" + "\n\n"
            r"$\mathbf{2 \leq k \leq v-2}$: ALWAYS PROPER (zero exceptions!)" + "\n"
            r"$\mathbf{k \in \{1, v-1\}}$: IMPROPER (rank-6 assoc. scheme)"
        ),
        (
            7.70, "#F0FFF4", "#2F855A",
            "PILLAR 3 — Theorem 1.3\n4 Parametric Families & 2-WL Split",
            r"Prime-parameterized (conj. infinite) families:" + "\n"
            r"1. Chowla–Lehmer Biq. I: $p = 4a^2+1$ ($a\geq 3$)" + "\n"
            r"2. Hall–Lehmer Biq. II: $p = 4a^2+9$ ($a\geq 1$)" + "\n"
            r"3. Lehmer Octic I & II ($p=73,\ 26041,\dots$)" + "\n"
            r"4. Higher Singer $\mathrm{PG}(2d,q)$ ($2v = 2186, 5602, \dots$)" + "\n\n"
            r"Coherent closure $\mathrm{WL}_2(\mathcal{J})$ is inhomogeneous" + "\n"
            r"($\geq 2$ fibers) whenever $M$-multiset is not $\pm$-sym." + "\n"
            r"(proved across ALL 4 cyclotomic classes via $M_{0,0}$!)"
        ),
    ]

    for x0, fc, ec, title, body in pillars:
        box = patches.FancyBboxPatch(
            (x0, 0.22), 3.48, 3.80,
            boxstyle="round,pad=0.05,rounding_size=0.14",
            facecolor=fc, edgecolor=ec, linewidth=1.6
        )
        ax.add_patch(box)
        hdr = patches.FancyBboxPatch(
            (x0, 3.36), 3.48, 0.66,
            boxstyle="round,pad=0.05,rounding_size=0.12",
            facecolor=ec, edgecolor=ec, linewidth=1.0
        )
        ax.add_patch(hdr)
        ax.text(
            x0 + 1.74, 3.69, title,
            ha="center", va="center", fontsize=9.5, fontweight="bold", color="white"
        )
        ax.text(
            x0 + 0.14, 3.20, body,
            ha="left", va="top", fontsize=7.55, color="#1A202C", linespacing=1.46
        )

    fig.tight_layout(pad=0.25)
    fig.savefig(FIG_DIR / "fig1_jordan_dichotomy_architecture.png", dpi=300)
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=300)

    # Panel (a): Exact Seidel-commutator M row spectrum asymmetry on BiqI(37,9,2) and OctI(73,9,1)
    s3 = DATA["suite3_four_parametric_families"]["parametric_family_instances"]
    biq37 = [r for r in s3 if r["label"] == "BiqI(37,9,2)"][0]["M_row_spectrum"]
    oct73 = [r for r in s3 if r["label"] == "OctI(73,9,1)"][0]["M_row_spectrum"]

    vals_all = sorted({int(k) for k in biq37} | {int(k) for k in oct73})
    x = np.arange(len(vals_all))
    w = 0.37
    y37 = [biq37.get(str(v), 0) for v in vals_all]
    y73 = [oct73.get(str(v), 0) for v in vals_all]

    b1 = ax1.bar(x - w / 2, y37, width=w, color="#2B6CB0", edgecolor="#1A365D",
                 linewidth=0.8, label=r"BiqI $(37,9,2)$ ($2v=74$, peak $+9$ unique!)")
    b2 = ax1.bar(x + w / 2, y73, width=w, color="#2F855A", edgecolor="#1C4532",
                 linewidth=0.8, label=r"OctI $(73,9,1)$ ($2v=146$, peak $+9$ unique!)")
    for rect in b1:
        h = rect.get_height()
        if h > 0:
            ax1.text(rect.get_x() + rect.get_width() / 2, h + 0.5, f"{int(h)}",
                     ha="center", va="bottom", fontsize=7.2, color="#1A365D", fontweight="bold")
    for rect in b2:
        h = rect.get_height()
        if h > 0:
            ax1.text(rect.get_x() + rect.get_width() / 2, h + 0.5, f"{int(h)}",
                     ha="center", va="bottom", fontsize=7.2, color="#1C4532", fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"{v:+d}" if v != 0 else "0" for v in vals_all], fontsize=8.0)
    ax1.set_xlabel(r"Entry value $t$ in row 0 of Seidel commutator $M = CN$")
    ax1.set_ylabel("Multiplicity in row 0 of $M$")
    ax1.set_ylim(0, 32)
    ax1.set_title("(a) Asymmetric $M$-Spectrum Driving 2-WL Fiber Split", fontweight="bold", color="#102542")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", fontsize=7.4, frameon=True, framealpha=0.94)
    ax1.annotate(
        r"Unique $+9$ (no $-9$!)" + "\n" + r"$\Rightarrow$ splits $V_1, V_2$",
        xy=(len(vals_all) - 1, 1.8), xytext=(len(vals_all) - 3.3, 14.0),
        arrowprops=dict(arrowstyle="->", color="#C53030", lw=1.3),
        fontsize=7.6, fontweight="bold", color="#C53030",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#FFF5F5", edgecolor="#C53030", lw=0.9)
    )

    # Panel (b): Exact 2-WL Coherent Closure Rank & Fiber Dichotomy (Suite 2)
    s2 = DATA["suite2_exact_wl2_coherent_closure"]["wl2_closures"]
    lbl2 = [
        r"Paley(5)+$I_5$" + "\n" + r"($k=1$, $2v=10$)",
        r"Singer $(13,4,1)$" + "\n" + r"($2v=26$)",
        r"BiqI $(37,9,2)$" + "\n" + r"($2v=74$)",
        r"OctI $(73,9,1)$" + "\n" + r"($2v=146$)",
    ]
    ranks = [r["wl2_rank"] for r in s2]
    fibers = [r["num_fibers"] for r in s2]
    colors2 = ["#718096" if f == 1 else "#C53030" for f in fibers]
    x2 = np.arange(len(lbl2))
    bars2 = ax2.bar(x2, ranks, width=0.52, color=colors2, edgecolor="#1A202C", linewidth=0.9)
    ax2.axhline(5, color="#2B6CB0", linestyle="--", linewidth=1.1, label="Input Jordan rank (5)")
    for idx_b, (bar, rk, fb) in enumerate(zip(bars2, ranks, fibers)):
        tag = f"rank {rk}\n({fb} fiber: IMPROPER)" if fb == 1 else f"rank {rk}\n({fb} fibers: PROPER)"
        ax2.text(bar.get_x() + bar.get_width() / 2, rk + 0.9, tag,
                 ha="center", va="bottom", fontsize=7.3, fontweight="bold",
                 color="#2D3748" if fb == 1 else "#9B2C2C")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(lbl2, fontsize=7.6)
    ax2.set_ylabel(r"Exact 2-WL coherent closure rank $|\mathrm{WL}_2(\mathcal{J})|$")
    ax2.set_ylim(0, 44)
    ax2.set_title("(b) Exact 2-WL Closure: Improper Boundary vs. Proper Schemes", fontweight="bold", color="#102542")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    leg2 = [
        patches.Patch(facecolor="#718096", edgecolor="#1A202C", label=r"Improper boundary ($k=1$: rank 6, 1 fiber)"),
        patches.Patch(facecolor="#C53030", edgecolor="#1A202C", label=r"Proper ($2\leq k\leq v-2$: $\geq 2$ fibers)"),
    ]
    ax2.legend(handles=leg2, loc="upper left", fontsize=7.3, frameon=True, framealpha=0.94)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig2_seidel_spectrum_and_wl2_closure.png", dpi=300)
    plt.close(fig)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=300)

    # Panel (a): Certified Proper Schemes Across All 4 Parametric Families (log10 order 2v)
    s3 = DATA["suite3_four_parametric_families"]["parametric_family_instances"]
    fam_colors = {
        "Biquadratic I": "#2B6CB0",
        "Biquadratic II": "#319795",
        "Octic I": "#DD6B20",
        "Octic II": "#805AD5",
        "Singer PG(2,q)": "#718096",
        "Higher Singer PG(2d,q)": "#C53030",
    }
    labels = [r["label"] for r in s3]
    orders = [r["order_2v"] for r in s3]
    cols = [fam_colors[r["family"]] for r in s3]
    y = np.arange(len(labels))
    bars = ax1.barh(y, orders, height=0.62, color=cols, edgecolor="#1A202C", linewidth=0.8)
    ax1.set_xscale("log")
    for bar, row in zip(bars, s3):
        ax1.text(row["order_2v"] * 1.15, bar.get_y() + bar.get_height() / 2,
                 f"2v={row['order_2v']} (d={row['d']})",
                 va="center", ha="left", fontsize=7.0, fontweight="bold", color="#1A202C")
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=7.2)
    ax1.invert_yaxis()
    ax1.set_xlim(10, 1.5e6)
    ax1.set_xlabel("Scheme order $2v$ (log scale)")
    ax1.set_title("(a) Certified Proper Schemes Across 4 Parametric Families", fontweight="bold", color="#102542")
    ax1.grid(axis="x", linestyle="--", alpha=0.35)
    leg1 = [
        patches.Patch(facecolor="#2B6CB0", edgecolor="#1A202C", label="Biquadratic I ($4a^2+1$)"),
        patches.Patch(facecolor="#319795", edgecolor="#1A202C", label="Biquadratic II ($4a^2+9$)"),
        patches.Patch(facecolor="#DD6B20", edgecolor="#1A202C", label="Octic I ($8a^2+1$)"),
        patches.Patch(facecolor="#805AD5", edgecolor="#1A202C", label="Octic II ($8a^2+49$)"),
        patches.Patch(facecolor="#718096", edgecolor="#1A202C", label=r"Planar Singer $\mathrm{PG}(2,q)$"),
        patches.Patch(facecolor="#C53030", edgecolor="#1A202C", label=r"Higher Singer $\mathrm{PG}(2d,q)$"),
    ]
    ax1.legend(handles=leg1, loc="upper right", fontsize=6.6, frameon=True, framealpha=0.95)

    # Panel (b): Nonzero Cubic Moment |sum M_{ij}^3| (log10) Confirming Universal Inhomogeneity
    cubes = [abs(r["total_sum_M3"]) for r in s3]
    bars_c = ax2.barh(y, cubes, height=0.62, color=cols, edgecolor="#1A202C", linewidth=0.8)
    ax2.set_xscale("log")
    for bar, row, cv in zip(bars_c, s3, cubes):
        sgn = "+" if row["total_sum_M3"] > 0 else "-"
        exp = int(np.floor(np.log10(cv)))
        mant = cv / (10 ** exp)
        ax2.text(cv * 1.25, bar.get_y() + bar.get_height() / 2,
                 f"{sgn}{mant:.2f}e{exp}",
                 va="center", ha="left", fontsize=7.0, fontweight="bold", color="#1A202C")
    ax2.set_yticks(y)
    ax2.set_yticklabels(["" for _ in labels])
    ax2.invert_yaxis()
    ax2.set_xlim(1e2, 1e18)
    ax2.set_xlabel(r"Cubic asymmetry $|\sum_{i,j} M_{ij}^3| > 0$ (log scale)")
    ax2.set_title("(b) Exact Cubic Inhomogeneity Witness ($11/11$ Fiber-Split)", fontweight="bold", color="#102542")
    ax2.grid(axis="x", linestyle="--", alpha=0.35)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig3_parametric_families_and_cubic_asymmetry.png", dpi=300)
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"[F36 FIGURES OK] Generated 3 publication-grade figures in {FIG_DIR}")


if __name__ == "__main__":
    main()
