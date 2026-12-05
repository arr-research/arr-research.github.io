# SPDX-License-Identifier: MIT
"""
Generate two crisp JSON-driven vector figures for F147:
  1. fig1_forms_unit_vs_torsion.pdf
  2. fig2_order64_srg_laplacian_split.pdf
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
DATA_PATH = ROOT.joinpath("data", "f147_verification_results.json")
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.6,
    "axes.titlesize": 9.6,
    "axes.labelsize": 8.8,
    "xtick.labelsize": 7.6,
    "ytick.labelsize": 7.8,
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


def fig1_forms_units(data: dict) -> None:
    fs = data["forms_summary"]
    keys = ["Bil_2(2,2)", "Bil_2(2,3)", "Bil_3(2,2)", "Her_2(2)", "Her_3(2)", "Alt_2(4)", "Sym_3(2)", "Sym_2(3)"]
    lbls = ["Bil$_2$\n(2,2)", "Bil$_2$\n(2,3)", "Bil$_3$\n(2,2)", "Her$_2$\n(2)", "Her$_3$\n(2)", "Alt$_2$\n(4)", "Sym$_3$\n(2)", "Sym$_2$\n(3)"]
    uA = [parse_snf(fs[k]["snf_A"]).get(1, 0) for k in keys]
    uD = [parse_snf(fs[k]["snf_D"]).get(1, 0) for k in keys]
    topD = [fs[k]["top_D"] for k in keys]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.22, left=0.07, right=0.98)

    x = np.arange(len(keys))
    ax1.bar(x - 0.19, uA, width=0.36, color="#2563EB", label=r"Adjacency units $m_1(A)$")
    ax1.bar(x + 0.19, uD, width=0.36, color="#0D9488", label=r"Distance units $m_1(D)$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(lbls)
    ax1.set_ylim(0, 62)
    ax1.set_ylabel("Unit invariant-factor count")
    ax1.set_title(r"(a) Matrix-Form Graph Unit Counts ($A$ vs. $D$)")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, av, dv in zip(x, uA, uD):
        ax1.text(xi - 0.19, av + 0.8, f"{av}", ha="center", va="bottom", fontsize=6.9, color="#1D4ED8")
        ax1.text(xi + 0.19, dv + 0.8, f"{dv}", ha="center", va="bottom", fontsize=6.9, color="#0F766E")

    ax2.bar(x, topD, width=0.52, color="#7C3AED", label=r"Top distance factor $s_{\mathrm{top}}(D)$")
    ax2.set_yscale("log")
    ax2.set_ylim(10, 12000)
    ax2.set_xticks(x)
    ax2.set_xticklabels(lbls)
    ax2.set_ylabel("Top invariant factor (log scale)")
    ax2.set_title(r"(b) Top Distance Invariant Factor Across Forms")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, tv in zip(x, topD):
        ax2.text(xi, tv * 1.15, f"{tv}", ha="center", va="bottom", fontsize=7.0, color="#6D28D9")

    fig.suptitle(r"Integral Smith Normal Form Profiles Across Finite-Field Matrix-Forms Graphs", fontsize=10.6, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_forms_unit_vs_torsion.pdf"))
    plt.close(fig)


def fig2_order64_split(data: dict) -> None:
    fs = data["forms_summary"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.21, left=0.07, right=0.98)

    k64 = ["Bil_2(2,3)", "Alt_2(4)", "Sym_2(3)"]
    l64 = [r"$\mathrm{Bil}_2(2,3)$" + "\n(deg 21)", r"$\mathrm{Alt}_2(4)$" + "\n(deg 35)", r"$\mathrm{Sym}_2(3)$" + "\n(deg 7)"]
    uA64 = [parse_snf(fs[k]["snf_A"]).get(1, 0) for k in k64]
    uL64 = [parse_snf(fs[k]["snf_L"]).get(1, 0) for k in k64]
    uQ64 = [parse_snf(fs[k]["snf_Q"]).get(1, 0) for k in k64]
    uD64 = [parse_snf(fs[k]["snf_D"]).get(1, 0) for k in k64]

    x = np.arange(len(k64))
    ax1.bar(x - 0.27, uA64, width=0.18, color="#2563EB", label="$A$")
    ax1.bar(x - 0.09, uL64, width=0.18, color="#D97706", label="$L$")
    ax1.bar(x + 0.09, uQ64, width=0.18, color="#7C3AED", label="$Q$")
    ax1.bar(x + 0.27, uD64, width=0.18, color="#0D9488", label="$D$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(l64)
    ax1.set_ylim(0, 60)
    ax1.set_ylabel("Unit factor count ($N=64$)")
    ax1.set_title(r"(a) Binary $N=64$ Forms: $(A,L,Q,D)$ Unit Ranks")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", ncol=2, frameon=True)
    for xi, a, l, qv, d in zip(x, uA64, uL64, uQ64, uD64):
        ax1.text(xi - 0.27, a + 0.8, f"{a}", ha="center", va="bottom", fontsize=6.8, color="#1D4ED8")
        ax1.text(xi - 0.09, l + 0.8, f"{l}", ha="center", va="bottom", fontsize=6.8, color="#B45309")
        ax1.text(xi + 0.09, qv + 0.8, f"{qv}", ha="center", va="bottom", fontsize=6.8, color="#6D28D9")
        ax1.text(xi + 0.27, d + 0.8, f"{d}", ha="center", va="bottom", fontsize=6.8, color="#0F766E")

    # Panel (b): Bilinear Bil_q(2,e) eigenvalue counts (s=-q-1 vs r=q^e-q-1)
    bk = ["Bil_2(2,2)", "Bil_2(2,3)", "Bil_3(2,2)"]
    bl = [r"$\mathrm{Bil}_2(2,2)$" + "\n($N=16$)", r"$\mathrm{Bil}_2(2,3)$" + "\n($N=64$)", r"$\mathrm{Bil}_3(2,2)$" + "\n($N=81$)"]
    mr_vals = [fs[k]["deg"] for k in bk]
    ns_vals = [fs[k]["N"] - 1 - fs[k]["deg"] for k in bk]
    xb = np.arange(len(bk))
    ax2.bar(xb - 0.19, ns_vals, width=0.36, color="#0D9488", label=r"$(q-1)$-eigenvalue mult. $m_s$")
    ax2.bar(xb + 0.19, mr_vals, width=0.36, color="#DC2626", label=r"$-(q^e-q+1)$-eigenvalue mult. $k$")
    ax2.set_xticks(xb)
    ax2.set_xticklabels(bl)
    ax2.set_ylim(0, 62)
    ax2.set_ylabel("Eigenspace dimension")
    ax2.set_title(r"(b) Bilinear $\mathrm{Bil}_q(2,e)$ Coprime Splitting Dimensions")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, nsv, mrv in zip(xb, ns_vals, mr_vals):
        ax2.text(xi - 0.19, nsv + 0.9, f"{nsv}", ha="center", va="bottom", fontsize=7.2, color="#0F766E")
        ax2.text(xi + 0.19, mrv + 0.9, f"{mrv}", ha="center", va="bottom", fontsize=7.2, color="#B91C1C")

    fig.suptitle(r"Binary Matrix-Form Separations ($N=64$) and Exact Bilinear Coprime Laws", fontsize=10.6, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_order64_srg_laplacian_split.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_forms_units(data)
    fig2_order64_split(data)
    print("F147_FIGS_OK: 2 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
