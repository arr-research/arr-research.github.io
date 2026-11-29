#!/usr/bin/env python3
"""
Generate 3 publication-grade 300-DPI figures for Frontier F22 directly from
data/verification_summary.json.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

_HERE = Path(__file__).resolve()
ROOT = _HERE.parents[2] if _HERE.parent.name == "python" and _HERE.parents[1].name == "src" else _HERE.parents[1]
DATA_PATH = ROOT / "data" / "verification_summary.json"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def load_data() -> dict:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def make_fig1(data: dict) -> None:
    even_rows = data["even_q_gap_closure_table"]
    qs_even = [r["q"] for r in even_rows]
    lb_even = [r["chi_he_lower_excess"] for r in even_rows]
    ub_even = [r["chi_he_upper_excess"] for r in even_rows]
    k0_even = [r["explicit_K0"] for r in even_rows]
    fmax_even = [r["F_max"] for r in even_rows]

    qs_odd = list(range(3, 32, 2))
    exc_odd = [q - 1 for q in qs_odd]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    # Panel (a): Closing Chi-He's even-q gap
    ax1.fill_between(
        qs_even, lb_even, ub_even,
        color="#f59e0b", alpha=0.25,
        label=r"Chi--He (2026) even-$q$ gap $[q/2-1,\,q-1]$"
    )
    ax1.plot(
        qs_odd, exc_odd, "s--", color="#475569", markersize=4.5, linewidth=1.2,
        label=r"Odd $q$: exact $R(C_{qk},\mathbb{Z}_q)-qk = q-1$"
    )
    ax1.plot(
        qs_even, ub_even, ":", color="#b45309", linewidth=1.1,
        label=r"Chi--He even-$q$ upper bound $q-1$"
    )
    ax1.plot(
        qs_even, lb_even, "o-", color="#1d4ed8", markersize=5.2, linewidth=1.9,
        label=r"Theorem 1.2 (even $q$): exact $q/2-1$"
    )
    ax1.annotate(
        r"Gap of size $q/2$ closed" "\n" r"for all even $q \geq 4$",
        xy=(22, 10), xytext=(12, 21.5),
        arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.1),
        fontsize=8.3, color="#1e3a8a",
        bbox=dict(boxstyle="round,pad=0.3", fc="#eff6ff", ec="#93c5fd", lw=0.8)
    )
    ax1.set_xlabel(r"Cyclic modulus $q$")
    ax1.set_ylabel(r"Additive excess $R(C_{qk}, \mathbb{Z}_q) - qk$")
    ax1.set_title(r"(a) Exact Resolution of the Even-$q$ Cycle Gap")
    ax1.grid(True, linestyle=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Explicit K_0(q) and F_max(q) scaling
    ax2.plot(
        qs_even, k0_even, "o-", color="#0f766e", markersize=4.8, linewidth=1.8,
        label=r"Explicit $K_0(\mathbb{Z}_q) = \lceil M_0(\mathbb{Z}_q)/q \rceil$"
    )
    ax2.plot(
        qs_even, fmax_even, "D--", color="#7c3aed", markersize=4.3, linewidth=1.4,
        label=r"Max defect set $|F| \leq F_{\max}(\mathbb{Z}_q)$"
    )
    chi_he_pik = [35 * q for q in qs_even]
    ax2.plot(
        qs_even, chi_he_pik, "^:", color="#dc2626", markersize=4.0, linewidth=1.2,
        label=r"Chi--He Pikhurko threshold $35q$ (non-exact for even $q$)"
    )
    ax2.set_xlabel(r"Even cyclic modulus $q$")
    ax2.set_ylabel(r"Explicit threshold / defect bound")
    ax2.set_title("(b) Elementary Descent Thresholds (No Turán / KLMS)")
    ax2.set_yscale("log")
    ax2.grid(True, which="both", linestyle=":", alpha=0.4)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92)

    fig.tight_layout()
    out = FIG_DIR / "fig1_even_q_gap_closure.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def make_fig2(data: dict) -> None:
    rows = data["group_classification_table"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # Panel (a): D(2*Gamma)-1 across all 36 finite Abelian groups of order 2..24
    for r in rows:
        q = r["order_q"]
        exc = r["additive_excess_D2_minus_1"]
        moduli = r["moduli"]
        if r["two_Gamma_order"] == 1:
            cat = "elem2"
        elif len(moduli) == 1 and q % 2 == 1:
            cat = "odd_cyc"
        elif len(moduli) == 1 and q % 2 == 0:
            cat = "even_cyc"
        else:
            cat = "non_cyc"
        r["_cat"] = cat

    styles = {
        "odd_cyc":  ("s", "#475569", r"Odd cyclic $\mathbb{Z}_q$ ($q-1$)"),
        "even_cyc": ("o", "#1d4ed8", r"Even cyclic $\mathbb{Z}_q$ ($q/2-1$)"),
        "elem2":    ("*", "#15803d", r"Elementary $2$-groups $\mathbb{Z}_2^r$ ($0$, Hamiltonian!)"),
        "non_cyc":  ("D", "#d97706", r"Other non-cyclic $\Gamma$ ($D(2\Gamma)-1$)"),
    }
    for cat, (mk, col, lbl) in styles.items():
        pts = [r for r in rows if r["_cat"] == cat]
        xs = [r["order_q"] for r in pts]
        ys = [r["additive_excess_D2_minus_1"] for r in pts]
        ms = 9.0 if cat == "elem2" else 5.5
        ax1.scatter(xs, ys, marker=mk, c=col, s=ms**2, label=lbl, zorder=4, edgecolors="white", linewidths=0.4)

    # Reference lines y = q - 1 and y = q/2 - 1
    qgrid = np.linspace(2, 24, 100)
    ax1.plot(qgrid, qgrid - 1, "--", color="#94a3b8", lw=0.9, zorder=1)
    ax1.plot(qgrid, qgrid / 2 - 1, ":", color="#60a5fa", lw=1.0, zorder=1)

    # Annotate notable non-cyclic groups (well-separated offsets to prevent overlap)
    ann_map = {
        (2, 2):       (r"$\mathbb{Z}_2^2$", (-0.6, -0.95)),
        (2, 2, 2):    (r"$\mathbb{Z}_2^3$", (-0.7, -0.95)),
        (2, 2, 2, 2): (r"$\mathbb{Z}_2^4$", (-0.7, -0.95)),
        (3, 3):       (r"$\mathbb{Z}_3^2$", (-3.1, 2.2)),
        (2, 4):       (r"$\mathbb{Z}_2\times\mathbb{Z}_4$", (1.2, 0.9)),
        (4, 4):       (r"$\mathbb{Z}_4^2$", (-2.2, 1.5)),
        (2, 12):      (r"$\mathbb{Z}_2\times\mathbb{Z}_{12}$", (-5.8, 1.2)),
        (2, 2, 6):    (r"$\mathbb{Z}_2^2\times\mathbb{Z}_6$", (-5.8, -0.9)),
    }
    for r in rows:
        key = tuple(r["moduli"])
        if key in ann_map:
            txt, (dx, dy) = ann_map[key]
            ax1.annotate(
                txt,
                xy=(r["order_q"], r["additive_excess_D2_minus_1"]),
                xytext=(r["order_q"] + dx, r["additive_excess_D2_minus_1"] + dy),
                fontsize=7.6, color="#1e293b",
                arrowprops=dict(arrowstyle="-", color="#94a3b8", lw=0.6),
            )

    ax1.set_xlabel(r"Group order $q = |\Gamma|$")
    ax1.set_ylabel(r"Exact cycle excess $D(2\Gamma) - 1$")
    ax1.set_title(r"(a) Exact Excess $D(2\Gamma)-1$ Across All 36 Groups ($q \leq 24$)")
    ax1.set_xlim(1, 25.5)
    ax1.set_ylim(-1.6, 24.5)
    ax1.grid(True, linestyle=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.6)

    # Panel (b): Visual diagram of Lean-certified K_5 avoiding coloring for R(C_4, Z_4) = 6
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.set_title(r"(b) Certified $K_5$ Witness: $R(C_4,\mathbb{Z}_4)=6 > 5$")

    angles = [math.pi / 2 + 2 * math.pi * i / 5 for i in range(5)]
    pos = {i: (math.cos(a), math.sin(a)) for i, a in enumerate(angles)}
    edge_colors_map = {
        0: ("#64748b", "solid", 1.5),
        1: ("#2563eb", "solid", 2.0),
        2: ("#16a34a", "dashed", 2.0),
        3: ("#dc2626", "dotted", 2.3),
    }
    w5 = data["small_k_certifications"]["C4_Z4"]["k5_witness_edges"]
    for edge_str, val in w5.items():
        u, v = [int(x) for x in edge_str.split("-")]
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        col, ls, lw = edge_colors_map[val]
        ax2.plot([x1, x2], [y1, y2], color=col, linestyle=ls, linewidth=lw, zorder=2)
        # Edge weight label slightly offset from midpoint
        mx = 0.56 * x1 + 0.44 * x2
        my = 0.56 * y1 + 0.44 * y2
        ax2.text(
            mx, my, str(val), fontsize=7.5, fontweight="bold", color=col,
            ha="center", va="center",
            bbox=dict(boxstyle="circle,pad=0.14", fc="white", ec="none", alpha=0.88),
            zorder=5
        )
    for i, (x, y) in pos.items():
        ax2.scatter([x], [y], s=260, c="#0f172a", zorder=6)
        ax2.text(x, y, str(i), color="white", fontsize=8.8, fontweight="bold",
                 ha="center", va="center", zorder=7)

    handles = [
        plt.Line2D([0], [0], color=edge_colors_map[c][0], linestyle=edge_colors_map[c][1],
                   lw=edge_colors_map[c][2], label=f"color {c}")
        for c in range(4)
    ]
    ax2.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.06),
               frameon=True, fontsize=7.4, handlelength=1.8, columnspacing=0.9)
    ax2.set_xlim(-1.28, 1.28)
    ax2.set_ylim(-1.30, 1.25)

    fig.tight_layout()
    out = FIG_DIR / "fig2_abelian_group_landscape.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def make_fig3(data: dict) -> None:
    rows = data["group_classification_table"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    # Panel (a): Subgroup-descent defect bound F_max(Gamma) vs naive O(q log q) bound
    qs = [r["order_q"] for r in rows]
    fmax = [r["F_max_bound"] for r in rows]
    exps = [r["exponent"] for r in rows]
    is_elem2 = [r["two_Gamma_order"] == 1 for r in rows]

    xs_e2 = [q for q, fl in zip(qs, is_elem2) if fl]
    ys_e2 = [f for f, fl in zip(fmax, is_elem2) if fl]
    xs_ot = [q for q, fl in zip(qs, is_elem2) if not fl]
    ys_ot = [f for f, fl in zip(fmax, is_elem2) if not fl]

    ax1.scatter(xs_ot, ys_ot, c="#2563eb", marker="o", s=34, alpha=0.85,
                label=r"General $\Gamma$: $F_{\max}(\Gamma)$ (geometric chain)")
    ax1.scatter(xs_e2, ys_e2, c="#15803d", marker="*", s=95, zorder=5,
                label=r"Elementary $2$-groups ($\Delta=0$, linear $\leq 32q-32$)")

    qg = np.linspace(2, 24, 100)
    ax1.plot(qg, 32 * (qg - 1), "--", color="#15803d", lw=1.1, alpha=0.75,
             label=r"Linear envelope $32(q-1)$")
    ax1.plot(qg, 32 * (qg - 1) + 4 * (qg - 1) * np.log2(qg), ":", color="#dc2626", lw=1.2,
             label=r"Universal bound $32(q-1)+4(q-1)\log_2 q$")
    ax1.set_xlabel(r"Group order $q = |\Gamma|$")
    ax1.set_ylabel(r"Maximal defect set bound $F_{\max}(\Gamma)$")
    ax1.set_title(r"(a) Iterated Switch-Stabilizer Descent Defect Bound")
    ax1.grid(True, linestyle=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.6)

    # Panel (b): Generalized Wheel Hub-Cancellation Theorem (Theorem 3)
    # Show s_min = min{s >= 1 : exp(Gamma) | (s+2)} vs order q across all 36 groups
    xs_p = [r["order_q"] for r in rows if len(r["moduli"]) == 1 and r["order_q"] in {3,5,7,11,13,17,19,23}]
    ys_p = [r["min_wheel_hub_s"] for r in rows if len(r["moduli"]) == 1 and r["order_q"] in {3,5,7,11,13,17,19,23}]
    xs_new = [r["order_q"] for r in rows if not (len(r["moduli"]) == 1 and r["order_q"] in {3,5,7,11,13,17,19,23})]
    ys_new = [r["min_wheel_hub_s"] for r in rows if not (len(r["moduli"]) == 1 and r["order_q"] in {3,5,7,11,13,17,19,23})]

    ax2.scatter(xs_p, ys_p, c="#475569", marker="s", s=40, zorder=4,
                label=r"Odd prime $\mathbb{Z}_p$ (Chi--He 2026: $s_{\min}=p-2$)")
    ax2.scatter(xs_new, ys_new, c="#7c3aed", marker="o", s=40, zorder=4,
                label=r"Composite & non-cyclic $\Gamma$ (Theorem 1.6)")
    ax2.plot(qg, qg - 2, "--", color="#94a3b8", lw=0.9, label=r"$s = q - 2$")

    # Annotate key non-cyclic hub collapses (e.g., Z_2^r has exp=2 -> s_min=2!)
    for r in rows:
        key = tuple(r["moduli"])
        if key in {(2, 2, 2, 2), (3, 3), (2, 12)}:
            lbl, dx, dy = {
                (2, 2, 2, 2): (r"$\mathbb{Z}_2^4,\,\mathbb{Z}_4^2$ ($s_{\min}=2$)", 1.0, 4.2),
                (3, 3): (r"$\mathbb{Z}_3^2$ ($s_{\min}=1$)", 1.2, 2.2),
                (2, 12): (r"$\mathbb{Z}_2\times\mathbb{Z}_{12}$ ($s_{\min}=10$)", -6.2, 2.2),
            }[key]
            ax2.annotate(
                lbl,
                xy=(r["order_q"], r["min_wheel_hub_s"]),
                xytext=(r["order_q"] + dx, r["min_wheel_hub_s"] + dy),
                fontsize=7.6, color="#4c1d95",
                arrowprops=dict(arrowstyle="-", color="#a78bfa", lw=0.7),
            )

    ax2.set_xlabel(r"Group order $q = |\Gamma|$")
    ax2.set_ylabel(r"Minimum hub count $s_{\min}$ for $R(W_m(s),\Gamma)=m+s$")
    ax2.set_title(r"(b) Generalized Wheel Hub-Cancellation Regime")
    ax2.set_ylim(0, 23.5)
    ax2.grid(True, linestyle=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.6)

    fig.tight_layout()
    out = FIG_DIR / "fig3_descent_architecture_and_wheels.png"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    data = load_data()
    make_fig1(data)
    make_fig2(data)
    make_fig3(data)
    print("[F22] Generated 3 publication-grade figures in", FIG_DIR)


if __name__ == "__main__":
    main()
