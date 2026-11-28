#!/usr/bin/env python3
"""Generate publication-grade vector PDF figures for the manuscript."""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


OUT_DIR = Path(__file__).resolve().parents[1] / "paper" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

mpl.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.0,
    "axes.linewidth": 0.8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def catalan(m: int) -> int:
    return math.comb(2 * m, m) // (m + 1)


def catalan_poly_roots(k: int) -> np.ndarray:
    r"""Roots of imm_{(2^k)}(x I_{2k} + J_2^{\oplus k}) using exact polynomial."""
    p = np.poly1d([0.0])
    base = np.poly1d([1.0, 2.0, 0.0])  # x(x+2)
    cur = np.poly1d([1.0])
    for m in range(k + 1):
        coef = math.comb(k, m) * (2 ** (k - m)) * catalan(m)
        p = np.polyadd(p, coef * cur)
        cur = np.polymul(cur, base)
    return np.roots(p.coeffs)


def hook_poly_roots(r: int, n: int) -> np.ndarray:
    """Roots of the nonzero factor Q_{(r, 1^{n-r})}(x; J_n) / f^lambda."""
    coeffs = [1.0]
    for j in range(1, r + 1):
        coeffs.append(float(n * (math.factorial(r - 1) // math.factorial(r - j))))
    return np.roots(coeffs)


def make_fig1_zero_loci() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), constrained_layout=True)

    # Panel A: Catalan (2^k) crossing Re(x)=0 from k=4 to k=5
    ax1.axvline(0.0, color="#333333", lw=1.0, ls="--", zorder=1)
    ax1.axvspan(0.0, 0.065, color="#fde8e8", alpha=0.55, zorder=0, label=r"Unstable ($\operatorname{Re} x > 0$)")
    ax1.axvspan(-0.15, 0.0, color="#e8f4f8", alpha=0.55, zorder=0, label=r"Hurwitz stable ($\operatorname{Re} x < 0$)")

    ks = [3, 4, 5, 6, 7]
    colors_k = ["#1b4965", "#2d6a4f", "#d62828", "#b5179e", "#7209b7"]
    markers_k = ["o", "s", "^", "D", "v"]
    rightmost_pts = []
    for k, col, mk in zip(ks, colors_k, markers_k):
        rts = catalan_poly_roots(k)
        # Keep roots in display window
        mask = (rts.real >= -0.15) & (rts.real <= 0.06) & (np.abs(rts.imag) <= 1.8)
        sub = rts[mask]
        ax1.scatter(sub.real, sub.imag, color=col, marker=mk, s=36, zorder=3,
                    edgecolors="white", linewidths=0.5, label=rf"$k={k}$")
        top_rt = max((r for r in rts if r.imag >= 0), key=lambda z: z.real)
        rightmost_pts.append((k, top_rt))

    # Connect rightmost upper-half-plane roots to illustrate crossing trajectory
    rx = [pt.real for _, pt in rightmost_pts]
    ry = [pt.imag for _, pt in rightmost_pts]
    ax1.plot(rx, ry, color="#444444", lw=0.9, ls=":", zorder=2)
    offsets = {3: (-0.015, -0.17), 4: (-0.032, 0.11), 5: (0.005, 0.12), 6: (-0.002, -0.19), 7: (0.008, 0.09)}
    for k, pt in rightmost_pts:
        dx, dy = offsets[k]
        ax1.annotate(rf"$k={k}$", (pt.real, pt.imag), xytext=(pt.real + dx, pt.imag + dy),
                     fontsize=8.0, color="#222222", fontweight="bold" if k in (4, 5) else "normal")

    ax1.set_xlim(-0.145, 0.055)
    ax1.set_ylim(-1.65, 1.65)
    ax1.set_xlabel(r"$\operatorname{Re}(x)$")
    ax1.set_ylabel(r"$\operatorname{Im}(x)$")
    ax1.set_title(r"(a) Catalan destabilization: $\mathrm{imm}_{(2^k)}(xI_{2k}+J_2^{\oplus k})$")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.92, ncol=2)
    ax1.grid(True, lw=0.35, alpha=0.45)

    # Panel B: Hook r=5 stabilizing from n=6 to n=7
    ax2.axvline(0.0, color="#333333", lw=1.0, ls="--", zorder=1)
    ax2.axvspan(0.0, 0.42, color="#fde8e8", alpha=0.55, zorder=0)
    ax2.axvspan(-0.55, 0.0, color="#e8f4f8", alpha=0.55, zorder=0)

    ns = [5, 6, 7, 8, 10]
    colors_n = ["#d62828", "#e76f51", "#2d6a4f", "#1b4965", "#264653"]
    markers_n = ["^", "D", "s", "o", "P"]
    hook_traj = []
    for n, col, mk in zip(ns, colors_n, markers_n):
        rts = hook_poly_roots(5, n)
        ax2.scatter(rts.real, rts.imag, color=col, marker=mk, s=42, zorder=3,
                    edgecolors="white", linewidths=0.5, label=rf"$n={n}$")
        top_rt = max((r for r in rts if r.imag >= 0), key=lambda z: z.real)
        hook_traj.append((n, top_rt))

    ax2.plot([p.real for _, p in hook_traj], [p.imag for _, p in hook_traj],
             color="#444444", lw=0.9, ls=":", zorder=2)
    h_offsets = {
        5: (-0.02, 0.24),
        6: (0.04, -0.26),
        7: (-0.11, 0.28),
        8: (-0.21, -0.02),
        10: (-0.20, -0.35),
    }
    for n, pt in hook_traj:
        dx, dy = h_offsets[n]
        ax2.annotate(rf"$n={n}$", (pt.real, pt.imag), xytext=(pt.real + dx, pt.imag + dy),
                     fontsize=8.0, color="#222222", fontweight="bold" if n in (6, 7) else "normal")

    ax2.set_xlim(-0.50, 0.38)
    ax2.set_ylim(-3.65, 3.65)
    ax2.set_xlabel(r"$\operatorname{Re}(x)$")
    ax2.set_ylabel(r"$\operatorname{Im}(x)$")
    ax2.set_title(r"(b) Hook stabilization ($r=5$): $Q_{(5,1^{n-5})}(x; J_n)$")
    ax2.legend(loc="center left", frameon=True, framealpha=0.92, ncol=2)
    ax2.grid(True, lw=0.35, alpha=0.45)

    fig.savefig(OUT_DIR / "fig1_zero_loci.pdf")
    plt.close(fig)


