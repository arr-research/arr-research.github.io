#!/usr/bin/env python3
"""Generate publication-grade vector figure for ARR-2026-01PYB3Q92196PV85 v2."""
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
    "font.size": 9.3,
    "axes.titlesize": 9.5,
    "axes.labelsize": 9.1,
    "legend.fontsize": 7.6,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

LABELS = {
    "K4_minus_e": r"$K_4{-}e$",
    "K4": r"$K_4$",
    "W4": r"$W_4$",
    "K5_minus_e": r"$K_5{-}e$",
    "K5": r"$K_5$",
    "K3_3": r"$K_{3,3}$",
    "K6_minus_3e": r"$K_6{-}3e$",
}


def main() -> None:
    report = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
    grows = report["pillar1_2_3_graphs_kelly_lovasz"]
    lrows = report["pillar4_legendre_exact"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.85), dpi=300)

    # Panel (a): Edge count vs Lovasz threshold (1/2) C(n,2) across benchmark graphs + sharp boundary
    xs = list(range(len(grows) + 1))
    names = [r"$K_{1,3}\text{ vs }K_3{+}K_1$"] + [LABELS.get(r["graph"], r["graph"]) for r in grows]
    ms = [3] + [r["m"] for r in grows]
    thresh = [3.0] + [r["n"] * (r["n"] - 1) / 4.0 for r in grows]
    colors = ["#bc4749"] + ["#1b4965" for _ in grows]

    w = 0.36
    ax1.bar([i - w / 2 for i in xs], ms, width=w, color=colors,
            label=r"Edge count $|E(G)|$ (red: sharp boundary $4m = n(n-1)$)")
    ax1.bar([i + w / 2 for i in xs], thresh, width=w, color="#e9c46a",
            label=r"Lovász threshold $\frac{1}{2}\binom{n}{2} = \frac{n(n-1)}{4}$")
    for i, (m, th) in enumerate(zip(ms, thresh)):
        tag = "sharp" if i == 0 else f"+{m - th:g}"
        col = "#bc4749" if i == 0 else "#1b4965"
        ax1.text(i - w / 2, m + 0.3, tag, ha="center", va="bottom", fontsize=7.0, color=col)
    ax1.set_xticks(xs)
    ax1.set_xticklabels(names, rotation=24, ha="right")
    ax1.set_ylabel("Edges")
    ax1.set_title(r"(a) Lovász Edge-Density Threshold & Sharpness (Thms. 3.3, 3.4)")
    ax1.set_ylim(0, max(ms) * 1.24)
    ax1.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.1)

    # Panel (b): Exact prime Legendre valuation nu_p(R!) vs universal bound R/(p-1) up to R=100
    p_colors = {2: "#1b4965", 3: "#2a9d8f", 5: "#e76f51", 7: "#8d5b4c", 11: "#6a4c93"}
    p_markers = {2: "o", 3: "s", 5: "^", 7: "D", 11: "v"}
    rs_all = [10, 25, 50, 100]
    for p in (2, 3, 5, 7, 11):
        vals = [next(r["exact_padic_val_R_fact"] for r in lrows if r["p"] == p and r["R"] == rv) for rv in rs_all]
        bnds = [rv / (p - 1) for rv in rs_all]
        ax2.plot(rs_all, vals, marker=p_markers[p], lw=1.7, ms=5.0, color=p_colors[p],
                 label=rf"$p={p}$: exact $\nu_p(R!)$ ($\nu_{{{p}}}(100!)={vals[-1]}$)")
        ax2.plot(rs_all, bnds, ls=":", lw=1.0, color=p_colors[p], alpha=0.55)
    ax2.text(65, 53, r"Dotted: bound $R/(p-1)$", fontsize=7.6, color="#264653")
    ax2.set_xlabel(r"Factorial argument $R$ (verified by exact big-int divisibility up to $100!$)")
    ax2.set_ylabel(r"$p$-adic valuation $\nu_p(R!)$")
    ax2.set_title(r"(b) Exact Prime Legendre Valuation & Upper Bound (Thms. 4.1, 4.2)")
    ax2.set_xticks(rs_all)
    ax2.grid(True, alpha=0.22, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.1)

    plt.tight_layout(pad=1.2, w_pad=2.0)
    fig.savefig(FIG_DIR / "fig1_lovasz_threshold_and_legendre.pdf")
    fig.savefig(FIG_DIR / "fig1_lovasz_threshold_and_legendre.png", dpi=240)
    plt.close(fig)
    print(f"Figure written to {FIG_DIR}")


if __name__ == "__main__":
    main()
