"""Generate 300-DPI publication figures for Non-Abelian Gauge-Covariant Brouwer Theory."""

import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG_DIR = pathlib.Path(__file__).resolve().parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def nu2(d):
    v = 0
    while d > 0 and d % 2 == 0:
        d //= 2
        v += 1
    return v


def rho(d):
    v = nu2(d)
    return 8 * (v // 4) + (1 << (v % 4))


def make_fig1():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # Panel A: Bott Periodicity thresholds for d = 1..32
    ds = np.arange(1, 33)
    nc = [2 * nu2(int(d)) + 4 for d in ds]
    nr = [rho(int(d)) + 2 for d in ds]

    ax1.plot(ds, nc, "o-", color="#1b4965", lw=1.8, ms=5.5, label=r"Complex $U(d)$: $n_{\max}^{U(d)} = 2\nu_2(d)+4$")
    ax1.plot(ds, nr, "s--", color="#c1121f", lw=1.5, ms=5.0, label=r"Real $O(d)$: $n_{\max}^{O(d)} = \rho(d)+2$")

    # Highlight Period-8 resonances at d = 8, 24
    for d_res in [8, 24]:
        ax1.scatter([d_res], [2 * nu2(d_res) + 4], s=150, facecolors="none", edgecolors="#d97706", lw=2.2, zorder=6)
    ax1.annotate("Octonionic resonance\n($d=8, 24$: $SO(d)=U(d)=10$)", xy=(24, 10.25), xytext=(17.4, 12.85),
                 fontsize=8.2, color="#92400e", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#fffbeb", ec="#d97706", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#d97706", lw=1.2))
    ax1.annotate(r"$SU(2)=6 > SU(3)=4$" + "\n(non-monotonic!)", xy=(3, 4), xytext=(4.2, 1.45),
                 fontsize=8.3, color="#1b4965", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#f0f9ff", ec="#1b4965", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#1b4965", lw=1.2))

    ax1.set_xlabel("Gauge group rank $d$", fontsize=10.5)
    ax1.set_ylabel(r"Max complete graph $n_{\max}$ attaining Welch ceiling", fontsize=10)
    ax1.set_title("(a) Clifford–Radon–Hurwitz Bott Periodicity ($r=2$)", fontsize=11, fontweight="bold")
    ax1.set_xlim(0.3, 32.8)
    ax1.set_ylim(0.8, 15.6)
    ax1.set_xticks([1, 2, 3, 4, 8, 12, 16, 20, 24, 28, 32])
    ax1.grid(alpha=0.25, ls=":")
    ax1.legend(loc="upper left", frameon=True, fontsize=8.5)

    # Panel B: Complete 6-tier hierarchy & gauge-rank non-monotonicity on K_5 (k = 3)
    groups = [r"$L, Q$", r"$\mathbb{Z}_2$", r"$U(1)$", r"$SU(2)$", r"$U(3)$", r"$SU(4)$"]
    welch_exc = 2 * np.sqrt(6) - 4  # 0.898979
    z2_exc = 16.561553 - 16.0
    u1_exc = 16.746733 - 16.0
    u3_exc = 16.848231 - 16.0
    vals = [0.0, z2_exc, u1_exc, welch_exc, u3_exc, welch_exc]
    colors = ["#6c757d", "#8ecae6", "#219ebc", "#007f5f", "#d62828", "#007f5f"]
    bars = ax2.bar(groups, vals, color=colors, width=0.58, edgecolor="#222222", lw=0.8)
    ax2.axhline(welch_exc, color="#007f5f", ls="--", lw=1.2, label=r"Welch ceiling $2\sqrt{6}-4 \approx 0.8990$")
    for idx_b, (bar, v) in enumerate(zip(bars, vals)):
        y_off = 0.025 if idx_b != 4 else -0.075
        txt_col = "#111111" if idx_b != 4 else "#ffffff"
        ax2.text(bar.get_x() + bar.get_width() / 2, v + y_off, f"{v:.4f}",
                 ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=txt_col)
    ax2.annotate(r"Odd-rank dip ($-0.0507$)", xy=(4, u3_exc + 0.01), xytext=(2.45, 1.03),
                 fontsize=8.3, color="#9b2226", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.22", fc="#fff1f2", ec="#d62828", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#d62828", lw=1.2))
    ax2.set_ylabel(r"Normalized Brouwer excess $\frac{1}{d}S_{3d}(L_U(K_5)) - 16$", fontsize=9.8)
    ax2.set_title(r"(b) 6-Tier Hierarchy & Non-Monotonicity on $K_5$ ($k=3$)", fontsize=11, fontweight="bold")
    ax2.set_ylim(0.0, 1.18)
    ax2.grid(axis="y", alpha=0.25, ls=":")
    ax2.legend(loc="lower right", frameon=True, fontsize=8.3)

    fig.tight_layout()
    out = FIG_DIR / "fig1_bott_periodicity_hierarchy.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def make_fig2():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })
    fig, ax = plt.subplots(figsize=(7.6, 4.4))

    c_star = 3.0 / (2.0 ** (7.0 / 3.0))  # 0.5952753944

    # Real Kerdock MUB family: q = 4^s, M = 2*2^s, n = 2*2^(3s), exact excess = (3/2)*2^(2s)*(2^s - 1)^2
    s_vals = np.arange(2, 11)
    n_kerd = 2.0 * (2.0 ** (3 * s_vals))
    exc_kerd = 1.5 * (2.0 ** (2 * s_vals)) * ((2.0 ** s_vals - 1.0) ** 2)
    rat_kerd = exc_kerd / (n_kerd ** (4.0 / 3.0))

    # Theorem 1 exact edge-count ceiling evaluated on K_n at optimal k = n - r
    n_grid = np.geomspace(16, 1e9, 200)
    rat_ub = []
    for n in n_grid:
        m = n * (n - 1.0) / 2.0
        k = n - (2.0 ** (-2.0 / 3.0)) * (n ** (2.0 / 3.0))
        ub = 0.75 * (k ** (2.0 / 3.0)) * (m ** (1.0 / 3.0)) - 0.5 * k - (k * k) / (2.0 * n)
        rat_ub.append(ub / (n ** (4.0 / 3.0)))

    # Affine plane AG(2,q) Steiner ETFs (ratio -> 1/2)
    qs = np.array([2, 3, 4, 5, 7, 8, 11, 16, 25, 64, 128, 512, 1024], dtype=float)
    n_ag = qs * qs * (qs + 2.0)
    r_ag = qs * (qs + 1.0)
    k_ag = n_ag - r_ag
    exc_ag = np.sqrt(r_ag * k_ag * (n_ag - 1.0)) - r_ag * (r_ag - 1.0) / 2.0 - k_ag
    rat_ag = exc_ag / (n_ag ** (4.0 / 3.0))

    ax.axhline(c_star, color="#111111", ls="--", lw=1.4,
               label=r"Universal $U(d)$ constant $3/2^{7/3} \approx 0.59528$")
    ax.plot(n_grid, rat_ub, "-", color="#1b4965", lw=2.0,
            label=r"Theorem 1 upper bound $\frac{3}{4}k^{2/3}m^{1/3} - \frac{k}{2} - \frac{k^2}{2n}$")
    ax.plot(n_kerd, rat_kerd, "o-", color="#007f5f", lw=1.8, ms=6.0,
            label=r"Real $\mathbb{Z}_2$ Kerdock MUBs ($q=4^s$, $M=2\cdot 2^s$)")
    ax.plot(n_ag, rat_ag, "s:", color="#9b2226", lw=1.4, ms=4.8,
            label=r"Affine-plane $AG(2,q)$ Steiner ETFs ($\to 1/2$)")

    ax.annotate(r"$K_{128}$ cert ($\Delta=216$)", xy=(128, rat_kerd[0]), xytext=(400, 0.25),
                fontsize=8.8, color="#007f5f", fontweight="bold",
                arrowprops=dict(arrowstyle="->", color="#007f5f", lw=1.2))

    ax.set_xscale("log")
    ax.set_xlabel("Number of vertices $n$ (log scale)", fontsize=10.5)
    ax.set_ylabel(r"Normalized Brouwer excess $\Delta / n^{4/3}$", fontsize=10.5)
    ax.set_title(r"Universal $d$-Independent $n^{4/3}$ Envelope and Real Kerdock MUB Sharpness", fontsize=11, fontweight="bold")
    ax.set_ylim(0.08, 0.64)
    ax.grid(alpha=0.25, ls=":")
    ax.legend(loc="lower right", frameon=True, fontsize=8.6)

    fig.tight_layout()
    out = FIG_DIR / "fig2_universal_k43_and_mub_sharpness.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


if __name__ == "__main__":
    make_fig1()
    make_fig2()
