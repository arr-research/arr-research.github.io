#!/usr/bin/env python3
"""Generate 3 publication-grade vector PDF figures for Frontier F118."""

import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from verify_f118_lex_tensor_strong import (
    adj_complete, adj_cycle, adj_empty, adj_path, adj_paw, adj_star,
    lex_slot, tensor_slot, L_of, Q_of, snf_diag, det_bareiss,
)

FIG_DIR = pathlib.Path(__file__).resolve().parents[2].joinpath("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "pdf.fonttype": 42,
})


def make_fig1():
    """(a) Exact block-collapse & unit/zero modes across G[E_m], G[K_m], G[S_m] on C_5; (b) Double-cover extension ratio."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): C_5 (n=5), m = 3, 4, 5, 6
    ms = [3, 4, 5, 6]
    n = 5
    N_tot = [m * n for m in ms]
    u_AK = [(m - 1) * n for m in ms]       # A(C_5[K_m]): (m-1)n unit pivots
    z_AS = [(m - 2) * n for m in ms]       # A(C_5[S_m]): (m-2)n zero modes (+ n unit pivots!)
    dec_L = [(m - 2) * n for m in ms]      # L(C_5[E_m]) & L(C_5[K_m]): (m-2)n decoupled X-modes

    ax1.plot(ms, N_tot, "k--o", lw=1.6, ms=5, label=r"Total order $N = 5m$")
    ax1.plot(ms, u_AK, "-s", color="#1b9e77", lw=2.0, ms=6, label=r"$A(C_5[K_m])$: $(m-1)n$ unit pivots")
    ax1.plot(ms, dec_L, "-^", color="#2b5c8f", lw=2.0, ms=6, label=r"$L(C_5[\overline{K}_m]), L(C_5[K_m])$: $(m-2)n$ decoupled")
    ax1.plot(ms, z_AS, ":d", color="#d95f02", lw=2.0, ms=6, label=r"$A(C_5[S_m])$: $(m-2)n$ exact nullity")
    ax1.set_xticks(ms)
    ax1.set_xlabel(r"Composition factor order $m$")
    ax1.set_ylabel("Exact mode count")
    ax1.set_title(r"(a) Exact Mode Collapse in $C_5[H_m]$ (Thms. 2.1--3.1)")
    ax1.legend(loc="upper left", frameon=True)
    ax1.grid(alpha=0.25, linestyle="--")

    # Panel (b): Bipartite double cover G x K_2: tau(G x K_2) vs tau(G)*det(Q(G)) (factor-2 law!)
    names = [r"$C_3$", r"Paw", r"$C_5$", r"$K_4$", r"$C_7$"]
    glist = [adj_complete(3), adj_paw(), adj_cycle(5), adj_complete(4), adj_cycle(7)]
    tau_prod, tau_dbl = [], []
    for G in glist:
        dL = snf_diag(L_of(G))
        dLT = snf_diag(L_of(tensor_slot(G, adj_complete(2))))
        tG = 1
        for v in dL:
            if v > 0:
                tG *= v
        tD = 1
        for v in dLT:
            if v > 0:
                tD *= v
        dQ = abs(det_bareiss(Q_of(G)))
        tau_prod.append(tG * dQ)
        tau_dbl.append(tD)

    x = np.arange(len(names))
    w = 0.34
    ax2.bar(x - w / 2, tau_prod, w, color="#2b5c8f", label=r"Naive product $\tau(G)\det Q(G)$")
    ax2.bar(x + w / 2, tau_dbl, w, color="#d95f02", label=r"Exact $\tau(G \times K_2) = \frac{1}{2}\tau(G)\det Q(G)$")
    ax2.set_yscale("log")
    ax2.set_xticks(x)
    ax2.set_xticklabels(names)
    ax2.set_ylabel("Spanning-tree / critical-group order (log)")
    ax2.set_title(r"(b) Factor-$2$ Extension Law on Non-Bipartite $G \times K_2$ (Cor. 4.2)")
    ax2.legend(loc="upper left", frameon=True)
    ax2.grid(axis="y", alpha=0.25, linestyle="--")

    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_kronecker_and_double_cover.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2():
    """Exact gcd-free Turan L(K_a[E_m]) vs Q(K_a[E_m]) invariant-factor spectra (Theorem 5.1)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8))

    # Panel (a): Full sorted nonzero SNF profile of L(K_4[E_4]) vs Q(K_4[E_4]) (N=16)
    a, m = 4, 4
    AT = lex_slot(adj_complete(a), adj_empty(m))
    dL = [v for v in snf_diag(L_of(AT)) if v > 0]
    dQ = [v for v in snf_diag(Q_of(AT)) if v > 0]

    ax1.step(range(1, len(dL) + 1), dL, where="mid", color="#2b5c8f", lw=2.2, marker="o", ms=5,
             label=r"$L(K_4[\overline{K}_4])$ (top: $a(a-1)m^2=192$)")
    ax1.step(range(1, len(dQ) + 1), dQ, where="mid", color="#d95f02", lw=2.2, ls="--", marker="s", ms=4.5,
             label=r"$Q(K_4[\overline{K}_4])$ (top: $2(a-2)(a-1)m^2=192$)")
    ax1.set_yscale("log")
    ax1.set_xlabel("Nonzero invariant-factor index $j$")
    ax1.set_ylabel("Invariant factor $s_j$ (log scale)")
    ax1.set_title(r"(a) Exact Tur\'an SNF Profiles on $K_4[\overline{K}_4]$ ($N=16$)")
    ax1.legend(loc="upper left", frameon=True)
    ax1.grid(alpha=0.25, linestyle="--")

    # Panel (b): Largest nonzero invariant factor across a=3..7, m=3 for L vs Q
    a_vals = [3, 4, 5, 6, 7]
    m0 = 3
    top_L = [a0 * (a0 - 1) * (m0 ** 2) for a0 in a_vals]
    top_Q = [2 * (a0 - 2) * (a0 - 1) * (m0 ** 2) for a0 in a_vals]
    mid_L = [(a0 - 1) * (m0 ** 2) for a0 in a_vals]

    ax2.plot(a_vals, top_L, "-o", color="#2b5c8f", lw=2.0, ms=6, label=r"$\max s_j(L) = a(a-1)m^2$")
    ax2.plot(a_vals, top_Q, "--s", color="#d95f02", lw=2.0, ms=6, label=r"$\max s_j(Q) = 2(a-2)(a-1)m^2$")
    ax2.plot(a_vals, mid_L, ":^", color="#1b9e77", lw=1.8, ms=5.5, label=r"Shared pivot $(a-1)m^2$")
    ax2.set_xticks(a_vals)
    ax2.set_xlabel(r"Number of parts $a$ (fixed part size $m = 3$)")
    ax2.set_ylabel("Exact invariant factor")
    ax2.set_title(r"(b) Tur\'an Top-Factor Crossover at $a=4$ (Thm. 5.1)")
    ax2.legend(loc="upper left", frameon=True)
    ax2.grid(alpha=0.25, linestyle="--")

    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_turan_closed_forms.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3():
    """Exact rank and non-unit torsion growth across Tensor Products G x K_m (Theorem 4.1)."""
    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    ms = [2, 3, 4, 5]
    for label, G, col, mk in [
        (r"$L(P_4 \times K_m)$ (bipartite base)", adj_path(4), "#1b9e77", "o"),
        (r"$L(C_5 \times K_m)$ (odd cycle base)", adj_cycle(5), "#2b5c8f", "s"),
        (r"$L(K_4 \times K_m)$ (clique base)", adj_complete(4), "#d95f02", "^"),
        (r"$L(\mathrm{Paw} \times K_m)$ (non-regular base)", adj_paw(), "#7570b3", "d"),
    ]:
        nonunit_counts = []
        for m in ms:
            d = snf_diag(L_of(tensor_slot(G, adj_complete(m))))
            nonunit_counts.append(sum(1 for v in d if v > 1))
        ax.plot(ms, nonunit_counts, f"-{mk}", color=col, lw=2.0, ms=6.5, label=label)

    ax.set_xticks(ms)
    ax.set_xlabel(r"Clique factor order $m$ in $L(G \times K_m)$")
    ax.set_ylabel(r"Number of non-unit invariant factors ($s_j > 1$)")
    ax.set_title(r"Non-Unit Critical-Group Rank Growth in Tensor Products $G \times K_m$ (Thm. 4.1)")
    ax.legend(loc="upper left", frameon=True)
    ax.grid(alpha=0.25, linestyle="--")

    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_tensor_torsion_growth.pdf"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("F118_FIGURES_GENERATED=True")
