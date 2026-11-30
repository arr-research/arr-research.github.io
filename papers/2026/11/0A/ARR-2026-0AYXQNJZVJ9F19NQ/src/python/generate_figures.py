#!/usr/bin/env python3
"""Generate 3 publication-grade 300-DPI figures for Frontier F32
(ARR-2026-0AYXQNJZVJ9F19NQ), aligned 1-to-1 with PDF Figure numbering (Figs. 1-3).
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def fig1_parity_mechanism(fig_dir: Path) -> None:
    """Figure 1: Parity-Induced Packing Rigidity proof architecture for t = 2 and all t >= 3."""
    fig, ax = plt.subplots(figsize=(11.8, 5.0), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.7)
    ax.axis("off")
    ax.set_title(
        r"Parity-Induced Packing Rigidity for $R(2K_2;\, r, t+1, t)$ ($t \geq 2$, $r \equiv t\;(\mathrm{mod}\;2)$)",
        fontsize=11.0, fontweight="bold", pad=8,
    )

    # Top box
    ax.add_patch(patches.FancyBboxPatch((0.45, 5.32), 11.1, 1.05, boxstyle="round,pad=0.10", fc="#eff6ff", ec="#1d4ed8", lw=1.5))
    ax.text(
        6.0, 6.02,
        r"Input: $(2K_2;\, t)$-free $(t+1)$-coloring $\chi : E(K_N) \to \binom{[r]}{t+1}$ with $r \equiv t\;(\mathrm{mod}\;2)$ ($r - t + 1$ odd)",
        ha="center", va="center", fontsize=8.8, fontweight="bold", color="#111827",
    )
    ax.text(
        6.0, 5.58,
        r"Split $V = U_K \sqcup W^*$ where $U_K = \{v : \mathcal{S}_v \supseteq \binom{B_v}{t}\}$ ($|U_K| = u \leq P(r, t+1, t)$) $\;\Rightarrow\;$ residual $H = \binom{[r]}{t} \setminus \bigcup_{v \in U_K} \binom{B_v}{t}$",
        ha="center", va="center", fontsize=7.8, color="#1e3a8a", fontweight="bold",
    )

    # Three pillars
    cols = [
        (0.28, 2.48, 3.58, 2.20, "#fef2f2", "#dc2626",
         r"1. Odd-Codegree Lock",
         r"$\bullet$ $\forall Q \in \binom{[r]}{t-1}$: $d_H(Q) \equiv 1\;(\mathrm{mod}\;2)$" + "\n" +
         r"$\bullet$ $\alpha := |H| - \lfloor \binom{r}{t-1}/t \rfloor \geq 0$" + "\n" +
         r"$\bullet$ Handshaking: $2 q_{\geq 3} \leq t \alpha$" + "\n" +
         r"$\bullet$ Active $t$-edges ($d_H(Q) \geq 3$ $\forall Q \subset e$):" + "\n" +
         r"  $|H_{\mathrm{act}}| \leq \frac{3}{2}\alpha$ (indep. of $r, t$!)"),
        (4.21, 2.48, 3.58, 2.20, "#fef3c7", "#d97706",
         r"2. Clique-vs-Edge Coupling",
         r"$\bullet$ $\forall xy \in \binom{W^*}{2}$: $B = \chi(xy)$ has $\binom{B}{t} \subseteq H_{\mathrm{act}}$" + "\n" +
         r"$\bullet$ Type S (star): $\chi$ injective $\leq k_{t+1}(H_{\mathrm{act}})$" + "\n" +
         r"$\bullet$ Type T (triangle): $\leq 3 |H_{\mathrm{act}}|$ edges" + "\n" +
         r"$\bullet$ $\binom{w}{2} \leq k_{t+1}(H_{\mathrm{act}}) + 3|H_{\mathrm{act}}|$" + "\n" +
         r"$\bullet$ $t=2$: $9k_3^2 \leq 2E^3$; $t \geq 3$: $3k_{t+1} \leq 2tED$"),
        (8.14, 2.48, 3.58, 2.20, "#ede9fe", "#7c3aed",
         r"3. Pure-Integer Elimination",
         r"$\bullet$ $t=2$: SOS quartic $(a^2+28a+2968)^2 > 243a^3$" + "\n" +
         r"  $\Rightarrow 3w \leq \alpha + 55$ (sharp! $c=54$ fails)" + "\n" +
         r"$\bullet$ $t \geq 3$: constructive cubic AM-GM" + "\n" +
         r"  $X^3 \leq A B^2 \Rightarrow 3X \leq A + 2B$" + "\n" +
         r"$\bullet$ $12/12$ Lean 4.36.0 ($0$ Classical.choice)"),
    ]
    for x, y, w, h, fc, ec, title, body in cols:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.10", fc=fc, ec=ec, lw=1.4))
        ax.text(x + w / 2, y + h - 0.25, title, ha="center", va="center", fontsize=8.4, fontweight="bold", color=ec)
        ax.text(x + 0.13, y + h - 1.24, body, ha="left", va="center", fontsize=7.4, color="#1f2937", linespacing=1.35)

    for tx in (2.07, 6.0, 9.93):
        ax.annotate("", xy=(tx, 4.78), xytext=(6.0, 5.25),
                    arrowprops=dict(arrowstyle="->", color="#4b5563", lw=1.5))

    # Bottom result box
    ax.add_patch(patches.FancyBboxPatch((0.55, 0.28), 10.9, 1.62, boxstyle="round,pad=0.10", fc="#ecfdf5", ec="#059669", lw=1.6))
    ax.text(
        6.0, 1.54,
        r"Exact Second-Order Separation & Uniform Packing Rigidity (Theorems 1.1 & 1.3, Corollaries 1.2 & 1.4)",
        ha="center", va="center", fontsize=8.8, fontweight="bold", color="#065f46",
    )
    ax.text(
        6.0, 1.05,
        r"$t = 2$ (ALL even $r \geq 4$):  $P(r, 3, 2) + 3 \;\leq\; R(2K_2;\, r, 3, 2) \;\leq\; P(r, 3, 2) + 19$   ($\Rightarrow P(r,3,2) + O(1)$ for ALL $r \geq 3$!)",
        ha="center", va="center", fontsize=8.2, color="#111827", fontweight="bold",
    )
    ax.text(
        6.0, 0.56,
        r"$t \geq 3$ (ALL $r \equiv t\;(\mathrm{mod}\;2)$):  $R(2K_2;\, r, t+1, t) \;\leq\; \left\lfloor \frac{\binom{r}{t} - \lfloor \binom{r}{t-1}/t \rfloor}{t+1} \right\rfloor + 5 t^2 (t+1)^2 + 14(t+1) + 1$   (exact $-\frac{1}{t(t+1)}\binom{r}{t-1}$ drop!)",
        ha="center", va="center", fontsize=7.9, color="#1f2937",
    )

    for sx in (2.07, 6.0, 9.93):
        ax.annotate("", xy=(6.0, 2.00), xytext=(sx, 2.40),
                    arrowprops=dict(arrowstyle="->", color="#059669", lw=1.5))

    plt.tight_layout()
    plt.savefig(fig_dir / "fig1_parity_rigidity_architecture.png", dpi=300)
    plt.close(fig)


def fig2_even_r_separation(fig_dir: Path, summary: dict) -> None:
    """Figure 2: Even-r second-order separation at t = 2 and quartic sharpness at c = 55 vs c = 54."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4), dpi=300)

    # Panel (a): Even r in [4..180]: excess over P(r, 3, 2)
    rs = list(range(4, 182, 2))
    # Plot R - P(r, 3, 2) for:
    #   F31 unconstrained bound: floor(C(r,2)/3) + 3 - P(r, 3, 2)  (~ r/6, linear growth!)
    #   Theorem 1.1 parity bound: +19 (constant!)
    #   Packing lower bound: +3 (constant!)
    f31_excess = [(math.comb(r, 2) // 3) + 3 - ((r * (r - 2)) // 6) for r in rs]
    thm11_excess = [19 for _ in rs]
    lo_excess = [3 for _ in rs]

    ax1.plot(rs, f31_excess, "--", color="#dc2626", lw=2.1,
             label=r"Unconstrained companion bound $\lfloor \binom{r}{2}/3 \rfloor + 3 - P(r,3,2) \approx r/6$")
    ax1.plot(rs, thm11_excess, "-", color="#1d4ed8", lw=2.2,
             label=r"Theorem 1.1 parity bound ($P(r,3,2) + 19$, constant $+19$)")
    ax1.plot(rs, lo_excess, "-", color="#059669", lw=2.0,
             label=r"Packing lower bound ($P(r,3,2) + 3$, constant $+3$)")
    ax1.fill_between(rs, lo_excess, thm11_excess, color="#dbeafe", alpha=0.55,
                     label=r"Pinned $[+3, +19]$ rigidity strip")
    ax1.fill_between(rs, thm11_excess, f31_excess, where=[f > 19 for f in f31_excess],
                     color="#fee2e2", alpha=0.45, label=r"Eliminated $\Theta(r)$ gap ($r \geq 100$)")
    ax1.axvline(100, color="#6b7280", ls=":", lw=1.2)
    ax1.text(104, 15.5, r"Crossover $r \geq 100$", fontsize=7.8, color="#374151", fontweight="bold")
    ax1.set_xlabel(r"Even palette size $r$", fontsize=9.5)
    ax1.set_ylabel(r"Excess above $P(r, 3, 2) = \lfloor r(r-2)/6 \rfloor$", fontsize=9.2)
    ax1.set_title(r"(a) Exact $-\frac{r}{6}$ parity drop vs. companion bound ($t = 2$, even $r$)", fontsize=9.3, fontweight="bold")
    ax1.set_ylim(0, 36)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=7.2, frameon=True)

    # Panel (b): Sharpness of the quartic (a^2 + (2c-82)a + (c+1)(c-2))^2 - 243 a^3 for c = 54, 55, 56
    as_grid = list(range(0, 221))
    scale = 1e6
    for c, col, ls, lbl in [
        (56, "#059669", "-.", r"$c = 56$ (always $> 0$, gives $+20$ at $r \equiv 4\;(\mathrm{mod}\;6)$)"),
        (55, "#1d4ed8", "-", r"$c = 55$ (min $= 5.41 \times 10^6$ at $a = 104$, uniform $+19$)"),
        (54, "#dc2626", "--", r"$c = 54$ (fails: min $= -5.92 \times 10^6$ at $a = 112$)"),
    ]:
        ys = [(((a * a + (2 * c - 82) * a + (c + 1) * (c - 2)) ** 2) - 243 * (a ** 3)) / scale for a in as_grid]
        ax2.plot(as_grid, ys, ls, color=col, lw=2.0, label=lbl)
    ax2.axhline(0.0, color="#111827", lw=1.1)
    ax2.scatter([104], [5414464 / scale], s=60, color="#facc15", edgecolor="#111827", zorder=6)
    ax2.scatter([112], [-5921648 / scale], s=60, color="#ef4444", edgecolor="#111827", zorder=6)
    ax2.set_xlabel(r"Residual parity slack $\alpha$", fontsize=9.5)
    ax2.set_ylabel(r"Quartic margin $Q_c(\alpha)$ ($\times 10^6$)", fontsize=9.2)
    ax2.set_title(r"(b) Exact sharpness of $3w \leq \alpha + 55$ (SOS quartic Lemma 3.1)", fontsize=9.5, fontweight="bold")
    ax2.set_ylim(-12, 35)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper right", fontsize=7.3, frameon=True)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig2_even_r_separation_and_quartic.png", dpi=300)
    plt.close(fig)


