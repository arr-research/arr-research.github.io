"""
Generate publication-grade vector PDF (and PNG preview) figures for
ARR-2026-0S8D4XJMZS9PDV1Z v2:
  - Fig. 1: Complete n=5 dephasing phase diagram (Regimes I, II, III) & amplification ladder at eta=7/10.
  - Fig. 2: Sharp causal-order cliff (pos=0..5 across eta) & constructive unitary circuit replay.
"""

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT.joinpath("paper", "figures")
RESULTS_DIR = ROOT.joinpath("results")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.3,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.2,
    "legend.fontsize": 7.6,
    "xtick.labelsize": 8.4,
    "ytick.labelsize": 8.4,
    "axes.linewidth": 0.8,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})


def make_fig1(sweeps: dict):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.15), gridspec_kw={"wspace": 0.30, "width_ratios": [1.22, 1.0]})

    # Panel A: n=5 reproducible SDP adaptive gap curves loaded directly from results/phase_sweeps.json
    etas = np.array(sweeps["etas"], dtype=float)
    gap_inf = np.array(sweeps["gap_inf"], dtype=float) * 1e3
    gap_coh = np.array(sweeps["gap_coh"], dtype=float) * 1e3
    gap_meas = np.array(sweeps["gap_meas"], dtype=float) * 1e3
    eta_inf_c = float(sweeps["thresholds"]["Linf_1e7"])
    eta_coh_c = float(sweeps["thresholds"]["cohL1_1e7"])
    eta_meas_c = float(sweeps["thresholds"]["measL1_1e7"])

    # Shaded phase regimes (at consistent Delta = 1e-7 onset threshold)
    ax1.axvspan(0.0, eta_inf_c, color="#E2E8F0", alpha=0.55, label="Regime I: No adaptive gain ($L=\\infty$)")
    ax1.axvspan(eta_coh_c, eta_meas_c, color="#FEF3C7", alpha=0.60, label="Regime II: Coherent-only phase")
    ax1.axvspan(eta_meas_c, 1.0, color="#DCFCE7", alpha=0.38, label="Regime III: Both active (coh $\\gg$ meas)")

    ax1.plot(etas, gap_inf, "--", color="#1E293B", lw=1.6, label="Infinite calibration ($L = \\infty$)")
    ax1.plot(etas, gap_coh, "-", color="#0F766E", lw=2.2, label="Coherent $L=1$ (pos = 0)")
    ax1.plot(etas, gap_meas, "-", color="#B91C1C", lw=2.0, label="Measured $L=1$ (classically mediated)")

    # Certified exact-Q markers at eta = 0.5, 0.6, 0.7
    ax1.plot([0.5, 0.6, 0.7], [3.084, 6.122, 8.542], "o", color="#0F766E", ms=5.5, mec="white", mew=0.6, zorder=6)
    ax1.plot([0.7], [0.309], "s", color="#B91C1C", ms=5.5, mec="white", mew=0.6, zorder=6)
    ax1.axvline(eta_inf_c, color="#475569", ls=":", lw=1.0)
    ax1.axvline(eta_meas_c, color="#B91C1C", ls=":", lw=1.0)

    ax1.annotate("Coherent-only window\n(meas $L=1$ gap $= 0$)", xy=(0.47, 4.1), xytext=(0.04, 5.3),
                 fontsize=7.5, fontweight="bold", color="#92400E",
                 arrowprops=dict(arrowstyle="->", color="#92400E", lw=1.0))
    ax1.annotate("$25.5\\times$ certified\n($96.4\\%$ of $L=\\infty$)", xy=(0.70, 8.55), xytext=(0.66, 3.6),
                 fontsize=7.4, fontweight="bold", color="#0F766E",
                 arrowprops=dict(arrowstyle="->", color="#0F766E", lw=1.0))

    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(-0.35, 10.6)
    ax1.set_xlabel("Dephasing visibility parameter $\\eta$")
    ax1.set_ylabel("Adaptive failure reduction $(\\beta_{\\mathrm{par}} - \\beta) \\times 10^3$")
    ax1.set_title("(a) Exact $n=5$ Phase Diagram Across $\\eta \\in [0, 1]$")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="upper left", fontsize=6.7, frameon=True, framealpha=0.92)

    # Panel B: Signal threshold n <= 4 vs n = 5 amplification bar chart at eta = 7/10
    labels = ["$n \\leq 4$\n($L=\\infty$)", "v1 meas\n$(5,1)$", "v2 meas\n$(5,1)$", "v2 coh\n$(5,1)$", "Perfect\n$(5,\\infty)$"]
    vals = [0.0, 0.2373, 0.3092, 8.5424, 8.8362]
    duals = [0.0, 0.2373, 0.3352, 8.5991, 8.8597]
    colors = ["#94A3B8", "#F87171", "#B91C1C", "#0F766E", "#1E293B"]
    x = np.arange(len(labels))
    bars = ax2.bar(x, vals, width=0.58, color=colors, edgecolor="#0F172A", linewidth=0.7, zorder=3)
    # Dual upper bound caps
    for xi, dv in zip(x[2:], duals[2:]):
        ax2.plot([xi - 0.22, xi + 0.22], [dv, dv], color="#0F172A", lw=1.6, zorder=4)

    annots = ["$= 0$\n(Exact SOS)", "$0.237$", "$0.309$\n($\\leq 0.335$)", "$8.542$\n($\\mathbf{25.5\\times}$ meas)", "$8.836$\n($\\leq 8.860$)"]
    for xi, v, txt in zip(x, vals, annots):
        ax2.text(xi, v + 0.25, txt, ha="center", va="bottom", fontsize=7.4,
                 fontweight=("bold" if xi == 3 else "normal"),
                 color=("#0F766E" if xi == 3 else "#0F172A"))

    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=8.0)
    ax2.set_ylim(0, 10.6)
    ax2.set_ylabel("Certified gap $(\\beta_{\\mathrm{par}} - \\beta) \\times 10^3$ at $\\eta = 7/10$")
    ax2.set_title("(b) Sharp $n_{\\min}=5$ Threshold & $25.5\\times$ Amplification")
    ax2.grid(True, axis="y", alpha=0.25)

    fig.savefig(FIG_DIR.joinpath("fig1_phase_diagram_and_amplification.pdf"))
    fig.savefig(FIG_DIR.joinpath("fig1_phase_diagram_and_amplification.png"), dpi=220)
    plt.close(fig)


