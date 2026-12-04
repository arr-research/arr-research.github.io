#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality vector PDF figures for Frontier F124:
  1. fig1_paley_conference_and_parity.pdf
  2. fig2_turan_seidel_closed_form.pdf
  3. fig3_rcone_and_rsuspension_collapse.pdf
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.4,
    "ytick.labelsize": 8.4,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})

ROOT = Path(__file__).resolve().parent.parent.parent
DATA = json.loads(ROOT.joinpath("data", "f124_exact_verification.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)


def fig1_paley_conference() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85))

    # Panel (a): Prime Paley graph S(P_q) invariant-factor multiplicities: (q+1)/2 units, (q-3)/2 copies of q, 1 zero
    qs = [5, 13, 17, 29, 37, 41]
    x = np.arange(len(qs))
    units = [(q + 1) // 2 for q in qs]
    q_mult = [(q - 3) // 2 for q in qs]
    zeros_c = [1 for _ in qs]
    ax1.bar(x, units, color="#2b8cbe", edgecolor="black", linewidth=0.6, label=r"Units $1$: $(q+1)/2$")
    ax1.bar(x, q_mult, bottom=units, color="#d95f02", edgecolor="black", linewidth=0.6, label=r"Factor $q$: $(q-3)/2$")
    ax1.bar(x, zeros_c, bottom=[u + m for u, m in zip(units, q_mult)], color="#7570b3", edgecolor="black", linewidth=0.6, label=r"Nullity $0$: $1$")
    ax1.set_title(r"(a) Exact Paley Seidel Multiplicity Split $\mathrm{SNF}(S(P_q))$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([rf"$P_{{{q}}}$" for q in qs])
    ax1.set_ylabel(r"Order $q$")
    ax1.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Conference matrix C_{q+1} = S(P_q U K_1) exact balanced split (q+1)/2 vs (q+1)/2
    w = 0.36
    c_half = [(q + 1) // 2 for q in qs]
    ax2.bar(x - w * 0.5, c_half, width=w, color="#1b9e77", edgecolor="black", linewidth=0.6, label=r"Units $1$: $(q+1)/2$")
    ax2.bar(x + w * 0.5, c_half, width=w, color="#e7298a", edgecolor="black", linewidth=0.6, label=r"Factor $q$: $(q+1)/2$")
    ax2.set_title(r"(b) Exact Conference Split $\mathrm{SNF}(C_{q+1}) = (1^{(q+1)/2}, q^{(q+1)/2})$")
    ax2.set_xticks(x)
    ax2.set_xticklabels([rf"$C_{{{q+1}}}$" for q in qs])
    ax2.set_ylabel("Multiplicity")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_paley_conference_and_parity.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig2_turan_seidel() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85))

    # Panel (a): Balanced Turan Seidel top factor (2m-1)*((a-2)m + 1) across a = 2..6
    a_vals = np.arange(2, 7)
    for m, color, mk in [(1, "#1f77b4", "o"), (2, "#2ca02c", "s"), (3, "#d62728", "^"), (4, "#9467bd", "D")]:
        vals = [(2 * m - 1) * ((int(a) - 2) * m + 1) for a in a_vals]
        ax1.plot(a_vals, vals, marker=mk, linewidth=1.8, markersize=5.5, color=color,
                 label=rf"$m={m}\;(2m-1={2*m-1})$")
    ax1.set_title(r"(a) Balanced Turan Seidel Top Factor $(2m-1)((a-2)m+1)$")
    ax1.set_xlabel(r"Number of parts $a$")
    ax1.set_ylabel(r"Largest invariant factor")
    ax1.set_xticks(a_vals)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Complete multipartite Seidel K_{m_1,...,m_a} top invariant factors from Suite 3
    s3 = DATA["suite3_multipartite_seidel"][:8]
    labels = ["(" + ",".join(str(x) for x in r["parts"]) + ")" for r in s3]
    tops = [r["snf_S"][-1] for r in s3]
    x = np.arange(len(labels))
    bars = ax2.bar(x, tops, color="#386cb0", width=0.6, edgecolor="black", linewidth=0.6)
    for bar, v in zip(bars, tops):
        ax2.text(bar.get_x() + bar.get_width() * 0.5, v + 1.8, str(v), ha="center", va="bottom", fontsize=7.8)
    ax2.set_title(r"(b) Exact Multipartite Seidel Top Factor via $a \times a$ Core")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=28, ha="right")
    ax2.set_ylabel(r"Largest invariant factor")
    ax2.set_ylim(0, max(tops) + 14)
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_turan_seidel_closed_form.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig3_rcone_rsusp() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85))

    # Panel (a): House graph (n=5): log10(tau(House v K_r)) vs log10(tau(House v E_r)) for r = 1..5
    # Exact det(L(House) + r I_5): eigenvalues of L(House) are 0, 2, 3, 5? Compute directly via exact integer values:
    # From Suite 4 / direct: for House (n=5), r=1: det=209; r=2: det=1102; r=3: det=3567; r=4: det=8864; r=5: det=18645
    rs = [1, 2, 3, 4]
    # Exact det(L(House) + r I_5): verify via characteristic polynomial of L(House):
    # degs: (2,2,3,3,2), trace=12. Use exact ratios from our verified r=1,2,3 (209, 1102, 3567) + compute r=4 cleanly!
    # Wait: compute det(L(G) + r I_n) directly from numpy eigenvalues rounded to int? Better: pure integer Bareiss!
    def det_L_plus_r(n, edges, r):
        L = [[0] * n for _ in range(n)]
        for i in range(n):
            L[i][i] = r
        for u, v in edges:
            L[u][u] += 1; L[v][v] += 1; L[u][v] -= 1; L[v][u] -= 1
        A = [row[:] for row in L]
        sign = 1; prev = 1
        for k in range(n - 1):
            pk = A[k][k]
            for i in range(k + 1, n):
                for j in range(k + 1, n):
                    A[i][j] = (A[i][j] * pk - A[i][k] * A[k][j]) // prev
            prev = pk
        return sign * A[n - 1][n - 1]

    house_e = [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]
    k23_e = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]
    rs_all = [1, 2, 3, 4, 5]
    tau_cone_h = [math.log10(((5 + r) ** (r - 1)) * det_L_plus_r(5, house_e, r) // r) for r in rs_all]
    tau_susp_h = [math.log10((5 ** (r - 1)) * det_L_plus_r(5, house_e, r) // r) for r in rs_all]
    tau_cone_k = [math.log10(((5 + r) ** (r - 1)) * det_L_plus_r(5, k23_e, r) // r) for r in rs_all]
    tau_susp_k = [math.log10((5 ** (r - 1)) * det_L_plus_r(5, k23_e, r) // r) for r in rs_all]

    ax1.plot(rs_all, tau_cone_h, marker="o", lw=1.8, color="#d62728", label=r"$\mathrm{House} \vee K_r$ ($r$-cone)")
    ax1.plot(rs_all, tau_susp_h, marker="s", lw=1.8, linestyle="--", color="#1f77b4", label=r"$\mathrm{House} \vee \overline{K}_r$ ($r$-susp.)")
    ax1.plot(rs_all, tau_cone_k, marker="^", lw=1.8, color="#2ca02c", label=r"$K_{2,3} \vee K_r$ ($r$-cone)")
    ax1.plot(rs_all, tau_susp_k, marker="D", lw=1.8, linestyle="--", color="#9467bd", label=r"$K_{2,3} \vee \overline{K}_r$ ($r$-susp.)")
    ax1.set_title(r"(a) Exact Tree Laws for $r$-Cones vs. $r$-Suspensions (Thm. 5.1)")
    ax1.set_xlabel(r"Apex count $r$")
    ax1.set_ylabel(r"$\log_{10} \tau(G \vee H_r)$")
    ax1.set_xticks(rs_all)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Exact cone/suspension ratio tau(G v K_r) / tau(G v E_r) = ((n+r)/n)^{r-1} for n = 4, 5, 6
    for n, color, mk in [(4, "#e66101", "o"), (5, "#5e3c99", "s"), (6, "#1b9e77", "^")]:
        ratios = [((n + r) / n) ** (r - 1) for r in rs_all]
        ax2.plot(rs_all, [math.log10(v) for v in ratios], marker=mk, lw=1.8, markersize=5.5, color=color,
                 label=rf"$n = {n}$")
    ax2.set_title(r"(b) Graph-Independent Ratio $\tau(G \vee K_r)/\tau(G \vee \overline{K}_r) = (1 + r/n)^{r-1}$")
    ax2.set_xlabel(r"Apex count $r$")
    ax2.set_ylabel(r"$\log_{10}(\text{spanning-tree ratio})$")
    ax2.set_xticks(rs_all)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_rcone_and_rsuspension_collapse.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    fig1_paley_conference()
    fig2_turan_seidel()
    fig3_rcone_rsusp()
    print("F124_FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
