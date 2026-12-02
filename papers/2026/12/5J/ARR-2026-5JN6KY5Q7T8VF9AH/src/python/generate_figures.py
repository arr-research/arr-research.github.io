"""Generate publication-quality figures for Frontier F77 (ARR-2026-5JN6KY5Q7T8VF9AH)."""
from __future__ import annotations

import math
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def alpha_plus_exact(k: int, s: int) -> Fraction:
    a2, b2 = (2 * (k - 1), 0) if s == 0 else (2 * k - s, s - 2)
    pts = {Fraction(0, 1), Fraction(1, 2)}
    for r in range(1, (k + 1) // 2):
        pts.add(Fraction(r, k))
    for v2 in (abs(a2), abs(b2)):
        if v2 > 0:
            for m in range(1, (v2 + 1) // 2):
                pts.add(Fraction(m, v2))
    sorted_pts = sorted(pts)
    tot = Fraction(0, 1)
    for p1, p2 in zip(sorted_pts[:-1], sorted_pts[1:]):
        mid = (p1 + p2) * Fraction(1, 2)
        sd = (-1) ** (int(k * mid))
        if b2 != 0:
            sa = (-1) ** (int(a2 * mid * Fraction(1, 2)))
            sb = (-1) ** (int(abs(b2) * mid * Fraction(1, 2))) * (1 if b2 > 0 else -1)
            if sa * sb * sd > 0:
                tot += p2 - p1
        ca = (-1) ** (int((a2 * mid + Fraction(1, 1)) * Fraction(1, 2)))
        cb = (-1) ** (int((abs(b2) * mid + Fraction(1, 1)) * Fraction(1, 2)))
        if -ca * cb * sd > 0:
            tot += p2 - p1
    return tot


def fig1_phase_diagram() -> None:
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    colors = {10: "#94a3b8", 24: "#2563eb", 40: "#0f172a"}
    sizes = {10: 26, 24: 22, 40: 18}
    for k in (10, 24, 40):
        us = [s / (2 * k) for s in range(2 * k)]
        ys = [float(alpha_plus_exact(k, s)) for s in range(2 * k)]
        ax.scatter(us, ys, s=sizes[k], color=colors[k], alpha=0.85, label=f"$k = {k}$", zorder=3)
    ax.axhspan(5 / 12, 0.5, color="#fef3c7", alpha=0.65, label="Observed spectral gap $(5/12,\\, 1/2)$", zorder=1)
    ax.axhline(0.5, color="#dc2626", ls="--", lw=1.2, label="Peak ridge $s=k+1$: $\\alpha_+ = 1/2$")
    ax.axhline(5 / 12, color="#d97706", ls=":", lw=1.2, label="Runner-up limit $s=3, 2k-1$: $5/12$")
    ax.axhline(1 / 3, color="#059669", ls="-.", lw=1.3, label="Universal bulk limit $1/3$ (Theorem 3.1)")
    ax.axhline(0.25, color="#7c3aed", ls=":", lw=1.0, label="Central valley $s=k, k+2$ & $s=1$: $1/4$")
    ax.set_xlabel("Normalized residue $u = s / (2k) \\in [0, 1)$", fontsize=11)
    ax.set_ylabel("Positive-inertia density $\\alpha_+(k, s)$", fontsize=11)
    ax.set_title("Exact Positive-Inertia Phase Diagram of Cycle Powers $C_n^k$ Across $u = s/(2k)$", fontsize=12, fontweight="bold")
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(0.08, 0.54)
    ax.grid(alpha=0.25)
    ax.legend(loc="lower right", fontsize=8.2, ncol=2, framealpha=0.95)
    fig.tight_layout()
    fig.savefig(OUT / "fig1_inertia_phase_diagram.pdf")
    fig.savefig(OUT / "fig1_inertia_phase_diagram.png", dpi=180)
    plt.close(fig)


def fig2_five_families() -> None:
    ks = list(range(3, 31))
    fig, ax = plt.subplots(figsize=(9.2, 4.3))
    ax.plot(ks, [0.5] * len(ks), "o-", ms=4, color="#dc2626", lw=1.8, label="$s = k + 1$ ($= 1/2$)")
    ax.plot(ks, [float(alpha_plus_exact(k, 3)) for k in ks], "s-", ms=4, color="#d97706", lw=1.6, label="$s = 3,\\, 2k-1 \\to 5/12$")
    ax.plot(ks, [float(alpha_plus_exact(k, k)) for k in ks], "^-", ms=4, color="#2563eb", lw=1.5, label="$s = k,\\, k+2 \\to 1/4$")
    ax.plot(ks, [float(alpha_plus_exact(k, 1)) for k in ks], "d-", ms=4, color="#7c3aed", lw=1.5, label="$s = 1$: $(k-1)/(2(2k-1)) \\to 1/4$")
    ax.plot(ks, [float(alpha_plus_exact(k, 0)) for k in ks], "v-", ms=4, color="#059669", lw=1.5, label="$s = 0,\\, 2 \\to 1/8$")
    for y, lbl in [(5 / 12, "$5/12$"), (1 / 3, "$1/3$ (bulk)"), (0.25, "$1/4$"), (0.125, "$1/8$")]:
        ax.axhline(y, color="#64748b", ls=":", lw=0.9)
        ax.text(30.4, y, lbl, va="center", fontsize=8.5, color="#334155")
    ax.set_xlabel("Power parameter $k$", fontsize=11)
    ax.set_ylabel("Exact rational density $\\alpha_+(k, s)$", fontsize=11)
    ax.set_title("Five Proved Closed-Form Positive-Inertia Families of $D(C_n^k)$ (Theorem 2.1)", fontsize=12, fontweight="bold")
    ax.set_xlim(2.5, 33.8)
    ax.set_ylim(0.06, 0.54)
    ax.grid(alpha=0.25)
    ax.legend(loc="center right", bbox_to_anchor=(0.86, 0.62), fontsize=8.5, framealpha=0.95)
    fig.tight_layout()
    fig.savefig(OUT / "fig2_five_closed_form_families.pdf")
    fig.savefig(OUT / "fig2_five_closed_form_families.png", dpi=180)
    plt.close(fig)


def fig3_peak_ridge_and_snf() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))
    qs = list(range(1, 13))
    for k, col, mk in [(3, "#2563eb", "o"), (5, "#dc2626", "s"), (7, "#059669", "^")]:
        notches = [math.gcd(q + 1, k - 1) - 1 for q in qs]
        ax1.plot(qs, notches, marker=mk, color=col, lw=1.6, ms=5.5, label=f"$k={k}$ ($d-1 = \\gcd(q+1,{k-1})-1$)")
    ax1.set_xlabel("Period index $q$ ($n = 2kq + k + 1$)", fontsize=10)
    ax1.set_ylabel("Exact nullity $n_0 = d - 1$ (subtracted from $n_+$)", fontsize=10)
    ax1.set_title("(a) Peak-Ridge Zero-Mode Notches (Theorem 1.1(b))", fontsize=10.8, fontweight="bold")
    ax1.set_xticks(qs)
    ax1.grid(alpha=0.25)
    ax1.legend(fontsize=8.2)

    qs2 = np.arange(2, 10)
    ax2.plot(qs2, 2 * qs2 + 1, "o-", color="#2563eb", lw=1.8, label="$C_{4q}^2$: cyclic factor $2q+1$ ($n_0 = 2q-2$)")
    ax2.plot(qs2, qs2 + 1, "s-", color="#dc2626", lw=1.8, label="$C_{4q+2}^2$: double factor $[q+1, q+1]$ ($n_0 = 2q$)")
    ax2.set_xlabel("Half-period index $q$", fontsize=10)
    ax2.set_ylabel("Non-unit nonzero SNF invariant factor", fontsize=10)
    ax2.set_title("(b) Complete Singular $C_n^2$ SNF Invariants (Theorem 4.1)", fontsize=10.8, fontweight="bold")
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=8.2)
    fig.tight_layout()
    fig.savefig(OUT / "fig3_peak_ridge_and_singular_snf.pdf")
    fig.savefig(OUT / "fig3_peak_ridge_and_singular_snf.png", dpi=180)
    plt.close(fig)


def main() -> int:
    fig1_phase_diagram()
    fig2_five_families()
    fig3_peak_ridge_and_snf()
    print("F77_FIGURES_DONE=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
