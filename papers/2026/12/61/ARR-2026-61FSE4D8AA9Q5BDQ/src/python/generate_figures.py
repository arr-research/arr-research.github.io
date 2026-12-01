#!/usr/bin/env python3
"""
generate_figures.py — Deterministic 3-figure generator for AIRR Frontier F37
(ARR-2026-61FSE4D8AA9Q5BDQ). Reads data/verification_summary.json and outputs
three publication-grade 300-DPI PNG figures in figures/.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

PROJ = Path(__file__).resolve().parents[2]
DATA = json.loads((PROJ / "data" / "verification_summary.json").read_text(encoding="utf-8"))
FIG_DIR = PROJ / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "mathtext.fontset": "dejavusans",
    "font.size": 9.0,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.0,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.8,
})


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(11.4, 4.9), dpi=300)
    ax.set_xlim(0, 11.4)
    ax.set_ylim(0, 4.9)
    ax.axis("off")

    ax.text(
        5.7, 4.62,
        r"Optimal Eigenfunction Bases & Fourier Dichotomy for Generalized Paley Graphs $\mathrm{GP}(q^2, e)$",
        ha="center", va="center", fontsize=11.6, fontweight="bold", color="#102542"
    )
    ax.text(
        5.7, 4.30,
        r"Exact coset Parseval spectrum, universal $E_{\theta_-}$/$E_{\theta_+}$ optimal eigenbases (odd & even $q$), and $m=2$ multiplicative Fourier dichotomy",
        ha="center", va="center", fontsize=8.6, color="#334E68"
    )

    pillars = [
        (
            0.22, "#EBF4FF", "#2B6CB0",
            "PILLAR 1 — Theorem 1.1\nExact Coset Parseval & Optimal Bases",
            r"Norm-1 subgroup $H = U_e$ ($|H| = m = (q+1)/e$):" + "\n"
            r"$f_0 = \mathbf{1}_{u_1 H} - \mathbf{1}_{u_2 H}$, $\pi(u_1)\pi(u_2)=(-1)^m$, $\pi(u_1)\neq\pi(u_2)$" + "\n\n"
            r"$\bullet$ Exact min. support $2m = 2|\theta_-|$ (tight $K_{m,m}$)" + "\n"
            r"$\bullet$ 3-line kernel-line Gauss sum $\gamma_j(a)\in\{q-m,-m\}$" + "\n"
            r"$\bullet$ $S_{k_{\mathrm{shift}}} = 0 \Rightarrow f_0 \in E_{\theta_-}$ (purely spectral!)" + "\n"
            r"$\bullet$ $S_j = (2m^2+\delta_j m(m-1))q > 0$ ($\forall j \neq k_{\mathrm{shift}}$)" + "\n\n"
            r"$\Rightarrow$ Single affine orbit spans 100% of $E_{\theta_-}$!"
        ),
        (
            3.96, "#FFF5F5", "#C53030",
            "PILLAR 2 — Theorem 1.2\nm=2 Multiplicative Fourier Dichotomy",
            r"Extremal 4-support regime $m=2$, $e=(q+1)/2$:" + "\n"
            r"Shifted $f_s(x)=f_0(x+u_1)$ supported on 3 pts in $\mathbb{F}_{q^2}^\times$." + "\n\n"
            r"$\widehat{f_s}(\chi) = 0 \Longleftrightarrow \chi(\frac{w-1}{-2}), \chi(\frac{-w-1}{-2}) = e^{\pm i\pi/3}$" + "\n\n"
            r"$\bullet$ $\mathbf{q \equiv 2\ (\mathrm{mod}\ 3)}$: $\eta^{2(q-1)}=1$, $3\nmid 2(q-1)$" + "\n"
            r"  $\Rightarrow$ ZERO vanishing chars; FULL Fourier basis!" + "\n"
            r"$\bullet$ $\mathbf{q \equiv 1\ (\mathrm{mod}\ 3)}$: exact discrete-log obstruction!" + "\n"
            r"  First counterexample: $q=31$ (8 zeros on 2/7 pairs)"
        ),
        (
            7.70, "#F0FFF4", "#2F855A",
            "PILLAR 3 — Theorem 1.3\nChar-2 Extension & Parity Rigidity",
            r"1. Even characteristic $q = 2^k$, odd $e \mid (2^k+1)$:" + "\n"
            r"   $(e-1)/2$ disjoint $2m$-support eigenfunctions on $U$" + "\n"
            r"   (e.g. $\mathrm{GP}(8^2,3)$ on $\mathbb{F}_{64}$, $\mathrm{GP}(32^2,11)$ on $\mathbb{F}_{1024}$)." + "\n\n"
            r"2. Positive eigenspace $E_{\theta_+}$ ($V_{k_{\mathrm{shift}}}$ irrep):" + "\n"
            r"   $2q$-support clique-line differences span 100% of $E_{\theta_+}$." + "\n\n"
            r"3. Universal 2-power-order parity non-vanishing:" + "\n"
            r"   $\widehat{f_s}(\chi) \equiv 2m-1 \equiv 1\ (\mathrm{mod}\ \mathfrak{P}_2) \neq 0$ ($\forall m\geq 2$)."
        ),
    ]

    for x0, fc, ec, title, body in pillars:
        box = patches.FancyBboxPatch(
            (x0, 0.22), 3.48, 3.80,
            boxstyle="round,pad=0.05,rounding_size=0.14",
            facecolor=fc, edgecolor=ec, linewidth=1.6
        )
        ax.add_patch(box)
        hdr = patches.FancyBboxPatch(
            (x0, 3.36), 3.48, 0.66,
            boxstyle="round,pad=0.05,rounding_size=0.12",
            facecolor=ec, edgecolor=ec, linewidth=1.0
        )
        ax.add_patch(hdr)
        ax.text(
            x0 + 1.74, 3.69, title,
            ha="center", va="center", fontsize=9.4, fontweight="bold", color="white"
        )
        ax.text(
            x0 + 0.14, 3.20, body,
            ha="left", va="top", fontsize=7.45, color="#1A202C", linespacing=1.45
        )

    fig.tight_layout(pad=0.25)
    fig.savefig(FIG_DIR / "fig1_gp_eigenbases_architecture.png", dpi=300)
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=300)

    # Panel (a): Exact Coset Parseval Spectrum S_j across representative odd & char-2 GP(q^2, e)
    s1 = DATA["suite1_exact_eigenfunction_and_parseval"]["instances"]
    gp11_6 = [r for r in s1 if r["label"] == "GP(11^2, 6)"][0]
    gp32_11 = [r for r in s1 if r["label"] == "GP(32^2, 11) [char 2]"][0]

    # Plot GP(32^2, 11) [char 2] exact S_0..S_10
    j_vals = np.arange(len(gp32_11["S_exact"]))
    s_vals = gp32_11["S_exact"]
    cols1 = ["#718096" if v == 0 else ("#C53030" if v == 768 else "#2F855A") for v in s_vals]
    bars1 = ax1.bar(j_vals, s_vals, width=0.62, color=cols1, edgecolor="#1A202C", linewidth=0.85)
    for bar, v in zip(bars1, s_vals):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 18, f"{v}",
                 ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#1A202C")
    ax1.set_xticks(j_vals)
    ax1.set_xticklabels([f"$C_{{{j}}}$" for j in j_vals], fontsize=7.8)
    ax1.set_ylabel(r"Exact Parseval energy $S_j = \sum_{a\in C_j}|\widehat{f_0}(a)|^2$")
    ax1.set_ylim(0, 1080)
    ax1.set_title(r"(a) Exact Coset Energy $S_j$ on Char-2 $\mathrm{GP}(32^2, 11)$ ($m=3$)", fontweight="bold", color="#102542")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    leg1 = [
        patches.Patch(facecolor="#718096", edgecolor="#1A202C", label=r"$S_0 = 0$ ($f_0 \in E_{\theta_-}$)"),
        patches.Patch(facecolor="#2F855A", edgecolor="#1A202C", label=r"$\delta_j=0$: $2m^2 q = 576$"),
        patches.Patch(facecolor="#C53030", edgecolor="#1A202C", label=r"$\delta_j=1$: $(2m^2+m(m-1))q = 768$"),
    ]
    ax1.legend(handles=leg1, loc="upper center", fontsize=7.2, frameon=True, framealpha=0.95)

    # Panel (b): Certified Full-Rank Optimal Eigenbasis Dimensions (Suite 2: E_- & Suite 4: E_+)
    s2 = DATA["suite2_full_rank_E_minus_optimal_eigenbases"]["eigenbasis_instances"]
    s4 = {r["label"]: r for r in DATA["suite4_full_rank_E_plus_clique_eigenbases"]["e_plus_eigenbasis_instances"]}
    common = [r for r in s2 if r["label"] in s4]
    lbl2 = [r["label"].replace(" [char 2]", "\n[char 2]") for r in common]
    d_minus = [r["certified_modP_rank"] for r in common]
    d_plus = [s4[r["label"]]["certified_modP_rank"] for r in common]
    x2 = np.arange(len(common))
    w = 0.37
    b_m = ax2.bar(x2 - w / 2, d_minus, width=w, color="#2B6CB0", edgecolor="#1A365D",
                  linewidth=0.85, label=r"$E_{\theta_-}$ optimal basis (supp $2m$)")
    b_p = ax2.bar(x2 + w / 2, d_plus, width=w, color="#DD6B20", edgecolor="#7B341E",
                  linewidth=0.85, label=r"$E_{\theta_+}$ clique-line basis (supp $2q$)")
    for rect in b_m:
        h = rect.get_height()
        ax2.text(rect.get_x() + rect.get_width() / 2, h + 1.5, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#1A365D")
    for rect in b_p:
        h = rect.get_height()
        ax2.text(rect.get_x() + rect.get_width() / 2, h + 1.5, f"{int(h)}",
                 ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#7B341E")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(lbl2, rotation=24, ha="right", fontsize=7.5)
    ax2.set_ylabel("Certified exact mod-$P$ eigenbasis dimension")
    ax2.set_ylim(0, 106)
    ax2.set_title("(b) Exact Full-Rank Eigenbases for Both $E_{\\theta_-}$ and $E_{\\theta_+}$", fontweight="bold", color="#102542")
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper left", fontsize=7.4, frameon=True, framealpha=0.94)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig2_parseval_and_full_eigenbases.png", dpi=300)
    plt.close(fig)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=300)

    # Panel (a): Suite 3 m=2 Multiplicative Fourier Dichotomy across all 16 odd primes 5..61
    s3 = DATA["suite3_m2_multiplicative_fourier_dichotomy"]["by_prime"]
    primes = [r["p"] for r in s3]
    full_cnt = [r["full_basis_pairs"] for r in s3]
    van_cnt = [len(r["vanishing_pairs"]) for r in s3]
    x = np.arange(len(primes))
    cols = ["#2F855A" if r["p_mod_3"] == 2 else "#2B6CB0" for r in s3]
    ax1.bar(x, full_cnt, width=0.62, color=cols, edgecolor="#1A202C", linewidth=0.8)
    ax1.bar(x, van_cnt, bottom=full_cnt, width=0.62, color="#C53030", edgecolor="#742A2A", linewidth=0.8)
    for idx_p, (fc, vc, p) in enumerate(zip(full_cnt, van_cnt, primes)):
        tot = fc + vc
        lbl_txt = f"{fc}/{tot}" if vc > 0 else f"{tot}"
        ax1.text(idx_p, tot + 0.35, lbl_txt, ha="center", va="bottom",
                 fontsize=7.0, fontweight="bold", color="#C53030" if vc > 0 else "#1A202C")
    ax1.set_xticks(x)
    ax1.set_xticklabels([str(p) for p in primes], fontsize=7.4)
    ax1.set_xlabel(r"Odd prime $p$ ($e = (p+1)/2$, $m=2$, support size $4$)")
    ax1.set_ylabel("Valid $(r_1, r_2)$ pairs on norm-1 circle $U$")
    ax1.set_ylim(0, 17.5)
    ax1.set_title(r"(a) $m=2$ Multiplicative Fourier Dichotomy ($5 \leq p \leq 61$)", fontweight="bold", color="#102542")
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    leg3 = [
        patches.Patch(facecolor="#2F855A", edgecolor="#1A202C", label=r"$p \equiv 2\ (\mathrm{mod}\ 3)$: 0 zeros (100% basis)"),
        patches.Patch(facecolor="#2B6CB0", edgecolor="#1A202C", label=r"$p \equiv 1\ (\mathrm{mod}\ 3)$: 0-zero basis pairs"),
        patches.Patch(facecolor="#C53030", edgecolor="#742A2A", label=r"Vanishing obstruction ($p=31$: 2/7 pairs)"),
    ]
    ax1.legend(handles=leg3, loc="upper left", fontsize=7.1, frameon=True, framealpha=0.94)

    # Panel (b): Support Compression Ratio (2q clique-line vs 2(q+1)/e optimal E_-) across Suite 1
    s1 = DATA["suite1_exact_eigenfunction_and_parseval"]["instances"]
    lbl_s = [r["label"].replace(" [char 2]", "*") for r in s1]
    supp_opt = [r["support_size"] for r in s1]
    supp_line = [2 * r["q"] for r in s1]
    y = np.arange(len(s1))
    h = 0.36
    ax2.barh(y - h / 2, supp_line, height=h, color="#CBD5E0", edgecolor="#4A5568", linewidth=0.75,
             label=r"Parallel-line support $2q$")
    ax2.barh(y + h / 2, supp_opt, height=h, color="#2B6CB0", edgecolor="#1A365D", linewidth=0.75,
             label=r"Optimal norm-1 support $2(q+1)/e$")
    for idx_y, (so, sl) in enumerate(zip(supp_opt, supp_line)):
        ax2.text(sl + 0.9, idx_y - h / 2, f"{sl}", va="center", ha="left", fontsize=6.9, color="#4A5568")
        ax2.text(so + 0.9, idx_y + h / 2, f"{so}", va="center", ha="left", fontsize=6.9, fontweight="bold", color="#1A365D")
    ax2.set_yticks(y)
    ax2.set_yticklabels(lbl_s, fontsize=7.3)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 74)
    ax2.set_xlabel("Eigenfunction support cardinality (* = characteristic 2)")
    ax2.set_title("(b) Optimal Support Compression vs. Line Support (12 Instances)", fontweight="bold", color="#102542")
    ax2.grid(axis="x", linestyle="--", alpha=0.35)
    ax2.legend(loc="upper right", fontsize=7.2, frameon=True, framealpha=0.95)

    fig.tight_layout(pad=0.8)
    fig.savefig(FIG_DIR / "fig3_m2_fourier_dichotomy_and_compression.png", dpi=300)
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"[F37 FIGURES OK] Generated 3 publication-grade figures in {FIG_DIR}")


if __name__ == "__main__":
    main()