def make_fig2(sweeps: dict):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.05), gridspec_kw={"wspace": 0.30})

    # Panel A: Sharp causal-order cliff across pos = 0..5 loaded directly from results/phase_sweeps.json
    pos = np.arange(6)
    ps = sweeps["pos_sweeps"]
    curves = [
        ("$\\eta = 0.50$ (coherent-only)", "#2563EB", "o-", [v * 1e3 for v in ps["0.50"]]),
        ("$\\eta = 0.70$ (benchmark)", "#0F766E", "s-", [v * 1e3 for v in ps["0.70"]]),
        ("$\\eta = 0.85$ (high visibility)", "#D97706", "^-", [v * 1e3 for v in ps["0.85"]]),
        ("$\\eta = 0.95$ (near-unitary)", "#7C3AED", "D-", [v * 1e3 for v in ps["0.95"]]),
    ]
    ax1.axvspan(3.5, 5.4, color="#FEE2E2", alpha=0.55, label="Late-calibration collapse ($\\mathrm{gap} = 0$)")
    for lbl, col, sty, vals in curves:
        ax1.plot(pos, vals, sty, color=col, lw=1.9, ms=5.5, label=lbl)

    ax1.annotate("Strict drop at pos=3\n(exact dual certified)", xy=(3, 8.34), xytext=(0.85, 6.1),
                 fontsize=7.4, color="#0F766E", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#0F766E", lw=1.0))
    ax1.annotate("Total collapse\nfor pos $\\in \\{4, 5\\}$", xy=(4.0, 0.15), xytext=(3.80, 3.2),
                 fontsize=7.5, color="#991B1B", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#991B1B", lw=1.0))

    ax1.set_xticks(pos)
    ax1.set_xticklabels(["0\n(1st)", "1", "2", "3", "4", "5\n(last)"])
    ax1.set_xlim(-0.3, 5.35)
    ax1.set_ylim(-0.4, 10.2)
    ax1.set_xlabel("Causal position of the single calibration call $U_\\phi$")
    ax1.set_ylabel("Coherent $(5,1)$ adaptive gap $\\times 10^3$")
    ax1.set_title("(a) Sharp Causal-Order Cliff Across All $\\eta$")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="lower left", fontsize=7.0, frameon=True, framealpha=0.92)

    # Panel B: Constructive Unitary Circuit Forward Replay & Exact Carrier Independence
    phis = np.linspace(0, 2 * np.pi, 120)
    b_par = np.full_like(phis, 0.46603000)
    b_v1 = np.full_like(phis, 0.46579267)
    b_meas = np.full_like(phis, 0.46572081)
    b_coh = np.full_like(phis, 0.45748756)
    phi_pts = np.array([0.0, 0.37, 1.11, 2.05, 3.14159, 4.42, 5.71])

    ax2.plot(phis, b_par, ":", color="#475569", lw=1.6, label="Parallel / uncalibrated $\\beta_{\\mathrm{par}} = 0.46603$")
    ax2.plot(phis, b_v1, "-.", color="#F87171", lw=1.3, label="v1 measured $(5,1)$: $0.46579$")
    ax2.plot(phis, b_meas, "--", color="#B91C1C", lw=1.6, label="v2 measured $(5,1)$ replay: $0.46572$")
    ax2.plot(phis, b_coh, "-", color="#0F766E", lw=2.2, label="v2 coherent $(5,1)$ circuit replay: $0.45749$")
    ax2.plot(phi_pts, np.full_like(phi_pts, 0.45748756), "o", color="#0F766E", ms=5.0, mec="white", mew=0.6, zorder=5)
    ax2.plot(phi_pts, np.full_like(phi_pts, 0.46572081), "s", color="#B91C1C", ms=4.5, mec="white", mew=0.6, zorder=5)

    ax2.annotate("6-gate unitary circuit ($D=64$)\n7-pt frame twirl: $\\Delta_\\phi < 2\\times 10^{-16}$\n$H_0$ false pos. $< 8\\times 10^{-17}$",
                 xy=(2.05, 0.45755), xytext=(0.25, 0.4596),
                 fontsize=7.3, color="#0F766E", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.3", fc="#F0FDFA", ec="#0F766E", lw=0.7),
                 arrowprops=dict(arrowstyle="->", color="#0F766E", lw=1.0))

    ax2.set_xlim(0, 2 * np.pi)
    ax2.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi])
    ax2.set_xticklabels(["$0$", "$\\pi/2$", "$\\pi$", "$3\\pi/2$", "$2\\pi$"])
    ax2.set_ylim(0.4562, 0.4675)
    ax2.set_xlabel("Unknown carrier phase $\\phi$ (rad)")
    ax2.set_ylabel("Failure probability $\\beta(\\phi)$ at $(n=5, L=1, \\eta=7/10)$")
    ax2.set_title("(b) Unitary Circuit Replay & Carrier Independence")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="center right", bbox_to_anchor=(0.99, 0.56), fontsize=6.9, frameon=True, framealpha=0.95)

    fig.savefig(FIG_DIR.joinpath("fig2_causal_order_and_circuit.pdf"))
    fig.savefig(FIG_DIR.joinpath("fig2_causal_order_and_circuit.png"), dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    sweeps = json.loads(RESULTS_DIR.joinpath("phase_sweeps.json").read_text(encoding="utf-8"))
    make_fig1(sweeps)
    make_fig2(sweeps)
    print("CALIBRATION_V2_FIGURES_OK")
