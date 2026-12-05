#!/usr/bin/env python3
"""Generate publication-grade vector figures for ARR-2026-5FKM2GGK348CPTE9 v4."""

from __future__ import annotations

from pathlib import Path
import numpy as np
from scipy.special import iv, ive
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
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
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9))

    # Panel (a): Sharp STP2 phase transitions at beta_M* = 3/2 and beta_K* = 6
    betas = np.linspace(0.05, 8.0, 400)
    # Corner limit of d_t d_s log M_beta(eps, pi-eps) / (beta eps^2) = 1 - (2/3) beta
    curve_M = 1.0 - (2.0 / 3.0) * betas
    # Corner limit of d_t d_s log K_beta(eps, pi-eps) / eps^2 = beta^2 (36 - beta^2) / 144
    # Normalize by 2.25 (= max value at beta = 3*sqrt(2) = 4.2426: 18*18/144 = 2.25) so both fit cleanly on [-3, 1.5]
    curve_K_raw = (betas ** 2) * (36.0 - betas ** 2) / 144.0
    curve_K = curve_K_raw / 2.25

    ax1.axhline(0.0, color="black", lw=0.9, alpha=0.7)
    ax1.axvspan(0.0, 1.5, color="#1f77b4", alpha=0.10, label=r"$M_\beta \in \mathrm{STP}_2$ ($\beta \leq 3/2$)")
    ax1.axvspan(1.5, 6.0, color="#2ca02c", alpha=0.08, label=r"$K_\beta$ corner $>0$ ($3/2 < \beta \leq 6$)")
    ax1.axvspan(6.0, 8.0, color="#d62728", alpha=0.08, label=r"$K_\beta \notin \mathrm{TP}_2$ ($\beta > 6$)")

    ax1.plot(betas, curve_M, color="#1f77b4", lw=2.0, label=r"One-step $M_\beta$: $1 - \frac{2}{3}\beta$")
    ax1.plot(betas, curve_K, color="#2ca02c", lw=2.0, label=r"Two-step $K_\beta$: $\frac{\beta^2(36-\beta^2)}{324}$ (norm.)")

    ax1.axvline(1.5, color="#1f77b4", ls=":", lw=1.3)
    ax1.axvline(6.0, color="#d62728", ls=":", lw=1.3)
    ax1.scatter([1.5, 6.0], [0.0, 0.0], color=["#1f77b4", "#d62728"], zorder=5, s=36)
    ax1.annotate(r"$\beta_M^* = \frac{3}{2}$", xy=(1.5, 0.0), xytext=(2.05, 0.85),
                 arrowprops=dict(arrowstyle="->", color="#1f77b4", lw=0.9), color="#1f77b4", fontsize=9)
    ax1.annotate(r"$\beta_K^* = 6$", xy=(6.0, 0.0), xytext=(4.6, -1.1),
                 arrowprops=dict(arrowstyle="->", color="#d62728", lw=0.9), color="#d62728", fontsize=9)

    ax1.set_xlim(0.0, 8.0)
    ax1.set_ylim(-2.5, 1.35)
    ax1.set_xlabel(r"Coupling parameter $\beta$")
    ax1.set_ylabel(r"Normalized corner $\partial_t \partial_s \log$ indicator")
    ax1.set_title(r"(a) Exact $\mathrm{STP}_2$ Phase Transitions ($\beta_M^*=3/2$, $\beta_K^*=6$)")
    ax1.legend(loc="lower left", framealpha=0.92)

    # Panel (b): Conditional density p_t(s) proportional to K_beta(t,s)(-h_beta'(s)) at beta = 3/2
    beta = 1.5
    s = np.linspace(0.001, np.pi - 0.001, 500)
    neg_hp = beta * np.sin(s / 2.0) * iv(1, 2.0 * beta * np.cos(s / 2.0))
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]
    labels = [r"$t = \pi/6$", r"$t = \pi/2$", r"$t = 5\pi/6$"]
    for t0, col, lab in zip([np.pi / 6, np.pi / 2, 5 * np.pi / 6], colors, labels):
        K_ts = iv(0, 2.0 * beta * np.cos((t0 - s) / 2.0)) - iv(0, 2.0 * beta * np.cos((t0 + s) / 2.0))
        w = K_ts * neg_hp
        w = w / np.trapezoid(w, s)
        ax2.plot(s / np.pi, w, color=col, lw=2.0, label=f"$p_t(s)$, {lab}")
        ax2.fill_between(s / np.pi, 0.0, w, color=col, alpha=0.08)

    ax2_r = ax2.twinx()
    ax2_r.plot(s / np.pi, 2.0 * np.cos(s), color="#555555", ls="--", lw=1.4, label=r"Observable $2\cos s$")
    ax2_r.set_ylabel(r"Observable $2\cos s$", color="#444444")
    ax2_r.tick_params(axis="y", labelcolor="#444444")
    ax2_r.set_ylim(-2.2, 2.2)
    ax2_r.grid(False)

    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(0.0, 0.95)
    ax2.set_xlabel(r"Angle $s / \pi$")
    ax2.set_ylabel(r"Conditional probability density $p_t(s)$")
    ax2.set_title(r"(b) Rightward Stochastic Shift of $p_t(s)$ ($\beta = 3/2$)")
    h1, l1 = ax2.get_legend_handles_labels()
    h2, l2 = ax2_r.get_legend_handles_labels()
    ax2.legend(h1 + h2, l1 + l2, loc="upper right", framealpha=0.92)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_stp2_phase_transitions.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig1_stp2_phase_transitions.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def eval_bessel_W(beta: float, ts: np.ndarray, K_max: int = 45) -> np.ndarray:
    ks = np.arange(1, K_max + 1, dtype=float)
    I1 = ive(1, beta)
    rk = ive(ks, beta) / I1
    r0 = ive(0, beta) / I1
    r_prev = np.concatenate(([r0], rk[:-1]))
    r_next = np.concatenate((rk[1:], [ive(K_max + 1, beta) / I1]))
    Bk = ks * (rk ** 4)
    Ak = (rk ** 2) * ((ks - 1.0) * (r_prev ** 2) + (ks + 1.0) * (r_next ** 2))
    sin_kt = np.sin(np.outer(ts, ks))
    cos_kt = np.cos(np.outer(ts, ks))
    FA = sin_kt @ Ak
    FB = sin_kt @ Bk
    FAp = cos_kt @ (ks * Ak)
    FBp = cos_kt @ (ks * Bk)
    return 2.0 * (FAp * FB - FA * FBp)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9))

    # Panel (a): Global Bessel Wronskian -W(t) > 0 across regimes (beta = 1, 3/2, 3, 6, 8)
    ts = np.linspace(0.02, np.pi - 0.02, 400)
    styles = [
        (1.0, "#1f77b4", "-", r"$\beta = 1$ ($M_\beta \in \mathrm{STP}_2$)"),
        (1.5, "#17becf", "--", r"$\beta = 3/2$ ($\beta_M^*$ boundary)"),
        (3.0, "#2ca02c", "-", r"$\beta = 3$ ($K_\beta$ corner/grid $>0$)"),
        (6.0, "#ff7f0e", "--", r"$\beta = 6$ ($\beta_K^*$ boundary)"),
        (8.0, "#d62728", "-", r"$\beta = 8$ (beyond $\beta_K^*$)"),
    ]
    for b, col, ls, lab in styles:
        W = eval_bessel_W(b, ts, K_max=50)
        assert np.all(W < 0), f"W >= 0 at beta={b}"
        ax1.semilogy(ts / np.pi, -W, color=col, ls=ls, lw=1.8, label=lab)

    ax1.set_xlim(0.0, 1.0)
    ax1.set_xlabel(r"Angle $t / \pi$")
    ax1.set_ylabel(r"$-W(t) > 0$ (log scale)")
    ax1.set_title(r"(a) Global Bessel Wronskian Negativity Across All Regimes")
    ax1.legend(loc="lower center", framealpha=0.92, fontsize=7.6)

    # Panel (b): Exact algebraic counterexamples (scaled for joint legibility)
    ts2 = np.linspace(0.0, np.pi, 400)
    # CE1: W = -6 sin^3 t cos^2 t
    W1 = -6.0 * (np.sin(ts2) ** 3) * (np.cos(ts2) ** 2)
    # CE2: a=(3,4,3), b=(3,2,1)
    def eval_fin(a, b, t):
        ks = np.arange(1, len(a) + 1, dtype=float)
        S = np.sin(np.outer(t, ks))
        C = np.cos(np.outer(t, ks))
        Fa = S @ a
        Fb = S @ b
        Fap = C @ (ks * a)
        Fbp = C @ (ks * b)
        return 2.0 * (Fap * Fb - Fa * Fbp)

    W2 = eval_fin(np.array([3.0, 4.0, 3.0]), np.array([3.0, 2.0, 1.0]), ts2)
    W3 = eval_fin(np.array([6.0, 10.0, 24.0]), np.array([6.0, 5.0, 2.0]), ts2)

    ax2.axhline(0.0, color="black", lw=0.9, alpha=0.7)
    ax2.plot(ts2 / np.pi, W1 * 10.0, color="#1f77b4", lw=1.9, label=r"CE1 ($10\times W$): $F_a/F_b=\cos^3 t$, $W(\pi/2)=0$")
    ax2.plot(ts2 / np.pi, W2, color="#2ca02c", lw=1.9, label=r"CE2: $a=(3,4,3),b=(3,2,1)$ (non-monotone)")
    ax2.plot(ts2 / np.pi, W3 / 10.0, color="#d62728", lw=1.9, label=r"CE3 ($0.1\times W$): near-$\pi$ $<0$, $W(2\pi/3)=51\sqrt{3}$")
    ax2.scatter([0.5, 0.5, 2.0 / 3.0, 2.0 / 3.0], [0.0, -32.0, 3.0 * np.sqrt(3.0), 5.1 * np.sqrt(3.0)],
                color=["#1f77b4", "#2ca02c", "#2ca02c", "#d62728"], zorder=5, s=30)

    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(-55.0, 35.0)
    ax2.set_xlabel(r"Angle $t / \pi$")
    ax2.set_ylabel(r"Scaled Wronskian $W(t)$")
    ax2.set_title(r"(b) Exact Counterexamples to Generic Reverse Implications")
    ax2.legend(loc="upper left", framealpha=0.92, fontsize=7.4)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_global_wronskian_and_counterexamples.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig2_global_wronskian_and_counterexamples.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("FIGURES_GENERATED_OK")
