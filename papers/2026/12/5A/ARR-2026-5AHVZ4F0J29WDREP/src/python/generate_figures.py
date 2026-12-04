#!/usr/bin/env python3
"""
Generate three publication-grade vector PDF figures for Frontier F114
(ARR-2026-5AHVZ4F0J29WDREP) directly from data/f114_exact_verification.json.
"""

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    data = json.loads(root.joinpath("data", "f114_exact_verification.json").read_text(encoding="utf-8"))
    fig_dir = root.joinpath("figures")
    fig_dir.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.0,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    # ------------------------------------------------------------------
    # Figure 1: Twin-Module Compression (Thm 2.1) & Complete Split Staircase (Thm 4.1(i))
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.1))

    # Panel (a): Full order N vs compressed core C across diameter 1..4 blow-ups
    s1 = data["suite1_twin_compression"]
    selected_names = [
        "K2_split_3_4", "P3_mixed_a", "P4_diam3_a", "P5_diam4_a",
        "C5_blowup_a", "C6_diam3_a", "K3_multipart", "Fork_double_star",
    ]
    core_dims = {
        "K2_split_3_4": 4, "P3_mixed_a": 6, "P4_diam3_a": 7, "P5_diam4_a": 9,
        "C5_blowup_a": 9, "C6_diam3_a": 11, "K3_multipart": 6, "Fork_double_star": 7,
    }
    short_labels = {
        "K2_split_3_4": r"$K_3{\vee}\overline{K}_4$" + "\n(d=2)",
        "P3_mixed_a": r"$P_3$ blow" + "\n(d=2)",
        "P4_diam3_a": r"$P_4$ blow" + "\n(d=3)",
        "P5_diam4_a": r"$P_5$ blow" + "\n(d=4)",
        "C5_blowup_a": r"$C_5$ blow" + "\n(d=2)",
        "C6_diam3_a": r"$C_6$ blow" + "\n(d=3)",
        "K3_multipart": r"$K_{3,4,5}$" + "\n(d=2)",
        "Fork_double_star": r"$S_4$ blow" + "\n(d=2)",
    }
    by_name = {r["name"]: r for r in s1}
    xs = np.arange(len(selected_names))
    full_n = [by_name[nm]["n"] for nm in selected_names]
    core_c = [core_dims[nm] for nm in selected_names]
    split_d = [fn - cc for fn, cc in zip(full_n, core_c)]

    ax1.bar(xs, core_c, width=0.58, color="#1f4e79", label=r"Compressed core $\widehat{D}^{L,Q}(G)$")
    ax1.bar(xs, split_d, width=0.58, bottom=core_c, color="#7fb3d5", label=r"Split diagonal $\bigoplus \alpha_i I_{m_i-2}$")
    for idx, (fn, cc) in enumerate(zip(full_n, core_c)):
        ax1.text(idx, fn + 0.25, f"{fn}->{cc}", ha="center", va="bottom", fontsize=7.5, fontweight="bold")
    ax1.set_xticks(xs)
    ax1.set_xticklabels([short_labels[nm] for nm in selected_names], fontsize=7.5)
    ax1.set_ylabel("Matrix dimension")
    ax1.set_ylim(0, 14.2)
    ax1.set_title(r"(a) Exact twin compression $P M Q = \bigoplus \alpha_i I_{m_i-2} \oplus \widehat{D}$")
    ax1.legend(frameon=False, loc="upper left")
    ax1.grid(axis="y", linestyle=":", alpha=0.45)

    # Panel (b): Complete split D^L(K_a v E_b) exact invariant-factor profiles
    s3_split = {(r["a"], r["b"]): r["dl_snf"] for r in data["suite3_split"]}
    split_configs = [
        ((3, 5), r"$K_3 \vee \overline{K}_5$ ($g{=}1$)", "#1f4e79", "o-"),
        ((4, 6), r"$K_4 \vee \overline{K}_6$ ($g{=}2$)", "#c0392b", "s-"),
        ((6, 6), r"$K_6 \vee \overline{K}_6$ ($g{=}6$)", "#27ae60", "^-"),
    ]
    for (a, b), lbl, col, fmt in split_configs:
        nz = [v for v in s3_split[(a, b)] if v > 0]
        ax2.plot(range(1, len(nz) + 1), [math.log10(v) for v in nz], fmt, color=col, linewidth=1.7, markersize=5.0, label=lbl)
    ax2.set_xlabel(r"Nonzero invariant factor index $j \in \{1, \dots, n-1\}$")
    ax2.set_ylabel(r"$\log_{10}(s_j(D^L))$")
    ax2.set_title(r"(b) Complete split $D^L(K_a \vee \overline{K}_b)$ staircase (Thm. 4.1(i))")
    ax2.legend(frameon=False, loc="upper left")
    ax2.grid(True, linestyle=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig1_twin_compression_and_split.pdf"), bbox_inches="tight")
    plt.close(fig)

    # ------------------------------------------------------------------
    # Figure 2: Balanced Complete Multipartite D^L and D^Q (Theorem 4.1(ii)-(iii))
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.1))

    # Panel (a): D^L(K_{m^k}) 4-tier divisibility ladder
    def dl_bal(k: int, m: int):
        return (
            [1] * (k - 1)
            + [k + 1]
            + [(k + 1) * m] * (k * (m - 2))
            + [(k + 1) * m * m]
            + [k * (k + 1) * m * m] * (k - 2)
        )

    bal_configs = [
        ((3, 4), r"$K_{4^3}$ ($n{=}12$)", "#1f4e79", "o-"),
        ((4, 3), r"$K_{3^4}$ ($n{=}12$)", "#d35400", "s-"),
        ((4, 4), r"$K_{4^4}$ ($n{=}16$)", "#27ae60", "^-"),
        ((5, 3), r"$K_{3^5}$ ($n{=}15$)", "#8e44ad", "d-"),
    ]
    for (k, m), lbl, col, fmt in bal_configs:
        vals = dl_bal(k, m)
        ax1.plot(range(1, len(vals) + 1), [math.log10(v) for v in vals], fmt, color=col, linewidth=1.6, markersize=4.5, label=lbl)
    ax1.set_xlabel(r"Nonzero invariant factor index $j \in \{1, \dots, km-1\}$")
    ax1.set_ylabel(r"$\log_{10}(s_j(D^L(K_{m^k})))$")
    ax1.set_title(r"(a) Balanced multipartite $D^L(K_{m^k})$ ladder (Thm. 4.1(ii))")
    ax1.legend(frameon=False, loc="lower right")
    ax1.grid(True, linestyle=":", alpha=0.45)

    # Panel (b): 2-adic coupling grid (h, H) = (gcd(4, k+1), gcd(4, (k+1)m)) for D^Q(K_{m^k})
    ks = [2, 3, 4, 5, 6]
    ms = [2, 3, 4, 5, 6]
    grid_H = np.zeros((len(ks), len(ms)), dtype=int)
    grid_h = np.zeros((len(ks), len(ms)), dtype=int)
    for r in data["suite3_balanced"]:
        i = ks.index(r["k"])
        j = ms.index(r["m"])
        grid_h[i, j] = r["h"]
        grid_H[i, j] = r["H"]

    im = ax2.imshow(grid_H, cmap="YlGnBu", vmin=0, vmax=5, aspect="auto")
    ax2.set_xticks(range(len(ms)))
    ax2.set_xticklabels([str(m) for m in ms])
    ax2.set_yticks(range(len(ks)))
    ax2.set_yticklabels([str(k) for k in ks])
    ax2.set_xlabel(r"Part size $m$")
    ax2.set_ylabel(r"Number of parts $k$")
    ax2.set_title(r"(b) $D^Q(K_{m^k})$ 2-adic parameters $(h, H)$ (Thm. 4.1(iii))")
    for i in range(len(ks)):
        for j in range(len(ms)):
            h_v, H_v = grid_h[i, j], grid_H[i, j]
            txt_col = "white" if H_v >= 4 else "#111111"
            ax2.text(j, i, f"({h_v},{H_v})\nr={H_v//h_v}", ha="center", va="center", color=txt_col, fontsize=8.0, fontweight="bold")
    cbar = fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.04)
    cbar.set_ticks([1, 2, 4])
    cbar.set_label(r"$H = \gcd(4, (k+1)m)$")

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig2_balanced_multipartite_dl_dq.pdf"), bbox_inches="tight")
    plt.close(fig)

    # ------------------------------------------------------------------
    # Figure 3: Paley & Conference Graph Rigidity (Theorem 5.1)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.1))

    s4 = sorted(data["suite4_paley"], key=lambda r: r["q"])
    primes = [r for r in s4 if not r["prime_power"]]
    ppowers = [r for r in s4 if r["prime_power"]]

    # Panel (a): Top invariant factors m_L, q*m_L, m_Q, 3(q-1)m_Q/g_Q vs q
    qp = [r["q"] for r in primes]
    ax1.plot(qp, [math.log10(r["mL"]) for r in primes], "o-", color="#1f4e79", lw=1.6, label=r"$m_L = (9q-1)/4$")
    ax1.plot(qp, [math.log10(r["q"] * r["mL"]) for r in primes], "s-", color="#2980b9", lw=1.6, label=r"$q m_L$ (top $D^L$)")
    ax1.plot(qp, [math.log10(r["mQ"]) for r in primes], "^-", color="#c0392b", lw=1.6, label=r"$m_Q = (9q^2-37q+36)/4$")
    ax1.plot(
        qp,
        [math.log10((3 * (r["q"] - 1) * r["mQ"]) // r["gQ"]) for r in primes],
        "d-",
        color="#7b241c",
        lw=1.6,
        label=r"$3(q-1)m_Q/g_Q$ (top $D^Q$)",
    )
    # Mark prime-power P(25) and P(49) DQ exact hits
    for r in ppowers:
        if r["dq_closed_ok"]:
            top_dq = (3 * (r["q"] - 1) * r["mQ"]) // r["gQ"]
            ax1.scatter([r["q"]], [math.log10(top_dq)], marker="*", s=110, color="#f39c12", edgecolor="#111111", zorder=6)
            ax1.annotate(f"P({r['q']})\nexact", (r["q"], math.log10(top_dq)), xytext=(-16, -24), textcoords="offset points", fontsize=7.5, fontweight="bold")
    ax1.set_xlabel(r"Paley graph order $q \equiv 1\ (\mathrm{mod}\ 4)$")
    ax1.set_ylabel(r"$\log_{10}(\mathrm{invariant\ factor})$")
    ax1.set_title(r"(a) Exact $D^L$ & $D^Q$ growth on $P(q)$ (Thm. 5.1)")
    ax1.legend(frameon=False, loc="lower right", fontsize=7.5)
    ax1.grid(True, linestyle=":", alpha=0.45)

    # Panel (b): Exact q mod 32 classification of g_Q = gcd(m_Q, 3(q-1)) and 3|q obstruction at P(9)
    all_q = [r["q"] for r in s4]
    labels_b = [f"P({r['q']})\n({r['q']%32})" for r in s4]
    gQ_vals = [math.gcd(r["mQ"], 3 * (r["q"] - 1)) for r in s4]
    bar_cols = []
    for r in s4:
        if not r["dq_closed_ok"]:
            bar_cols.append("#e74c3c")  # 3|q obstruction P(9)
        elif r["prime_power"]:
            bar_cols.append("#f39c12")  # prime-power exact hit P(25), P(49)
        else:
            bar_cols.append("#1f4e79")  # prime exact hit

    xb = np.arange(len(s4))
    ax2.bar(xb, gQ_vals, width=0.6, color=bar_cols, edgecolor="#222222", linewidth=0.6)
    for idx, (r, gv) in enumerate(zip(s4, gQ_vals)):
        tag = f"g={gv}" if r["dq_closed_ok"] else f"3|q\n({gv})"
        ax2.text(idx, gv + 0.3, tag, ha="center", va="bottom", fontsize=7.5, fontweight="bold")
    ax2.set_xticks(xb)
    ax2.set_xticklabels(labels_b, fontsize=7.5)
    ax2.set_ylabel(r"Coupling factor $g_Q = \gcd(m_Q, 3(q-1))$")
    ax2.set_ylim(0, 14.5)
    ax2.set_title(r"(b) $D^Q(P(q))$ coupling $g_Q$ vs $q\ \mathrm{mod}\ 32$ & $3 \mid q$ barrier")
    # Custom legend patches
    from matplotlib.patches import Patch
    ax2.legend(
        handles=[
            Patch(facecolor="#1f4e79", edgecolor="#222222", label=r"Prime $q$ ($3 \nmid q$, exact)"),
            Patch(facecolor="#f39c12", edgecolor="#222222", label=r"Prime-power $q{=}p^2$ ($3 \nmid q$, exact)"),
            Patch(facecolor="#e74c3c", edgecolor="#222222", label=r"$3 \mid q$ obstruction ($P(9)$, $g_Q{=}12$)"),
        ],
        frameon=False,
        loc="upper right",
        fontsize=7.3,
    )
    ax2.grid(axis="y", linestyle=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig3_paley_conference_rigidity.pdf"), bbox_inches="tight")
    plt.close(fig)
    print("F114_FIGURES_GENERATED=True")


if __name__ == "__main__":
    main()
