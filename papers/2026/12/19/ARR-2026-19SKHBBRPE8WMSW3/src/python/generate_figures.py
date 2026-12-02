#!/usr/bin/env python3
"""Generate publication-quality figures for Frontier F69 (ARR-2026-19SKHBBRPE8WMSW3)."""

import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG_DIR = Path(__file__).resolve().parents[2].joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
})


def fig1_bloch_mub_dichotomy():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)

    # Panel (a): MUB threshold k <= dim_R(F) + 1 on K_k[2]
    ks = [2, 3, 4, 5, 6]
    s2 = -math.sqrt(2.0)

    # Exact values for R (exact -sqrt(2) at k=2, exact -2 for k>=3)
    y_unw = [-2.0, -2.0, -2.0, -2.0, -2.0]
    y_R = [s2, -2.0, -2.0, -2.0, -2.0]
    # For C: exact -sqrt(2) for k<=3; strict upper bound < -sqrt(2) for k>=4 (schematic drop shown with open markers)
    # Wait: compute actual numerical optimum or tight Bloch-sphere values? Better: show EXACT attainment status!
    # We plot exact attainment levels: attained = -sqrt(2), obstructed = shaded strict gap below -sqrt(2)!
    ax1.axhline(-2.0, color="#64748b", linestyle="--", linewidth=1.2, label=r"CGSS barrier $\lambda_{\min} = -2$")
    ax1.axhline(s2, color="#0f766e", linestyle=":", linewidth=1.3, label=r"Universal ceiling $-\sqrt{2} \approx -1.414$")

    # Plot exact R curve
    ax1.plot(ks, y_R, "o-", color="#b45309", linewidth=2.0, markersize=6.5, label=r"$\lambda_{\min}^{\mathbb{R},\max}(K_k[2])$ (exact)")
    # Plot exact attainment points for C (k=2,3) and H (k=2,3,4,5)
    ax1.scatter([2, 3], [s2, s2], marker="s", s=70, color="#1d4ed8", zorder=5, label=r"$\mathbb{C}$ attains $-\sqrt{2}$ ($k \leq 3$)")
    ax1.scatter([2, 3, 4, 5], [s2, s2, s2, s2], marker="D", s=42, facecolors="none", edgecolors="#7c3aed", linewidths=1.8, zorder=6, label=r"$\mathbb{H}$ attains $-\sqrt{2}$ ($k \leq 5$)")

    # Mark strict obstructions (k >= 4 for C, k >= 6 for H) with downward arrows from -sqrt(2)
    for k_obs, lbl, col, dx in [(4, r"$\mathbb{C} < -\sqrt{2}$", "#1d4ed8", -0.18), (5, "", "#1d4ed8", -0.18), (6, r"$\mathbb{H} < -\sqrt{2}$", "#7c3aed", 0.0)]:
        ax1.annotate("", xy=(k_obs + dx, s2 - 0.32), xytext=(k_obs + dx, s2 - 0.02),
                     arrowprops=dict(arrowstyle="->", color=col, lw=1.6))
        if lbl:
            ax1.text(k_obs + dx, s2 - 0.42, lbl, color=col, fontsize=8.0, ha="center", fontweight="bold")

    ax1.set_xticks(ks)
    ax1.set_xticklabels([fr"$K_{k}[2]$" for k in ks])
    ax1.set_ylim(-2.30, -1.15)
    ax1.set_ylabel(r"Maximal least eigenvalue $\lambda_{\min}^{\mathbb{F},\max}$")
    ax1.set_title(r"(a) Exact Bloch-Sphere Dichotomy $k \leq \dim_{\mathbb{R}}(\mathbb{F}) + 1$")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=7.6)
    ax1.grid(axis="y", alpha=0.25)

    # Panel (b): Exhaustive 128-class real switching distribution on K_3[2]
    edges = [(i, j) for i in range(6) for j in range(i + 1, 6) if i // 2 != j // 2]
    tree = {(0, 2), (0, 3), (0, 4), (0, 5), (1, 2)}
    chords = [e for e in edges if e not in tree]
    lmins = []
    for mask in range(1 << 7):
        A = np.zeros((6, 6))
        for u, v in tree:
            A[u, v] = A[v, u] = 1.0
        for idx, (u, v) in enumerate(chords):
            s = -1.0 if (mask >> idx) & 1 else 1.0
            A[u, v] = A[v, u] = s
        lmins.append(round(float(np.linalg.eigvalsh(A)[0]), 6))
    vals, counts = np.unique(lmins, return_counts=True)
    ax2.bar(vals, counts, width=0.09, color="#d97706", edgecolor="#78350f", alpha=0.88, label=r"All $2^7 = 128$ real classes")
    ax2.axvline(-2.0, color="#64748b", linestyle="--", linewidth=1.2)
    ax2.axvline(s2, color="#1d4ed8", linestyle="-", linewidth=2.0, label=r"$\mathbb{C}$-MUB $M_6/\sqrt{2}$: $-\sqrt{2}$")
    ax2.annotate(r"Real max $= -2$" + "\n(exact, 128/128)", xy=(-2.0, 22), xytext=(-2.75, 29),
                 arrowprops=dict(arrowstyle="->", color="#78350f", lw=1.2), fontsize=8.2, color="#78350f", ha="center")
    ax2.annotate(r"$\mathbb{C}$ elevation" + "\n" + r"$-\sqrt{2} \approx -1.414$", xy=(s2, 16), xytext=(-1.72, 27),
                 arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.2), fontsize=8.2, color="#1d4ed8", ha="center")
    ax2.set_xlim(-4.25, -1.15)
    ax2.set_ylim(0, 38)
    ax2.set_xlabel(r"Least eigenvalue $\lambda_{\min}(A(K_3[2], \omega))$")
    ax2.set_ylabel("Number of switching classes")
    ax2.set_title(r"(b) Exhaustive Real Switching Audit of $K_3[2]$ vs. $\mathbb{C}$-MUB")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8.0)
    ax2.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_bloch_mub_dichotomy.pdf"))
    plt.close(fig)


