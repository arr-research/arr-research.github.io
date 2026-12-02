"""Publication-quality vector figure generator for Frontier F86 (ARR-2026-1MYBD9BZHQ82J9YN)."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.labelsize": 10,
    "axes.titlesize": 10.5,
    "legend.fontsize": 8.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
})

FIG_DIR = Path(__file__).resolve().parents[2].joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)


def M_h_int(N: int, k: int):
    h = k - 1
    M = [[1 if i == j else 0 for j in range(h)] for i in range(h)]
    for s in range(N):
        u = [1] * h if (s % k == 0) else [(-1 if i == h - (s % k) else 0) for i in range(h)]
        qdiv, rem = divmod(s, h)
        col = h - 1 - rem
        sgn = 1 if qdiv % 2 == 0 else -1
        for i in range(h):
            if u[i] != 0:
                M[i][col] += u[i] * sgn
    return M


def M_full_int(N: int, k: int):
    h = k - 1
    M = [[1 if (i == j and i < h) else 0 for j in range(k)] for i in range(k)]
    for s in range(N):
        u = [0] * k
        if s % k == 0:
            for i in range(h):
                u[i] = 1
            u[h] = -1
        else:
            u[h - (s % k)] = -1
        qdiv, rem = divmod(s, h)
        col = h - 1 - rem
        sgn = 1 if qdiv % 2 == 0 else -1
        for i in range(k):
            if u[i] != 0:
                M[i][col] += u[i] * sgn
                if qdiv % 2 == 0:
                    M[i][h] += u[i]
    return M


def solve_Q(A, b):
    n = len(A)
    M = [[Fraction(A[i][j], 1) for j in range(n)] + [Fraction(b[i], 1)] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] = Fraction(M[col][j].numerator * pv.denominator, M[col][j].denominator * pv.numerator)
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def det_int(A):
    n = len(A)
    M = [row[:] for row in A]
    sign = 1
    prev = 1
    for col in range(n - 1):
        if M[col][col] == 0:
            sw = None
            for r in range(col + 1, n):
                if M[r][col] != 0:
                    sw = r
                    break
            if sw is None:
                return 0
            M[col], M[sw] = M[sw], M[col]
            sign = -sign
        pv = M[col][col]
        for r in range(col + 1, n):
            mr = M[r][col]
            for c in range(col + 1, n):
                M[r][c] = (M[r][c] * pv - mr * M[col][c]) // prev
            M[r][col] = 0
        prev = pv
    return sign * M[n - 1][n - 1]


def fig1_even_k_q_landscape() -> None:
    """Figure 1: Exact normalized quadratic form q(r)/(k/2) and spectral gap k/2 - q(r) for even k."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    colors = {4: "#1f77b4", 6: "#d62728", 8: "#2ca02c", 10: "#9467bd"}
    for k in (4, 6, 8, 10):
        h = k - 1
        P = k * h
        wL = [1 if i % 2 == 0 else 0 for i in range(h)]
        beta = [1 if i % 2 == 0 else -1 for i in range(h)]
        rs, qs_norm = [], []
        M = [[1 if i == j else 0 for j in range(h)] for i in range(h)]
        for s in range(P - 1):
            r = s + 1
            u = [1] * h if (s % k == 0) else [(-1 if i == h - (s % k) else 0) for i in range(h)]
            qdiv, rem = divmod(s, h)
            col = h - 1 - rem
            sgn = 1 if qdiv % 2 == 0 else -1
            for i in range(h):
                if u[i] != 0:
                    M[i][col] += u[i] * sgn
            x = solve_Q(M, wL)
            if x is not None:
                gap = sum(beta[i] * x[i] for i in range(h))
                qval = Fraction(k, 2) - gap
                rs.append(r / P)
                qs_norm.append(float(qval) / (k / 2.0))
        ax1.plot(rs, qs_norm, "o-", markersize=2.6, linewidth=1.1, color=colors[k], label=f"$k={k}$ ($P_k={P}$)")

    ax1.axhline(1.0, color="black", linestyle="--", linewidth=1.0, label="Critical barrier $q(r)=k/2$")
    ax1.set_xlabel("Normalized residue $r / P_k$")
    ax1.set_ylabel("Normalized quadratic form $q(r) / (k/2)$")
    ax1.set_title("(a) Remainder form $q(r)$ strictly below $k/2$")
    ax1.set_ylim(0.0, 1.08)
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="lower right", frameon=True)

    # Panel (b): Universal gap bounds min/max (k/2 - q(r)) and all-q ramp curve k/(2(q+1))
    ks = list(range(2, 23, 2))
    min_gaps = [0.5 for _ in ks]
    max_gaps = [(k - 1) / 2.0 for k in ks]
    ramp_last = [k / (2.0 * k) for k in ks]  # at q = k-1: k/(2k) = 1/2
    ax2.plot(ks, max_gaps, "s-", color="#1f77b4", linewidth=1.5, markersize=4.5, label=r"$\max_r (k/2 - q(r)) = (k-1)/2$ ($r=1$)")
    ax2.plot(ks, min_gaps, "D-", color="#d62728", linewidth=1.5, markersize=4.5, label=r"$\min_r (k/2 - q(r)) = 1/2$ ($r=P_k-2h+1, P_k-1$)")
    ax2.plot(ks, [k / 4.0 for k in ks], "--", color="#2ca02c", linewidth=1.2, label=r"Centrosymmetric parity floor $k/4$ ($q=1$)")
    ax2.fill_between(ks, min_gaps, max_gaps, color="#1f77b4", alpha=0.10)
    ax2.axhline(0.0, color="black", linestyle=":", linewidth=0.9)
    ax2.set_xlabel("Even bandwidth $k$")
    ax2.set_ylabel(r"Stability margin $k/2 - q(r) = \beta^T M_h(r,k)^{-1} w_L$")
    ax2.set_title("(b) Exact stability margin across even $k = 2, \\dots, 22$")
    ax2.set_xticks(ks)
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", frameon=True, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_even_k_q_landscape.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig2_sporadic_nullity_atlas() -> None:
    """Figure 2: Complete arithmetic atlas of all sporadic nullities across k = 3..36."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))

    # Panel (a): Odd k = 3..23 sporadic nullities (d-1)h - 2 and (d-1)h
    odd_k_pos, odd_r_pos = [], []
    odd_k_neg, odd_r_neg = [], []
    for k in range(3, 25, 2):
        h = k - 1
        for d in range(3, h + 1, 2):
            if h % d == 0:
                odd_k_pos.append(k)
                odd_r_pos.append((d - 1) * h)
                odd_k_neg.append(k)
                odd_r_neg.append((d - 1) * h - 2)
    ax1.scatter(odd_k_pos, odd_r_pos, c="#1f77b4", marker="o", s=42, zorder=4, label=r"Branch 1a: $r=(d-1)h$, $\det T_r = +1$")
    ax1.scatter(odd_k_neg, odd_r_neg, c="#d62728", marker="x", s=45, zorder=5, label=r"Branch 1b (twin): $r=(d-1)h-2$, $\det T_r = -1$")
    # Highlight Fermat-plus-one zero-free odd k = 3, 5, 9, 17
    for kf in (3, 5, 9, 17):
        ax1.axvline(kf, color="#2ca02c", linestyle=":", alpha=0.55, linewidth=1.0)
    ax1.text(9.2, 200, "Zero-free\n$k=2^a+1$\n$(3,5,9,17)$", color="#2ca02c", fontsize=8.0)
    ax1.set_xlabel("Odd bandwidth $k$")
    ax1.set_ylabel("Sporadic nullity index $r = n - 1$")
    ax1.set_title("(a) Odd-$k$ twin sporadic nullities ($d \\mid h$ odd)")
    ax1.set_xticks(list(range(3, 25, 2)))
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper left", frameon=True, fontsize=8.0)

    # Panel (b): Even k = 2..36 sporadic nullities (Branch 2 pos + Branch 3 neg)
    ev_k_pos, ev_r_pos = [], []
    ev_k_neg, ev_r_neg = [], []
    for k in range(2, 37, 2):
        for d in range(3, k + 1, 2):
            if k % d == 0:
                ev_k_pos.append(k)
                ev_r_pos.append((d - 1) * k)
        for d in range(3, k + 5, 2):
            if (k + 4) % d == 0 and (k + 4) >= 4 * d:
                ev_k_neg.append(k)
                ev_r_neg.append((d - 1) * (k - 4) + 2)
    ax2.scatter(ev_k_pos, ev_r_pos, c="#1f77b4", marker="o", s=38, zorder=4, label=r"Branch 2: $r=(d-1)k$ ($d \mid k$), $\det T_r = +1$")
    ax2.scatter(ev_k_neg, ev_r_neg, c="#ff7f0e", marker="^", s=46, zorder=5, label=r"Branch 3: $r=(d-1)(k-4)+2$ ($d \mid k+4$), $\det T_r = -1$")
    # Plot d=3 lines
    ks_line = np.array([6, 36])
    ax2.plot(ks_line, 2 * ks_line, "--", color="#1f77b4", alpha=0.35, linewidth=0.9)
    ax2.plot(ks_line, 2 * ks_line - 6, "--", color="#ff7f0e", alpha=0.35, linewidth=0.9)
    ax2.set_xlabel("Even bandwidth $k$")
    ax2.set_ylabel("Sporadic nullity index $r = n - 1$")
    ax2.set_title("(b) Even-$k$ positive and negative divisor branches")
    ax2.set_xticks(list(range(4, 37, 4)))
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", frameon=True, fontsize=7.8)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_sporadic_nullity_atlas.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig3_gamma_nonnegativity_and_bordered() -> None:
    """Figure 3: Non-negativity of gamma(k,r) and quadratic bordered determinant growth."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): Exact gamma(k, r) = -det(B_r)/det(T_r) for k = 6 (P=30) and k = 7 (r<=30)
    for k, col, mk, lbl in [(6, "#1f77b4", "o", "$k=6$ ($P_6=30$, zero at $r=12$)"), (7, "#d62728", "s", "$k=7$ ($r \\leq 30$, twins $r=10,12$)")]:
        h = k - 1
        rs, gs = [], []
        for r in range(1, 31):
            M = M_full_int(r, k)
            dT = det_int([row[:h] for row in M[:h]])
            if dT != 0:
                dB = det_int(M)
                rs.append(r)
                gs.append(-dB / dT)
        ax1.plot(rs, gs, marker=mk, linestyle="-", markersize=3.8, linewidth=1.1, color=col, label=lbl)
    ax1.axhline(0.0, color="black", linestyle="--", linewidth=0.9)
    ax1.scatter([10, 12], [0.0, 0.0], color="black", s=55, zorder=6, label="Sporadic nullities ($\\gamma=0$)")
    ax1.set_xlabel("Dimension $r = n - 1$")
    ax1.set_ylabel(r"Border Schur scalar $\gamma(k, r) = \mathbf{1}_r^T (T_r^{(k)})^{-1} \mathbf{1}_r$")
    ax1.set_title("(a) Non-negativity of $\\gamma(k,r)$ and sporadic roots")
    ax1.set_ylim(-0.3, 6.2)
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper left", frameon=True, fontsize=8.0)

    # Panel (b): Quadratic vs linear period determinant growth -det(B_{tP+r})/det(T_r) at sporadic roots
    ts = np.arange(0, 6)
    # k=6, r=12 (even): compute exact values for t=0..5
    for k, r, col, mk, lbl in [
        (6, 12, "#1f77b4", "o", "Even $k=6, r=12$ (quadratic in $t$)"),
        (8, 10, "#ff7f0e", "^", "Even $k=8, r=10$ (quadratic in $t$)"),
        (7, 10, "#d62728", "s", "Odd $k=7, r=10$ (linear $6t$)"),
        (7, 12, "#2ca02c", "D", "Odd $k=7, r=12$ (linear $6t$)"),
    ]:
        h = k - 1
        P = k * h if k % 2 == 0 else 2 * k * h
        dT = det_int(M_h_int(r, k))
        vals = []
        for t in ts:
            dB = det_int(M_full_int(int(t) * P + r, k))
            vals.append(-dB / dT)
        ax2.plot(ts, vals, marker=mk, linewidth=1.4, markersize=4.8, color=col, label=lbl)
    ax2.set_xlabel("Period index $t$")
    ax2.set_ylabel(r"$-\det(B_{tP + r}^{(k)}) / \det(T_r^{(k)})$")
    ax2.set_title("(b) Escape from $t=0$ sporadic nullities for $t \\geq 1$")
    ax2.set_xticks(ts)
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", frameon=True, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_gamma_nonnegativity_and_bordered.pdf"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_even_k_q_landscape()
    fig2_sporadic_nullity_atlas()
    fig3_gamma_nonnegativity_and_bordered()
    print("GENERATED ALL 3 F86 VECTOR FIGURES SUCCESSFULLY.")
