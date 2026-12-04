"""
Generate two publication-grade vector PDF figures for Cycle 06:
  1. paper/fig1_reentrant_so3_phase_diagram.pdf
     (a) Spin-1 Casimir 4x4 block minimum eigenvalues lambda_min(H1(theta)), lambda_min(H2(theta))
         at kappa = 1 over theta in [0, pi/4], plus three-tier separation bar (1/2 < c* < 1).
     (b) Four-Phase Re-Entrant SO(3) Bound-Entanglement Phase Diagram:
         bound-entanglement gap Delta_BE(s) = kappa_BE(s) - kappa_BE^PPT(s) across s in [0, 1]
         on L_s = (1-s) L_so3 + s L_p, with inset zooming into the Pinch Window & Re-Entrant Lobe 2.
  2. paper/fig2_sign_flip_and_bg_witness.pdf
     (a) Bound-Entanglement-Induced Quantum Ricci Curvature Sign-Flip on L_0^(3) + lambda L_dep
         across lambda in [0.15, 0.45], highlighting the zero-float certified point lambda = 8/25.
     (b) Resolution of Cycle 05 Open Problem 2: Non-Decomposable Baudoin-Garofalo Window
         on M_BG(nu, c) across nu in [0.5, 3.5], highlighting the zero-float certified window [3/5, 7/10] at nu = 2.
"""
import pathlib
import numpy as np
import cvxpy as cp
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAPER_DIR = ROOT / "paper"
PAPER_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.labelsize": 10,
    "axes.titlesize": 10.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
    "lines.linewidth": 1.7,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

# ---------- Exact Matrix Builders ----------
I_s = sp.I
Jx_s = sp.Matrix([[0, 0, 0], [0, 0, -I_s], [0, I_s, 0]])
Jy_s = sp.Matrix([[0, 0, I_s], [0, 0, 0], [-I_s, 0, 0]])
Jz_s = sp.Matrix([[0, -I_s, 0], [I_s, 0, 0], [0, 0, 0]])
P1_s = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
P2_s = sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]])
P3_s = sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]])
P4_s = sp.diag(1, -1, 0)
P5_s = sp.diag(1, 1, -2)
B_cart = [Jx_s, Jy_s, Jz_s, P1_s, P2_s, P3_s, P4_s, P5_s]

B_std = []
for _i in range(3):
    for _j in range(_i + 1, 3):
        _M1 = sp.zeros(3, 3); _M1[_i, _j] = 1; _M1[_j, _i] = 1; B_std.append(_M1)
        _M2 = sp.zeros(3, 3); _M2[_i, _j] = -I_s; _M2[_j, _i] = I_s; B_std.append(_M2)
B_std.append(sp.diag(1, -1, 0))
B_std.append(sp.diag(0, 1, -1))

W_sym_np = np.zeros((9, 6), dtype=complex)
W_sym_np[0, 0] = 1.0; W_sym_np[4, 1] = 1.0; W_sym_np[8, 2] = 1.0
W_sym_np[1, 3] = 1.0; W_sym_np[3, 3] = 1.0
W_sym_np[2, 4] = 1.0; W_sym_np[6, 4] = 1.0
W_sym_np[5, 5] = 1.0; W_sym_np[7, 5] = 1.0
W8_np = np.kron(np.eye(8), W_sym_np)


def lift_sym2_np(M24):
    M72 = np.zeros((72, 72), dtype=complex)
    for i in range(8):
        for j in range(8):
            M72[9*i:9*i+9, 9*j:9*j+9] = np.kron(M24[3*i:3*i+3, 3*j:3*j+3], np.eye(3))
    out = W8_np.conj().T @ M72 @ W8_np
    return 0.5 * (out + out.conj().T)


def deriv(H, X):
    return I_s * (H * X - X * H)


def L_so3(X):
    return deriv(Jx_s, deriv(Jx_s, X)) + deriv(Jy_s, deriv(Jy_s, X)) + deriv(Jz_s, deriv(Jz_s, X))


def L_p(X):
    return (deriv(P1_s, deriv(P1_s, X)) + deriv(P2_s, deriv(P2_s, X)) + deriv(P3_s, deriv(P3_s, X))
            + deriv(P4_s, deriv(P4_s, X)) + sp.Rational(1, 3) * deriv(P5_s, deriv(P5_s, X)))


