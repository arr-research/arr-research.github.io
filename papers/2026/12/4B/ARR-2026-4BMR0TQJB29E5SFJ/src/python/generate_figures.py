# SPDX-License-Identifier: MIT
"""Generate three vector PDF figures for F140 directly from data/f140_verification_results.json."""
from __future__ import annotations

import json
import pathlib
from typing import Dict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_JSON = ROOT / "data" / "f140_verification_results.json"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def parse_snf_counts(snf_str: str) -> Dict[int, int]:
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
    wq = data["wq_summary"]
    dual = data["dual_split_summary"]
    polar = data["polar_summary"]

    # Figure 1: Symplectic W(q) Laplacian SNF Decomposition & Top Invariant Growth
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.9))
    qs = [2, 3, 4, 5]
    xq = np.arange(len(qs))

    ax = axes[0]
    ax.set_title(r"(a) Exact Multiplicities in $\operatorname{SNF}(L(W(q)))$", fontsize=8.8, fontweight="bold")
    c_u = np.array([parse_snf_counts(wq[f"W({q})"]["snf_L"]).get(1, 0) for q in qs])
    c_mid = np.array([parse_snf_counts(wq[f"W({q})"]["snf_L"]).get(q * q + 1, 0) for q in qs])
    c_N = np.array([parse_snf_counts(wq[f"W({q})"]["snf_L"]).get((q + 1) * (q * q + 1), 0) for q in qs])
    c_top = np.array([parse_snf_counts(wq[f"W({q})"]["snf_L"]).get((q * q + 1) * (q + 1) ** 2, 0) for q in qs])
    c_z = np.array([parse_snf_counts(wq[f"W({q})"]["snf_L"]).get(0, 0) for q in qs])
    ax.bar(xq, c_u, width=0.52, color="#455A64", label=r"$1^{g+1}$")
    ax.bar(xq, c_mid, bottom=c_u, width=0.52, color="#C55A11", label=r"$(q^2+1)^{q^2-1}$")
    ax.bar(xq, c_N + c_top, bottom=c_u + c_mid, width=0.52, color="#2C5AA0", label=r"$N^1,\; ((q^2+1)(q+1)^2)^{g-1}$")
    ax.bar(xq, c_z, bottom=c_u + c_mid + c_N + c_top, width=0.52, color="#9E9E9E", label=r"$0^1$ corank")
    for i, q in enumerate(qs):
        ax.text(xq[i], wq[f"W({q})"]["N"] + 3, f"N={wq[f'W({q})']['N']}", ha="center", fontsize=7.6, fontweight="bold")
    ax.set_xticks(xq)
    ax.set_xticklabels([f"W({q})" for q in qs], fontsize=8.2)
    ax.set_ylabel("Invariant-Factor Count", fontsize=8.5)
    ax.set_ylim(0, 178)
    ax.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Top Finite Factor $s_{\mathrm{top}}$ Across $L$, $Q$, and $D$ on $W(q)$", fontsize=8.8, fontweight="bold")
    tL = [max(k for k in parse_snf_counts(wq[f"W({q})"]["snf_L"]) if k > 0) for q in qs]
    tQ = [max(k for k in parse_snf_counts(wq[f"W({q})"]["snf_Q"]) if k > 0) for q in qs]
    tD = [max(k for k in parse_snf_counts(wq[f"W({q})"]["snf_D"]) if k > 0) for q in qs]
    ax2.semilogy(xq, tQ, "o-", color="#8E24AA", lw=1.9, ms=5.8, label=r"$s_{\mathrm{top}}(Q(W(q)))$")
    ax2.semilogy(xq, tD, "s--", color="#2E7D32", lw=1.9, ms=5.5, label=r"$s_{\mathrm{top}}(D(W(q)))$")
    ax2.semilogy(xq, tL, "^:", color="#C55A11", lw=1.9, ms=5.8, label=r"$s_{\mathrm{top}}(L(W(q)))$")
    for i in range(len(qs)):
        ax2.annotate(f"{tQ[i]:,}", (xq[i], tQ[i]), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=6.9, color="#6A1B9A")
    ax2.set_xticks(xq)
    ax2.set_xticklabels([f"W({q})" for q in qs], fontsize=8.2)
    ax2.set_ylabel("Top Invariant Factor (log scale)", fontsize=8.5)
    ax2.set_ylim(15, 28000)
    ax2.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax2.grid(True, which="both", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig1_wq_snf_tower.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 2: Co-Spectral Dual Splitting W(q) vs Q(4,q) (delta_q = q(q-1)^2/2)
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.9))
    dkeys = ["q=3", "q=5"]
    xd = np.arange(len(dkeys))
    w = 0.24

    ax = axes[0]
    ax.set_title(r"(a) Unit Drop & $\mathrm{GF}(2)$-Rank Differential ($W(q)$ vs. $Q(4,q)$)", fontsize=8.6, fontweight="bold")
    rkW = [dual[k]["rk2_NNt_W"] for k in dkeys]
    rkQ = [dual[k]["rk2_NtN_Q"] for k in dkeys]
    delts = [dual[k]["delta_q"] for k in dkeys]
    ax.bar(xd - w, rkW, width=w, color="#2C5AA0", label=r"$W(q)$: $1^{g+1}$ ($\operatorname{rk}_2(NN^\top)=g+1$)")
    ax.bar(xd, rkQ, width=w, color="#C55A11", label=r"$Q(4,q)$: $1^{q^2+1}$ ($\operatorname{rk}_2(N^\top N)=q^2+1$)")
    ax.bar(xd + w, delts, width=w, color="#2E7D32", label=r"$2$-torsion split $\delta_q = q(q-1)^2/2$")
    for i in range(len(dkeys)):
        ax.text(xd[i] - w, rkW[i] + 1.2, str(rkW[i]), ha="center", fontsize=7.8, fontweight="bold")
        ax.text(xd[i], rkQ[i] + 1.2, str(rkQ[i]), ha="center", fontsize=7.8, fontweight="bold")
        ax.text(xd[i] + w, delts[i] + 1.2, str(delts[i]), ha="center", fontsize=7.8, fontweight="bold")
    ax.set_xticks(xd)
    ax.set_xticklabels([r"$q=3$ ($N=40$)", r"$q=5$ ($N=156$)"], fontsize=8.2)
    ax.set_ylabel(r"Rank / Split Count ($\delta_q$)", fontsize=8.5)
    ax.set_ylim(0, 79)
    ax.legend(fontsize=7.1, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Top-Shelf Splitting $(s/2)^{\delta_q}$ vs. $s^{q^2-1}$ on $L(Q(4,q))$", fontsize=8.6, fontweight="bold")
    w2 = 0.30
    halved = [parse_snf_counts(dual[k]["Q4_snf_L"]).get((dual[k]["q"] ** 2 + 1) * ((dual[k]["q"] + 1) ** 2) // 2, 0) for k in dkeys]
    full_q = [parse_snf_counts(dual[k]["Q4_snf_L"]).get((dual[k]["q"] ** 2 + 1) * ((dual[k]["q"] + 1) ** 2), 0) for k in dkeys]
    full_w = [parse_snf_counts(dual[k]["W_snf_L"]).get((dual[k]["q"] ** 2 + 1) * ((dual[k]["q"] + 1) ** 2), 0) for k in dkeys]
    ax2.bar(xd - w2 / 2, full_w, width=w2, color="#2C5AA0", label=r"$W(q)$ intact top shelf $(s_{\mathrm{top}})^{g-1}$")
    ax2.bar(xd + w2 / 2, full_q, width=w2, color="#E65100", label=r"$Q(4,q)$ unshifted $(s_{\mathrm{top}})^{q^2-1}$")
    ax2.bar(xd + w2 / 2, halved, bottom=full_q, width=w2, color="#FFB300", label=r"$Q(4,q)$ halved $(s_{\mathrm{top}}/2)^{\delta_q}$")
    for i in range(len(dkeys)):
        ax2.text(xd[i] - w2 / 2, full_w[i] + 1.2, f"g-1={full_w[i]}", ha="center", fontsize=7.5, fontweight="bold")
        ax2.text(xd[i] + w2 / 2, full_q[i] / 2, f"{full_q[i]}", ha="center", va="center", fontsize=7.5, color="white", fontweight="bold")
        ax2.text(xd[i] + w2 / 2, full_q[i] + halved[i] / 2, f"{halved[i]}", ha="center", va="center", fontsize=7.5, fontweight="bold")
    ax2.set_xticks(xd)
    ax2.set_xticklabels([r"$q=3$ ($s_{\mathrm{top}}=160$)", r"$q=5$ ($s_{\mathrm{top}}=936$)"], fontsize=8.2)
    ax2.set_ylabel("Top-Shelf Factor Multiplicity", fontsize=8.5)
    ax2.set_ylim(0, 76)
    ax2.legend(fontsize=7.1, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig2_dual_q4q_torsion_split.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 3: Asymmetric Duals Q(5,2) vs H(3,4) and Grassmann G_2(4,2)
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.9))
    pkeys = ["Q(5,2)", "G_2(4,2)", "H(3,4)"]
    xp = np.arange(len(pkeys))

    ax = axes[0]
    ax.set_title(r"(a) Unit Count vs. Non-Unit Torsion Allocation", fontsize=8.8, fontweight="bold")
    p_units = np.array([parse_snf_counts(polar[k]["snf_L"]).get(1, 0) for k in pkeys])
    p_nonunit = np.array([polar[k]["N"] - parse_snf_counts(polar[k]["snf_L"]).get(1, 0) - 1 for k in pkeys])
    p_zero = np.array([1, 1, 1])
    d_units = np.array([parse_snf_counts(polar[k]["snf_D"]).get(1, 0) for k in pkeys])
    d_nonunit = np.array([polar[k]["N"] - parse_snf_counts(polar[k]["snf_D"]).get(1, 0) for k in pkeys])
    w3 = 0.34
    ax.bar(xp - w3 / 2, p_units, width=w3, color="#455A64", label=r"$L$ units ($1^u$)")
    ax.bar(xp - w3 / 2, p_nonunit, bottom=p_units, width=w3, color="#2C5AA0", label=r"$L$ finite non-unit ($>1$)")
    ax.bar(xp - w3 / 2, p_zero, bottom=p_units + p_nonunit, width=w3, color="#9E9E9E", label=r"$L$ corank ($0^1$)")
    ax.bar(xp + w3 / 2, d_units, width=w3, color="#2E7D32", label=r"$D$ units ($1^{u_D}$)")
    ax.bar(xp + w3 / 2, d_nonunit, bottom=d_units, width=w3, color="#C55A11", label=r"$D$ torsion ($>1$)")
    for i, k in enumerate(pkeys):
        ax.text(xp[i] - w3 / 2, polar[k]["N"] + 0.9, f"L({polar[k]['N']})", ha="center", fontsize=7.1)
        ax.text(xp[i] + w3 / 2, polar[k]["N"] + 0.9, f"D({polar[k]['N']})", ha="center", fontsize=7.1)
    ax.set_xticks(xp)
    ax.set_xticklabels([r"$Q(5,2)$ ($N=27$)", r"$G_2(4,2)$ ($N=35$)", r"$H(3,4)$ ($N=45$)"], fontsize=8.0)
    ax.set_ylabel("Invariant-Factor Count", fontsize=8.5)
    ax.set_ylim(0, 53)
    ax.legend(fontsize=7.0, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Top Finite Factors Across $L$, $Q$, and $D$ ($Q(5,2), G_2(4,2), H(3,4)$)", fontsize=8.4, fontweight="bold")
    p_tL = [max(v for v in parse_snf_counts(polar[k]["snf_L"]) if v > 0) for k in pkeys]
    p_tQ = [max(v for v in parse_snf_counts(polar[k]["snf_Q"]) if v > 0) for k in pkeys]
    p_tD = [max(v for v in parse_snf_counts(polar[k]["snf_D"]) if v > 0) for k in pkeys]
    w4 = 0.25
    ax2.bar(xp - w4, p_tL, width=w4, color="#2C5AA0", log=True, label=r"$s_{\mathrm{top}}(L)$")
    ax2.bar(xp, p_tQ, width=w4, color="#8E24AA", log=True, label=r"$s_{\mathrm{top}}(Q)$")
    ax2.bar(xp + w4, p_tD, width=w4, color="#C55A11", log=True, label=r"$s_{\mathrm{top}}(D)$")
    for i in range(len(pkeys)):
        ax2.text(xp[i] - w4, p_tL[i] * 1.15, str(p_tL[i]), ha="center", fontsize=7.0)
        ax2.text(xp[i], p_tQ[i] * 1.15, str(p_tQ[i]), ha="center", fontsize=7.0)
        ax2.text(xp[i] + w4, p_tD[i] * 1.15, str(p_tD[i]), ha="center", fontsize=7.0)
    ax2.set_xticks(xp)
    ax2.set_xticklabels([r"$Q(5,2)$", r"$G_2(4,2)$", r"$H(3,4)$"], fontsize=8.2)
    ax2.set_ylabel(r"Top Invariant Factor $s_{\mathrm{top}}$ (log scale)", fontsize=8.5)
    ax2.set_ylim(50, 4500)
    ax2.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax2.grid(axis="y", which="both", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig3_polar_duals_grassmann.pdf", bbox_inches="tight")
    plt.close(fig)
    print("F140_FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
