"""Generate 3 publication-grade 300-DPI figures for Frontier F29
(ARR-2026-5CHB287HSE8VCSWD).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def fig1_complete_staircase(fig_dir: Path) -> None:
    """Plot the COMPLETE exact staircase chi_pc(K_{2, m}) for m = 1..20 vs prior bounds."""
    fig, ax = plt.subplots(figsize=(11.2, 4.6), dpi=300)

    ms = list(range(1, 21))
    mhss_lb = [2 if m == 1 else max(3, (m + 1) // 2 + 1) for m in ms]
    mhss_ub = [2 if m == 1 else 2 + m - 1 - (m // 3) for m in ms]
    f27_ub = [2 if m == 1 else 2 + (m // 2) for m in ms]
    exact = [2 if m == 1 else (m + 1) // 2 + 1 + (1 if m % 4 == 2 else 0) for m in ms]

    # Shaded prior gap (MHSS 2021)
    ax.fill_between(ms, mhss_lb, mhss_ub, color="#fee2e2", alpha=0.55,
                    label=r"Mudrock et al. (2021) unresolved gap $[\max\{3, 1+\lceil m/2\rceil\},\, m+1-\lfloor m/3\rfloor]$")
    ax.plot(ms, mhss_ub, linestyle="--", color="#dc2626", lw=1.4, label=r"MHSS (2021) upper bound $m + 1 - \lfloor m/3 \rfloor$")
    ax.plot(ms, mhss_lb, linestyle=":", color="#6b7280", lw=1.5, label=r"MHSS (2021) lower bound $\max\{3, 1 + \lceil m/2 \rceil\}$")

    # Highlight the newly settled m = 4r points vs F27 upper bound
    m4r = [m for m in ms if m % 4 == 0]
    y4r_f27 = [2 + m // 2 for m in m4r]
    y4r_new = [m // 2 + 1 for m in m4r]
    for m, y1, y2 in zip(m4r, y4r_f27, y4r_new):
        ax.annotate("", xy=(m, y2 + 0.12), xytext=(m, y1 - 0.08),
                    arrowprops=dict(arrowstyle="->", color="#059669", lw=1.8))

    ax.scatter(m4r, y4r_f27, s=46, facecolors="white", edgecolors="#d97706", linewidths=1.5, zorder=5,
               label=r"F27 upper bound $2r+2$ on $m = 4r$ (closed downward by Theorem 1.1)")

    # Exact closed-form staircase
    ax.step(ms, exact, where="mid", color="#1d4ed8", lw=2.2, zorder=4,
            label=r"Exact $\chi_{pc}(K_{2,m}) = \lceil m/2 \rceil + 1 + \mathbf{1}_{m \equiv 2\ (\mathrm{mod}\;4)}$ ($m \geq 2$, Corollary 1.2)")

    # Distinct markers by mod 4 class (m = 2 matches MHSS lower bound max{3, 2} = 3; 2-adic pinch jumps start at m = 6)
    m_mod2_pinch = [m for m in ms if m >= 6 and m % 4 == 2]
    m_other = [m for m in ms if m in (1, 2) or (m >= 3 and m % 4 not in (0, 2))]
    ax.scatter(m4r, y4r_new, s=75, color="#059669", edgecolor="#111827", lw=0.9, zorder=6,
               label=r"Newly settled $m = 4r$: $\chi_{pc}(K_{2,4r}) = 2r + 1$ (Theorem 1.1)")
    ax.scatter(m_mod2_pinch, [exact[m - 1] for m in m_mod2_pinch], s=65, marker="D", color="#dc2626", edgecolor="#111827", lw=0.8, zorder=6,
               label=r"2-adic pinch jumps $m \equiv 2\ (\mathrm{mod}\;4)$, $m \geq 6$: $+1$ above MHSS (2021)")
    ax.scatter(m_other, [exact[m - 1] for m in m_other], s=48, color="#1d4ed8", edgecolor="#111827", lw=0.7, zorder=6,
               label=r"Prior exact values matching MHSS lower bound ($m \in \{1, 2\}$ and $m$ odd)")

    ax.set_xticks(ms)
    ax.set_xlabel(r"Part size $m$ in $K_{2, m}$", fontsize=10.5)
    ax.set_ylabel(r"Proportional choice number $\chi_{pc}(K_{2, m})$", fontsize=10.5)
    ax.set_title(r"Complete determination of $\chi_{pc}(K_{2, m})$ for all $m \geq 1$: period-$4$ staircase (Theorem 1.1 & Corollary 1.2)",
                 fontsize=10.8, fontweight="bold")
    ax.set_ylim(1.2, 16.5)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="upper left", fontsize=7.9, frameon=True, framealpha=0.96)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig1_complete_k2m_staircase.png", dpi=300)
    plt.close(fig)


def fig2_odd_even_parity_dichotomy(fig_dir: Path, summary: dict) -> None:
    """Visualize the sharp odd-k vs even-k parity obstruction dichotomy on K_{2, 2k-2} (k = 3..10)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.5), dpi=300, gridspec_kw={"width_ratios": [1.05, 1.1]})

    # Panel (a): Rigid-demand obstruction count across k = 3..10
    ks = list(range(3, 11))
    obs_counts = [summary["rigid_pinch_audit_k3_to_k10"][str(k)]["obstruction_profiles"] for k in ks]
    colors = ["#059669" if k % 2 == 1 else "#dc2626" for k in ks]
    bars = ax1.bar(ks, obs_counts, width=0.62, color=colors, edgecolor="#111827", lw=0.9)
    for b, k, c in zip(bars, ks, obs_counts):
        lbl = "0\n(odd $k$)" if c == 0 else f"{c}\n($q={k//2}$)"
        ax1.text(b.get_x() + b.get_width() / 2, c + 0.18, lbl, ha="center", va="bottom",
                 fontsize=7.6, fontweight="bold", color="#065f46" if c == 0 else "#991b1b")
    ax1.set_xticks(ks)
    ax1.set_xticklabels([f"$k={k}$\n($m={2*k-2}$)" for k in ks], fontsize=7.8)
    ax1.set_ylabel(r"Rigid-demand parity-pinch profiles on $K_{2, 2k-2}$", fontsize=9.8)
    ax1.set_title(r"(a) Rigid-demand parity-pinch audit: obstructions occur iff $k$ is even ($q = k/2$)", fontsize=9.6, fontweight="bold")
    ax1.set_ylim(0, max(obs_counts) + 1.5)
    ax1.grid(True, axis="y", linestyle=":", alpha=0.5)

    # Panel (b): Move activation counts across 6,000 constructive instances on K_{2, 4r}
    mt = summary["move_totals"]
    keys = [
        ("Init_zero_conflict", "Flow init\n($\\kappa=0$)"),
        ("M0a_double_A_preserve", "M0a\n(double $A$)"),
        ("M0c_push_ci_to_B", "M0c\n(push $c_i$)"),
        ("M0b_double_A_free", "M0b\n(double+free)"),
        ("M0e_slack_drop_push", "M0e\n(slack drop)"),
        ("M0d_3cycle_swap", "M0d\n(3-cycle)"),
        ("M0g_shift_A_unused", "M0g / M2a\n/ M1"),
    ]
    vals = [
        mt.get("Init_zero_conflict", 0),
        mt.get("M0a_double_A_preserve", 0),
        mt.get("M0c_push_ci_to_B", 0),
        mt.get("M0b_double_A_free", 0),
        mt.get("M0e_slack_drop_push", 0),
        mt.get("M0d_3cycle_swap", 0),
        mt.get("M0g_shift_A_unused", 0) + mt.get("M2a_unused_A", 0) + mt.get("M1_free_shift", 0),
    ]
    bcols = ["#2563eb", "#10b981", "#7c3aed", "#0ea5e9", "#f59e0b", "#ec4899", "#64748b"]
    xb = list(range(len(vals)))
    bars2 = ax2.bar(xb, vals, width=0.62, color=bcols, edgecolor="#111827", lw=0.9)
    ax2.set_yscale("log")
    for b, v in zip(bars2, vals):
        ax2.text(b.get_x() + b.get_width() / 2, v * 1.18, f"{v:,}", ha="center", va="bottom",
                 fontsize=8.2, fontweight="bold", color="#111827")
    ax2.set_xticks(xb)
    ax2.set_xticklabels([lbl for _, lbl in keys], fontsize=7.4)
    ax2.set_ylabel("Move invocations (log scale, $6{,}000$ runs)", fontsize=9.6)
    ax2.set_title(r"(b) Constructive move distribution on $K_{2, 4r}$ ($r=1..4$, $0$ failures)", fontsize=10.0, fontweight="bold")
    ax2.set_ylim(1, max(vals) * 3.0)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig3_parity_dichotomy_and_moves.png", dpi=300)
    plt.close(fig)


