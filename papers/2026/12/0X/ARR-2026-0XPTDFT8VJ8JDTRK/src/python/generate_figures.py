#!/usr/bin/env python3
"""Generate 3 publication-grade 300-DPI figures for Frontier F47 (ARR-2026-0XPTDFT8VJ8JDTRK)."""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

PROJ = Path(__file__).resolve().parents[2]
FIG_DIR = PROJ / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def kpk_exact_rho(a: int, p: int) -> float:
    m = p + 1
    w = np.ones(m, dtype=float)
    w[0] = float(a)
    w[-1] = float(a)
    B = np.zeros((m, m), dtype=float)
    for i in range(m):
        for j in range(m):
            B[i, j] = (w[i] - 1.0) if i == j else w[j] * abs(i - j)
    t = B.sum(axis=1)
    S = np.sqrt(w[:, None] / w[None, :]) * B / np.sqrt(t[:, None] * t[None, :])
    return float(np.linalg.eigvalsh(np.eye(m) - S)[-1])


def kpk_eigvec(a: int, p: int) -> np.ndarray:
    m = p + 1
    w = np.ones(m, dtype=float)
    w[0] = float(a)
    w[-1] = float(a)
    B = np.zeros((m, m), dtype=float)
    for i in range(m):
        for j in range(m):
            B[i, j] = (w[i] - 1.0) if i == j else w[j] * abs(i - j)
    t = B.sum(axis=1)
    S = np.sqrt(w[:, None] / w[None, :]) * B / np.sqrt(t[:, None] * t[None, :])
    vals, vecs = np.linalg.eigh(np.eye(m) - S)
    x = vecs[:, -1]
    # Convert from T^{1/2} W^{1/2} y back to y
    y = x / np.sqrt(w * t)
    if y[0] < 0:
        y = -y
    return y / abs(y[0])


