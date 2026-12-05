#!/usr/bin/env python3
"""
Generate publication-grade 2-panel Figure 1 for ARR-2026-18H8TNNF498HXTTD v2
directly from verification_report.json.
"""

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    repo = Path(__file__).resolve().parent.parent
    report = json.loads(repo.joinpath("verification_report.json").read_text(encoding="utf-8"))
    benches = report["named_benchmarks"]

    feas = [b for b in benches if b["feasible_matroid_intersection"]]
    infeas = [b for b in benches if not b["feasible_matroid_intersection"]]

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)

    # Panel (a): Exact shifted-weight decomposition on feasible switch-multigraphs
    f_labels = [
        "Thm 19\n(4v,4s)",
        "Thm 18\n(3v,2s)",
        "ParShift\n(5v,5s)",
        "Dense6\n(6v,7s)",
        "Tree7\n(7v,8s)",
        "Star8\n(8v,10s)",
    ]
    w_min_vals = [b["sum_min_weights"] for b in feas]
    shift_vals = [b["min_shifted_weight"] for b in feas]
    totals = [b["edmonds_opt_weight"] for b in feas]

    x1 = np.arange(len(feas))
    w = 0.56
    ax1.bar(x1, w_min_vals, width=w, color="#2B5C8F", edgecolor="#183654", linewidth=0.8,
            label=r"Base $\sum_s w_{\min}(s)$")
    ax1.bar(x1, shift_vals, bottom=w_min_vals, width=w, color="#E07A2F", edgecolor="#8A4210",
            linewidth=0.8, label=r"Min shifted $\sum_{e\in T} w'(e)$")

    for i, (wm, sh, tot) in enumerate(zip(w_min_vals, shift_vals, totals)):
        ax1.text(i, tot + 0.45, f"opt={tot}", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#1A1A1A")
        if sh > 0:
            ax1.text(i, wm + sh / 2.0, f"+{sh}", ha="center", va="center", fontsize=7.8, color="white", fontweight="bold")
        ax1.text(i, wm / 2.0, f"{wm}", ha="center", va="center", fontsize=8.0, color="white", fontweight="bold")

    ax1.set_xticks(x1)
    ax1.set_xticklabels(f_labels, fontsize=8.3)
    ax1.set_ylabel("Exact Integer Weight")
    ax1.set_ylim(0, 22.5)
    ax1.set_title("(a) Exact Shifted-Weight Global-Con Decomposition", pad=8)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Tight Edmonds Dual Certificates on Infeasible Switch-Multigraphs
    i_labels = [
        "Thm 20\n(4v,3s)",
        "Bottleneck6\n(6v,6s)",
        "Cut8\n(8v,7s)",
    ]
    r1_vals = [b["dual_r1_S"] for b in infeas]
    r2_vals = [b["dual_r2_T"] for b in infeas]
    req_vals = [b["n"] - 1 for b in infeas]

    x2 = np.arange(len(infeas))
    bw = 0.34
    ax2.bar(x2 - bw / 2, r1_vals, width=bw, color="#2E7D5B", edgecolor="#174532", linewidth=0.8,
            label=r"Graphic rank $r_1(S)=n-\mathrm{comp}(S)$")
    ax2.bar(x2 - bw / 2, r2_vals, bottom=r1_vals, width=bw, color="#7A5195", edgecolor="#482C5C",
            linewidth=0.8, label=r"Partition rank $r_2(T)$")
    ax2.bar(x2 + bw / 2, req_vals, width=bw, color="#C84B4B", edgecolor="#7A2525", linewidth=0.8,
            hatch="//", alpha=0.88, label=r"Spanning-tree target $n-1$")

    for i, (r1, r2, req) in enumerate(zip(r1_vals, r2_vals, req_vals)):
        bound = r1 + r2
        ax2.text(i - bw / 2, bound + 0.16, f"{r1}+{r2}={bound}", ha="center", va="bottom",
                 fontsize=8.2, fontweight="bold", color="#222222")
        ax2.text(i + bw / 2, req + 0.16, f"need {req}", ha="center", va="bottom",
                 fontsize=8.2, fontweight="bold", color="#8B1E1E")
        gap = req - bound
        ax2.annotate(
            f"gap={gap}",
            xy=(i - bw / 2, bound),
            xytext=(i, max(bound, req) + 0.85),
            ha="center",
            fontsize=8.0,
            color="#444444",
            bbox=dict(boxstyle="round,pad=0.2", fc="#FFF7E6", ec="#C79A3B", lw=0.7),
        )

    ax2.set_xticks(x2)
    ax2.set_xticklabels(i_labels, fontsize=8.5)
    ax2.set_ylabel("Matroid Rank / Forest Cardinality")
    ax2.set_ylim(0, 9.2)
    ax2.set_title("(b) Tight Edmonds Dual Infeasibility Certificates (Thm 15)", pad=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.2)
    out_png = repo.joinpath("paper", "fig1_matroid_switching.png")
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=300)
    print(f"[OK] Saved {out_png}")


if __name__ == "__main__":
    main()
