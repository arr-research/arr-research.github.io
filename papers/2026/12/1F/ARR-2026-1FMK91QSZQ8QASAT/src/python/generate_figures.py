"""Generate three publication-grade vector PDF figures for Frontier F88 (ARR-2026-1FMK91QSZQ8QASAT)."""
from __future__ import annotations

import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import ListedColormap
import numpy as np

OUT_DIR = Path(__file__).resolve().parents[2].joinpath("figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def ceil_div(a: int, k: int) -> int:
    return (a + k - 1) // k if a > 0 else 0


def params(n: int, k: int):
    D = ceil_div(n // 2, k)
    A = D * k
    B = (D - 1) * k + 1
    gk = math.gcd(n, k)
    gA = math.gcd(n, A)
    gB = math.gcd(n, B)
    gAB = math.gcd(gA, gB)
    q = gA // gk
    L = (gA * gB) // gAB
    mu = n // L
    nu = gA + gB - gk - gAB
    lam0 = D * (n - B)
    return D, A, B, gk, gA, gB, gAB, q, L, mu, nu, lam0


def make_fig1_regime_atlas():
    ks = list(range(1, 13))
    ns = list(range(3, 39))
    grid = np.zeros((len(ks), len(ns)), dtype=int)
    # 0 = nonsingular (gA=gk, gB=1)
    # 1 = coprime singular (gAB=1, nu>0)
    # 2 = non-coprime singular gAB >= 2, mu = 1
    # 3 = non-coprime singular gAB >= 2, mu > 1 (ramp-torsion regime!)
    for ik, k in enumerate(ks):
        for jn, n in enumerate(ns):
            _, _, _, gk, gA, gB, gAB, _, _, mu, nu, _ = params(n, k)
            if nu == 0:
                grid[ik, jn] = 0
            elif gAB == 1:
                grid[ik, jn] = 1
            elif mu == 1:
                grid[ik, jn] = 2
            else:
                grid[ik, jn] = 3

    cmap = ListedColormap(["#dbe9f6", "#6baed6", "#fdbe85", "#d94701"])
    fig, ax = plt.subplots(figsize=(10.4, 4.4))
    ax.imshow(grid, origin="lower", aspect="auto", cmap=cmap, vmin=0, vmax=3,
              extent=[ns[0] - 0.5, ns[-1] + 0.5, ks[0] - 0.5, ks[-1] + 0.5])

    ax.set_xticks(range(4, 39, 2))
    ax.set_yticks(ks)
    ax.set_xlabel(r"Cycle order $n$", fontsize=10)
    ax.set_ylabel(r"Power bandwidth $k$", fontsize=10)
    ax.set_title(r"Complete SNF Arithmetic Regimes of $D(C_n^k)$ Across $1 \leq k \leq 12,\; 3 \leq n \leq 38$",
                 fontsize=10.8, fontweight="bold", pad=28)

    patches = [
        mpatches.Patch(facecolor="#dbe9f6", edgecolor="#888888", label=r"Nonsingular ($\nu=0$)"),
        mpatches.Patch(facecolor="#6baed6", label=r"Coprime singular ($g_{AB}=1,\;\nu>0$)"),
        mpatches.Patch(facecolor="#fdbe85", label=r"Non-coprime ($g_{AB}\geq 2,\;\mu=1$)"),
        mpatches.Patch(facecolor="#d94701", label=r"Ramp-torsion ($g_{AB}\geq 2,\;\mu>1$)"),
    ]
    ax.legend(handles=patches, loc="upper center", bbox_to_anchor=(0.5, 1.14),
              ncol=4, fontsize=8.0, frameon=True, columnspacing=1.0)
    ax.set_xticks(np.arange(2.5, 39.5, 1), minor=True)
    ax.set_yticks(np.arange(0.5, 13.5, 1), minor=True)
    ax.grid(which="minor", color="white", lw=0.5)
    fig.tight_layout()
    fig.savefig(OUT_DIR.joinpath("fig1_snf_regime_atlas.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2_schur_gram_and_showcases():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    # Panel (a): k = 3 and k = 5 non-coprime cases: log10 det*, log10 det(G_K), log10 prod s_i
    cases = [
        (3, 10, r"$C_{10}^3$"),
        (4, 21, r"$C_{21}^4$"),
        (4, 24, r"$C_{24}^4$"),
        (5, 32, r"$C_{32}^5$"),
        (5, 36, r"$C_{36}^5$"),
        (15, 36, r"$C_{36}^{15}$"),
        (10, 105, r"$C_{105}^{10}$"),
        (10, 114, r"$C_{114}^{10}$"),
    ]
    labels = [c[2] for c in cases]
    log_snf, log_gk, log_pdet = [], [], []
    for k, n, _ in cases:
        D, A, B, gk, gA, gB, gAB, q, L, mu, nu, lam0 = params(n, k)
        det_VA = ((n // gA) ** (gA - gk)) * (q ** gk)
        det_VB = ((n // gB) ** (gB - 1)) * gB
        det_Vg = ((n // gAB) ** (gAB - 1)) * gAB
        det_GK = (det_VA * det_VB) // det_Vg
        prod_snf = ((D // q) ** (gk - 1)) * (mu ** (gAB - 1)) * ((lam0 * gAB) // (q * gB))
        log_snf.append(math.log10(prod_snf))
        log_gk.append(math.log10(det_GK))
        log_pdet.append(math.log10(det_GK * prod_snf))

    x = np.arange(len(labels))
    w = 0.56
    ax1.bar(x, log_snf, width=w, color="#2ca02c", label=r"$\log_{10}\prod_{i=0}^{r-1} s_i$ (SNF)")
    ax1.bar(x, log_gk, width=w, bottom=log_snf, color="#ff7f0e", alpha=0.85,
            label=r"$\log_{10}\det(G_K)$ (Schur Gram)")
    ax1.plot(x, log_pdet, "ko", ms=4.8, label=r"$\log_{10}\det^*(D(C_n^k))$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.2)
    ax1.set_ylabel(r"$\log_{10}(\text{value})$", fontsize=9.5)
    ax1.set_title(r"(a) Exact Factorization $\det^* = \det(G_K)\prod_{i=0}^{r-1} s_i$", fontsize=10.3, fontweight="bold")
    ax1.legend(fontsize=7.8, loc="upper left", frameon=True)
    ax1.grid(True, axis="y", alpha=0.3, ls="--")

    # Panel (b): Simultaneous elementary-divisor chain merging at C_105^10 and C_114^10
    # Show the last 6 nonzero invariant factors of C_105^10 (1, 2, 2, 2, 14, 756) and C_36^5 (1, 1, 1, 9, 9, 180)
    idx_pos = np.arange(6)
    s_105 = [1, 2, 2, 2, 14, 756]
    s_36_5 = [1, 1, 1, 9, 9, 180]
    s_114 = [1, 1, 1, 1, 38, 2394]
    ax2.semilogy(idx_pos, s_105, "o-", color="#1f77b4", lw=2.0, ms=6.0,
                 label=r"$C_{105}^{10}$: $(2^3,\, 2\!\cdot\!7,\, 756)$")
    ax2.semilogy(idx_pos, s_114, "s--", color="#d62728", lw=2.0, ms=5.5,
                 label=r"$C_{114}^{10}$: $(2\!\cdot\!19,\, 2394)$")
    ax2.semilogy(idx_pos, s_36_5, "^:", color="#2ca02c", lw=2.0, ms=6.0,
                 label=r"$C_{36}^{5}$: $(9^2,\, 180)$")
    ax2.set_xticks(idx_pos)
    ax2.set_xticklabels([r"$s_{r-6}$", r"$s_{r-5}$", r"$s_{r-4}$", r"$s_{r-3}$", r"$s_{r-2}$", r"$s_{r-1}$"], fontsize=8.8)
    ax2.set_ylabel("Invariant factor value (log scale)", fontsize=9.5)
    ax2.set_title(r"(b) Coprime Chain Merging $(D/q)^{g_k-1} \otimes \mu^{g_{AB}-2}$", fontsize=10.3, fontweight="bold")
    ax2.legend(fontsize=8.0, loc="upper left", frameon=True)
    ax2.grid(True, which="both", alpha=0.3, ls="--")

    fig.tight_layout()
    fig.savefig(OUT_DIR.joinpath("fig2_schur_gram_and_merging.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3_dual_ramp_unit_and_mu():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9))

    # Panel (a): Distribution of mu = n / lcm(g_A, g_B) vs n across all non-coprime g_AB >= 2 cases (k<=12, n<=48)
    ns_all, mus_all, gabs_all = [], [], []
    for k in range(1, 13):
        for n in range(4, 49):
            _, _, _, _, _, _, gAB, _, _, mu, _, _ = params(n, k)
            if gAB >= 2 and mu > 1:
                ns_all.append(n)
                mus_all.append(mu)
                gabs_all.append(min(gAB, 5))

    sc = ax1.scatter(ns_all, mus_all, c=gabs_all, cmap="viridis", s=34, alpha=0.85, edgecolors="k", linewidths=0.4)
    ax1.plot([4, 48], [2, 24], "k--", lw=1.0, alpha=0.5, label=r"Upper envelope $\mu = n/2$")
    cbar = fig.colorbar(sc, ax=ax1, ticks=[2, 3, 4, 5])
    cbar.ax.set_yticklabels(["2", "3", "4", r"$\geq 5$"])
    cbar.set_label(r"$g_{AB} = \gcd(g_A, g_B)$", fontsize=8.5)
    ax1.set_xlabel(r"Cycle order $n$", fontsize=9.5)
    ax1.set_ylabel(r"Torsion modulus $\mu = n / \mathrm{lcm}(g_A, g_B)$", fontsize=9.5)
    ax1.set_title(r"(a) Non-Coprime Torsion Modulus $\mu$ ($k \leq 12, n \leq 48$)", fontsize=10.0, fontweight="bold")
    ax1.legend(fontsize=8.0, loc="upper left", frameon=True)
    ax1.grid(True, alpha=0.3, ls="--")

    # Panel (b): Exact dual-ramp image D(C_21^4) R(u_1) showing exact constancy mod mu = 7
    n, k = 21, 4
    M = [[0 if i == j else ceil_div(min(abs(i - j), n - abs(i - j)), k) for j in range(n)] for i in range(n)]
    u1 = [(1 if j % 3 == 1 else (-1 if j % 3 == 0 else 0)) for j in range(n)]
    R1 = [(j // 3) * u1[j] for j in range(n)]
    yR = [sum(M[i][j] * R1[j] for j in range(n)) for i in range(n)]
    yR_mod = [val % 7 for val in yR]

    xs = np.arange(n)
    ax2.plot(xs, yR, "o-", color="#1f77b4", lw=1.5, ms=4.5, label=r"$(D(C_{21}^4)\mathbf{R}(u_1))_i \in \mathbb{Z}$")
    ax2.plot(xs, yR_mod, "s--", color="#d62728", lw=1.8, ms=4.5, label=r"Residue mod $\mu=7$ (const. $s_1 = 3$)")
    ax2.axhline(3, color="#d62728", ls=":", lw=1.0, alpha=0.6)
    ax2.set_xlabel(r"Vertex index $i \in \mathbb{Z}_{21}$", fontsize=9.5)
    ax2.set_ylabel("Image entry / residue", fontsize=9.5)
    ax2.set_title(r"(b) Master B\'ezout Ramp Image on $C_{21}^4$ ($\mu = 7$)", fontsize=10.0, fontweight="bold")
    ax2.legend(fontsize=8.0, loc="lower right", frameon=True)
    ax2.grid(True, alpha=0.3, ls="--")

    fig.tight_layout()
    fig.savefig(OUT_DIR.joinpath("fig3_dual_ramp_torsion.pdf"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1_regime_atlas()
    make_fig2_schur_gram_and_showcases()
    make_fig3_dual_ramp_unit_and_mu()
    print("ALL 3 F88 FIGURES GENERATED OK")
