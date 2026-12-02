#!/usr/bin/env python3
"""Generate publication-quality figures for Frontier F70 (ARR-2026-2CJ7TX3JG69BDSTV)."""

import math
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


def build_prime_q2(q):
    sqs = {(x * x) % q for x in range(1, q)}
    d = next(x for x in range(2, q) if x not in sqs)
    def add(x, y): return ((x[0] + y[0]) % q, (x[1] + y[1]) % q)
    def mul(x, y): return ((x[0] * y[0] + d * x[1] * y[1]) % q, (x[0] * y[1] + x[1] * y[0]) % q)
    order = q * q - 1
    elems = [(a, b) for a in range(q) for b in range(q) if (a, b) != (0, 0)]
    def is_gen(g):
        cur = (1, 0)
        for _ in range(1, order):
            cur = mul(cur, g)
            if cur == (1, 0): return False
        return mul(cur, g) == (1, 0)
    g = next(x for x in elems if is_gen(x))
    gpows = [(1, 0)]
    for _ in range(order - 1): gpows.append(mul(gpows[-1], g))
    f1 = {gpows[k * (q - 1)]: (1 if k % 2 == 0 else -1) for k in range(q + 1)}
    h = {x: f1.get(add(x, (1, 0)), 0) for x in gpows}
    H_nz = np.array([[h[gpows[(i - j) % order]] for j in range(order)] for i in range(order)], dtype=int)
    T = np.array([[1 if gpows[(j - i) % order][0] == 0 else 0 for i in range(order)] for j in range(order)], dtype=int)
    return H_nz, T


def fig1_sparse_ternary_inverse():
    H5, T5 = build_prime_q2(5)
    Inv5 = H5.T - T5  # exact 5 * H_nz^{-1} in {-1, 0, +1}^{24x24}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.3), dpi=300)
    cmap = plt.matplotlib.colors.ListedColormap(["#dc2626", "#f8fafc", "#1d4ed8"])
    bounds = [-1.5, -0.5, 0.5, 1.5]
    norm = plt.matplotlib.colors.BoundaryNorm(bounds, cmap.N)

    im1 = ax1.imshow(H5, cmap=cmap, norm=norm, interpolation="nearest")
    ax1.set_title(r"(a) Basis Matrix $H_{\mathrm{nz}}$ on $\mathbb{F}_{25}^{\times}$ ($q=5$ nonzeros/col)")
    ax1.set_xlabel(r"Shift index $j$ ($\gamma = g^j$)")
    ax1.set_ylabel(r"Field element $i$ ($x = g^i$)")
    ax1.set_xticks([0, 6, 12, 18, 23])
    ax1.set_yticks([0, 6, 12, 18, 23])

    im2 = ax2.imshow(Inv5, cmap=cmap, norm=norm, interpolation="nearest")
    ax2.set_title(r"(b) Exact Ternary Inverse $5 H_{\mathrm{nz}}^{-1} = H_{\mathrm{nz}}^T - T$ ($2q-1=9$/row)")
    ax2.set_xlabel(r"Field element $i$ ($x = g^i$)")
    ax2.set_ylabel(r"Shift index $j$ ($\alpha = g^j$)")
    ax2.set_xticks([0, 6, 12, 18, 23])
    ax2.set_yticks([0, 6, 12, 18, 23])

    cbar = fig.colorbar(im2, ax=[ax1, ax2], ticks=[-1, 0, 1], fraction=0.028, pad=0.03)
    cbar.set_label(r"Matrix entry value in $\{-1, 0, +1\}$")
    fig.suptitle(r"Disjoint-Support Sparse Ternary Inversion $(H_{\mathrm{nz}}^T - T)\,H_{\mathrm{nz}} = q I_{q^2-1}$ on $P(25)$", y=0.99, fontsize=11)
    fig.subplots_adjust(left=0.06, right=0.88, bottom=0.13, top=0.86, wspace=0.22)
    fig.savefig(FIG_DIR.joinpath("fig1_sparse_ternary_inverse.pdf"))
    plt.close(fig)


