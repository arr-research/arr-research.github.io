# SPDX-License-Identifier: MIT
"""Generate three vector PDF figures for F139 directly from data/f139_verification_results.json."""
from __future__ import annotations

import json
import pathlib
from typing import Dict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_JSON = ROOT / "data" / "f139_verification_results.json"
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
    rook = data["rook_summary"]
    box = data["box_summary"]
    hamming = data["hamming_summary"]

    # Figure 1: Rook's Graph K_m square K_n Laplacian Decomposition & D vs Q Contrast
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.9))
    rkeys = ["2x2", "2x3", "3x4", "3x6", "4x4", "4x6", "5x7"]
    xr = np.arange(len(rkeys))

    ax = axes[0]
    ax.set_title(r"(a) Exact Multiplicities in $\operatorname{SNF}(L(\mathrm{Rook}(m,n)))$", fontsize=8.8, fontweight="bold")
    c_unit = []
    c_bulk = []
    c_mid = []
    c_zero = []
    for k in rkeys:
        m = rook[k]["m"]
        n = rook[k]["n"]
        counts = parse_snf_counts(rook[k]["snf_L"])
        u = counts.get(1, 0)
        b = counts.get(m + n, 0)
        z = counts.get(0, 0)
        mid = rook[k]["N"] - u - b - z
        c_unit.append(u)
        c_bulk.append(b)
        c_mid.append(mid)
        c_zero.append(z)
    c_unit_a = np.array(c_unit)
    c_bulk_a = np.array(c_bulk)
    c_mid_a = np.array(c_mid)
    c_zero_a = np.array(c_zero)
    ax.bar(xr, c_unit_a, width=0.55, color="#455A64", label=r"$1^{m+n-2}$ (unit pivots)")
    ax.bar(xr, c_bulk_a, bottom=c_unit_a, width=0.55, color="#2C5AA0", label=r"$(m+n)$-bulk")
    ax.bar(xr, c_mid_a, bottom=c_unit_a + c_bulk_a, width=0.55, color="#C55A11", label=r"$\{g,n,\ell\}(m+n)$ bridge")
    ax.bar(xr, c_zero_a, bottom=c_unit_a + c_bulk_a + c_mid_a, width=0.55, color="#9E9E9E", label=r"$0^1$ corank")
    ax.set_xticks(xr)
    ax.set_xticklabels([k.replace("x", r"$\times$") for k in rkeys], fontsize=8.0)
    ax.set_ylabel("Invariant-Factor Multiplicity", fontsize=8.5)
    for i, k in enumerate(rkeys):
        ax.text(xr[i], rook[k]["N"] + 0.7, str(rook[k]["N"]), ha="center", fontsize=7.6, fontweight="bold")
    ax.set_ylim(0, 41)
    ax.legend(fontsize=7.2, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Distance Collapse $\operatorname{rank}(D)$ vs Full-Rank $Q$", fontsize=8.8, fontweight="bold")
    top_D = [max(v for v in parse_snf_counts(rook[k]["snf_D"]) if v > 0) for k in rkeys]
    top_Q = [max(v for v in parse_snf_counts(rook[k]["snf_Q"]) if v > 0) for k in rkeys]
    null_D = [parse_snf_counts(rook[k]["snf_D"]).get(0, 0) for k in rkeys]
    ax2.semilogy(xr, top_Q, "o-", color="#8E24AA", lw=1.9, ms=5.5, label=r"$s_{\mathrm{top}}(Q)$ ($\det Q > 0$ for $N>4$)")
    ax2.semilogy(xr, top_D, "s--", color="#2E7D32", lw=1.9, ms=5.5, label=r"$s_{\mathrm{top}}(D) = 2mn-m-n$")
    for i in range(len(rkeys)):
        ax2.annotate(f"null={null_D[i]}", (xr[i], top_D[i]), textcoords="offset points", xytext=(0, -12),
                     ha="center", fontsize=6.9, color="#1B5E20")
    ax2.set_xticks(xr)
    ax2.set_xticklabels([k.replace("x", r"$\times$") for k in rkeys], fontsize=8.0)
    ax2.set_ylabel("Top Finite Invariant Factor (log scale)", fontsize=8.5)
    ax2.set_ylim(2, 22000)
    ax2.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax2.grid(True, which="both", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig1_rook_spectral_phase.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 2: Multi-Dimensional Box Distance Tensor Collapse & p-adic GCD Bridge
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.9))
    bkeys = [
        "2x3x4",
        "2x4x6",
        "3x3x6",
        "2x4x4x4",
        "3x9x9x9",
        "2x6x10x15",
        "6x10x15x21",
        "6x12x18x30x36",
    ]
    blabels = [
        "2x3x4",
        "2x4x6",
        "3x3x6",
        "2x4x4x4",
        "3x9x9x9",
        "2x6x10\nx15",
        "6x10x15\nx21",
        "6x12x18\nx30x36",
    ]
    xb = np.arange(len(bkeys))

    ax = axes[0]
    ax.set_title(r"(a) Vertex Dimension $N$ vs Arrowhead Rank $1+\sum(n_i-1)$", fontsize=8.8, fontweight="bold")
    ns = [box[k]["N"] for k in bkeys]
    rks = [box[k]["rank"] for k in bkeys]
    w = 0.36
    ax.bar(xb - w / 2, ns, width=w, color="#C55A11", log=True, label=r"Ambient vertices $N = \prod n_i$")
    ax.bar(xb + w / 2, rks, width=w, color="#1565C0", log=True, label=r"Exact $\operatorname{rank}(D) = 1+\sum(n_i-1)$")
    for i, rk in enumerate(rks):
        ax.text(xb[i] + w / 2, rk * 1.18, str(rk), ha="center", fontsize=6.9, fontweight="bold", color="#0D47A1")
    ax.set_xticks(xb)
    ax.set_xticklabels(blabels, fontsize=7.0)
    ax.set_ylabel("Matrix Dimension / Rank (log scale)", fontsize=8.5)
    ax.set_ylim(2, 6e6)
    ax.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax.grid(axis="y", which="both", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Sorted GCD Bridge $G_j$ vs Top Factor $s_{\mathrm{top}}(D)$", fontsize=8.8, fontweight="bold")
    g_prod = []
    s_top_box = []
    for k in bkeys:
        gs = box[k]["gs"]
        gp = 1
        for g in gs:
            gp *= g
        g_prod.append(gp)
        s_top_box.append(box[k]["phi"] // gp)
    ax2.semilogy(xb, s_top_box, "o-", color="#2C5AA0", lw=1.9, ms=5.5, label=r"Top factor $\Phi / \prod G_j$")
    ax2.semilogy(xb, g_prod, "D--", color="#D84315", lw=1.8, ms=5.0, label=r"Bridge product $\prod_{j=1}^{d-2} G_j$")
    for i, k in enumerate(bkeys):
        gs_txt = ",".join(str(v) for v in box[k]["gs"])
        y_off = 10 if i == 6 else (8 if i != 7 else -12)
        ax2.annotate(f"({gs_txt})", (xb[i], g_prod[i]), textcoords="offset points", xytext=(-6 if i == 6 else 0, y_off),
                     ha="center", fontsize=6.7, color="#BF360C")
    ax2.set_xticks(xb)
    ax2.set_xticklabels(blabels, fontsize=7.0)
    ax2.set_ylabel("Invariant-Factor Magnitude (log scale)", fontsize=8.5)
    ax2.set_ylim(0.6, 120000)
    ax2.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax2.grid(True, which="both", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig2_box_distance_collapse.pdf", bbox_inches="tight")
    plt.close(fig)

    # Figure 3: Uniform Hamming Graph H(d,q) Specialization & Scaling Law
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.9))
    hkeys = ["H(2,2)", "H(3,2)", "H(4,2)", "H(5,2)", "H(2,3)", "H(3,3)", "H(4,3)", "H(3,4)", "H(3,5)"]
    xh = np.arange(len(hkeys))

    ax = axes[0]
    ax.set_title(r"(a) Hamming $D(H(d,q))$ Core Splits ($1$, $q^{d-2}$, $dq(q-1)$, $0$)", fontsize=8.8, fontweight="bold")
    c_h1 = []
    c_hq = []
    c_htop = []
    for k in hkeys:
        q = hamming[k]["q"]
        counts = parse_snf_counts(hamming[k]["snf_D"])
        if hamming[k]["d"] == 2:
            # For d=2 there is no q^{d-2} middle slot; split units vs single top factor
            c_h1.append(counts.get(1, 0))
            c_hq.append(0)
            c_htop.append(1)
        else:
            c_h1.append(counts.get(1, 0))
            c_hq.append(counts.get(q, 0))
            c_htop.append(1)
    c_h1_a = np.array(c_h1)
    c_hq_a = np.array(c_hq)
    c_htop_a = np.array(c_htop)
    ax.bar(xh, c_h1_a, width=0.58, color="#455A64", label=r"Units $1^{d(q-2)+2}$")
    ax.bar(xh, c_hq_a, bottom=c_h1_a, width=0.58, color="#C55A11", label=r"Middle block $q^{d-2}$ ($d\geq 3$)")
    ax.bar(xh, c_htop_a, bottom=c_h1_a + c_hq_a, width=0.58, color="#2E7D32", label=r"Top factor $dq(q-1)$")
    for i, k in enumerate(hkeys):
        ax.text(xh[i], hamming[k]["rank_D"] + 0.25, f"r={hamming[k]['rank_D']}", ha="center", fontsize=6.9, fontweight="bold")
    ax.set_xticks(xh)
    ax.set_xticklabels(hkeys, fontsize=7.4, rotation=22)
    ax.set_ylabel(r"Exact Distance Rank $d(q-1)+1$", fontsize=8.5)
    ax.set_ylim(0, 15.5)
    ax.legend(fontsize=7.2, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Top Distance Factor $s_{\mathrm{top}}(H(d,q)) = dq(q-1)$", fontsize=8.8, fontweight="bold")
    palette = {2: ("#2C5AA0", "o"), 3: ("#C55A11", "s"), 4: ("#2E7D32", "^"), 5: ("#8E24AA", "D")}
    for q in [2, 3, 4, 5]:
        pts = sorted((hamming[k]["d"], max(v for v in parse_snf_counts(hamming[k]["snf_D"]) if v > 0))
                     for k in hamming if hamming[k]["q"] == q)
        ds = [p[0] for p in pts]
        vals = [p[1] for p in pts]
        d_grid = np.linspace(2, max(ds) + 0.2, 50)
        col, mk = palette[q]
        ax2.plot(d_grid, d_grid * q * (q - 1), "-", color=col, alpha=0.45, lw=1.4)
        ax2.plot(ds, vals, mk, color=col, ms=6.2, label=f"q={q}: dq(q-1)")
    ax2.set_xticks([2, 3, 4, 5])
    ax2.set_xlabel(r"Hamming Dimension $d$", fontsize=8.5)
    ax2.set_ylabel(r"Top Finite Factor $s_{\mathrm{top}}(D(H(d,q)))$", fontsize=8.5)
    ax2.set_ylim(0, 68)
    ax2.legend(fontsize=7.5, loc="upper left", frameon=True)
    ax2.grid(True, ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig3_hamming_cartesian_scaling.pdf", bbox_inches="tight")
    plt.close(fig)
    print("F139_FIGURES_GENERATED_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