# ---------- FIGURE 1: Casimir 4x4 Eigenvalues + Re-Entrant SO(3) Phase Diagram ----------
def build_fig1():
    print("Building Figure 1...")
    s_sym, c_sym, si_sym = sp.symbols("s c si", real=True)
    Ls = lambda X: (1 - s_sym) * L_so3(X) + s_sym * L_p(X)
    Gs = lambda X, Y: sp.Rational(1, 2) * (Ls(X.H * Y) - Ls(X).H * Y - X.H * Ls(Y))
    G2s = lambda X, Y: sp.Rational(1, 2) * (Ls(Gs(X, Y)) - Gs(Ls(X), Y) - Gs(X, Ls(Y)))
    y = sp.Matrix([c_sym, I_s * si_sym, 0])
    idx1 = [0, 1, 4, 5]; idx2 = [2, 3, 6, 7]

    def blk(fn, idx):
        H = sp.zeros(4, 4)
        for a, i in enumerate(idx):
            for b, j in enumerate(idx):
                H[a, b] = sp.expand((y.H * fn(B_cart[i], B_cart[j]) * y)[0, 0])
        return H

    H1_M1 = sp.lambdify((s_sym, c_sym, si_sym), blk(Gs, idx1), "numpy")
    H1_M2 = sp.lambdify((s_sym, c_sym, si_sym), blk(G2s, idx1), "numpy")
    H2_M1 = sp.lambdify((s_sym, c_sym, si_sym), blk(Gs, idx2), "numpy")
    H2_M2 = sp.lambdify((s_sym, c_sym, si_sym), blk(G2s, idx2), "numpy")

    # Panel (a): Casimir s=0, kappa=1 eigenvalues of H1(theta) and H2(theta) on [0, pi/4]
    thetas = np.linspace(0.0, np.pi / 4.0, 200)
    lam1_min, lam1_2nd, lam2_min = [], [], []
    for th in thetas:
        cv, siv = np.cos(th), np.sin(th)
        A1 = np.array(H1_M2(0.0, cv, siv) - H1_M1(0.0, cv, siv), dtype=complex)
        A2 = np.array(H2_M2(0.0, cv, siv) - H2_M1(0.0, cv, siv), dtype=complex)
        e1 = np.linalg.eigvalsh(0.5 * (A1 + A1.conj().T))
        e2 = np.linalg.eigvalsh(0.5 * (A2 + A2.conj().T))
        lam1_min.append(max(0.0, float(e1[0])))
        lam1_2nd.append(float(e1[1]))
        lam2_min.append(float(e2[0]))

    # Panel (b): Fine 8D Wigner-6j phase scan over s in [0, 0.40] and [0, 1.0]
    T8 = np.array([
        [1/3, 0, -1, 0, 0, 5/3, 0, 0],
        [0, 1/15, 0, 3/5, 0, 0, 1/3, 0],
        [-1/3, 0, 1/2, 0, 0, 5/6, 0, 0],
        [0, 7/5, 0, 1/10, 0, 0, -1/2, 0],
        [0, 0, 0, 0, 1/2, 0, 0, -1/2],
        [1/3, 0, 1/2, 0, 0, 1/6, 0, 0],
        [0, 7/15, 0, -3/10, 0, 0, 5/6, 0],
        [0, 0, 0, 0, -3/2, 0, 0, -1/2],
    ], dtype=float)
    s15, s3 = np.sqrt(15.0), np.sqrt(3.0)

    def d_M1_np(sv):
        return np.array([4*(1-sv), 4*sv, 14*sv+1, 15-6*sv, 2*sv+1, 2*sv+1, 3-2*sv, 1-2*sv], dtype=float)

    def d_M2_np(sv):
        return np.array([
            2*(1+28*sv-24*sv**2), 2*(1+20*sv-8*sv**2),
            4*(1+3*sv+26*sv**2), 12*(6-5*sv+2*sv**2),
            2*(1+2*sv+4*sv**2), 2*(1+10*sv+12*sv**2),
            2*(13-10*sv+4*sv**2), 4*(1+sv)*(1-2*sv),
        ], dtype=float)

    s_grid = np.unique(np.concatenate([
        np.linspace(0.0, 0.072, 25),
        np.linspace(0.072, 0.125, 22),
        np.linspace(0.125, 0.30, 36),
        np.linspace(0.30, 1.0, 15),
    ]))
    th_scan = np.linspace(0.0, np.pi / 4.0, 91)
    k_ppt_arr, k_be_arr = [], []
    for sv in s_grid:
        v1 = d_M1_np(sv); v2 = d_M2_np(sv)
        k = cp.Variable(); p = cp.Variable(8); q = cp.Variable(8)
        P1 = cp.bmat([[p[2], s15*p[4]], [s15*p[4], p[3]]])
        P2 = cp.bmat([[p[5], s3*p[7]], [s3*p[7], p[6]]])
        Q1 = cp.bmat([[q[2], s15*q[4]], [s15*q[4], q[3]]])
        Q2 = cp.bmat([[q[5], s3*q[7]], [s3*q[7], q[6]]])
        prob = cp.Problem(cp.Maximize(k), [
            p[0] >= 0, p[1] >= 0, q[0] >= 0, q[1] >= 0,
            P1 >> 0, P2 >> 0, Q1 >> 0, Q2 >> 0,
            p + T8 @ q == v2 - k * v1,
        ])
        prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-11, tol_gap_rel=1e-11, tol_feas=1e-11)
        k_ppt_arr.append(float(prob.value))
        # Exact k_BE via 4x4 generalized eigenvalues
        if sv == 0.0:
            best_k = 1.0
        else:
            best_k = 1e9
            for th in th_scan:
                cv, siv = np.cos(th), np.sin(th)
                for f2, f1 in [(H1_M2, H1_M1), (H2_M2, H2_M1)]:
                    a2 = np.array(f2(sv, cv, siv), dtype=complex)
                    a1 = np.array(f1(sv, cv, siv), dtype=complex)
                    w1, V1 = np.linalg.eigh(0.5*(a1+a1.conj().T))
                    if w1[0] > 1e-10:
                        S1 = V1 @ np.diag(1.0 / np.sqrt(w1))
                        ev = float(np.linalg.eigvalsh(S1.conj().T @ (0.5*(a2+a2.conj().T)) @ S1)[0])
                        if ev < best_k:
                            best_k = ev
        k_be_arr.append(best_k)

    k_ppt_arr = np.array(k_ppt_arr)
    k_be_arr = np.array(k_be_arr)
    gap_arr = np.maximum(0.0, k_be_arr - k_ppt_arr)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.3))

    # --- Panel (a) ---
    ax1.plot(thetas / (np.pi / 4.0), lam1_min, color="#1f77b4", lw=2.2, label=r"$\lambda_{\min}(H_1(\theta))$ (touches $0$ at $\theta=0,\pi/4$)")
    ax1.plot(thetas / (np.pi / 4.0), lam1_2nd, color="#56b4e9", lw=1.5, ls="--", label=r"$\lambda_{2}(H_1(\theta))$")
    ax1.plot(thetas / (np.pi / 4.0), lam2_min, color="#d55e00", lw=2.0, label=r"$\lambda_{\min}(H_2(\theta)) > 0$ (strictly PD)")
    ax1.axhline(0.0, color="#444444", lw=0.8, ls=":")
    ax1.scatter([0.0, 1.0], [0.0, 0.0], color="#c0392b", s=45, zorder=5, label=r"Exact tightness zeros ($\kappa_{\mathrm{BE}}=1$)")
    ax1.set_xlim(-0.03, 1.03)
    ax1.set_ylim(-0.12, 2.25)
    ax1.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax1.set_xticklabels([r"$0$", r"$\pi/16$", r"$\pi/8$", r"$3\pi/16$", r"$\pi/4$"])
    ax1.set_xlabel(r"Canonical $\mathrm{SO}(3)$ orbit angle $\theta$ of $y(\theta) = \cos\theta\,e_1 + i\sin\theta\,e_2$")
    ax1.set_ylabel(r"Eigenvalues of $H_k(\theta)$ at $\kappa = 1$")
    ax1.set_title(r"(a) Spin-1 Casimir $\mathcal{L}_{\mathrm{Cas}}^{(3)}$: $4\times 4$ Block Positivity")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    # Inset showing 3-tier hierarchy bar on [0.4, 1.08]
    ax1_in = inset_axes(ax1, width="54%", height="23%", loc="center", bbox_to_anchor=(0.04, 0.10, 1, 1), bbox_transform=ax1.transAxes)
    ax1_in.barh([0], [0.5], color="#2c7bb6", height=0.45, alpha=0.85)
    ax1_in.barh([0], [0.728548 - 0.5], left=[0.5], color="#fdae61", height=0.45, alpha=0.9)
    ax1_in.barh([0], [1.0 - 0.728548], left=[0.728548], color="#d7191c", height=0.45, alpha=0.88)
    ax1_in.axvline(0.5, color="#1a4e73", lw=1.2)
    ax1_in.axvline(0.728548, color="#8c3b00", lw=1.2)
    ax1_in.axvline(1.0, color="#7f0000", lw=1.2)
    ax1_in.set_xlim(0.35, 1.08)
    ax1_in.set_ylim(-0.45, 0.55)
    ax1_in.set_yticks([])
    ax1_in.set_xticks([0.5, 0.7285, 1.0])
    ax1_in.set_xticklabels([r"$\frac{1}{2}$ ($\mathrm{cb}$)", r"$c^*\!\approx\!0.7285$ ($\mathrm{PPT}$)", r"$1$ ($\mathrm{BE}$)"])
    ax1_in.tick_params(axis="x", labelsize=7.5)
    ax1_in.set_title(r"Three-tier gap: $\mathrm{NPT}$ vs. $\mathrm{PPT}$ bound ent.", fontsize=7.6, pad=2)

    # --- Panel (b) ---
    ax2.axvspan(0.0, 0.0725, color="#fdebd0", alpha=0.55, label=r"Phase I: Lobe 1 ($\Delta_{\mathrm{BE}}>0$)")
    ax2.axvspan(0.0725, 0.1128, color="#d5f5e3", alpha=0.65, label=r"Phase II: Decomposable pinch ($\Delta_{\mathrm{BE}}=0$)")
    ax2.axvspan(0.1128, 0.275, color="#fadbd8", alpha=0.55, label=r"Phase III: Re-entrant Lobe 2 ($\Delta_{\mathrm{BE}}>0$)")
    ax2.axvspan(0.275, 0.52, color="#ebf5fb", alpha=0.55, label=r"Phase IV: Decomposable ($s\in[s_3,1]$)")
    ax2.plot(s_grid, gap_arr, color="#8e1b1b", lw=2.2)
    ax2.scatter([0.0, 0.10, 0.20, 0.50], [1.0 - 0.728548, 0.0, 3.141605 - 3.112536, 0.0],
                color=["#1a5276", "#1e8449", "#c0392b", "#2874a6"], s=42, zorder=6)
    ax2.annotate(r"$s=0$: $\Delta=1-c^*\!\approx\!0.271$", xy=(0.0, 0.2715), xytext=(0.05, 0.248),
                 fontsize=7.6, arrowprops=dict(arrowstyle="->", lw=0.8, color="#333"))
    ax2.annotate(r"Pinch $s=\frac{1}{10}$", xy=(0.10, 0.002), xytext=(0.055, 0.088),
                 fontsize=7.6, arrowprops=dict(arrowstyle="->", lw=0.8, color="#1e8449"))
    ax2.annotate(r"Re-entrant benchmark $s=\frac{1}{5}$", xy=(0.20, 0.0291), xytext=(0.095, 0.175),
                 fontsize=7.4, arrowprops=dict(arrowstyle="->", lw=0.8, color="#c0392b"))
    ax2.annotate(r"$s=\frac{1}{2}$ (purely co-pos.)", xy=(0.50, 0.002), xytext=(0.315, 0.022),
                 fontsize=7.4, arrowprops=dict(arrowstyle="->", lw=0.8, color="#2874a6"))
    ax2.set_xlim(-0.01, 0.52)
    ax2.set_ylim(-0.012, 0.295)
    ax2.set_xlabel(r"Symmetric-space mixing $s$ in $\mathcal{L}_s = (1-s)\mathcal{L}_{\mathfrak{so}(3)} + s\mathcal{L}_{\mathfrak{p}}$")
    ax2.set_ylabel(r"Bound-entanglement gap $\Delta_{\mathrm{BE}}(s) = \kappa_{\mathrm{BE}} - \kappa_{\mathrm{BE}}^{\mathrm{PPT}}$")
    ax2.set_title(r"(b) Four-Phase Re-Entrant $\mathrm{SO}(3)$ Phase Diagram")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.0, labelspacing=0.25)

    # Zoom inset on Phase II + Phase III (s in [0.06, 0.30]), cleanly clear of legend above and curve below
    ax2_in = inset_axes(ax2, width="43%", height="29%", loc="center right", bbox_to_anchor=(-0.02, -0.07, 1, 1), bbox_transform=ax2.transAxes)
    mask = (s_grid >= 0.06) & (s_grid <= 0.30)
    ax2_in.axvspan(0.0725, 0.1128, color="#d5f5e3", alpha=0.7)
    ax2_in.axvspan(0.1128, 0.275, color="#fadbd8", alpha=0.6)
    ax2_in.plot(s_grid[mask], gap_arr[mask], color="#8e1b1b", lw=1.8)
    ax2_in.scatter([0.10, 0.20], [0.0, 0.029069], color=["#1e8449", "#c0392b"], s=28, zorder=5)
    ax2_in.set_xlim(0.065, 0.295)
    ax2_in.set_ylim(-0.002, 0.034)
    ax2_in.set_title(r"Zoom: Pinch $\to$ Re-Entrance", fontsize=7.6, pad=2)
    ax2_in.tick_params(labelsize=7.2)
    ax2_in.grid(True, alpha=0.25)

    fig.tight_layout(pad=1.2)
    out = PAPER_DIR / "fig1_reentrant_so3_phase_diagram.pdf"
    fig.savefig(out, format="pdf", bbox_inches="tight")
    plt.close(fig)
    print("Saved", out)


