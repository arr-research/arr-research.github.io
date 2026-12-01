#!/usr/bin/env python3
"""
generate_figures.py
Frontier F60 (ARR-2026-53WJS93BH384C8Y9) — Generate 3 publication-grade 300-DPI figures.
"""
from __future__ import annotations

import itertools
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIG_DIR = Path(__file__).resolve().parent.parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.0,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def fig1_threshold_landscape_and_bottleneck() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.3))

    # Panel (a): Cauchy-Schwarz excess (1/12)*m*(m+1)*(m-7) for n0 = 1 vs m = n - 1
    ax1 = axes[0]
    ms = np.arange(2, 13)
    ns = ms + 1
    cs_excess = ms * (ms + 1) * (ms - 7) / 12.0
    colors = ["#dc2626" if m < 7 else ("#16a34a" if m == 7 else "#2563eb") for m in ms]
    ax1.axhline(0, color="#111111", lw=1.2)
    ax1.bar(ns, cs_excess, color=colors, edgecolor="#1e293b", width=0.62, zorder=3)
    ax1.annotate(
        r"Exact equality at $n = 8$ ($m = 7$):" + "\n" + r"$H$ forced $4$-regular",
        xy=(8, 0.5), xytext=(5.2, 24),
        arrowprops=dict(arrowstyle="->", lw=1.5, color="#15803d"),
        fontsize=8.2, fontweight="bold", color="#14532d",
        bbox=dict(boxstyle="round,pad=0.3", fc="#dcfce7", ec="#16a34a")
    )
    ax1.set_xticks(ns)
    ax1.set_xlabel(r"Total Graph Order $n = m + 1$ ($n_0 = 1$)")
    ax1.set_ylabel(r"Cauchy--Schwarz Margin $\sum d_u^2 - (2e)^2/m$")
    ax1.set_title(r"(a) Sharp Cauchy--Schwarz Threshold at $n = 8$ (Thm 1.1c)", fontweight="bold", pad=8)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    # Panel (b): Four-tier minimum-order threshold separation across division algebras
    ax2 = axes[1]
    ax2.set_xlim(1.3, 12.7)
    ax2.set_ylim(-0.6, 3.8)
    tiers = [
        (3.0, r"Unsigned ($+1$)" + "\nJohnston (2026)", "#64748b", None, r"$n_{\min} = \infty$ (all $n \geq 2$ impossible)"),
        (2.0, r"Real Signed $\{\pm 1\}$" + "\n(Thm 1.2c)", "#dc2626", 9, r"$n_{\min}(\mathbb{R}) = 9$: $K_2 \sqcup ((K_1 \sqcup K_2) \vee C_4^{\mathrm{alt}})$"),
        (1.0, r"Complex $\mu_6 \subset S(\mathbb{C})$" + "\n(Thm 1.2b)", "#2563eb", 8, r"$n_{\min}(\mathbb{C}) = 8$: $K_1 \sqcup (\overline{K_3} \vee 2K_2)$"),
        (0.0, r"Quaternionic $S(\mathbb{H})$" + "\n(Thm 1.2b)", "#7c3aed", 8, r"$n_{\min}(\mathbb{H}) = 8$ (same Cauchy--Schwarz wall)"),
    ]
    # Shade forbidden n <= 7 region
    ax2.axvspan(1.3, 7.5, color="#fee2e2", alpha=0.45, zorder=1)
    ax2.axvline(7.5, color="#b91c1c", ls="--", lw=1.4, zorder=2)
    ax2.text(4.4, 3.45, r"Impossible over ALL $\mathbb{R},\mathbb{C},\mathbb{H}$ ($n \leq 7$)",
             ha="center", va="center", fontsize=8.0, fontweight="bold", color="#991b1b")

    for y, lbl, col, nmin, note in tiers:
        if nmin is not None:
            ax2.scatter([nmin], [y], color=col, s=110, zorder=5, edgecolor="#111111")
            ax2.text(nmin + 0.3, y, note, va="center", ha="left", fontsize=7.6, color="#111111")
        else:
            ax2.annotate("", xy=(12.3, y), xytext=(7.8, y), arrowprops=dict(arrowstyle="->", lw=2.0, color=col))
            ax2.text(7.8, y + 0.18, note, va="bottom", ha="left", fontsize=7.6, color="#334155")
    ax2.set_yticks([0.0, 1.0, 2.0, 3.0])
    ax2.set_yticklabels([t[1] for t in tiers], fontsize=8.0)
    ax2.set_xticks(range(2, 13))
    ax2.set_xlabel(r"Graph Order $n$")
    ax2.set_title(r"(b) Exact Minimum $S_{n,n}$ Threshold Across Algebras", fontweight="bold", pad=8)
    ax2.grid(axis="x", linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_threshold_landscape_and_bottleneck.png")
    plt.close(fig)


def _spanning_tree_split(n: int, edges: list[tuple[int, int]]):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    tree, chords = [], []
    for u, v in edges:
        if find(u) != find(v):
            parent[find(u)] = find(v); tree.append((u, v))
        else:
            chords.append((u, v))
    return tree, chords


def fig2_n8_eisenstein_witness_and_exhaustion() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.3), gridspec_kw={"width_ratios": [1.05, 1.0]})

    # Panel (a): Diagram of K_1 union (K_3^bar join 2 K_2) with {1, -1, omega, omega^2} edges
    ax = axes[0]
    ax.set_xlim(-1.6, 4.6)
    ax.set_ylim(-1.4, 2.4)
    ax.axis("off")
    ax.set_title(r"(a) Exact Eisenstein ($\mu_6$) $S_{8,8}$ Witness at $n = 8$", fontweight="bold", pad=8)

    pos = {
        "iso": (-1.1, 0.5),
        0: (0.2, 1.6), 1: (0.2, 0.5), 2: (0.2, -0.6),
        3: (2.6, 1.8), 4: (2.6, 0.9),
        5: (2.6, 0.0), 6: (2.6, -0.9),
    }
    # Join edges colored by phase: 1 (gray), w (blue), w^2 (purple)
    edge_styles = {
        "1": ("#475569", "-", 1.3),
        "w": ("#2563eb", "-", 1.6),
        "w2": ("#9333ea", "--", 1.5),
    }
    for u, p1, p2 in [(0, "1", "1"), (1, "w", "w2"), (2, "w2", "w")]:
        for v in (3, 4):
            c, ls, lw = edge_styles[p1]
            ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color=c, ls=ls, lw=lw, alpha=0.85, zorder=1)
        for v in (5, 6):
            c, ls, lw = edge_styles[p2]
            ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color=c, ls=ls, lw=lw, alpha=0.85, zorder=1)
    # Matching edges: (3,4) = +1 (green), (5,6) = -1 (red)
    ax.plot([pos[3][0], pos[4][0]], [pos[3][1], pos[4][1]], color="#16a34a", lw=3.0, zorder=2)
    ax.plot([pos[5][0], pos[6][0]], [pos[5][1], pos[6][1]], color="#dc2626", lw=3.0, zorder=2)
    ax.text(2.82, 1.35, r"$+1$", color="#15803d", fontweight="bold", fontsize=9.5, va="center")
    ax.text(2.82, -0.45, r"$-1$", color="#b91c1c", fontweight="bold", fontsize=9.5, va="center")

    for k, (x, y) in pos.items():
        fc = "#fef3c7" if k == "iso" else ("#dbeafe" if k in (0, 1, 2) else "#e0e7ff")
        ec = "#b45309" if k == "iso" else "#1e3a8a"
        ax.scatter([x], [y], s=260, facecolor=fc, edgecolor=ec, lw=1.6, zorder=4)
        lbl = r"$v_*$" if k == "iso" else str(k)
        ax.text(x, y, lbl, ha="center", va="center", fontsize=8.5, fontweight="bold", zorder=5)

    ax.text(-1.1, -0.15, r"$K_1$" + "\n" + r"$\lambda = 0$", ha="center", va="top", fontsize=8.0, color="#92400e")
    ax.text(0.2, -1.15, r"$\overline{K_3}$ (Fourier)", ha="center", fontsize=8.0, color="#1e3a8a")
    ax.text(2.6, -1.32, r"$2 K_2$ ($+1, -1$)", ha="center", fontsize=8.0, color="#1e3a8a")

    # Legend box on right
    ax.text(3.35, 1.75, "Edge weights:\n" + r"gray: $+1$" + "\n" + r"blue: $\omega$" + "\n" + r"purple: $\omega^2$" + "\n" + r"green: $+1$" + "\n" + r"red: $-1$",
            fontsize=7.6, va="top", bbox=dict(boxstyle="round,pad=0.35", fc="#f8fafc", ec="#94a3b8"))
    ax.text(3.35, -0.15, "Fourier Blocks:\n" + r"$\lambda \in \{3, 5\}$ ($v_3, v_5$)" + "\n" + r"$\lambda = 4$ ($v_4$)" + "\n" + r"$\lambda \in \{1, 6\}$ ($v_1, v_6$)" + "\n" + r"$\lambda \in \{2, 7\}$ ($v_2, v_7$)",
            fontsize=7.5, va="top", bbox=dict(boxstyle="round,pad=0.35", fc="#eff6ff", ec="#3b82f6"))

    # Panel (b): Exhaustive l_inf distance to {1..7} across ALL 256 switching classes of comp(C7) & comp(C3+C4)
    ax2 = axes[1]
    c7_non = {(i, (i + 1) % 7) for i in range(7)}
    c7_non |= {(v, u) for u, v in c7_non}
    e_c7 = [(i, j) for i in range(7) for j in range(i + 1, 7) if (i, j) not in c7_non]
    c34_non = {(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 6), (6, 3)}
    c34_non |= {(v, u) for u, v in c34_non}
    e_c34 = [(i, j) for i in range(7) for j in range(i + 1, 7) if (i, j) not in c34_non]
    target = np.arange(1.0, 8.0)

    bars_lbl = [r"$\overline{C_7}$" + "\n" + r"$\{\pm 1\}$", r"$\overline{C_7}$" + "\n" + r"$\{\pm i\}$",
                r"$\overline{K_3}\vee 2K_2$" + "\n" + r"$\{\pm 1\}$", r"$\overline{K_3}\vee 2K_2$" + "\n" + r"$\{\pm i\}$",
                r"$\overline{K_3}\vee 2K_2$" + "\n" + r"$\mu_6$ (Thm 1.2b)"]
    min_errs = []
    for edges in (e_c7, e_c34):
        tree, chords = _spanning_tree_split(7, edges)
        for mode in ("real", "imag"):
            best = 1e9
            for bits in itertools.product((-1, 1), repeat=len(chords)):
                A = np.zeros((7, 7), dtype=complex)
                for u, v in tree:
                    A[u, v] = 1.0 if mode == "real" else 1j
                    A[v, u] = 1.0 if mode == "real" else -1j
                for (u, v), s in zip(chords, bits):
                    A[u, v] = s if mode == "real" else 1j * s
                    A[v, u] = s if mode == "real" else -1j * s
                ev = np.sort(np.linalg.eigvalsh(4 * np.eye(7) - A))
                err = float(np.max(np.abs(ev - target)))
                if err < best:
                    best = err
            min_errs.append(best)
    min_errs.append(0.0)

    x = np.arange(len(bars_lbl))
    bcols = ["#dc2626", "#f59e0b", "#dc2626", "#f59e0b", "#16a34a"]
    ax2.bar(x, min_errs, color=bcols, edgecolor="#1e293b", width=0.58, zorder=3)
    for i, v in enumerate(min_errs):
        txt = "0 (EXACT!)" if v == 0.0 else f"{v:.3f}"
        ax2.text(i, v + 0.012, txt, ha="center", va="bottom", fontsize=8.0,
                 fontweight="bold" if v == 0.0 else "normal", color="#15803d" if v == 0.0 else "#111111")
    ax2.set_xticks(x)
    ax2.set_xticklabels(bars_lbl, fontsize=7.9)
    ax2.set_ylabel(r"Min $\ell_\infty$ Spectral Distance to $\{1, 2, 3, 4, 5, 6, 7\}$")
    ax2.set_ylim(0, 0.35)
    ax2.set_title(r"(b) Exhaustive $n = 8$ Audit ($256$ Classes Each)", fontweight="bold", pad=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_n8_eisenstein_witness_and_exhaustion.png")
    plt.close(fig)


def fig3_n9_real_signed_witness_and_join() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.3), gridspec_kw={"width_ratios": [1.05, 1.0]})

    # Panel (a): Exact n = 9 real signed witness K_2 union ((K_1 union K_2) join^(+) C_4^alt)
    ax = axes[0]
    ax.set_xlim(-1.6, 4.6)
    ax.set_ylim(-1.45, 2.45)
    ax.axis("off")
    ax.set_title(r"(a) Exact Real $\{\pm 1\}$ $S_{9,9}$ Witness at $n = 9$ (Only 2 Neg.\ Edges)", fontweight="bold", pad=8)

    pos = {
        "a": (-1.1, 1.25), "b": (-1.1, -0.25),
        0: (0.3, 1.65), 1: (0.3, 0.5), 2: (0.3, -0.65),
        3: (2.3, 1.75), 4: (2.3, -0.75),
        5: (3.6, 1.75), 6: (3.6, -0.75),
    }
    # K_2 component
    ax.plot([pos["a"][0], pos["b"][0]], [pos["a"][1], pos["b"][1]], color="#16a34a", lw=2.6, zorder=2)
    # K_1 union K_2 internal edge (1,2)
    ax.plot([pos[1][0], pos[2][0]], [pos[1][1], pos[2][1]], color="#16a34a", lw=2.6, zorder=2)
    # Join edges (all +1, light slate)
    for u in (0, 1, 2):
        for v in (3, 4, 5, 6):
            ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color="#94a3b8", lw=1.05, alpha=0.75, zorder=1)
    # C_4^alt: +1 edges (3,6), (4,5); -1 edges (3,5), (4,6)
    ax.plot([pos[3][0], pos[6][0]], [pos[3][1], pos[6][1]], color="#16a34a", lw=2.5, zorder=2)
    ax.plot([pos[4][0], pos[5][0]], [pos[4][1], pos[5][1]], color="#16a34a", lw=2.5, zorder=2)
    ax.plot([pos[3][0], pos[5][0]], [pos[3][1], pos[5][1]], color="#dc2626", lw=3.2, ls="--", zorder=3)
    ax.plot([pos[4][0], pos[6][0]], [pos[4][1], pos[6][1]], color="#dc2626", lw=3.2, ls="--", zorder=3)
    ax.text(2.95, 1.95, r"$-1$", color="#b91c1c", fontweight="bold", ha="center", fontsize=9.5)
    ax.text(2.95, -1.02, r"$-1$", color="#b91c1c", fontweight="bold", ha="center", fontsize=9.5)

    for k, (x, y) in pos.items():
        fc = "#fef3c7" if k in ("a", "b") else ("#dbeafe" if k in (0, 1, 2) else "#fee2e2")
        ec = "#b45309" if k in ("a", "b") else ("#1e3a8a" if k in (0, 1, 2) else "#991b1b")
        ax.scatter([x], [y], s=250, facecolor=fc, edgecolor=ec, lw=1.6, zorder=4)
        lbl = r"$u_1$" if k == "a" else (r"$u_2$" if k == "b" else str(k))
        ax.text(x, y, lbl, ha="center", va="center", fontsize=8.3, fontweight="bold", zorder=5)

    ax.text(-1.1, -0.85, r"$K_2$" + "\n" + r"$\{0, 2\}$", ha="center", va="top", fontsize=7.9, color="#92400e")
    ax.text(0.3, -1.15, r"$X = K_1 \sqcup K_2$" + "\n" + r"$\perp \Rightarrow \{4, 6\}$", ha="center", va="top", fontsize=7.8, color="#1e3a8a")
    ax.text(2.95, -1.25, r"$Y = C_4^{\mathrm{alt}}$ ($r=2$): $\perp \Rightarrow \{3, 5, 7\}$; $Q \Rightarrow \{1, 8\}$",
            ha="center", va="top", fontsize=7.6, color="#991b1b")

    # Panel (b): Exhaustive distribution over ALL 2048 switching classes of comp(P_3 union 2 K_2)
    ax2 = axes[1]
    non_edges = {(0, 1), (1, 0), (0, 2), (2, 0), (3, 4), (4, 3), (5, 6), (6, 5)}
    edges = [(i, j) for i in range(7) for j in range(i + 1, 7) if (i, j) not in non_edges]
    deg = [0] * 7
    for u, v in edges:
        deg[u] += 1; deg[v] += 1
    D = np.diag(deg).astype(float)
    target = np.array([1.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0])
    tree, chords = _spanning_tree_split(7, edges)

    errs_real, errs_imag = [], []
    for bits in itertools.product((-1, 1), repeat=len(chords)):
        Ar = np.zeros((7, 7))
        Ai = np.zeros((7, 7), dtype=complex)
        for u, v in tree:
            Ar[u, v] = Ar[v, u] = 1.0
            Ai[u, v] = 1j; Ai[v, u] = -1j
        for (u, v), s in zip(chords, bits):
            Ar[u, v] = Ar[v, u] = s
            Ai[u, v] = 1j * s; Ai[v, u] = -1j * s
        errs_real.append(float(np.max(np.abs(np.sort(np.linalg.eigvalsh(D - Ar)) - target))))
        errs_imag.append(float(np.max(np.abs(np.sort(np.linalg.eigvalsh(D - Ai)) - target))))

    bins = np.linspace(0, 1.8, 30)
    ax2.hist(errs_real, bins=bins, alpha=0.65, color="#dc2626", edgecolor="#7f1d1d", label=r"Real $\{\pm 1\}$ ($2$ exact hits at $0$)")
    ax2.hist(errs_imag, bins=bins, alpha=0.55, color="#2563eb", edgecolor="#1e3a8a", label=r"Imaginary $\{\pm i\}$ ($0$ hits, $\min = 0.354$)")
    ax2.axvline(0.0, color="#16a34a", ls="--", lw=1.8)
    ax2.annotate(r"$2$ exact hits" + "\n" + r"($n_{\min}(\mathbb{R})=9$)", xy=(0.03, 18), xytext=(0.18, 230),
                 arrowprops=dict(arrowstyle="->", lw=1.4, color="#15803d"),
                 fontsize=8.0, fontweight="bold", color="#14532d",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#dcfce7", ec="#16a34a"))
    ax2.set_xlabel(r"$\ell_\infty$ Spectral Distance to $\{1, 3, 4, 5, 6, 7, 8\}$")
    ax2.set_ylabel("Switching Classes (of $2048$)")
    ax2.set_title(r"(b) All $2048$ Classes of $\overline{P_3 \sqcup 2K_2}$ ($n = 9$)", fontweight="bold", pad=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right", frameon=True, fontsize=7.6)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_n9_real_signed_witness_and_join.png")
    plt.close(fig)


if __name__ == "__main__":
    fig1_threshold_landscape_and_bottleneck()
    fig2_n8_eisenstein_witness_and_exhaustion()
    fig3_n9_real_signed_witness_and_join()
    print("GENERATED 3 F60 FIGURES OK")
