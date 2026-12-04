"""
generate_figures.py — Publication-grade vector figures for
ARR-2026-5HRC3PS9HZ9WDAA5 (v3).
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "results" / "parity_v3_verification.json").read_text(encoding="utf-8"))
OUT = ROOT / "paper" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.5,
    "legend.fontsize": 7.8,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})


def make_fig1() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), constrained_layout=True)

    # Panel (a): Theorem 1 exact gap vs coordinate-test sandwich at n = 2, 3, 4 (unit rates)
    ts = np.linspace(0.0, 0.995, 300)
    coord_ub = 1.0 - ts ** 2
    ax1.plot(ts, coord_ub, color="#34495e", linestyle="--", linewidth=1.8,
             label=r"Coord. test $m(1-t^2)$ (strict UB)")
    for n, col in [(2, "#c0392b"), (3, "#e67e22"), (4, "#16a085"), (8, "#2980b9")]:
        gap = (n - np.sqrt((n - 2) ** 2 + 4 * ts ** 2 * (n - 1))) / 2.0
        ax1.plot(ts, gap, color=col, linewidth=2.0,
                 label=rf"Exact $\mathrm{{gap}}_{{\mathbf{{1}}}}(t)$, $n={n}$")
    ax1.plot(ts, 0.5 * coord_ub, color="#c0392b", linestyle=":", linewidth=1.3,
             label=r"Asymptotic LB $(1-\frac{1}{2})(1-t^2)$ ($n=2$)")
    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(0.0, 1.04)
    ax1.set_xlabel(r"Parity coupling $|t| \in [0, 1)$")
    ax1.set_ylabel(r"Spectral gap $\mathrm{gap}_{\mathbf{1}}(t)$")
    ax1.set_title(r"(a) Exact Gap vs. Coordinate-Test Sandwich (Thm. 1)")
    ax1.grid(alpha=0.25, linestyle="--")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.93)

    # Panel (b): Theorem 2 strict global separation k_ET < 1 - |t| <= rho_LSI <= gap at n = 4 & n = 12
    ts2 = np.linspace(0.005, 0.995, 300)
    et_lb = (1.0 - ts2) / (1.0 + ts2)
    lsi_lb = 1.0 - ts2
    gap4 = (4.0 - np.sqrt(4.0 + 12.0 * ts2 ** 2)) / 2.0
    et_ub4 = 4.0 * np.log(2.0 / (1.0 + ts2)) / (4.0 * np.log(2.0) - np.log(1.0 + ts2))
    et_ub12 = 12.0 * np.log(2.0 / (1.0 + ts2)) / (12.0 * np.log(2.0) - np.log(1.0 + ts2))
    lsi_ub12 = 12.0 * (1.0 - ts2) / (12.0 * np.log(2.0) - np.log(1.0 + ts2))

    ax2.fill_between(ts2, et_lb, et_ub4, color="#16a085", alpha=0.14,
                     label=r"$\kappa_{\mathrm{ET}}(\mu_t,\mathbf{1})$ band ($n=4$)")
    ax2.plot(ts2, gap4, color="#2980b9", linewidth=2.0,
             label=r"$\mathrm{gap}_{\mathbf{1}}(t)$ ($n=4$, $O(t^2)$ smooth)")
    ax2.plot(ts2, lsi_lb, color="#c0392b", linewidth=2.1, linestyle="-",
             label=r"$\rho_{\mathrm{LSI}}$ universal LB $1-|t|$")
    ax2.plot(ts2, et_ub4, color="#16a085", linewidth=2.0, linestyle="--",
             label=r"$U_{\mathrm{ET}}(4, t)$ (strictly $< 1-|t|$)")
    ax2.plot(ts2, et_ub12, color="#8e44ad", linewidth=1.7, linestyle="-.",
             label=r"$U_{\mathrm{ET}}(12, t)$ ($O(|t|)$ linear cusp)")
    ax2.plot(ts2, et_lb, color="#7f8c8d", linewidth=1.4, linestyle=":",
             label=r"Holley–Stroock ET LB $\frac{1-|t|}{1+|t|}$")
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(0.0, 1.04)
    ax2.set_xlabel(r"Parity coupling $|t| \in (0, 1)$")
    ax2.set_ylabel(r"Functional constant")
    ax2.set_title(r"(b) Strict Global Separation $\kappa_{\mathrm{ET}} < \rho_{\mathrm{LSI}} \leq \mathrm{gap}$ (Thm. 2)")
    ax2.grid(alpha=0.25, linestyle="--")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.93, fontsize=7.3)

    fig.savefig(OUT / "fig1_spectrum_and_et_lsi_separation.pdf")
    fig.savefig(OUT / "fig1_spectrum_and_et_lsi_separation.png", dpi=300)
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), constrained_layout=True)

    # Panel (a): Concavity witness g(t) = (3+t)ln(1+t) - 4(ln 2)t > 0 and n*(t) < 4
    ts = np.linspace(0.002, 0.998, 400)
    g_vals = (3.0 + ts) * np.log(1.0 + ts) - 4.0 * np.log(2.0) * ts
    n_star = (1.0 - ts) * np.log(1.0 + ts) / (np.log(1.0 + ts) - ts * np.log(2.0))

    ax1.plot(ts, n_star, color="#2980b9", linewidth=2.2,
             label=r"Critical threshold $n^*(t) = \frac{(1-t)\ln(1+t)}{\ln(1+t)-t\ln 2}$")
    ax1.axhline(4.0, color="#c0392b", linestyle="--", linewidth=1.8,
                label=r"Dimension barrier $n = 4$ (strictly above $n^*(t)$)")
    ax1.axhline(np.log(2.0) / (np.log(2.0) - 0.5), color="#7f8c8d", linestyle=":", linewidth=1.4,
                label=r"$\sup_{t\in(0,1)} n^*(t) = \frac{\ln 2}{\ln 2 - 1/2} \approx 3.5887$")
    ax1.fill_between(ts, n_star, 4.0, color="#16a085", alpha=0.14,
                     label=r"Strict separation margin ($g(t) > 0$)")
    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(3.15, 4.15)
    ax1.set_xlabel(r"Parity coupling $|t| \in (0, 1)$")
    ax1.set_ylabel(r"Critical dimension $n^*(t)$")
    ax1.set_title(r"(a) Exact Concavity Threshold $n^*(t) < 4$ (Thm. 2)")
    ax1.grid(alpha=0.25, linestyle="--")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=7.3)

    # Panel (b): Theorem 3 exponential redundancy suppression on linear-code laws (log scale)
    t_curve = np.linspace(0.08, 0.98, 250)
    # Single parity n=4 (r=1, 2^r=2, R=4) exact gap vs Hamming [7,4,3] (r=3, 2^r=8, R=7)
    # and Extended Hamming [8,4,4] (r=4, 2^r=16, R=8) exact signed-subcode & codeword ET bounds
    gap_n4 = (4.0 - np.sqrt(4.0 + 12.0 * t_curve ** 2)) / 2.0
    h7_ray = 7.0 * (1.0 - t_curve) / (2.0 * (1.0 - t_curve) + 8.0 * t_curve)
    h8_ray = 8.0 * (1.0 - t_curve) / (2.0 * (1.0 - t_curve) + 16.0 * t_curve)
    h7_et = 7.0 * np.log(1.0 + (1.0 - t_curve) / (1.0 - t_curve + 8.0 * t_curve)) / np.log(128.0 / (1.0 - t_curve + 8.0 * t_curve))
    h8_et = 8.0 * np.log(1.0 + (1.0 - t_curve) / (1.0 - t_curve + 16.0 * t_curve)) / np.log(256.0 / (1.0 - t_curve + 16.0 * t_curve))

    ax2.plot(t_curve, gap_n4, color="#34495e", linewidth=1.8, linestyle="--",
             label=r"Single parity $n=4$ ($r=1$): exact $\mathrm{gap}$")
    ax2.plot(t_curve, h7_ray, color="#e67e22", linewidth=2.0,
             label=r"Hamming $[7,4,3]$ ($r=3, d^\perp=4$): $\mathrm{gap}$ UB")
    ax2.plot(t_curve, h8_ray, color="#c0392b", linewidth=2.0,
             label=r"Ext. Hamming $[8,4,4]$ ($r=4, d^\perp=4$): $\mathrm{gap}$ UB")
    ax2.plot(t_curve, h7_et, color="#16a085", linewidth=1.8, linestyle="-.",
             label=r"Hamming $[7,4,3]$: codeword $\kappa_{\mathrm{ET}}$ UB")
    ax2.plot(t_curve, h8_et, color="#8e44ad", linewidth=1.8, linestyle=":",
             label=r"Ext. Hamming $[8,4,4]$: codeword $\kappa_{\mathrm{ET}}$ UB")

    # Overlay exact zero-float verified rational points
    for key, col, mk in [("hamming_743", "#e67e22", "o"), ("ext_hamming_844", "#c0392b", "s")]:
        rows = DATA["theorem3_local_blocks_and_linear_codes"][key]["rows"]
        xs = [int(r["t"].split("/")[0]) / int(r["t"].split("/")[1]) for r in rows]
        ys = [float(r["signed_subcode_rayleigh_dec"]) for r in rows]
        ax2.scatter(xs, ys, color=col, marker=mk, s=34, zorder=6)

    ax2.set_yscale("log")
    ax2.set_xlim(0.08, 1.0)
    ax2.set_ylim(5e-3, 1.5)
    ax2.set_xlabel(r"Code-mixture parameter $t \in (0, 1)$")
    ax2.set_ylabel(r"Spectral gap / $\kappa_{\mathrm{ET}}$ upper bound (log scale)")
    ax2.set_title(r"(b) Exponential Redundancy Collapse $2^{-(n-k)}$ (Thm. 3)")
    ax2.grid(alpha=0.25, which="both", linestyle="--")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.93, fontsize=7.0)

    fig.savefig(OUT / "fig2_concavity_and_linear_code_collapse.pdf")
    fig.savefig(OUT / "fig2_concavity_and_linear_code_collapse.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print(f"T13_FIGURES_GENERATED={OUT}")
