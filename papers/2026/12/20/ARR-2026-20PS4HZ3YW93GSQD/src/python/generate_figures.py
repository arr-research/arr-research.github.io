#!/usr/bin/env python3
"""
generate_figures.py — Deterministic 3-figure generator for AIRR Frontier F34
(ARR-2026-20PS4HZ3YW93GSQD). Reads data/verification_summary.json and outputs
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
    "xtick.labelsize": 8.2,
    "ytick.labelsize": 8.2,
    "legend.fontsize": 8.2,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(11.4, 4.9), dpi=300)
    ax.set_xlim(0, 11.4)
    ax.set_ylim(0, 4.9)
    ax.axis("off")

    ax.text(
        5.7, 4.62,
        "Balanced-Slope Equidistribution & Complete Coprime-Characteristic Rigidity",
        ha="center", va="center", fontsize=12.0, fontweight="bold", color="#102542"
    )
    ax.text(
        5.7, 4.30,
        r"Exact divisibility threshold $q \nmid |S|$ vs. $q \mid |S|$ governing local balanced slopes, coprime products, and mixed-characteristic breakouts",
        ha="center", va="center", fontsize=9.0, color="#334E68"
    )

    pillars = [
        (
            0.22, "#EBF4FF", "#2B6CB0",
            "PILLAR 1 — Theorem 1.1\nExact Divisibility Threshold",
            r"Any local ring $(R_1, \mathfrak{m}_1)$, $R_1/\mathfrak{m}_1 \cong \mathbb{F}_q$," + "\n"
            r"any finite set $S \neq \emptyset$, any $\phi: R_1 \times S \to R_1$." + "\n\n"
            r"$\mathbf{q \nmid |S|}$ (Top-Down Multiplicity Descent):" + "\n"
            r"  1. Weighted Radon: $q\,n_{a,b} = |\mathfrak{m}_1||S|$" + "\n"
            r"  2. Nested pigeonhole: $0=J_0<\dots<J_\ell=\mathfrak{m}_1$" + "\n"
            r"  3. Descent $i=\ell \to 0$: $q\,M_{\bar{a}_0}^{(0)}(\{z\}) = |S|$ ($\bot$)" + "\n"
            r"  $\Rightarrow \max_\phi\, |\mathcal{B}_{R_1,S}(\phi)| = |R_1^\times|$" + "\n\n"
            r"$\mathbf{q \mid |S|}$ (Composition-Flag Shift):" + "\n"
            r"  $\mathcal{B}_{R_1,S}(\phi) = R_1 \Rightarrow \max_\phi\, |\mathcal{B}| = |R_1| > |R_1^\times|$"
        ),
        (
            3.96, "#F0FFF4", "#2F855A",
            "PILLAR 2 — Theorem 1.2\nComplete Coprime Rigidity",
            r"Any finite ring $R \cong R_1 \times \cdots \times R_k$" + "\n"
            r"with $q_i \nmid |R|/|R_i|$ (e.g. distinct residue chars.):" + "\n\n"
            r"(a) Universal Totient Rigidity (all local factors):" + "\n"
            r"  $|\pi_i(\mathcal{G}_R(f))| \leq |R_i^\times|$ for every $i = 1,\dots,k$" + "\n"
            r"  $\Rightarrow |\mathcal{G}_R(f)| \leq |R_1^\times|\cdots|R_k^\times| = |R^\times|$" + "\n"
            r"  (covers Galois, non-chain, mixed-char. rings)" + "\n\n"
            r"(b) Exact Unit-Difference Clique Number:" + "\n"
            r"  Vandermonde barrier on $\mathbb{Z}_{p_i^{e_i}}$ (Prop. 3.1)" + "\n"
            r"  $\max_f\,\omega_{\mathrm{unit}} = \min(\{p_i-1\}\cup\{q_j-1\}\cup\{q_\ell\})$"
        ),
        (
            7.70, "#FFF5F5", "#C53030",
            "PILLAR 3 — Theorem 1.3\nAsymmetric vs. Residue-Swap",
            r"Direct products $R = R_1 \times R_2$ sharing char. $p$" + "\n"
            r"with $(R_1, \mathfrak{m}_1)$ local, $R_1/\mathfrak{m}_1 \cong \mathbb{F}_{q_1}$:" + "\n\n"
            r"(a) Asymmetric Rigidity ($q_1 \nmid |R_2|$):" + "\n"
            r"  $|\pi_1(\mathcal{G}_R(f))| \leq |R_1^\times|$, $|\mathcal{G}_R(f)| \leq |R_1^\times||R_2|$" + "\n"
            r"  (e.g. $\mathbb{F}_8 \times \mathbb{F}_4$: $|\pi_1| \leq 7$, $|\mathcal{G}| \leq 28$)" + "\n\n"
            r"(b) Universal Residue-Swap Breakout:" + "\n"
            r"  $R_1 = \mathbb{F}_q$, factor $(R_2',\mathfrak{m}_2')$ with residue $\mathbb{F}_{q^m}$:" + "\n"
            r"  $\pi_1(\mathcal{G}) = \mathbb{F}_q$ and $|\mathcal{G}| \geq |R^\times| + q^{m-1}|\mathfrak{m}_2'||(R_2'')^\times|$" + "\n"
            r"  (equichar. AND mixed-char.: $\mathbb{F}_2\times\mathbb{Z}_4$, $\mathbb{F}_2\times\mathrm{GR}(4,2)$)"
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
            ha="center", va="center", fontsize=9.8, fontweight="bold", color="white"
        )
        ax.text(
            x0 + 0.14, 3.20, body,
            ha="left", va="top", fontsize=7.8, color="#1A202C", linespacing=1.50
        )

    fig.tight_layout(pad=0.25)
    fig.savefig(FIG_DIR / "fig1_balanced_slope_phase_architecture.png", dpi=300)
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5), dpi=300)

    # Panel (a): Theorem 1.1 Exact Divisibility Phase Jump across 10 Local Rings
    s1b = DATA["suite1_balanced_slope_divisibility_threshold"]["universal_flag_shift_breakouts"]
    labels1 = [
        r"$\mathbb{F}_2$", r"$\mathbb{F}_3$", r"$\mathbb{Z}_4$", r"$\mathbb{Z}_8$",
        r"$\mathbb{Z}_9$", r"$\mathbb{F}_2[\varepsilon]/(\varepsilon^2)$",
        r"$\mathbb{F}_2[\varepsilon]/(\varepsilon^3)$", r"$\mathbb{F}_2[x,y]/(x,y)^2$",
        r"$\mathbb{Z}_4[x]/(2x,x^2)$", r"$\mathrm{GR}(4,2)$"
    ]
    u_counts = [row["unit_count"] for row in s1b]
    full_counts = [row["balanced_slopes"] for row in s1b]
    x = np.arange(len(labels1))
    w = 0.37

    b1 = ax1.bar(x - w / 2, u_counts, width=w, color="#2B6CB0", edgecolor="#1A365D",
                 linewidth=0.8, label=r"Rigid ceiling $|R_1^\times|$ ($q \nmid |S|$)")
    b2 = ax1.bar(x + w / 2, full_counts, width=w, color="#E53E3E", edgecolor="#742A2A",
                 linewidth=0.8, label=r"Flag-shift $|\mathcal{B}| = |R_1|$ ($q \mid |S|$)")

    for rect in b1:
        h = rect.get_height()
        ax1.text(rect.get_x() + rect.get_width() / 2, h + 0.32, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.4, color="#1A365D", fontweight="bold")
    for rect in b2:
        h = rect.get_height()
        ax1.text(rect.get_x() + rect.get_width() / 2, h + 0.32, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.4, color="#9B2C2C", fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels1, rotation=32, ha="right", fontsize=7.7)
    ax1.set_ylabel(r"Max balanced slopes $|\mathcal{B}_{R_1, S}(\phi)|$")
    ax1.set_ylim(0, 18.8)
    ax1.set_title("(a) Exact Divisibility Phase Transition (Thm. 1.1)", fontweight="bold", color="#102542")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Theorem 1.2 Exact Unit-Difference Clique Numbers on 10 Coprime Products
    s2 = DATA["suite2_coprime_rigidity_and_exact_clique"]["coprime_product_certificates"]
    labels2 = [
        r"$\mathbb{Z}_4 \times \mathbb{F}_3$",
        r"$\mathbb{F}_2[\varepsilon]_2 \times \mathbb{F}_3$",
        r"$\mathbb{F}_4 \times \mathbb{F}_3$",
        r"$\mathbb{F}_2[\varepsilon]_3 \times \mathbb{F}_3$",
        r"$\mathbb{F}_2[x,y]_2 \times \mathbb{F}_3$",
        r"$\mathbb{F}_2[\varepsilon]_2 \times \mathbb{F}_3[\delta]_2$",
        r"$\mathbb{F}_3[\varepsilon]_2 \times \mathbb{F}_4$",
        r"$\mathbb{F}_3[\varepsilon]_2 \times \mathbb{F}_5$",
        r"$\mathbb{F}_2[\varepsilon]_2 \times \mathbb{Z}_9$",
        r"$\mathrm{GR}(4,2) \times \mathbb{F}_3$",
    ]
    clq_vals = [row["omega_unit"] for row in s2]
    colors2 = [
        "#718096" if row["ring"].startswith("Z_4")
        else ("#D69E2E" if row["ring"].startswith("GR") else "#2F855A")
        for row in s2
    ]
    y2 = np.arange(len(labels2))
    bars2 = ax2.barh(y2, clq_vals, height=0.62, color=colors2, edgecolor="#1A202C", linewidth=0.8)
    for bar, row in zip(bars2, s2):
        w_val = bar.get_width()
        ax2.text(
            w_val + 0.08, bar.get_y() + bar.get_height() / 2,
            f"$\\omega = {int(w_val)}$  ($|\\mathcal{{G}}| = |R^\\times| = {row['unit_count']}$)",
            va="center", ha="left", fontsize=7.6, color="#1A202C"
        )

    ax2.set_yticks(y2)
    ax2.set_yticklabels(labels2, fontsize=7.9)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 5.45)
    ax2.set_xticks([0, 1, 2, 3])
    ax2.set_xlabel(r"Certified unit-difference clique size $\omega_{\mathrm{unit}}(\mathcal{G}_R(f))$")
    ax2.set_title("(b) Coprime Products: Rigidity & Clique Size (Thm. 1.2)", fontweight="bold", color="#102542")
    ax2.grid(axis="x", linestyle="--", alpha=0.35)

    # Compact legend patches placed cleanly in upper right (clear of all bar labels)
    leg_patches = [
        patches.Patch(facecolor="#718096", edgecolor="#1A202C", label=r"$\mathbb{Z}_{p^e}$ barrier ($p-1$)"),
        patches.Patch(facecolor="#2F855A", edgecolor="#1A202C", label=r"Equichar./field exact $\max\,\omega_{\mathrm{unit}}$"),
        patches.Patch(facecolor="#D69E2E", edgecolor="#1A202C", label=r"$\mathrm{GR}(4,2)\times\mathbb{F}_3$ ($\mathrm{id}$ lower bd.)"),
    ]
    ax2.legend(handles=leg_patches, loc="upper right", fontsize=7.1, frameon=True, framealpha=0.94)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig2_divisibility_threshold_and_coprime_cliques.png", dpi=300)
    plt.close(fig)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5), dpi=300)

    # Panel (a): Theorem 1.3(a) Asymmetric Projection Coverage (normalized |pi_i| / |R_i|)
    s3_ex = DATA["suite3_asymmetric_projection_rigidity"]["exhaustive_F4_x_F2"]
    s3_lin = DATA["suite3_asymmetric_projection_rigidity"]["seeded_linear_audits"]

    ring_lbls = [
        r"$\mathbb{F}_4 \times \mathbb{F}_2$" + "\n(exhaustive)",
        r"$\mathbb{F}_8 \times \mathbb{F}_2$" + "\n" + r"(seeded $\mathrm{GL}_4$)",
        r"$\mathbb{F}_8 \times \mathbb{F}_4$" + "\n" + r"(seeded $\mathrm{GL}_5$)",
        r"$\mathbb{F}_9 \times \mathbb{F}_3$" + "\n" + r"(seeded $\mathrm{GL}_3$)",
    ]
    pi1_frac = [
        s3_ex["max_pi1"] / 4.0,
        s3_lin[0]["max_pi1_seen"] / 8.0,
        s3_lin[1]["max_pi1_seen"] / 8.0,
        s3_lin[2]["max_pi1_seen"] / 9.0,
    ]
    pi2_frac = [
        s3_ex["max_pi2"] / 2.0,
        s3_lin[0]["max_pi2_seen"] / 2.0,
        s3_lin[1]["max_pi2_seen"] / 4.0,
        s3_lin[2]["max_pi2_seen"] / 3.0,
    ]
    pi1_txt = ["3/4", "7/8", "7/8", "8/9"]
    pi2_txt = ["2/2", "2/2", "4/4", "3/3"]

    x1 = np.arange(len(ring_lbls))
    w1 = 0.34
    bars_a1 = ax1.bar(x1 - w1 / 2, pi1_frac, width=w1, color="#2B6CB0", edgecolor="#1A365D",
                      linewidth=0.85, label=r"Factor 1 ($q_1 \nmid |R_2|$): $|\pi_1(\mathcal{G})| / |R_1| \leq 1 - 1/q_1$")
    bars_a2 = ax1.bar(x1 + w1 / 2, pi2_frac, width=w1, color="#DD6B20", edgecolor="#7B341E",
                      linewidth=0.85, label=r"Factor 2 ($q_2 \mid |R_1|$): $|\pi_2(\mathcal{G})| / |R_2| = 1$ (breakout)")

    for rect, txt in zip(bars_a1, pi1_txt):
        ax1.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 0.025, txt,
                 ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#1A365D")
    for rect, txt in zip(bars_a2, pi2_txt):
        ax1.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 0.025, txt,
                 ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#9C4221")

    ax1.axhline(1.0, color="#718096", linestyle=":", linewidth=1.0)
    ax1.set_xticks(x1)
    ax1.set_xticklabels(ring_lbls, fontsize=8.1)
    ax1.set_ylim(0, 1.24)
    ax1.set_ylabel(r"Normalized projection coverage $|\pi_i(\mathcal{G})| / |R_i|$")
    ax1.set_title("(a) Asymmetric Same-Char. Projection Rigidity (Thm. 1.3(a))", fontweight="bold", color="#102542")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="lower right", fontsize=7.5, frameon=True, framealpha=0.94)

    # Panel (b): Theorem 1.3(b) Universal Residue-Swap Breakout across 10 Rings
    s4 = DATA["suite4_universal_residue_swap_breakout"]["residue_swap_breakouts"]
    labels4 = [
        r"$\mathbb{F}_2 \times \mathbb{F}_2$",
        r"$\mathbb{F}_2 \times \mathbb{Z}_4$*",
        r"$\mathbb{F}_2 \times \mathbb{Z}_8$*",
        r"$\mathbb{F}_2 \times \mathbb{Z}_4[x]_2$*",
        r"$\mathbb{F}_2 \times \mathrm{GR}(4,2)$*",
        r"$\mathbb{F}_3 \times \mathbb{Z}_9$*",
        r"$\mathbb{F}_2 \times \mathbb{F}_4$",
        r"$\mathbb{F}_2 \times \mathbb{F}_2[\varepsilon]_2$",
        r"$\mathbb{F}_3 \times \mathbb{F}_9$",
        r"$\mathbb{F}_2 \times \mathbb{Z}_4 \times \mathbb{F}_3$*",
    ]
    units4 = [row["unit_count"] for row in s4]
    actual4 = [row["actual_good_slopes"] for row in s4]
    x4 = np.arange(len(labels4))
    w4 = 0.37

    b4u = ax2.bar(x4 - w4 / 2, units4, width=w4, color="#A0AEC0", edgecolor="#2D3748",
                  linewidth=0.8, label=r"Totient baseline $|R^\times|$")
    b4g = ax2.bar(x4 + w4 / 2, actual4, width=w4, color="#C53030", edgecolor="#742A2A",
                  linewidth=0.8, label=r"Residue-swap $|\mathcal{G}_R(f)|$ (all $\pi_1 = \mathbb{F}_q$)")

    for rect in b4u:
        h = rect.get_height()
        ax2.text(rect.get_x() + rect.get_width() / 2, h + 0.35, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.2, color="#2D3748")
    for rect in b4g:
        h = rect.get_height()
        ax2.text(rect.get_x() + rect.get_width() / 2, h + 0.35, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.2, color="#9B2C2C", fontweight="bold")

    ax2.set_xticks(x4)
    ax2.set_xticklabels(labels4, rotation=32, ha="right", fontsize=7.7)
    ax2.set_ylabel(r"Good slopes $|\mathcal{G}_R(f)|$ vs. $|R^\times|$")
    ax2.set_ylim(0, 24.0)
    ax2.set_title("(b) Residue-Swap Breakout (* = mixed char., Thm. 1.3(b))", fontweight="bold", color="#102542")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", fontsize=7.6, frameon=True, framealpha=0.92)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig3_asymmetric_projection_and_residue_swap_breakout.png", dpi=300)
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"[F34 FIGURES OK] Generated 3 publication-grade figures in {FIG_DIR}")


if __name__ == "__main__":
    main()
