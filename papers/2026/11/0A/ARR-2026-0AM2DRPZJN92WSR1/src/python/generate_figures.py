"""Generate 3 publication-quality figures for Frontier F24 (ARR-2026-0AM2DRPZJN92WSR1).
Reads exclusively from data/verification_summary.json and auto-detects ROOT so it runs
identically from both the development directory and the archived AIRR record src/python/.
"""
from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

_HERE = Path(__file__).resolve()
ROOT = (
    _HERE.parents[2]
    if _HERE.parent.name == "python" and _HERE.parents[1].name == "src"
    else _HERE.parents[1]
)
DATA_PATH = ROOT / "data" / "verification_summary.json"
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
    "figure.dpi": 220,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "grid.linestyle": "--",
})


def make_fig1(data: dict) -> None:
    singer = data["singer_prime_powers_le_32"]
    cuts = data["singer_all_cuts_census"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), constrained_layout=True)

    # Panel (a): All 18 prime powers q <= 32: p(a) = g1 - 1 vs s_max(a) = g2
    qs = [r["q"] for r in singer]
    ps = [r["p_len"] for r in singer]
    smax = [r["s_max"] for r in singer]
    is_pp = [r["k"] > 1 for r in singer]

    x = np.arange(len(qs))
    ax1.fill_between(x, smax, ps, color="#2a9d8f", alpha=0.18, label=r"Rigid margin $p(a) - s_{\max}(a) \geq 0$")
    ax1.plot(x, ps, "-o", color="#1d3557", lw=2.0, ms=5.5, label=r"Prefix length $p(a) = g_1 - 1$")
    ax1.plot(x, smax, "-s", color="#e76f51", lw=1.9, ms=5.0, label=r"Max adjacent step $s_{\max}(a) = g_2$")
    # Highlight non-prime prime powers q = p^k (k >= 2)
    pp_x = [i for i, flag in enumerate(is_pp) if flag]
    pp_p = [ps[i] for i in pp_x]
    ax1.scatter(pp_x, pp_p, s=85, facecolors="none", edgecolors="#d62828", lw=1.6, zorder=5,
                label=r"Non-prime powers ($q = p^k, k \geq 2$)")

    ax1.set_xticks(x)
    ax1.set_xticklabels([str(q) for q in qs], rotation=45, ha="right")
    ax1.set_xlabel(r"Prime power $q$ (ruler size $n = q + 1$, modulus $v = q^2 + q + 1$)")
    ax1.set_ylabel("Difference value")
    ax1.set_title(r"(a) Cut Singer Rigidity Across All 18 Prime Powers $q \leq 32$")
    ax1.set_ylim(0, 185)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): All-(q+1)-cut exact LP census for q <= 11
    c_qs = [c["q"] for c in cuts]
    opt_frac = [100.0 * c["optimal_cuts"] / c["total_cuts"] for c in cuts]
    max_slack = [max(float(Fraction(e["gap_L_minus_Lstar"])) for e in c["cuts"]) for c in cuts]

    x2 = np.arange(len(c_qs))
    w = 0.38
    bars1 = ax2.bar(x2 - w / 2, opt_frac, width=w, color="#2a9d8f", edgecolor="#1b4332",
                    label=r"Optimal cuts ($L^* = L$, % of $q+1$)")
    ax2.set_ylabel("Percentage of cyclic cuts optimal (%)", color="#1b4332")
    ax2.set_ylim(0, 118)
    ax2.set_xticks(x2)
    ax2.set_xticklabels([f"q={q}\n(n={q+1})" for q in c_qs])
    ax2.set_xlabel("Singer difference set (all $q+1$ cyclic cuts audited)")
    ax2.set_title(r"(b) All-Cuts Exact LP Census ($q \leq 11$)")

    ax2b = ax2.twinx()
    ax2b.grid(False)
    ax2b.plot(x2 + w / 2, max_slack, "-D", color="#c1121f", lw=2.0, ms=6.0,
              label=r"Max non-largest slack $\max(L - L^*)$")
    ax2b.set_ylabel(r"Maximum slack $L - L^*$ among non-largest cuts", color="#c1121f")
    ax2b.set_ylim(0, 20)

    for idx_b, (b, c_item) in enumerate(zip(bars1, cuts)):
        y_off = 2.2 if idx_b != 1 else -7.5
        txt_col = "#1b4332" if idx_b != 1 else "#ffffff"
        va_lbl = "bottom" if idx_b != 1 else "top"
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + y_off,
                 f"{c_item['optimal_cuts']}/{c_item['total_cuts']}",
                 ha="center", va=va_lbl, fontsize=8, color=txt_col, fontweight="bold")

    # Combined legend cleanly placed in upper center-left with zero overlap
    h1, l1 = ax2.get_legend_handles_labels()
    h2, l2 = ax2b.get_legend_handles_labels()
    ax2.legend(h1 + h2, l1 + l2, loc="upper left", frameon=True, framealpha=0.92)

    fig.savefig(FIG_DIR / "fig1_singer_prefix_rigidity.png", dpi=220)
    plt.close(fig)


