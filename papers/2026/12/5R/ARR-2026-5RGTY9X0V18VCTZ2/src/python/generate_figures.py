#!/usr/bin/env python3
"""
generate_figures.py
Generates 3 publication-quality vector PDF figures for Frontier F101 (ARR-2026-5RGTY9X0V18VCTZ2):
  - figures/fig1_symplectic_and_gaussian_grids.pdf
  - figures/fig2_kasteleyn_prisms_strips_wheels.pdf
  - figures/fig3_tournament_dichotomy_paley27.pdf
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
    "legend.fontsize": 8.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def fig1_symplectic_and_gaussian_grids() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Architecture schematic
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title(r"(a) Symplectic & Gaussian $\mathbb{Z}[i]$-Module Architecture", fontweight="bold", pad=8)

    boxes = [
        (0.4, 7.6, 9.2, 1.9, "#e8f1fa", "#1f4e79",
         "Skew-Adjacency S(G^sigma) = A(G^sigma) - A(G^sigma)^T  (Thm. 2.1)\n"
         "Symplectic pairing: every positive invariant factor has EVEN mult.\n"
         "rank_{F_2}(S) = rank_{F_2}(A(G)) even & orientation-invariant"),
        (0.4, 4.35, 4.35, 2.45, "#eef7ee", "#2e6b3e",
         "Even Grids 2a x 2b  (Thm. 2.1(iv))\n"
         "J_B^2 = -I, J_B B = B J_W\n"
         "coker(B) is a Z[i]-module!\n"
         "All p = 3 (mod 4) Sylows paired"),
        (5.25, 4.35, 4.35, 2.45, "#fdf3e7", "#9a5200",
         "Even Squares 2k x 2k\n"
         "C_B^2 = I, C_B B = B C_W\n"
         "C_B J_B = -J_B C_B (i -> -i)\n"
         "coker(B)_odd ~= H_k (+) H_k"),
        (0.4, 0.8, 9.2, 2.55, "#f8eaea", "#8b1e1e",
         "Exact Dimer & Tournament Families  (Theorems 3.1 & 4.2)\n"
         "Kasteleyn Prisms C_n [] K_2:  L_n^2 (odd) | L_{2r}^4 (4r) | F_{2r+1}^2, (5F_{2r+1})^2 (4r+2)\n"
         "Kasteleyn Wheels W_{2m}: diag(1^{2m-2}, (2m-1)^2)   |   3x2m Strips: a_m^2\n"
         "Tournaments: T_{2k+1}^{rot} torsion-free vs. Paley T_q & 4-tier cube T_{p^3}"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.18",
                                      facecolor=fc, edgecolor=ec, linewidth=1.3)
        ax1.add_patch(rect)
        ax1.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.6, color="#111111")

    ax1.annotate("", xy=(2.6, 7.0), xytext=(3.8, 7.55), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(7.4, 7.0), xytext=(6.2, 7.55), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(5.0, 3.5), xytext=(5.0, 4.28), arrowprops=dict(arrowstyle="->", color="#8b1e1e", lw=1.3, ls="--"))

    # Panel (b): Square grid 2k x 2k non-unit Kasteleyn biadjacency invariant factors (k = 1..4)
    # 2x2: [2], 4x4: [6, 6], 6x6: [2, 58, 58], 8x8: [2, 2, 1802, 1802]
    labels = [r"$2 \times 2$", r"$4 \times 4$", r"$6 \times 6$", r"$8 \times 8$"]
    odd_part_max = [1, 3, 29, 901]  # each occurs with multiplicity 2 (except 1)!
    two_mult = [1, 2, 3, 4]
    x = np.arange(len(labels))
    w = 0.36
    ax2.bar(x - w / 2, [math.log10(v) if v > 1 else 0.04 for v in odd_part_max], width=w,
            color="#1f4e79", label=r"Paired odd factor $\log_{10} h_k$ (mult. 2)")
    ax2.bar(x + w / 2, [math.log10(2 ** t) for t in two_mult], width=w,
            color="#e67e22", label=r"$2$-Sylow order $\log_{10}(2^k)$")

    ann_odd = ["1 (trivial)", "3 (x2)", "29 (x2)", "901 (x2)"]
    ann_two = ["2", "2^2", "2^3", "2^4"]
    for i in range(len(labels)):
        y1 = math.log10(odd_part_max[i]) if odd_part_max[i] > 1 else 0.04
        y2 = math.log10(2 ** two_mult[i])
        ax2.text(i - w / 2, y1 + 0.06, ann_odd[i], ha="center", va="bottom", fontsize=7.6, color="#1f4e79")
        ax2.text(i + w / 2, y2 + 0.06, f"${ann_two[i]}$", ha="center", va="bottom", fontsize=7.6, color="#873600")

    ax2.set_title(r"(b) $2k \times 2k$ Square Grid Kasteleyn Cokernel Structure", fontweight="bold", pad=8)
    ax2.set_xlabel("Square grid size $2k \\times 2k$")
    ax2.set_ylabel(r"$\log_{10}$ invariant-factor magnitude")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylim(0, 3.55)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_symplectic_and_gaussian_grids.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_kasteleyn_prisms_strips_wheels() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    F = [0, 1]
    L = [2, 1]
    for _ in range(20):
        F.append(F[-1] + F[-2])
        L.append(L[-1] + L[-2])
    A3 = [1, 3]
    for _ in range(10):
        A3.append(4 * A3[-1] - A3[-2])

    # Panel (a): Kasteleyn Prisms C_n [] K_2 Pfaffian across 3 <= n <= 14 (3 residue classes!)
    ns_odd = [n for n in range(3, 15) if n % 2 == 1]
    ns_4r = [n for n in range(3, 15) if n % 4 == 0]
    ns_4r2 = [n for n in range(3, 15) if n % 4 == 2]

    pf_odd = [math.log10(L[n]) for n in ns_odd]
    pf_4r = [math.log10(L[n // 2] ** 2) for n in ns_4r]
    pf_4r2 = [math.log10(5 * (F[n // 2] ** 2)) for n in ns_4r2]

    ax1.plot(ns_odd, pf_odd, "o-", color="#1f4e79", lw=1.8, ms=5.5, label=r"Odd $n$: $\mathrm{Pf} = L_n$ (cyclic $\times 2$)")
    ax1.plot(ns_4r, pf_4r, "s--", color="#2e7d32", lw=1.8, ms=5.5, label=r"$n = 4r$: $\mathrm{Pf} = L_{2r}^2$ ($L_{2r}^4$)")
    ax1.plot(ns_4r2, pf_4r2, "^-.", color="#c0392b", lw=1.8, ms=5.5, label=r"$n = 4r+2$: $\mathrm{Pf} = 5 F_{2r+1}^2$")

    ax1.set_title(r"(a) Kasteleyn Prism ($C_n$, order $2n$) Pfaffian Growth ($3 \leq n \leq 14$)", fontweight="bold", pad=8)
    ax1.set_xlabel("Cycle length $n$  ($N = 2n$ vertices)")
    ax1.set_ylabel(r"$\log_{10} |\mathrm{Pf}(S_{\mathrm{Kast}})|$")
    ax1.set_xticks(range(3, 15))
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True, fontsize=8.0)

    # Panel (b): Ladders 2 x n, 3 x 2m strips, and Even Wheels W_{2m}
    xs_lad = list(range(2, 13))
    ys_lad = [math.log10(F[n + 1]) for n in xs_lad]
    xs_s3 = [2 * m for m in range(1, 7)]
    ys_s3 = [math.log10(A3[m]) for m in range(1, 7)]
    xs_whl = [2 * m for m in range(2, 7)]
    ys_whl = [math.log10(2 * m - 1) for m in range(2, 7)]

    ax2.plot(xs_lad, ys_lad, "o-", color="#1f4e79", lw=1.8, ms=5.0, label=r"Ladder ($2 \times n$): $F_{n+1}$")
    ax2.plot(xs_s3, ys_s3, "s-", color="#c0392b", lw=1.8, ms=5.5, label=r"Strip ($3 \times 2m$): $a_m$ ($4a_{m-1}-a_{m-2}$)")
    ax2.plot(xs_whl, ys_whl, "d--", color="#8e44ad", lw=1.8, ms=5.5, label=r"Even Wheel $W_{2m}$: $2m - 1$")

    ax2.set_title("(b) Cyclic Dimer Cokernels: Ladders, $3 \\times 2m$ Strips, Wheels", fontweight="bold", pad=8)
    ax2.set_xlabel("Length / order parameter ($n$, $2m$)")
    ax2.set_ylabel(r"$\log_{10}$ cyclic Pfaffian generator")
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_kasteleyn_prisms_strips_wheels.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_tournament_dichotomy_paley27() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Rotational Regular T_q^rot vs Square-Free Paley T_q torsion rank & log10 torsion order
    qs = [3, 7, 11, 19, 23]
    paley_log_tors = [((q - 3) / 2) * math.log10(q) for q in qs]
    rot_log_tors = [0.0 for _ in qs]
    x = np.arange(len(qs))
    w = 0.36
    ax1.bar(x - w / 2, paley_log_tors, width=w, color="#1f4e79", label=r"Paley DRT $T_q$: $\log_{10}(q^{(q-3)/2})$")
    ax1.plot(x + w / 2, rot_log_tors, "o", color="#c0392b", ms=6.0,
             label=r"Consecutive-step $T_q^{\mathrm{rot}}$: $|\mathrm{tors}| = 1$ ($\log_{10} = 0$)")
    for i, val in enumerate(paley_log_tors):
        ax1.text(i - w / 2, val + 0.3, f"{val:.1f}", ha="center", va="bottom", fontsize=7.8, color="#1f4e79")
        ax1.text(i + w / 2, 0.45, "0", ha="center", va="bottom", fontsize=7.8, color="#c0392b")
    ax1.set_title(r"(a) Regular Tournament Torsion Dichotomy ($q \equiv 3\;(\mathrm{mod}\;4)$)", fontweight="bold", pad=8)
    ax1.set_xlabel("Tournament order $q$")
    ax1.set_ylabel(r"$\log_{10} |\mathrm{tors}(\mathbb{Z}^q / S(T)\mathbb{Z}^q)|$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([str(q) for q in qs])
    ax1.set_ylim(0, 16.5)
    ax1.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True, fontsize=8.0)

    # Panel (b): Four-tier palindromic 3-adic SNF staircase of Prime-Cube Paley T_27 & Bordered C_28
    # 1-based indices!
    s27 = [1]*8 + [3]*6 + [9]*6 + [27]*6  # nonzero invariant factors of S(T_27)
    c28 = [1]*8 + [3]*6 + [9]*6 + [27]*8  # all 28 invariant factors of C_28
    ax2.step(range(1, len(c28) + 1), [math.log(v, 3) for v in c28], where="mid", lw=2.0, color="#1f4e79",
             label=r"Bordered $C_{28}$: $(1^8, 3^6, 9^6, 27^8)$")
    ax2.step(range(1, len(s27) + 1), [math.log(v, 3) for v in s27], where="mid", lw=1.8, ls="--", color="#c0392b",
             label=r"Unbordered $S(T_{27})$: $(1^8, 3^6, 9^6, 27^6, 0)$")
    ax2.set_title(r"(b) Prime-Cube Paley $T_{27}$ Four-Tier Palindromic $3$-Adic SNF", fontweight="bold", pad=8)
    ax2.set_xlabel("1-based nonzero invariant-factor index $i$")
    ax2.set_ylabel(r"$3$-adic valuation $v_3(s_i)$")
    ax2.set_yticks([0, 1, 2, 3])
    ax2.set_ylim(-0.2, 3.4)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_tournament_dichotomy_paley27.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_symplectic_and_gaussian_grids()
    fig2_kasteleyn_prisms_strips_wheels()
    fig3_tournament_dichotomy_paley27()
    print("F101_FIGURES_GENERATED=True")
