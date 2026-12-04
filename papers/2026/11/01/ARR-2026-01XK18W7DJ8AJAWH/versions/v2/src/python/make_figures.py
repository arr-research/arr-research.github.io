#!/usr/bin/env python3
"""Generate publication-grade vector figure for ARR-2026-01XK18W7DJ8AJAWH v2."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.4,
    "axes.titlesize": 9.6,
    "axes.labelsize": 9.2,
    "legend.fontsize": 7.9,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

DISPLAY_LABELS = {
    "K2": r"$G(K_2)$",
    "P3": r"$G(P_3)$",
    "K3": r"$G(K_3)$",
    "C4": r"$G(C_4)$",
    "K1_3": r"$G(K_{1,3})$",
    "P4": r"$G(P_4)$",
    "C4_plus_e": r"$G(C_4{+}e)$",
    "K4": r"$G(K_4)$",
    "C5": r"$G(C_5)$",
}


def main() -> None:
    report = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
    rows = report["pillar1_and_4_lemma2_synth_thm5"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.9), dpi=300)

    # Panel (a): Certified GL(d,2) dimension & exact synthBG CNOT count across all 9 Lemma 2 graphs
    xs = list(range(len(rows)))
    labels = [DISPLAY_LABELS.get(r["base_graph"], r["base_graph"]) for r in rows]
    dims = [r["gl_dim"] for r in rows]
    cnots = [r["synth_cnot_gates"] for r in rows]
    w = 0.36
    ax1.bar([i - w / 2 for i in xs], dims, width=w, color="#2a9d8f",
            label=r"Oracle wire count $d = n_G + 1 + m_G$ ($\mathrm{GL}(d,2)$)")
    ax1.bar([i + w / 2 for i in xs], cnots, width=w, color="#1b4965",
            label=r"Synthesized CNOTs $2m_G + \tau(G) + 1$ (Thm. 5.1)")
    for i, c in enumerate(cnots):
        ax1.text(i + w / 2, c + 5, str(c), ha="center", va="bottom", fontsize=7.2, color="#1b4965")
    ax1.set_xticks(xs)
    ax1.set_xticklabels(labels, rotation=28, ha="right")
    ax1.set_ylabel("Wires / exact CNOT gates")
    ax1.set_title(r"(a) Exact $\mathrm{GL}(d,2)$ Synthesis on Lemma 2 Oracles (Thms. 2.2, 5.1)")
    ax1.set_ylim(0, max(cnots) * 1.24)
    ax1.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94)

    # Panel (b): Theorem 5 parity-rounding decision separation on G(K_4) (m=104, tau(G)=14 even)
    gk4 = next(r for r in rows if r["base_graph"] == "K4")
    m_g = gk4["m_G"]
    tau_g = gk4["tau_G_exact_bnb"]
    lb_bg = gk4["dxor_bg_lower_bound"]
    ub_bg = gk4["synth_cnot_gates"]
    ks = list(range(tau_g - 4, tau_g + 4))
    budgets = [2 * m_g + 2 * (k // 2) + 1 for k in ks]
    no_ks = [k for k in ks if k < tau_g]
    no_bs = [b for k, b in zip(ks, budgets) if k < tau_g]
    yes_ks = [k for k in ks if k >= tau_g]
    yes_bs = [b for k, b in zip(ks, budgets) if k >= tau_g]
    k_odd_no = tau_g - 1
    b_odd_no = 2 * m_g + 2 * (k_odd_no // 2) + 1
    b_even_yes = 2 * m_g + 2 * (tau_g // 2) + 1

    ax2.axhspan(lb_bg, ub_bg, color="#e9c46a", alpha=0.45,
                label=rf"Lemma 4 band $[2m+\tau,\, 2m+\tau+1] = [{lb_bg}, {ub_bg}]$")
    ax2.step(ks, budgets, where="mid", color="#264653", lw=1.2, alpha=0.75, ls="--")
    ax2.scatter(no_ks, no_bs, color="#bc4749", s=48, zorder=5,
                label=r"NO instances ($K < \tau(G)$): budget $< 2m + \tau(G)$")
    ax2.scatter(yes_ks, yes_bs, color="#2a9d8f", s=48, marker="s", zorder=5,
                label=r"YES instances ($K \geq \tau(G)$): budget $\geq 2m + \tau(G) + 1$")
    ax2.axvline(tau_g - 0.5, color="#6c757d", lw=0.9, ls=":")
    ax2.annotate(rf"Odd $K={k_odd_no} \Rightarrow K'={k_odd_no - 1}$" "\n" rf"budget $= {b_odd_no} < {lb_bg}$",
                 xy=(k_odd_no, b_odd_no), xytext=(tau_g - 3.9, lb_bg + 1.55),
                 arrowprops={"arrowstyle": "->", "color": "#bc4749", "lw": 0.9},
                 fontsize=7.6, color="#bc4749")
    ax2.annotate(rf"Even $K={tau_g} \Rightarrow K'={tau_g}$" "\n" rf"budget $= {b_even_yes} \geq {ub_bg}$",
                 xy=(tau_g, b_even_yes), xytext=(tau_g + 0.55, lb_bg - 2.35),
                 arrowprops={"arrowstyle": "->", "color": "#1b4965", "lw": 0.9},
                 fontsize=7.6, color="#1b4965")
    ax2.set_xlabel(rf"Vertex-cover budget $K$ on $G(K_4)$ ($m_G = {m_g},\ \tau(G) = {tau_g}$ even)")
    ax2.set_ylabel(r"Parity-rounded gate budget $2m_G + 2\lfloor K/2\rfloor + 1$")
    ax2.set_title(r"(b) Theorem 5 Parity-Rounding Separation on $G(K_4)$ (Thm. 5.3)")
    ax2.set_xticks(ks)
    ax2.set_ylim(min(budgets) - 3.2, max(budgets) + 1.8)
    ax2.grid(True, alpha=0.22, lw=0.6)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.95, fontsize=7.1)

    plt.tight_layout(pad=1.2, w_pad=2.0)
    fig.savefig(FIG_DIR / "fig1_cnot_synthesis_and_parity.pdf")
    fig.savefig(FIG_DIR / "fig1_cnot_synthesis_and_parity.png", dpi=240)
    plt.close(fig)
    print(f"Figure written to {FIG_DIR}")


if __name__ == "__main__":
    main()
