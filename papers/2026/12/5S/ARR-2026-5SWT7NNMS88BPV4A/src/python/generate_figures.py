#!/usr/bin/env python3
"""
generate_figures.py — Publication-quality figures for Frontier F67 (ARR-2026-5SWT7NNMS88BPV4A).
"""
from __future__ import annotations

import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIG_DIR = pathlib.Path(__file__).resolve().parent.parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.2,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.2,
    "legend.fontsize": 7.6,
    "figure.dpi": 240,
    "savefig.dpi": 240,
    "savefig.bbox": "tight",
})


def fig1_bipartite_psd_collapse_and_mod4() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Bipartite Nikiforov PSD threshold collapse 1/2 -> 1/(sqrt(p) + 1) on K_{p,p}
    ax = axes[0]
    ps = np.arange(1, 17)
    u_line = np.full_like(ps, 0.5, dtype=float)
    c_line = 1.0 / (np.sqrt(ps) + 1.0)
    ax.plot(ps, u_line, color="#64748b", lw=2.0, ls="--", label=r"Unsigned $\alpha_0^{\mathrm{u}}(K_{p,p}) = 1/2$ (Nikiforov 2017)")
    ax.plot(ps, c_line, color="#2563eb", lw=2.1, marker="o", ms=4.5, label=r"Exact $\mathbb{C}=\mathbb{H}$ DFT collapse: $\frac{1}{\sqrt{p}+1}$")
    had_p = [1, 2, 4, 8, 12, 16]
    ax.scatter(had_p, [1.0 / (np.sqrt(p) + 1.0) for p in had_p], color="#15803d", s=58, zorder=5,
               label=r"Real $\mathbb{R}$ attains bound ($p \in \{1,2\}$ or $4 \mid p$)")
    obs_p = [3, 5, 6, 7, 9, 10, 11, 13, 14, 15]
    # Exact/lower-bound real obstruction markers for K_{3,3} (0.400) and general sqrt(p+1) / sqrt(p+2)
    obs_y = [0.4 if p == 3 else (np.sqrt(p + 1) / (p + np.sqrt(p + 1)) if p % 2 == 1 else np.sqrt(p + 2) / (p + np.sqrt(p + 2))) for p in obs_p]
    ax.scatter(obs_p, obs_y, color="#dc2626", s=42, marker="^", zorder=5,
               label=r"Real $\mathbb{R}$ strictly obstructed ($p \geq 3,\; p \not\equiv 0\ (\mathrm{mod}\ 4)$)")
    ax.set_xlabel(r"Part Size $p$ in $K_{p, p}$")
    ax.set_ylabel(r"Nikiforov PSD Threshold $\alpha_0^{\mathbb{F}}(K_{p, p})$")
    ax.set_ylim(0.16, 0.55)
    ax.set_title(r"(a) $\Theta(\sqrt{p})$ Collapse of Bipartite PSD Threshold", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper right", frameon=True, fontsize=7.2)

    # Panel (b): Exact mod-4 quadrochotomy for K_{3, q} (q = 3..12)
    ax2 = axes[1]
    qs = np.arange(3, 13)
    c_k3q = np.full_like(qs, 1.0 / (np.sqrt(3) + 1.0), dtype=float)
    r_k3q = []
    cols = []
    for q in qs:
        if q % 4 == 0:
            op = np.sqrt(q)
            cols.append("#15803d")
        elif q % 4 == 3:
            op = np.sqrt(q + 1)
            cols.append("#ea580c")
        else:
            op = np.sqrt(q + 2)
            cols.append("#dc2626")
        mu = op / np.sqrt(3 * q)
        r_k3q.append(mu / (1.0 + mu))
    ax2.axhline(0.5, color="#64748b", ls=":", lw=1.3, label=r"Unsigned $\alpha_0^{\mathrm{u}}(K_{3,q}) = 1/2$")
    ax2.axhline(1.0 / (np.sqrt(3) + 1.0), color="#2563eb", lw=1.9, ls="--", label=r"Exact $\mathbb{C}=\mathbb{H}$: $\frac{1}{\sqrt{3}+1} \approx 0.366$")
    ax2.plot(qs, r_k3q, color="#991b1b", lw=1.2, alpha=0.5, zorder=2)
    ax2.scatter(qs, r_k3q, c=cols, s=56, edgecolor="#111111", lw=0.6, zorder=4)
    # Legend proxies
    ax2.scatter([], [], color="#15803d", s=45, label=r"$q \equiv 0\ (\mathrm{mod}\ 4)$: $\|B\| = \sqrt{q}$ ($\mathbb{R}=\mathbb{C}$)")
    ax2.scatter([], [], color="#ea580c", s=45, label=r"$q \equiv 3\ (\mathrm{mod}\ 4)$: $\|B\| = \sqrt{q+1}$")
    ax2.scatter([], [], color="#dc2626", s=45, label=r"$q \equiv 1,2\ (\mathrm{mod}\ 4)$: $\|B\| = \sqrt{q+2}$")
    ax2.set_xlabel(r"Larger Part Size $q$ in $K_{3, q}$")
    ax2.set_ylabel(r"Exact Real PSD Threshold $\alpha_0^{\mathbb{R}}(K_{3, q})$")
    ax2.set_ylim(0.35, 0.52)
    ax2.set_title(r"(b) Exact Mod-$4$ Theorem on $K_{3, q}$ ($q \geq 3$)", fontweight="bold", pad=8)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="upper right", frameon=True, fontsize=7.0)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_bipartite_psd_collapse_and_mod4.png")
    plt.close(fig)


