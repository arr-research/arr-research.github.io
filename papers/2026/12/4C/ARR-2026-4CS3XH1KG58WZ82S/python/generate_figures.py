"""
Generate publication-grade vector PDF figures for Cycle 05:
  - paper/figures/fig1_bg_sharpness_and_ancilla_drop.pdf
  - paper/figures/fig2_collapse_vs_hypocoercivity.pdf
"""
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.linalg import eigh, expm

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "legend.fontsize": 8.5,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
})

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def spin_np(d: int):
    j = (d - 1) / 2.0
    Jp = np.zeros((d, d), dtype=complex)
    for k in range(d - 1):
        m = j - (k + 1)
        Jp[k, k + 1] = np.sqrt(j * (j + 1) - m * (m + 1))
    Jm = Jp.conj().T
    return (Jp + Jm) / 2.0, (Jp - Jm) / 2.0j, np.diag([j - k for k in range(d)]).astype(complex)


def su3_adjoint_np():
    I = 1j
    lam = [
        np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=complex),
        np.array([[0, -I, 0], [I, 0, 0], [0, 0, 0]], dtype=complex),
        np.array([[1, 0, 0], [0, -1, 0], [0, 0, 0]], dtype=complex),
        np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]], dtype=complex),
        np.array([[0, 0, -I], [0, 0, 0], [I, 0, 0]], dtype=complex),
        np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex),
        np.array([[0, 0, 0], [0, 0, -I], [0, I, 0]], dtype=complex),
        np.array([[1, 0, 0], [0, 1, 0], [0, 0, -2]], dtype=complex) / np.sqrt(3.0),
    ]
    T3 = [M / 2.0 for M in lam]
    T8 = []
    for a in range(8):
        M = np.zeros((8, 8), dtype=complex)
        for b in range(8):
            for c in range(8):
                M[b, c] = 2.0 * np.trace(T3[b] @ (T3[a] @ T3[c] - T3[c] @ T3[a]))
        T8.append(M)
    return [T8[3], T8[4], T8[5], T8[6]]


