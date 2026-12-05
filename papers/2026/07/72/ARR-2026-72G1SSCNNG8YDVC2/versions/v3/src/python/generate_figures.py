#!/usr/bin/env python3
"""
Generate publication-grade vector (PDF) + PNG figures for
AIRR Record ARR-2026-72G1SSCNNG8YDVC2 (v3).

Note: Figures are purely visual illustrations of exact verified results;
all mathematical proofs and numerical certifications are carried out
independently by Lean 4.36.0 and the zero-float stdlib verifier
scripts/verify_bessel_turan_v3.py.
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
            "legend.fontsize": 8.0,
            "axes.linewidth": 0.8,
            "lines.linewidth": 1.6,
            "figure.dpi": 200,
        }
    )


def compute_AB_float(beta: float, N: int = 35):
    I = np.array([iv(k, beta) for k in range(N + 3)], dtype=np.float64)
    r = I[1:] / I[1]  # r[0]=1, r[j]=I_{j+1}/I_1
    r2 = r * r
    A = np.zeros(N + 1)
    B = np.zeros(N + 1)
    for k in range(1, N + 1):
        B[k] = k * (r2[k - 1] ** 2)
        if k == 1:
            A[k] = 2.0 * r2[0] * r2[1]
        else:
            A[k] = (k - 1) * r2[k - 2] * r2[k - 1] + (k + 1) * r2[k - 1] * r2[k]
    return A, B, I


def make_fig1() -> None:
    """Fig 1: (a) Weighted Turan unit-step increments phi_{m+1} - phi_m > 0 vs beta;
              (b) Global Tent-Chebyshev dominance ratio R(beta) < 1 on (0, 3]."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85))
    fig.subplots_adjust(wspace=0.28, bottom=0.15, top=0.88, left=0.08, right=0.98)

    # Panel (a): phi_{m+1}(beta) - phi_m(beta) for m=1,2,3,4
    betas_a = np.linspace(0.3, 8.0, 200)
    colors = ["#1b4f72", "#1f8a70", "#d35400", "#7d3c98"]
    for idx, m in enumerate([1, 2, 3, 4]):
        steps = []
        for b in betas_a:
            A, B, _ = compute_AB_float(b, N=12)
            steps.append(A[m + 1] / B[m + 1] - A[m] / B[m])
        ax1.semilogy(betas_a, steps, color=colors[idx], label=rf"$m = {m}$ ($\varphi_{{{m+1}}} - \varphi_{{{m}}}$)")
    ax1.set_xlabel(r"Inverse temperature $\beta$")
    ax1.set_ylabel(r"Weighted Turán step $\varphi_{m+1}(\beta) - \varphi_m(\beta)$")
    ax1.set_title(r"(a) Strict Unit-Step Monotonicity $\varphi_{m+1} > \varphi_m$ (Theorem 1)")
    ax1.grid(True, which="both", alpha=0.25, linestyle="--")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)
    ax1.set_xlim(0.3, 8.0)

    # Panel (b): Global Tent-Chebyshev ratio R_elem(beta) vs R_exact(beta)
    betas_elem = np.linspace(0.15, 2.38, 120)
    R_elem = []
    for b in betas_elem:
        hb = b / 2.0
        denom = 1.0 - (b ** 4) / 64.0
        num = 0.0
        for m in range(1, 13):
            for n in range(m + 1, 13):
                if (m, n) == (1, 2):
                    continue
                w = m * n * (n * n - m * m) / 6.0
                if m == 1:
                    r_n2_r1 = 2.0 * (hb ** (n - 3)) / math.factorial(n - 1)
                    r_n1 = (hb ** (n - 1)) / math.factorial(n)
                    r_n1_r1 = 2.0 * (hb ** (n - 2)) / math.factorial(n)
                    r_n = (hb ** n) / math.factorial(n + 1)
                    c_ub = (n - 1) * (r_n2_r1 ** 2) * (r_n1 ** 2) + (n + 1) * (r_n1_r1 ** 2) * (r_n ** 2)
                else:
                    r_m1_r1 = 2.0 * (hb ** (m - 2)) / math.factorial(m)
                    r_m1 = (hb ** (m - 1)) / math.factorial(m)
                    bm_r12 = m * (r_m1_r1 ** 2) * (r_m1 ** 2)
                    r_n2 = (hb ** (n - 2)) / math.factorial(n - 1)
                    r_n1 = (hb ** (n - 1)) / math.factorial(n)
                    r_n = (hb ** n) / math.factorial(n + 1)
                    an_ub = (n - 1) * (r_n2 ** 2) * (r_n1 ** 2) + (n + 1) * (r_n1 ** 2) * (r_n ** 2)
                    c_ub = an_ub * bm_r12
                num += w * c_ub
        R_elem.append(num / denom)

    betas_ex = np.linspace(0.15, 3.25, 160)
    R_exact = []
    for b in betas_ex:
        A, B, _ = compute_AB_float(b, N=16)
        c12 = A[2] * B[1] - A[1] * B[2]
        num = 0.0
        for m in range(1, 17):
            for n in range(m + 1, 17):
                if (m, n) == (1, 2):
                    continue
                w = m * n * (n * n - m * m) / 6.0
                num += w * (A[n] * B[m] - A[m] * B[n])
        R_exact.append(num / c12)

    ax2.plot(betas_elem, R_elem, color="#c0392b", linestyle="--", label=r"Analytic elementary $\mathcal{R}_{\mathrm{elem}}(\beta)$")
    ax2.plot(betas_ex, R_exact, color="#1b4f72", label=r"Exact Bessel $\mathcal{R}_{\mathrm{exact}}(\beta)$")
    ax2.axhline(1.0, color="#2c3e50", linestyle=":", linewidth=1.2, label=r"Global threshold $\mathcal{R} = 1$")
    ax2.axvspan(0.0, 2.2, color="#d4efdf", alpha=0.45, label=r"Analytic continuum $\beta \in (0, 2.2]$")
    ax2.scatter([2.0, 3.0], [0.3567, 0.6823], color=["#c0392b", "#1b4f72"], zorder=5, s=26)
    ax2.annotate(r"$\beta=2: 0.357$", xy=(2.0, 0.357), xytext=(1.15, 0.50),
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.8), fontsize=8.0, color="#c0392b")
    ax2.annotate(r"$\beta=3: 0.682$", xy=(3.0, 0.682), xytext=(2.46, 0.87),
                 arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.8), fontsize=8.0, color="#1b4f72")
    ax2.set_xlabel(r"Inverse temperature $\beta$")
    ax2.set_ylabel(r"Tent–Chebyshev dominance ratio $\mathcal{R}(\beta)$")
    ax2.set_title(r"(b) Global $W(t) < 0$ Dominance Envelope (Theorem 3)")
    ax2.set_xlim(0.15, 3.25)
    ax2.set_ylim(0.0, 1.30)
    ax2.grid(True, alpha=0.25, linestyle="--")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.6)

    fig.savefig(FIG_DIR / "fig1_turan_and_global_dominance.pdf")
    fig.savefig(FIG_DIR / "fig1_turan_and_global_dominance.png", dpi=220)
    plt.close(fig)


