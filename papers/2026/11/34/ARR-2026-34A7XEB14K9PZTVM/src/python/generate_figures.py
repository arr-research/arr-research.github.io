#!/usr/bin/env python3
"""Generate 3 publication-grade 300-DPI figures for Frontier F31
(ARR-2026-34A7XEB14K9PZTVM), aligned 1-to-1 with PDF Figure numbering (Figs. 1-3).
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def fig1_proof_architecture(fig_dir: Path) -> None:
    """Figure 1: Proof architecture of the Universal Shadow Collapse & Exact STS Theorem."""
    fig, ax = plt.subplots(figsize=(11.8, 4.9), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.6)
    ax.axis("off")
    ax.set_title(
        r"Universal Shadow Collapse Mechanism for $R(mK_2;\, r, s, t)$ ($m \geq 2$, $s > t \geq 2$)",
        fontsize=11.0, fontweight="bold", pad=8,
    )

    # Top input box
    ax.add_patch(patches.FancyBboxPatch((0.5, 5.25), 11.0, 1.02, boxstyle="round,pad=0.10", fc="#eff6ff", ec="#1d4ed8", lw=1.5))
    ax.text(
        6.0, 5.93,
        r"Input: $(mK_2;\, t)$-free edge-coloring $\chi : E(K_N) \to \binom{[r]}{s}$  ($B = \binom{s}{t} \geq 3$, $R = \binom{r}{t}$)",
        ha="center", va="center", fontsize=8.8, fontweight="bold", color="#111827",
    )
    ax.text(
        6.0, 5.50,
        r"For each $T \in \binom{[r]}{t}$: high-degree star centers $C_T^{\mathrm{hi}} = \{v : \deg_{G_T}(v) \geq 2m-1\}$ ($|C_T^{\mathrm{hi}}| = m-1-\delta_T$) + leftover $|E(G_T')| \leq (4m-5)\delta_T$",
        ha="center", va="center", fontsize=7.8, color="#1e3a8a", fontweight="bold",
    )

    # Three pillars
    cols = [
        (0.30, 2.45, 3.55, 2.15, "#fef2f2", "#dc2626",
         r"1. $t \geq 2$ Covering Dichotomy",
         r"$\bullet$ Deficient vertices $W = \{v : |\mathcal{S}_v| < B\}$" + "\n" +
         r"$\bullet$ For $uv \in \binom{W}{2}$ with no leftover edge:" + "\n" +
         r"  $\binom{S}{t} = A \cup B'$ ($A, B' \subsetneq \binom{S}{t}$)" + "\n" +
         r"$\bullet$ Since $t \geq 2$: $\bigcup A = S$ or $\bigcup B' = S$" + "\n" +
         r"$\bullet$ Fails at $t = 1$ (no pair-covering!)"),
        (4.22, 2.45, 3.55, 2.15, "#fef3c7", "#d97706",
         r"2. Bounded Out-Degree on $W$",
         r"$\bullet$ Orient $x \to y$ when $\bigcup A = S = \chi(xy)$" + "\n" +
         r"$\bullet$ $S$ fixes missing $T^*(S) \in \binom{S}{t} \setminus \mathcal{S}_x \subseteq \mathcal{S}_y$" + "\n" +
         r"$\bullet$ Multiplicity $|C_{T^*(S)}^{\mathrm{hi}}| \leq m - 1$" + "\n" +
         r"$\bullet$ Out-degree $d^+(x) \leq (m-1) D_0(s, t)$" + "\n" +
         r"$\bullet$ $\binom{w}{2} \leq D w + (4m-5)\Delta$"),
        (8.15, 2.45, 3.55, 2.15, "#ede9fe", "#7c3aed",
         r"3. Exact Integer Elimination",
         r"$\bullet$ Budget: $B u + \Delta \leq (m-1) R$" + "\n" +
         r"$\bullet$ Eliminate $\Delta$ linearly, then $w$ via $4 A w \leq 4 w^2 + A^2$" + "\n" +
         r"$\bullet$ Zero $\sqrt{R}$ error: $N \leq \frac{(m-1)R}{B} + O_{m,s,t}(1)$" + "\n" +
         r"$\bullet$ Sharp $(2,3,2)$: $F(m_0,m_1,m_2) \leq 42$" + "\n" +
         r"$\bullet$ Matches STS: $R = \frac{r(r-1)}{6} + 3$"),
    ]
    for x, y, w, h, fc, ec, title, body in cols:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.10", fc=fc, ec=ec, lw=1.4))
        ax.text(x + w / 2, y + h - 0.25, title, ha="center", va="center", fontsize=8.4, fontweight="bold", color=ec)
        ax.text(x + 0.13, y + h - 1.22, body, ha="left", va="center", fontsize=7.45, color="#1f2937", linespacing=1.34)

    for tx in (2.08, 6.0, 9.92):
        ax.annotate("", xy=(tx, 4.72), xytext=(6.0, 5.18),
                    arrowprops=dict(arrowstyle="->", color="#4b5563", lw=1.5))

    # Bottom result box
    ax.add_patch(patches.FancyBboxPatch((0.8, 0.30), 10.4, 1.55, boxstyle="round,pad=0.10", fc="#ecfdf5", ec="#059669", lw=1.6))
    ax.text(
        6.0, 1.48,
        r"Matching Packing + $K_{2m-1}$ Lower Bound $\Rightarrow$ Exact Asymptotics & Universal Multiplicative Shadow Collapse",
        ha="center", va="center", fontsize=8.8, fontweight="bold", color="#065f46",
    )
    ax.text(
        6.0, 1.00,
        r"$(m-1) P(r,s,t) + m + 1 \;\leq\; R(mK_2;\, r, s, t) \;\leq\; \left\lfloor \frac{8L(m-1)\binom{r}{t} + (2LB + 2D + 1)^2}{8LB} \right\rfloor + 1$",
        ha="center", va="center", fontsize=8.3, color="#111827", fontweight="bold",
    )
    ax.text(
        6.0, 0.54,
        r"Ratio to shadow bound $R(2K_2;\, \binom{r}{t}, \binom{s}{t}, 1)$: exactly $\frac{1}{2}$ for all even $\binom{s}{t}$ and $\frac{\binom{s}{t}+1}{2\binom{s}{t}}$ for all odd $\binom{s}{t}$",
        ha="center", va="center", fontsize=8.0, color="#1f2937",
    )

    for sx in (2.08, 6.0, 9.92):
        ax.annotate("", xy=(6.0, 1.98), xytext=(sx, 2.38),
                    arrowprops=dict(arrowstyle="->", color="#059669", lw=1.5))

    plt.tight_layout()
    plt.savefig(fig_dir / "fig1_shadow_collapse_architecture.png", dpi=300)
    plt.close(fig)


def fig2_shadow_vs_true(fig_dir: Path, summary: dict) -> None:
    """Figure 2: Exact STS values for R(2K_2; r, 3, 2) vs. shadow bound, and asymptotic collapse ratios."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4), dpi=300)

    # Panel (a): R(2K_2; r, 3, 2) vs shadow R(2K_2; binom(r,2), 3, 1)
    rs = list(range(3, 28))
    ub_true = [(math.comb(r, 2) // 3) + 3 for r in rs]
    sh_lo = [(math.comb(r, 2) // 2) + 1 for r in rs]
    sts_r = [d["r"] for d in summary["sts_exact_s3t2_verifications"]]
    sts_R = [d["exact_R"] for d in summary["sts_exact_s3t2_verifications"]]

    ax1.plot(rs, sh_lo, "--", color="#dc2626", lw=2.0, label=r"Shadow $t=1$ lower bound $\lfloor \binom{r}{2}/2 \rfloor + 1$")
    ax1.plot(rs, ub_true, "-", color="#1d4ed8", lw=2.0, label=r"Theorem 1.3 upper bound $\lfloor \binom{r}{2}/3 \rfloor + 3$")
    ax1.scatter(sts_r, sts_R, s=46, color="#059669", edgecolor="#111827", zorder=5,
                label=r"Exact STS values ($r \equiv 1,3\;(\mathrm{mod}\;6)$)")
    ax1.scatter([3, 4, 5], [4, 4, 6], s=46, marker="s", color="#d97706", edgecolor="#111827", zorder=6,
                label=r"Small exact ($r=3,4,5$)")
    ax1.fill_between(rs, ub_true, sh_lo, where=[s > u for s, u in zip(sh_lo, ub_true)],
                     color="#fee2e2", alpha=0.45, label=r"Shadow gap (ratio $\frac{2}{3}$, $\frac{1}{3}$ drop)")
    ax1.set_xlabel(r"Palette size $r$", fontsize=9.5)
    ax1.set_ylabel(r"Set-coloring Ramsey number $R(2K_2;\, r, 3, 2)$", fontsize=9.2)
    ax1.set_title(r"(a) Exact $R(2K_2;\, r, 3, 2)$ vs. $t=1$ shadow bound ($r \leq 27$)", fontsize=9.6, fontweight="bold")
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=7.5, frameon=True)

    # Panel (b): Exact asymptotic collapse ratio for m = 2 across (s, t)
    pairs = [(3, 2), (4, 3), (4, 2), (5, 4), (5, 3), (5, 2), (6, 4), (6, 3)]
    labels = [f"$({s},{t})$\n$B={math.comb(s,t)}$" for s, t in pairs]
    ratios = [((math.comb(s, t) + 1) // 2) / math.comb(s, t) for s, t in pairs]
    colors = ["#059669" if math.comb(s, t) % 2 == 0 else "#2563eb" for s, t in pairs]
    xs = list(range(len(pairs)))
    bars = ax2.bar(xs, ratios, width=0.60, color=colors, edgecolor="#111827", lw=0.8)
    ax2.axhline(1.0, color="#dc2626", ls="--", lw=1.4, label=r"Shadow bound ($= 1.00$)")
    ax2.axhline(0.5, color="#059669", ls=":", lw=1.4, label=r"Exact factor-of-$2$ collapse ($= 0.50$, even $B$)")
    for b, val, (s, t) in zip(bars, ratios, pairs):
        B = math.comb(s, t)
        num = (B + 1) // 2
        g = math.gcd(num, B)
        ax2.text(b.get_x() + b.get_width() / 2, val + 0.025, f"{num//g}/{B//g}", ha="center", va="bottom",
                 fontsize=8.0, fontweight="bold", color="#111827")
    ax2.set_xticks(xs)
    ax2.set_xticklabels(labels, fontsize=7.6)
    ax2.set_ylim(0, 1.15)
    ax2.set_ylabel(r"Asymptotic ratio $R(2K_2; r,s,t) / R_{\mathrm{sh}}$", fontsize=9.2)
    ax2.set_title(r"(b) Exact shadow collapse ratio $\lceil B/2 \rceil / B$ ($m=2$, Theorem 1.2)", fontsize=9.6, fontweight="bold")
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper right", fontsize=7.6, frameon=True)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig2_shadow_vs_true_asymptotics.png", dpi=300)
    plt.close(fig)


def fig3_quadratic_and_designs(fig_dir: Path, summary: dict) -> None:
    """Figure 3: Sharp (2,3,2) quadratic form F(m0, m1, m2) <= 42 and verified design constructions."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4), dpi=300, gridspec_kw={"width_ratios": [1.05, 1.1]})

    # Panel (a): Slices of F(m0, m1, m2=0) vs m1 for m0 = 0, 1, 2, 3
    m1s = list(range(0, 14))
    palette = [("#1d4ed8", "o"), ("#059669", "s"), ("#d97706", "^"), ("#dc2626", "D")]
    for m0, (col, mk) in zip([0, 1, 2, 3], palette):
        vals = [21 * m0 + 13 * m1 - 3 * m0 * m0 - m1 * m1 - 4 * m0 * m1 for m1 in m1s]
        ax1.plot(m1s, vals, f"-{mk}", color=col, ms=4.5, lw=1.6, label=rf"$m_0 = {m0},\, m_2 = 0$")
    ax1.axhline(42, color="#111827", ls="--", lw=1.3, label=r"Global maximum $F = 42$ at $(0,6,0),(0,7,0)$")
    ax1.scatter([6, 7], [42, 42], s=75, color="#facc15", edgecolor="#111827", zorder=6)
    ax1.set_xlabel(r"Number of size-$1$ star vertices $m_1$", fontsize=9.5)
    ax1.set_ylabel(r"Quadratic slack $F(m_0, m_1, 0)$", fontsize=9.5)
    ax1.set_title(r"(a) Quadratic elimination $F(m_0, m_1, 0) \leq 42$ ($m_2 = 0$ slice, Lemma 4.2)", fontsize=9.1, fontweight="bold")
    ax1.set_ylim(-15, 50)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="lower left", fontsize=7.6, frameon=True)

    # Panel (b): Verified Packing + K_{2m-1} lower bounds vs Theorem 1.1 upper bounds
    gp = summary["general_packing_verifications"]
    labels = [f"{d['design']}\n$m={d['m']}$" for d in gp]
    lo = [d["lower_bound_R"] for d in gp]
    hi = [d["theorem_1_1_upper_R"] for d in gp]
    xs = list(range(len(gp)))
    w = 0.36
    b1 = ax2.bar([i - w / 2 for i in xs], lo, width=w, color="#059669", edgecolor="#111827", lw=0.75,
                 label=r"Constructive lower bound $(m-1)P + m + 1$")
    b2 = ax2.bar([i + w / 2 for i in xs], hi, width=w, color="#6366f1", edgecolor="#111827", lw=0.75,
                 label=r"Theorem 1.1 universal upper bound")
    ax2.set_yscale("log")
    for b, v in zip(b1, lo):
        ax2.text(b.get_x() + b.get_width() / 2, v * 1.12, str(v), ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#065f46")
    for b, v in zip(b2, hi):
        ax2.text(b.get_x() + b.get_width() / 2, v * 1.12, str(v), ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#3730a3")
    ax2.set_xticks(xs)
    ax2.set_xticklabels(labels, fontsize=6.9)
    ax2.set_ylabel(r"Ramsey bound (log scale)", fontsize=9.5)
    ax2.set_title(r"(b) Verified Steiner packing bounds ($m = 2, 3, 4$, $0$ failures)", fontsize=9.5, fontweight="bold")
    ax2.set_ylim(5, max(hi) * 3.8)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", fontsize=7.5, frameon=True)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig3_quadratic_surface_and_designs.png", dpi=300)
    plt.close(fig)


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    summary = json.loads((root / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    fig1_proof_architecture(fig_dir)
    fig2_shadow_vs_true(fig_dir, summary)
    fig3_quadratic_and_designs(fig_dir, summary)
    print("All 3 F31 publication figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
