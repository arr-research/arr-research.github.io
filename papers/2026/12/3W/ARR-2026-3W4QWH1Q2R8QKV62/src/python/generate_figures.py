#!/usr/bin/env python3
"""Generate 3 vector PDF figures for Frontier F107 (ARR-2026-3W4QWH1Q2R8QKV62)."""

from __future__ import annotations

import math
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np


def setup_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.0,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def fig1_twin_contraction_architecture(out_dir: Path) -> None:
    """Figure 1: Exact GL_N(Z) multi-module twin contraction schematic + compression ratio."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)

    # Panel A: Block lower-triangular similarity schematic
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title("(a) Exact $\\mathrm{GL}_N(\\mathbb{Z})$ Twin-Module Similarity", pad=8, fontweight="bold")

    # Left: Full coupled Laplacian L(G)
    rect_l = patches.Rectangle((0.3, 1.5), 3.1, 7.2, facecolor="#e2e8f0", edgecolor="#1e293b", lw=1.2)
    ax1.add_patch(rect_l)
    ax1.text(1.85, 5.4, "$L(G)$\n$N \\times N$\n(dense modules\n$M_1,\\dots,M_k$)",
             ha="center", va="center", fontsize=8.5, color="#0f172a", fontweight="bold")
    ax1.text(1.85, 0.85, "$N = \\sum_{i=1}^k m_i$", ha="center", va="center", fontsize=8.8)

    # Arrow
    ax1.annotate("", xy=(5.0, 5.1), xytext=(3.65, 5.1),
                 arrowprops=dict(arrowstyle="->", lw=2.0, color="#b91c1c"))
    ax1.text(4.32, 6.0, "$P^{-1} L P$", ha="center", va="center", fontsize=9.0, color="#b91c1c", fontweight="bold")
    ax1.text(4.32, 4.25, "$P \\in \\mathrm{GL}_N(\\mathbb{Z})$", ha="center", va="center", fontsize=7.6, color="#475569")

    # Right: Decoupled diagonal + block lower-triangular core
    blocks = [
        (5.2, 6.4, 2.0, 2.3, "#15803d", "$\\bigoplus \\beta_i I_{m_i-2}$"),
        (7.2, 6.4, 2.5, 2.3, "#f8fafc", "$0$"),
        (5.2, 1.5, 2.0, 4.9, "#f8fafc", "$0$"),
        (7.2, 3.95, 1.25, 2.45, "#1d4ed8", "$L^{\\mathrm{wt}}$"),
        (8.45, 3.95, 1.25, 2.45, "#f8fafc", "$0$"),
        (7.2, 1.5, 1.25, 2.45, "#dbeafe", "$-A_\\varepsilon$"),
        (8.45, 1.5, 1.25, 2.45, "#d97706", "$D_{\\boldsymbol{\\beta}}$"),
    ]
    for x, y, w, h, col, lbl in blocks:
        r = patches.Rectangle((x, y), w, h, facecolor=col, edgecolor="#1e293b", lw=1.0, alpha=0.92)
        ax1.add_patch(r)
        tcol = "white" if col in ("#15803d", "#1d4ed8", "#d97706") else "#1e293b"
        ax1.text(x + w / 2, y + h / 2, lbl, ha="center", va="center", fontsize=7.8, color=tcol, fontweight="bold")
    ax1.text(7.45, 0.85, "Core size $(k + s) \\ll N$", ha="center", va="center", fontsize=8.5, color="#1e3a8a")

    # Panel B: Core compression ratio (N vs core size k+s vs quotient size k) across families
    labels = ["$K_5\\vee\\overline{K_7}$", "$K_4\\vee 3K_3$", "$K_2\\vee 3K_4$", "$P_3[4,3,5]$", "$C_4[3,2,4,3]$", "$K_{3,4,5}$"]
    N_vals = [12, 13, 14, 12, 12, 12]
    core_vals = [4, 8, 8, 6, 8, 6]
    quot_vals = [2, 4, 4, 3, 4, 3]
    x = np.arange(len(labels))
    w = 0.26
    ax2.bar(x - w, N_vals, width=w, color="#94a3b8", label="Full Laplacian $N$")
    ax2.bar(x, core_vals, width=w, color="#1d4ed8", label="Integral Core $k+s$")
    ax2.bar(x + w, quot_vals, width=w, color="#15803d", label="Prime-Local Quotient $k$")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, rotation=18, ha="right")
    ax2.set_ylabel("Matrix Dimension")
    ax2.set_ylim(0, 17.5)
    ax2.set_title("(b) Exact Dimension Compression by Theorem 2.1", pad=8, fontweight="bold")
    ax2.legend(loc="upper right", ncol=1, frameon=True, framealpha=0.92)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    fig.savefig(out_dir / "fig1_twin_contraction_architecture.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_split_and_windmill_snf(out_dir: Path) -> None:
    """Figure 2: Exact merged split-graph SNF tiers and Windmill 3x3 determinantal core."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel A: Split graphs K_a v E_b nonzero invariant-factor ladders
    split_cases = [
        ("$K_4\\vee\\overline{K_6}$ ($g=2$)", [1, 1, 2, 2, 4, 4, 20, 20, 40], "#1d4ed8", "-"),
        ("$K_6\\vee\\overline{K_4}$ ($g=2$)", [1, 1, 2, 2, 10, 10, 30, 30, 60], "#15803d", "--"),
        ("$K_5\\vee\\overline{K_7}$ ($g=1$)", [1, 1, 1, 1, 1, 5, 5, 60, 60, 60, 60], "#b45309", "-."),
        ("$K_4\\vee\\overline{K_4}$ ($g=4$)", [1, 1, 4, 4, 8, 8, 32], "#991b1b", ":"),
    ]
    for lbl, inv, col, ls in split_cases:
        xs = np.arange(1, len(inv) + 1) / float(len(inv))
        ax1.step(xs, [math.log10(v) for v in inv], where="mid", lw=2.1, color=col, linestyle=ls, label=lbl)
    ax1.set_xlabel("Normalized Nonzero Invariant-Factor Index $i / (a+b-1)$")
    ax1.set_ylabel("$\\log_{10} s_i(L(K_a \\vee \\overline{K_b}))$")
    ax1.set_title("(a) Canonical Merged Split-Graph $\\mathrm{SNF}$ (Thm. 4.1(i))", pad=8, fontweight="bold")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax1.grid(True, linestyle="--", alpha=0.35)

    # Panel B: Windmill W(c; r x m) 3x3 core invariant factors (d1, beta*g2/d1, c*N*beta/g2) across (c,r,m)
    w_specs = [
        ("(2,2,2)", 2, 2, 2),
        ("(2,3,4)", 2, 3, 4),
        ("(3,3,3)", 3, 3, 3),
        ("(3,4,2)", 3, 4, 2),
        ("(4,3,3)", 4, 3, 3),
        ("(4,2,4)", 4, 2, 4),
    ]
    x = np.arange(len(w_specs))
    s1_vals, s2_vals, s3_vals = [], [], []
    for _, c, r, m in w_specs:
        N = c + r * m
        beta = c + m
        d1 = math.gcd(beta, r - 1)
        g2 = math.gcd(beta, c * (r - 1))
        s1_vals.append(math.log10(d1))
        s2_vals.append(math.log10((beta * g2) // d1))
        s3_vals.append(math.log10((c * N * beta) // g2))

    w = 0.25
    ax2.bar(x - w, s1_vals, width=w, color="#15803d", label="$\\log_{10} d_1$")
    ax2.bar(x, s2_vals, width=w, color="#1d4ed8", label="$\\log_{10}(\\beta g_2 / d_1)$")
    ax2.bar(x + w, s3_vals, width=w, color="#b91c1c", label="$\\log_{10}(c N \\beta / g_2)$")
    ax2.set_xticks(x)
    ax2.set_xticklabels([s[0] for s in w_specs])
    ax2.set_xlabel("Windmill Parameters $(c, r, m)$ in $K_c \\vee (r K_m)$")
    ax2.set_ylabel("$\\log_{10}$ Core Invariant Factors")
    ax2.set_title("(b) Exact $3\\times 3$ Windmill Core Spectrum (Thm. 4.1(ii))", pad=8, fontweight="bold")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    fig.savefig(out_dir / "fig2_split_and_windmill_snf.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_tree_tau_and_multipartite(out_dir: Path) -> None:
    """Figure 3: Tree-quotient spanning tree factorization and multipartite/threshold comparison."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel A: Exact logarithmic decomposition of tau(T[...]) into quotient factor vs module-beta factor
    # From Suite 2 exact verified values:
    trees = [
        ("$P_2[4_1,5_0]$", 1, (9**3) * (4**4)),
        ("$P_3[4_0,3_1,5_0]$", 3, (3**3) * (12**2) * (3**4)),
        ("$P_4[2_1,3_0,2_1,4_0]$", 3 * 2, (5**1) * (4**2) * (9**1) * (2**3)),
        ("$K_{1,3}[3_1,2_0,4_1,3_0]$", 3**2, (12**2) * (3**1) * (7**3) * (3**2)),
        ("Cat$_5$", (3**2) * 2, (3**1) * (9**2) * (8**1) * (3**1) * (5**2)),
        ("Spider$_5$", (3**1), (7**2) * (1**1) * (5**3) * (5**1)),
    ]
    # Recompute Spider_5 accurately: [(1,0),(3,1),(2,0),(4,1),(2,1)] on [(0,1),(0,2),(0,3),(1,4)]
    # degs: [3, 2, 1, 1, 1], c: [9, 3, 1, 1, 3], beta: [9, 6, 1, 5, 5]
    # m^{deg-1}: 1^2 * 3^1 * 2^0 * 4^0 * 2^0 = 3
    # beta^{m-1}: 9^0 * 6^2 * 1^1 * 5^3 * 5^1 = 36 * 625 = 22500 -> 3 * 22500 = 67500!
    trees[-1] = ("Spider$_5$", 3, 22500)

    x = np.arange(len(trees))
    q_logs = [math.log10(q) for _, q, _ in trees]
    b_logs = [math.log10(b) for _, _, b in trees]
    ax1.bar(x, b_logs, color="#1d4ed8", label="Module part $\\prod \\beta_v^{m_v-1}$")
    ax1.bar(x, q_logs, bottom=b_logs, color="#d97706", label="Tree-quotient part $\\prod m_v^{\\deg_T(v)-1}$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([t[0] for t in trees], rotation=20, ha="right")
    ax1.set_ylabel("$\\log_{10} \\tau(T[(m_v,\\varepsilon_v)])$")
    ax1.set_title("(a) Tree-Quotient Blow-Up Factorization (Thm. 3.1)", pad=8, fontweight="bold")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    # Panel B: Spanning-tree scaling for Complete 3-partite K_{m, m+1, m+2} vs Threshold twin classes
    ms = list(range(2, 9))
    log_tau_mp = []
    log_tau_split = []
    log_tau_wind = []
    for m in ms:
        # K_{m, m+1, m+2}: N = 3m+3 (use exact Python arbitrary-precision ints)
        N3 = 3 * m + 3
        tau3 = N3 * ((N3 - m) ** (m - 1)) * ((N3 - (m + 1)) ** m) * ((N3 - (m + 2)) ** (m + 1))
        log_tau_mp.append(math.log10(tau3))
        # Split K_m v E_{2m+3} (same total N = 3m+3)
        a, b = m, 2 * m + 3
        tau_s = (a ** (b - 1)) * ((a + b) ** (a - 1))
        log_tau_split.append(math.log10(tau_s))
        # Windmill K_3 v (3 K_m) (same total N = 3m+3)
        c, r = 3, 3
        tau_w = (N3 ** (c - 1)) * (c ** (r - 1)) * ((c + m) ** (r * (m - 1)))
        log_tau_wind.append(math.log10(tau_w))

    ax2.plot(ms, log_tau_mp, "o-", lw=2.0, color="#1d4ed8", label="$K_{m,m+1,m+2}$ ($N=3m+3$)")
    ax2.plot(ms, log_tau_split, "s--", lw=2.0, color="#15803d", label="$K_m \\vee \\overline{K_{2m+3}}$ ($N=3m+3$)")
    ax2.plot(ms, log_tau_wind, "^-.", lw=2.0, color="#b91c1c", label="$K_3 \\vee (3 K_m)$ ($N=3m+3$)")
    ax2.set_xlabel("Module Scale Parameter $m$")
    ax2.set_ylabel("$\\log_{10} \\tau(G)$")
    ax2.set_title("(b) Exact Torsion Growth at Matched Order $N=3m+3$", pad=8, fontweight="bold")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax2.grid(True, linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    fig.savefig(out_dir / "fig3_tree_tau_and_multipartite.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    setup_style()
    base = Path(__file__).resolve().parent.parent.parent
    out_dir = base / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    fig1_twin_contraction_architecture(out_dir)
    fig2_split_and_windmill_snf(out_dir)
    fig3_tree_tau_and_multipartite(out_dir)
    for fn in (
        "fig1_twin_contraction_architecture.pdf",
        "fig2_split_and_windmill_snf.pdf",
        "fig3_tree_tau_and_multipartite.pdf",
    ):
        p = out_dir / fn
        assert p.exists() and p.stat().st_size > 2000, f"Missing/tiny {p}"
    print("F107_FIGURES_GENERATED=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
