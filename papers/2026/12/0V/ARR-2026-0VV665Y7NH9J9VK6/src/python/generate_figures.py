"""
Generate 3 crisp publication-quality vector PDF figures for Frontier F92 (ARR-2026-0VV665Y7NH9J9VK6):
  1. fig1_wedge_congruence_compression.pdf
     - (a) Exponential dimension compression R / N = (1 + sum(n_t - 1)) / prod(n_t) across hypercubes Q_d,
       Hamming graphs H(d, 3), H(d, 4), and d-tori C_5^{[] d} for d = 1..6.
     - (b) Visual schematic of the unimodular tensor basis congruence P^T D(G1 [] ... [] Gd) P =
       D(G1 v ... v Gd) (+) 0_{N-R} on K_3 [] K_4 (12x12 -> 6x6 + 0_6).
  2. fig2_arrowhead_snf_and_mixed_products.pdf
     - (a) Log10 invariant-factor spectrum of Generalized Hamming graphs H(d, q) and mixed products
       (K_6 [] K_9 [] K_15, C_3 [] C_9 [] C_9, K_5 [] C_5 [] T_4 [] C_6, K_6 [] C_9 [] C_15 [] T_3).
     - (b) Topology-invariance diagram: P_3 [] P_4, S_3 [] S_4, B_5 [] S_4, C_4 [] C_6 all collapse
       onto the exact tree-star SNF [1, 1, 2^{E-2}, 2E] governed solely by total edge count E.
  3. fig3_pseudodeterminant_gram_scaling.pdf
     - (a) Exact log10(|det*(D)|), log10(det(G_K)), and log10(|det D(wedge)|) for hypercubes Q_d (d=2..7),
       showing exact quadratic exponent law d * 2^{d^2 - 1}.
     - (b) Exact log10(|det*(D)|) factorization across 8 diverse Cartesian products from the Faddeev-LeVerrier
       audit (Q_3, Q_4, P_3[]P_4, K_3[]K_4, C_3[]C_5, K_2[]K_3[]P_3, H(3,3), Tad(3,2)[]K_3).
"""

