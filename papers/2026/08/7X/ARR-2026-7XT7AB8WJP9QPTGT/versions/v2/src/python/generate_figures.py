"""
Generate publication-grade vector PDF (and PNG preview) figures for
ARR-2026-7XT7AB8WJP9QPTGT v2 (Certified Localized Weil Positivity Through a = 0.90).
"""

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT.joinpath("data")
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
    summary = json.loads(DATA_DIR.joinpath("weil_certificates_summary.json").read_text(encoding="utf-8"))
    a_vals = [float(row["a"]) for row in summary]
    even_full = [float(row["even_full_approx"]) for row in summary]
    odd_full = [float(row["odd_full_approx"]) for row in summary]
    r_sm_vals = [float(row["r_sm_approx"]) for row in summary]
    delta_vals = [float(row["even_delta_approx"]) for row in summary]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.25), gridspec_kw={"wspace": 0.28})

    # Panel A: Certified coercivity ladder
    ax1.semilogy(a_vals, even_full, "o-", color="#0B4F6C", lw=2.0, ms=6.2, label="v2 Even $c_{\\mathrm{cert}}^{+}(a)$ (global)")
    ax1.semilogy(a_vals, odd_full, "s--", color="#2E8B57", lw=1.7, ms=5.4, label="v2 Odd $c_{\\mathrm{cert}}^{-}(a)$")
    ax1.semilogy([0.72], [5.89e-17], "X", color="#C0392B", ms=8.5, zorder=6, label="v1 baseline ($a=0.72$)")

    # Channel crossings
    t4 = 0.5 * math.log(4)
    t5 = 0.5 * math.log(5)
    ax1.axvline(t4, color="#7F8C8D", ls=":", lw=1.1)
    ax1.text(t4 + 0.003, 1.5e-14, "$n=4$\n$\\frac{1}{2}\\ln 4$", fontsize=7.4, color="#555555", va="top")
    ax1.axvline(t5, color="#B7410E", ls="-.", lw=1.3)
    ax1.text(t5 + 0.005, 8.0e-12, "Prime $n=5$\n$\\frac{1}{2}\\ln 5 \\approx 0.8047$", fontsize=7.6, color="#B7410E", va="top", fontweight="bold")

    # Zhu 2026 boundary
    ax1.axvline(0.80, color="#6C3483", ls="--", lw=1.0, alpha=0.8)
    ax1.text(0.795, 1.2e-11, "Zhu (2026)\n$a=0.80$", fontsize=7.3, color="#6C3483", ha="right", va="top")

    # Clean non-overlapping annotations
    ax1.annotate("70$\\times$ stronger\n(19.8 s vs 80 min)", xy=(0.72, even_full[0]), xytext=(0.730, 1.0e-18),
                 arrowprops=dict(arrowstyle="->", color="#0B4F6C", lw=0.9), fontsize=7.5, color="#0B4F6C")
    ax1.annotate("New record $a=0.90$\n$2.65\\times 10^{-25}$", xy=(0.90, even_full[-1]), xytext=(0.836, 4.0e-27),
                 arrowprops=dict(arrowstyle="->", color="#0B4F6C", lw=0.9), fontsize=7.5, color="#0B4F6C", fontweight="bold")

    ax1.set_xlim(0.68, 0.925)
    ax1.set_ylim(2e-28, 3e-10)
    ax1.set_xlabel("Support half-width $a$")
    ax1.set_ylabel("Certified coercivity lower bound $c_{\\mathrm{cert}}(a)$")
    ax1.set_title("(a) Certified Weil Coercivity Escalation ($a = 0.72 \\to 0.90$)")
    ax1.grid(True, which="major", alpha=0.28, ls="-")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.95, fontsize=7.4)

    # Panel B: Safety separation between c_cert, r_sm, and Weyl delta
    x = np.arange(len(a_vals))
    w = 0.25
    ax2.bar(x - w, even_full, width=w, color="#0B4F6C", label="Even $c_{\\mathrm{cert}}^{+}(a)$")
    ax2.bar(x, r_sm_vals, width=w, color="#D97706", label="Global smooth remainder $r_{\\mathrm{sm}}$")
    ax2.bar(x + w, delta_vals, width=w, color="#7C3AED", label="Weyl interval radius $\\delta$")
    ax2.set_yscale("log")
    ax2.set_ylim(1e-40, 1e-8)
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"$a={a:.2f}$" for a in a_vals])
    ax2.set_ylabel("Magnitude (log scale)")
    ax2.set_title("(b) Error-Budget Dominance: $c_{\\mathrm{cert}} \\gg r_{\\mathrm{sm}} \\gg \\delta$")
    ax2.grid(True, axis="y", which="major", alpha=0.28)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.95, fontsize=7.5)

    for idx, (cf, rsm) in enumerate(zip(even_full, r_sm_vals)):
        ratio_exp = math.log10(cf / rsm)
        ax2.text(idx - w, cf * 5.0, f"$10^{{+{ratio_exp:.1f}}}$", ha="center", va="bottom", fontsize=7.4, color="#0B4F6C", fontweight="bold")

    fig.savefig(FIG_DIR.joinpath("fig1_weil_escalation_ladder.pdf"))
    fig.savefig(FIG_DIR.joinpath("fig1_weil_escalation_ladder.png"), dpi=220)
    plt.close(fig)


