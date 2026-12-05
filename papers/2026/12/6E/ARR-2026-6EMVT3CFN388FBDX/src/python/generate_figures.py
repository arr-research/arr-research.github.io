# SPDX-License-Identifier: MIT
"""
Generate two crisp JSON-driven vector figures for F148:
  1. fig1_johnson_halfcube_rank_collapse.pdf
  2. fig2_tri_snf_laws_and_chang_split.pdf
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
DATA_PATH = ROOT.joinpath("data", "f148_verification_results.json")
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.6,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.8,
    "xtick.labelsize": 7.7,
    "ytick.labelsize": 7.7,
    "legend.fontsize": 7.4,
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


def fig1_rank_collapse(data: dict) -> None:
    js = data["johnson_summary"]
    hs = data["halfq_summary"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.21, left=0.07, right=0.98)

    j_keys = ["J(5,2)", "J(6,2)", "J(7,2)", "J(8,2)", "J(9,2)", "J(10,2)", "J(6,3)", "J(7,3)", "J(8,3)"]
    j_lbls = ["$T(5)$", "$T(6)$", "$T(7)$", "$T(8)$", "$T(9)$", "$T(10)$", "$J(6,3)$", "$J(7,3)$", "$J(8,3)$"]
    ms = [js[k]["m"] for k in j_keys]
    rks = [js[k]["rk_D"] for k in j_keys]
    x = np.arange(len(j_keys))
    ax1.bar(x - 0.19, ms, width=0.36, color="#64748B", label=r"Vertex order $m = \binom{n}{k}$")
    ax1.bar(x + 0.19, rks, width=0.36, color="#2563EB", label=r"Distance rank $\mathrm{rk}(D) = n$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(j_lbls, rotation=22)
    ax1.set_ylim(0, 68)
    ax1.set_ylabel("Dimension / rank")
    ax1.set_title(r"(a) Johnson Distance Collapse ($\mathrm{rk}(D) = n$)")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, mv, rv in zip(x, ms, rks):
        ax1.text(xi - 0.19, mv + 0.9, f"{mv}", ha="center", va="bottom", fontsize=6.7, color="#334155")
        ax1.text(xi + 0.19, rv + 0.9, f"{rv}", ha="center", va="bottom", fontsize=6.7, color="#1D4ED8")

    h_keys = ["HalfQ_3", "HalfQ_4", "HalfQ_5", "HalfQ_6", "HalfQ_7", "HalfQ_8"]
    h_lbls = [r"$\frac{1}{2}Q_3$", r"$\frac{1}{2}Q_4$", r"$\frac{1}{2}Q_5$", r"$\frac{1}{2}Q_6$", r"$\frac{1}{2}Q_7$", r"$\frac{1}{2}Q_8$"]
    Ns = [hs[k]["N"] for k in h_keys]
    rks_h = [hs[k]["rk_D"] for k in h_keys]
    xh = np.arange(len(h_keys))
    ax2.bar(xh - 0.19, Ns, width=0.36, color="#64748B", label=r"Order $N = 2^{d-1}$")
    ax2.bar(xh + 0.19, rks_h, width=0.36, color="#0D9488", label=r"Distance rank $\mathrm{rk}(D) = d+1$")
    ax2.set_yscale("log")
    ax2.set_ylim(2, 260)
    ax2.set_xticks(xh)
    ax2.set_xticklabels(h_lbls)
    ax2.set_ylabel("Order / rank (log scale)")
    ax2.set_title(r"(b) Halved Hypercube Collapse ($\frac{1}{2}Q_d$, $d \leq 8$)")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, nv, rv in zip(xh, Ns, rks_h):
        ax2.text(xi - 0.19, nv * 1.12, f"{nv}", ha="center", va="bottom", fontsize=6.9, color="#334155")
        ax2.text(xi + 0.19, rv * 1.12, f"{rv}", ha="center", va="bottom", fontsize=6.9, color="#0F766E")

    fig.suptitle(r"Exponential Distance Rank Collapse in Johnson Graphs $J(n,k)$ and Halved Cubes $\frac{1}{2}Q_d$", fontsize=10.5, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_johnson_halfcube_rank_collapse.pdf"))
    plt.close(fig)


def fig2_tri_chang(data: dict) -> None:
    js = data["johnson_summary"]
    cs = data["chang_summary"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.21, left=0.07, right=0.98)

    t_keys = ["J(4,2)", "J(5,2)", "J(6,2)", "J(7,2)", "J(8,2)", "J(9,2)", "J(10,2)"]
    t_lbls = ["$n=4$", "$n=5$", "$n=6$", "$n=7$", "$n=8$", "$n=9$", "$n=10$"]
    topD = [max(v for v in parse_snf(js[k]["snf_D"]) if v > 0) for k in t_keys]
    uD = [parse_snf(js[k]["snf_D"]).get(1, 0) for k in t_keys]
    xt = np.arange(len(t_keys))
    ax1.bar(xt - 0.19, uD, width=0.36, color="#2563EB", label=r"Distance units $m_1(D)$")
    ax1.bar(xt + 0.19, topD, width=0.36, color="#7C3AED", label=r"Top factor $s_{\mathrm{top}}(D)$ (odd: $2(n-2)$, even: $n-2$)")
    ax1.set_xticks(xt)
    ax1.set_xticklabels(t_lbls)
    ax1.set_ylim(0, 18)
    ax1.set_ylabel("Invariant factor / unit count")
    ax1.set_title(r"(a) Triangular $T(n)$ Parity Alternation in $\mathrm{SNF}(D)$")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, uv, tv in zip(xt, uD, topD):
        ax1.text(xi - 0.19, uv + 0.35, f"{uv}", ha="center", va="bottom", fontsize=7.0, color="#1D4ED8")
        ax1.text(xi + 0.19, tv + 0.35, f"{tv}", ha="center", va="bottom", fontsize=7.0, color="#6D28D9")

    c_keys = ["T(8)", "Chang_1", "Chang_2", "Chang_3"]
    c_lbls = ["$T(8)$", r"$\mathrm{Chang}_1$", r"$\mathrm{Chang}_2$", r"$\mathrm{Chang}_3$"]
    uA = [parse_snf(cs[k]["snf_A"]).get(1, 0) for k in c_keys]
    uD_c = [parse_snf(cs[k]["snf_D"]).get(1, 0) for k in c_keys]
    topDc = [max(v for v in parse_snf(cs[k]["snf_D"]) if v > 0) for k in c_keys]
    xc = np.arange(len(c_keys))
    ax2.bar(xc - 0.25, uA, width=0.24, color="#2563EB", label=r"Unit counts $m_1(A)=m_1(L)=m_1(Q)$")
    ax2.bar(xc, uD_c, width=0.24, color="#0D9488", label=r"Distance units $m_1(D)$")
    ax2.bar(xc + 0.25, topDc, width=0.24, color="#DC2626", label=r"Top distance factor $s_{\mathrm{top}}(D)$")
    ax2.set_xticks(xc)
    ax2.set_xticklabels(c_lbls)
    ax2.set_ylim(0, 12)
    ax2.set_ylabel("Count / factor value ($N=28$)")
    ax2.set_title(r"(b) $T(8)$ vs. 3 Chang Graphs Across $(A,L,Q,D)$")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, a_v, d_v, t_v in zip(xc, uA, uD_c, topDc):
        ax2.text(xi - 0.25, a_v + 0.2, f"{a_v}", ha="center", va="bottom", fontsize=7.0, color="#1D4ED8")
        ax2.text(xi, d_v + 0.2, f"{d_v}", ha="center", va="bottom", fontsize=7.0, color="#0F766E")
        ax2.text(xi + 0.25, t_v + 0.2, f"{t_v}", ha="center", va="bottom", fontsize=7.0, color="#B91C1C")

    fig.suptitle(r"Triangular $T(n)$ Parity Law and Cospectral Order-28 Seidel-Switching $2$-Torsion Split", fontsize=10.5, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_tri_snf_laws_and_chang_split.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_rank_collapse(data)
    fig2_tri_chang(data)
    print("F148_FIGS_OK: 2 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
