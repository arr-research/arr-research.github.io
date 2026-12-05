# SPDX-License-Identifier: MIT
"""
Generate two crisp JSON-driven vector PDF figures for F150:
  1. fig1_prime_power_vs_crown_snf.pdf
  2. fig2_char3_semiprime_collapse.pdf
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
DATA_PATH = ROOT.joinpath("data", "f150_verification_results.json")
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.6,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.8,
    "xtick.labelsize": 7.6,
    "ytick.labelsize": 7.7,
    "legend.fontsize": 7.3,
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


def fig1_pk_crown(data: dict) -> None:
    pk = data["pk_summary"]
    cr = data["crown_summary"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.20, left=0.07, right=0.98)

    pkeys = ["X(4)", "X(8)", "X(9)", "X(16)", "X(25)", "X(27)", "X(32)", "X(49)"]
    plbls = [r"$2^2$", r"$2^3$", r"$3^2$", r"$2^4$", r"$5^2$", r"$3^3$", r"$2^5$", r"$7^2$"]
    x1 = np.arange(len(pkeys))
    rkA = [pk[k]["n"] - parse_snf(pk[k]["snf_A"]).get(0, 0) for k in pkeys]
    rkD = [pk[k]["n"] - parse_snf(pk[k]["snf_D"]).get(0, 0) for k in pkeys]
    c2D = [parse_snf(pk[k]["snf_D"]).get(2, 0) for k in pkeys]

    ax1.bar(x1 - 0.25, rkA, width=0.24, color="#2563EB", label=r"$\mathrm{rk}(A) = p$ ($X_n$ Turán)")
    ax1.bar(x1, rkD, width=0.24, color="#0D9488", label=r"$\mathrm{rk}(D) = p^k$ ($k\geq 3$ or $p\geq 3$)")
    ax1.bar(x1 + 0.25, c2D, width=0.24, color="#D97706", label=r"Mult. of factor $2$ in $\mathrm{SNF}(D)$")
    ax1.set_xticks(x1)
    ax1.set_xticklabels(plbls)
    ax1.set_ylim(0, 58)
    ax1.set_ylabel("Rank / invariant-factor multiplicity")
    ax1.set_title(r"(a) Prime-Power $X_{p^k}$ Ranks and Factor-$2$ Multiplicity")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, ra, rd in zip(x1, rkA, rkD):
        ax1.text(xi - 0.25, ra + 0.8, f"{ra}", ha="center", va="bottom", fontsize=6.4, color="#1D4ED8")
        ax1.text(xi, rd + 0.8, f"{rd}", ha="center", va="bottom", fontsize=6.4, color="#0F766E")

    ckeys = ["X(10)", "X(14)", "X(22)", "X(26)", "X(34)", "X(38)", "X(46)", "X(58)", "X(62)", "X(74)"]
    pvals = [cr[k]["p"] for k in ckeys]
    s_pen = [sorted(v for v, c in parse_snf(cr[k]["snf_D"]).items() if v > 0 for _ in range(c))[-2] for k in ckeys]
    s_top = [max(v for v in parse_snf(cr[k]["snf_D"]) if v > 0) for k in ckeys]
    x2 = np.arange(len(ckeys))
    ax2.plot(x2, s_top, "o-", color="#7C3AED", linewidth=1.8, markersize=5, label=r"Top $s_{\mathrm{top}}(D) = 6(p-4)/\gcd(3,p-4)$")
    ax2.plot(x2, s_pen, "s--", color="#DC2626", linewidth=1.6, markersize=5, label=r"Subtop $2\gcd(3,p-4) \in \{2, 6\}$")
    ax2.set_xticks(x2)
    ax2.set_xticklabels([f"{p}" for p in pvals])
    ax2.set_xlabel(r"Odd prime $p$ in crown $X_{2p}$ ($\mathrm{null}(D)=p-1$)")
    ax2.set_ylabel("Invariant factor value")
    ax2.set_ylim(0, 200)
    ax2.set_title(r"(b) Crown $X_{2p}$ Modulo-$3$ Invariant Split")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    ax2.legend(loc="upper left", frameon=True)
    for xi, tv, pv in zip(x2, s_top, s_pen):
        ax2.text(xi, tv + 4, f"{tv}", ha="center", va="bottom", fontsize=6.4, color="#6D28D9")
        if pv == 6:
            ax2.text(xi, pv + 8 if tv < 12 else pv + 4, "6", ha="center", va="bottom", fontsize=6.3, color="#B91C1C")

    fig.suptitle(r"Unitary Cayley Graphs $X_n = \mathrm{Cay}(\mathbb{Z}_n, \mathbb{Z}_n^\times)$: Prime-Power and Crown Laws", fontsize=10.5, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig1_prime_power_vs_crown_snf.pdf"))
    plt.close(fig)


def fig2_semiprime(data: dict) -> None:
    sm = data["semi_summary"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 3.45))
    fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.22, left=0.07, right=0.98)

    skeys = ["X(15)", "X(21)", "X(33)", "X(39)", "X(51)", "X(57)", "X(69)", "X(35)", "X(55)", "X(65)"]
    lbls = ["3x5", "3x7", "3x11", "3x13", "3x17", "3x19", "3x23", "5x7", "5x11", "5x13"]
    xs = np.arange(len(skeys))
    rks = [sm[k]["rk_D"] for k in skeys]
    nuls = [sm[k]["null_D"] for k in skeys]

    ax1.bar(xs - 0.19, rks, width=0.36, color="#0D9488", label=r"$\mathrm{rk}(D(X_{pq}))$")
    ax1.bar(xs + 0.19, nuls, width=0.36, color="#DC2626", label=r"$\mathrm{null}(D) = q-1$ ($p=3$) vs. $0$ ($p>3$)")
    ax1.set_xticks(xs)
    ax1.set_xticklabels(lbls, rotation=24)
    ax1.set_ylim(0, 78)
    ax1.set_ylabel("Dimension (rank / kernel)")
    ax1.set_title(r"(a) Characteristic-$3$ Kernel Collapse in Semiprimes $X_{pq}$")
    ax1.grid(axis="y", linestyle=":", alpha=0.55)
    ax1.legend(loc="upper left", frameon=True)
    for xi, rv, nv in zip(xs, rks, nuls):
        ax1.text(xi - 0.19, rv + 1.0, f"{rv}", ha="center", va="bottom", fontsize=6.4, color="#0F766E")
        ax1.text(xi + 0.19, nv + 1.0, f"{nv}", ha="center", va="bottom", fontsize=6.4, color="#B91C1C")

    # Panel (b): Top invariant factor s_top(D) vs mod-4 branching across X_{3q} vs full-rank X_{pq}
    topD = [max(v for v in parse_snf(sm[k]["snf_D"]) if v > 0) for k in skeys]
    cols = ["#2563EB" if sm[k]["a"] == 3 and sm[k]["b"] % 4 == 1 else ("#D97706" if sm[k]["a"] == 3 else "#059669") for k in skeys]
    ax2.bar(xs, topD, width=0.55, color=cols)
    ax2.set_yscale("log")
    ax2.set_ylim(5, 3500)
    ax2.set_xticks(xs)
    ax2.set_xticklabels(lbls, rotation=24)
    ax2.set_ylabel(r"Top nonzero invariant factor $s_{\mathrm{top}}(D)$")
    ax2.set_title(r"(b) $X_{3q}$ Mod-$4$ Scaling ($q\equiv 1$ vs. $3$ mod $4$) and $p>3$")
    ax2.grid(axis="y", linestyle=":", alpha=0.55)
    from matplotlib.patches import Patch
    handles = [
        Patch(color="#2563EB", label=r"$p=3, q\equiv 1$ (mod 4): $6(q-3)$"),
        Patch(color="#D97706", label=r"$p=3, q\equiv 3$ (mod 4): $3(q-3)$"),
        Patch(color="#059669", label=r"$p>3$ nonsingular"),
    ]
    ax2.legend(handles=handles, loc="upper left", frameon=True)
    for xi, tv in zip(xs, topD):
        ax2.text(xi, tv * 1.15, f"{tv}", ha="center", va="bottom", fontsize=6.5, color="#1F2937")

    fig.suptitle(r"Semiprime Tensor Graphs $X_{pq} = K_p \otimes K_q$: Distance Nullity at $p=3$ vs. Full Rank", fontsize=10.5, fontweight="bold")
    fig.savefig(FIG_DIR.joinpath("fig2_char3_semiprime_collapse.pdf"))
    plt.close(fig)


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    fig1_pk_crown(data)
    fig2_semiprime(data)
    print("F150_FIGS_OK: 2 JSON-driven vector PDFs generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
