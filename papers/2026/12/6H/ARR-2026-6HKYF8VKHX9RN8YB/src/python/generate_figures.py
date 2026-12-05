# SPDX-License-Identifier: MIT
"""
Generate three crisp JSON-driven vector figures for F144:
  1. fig1_hadamard_halving_binomial.pdf
  2. fig2_h16_switching_paley_split.pdf
  3. fig3_hadamard_distance_collapse.pdf
"""
from __future__ import annotations

import json
import pathlib
from typing import Dict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_PATH = ROOT.joinpath("data", "f144_verification_results.json")
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.8,
    "axes.titlesize": 9.8,
    "axes.labelsize": 9.0,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "legend.fontsize": 7.7,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def parse_snf(snf_str: str) -> Dict[int, int]:
    inner = snf_str.strip()[1:-1]
    out: Dict[int, int] = {}
    for tok in inner.split(","):
        tok = tok.strip()
        if not tok:
            continue
        if "^" in tok:
            v_s, c_s = tok.split("^")
            out[int(v_s)] = int(c_s)
        else:
            out[int(tok)] = 1
    return out


def fig1_hadamard_halving_binomial(data: dict) -> None:
    hs = data["hadamard_summary"]
    keys = ["Syl_2", "Syl_4", "Syl_8", "Pal_12", "Syl_16", "Pal_20"]
    lbls = [r"$S_2$", r"$S_4$", r"$S_8$", r"$P_{12}$", r"$S_{16}$", r"$P_{20}$"]
    Ns = [hs[k]["N"] for k in keys]
    rkA = [hs[k]["rank_A"] for k in keys]
    rkD = [hs[k]["rank_D"] for k in keys]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.3))
    fig.subplots_adjust(wspace=0.28, top=0.82, bottom=0.18, left=0.08, right=0.97)

    x = np.arange(len(keys))
    ax1.bar(x - 0.24, Ns, width=0.24, color="#4B5563", label=r"Order $N = 4n$")
    ax1.bar(x, rkA, width=0.24, color="#2563EB", label=r"$\mathrm{rk}(A) = 2n+2$")
    ax1.bar(x + 0.24, rkD, width=0.24, color="#DC2626", label=r"$\mathrm{rk}(D)$ ($5$ at $Q_4$, $2n+1$ for even $n \neq 4$)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(lbls)
    ax1.set_ylim(0, 94)
    ax1.set_ylabel("Dimension / exact rank")
    ax1.set_title(r"(a) Exact $A$ and $D$ Rank Laws ($N \leq 80$)")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, n_v, a_v, d_v in zip(x, Ns, rkA, rkD):
        ax1.text(xi - 0.25, n_v + 1.4, f"{n_v}", ha="center", va="bottom", fontsize=6.8, color="#374151")
        ax1.text(xi - 0.01, a_v + 1.4, f"{a_v}", ha="center", va="bottom", fontsize=6.8, color="#1D4ED8")
        ax1.text(xi + 0.27, d_v + 1.4, f"{d_v}", ha="center", va="bottom", fontsize=6.8, color="#B91C1C")

    # Panel (b): Sylvester H_32 vs H_16 binomial factor multiplicities
    pH16 = parse_snf(hs["Syl_16"]["snf_H"])
    pH32 = parse_snf(hs["H_32"]["snf_H"])
    exps = [0, 1, 2, 3, 4, 5]
    c16 = [pH16.get(1 << j, 0) for j in exps]
    c32 = [pH32.get(1 << j, 0) for j in exps]
    xe = np.arange(len(exps))
    ax2.bar(xe - 0.18, c16, width=0.35, color="#0D9488", label=r"$H_{16}$ ($k=4$): $\binom{4}{j}$")
    ax2.bar(xe + 0.18, c32, width=0.35, color="#7C3AED", label=r"$H_{32}$ ($k=5$): $\binom{5}{j}$")
    ax2.set_xticks(xe)
    ax2.set_xticklabels([f"$2^{j}$" for j in exps])
    ax2.set_ylim(0, 12.5)
    ax2.set_ylabel(r"Multiplicity in $\mathrm{SNF}(H_{2^k})$")
    ax2.set_title(r"(b) Exact Binomial $2$-Power Law in Sylvester $H_{2^k}$")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper right", frameon=True)
    for xi, v16, v32 in zip(xe, c16, c32):
        if v16 > 0:
            ax2.text(xi - 0.18, v16 + 0.22, f"{v16}", ha="center", va="bottom", fontsize=7.4, color="#0F766E")
        ax2.text(xi + 0.18, v32 + 0.22, f"{v32}", ha="center", va="bottom", fontsize=7.4, color="#6D28D9")

    fig.suptitle(r"Hadamard Graph Bijection $\mathrm{SNF}(B_n)$ Halving and Sylvester Binomial Invariants", fontsize=10.8, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_hadamard_halving_binomial.pdf"))
    plt.close(fig)


def fig2_h16_switching_paley_split(data: dict) -> None:
    hs = data["hadamard_summary"]
    pS = parse_snf(hs["Syl_16"]["snf_A"])
    pT = parse_snf(hs["H16_tw1"]["snf_A"])
    divs = [1, 2, 4, 8]
    s_vals = [pS.get(d, 0) for d in divs]
    t_vals = [pT.get(d, 0) for d in divs]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.3))
    fig.subplots_adjust(wspace=0.28, top=0.82, bottom=0.18, left=0.08, right=0.97)

    xd = np.arange(len(divs))
    ax1.bar(xd - 0.18, s_vals, width=0.35, color="#2563EB", label=r"Sylvester $\Gamma(H_{16}^{\mathrm{Syl}})$")
    ax1.bar(xd + 0.18, t_vals, width=0.35, color="#DC2626", label=r"Twisted $\Gamma(H_{16}^{\mathrm{tw}})$")
    ax1.set_xticks(xd)
    ax1.set_xticklabels([f"$d={d}$" for d in divs])
    ax1.set_ylim(0, 17.5)
    ax1.set_ylabel(r"Multiplicity in $\mathrm{SNF}(A)$ and $\mathrm{SNF}(L)$")
    ax1.set_title(r"(a) Order-$16$ Cospectral DRG $2$-Torsion Split ($N=64$)")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper right", frameon=True)
    for xi, sv, tv in zip(xd, s_vals, t_vals):
        ax1.text(xi - 0.18, sv + 0.3, f"{sv}", ha="center", va="bottom", fontsize=7.6, color="#1D4ED8", fontweight="bold")
        ax1.text(xi + 0.18, tv + 0.3, f"{tv}", ha="center", va="bottom", fontsize=7.6, color="#B91C1C", fontweight="bold")

    # Panel (b): Top finite Laplacian and Distance invariant factor scaling
    top_L_keys = ["Syl_2", "Syl_4", "Syl_8", "Pal_12", "Syl_16", "H16_tw1", "Pal_20"]
    top_L_lbls = [r"$S_2$", r"$S_4$", r"$S_8$", r"$P_{12}$", r"$S_{16}$", r"$H_{16}^{\mathrm{tw}}$", r"$P_{20}$"]
    top_L = [max(v for v in parse_snf(hs[k]["snf_L"]) if v > 0) for k in top_L_keys]
    top_D = [max(v for v in parse_snf(hs[k]["snf_D"]) if v > 0) for k in top_L_keys]
    xl = np.arange(len(top_L_keys))
    ax2.bar(xl - 0.18, top_L, width=0.35, color="#7C3AED", label=r"$s_{\mathrm{top}}(L = Q)$")
    ax2.bar(xl + 0.18, top_D, width=0.35, color="#0D9488", label=r"$s_{\mathrm{top}}(D)$")
    ax2.set_yscale("log")
    ax2.set_ylim(3, 52000)
    ax2.set_xticks(xl)
    ax2.set_xticklabels(top_L_lbls)
    ax2.set_ylabel("Largest nonzero factor (log scale)")
    ax2.set_title(r"(b) Top Laplacian vs. Distance Factor")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, lv, dv in zip(xl, top_L, top_D):
        ax2.text(xi - 0.18, lv * 1.15, f"{lv}", ha="center", va="bottom", fontsize=6.9, color="#6D28D9")
        ax2.text(xi + 0.18, dv * 1.15, f"{dv}", ha="center", va="bottom", fontsize=6.9, color="#0F766E")

    fig.suptitle(r"Non-Isomorphic $H_{16}$ Class Separation and Bipartite Hadamard Laplacian Scaling", fontsize=10.6, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_h16_switching_paley_split.pdf"))
    plt.close(fig)


def fig3_hadamard_distance_collapse(data: dict) -> None:
    hs = data["hadamard_summary"]
    keys = ["Syl_2", "Syl_4", "Syl_8", "Pal_12", "Syl_16", "Pal_20"]
    lbls = [r"$S_2$", r"$S_4$", r"$S_8$", r"$P_{12}$", r"$S_{16}$", r"$P_{20}$"]
    ns = [hs[k]["n"] for k in keys]
    rkD = [hs[k]["rank_D"] for k in keys]
    nullD = [hs[k]["null_D"] for k in keys]
    unitD = [parse_snf(hs[k]["snf_D"]).get(1, 0) for k in keys]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.3))
    fig.subplots_adjust(wspace=0.28, top=0.82, bottom=0.18, left=0.08, right=0.97)

    x = np.arange(len(keys))
    ax1.bar(x - 0.18, rkD, width=0.35, color="#0D9488", label=r"$\mathrm{rk}(D(\Gamma(H_n)))$")
    ax1.bar(x + 0.18, nullD, width=0.35, color="#4B5563", label=r"$\mathrm{null}(D(\Gamma(H_n)))$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"{l}\n($N={hs[k]['N']}$)" for l, k in zip(lbls, keys)])
    ax1.set_ylim(0, 50)
    ax1.set_ylabel("Invariant count")
    ax1.set_title(r"(a) Half-Order Split ($\mathrm{rk}=2n+1$ for even $n \neq 4$)")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, rk, nu in zip(x, rkD, nullD):
        ax1.text(xi - 0.18, rk + 0.7, f"{rk}", ha="center", va="bottom", fontsize=7.4, color="#0F766E")
        ax1.text(xi + 0.18, nu + 0.7, f"{nu}", ha="center", va="bottom", fontsize=7.4, color="#374151")

    # Panel (b): Paley 12 and Paley 20 odd-prime (3 and 5) factors vs 2-powers in B_n
    pal12_B = parse_snf(hs["Pal_12"]["snf_B"])
    pal20_B = parse_snf(hs["Pal_20"]["snf_B"])
    syl16_B = parse_snf(hs["Syl_16"]["snf_B"])
    bars_x = np.arange(3)
    units_B = [syl16_B.get(1, 0), pal12_B.get(1, 0), pal20_B.get(1, 0)]
    nonu_B = [hs["Syl_16"]["n"] + 1 - units_B[0], hs["Pal_12"]["n"] + 1 - units_B[1], hs["Pal_20"]["n"] + 1 - units_B[2]]
    ax2.bar(bars_x - 0.18, units_B, width=0.35, color="#2563EB", label=r"Unit factors $m_1(B_n)$")
    ax2.bar(bars_x + 0.18, nonu_B, width=0.35, color="#D97706", label=r"Non-unit factors $(n+1 - m_1)$")
    ax2.set_xticks(bars_x)
    ax2.set_xticklabels([r"$S_{16}$ ($n=16$)", r"$P_{12}$ ($n=12$)", r"$P_{20}$ ($n=20$)"])
    ax2.set_ylim(0, 15.5)
    ax2.set_ylabel("Invariant factor count in $B_n$")
    ax2.set_title(r"(b) Half-Trace Torsion: $2$-Powers vs. Odd Primes ($3, 5$)")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, u, nu in zip(bars_x, units_B, nonu_B):
        ax2.text(xi - 0.18, u + 0.3, f"{u}", ha="center", va="bottom", fontsize=7.6, color="#1D4ED8")
        ax2.text(xi + 0.18, nu + 0.3, f"{nu}", ha="center", va="bottom", fontsize=7.6, color="#B45309")

    fig.suptitle(r"Metric Rank Collapse and Odd-Prime Paley Torsion Across Hadamard Covers", fontsize=10.8, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig3_hadamard_distance_collapse.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_hadamard_halving_binomial(data)
    fig2_h16_switching_paley_split(data)
    fig3_hadamard_distance_collapse(data)
    print("F144_FIGS_OK: 3 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
