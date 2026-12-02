"""Publication figure generator for Frontier F82 (ARR-2026-31PJ1W2WBT8FSV8D)."""
from __future__ import annotations

import math
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from verify_full_kxk_snf_collapse import (
    Delta_full_even,
    M_full_uni,
    snf_nonunit,
)

OUT = Path(__file__).resolve().parents[2].joinpath("figures")
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.2,
        "axes.labelsize": 9.2,
        "xtick.labelsize": 8.3,
        "ytick.labelsize": 8.3,
        "legend.fontsize": 8.0,
    }
)


def fig1_delta_full_and_terminal_pyramid() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.1))

    # Panel (a): Exact rank-2 shift matrix Delta_full^{(6)} = M_full^{uni}(25, 6)
    D6 = np.array(Delta_full_even(6), dtype=float)
    im = axes[0].imshow(D6, cmap="RdBu_r", vmin=-3.5, vmax=3.5, aspect="equal")
    axes[0].set_title(r"(a) Exact rank-2 matrix $\Delta_{\mathrm{full}}^{(6)} = M_{\mathrm{full}}^{\mathrm{uni}}(25, 6)$ (Thm. 3.2, 4.1)")
    axes[0].set_xlabel("Column index $b$ (0..4 kernel, 5 border)")
    axes[0].set_ylabel("Row index $a$ (0..4 kernel, 5 border)")
    for i in range(6):
        for j in range(6):
            v = int(D6[i, j])
            axes[0].text(j, i, str(v), ha="center", va="center", fontsize=9.2,
                         color="white" if abs(v) >= 2 else "black")
    fig.colorbar(im, ax=axes[0], shrink=0.82, label="Exact integer entry")

    # Panel (b): Terminal SNF pyramid nullity profiles across k = 4, 6, 8, 10 (Theorem 4.1)
    colors = {4: "#1f77b4", 6: "#2ca02c", 8: "#ff7f0e", 10: "#d62728"}
    markers = {4: "o", 6: "s", 8: "^", 10: "D"}
    for k in (4, 6, 8, 10):
        deltas = list(range(-(k - 2), k - 1))
        nulls = [(k - 2) - abs(d) for d in deltas]
        axes[1].plot(deltas, nulls, marker=markers[k], color=colors[k], lw=1.8, ms=5.0,
                     label=rf"$k={k}$: apex $n_0={k*(k-1)-(k-2)}$, peak nullity $k-2={k-2}$")
    axes[1].set_xlabel(r"Offset $\delta = n - (t P_k + (k-1)^2 + 1)$ from pyramid apex")
    axes[1].set_ylabel(r"Nullity $\mathrm{null}(D(P_n^k))$")
    axes[1].set_title(r"(b) Universal even-$k$ terminal SNF pyramids (Theorem 4.1)")
    axes[1].grid(ls=":", alpha=0.45)
    axes[1].legend(loc="upper right", frameon=True, fontsize=7.6)

    fig.tight_layout()
    fig.savefig(OUT.joinpath("fig1_delta_full_and_terminal_pyramid.pdf"))
    plt.close(fig)