def make_fig2_phase_diagram() -> None:
    fig, ax = plt.subplots(figsize=(9.2, 4.6), constrained_layout=True)

    # Shaded regimes
    ax.axvspan(-0.5, 1.35, color="#d8f3dc", alpha=0.55, zorder=0)
    ax.axhspan(0.5, 4.4, xmin=0.0, xmax=1.0, color="#eef7fb", alpha=0.45, zorder=0)
    ax.axvline(1.35, color="#1b4332", lw=1.3, ls="-", zorder=2)
    ax.axvline(3.35, color="#2b6cb0", lw=1.2, ls="--", zorder=2)
    ax.axhline(4.4, color="#8b1e3f", lw=1.2, ls="-.", zorder=2)

    # Text regime callouts
    ax.text(0.42, 8.85, "Thm 1\nMultivariate\n" + r"($b \leq 1$)", ha="center", va="top",
            fontsize=8.2, fontweight="bold", color="#1b4332",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#1b4332", lw=0.6, alpha=0.9))
    ax.text(2.35, 8.85, "Conj B\n" + r"$b \leq 3$" + "\nBoundary", ha="center", va="top",
            fontsize=8.0, color="#1e4e8c",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#2b6cb0", lw=0.6, alpha=0.9))
    ax.text(11.3, 3.65, r"Rank-1 universal stability ($\lambda_1 \leq 4$, Thm 3(b))",
            ha="center", va="center", fontsize=8.4, fontweight="bold", color="#6b1d36")
    ax.text(11.3, 6.2, r"Hook destabilization ($r \geq 6$, Thm 3(e))",
            ha="center", va="center", fontsize=8.4, color="#9b2226")

    # 1. Hooks (r, 1^{n-r}) at b = r-1, lam_1 = r (r=1..9)
    for r in range(1, 10):
        b = r - 1
        if r <= 4:
            ax.scatter(b, r, c="#2d6a4f", marker="o", s=72, edgecolors="black", linewidths=0.6, zorder=4)
        elif r == 5:
            ax.scatter(b, r, c="#f4a261", marker="s", s=82, edgecolors="black", linewidths=0.7, zorder=4)
            ax.annotate(r"$(5,1^{n-5})$: $n\geq 7$ S / $n\in\{5,6\}$ U",
                        (b, r), xytext=(b + 0.55, r + 0.25), fontsize=7.8,
                        arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
        else:
            ax.scatter(b, r, c="#d62828", marker="X", s=80, edgecolors="black", linewidths=0.6, zorder=4)
            if r == 6:
                ax.annotate(r"$(6,1^{n-6})$ ($\Delta_5 < 0\ \forall n$)",
                            (b, r), xytext=(b + 0.65, r - 0.35), fontsize=7.8,
                            arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))

    # 2. Catalan two-column shapes (2^k) at b = k, lam_1 = 2 (k=1..9)
    for k in range(1, 10):
        st_col = "#2d6a4f" if k <= 4 else "#d62828"
        mk = "o" if k <= 4 else "X"
        ax.scatter(k, 2.0, c=st_col, marker=mk, s=74, edgecolors="black", linewidths=0.6, zorder=4)
    ax.annotate(r"$(2^4)$ stable", (4.0, 2.0), xytext=(3.6, 1.18), fontsize=7.8, ha="center",
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#2d6a4f"))
    ax.annotate(r"$(2^5)$ destabilizes ($\Delta_4 < 0$)", (5.0, 2.0), xytext=(6.65, 1.18), fontsize=7.8, ha="center",
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#d62828"))

    # 3. Sub-maximal two-column shapes (2^{k-1}, 1, 1) at b = k-1, lam_1 = 2 (plotted slightly offset at y=2.45 for visibility)
    for k in [14, 15, 16]:
        b = k - 1
        col = "#2d6a4f" if k <= 15 else "#d62828"
        mk = "o" if k <= 15 else "X"
        ax.scatter(b, 2.55, c=col, marker=mk, s=74, edgecolors="black", linewidths=0.6, zorder=4)
    ax.annotate(r"$(2^{14},1,1)$ S", (14.0, 2.55), xytext=(12.2, 2.75), fontsize=7.6,
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#2d6a4f"))
    ax.annotate(r"$(2^{15},1,1)$ U ($J_2^{\oplus 16}$)", (15.0, 2.55), xytext=(12.25, 1.25), fontsize=7.8,
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#d62828"))

    # 4. Multi-block rectangles (3^3) at (b=6, lam_1=3) and (4^2) at (b=6, lam_1=4)
    ax.scatter(6, 3.0, c="#d62828", marker="X", s=82, edgecolors="black", linewidths=0.6, zorder=4)
    ax.annotate(r"$(3^3)$ on $J_3^{\oplus 3}$", (6, 3.0), xytext=(7.2, 3.05), fontsize=7.8,
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
    ax.scatter(6, 4.0, c="#d62828", marker="X", s=82, edgecolors="black", linewidths=0.6, zorder=4)
    ax.annotate(r"$(4^2)$ on $J_4^{\oplus 2}$", (6, 4.0), xytext=(7.2, 4.08), fontsize=7.8,
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))

    # 5. n=4 quartet (2,2) at (b=2, lam_1=2) -> already at (2,2); mark (3,1) at (2,3)
    ax.scatter(2, 3.0, c="#2d6a4f", marker="o", s=72, edgecolors="black", linewidths=0.6, zorder=4)
    ax.annotate(r"$(3,1)$ / $(2,2)$ ($b=2$)", (2.0, 3.0), xytext=(1.9, 3.65), fontsize=7.5,
                arrowprops=dict(arrowstyle="->", lw=0.6, color="#2d6a4f"))

    legend_handles = [
        mpatches.Patch(color="#2d6a4f", label="Hurwitz stable on test family"),
        mpatches.Patch(color="#f4a261", label=r"Conditional ($n \geq 7$ stable, $n\in\{5,6\}$ unstable)"),
        mpatches.Patch(color="#d62828", label="Explicitly unstable (Thms 3(e), 4(b)-(c))"),
    ]
    ax.legend(handles=legend_handles, loc="upper right", frameon=True, framealpha=0.94)

    ax.set_xlim(-0.5, 16.0)
    ax.set_ylim(0.5, 9.4)
    ax.set_xticks(range(0, 16))
    ax.set_yticks(range(1, 10))
    ax.set_xlabel(r"Non-first-column boxes $b(\lambda) = |\lambda| - \ell(\lambda)$")
    ax.set_ylabel(r"First row length $\lambda_1$")
    ax.set_title(r"Hurwitz Stability Phase Diagram across the $(b(\lambda), \lambda_1)$ Young Lattice")
    ax.grid(True, lw=0.35, alpha=0.4)

    fig.savefig(OUT_DIR / "fig2_phase_diagram.pdf")
    plt.close(fig)


def make_fig3_schur_saturation() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), constrained_layout=True)

    # Panel A: Re(B_{kk} R_{kk}) along X = (y^3 + i y) I_2 on J_2 and Re(UV/(UV-1)) envelope
    ys = np.logspace(-3.5, 0.7, 500)
    re_vals = []
    for y in ys:
        x = y ** 3 + 1j * y
        B11_R11 = ((x + 1.0) ** 2) / (x * (x + 2.0))
        re_vals.append(B11_R11.real)
    ax1.semilogx(ys, re_vals, color="#1b4965", lw=2.0, label=r"$\operatorname{Re}(B_{kk} R_{kk})$ on $J_2$ at $x=y^3+iy$")
    ax1.axhline(0.75, color="#d62828", lw=1.3, ls="--", label=r"Universal lower bound $3/4$")
    ax1.axhline(1.0, color="#6c757d", lw=0.9, ls=":", label=r"Diagonal limit $1$ ($y \to \infty$)")
    ax1.fill_between(ys, 0.70, 0.75, color="#fde8e8", alpha=0.65)
    ax1.annotate(r"Sharp limit $\frac{3}{4}$ as $y \to 0^+$", xy=(1e-3, 0.75), xytext=(4e-3, 0.795),
                 fontsize=8.3, color="#a4161a",
                 arrowprops=dict(arrowstyle="->", lw=0.8, color="#a4161a"))
    ax1.set_xlim(10 ** -3.5, 5.0)
    ax1.set_ylim(0.71, 1.03)
    ax1.set_xlabel(r"Imaginary perturbation parameter $y$ (log scale)")
    ax1.set_ylabel(r"$\operatorname{Re}(B_{kk} R_{kk})$")
    ax1.set_title(r"(a) Sharp Schur-complement saturation on $J_2$")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.93)
    ax1.grid(True, which="both", lw=0.35, alpha=0.45)

    # Panel B: Ratio Re(imm_{(2,1^{n-2})}/det) vs n: sharp bound 3n/4 - 1 vs J_2^{\oplus k} & random PSD
    ns_even = np.array([2, 4, 6, 8, 10])
    n_line = np.linspace(2, 10, 100)
    ax2.plot(n_line, 0.75 * n_line - 1.0, color="#d62828", lw=1.6, ls="--",
             label=r"Sharp universal floor $\frac{3}{4}n - 1$")
    ax2.fill_between(n_line, 0.0, 0.75 * n_line - 1.0, color="#fde8e8", alpha=0.55)

    # Values on J_2^{\oplus k} at y = 1e-3
    yv = 1e-3
    xv = yv ** 3 + 1j * yv
    sat_pts = [2 * k * (((xv + 1.0) ** 2) / (xv * (xv + 2.0))).real - 1.0 for k in range(1, 6)]
    ax2.scatter(ns_even, sat_pts, color="#d62828", marker="s", s=55, zorder=4,
                edgecolors="black", linewidths=0.6, label=r"$J_2^{\oplus k}$ at $x=y^3+iy$ ($y=10^{-3}$)")

    # Random PSD trials
    rng = np.random.default_rng(42)
    rand_n, rand_val = [], []
    for n in [2, 3, 4, 5, 6, 7, 8, 9, 10]:
        for _ in range(18):
            rk = int(rng.integers(1, n + 1))
            Z = rng.standard_normal((n, rk)) + 1j * rng.standard_normal((n, rk))
            M = Z @ Z.conj().T
            xs = rng.uniform(0.05, 1.5, size=n) + 1j * rng.uniform(-3.0, 3.0, size=n)
            B = np.diag(xs) + M
            R = np.linalg.inv(B)
            val = (np.sum(np.diag(B) * np.diag(R)) - 1.0).real
            rand_n.append(n + rng.uniform(-0.12, 0.12))
            rand_val.append(min(val, 9.8))
    ax2.scatter(rand_n, rand_val, color="#2b6cb0", alpha=0.45, s=16, zorder=3,
                label="Random Hermitian PSD trials")

    ax2.set_xlim(1.5, 10.5)
    ax2.set_ylim(0.0, 9.6)
    ax2.set_xticks(range(2, 11))
    ax2.set_xlabel(r"Matrix dimension $n$")
    ax2.set_ylabel(r"$\operatorname{Re}\!\left(\mathrm{imm}_{(2,1^{n-2})}(X+M)/\det(X+M)\right)$")
    ax2.set_title(r"(b) Universal half-plane bound $\frac{3}{4}n - 1$ (Theorem 1(b))")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.93)
    ax2.grid(True, lw=0.35, alpha=0.45)

    fig.savefig(OUT_DIR / "fig3_schur_saturation.pdf")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1_zero_loci()
    make_fig2_phase_diagram()
    make_fig3_schur_saturation()
    print("Generated 3 vector PDF figures in", OUT_DIR)
