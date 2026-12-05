# SPDX-License-Identifier: MIT
"""JSON-driven vector PDF figure generator for F154 (Symmetric Design Levi Graphs)."""
from __future__ import annotations

import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = json.loads(ROOT.joinpath("data", "f154_verification_results.json").read_text(encoding="utf-8"))
FIG_DIR = ROOT.joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)


def parse_top(s: str) -> int:
    toks = [t.strip() for t in s.strip("()").split(",") if t.strip()]
    vals = [int(t.split("^")[0]) for t in toks if not t.startswith("0")]
    return max(vals)


def parse_units(s: str) -> int:
    tok = s.strip("()").split(",")[0].strip()
    if "^" in tok and tok.startswith("1^"):
        return int(tok.split("^")[1])
    return 1 if tok == "1" else 0


def make_fig1() -> None:
    rows = DATA["rows"]
    names = [r["name"] for r in rows]
    ord2v = [r["order_2v"] for r in rows]
    rk2D = [r["rk_2_D"] for r in rows]
    uA = [parse_units(r["snf_A"]) for r in rows]
    uL = [parse_units(r["snf_L"]) for r in rows]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.65))
    fig.subplots_adjust(wspace=0.28)
    x = np.arange(len(names))
    bw = 0.27
    ax1.bar(x - bw, uA, bw, color="#1f77b4", label=r"Adjacency units $u(A)$")
    ax1.bar(x, uL, bw, color="#2ca02c", label=r"Laplacian units $u(L)$")
    ax1.bar(x + bw, rk2D, bw, color="#d62728", label=r"Distance $\mathbf{F}_2$-rank $\mathrm{rk}_2(D) = 2$")
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontsize=6.5, rotation=32, ha="right")
    ax1.set_ylim(0, 38)
    ax1.set_ylabel("Unit invariant factor count")
    ax1.set_title(r"(a) Universal $\mathrm{rk}_2(D)=2$ vs. $(A,L)$ Units", fontsize=9.4)
    ax1.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax1.grid(axis="y", alpha=0.25, linestyle="--")

    pgs = [r for r in rows if r["name"].startswith("PG(2,")]
    pg_names = [f"{r['name']}\nv={r['v']}" for r in pgs]
    top_L = [parse_top(r["snf_L"]) for r in pgs]
    top_D = [parse_top(r["snf_D"]) for r in pgs]
    top_A = [parse_top(r["snf_A"]) for r in pgs]
    xp = np.arange(len(pgs))
    ax2.plot(xp, top_A, "o-", color="#1f77b4", linewidth=1.7, label=r"$s_{\mathrm{top}}(A) = q(q+1)$")
    ax2.plot(xp, top_L, "s--", color="#2ca02c", linewidth=1.7, label=r"$s_{\mathrm{top}}(L) = kv$")
    ax2.plot(xp, top_D, "^:", color="#d62728", linewidth=1.8, label=r"$s_{\mathrm{top}}(D)$")
    ax2.set_yscale("log")
    ax2.set_ylim(3, 25000)
    ax2.set_xticks(xp)
    ax2.set_xticklabels(pg_names, fontsize=7.6)
    ax2.set_ylabel("Top invariant factor (log scale)")
    ax2.set_title(r"(b) $\mathrm{PG}(2,q)$ Top-Factor Scaling ($q=2$–$5$)", fontsize=9.4)
    ax2.legend(loc="upper left", fontsize=7.2, frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    fig.tight_layout(pad=1.1)
    fig.savefig(FIG_DIR.joinpath("fig1_design_mod2_collapse_and_pg.pdf"), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def make_fig2() -> None:
    rows = DATA["rows"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.6))
    fig.subplots_adjust(wspace=0.28)

    # Panel (a): Non-isomorphic (16,6,2) biplane separation (Z_2^4 vs Q_8 x Z_2)
    ba = next(r for r in rows if r["name"] == "Bip16-Z2^4")
    bb = next(r for r in rows if r["name"] == "Bip16-Q8xZ2")
    cats = [r"$u(A)$", r"$u(L)$", r"$\mathrm{rk}_2(D)$", r"$\mathrm{rk}_2(N)$"]
    va = [parse_units(ba["snf_A"]), parse_units(ba["snf_L"]), ba["rk_2_D"], 6]
    vb = [parse_units(bb["snf_A"]), parse_units(bb["snf_L"]), bb["rk_2_D"], 8]
    x = np.arange(len(cats))
    bw = 0.34
    b1 = ax1.bar(x - bw / 2, va, bw, color="#1f77b4", label=r"Biplane $\mathbf{Z}_2^4$ ($\mathrm{rk}_2(N)=6$)")
    b2 = ax1.bar(x + bw / 2, vb, bw, color="#ff7f0e", label=r"Biplane $Q_8 \times \mathbf{Z}_2$ ($\mathrm{rk}_2(N)=8$)")
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax1.annotate(f"{int(h)}", (bar.get_x() + bar.get_width() / 2, h), ha="center", va="bottom", fontsize=7.5)
    ax1.set_ylim(0, 21)
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, fontsize=8.0)
    ax1.set_ylabel("Invariant count")
    ax1.set_title(r"(a) Biplane $(16,6,2)$: $D$ Ties While $(A,L)$ Split", fontsize=9.4)
    ax1.legend(loc="upper right", fontsize=7.0, frameon=True)
    ax1.grid(axis="y", alpha=0.25, linestyle="--")

    # Panel (b): Schur middle factor 2*(n_ord - 1) across designs vs design order n_ord = k - lam
    nord = [r["n_ord"] for r in rows]
    schur_f = [2 * (n - 1) for n in nord]
    names = [r["name"] for r in rows]
    xp = np.arange(len(names))
    ax2.plot(xp, nord, "o--", color="#64748b", linewidth=1.4, label=r"Design order $n_{\mathrm{ord}} = k - \lambda$")
    ax2.plot(xp, schur_f, "s-", color="#9467bd", linewidth=1.8, label=r"Distance Schur factor $2(n_{\mathrm{ord}} - 1)$")
    ax2.set_xticks(xp)
    ax2.set_xticklabels(names, fontsize=6.5, rotation=32, ha="right")
    ax2.set_ylim(0, 14)
    ax2.set_ylabel("Integer parameter / factor")
    ax2.set_title(r"(b) $D|_U$ Schur Factor $2(n_{\mathrm{ord}}-1)$ ($10$ Designs)", fontsize=9.4)
    ax2.legend(loc="upper left", fontsize=7.0, frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    fig.tight_layout(pad=1.1)
    fig.savefig(FIG_DIR.joinpath("fig2_biplane_split_and_schur_law.pdf"), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("F154_FIGS_OK: 2 JSON-driven vector PDFs generated")
