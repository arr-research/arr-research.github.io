# SPDX-License-Identifier: MIT
"""
Generate two crisp JSON-driven vector figures for F149:
  1. fig1_paley_distance_law_vs_char3.pdf
  2. fig2_cyclotomic_gp_and_mate_spectra.pdf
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
DATA_PATH = ROOT.joinpath("data", "f149_verification_results.json")
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.6,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.8,
    "xtick.labelsize": 7.5,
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


def fig1_paley_law(data: dict) -> None:
    ps = data["paley_summary"]
    ms = data["mates_summary"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.22, left=0.07, right=0.98)

    keys = ["P(5)", "P(13)", "P(17)", "P(29)", "P(37)", "P(41)", "P(53)", "P(61)", "P(73)", "P(89)", "P(97)"]
    lbls = ["5", "13", "17", "29", "37", "41", "53", "61", "73", "89", "97"]
    tqs = [abs(ps[k]["tq"]) for k in keys]
    tops = [max(v for v in parse_snf(ps[k]["snf_D"]) if v > 0) for k in keys]
    x = np.arange(len(keys))
    ax1.bar(x - 0.19, tqs, width=0.36, color="#0D9488", label=r"Middle factor $|t_p| = |p-9|/4$")
    ax1.bar(x + 0.19, tops, width=0.36, color="#7C3AED", label=r"Top factor $\mathrm{lcm}(|t_p|, 3(p-1)/2)$")
    ax1.set_yscale("log")
    ax1.set_ylim(0.7, 5000)
    ax1.set_xticks(x)
    ax1.set_xticklabels(lbls)
    ax1.set_xlabel(r"Prime Paley order $p \equiv 1\ (\mathrm{mod}\ 4)$")
    ax1.set_ylabel("Invariant factor (log scale)")
    ax1.set_title(r"(a) Exact All-Prime Paley Distance Factors ($p \leq 97$)")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, tv, tpv in zip(x, tqs, tops):
        ax1.text(xi - 0.19, tv * 1.15, f"{tv}", ha="center", va="bottom", fontsize=6.4, color="#0F766E")
        ax1.text(xi + 0.19, tpv * 1.15, f"{tpv}", ha="center", va="bottom", fontsize=6.2, color="#6D28D9")

    m_keys = ["Paley(9)", "Paley(25)", "Paley(49)", "Paley(81)"]
    m_lbls = ["$P(9)$*\n($3|q$)", "$P(25)$\n($5|q$)", "$P(49)$\n($7|q$)", "$P(81)$*\n($3|q$)"]
    uL = [parse_snf(ms[k]["snf_L"]).get(1, 0) for k in m_keys]
    uD = [parse_snf(ms[k]["snf_D"]).get(1, 0) for k in m_keys]
    xm = np.arange(len(m_keys))
    ax2.bar(xm - 0.19, uL, width=0.36, color="#D97706", label=r"Laplacian units $m_1(L)$")
    ax2.bar(xm + 0.19, uD, width=0.36, color="#2563EB", label=r"Distance units $m_1(D)$")
    ax2.set_xticks(xm)
    ax2.set_xticklabels(m_lbls)
    ax2.set_ylim(0, 34)
    ax2.set_ylabel("Unit invariant-factor count")
    ax2.set_title(r"(b) Char-$3$ Distance Fracturing (*) vs. $p \neq 3$ Immunity")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, lv, dv in zip(xm, uL, uD):
        ax2.text(xi - 0.19, lv + 0.6, f"{lv}", ha="center", va="bottom", fontsize=7.0, color="#B45309")
        ax2.text(xi + 0.19, dv + 0.6, f"{dv}", ha="center", va="bottom", fontsize=7.0, color="#1D4ED8")

    fig.suptitle(r"Paley Distance $\mathrm{SNF}$ Law ($q \equiv 5, 1\ (\mathrm{mod}\ 8)$) and Characteristic-$3$ Fracturing", fontsize=10.5, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_paley_distance_law_vs_char3.pdf"))
    plt.close(fig)


def fig2_gp_spectra(data: dict) -> None:
    gs = data["gp_summary"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.22, left=0.07, right=0.98)

    gkeys = ["GP(7,3)", "GP(13,3)", "GP(19,3)", "GP(31,3)", "GP(37,3)", "GP(43,3)", "GP(17,4)", "GP(41,4)", "GP(73,4)"]
    glbls = ["(7,3)", "(13,3)", "(19,3)", "(31,3)", "(37,3)", "(43,3)", "(17,4)", "(41,4)", "(73,4)"]
    uA = [parse_snf(gs[k]["snf_A"]).get(1, 0) for k in gkeys]
    uD = [parse_snf(gs[k]["snf_D"]).get(1, 0) for k in gkeys]
    xg = np.arange(len(gkeys))
    ax1.bar(xg - 0.19, uA, width=0.36, color="#2563EB", label=r"Adjacency units $m_1(A)$")
    ax1.bar(xg + 0.19, uD, width=0.36, color="#0D9488", label=r"Distance units $m_1(D)$")
    ax1.set_xticks(xg)
    ax1.set_xticklabels(glbls, rotation=24)
    ax1.set_ylim(0, 68)
    ax1.set_ylabel("Unit invariant-factor count")
    ax1.set_title(r"(a) Cubic & Quartic Generalized Paley $GP(p, d)$ Units")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, av, dv in zip(xg, uA, uD):
        ax1.text(xi - 0.19, av + 0.8, f"{av}", ha="center", va="bottom", fontsize=6.6, color="#1D4ED8")
        ax1.text(xi + 0.19, dv + 0.8, f"{dv}", ha="center", va="bottom", fontsize=6.6, color="#0F766E")

    topL = [max(v for v in parse_snf(gs[k]["snf_L"]) if v > 0) for k in gkeys]
    topD = [max(v for v in parse_snf(gs[k]["snf_D"]) if v > 0) for k in gkeys]
    ax2.bar(xg - 0.21, topL, width=0.34, color="#D97706", label=r"Top nonzero Laplacian factor $s_{\mathrm{top}}(L)$")
    ax2.bar(xg + 0.21, topD, width=0.34, color="#7C3AED", label=r"Top distance factor $s_{\mathrm{top}}(D)$")
    ax2.set_yscale("log")
    ax2.set_ylim(3, 600000)
    ax2.set_xticks(xg)
    ax2.set_xticklabels(glbls, rotation=24)
    ax2.set_ylabel("Top invariant factor (log scale)")
    ax2.set_title(r"(b) Critical Group Top Factor $s_{\mathrm{top}}(L)$ vs. $s_{\mathrm{top}}(D)$")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, lv, dv in zip(xg, topL, topD):
        if lv * 10 > dv * 7 and dv * 10 > lv * 7:
            ax2.text(xi - 0.24, lv * 1.12, f"{lv}", ha="right", va="bottom", fontsize=5.6, color="#B45309")
            ax2.text(xi + 0.24, dv * 1.45, f"{dv}", ha="left", va="bottom", fontsize=5.6, color="#6D28D9")
        else:
            ax2.text(xi - 0.21, lv * 1.15, f"{lv}", ha="center", va="bottom", fontsize=5.6, color="#B45309")
            ax2.text(xi + 0.21, dv * 1.15, f"{dv}", ha="center", va="bottom", fontsize=5.6, color="#6D28D9")

    fig.suptitle(r"Generalized Cyclotomic Paley Graphs $GP(p,3)$ and $GP(p,4)$ Integral $\mathrm{SNF}$ Profiles", fontsize=10.5, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_cyclotomic_gp_and_mate_spectra.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_paley_law(data)
    fig2_gp_spectra(data)
    print("F149_FIGS_OK: 2 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
