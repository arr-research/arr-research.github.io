"""
Generate publication-grade vector figures for Cycle 11 (ARR-2026-509WYBT8PJ953AWW v1).
Executed on OVH Limburgo (/srv/work/lenovo-dell/hilo1-cycle11/repo).
Uses TrueType font embedding (pdf.fonttype = 42), Unicode typography, zero label overlap.
"""
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
})

OUT = pathlib.Path(__file__).resolve().parent


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35), dpi=300)

    # --- Panel (a): Generic threshold C(r+1,2)+1 vs Exponential Bezout Cap 2^r ---
    rs = np.arange(1, 7)
    d_gen = rs * (rs + 1) // 2 + 1
    d_bez = 2 ** rs

    ax1.fill_between(rs, 1, d_gen, color="#d5f5e3", alpha=0.75, label=r"Generic $\kappa > 0$ zone ($d \leq \binom{r+1}{2}+1$)")
    ax1.fill_between(rs, d_gen, d_bez, color="#fcf3cf", alpha=0.85, label=r"Algebraic-variety wedge ($M(Q_r)$ survives)")
    ax1.fill_between(rs, d_bez, 76, color="#fadbd8", alpha=0.55, label=r"Unconditional $\kappa = 0$ zone ($d > 2^r$, all $r$)")

    ax1.plot(rs, d_gen, "o-", color="#1e8449", lw=2.0, ms=6, label=r"$d_{\mathrm{gen}}(r) = \binom{r+1}{2} + 1$")
    ax1.plot(rs, d_bez, "s-", color="#b7950b", lw=2.2, ms=6, label=r"Unconditional Bézout cap $2^r$ (sat. by $M(Q_r)$)")

    # Plot notable zero-curvature & positive-curvature landmarks
    ax1.scatter([2, 3, 4, 4], [5, 9, 24, 48], color="#c0392b", marker="X", s=65, zorder=5,
                label=r"Certified $\kappa = 0$ ($C_5$, $Q_3$+ctr, $D_4$, $F_4$)")
    ax1.annotate(r"$C_5$ ($d=5$)", xy=(2, 5), xytext=(1.02, 6.8), fontsize=8.0, color="#922b21",
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.8))
    ax1.annotate(r"$Q_3$+ctr ($d=9$)", xy=(3, 9), xytext=(1.55, 13.8), fontsize=8.0, color="#922b21",
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.8))
    ax1.annotate(r"$D_4$ ($d=24$)", xy=(4, 24), xytext=(2.20, 26.5), fontsize=8.0, color="#922b21",
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.8))
    ax1.annotate(r"$F_4$ ($d=48$)", xy=(4, 48), xytext=(2.20, 48.0), fontsize=8.0, color="#922b21",
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.8))
    ax1.annotate(r"$Q_4$ ($d=16$)", xy=(4, 16), xytext=(4.65, 11.2), fontsize=8.0, color="#7d6608",
                 arrowprops=dict(arrowstyle="->", color="#7d6608", lw=0.8))

    ax1.set_yscale("log")
    ax1.set_xlim(0.8, 6.2)
    ax1.set_ylim(1.5, 76)
    ax1.set_xticks(rs)
    ax1.set_xlabel("Affine embedding dimension $r$")
    ax1.set_ylabel("Number of points $d = |V|$ (log scale)")
    ax1.set_title("(a) Generic Threshold vs. All-$r$ Bézout Cap $2^r$")
    ax1.grid(True, which="both", ls=":", alpha=0.45)
    ax1.legend(loc="lower right", framealpha=0.93, fontsize=7.2)

    # --- Panel (b): Isosceles triangle (1, 1, c) exact curvature & phase transition ---
    cs = np.linspace(0.05, 1.995, 600)
    cos_t = 1.0 - 0.5 * cs ** 2
    k_obtuse = 1.0 + cos_t                     # = 2 - c^2 / 2
    k_acute = (1.0 + cos_t ** 2) / (1.0 + cos_t)
    k_apex = np.minimum(k_obtuse, k_acute)

    # Also compute base-vertex curvature for triangle (1, 1, c)
    k_base = []
    for c in cs:
        # At base vertex: adjacent sides u = 1, v = c, opposite w = 1 -> cos_b = c / 2
        cb = 0.5 * c
        s2 = 1.0 - cb ** 2
        B = 1.0 + c ** 2 - 2.0 * c * (cb ** 3)
        C = (c ** 2) * (1.0 - cb ** 4)
        disc = max(0.0, B ** 2 - 4.0 * s2 * C)
        k_base.append((B - np.sqrt(disc)) / (2.0 * s2))
    k_base = np.array(k_base)
    k_global = np.minimum(k_apex, k_base)

    ax2.plot(cs, k_apex, "--", color="#2874a6", lw=1.6, label=r"Apex block $\kappa_{\mathrm{apex}}(1,1,c)$")
    ax2.plot(cs, k_base, ":", color="#7d3c98", lw=1.7, label=r"Base block $\kappa_{\mathrm{base}}(1,1,c)$")
    ax2.plot(cs, k_global, "-", color="#1b2631", lw=2.3, label=r"Global $\kappa_{\mathrm{BE}}^{\mathrm{cb}} = \kappa_{\mathrm{BE}}^{\mathrm{sa}}$")

    ax2.axvline(np.sqrt(2.0), color="#d35400", ls="-.", lw=1.1, alpha=0.75)
    ax2.text(np.sqrt(2.0) + 0.03, 1.07, r"Right angle $c=\sqrt{2}$", fontsize=8.0, color="#a04000")

    # Key rational markers
    pts_x = [1.0, np.sqrt(2.0), 1.8]
    pts_y = [5.0 / 6.0, 1.0, 19.0 / 50.0]
    ax2.scatter(pts_x, pts_y, color="#c0392b", s=45, zorder=6)
    ax2.annotate(r"Equilateral $(1, \frac{5}{6})$", xy=(1.0, 5/6), xytext=(0.18, 0.72), fontsize=8.0,
                 arrowprops=dict(arrowstyle="->", lw=0.8))
    ax2.annotate(r"Right $(\sqrt{2}, 1)$", xy=(np.sqrt(2.0), 1.0), xytext=(0.86, 1.09), fontsize=8.0,
                 arrowprops=dict(arrowstyle="->", lw=0.8))
    ax2.annotate(r"Obtuse $(1.8, \frac{19}{50})$", xy=(1.8, 0.38), xytext=(1.12, 0.28), fontsize=8.0,
                 arrowprops=dict(arrowstyle="->", lw=0.8))

    ax2.set_xlim(0.0, 2.02)
    ax2.set_ylim(-0.04, 1.24)
    ax2.set_xlabel("Base length $c$ of isosceles triangle $(1, 1, c)$")
    ax2.set_ylabel(r"Exact curvature $\kappa_{\mathrm{BE}}^{\mathrm{cb}}$")
    ax2.set_title(r"(b) Exact Triangle Law & $\theta = \pi/2$ Phase Transition")
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", framealpha=0.92, fontsize=7.5)

    fig.tight_layout(pad=1.3)
    fig.savefig(OUT / "fig1_hadamard_bezout_phase.pdf")
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35), dpi=300)

    # --- Panel (a): Exact curvature-to-gap ratios kappa / lambda_1 across families ---
    dims = np.arange(2, 11)
    ax1.plot(dims, np.ones_like(dims, dtype=float), "s-", color="#1e8449", lw=2.2, ms=6,
             label=r"Hypercubes $Q_r$: $\kappa/\lambda_1 = 1$ (Kubo–Ando exact)")
    ax1.plot(dims, 0.5 + 1.0 / dims, "o-", color="#2874a6", lw=2.2, ms=6,
             label=r"Regular simplices $K_d$: $\kappa/\lambda_1 = \frac{1}{2} + \frac{1}{d}$ (Kubo–Ando exact)")
    ax1.plot(dims, 2.0 / dims, "^-", color="#d35400", lw=2.2, ms=6.5,
             label=r"Cross-polytopes $\beta_r$: $\kappa/\lambda_1 = \frac{2}{r}$ (Kubo–Ando exact)")
    ax1.axhline(0.0, color="#c0392b", ls="--", lw=1.8,
                label=r"Root systems $A_r\,(r\geq 2),\,D_4,\,F_4$ & $C_n\,(n\geq 5)$: $\kappa/\lambda_1 = 0$")

    ax1.annotate(r"$\beta_3$ octahedron ($\frac{2}{3}$)", xy=(3, 2/3), xytext=(2.1, 0.43), fontsize=8.0, color="#a04000",
                 arrowprops=dict(arrowstyle="->", color="#a04000", lw=0.8))
    ax1.annotate(r"$\beta_4$ 16-cell ($\frac{1}{2}$)", xy=(4, 0.5), xytext=(4.8, 0.48), fontsize=8.0, color="#a04000",
                 arrowprops=dict(arrowstyle="->", color="#a04000", lw=0.8))

    ax1.set_xlim(1.7, 10.3)
    ax1.set_ylim(-0.08, 1.44)
    ax1.set_xticks(dims)
    ax1.set_xlabel("Dimension parameter $r$ (or simplex order $d$)")
    ax1.set_ylabel(r"Curvature-to-gap ratio $\kappa_{\mathrm{CM},\Lambda}^{\mathrm{cb}} / \lambda_1$")
    ax1.set_title("(a) Universal Kubo–Ando Curvature-to-Gap Scaling")
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper right", framealpha=0.93, fontsize=7.2)

    # --- Panel (b): Skew unit rhombus exact Kubo-Ando curvature vs angle theta ---
    thetas_deg = np.linspace(8.0, 90.0, 400)
    thetas = np.deg2rad(thetas_deg)
    k_rhom = []
    for th in thetas:
        c = np.cos(th)
        s2 = np.sin(th) ** 2
        # G_M = [[1, c], [c, 1]], G_B = (1/s2) [[1, -c], [-c, 1]]
        # G_B o G_B = (1/s2^2) [[1, c^2], [c^2, 1]]
        # Worst corner D_sig = I_2 (acute) or diag(1, -1) (obtuse) -> max eig of G_M (G_B o G_B)
        # Eigenvalues on (1, 1) and (1, -1):
        #   lam_+ = (1 + |c|)(1 + c^2) / s2^2
        #   lam_- = (1 - |c|)(1 - c^2) / s2^2
        lam_max = (1.0 + abs(c)) * (1.0 + c ** 2) / (s2 ** 2)
        k_rhom.append(1.0 / lam_max)
    k_rhom = np.array(k_rhom)

    ax2.plot(thetas_deg, k_rhom, "-", color="#1f618d", lw=2.4,
             label=r"Exact Kubo–Ando law $\kappa_{\mathrm{CM},\Lambda}^{\mathrm{cb}}(\theta) = \frac{\sin^4\theta}{(1+\cos\theta)(1+\cos^2\theta)}$")

    # Highlight exact zero-float certified landmarks: 90 deg (square = 1) and 60 deg (rhombus = 3/10)
    th_marks = [90.0, 60.0]
    k_marks = [1.0, 0.3]
    ax2.scatter(th_marks, k_marks, color="#c0392b", s=55, zorder=6,
                label="Zero-float Kubo–Ando SOS certified")
    ax2.annotate(r"Square $Q_2$ ($90^\circ, \kappa = 1$)", xy=(90.0, 1.0), xytext=(53.0, 0.92), fontsize=8.2,
                 arrowprops=dict(arrowstyle="->", lw=0.8))
    ax2.annotate(r"$60^\circ$ rhombus ($\kappa = \frac{3}{10}$, $\mathrm{CMLSI}\geq \frac{3}{5}$)",
                 xy=(60.0, 0.30), xytext=(15.0, 0.44), fontsize=8.2,
                 arrowprops=dict(arrowstyle="->", lw=0.8))
    ax2.annotate(r"Collinear collapse $\theta \to 0^\circ$", xy=(12.0, 0.002), xytext=(22.0, 0.14), fontsize=8.0,
                 color="#7b241c", arrowprops=dict(arrowstyle="->", color="#7b241c", lw=0.8))

    ax2.set_xlim(5.0, 94.0)
    ax2.set_ylim(-0.04, 1.12)
    ax2.set_xlabel(r"Unit rhombus acute angle $\theta$ (degrees)")
    ax2.set_ylabel(r"Exact curvature $\kappa_{\mathrm{CM},\Lambda}^{\mathrm{cb}} = \kappa_{\mathrm{BE}}^{\mathrm{cb}}$")
    ax2.set_title("(b) Exact Non-Product Skew Rhombus Kubo–Ando Law")
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", framealpha=0.93, fontsize=7.6)

    fig.tight_layout(pad=1.3)
    fig.savefig(OUT / "fig2_polytope_kubo_ando_laws.pdf")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("FIGURES_OK: fig1_hadamard_bezout_phase.pdf, fig2_polytope_kubo_ando_laws.pdf")