def fig2_odd_popoviciu_spread_and_richardson() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Minimal spread on K_4, K_5 across u, R, C, H
    ax = axes[0]
    labels = [r"$K_4$ (even: $2\sqrt{3}$)", r"$K_5$ (odd: $\frac{5\sqrt{6}}{3}$)"]
    u_sp = [4.0, 5.0]
    r_sp = [4.0, 2 * np.sqrt(5)]
    h_sp = [2 * np.sqrt(3), 5 * np.sqrt(6) / 3]
    x = np.arange(2)
    w = 0.24
    ax.bar(x - w, u_sp, w, color="#64748b", edgecolor="#1e293b", label=r"Unsigned $s^{\mathrm{u}}(K_n) = n$", zorder=3)
    ax.bar(x, r_sp, w, color="#dc2626", edgecolor="#7f1d1d", label=r"Exact Real $\underline{s}^{\mathbb{R}}(K_n)$ ($4$, $2\sqrt{5}$)", zorder=3)
    ax.bar(x + w, h_sp, w, color="#7c3aed", edgecolor="#4c1d95", label=r"Exact $\mathbb{H}$ Optimum ($S_4$, $M_5/18$)", zorder=3)
    for i in range(2):
        ax.text(i - w, u_sp[i] + 0.08, f"{u_sp[i]:.3f}", ha="center", va="bottom", fontsize=7.8)
        ax.text(i, r_sp[i] + 0.08, f"{r_sp[i]:.3f}", ha="center", va="bottom", fontsize=7.8, color="#991b1b")
        ax.text(i + w, h_sp[i] + 0.08, f"{h_sp[i]:.3f}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#4c1d95")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel(r"Minimal Adjacency Spread $\underline{s}^{\mathbb{F}}(K_n)$ (lower is better)")
    ax.set_ylim(0, 6.0)
    ax.set_title(r"(a) Minimal Spread Separation on $K_4$ ($\mathbb{C}<\mathbb{R}$) & $K_5$ ($\mathbb{H}<\mathbb{C}$)", fontweight="bold", pad=8)
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(loc="upper left", frameon=True, fontsize=7.3)

    # Panel (b): Richardson condition number kappa(A_alpha(K_5, omega)) vs alpha in [0.55, 0.98]
    ax2 = axes[1]
    al = np.linspace(0.55, 0.98, 250)
    kap_u = (4 * al + (1 - al) * 4.0) / (4 * al - (1 - al) * 1.0)
    kap_p5 = (4 * al + (1 - al) * np.sqrt(5)) / (4 * al - (1 - al) * np.sqrt(5))
    kap_h5 = (4 * al + (1 - al) * np.sqrt(6)) / (4 * al - (1 - al) * (2 * np.sqrt(6) / 3))
    ax2.plot(al, kap_u, color="#64748b", lw=1.9, ls="--", label=r"Unsigned $K_5$: $\frac{4}{5\alpha - 1}$")
    ax2.plot(al, kap_p5, color="#dc2626", lw=1.9, ls="-.", label=r"Real Paley $P_5$: $\frac{4\alpha + (1-\alpha)\sqrt{5}}{4\alpha - (1-\alpha)\sqrt{5}}$")
    ax2.plot(al, kap_h5, color="#7c3aed", lw=2.2, label=r"Quaternionic $H_5$: $\frac{4\alpha + (1-\alpha)\sqrt{6}}{4\alpha - (1-\alpha)\frac{2\sqrt{6}}{3}}$")
    ax2.axvline(0.75, color="#15803d", ls=":", lw=1.3, label=r"Certified $\alpha = 3/4$: $\kappa(H_5) < 16/11 < \kappa(P_5)$")
    ax2.set_xlabel(r"Nikiforov Parameter $\alpha \in [0.55, 0.98]$")
    ax2.set_ylabel(r"Richardson Condition Number $\kappa(A_\alpha(K_5, \omega))$")
    ax2.set_ylim(1.0, 2.6)
    ax2.set_title(r"(b) Quaternionic Richardson Conditioning Advantage on $K_5$", fontweight="bold", pad=8)
    ax2.grid(True, ls="--", alpha=0.35)
    ax2.legend(loc="upper right", frameon=True, fontsize=7.1)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_odd_popoviciu_spread_and_richardson.png")
    plt.close(fig)


