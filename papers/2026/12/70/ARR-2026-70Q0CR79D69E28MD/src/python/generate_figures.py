#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade 300-DPI figures for Frontier F41
(ARR-2026-70Q0CR79D69E28MD).
"""
from __future__ import annotations

import json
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
DATA = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))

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


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(11.6, 4.7), dpi=300)
    ax.set_xlim(0, 11.6)
    ax.set_ylim(0, 4.7)
    ax.axis("off")

    ax.text(
        5.8, 4.46,
        "Universal Disproof of the Bilu-Linial Signing Conjecture for All Degrees d >= 3 & Arbitrary Girth",
        ha="center", va="center", fontsize=11.3, fontweight="bold", color="#102542"
    )
    ax.text(
        5.8, 4.16,
        "Exact odd-cycle Green functions over Q(sqrt(d-1)), AM-HM parabolic escape, and high-girth simple d-regular completion",
        ha="center", va="center", fontsize=8.3, color="#3A4A5A"
    )

    pillars = [
        (
            0.22, "#EBF4FF", "#2B6CB0",
            "STAGE 1 — Theorem 1.1\nExact Odd-Cycle Boundary Surplus",
            r"Attach height-$h$ $(d-1)$-ary trees $T_h^{(d)}$ to odd $C_m$:" + "\n"
            r"$\alpha(T_h^{(d)}) = ((h+2)/(h+1))\,t$, where $t = \sqrt{d-1}$." + "\n\n"
            r"Exact cycle Green functions (paired sum $S$ is $\sigma$-invariant):" + "\n"
            r"$g_\pm = (t^m \pm 1) / ((t - t^{-1})(t^m \mp 1))$." + "\n\n"
            r"$\bullet$ $d=3$ (root $o$): $\delta_\infty(3, m) = \sqrt{2} / (2^{m+2} - 1) > 0$." + "\n"
            r"$\bullet$ $d \geq 4$ (root $v_0$):" + "\n"
            r"  $\delta_\infty(d, m) = 4(d-3)(d-2) / [t((d-1)^{m+2}-(d-3)^2)]$." + "\n\n"
            r"Finite height $h \geq h_0(d,m)$ retains $\geq \frac{1}{2}\delta_\infty(d,m)$."
        ),
        (
            4.06, "#FFF5F5", "#C53030",
            "STAGE 2 — Proposition 2.2\nAM-HM Parabolic Escape",
            r"Recursively join $d-1$ copies of $Q_j$ to root $u$:" + "\n"
            r"$\alpha_\pm(u) = (2t + \varepsilon) - \Sigma_{i=1}^{d-1}\, 1/\alpha_\pm(Q_i)$." + "\n\n"
            r"Summing $\pm$ and applying AM-HM ($1/a + 1/b \geq 4/(a+b)$):" + "\n"
            r"$S_{j+1} \geq 4 / (4t + 2\varepsilon - (d-1)S_j)$," + "\n"
            r"$\Rightarrow \delta_{j+1} \geq \delta_j + (t/5)\delta_j^2$ (for $\varepsilon \leq t^3\delta_*^2 / 10$)." + "\n\n"
            r"Blows up ($\alpha_+ + \alpha_- \leq 0$) in $K = O(1/(t\delta_*))$ steps!" + "\n"
            r"$\Rightarrow \rho(A_\sigma(Q_K)) \geq 2\sqrt{d-1} + \varepsilon_{d,m}$ for ALL $\sigma$."
        ),
        (
            7.90, "#F0FFF4", "#2F855A",
            "STAGE 3 — Theorem 1.2 & Cor. 1.3\nHigh-Girth Completion & Dichotomy",
            r"Take two disjoint copies of $Q_K$ (exact girth $m$)" + "\n"
            r"and bridge each pair of open half-edges via a fresh" + "\n"
            r"high-girth $2$-port gadget $B_0 = W_0 - e_0$" + "\n"
            r"($W_0$ simple $d$-regular of girth $\geq 2m$, Erdos-Sachs)." + "\n\n"
            r"$\bullet$ Simple, connected, $d$-regular, EXACT girth $m$!" + "\n"
            r"$\bullet$ $Q_K \subset F_{d,m}$ induced $\Rightarrow$ Cauchy interlacing:" + "\n"
            r"  $\forall \sigma,\ \rho(A_\sigma(F_{d,m})) \geq 2\sqrt{d-1} + \varepsilon_{d,m}$!" + "\n\n"
            r"Bipartite (MSS 2015) vs. arbitrary girth $\geq g$: SHARP!"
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
            ha="center", va="center", fontsize=9.0, fontweight="bold", color="white"
        )
        ax.text(
            x0 + 0.12, 3.16, body,
            ha="left", va="top", fontsize=7.0, color="#1A202C", linespacing=1.55
        )

    fig.tight_layout(pad=0.25)
    fig.savefig(FIG_DIR / "fig1_bilu_linial_escape_architecture.png", dpi=300)
    plt.close(fig)


def delta_inf(d: int, m: int) -> float:
    t = math.sqrt(d - 1)
    if d == 3:
        return math.sqrt(2.0) / (2 ** (m + 2) - 1)
    return 4.0 * (d - 3) * (d - 2) / (t * ((d - 1) ** (m + 2) - (d - 3) ** 2))


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5), dpi=300)

    # Panel (a): Exact infinite-tree surplus delta_inf(d, m) vs odd girth m across degrees d=3,4,5,7,10
    ms = np.array([3, 5, 7, 9, 11])
    styles = [
        (3, "o-", "#C53030", r"$d = 3$ (root $o$, $\frac{\sqrt{2}}{2^{m+2}-1}$)"),
        (4, "s-", "#2B6CB0", r"$d = 4$ (root $v_0$)"),
        (5, "^-", "#2F855A", r"$d = 5$ (root $v_0$)"),
        (7, "D-", "#DD6B20", r"$d = 7$ (root $v_0$)"),
        (10, "v-", "#805AD5", r"$d = 10$ (root $v_0$)"),
    ]
    for d, st, col, lbl in styles:
        vals = [delta_inf(d, int(m)) for m in ms]
        ax1.semilogy(ms, vals, st, color=col, lw=1.9, ms=5.8, label=lbl)
    ax1.set_xticks(ms)
    ax1.set_xlabel(r"Odd cycle length (exact girth $m = 2k + 1$)")
    ax1.set_ylabel(r"Exact boundary surplus $\delta_\infty(d, m) > 0$")
    ax1.set_title(r"(a) Exact Signing-Invariant Surplus $\delta_\infty(d, m)$", fontweight="bold", color="#102542")
    ax1.grid(True, which="both", ls="--", alpha=0.30)
    ax1.legend(loc="lower left", fontsize=7.2, frameon=True, framealpha=0.95)

    # Panel (b): AM-HM Parabolic Escape trajectory delta_j vs join depth j
    # Simulate exact recurrence for (d=3, m=3, h=60), (d=4, m=3, h=118), (d=5, m=3, h=172), (d=3, m=5, h=260)
    def escape_traj(d: int, m: int, h: int):
        t = math.sqrt(d - 1)
        # exact finite-height S0
        tree_inv = ((h + 1) / (h + 2)) / t
        if d == 3:
            N = m + 1
            def inv00(sgn):
                M = np.zeros((N, N))
                M[0, 0] = 2 * t - tree_inv
                M[1, 1] = 2 * t
                for j in range(2, N): M[j, j] = 2 * t - tree_inv
                M[0, 1] = M[1, 0] = -1.0
                for j in range(m):
                    u, v = 1 + j, 1 + (j + 1) % m
                    M[u, v] = M[v, u] = -sgn
                return float(np.linalg.inv(M)[0, 0])
        else:
            N = m
            def inv00(sgn):
                M = np.zeros((N, N))
                M[0, 0] = 2 * t - (d - 3) * tree_inv
                for j in range(1, N): M[j, j] = 2 * t - (d - 2) * tree_inv
                for j in range(m):
                    u, v = j, (j + 1) % m
                    M[u, v] = M[v, u] = -sgn
                return float(np.linalg.inv(M)[0, 0])
        S = inv00(+1) + inv00(-1)
        deltas = [S - 2.0 / t]
        for _ in range(1000):
            sa = 4.0 * t - (d - 1) * S
            if sa <= 0:
                break
            S = 4.0 / sa
            deltas.append(S - 2.0 / t)
        return deltas

    trajs = [
        (3, 3, 60, "#C53030", "-", r"$d=3, m=3$ ($h=60$, blow-up $K=66$)"),
        (4, 3, 118, "#2B6CB0", "-", r"$d=4, m=3$ ($h=118$, blow-up $K=125$)"),
        (5, 3, 172, "#2F855A", "-", r"$d=5, m=3$ ($h=172$, blow-up $K=173$)"),
        (3, 5, 260, "#DD6B20", "--", r"$d=3, m=5$ ($h=260$, blow-up $K=258$)"),
    ]
    for d, m, h, col, ls, lbl in trajs:
        ds = escape_traj(d, m, h)
        js = np.arange(len(ds))
        ax2.semilogy(js, ds, ls, color=col, lw=1.9, label=lbl)
        ax2.scatter([js[-1]], [ds[-1]], color=col, s=36, zorder=5)
    ax2.set_xlabel(r"Recursive $(d-1)$-ary join depth $j$")
    ax2.set_ylabel(r"Surplus $\delta_j = S_j - 2/\sqrt{d-1}$ (blow-up at $\alpha_+ + \alpha_- \leq 0$)")
    ax2.set_title(r"(b) Finite-Time AM-HM Parabolic Escape Trajectories", fontweight="bold", color="#102542")
    ax2.grid(True, which="both", ls="--", alpha=0.30)
    ax2.legend(loc="upper left", fontsize=7.0, frameon=True, framealpha=0.95)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig2_surplus_and_parabolic_escape.png", dpi=300)
    plt.close(fig)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5), dpi=300)

    # Panel (a): Exact minimal tree height h_min and blow-up depth K (at h = 2*h_min) from Suite 2
    certs = DATA["suite2_finite_height_and_parabolic_escape"]["certs"]
    pick = [c for c in certs if (c["d"], c["m"]) in ((3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (10, 3), (3, 5), (4, 5))]
    lbls = [f"d={c['d']}\nm={c['m']}" for c in pick]
    hmins = [c["h_min_exact"] for c in pick]
    ks = [c["K_blowup_at_2x"] for c in pick]

    x = np.arange(len(pick))
    w = 0.36
    b1 = ax1.bar(x - w / 2, hmins, width=w, color="#2B6CB0", edgecolor="#1A202C", lw=0.8, label=r"Exact minimal tree height $h_{\min}(d, m)$")
    b2 = ax1.bar(x + w / 2, ks, width=w, color="#DD6B20", edgecolor="#1A202C", lw=0.8, label=r"Blow-up join depth $K$ (at $h = 2h_{\min}$)")
    for bar, val in zip(b1, hmins):
        ax1.text(bar.get_x() + bar.get_width() / 2, val * 1.06, f"{val}", ha="center", va="bottom", fontsize=6.6, fontweight="bold", color="#2B6CB0")
    for bar, val in zip(b2, ks):
        ax1.text(bar.get_x() + bar.get_width() / 2, val * 1.06, f"{val}", ha="center", va="bottom", fontsize=6.6, fontweight="bold", color="#C05621")
    ax1.set_yscale("log")
    ax1.set_ylim(10, 4500)
    ax1.set_xticks(x)
    ax1.set_xticklabels(lbls, fontsize=7.4)
    ax1.set_ylabel("Certified integer parameter (log scale)")
    ax1.set_title(r"(a) Certified Exact $h_{\min}$ and Join Depth $K$ (Suite 2)", fontweight="bold", color="#102542")
    ax1.grid(axis="y", which="both", ls="--", alpha=0.30)
    ax1.legend(loc="upper left", fontsize=7.1, frameon=True, framealpha=0.95)

    # Panel (b): Certified Strict Spectral Excess eps_{d,m} > 0 at lambda = 2*sqrt(d-1) + eps (Suite 4)
    s4 = DATA["suite4_quantitative_spectral_excess"]["certs"]
    lbl4 = [f"d={c['d']}, m={c['m']}\n(h={c['h']})" for c in s4]
    eps_vals = []
    for c in s4:
        num, den = map(int, c["eps_exact_Q"].split("/"))
        eps_vals.append(num / den)
    k4 = [c["blowup_depth_K_at_2t_plus_eps"] for c in s4]
    cols4 = ["#C53030", "#2B6CB0", "#2F855A", "#DD6B20", "#805AD5"]
    x4 = np.arange(len(s4))
    bars4 = ax2.bar(x4, eps_vals, width=0.56, color=cols4, edgecolor="#1A202C", lw=0.9)
    for bar, c, ev, kv in zip(bars4, s4, eps_vals, k4):
        ax2.text(
            bar.get_x() + bar.get_width() / 2, ev * 1.25,
            f"{c['eps_exact_Q']}\n(K={kv})",
            ha="center", va="bottom", fontsize=6.8, fontweight="bold", color="#1A202C"
        )
    ax2.set_yscale("log")
    ax2.set_ylim(5e-9, 5e-4)
    ax2.set_xticks(x4)
    ax2.set_xticklabels(lbl4, fontsize=7.3)
    ax2.set_ylabel(r"Certified spectral excess $\varepsilon_{\mathrm{cert}}$ above $2\sqrt{d-1}$")
    ax2.set_title(r"(b) Certified Strict Spectral Excess $\rho(A_\sigma) \geq 2\sqrt{d-1}+\varepsilon_{\mathrm{cert}}$", fontweight="bold", color="#102542")
    ax2.grid(axis="y", which="both", ls="--", alpha=0.30)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig3_heights_and_spectral_excess.png", dpi=300)
    plt.close(fig)


def main() -> int:
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"[F41 FIGURES OK] Generated 3 publication-grade figures in {FIG_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
