"""
Generate 3 crisp publication-quality vector PDF figures for Frontier F94:
  1. fig1_block_cut_tree_congruence.pdf
  2. fig2_block_cactus_snf_profiles.pdf
  3. fig3_pdet_symmetry_breaking.pdf
"""

import math
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1(out_dir: pathlib.Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.2), constrained_layout=True)

    # Panel (a): Exact 10x10 global block-arrowhead P^T D(K_3 - K_4 - K_5) P
    # Root r = vertex 0 of K_3; blocks: K_3 (size 2), K_4 (size 3), K_5 (size 4)
    # For K_c: v = 1_{c-1}, M(K_c) = -(I_{c-1} + J_{c-1})
    A = np.zeros((10, 10), dtype=float)
    blocks = [(1, 3), (3, 6), (6, 10)]  # slice ranges for K_3, K_4, K_5 non-entry vertices
    for a, b in blocks:
        sz = b - a
        A[0, a:b] = 1
        A[a:b, 0] = 1
        A[a:b, a:b] = -(np.eye(sz) + np.ones((sz, sz)))
    im = ax1.imshow(A, cmap="RdBu_r", vmin=-2.4, vmax=2.4, origin="upper")
    for pos in [0.5, 2.5, 5.5]:
        ax1.axhline(pos, color="#1a1a1a", lw=1.3, ls="--")
        ax1.axvline(pos, color="#1a1a1a", lw=1.3, ls="--")
    ax1.set_title("(a) Block-Cut Congruence $P^T D(K_3{-}K_4{-}K_5) P$")
    ax1.set_xticks(range(10))
    ax1.set_yticks(range(10))
    lbls = ["$r$", "$K_3$", "$K_3$", "$K_4$", "$K_4$", "$K_4$", "$K_5$", "$K_5$", "$K_5$", "$K_5$"]
    ax1.set_xticklabels(lbls, fontsize=7.8)
    ax1.set_yticklabels(lbls, fontsize=7.8)
    for i in range(10):
        for j in range(10):
            v = int(A[i, j])
            if v != 0 or i == j:
                col = "white" if v == -2 else "#1a1a1a"
                ax1.text(j, i, str(v), ha="center", va="center", fontsize=7.8, color=col, fontweight="bold")
    cbar = fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.03)
    cbar.set_label("Matrix entry", fontsize=8.5)

    # Panel (b): Three SL_12(Z)-congruent {C_4, C_6, C_4} cacti sharing SNF=[1^2, 2^5, 14, 0^4]
    # yet splitting into 3 distinct Gram determinants 156 < 160 < 161!
    configs = ["Star Wedge\n$C_4 \\vee C_6 \\vee C_4$\n(cut dist $0$)",
               "Antipodal Chain\n$C_4{-}C_6{-}C_4$\n(cut dist $3$ on $C_6$)",
               "Adjacent Chain\n$C_4{-}C_6{-}C_4$\n(cut dist $1$ on $C_6$)"]
    gks = [156, 160, 161]
    pdets = [69888, 71680, 72128]
    cols = ["#1f4e79", "#2e7d5b", "#b84a27"]
    x = np.arange(3)
    bars = ax2.bar(x, gks, width=0.52, color=cols, edgecolor="#222222", lw=0.8)
    for idx, (bar, gk, pd) in enumerate(zip(bars, gks, pdets)):
        ax2.text(bar.get_x() + bar.get_width() / 2, gk + 0.35,
                 f"$\\det(G_K) = {gk}$\n$|\\det^*| = {pd:,}$",
                 ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax2.set_title("(b) Cut-Geometry Splitting in $\\mathrm{SL}_{12}(\\mathbb{Z})$-Congruent $\\{C_4,C_6,C_4\\}$")
    ax2.set_xticks(x)
    ax2.set_xticklabels(configs, fontsize=8.0)
    ax2.set_ylabel("Saturated kernel Gram determinant $\\det(G_K)$")
    ax2.set_ylim(150, 164.5)
    ax2.grid(True, axis="y", ls=":", alpha=0.45)

    fig.savefig(out_dir.joinpath("fig1_block_cut_tree_congruence.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2(out_dir: pathlib.Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.2), constrained_layout=True)

    # Panel (a): Torsion profile (log10 middle torsion vs top invariant factor) across 6 benchmarks
    labels = ["$K_3{-}K_4{-}K_5$", "$K_4{-}K_6{-}K_8$", "$K_6{-}K_9{-}K_{15}$",
              "$C_3{-}C_5{-}C_7$", "$C_5{-}C_6{-}C_7{-}K_2$", "House-Diam-$K_{2,3}$"]
    # Exact values from verify_f94_block_cut_tree_snf.py:
    # K3-K4-K5: [1^9, 133] -> mid=1, top=133
    # K4-K6-K8: [1^14, 2, 236] -> mid=2, top=236
    # K6-K9-K15: [1^26, 3, 717] -> mid=3, top=717
    # C3-C5-C7: [1^12, 376] -> mid=1, top=376
    # C5-C6-C7-K2: [1^12, 2^2, 688, 0^2] -> mid=4, top=688
    # House-Diam-K23: [1^6, 2^4, 76, 0] -> mid=16, top=76
    mid_prod = [1, 2, 3, 1, 4, 16]
    top_fac = [133, 236, 717, 376, 688, 76]
    x = np.arange(len(labels))
    w = 0.36
    ax1.bar(x - w / 2, [math.log10(v) for v in mid_prod], w, color="#1f4e79", label="$\\log_{10}(\\prod \\text{middle torsion})$")
    ax1.bar(x + w / 2, [math.log10(v) for v in top_fac], w, color="#b84a27", label="$\\log_{10}(s_{\\mathrm{top}})$ (top factor)")
    ax1.set_title("(a) Block-Tree Invariant-Factor Torsion Profiles")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=7.6, rotation=16, ha="right")
    ax1.set_ylabel("$\\log_{10}$ invariant-factor magnitude")
    ax1.set_ylim(0, 3.35)
    ax1.grid(True, axis="y", ls=":", alpha=0.45)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    # Panel (b): Exact rank fraction (N - nu) / N of m-cycle even cacti C_{2b}^m vs m = 1..10
    ms = np.arange(1, 11)
    for b, col, mk in [(2, "#1f4e79", "o"), (3, "#2e7d5b", "s"), (4, "#6b4c9a", "^"), (6, "#b84a27", "D")]:
        # N = 1 + m*(2b - 1), nu = m*(b - 1), rank = 1 + m*b
        ratios = [(1 + int(m) * b) / (1 + int(m) * (2 * b - 1)) for m in ms]
        ax2.plot(ms, ratios, marker=mk, ms=4.8, lw=1.8, color=col, label=f"$C_{{{2*b}}}$ cactus ($b={b}$, limit $\\frac{{{b}}}{{{2*b-1}}}$)")
    ax2.set_title("(b) Exact Cactus Rank Fraction $(1 + mb)/(1 + m(2b-1))$")
    ax2.set_xlabel("Number of even-cycle blocks $m$")
    ax2.set_ylabel("Active rank fraction $\\mathrm{rank}(D)/N$")
    ax2.set_xticks(ms)
    ax2.set_ylim(0.50, 0.80)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92)

    fig.savefig(out_dir.joinpath("fig2_block_cactus_snf_profiles.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3(out_dir: pathlib.Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.2), constrained_layout=True)

    # Panel (a): Universal Gram-determinant symmetry-breaking ratio det(G_K^wedge)/det(G_K^disj) vs m = 1..8
    ms = np.arange(1, 9)
    for b, col, mk in [(2, "#1f4e79", "o"), (3, "#2e7d5b", "s"), (4, "#6b4c9a", "^"), (6, "#b84a27", "D")]:
        ratios = [(((b + 1) / (2 * b)) ** int(m)) * (1 + int(m) * (b - 1) / (b + 1)) for m in ms]
        ax1.plot(ms, ratios, marker=mk, ms=4.8, lw=1.8, color=col, label=f"$m$ copies of $C_{{{2*b}}}$ ($b={b}$)")
    ax1.axhline(1.0, color="#555555", lw=1.0, ls=":")
    ax1.set_title("(a) Wedge-to-Disjoint Gram Ratio $\\det(G_K^{\\mathrm{wedge}})/\\det(G_K^{\\mathrm{disj}})$")
    ax1.set_xlabel("Number of even-cycle blocks $m$")
    ax1.set_ylabel("Exact pseudodeterminant ratio")
    ax1.set_xticks(ms)
    ax1.set_ylim(0.0, 1.08)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="lower left", frameon=True, framealpha=0.92)

    # Panel (b): Exact log10(|det*(D)|) comparing SL_N(Z)-congruent star-wedge vs bridge-separated cacti
    pair_lbls = ["$(2,2)$\n$N=8$", "$(2,3)$\n$N=10$", "$(3,3)$\n$N=12$", "$(2,2,2)$\n$N=12$", "$(2,3,4)$\n$N=18$"]
    pdet_w = [1200, 8448, 57344, 55296, 13156352]
    pdet_d = [1280, 9216, 64512, 65536, 17301504]
    x = np.arange(len(pair_lbls))
    w = 0.36
    ax2.bar(x - w / 2, [math.log10(v) for v in pdet_w], w, color="#1f4e79", label="Star-wedge cactus ($G_K^{\\mathrm{wedge}}$)")
    ax2.bar(x + w / 2, [math.log10(v) for v in pdet_d], w, color="#b84a27", label="Bridge-separated cactus ($G_K^{\\mathrm{disj}}$)")
    for i in range(len(pair_lbls)):
        pct = 100.0 * (pdet_d[i] - pdet_w[i]) / pdet_d[i]
        ax2.text(x[i], math.log10(pdet_d[i]) + 0.14, f"-{pct:.1f}%", ha="center", va="bottom",
                 fontsize=7.8, fontweight="bold", color="#333333")
    ax2.set_title("(b) Pseudodeterminant Splitting of Co-SNF Cacti")
    ax2.set_xticks(x)
    ax2.set_xticklabels(pair_lbls, fontsize=8.0)
    ax2.set_ylabel("$\\log_{10} |\\det^*(D(G))|$")
    ax2.set_ylim(0, 8.2)
    ax2.grid(True, axis="y", ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    fig.savefig(out_dir.joinpath("fig3_pdet_symmetry_breaking.pdf"), bbox_inches="tight")
    plt.close(fig)


def main():
    out_dir = pathlib.Path(__file__).resolve().parents[2].joinpath("figures")
    out_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(out_dir)
    make_fig2(out_dir)
    make_fig3(out_dir)
    print("F94_FIGURES_OK:", sorted(p.name for p in out_dir.glob("*.pdf")))


if __name__ == "__main__":
    main()
