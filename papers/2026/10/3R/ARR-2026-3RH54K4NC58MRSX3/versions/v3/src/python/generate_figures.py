"""
Generate publication-grade vector PDF (and PNG preview) figures for
ARR-2026-3RH54K4NC58MRSX3 v3 (RLE Two-Parameter Torus, Simplex 25/34, and 108D Clarke Stationarity).
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT.joinpath("paper", "figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "legend.fontsize": 7.8,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.2), gridspec_kw={"wspace": 0.30})

    # Panel A: Full 2-parameter RLE torus relaxation rate upper bound 1 - (1 + H_2D(u,v))/4 on {(u,v): v^2 <= u}
    u_grid = np.linspace(0.0, 1.0, 420)
    v_grid = np.linspace(-1.0, 1.0, 420)
    U, V = np.meshgrid(u_grid, v_grid)
    s0 = (1.0 + 4.0 * U - 8.0 * U * U) / 3.0
    s2d = (1.0 + 2.0 * V - 2.0 * V * V) / 3.0
    k2d = (1.0 - 2.0 * U + 6.0 * V - 8.0 * U * V + 2.0 * V * V) / 3.0
    H2d = np.maximum.reduce([s0, -2.0 * s0, s2d, -2.0 * s2d, -k2d])
    gamma_ub = 1.0 - (1.0 + H2d) / 4.0
    mask = V * V > U
    gamma_masked = np.ma.masked_where(mask, gamma_ub)

    im = ax1.contourf(U, V, gamma_masked, levels=np.linspace(0.45, 0.73, 29), cmap="viridis", extend="min")
    cbar = fig.colorbar(im, ax=ax1, pad=0.02, shrink=0.95)
    cbar.set_label("Relaxation rate upper bound $\\gamma_{\\mathrm{UB}}(u,v)$", fontsize=8.5)

    # Boundary v = +/- sqrt(u)
    ax1.plot(u_grid, np.sqrt(u_grid), "k-", lw=1.1)
    ax1.plot(u_grid, -np.sqrt(u_grid), "k-", lw=1.1)
    # 1D RLE slice v = 1 - 2u for u in [1/4, 1]
    u_sl = np.linspace(0.25, 1.0, 200)
    ax1.plot(u_sl, 1.0 - 2.0 * u_sl, "--", color="#FDE047", lw=1.7, label="1D RLE slice $v = 1 - 2u$")

    # Highlight 4-corner concavity rectangle [16/25, 7/10] x [-2/5, -1/5]
    rect = patches.Rectangle((0.64, -0.40), 0.06, 0.20, linewidth=1.4, edgecolor="#FF6B6B", facecolor="none", zorder=5,
                             label="Concavity box $[\\frac{16}{25},\\frac{7}{10}]\\times[-\\frac{2}{5},-\\frac{1}{5}]$")
    ax1.add_patch(rect)
    ax1.plot([0.70], [-0.40], "*", color="#FF3B30", ms=11, mec="white", mew=0.6, zorder=6,
             label="Unique global opt. $(\\frac{7}{10}, -\\frac{2}{5})$, $\\gamma=\\frac{73}{100}$")

    ax1.set_xlim(0.0, 1.02)
    ax1.set_ylim(-1.02, 1.02)
    ax1.set_xlabel("$u = \\sin^2\\theta_x$")
    ax1.set_ylabel("$v = \\sin\\theta_x\\cos(\\theta_t + \\pi/3)$")
    ax1.set_title("(a) Full 2-Parameter RLE Torus $\\mathbb{T}^2$ Global Optimum")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.2)

    # Panel B: Simplex reweighting curve gamma(p0) on T^2 x Delta_3
    p0 = np.linspace(0.05, 0.45, 500)
    lam_rest = (27.0 / 25.0) * (1.0 - p0) / 3.0
    gam_p0 = 1.0 - np.maximum(p0, lam_rest)

    ax2.plot(p0, gam_p0, color="#0B4F6C", lw=2.2, label="RLE optimal rate $\\gamma(p_0) = 1 - \\max(p_0, \\frac{9}{25}(1-p_0))$")
    ax2.axhline(0.75, color="#7C3AED", ls="--", lw=1.2, label="Universal MUB-4 ceiling $3/4 = 0.7500$")
    ax2.axhline(2.0 / 3.0, color="#C0392B", ls=":", lw=1.3, label="Product-vector ceiling $2/3 \\approx 0.6667$")

    # Mark uniform p0 = 1/4 and optimal p0 = 9/34
    ax2.plot([0.25], [0.73], "s", color="#D97706", ms=7.2, zorder=5, label="Uniform $p_0 = 1/4$: $\\gamma = 73/100 = 0.7300$")
    ax2.plot([9.0 / 34.0], [25.0 / 34.0], "*", color="#10B981", ms=12, mec="#064E3B", mew=0.6, zorder=6,
             label="Optimal $p_0^* = 9/34$: $\\gamma^* = 25/34 \\approx 0.7353$")

    ax2.annotate("Simplex optimum\n$p_0^* = 9/34$, $\\gamma^* = 25/34$\n($+9/1700$ over $73/100$)",
                 xy=(9.0 / 34.0, 25.0 / 34.0), xytext=(0.295, 0.715),
                 arrowprops=dict(arrowstyle="->", color="#065F46", lw=1.0), fontsize=7.6, color="#065F46", fontweight="bold")
    ax2.annotate("Uniform $73/100$", xy=(0.25, 0.73), xytext=(0.12, 0.728),
                 arrowprops=dict(arrowstyle="->", color="#B45309", lw=0.9), fontsize=7.6, color="#B45309")

    ax2.set_xlim(0.08, 0.43)
    ax2.set_ylim(0.64, 0.765)
    ax2.set_xlabel("Canonical-basis probability weight $p_0$ ($p_1=p_2=p_3=(1-p_0)/3$)")
    ax2.set_ylabel("Hilbert\u2013Schmidt relaxation rate $\\gamma$")
    ax2.set_title("(b) Simplex Reweighting Hierarchy: $\\frac{2}{3} < \\frac{73}{100} < \\frac{25}{34} < \\frac{3}{4}$")
    ax2.grid(True, alpha=0.28)
    ax2.legend(loc="lower center", frameon=True, framealpha=0.94, fontsize=7.1)

    fig.savefig(FIG_DIR.joinpath("fig1_torus_and_simplex.pdf"))
    fig.savefig(FIG_DIR.joinpath("fig1_torus_and_simplex.png"), dpi=220)
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1), gridspec_kw={"wspace": 0.30})

    # Panel A: Complete Gram eigenvalue spectrum along the 1D RLE slice u in [1/4, 1]
    u = np.linspace(0.25, 1.0, 500)
    s = (1.0 + 4.0 * u - 8.0 * u * u) / 3.0
    k = 8.0 * u * u - 10.0 * u + 3.0

    ax1.plot(u, np.ones_like(u), ":", color="#6B7280", lw=1.3, label="$1^{(5)}$ (canonical $B_0$)")
    ax1.plot(u, 1.0 + s, "-", color="#2563EB", lw=1.6, label="$(1+s)^{(6)}$")
    ax1.plot(u, 1.0 - 2.0 * s, "-", color="#DC2626", lw=1.9, label="$(1-2s)^{(3)}$ (active $u \\geq \\frac{7}{10}$)")
    ax1.plot(u, 1.0 - k, "-", color="#059669", lw=1.9, label="$(1-k)^{(4)}$ (active $u \\leq \\frac{7}{10}$)")
    ax1.plot(u, 1.0 + 2.0 * k, "--", color="#9333EA", lw=1.4, label="$(1+2k)^{(2)}$")

    ax1.plot([0.70], [27.0 / 25.0], "o", color="#111111", ms=6.8, zorder=6)
    ax1.annotate("7-fold minimax crossing\n$u=\\frac{7}{10}$, $\\lambda_{\\max}=\\frac{27}{25}=1.08$",
                 xy=(0.70, 1.08), xytext=(0.45, 1.55),
                 arrowprops=dict(arrowstyle="->", color="#111111", lw=0.9), fontsize=7.6, fontweight="bold")

    ax1.set_xlim(0.25, 1.0)
    ax1.set_ylim(0.0, 3.1)
    ax1.set_xlabel("RLE slice parameter $u = \\sin^2\\theta_x$")
    ax1.set_ylabel("Gram eigenvalue $\\lambda(G(u))$")
    ax1.set_title("(a) Complete Exact Gram Spectrum on 1D RLE Slice")
    ax1.grid(True, alpha=0.28)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.3)

    # Panel B: Zoomed strict reversal between geometric distance D^2(u) and relaxation rate gamma(u)
    uz = np.linspace(0.688, 0.706, 400)
    sz = (1.0 + 4.0 * uz - 8.0 * uz * uz) / 3.0
    kz = 8.0 * uz * uz - 10.0 * uz + 3.0
    gz = 1.0 - (1.0 + np.maximum.reduce([np.zeros_like(uz), sz, -2.0 * sz, 2.0 * kz, -kz])) / 4.0
    dz = -(448.0 * uz**4 - 1024.0 * uz**3 + 888.0 * uz**2 - 352.0 * uz + 25.0) / 30.0

    ax2_r = ax2.twinx()
    l1 = ax2.plot(uz, gz, color="#0B4F6C", lw=2.0, label="Relaxation rate $\\gamma(u)$ (left)")
    l2 = ax2_r.plot(uz, dz, "--", color="#B7410E", lw=2.0, label="Mean chordal distance $\\overline{D^2}(u)$ (right)")

    u_alt = 139.0 / 200.0
    u_opt = 0.70
    g_alt = 14571.0 / 20000.0
    d_alt = 748718513.0 / 750000000.0
    d_opt = 6239.0 / 6250.0
    ax2.axvline(u_alt, color="#7F8C8D", ls=":", lw=1.0)
    ax2.axvline(u_opt, color="#0B4F6C", ls=":", lw=1.0)
    ax2.plot([u_alt, u_opt], [g_alt, 0.73], "o", color="#0B4F6C", ms=5.5, zorder=5)
    ax2_r.plot([u_alt, u_opt], [d_alt, d_opt], "s", color="#B7410E", ms=5.5, zorder=5)

    ax2.text(u_alt - 0.0004, 0.7297, "$u=\\frac{139}{200}$\n(larger $\\overline{D^2}$)", ha="right", fontsize=7.5, color="#B7410E", fontweight="bold")
    ax2.text(u_opt + 0.0004, 0.7296, "$u=\\frac{7}{10}$\n(faster $\\gamma$)", ha="left", fontsize=7.5, color="#0B4F6C", fontweight="bold")

    ax2.set_xlim(0.688, 0.706)
    ax2.set_ylim(0.7245, 0.7310)
    ax2_r.set_ylim(0.99812, 0.99836)
    ax2.set_xlabel("RLE slice parameter $u$")
    ax2.set_ylabel("Relaxation rate $\\gamma(u)$", color="#0B4F6C")
    ax2_r.set_ylabel("Mean squared chordal distance $\\overline{D^2}(u)$", color="#B7410E")
    ax2.set_title("(b) Exact Strict Reversal: Distance vs. Relaxation Rate")
    ax2.grid(True, alpha=0.25)
    lines = l1 + l2
    labels = [l.get_label() for l in lines]
    ax2.legend(lines, labels, loc="lower left", frameon=True, framealpha=0.94, fontsize=7.3)

    fig.savefig(FIG_DIR.joinpath("fig2_spectrum_and_reversal.pdf"))
    fig.savefig(FIG_DIR.joinpath("fig2_spectrum_and_reversal.png"), dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("RLE_V3_FIGURES_OK")
