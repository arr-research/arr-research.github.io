"""Generate publication-grade 300 DPI figures for hbar-perfect-edmonds-clifford."""

import math
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.8,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def make_fig1() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), dpi=300)

    # Panel (a): Lovasz-to-Pauli separation theta(G)/beta(G) across Menon G_q vs L(K_{2k+1}) & C_5
    qs = np.array([3, 4, 5, 6, 7, 8])
    ts = 2.0 ** (qs - 2)
    ratios_menon = (2.0 * ts) / (ts + 1.0)
    ax1.plot(qs, ratios_menon, "o-", color="#1b4f72", lw=2.2, ms=6.5,
             label=r"Menon SRG family $\mathcal{G}_q$: $\vartheta/\beta = \frac{2^{q-1}}{2^{q-2}+1}$")
    ax1.axhline(2.0, color="#1b4f72", ls="--", lw=1.2, alpha=0.75, label=r"Asymptotic limit $\vartheta(\mathcal{G}_q)/\beta(\mathcal{G}_q) \to 2$")
    ax1.axhline(1.25, color="#b03a2e", ls=":", lw=1.5, label=r"Line graph $L(K_5) = \overline{P_{10}}$ ($\hbar$-perfect): $5/4 = 1.25$")
    ax1.axhline(math.sqrt(5) / 2.0, color="#1e8449", ls="-.", lw=1.4, label=r"Odd hole $C_5$ ($h$-perfect): $\sqrt{5}/2 \approx 1.118$")

    ax1.annotate(r"$\overline{\mathrm{Clebsch}}$: $\frac{4}{3}$" + "\n" + r"($N\!=\!16$)",
                 xy=(3.0, 4/3 + 0.02), xytext=(2.82, 1.55),
                 arrowprops=dict(arrowstyle="->", color="#154360", lw=0.9),
                 fontsize=8.1, color="#154360", fontweight="bold", va="center", ha="left")
    for q_v, r_v, lbl, dx, dy in [
        (4, 8/5, r"$\frac{8}{5}$ ($N\!=\!64$)", -0.58, 0.08),
        (5, 16/9, r"$\frac{16}{9}$ ($N\!=\!256$)", -0.68, 0.08),
    ]:
        ax1.annotate(lbl, xy=(q_v, r_v), xytext=(q_v + dx, r_v + dy),
                     fontsize=8.2, color="#154360", fontweight="bold")

    ax1.set_xlabel(r"Qubit count $q$ ($N = 4^{q-1}$ vertices for $\mathcal{G}_q$)")
    ax1.set_ylabel(r"Lovász-to-Pauli ratio $\vartheta(G) / \beta(G)$")
    ax1.set_title(r"(a) Symplectic $\mathrm{Sym}^2$ Menon Family $\mathcal{G}_q$ vs. $L(K_5)$ and $C_5$")
    ax1.set_xlim(2.7, 8.3)
    ax1.set_ylim(1.02, 2.12)
    ax1.grid(True, alpha=0.25, ls=":")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92)

    # Panel (b): Odd antiholes C_m_bar (m = 5, 7, 9, 11, 13, 15)
    ms = np.array([5, 7, 9, 11, 13, 15])
    thetas = 1.0 + 1.0 / np.cos(np.pi / ms)
    betas_cert = np.array([2.0, 2.09383632, 2.05737350, 2.00349919, 2.02221560, 2.01889637])
    ms_smooth = np.linspace(5.0, 15.5, 200)
    ax2.plot(ms_smooth, 1.0 + 1.0 / np.cos(np.pi / ms_smooth), "-", color="#7d3c98", lw=1.8,
             label=r"Lovász $\vartheta(\overline{C_m}) = 1 + \sec(\pi/m) = 2 + \frac{\pi^2}{2m^2} + O(m^{-4})$")
    ax2.plot(ms, thetas, "s", color="#7d3c98", ms=5.5)
    ax2.plot(ms[1:], betas_cert[1:], "D-", color="#c0392b", lw=2.0, ms=6.5,
             label=r"Certified $\beta(\overline{C_m}) > 2$ (zero-float cubic Majorana)")
    ax2.plot([5], [2.0], "o", color="#1e8449", ms=7.5, zorder=5,
             label=r"$\overline{C_5} \cong C_5$: $\hbar$-perfect ($\beta = \alpha = 2$)")
    ax2.axhline(2.0, color="#2c3e50", ls="--", lw=1.3, label=r"Classical independence number $\alpha(\overline{C_m}) = 2$")

    ax2.annotate(r"$\frac{9+4\sqrt{2}}{7} \approx 2.0938$", xy=(7, 2.0938), xytext=(7.8, 2.135),
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.0),
                 fontsize=8.5, color="#922b21", fontweight="bold")
    ax2.annotate(r"$2.0035 > 2$", xy=(11, 2.0035), xytext=(10.2, 1.972),
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.9),
                 fontsize=8.2, color="#922b21")

    ax2.set_xlabel(r"Odd antihole order $m = 2k + 1$")
    ax2.set_ylabel(r"Quantum / graph parameter value")
    ax2.set_title(r"(b) Minimal $\hbar$-Imperfect Odd Antiholes $\overline{C_m}$ ($m \geq 7$)")
    ax2.set_xticks(ms)
    ax2.set_xlim(4.5, 15.6)
    ax2.set_ylim(1.95, 2.26)
    ax2.grid(True, alpha=0.25, ls=":")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=8.1)

    fig.tight_layout(pad=1.3)
    out = FIG_DIR / "fig1_hbar_hierarchy_and_separations.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("Saved", out)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.5), dpi=300)

    # Panel (a): Visual anatomy of M_8* (GCrdrk) with its 3-clique partition & weight-2 vertices
    edges = [
        (0, 3), (0, 4), (0, 5), (0, 6), (1, 4), (1, 5), (1, 7),
        (2, 5), (2, 6), (2, 7), (3, 6), (3, 7), (4, 6), (5, 7), (6, 7),
    ]
    # Clean symmetric layout grouping the 3 cliques:
    # Clique 1: {0, 3, 6} (left), Clique 2: {1, 4} (center-bottom), Clique 3: {2, 5, 7} (right)
    pos = {
        0: (-1.45, 0.85),
        3: (-1.35, -0.55),
        6: (-0.50, 0.35),
        1: (0.00, -1.05),
        4: (0.00, -0.25),
        2: (1.45, 0.85),
        5: (1.35, -0.55),
        7: (0.50, 0.35),
    }
    clique_edges = {(0, 3), (0, 6), (3, 6), (1, 4), (2, 5), (2, 7), (5, 7)}
    for u, v in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        if (u, v) in clique_edges or (v, u) in clique_edges:
            ax1.plot([x1, x2], [y1, y2], "-", color="#1f618d", lw=2.3, zorder=2)
        else:
            ax1.plot([x1, x2], [y1, y2], "--", color="#95a5a6", lw=1.2, alpha=0.85, zorder=1)

    labels = {
        0: "0\nXII", 1: "1\nIXI", 2: "2\nIIX", 3: "3\nZII",
        4: "4\nZZI", 5: "5\nZZZ", 6: "6 (w=2)\nYIY", 7: "7 (w=2)\nXYY"
    }
    for v in range(8):
        x, y = pos[v]
        is_w2 = v >= 6
        fc = "#c0392b" if is_w2 else "#2980b9"
        sz = 780 if is_w2 else 540
        ax1.scatter([x], [y], s=sz, c=fc, edgecolors="#1c2833", linewidths=1.5, zorder=4)
        ax1.text(x, y, str(v), color="white", ha="center", va="center",
                 fontsize=10.5, fontweight="bold", zorder=5)
        dy = 0.24 if y > 0 else -0.26
        dx = -0.05 if x < 0 else (0.05 if x > 0 else 0.0)
        if v == 4:
            dy = 0.22
        elif v == 1:
            dx, dy = 0.34, -0.02
        ax1.text(x + dx, y + dy, labels[v].split("\n")[1] + (" (w=2)" if is_w2 else ""),
                 ha="center", va="center", fontsize=8.0, color="#7b241c" if is_w2 else "#1b4f72",
                 fontweight="bold" if is_w2 else "normal")

    # Subtle legend markers
    ax1.plot([], [], "-", color="#1f618d", lw=2.3, label=r"3-clique cover $\{0,3,6\}\sqcup\{1,4\}\sqcup\{2,5,7\}$")
    ax1.plot([], [], "--", color="#95a5a6", lw=1.2, label="Remaining 8 anticommutation edges")
    ax1.scatter([], [], s=80, c="#c0392b", edgecolors="#1c2833", label=r"Weight-2 vertices $6, 7$ in $w^*$")
    ax1.set_xlim(-1.95, 1.95)
    ax1.set_ylim(-1.35, 1.35)
    ax1.axis("off")
    ax1.set_title(r"(a) Unique 8-Vertex Minimal $M_8^*$ (GCrdrk, 3 Qubits)")
    ax1.legend(loc="lower center", bbox_to_anchor=(0.5, -0.10), frameon=True, fontsize=8.0, ncol=1)

    # Panel (b): Relative quantum excess (beta(G,w) / alpha(G,w) - 1) in percent!
    names = [
        r"$\overline{C_5}$ ($5$v)",
        r"$M_8^*$ unwt ($8$v)",
        r"$M_8^*$ ($w^*$, $8$v)",
        r"$M_9^{\mathrm{twin}}$ ($9$v)",
        r"$M_{10}^*$ unwt ($10$v)",
        r"$M_{9b}$ claw-free ($9$v)",
        r"$\overline{C_9}$ ($9$v)",
        r"$\overline{C_7}$ ($7$v)",
    ]
    excess_pct = [
        0.0,
        0.0,
        ((10.0 + 8.0 * math.sqrt(2.0)) / 21.0 - 1.0) * 100.0,
        ((10.0 + 8.0 * math.sqrt(2.0)) / 21.0 - 1.0) * 100.0,
        ((10.0 + 8.0 * math.sqrt(2.0)) / 21.0 - 1.0) * 100.0,
        (5087724.0 / (2.0 * 2509056.0) - 1.0) * 100.0,
        (3305802606.0 / (2.0 * 1606807225.0) - 1.0) * 100.0,
        ((9.0 + 4.0 * math.sqrt(2.0)) / 14.0 - 1.0) * 100.0,
    ]
    colors = ["#1e8449", "#1e8449", "#c0392b", "#d35400", "#d35400", "#8e44ad", "#b03a2e", "#7b241c"]
    y_pos = np.arange(len(names))
    bars = ax2.barh(y_pos, excess_pct, color=colors, edgecolor="#1c2833", linewidth=0.7, height=0.62)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(names, fontsize=8.6)
    ax2.set_xlabel(r"Quantum excess $(\beta(G, w)/\alpha(G, w) - 1)$ [%]")
    ax2.set_title(r"(b) Exact Forbidden-Subgraph Violations ($n \leq 10$)")
    ax2.set_xlim(0, 6.2)
    ax2.grid(True, axis="x", alpha=0.25, ls=":")

    annots = [
        "0.000% (exact)",
        "0.000% (3-clique cover!)",
        "+1.494%  [(10+8√2)/21]",
        "+1.494%  (false twin of v6)",
        "+1.494%  (false twins v6,v7)",
        "+1.387%  (cert. α=2, non-antihole)",
        "+2.869%  (cert. 3-local Majorana)",
        "+4.692%  [(9+4√2)/14]",
    ]
    for bar, txt in zip(bars, annots):
        w_val = bar.get_width()
        ax2.text(w_val + 0.09, bar.get_y() + bar.get_height() / 2.0, txt,
                 va="center", ha="left", fontsize=7.8, color="#1c2833")

    fig.tight_layout(pad=1.3)
    out = FIG_DIR / "fig2_forbidden_subgraphs_and_m8star.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
