#!/usr/bin/env python3
"""
generate_figures.py — Generate 3 publication-grade figures for
ARR-2026-3HT44ESVZY95ABR7 (Signed Brouwer Exact k^(4/3) Excess).
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#2B3A4A",
    "axes.linewidth": 1.0,
    "grid.color": "#D0D7DE",
    "grid.linestyle": "--",
    "grid.linewidth": 0.6,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(12.2, 5.15), dpi=300)
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 5.15)
    ax.axis("off")

    ax.text(
        6.1, 4.88,
        "The Exact k^(4/3) Signed Brouwer Excess: Projection Bounds and Taylor Unitary Two-Graphs",
        ha="center", va="center", fontsize=11.4, fontweight="bold", color="#102542"
    )
    ax.text(
        6.1, 4.56,
        "Resolving the signed Laplacian Brouwer excess strictly between 0 (unsigned/signless, 2026) and Theta(k^2) (naive Ky Fan)",
        ha="center", va="center", fontsize=8.3, color="#3A4A5A"
    )

    pillars = [
        (
            0.22, "#EBF4FF", "#2B6CB0",
            "PILLAR 1 — Theorem 1.1\nUniversal O(k^(4/3)) Upper Bound",
            r"For ANY signed graph $\Gamma = (G, \sigma)$ ($n$ vert., $m$ edges):" + "\n"
            r"$S_k(L(\Gamma)) - m \leq \max_{P} \Sigma_{u<v}(p_u+p_v-1+2|p_{uv}|)_+$" + "\n"
            r"over rank-$k$ orthogonal projections ($P^2=P$, $\mathrm{tr}\,P=k$)." + "\n\n"
            r"$\bullet$ Layer-Cake Chebyshev Deficit Lemma:" + "\n"
            r"  $\Sigma_{u<v}(p_u+p_v-1)_+ \leq \binom{k}{2} + \frac{R - R^2}{2}$ ($R=\Sigma\min(p_u,1-p_u)$)." + "\n"
            r"$\bullet$ Weighted Cauchy-Schwarz peeling ($V_+ \sqcup V_-$):" + "\n"
            r"  off-diag gain $\leq \sqrt{1+4\theta}\,k\sqrt{R} + 4R^{3/2} + \frac{\theta}{\theta-1}k$." + "\n\n"
            r"$\Rightarrow S_k \leq m + \binom{k+1}{2} + 1.7406\,k^{4/3} + O(k^{7/6})$," + "\n"
            r"  and $S_k \leq m + \binom{k+1}{2} + 8\,k^{4/3} + \frac{7}{2}k$ for all $k \geq 1$."
        ),
        (
            4.26, "#FFF5F5", "#C53030",
            "PILLAR 2 — Theorem 1.2\nSigned-Complete Cauchy-Schwarz Bound",
            r"For ANY signed complete graph $(K_n, \sigma)$ ($n = k + r$):" + "\n"
            r"$L(K_n, \sigma) = (n-1)I - S$, $\mathrm{tr}(S) = 0$, $\mathrm{tr}(S^2) = n(n-1)$." + "\n\n"
            r"$\bullet$ Spectral Cauchy-Schwarz (tight iff $r=0$ or $(r,k)$-two-graph):" + "\n"
            r"  $S_k - m - \binom{k+1}{2} \leq \sqrt{kr(k+r-1)} - k - \frac{r(r-1)}{2}$." + "\n"
            r"$\bullet$ Optimizing $r \sim (k/2)^{2/3}$:" + "\n"
            r"  $\Delta(K_n; k) \leq \frac{3}{2^{7/3}}\,k^{4/3} - \frac{3}{4}k + O(k^{2/3})$ ($0.5953\,k^{4/3}$)." + "\n\n"
            r"$\bullet$ Small-$k$ & linear contrast: $k=1 \Rightarrow 0$;" + "\n"
            r"  $(K_4,e^-)$ at $k=2 \Rightarrow \sqrt{5}-2$; random/$t$-block $K_n \Rightarrow \Theta(k)$."
        ),
        (
            8.30, "#F0FFF4", "#2F855A",
            "PILLAR 3 — Theorem 1.3\nMatching Omega(k^(4/3)) Lower Bound",
            r"Taylor unitary regular two-graph $\Gamma_q$ on $n = q^3 + 1$" + "\n"
            r"isotropic points of $\mathrm{PG}(2, q^2)$ (every odd prime power $q$):" + "\n\n"
            r"$\bullet$ Exact $(S - q^2 I)(S + q I) = 0$: $r = q^2 - q + 1$, $k = q r$." + "\n"
            r"$\bullet$ Exact integer Signed Brouwer excess:" + "\n"
            r"  $\Delta(\Gamma_q; k) = \frac{1}{2}q(q-1)(q^2-q+1) = \frac{1}{2}k^{4/3} - O(k)$." + "\n"
            r"$\bullet$ Cauchy vertex deletions ($n' = k + r \leq q^3 + 1$):" + "\n"
            r"  exact excess $k(q-1) - \binom{r}{2}$ hits EVERY integer $k$!" + "\n\n"
            r"$\Rightarrow \liminf \Delta_{\mathrm{signed}}(k)/k^{4/3} \geq \frac{1}{2}$ (PNT);" + "\n"
            r"  explicit Nagura bound $\geq \frac{102}{625}k^{4/3} - \frac{41}{10}k$ ($k \geq 25^3$)."
        ),
    ]

    for x0, fc, ec, title, body in pillars:
        box = patches.FancyBboxPatch(
            (x0, 0.16), 3.68, 4.20,
            boxstyle="round,pad=0.05,rounding_size=0.14",
            facecolor=fc, edgecolor=ec, linewidth=1.6
        )
        ax.add_patch(box)
        hdr = patches.FancyBboxPatch(
            (x0, 3.64), 3.68, 0.72,
            boxstyle="round,pad=0.05,rounding_size=0.12",
            facecolor=ec, edgecolor=ec, linewidth=1.0
        )
        ax.add_patch(hdr)
        ax.text(x0 + 1.84, 4.00, title, ha="center", va="center",
                fontsize=8.7, fontweight="bold", color="white")
        ax.text(x0 + 0.13, 3.46, body, ha="left", va="top",
                fontsize=7.3, color="#1A202C", linespacing=1.42)

    for ax_x in (3.96, 8.00):
        ax.annotate(
            "", xy=(ax_x + 0.25, 2.25), xytext=(ax_x - 0.01, 2.25),
            arrowprops=dict(arrowstyle="-|>", color="#4A5568", lw=1.8, mutation_scale=13)
        )

    plt.tight_layout(pad=0.2)
    fig.savefig(OUT / "fig1_signed_brouwer_architecture.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, ax = plt.subplots(figsize=(9.2, 5.1), dpi=300)

    ks = np.logspace(0.5, 4.25, 400)
    ky_fan = ks * (ks + 1) / 2.0
    c_univ_asym = 0.75 * ((25.0 / 2.0) ** (1.0 / 3.0))
    univ_asym = c_univ_asym * (ks ** (4.0 / 3.0))
    c_comp = 3.0 / (2.0 ** (7.0 / 3.0))
    comp_ub = c_comp * (ks ** (4.0 / 3.0))
    taylor_asym = 0.5 * (ks ** (4.0 / 3.0))

    ax.loglog(ks, ky_fan, "--", color="#718096", lw=1.8,
              label=r"Naive Ky Fan $L(G^+)+Q(G^-)$ excess: $\binom{k+1}{2} \sim \frac{1}{2}k^2$")
    ax.loglog(ks, univ_asym, "-", color="#2B6CB0", lw=2.3,
              label=r"Theorem 1.1 universal upper bound: $\frac{3}{4}(25/2)^{1/3} k^{4/3} \approx 1.7406\,k^{4/3}$")
    ax.loglog(ks, comp_ub, "-", color="#C53030", lw=2.3,
              label=r"Theorem 1.2 signed-complete upper bound: $\frac{3}{2^{7/3}} k^{4/3} \approx 0.5953\,k^{4/3}$")
    ax.loglog(ks, taylor_asym, ":", color="#2F855A", lw=2.0,
              label=r"Theorem 1.3 asymptotic Taylor lower bound: $\frac{1}{2} k^{4/3}$")

    # Exact Taylor odd prime-power points q = 3, 5, 7, 9, 11, 13, 17, 19, 23
    qs = [3, 5, 7, 9, 11, 13, 17, 19, 23]
    tk = [q * (q * q - q + 1) for q in qs]
    texc = [q * (q - 1) * (q * q - q + 1) / 2.0 for q in qs]
    ax.scatter(tk, texc, s=46, color="#2F855A", edgecolor="white", linewidth=0.8, zorder=6,
               label=r"Exact Taylor unitary two-graphs $\Gamma_q$ ($q = 3, 5, \dots, 23$)")
    for q, xv, yv, ofs in zip(
        [3, 5, 11, 23],
        [tk[0], tk[1], tk[4], tk[8]],
        [texc[0], texc[1], texc[4], texc[8]],
        [(6, -11), (6, -11), (6, -11), (-28, -14)],
    ):
        ax.annotate(f"q={q}", (xv, yv), xytext=ofs, textcoords="offset points",
                    fontsize=7.8, color="#22543D", fontweight="bold")

    # Exact integer t-block anti-balanced signed K_{tb} sequence (b = floor(t^2/2), t = 3..32)
    tb_k, tb_exc = [], []
    for t in range(3, 33):
        b = (t * t) // 2
        k_val = t * b - (t - 1)
        exc_val = (t - 2) * b - (t - 1) * (t - 2) / 2.0
        tb_k.append(k_val)
        tb_exc.append(exc_val)
    ax.loglog(tb_k, tb_exc, "-.", color="#D69E2E", lw=1.9,
              label=r"Exact integer $t$-block $K_{tb}$ ($b=\lfloor t^2/2\rfloor$: $k - O(k^{2/3})$)")

    # Shaded exact exponent band [0.5, 0.5953] k^(4/3)
    ax.fill_between(ks, taylor_asym, comp_ub, color="#38A169", alpha=0.14,
                    label=r"Signed-complete exact constant sandwich $[0.500, 0.5953]\,k^{4/3}$")

    ax.set_xlabel(r"Eigenvalue sum index $k$", fontsize=10.5)
    ax.set_ylabel(r"Signed Brouwer excess $\Delta(k) = S_k(L) - m - \binom{k+1}{2}$", fontsize=10.5)
    ax.set_title(r"Exact $\Theta(k^{4/3})$ Scaling of the Signed Brouwer Excess Across Regimes",
                 fontsize=11.5, fontweight="bold", color="#102542", pad=10)
    ax.set_xlim(3, 18000)
    ax.set_ylim(0.4, 2.0e8)
    ax.grid(True, which="both", alpha=0.5)
    ax.legend(loc="upper left", fontsize=7.8, frameon=True, facecolor="white", framealpha=0.92)

    plt.tight_layout()
    fig.savefig(OUT / "fig2_exponent_scaling_and_sandwich.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=300)

    # Panel (a): Normalized Delta(k) / k^(4/3) for Taylor + Cauchy vertex-deleted trajectories
    c_comp = 3.0 / (2.0 ** (7.0 / 3.0))
    ax1.axhline(c_comp, color="#C53030", lw=2.0, linestyle="--",
                label=r"Signed-complete UB: $3/2^{7/3} \approx 0.5953$")
    ax1.axhline(0.5, color="#2F855A", lw=1.8, linestyle=":",
                label=r"Asymptotic Taylor LB: $1/2 = 0.5000$")
    ax1.axhline(102.0 / 625.0, color="#805AD5", lw=1.6, linestyle="-.",
                label=r"Nagura explicit floor: $102/625 = 0.1632$")

    colors = ["#2B6CB0", "#319795", "#2F855A", "#D69E2E", "#DD6B20"]
    for col, q in zip(colors, [3, 5, 7, 9, 11]):
        r0 = q * q - q + 1
        k_max = q * r0
        k_min = max(1, int(math.ceil(r0 * (r0 - 1) / (2.0 * (q - 1)))) + 1)
        ks_q = np.arange(k_min, k_max + 1)
        excs_q = ks_q * (q - 1) - r0 * (r0 - 1) / 2.0
        ratios = excs_q / (ks_q ** (4.0 / 3.0))
        ax1.plot(ks_q, ratios, lw=1.9, color=col, label=f"Cauchy-deleted $\\Gamma_{{{q}}}$ ($k \\leq {k_max}$)")
        ax1.scatter([k_max], [ratios[-1]], s=34, color=col, edgecolor="white", linewidth=0.6, zorder=5)

    ax1.set_xscale("log")
    ax1.set_xlim(10, 1500)
    ax1.set_ylim(0.0, 0.78)
    ax1.set_xlabel(r"Eigenvalue sum index $k$ (log scale)", fontsize=9.8)
    ax1.set_ylabel(r"Normalized excess $\Delta(k) / k^{4/3}$", fontsize=9.8)
    ax1.set_title("(a) Cauchy-Deleted Taylor Trajectories & Constant Sandwich",
                  fontsize=10.2, fontweight="bold", color="#102542")
    ax1.grid(True, which="both", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=6.5, ncol=2, frameon=True, facecolor="white", framealpha=0.94)

    # Panel (b): Small-k exact landmarks (k = 1..21)
    k_small = np.arange(1, 22)
    # 2-eig signed complete UB
    ub_small = [max(math.sqrt(k * r * (k + r - 1)) - k - r * (r - 1) / 2.0 for r in range(1, 2 * k + 5))
                for k in k_small]
    ax2.plot(k_small, ub_small, "--", color="#C53030", lw=2.0,
             label=r"Signed-complete UB $\max_r(\sqrt{kr(k+r-1)}-k-\binom{r}{2})$")

    # Exact landmarks: k=1 (0), k=2 (sqrt(5)-2), k=3 (3(sqrt(5)-2)), k=4 (1), k=7 (2, 3-block K_9)
    lm_k = [1, 2, 3, 4]
    lm_e = [0.0, math.sqrt(5) - 2.0, 3.0 * (math.sqrt(5) - 2.0), 1.0]
    ax2.scatter(lm_k, lm_e, s=55, color="#2B6CB0", edgecolor="white", linewidth=0.8, zorder=6,
                label=r"Exact small-$k$ landmarks ($k=1$: $0$; $(K_4,e^-)$; Icosa. $K_6$; $3$-block $K_6$)")

    # Cauchy-deleted Taylor q=3 trajectory (k = 11..21: exact excess 2k - 21)
    ks_t3 = np.arange(11, 22)
    ex_t3 = 2 * ks_t3 - 21
    ax2.plot(ks_t3, ex_t3, "-o", color="#2F855A", lw=2.0, markersize=4.5,
             label=r"Cauchy-deleted Taylor $\Gamma_3$ ($2k - 21$, $k = 11,\dots,21$)")

    ax2.annotate(r"$k=1$: $0$", (1, 0.0), xytext=(6, 12), textcoords="offset points", fontsize=7.5, color="#1A365D")
    ax2.annotate(r"$(K_4, e^-)$: $\sqrt{5}-2$", (2, math.sqrt(5) - 2.0), xytext=(14, -12), textcoords="offset points",
                 fontsize=7.3, color="#1A365D", arrowprops=dict(arrowstyle="-", color="#718096", lw=0.7))
    ax2.annotate(r"Icosa. $K_6$", (3, 3.0 * (math.sqrt(5) - 2.0)), xytext=(12, 10), textcoords="offset points",
                 fontsize=7.3, color="#1A365D", arrowprops=dict(arrowstyle="-", color="#718096", lw=0.7))
    ax2.annotate(r"$\Gamma_3$: $+21$", (21, 21), xytext=(-46, -15), textcoords="offset points", fontsize=8.0, fontweight="bold", color="#22543D")

    ax2.set_xlim(0.5, 22.0)
    ax2.set_ylim(-1.0, 24.5)
    ax2.set_xlabel(r"Eigenvalue sum index $k$", fontsize=9.8)
    ax2.set_ylabel(r"Exact Signed Brouwer excess $\Delta(k)$", fontsize=9.8)
    ax2.set_title(r"(b) Small-$k$ Phase Transition ($k=1$ Zero vs. $k \geq 2$ Violations)",
                  fontsize=10.2, fontweight="bold", color="#102542")
    ax2.grid(True, alpha=0.5)
    ax2.legend(loc="upper left", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.92)

    plt.tight_layout()
    fig.savefig(OUT / "fig3_taylor_deletions_and_constant_gap.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"[F42 FIGURES OK] Generated 3 publication-grade figures in {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
