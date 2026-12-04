#!/usr/bin/env python3
"""Generate publication-grade vector figure for ARR-2026-41TR9NBJVV9QKVP1 v2."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.3,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.2,
    "ytick.labelsize": 8.2,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def main() -> None:
    report = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
    goods = report["general_exact_goods_mms_certs"]
    chores = report["general_exact_chores_mms_certs"]
    scales = report["scale_algorithmic_benchmarks"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.9), dpi=300)

    # Panel (a): Exact MMS vs trivial proportional/max bound across tight & non-tight goods/chores instances
    labels = [
        "G1\n(3,9)", "G2\n(2,3)", "G3\n(3,5)", "G4\n(3,7)", "G5\n(4,7)", "G6\n(4,11)",
        "C1\n(3,7)", "C2\n(2,3)", "C3\n(3,5)", "C4\n(4,7)"
    ]
    ratios = []
    colors = []
    nodes_txt = []
    for g in goods:
        ratios.append(g["exact_mms"] / g["avg_floor"])
        colors.append("#2a9d8f" if g["is_tight"] else "#1b4965")
        nodes_txt.append(f"{g['bnb_proof_nodes']}")
    for c in chores:
        ratios.append(c["exact_mms"] / c["lower_bound"])
        colors.append("#2a9d8f" if c["is_tight"] else "#bc4749")
        nodes_txt.append(f"{c['bnb_proof_nodes']}")

    xs = list(range(len(labels)))
    bars = ax1.bar(xs, ratios, color=colors, width=0.62, edgecolor="#222222", lw=0.5)
    ax1.axhline(1.0, color="#555555", ls="--", lw=1.0, label="Trivial tight ratio = 1.0")
    for b, ntxt in zip(bars, nodes_txt):
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.025, ntxt,
                 ha="center", va="bottom", fontsize=7.0, rotation=0)
    ax1.axvline(5.5, color="#888888", ls=":", lw=1.0)
    ax1.text(2.5, 1.33, "Goods (MMS / floor(V/n))", ha="center", fontsize=8.2, color="#1b4965", fontweight="bold")
    ax1.text(7.5, 1.33, "Chores (MMS / LB)", ha="center", fontsize=8.2, color="#bc4749", fontweight="bold")
    ax1.set_xticks(xs)
    ax1.set_xticklabels(labels)
    ax1.set_ylim(0, 1.44)
    ax1.set_ylabel("Exact MMS / Trivial Bound (labels = BnB nodes)")
    ax1.set_title("(a) Certified Exact MMS: Tight & Non-Tight (Thms. 2.3, 5.2-5.3)", fontsize=9.4)
    ax1.grid(True, axis="y", alpha=0.22, lw=0.6)

    # Panel (b): Scale benchmarks (n = 4..100 agents, m = 16..1000 items)
    ns = [s["n_agents"] for s in scales]
    ms = [s["m_items"] for s in scales]
    lifts = [s["ordered_lift_strict_improvements"] for s in scales]
    min_r = []
    for s in scales:
        num, den = s["min_achieved_ratio_to_avg"].split("/")
        min_r.append(int(num) / int(den))

    x2 = list(range(len(ns)))
    ax2.bar([i - 0.18 for i in x2], [100.0 * r for r in min_r], width=0.35, color="#1b4965",
            label="Min bag-fill ratio (% of floor(V/n) >= 50%)")
    ax2.bar([i + 0.18 for i in x2], [100.0 * l / n for l, n in zip(lifts, ns)], width=0.35, color="#2a9d8f",
            label="Agents strictly improved by ordered lift (%)")
    ax2.axhline(50.0, color="#bc4749", ls="--", lw=1.2, label="Certified 1/2-MMS floor (Thm. 3.3)")
    ax2.set_xticks(x2)
    ax2.set_xticklabels([f"n={n}\nm={m}" for n, m in zip(ns, ms)])
    ax2.set_ylim(0, 118)
    ax2.set_ylabel("Percentage (%)")
    ax2.set_title("(b) End-to-End 1/2-MMS Bag-Filling & Lift (Thms. 3.2-3.3)", fontsize=9.4)
    ax2.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.93)

    plt.tight_layout(pad=1.2, w_pad=2.4)
    fig.savefig(FIG_DIR / "fig1_nontight_bnb_and_scale.pdf")
    fig.savefig(FIG_DIR / "fig1_nontight_bnb_and_scale.png", dpi=240)
    plt.close(fig)
    print(f"Figure written to {FIG_DIR}")


if __name__ == "__main__":
    main()
