#!/usr/bin/env python3
"""Generate publication-grade vector figure for ARR-2026-4D35ZWFDEB96WSSE v2."""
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
    "axes.titlesize": 9.6,
    "axes.labelsize": 9.2,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.2,
    "ytick.labelsize": 8.2,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def main() -> None:
    report = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
    shells = report["pillar1_4_behrend_spheres"]["behrend_shells"]
    pows = report["pillar2_abbott_hanson_sunflowers"]["triangle_powers"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.85), dpi=300)

    # Panel (a): Behrend 3-AP-free shells vs Pigeonhole lower bound (Thms. 2.2 & 5.1)
    xs = list(range(len(shells)))
    labels = [f"m={s['m']}, d={s['d']}\n(R*={s['best_radius_R']})" for s in shells]
    obs = [s["shell_size"] for s in shells]
    pigeon = [s["pigeonhole_lower_bound"] for s in shells]
    w = 0.36
    ax1.bar([i - w / 2 for i in xs], obs, width=w, color="#1b4965",
            label="Verified 3-AP-free shell |S_{R*}|")
    ax1.bar([i + w / 2 for i in xs], pigeon, width=w, color="#2a9d8f",
            label="Pigeonhole LB ceil(d^m/(m(d-1)^2+1))")
    for i, o in enumerate(obs):
        ax1.text(i - w / 2, o + 1.5, str(o), ha="center", va="bottom", fontsize=7.6)
    ax1.set_xticks(xs)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel("3-AP-free subset cardinality")
    ax1.set_title("(a) Exact Behrend 3-AP-Free Shells (Thms. 2.3, 5.1)")
    ax1.set_ylim(0, max(obs) * 1.24)
    ax1.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.93)

    # Panel (b): Abbott-Hanson iterated sunflower-free exponential growth (Thms. 3.2-3.3)
    ts = [p["t"] for p in pows]
    ks = [p["uniformity_k"] for p in pows]
    sizes = [p["family_size"] for p in pows]
    ax2.semilogy(ks, sizes, "o-", color="#1b4965", lw=1.8, ms=6.0,
                 label="F_tri^(x t): 3-SF-free (2t)-uniform, size 3^t")
    ax2.scatter([2, 4], [6, 36], marker="s", s=55, color="#bc4749", zorder=5,
                label="K_4 & K_4 x K_4: 4-SF-free, sizes 6 & 36")
    for k, sz in zip(ks, sizes):
        ax2.annotate(f"3^{k//2}={sz}", xy=(k, sz), xytext=(k + 0.12, sz * 0.72), fontsize=8.0, color="#1b4965")
    ax2.annotate("K_4^2: 36 sets\n(58,905 4-tuples checked)", xy=(4, 36), xytext=(4.55, 34),
                 arrowprops={"arrowstyle": "->", "color": "#bc4749", "lw": 0.9},
                 fontsize=7.8, color="#bc4749")
    ax2.set_xlabel("Set uniformity k")
    ax2.set_ylabel("Certified sunflower-free family size (log scale)")
    ax2.set_title("(b) Abbott-Hanson Supermultiplicativity (Thms. 3.2-3.3)")
    ax2.set_xticks([2, 4, 6, 8])
    ax2.set_xlim(1.5, 8.8)
    ax2.set_ylim(2, 140)
    ax2.grid(True, which="both", alpha=0.22, lw=0.6)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.93)

    plt.tight_layout(pad=1.2, w_pad=2.2)
    fig.savefig(FIG_DIR / "fig1_behrend_and_abbott_hanson.pdf")
    fig.savefig(FIG_DIR / "fig1_behrend_and_abbott_hanson.png", dpi=240)
    plt.close(fig)
    print(f"Figure written to {FIG_DIR}")


if __name__ == "__main__":
    main()
