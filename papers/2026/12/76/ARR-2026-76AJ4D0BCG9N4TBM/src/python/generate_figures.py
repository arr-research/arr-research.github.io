#!/usr/bin/env python3
"""Generate 3 publication-grade figures (300 DPI) for Frontier F48 (ARR-2026-76AJ4D0BCG9N4TBM)."""
from __future__ import annotations

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

PROJ = Path(__file__).resolve().parent.parent.parent
FIG_DIR = PROJ / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.8,
    "ytick.labelsize": 8.8,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(10.4, 4.9))
    ax.set_xlim(0, 10.4)
    ax.set_ylim(0, 4.9)
    ax.axis("off")

    top = mpatches.FancyBboxPatch(
        (0.16, 3.74), 10.08, 0.98,
        boxstyle="round,pad=0.06,rounding_size=0.12",
        facecolor="#0f172a", edgecolor="#334155", linewidth=1.6,
    )
    ax.add_patch(top)
    ax.text(5.20, 4.40,
            "Exact Universal Metric and Kantorovich Energy Laws for the Normalized Distance Laplacian",
            ha="center", va="center", fontsize=10.6, fontweight="bold", color="white")
    ax.text(5.20, 4.00,
            r"$\mathcal{D}^{\mathcal{L}}(W) = I - T^{-1/2} W T^{-1/2}$   |   "
            r"$E_{\mathcal{D}^{\mathcal{L}}, 2}(W) = \sum_{u,v} \frac{w_{uv}^2}{t_u t_v}$   |   "
            r"$E_{\mathcal{D}^{\mathcal{L}}}(W) = \sum_{i=1}^n |\partial_i - 1|$",
            ha="center", va="center", fontsize=8.8, color="#cbd5e1")

    pillars = [
        (0.16, "#eff6ff", "#1d4ed8", "#1e3a8a",
         "Thm 1.1: Universal Metric Ceiling",
         [
             r"Triangle-ineq. triple-sum identity:",
             r"  $2 - E_{\mathcal{D}^{\mathcal{L}},2}(X,d) = \frac{1}{n}\sum \frac{d_{uv}\Delta_{uwv}}{t_u t_v} \geq 0$",
             r"Exact ceiling $E_{\mathcal{D}^{\mathcal{L}},2} \leq 2$ ($=2 \Leftrightarrow n=2$)",
             r"Universal metric energy:",
             r"  $2 \leq E_{\mathcal{D}^{\mathcal{L}}}(X,d) \leq 1 + \sqrt{n-1}$",
             r"Exact min $=2 \Leftrightarrow n_+(D) = 1$",
         ]),
        (3.56, "#f0fdf4", "#15803d", "#14532d",
         "Thm 1.2: 4-Term Kantorovich SOS",
         [
             r"No triangle inequality ($\tilde{w}_{uv} \in [1,D]$):",
             r"  $E_{\mathcal{D}^{\mathcal{L}},2}$ $= \frac{(D+1)^2}{4D} + D\sum \tilde{t}_u^{-2} - D(S-\frac{D+1}{2D})^2$",
             r"    $- \frac{D+1}{2}\sum \tilde{w}_{uv}(\frac{1}{\tilde{t}_u}-\frac{1}{\tilde{t}_v})^2 - \sum \frac{(D-\tilde{w})(\tilde{w}-1)}{\tilde{t}_u \tilde{t}_v}$",
             r"At $D=2$: $E_{\mathcal{D}^{\mathcal{L}},2}$ $\leq \frac{9}{8} + \frac{2n}{(n-1)^2}$",
             r"  $E_{\mathcal{D}^{\mathcal{L}}} \leq \frac{1}{2\sqrt{2}}\sqrt{n} + O(1)$",
             r"Phase transition at $D^* = 3 + 2\sqrt{2}$",
         ]),
        (6.96, "#faf5ff", "#7e22ce", "#581c87",
         "Thms 1.3 & 1.4: Symplectic & Stability",
         [
             r"Complementary symplectic $\overline{\mathrm{Sp}(2m,q)}$:",
             r"  $D = q-1$: hits $\frac{(D+1)^2}{4D}$ & $\frac{D-1}{2\sqrt{D}}\sqrt{n}$!",
             r"At $q=3$ ($D=2$, unweighted SRG):",
             r"  $\lim \max E_2 = \frac{9}{8}$, $\limsup \frac{E_1}{\sqrt{n}} = \frac{1}{2\sqrt{2}}$",
             r"Explicit stability ($\frac{1}{2}\delta$, $\frac{32}{9}\delta$)",
             r"Exact $n=3..6$ audit ($27{,}474$ graphs)",
         ]),
    ]

    for x0, fc, ec, tc, title, lines in pillars:
        box = mpatches.FancyBboxPatch(
            (x0, 0.98), 3.24, 2.38,
            boxstyle="round,pad=0.06,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.35,
        )
        ax.add_patch(box)
        ax.text(x0 + 1.62, 3.16, title, ha="center", va="center",
                fontsize=8.9, fontweight="bold", color=tc)
        for idx, line in enumerate(lines):
            ax.text(x0 + 0.10, 2.78 - idx * 0.32, line, ha="left", va="center",
                    fontsize=7.6, color="#1e293b")
        ax.annotate(
            "", xy=(x0 + 1.62, 3.40), xytext=(x0 + 1.62, 3.70),
            arrowprops=dict(arrowstyle="-|>", color=ec, lw=1.4),
        )

    bot = mpatches.FancyBboxPatch(
        (0.16, 0.14), 10.08, 0.62,
        boxstyle="round,pad=0.05,rounding_size=0.08",
        facecolor="#f8fafc", edgecolor="#475569", linewidth=1.2,
    )
    ax.add_patch(bot)
    ax.text(5.20, 0.45,
            r"Dual Verification: Lean 4.36.0 Constructive Core (14 theorems, 0 Classical.choice, 0 sorry)  +  Zero-Float Z/Q Suite (27,474 graphs + $\overline{\mathrm{Sp}(4,3)}$, $W_{2,5}$)",
            ha="center", va="center", fontsize=7.4, fontweight="bold", color="#334155")

    fig.tight_layout(pad=0.2)
    fig.savefig(FIG_DIR / "fig1_ndl_energy_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3))

    # Panel (a): Metric ceiling 2 vs Kantorovich (D+1)^2/(4D) phase transition at D* = 3 + 2*sqrt(2)
    Ds = np.linspace(1.0, 10.5, 400)
    kantor = (Ds + 1.0) ** 2 / (4.0 * Ds)
    d_star = 3.0 + 2.0 * np.sqrt(2.0)

    ax1.plot(Ds, kantor, color="#1d4ed8", lw=2.2, label=r"Kantorovich ceiling $\frac{(D+1)^2}{4D}$ (Thm 1.2)")
    ax1.axhline(2.0, color="#dc2626", ls="--", lw=2.0, label=r"Universal metric ceiling $E_{\mathcal{D}^{\mathcal{L}},2} = 2$ (Thm 1.1)")
    ax1.axvline(d_star, color="#64748b", ls=":", lw=1.4)
    ax1.fill_between(Ds, np.minimum(kantor, 2.0), 0.95, color="#dbeafe", alpha=0.35, label="Asymptotic metric region")

    # Plot verified points: Sp(4,3)^c (D=2), W_{2,5} (D=4), and non-metric D=6,8,10 exceeding 2!
    sp43 = summary["suite2_symplectic_polar_extremizers"]["explicit_Sp4_3_complement_n40"]
    sp45 = summary["suite2_symplectic_polar_extremizers"]["explicit_W2_5_symplectic_n156"]
    e2_sp43 = float(int(sp43["E2_decimal_6"].split("e")[0])) * 1e-6
    e2_sp45 = float(int(sp45["E2_decimal_6"].split("e")[0])) * 1e-6
    ax1.scatter([2.0], [e2_sp43], color="#15803d", s=55, zorder=6, marker="D",
                label=r"$\overline{\mathrm{Sp}(4,3)}$ ($D=2, n=40$)")
    ax1.scatter([4.0], [e2_sp45], color="#7e22ce", s=55, zorder=6, marker="s",
                label=r"$W_{2,5}$ on $\mathrm{PG}(3,5)$ ($D=4, n=156$)")
    nm = summary["suite3_circulants_metric_and_nonmetric"]["nonmetric_exceeds_ceiling_2"]
    nm_D = [r["D"] for r in nm]
    nm_E2 = [float(int(r["E2_decimal_6"].split("e")[0])) * 1e-6 for r in nm]
    ax1.scatter(nm_D, nm_E2, color="#ea580c", s=48, zorder=6, marker="^",
                label=r"Non-metric $W$ ($D=6,8,10$: $E_2 > 2$)")

    ax1.annotate(
        r"$D^* = 3 + 2\sqrt{2} \approx 5.83$",
        xy=(d_star, 2.0), xytext=(5.95, 1.38),
        arrowprops=dict(arrowstyle="->", color="#334155", lw=1.2),
        fontsize=8.3, fontweight="bold", color="#334155",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#f8fafc", edgecolor="#64748b", lw=0.8),
    )
    ax1.set_xlim(0.8, 10.5)
    ax1.set_ylim(0.95, 3.25)
    ax1.set_xlabel(r"Aspect ratio / diameter $D$")
    ax1.set_ylabel(r"Quadratic energy $E_{\mathcal{D}^{\mathcal{L}}, 2}(W)$")
    ax1.set_title(r"(a) Metric vs. Kantorovich Phase Transition ($D^* = 3 + 2\sqrt{2}$)")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.4)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Symplectic polar energy convergence E_{DL}(W_{m,q}) / sqrt(n) -> (D-1)/(2*sqrt(D))
    colors = {3: "#15803d", 4: "#2563eb", 5: "#7e22ce", 7: "#dc2626"}
    markers = {3: "o", 4: "s", 5: "D", 7: "^"}
    for q in (3, 4, 5, 7):
        D_asp = q - 1
        target = (D_asp - 1.0) / (2.0 * np.sqrt(D_asp))
        ms = [2, 3, 4, 5]
        ns = []
        vals = []
        for m in ms:
            n = (q ** (2 * m) - 1) // (q - 1)
            t = 2 * (q ** (2 * m - 1)) - q
            E1 = 1.0 + ((q - 2) * (q ** (m - 1)) * (n - 1) - (q - 1) * (q ** m)) / t
            ns.append(n)
            vals.append(E1 / np.sqrt(n))
        lbl = (r"$q=3, D=2$: $\overline{\mathrm{Sp}(2m,3)} \to \frac{1}{2\sqrt{2}}$"
               if q == 3 else rf"$q={q}, D={D_asp}$: $W_{{m,{q}}} \to \frac{{{D_asp-1}}}{{2\sqrt{{{D_asp}}}}}$")
        ax2.plot(ns, vals, color=colors[q], marker=markers[q], ms=5.0, lw=1.8, label=lbl)
        ax2.axhline(target, color=colors[q], ls="--", lw=1.1, alpha=0.7)

    ax2.set_xscale("log")
    ax2.set_xlabel(r"Order $n = (q^{2m}-1)/(q-1)$ (log scale)")
    ax2.set_ylabel(r"Normalized linear energy $E_{\mathcal{D}^{\mathcal{L}}}(W_{m,q}) / \sqrt{n}$")
    ax2.set_title(r"(b) Symplectic Extremizers Attaining $\frac{D-1}{2\sqrt{D}}\sqrt{n}$ (Thm 1.3)")
    ax2.grid(True, which="both", alpha=0.22)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=7.5)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig2_kantorovich_phase_transition_and_symplectic.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3(summary: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.2))

    # Panel (a): Exhaustive n = 3..6 audit (27,474 graphs): global max E2, diam-2 max E2, & minimal-energy fraction
    per = summary["suite1_exhaustive_n3_to_n6"]["per_order"]
    orders = np.array([3, 4, 5, 6])
    gmax = [float(int(per[str(n)]["global_max_E2_decimal_6"].split("e")[0])) * 1e-6 for n in orders]
    d2max = [float(int(per[str(n)]["diam2_max_E2_decimal_6"].split("e")[0])) * 1e-6 for n in orders]
    kn_lb = [n / (n - 1.0) for n in orders]
    d2_ub = [9.0 / 8.0 + 2.0 * n / ((n - 1.0) ** 2) for n in orders]

    x = np.arange(len(orders))
    w = 0.25
    ax1.bar(x - w, kn_lb, width=w, color="#94a3b8", edgecolor="#334155", label=r"Min $K_n$: $\frac{n}{n-1}$")
    ax1.bar(x, d2max, width=w, color="#3b82f6", edgecolor="#1e3a8a", label=r"Max diam-2 $E_{\mathcal{D}^{\mathcal{L}},2}$")
    ax1.bar(x + w, gmax, width=w, color="#ef4444", edgecolor="#7f1d1d", label=r"Global max $E_{\mathcal{D}^{\mathcal{L}},2}$")
    ax1.plot(x, d2_ub, color="#1d4ed8", ls="--", marker="s", ms=4.5, lw=1.5, label=r"Thm 1.2 UB $\frac{9}{8} + \frac{2n}{(n-1)^2}$")
    ax1.axhline(2.0, color="#991b1b", ls=":", lw=1.3, label=r"Thm 1.1 metric ceiling $2$")

    ax1.set_xticks(x)
    ax1.set_xticklabels([rf"$n={n}$" + "\n" + rf"({per[str(n)]['minimal_energy_E_eq_2_count']}/{per[str(n)]['connected_graphs']} $E=2$)"
                         for n in orders], fontsize=7.6)
    ax1.set_ylim(1.0, 2.15)
    ax1.set_ylabel(r"Quadratic energy $E_{\mathcal{D}^{\mathcal{L}}, 2}(G)$")
    ax1.set_title(r"(a) Exact $n=3..6$ Audit ($27{,}474$ Graphs) & $E_{\mathcal{D}^{\mathcal{L}}}=2$ Counts")
    ax1.grid(True, axis="y", alpha=0.22)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.3)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Diameter-2 circulant convergence to 9/8 & explicit Theorem 1.4 stability envelope
    ns_c = np.array([12, 18, 24, 30, 48, 60, 90, 120, 240, 480])
    e2_circ = []
    ub_circ = []
    for n in ns_c:
        r = n // 3
        k = 2 * r
        t = 2 * (n - 1) - k
        e2 = n * (k * 1.0 + (n - 1 - k) * 4.0) / (t * t)
        e2_circ.append(e2)
        ub_circ.append(9.0 / 8.0 + 2.0 * n / ((n - 1.0) ** 2))

    # Also plot Sp(2m, 3)^c at n = 40, 364
    sp_ns = [40, 364]
    sp_e2 = []
    for m in (2, 3):
        n = (3 ** (2 * m) - 1) // 2
        k = 3 ** (2 * m - 1)
        t = 2 * k - 3
        sp_e2.append(n * (k + 2 * (k - 3)) / (t * t))

    ax2.plot(ns_c, ub_circ, color="#dc2626", ls="--", lw=1.8, label=r"Thm 1.2 UB $\frac{9}{8} + \frac{2n}{(n-1)^2}$")
    ax2.plot(ns_c, e2_circ, color="#2563eb", marker="o", ms=4.5, lw=1.9,
             label=r"Diameter-2 circulants ($\deg \approx \frac{2}{3}n$)")
    ax2.scatter(sp_ns, sp_e2, color="#15803d", marker="D", s=55, zorder=6,
                label=r"$\overline{\mathrm{Sp}(2m,3)}$ ($m=2,3$)")
    ax2.axhline(9.0 / 8.0, color="#0f172a", ls=":", lw=1.5, label=r"Exact limit $\frac{9}{8} = 1.125$")

    ax2.set_xscale("log")
    ax2.set_xlim(10, 600)
    ax2.set_ylim(1.115, 1.35)
    ax2.set_xlabel(r"Graph order $n$ (log scale)")
    ax2.set_ylabel(r"Quadratic energy $E_{\mathcal{D}^{\mathcal{L}}, 2}(G)$")
    ax2.set_title(r"(b) All-$n$ Diameter-$2$ Convergence to $\frac{9}{8}$ (Thms 1.2 & 1.3)")
    ax2.grid(True, which="both", alpha=0.22)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.6)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig3_stability_and_finite_order_inertia.png", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    summary = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
    make_fig1()
    make_fig2(summary)
    make_fig3(summary)
    print("GENERATED 3 F48 FIGURES OK:", sorted(p.name for p in FIG_DIR.glob("*.png")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
