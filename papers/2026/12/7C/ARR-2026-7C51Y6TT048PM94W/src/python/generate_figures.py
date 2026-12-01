#!/usr/bin/env python3
"""
generate_figures.py — Deterministic 3-figure generator for AIRR Frontier F35
(ARR-2026-7C51Y6TT048PM94W). Reads data/verification_summary.json and outputs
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
    "font.size": 9.2,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.2,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "legend.fontsize": 8.0,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(11.4, 4.9), dpi=300)
    ax.set_xlim(0, 11.4)
    ax.set_ylim(0, 4.9)
    ax.axis("off")

    ax.text(
        5.7, 4.62,
        "Universal Super-Totient Breakout for Finite Commutative Ring Products",
        ha="center", va="center", fontsize=12.0, fontweight="bold", color="#102542"
    )
    ax.text(
        5.7, 4.30,
        r"Three universal constructions breaking $|\mathcal{G}_R(f)| \leq |R^\times|$ across equicharacteristic, binary-residue, and quotient-tower ring products",
        ha="center", va="center", fontsize=8.9, color="#334E68"
    )

    pillars = [
        (
            0.22, "#EBF4FF", "#2B6CB0",
            "PILLAR 1 — Theorem 1.1\nEquichar.-to-Local Coupled Flag",
            r"Equichar. local $(R_1, \mathfrak{m}_1)$ ($R_1/\mathfrak{m}_1 \cong \mathbb{F}_q$)" + "\n"
            r"$\times$ ANY local $(R_2, \mathfrak{m}_2)$ ($R_2/\mathfrak{m}_2 \cong \mathbb{F}_{q^m}$)" + "\n"
            r"$\times$ arbitrary cofactor $R_3$:" + "\n\n"
            r"1. Adapted flag basis $v_0=1, \dots, v_{e-1}$" + "\n"
            r"2. Couple top $x_0$ with residue coord. $y_0 \in \mathbb{F}_q$" + "\n"
            r"3. Case A ($\lambda(\bar{u}^{-1})=1$): all $|R_1|$ slopes" + "\n"
            r"   Case B ($\lambda(\bar{u}^{-1})\neq 1$): exact $|R_1^\times|$ slopes" + "\n\n"
            r"$\Rightarrow \pi_1(\mathcal{G}) = R_1$ and" + "\n"
            r"$|\mathcal{G}| \geq |R^\times| + q^{m-1}|\mathfrak{m}_1||\mathfrak{m}_2||R_3^\times| > |R^\times|$"
        ),
        (
            3.96, "#F0FFF4", "#2F855A",
            "PILLAR 2 — Theorem 1.2\nComplete Binary Classification",
            r"ANY local $(R_1, \mathfrak{m}_1)$ with $R_1/\mathfrak{m}_1 \cong \mathbb{F}_2$" + "\n"
            r"$\times$ ANY local $(R_2, \mathfrak{m}_2)$ with $R_2/\mathfrak{m}_2 \cong \mathbb{F}_{2^m}$" + "\n"
            r"(arbitrary char., chain/non-chain, Galois):" + "\n\n"
            r"1. Composition series $0=J_0<\dots<J_\ell=\mathfrak{m}_1$" + "\n"
            r"2. Nonlinear coupled flag shift on $R_1 \times R_2$" + "\n"
            r"3. Case A alone ($2^{m-1}|\mathfrak{m}_2|$ values of $b$)" + "\n"
            r"   gives all $2|\mathfrak{m}_1|$ slopes $a \in R_1$!" + "\n\n"
            r"$\Rightarrow \pi_1(\mathcal{G}) = R_1$ and" + "\n"
            r"$|\mathcal{G}| \geq |R^\times| + |\mathfrak{m}_1||\mathfrak{m}_2||R_3^\times| > |R^\times|$"
        ),
        (
            7.70, "#FFF5F5", "#C53030",
            "PILLAR 3 — Theorem 1.3\nRing-Quotient Swap Involution",
            r"ANY surjective ring map $\rho: R_2 \twoheadrightarrow R_1$" + "\n"
            r"between local rings (common residue $\mathbb{F}_q$)," + "\n"
            r"e.g. $\mathbb{Z}_{p^{e_2}} \twoheadrightarrow \mathbb{Z}_{p^{e_1}}$ or $\mathrm{GR}(p^{e_2},d)\twoheadrightarrow\mathrm{GR}(p^{e_1},d)$:" + "\n\n"
            r"1. $f(x, \sigma(\rho(y))+w) = (\rho(y), \sigma(x)+w)$" + "\n"
            r"2. Mod $\ker\rho$: $\det\binom{a\;\;1}{1\;\;\rho(b)} = a\rho(b)-1 \in R_1^\times$" + "\n"
            r"3. Lift $w \in \ker\rho$ via unit $(1+b) \in R_2^\times$" + "\n\n"
            r"$\Rightarrow \pi_1(\mathcal{G}) = R_1$, at least $((q-1)^2+1)$ cosets," + "\n"
            r"$|\mathcal{G}| \geq |R^\times| + |\mathfrak{m}_1||\mathfrak{m}_2||R_3^\times| > |R^\times|$"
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
            ha="center", va="center", fontsize=9.6, fontweight="bold", color="white"
        )
        ax.text(
            x0 + 0.14, 3.20, body,
            ha="left", va="top", fontsize=7.65, color="#1A202C", linespacing=1.48
        )

    fig.tight_layout(pad=0.25)
    fig.savefig(FIG_DIR / "fig1_universal_breakout_architecture.png", dpi=300)
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=300)

    # Panel (a): Suite 1 (Theorem 1.1) Equichar-to-Local Coupled Flag Breakouts
    s1 = DATA["suite1_equichar_to_local_coupled_flag"]["equichar_to_local_breakouts"]
    lbl1 = [
        r"$\mathbb{F}_2[\varepsilon]_2\times\mathbb{F}_4$",
        r"$\mathbb{F}_2[\varepsilon]_2\times\mathbb{Z}_4$",
        r"$\mathbb{F}_2[\varepsilon]_2\times\mathbb{Z}_8$",
        r"$\mathbb{F}_2[\varepsilon]_2\times\mathrm{GR}(4,2)$",
        r"$\mathbb{F}_2[\varepsilon]_3\times\mathbb{F}_4$",
        r"$\mathbb{F}_2[x,y]_2\times\mathbb{F}_4$",
        r"$\mathbb{F}_2[x,y]_2\times\mathrm{GR}(4,2)$",
        r"$\mathbb{F}_3[\varepsilon]_2\times\mathbb{F}_9$",
        r"$\mathbb{F}_3[\varepsilon]_2\times\mathbb{Z}_9$",
        r"$\mathbb{F}_2[\varepsilon]_2\times\mathbb{Z}_4\times\mathbb{F}_3$",
    ]
    u1 = [r["unit_count"] for r in s1]
    g1 = [r["actual_good_slopes"] for r in s1]
    x1 = np.arange(len(lbl1))
    w = 0.37
    b1u = ax1.bar(x1 - w / 2, u1, width=w, color="#A0AEC0", edgecolor="#2D3748",
                  linewidth=0.8, label=r"Totient baseline $|R^\times|$")
    b1g = ax1.bar(x1 + w / 2, g1, width=w, color="#2B6CB0", edgecolor="#1A365D",
                  linewidth=0.8, label=r"Coupled flag $|\mathcal{G}_R(f)|$ (all $\pi_1 = R_1$)")
    for rect in b1u:
        h = rect.get_height()
        ax1.text(rect.get_x() + rect.get_width() / 2, h + 1.2, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.0, color="#2D3748")
    for rect in b1g:
        h = rect.get_height()
        ax1.text(rect.get_x() + rect.get_width() / 2, h + 1.2, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.0, color="#1A365D", fontweight="bold")
    ax1.set_xticks(x1)
    ax1.set_xticklabels(lbl1, rotation=34, ha="right", fontsize=7.4)
    ax1.set_ylabel(r"Good slopes $|\mathcal{G}_R(f)|$ vs. $|R^\times|$")
    ax1.set_ylim(0, 92)
    ax1.set_title("(a) Equichar.-to-Local Coupled Flag (Thm. 1.1)", fontweight="bold", color="#102542")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", fontsize=7.5, frameon=True, framealpha=0.92)

    # Panel (b): Suite 2 (Theorem 1.2) Binary-Residue Mixed-Char Classification
    s2 = DATA["suite2_binary_residue_classification"]["binary_residue_breakouts"]
    lbl2 = [
        r"$\mathbb{Z}_4\times\mathbb{Z}_4$",
        r"$\mathbb{Z}_4\times\mathbb{Z}_8$",
        r"$\mathbb{Z}_4\times\mathbb{F}_4$",
        r"$\mathbb{Z}_4\times\mathbb{F}_2[\varepsilon]_2$",
        r"$\mathbb{Z}_4\times\mathrm{GR}(4,2)$",
        r"$\mathbb{Z}_8\times\mathbb{F}_4$",
        r"$\mathbb{F}_2[x,y]_2\times\mathbb{F}_4$",
        r"$\mathbb{Z}_4[x]_2\times\mathbb{F}_4$",
        r"$\mathbb{Z}_4[x]_2\times\mathrm{GR}(4,2)$",
        r"$\mathbb{Z}_4\times\mathbb{F}_4\times\mathbb{F}_3$",
    ]
    u2 = [r["unit_count"] for r in s2]
    g2 = [r["actual_good_slopes"] for r in s2]
    x2 = np.arange(len(lbl2))
    b2u = ax2.bar(x2 - w / 2, u2, width=w, color="#A0AEC0", edgecolor="#2D3748",
                  linewidth=0.8, label=r"Totient baseline $|R^\times|$")
    b2g = ax2.bar(x2 + w / 2, g2, width=w, color="#2F855A", edgecolor="#1C4532",
                  linewidth=0.8, label=r"Binary flag $|\mathcal{G}_R(f)|$ (all $\pi_1 = R_1$)")
    for rect in b2u:
        h = rect.get_height()
        ax2.text(rect.get_x() + rect.get_width() / 2, h + 1.1, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.0, color="#2D3748")
    for rect in b2g:
        h = rect.get_height()
        ax2.text(rect.get_x() + rect.get_width() / 2, h + 1.1, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.0, color="#1C4532", fontweight="bold")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(lbl2, rotation=34, ha="right", fontsize=7.4)
    ax2.set_ylabel(r"Good slopes $|\mathcal{G}_R(f)|$ vs. $|R^\times|$")
    ax2.set_ylim(0, 84)
    ax2.set_title("(b) Binary-Residue Mixed-Char. Breakout (Thm. 1.2)", fontweight="bold", color="#102542")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", fontsize=7.5, frameon=True, framealpha=0.92)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig2_coupled_flag_and_binary_breakouts.png", dpi=300)
    plt.close(fig)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=300)

    # Panel (a): Suite 3 (Theorem 1.3) Ring-Quotient Swap Breakout Ratio |G|/|R^*|
    s3 = DATA["suite3_quotient_swap_involution"]["quotient_swap_breakouts"]
    lbl3 = [
        r"$\mathbb{Z}_4 \times \mathbb{Z}_8$",
        r"$\mathbb{Z}_4 \times \mathbb{Z}_{16}$",
        r"$\mathbb{F}_3 \times \mathbb{Z}_9$",
        r"$\mathbb{Z}_9 \times \mathbb{Z}_{27}$",
        r"$\mathbb{F}_5 \times \mathbb{Z}_{25}$",
        r"$\mathbb{F}_4 \times \mathrm{GR}(4,2)$",
        r"$\mathrm{GR}(4,2) \times \mathrm{GR}(8,2)$",
        r"$\mathbb{F}_2[\varepsilon]_2 \times \mathbb{F}_2[\varepsilon]_3$",
        r"$\mathbb{Z}_4 \times \mathbb{Z}_4[x]_2$",
        r"$\mathbb{Z}_4 \times \mathbb{Z}_8 \times \mathbb{F}_3$",
    ]
    ratios = [r["actual_good_slopes"] / r["unit_count"] for r in s3]
    y3 = np.arange(len(lbl3))
    colors3 = ["#C53030" if r["q"] == 2 else ("#DD6B20" if r["q"] == 3 else "#805AD5") for r in s3]
    bars3 = ax1.barh(y3, ratios, height=0.62, color=colors3, edgecolor="#1A202C", linewidth=0.8)
    ax1.axvline(1.0, color="#2D3748", linestyle="--", linewidth=1.1, label=r"Totient ceiling ($1.0\times$)")
    for bar, row, rat in zip(bars3, s3, ratios):
        ax1.text(
            rat + 0.035, bar.get_y() + bar.get_height() / 2,
            f"{row['actual_good_slopes']}/{row['unit_count']} ({rat:.2f}x)",
            va="center", ha="left", fontsize=7.4, color="#1A202C", fontweight="bold"
        )
    ax1.set_yticks(y3)
    ax1.set_yticklabels(lbl3, fontsize=7.6)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 2.75)
    ax1.set_xlabel(r"Super-totient ratio $|\mathcal{G}_R(f)| / |R^\times| = 1 + 1/(q-1)^2$")
    ax1.set_title("(a) Ring-Quotient Swap Involutions (Thm. 1.3)", fontweight="bold", color="#102542")
    ax1.grid(axis="x", linestyle="--", alpha=0.35)
    leg3 = [
        patches.Patch(facecolor="#C53030", edgecolor="#1A202C", label=r"$q=2$ (2.00x)"),
        patches.Patch(facecolor="#DD6B20", edgecolor="#1A202C", label=r"$q=3$ (1.25x)"),
        patches.Patch(facecolor="#805AD5", edgecolor="#1A202C", label=r"$q\in\{4,5\}$"),
    ]
    ax1.legend(handles=leg3, loc="center right", fontsize=7.2, frameon=True, framealpha=0.95)

    # Panel (b): Complete Classification Census across Orders 2..32 (Cor. 1.4 & Suite 4)
    # Group exact counts of non-isomorphic commutative unital rings of order <= 32!
    # Wait: plot Suite 4 exact 30-ring non-local census for order <= 16 (by order: 4, 6, 8, 9, 10, 12, 14, 15, 16)
    orders = ["4", "6", "8", "9", "10", "12", "14", "15", "16"]
    rigid_by_ord = [0, 1, 0, 0, 1, 3, 1, 1, 0]     # sum = 7
    break_by_ord = [1, 0, 4, 1, 0, 1, 0, 0, 16]    # sum = 23
    x4 = np.arange(len(orders))
    ax2.bar(x4, rigid_by_ord, width=0.58, color="#2B6CB0", edgecolor="#1A365D",
            linewidth=0.85, label="Coprime-char. rigid (7 rings)")
    ax2.bar(x4, break_by_ord, bottom=rigid_by_ord, width=0.58, color="#C53030", edgecolor="#742A2A",
            linewidth=0.85, label="Same-char. breakout (23/23 certified!)")
    for idx_o, (rv, bv) in enumerate(zip(rigid_by_ord, break_by_ord)):
        tot = rv + bv
        if tot > 0:
            ax2.text(idx_o, tot + 0.35, f"{tot}", ha="center", va="bottom",
                     fontsize=8.0, fontweight="bold", color="#1A202C")
    ax2.set_xticks(x4)
    ax2.set_xticklabels([f"$|R|={o}$" for o in orders], fontsize=7.8)
    ax2.set_ylabel("Non-local commutative unital rings")
    ax2.set_ylim(0, 19.0)
    ax2.set_title(r"(b) Complete Order $\leq 16$ Product Census (30/30 Resolved)", fontweight="bold", color="#102542")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", fontsize=7.6, frameon=True, framealpha=0.94)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig3_quotient_swap_and_order16_census.png", dpi=300)
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"[F35 FIGURES OK] Generated 3 publication-grade figures in {FIG_DIR}")


if __name__ == "__main__":
    main()
