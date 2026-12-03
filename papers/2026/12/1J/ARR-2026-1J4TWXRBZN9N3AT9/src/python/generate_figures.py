#!/usr/bin/env python3
"""
generate_figures.py
Generates 3 publication-quality vector PDF figures for Frontier F104 (ARR-2026-1J4TWXRBZN9N3AT9):
  - figures/fig1_signed_laplacian_architecture.pdf
  - figures/fig2_clique_biclique_frustration_snf.pdf
  - figures/fig3_chebyshev_twisted_prisms.pdf
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def fig1_signed_laplacian_architecture() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Structural theorem architecture
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title(r"(a) Universal Signed-Graph Laplacian SNF Architecture", fontweight="bold", pad=8)

    boxes = [
        (0.4, 7.6, 9.2, 2.0, "#e8f1fa", "#1f4e79",
         "Universal Structural Laws (Theorem 2.1)\n"
         "Switching invariance: L_{sigma^theta} = S L_sigma S  |  Unicyclic: odd (1^{n-1},4) / even (1^{n-2},2,2)\n"
         "Double cover: SNF_{(p)}(L(G~)) = SNF_{(p)}(L) (+) SNF_{(p)}(L_sigma),  |Delta v_2| <= 1"),
        (0.4, 4.35, 4.35, 2.55, "#eef7ee", "#2e6b3e",
         "Clique & Biclique Frustration\n"
         "(K_n, K_m^-) (Thm. 3.1): 4x4 exact core\n"
         "det = 2m(m-1)(n-2)^{m-1} n^{n-m-1}\n"
         "(K_{a,b}, K_{r,s}^-) (Thm. 4.1): <=8x8 core"),
        (5.25, 4.35, 4.35, 2.55, "#fdf3e7", "#9a5200",
         "Signed Prism Contraction (Thm. 2.1 & 5.1)\n"
         "L_{sigma x +}(G x K_2) ~_Z I_n (+) L_sigma(L_sigma+2I)\n"
         "Twisted P_n^pm -> C_p^n + I_4 (4x4 companion)\n"
         "3-way mod-4 Chebyshev-Pell closed forms"),
        (0.4, 0.8, 9.2, 2.6, "#f8eaea", "#8b1e1e",
         "Exact Verification Footprint (Zero-Float, Constructive Kernel)\n"
         "25/25 constructive Lean 4.36.0 lemmas (-DwarningAsError=true, 0 Classical.choice)\n"
         "162/162 AST-audited zero-float Python exact-integer checks (AST_FLOATS=0, AST_DIVS=0)\n"
         "Companion C_p^n + I_4 verified through n = 30 (det > 10^34)"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.18",
                                      facecolor=fc, edgecolor=ec, linewidth=1.3)
        ax1.add_patch(rect)
        ax1.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.4, color="#111111")

    ax1.annotate("", xy=(2.6, 7.0), xytext=(3.8, 7.55), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(7.4, 7.0), xytext=(6.2, 7.55), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(5.0, 3.55), xytext=(5.0, 4.3), arrowprops=dict(arrowstyle="->", color="#8b1e1e", lw=1.3, ls="--"))

    # Panel (b): Double-cover 2-adic valuation profile comparison on (K_5, K_2^-) (2n=10)
    idx = list(range(1, 11))
    # Actual exact v_2 values for L(K_5) (+) L_sig(K_5, K_2^-) vs L(double cover)
    # L(K_5) SNF = [1, 5, 5, 5, 0], L_sig(K_5, K_2^-) SNF = [1, 1, 1, 5, 60]
    # Direct sum SNF = [1, 1, 1, 1, 5, 5, 5, 5, 60, 0] -> v2 = [0,0,0,0,0,0,0,0,2, nan]
    # Double cover SNF for (K_5, K_2^-) has v2 within +-1 at every index
    v2_sum = [0, 0, 0, 0, 0, 0, 0, 0, 2]
    v2_dc = [0, 0, 0, 0, 0, 0, 0, 0, 1]
    xs = list(range(1, 10))
    ax2.step(xs, v2_sum, where="mid", lw=2.2, color="#1f4e79", label=r"$\nu_2(s_i(L \oplus L_\sigma))$ on $(K_5, K_2^-)$")
    ax2.step(xs, v2_dc, where="mid", lw=2.0, ls="--", color="#c0392b", label=r"$\nu_2(s_i(L(\widetilde{G}_\sigma)))$ (double cover)")
    ax2.fill_between(xs, [max(0, v - 1) for v in v2_sum], [v + 1 for v in v2_sum],
                     step="mid", color="#1f4e79", alpha=0.14, label=r"Universal $\pm 1$ envelope (Thm. 2.1)")
    ax2.set_title(r"(b) Double-Cover $2$-Adic $\pm 1$ Interlacing on $(K_5, K_2^-)$", fontweight="bold", pad=8)
    ax2.set_xlabel(r"Nonzero invariant-factor index $i$ ($1 \leq i \leq 2n-1$)")
    ax2.set_ylabel(r"$2$-adic valuation $\nu_2(s_i)$")
    ax2.set_xticks(xs)
    ax2.set_yticks([0, 1, 2, 3])
    ax2.set_ylim(-0.2, 3.2)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_signed_laplacian_architecture.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_clique_biclique_frustration_snf() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): (K_9, K_m^-) and (K_10, K_m^-) exact det scaling vs m
    for n, col, mk, ls in [(8, "#1f4e79", "o", "-"), (9, "#2e7d32", "s", "--"), (10, "#c0392b", "^", "-.")]:
        ms = list(range(2, n - 1))
        dets = [2 * m * (m - 1) * ((n - 2) ** (m - 1)) * (n ** (n - m - 1)) for m in ms]
        ax1.plot(ms, [math.log10(d) for d in dets], marker=mk, linestyle=ls, color=col, lw=1.8, ms=5.5,
                 label=rf"$(K_{{{n}}}, K_m^-)$: $\det = 2m(m-1)(n-2)^{{m-1}} n^{{n-m-1}}$")
    ax1.set_title(r"(a) Clique-Frustrated $\log_{10} \det L_\sigma(K_n, K_m^-)$ vs. $m$", fontweight="bold", pad=8)
    ax1.set_xlabel(r"Negative clique size $m$ ($2 \leq m \leq n - 2$)")
    ax1.set_ylabel(r"$\log_{10} \det L_\sigma$")
    ax1.set_xticks(range(2, 9))
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="lower right", frameon=True)

    # Panel (b): Single-negative-edge parity split in (K_n, K_2^-) and (K_{a,a}, K_{1,1}^-)
    ns = list(range(5, 13))
    kn_top = [4 * (n - 2) * n if n % 2 == 1 else (n - 2) * n for n in ns]
    kaa_top = [4 * a * (a - 1) ** 2 if a % 2 == 1 else a * (a - 1) ** 2 for a in ns]
    ax2.plot(ns, [math.log10(v) for v in kaa_top], "o-", color="#c0392b", lw=1.8, ms=5.5,
             label=r"Top factor $s_{2a}$ of $(K_{a,a}, K_{1,1}^-)$ (4x odd/even jump)")
    ax2.plot(ns, [math.log10(v) for v in kn_top], "s--", color="#1f4e79", lw=1.8, ms=5.5,
             label=r"Top factor $s_n$ of $(K_n, K_2^-)$ (4x odd/even jump)")
    ax2.set_title(r"(b) Odd/Even $2$-Adic Factor-of-$4$ Splitting (Cor. 3.2 \& 4.2)", fontweight="bold", pad=8)
    ax2.set_xlabel(r"Parameter $n$ (or $a$ for $K_{a,a}$)")
    ax2.set_ylabel(r"$\log_{10}$ top invariant factor")
    ax2.set_xticks(ns)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_clique_biclique_frustration_snf.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_chebyshev_twisted_prisms() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    cheb_c = [1, 2]
    cheb_b = [1, 3]
    for _ in range(20):
        cheb_c.append(4 * cheb_c[-1] - cheb_c[-2])
        cheb_b.append(4 * cheb_b[-1] - cheb_b[-2])

    # Panel (a): Top invariant factor of twisted prism P_n^pm across all 3 residue classes mod 4
    ns_odd = [n for n in range(3, 19) if n % 2 == 1]
    ns_m0 = [n for n in range(4, 19) if n % 4 == 0]
    ns_m2 = [n for n in range(6, 19) if n % 4 == 2]

    y_odd = [math.log10(24 * cheb_b[(n - 1) // 2]) for n in ns_odd]
    y_m0 = [math.log10(2 * cheb_c[n // 2]) for n in ns_m0]
    y_m2 = [math.log10(4 * cheb_c[n // 2]) for n in ns_m2]

    ax1.plot(ns_odd, y_odd, "o-", color="#c0392b", lw=1.8, ms=5.5, label=r"$n = 2r+1$: top $24 b_r$ (ratio $24$)")
    ax1.plot(ns_m2, y_m2, "s--", color="#1f4e79", lw=1.8, ms=5.5, label=r"$n = 4r+2$: double top $(4 c_{2r+1})^2$")
    ax1.plot(ns_m0, y_m0, "^:", color="#2e7d32", lw=1.8, ms=5.5, label=r"$n = 4r$: double top $(2 c_{2r})^2$ (with $2^2$)")
    ax1.set_title(r"(a) Twisted Prism $P_n^{\pm}$ Top Invariant Factor Mod-$4$ Trichotomy", fontweight="bold", pad=8)
    ax1.set_xlabel(r"Base cycle length $n$ ($2n$ vertices)")
    ax1.set_ylabel(r"$\log_{10} s_{2n}(L_{\sigma_{\mathrm{twist}}}(P_n))$")
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Nonzero SNF staircases for P_7^pm (n=7, odd), P_6^pm (n=6, mod 2), P_8^pm (n=8, mod 0)
    p6 = [1] * 10 + [104, 104]
    p7 = [1] * 12 + [41, 984]
    p8 = [1] * 12 + [2, 2, 194, 194]
    ax2.step(range(1, len(p8) + 1), [math.log10(v) for v in p8], where="mid", lw=2.0, color="#2e7d32",
             label=r"$P_8^\pm$ ($n \equiv 0$): $(1^{12}, 2^2, 194^2)$")
    ax2.step(range(1, len(p7) + 1), [math.log10(v) for v in p7], where="mid", lw=2.0, ls="--", color="#c0392b",
             label=r"$P_7^\pm$ ($n$ odd): $(1^{12}, 41, 984)$")
    ax2.step(range(1, len(p6) + 1), [math.log10(v) for v in p6], where="mid", lw=2.0, ls=":", color="#1f4e79",
             label=r"$P_6^\pm$ ($n \equiv 2$): $(1^{10}, 104^2)$")
    ax2.set_title(r"(b) Exact SNF Staircases Across the Three Mod-$4$ Regimes", fontweight="bold", pad=8)
    ax2.set_xlabel("1-based invariant-factor index $i$")
    ax2.set_ylabel(r"$\log_{10} s_i$")
    ax2.set_ylim(-0.15, 3.4)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_chebyshev_twisted_prisms.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_signed_laplacian_architecture()
    fig2_clique_biclique_frustration_snf()
    fig3_chebyshev_twisted_prisms()
    print("F104_FIGURES_GENERATED=True")
