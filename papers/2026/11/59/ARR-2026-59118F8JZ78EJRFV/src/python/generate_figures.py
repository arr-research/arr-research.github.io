#!/usr/bin/env python3
"""
generate_figures.py — Publication Figures for Frontier F25 (ARR-2026-59118F8JZ78EJRFV)
Generates 3 vector-clean 300-DPI PNG figures directly from data/verification_summary.json:
  1. figures/fig1_cone_density_and_boundary.png
  2. figures/fig2_split_dichotomy_and_alpha.png
  3. figures/fig3_path_ash_spectrum.png
"""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Auto-detect project root whether run from repo root or staged airr_record/src/python/
SCRIPT_DIR = Path(__file__).resolve().parent
if (SCRIPT_DIR.parent.parent / "data" / "verification_summary.json").exists():
    ROOT = SCRIPT_DIR.parent.parent
else:
    ROOT = Path.cwd()

DATA_PATH = ROOT / "data" / "verification_summary.json"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def load_summary() -> dict:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def make_fig1(summary: dict) -> None:
    """
    Fig 1: (a) Edge density comparison (log-log) of perfectly pebblable families:
               K_n (density 1), S_{2k, k} (density -> 8/9), and unconditional K_1 v C_m^2 (6/n -> 0).
           (b) Sharp structural boundary on n = 7 (m = 6):
               K_1 v C_6^2 (18 edges, clear = stack = 8) vs
               K_1 v P_6^2 (15 edges, fails via (0,1,1,1,0,0,5)) and W_7 (12 edges, fails).
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), gridspec_kw={"width_ratios": [1.18, 1.0]})

    # Panel (a): Edge density vs n
    ns = np.array([7, 10, 13, 19, 25, 49, 100, 301, 1000], dtype=float)
    d_kn = np.ones_like(ns)
    # S_{2k, k} has n = 3k, E = 2k(2k-1)/2 + 2k^2 = 4k^2 - k, density = (8k - 2) / (9k - 3)
    ks = np.maximum(2, np.round(ns / 3.0))
    ns_split = 3 * ks
    d_split = (8 * ks - 2) / (9 * ks - 3)
    # K_1 v C_m^2: E = 3(n-1), density = 6 / n
    d_cone = 6.0 / ns

    # Exact certified table markers from summary["density_comparison"]
    dc = summary["density_comparison"]
    n_cert = [row["n_cone"] for row in dc]
    d_cert = [float(Fraction(row["density_cone"])) for row in dc]
    n_scert = [row["n_split"] for row in dc]
    d_scert = [float(Fraction(row["density_split"])) for row in dc]

    ax1.loglog(ns, d_kn, "--", color="#666666", lw=1.6, label=r"Complete $K_n$ ($\rho = 1$)")
    ax1.loglog(ns_split, d_split, "-.", color="#d95f02", lw=1.8, label=r"Split $S_{2k,k}$ ($\rho \to 8/9$)")
    ax1.loglog(n_scert, d_scert, "s", color="#d95f02", ms=4.5, alpha=0.9)
    ax1.loglog(ns, d_cone, "-", color="#1b9e77", lw=2.3, label=r"Unconditional $K_1 \vee C_m^2$ ($\rho = 6/n \to 0$)")
    ax1.loglog(n_cert, d_cert, "o", color="#1b9e77", ms=5.5, markeredgecolor="white", markeredgewidth=0.6)

    ax1.annotate(r"$\rho = 3/500$ at $n = 1000$" + "\n" + r"($2997$ vs $499{,}500$ edges)",
                 xy=(1000, 0.006), xytext=(110, 0.14),
                 fontsize=8.3, color="#11664c",
                 bbox=dict(boxstyle="round,pad=0.3", fc="#eefaf5", ec="#1b9e77", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#1b9e77", lw=1.0))

    ax1.set_xlim(5.5, 1350)
    ax1.set_ylim(0.004, 1.5)
    ax1.set_xlabel(r"Order $n = |V(G)|$ (log scale)")
    ax1.set_ylabel(r"Edge density $\rho(G) = |E(G)| / \binom{n}{2}$ (log scale)")
    ax1.set_title(r"(a) Vanishing Density of Unconditional $K_1 \vee C_m^2$", pad=8)
    ax1.grid(True, which="both", ls=":", alpha=0.45)
    ax1.legend(loc="lower left", frameon=True, framealpha=0.95)

    # Panel (b): Visual diagram of K_1 v C_6^2 (m = 6, n = 7) with the 3 critical wrap-around edges highlighted
    ax2.set_aspect("equal")
    ax2.axis("off")
    R = 1.0
    angles = [math.pi / 2 - 2 * math.pi * i / 6 for i in range(6)]
    rim = [(R * math.cos(a), R * math.sin(a)) for a in angles]
    hub = (0.0, 0.0)

    # Edges of K_1 v P_6^2 (15 edges: hub-rim 6, path-1 5, path-2 4)
    # Missing 3 cyclic wrap-around edges to get C_6^2: (5,0), (4,0), (5,1)
    wrap_edges = {(0, 5), (0, 4), (1, 5)}

    # Draw hub-to-rim spokes
    for i in range(6):
        ax2.plot([hub[0], rim[i][0]], [hub[1], rim[i][1]], color="#bbbbbb", lw=1.1, zorder=1)

    # Draw rim C_6^2 edges (distinguishing P_6^2 vs 3 wrap-around edges)
    for i in range(6):
        for step in (1, 2):
            j = (i + step) % 6
            e = (min(i, j), max(i, j))
            if i < j or e in wrap_edges:
                if e in wrap_edges:
                    if (i, j) in ((5, 0), (4, 0), (5, 1)):
                        ax2.plot([rim[i][0], rim[j][0]], [rim[i][1], rim[j][1]],
                                 color="#d95f02", lw=2.3, ls="--", zorder=2)
                else:
                    ax2.plot([rim[i][0], rim[j][0]], [rim[i][1], rim[j][1]],
                             color="#1b9e77", lw=1.7, zorder=2)

    # Draw nodes
    ax2.scatter([hub[0]], [hub[1]], s=280, color="#2b5c8f", edgecolor="white", lw=1.4, zorder=4)
    ax2.text(hub[0], hub[1], "h", color="white", ha="center", va="center", fontweight="bold", fontsize=9.5, zorder=5)
    ax2.text(hub[0], hub[1] - 0.24, "w=0", color="#1a3d66", ha="center", va="center", fontsize=7.6, zorder=6,
             bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#2b5c8f", lw=0.6))

    witness_lbls = ["1", "1", "1", "0", "0", "5"]
    for i, (x, y) in enumerate(rim):
        col = "#c0392b" if i == 5 else "#1b9e77"
        ax2.scatter([x], [y], s=260, color=col, edgecolor="white", lw=1.3, zorder=4)
        ax2.text(x, y, f"{i+1}", color="white", ha="center", va="center", fontweight="bold", fontsize=9, zorder=5)
        # Witness pebble count outside node
        ox, oy = 1.24 * x, 1.24 * y
        ax2.text(ox, oy, f"w={witness_lbls[i]}", ha="center", va="center", fontsize=8.0,
                 color="#8b1a1a" if i == 5 else "#333333",
                 bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="#cccccc", lw=0.6))

    # Clean legend box at bottom of panel (b)
    from matplotlib.lines import Line2D
    handles = [
        Line2D([0], [0], color="#1b9e77", lw=1.8, label=r"$K_1 \vee P_6^2$ ($15$ edges): $w$ unstackable"),
        Line2D([0], [0], color="#d95f02", lw=2.2, ls="--", label=r"$+3$ wrap edges $\Rightarrow K_1 \vee C_6^2$ (perfect)"),
    ]
    ax2.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.11),
               frameon=True, framealpha=0.96, fontsize=8.0)
    ax2.set_xlim(-1.58, 1.58)
    ax2.set_ylim(-1.52, 1.48)
    ax2.set_title(r"(b) Razor-Sharp Boundary on $n = 7$ ($m = 6$)", pad=8)

    plt.tight_layout()
    out = FIG_DIR / "fig1_cone_density_and_boundary.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def make_fig2(summary: dict) -> None:
    """
    Fig 2: (a) Exact (a, b) phase diagram of complete split graphs S_{a,b} (a, b >= 2),
               highlighting the sharp dichotomy a >= 2b (alpha <= n/3) and exhaustive certifications.
           (b) Exact threshold stack(S_{a,b}) = clear(S_{a,b}) = max(a+b+1, 3b+1) vs n+1
               along fixed b = 3, 4, 5 slices.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), gridspec_kw={"width_ratios": [1.05, 1.05]})

    # Panel (a): Phase diagram on a in [2..12], b in [2..6]
    a_vals = np.arange(2, 13)
    b_vals = np.arange(2, 7)
    grid = np.zeros((len(b_vals), len(a_vals)))
    for bi, b in enumerate(b_vals):
        for ai, a in enumerate(a_vals):
            n = a + b
            val = max(n + 1, 3 * b + 1)
            grid[bi, ai] = val - (n + 1)  # excess above n + 1

    cmap = plt.cm.RdYlGn_r
    im = ax1.imshow(grid, origin="lower", aspect="auto",
                    extent=[1.5, 12.5, 1.5, 6.5], cmap=cmap, vmin=0, vmax=12, alpha=0.82)

    # Sharp boundary line a = 2b drawn cleanly BEHIND cell text
    bs_line = np.linspace(1.5, 6.5, 100)
    ax1.plot(2 * bs_line, bs_line, color="#111111", lw=1.8, ls="--", alpha=0.65, zorder=2,
             label=r"Boundary $a = 2b$ ($\alpha = n/3$)")

    # Annotate exact values inside cells (with crisp subtle halo on boundary cells a == 2*b)
    import matplotlib.patheffects as pe
    for bi, b in enumerate(b_vals):
        for ai, a in enumerate(a_vals):
            val = max(a + b + 1, 3 * b + 1)
            perf = (a >= 2 * b)
            txt_col = "#0b3d20" if perf else "#4a120c"
            eff = [pe.withStroke(linewidth=2.4, foreground="white")] if (a == 2 * b) else None
            ax1.text(a, b, f"{val}", ha="center", va="center", zorder=4,
                     fontsize=8.2, fontweight="bold" if perf else "normal", color=txt_col,
                     path_effects=eff)

    # Mark exhaustively certified pairs with crisp dark circles
    ex_a = [r["a"] for r in summary["split_exhaustive"]]
    ex_b = [r["b"] for r in summary["split_exhaustive"]]
    ax1.scatter(ex_a, ex_b, s=240, facecolors="none", edgecolors="#111111", lw=1.4, zorder=3,
                label="Exhaustively certified (exact DAG)")

    ax1.set_xlim(1.5, 12.5)
    ax1.set_ylim(1.5, 6.5)
    ax1.set_xticks(a_vals)
    ax1.set_yticks(b_vals)
    ax1.set_xlabel(r"Clique size $a = |K|$")
    ax1.set_ylabel(r"Independent set size $b = |I| = \alpha(S_{a,b})$")
    ax1.set_title(r"(a) Exact $\mathrm{clear}(S_{a,b}) = \mathrm{stack}(S_{a,b})$ Phase Diagram", pad=8)
    cbar = fig.colorbar(im, ax=ax1, pad=0.02, fraction=0.048)
    cbar.set_label(r"Excess $\mathrm{clear}(S_{a,b}) - (n + 1)$", fontsize=8.5)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.48, -0.17), ncol=2,
               frameon=True, framealpha=0.95, fontsize=8.0, markerscale=0.72)

    # Panel (b): Slices for b = 2, 3, 4, 5 showing kink at a = 2b
    a_seq = np.arange(2, 13)
    colors = {2: "#1b9e77", 3: "#2b5c8f", 4: "#d95f02", 5: "#8e44ad"}
    for b in (2, 3, 4, 5):
        y_exact = [max(a + b + 1, 3 * b + 1) for a in a_seq]
        ax2.plot(a_seq, y_exact, "-o", color=colors[b], lw=1.9, ms=4.3,
                 label=rf"$b = {b}$ (flat $3b+1={3*b+1}$ for $a \leq {2*b}$)")
        # Highlight kink point a = 2b
        ax2.scatter([2 * b], [3 * b + 1], s=75, color=colors[b], edgecolor="black", lw=1.0, zorder=5)

    # Diagonal y = a + b + 1 note: plot the kink locus (a = 2b, y = 3b + 1 = 1.5*a + 1)
    kink_a = np.linspace(3.5, 10.5, 50)
    ax2.plot(kink_a, 1.5 * kink_a + 1, ":", color="#333333", lw=1.4, label=r"Perfect-pebblability onset ($a = 2b$)")

    ax2.set_xlim(1.7, 12.5)
    ax2.set_ylim(5.5, 20.5)
    ax2.set_xticks(a_seq)
    ax2.set_xlabel(r"Clique size $a$")
    ax2.set_ylabel(r"Exact $\mathrm{stack}(S_{a,b}) = \mathrm{clear}(S_{a,b})$")
    ax2.set_title(r"(b) Independence Plateau $3b+1$ vs Linear Regime $a+b+1$", pad=8)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.95, fontsize=7.9)

    plt.tight_layout()
    out = FIG_DIR / "fig2_split_dichotomy_and_alpha.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def make_fig3(summary: dict) -> None:
    """
    Fig 3: (a) Complete P_4 stackability spectrum (t = 2..15) illustrating non-monotonicity
               and the exact level-wise ASH breakdown at t = 12 = 2^4 - 4.
           (b) Infinite path family P_k (k = 4..12) at t = 2^k - 4:
               scaled potential Phi_0(w^(k)) = 3*2^(k-1) - 3 vs stacking requirement 3*2^(k-1),
               plus exact binary-decomposition move counts for almost-stacked (1,0,...,0,2^k-5).
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), gridspec_kw={"width_ratios": [1.08, 1.05]})

    # Panel (a): P_4 spectrum t = 2..15
    spec = summary["p4_spectrum"]
    ts = [row["t"] for row in spec]
    ash_pass = [1 if row["ash_fail"] is None else 0 for row in spec]
    all_pass = [1 if row["any_fail"] is None else 0 for row in spec]

    x = np.arange(len(ts))
    w = 0.36
    bars1 = ax1.bar(x - w / 2, [0.92 if v else 0.22 for v in ash_pass], width=w,
                    color=["#1b9e77" if v else "#e0e0e0" for v in ash_pass],
                    edgecolor="#333333", lw=0.7, label="All almost-stacked pass")
    bars2 = ax1.bar(x + w / 2, [0.92 if v else 0.22 for v in all_pass], width=w,
                    color=["#2b5c8f" if v else "#c0392b" for v in all_pass],
                    edgecolor="#333333", lw=0.7, label="All configurations pass")

    # Highlight t = 12 (index 10)
    idx12 = ts.index(12)
    ax1.axvspan(idx12 - 0.48, idx12 + 0.48, color="#fdebd0", alpha=0.75, zorder=0)
    ax1.annotate("Level-wise ASH fails!\n" + r"$t = 12 = 2^4 - 4$" + "\n" + r"All ASH pass; $(1,0,2,9)$ fails",
                 xy=(idx12 - 0.18, 0.72), xytext=(3.6, 0.56),
                 fontsize=8.3, color="#7d2e00",
                 bbox=dict(boxstyle="round,pad=0.3", fc="#fff8eb", ec="#d95f02", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#d95f02", lw=1.2))

    # Highlight t = 15 (stack(P_4))
    idx15 = ts.index(15)
    ax1.annotate(r"$\mathrm{stack}(P_4) = 15$",
                 xy=(idx15, 0.94), xytext=(9.6, 1.18),
                 fontsize=8.3, color="#1a3d66",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#eef5fc", ec="#2b5c8f", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#2b5c8f", lw=1.0))

    ax1.set_xticks(x)
    ax1.set_xticklabels([str(t) for t in ts])
    ax1.set_yticks([0.22, 0.92])
    ax1.set_yticklabels(["FAIL", "PASS"])
    ax1.set_ylim(0, 1.42)
    ax1.set_xlabel(r"Total pebble count $t$ on $P_4$")
    ax1.set_title(r"(a) Full $P_4$ Stackability Spectrum ($t = 2 \dots 15$)", pad=8)
    ax1.grid(axis="y", ls=":", alpha=0.45)

    # Custom clean legend
    from matplotlib.patches import Patch
    leg_patches = [
        Patch(facecolor="#1b9e77", edgecolor="#333333", label="All almost-stacked pass"),
        Patch(facecolor="#e0e0e0", edgecolor="#333333", label="Almost-stacked failure exists"),
        Patch(facecolor="#2b5c8f", edgecolor="#333333", label="All configs pass"),
        Patch(facecolor="#c0392b", edgecolor="#333333", label="Unstackable config exists"),
    ]
    ax1.legend(handles=leg_patches, loc="upper left", ncol=2, frameon=True, framealpha=0.96, fontsize=7.5)

    # Panel (b): Infinite family P_k (k = 4..12) from summary["path_binary_table"]
    tbl = summary["path_binary_table"]
    ks = np.array([row["k"] for row in tbl], dtype=float)
    ts_k = np.array([row["t"] for row in tbl], dtype=float)
    phi0_w = np.array([row["wk_phi0_scaled"] for row in tbl], dtype=float)
    req_phi = 3.0 * (2.0 ** (ks - 1.0))
    moves = np.array([row["binary_moves"] for row in tbl], dtype=float)

    ax2.semilogy(ks, req_phi, "--", color="#2b5c8f", lw=1.8, label=r"Stacking barrier $3 \cdot 2^{k-1}$ ($I \equiv 0\ \mathrm{mod}\ 3$)")
    ax2.semilogy(ks, phi0_w, "-o", color="#c0392b", lw=2.0, ms=5.0,
                 label=r"$\Phi_0(w^{(k)}) = 3 \cdot 2^{k-1} - 3$ (constant $-3$ deficit)")
    ax2.semilogy(ks, moves, "-s", color="#1b9e77", lw=1.9, ms=4.6,
                 label=r"Almost-stacked $(1,0,\dots,0,2^k{-}5)$ moves $= 2^k - 6$")

    ax2.annotate("Exact constant deficit:\n" + r"$3 \cdot 2^{k-1} - \Phi_0(w^{(k)}) = 3$" + "\nfor EVERY " + r"$k \geq 4$",
                 xy=(9, 765), xytext=(4.3, 1450),
                 fontsize=8.3, color="#8b1a1a",
                 bbox=dict(boxstyle="round,pad=0.3", fc="#fdf2f2", ec="#c0392b", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.0))

    ax2.set_xticks(ks)
    ax2.set_xlabel(r"Path length $k$ ($P_k$, level $t = 2^k - 4$)")
    ax2.set_ylabel("Scaled potential / move count (log scale)")
    ax2.set_title(r"(b) Infinite Path Family $P_k$: Unstackable $w^{(k)}$ vs Binary Cascade", pad=8)
    ax2.grid(True, which="both", ls=":", alpha=0.45)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.95, fontsize=7.8)

    plt.tight_layout()
    out = FIG_DIR / "fig3_path_ash_spectrum.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def main() -> None:
    summary = load_summary()
    make_fig1(summary)
    make_fig2(summary)
    make_fig3(summary)
    print("All 3 F25 publication figures generated successfully.")


if __name__ == "__main__":
    main()
