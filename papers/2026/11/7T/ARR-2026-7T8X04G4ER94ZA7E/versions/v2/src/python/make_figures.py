#!/usr/bin/env python3
"""
Generate publication-grade 2-panel Figure 1 for ARR-2026-7T8X04G4ER94ZA7E v2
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

    j22 = report["vinogradov_suite"]["j22_records"]
    j33 = report["vinogradov_suite"]["j33_records"]
    paley = report["legendre_and_paley_suite"]["named_paley_instances"]

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.3,
        "axes.labelsize": 9.3,
        "legend.fontsize": 8.0,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.15), dpi=300)

    # Panel (a): Exact Vinogradov Rigidity Curves J_{2,2}(F_p) and J_{3,3}(F_p) with p=2, p=3 Sharp Failures
    p22 = [r["p"] for r in j22]
    v22 = [r["full_J22"] for r in j22]
    f22 = [r["formula_2n2_minus_n"] for r in j22]

    p33 = [r["p"] for r in j33]
    v33 = [r["full_J33"] for r in j33]
    f33 = [r["formula_6n3_9n2_4n"] for r in j33]

    ax1.semilogy(p22[1:], f22[1:], "-", color="#2B5C8F", linewidth=1.8,
                 label=r"Thm 3: $J_{2,2}(\mathbb{F}_p)=2p^2-p$ ($p\geq 3$)")
    ax1.semilogy(p22[1:], v22[1:], "o", color="#2B5C8F", markersize=5.2)
    ax1.semilogy([p22[0]], [v22[0]], "X", color="#C83E3E", markersize=8.5,
                 label=r"Thm 17: $p=2$ fail ($8 > 6$)")

    ax1.semilogy(p33[1:], f33[1:], "--", color="#2E7D5B", linewidth=1.8,
                 label=r"Thm 5: $J_{3,3}(\mathbb{F}_p)=6p^3-9p^2+4p$ ($p\geq 5$)")
    ax1.semilogy(p33[1:], v33[1:], "s", color="#2E7D5B", markersize=5.0)
    ax1.semilogy([p33[0]], [v33[0]], "D", color="#D97706", markersize=7.2,
                 label=r"Thm 18: $p=3$ fail ($99 > 93$)")

    ax1.annotate("p=2: 8>6", xy=(2, 8), xytext=(4.2, 7.2),
                 fontsize=7.8, color="#A82020", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#A82020", lw=0.8))
    ax1.annotate("p=3: 99>93", xy=(3, 99), xytext=(5.8, 175),
                 fontsize=7.8, color="#B45309", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#B45309", lw=0.8))

    ax1.set_xlabel("Prime Field Characteristic $p$")
    ax1.set_ylabel(r"Exact Solution Count $J_{s,k}(\mathbb{F}_p)$ (log scale)")
    ax1.set_title("(a) Universal Vinogradov Rigidity & Sharp Failures", pad=8)
    ax1.set_xlim(1, 24.5)
    ax1.set_ylim(4, 60000)
    ax1.grid(True, which="both", linestyle="--", alpha=0.3)
    ax1.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.94)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Paley Two-Source Extractor Discrepancy Delta^2 vs Tight & Weak Theorem 10 Bounds
    names = ["F7\n(3,4)", "F11\n(5,5)", "F23\n(11,11)", "F31\n(15,15)", "F47\n(23,23)", "F61\n(30,30)", "F97\n(48,48)"]
    d2_vals = [max(1, r["delta_sq"]) for r in paley]  # plot 0 as 1 on log scale with exact label
    raw_d2 = [r["delta_sq"] for r in paley]
    tight_vals = [r["tight_bound"] for r in paley]
    weak_vals = [r["weak_bound_pXY"] for r in paley]

    x2 = np.arange(len(paley))
    w = 0.27
    ax2.bar(x2 - w, d2_vals, width=w, color="#2B5C8F", edgecolor="#163250", linewidth=0.7,
            label=r"Actual $\Delta(X,Y)^2$ (exact)")
    ax2.bar(x2, tight_vals, width=w, color="#E07A2F", edgecolor="#8A4210", linewidth=0.7,
            label=r"Thm 10 tight: $|X||Y|\min(p-|X|,p-|Y|)$")
    ax2.bar(x2 + w, weak_vals, width=w, color="#7A5195", edgecolor="#482C5C", linewidth=0.7,
            alpha=0.85, label=r"Thm 10 weak: $p|X||Y|$")

    for i, raw in enumerate(raw_d2):
        y_pos = max(1, raw) * 1.25
        ax2.text(i - w, y_pos, f"{raw}", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color="#163250")

    ax2.set_yscale("log")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(names, fontsize=8.0)
    ax2.set_ylabel("Squared Integer Discrepancy / Bound (log)")
    ax2.set_ylim(0.7, 1.6e6)
    ax2.set_title("(b) Exact Paley Two-Source Extractor Bounds (Thm 10)", pad=8)
    ax2.grid(axis="y", which="both", linestyle="--", alpha=0.3)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.94)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.1)
    out_png = repo.joinpath("paper", "fig1_vinogradov_paley.png")
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=300)
    print(f"[OK] Saved {out_png}")


if __name__ == "__main__":
    main()
