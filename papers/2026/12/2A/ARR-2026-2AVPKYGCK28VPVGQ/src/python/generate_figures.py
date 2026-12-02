"""
Publication-quality figure generator for Frontier F73 (ARR-2026-2AVPKYGCK28VPVGQ).
Generates 3 clean PDF/PNG figures in figures/:
  1. fig1_fourband_symbols_and_szego.pdf: (a) Bounded 4-band Toeplitz symbols
     p_k(theta) = -2 + 2 cos(theta) - 2 cos((k-1)theta) + 2 cos(k theta) for k=2,3,4,5
     showing non-positivity at k=2 vs positive lobes for k>=3; (b) Exact Szego
     positive-inertia density floor((k-1)/2)*ceil((k-1)/2)/(k(k-1)) -> 1/4 compared
     to exact n=240 numerical ratios.
  2. fig2_twopath_cap_and_kpath_breakdown.pdf: (a) Sharp spectral cap lambda_2(D(P_n^k))
     for k=1 (limit -1/2), k=2 (limit -1/4), vs linear blowup for k=3,4,5;
     (b) Exact Graham-Pollak breakdown onset n_crit(k) showing transition to n_crit=k+3
     for all k>=9 (det(Q) = 8 - k).
  3. fig3_multistar_bifurcation_map.pdf: Complete (k, a) bifurcation diagram for
     multi-starred k-trees T_k(a^{k+1}), comparing adjacency threshold lambda_2(A)<=1
     (a<=2) against distance inertia n_+(D), highlighting exact duality (k=2,3),
     enhanced kernel k+1=5 at (k=4,a=2), and symmetric-block breakdown at k>=5.
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.4,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 220,
})


def make_fig1(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    theta = np.linspace(0.0, np.pi, 1000)
    styles = [
        (2, r"$k = 2$: $-4\sin^2\theta \leq 0$", "#1f4e79", "-", 2.0),
        (3, r"$k = 3$ (1 pos. lobe)", "#dc2626", "-", 1.7),
        (4, r"$k = 4$ (1 pos. lobe)", "#2e8b57", "--", 1.6),
        (5, r"$k = 5$ (2 pos. lobes)", "#c05621", "-.", 1.6),
    ]
    for k, lbl, col, ls, lw in styles:
        p = -2.0 + 2.0 * np.cos(theta) - 2.0 * np.cos((k - 1) * theta) + 2.0 * np.cos(k * theta)
        ax1.plot(theta / np.pi, p, color=col, linestyle=ls, linewidth=lw, label=lbl)
        if k == 3:
            ax1.fill_between(theta / np.pi, 0.0, np.maximum(p, 0.0), color="#dc2626", alpha=0.14)

    ax1.axhline(0.0, color="black", linewidth=0.9, linestyle=":")
    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(-6.8, 3.0)
    ax1.set_xlabel(r"Normalized frequency $\theta / \pi \in [0, 1]$")
    ax1.set_ylabel(r"Four-band symbol $p_k(\theta)$")
    ax1.set_title(r"(a) Bounded Four-Band Toeplitz Symbols $p_k(\theta)$")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="lower right", framealpha=0.92)

    # Panel B: Szego density vs exact n=240 ratios
    ks = np.arange(1, 19)
    theory = []
    for k in ks:
        if k <= 2:
            theory.append(0.0)
        else:
            M = (k - 1) // 2
            theory.append((M * (k - 1 - M)) / (k * (k - 1)))
    emp_ks = np.arange(1, 13)
    emp_vals = []
    n = 240
    idx = np.arange(n)
    for k in emp_ks:
        D = (np.abs(idx[:, None] - idx[None, :]) + k - 1) // k
        eigs = np.linalg.eigvalsh(D)
        emp_vals.append(np.sum(eigs > 1e-8) / n)

    ax2.step(ks, theory, where="mid", color="#1f4e79", linewidth=1.9,
             label=r"Exact Szego limit $\frac{\lfloor(k-1)/2\rfloor\lceil(k-1)/2\rceil}{k(k-1)}$")
    ax2.scatter(emp_ks, emp_vals, color="#dc2626", s=46, zorder=6, edgecolor="black", linewidth=0.6,
                label=r"Numerical $n_+(D(P_{240}^k)) / 240$")
    ax2.axhline(0.25, color="#475569", linestyle="--", linewidth=1.3, label=r"Asymptotic ceiling $1/4$")
    ax2.set_xlim(0.5, 18.5)
    ax2.set_ylim(-0.015, 0.285)
    ax2.set_xticks(range(1, 19, 2))
    ax2.set_xlabel(r"Treewidth parameter $k$ of $k$-path $P_n^k$")
    ax2.set_ylabel(r"Positive distance-inertia density $n_+ / n$")
    ax2.set_title(r"(b) Graham-Pollak Breakdown Density vs. Szego Limit")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="lower right", framealpha=0.92)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig1_fourband_symbols_and_szego.pdf"))
    fig.savefig(fig_dir.joinpath("fig1_fourband_symbols_and_szego.png"))
    plt.close(fig)


def make_fig2(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    ns = np.arange(6, 51, 2)
    for k, lbl, col, mk in [
        (1, r"$k = 1$ ($P_n$, cap $-1/2$)", "#1f4e79", "o"),
        (2, r"$k = 2$ ($P_n^2$, cap $-1/4$)", "#2e8b57", "s"),
        (3, r"$k = 3$ ($P_n^3$, linear blowup)", "#dc2626", "^"),
        (4, r"$k = 4$ ($P_n^4$, linear blowup)", "#c05621", "d"),
    ]:
        l2 = []
        for n in ns:
            idx = np.arange(n)
            D = (np.abs(idx[:, None] - idx[None, :]) + k - 1) // k
            eigs = np.linalg.eigvalsh(D)
            l2.append(eigs[-2])
        ax1.plot(ns, l2, color=col, marker=mk, markersize=3.8, linewidth=1.6, label=lbl)

    ax1.axhline(0.0, color="black", linestyle=":", linewidth=1.0)
    ax1.axhline(-0.25, color="#2e8b57", linestyle="--", linewidth=0.9, alpha=0.7)
    ax1.axhline(-0.5, color="#1f4e79", linestyle="--", linewidth=0.9, alpha=0.7)
    ax1.set_xlabel(r"Order $n$ of $k$-path $P_n^k$")
    ax1.set_ylabel(r"Second-largest distance eigenvalue $\lambda_2(D(P_n^k))$")
    ax1.set_title(r"(a) Sharp Negative Caps ($k=1,2$) vs. Linear Blowup ($k \geq 3$)")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper left", framealpha=0.92)

    # Panel B: Exact breakdown onset n_crit(k) for k = 3..15
    ks = list(range(3, 16))
    first_nonneg = []
    first_pos = []
    for k in ks:
        fn = None
        fp = None
        for n in range(k + 2, 26):
            idx = np.arange(n)
            D = (np.abs(idx[:, None] - idx[None, :]) + k - 1) // k
            eigs = np.linalg.eigvalsh(D)
            if fn is None and eigs[-2] >= -1e-9:
                fn = n
            if fp is None and eigs[-2] > 1e-9:
                fp = n
                break
        first_nonneg.append(fn)
        first_pos.append(fp)

    ax2.plot(ks, [k + 3 for k in ks], color="#475569", linestyle="--", linewidth=1.4,
             label=r"Universal bound $n = k + 3$ ($\det Q = 8 - k$)")
    ax2.plot(ks, first_pos, color="#dc2626", marker="o", markersize=5.5, linewidth=1.7,
             label=r"First strict breakdown $n_+(D) \geq 2$")
    ax2.plot(ks, first_nonneg, color="#1f4e79", marker="s", markersize=4.8, linewidth=1.3, linestyle=":",
             label=r"First non-negative $\lambda_2(D) \geq 0$")
    ax2.scatter([8], [11], color="#f59e0b", s=85, marker="D", edgecolor="black", zorder=7,
                label=r"Exact zero $P_{11}^8$ ($\det Q = 0$)")
    ax2.set_xticks(ks)
    ax2.set_xlabel(r"Treewidth parameter $k$")
    ax2.set_ylabel(r"Critical order $n$")
    ax2.set_title(r"(b) Exact Onset $n_{\mathrm{crit}}(k)$ of Graham-Pollak Breakdown")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", framealpha=0.92, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig2_twopath_cap_and_kpath_breakdown.pdf"))
    fig.savefig(fig_dir.joinpath("fig2_twopath_cap_and_kpath_breakdown.png"))
    plt.close(fig)


def make_fig3(fig_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(7.8, 4.3))
    ks = list(range(2, 11))
    as_ = list(range(1, 7))
    # Regime codes:
    # 0 = GP holds (n_+=1, n_0=0) AND lambda_2(A) < 1
    # 1 = Critical boundary: lambda_2(A)=1 (mult k) AND lambda_2(D)=0 (mult k for k=2,3; mult k+1 for k=4)
    # 2 = Symmetric-block GP breakdown ONLY (n_+(D)=2 while lambda_2(A) <= 1!)
    # 3 = Both broken (lambda_2(A) > 1 AND n_+(D) >= k + 1)
    grid = np.zeros((len(as_), len(ks)), dtype=int)
    for ri, a in enumerate(as_):
        for ci, k in enumerate(ks):
            det_qd = (k * k - 2 * k - 4) * a - 2 * k
            if a <= 1:
                grid[ri, ci] = 0 if det_qd < 0 else 2
            elif a == 2:
                grid[ri, ci] = 1 if det_qd <= 0 else 2
            else:
                grid[ri, ci] = 3

    from matplotlib.colors import ListedColormap
    cmap = ListedColormap(["#bbf7d0", "#fde047", "#fdba74", "#fca5a5"])
    ax.imshow(grid, origin="lower", aspect="auto", cmap=cmap, extent=[1.5, 10.5, 0.5, 6.5])

    for ri, a in enumerate(as_):
        for ci, k in enumerate(ks):
            det_qd = (k * k - 2 * k - 4) * a - 2 * k
            sym_p = 1 if det_qd <= 0 else 2
            sym_z = 1 if det_qd == 0 else 0
            if a == 1:
                dp, dz = sym_p, sym_z
            elif a == 2:
                dp, dz = sym_p, k + sym_z
            else:
                dp, dz = sym_p + k, sym_z
            txt = f"({dp},{dz})"
            fw = "bold" if (k == 4 and a == 2) else "normal"
            ax.text(k, a, txt, ha="center", va="center", fontsize=8.0, fontweight=fw, color="#111827")

    ax.axhline(2.5, color="#1f4e79", linestyle="--", linewidth=1.8)
    ax.text(6.0, 2.62, r"Adjacency threshold $\lambda_2(A) \leq 1$ ($a \leq 2$)", color="#1f4e79",
            fontsize=8.8, ha="center", fontweight="bold")
    ax.axvline(4.5, color="#991b1b", linestyle=":", linewidth=1.6)
    ax.text(4.62, 6.22, r"$\det Q_D > 0$ for $k \geq 5$", color="#991b1b", fontsize=8.2)

    from matplotlib.patches import Patch
    handles = [
        Patch(facecolor="#bbf7d0", edgecolor="black", label=r"Both hold: $\lambda_2(A)<1$ & $n_+(D)=1$"),
        Patch(facecolor="#fde047", edgecolor="black", label=r"Coincident criticality $a=2$ ($k=2,3$: $n_0=k$; $k=4$: $n_0=5$)"),
        Patch(facecolor="#fdba74", edgecolor="black", label=r"Distance-only breakdown ($n_+(D)=2$, $\lambda_2(A)\leq 1$)"),
        Patch(facecolor="#fca5a5", edgecolor="black", label=r"Both broken ($a \geq 3$: $\lambda_2(A)>1$, $n_+(D) \geq k+1$)"),
    ]
    ax.set_xticks(ks)
    ax.set_yticks(as_)
    ax.set_xlabel(r"Treewidth parameter $k$ in $T_k(a^{k+1})$")
    ax.set_ylabel(r"Leaves per facet $a$")
    ax.set_title(r"Exact $(n_+(D), n_0(D))$ Bifurcation Map on Multi-Starred $k$-Trees $T_k(a^{k+1})$")
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, -0.15), ncol=2, framealpha=0.95, fontsize=7.8)
    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig3_multistar_bifurcation_map.pdf"), bbox_inches="tight")
    fig.savefig(fig_dir.joinpath("fig3_multistar_bifurcation_map.png"), bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root.joinpath("figures")
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir)
    make_fig2(fig_dir)
    make_fig3(fig_dir)
    print("F73_FIGURES_DONE=True")


if __name__ == "__main__":
    main()
