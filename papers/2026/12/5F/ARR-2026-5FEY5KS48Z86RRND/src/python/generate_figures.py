#!/usr/bin/env python3
"""
generate_figures.py
===================
Reproducible 300-DPI figure generator for Frontier F45:
  "Exact Sharp Spanning-Tree and Doubly Nonnegative Bounds for Weighted
   Hermitian Square Energy"
  (AIRR.SCIENCE Record ARR-2026-5FEY5KS48Z86RRND)
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
DATA_PATH = ROOT / "data" / "verification_summary.json"

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.6,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1() -> None:
    """Architecture diagram of the Weighted Hermitian Square-Energy Dual SDP Framework."""
    fig, ax = plt.subplots(figsize=(10.2, 4.9))
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    ax.text(
        5.1, 4.92,
        r"Universal Doubly Nonnegative Dual SDP Framework for Weighted Hermitian Square Energy",
        ha="center", va="center", fontsize=11.3, fontweight="bold", color="#102a43",
    )

    # Top Master Box (Theorem 1.1)
    top_box = mpatches.FancyBboxPatch(
        (0.40, 3.65), 9.40, 1.00,
        boxstyle="round,pad=0.06,rounding_size=0.10",
        facecolor="#eff6ff", edgecolor="#1d4ed8", linewidth=1.5,
    )
    ax.add_patch(top_box)
    ax.text(5.1, 4.44, r"Theorem 1.1: Universal Weighted Hermitian Square-Energy Dual SDP ($A = A_+ - A_-$, $X = A_+ \circ \overline{A_+}$, $Y = A_- \circ \overline{A_-} \in \mathrm{DNN}_n$)",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color="#1e3a8a")
    ax.text(5.1, 3.98,
            r"$\min(s^+(A),\, s^-(A)) \;\geq\; \sup_{M \in \mathcal{M}(G)} \sum_{e=\{u,v\} \in E} \frac{2|M_{uv}|}{1 + |M_{uv}|}\,|A_e|^2 \;\geq\; \sup_{c \geq 0} \sum_{e=\{u,v\} \in E} \frac{2 c_e}{\sqrt{d_u(c) d_v(c)} + c_e}\,|A_e|^2$",
            ha="center", va="center", fontsize=9.3, color="#0f172a")

    # Three Pillar Boxes
    pillars = [
        (0.35, "#fef2f2", "#b91c1c", "#7f1d1d",
         "Theorem 1.2: Sharp MaxST Law",
         [
             r"Tree Edge-Product: $\sum_{e\in T} W_u W_v \leq W^2$",
             r"Ramanujan bound ($\Delta = \Delta(T^*) \geq 2$):",
             r"  $\geq \frac{2}{\min(\sqrt{n-1},\, 2\sqrt{\Delta-1}) + 1}\,\mathrm{MaxST}$",
             r"Unrestricted sharp $\forall n\geq 3$: $K_n(1, b^*)$",
             r"Ham.-path ($\Delta=2$) sharp: $c_2^* = 2/3$",
             r"attained by $A_n^{\mathrm{cyc}} = \frac{2}{3}J_n - \frac{1}{3}L(C_n)$",
         ]),
        (3.60, "#ecfdf5", "#047857", "#065f46",
         "Theorem 1.3: Weighted Vector-Chromatic",
         [
             r"Vector coloring $M_{uv} \leq -\frac{1}{\chi_v(G)-1}$:",
             r"  $\min(s^+, s^-) \geq \frac{2}{\chi_v(G)} \sum_{e} |A_e|^2$",
             r"Equivalently ($\forall$ weighted Hermitian):",
             r"  $\chi_v(G) \geq 1 + \frac{\max(s^+, s^-)}{\min(s^+, s^-)}$",
             r"Weighted Hermitian extension of",
             r"Coutinho-Spier (2023) & $d$-regular bound",
         ]),
        (6.85, "#fffbeb", "#b45309", "#78350f",
         "Theorem 1.4: Unicyclic & MinST",
         [
             r"$S^1$ odd-cycle + alternating tree:",
             r"  $M_e = -\cos(\pi/k)$ on $C_k$, $-1$ off $C_k$",
             r"$\frac{2\cos(\pi/k)}{1+\cos(\pi/k)} \geq \frac{k-1}{k}$ ($\forall$ odd $k \geq 3$)",
             r"Proves $\min(s^+, s^-) \geq \mathrm{MinST}(G, |A|^2)$",
             r"for bipartite, unicyclic, $K_n(a, b)$",
             r"Cycle factor tight at $k=3$; $K_n(a,a)$ exact",
         ]),
    ]

    for x0, fc, ec, tc, title, lines in pillars:
        box = mpatches.FancyBboxPatch(
            (x0, 0.28), 2.98, 2.86,
            boxstyle="round,pad=0.06,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.4,
        )
        ax.add_patch(box)
        ax.annotate("", xy=(x0 + 1.49, 3.19), xytext=(x0 + 1.49, 3.62),
                    arrowprops=dict(arrowstyle="->", lw=1.7, color=ec))
        ax.text(x0 + 1.49, 2.91, title, ha="center", va="center",
                fontsize=8.8, fontweight="bold", color=tc)
        for idx, line in enumerate(lines):
            ax.text(x0 + 0.14, 2.50 - idx * 0.40, line, ha="left", va="center",
                    fontsize=7.8, color="#1e293b")

    plt.tight_layout(pad=0.25)
    plt.savefig(FIG_DIR / "fig1_weighted_square_energy_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    """Two-panel figure: (a) Exact sharpness of 2/(sqrt(n-1)+1) vs bounded-degree; (b) K_n(1, b) valley."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): c*(n) = 2 / (sqrt(n - 1) + 1) across n = 3..257 with exact rational m^4+1 landmarks
    ns = np.geomspace(3, 280, 400)
    c_star = 2.0 / (np.sqrt(ns - 1.0) + 1.0)
    ax1.plot(ns, c_star, color="#dc2626", lw=2.3, label=r"Exact sharp law $c^*(n) = \frac{2}{\sqrt{n-1}+1}$")
    ax1.axhline(2.0 / 3.0, color="#2563eb", ls="--", lw=1.5, label=r"Exact $\Delta=2$ constant $c_2^* = 2/3$")
    cyc_ns = np.array([5, 8, 12, 20, 40, 82, 160, 257])
    ax1.plot(cyc_ns, (2.0 * cyc_ns) / (3.0 * (cyc_ns - 1.0)), color="#1d4ed8", ls=":", marker="^", ms=4.2, lw=1.4,
             label=r"$A_n^{\mathrm{cyc}}$ ratio $\frac{2n}{3(n-1)} \to 2/3$")
    ax1.axhline(2.0 / (2.0 * math.sqrt(2.0) + 1.0), color="#059669", ls="-.", lw=1.5,
                label=r"Ramanujan $\Delta=3$ floor $\frac{2}{2\sqrt{2}+1} \approx 0.5224$")

    rat_ns = [5, 10, 17, 26, 82, 257]
    rat_cs = [2.0 / (math.sqrt(n - 1) + 1.0) for n in rat_ns]
    ax1.scatter(rat_ns, rat_cs, color="#7f1d1d", s=46, zorder=6, label=r"Exact rational $c^*(n)$ ($n=5, 10, 17, \dots$)")

    # Highlight rational full-spectrum extremizers n = 17, 82, 257
    for n_r, lbl, dx, dy in [
        (17, r"$n=17$ ($2/5$)", 24, 0.42),
        (82, r"$n=82$ ($1/5$)", 68, 0.295),
        (257, r"$n=257$ ($2/17$)", 115, 0.215),
    ]:
        cr = 2.0 / (math.sqrt(n_r - 1) + 1.0)
        ax1.annotate(lbl, xy=(n_r, cr), xytext=(dx, dy),
                     fontsize=7.8, fontweight="bold", color="#7f1d1d",
                     arrowprops=dict(arrowstyle="->", color="#7f1d1d", lw=0.95))

    ax1.set_xscale("log")
    ax1.set_xlim(2.6, 320)
    ax1.set_xticks([3, 5, 10, 17, 50, 82, 257])
    ax1.set_xticklabels(["3", "5", "10", "17", "50", "82", "257"])
    ax1.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax1.set_ylim(0.05, 0.98)
    ax1.set_xlabel(r"Graph order $n$ (log scale)")
    ax1.set_ylabel(r"Sharp MaxST ratio $\min(s^+, s^-) / \mathrm{MaxST}$")
    ax1.set_title(r"(a) Exact Sharp $c^*(n)$, Ramanujan $\Delta$, and $A_n^{\mathrm{cyc}} \to 2/3$")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.2)
    ax1.grid(alpha=0.22)

    # Panel (b): Valley of s^-(K_n(1, b)) / MaxST as function of b in (0, 1] for n = 3, 5, 10, 17
    bs = np.linspace(0.01, 1.0, 400)
    curves = [
        (3, "#dc2626", r"$n=3$: min $2(\sqrt{2}-1) \approx 0.8284$"),
        (5, "#2563eb", r"$n=5$: min $2/3 \approx 0.6667$"),
        (10, "#059669", r"$n=10$: min $1/2 = 0.5000$"),
        (17, "#7c3aed", r"$n=17$: min $2/5 = 0.4000$ ($b^*=2/5$)"),
    ]
    for n, col, lbl in curves:
        d = n - 1.0
        m = n - 2.0
        s_neg = m * (bs ** 2) + ((np.sqrt((m * bs) ** 2 + 4.0 * d) - m * bs) / 2.0) ** 2
        ratios = s_neg / d
        ax2.plot(bs, ratios, color=col, lw=2.0, label=lbl)
        b_star = (d ** 0.25) / (math.sqrt(d) + 1.0)
        c_val = 2.0 / (math.sqrt(d) + 1.0)
        ax2.scatter([b_star], [c_val], color=col, s=55, zorder=6, edgecolor="white", linewidth=0.7)

    ax2.set_xlim(0.0, 1.02)
    ax2.set_ylim(0.32, 1.15)
    ax2.set_xlabel(r"Leaf-clique edge weight $b \in (0, 1]$ in $K_n(1, b)$")
    ax2.set_ylabel(r"Normalized negative square energy $s^- / (n - 1)$")
    ax2.set_title(r"(b) Exact AM-GM Minima of $K_n(1, b)$ Matching Dual SDP")
    ax2.legend(loc="upper center", frameon=True, framealpha=0.95, fontsize=7.6)
    ax2.grid(alpha=0.22)

    plt.tight_layout(w_pad=2.2)
    plt.savefig(FIG_DIR / "fig2_exact_maxst_sharpness_and_valley.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3() -> None:
    """Two-panel figure: (a) Odd-cycle cosine Dual SDP beating (k-1)/k; (b) Tree edge-product audit (23 trees)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): Odd cycle k = 3, 5, 7, ..., 25: 2 cos(pi/k) / (1 + cos(pi/k)) vs (k - 1)/k
    ks = np.array([3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25])
    cos_factor = 2.0 * np.cos(np.pi / ks) / (1.0 + np.cos(np.pi / ks))
    minst_ratio = (ks - 1.0) / ks
    ks_ge5 = ks[ks >= 5]
    elem_lb = 2.0 * (1.0 - 5.0 / (ks_ge5 ** 2)) / (2.0 - 5.0 / (ks_ge5 ** 2))

    ax1.plot(ks, cos_factor, color="#dc2626", marker="o", ms=5.0, lw=2.1,
             label=r"$S^1$ Gram factor $\frac{2\cos(\pi/k)}{1+\cos(\pi/k)}$")
    ax1.plot(ks_ge5, elem_lb, color="#7c3aed", ls="--", lw=1.6,
             label=r"Constructive Lean floor $\frac{2(k^2 - 5)}{2k^2 - 5}$ ($k\geq 5$)")
    ax1.plot(ks, minst_ratio, color="#2563eb", marker="s", ms=4.5, lw=1.9,
             label=r"MinST threshold $\frac{k - 1}{k}$")

    ax1.annotate(r"Exact equality at $k=3$: $2/3$", xy=(3, 2.0 / 3.0), xytext=(6.2, 0.755),
                 fontsize=8.2, fontweight="bold", color="#1e3a8a",
                 arrowprops=dict(arrowstyle="->", color="#1e3a8a", lw=1.0))
    ax1.annotate(r"$k=5$: $2/\sqrt{5} \approx 0.8944 > 0.80$", xy=(5, 2.0 / math.sqrt(5)), xytext=(8.5, 0.835),
                 fontsize=8.1, color="#b91c1c",
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=1.0))

    ax1.set_xlim(2.2, 26.0)
    ax1.set_xticks([3, 5, 7, 9, 13, 17, 21, 25])
    ax1.set_ylim(0.62, 1.02)
    ax1.set_xlabel(r"Odd cycle length $k$")
    ax1.set_ylabel(r"Weight retention factor on cycle edges")
    ax1.set_title(r"(a) Unicyclic $S^1$ Gram Factor Strictly Dominating $(k-1)/k$")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.93, fontsize=7.9)
    ax1.grid(alpha=0.22)

    # Panel (b): Suite 2 Tree Edge-Product ratio sum(W_u W_v) / W^2 across all 23 audited weighted trees
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    trees = data["suite2_tree_edge_product"]["tree_edge_product_audits"]
    ratios = [t["edge_prod_sum"] / float(t["W_squared"]) for t in trees]
    colors = []
    for t in trees:
        nm = t["tree"]
        if nm.startswith("Star"):
            colors.append("#dc2626")
        elif nm.startswith("Path"):
            colors.append("#2563eb")
        elif nm.startswith("DoubleStar"):
            colors.append("#d97706")
        elif nm.startswith("BinTree"):
            colors.append("#059669")
        elif nm.startswith("Spider"):
            colors.append("#7c3aed")
        else:
            colors.append("#0284c7")

    x_idx = np.arange(len(trees))
    ax2.bar(x_idx, ratios, color=colors, width=0.72, alpha=0.88)
    ax2.axhline(1.0, color="#111827", ls="--", lw=1.3, label=r"Sharp ceiling $\sum_{e\in T} W_u W_v / W^2 = 1$ (stars only)")

    # Custom color legend
    handles = [
        mpatches.Patch(color="#dc2626", label="Stars (exact = 1)"),
        mpatches.Patch(color="#2563eb", label="Paths"),
        mpatches.Patch(color="#d97706", label="Double stars"),
        mpatches.Patch(color="#059669", label="Binary trees"),
        mpatches.Patch(color="#7c3aed", label="Spiders"),
        mpatches.Patch(color="#0284c7", label="Caterpillars"),
    ]
    ax2.set_xticks(x_idx[::2])
    ax2.set_xticklabels([f"#{i+1}" for i in x_idx[::2]], fontsize=7.8)
    ax2.set_ylim(0, 1.18)
    ax2.set_xlabel(r"Suite 2 weighted tree index (23 exact $\mathbb{Z}$ trees, $n \in [3, 26]$)")
    ax2.set_ylabel(r"Tree Edge-Product ratio $\sum_{e=\{u,v\}} W_u W_v / W^2$")
    ax2.set_title(r"(b) Exact Audit of Tree Edge-Product Law (Equality iff Star)")
    ax2.legend(handles=handles, loc="upper right", ncol=2, frameon=True, framealpha=0.93, fontsize=7.4)
    ax2.grid(axis="y", alpha=0.22)

    plt.tight_layout(w_pad=2.2)
    plt.savefig(FIG_DIR / "fig3_unicyclic_minst_and_tree_edge_product.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("GENERATED 3 FIGURES OK:", [p.name for p in sorted(FIG_DIR.glob("*.png"))])
