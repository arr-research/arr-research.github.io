# SPDX-License-Identifier: MIT
"""
Generate three crisp JSON-driven vector figures for F143:
  1. fig1_abelianization_distance_collapse.pdf
  2. fig2_laplacian_srg_separation.pdf
  3. fig3_knet_mols_interpolation.pdf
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
DATA_PATH = ROOT.joinpath("data", "f143_verification_results.json")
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


def fig1_abelianization_distance_collapse(data: dict) -> None:
    keys = ["C_3", "C_4", "C_5", "C_6", "C_7", "C_8"]
    lat = data["latin_summary"]
    ns = [lat[k]["n"] for k in keys]
    Ns = [lat[k]["N"] for k in keys]
    d_pars = [parse_snf(lat[k]["snf_D"]) for k in keys]
    u_exps = [p.get(1, 0) for p in d_pars]
    m_exps = [p.get(n - 1, 0) for p, n in zip(d_pars, ns)]
    tops = [max(v for v in p if v > 0) for p in d_pars]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.3))
    fig.subplots_adjust(wspace=0.28, top=0.82, bottom=0.18, left=0.08, right=0.97)

    x = np.arange(len(keys))
    ax1.bar(x - 0.20, u_exps, width=0.36, color="#2563EB", label=r"Unit factors $(n-1)(n-2)$")
    ax1.bar(x + 0.20, m_exps, width=0.36, color="#0D9488", label=r"Multiplicity $3(n-1)$ of $(n-1)$")
    ax1.plot(x, Ns, "o--", color="#4B5563", linewidth=1.6, markersize=4.8, label=r"Vertex count $N = n^2$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"$C_{n}$" for n in ns])
    ax1.set_ylim(0, 74)
    ax1.set_ylabel("Invariant count / order")
    ax1.set_title(r"(a) Exact $D(L_3(G))$ Partition Across $n=3..8$")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, u, m in zip(x, u_exps, m_exps):
        ax1.text(xi - 0.20, u + 1.2, f"{u}", ha="center", va="bottom", fontsize=7.4, color="#1D4ED8")
        ax1.text(xi + 0.20, m + 1.2, f"{m}", ha="center", va="bottom", fontsize=7.4, color="#0F766E")

    t_names = ["C_4", "V_4", "N_5", "C_6", "S_3", "C_8", "D_4", "Q_8"]
    t_lbls = [r"$C_4$", r"$V_4$", r"$N_5$", r"$C_6$", r"$S_3$", r"$C_8$", r"$D_4$", r"$Q_8$"]
    top_M = [max(v for v in parse_snf(lat[k]["snf_M"]) if v > 0) for k in t_names]
    top_D = [max(v for v in parse_snf(lat[k]["snf_D"]) if v > 0) for k in t_names]
    x2 = np.arange(len(t_names))
    ax2.bar(x2 - 0.18, top_M, width=0.34, color="#7C3AED", label=r"Max torsion $\max(G^{\mathrm{ab}})$ in $M$")
    ax2.bar(x2 + 0.18, top_D, width=0.34, color="#DC2626", label=r"Top factor $(n-1)(2n-1)$ in $D$")
    ax2.set_yscale("log")
    ax2.set_ylim(0.7, 600)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(t_lbls)
    ax2.set_ylabel("Largest factor (log scale)")
    ax2.set_title(r"(b) Net Torsion $G^{\mathrm{ab}}$ vs. Universal $D$ Peak")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, m_v, d_v in zip(x2, top_M, top_D):
        ax2.text(xi - 0.18, m_v * 1.13, f"{m_v}", ha="center", va="bottom", fontsize=7.2, color="#6D28D9")
        ax2.text(xi + 0.18, d_v * 1.13, f"{d_v}", ha="center", va="bottom", fontsize=7.2, color="#B91C1C")

    fig.suptitle(r"Net Incidence Abelianization $M_G \to G^{\mathrm{ab}}$ and Universal $D(L_3(G))$ Form", fontsize=11.0, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_abelianization_distance_collapse.pdf"))
    plt.close(fig)


def fig2_laplacian_srg_separation(data: dict) -> None:
    lat = data["latin_summary"]
    pairs = ["C_4", "V_4", "C_5", "N_5", "C_6", "S_3", "C_8", "D_4", "Q_8"]
    lbls = [r"$C_4$", r"$V_4$", r"$C_5$", r"$N_5$", r"$C_6$", r"$S_3$", r"$C_8$", r"$D_4$", r"$Q_8$"]
    units_L = [parse_snf(lat[k]["snf_L"]).get(1, 0) for k in pairs]
    top_L = [max(v for v in parse_snf(lat[k]["snf_L"]) if v > 0) for k in pairs]
    max_mult_L = [parse_snf(lat[k]["snf_L"])[max(v for v in parse_snf(lat[k]["snf_L"]) if v > 0)] for k in pairs]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.3))
    fig.subplots_adjust(wspace=0.28, top=0.82, bottom=0.18, left=0.08, right=0.97)

    x = np.arange(len(pairs))
    cols = ["#2563EB", "#0D9488", "#2563EB", "#D97706", "#2563EB", "#7C3AED", "#2563EB", "#DC2626", "#991B1B"]
    ax1.bar(x - 0.18, units_L, width=0.35, color="#2563EB", label=r"Laplacian units $m_1(L)$")
    ax1.bar(x + 0.18, max_mult_L, width=0.35, color="#D97706", label=r"Top-factor mult. $m_{\mathrm{top}}(L)$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(lbls)
    ax1.set_ylim(0, 23)
    ax1.set_ylabel("Invariant factor multiplicity")
    ax1.set_title(r"(a) Laplacian Unit vs. Top-Factor Splitting")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, u, tm in zip(x, units_L, max_mult_L):
        ax1.text(xi - 0.18, u + 0.35, f"{u}", ha="center", va="bottom", fontsize=7.0, color="#1D4ED8")
        ax1.text(xi + 0.18, tm + 0.35, f"{tm}", ha="center", va="bottom", fontsize=7.0, color="#B45309")

    nonunit_m = [lat[k]["N"] - 1 - units_L[i] for i, k in enumerate(pairs)]
    ax2.bar(x, nonunit_m, width=0.55, color=cols)
    ax2.set_xticks(x)
    ax2.set_xticklabels(lbls)
    ax2.set_ylim(0, 56)
    ax2.set_ylabel(r"Critical group generators $\mathrm{rk}(L) - m_1(L)$")
    ax2.set_title(r"(b) Critical Group Generator Rank")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    for xi, nu in zip(x, nonunit_m):
        ax2.text(xi, nu + 0.9, f"{nu}", ha="center", va="bottom", fontsize=7.4, fontweight="bold")

    fig.suptitle(r"Kirchhoff Laplacian Separation of Cospectral $\mathrm{SRG}(n^2, 3(n-1), n, 6)$ Mates vs. $D_4/Q_8$ Tie", fontsize=10.4, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_laplacian_srg_separation.pdf"))
    plt.close(fig)


def fig3_knet_mols_interpolation(data: dict) -> None:
    kn = data["knet_summary"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.3))
    fig.subplots_adjust(wspace=0.28, top=0.82, bottom=0.18, left=0.08, right=0.97)

    # Panel (a): k-net interpolation for F4 (k=2..5) and F5 (k=2..6) on top Laplacian s_top(L)
    k4 = [2, 3, 4, 5]
    topL4 = [max(v for v in parse_snf(kn[f"L_{k}(F_4)"]["snf_L"]) if v > 0) for k in k4]
    k5 = [2, 3, 4, 5, 6]
    topL5 = [max(v for v in parse_snf(kn[f"L_{k}(F_5)"]["snf_L"]) if v > 0) for k in k5]
    ax1.plot(k4, topL4, "o-", color="#2563EB", linewidth=2.0, label=r"$L_k(\mathbb{F}_4)$ ($N=16$)")
    ax1.plot(k5, topL5, "s-", color="#DC2626", linewidth=2.0, label=r"$L_k(\mathbb{F}_5)$ ($N=25$)")
    ax1.set_yscale("log")
    ax1.set_ylim(10, 4800)
    ax1.set_xticks([2, 3, 4, 5, 6])
    ax1.set_xlabel(r"Parallel classes $k$ ($2 =$ Rook, $q+1 = K_{q^2}$)")
    ax1.set_ylabel(r"Top finite factor $s_{\mathrm{top}}(L)$ (log scale)")
    ax1.set_title(r"(a) Laplacian Peak Across Affine $k$-Nets")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper right", frameon=True)
    for xk, val in zip(k4, topL4):
        ax1.text(xk, val * 1.15, f"{val}", ha="center", va="bottom", fontsize=7.4, color="#1D4ED8")
    for xk, val in zip(k5, topL5):
        ax1.text(xk, val * 1.15, f"{val}", ha="center", va="bottom", fontsize=7.4, color="#B91C1C")

    # Panel (b): distance nullity / unit share across F5 k-nets (k=2..6)
    nullD5 = [parse_snf(kn[f"L_{k}(F_5)"]["snf_D"]).get(0, 0) for k in k5]
    unitD5 = [parse_snf(kn[f"L_{k}(F_5)"]["snf_D"]).get(1, 0) for k in k5]
    x5 = np.arange(len(k5))
    ax2.bar(x5 - 0.18, unitD5, width=0.35, color="#0D9488", label=r"Distance units $m_1(D)$")
    ax2.bar(x5 + 0.18, nullD5, width=0.35, color="#4B5563", label=r"Distance nullity $\mathrm{null}(D)$")
    ax2.set_xticks(x5)
    ax2.set_xticklabels([f"$k={k}$" for k in k5])
    ax2.set_ylim(0, 29)
    ax2.set_ylabel("Invariant count ($N = 25$)")
    ax2.set_title(r"(b) $L_k(\mathbb{F}_5)$ Distance Unimodular Shift")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, u, nu in zip(x5, unitD5, nullD5):
        ax2.text(xi - 0.18, u + 0.5, f"{u}", ha="center", va="bottom", fontsize=7.5, color="#0F766E")
        ax2.text(xi + 0.18, nu + 0.5, f"{nu}", ha="center", va="bottom", fontsize=7.5, color="#374151")

    fig.suptitle(r"Affine $k$-Net MOLS Interpolation $L_2(\mathbb{F}_q) \to L_{q+1}(\mathbb{F}_q) = K_{q^2}$", fontsize=11.0, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig3_knet_mols_interpolation.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_abelianization_distance_collapse(data)
    fig2_laplacian_srg_separation(data)
    fig3_knet_mols_interpolation(data)
    print("F143_FIGS_OK: 3 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
