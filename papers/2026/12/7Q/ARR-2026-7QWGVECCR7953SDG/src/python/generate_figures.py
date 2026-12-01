#!/usr/bin/env python3
"""Generate 3 publication-grade 300 DPI figures for Frontier F56 (ARR-2026-7QWGVECCR7953SDG)."""
from __future__ import annotations

import math
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = pathlib.Path(__file__).resolve().parents[2] / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "legend.fontsize": 9,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "figure.facecolor": "white",
    "axes.facecolor": "#fbfcfe",
    "axes.grid": True,
    "grid.alpha": 0.3,
    "grid.linestyle": "--",
})

C_ASYM = 3.0 / (2.0 ** (7.0 / 3.0))  # 0.5952753944...


def make_fig1() -> None:
    """Fig 1: Proof architecture of Theorem 1.1 (3-way partition & exact O(k) error cancellation)."""
    fig, ax = plt.subplots(figsize=(11.2, 5.4), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 52)
    ax.axis("off")

    def box(x, y, w, h, title, body, fc, ec, title_color="#0f172a"):
        p = FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.4",
            facecolor=fc, edgecolor=ec, linewidth=1.6
        )
        ax.add_patch(p)
        ax.text(x + w / 2, y + h - 1.5, title, ha="center", va="top",
                fontsize=9.6, fontweight="bold", color=title_color)
        ax.text(x + w / 2, y + (h - 2.6) / 2, body, ha="center", va="center",
                fontsize=8.4, color="#1e293b", linespacing=1.58)

    def arrow(x1, y1, x2, y2, color="#334155"):
        arr = FancyArrowPatch(
            (x1, y1), (x2, y2), arrowstyle="-|>,head_length=6,head_width=3.6",
            color=color, linewidth=1.5, mutation_scale=1.0
        )
        ax.add_patch(arr)

    ax.text(
        50, 50.2,
        "Theorem 1.1 Proof Architecture: 3-Way Projection Partition & Exact $O(k)$ Secondary Error",
        ha="center", va="top", fontsize=12.2, fontweight="bold", color="#0f172a"
    )

    # Top input box (explicit 2-line spacing for clean display-style \sum limits)
    p_top = FancyBboxPatch(
        (15, 38.2), 70, 9.5, boxstyle="round,pad=0.6,rounding_size=1.4",
        facecolor="#eef2ff", edgecolor="#3730a3", linewidth=1.6
    )
    ax.add_patch(p_top)
    ax.text(50, 46.5, "Ky Fan Rank-$k$ Orthogonal Projection $P$ over $\\mathbb{F} \\in \\{\\mathbb{R},\\mathbb{C},\\mathbb{H}\\}$",
            ha="center", va="top", fontsize=9.8, fontweight="bold", color="#1e1b4b")
    ax.text(50, 43.3, "$w_u = P_{uu} \\in [0,1],\\quad \\sum_u w_u = k,\\quad \\sum_{v\\neq u}|P_{uv}|^2 = w_u(1-w_u)$",
            ha="center", va="center", fontsize=8.6, color="#1e293b")
    ax.text(50, 39.7, "$S_k(L(G,\\omega)) - e(G) \\leq \\sum_{uv \\in E} (w_u + w_v - 1 + 2|P_{uv}|)$",
            ha="center", va="center", fontsize=8.6, color="#1e293b")

    # Three vertex set columns
    box(
        2.0, 22.4, 30.0, 12.2,
        "Core $S_+ = \\{w_u \\geq 1/2\\}$",
        "$s_+ = |S_+|,\\; x = s_+ - W_+ \\leq W_+$\n"
        "$E(S_+,S_+)$: $(W_+^2 - x^2)/2 + \\sqrt{(W_++x)W_+ x}$\n"
        "$\\leq W_+^2/2 - x^2/2 + W_+\\sqrt{x} + \\frac{1}{2}x^{3/2}$",
        "#fef2f2", "#b91c1c", "#7f1d1d"
    )
    box(
        35.0, 22.4, 30.0, 12.2,
        "Cross Edges $E(S_+, M\\cup T)$",
        "$w_u+w_v-1 = w_u w_v - (1-w_u)(1-w_v)$\n"
        "$1-w_v > 1/2 \\Rightarrow 2\\sqrt{d_0 w_u(1-w_u)} - \\frac{1}{2}d_0(1-w_u)$\n"
        "$\\leq 2 w_u$ (exact SOS) $\\Rightarrow W_+(W_M+W_T) + 2W_+$",
        "#ecfdf5", "#047857", "#064e3b"
    )
    box(
        68.0, 22.4, 30.0, 12.2,
        "Middle $M$ & Tail $T$",
        "$M=\\{1/4<w_u<1/2\\}:\\; |M|\\leq 4W_M \\Rightarrow 4W_M^{3/2}$\n"
        "$T=\\{w_u\\leq 1/4\\}:\\; E(M,T)\\cup E(T,T) \\leq 4 W_T$\n"
        "Quadratic slack $-(W_M^2 + W_T^2)/2$ absorbs to $\\leq 224$",
        "#eff6ff", "#1d4ed8", "#1e3a8a"
    )

    arrow(34, 38.6, 17, 35.0)
    arrow(50, 38.6, 50, 35.0)
    arrow(66, 38.6, 83, 35.0)

    # Bottom synthesis boxes
    box(
        2.0, 10.6, 46.5, 8.8,
        "Zero-Calculus Quartic Young & Perturbation (Lean Thms 2–3)",
        "$W_+\\sqrt{x} - \\frac{1-\\delta}{2}x^2 \\leq \\frac{3}{2^{7/3}(1-\\delta)^{1/3}} W_+^{4/3}$    and    "
        "$\\frac{1}{2}x^{3/2} - \\frac{\\delta}{2}x^2 \\leq \\frac{27}{512\\delta^3}$\n"
        "Choose $\\delta = \\frac{1}{2} k^{-1/3}$ with $(1-\\delta)^{-1/3} \\leq 1 + \\frac{2}{3}\\delta$",
        "#fff7ed", "#c2410c", "#7c2d12"
    )
    box(
        51.5, 10.6, 46.5, 8.8,
        "Exact Quadratic & Constant Absorption (Lean Thm 3)",
        "$W_+^2/2 + W_+(W_M+W_T) = k^2/2 - (W_M+W_T)^2/2$\n"
        "$4W_M^{3/2} - W_M^2/2 \\leq 216$    and    $4W_T - W_T^2/2 \\leq 8$   ($216+8=224$)",
        "#f0fdf4", "#15803d", "#14532d"
    )

    arrow(17, 22.4, 22, 19.8)
    arrow(50, 22.4, 66, 19.8)
    arrow(83, 22.4, 80, 19.8)

    # Final bottom theorem box
    box(
        10.0, 1.0, 80.0, 6.8,
        "Universal Sharp Ceiling across $\\mathbb{R}, \\mathbb{C}, \\mathbb{H}$ (Matched by Taylor & Singer 2-Blow-Ups)",
        "$S_k(L(G,\\omega)) \\;\\leq\\; e(G) + k(k+1)/2 + (3/2^{7/3})\\,k^{4/3} + (9/4)\\,k + 224 \\qquad (\\forall\\, G,\\; \\omega:E\\to S(\\mathbb{F}),\\; k\\geq 1)$",
        "#faf5ff", "#7e22ce", "#581c87"
    )
    arrow(30, 10.6, 38, 8.2)
    arrow(70, 10.6, 62, 8.2)

    fig.tight_layout(pad=0.3)
    fig.savefig(OUT_DIR / "fig1_magnetic_brouwer_architecture.png", dpi=300)
    plt.close(fig)


