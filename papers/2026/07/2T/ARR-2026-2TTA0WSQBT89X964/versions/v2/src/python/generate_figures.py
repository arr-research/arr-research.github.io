from __future__ import annotations

import math
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
})


def coupled_l2_spectrum(a: float, b: float, g: float) -> tuple[float, float, float, float, float, float, np.ndarray]:
    g2 = g * g
    d_pp = (a * a + b * b) * g2
    d_pm = (a * a + b * b) / g2
    off = 2.0 * a * b
    tr = d_pp + d_pm
    disc = math.sqrt((d_pp - d_pm) ** 2 + 4.0 * off * off)
    lam0 = 0.5 * (tr + disc)
    lam_e2 = 0.5 * (tr - disc)
    lam_o1 = (a * a - b * b) * g2
    lam_o2 = (a * a - b * b) / g2
    r_ex = max(abs(lam_e2), abs(lam_o1), abs(lam_o2)) / lam0
    # Perron eigenvector [u, v, v, u] normalized
    u_raw = off
    v_raw = lam0 - d_pp
    norm = math.sqrt(2.0 * (u_raw * u_raw + v_raw * v_raw))
    om = np.array([u_raw / norm, v_raw / norm, v_raw / norm, u_raw / norm])
    # Exact K_tilde matrix
    K = np.zeros((4, 4))
    spins = [[1, 1], [1, -1], [-1, 1], [-1, -1]]
    s_vec = np.array([g if sp[0] == sp[1] else 1.0 / g for sp in spins])
    for i in range(4):
        for j in range(4):
            kij = (a if spins[i][0] == spins[j][0] else b) * (a if spins[i][1] == spins[j][1] else b)
            K[i, j] = s_vec[i] * kij * s_vec[j]
    alpha_exact = np.min(K / (lam0 * np.outer(om, om)))
    alpha_harnack = (np.min(K) / np.max(K)) ** 2
    return lam0, lam_e2 / lam0, lam_o1 / lam0, lam_o2 / lam0, r_ex, alpha_exact, np.array([alpha_harnack, *om])


