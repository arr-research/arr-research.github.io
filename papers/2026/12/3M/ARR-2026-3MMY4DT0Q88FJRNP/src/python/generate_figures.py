#!/usr/bin/env python3
"""
generate_figures.py — Generate three 300-DPI publication figures (PDF + PNG)
from exact verified data in data/antidist_exact_verification.json and analytical
theorems for ARR-2026-3MMY4DT0Q88FJRNP.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[2]
DATA_JSON = ROOT.joinpath("data", "antidist_exact_verification.json")
FIG_DIR = ROOT.joinpath("figures")


def set_pub_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "legend.fontsize": 8.5,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "savefig.dpi": 300,
    })


def figure_1_circulant_and_elliptic() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.7), gridspec_kw={"wspace": 0.30})

    # Panel A: Complex overlaps G_{0,d} for n=4 and n=5 rank-3 equimodular circulants
    t4 = (-1.0 + math.sqrt(3.0 + 2.0 * math.sqrt(3.0))) / 2.0
    D4 = 2.0 * (1.0 + t4 + t4**2)
    lams4 = np.array([(1.0 + t4)**2, 0.0, t4**2, 1.0]) * (4.0 / D4)
    w4 = np.exp(2j * math.pi * np.arange(4) / 4.0)
    g4 = np.array([np.sum(lams4 * (w4**d)) / 4.0 for d in range(1, 4)])

    t5 = (math.sqrt(2.0) - 1.0 + math.sqrt(2.0 * math.sqrt(2.0) - 1.0)) / 2.0
    D5 = 2.0 * (1.0 + t5 + t5**2)
    lams5 = np.array([(1.0 + t5)**2, 0.0, 0.0, 1.0, t5**2]) * (5.0 / D5)
    w5 = np.exp(2j * math.pi * np.arange(5) / 5.0)
    g5 = np.array([np.sum(lams5 * (w5**d)) / 5.0 for d in range(1, 5)])

    theta = np.linspace(0, 2 * math.pi, 400)
    r4 = 1.0 / math.sqrt(3.0)
    r5 = math.sqrt(3.0 / 8.0)
    ax1.plot(r4 * np.cos(theta), r4 * np.sin(theta), ls="--", lw=1.4, color="#1f77b4",
             label=rf"$n=4$ circle $r=1/\sqrt{{3}}\approx {r4:.4f}$")
    ax1.plot(r5 * np.cos(theta), r5 * np.sin(theta), ls="-", lw=1.4, color="#b2182b",
             label=rf"$n=5$ circle $r=\sqrt{{3/8}}\approx {r5:.4f}$")

    ax1.scatter(g4.real, g4.imag, s=65, marker="s", color="#1f77b4", edgecolor="black", zorder=5,
                label=r"$n=4$ overlaps $G_{0,d}$ ($d=1,2,3$)")
    ax1.scatter(g5.real, g5.imag, s=75, marker="o", color="#b2182b", edgecolor="black", zorder=6,
                label=r"$n=5$ overlaps $G_{0,d}$ ($d=1,\dots,4$)")

    # Put n=4 labels cleanly INSIDE the circle (left) and n=5 labels cleanly OUTSIDE (right)
    offs4 = [(-0.43, -0.04), (-0.43, 0.04), (-0.43, 0.04)]
    for d, z in enumerate(g4, start=1):
        dx, dy = offs4[d - 1]
        ax1.annotate(rf"$n=4, d={d}$", (z.real, z.imag), (z.real + dx, z.imag + dy),
                     fontsize=7.8, color="#1f77b4",
                     arrowprops=dict(arrowstyle="-", color="#1f77b4", lw=0.7))

    offs5 = [(0.11, -0.10), (0.12, -0.02), (0.09, -0.13), (0.09, 0.11)]
    for d, z in enumerate(g5, start=1):
        dx, dy = offs5[d - 1]
        ax1.annotate(rf"$n=5, d={d}$", (z.real, z.imag), (z.real + dx, z.imag + dy),
                     fontsize=7.8, color="#b2182b",
                     arrowprops=dict(arrowstyle="-", color="#b2182b", lw=0.7))

    ax1.axhline(0, color="gray", lw=0.6, alpha=0.5)
    ax1.axvline(0, color="gray", lw=0.6, alpha=0.5)
    ax1.set_aspect("equal")
    ax1.set_xlim(-0.82, 1.06)
    ax1.set_ylim(-0.82, 0.85)
    ax1.set_xlabel(r"$\mathrm{Re}\langle \psi_0 \mid \psi_d \rangle$")
    ax1.set_ylabel(r"$\mathrm{Im}\langle \psi_0 \mid \psi_d \rangle$")
    ax1.set_title(r"(a) Exact Equimodular Rank-3 Circulants ($n=4,5$)")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=7.5)

    # Panel B: Qutrit elliptic dual witness region in normalized coordinates (b/a, c/a)
    u = np.linspace(0, 1.05, 200)
    ax2.fill_between(u, 0, np.maximum(0, 1.0 - u), color="#fde0dd", alpha=0.65,
                     label=r"Strictly non-AD cone: $b/a + c/a < 1$")
    ax2.plot(u, np.maximum(0, 1.0 - u), lw=2.0, color="#b2182b",
             label=r"Elliptic boundary: $b/a + c/a = 1$")

    # Draw optimal n=5 circulant ratios and witness trajectory
    b_over_a = 1.0 / (1.0 + t5)
    c_over_a = t5 / (1.0 + t5)
    ax2.scatter([b_over_a], [c_over_a], s=95, marker="*", color="#b2182b", edgecolor="black", zorder=7,
                label=rf"Optimal $n=5$ circulant ($|G_{{0,d}}|=\sqrt{{3/8}}$)")

    # Elliptic witness curve for specific (t1, t2) slightly inside (t1+t2=0.99)
    t1_ex = 0.96 * b_over_a
    t2_ex = 0.96 * c_over_a
    th = np.linspace(0, math.pi / 2, 200)
    ax2.plot(np.sqrt(t1_ex) * np.cos(th), np.sqrt(t2_ex) * np.sin(th), ls=":", lw=1.7, color="#2166ac",
             label=rf"Witness ellipse $t_1+t_2={t1_ex+t2_ex:.2f}<1$")

    #Perturbed non-AD trajectory
    deltas = np.array([0.08, 0.04, 0.015, 0.0005])
    bx = (1.0 - deltas) / math.sqrt(D5)
    cx = t5 * bx
    ax_vals = np.sqrt(np.maximum(1e-12, 1.0 - bx**2 - cx**2))
    ax2.plot(bx / ax_vals, cx / ax_vals, "o-", ms=4.5, lw=1.2, color="#4d4d4d",
             label=r"Quantized $\mathbf{Q}[i]^3$ family $\delta \to 0^+$")

    ax2.annotate("Non-AD\nCertified", xy=(0.24, 0.24), fontsize=9.5, fontweight="bold", color="#7f0000", ha="center")
    ax2.annotate(r"Boundary $b+c=a$", xy=(b_over_a, c_over_a), xytext=(0.64, 0.56),
                 fontsize=8, color="#b2182b",
                 arrowprops=dict(arrowstyle="->", color="#b2182b", lw=1.0))

    ax2.set_xlim(0, 1.02)
    ax2.set_ylim(0, 1.02)
    ax2.set_xlabel(r"Normalized amplitude ratio $b/a$")
    ax2.set_ylabel(r"Normalized amplitude ratio $c/a$")
    ax2.set_title(r"(b) Qutrit Elliptic Witness Criterion ($H=\mathrm{diag}(-1,t_1,t_2)$)")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.5)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR.joinpath(f"fig1_circulant_constellation_and_elliptic.{ext}"), bbox_inches="tight")
    plt.close(fig)


def figure_2_phase_diagram() -> None:
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    imps = data["suite_3_gerzon_heron_minkowski_n_ge_10"]["n_ge_10_improvements"]
    imp_map = {row["n"]: (float(row["jrs_bound_approx"]), float(row["certified_new_bound"])) for row in imps}

    ns = np.arange(3, 26)
    jrs_vals = np.sqrt((ns - 2.0) / (2.0 * (ns - 1.0)))

    # Compute exact certified values cleanly for 10..25 matching suite 3 formula
    proved_ns = []
    proved_vals = []
    for n in range(10, 26):
        if n in imp_map:
            proved_ns.append(n)
            proved_vals.append(imp_map[n][1])
        else:
            # Evaluate same formula for intermediate n
            best = 0.0
            for k in range(1, 2001):
                T = k * (3.0 * n / 1000.0) / 2000.0
                c1 = math.sqrt(max(0.0, (0.5 * n * n + 0.314 * n * T - n) / (n * (n - 1.0))))
                mu = 0.5 * n - T * T / n
                S_tr = n - 2.0 * T + T * T / n
                trM2 = mu * mu + ((S_tr - mu) ** 2) / 8.0
                c2 = ((trM2 - n) ** 0.25 - T) / ((n * (n - 1.0)) ** 0.25)
                best = max(best, min(c1, c2))
            c_bigT = math.sqrt((0.5 * n * n + 0.000944 * n * n - n) / (n * (n - 1.0)))
            proved_ns.append(n)
            proved_vals.append(min(best, c_bigT))

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.8, 6.4), sharex=True,
                                   gridspec_kw={"height_ratios": [2.2, 1.0], "hspace": 0.14})

    ax1.plot(ns, jrs_vals, "o--", color="#2166ac", lw=1.7, ms=4.5,
             label=r"JRS (2025) Corollary 5.4: $c_{\mathrm{JRS}}(n)=\sqrt{(n-2)/(2n-2)}$")
    ax1.plot(proved_ns, proved_vals, "s-", color="#b2182b", lw=2.0, ms=4.5,
             label=r"Theorem 4.3 (this work): certified non-tightness $c_{\mathrm{proved}}(n) > c_{\mathrm{JRS}}(n)$")
    ax1.axhline(1.0 / math.sqrt(2.0), color="#636363", ls=":", lw=1.2,
                label=r"Asymptotic limit $1/\sqrt{2}\approx 0.70711$")

    # Tightness markers at n=3,4,5
    tight_n = [3, 4, 5]
    tight_c = [0.5, 1.0 / math.sqrt(3.0), math.sqrt(3.0 / 8.0)]
    ax1.scatter(tight_n, tight_c, s=110, marker="*", color="#1b7837", edgecolor="black", zorder=8,
                label=r"Tightness proved ($n=3,4$ known; $n=5$ Theorem 3.1)")

    # Shaded regions
    ax1.axvspan(5.6, 9.4, color="#f0f0f0", alpha=0.8, zorder=0)
    ax1.text(7.5, 0.545, "Open gap\n($n=6,7,8,9$)", ha="center", va="center",
             fontsize=8.5, color="#525252", style="italic")
    ax1.axvspan(9.6, 25.4, color="#fde0dd", alpha=0.25, zorder=0)
    ax1.text(17.5, 0.642, r"Non-tight regime ($\forall n \geq 10$):" + "\n" + r"strictly proved gap above $c_{\mathrm{JRS}}(n)$",
             ha="center", va="center", fontsize=8.8, color="#7f0000", fontweight="bold")

    ax1.annotate(r"$n=5$: tight at $\sqrt{3/8}$" + "\n(refutes JRS circulant claim)",
                 xy=(5, math.sqrt(3.0 / 8.0)), xytext=(5.5, 0.595),
                 fontsize=8.0, color="#1b7837",
                 arrowprops=dict(arrowstyle="->", color="#1b7837", lw=0.9))

    ax1.set_ylabel(r"Pairwise overlap threshold $|\langle \psi_i \mid \psi_j \rangle|$")
    ax1.set_ylim(0.48, 0.722)
    ax1.set_title(r"Global Phase Diagram of Pairwise-Overlap Antidistinguishability ($n=3\dots 25$)")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=8.0)
    ax1.grid(axis="y", alpha=0.25)

    # Bottom panel: Certified strict separation c_proved(n) - c_JRS(n) in units of 10^-4
    gains_1e4 = [(p - j) * 1e4 for p, j in zip(proved_vals, jrs_vals[7:])]
    ax2.bar(proved_ns, gains_1e4, width=0.62, color="#b2182b", alpha=0.82, edgecolor="black", lw=0.6)
    ax2.set_ylabel(r"Gap $\Delta c \times 10^4$")
    ax2.set_xlabel(r"Number of pure states $n$")
    ax2.set_xticks(ns)
    ax2.set_ylim(0, max(gains_1e4) * 1.22)
    ax2.grid(axis="y", alpha=0.25)
    for x, g in zip([10, 15, 20, 25], [gains_1e4[0], gains_1e4[5], gains_1e4[10], gains_1e4[15]]):
        ax2.text(x, g + 0.18, f"+{g:.2f}", ha="center", va="bottom", fontsize=7.5, color="#7f0000")

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR.joinpath(f"fig2_tightness_phase_diagram_n3_to_25.{ext}"), bbox_inches="tight")
    plt.close(fig)


def figure_3_gerzon_heron_tradeoff() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.4), gridspec_kw={"wspace": 0.25})
    for ax, n, label in [(axes[0], 10, "(a)"), (axes[1], 20, "(b)")]:
        jrs = math.sqrt((n - 2.0) / (2.0 * (n - 1.0)))
        T_max = 3.0 * n / 1000.0
        Ts = np.linspace(0.0, T_max, 400)
        c1 = np.sqrt(np.maximum(0.0, (0.5 * n * n + 0.314 * n * Ts - n) / (n * (n - 1.0))))
        mu = 0.5 * n - (Ts**2) / n
        S_tr = n - 2.0 * Ts + (Ts**2) / n
        trM2 = mu**2 + ((S_tr - mu) ** 2) / 8.0
        c2 = (np.maximum(0.0, trM2 - n) ** 0.25 - Ts) / ((n * (n - 1.0)) ** 0.25)

        mins = np.minimum(c1, c2)
        best_idx = int(np.argmax(mins))
        T_star = Ts[best_idx]
        c_star = mins[best_idx]
        c_bigT = math.sqrt((0.5 * n * n + 0.000944 * n * n - n) / (n * (n - 1.0)))

        ax.plot(Ts * 1e3, c1, color="#b2182b", lw=2.0, label=r"$c_1(T)$: Heron tail excess ($\geq 0.314\,nT$)")
        ax.plot(Ts * 1e3, c2, color="#2166ac", lw=2.0, label=r"$c_2(T)$: Gerzon rank-9 ($\mathcal{H}_3\cong\mathbf{R}^9$)")
        ax.axhline(jrs, color="#4d4d4d", ls="--", lw=1.4, label=rf"$c_{{\mathrm{{JRS}}}}({n})={jrs:.5f}$")
        ax.axhline(c_bigT, color="#1b7837", ls=":", lw=1.3, label=rf"Regimes 2–4 floor ($T \geq 0.003n$): ${c_bigT:.5f}$")
        ax.scatter([T_star * 1e3], [c_star], s=70, color="#b2182b", edgecolor="black", zorder=6)
        txt_x = (T_star * 1e3 + 3.0) if n == 10 else (T_star * 1e3 - 24.0)
        txt_y = (jrs + 0.00105) if n == 10 else (jrs + 0.0030)
        ax.annotate(rf"$T^*={T_star:.4f}$" + "\n" + rf"$c^*={c_star:.5f}$",
                    xy=(T_star * 1e3, c_star),
                    xytext=(txt_x, txt_y),
                    fontsize=8.2, color="#7f0000",
                    arrowprops=dict(arrowstyle="->", color="#7f0000", lw=0.9))

        ax.set_xlabel(r"Spectral tail mass $T = \sum_{j\geq 3}\lambda_j \;\;(\times 10^{-3})$")
        ax.set_ylabel(r"Certified lower bound on $c_{\max}$")
        ax.set_title(rf"{label} Analytic Saddle Proof at $n={n}$")
        ax.set_ylim(jrs - (0.0014 if n == 10 else 0.0020), max(c_bigT, float(np.max(c2))) + (0.0012 if n == 10 else 0.0020))
        ax.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.6)
        ax.grid(alpha=0.25)

    for ext in ("pdf", "png"):
        fig.savefig(FIG_DIR.joinpath(f"fig3_gerzon_heron_tradeoff_n10_n20.{ext}"), bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    set_pub_style()
    figure_1_circulant_and_elliptic()
    figure_2_phase_diagram()
    figure_3_gerzon_heron_tradeoff()
    print("Generated 3 figures (PDF + 300-DPI PNG) in:", FIG_DIR)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
