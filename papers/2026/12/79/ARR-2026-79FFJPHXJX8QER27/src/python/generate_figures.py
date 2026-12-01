#!/usr/bin/env python3
"""
generate_figures.py
Frontier F58 (ARR-2026-79FFJPHXJX8QER27) — Generate 3 publication-grade 300-DPI figures.
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

FIG_DIR = Path(__file__).resolve().parent.parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def fig1_quaternionic_dnn_lifting() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Panel (a): Pipeline diagram of Quaternionic Modulus-Squared DNN Lifting
    ax = axes[0]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.5)
    ax.axis("off")
    ax.set_title("(a) Quaternionic Modulus-Squared DNN Lifting (Theorem 1.1)", fontweight="bold", pad=8)

    boxes = [
        (0.3, 4.7, 9.4, 1.3, "#e8f1fa", "#1f4e79",
         r"Hermitian $A = A_+ - A_- \in \mathbb{H}^{n \times n}$ ($A_+, A_- \succeq 0$, $A_+ A_- = 0$)"
         + "\n" + r"Raw Hadamard fails over $\mathbb{H}$: $X \circ Y$ non-Hermitian; $(vv^*)^{\circ 2} \not\succeq 0$"),
        (0.3, 2.65, 9.4, 1.5, "#eaf7ea", "#216e39",
         r"Cyclic-Trace Gram Lifting: $\mathrm{Re}(pq) = \mathrm{Re}(qp)$ in $\mathbb{H}^{r \times r} \cong \mathbb{R}^{4r^2}$"
         + "\n" + r"$B^\pm_{uv} = |(A_\pm)_{uv}|^2 \in \mathrm{DNN}_n$,  $C \succeq 0$ ($C_{uv} = \mathrm{Re}(\overline{(A_+)_{uv}}(A_-)_{uv})$),  $C\mathbf{1}=0$"
         + "\n" + r"$B^+ + B^- - 2C = |A|^{\circ 2}$  and  $(s^\pm(A))^2 \leq \|A\|_F^2 \langle A(G), B^\pm \rangle$"),
        (0.3, 0.45, 4.45, 1.65, "#fff4e5", "#9c5700",
         r"Weighted $\chi_v(G)$ Law (Thm 1.2a)" + "\n"
         + r"$s^\pm(A) \leq \|A\|_F^2(1 - 1/\chi_v(G))$" + "\n"
         + r"$\chi_v(G) = \vartheta'(\overline{G}) \geq 1 + \max(s^+/s^-, s^-/s^+)$"),
        (5.25, 0.45, 4.45, 1.65, "#f3e8ff", "#5b21b6",
         r"2026 DNN Lift to $\mathbb{C},\mathbb{H}$ (Thm 1.2b)" + "\n"
         + r"$\min(s^+, s^-) \geq n - c(G)$" + "\n"
         + r"$\sqrt{s^\pm} \leq (1 - 1/\omega(G))\, n$"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        rect = plt.Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=1.6, zorder=2)
        ax.add_patch(rect)
        # Render plain bold heading cleanly without TeX \bf
        txt_clean = txt.replace(r"\bf ", "")
        ax.text(x + w / 2, y + h / 2, txt_clean, ha="center", va="center", fontsize=8.1, color="#111111", zorder=3)

    ax.annotate("", xy=(5.0, 4.18), xytext=(5.0, 4.68), arrowprops=dict(arrowstyle="->", lw=1.8, color="#1f4e79"))
    ax.annotate("", xy=(2.5, 2.13), xytext=(3.8, 2.63), arrowprops=dict(arrowstyle="->", lw=1.8, color="#216e39"))
    ax.annotate("", xy=(7.5, 2.13), xytext=(6.2, 2.63), arrowprops=dict(arrowstyle="->", lw=1.8, color="#216e39"))

    # Panel (b): Weighted vector-chromatic bound vs chromatic bound on C_5, K_3(10,10,1), K_5^H, K_4^H
    ax2 = axes[1]
    labels = [r"$C_5$" + "\n(unsigned)", r"$K_3$" + "\n(10,10,1)", r"$K_5^{\mathbb{H}}$" + "\n(simplex)", r"$K_4^{\mathbb{H}}$" + "\n($A^2=3I_4$)"]
    actual_max = [3 + math.sqrt(5), (401 + math.sqrt(801)) / 2, 12.0, 6.0]
    frob = [10.0, 402.0, 20.0, 12.0]
    chi_v_bound = [10.0 * (1 - 1 / math.sqrt(5)), 402.0 * (2 / 3), 20.0 * (4 / 5), 12.0 * (3 / 4)]
    chi_bound = [10.0 * (2 / 3), 402.0 * (2 / 3), 20.0 * (4 / 5), 12.0 * (3 / 4)]
    # Normalize by ||A||_F^2
    y_act = [a / f for a, f in zip(actual_max, frob)]
    y_chiv = [b / f for b, f in zip(chi_v_bound, frob)]
    y_chi = [b / f for b, f in zip(chi_bound, frob)]

    x = np.arange(len(labels))
    w = 0.25
    ax2.bar(x - w, y_act, w, label=r"Actual $\max(s^+, s^-) / \|A\|_F^2$", color="#2563eb", edgecolor="#1e3a8a")
    ax2.bar(x, y_chiv, w, label=r"Thm 1.2(a): $1 - 1/\chi_v(G)$", color="#16a34a", edgecolor="#14532d")
    ax2.bar(x + w, y_chi, w, label=r"Chromatic: $1 - 1/\chi(G)$", color="#f59e0b", edgecolor="#78350f")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=8.5)
    ax2.set_ylim(0.4, 0.92)
    ax2.set_ylabel(r"Normalized Max Square Energy $/ \|A\|_F^2$")
    ax2.set_title(r"(b) Vector-Chromatic Sharpness (Thm 1.2a)", fontweight="bold", pad=8)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_quaternionic_dnn_lifting_and_chiv.png")
    plt.close(fig)


def fig2_odd_cycles_and_frustration_gap() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2))

    # Panel (a): Exact sign-alternating odd-cycle imbalance s+(C_n) - s-(C_n) = (-1)^(m-1)*(2*sec(pi/n) - 2)
    ax1 = axes[0]
    ns = np.array([2 * m + 1 for m in range(1, 10)])
    diffs = np.array([((-1) ** ((n - 3) // 2)) * (2.0 / math.cos(math.pi / n) - 2.0) for n in ns])
    colors = ["#dc2626" if d > 0 else "#2563eb" for d in diffs]
    ax1.axhline(0, color="#111111", lw=1.0)
    ax1.bar(ns, diffs, width=1.1, color=colors, edgecolor="#111111", alpha=0.85, zorder=3)
    # Envelope curves +/- (2 sec(pi/n) - 2)
    x_cont = np.linspace(3, 19, 200)
    env = 2.0 / np.cos(np.pi / x_cont) - 2.0
    ax1.plot(x_cont, env, "--", color="#dc2626", lw=1.2, label=r"$+(2\sec(\pi/n)-2)$ ($n \equiv 3\;(\mathrm{mod}\;4)$)")
    ax1.plot(x_cont, -env, "--", color="#2563eb", lw=1.2, label=r"$-(2\sec(\pi/n)-2)$ ($n \equiv 1\;(\mathrm{mod}\;4)$)")
    ax1.scatter(ns, np.zeros_like(ns), color="#16a34a", s=38, zorder=5, label=r"Complex $iS$ orientation ($\Delta_s = 0$)")
    ax1.set_xticks(ns)
    ax1.set_xlabel(r"Odd Cycle Order $n = 2m + 1$")
    ax1.set_ylabel(r"Signed Imbalance $s^+(C_n) - s^-(C_n)$")
    ax1.set_title(r"(a) Exact Odd-Cycle Law vs. Complex $\Delta_s = 0$ (Thm 1.3a)", fontweight="bold", pad=8)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", frameon=True, fontsize=7.8)

    # Panel (b): Discrete Real Frustration Stability Gap on K_n^pm vs Complex Continuous Collapse
    ax2 = axes[1]
    n_vals = np.arange(4, 41)
    proved_gap = 4.0 * (n_vals - 2.0) / (n_vals + 2.0)
    kn1_gap = np.array([
        ((n - 3) + ((math.sqrt((n + 6) * (n - 2)) - (n - 4)) / 2.0) ** 2) - (n - 1)
        for n in n_vals
    ])
    ax2.plot(n_vals, kn1_gap, "-o", markersize=3.2, color="#dc2626", lw=2.0,
             label=r"$K_n^{(1-)}$ exact gap: $7 - 24/n + O(n^{-2})$")
    ax2.plot(n_vals, proved_gap, "-s", markersize=2.8, color="#2563eb", lw=2.0,
             label=r"Thm 1.3(b) universal lower bound: $4(n-2)/(n+2)$")
    ax2.axhline(7.0, color="#dc2626", linestyle=":", lw=1.1, alpha=0.7)
    ax2.axhline(4.0, color="#2563eb", linestyle=":", lw=1.1, alpha=0.7)
    ax2.axhline(0.0, color="#16a34a", linestyle="-", lw=2.2,
                label=r"Complex/Quaternionic $K_n^{\mathbb{C}}$ infimum gap $= 0$ ($\theta \to 0$)")
    ax2.fill_between(n_vals, 0.0, proved_gap, color="#2563eb", alpha=0.10, label=r"Forbidden real frustrated zone")
    ax2.set_xlabel(r"Complete Graph Order $n$")
    ax2.set_ylabel(r"Excess $\min(s^+, s^-) - (n - 1)$")
    ax2.set_ylim(-0.3, 7.6)
    ax2.set_title(r"(b) Discrete Real Frustration Gap on $K_n^\pm$ (Thm 1.3b)", fontweight="bold", pad=8)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="center right", frameon=True, fontsize=7.6)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_odd_cycles_and_frustration_gap.png")
    plt.close(fig)


def fig3_exhaustive_kn_and_phase_collapse() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2))

    # Panel (a): Exhaustive K_6^pm (1024 switching classes) distribution of min(s+, s-)
    ax1 = axes[0]
    # Exact values & counts from Suite 2 exhaustive audit
    vals = [5.0, 16 - 4 * math.sqrt(3), 10.610815, 12.0, 12.780167, 13.343146, 15.0]
    counts = [2, 30, 120, 30, 360, 90, 392]
    colors = ["#16a34a", "#dc2626", "#64748b", "#64748b", "#64748b", "#64748b", "#2563eb"]
    ax1.bar(vals, counts, width=0.42, color=colors, edgecolor="#111111", zorder=3)
    ax1.axvline(5.0, color="#16a34a", ls="--", lw=1.3, label=r"Floor $n-1 = 5$ (2 balanced/antibal.)")
    ax1.axvline(5.0 + 4.0 * 4.0 / 8.0, color="#7c3aed", ls=":", lw=1.8, label=r"Thm 1.3(b) proved gap $= 7.0$")
    ax1.axvline(16 - 4 * math.sqrt(3), color="#dc2626", ls="--", lw=1.3,
                label=r"Unique frust. min $K_6^{(1-)}$ ($16 - 4\sqrt{3} \approx 9.07$)")
    ax1.set_xlabel(r"Minimum Square Energy $\min\{s^+(K_6, \sigma),\, s^-(K_6, \sigma)\}$")
    ax1.set_ylabel("Number of Labeled Switching Classes")
    ax1.set_title(r"(a) Exhaustive $K_6^\pm$ Audit (All $1024$ Switching Classes)", fontweight="bold", pad=8)
    ax1.set_xlim(4.0, 16.0)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True, fontsize=7.7)

    # Panel (b): Continuous complex phase collapse K_n(e^{i theta}) vs discrete real gap (n = 4, 5, 6)
    ax2 = axes[1]
    thetas = np.linspace(0, math.pi, 180)
    for n, col in [(4, "#2563eb"), (5, "#16a34a"), (6, "#dc2626")]:
        gaps = []
        for th in thetas:
            A = np.ones((n, n), dtype=complex) - np.eye(n)
            A[0, 1] = np.exp(1j * th)
            A[1, 0] = np.exp(-1j * th)
            ev = np.linalg.eigvalsh(A)
            sm = np.sum(ev[ev < 0] ** 2)
            sp = np.sum(ev[ev > 0] ** 2)
            gaps.append(min(sp, sm) - (n - 1))
        ax2.plot(thetas / math.pi, gaps, color=col, lw=2.0, label=fr"$K_{n}^{{\mathbb{{C}}}}(e^{{i\theta}})$")
        # Mark theta = pi (real K_n^(1-))
        ax2.scatter([1.0], [gaps[-1]], color=col, s=45, zorder=5, edgecolor="#111111")
    ax2.set_xlabel(r"Single-Edge Magnetic Phase $\theta / \pi$ ($\theta = \pi \Rightarrow K_n^{(1-)}$)")
    ax2.set_ylabel(r"Frustration Excess $\min(s^+, s^-) - (n - 1)$")
    ax2.set_title(r"(b) Complex Phase Collapse vs. Real Jump", fontweight="bold", pad=8)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_exhaustive_kn_and_phase_collapse.png")
    plt.close(fig)


if __name__ == "__main__":
    fig1_quaternionic_dnn_lifting()
    fig2_odd_cycles_and_frustration_gap()
    fig3_exhaustive_kn_and_phase_collapse()
    print("GENERATED 3 FIGURES OK")
