#!/usr/bin/env python3
"""
generate_figures.py
Generates 3 publication-quality vector PDF figures for Frontier F98 (ARR-2026-7X0PMES86C9BRRB1).
"""
from __future__ import annotations

import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

HERE = Path(__file__).resolve()
FIG_DIR = HERE.parent.parent.parent / "figures"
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
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def quad15_y(m: int) -> int:
    if m == 0:
        return 0
    if m == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, m + 1):
        a, b = b, -b - 4 * a
    return b


def quad15_z(k: int) -> int:
    return quad15_y(k + 1) + 2 * quad15_y(k)


def strip_factor(val: int, p: int) -> int:
    if val == 0:
        return 0
    while val % p == 0:
        val //= p
    return val


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    # Panel (a): Universal F2-parity dichotomy & switching invariance schematic
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title("(a) Seidel Switching & Universal $\\mathbb{F}_2$-Parity Dichotomy", fontweight="bold", pad=8)

    boxes = [
        (0.5, 7.6, 9.0, 1.8, "#E8F0FE", "#1A56DB",
         "Seidel Matrix $S(G) = J_N - I_N - 2A(G)$\n"
         "Switching: $S(G^X) = D_X S(G) D_X \\cong_{\\mathbb{Z}} S(G)$  |  $S(\\overline{G}) = -S(G)$"),
        (0.5, 4.4, 4.2, 2.4, "#E6F4EA", "#137333",
         "Even Order $N = 2m$\n"
         "$(J_N - I_N)^2 \\equiv I_N$ (mod 2)\n"
         "All $s_1, \\dots, s_N$ ODD\n"
         "$\\mathrm{nullity}(S(G)) = 0$ always"),
        (5.3, 4.4, 4.2, 2.4, "#FEF3C7", "#B45309",
         "Odd Order $N = 2k + 1$\n"
         "$\\mathrm{rank}_{\\mathbb{F}_2}(S(G)) = N - 1$\n"
         "$s_1, \\dots, s_{N-1}$ ODD; $s_N$ EVEN/0\n"
         "$\\mathrm{nullity}(S(G)) \\in \\{0, 1\\}$ always"),
        (0.5, 0.9, 9.0, 2.5, "#F3E8FF", "#6D28D9",
         "Cone-Switching Identity: $S(K_1 + G) \\cong_{\\mathbb{Z}} S(K_1 \\sqcup G)$\n"
         "Arrowhead Core: $1 \\oplus S(K_{m_1,\\dots,m_n}) \\sim_{\\mathbb{Z}} I_{N-n} \\oplus \\mathcal{B}_{n+1}$\n"
         "Bipartite Collapse: $K_{a,b} \\sim E_N \\Rightarrow \\mathrm{SNF}_{\\mathbb{Z}}(S(K_{a,b})) = \\mathrm{diag}(1^{N-1}, N-1)$"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.18", facecolor=fc, edgecolor=ec, linewidth=1.4)
        ax1.add_patch(rect)
        ax1.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8.3, color="#111827")

    ax1.annotate("", xy=(2.6, 6.95), xytext=(3.8, 7.55), arrowprops=dict(arrowstyle="->", color="#1A56DB", lw=1.4))
    ax1.annotate("", xy=(7.4, 6.95), xytext=(6.2, 7.55), arrowprops=dict(arrowstyle="->", color="#1A56DB", lw=1.4))
    ax1.annotate("", xy=(5.0, 3.55), xytext=(2.6, 4.35), arrowprops=dict(arrowstyle="->", color="#6D28D9", lw=1.2, ls="--"))
    ax1.annotate("", xy=(5.0, 3.55), xytext=(7.4, 4.35), arrowprops=dict(arrowstyle="->", color="#6D28D9", lw=1.2, ls="--"))

    # Panel (b): Exact Uniform Turan S(K_{m^n}) invariant-factor staircase for m = 4, n = 3, 4, 5
    colors = ["#1A56DB", "#D97706", "#059669"]
    markers = ["o", "s", "^"]
    for idx, n in enumerate([3, 4, 5]):
        m = 4
        diag = [1] * (n * m - n + 1) + [2 * m - 1] * (n - 2) + [(2 * m - 1) * ((n - 2) * m + 1)]
        xs = list(range(1, len(diag) + 1))
        ys = [math.log10(x) for x in diag]
        ax2.step(xs, ys, where="mid", color=colors[idx], lw=1.8, label=f"$K_{{4^{n}}}$ ($N={n*m}$)")
        ax2.scatter(xs, ys, color=colors[idx], marker=markers[idx], s=22, zorder=4)

    ax2.set_title("(b) Uniform Turán Staircases $\\log_{10} s_i(S(K_{4^n}))$", fontweight="bold", pad=8)
    ax2.set_xlabel("Invariant-factor index $i$")
    ax2.set_ylabel("$\\log_{10} s_i(S(K_{4^n}))$")
    ax2.set_ylim(-0.1, 2.2)
    ax2.grid(True, alpha=0.25, linestyle="--")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.9)

    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig1_switching_and_turan.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    # Panel (a): Square-free Paley(q) vs bordered C_{q+1} multiplicity split
    qs = [5, 13, 17, 29, 37]
    x = list(range(len(qs)))
    w = 0.28
    mult_1 = [(q + 1) // 2 for q in qs]
    mult_q = [(q - 3) // 2 for q in qs]
    mult_0 = [1 for _ in qs]

    ax1.bar([i - w for i in x], mult_1, width=w, color="#1A56DB", label="mult$(1) = (q+1)/2$")
    ax1.bar(x, mult_q, width=w, color="#059669", label="mult$(q) = (q-3)/2$")
    ax1.bar([i + w for i in x], mult_0, width=w, color="#DC2626", label="mult$(0) = 1$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"Paley({q})" for q in qs])
    ax1.set_ylabel("Invariant-factor multiplicity")
    ax1.set_title("(a) Square-Free Conference SNF Multiplicities ($q \\equiv 1$ mod $4$)", fontweight="bold", pad=8)
    ax1.grid(True, axis="y", alpha=0.25, linestyle="--")
    ax1.legend(loc="upper left", frameon=True)

    # Panel (b): Prime-square Paley(p^2) vs bordered C_{p^2+1} 3-tier split (p=3,5,7)
    ps = [3, 5, 7]
    x2 = list(range(len(ps)))
    m1 = [((p + 1) // 2) ** 2 for p in ps]
    mp = [((p - 1) ** 2) // 2 for p in ps]
    mp2 = [((p + 1) // 2) ** 2 - 2 for p in ps]

    ax2.bar([i - w for i in x2], m1, width=w, color="#1A56DB", label="mult$(1) = ((p+1)/2)^2$")
    ax2.bar(x2, mp, width=w, color="#D97706", label="mult$(p) = (p-1)^2/2$")
    ax2.bar([i + w for i in x2], mp2, width=w, color="#7C3AED", label="mult$(p^2) = ((p+1)/2)^2 - 2$")
    ax2.set_xticks(x2)
    ax2.set_xticklabels([f"Paley(${p}^2={p*p}$)" for p in ps])
    ax2.set_ylabel("Nonzero invariant-factor multiplicity")
    ax2.set_title("(b) Prime-Square Paley($p^2$) Three-Tier Splitting Contrast", fontweight="bold", pad=8)
    ax2.grid(True, axis="y", alpha=0.25, linestyle="--")
    ax2.legend(loc="upper left", frameon=True)

    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig2_conference_paley_snf.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))

    # Panel (a): Cycle S(C_n) (n=6..32) top two invariant factors log10
    ns_odd = [n for n in range(7, 32, 2)]
    ns_even = [n for n in range(6, 33, 2)]
    odd_s_top = []
    odd_s_mid = []
    for n in ns_odd:
        k = (n - 1) // 2
        zk = abs(quad15_z(k))
        h = math.gcd(strip_factor(abs(n - 5), 5), zk)
        odd_s_mid.append(math.log10(zk))
        odd_s_top.append(math.log10((abs(n - 5) * zk) // h))

    even_s_top = []
    even_s_mid = []
    for n in ns_even:
        m = n // 2
        ym = abs(quad15_y(m))
        g3 = math.gcd(3, abs(n - 5))
        h = math.gcd(strip_factor(abs(n - 5), 5), ym)
        even_s_mid.append(math.log10(g3 * ym))
        even_s_top.append(math.log10((3 * abs(n - 5) * ym) // (g3 * h)))

    ax1.plot(ns_odd, odd_s_top, "o-", color="#1A56DB", lw=1.6, ms=4.5, label="Odd $C_{2k+1}$: $\\log_{10} s_n$")
    ax1.plot(ns_odd, odd_s_mid, "o--", color="#60A5FA", lw=1.3, ms=4.0, label="Odd $C_{2k+1}$: $\\log_{10} |z_k|$")
    ax1.plot(ns_even, even_s_top, "s-", color="#DC2626", lw=1.6, ms=4.5, label="Even $C_{2m}$: $\\log_{10} s_n$")
    ax1.plot(ns_even, even_s_mid, "s--", color="#F59E0B", lw=1.3, ms=4.0, label="Even $C_{2m}$: $\\log_{10}(g_m|y_m|)$")
    ax1.set_title("(a) $\\mathcal{O}_{\\mathbb{Q}(\\sqrt{-15})}$ Cycle SNF Growth ($6 \\leq n \\leq 32$)", fontweight="bold", pad=8)
    ax1.set_xlabel("Cycle order $n$")
    ax1.set_ylabel("$\\log_{10}(\\text{invariant factor})$")
    ax1.grid(True, alpha=0.25, linestyle="--")
    ax1.legend(loc="upper left", frameon=True, fontsize=7.8)

    # Panel (b): Wheel S(W_{n+1}) gcd spikes d_n = gcd(n, |z_k| or |y_m|) across 3 <= n <= 24
    wn = list(range(3, 25))
    dn_vals = []
    bar_cols = []
    for n in wn:
        if n % 2 == 1:
            dn = math.gcd(n, abs(quad15_z((n - 1) // 2)))
            bar_cols.append("#1A56DB" if dn > 1 else "#CBD5E1")
        else:
            dn = math.gcd(n, abs(quad15_y(n // 2)))
            bar_cols.append("#059669" if dn > 1 else "#CBD5E1")
        dn_vals.append(dn)

    ax2.bar(wn, dn_vals, color=bar_cols, edgecolor="#1F2937", linewidth=0.6)
    for n, d in zip(wn, dn_vals):
        if d > 1:
            ax2.text(n, d + 0.2, str(d), ha="center", va="bottom", fontsize=8, fontweight="bold")
    ax2.set_title("(b) Wheel Seidel Resonance Spikes $d_n = s_{n-1}(S(W_{n+1}))$ ($3 \\leq n \\leq 24$)", fontweight="bold", pad=8)
    ax2.set_xlabel("Rim length $n$ in $W_{n+1} = K_1 + C_n$")
    ax2.set_ylabel("Resonance factor $d_n$")
    ax2.set_ylim(0, max(dn_vals) + 1.5)
    ax2.set_xticks(range(3, 25, 3))
    ax2.grid(True, axis="y", alpha=0.25, linestyle="--")

    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig3_cycles_wheels_quad15.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("GENERATED_3_F98_FIGURES_OK")