def make_fig2(data: dict) -> None:
    bc_rows = data["bose_chowla_separation"]
    ogrs = data["classical_ogrs_all_19_le_12"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.7), constrained_layout=True)

    # Panel (a): Projective Singer vs Affine Bose-Chowla failure rate (all phi(v) multipliers)
    qs = [r["q"] for r in bc_rows]
    x = np.arange(len(qs))
    w = 0.28
    singer_fail = [0.0 for _ in qs]
    bc_pref_fail = [100.0 * r["prefix_rigid_failures"] / r["multipliers_tested"] for r in bc_rows]
    bc_cham_fail = [100.0 * r["chamber_optimality_failures"] / r["multipliers_tested"] for r in bc_rows]

    ax1.bar(x - w, singer_fail, width=w, color="#2a9d8f", edgecolor="#1b4332",
            label=r"Projective Singer (all $\varphi(q^2+q+1)$ mult.): 0% failure")
    ax1.bar(x, bc_pref_fail, width=w, color="#f4a261", edgecolor="#9c4a1a",
            label=r"Affine Bose-Chowla: $s_{\max} > p(a)$ (%)")
    ax1.bar(x + w, bc_cham_fail, width=w, color="#d62828", edgecolor="#6a040f",
            label=r"Affine Bose-Chowla: $L^* < L$ failure (%)")

    for i, r in enumerate(bc_rows):
        if r["chamber_optimality_failures"] > 0:
            pct = bc_cham_fail[i]
            ax1.text(x[i] + w, pct + 2.5,
                     f"{r['chamber_optimality_failures']}/{r['multipliers_tested']}",
                     ha="center", va="bottom", fontsize=8.5, color="#6a040f", fontweight="bold")

    ax1.annotate(
        r"$q=7, t=5$: $L=29 \to L^*=27$",
        xy=(3 + w, bc_cham_fail[3] - 2.0), xytext=(0.15, 68),
        arrowprops=dict(arrowstyle="->", color="#6a040f", lw=1.2, connectionstyle="arc3,rad=0.15"),
        fontsize=8.5, bbox=dict(boxstyle="round,pad=0.3", fc="#fff3f3", ec="#6a040f", lw=0.9),
    )

    ax1.set_xticks(x)
    ax1.set_xticklabels([f"q={q}\n({r['multipliers_tested']})" for q, r in zip(qs, bc_rows)])
    ax1.set_xlabel(r"Prime power $q$ (parentheses: $\varphi(q^2-1)$ Bose-Chowla multipliers)")
    ax1.set_ylabel("Failure rate across all coprime multipliers (%)")
    ax1.set_ylim(0, 134)
    ax1.set_title("(a) Projective Singer vs. Affine Bose-Chowla Separation")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.95)

    # Panel (b): Complete census of ALL 19 inequivalent OGRs for 3 <= n <= 12
    labels = [r["label"] for r in ogrs]
    ps = [r["p_len"] for r in ogrs]
    smax = [r["s_max"] for r in ogrs]
    x2 = np.arange(len(labels))
    w2 = 0.38

    ax2.bar(x2 - w2 / 2, ps, width=w2, color="#457b9d", edgecolor="#1d3557",
            label=r"Difference prefix length $p(a)$")
    ax2.bar(x2 + w2 / 2, smax, width=w2, color="#e76f51", edgecolor="#9b2226",
            label=r"Maximum adjacent step $s_{\max}(a)$")

    idx7b = labels.index("7b")
    idx11a = labels.index("11a")
    ax2.annotate(
        r"7b: $p=7 < 9$",
        xy=(idx7b + w2 / 2, smax[idx7b] + 0.5), xytext=(idx7b - 2.6, 26),
        arrowprops=dict(arrowstyle="->", color="#9b2226", lw=1.15, connectionstyle="arc3,rad=-0.1"),
        fontsize=8.2, bbox=dict(boxstyle="round,pad=0.25", fc="#fff7ed", ec="#9b2226", lw=0.85),
    )
    ax2.annotate(
        r"11a: $p=10 < 15$",
        xy=(idx11a + w2 / 2, smax[idx11a] + 0.5), xytext=(idx11a - 5.2, 40),
        arrowprops=dict(arrowstyle="->", color="#9b2226", lw=1.15, connectionstyle="arc3,rad=-0.12"),
        fontsize=8.2, bbox=dict(boxstyle="round,pad=0.25", fc="#fff7ed", ec="#9b2226", lw=0.85),
    )

    ax2.set_xticks(x2)
    ax2.set_xticklabels(labels, rotation=45, ha="right", fontsize=8)
    ax2.set_xlabel(r"All 19 inequivalent optimal integer Golomb rulers ($3 \leq n \leq 12$)")
    ax2.set_ylabel("Integer difference value")
    ax2.set_ylim(0, 56)
    ax2.set_title("(b) Complete 19-Ruler OGR Census (17/19 Prefix-Rigid)")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.95)

    fig.savefig(FIG_DIR / "fig2_projective_vs_affine_and_ogrs.png", dpi=220)
    plt.close(fig)


