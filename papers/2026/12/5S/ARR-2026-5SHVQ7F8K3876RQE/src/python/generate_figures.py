# SPDX-License-Identifier: MIT
"""
Generate two crisp JSON-driven vector figures for F145:
  1. fig1_taylor_conference_distance_law.pdf
  2. fig2_eigen3_collapse_and_order52_split.pdf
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
DATA_PATH = ROOT.joinpath("data", "f145_verification_results.json")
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


def fig1_conference_distance(data: dict) -> None:
    ts = data["taylor_summary"]
    keys = ["Paley_5", "Paley_9", "Paley_13", "Paley_17", "Paley_25", "Paley_29", "Paley_37"]
    lbls = ["$q=5$", "$q=9$*", "$q=13$", "$q=17$", "$q=25$", "$q=29$", "$q=37$"]
    rks = [ts[k]["rk_D"] for k in keys]
    nulls = [ts[k]["N"] - ts[k]["rk_D"] for k in keys]
    Ns = [ts[k]["N"] for k in keys]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.35))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.18, left=0.07, right=0.98)

    x = np.arange(len(keys))
    ax1.bar(x - 0.19, rks, width=0.36, color="#2563EB", label=r"Distance rank $\mathrm{rk}(D)$")
    ax1.bar(x + 0.19, nulls, width=0.36, color="#64748B", label=r"Nullity $N - \mathrm{rk}(D)$")
    ax1.plot(x, Ns, "o--", color="#DC2626", linewidth=1.4, markersize=4.5, label=r"Cover order $N = 2(q+1)$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(lbls)
    ax1.set_ylim(0, 96)
    ax1.set_ylabel("Rank / dimension count")
    ax1.set_title(r"(a) Conference Distance Rank vs. $q=9$ Collapse (*)")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, rk_v, nu_v in zip(x, rks, nulls):
        ax1.text(xi - 0.19, rk_v + 1.4, f"{rk_v}", ha="center", va="bottom", fontsize=7.0, color="#1D4ED8")
        ax1.text(xi + 0.19, nu_v + 1.4, f"{nu_v}", ha="center", va="bottom", fontsize=7.0, color="#334155")

    keys2 = ["Paley_5", "Paley_9", "Paley_13", "Paley_17", "Paley_25", "Paley_29", "Paley_37"]
    parsed = [parse_snf(ts[k]["snf_D"]) for k in keys2]
    tops = [max(v for v in p if v > 0) for p in parsed]
    mids = [p_key if len([v for v in p if v > 1]) >= 2 else (3 if k == "Paley_9" else 1)
            for k, p in zip(keys2, parsed)
            for p_key in ([sorted(v for v in p if v > 0)[-2]] if len([v for v in p if v > 0]) >= 2 else [1])]
    x2 = np.arange(len(keys2))
    ax2.bar(x2 - 0.19, mids, width=0.36, color="#0D9488", label=r"Middle factor $t_q$ ($3$ at $q=9$)")
    ax2.bar(x2 + 0.19, tops, width=0.36, color="#7C3AED", label=r"Top factor $6t_q$ ($3$ at $q=9$)")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(lbls)
    ax2.set_ylim(0, 52)
    ax2.set_ylabel("Invariant factor value")
    ax2.set_title(r"(b) Exact Shifted Law $t_q = |q-9|/4$ and $6t_q$")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, mv, tv in zip(x2, mids, tops):
        ax2.text(xi - 0.19, mv + 0.9, f"{mv}", ha="center", va="bottom", fontsize=7.2, color="#0F766E")
        ax2.text(xi + 0.19, tv + 0.9, f"{tv}", ha="center", va="bottom", fontsize=7.2, color="#6D28D9")

    fig.suptitle(r"Conference Two-Graph Taylor Distance SNF Law $(1^{(q+3)/2}, t_q^{(q-1)/2}, 6t_q, 0^q)$", fontsize=10.6, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_taylor_conference_distance_law.pdf"))
    plt.close(fig)


def fig2_eigen3_and_split(data: dict) -> None:
    ts = data["taylor_summary"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.35))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.18, left=0.07, right=0.98)

    e_keys = ["Paley_9", "Rook4", "Shrikhande", "T8", "C5_L3"]
    e_lbls = [r"Paley $9$", r"Rook$_4$", "Shrikhande", r"$T(8)$", r"Conf. $C_5$"]
    Ns = [ts[k]["N"] for k in e_keys]
    rks = [ts[k]["rk_D"] for k in e_keys]
    xe = np.arange(len(e_keys))
    ax1.bar(xe - 0.19, Ns, width=0.36, color="#94A3B8", label="Cover vertices $N=2v$")
    ax1.bar(xe + 0.19, rks, width=0.36, color="#DC2626", label=r"Distance rank $\mathrm{rk}(D)$")
    ax1.set_xticks(xe)
    ax1.set_xticklabels(e_lbls)
    ax1.set_ylim(0, 68)
    ax1.set_ylabel("Dimension / distance rank")
    ax1.set_title(r"(a) Eigenvalue-$3$ Collapse ($\rho_1 = 3$) vs. Conf. $C_5$")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, nv, rv in zip(xe, Ns, rks):
        ax1.text(xi - 0.19, nv + 1.0, f"{nv}", ha="center", va="bottom", fontsize=7.2, color="#475569")
        ax1.text(xi + 0.19, rv + 1.0, f"{rv}", ha="center", va="bottom", fontsize=7.2, color="#B91C1C")

    # Panel (b): Order-52 cospectral separation C5_L3 vs N5_L3
    c5_S = parse_snf(ts["C5_L3"]["snf_S"])
    n5_S = parse_snf(ts["N5_L3"]["snf_S"])
    c5_A = parse_snf(ts["C5_L3"]["snf_A"])
    n5_A = parse_snf(ts["N5_L3"]["snf_A"])
    c5_L = parse_snf(ts["C5_L3"]["snf_L"])
    n5_L = parse_snf(ts["N5_L3"]["snf_L"])
    c5_D = parse_snf(ts["C5_L3"]["snf_D"])
    n5_D = parse_snf(ts["N5_L3"]["snf_D"])

    metrics = [r"$m_5(S)$", r"$m_{25}(S)$", r"$m_{25}(A)$", r"$m_{7800}(L)$", r"$m_4(D)$"]
    c5_vals = [c5_S.get(5, 0), c5_S.get(25, 0), c5_A.get(25, 0), c5_L.get(7800, 0), c5_D.get(4, 0)]
    n5_vals = [n5_S.get(5, 0), n5_S.get(25, 0), n5_A.get(25, 0), n5_L.get(7800, 0), n5_D.get(4, 0)]
    xm = np.arange(len(metrics))
    ax2.bar(xm - 0.19, c5_vals, width=0.36, color="#2563EB", label=r"$\mathcal{T}(C_5+\infty)$ ($N=52$)")
    ax2.bar(xm + 0.19, n5_vals, width=0.36, color="#D97706", label=r"$\mathcal{T}(N_5+\infty)$ ($N=52$)")
    ax2.set_xticks(xm)
    ax2.set_xticklabels(metrics)
    ax2.set_ylim(0, 16)
    ax2.set_ylabel("Invariant-factor multiplicity")
    ax2.set_title(r"(b) Order-$52$ Cospectral $(S,A,L)$ Split vs. $D$ Tie")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, cv, nv in zip(xm, c5_vals, n5_vals):
        ax2.text(xi - 0.19, cv + 0.3, f"{cv}", ha="center", va="bottom", fontsize=7.3, color="#1D4ED8")
        ax2.text(xi + 0.19, nv + 0.3, f"{nv}", ha="center", va="bottom", fontsize=7.3, color="#B45309")

    fig.suptitle(r"Two-Graph Distance Collapse and Cospectral Order-$52$ $5$-Torsion Separation", fontsize=10.6, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_eigen3_collapse_and_order52_split.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_conference_distance(data)
    fig2_eigen3_and_split(data)
    print("F145_FIGS_OK: 2 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
