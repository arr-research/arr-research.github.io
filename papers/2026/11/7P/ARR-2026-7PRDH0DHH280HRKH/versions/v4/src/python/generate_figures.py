#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF + 300-DPI PNG figures for
AIRR Record ARR-2026-7PRDH0DHH280HRKH v4 (Ising / Potts / 2-Leg Ladder).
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
        "legend.fontsize": 8.0,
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
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))
    plt.subplots_adjust(wspace=0.28)

    # Panel (a): Antiferromagnetic Potts mass-gap floor (beta < 0)
    betas = np.linspace(-4.0, -0.06, 400)
    exp_b = np.exp(betas)
    palette = {
        2: ("#c0392b", "q = 2 (Ising, collapses to 0)"),
        3: ("#1f77b4", "q = 3 (floor ln 2 = 0.693)"),
        4: ("#2ca02c", "q = 4 (floor ln 3 = 1.099)"),
        5: ("#9467bd", "q = 5 (floor ln 4 = 1.386)"),
        6: ("#d97706", "q = 6 (floor ln 5 = 1.609)"),
    }
    ax1.axhspan(math.log(2.0), 4.0, color="#1f77b4", alpha=0.07, zorder=0)
    ax1.axhline(math.log(2.0), color="#1f77b4", linestyle=":", linewidth=1.2, alpha=0.85)

    for q, (col, lbl) in palette.items():
        gap = np.log((exp_b + (q - 1.0)) / (1.0 - exp_b))
        lw = 2.2 if q in (2, 3) else 1.7
        ls = "--" if q == 2 else "-"
        ax1.plot(betas, gap, color=col, linewidth=lw, linestyle=ls, label=lbl)
        if q >= 3:
            ax1.axhline(math.log(q - 1.0), color=col, linestyle=":", linewidth=0.9, alpha=0.55)

    # Overlay exact rational verified markers from JSON
    for row in data["theorem3_potts"]["floor_rows"]:
        q = row["q"]
        if q not in palette:
            continue
        num, den = (int(p) for p in row["exp_beta"].split("/"))
        b_val = math.log(num / den)
        if -4.0 <= b_val <= -0.06:
            g_val = 0.5 * (float(row["mass_gap_lo"]) + float(row["mass_gap_hi"]))
            if g_val <= 3.85:
                ax1.scatter([b_val], [g_val], color=palette[q][0], s=18, zorder=5, edgecolors="white", linewidths=0.4)

    ax1.annotate(r"Universal $q \geq 3$ floor: $m_q(\beta) > \ln 2$",
                 xy=(-2.95, math.log(2.0)), xytext=(-3.88, 0.43),
                 fontsize=7.8, color="#154c79", weight="bold",
                 arrowprops=dict(arrowstyle="->", color="#154c79", lw=0.9))
    ax1.text(-3.88, 0.14, r"$q=2$: $m_2(\beta) \to 0$", fontsize=8.0, color="#922b21", weight="bold")
    ax1.set_xlim(-4.0, 0.0)
    ax1.set_ylim(0.0, 3.85)
    ax1.set_xlabel(r"Antiferromagnetic coupling $\beta < 0$")
    ax1.set_ylabel(r"Spectral mass gap $m_q(\beta) = \ln(\lambda_0 / |\lambda_1|)$")
    ax1.set_title(r"(a) Universal Potts Antiferromagnetic Mass-Gap Floor")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    # Panel (b): Multi-time Osterwalder-Seiler GNS Quotient Decomposition (T = 0..4)
    Ts = np.array([0, 1, 2, 3, 4])
    dims = 2 ** (Ts + 1)
    ranks = np.full_like(Ts, 2)
    nulls = dims - 2
    x = np.arange(len(Ts))
    w = 0.27

    b1 = ax2.bar(x - w, dims, width=w, color="#34495e", label=r"$\dim \mathcal{A}_+^{(T)} = 2^{T+1}$")
    b2 = ax2.bar(x, nulls, width=w, color="#e67e22", label=r"OS nullspace $\dim \mathcal{N}_T = 2^{T+1}-2$")
    b3 = ax2.bar(x + w, ranks, width=w, color="#16a085", label=r"GNS quotient $\dim(\mathcal{A}_+^{(T)}/\mathcal{N}_T) = 2$")

    for bars in (b1, b2, b3):
        for rect in bars:
            h = rect.get_height()
            if h > 0:
                ax2.text(rect.get_x() + rect.get_width() / 2.0, h + 0.6, f"{int(h)}",
                         ha="center", va="bottom", fontsize=7.5)
            else:
                ax2.text(rect.get_x() + rect.get_width() / 2.0, 0.5, "0",
                         ha="center", va="bottom", fontsize=7.5, color="#7f8c8d")

    ax2.set_xticks(x)
    ax2.set_xticklabels([f"T = {t}\n(audited)" if t <= 3 else f"T = {t}\n(Thm. 2)" for t in Ts])
    ax2.set_ylim(0, 37)
    ax2.set_xlabel(r"Positive-time horizon $T$ (time slices $0, 1, \dots, T$)")
    ax2.set_ylabel("Vector-space dimension")
    ax2.set_title(r"(b) Multi-Time OS Reflection Positivity & GNS Rank-2 Collapse")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    fig.savefig(out_dir / "fig1_potts_and_os_gns.pdf")
    fig.savefig(out_dir / "fig1_potts_and_os_gns.png")
    plt.close(fig)


