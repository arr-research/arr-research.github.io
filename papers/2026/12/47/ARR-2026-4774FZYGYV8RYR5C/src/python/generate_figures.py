"""Generate 3 publication-quality PDF figures for Frontier F85 (ARR-2026-4774FZYGYV8RYR5C)."""
from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = Path(__file__).resolve().parent.parent.parent / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 7.6,
    "figure.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def fig1_graham_pollak_thresholds() -> None:
    """Fig 1: Prop. 2.2 & Theorem 2.3 — Exact det(T_{k+2}) = 7 - k, det(B_{k+2}) = k - 8, and n_GP(k) phase boundary."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.65), constrained_layout=True)

    ks = np.arange(3, 16)
    ax1.plot(ks, 7 - ks, marker="o", ms=4.5, lw=1.8, color="#1b4f72", label=r"$\det(T_{k+2}^{(k)}) = 7 - k$")
    ax1.plot(ks, ks - 8, marker="s", ms=4.5, lw=1.8, color="#922b21", label=r"$\det(B_{k+2}^{(k)}) = k - 8$")
    ax1.axhline(0, color="#444444", ls="--", lw=0.9, alpha=0.8)
    ax1.axvline(7, color="#1b4f72", ls=":", lw=0.9, alpha=0.6)
    ax1.axvline(8, color="#922b21", ls=":", lw=0.9, alpha=0.6)
    ax1.scatter([7], [0], color="#1b4f72", s=55, zorder=6)
    ax1.scatter([8], [0], color="#922b21", s=55, zorder=6)
    ax1.annotate(r"$k=7$: $\det T=0$", xy=(7, 0), xytext=(4.2, -5.0),
                 arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.9), fontsize=8, color="#1b4f72")
    ax1.annotate(r"$k=8$: $\det B=0$ ($n=11$)", xy=(8, 0), xytext=(8.8, -5.2),
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.9), fontsize=8, color="#922b21")
    ax1.set_xlabel(r"Path power $k$")
    ax1.set_ylabel(r"Exact integer determinant")
    ax1.set_title(r"(a) Exact Threshold Determinants (Prop. 2.2)")
    ax1.set_xlim(2.5, 15.5)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Exact Graham-Pollak threshold n_GP(k) vs universal line k + 2
    n_gp = np.array([9, 8, 9, 10, 10, 10, 11, 12, 13, 14, 15, 16, 17])
    ax2.plot(ks, ks + 2, ls="--", lw=1.3, color="#5d6d7e", label=r"Universal bound $n = k + 2$ ($T_{k+1}^{(k)} \succ 0$)")
    ax2.plot(ks[:6], n_gp[:6], marker="D", ms=5.0, lw=1.8, color="#b9770e", label=r"Small-$k$ regime $3 \leq k \leq 8$")
    ax2.plot(ks[6:], n_gp[6:], marker="o", ms=5.0, lw=1.9, color="#117a65", label=r"Universal regime $k \geq 9$: $n_{\mathrm{GP}}(k) = k + 2$")
    ax2.fill_between(ks, 2, n_gp, color="#117a65", alpha=0.10, label=r"Strict Graham--Pollak $(1, 0, n - 1)$")
    ax2.set_xlabel(r"Path power $k$")
    ax2.set_ylabel(r"Largest $n$ with strict inertia $(1, 0, n - 1)$")
    ax2.set_title(r"(b) Exact Graham--Pollak Phase Boundary $n_{\mathrm{GP}}(k)$ (Thm. 2.3)")
    ax2.set_xlim(2.5, 15.5)
    ax2.set_ylim(1.5, 18.5)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=7.2)

    fig.savefig(OUT_DIR / "fig1_graham_pollak_thresholds.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_dirichlet_symbol_and_density() -> None:
    """Fig 2: Theorem 4.1 & Corollary 4.2 — Factorized symbol f_k(theta) and exact density rho_+(k)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.65), constrained_layout=True)

    th = np.linspace(0.02, np.pi, 2000)
    for col, k in [("#1b4f72", 3), ("#922b21", 5), ("#117a65", 6)]:
        fk = 2.0 * np.sin(0.5 * k * th) * np.cos(0.5 * (k - 1) * th) / np.sin(0.5 * th)
        ax1.plot(th / np.pi, fk, lw=1.6, color=col, label=rf"$k={k}$ ($\rho_+ = {'1/6' if k==3 else '1/5'}$)")
        ax1.fill_between(th / np.pi, fk, 0, where=(fk < 0), color=col, alpha=0.10)
    ax1.axhline(0, color="#333333", ls="--", lw=0.9)
    ax1.set_xlabel(r"Normalized frequency $\theta / \pi$")
    ax1.set_ylabel(r"Toeplitz symbol $f_k(\theta)$")
    ax1.set_title(r"(a) Factorized Symbol $2\sin(\frac{k}{2}\theta)\cos(\frac{h}{2}\theta)/\sin(\frac{\theta}{2})$")
    ax1.set_xlim(0, 1.0)
    ax1.set_ylim(-2.6, 5.2)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    ks = np.arange(2, 21)
    rhos = np.array([(k - 1) / (4 * k) if k % 2 == 1 else (k - 2) / (4 * (k - 1)) for k in ks])
    odd_mask = (ks % 2 == 1)
    even_mask = (ks % 2 == 0)
    ax2.plot(ks, rhos, lw=1.2, color="#7f8c8d", alpha=0.7)
    ax2.scatter(ks[odd_mask], rhos[odd_mask], color="#922b21", s=42, marker="o", zorder=5,
                label=r"Odd $k$: $\rho_+(k) = \frac{k-1}{4k}$")
    ax2.scatter(ks[even_mask], rhos[even_mask], color="#1b4f72", s=42, marker="s", zorder=5,
                label=r"Even $k$: $\rho_+(k) = \frac{k-2}{4(k-1)}$")
    ax2.axhline(0.25, color="#117a65", ls="--", lw=1.2, label=r"Universal limit $\lim_{k\to\infty}\rho_+(k) = 1/4$")
    ax2.set_xlabel(r"Path power $k$")
    ax2.set_ylabel(r"Positive-inertia density $\rho_+(k) = \lim_{n\to\infty} n_+(D(P_n^k))/n$")
    ax2.set_title(r"(b) Exact Rational Positive-Inertia Density (Cor. 4.2)")
    ax2.set_xlim(1.5, 20.5)
    ax2.set_ylim(-0.015, 0.275)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=7.5)

    fig.savefig(OUT_DIR / "fig2_dirichlet_symbol_and_density.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_periodic_inertia_staircases() -> None:
    """Fig 3: Exact periodic inertia staircases n_+(D(P_n^k)) for k = 2, 3, 4, 5, 6 and k = 6 sporadic nullity."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.65), constrained_layout=True)

    def D_mat(n: int, k: int) -> np.ndarray:
        idx = np.arange(n)
        diff = np.abs(idx[:, None] - idx[None, :])
        return ((diff + k - 1) // k).astype(float)

    def T_mat(N: int, k: int) -> np.ndarray:
        idx = np.arange(N)
        diff = np.abs(idx[:, None] - idx[None, :])
        return ((diff > 0) & (diff <= k - 1)).astype(float) + 2.0 * (diff == 0).astype(float)

    ns = np.arange(2, 46)
    for col, k, lbl in [
        ("#5d6d7e", 2, r"$k=2$: $n_+ = 1$ ($\Delta=0$)"),
        ("#1b4f72", 3, r"$k=3$: $\Delta_{12} n_+ = 2$"),
        ("#117a65", 4, r"$k=4$: $\Delta_{12} n_+ = 2$"),
        ("#b9770e", 5, r"$k=5$: $\Delta_{40} n_+ = 8$"),
        ("#922b21", 6, r"$k=6$: $\Delta_{30} n_+ = 6$"),
    ]:
        vals = [int(np.sum(np.linalg.eigvalsh(D_mat(int(n), k)) > 1e-9)) for n in ns]
        ax1.step(ns, vals, where="mid", lw=1.6, color=col, label=lbl)
    ax1.set_xlabel(r"Graph order $n$")
    ax1.set_ylabel(r"Positive eigenvalue count $n_+(D(P_n^k))$")
    ax1.set_title(r"(a) Exact Periodic Inertia Staircases (Thms. 3.1 \& 4.1)")
    ax1.set_xlim(2, 45)
    ax1.set_ylim(0, 11)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.3)

    # Panel (b): k = 6 border-Schur mechanism around sporadic nullity n = 13
    ns6 = np.arange(2, 34)
    np_D = []
    nm_T = []
    n0_D = []
    for n in ns6:
        eD = np.linalg.eigvalsh(D_mat(int(n), 6))
        eT = np.linalg.eigvalsh(T_mat(int(n) - 1, 6))
        np_D.append(int(np.sum(eD > 1e-9)))
        n0_D.append(int(np.sum(np.abs(eD) <= 1e-9)))
        nm_T.append(int(np.sum(eT < -1e-9)))
    ax2.step(ns6, np_D, where="mid", lw=1.9, color="#922b21", label=r"$n_+(D(P_n^6))$")
    ax2.step(ns6, nm_T, where="mid", lw=1.6, ls="--", color="#1b4f72", label=r"$n_-(T_{n-1}^{(6)})$")
    ax2.scatter([13], [2], color="#b9770e", s=65, marker="D", zorder=6,
                label=r"Sporadic nullity $n=13$: $n_+(D)=n_-(T)=2$")
    ax2.annotate(r"$n=13$: $\mathbf{1}^T T_{12}^{-1}\mathbf{1}=0$", xy=(13, 2), xytext=(15.5, 0.8),
                 arrowprops=dict(arrowstyle="->", color="#b9770e", lw=1.0), fontsize=8, color="#b9770e")
    ax2.set_xlabel(r"Graph order $n$")
    ax2.set_ylabel(r"Eigenvalue count")
    ax2.set_title(r"(b) Border-Schur Shift $n_+(D) - n_-(T) \in \{0, 1\}$ ($k = 6$)")
    ax2.set_xlim(2, 33)
    ax2.set_ylim(-0.3, 8.2)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.3)

    fig.savefig(OUT_DIR / "fig3_periodic_inertia_staircases.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_graham_pollak_thresholds()
    fig2_dirichlet_symbol_and_density()
    fig3_periodic_inertia_staircases()
    print("F85_FIGURES_GENERATED=3")
