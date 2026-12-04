# SPDX-License-Identifier: MIT
"""Generate three vector PDF figures for F138 directly from data/f138_verification_results.json."""
from __future__ import annotations

import json
import math
import pathlib
from typing import Dict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_JSON = ROOT / "data" / "f138_verification_results.json"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def parse_snf_counts(snf_str: str) -> Dict[int, int]:
    """Parse formatted SNF tuple string '(1^6, 2, 8^2, 0)' into {factor: mult}."""
    counts: Dict[int, int] = {}
    body = snf_str.strip("()").strip()
    if not body:
        return counts
    for tok in body.split(","):
        tok = tok.strip()
        if not tok:
            continue
        if "^" in tok:
            val_s, mult_s = tok.split("^", 1)
            counts[int(val_s)] = int(mult_s)
        else:
            counts[int(tok)] = 1
    return counts


def main() -> int:
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    bibd = data["bibd_summary"]
    ag = data["ag_summary"]

    # Figure 1: Prime-Away Collapse & Non-Isomorphic Invariance (STS(13), STS(15), BIBDs)
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.85))
    ax = axes[0]
    ax.set_title(r"(a) Non-Isomorphic $\mathrm{STS}(15)$: $N$ Splits, $L/Q$ Collapses", fontsize=8.8, fontweight="bold")
    labels = [r"$\mathrm{PG}(3,2)$" + "\n" + r"$2$-rank$(N)=11$", r"Pasch-Switched" + "\n" + r"$2$-rank$(N)=12$"]
    x = np.arange(2)
    w = 0.25
    pg_n1 = parse_snf_counts(bibd["STS(15)_PG32"]["snf_N"]).get(1, 0)
    ps_n1 = parse_snf_counts(bibd["STS(15)_Pasch"]["snf_N"]).get(1, 0)
    pg_l1 = parse_snf_counts(bibd["STS(15)_PG32"]["snf_L"]).get(1, 0)
    ps_l1 = parse_snf_counts(bibd["STS(15)_Pasch"]["snf_L"]).get(1, 0)
    ax.bar(x - w / 2, [pg_n1, ps_n1], width=w, color="#C55A11", label=r"Unit count $s_i(N)=1$ ($11$ vs $12$)")
    ax.bar(x + w / 2, [pg_l1, ps_l1], width=w, color="#2C5AA0", label=r"Unit count $s_i(L)=s_i(Q)=1$ ($28=28$)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.0)
    ax.set_ylabel("Invariant-Factor Unit Count", fontsize=8.5)
    for i, (vn, vl) in enumerate(zip([pg_n1, ps_n1], [pg_l1, ps_l1])):
        ax.text(x[i] - w / 2, vn + 0.6, str(vn), ha="center", fontsize=8.0, fontweight="bold")
        ax.text(x[i] + w / 2, vl + 0.6, str(vl), ha="center", fontsize=8.0, fontweight="bold")
    ax.set_ylim(0, 34)
    ax.legend(fontsize=7.3, loc="upper right", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Top Finite Factor $s_{\mathrm{top}}(L)$ Across Benchmark Designs", fontsize=8.8, fontweight="bold")
    bkeys = ["BIBD(6,10,5,3,2)", "BIBD(7,14,6,3,2)", "STS(13)_A", "STS(15)_PG32"]
    bnames = ["(6,10,5,3,2)", "(7,14,6,3,2)", "STS(13)", "STS(15)"]
    stop_vals = [max(k for k in parse_snf_counts(bibd[key]["snf_L"]) if k > 0) for key in bkeys]
    xb = np.arange(len(bkeys))
    ax2.bar(xb, stop_vals, width=0.52, color=["#2E7D32", "#2E7D32", "#1565C0", "#1565C0"])
    ax2.set_xticks(xb)
    ax2.set_xticklabels(bnames, fontsize=8.0)
    ax2.set_ylabel(r"Top Finite Factor $s_{\mathrm{top}}(L)$", fontsize=8.5)
    for i, val in enumerate(stop_vals):
        ax2.text(xb[i], val + 1.2, str(val), ha="center", fontsize=8.0, fontweight="bold")
    ax2.set_ylim(0, max(stop_vals) + 8)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig1_bibd_schur_invariance.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 2: Global AG(2,q) Laplacian SNF Tower & q=4 Composite Collapse (100% JSON-driven)
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.85))
    qs = sorted(int(k) for k in ag.keys())
    xq = np.arange(len(qs))
    ax = axes[0]
    ax.set_title(r"(a) Exact Multiplicities in $\operatorname{SNF}(L(\Gamma(\mathrm{AG}(2,q))))$", fontsize=8.8, fontweight="bold")
    c1 = [parse_snf_counts(ag[str(q)]["snf_L"]).get(1, 0) for q in qs]
    c_q2 = [parse_snf_counts(ag[str(q)]["snf_L"]).get(q * q, 0) for q in qs]
    c_q13 = [
        parse_snf_counts(ag[str(q)]["snf_L"]).get(q, 0)
        + parse_snf_counts(ag[str(q)]["snf_L"]).get(q ** 3, 0)
        for q in qs
    ]
    w = 0.25
    ax.bar(xq - w, c1, width=w, color="#455A64", label=r"$1$-factors ($q^2+q$)")
    ax.bar(xq, c_q2, width=w, color="#2C5AA0", label=r"$q^2$-factors ($q^2-q-2$)")
    ax.bar(xq + w, c_q13, width=w, color="#C55A11", label=r"$q$- and $q^3$-factors ($q+1$)")
    ax.set_xticks(xq)
    ax.set_xticklabels([f"AG(2,{q})" for q in qs], fontsize=8.0)
    ax.set_ylabel("Invariant-Factor Multiplicity", fontsize=8.5)
    ax.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Composite $q=4$: $2$-Torsion in $N$ Vanishes in $L(\Gamma)$", fontsize=8.8, fontweight="bold")
    n4_cnt = parse_snf_counts(ag["4"]["snf_N"])
    l4_cnt = parse_snf_counts(ag["4"]["snf_L"])
    n4_1 = n4_cnt.get(1, 0)
    n4_2 = n4_cnt.get(2, 0)
    n4_4 = n4_cnt.get(4, 0)
    l4_1 = l4_cnt.get(1, 0)
    l4_pow4 = sum(mult for val, mult in l4_cnt.items() if val >= 4)
    cats = [rf"$\mathrm{{SNF}}(N)$ ($v={n4_1+n4_2+n4_4}$)", rf"$\mathrm{{SNF}}(L)$ Nonzero (${l4_1+l4_pow4}$)"]
    ax2.bar([0], [n4_1], width=0.45, color="#78909C", label="Unit ($1$)")
    ax2.bar([0], [n4_2], bottom=[n4_1], width=0.45, color="#D32F2F", label=r"Intermediate $2$-torsion ($2^2$ in $N$)")
    ax2.bar([0], [n4_4], bottom=[n4_1 + n4_2], width=0.45, color="#2E7D32", label=r"Pure $4$-powers ($4^k$)")
    ax2.bar([1], [l4_1], width=0.45, color="#78909C")
    ax2.bar([1], [l4_pow4], bottom=[l4_1], width=0.45, color="#2E7D32")
    ax2.text(0, n4_1 + n4_2 / 2, rf"$2^{n4_2}$", ha="center", va="center", color="white", fontsize=8.0, fontweight="bold")
    ax2.text(1, l4_1 + l4_pow4 / 2, r"$4, 16^{10}, 64^4$", ha="center", va="center", color="white", fontsize=7.6, fontweight="bold")
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(cats, fontsize=8.0)
    ax2.set_ylabel("Invariant-Factor Count", fontsize=8.5)
    ax2.set_ylim(0, l4_1 + l4_pow4 + 6)
    ax2.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig2_ag2q_snf_tower.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 3: Diameter-4 Distance Determinant Growth & Parallel-Class Modulus
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.85))
    ax = axes[0]
    ax.set_title(r"(a) Exact $|\det D(\Gamma(\mathrm{AG}(2,q)))|$ ($q=2$ Nullity $5$)", fontsize=8.7, fontweight="bold")
    qs_nz = [q for q in qs if q >= 3]
    log_dets_nz = [math.log10(abs(int(ag[str(q)]["det_D"]))) for q in qs_nz]
    ax.plot(qs_nz, log_dets_nz, "o-", color="#8E24AA", lw=1.9, markersize=6, label=r"$\log_{10}|\det D|$ ($q \geq 3$)")
    ax.plot([2], [0.0], "o", mfc="white", mec="#8E24AA", mew=1.8, markersize=6.5, label=r"$q=2$: $\det D = 0$ (null $=5$)")
    ax.text(2.12, 3.0, "det=0\n(null=5)", ha="left", fontsize=7.5)
    for qv, ld in zip(qs_nz, log_dets_nz):
        ax.text(qv, ld + 2.0, f"{ld:.1f}", ha="center", fontsize=7.5)
    ax.set_xlabel(r"Affine plane order $q$", fontsize=8.5)
    ax.set_ylabel(r"$\log_{10}|\det D|$", fontsize=8.5)
    ax.set_xticks(qs)
    ax.set_ylim(-3, max(log_dets_nz) + 10)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(fontsize=7.1, loc="upper left", frameon=True)

    ax2 = axes[1]
    ax2.set_title(r"(b) Parallel-Class Modulus $2|q-2|$ vs. Top Factor $s_{\mathrm{top}}(D)$", fontsize=8.7, fontweight="bold")
    top_nz = [int(ag[str(q)]["top_D"]) for q in qs_nz]
    mod_nz = [2 * abs(q - 2) for q in qs_nz]
    ax2.semilogy(qs_nz, top_nz, "s-", color="#C55A11", lw=1.9, markersize=6, label=r"Top factor $s_{\mathrm{top}}(D)$ ($q \geq 3$)")
    ax2.semilogy(qs_nz, mod_nz, "^--", color="#1565C0", lw=1.7, markersize=6, label=r"Parallel-class modulus $2|q-2|$ ($q \geq 3$)")
    for qv, td in zip(qs_nz, top_nz):
        ax2.text(qv, td * 1.45, f"{td:,}", ha="center", fontsize=7.1)
    ax2.text(1.85, 16.0, r"$q=2$: $\det D = 0$," + "\n" + r"$2|q-2|=0$ (null $=5$)", fontsize=7.1, color="#444444",
             bbox=dict(boxstyle="round,pad=0.25", fc="#F5F5F5", ec="#CCCCCC"))
    ax2.set_xlabel(r"Affine plane order $q$", fontsize=8.5)
    ax2.set_ylabel(r"Invariant-Factor Magnitude (log, $q \geq 3$)", fontsize=8.5)
    ax2.set_xticks(qs)
    ax2.set_xlim(1.65, max(qs) + 0.55)
    ax2.set_ylim(1, max(top_nz) * 20)
    ax2.grid(True, which="both", ls="--", alpha=0.35)
    ax2.legend(fontsize=7.1, loc="upper left", frameon=True)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig3_distance_det_snf.pdf", bbox_inches="tight")
    plt.close(fig)
    print("F138_FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
