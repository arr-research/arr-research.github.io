#!/usr/bin/env python3
"""Generate 3 publication-grade 300-DPI figures for Frontier F30
(ARR-2026-54S4DN3GFX947RB8), aligned 1-to-1 with PDF Figure numbering (Figs. 1-3).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def fig1_proof_architecture(fig_dir: Path) -> None:
    """Figure 1: Complete 3-regime constructive proof architecture & 4 exact necessary conditions."""
    fig, ax = plt.subplots(figsize=(11.6, 4.9), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.6)
    ax.axis("off")
    ax.set_title(
        r"Complete Characterization of Variable-Size Even $h$-Compatible Zero-Sum Partitions (Theorem 1.1)",
        fontsize=10.8, fontweight="bold", pad=8,
    )

    # Top box: Necessary & Sufficient Conditions
    ax.add_patch(patches.FancyBboxPatch((0.6, 5.25), 10.8, 1.05, boxstyle="round,pad=0.10", fc="#eff6ff", ec="#1d4ed8", lw=1.5))
    ax.text(
        6.0, 5.95,
        r"Input: Finite Abelian $\Gamma$ ($|\Gamma| = 2n$), $h \in I(\Gamma)$, $Q = \Gamma/\langle h \rangle$, even partition $\mathbf{r}=(r_1,\dots,r_t)$ ($r_j \geq 4$, $\sum r_j = 2n$)",
        ha="center", va="center", fontsize=8.5, fontweight="bold", color="#111827",
    )
    ax.text(
        6.0, 5.52,
        r"4 Necessary & Sufficient Conditions:  (1) $|I(\Gamma)| \neq 1$   (2) $\max r_j \leq n$   (3) $\max r_j = n \Rightarrow |I(Q)| \neq 1$   (4) $n-2 \in \mathbf{r} \Rightarrow \exp(Q) > 2$",
        ha="center", va="center", fontsize=8.0, color="#1e3a8a", fontweight="bold",
    )

    # Three branch boxes
    cols = [
        (0.3, 2.55, 3.55, 2.05, "#fef2f2", "#dc2626",
         r"Case 1: $|I(Q)| = 1$ ($n \geq 6$)",
         r"$\bullet$ Condition (3) $\Rightarrow \max r_j \leq n-2$, $t \geq 3$" + "\n" +
         r"$\bullet$ Pick $u \in Q$ with $4u \neq 0$" + "\n" +
         r"$\bullet$ Seed $F(u) = \{0,e,u,e-u\}$ & $-F(u)$" + "\n" +
         r"$\bullet$ Pack $2(M-2)$ inverse pairs cyclically" + "\n" +
         r"$\bullet$ Non-bridge pair swaps $\Rightarrow H$ connected"),
        (4.22, 2.55, 3.55, 2.05, "#fef3c7", "#d97706",
         r"Case 2: $|I(Q)| \geq 3$, $\exp(Q) > 2$",
         r"$\bullet$ Pick optimal $e \in I(Q)$, build $V \ni e$, $M \geq 2K$" + "\n" +
         r"$\bullet$ All-$4$s: Hamiltonian half-coset ring" + "\n" +
         r"$\bullet$ $r_1 \geq 6$: exact quotas $L_j \leq c_j \leq U_j$" + "\n" +
         r"$\bullet$ 3-Stage merge: Stage 1 pre-swap bridge" + "\n" +
         r"  $\to$ Stage 2 $H_e$ swaps $\to$ Stage 3 pair merges"),
        (8.15, 2.55, 3.55, 2.05, "#ede9fe", "#7c3aed",
         r"Case 3: $Q \cong \mathbb{Z}_2^s$ ($\exp(Q) = 2$)",
         r"$\bullet$ Condition (4) $\Rightarrow r_j \neq 4K-2$" + "\n" +
         r"$\bullet$ Universal 4-Coset $(6,6)$-Splitting" + "\n" +
         r"  of 3 cosets ($3p \leq 2K$)" + "\n" +
         r"$\bullet$ High-Low triples + Hall Min-Cut Flow" + "\n" +
         r"$\bullet$ Non-cut-vertex $e_1$-leaf swaps $\Rightarrow H$ conn."),
    ]
    for x, y, w, h, fc, ec, title, body in cols:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.10", fc=fc, ec=ec, lw=1.4))
        ax.text(x + w / 2, y + h - 0.24, title, ha="center", va="center", fontsize=8.4, fontweight="bold", color=ec)
        ax.text(x + 0.14, y + h - 1.16, body, ha="left", va="center", fontsize=7.5, color="#1f2937", linespacing=1.32)

    for tx in (2.08, 6.0, 9.92):
        ax.annotate("", xy=(tx, 4.72), xytext=(6.0, 5.18),
                    arrowprops=dict(arrowstyle="->", color="#4b5563", lw=1.5))

    # Bottom lifting box
    ax.add_patch(patches.FancyBboxPatch((1.2, 0.35), 9.6, 1.55, boxstyle="round,pad=0.10", fc="#ecfdf5", ec="#059669", lw=1.6))
    ax.text(
        6.0, 1.52,
        r"Unified Lifting: Eulerian-Parity Lifting on a BFS Spanning Tree of $H$ (Lemma 2.2)",
        ha="center", va="center", fontsize=9.0, fontweight="bold", color="#065f46",
    )
    ax.text(
        6.0, 1.04,
        r"Connected zero-sum $2$-cover $(\bar{A}_1,\dots,\bar{A}_t)$ of $Q$ + $|I(\Gamma)| \neq 1 \Rightarrow \sum_{j=1}^t \sigma_j \equiv 0\ (\mathrm{mod}\;2)$",
        ha="center", va="center", fontsize=8.1, color="#1f2937",
    )
    ax.text(
        6.0, 0.60,
        r"Bottom-up leaf swaps $x_q \leftrightarrow x_q + h$ yield exact $h$-compatible zero-sum partition $\Gamma = A_1 \sqcup \cdots \sqcup A_t$",
        ha="center", va="center", fontsize=8.4, fontweight="bold", color="#111827",
    )

    for sx in (2.08, 6.0, 9.92):
        ax.annotate("", xy=(6.0, 2.02), xytext=(sx, 2.45),
                    arrowprops=dict(arrowstyle="->", color="#059669", lw=1.5))

    plt.tight_layout()
    plt.savefig(fig_dir / "fig1_proof_architecture.png", dpi=300)
    plt.close(fig)


def fig2_splitting_and_bridge(fig_dir: Path) -> None:
    """Figure 2: Visual schematic of the Universal 4-Coset (6,6)-Splitting Lemma & Half-Coset Bridge Lemma."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.5), dpi=300)

    # Panel (a): Universal 4-Coset (6,6)-Splitting of 3 cosets C_a, C_b, C_c in Z_2^s
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 7.2)
    ax1.axis("off")
    ax1.set_title(r"(a) Universal 4-Coset $(6,6)$-Splitting in $\mathbb{Z}_2^s$ (Lemma 5.1)", fontsize=9.8, fontweight="bold")

    coset_info = [
        (0.4, r"Coset $C_a = g_a + V$", r"$g_a,\, g_a+e_1$", r"sum $= e_1$", r"$g_a+e_2,\, g_a+e_{12}$", r"sum $= e_1$"),
        (3.6, r"Coset $C_b = g_b + V$", r"$g_b,\, g_b+e_2$", r"sum $= e_2$", r"$g_b+e_1,\, g_b+e_{12}$", r"sum $= e_2$"),
        (6.8, r"Coset $C_c = g_c + V$", r"$g_c,\, g_c+e_{12}$", r"sum $= e_{12}$", r"$g_c+e_1,\, g_c+e_2$", r"sum $= e_{12}$"),
    ]
    for x, hdr, top_el, top_s, bot_el, bot_s in coset_info:
        ax1.text(x + 1.4, 6.65, hdr, ha="center", va="center", fontsize=8.3, fontweight="bold", color="#111827")
        ax1.add_patch(patches.FancyBboxPatch((x, 4.75), 2.8, 1.45, boxstyle="round,pad=0.08", fc="#dbeafe", ec="#2563eb", lw=1.3))
        ax1.text(x + 1.4, 5.72, top_el, ha="center", va="center", fontsize=8.0, color="#1e3a8a", fontweight="bold")
        ax1.text(x + 1.4, 5.15, top_s, ha="center", va="center", fontsize=7.6, color="#2563eb")
        ax1.add_patch(patches.FancyBboxPatch((x, 2.75), 2.8, 1.45, boxstyle="round,pad=0.08", fc="#fce7f3", ec="#db2777", lw=1.3))
        ax1.text(x + 1.4, 3.72, bot_el, ha="center", va="center", fontsize=8.0, color="#831843", fontweight="bold")
        ax1.text(x + 1.4, 3.15, bot_s, ha="center", va="center", fontsize=7.6, color="#db2777")

    ax1.add_patch(patches.FancyBboxPatch((0.2, 1.38), 9.6, 0.90, boxstyle="round,pad=0.07", fc="#eff6ff", ec="#1d4ed8", lw=1.3))
    ax1.text(5.0, 1.83, r"$S_6^{(1)}$ (blue, size $6$): sum $= e_1 + e_2 + e_{12} = 0$; $e_1$-pair $\{g_a, g_a+e_1\}$",
             ha="center", va="center", fontsize=7.1, fontweight="bold", color="#1e3a8a")
    ax1.add_patch(patches.FancyBboxPatch((0.2, 0.22), 9.6, 0.90, boxstyle="round,pad=0.07", fc="#fdf2f8", ec="#be185d", lw=1.3))
    ax1.text(5.0, 0.67, r"$S_6^{(2)}$ (pink, size $6$): sum $= e_1 + e_2 + e_{12} = 0$; $e_1$-pair $\{g_a+e_2, g_a+e_{12}\}$",
             ha="center", va="center", fontsize=7.1, fontweight="bold", color="#831843")

    # Panel (b): Half-Coset Bridge Lemma (Case 2b Stage 1 pre-swap bridge)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 7.2)
    ax2.axis("off")
    ax2.set_title(r"(b) Stage 1 Pre-Swap Half-Coset Bridge (Lemma 4.3, $e = e_1 \in V$)", fontsize=9.6, fontweight="bold")

    # Before (top)
    ax2.text(5.0, 6.75, r"Before Bridge ($V_C \cap V_P = \emptyset$): Coset Pair $(u_1, u_2) \subseteq V_C$ vs. $v_0 \in V_P$ ($e_{v_0} \geq 2$)",
             ha="center", va="center", fontsize=7.6, fontweight="bold", color="#374151")
    ax2.add_patch(patches.FancyBboxPatch((0.25, 5.15), 2.55, 1.12, boxstyle="round,pad=0.08", fc="#fef3c7", ec="#d97706", lw=1.3))
    ax2.text(1.525, 5.71, r"$u_1 \in V_C$" + "\n" + r"contains $C_1 = H_a \sqcup H_b$", ha="center", va="center", fontsize=7.5, color="#92400e")
    ax2.add_patch(patches.FancyBboxPatch((3.45, 5.15), 2.55, 1.12, boxstyle="round,pad=0.08", fc="#fef3c7", ec="#d97706", lw=1.3))
    ax2.text(4.725, 5.71, r"$u_2 \in V_C$" + "\n" + r"contains $C_1 = H_a \sqcup H_b$", ha="center", va="center", fontsize=7.5, color="#92400e")
    ax2.add_patch(patches.FancyBboxPatch((6.55, 5.15), 3.20, 1.12, boxstyle="round,pad=0.08", fc="#dbeafe", ec="#2563eb", lw=1.3))
    ax2.text(8.15, 5.71, r"$v_0 \in V_P$ (pre-loaded)" + "\n" + r"$P_1=\{x,-x\},\, P_2=\{e-x,e+x\}$", ha="center", va="center", fontsize=6.9, color="#1e3a8a")
    ax2.annotate("", xy=(3.36, 5.71), xytext=(2.89, 5.71), arrowprops=dict(arrowstyle="<->", color="#d97706", lw=1.4))

    ax2.annotate("", xy=(5.0, 4.10), xytext=(5.0, 4.95), arrowprops=dict(arrowstyle="->", color="#059669", lw=2.2))
    ax2.text(7.55, 4.55, r"Single Pre-Swap Bridge ($2x \neq e$)", ha="center", va="center", fontsize=8.0, fontweight="bold", color="#059669")

    # After (bottom)
    ax2.add_patch(patches.FancyBboxPatch((0.20, 1.95), 2.70, 1.75, boxstyle="round,pad=0.08", fc="#ecfdf5", ec="#059669", lw=1.4))
    ax2.text(1.55, 2.82, r"$u_1'$ (size & sum $= 0$)" + "\n" + r"$H_a \cup \{x,\, e-x\}$" + "\n" + r"(sum $e + e = 0$)",
             ha="center", va="center", fontsize=7.4, color="#065f46", fontweight="bold")
    ax2.add_patch(patches.FancyBboxPatch((3.65, 1.95), 2.70, 1.75, boxstyle="round,pad=0.08", fc="#ecfdf5", ec="#059669", lw=1.4))
    ax2.text(5.00, 2.82, r"$v_0'$ (holds intact $C_1$)" + "\n" + r"$H_a \cup H_b = C_1$" + "\n" + r"(two $e$-pairs for Stage 2)",
             ha="center", va="center", fontsize=7.3, color="#065f46", fontweight="bold")
    ax2.add_patch(patches.FancyBboxPatch((7.10, 1.95), 2.70, 1.75, boxstyle="round,pad=0.08", fc="#ecfdf5", ec="#059669", lw=1.4))
    ax2.text(8.45, 2.82, r"$u_2'$ (size & sum $= 0$)" + "\n" + r"$H_b \cup \{-x,\, e+x\}$" + "\n" + r"(sum $e + e = 0$)",
             ha="center", va="center", fontsize=7.4, color="#065f46", fontweight="bold")

    ax2.annotate("", xy=(3.55, 2.82), xytext=(3.00, 2.82), arrowprops=dict(arrowstyle="<->", color="#059669", lw=1.6))
    ax2.annotate("", xy=(7.00, 2.82), xytext=(6.45, 2.82), arrowprops=dict(arrowstyle="<->", color="#059669", lw=1.6))
    ax2.text(5.0, 0.95,
             r"Zero intra-$V_P$ swaps needed: $v_0'$ anchors $V_C \cup \{v_0\}$ in $H_e$ (Stage 2 $e$-pair leaf swaps)," + "\n" +
             r"and every remaining pure-pair component merges via non-bridge pair swaps (Stage 3, Lemma 3.2).",
             ha="center", va="center", fontsize=7.5, color="#1f2937")

    plt.tight_layout()
    plt.savefig(fig_dir / "fig2_coset_66_splitting_and_bridge.png", dpi=300)
    plt.close(fig)


