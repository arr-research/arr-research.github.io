# SPDX-License-Identifier: MIT
"""
Generate two crisp JSON-driven vector figures for F146:
  1. fig1_bipartite_kneser_cycle_collapse.pdf
  2. fig2_kneser_vs_bipartite_spectra.pdf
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
DATA_PATH = ROOT.joinpath("data", "f146_verification_results.json")
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.6,
    "axes.titlesize": 9.6,
    "axes.labelsize": 8.8,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.5,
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


def fig1_bipartite_cycle_collapse(data: dict) -> None:
    bp = data["bip_summary"]
    keys = ["H(5,2)", "H(6,2)", "H(7,2)", "H(8,2)", "H(9,2)", "H(10,2)"]
    lbls = ["$H(5,2)$\n$(2O_3)$", "$H(6,2)$", "$H(7,2)$", "$H(8,2)$*", "$H(9,2)$", "$H(10,2)$"]
    rks = [bp[k]["rk_D"] for k in keys]
    nulls = [bp[k]["null_D"] for k in keys]
    Ns = [bp[k]["N"] for k in keys]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.4))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.21, left=0.07, right=0.98)

    x = np.arange(len(keys))
    ax1.bar(x - 0.19, rks, width=0.36, color="#2563EB", label=r"Distance rank $\mathrm{rk}(D)$")
    ax1.bar(x + 0.19, nulls, width=0.36, color="#64748B", label=r"Nullity $N - \mathrm{rk}(D)$")
    ax1.plot(x, Ns, "o--", color="#DC2626", linewidth=1.4, markersize=4.5, label=r"Vertex count $N = n(n-1)$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(lbls)
    ax1.set_ylim(0, 112)
    ax1.set_ylabel("Rank / dimension count")
    ax1.set_title(r"(a) Cycle-Space Nullity vs. $n=8$ Perron Drop (*)")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, rv, nv in zip(x, rks, nulls):
        ax1.text(xi - 0.19, rv + 1.5, f"{rv}", ha="center", va="bottom", fontsize=7.0, color="#1D4ED8")
        ax1.text(xi + 0.19, nv + 1.5, f"{nv}", ha="center", va="bottom", fontsize=7.0, color="#334155")

    keys2 = ["H(6,2)", "H(7,2)", "H(8,2)", "H(9,2)", "H(10,2)"]
    lbls2 = ["$n=6$", "$n=7$", "$n=8$*", "$n=9$", "$n=10$"]
    p2 = [parse_snf(bp[k]["snf_D"]) for k in keys2]
    mids = [2 * (bp[k]["n"] - 4) for k in keys2]
    tops = [max(v for v in p if v > 0) for p in p2]
    x2 = np.arange(len(keys2))
    ax2.bar(x2 - 0.19, mids, width=0.36, color="#0D9488", label=r"Middle factor $2(n-4)$ (mult $n-2$)")
    ax2.bar(x2 + 0.19, tops, width=0.36, color="#7C3AED", label=r"Top factor $s_{\mathrm{top}}(D)$")
    ax2.set_yscale("log")
    ax2.set_ylim(2, 22000)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(lbls2)
    ax2.set_ylabel("Invariant factor (log scale)")
    ax2.set_title(r"(b) Middle vs. Top Distance Factors ($6 \leq n \leq 10$)")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, mv, tv in zip(x2, mids, tops):
        ax2.text(xi - 0.19, mv * 1.15, f"{mv}", ha="center", va="bottom", fontsize=7.2, color="#0F766E")
        ax2.text(xi + 0.19, tv * 1.15, f"{tv}", ha="center", va="bottom", fontsize=7.2, color="#6D28D9")

    fig.suptitle(r"Bipartite Kneser $H(n,2)$ Cycle-Space Nullity and Exact $n=8$ Perron Collapse", fontsize=10.6, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_bipartite_kneser_cycle_collapse.pdf"))
    plt.close(fig)


def fig2_kneser_vs_bipartite(data: dict) -> None:
    kg = data["kg_summary"]
    bp = data["bip_summary"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.4))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.21, left=0.07, right=0.98)

    k_keys = ["KG(5,2)", "KG(6,2)", "KG(7,2)", "KG(8,2)", "KG(7,3)", "KG(8,3)"]
    k_lbls = ["$KG(5,2)$\n(Pet.)", "$KG(6,2)$", "$KG(7,2)$", "$KG(8,2)$", "$KG(7,3)$\n($O_4$)", "$KG(8,3)$"]
    u_A = [parse_snf(kg[k]["snf_A"]).get(1, 0) for k in k_keys]
    u_D = [parse_snf(kg[k]["snf_D"]).get(1, 0) for k in k_keys]
    xk = np.arange(len(k_keys))
    ax1.bar(xk - 0.19, u_A, width=0.36, color="#2563EB", label=r"Adjacency units $m_1(A)$")
    ax1.bar(xk + 0.19, u_D, width=0.36, color="#0D9488", label=r"Distance units $m_1(D)$")
    ax1.set_xticks(xk)
    ax1.set_xticklabels(k_lbls)
    ax1.set_ylim(0, 44)
    ax1.set_ylabel("Unit invariant-factor count")
    ax1.set_title(r"(a) Unimodular Rank Profiles in $KG(n,k)$")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, ua, ud in zip(xk, u_A, u_D):
        ax1.text(xi - 0.19, ua + 0.6, f"{ua}", ha="center", va="bottom", fontsize=7.1, color="#1D4ED8")
        ax1.text(xi + 0.19, ud + 0.6, f"{ud}", ha="center", va="bottom", fontsize=7.1, color="#0F766E")

    comp_keys = ["H(5,2)", "H(6,2)", "H(7,3)", "H(8,3)"]
    comp_lbls = ["$H(5,2)$\n($d=5$)", "$H(6,2)$\n($d=3$)", "$H(7,3)$\n($d=7$)", "$H(8,3)$\n($d=5$)"]
    ns = [bp[k]["N"] for k in comp_keys]
    rks = [bp[k]["rk_D"] for k in comp_keys]
    xc = np.arange(len(comp_keys))
    ax2.bar(xc - 0.19, ns, width=0.36, color="#94A3B8", label=r"Order $N = 2\binom{n}{k}$")
    ax2.bar(xc + 0.19, rks, width=0.36, color="#DC2626", label=r"Distance rank $\mathrm{rk}(D)$")
    ax2.set_xticks(xc)
    ax2.set_xticklabels(comp_lbls)
    ax2.set_ylim(0, 134)
    ax2.set_ylabel("Vertices / rank count")
    ax2.set_title(r"(b) $k=2$ Cycle Regime vs. $k=3$ Collapse ($H(7,3)$)")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, nv, rv in zip(xc, ns, rks):
        ax2.text(xi - 0.19, nv + 1.8, f"{nv}", ha="center", va="bottom", fontsize=7.2, color="#475569")
        ax2.text(xi + 0.19, rv + 1.8, f"{rv}", ha="center", va="bottom", fontsize=7.2, color="#B91C1C")

    fig.suptitle(r"Kneser Graph ($KG(n,k)$) Unimodular vs. Bipartite Kneser ($H(n,k)$) Metric Ranks", fontsize=10.6, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_kneser_vs_bipartite_spectra.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_bipartite_cycle_collapse(data)
    fig2_kneser_vs_bipartite(data)
    print("F146_FIGS_OK: 2 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