def eval_Rm(x: np.ndarray, m: int) -> np.ndarray:
    """
    Exact Gauss-Stieltjes resolvent lower bound R_m(x) <= V(x) = -1/2 * ln(1 - x^2) on [0, 1]:
      V(x) = (x^2 / 2) * int_{-1}^1 (1 - x^2/2 - (x^2/2)*u)^{-1} (du/2)
      b_k(x) = 1 - x^2 / 2,   a_k(x)^2 = (k^2 / (4*(2k-1)*(2k+1))) * x^4.
    At x = 1: b_k(1) = 1/2 and R_m(1) = H_m exactly.
    """
    x2 = x * x
    x4 = x2 * x2
    diag = 1.0 - 0.5 * x2
    c = diag.copy()
    for k in range(m - 1, 0, -1):
        a_k_sq = (k * k) / (4.0 * (2 * k - 1) * (2 * k + 1))
        c = diag - (a_k_sq * x4) / c
    return (0.5 * x2) / c


def make_fig2():
    summary = json.loads(DATA_DIR.joinpath("weil_certificates_summary.json").read_text(encoding="utf-8"))
    certs = [json.loads(DATA_DIR.joinpath(f"weil_cert_a{row['a'].replace('.', '')}.json").read_text(encoding="utf-8")) for row in summary]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1), gridspec_kw={"wspace": 0.28})

    # Panel A: Complement diagonal floor d_n(a) = H_n - shift(a)
    n_grid = np.arange(1, 181)
    H_grid = np.cumsum(1.0 / n_grid)
    colors = ["#0B4F6C", "#1F7A8C", "#D97706", "#B7410E"]
    for cert, col in zip(certs, colors):
        a_str = cert["a"]
        N_cut = int(cert["N"])
        d_N = float(cert["d_N_approx"])
        H_N = float(H_grid[N_cut - 1])
        shift = H_N - d_N
        d_curve = H_grid - shift
        ax1.plot(n_grid, d_curve, color=col, lw=1.7, label=f"$a={a_str}$ ($N={N_cut}$, $d_N={d_N:.3f}$)")
        ax1.plot([N_cut], [d_N], "o", color=col, ms=5.5, zorder=5)

    ax1.axhline(0.0, color="#333333", ls="--", lw=0.9)
    ax1.set_xlim(1, 180)
    ax1.set_ylim(-2.4, 2.3)
    ax1.set_xlabel("Legendre degree $n$")
    ax1.set_ylabel("Complement floor $d_n(a) = H_n - c_a - \\rho_{\\mathrm{prime}} - \\varepsilon_K$")
    ax1.set_title("(a) Elementary Global-Legendre Complement Floor $d_n(a)$")
    ax1.grid(True, alpha=0.28)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.95)

    # Panel B: Gauss-Stieltjes resolvent hierarchy R_m(x) -> V(x)
    x = np.linspace(0.0, 0.9992, 800)
    V_exact = -0.5 * np.log(1.0 - x * x)
    ax2.plot(x, V_exact, color="#111111", lw=2.1, label="$V(x) = -\\frac{1}{2}\\ln(1-x^2)$")
    gs_cols = ["#93C5FD", "#3B82F6", "#1D4ED8", "#1E3A8A"]
    for m, col in zip([1, 2, 4, 12], gs_cols):
        y = eval_Rm(x, m)
        assert np.all(y <= V_exact + 1e-12), f"Monotonicity violated for m={m}!"
        H_m = sum(1.0 / k for k in range(1, m + 1))
        ax2.plot(x, y, color=col, lw=1.5, ls="--" if m < 12 else "-", label=f"$R_{{{m}}}(x)$, $R_{{{m}}}(1)=H_{{{m}}}={H_m:.3f}$")

    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(0.0, 3.6)
    ax2.set_xlabel("Rescaled coordinate $x \\in [0, 1)$")
    ax2.set_ylabel("Potential value")
    ax2.set_title("(b) Exact Gauss–Stieltjes Hierarchy $R_m(x) \\nearrow V(x)$")
    ax2.grid(True, alpha=0.28)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.95)

    fig.savefig(FIG_DIR.joinpath("fig2_legendre_complement_and_stieltjes.pdf"))
    fig.savefig(FIG_DIR.joinpath("fig2_legendre_complement_and_stieltjes.png"), dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("FIGURES_GENERATED_OK")