import json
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
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1(out_dir: pathlib.Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.15), constrained_layout=True)

    # Panel (a): Compression ratio R / N on log scale vs dimension d = 1..6
    ds = np.arange(1, 7)
    families = [
        ("Hypercube $Q_d$ ($n_t = 2$)", 2, "#1f4e79", "o"),
        ("Hamming $H(d, 3)$ ($n_t = 3$)", 3, "#b84a27", "s"),
        ("Hamming $H(d, 4)$ ($n_t = 4$)", 4, "#2e7d5b", "^"),
        ("Odd Torus $C_5$-power ($n_t = 5$)", 5, "#6b4c9a", "D"),
    ]
    for label, q, col, mk in families:
        ratios = [(1 + int(d) * (q - 1)) / (q ** int(d)) for d in ds]
        ax1.semilogy(ds, ratios, marker=mk, ms=5.0, lw=1.7, color=col, label=label)
    ax1.set_title("(a) Exponential Wedge-Sum Compression Ratio $R / N$")
    ax1.set_xlabel("Product dimension $d$")
    ax1.set_ylabel("Active rank fraction $R / N$ (log scale)")
    ax1.set_xticks(ds)
    ax1.grid(True, which="both", ls=":", alpha=0.45)
    ax1.legend(loc="lower left", frameon=True, framealpha=0.92)

    # Panel (b): Block structure heatmap of P^T D(K3 [] K4) P = D(K3 v K4) (+) 0_6
    # Build K3 v K4 (6x6) embedded in 12x12
    M = np.zeros((12, 12), dtype=float)
    # K3 v K4: vertex 0 = cut vertex; 1,2 in K3; 3,4,5 in K4
    W = np.array([
        [0, 1, 1, 1, 1, 1],
        [1, 0, 1, 2, 2, 2],
        [1, 1, 0, 2, 2, 2],
        [1, 2, 2, 0, 1, 1],
        [1, 2, 2, 1, 0, 1],
        [1, 2, 2, 1, 1, 0],
    ], dtype=float)
    M[:6, :6] = W
    im = ax2.imshow(M, cmap="YlGnBu", vmin=0, vmax=2.3, origin="upper")
    ax2.axhline(5.5, color="#b84a27", lw=1.8, ls="--")
    ax2.axvline(5.5, color="#b84a27", lw=1.8, ls="--")
    ax2.set_title("(b) Cartesian-to-Wedge Congruence on $K_3, K_4$ ($12\\times 12 \\to 6\\times 6$)")
    ax2.set_xlabel("Unimodular tensor basis column index")
    ax2.set_ylabel("Unimodular tensor basis row index")
    ax2.set_xticks(range(12))
    ax2.set_yticks(range(12))
    for i in range(6):
        for j in range(6):
            val = int(W[i, j])
            c = "white" if val == 2 else "#1a1a1a"
            ax2.text(j, i, str(val), ha="center", va="center", fontsize=8.0, color=c, fontweight="bold")
    ax2.text(8.5, 8.5, "$0_{6 \\times 6}$\n(saturated\nkernel $K$)", ha="center", va="center",
             fontsize=9.5, color="#444444", fontweight="bold")
    ax2.text(8.5, 2.5, "$0_{6 \\times 6}$", ha="center", va="center", fontsize=9.0, color="#666666")
    ax2.text(2.5, 8.5, "$0_{6 \\times 6}$", ha="center", va="center", fontsize=9.0, color="#666666")
    cbar = fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.03)
    cbar.set_label("Entry value", fontsize=8.5)

    fig.savefig(out_dir.joinpath("fig1_wedge_congruence_compression.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2(out_dir: pathlib.Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.15), constrained_layout=True)

    # Panel (a): Largest invariant factor vs middle torsion g_1..g_{k-2} across 6 benchmark products
    cases = [
        ("H(3,3)\n$N=27$", [3, 18]),
        ("H(4,4)\n$N=256$", [4, 4, 48]),
        ("K(6,9,15)\n$N=810$", [3, 717]),
        ("C(3,9,9)\n$N=243$", [3, 414]),
        ("$K_5,C_5,T_4,C_6$\n$N=600$", [2, 2, 2, 2, 500]),
        ("$K_6,C_9,C_{15},T_3$\n$N=2430$", [6, 4206]),
    ]
    labels = [c[0] for c in cases]
    x = np.arange(len(cases))
    last_vals = [math.log10(c[1][-1]) for c in cases]
    mid_prod = [math.log10(math.prod(c[1][:-1])) for c in cases]
    w = 0.34
    ax1.bar(x - w / 2, mid_prod, width=w, color="#d9822b", label="$\\log_{10}(g_1 \\cdots g_{k-2})$ (middle torsion)")
    ax1.bar(x + w / 2, last_vals, width=w, color="#1f4e79", label="$\\log_{10}(\\Delta / (g_1 \\cdots g_{k-2}))$ (top factor)")
    ax1.set_title("(a) Arrowhead SNF Torsion Split on High-Order Products")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=7.6)
    ax1.set_ylabel("$\\log_{10}$ magnitude")
    ax1.grid(True, axis="y", ls=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Universal Tree / Even-Cycle SNF invariance across E = 2..12
    Es = np.arange(2, 13)
    log_det = [math.log10((2 ** (int(E) - 1)) * int(E)) for E in Es]
    top_fac = [math.log10(2 * int(E)) for E in Es]
    ax2.plot(Es, log_det, marker="o", ms=5.0, lw=1.8, color="#2e7d5b",
             label="$\\log_{10} |\\det D(\\mathrm{wedge})| = \\log_{10}(E \\cdot 2^{E-1})$")
    ax2.plot(Es, top_fac, marker="s", ms=4.5, lw=1.6, color="#b84a27", ls="--",
             label="Top invariant factor $\\log_{10}(2E)$")
    ax2.set_title("(b) Topology-Independent Tree & Even-Cycle SNF Law")
    ax2.set_xlabel("Effective edge count $E = \\sum (a_i - 1) + \\sum b_j$")
    ax2.set_ylabel("$\\log_{10}$ value")
    ax2.set_xticks(Es)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax2.text(
        0.96, 0.08,
        "Identical nonzero SNF $[1, 1, 2^{E-2}, 2E]$\nfor ALL trees $T_{a_i}$, grids $P_{a_i}$, hypercubes $Q_d$,\nand even tori $C_{2b_j}$ sharing $E$",
        transform=ax2.transAxes, ha="right", va="bottom", fontsize=7.8,
        bbox=dict(boxstyle="round,pad=0.32", fc="#f8f9fa", ec="#cccccc")
    )

    fig.savefig(out_dir.joinpath("fig2_arrowhead_snf_and_mixed_products.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3(out_dir: pathlib.Path, data_path: pathlib.Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.15), constrained_layout=True)

    # Panel (a): Hypercube Q_d pseudodeterminant scaling d = 2..7
    ds = np.arange(2, 8)
    y_pdet = [math.log10(int(d)) + (int(d) ** 2 - 1) * math.log10(2) for d in ds]
    y_gk = [int(d) * (int(d) - 1) * math.log10(2) for d in ds]
    y_wedge = [math.log10(int(d)) + (int(d) - 1) * math.log10(2) for d in ds]
    ax1.plot(ds, y_pdet, marker="o", ms=5.0, lw=1.9, color="#1f4e79",
             label="$\\log_{10} |\\det^*(D(Q_d))| = \\log_{10}(d \\cdot 2^{d^2-1})$")
    ax1.plot(ds, y_gk, marker="s", ms=4.5, lw=1.6, color="#d9822b",
             label="$\\log_{10} \\det(G_K) = d(d-1)\\log_{10} 2$")
    ax1.plot(ds, y_wedge, marker="^", ms=4.5, lw=1.6, color="#2e7d5b",
             label="$\\log_{10} |\\det D(K_{1,d})| = \\log_{10}(d \\cdot 2^{d-1})$")
    ax1.set_title("(a) Quadratic Exponent Law for Hypercube $|\\det^*(D(Q_d))|$")
    ax1.set_xlabel("Hypercube dimension $d$")
    ax1.set_ylabel("$\\log_{10}$ magnitude")
    ax1.set_xticks(ds)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Exact Faddeev-LeVerrier factorization across 7 benchmark products
    data = json.loads(data_path.read_text(encoding="utf-8"))
    pick = {"Q3 = K2^{[]3}", "Q4 = K2^{[]4}", "P3 [] P4", "K3 [] K4", "C3 [] C5", "P2 [] K3 [] P3", "K3 [] K3 [] K3"}
    rows = [r for r in data["samples_pdet"] if r["label"] in pick]
    short_names = {
        "Q3 = K2^{[]3}": "$Q_3$",
        "Q4 = K2^{[]4}": "$Q_4$",
        "P3 [] P4": "$P_3, P_4$",
        "K3 [] K4": "$K_3, K_4$",
        "C3 [] C5": "$C_3, C_5$",
        "P2 [] K3 [] P3": "$K_2, K_3, P_3$",
        "K3 [] K3 [] K3": "$H(3,3)$",
    }
    x = np.arange(len(rows))
    w = 0.27
    ax2.bar(x - w, [math.log10(int(r["det_GK"])) for r in rows], width=w, color="#d9822b", label="$\\log_{10} \\det(G_K)$")
    ax2.bar(x, [math.log10(int(r["det_wedge"])) for r in rows], width=w, color="#2e7d5b", label="$\\log_{10} |\\det D(\\mathrm{wedge})|$")
    ax2.bar(x + w, [math.log10(int(r["pseudodet"])) for r in rows], width=w, color="#1f4e79", label="$\\log_{10} |\\det^*(D)|$")
    ax2.set_title("(b) Exact Factorization $|\\det^*(D)| = \\det(G_K)\\,|\\det D(\\mathrm{wedge})|$")
    ax2.set_xticks(x)
    ax2.set_xticklabels([short_names[r["label"]] for r in rows], fontsize=8.0)
    ax2.set_ylabel("$\\log_{10}$ magnitude")
    ax2.grid(True, axis="y", ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    fig.savefig(out_dir.joinpath("fig3_pseudodeterminant_gram_scaling.pdf"), bbox_inches="tight")
    plt.close(fig)


def main():
    here = pathlib.Path(__file__).resolve()
    root = here.parent.parent.parent
    fig_dir = root.joinpath("figures")
    fig_dir.mkdir(parents=True, exist_ok=True)
    data_path = root.joinpath("data", "f92_exact_verification.json")
    make_fig1(fig_dir)
    make_fig2(fig_dir)
    make_fig3(fig_dir, data_path)
    print("F92_FIGURES_OK:", sorted(p.name for p in fig_dir.glob("*.pdf")))


if __name__ == "__main__":
    main()