def fig2_cgss_barrier_elevation():
    fig, ax = plt.subplots(figsize=(9.6, 4.1), dpi=300)

    graphs = [r"$K_3[2]$", r"$K_4[2]$", r"$K_5[2]$", r"$K_4[3]$", r"$K_5[4]$", r"$Q_3$", r"$Q_4$", r"$Q_5$"]
    x = np.arange(len(graphs))
    w = 0.24

    unw = [-2.0, -2.0, -2.0, -3.0, -4.0, -3.0, -4.0, -5.0]
    # Exact upper/attained values for R (where known exact or tight upper bound <= -2)
    real_vals = [-2.0, -2.0, -2.0, -2.0, -2.05, -math.sqrt(3.0), -2.0, -math.sqrt(5.0)]
    # Best quantum F in {C, H}
    quant_vals = [-math.sqrt(2.0), -math.sqrt(2.0), -math.sqrt(2.0), -math.sqrt(3.0), -2.0, -math.sqrt(3.0), -2.0, -math.sqrt(5.0)]
    quant_labels = [r"$\mathbb{C}$", r"$\mathbb{H}$", r"$\mathbb{H}$", r"$\mathbb{C}$", r"$\mathbb{C}$", r"$\mathbb{R}$", r"$\mathbb{R}$", r"$\mathbb{R}$"]

    ax.axhspan(-2.0, -1.0, color="#dcfce7", alpha=0.45, zorder=0, label=r"CGSS-elevated regime ($\lambda_{\min} \geq -2$)")
    ax.axhline(-2.0, color="#15803d", linestyle="--", linewidth=1.4, zorder=1)

    ax.bar(x - w, unw, width=w, color="#94a3b8", edgecolor="#334155", label=r"Unweighted $\lambda_{\min}^{\mathrm{u}}$")
    # For K_4[3] and K_5[4], mark real bars as upper bounds <= -2 / < -2
    real_bars = ax.bar(x, real_vals, width=w, color="#f59e0b", edgecolor="#92400e", label=r"Real $\lambda_{\min}^{\mathbb{R},\max}$ (or upper bound on $K_4[3], K_5[4]$)")
    real_bars[3].set_hatch("//")
    real_bars[4].set_hatch("//")
    q_bars = ax.bar(x + w, quant_vals, width=w, color="#2563eb", edgecolor="#1e3a8a", label=r"Optimal $\mathbb{F} \in \{\mathbb{R}, \mathbb{C}, \mathbb{H}\}$ MUB / Huang gain")
    q_bars[1].set_facecolor("#7c3aed")
    q_bars[2].set_facecolor("#7c3aed")

    for idx in range(len(graphs)):
        ax.text(x[idx] + w, quant_vals[idx] + 0.14, quant_labels[idx], ha="center", va="bottom",
                fontsize=8.2, fontweight="bold", color="#1e293b")

    ax.set_xticks(x)
    ax.set_xticklabels(graphs)
    ax.set_ylim(-5.35, -1.05)
    ax.set_ylabel(r"Least eigenvalue $\lambda_{\min}$")
    ax.set_title(r"Quantum Elevation Across the Cameron--Goethals--Seidel--Shult $-2$ Barrier")
    ax.legend(loc="lower left", ncol=2, frameon=True, framealpha=0.94, fontsize=7.8)
    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_cgss_barrier_elevation.pdf"))
    plt.close(fig)


