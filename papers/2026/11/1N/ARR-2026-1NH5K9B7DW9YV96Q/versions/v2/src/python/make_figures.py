#!/usr/bin/env python3
"""Generate publication-grade vector figure for ARR-2026-1NH5K9B7DW9YV96Q v2."""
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
    "legend.fontsize": 7.7,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def main() -> None:
    report = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
    p23 = report["pillar2_and_3_laurent_cartier"]
    p5 = report["pillar5_superpoly_crossover"]["rows"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.85), dpi=300)

    # Panel (a): Iterated Cartier pole-order contraction from N = 100 across primes p in {2,3,5,7,11,13}
    colors = {2: "#1b4965", 3: "#2a9d8f", 5: "#e76f51", 7: "#8d5b4c", 11: "#6a4c93", 13: "#bc4749"}
    markers = {2: "o", 3: "s", 5: "^", 7: "D", 11: "v", 13: "P"}
    for row in p23:
        p = row["p"]
        traj = row["pole_bound_trajectory"]
        rs = list(range(len(traj)))
        ax1.plot(
            rs, traj,
            marker=markers[p], lw=1.7, ms=5.0, color=colors[p],
            label=rf"$p={p}$ ($r={row['stabilization_steps_r']},\ p^r={row['p_pow_r']} \geq 100$)",
        )
    ax1.axhline(1, color="#264653", ls="--", lw=1.0, alpha=0.8)
    ax1.text(0.15, 0.78, r"Simple-pole floor $N=1$ ($\mathrm{Res}_0$ invariant across all $r$)", fontsize=7.4, color="#264653")
    ax1.set_yscale("log")
    ax1.set_xlabel(r"Cartier iterations $r$ ($C_p^r$)")
    ax1.set_ylabel(r"Pole-order bound $N_r = \lceil N_{r-1}/p \rceil$ (log scale)")
    ax1.set_title(r"(a) Iterated Cartier Pole Contraction from $N=100$ (Thms. 3.3, 3.4)")
    ax1.set_xticks(range(0, 8))
    ax1.set_ylim(0.65, 165)
    ax1.grid(True, which="both", alpha=0.20, lw=0.6)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.2)

    # Panel (b): Tight super-polynomial crossover margin at u = k + 1 (Thm. 5.1)
    ks = [r["k"] for r in p5]
    lhs = [r["u_pow_5"] for r in p5]
    rhs = [r["k_times_u_pow_4"] for r in p5]
    ax2.plot(ks, lhs, marker="o", lw=1.8, ms=4.8, color="#1b4965",
             label=r"Super-polynomial exponent $u^5 = (k+1)^5$")
    ax2.plot(ks, rhs, marker="s", lw=1.6, ms=4.5, ls="--", color="#e76f51",
             label=r"Polynomial exponent $k u^4 = k(k+1)^4$")
    ax2.fill_between(ks, rhs, lhs, color="#2a9d8f", alpha=0.18,
                     label=r"Certified strict margin $u^5 - ku^4 = (k+1)^4 > 0$")
    ax2.annotate(
        r"Tight at $u=k=1$: $1^5 = 1\cdot 1^4$" "\n" r"First strict gap ($k=1,u=2$): $32 > 16$",
        xy=(1, 32), xytext=(3.1, 140),
        arrowprops={"arrowstyle": "->", "color": "#1b4965", "lw": 0.9},
        fontsize=7.5, color="#1b4965",
    )
    ax2.set_yscale("log")
    ax2.set_xlabel(r"Polynomial degree $k$ (evaluated at tight threshold $u = k + 1$)")
    ax2.set_ylabel(r"Base-2 log exponent (log scale)")
    ax2.set_title(r"(b) Exact Super-Polynomial Crossover $2^{u^5} > (2^{u^4})^k$ (Thm. 5.1)")
    ax2.set_xticks(ks)
    ax2.grid(True, which="both", alpha=0.20, lw=0.6)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=7.2)

    plt.tight_layout(pad=1.2, w_pad=2.0)
    fig.savefig(FIG_DIR / "fig1_cartier_pole_contraction_and_pin.pdf")
    fig.savefig(FIG_DIR / "fig1_cartier_pole_contraction_and_pin.png", dpi=240)
    plt.close(fig)
    print(f"Figure written to {FIG_DIR}")


if __name__ == "__main__":
    main()
