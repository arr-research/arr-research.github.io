#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade 300-DPI figures for Frontier F40
(ARR-2026-1JTPGKD16582B8AG).
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

PROJ = Path(__file__).resolve().parents[2]
FIG_DIR = PROJ / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 10.0,
    "axes.labelsize": 8.8,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "legend.fontsize": 7.4,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def weights_from_eigs(eigs):
    invs = []
    for j, ej in enumerate(eigs):
        p = 1.0
        for k, ek in enumerate(eigs):
            if k != j:
                p *= abs(ej - ek)
        invs.append(1.0 / p)
    tot = sum(invs)
    return [v / tot for v in invs]


def eval_u11(eigs, ts):
    ws = weights_from_eigs(eigs)
    out = np.zeros_like(ts, dtype=float)
    for lam, w in zip(eigs, ws):
        if lam == 0:
            out += w
        elif lam > 0:
            out += 2.0 * w * np.cos(lam * ts)
    return out


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(11.6, 4.7), dpi=300)
    ax.set_xlim(0, 11.6)
    ax.set_ylim(0, 4.7)
    ax.axis("off")

    ax.text(
        5.8, 4.46,
        "Early State Exclusion & Critical-Dimension Phase Transition in Symmetric PST Spin Chains",
        ha="center", va="center", fontsize=11.7, fontweight="bold", color="#102542"
    )
    ax.text(
        5.8, 4.16,
        "Exact n=4,5 dichotomies, universal n=6,7 rigidity (Phi_delta, Psi_delta), and sharp spectral-cluster transitions at n_even=8 and n_odd=11",
        ha="center", va="center", fontsize=8.1, color="#3A4A5A"
    )

    pillars = [
        (
            0.22, "#EBF4FF", "#2B6CB0",
            "PILLAR 1 — Theorem 1.1\nExact n=4 & n=5 ESE Dichotomies",
            r"Persymmetric zero-diagonal PST Jacobi $J$:" + "\n"
            r"$w_j = B / |P'(\lambda_j)|$, $U(t)_{1,1} = \sum w_j e^{-i t \lambda_j}$." + "\n\n"
            r"$\bullet$ $n=4$ ($\{\pm \nu_1, \pm \nu_2\}$, $T_0=\pi/2$):" + "\n"
            r"  ESE $\Leftrightarrow \nu_1 \geq 3$ (at least $(\nu_1-1)/2$ zeros)." + "\n"
            r"$\bullet$ $n=5$ ($\{0, \pm \mu_1, \pm \mu_2\}$, $T_0=\pi$):" + "\n"
            r"  $\frac{U(t)_{1,1}}{2w_2} = 2\frac{\mu_2^2}{\mu_1^2}\cos^2(\frac{\mu_1 t}{2}) - 2\sin^2(\frac{\mu_2 t}{2})$" + "\n"
            r"  ESE $\Leftrightarrow \mu_1 \geq 3$ (at least $\mu_1 - 1$ zeros)." + "\n\n"
            r"Zero ESE whenever $\nu_1=1$ ($n=4$) or $\mu_1=1$ ($n=5$)."
        ),
        (
            4.06, "#FFF5F5", "#C53030",
            "PILLAR 2 — Theorem 1.2\nUniversal n=6 & n=7 Non-ESE Rigidity",
            r"$\bullet$ $n=6$ ($\nu_1 = 1 < \nu_2 < \nu_3$, $\delta = \frac{\pi}{2} - t$):" + "\n"
            r"  $U(t)_{1,1} > 0 \Leftrightarrow \Phi_\delta(\nu_2) > \Phi_\delta(\nu_3)$," + "\n"
            r"  $\Phi_\delta(x) = \frac{x\sin\delta - \sin(x\delta)}{x(x^2 - 1)}$; $\Phi'_\delta < 0$ ($x \geq 3$," + "\n"
            r"  Case A: $x\delta\geq 4$; Case B: $H'''<0$ on $(0, \frac{5}{2}]$, direct on $[\frac{5}{2}, 4]$)." + "\n\n"
            r"$\bullet$ $n=7$ ($\mu_1 = 1 < \mu_2 < \mu_3$, $\delta = \pi - t$):" + "\n"
            r"  $U(t)_{1,1} > 0 \Leftrightarrow \Psi_\delta(\mu_2) > \Psi_\delta(\mu_3)$," + "\n"
            r"  $\Psi_\delta(x) = \frac{x^2(1-\cos\delta)-(1-\cos x\delta)}{x^2(x^2-1)}$; $\Psi'_\delta < 0$ ($x \geq 2$)." + "\n"
            r"$\Rightarrow$ ZERO ESE for ALL $n=6, 7$ at $\nu_1=1$ / $\mu_1=1$."
        ),
        (
            7.90, "#F0FFF4", "#2F855A",
            "PILLAR 3 — Theorem 1.3\nSharp Critical Dimensions (8 & 11)",
            r"Fix $\nu_1 = 1$ (even $n=2m$) or $\mu_1 = 1$ (odd $n=2m+1$)," + "\n"
            r"and cluster remaining $m-1$ levels at height $M$:" + "\n\n"
            r"$\bullet$ Even: $2(m-1) > m+1 \Leftrightarrow m \geq 4$ ($n \geq 8$)." + "\n"
            r"  $n=6$: limit $\frac{1}{3}\cos t\,[2+\cos((M+1)t)] > 0$." + "\n"
            r"  $n \geq 8$: $\cos^{m-2}(t)\cos((M+m-2)t) \Rightarrow \Omega(M)$ ESE!" + "\n"
            r"$\bullet$ Odd: $2(m-1) > m+2 \Leftrightarrow m \geq 5$ ($n \geq 11$)." + "\n"
            r"  $n=9$: $\frac{1}{5}\cos^2(t/2)[4+\cos((M+1)t)] + O(M^{-1})$; $U_{1,1}>0$" + "\n"
            r"  on $(0,\pi)$ for large even $M$ (3-regime boundary layer near $\pi$)." + "\n"
            r"  $n \geq 11$: $\cos^{m-2}(t/2)\cos((M+\frac{m-2}{2})t) \Rightarrow \Omega(M)$ ESE!"
        ),
    ]

    for x0, fc, ec, title, body in pillars:
        box = patches.FancyBboxPatch(
            (x0, 0.16), 3.48, 3.82,
            boxstyle="round,pad=0.05,rounding_size=0.14",
            facecolor=fc, edgecolor=ec, linewidth=1.6
        )
        ax.add_patch(box)
        hdr = patches.FancyBboxPatch(
            (x0, 3.30), 3.48, 0.68,
            boxstyle="round,pad=0.05,rounding_size=0.12",
            facecolor=ec, edgecolor=ec, linewidth=1.0
        )
        ax.add_patch(hdr)
        ax.text(
            x0 + 1.74, 3.64, title,
            ha="center", va="center", fontsize=9.1, fontweight="bold", color="white"
        )
        ax.text(
            x0 + 0.12, 3.16, body,
            ha="left", va="top", fontsize=7.2, color="#1A202C", linespacing=1.42
        )

    fig.tight_layout(pad=0.25)
    fig.savefig(FIG_DIR / "fig1_ese_phase_transition_architecture.png", dpi=300)
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5), dpi=300)

    # Panel (a): n=5 exact dichotomy (mu1=1 no ESE vs mu1=3, 5 with mu1-1 zeros)
    ts = np.linspace(0, math.pi, 3000)
    x = ts / math.pi
    y_12 = eval_u11([-2, -1, 0, 1, 2], ts)
    y_16 = eval_u11([-6, -1, 0, 1, 6], ts)
    y_34 = eval_u11([-4, -3, 0, 3, 4], ts)
    y_56 = eval_u11([-6, -5, 0, 5, 6], ts)

    ax1.axhline(0, color="#1A202C", lw=0.9, ls="--", alpha=0.65)
    ax1.plot(x, y_12, "-", color="#2F855A", lw=1.7, label=r"Krawtchouk $(1,2)$: $\mu_1=1$ ($0$ ESE)")
    ax1.plot(x, y_16, "--", color="#2B6CB0", lw=1.6, label=r"Deformed $(1,6)$: $\mu_1=1$ ($0$ ESE)")
    ax1.plot(x, y_34, "-", color="#DD6B20", lw=1.8, label=r"$(3,4)$: $\mu_1=3$ ($\geq 2$ ESE zeros)")
    ax1.plot(x, y_56, "-", color="#C53030", lw=1.6, label=r"$(5,6)$: $\mu_1=5$ ($\geq 4$ ESE zeros)")
    ax1.set_xlabel(r"Time $t / \pi$ (PST at $t/\pi = 1$)")
    ax1.set_ylabel(r"Return amplitude $U(t)_{1,1}$")
    ax1.set_xlim(0, 1.0)
    ax1.set_ylim(-0.78, 1.08)
    ax1.set_title(r"(a) Exact $5\times 5$ Dichotomy: ESE $\Leftrightarrow \mu_1 \geq 3$", fontweight="bold", color="#102542")
    ax1.grid(True, ls="--", alpha=0.32)
    ax1.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.95)

    # Panel (b): Even critical transition n=6 vs n=8 at fixed nu1=1!
    ts2 = np.linspace(0, math.pi / 2.0, 3000)
    x2 = ts2 / (math.pi / 2.0)
    y_n6 = eval_u11([-25, -23, -1, 1, 23, 25], ts2)
    y_n8 = eval_u11([-27, -25, -23, -1, 1, 23, 25, 27], ts2)
    y_n10 = eval_u11([-29, -27, -25, -23, -1, 1, 23, 25, 27, 29], ts2)

    ax2.axhline(0, color="#1A202C", lw=0.9, ls="--", alpha=0.65)
    ax2.plot(x2, y_n6, "-", color="#2F855A", lw=2.0, label=r"Critical $n=6$: $(1,23,25)$ ($>0$, $0$ ESE)")
    ax2.plot(x2, y_n8, "-", color="#C53030", lw=1.6, label=r"Supercritical $n=8$: $(1,23,25,27)$ (ESE!)")
    ax2.plot(x2, y_n10, "--", color="#805AD5", lw=1.35, alpha=0.85, label=r"Supercritical $n=10$: $(1,23,25,27,29)$")
    ax2.set_xlabel(r"Normalized time $t / (\pi/2)$ (PST at $1$)")
    ax2.set_ylabel(r"Return amplitude $U(t)_{1,1}$")
    ax2.set_xlim(0, 1.0)
    ax2.set_ylim(-0.92, 1.08)
    ax2.set_title(r"(b) Even Phase Transition at $\nu_1=1$: $n=6$ vs. $n=8, 10$", fontweight="bold", color="#102542")
    ax2.grid(True, ls="--", alpha=0.32)
    ax2.legend(loc="upper right", fontsize=6.9, frameon=True, framealpha=0.95)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig2_dichotomy_and_even_transition.png", dpi=300)
    plt.close(fig)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5), dpi=300)

    # Panel (a): Odd critical transition n=9 vs n=11 at fixed mu1=1!
    ts = np.linspace(0, math.pi, 4000)
    x = ts / math.pi
    y_n9 = eval_u11([-42, -41, -40, -1, 0, 1, 40, 41, 42], ts)
    y_n11 = eval_u11([-43, -42, -41, -40, -1, 0, 1, 40, 41, 42, 43], ts)

    ax1.axhline(0, color="#1A202C", lw=0.9, ls="--", alpha=0.65)
    ax1.plot(x, y_n9, "-", color="#2F855A", lw=2.0, label=r"Critical $n=9$: $(1,40,41,42)$ ($>0$, $0$ ESE)")
    ax1.plot(x, y_n11, "-", color="#C53030", lw=1.35, alpha=0.92, label=r"Supercritical $n=11$: $(1,40,41,42,43)$ (ESE!)")
    ax1.set_xlabel(r"Time $t / \pi$ (PST at $t/\pi = 1$)")
    ax1.set_ylabel(r"Return amplitude $U(t)_{1,1}$")
    ax1.set_xlim(0, 1.0)
    ax1.set_ylim(-0.68, 1.08)
    ax1.set_title(r"(a) Odd Phase Transition at $\mu_1=1$: $n=9$ vs. $n=11$", fontweight="bold", color="#102542")
    ax1.grid(True, ls="--", alpha=0.32)
    ax1.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.95)

    # Panel (b): Ground-weight scaling w_ground(M) vs M across critical & supercritical dimensions
    Ms_even = np.array([15, 23, 35, 51, 75, 103, 151, 203], dtype=int)
    w_n6 = [weights_from_eigs([-(M+2), -M, -1, 1, M, M+2])[3] for M in Ms_even]
    w_n8 = [weights_from_eigs([-(M+4), -(M+2), -M, -1, 1, M, M+2, M+4])[4] for M in Ms_even]
    w_n10 = [weights_from_eigs([-(M+6), -(M+4), -(M+2), -M, -1, 1, M, M+2, M+4, M+6])[5] for M in Ms_even]

    Ms_odd = np.array([14, 20, 30, 50, 76, 100, 150, 200], dtype=int)
    w_n9 = [weights_from_eigs([-(M+2), -(M+1), -M, -1, 0, 1, M, M+1, M+2])[4] for M in Ms_odd]
    w_n11 = [weights_from_eigs([-(M+3), -(M+2), -(M+1), -M, -1, 0, 1, M, M+1, M+2, M+3])[5] for M in Ms_odd]
    w_n13 = [weights_from_eigs([-(M+4), -(M+3), -(M+2), -(M+1), -M, -1, 0, 1, M, M+1, M+2, M+3, M+4])[6] for M in Ms_odd]

    ax2.loglog(Ms_even, w_n6, "s-", color="#2F855A", lw=1.8, ms=5.0, label=r"Even $n=6$ critical: $w_1 \to 1/3$ ($M^0$)")
    ax2.loglog(Ms_odd, w_n9, "D-", color="#2B6CB0", lw=1.8, ms=5.0, label=r"Odd $n=9$ critical: $w_0 \to 2/5$ ($M^0$)")
    ax2.loglog(Ms_even, w_n8, "o-", color="#DD6B20", lw=1.8, ms=5.2, label=r"Even $n=8$: $w_1 = \Theta(M^{-1})$")
    ax2.loglog(Ms_odd, w_n11, "^-", color="#C53030", lw=1.8, ms=5.2, label=r"Odd $n=11$: $w_0 = \Theta(M^{-1})$")
    ax2.loglog(Ms_even, w_n10, "v--", color="#805AD5", lw=1.5, ms=4.8, label=r"Even $n=10$: $w_1 = \Theta(M^{-2})$")
    ax2.loglog(Ms_odd, w_n13, "x--", color="#4A5568", lw=1.5, ms=5.5, label=r"Odd $n=13$: $w_0 = \Theta(M^{-2})$")
    ax2.set_xlabel(r"Cluster height $M$")
    ax2.set_ylabel(r"Ground spectral weight ($w_1$ even / $w_0$ odd)")
    ax2.set_title(r"(b) Ground-Weight Collapse: $O(1)$ vs. $\Theta(M^{-(m-3)})$ / $\Theta(M^{-(m-4)})$", fontweight="bold", color="#102542")
    ax2.grid(True, which="both", ls="--", alpha=0.28)
    ax2.legend(loc="lower left", fontsize=6.7, frameon=True, framealpha=0.95)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig3_odd_transition_and_weight_scaling.png", dpi=300)
    plt.close(fig)


def main() -> int:
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"[F40 FIGURES OK] Generated 3 publication-grade figures in {FIG_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
