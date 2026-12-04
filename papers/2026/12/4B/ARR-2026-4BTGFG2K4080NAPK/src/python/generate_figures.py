#!/usr/bin/env python3
"""Generate publication-grade vector PDF figures for F134 (CP, Johnson, Kneser SNFs)."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "figures"
DATA_JSON = ROOT / "data" / "f134_exact_verification.json"

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))

    # Figure 1: Cocktail Party CP(n) Across A, L, Q, D
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ns = list(range(3, 13))
    top_A = [n - 1 for n in ns]
    top_L = [4 * n * (n - 1) for n in ns]
    top_Q = [8 * (n - 1) * (n - 2) for n in ns]
    top_D = [2 if n % 2 == 1 else 4 for n in ns]

    ax1.semilogy(ns, top_L, "o-", color="#1b4f72", lw=1.8, label=r"$s_{\mathrm{top}}(L(CP(n))) = 4n(n-1)$")
    ax1.semilogy(ns, top_Q, "s--", color="#922b21", lw=1.8, label=r"$s_{\mathrm{top}}(Q(CP(n))) = 8(n-1)(n-2)$")
    ax1.semilogy(ns, top_A, "^:", color="#1e8449", lw=1.8, label=r"$s_{\mathrm{top}}(A(CP(n))) = n-1$")
    ax1.set_xlabel(r"Cocktail party index $n$ ($CP(n) = K_n[2K_1]$, $2n$ vertices)")
    ax1.set_ylabel("Top invariant factor (log scale)")
    ax1.set_title(r"(a) Quadratic vs. Linear Growth of $A, L, Q$ in $CP(n)$")
    ax1.set_xticks(ns)
    ax1.grid(True, alpha=0.3, which="both")
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True)

    ax2.plot(ns, top_D, "o-", color="#7d3c98", lw=2.0, label=r"Top distance factor $s_{n+1}(D(CP(n)))$")
    ax2.plot(ns, [2 if n % 2 == 1 else 1 for n in ns], "s--", color="#d35400", lw=1.8, label=r"Penultimate factor $s_n(D(CP(n)))$")
    ax2.set_xlabel(r"Cocktail party index $n$")
    ax2.set_ylabel("Distance invariant factor value")
    ax2.set_title(r"(b) Parity Switch: $(2,2)$ vs. $(1,4)$ ($\det = -4$)")
    ax2.set_xticks(ns)
    ax2.set_yticks([1, 2, 3, 4])
    ax2.set_ylim(0.5, 5.2)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper right", fontsize=7.6, frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_cocktail_party_alqd.pdf")
    plt.close(fig)

    # Figure 2: Johnson J(n,2) Distance Nullity & Parity Law
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    jns = list(range(4, 10))
    amb = [(n * (n - 1)) // 2 for n in jns]
    rnk = list(jns)
    nul = [a - r for a, r in zip(amb, rnk)]

    ax1.plot(jns, amb, "k--", lw=1.3, label=r"Ambient vertices $\binom{n}{2}$")
    ax1.plot(jns, rnk, "o-", color="#117864", lw=2.0, label=r"Exact $\operatorname{rank}(D(J(n,2))) = n$")
    ax1.plot(jns, nul, "s-", color="#a93226", lw=1.8, label=r"Nullity $\binom{n}{2} - n = n(n-3)/2$")
    ax1.set_xlabel(r"Ground-set size $n$ ($J(n,2) = \mathcal{L}(K_n)$)")
    ax1.set_ylabel("Dimension / rank count")
    ax1.set_title(r"(a) Exact Rank Collapse $\operatorname{rank}(D(J(n,2))) = n$")
    ax1.set_xticks(jns)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True)

    j_top = [2 * (n - 2) if n % 2 == 1 else (n - 2) for n in jns]
    j_pen = [1 if n % 2 == 1 else 2 for n in jns]
    ax2.plot(jns, j_top, "o-", color="#2471a3", lw=2.0, label=r"Top nonzero factor $s_n(D(J(n,2)))$")
    ax2.plot(jns, j_pen, "d--", color="#d68910", lw=1.8, label=r"Penultimate factor $s_{n-1}(D(J(n,2)))$")
    ax2.set_xlabel(r"Ground-set size $n$")
    ax2.set_ylabel("Invariant factor magnitude")
    ax2.set_title(r"(b) Parity Split: $(1^{n-1}, 2(n-2))$ vs. $(1^{n-2}, 2, n-2)$")
    ax2.set_xticks(jns)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper left", fontsize=8.0, frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_johnson_distance_collapse.pdf")
    plt.close(fig)

    # Figure 3: Kneser KG(n,2) Distance Perron & Torsion Scaling
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    kns = [5, 6, 7, 8, 9, 10]
    tops = data["kneser_tops"]
    perrons = [(n * (n - 1)) // 2 + 2 * (n - 1) - 3 for n in kns]
    torsion_mid = data["kneser_mids"]

    ax1.semilogy(kns, tops, "o-", color="#8e44ad", lw=2.0, label=r"Top nonzero factor $s_{\mathrm{top}}(D(KG(n,2)))$")
    ax1.semilogy(kns, perrons, "s--", color="#16a085", lw=1.8, label=r"Perron eigenvalue $\binom{n}{2} + 2n - 5$")
    ax1.set_xlabel(r"Kneser index $n$ ($KG(n,2)$, $n=5$ Petersen)")
    ax1.set_ylabel("Magnitude (log scale)")
    ax1.set_title(r"(a) Petersen Nullity ($n=5$) and Perron Divisibility")
    ax1.set_xticks(kns)
    ax1.grid(True, alpha=0.3, which="both")
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True)

    ax2.bar(kns, torsion_mid, color="#2e86c1", edgecolor="#1c2833", width=0.55)
    ax2.set_xlabel(r"Kneser index $n$")
    ax2.set_ylabel(r"Penultimate invariant factor ($3(n-5)$ for $n \geq 6$)")
    ax2.set_title(r"(b) Penultimate Factor Scaling and Petersen Zero ($n=5$)")
    ax2.set_xticks(kns)
    ax2.grid(True, axis="y", alpha=0.3)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_kneser_petersen_distance.pdf")
    plt.close(fig)

    print("F134_FIGURES_GENERATED_OK")


if __name__ == "__main__":
    main()
