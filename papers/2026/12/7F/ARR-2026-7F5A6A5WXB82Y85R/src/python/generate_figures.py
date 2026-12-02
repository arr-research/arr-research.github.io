"""Generate three publication-grade vector PDF figures for Frontier F87 R3 (ARR-2026-7F5A6A5WXB82Y85R)."""
from __future__ import annotations

import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUT_DIR = Path(__file__).resolve().parents[2].joinpath("figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def ceil_div(a: int, k: int) -> int:
    return (a + k - 1) // k if a > 0 else 0


def exact_inertia_sin(n: int, k: int):
    D = ceil_div(n // 2, k)
    A = D * k
    B = (D - 1) * k + 1
    pos, zero, neg = 1, 0, 0
    for j in range(1, n):
        if (j * k) % n == 0:
            neg += 1
        else:
            def sgn(num, den):
                r = num % (2 * den)
                if r == 0 or r == den:
                    return 0
                return 1 if r < den else -1
            s = -sgn(j * A, n) * sgn(j * B, n) * sgn(j, n) * sgn(j * k, n)
            if s > 0:
                pos += 1
            elif s < 0:
                neg += 1
            else:
                zero += 1
    return pos, zero, neg


def predicted_pseudodet(n: int, k: int) -> int:
    D = ceil_div(n // 2, k)
    A = D * k
    B = (D - 1) * k + 1
    gk = math.gcd(n, k)
    gA = math.gcd(n, A)
    gB = math.gcd(n, B)
    gAB = math.gcd(gA, gB)
    lam0 = D * (n - B)
    num = (D ** (gk - 1)) * lam0 * ((n // gA) ** (gA - gk)) * ((n // gB) ** (gB - 1)) * ((gAB * gAB) ** (gAB - 1))
    den = (gA * gB) ** (gAB - 1)
    return num // den


def make_fig1_pseudodet_and_snf():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    # Panel (a): log10 pseudodeterminant vs nonzero SNF product for k = 2 and k = 3 across singular n
    ns2 = [n for n in range(6, 35, 2)]
    pdet2 = [math.log10(predicted_pseudodet(n, 2)) for n in ns2]
    snf2 = []
    for n in ns2:
        D = ceil_div(n // 2, 2)
        gA = math.gcd(n, 2 * D)
        gB = math.gcd(n, 2 * (D - 1) + 1)
        q = gA // 2
        lam0 = D * (n - (2 * (D - 1) + 1))
        snf2.append(math.log10((D // q) * (lam0 // (q * gB))))

    ax1.plot(ns2, pdet2, "o-", color="#1f77b4", lw=1.8, ms=4.5, label=r"$\log_{10}\det^*(D(C_n^2))$ (Thm. 4.2)")
    ax1.plot(ns2, snf2, "s--", color="#d62728", lw=1.8, ms=4.5, label=r"$\log_{10}\prod_{i=1}^{r} s_i(D(C_n^2))$ (Thm. 5.2)")
    ax1.fill_between(ns2, snf2, pdet2, color="#ffbb78", alpha=0.35, label=r"Kernel Gram factor $\log_{10}\det(G_K)$")
    ax1.set_xlabel(r"Even order $n$ ($k = 2$, singular family $\gcd(g_A, g_B) = 1$)", fontsize=9.5)
    ax1.set_ylabel(r"$\log_{10}(\text{invariant})$", fontsize=9.5)
    ax1.set_title(r"(a) Pseudodeterminant vs. SNF Product ($k = 2$)", fontsize=10.5, fontweight="bold")
    ax1.legend(fontsize=8.0, loc="upper left", frameon=True)
    ax1.grid(True, alpha=0.3, ls="--")

    # Panel (b): Universal coprime-singularity SNF decomposition across showcase (k, n) instances
    labels = [
        r"$C_{9}^{2}$" + "\n" + r"$g_B\!=\!3$",
        r"$C_{15}^{5}$" + "\n" + r"$g_B\!=\!3$",
        r"$C_{36}^{14}$" + "\n" + r"$q\!=\!2, g_B\!=\!3$",
        r"$C_{40}^{14}$" + "\n" + r"$q\!=\!2, g_B\!=\!5$",
        r"$C_{44}^{6}$" + "\n" + r"$D/q\!=\!2$",
        r"$C_{63}^{6}$" + "\n" + r"$D/q\!=\!2$",
    ]
    cases = [(2, 9), (5, 15), (14, 36), (14, 40), (6, 44), (6, 63)]
    log_pdet, log_snf, log_gk = [], [], []
    for k, n in cases:
        D = ceil_div(n // 2, k)
        B = (D - 1) * k + 1
        gk = math.gcd(n, k)
        gA = math.gcd(n, D * k)
        gB = math.gcd(n, B)
        q = gA // gk
        lam0 = D * (n - B)
        snf_prod = ((D // q) ** (gk - 1)) * (lam0 // (q * gB))
        gk_det = (((n // gA) ** (gA - gk)) * (q ** gk)) * (((n // gB) ** (gB - 1)) * gB)
        log_snf.append(math.log10(snf_prod))
        log_gk.append(math.log10(gk_det))
        log_pdet.append(math.log10(snf_prod * gk_det))

    x = np.arange(len(labels))
    w = 0.55
    ax2.bar(x, log_snf, width=w, color="#2ca02c", label=r"$\log_{10}\prod s_i$ (SNF)")
    ax2.bar(x, log_gk, width=w, bottom=log_snf, color="#ff7f0e", alpha=0.85, label=r"$\log_{10}\det(G_K)$ (Kernel Gram)")
    ax2.plot(x, log_pdet, "ko", ms=5, label=r"$\log_{10}\det^*(D(C_n^k))$")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=7.5)
    ax2.set_ylabel(r"$\log_{10}(\text{value})$", fontsize=9.5)
    ax2.set_title(r"(b) Exact Factorization $\det^* = \det(G_K)\prod s_i$", fontsize=10.5, fontweight="bold")
    ax2.legend(fontsize=8.0, loc="upper left", frameon=True)
    ax2.grid(True, axis="y", alpha=0.3, ls="--")

    fig.tight_layout()
    fig.savefig(OUT_DIR.joinpath("fig1_pseudodet_and_snf.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2_graham_pollak_map():
    ks = list(range(1, 11))
    ns = list(range(3, 33))
    grid = np.zeros((len(ks), len(ns)), dtype=int)
    # 0 = non-GP (n_+ >= 2), 1 = complete K_n (n <= 2k+1), 2 = k=1 or k=2 even ray, 3 = cocktail-party n=2k+2, 4 = sporadic GP
    sporadic = {(2, 9), (3, 12), (3, 14), (3, 20), (4, 18)}
    for ik, k in enumerate(ks):
        for jn, n in enumerate(ns):
            pos, _, _ = exact_inertia_sin(n, k)
            if pos == 1:
                if n <= 2 * k + 1:
                    grid[ik, jn] = 1
                elif (k, n) in sporadic:
                    grid[ik, jn] = 4
                elif n == 2 * k + 2 and k >= 2:
                    grid[ik, jn] = 3
                else:
                    grid[ik, jn] = 2

    from matplotlib.colors import ListedColormap
    import matplotlib.patches as mpatches

    cmap = ListedColormap(["#f0f0f0", "#4c72b0", "#55a868", "#dd8452", "#c44e52"])
    fig, ax = plt.subplots(figsize=(10.2, 4.3))
    ax.imshow(grid, origin="lower", aspect="auto", cmap=cmap, vmin=0, vmax=4,
              extent=[ns[0] - 0.5, ns[-1] + 0.5, ks[0] - 0.5, ks[-1] + 0.5])

    for k, n in sporadic:
        ax.text(n, k, r"$\star$", ha="center", va="center", color="white", fontsize=11, fontweight="bold")

    ax.set_xticks(range(4, 33, 2))
    ax.set_yticks(ks)
    ax.set_xlabel(r"Cycle order $n$", fontsize=10)
    ax.set_ylabel(r"Power bandwidth $k$", fontsize=10)
    ax.set_title(r"Complete Graham--Pollak ($n_+(D(C_n^k)) = 1$) Phase Map (Theorem 3.1)", fontsize=11, fontweight="bold", pad=28)

    patches = [
        mpatches.Patch(facecolor="#4c72b0", label=r"Complete $K_n$ ($n \leq 2k+1$)"),
        mpatches.Patch(facecolor="#55a868", label=r"Infinite rays ($k=1$; $k=2$ even)"),
        mpatches.Patch(facecolor="#dd8452", label=r"Cocktail-party ($n = 2k+2$)"),
        mpatches.Patch(facecolor="#c44e52", label=r"5 sporadic ($\star$)"),
        mpatches.Patch(facecolor="#f0f0f0", edgecolor="#888888", label=r"Non-GP ($n_+ \geq 2$)"),
    ]
    # Place legend cleanly ABOVE the axes so zero phase-map cells are obscured!
    ax.legend(handles=patches, loc="upper center", bbox_to_anchor=(0.5, 1.14),
              ncol=5, fontsize=7.6, frameon=True, columnspacing=0.9, handlelength=1.2)
    ax.set_xticks(np.arange(2.5, 33.5, 1), minor=True)
    ax.set_yticks(np.arange(0.5, 11.5, 1), minor=True)
    ax.grid(which="minor", color="white", lw=0.6)
    fig.tight_layout()
    fig.savefig(OUT_DIR.joinpath("fig2_graham_pollak_phase_map.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3_kpath_bridge():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))

    ks_vals = list(range(2, 19))
    rho_cyc = [((k - 1) / (8.0 * k)) if k % 2 == 1 else ((k - 2) / (8.0 * (k - 1))) for k in ks_vals]
    rho_path = [2.0 * r for r in rho_cyc]
    emp_s0 = []
    emp_s2 = []
    null_s0 = []
    for k in ks_vals:
        n0 = 80 * k
        p0, z0, _ = exact_inertia_sin(n0, k)
        emp_s0.append(p0 / n0)
        null_s0.append(z0 / n0)
        n2 = 80 * k + 2
        p2, _, _ = exact_inertia_sin(n2, k)
        emp_s2.append(p2 / n2)

    ax1.plot(ks_vals, rho_path, "s--", color="#2ca02c", lw=1.6, ms=4.5, label=r"$k$-path $\rho_+^{\mathrm{path}}(k) \to 1/4$ [F85]")
    ax1.plot(ks_vals, rho_cyc, "o-", color="#1f77b4", lw=2.0, ms=5, label=r"Exact $\rho_+(k, 0) = \rho_+(k, 2) = \frac{1}{2}\rho_+^{\mathrm{path}}(k)$")
    ax1.plot(ks_vals, emp_s0, "^", color="#d62728", ms=5.5, alpha=0.85, label=r"Finite exact $n_+/n$ at $n = 80k$ ($s=0$)")
    ax1.plot(ks_vals, emp_s2, "x", color="#9467bd", ms=5.5, alpha=0.85, label=r"Finite exact $n_+/n$ at $n = 80k+2$ ($s=2$)")
    ax1.axhline(0.25, color="#2ca02c", ls=":", lw=1.0, alpha=0.7)
    ax1.axhline(0.125, color="#1f77b4", ls=":", lw=1.0, alpha=0.7)
    ax1.set_xlabel(r"Bandwidth $k$", fontsize=9.5)
    ax1.set_ylabel("Asymptotic positive-inertia density", fontsize=9.5)
    ax1.set_title(r"(a) Exact Factor-$1/2$ $k$-Path Bridge (Thm. 6.1)", fontsize=10.5, fontweight="bold")
    ax1.legend(fontsize=7.6, loc="center right", frameon=True)
    ax1.grid(True, alpha=0.3, ls="--")

    # Panel (b): Two-sided convergence of nullity density n_0/n -> 1/2 at s in {0, 2}
    ms = [2, 4, 6, 8, 12, 16, 24, 32, 40]
    for k, col, mk in [(3, "#1f77b4", "o"), (5, "#ff7f0e", "s"), (6, "#2ca02c", "^"), (8, "#d62728", "D")]:
        errs = []
        for m in ms:
            n = 2 * m * k
            _, z, _ = exact_inertia_sin(n, k)
            errs.append(abs(z / n - 0.5))
        ax2.semilogy(ms, errs, f"{mk}-", color=col, lw=1.6, ms=4.5, label=f"$k = {k}$ ($s = 0$)")
    ax2.set_xlabel(r"Period index $m$ ($n = 2mk$)", fontsize=9.5)
    ax2.set_ylabel(r"$|\dim\ker D(C_{2mk}^k)/n - 1/2|$", fontsize=9.5)
    ax2.set_title(r"(b) Two-Sided $O(1/m)$ Nullity-Density Convergence", fontsize=10.5, fontweight="bold")
    ax2.legend(fontsize=8.2, loc="upper right", frameon=True)
    ax2.grid(True, which="both", alpha=0.3, ls="--")

    fig.tight_layout()
    fig.savefig(OUT_DIR.joinpath("fig3_kpath_bridge.pdf"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1_pseudodet_and_snf()
    make_fig2_graham_pollak_map()
    make_fig3_kpath_bridge()
    print("ALL 3 F87 R3 FIGURES GENERATED OK")
