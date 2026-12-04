#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF + 300-DPI PNG figures for
AIRR Record ARR-2026-1A608PTGTC9XX9JZ v3 (Hypercube Birkhoff-Hopf Sharp Gap & Sylvester Inertia).
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def configure_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.2,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 7.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
        "figure.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.06,
    })


def make_fig1(data: dict, out_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1))
    plt.subplots_adjust(wspace=0.28)

    # Panel (a): Exact Birkhoff-Hopf Infimum vs Weight Classes at e^{2*beta} = 3 (L = 1..6)
    Ls = np.array([1, 2, 3, 4, 5, 6], dtype=float)
    birkhoff_inf = 2.0 / (3.0 ** Ls + 1.0)
    unif_gap = np.full_like(Ls, 0.5)

    ax1.fill_between(Ls, 1e-4, birkhoff_inf, color="#c0392b", alpha=0.10, label=r"Forbidden zone ($\delta \leq \frac{2}{e^{2|\beta|L}+1}$)")
    ax1.plot(Ls, birkhoff_inf, color="#c0392b", linewidth=2.2, marker="s", markersize=5,
             label=r"Exact Birkhoff–Hopf infimum $\frac{2}{3^L+1}$")
    ax1.plot(Ls, unif_gap, color="#1f77b4", linewidth=2.0, linestyle="--", marker="o", markersize=4.5,
             label=r"Uniform weight $w \equiv 1$ ($\delta = 1/2$)")

    # Overlay exact rational two-corner gaps (eps = 1/100 and eps = 1/10000) for ferro_c3
    tc_1e2_L, tc_1e2_g = [], []
    tc_1e4_L, tc_1e4_g = [], []
    for row in data["theorem3_sharpness"]["sandwich_rows"]:
        if row["regime"] != "ferro_c3":
            continue
        if row["eps"] == "1/100":
            tc_1e2_L.append(row["L"])
            tc_1e2_g.append(float(row["exact_gap"]))
        elif row["eps"] == "1/10000":
            tc_1e4_L.append(row["L"])
            tc_1e4_g.append(float(row["exact_gap"]))
    ax1.plot(tc_1e2_L, tc_1e2_g, color="#e67e22", linewidth=1.7, marker="^", markersize=5,
             label=r"Two-corner $w_\varepsilon$ ($\varepsilon = 10^{-2}$)")
    ax1.plot(tc_1e4_L, tc_1e4_g, color="#16a085", linewidth=1.8, marker="D", markersize=4.5,
             label=r"Two-corner $w_\varepsilon$ ($\varepsilon = 10^{-4}$)")

    # Overlay local 1D Ising weight (L=1,2,3)
    ising_L, ising_g = [], []
    for row in data["theorem3_sharpness"]["comparison_rows"]:
        if row["local_ising_gamma"] != "N/A_dim16":
            ising_L.append(row["L"])
            ising_g.append(float(row["local_ising_gamma"]))
    ax1.plot(ising_L, ising_g, color="#8e44ad", linewidth=1.8, linestyle="-.", marker="v", markersize=5.5,
             label=r"Local 1D Ising $w_\gamma$ ($e^{2\gamma}=3$)")

    ax1.set_yscale("log")
    ax1.set_xticks([1, 2, 3, 4, 5, 6])
    ax1.set_xlim(0.85, 6.15)
    ax1.set_ylim(1.5e-3, 1.15)
    ax1.set_xlabel(r"Hypercube dimension $L$")
    ax1.set_ylabel(r"Relative spectral gap $\delta(A_{w,\beta,L}) = 1 - |\lambda_2|/\lambda_1$")
    ax1.set_title(r"(a) Exact Infimum vs. Weight Classes ($e^{2\beta} = 3$)")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.93, fontsize=7.2)

    # Panel (b): Exact Finite-eps Two-Sided Sandwich Convergence at L = 3 (Ferro vs Antiferro)
    eps_vals = np.logspace(-5, -0.3, 250)
    L_fix = 3
    inf3 = 2.0 / (3.0 ** L_fix + 1.0)  # 1/14
    A_c = 3.0 ** L_fix + 1.0 ** L_fix  # 28
    B_s = 3.0 ** L_fix - 1.0 ** L_fix  # 26
    E_c = eps_vals * (4.0 ** L_fix)    # 64 * eps
    exact_ub = 1.0 - B_s / (A_c + E_c)
    simple_ub = inf3 + E_c / (A_c + E_c)

    ax2.fill_between(eps_vals, inf3, exact_ub, color="#16a085", alpha=0.14, label=r"Theorem 3 exact sandwich band")
    ax2.axhline(inf3, color="#c0392b", linewidth=2.0, linestyle="--", label=r"Birkhoff infimum $1/14 \approx 0.07143$")
    ax2.plot(eps_vals, exact_ub, color="#16a085", linewidth=2.0, label=r"Exact finite-$\varepsilon$ UB $1 - \frac{S_0}{C_0+E_0}$")
    ax2.plot(eps_vals, simple_ub, color="#7f8c8d", linewidth=1.4, linestyle=":", label=r"Simplified UB $\frac{2}{3^L+1} + \frac{E_0}{C_0+E_0}$")

    # Overlay exact verified rational points for L=3 (ferro & antiferro)
    for reg, col, mk, lbl in [
        ("ferro_c3", "#1f77b4", "o", r"Exact $\delta$ ($\beta > 0$, ferro)"),
        ("antiferro_c1_3", "#e67e22", "x", r"Exact $\delta$ ($\beta < 0$, antiferro)"),
    ]:
        xs, ys = [], []
        for row in data["theorem3_sharpness"]["sandwich_rows"]:
            if row["regime"] == reg and row["L"] == L_fix:
                num, den = (int(p) for p in row["eps"].split("/"))
                xs.append(num / den)
                ys.append(float(row["exact_gap"]))
        ax2.scatter(xs, ys, color=col, marker=mk, s=42, zorder=6, label=lbl, linewidths=1.5)

    ax2.set_xscale("log")
    ax2.set_xlim(1e-5, 0.5)
    ax2.set_ylim(0.05, 0.65)
    ax2.set_xlabel(r"Interior source weight $\varepsilon > 0$ ($w_{\mathrm{corners}} = 1$)")
    ax2.set_ylabel(r"Relative spectral gap $\delta(A_{w_\varepsilon, \beta, 3})$")
    ax2.set_title(r"(b) Finite-$\varepsilon$ Two-Corner Sandwich ($L=3$, $e^{2|\beta|}=3$)")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.93, fontsize=7.2)

    fig.savefig(out_dir / "fig1_birkhoff_infimum_and_sandwich.pdf")
    fig.savefig(out_dir / "fig1_birkhoff_infimum_and_sandwich.png")
    plt.close(fig)


