# SPDX-License-Identifier: MIT
"""JSON-driven vector PDF figure generator for F157 (Bipyramids vs. Double-Hub Cycle Cones)."""
from __future__ import annotations

import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = json.loads(ROOT.joinpath("data", "f157_verification_results.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)


def make_fig1() -> None:
    rows = DATA["rows"]
    od = [r for r in rows if r["n"] % 2 == 1]
    ev = [r for r in rows if r["n"] % 2 == 0]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.6))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Odd Distance Top Factor — Linear 4(n-4) vs Constant 4
    ax1.plot([r["n"] for r in od], [r["top_DB"] for r in od], "o-", color="#d62728", linewidth=1.8,
             label=r"Bipyramid $2K_1 \vee C_n$: $s_{\mathrm{top}}(D) = 4(n-4)$")
    ax1.plot([r["n"] for r in od], [r["top_DK"] for r in od], "s--", color="#1f77b4", linewidth=1.8,
             label=r"Double-hub $K_2 \vee C_n$: $s_{\mathrm{top}}(D) = 4$")
    ax1.set_xticks([r["n"] for r in od])
    ax1.set_ylim(0, 90)
    ax1.set_xlabel(r"Odd rim order $n$ ($v = n+2$)")
    ax1.set_ylabel(r"Top distance factor $s_{\mathrm{top}}(D)$")
    ax1.set_title(r"(a) Hub Edge Kills Odd Distance Scaling ($4$ vs. $4(n-4)$)", fontsize=9.2)
    ax1.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax1.grid(alpha=0.25, linestyle="--")

    # Panel (b): Even Distance Top Factor — Quadratic vs Linear n
    e_4m = [r for r in ev if r["n"] % 4 == 0 and r["n"] >= 8]
    e_2m = [r for r in ev if r["n"] % 4 == 2]
    ax2.plot([r["n"] for r in e_2m], [r["top_DB"] for r in e_2m], "o-", color="#9467bd", linewidth=1.8,
             label=r"$2K_1 \vee C_{4r+2}$: $n(n-4)$")
    ax2.plot([r["n"] for r in e_4m], [r["top_DB"] for r in e_4m], "^:", color="#ff7f0e", linewidth=1.8,
             label=r"$2K_1 \vee C_{4r}$ ($n\geq 8$): $n(n-4)/4$")
    ax2.plot([r["n"] for r in ev], [r["top_DK"] for r in ev], "s--", color="#2ca02c", linewidth=1.8,
             label=r"$K_2 \vee C_{2m}$: linear $s_{\mathrm{top}}(D)=n$")
    ax2.set_xticks([r["n"] for r in ev][::2])
    ax2.set_xlabel(r"Even rim order $n$")
    ax2.set_ylabel(r"Top distance factor $s_{\mathrm{top}}(D)$")
    ax2.set_title(r"(b) Even Distance Rank-1 Drop: $n(n-4)$ vs. Linear $n$", fontsize=9.2)
    ax2.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    fig.tight_layout(pad=1.1)
    fig.savefig(FIG_DIR.joinpath("fig1_bipyramid_vs_doublehub_distance.pdf"), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def make_fig2() -> None:
    rows = DATA["rows"]
    od = [r for r in rows if r["n"] % 2 == 1]
    ev = [r for r in rows if r["n"] % 2 == 0]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.6))
    fig.subplots_adjust(wspace=0.28)

    ax1.plot([r["n"] for r in od], [r["top_LB"] for r in od], "o-", color="#1f77b4", linewidth=1.7,
             label=r"$2K_1 \vee C_{2k+1}$: $n R_k / g_B$")
    ax1.plot([r["n"] for r in od], [r["top_LK"] for r in od], "s--", color="#d62728", linewidth=1.7,
             label=r"$K_2 \vee C_{2k+1}$: $(n+2) R_k / g_K$")
    ax1.set_yscale("log")
    ax1.set_xticks([r["n"] for r in od])
    ax1.set_xlabel(r"Odd rim order $n$")
    ax1.set_ylabel("Top Laplacian factor (log scale)")
    ax1.set_title(r"(a) Odd Chebyshev $R_k$ Critical Groups ($n$ vs. $n+2$)", fontsize=9.2)
    ax1.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax1.grid(alpha=0.25, linestyle="--")

    ax2.plot([r["n"] for r in ev], [r["top_LB"] for r in ev], "o-", color="#2ca02c", linewidth=1.7,
             label=r"Even Bipyramid $2K_1 \vee C_{2m}$: $s_{\mathrm{top}}(L)$")
    ax2.plot([r["n"] for r in ev], [r["top_LK"] for r in ev], "s--", color="#9467bd", linewidth=1.7,
             label=r"Even Double-hub $K_2 \vee C_{2m}$: $s_{\mathrm{top}}(L)$")
    ax2.set_yscale("log")
    ax2.set_xticks([r["n"] for r in ev][::2])
    ax2.set_xlabel(r"Even rim order $n = 2m$")
    ax2.set_ylabel(r"Top Laplacian factor $s_{\mathrm{top}}(L)$ (log)")
    ax2.set_title(r"(b) Even Chebyshev $U_{m-1}(2)$ Critical-Group Growth", fontsize=9.2)
    ax2.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    fig.tight_layout(pad=1.1)
    fig.savefig(FIG_DIR.joinpath("fig2_chebyshev_critical_groups.pdf"), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("F157_FIGS_OK: 2 JSON-driven vector PDFs generated")
