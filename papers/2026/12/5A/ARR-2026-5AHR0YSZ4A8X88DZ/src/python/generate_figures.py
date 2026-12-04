#!/usr/bin/env python3
"""Generate clean publication-grade vector PDF figures for F133 (Crown & Mobius SNFs)."""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "figures"
DATA_JSON = ROOT / "data" / "f133_exact_verification.json"

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def cheb_T2(m: int) -> int:
    a, b = 1, 2
    if m == 0:
        return a
    for _ in range(m - 1):
        a, b = b, 4 * b - a
    return b


def cheb_V4(m: int) -> int:
    a, b = 1, 3
    if m == 0:
        return a
    for _ in range(m - 1):
        a, b = b, 4 * b - a
    return b


def pell_H(m: int) -> int:
    a, b = 1, 3
    if m == 1:
        return a
    for _ in range(m - 2):
        a, b = b, 2 * b + a
    return b


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    _ = json.loads(DATA_JSON.read_text(encoding="utf-8"))

    # Figure 1: Crown Graph S_n^0 Spectral Invariants Across A, L/Q, D
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ns = list(range(3, 14))
    top_A = [n - 1 for n in ns]
    top_LQ = [n * (n - 1) * (n - 2) for n in ns]
    top_D = [6 if n in (3, 4) else (6 * (n - 4)) // math.gcd(n - 4, 3) for n in ns]

    ax1.semilogy(ns, top_LQ, "o-", color="#1b4f72", lw=1.8, label=r"$s_{2n-1}(L)=s_{2n-1}(Q)=n(n-1)(n-2)$")
    ax1.semilogy(ns, top_D, "s--", color="#922b21", lw=1.8, label=r"$s_{\mathrm{top}}(D(S_n^0))$ (drop at $n \equiv 1\ (\mathrm{mod}\ 3)$)")
    ax1.semilogy(ns, top_A, "^:", color="#1e8449", lw=1.8, label=r"$s_{2n}(A)=n-1$")
    ax1.set_xlabel(r"Crown half-size $n$ ($S_n^0 = K_{n,n} - n K_2$, $2n$ vertices)")
    ax1.set_ylabel("Invariant factor magnitude (log scale)")
    ax1.set_title("(a) Top Invariant Factors Across $A, L, Q, D$")
    ax1.grid(True, alpha=0.3, which="both")
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True)

    rank_D = [4 if n == 3 else (4 if n == 4 else n + 1) for n in ns]
    null_D = [2 * n - r for n, r in zip(ns, rank_D)]
    ax2.plot(ns, [2 * n for n in ns], "k--", lw=1.2, label=r"Ambient $N = 2n$")
    ax2.plot(ns, rank_D, "o-", color="#7d3c98", lw=1.8, label=r"$\operatorname{rank}(D(S_n^0))$ ($4$ at $n=4$, else $n+1$)")
    ax2.plot(ns, null_D, "d-", color="#b9770e", lw=1.8, label=r"Nullity $2n - \operatorname{rank}(D)$")
    ax2.set_xlabel(r"Crown half-size $n$")
    ax2.set_ylabel("Matrix rank / nullity count")
    ax2.set_title(r"(b) Crown Distance Rank Singularity ($n = 4$)")
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper left", fontsize=8.0, frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_crown_invariant_spectra.pdf")
    plt.close(fig)

    # Figure 2: Mobius Ladder M_{2n} Adjacency Mod-6 Periodicity & Laplacian Chebyshev Scaling
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    mns = list(range(3, 15))
    null_A = [4 if n % 6 == 3 else (2 if n % 6 == 0 else 0) for n in mns]
    colors = ["#c0392b" if v == 4 else ("#2980b9" if v == 2 else "#7f8c8d") for v in null_A]
    ax1.bar(mns, null_A, color=colors, edgecolor="#1c2833", width=0.65)
    ax1.set_xlabel(r"Half-order $n$ of Möbius ladder $M_{2n}$")
    ax1.set_ylabel(r"Adjacency nullity $\operatorname{nullity}(A(M_{2n}))$")
    ax1.set_title(r"(a) Exact Mod-6 Periodicity of $\operatorname{nullity}(A(M_{2n}))$")
    ax1.set_xticks(mns)
    ax1.set_ylim(0, 5.2)
    ax1.grid(True, axis="y", alpha=0.3)
    for n_val, v in zip(mns, null_A):
        if v > 0:
            ax1.text(n_val, v + 0.15, str(v), ha="center", va="bottom", fontsize=8.5, fontweight="bold")

    odd_ns = [n for n in mns if n % 2 == 1]
    even_ns = [n for n in mns if n % 2 == 0]
    vm_vals = [cheb_V4((n - 1) // 2) for n in odd_ns]
    um_vals = [cheb_T2(n // 2) for n in even_ns]
    ax2.semilogy(odd_ns, vm_vals, "o-", color="#8e44ad", lw=1.8, label=r"Odd $n$: $V_m(2)$ ($m=(n-1)/2$)")
    ax2.semilogy(even_ns, um_vals, "s--", color="#16a085", lw=1.8, label=r"Even $n$: $T_m(2)$ ($m=n/2$)")
    ax2.set_xlabel(r"Half-order $n$ of Möbius ladder $M_{2n}$")
    ax2.set_ylabel("Chebyshev torsion modulus (log scale)")
    ax2.set_title(r"(b) Exponential Chebyshev Torsion in $\operatorname{SNF}(L(M_{2n}))$")
    ax2.set_xticks(mns)
    ax2.grid(True, alpha=0.3, which="both")
    ax2.legend(loc="upper left", fontsize=8.2, frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_mobius_adj_laplacian_chebyshev.pdf")
    plt.close(fig)

    # Figure 3: Mobius Distance Matrix Parity Bifurcation (Odd Quadratic vs Even Pell-Lucas)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    mns_d = list(range(3, 21))
    odd_ns_d = [n for n in mns_d if n % 2 == 1]
    even_ns_d = [n for n in mns_d if n % 2 == 0]
    odd_top_D = [(n + 1) ** 2 - 2 for n in odd_ns_d]
    even_hm = [pell_H(n // 2) for n in even_ns_d]
    even_top_D = [
        (pell_H(n // 2) * (2 * (n // 2) ** 2 + 2 * (n // 2) - 1))
        // math.gcd(pell_H(n // 2), 2 * (n // 2) ** 2 + 2 * (n // 2) - 1)
        for n in even_ns_d
    ]

    ax1.semilogy(odd_ns_d, odd_top_D, "o-", color="#d35400", lw=1.8, label=r"Odd $n$: $s_{\mathrm{top}}=(n+1)^2-2$ (poly.)")
    ax1.semilogy(even_ns_d, even_top_D, "s-", color="#1a5276", lw=1.8, label=r"Even $n$: $s_{\mathrm{top}}=H_m P_m / g_m$ (exp.)")
    ax1.semilogy(even_ns_d, even_hm, "^:", color="#2e86c1", lw=1.6, label=r"Even $n$: penultimate $H_m$ (Pell–Lucas)")
    ax1.set_xlabel(r"Half-order $n$ of Möbius ladder $M_{2n}$")
    ax1.set_ylabel(r"Distance SNF factors in $\operatorname{SNF}(D(M_{2n}))$")
    ax1.set_title(r"(a) Polynomial vs. Pell–Lucas Parity Bifurcation ($n=3\dots 20$)")
    ax1.set_xticks([4, 6, 8, 10, 12, 14, 16, 18, 20])
    ax1.grid(True, alpha=0.3, which="both")
    ax1.legend(loc="upper left", fontsize=7.8, frameon=True)

    two_count = [2 * n - 3 if n % 2 == 1 else 0 for n in mns_d]
    unit_count = [
        2 if n % 2 == 1 else (2 * n - 3 if math.gcd(pell_H(n // 2), 2 * (n // 2) ** 2 + 2 * (n // 2) - 1) > 1 else 2 * n - 2)
        for n in mns_d
    ]
    ax2.plot(mns_d, unit_count, "o-", color="#117864", lw=1.8, label=r"Unit factors ($s_i = 1$)")
    ax2.plot(mns_d, two_count, "s--", color="#a93226", lw=1.8, label=r"2-torsion factors ($s_i = 2$, odd $n$ only)")
    ax2.set_xlabel(r"Half-order $n$ of Möbius ladder $M_{2n}$")
    ax2.set_ylabel("Invariant-factor multiplicity")
    ax2.set_title(r"(b) Unit vs. 2-Torsion Parity Switch ($g_{10}=3$ unit drop at $n=20$)")
    ax2.set_xticks([4, 6, 8, 10, 12, 14, 16, 18, 20])
    ax2.set_ylim(-2, 48)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper left", fontsize=7.8, frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_mobius_distance_pell_lucas.pdf")
    plt.close(fig)

    print("F133_FIGURES_GENERATED_OK")


if __name__ == "__main__":
    main()