def rel_ent(rho):
    N = rho.shape[0]
    w = np.maximum(eigh(rho)[0], 1e-30)
    return float(np.sum(w * (np.log(w) + np.log(N))))


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35), constrained_layout=True)

    # Panel (a): Qubit jump, universal d>=3 sharpness, kissing point & PPT ancilla drop
    nu = np.linspace(0.38, 4.5, 400)
    c_d2_cb = 2.0 - 1.0 / nu
    c_d2_sa = np.minimum(nu + 0.5, 2.0)
    c_d3_cb = 1.0 - 1.0 / nu

    ax1.plot(nu, c_d2_sa, color="#0B6E4F", lw=2.0, ls="--",
             label=r"$d=2$ qubit no-ancilla sa: $\min(\nu+\frac{1}{2}, 2)$")
    ax1.plot(nu, c_d2_cb, color="#1B998B", lw=2.2,
             label=r"$d=2$ qubit complete: $2 - 1/\nu$")
    ax1.plot(nu, c_d3_cb, color="#1D3557", lw=2.4,
             label=r"All $d \geq 3$ complete (exact): $1 - 1/\nu$")

    # Certified PPT lower bounds at d=3 (both sides of nu=1!)
    ppt_nu = np.array([0.5, 2.0, 4.0])
    ppt_c  = np.array([-7.0 / 8.0, 11.0 / 20.0, 4.0 / 5.0])
    cb_at_ppt = 1.0 - 1.0 / ppt_nu
    for x, y_p, y_cb in zip(ppt_nu, ppt_c, cb_at_ppt):
        ax1.plot([x, x], [y_cb, y_p], color="#E63946", lw=2.2, zorder=4)
    ax1.scatter(ppt_nu, ppt_c, color="#E63946", s=55, zorder=5,
                label=r"$d=3$ certified $\mathbb{Q}(i)$ PPT drop ($c_{\mathrm{BG}}^{(m=1)} \geq c_{\mathrm{PPT}}$)")

    # Exact kissing point at nu=1, c=0
    ax1.scatter([1.0], [0.0], color="#F4A261", edgecolor="#1D3557", s=85, marker="D", zorder=6,
                label=r"$d=3$ kissing point $(\nu=1, c=0)$")
    ax1.annotate(r"Kissing point $(1,0)$" "\n" r"($X_{\mathrm{kiss}}$ no-ancilla)",
                 xy=(1.0, 0.0), xytext=(1.35, -0.58),
                 arrowprops=dict(arrowstyle="->", color="#444444", lw=1.0),
                 fontsize=8.2, bbox=dict(boxstyle="round,pad=0.25", fc="#FFF8EE", ec="#F4A261"))
    ax1.annotate(r"PPT drop $+\frac{1}{20}$", xy=(2.0, 0.55), xytext=(2.25, 0.22),
                 arrowprops=dict(arrowstyle="->", color="#E63946", lw=1.0),
                 fontsize=8.0, color="#B2182B")
    ax1.annotate(r"PPT drop $+\frac{1}{8}$", xy=(0.5, -0.875), xytext=(0.68, -1.25),
                 arrowprops=dict(arrowstyle="->", color="#E63946", lw=1.0),
                 fontsize=8.0, color="#B2182B")

    ax1.axhline(0.0, color="#999999", lw=0.8, ls=":")
    ax1.set_xlim(0.35, 4.55)
    ax1.set_ylim(-1.65, 2.25)
    ax1.set_xlabel(r"Vertical weight $\nu > 0$")
    ax1.set_ylabel(r"Horizontal curvature threshold $c_{\mathrm{BG}}(\nu)$")
    ax1.set_title(r"(a) Spin-$j$ Baudoin–Garofalo Curve: Qubit Jump & $d\geq 3$ Sharpness")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92)
    ax1.grid(alpha=0.22)

    # Panel (b): Optimal Hypocoercive Decay Rate across the 3 infinite families
    n_so = np.arange(2, 11)
    g_so = (n_so - 1.0) / (2.0 * n_so - 1.0)
    n_cp = np.arange(1, 11)
    g_cp_single = (n_cp + 1.0) / (2.0 * n_cp + 3.0)
    g_cp_multi  = (n_cp + 1.0) / (2.0 * n_cp + 1.0)
    g_cp_single[0] = 2.0 / 3.0  # n=1 has single ideal u(1)
    n_su = np.arange(2, 11)
    g_su = n_su * (n_su + 2.0) / (5.0 * n_su + 2.0)

    ax2.plot(n_su, g_su, "o-", color="#7B2CBF", lw=2.2, ms=5.5,
             label=r"$\mathrm{SU}(n)/\mathrm{SO}(n)$: $\gamma^* = \frac{n(n+2)}{5n+2} \to +\infty$")
    ax2.plot(n_cp, g_cp_multi, "s-", color="#E63946", lw=2.2, ms=5.5,
             label=r"$\mathbb{CP}^n$ multi-weight: $\gamma_{\mathrm{multi}}^* = \frac{n+1}{2n+1}$")
    ax2.plot(n_cp[1:], g_cp_single[1:], "s--", color="#F4A261", lw=1.8, ms=4.8,
             label=r"$\mathbb{CP}^n$ single-weight: $\gamma^* = \frac{n+1}{2n+3}$")
    ax2.plot(n_so, g_so, "^-", color="#1D3557", lw=2.0, ms=5.5,
             label=r"$S^n = \mathrm{SO}(n+1)/\mathrm{SO}(n)$: $\gamma^* = \frac{n-1}{2n-1}$")

    ax2.annotate(r"$\mathbb{CP}^2$: $+40\%$ gain" "\n" r"($3/7 \to 3/5$)",
                 xy=(2, 0.60), xytext=(3.1, 0.88),
                 arrowprops=dict(arrowstyle="->", color="#E63946", lw=1.0),
                 fontsize=8.3, color="#B2182B",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec="#E63946"))
    ax2.axhline(0.5, color="#777777", lw=0.9, ls=":", label=r"Asymptotic limit $1/2$ ($S^n, \mathbb{CP}^n$)")
    ax2.set_xlim(0.7, 10.3)
    ax2.set_ylim(0.2, 2.75)
    ax2.set_xlabel(r"Rank / dimension index $n$")
    ax2.set_ylabel(r"Dimension-free hypocoercive rate $\gamma^*$")
    ax2.set_title(r"(b) Universal Compact Symmetric-Space Hypocoercive Rates")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax2.grid(alpha=0.22)

    out1 = FIG_DIR / "fig1_bg_sharpness_and_ancilla_drop.pdf"
    fig.savefig(out1)
    plt.close(fig)
    print("Saved", out1)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35), constrained_layout=True)

    # Panel (a): Exact Depth-3 Krylov collapse vs Baudoin-Garofalo positive floor
    t_vals = np.linspace(0.0, 5.0, 200)
    su3_ratio = 2.0 - 6.0 * t_vals
    spin2_ratio = (46.0 - 4.0 * np.sqrt(6.0) * t_vals) / 5.0

    ax1.plot(t_vals, su3_ratio, color="#D62828", lw=2.3,
             label=r"$\mathrm{SU}(3)/\mathrm{U}(2)$ $\mathrm{Adj}(\mathbf{8})$: $\frac{\Gamma_2}{\Gamma} = 2 - 6t \to -\infty$")
    ax1.plot(t_vals, spin2_ratio, color="#1D3557", lw=2.1, ls="-.",
             label=r"$\mathrm{SU}(2)/\mathrm{U}(1)$ Spin-$2$ ($d=5$): $\frac{46 - 4\sqrt{6}t}{5} \to -\infty$")
    ax1.axhline(0.0, color="#666666", lw=0.9, ls=":")
    ax1.axhspan(0.0, 1.5, color="#2A9D8F", alpha=0.14,
                label=r"Positive Baudoin–Garofalo $\mathrm{CD}_\theta^{\mathrm{cb}}$ regime ($\gamma^* > 0$)")
    ax1.axhline(0.60, color="#2A9D8F", lw=1.6, ls="--")
    ax1.text(2.15, 4.2, r"$\mathrm{CD}_\theta^{\mathrm{cb}}$ restores $\gamma^* = \frac{2}{3}$ ($\mathrm{SU}(2)/\mathrm{U}(1)$), $\frac{3}{5}$ ($\mathbb{CP}^2$)",
             fontsize=8.0, color="#0B6E4F",
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#2A9D8F", alpha=0.92))

    ax1.set_xlim(0.0, 5.0)
    ax1.set_ylim(-28.0, 11.5)
    ax1.set_xlabel(r"Depth-3 Krylov witness amplitude $t$")
    ax1.set_ylabel(r"Pointwise Bakry–Émery ratio $\langle\psi|\Gamma_2|\psi\rangle/\langle\psi|\Gamma|\psi\rangle$")
    ax1.set_title(r"(a) Depth-3 Curvature Collapse to $-\infty$ vs. $\mathrm{CD}_\theta^{\mathrm{cb}}$ Recovery")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.93)
    ax1.grid(alpha=0.22)

    # Panel (b): Literal relative-entropy decay vs dimension-free hypocoercive envelope
    ts = np.linspace(0.0, 6.0, 120)

    # Spin-2 (d=5)
    Jx5, _, Jz5 = spin_np(5)
    I5 = np.eye(5, dtype=complex)
    L5 = -(np.kron(Jx5, I5) - np.kron(I5, Jx5.T)) @ (np.kron(Jx5, I5) - np.kron(I5, Jx5.T)) \
         -(np.kron(Jz5, I5) - np.kron(I5, Jz5.T)) @ (np.kron(Jz5, I5) - np.kron(I5, Jz5.T))
    psi5 = np.zeros((5, 1), dtype=complex); psi5[2, 0] = 1.0
    rho5 = 0.999 * (psi5 @ psi5.conj().T) + 0.001 * I5 / 5.0
    D5_0 = rel_ent(rho5)
    D5 = [rel_ent(0.5 * ((expm(t * L5) @ rho5.reshape(-1)).reshape(5, 5)
                         + (expm(t * L5) @ rho5.reshape(-1)).reshape(5, 5).conj().T)) / D5_0 for t in ts]

    # SU(3)/U(2) Adjoint (d=8)
    H8 = su3_adjoint_np()
    I8 = np.eye(8, dtype=complex)
    L8 = np.zeros((64, 64), dtype=complex)
    for H in H8:
        adH = np.kron(H, I8) - np.kron(I8, H.T)
        L8 -= adH @ adH
    psi8 = np.zeros((8, 1), dtype=complex); psi8[3, 0] = 1.0
    rho8 = 0.999 * (psi8 @ psi8.conj().T) + 0.001 * I8 / 8.0
    D8_0 = rel_ent(rho8)
    D8 = [rel_ent(0.5 * ((expm(t * L8) @ rho8.reshape(-1)).reshape(8, 8)
                         + (expm(t * L8) @ rho8.reshape(-1)).reshape(8, 8).conj().T)) / D8_0 for t in ts]

    env_s2 = 2.5 * np.exp(2.0) * np.exp(-(2.0 / 3.0) * ts)
    env_cp2 = 4.5 * np.exp(2.0) * np.exp(-(3.0 / 5.0) * ts)

    ax2.semilogy(ts, env_cp2, color="#D62828", lw=1.7, ls="--",
                 label=r"$\mathbb{CP}^2$ envelope: $\frac{9}{2}e^2 e^{-(3/5)t}$ (all irreps, all $m$)")
    ax2.semilogy(ts, env_s2, color="#1D3557", lw=1.7, ls="--",
                 label=r"$\mathrm{SU}(2)/\mathrm{U}(1)$ ($S^2$) envelope: $\frac{5}{2}e^2 e^{-(2/3)t}$ (all $d\geq 2$, all $m$)")
    ax2.semilogy(ts, D8, color="#D62828", lw=2.3,
                 label=r"Exact $D(P_t\rho_8\|\tau)/D_0$ on collapsing $\mathrm{Adj}(\mathbf{8})$")
    ax2.semilogy(ts, D5, color="#1D3557", lw=2.3,
                 label=r"Exact $D(P_t\rho_5\|\tau)/D_0$ on collapsing Spin-$2$ ($d=5$)")

    ax2.set_xlim(0.0, 6.0)
    ax2.set_ylim(1e-11, 1e2)
    ax2.set_xlabel(r"Evolution time $t$")
    ax2.set_ylabel(r"Normalized relative entropy $D(P_t\rho\|\tau)/D(\rho\|\tau)$")
    ax2.set_title(r"(b) Dimension-Free Quantum Sub-Riemannian Hypocoercivity")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.93)
    ax2.grid(alpha=0.22, which="both")

    out2 = FIG_DIR / "fig2_collapse_vs_hypocoercivity.pdf"
    fig.savefig(out2)
    plt.close(fig)
    print("Saved", out2)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
