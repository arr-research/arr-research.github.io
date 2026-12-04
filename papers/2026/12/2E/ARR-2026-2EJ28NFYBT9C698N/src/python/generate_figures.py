#!/usr/bin/env python3
"""
generate_figures.py — Publication-grade vector PDF figures for Frontier F113
(ARR-2026-2EJ28NFYBT9C698N): Universal Integral Symplectic Smith Normal Forms
of Skew-Adjacency Matrices and Tournaments.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def setup_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.2,
        "axes.labelsize": 9.5,
        "legend.fontsize": 7.8,
        "xtick.labelsize": 8.4,
        "ytick.labelsize": 8.4,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def make_fig1(fig_dir: Path, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1), dpi=300)

    # Panel (a): Theorem 2.1 — Exact rank 2*floor(n/2) & odd-Pfaffian rigidity across 36 random tournaments (n=3..14)
    rand_rows = [r for r in data["suite1"] if "trial" in r]
    ev_n = [r["n"] for r in rand_rows if r["n"] % 2 == 0]
    ev_rk = [r["rank"] for r in rand_rows if r["n"] % 2 == 0]
    od_n = [r["n"] for r in rand_rows if r["n"] % 2 == 1]
    od_rk = [r["rank"] for r in rand_rows if r["n"] % 2 == 1]
    ns = np.arange(3, 15)
    ax1.plot(ns, 2 * (ns // 2), color="#444444", lw=1.2, ls="--", label=r"Universal rank $2\lfloor n/2 \rfloor$")
    ax1.scatter(ev_n, ev_rk, color="#1f5a8a", s=46, edgecolors="#111", lw=0.6, zorder=4, label=r"Even $n$: full rank $n$, odd $|\mathrm{Pf}(S(T))|$")
    ax1.scatter(od_n, od_rk, color="#c04c2f", marker="s", s=46, edgecolors="#111", lw=0.6, zorder=4, label=r"Odd $n$: rank $n-1$, nullity $1$, odd $f_i$")
    ax1.set_xticks(ns)
    ax1.set_xlabel(r"Tournament order $n$")
    ax1.set_ylabel(r"Exact integral rank $\mathrm{rank}(S(T))$")
    ax1.set_title(r"(a) Theorem 2.1: Universal Tournament Rank & Odd Pfaffians")
    ax1.grid(True, alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): True entrywise skew-conference matrix C_8 bordered from Paley tournament PT(7)
    q = 7
    qr = set((x * x) % q for x in range(1, q))
    SP = np.array([[0 if i == j else (1 if ((j - i) % q) in qr else -1) for j in range(q)] for i in range(q)])
    C8 = np.zeros((8, 8), dtype=int)
    C8[0, 1:] = 1
    C8[1:, 0] = -1
    C8[1:, 1:] = SP
    ax2.imshow(C8, cmap="coolwarm", vmin=-1.3, vmax=1.3, interpolation="nearest", aspect="equal")
    for i in range(8):
        for j in range(8):
            val = int(C8[i, j])
            ax2.text(j, i, f"{val:+d}" if val != 0 else "0", ha="center", va="center", fontsize=8.0, color="#111111", fontweight="bold" if val != 0 else "normal")
    ax2.axhline(0.5, color="#111111", lw=1.3, ls="--")
    ax2.axvline(0.5, color="#111111", lw=1.3, ls="--")
    ax2.set_xticks(range(8))
    ax2.set_yticks(range(8))
    ax2.set_xticklabels([r"$\infty$", "0", "1", "2", "3", "4", "5", "6"])
    ax2.set_yticklabels([r"$\infty$", "0", "1", "2", "3", "4", "5", "6"])
    ax2.set_title(r"(b) Paley Skew-Conference $C_8$ ($C_8^2 = -7 I_8$)")
    ax2.set_xlabel(r"$\mathrm{SNF}(C_8) = (1^4, 7^4)$, $\mathrm{SNF}(S(PT(7))) = (1^4, 7^2, 0)$")

    fig.tight_layout()
    fig.savefig(fig_dir / "fig1_odd_pfaffian_and_paley_skew.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig2(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1), dpi=300)

    # Panel (a): Theorem 3.1 — Transitive-Module Parity-Collapse on PT(7)[TT_{m_1},...,TT_{m_7}]
    labels = [r"$m=(2^7)$", r"$m=(4,2,4,2^2,4,2)$", r"$m=(2,3,2,3,2,3,2)$", r"$m=(1,2,3,4,3,2,1)$", r"$m=(3^7)$", r"$m=(3,5,3,1,3,5,1)$"]
    ambient_N = [14, 20, 17, 16, 21, 21]
    odd_O = [0, 0, 3, 4, 7, 7]
    unit_extracted = [N - o for N, o in zip(ambient_N, odd_O)]
    xs = np.arange(len(labels))
    ax1.bar(xs, unit_extracted, color="#1f5a8a", label=r"Symplectic unit pivots $N - |O|$ (extracted over $\mathbb{Z}$)")
    ax1.bar(xs, odd_O, bottom=unit_extracted, color="#c04c2f", label=r"Residual induced subdigraph $S(PT(7)[O])$")
    ax1.set_xticks(xs)
    ax1.set_xticklabels(labels, rotation=22, ha="right", fontsize=7.6)
    ax1.set_ylabel(r"Matrix dimension $N$")
    ax1.set_title(r"(a) Theorem 3.1: Transitive-Module Parity Collapse")
    ax1.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.4)

    # Panel (b): Theorem 5.1(i)-(ii) — Paley Tournament PT(q) Symplectic Multiplicity Split
    qs = [3, 7, 11, 19, 23, 31, 43, 47]
    xs2 = np.arange(len(qs))
    ones = [(q + 1) // 2 for q in qs]
    q_mult = [(q - 3) // 2 for q in qs]
    zeros = [1 for _ in qs]
    ax2.bar(xs2, ones, color="#1f5a8a", label=r"Multiplicity of $1$: $(q+1)/2$ (even)")
    ax2.bar(xs2, q_mult, bottom=ones, color="#c04c2f", label=r"Multiplicity of $q$: $(q-3)/2$ (even)")
    ax2.bar(xs2, zeros, bottom=[a + b for a, b in zip(ones, q_mult)], color="#333333", label=r"Nullity ($0$): $1$")
    ax2.set_xticks(xs2)
    ax2.set_xticklabels([f"q={q}" for q in qs])
    ax2.set_ylabel(r"Invariant-factor multiplicity count")
    ax2.set_title(r"(b) Theorem 5.1(ii): Paley Tournament $\mathrm{SNF}(S(PT(q)))$")
    ax2.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.4)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig2_parity_collapse_and_paley.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig3(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1), dpi=300)

    # Panel (a): Theorem 4.1(ii) & 5.1(iii) — Paley Oriented Join PT(q1) -> PT(q2) exact Pfaffian log10 grid
    qs = [3, 7, 11, 19, 23]
    mat = np.zeros((len(qs), len(qs)))
    for i, q1 in enumerate(qs):
        for j, q2 in enumerate(qs):
            # |Pf(PT(q1) -> PT(q2))| = q1^((q1+1)/4) * q2^((q2+1)/4)
            log10_pf = ((q1 + 1) / 4.0) * np.log10(q1) + ((q2 + 1) / 4.0) * np.log10(q2)
            mat[i, j] = log10_pf
    im = ax1.imshow(mat, cmap="viridis", aspect="equal")
    for i, q1 in enumerate(qs):
        for j, q2 in enumerate(qs):
            ax1.text(j, i, f"{mat[i, j]:.1f}", ha="center", va="center", fontsize=8.0,
                     color="white" if mat[i, j] < 11.0 else "#111111", fontweight="bold")
    ax1.set_xticks(range(len(qs)))
    ax1.set_yticks(range(len(qs)))
    ax1.set_xticklabels([f"PT({q})" for q in qs])
    ax1.set_yticklabels([f"PT({q})" for q in qs])
    ax1.set_title(r"(a) Theorem 4.1(ii): $\log_{10}|\mathrm{Pf}(PT(q_1) \to PT(q_2))|$")
    ax1.set_xlabel(r"Right factor $PT(q_2)$")
    ax1.set_ylabel(r"Left factor $PT(q_1)$")
    fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.04)

    # Panel (b): Theorem 5.1(iii) — Top invariant factor q1*q2 of PT(q1) -> PT(q2) across pairs
    pairs = [
        (r"$PT(3)\!\to\!PT(3)$", 9, 1),
        (r"$PT(3)\!\to\!PT(7)$", 21, 7),
        (r"$PT(3)\!\to\!PT(11)$", 33, 11),
        (r"$PT(7)\!\to\!PT(7)$", 49, 7),
        (r"$PT(7)\!\to\!PT(11)$", 77, 11),
        (r"$PT(11)\!\to\!PT(11)$", 121, 11),
    ]
    xs = np.arange(len(pairs))
    tops = [p[1] for p in pairs]
    pens = [p[2] for p in pairs]
    w = 0.36
    ax2.bar(xs - w / 2, pens, width=w, color="#5a8bbd", edgecolor="#1f5a8a", lw=0.8, label=r"Lower torsion scale $\max(q_1, q_2)$ (or $1$)")
    b2 = ax2.bar(xs + w / 2, tops, width=w, color="#d96b43", edgecolor="#8c2d19", lw=0.8, label=r"Top torsion factor $q_1 q_2$")
    ax2.set_xticks(xs)
    ax2.set_xticklabels([p[0] for p in pairs], rotation=22, ha="right", fontsize=7.8)
    ax2.set_ylabel(r"Invariant factor value")
    ax2.set_title(r"(b) Theorem 5.1(iii): Paley Oriented-Join Torsion Scales")
    ax2.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.5)
    for rect, val in zip(b2, tops):
        ax2.text(rect.get_x() + rect.get_width() / 2, val + 2.2, str(val), ha="center", va="bottom", fontsize=7.8)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig3_oriented_join_pfaffian.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    setup_style()
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "data" / "f113_exact_verification.json").read_text(encoding="utf-8"))
    fig_dir = root / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir, data)
    make_fig2(fig_dir)
    make_fig3(fig_dir)
    print("F113_FIGURES_GENERATED=True")


if __name__ == "__main__":
    main()
