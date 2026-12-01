#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality figures for Frontier F63 (ARR-2026-243KKQHSJC9XBB64).
"""
from __future__ import annotations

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
    "legend.fontsize": 7.9,
    "figure.dpi": 240,
    "savefig.dpi": 240,
    "savefig.bbox": "tight",
})


def fig1_connected_linear_gap_and_chromatic_threshold() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Connected Cvetkovic three-tier linear separation on G_m = K_1 join m*(K_3 x K_2)
    ax = axes[0]
    ms = np.arange(1, 13)
    cv_u = 4 * ms
    cv_r = 3 * ms
    cv_c = 2 * ms
    ax.plot(ms, cv_u, color="#64748b", marker="^", ms=4.5, lw=1.8, label=r"Exact unsigned: $\mathrm{Cv}^{\mathrm{u}}(G_m) = 4m$")
    ax.plot(ms, cv_r, color="#dc2626", marker="s", ms=4.5, lw=1.8, label=r"Exact real signed: $\mathrm{Cv}^{\mathbb{R}}(G_m) = 3m$")
    ax.plot(ms, cv_c, color="#2563eb", marker="o", ms=4.8, lw=2.2, label=r"Exact $\mu_4$/$\mathbb{C}$/$\mathbb{H}$: $\mathrm{Cv}^{\mathbb{C}}(G_m) = 2m = \alpha(G_m)$")
    ax.fill_between(ms, cv_c, cv_r, color="#fee2e2", alpha=0.45, label=r"Exact real-vs-complex gap $m = \frac{n-1}{6}$")
    ax.set_xlabel(r"Number of Prism Copies $m \geq 1$ (Order $n = 6m + 1$)")
    ax.set_ylabel(r"Cvetkovic Inertia Bound $\mathrm{Cv}^{\mathbb{F}}(G_m)$")
    ax.set_title(r"(a) Exact Connected Three-Tier Gap on $G_m$", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper left", frameon=True)

    # Panel (b): Elphick-Wocjan 4-chromaticity threshold separation on G_m (all m >= 1)
    ax2 = axes[1]
    ms2 = np.arange(1, 13)
    ew_r_ub = 2.5 + 1.0 / (2.0 * ms2)
    ew_c = 3.0 + 1.0 / (2.0 * ms2)
    ax2.plot(ms2, ew_c, color="#2563eb", marker="o", ms=4.8, lw=2.1,
             label=r"$\mu_4$ witness: $\mathrm{EW}^{\mu_4}(G_m) \geq 3 + \frac{1}{2m} > 3 \Rightarrow \chi = 4$")
    ax2.plot(ms2, ew_r_ub, color="#dc2626", marker="s", ms=4.5, lw=1.8,
             label=r"All real signings: $\mathrm{EW}^{\mathbb{R}}(G_m) \leq \frac{5}{2} + \frac{1}{2m} \leq 3$")
    ax2.axhline(3.0, color="#111111", ls="--", lw=1.4, label=r"Integer ceiling threshold $3$ ($\lceil \cdot \rceil = 4$ above)")
    ax2.fill_between(ms2, ew_r_ub, 3.0, color="#fecaca", alpha=0.35)
    ax2.fill_between(ms2, 3.0, ew_c, color="#bfdbfe", alpha=0.45)
    ax2.set_xlabel(r"Number of Prism Copies $m \geq 1$")
    ax2.set_ylabel(r"Elphick--Wocjan Bound $\mathrm{EW}^{\mathbb{F}}(G_m)$")
    ax2.set_title(r"(b) 4-Chromaticity Threshold Separation ($m \geq 1$)", fontweight="bold", pad=8)
    ax2.set_ylim(2.45, 3.60)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="upper right", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_connected_linear_gap_and_chromatic_threshold.png")
    plt.close(fig)


def fig2_prism_and_moser_benchmarks() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Cvetkovic & Elphick-Wocjan comparison on Prism, Moser Spindle, Octahedron
    ax = axes[0]
    labels = [
        r"Prism $K_3 \times K_2$" + "\n" + r"($\alpha = 2$)",
        r"Moser Spindle" + "\n" + r"($\alpha = 2$)",
        r"Octahedron $K_{2,2,2}$" + "\n" + r"($\alpha = 2$)",
    ]
    u_cv = [4, 3, 4]
    r_cv = [3, 2, 2]
    c_cv = [2, 2, 2]
    x = np.arange(len(labels))
    w = 0.25
    ax.bar(x - w, u_cv, w, label=r"Unsigned $\mathrm{Cv}^{\mathrm{u}}(G)$", color="#64748b", edgecolor="#334155", zorder=3)
    ax.bar(x, r_cv, w, label=r"Best Real Signed $\mathrm{Cv}^{\mathbb{R}}(G)$", color="#dc2626", edgecolor="#7f1d1d", zorder=3)
    ax.bar(x + w, c_cv, w, label=r"Exact $\mu_4$/Complex $\mathrm{Cv}^{\mathbb{C}}(G) = \alpha$", color="#2563eb", edgecolor="#1e3a8a", zorder=3)
    for i in range(len(labels)):
        ax.text(i - w, u_cv[i] + 0.08, str(u_cv[i]), ha="center", va="bottom", fontsize=8.4, color="#334155")
        ax.text(i, r_cv[i] + 0.08, str(r_cv[i]), ha="center", va="bottom", fontsize=8.4, color="#991b1b")
        ax.text(i + w, c_cv[i] + 0.08, str(c_cv[i]), ha="center", va="bottom", fontsize=8.4, fontweight="bold", color="#1e3a8a")
    ax.axhline(2.0, color="#15803d", ls="--", lw=1.3, label=r"True independence number $\alpha(G) = 2$")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel(r"Cvetkovic Inertia Upper Bound on $\alpha(G)$")
    ax.set_ylim(0, 4.9)
    ax.set_title(r"(a) Exact Inertia Tightness Across Benchmarks", fontweight="bold", pad=8)
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(loc="upper right", frameon=True)

    # Panel (b): mu_4 Prism witness & Schur complement diagram
    ax2 = axes[1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.8)
    ax2.axis("off")
    ax2.set_title(r"(b) Exact $\mu_4$ Prism, Schur Identity, & Signed Moser", fontweight="bold", pad=8)

    boxes = [
        (0.25, 4.75, 9.5, 1.7, "#eff6ff", "#1d4ed8",
         r"Triangular Prism $K_3 \times K_2$ ($\mu_4$, Lean Thms 3--4, 6):" + "\n"
         + r"Chords $(1,2)=i,(3,4)=-i,(4,5)=1,(3,5)=i \Rightarrow \mathrm{In}=(4,0,2)$" + "\n"
         + r"Strict 3-tier: $\mathrm{Cv}: 4 > 3 > 2=\alpha$;\; $\mathrm{EW}: 2 < 2.5 < 3=\chi$"),
        (0.25, 2.55, 9.5, 1.75, "#f0fdf4", "#15803d",
         r"Exact Schur Vector $A_{\mathrm{pr}}(e_2 - e_5) = u \in \mu_4^6$ (Lean Thm 4):" + "\n"
         + r"$u^* A_{\mathrm{pr}}^{-1} u = -2 \Rightarrow S_t = I_t + (2m-1)J_t \succ 0$" + "\n"
         + r"$\Rightarrow \mathrm{In}(K_t \vee m\cdot\mathrm{Prism}) = (4m + t, 0, 2m)$ for all $m, t \geq 1$"),
        (0.25, 0.35, 9.5, 1.75, "#faf5ff", "#7e22ce",
         r"Signed Moser Spindle ($2$ neg.\ edges $(1,2),(4,5)=-1$, Lean Thm 5):" + "\n"
         + r"Minimal poly $(x-1)(x^2+2x-1)(x^3-7x+4) \Rightarrow \mathrm{In}=(5,0,2)$" + "\n"
         + r"Jumps from $\mathrm{Cv}^{\mathrm{u}}=3, \mathrm{EW}^{\mathrm{u}}=2.33$ to $\mathrm{Cv}^{\mathbb{R}}=2=\alpha, \mathrm{EW}^{\mathbb{R}}=3.5 \Rightarrow \chi=4$"),
    ]
    for bx, by, bw, bh, fc, ec, txt in boxes:
        rect = plt.Rectangle((bx, by), bw, bh, facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=2)
        ax2.add_patch(rect)
        ax2.text(bx + bw / 2, by + bh / 2, txt, ha="center", va="center", fontsize=7.8, color="#111111", zorder=3)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_prism_and_moser_benchmarks.png")
    plt.close(fig)


def fig3_symplectic_2blowup_and_ivt_roots() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.1))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): IVT root plot for P(x) = x^4 - 2x^3 - 4x^2 + 8x - 2 (Prism mu_4 quartic factor)
    ax = axes[0]
    xs = np.linspace(-2.35, 2.65, 400)
    ps = xs**4 - 2 * xs**3 - 4 * xs**2 + 8 * xs - 2
    ax.plot(xs, ps, color="#1d4ed8", lw=2.0, label=r"$P(x) = x^4 - 2x^3 - 4x^2 + 8x - 2$")
    ax.axhline(0, color="#111111", lw=1.0)
    ax.axvline(0, color="#64748b", lw=0.9, ls=":")
    pts_x = [-2.2, 0.0, 1.0, 2.0, 2.5]
    pts_y = [x**4 - 2*x**3 - 4*x**2 + 8*x - 2 for x in pts_x]
    # Exact integer IVT grid points x in {0, 1, 2}
    ax.scatter([0, 1, 2], [-2, 1, -2], color="#dc2626", s=55, zorder=5,
               label=r"Exact integer IVT signs: $P(0)=-2, P(1)=+1, P(2)=-2$")
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$P(x)$")
    ax.set_ylim(-14, 16)
    ax.set_title(r"(a) Hand-Verifiable IVT Roots of Prism Factor $P(x)$", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper center", frameon=True, fontsize=7.6)

    # Panel (b): Symplectic 2-blowup architecture proving H-persistence (Thm 1.1)
    ax2 = axes[1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.axis("off")
    ax2.set_title(r"(b) Symplectic $2$-Blowup Proof of Quaternionic Persistence", fontweight="bold", pad=8)

    steps = [
        (0.4, 4.4, 9.2, 1.35, "#eff6ff", "#1d4ed8",
         r"Quaternionic Hermitian $H = A + Bj \in \mathbb{H}^{n \times n}$ supported on $G$" + "\n"
         + r"Complex pinching $\sum U_r H U_r^*$ fails directly (since $\zeta j \neq j \zeta$)"),
        (0.4, 2.4, 9.2, 1.45, "#f0fdf4", "#15803d",
         r"Symplectic map $\chi_{\mathbb{C}}(H) = \binom{A \;\; B}{-\bar{B}\;\; \bar{A}} \in \mathbb{C}^{2n \times 2n}$ supported on $G[2K_1]$" + "\n"
         + r"Doubles inertia $(2n^+, 2n^0, 2n^-)$, preserves $\chi(G[2K_1])=\chi(G)$ & $\alpha(G[2K_1])=2\alpha(G)$"),
        (0.4, 0.45, 9.2, 1.4, "#faf5ff", "#7e22ce",
         r"Complex Cvetkovic, Elphick--Wocjan, Hoffman, & Ando--Lin on $G[2K_1]$:" + "\n"
         + r"Factor of $2$ cancels identically $\Rightarrow$ ALL FOUR bounds persist over $\mathbb{H}$!"),
    ]
    for bx, by, bw, bh, fc, ec, txt in steps:
        rect = plt.Rectangle((bx, by), bw, bh, facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=2)
        ax2.add_patch(rect)
        ax2.text(bx + bw / 2, by + bh / 2, txt, ha="center", va="center", fontsize=7.9, color="#111111", zorder=3)
    ax2.annotate("", xy=(5.0, 3.88), xytext=(5.0, 4.38), arrowprops=dict(arrowstyle="->", lw=1.8, color="#334155"))
    ax2.annotate("", xy=(5.0, 1.88), xytext=(5.0, 2.38), arrowprops=dict(arrowstyle="->", lw=1.8, color="#334155"))

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_symplectic_2blowup_and_ivt_roots.png")
    plt.close(fig)


if __name__ == "__main__":
    fig1_connected_linear_gap_and_chromatic_threshold()
    fig2_prism_and_moser_benchmarks()
    fig3_symplectic_2blowup_and_ivt_roots()
    print("GENERATED 3 F63 FIGURES OK")