def make_fig3(data: dict) -> None:
    nonint = data["non_integral_unique_minimizers"]
    w8 = [float(Fraction(s)) for s in nonint["w8"]["marks"]]
    w9 = [float(Fraction(s)) for s in nonint["w9"]["marks"]]
    w8_lifts = [(8, 63.0)] + [(d["n"], float(Fraction(d["L_star"]))) for d in nonint["w8"]["doubling_lifts_verified"]]
    w9_lifts = [(9, 75.5)] + [(d["n"], float(Fraction(d["L_star"]))) for d in nonint["w9"]["doubling_lifts_verified"]]
    slide = [(d["n"], float(d["L"]), float(Fraction(d["L_star"]))) for d in data["doubling_slide_family"]]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), constrained_layout=True)

    # Panel (a): Mark layouts of w^(8) and w^(9) showing forced half-integer marks
    ax1.hlines(1.0, 0, w8[-1], color="#1d3557", lw=2.2)
    ax1.hlines(0.0, 0, w9[-1], color="#2a9d8f", lw=2.2)

    for m, label in zip(w8, nonint["w8"]["marks"]):
        is_half = "/" in label
        ax1.scatter([m], [1.0], s=95 if is_half else 55,
                    color="#d62828" if is_half else "#1d3557", zorder=5,
                    marker="D" if is_half else "o")
        dy = 0.14 if not is_half else 0.18
        ax1.text(m, 1.0 + dy, label, ha="center", va="bottom",
                 fontsize=8.2, color="#d62828" if is_half else "#1d3557",
                 fontweight="bold" if is_half else "normal")

    # Stagger crowded labels near 70, 71, 151/2 on w^(9)
    offsets_w9 = {
        "0": (0, -0.18), "7/2": (1.5, -0.22), "29": (0, -0.18), "36": (0, -0.18),
        "49": (0, -0.18), "59": (0, -0.18), "70": (-3.0, -0.22), "71": (0.2, 0.14),
        "151/2": (1.5, -0.22),
    }
    for m, label in zip(w9, nonint["w9"]["marks"]):
        is_half = "/" in label
        ax1.scatter([m], [0.0], s=95 if is_half else 55,
                    color="#d62828" if is_half else "#2a9d8f", zorder=5,
                    marker="D" if is_half else "o")
        dx, dy = offsets_w9[label]
        va = "bottom" if dy > 0 else "top"
        ax1.text(m + dx, dy, label, ha="center", va=va,
                 fontsize=8.2, color="#d62828" if is_half else "#1b4332",
                 fontweight="bold" if is_half else "normal")

    ax1.set_yticks([0.0, 1.0])
    ax1.set_yticklabels([r"$w^{(9)}$" + "\n" + r"($L^* = \frac{151}{2}$)",
                         r"$w^{(8)}$" + "\n" + r"($L^* = 63$)"])
    ax1.set_xlim(-4, 83)
    ax1.set_ylim(-0.52, 1.52)
    ax1.set_xlabel("Mark coordinate on real line (red diamonds = uniquely forced half-integers)")
    ax1.set_title(r"(a) Certified Half-Integral Unique Chamber Minimizers $w^{(8)}$ and $w^{(9)}$")

    # Panel (b): Doubling-Lift exact trajectories (Theorem 1.4) + Doubling-Slide (Theorem 1.3)
    ax2.semilogy([p[0] for p in w8_lifts], [p[1] for p in w8_lifts], "-o",
                 color="#1d3557", lw=2.0, ms=6.0, label=r"Doubling-Lift from $w^{(8)}$ ($n \geq 8$, forced $19/2$)")
    ax2.semilogy([p[0] for p in w9_lifts], [p[1] for p in w9_lifts], "-D",
                 color="#d62828", lw=2.0, ms=6.0, label=r"Doubling-Lift from $w^{(9)}$ ($n \geq 9$, $L_9^* = 151/2$)")
    ax2.semilogy([p[0] for p in slide], [p[2] for p in slide], "--s",
                 color="#2a9d8f", lw=1.8, ms=5.0, label=r"Doubling-Slide $a^{(n)}$ ($L^* = 2^{n-1}-1 < L$)")

    ax2.set_xticks(range(4, 14))
    ax2.set_xlabel("Number of marks $n$")
    ax2.set_ylabel(r"Exact chamber minimum length $L^*$ (log scale)")
    ax2.set_title(r"(b) Doubling-Lift Uniqueness ($L_{n+1}^* = 2L_n^* + 1$) & Slide Family")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    fig.savefig(FIG_DIR / "fig3_nonintegral_chambers_and_lift.png", dpi=220)
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    make_fig1(data)
    make_fig2(data)
    make_fig3(data)
    print(f"[OK] Generated 3 figures in {FIG_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
