#!/usr/bin/env python3
"""
generate_figures.py
===================
Reproducible 300-DPI figure generator for Frontier F44:
  "The Exact Universal Signed and Hermitian Brouwer Constant 3 / 2^(7/3)"
  (AIRR.SCIENCE Record ARR-2026-5KKKR2GY2E9MZT2S)
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
DATA_PATH = ROOT / "data" / "verification_summary.json"

C_STAR = 3.0 / (2.0 ** (7.0 / 3.0))  # ~0.5952753944

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.8,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1() -> None:
    """Two-pillar architecture & exact constant collapse diagram."""
    fig, ax = plt.subplots(figsize=(10.2, 4.9))
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    # Title banner
    ax.text(
        5.1, 4.92,
        r"Exact Collapse of the Signed & Hermitian Brouwer Constant to $C_{\mathrm{signed}} = C_{\mathbb{T}} = 3 / 2^{7/3} \approx 0.59528$",
        ha="center", va="center", fontsize=11.5, fontweight="bold", color="#102a43",
    )

    # Top bar: F42 prior window vs F44 exact pin
    top_box = mpatches.FancyBboxPatch(
        (0.35, 3.68), 9.5, 0.96,
        boxstyle="round,pad=0.06,rounding_size=0.10",
        facecolor="#f0f4f8", edgecolor="#486581", linewidth=1.2,
    )
    ax.add_patch(top_box)
    ax.text(
        5.1, 4.48,
        r"Prior F42 (ARR-2026-3HT44ESVZY95ABR7) Window:  General $[0.500,\, 1.7406]$  |  Complete $[0.500,\, 0.5953]$",
        ha="center", va="center", fontsize=9.2, color="#334e68",
    )
    # Draw mini number line inside top box
    y_line = 4.10
    x0, x1 = 1.1, 9.1
    ax.plot([x0, x1], [y_line, y_line], color="#bcccdc", lw=3.2, solid_capstyle="round")
    def xmap(v: float) -> float:
        return x0 + (v - 0.30) / (1.85 - 0.30) * (x1 - x0)

    # General prior band [0.5, 1.7406]
    ax.plot([xmap(0.5), xmap(1.7406)], [y_line, y_line], color="#d97706", lw=4.5, alpha=0.35, solid_capstyle="butt")
    # Complete prior band [0.5, C_STAR]
    ax.plot([xmap(0.5), xmap(C_STAR)], [y_line, y_line], color="#2563eb", lw=6.0, alpha=0.55, solid_capstyle="butt")
    # Markers
    for val, lbl, col, dy in [
        (0.375, "Conf.\n3/8", "#64748b", -0.10),
        (0.500, "Taylor b=1\n0.500", "#1d4ed8", -0.10),
        (C_STAR, r"EXACT $3/2^{7/3}$", "#b91c1c", 0.11),
        (1.7406, "F42 UB\n1.7406", "#b45309", -0.10),
    ]:
        xv = xmap(val)
        ax.plot([xv], [y_line], marker="o", ms=7 if val == C_STAR else 5, color=col, zorder=5)
        ax.text(
            xv, y_line + dy, lbl,
            ha="center", va="bottom" if dy > 0 else "top",
            fontsize=7.8, fontweight="bold" if val == C_STAR else "normal", color=col,
        )

    # Left Pillar: Universal Upper Bound (Theorem 1.2)
    left_box = mpatches.FancyBboxPatch(
        (0.35, 1.42), 4.55, 2.04,
        boxstyle="round,pad=0.06,rounding_size=0.10",
        facecolor="#eff6ff", edgecolor="#1d4ed8", linewidth=1.4,
    )
    ax.add_patch(left_box)
    ax.text(2.625, 3.22, "Pillar I: Universal Hermitian Upper Bound (Thm. 1.2)", ha="center", va="center",
            fontsize=9.5, fontweight="bold", color="#1e3a8a")
    left_lines = [
        r"1. Exact Diagonal-Cross Cancellation (Lemma 2.1):",
        r"   $\Phi_{\mathrm{diag}}(P) = \binom{k}{2} + \frac{R-R^2}{2} - \sum_{V_+\times V_-}(\min(q_u,p_v)-2q_u p_v)$",
        r"2. Light $V_-$ ($p_v < 1/4$): pointwise $G \leq 2|p_{uv}|^2/q_u \Rightarrow \leq 2k$",
        r"3. Heavy $V_-$ ($p_v \geq 1/4$): $|B_{1/4}| \leq 4R_- \Rightarrow O(R\sqrt{k}) = O(k^{7/6})$",
        r"4. Concavity $g''(R) \leq -1$: $\leq \frac{3}{2^{7/3}}k^{4/3} + 4k^{7/6} + \frac{77}{2}k + 6912$",
    ]
    for idx, line in enumerate(left_lines):
        ax.text(0.52, 2.89 - idx * 0.31, line, ha="left", va="center", fontsize=8.0, color="#1e293b")

    # Right Pillar: Matching Real +-1 Lower Bound (Theorems 1.3 & 1.4)
    right_box = mpatches.FancyBboxPatch(
        (5.30, 1.42), 4.55, 2.04,
        boxstyle="round,pad=0.06,rounding_size=0.10",
        facecolor="#fef2f2", edgecolor="#b91c1c", linewidth=1.4,
    )
    ax.add_patch(right_box)
    ax.text(7.575, 3.22, "Pillar II: Matching Real ±1 Lower Bound (Thms. 1.3–1.4)", ha="center", va="center",
            fontsize=9.5, fontweight="bold", color="#7f1d1d")
    right_lines = [
        r"1. 2-Blowup $\Gamma_q^{(2)}$ ($N=2(q^3+1)$, $K_q=N-r_q$):",
        r"   $\Delta(\Gamma_q^{(2)}; K_q) = 3\Delta(\Gamma_q; k_q) = \frac{3}{2}q(q-1)(q^2-q+1)$",
        r"2. Uniform-Diagonal PSD Deletion: $(P_+)_{uu} = r_q/N$ exact!",
        r"   $\Delta(\Gamma_q^{(2)}-D; K') \geq K'(q-1) - r_q(q-1) - \binom{r_q}{2}$",
        r"3. Nagura $> 0.540\,k^{4/3}$ ($k\geq 31{,}250$) & PNT $\to \frac{3}{2^{7/3}}$; $b^*=2$ unique",
    ]
    for idx, line in enumerate(right_lines):
        ax.text(5.47, 2.89 - idx * 0.31, line, ha="left", va="center", fontsize=8.0, color="#1e293b")

    # Arrows down to bottom unification theorem
    ax.annotate("", xy=(3.8, 1.10), xytext=(2.625, 1.38),
                arrowprops=dict(arrowstyle="->", lw=1.8, color="#1d4ed8"))
    ax.annotate("", xy=(6.4, 1.10), xytext=(7.575, 1.38),
                arrowprops=dict(arrowstyle="->", lw=1.8, color="#b91c1c"))

    # Bottom synthesis box
    bot_box = mpatches.FancyBboxPatch(
        (0.90, 0.18), 8.40, 0.90,
        boxstyle="round,pad=0.06,rounding_size=0.10",
        facecolor="#ecfdf5", edgecolor="#047857", linewidth=1.6,
    )
    ax.add_patch(bot_box)
    ax.text(
        5.1, 0.78,
        r"Theorem 1.1 (Exact Universal Limit Across All Four Graph Classes)",
        ha="center", va="center", fontsize=9.8, fontweight="bold", color="#065f46",
    )
    ax.text(
        5.1, 0.42,
        r"$\lim_{k\to\infty}\frac{\Delta_{\mathrm{signed}}(k)}{k^{4/3}} = \lim_{k\to\infty}\frac{\Delta_{\mathrm{signed}}^{\mathrm{comp}}(k)}{k^{4/3}} = \lim_{k\to\infty}\frac{\Delta_{\mathbb{T}}(k)}{k^{4/3}} = \lim_{k\to\infty}\frac{\Delta_{\mathbb{T}}^{\mathrm{comp}}(k)}{k^{4/3}} = \frac{3}{2^{7/3}} \approx 0.5952754$",
        ha="center", va="center", fontsize=9.6, color="#064e3b",
    )

    plt.tight_layout(pad=0.3)
    plt.savefig(FIG_DIR / "fig1_constant_collapse_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    """Two-panel figure: (a) b-blowup optimality peaking at b*=2; (b) convergence to 3/2^(7/3)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): c(b) = (2b - 1) / (2 b^(4/3))
    b_cont = np.linspace(0.75, 5.4, 400)
    c_cont = (2.0 * b_cont - 1.0) / (2.0 * (b_cont ** (4.0 / 3.0)))
    ax1.plot(b_cont, c_cont, color="#1d4ed8", lw=2.2, label=r"$c(b) = \frac{2b - 1}{2 b^{4/3}}$")

    b_ints = [1, 2, 3, 4, 5]
    c_ints = [(2 * b - 1) / (2.0 * (b ** (4.0 / 3.0))) for b in b_ints]
    ax1.scatter([1, 3, 4, 5], [c_ints[0], c_ints[2], c_ints[3], c_ints[4]],
                color="#2563eb", s=45, zorder=5)
    ax1.scatter([2], [C_STAR], color="#dc2626", s=85, zorder=6, label=r"Unique max $b^* = 2$: $3/2^{7/3}$")

    ax1.axhline(C_STAR, color="#dc2626", ls="--", lw=1.2, alpha=0.75)
    ax1.axhline(0.500, color="#64748b", ls=":", lw=1.2, label=r"Unblown Taylor ($b=1$): $0.500$")
    ax1.axhline(0.375, color="#059669", ls="-.", lw=1.2, label=r"Conference blowup ceiling: $3/8$")

    # Clean non-overlapping annotations
    ax1.annotate(r"$b^*=2$" + "\n" + r"($0.5953$)", xy=(2, C_STAR), xytext=(2.62, 0.608),
                 fontsize=8.6, fontweight="bold", color="#b91c1c",
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=1.1))
    ax1.annotate(r"$b=1$ ($0.500$)", xy=(1, 0.500), xytext=(1.22, 0.455),
                 fontsize=8.2, color="#1e3a8a",
                 arrowprops=dict(arrowstyle="->", color="#1e3a8a", lw=0.9))
    ax1.annotate(r"$b=3$ ($0.5778$)", xy=(3, c_ints[2]), xytext=(3.35, 0.532),
                 fontsize=8.2, color="#1e3a8a",
                 arrowprops=dict(arrowstyle="->", color="#1e3a8a", lw=0.9))

    ax1.set_xlim(0.7, 5.45)
    ax1.set_ylim(0.33, 0.655)
    ax1.set_xlabel(r"Blowup multiplicity $b$")
    ax1.set_ylabel(r"Asymptotic excess constant $c(b)$")
    ax1.set_title(r"(a) Unique Integer Optimality of $b^* = 2$")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92)
    ax1.grid(alpha=0.22)

    # Panel (b): Finite-q normalized excess Delta(Gamma_q^(b); K_b) / K_b^(4/3)
    primes = [3, 5, 7, 11, 13, 17, 23, 31, 47, 71, 101, 151, 251]
    styles = [
        (2, "#dc2626", "o", r"2-Blowup $\Gamma_q^{(2)}$ ($b^*=2$, limit $3/2^{7/3}$)"),
        (3, "#7c3aed", "s", r"3-Blowup $\Gamma_q^{(3)}$ ($b=3$, limit $5/(2\cdot 3^{4/3})$)"),
        (1, "#2563eb", "^", r"Base Taylor $\Gamma_q$ ($b=1$, limit $1/2$)"),
    ]
    for b, col, mk, lbl in styles:
        ks, rats = [], []
        for q in primes:
            n_q = q ** 3 + 1
            r_q = q ** 2 - q + 1
            K_b = b * n_q - r_q
            exc_b = (2 * b - 1) * q * (q - 1) * r_q / 2.0
            ks.append(K_b)
            rats.append(exc_b / (K_b ** (4.0 / 3.0)))
        ax2.plot(ks, rats, color=col, marker=mk, ms=4.5, lw=1.8, label=lbl)

    ax2.axhline(C_STAR, color="#dc2626", ls="--", lw=1.2, alpha=0.8)
    ax2.axhline(0.540, color="#d97706", ls="-.", lw=1.2, label=r"Unconditional Nagura floor ($0.540$)")
    ax2.axhline(0.500, color="#64748b", ls=":", lw=1.1)

    # Annotate q=11 breaking 0.500 and q=251 at 0.5921
    k11 = 2 * (11 ** 3 + 1) - (11 ** 2 - 11 + 1)
    r11 = (3 * 11 * 10 * 111 / 2.0) / (k11 ** (4.0 / 3.0))
    ax2.annotate(r"$q=11$: $0.52490 > 0.5$", xy=(k11, r11), xytext=(k11 * 1.8, 0.435),
                 fontsize=8.2, fontweight="bold", color="#b91c1c",
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=1.0))

    ax2.set_xscale("log")
    ax2.set_xlim(30, 6e7)
    ax2.set_ylim(0.28, 0.635)
    ax2.set_xlabel(r"Spectral index $K_q^{(b)} = b(q^3+1) - (q^2-q+1)$ (log scale)")
    ax2.set_ylabel(r"Normalized excess $\Delta / (K_q^{(b)})^{4/3}$")
    ax2.set_title(r"(b) Exact Convergence of $\Gamma_q^{(2)}$ onto $3 / 2^{7/3}$")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=8.0)
    ax2.grid(alpha=0.22)

    plt.tight_layout(w_pad=2.2)
    plt.savefig(FIG_DIR / "fig2_blowup_optimality_and_convergence.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3() -> None:
    """Two-panel figure: (a) PSD vertex-deletion interpolation envelope; (b) Q(i) Hermitian projection audit."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35))

    # Panel (a): PSD deletion interpolation LB(K') / K'^(4/3) across consecutive primes q = 11, 13, 17, 19, 23, 29
    q_list = [11, 13, 17, 19, 23, 29]
    palette = ["#2563eb", "#0284c7", "#059669", "#d97706", "#dc2626", "#7c3aed"]
    for idx, q in enumerate(q_list):
        r_q = q * q - q + 1
        K_q = 2 * (q ** 3 + 1) - r_q
        k_prev = 2 * ((q_list[idx - 1]) ** 3 + 1) - (q_list[idx - 1] ** 2 - q_list[idx - 1] + 1) if idx > 0 else int(0.55 * K_q)
        k_min = max(int(0.50 * K_q), k_prev)
        ks = np.linspace(k_min, K_q, 160)
        lbs = ks * (q - 1) - r_q * (q - 1) - 0.5 * r_q * (r_q - 1)
        rats = lbs / (ks ** (4.0 / 3.0))
        ax1.plot(ks, rats, color=palette[idx], lw=1.9, label=f"$q={q}$")
        ax1.scatter([K_q], [rats[-1]], color=palette[idx], s=34, zorder=5)

    ax1.axhline(C_STAR, color="#111827", ls="--", lw=1.2, label=r"Exact limit $3/2^{7/3}$")
    ax1.axhline(0.540, color="#b45309", ls="-.", lw=1.1, alpha=0.85, label=r"Nagura floor $0.540$")
    ax1.set_xscale("log")
    ax1.set_xlim(1.3e3, 6.2e4)
    ax1.set_xticks([2000, 5000, 10000, 20000, 50000])
    ax1.set_xticklabels(["2,000", "5,000", "10,000", "20,000", "50,000"])
    ax1.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax1.set_ylim(0.415, 0.625)
    ax1.set_xlabel(r"Interpolated spectral index $K' = K_q - d$ (log scale)")
    ax1.set_ylabel(r"PSD deletion lower bound $\mathrm{LB}(K') / (K')^{4/3}$")
    ax1.set_title(r"(a) Uniform-Diagonal PSD Deletion Stitching ($q=11\dots 29$)")
    ax1.legend(loc="upper left", ncol=2, frameon=True, framealpha=0.93, fontsize=7.8)
    ax1.grid(alpha=0.22)

    # Panel (b): Audit of 16 exact Q(i) Hermitian projections (Suite 4)
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    audits = data["suite4_hermitian_Qi_projections"]["hermitian_Qi_projection_audits"]
    # Recompute exact numerical diagnostics from verification_summary R_exact & (n, k) + plot Master Bound vs k
    from fractions import Fraction
    ids = [a["case_id"] for a in audits]
    ks_s4 = [a["k"] for a in audits]
    Rs_s4 = [float(Fraction(a["R_exact"])) for a in audits]
    # Compute master bound ceiling and leading term (3/2^(7/3)) k^(4/3) vs case index
    leading = [C_STAR * (k ** (4.0 / 3.0)) for k in ks_s4]
    master_rhs = [
        k * math.sqrt(R) - 0.5 * R * R + 4.0 * (R ** 1.5) + 4.0 * R * math.sqrt(k + R) + 2.5 * R + k
        for k, R in zip(ks_s4, Rs_s4)
    ]

    x_pos = np.arange(len(ids))
    ax2.bar(x_pos - 0.18, Rs_s4, width=0.36, color="#2563eb", alpha=0.85, label=r"Boundary mass $R(P)$ (exact $\mathbb{Q}$)")
    ax2.bar(x_pos + 0.18, leading, width=0.36, color="#dc2626", alpha=0.78, label=r"Leading ceiling $\frac{3}{2^{7/3}} k^{4/3}$")
    ax2_twin = ax2.twinx()
    ax2_twin.spines["top"].set_visible(False)
    ax2_twin.plot(x_pos, master_rhs, color="#047857", marker="D", ms=4.5, lw=1.7, label=r"Master RHS (Thm. 1.2)")
    ax2_twin.set_ylabel(r"Master projection RHS", color="#047857")
    ax2_twin.tick_params(axis="y", labelcolor="#047857")
    ax2_twin.set_ylim(0, max(master_rhs) * 1.18)

    ax2.set_xticks(x_pos)
    ax2.set_xticklabels([f"{i}" for i in ids], fontsize=8.0)
    ax2.set_ylim(0, max(leading) * 1.48)
    ax2.set_xlabel(r"Exact $\mathbb{Q}(i)$ Householder Hermitian projection case ($n \in [4,10],\, k \in [2,6]$)")
    ax2.set_ylabel(r"Boundary mass $R(P)$ and $\frac{3}{2^{7/3}}k^{4/3}$")
    ax2.set_title(r"(b) Exact $\mathbb{Q}(i)$ Audit: Lemma 2.1 Zero-Error (16 Cases)")
    ax2.grid(axis="y", alpha=0.22)

    # Combined legend cleanly in upper left
    h1, l1 = ax2.get_legend_handles_labels()
    h2, l2 = ax2_twin.get_legend_handles_labels()
    ax2.legend(h1 + h2, l1 + l2, loc="upper left", frameon=True, framealpha=0.93, fontsize=7.8)

    plt.tight_layout(w_pad=2.4)
    plt.savefig(FIG_DIR / "fig3_psd_deletion_and_cross_cancellation.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("GENERATED 3 FIGURES OK:", [p.name for p in sorted(FIG_DIR.glob("*.png"))])
