#!/usr/bin/env python3
"""Generate 3 vector PDF figures for F130."""
from __future__ import annotations

import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
FIG_DIR = ROOT.joinpath("figures")
DATA_JSON = ROOT.joinpath("data", "f130_exact_verification.json")


def fig1_signed_parity_and_f2_corank() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ax = axes[0]
    ax.set_title(r"(a) Universal 4-Regime Signed Unicyclic Law ($k=3..8$)", fontsize=9.6, fontweight="bold")
    ks = [3, 4, 5, 6, 7, 8]
    bal_top = ks
    unbal_top = [4 if k % 2 == 1 else 2 for k in ks]
    x = np.arange(len(ks))
    w = 0.34
    ax.bar(x - w/2, bal_top, width=w, color="#2C5AA0", label=r"Balanced ($\varepsilon=+1$): $(1^{n-2}, k, 0)$")
    ax.bar(x + w/2, unbal_top, width=w, color="#C55A11", label=r"Frustrated ($\varepsilon=-1$): $4$ (odd) / $2,2$ (even)")
    ax.set_xticks(x)
    ax.set_xticklabels([f"$C_{k}$" for k in ks])
    ax.set_ylabel("Largest Finite Invariant Factor", fontsize=8.8)
    for i in range(len(ks)):
        ax.text(x[i] - w/2, bal_top[i] + 0.15, str(bal_top[i]), ha="center", fontsize=8)
        ax.text(x[i] + w/2, unbal_top[i] + 0.15, "4" if ks[i] % 2 == 1 else "2,2", ha="center", fontsize=8)
    ax.legend(fontsize=7.4, loc="upper left", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) $\mathbf{F}_2$-Corank Signature Invariance ($n - \mathrm{rank}_{\mathbf{F}_2} L$)", fontsize=9.2, fontweight="bold")
    import sys
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import verify_f130_signed_incidence_frustrated_snf as vmod
    base_specs = [
        (r"$K_1+K_4$", 5, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]),
        (r"$C_4+C_5$", 9, [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,8),(8,4)]),
        (r"$K_{3,3}$", 6, [(i, 3 + j) for i in range(3) for j in range(3)]),
        (r"$K_5$", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
        ("Petersen", 10, [(i,(i+1)%5) for i in range(5)] + [(5+i,5+(i+2)%5) for i in range(5)] + [(i,5+i) for i in range(5)]),
    ]
    graphs = [lbl for lbl, _, _ in base_specs]
    f2_c = []
    snf_even = []
    for _, gn, ged in base_specs:
        _, L_pos = vmod.signed_incidence_and_laplacian(gn, [(u, w, 1) for u, w in ged])
        _, L_sig = vmod.signed_incidence_and_laplacian(gn, [(u, w, -1) for u, w in ged])
        f2_c.append(gn - vmod.gf2_rank(L_pos))
        snf_even.append(sum(1 for x in vmod.snf_diag(L_sig) if x % 2 == 0))
    xg = np.arange(len(graphs))
    ax2.plot(xg, f2_c, "k--o", lw=1.6, label=r"$n - \mathrm{rank}_{\mathbf{F}_2}(L(G))$ (base graph)")
    ax2.bar(xg, snf_even, width=0.45, color="#2E7D32", alpha=0.8, label=r"Even-factor count in $\mathrm{SNF}(L(G,\sigma))$")
    ax2.set_xticks(xg)
    ax2.set_xticklabels(graphs)
    ax2.set_ylim(0, 6.2)
    for i, val in enumerate(snf_even):
        ax2.text(xg[i], val + 0.15, str(val), ha="center", fontsize=8.2, fontweight="bold")
    ax2.set_ylabel("Count (Including Zero Factors)", fontsize=8.8)
    ax2.legend(fontsize=7.4, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_signed_parity_and_f2_corank.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig2_mixed_signed_flower() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ax = axes[0]
    ax.set_title(r"(a) Mixed-Sign Arbitrary-Parity Flower Collapse $U L(W \ast F,\sigma) V$", fontsize=9.4, fontweight="bold")
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)

    boxes = [
        (0.6, 2.7, 2.5, 1.7, r"$I_{n-b-1}$" + "\n" + "Leaves + Non-Hub\nCycle Pivots", "#DCE8F7", "#2C5AA0"),
        (3.6, 2.7, 2.5, 1.7, r"$\mathrm{diag}(\ell_i^+)$" + "\n" + r"Balanced $\varepsilon_i=+1$" + "\nDecoupled Petals", "#E2F0D9", "#2E7D32"),
        (6.6, 2.7, 2.8, 1.7, r"$M_{\mathrm{arrow}}(\ell_j^-)$" + "\n" + r"Frustrated $\varepsilon_j=-1$" + "\n(Even OR Odd!)", "#FBE5D6", "#C55A11"),
    ]
    for x0, y0, w, h, lbl, fc, ec in boxes:
        ax.add_patch(patches.FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.1", fc=fc, ec=ec, lw=1.6))
        ax.text(x0 + w/2, y0 + h/2, lbl, ha="center", va="center", fontsize=8.0, fontweight="bold")

    ax.text(5.0, 1.25,
            r"$M_{\mathrm{arrow}}(\ell_1^-,\dots,\ell_{b_-}^-) = \mathrm{Arrow}(0;\; 2,\; -\ell_1^-,\dots,-\ell_{b_-}^-)$," + "\n" +
            r"$|\det L(W \ast F, \sigma)| = 4 (\prod \ell_i^+) \sum_{j=1}^{b_-} \prod_{r \neq j} \ell_r^-$",
            ha="center", va="center", fontsize=8.3,
            bbox=dict(boxstyle="round,pad=0.35", fc="#F7F7F7", ec="#888888", lw=0.9))

    ax2 = axes[1]
    ax2.set_title("(b) Exact Determinant Comparison Across Mixed-Sign Flowers", fontsize=9.6, fontweight="bold")
    labels = [r"$C_4^-,C_4^-$", r"$C_4^-,C_6^-$", r"$C_3^-,C_4^-,C_5^-$", r"$C_5^+,C_4^-,C_6^-$", r"$C_4^-,C_6^-,C_8^-$"]
    dets = [32, 40, 188, 200, 416]
    xl = np.arange(len(labels))
    ax2.bar(xl, dets, width=0.52, color=["#2C5AA0", "#2C5AA0", "#2E7D32", "#EF6C00", "#B71C1C"])
    ax2.set_xticks(xl)
    ax2.set_xticklabels(labels, fontsize=8.0)
    ax2.set_ylabel(r"Exact $\det L(W, \sigma)$", fontsize=8.8)
    for i, v in enumerate(dets):
        ax2.text(xl[i], v + 8, str(v), ha="center", fontsize=8.2)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_mixed_signed_flower.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig3_signed_bridges() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ax = axes[0]
    ax.set_title(r"(a) Frustrated Bridge Linear Growth $\det = 4(a+b+4d)$", fontsize=9.6, fontweight="bold")
    ds = [0, 1, 2]
    top_oo = [4*(3+5+4*d) for d in ds]       # C3- - Pd - C5-
    top_oe = [2*(3+4+4*d) for d in ds]       # C3- - Pd - C4- -> (2, 2(a+b+4d))
    top_ee = [(4+6+4*d) for d in ds]         # C4- - Pd - C6- -> (2, 2, a+b+4d)
    top_bf = [4 for d in ds]                 # balanced C4+ - Pd - C6- -> constant 4!
    ax.plot(ds, top_oo, "o-", lw=2.0, color="#B71C1C", label=r"Odd-Odd $(3^-, 5^-)$ top factor $4(a+b+4d)$")
    ax.plot(ds, top_oe, "s-", lw=2.0, color="#EF6C00", label=r"Odd-Even $(3^-, 4^-)$ top factor $2(a+b+4d)$")
    ax.plot(ds, top_ee, "^-", lw=2.0, color="#2C5AA0", label=r"Even-Even $(4^-, 6^-)$ top factor $(a+b+4d)$")
    ax.plot(ds, top_bf, "d--", lw=1.8, color="#2E7D32", label=r"Bal.-Frust. $(4^+, 6^-)$ top $= a = 4$ (flat!)")
    ax.set_xticks(ds)
    ax.set_xticklabels([f"$d={d}$" for d in ds])
    ax.set_ylabel("Largest Invariant Factor", fontsize=8.8)
    ax.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax.grid(ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title("(b) Bicyclic 3-Way Torsion Parity Partition", fontsize=9.6, fontweight="bold")
    cats = ["Odd-Odd\n(cyclic)", "Odd-Even\n" + r"$(2, 2s)$", "Even-Even\n" + r"$(2, 2, s)$"]
    vals_top = [64, 30, 18]
    vals_two = [1, 2, 4]
    xc = np.arange(len(cats))
    w = 0.34
    ax2.bar(xc - w/2, vals_top, width=w, color="#2C5AA0", label=r"Largest factor $d_n$ at $d=2$")
    ax2.bar(xc + w/2, vals_two, width=w, color="#C55A11", label=r"$2$-torsion factor product $\det / d_n$")
    ax2.set_xticks(xc)
    ax2.set_xticklabels(cats)
    ax2.set_ylabel("Invariant Factor / Quotient", fontsize=8.8)
    for i in range(len(cats)):
        ax2.text(xc[i] - w/2, vals_top[i] + 1.2, str(vals_top[i]), ha="center", fontsize=8.2)
        ax2.text(xc[i] + w/2, vals_two[i] + 1.2, str(vals_two[i]), ha="center", fontsize=8.2)
    ax2.legend(fontsize=7.5, loc="upper right", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_signed_bridges.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    _ = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    fig1_signed_parity_and_f2_corank()
    fig2_mixed_signed_flower()
    fig3_signed_bridges()
    print("F130 figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