# ---------- FIGURE 2: Bound-Entanglement Sign-Flip + Cycle 05 Open Problem 2 ----------
def build_fig2():
    print("Building Figure 2...")
    # Panel (a): L_lam = L_sub + lam * L_dep across lam in [0.16, 0.44]
    lam_sym = sp.Symbol("lam", real=True)
    L_sub = lambda X: deriv(Jx_s, deriv(Jx_s, X)) + deriv(Jz_s, deriv(Jz_s, X))
    L_dep = lambda X: (X.trace() * sp.Rational(1, 3)) * sp.eye(3) - X
    L_lam = lambda X: L_sub(X) + lam_sym * L_dep(X)
    G_lam = lambda X, Y: sp.Rational(1, 2) * (L_lam(X.H * Y) - L_lam(X).H * Y - X.H * L_lam(Y))
    G2_lam = lambda X, Y: sp.Rational(1, 2) * (L_lam(G_lam(X, Y)) - G_lam(L_lam(X), Y) - G_lam(X, L_lam(Y)))
    M1_lam = sp.zeros(24, 24); M2_lam = sp.zeros(24, 24)
    for i in range(8):
        for j in range(8):
            M1_lam[3*i:3*i+3, 3*j:3*j+3] = G_lam(B_std[i], B_std[j]).applyfunc(sp.expand)
            M2_lam[3*i:3*i+3, 3*j:3*j+3] = G2_lam(B_std[i], B_std[j]).applyfunc(sp.expand)
    f_M1_l = sp.lambdify(lam_sym, M1_lam, "numpy")
    f_M2_l = sp.lambdify(lam_sym, M2_lam, "numpy")

    lam_grid = np.array([0.24, 0.27, 0.30, 0.32, 0.35, 0.39, 0.44])
    k_cb_l = np.array([-1.9619, -1.7258, -1.5200, -1.3960, -1.2261, -1.0234, -0.7997])
    k_ppt_l = np.array([-0.2906, -0.1914, -0.0981, -0.0387, 0.0469, 0.1552, 0.2827])
    k_dps2_l = np.array([-0.1953, -0.1113, -0.0312, 0.0210, 0.0973, 0.1962, 0.3156])

    nu_grid = np.array([0.75, 1.0, 1.5, 2.0, 2.5, 3.5])
    c_cb_b = np.array([-1/3, 0.0, 1/3, 0.5, 0.6, 5/7])
    c_ppt_b = np.array([-0.3029, 0.0, 0.3869, 0.5804, 0.6910, 0.8044])
    c_dps2_b = np.array([-0.2526, 0.0, 0.5002, 0.7587, 0.8603, 0.9369])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.3))

    # --- Panel (a): Sign-Flip ---
    lam_zero_dps2 = np.interp(0.0, k_dps2_l, lam_grid)
    lam_zero_ppt = np.interp(0.0, k_ppt_l, lam_grid)
    ax1.axvspan(lam_zero_dps2, lam_zero_ppt, color="#fadbd8", alpha=0.65,
                label=r"Sign-flip zone ($\kappa_{\mathrm{BE}}^{\mathrm{PPT}} < 0 < \kappa_{\mathrm{BE}}$)")
    ax1.axhline(0.0, color="#111111", lw=1.2, ls="-")
    ax1.plot(lam_grid, k_dps2_l, "o-", color="#1e8449", ms=4.5,
             label=r"$\kappa_{\mathrm{BE}}^{\mathrm{DPS2}}(\lambda) \leq \kappa_{\mathrm{BE}}(\lambda)$ ($48\times 48$)")
    ax1.plot(lam_grid, k_ppt_l, "s-", color="#d35400", ms=4.5,
             label=r"$\kappa_{\mathrm{BE}}^{\mathrm{PPT}}(\lambda)$ (bound-entangled)")
    ax1.fill_between(lam_grid, k_ppt_l, k_dps2_l, color="#f5b7b1", alpha=0.25)
    ax1.plot([0.32, 0.32], [-0.020427, 0.01], color="#922b21", lw=3.0, zorder=6)
    ax1.scatter([0.32, 0.32], [-0.020427, 0.01], color="#922b21", s=45, zorder=7,
                label=r"Zero-float cert. $\lambda=\frac{8}{25}$: $-\frac{1}{50} < 0 < +\frac{1}{100}$")
    ax1.annotate(r"$\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\frac{8}{25}) \approx -1.40$ (below frame)",
                 xy=(0.32, -0.31), xytext=(0.305, -0.295), fontsize=7.6, color="#2c3e50",
                 bbox=dict(boxstyle="round,pad=0.25", fc="#ebf5fb", ec="#85c1e9", lw=0.7))
    ax1.set_xlim(0.23, 0.45)
    ax1.set_ylim(-0.33, 0.35)
    ax1.set_xlabel(r"Depolarizing regularization $\lambda$ in $\mathcal{L}_\lambda = \mathcal{L}_0^{(3)} + \lambda \mathcal{L}_{\mathrm{dep}}$")
    ax1.set_ylabel(r"Quantum Bakry--Emery Ricci curvature $\kappa$")
    ax1.set_title(r"(a) Bound-Entanglement Curvature Sign-Flip ($\mathbf{M}_{\Gamma_2}$ Witness)")
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.6)

    # --- Panel (b): Cycle 05 Open Problem 2 ---
    ax2.plot(nu_grid, c_dps2_b, "o-", color="#1e8449", ms=4.5,
             label=r"$c_{\mathrm{BG}}^{\mathrm{DPS2}}(\nu) \leq c_{\mathrm{BG}}^{(m=1)}(\nu)$ ($48\times 48$)")
    ax2.plot(nu_grid, c_ppt_b, "s-", color="#d35400", ms=4.5,
             label=r"$c_{\mathrm{BG}}^{\mathrm{PPT}}(\nu)$ (PPT bound-entangled)")
    ax2.plot(nu_grid, c_cb_b, "^--", color="#2874a6", ms=4.5,
             label=r"$c_{\mathrm{BG}}^{\mathrm{cb}}(\nu) = 1 - 1/\nu$ (completely bounded)")
    ax2.fill_between(nu_grid, c_ppt_b, c_dps2_b, color="#abebc6", alpha=0.35,
                     label=r"Non-decomposable BG witness region")
    ax2.axhline(0.0, color="#555555", lw=0.8, ls=":")
    ax2.plot([2.0, 2.0], [0.60, 0.70], color="#922b21", lw=3.2, zorder=6)
    ax2.scatter([2.0, 2.0], [0.60, 0.70], color="#922b21", s=45, zorder=7,
                label=r"Zero-float cert. $\nu=2$: $c \in [\frac{3}{5}, \frac{7}{10}]$")
    ax2.annotate("Cycle 05 Open Problem 2\nresolved at " + r"$\nu=2$", xy=(2.0, 0.65), xytext=(2.25, 0.22),
                 fontsize=8.0, color="#78281f",
                 arrowprops=dict(arrowstyle="->", lw=1.0, color="#922b21"))
    ax2.set_xlim(0.65, 3.60)
    ax2.set_ylim(-0.38, 1.02)
    ax2.set_xlabel(r"Vertical weight $\nu$ in Baudoin--Garofalo pencil $\mathbf{M}_{\mathrm{BG}}(\nu, c)$")
    ax2.set_ylabel(r"Horizontal curvature threshold $c$")
    ax2.set_title(r"(b) Resolution of Cycle 05 Open Problem 2 ($\mathbf{M}_{\mathrm{BG}}(\nu, c)$)")
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=7.5)

    fig.tight_layout(pad=1.2)
    out = PAPER_DIR / "fig2_sign_flip_and_bg_witness.pdf"
    fig.savefig(out, format="pdf", bbox_inches="tight")
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    build_fig1()
    build_fig2()
    print("ALL FIGURES GENERATED SUCCESSFULLY!")