def make_fig2() -> None:
    """Fig 2: Exact k^(4/3) convergence of Taylor, Singer, Hadamard + global m=2 optimality."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), dpi=300)

    # Panel (a): Normalized excess E / k^(4/3) vs k
    q_singer = [2, 3, 4, 5, 7, 11, 19, 37, 71, 151]
    k_singer = [2 * (q**3 + q**2 + q + 1) - (q**2 + q + 1) for q in q_singer]
    r_singer = [
        ((3 * q**4 - 2 * q**3 + 2 * q**2 - q) / 2.0) / (k ** (4.0 / 3.0))
        for q, k in zip(q_singer, k_singer)
    ]

    q_taylor = [3, 5, 7, 11, 19, 37, 71, 151]
    k_taylor = [2 * (q**3 + 1) - (q**2 - q + 1) for q in q_taylor]
    r_taylor = [
        (1.5 * q * (q - 1) * (q**2 - q + 1)) / (k ** (4.0 / 3.0))
        for q, k in zip(q_taylor, k_taylor)
    ]

    t_had = [1, 2, 3, 4, 5, 6, 7]
    k_had = [8**t - (4**t + 2**t) // 2 for t in t_had]
    r_had = [
        ((4**t * (2**t) * (2**t - 1)) / 2.0 - (4**t + 2**t) * (4**t + 2**t - 2) / 8.0) / (k ** (4.0 / 3.0))
        for t, k in zip(t_had, k_had)
    ]

    ax1.axhline(C_ASYM, color="#b91c1c", linestyle="--", linewidth=1.8,
                label=r"Universal limit $3/2^{7/3} \approx 0.5953$")
    ax1.axhline(0.375, color="#64748b", linestyle=":", linewidth=1.5,
                label=r"Hadamard limit $3/8 = 0.3750$")
    ax1.plot(k_singer, r_singer, "-o", color="#1d4ed8", linewidth=1.8, markersize=5.5,
             label=r"Complex Singer $\mathrm{PG}(3,q)$ ($m=2$)")
    ax1.plot(k_taylor, r_taylor, "-s", color="#047857", linewidth=1.8, markersize=5.2,
             label=r"Real Taylor two-graphs ($m=2$)")
    ax1.plot(k_had, r_had, "-^", color="#d97706", linewidth=1.6, markersize=5.5,
             label=r"Real graphical Hadamard $(H_4^{\mathrm{graph}})^{\otimes t}$")

    ax1.set_xscale("log")
    ax1.set_xlim(4, 1.5e7)
    ax1.set_ylim(0.05, 0.65)
    ax1.set_xlabel(r"Eigenvalue count $k$ (log scale)")
    ax1.set_ylabel(r"Normalized Brouwer excess $E(G,\omega;k)\,/\,k^{4/3}$")
    ax1.set_title(r"(a) Exact Convergence to $3/2^{7/3}$ across $\mathbb{R},\mathbb{C},\mathbb{H}$")
    ax1.legend(loc="lower right", framealpha=0.95)

    # Annotate verified finite witnesses
    ax1.annotate("Singer $q=2$\n($k=23, E=+19$)", xy=(23, r_singer[0]), xytext=(8, 0.49),
                 fontsize=8.2, color="#1d4ed8",
                 arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.0))
    ax1.annotate("Taylor $q=5$\n($k=231, E=+630$)", xy=(231, r_taylor[1]), xytext=(1400, 0.42),
                 fontsize=8.2, color="#047857",
                 arrowprops=dict(arrowstyle="->", color="#047857", lw=1.0))

    # Panel (b): Blow-up optimality curve f(m) = (2m - 1) / (2 m^(4/3))
    ms = np.linspace(0.65, 5.5, 400)
    fm = (2.0 * ms - 1.0) / (2.0 * (ms ** (4.0 / 3.0)))
    ax2.plot(ms, fm, color="#4338ca", linewidth=2.2, label=r"$f(m) = \frac{2m-1}{2\,m^{4/3}}$")
    ax2.axhline(C_ASYM, color="#b91c1c", linestyle="--", linewidth=1.4, alpha=0.85,
                label=r"Global max $3/2^{7/3} \approx 0.5953$")

    int_m = [1, 2, 3, 4, 5]
    int_f = [(2 * m - 1) / (2 * (m ** (4.0 / 3.0))) for m in int_m]
    colors = ["#475569", "#dc2626", "#475569", "#475569", "#475569"]
    sizes = [55, 115, 55, 55, 55]
    ax2.scatter(int_m, int_f, c=colors, s=sizes, zorder=5, edgecolors="white", linewidth=1.2)
    for m, y in zip(int_m, int_f):
        if m == 1:
            ax2.text(m + 0.14, y - 0.045, f"$m=1$\n({y:.4f})", ha="left", va="top", fontsize=8.3, color="#334155")
        elif m == 2:
            ax2.text(m, y + 0.020, f"Unique opt $m=2$\n($3/2^{{7/3}}\\approx 0.5953$)", ha="center", va="bottom",
                     fontsize=8.4, fontweight="bold", color="#b91c1c")
        elif m == 3:
            ax2.text(m + 0.05, y + 0.028, f"$m=3$\n({y:.4f})", ha="center", va="bottom", fontsize=8.3, color="#334155")
        else:
            ax2.text(m, y - 0.032, f"$m={m}$\n({y:.4f})", ha="center", va="top", fontsize=8.3, color="#334155")

    ax2.set_xlim(0.6, 5.5)
    ax2.set_ylim(0.28, 0.675)
    ax2.set_xlabel(r"Blow-up multiplicity $m$")
    ax2.set_ylabel(r"Asymptotic coefficient $f(m)$")
    ax2.set_title(r"(b) Unique Integer Optimality of $m=2$ (Lean Thm 7)")
    ax2.legend(loc="lower right", framealpha=0.95)

    fig.tight_layout(pad=1.0)
    fig.savefig(OUT_DIR / "fig2_exact_k43_convergence_and_m_opt.png", dpi=300)
    plt.close(fig)


def make_fig3() -> None:
    """Fig 3: Finite-k quantum separation, K_{k+2}^{(1-)} curve, and exhaustive Sturm audit."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), dpi=300)

    # Panel (a): Small-k Brouwer excess comparison
    ks = np.arange(1, 13)
    single_neg = 0.5 * (np.sqrt(ks**2 + 8 * ks) - ks - 2)
    ax1.axhline(0.0, color="#0f172a", linewidth=1.4, linestyle="-",
                label=r"Unsigned $L(G)$ & signless $Q(G)$ ceiling ($E \leq 0$)")
    ax1.plot(ks, single_neg, "-o", color="#047857", linewidth=2.0, markersize=5.2,
             label=r"$K_{k+2}^{(1-)}$ (1 neg. edge): $\frac{\sqrt{k^2+8k}-k-2}{2}$")

    # Key finite-k landmarks
    pts_real = [
        (2, math.sqrt(5) - 2, r"Real $K_4^{(1-)}$ ($\sqrt{5}-2\approx 0.236$)", (4.2, 0.12)),
        (3, 3 * math.sqrt(5) - 6, r"Icosa. $K_6^\pm$" "\n" r"($3\sqrt{5}-6\approx 0.708$)", (4.6, 0.88)),
        (4, 1.0, r"$2$-blow-up $K_3^{(-)}$" "\n" r"($E=+1$, exact)", (4.3, 1.72)),
    ]
    pts_complex = [
        (2, 2 * math.sqrt(3) - 3, r"$\mathbb{Z}[i]$ SIC $K_4^{\mathbb{C}}$" "\n" r"($2\sqrt{3}-3\approx 0.464$)", (1.1, 1.48)),
        (6, 3.0, r"$\mathbb{Z}[\omega]$ Hesse $K_9^{\mathbb{C}}$" "\n" r"($E=+3$, exact)", (7.2, 2.72)),
    ]
    for x, y, lbl, xy_txt in pts_real:
        ax1.scatter([x], [y], color="#047857", s=70, zorder=5, edgecolors="white")
        ax1.annotate(lbl, xy=(x, y), xytext=xy_txt, fontsize=8.0, color="#065f46",
                     arrowprops=dict(arrowstyle="->", color="#047857", lw=1.0))
    for x, y, lbl, xy_txt in pts_complex:
        ax1.scatter([x], [y], color="#dc2626", marker="D", s=75, zorder=6, edgecolors="white")
        ax1.annotate(lbl, xy=(x, y), xytext=xy_txt, fontsize=8.2, fontweight="bold", color="#b91c1c",
                     arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.1))

    # Highlight k=2 quantum gap bar
    ax1.vlines(2.0, math.sqrt(5) - 2, 2 * math.sqrt(3) - 3, colors="#dc2626", linestyles=":", linewidth=2.2)
    ax1.set_xlim(0.7, 12.4)
    ax1.set_ylim(-0.22, 3.55)
    ax1.set_xticks(range(1, 13))
    ax1.set_xlabel(r"Eigenvalue count $k$")
    ax1.set_ylabel(r"Brouwer excess $S_k(L(G,\omega)) - e(G) - k(k+1)/2$")
    ax1.set_title(r"(a) Universal $k\geq 2$ Breakdown & Finite-$k$ Quantum Separation")
    ax1.legend(loc="upper left", framealpha=0.95, fontsize=8.1)

    # Panel (b): Exhaustive Sturm audit histogram on all 729 signed graphs (n=4, k=2)
    import itertools
    edges4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    ex_n4 = []
    for vals in itertools.product((-1, 0, 1), repeat=6):
        A = np.zeros((4, 4))
        e = 0
        for (i, j), v in zip(edges4, vals):
            if v != 0:
                A[i, j] = A[j, i] = v
                e += 1
        L = np.diag(np.abs(A).sum(axis=1)) - A
        ev = np.sort(np.linalg.eigvalsh(L))[::-1]
        ex_n4.append(ev[0] + ev[1] - e - 3.0)

    ax2.hist(ex_n4, bins=32, color="#3b82f6", alpha=0.78, edgecolor="#1e3a8a", linewidth=0.7,
             label=r"All $729$ signed graphs ($n=4, k=2$)")
    ax2.axvline(0.0, color="#0f172a", linestyle="-", linewidth=1.3, label="Brouwer threshold ($E = 0$)")
    ax2.axvline(math.sqrt(5) - 2, color="#047857", linestyle="--", linewidth=1.8,
                label=r"Real signed max: $\sqrt{5}-2$ ($48$ hits)")
    ax2.axvline(2 * math.sqrt(3) - 3, color="#dc2626", linestyle="-.", linewidth=2.0,
                label=r"Complex $\mathbb{Z}[i]$ SIC $K_4^{\mathbb{C}}$: $2\sqrt{3}-3$")

    ax2.axvspan(math.sqrt(5) - 2, 2 * math.sqrt(3) - 3, color="#fee2e2", alpha=0.55)
    ax2.annotate(
        "Quantum Gap\n($\\approx 1.97\\times$)",
        xy=(0.35, 92), xytext=(-1.95, 92),
        ha="center", va="center", fontsize=8.4, fontweight="bold", color="#b91c1c",
        bbox=dict(facecolor="#fff1f2", edgecolor="#dc2626", boxstyle="round,pad=0.3", lw=1.0),
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.3),
    )

    ax2.set_xlim(-3.2, 0.65)
    ax2.set_xlabel(r"Brouwer excess $S_2(L) - e(G) - 3$")
    ax2.set_ylabel("Number of labeled signed graphs")
    ax2.set_title(r"(b) Exhaustive $n=4$ Signed Audit ($729$ Graphs) vs. $\mathbb{C}$ SIC")
    ax2.legend(loc="upper left", framealpha=0.95, fontsize=8.2)

    fig.tight_layout(pad=1.0)
    fig.savefig(OUT_DIR / "fig3_finite_k_quantum_separation_and_counterexamples.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("Generated all 3 figures in", OUT_DIR)
