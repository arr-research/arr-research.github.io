#!/usr/bin/env python3
"""Generate publication-grade vector figures for ARR-2026-31ED4MTKC18JPSDE v3."""

from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "lines.linewidth": 1.6,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "grid.linestyle": "--",
})


def make_fig1() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85))

    # Panel (a): Finite-time prefactor collapse (C / ||v||)^(2^-k) vs dyadic depth k
    ks = np.arange(0, 15)
    styles = [
        (10.0, "#1f77b4", "o-", r"Constant $C/\|v\| = 10$"),
        (1e3, "#2ca02c", "s-", r"Constant $C/\|v\| = 10^3$"),
        (1e6, "#d62728", "^-", r"Constant $C/\|v\| = 10^6$"),
    ]
    for C, col, fmt, lab in styles:
        vals = C ** (2.0 ** (-ks))
        ax1.semilogy(ks, vals - 1.0, fmt, color=col, ms=4.2, lw=1.7, label=lab)

    # Also polynomial prefactor 100 * (2^k + 1)^4 and sub-exponential 2^(2^(k/2))
    ks_p = np.arange(1, 15)
    poly_vals = (100.0 * ((2.0 ** ks_p + 1.0) ** 4)) ** (2.0 ** (-ks_p))
    ax1.semilogy(ks_p, poly_vals - 1.0, "D--", color="#9467bd", ms=4.0, lw=1.6,
                 label=r"Polynomial $100(2^k+1)^4$")
    ks_s = np.arange(2, 15, 2)
    subexp_vals = 2.0 ** (2.0 ** (-ks_s / 2.0))
    ax1.semilogy(ks_s, subexp_vals - 1.0, "v:", color="#ff7f0e", ms=4.5, lw=1.7,
                 label=r"Sub-exp. $2^{\sqrt{2^k}}$")

    ax1.set_xlim(0, 14.3)
    ax1.set_ylim(1e-4, 2e6)
    ax1.set_xlabel(r"Dyadic depth $k$ (time horizon $N = 2^k$)")
    ax1.set_ylabel(r"Excess gap factor $F_k - 1$ (log scale)")
    ax1.set_title(r"(a) Super-Fast Dyadic Collapse of Prefactors ($F_k \to 1$)")
    ax1.legend(loc="upper right", framealpha=0.92, fontsize=7.6)

    # Panel (b): Monotone dyadic convergence (||S^(2^k) v||/||v||)^(2^-k) -> lambda_1
    def sym_cycle(d):
        T = np.zeros((d, d))
        for i in range(d):
            T[i, i] = 0.5
            T[i, (i + 1) % d] = 0.25
            T[i, (i - 1) % d] = 0.25
        return T

    models = [
        ("Ising $2\\times 2$ ($\\lambda_1 = 2/3$)", np.array([[5/6, 1/6], [1/6, 5/6]]), 2/3, "#1f77b4", "o-"),
        ("Potts $3\\times 3$ ($\\lambda_1 = 2/3$)", np.full((3, 3), 1/9) + np.diag([2/3]*3), 2/3, "#2ca02c", "s--"),
        ("Cycle $4\\times 4$ ($\\lambda_1 = 1/2$)", sym_cycle(4), 0.5, "#ff7f0e", "^-"),
        ("Cycle $6\\times 6$ ($\\lambda_1 = 3/4$)", sym_cycle(6), 0.75, "#d62728", "D-"),
    ]
    ks_b = np.arange(0, 7)
    for lab, T, lam1, col, fmt in models:
        d = T.shape[0]
        S = T - np.full((d, d), 1.0 / d)
        v = np.array([i * i + 1.0 for i in range(d)])
        nv = np.linalg.norm(v)
        vals = []
        for k in ks_b:
            m = 1 << k
            Smv = np.linalg.matrix_power(S, m) @ v
            vals.append((np.linalg.norm(Smv) / nv) ** (1.0 / m))
        ax2.plot(ks_b, vals, fmt, color=col, ms=4.5, lw=1.7, label=lab)
        ax2.axhline(lam1, color=col, ls=":", lw=1.0, alpha=0.6)

    ax2.set_xlim(-0.2, 6.2)
    ax2.set_ylim(0.15, 0.85)
    ax2.set_xlabel(r"Dyadic depth $k$ ($m = 2^k$)")
    ax2.set_ylabel(r"Monotone ratio $(\|S^{2^k} v\| / \|v\|)^{2^{-k}}$")
    ax2.set_title(r"(b) Monotone Dyadic Convergence to Exact Gap $\|S\| = \lambda_1$")
    ax2.legend(loc="lower right", framealpha=0.92, fontsize=7.6)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_dyadic_boost_and_convergence.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig1_dyadic_boost_and_convergence.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85))

    # Panel (a): Sharp similarity distortion ||S e_2||/r, ||S||/r = |gamma| + sqrt(1+gamma^2), and kappa(A)
    gs = np.linspace(-15.0, 15.0, 351)
    abs_g = np.abs(gs)
    se2_ratio = np.sqrt(1.0 + 4.0 * gs * gs)
    op_norm_ratio = abs_g + np.sqrt(1.0 + gs * gs)
    kappa_A = 0.5 * (2.0 + gs * gs + abs_g * np.sqrt(4.0 + gs * gs))
    ax1.semilogy(gs, kappa_A, color="#d62728", ls="--", lw=1.9, label=r"Condition bound $\kappa(A) = \frac{2+\gamma^2+|\gamma|\sqrt{4+\gamma^2}}{2}$")
    ax1.semilogy(gs, op_norm_ratio, color="#9467bd", ls="-.", lw=1.8, label=r"Exact norm $\|S\|/r = |\gamma| + \sqrt{1+\gamma^2}$")
    ax1.semilogy(gs, se2_ratio, color="#1f77b4", lw=2.0, label=r"Vector norm $\|S e_2\|/r = \sqrt{1 + 4\gamma^2}$")
    ax1.axhline(1.0, color="#2ca02c", ls=":", lw=1.4, label=r"Self-adjoint bound $\|S\|/r \leq 1$ ($\gamma=0$)")
    pts = np.array([-10, -5, -1, 1, 5, 10])
    ax1.scatter(pts, np.abs(pts) + np.sqrt(1.0 + pts * pts), color="#9467bd", s=22, zorder=5)
    ax1.set_xlim(-15.0, 15.0)
    ax1.set_ylim(0.7, 3.5e3)
    ax1.set_xlabel(r"Non-normal shear parameter $\gamma \in \mathbb{R}$")
    ax1.set_ylabel(r"Normalized distortion ratio (log scale)")
    ax1.set_title(r"(a) Non-Self-Adjoint Similarity Distortion ($S = ADA^{-1}$)")
    ax1.legend(loc="upper center", framealpha=0.92, fontsize=6.8)

    # Panel (b): Varying-rate diagonal obstruction r_j = 1 - 1/(j+2) vs common rate r
    js = np.arange(0, 40)
    rjs = (js + 1.0) / (js + 2.0)
    ax2.plot(js, rjs, "o-", color="#1f77b4", ms=3.5, lw=1.6, label=r"Mode decay rates $r_j = 1 - \frac{1}{j+2} < 1$")
    ax2.axhline(1.0, color="#d62728", ls="--", lw=1.4, label=r"True operator norm $\|S\| = 1$ (zero gap)")
    for r_tgt, col in [(0.75, "#2ca02c"), (0.90, "#ff7f0e")]:
        ax2.axhline(r_tgt, color=col, ls=":", lw=1.2, label=rf"Candidate bound $r = {r_tgt:.2f}$ (violated by $j \geq {int(round(1/(1-r_tgt)-1))}$)")
    ax2.set_xlim(-0.5, 39.5)
    ax2.set_ylim(0.45, 1.05)
    ax2.set_xlabel(r"Mode index $j \in \mathbb{N}$")
    ax2.set_ylabel(r"Eigenvalue / decay rate $r_j$")
    ax2.set_title(r"(b) Varying-Rate Obstruction on Dense Span $c_{00}$")
    ax2.legend(loc="lower right", framealpha=0.92, fontsize=7.4)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_nonnormal_and_varying_rate_obstructions.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig2_nonnormal_and_varying_rate_obstructions.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("T17_FIGURES_OK")
