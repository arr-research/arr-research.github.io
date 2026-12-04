#!/usr/bin/env python3
"""Generate publication-grade vector/raster Figure 1 for ARR-2026-79CS7K6ZE58JYRQ7 v2."""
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
        "axes.titlesize": 9.4,
        "axes.labelsize": 8.6,
        "xtick.labelsize": 8.0,
        "ytick.labelsize": 8.0,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85), dpi=240)

    # Panel (a): Knuth-Moore best-case b^ceil(d/2)+b^floor(d/2)-1 vs adversarial worst-case b^d
    km = REPORT["knuth_moore_table"]
    styles = {
        2: ("#264653", "o", "b = 2"),
        3: ("#2A9D8F", "s", "b = 3"),
        5: ("#D62828", "^", "b = 5"),
    }
    for b, (col, mk, lbl) in styles.items():
        rows = [r for r in km if r["b"] == b and r["d"] <= 6]
        ds = [r["d"] for r in rows]
        worst = [r["worst_leaves"] for r in rows]
        best = [r["best_leaves"] for r in rows]
        ax1.semilogy(ds, worst, ls="--", marker=mk, ms=4.5, lw=1.25, color=col, alpha=0.55,
                     label=f"{lbl}: worst $b^d$")
        ax1.semilogy(ds, best, ls="-", marker=mk, ms=5.2, lw=1.85, color=col,
                     label=f"{lbl}: best $b^{{\\lceil d/2\\rceil}}+b^{{\\lfloor d/2\\rfloor}}-1$")

    ax1.annotate("b=5, d=6:\n15,625 vs 249\n(62.8x pruning)",
                 xy=(6, 249), xytext=(4.05, 520),
                 arrowprops=dict(arrowstyle="->", color="#D62828", lw=1.0),
                 fontsize=7.3, color="#9B1C1C",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec="#D62828", lw=0.7))
    ax1.set_xlabel("Uniform tree depth $d$ (certified by exact integer replay & Thms. 6.3–6.5)")
    ax1.set_ylabel("Evaluated leaves (log scale)")
    ax1.set_title("(a) Knuth–Moore Critical Best vs. Adversarial Worst Case")
    ax1.set_xticks([1, 2, 3, 4, 5, 6])
    ax1.grid(True, which="both", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", ncol=2, frameon=True, framealpha=0.94, fontsize=6.6)

    # Panel (b): Exact Pruning Speedups (Wikipedia 36->18, Early-Win Tic-Tac-Toe ply 0..5, KM b=5 d=6)
    ttt = REPORT["tictactoe_early_win"]
    labels = [
        "Wiki 36\n(Lean)",
        "TTT p5\n[0,4,1,2,6]",
        "TTT p4",
        "TTT p3",
        "TTT p2",
        "TTT p1",
        "TTT p0\n(255k)",
        "KM 5,6\n(15.6k)",
    ]
    ratios = [
        36.0 / 18.0,
        ttt[5]["minimax_leaves"] / ttt[5]["ab_leaves"],
        ttt[4]["minimax_leaves"] / ttt[4]["ab_leaves"],
        ttt[3]["minimax_leaves"] / ttt[3]["ab_leaves"],
        ttt[2]["minimax_leaves"] / ttt[2]["ab_leaves"],
        ttt[1]["minimax_leaves"] / ttt[1]["ab_leaves"],
        ttt[0]["minimax_leaves"] / ttt[0]["ab_leaves"],
        15625.0 / 249.0,
    ]
    colors = ["#2A9D8F", "#457B9D", "#457B9D", "#457B9D", "#457B9D", "#457B9D", "#1D3557", "#D62828"]
    x = np.arange(len(labels))
    bars = ax2.bar(x, ratios, width=0.62, color=colors, edgecolor="#1F2937", lw=0.6)
    for bar, r in zip(bars, ratios):
        ax2.text(bar.get_x() + bar.get_width() / 2.0, r + 1.2, f"{r:.1f}x",
                 ha="center", va="bottom", fontsize=7.4, color="#1F2937", fontweight="bold")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=7.0)
    ax2.set_ylabel("Leaf-evaluation reduction ratio (Minimax / Alpha-Beta)")
    ax2.set_title("(b) Exact Pruning Speedup: Wiki, Early-Win TTT, & Critical Tree")
    ax2.set_ylim(0, 74)
    ax2.grid(True, axis="y", alpha=0.22, lw=0.6)

    plt.tight_layout(pad=1.2, w_pad=1.8)
    fig.savefig(FIG_DIR / "fig1_knuth_moore_and_pruning_speedup.pdf")
    fig.savefig(FIG_DIR / "fig1_knuth_moore_and_pruning_speedup.png", dpi=240)
    plt.close(fig)
    print(f"Figure written to {FIG_DIR}")


if __name__ == "__main__":
    main()