def make_fig2(data: dict, out_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))
    plt.subplots_adjust(wspace=0.28)

    # Panel (a): 2-leg Ising ladder 4-eigenvalue interlacing vs K_perp (fixed x = e^{2*K_par} = 2)
    x_fix = 2.0  # K_par = 0.5 * ln(2) ~ 0.3466
    k_perps = np.linspace(-1.1, 1.1, 400)
    y_vals = np.exp(2.0 * k_perps)
    sqrt_y = np.exp(k_perps)
    # Unscaled eigenvalues (dividing scaled matrix by x * sqrt(y))
    scale = x_fix * sqrt_y
    d1 = y_vals * (x_fix ** 2 + 1.0)
    d2 = np.full_like(y_vals, x_fix ** 2 + 1.0)
    disc = np.sqrt((d1 - d2) ** 2 + 16.0 * (x_fix ** 2) * y_vals)
    lam_ep = 0.5 * (d1 + d2 + disc) / scale
    lam_em = 0.5 * (d1 + d2 - disc) / scale
    mu1 = (y_vals * (x_fix ** 2 - 1.0)) / scale
    mu2 = (x_fix ** 2 - 1.0) / scale

    ax1.plot(k_perps, lam_ep, color="#1f77b4", linewidth=2.2, label=r"$\lambda_{\mathrm{even},+}$ (vacuum)")
    ax1.plot(k_perps, mu1, color="#d62728", linewidth=1.8, linestyle="--", label=r"$\mu_{\mathrm{odd},1}$ (aligned odd)")
    ax1.plot(k_perps, mu2, color="#e67e22", linewidth=1.8, linestyle="-.", label=r"$\mu_{\mathrm{odd},2}$ (anti-aligned odd)")
    ax1.plot(k_perps, lam_em, color="#2ca02c", linewidth=2.0, label=r"$\lambda_{\mathrm{even},-}$ (even excited)")

    ax1.axvline(0.0, color="#7f8c8d", linestyle=":", linewidth=1.0)
    ax1.annotate(r"Exact $K_\perp \leftrightarrow -K_\perp$ swap", xy=(0.0, (x_fix**2 - 1.0) / x_fix),
                 xytext=(-0.82, 0.72), fontsize=7.8,
                 bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.85),
                 arrowprops=dict(arrowstyle="->", color="#444444", lw=0.9))
    ax1.set_yscale("log")
    ax1.set_xlim(-1.1, 1.1)
    ax1.set_ylim(0.18, 30.0)
    ax1.set_xlabel(r"Rung coupling $K_\perp$ (ferro $>0$, antiferro $<0$)")
    ax1.set_ylabel(r"Unscaled transfer eigenvalues (log scale)")
    ax1.set_title(r"(a) Exact 4-Eigenvalue Interlacing ($x = e^{2K_\parallel} = 2$)")
    ax1.legend(loc="upper center", ncol=2, frameon=True, framealpha=0.92, fontsize=7.4)

    # Panel (b): Universal Mass-Gap Sandwich & Strict Monotonicity in y = e^{2*K_perp}
    k_pars = np.linspace(0.10, 0.90, 400)
    xs = np.exp(2.0 * k_pars)
    upper_env = -np.log(np.tanh(k_pars))
    lower_env = -np.log(np.tanh(2.0 * k_pars))

    ax2.fill_between(k_pars, lower_env, upper_env, color="#3498db", alpha=0.11, label=r"Universal sandwich band")
    ax2.plot(k_pars, upper_env, color="#1f77b4", linewidth=2.1, label=r"$y=1$ ($K_\perp=0$): $-\ln\tanh(K_\parallel)$")

    for y_val, col, lbl in [
        (2.0, "#16a085", r"$y = e^{2K_\perp} = 2$"),
        (3.0, "#e67e22", r"$y = e^{2K_\perp} = 3$"),
        (10.0, "#9b59b6", r"$y = e^{2K_\perp} = 10$"),
    ]:
        d1_c = y_val * (xs ** 2 + 1.0)
        d2_c = xs ** 2 + 1.0
        mu1_c = y_val * (xs ** 2 - 1.0)
        lam_ep_c = 0.5 * (d1_c + d2_c + np.sqrt((d1_c - d2_c) ** 2 + 16.0 * (xs ** 2) * y_val))
        gap_c = np.log(lam_ep_c / mu1_c)
        ax2.plot(k_pars, gap_c, color=col, linewidth=1.6, label=lbl)

    ax2.plot(k_pars, lower_env, color="#c0392b", linewidth=2.1, linestyle="--",
             label=r"$y \to \infty$ (dimer): $-\ln\tanh(2K_\parallel)$")

    # Overlay exact rational verified markers from JSON
    y_colors = {"1": "#1f77b4", "2": "#16a085", "3": "#e67e22", "10": "#9b59b6"}
    for row in data["theorem4_ladder"]["grid_rows"]:
        if row["y"] not in y_colors:
            continue
        x_parts = row["x"].split("/")
        x_f = int(x_parts[0]) / (int(x_parts[1]) if len(x_parts) > 1 else 1)
        kp = 0.5 * math.log(x_f)
        if 0.10 <= kp <= 0.90:
            gm = 0.5 * (float(row["mass_gap_lo"]) + float(row["mass_gap_hi"]))
            if gm <= 2.6:
                ax2.scatter([kp], [gm], color=y_colors[row["y"]], s=18, zorder=5, edgecolors="white", linewidths=0.4)

    ax2.set_xlim(0.10, 0.90)
    ax2.set_ylim(0.0, 2.55)
    ax2.set_xlabel(r"Longitudinal coupling $K_\parallel > 0$")
    ax2.set_ylabel(r"Ladder mass gap $m_{\mathrm{ladder}}(K_\parallel, K_\perp)$")
    ax2.set_title(r"(b) Exact Mass-Gap Sandwich & Monotonicity in $|K_\perp|$")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.3)

    fig.savefig(out_dir / "fig2_ladder_interlacing_and_sandwich.pdf")
    fig.savefig(out_dir / "fig2_ladder_interlacing_and_sandwich.png")
    plt.close(fig)


def main() -> int:
    configure_style()
    root = Path(__file__).resolve().parent.parent
    data = json.loads((root / "results" / "ising_v4_verification.json").read_text(encoding="utf-8"))
    out_dir = root / "paper" / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(data, out_dir)
    make_fig2(data, out_dir)
    print(f"FIGURES_GENERATED={out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
