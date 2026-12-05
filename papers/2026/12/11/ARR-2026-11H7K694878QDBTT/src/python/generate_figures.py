# SPDX-License-Identifier: MIT
"""Generate three vector PDF figures for F141 directly from data/f141_verification_results.json."""
from __future__ import annotations

import json
import pathlib
from typing import Dict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_JSON = ROOT / "data" / "f141_verification_results.json"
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
    bs = data["bs_summary"]
    sn = data["sn_summary"]
    alt = data["alt_summary"]

    # Figure 1: Permutohedron BS_n Exponential Rank Collapse D(BS_n) = (1^2, 2^{m-2}, 2m, 0^{n!-m-1})
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.9))
    bkeys = ["BS_3", "BS_4", "BS_5", "BS_6"]
    xb = np.arange(len(bkeys))
    w = 0.36

    ax = axes[0]
    ax.set_title(r"(a) Factorial Vertices $N = n!$ vs. Collapsed Rank $\binom{n}{2}+1$", fontsize=8.7, fontweight="bold")
    ns = [bs[k]["N"] for k in bkeys]
    rks = [bs[k]["rank_D"] for k in bkeys]
    ax.bar(xb - w / 2, ns, width=w, color="#C55A11", log=True, label=r"Permutations $N = n!$")
    ax.bar(xb + w / 2, rks, width=w, color="#1565C0", log=True, label=r"Exact $\operatorname{rank}(D(BS_n)) = \binom{n}{2}+1$")
    for i in range(len(bkeys)):
        ax.text(xb[i] - w / 2, ns[i] * 1.18, str(ns[i]), ha="center", fontsize=7.2, fontweight="bold")
        ax.text(xb[i] + w / 2, rks[i] * 1.18, str(rks[i]), ha="center", fontsize=7.2, fontweight="bold", color="#0D47A1")
    ax.set_xticks(xb)
    ax.set_xticklabels([r"$BS_3$", r"$BS_4$", r"$BS_5$", r"$BS_6$"], fontsize=8.2)
    ax.set_ylabel("Dimension / Rank (log scale)", fontsize=8.5)
    ax.set_ylim(2, 2200)
    ax.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax.grid(axis="y", which="both", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Kendall-Tau Invariant Factors ($2^{m-2}$ and $n(n-1)$)", fontsize=8.7, fontweight="bold")
    m_2s = [bs[k]["m"] - 2 for k in bkeys]
    tops = [max(v for v in parse_snf_counts(bs[k]["snf_D"]) if v > 0) for k in bkeys]
    ax2_r = ax2.twinx()
    l1 = ax2.bar(xb - w / 2, m_2s, width=w, color="#2E7D32", label=r"Mult. of $2$: $\binom{n}{2}-2$")
    l2 = ax2_r.plot(xb + w / 2, tops, "o-", color="#8E24AA", lw=1.9, ms=6.2, label=r"Top factor $n(n-1)$")
    for i in range(len(bkeys)):
        if m_2s[i] >= 3:
            ax2.text(xb[i] - w / 2, m_2s[i] * 0.5, str(m_2s[i]), ha="center", va="center", fontsize=7.6, fontweight="bold", color="white")
        else:
            ax2.text(xb[i] - w / 2, 0.35, str(m_2s[i]), ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#1B5E20")
        ax2_r.annotate(str(tops[i]), (xb[i] + w / 2, tops[i]), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=7.3, fontweight="bold", color="#6A1B9A")
    ax2.set_xticks(xb)
    ax2.set_xticklabels([r"$BS_3$", r"$BS_4$", r"$BS_5$", r"$BS_6$"], fontsize=8.2)
    ax2.set_ylabel(r"Multiplicity of $2$ ($\binom{n}{2}-2$)", fontsize=8.4)
    ax2_r.set_ylabel(r"Top Finite Factor $n(n-1)$", fontsize=8.4)
    ax2.set_ylim(0, 17.5)
    ax2_r.set_ylim(0, 36)
    lines = [l1] + l2
    labels = [l.get_label() for l in lines]
    ax2.legend(lines, labels, fontsize=7.2, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig1_permutohedron_rank_collapse.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 2: S_n Bipartite Cayley Comparison (ST_n, BS_n, TR_n on n=3,4,5)
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.9))
    skeys = [
        ("ST_3", r"$ST_3$"), ("BS_3", r"$BS_3$"), ("TR_3", r"$TR_3$"),
        ("ST_4", r"$ST_4$"), ("BS_4", r"$BS_4$"), ("TR_4", r"$TR_4$"),
        ("ST_5", r"$ST_5$"), ("BS_5", r"$BS_5$"), ("TR_5", r"$TR_5$"),
    ]
    xs = np.arange(len(skeys))

    ax = axes[0]
    ax.set_title(r"(a) Bipartite Laplacian Units ($1^u$) vs. Distance Nullity", fontsize=8.6, fontweight="bold")
    l_units = []
    d_null = []
    for key, _ in skeys:
        src = bs[key] if key.startswith("BS_") else sn[key]
        l_units.append(parse_snf_counts(src["snf_L"]).get(1, 0))
        d_null.append(parse_snf_counts(src["snf_D"]).get(0, 0))
    ax.bar(xs - w / 2, l_units, width=w, color="#2C5AA0", label=r"Laplacian units $s_i(L)=1$ ($L \cong_\mathbb{Z} Q$)")
    ax.bar(xs + w / 2, d_null, width=w, color="#C55A11", label=r"Distance nullity $\operatorname{null}(D)$")
    for i in range(len(skeys)):
        ax.text(xs[i] - w / 2, l_units[i] + 1.8, str(l_units[i]), ha="center", fontsize=6.8)
        ax.text(xs[i] + w / 2, d_null[i] + 1.8, str(d_null[i]), ha="center", fontsize=6.8)
    ax.set_xticks(xs)
    ax.set_xticklabels([lbl for _, lbl in skeys], fontsize=7.6)
    ax.set_ylabel("Invariant Count", fontsize=8.5)
    ax.set_ylim(0, 125)
    ax.legend(fontsize=7.1, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Top Laplacian Factor $s_{\mathrm{top}}(L)$ Across Generators", fontsize=8.6, fontweight="bold")
    tL = []
    for key, _ in skeys:
        src = bs[key] if key.startswith("BS_") else sn[key]
        tL.append(max(v for v in parse_snf_counts(src["snf_L"]) if v > 0))
    ax2.bar(xs, tL, width=0.52, log=True, color=["#2C5AA0", "#2E7D32", "#C55A11", "#2C5AA0", "#2E7D32", "#C55A11", "#2C5AA0", "#2E7D32", "#C55A11"])
    for i, val in enumerate(tL):
        txt = f"{val // 10**10}.{(val // 10**8) % 100:02d}e10" if val >= 10**10 else (f"{val // 10**9}e9" if val >= 10**9 else f"{val:,}")
        ax2.text(xs[i], val * 1.25, txt, ha="center", fontsize=6.6, fontweight="bold")
    from matplotlib.patches import Patch
    fam_handles = [
        Patch(facecolor="#2C5AA0", label=r"$ST_n$"),
        Patch(facecolor="#2E7D32", label=r"$BS_n$"),
        Patch(facecolor="#C55A11", label=r"$TR_n$"),
    ]
    ax2.legend(handles=fam_handles, fontsize=7.2, loc="upper left", frameon=True)
    ax2.set_xticks(xs)
    ax2.set_xticklabels([lbl for _, lbl in skeys], fontsize=7.6)
    ax2.set_ylabel(r"Top Laplacian Invariant $s_{\mathrm{top}}(L)$ (log scale)", fontsize=8.4)
    ax2.set_ylim(2, 2e11)
    ax2.grid(axis="y", which="both", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig2_sn_bipartite_triples.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 3: Non-Bipartite Alternating 3-Cycle Cayley Alt(4) vs Alt(5)
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.9))
    akeys = ["Alt(4)", "Alt(5)"]
    xa = np.arange(len(akeys))

    ax = axes[0]
    ax.set_title(r"(a) Alternating Cayley Non-Bipartite Rank ($L$ vs. $Q$ vs. $D$)", fontsize=8.5, fontweight="bold")
    rkA = [alt[k]["N"] - parse_snf_counts(alt[k]["snf_A"]).get(0, 0) for k in akeys]
    rkL = [alt[k]["N"] - parse_snf_counts(alt[k]["snf_L"]).get(0, 0) for k in akeys]
    rkQ = [alt[k]["N"] - parse_snf_counts(alt[k]["snf_Q"]).get(0, 0) for k in akeys]
    rkD = [alt[k]["N"] - parse_snf_counts(alt[k]["snf_D"]).get(0, 0) for k in akeys]
    w4 = 0.19
    ax.bar(xa - 1.5 * w4, rkA, width=w4, color="#455A64", label=r"$\operatorname{rank}(A)$")
    ax.bar(xa - 0.5 * w4, rkL, width=w4, color="#2C5AA0", label=r"$\operatorname{rank}(L) = N-1$")
    ax.bar(xa + 0.5 * w4, rkQ, width=w4, color="#8E24AA", label=r"$\operatorname{rank}(Q) = N$ ($\det Q > 0$)")
    ax.bar(xa + 1.5 * w4, rkD, width=w4, color="#C55A11", label=r"$\operatorname{rank}(D)$ ($56/60$ at $A_5$)")
    for i in range(len(akeys)):
        for dx, val in zip((-1.5 * w4, -0.5 * w4, 0.5 * w4, 1.5 * w4), (rkA[i], rkL[i], rkQ[i], rkD[i])):
            ax.text(xa[i] + dx, val + 1.0, str(val), ha="center", fontsize=7.0, fontweight="bold")
    ax.set_xticks(xa)
    ax.set_xticklabels([r"$\mathrm{Alt}(4)$ ($N=12, k=4$)", r"$\mathrm{Alt}(5)$ ($N=60, k=6$)"], fontsize=8.0)
    ax.set_ylabel("Matrix Rank", fontsize=8.5)
    ax.set_ylim(0, 72)
    ax.legend(fontsize=7.0, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Top Finite Factor Split: $s_{\mathrm{top}}(L)$ vs. $s_{\mathrm{top}}(Q)$ vs. $s_{\mathrm{top}}(D)$", fontsize=8.3, fontweight="bold")
    tAL = [max(v for v in parse_snf_counts(alt[k]["snf_L"]) if v > 0) for k in akeys]
    tAQ = [max(v for v in parse_snf_counts(alt[k]["snf_Q"]) if v > 0) for k in akeys]
    tAD = [max(v for v in parse_snf_counts(alt[k]["snf_D"]) if v > 0) for k in akeys]
    w3 = 0.24
    ax2.bar(xa - w3, tAL, width=w3, log=True, color="#2C5AA0", label=r"$s_{\mathrm{top}}(L)$")
    ax2.bar(xa, tAQ, width=w3, log=True, color="#8E24AA", label=r"$s_{\mathrm{top}}(Q)$")
    ax2.bar(xa + w3, tAD, width=w3, log=True, color="#C55A11", label=r"$s_{\mathrm{top}}(D)$")
    for i in range(len(akeys)):
        ax2.text(xa[i] - w3, tAL[i] * 1.25, f"{tAL[i]:,}", ha="center", fontsize=7.0)
        ax2.text(xa[i], tAQ[i] * 1.25, f"{tAQ[i]:,}", ha="center", fontsize=7.0)
        ax2.text(xa[i] + w3, tAD[i] * 1.25, f"{tAD[i]:,}", ha="center", fontsize=7.0)
    ax2.set_xticks(xa)
    ax2.set_xticklabels([r"$\mathrm{Alt}(4)$", r"$\mathrm{Alt}(5)$"], fontsize=8.2)
    ax2.set_ylabel("Top Invariant Factor (log scale)", fontsize=8.5)
    ax2.set_ylim(20, 4e6)
    ax2.legend(fontsize=7.2, loc="upper left", frameon=True)
    ax2.grid(axis="y", which="both", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig3_alt_nonbipartite_split.pdf", bbox_inches="tight")
    plt.close(fig)
    print("F141_FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
