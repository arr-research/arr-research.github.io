"""
Publication-quality figure generator for Frontier F72 (ARR-2026-50GYXTNMTH87HTDY).
Generates 3 crisp PDF/PNG figures in figures/:
  1. fig1_phase_diagram_switching.pdf: Exact complex switching phase cos(theta*)
     across K_t x K_t (p=1,2,3 and balanced p=floor(t/2)) and T(m) (K_{m-1}),
     highlighting the unique real points (t=4,p=2; t=6,p=1; m=11), the exact
     Eisenstein points (t=18, m=29 at cos=-1/2), and the tetrahedral asymptote -1/3.
  2. fig2_lattice_two_param_heatmap.pdf: Complete (t, p) feasibility and phase
     map for K_t x K_t switched on p parallel lines (3 <= t <= 20, 1 <= p <= t-1),
     showing the exact boundary 3(t-2)p(t-p) = 2t(t-1), infeasible zone, unique
     real points, and continuous complex continuum.
  3. fig3_ratio_matching_and_obstruction.pdf: Two-panel comparison showing
     (a) the Cartesian ratio-matching monoid lattice of distance-scaling ratios
     gamma = c/n (gamma = 1/4 four-generator family, 1/3, 3/10) and
     (b) the kernel-projection obstruction on K_6 x G_36^Sw showing the exact
     two strictly positive eigenvalues (1.433 and 502.567) vs transmission-regular
     K_6 x K_6 x K_6.
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.5,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 220,
})


def make_fig1(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), sharey=True)

    # Panel A: Lattice K_t x K_t
    ts = np.arange(4, 31)
    for p, label, color, marker in [
        (1, r"$p = 1$ (single line)", "#1f4e79", "o"),
        (2, r"$p = 2$ (two lines)", "#2e8b57", "s"),
        (3, r"$p = 3$ (three lines)", "#c05621", "^"),
    ]:
        t_valid = [t for t in ts if t > p]
        vals = [1.0 - 4.0 * t * (t - 1) / (3.0 * (t - 2) * p * (t - p)) for t in t_valid]
        ax1.plot(t_valid, vals, color=color, marker=marker, markersize=4.2, linewidth=1.6, label=label)

    # Balanced p = floor(t/2)
    t_bal = np.arange(4, 31)
    v_bal = [
        1.0 - 4.0 * t * (t - 1) / (3.0 * (t - 2) * (t // 2) * (t - t // 2))
        for t in t_bal
    ]
    ax1.plot(t_bal, v_bal, color="#6b46c1", linestyle="--", linewidth=1.6, label=r"$p = \lfloor t/2 \rfloor$ (balanced)")

    ax1.axhline(-1.0, color="#991b1b", linestyle=":", linewidth=1.3, label=r"Real boundary $\cos\theta = -1$")
    ax1.axhline(-1.0 / 3.0, color="#475569", linestyle="-.", linewidth=1.2, label=r"Tetrahedral limit $-1/3$")
    ax1.axhline(-0.5, color="#b45309", linestyle=":", linewidth=1.0, alpha=0.75)

    # Highlight special points
    ax1.scatter([6, 4], [-1.0, -1.0], color="#dc2626", s=65, zorder=6, edgecolor="black", linewidth=0.8)
    ax1.annotate(r"Suil O $G_{36}^{\mathrm{Sw}}$ ($t=6, p=1$)", xy=(6, -1.0), xytext=(8.0, -1.16),
                 fontsize=8.2, arrowprops=dict(arrowstyle="->", color="#991b1b", lw=0.9))
    ax1.annotate(r"$\mathrm{Clebsch}^c$ ($4,2$)", xy=(4, -1.0), xytext=(4.6, -0.78),
                 fontsize=8.0, arrowprops=dict(arrowstyle="->", color="#991b1b", lw=0.9))
    ax1.scatter([18], [-0.5], color="#d97706", s=65, marker="D", zorder=6, edgecolor="black", linewidth=0.8)
    ax1.annotate(r"Eisenstein $\omega_3$ ($t=18$)", xy=(18, -0.5), xytext=(17.5, -0.82),
                 fontsize=8.2, arrowprops=dict(arrowstyle="->", color="#b45309", lw=0.9))

    ax1.axhspan(-1.35, -1.0, color="#fee2e2", alpha=0.45)
    ax1.set_xlim(3.5, 30.5)
    ax1.set_ylim(-1.32, 1.02)
    ax1.set_xlabel(r"Lattice parameter $t$ in $K_t \times K_t$ ($n = t^2$)")
    ax1.set_ylabel(r"Exact switching phase $\cos\theta^*$")
    ax1.set_title(r"(a) Lattice Family $K_t \times K_t$ ($p$ parallel lines)")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="lower right", framealpha=0.92)

    # Panel B: Triangular T(m)
    ms = np.arange(8, 36)
    vals_m = [-(m + 7.0) / (3.0 * (m - 5.0)) for m in ms]
    ax2.plot(ms, vals_m, color="#1f4e79", marker="o", markersize=4.4, linewidth=1.8,
             label=r"$T(m)$ switched on $K_{m-1}$")
    ax2.axhline(-1.0, color="#991b1b", linestyle=":", linewidth=1.3, label=r"Real boundary $\cos\theta = -1$")
    ax2.axhline(-1.0 / 3.0, color="#475569", linestyle="-.", linewidth=1.2, label=r"Tetrahedral limit $-1/3$")
    ax2.axhline(-0.5, color="#b45309", linestyle=":", linewidth=1.0, alpha=0.75)

    ax2.scatter([11], [-1.0], color="#dc2626", s=65, zorder=6, edgecolor="black", linewidth=0.8)
    ax2.annotate(r"Suil O $G_{55}^{\mathrm{Sw}}$ ($m=11$)", xy=(11, -1.0), xytext=(13.2, -1.16),
                 fontsize=8.2, arrowprops=dict(arrowstyle="->", color="#991b1b", lw=0.9))
    ax2.scatter([29], [-0.5], color="#d97706", s=65, marker="D", zorder=6, edgecolor="black", linewidth=0.8)
    ax2.annotate(r"Eisenstein $\omega_3$ ($m=29$)", xy=(29, -0.5), xytext=(22.0, -0.78),
                 fontsize=8.2, arrowprops=dict(arrowstyle="->", color="#b45309", lw=0.9))

    ax2.axhspan(-1.35, -1.0, color="#fee2e2", alpha=0.45)
    ax2.set_xlim(7.5, 35.5)
    ax2.set_xlabel(r"Triangular parameter $m$ in $T(m)$ ($n = m(m-1)/2$)")
    ax2.set_title(r"(b) Triangular Family $T(m)$ (maximal clique $K_{m-1}$)")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper right", framealpha=0.92)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig1_phase_diagram_switching.pdf"))
    fig.savefig(fig_dir.joinpath("fig1_phase_diagram_switching.png"))
    plt.close(fig)


def make_fig2(fig_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    t_vals = list(range(3, 19))
    p_vals = list(range(1, 18))
    grid = np.full((len(p_vals), len(t_vals)), np.nan)

    real_pts = []
    infeas_pts = []
    eisen_pts = []

    for ci, t in enumerate(t_vals):
        for ri, p in enumerate(p_vals):
            if p >= t:
                continue
            cos_v = 1.0 - 4.0 * t * (t - 1) / (3.0 * (t - 2) * p * (t - p))
            if cos_v < -1.0 - 1e-12:
                infeas_pts.append((t, p))
            else:
                grid[ri, ci] = cos_v
                if abs(cos_v + 1.0) < 1e-12:
                    real_pts.append((t, p))
                elif abs(cos_v + 0.5) < 1e-12:
                    eisen_pts.append((t, p))

    im = ax.imshow(
        grid,
        origin="lower",
        aspect="auto",
        cmap="coolwarm",
        vmin=-1.0,
        vmax=0.85,
        extent=[2.5, 18.5, 0.5, 17.5],
    )
    cbar = fig.colorbar(im, ax=ax, pad=0.02)
    cbar.set_label(r"Exact switching cosine $\cos\theta^*(t, p)$")

    if infeas_pts:
        ix, iy = zip(*infeas_pts)
        ax.scatter(ix, iy, marker="x", color="#475569", s=48, linewidths=1.5, label=r"Infeasible ($\cos\theta^* < -1$)")
    if real_pts:
        rx, ry = zip(*real_pts)
        ax.scatter(rx, ry, marker="o", color="#dc2626", edgecolor="black", s=85, zorder=6,
                   label=r"Unique real points ($\cos\theta^* = -1$)")
    if eisen_pts:
        ex, ey = zip(*eisen_pts)
        ax.scatter(ex, ey, marker="D", color="#f59e0b", edgecolor="black", s=75, zorder=6,
                   label=r"Eisenstein $\omega_3$ ($\cos\theta^* = -1/2$)")

    ax.set_xticks(t_vals)
    ax.set_yticks(range(1, 18, 2))
    ax.set_xlabel(r"Lattice order $t$ ($n = t^2$)")
    ax.set_ylabel(r"Number of switched parallel lines $p$ ($1 \leq p \leq t - 1$)")
    ax.set_title(r"$E_{t-2}$-Equitable Real and Complex Switching Classification on $K_t \times K_t$")
    ax.legend(loc="upper left", framealpha=0.92)
    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig2_lattice_two_param_heatmap.pdf"))
    fig.savefig(fig_dir.joinpath("fig2_lattice_two_param_heatmap.png"))
    plt.close(fig)


def make_fig3(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    # Panel A: Ratio-matched non-DR D_3^0 examples (diameter vs log10(n), colored by ratio gamma)
    examples = [
        (r"$K_3 \times K_3[2]$", 3, 18, "1/3", "#1f4e79", (0.08, 0.04)),
        (r"$K_3^{\times 2} \times K_3[2]$", 4, 54, "1/3", "#1f4e79", (0.08, -0.10)),
        (r"$K_4 \times K_4[2]$", 3, 32, "1/4", "#2e8b57", (0.08, 0.03)),
        (r"$\mathrm{Clebsch}^c \times K_4,\; \mathrm{Shrik.} \times K_4 \sim K_4^{\times 3}$ ($n=64$)", 3, 64, "1/4", "#2e8b57", (0.10, -0.02)),
        (r"$P \times \overline{P}$", 4, 100, "3/10", "#c05621", (0.08, 0.04)),
        (r"$P^{\times 2} \times \overline{P}$", 6, 1000, "3/10", "#c05621", (-1.15, 0.06)),
    ]
    for lbl, diam, n_v, gam, col, (dx, dy) in examples:
        ax1.scatter([diam], [np.log10(n_v)], color=col, s=68, edgecolor="black", linewidth=0.7, zorder=5)
        ax1.text(diam + dx, np.log10(n_v) + dy, f"{lbl}", fontsize=7.9)

    legend_handles = [
        Patch(facecolor="#1f4e79", edgecolor="black", label=r"$\gamma = 1/3$ ($K_3, K_3[2]$)"),
        Patch(facecolor="#2e8b57", edgecolor="black", label=r"$\gamma = 1/4$ ($K_4, K_4[2], \mathrm{Clebsch}^c, \mathrm{Shrik.}$)"),
        Patch(facecolor="#c05621", edgecolor="black", label=r"$\gamma = 3/10$ ($P, \overline{P}$)"),
    ]
    ax1.set_xlim(2.5, 6.6)
    ax1.set_ylim(1.0, 3.35)
    ax1.set_xticks([3, 4, 5, 6])
    ax1.set_xlabel(r"Graph diameter $\mathrm{diam}(G)$")
    ax1.set_ylabel(r"Order $\log_{10} |V(G)|$")
    ax1.set_title(r"(a) Ratio-Matched Non-Distance-Regular $\mathcal{D}_3^0$ Monoids")
    ax1.grid(True, alpha=0.25)
    ax1.legend(handles=legend_handles, loc="lower right", framealpha=0.92, fontsize=7.6)

    # Panel B: Positive spectrum split of K_6 x G_36^Sw (Theorem 2.2) vs K_6^3
    # In K_6 x G_36^Sw (n=216): exact eigs are -36 (mult 14), 0 (mult 200), +1.43264 (mult 1), +502.56736 (mult 1)
    # In K_6 x K_6 x K_6 (n=216): exact eigs are -36 (mult 15), 0 (mult 200), +540 (mult 1)
    labels = [r"$K_6^{\times 3}$ (TR)", r"$K_6 \times G_{36}^{\mathrm{Sw}}$ (non-TR)"]
    x = np.arange(2)
    # Plot exact positive eigenvalues on symlog scale or two bars showing lambda_2 > 0!
    lam1 = [540.0, 502.56736]
    lam2 = [0.0, 1.43264]
    w = 0.34
    bars1 = ax2.bar(x - w / 2, lam1, width=w, color="#1f4e79", edgecolor="black", label=r"Top eigenvalue $\lambda_1$")
    bars2 = ax2.bar(x + w / 2, lam2, width=w, color="#dc2626", edgecolor="black", label=r"Second eigenvalue $\lambda_2$")
    ax2.set_yscale("symlog", linthresh=1.0)
    ax2.set_ylim(0, 1200)
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylabel(r"Nonnegative distance eigenvalues (symlog)")
    ax2.set_title(r"(b) Kernel-Projection Obstruction on $K_6 \times G_{36}^{\mathrm{Sw}}$")
    ax2.grid(True, axis="y", alpha=0.25)

    ax2.text(0 - w / 2, 540 * 1.15, "540.0", ha="center", va="bottom", fontsize=8.5)
    ax2.text(0 + w / 2, 0.15, "0.0\n(in $\\mathcal{D}_3^0$)", ha="center", va="bottom", fontsize=8.0, color="#15803d")
    ax2.text(1 - w / 2, 502.57 * 1.15, "502.57", ha="center", va="bottom", fontsize=8.5)
    ax2.text(1 + w / 2, 1.43264 * 1.35, "1.433 > 0\n(4 eigs!)", ha="center", va="bottom", fontsize=8.0, color="#b91c1c", fontweight="bold")
    ax2.legend(loc="upper right", framealpha=0.92)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig3_ratio_matching_and_obstruction.pdf"))
    fig.savefig(fig_dir.joinpath("fig3_ratio_matching_and_obstruction.png"))
    plt.close(fig)


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root.joinpath("figures")
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir)
    make_fig2(fig_dir)
    make_fig3(fig_dir)
    print("F72_FIGURES_DONE=True")


if __name__ == "__main__":
    main()
