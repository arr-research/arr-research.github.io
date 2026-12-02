"""Generate publication-quality figures for Frontier F78 (ARR-2026-16T6MY70D68G3A3S)."""
from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def pred_det_p4(n: int) -> int:
    t, r = divmod(n, 12)
    tab = {
        0: -3 * t * t,
        1: 2 * t * (3 * t + 1),
        2: -((3 * t + 1) ** 2),
        3: 2 * (3 * t + 1) * (2 * t + 1),
        4: -3 * ((2 * t + 1) ** 2),
        5: 2 * (3 * t + 2) * (2 * t + 1),
        6: -((3 * t + 2) ** 2),
        7: 2 * (3 * t + 2) * (t + 1),
        8: -3 * ((t + 1) ** 2),
        9: 0, 10: 0, 11: 0,
    }
    return tab[r]


def fig1_staircase_and_signflip() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9))
    k, t = 4, 2
    h = k - 1
    m = t * k * h
    xs = np.arange(m)
    z = [(k * t - j // h) * ((-1) ** j) for j in range(m)]
    colors1 = ["#2563eb" if v > 0 else "#dc2626" for v in z]
    ax1.bar(xs, z, color=colors1, width=0.72, edgecolor="#0f172a", lw=0.5)
    ax1.axhline(0, color="#334155", lw=0.8)
    ax1.set_title("(a) Secular Staircase $z_{4,2}$ ($T_{24}^{(4)} z_{4,2} = 9 w_{\\mathrm{left}}$)", fontsize=10.5, fontweight="bold")
    ax1.set_xlabel("Coordinate index $j$", fontsize=10)
    ax1.set_ylabel("Entry $(z_{4,2})_j$", fontsize=10)
    ax1.grid(axis="y", alpha=0.25)

    P = 30
    k6, h6 = 6, 5
    Y1 = [0] * P
    for b in range(k6 // 2):
        for r in range(h6):
            val = ((-1) ** (b - 1 - r)) if r < b else ((-1) ** (b + r))
            Y1[b * h6 + r] = val
            Y1[P - 1 - (b * h6 + r)] = val
    xs2 = np.arange(P)
    colors2 = ["#059669" if v > 0 else "#d97706" for v in Y1]
    ax2.bar(xs2, Y1, color=colors2, width=0.72, edgecolor="#0f172a", lw=0.5)
    ax2.axhline(0, color="#334155", lw=0.8)
    ax2.set_title("(b) Pure $\\pm 1$ Sign-Flip Vector $Y_1$ ($k=6$, $P_6=30$)", fontsize=10.5, fontweight="bold")
    ax2.set_xlabel("Coordinate index $j$", fontsize=10)
    ax2.set_ylabel("Entry $(Y_1)_j \\in \\{-1, +1\\}$", fontsize=10)
    ax2.set_ylim(-1.4, 1.4)
    ax2.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUT / "fig1_secular_staircase_and_signflip.pdf")
    fig.savefig(OUT / "fig1_secular_staircase_and_signflip.png", dpi=180)
    plt.close(fig)


def fig2_p4_quadratics_and_centrosym() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ns = np.arange(2, 45)
    dets = [abs(pred_det_p4(int(n))) for n in ns]
    cols = ["#dc2626" if d == 0 else ("#2563eb" if n % 2 == 0 else "#059669") for n, d in zip(ns, dets)]
    ax1.bar(ns, dets, color=cols, width=0.75)
    ax1.set_title("(a) Factored Period-12 Quadratics $|\\det(D(P_n^4))|$ (Theorem 4.1)", fontsize=10.3, fontweight="bold")
    ax1.set_xlabel("Order $n$ (blue: even, green: odd, red: zero band)", fontsize=9.8)
    ax1.set_ylabel("$|\\det(D(P_n^4))|$", fontsize=10)
    ax1.grid(axis="y", alpha=0.25)

    # Right panel: centrosymmetric split on even orders n = 4..30
    def bareiss(M):
        n = len(M); A = [r[:] for r in M]; sign = 1; prev = 1
        for k in range(n - 1):
            if A[k][k] == 0:
                sw = next((r for r in range(k + 1, n) if A[r][k] != 0), -1)
                if sw == -1: return 0
                A[k], A[sw] = A[sw], A[k]; sign = -sign
            piv = A[k][k]
            for i in range(k + 1, n):
                for j in range(k + 1, n):
                    A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
            prev = piv
        return sign * A[n - 1][n - 1]

    ns2 = list(range(4, 31))
    dsym, dskew = [], []
    for n in ns2:
        D = [[(abs(i - j) + 3) // 4 if i != j else 0 for j in range(n)] for i in range(n)]
        m = n // 2
        if n % 2 == 0:
            Dp = [[D[i][j] + D[i][n - 1 - j] for j in range(m)] for i in range(m)]
            Dm = [[D[i][j] - D[i][n - 1 - j] for j in range(m)] for i in range(m)]
        else:
            Dp = [[0] + [2 * D[m][j] for j in range(m)]] + [[D[i][m]] + [D[i][j] + D[i][n - 1 - j] for j in range(m)] for i in range(m)]
            Dm = [[D[i][j] - D[i][n - 1 - j] for j in range(m)] for i in range(m)]
        dsym.append(abs(bareiss(Dp)))
        dskew.append(abs(bareiss(Dm)))
    ax2.plot(ns2, dsym, "o-", color="#2563eb", ms=4.5, lw=1.5, label="$|\\det_{\\mathrm{sym}}|$")
    ax2.plot(ns2, dskew, "s-", color="#d97706", ms=4.5, lw=1.5, label="$|\\det_{\\mathrm{skew}}|$ ($=1$ on nonsing. odd $n$)")
    ax2.set_title("(b) Centrosymmetric Factorization of $D(P_n^4)$", fontsize=10.3, fontweight="bold")
    ax2.set_xlabel("Order $n$", fontsize=10)
    ax2.set_ylabel("Sector determinant magnitude", fontsize=10)
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=8.3)
    fig.tight_layout()
    fig.savefig(OUT / "fig2_p4_factored_quadratics_and_centrosym.pdf")
    fig.savefig(OUT / "fig2_p4_factored_quadratics_and_centrosym.png", dpi=180)
    plt.close(fig)


def fig3_parity_decoupling_heatmap() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))
    # Left: parity-decoupled matrix of D(P_16^6) (r = 3)
    n, k, r = 16, 6, 3
    D = [[(abs(i - j) + k - 1) // k if i != j else 0 for j in range(n)] for i in range(n)]
    ev = list(range(0, n, 2))
    od = list(range(1, n, 2))
    me, mo = len(ev), len(od)
    A = [[D[ev[i]][ev[j]] for j in range(me)] for i in range(me)]
    B = [[D[ev[i]][od[j]] for j in range(mo)] for i in range(me)]
    C = [[D[od[i]][od[j]] for j in range(mo)] for i in range(mo)]
    W = [[B[i][j] - A[i][j] for j in range(mo)] for i in range(me)]
    Q = [[C[i][j] - B[i][j] - B[j][i] + A[i][j] for j in range(mo)] for i in range(mo)]
    M = np.zeros((n, n))
    M[:me, :me] = A
    M[:me, me:] = W
    M[me:, :me] = np.array(W).T
    M[me:, me:] = Q
    im = ax1.imshow(M, cmap="RdBu_r", vmin=-2.5, vmax=3.5)
    ax1.axhline(me - 0.5, color="black", lw=1.6)
    ax1.axvline(me - 0.5, color="black", lw=1.6)
    ax1.set_title("(a) Parity-Decoupled $D(P_{16}^6) \\to D(P_8^3)$ + $-(I+J)$ (Thm. 5.1)", fontsize=10.0, fontweight="bold")
    ax1.set_xlabel("Even indices ($0..7$) | Odd-diff indices ($8..15$)", fontsize=9.2)
    ax1.set_ylabel("Row index", fontsize=9.5)
    fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.04)

    # Right: k = 6 period-30 quadratic growth for n0 = 12, 13, 14, 15
    ts = np.arange(0, 6)
    # Compute exact curves dynamically via Theorem 3.1 to guarantee 100% accuracy!
    def bordered_E(nn, kk):
        AA = [[(abs(i - j) + kk - 1) // kk if i != j else 0 for j in range(nn)] for i in range(nn)]
        for i in range(nn - 1, kk - 1, -1):
            for j in range(nn): AA[i][j] -= AA[i - kk][j]
        for j in range(nn - 1, kk - 1, -1):
            for i in range(nn): AA[i][j] -= AA[i][j - kk]
        for i in range(1, kk):
            for j in range(nn): AA[i][j] -= AA[0][j]
        for j in range(1, kk):
            for i in range(nn): AA[i][j] -= AA[i][0]
        return AA

    def bareiss(MM):
        nn = len(MM); AA = [row[:] for row in MM]; sign = 1; prev = 1
        for kk in range(nn - 1):
            if AA[kk][kk] == 0:
                sw = next((rr for rr in range(kk + 1, nn) if AA[rr][kk] != 0), -1)
                if sw == -1: return 0
                AA[kk], AA[sw] = AA[sw], AA[kk]; sign = -sign
            piv = AA[kk][kk]
            for i in range(kk + 1, nn):
                for j in range(kk + 1, nn):
                    AA[i][j] = (AA[i][j] * piv - AA[i][kk] * AA[kk][j]) // prev
            prev = piv
        return sign * AA[nn - 1][nn - 1]

    for n0, col, mk in [(12, "#2563eb", "o"), (13, "#dc2626", "s"), (14, "#059669", "^"), (15, "#7c3aed", "d")]:
        E = bordered_E(n0, 6)
        detE = bareiss(E)
        E00 = [[E[i][j] for j in range(1, n0)] for i in range(1, n0)]
        d1 = bareiss(E00)
        w = [0] * n0
        for i in range(5):
            if i % 2 == 0: w[n0 - 5 + i] = 1
        v = [1 if idx == 0 else (-2 * w[idx]) for idx in range(n0)]
        d2 = -bareiss([[0] + v] + [[v[i]] + E[i] for i in range(n0)])
        dw = bareiss([[0] + w[1:]] + [[w[1:][i]] + E00[i] for i in range(n0 - 1)])
        c0 = detE
        c1 = (12 * detE + 5 * d1 + d2) // 2
        c2 = 15 * d1 - 5 * dw
        ys = [abs(c0 + c1 * int(t) + c2 * int(t) * int(t)) for t in ts]
        ax2.plot(ts, ys, marker=mk, color=col, lw=1.6, ms=5, label=f"$n={n0}+30t$ ($c_2={c2}$)")
    ax2.set_title("(b) Exact Period-30 Quadratics $|\\det(D(P_{n_0+30t}^6))|$ (Thm. 3.1)", fontsize=10.0, fontweight="bold")
    ax2.set_xlabel("Period shift $t$", fontsize=10)
    ax2.set_ylabel("$|\\det(D(P_{n_0+30t}^6))|$", fontsize=10)
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=8.0)
    fig.tight_layout()
    fig.savefig(OUT / "fig3_parity_decoupling_and_k6.pdf")
    fig.savefig(OUT / "fig3_parity_decoupling_and_k6.png", dpi=180)
    plt.close(fig)


def main() -> int:
    fig1_staircase_and_signflip()
    fig2_p4_quadratics_and_centrosym()
    fig3_parity_decoupling_heatmap()
    print("F78_FIGURES_DONE=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
