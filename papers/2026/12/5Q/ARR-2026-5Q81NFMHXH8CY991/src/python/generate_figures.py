"""
Publication-quality figure generator for Frontier F74 (ARR-2026-5Q81NFMHXH8CY991).
Generates 3 crisp PDF/PNG figures in figures/:
  1. fig1_snf_collapse_and_inverse.pdf: (a) Smith Normal Form comparison showing
     linear growth of non-unit invariant factors in P_n (Hou-Woo 2008: d_1=d_2=1,
     d_3=...=d_{n-1}=2, d_n=2(n-1), i.e. n-2 non-unit factors for n >= 3) vs
     total collapse to at most two non-unit invariants in P_n^2 (diag(1^{2m-2}, m, m)
     and cyclic diag(1^{2m}, m(m+1))); (b) Parity split of the largest invariant
     factor d_n(D(P_n^2)) vs |det(D(P_n^2))| across 3 <= n <= 20.
  2. fig2_cycle_square_mod4_inertia.pdf: Complete Mod-4 / Mod-12 positive-inertia
     density n_+(D(C_n^2))/n and nullity n_0(D(C_n^2)) across 5 <= n <= 48,
     displaying the four completely separate branches: n=4q (n_+=1), n=4q+2 (n_+=1),
     n=4q+1 (density -> 1/6 with n_0=2 iff n=9 mod 12), and n=4q+3 (density -> 1/2).
  3. fig3_cycle_square_spectral_profiles.pdf: Exact closed-form circulant eigenvalue
     profiles lambda_j(D(C_n^2)) for j=1..floor(n/2) across four consecutive orders
     n = 20 (0 mod 4), n = 21 (9 mod 12, exact zero at j=7), n = 22 (2 mod 4),
     and n = 23 (3 mod 4, alternating positive/negative).
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.4,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 220,
})


def make_fig1(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    ns = np.arange(3, 21)
    non_unit_p1 = [n - 2 for n in ns]  # Hou-Woo (n >= 3): 1, 1, 2^{n-3}, 2(n-1) -> n-2 non-units
    non_unit_p2 = [2 if (n % 2 == 0) else 1 for n in ns]
    ax1.plot(ns, non_unit_p1, color="#dc2626", marker="s", markersize=4.5, linewidth=1.7,
             label=r"$P_n$ (Hou-Woo, $n \geq 3$): $n-2$ non-unit factors")
    ax1.plot(ns, non_unit_p2, color="#1f4e79", marker="o", markersize=5.0, linewidth=1.8,
             label=r"$P_n^2$ (Thm. 2.2, $n \geq 3$): $1$ (odd) or $2$ (even)")
    ax1.set_xticks(range(4, 21, 2))
    ax1.set_ylim(0, 21)
    ax1.set_xlabel(r"Order $n$")
    ax1.set_ylabel(r"Number of non-unit SNF invariant factors")
    ax1.set_title(r"(a) Total SNF Collapse from $D(P_n)$ to $D(P_n^2)$")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper left", framealpha=0.92)

    # Panel B: Largest invariant factor d_n(D(P_n^2)) vs |det| (showing cyclic odd vs split even)
    evens = [n for n in ns if n % 2 == 0]
    odds = [n for n in ns if n % 2 == 1]
    ax2.plot(odds, [(n // 2) * (n // 2 + 1) for n in odds], color="#2e8b57", marker="o",
             markersize=5.2, linewidth=1.7, label=r"Odd $n=2m+1$: $d_n = m(m+1) = |\det|$ (cyclic)")
    ax2.plot(evens, [n // 2 for n in evens], color="#1f4e79", marker="s",
             markersize=5.2, linewidth=1.7, label=r"Even $n=2m$: $d_{n-1}=d_n = m$ ($\mathbb{Z}/m \oplus \mathbb{Z}/m$)")
    ax2.plot(evens, [(n // 2) ** 2 for n in evens], color="#94a3b8", linestyle="--",
             linewidth=1.3, label=r"Even $|\det| = m^2$")
    ax2.set_xlabel(r"Order $n$")
    ax2.set_ylabel(r"Invariant factor magnitude")
    ax2.set_title(r"(b) Parity Split of Largest Invariant Factor $d_n(D(P_n^2))$")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", framealpha=0.92, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig1_snf_collapse_and_inverse.pdf"))
    fig.savefig(fig_dir.joinpath("fig1_snf_collapse_and_inverse.png"))
    plt.close(fig)


def make_fig2(fig_dir: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    ns = np.arange(5, 49)
    styles = [
        (3, r"$n \equiv 3\ (\mathrm{mod}\ 4)$: $(n-1)/(2n) \to 1/2$", "#dc2626", "o"),
        (1, r"$n \equiv 1\ (\mathrm{mod}\ 4)$: exact mod-12 $\to 1/6$", "#c05621", "^"),
        (0, r"$n \equiv 0\ (\mathrm{mod}\ 4)$: $1/n \to 0$", "#1f4e79", "s"),
        (2, r"$n \equiv 2\ (\mathrm{mod}\ 4)$: $1/n \to 0$", "#2e8b57", "d"),
    ]
    for r4, lbl, col, mk in styles:
        sub_n = [n for n in ns if n % 4 == r4]
        ratios = []
        for n in sub_n:
            if r4 == 0 or r4 == 2:
                np_v = 1
            elif r4 == 3:
                np_v = (n - 1) // 2
            else:
                np_v = 1 + 2 * ((n - 1) // 4 - ((n // 3) + 1) // 2)
            ratios.append(np_v / n)
        ax1.plot(sub_n, ratios, color=col, marker=mk, markersize=4.6, linewidth=1.6, label=lbl)

    ax1.axhline(0.5, color="#dc2626", linestyle=":", linewidth=1.0, alpha=0.7)
    ax1.axhline(1.0 / 6.0, color="#c05621", linestyle=":", linewidth=1.0, alpha=0.7)
    ax1.set_xlim(4, 50)
    ax1.set_ylim(-0.02, 0.56)
    ax1.set_xlabel(r"Cycle order $n$ in $C_n^2$")
    ax1.set_ylabel(r"Positive distance-inertia fraction $n_+ / n$")
    ax1.set_title(r"(a) Mod-4 Quadruple Dichotomy of $n_+(D(C_n^2)) / n$")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="center right", framealpha=0.92, fontsize=7.9)

    # Panel B: Exact nullity n_0(D(C_n^2)) across 5 <= n <= 48
    n0_0 = [(n, n // 2 - 2) for n in ns if n % 4 == 0]
    n0_2 = [(n, n // 2 - 1) for n in ns if n % 4 == 2]
    n0_9 = [(n, 2) for n in ns if n % 12 == 9]
    n0_other = [(n, 0) for n in ns if n % 2 == 1 and n % 12 != 9]
    ax2.plot([x[0] for x in n0_2], [x[1] for x in n0_2], color="#2e8b57", marker="d", markersize=4.6,
             linewidth=1.5, label=r"$n \equiv 2\ (\mathrm{mod}\ 4)$: $n_0 = n/2 - 1$")
    ax2.plot([x[0] for x in n0_0], [x[1] for x in n0_0], color="#1f4e79", marker="s", markersize=4.6,
             linewidth=1.5, label=r"$n \equiv 0\ (\mathrm{mod}\ 4)$: $n_0 = n/2 - 2$")
    ax2.scatter([x[0] for x in n0_9], [x[1] for x in n0_9], color="#d97706", marker="D", s=65,
                edgecolor="black", zorder=6, label=r"$n \equiv 9\ (\mathrm{mod}\ 12)$: exact $n_0 = 2$ ($j = n/3$)")
    ax2.scatter([x[0] for x in n0_other], [x[1] for x in n0_other], color="#94a3b8", marker="o", s=24,
                label=r"Other odd $n$: $n_0 = 0$")
    ax2.set_xlim(4, 50)
    ax2.set_ylim(-1.2, 24.5)
    ax2.set_xlabel(r"Cycle order $n$ in $C_n^2$")
    ax2.set_ylabel(r"Exact distance nullity $n_0(D(C_n^2))$")
    ax2.set_title(r"(b) Exact Nullity Law of $D(C_n^2)$ Across $n\ \mathrm{mod}\ 12$")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", framealpha=0.92, fontsize=7.9)

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig2_cycle_square_mod4_inertia.pdf"))
    fig.savefig(fig_dir.joinpath("fig2_cycle_square_mod4_inertia.png"))
    plt.close(fig)


def make_fig3(fig_dir: Path) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(10.2, 6.2), sharex=False)
    cases = [
        (20, r"$C_{20}^2$ ($n \equiv 0\ (\mathrm{mod}\ 4)$, $(1, 8, 11)$)", axes[0, 0]),
        (21, r"$C_{21}^2$ ($n \equiv 9\ (\mathrm{mod}\ 12)$, $(3, 2, 16)$)", axes[0, 1]),
        (22, r"$C_{22}^2$ ($n \equiv 2\ (\mathrm{mod}\ 4)$, $(1, 10, 11)$)", axes[1, 0]),
        (23, r"$C_{23}^2$ ($n \equiv 3\ (\mathrm{mod}\ 4)$, $(11, 0, 12)$)", axes[1, 1]),
    ]
    for n, title, ax in cases:
        js = np.arange(1, n // 2 + 1)
        vals = []
        for j in js:
            th = 2.0 * np.pi * j / n
            # Exact closed-form circulant eigenvalue lambda_j = sum_{r=0}^{n-1} d(r) cos(r*th)
            s = sum(((min(r, n - r) + 1) // 2) * np.cos(r * th) for r in range(n))
            vals.append(s)
        vals = np.array(vals)
        # Clip very negative j=1 slightly? Better use symlog y-axis!
        cols = ["#dc2626" if v > 1e-9 else ("#d97706" if abs(v) <= 1e-9 else "#1f4e79") for v in vals]
        ax.bar(js, vals, color=cols, edgecolor="black", linewidth=0.5, width=0.68)
        ax.axhline(0.0, color="black", linewidth=0.9)
        ax.set_yscale("symlog", linthresh=0.4)
        ax.set_xticks(js)
        ax.set_title(title, fontsize=10.2)
        ax.set_xlabel(r"Fourier mode $j \in \{1, \dots, \lfloor n/2 \rfloor\}$")
        ax.set_ylabel(r"$\lambda_j(D(C_n^2))$")
        ax.grid(True, axis="y", alpha=0.25)
        if n == 21:
            ax.annotate(r"Exact zero $j = n/3 = 7$", xy=(7, 0.0), xytext=(4.2, 1.3),
                        fontsize=8.2, arrowprops=dict(arrowstyle="->", color="#b45309", lw=1.0))

    fig.tight_layout()
    fig.savefig(fig_dir.joinpath("fig3_cycle_square_spectral_profiles.pdf"))
    fig.savefig(fig_dir.joinpath("fig3_cycle_square_spectral_profiles.png"))
    plt.close(fig)


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    fig_dir = root.joinpath("figures")
    fig_dir.mkdir(parents=True, exist_ok=True)
    make_fig1(fig_dir)
    make_fig2(fig_dir)
    make_fig3(fig_dir)
    print("F74_FIGURES_DONE=True")


if __name__ == "__main__":
    main()
