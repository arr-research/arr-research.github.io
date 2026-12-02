"""Publication figure generator for Frontier F81 (ARR-2026-2SQKCMA3XW8KRBX4)."""
from __future__ import annotations

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from verify_snf_collapse_symmetric_kernel import (
    B_plus,
    C_ord,
    M_skew_kernel,
    M_tilde_sym,
    exact_bareiss_det,
    snf_nonunit,
)

OUT = Path(__file__).resolve().parents[2] / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.2,
    }
)


def fig1_bordered_congruence_and_snf_collapse() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.1))

    # Panel (a): Heatmap of (B_16^{(5)})_+ = -P_odd D_+(17, 5) Q_odd
    B = np.array(B_plus(16, 5), dtype=float)
    im = axes[0].imshow(B, cmap="RdBu_r", vmin=-2.2, vmax=3.2, aspect="equal")
    axes[0].set_title(r"(a) Exact congruence $-P_{\mathrm{odd}} D_+(17, 5) Q_{\mathrm{odd}} = (B_{16}^{(5)})_+$")
    axes[0].set_xlabel("Column index (0..7 symmetric Toeplitz, 8 border)")
    axes[0].set_ylabel("Row index (0..7 symmetric Toeplitz, 8 border)")
    for i in range(B.shape[0]):
        for j in range(B.shape[1]):
            v = int(B[i, j])
            if v != 0:
                axes[0].text(j, i, str(v), ha="center", va="center", fontsize=7.5,
                             color="white" if abs(v) >= 2 else "black")
    fig.colorbar(im, ax=axes[0], shrink=0.82, label="Exact integer entry")

    # Panel (b): Universal SNF non-unit factor count bound d_- and d_+ + 1 vs matrix order n
    ks = [2, 3, 4, 5, 6, 7, 8]
    d_skew_max = [(k // 2) for k in ks]
    d_sym_max = [(k // 2) + 1 for k in ks]
    obs_skew = []
    obs_sym = []
    for k in ks:
        ms = max((len(snf_nonunit(M_skew_kernel(n - 1, k))) for n in range(2, 32)), default=0)
        mp = max((len(snf_nonunit(M_tilde_sym(n - 1, k))) for n in range(2, 32)), default=0)
        obs_skew.append(ms)
        obs_sym.append(mp)
    x = np.arange(len(ks))
    w = 0.28
    axes[1].bar(x - w / 2, obs_skew, width=w, color="#1f77b4", label=r"Observed max $\mathrm{SNF}_{\neq 1}(D_-)$ ($n \leq 31$)")
    axes[1].bar(x + w / 2, obs_sym, width=w, color="#d62728", alpha=0.85, label=r"Observed max $\mathrm{SNF}_{\neq 1}(D_+)$ ($n \leq 31$)")
    axes[1].plot(x - w / 2, d_skew_max, "ko--", ms=4.5, lw=1.2, label=r"Universal bound $d_-^{\max} = \lfloor k/2 \rfloor$")
    axes[1].plot(x + w / 2, d_sym_max, "s-", color="#7f0000", ms=4.5, lw=1.2, label=r"Universal bound $d_+^{\max} + 1 = \lfloor k/2 \rfloor + 1$")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels([f"k={k}" for k in ks])
    axes[1].set_ylabel("Non-unit invariant factor count")
    axes[1].set_title(r"(b) Half-dimensional SNF collapse bounds (Theorem 3.1)")
    axes[1].grid(axis="y", ls=":", alpha=0.45)
    axes[1].legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(OUT / "fig1_bordered_congruence_and_snf_collapse.pdf")
    plt.close(fig)


def fig2_k4_snf_and_half_period_linear_quadratic() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.2))

    # Panel (a): Complete closed-form SNF invariant factors of D_-(n, 4) for even n = 12t + r
    ts = np.arange(0, 6)
    axes[0].plot(ts, 3 * ts + 1, "o-", color="#1f77b4", lw=1.8, label=r"$n = 12t+2$: cyclic $[3t+1]$")
    axes[0].plot(ts, 2 * ts + 1, "s-", color="#2ca02c", lw=1.8, label=r"$n = 12t+4$: cyclic $[2t+1]$")
    axes[0].plot(ts, 3 * ts + 2, "^-", color="#9467bd", lw=1.8, label=r"$n = 12t+6$: cyclic $[3t+2]$")
    axes[0].plot(ts, ts + 1, "D--", color="#ff7f0e", lw=1.8, label=r"$n = 12t+8,\,12t+12$: cyclic $[t+1]$")
    axes[0].plot(ts, ts + 1, "X-", color="#d62728", ms=7.5, lw=1.3, alpha=0.85,
                 label=r"$n = 12t+10$: non-cyclic $[t+1,\, 0]$")
    axes[0].set_xlabel(r"Half-period index $t$ ($P_4 = 12$)")
    axes[0].set_ylabel("Leading non-unit invariant factor")
    axes[0].set_title(r"(a) Exact closed-form SNF of $D_-(n, 4)$ (Corollary 3.2)")
    axes[0].grid(ls=":", alpha=0.45)
    axes[0].legend(loc="upper left", frameon=True, fontsize=7.8)

    # Panel (b): Exact signed half-period symmetric laws: linear (k=3 all n, k=4 even n) vs quadratic (k=4 odd n)
    t_vals = list(range(6))
    # k=3, n=2+12t (odd k -> affine linear in t with sign (-1)^t)
    y_k3_n2 = [((-1) ** t) * ((-1) ** ((2 + 12 * t + 1) // 2)) * exact_bareiss_det(M_tilde_sym(1 + 12 * t, 3)) for t in t_vals]
    # k=4, n=4+12t (even k, even n -> affine linear in t with sign (-1)^t)
    y_k4_n4 = [((-1) ** t) * ((-1) ** ((4 + 12 * t + 1) // 2)) * exact_bareiss_det(M_tilde_sym(3 + 12 * t, 4)) for t in t_vals]
    # k=4, n=3+12t (even k, odd n -> EXACT QUADRATIC in t with sign (-1)^t)
    y_k4_n3 = [((-1) ** t) * ((-1) ** ((3 + 12 * t + 1) // 2)) * exact_bareiss_det(M_tilde_sym(2 + 12 * t, 4)) for t in t_vals]
    # k=4, n=5+12t (even k, odd n -> EXACT QUADRATIC in t with sign (-1)^t)
    y_k4_n5 = [((-1) ** t) * ((-1) ** ((5 + 12 * t + 1) // 2)) * exact_bareiss_det(M_tilde_sym(4 + 12 * t, 4)) for t in t_vals]

    axes[1].plot(t_vals, y_k3_n2, "o--", color="#1f77b4", lw=1.7, label=r"$k=3,\,n=2+12t$ (linear, rank-1)")
    axes[1].plot(t_vals, y_k4_n4, "s--", color="#2ca02c", lw=1.7, label=r"$k=4,\,n=4+12t$ (linear, rank-1)")
    axes[1].plot(t_vals, y_k4_n3, "^-", color="#d62728", lw=2.0, label=r"$k=4,\,n=3+12t$ (quadratic, rank-2)")
    axes[1].plot(t_vals, y_k4_n5, "D-", color="#ff7f0e", lw=2.0, label=r"$k=4,\,n=5+12t$ (quadratic, rank-2)")
    axes[1].axhline(0, color="black", lw=0.7, alpha=0.5)
    axes[1].set_xlabel(r"Half-period step $t$")
    axes[1].set_ylabel(r"Signed $\varepsilon^t \det_{\mathrm{sym}}(D(P_{n + t H}^k))$")
    axes[1].set_title(r"(b) Half-period linear vs. quadratic laws (Theorem 4.1)")
    axes[1].grid(ls=":", alpha=0.45)
    axes[1].legend(loc="best", frameon=True, fontsize=7.8)

    fig.tight_layout()
    fig.savefig(OUT / "fig2_k4_snf_and_half_period_linear_quadratic.pdf")
    plt.close(fig)


def fig3_symmetric_kernel_crt_structure() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.0))

    # Panel (a): Rank-1 vs Rank-2 half-period shift matrix for even k=6 (r=3, P_6=30)
    # p=0 (odd n=3, N=2): Delta = w_3^+ (z_3^+)^T - 5 * 1_4 e_4^T (4 x 4 rank-2!)
    C0 = np.array(C_ord(2, 6), dtype=int)
    C1 = np.array(C_ord(32, 6), dtype=int)
    # Apply J_4 on rows and diag((-1)^3 I_3, 1) on cols:
    T1 = C1[::-1, :].copy()
    T1[:, :3] *= -1
    D_p0 = T1 - C0

    im0 = axes[0].imshow(D_p0, cmap="RdBu_r", vmin=-6, vmax=6, aspect="equal")
    axes[0].set_title(r"(a) Exact rank-2 shift $\Delta_6^{(0)} = w_3^+(z_3^+)^T - 5\mathbf{1}_4 e_4^T$ ($k=6$, odd $n$)")
    axes[0].set_xlabel("Column index (0..2 kernel, 3 border)")
    axes[0].set_ylabel("Ordered row index (0..3)")
    for i in range(4):
        for j in range(4):
            axes[0].text(j, i, str(int(D_p0[i, j])), ha="center", va="center", fontsize=10,
                         color="white" if abs(D_p0[i, j]) >= 4 else "black")
    fig.colorbar(im0, ax=axes[0], shrink=0.82)

    # Panel (b): Odd-k exact slope law verification for k=5 (L_5 = 40):
    # (-1)^2 det_sym(n + 40) - det_sym(n) == -(-1)^{ceil(n/2)} * 4 * det((T_{n-1}^{(5)})_+)
    ns = list(range(2, 18))
    slopes = []
    for n in ns:
        sgn_c = 1 if (((n + 1) // 2) % 2 == 0) else -1
        d0 = sgn_c * exact_bareiss_det(M_tilde_sym(n - 1, 5))
        d1 = sgn_c * exact_bareiss_det(M_tilde_sym(n - 1 + 40, 5))
        slopes.append(d1 - d0)
    colors = ["#1f77b4" if (n % 2 == 0) else "#d62728" for n in ns]
    axes[1].bar(ns, slopes, color=colors, width=0.68, edgecolor="black", lw=0.5)
    axes[1].axhline(0, color="black", lw=0.8)
    axes[1].set_xticks(ns)
    axes[1].set_xlabel(r"Order $n$ (blue: even $n$, red: odd $n$)")
    axes[1].set_ylabel(r"Half-period slope $\Delta_{40}\det_{\mathrm{sym}}(D(P_n^5))$")
    axes[1].set_title(r"(b) Exact odd-$k$ slope law $-(-1)^{\lceil n/2 \rceil}(k-1)\det((T_{n-1}^{(k)})_+)$ ($k=5$)")
    axes[1].grid(axis="y", ls=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(OUT / "fig3_symmetric_kernel_crt_structure.pdf")
    plt.close(fig)


def main() -> int:
    fig1_bordered_congruence_and_snf_collapse()
    fig2_k4_snf_and_half_period_linear_quadratic()
    fig3_symmetric_kernel_crt_structure()
    print("F81_FIGURES_DONE=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