def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(10.2, 4.9))
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 5.1)
    ax.axis("off")

    ax.text(
        5.1, 4.82,
        r"Normalized Distance Laplacian Spectral Radius Architecture ($\mathcal{D}^{\mathcal{L}}(G) = I - T^{-1/2} D T^{-1/2}$)",
        ha="center", va="center", fontsize=11.0, fontweight="bold", color="#102a43",
    )

    top_box = mpatches.FancyBboxPatch(
        (0.16, 3.55), 9.88, 1.04,
        boxstyle="round,pad=0.06,rounding_size=0.10",
        facecolor="#eff6ff", edgecolor="#1d4ed8", linewidth=1.5,
    )
    ax.add_patch(top_box)
    ax.text(5.1, 4.32,
            r"Variational: $2 - \rho = \min_{y \neq 0} \frac{\sum d(u,v)(y_u + y_v)^2}{\sum d(u,v)(y_u^2 + y_v^2)}$   &   Eigenvector Lock: $\sum_{v \in N} d(u^*,v)(1-b_v) + \sum_{u \in P} d(u^*,u)(1+a_u) = \varepsilon t_{u^*}$",
            ha="center", va="center", fontsize=7.6, fontweight="bold", color="#1e3a8a")
    ax.text(5.1, 3.82,
            r"Aspect-Ratio Kernel: $d[(D+1)(x+z)^2 - 2(x^2+z^2)] \geq 4Dxz$  ($1 \leq d \leq D$)   |   AM-HM Bridge: $\sum_{j=1}^{M-1} \frac{j(M-j)}{\alpha j + (1-\alpha)(M-j)} \geq \frac{M^2-1}{3}$",
            ha="center", va="center", fontsize=7.5, color="#0f172a")

    pillars = [
        (0.32, "#fef2f2", "#b91c1c", "#7f1d1d",
         "Thm 1.1: Aspect-Ratio Law",
         [
             r"Every metric/weight $d \in [1, D]$:",
             r"  $\rho \leq \frac{2D}{D+1} + \frac{2D}{(D+1)t_{\min}}$",
             r"Exact equality at $D = 1$ ($K_n$)",
             r"Exact equality $\forall D \geq 1$ on",
             r"  balanced non-metric blocks",
             r"Sharp graph limit $\frac{2D}{D+1}$",
         ]),
        (3.58, "#ecfdf5", "#047857", "#065f46",
         "Thm 1.2: Exact 4/sqrt(3) Law",
         [
             r"Every connected $G$ ($n \geq 3$):",
             r"  $2 - \rho \geq \frac{4}{\sqrt{3n}} - C n^{-3/4}$",
             r"Matched by $\mathrm{KPK}_{a, p-1, a}$:",
             r"  $2 - \rho \leq \frac{4}{\sqrt{3n}} - \frac{64}{15n} + O(n^{-\frac{3}{2}})$",
             r"Resolves exact constant:",
             r"  $\lim \sqrt{n}(2 - \rho_{\max}) = \frac{4}{\sqrt{3}}$",
         ]),
        (6.84, "#faf5ff", "#7e22ce", "#581c87",
         "Thms 1.3 & 1.4: Stability & Audit",
         [
             r"Every $\eta$-near maximizer locks:",
             r"  $|P_0|, |N_0| = (\frac{1}{2} \pm o(1)) n$",
             r"  Edge density $\geq 1 - o(1)$",
             r"  Bridge $L = (\sqrt{3} \pm o(1))\sqrt{n}$",
             r"  Linear bridge profile $1 - \frac{2j}{L}$",
             r"Exact $n=3..6$ audit ($27{,}474$)",
         ]),
    ]

    for x0, fc, ec, tc, title, lines in pillars:
        box = mpatches.FancyBboxPatch(
            (x0, 1.00), 3.04, 2.25,
            boxstyle="round,pad=0.06,rounding_size=0.10",
            facecolor=fc, edgecolor=ec, linewidth=1.35,
        )
        ax.add_patch(box)
        ax.text(x0 + 1.52, 3.04, title, ha="center", va="center",
                fontsize=9.1, fontweight="bold", color=tc)
        for idx, line in enumerate(lines):
            ax.text(x0 + 0.12, 2.66 - idx * 0.30, line, ha="left", va="center",
                    fontsize=8.0, color="#1e293b")
        ax.annotate(
            "", xy=(x0 + 1.52, 3.28), xytext=(x0 + 1.52, 3.57),
            arrowprops=dict(arrowstyle="-|>", color=ec, lw=1.4),
        )

    bot = mpatches.FancyBboxPatch(
        (0.16, 0.14), 9.88, 0.62,
        boxstyle="round,pad=0.05,rounding_size=0.08",
        facecolor="#f8fafc", edgecolor="#475569", linewidth=1.2,
    )
    ax.add_patch(bot)
    ax.text(5.1, 0.45,
            r"Dual Verification: Lean 4.36.0 Constructive Core (16 theorems, 0 Classical.choice, 0 sorry)  +  Zero-Float Z/Q Bareiss PD Suite (27,474 graphs)",
            ha="center", va="center", fontsize=7.6, fontweight="bold", color="#334155")

    fig.tight_layout(pad=0.2)
    fig.savefig(FIG_DIR / "fig1_reinhart_ndl_architecture.png", bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))

    # Panel (a): Convergence of sqrt(n)*(2 - rho(KPK)) to 4/sqrt(3) vs analytic expansion
    ns = np.array([30, 60, 100, 200, 400, 700, 1000, 2500, 5000, 10000, 30000, 100000])
    exact_vals = []
    ray_vals = []
    for n in ns:
        p = int(np.floor(np.sqrt(3.0 * n)))
        a = (int(n) - p + 1) // 2
        n_act = 2 * a + p - 1
        # Exact quotient matrix eigenvalue for n <= 10000 (fast!)
        if n <= 10000:
            r = kpk_exact_rho(a, p)
            exact_vals.append((n_act, np.sqrt(n_act) * (2.0 - r)))
        # Closed-form linear test vector Rayleigh quotient
        N_cf = 4*a*(a - 1) + (2.0/3.0)*a*(p*p - 1) + (p - 3)*(p - 2)*(p - 1)*(p + 1)/(15.0 * p)
        D_cf = 2*a*a*p + 2*a*(a - 1) + (2.0/3.0)*a*(p - 1)*(2*p - 1)
        ray_vals.append((n_act, np.sqrt(n_act) * (N_cf / D_cf)))

    c_star = 4.0 / np.sqrt(3.0)
    nx, yx = zip(*exact_vals)
    nr, yr = zip(*ray_vals)
    n_dense = np.geomspace(30, 100000, 200)
    asymp = c_star - (64.0 / 15.0) / np.sqrt(n_dense)

    ax1.axhline(c_star, color="#b91c1c", ls="--", lw=1.6, label=r"Universal limit $\frac{4}{\sqrt{3}} \approx 2.3094$")
    ax1.plot(nr, yr, color="#2563eb", lw=2.0, label=r"Linear test vector $\sqrt{n}\,Q(a, p)$")
    ax1.scatter(nx, yx, color="#0f766e", s=28, zorder=5, label=r"Exact $\sqrt{n}\,(2 - \rho(\mathrm{KPK}_{a,p-1,a}))$")
    ax1.plot(n_dense, asymp, color="#64748b", ls=":", lw=1.5, label=r"$\frac{4}{\sqrt{3}} - \frac{64}{15\sqrt{n}}$ expansion")

    ax1.set_xscale("log")
    ax1.set_xlim(25, 130000)
    ax1.set_ylim(1.45, 2.42)
    ax1.set_xlabel(r"Graph order $n$ (log scale)")
    ax1.set_ylabel(r"Scaled spectral gap $\sqrt{n}\,(2 - \rho(\mathcal{D}^{\mathcal{L}}))$")
    ax1.set_title(r"(a) Convergence to Exact Constant $\frac{4}{\sqrt{3}}$ (Theorem 1.2)")
    ax1.grid(True, which="both", alpha=0.22)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.95)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Fixed-diameter D aspect-ratio ceiling 2D/(D+1) vs KPK_{200, D-1, 200}
    Ds = np.arange(1, 13)
    lim_curve = 2.0 * Ds / (Ds + 1.0)
    ub_200 = []
    kpk_200 = []
    for D in Ds:
        if D == 1:
            n_k = 400
            r = n_k / (n_k - 1.0)
            kpk_200.append(r)
            ub_200.append(r)
        else:
            a = 200
            r = kpk_exact_rho(a, int(D))
            kpk_200.append(r)
            # t_min on KPK_{a, D-1, a}
            w = np.array([a] + [1]*(int(D) - 1) + [a], dtype=float)
            B = np.zeros((int(D) + 1, int(D) + 1))
            for i in range(int(D) + 1):
                for j in range(int(D) + 1):
                    B[i, j] = (w[i] - 1.0) if i == j else w[j] * abs(i - j)
            tmin = float(B.sum(axis=1).min())
            ub_200.append((2.0 * D) / (D + 1.0) + (2.0 * D) / ((D + 1.0) * tmin))

    ax2.plot(Ds, ub_200, color="#dc2626", ls="--", lw=1.8, marker="s", ms=4.5,
             label=r"Theorem 1.1 UB: $\frac{2D}{D+1} + \frac{2D}{(D+1)t_{\min}}$")
    ax2.plot(Ds, lim_curve, color="#1e293b", lw=2.0, label=r"Sharp limit $\frac{2D}{D+1}$")
    ax2.scatter(Ds, kpk_200, color="#2563eb", s=34, zorder=5,
                label=r"$\mathrm{KPK}_{200, D-1, 200}$ exact $\rho$")
    ax2.axhline(2.0, color="#94a3b8", ls=":", lw=1.1)

    ax2.set_xlim(0.7, 12.4)
    ax2.set_ylim(0.95, 2.05)
    ax2.set_xticks(Ds)
    ax2.set_xlabel(r"Graph diameter / aspect ratio $D$")
    ax2.set_ylabel(r"Normalized distance Laplacian $\rho(\mathcal{D}^{\mathcal{L}})$")
    ax2.set_title(r"(b) Sharp Aspect-Ratio Law $\frac{2D}{D+1}$ (Theorem 1.1)")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.95)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig2_asymptotic_constant_and_diameter_law.png", bbox_inches="tight")
    plt.close(fig)


