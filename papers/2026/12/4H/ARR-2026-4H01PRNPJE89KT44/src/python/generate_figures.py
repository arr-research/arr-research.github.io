# SPDX-License-Identifier: MIT
"""
Generate two crisp JSON-driven vector PDF figures for F151:
  1. fig1_windmill_all_four_snf.pdf
  2. fig2_friendship_scaling.pdf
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
DATA_PATH = ROOT.joinpath("data", "f151_verification_results.json")
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.6,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.8,
    "xtick.labelsize": 7.6,
    "ytick.labelsize": 7.7,
    "legend.fontsize": 7.2,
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


def fig1_all_four(data: dict) -> None:
    ws = data["wind_summary"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.21, left=0.07, right=0.98)

    keys = ["W(3,3)", "W(3,4)", "W(4,3)", "W(4,4)", "W(5,3)", "W(5,4)", "W(6,4)", "W(7,5)"]
    lbls = [k[1:] for k in keys]
    x = np.arange(len(keys))
    topA = [max(v for v in parse_snf(ws[k]["snf_A"]) if v > 0) for k in keys]
    topQ = [max(v for v in parse_snf(ws[k]["snf_Q"]) if v > 0) for k in keys]
    topD = [max(v for v in parse_snf(ws[k]["snf_D"]) if v > 0) for k in keys]

    ax1.bar(x - 0.25, topA, width=0.24, color="#2563EB", label=r"$s_{\mathrm{top}}(A)=tm(m-1)$")
    ax1.bar(x, topD, width=0.24, color="#0D9488", label=r"$s_{\mathrm{top}}(D)=tm(m+1)$")
    ax1.bar(x + 0.25, topQ, width=0.24, color="#7C3AED", label=r"$s_{\mathrm{top}}(Q)=2tm(m-1)(2m-1)$")
    ax1.set_yscale("log")
    ax1.set_ylim(10, 25000)
    ax1.set_xticks(x)
    ax1.set_xticklabels(lbls, rotation=22)
    ax1.set_ylabel("Top invariant factor (log scale)")
    ax1.set_title(r"(a) Exact Top Factor Hierarchy across $W(t,m)$")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Critical group non-unit factor multiplicity t(m-1) vs A/D mid factor multiplicity t-2
    k2 = ["W(3,3)", "W(4,3)", "W(5,3)", "W(6,3)", "W(7,3)", "W(4,4)", "W(5,4)", "W(6,4)"]
    l2 = [k[1:] for k in k2]
    x2 = np.arange(len(k2))
    mL = [parse_snf(ws[k]["snf_L"]).get(ws[k]["m"] + 1, 0) for k in k2]
    uL = [parse_snf(ws[k]["snf_L"]).get(1, 0) for k in k2]
    mD = [parse_snf(ws[k]["snf_D"]).get(ws[k]["m"] + 1, 0) for k in k2]

    ax2.bar(x2 - 0.25, uL, width=0.24, color="#64748B", label=r"Laplacian units $t$")
    ax2.bar(x2, mL, width=0.24, color="#D97706", label=r"Laplacian $(m+1)$ mult. $t(m-1)$")
    ax2.bar(x2 + 0.25, mD, width=0.24, color="#DC2626", label=r"Distance $(m+1)$ mult. $t-2$")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(l2, rotation=22)
    ax2.set_ylim(0, 26)
    ax2.set_ylabel("Invariant-factor multiplicity")
    ax2.set_title(r"(b) Torsion Multiplicity Shift: $L$ vs. $D$")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, mlv in zip(x2, mL):
        ax2.text(xi, mlv + 0.4, f"{mlv}", ha="center", va="bottom", fontsize=6.4, color="#B45309")

    fig.suptitle(r"Windmill Graphs $W(t,m) = K_1 \vee (t K_m)$ Exact Integral $(A, L, Q, D)$ SNF Laws", fontsize=10.5, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_windmill_all_four_snf.pdf"))
    plt.close(fig)


def fig2_friendship(data: dict) -> None:
    ws = data["wind_summary"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.20, left=0.07, right=0.98)

    ts = [2, 3, 4, 5, 6, 7]
    fkeys = [f"W({t},2)" for t in ts]
    xf = np.arange(len(ts))
    sA = [max(v for v in parse_snf(ws[k]["snf_A"]) if v > 0) for k in fkeys]
    sD = [max(v for v in parse_snf(ws[k]["snf_D"]) if v > 0) for k in fkeys]
    sQ = [max(v for v in parse_snf(ws[k]["snf_Q"]) if v > 0) for k in fkeys]

    ax1.plot(ts, sA, "o-", color="#2563EB", linewidth=1.8, markersize=5, label=r"$s_{\mathrm{top}}(A) = 2t$")
    ax1.plot(ts, sD, "s-", color="#0D9488", linewidth=1.8, markersize=5, label=r"$s_{\mathrm{top}}(D) = 6t$")
    ax1.plot(ts, sQ, "^-", color="#7C3AED", linewidth=1.8, markersize=5, label=r"$s_{\mathrm{top}}(Q) = 12t$")
    ax1.set_xticks(ts)
    ax1.set_xlabel(r"Blade count $t$ in Friendship graph $F_t = W(t,2)$")
    ax1.set_ylabel("Linear top invariant factor")
    ax1.set_ylim(0, 96)
    ax1.set_title(r"(a) Exact Linear Top-Factor Ratios $1 : 3 : 6$ on $F_t$")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for ti, av, dv, qv in zip(ts, sA, sD, sQ):
        ax1.text(ti, qv + 2.2, f"{qv}", ha="center", va="bottom", fontsize=6.5, color="#6D28D9")
        ax1.text(ti, dv + 2.0, f"{dv}", ha="center", va="bottom", fontsize=6.3, color="#0F766E")

    # Panel (b): Determinant growth across A and D for m=3,4,5 vs t
    for m_val, col, mkr in [(2, "#2563EB", "o"), (3, "#0D9488", "s"), (4, "#D97706", "^"), (5, "#DC2626", "D")]:
        t_sub = [t for t in ts if f"W({t},{m_val})" in ws]
        vals = [max(v for v in parse_snf(ws[f"W({t},{m_val})"]["snf_Q"]) if v > 0) for t in t_sub]
        ax2.plot(t_sub, vals, marker=mkr, color=col, linewidth=1.7, markersize=5, label=rf"$m={m_val}$: $s_{{\mathrm{{top}}}}(Q)$")
    ax2.set_yscale("log")
    ax2.set_ylim(10, 28000)
    ax2.set_xticks(ts)
    ax2.set_xlabel(r"Clique count $t$ in $W(t,m)$")
    ax2.set_ylabel(r"Top signless Laplacian factor $s_{\mathrm{top}}(Q)$")
    ax2.set_title(r"(b) Linear-$t$, Cubic-$m$ Signless Laplacian Scaling")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", ncol=2, frameon=True)

    fig.suptitle(r"Friendship Graphs $F_t = W(t,2)$ and Multi-Blade Signless Laplacian Scaling", fontsize=10.5, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_friendship_scaling.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_all_four(data)
    fig2_friendship(data)
    print("F151_FIGS_OK: 2 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
