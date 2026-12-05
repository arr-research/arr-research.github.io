#!/usr/bin/env python3
"""
Generate publication-grade vector (PDF) + PNG figures for
AIRR Record ARR-2026-3AJ7W5BS3N9VR8KM (v3).
"""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import iv

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def set_pub_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.size": 9.5,
            "axes.titlesize": 10.0,
            "axes.labelsize": 9.5,
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
            "legend.fontsize": 7.8,
            "axes.linewidth": 0.8,
            "lines.linewidth": 1.6,
            "figure.dpi": 200,
        }
    )


def u_amos(nu: float, x: np.ndarray) -> np.ndarray:
    a = nu + 0.5
    return x / (a + np.sqrt(a * a + x * x))


def l_amos(nu: float, x: np.ndarray) -> np.ndarray:
    a = nu + 1.0
    return x / (a + np.sqrt(a * a + x * x))


def u_opt(nu: float, x: np.ndarray) -> np.ndarray:
    a = nu + 0.5
    return x / (a + np.sqrt(a * (nu + 1.5) + x * x))


def l_opt(nu: float, x: np.ndarray) -> np.ndarray:
    a = nu + 0.5
    b = nu + 1.5
    return x / (a + np.sqrt(b * b + x * x))


def l1_cf(nu: float, x: np.ndarray) -> np.ndarray:
    return x / (2.0 * (nu + 1.0) + x * u_opt(nu + 1.0, x))


