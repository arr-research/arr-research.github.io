"""Generate 3 publication-grade 300-DPI figures for Frontier F27
(ARR-2026-4ZFPQVH4AF96180M).
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def v2(n: int) -> int:
    c = 0
    while n > 0 and n % 2 == 0:
        n //= 2
        c += 1
    return c


def fig1_k2m_bounds(fig_dir: Path) -> None:
    ms = list(range(2, 23))
    hmss_lo = [max(3, 1 + math.ceil(m / 2)) for m in ms]
    hmss_hi = [2 + m - 1 - (m // 3) for m in ms]
    gm_hi = [m + 2 for m in ms]
    our_hi = [2 + (m // 2) for m in ms]
    our_lo = [
        (m + 2) // 2 + 1 if (m >= 6 and m % 4 == 2) else max(3, 1 + math.ceil(m / 2))
        for m in ms
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.5), dpi=300)

    # Panel (a): Full comparison of bounds
    ax1.plot(ms, gm_hi, "--", color="#9ca3af", lw=1.6, label=r"Grace--Mudrock (2026): $\Delta + \mathrm{col} - 1 = m + 2$")
    ax1.plot(ms, hmss_hi, "-s", color="#dc2626", lw=1.8, ms=4.5, label=r"MHSS (2021) upper: $m + 1 - \lfloor m/3 \rfloor$")
    ax1.fill_between(ms, our_lo, our_hi, color="#93c5fd", alpha=0.45, label=r"New tight band (Thms. 1.1--1.2)")
    ax1.plot(ms, our_hi, "-o", color="#1d4ed8", lw=2.2, ms=5, label=r"New upper (Thm. 1.2): $2 + \lfloor m/2 \rfloor$")
    ax1.plot(ms, hmss_lo, ":^", color="#6b7280", lw=1.6, ms=4.5, label=r"MHSS (2021) lower: $\max\{3, 1 + \lceil m/2 \rceil\}$")

    # Highlight strict +1 jumps at m = 6, 10, 14, 18, 22
    jump_m = [m for m in ms if m >= 6 and m % 4 == 2]
    jump_v = [2 + m // 2 for m in jump_m]
    ax1.scatter(jump_m, jump_v, s=85, color="#f59e0b", edgecolor="#78350f", lw=1.2, zorder=6,
                label=r"Exact pinch jumps ($m \equiv 2\;\mathrm{mod}\;4$, Thm. 1.1)")

    ax1.set_xlabel(r"Part size $m$ in $K_{2, m}$", fontsize=10.5)
    ax1.set_ylabel(r"Proportional choice number $\chi_{pc}(K_{2, m})$", fontsize=10.5)
    ax1.set_title(r"(a) Closing the $\Theta(m)$ gap on $K_{2, m}$ ($2 \leq m \leq 22$)", fontsize=11, fontweight="bold")
    ax1.set_xticks(range(2, 23, 2))
    ax1.set_ylim(2.2, 24.5)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, framealpha=0.95)

    # Panel (b): Zoomed residual (chi_pc - (1 + ceil(m/2))) showing mod-4 exactness
    res_hmss_hi = [h - l for h, l in zip(hmss_hi, hmss_lo)]
    res_our_hi = [h - l for h, l in zip(our_hi, hmss_lo)]
    res_our_lo = [nl - l for nl, l in zip(our_lo, hmss_lo)]

    ax2.plot(ms, res_hmss_hi, "-s", color="#dc2626", lw=1.8, ms=4.5, label=r"MHSS gap: $(m+1-\lfloor m/3\rfloor) - \mathrm{LB}_{\mathrm{MHSS}}$")
    ax2.bar([m for m in ms if m % 4 != 0], [r for m, r in zip(ms, res_our_lo) if m % 4 != 0],
            width=0.55, color="#f59e0b", edgecolor="#78350f", alpha=0.85,
            label=r"Pinned exact value ($m \not\equiv 0\;\mathrm{mod}\;4$, $75\%$ of $m$)")
    for m, lo, hi in zip(ms, res_our_lo, res_our_hi):
        if m % 4 == 0:
            ax2.plot([m, m], [lo, hi], color="#1d4ed8", lw=3.0, solid_capstyle="round")
            ax2.scatter([m, m], [lo, hi], color="#1d4ed8", s=26, zorder=5)
    ax2.plot([], [], color="#1d4ed8", lw=3.0, label=r"Remaining $\leq 1$ window ($m \equiv 0\;\mathrm{mod}\;4$)")

    ax2.annotate(r"$K_{2,6}$: exact $\chi_{pc} = 5$" + "\n(beats MHSS LB = 4)",
                 xy=(6, 1.0), xytext=(8.2, 2.35),
                 arrowprops=dict(arrowstyle="->", color="#78350f", lw=1.2),
                 fontsize=8.5, bbox=dict(boxstyle="round,pad=0.3", fc="#fef3c7", ec="#d97706"))

    ax2.set_xlabel(r"Part size $m$ in $K_{2, m}$", fontsize=10.5)
    ax2.set_ylabel(r"Excess above $\mathrm{LB}_{\mathrm{MHSS}} = \max\{3, 1 + \lceil m/2 \rceil\}$", fontsize=10.0)
    ax2.set_title(r"(b) Mod-$4$ exactness spectrum and linear gap collapse", fontsize=11, fontweight="bold")
    ax2.set_xticks(range(2, 23, 2))
    ax2.set_ylim(-0.3, 5.2)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", fontsize=8.0, frameon=True, framealpha=0.95)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig1_k2m_bounds_and_exact_values.png", dpi=300)
    plt.close(fig)


def fig2_2adic_pinch(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.6), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Panel (a): Even-pair (a, b) grid 2 <= a < b <= 24 colored by v2(a) == v2(b)
    evens = list(range(2, 26, 2))
    idx_map = {v: i for i, v in enumerate(evens)}
    colors_v2 = {1: "#f59e0b", 2: "#2563eb", 3: "#10b981"}
    labels_v2 = {
        1: r"$v_2(a) = v_2(b) = 1$ ($a, b \equiv 2\;\mathrm{mod}\;4$)",
        2: r"$v_2(a) = v_2(b) = 2$ ($a, b \equiv 4\;\mathrm{mod}\;8$)",
        3: r"$v_2(a) = v_2(b) = 3$ ($a, b \equiv 8\;\mathrm{mod}\;16$)",
    }

    for a in evens:
        for b in evens:
            ia, ib = idx_map[a], idx_map[b]
            if a >= b:
                rect = patches.Rectangle((ib - 0.48, ia - 0.48), 0.96, 0.96, facecolor="#f3f4f6", edgecolor="#e5e7eb", lw=0.6)
                ax1.add_patch(rect)
            else:
                va, vb = v2(a), v2(b)
                if va == vb:
                    fc = colors_v2.get(va, "#8b5cf6")
                    rect = patches.Rectangle((ib - 0.46, ia - 0.46), 0.92, 0.92, facecolor=fc, edgecolor="#1f2937", lw=0.8)
                    ax1.add_patch(rect)
                    ax1.text(ib, ia, f"{(a+b)//2 + 1}", ha="center", va="center", fontsize=6.5, color="white", fontweight="bold")
                else:
                    rect = patches.Rectangle((ib - 0.46, ia - 0.46), 0.92, 0.92, facecolor="#ffffff", edgecolor="#d1d5db", lw=0.6)
                    ax1.add_patch(rect)

    ax1.set_xlim(-0.5, len(evens) - 0.5)
    ax1.set_ylim(-0.5, len(evens) - 0.5)
    ax1.set_xticks(range(len(evens)))
    ax1.set_xticklabels(evens, fontsize=8.5)
    ax1.set_yticks(range(len(evens)))
    ax1.set_yticklabels(evens, fontsize=8.5)
    ax1.set_xlabel(r"Larger even part $b$ in $K_{a, b}$", fontsize=10.5)
    ax1.set_ylabel(r"Smaller even part $a$ in $K_{a, b}$", fontsize=10.5)
    ax1.set_title(r"(a) Equal-2-valuation pinch family ($2 \leq a < b \leq 24$; cell = $\frac{a+b}{2}+1$)", fontsize=10.2, fontweight="bold")
    legend_handles = [
        patches.Patch(facecolor=colors_v2[r], edgecolor="#1f2937", label=labels_v2[r])
        for r in (1, 2, 3)
    ]
    legend_handles.append(patches.Patch(facecolor="#ffffff", edgecolor="#d1d5db", label=r"$v_2(a) \neq v_2(b)$ (no $U_2$-pinch)"))
    ax1.legend(handles=legend_handles, loc="upper left", fontsize=7.6, frameon=True, framealpha=0.96)

    # Panel (b): Pinch barrier for K_{6, 10} (k=8, q=4, j0=2, p=5) and K_{2, 6} (k=4, q=2, j0=1, p=3)
    js = [0, 1, 2, 3]
    b_val = 10
    demands = [2 * (4 - j) + 5 for j in js]  # 13, 11, 9, 7
    bar_cols = ["#dc2626" if d > b_val else "#2563eb" for d in demands]
    bars = ax2.bar(js, demands, width=0.58, color=bar_cols, edgecolor="#111827", lw=1.0, alpha=0.88)
    ax2.axhline(b_val, color="#111827", ls="--", lw=1.8, label=r"Exact part size $b = 10$ (impossible to hit!)")
    for x, d in zip(js, demands):
        if d > b_val:
            ax2.text(x, d + 0.35, f"{d} > 10\n(Cond. L fail)", ha="center", va="bottom",
                     fontsize=7.8, fontweight="bold", color="#991b1b")
        else:
            ax2.text(x, d - 1.65, f"{d} < 10\n(Cond. U fail)", ha="center", va="center",
                     fontsize=6.9, fontweight="bold", color="white")

    ax2.set_xticks(js)
    ax2.set_xticklabels([f"j = {j}" for j in js], fontsize=9.5)
    ax2.set_xlabel(r"Number $j$ of $U_2$-colors assigned to part $A$ ($|A| = 6$, $k = 8$)", fontsize=9.8)
    ax2.set_ylabel(r"Forced color slots $2(q - j) + p$ on part $B$", fontsize=10.0)
    ax2.set_title(r"(b) Pinch jump across $b = 10$ on $K_{6, 10}$ ($q = 4, j_0 = 2, p = 5$)", fontsize=10.2, fontweight="bold")
    ax2.set_ylim(0, 15.6)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper right", fontsize=8.3, frameon=True, framealpha=0.95)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig2_2adic_pinch_heatmap.png", dpi=300)
    plt.close(fig)


def fig3_alternating_shift(fig_dir: Path, summary_path: Path) -> None:
    data = json.loads(summary_path.read_text(encoding="utf-8"))
    breakdown = data["theorem_1_2_step_breakdown"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.5), dpi=300, gridspec_kw={"width_ratios": [1.1, 1.0]})

    # Panel (a): Clean schematic of the 3-way partition B = T1 u U u B_free & Disjoint Double Shift
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.2)
    ax1.axis("off")
    ax1.set_title(r"(a) Three-way partition $B = T_1 \sqcup U \sqcup B_{\mathrm{free}}$ & disjoint shift (Thm. 1.2)",
                  fontsize=10.2, fontweight="bold", pad=8)

    # Part A box
    ax1.add_patch(patches.FancyBboxPatch((0.4, 4.3), 9.2, 1.4, boxstyle="round,pad=0.15",
                                         fc="#eff6ff", ec="#1d4ed8", lw=1.4))
    ax1.text(0.7, 5.42, r"Part $A = \{u_1, u_2\}$", fontsize=9.5, fontweight="bold", color="#1e3a8a")
    ax1.add_patch(patches.Circle((2.6, 4.85), 0.36, fc="#fee2e2", ec="#dc2626", lw=1.4))
    ax1.text(2.6, 4.85, r"$u_1: c_1$", ha="center", va="center", fontsize=8.5, fontweight="bold")
    ax1.add_patch(patches.Circle((7.4, 4.85), 0.36, fc="#dcfce7", ec="#16a34a", lw=1.4))
    ax1.text(7.4, 4.85, r"$u_2: c_2$", ha="center", va="center", fontsize=8.5, fontweight="bold")

    # U box (left, directly beneath u1 — zero crossing arrows!)
    ax1.add_patch(patches.FancyBboxPatch((0.4, 0.5), 2.9, 2.8, boxstyle="round,pad=0.15",
                                         fc="#ede9fe", ec="#7c3aed", lw=1.3))
    ax1.text(1.85, 3.05, r"$U = S \setminus T_1$", ha="center", fontsize=9.0, fontweight="bold", color="#5b21b6")
    ax1.text(1.85, 2.65, r"$N_U(c_1) = \emptyset$, $|U| \geq u_1' + u_2'$", ha="center", fontsize=7.6, color="#4c1d95")
    ax1.text(1.85, 1.85, r"$z \to \dots \to x_r \to c_2$ ($P_U$)", ha="center", fontsize=8.2,
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#7c3aed"))
    ax1.text(1.85, 0.95, r"$f(z) = c^* \in L(u_1)$", ha="center", fontsize=7.6, color="#4c1d95")

    # T1 box (middle, beneath u2 — disjoint shift path P_T!)
    ax1.add_patch(patches.FancyBboxPatch((3.65, 0.5), 2.9, 2.8, boxstyle="round,pad=0.15",
                                         fc="#fef3c7", ec="#d97706", lw=1.3))
    ax1.text(5.1, 3.05, r"$T_1 \subseteq S$", ha="center", fontsize=9.0, fontweight="bold", color="#92400e")
    ax1.text(5.1, 2.65, r"reaches $N_S(c_1)$; $w_1 \in T_1$", ha="center", fontsize=7.6, color="#78350f")
    ax1.text(5.1, 1.85, r"$y \to \dots \to y_q \to c_1$ ($P_T$)", ha="center", fontsize=8.2,
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#d97706"))
    ax1.text(5.1, 0.95, r"$f(y) = c^{**} \in L(u_2)$", ha="center", fontsize=7.6, color="#78350f")

    # B_free box
    ax1.add_patch(patches.FancyBboxPatch((6.9, 0.5), 2.7, 2.8, boxstyle="round,pad=0.15",
                                         fc="#ecfdf5", ec="#059669", lw=1.3))
    ax1.text(8.25, 3.05, r"$B_{\mathrm{free}} = B \setminus S$", ha="center", fontsize=9.0, fontweight="bold", color="#065f46")
    ax1.text(8.25, 2.60, r"reaches unused $c''$", ha="center", fontsize=7.6, color="#065f46")
    ax1.text(8.25, 1.80, r"No unsat. singletons:" + "\n" + r"$2k - 2 > 2k - 3 = |B|$",
             ha="center", fontsize=7.4, bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#059669"))
    ax1.text(8.25, 0.95, r"forces $d_f(c)=2$ outside $U$", ha="center", fontsize=7.4, color="#065f46")

    # Clean non-crossing arrows for the disjoint double shift
    ax1.annotate("", xy=(2.05, 3.45), xytext=(2.48, 4.46),
                 arrowprops=dict(arrowstyle="->", color="#7c3aed", lw=1.7, ls="-"))
    ax1.text(1.15, 3.92, r"$u_1 \to c^*$", fontsize=8.2, color="#5b21b6", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="#7c3aed", lw=0.7))
    ax1.annotate("", xy=(5.35, 3.45), xytext=(7.08, 4.55),
                 arrowprops=dict(arrowstyle="->", color="#d97706", lw=1.7, ls="--"))
    ax1.text(6.65, 3.90, r"$u_2 \to c^{**}$", fontsize=8.2, color="#92400e", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="#d97706", lw=0.7))

    # Panel (b): Empirical step breakdown across 5,000 verified K_{2, 2k-3} instances
    ks = [3, 4, 5, 6, 7]
    labels = [f"$K_{{2,{2*k-3}}}$\n($k={k}$)" for k in ks]
    init0 = []
    evac_w = []
    move_u = []
    deep = []
    for k in ks:
        d = breakdown[f"K_2_{2*k-3}_k{k}"]
        c0 = d.get("init_0", 0)
        c1 = sum(v for tag, v in d.items() if tag != "init_0" and "M1_evac_w" in tag and "M2_" not in tag and "M3_" not in tag and "M5" not in tag)
        c2 = sum(v for tag, v in d.items() if ("M2_" in tag or "M3_" in tag) and "M5" not in tag)
        c3 = sum(v for tag, v in d.items() if "M5" in tag)
        init0.append(c0)
        evac_w.append(c1)
        move_u.append(c2)
        deep.append(c3)

    x = list(range(len(ks)))
    b1 = [a + b for a, b in zip(init0, evac_w)]
    b2 = [a + b for a, b in zip(b1, move_u)]
    ax2.bar(x, init0, width=0.55, color="#10b981", edgecolor="#111827", lw=0.7, label=r"Initial $\kappa(f)=0$ (zero shifts)")
    ax2.bar(x, evac_w, bottom=init0, width=0.55, color="#3b82f6", edgecolor="#111827", lw=0.7, label=r"Step 2: $B_{\mathrm{free}}$-evacuation of $w_i$")
    ax2.bar(x, move_u, bottom=b1, width=0.55, color="#f59e0b", edgecolor="#111827", lw=0.7, label=r"Steps 3--4: $u_1/u_2$ shift + $P_{w_1}$")
    ax2.bar(x, deep, bottom=b2, width=0.55, color="#7c3aed", edgecolor="#111827", lw=0.7, label=r"Step 5: $T_1 / (U \sqcup T_1)$ shift")

    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=9.0)
    ax2.set_ylabel("Verified instances (out of 1,000 per $k$)", fontsize=9.8)
    ax2.set_title(r"(b) Constructive resolution breakdown ($5{,}000 / 5{,}000$ valid)", fontsize=10.2, fontweight="bold")
    ax2.set_ylim(0, 1180)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper right", fontsize=7.6, frameon=True, framealpha=0.95)

    plt.tight_layout()
    plt.savefig(fig_dir / "fig3_alternating_shift_architecture.png", dpi=300)
    plt.close(fig)


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    summary_path = root / "data" / "verification_summary.json"
    fig1_k2m_bounds(fig_dir)
    fig2_2adic_pinch(fig_dir)
    fig3_alternating_shift(fig_dir, summary_path)
    print("All 3 F27 publication figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
