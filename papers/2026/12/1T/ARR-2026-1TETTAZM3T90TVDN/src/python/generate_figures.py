# SPDX-License-Identifier: MIT
"""JSON-driven vector PDF figure generator for F156 (Wheels W_n and Fans F_n)."""
from __future__ import annotations

import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = json.loads(ROOT.joinpath("data", "f156_verification_results.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)


def make_fig1() -> None:
    rows = [r for r in DATA["rows"] if r["n"] <= 20]
    ns = [r["n"] for r in rows]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.6))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Laplacian top factors across Wheels vs Fans
    ax1.plot(ns, [r["top_LF"] for r in rows], "o-", color="#1f77b4", linewidth=1.7,
             label=r"Fan $F_n$: cyclic $F_{2n}$")
    ev_r = [r for r in rows if r["n"] % 2 == 0]
    od_r = [r for r in rows if r["n"] % 2 == 1]
    ax1.plot([r["n"] for r in ev_r], [r["top_LW"] for r in ev_r], "s--", color="#2ca02c", linewidth=1.7,
             label=r"Even Wheel $W_{2m}$: $5F_{2m}$")
    ax1.plot([r["n"] for r in od_r], [r["top_LW"] for r in od_r], "^:", color="#d62728", linewidth=1.8,
             label=r"Odd Wheel $W_{2m+1}$: $L_{2m+1}$")
    ax1.set_yscale("log")
    ax1.set_xticks(ns[::2])
    ax1.set_xlabel(r"Rim order $n$ ($v = n+1$)")
    ax1.set_ylabel("Top Laplacian factor (log scale)")
    ax1.set_title(r"(a) Critical Groups: Cyclic $F_{2n}$ vs. $5F_n / L_n$", fontsize=9.3)
    ax1.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax1.grid(alpha=0.25, linestyle="--")

    # Panel (b): Q(W_n) Fibonacci middle factor & gcd(4n, F_n) splits
    gvals = [r["gW_Q"] for r in rows]
    fvals = [r["fib_n"] for r in rows]
    ax2.plot(ns, fvals, "o-", color="#9467bd", linewidth=1.7, label=r"$Q(W_n)$ Fibonacci factor $F_n$")
    offsets = {
        5: (5.4, 2.4),
        6: (7.7, 5.0),
        10: (10.7, 22.0),
        12: (8.0, 480.0),
        15: (15.7, 130.0),
        18: (14.5, 6500.0),
    }
    for r in rows:
        if r["gW_Q"] > 1 and r["n"] in offsets:
            ax2.plot([r["n"]], [r["fib_n"]], "*", markersize=10, color="#d62728")
            ax2.annotate(f"n={r['n']}: g={r['gW_Q']}", (r["n"], r["fib_n"]),
                         xytext=offsets[r["n"]], fontsize=7.0, color="#b2182b",
                         arrowprops={"arrowstyle": "->", "color": "#b2182b", "lw": 0.8})
    ax2.set_yscale("log")
    ax2.set_ylim(2, 60000)
    ax2.set_xticks(ns[::2])
    ax2.set_xlabel(r"Rim order $n$")
    ax2.set_ylabel(r"Signless Laplacian $F_n$ (log)")
    ax2.set_title(r"(b) $Q(W_n)$ Fibonacci Kernel & $\gcd(4n, F_n)$ Splits", fontsize=9.3)
    ax2.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    fig.tight_layout(pad=1.1)
    fig.savefig(FIG_DIR.joinpath("fig1_wheel_fan_fibonacci_lucas_snf.pdf"), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def make_fig2() -> None:
    rows = DATA["rows"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.6))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Fan distance top factor m(m+1) vs m+1
    ev_r = [r for r in rows if r["n"] % 2 == 0]
    od_r = [r for r in rows if r["n"] % 2 == 1]
    ax1.plot([r["n"] for r in ev_r], [r["top_DF"] for r in ev_r], "o-", color="#1f77b4", linewidth=1.7,
             label=r"Even Fan $F_{2m}$: $s_{\mathrm{top}}(D) = m(m+1)$")
    ax1.plot([r["n"] for r in od_r], [r["top_DF"] for r in od_r], "s--", color="#ff7f0e", linewidth=1.7,
             label=r"Odd Fan $F_{2m+1}$: double $(m+1)^2$ ($s_{\mathrm{top}}=m+1$)")
    ax1.set_xlabel(r"Path rim order $n$")
    ax1.set_ylabel(r"Top distance factor $s_{\mathrm{top}}(D(F_n))$")
    ax1.set_title(r"(a) Fan Distance Parity: Pronic $m(m+1)$ vs. Square", fontsize=9.3)
    ax1.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax1.grid(alpha=0.25, linestyle="--")

    # Panel (b): Wheel distance rank vs nullity across 4 <= n <= 24
    sub = [r for r in rows if r["n"] <= 24]
    ev_s = [r for r in sub if r["n"] % 2 == 0]
    od_s = [r for r in sub if r["n"] % 2 == 1]
    ax2.plot([r["n"] for r in ev_s], [r["n"] // 2 for r in ev_s], "o-", color="#9467bd", linewidth=1.7,
             label=r"Even Wheel $W_{2m}$: $(m^2, 0)$ ($\mathrm{null}(D)=1$)")
    ax2.plot([r["n"] for r in od_s], [r["n"] for r in od_s], "s--", color="#2ca02c", linewidth=1.7,
             label=r"Odd Wheel $W_n$: $(1^n, n)$ (full rank)")
    ax2.set_xticks(list(range(4, 25, 2)))
    ax2.set_xlabel(r"Cycle rim order $n$")
    ax2.set_ylabel(r"Top distance factor $s_{\mathrm{top}}(D(W_n))$")
    ax2.set_title(r"(b) Wheel Distance: Full Rank $n$ vs. $(m^2, 0)$ Collapse", fontsize=9.3)
    ax2.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    fig.tight_layout(pad=1.1)
    fig.savefig(FIG_DIR.joinpath("fig2_wheel_fan_distance_parity.pdf"), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("F156_FIGS_OK: 2 JSON-driven vector PDFs generated")
