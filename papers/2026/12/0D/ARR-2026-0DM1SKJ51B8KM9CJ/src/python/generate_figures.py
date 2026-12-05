# SPDX-License-Identifier: MIT
"""
Generate three crisp publication-grade vector figures for F142 directly from
data/f142_verification_results.json (zero hardcoded numerical arrays):
  1. fig1_middle_layer_collapse.pdf
  2. fig2_odd_graphs_comparison.pdf
  3. fig3_double_factorization_growth.pdf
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
DATA_PATH = ROOT.joinpath("data", "f142_verification_results.json")
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.8,
    "axes.titlesize": 9.8,
    "axes.labelsize": 9.0,
    "xtick.labelsize": 8.2,
    "ytick.labelsize": 8.2,
    "legend.fontsize": 7.8,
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


def fig1_middle_layer_collapse(data: dict) -> None:
    ks = [3, 4, 5, 6]
    doubled = data["doubled_summary"]
    ns = [doubled[f"2O_{k}"]["N"] for k in ks]
    ranks = [doubled[f"2O_{k}"]["rank_D"] for k in ks]
    parsed = [parse_snf(doubled[f"2O_{k}"]["snf_D"]) for k in ks]
    ones = [p.get(1, 0) for p in parsed]
    twos = [p.get(2, 0) for p in parsed]
    tops = [max(v for v in p if v > 0) for p in parsed]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.3))
    fig.subplots_adjust(wspace=0.28, top=0.82, bottom=0.18, left=0.08, right=0.97)

    x = np.arange(len(ks))
    ax1.bar(x - 0.18, ns, width=0.35, color="#4B5563", label=r"Order $N = 2\binom{2k-1}{k-1}$")
    ax1.bar(x + 0.18, ranks, width=0.35, color="#0D9488", label=r"Exact rank $\mathrm{rk}(D(2O_k)) = 2k$")
    ax1.set_yscale("log")
    ax1.set_ylim(4, 2400)
    ax1.set_xticks(x)
    ax1.set_xticklabels([fr"$2O_{k}$ (N={n})" for k, n in zip(ks, ns)])
    ax1.set_ylabel("Dimension / rank (log scale)")
    ax1.set_title("(a) Exponential Dimension vs. Linear Rank $2k$")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, n, rk in zip(x, ns, ranks):
        ax1.text(xi - 0.18, n * 1.13, f"{n}", ha="center", va="bottom", fontsize=7.8)
        ax1.text(xi + 0.18, rk * 1.13, f"{rk}", ha="center", va="bottom", fontsize=7.8, color="#0F766E", fontweight="bold")

    ax2.bar(x - 0.22, ones, width=0.21, color="#2563EB", label=r"Multiplicity of $1$ ($=2$)")
    ax2.bar(x, twos, width=0.21, color="#D97706", label=r"Multiplicity of $2$ ($=2k-3$)")
    ax2.plot(x + 0.22, tops, "o-", color="#DC2626", linewidth=2.0, markersize=5.8, label=r"Top factor $s_{\mathrm{top}} = 2(2k-1)$")
    ax2.set_xticks(x)
    ax2.set_xticklabels([fr"$2O_{k}$" for k in ks])
    ax2.set_ylim(0, 27)
    ax2.set_ylabel("Exponent / Top factor value")
    ax2.set_title(r"(b) All-$k$ Invariant Factors of $D(2O_k)$")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, tw, tp in zip(x, twos, tops):
        ax2.text(xi, tw + 0.45, f"{tw}", ha="center", va="bottom", fontsize=7.8, color="#B45309")
        ax2.text(xi + 0.22, tp + 0.75, f"{tp}", ha="center", va="bottom", fontsize=7.8, color="#DC2626", fontweight="bold")

    fig.suptitle(r"Middle-Layer Distance SNF Collapse Across Doubled Odd Graphs $2O_k$", fontsize=11.0, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_middle_layer_collapse.pdf"))
    plt.close(fig)


def fig2_odd_graphs_comparison(data: dict) -> None:
    ks = [3, 4, 5]
    odd = data["odd_summary"]
    ns = [odd[f"O_{k}"]["N"] for k in ks]
    pL = [parse_snf(odd[f"O_{k}"]["snf_L"]) for k in ks]
    pQ = [parse_snf(odd[f"O_{k}"]["snf_Q"]) for k in ks]
    pD = [parse_snf(odd[f"O_{k}"]["snf_D"]) for k in ks]
    null_D_O = [odd[f"O_{k}"]["null_D"] for k in ks]
    top_L_O = [max(v for v in p if v > 0) for p in pL]
    top_Q_O = [max(v for v in p if v > 0) for p in pQ]
    top_D_O = [max(v for v in p if v > 0) for p in pD]
    unit_pct_D = [(100.0 * p.get(1, 0)) / n for p, n in zip(pD, ns)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.3))
    fig.subplots_adjust(wspace=0.28, top=0.82, bottom=0.18, left=0.08, right=0.89)

    x = np.arange(len(ks))
    ax1.bar(x - 0.24, top_L_O, width=0.23, color="#2563EB", label=r"$\max\,\mathrm{SNF}(L(O_k))$")
    ax1.bar(x, top_Q_O, width=0.23, color="#7C3AED", label=r"$\max\,\mathrm{SNF}(Q(O_k))$")
    ax1.bar(x + 0.24, top_D_O, width=0.23, color="#DC2626", label=r"$\max\,\mathrm{SNF}(D(O_k))$")
    ax1.set_yscale("log")
    ax1.set_ylim(2, 1800)
    ax1.set_xticks(x)
    ax1.set_xticklabels([fr"$O_{k}$ (N={n})" for k, n in zip(ks, ns)])
    ax1.set_ylabel("Largest nonzero factor (log scale)")
    ax1.set_title(r"(a) Top Integral Invariants Across $L, Q, D$ of $O_k$")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, l_v, q_v, d_v in zip(x, top_L_O, top_Q_O, top_D_O):
        ax1.text(xi - 0.24, l_v * 1.12, f"{l_v}", ha="center", va="bottom", fontsize=7.4)
        ax1.text(xi, q_v * 1.12, f"{q_v}", ha="center", va="bottom", fontsize=7.4)
        ax1.text(xi + 0.24, d_v * 1.12, f"{d_v}", ha="center", va="bottom", fontsize=7.4)

    ax2.bar(x - 0.16, null_D_O, width=0.30, color="#0D9488", label=r"Distance nullity $\mathrm{null}(D(O_k))$")
    ax2_t = ax2.twinx()
    ax2_t.plot(x + 0.16, unit_pct_D, "s-", color="#D97706", linewidth=2.0, markersize=5.8, label=r"Unit $1$-share of $D(O_k)$ (%)")
    ax2.set_xticks(x)
    ax2.set_xticklabels([fr"$O_{k}$ (N={n})" for k, n in zip(ks, ns)])
    ax2.set_ylim(0, 11.5)
    ax2_t.set_ylim(25, 82)
    ax2.set_ylabel(r"Exact distance nullity $\mathrm{null}(D(O_k))$")
    ax2_t.set_ylabel(r"Unit invariant share $m_1(D)/N$ (%)")
    ax2.set_title(r"(b) Parity-Free vs. Singular $D(O_k)$ Nullity")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    for xi, nu, up in zip(x, null_D_O, unit_pct_D):
        ax2.text(xi - 0.16, nu + 0.25, f"{nu}", ha="center", va="bottom", fontsize=7.8, color="#0F766E", fontweight="bold")
        ax2_t.text(xi + 0.16, up + 2.0, f"{up:.1f}%", ha="center", va="bottom", fontsize=7.8, color="#B45309")
    h1, l1 = ax2.get_legend_handles_labels()
    h2, l2 = ax2_t.get_legend_handles_labels()
    ax2.legend(h1 + h2, l1 + l2, loc="upper left", frameon=True)

    fig.suptitle(r"Odd Graphs $O_k = KG(2k-1,k-1)$: Non-Bipartite $L, Q, D$ Integral Divergences", fontsize=11.0, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_odd_graphs_comparison.pdf"))
    plt.close(fig)


def fig3_double_factorization_growth(data: dict) -> None:
    ks3 = [3, 4, 5]
    odd = data["odd_summary"]
    doubled = data["doubled_summary"]
    odd_ranks_A = [odd[f"O_{k}"]["rank_A"] for k in ks3]
    doubled_ranks_A = [doubled[f"2O_{k}"]["rank_A"] for k in ks3]
    doubled_ranks_D = [doubled[f"2O_{k}"]["rank_D"] for k in ks3]
    odd_rank_D = [odd[f"O_{k}"]["rank_D"] for k in ks3]
    doubled_null_D = [doubled[f"2O_{k}"]["null_D"] for k in ks3]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 3.3))
    fig.subplots_adjust(wspace=0.28, top=0.82, bottom=0.18, left=0.08, right=0.97)

    x = np.arange(len(ks3))
    ax1.plot(x, odd_ranks_A, "o-", color="#2563EB", linewidth=2.0, label=r"$\mathrm{rk}(A(O_k)) = \binom{2k-1}{k-1}$")
    ax1.plot(x, doubled_ranks_A, "s--", color="#7C3AED", linewidth=2.0, label=r"$\mathrm{rk}(A(2O_k)) = 2\,\mathrm{rk}(A(O_k))$")
    ax1.plot(x, doubled_ranks_D, "^-", color="#DC2626", linewidth=2.2, label=r"$\mathrm{rk}(D(2O_k)) = 2k$")
    ax1.set_yscale("log")
    ax1.set_ylim(3, 700)
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"$k={k}$" for k in ks3])
    ax1.set_ylabel("Exact integral rank (log scale)")
    ax1.set_title(r"(a) Adjacency Doubling vs. Distance Contraction")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, rk_a2, rk_d2 in zip(x, doubled_ranks_A, doubled_ranks_D):
        ax1.text(xi, rk_a2 * 1.15, f"{rk_a2}", ha="center", va="bottom", fontsize=7.8, color="#6D28D9")
        ax1.text(xi, rk_d2 * 0.68, f"{rk_d2}", ha="center", va="top", fontsize=7.8, color="#B91C1C", fontweight="bold")

    ax2.bar(x - 0.16, odd_rank_D, width=0.30, color="#0D9488", label=r"$\mathrm{rk}(D(O_k))$ ($k=3,4,5$)")
    ax2.bar(x + 0.16, doubled_null_D, width=0.30, color="#4B5563", label=r"$\mathrm{null}(D(2O_k)) = N-2k$")
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"$k={k}$" for k in ks3])
    ax2.set_ylim(0, 290)
    ax2.set_ylabel("Exact rank / nullity count")
    ax2.set_title(r"(b) $D(O_k)$ Near-Full Rank vs. $D(2O_k)$ Nullity")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi in range(len(ks3)):
        ax2.text(xi - 0.16, odd_rank_D[xi] + 5, f"{odd_rank_D[xi]}", ha="center", va="bottom", fontsize=7.8, color="#0F766E")
        ax2.text(xi + 0.16, doubled_null_D[xi] + 5, f"{doubled_null_D[xi]}", ha="center", va="bottom", fontsize=7.8, color="#374151")

    fig.suptitle(r"Adjacency Doubling $A(2O_k) \sim_{\mathbb{Z}} A(O_k)\oplus A(O_k)$ vs. Distance Contraction", fontsize=11.0, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig3_double_factorization_growth.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_middle_layer_collapse(data)
    fig2_odd_graphs_comparison(data)
    fig3_double_factorization_growth(data)
    print("F142_FIGS_OK: 3 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
