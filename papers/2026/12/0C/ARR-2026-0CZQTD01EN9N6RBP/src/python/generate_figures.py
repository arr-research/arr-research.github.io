#!/usr/bin/env python3
"""
generate_figures.py
Generates 3 publication-quality vector PDF figures for Frontier F102 (ARR-2026-0CZQTD01EN9N6RBP):
  - figures/fig1_bridge_cones_and_turan.pdf
  - figures/fig2_chebyshev_fans_and_wheels.pdf
  - figures/fig3_hypercube_qd_snf_laws.pdf
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def cheb_u(k: int, a: int) -> int:
    if k < 0:
        return 0
    if k == 0:
        return 1
    u0, u1 = 1, a
    for _ in range(1, k):
        u0, u1 = u1, a * u1 - u0
    return u1


def fig1_bridge_cones_and_turan() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Architecture schematic
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title(r"(a) Distance Laplacian & Hypercube SNF Architecture", fontweight="bold", pad=8)

    boxes = [
        (0.4, 7.6, 9.2, 1.9, "#e8f1fa", "#1f4e79",
         "Diameter-2 Complement Bridge & Cone Reduction (Theorem 2.1)\n"
         "D^L(G) = (N I - J) + L_0(G_bar)   |   D^Q(G) = (2N - 4) I + 2 J - Q(G)\n"
         "Cone K_1 + H:  D^L(K_1 + H) ~_Z 0 (+) 1 (+) M_tilde_H"),
        (0.4, 4.35, 4.35, 2.45, "#eef7ee", "#2e6b3e",
         "Multipartite K_{m^k} (Thm. 3.1)\n"
         "(2k)x(2k) cluster compression\n"
         "1^{k-1}, k+1, (m(k+1))^{k(m-2)},\n"
         "m^2(k+1), (k m^2(k+1))^{k-2}, 0"),
        (5.25, 4.35, 4.35, 2.45, "#fdf3e7", "#9a5200",
         "Fans & Wheels (Thm. 4.1)\n"
         "Fan K_1+P_n: cyclic U_{n-1}((2n-1)/2)\n"
         "Wheel W_{n+1}: coprime (2n+1)-split\n"
         "Odd: alpha_k^2 | Even: beta_m, (2n-3)beta_m"),
        (0.4, 0.8, 9.2, 2.55, "#f8eaea", "#8b1e1e",
         "Complete Hypercube Q_d Classification for D, D^L, and D^Q (Theorem 5.1)\n"
         "Primitive affine factorization D(Q_d) = P^T M_d P  +  Antipodal unimodularity\n"
         "Decouples t I_{2^d - 2d - 2} (+) B_-(d)  &  B_+(d)  for ALL d >= 3\n"
         "D^L(Q_d): (1^2, 2^{d-2}, 2d, (d 2^{d-1})^{2^d-2d-2}, (d(d+1) 2^{2d-3})^d, 0)"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.18",
                                      facecolor=fc, edgecolor=ec, linewidth=1.3)
        ax1.add_patch(rect)
        ax1.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.5, color="#111111")

    ax1.annotate("", xy=(2.6, 7.0), xytext=(3.8, 7.55), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(7.4, 7.0), xytext=(6.2, 7.55), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(5.0, 3.5), xytext=(5.0, 4.28), arrowprops=dict(arrowstyle="->", color="#8b1e1e", lw=1.3, ls="--"))

    # Panel (b): Complete multipartite K_{m^k} 5-tier SNF staircase for K_{3^3}, K_{4^3}, K_{3^4}
    cases = [
        (r"$K_{3^3}$ ($N=9$)", [1, 1, 4, 12, 12, 12, 36, 108], "#1f4e79", "-"),
        (r"$K_{4^3}$ ($N=12$)", [1, 1, 4, 16, 16, 16, 16, 16, 16, 64, 192], "#2e7d32", "--"),
        (r"$K_{3^4}$ ($N=12$)", [1, 1, 1, 5, 15, 15, 15, 15, 45, 180, 180], "#c0392b", "-."),
    ]
    for lbl, vals, col, ls in cases:
        ax2.step(range(1, len(vals) + 1), [math.log10(v) for v in vals], where="mid",
                 lw=1.9, ls=ls, color=col, label=lbl)
    ax2.set_title(r"(b) Uniform Turan $D^L(K_{m^k})$ Nonzero SNF Staircases", fontweight="bold", pad=8)
    ax2.set_xlabel("1-based nonzero invariant-factor index $i$")
    ax2.set_ylabel(r"$\log_{10} s_i(D^L)$")
    ax2.set_ylim(-0.1, 2.65)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_bridge_cones_and_turan.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_chebyshev_fans_and_wheels() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Fan K_1 + P_n cyclic generator vs Wheel W_{n+1} torsion order (log10)
    ns_fan = list(range(2, 12))
    fan_log = [math.log10(cheb_u(n - 1, 2 * n - 1)) for n in ns_fan]

    ns_wh = list(range(3, 15))
    wh_tors = []
    for n in ns_wh:
        a = 2 * n - 1
        if n % 2 == 1:
            k = (n - 1) // 2
            alpha = cheb_u(k, a) - cheb_u(k - 1, a)
            wh_tors.append(2 * math.log10(alpha))
        else:
            m = n // 2
            beta = cheb_u(m - 1, a)
            wh_tors.append(math.log10(2 * n - 3) + 2 * math.log10(beta))

    ax1.plot(ns_fan, fan_log, "o-", color="#1f4e79", lw=1.8, ms=5.5,
             label=r"Fan $K_1 + P_n$: cyclic $U_{n-1}((2n-1)/2)$")
    ax1.plot(ns_wh, wh_tors, "s--", color="#c0392b", lw=1.8, ms=5.2,
             label=r"Wheel $W_{n+1}$: $|\mathrm{tors}(D^L)|$")
    ax1.set_title(r"(a) Chebyshev Distance-Laplacian Torsion Growth", fontweight="bold", pad=8)
    ax1.set_xlabel("Rim / path length $n$ ($N = n + 1$ vertices)")
    ax1.set_ylabel(r"$\log_{10} |\mathrm{tors}(\mathbb{Z}^{n+1} / D^L \mathbb{Z}^{n+1})|$")
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Wheel W_{n+1} parity alternation: ratio s_{n-1} / s_{n-2} (1 for odd n vs 2n-3 for even n)
    ratios = [1 if (n % 2 == 1) else (2 * n - 3) for n in ns_wh]
    cols = ["#1f4e79" if (n % 2 == 1) else "#e67e22" for n in ns_wh]
    ax2.bar(ns_wh, ratios, color=cols, width=0.65)
    for n, r in zip(ns_wh, ratios):
        ax2.text(n, r + 0.4, str(r), ha="center", va="bottom", fontsize=7.8)
    ax2.set_title(r"(b) Wheel $W_{n+1}$ Top Invariant-Factor Ratio $s_{n-1} / s_{n-2}$", fontweight="bold", pad=8)
    ax2.set_xlabel("Rim length $n$ (blue: odd $n$, ratio $= 1$; orange: even $n$, ratio $= 2n - 3$)")
    ax2.set_ylabel(r"Ratio $s_{n-1} / s_{n-2}$")
    ax2.set_xticks(ns_wh)
    ax2.set_ylim(0, 29)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_chebyshev_fans_and_wheels.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_hypercube_qd_snf_laws() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Q_4 (N=16) complete side-by-side SNF staircase for D, D^L, D^Q
    d4_D = [1, 1, 2, 2, 8]
    d4_DL = [1, 1, 2, 2, 8] + [32] * 6 + [640] * 4
    d4_DQ = [1, 1, 2, 2, 8] + [32] * 6 + [128, 384, 384, 384, 3072]

    ax1.step(range(1, len(d4_DQ) + 1), [math.log10(v) for v in d4_DQ], where="mid", lw=2.0, color="#c0392b",
             label=r"$D^Q(Q_4)$ (full rank 16)")
    ax1.step(range(1, len(d4_DL) + 1), [math.log10(v) for v in d4_DL], where="mid", lw=2.0, ls="--", color="#1f4e79",
             label=r"$D^L(Q_4)$ (rank 15, top $640^4$)")
    ax1.step(range(1, len(d4_D) + 1), [math.log10(v) for v in d4_D], where="mid", lw=2.2, ls=":", color="#2e7d32",
             label=r"$D(Q_4)$ (rank 5: $1^2, 2^2, 8$)")
    ax1.set_title(r"(a) Hypercube $Q_4$ ($N=16$) Shared Prefix & Tail Separation", fontweight="bold", pad=8)
    ax1.set_xlabel("1-based nonzero invariant-factor index $i$")
    ax1.set_ylabel(r"$\log_{10} s_i$")
    ax1.set_xticks(range(1, 17))
    ax1.set_ylim(-0.15, 3.85)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Three-regime tail multipliers of D^Q(Q_d) vs D^L(Q_d) across d = 3..10
    ds = list(range(3, 11))
    dl_top = [math.log10(d * (d + 1) * (2 ** (2 * d - 3))) for d in ds]
    dq_top = []
    for d in ds:
        tc = d * (2 ** (2 * d - 3))
        if d % 2 == 0:
            dq_top.append(math.log10(tc * 8 * (d - 1)))
        elif d % 4 == 1:
            dq_top.append(math.log10(tc * 4 * (d - 1)))
        else:
            dq_top.append(math.log10(tc * 2 * (d - 1)))
    tr_val = [math.log10(d * (2 ** (d - 1))) for d in ds]

    ax2.plot(ds, dq_top, "o-", color="#c0392b", lw=1.8, ms=5.5, label=r"Top $s_{2^d}(D^Q(Q_d))$ (mod-4 law)")
    ax2.plot(ds, dl_top, "s--", color="#1f4e79", lw=1.8, ms=5.5, label=r"Top $s_{2^d-1}(D^L(Q_d)) = d(d+1)2^{2d-3}$")
    ax2.plot(ds, tr_val, "^:", color="#2e7d32", lw=1.8, ms=5.5, label=r"Bulk plateau $t = d \cdot 2^{d-1}$")
    ax2.set_title(r"(b) Hypercube $Q_d$ Invariant-Factor Scaling ($3 \leq d \leq 10$)", fontweight="bold", pad=8)
    ax2.set_xlabel(r"Hypercube dimension $d$ ($N = 2^d \leq 1024$)")
    ax2.set_ylabel(r"$\log_{10}$ invariant factor")
    ax2.set_xticks(ds)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_hypercube_qd_snf_laws.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_bridge_cones_and_turan()
    fig2_chebyshev_fans_and_wheels()
    fig3_hypercube_qd_snf_laws()
    print("F102_FIGURES_GENERATED=True")