def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))

    # Panel (a): Exact harmonic linear generalized eigenvector lock along KPK bridge (n=399, p=34, a=183)
    p = 34
    a = 183
    y_exact = kpk_eigvec(a, p)
    t_coord = np.linspace(0.0, 1.0, p + 1)
    y_lin = 1.0 - 2.0 * t_coord

    ax1.plot(t_coord, y_lin, color="#dc2626", ls="--", lw=2.0, label=r"Linear harmonic profile $1 - 2j/L$")
    ax1.scatter(t_coord[1:-1], y_exact[1:-1], color="#2563eb", s=22, zorder=5,
                label=r"Exact generalized bridge $y_{w_j}$ ($n=399$)")
    ax1.scatter([0.0, 1.0], [y_exact[0], y_exact[-1]], color="#047857", s=70, marker="D", zorder=6,
                label=r"Bulk cliques $K_a^{(1)}, K_a^{(2)}$ ($y = \pm 1$)")

    ax1.set_xlim(-0.05, 1.05)
    ax1.set_ylim(-1.15, 1.15)
    ax1.set_xlabel(r"Normalized bridge coordinate $j / L$")
    ax1.set_ylabel(r"Normalized eigenvector entry $y_v$")
    ax1.set_title(r"(a) Harmonic Linear Bridge Eigenvector Lock (Theorem 1.3)")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.95)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel (b): Exact finite-order n=3..6 global max & n=6 lollipop vs path transition
    orders = np.array([3, 4, 5, 6])
    path_rhos = np.array([5.0/3.0, 1.61435678, 1.58863786, 1.57553901])
    max_rhos = np.array([5.0/3.0, 1.61435678, 1.58863786, 1.57835397])
    kn_rhos = orders / (orders - 1.0)

    x_pos = np.arange(len(orders))
    w_bar = 0.25
    ax2.bar(x_pos - w_bar, kn_rhos, width=w_bar, color="#94a3b8", edgecolor="#334155", label=r"Complete $K_n$ (min $\frac{n}{n-1}$)")
    ax2.bar(x_pos, path_rhos, width=w_bar, color="#3b82f6", edgecolor="#1e3a8a", label=r"Path $P_n$")
    ax2.bar(x_pos + w_bar, max_rhos, width=w_bar, color="#ef4444", edgecolor="#7f1d1d", label=r"Global max ($\mathrm{KPK}_{2,3,1}$ at $n=6$)")

    ax2.annotate(
        r"Transition at $n=6$:" + "\n" + r"$\mathrm{KPK}_{2,3,1}$ ($1.5784$)" + "\n" + r"$> P_6$ ($1.5755$)",
        xy=(3 + w_bar, 1.57835), xytext=(1.65, 1.655),
        arrowprops=dict(arrowstyle="->", color="#7f1d1d", lw=1.3),
        fontsize=8.2, fontweight="bold", color="#7f1d1d",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#fef2f2", edgecolor="#dc2626", lw=0.9),
    )

    ax2.set_xticks(x_pos)
    ax2.set_xticklabels([r"$n=3$", r"$n=4$", r"$n=5$", r"$n=6$"])
    ax2.set_ylim(1.10, 1.74)
    ax2.set_ylabel(r"Normalized distance Laplacian $\rho(\mathcal{D}^{\mathcal{L}})$")
    ax2.set_title(r"(b) Exact $n = 3..6$ Audit & $n = 6$ Transition (27,474 graphs)")
    ax2.grid(True, axis="y", alpha=0.25)
    ax2.legend(loc="lower left", frameon=True, framealpha=0.95)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.0)
    fig.savefig(FIG_DIR / "fig3_bridge_eigenvector_and_finite_transition.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("GENERATED 3 F47 FIGURES OK:", sorted(p.name for p in FIG_DIR.glob("*.png")))
