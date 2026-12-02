"""Generate 3 publication-quality figures for Frontier F80 (ARR-2026-6QFB9P2CKV8E8VCA)."""
from __future__ import annotations

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DATA = json.loads((ROOT / "data" / "f80_exact_verification.json").read_text(encoding="utf-8"))
OUT = ROOT / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def phi_k(k: int, p: int, a: int, s: int) -> int:
    u = s % k
    return (1 if u == (a + 1 - p) else 0) - (1 if u == (k - 1 - a) else 0)


def psi_k(k: int, p: int, b: int, s: int) -> int:
    h = k - 1
    sgn = 1 if ((s // h) % 2 == 0) else -1
    v = s % h
    val = (1 if v == (h - 1 - b) else 0) - (1 if (b >= p and v == (b - p)) else 0)
    return sgn * val


def T_skew(N: int, k: int) -> np.ndarray:
    h = k - 1
    T = np.array([[2 if i == j else (1 if abs(i - j) <= h else 0) for j in range(N)] for i in range(N)], dtype=float)
    m = N // 2
    return np.array([[T[i, j] - T[i, N - 1 - j] for j in range(m)] for i in range(m)], dtype=float)


def fig1_toeplitz_skew_and_kernels() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.2))
    Ts = T_skew(24, 5)
    im = ax1.imshow(Ts, cmap="RdBu_r", vmin=-2.2, vmax=2.2)
    ax1.set_title("(a) Exact Identification $-E_{25}^{\\mathrm{skew}} = (T_{24}^{(5)})_-$ (Thm. 2.1)", fontsize=9.7, fontweight="bold")
    ax1.set_xlabel("Column index $j \\in \\{0, \\dots, 11\\}$")
    ax1.set_ylabel("Row index $i \\in \\{0, \\dots, 11\\}$")
    fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.04)

    # Right: two-spike kernels phi_0(s), psi_0(s) and cumulative scalar sum for k=3 (odd) and k=4 (even, p=0)
    ms = np.arange(0, 26)
    s3_ev = [1 + sum(phi_k(3, 0, 0, s) * psi_k(3, 0, 0, s) for s in range(int(m))) for m in ms]
    s3_od = [1 + sum(phi_k(3, 1, 0, s) * psi_k(3, 1, 0, s) for s in range(int(m))) for m in ms]
    s4_ev = [1 + sum(phi_k(4, 0, 0, s) * psi_k(4, 0, 0, s) for s in range(int(m))) for m in ms]
    ax2.step(ms, s3_ev, where="mid", lw=1.7, color="#2563eb", label="$k=3, p=0$ ($d=1$, period $12$, anti-per $6$)")
    ax2.step(ms, s3_od, where="mid", lw=1.5, ls="--", color="#059669", label="$k=3, p=1$ ($d=1$, anti-per $6$)")
    ax2.step(ms, s4_ev, where="mid", lw=1.8, ls=":", color="#dc2626", label="$k=4, p=0$ (odd $n$, $d=1$, $|M| \\in \\{0, 1\\}$)")
    ax2.axhline(0, color="black", lw=0.8)
    ax2.set_title("(b) Exact $1\\times 1$ Kernel Sums $M_{\\mathrm{skew}}(N, k)$ (Thm. 3.1 & Cor. 5.2)", fontsize=9.6, fontweight="bold")
    ax2.set_xlabel("Half-order $m = \\lfloor N/2 \\rfloor$")
    ax2.set_ylabel("Scalar determinant $M_{\\mathrm{skew}}(N, k)$")
    ax2.set_ylim(-2.5, 2.7)
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=7.9, loc="lower left")

    fig.tight_layout()
    fig.savefig(OUT / "fig1_toeplitz_skew_and_kernels.pdf")
    fig.savefig(OUT / "fig1_toeplitz_skew_and_kernels.png", dpi=180)
    plt.close(fig)


