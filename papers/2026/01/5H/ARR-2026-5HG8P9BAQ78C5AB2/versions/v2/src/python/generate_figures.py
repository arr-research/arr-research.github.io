#!/usr/bin/env python3
"""
Generate publication-quality vector PDF + PNG figures for ARR-2026-5HG8P9BAQ78C5AB2 v2
from certified results/aqft_petz_v2_verification.json (run headless on OVH Limburgo).
"""

from __future__ import annotations

import json
import pathlib
from fractions import Fraction
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)


def main() -> None:
    root = pathlib.Path(__file__).resolve().parent.parent
    ver = json.loads((root / "results" / "aqft_petz_v2_verification.json").read_text(encoding="utf-8"))
    fig_dir = root / "paper" / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # Figure 1: (a) 2x2x2 Accardi-Cecchini Takesaki defect vs det(D)
    #           (b) exact witSBC4 9/520 gap vs factorized Takesaki=0
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.85), dpi=220)

    # Parametric interpolation d01 from -2 to +2 around exact (d00, d10, d11) = (1, 1, 7)
    d00, d10, d11 = 1.0, 1.0, 7.0
    d01_grid = np.linspace(-2.5, 9.0, 240)
    cs_deficit = (d00 * d11 - d01_grid * d10) ** 2
    ce_gain = np.abs(d00 * d10 + d01_grid * d10 * d11 / 1.0)  # compute exact norm multiplier (d00*d10+d01*d11)/sqrt(m0*m1)
    m0 = d00**2 + d01_grid**2
    m1 = d10**2 + d11**2
    ce_gain = np.abs(d00 * d10 + d01_grid * d11) / np.sqrt(m0 * m1)

    ax1.plot(d01_grid, ce_gain, color="#1f4e78", lw=2.0, label=r"Diagonal CE factor $|\alpha| = |d_{00}d_{10}+d_{01}d_{11}|/\sqrt{m_0 m_1}$")
    ax1.axhline(1.0, color="#666666", ls="--", lw=1.0, label=r"Takesaki invariance $|\alpha| = 1$")
    # Evaluate exact diagonal point d01 = -1 -> |alpha| = |1 - 7|/sqrt(2 * 50) = 6/10 = 3/5
    gamma_m1 = abs(d00 * d10 + (-1.0) * d11) / np.sqrt((d00**2 + 1.0) * (d10**2 + d11**2))
    ax1.scatter([-1.0], [gamma_m1], color="#c0392b", s=48, zorder=5, label=r"Non-factorizable ($\det \neq 0, d_{01}=-1 \Rightarrow |\alpha|=3/5$)")
    ax1.scatter([7.0], [1.0], color="#1e8449", s=48, zorder=5, marker="D", label=r"Factorized ($\det = 0$, $d_{01}=7 \Rightarrow \alpha = 1$)")
    ax1.set_title(r"(a) Diagonal $2\times 2\times 2$ Takesaki Criterion (Prop. 3.2)")
    ax1.set_xlabel(r"Modular coupling $d_{01}$ ($d_{00}=d_{10}=1, d_{11}=7$)")
    ax1.set_ylabel(r"CE multiplier $|\mathcal{E}_0(X_B\otimes I_C)_{01}| / |X_{B,01}|$")
    ax1.set_ylim(0.0, 1.15)
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="lower right", frameon=True, fontsize=7.6)

    # Panel (b): Exact pairing discrepancies across witness classes
    labels = [
        "Schrodinger/\nPredual",
        "Pure-C Rank-1\n" + r"($S_B\!\otimes\!|0\rangle\langle 0|$)",
        "witSBC4\n" + r"($Z=E_{00,00}$)",
        "Pyth. Prod.\n" + r"($I_B\!\otimes\!|0\rangle\langle 0|$)",
        "Mixed $I_4/4$\n" + r"($Z=I_{BC}$)",
    ]
    vals = [
        0.0,
        abs(float(Fraction(ver["suite_A_ac_duality_takesaki"]["takesaki_pure_rank1_C_omega_gap_max_64pairs"]))),
        abs(float(Fraction(ver["suite_A_ac_duality_takesaki"]["omega_pairing_gap_exact"]))),
        abs(float(Fraction(ver["suite_A_ac_duality_takesaki"]["takesaki_pythagorean_omega_gap_diag"]))),
        abs(float(Fraction(ver["suite_A_ac_duality_takesaki"]["takesaki_tracial_mixed_I4_gap"]))),
    ]
    colors = ["#2c7bb6", "#1e8449", "#e67e22", "#c0392b", "#8e44ad"]
    bars = ax2.bar(range(len(labels)), vals, color=colors, width=0.56, edgecolor="#222222", lw=0.7)
    ax2.set_xticks(range(len(labels)))
    ax2.set_xticklabels(labels, fontsize=7.2)
    ax2.set_ylabel(r"Exact magnitude $|\Delta_\omega|$")
    ax2.set_ylim(0.0, 0.185)
    ax2.set_title(r"(b) Certified $\omega$-Pairing Discrepancy Regimes")
    ax2.grid(True, axis="y", alpha=0.25)
    annots_b = [
        "0\n(exact)",
        "0\n(all 64)",
        "9/520\n(= 0.0173)",
        "576/8125\n(= 0.0709)",
        "3/20\n(= 0.1500)",
    ]
    for idx, b in enumerate(bars):
        ax2.text(b.get_x() + b.get_width() / 2.0, vals[idx] + 0.0045, annots_b[idx], ha="center", va="bottom", fontsize=7.4, fontweight="bold")

    fig.tight_layout(pad=1.2)
    fig.savefig(fig_dir / "fig1_takesaki_obstruction.pdf")
    fig.savefig(fig_dir / "fig1_takesaki_obstruction.png", dpi=220)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Figure 2: (a) witM8 unrotated Petz violation vs twirled JRSWW
    #           (b) Split-factor E_rec(r) <= I_split(r) <= C exp(-m_CMI r)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.85), dpi=220)

    sb = ver["suite_B_witM8_unrot_vs_jrsww"]
    cmi = float(Fraction(sb["CMI_mid_10dec"]))
    e0 = float(Fraction(sb["E_rec_unrot_mid_10dec"]))
    erot = float(Fraction(sb["E_rec_twirled_mid_10dec"]))

    m_labels = [
        "Twirled JRSWW\n" + r"$-\ln F_{\mathrm{sq}}(\rho,\mathcal{R}_{\mathrm{twirled}})$",
        "CMI Target\n" + r"$I(A:C|B)$",
        "Unrotated ($t=0$) Petz\n" + r"$-\ln F_{\mathrm{sq}}(\rho,\mathcal{R}_0)$",
    ]
    m_vals = [erot, cmi, e0]
    m_cols = ["#1e8449", "#1f4e78", "#c0392b"]
    mbars = ax1.bar(range(3), m_vals, color=m_cols, width=0.52, edgecolor="#222222", lw=0.7)
    ax1.axhline(cmi, color="#1f4e78", ls="--", lw=1.1)
    ax1.set_xticks(range(3))
    ax1.set_xticklabels(m_labels, fontsize=8.2)
    ax1.set_ylim(0.255, 0.322)
    ax1.set_ylabel("Nats")
    ax1.set_title(r"(a) $\mathrm{witM8}$ ($8\times 8$ SPD): Unrotated Refutation vs. JRSWW")
    ax1.grid(True, axis="y", alpha=0.25)
    import math
    twirl_ub_raw = float(Fraction(sb["twirled_minus_CMI_upper_bound"]))
    twirl_ub_cons = math.ceil(twirl_ub_raw * 100000.0) / 100000.0  # conservative upward rounding on negative upper bound
    unrot_lb_cons = math.floor(float(Fraction(sb["unrot_minus_CMI_lower_bound"])) * 100000.0) / 100000.0
    annots = [
        f"{erot:.6f}\n(diff <= {twirl_ub_cons:.5f})",
        f"{cmi:.6f}\n(Weyl cert.)",
        f"{e0:.6f}\n(diff >= +{unrot_lb_cons:.5f})",
    ]
    for idx, b in enumerate(mbars):
        ax1.text(b.get_x() + b.get_width() / 2.0, m_vals[idx] + 0.0016, annots[idx], ha="center", va="bottom", fontsize=7.6, fontweight="bold")

    # Panel (b): Commuting 2x2x2 Takesaki-invariant exponential decay benchmark
    sd = ver["suite_D_split_factor_decay"]
    rs = [int(row["r"]) for row in sd["distance_sweep"]]
    i_vals = [float(Fraction(row["I_split_mid"])) for row in sd["distance_sweep"]]
    e_vals = [float(Fraction(row["E_rec_mid"])) for row in sd["distance_sweep"]]
    env_vals = [float(Fraction(row["exp_envelope"])) for row in sd["distance_sweep"]]

    ax2.semilogy(rs, env_vals, "k--", lw=1.3, label=r"Envelope $\frac{1}{4}e^{-(\ln 9)r}$")
    ax2.semilogy(rs, i_vals, "s-", color="#1f4e78", lw=1.8, ms=6, label=r"CMI $I(A:C|B)(r)$")
    ax2.semilogy(rs, e_vals, "o-", color="#1e8449", lw=1.8, ms=5.5, label=r"Petz defect $-\ln F_{\mathrm{sq}}(\rho,\mathcal{R}_0)$ ($c_{\mathrm{FR}}=1$)")
    ax2.set_title(r"(b) Caves-Jensen Commuting Decay Benchmark")
    ax2.set_xlabel(r"Decay step $r$ ($\varepsilon_r = \frac{1}{2}\cdot 3^{-r}$)")
    ax2.set_ylabel("Nats (log scale)")
    ax2.set_xticks(rs)
    ax2.grid(True, which="both", alpha=0.25)
    ax2.legend(loc="upper right", frameon=True)

    fig.tight_layout(pad=1.2)
    fig.savefig(fig_dir / "fig2_petz_twirled_and_decay.pdf")
    fig.savefig(fig_dir / "fig2_petz_twirled_and_decay.png", dpi=220)
    plt.close(fig)
    print("FIGURES_GENERATED_OK")


if __name__ == "__main__":
    main()
