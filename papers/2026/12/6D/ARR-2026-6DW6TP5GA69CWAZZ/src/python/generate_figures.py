"""Generate 3 publication-quality vector PDF figures for Frontier F131."""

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
        "figure.titlesize": 11.5,
    }
)


def _dist_p3_x_c4() -> tuple[np.ndarray, np.ndarray]:
    d1 = np.array([[abs(i - j) for j in range(3)] for i in range(3)], dtype=int)
    d2 = np.array([[min(abs(i - j), 4 - abs(i - j)) for j in range(4)] for i in range(4)], dtype=int)
    D = np.zeros((12, 12), dtype=int)
    for i1 in range(3):
        for j1 in range(4):
            for i2 in range(3):
                for j2 in range(4):
                    D[i1 * 4 + j1, i2 * 4 + j2] = d1[i1, i2] + d2[j1, j2]

    def U_mat(m: int) -> np.ndarray:
        U = np.eye(m, dtype=int)
        for i in range(1, m):
            U[i, 0] = -1
        return U

    U_kron = np.kron(U_mat(3), U_mat(4))
    keep = [0] + [i * 4 for i in range(1, 3)] + [j for j in range(1, 4)]
    drop = [idx for idx in range(12) if idx not in keep]
    perm = keep + drop
    U = U_kron[perm, :]
    C = U @ D @ U.T
    return D, C


