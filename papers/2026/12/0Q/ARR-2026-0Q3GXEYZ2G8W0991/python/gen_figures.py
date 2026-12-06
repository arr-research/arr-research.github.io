"""
Generate publication-grade vector figures for Cycle 13 (ARR-2026-0Q3GXEYZ2G8W0991 v1).
Executed on OVH Limburgo (/srv/work/lenovo-dell/hilo1-cycle13/repo).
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
    "font.size": 9.2,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.2,
    "legend.fontsize": 7.6,
    "xtick.labelsize": 8.3,
    "ytick.labelsize": 8.3,
})

OUT = pathlib.Path(__file__).resolve().parent


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.45), dpi=300)

    # --- Panel (a): Exact Dihedral I_2(m) Parabolic Directional Curvature Profile ---
    from fractions import Fraction
    colors = {3: "#1f618d", 4: "#2e86c1", 6: "#1e8449", 8: "#d35400", 12: "#7d3c98"}
    markers = {3: "o", 4: "s", 6: "^", 8: "D", 12: "v"}
    for m in [3, 4, 6, 8, 12]:
        ks = np.arange(1, m + 1)
        xs = (ks - 1.0) / (m - 1.0)  # normalized root position in [0, 1]
        ys = 1.0 + 2.0 * (ks - 1.0) * (m - ks) / m
        peak_frac = Fraction(m, 2) if m % 2 == 0 else Fraction(m * m + 1, 2 * m)
        peak_str = f"{peak_frac.numerator}" if peak_frac.denominator == 1 else f"{peak_frac.numerator}/{peak_frac.denominator}"
        ax1.plot(xs, ys, marker=markers[m], color=colors[m], lw=2.0, ms=5.5,
                 label=f"$I_2({m})$ ($|\\Phi^+|={m}$, peak ${peak_str}$)")

    ax1.axhline(1.0, color="#7b241c", ls="--", lw=1.3, alpha=0.85,
                label=r"Universal min $\kappa_{\mathrm{CM},\Lambda}^{\mathrm{cb}} = \kappa_{\mathrm{BE}}^{\mathrm{cb}} = 1$")

    ax1.annotate(r"Simple walls ($k=1, m$): exact $\kappa = 1$",
                 xy=(0.0, 1.0), xytext=(0.14, 0.42), fontsize=7.8, color="#7b241c",
                 arrowprops=dict(arrowstyle="->", color="#7b241c", lw=0.8))
    ax1.annotate(r"$I_2(12)$ peak $= 6$", xy=(6.0/11.0, 6.0), xytext=(0.68, 5.75),
                 fontsize=7.8, color="#7d3c98", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#7d3c98", lw=0.8))

    ax1.set_xlim(-0.06, 1.06)
    ax1.set_ylim(0.2, 8.25)
    ax1.set_xlabel(r"Normalized positive-root position $(k-1)/(m-1)$ in $P^+$")
    ax1.set_ylabel(r"Exact directional curvature $(\Omega_{I_2(m)}^{-1})_{kk}$")
    ax1.set_title(r"(a) Dihedral $I_2(m)$ Parabolic Law $1 + \frac{2(k-1)(m-k)}{m}$")
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper center", ncol=2, framealpha=0.94, fontsize=6.7)

    # --- Panel (b): Exact Directional Curvature Spectrum of A_3, B_3, W(D_4), W(F_4) ---
    # Exact sorted spectra of Omega_W^{-1} = diag(kappa_alpha) certified over Q in cert_3!
    spectra = {
        r"$A_3 = S_4$" + "\n" + r"($|\Phi^+|=6$)": [1, 1, 1, 5/3, 5/3, 7/3],
        r"$B_3$" + "\n" + r"($|\Phi^+|=9$)": [1, 1, 1, 5/3, 2, 2, 8/3, 3, 10/3],
        r"$W(D_4)$" + "\n" + r"($|\Phi^+|=12$)": [1, 1, 1, 1, 5/3, 5/3, 5/3, 7/3, 7/3, 7/3, 3, 11/3],
        r"$W(F_4)$" + "\n" + r"($|\Phi^+|=24$)": [
            1, 1, 1, 1, 5/3, 5/3, 2, 2, 8/3, 8/3, 3, 3,
            10/3, 10/3, 11/3, 11/3, 13/3, 13/3, 16/3, 16/3, 6, 6, 20/3, 20/3
        ],
    }
    labels = list(spectra.keys())
    x_pos = np.arange(len(labels))
    bar_colors = ["#2874a6", "#1e8449", "#d35400", "#7d3c98"]

    # Plot vertical range stem + all distinct root eigenvalues as horizontal ticks / markers
    for idx, (lab, vals) in enumerate(spectra.items()):
        arr = np.array(vals)
        ax2.vlines(idx, 1.0, arr.max(), color=bar_colors[idx], lw=3.0, alpha=0.35, zorder=2)
        uniq, counts = np.unique(np.round(arr, 6), return_counts=True)
        ax2.scatter([idx] * len(uniq), uniq, s=38 + 18 * counts, color=bar_colors[idx],
                    edgecolors="white", lw=0.8, zorder=5)

    ax2.axhline(1.0, color="#7b241c", ls="--", lw=1.3, alpha=0.85,
                label=r"Universal global $\kappa_{\mathrm{CM},\Lambda}^{\mathrm{cb}} = \kappa_{\mathrm{BE}}^{\mathrm{cb}} = 1$")

    ax2.annotate(r"$\max = \frac{7}{3}$", xy=(0, 7/3), xytext=(0.18, 2.75), fontsize=7.8,
                 color="#2874a6", fontweight="bold", arrowprops=dict(arrowstyle="->", color="#2874a6", lw=0.8))
    ax2.annotate(r"$\max = \frac{10}{3}$", xy=(1, 10/3), xytext=(1.18, 3.85), fontsize=7.8,
                 color="#1e8449", fontweight="bold", arrowprops=dict(arrowstyle="->", color="#1e8449", lw=0.8))
    ax2.annotate(r"$\max = \frac{11}{3}$" + "\n" + r"($4 A_2$ planes)", xy=(2, 11/3), xytext=(1.70, 4.75),
                 fontsize=7.8, color="#d35400", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#d35400", lw=0.8))
    ax2.annotate(r"$\max = \frac{20}{3}$" + "\n" + r"($4 A_2 + 3 B_2$ planes)", xy=(3, 20/3), xytext=(1.62, 6.25),
                 fontsize=7.8, color="#7d3c98", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#7d3c98", lw=0.8))

    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(labels)
    ax2.set_xlim(-0.55, 3.55)
    ax2.set_ylim(0.4, 7.35)
    ax2.set_ylabel(r"Exact eigenvalues of $\Omega_W^{-1} = \mathrm{diag}(\kappa_\alpha)$")
    ax2.set_title(r"(b) Rank-2 Plane Additivity Spectrum Across Finite Coxeter Groups")
    ax2.grid(True, axis="y", ls=":", alpha=0.45)
    ax2.legend(loc="upper left", framealpha=0.93, fontsize=7.5)

    fig.tight_layout(pad=1.3)
    fig.savefig(OUT / "fig1_coxeter_rank2_plane_law.pdf")
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.45), dpi=300)

    # --- Panel (a): Complete ADE / Kleinian SU(2) Classification ---
    groups_su2 = [r"$C_2$", r"$C_3$", r"$C_4$", r"$Q_8$", r"$C_5$", r"$C_6$", r"$2D_3$", r"$2D_4$", r"$2T$", r"$2O$", r"$2I$"]
    vals_su2 = [4.0, 2.5, 2.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    cols_su2 = ["#1f618d", "#1f618d", "#1f618d", "#1e8449"] + ["#c0392b"] * 7

    xs1 = np.arange(len(groups_su2))
    bars1 = ax1.bar(xs1, vals_su2, color=cols_su2, edgecolor="#1b2631", lw=0.8, width=0.68, zorder=4)
    # Mark exact zeros clearly with red X markers at y=0.06
    ax1.scatter(xs1[4:], [0.09] * 7, marker="X", s=62, color="#c0392b", zorder=6)

    for idx, (val, txt) in enumerate([(4.0, r"$4$"), (2.5, r"$\frac{5}{2}$"), (2.0, r"$2$"), (1.0, r"$1$")]):
        ax1.text(idx, val + 0.14, txt, ha="center", va="bottom", fontsize=8.5, fontweight="bold",
                 color="#145a32" if idx == 3 else "#1b2631")

    ax1.annotate(r"Unique non-abelian $\mathrm{SU}(2)$ survivor:" + "\n" + r"$Q_8 = \beta_4$ ($\kappa_{\mathrm{CM},\Lambda}^{\mathrm{cb}} = 1$, $\mathrm{CMLSI} \geq 2$)",
                 xy=(3, 1.0), xytext=(3.65, 2.55), fontsize=7.6, color="#145a32", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#145a32", lw=0.9))
    ax1.annotate(r"Exact $\kappa = 0$ collapse:" + "\n" + r"element order $\geq 5$ (or $|G| > 2^4$)",
                 xy=(7.5, 0.14), xytext=(5.1, 1.15), fontsize=7.6, color="#922b21",
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.9))

    ax1.set_xticks(xs1)
    ax1.set_xticklabels(groups_su2)
    ax1.set_xlim(-0.6, 10.6)
    ax1.set_ylim(0.0, 4.65)
    ax1.set_ylabel(r"Exact $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_{\psi_{\mathrm{fund}}})$")
    ax1.set_title(r"(a) Kleinian ADE Dichotomy in $\mathrm{SU}(2)$ ($\psi = 2 - \mathrm{Tr}\,g$)")
    ax1.grid(True, axis="y", ls=":", alpha=0.45)

    # --- Panel (b): SO(3) & O(2) Crystallographic Revival vs Order-5 Collapse ---
    groups_so3 = [r"$D_2$", r"$D_3$", r"$D_4$", r"$D_5$", r"$D_6$", r"$A_4$", r"$S_4$", r"$A_5$"]
    vals_so3 = [2.0, 1.5, 1.0, 0.0, 0.0, 5.0/3.0, 7.0/6.0, 0.0]
    cols_so3 = ["#2874a6", "#2874a6", "#2874a6", "#c0392b", "#c0392b", "#1e8449", "#1e8449", "#c0392b"]

    xs2 = np.arange(len(groups_so3))
    ax2.bar(xs2, vals_so3, color=cols_so3, edgecolor="#1b2631", lw=0.8, width=0.64, zorder=4)
    ax2.scatter([3, 4, 7], [0.05, 0.05, 0.05], marker="X", s=65, color="#c0392b", zorder=6)

    for idx, val, txt in [(0, 2.0, r"$2$"), (1, 1.5, r"$\frac{3}{2}$"), (2, 1.0, r"$1$"),
                          (5, 5/3, r"$\frac{5}{3}$"), (6, 7/6, r"$\frac{7}{6}$")]:
        ax2.text(idx, val + 0.07, txt, ha="center", va="bottom", fontsize=8.5, fontweight="bold",
                 color="#145a32" if idx in (5, 6) else "#1b2631")

    ax2.axvline(4.5, color="#566573", ls=":", lw=1.2)
    ax2.text(2.0, 2.46, r"$O(2)$ dihedral $D_n$", ha="center", fontsize=8.2, color="#2874a6", fontweight="bold")
    ax2.text(6.0, 2.46, r"$\mathrm{SO}(3)$ polyhedral", ha="center", fontsize=8.2, color="#145a32", fontweight="bold")

    ax2.annotate(r"Revival in $\mathrm{SO}(3)$:" + "\n" + r"$A_4, S_4$ have max order $\leq 4$",
                 xy=(5.0, 1.98), xytext=(2.25, 1.95), fontsize=7.5, color="#145a32",
                 arrowprops=dict(arrowstyle="->", color="#145a32", lw=0.85))
    ax2.annotate(r"$C_5 \subset A_5$" + "\n" + r"$\Rightarrow \kappa = 0$",
                 xy=(7.0, 0.11), xytext=(7.0, 0.68), ha="center", fontsize=7.5, color="#922b21", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.85))

    ax2.set_xticks(xs2)
    ax2.set_xticklabels(groups_so3)
    ax2.set_xlim(-0.6, 7.75)
    ax2.set_ylim(0.0, 2.68)
    ax2.set_ylabel(r"Exact $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_{\psi_\pi})$")
    ax2.set_title(r"(b) $O(2)$ & $\mathrm{SO}(3)$ Revival vs. Order-$\geq 5$ Obstruction")
    ax2.grid(True, axis="y", ls=":", alpha=0.45)

    fig.tight_layout(pad=1.3)
    fig.savefig(OUT / "fig2_kleinian_su2_so3_dichotomy.pdf")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("C13_FIGURES_OK: fig1_coxeter_rank2_plane_law.pdf, fig2_kleinian_su2_so3_dichotomy.pdf")
