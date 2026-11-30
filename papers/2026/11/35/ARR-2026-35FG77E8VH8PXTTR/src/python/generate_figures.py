"""Generate 3 publication-grade 300-DPI figures for Frontier F26 (ARR-2026-35FG77E8VH8PXTTR)."""
from __future__ import annotations

import json
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).resolve().parent.parent.parent
DATA = json.loads((ROOT / "data" / "verification_summary.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
})


def fig1_boundary_atlas() -> None:
    """Fig 1: Complete e(H) = n - 2 classification atlas (n=4..7) + unique non-bipartite exception."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), gridspec_kw={"width_ratios": [1.35, 1.0]})

    ns = [4, 5, 6, 7]
    stats = DATA["atlas_e_eq_n_minus_2"]
    bip_q2 = [stats[str(n)]["bipartite_q2"] for n in ns]
    bip_exc = [stats[str(n)]["bipartite_double_star_plus_k1"] for n in ns]
    nb_q2 = [stats[str(n)]["non_bipartite_q2"] for n in ns]
    nb_exc = [stats[str(n)]["non_bipartite_clique_exceptions"] for n in ns]

    x = np.arange(len(ns))
    w = 0.56
    p1 = ax1.bar(x, bip_q2, w, label="Bipartite $q(G)=2$ (BFFT)", color="#3b82f6", edgecolor="#1e3a8a", lw=0.8)
    p2 = ax1.bar(x, nb_q2, w, bottom=bip_q2, label="Non-bipartite $q(G)=2$ (Theorem 1.1)", color="#10b981", edgecolor="#065f46", lw=0.8)
    b3 = [a + b for a, b in zip(bip_q2, nb_q2)]
    p3 = ax1.bar(x, bip_exc, w, bottom=b3, label="Bipartite $S(a,b) \\sqcup K_1$ ($q=3$)", color="#f59e0b", edgecolor="#92400e", lw=0.8)
    b4 = [a + b for a, b in zip(b3, bip_exc)]
    p4 = ax1.bar(x, nb_exc, w, bottom=b4, label="Unique non-bip. $K_3 \\sqcup 2K_1$ ($q=3$)", color="#ef4444", edgecolor="#7f1d1d", lw=0.8)

    for idx, n in enumerate(ns):
        tot = stats[str(n)]["total_e_eq_n_minus_2"]
        ax1.text(idx, tot + 0.45, f"Total = {tot}", ha="center", va="bottom", fontsize=9, fontweight="bold")
        if nb_q2[idx] > 0:
            ax1.text(idx, bip_q2[idx] + nb_q2[idx] / 2, f"{nb_q2[idx]}", ha="center", va="center", color="white", fontweight="bold", fontsize=9)
        if bip_q2[idx] >= 2:
            ax1.text(idx, bip_q2[idx] / 2, f"{bip_q2[idx]}", ha="center", va="center", color="white", fontweight="bold", fontsize=9)

    ax1.set_xticks(x)
    ax1.set_xticklabels([f"$n={n}$\n($e={n-2}$)" for n in ns])
    ax1.set_ylabel("Non-isomorphic complements $H = \\overline{G}$")
    ax1.set_ylim(0, 24.5)
    ax1.set_title("(a) Complete Atlas at Critical Boundary $e(\\overline{G}) = n - 2$")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.95)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    # Panel (b): Clique-rank ceiling omega(H) <= floor(n/2) vs max clique allowed by e(H) = n - 2
    n_vals = np.arange(4, 15)
    floor_half = n_vals // 2
    max_s = [max(s for s in range(1, n + 1) if s * (s - 1) // 2 <= n - 2) for n in n_vals]
    ax2.plot(n_vals, floor_half, "o-", color="#1d4ed8", lw=2.0, markersize=6, label="Rank ceiling $\\lfloor n/2 \\rfloor$")
    ax2.plot(n_vals, max_s, "s--", color="#059669", lw=1.8, markersize=5.5, label="Max $\\omega(H)$ with $\\binom{s}{2} \\leq n-2$")
    ax2.scatter([5], [3], s=140, color="#ef4444", zorder=6, edgecolor="#7f1d1d", lw=1.2, label="Unique violation $(n,s)=(5,3)$")
    ax2.annotate("$K_3 \\sqcup 2K_1$\n($\\omega=3 > \\lfloor 5/2 \\rfloor = 2$)",
                 xy=(5, 3), xytext=(6.6, 2.05),
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=1.3),
                 fontsize=8.5, fontweight="bold", color="#991b1b",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#fee2e2", ec="#ef4444", lw=0.8))
    ax2.fill_between(n_vals, max_s, floor_half, where=(np.array(floor_half) >= np.array(max_s)),
                     color="#d1fae5", alpha=0.45, interpolate=True)
    ax2.set_xlabel("Order $n = |V(G)|$")
    ax2.set_ylabel("Clique / Rank Dimension")
    ax2.set_xticks(n_vals)
    ax2.set_ylim(1.4, 7.6)
    ax2.set_title("(b) Clique-Rank Ceiling: Unique Failure at $n = 5$")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.95)
    ax2.grid(True, linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_boundary_atlas_and_ceiling.png", dpi=300)
    plt.close(fig)


def fig2_exact_rational_q_heatmaps() -> None:
    """Fig 2: Exact rational involution matrices Q in O_sym(n, Q) for n=6 (K3+K2+K1) and n=7 (K3+2K2)."""
    from fractions import Fraction

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.5))

    def build_Q_float_and_mask(cert: dict):
        n, d = cert["n"], cert["d"]
        S = Fraction(cert["scale_S"])
        U = [[Fraction(x) for x in row] for row in cert["U_exact"]]
        Q = np.zeros((n, n), dtype=float)
        zero_mask = np.zeros((n, n), dtype=bool)
        for i in range(n):
            for j in range(n):
                dot = sum(U[i][k] * U[j][k] for k in range(d))
                val = Fraction(2) * dot / S - Fraction(1 if i == j else 0)
                Q[i, j] = float(val)
                if i != j and val == 0:
                    zero_mask[i, j] = True
        return Q, zero_mask

    certs = {c["name"]: c for c in DATA["exact_rational_q2_certificates"]}
    specs = [
        (ax1, certs["n=6: K3 + K2 + K1"], "(a) $H = K_3 \\sqcup K_2 \\sqcup K_1$ ($n=6, d=3$, SSP $4/4$)"),
        (ax2, certs["n=7: K3 + 2K2"], "(b) $H = K_3 \\sqcup 2K_2$ ($n=7, d=3$, zero $K_1$, SSP $5/5$)"),
    ]
    for ax, cert, title in specs:
        Q, zmask = build_Q_float_and_mask(cert)
        n = cert["n"]
        im = ax.imshow(Q, cmap="RdBu_r", vmin=-1.0, vmax=1.0, aspect="equal")
        for i in range(n):
            for j in range(n):
                if zmask[i, j]:
                    rect = mpatches.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, edgecolor="#111827", lw=1.8)
                    ax.add_patch(rect)
                    ax.text(j, i, "0", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#111827")
                else:
                    txt_col = "white" if abs(Q[i, j]) > 0.55 else "#111827"
                    ax.text(j, i, f"{Q[i, j]:+.2f}", ha="center", va="center", fontsize=7.5, color=txt_col)
        ax.set_xticks(range(n))
        ax.set_yticks(range(n))
        ax.set_xticklabels([f"$v_{i}$" for i in range(n)])
        ax.set_yticklabels([f"$v_{i}$" for i in range(n)])
        ax.set_title(title)
        cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        cb.set_label("$Q_{ij} \\in \\mathbb{Q}$")

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_exact_rational_involutions.png", dpi=300)
    plt.close(fig)


def fig3_dimension_vs_trees_architecture() -> None:
    """Fig 3: Dimension D vs Tree-Component Supply t = k + 2 and Degeneracy-Excess Margin."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))

    # Panel (a): Excess k = e(H_nt) - |V(H_nt)| vs t = k+2, D_odd = k+3, D_C4 = k+4
    ks = np.arange(0, 9)
    t_supply = ks + 2
    d_odd = ks + 3
    d_c4 = ks + 4
    ax1.plot(ks, t_supply, "o-", color="#059669", lw=2.2, markersize=6, label="Tree-component supply $t = k + 2$")
    ax1.plot(ks, d_odd, "s--", color="#2563eb", lw=1.8, markersize=5.5, label="Odd-core lift dim $D_{\\mathrm{odd}} = k + 3$ (Rank-1 drop)")
    ax1.plot(ks, d_c4, "^:", color="#7c3aed", lw=1.8, markersize=6, label="$C_4$-girth lift dim $D_{C_4} = k + 4$ (Rank-2 drop)")
    ax1.fill_between(ks, t_supply, d_odd, color="#bfdbfe", alpha=0.35, label="Closed by Rank-1 drop ($D - t = 1$)")
    ax1.fill_between(ks, d_odd, d_c4, color="#ddd6fe", alpha=0.35, label="Closed by Rank-2 drop ($D - t = 2$)")
    ax1.set_xlabel("Non-tree excess $k = e(H_{\\mathrm{nt}}) - |V(H_{\\mathrm{nt}})|$")
    ax1.set_ylabel("Dimension / Component Count")
    ax1.set_xticks(ks)
    ax1.set_ylim(1.2, 13.0)
    ax1.set_title("(a) Chord-Lift Dimension vs. Tree Supply at $e(H) = n - 2$")
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, framealpha=0.95)
    ax1.grid(True, linestyle="--", alpha=0.35)

    # Panel (b): Degeneracy-Excess Quadratic Surplus for delta >= 3
    deltas = np.arange(2, 10)
    t_min = [(d - 2) * (d + 1) / 2.0 + 2.0 for d in deltas]
    d_needed = deltas + 1
    ax2.plot(deltas, t_min, "o-", color="#059669", lw=2.2, markersize=6, label="Forced trees $t \\geq \\frac{(\\delta-2)(\\delta+1)}{2} + 2$")
    ax2.plot(deltas, d_needed, "s--", color="#dc2626", lw=1.9, markersize=5.5, label="Ambient threshold $d = \\delta + 1$")
    ax2.fill_between(deltas[1:], d_needed[1:], t_min[1:], color="#bbf7d0", alpha=0.45)
    ax2.annotate("Exact crossing at $\\delta = 3$:\n$t_{\\min} = 4 = \\delta + 1$",
                 xy=(3, 4), xytext=(3.6, 20.5),
                 arrowprops=dict(arrowstyle="->", color="#047857", lw=1.3),
                 fontsize=8.5, fontweight="bold", color="#065f46",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#ecfdf5", ec="#10b981", lw=0.8))
    ax2.annotate("$\\delta = 2$: $t_{\\min} = 2 = d - 1$\n(Rank-1/2 drop regime)",
                 xy=(2, 2), xytext=(2.25, 29.5),
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=1.2),
                 fontsize=8.2, color="#991b1b",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#fef2f2", ec="#ef4444", lw=0.8))
    ax2.set_xlabel("Graph degeneracy $\\delta = \\mathrm{degen}(H)$")
    ax2.set_ylabel("Forced Tree Count vs. Dimension")
    ax2.set_xticks(deltas)
    ax2.set_ylim(0, 42)
    ax2.set_title("(b) Quadratic Degeneracy-Excess Surplus ($\\delta \\geq 3$)")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.95)
    ax2.grid(True, linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_chord_lift_and_degeneracy_surplus.png", dpi=300)
    plt.close(fig)


def main() -> int:
    fig1_boundary_atlas()
    fig2_exact_rational_q_heatmaps()
    fig3_dimension_vs_trees_architecture()
    print("All 3 F26 publication figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