def fig2_half_period_sign_laws() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.0))
    # Left: universal half-period sign map for k = 2..12
    ks = np.arange(2, 13)
    signs = []
    colors = []
    for k in ks:
        if k % 2 == 1:
            eps = 1 if (((k - 1) // 2) % 2 == 0) else -1
            colors.append("#2563eb")
        else:
            r = k // 2
            eps = 1 if ((r * (r + 1) // 2) % 2 == 0) else -1
            colors.append("#dc2626")
        signs.append(eps)
    ax1.bar(ks, signs, color=colors, width=0.62, edgecolor="black", lw=0.7)
    ax1.axhline(0, color="black", lw=0.9)
    ax1.set_xticks(ks)
    ax1.set_yticks([-1, 0, 1])
    ax1.set_ylim(-1.45, 1.45)
    ax1.set_title("(a) Universal Half-Period Sign $\\varepsilon_k$ ($k=2..12$, Thm. 4.1)", fontsize=9.7, fontweight="bold")
    ax1.set_xlabel("Path power $k$ (blue: odd $(-1)^{(k-1)/2}$; red: even $(-1)^{r(r+1)/2}$)")
    ax1.set_ylabel("Half-period sign $\\varepsilon_k$")
    ax1.grid(axis="y", alpha=0.25)

    # Right: exact period-halving trajectories for k=4 (eps=-1) vs k=6 (eps=+1) on even n
    ts = np.arange(0, 6)
    # k=4, n=8 + 12t -> (-1)^t * (t + 1)
    y4 = [((-1)**int(t)) * (int(t) + 1) for t in ts]
    y4_rect = [abs(v) for v in y4]
    # k=6, n=14 + 30t -> (+1)^t * (3 + 5t)
    y6 = [3 + 5 * int(t) for t in ts]
    ax2.plot(ts, y4, "o--", color="#dc2626", lw=1.4, ms=5, label="$k=4$ ($\\varepsilon_4=-1$): $\\det_{\\mathrm{skew}}(8+12t)=(-1)^t(t+1)$")
    ax2.plot(ts, y4_rect, "s-", color="#f59e0b", lw=1.5, ms=4.5, label="$k=4$ rectified: $\\varepsilon_4^t \\det_{\\mathrm{skew}}(8+12t)=t+1$")
    ax2.plot(ts, y6, "^-", color="#2563eb", lw=1.6, ms=5.5, label="$k=6$ ($\\varepsilon_6=+1$): $\\det_{\\mathrm{skew}}(14+30t)=3+5t$")
    ax2.axhline(0, color="black", lw=0.8)
    ax2.set_title("(b) Exact Period-Halving Linearity over $P_k$ (Thm. 4.1(b))", fontsize=9.7, fontweight="bold")
    ax2.set_xlabel("Half-period shift $t$ (step $P_k = k(k-1)$)")
    ax2.set_ylabel("Skew determinant")
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=7.6, loc="upper left")

    fig.tight_layout()
    fig.savefig(OUT / "fig2_half_period_sign_laws.pdf")
    fig.savefig(OUT / "fig2_half_period_sign_laws.png", dpi=180)
    plt.close(fig)


def fig3_odd_k_path_laplacian_core() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1))
    # Left: Heatmap of Delta = B^T (T_{P_7}^{(7)})^{-1} B = 2 A_6^{-1} (6x6 Green's function of path Laplacian)
    k = 7
    h = k - 1
    Delta = np.array([[2.0 * (h - max(a, b)) - 2.0 * (h - a) * (h - b) / k for b in range(h)] for a in range(h)])
    im = ax1.imshow(Delta, cmap="viridis")
    for a in range(h):
        for b in range(h):
            num = 2 * k * (h - max(a, b)) - 2 * (h - a) * (h - b)
            ax1.text(b, a, f"{num}/7", ha="center", va="center", color="white" if Delta[a, b] < 2.2 else "black", fontsize=8.0)
    ax1.set_title("(a) $B^T (T_{42}^{(7)})^{-1} B = 2 A_6^{-1}$ (Thm. 5.1)", fontsize=9.7, fontweight="bold")
    ax1.set_xlabel("Index $b \\in \\{0, \\dots, 5\\}$")
    ax1.set_ylabel("Index $a \\in \\{0, \\dots, 5\\}$")
    fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.04)

    # Right: Alternating block solution y_half for k = 5 (P_5 = 20)
    k5 = 5
    h5 = 4
    P5 = 20
    xs = np.arange(P5)
    yh = [1 if ((j // h5) % 2 == 0) else 0 for j in xs]
    ax2.bar(xs, yh, color=["#2563eb" if v == 1 else "#e5e7eb" for v in yh], edgecolor="black", lw=0.7)
    ax2.set_title("(b) Alternating-Block Vector $y^{\\mathrm{half}}$ ($k=5$, $T_{20}^{(5)} y^{\\mathrm{half}} = 5\\mathbf{1}$, Thm. 5.1)", fontsize=9.3, fontweight="bold")
    ax2.set_xlabel("Coordinate index $j \\in \\{0, \\dots, 19\\}$ ($5$ blocks of length $h=4$)")
    ax2.set_ylabel("$(y^{\\mathrm{half}})_j$")
    ax2.set_ylim(-0.1, 1.3)
    ax2.text(9.5, 1.12, "$\\sum y^{\\mathrm{half}} = 12 = (5^2 - 1)/2$", ha="center", fontsize=9.0, fontweight="bold", color="#1e3a8a")
    ax2.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUT / "fig3_odd_k_path_laplacian_core.pdf")
    fig.savefig(OUT / "fig3_odd_k_path_laplacian_core.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    fig1_toeplitz_skew_and_kernels()
    fig2_half_period_sign_laws()
    fig3_odd_k_path_laplacian_core()
    print("F80_FIGURES_DONE=True")