def make_fig1() -> None:
    """Fig 1: (a) Six-point Riccati barrier hierarchy at non-integer order nu=1/2;
              (b) Enclosure tightening factor (U_Amos - L_Amos)/(U_opt - L^(1)) across real orders."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85))
    fig.subplots_adjust(wspace=0.28, bottom=0.15, top=0.88, left=0.08, right=0.98)

    # Panel (a): Error relative to exact rho_{1/2}(x) = coth(x) - 1/x
    x = np.linspace(0.15, 10.0, 260)
    rho = 1.0 / np.tanh(x) - 1.0 / x
    ax1.semilogy(x, u_amos(0.5, x) - rho, color="#7f8c8d", linestyle="--", label=r"Classical Amos upper $U_{1/2}^{\mathrm{Amos}} - \rho_{1/2}$")
    ax1.semilogy(x, rho - l_amos(0.5, x), color="#95a5a6", linestyle=":", label=r"Classical Amos lower $\rho_{1/2} - L_{1/2}^{\mathrm{Amos}}$")
    ax1.semilogy(x, u_opt(0.5, x) - rho, color="#1b4f72", label=r"Extremal upper $U_{1/2}^{\mathrm{opt}} - \rho_{1/2}$")
    ax1.semilogy(x, rho - l_opt(0.5, x), color="#d35400", linestyle="-.", label=r"Extremal lower $\rho_{1/2} - L_{1/2}^{\mathrm{opt}}$")
    ax1.semilogy(x, rho - l1_cf(0.5, x), color="#1f8a70", label=r"1-step CF lift $\rho_{1/2} - L_{1/2}^{(1)}$")
    ax1.set_xlabel(r"Argument $x$")
    ax1.set_ylabel(r"Absolute barrier error $|\,\cdot\, - \rho_{1/2}(x)|$")
    ax1.set_title(r"(a) Barrier Errors at Non-Integer Order $\nu = 1/2$ (Theorems 1–3)")
    ax1.set_xlim(0.15, 10.0)
    ax1.grid(True, which="both", alpha=0.25, linestyle="--")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.93, fontsize=7.2)

    # Panel (b): Tightening factor vs classical Amos across orders nu = 0, 1/2, 1, 5/2
    x2 = np.linspace(0.1, 20.0, 300)
    styles = [(0.0, "#1b4f72", "-"), (0.5, "#1f8a70", "--"), (1.0, "#d35400", "-."), (2.5, "#7d3c98", ":")]
    for nu, col, ls in styles:
        w_old = u_amos(nu, x2) - l_amos(nu, x2)
        w_new = u_opt(nu, x2) - l1_cf(nu, x2)
        lbl = rf"$\nu = {nu:g}$" if nu == int(nu) else rf"$\nu = {int(2*nu)}/2$"
        ax2.semilogy(x2, w_old / w_new, color=col, linestyle=ls, label=lbl)
    ax2.set_xlabel(r"Argument $x$")
    ax2.set_ylabel(r"Width tightening factor $(U^{\mathrm{Amos}} - L^{\mathrm{Amos}}) / (U^{\mathrm{opt}} - L^{(1)})$")
    ax2.set_title(r"(b) Uniform Enclosure Tightening vs. Classical Amos")
    ax2.set_xlim(0.1, 20.0)
    ax2.grid(True, which="both", alpha=0.25, linestyle="--")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.93, ncol=2)

    fig.savefig(FIG_DIR / "fig1_riccati_hierarchy_and_tightening.pdf")
    fig.savefig(FIG_DIR / "fig1_riccati_hierarchy_and_tightening.png", dpi=220)
    plt.close(fig)


def make_fig2() -> None:
    """Fig 2: (a) Super-exponential Gauss CF contraction vs depth k=0..8;
              (b) Certified two-sided Turán–Baricz deficit enclosure across real orders."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85))
    fig.subplots_adjust(wspace=0.28, bottom=0.15, top=0.88, left=0.08, right=0.98)

    # Panel (a): CF enclosure width vs depth k = 0..8 at nu = 1/2 for x = 1, 4, 8 (exact Fraction arithmetic avoids float64 cancellation!)
    from fractions import Fraction
    ks = np.arange(0, 9)
    nu0 = Fraction(1, 2)
    for xv_int, col, mk in [(1, "#1b4f72", "o"), (4, "#1f8a70", "s"), (8, "#c0392b", "^")]:
        xv = Fraction(xv_int)
        widths = []
        bounds = []
        for k in ks:
            vk = nu0 + int(k)
            a_k = vk + Fraction(1, 2)
            b_lo = vk + Fraction(3, 2)
            b2_hi = a_k * b_lo
            # Exact high-precision sqrt via integer isqrt (10^25 scale)
            sc = 10 ** 25
            s_lo = Fraction(math.isqrt(int((b_lo * b_lo + xv * xv) * sc * sc)), sc)
            s_hi = Fraction(math.isqrt(int((b2_hi + xv * xv) * sc * sc)), sc)
            a_f = xv / (a_k + s_lo)
            b_f = xv / (a_k + s_hi)
            w_init = float(b_f - a_f)
            for j in range(int(k) - 1, -1, -1):
                vj = nu0 + j
                a_new = xv / (2 * (vj + 1) + xv * b_f)
                b_new = xv / (2 * (vj + 1) + xv * a_f)
                a_f, b_f = a_new, b_new
            widths.append(float(b_f - a_f))
            prod_k = 1.0
            for j in range(int(k)):
                prod_k *= (float(xv_int) ** 2) / ((2.0 * (0.5 + j) + 2.0) ** 2 + float(xv_int) ** 2)
            bounds.append(prod_k * w_init)
        ax1.semilogy(ks, widths, color=col, marker=mk, markersize=4.5, label=rf"$x = {xv_int}$ (actual width)")
        ax1.semilogy(ks, bounds, color=col, linestyle="--", alpha=0.55, linewidth=1.1, label=rf"$x = {xv_int}$ (Thm 3 bound)")
    ax1.set_xlabel(r"Gauss continued-fraction depth $k$")
    ax1.set_ylabel(r"Enclosure width $|U_k - L_k|$")
    ax1.set_title(r"(a) Super-Exponential CF Contraction at $\nu = 1/2$ (Theorem 3)")
    ax1.set_xticks(ks)
    ax1.grid(True, which="both", alpha=0.25, linestyle="--")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=6.9, ncol=2)

    # Panel (b): Turán–Baricz deficit T_nu(x) = 1 - I_{nu-1}I_{nu+1}/I_nu^2 with certified upper/lower bands
    x = np.linspace(0.25, 10.0, 240)
    for nu, col, lbl in [(0.5, "#1b4f72", r"$\nu = 1/2$"), (1.0, "#1f8a70", r"$\nu = 1$"), (2.5, "#c0392b", r"$\nu = 5/2$")]:
        rho = iv(nu + 1.0, x) / iv(nu, x)
        t_true = 1.0 - (2.0 * nu / x) * rho - rho * rho
        l1 = l1_cf(nu, x)
        uo = u_opt(nu, x)
        t_lb = np.maximum(l1 / x, 1.0 - (2.0 * nu / x) * uo - uo * uo)
        t_ub = 1.0 - (2.0 * nu / x) * l1 - l1 * l1
        ax2.plot(x, t_true, color=col, label=lbl + r" (exact $T_\nu$)")
        ax2.fill_between(x, t_lb, t_ub, color=col, alpha=0.18)
    ax2.set_xlabel(r"Argument $x$")
    ax2.set_ylabel(r"Turán–Baricz deficit $T_\nu(x) = 1 - I_{\nu-1}I_{\nu+1}/I_\nu^2$")
    ax2.set_title(r"(b) Real-Order Turán–Baricz Enclosures (Theorem 4)")
    ax2.set_xlim(0.25, 10.0)
    ax2.set_ylim(0.0, 0.72)
    ax2.grid(True, alpha=0.25, linestyle="--")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.93)

    fig.savefig(FIG_DIR / "fig2_cf_contraction_and_turan_enclosure.pdf")
    fig.savefig(FIG_DIR / "fig2_cf_contraction_and_turan_enclosure.png", dpi=220)
    plt.close(fig)


def main() -> int:
    set_pub_style()
    make_fig1()
    make_fig2()
    print("T15_FIGURES_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
