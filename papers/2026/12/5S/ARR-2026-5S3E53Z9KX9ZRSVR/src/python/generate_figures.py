#!/usr/bin/env python3
"""
generate_figures.py
Generates 3 publication-quality vector PDF figures for Frontier F103 (ARR-2026-5S3E53Z9KX9ZRSVR):
  - figures/fig1_universal_decoupling_architecture.pdf
  - figures/fig2_hamming_hdq_snf_laws.pdf
  - figures/fig3_johnson_jnk_snf_laws.pdf
"""
from __future__ import annotations

import math
from math import comb, gcd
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
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def fig1_universal_decoupling_architecture() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): Architecture schematic
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title(r"(a) Universal Low-Rank Primitive Metric Decoupling", fontweight="bold", pad=8)

    boxes = [
        (0.4, 7.55, 9.2, 2.0, "#e8f1fa", "#1f4e79",
         "Universal Meta-Theorem (Theorem 2.1):  D(G) = P^T M P  (2r <= N)\n"
         "Disjoint unimodular V_1, V_2  =>  D^L(G) ~_Z t I_{N-2r} (+) B_-\n"
         "When s_r(M) | t:  B_mp ~_Z SNF(M) (+) SNF(t (t M^{-1} -+ G_P))"),
        (0.4, 4.3, 4.35, 2.5, "#eef7ee", "#2e6b3e",
         "q-ary Hamming H(d, q) (Thm. 3.2)\n"
         "r = d(q-1)+1,  t = d(q-1)q^{d-1}\n"
         "d >= 3: antipodal V_2; d=2: shifted V_2\n"
         "Exact D, D^L + Rook D^Q(H(2,q))"),
        (5.25, 4.3, 4.35, 2.5, "#fdf3e7", "#9a5200",
         "Johnson J(n, k) (Thm. 4.1)\n"
         "r = n,  c = C(n-2,k-1),  t = (n-1)c\n"
         "k=2: dual 5-cycles; k>=3: shift-3 stars\n"
         "D^L: 1^{n-2}, g, k(n-k)/g, t^{N-2n}, ct, (nct)^{n-2}, 0"),
        (0.4, 0.75, 9.2, 2.65, "#f8eaea", "#8b1e1e",
         "Dimensional Collapse Verified Across Exponentially Large Schemes\n"
         "H(5, 3): 243x243 -> 22x22 core  |  H(4, 4): 256x256 -> 26x26 core\n"
         "J(12, 5): 792x792 -> 24x24 core  |  J(14, 6): 3003x3003 -> 28x28 core\n"
         "24/24 constructive Lean 4.36.0 lemmas  +  106/106 zero-float Python checks"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.18",
                                      facecolor=fc, edgecolor=ec, linewidth=1.3)
        ax1.add_patch(rect)
        ax1.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.5, color="#111111")

    ax1.annotate("", xy=(2.6, 6.95), xytext=(3.8, 7.5), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(7.4, 6.95), xytext=(6.2, 7.5), arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.4))
    ax1.annotate("", xy=(5.0, 3.55), xytext=(5.0, 4.25), arrowprops=dict(arrowstyle="->", color="#8b1e1e", lw=1.3, ls="--"))

    # Panel (b): Compression ratio N / (2r) for Hamming and Johnson schemes
    labels = ["H(3,3)", "H(4,3)", "H(5,3)", "H(4,4)", "J(8,3)", "J(10,4)", "J(12,5)", "J(14,6)"]
    full_N = [27, 81, 243, 256, 56, 210, 792, 3003]
    core_2r = [14, 18, 22, 26, 16, 20, 24, 28]
    ratios = [N / c for N, c in zip(full_N, core_2r)]
    cols = ["#2e7d32"] * 4 + ["#c0392b"] * 4
    xs = list(range(len(labels)))
    ax2.bar(xs, [math.log10(v) for v in full_N], width=0.38, color="#b0c4de", label=r"Full ambient $\log_{10} N$")
    ax2.bar([x + 0.38 for x in xs], [math.log10(v) for v in core_2r], width=0.38, color=cols, label=r"Compressed core $\log_{10}(2r)$")
    for x, r in zip(xs, ratios):
        ax2.text(x + 0.19, math.log10(full_N[x]) + 0.06, f"{r:.1f}x", ha="center", va="bottom", fontsize=7.2)
    ax2.set_title(r"(b) Exact Unimodular Matrix Compression $N \to 2r$", fontweight="bold", pad=8)
    ax2.set_xticks([x + 0.19 for x in xs])
    ax2.set_xticklabels(labels, rotation=22, ha="right")
    ax2.set_ylabel(r"$\log_{10}$ matrix dimension")
    ax2.set_ylim(0, 3.9)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_universal_decoupling_architecture.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_hamming_hdq_snf_laws() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): H(3, 3) (N=27) nonzero SNF staircase of D vs D^L
    h33_D = [1] * 5 + [3, 18]
    h33_DL = [1] * 5 + [3, 18] + [54] * 13 + [1134] * 3 + [3402] * 3
    ax1.step(range(1, len(h33_DL) + 1), [math.log10(v) for v in h33_DL], where="mid", lw=2.0, color="#1f4e79",
             label=r"$D^L(H(3,3))$: $(1^5, 3, 18, 54^{13}, 1134^3, 3402^3, 0)$")
    ax1.step(range(1, len(h33_D) + 1), [math.log10(v) for v in h33_D], where="mid", lw=2.2, ls=":", color="#c0392b",
             label=r"$D(H(3,3))$: rank $7$ $(1^5, 3, 18, 0^{20})$")
    ax1.set_title(r"(a) Ternary Cube $H(3,3)$ ($N=27$) Shared Prefix & Two-Tier Tail", fontweight="bold", pad=8)
    ax1.set_xlabel("1-based nonzero invariant-factor index $i$")
    ax1.set_ylabel(r"$\log_{10} s_i$")
    ax1.set_ylim(-0.15, 4.1)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Rook H(2, q) (4 <= q <= 10): top invariant factors of D^L vs D^Q
    qs = list(range(4, 11))
    tr = [2 * q * (q - 1) for q in qs]
    dl_top = [t * (2 * q - 1) * q for q, t in zip(qs, tr)]
    dq_top = [t * (2 * q - 3) * (2 * q * q) for q, t in zip(qs, tr)]
    ax2.plot(qs, [math.log10(v) for v in dq_top], "o-", color="#c0392b", lw=1.8, ms=5.5,
             label=r"Top $D^Q(H(2,q)) = 2 q^2 (2q-3) t$")
    ax2.plot(qs, [math.log10(v) for v in dl_top], "s--", color="#1f4e79", lw=1.8, ms=5.5,
             label=r"Top $D^L(H(2,q)) = q (2q-1) t$")
    ax2.plot(qs, [math.log10(v) for v in tr], "^:", color="#2e7d32", lw=1.8, ms=5.5,
             label=r"Bulk plateau $t = 2q(q-1)$")
    ax2.set_title(r"(b) Rook Graph $H(2,q)$ Distance Operator Scaling ($4 \leq q \leq 10$)", fontweight="bold", pad=8)
    ax2.set_xlabel("Alphabet size $q$ ($N = q^2$ vertices)")
    ax2.set_ylabel(r"$\log_{10}$ invariant factor")
    ax2.set_xticks(qs)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_hamming_hdq_snf_laws.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_johnson_jnk_snf_laws() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

    # Panel (a): J(7, 3) (N=35) and J(6, 3) (N=20) nonzero D^L staircases
    j73_DL = [1] * 6 + [12] + [60] * 21 + [600] + [4200] * 5
    j63_DL = [1] * 4 + [3, 3] + [30] * 8 + [180] + [1080] * 4
    ax1.step(range(1, len(j73_DL) + 1), [math.log10(v) for v in j73_DL], where="mid", lw=2.0, color="#1f4e79",
             label=r"$D^L(J(7,3))$ ($N=35$, $g=1$, top $4200^5$)")
    ax1.step(range(1, len(j63_DL) + 1), [math.log10(v) for v in j63_DL], where="mid", lw=2.0, ls="--", color="#c0392b",
             label=r"$D^L(J(6,3))$ ($N=20$, $g=3$, top $1080^4$)")
    ax1.set_title(r"(a) Johnson Graph $D^L(J(n,3))$ Nonzero SNF Staircases", fontweight="bold", pad=8)
    ax1.set_xlabel("1-based nonzero invariant-factor index $i$")
    ax1.set_ylabel(r"$\log_{10} s_i(D^L)$")
    ax1.set_ylim(-0.15, 4.2)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Top invariant factor n * c * t across J(n, k) for k = 2, 3, 4
    for k, col, mk, ls in [(2, "#1f4e79", "o", "-"), (3, "#2e7d32", "s", "--"), (4, "#c0392b", "^", "-.")]:
        ns = list(range(max(5, 2 * k), 15))
        vals = []
        for n in ns:
            c = comb(n - 2, k - 1)
            t = (n - 1) * c
            vals.append(math.log10(n * c * t))
        ax2.plot(ns, vals, marker=mk, linestyle=ls, color=col, lw=1.8, ms=5.2,
                 label=rf"$k = {k}$: top $n c t = n(n-1)\binom{{n-2}}{{{k-1}}}^2$")
    ax2.set_title(r"(b) Top $D^L(J(n,k))$ Invariant Factor Growth ($n \leq 14$)", fontweight="bold", pad=8)
    ax2.set_xlabel("Ground-set size $n$")
    ax2.set_ylabel(r"$\log_{10}(n c t)$")
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_johnson_jnk_snf_laws.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_universal_decoupling_architecture()
    fig2_hamming_hdq_snf_laws()
    fig3_johnson_jnk_snf_laws()
    print("F103_FIGURES_GENERATED=True")
