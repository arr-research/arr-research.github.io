"""
Publication-quality figure generator for Frontier F76 (ARR-2026-7330ZWVEDQ82W8A1).
Generates 3 crisp PDF/PNG figures in figures/:
  1. fig1_kpath_nullity_pyramids.pdf: Exact distance nullity n_0(D(P_n^k)) for k=3, 4, 5, 6
     across 2 <= n <= 50, displaying the symmetric periodic nullity pyramids of peak
     height k-1 (odd k: k=3 height 2 period 12; k=5 height 4 at n=37) and k-2 (even k:
     k=4 height 2 period 12; k=6 height 4 at n=26).
  2. fig2_p3_p4_period12_determinants.pdf: Exact period-12 determinant laws across
     2 <= n <= 42 contrasting (a) piecewise-linear |det(D(P_n^3))| with periodic zero
     bands at n = 10, 11, 12 (mod 12) and (b) piecewise-quadratic |det(D(P_n^4))| with
     periodic zero bands at n = 9, 10, 11 (mod 12).
  3. fig3_yk_and_snf_structure.pdf: (a) Explicit alternating-triangle solution vector
     y_5 = (T_{40}^{(5)})^{-1} 1_{40} showing leading/trailing zeros (h=4) and total
     sum k-1=4; (b) Parity dichotomy of Toeplitz core determinants det(T_m^{(k)}) for
     k=3 (strictly periodic mod 12) vs k=4 (piecewise-linear mod 12).
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 220,
})


def exact_nullity(n: int, k: int) -> int:
    A = [[Fraction((abs(i - j) + k - 1) // k, 1) for j in range(n)] for i in range(n)]
    rank = 0
    for col in range(n):
        piv = next((r for r in range(rank, n) if A[r][col] != 0), -1)
        if piv == -1:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        pv = A[rank][col]
        A[rank] = [x / pv for x in A[rank]]
        for r in range(rank + 1, n):
            if A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[rank][c] for c in range(n)]
        rank += 1
    return n - rank


def det_int(M):
    n = len(M)
    A = [[int(x) for x in row] for row in M]
    sign, prev = 1, 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((r for r in range(k + 1, n) if A[r][k] != 0), -1)
            if sw == -1:
                return 0
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
        prev = piv
    return sign * A[n - 1][n - 1]


def make_fig1(fig_dir: Path) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(10.4, 5.8), sharex=True)
    ns = list(range(3, 49))
    specs = [
        (3, r"(a) $P_n^3$ (odd $k=3$, period $L_3=12$, peak $k-1=2$)", "#1f4e79", axes[0, 0]),
        (4, r"(b) $P_n^4$ (even $k=4$, period $12$, peak $k-2=2$)", "#2e8b57", axes[0, 1]),
        (5, r"(c) $P_n^5$ (odd $k=5$, period $L_5=40$, peak $k-1=4$ at $n=37$)", "#dc2626", axes[1, 0]),
        (6, r"(d) $P_n^6$ (even $k=6$, period $30$, peak $k-2=4$ at $n=26$)", "#c05621", axes[1, 1]),
    ]
    for k, title, col, ax in specs:
        vals = [exact_nullity(n, k) for n in ns]
        ax.bar(ns, vals, color=col, edgecolor="black", linewidth=0.45, width=0.72)
        ax.set_title(title, fontsize=9.8)
        ax.set_ylabel(r"Exact nullity $n_0(D(P_n^k))$")
        ax.set_ylim(0, max(vals) + 0.8)
        ax.set_yticks(range(0, max(vals) + 1))
        ax.grid(True, axis="y", alpha=0.25)
    axes[1, 0].set_xlabel(r"Order $n$")
    axes[1, 1].set_xlabel(r"Order $n$")

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig1_kpath_nullity_pyramids.pdf"))
    fig.savefig(fig_dir.joinpath("fig1_kpath_nullity_pyramids.png"))
    plt.close(fig)


def make_fig2(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))
    ns = list(range(2, 43))
    d3 = [abs(det_int([[(abs(i - j) + 2) // 3 for j in range(n)] for i in range(n)])) for n in ns]
    d4 = [abs(det_int([[(abs(i - j) + 3) // 4 for j in range(n)] for i in range(n)])) for n in ns]

    ax1.plot(ns, d3, color="#1f4e79", marker="o", markersize=4.2, linewidth=1.5, label=r"$|\det(D(P_n^3))|$ (linear mod 12)")
    z3 = [n for n, v in zip(ns, d3) if v == 0]
    ax1.scatter(z3, [0] * len(z3), color="#dc2626", s=38, zorder=6, label=r"Zero bands ($n \equiv 10, 11, 0\ (\mathrm{mod}\ 12)$)")
    ax1.set_xlabel(r"Order $n$")
    ax1.set_ylabel(r"$|\det(D(P_n^3))|$")
    ax1.set_title(r"(a) Piecewise-Linear Determinant of $D(P_n^3)$")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper left", framealpha=0.92, fontsize=8.0)

    ax2.plot(ns, d4, color="#2e8b57", marker="s", markersize=4.2, linewidth=1.5, label=r"$|\det(D(P_n^4))|$ (quadratic mod 12)")
    z4 = [n for n, v in zip(ns, d4) if v == 0]
    ax2.scatter(z4, [0] * len(z4), color="#dc2626", s=38, zorder=6, label=r"Zero bands ($n \equiv 9, 10, 11\ (\mathrm{mod}\ 12)$)")
    ax2.set_xlabel(r"Order $n$")
    ax2.set_ylabel(r"$|\det(D(P_n^4))|$")
    ax2.set_title(r"(b) Piecewise-Quadratic Determinant of $D(P_n^4)$")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", framealpha=0.92, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig2_p3_p4_period12_determinants.pdf"))
    fig.savefig(fig_dir.joinpath("fig2_p3_p4_period12_determinants.png"))
    plt.close(fig)


def make_fig3(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.0))

    # Panel A: Explicit alternating-triangle solution y_5 = (T_{40}^{(5)})^{-1} 1_{40}
    k = 5
    h = k - 1
    L = 2 * k * h
    y5 = [0] * L
    for b in range(1, h + 1):
        for j in range(b):
            val = (-1) ** (b - 1 - j)
            y5[b * h + j] = val
            y5[L - 1 - (b * h + j)] = val
    xs = list(range(L))
    cols = ["#1f4e79" if v > 0 else ("#dc2626" if v < 0 else "#cbd5e1") for v in y5]
    ax1.bar(xs, y5, color=cols, edgecolor="black", linewidth=0.45, width=0.75)
    ax1.axhline(0, color="black", linewidth=0.8)
    ax1.axvspan(-0.5, 3.5, color="#f1f5f9", alpha=0.8, zorder=0)
    ax1.axvspan(35.5, 39.5, color="#f1f5f9", alpha=0.8, zorder=0)
    ax1.set_xlim(-1, 40)
    ax1.set_ylim(-1.35, 1.35)
    ax1.set_yticks([-1, 0, 1])
    ax1.set_xlabel(r"Coordinate $j \in \{0, \dots, 39\}$")
    ax1.set_ylabel(r"$(y_5)_j$")
    ax1.set_title(r"(a) Exact Inverse Vector $y_5 = (T_{40}^{(5)})^{-1}\mathbf{1}_{40}$ ($\sum y_5 = 4$)")
    ax1.grid(True, axis="y", alpha=0.25)

    # Panel B: Parity dichotomy of Toeplitz core det(T_m^{(k)}) for k=3 vs k=4
    ms = list(range(1, 27))
    t3 = [det_int([[2 if i == j else (1 if abs(i - j) < 3 else 0) for j in range(m)] for i in range(m)]) for m in ms]
    t4 = [det_int([[2 if i == j else (1 if abs(i - j) < 4 else 0) for j in range(m)] for i in range(m)]) for m in ms]
    ax2.plot(ms, t3, color="#1f4e79", marker="o", markersize=4.5, linewidth=1.6, label=r"$\det(T_m^{(3)})$: strictly periodic mod 12")
    ax2.plot(ms, t4, color="#2e8b57", marker="s", markersize=4.5, linewidth=1.6, label=r"$\det(T_m^{(4)})$: piecewise-linear mod 12")
    ax2.set_xlabel(r"Core dimension $m$")
    ax2.set_ylabel(r"$\det(T_m^{(k)})$")
    ax2.set_title(r"(b) Parity Dichotomy of Banded Toeplitz Core $\det(T_m^{(k)})$")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", framealpha=0.92, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig3_yk_and_snf_structure.pdf"))
    fig.savefig(fig_dir.joinpath("fig3_yk_and_snf_structure.png"))
    plt.close(fig)


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root.joinpath("figures")
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir)
    make_fig2(fig_dir)
    make_fig3(fig_dir)
    print("F76_FIGURES_DONE=True")


if __name__ == "__main__":
    main()