def fig3_exhaustive_atlas(fig_dir: Path, summary: dict) -> None:
    """Figure 3: Exhaustive audit across all |Gamma| <= 32 (3,089 instances) and obstruction breakdown."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})

    ex = summary["exhaustive_order_le_32"]
    per_ord = ex["per_order"]
    orders = [8, 12, 16, 20, 24, 28, 32]
    val_cnt = [per_ord[str(o)]["valid"] for o in orders]
    obs_cnt = [per_ord[str(o)]["obstructed"] for o in orders]

    x = list(range(len(orders)))
    w = 0.38
    b1 = ax1.bar([i - w / 2 for i in x], val_cnt, width=w, color="#059669", edgecolor="#111827", lw=0.8, label="Valid (100% constructively solved)")
    b2 = ax1.bar([i + w / 2 for i in x], obs_cnt, width=w, color="#dc2626", edgecolor="#111827", lw=0.8, label="Obstructed (Theorem 1.1 barriers)")
    ax1.set_yscale("log")
    for bar, v in zip(b1, val_cnt):
        ax1.text(bar.get_x() + bar.get_width() / 2, v * 1.15, f"{v:,}", ha="center", va="bottom", fontsize=7.4, fontweight="bold", color="#065f46")
    for bar, v in zip(b2, obs_cnt):
        ax1.text(bar.get_x() + bar.get_width() / 2, v * 1.15, f"{v:,}", ha="center", va="bottom", fontsize=7.4, fontweight="bold", color="#991b1b")
    ax1.set_xticks(x)
    ax1.set_xticklabels(
        [
            f"$|\\Gamma|={o}$\n({per_ord[str(o)]['partitions']} "
            + ("pt)" if per_ord[str(o)]['partitions'] == 1 else "pts)")
            for o in orders
        ],
        fontsize=7.6,
    )
    ax1.set_ylabel("Instances (log scale, $0$ failures)", fontsize=9.5)
    ax1.set_title(r"(a) Exhaustive audit across all $24$ Abelian groups $8 \leq |\Gamma| \leq 32$ ($4 \mid |\Gamma|$)", fontsize=9.5, fontweight="bold")
    ax1.set_ylim(1, max(val_cnt) * 3.8)
    ax1.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True)

    # Panel (b): Breakdown of all 3 constructive regimes + all 3 obstruction mechanisms (|Gamma| <= 32)
    cc = ex["case_counts"]
    oc = ex["obstruction_counts"]
    labels = [
        "Case 1\n($|I(Q)|=1$)",
        "Case 2\n($|I(Q)|\\geq 3$,\n$\\exp>2$)",
        "Case 3\n($Q \\cong \\mathbb{Z}_2^s$)",
        "Barrier (1)\n$|I(\\Gamma)|=1$",
        "Barrier (3)\n$r_1=n$,\n$|I(Q)|=1$",
        "Barrier (4)\n$r_j=n-2$,\n$\\exp(Q)=2$",
    ]
    vals = [
        cc["Case1_unique_inv_Q"],
        cc["Case2_multi_inv_non_elem_Q"],
        cc["Case3_elem_abelian_Q"],
        oc["unique_involution_Gamma"],
        oc["half_order_unique_involution_Q"],
        oc["elem_abelian_Q_n_minus_2_barrier"],
    ]
    cols = ["#0ea5e9", "#10b981", "#7c3aed", "#f97316", "#ef4444", "#b91c1c"]
    xb = list(range(len(vals)))
    bars2 = ax2.bar(xb, vals, width=0.62, color=cols, edgecolor="#111827", lw=0.8)
    ax2.set_yscale("log")
    for b, v in zip(bars2, vals):
        ax2.text(b.get_x() + b.get_width() / 2, v * 1.15, f"{v:,}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#111827")
    ax2.set_xticks(xb)
    ax2.set_xticklabels(labels, fontsize=7.1)
    ax2.set_ylabel("Classified instances (log scale)", fontsize=9.5)
    ax2.set_title(r"(b) Constructive regimes ($2{,}709$) vs. obstructions ($380$)", fontsize=9.8, fontweight="bold")
    ax2.set_ylim(10, max(vals) * 3.5)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig3_exhaustive_atlas_and_barriers.png", dpi=300)
    plt.close(fig)


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    summary = json.loads((root / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    fig1_proof_architecture(fig_dir)
    fig2_splitting_and_bridge(fig_dir)
    fig3_exhaustive_atlas(fig_dir, summary)
    print("All 3 F30 publication figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
