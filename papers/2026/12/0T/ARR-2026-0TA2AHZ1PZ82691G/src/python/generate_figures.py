#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade 300-DPI figures for Frontier F39
(ARR-2026-0TA2AHZ1PZ82691G).
"""
from __future__ import annotations

import cmath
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
    "legend.fontsize": 7.6,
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
        "Complete Classification of Vertex Sedentariness for All Strongly Regular Graphs",
        ha="center", va="center", fontsize=12.0, fontweight="bold", color="#102542"
    )
    ax.text(
        5.8, 4.16,
        "Monic-trinomial algebraic integers, 2-adic parity obstruction, and exact spectral lower bounds across primitive & imprimitive SRGs",
        ha="center", va="center", fontsize=8.4, color="#3A4A5A"
    )

    pillars = [
        (
            0.22, "#EBF4FF", "#2B6CB0",
            "PILLAR 1 — Theorem 1.1\nMonic-Trinomial Unit-Circle Dichotomy",
            r"$P(z) = z^b + f z^a + g \in \mathbb{Z}[z]$ ($f,g \geq 1, 0<a<b$)." + "\n"
            r"For $z \in \mathbb{T}$, both $z$ and $\bar{z}=z^{-1}$ are algebraic" + "\n"
            r"integers $\Rightarrow A = \frac{1-f^2-g^2}{fg} \in \{-2, -1\}$." + "\n\n"
            r"Unit-circle root exists iff ($d=\gcd(a,b)$):" + "\n"
            r"$\bullet$ $f=g=1$ and $3 \mid (a'+b')$ ($z^{2d}+z^d+1=0$)" + "\n"
            r"$\bullet$ $g=f+1$ and $a', b'$ both odd ($z^d+1=0$)" + "\n"
            r"$\bullet$ $f=g+1$ and $a'$ odd, $b'$ even ($z^d+1=0$)" + "\n\n"
            r"All $|f-g|\geq 2$ and $f=g\geq 2$: NEVER vanish on $\mathbb{T}$."
        ),
        (
            4.06, "#FFF5F5", "#C53030",
            "PILLAR 2 — Theorem 1.2\nComplete SRG Sedentariness Classification",
            r"Primitive SRGs ($0 < \mu < k$):" + "\n"
            r"$X$ sedentary $\Leftrightarrow$ $X$ is integral" + "\n"
            r"$\bullet$ Non-square conference: Kronecker $\Rightarrow \sigma=0$." + "\n"
            r"$\bullet$ Integral ($|f-g|=1$): complement duality forces" + "\n"
            r"  $r+s=-1$, $n=4r^2+4r+2$, $a=2r+1$ odd," + "\n"
            r"  $b=2r^2+2r+1$ (odd, $f=g+1$) or $2(r+1)^2$" + "\n"
            r"  (even, $g=f+1$) $\Rightarrow$ EXACT parity clash." + "\n\n"
            r"Imprimitive SRGs:" + "\n"
            r"$\bullet$ $K_{t\times m}$ sedentary $\Leftrightarrow \neg(m=2\ \mathrm{and}\ t\ \mathrm{even})$." + "\n"
            r"$\bullet$ $tK_m$ sedentary $\Leftrightarrow m \geq 3$ ($\sigma=(m-2)/m$)."
        ),
        (
            7.90, "#F0FFF4", "#2F855A",
            "PILLAR 3 — Theorem 1.3\nExact Constants & Sharp Lower Bounds",
            r"Exact closed-form sedentariness $\sigma(X)=\inf_t |U(t)_{uu}|$:" + "\n"
            r"$\bullet$ Integral conference ($n=m^2$): $\sigma(X) = 1/n$." + "\n"
            r"  (Paley $P(q^2)$, odd prime power $q$; Peisert $P^*(q^2)$, $p\equiv 3\ (\mathrm{mod}\ 4)$)" + "\n"
            r"$\bullet$ Odd cocktail party ($K_{t\times 2}$): $\sigma = 2/n = 1/t$." + "\n"
            r"$\bullet$ Dominant gap $|f-g|\geq 2$: $\sigma \geq (|f-g|-1)/n$" + "\n"
            r"  with exact iff criterion for equality." + "\n\n"
            r"Critical $|f-g|=1$ ($n=4r^2+4r+2$, Petersen $r=1$):" + "\n"
            r"$\frac{1}{10\,n(n-1)} < \sigma(X) < \frac{14}{n(n-1)}$" + "\n"
            r"Exact quadratic scaling $\sigma(X) = \Theta(n^{-2})$."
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
            ha="left", va="top", fontsize=7.25, color="#1A202C", linespacing=1.42
        )

    fig.tight_layout(pad=0.25)
    fig.savefig(FIG_DIR / "fig1_srg_sedentariness_classification_map.png", dpi=300)
    plt.close(fig)


def u_return_abs(t_arr: np.ndarray, n: int, k: float, r: float, s: float, f: int, g: int) -> np.ndarray:
    amp = (np.exp(1j * t_arr * k) + f * np.exp(1j * t_arr * r) + g * np.exp(1j * t_arr * s)) / n
    return np.abs(amp)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5), dpi=300)

    # Panel (a): Return amplitude |U(t)_{uu}| on primitive SRGs (integral vs non-integral conference)
    ts = np.linspace(0, 2 * math.pi, 4000)
    x = ts / math.pi

    y_clebsch = u_return_abs(ts, 16, 5, 1, -3, 10, 5)
    y_paley9 = u_return_abs(ts, 9, 4, 1, -2, 4, 4)
    y_pet = u_return_abs(ts, 10, 3, 1, -2, 5, 4)
    # Non-integral conference Paley(5) = C_5 (over [0, 2pi] and note inf = 0 on R; plot up to 2pi)
    s5 = math.sqrt(5.0)
    y_c5 = u_return_abs(ts, 5, 2, (-1 + s5) / 2, (-1 - s5) / 2, 2, 2)

    ax1.plot(x, y_clebsch, "-", color="#2F855A", lw=1.6, label=r"Clebsch $n=16$ (exact $\sigma = 1/4$)")
    ax1.plot(x, y_paley9, "-", color="#2B6CB0", lw=1.6, label=r"Paley(9) $n=9$ (exact $\sigma = 1/9$)")
    ax1.plot(x, y_pet, "-", color="#DD6B20", lw=1.7, label=r"Petersen $n=10$ ($\sigma \approx 0.0701$)")
    ax1.plot(x, y_c5, "--", color="#C53030", lw=1.35, alpha=0.88, label=r"$C_5=\mathrm{Paley}(5)$ (non-int, $\inf_{\mathbb{R}}=0$)")
    ax1.axhline(1.0 / 9.0, color="#2B6CB0", ls=":", lw=1.0, alpha=0.7)
    ax1.set_xlabel(r"Time $t / \pi$")
    ax1.set_ylabel(r"Return amplitude $|U(t)_{uu}|$")
    ax1.set_xlim(0, 2.0)
    ax1.set_ylim(-0.02, 1.18)
    ax1.set_title("(a) Primitive SRGs: Integral Positivity vs. Non-Integral $C_5$", fontweight="bold", color="#102542")
    ax1.grid(True, ls="--", alpha=0.32)
    ax1.legend(loc="upper center", fontsize=6.9, ncol=2, frameon=True, framealpha=0.95)

    # Panel (b): Imprimitive Cocktail Party Parity Dichotomy K_{t x 2}
    ts2 = np.linspace(0, math.pi, 3000)
    x2 = ts2 / math.pi
    y_k3 = u_return_abs(ts2, 6, 4, 0, -2, 3, 2)
    y_k5 = u_return_abs(ts2, 10, 8, 0, -2, 5, 4)
    y_k4 = u_return_abs(ts2, 8, 6, 0, -2, 4, 3)
    y_k6 = u_return_abs(ts2, 12, 10, 0, -2, 6, 5)

    ax2.plot(x2, y_k3, "-", color="#2F855A", lw=1.9, label=r"Odd $K_{3\times 2}$ ($n=6$, exact $\sigma = 1/3$)")
    ax2.plot(x2, y_k5, "-", color="#2B6CB0", lw=1.8, label=r"Odd $K_{5\times 2}$ ($n=10$, exact $\sigma = 1/5$)")
    ax2.plot(x2, y_k4, "--", color="#C53030", lw=1.8, label=r"Even $K_{4\times 2}$ ($n=8$, double zero at $\pi/2$)")
    ax2.plot(x2, y_k6, ":", color="#9B2C2C", lw=1.7, label=r"Even $K_{6\times 2}$ ($n=12$, double zero at $\pi/2$)")
    ax2.scatter([0.5], [1.0 / 3.0], color="#2F855A", s=38, zorder=5)
    ax2.scatter([0.5], [1.0 / 5.0], color="#2B6CB0", s=38, zorder=5)
    ax2.scatter([0.5], [0.0], color="#C53030", marker="X", s=60, zorder=6)
    ax2.annotate(
        r"Quadratic zero $(z^2+1)^2 \mid P$" + "\n" + r"for every even $t$",
        xy=(0.5, 0.0), xytext=(0.56, 0.24),
        arrowprops=dict(arrowstyle="->", color="#C53030", lw=1.2),
        fontsize=7.3, fontweight="bold", color="#9B2C2C",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#FFF5F5", edgecolor="#C53030", lw=0.9)
    )
    ax2.set_xlabel(r"Time $t' / \pi$")
    ax2.set_ylabel(r"Return amplitude $|U(t')_{uu}|$")
    ax2.set_xlim(0, 1.0)
    ax2.set_ylim(-0.04, 1.05)
    ax2.set_title(r"(b) Cocktail Party Parity Dichotomy $K_{t\times 2}$", fontweight="bold", color="#102542")
    ax2.grid(True, ls="--", alpha=0.32)
    ax2.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.95)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig2_return_amplitude_profiles.png", dpi=300)
    plt.close(fig)


def min_trinomial_abs(a: int, b: int, f: int, g: int, samples: int = 80000) -> float:
    th = np.linspace(0, 2 * math.pi, samples, endpoint=False)
    vals = np.abs(np.exp(1j * b * th) + f * np.exp(1j * a * th) + g)
    idx = int(np.argmin(vals))
    best_th = float(th[idx])
    lo = best_th - 2 * math.pi / samples
    hi = best_th + 2 * math.pi / samples
    gr = (math.sqrt(5) - 1) / 2
    for _ in range(60):
        c = hi - gr * (hi - lo)
        d = lo + gr * (hi - lo)
        fc = abs(cmath.exp(1j * b * c) + f * cmath.exp(1j * a * c) + g)
        fd = abs(cmath.exp(1j * b * d) + f * cmath.exp(1j * a * d) + g)
        if fc < fd:
            hi = d
        else:
            lo = c
    mid = (lo + hi) / 2
    return abs(cmath.exp(1j * b * mid) + f * cmath.exp(1j * a * mid) + g)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.55), dpi=300)

    # Panel (a): Log-log scaling of sigma(X) across the four exact regimes
    # 1. Odd cocktail party K_{t x 2}: n = 2t, exact sigma = 2/n
    ts = np.array([3, 5, 7, 11, 17, 25, 41, 75])
    ns_ck = 2 * ts
    sig_ck = 2.0 / ns_ck

    # 2. Integral conference n = m^2 (m odd): exact sigma = 1/n
    ms = np.array([3, 5, 7, 9, 11, 13])
    ns_cf = ms ** 2
    sig_cf = 1.0 / ns_cf

    # 3. Family IIIa & IIIb (r = 1..6): n = 4r^2 + 4r + 2
    rs = [1, 2, 3, 4, 5, 6]
    ns_f3 = np.array([4 * r * r + 4 * r + 2 for r in rs], dtype=float)
    sig_IIIa = np.array([
        min_trinomial_abs(2 * r + 1, 2 * r * r + 2 * r + 1, 2 * r * r + 2 * r + 1, 2 * r * (r + 1)) / (4 * r * r + 4 * r + 2)
        for r in rs
    ])
    sig_IIIb = np.array([
        min_trinomial_abs(2 * r + 1, 2 * (r + 1) ** 2, 2 * r * (r + 1), 2 * r * r + 2 * r + 1) / (4 * r * r + 4 * r + 2)
        for r in rs
    ])
    lb_f3 = 1.0 / (10.0 * ns_f3 * (ns_f3 - 1.0))
    asym_f3 = (math.pi ** 2) / (2.0 * ns_f3 * (ns_f3 - 1.0))

    ax1.loglog(ns_ck, sig_ck, "D-", color="#2F855A", lw=1.8, ms=5.2, label=r"Odd cocktail $K_{t\times 2}$ (exact $\sigma = 2/n$)")
    ax1.loglog(ns_cf, sig_cf, "s-", color="#2B6CB0", lw=1.8, ms=5.2, label=r"Integral conference $n=m^2$ (exact $\sigma = 1/n$)")
    ax1.loglog(ns_f3, sig_IIIa, "o-", color="#DD6B20", lw=1.8, ms=5.5, label=r"Family IIIa ($f=g+1$, Petersen $r=1$)")
    ax1.loglog(ns_f3, sig_IIIb, "^-", color="#805AD5", lw=1.8, ms=5.5, label=r"Family IIIb ($g=f+1$, $L(K_5)$ $r=1$)")
    ax1.loglog(ns_f3, asym_f3, "--", color="#4A5568", lw=1.2, label=r"Asymptotic $\pi^2 / (2n(n-1))$")
    ax1.loglog(ns_f3, lb_f3, ":", color="#C53030", lw=1.7, label=r"Proved lower bound $1/(10n(n-1))$")
    ax1.set_xlabel(r"Vertex count $n$")
    ax1.set_ylabel(r"Sedentariness constant $\sigma(X) = \inf_{t\in\mathbb{R}} |U(t)_{uu}|$")
    ax1.set_title(r"(a) Universal Spectral Decay Regimes ($\Theta(n^{-1})$ vs. $\Theta(n^{-2})$)", fontweight="bold", color="#102542")
    ax1.grid(True, which="both", ls="--", alpha=0.28)
    ax1.legend(loc="lower left", fontsize=6.7, frameon=True, framealpha=0.95)

    # Panel (b): Zero-Float Verification Census (Suite 1 & Suite 2)
    s1 = DATA["suite1_primitive_integral_srg_catalog"]
    labels = [
        "Gap >= 2\n(tight bound)",
        "Gap >= 2\n(strict >)",
        "Family III\n(|f-g|=1)",
        "Integral Conf\n(f=g, n=m^2)",
        "Counter-\nexamples",
    ]
    tight = s1["dominant_multiplicity_exact_bound_attained"]
    strict_gap = s1["dominant_multiplicity_gap_ge_2"] - tight
    fam3 = s1["family_IIIa_f_eq_g_plus_1"] + s1["family_IIIb_g_eq_f_plus_1"]
    conf = s1["integral_conference_f_eq_g"]
    ce = s1["unit_circle_root_counterexamples"]
    counts = [tight, strict_gap, fam3, conf, ce]
    colors = ["#2F855A", "#2B6CB0", "#DD6B20", "#805AD5", "#C53030"]

    x = np.arange(len(labels))
    bars = ax2.bar(x, [max(c, 0) for c in counts], width=0.58, color=colors, edgecolor="#1A202C", lw=0.9)
    for bar, c in zip(bars, counts):
        y_pos = c + 90 if c > 0 else 80
        ax2.text(
            bar.get_x() + bar.get_width() / 2, y_pos, f"{c:,}",
            ha="center", va="bottom", fontsize=8.0, fontweight="bold",
            color="#9B2C2C" if c == 0 else "#1A202C"
        )
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=7.5)
    ax2.set_ylabel(r"Audited feasible parameter sets ($n \leq 1{,}500$)")
    ax2.set_ylim(0, max(counts) * 1.18)
    ax2.set_title(r"(b) Census of 4,974 Feasible Integral SRG Sets (0 Failures)", fontweight="bold", color="#102542")
    ax2.grid(axis="y", ls="--", alpha=0.35)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig3_spectral_scaling_and_catalog.png", dpi=300)
    plt.close(fig)


def main() -> int:
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"[F39 FIGURES OK] Generated 3 publication-grade figures in {FIG_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