def make_fig1() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85))

    # Panel (a): Coupled L=2 (a=3, b=1, g=2) finite-N covariance vs Theorem 3 bound
    a, b, g = 3.0, 1.0, 2.0
    spins = [[1, 1], [1, -1], [-1, 1], [-1, -1]]
    s = np.array([g if sp[0] == sp[1] else 1.0 / g for sp in spins])
    Kt = np.zeros((4, 4))
    for i in range(4):
        for j in range(4):
            kij = (a if spins[i][0] == spins[j][0] else b) * (a if spins[i][1] == spins[j][1] else b)
            Kt[i, j] = s[i] * kij * s[j]
    lam0, _, _, _, r_ex, _, rest = coupled_l2_spectrum(a, b, g)
    om = rest[1:]
    T = Kt / lam0
    A = np.array([2.0, -1.0, 0.0, 1.0])
    B = np.array([1.0, 1.0, -2.0, 0.0])
    c0 = float(np.dot(om, s))
    phi_p = math.sqrt(float(np.dot(s, s)) - c0 * c0)
    alpha_A = float(np.dot(om, s * A))
    beta_B = float(np.dot(om, s * B))
    uA_n = math.sqrt(float(np.dot(s * A, s * A)) - alpha_A * alpha_A)
    uB_n = math.sqrt(float(np.dot(s * B, s * B)) - beta_B * beta_B)

    Ns = np.arange(1, 13)
    covs, thm3_bnds = [], []
    for N in Ns:
        TN = np.linalg.matrix_power(T, N)
        Z = float(s @ TN @ s)
        cov = abs(float((s * A) @ TN @ (s * B)) / Z - (float((s * A) @ TN @ s) / Z) * (float(s @ TN @ (s * B)) / Z))
        covs.append(cov)
        rN = r_ex ** N
        den = c0 * c0 - rN * phi_p * phi_p
        num = rN * (c0 * c0 * uA_n * uB_n + c0 * (abs(alpha_A) * phi_p * uB_n + abs(beta_B) * uA_n * phi_p) + abs(alpha_A * beta_B) * phi_p * phi_p) + 2.0 * rN * rN * phi_p * phi_p * uA_n * uB_n
        thm3_bnds.append(num / (den * den))

    ax1.semilogy(Ns, thm3_bnds, "s--", color="#d62728", ms=4.2, lw=1.7, label="Theorem 3 finite-$N$ bound")
    ax1.semilogy(Ns, covs, "o-", color="#1f77b4", ms=4.5, lw=1.9, label=r"Exact $|\mathrm{Cov}_N(A(X_0), B(X_N))|$")
    ax1.semilogy(Ns, (r_ex ** Ns) * (uA_n * uB_n / (c0 * c0)), ":", color="#2ca02c", lw=1.5, label=r"Leading scale $r_{\mathrm{exact}}^N \|u_A^\perp\|\|u_B^\perp\|/c_0^2$")
    ax1.set_xlim(0.7, 12.3)
    ax1.set_ylim(5e-3, 1.2)
    ax1.set_xlabel(r"Time separation horizon $N$")
    ax1.set_ylabel(r"Connected covariance magnitude (log scale)")
    ax1.set_title(r"(a) Coupled $L=2$ Covariance & Theorem 3 Envelope")
    ax1.legend(loc="lower left", framealpha=0.92, fontsize=7.2)
    ax1.grid(True, alpha=0.25)

    # Panel (b): Odd-N denominator amplification vs Even-N compliance (eps = delta^2)
    deltas = np.logspace(-3, -0.6, 120)
    ratios_N1, ratios_N3, ratios_N2, ratios_N4 = [], [], [], []
    for dlt in deltas:
        eps = dlt * dlt
        Khat = np.array([[eps, 1.0 - eps], [1.0 - eps, eps]])
        r = 1.0 - 2.0 * eps
        s_v = np.array([dlt, 1.0])
        u_v = np.array([dlt, -dlt])
        c0_2 = ((1.0 + dlt) ** 2) / 2.0
        nu2 = float(np.dot(u_v, u_v))
        for N, lst in [(1, ratios_N1), (2, ratios_N2), (3, ratios_N3), (4, ratios_N4)]:
            KN = np.linalg.matrix_power(Khat, N)
            E_N = float(u_v @ KN @ u_v) / float(s_v @ KN @ s_v)
            naive = (r ** N) * nu2 / c0_2
            lst.append(abs(E_N) / naive)

    ax2.loglog(deltas, ratios_N1, color="#d62728", lw=2.0, label=r"Odd $N=1$ ($|E_1| / \mathrm{naive} \sim 1/(4\delta)$)")
    ax2.loglog(deltas, ratios_N3, color="#ff7f0e", ls="--", lw=1.7, label=r"Odd $N=3$ violation")
    ax2.loglog(deltas, ratios_N2, color="#1f77b4", lw=1.8, label=r"Even $N=2$ ($Z_2 \geq c_0^2 \Rightarrow \mathrm{ratio} \leq 1$)")
    ax2.loglog(deltas, ratios_N4, color="#2ca02c", ls=":", lw=1.6, label=r"Even $N=4$ compliance")
    ax2.axhline(1.0, color="#444444", ls="-.", lw=1.1)
    ax2.scatter([1e-3, 1e-2, 1e-1], [250.375, 25.378, 2.907], color="#d62728", s=22, zorder=5)
    ax2.set_xlim(1e-3, 0.25)
    ax2.set_ylim(0.3, 1e3)
    ax2.set_xlabel(r"Boundary weight asymmetry parameter $\delta$ ($\varepsilon = \delta^2$)")
    ax2.set_ylabel(r"$|\mathbb{E}_N[A(X_0)A(X_N)]| / (r^N \|u\|_2^2 / c_0^2)$")
    ax2.set_title(r"(b) Odd-$N$ Denominator Amplification vs. Even-$N$ Safety")
    ax2.legend(loc="upper right", framealpha=0.92, fontsize=6.9)
    ax2.grid(True, alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_covariance_and_odd_n_obstruction.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig1_covariance_and_odd_n_obstruction.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85))

    # Panel (a): Discharged constructive spectral gap (1 - r) vs spatial coupling g in [1, 3]
    gs = np.linspace(1.0, 3.0, 100)
    gap_ex, gap_doeb, gap_harn = [], [], []
    for g in gs:
        _, _, _, _, r_ex, a_ex, rest = coupled_l2_spectrum(3.0, 1.0, float(g))
        gap_ex.append(1.0 - r_ex)
        gap_doeb.append(a_ex)
        gap_harn.append(float(rest[0]))

    ax1.semilogy(gs, gap_ex, color="#1f77b4", lw=2.0, label=r"Exact parity spectral gap $1 - r_{\mathrm{exact}}$")
    ax1.semilogy(gs, gap_doeb, color="#2ca02c", ls="--", lw=1.8, label=r"Constructive Doeblin–Schur gap $\alpha_{\mathrm{opt}}$")
    ax1.semilogy(gs, gap_harn, color="#d62728", ls="-.", lw=1.8, label=r"Parameter-free Harnack gap $(m_{\min}/M_{\max})^2$")
    ax1.scatter([1.0, 2.0], [0.5, 1.0 - 0.7816964], color="#1f77b4", s=24, zorder=5)
    ax1.set_xlim(1.0, 3.0)
    ax1.set_ylim(1e-6, 1.5)
    ax1.set_xlabel(r"Spatial coupling weight $g = e^{\gamma}$ ($L=2,\, a=3,\, b=1$)")
    ax1.set_ylabel(r"Spectral gap lower bound $1 - r$ (log scale)")
    ax1.set_title(r"(a) Discharged Constructive Gaps vs. Spatial Coupling")
    ax1.legend(loc="lower left", framealpha=0.92, fontsize=7.0)
    ax1.grid(True, alpha=0.25)

    # Panel (b): Normalized eigenvalue spectrum at decoupled g=1 vs coupled g=2 (a=3, b=1, L=2)
    labels = [r"$\lambda_0/\lambda_0$ (Even)", r"$\lambda_{e,-}/\lambda_0$ (Even)", r"$\lambda_{o,1}/\lambda_0$ (Odd)", r"$\lambda_{o,2}/\lambda_0$ (Odd)"]
    _, re1, ro11, ro12, _, _, _ = coupled_l2_spectrum(3.0, 1.0, 1.0)
    _, re2, ro21, ro22, _, _, _ = coupled_l2_spectrum(3.0, 1.0, 2.0)
    x = np.arange(4)
    w = 0.34
    ax2.bar(x - w / 2, [1.0, re1, ro11, ro12], width=w, color="#1f77b4", label=r"Decoupled $g = 1$ ($\tanh\beta = 0.5$)")
    ax2.bar(x + w / 2, [1.0, re2, ro21, ro22], width=w, color="#ff7f0e", label=r"Coupled $g = 2$ ($r_{\mathrm{exact}} \approx 0.7817$)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=7.8)
    ax2.set_ylim(0.0, 1.18)
    ax2.set_ylabel(r"Normalized eigenvalue $\mu_k / \lambda_0$")
    ax2.set_title(r"(b) $\mathbb{Z}_2$-Parity Block Spectrum ($L=2,\, a=3,\, b=1$)")
    ax2.legend(loc="upper right", framealpha=0.92, fontsize=7.4)
    ax2.grid(True, axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_constructive_gaps_and_parity_spectrum.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig2_constructive_gaps_and_parity_spectrum.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("T18_FIGURES_OK")
