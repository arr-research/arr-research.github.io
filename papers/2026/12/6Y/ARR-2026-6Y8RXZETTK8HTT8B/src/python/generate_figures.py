#!/usr/bin/env python3
"""
generate_figures.py
Frontier F59 (ARR-2026-6Y8RXZETTK8HTT8B) — Generate 3 publication-grade 300-DPI figures.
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
    "legend.fontsize": 8.2,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def fig1_imaginary_bilu_linial_rescue() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.3), gridspec_kw={"width_ratios": [1.18, 1.0]})

    # Panel (a): Proof architecture (Greaves-Mohar-O 2019 + Xu 2026 rescue + twin-doubling)
    ax = axes[0]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.8)
    ax.axis("off")
    ax.set_title(r"(a) Complex $\{\pm i\}$ Rescue of Bilu--Linial (Thm 1.1)", fontweight="bold", pad=8)

    boxes = [
        (0.25, 5.0, 9.5, 1.35, "#e8f1fa", "#1f4e79",
         r"Any $d$-regular $G$ (incl. Xu 2026 non-bipartite cubic counterexample)" + "\n"
         + r"Purely imaginary $A(G, iS) = iS$ ($S^T = -S \in \{0, \pm 1\}^{n \times n}$)"),
        (0.25, 2.95, 9.5, 1.55, "#eaf7ea", "#216e39",
         r"Rank-1 Complex Hermitian PSD Decomposition:" + "\n"
         + r"$A(G, iS) + d I_n = \sum_{e=uv} (e_u - i\epsilon_e e_v)(e_u - i\epsilon_e e_v)^*$" + "\n"
         + r"Godsil--Gutman average: $\mathbb{E}_S[\det(x I_n - iS)] = \mu_G(x)$"),
        (0.25, 0.45, 4.55, 1.95, "#fff4e5", "#9c5700",
         r"MSS II Interlacing + Heilmann--Lieb" + "\n"
         + r"(Greaves--Mohar--O 2019)" + "\n"
         + r"$\lambda_1(iS) \leq \rho(\mu_G) \leq 2\sqrt{d-1}$" + "\n"
         + r"$\overline{iS} = -iS \Rightarrow \lambda_n = -\lambda_1$"),
        (5.2, 0.45, 4.55, 1.95, "#f3e8ff", "#5b21b6",
         r"All Graphs of Max Degree $\Delta$" + "\n"
         + r"$\rho(A(G, iS)) \leq 2\sqrt{\Delta - 1}$" + "\n"
         + r"($\Delta$-regular twin-doubling" + "\n"
         + r"+ Cauchy interlacing)"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        rect = plt.Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=1.6, zorder=2)
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.8, color="#111111", zorder=3)

    ax.annotate("", xy=(5.0, 4.52), xytext=(5.0, 4.98), arrowprops=dict(arrowstyle="->", lw=1.8, color="#1f4e79"))
    ax.annotate("", xy=(2.52, 2.42), xytext=(3.8, 2.93), arrowprops=dict(arrowstyle="->", lw=1.8, color="#216e39"))
    ax.annotate("", xy=(7.48, 2.42), xytext=(6.2, 2.93), arrowprops=dict(arrowstyle="->", lw=1.8, color="#216e39"))

    # Panel (b): Certified rho(iS) witness vs matching root vs Ramanujan 2*sqrt(d-1)
    ax2 = axes[1]
    labels = [r"$K_3$" + "\n($d=2$)", r"$C_5$" + "\n($d=2$)", r"$K_4$" + "\n($d=3$)", r"Petersen" + "\n($d=3$)", r"$K_5$" + "\n($d=4$)"]
    S_pet = np.zeros((10, 10), dtype=complex)
    spokes_signs = [1, -1, 1, -1, 1]
    for i in range(5):
        S_pet[i, (i + 1) % 5] = 1j; S_pet[(i + 1) % 5, i] = -1j
        S_pet[5 + i, 5 + (i + 2) % 5] = -1j; S_pet[5 + (i + 2) % 5, 5 + i] = 1j
        S_pet[i, 5 + i] = 1j * spokes_signs[i]; S_pet[5 + i, i] = -1j * spokes_signs[i]
    pet_wit = float(np.max(np.abs(np.linalg.eigvalsh(S_pet))))
    wit_iS = [math.sqrt(3), 2 * math.cos(math.pi / 10), math.sqrt(3), pet_wit, math.sqrt(7)]
    mu_roots = [math.sqrt(3), 2 * math.cos(math.pi / 10), 2.334414, 2.601679, 2.856970]
    ram_bounds = [2.0, 2.0, 2 * math.sqrt(2), 2 * math.sqrt(2), 2 * math.sqrt(3)]

    x = np.arange(len(labels))
    w = 0.26
    ax2.bar(x - w, wit_iS, w, label=r"Certified $\rho(iS)$ (witness on Pet.)", color="#16a34a", edgecolor="#14532d")
    ax2.bar(x, mu_roots, w, label=r"Matching root $\rho(\mu_G)$", color="#2563eb", edgecolor="#1e3a8a")
    ax2.bar(x + w, ram_bounds, w, label=r"Ramanujan $2\sqrt{d-1}$", color="#f59e0b", edgecolor="#78350f")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=8.4)
    ax2.set_ylabel(r"Spectral Radius $\rho$")
    ax2.set_ylim(0, 4.15)
    ax2.set_title(r"(b) Certified $\rho(iS) \leq \rho(\mu_G) \leq 2\sqrt{d-1}$", fontweight="bold", pad=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True, fontsize=7.8)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_imaginary_bilu_linial_rescue.png")
    plt.close(fig)


def fig2_parity_floors_and_mod4_separation() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.3))

    # Panel (a): Complete Four-Class Mod-4 Duality on K_n
    ax1 = axes[0]
    ns = np.arange(3, 25)
    floors = np.array([math.sqrt(n - 1) if n % 2 == 0 else math.sqrt(n) for n in ns])
    ax1.plot(ns, floors, "-", color="#64748b", lw=1.4, alpha=0.7, label=r"Universal floor: $\sqrt{n-1}$ (even), $\sqrt{n}$ (odd)")

    c0 = [4, 8, 12, 16, 20, 24]
    c3 = [3, 7, 11, 15, 19, 23]
    c2 = [6, 10, 14, 18]  # Paley symmetric conference orders (22 excluded: 21 not sum of 2 sq)
    c1 = [5, 9, 13, 17]   # Deleted Paley symmetric conference orders

    ax1.scatter(c0, [math.sqrt(n - 1) for n in c0], color="#dc2626", marker="s", s=54, zorder=5,
                label=r"$n \equiv 0\;(\mathrm{mod}\;4)$: $\{\pm 1\}$ blocked; $\{\pm i\}$ saturates")
    ax1.scatter(c3, [math.sqrt(n) for n in c3], color="#2563eb", marker="D", s=48, zorder=5,
                label=r"$n \equiv 3\;(\mathrm{mod}\;4)$: $\{\pm 1\}$ blocked; $\{\pm i\}$ saturates")
    ax1.scatter(c2, [math.sqrt(n - 1) for n in c2], color="#16a34a", marker="o", s=50, zorder=5,
                label=r"$n \equiv 2\;(\mathrm{mod}\;4)$: $\{\pm i\}$ blocked; $\{\pm 1\}$ saturates")
    ax1.scatter(c1, [math.sqrt(n) for n in c1], color="#d97706", marker="^", s=56, zorder=5,
                label=r"$n \equiv 1\;(\mathrm{mod}\;4)$: $\{\pm i\}$ blocked; $\{\pm 1\}$ saturates")

    ax1.set_xlabel(r"Complete Graph Order $n$")
    ax1.set_ylabel(r"Parity-Refined Spectral-Radius Floor")
    ax1.set_title(r"(a) Complete Four-Class Mod-4 $\{\pm 1\}$ vs. $\{\pm i\}$ Duality", fontweight="bold", pad=8)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True, fontsize=7.2)

    # Panel (b): Exhaustive zero-tolerance comparison on K_3..K_6 showing BOTH directions of separation!
    ax2 = axes[1]
    ks4 = [3, 4, 5, 6]
    r_vals = [2.0, math.sqrt(5), math.sqrt(5), math.sqrt(5)]
    i_vals = [math.sqrt(3), math.sqrt(3), math.sqrt(7), math.sqrt(7)]
    fl_vals = [math.sqrt(3), math.sqrt(3), math.sqrt(5), math.sqrt(5)]

    x = np.arange(len(ks4))
    w = 0.26
    ax2.bar(x - w, fl_vals, w, label=r"Universal floor $\rho_{\mathbb{C}}(K_n)$", color="#64748b", edgecolor="#334155")
    ax2.bar(x, r_vals, w, label=r"Real $\rho_{\{\pm 1\}}(K_n)$ (exhaustive)", color="#dc2626", edgecolor="#7f1d1d")
    ax2.bar(x + w, i_vals, w, label=r"Imaginary $\rho_{\{\pm i\}}(K_n)$ (exhaustive)", color="#2563eb", edgecolor="#1e3a8a")

    ax2.annotate(r"$\{\pm 1\} > \{\pm i\}$", xy=(0.5, 2.38), ha="center", fontsize=8.0, fontweight="bold", color="#b91c1c")
    ax2.annotate(r"$\{\pm i\} > \{\pm 1\}$", xy=(2.5, 2.82), ha="center", fontsize=8.0, fontweight="bold", color="#1d4ed8")

    ax2.set_xticks(x)
    ax2.set_xticklabels([r"$K_3$" + "\n(3 mod 4)", r"$K_4$" + "\n(0 mod 4)", r"$K_5$" + "\n(1 mod 4)", r"$K_6$" + "\n(2 mod 4)"], fontsize=8.4)
    ax2.set_ylabel(r"Minimum Spectral Radius $\rho$")
    ax2.set_title(r"(b) Bidirectional Separation Across $K_3$--$K_6$ (Exact)", fontweight="bold", pad=8)
    ax2.set_ylim(0, 3.65)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True, fontsize=7.8)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_parity_floors_and_mod4_separation.png")
    plt.close(fig)


def fig3_interlacing_root_tree() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.2))

    # Panel (a): K_4 matching polynomial mu_{K_4}(x) = x^4 - 6x^2 + 3 vs extremal imaginary orientations
    ax1 = axes[0]
    xs = np.linspace(-2.6, 2.6, 400)
    mu_k4 = xs**4 - 6 * xs**2 + 3
    edges = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    worst_p = None
    best_p = None
    worst_r = 0.0
    best_r = 1e9
    for bits in itertools.product((-1, 1), repeat=6):
        A = np.zeros((4, 4), dtype=complex)
        for (u, v), s in zip(edges, bits):
            A[u, v] = 1j * s; A[v, u] = -1j * s
        r = float(np.max(np.abs(np.linalg.eigvalsh(A))))
        p = np.poly(A).real
        if r > worst_r:
            worst_r = r; worst_p = p
        if r < best_r:
            best_r = r; best_p = p
    p_worst = np.polyval(worst_p, xs)
    p_best = np.polyval(best_p, xs)

    ax1.axhline(0, color="#111111", lw=1.0)
    ax1.plot(xs, mu_k4, "-", color="#2563eb", lw=2.2, label=r"Expected $\mathbb{E}[\det(xI - iS)] = \mu_{K_4}(x) = x^4 - 6x^2 + 3$")
    ax1.plot(xs, p_best, "--", color="#16a34a", lw=2.0, label=r"Optimal $iS_4$: $(x^2 - 3)^2$ ($\rho = \sqrt{3}$)")
    ax1.plot(xs, p_worst, ":", color="#dc2626", lw=2.0, label=fr"Worst $iS$: $\rho \approx {worst_r:.3f}$")
    ax1.set_ylim(-8, 12)
    ax1.set_xlabel(r"$x$")
    ax1.set_ylabel(r"Characteristic Polynomial Value")
    ax1.set_title(r"(a) Godsil--Gutman Matching Average on $K_4$ ($64$ Orientations)", fontweight="bold", pad=8)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper center", frameon=True, fontsize=7.6)

    # Panel (b): Spectral radius distribution across all 1024 orientations of K_5 highlighting rho_{+-i}(K_5) = sqrt(7) > sqrt(5)
    ax2 = axes[1]
    edges5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    rhos5 = []
    for bits in itertools.product((-1, 1), repeat=10):
        A = np.zeros((5, 5), dtype=complex)
        for (u, v), s in zip(edges5, bits):
            A[u, v] = 1j * s; A[v, u] = -1j * s
        rhos5.append(round(float(np.max(np.abs(np.linalg.eigvalsh(A)))), 5))
    uniq, cnts = np.unique(rhos5, return_counts=True)
    ax2.bar(uniq, cnts, width=0.055, color="#3b82f6", edgecolor="#1e3a8a", zorder=3)
    ax2.axvline(math.sqrt(5), color="#d97706", ls="-.", lw=1.8, label=r"Real floor $\rho_{\{\pm 1\}}(K_5) = \sqrt{5} \approx 2.236$")
    ax2.axvline(2.856970, color="#16a34a", ls="--", lw=1.8, label=r"Matching root $\rho(\mu_{K_5}) \approx 2.857$")
    ax2.axvline(2 * math.sqrt(3), color="#dc2626", ls=":", lw=1.8, label=r"Ramanujan $2\sqrt{3} \approx 3.464$")
    ax2.set_xlabel(r"Spectral Radius $\rho(A(K_5, iS))$")
    ax2.set_ylabel("Number of Orientations (of $1024$)")
    ax2.set_title(r"(b) All $1024$ $\{\pm i\}$ Orientations of $K_5$ ($\min = \sqrt{7} > \sqrt{5}$)", fontweight="bold", pad=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right", frameon=True, fontsize=7.5)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_interlacing_root_tree.png")
    plt.close(fig)


if __name__ == "__main__":
    fig1_imaginary_bilu_linial_rescue()
    fig2_parity_floors_and_mod4_separation()
    fig3_interlacing_root_tree()
    print("GENERATED 3 F59 R2 FIGURES OK")