def fig2_gcd_circulant_snf_law() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.1))

    # Panel (a): k = 10 (h = 9 composite!): nullity = gcd(q + 1, 9) - 1 vs q = 0..17
    qs = list(range(18))
    nulls_10 = [snf_nonunit(M_full_uni(q * 10 + 1, 10)).count(0) for q in qs]
    gcds_10 = [math.gcd(q + 1, 9) for q in qs]
    bar_cols = ["#d62728" if g == 9 else ("#ff7f0e" if g == 3 else "#1f77b4") for g in gcds_10]
    axes[0].bar(qs, nulls_10, color=bar_cols, width=0.68, edgecolor="black", lw=0.5)
    for q, nl, g in zip(qs, nulls_10, gcds_10):
        if nl > 0:
            axes[0].text(q, nl + 0.18, f"g={g}", ha="center", va="bottom", fontsize=7.2)
    axes[0].set_xticks(qs)
    axes[0].set_xlabel(r"Index $q$ in $n = 10q + 2$ ($h = k - 1 = 9$ composite)")
    axes[0].set_ylabel(r"Nullity $\gcd(q+1, 9) - 1$")
    axes[0].set_title(r"(a) Composite-$h$ GCD-circulant nullity at $k=10$ (Theorem 4.2)")
    axes[0].set_ylim(0, 9.3)
    axes[0].grid(axis="y", ls=":", alpha=0.45)

    # Panel (b): Leading finite invariant factor m = (q + 1) / gcd(q + 1, 9) vs q + 1 at k = 10
    m_vals = [(q + 1) // math.gcd(q + 1, 9) for q in qs]
    q1_vals = [q + 1 for q in qs]
    axes[1].plot(qs, q1_vals, "o--", color="#1f77b4", lw=1.4, ms=4.5, label=r"Second factor $q + 1$")
    axes[1].plot(qs, m_vals, "s-", color="#d62728", lw=1.8, ms=5.0, label=r"First factor $(q + 1)/\gcd(q + 1, 9)$")
    axes[1].set_xticks(qs)
    axes[1].set_xlabel(r"Index $q$ in $n = 10q + 2$")
    axes[1].set_ylabel("Invariant factor value")
    axes[1].set_title(r"(b) Double-copy ($g=1$) vs. divisor drop ($g>1$) at $k=10$ (Theorem 4.2)")
    axes[1].grid(ls=":", alpha=0.45)
    axes[1].legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(OUT.joinpath("fig2_gcd_circulant_snf_law.pdf"))
    plt.close(fig)


def fig3_k4_complete_12_residue_snf() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.2))

    # Panel (a): Odd residues of full D(P_n^4) (strictly cyclic quadratic vs. singular pyramid)
    ts = np.arange(0, 6)
    axes[0].plot(ts, 2 * (2 * ts + 1) * (3 * ts + 1), "o-", color="#1f77b4", lw=1.8, label=r"$r=3$: cyclic $[2(2t+1)(3t+1)]$")
    axes[0].plot(ts, 2 * (2 * ts + 1) * (3 * ts + 2), "s-", color="#2ca02c", lw=1.8, label=r"$r=5$: cyclic $[2(2t+1)(3t+2)]$")
    axes[0].plot(ts, 2 * (ts + 1) * (3 * ts + 2), "^-", color="#9467bd", lw=1.8, label=r"$r=7$: cyclic $[2(t+1)(3t+2)]$")
    ts1 = np.arange(1, 6)
    axes[0].plot(ts1, 2 * ts1 * (3 * ts1 + 1), "D-", color="#ff7f0e", lw=1.8, label=r"$r=1$ ($t \geq 1$): cyclic $[2t(3t+1)]$")
    axes[0].plot(ts, 3 * (ts + 1), "X--", color="#d62728", lw=1.6, ms=6.5, label=r"$r=9,11$: $[t+1,\, 3(t+1),\, 0]$")
    axes[0].set_xlabel(r"Period index $t$ ($P_4 = 12$)")
    axes[0].set_ylabel("Largest finite invariant factor")
    axes[0].set_title(r"(a) Complete odd-residue SNF of full $D(P_n^4)$ (Theorem 5.1)")
    axes[0].grid(ls=":", alpha=0.45)
    axes[0].legend(loc="upper left", frameon=True, fontsize=7.5)

    # Panel (b): Even residues of full D(P_n^4) (linear invariant factors across all 6 even residues)
    axes[1].plot(ts, 3 * (2 * ts + 1), "o-", color="#1f77b4", lw=1.8, label=r"$r=4$: $[2t+1,\, 3(2t+1)]$")
    axes[1].plot(ts, 3 * ts + 2, "s-", color="#2ca02c", lw=1.8, label=r"$r=6$: $[3t+2,\, 3t+2]$")
    axes[1].plot(ts, 3 * ts + 1, "^--", color="#9467bd", lw=1.8, label=r"$r=2$: $[3t+1,\, 3t+1]$")
    axes[1].plot(ts, 3 * (ts + 1), "D-", color="#d62728", lw=1.8, label=r"$r=8,10,12$: $[t+1,\, 3(t+1),\, 0^{2-|r-10|}]$")
    axes[1].set_xlabel(r"Period index $t$ ($P_4 = 12$)")
    axes[1].set_ylabel("Largest finite invariant factor")
    axes[1].set_title(r"(b) Complete even-residue SNF of full $D(P_n^4)$ (Theorem 5.1)")
    axes[1].grid(ls=":", alpha=0.45)
    axes[1].legend(loc="upper left", frameon=True, fontsize=7.6)

    fig.tight_layout()
    fig.savefig(OUT.joinpath("fig3_k4_complete_12_residue_snf.pdf"))
    plt.close(fig)


def main() -> int:
    fig1_delta_full_and_terminal_pyramid()
    fig2_gcd_circulant_snf_law()
    fig3_k4_complete_12_residue_snf()
    print("F82_FIGURES_DONE=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