def make_fig1(out_dir: Path) -> None:
    D, C = _dist_p3_x_c4()
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.1), gridspec_kw={"width_ratios": [1.05, 1.15]})

    # Panel (a): Collapsed matrix C = U D(P_3 [] C_4) U^T
    ax = axes[0]
    im = ax.imshow(C, cmap="RdBu_r", vmin=-4, vmax=4, aspect="equal")
    ax.add_patch(Rectangle((-0.5, -0.5), 6, 6, fill=False, edgecolor="#111111", lw=1.8))
    ax.axhline(5.5, color="#111111", lw=1.2, ls="--")
    ax.axvline(5.5, color="#111111", lw=1.2, ls="--")
    ax.text(2.5, 2.5, r"$\mathcal{A}(D_1, D_2)$" + "\n" + r"($6\times 6$ core)",
            ha="center", va="center", fontsize=8.5, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", alpha=0.85, ec="#333333"))
    ax.text(8.5, 8.5, r"$0_{6\times 6}$", ha="center", va="center", fontsize=11, fontweight="bold", color="#222222")
    ax.set_title("(a) Explicit Shear Collapse $U\\, D(P_3$ \u25a1 $C_4)\\, U^T$")
    ax.set_xlabel("Transformed index")
    ax.set_ylabel("Transformed index")
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cb.set_label("Entry value")

    # Panel (b): Ambient dimension N vs Arrow-core bound 1 + sum(n_k - 1)
    ax2 = axes[1]
    labels = [
        "P3 \u25a1 K4",
        "H(3, 4)",
        "K3 \u25a1 C4 \u25a1 P3",
        "Bin7 \u25a1 Deep8",
        "K4^\u25a14",
        "H(6,6,10,15)",
    ]
    N_vals = np.array([12, 64, 36, 56, 256, 5400])
    core_vals = np.array([6, 10, 8, 14, 13, 34])
    x = np.arange(len(labels))
    w = 0.36
    ax2.bar(x - w / 2, N_vals, w, label=r"Ambient $N = \prod n_k$", color="#94a3b8", edgecolor="#334155")
    ax2.bar(x + w / 2, core_vals, w, label=r"Arrow-core bound $1 + \sum (n_k - 1)$", color="#0f766e", edgecolor="#134e4a")
    ax2.set_yscale("log")
    ax2.set_ylim(2, 14000)
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=18, ha="right")
    ax2.set_ylabel("Matrix dimension (log scale)")
    ax2.set_title(r"(b) Rank Upper Bound vs. Ambient Dimension $N$")
    ax2.legend(frameon=True, loc="upper left")
    ax2.grid(axis="y", ls=":", alpha=0.55)
    for xi, n_v, c_v in zip(x, N_vals, core_vals):
        ax2.text(xi + w / 2, c_v * 1.15, str(c_v), ha="center", va="bottom", fontsize=7.5, color="#0f766e", fontweight="bold")

    fig.tight_layout()
    fig.savefig(out_dir.joinpath("fig1_arrow_collapse.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2(out_dir: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))

    # Panel (a): p-adic sorted valuation law on H(6, 6, 10, 15)
    ax = axes[0]
    primes = ["p = 2", "p = 3", "p = 5"]
    # Factor valuations sorted ascending for q = (6, 6, 10, 15):
    # p=2: [0, 1, 1, 1] -> r=3 (idx 0):0, r=4 (idx 1):1 -> contributes 2^1 to s_4
    # p=3: [0, 1, 1, 1] -> r=3:0, r=4:1 -> contributes 3^1 to s_4
    # p=5: [0, 0, 1, 1] -> r=3:0, r=4:0 -> contributes 5^0 to s_4
    r3_vals = [0, 0, 0]
    r4_vals = [1, 1, 0]
    r5_vals = [2, 2, 2]  # Delta = 18900 = 2^2 * 3^3 * 5^2; s_5 = 3150 = 2^1 * 3^2 * 5^2 -> v_p(s_5)=[1,2,2]
    s5_vals = [1, 2, 2]
    x = np.arange(3)
    w = 0.24
    ax.bar(x - w, r3_vals, w, label=r"$v_p(s_{r=3}) = v_p(q)_{(1)}$", color="#64748b")
    ax.bar(x, r4_vals, w, label=r"$v_p(s_{r=4}) = v_p(q)_{(2)}$", color="#0284c7")
    ax.bar(x + w, s5_vals, w, label=r"$v_p(s_{r=5}) = v_p(\Delta / D_4)$", color="#b45309")
    ax.set_xticks(x)
    ax.set_xticklabels(primes)
    ax.set_ylim(0, 2.55)
    ax.set_yticks([0, 1, 2])
    ax.set_ylabel("Exact $p$-adic exponent $v_p(s_r)$")
    ax.set_title("(a) Local Valuation Law for $K_6$ \u25a1 $K_6$ \u25a1 $K_{10}$ \u25a1 $K_{15}$")
    ax.legend(frameon=True, loc="upper left")
    ax.grid(axis="y", ls=":", alpha=0.55)
    ax.text(1.0, 2.22, r"$\mathrm{SNF} = (1^{32},\, 6,\, 3150,\, 0^{5366})$",
            ha="center", fontsize=8.5, bbox=dict(boxstyle="round,pad=0.25", fc="#fffbeb", ec="#b45309"))

    # Panel (b): Homogeneous H(d, q) invariant factor s_{d+1} = d*q*(q-1) and Delta
    ax2 = axes[1]
    qs = np.arange(2, 8)
    for d, col, mk in [(2, "#0f766e", "o"), (3, "#0284c7", "s"), (4, "#7c3aed", "^")]:
        s_last = d * qs * (qs - 1)
        ax2.plot(qs, s_last, marker=mk, lw=1.8, color=col, label=f"$d={d}$: $s_{{d+1}} = {d}q(q-1)$")
    ax2.set_xticks(qs)
    ax2.set_xlabel("Clique size $q$ in homogeneous Hamming graph $H(d, q)$")
    ax2.set_ylabel(r"Top invariant factor $s_{d+1}$")
    ax2.set_title(r"(b) Homogeneous Top Factor $s_{d+1} = d\,q(q-1)$")
    ax2.legend(frameon=True, loc="upper left")
    ax2.grid(True, ls=":", alpha=0.55)

    fig.tight_layout()
    fig.savefig(out_dir.joinpath("fig2_mixed_hamming_lattice.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3(out_dir: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))

    # Panel (a): Universal Tree-Product Topological Collapse (independent of tree shape!)
    ax = axes[0]
    S_T_vals = np.arange(3, 14)
    rank_vals = S_T_vals + 1
    top_inv = 2 * S_T_vals
    ax.plot(S_T_vals, top_inv, "o-", color="#b91c1c", lw=2.0, label=r"Top factor $2 S_T$")
    ax.plot(S_T_vals, np.full_like(S_T_vals, 2), "s--", color="#1d4ed8", lw=1.8, label=r"Repeated factor $2$ (mult.\ $S_T - 2$)")
    ax.plot(S_T_vals, rank_vals, "^:", color="#0f766e", lw=1.8, label=r"Active rank $S_T + 1$")
    ax.set_xlabel(r"Total edge count $S_T = \sum_{k=1}^r (n_k - 1)$")
    ax.set_ylabel("Invariant factor / rank value")
    ax.set_title("(a) Universal Star Collapse $D(\\prod$ \u25a1 $T_k) \\sim_{\\mathbb{Z}} D(K_{1, S_T}) \\oplus 0$")
    ax.legend(frameon=True, loc="upper left")
    ax.grid(True, ls=":", alpha=0.55)
    ax.text(8.5, 6.0, "Identical across paths,\nstars, caterpillars,\nbinary trees",
            fontsize=8.2, ha="center", bbox=dict(boxstyle="round,pad=0.25", fc="#fef2f2", ec="#b91c1c"))

    # Panel (b): Hybrid Tree-Hamming Congruence Spectrum
    ax2 = axes[1]
    hybrids = [
        "P4 \u25a1 K3",
        "Fork5 \u25a1 P3 \u25a1 K4",
        "K1,3 \u25a1 Cat6 \u25a1 K4 \u25a1 K6",
        "Bin7 \u25a1 K3 \u25a1 K6 \u25a1 K9",
    ]
    # Exact non-unit invariant factors verified in data/f131_exact_verification.json:
    labels_tail = ["$2^1$", "$2^5$", "$2^8$", "$2^4, 6^1$"]
    top_hybrid = [26, 30, 134, 582]
    y = np.arange(len(hybrids))
    bars = ax2.barh(y, top_hybrid, height=0.52, color=["#0f766e", "#0284c7", "#7c3aed", "#b45309"], edgecolor="#1f2937")
    ax2.set_xscale("log")
    ax2.set_xlim(8, 3500)
    ax2.set_yticks(y)
    ax2.set_yticklabels(hybrids)
    ax2.set_xlabel(r"Top invariant factor $s_{\mathrm{top}}$ (log scale)")
    ax2.set_title("(b) Hybrid Reduction $T_1$ \u25a1 $\\cdots$ \u25a1 $T_r \\mapsto Q_{S_T}$")
    ax2.grid(axis="x", ls=":", alpha=0.55)
    for bar, val, tail in zip(bars, top_hybrid, labels_tail):
        ax2.text(val * 1.12, bar.get_y() + bar.get_height() / 2, f"$s_{{top}}={val}$ ({tail})",
                 va="center", fontsize=8.0, fontweight="bold")

    fig.tight_layout()
    fig.savefig(out_dir.joinpath("fig3_tree_hamming_hybrid.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    out_dir = Path(__file__).resolve().parents[2].joinpath("figures")
    out_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(out_dir)
    make_fig2(out_dir)
    make_fig3(out_dir)
    print("F131_FIGURES_GENERATED_OK")


if __name__ == "__main__":
    main()
