"""
Generate 3 publication-quality vector PDF figures for Frontier F90
(ARR-2026-5FZEKVPNNE84ERQW):
  1. figures/fig1_twisted_torus_nullity_and_inertia.pdf
  2. figures/fig2_three_column_inverse_and_asymmetry.pdf
  3. figures/fig3_mobius_lifting_pell_lucas_invariance.pdf
"""

import math
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FIG_DIR = os.path.join(ROOT, "figures")
os.makedirs(FIG_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def exact_nullity(q, m):
    if q % 2 == 0:
        return (q // 2 - 1) * m
    if m % 2 == 1:
        return 0
    return math.gcd(q, m - 2) - 1


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.05), gridspec_kw={"width_ratios": [1.05, 1.0]})

    # Left: Complete Nullity Phase Map over (q, m) in [2..11] x [2..12]
    qs = np.arange(2, 12)
    ms = np.arange(2, 13)
    grid = np.zeros((len(qs), len(ms)), dtype=int)
    for iq, q in enumerate(qs):
        for jm, m in enumerate(ms):
            grid[iq, jm] = exact_nullity(int(q), int(m))

    im = ax1.imshow(grid, origin="lower", aspect="auto", cmap="YlOrRd",
                    extent=[ms[0] - 0.5, ms[-1] + 0.5, qs[0] - 0.5, qs[-1] + 0.5],
                    vmin=0, vmax=36)
    for iq, q in enumerate(qs):
        for jm, m in enumerate(ms):
            v = grid[iq, jm]
            txt = str(v)
            col = "white" if v >= 20 else ("#999999" if v == 0 else "black")
            fw = "bold" if v > 0 else "normal"
            ax1.text(m, q, txt, ha="center", va="center", color=col, fontsize=7.2, fontweight=fw)

    cbar = fig.colorbar(im, ax=ax1, pad=0.02)
    cbar.set_label(r"Nullity $\dim\ker D(T(q,m))$")
    ax1.set_xlabel("Ring length $m$ (order $N = qm$)")
    ax1.set_ylabel("Twist stride count $q$")
    ax1.set_title("(a) Complete Nullity Atlas of $T(q, m)$")
    ax1.set_xticks(ms)
    ax1.set_yticks(qs)

    # Right: Positive Inertia Scaling across regimes
    ms_odd = np.arange(3, 18, 2)
    for q, col, mk in [(3, "#1f5aa6", "o"), (5, "#2ca02c", "s"), (7, "#d62728", "^")]:
        npos = [((q - 1) * (m - 1)) // 2 + 1 for m in ms_odd]
        ax2.plot(ms_odd, npos, marker=mk, color=col, lw=1.6, ms=5.0,
                 label=f"Odd $q={q}$: $n_+ = {(q-1)//2}(m-1)+1$")
    for q, col, ls in [(4, "#9467bd", "--"), (6, "#d95f02", "-.")]:
        p = q // 2
        npos = [p * ((m - 1) // 2) + 1 for m in ms_odd]
        ax2.plot(ms_odd, npos, linestyle=ls, marker="d", color=col, lw=1.5, ms=4.5,
                 label=f"Even $q={q}$ ($p={p}$): $n_+ = {p}(m-1)/2+1$")

    ax2.set_xlabel("Odd ring length $m = 2r + 1$")
    ax2.set_ylabel(r"Positive distance inertia $n_+(D(T(q,m)))$")
    ax2.set_title("(b) Exact Positive Inertia Scaling")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.8)
    ax2.grid(True, ls=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig1_twisted_torus_nullity_and_inertia.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0), gridspec_kw={"width_ratios": [1.1, 1.0]})

    # Left: Visual heatmap of the 3-column sparse matrix B_{7, 9} (q=7, m=9, p=3, r=4)
    q, m = 7, 9
    p, r = (q - 1) // 2, (m - 1) // 2
    B = np.zeros((q, m), dtype=int)
    for a in range(q):
        B[a, 0] = -2
        if a < p:
            ca = 4 * a - (2 * p - 1)
        elif a == p:
            ca = 0
        else:
            ca = -(4 * (2 * p - a) - (2 * p - 1))
        B[a, r] = -1 + q * ca
        B[a, r + 1] = -1 - q * ca

    im = ax1.imshow(B, cmap="RdBu_r", aspect="auto", vmin=-40, vmax=40)
    for a in range(q):
        for b in range(m):
            v = B[a, b]
            if v != 0:
                ax1.text(b, a, str(v), ha="center", va="center",
                         color="white" if abs(v) >= 20 else "black", fontsize=7.8, fontweight="bold")
            else:
                ax1.text(b, a, "0", ha="center", va="center", color="#bbbbbb", fontsize=7.0)
    cbar = fig.colorbar(im, ax=ax1, pad=0.02)
    cbar.set_label(r"Entry of $B_{7,9}$")
    ax1.set_xlabel(r"Column index $b \in \{0, \dots, 8\}$ (nonzero only on $b \in \{0, 4, 5\}$)")
    ax1.set_ylabel(r"Row block $a \in \{0, \dots, 6\}$")
    ax1.set_title(r"(a) Exact 3-Column Sparse Inverse Kernel $B_{7,9}$")
    ax1.set_xticks(range(m))
    ax1.set_yticks(range(q))

    # Right: Dramatic determinant asymmetry |det T(q, m)| vs |det T(m, q)| for fixed N = qm (symmetric lam0!)
    pairs = [(3, 5), (3, 7), (3, 9), (3, 11), (5, 7), (5, 9), (7, 9)]
    labels = [f"({q},{m})" for q, m in pairs]
    log_qm = []
    log_mq = []
    for q, m in pairs:
        lam0 = ((q + m) * (q * m - 1)) // 4
        log_qm.append(2 * (m - 1) * math.log10(q) + math.log10(lam0))
        log_mq.append(2 * (q - 1) * math.log10(m) + math.log10(lam0))

    x = np.arange(len(pairs))
    w = 0.36
    ax2.bar(x - w / 2, log_qm, width=w, color="#1f5aa6", label=r"$\log_{10}|\det D(T(q,m))|$ ($q < m$)")
    ax2.bar(x + w / 2, log_mq, width=w, color="#d95f02", label=r"$\log_{10}|\det D(T(m,q))|$ ($m > q$)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_xlabel(r"Odd pair $(q, m)$ with identical order $N=qm$ and $\lambda_0(q,m)=\lambda_0(m,q)$")
    ax2.set_ylabel(r"$\log_{10}|\det D|$")
    ax2.set_title(r"(b) Determinant Asymmetry: $q^{2(m-1)}\lambda_0$ vs. $m^{2(q-1)}\lambda_0$")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.8)
    ax2.grid(True, axis="y", ls=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig2_three_column_inverse_and_asymmetry.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.95))

    H = [1, 1]
    for _ in range(2, 12):
        H.append(2 * H[-1] + H[-2])

    # Left: Pell-Lucas torsion H_r invariance across lifting orders p = 1..5 for even m = 2r (r = 2..6)
    ps = np.arange(1, 6)
    for r, col, mk in [(2, "#1f5aa6", "o"), (3, "#2ca02c", "s"), (4, "#d95f02", "^"), (5, "#d62728", "D")]:
        Hr = H[r]
        # Plot log10 of last 2 invariant factors: H_r (constant!) vs lcm(H_r, tilde_lam0)
        vals_H = [math.log10(Hr)] * len(ps)
        vals_lcm = []
        for p in ps:
            tlam = (2 * r * r + 2 * r - 1) + 2 * r * (p - 1)
            g = math.gcd(Hr, tlam)
            vals_lcm.append(math.log10((Hr // g) * tlam))
        ax1.plot(ps, vals_H, marker=mk, color=col, lw=1.8, ms=5.0,
                 label=f"$m={2*r}$ ($r={r}$): $H_{r}={Hr}$ (invariant)")
        ax1.plot(ps, vals_lcm, linestyle="--", color=col, lw=1.0, alpha=0.65)

    ax1.set_xlabel("Cyclic lifting order $p$ ($q = 2p$, $T(2p, 2r)$)")
    ax1.set_ylabel(r"$\log_{10}$ invariant factor (solid: $H_r$; dashed: $\operatorname{lcm}(H_r,\tilde{\lambda}_0)$)")
    ax1.set_title("(a) Pell-Lucas Torsion Invariance Across All Lifts $p$")
    ax1.set_xticks(ps)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=7.6)
    ax1.grid(True, ls=":", alpha=0.45)

    # Right: Odd-m 2-adic SNF torsion count (p+1)m - 3 vs kernel dimension (p-1)m
    ps2 = np.arange(1, 7)
    m_val = 5
    two_cnt = [(p + 1) * m_val - 3 for p in ps2]
    ker_cnt = [(p - 1) * m_val for p in ps2]
    ax2.plot(ps2, two_cnt, "o-", color="#1f5aa6", lw=1.8, ms=5.5,
             label=r"$2$-torsion multiplicity $(p+1)m - 3$ ($m=5$)")
    ax2.plot(ps2, ker_cnt, "s--", color="#d62728", lw=1.8, ms=5.5,
             label=r"Kernel nullity $(p-1)m$ ($m=5$)")
    ax2.fill_between(ps2, ker_cnt, two_cnt, color="#1f5aa6", alpha=0.09,
                     label=r"Constant gap $2m - 3 = 7$ (Mobius $M_{10}$ core)")
    ax2.set_xlabel("Cyclic lifting order $p$ ($q = 2p$, $T(2p, 5)$)")
    ax2.set_ylabel("Multiplicity in $\\mathrm{SNF}(D(T(2p, 5)))$")
    ax2.set_title("(b) Odd-$m$ $2$-Adic Torsion vs. Lifting Nullity")
    ax2.set_xticks(ps2)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.8)
    ax2.grid(True, ls=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig3_mobius_lifting_pell_lucas_invariance.pdf"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("Generated all 3 F90 vector PDF figures cleanly.")