def fig3_a_alpha_spread_K33_phase() -> None:
    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    al = np.linspace(0.0, 1.0, 200)
    # Exact s_alpha(K_{3,3}, omega) = 2*(1 - alpha)*||B||_op; for K_{2,3}: sqrt(alpha^2 + 4*(1-alpha)^2*||B||^2)
    s_u = np.sqrt(al**2 + 4 * (1 - al)**2 * 6.0)
    s_r = np.sqrt(al**2 + 4 * (1 - al)**2 * 4.0)
    s_c = np.sqrt(al**2 + 4 * (1 - al)**2 * 3.0)
    ax.plot(al, s_u, color="#64748b", lw=2.0, ls="--", label=r"Unsigned / Max $\overline{s}_\alpha^{\mathbb{F}}(K_{2,3}) = \sqrt{\alpha^2 + 24(1-\alpha)^2}$ (all $\mathbb{F}$)")
    ax.plot(al, s_r, color="#dc2626", lw=2.0, label=r"Exact Real Min $\underline{s}_\alpha^{\mathbb{R}}(K_{2,3}) = \sqrt{\alpha^2 + 16(1-\alpha)^2}$")
    ax.plot(al, s_c, color="#2563eb", lw=2.1, label=r"Exact $\mathbb{C}=\mathbb{H}$ Min $\underline{s}_\alpha^{\mathbb{C}}(K_{2,3}) = \sqrt{\alpha^2 + 12(1-\alpha)^2}$")
    ax.fill_between(al, s_c, s_r, color="#dbeafe", alpha=0.55, label=r"Strict $\mathbb{C} < \mathbb{R}$ conditioning gap ($\forall\,\alpha \in [0, 1)$)")
    ax.set_xlabel(r"Nikiforov Parameter $\alpha \in [0, 1]$")
    ax.set_ylabel(r"$A_\alpha$-Spectral Spread $s_\alpha(K_{2, 3}, \omega)$")
    ax.set_ylim(0.5, 5.4)
    ax.set_title(r"Exact Closed-Form $A_\alpha$-Spread Envelope on Non-Regular $K_{2, 3}$ (Theorem 1.3)", fontweight="bold", pad=8)
    ax.grid(True, ls="--", alpha=0.35)
    ax.legend(loc="upper right", frameon=True, fontsize=7.6)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_a_alpha_spread_K23_envelope.png")
    plt.close(fig)


def main() -> int:
    fig1_bipartite_psd_collapse_and_mod4()
    fig2_odd_popoviciu_spread_and_richardson()
    fig3_a_alpha_spread_K33_phase()
    print("GENERATED 3 F67 FIGURES OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
