#!/usr/bin/env python3
"""
generate_figures.py
Generates 3 publication-quality vector PDF figures for Frontier F100 (ARR-2026-1VRRAEAPB395RVFB):
  - figures/fig1_hodge_factorization_and_wheels.pdf
  - figures/fig2_cone_vs_nonsplit_gluing.pdf
  - figures/fig3_suspension_and_bipyramid_laws.pdf
"""
from __future__ import annotations

import math
from math import gcd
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
    "legend.fontsize": 8.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def fib_seq(n_max: int) -> list[int]:
    F = [0, 1]
    while len(F) <= n_max:
        F.append(F[-1] + F[-2])
    return F


def luc_seq(n_max: int) -> list[int]:
    L = [2, 1]
    while len(L) <= n_max:
        L.append(L[-1] + L[-2])
    return L


def pell_w_seq(n_max: int) -> list[int]:
    w = [0, 1]
    while len(w) <= n_max:
        w.append(4 * w[-1] - w[-2])
    return w


def pell_q_seq(n_max: int) -> list[int]:
    q = [1, 5]
    while len(q) <= n_max:
        q.append(4 * q[-1] - q[-2])
    return q


def fig1_factorization_and_wheels() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Schematic of L_1(K) = D(K) D(K)^T and Cone/Suspension Decoupling
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title("(a) Universal Integral Hodge 1-Laplacian Architecture", fontweight="bold", pad=8)

    boxes = [
        (0.4, 7.6, 9.2, 1.9, "#e8f1fa", "#1f4e79",
         "Combined Boundary-Coboundary Matrix  D(K) = [d_1^T | d_2]\n"
         "L_1(K) = D(K) D(K)^T  ~=_Z  D * G_K * D   (Theorem 2.1)\n"
         "det L_1(K) = |V| * det(Gram(Z_2)) * |K_0(K)|^2 * |H_1(K; Z)|^2"),
        (0.4, 4.4, 4.35, 2.35, "#eef7ee", "#2e6b3e",
         "Cone C(G)  (Theorem 3.1)\n"
         "Off-diag +B_G & -B_G cancel!\n"
         "coker(L_1) ~= K_0 + K_0 + Z/(n+1)Z\n"
         "Exact Fibonacci / Lucas laws"),
        (5.25, 4.4, 4.35, 2.35, "#fdf3e7", "#9a5200",
         "Suspension Sigma(G)  (Theorem 4.1)\n"
         "Spoke: L_0(L_0+2I) + (n+2)J_n\n"
         "Base: 2I_m + B_G^T B_G\n"
         "Exact Sigma(K_n) & O_{Q(sqrt(3))}"),
        (0.4, 0.8, 9.2, 2.5, "#f8eaea", "#8b1e1e",
         "Non-Cone Gluing Anomaly & Homology Torsion  (Theorem 2.1)\n"
         "D_k(D(K))^2 | D_k(L_1(K)) universally for all 1 <= k <= E\n"
         "Non-cone disk & 2-tree (6v): K_0 = (3, 18) -> L_1 = (27, 648) [non-split]\n"
         "Minimal RP^2_6 (H_1 = Z/2Z): K_0 = (6^4) -> L_1 = (2^2, 6, 36^4)"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.18",
                                      facecolor=fc, edgecolor=ec, linewidth=1.3)
        ax1.add_patch(rect)
        ax1.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.8, color="#111111")

    ax1.annotate("", xy=(2.6, 6.95), xytext=(3.8, 7.55), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(7.4, 6.95), xytext=(6.2, 7.55), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(5.0, 3.45), xytext=(5.0, 4.3), arrowprops=dict(arrowstyle="->", color="#8b1e1e", lw=1.3, ls="--"))

    # Panel (b): Filled Wheel C(C_n) top & gcd-spike invariant factors (3 <= n <= 16)
    F = fib_seq(20)
    L = luc_seq(20)
    ns_odd = [n for n in range(3, 17) if n % 2 == 1]
    ns_even = [n for n in range(3, 17) if n % 2 == 0]
    top_odd = [math.log10(((n + 1) * L[n]) // gcd(n + 1, L[n])) for n in ns_odd]
    top_even = [math.log10((5 * (n + 1) * F[n]) // gcd(n + 1, 5 * F[n])) for n in ns_even]
    g_vals = []
    for n in range(3, 17):
        g = gcd(n + 1, L[n]) if n % 2 == 1 else gcd(n + 1, F[n])
        g_vals.append((n, g))

    ax2.plot(ns_odd, top_odd, "o-", color="#1f4e79", lw=1.8, ms=5.5, label=r"Odd $n$: $\log_{10}((n+1)L_n / g_n)$")
    ax2.plot(ns_even, top_even, "s-", color="#c0392b", lw=1.8, ms=5.5, label=r"Even $n$: $\log_{10}(5(n+1)F_n / h_n)$")

    # Highlight gcd spikes (n=8: g=3, n=9: g=2, n=10: g=11, n=15: g=4)
    for n, g in g_vals:
        if g > 1 and n in (8, 9, 10, 15):
            yval = math.log10(((n + 1) * L[n]) // g) if n % 2 == 1 else math.log10((5 * (n + 1) * F[n]) // gcd(n + 1, 5 * F[n]))
            ax2.annotate(f"g={g}", xy=(n, yval), xytext=(n - 0.5, yval - 0.65),
                         fontsize=7.6, color="#222222",
                         arrowprops=dict(arrowstyle="->", lw=0.8, color="#555555"))

    ax2.set_title(r"(b) Filled Wheel $C(C_n)$ Top Invariant Factor ($3 \leq n \leq 16$)", fontweight="bold", pad=8)
    ax2.set_xlabel("Rim length $n$  ($E = 2n$ edges)")
    ax2.set_ylabel(r"$\log_{10} s_{2n}(L_1(C(C_n)))$")
    ax2.set_xticks(range(3, 17))
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_hodge_factorization_and_wheels.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_cone_vs_nonsplit_gluing() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Cone C(K_n) vs Full 2-Skeleton Delta_{n-1}^{(2)} staircase comparison at n=4,5,6
    # Use 1-based invariant factor indices!
    cases = [
        (r"$C(K_4)$ ($E=10$)", [1]*3 + [5]*7, "#1f4e79", "o-"),
        (r"$\Delta_3^{(2)}$ ($E=6$)", [4]*6, "#2e7d32", "s--"),
        (r"$C(K_5)$ ($E=15$)", [1]*6 + [6]*9, "#c0392b", "^-"),
        (r"$\Delta_4^{(2)}$ ($E=10$)", [5]*10, "#8e44ad", "d--"),
    ]
    for lbl, vals, col, fmt in cases:
        xs = list(range(1, len(vals) + 1))
        ys = [math.log10(v) for v in vals]
        ax1.step(xs, ys, where="mid", color=col, lw=1.7, label=lbl)
        ax1.plot(xs, ys, fmt[0], color=col, ms=4.0)
    ax1.set_title(r"(a) Cone $C(K_n)$ vs. Complete 2-Skeleton $\Delta_{n-1}^{(2)}$", fontweight="bold", pad=8)
    ax1.set_xlabel("1-based invariant-factor index $i$")
    ax1.set_ylabel(r"$\log_{10} s_i(L_1)$")
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="lower right", frameon=True)

    # Panel (b): Split Cone Prediction vs Actual Non-Split Hodge L_1 on 6-vertex witnesses & RP^2_6
    # Show invariant factors (non-unit) side by side for Non-cone disk (6v) vs Split model K0+K0+Z/6, and RP^2_6
    disk_split = [3, 3, 6, 18, 18]
    disk_actual = [1, 1, 1, 27, 648]
    rp2_D2 = [1, 1, 4, 36, 36, 36, 36]
    rp2_L1 = [2, 2, 6, 36, 36, 36, 36]

    x_pos = np.arange(5)
    w = 0.36
    ax2.bar(x_pos - w/2, [math.log10(v) for v in disk_split], width=w, color="#7fb3d5", edgecolor="#1f4e79",
            label=r"Split model $K_0 \oplus K_0 \oplus \mathbb{Z}/6\mathbb{Z}$")
    ax2.bar(x_pos + w/2, [math.log10(v) for v in disk_actual], width=w, color="#e67e22", edgecolor="#873600",
            label=r"Actual $L_1$ (Non-cone disk / 2-tree)")

    for i, (a, b) in enumerate(zip(disk_split, disk_actual)):
        ax2.text(i - w/2, math.log10(a) + 0.06, str(a), ha="center", va="bottom", fontsize=7.8, color="#1f4e79")
        ax2.text(i + w/2, math.log10(b) + 0.06, str(b), ha="center", va="bottom", fontsize=7.8, color="#873600")

    ax2.set_title("(b) Non-Split Gluing Anomaly on 6-Vertex Disk & 2-Tree", fontweight="bold", pad=8)
    ax2.set_xlabel("Top five invariant-factor positions ($i = 5, \\dots, 9$)")
    ax2.set_ylabel(r"$\log_{10} s_i$")
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(["$s_5$", "$s_6$", "$s_7$", "$s_8$", "$s_9$"])
    ax2.set_ylim(0, 3.25)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_cone_vs_nonsplit_gluing.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_suspension_and_bipyramid_laws() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Complete-graph suspension Sigma(K_n) base-block & full SNF staircase (n = 4, 5, 6)
    s_k4 = [1]*6 + [2, 6, 12, 12, 24, 24, 24, 24]
    s_k5 = [1]*11 + [7, 7, 7, 14, 70, 70, 70, 70, 70]
    s_k6 = [1]*10 + [2]*6 + [8] + [16]*4 + [48]*6

    for lbl, vals, col in [
        (r"$\Sigma K_4$ ($E=14$)", s_k4, "#1f4e79"),
        (r"$\Sigma K_5$ ($E=20$)", s_k5, "#c0392b"),
        (r"$\Sigma K_6$ ($E=27$)", s_k6, "#2e7d32"),
    ]:
        xs = list(range(1, len(vals) + 1))
        ys = [math.log10(v) for v in vals]
        ax1.step(xs, ys, where="mid", lw=1.8, color=col, label=lbl)
    ax1.set_title(r"(a) Complete-Graph Suspension $L_1(\Sigma K_n)$ Staircases", fontweight="bold", pad=8)
    ax1.set_xlabel("1-based invariant-factor index $i$")
    ax1.set_ylabel(r"$\log_{10} s_i(L_1(\Sigma K_n))$")
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Bipyramid Sigma(C_n) exact log10 det L_1(Sigma C_n) & base top factor (3 <= n <= 16)
    W = pell_w_seq(12)
    Q = pell_q_seq(12)
    ns_odd = [n for n in range(3, 17) if n % 2 == 1]
    ns_even = [n for n in range(3, 17) if n % 2 == 0]
    det_odd = [math.log10(2 * (n**3) * (n + 2) * (Q[(n - 1)//2]**4)) for n in ns_odd]
    det_even = [math.log10(72 * (n**3) * (n + 2) * (W[n//2]**4)) for n in ns_even]
    base_odd = [math.log10(2 * Q[(n - 1)//2]) for n in ns_odd]
    base_even = [math.log10(6 * W[n//2]) for n in ns_even]

    ax2.plot(ns_odd, det_odd, "o-", color="#1f4e79", lw=1.8, ms=5.2, label=r"Odd $n$: $\log_{10}\det L_1(\Sigma C_n)$")
    ax2.plot(ns_even, det_even, "s-", color="#c0392b", lw=1.8, ms=5.2, label=r"Even $n$: $\log_{10}\det L_1(\Sigma C_n)$")
    ax2.plot(ns_odd, base_odd, "^--", color="#5dade2", lw=1.4, ms=4.5, label=r"Odd base top: $\log_{10}(2 q_k)$")
    ax2.plot(ns_even, base_even, "d--", color="#e59866", lw=1.4, ms=4.5, label=r"Even base top: $\log_{10}(6 w_m)$")

    ax2.set_title(r"(b) $\mathcal{O}_{\mathbb{Q}(\sqrt{3})}$ Bipyramid $\Sigma C_n$ Determinant & Base Growth", fontweight="bold", pad=8)
    ax2.set_xlabel("Equatorial cycle length $n$  ($E = 3n$ edges)")
    ax2.set_ylabel(r"$\log_{10}$ magnitude")
    ax2.set_xticks(range(3, 17))
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True, fontsize=7.8)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_suspension_and_bipyramid_laws.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_factorization_and_wheels()
    fig2_cone_vs_nonsplit_gluing()
    fig3_suspension_and_bipyramid_laws()
    print("F100_FIGURES_GENERATED=True")
