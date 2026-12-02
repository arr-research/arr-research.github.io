#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality figures for Frontier F68 (ARR-2026-7N9AABBWQK954B6R).
"""
from __future__ import annotations

import math
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIG_DIR = pathlib.Path(__file__).resolve().parent.parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.2,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.2,
    "legend.fontsize": 7.6,
    "figure.dpi": 240,
    "savefig.dpi": 240,
    "savefig.bbox": "tight",
})


def fig1_hypercube_gaussian_barrier_vs_clifford_huang() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Exact iota_2^u(Q_d)/2^d vs Gaussian limit 2(1-Phi(1)) vs Clifford-Huang 0.25!
    ax = axes[0]
    ds = np.arange(3, 25)
    u_ratios = []
    for d in ds:
        ev = np.array([d - 2 * j for j in range(d + 1)], dtype=float)
        mu = np.array([math.comb(int(d), j) for j in range(d + 1)], dtype=float)
        best = float(1 << int(d))
        bs = [0.0]
        for x in ev:
            if abs(x) > 1e-12:
                b0 = (d - x * x) / x
                bs.extend([b0 - 1e-6, b0 + 1e-6])
        for b in bs:
            vals = ev * ev + b * ev - d
            best = min(best, float(np.sum(mu[vals >= -1e-9])), float(np.sum(mu[vals <= 1e-9])))
        u_ratios.append(best / float(1 << int(d)))
    gauss_lim = math.erfc(1.0 / math.sqrt(2.0))  # 2*(1 - Phi(1)) = 0.3173105
    ax.plot(ds, u_ratios, color="#2563eb", lw=2.0, marker="o", ms=4.0, label=r"Unsigned $\iota_2^{\mathrm{u}}(Q_d) / 2^d$")
    ax.axhline(gauss_lim, color="#1d4ed8", ls="--", lw=1.6, label=r"Exact Gaussian limit $2(1-\Phi(1)) \approx 0.3173$")
    ax.axhline(0.25, color="#dc2626", lw=2.2, label=r"Clifford--Huang signed $Q_{d-1}^H \times K_2$: $2^{d-2}/2^d = 0.25$")
    ax.scatter([8], [56 / 256], color="#7c3aed", s=65, marker="D", zorder=6,
               label=r"$Q_5 \times Q_3^H$ ($d=8$): $56/256 = 0.2188$")
    ax.set_xlabel(r"Hypercube Dimension $d$")
    ax.set_ylabel(r"Normalized Degree-$2$ Inertia Bound $\iota_2 / 2^d$")
    ax.set_ylim(0.18, 0.37)
    ax.set_title(r"(a) Breaking the Hypercube Gaussian Barrier (Theorem 1.2)", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="lower right", frameon=True, fontsize=7.2)

    # Panel (b): Optimization curve 1 - (Phi(t) - Phi(-1/t)) achieving unique minimum at t = 1
    ax2 = axes[1]
    ts = np.linspace(0.25, 3.2, 300)
    vals = [1.0 - (0.5 * (1.0 + math.erf(t / math.sqrt(2.0))) - 0.5 * (1.0 + math.erf(-1.0 / (t * math.sqrt(2.0))))) for t in ts]
    ax2.plot(ts, vals, color="#2563eb", lw=2.2, label=r"Gaussian tail $1 - (\Phi(t) - \Phi(-1/t))$")
    ax2.scatter([1.0], [gauss_lim], color="#dc2626", s=65, zorder=5, label=r"Unique global min at $t = 1$ ($b = 0$): $0.3173$")
    ax2.axhline(0.25, color="#dc2626", ls="--", lw=1.6, label=r"Clifford--Huang signed ceiling $0.2500$")
    ax2.set_xlabel(r"Normalized Positive Root $t = r_+ / \sqrt{d}$ of $x^2 + bx - d$")
    ax2.set_ylabel(r"Asymptotic Fraction $\lim_{d\to\infty} \iota_2 / 2^d$")
    ax2.set_ylim(0.22, 0.52)
    ax2.set_title(r"(b) Uniqueness of the Unsigned Minimum at $t = 1$", fontweight="bold", pad=8)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="upper right", frameon=True, fontsize=7.3)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_hypercube_gaussian_vs_clifford_huang.png")
    plt.close(fig)


def fig2_magnetic_Cn2_and_cross_polytope() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Magnetic C_n^2 spectrum function f_2(x) = 2(2cos x - 1)(cos x + 1)
    ax = axes[0]
    xs = np.linspace(-np.pi, np.pi, 400)
    ys = 2.0 * np.cos(xs) + 2.0 * np.cos(2.0 * xs)
    ax.plot(xs, ys, color="#1e293b", lw=2.0, label=r"$f_2(x) = 2\cos x + 2\cos 2x = 2(2\cos x - 1)(\cos x + 1)$")
    ax.axhline(0.0, color="#64748b", lw=1.1, ls="--")
    ax.axvspan(-np.pi / 3, np.pi / 3, color="#dbeafe", alpha=0.55, label=r"Positive arc $(-\pi/3, \pi/3)$ (measure $1/3$)")
    # Plot C_{12}^2 unsigned vs magnetic theta_12 = pi/3 + pi/72
    j12 = np.arange(12)
    xu = ((2 * np.pi * j12 / 12 + np.pi) % (2 * np.pi)) - np.pi
    yu = 2 * np.cos(xu) + 2 * np.cos(2 * xu)
    xm = ((2 * np.pi * j12 / 12 + np.pi / 3 + np.pi / 72 + np.pi) % (2 * np.pi)) - np.pi
    ym = 2 * np.cos(xm) + 2 * np.cos(2 * xm)
    ax.scatter(xu[yu >= -1e-9], yu[yu >= -1e-9], color="#dc2626", s=55, marker="x", zorder=5,
               label=r"Unsigned $C_{12}^2$: $6$ eigs $\geq 0$ (hits $\pm\pi/3, \pi$)")
    ax.scatter(xm[ym >= -1e-9], ym[ym >= -1e-9], color="#15803d", s=50, zorder=6,
               label=r"Magnetic $C_{12}^2$ ($\theta_{12}$): $4 = \alpha_2(C_{12})$ exact!")
    ax.set_xlabel(r"Fourier Angle $x \in [-\pi, \pi]$")
    ax.set_ylabel(r"Eigenvalue $f_2(x)$")
    ax.set_xlim(-np.pi - 0.15, np.pi + 0.15)
    ax.set_ylim(-2.6, 4.5)
    ax.set_title(r"(a) Exact Magnetic Tightness on $C_n^2$ (Theorem 1.1b)", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper right", frameon=True, fontsize=6.9)

    # Panel (b): Cross-polytope K_r[2] = (C_{2r})^{r-1}: unsigned r+1 vs Phi_R(H_r^trans) 2*floor((r+3)/4)
    ax2 = axes[1]
    rs = np.arange(3, 17)
    u_in = rs + 1
    r_in = 2 * ((rs + 3) // 4)
    ax2.plot(rs, u_in, color="#64748b", lw=2.0, ls="--", marker="s", ms=4.5, label=r"Unsigned $\mathrm{in}^{\mathrm{u}}(K_r[2]) = r + 1$")
    ax2.plot(rs, r_in, color="#7c3aed", lw=2.2, marker="o", ms=5.0, label=r"Real signed $\Phi_{\mathbb{R}}(H_r^{\mathrm{trans}})$: $2\lfloor(r+3)/4\rfloor$")
    ax2.axhline(2, color="#15803d", ls=":", lw=1.4, label=r"True independence number $\alpha(K_r[2]) = 2$")
    ax2.scatter([3, 4], [2, 2], color="#15803d", s=75, zorder=6, label=r"Exact tightness on $C_6^2$ ($r=3$) & $Q_3^2$ ($r=4$)")
    ax2.set_xlabel(r"Number of Parts $r$ in $K_r[2] = (C_{2r})^{r-1}$")
    ax2.set_ylabel(r"Inertia Upper Bound on $\alpha(K_r[2]) = 2$")
    ax2.set_ylim(0, 18.5)
    ax2.set_title(r"(b) Factor-of-$2$ Real Improvement on $K_r[2]$ (Theorem 1.3)", fontweight="bold", pad=8)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True, fontsize=7.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_magnetic_Cn2_and_cross_polytope.png")
    plt.close(fig)


def fig3_cotangent_spectrum_K4_2() -> None:
    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    r = 4
    ks = np.arange(r)
    phis = (4 * ks + 3) * np.pi / (4 * r)
    lams = -1.0 - 1.0 / np.tan(phis)
    x_curve = np.linspace(0.18, np.pi - 0.14, 400)
    y_curve = -1.0 - 1.0 / np.tan(x_curve)
    ax.plot(x_curve, y_curve, color="#2563eb", lw=2.0, label=r"Exact spectral curve $\lambda(\phi) = -1 - \cot\phi$")
    ax.axhline(0.0, color="#64748b", lw=1.2, ls="--")
    ax.axvspan(0.75 * np.pi, np.pi, color="#dcfce7", alpha=0.65, label=r"Non-negative arc $[3\pi/4, \pi)$ (measure $1/4$)")
    colors = ["#dc2626" if v < 0 else "#15803d" for v in lams]
    ax.scatter(phis, lams, c=colors, s=75, edgecolor="#111111", zorder=5,
               label=r"$Q_3^2 = K_4[2]$ eigenvalues (each mult $2$: $6$ neg, $2$ pos!)")
    for k, (ph, lm) in enumerate(zip(phis, lams)):
        ax.annotate(f"k={k}: {lm:.2f} (x2)", (ph, lm), textcoords="offset points", xytext=(-18, 9), fontsize=8.0)
    ax.set_xlabel(r"Phase Angle $\phi_k = \frac{(4k+3)\pi}{4r}$ ($r = 4$)")
    ax.set_ylabel(r"Eigenvalue $\lambda_k = -1 - \cot\phi_k$")
    ax.set_xlim(0.15, np.pi)
    ax.set_ylim(-5.5, 6.0)
    ax.set_title(r"Cotangent Spectrum of $\Phi_{\mathbb{R}}(H_4^{\mathrm{trans}})$ Achieving Exact $\mathrm{in}^{\mathbb{R}}(Q_3^2) = 2$", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper left", frameon=True, fontsize=7.6)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_cotangent_spectrum_Q3_squared.png")
    plt.close(fig)


def main() -> int:
    fig1_hypercube_gaussian_barrier_vs_clifford_huang()
    fig2_magnetic_Cn2_and_cross_polytope()
    fig3_cotangent_spectrum_K4_2()
    print("GENERATED 3 F68 FIGURES OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