def make_fig2() -> None:
    """Fig 2: (a) Strictly positive Bessel integrands for J_B and J_A (Theorem 4);
              (b) Certified negative Wronskian profile -W(t) / (4 sin^3 t) > 0 on (0, pi)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85))
    fig.subplots_adjust(wspace=0.28, bottom=0.15, top=0.88, left=0.08, right=0.98)

    # Panel (a): Normalized strictly positive integrands on theta in (0, pi) at beta=1, 3, 5
    theta = np.linspace(1e-4, np.pi - 1e-4, 400)
    s = np.sin(theta / 2.0)
    c = np.cos(theta / 2.0)
    for b, col, ls in [(1.0, "#1b4f72", "-"), (3.0, "#1f8a70", "--"), (5.0, "#c0392b", "-.")]:
        fA = (2.0 * b ** 3 / np.pi) * (s ** 2) * (c ** 3) * iv(2, 2.0 * b * s) * iv(1, 2.0 * b * c)
        fA_norm = fA / np.max(fA)
        ax1.plot(theta / np.pi, fA_norm, color=col, linestyle=ls, label=rf"$\beta = {b:.0f}$")
    ax1.fill_between(theta / np.pi, 0, fA_norm, color="#fadbd8", alpha=0.25)
    ax1.set_xlabel(r"Normalized angle $\theta / \pi$")
    ax1.set_ylabel(r"Normalized positive integrand $g_A(\theta;\beta) / \max_\theta g_A$")
    ax1.set_title(r"(a) Pointwise Positive Integrand for $-F_A'''(\pi)$ (Theorem 4)")
    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(0.0, 1.12)
    ax1.grid(True, alpha=0.25, linestyle="--")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92, title=r"$g_A(\theta;\beta) > 0$", title_fontsize=8.0)

    # Panel (b): -W(t) / (4 sin^3(t) * |c_{1,2}|) on (0, pi) for beta = 1, 2, 3, 5, 8
    t_grid = np.linspace(0.03, np.pi - 0.03, 300)
    sin3 = 4.0 * (np.sin(t_grid) ** 3)
    b_styles = [
        (1.0, "#1b4f72", "-"),
        (2.0, "#1f8a70", "--"),
        (3.0, "#d35400", "-."),
        (5.0, "#7d3c98", ":"),
        (8.0, "#c0392b", "-"),
    ]
    for b, col, ls in b_styles:
        N = 45
        A, B, _ = compute_AB_float(b, N=N)
        k = np.arange(1, N + 1)[:, None]
        S = np.sin(k * t_grid[None, :])
        C = np.cos(k * t_grid[None, :])
        FA = np.sum(A[1:, None] * S, axis=0)
        FAp = np.sum((k * A[1:, None]) * C, axis=0)
        FB = np.sum(B[1:, None] * S, axis=0)
        FBp = np.sum((k * B[1:, None]) * C, axis=0)
        W = 2.0 * (FAp * FB - FA * FBp)
        c12 = A[2] * B[1] - A[1] * B[2]
        y = (-W) / (sin3 * c12)
        ax2.semilogy(t_grid / np.pi, y, color=col, linestyle=ls, label=rf"$\beta = {b:.0f}$")
    ax2.set_xlabel(r"Normalized angle $t / \pi$")
    ax2.set_ylabel(r"Normalized $-W(t) / (4|c_{1,2}|\sin^3 t)$")
    ax2.set_title(r"(b) Positivity of $-W(t)/\sin^3 t$ Across $(0,\pi)$")
    ax2.set_xlim(0.0, 1.0)
    ax2.grid(True, which="both", alpha=0.25, linestyle="--")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.92, ncol=2)

    fig.savefig(FIG_DIR / "fig2_positive_integrals_and_wronskian.pdf")
    fig.savefig(FIG_DIR / "fig2_positive_integrals_and_wronskian.png", dpi=220)
    plt.close(fig)


def main() -> int:
    set_pub_style()
    make_fig1()
    make_fig2()
    print("FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
