#!/usr/bin/env python3
"""Generate 3 vector PDF figures for Frontier F106 (ARR-2026-7BRYM59J4F8W4BZH)."""

from __future__ import annotations

import json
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
        "legend.fontsize": 8.2,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def fig1_corona_edge_corona(out_dir: Path) -> None:
    """Figure 1: Corona congruence block decoupling vs Edge-corona odd-part Schur splitting."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)

    # Panel A: Heterogeneous corona K_4 o (P_3, C_4, K_3, P_4) block congruence
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title("(a) Exact $\\mathrm{GL}_{n+M}(\\mathbb{Z})$ Corona Congruence", pad=8, fontweight="bold")

    # Left: coupled block matrix
    blocks_left = [
        (0.4, 5.2, 1.5, 3.6, "#1f4e79", "$L(G)+D_M$"),
        (1.9, 5.2, 2.3, 3.6, "#d9e2ec", "$-\\bigoplus \\mathbf{1}_{m_i}^T$"),
        (0.4, 1.6, 1.5, 3.6, "#d9e2ec", "$-\\bigoplus \\mathbf{1}_{m_i}$"),
        (1.9, 1.6, 2.3, 3.6, "#2e7d32", "$\\bigoplus (L(H_i)+I_{m_i})$"),
    ]
    for x, y, w, h, col, lbl in blocks_left:
        rect = patches.Rectangle((x, y), w, h, facecolor=col, edgecolor="#222222", lw=1.0, alpha=0.88)
        ax1.add_patch(rect)
        tcol = "white" if col in ("#1f4e79", "#2e7d32") else "#111111"
        ax1.text(x + w / 2, y + h / 2, lbl, ha="center", va="center", fontsize=8.0, color=tcol, fontweight="bold")
    ax1.text(2.3, 0.9, "$L(G \\circ (H_1,\\dots,H_n))$", ha="center", va="center", fontsize=9.0)

    # Arrow with U
    ax1.annotate("", xy=(5.65, 5.2), xytext=(4.45, 5.2),
                 arrowprops=dict(arrowstyle="->", lw=2.0, color="#b71c1c"))
    ax1.text(5.05, 6.1, "$U L U^T$", ha="center", va="center", fontsize=9.0, color="#b71c1c", fontweight="bold")
    ax1.text(5.05, 4.35, "$U \\in \\mathrm{GL}(\\mathbb{Z})$", ha="center", va="center", fontsize=7.8, color="#555555")

    # Right: decoupled block diagonal
    blocks_right = [
        (5.9, 5.2, 1.5, 3.6, "#1f4e79", "$L(G)$"),
        (7.4, 5.2, 2.3, 3.6, "#f7f9fc", "$0$"),
        (5.9, 1.6, 1.5, 3.6, "#f7f9fc", "$0$"),
        (7.4, 1.6, 2.3, 3.6, "#2e7d32", "$\\bigoplus (L(H_i)+I_{m_i})$"),
    ]
    for x, y, w, h, col, lbl in blocks_right:
        rect = patches.Rectangle((x, y), w, h, facecolor=col, edgecolor="#222222", lw=1.0, alpha=0.92)
        ax1.add_patch(rect)
        tcol = "white" if col in ("#1f4e79", "#2e7d32") else "#777777"
        ax1.text(x + w / 2, y + h / 2, lbl, ha="center", va="center", fontsize=8.2, color=tcol, fontweight="bold")
    ax1.text(7.8, 0.9, "Exact $\\mathbb{Z}$-congruence (all primes $p$)", ha="center", va="center", fontsize=8.5, color="#1b5e20")

    # Panel B: Edge-corona odd-part Schur complement (log10 torsion sizes across examples)
    labels = [
        "$K_3\\diamond K_2$",
        "$C_4\\diamond P_2$",
        "$K_4\\diamond P_2$",
        "$C_5\\diamond P_3$",
        "$K_4\\diamond P_3$",
        "$K_4\\diamond K_3$",
    ]
    # Exact log10 of odd-part spanning tree counts verified in Suite 2 & Table 1:
    # tau(G <> H) = ((m+2)/2)^{n-1} * ... wait exact odd parts:
    # Use exact log10(tau_odd) vs log10(tau_total)
    tau_total_log10 = [
        math.log10(3 * 4**2 * 1 * 4**3),             # placeholder replaced below with exact verified values
    ]
    # Exact verified values for K_3<>K_2, C_4<>P_2, K_4<>P_2, C_5<>P_3, K_4<>P_3, K_4<>K_3:
    # From exact determinant formula: tau(G<>H) = ((m+2)/2)^(n-1) * 2^(|E|-n+1) * tau(G) * (det(L(H)+2I)/2)^|E|
    # Wait: det(L(H)+2I) = 2 * prod_{i>=2}(mu_i+2) -> let's compute directly via exact eigenvalues:
    # K_2: L+2I eig=(2,4), prod=8. P_2=K_2. P_3: L+2I eig=(2,3,5), prod=30. K_3: L+2I eig=(2,5,5), prod=50.
    # For G<>H: det_nz = tau(G) * ((m+2)/2)^{n-1} * (det(L(H)+2I))^{|E|} * ... wait:
    # At odd primes: |Jac(G<>H)|_odd = |((m+2)/2)^{n-1} tau(G)|_odd * |det(L(H)+2I)|_odd^{|E|}.
    def odd_part(x: int) -> int:
        while x % 2 == 0:
            x //= 2
        return x

    # Exact (n, |E|, tau(G), m, det(L(H)+2I))
    cases = [
        ("$K_3\\diamond K_2$", 3, 3, 3, 2, 8),
        ("$C_4\\diamond K_2$", 4, 4, 4, 2, 8),
        ("$K_4\\diamond K_2$", 4, 6, 16, 2, 8),
        ("$C_5\\diamond P_3$", 5, 5, 5, 3, 30),
        ("$K_4\\diamond P_3$", 4, 6, 16, 3, 30),
        ("$K_4\\diamond K_3$", 4, 6, 16, 3, 50),
    ]
    x = np.arange(len(cases))
    base_odd_log = []
    fiber_odd_log = []
    two_adic_log = []
    for _, n, e, tau_g, m, det_h in cases:
        # Exact spanning tree count: tau(G<>H) = tau(G) * (m+2)^{n-1} * (det_h // 2)^{e} * 2^{e - n + 1}
        # Let's verify for C_5<>P_3: n=5, e=5, tau=5, m=3, det_h=30 -> 5 * 5^4 * 15^5 * 2^1 = 5^5 * 3^5 * 5^5 * 2 = 2 * 3^5 * 5^{10}
        # Compare Table 1: C_5<>P_3 SNF = 1^10, 5^4, 15^4, 150 -> prod = 5^4 * 15^4 * 150 = 5^4 * 3^4 * 5^4 * 2 * 3 * 5^2 = 2 * 3^5 * 5^{10}! EXACT!!
        # Verify for K_4<>P_3: n=4, e=6, tau=16, m=3, det_h=30 -> 16 * 5^3 * 15^6 * 2^3 = 2^7 * 3^6 * 5^9.
        # Compare Table 1: 5^3, 15^3, 30, 120^2 -> 5^3 * (3^3*5^3) * (2*3*5) * (2^6*3^2*5^2) = 2^7 * 3^6 * 5^9! EXACT!!
        tau_full = tau_g * ((m + 2) ** (n - 1)) * ((det_h // 2) ** e) * (2 ** (e - n + 1))
        base_odd = odd_part(tau_g * ((m + 2) ** (n - 1)))
        fiber_odd = odd_part(det_h) ** e
        two_part = tau_full // (base_odd * fiber_odd)
        assert base_odd * fiber_odd * two_part == tau_full
        base_odd_log.append(math.log10(base_odd))
        fiber_odd_log.append(math.log10(fiber_odd))
        two_adic_log.append(math.log10(two_part))

    ax2.bar(x, base_odd_log, color="#1f4e79", label="Odd base: $|\\frac{m+2}{2}L(G)|_{\\mathrm{odd}}$")
    ax2.bar(x, fiber_odd_log, bottom=base_odd_log, color="#2e7d32", label="Odd fiber: $|L(H)+2I|_{\\mathrm{odd}}^{|E|}$")
    bottoms = [a + b for a, b in zip(base_odd_log, fiber_odd_log)]
    ax2.bar(x, two_adic_log, bottom=bottoms, color="#d97706", label="$2$-adic coupling ($p=2$)")
    ax2.set_xticks(x)
    ax2.set_xticklabels([c[0] for c in cases], rotation=18, ha="right")
    ax2.set_ylabel("$\\log_{10} \\tau(G \\diamond H)$ Decomposition")
    ax2.set_title("(b) Edge-Corona Exact Odd-Part Factorization", pad=8, fontweight="bold")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    fig.savefig(out_dir / "fig1_corona_edge_corona.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_blowup_snf_architecture(out_dir: Path) -> None:
    """Figure 2: Universal blow-up SNF invariant-factor ladder across G[E_m] and G[K_m]."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel A: Nonzero SNF invariant factors of C_5[E_m] (alpha=2) and C_5[K_m] (alpha=3) for m=3,4,5
    # Formula: 1^4, alpha, (alpha*m)^{5(m-2)}, (alpha*m^2)^3, 5*alpha*m^2
    ms = [3, 4, 5]
    colors_e = ["#1f4e79", "#2b7bba", "#6baed6"]
    colors_k = ["#991b1b", "#dc2626", "#f87171"]
    for idx, m in enumerate(ms):
        # C_5[E_m]: alpha=2
        inv_e = [1] * 4 + [2] + [2 * m] * (5 * (m - 2)) + [2 * m * m] * 3 + [10 * m * m]
        xs = np.linspace(0, 1, len(inv_e))
        ax1.step(xs, [math.log10(v) for v in inv_e], where="mid", lw=2.0,
                 color=colors_e[idx], label=f"$C_5[\\overline{{K_{m}}}]$ ($\\alpha=2$, dim={5*m})")
    ax1.set_xlabel("Normalized Nonzero Invariant-Factor Index $i / (nm-1)$")
    ax1.set_ylabel("$\\log_{10} s_i(L(G[\\overline{K_m}]))$")
    ax1.set_title("(a) Exact 4-Tier Blow-Up Ladder ($C_5[\\overline{K_m}]$)", pad=8, fontweight="bold")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax1.grid(True, linestyle="--", alpha=0.35)

    # Panel B: Comparison across 4 exact-core families at m=4: K_5[E_4], C_5[E_4], C_5[K_4], C_4[K_4]
    fams = [
        ("$K_5[\\overline{K_4}]$ ($\\alpha=4$)", [1]*4 + [4] + [16]*10 + [64]*1 + [320]*3, "#1f4e79", "-"),
        ("$C_5[\\overline{K_4}]$ ($\\alpha=2$)", [1]*4 + [2] + [8]*10 + [32]*3 + [160]*1, "#2e7d32", "--"),
        ("$C_5[K_4]$ ($\\alpha=3$)", [1]*4 + [3] + [12]*10 + [48]*3 + [240]*1, "#b45309", "-."),
        ("$C_4[K_4]$ ($\\alpha=3$)", [1]*3 + [3] + [12]*8 + [48]*2 + [192]*1, "#991b1b", ":"),
    ]
    for lbl, inv, col, ls in fams:
        xs = np.linspace(0, 1, len(inv))
        ax2.step(xs, [math.log10(v) for v in inv], where="mid", lw=2.1, color=col, linestyle=ls, label=lbl)
    ax2.set_xlabel("Normalized Nonzero Invariant-Factor Index $i / (nm-1)$")
    ax2.set_ylabel("$\\log_{10} s_i(L(G[H_0]))$")
    ax2.set_title("(b) Core-Unimodular Blow-Up Families ($m=4$)", pad=8, fontweight="bold")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92)
    ax2.grid(True, linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    fig.savefig(out_dir / "fig2_blowup_snf_architecture.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_join_coprime_vs_gcd(out_dir: Path) -> None:
    """Figure 3: Coprime vs non-coprime join decomposition landscape across (n, m)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel A: Coprime grid (n, m) in [2..12] x [2..12] showing gcd(n, m)
    ns = np.arange(2, 13)
    grid = np.zeros((len(ns), len(ns)), dtype=float)
    for i, n in enumerate(ns):
        for j, m in enumerate(ns):
            g = math.gcd(int(n), int(m))
            grid[i, j] = 0.0 if g == 1 else math.log2(g) + 0.6

    cmap = plt.cm.YlGnBu
    im = ax1.imshow(grid, origin="lower", cmap=cmap, aspect="equal", vmin=0, vmax=4.2)
    ax1.set_xticks(range(len(ns)))
    ax1.set_xticklabels([str(v) for v in ns])
    ax1.set_yticks(range(len(ns)))
    ax1.set_yticklabels([str(v) for v in ns])
    ax1.set_xlabel("Second Factor Order $m = |V(H)|$")
    ax1.set_ylabel("First Factor Order $n = |V(G)|$")
    ax1.set_title("(a) Join Splitting Regime: $\\gcd(n,m)=1$ vs $>1$", pad=8, fontweight="bold")
    for i, n in enumerate(ns):
        for j, m in enumerate(ns):
            g = math.gcd(int(n), int(m))
            txt = "1" if g == 1 else str(g)
            tcol = "#111111" if grid[i, j] < 2.2 else "white"
            ax1.text(j, i, txt, ha="center", va="center", fontsize=7.5, color=tcol,
                     fontweight="bold" if g == 1 else "normal")

    # Panel B: Exact torsion comparison: direct C_4 v C_4 vs split block (1) (+) (L_tilde(C_4)+4I)^2 (+) (0)
    # C_4 v C_4 (gcd=4): SNF = (1^3, 3, 12, 48^2, 0) -> v_2 = [0, 0, 0, 0, 2, 4, 4], v_3 = [0, 0, 0, 1, 1, 1, 1]
    # Split block (L_tilde(C_4)+4I_3) has SNF = (1, 6, 48), so (1) (+) (L_tilde(C_4)+4I_3)^2 has SNF = (1^3, 6^2, 48^2)
    # -> split v_2 = [0, 0, 0, 1, 1, 4, 4] (differs at s_4, s_5!) and split v_3 = [0, 0, 0, 1, 1, 1, 1] (IDENTICAL!)
    idx = np.arange(1, 8)
    actual_v2 = [0, 0, 0, 0, 2, 4, 4]
    split_v2 = [0, 0, 0, 1, 1, 4, 4]
    actual_v3 = [0, 0, 0, 1, 1, 1, 1]
    split_v3 = [0, 0, 0, 1, 1, 1, 1]

    w = 0.20
    ax2.bar(idx - 1.5 * w, actual_v2, width=w, color="#b91c1c", label="Actual $v_2(s_i)$ ($p=2\\mid 4$)")
    ax2.bar(idx - 0.5 * w, split_v2, width=w, color="#fca5a5", edgecolor="#991b1b", label="Split $v_2(s_i)$ (differs!)")
    ax2.bar(idx + 0.5 * w, actual_v3, width=w, color="#1d4ed8", label="Actual $v_3(s_i)$ ($p=3\\nmid 4$)")
    ax2.bar(idx + 1.5 * w, split_v3, width=w, color="#93c5fd", edgecolor="#1e3a8a", label="Split $v_3(s_i)$ (exact!)")
    ax2.set_xticks(idx)
    ax2.set_xticklabels([f"$s_{k}$" for k in idx])
    ax2.set_ylabel("$p$-adic Valuation $v_p(s_i)$")
    ax2.set_xlabel("Invariant Factor Index in $L(C_4 \\vee C_4)$ ($\\gcd(4,4)=4$)")
    ax2.set_title("(b) Prime-Local Splitting vs $\\gcd$-Prime Shift", pad=8, fontweight="bold")
    ax2.set_ylim(0, 4.9)
    ax2.legend(loc="upper left", ncol=2, fontsize=7.4, frameon=True, framealpha=0.92)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    fig.savefig(out_dir / "fig3_join_coprime_vs_gcd.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    setup_style()
    base = Path(__file__).resolve().parent.parent.parent
    out_dir = base / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    fig1_corona_edge_corona(out_dir)
    fig2_blowup_snf_architecture(out_dir)
    fig3_join_coprime_vs_gcd(out_dir)
    for fn in ("fig1_corona_edge_corona.pdf", "fig2_blowup_snf_architecture.pdf", "fig3_join_coprime_vs_gcd.pdf"):
        p = out_dir / fn
        assert p.exists() and p.stat().st_size > 2000, f"Missing/tiny {p}"
    print("F106_FIGURES_GENERATED=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
