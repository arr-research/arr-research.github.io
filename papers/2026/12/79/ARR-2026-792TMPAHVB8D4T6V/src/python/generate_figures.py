"""Generate 3 publication-quality PDF figures for Frontier F83 (ARR-2026-792TMPAHVB8D4T6V)."""
from __future__ import annotations

import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

OUT_DIR = Path(__file__).resolve().parent.parent.parent / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.2,
    "figure.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def fig1_odd_terminal_pyramid() -> None:
    """Fig 1: Theorem 2.1 — Universal Odd-k Terminal SNF Pyramid (width 2k - 1) vs Even-k (width 2k - 3)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.65), constrained_layout=True)

    colors = ["#1b4f72", "#117a65", "#b9770e", "#922b21"]
    for idx, k in enumerate([3, 5, 7, 9]):
        h = k - 1
        deltas = np.arange(-h, h + 1)
        nullities = h - np.abs(deltas)
        ax1.plot(deltas, nullities, marker="o", ms=4.0, lw=1.8, color=colors[idx],
                 label=rf"Odd $k={k}$ (width $2k-1={2*k-1}$, apex $h={h}$)")
    ax1.axvline(0, color="#555555", ls="--", lw=0.9, alpha=0.7)
    ax1.set_xlabel(r"Offset $\delta = n - (t L_k + L_k - h + 1)$")
    ax1.set_ylabel(r"Nullity $\nu(D(P_n^k)) = (k - 1) - |\delta|$")
    ax1.set_title(r"(a) Odd-$k$ Terminal Nullity Pyramids (Thm. 2.1)")
    ax1.set_xticks(range(-8, 9, 2))
    ax1.set_ylim(-0.3, 8.8)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.6)

    # Panel (b): Parity contrast — Odd k (width 2k-1, 1 nonzero inv factor) vs Even k (width 2k-3, 2 nonzero inv factors)
    ks_odd = np.array([3, 5, 7, 9, 11])
    ks_even = np.array([2, 4, 6, 8, 10])
    ax2.plot(ks_odd, 2 * ks_odd - 1, marker="s", ms=5.5, lw=2.0, color="#1b4f72",
             label=r"Odd $k$: width $2k-1$, apex $\mathrm{SNF}=[(k-1)(t+1),\, 0^{k-1}]$")
    ax2.plot(ks_even, 2 * ks_even - 3, marker="^", ms=5.5, lw=2.0, color="#c0392b", ls="--",
             label=r"Even $k$ (F82): width $2k-3$, apex $[t+1,\, (k-1)(t+1),\, 0^{k-2}]$")
    ax2.fill_between(ks_odd, 2 * ks_odd - 3, 2 * ks_odd - 1, color="#1b4f72", alpha=0.08)
    ax2.set_xlabel(r"Power parameter $k$")
    ax2.set_ylabel(r"Terminal pyramid width")
    ax2.set_title(r"(b) Odd-$k$ vs. Even-$k$ Terminal Pyramid Widths")
    ax2.set_xticks(range(2, 12))
    ax2.set_ylim(0, 23)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.4)

    fig.savefig(OUT_DIR / "fig1_odd_terminal_pyramid.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_even_composite_subpyramids() -> None:
    """Fig 2: Theorem 3.1 (F82 OP1) — Even-k Composite-h Interior Sub-Pyramids for k=10 (h=9) and k=16 (h=15)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.65), constrained_layout=True)

    # Panel (a): k=10 (h=9), n = 2..95 — highlight every sub-pyramid centered at n0 = 10q + 2 with g = gcd(q+1, 9) > 1
    k, h = 10, 9
    for q in range(0, 9):
        g = math.gcd(q + 1, h)
        n0 = q * k + 2
        if g > 1:
            ds = np.arange(-(g - 1), g)
            ns = n0 + ds
            nulls = (g - 1) - np.abs(ds)
            col = "#922b21" if g == h else "#1b4f72"
            lbl = None
            if q == 2:
                lbl = r"Interior $g=3$ (width $2g-1=5$)"
            elif q == 8:
                lbl = r"Terminal $g=9$ (width $2k-3=17$)"
            ax1.plot(ns, nulls, marker="o", ms=3.8, lw=1.8, color=col, label=lbl)
            ax1.fill_between(ns, 0, nulls, color=col, alpha=0.14)
            ax1.annotate(rf"$q={q}$" + "\n" + rf"$g={g}$", xy=(n0, g - 1),
                         xytext=(n0, g - 1 + 0.55), ha="center", fontsize=7.5, color=col)
    ax1.set_xlabel(r"Order $n$ of $D(P_n^{10})$ ($h = 9 = 3^2$)")
    ax1.set_ylabel(r"Nullity $\nu(D(P_n^{10}))$")
    ax1.set_title(r"(a) Composite-$h$ Sub-Pyramids for $k=10$ ($h=9$, Thm. 3.3)")
    ax1.set_xlim(14, 94)
    ax1.set_ylim(-0.3, 9.8)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.8)

    # Panel (b): k=16 (h=15 = 3*5), showing g in {3, 5, 15} sub-pyramids across q = 0..14
    k2, h2 = 16, 15
    seen = set()
    col_map = {3: "#117a65", 5: "#1b4f72", 15: "#922b21"}
    lbl_map = {3: r"$g=3$ (width $5$)", 5: r"$g=5$ (width $9$)", 15: r"$g=15$ (width $29$)"}
    for q in range(0, 15):
        g = math.gcd(q + 1, h2)
        if g > 1:
            n0 = q * k2 + 2
            ds = np.arange(-(g - 1), g)
            ns = n0 + ds
            nulls = (g - 1) - np.abs(ds)
            col = col_map[g]
            lbl = lbl_map[g] if g not in seen else None
            seen.add(g)
            ax2.plot(ns, nulls, marker="o", ms=3.0, lw=1.6, color=col, label=lbl)
            ax2.fill_between(ns, 0, nulls, color=col, alpha=0.14)
    ax2.set_xlabel(r"Order $n$ of $D(P_n^{16})$ ($h = 15 = 3 \times 5$)")
    ax2.set_ylabel(r"Nullity $\nu(D(P_n^{16}))$")
    ax2.set_title(r"(b) Three-Scale Sub-Pyramids for $k=16$ ($h=15$, Thm. 3.3)")
    ax2.set_xlim(30, 246)
    ax2.set_ylim(-0.4, 15.8)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.8)

    fig.savefig(OUT_DIR / "fig2_even_composite_subpyramids.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_odd_2adic_dichotomy() -> None:
    """Fig 3: Theorem 4.1 — Odd-k 2-Adic Valuation Phase Diagram and Width-(2g+1) Sub-Pyramids."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8), constrained_layout=True)

    # Panel (a): 2-adic regime heatmap over odd k in {3,5,7,9,11,13,15} and q+1 in 1..16
    ks = [3, 5, 7, 9, 11, 13, 15]
    q1s = list(range(1, 17))
    grid = np.zeros((len(ks), len(q1s)))
    for i, k in enumerate(ks):
        h = k - 1
        v2h = (h & -h).bit_length() - 1
        for j, q1 in enumerate(q1s):
            v2q = (q1 & -q1).bit_length() - 1
            g = math.gcd(q1, h)
            if v2q > v2h:
                grid[i, j] = 2  # Singular: width-(2g+1) sub-pyramid, nullity g
            elif g >= 2:
                grid[i, j] = 1  # Nonsingular 2-torsion: [2^{g-2}, 2(q+1)]
            else:
                grid[i, j] = 0  # Nonsingular cyclic: [q+1]

    cmap = matplotlib.colors.ListedColormap(["#eaf2f8", "#f9e79f", "#c0392b"])
    ax1.imshow(grid, aspect="auto", cmap=cmap, vmin=0, vmax=2, origin="lower")
    for i, k in enumerate(ks):
        h = k - 1
        v2h = (h & -h).bit_length() - 1
        for j, q1 in enumerate(q1s):
            v2q = (q1 & -q1).bit_length() - 1
            g = math.gcd(q1, h)
            txt = f"{g}" if v2q > v2h else (f"{g}" if g >= 2 else "1")
            col = "white" if v2q > v2h else "#1c2833"
            ax1.text(j, i, txt, ha="center", va="center", fontsize=7.3, fontweight="bold" if v2q > v2h else "normal", color=col)
    ax1.set_xticks(range(len(q1s)))
    ax1.set_xticklabels([str(x) for x in q1s], fontsize=7.5)
    ax1.set_yticks(range(len(ks)))
    ax1.set_yticklabels([rf"$k={k}$ ($v_2={((k-1)&-(k-1)).bit_length()-1}$)" for k in ks], fontsize=7.8)
    ax1.set_xlabel(r"Quotient step $q + 1$")
    ax1.set_title(r"(a) Odd-$k$ $2$-Adic Dichotomy Grid (cell $= g = \gcd(q+1, h)$)")
    p_sing = mpatches.Patch(color="#c0392b", label=r"Singular ($v_2(q+1) > v_2(h)$): width $2g+1$")
    p_tor = mpatches.Patch(color="#f9e79f", label=r"Nonsing. $g\geq 2$: $[2^{g-2}, 2(q+1)]$")
    p_cyc = mpatches.Patch(color="#eaf2f8", label=r"Nonsing. $g=1$: $[q+1]$")
    ax1.legend(handles=[p_sing, p_tor, p_cyc], loc="upper center", bbox_to_anchor=(0.5, -0.20),
               ncol=1, frameon=True, fontsize=7.3)

    # Panel (b): Width-(2g+1) singular sub-pyramids across k=7, 13, 9
    clean_series = [
        ("#c0392b", r"$k=7,\, q+1=4$ ($g=2$, width $5$, $\mathrm{SNF}=[2, 0^{2-|\delta|}]$)", 2),
        ("#1b4f72", r"$k=13,\, q+1=8$ ($g=4$, width $9$, $\mathrm{SNF}=[4, 0^{4-|\delta|}]$)", 4),
        ("#117a65", r"$k=9,\, q+1=16$ ($g=8$, width $17$, $\mathrm{SNF}=[8, 0^{8-|\delta|}]$)", 8),
    ]
    for col, lbl, g_val in clean_series:
        ds = np.arange(-g_val, g_val + 1)
        nulls = g_val - np.abs(ds)
        ax2.plot(ds, nulls, marker="o", ms=3.8, lw=1.8, color=col, label=lbl)
        ax2.fill_between(ds, 0, nulls, color=col, alpha=0.10)
    ax2.axvline(0, color="#555555", ls="--", lw=0.9, alpha=0.7)
    ax2.set_xlabel(r"Offset $\delta = n - (qk + 2)$")
    ax2.set_ylabel(r"Nullity $\nu(D(P_{qk+2+\delta}^k)) = g - |\delta|$")
    ax2.set_title(r"(b) Singular $2$-Adic Width-$(2g+1)$ Sub-Pyramids (Thm. 4.1(a))")
    ax2.set_xticks(range(-8, 9, 2))
    ax2.set_ylim(-0.3, 8.8)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.6)

    fig.savefig(OUT_DIR / "fig3_odd_2adic_dichotomy.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_odd_terminal_pyramid()
    fig2_even_composite_subpyramids()
    fig3_odd_2adic_dichotomy()
    print("FIGURES_GENERATED=3")
