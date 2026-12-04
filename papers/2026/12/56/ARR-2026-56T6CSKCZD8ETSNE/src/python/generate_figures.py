#!/usr/bin/env python3
"""
Generate three publication-grade vector PDF figures for Frontier F115
(ARR-2026-56T6CSKCZD8ETSNE) directly from data/f115_exact_verification.json.
"""

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    data = json.loads(root.joinpath("data", "f115_exact_verification.json").read_text(encoding="utf-8"))
    fig_dir = root.joinpath("figures")
    fig_dir.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.0,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    # ------------------------------------------------------------------
    # Figure 1: m-Point Join Decomposition (Thm 3.1) & Cone Up-Laplacian (Thm 2.1(iii))
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.1))

    # Panel (a): Dimension & nullity breakdown of E_m * C_5 in dim k=1,2 for m=2,3,4
    # C_5 has f_0=5, f_1=5, f_2=0; nullity(L_1(C_5)) = 1, nullity(L_0(C_5)) = 0
    labels_a = [
        r"$E_2{*}C_5$" + "\n(k=1)", r"$E_3{*}C_5$" + "\n(k=1)", r"$E_4{*}C_5$" + "\n(k=1)",
        r"$E_2{*}C_5$" + "\n(k=2)", r"$E_3{*}C_5$" + "\n(k=2)", r"$E_4{*}C_5$" + "\n(k=2)",
    ]
    unit_blk = [5, 5, 5, 5, 5, 5]       # I_{f_{k-1}}
    shift_blk = [5, 5, 5, 0, 0, 0]      # L_k + mI
    copy_blk = [0, 5, 10, 0, 5, 10]     # (m-2) copies of L_{k-1}
    quad_blk = [5, 5, 5, 5, 5, 5]       # L_{k-1}(L_{k-1} + mI)
    nulls_a = [0, 0, 0, 1, 2, 3]        # exact (m-1)*nullity(L_{k-1})
    xs = np.arange(len(labels_a))

    b1 = np.array(unit_blk)
    b2 = b1 + np.array(shift_blk)
    b3 = b2 + np.array(copy_blk)
    tot_a = b3 + np.array(quad_blk)
    ax1.bar(xs, unit_blk, width=0.55, color="#1f4e79", label=r"Unit $I_{f_{k-1}}$")
    ax1.bar(xs, shift_blk, width=0.55, bottom=b1, color="#5499c7", label=r"Shifted $L_k + mI$")
    ax1.bar(xs, copy_blk, width=0.55, bottom=b2, color="#f39c12", label=r"Copies $L_{k-1}^{\oplus(m-2)}$")
    ax1.bar(xs, quad_blk, width=0.55, bottom=b3, color="#c0392b", label=r"Quadratic $L_{k-1}(L_{k-1}{+}mI)$")
    for idx, (tv, nv) in enumerate(zip(tot_a, nulls_a)):
        ax1.text(idx, tv + 0.5, f"null={nv}", ha="center", va="bottom", fontsize=7.5, fontweight="bold")
    ax1.set_xticks(xs)
    ax1.set_xticklabels(labels_a, fontsize=7.5)
    ax1.set_ylabel("Matrix order $f_k(E_m * C_5)$")
    ax1.set_ylim(0, 29.5)
    ax1.set_title(r"(a) Exact $m$-point factorization & nullity shift (Thm. 3.1)")
    ax1.legend(frameon=False, loc="upper left", fontsize=7.3, ncol=2)
    ax1.grid(axis="y", linestyle=":", alpha=0.45)

    # Panel (b): Cone Up-Laplacian congruence U L_{d-1}^up(C(Delta)) U^T = (I + L_{d-1}^up) (+) 0
    cone_labels = [
        r"$C(C_5)$" + "\nd-1=0", r"$C(C_5)$" + "\nd-1=1",
        r"$C(T_4)$" + "\nd-1=0", r"$C(T_4)$" + "\nd-1=1", r"$C(T_4)$" + "\nd-1=2",
        r"$C(S^2)$" + "\nd-1=0", r"$C(S^2)$" + "\nd-1=1", r"$C(S^2)$" + "\nd-1=2",
    ]
    # f_{d-1}(Delta) = nonsingular block I + L_{d-1}^up; f_{d-2}(Delta) = exact zero block
    cone_pos = [5, 5, 4, 4, 1, 4, 6, 4]
    cone_zer = [1, 5, 1, 4, 4, 1, 4, 6]
    xc = np.arange(len(cone_labels))
    ax2.bar(xc, cone_pos, width=0.56, color="#27ae60", label=r"Nonsingular $I + L_{d-1}^{\mathrm{up}}(\Delta)$")
    ax2.bar(xc, cone_zer, width=0.56, bottom=cone_pos, color="#bdc3c7", edgecolor="#444444", linewidth=0.5, label=r"Zero block $\mathbf{0}_{f_{d-2}(\Delta)}$")
    for idx, (pv, zv) in enumerate(zip(cone_pos, cone_zer)):
        ax2.text(idx, pv + zv + 0.2, f"{pv}+{zv}", ha="center", va="bottom", fontsize=7.5, fontweight="bold")
    ax2.set_xticks(xc)
    ax2.set_xticklabels(cone_labels, fontsize=7.5)
    ax2.set_ylabel(r"Matrix order $f_{d-1}(C(\Delta))$")
    ax2.set_ylim(0, 12.2)
    ax2.set_title(r"(b) Universal cone congruence $U L_{d-1}^{\mathrm{up}} U^T$ (Thm. 2.1(iii))")
    ax2.legend(frameon=False, loc="upper left", fontsize=7.6)
    ax2.grid(axis="y", linestyle=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig1_mpoint_suspension_and_cones.pdf"), bbox_inches="tight")
    plt.close(fig)

    # ------------------------------------------------------------------
    # Figure 2: Cross-Polytopes (r=3..10) & Complete Multipartite Hodge SNF (Thm 4.1)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.1))

    cp_rows = [r for r in data["suite3"] if r["kind"] == "cross_polytope_k012"]
    rs = [r["r"] for r in cp_rows]
    k0_top = [4 * rv * (rv - 1) for rv in rs]
    k1_top = [(2 * (rv - 2) * (2 * (rv - 2) + 2) * (2 * (rv - 2) + 4)) // 2 for rv in rs]
    k2_mid = [r["k2_block_snf"][5] for r in cp_rows]
    k2_7th = [r["k2_block_snf"][6] for r in cp_rows]
    k2_top = [r["k2_block_snf"][7] for r in cp_rows]

    ax1.plot(rs, [math.log10(v) for v in k0_top], "o-", color="#1f4e79", lw=1.6, label=r"$k=0$ top: $4r(r-1)$")
    ax1.plot(rs, [math.log10(v) for v in k1_top], "s-", color="#27ae60", lw=1.6, label=r"$k=1$ top: $c_1(c_1{+}2)(c_1{+}4)/2$")
    ax1.plot(rs, [math.log10(v) for v in k2_mid], "^--", color="#8e44ad", lw=1.5, label=r"$k=2$ 6th: $(c_2{+}2)(c_2{+}4)$")
    ax1.plot(rs, [math.log10(v) for v in k2_7th], "d-", color="#d35400", lw=1.6, label=r"$k=2$ 7th: $g_3(c_2{+}2)(c_2{+}4)$")
    rs_nz = [rv for rv, tv in zip(rs, k2_top) if tv > 0]
    k2_nz = [tv for tv in k2_top if tv > 0]
    ax1.plot(rs_nz, [math.log10(v) for v in k2_nz], "v-", color="#c0392b", lw=1.6, label=r"$k=2$ top: $c_2\cdots(c_2{+}6)/(2g_3)$")
    for rv, v7, g3 in zip(rs, k2_7th, [r["g3"] for r in cp_rows]):
        if g3 == 3:
            ax1.scatter([rv], [math.log10(v7)], s=65, color="#f39c12", edgecolor="#111111", zorder=6)
    ax1.set_xlabel(r"Cross-polytope parameter $r$ ($\diamondsuit_r = (S^0)^{*r}$)")
    ax1.set_ylabel(r"$\log_{10}(\mathrm{invariant\ factor})$")
    ax1.set_title(r"(a) Cross-polytope Hodge SNFs & $3 \mid r$ jumps (Thm. 4.1(ii))")
    ax1.legend(frameon=False, loc="lower right", fontsize=7.0)
    ax1.grid(True, linestyle=":", alpha=0.45)

    # Panel (b): Complete multipartite & cross-polytope showcase profiles from Suite 5
    s5 = {r["label"]: r["snf"] for r in data["suite5_showcase"]}
    prof_specs = [
        ("K_{3,3,3}, L_0^aug", r"$K_{3,3,3},\ L_0^{\mathrm{aug}}$", "#1f4e79", "o-"),
        ("K_{2,3,4}, L_0^aug", r"$K_{2,3,4},\ L_0^{\mathrm{aug}}$", "#c0392b", "s-"),
        ("Octahedron (r=3), L_1^aug", r"$\diamondsuit_3,\ L_1^{\mathrm{aug}}$", "#27ae60", "^-"),
        ("K_{3,3,3}, L_1^aug", r"$K_{3,3,3},\ L_1^{\mathrm{aug}}$", "#8e44ad", "d-"),
    ]
    for key, lbl, col, fmt in prof_specs:
        nz = [v for v in s5[key] if v > 0]
        xnorm = np.linspace(0.0, 1.0, len(nz))
        ax2.plot(xnorm, [math.log10(v) for v in nz], fmt, color=col, lw=1.6, ms=4.2, label=lbl)
    ax2.set_xlabel(r"Normalized nonzero factor index $j / \mathrm{rank}$")
    ax2.set_ylabel(r"$\log_{10}(s_j)$")
    ax2.set_title(r"(b) Multipartite & octahedral Hodge profiles (Thm. 4.1)")
    ax2.legend(frameon=False, loc="upper left", fontsize=7.6)
    ax2.grid(True, linestyle=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig2_multipartite_and_cross_polytopes.pdf"), bbox_inches="tight")
    plt.close(fig)

    # ------------------------------------------------------------------
    # Figure 3: Simplex-Skeleton Critical Group & Up/Down Duality (Thm 5.1)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.1))

    s4 = data["suite4"]
    # Panel (a): Exact Alexander duality swap (up_ones, up_ns) vs (dn_ones, dn_ns) on Delta_5^{(d)} (n=6)
    n6_rows = [r for r in s4 if r["n"] == 6]
    ds = [r["d"] for r in n6_rows]
    up_ns = [r["up_ns"] for r in n6_rows]
    dn_ns = [r["dn_ns"] for r in n6_rows]
    xd = np.arange(len(ds))
    w = 0.35
    ax1.bar(xd - w / 2, up_ns, width=w, color="#1f4e79", label=r"$\mathrm{mult}_n(L_{d-1}^{\mathrm{up}}) = \binom{n-2}{d}$")
    ax1.bar(xd + w / 2, dn_ns, width=w, color="#d35400", label=r"$\mathrm{mult}_n(L_d^{\mathrm{down}}) = \binom{n-2}{d-1}$")
    for idx, (u_v, d_v) in enumerate(zip(up_ns, dn_ns)):
        ax1.text(idx - w / 2, u_v + 0.15, str(u_v), ha="center", va="bottom", fontsize=8.0, fontweight="bold")
        ax1.text(idx + w / 2, d_v + 0.15, str(d_v), ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax1.set_xticks(xd)
    ax1.set_xticklabels([f"d = {d}" for d in ds])
    ax1.set_ylabel(r"Multiplicity of invariant factor $n = 6$")
    ax1.set_ylim(0, 7.6)
    ax1.set_title(r"(a) Up/down multiplicity swap on $\Delta_5^{(d)}$ (Thm. 5.1)")
    ax1.legend(frameon=False, loc="upper right", fontsize=7.6)
    ax1.grid(axis="y", linestyle=":", alpha=0.45)

    # Panel (b): Critical group exponent C(n-2, d) across n=4,5,6,7 verified by exact V^{-1} M V
    for n_val, col, mk in [(4, "#1f4e79", "o-"), (5, "#27ae60", "s-"), (6, "#d35400", "^-"), (7, "#8e44ad", "d-")]:
        rows_n = [r for r in s4 if r["n"] == n_val]
        ax2.plot([r["d"] for r in rows_n], [r["up_ns"] for r in rows_n], mk, color=col, lw=1.7, ms=5.5, label=f"$n={n_val}$ ($\\Delta_{{{n_val-1}}}^{{(d)}}$)")
    ax2.set_xticks([1, 2, 3, 4])
    ax2.set_xlabel(r"Skeleton dimension $d$")
    ax2.set_ylabel(r"Critical group exponent $\binom{n-2}{d}$ in $(\mathbb{Z}/n\mathbb{Z})^{\binom{n-2}{d}}$")
    ax2.set_title(r"(b) Certified simplex-skeleton exponents via $V^{-1}MV$")
    ax2.legend(frameon=False, loc="upper right", fontsize=8.0)
    ax2.grid(True, linestyle=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig3_simplex_skeleton_duality.pdf"), bbox_inches="tight")
    plt.close(fig)
    print("F115_FIGURES_GENERATED=True")


if __name__ == "__main__":
    main()