def make_fig2(data: dict, out_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1))
    plt.subplots_adjust(wspace=0.28)

    # Panel (a): Exact L = 1 Range [1 - tanh|beta|, 1) and Unique Uniform Attainment (Ferro vs Antiferro)
    ratios = np.logspace(-2, 2, 400)  # w0 / w1
    for e2b, col, lbl in [
        (2.0, "#1f77b4", r"$\beta > 0,\ e^{2\beta} = 2$ (inf $= 2/3$)"),
        (3.0, "#2ca02c", r"$\beta > 0,\ e^{2\beta} = 3$ (inf $= 1/2$)"),
        (5.0, "#d97706", r"$\beta > 0,\ e^{2\beta} = 5$ (inf $= 1/3$)"),
    ]:
        a = math.sqrt(e2b)
        b = 1.0 / a
        tr = (ratios + 1.0) * a
        disc = ((ratios - 1.0) ** 2) * (a ** 2) + 4.0 * ratios * (b ** 2)
        s = np.sqrt(disc) / tr
        gap = 2.0 * s / (1.0 + s)
        ax1.plot(ratios, gap, color=col, linewidth=2.0, label=lbl)
        ax1.scatter([1.0], [2.0 / (e2b + 1.0)], color=col, s=36, zorder=6, edgecolors="white", linewidths=0.6)

    # Also overlay antiferro beta < 0 at e^{2|beta|} = 3 (a = 1/sqrt(3), b = sqrt(3))
    a_af, b_af = 1.0 / math.sqrt(3.0), math.sqrt(3.0)
    tr_af = (ratios + 1.0) * a_af
    disc_af = ((ratios - 1.0) ** 2) * (a_af ** 2) + 4.0 * ratios * (b_af ** 2)
    s_af = np.sqrt(disc_af) / tr_af  # > 1 since det < 0
    gap_af = 1.0 - (s_af - 1.0) / (s_af + 1.0)  # = 2 / (s_af + 1)
    ax1.plot(ratios, gap_af, color="#2ca02c", linewidth=1.8, linestyle="--",
             label=r"$\beta < 0,\ e^{2|\beta|} = 3$ (asymmetric split)")

    ax1.axvline(1.0, color="#7f8c8d", linestyle=":", linewidth=1.1)
    ax1.annotate(r"Unique attainment" + "\n" + r"at $w_0 = w_1$", xy=(1.0, 0.5), xytext=(0.015, 0.42),
                 fontsize=7.5, bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#cccccc", alpha=0.92),
                 arrowprops=dict(arrowstyle="->", color="#444444", lw=0.9))
    ax1.set_xscale("log")
    ax1.set_xlim(1e-2, 1e2)
    ax1.set_ylim(0.10, 1.05)
    ax1.set_xlabel(r"Source-weight ratio $w_0 / w_1$ ($L = 1$)")
    ax1.set_ylabel(r"Relative spectral gap $\delta(A_{w,\beta,1})$")
    ax1.set_title(r"(a) Exact $L=1$ Attainment vs. Skew Concentration")
    ax1.legend(loc="lower center", ncol=2, frameon=True, framealpha=0.95, fontsize=6.4, columnspacing=0.8)

    # Panel (b): Universal Sylvester Inertia Dichotomy (L = 1, 2, 3, 4)
    Ls = np.array([1, 2, 3, 4])
    x = np.arange(len(Ls))
    w = 0.25
    tot = 2 ** Ls
    half = 2 ** (Ls - 1)
    zeros = tot - 1

    ax2.bar(x - w, tot, width=w, color="#1f77b4", label=r"$\beta > 0$: $(2^L,\, 0,\, 0)$ all positive")
    ax2.bar(x, half, width=w, color="#2ca02c", label=r"$\beta < 0$: $+2^{L-1}$ positive modes")
    ax2.bar(x, -half, width=w, color="#c0392b", label=r"$\beta < 0$: $-2^{L-1}$ negative modes")
    ax2.bar(x + w, np.ones_like(Ls), width=w, color="#7f8c8d", label=r"$\beta = 0$: rank-$1$ ($+1$, $2^L-1$ zeros)")

    for i, L in enumerate(Ls):
        ax2.text(x[i] - w, tot[i] + 0.4, f"+{tot[i]}", ha="center", va="bottom", fontsize=7.5, color="#1f77b4")
        ax2.text(x[i], half[i] + 0.4, f"+{half[i]}", ha="center", va="bottom", fontsize=7.5, color="#1e8449")
        ax2.text(x[i], -half[i] - 0.5, f"-{half[i]}", ha="center", va="top", fontsize=7.5, color="#922b21")
        ax2.text(x[i] + w, 1.35, f"1\n({zeros[i]}z)", ha="center", va="bottom", fontsize=6.8, color="#555555")

    ax2.axhline(0.0, color="#222222", linewidth=0.9)
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"L = {L}\n(dim {2**L})" for L in Ls])
    ax2.set_ylim(-10.5, 19.0)
    ax2.set_xlabel(r"Hypercube dimension $L$ (valid for EVERY $w > 0$)")
    ax2.set_ylabel("Signed eigenvalue count (inertia)")
    ax2.set_title(r"(b) Exact Sylvester Inertia Dichotomy Across $\beta \gtreqless 0$")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.93, fontsize=7.1)

    fig.savefig(out_dir / "fig2_L1_attainment_and_sylvester_inertia.pdf")
    fig.savefig(out_dir / "fig2_L1_attainment_and_sylvester_inertia.png")
    plt.close(fig)


def main() -> int:
    configure_style()
    root = Path(__file__).resolve().parent.parent
    data = json.loads((root / "results" / "hypercube_v3_verification.json").read_text(encoding="utf-8"))
    out_dir = root / "paper" / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(data, out_dir)
    make_fig2(data, out_dir)
    print(f"T12_FIGURES_GENERATED={out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