def fig2_gram_spectrum_and_conditioning():
    qs = np.array([3, 5, 7, 9, 11, 13, 17, 19, 23, 25])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel (a): Exact three-eigenvalue multiplicities of G_sq as fraction of m = (q^2-1)/2
    m = (qs * qs - 1) / 2.0
    f_1 = ((qs - 1) / 2.0) / m
    f_q = ((qs * qs - qs - 2) / 2.0) / m
    f_q2 = 1.0 / m

    x = np.arange(len(qs))
    ax1.bar(x, f_q, color="#0f766e", alpha=0.88, label=r"Bulk $\lambda = q$ (mult. $(q^2-q-2)/2$)")
    ax1.bar(x, f_1, bottom=f_q, color="#d97706", alpha=0.90, label=r"Coset $\lambda = 1$ (mult. $(q-1)/2$)")
    ax1.bar(x, f_q2, bottom=f_q + f_1, color="#1d4ed8", alpha=0.92, label=r"Principal $\lambda = q^2$ (mult. $1$)")
    ax1.set_xticks(x)
    ax1.set_xticklabels([str(int(q)) for q in qs])
    ax1.set_xlabel(r"Odd prime power $q$")
    ax1.set_ylabel(r"Fraction of eigenspace dimension $m = (q^2-1)/2$")
    ax1.set_title(r"(a) Exact Three-Eigenvalue Spectrum of $G_{\mathrm{sq}} = q I_m - B + 2 J_m$")
    ax1.set_ylim(0, 1.05)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, fontsize=7.6)
    ax1.grid(axis="y", alpha=0.25)

    # Panel (b): Exact condition numbers vs vertex origin weight w_0
    kappa_full = qs.astype(float)
    kappa_nz_sq = np.sqrt((qs * qs + 1.0) / 2.0)
    kappa_lowdin = np.ones_like(qs, dtype=float)

    ax2.plot(qs, kappa_full, "o-", color="#dc2626", linewidth=2.0, markersize=5.5,
             label=r"Full Paley basis $\kappa_2(H_{\mathrm{sq}}) = q$ ($w_0 = 1$)")
    ax2.plot(qs, kappa_nz_sq, "s--", color="#2563eb", linewidth=1.8, markersize=5.5,
             label=r"Origin-dropped $\kappa_2(H_{\mathrm{sq}}|_{\mathbb{F}_{q^2}^{\times}}) = \sqrt{(q^2+1)/2}$ ($w_0 = 0$)")
    ax2.plot(qs, kappa_lowdin, "D-", color="#0f766e", linewidth=2.0, markersize=5.0,
             label=r"Closed-form Lowdin $Q_{\mathrm{sq}} = H_{\mathrm{sq}} G_{\mathrm{sq}}^{-1/2}$ ($\kappa_2 = 1$)")
    # Highlight rational Lowdin odd-square points q = 9, 25
    ax2.scatter([9, 25], [1.0, 1.0], s=110, facecolors="none", edgecolors="#7c3aed", linewidths=2.0, zorder=6,
                label=r"Purely rational Lowdin ($q = r^2 \in \{9, 25, \dots\}$)")

    ax2.set_xlabel(r"Odd prime power $q$")
    ax2.set_ylabel(r"$\ell_2$-condition number $\kappa_2$")
    ax2.set_title(r"(b) Exact $\ell_2$-Conditioning and Rational Lowdin Tightening")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.5)
    ax2.grid(alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_gram_spectrum_and_conditioning.pdf"))
    plt.close(fig)


def fig3_multiplicative_fourier_spectrum():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel (a): Exact multiplicative Fourier magnitudes |h_hat(psi_k)| for q = 7 (order 48)
    q = 7
    order = q * q - 1
    ks = np.arange(order)
    mags = np.array([q if k == order // 2 else (1.0 if k % (q - 1) == 0 else math.sqrt(q)) for k in ks])
    colors = ["#1d4ed8" if k == order // 2 else ("#d97706" if k % (q - 1) == 0 else "#0f766e") for k in ks]
    ax1.bar(ks, mags, width=0.75, color=colors, alpha=0.9)
    ax1.axhline(math.sqrt(q), color="#0f766e", linestyle=":", linewidth=1.2, label=r"Bulk $|\widehat{h}(\psi)| = \sqrt{7}$ ($40$ chars)")
    ax1.axhline(1.0, color="#d97706", linestyle="--", linewidth=1.1, label=r"$\mathbb{F}_7^{\times}$-trivial $|\widehat{h}(\psi)| = 1$ ($7$ chars)")
    ax1.annotate(r"$\psi = \chi_{\mathbb{F}_{49}}$: $|\widehat{h}| = 7$", xy=(24, 7.0), xytext=(31, 6.2),
                 arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.2), fontsize=8.0, color="#1d4ed8", fontweight="bold")
    ax1.set_xlim(-1, order)
    ax1.set_ylim(0, 8.0)
    ax1.set_xlabel(r"Multiplicative character index $k \in \{0, \dots, 47\}$")
    ax1.set_ylabel(r"Fourier magnitude $|\widehat{h}(\psi_k)|$")
    ax1.set_title(r"(a) Exact Multiplicative Fourier Spectrum on $\mathbb{F}_{49}^{\times}$ ($q=7$)")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.6)
    ax1.grid(axis="y", alpha=0.25)

    # Panel (b): Modular rank drop at char(K) = p for P(9) (p=3) and P(25) (p=5)
    primes = [2, 3, 5, 7, 11]
    rk9 = [8, 5, 8, 8, 8]    # Wait: will fill exact values dynamically!
    # Compute exact modular ranks on P(9) and P(25) via Gaussian elimination mod p
    def mod_rank(mat, p):
        n = len(mat)
        A = [[int(x) % p for x in row] for row in mat]
        r = 0
        for col in range(n):
            piv = next((i for i in range(r, n) if A[i][col] != 0), None)
            if piv is None:
                continue
            A[r], A[piv] = A[piv], A[r]
            inv = pow(A[r][col], p - 2, p)
            A[r] = [(v * inv) % p for v in A[r]]
            for i in range(n):
                if i != r and A[i][col] != 0:
                    f = A[i][col]
                    A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(n)]
            r += 1
        return r

    H3, _ = build_prime_q2(3)
    H5, _ = build_prime_q2(5)
    frac9 = [mod_rank(H3, ell) / 8.0 for ell in primes]
    frac25 = [mod_rank(H5, ell) / 24.0 for ell in primes]

    xp = np.arange(len(primes))
    w = 0.34
    ax2.bar(xp - w / 2, frac9, width=w, color="#2563eb", edgecolor="#1e3a8a", label=r"$P(9)$ ($p=3$, full dim $8$)")
    ax2.bar(xp + w / 2, frac25, width=w, color="#0f766e", edgecolor="#134e4a", label=r"$P(25)$ ($p=5$, full dim $24$)")
    ax2.axhline(1.0, color="#64748b", linestyle="--", linewidth=1.1)
    ax2.set_xticks(xp)
    ax2.set_xticklabels([fr"$\mathbb{{F}}_{{{ell}}}$" for ell in primes])
    ax2.set_ylim(0, 1.15)
    ax2.set_xlabel(r"Base field $\mathbb{F}_{\ell}$")
    ax2.set_ylabel(r"Normalized rank $\mathrm{rank}_{\mathbb{F}_{\ell}}(H_{\mathrm{nz}}) / (q^2 - 1)$")
    ax2.set_title(r"(b) Exact Modular Invertibility Criterion ($\mathrm{char}(\mathbb{K}) \neq p$)")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=8.0)
    ax2.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_multiplicative_fourier_spectrum.pdf"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_sparse_ternary_inverse()
    fig2_gram_spectrum_and_conditioning()
    fig3_multiplicative_fourier_spectrum()
    print("F70_FIGURES_GENERATED=3")