def fig3_mub_certificates_spectra():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel (a): Two-eigenvalue spectra of the five exact MUB certificates
    certs = [
        (r"$K_3[2]$ ($\mathbb{C}$)", -math.sqrt(2.0), 2 * math.sqrt(2.0), 4, 2, "#1d4ed8"),
        (r"$K_4[2]$ ($\mathbb{H}$)", -math.sqrt(2.0), 3 * math.sqrt(2.0), 6, 2, "#7c3aed"),
        (r"$K_5[2]$ ($\mathbb{H}$)", -math.sqrt(2.0), 4 * math.sqrt(2.0), 8, 2, "#7c3aed"),
        (r"$K_4[3]$ ($\mathbb{C}$)", -math.sqrt(3.0), 3 * math.sqrt(3.0), 9, 3, "#0f766e"),
        (r"$K_5[4]$ ($\mathbb{C}$)", -2.0, 8.0, 16, 4, "#0f766e"),
    ]
    y_pos = np.arange(len(certs))
    ax1.axvline(-2.0, color="#15803d", linestyle="--", linewidth=1.2, label=r"CGSS $-2$ barrier")
    ax1.axvline(0.0, color="#94a3b8", linestyle=":", linewidth=1.0)
    for idx, (name, lmin, lmax, mmin, mmax, col) in enumerate(certs):
        ax1.plot([lmin, lmax], [idx, idx], "-", color=col, linewidth=1.4, alpha=0.55)
        ax1.scatter([lmin], [idx], s=32 + 5 * mmin, color=col, zorder=5)
        ax1.scatter([lmax], [idx], s=32 + 5 * mmax, color=col, marker="D", zorder=5)
        ax1.text(lmin - 0.25, idx + 0.16, fr"$({mmin})$", fontsize=7.6, ha="right", color=col)
        ax1.text(lmax + 0.22, idx, fr"$+{lmax:.2f}\,({mmax})$", fontsize=7.6, ha="left", va="center", color=col)

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels([c[0] for c in certs])
    ax1.set_xlim(-3.4, 10.6)
    ax1.set_ylim(-0.6, len(certs) - 0.3)
    ax1.set_xlabel(r"Eigenvalue (multiplicity in parentheses)")
    ax1.set_title(r"(a) Exact Two-Eigenvalue MUB Certificates")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=8.0)
    ax1.grid(axis="x", alpha=0.25)

    # Panel (b): Infinite Wootters-Fields family K_{q+1}[q] for prime powers q
    qs = [2, 3, 4, 5, 7, 8, 9, 11, 13]
    unw_q = [-q for q in qs]
    mub_q = [-math.sqrt(q) for q in qs]
    ax2.plot(qs, unw_q, "o--", color="#64748b", linewidth=1.6, markersize=5.5, label=r"Unweighted $\lambda_{\min}^{\mathrm{u}}(K_{q+1}[q]) = -q$")
    ax2.plot(qs, mub_q, "s-", color="#0f766e", linewidth=2.0, markersize=6.0, label=r"$\mathbb{C}$-MUB $\lambda_{\min}^{\mathbb{C},\max}(K_{q+1}[q]) = -\sqrt{q}$")
    ax2.axhline(-2.0, color="#15803d", linestyle="--", linewidth=1.2, label=r"CGSS threshold $-2$")
    ax2.fill_between(qs, unw_q, mub_q, color="#99f6e4", alpha=0.35, label=r"Quantum elevation gain $q - \sqrt{q}$")
    ax2.set_xticks(qs)
    ax2.set_xlabel(r"Prime-power part size $q$")
    ax2.set_ylabel(r"Least eigenvalue $\lambda_{\min}$")
    ax2.set_title(r"(b) Wootters--Fields Elevation on $K_{q+1}[q]$")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=7.6)
    ax2.grid(alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_mub_certificates_spectra.pdf"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_bloch_mub_dichotomy()
    fig2_cgss_barrier_elevation()
    fig3_mub_certificates_spectra()
    print("F69_FIGURES_GENERATED=3")
