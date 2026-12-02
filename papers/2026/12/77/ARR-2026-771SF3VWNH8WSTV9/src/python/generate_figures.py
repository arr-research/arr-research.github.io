"""Generate 3 publication-quality PDF figures for Frontier F84 (ARR-2026-771SF3VWNH8WSTV9)."""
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
    "axes.titlesize": 10.3,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 7.8,
    "figure.dpi": 300,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def fig1_odd_2torsion_pyramids() -> None:
    """Fig 1: Theorem 2.1 & Corollary 2.2 — Width-(2g - 1) 2-elementary torsion pyramids."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.65), constrained_layout=True)

    # Panel (a): 2-elementary torsion multiplicity (g - 2) - |delta| for |delta| <= g - 2
    for col, lbl, g in [
        ("#c0392b", r"$k=5,\, q+1=4$ ($g=4$, width $7$, peak $2$-mult $=2$)", 4),
        ("#1b4f72", r"$k=9,\, q+1=8$ ($g=8$, width $15$, peak $2$-mult $=6$)", 8),
        ("#117a65", r"$k=13,\, q+1=12$ ($g=12$, width $23$, peak $2$-mult $=10$)", 12),
    ]:
        ds = np.arange(-(g - 1), g)
        mult2 = np.maximum(0, (g - 2) - np.abs(ds))
        ax1.plot(ds, mult2, marker="o", ms=3.5, lw=1.8, color=col, label=lbl)
        ax1.fill_between(ds, 0, mult2, color=col, alpha=0.10)
    ax1.axvline(0, color="#555555", ls="--", lw=0.9, alpha=0.7)
    ax1.set_xlabel(r"Offset $\delta = n - (qk + 2)$")
    ax1.set_ylabel(r"Multiplicity of factor $2$ in $\mathrm{SNF}_{\neq 1}$")
    ax1.set_title(r"(a) Universal $2$-Elementary Torsion Pyramids (Thm. 2.3)")
    ax1.set_ylim(-0.4, 11.2)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.3)

    # Panel (b): Affine last invariant factor across |delta| <= g - 1 for k=9, q+1=8 (c=1) & k=13, q+1=6 (c=0, c+=2)
    for col, mk, lbl, q1, g, cm in [
        ("#1b4f72", "o", r"$k=9,\, q+1=8,\, g=8$ ($c^-=c^+=1$)", 8, 8, 1),
        ("#b9770e", "s", r"$k=13,\, q+1=6,\, g=6$ ($c^-=0,\, c^+=2$)", 6, 6, 0),
        ("#922b21", "^", r"$k=13,\, q+1=4,\, g=4$ ($c^-=-1,\, c^+=3$)", 4, 4, -1),
    ]:
        cp = 2 - cm
        ds = np.arange(-(g - 1), g)
        vals = []
        for delta in ds:
            d = abs(int(delta))
            lam = abs((1 + cm * d) * q1 + d) if delta >= 0 else abs((1 + cp * d) * q1 - d)
            vals.append(2 * lam if d <= g - 2 else lam)
        ax2.plot(ds, vals, marker=mk, ms=4.2, lw=1.7, color=col, label=lbl)
    ax2.axvline(0, color="#555555", ls="--", lw=0.9, alpha=0.7)
    ax2.set_xlabel(r"Offset $\delta = n - (qk + 2)$")
    ax2.set_ylabel(r"Largest invariant factor $d_{\max}(D(P_{qk+2+\delta}^k))$")
    ax2.set_title(r"(b) Wing Slopes & Factor-$2$ Drop at $|\delta|=g-1$ (Thm. 2.3)")
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.3)

    fig.savefig(OUT_DIR / "fig1_odd_2torsion_pyramids.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_k5_40_residue_landscape() -> None:
    """Fig 2: Theorem 3.1 — Complete 40-residue SNF landscape of D(P_n^5)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.65), constrained_layout=True)

    rs = np.arange(1, 41)
    slopes = np.array([
        8, 12, 16, 20, 24, 16, 8, 4, 4, 4,
        8, 20, 32, 48, 32, 16, 32, 48, 32, 20,
        8, 4, 4, 4, 8, 16, 24, 20, 16, 12,
        8, 4, 4, 4, 4, 4, 4, 4, 4, 4,
    ])
    zeros = np.array([
        0, 0, 0, 0, 0, 0, 0, 0, 1, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 1, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 1, 2, 3, 4, 3, 2, 1, 0,
    ])
    mult2 = np.zeros(40, dtype=int)
    mult2[14] = 1  # r=15
    mult2[15] = 2  # r=16
    mult2[16] = 1  # r=17

    colors = []
    for r in rs:
        if 32 <= r <= 40:
            colors.append("#922b21")
        elif 13 <= r <= 19:
            colors.append("#1b4f72")
        elif r in (9, 23):
            colors.append("#b9770e")
        else:
            colors.append("#5d6d7e")

    ax1.bar(rs, slopes, color=colors, width=0.78, edgecolor="white", lw=0.4)
    ax1.set_xlabel(r"Residue $r \in \{1, \dots, 40\}$ ($n = 40t + r + 1$)")
    ax1.set_ylabel(r"Linear slope $b_r$ in $d_{\max} = b_r t + a_r$")
    ax1.set_title(r"(a) Exact Affine Slopes Across All 40 Residues of $D(P_n^5)$")
    ax1.set_xlim(0.2, 40.8)
    ax1.set_ylim(0, 54)
    ax1.grid(True, axis="y", ls=":", alpha=0.45)

    ax2.plot(rs, zeros, marker="o", ms=3.5, lw=1.8, color="#922b21", label=r"Nullity $\nu(D(P_n^5))$ (terminal & $r=9,23$)")
    ax2.fill_between(rs, 0, zeros, color="#922b21", alpha=0.14)
    ax2.plot(rs, mult2, marker="s", ms=4.0, lw=1.8, color="#1b4f72", label=r"$2$-torsion mult. (half-period $r=15,16,17$)")
    ax2.fill_between(rs, 0, mult2, color="#1b4f72", alpha=0.16)
    ax2.set_xlabel(r"Residue $r \in \{1, \dots, 40\}$ ($n = 40t + r + 1$)")
    ax2.set_ylabel(r"Nullity / $2$-torsion multiplicity")
    ax2.set_title(r"(b) Nullity & Half-Period $2$-Torsion Architecture of $D(P_n^5)$")
    ax2.set_xlim(0.5, 40.5)
    ax2.set_ylim(-0.25, 4.6)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.6)

    fig.savefig(OUT_DIR / "fig2_k5_40_residue_landscape.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_k6_30_residue_landscape() -> None:
    """Fig 3: Theorem 4.1 — Complete 30-residue SNF landscape of D(P_n^6)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.65), constrained_layout=True)

    rs = np.arange(1, 31)
    quad_c2 = np.array([
        0, 35, 40, 45, 0, 45, 0, 5, 0, 0,
        0, 5, 0, 45, 0, 45, 40, 35, 0, 15,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 15,
    ])
    # Highlight 2-factor linear families by plotting their product leading coeff (25 or 45 or 5) on panel (b)
    zeros_t0 = np.array([
        0, 0, 0, 0, 0, 0, 0, 0, 0, 1,
        0, 1, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 1, 2, 3, 4, 3, 2, 1, 0, 0,
    ])
    zeros_tge1 = zeros_t0.copy()
    zeros_tge1[11] = 0  # r=12 sporadic nullity only at t=0 (n=13)

    ax1.bar(rs, quad_c2, color="#117a65", width=0.76, edgecolor="white", lw=0.4,
            label=r"Cyclic quadratic $c_2 t^2 + c_1 t + c_0$")
    # Plot exact leading t^2 coefficient of det = d_1 * d_2 for 2-factor linear residues (25 for DS, 45 for r=5,15, 5 for TP)
    det_c2_2fac = np.zeros(30, dtype=int)
    for r in (1, 7, 13, 19):
        det_c2_2fac[r - 1] = 25
    for r in (5, 15):
        det_c2_2fac[r - 1] = 45
    for r in (21, 29):
        det_c2_2fac[r - 1] = 5
    ax1.bar(rs, det_c2_2fac, color="#b9770e", width=0.76, edgecolor="white", lw=0.4,
            label=r"$2$-factor linear ($d_1 d_2$ lead coeff., nonsing.)")
    ax1.set_xlabel(r"Residue $r \in \{1, \dots, 30\}$ ($n = 30t + r + 1$)")
    ax1.set_ylabel(r"Leading $t^2$ coeff. of $|\det|$ (nonsing. $t\geq 1$)")
    ax1.set_title(r"(a) Exact Quadratic & $2$-Factor Linear Regimes of $D(P_n^6)$")
    ax1.set_xlim(0.2, 30.8)
    ax1.set_ylim(0, 54)
    ax1.grid(True, axis="y", ls=":", alpha=0.45)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.2)

    ax2.plot(rs, zeros_tge1, marker="o", ms=3.8, lw=1.8, color="#922b21",
             label=r"Persistent nullity $\nu(D(P_{30t+r+1}^6))$ ($t\geq 1$)")
    ax2.fill_between(rs, 0, zeros_tge1, color="#922b21", alpha=0.14)
    ax2.scatter([12], [1], color="#1b4f72", s=55, marker="D", zorder=6,
                label=r"Sporadic nullity at $r=12,\, t=0$ ($n=13$)")
    ax2.set_xlabel(r"Residue $r \in \{1, \dots, 30\}$ ($n = 30t + r + 1$)")
    ax2.set_ylabel(r"Nullity $\nu(D(P_n^6))$")
    ax2.set_title(r"(b) Terminal Pyramid, Interior Peak ($r=10$) & Sporadic $r=12$")
    ax2.set_xlim(0.5, 30.5)
    ax2.set_ylim(-0.25, 4.6)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.5)

    fig.savefig(OUT_DIR / "fig3_k6_30_residue_landscape.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_odd_2torsion_pyramids()
    fig2_k5_40_residue_landscape()
    fig3_k6_30_residue_landscape()
    print("FIGURES_GENERATED=3")
