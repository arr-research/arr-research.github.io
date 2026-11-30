"""Generate 3 publication-grade 300-DPI figures for Frontier F28
(ARR-2026-5AHS2CYXRE85R99Z).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def fig1_eulerian_lift_and_k4(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.6), dpi=300, gridspec_kw={"width_ratios": [1.08, 1.0]})

    # Panel (a): Eulerian-Parity Lifting Pipeline (Lemma 2.2)
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.2)
    ax1.axis("off")
    ax1.set_title(r"(a) Eulerian-Parity Lifting (Lemma 2.2): $Q = \Gamma/\langle h\rangle \to \Gamma$",
                  fontsize=10.3, fontweight="bold", pad=8)

    boxes = [
        (0.5, 4.55, 9.0, 1.15, "#eff6ff", "#1d4ed8",
         r"1. Quotient $2$-Cover in $Q = \Gamma/\langle h\rangle$: simple zero-sum $r$-sets $B_1,\dots,B_q$",
         r"Each $y \in Q$ lies in exactly 2 distinct blocks $B_{u(y)}, B_{v(y)}$ ($|E(M)| = |Q|$ even)"),
        (0.5, 3.05, 9.0, 1.15, "#fef3c7", "#d97706",
         r"2. Lift Defects $\delta_j \in \mathbb{Z}_2$: $\sum_{y \in B_j} \sigma(y) = \delta_j h$",
         r"Global parity conservation: $\sum_j \delta_j h = 2\sum_{y \in Q} \sigma(y) = \sum_{x \in \Gamma} x - |Q|h = 0$"),
        (0.5, 1.55, 9.0, 1.15, "#ede9fe", "#7c3aed",
         r"3. Path-Flip Orientation on Incidence Multigraph $M$",
         r"Pair mismatched vertices ($\mathrm{indeg}(j) \neq \delta_j\ (\mathrm{mod}\;2)$) and flip paths (even count!)"),
        (0.5, 0.15, 9.0, 1.05, "#ecfdf5", "#059669",
         r"4. Lifted Partition $A_1 \sqcup \dots \sqcup A_q = \Gamma$ (tail $\leftarrow \sigma(y)$, head $\leftarrow \sigma(y)+h$)",
         r"Exact size $r$, automatically $h$-compatible, $\sum_{x \in A_j} x = (\delta_j + \mathrm{indeg}(j))h = 0$"),
    ]
    for x, y, w, h_box, fc, ec, t1, t2 in boxes:
        ax1.add_patch(patches.FancyBboxPatch((x, y), w, h_box, boxstyle="round,pad=0.10", fc=fc, ec=ec, lw=1.4))
        ax1.text(x + w / 2, y + h_box * 0.67, t1, ha="center", va="center", fontsize=8.4, fontweight="bold", color="#111827")
        ax1.text(x + w / 2, y + h_box * 0.27, t2, ha="center", va="center", fontsize=7.5, color="#374151")

    for y_top, y_bot in [(4.45, 4.30), (2.95, 2.80), (1.45, 1.30)]:
        ax1.annotate("", xy=(5.0, y_bot - 0.02), xytext=(5.0, y_top + 0.02),
                     arrowprops=dict(arrowstyle="->", color="#4b5563", lw=1.8))

    # Panel (b): K_4-template for Case 4 (|I(Q)| = 1, q = 2m >= 4 even)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.axis("off")
    ax2.set_title(r"(b) Case 4 $K_4$-Template ($|I(Q)|=1$, unique $e^*$, $2a \notin \{0, e^*\}$)",
                  fontsize=10.3, fontweight="bold", pad=8)

    coords = {1: (2.2, 4.7), 2: (7.8, 4.7), 3: (2.2, 1.3), 4: (7.8, 1.3)}
    # Edges of K4
    edge_specs = [
        (1, 2, "#1d4ed8", 2.4, r"$E_{12}$: $s-1$ zero-sum pairs (sum $0$)", (5.0, 5.25)),
        (3, 4, "#dc2626", 2.4, r"$E_{34}$: $\{0, e^*\} \cup (s-2)$ pairs (sum $e^*$)", (5.0, 0.72)),
        (1, 3, "#059669", 1.8, r"$E_{13}=\{a\}$", (1.05, 3.0)),
        (2, 4, "#059669", 1.8, r"$E_{24}=\{a+e^*\}$", (8.95, 3.0)),
        (1, 4, "#7c3aed", 1.8, r"$E_{14}=\{-a\}$", (3.65, 3.85)),
        (2, 3, "#d97706", 1.8, r"$E_{23}=\{-a+e^*\}$", (6.45, 3.85)),
    ]
    for u, v, col, lw, lbl, (lx, ly) in edge_specs:
        x1, y1 = coords[u]
        x2, y2 = coords[v]
        ax2.plot([x1, x2], [y1, y2], color=col, lw=lw, zorder=2)
        ax2.text(lx, ly, lbl, ha="center", va="center", fontsize=7.8, fontweight="bold", color=col,
                 bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=col, lw=0.7, alpha=0.96), zorder=5)

    vlabels = {
        1: r"$B_1$" + "\n" + r"$\Sigma=0$",
        2: r"$B_2$" + "\n" + r"$\Sigma=0$",
        3: r"$B_3$" + "\n" + r"$\Sigma=0$",
        4: r"$B_4$" + "\n" + r"$\Sigma=0$",
    }
    for v, (vx, vy) in coords.items():
        ax2.add_patch(patches.Circle((vx, vy), 0.52, fc="#f8fafc", ec="#111827", lw=1.6, zorder=4))
        ax2.text(vx, vy, vlabels[v], ha="center", va="center", fontsize=8.0, fontweight="bold", zorder=6)

    ax2.text(5.0, 2.35, r"All 4 blocks: degree $2s = r$, sum $0$;" + "\n" + r"Total edge sum $= e^*$, $4s$ elements of $Q$",
             ha="center", va="center", fontsize=7.6, color="#1f2937",
             bbox=dict(boxstyle="round,pad=0.25", fc="#f3f4f6", ec="#9ca3af", lw=0.8), zorder=5)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig1_eulerian_lift_and_k4_template.png", dpi=300)
    plt.close(fig)


def fig2_case_atlas(fig_dir: Path, summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.5), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Panel (a): Valid families and q=2 obstructions across group orders 4 <= |Gamma| <= 64 (div by 4)
    orders = [n for n in range(8, 66, 4)]
    valid_vals = [summary["order_stats"][str(n)]["valid_families"] for n in orders]
    obs_vals = [summary["order_stats"][str(n)]["q2_obstructed"] for n in orders]

    total_valid = summary["valid_families_constructively_verified"]
    total_obs = summary["q2_obstructed_families_verified"]
    x = list(range(len(orders)))
    ax1.bar(x, valid_vals, width=0.62, color="#2563eb", edgecolor="#111827", lw=0.7,
            label=rf"Constructively verified valid $(\Gamma, h, r)$ triples (${total_valid:,}$ total)")
    ax1.bar(x, obs_vals, bottom=valid_vals, width=0.62, color="#ef4444", edgecolor="#111827", lw=0.7,
            label=rf"Exact $q=2$, $|I(Q)|=1$ obstructions (${total_obs}$ total)")
    ax1.set_xticks(x)
    ax1.set_xticklabels([str(n) for n in orders], fontsize=8.2, rotation=45)
    ax1.set_xlabel(r"Group order $|\Gamma|$ (divisible by $4$, $8 \leq |\Gamma| \leq 64$)", fontsize=10.0)
    ax1.set_ylabel(r"Exhaustive unfiltered $(\Gamma, h, r)$ triples", fontsize=10.0)
    ax1.set_title(r"(a) Exhaustive unfiltered audit across all Abelian groups $|\Gamma| \leq 64$", fontsize=10.2, fontweight="bold")
    ax1.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, framealpha=0.95)

    # Panel (b): Breakdown of all constructively verified triples across Cases 1-4
    cb = summary["case_breakdown"]
    labels = [
        "Case 1a\n($|I(Q)|\\geq 3$,\n$q$ even, $4|r$)",
        "Case 1b\n($|I(Q)|\\geq 3$,\n$q$ even, $r\\equiv 2$)",
        "Case 2\n($|I(Q)|\\geq 3$,\n$q\\geq 3$ odd)",
        "Case 3\n($|I(Q)|=1$,\n$q\\geq 3$ odd)",
        "Case 4 ($K_4$)\n($|I(Q)|=1$,\n$q\\geq 4$ even)",
    ]
    vals = [
        cb["Case1_even_q_r_div4"],
        cb["Case1_even_q_r_2mod4"],
        cb["Case2_odd_q_multi_inv"],
        cb["Case3_odd_q_unique_inv"],
        cb["Case4_even_q_K4_template"],
    ]
    cols = ["#1d4ed8", "#3b82f6", "#10b981", "#f59e0b", "#7c3aed"]
    xb = list(range(len(vals)))
    bars = ax2.bar(xb, vals, width=0.58, color=cols, edgecolor="#111827", lw=0.9)
    for b, v in zip(bars, vals):
        ax2.text(b.get_x() + b.get_width() / 2, v + max(vals) * 0.02, str(v), ha="center", va="bottom",
                 fontsize=9.0, fontweight="bold", color="#111827")
    ax2.set_xticks(xb)
    ax2.set_xticklabels(labels, fontsize=7.6)
    ax2.set_ylabel(rf"Verified $(\Gamma, h, r)$ triples (${total_valid:,}$ total)", fontsize=9.8)
    ax2.set_title(r"(b) Branch distribution across all 5 proof cases ($0$ failures)", fontsize=10.2, fontweight="bold")
    ax2.set_ylim(0, max(vals) * 1.18)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig2_exhaustive_atlas_and_cases.png", dpi=300)
    plt.close(fig)


def fig3_q2_boundary_grid(fig_dir: Path) -> None:
    """Visualize the sharp q = 2 vs q >= 3 dichotomy on Z_2 x Z_{2k} (k = 2..12)."""
    fig, ax = plt.subplots(figsize=(11.4, 4.4), dpi=300)

    ks = list(range(2, 13))  # |Gamma| = 4k in {8, 12, ..., 48}
    rs = list(range(4, 26, 2))  # even r in {4, 6, ..., 24}

    # Color code for (k, r) on Gamma = Z_2 x Z_{2k}:
    # 0 = r does not divide 4k or 4k < 2r (gray)
    # 1 = exists for ALL involutions h (green, q >= 3)
    # 2 = exists ONLY for square involution h = (0, k) in 2*Gamma (amber, q = 2 and k even)
    # 3 = IMPOSSIBLE for ALL involutions h (red, q = 2 and k odd => r = 2k = 2 mod 4)
    col_map = {0: "#f3f4f6", 1: "#10b981", 2: "#f59e0b", 3: "#ef4444"}
    txt_map = {1: "ALL $h$", 2: r"$h \in 2\Gamma$", 3: "NONE"}

    for ik, k in enumerate(ks):
        n = 4 * k
        for ir, r in enumerate(rs):
            if n % r != 0 or n < 2 * r:
                code = 0
            else:
                q = n // r
                if q >= 3:
                    code = 1
                else:
                    # q == 2 => r = 2k
                    code = 2 if (k % 2 == 0) else 3
            rect = patches.Rectangle((ir - 0.46, ik - 0.46), 0.92, 0.92,
                                     facecolor=col_map[code],
                                     edgecolor="#374151" if code > 0 else "#e5e7eb",
                                     lw=0.9 if code > 0 else 0.5)
            ax.add_patch(rect)
            if code > 0:
                ax.text(ir, ik, txt_map[code], ha="center", va="center", fontsize=6.6,
                        fontweight="bold", color="white")

    ax.set_xlim(-0.5, len(rs) - 0.5)
    ax.set_ylim(-0.5, len(ks) - 0.5)
    ax.set_xticks(range(len(rs)))
    ax.set_xticklabels(rs, fontsize=8.8)
    ax.set_yticks(range(len(ks)))
    ax.set_yticklabels([f"$\\mathbb{{Z}}_2 \\times \\mathbb{{Z}}_{{{2*k}}}$ ($n={4*k}$)" for k in ks], fontsize=8.5)
    ax.set_xlabel(r"Even block size $r \geq 4$", fontsize=10.5)
    ax.set_ylabel(r"Group $\Gamma = \mathbb{Z}_2 \times \mathbb{Z}_{2k}$ ($|I(\Gamma)| = 3$)", fontsize=10.5)
    ax.set_title(r"Sharp $q = 2$ vs. $q \geq 3$ involution dichotomy on $\Gamma = \mathbb{Z}_2 \times \mathbb{Z}_{2k}$ (Theorem 1.1)",
                 fontsize=11.0, fontweight="bold")

    handles = [
        patches.Patch(facecolor="#10b981", edgecolor="#374151", label=r"$q = |\Gamma|/r \geq 3$: exists for ALL 3 involutions $h \in I(\Gamma)$"),
        patches.Patch(facecolor="#f59e0b", edgecolor="#374151", label=r"$q = 2$, $4 \mid r$: exists iff $h = (0, k) \in 2\Gamma$ ($|I(\Gamma/\langle h\rangle)| = 3$)"),
        patches.Patch(facecolor="#ef4444", edgecolor="#374151", label=r"$q = 2$, $r \equiv 2\ (\mathrm{mod}\;4)$: IMPOSSIBLE for ALL $h \in I(\Gamma)$ ($|I(Q)| = 1$)"),
        patches.Patch(facecolor="#f3f4f6", edgecolor="#e5e7eb", label=r"$r \nmid |\Gamma|$ or $|\Gamma| < 2r$"),
    ]
    ax.legend(handles=handles, loc="lower right", fontsize=8.1, frameon=True, framealpha=0.96)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig3_z2_z2k_involution_dichotomy.png", dpi=300)
    plt.close(fig)


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    summary = json.loads((root / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    fig1_eulerian_lift_and_k4(fig_dir)
    fig2_case_atlas(fig_dir, summary)
    fig3_q2_boundary_grid(fig_dir)
    print("All 3 F28 publication figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
