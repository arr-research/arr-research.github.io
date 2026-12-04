"""Generate 3 publication-quality vector PDF figures for Frontier F132."""

from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.5,
    }
)


def make_fig1(out_dir: Path) -> None:
    # Panel (a): Collapsed arrow core of even cycle C_8 under antipodal U_even
    k = 4
    n = 8
    D = np.array([[min(abs(i - j), n - abs(i - j)) for j in range(n)] for i in range(n)], dtype=int)
    core = np.zeros((n, n), dtype=int)
    for i in range(1, n):
        core[0, i] = D[0, i]
        core[i, 0] = D[i, 0]
        for j in range(1, n):
            core[i, j] = D[i, j] - D[i, 0] - D[0, j]
    U = np.zeros((n, n), dtype=int)
    U[0, 0] = 1
    U[1, 1] = 1
    for i in range(2, k + 1):
        U[i, i] = 1
        U[i, i - 1] = -1
    for i in range(1, k):
        U[k + i, i] = 1
        U[k + i, i + k] = 1
        U[k + i, k] = -1
    red = U @ core @ U.T

    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ax = axes[0]
    im = ax.imshow(red, cmap="RdBu_r", vmin=-2.5, vmax=2.5, aspect="equal")
    ax.add_patch(Rectangle((-0.5, -0.5), k + 1, k + 1, fill=False, edgecolor="#111111", lw=1.8))
    ax.text(5.8, 5.8, r"$0_{3\times 3}$", ha="center", va="center", fontsize=11, fontweight="bold")
    ax.set_title(r"(a) Even Cycle Collapse $U_{\mathrm{even}}\, \mathcal{A}(C_8)\, U_{\mathrm{even}}^\top$")
    ax.set_xlabel("Collapsed basis index")
    ax.set_ylabel("Collapsed basis index")
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cb.set_label("Entry value")

    # Panel (b): Even torus rank vs ambient vertex count N
    ax2 = axes[1]
    labels = ["C4\u25a1C4", "C4\u25a1C6", "C6\u25a1C6", "C6\u25a1C8", "C4\u25a1C4\u25a1C6", "C6\u25a1C6\u25a1C6"]
    N_vals = np.array([16, 24, 36, 48, 96, 216])
    S_E_vals = np.array([4, 5, 6, 7, 7, 9])
    ranks = S_E_vals + 1
    x = np.arange(len(labels))
    w = 0.36
    ax2.bar(x - w / 2, N_vals, w, label=r"Ambient $N = \prod (2k_i)$", color="#94a3b8", edgecolor="#334155")
    ax2.bar(x + w / 2, ranks, w, label=r"Star rank $S_E + 1$", color="#0f766e", edgecolor="#134e4a")
    ax2.set_yscale("log")
    ax2.set_ylim(2, 450)
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=18, ha="right")
    ax2.set_ylabel("Dimension (log scale)")
    ax2.set_title(r"(b) Even Torus Collapse to $D(K_{1, S_E}) \oplus 0$")
    ax2.legend(frameon=True, loc="upper left")
    ax2.grid(axis="y", ls=":", alpha=0.55)

    fig.tight_layout()
    fig.savefig(out_dir.joinpath("fig1_even_cycle_antipodal.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2(out_dir: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))

    # Panel (a): Odd cycle edge-diff Schur Hessenberg collapse schematic/spectrum
    ax = axes[0]
    ns = np.array([3, 5, 7, 9, 11, 13, 15])
    ms = (ns - 1) // 2
    mus = ms * (ms + 1)
    ax.plot(ns, mus, "o-", color="#b91c1c", lw=2.0, label=r"Top factor $\mu_m = m(m+1) = \det D(C_{2m+1})$")
    ax.plot(ns, ns, "s--", color="#0284c7", lw=1.8, label=r"Diophantine parameter $n = 2m + 1 = |\det B_n|$")
    ax.set_xticks(ns)
    ax.set_xlabel(r"Odd cycle length $n = 2m + 1$")
    ax.set_ylabel("Invariant value")
    ax.set_title(r"(a) Coprime Signature Pair $(\mu_m, 2m+1)$ on $C_{2m+1}$")
    ax.legend(frameon=True, loc="upper left")
    ax.grid(True, ls=":", alpha=0.55)
    ax.text(9.0, 42.0, r"Bezout: $(2m+1)^2 - 4m(m+1) = 1$",
            ha="center", fontsize=8.5, bbox=dict(boxstyle="round,pad=0.25", fc="#fef2f2", ec="#b91c1c"))

    # Panel (b): Pure Odd Torus Invariants across 3-tori
    ax2 = axes[1]
    tori = ["C3\u25a1C3\u25a1C3", "C3\u25a1C3\u25a1C5", "C3\u25a1C5\u25a1C5", "C5\u25a1C5\u25a1C5", "C3\u25a1C5\u25a1C7"]
    s_last = [18, 114, 230, 90, 376]
    s_prev = [3, 1, 1, 5, 1]
    y = np.arange(len(tori))
    bars = ax2.barh(y, s_last, height=0.52, color=["#0284c7", "#0f766e", "#7c3aed", "#b45309", "#dc2626"], edgecolor="#1f2937")
    ax2.set_yticks(y)
    ax2.set_yticklabels(tori)
    ax2.set_xlim(0, 470)
    ax2.set_xlabel(r"Top invariant factor $s_{\mathrm{top}} = \Delta_{\mathrm{odd}} / D_s$")
    ax2.set_title(r"(b) Exact 3-Torus Factors ($s_s, s_{\mathrm{top}}$)")
    ax2.grid(axis="x", ls=":", alpha=0.55)
    for bar, val, sp in zip(bars, s_last, s_prev):
        ax2.text(val + 8, bar.get_y() + bar.get_height() / 2, f"({sp}, {val})", va="center", fontsize=8.3, fontweight="bold")

    fig.tight_layout()
    fig.savefig(out_dir.joinpath("fig2_odd_torus_schur.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3(out_dir: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))

    # Panel (a): Mixed Even-Odd progression (C_4, C_6, C_8, C_4 x C_6) with C_5 vs C_7
    ax = axes[0]
    S_E = np.array([2, 3, 4, 5])
    top_C5 = np.array([44, 54, 64, 74])   # increment = 2 * 5 = 10
    top_C7 = np.array([76, 90, 104, 118]) # increment = 2 * 7 = 14
    ax.plot(S_E, top_C5, "o-", color="#0f766e", lw=2.0, label=r"With $C_5$: $s_{\mathrm{top}} = 24 + 10 S_E$ ($2^{S_E - 2}$)")
    ax.plot(S_E, top_C7, "s-", color="#7c3aed", lw=2.0, label=r"With $C_7$: $s_{\mathrm{top}} = 48 + 14 S_E$ ($2^{S_E - 2}$)")
    ax.set_xticks(S_E)
    ax.set_xticklabels(["S_E=2\n(C4)", "S_E=3\n(C6)", "S_E=4\n(C8)", "S_E=5\n(C4\u25a1C6)"])
    ax.set_ylabel(r"Top invariant factor $s_{\mathrm{top}}$")
    ax.set_title("(a) Mixed Even\u2013Odd Torus Linear $S_E$ Growth")
    ax.legend(frameon=True, loc="upper left")
    ax.grid(True, ls=":", alpha=0.55)

    # Panel (b): Grand Unified Tree-Cycle-Hamming Determinant Decomposition
    ax2 = axes[1]
    labels = [
        "C4\u25a1C6\u25a1C5",
        "C4\u25a1C6\u25a1C7",
        "C4\u25a1C5\u25a1C5",
        "P4\u25a1C6\u25a1C5",
        "P4\u25a1Cat6\u25a1C4\u25a1C5\u25a1K4\u25a1K6",
    ]
    deltas = [592, 944, 340, 296, 956416]
    s_tops = [74, 118, 340, 148, 934]
    x = np.arange(len(labels))
    w = 0.36
    # Wait double-check P4xC6xC5! S_T=3, S_E=3 -> (2^6, 5): delta = 6*(2^5*5)+6*64 = 960 + 384 = 1344 = 2^5 * 42? Wait compute dynamically using exact formula!
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from verify_f132_cycle_torus_distance_snf import closed_form_cycle_tree_hamming_nonzero_snf
    computed = [
        closed_form_cycle_tree_hamming_nonzero_snf([(1, 2)] * 5 + [(6, 5)], 3)[-1],
        closed_form_cycle_tree_hamming_nonzero_snf([(1, 2)] * 5 + [(12, 7)], 5)[-1],
        closed_form_cycle_tree_hamming_nonzero_snf([(1, 2)] * 2 + [(6, 5), (6, 5)], 6)[-1],
        closed_form_cycle_tree_hamming_nonzero_snf([(1, 2)] * 6 + [(6, 5)], 3)[-1],
        closed_form_cycle_tree_hamming_nonzero_snf([(1, 2)] * 10 + [(6, 5), (3, 4), (5, 6)], 9)[-1],
    ]
    ax2.bar(x, computed, width=0.55, color=["#0284c7", "#0f766e", "#7c3aed", "#b45309", "#dc2626"], edgecolor="#1f2937")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=18, ha="right")
    ax2.set_ylabel(r"Top invariant factor $s_{\mathrm{top}}$")
    ax2.set_title("(b) Unified Master Formula Across Hybrids")
    ax2.grid(axis="y", ls=":", alpha=0.55)
    for xi, val in zip(x, computed):
        ax2.text(xi, val + 22, str(val), ha="center", va="bottom", fontsize=8.2, fontweight="bold")
    ax2.set_ylim(0, max(computed) * 1.15)

    fig.tight_layout()
    fig.savefig(out_dir.joinpath("fig3_unified_cycle_hybrids.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    out_dir = Path(__file__).resolve().parents[2].joinpath("figures")
    out_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(out_dir)
    make_fig2(out_dir)
    make_fig3(out_dir)
    print("F132_FIGURES_GENERATED_OK")


if __name__ == "__main__":
    main()
