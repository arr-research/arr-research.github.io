#!/usr/bin/env python3
"""Generate publication-quality figures for Frontier F71 (ARR-2026-34X767AMHF959SZC)."""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG_DIR = Path(__file__).resolve().parents[2].joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
})


def transfer_snf(p, r):
    A = p * (p + 1) // 2
    B = p * (p - 1) // 2
    def padd(P, Q):
        n = max(len(P), len(Q))
        return [(P[i] if i < len(P) else 0) + (Q[i] if i < len(Q) else 0) for i in range(n)]
    def pmul(P, Q):
        res = [0] * (len(P) + len(Q) - 1)
        for i, x in enumerate(P):
            for j, y in enumerate(Q):
                res[i + j] += x * y
        return res
    M = [[[A], [0, B]], [[B], [0, A]]]
    P = [[[1], [0]], [[0], [1]]]
    for _ in range(r):
        P = [[padd(pmul(P[i][0], M[0][j]), pmul(P[i][1], M[1][j])) for j in range(2)] for i in range(2)]
    tr = padd(P[0][0], P[1][1])
    tr = tr[: r + 1] + [0] * max(0, r + 1 - len(tr))
    tr[0] -= 1
    tr[r] -= p ** r
    return tr


def fig1_snf_palindromic_profiles():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel (a): Normalized SNF multiplicity profile for p = 3 across r = 1, 2, 3, 4
    colors = ["#94a3b8", "#2563eb", "#0f766e", "#7c3aed"]
    markers = ["o", "s", "D", "^"]
    for idx, r in enumerate([1, 2, 3, 4]):
        mu = transfer_snf(3, r)
        tot = float(3 ** (2 * r) - 1)
        xs = np.linspace(0.0, 1.0, r + 1)
        ys = [v / tot for v in mu]
        ax1.plot(xs, ys, marker=markers[idx], color=colors[idx], linewidth=1.8, markersize=6.0,
                 label=fr"$p=3, r={r}$ ($q={3**r}$)")
    ax1.set_xlabel(r"Normalized $p$-adic exponent $j / r$")
    ax1.set_ylabel(r"Fraction $\mu_j(3, r) / (3^{2r} - 1)$")
    ax1.set_title(r"(a) Exact Palindromic SNF Profiles for $P(3^{2r})$ ($r=1\dots 4$)")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=8.0)
    ax1.grid(alpha=0.25)

    # Panel (b): Exact p-rank fraction ((p+1)/2)^r / (p^{2r}-1) decay as r grows
    rs = np.arange(1, 7)
    for p, col, mk in [(3, "#dc2626", "o"), (5, "#2563eb", "s"), (7, "#0f766e", "D"), (11, "#7c3aed", "^")]:
        fracs = [((p * (p + 1) // 2) ** int(r) - 1) / float(p ** (2 * int(r)) - 1) for r in rs]
        ax2.plot(rs, fracs, marker=mk, color=col, linewidth=1.8, markersize=5.5,
                 label=fr"$p={p}$ (ratio $(p+1)/(2p) = {(p+1)/(2*p):.3f}$)")
    ax2.set_yscale("log")
    ax2.set_xticks(rs)
    ax2.set_xlabel(r"Prime-power exponent $r$ ($q = p^r$)")
    ax2.set_ylabel(r"$p$-rank fraction $\mathrm{rank}_{\mathbb{F}_p}(H_{\mathrm{nz}}) / (q^2 - 1)$")
    ax2.set_title(r"(b) Exponential $p$-Rank Decay $((p(p+1)/2)^r - 1) / (p^{2r} - 1)$")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=7.6)
    ax2.grid(alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_snf_palindromic_profiles.pdf"))
    plt.close(fig)


def fig2_gram_intermediate_collapse():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel (a): P(81) (q=9=3^2): H_nz has 3-adic powers {1, 3, 9} whereas G_nz has ONLY {1, 9, 81}!
    exps_H = [0, 1, 2]
    vals_H = [35, 18, 27]
    bars1 = ax1.bar(exps_H, vals_H, width=0.52, color=["#0f766e", "#f59e0b", "#1d4ed8"], edgecolor="#1e293b")
    for b, v in zip(bars1, vals_H):
        ax1.text(b.get_x() + b.get_width() / 2, v + 1.0, str(v), ha="center", va="bottom", fontsize=9.0, fontweight="bold")
    ax1.set_xticks(exps_H)
    ax1.set_xticklabels([r"$3^0 = 1$", r"$3^1 = 3$", r"$3^2 = 9$"])
    ax1.set_ylim(0, 44)
    ax1.set_xlabel(r"Invariant factor $3^j$ of $H_{\mathrm{nz}}(P(81))$")
    ax1.set_ylabel("Multiplicity (sum $= 80$)")
    ax1.set_title(r"(a) $H_{\mathrm{nz}}(P(81))$: Intermediate Power $3^1$ Active ($\mu_1 = 18$)")
    ax1.grid(axis="y", alpha=0.25)

    # Panel (b): G_nz = H_nz^T H_nz and G_sq on P(81): ZERO copies of 3^1 and 3^3!
    exps_G = np.arange(5)
    vals_Gnz = [9, 0, 70, 0, 1]
    vals_Gsq = [4, 0, 35, 0, 1]
    w = 0.36
    b_nz = ax2.bar(exps_G - w / 2, vals_Gnz, width=w, color="#1d4ed8", edgecolor="#1e3a8a", label=r"$G_{\mathrm{nz}} = H_{\mathrm{nz}}^T H_{\mathrm{nz}}$ (dim $80$)")
    b_sq = ax2.bar(exps_G + w / 2, vals_Gsq, width=w, color="#7c3aed", edgecolor="#4c1d95", label=r"$G_{\mathrm{sq}} = H_{\mathrm{sq}}^T H_{\mathrm{sq}}$ (dim $40$)")
    for idx in [1, 3]:
        ax2.text(idx, 3.0, "0", ha="center", va="bottom", fontsize=10.0, fontweight="bold", color="#dc2626")
    ax2.annotate(r"Zero intermediate" + "\n" + r"powers $3^1, 3^3$!", xy=(1, 4.5), xytext=(1.55, 48),
                 arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.3), fontsize=8.5, color="#dc2626", fontweight="bold")
    ax2.set_xticks(exps_G)
    ax2.set_xticklabels([r"$3^0=1$", r"$3^1=3$", r"$3^2=9$", r"$3^3=27$", r"$3^4=81$"])
    ax2.set_ylim(0, 80)
    ax2.set_xlabel(r"Invariant factor $3^j$ of Gram matrices on $P(81)$")
    ax2.set_ylabel("Multiplicity")
    ax2.set_title(r"(b) Gram Matrices on $P(81)$: Complete Intermediate Collapse")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=8.0)
    ax2.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_gram_intermediate_collapse.pdf"))
    plt.close(fig)


def fig3_r2_r3_closed_forms():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9), dpi=300)

    # Panel (a): r = 2 exact multiplicity fractions across odd primes p = 3, 5, 7, 11, 13
    ps = [3, 5, 7, 11, 13]
    x = np.arange(len(ps))
    m0 = [(p * (p + 1) // 2) ** 2 - 1 for p in ps]
    m1 = [2 * (p * (p - 1) // 2) ** 2 for p in ps]
    m2 = [(p * (p + 1) // 2) ** 2 - p * p for p in ps]
    tot = [float(p ** 4 - 1) for p in ps]
    f0 = [a / t for a, t in zip(m0, tot)]
    f1 = [a / t for a, t in zip(m1, tot)]
    f2 = [a / t for a, t in zip(m2, tot)]
    ax1.bar(x, f0, color="#0f766e", alpha=0.9, label=r"$\mu_0 = A^2 - 1 \to 1/4$")
    ax1.bar(x, f1, bottom=f0, color="#f59e0b", alpha=0.9, label=r"$\mu_1 = 2 B^2 \to 1/2$")
    ax1.bar(x, f2, bottom=np.array(f0) + np.array(f1), color="#1d4ed8", alpha=0.9, label=r"$\mu_2 = A^2 - p^2 \to 1/4$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([fr"$p={p}$" for p in ps])
    ax1.set_ylim(0, 1.06)
    ax1.set_ylabel(r"Fraction of $p^4 - 1$")
    ax1.set_title(r"(a) Exact $r = 2$ Decomposition ($q = p^2$, Asymptotic $1:2:1$)")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=7.6)
    ax1.grid(axis="y", alpha=0.25)

    # Panel (b): r = 3 exact multiplicity fractions across odd primes p = 3, 5, 7, 11, 13
    t0 = [(p * (p + 1) // 2) ** 3 - 1 for p in ps]
    t1 = [3 * (p * (p + 1) // 2) * (p * (p - 1) // 2) ** 2 for p in ps]
    t2 = t1[:]
    t3 = [(p * (p + 1) // 2) ** 3 - p ** 3 for p in ps]
    tot3 = [float(p ** 6 - 1) for p in ps]
    g0 = [a / t for a, t in zip(t0, tot3)]
    g1 = [a / t for a, t in zip(t1, tot3)]
    g2 = [a / t for a, t in zip(t2, tot3)]
    g3 = [a / t for a, t in zip(t3, tot3)]
    ax2.bar(x, g0, color="#0f766e", alpha=0.9, label=r"$\mu_0 = A^3 - 1 \to 1/8$")
    ax2.bar(x, g1, bottom=g0, color="#f59e0b", alpha=0.9, label=r"$\mu_1 = 3 A B^2 \to 3/8$")
    ax2.bar(x, g2, bottom=np.array(g0) + np.array(g1), color="#fb923c", alpha=0.9, label=r"$\mu_2 = 3 A B^2 \to 3/8$")
    ax2.bar(x, g3, bottom=np.array(g0) + np.array(g1) + np.array(g2), color="#1d4ed8", alpha=0.9, label=r"$\mu_3 = A^3 - p^3 \to 1/8$")
    ax2.set_xticks(x)
    ax2.set_xticklabels([fr"$p={p}$" for p in ps])
    ax2.set_ylim(0, 1.06)
    ax2.set_ylabel(r"Fraction of $p^6 - 1$")
    ax2.set_title(r"(b) Exact $r = 3$ Palindromic Decomposition ($q = p^3$, $1:3:3:1$)")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=7.4)
    ax2.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_r2_r3_closed_forms.pdf"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_snf_palindromic_profiles()
    fig2_gram_intermediate_collapse()
    fig3_r2_r3_closed_forms()
    print("F71_FIGURES_GENERATED=3")
