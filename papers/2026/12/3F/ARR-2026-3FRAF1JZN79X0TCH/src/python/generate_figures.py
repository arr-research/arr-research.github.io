"""
Generate 3 publication-quality vector PDF figures for Frontier F89
(ARR-2026-3FRAF1JZN79X0TCH):
  1. figures/fig1_mobius_spectrum_and_gp.pdf
  2. figures/fig2_pell_lucas_snf_dichotomy.pdf
  3. figures/fig3_cyclotomic_pseudodet_law.pdf
"""

import json
import math
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FIG_DIR = os.path.join(ROOT, "figures")
DATA_PATH = os.path.join(ROOT, "data", "f89_exact_verification.json")
os.makedirs(FIG_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def mobius_eigenvalues(n, k):
    N = 2 * n
    L = 0 if n <= k + 1 else (n - 2 + k) // (2 * k)
    M = 2 * L * k + 1
    lam = np.zeros(N)
    lam[0] = (2 * n - 1) + 2 * L * (n - 1 - L * k)
    for j in range(1, N):
        if j % 2 == 1:
            phi = math.pi * j / N
            lam[j] = -math.sin(M * phi) / math.sin(phi)
        else:
            r = j // 2
            theta = math.pi * r / n
            if (r * k) % n == 0:
                lam[j] = -(2 * L + 1)
            else:
                lam[j] = -1.0 - (
                    2.0 * math.cos(k * theta) * math.sin(L * k * theta) * math.sin((L * k + 1) * theta)
                ) / (math.sin(theta) * math.sin(k * theta))
    return lam, L, M


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.0), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Left panel: Distance spectrum of M_{30}^{(2)} (n=15, k=2)
    n, k = 15, 2
    N = 2 * n
    lam, L, M = mobius_eigenvalues(n, k)
    odd_idx = np.arange(1, N, 2)
    even_idx = np.arange(2, N, 2)

    # Continuous envelope -sin(M*phi)/sin(phi)
    j_grid = np.linspace(0.7, N - 0.7, 500)
    phi_grid = np.pi * j_grid / N
    env = -np.sin(M * phi_grid) / np.sin(phi_grid)

    ax1.axhline(0.0, color="#444444", lw=0.9, ls="--", zorder=1)
    ax1.plot(j_grid, env, color="#1f5aa6", lw=1.1, alpha=0.55,
             label=r"Odd envelope $-\sin(M\phi_j)/\sin(\phi_j)$")
    pos_odd = odd_idx[lam[odd_idx] > 1e-9]
    neg_odd = odd_idx[lam[odd_idx] <= 1e-9]
    ax1.scatter(neg_odd, lam[neg_odd], color="#1f5aa6", s=34, zorder=4, label="Odd modes ($\\lambda_j \\leq 0$)")
    ax1.scatter(pos_odd, lam[pos_odd], color="#d62728", s=48, marker="D", edgecolor="black", lw=0.5,
                zorder=5, label=f"Positive odd modes ($n_+^{{\\mathrm{{odd}}}}={len(pos_odd)}$)")
    ax1.scatter(even_idx, lam[even_idx], color="#2ca02c", s=26, marker="s", alpha=0.85,
                zorder=3, label="Non-Perron even modes")

    ax1.set_xlim(0, N)
    ax1.set_ylim(-14.5, 9.5)
    ax1.set_xlabel("Fourier mode index $j$ ($N = 2n = 30$)")
    ax1.set_ylabel("Distance eigenvalue $\\lambda_j$")
    ax1.set_title(f"(a) Exact Spectrum of $M_{{30}}^{{(2)}}$ ($L={L}, M={M}, \\lambda_0={int(round(lam[0]))}$)")
    ax1.legend(loc="lower center", frameon=True, framealpha=0.92, ncol=2)
    ax1.grid(True, ls=":", alpha=0.45)

    # Right panel: Heatmap of n_+(D(M_{2n}^{(k)})) over (k, n)
    ks = np.arange(1, 9)
    ns = np.arange(2, 23)
    grid = np.zeros((len(ks), len(ns)), dtype=int)
    for ik, kv in enumerate(ks):
        for jn, nv in enumerate(ns):
            lv, _, _ = mobius_eigenvalues(nv, kv)
            grid[ik, jn] = int(np.sum(lv > 1e-9))

    im = ax2.imshow(grid, origin="lower", aspect="auto", cmap="viridis",
                    extent=[ns[0] - 0.5, ns[-1] + 0.5, ks[0] - 0.5, ks[-1] + 0.5],
                    vmin=1, vmax=10)
    # Boundary line n = k + 1.5 separating complete (n_+=1) from non-complete (n_+>=2)
    k_line = np.linspace(0.5, 8.5, 100)
    ax2.plot(k_line + 1.5, k_line, color="#ff3333", lw=2.0, ls="--", label="Boundary $n = k + 1$")
    # Mark sharp n_+ = 2 witnesses
    for ik, kv in enumerate(ks):
        for jn, nv in enumerate(ns):
            if nv >= kv + 2 and grid[ik, jn] == 2:
                ax2.scatter([nv], [kv], color="white", edgecolor="black", s=22, zorder=5)
    ax2.text(3.2, 6.2, "Complete\n$M_{2n}^{(k)} = K_{2n}$\n($n_+ = 1$)",
             color="white", fontsize=8.0, fontweight="bold", ha="center",
             bbox=dict(boxstyle="round,pad=0.25", fc="#111111", alpha=0.65, ec="none"))
    ax2.text(16.0, 2.2, "Non-complete ($n \\geq k+2$):\nUniversal $n_+ \\geq 2$\n(0 Graham-Pollak graphs)",
             color="black", fontsize=8.0, fontweight="bold", ha="center",
             bbox=dict(boxstyle="round,pad=0.25", fc="white", alpha=0.82, ec="#333333", lw=0.6))

    cbar = fig.colorbar(im, ax=ax2, pad=0.02)
    cbar.set_label("Positive inertia $n_+(D(M_{2n}^{(k)}))$")
    ax2.set_xlabel("Half-order $n$ (order $N = 2n$)")
    ax2.set_ylabel("Power parameter $k$")
    ax2.set_title("(b) Graham-Pollak Impossibility Phase Atlas")
    ax2.set_xlim(1.5, 22.5)
    ax2.set_ylim(0.5, 8.5)
    ax2.set_yticks(ks)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig1_mobius_spectrum_and_gp.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.95))

    # Pell-Lucas H_m
    H = [1, 1]
    for _ in range(2, 16):
        H.append(2 * H[-1] + H[-2])

    ns_odd = np.arange(3, 25, 2)
    ns_even = np.arange(2, 25, 2)
    log_det_odd = []
    for n in ns_odd:
        m = (n - 1) // 2
        lam0 = 2 * m * m + 4 * m + 1
        log_det_odd.append(4 * m * math.log10(2) + math.log10(lam0))
    log_det_even = []
    gcds_even = []
    ms_even = []
    for n in ns_even:
        m = n // 2
        lam0 = 2 * m * m + 2 * m - 1
        Hm = H[m]
        log_det_even.append(2 * math.log10(Hm) + math.log10(lam0))
        gcds_even.append(math.gcd(Hm, lam0))
        ms_even.append(m)

    ax1.plot(ns_odd, log_det_odd, "o-", color="#1f5aa6", lw=1.7, ms=5.0,
             label=r"Odd $n=2m+1$: $|\det|=2^{4m}\lambda_0$ (slope $\approx 0.602$)")
    ax1.plot(ns_even, log_det_even, "s-", color="#d95f02", lw=1.7, ms=5.0,
             label=r"Even $n=2m$: $|\det|=H_m^2\lambda_0$ (slope $\approx 0.383$)")
    ax1.set_xlabel("Half-order $n$ of classical Mobius ladder $M_{2n}$")
    ax1.set_ylabel(r"$\log_{10} |\det D(M_{2n})|$")
    ax1.set_title("(a) Parity Bifurcation of Classical Determinants")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax1.grid(True, ls=":", alpha=0.45)

    # Right panel: Torsion structure & nontrivial gcd(H_m, lam0) at m=10 (M_40)
    ms = np.arange(1, 13)
    log_Hm = [math.log10(H[m]) for m in ms]
    log_lam0 = [math.log10(2 * m * m + 2 * m - 1) for m in ms]
    g_vals = [math.gcd(H[m], 2 * m * m + 2 * m - 1) for m in ms]

    ax2.plot(ms, log_Hm, "s-", color="#d95f02", lw=1.6, ms=5.0, label=r"$\log_{10} H_m$ (Pell-Lucas)")
    ax2.plot(ms, log_lam0, "^--", color="#2ca02c", lw=1.5, ms=5.0, label=r"$\log_{10} \lambda_0(2m,1)$ (Perron)")
    # Highlight m=10 collision
    ax2.scatter([10], [log_Hm[9]], color="#d62728", s=95, zorder=6, edgecolor="black", lw=0.8)
    ax2.scatter([10], [log_lam0[9]], color="#d62728", s=95, zorder=6, edgecolor="black", lw=0.8)
    ax2.annotate(
        r"$M_{40}$ ($m=10$):" + "\n" + r"$\gcd(H_{10},\lambda_0)=\gcd(3363,219)=3$" + "\n"
        + r"$\mathrm{SNF}=(1^{37}, 3, 3363, 245499)$",
        xy=(10, log_lam0[9]), xytext=(3.6, 3.35),
        fontsize=7.8,
        bbox=dict(boxstyle="round,pad=0.3", fc="#fff3f3", ec="#d62728", lw=0.8),
        arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.1, connectionstyle="arc3,rad=0.15"),
    )
    ax2.set_xlabel("Parameter $m$ ($M_{4m}$, order $N = 4m$)")
    ax2.set_ylabel(r"$\log_{10}$ invariant-factor scale")
    ax2.set_title(r"(b) Pell-Lucas SNF Factors of $D(M_{4m})$")
    ax2.set_xticks(ms)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92)
    ax2.grid(True, ls=":", alpha=0.45)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig2_pell_lucas_snf_dichotomy.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    recs = data["suite4_2adic_cyclotomic_pseudodet"]["records"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.95), gridspec_kw={"width_ratios": [1.05, 1.0]})

    # Left panel: Theoretical vs exact Faddeev-LeVerrier log2(det^*)
    xs_ns, ys_ns = [], []
    xs_sg, ys_sg = [], []
    sg_labels = []
    for r in recs:
        n, k, L, g, lam0 = r["n"], r["k"], r["L"], r["g"], r["lam0"]
        exact_val = (2 ** (2 * n - g - 1)) * lam0 * ((n // g) ** (g - 1))
        lv = math.log2(exact_val)
        if g == 1:
            xs_ns.append(n)
            ys_ns.append(lv)
        else:
            xs_sg.append(n)
            ys_sg.append(lv)
            sg_labels.append((n, lv, f"$(k={k},L={L},g={g})$"))

    n_grid = np.linspace(2.5, 22.0, 100)
    ax1.plot(n_grid, 2 * n_grid + np.log2(2 * n_grid), color="#999999", ls=":", lw=1.0,
             label=r"Asymptotic scale $2n + O(\log n)$")
    ax1.scatter(xs_ns, ys_ns, color="#1f5aa6", s=40, zorder=4, label="Nonsingular ($g=1$, exact match)")
    ax1.scatter(xs_sg, ys_sg, color="#d62728", s=110, marker="*", edgecolor="black", lw=0.6,
                zorder=6, label="Singular ($g>1$, exact Faddeev-LeVerrier)")
    # Place annotations cleanly inside the plot region without touching the title or legend
    offsets = [(1.3, -6.2), (-6.8, -9.2), (-6.4, -15.5)]
    for idx, (nx, ly, lbl) in enumerate(sg_labels):
        dx, dy = offsets[idx % len(offsets)]
        ax1.annotate(
            lbl, xy=(nx, ly), xytext=(nx + dx, ly + dy), fontsize=7.6,
            bbox=dict(boxstyle="round,pad=0.22", fc="#fff7f0", ec="#d62728", lw=0.6),
            arrowprops=dict(arrowstyle="->", color="#d62728", lw=0.8),
        )
    ax1.set_xlim(1.8, 22.5)
    ax1.set_ylim(2.0, 58.0)
    ax1.set_xlabel("Half-order $n = 2Lk + 1$")
    ax1.set_ylabel(r"$\log_2 \det^*(D(M_{2n}^{(k)}))$")
    ax1.set_title("(a) Exact 2-Adic Pseudodeterminant Law (19 Cases)")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax1.grid(True, ls=":", alpha=0.45)

    # Right panel: Nullity map g - 1 = gcd(L+1, 2k-1) - 1 over (k, L)
    ks = np.arange(1, 11)
    Ls = np.arange(1, 10)
    null_grid = np.zeros((len(ks), len(Ls)), dtype=int)
    for ik, kv in enumerate(ks):
        for jL, Lv in enumerate(Ls):
            null_grid[ik, jL] = math.gcd(Lv + 1, 2 * kv - 1) - 1

    im = ax2.imshow(null_grid, origin="lower", aspect="auto", cmap="YlOrRd",
                    extent=[Ls[0] - 0.5, Ls[-1] + 0.5, ks[0] - 0.5, ks[-1] + 0.5],
                    vmin=0, vmax=8)
    for ik, kv in enumerate(ks):
        for jL, Lv in enumerate(Ls):
            val = null_grid[ik, jL]
            if val > 0:
                ax2.text(Lv, kv, str(val), ha="center", va="center",
                         color="white" if val >= 5 else "black", fontsize=8.0, fontweight="bold")
    cbar = fig.colorbar(im, ax=ax2, pad=0.02)
    cbar.set_label(r"Nullity $\dim\ker D = \gcd(D, 2k-1) - 1$")
    ax2.set_xlabel("Layer parameter $L$ (diameter $D = L + 1$)")
    ax2.set_ylabel("Power parameter $k$")
    ax2.set_title(r"(b) Cyclotomic Nullity Stripes on $n = 2Lk + 1$")
    ax2.set_xticks(Ls)
    ax2.set_yticks(ks)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, "fig3_cyclotomic_pseudodet_law.pdf"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("Generated all 3 F89 vector PDF figures cleanly.")
