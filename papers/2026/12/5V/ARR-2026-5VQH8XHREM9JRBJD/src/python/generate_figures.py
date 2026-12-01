#!/usr/bin/env python3
"""
generate_figures.py — Generate 3 publication-grade figures for Frontier F43
(ARR-2026-5VQH8XHREM9JRBJD):
  "Refutation, Exact Continuum Excess, and Sharp Diameter Thresholds
   for the Distance Laplacian Brouwer Conjecture"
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
    fig, ax = plt.subplots(figsize=(12.6, 5.4), dpi=300)
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 5.4)
    ax.axis("off")

    ax.text(
        6.3, 5.12,
        "Refutation, Exact Continuum Excess, and Sharp Diameter Thresholds for Distance Laplacian Brouwer",
        ha="center", va="center", fontsize=11.0, fontweight="bold", color="#102542"
    )
    ax.text(
        6.3, 4.80,
        "Resolving Zhou-Wang-Chai (2025) and slashing Huang (AIMS Math. Oct 2026) from cubic O(D^3) into [D^(4/3), D^(3/2)]",
        ha="center", va="center", fontsize=8.3, color="#3A4A5A"
    )

    pillars = [
        (
            0.16, "#FFF5F5", "#C53030",
            "PILLAR 1 — Theorem 1.1\nExact Continuum Refutation",
            r"Path $P_n$ & non-path trees refute" + "\n"
            r"$S_r(D^L) \leq W + \binom{r+2}{3}$ $\forall n \geq 4$." + "\n\n"
            r"$\bullet$ Schur + Graham-Pollak (1971):" + "\n"
            r"  $\Sigma_{i=1}^r \mathrm{Tr}_i^{\downarrow} \leq S_r \leq \Sigma \mathrm{Tr}_i^{\downarrow} + \lambda_1(D)$." + "\n\n"
            r"$\bullet$ Exact cubic excess limit:" + "\n"
            r"  $\frac{3\sqrt{3}-5}{6} n^3 \approx 0.03269\,n^3$" + "\n"
            r"  at $r/n \to \sqrt{3}-1$ ($+19.6\%$ of $W$)." + "\n\n"
            r"$\bullet$ Exact normalized ratio limit:" + "\n"
            r"  $1 + \frac{\sqrt{2}}{2} \approx 1.7071$ at $2-\sqrt{2}$."
        ),
        (
            3.27, "#EBF4FF", "#2B6CB0",
            "PILLAR 2 — Theorem 1.2\nUniversal Corrected Law",
            r"Isometric-Path Wiener Floor:" + "\n"
            r"$W(G) \geq \binom{D+2}{3} + (n-D-1)\lfloor\frac{(D+1)^2}{4}\rfloor$" + "\n"
            r"$\Rightarrow W(G) \geq \frac{1}{6}\,n D^2$ for ALL $G$." + "\n\n"
            r"$\bullet$ Small-$r$ zero-excess law:" + "\n"
            r"  $r \leq D/6 \Rightarrow S_r \leq rDn \leq W(G)$." + "\n\n"
            r"$\bullet$ Threshold decomp. + Kothari-Tudose:" + "\n"
            r"  $r > D/6 \Rightarrow S_r \leq W + D\binom{r+1}{2}$." + "\n\n"
            r"$\Rightarrow S_r(D^L) \leq W(G) + 18\binom{r+2}{3}$" + "\n"
            r"  universally ($C^* \in [1.707, 18]$)."
        ),
        (
            6.38, "#F0FFF4", "#2F855A",
            "PILLAR 3 — Theorem 1.3\nSub-Quadratic Threshold",
            r"$D^L(G) = L(K_n) + \Sigma_{t=2}^D L(G_t)$:" + "\n\n"
            r"$\bullet$ $r \geq 3D-2$: holds $\forall n$!" + "\n\n"
            r"$\bullet$ $1 \leq r \leq 3D-3$: $L(K_n)$ cancels" + "\n"
            r"  $W(G) - \binom{n}{2}$, leaving exact cubic:" + "\n"
            r"  $n(n-1) - 2rn \geq \frac{r(r+1)(3D-5-r)}{3}$." + "\n\n"
            r"$\Rightarrow n \geq \lceil \frac{2}{\sqrt{3}} D^{3/2} \rceil + 3D$ suffices!" + "\n"
            r"  (vs. Huang $\frac{4}{9}(D+1)^3$: $D^3 \to D^{3/2}$)." + "\n"
            r"$\bullet$ $D=3 \Rightarrow n \geq 11$ (was $29$);" + "\n"
            r"  $\Delta = n - k$: $4.3\times$ tighter asymp."
        ),
        (
            9.49, "#FAF5FF", "#6B46C1",
            "PILLAR 4 — Theorem 1.4\nOmega(D^(4/3)) Barrier",
            r"Midpoint-clique path $G(D, a)$:" + "\n"
            r"$P_{D+1}$ with $K_a$ attached at center;" + "\n"
            r"exact $\mathrm{diam}=D$, $\Delta = n-(D-1)$." + "\n\n"
            r"$\bullet$ Exact partition identity:" + "\n"
            r"  $\Sigma_{v\in S}\mathrm{Tr}(v) - W = W(S) - W(T)$." + "\n\n"
            r"$\bullet$ Gap $h \sim D^{2/3}$ balances $h D^2$" + "\n"
            r"  against $a h^2 + a^2/2$:" + "\n"
            r"  violates $\forall a \leq (\frac{1}{2}-\varepsilon)D^{4/3}$!" + "\n\n"
            r"$\Rightarrow N_{\mathrm{diam}}(D), N_{\Delta}(k) \in [\frac{1}{2}x^{4/3}, \frac{2}{\sqrt{3}}x^{3/2}]$."
        ),
    ]

    for x0, fc, ec, title, body in pillars:
        box = patches.FancyBboxPatch(
            (x0, 0.16), 2.94, 4.44,
            boxstyle="round,pad=0.04,rounding_size=0.12",
            facecolor=fc, edgecolor=ec, linewidth=1.5
        )
        ax.add_patch(box)
        hdr = patches.FancyBboxPatch(
            (x0, 3.86), 2.94, 0.74,
            boxstyle="round,pad=0.04,rounding_size=0.10",
            facecolor=ec, edgecolor=ec, linewidth=1.0
        )
        ax.add_patch(hdr)
        ax.text(x0 + 1.47, 4.23, title, ha="center", va="center",
                fontsize=8.2, fontweight="bold", color="white")
        ax.text(x0 + 0.10, 3.70, body, ha="left", va="top",
                fontsize=7.0, color="#1A202C", linespacing=1.42)

    plt.tight_layout(pad=0.2)
    fig.savefig(OUT / "fig1_distance_laplacian_architecture.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def path_exact_curves(n: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    idx = np.arange(n, dtype=np.int64)
    D = np.abs(idx[:, None] - idx[None, :])
    Tr = D.sum(axis=1)
    W = int(Tr.sum()) // 2
    DL = np.diag(Tr) - D
    evals = np.sort(np.linalg.eigvalsh(DL.astype(float)))[::-1]
    csum = np.cumsum(evals)[:-1]
    tr_csum = np.cumsum(np.sort(Tr)[::-1])[:-1]
    rs = np.arange(1, n, dtype=float)
    b3 = rs * (rs + 1.0) * (rs + 2.0) / 6.0
    alphas = rs / n
    exc_n3 = (csum - W - b3) / (n ** 3)
    schur_n3 = (tr_csum - W - b3) / (n ** 3)
    ratio = (csum - W) / b3
    return alphas, exc_n3, schur_n3, ratio


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.65), dpi=300)

    # Panel (a): Normalized cubic excess (S_r(D^L(P_n)) - W - C(r+2,3)) / n^3 vs alpha = r/n
    a_cont = np.linspace(0.01, 1.0, 500)
    f_cont = -(a_cont ** 3) / 12.0 - (a_cont ** 2) / 4.0 + a_cont / 2.0 - 1.0 / 6.0
    ax1.axhline(0.0, color="#4A5568", lw=1.0, linestyle="-")
    ax1.plot(a_cont, f_cont, "-", color="#102542", lw=2.4,
             label=r"Exact continuum limit $F(\alpha) = -\frac{\alpha^3}{12}-\frac{\alpha^2}{4}+\frac{\alpha}{2}-\frac{1}{6}$")

    for col, n in zip(["#D69E2E", "#319795", "#2B6CB0", "#C53030"], [20, 40, 80, 160]):
        al, ex, sc, _ = path_exact_curves(n)
        ax1.plot(al, ex, "--", lw=1.5, color=col, label=f"Exact spectrum $P_{{{n}}}$")
        if n == 160:
            ax1.plot(al, sc, ":", lw=1.6, color="#718096", label=r"Schur diag. LB $P_{160}$")

    a_star = math.sqrt(3.0) - 1.0
    f_star = (3.0 * math.sqrt(3.0) - 5.0) / 6.0
    ax1.scatter([a_star], [f_star], s=55, color="#C53030", edgecolor="white", linewidth=0.9, zorder=7)
    ax1.annotate(
        r"Peak: $\alpha^*=\sqrt{3}-1 \approx 0.732$" + "\n" + r"$F(\alpha^*)=\frac{3\sqrt{3}-5}{6} \approx 0.03269$",
        (a_star, f_star), xytext=(-140, 18), textcoords="offset points",
        fontsize=7.6, fontweight="bold", color="#9B2C2C",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#FEB2B2", alpha=0.95),
        arrowprops=dict(arrowstyle="->", color="#9B2C2C", lw=1.0)
    )
    ax1.set_xlim(0.25, 1.0)
    ax1.set_ylim(-0.08, 0.062)
    ax1.set_xlabel(r"Normalized index $\alpha = r / n$", fontsize=9.8)
    ax1.set_ylabel(r"Normalized cubic excess $\Delta(P_n; r) / n^3$", fontsize=9.8)
    ax1.set_title("(a) Exact Continuum Cubic Excess on Paths $P_n$",
                  fontsize=10.3, fontweight="bold", color="#102542")
    ax1.grid(True, alpha=0.5)
    ax1.legend(loc="lower right", fontsize=7.0, frameon=True, facecolor="white", framealpha=0.93)

    # Panel (b): Normalized ratio (S_r(D^L(P_n)) - W(P_n)) / C(r+2, 3) vs alpha = r/n
    a_r = np.linspace(0.40, 1.0, 400)
    r_cont = 3.0 / (a_r ** 2) - 1.5 / a_r + 0.5 - 1.0 / (a_r ** 3)
    ax2.axhline(1.0, color="#2F855A", lw=1.6, linestyle="--",
                label=r"Zhou-Wang-Chai (2025) conjectured ceiling ($C = 1$)")
    ax2.plot(a_r, r_cont, "-", color="#102542", lw=2.4,
             label=r"Continuum limit $\frac{3}{\alpha^2}-\frac{3}{2\alpha}+\frac{1}{2}-\frac{1}{\alpha^3}$")

    for col, n in zip(["#D69E2E", "#319795", "#2B6CB0", "#C53030"], [20, 40, 80, 160]):
        al, _, _, rat = path_exact_curves(n)
        mask = al >= 0.40
        ax2.plot(al[mask], rat[mask], "--", lw=1.5, color=col, label=f"Exact spectrum $P_{{{n}}}$")

    a_rstar = 2.0 - math.sqrt(2.0)
    r_star = 1.0 + math.sqrt(2.0) / 2.0
    ax2.scatter([a_rstar], [r_star], s=55, color="#C53030", edgecolor="white", linewidth=0.9, zorder=7)
    ax2.annotate(
        r"Peak: $\alpha^{**}=2-\sqrt{2} \approx 0.586$" + "\n" + r"$C_{\mathrm{path}}=1+\frac{\sqrt{2}}{2} \approx 1.7071$",
        (a_rstar, r_star), xytext=(28, 16), textcoords="offset points",
        fontsize=7.6, fontweight="bold", color="#9B2C2C",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#FEB2B2", alpha=0.95),
        arrowprops=dict(arrowstyle="->", color="#9B2C2C", lw=1.0)
    )
    ax2.set_xlim(0.40, 1.0)
    ax2.set_ylim(0.0, 2.15)
    ax2.set_xlabel(r"Normalized index $\alpha = r / n$", fontsize=9.8)
    ax2.set_ylabel(r"Normalized excess ratio $(S_r - W) / \binom{r+2}{3}$", fontsize=9.8)
    ax2.set_title(r"(b) Path Excess Ratio vs. Conjectured Constant $C = 1$",
                  fontsize=10.3, fontweight="bold", color="#102542")
    ax2.grid(True, alpha=0.5)
    ax2.legend(loc="lower left", fontsize=7.0, frameon=True, facecolor="white", framealpha=0.93)

    plt.tight_layout()
    fig.savefig(OUT / "fig2_path_continuum_and_ratio.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig3() -> None:
    fig, ax = plt.subplots(figsize=(9.4, 5.2), dpi=300)

    Ds = np.arange(2, 201)
    huang = np.array([(4 * (int(D) + 1) ** 3 + 8) // 9 for D in Ds], dtype=float)
    n_formula = []
    for D in Ds:
        target_4D3 = 4 * int(D) ** 3
        s_ceil = math.isqrt((target_4D3 + 2) // 3)
        while 3 * s_ceil * s_ceil < target_4D3:
            s_ceil += 1
        while s_ceil > 0 and 3 * (s_ceil - 1) * (s_ceil - 1) >= target_4D3:
            s_ceil -= 1
        n_formula.append(s_ceil + 3 * int(D))
    n_formula = np.array(n_formula, dtype=float)

    # Exact polynomial threshold n_exact(D)
    n_exact = []
    for D in Ds:
        D_i = int(D)
        req = 1
        for r in range(1, 3 * D_i - 2):
            g3 = r * (r + 1) * (3 * D_i - 5 - r)
            rhs = 9 * (2 * r + 1) ** 2 + 12 * g3
            if rhs <= 0:
                n_r = 1
            else:
                sq = math.isqrt(rhs)
                if sq * sq < rhs:
                    sq += 1
                n_r = (3 * (2 * r + 1) + sq + 5) // 6
                while 3 * n_r * (n_r - 1) - 6 * r * n_r < g3:
                    n_r += 1
                while n_r > 1 and 3 * (n_r - 1) * (n_r - 2) - 6 * r * (n_r - 1) >= g3:
                    n_r -= 1
            if n_r > req:
                req = n_r
        n_exact.append(req)
    n_exact = np.array(n_exact, dtype=float)

    # Midpoint-clique G(D, a) exact pure-diagonal lower bound on even D in [10, 200]
    D_ev = np.arange(10, 201, 2)
    n_mc = []
    for D in D_ev:
        M = int(D) // 2
        best_a = 0
        for h in range(1, M):
            p = M - h
            C = (2 * h - 1) * p * p - p - (h * (2 * h + 1) * (2 * h + 2)) // 3
            if C <= 0:
                continue
            B = 2 * h * h + 6 * h + 1
            a_max = (math.isqrt(B * B + 8 * C) - B) // 2
            while a_max > 0 and (a_max * (a_max - 1)) // 2 + a_max * (h * h + 3 * h + 1) >= C:
                a_max -= 1
            if a_max > best_a:
                best_a = a_max
        n_mc.append(int(D) + 1 + best_a)
    n_mc = np.array(n_mc, dtype=float)

    asym_lb = 0.5 * (Ds.astype(float) ** (4.0 / 3.0))
    linear_path = Ds.astype(float) + 1.0

    ax.loglog(Ds, huang, "--", color="#718096", lw=2.0,
              label=r"Huang (AIMS Math. Oct 2026) cubic UB: $\lceil \frac{4}{9}(D+1)^3 \rceil$ (slope $3$)")
    ax.loglog(Ds, n_formula, "-", color="#2B6CB0", lw=2.2,
              label=r"Theorem 1.3(b) explicit UB: $\lceil \frac{2}{\sqrt{3}} D^{3/2} \rceil + 3D$ (slope $3/2$)")
    ax.loglog(Ds, n_exact, ":", color="#1A365D", lw=2.0,
              label=r"Theorem 1.3(b) exact polynomial UB $n_{\mathrm{exact}}(D)$ ($D=2\Rightarrow 6$, $D=3\Rightarrow 11$)")
    ax.loglog(D_ev, n_mc, "-", color="#6B46C1", lw=2.3,
              label=r"Theorem 1.4 exact Schur-diag. counterexamples $P_{D+1} \oplus_{\mathrm{mid}} K_a$ (slope $4/3$)")
    ax.loglog(Ds, asym_lb, "-.", color="#9F7AEA", lw=1.6,
              label=r"Theorem 1.4 asymptotic lower bound: $\frac{1}{2} D^{4/3}$")
    ax.loglog(Ds, linear_path, ":", color="#D69E2E", lw=1.7,
              label=r"Linear path baseline $P_{D+1}$ ($n = D + 1$, slope $1$)")

    # Shaded exact threshold window between Theorem 1.4 and Theorem 1.3(b)
    n_ex_ev = n_exact[D_ev - 2]
    ax.fill_between(D_ev, n_mc, n_ex_ev, color="#805AD5", alpha=0.14,
                    label=r"Tightened diameter threshold window $N_{\mathrm{diam}}(D) \in [\Omega(D^{4/3}), O(D^{3/2})]$")

    # Landmark callouts (placed cleanly in open white space with white boxes)
    ax.scatter([3, 3, 100, 100], [11, 29, 1351, 457912], s=42, color=["#2B6CB0", "#718096", "#2B6CB0", "#718096"], zorder=7)
    ax.annotate(r"$D=3$: $11$ (vs. $29$)", (3, 11), xytext=(14, -22), textcoords="offset points",
                fontsize=7.6, fontweight="bold", color="#1A365D",
                bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#BEE3F8", alpha=0.95),
                arrowprops=dict(arrowstyle="->", color="#1A365D", lw=0.85))
    ax.annotate(r"$D=100$: $1{,}351$ (vs. $457{,}912$; $339\times$ tighter!)", (100, 1351),
                xytext=(-215, 28), textcoords="offset points", fontsize=7.6, fontweight="bold", color="#1A365D",
                bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#BEE3F8", alpha=0.95),
                arrowprops=dict(arrowstyle="->", color="#1A365D", lw=0.9))

    ax.set_xlabel(r"Graph diameter $D$", fontsize=10.5)
    ax.set_ylabel(r"Critical graph order $n$", fontsize=10.5)
    ax.set_title(r"Distance Laplacian Brouwer Diameter Threshold: Slashing $O(D^3)$ into $[\frac{1}{2} D^{4/3}, \frac{2}{\sqrt{3}} D^{3/2}]$",
                 fontsize=11.0, fontweight="bold", color="#102542", pad=10)
    ax.set_xlim(2, 220)
    ax.set_ylim(2, 6e6)
    ax.grid(True, which="both", alpha=0.5)
    ax.legend(loc="upper left", fontsize=7.5, frameon=True, facecolor="white", framealpha=0.93)

    plt.tight_layout()
    fig.savefig(OUT / "fig3_diameter_threshold_sandwich.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"[F43 FIGURES OK] Generated 3 publication-grade figures in {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
