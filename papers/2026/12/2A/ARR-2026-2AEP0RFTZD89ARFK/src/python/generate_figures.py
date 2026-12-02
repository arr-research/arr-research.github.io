"""
Generate 3 crisp publication-quality vector PDF figures for Frontier F93 (ARR-2026-2AEP0RFTZD89ARFK):
  1. fig1_gjoin_crown_and_blowup.pdf
  2. fig2_multipartite_singularity_and_snf.pdf
  3. fig3_regular_inertia_and_rank1_snf.pdf
"""

import math
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1(out_dir: pathlib.Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.2), constrained_layout=True)

    # Panel (a): Exact 7x7 Block-Crowned Matrix Q^T D(P_3[K_2, P_3, E_2]) Q
    # Base P_3: [[0,1,2],[1,0,1],[2,1,0]]
    # H_0 = K_2: B=[[0,1],[1,0]] -> r=[1], M2=[[-2]]
    # H_1 = P_3: A=[[0,1,0],[1,0,1],[0,1,0]] -> B=[[0,1,2],[1,0,1],[2,1,0]]
    #   r=[1,2], M2[1,1]=0-1-1=-2, M2[1,2]=1-1-2=-2, M2[2,2]=0-2-2=-4
    # H_2 = E_2: B=[[0,2],[2,0]] -> r=[2], M2=[[-4]]
    C = np.array([
        [0, 1, 2,  1,  0,  0,  0],
        [1, 0, 1,  0,  1,  2,  0],
        [2, 1, 0,  0,  0,  0,  2],
        [1, 0, 0, -2,  0,  0,  0],
        [0, 1, 0,  0, -2, -2,  0],
        [0, 2, 0,  0, -2, -4,  0],
        [0, 0, 2,  0,  0,  0, -4],
    ], dtype=float)
    im = ax1.imshow(C, cmap="RdBu_r", vmin=-4.5, vmax=4.5, origin="upper")
    ax1.axhline(2.5, color="#1a1a1a", lw=1.8, ls="--")
    ax1.axvline(2.5, color="#1a1a1a", lw=1.8, ls="--")
    # Subblock separators inside M_2(H_u)
    for pos in [3.5, 5.5]:
        ax1.plot([2.5, 6.5], [pos, pos], color="#555555", lw=0.9, ls=":")
        ax1.plot([pos, pos], [2.5, 6.5], color="#555555", lw=0.9, ls=":")
    ax1.set_title("(a) Block-Crowned Congruence $Q^T D(P_3[K_2, P_3, \\overline{K}_2]) Q$")
    ax1.set_xticks(range(7))
    ax1.set_yticks(range(7))
    ax1.set_xticklabels(["$u_0$", "$u_1$", "$u_2$", "$K_2$", "$P_3^{(1)}$", "$P_3^{(2)}$", "$\\overline{K}_2$"])
    ax1.set_yticklabels(["$u_0$", "$u_1$", "$u_2$", "$K_2$", "$P_3^{(1)}$", "$P_3^{(2)}$", "$\\overline{K}_2$"])
    for i in range(7):
        for j in range(7):
            v = int(C[i, j])
            col = "white" if abs(v) >= 3 else "#1a1a1a"
            ax1.text(j, i, str(v), ha="center", va="center", fontsize=8.5, color=col, fontweight="bold")
    cbar = fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.03)
    cbar.set_label("Matrix entry", fontsize=8.5)

    # Panel (b): Compression ratio of core dimension vs N for cluster size m = 2..12 (n = 8 base vertices)
    ms = np.arange(2, 13)
    n = 8
    N = n * ms
    r_clique = n / N
    r_is_gen = (2 * n) / N
    r_is_bip = (n + 2) / N
    r_km = (n + 1) / N

    ax2.plot(ms, r_clique, "o-", color="#1f4e79", lw=1.8, ms=4.8, label="Pure Clique Blow-Up $G[K_m]$ ($n/N$)")
    ax2.plot(ms, r_km, "s-", color="#2e7d5b", lw=1.8, ms=4.8, label="Complete Multipartite $K_{m,\\dots,m}$ ($(n+1)/N$)")
    ax2.plot(ms, r_is_bip, "^-", color="#6b4c9a", lw=1.8, ms=4.8, label="Bipartite IS Blow-Up $G[\\overline{K}_m]$ ($(n+2)/N$)")
    ax2.plot(ms, r_is_gen, "D--", color="#b84a27", lw=1.6, ms=4.5, label="General IS Blow-Up $G[\\overline{K}_m]$ ($2n/N$)")
    ax2.set_title("(b) Core Compression Ratio vs. Cluster Size $m$ ($n = 8$)")
    ax2.set_xlabel("Uniform cluster size $m$ (total order $N = 8m$)")
    ax2.set_ylabel("Reduced core fraction (core dim / $N$)")
    ax2.set_xticks(ms)
    ax2.set_ylim(0, 1.05)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92)

    fig.savefig(out_dir.joinpath("fig1_gjoin_crown_and_blowup.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig2(out_dir: pathlib.Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.2), constrained_layout=True)

    # Panel (a): Exact log10(|det*(D)|) for Type I Cocktail Party CP(s) and Type II Diophantine families
    ts = np.arange(2, 8)
    # Type I: CP(s) = K_{2,...,2} (s parts, N=2s, n=s, nullity=s-1): |det*| = s * 2^{s+1}
    cp_log = [math.log10(int(s) * (2 ** (int(s) + 1))) for s in ts]
    # Type IIa: K_{1^{1+3t}, 3^t} for t=1..6 (mapped to x=t+1=2..7):
    # N = 1 + 6t, n = 1 + 4t (odd!), r = t, extra_twos = t, ds = [1^t] -> snf_A = [2^2] (for t>=2), [2] (t=1)
    # Wait: compute exact prod_snf and ||w||^2!
    # L = 1 -> norm2 = (1+3t)*1 + 3t*1 = 1 + 6t = N!
    # extra_twos = t; n = 1+4t (odd) -> snf_A = [2] for t=1, [2,2] for t>=2 (since g_1=...=g_{t-2}=1!)
    # Total 2s in SNF = t + (1 if t==1 else 2) = t + 2 (for t>=2), so prod_snf = 2^{t+2} (t>=2), 2^2 (t=1)
    t2_vals = np.arange(1, 7)
    t2_3_log = []
    t2_4_log = []
    for t in t2_vals:
        t = int(t)
        # K_{1^{1+3t}, 3^t}:
        norm2_3 = 1 + 6 * t
        prod_3 = 2 ** (t + (1 if t == 1 else 2))
        t2_3_log.append(math.log10(norm2_3 * prod_3))
        # K_{1^{1+2t}, 4^t}: q=1+2t, r=t, n=1+3t, extra_twos=2t, ds=[2^t], L=2 -> norm2 = (1+2t)*4 + 4t*1 = 4 + 12t
        # If t==1: n=4 even, snf_A=[1] -> prod = 2^{2} = 4, norm2=16 -> |det*|=64
        # If t==2: n=7 odd, snf_A=[2,2] -> prod = 2^{4+2}=64, norm2=28 -> |det*|=1792
        # If t==3: n=10 even, hs=[2,2,2,2], snf_A=[1,4,4] -> prod = 2^6 * 16 = 1024, norm2=40 -> |det*|=40960
        # General for d=2:
        norm2_4 = 4 + 12 * t
        if (1 + 3 * t) % 2 == 1:
            # n odd: snf_A = [2, 2] + [4]*(t-2) -> prod_A = 4 * 4^{t-2} = 2^{2t-2} (for t>=2)
            prod_A = 2 if t == 1 else (2 ** (2 * t - 2))
        else:
            # n even: hs = [2]*(t+1), snf_A = [1] + [4]*(t-1) -> prod_A = 4^{t-1} = 2^{2t-2}
            prod_A = 1 if t == 1 else (2 ** (2 * t - 2))
        prod_4 = (2 ** (2 * t)) * prod_A
        t2_4_log.append(math.log10(norm2_4 * prod_4))

    ax1.plot(ts, cp_log, "o-", color="#1f4e79", lw=1.9, ms=5.2, label="Type I: Cocktail Party $CP(s)$ ($\\nu = s-1$)")
    ax1.plot(t2_vals, t2_3_log, "s-", color="#b84a27", lw=1.9, ms=5.2, label="Type II: $K_{1^{1+3t}, 3^t}$ ($\\nu = 1$)")
    ax1.plot(t2_vals, t2_4_log, "^-", color="#2e7d5b", lw=1.9, ms=5.2, label="Type II: $K_{1^{1+2t}, 4^t}$ ($\\nu = 1$)")
    ax1.set_title("(a) Singular Complete Multipartite Pseudodeterminants")
    ax1.set_xlabel("Family parameter ($s$ for Type I; $t$ for Type II)")
    ax1.set_ylabel("$\\log_{10} |\\det^*(D)|$")
    ax1.set_xticks(range(1, 8))
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Torsion profile (unit count 2*floor(n/2) vs 2-count vs >2 invariant factors) across 5 benchmarks
    labels = ["$K_{4,6,8}$\n($n=3$)", "$K_{2,2,4,6}$\n($n=4,\\nu=1$)", "$K_{2,4,6,8}$\n($n=4$)",
              "$K_{5,8,11,14}$\n($n=4$)", "$K_{6,10,14,18}$\n($n=4$)"]
    c1 = np.array([2, 4, 4, 4, 4])
    c2 = np.array([14, 6, 12, 31, 40])
    cgt = np.array([2, 3, 4, 3, 4])
    x = np.arange(len(labels))
    w = 0.56
    ax2.bar(x, c1, w, color="#1f4e79", label="Units $1$ ($2\\lfloor n/2 \\rfloor$)")
    ax2.bar(x, c2, w, bottom=c1, color="#5b9bd5", label="Dyadic $2$")
    ax2.bar(x, cgt, w, bottom=c1 + c2, color="#b84a27", label="Higher torsion $> 2$")
    for i in range(len(labels)):
        tot = c1[i] + c2[i] + cgt[i]
        ax2.text(x[i], tot + 1.0, f"rk={tot}", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax2.set_title("(b) Integral SNF Decomposition of $D(K_{m_1,\\dots,m_n})$")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=8.0)
    ax2.set_ylabel("Invariant factor multiplicity")
    ax2.set_ylim(0, 56)
    ax2.grid(True, axis="y", ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    fig.savefig(out_dir.joinpath("fig2_multipartite_singularity_and_snf.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig3(out_dir: pathlib.Path):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.2), constrained_layout=True)

    # Panel (a): Graham-Pollak inertia breakdown under regular blow-ups of P_4 and C_5!
    # Eigenvalues of D(P_4): approx [5.162, -0.5858, -1.162, -3.414] -> shift c(m)=(2m-2-k)/m
    # For P_4[K_m]: shift = (m-1)/m -> crosses +0.5858 at m=3 ((m-1)/m = 2/3 > 0.5858)!
    # For P_4[E_m]: shift = 2(m-1)/m -> crosses +0.5858 at m=2 (shift=1.0), crosses +1.162 at m=3 (shift=4/3 > 1.162)!
    # For C_5[K_m]: D(C_5) eigvals = [6, (-1+sqrt(5))/2=0.618? No: D(C_5) has row 0,1,2,2,1:
    #   eigs: 6, 2cos(2pi/5)+4cos(4pi/5)=-2.618 (mult 2), 2cos(4pi/5)+4cos(2pi/5)=-0.382 (mult 2)!
    #   Shift (m-1)/m crosses +0.382 at m=2 (shift=0.5 > 0.382) -> n_+ jumps from 1 to 3!!
    ms = np.arange(1, 9)
    DG_P4 = np.array([[0,1,2,3],[1,0,1,2],[2,1,0,1],[3,2,1,0]], dtype=float)
    DG_C5 = np.array([[0,1,2,2,1],[1,0,1,2,2],[2,1,0,1,2],[2,2,1,0,1],[1,2,2,1,0]], dtype=float)
    DG_P6 = np.array([[abs(i-j) for j in range(6)] for i in range(6)], dtype=float)

    def npos_blowup(DG, m, is_clique):
        shift = (m - 1) / m if is_clique else 2 * (m - 1) / m
        eigs = np.linalg.eigvalsh(DG + shift * np.eye(len(DG)))
        return int(np.sum(eigs > 1e-9))

    p4_k = [npos_blowup(DG_P4, int(m), True) for m in ms]
    p4_e = [npos_blowup(DG_P4, int(m), False) for m in ms]
    c5_k = [npos_blowup(DG_C5, int(m), True) for m in ms]
    p6_e = [npos_blowup(DG_P6, int(m), False) for m in ms]

    ax1.step(ms, p4_k, where="mid", color="#1f4e79", lw=2.0, marker="o", ms=4.5, label="$P_4[K_m]$ (shift $(m-1)/m$)")
    ax1.step(ms, p4_e, where="mid", color="#b84a27", lw=2.0, marker="s", ms=4.5, label="$P_4[\\overline{K}_m]$ (shift $2(m-1)/m$)")
    ax1.step(ms, c5_k, where="mid", color="#2e7d5b", lw=2.0, marker="^", ms=4.5, label="$C_5[K_m]$ ($n_+: 1 \\to 3$ at $m=2$)")
    ax1.step(ms, p6_e, where="mid", color="#6b4c9a", lw=1.8, ls="--", marker="D", ms=4.2, label="$P_6[\\overline{K}_m]$")
    ax1.axhline(1, color="#666666", lw=1.0, ls=":")
    ax1.set_title("(a) Breakdown of $n_+ = 1$ Under Regular Blow-Ups")
    ax1.set_xlabel("Cluster size $m$")
    ax1.set_ylabel("Positive inertia $n_+(D(G[H]))$")
    ax1.set_xticks(ms)
    ax1.set_yticks(range(1, 6))
    ax1.set_ylim(0.7, 5.3)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Rank-1 Diagonal Perturbation SNF split: log10(h_1...h_{r-1}) vs log10(s_r) across 6 benchmark matrices
    bench_labels = [
        "$K_{4,6,8}$\n(odd)", "$K_{5,8,11,14}$\n(even)", "$K_{6,10,14,18}$\n(even)",
        "$M_1$\n($t=2$)", "$M_2$\n($t=6$)", "$M_{\\mathrm{sing}}$\n($\\det=0$)"
    ]
    # Exact values:
    # K_{4,6,8}: A=2*[[0,1,1,1],[1,2,0,0],[1,0,4,0],[1,0,0,6]] -> core [4, 140] -> mid=4, top=140
    # K_{5,8,11,14}: core [6, 12, 1380] -> mid=72, top=1380
    # K_{6,10,14,18}: core [4, 8, 8, 2320] -> mid=256, top=2320
    # M1 = diag(4, 8, 12, 16) + 2*J_4: hs = diag_snf([2,4,8,12,16]) = [2, 4, 8, 48] -> mid=2*4*8=64,
    #   det = 4*8*12*16 * (1 + 2*(1/4+1/8+1/12+1/16)) = 6144 * (1 + 25/24) = 12544 -> top = 12544/64 = 196
    # M2 = diag(6, 12, 18, 24) + 6*J_4: hs = [6, 6, 12, 72] -> mid=6*6*12=432,
    #   det = 6*12*18*24*(1 + 6*(1/6+1/12+1/18+1/24)) = 31104*(1 + 25/12) = 95904 -> top = 95904/432 = 222
    # M_sing = diag(6, 12, 12) - 3*J_3: hs = [3, 6, 12, 12] -> mid=3*6=18, top=0 (plot 0)
    mid_vals = [math.log10(4), math.log10(72), math.log10(256), math.log10(64), math.log10(432), math.log10(18)]
    top_vals = [math.log10(140), math.log10(1380), math.log10(2320), math.log10(196), math.log10(222), 0.0]
    x = np.arange(len(bench_labels))
    w = 0.36
    ax2.bar(x - w / 2, mid_vals, w, color="#1f4e79", label="$\\log_{10}(\\prod_{i=1}^{r-1} h_i)$ (prefix torsion)")
    ax2.bar(x + w / 2, top_vals, w, color="#b84a27", label="$\\log_{10}(s_r)$ (top factor; $0$ if $\\det=0$)")
    ax2.text(5 + w / 2, 0.12, "$s_r = 0$\n(nullity $1$)", ha="center", va="bottom", fontsize=7.5, color="#b84a27", fontweight="bold")
    ax2.set_title("(b) Rank-1 Diagonal Perturbation SNF Factorization")
    ax2.set_xticks(x)
    ax2.set_xticklabels(bench_labels, fontsize=7.8)
    ax2.set_ylabel("$\\log_{10}$ invariant-factor magnitude")
    ax2.set_ylim(0, 4.0)
    ax2.grid(True, axis="y", ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    fig.savefig(out_dir.joinpath("fig3_regular_inertia_and_rank1_snf.pdf"), bbox_inches="tight")
    plt.close(fig)


def main():
    out_dir = pathlib.Path(__file__).resolve().parents[2].joinpath("figures")
    out_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(out_dir)
    make_fig2(out_dir)
    make_fig3(out_dir)
    print("F93_FIGURES_OK:", sorted(p.name for p in out_dir.glob("*.pdf")))


if __name__ == "__main__":
    main()