def fig3_verified_packings_and_general_t(fig_dir: Path, summary: dict) -> None:
    """Figure 3: Verified even-r (t=2) and odd-r (t=3) packings + general t>=3 parity drop vs additive constant."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4), dpi=300)

    # Panel (a): Verified explicit packings for t = 2 (r=4..24) and t = 3 (r=7,9,15,31)
    even_recs = summary["suite3_even_r_t2_packings_and_colorings"]["records"]
    rs2 = [d["r"] for d in even_recs]
    p2 = [d["P_exact"] for d in even_recs]
    lo2 = [d["lower_bound_R"] for d in even_recs]
    hi2 = [d["upper_bound_R"] for d in even_recs]

    ax1.plot(rs2, hi2, "-o", color="#1d4ed8", ms=4.5, lw=1.8, label=r"Theorem 1.1 upper $P(r,3,2) + 19$")
    ax1.plot(rs2, lo2, "-s", color="#059669", ms=4.5, lw=1.8, label=r"Verified packing lower $P(r,3,2) + 3$")
    ax1.fill_between(rs2, lo2, hi2, color="#d1fae5", alpha=0.50)
    # Mark residue classes mod 6
    for d in even_recs:
        if d["r"] in (4, 10, 16, 22):
            ax1.scatter([d["r"]], [d["lower_bound_R"]], s=68, marker="D", color="#f59e0b",
                        edgecolor="#111827", zorder=6)
    ax1.scatter([], [], s=55, marker="D", color="#f59e0b", edgecolor="#111827",
                label=r"$r \equiv 4\;(\mathrm{mod}\;6)$ (excess $+1$, $K_{1,3}$ leave)")
    ax1.set_xlabel(r"Even palette size $r$ ($4 \leq r \leq 24$)", fontsize=9.5)
    ax1.set_ylabel(r"Ramsey bound on $R(2K_2;\, r, 3, 2)$", fontsize=9.2)
    ax1.set_title(r"(a) Verified maximum even-$r$ packings & $K_{P+2}$ colorings", fontsize=9.5, fontweight="bold")
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=7.4, frameon=True)

    # Panel (b): t = 3 (odd r in [7..179]): second-order parity drop (1/12)*C(r,2) vs Theorem 1.3 constant +777
    rs3 = list(range(7, 180, 2))
    drop3 = [math.comb(r, 2) / 12.0 for r in rs3]
    const3 = [777.0 for _ in rs3]
    ax2.plot(rs3, drop3, "-", color="#7c3aed", lw=2.2,
             label=r"Second-order parity drop $\frac{1}{12}\binom{r}{2} = \frac{r(r-1)}{24}$")
    ax2.axhline(777.0, color="#dc2626", ls="--", lw=1.8,
                label=r"Theorem 1.3 additive constant $C_3 + 1 = 777$")
    ax2.fill_between(rs3, const3, drop3, where=[d > 777.0 for d in drop3],
                     color="#ede9fe", alpha=0.65, label=r"Net strict improvement ($r \geq 139$)")
    ax2.axvline(139, color="#6b7280", ls=":", lw=1.2)
    ax2.text(141, 610, r"$r \geq 139$", fontsize=7.8, color="#374151", fontweight="bold")
    # Highlight the 4 verified odd-r SQS-derived packings (r = 7, 9, 15, 31)
    ver_r3 = [7, 9, 15, 31]
    ver_d3 = [math.comb(r, 2) / 12.0 for r in ver_r3]
    ax2.scatter(ver_r3, ver_d3, s=55, color="#059669", edgecolor="#111827", zorder=6,
                label=r"Verified $\mathrm{SQS}(r+1)$-derived packings ($r=7,9,15,31$)")
    ax2.set_xlabel(r"Odd palette size $r$ ($t = 3, s = 4$)", fontsize=9.5)
    ax2.set_ylabel(r"Second-order drop / additive constant", fontsize=9.2)
    ax2.set_title(r"(b) $t = 3$ quadratic parity drop $\frac{1}{12}\binom{r}{2}$ vs. $C_3 + 1 = 777$", fontsize=9.5, fontweight="bold")
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", fontsize=7.2, frameon=True)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig3_verified_packings_and_t3_drop.png", dpi=300)
    plt.close(fig)


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    summary = json.loads((root / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    fig1_parity_mechanism(fig_dir)
    fig2_even_r_separation(fig_dir, summary)
    fig3_verified_packings_and_general_t(fig_dir, summary)
    print("All 3 F32 publication figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