def fig3_proof_architecture(fig_dir: Path) -> None:
    """Diagram of the 3-step Odd-k Universal-Parity Alternating-Shift proof architecture."""
    fig, ax = plt.subplots(figsize=(11.6, 4.8), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.4)
    ax.axis("off")
    ax.set_title(r"Proof Architecture of Theorem 1.1: $K_{2, 2k-2}$ is Proportionally $k$-Choosable for Every Odd $k \geq 3$",
                 fontsize=10.8, fontweight="bold", pad=8)

    # Top box: Initialization
    ax.add_patch(patches.FancyBboxPatch((2.4, 5.15), 7.2, 0.95, boxstyle="round,pad=0.10", fc="#eff6ff", ec="#1d4ed8", lw=1.5))
    ax.text(6.0, 5.78, r"Initialization: Integral Circulation $f$ on $\overline{K}_{2k}$ Minimizing Conflict Count $\kappa(f) \in \{0, 1, 2\}$",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color="#111827")
    ax.text(6.0, 5.38, r"$|V| = 2k \Rightarrow \ell_L(c) \in \{0,1,2\},\; u_L(c) \in \{1,2\}$, and $\ell_L(c) = 2 \Leftrightarrow \eta_L(c) = 2k$ (universal color)",
            ha="center", va="center", fontsize=7.9, color="#374151")

    # Three branch columns
    cols_spec = [
        (0.3, 2.75, 3.55, 1.85, "#fef2f2", "#dc2626",
         r"Step 1: $\kappa(f) = 2$ Impossible",
         r"$\bullet$ At most one $c_i$ universal" + "\n" +
         r"$\bullet$ $|S| \geq k \Rightarrow |\mathcal{B}_{\mathrm{free}}| \leq k-2$" + "\n" +
         r"  (no unsaturated singletons!)" + "\n" +
         r"$\bullet$ Case 1A: forces $\eta(c_1)=2k$" + "\n" +
         r"$\bullet$ Case 1B: $|S| \geq 2k > 2k-2$"),
        (4.22, 2.75, 3.55, 1.85, "#fef3c7", "#d97706",
         r"Step 2 (Case 2A): $\kappa=1$, $\ell_L(c_1)=2$",
         r"$\bullet$ $c_1$ universal ($N_B(c_1) = B$)" + "\n" +
         r"$\bullet$ M0c forbids singletons in $L(u_1)$" + "\n" +
         r"$\bullet$ M0e forces $d_f(c) = \ell_L(c)$ on $B$" + "\n" +
         r"$\bullet$ Slot LB + Master Eq $\Rightarrow$" + "\n" +
         r"  $2q' = k - 2$ (IMPOSSIBLE, odd $k$!)"),
        (8.15, 2.75, 3.55, 1.85, "#ede9fe", "#7c3aed",
         r"Step 3 (Case 2B): $\kappa=1$, $\ell_L(c_1) \leq 1$",
         r"$\bullet$ Subcase 3.1 ($|S|=|\mathcal{B}_{\mathrm{free}}|=k-1$):" + "\n" +
         r"  M0d + odd $k \Rightarrow k-1 \leq 2w_2' \leq k-2$" + "\n" +
         r"$\bullet$ $N_{S_1}(c_2) = \emptyset$: forces $\eta(c_1)=2k$" + "\n" +
         r"$\bullet$ Subcase 5a: $|U|=1 < k-1$" + "\n" +
         r"$\bullet$ Subcase 5b: $\Delta_U=0 \Rightarrow |S_1|+|U| \geq 2k$"),
    ]
    for x, y, w, h, fc, ec, title, body in cols_spec:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.10", fc=fc, ec=ec, lw=1.4))
        ax.text(x + w / 2, y + h - 0.24, title, ha="center", va="center", fontsize=8.4, fontweight="bold", color=ec)
        ax.text(x + 0.16, y + h - 1.08, body, ha="left", va="center", fontsize=7.55, color="#1f2937", linespacing=1.32)

    # Arrows from top to 3 columns
    for tx in (2.08, 6.0, 9.92):
        ax.annotate("", xy=(tx, 4.72), xytext=(6.0, 5.08),
                    arrowprops=dict(arrowstyle="->", color="#4b5563", lw=1.5))

    # Bottom conclusion box
    ax.add_patch(patches.FancyBboxPatch((1.3, 0.35), 9.4, 1.65, boxstyle="round,pad=0.10", fc="#ecfdf5", ec="#059669", lw=1.6))
    ax.text(6.0, 1.62, r"Conclusion: $\kappa(f) = 0$ Always $\Rightarrow K_{2, 4r}$ is Proportionally $(2r+1)$-Choosable ($\forall\, r \geq 1$)",
            ha="center", va="center", fontsize=9.0, fontweight="bold", color="#065f46")
    ax.text(6.0, 1.12, r"Combined with Kaul et al. (2019/2020), Mudrock et al. (2021) & Eriksson (2026, F27): $\chi_{pc}(K_{2, 1}) = 2$, and for $m \geq 2$,",
            ha="center", va="center", fontsize=7.9, color="#1f2937")
    ax.text(6.0, 0.65, r"$\chi_{pc}(K_{2, m}) = \lceil m/2 \rceil + 1 + \mathbf{1}_{m \equiv 2\ (\mathrm{mod}\;4)}$  (100% of all $m \geq 1$ completely determined!)",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color="#111827")

    for sx in (2.08, 6.0, 9.92):
        ax.annotate("", xy=(6.0, 2.12), xytext=(sx, 2.64),
                    arrowprops=dict(arrowstyle="->", color="#059669", lw=1.5))

    plt.tight_layout()
    plt.savefig(fig_dir / "fig2_proof_architecture.png", dpi=300)
    plt.close(fig)


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    summary = json.loads((root / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    fig1_complete_staircase(fig_dir)
    fig2_odd_even_parity_dichotomy(fig_dir, summary)
    fig3_proof_architecture(fig_dir)
    print("All 3 F29 publication figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
