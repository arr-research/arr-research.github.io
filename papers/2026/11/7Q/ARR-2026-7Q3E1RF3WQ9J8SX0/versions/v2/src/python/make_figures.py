#!/usr/bin/env python3
"""Generate publication-grade vector/raster Figure 1 for ARR-2026-7Q3E1RF3WQ9J8SX0 v2."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
REPORT = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.6,
        "axes.titlesize": 9.3,
        "axes.labelsize": 8.6,
        "xtick.labelsize": 7.7,
        "ytick.labelsize": 8.0,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.3, 3.85), dpi=240)

    # Panel (a): Memoized exact game-tree states for Normal vs Misere Graph NoGo across key graphs
    keep = ["P2", "P3", "K3", "P4", "C4 (Grid 2x2)", "K1,3", "P5", "P6", "C6", "Grid 2x3", "K3,3", "Grid 2x4 (L8)"]
    by_g = {r["graph"]: r for r in REPORT["canonical_graphs"]}
    rows = [by_g[k] for k in keep]
    short = ["P2", "P3", "K3", "P4", "C4", "K1,3", "P5", "P6", "C6", "2x3", "K3,3", "2x4"]
    x = np.arange(len(rows))
    w = 0.38
    norm_st = [r["normal_states_memoized"] for r in rows]
    mis_st = [r["misere_states_memoized"] for r in rows]
    norm_col = ["#1D3557" if r["normal_black_wins"] else "#A8DADC" for r in rows]
    mis_col = ["#D62828" if r["misere_black_wins"] else "#F4A261" for r in rows]

    ax1.bar(x - w / 2, norm_st, width=w, color=norm_col, edgecolor="#1F2937", lw=0.6)
    ax1.bar(x + w / 2, mis_st, width=w, color=mis_col, edgecolor="#1F2937", lw=0.6)
    ax1.set_yscale("log")
    ax1.set_xticks(x)
    ax1.set_xticklabels(short)
    ax1.set_ylabel("Memoized exact game states (log scale)")
    ax1.set_xlabel("Graph family (Dark=Black wins, Light=White wins; left=Normal, right=Misère)")
    ax1.set_title("(a) Exact Normal vs. Misère Graph NoGo Outcomes & States")
    ax1.set_ylim(1, 1600)
    ax1.grid(True, axis="y", which="both", alpha=0.22, lw=0.6)
    # Compact custom legend
    from matplotlib.patches import Patch
    handles = [
        Patch(fc="#1D3557", ec="#1F2937", label="Normal: Black wins"),
        Patch(fc="#A8DADC", ec="#1F2937", label="Normal: White wins"),
        Patch(fc="#D62828", ec="#1F2937", label="Misère: Black wins"),
        Patch(fc="#F4A261", ec="#1F2937", label="Misère: White wins"),
    ]
    ax1.legend(handles=handles, loc="upper left", ncol=2, frameon=True, framealpha=0.94, fontsize=6.9)

    # Panel (b): Repaired Coins-are-Lava exact linear margin (6t+8) vs quadratic N^2 & 2tN+1
    ts = np.arange(0, 26)
    Ns = 2 * ts + 3
    quad_N2 = Ns * Ns
    quad_used = 2 * ts * Ns + 1
    lin_margin = quad_N2 - quad_used  # = 6t + 8 = 3N - 1

    ax2.plot(ts, quad_N2, ls="--", lw=1.4, color="#457B9D", label=r"Total grid cells $N^2 = (2t+3)^2$ (quadratic)")
    ax2.plot(ts, quad_used, ls=":", lw=1.6, color="#E76F51", label=r"Occupied bound $2tN + 1$ (quadratic)")
    ax2.plot(ts, lin_margin, ls="-", lw=2.2, color="#2A9D8F", marker="o", ms=3.5, markevery=5,
             label=r"Exact margin $N^2 - (2tN+1) = 3N - 1 = 6t + 8$ (linear)")
    ax2.annotate("Strict linearity (Thms. 4.3, 4.4):\n$\\Delta_1 = 6$, $\\Delta_2 = 0$\n(corrects v1 'quadratic' error)",
                 xy=(15, 98), xytext=(1.2, 1320),
                 arrowprops=dict(arrowstyle="->", color="#2A9D8F", lw=1.1),
                 fontsize=7.4, color="#1B5E53",
                 bbox=dict(boxstyle="round,pad=0.3", fc="#F0FDF9", ec="#2A9D8F", lw=0.75))
    ax2.set_xlabel(r"Parameter $t$ (grid side $N = 2t + 3$; verified up to $t = 100$)")
    ax2.set_ylabel("Cell count / safety margin")
    ax2.set_title("(b) Coins-are-Lava Exact Linear Safety Margin vs. Quadratic Terms")
    ax2.grid(True, alpha=0.22, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.0)

    plt.tight_layout(pad=1.2, w_pad=1.8)
    fig.savefig(FIG_DIR / "fig1_nogo_outcomes_and_linear_margin.pdf")
    fig.savefig(FIG_DIR / "fig1_nogo_outcomes_and_linear_margin.png", dpi=240)
    plt.close(fig)
    print(f"Figure written to {FIG_DIR}")


if __name__ == "__main__":
    main()
