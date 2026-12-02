#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF figures for Frontier F96
(ARR-2026-345T4SPZAQ8ECBJF): Integral 2-Forest Resistance Matrices Omega(G) = tau(G) R(G).
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

HERE = Path(__file__).resolve()
FIG_DIR = HERE.parent.parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.4,
    "ytick.labelsize": 8.4,
    "legend.fontsize": 8.0,
    "pdf.fonttype": 42,
})


def fig1_gromov_interlacing_duality() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Panel A: Interlacing diagram for Q_3 (N=8, tau=384, exp(K)=24, c=16)
    dual_q3 = [32, 96, 384, 768, 768, 768, 768]
    om_q3 = [32, 32, 96, 96, 384, 768, 768, 44544]
    xs_om = list(range(1, 9))
    xs_du = [i + 0.5 for i in range(1, 8)]

    ax1.plot(xs_om, [math.log10(v) for v in om_q3], "o-", color="#1f4e79", lw=1.8, markersize=6,
             label=r"$s_i(\Omega(Q_3))$ ($i=1,\dots,8$)")
    ax1.plot(xs_du, [math.log10(v) for v in dual_q3], "s--", color="#8b1e3f", lw=1.6, markersize=5.8,
             label=r"Dual $2\tau(Q_3)/s_{8-i}(L(Q_3))$")
    ax1.set_xlabel("Invariant-factor index $i$")
    ax1.set_ylabel(r"$\log_{10}$ invariant factor")
    ax1.set_title(r"(a) Critical-Group Interlacing Duality on $Q_3$ (Theorem 2.1)", fontweight="bold", pad=8)
    ax1.set_xticks(range(1, 9))
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(frameon=True, loc="upper left")

    # Panel B: Content sandwich s_1(Omega) in {c(G), 2c(G)} and F_2-rank {0, 2} dichotomy across 10 graphs
    labels = [r"$C_4$", r"$C_5$", r"$C_6$", r"$K_4$", r"$K_{2,3}$", r"$K_{3,3}$", r"$Q_3$", r"Dia", r"House", r"$W_6$"]
    ratios = [1, 2, 1, 2, 2, 1, 2, 1, 1, 1]  # s_1(Omega) / c(G) in {1, 2}
    colors = ["#2b6cb0" if r == 1 else "#c53030" for r in ratios]
    bars = ax2.bar(range(len(labels)), ratios, color=colors, edgecolor="#222222", lw=0.7)
    ax2.axhline(1.0, color="#2b6cb0", linestyle=":", lw=1.0)
    ax2.axhline(2.0, color="#c53030", linestyle=":", lw=1.0)
    ax2.set_xticks(range(len(labels)))
    ax2.set_xticklabels(labels, rotation=25)
    ax2.set_yticks([0, 1, 2])
    ax2.set_yticklabels(["0", r"$1\;(\mathrm{rank}_{\mathbb{F}_2}=2)$", r"$2\;(\mathrm{rank}_{\mathbb{F}_2}=0)$"])
    ax2.set_ylim(0, 2.55)
    ax2.set_ylabel(r"Ratio $s_1(\Omega(G)) / c(G)$")
    ax2.set_title(r"(b) Universal Content Sandwich & $\mathbb{F}_2$-Rank $\{0,2\}$ Dichotomy (Theorem 3.1)", fontweight="bold", pad=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    p1 = patches.Patch(facecolor="#2b6cb0", edgecolor="#222222", label=r"Odd regime ($\mathrm{rank}_{\mathbb{F}_2}(\tilde{\Omega})=2$)")
    p2 = patches.Patch(facecolor="#c53030", edgecolor="#222222", label=r"Even regime ($\mathrm{rank}_{\mathbb{F}_2}(\tilde{\Omega})=0$)")
    ax2.legend(handles=[p1, p2], loc="upper right", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_gromov_interlacing_duality.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_block_cut_resistance_ghh() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Panel A: Schematic of Strong Integral Resistance GHH Congruence (Theorem 4.1)
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 7)
    ax1.axis("off")
    ax1.set_title(r"(a) Block-Cut Tree Resistance Congruence (Theorem 4.1)", fontweight="bold", pad=8)

    box_a = dict(boxstyle="round,pad=0.35", edgecolor="#1f4e79", facecolor="#e8f1fa", lw=1.3)
    box_b = dict(boxstyle="round,pad=0.35", edgecolor="#1b6e4b", facecolor="#e6f6ee", lw=1.3)
    box_c = dict(boxstyle="round,pad=0.35", edgecolor="#8b1e3f", facecolor="#fdecef", lw=1.4)

    ax1.text(5.0, 6.1, r"Arbitrary block-cut gluing $G$ of $\{B_1, \dots, B_k\}$" + "\n" + r"$\Omega(G) = \tau(G) R(G),\quad \tau(G) = \prod_i \tau(B_i)$",
             ha="center", va="center", fontsize=8.8, bbox=box_a)
    ax1.annotate("", xy=(5.0, 4.65), xytext=(5.0, 5.45),
                 arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333"))
    ax1.text(5.2, 5.05, r"BFS unit-triangular $P \in \mathrm{SL}_N(\mathbb{Z})$", fontsize=8.0, color="#333333")
    ax1.text(5.0, 3.6,
             r"$P^T \Omega(G) P = \mathrm{Arrowhead}\!\left(0;\; \hat{d}_i;\; -2 \tau_{-i}\,\mathrm{adj}(L_{o_i}(B_i))\right)$"
             + "\n" + r"$\tau_{-i} = \prod_{j \neq i} \tau(B_j),\quad \hat{d}_i = \tau_{-i}\, d_{o_i}(B_i)$",
             ha="center", va="center", fontsize=8.5, bbox=box_b)
    ax1.annotate("", xy=(5.0, 2.2), xytext=(5.0, 2.95),
                 arrowprops=dict(arrowstyle="->", lw=1.5, color="#8b1e3f"))
    ax1.text(5.0, 1.3,
             r"Strong Integral Resistance GHH Invariance:"
             + "\n" + r"$\mathrm{GL}_N(\mathbb{Z})$-congruence class, $\mathrm{SNF}_{\mathbb{Z}}(\Omega(G))$, and $\det\Omega(G)$"
             + "\n" + r"depend SOLELY on $\{B_1, \dots, B_k\}$ (independent of tree & cut vertices)",
             ha="center", va="center", fontsize=8.4, bbox=box_c)

    # Panel B: Log10(|det Omega(G)|) across the 6 non-isomorphic GHH block-cut families (all attachments identical!)
    fams = [r"$C_4,C_4,K_2$" + "\n(3 gluings)", r"Dia, $C_4$" + "\n(2 orbits)", r"House, $C_3$" + "\n(3 orbits)",
            r"Dia, House" + "\n(3 pairs)", r"$K_4,C_3,K_2$" + "\n(3 gluings)", r"$C_5,C_3,K_2$" + "\n(3 gluings)"]
    # Exact |det Omega| values for each family (from block-cut formula)
    # Compute dynamically using exact integer math from block invariants:
    # Let's compute exact values right here cleanly!
    def det_ghh(blks_tau_quad_n):
        N_tot = 1 + sum(nb - 1 for _, _, nb in blks_tau_quad_n)
        tau_tot = 1
        for tb, _, _ in blks_tau_quad_n:
            tau_tot *= tb
        s_term = sum(((tau_tot // tb) ** 2) * qb for tb, qb, _ in blks_tau_quad_n)
        return (2 ** (N_tot - 2)) * (tau_tot ** (N_tot - 3)) * s_term

    # Block (tau, d0^T L0 d0, n):
    # K2: tau=1, d0=[1], L0=[1], q=1, n=2
    # C3: tau=3, d0=[2,2], L0=[[2,-1],[-1,2]], q=8, n=3
    # C4: tau=4, d0=[3,4,3], L0=[[2,-1,0],[-1,2,-1],[0,-1,2]], q=20, n=4
    # C5: tau=5, d0=[4,6,6,4], q=40, n=5
    # Dia: tau=8, det(Om)=-2176 = -4 * 8 * q => q = 68, n=4
    # House: tau=11, det(Om)=164560 = 8 * 121 * q => q = 170, n=5
    # K4: tau=16, det(Om)=-12288 = -4 * 16 * q => q = 192, n=4
    K2 = (1, 1, 2)
    C3 = (3, 8, 3)
    C4 = (4, 20, 4)
    C5 = (5, 40, 5)
    Dia = (8, 68, 4)
    House = (11, 170, 5)
    K4 = (16, 192, 4)
    dets = [
        det_ghh([C4, C4, K2]),
        det_ghh([Dia, C4]),
        det_ghh([House, C3]),
        det_ghh([Dia, House]),
        det_ghh([K4, C3, K2]),
        det_ghh([C5, C3, K2]),
    ]
    vals = [math.log10(d) for d in dets]
    cols = ["#2b6cb0", "#2f855a", "#d69e2e", "#c53030", "#6b46c1", "#dd6b20"]
    bars = ax2.barh(fams, vals, color=cols, edgecolor="#222222", lw=0.7)
    ax2.set_xlabel(r"$\log_{10} |\det \Omega(G)|$ (identical across all re-gluings)")
    ax2.set_title("(b) Exact Re-Gluing Invariance Across 17 Block-Cut Instances", fontweight="bold", pad=8)
    ax2.set_xlim(0, max(vals) * 1.18)
    ax2.grid(axis="x", linestyle="--", alpha=0.35)
    for bar, v in zip(bars, vals):
        ax2.text(v + 0.25, bar.get_y() + bar.get_height() / 2.0, f"{v:.2f}", va="center", ha="left", fontsize=8.1)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_block_cut_resistance_ghh.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_cycle_and_bipartite_snf() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))

    # Panel A: Three 2-adic residue classes for Cycles C_N (N = 4..20)
    ns_odd = [n for n in range(5, 21) if n % 2 == 1]
    ns_0m4 = [n for n in range(4, 21) if n % 4 == 0]
    ns_2m4 = [n for n in range(6, 21) if n % 4 == 2]

    ax1.semilogy(ns_odd, [(n * n * (n * n - 1)) // 6 for n in ns_odd], "o-", color="#c53030", lw=1.7,
                 label=r"$N$ odd: $s_N = N^2(N^2-1)/6$ ($s_{1..3}=2,2,2$)")
    ax1.semilogy(ns_0m4, [(n * n * (n * n - 1)) // 6 for n in ns_0m4], "s--", color="#1f4e79", lw=1.7,
                 label=r"$N \equiv 0\,(4)$: $s_N = N^2(N^2-1)/6$ ($s_{1..3}=1,1,8$)")
    ax1.semilogy(ns_2m4, [(n * n * (n * n - 1)) // 3 for n in ns_2m4], "^-", color="#1b6e4b", lw=1.7,
                 label=r"$N \equiv 2\,(4)$: $s_N = N^2(N^2-1)/3$ ($s_{1..3}=1,1,4$)")
    ax1.set_xlabel(r"Cycle order $N$")
    ax1.set_ylabel(r"Largest invariant factor $s_N(\Omega(C_N))$")
    ax1.set_title(r"(a) Three-Residue $2$-Adic Split of $\mathrm{SNF}_{\mathbb{Z}}(\Omega(C_N))$ (Theorem 5.1)", fontweight="bold", pad=8)
    ax1.grid(True, which="both", linestyle="--", alpha=0.35)
    ax1.legend(frameon=True, loc="lower right", fontsize=7.6)

    # Panel B: Scaled invariant-factor staircases for K_{a,a} (a = 2, 3, 4, 5)
    for a, col in [(2, "#2b6cb0"), (3, "#2f855a"), (4, "#d69e2e"), (5, "#c53030")]:
        snf_red = [1, 1] + [2 * a] * (2 * a - 4) + [2 * a * a, 2 * a * a * (4 * a - 3)]
        xs = [i / (len(snf_red) - 1) for i in range(len(snf_red))]
        ys = [math.log10(v) for v in snf_red]
        ax2.step(xs, ys, where="post", lw=1.8, color=col, label=rf"$K_{{{a},{a}}}$ ($N={2*a}$)")
    ax2.set_xlabel(r"Normalized index $(i - 1) / (N - 1)$")
    ax2.set_ylabel(r"$\log_{10}(s_i(\Omega(K_{a,a})) / a^{2a-4})$")
    ax2.set_title(r"(b) Reduced SNF Staircase of Balanced $K_{a,a}$ (Theorem 5.1)", fontweight="bold", pad=8)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(frameon=True, loc="upper left")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_cycle_and_bipartite_snf.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_gromov_interlacing_duality()
    fig2_block_cut_resistance_ghh()
    fig3_cycle_and_bipartite_snf()
    print("GENERATED_3_F96_FIGURES_OK")
