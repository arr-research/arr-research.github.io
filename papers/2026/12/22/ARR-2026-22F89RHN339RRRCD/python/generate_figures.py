"""Generate publication-grade vector PDF figures for Cycle 08."""
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.labelsize": 10.5,
    "axes.titlesize": 11,
    "legend.fontsize": 8.5,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "figure.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})

OUT = pathlib.Path(__file__).resolve().parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), gridspec_kw={"wspace": 0.28})

    ds = np.arange(2, 11)
    k_herm = 0.5 + 1.0 / ds
    k_ppt  = 0.5 + 1.0 / (ds + 1.0)
    k_cb   = 0.5 + 1.0 / (ds * ds)
    k_mwz  = 0.5 + 1.0 / (ds * ds + 1.0)

    ax1.plot(ds, k_herm, "o-", color="#1b4f72", lw=2.0, ms=5.5, label=r"Single-system $\kappa_{\mathrm{BE}}^{\mathrm{Herm}} = \frac{1}{2}+\frac{1}{d}$ ($= \kappa_{\mathrm{CM}}$ at $d=2$)")
    ax1.plot(ds, k_ppt,  "s-", color="#117864", lw=2.0, ms=5.5, label=r"Exact $\kappa_{\mathrm{CM}}^{\mathrm{PPT}}=\kappa_{\mathrm{CM}}^{\mathrm{sep}}=\kappa_{\mathrm{CM}}^{\mathrm{CQ}} = \frac{1}{2}+\frac{1}{d+1}$")
    ax1.plot(ds, k_cb,   "D-", color="#b03a2e", lw=2.2, ms=5.5, label=r"Exact complete $\kappa_{\mathrm{CM}}^{\mathrm{cb}} = \frac{1}{2}+\frac{1}{d^2}$ (Thm. 3.3)")
    ax1.plot(ds, k_mwz,  "^--", color="#7d3c98", lw=1.6, ms=5.0, label=r"MWZ24 complete intertwining $\frac{1}{2}+\frac{1}{d^2+1}$")
    ax1.axhline(0.5, color="#555555", ls=":", lw=1.3, label=r"Asymptotic limit $\frac{1}{2}$ (CM17 / WZ21)")

    ax1.fill_between(ds, k_cb, k_ppt, color="#e74c3c", alpha=0.10, label="NPT-only entanglement drop")
    ax1.fill_between(ds, k_mwz, k_cb, color="#8e44ad", alpha=0.14)

    ax1.annotate(r"CQ drop" + "\n" + r"$1 \to \frac{5}{6}$", xy=(2.02, 0.835), xytext=(2.18, 0.90),
                 arrowprops=dict(arrowstyle="->", color="#117864", lw=1.1), fontsize=7.8, color="#117864", fontweight="bold")
    ax1.annotate(r"Qubit exact $\frac{3}{4} > \frac{7}{10}$", xy=(2.05, 0.742), xytext=(2.15, 0.515),
                 arrowprops=dict(arrowstyle="->", color="#b03a2e", lw=1.1), fontsize=7.9, color="#b03a2e", fontweight="bold")

    ax1.set_xlabel(r"Hilbert space dimension $d$")
    ax1.set_ylabel(r"Entropic Ricci curvature $\kappa$")
    ax1.set_title(r"(a) Exact 5-Tier Curvature Ladder of $\mathcal{L}_{\mathrm{dep}}^{(d)}$")
    ax1.set_xticks(ds)
    ax1.set_ylim(0.47, 1.04)
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.95, fontsize=7.6)

    # Panel (b): Sharpened CMLSI lower bounds 2*kappa for d = 2, 3, 4, 5
    ds_bar = np.array([2, 3, 4, 5])
    x = np.arange(len(ds_bar))
    w = 0.25
    b_base = np.ones_like(ds_bar, dtype=float)
    b_mwz  = 1.0 + 2.0 / (ds_bar**2 + 1.0)
    b_new  = 1.0 + 2.0 / (ds_bar**2)

    r1 = ax2.bar(x - w, b_base, width=w, color="#95a5a6", edgecolor="#2c3e50", lw=0.7, label=r"Classic CM17/WZ21 ($\alpha \geq 1$)")
    r2 = ax2.bar(x,     b_mwz,  width=w, color="#8e44ad", edgecolor="#2c3e50", lw=0.7, label=r"MWZ24 intertwining ($1 + \frac{2}{d^2+1}$)")
    r3 = ax2.bar(x + w, b_new,  width=w, color="#c0392b", edgecolor="#2c3e50", lw=0.7, label=r"Exact $\kappa_{\mathrm{CM}}^{\mathrm{cb}}$ (Thm. 3.3: $1 + \frac{2}{d^2}$)")

    for idx, (rect2, val2, rect3, val3) in enumerate(zip(r2, b_mwz, r3, b_new)):
        ax2.text(rect2.get_x() + rect2.get_width()*0.42, val2 + 0.012, f"{val2:.3f}", ha="right", va="bottom", fontsize=7.2, color="#5b2c6f")
        ax2.text(rect3.get_x() + rect3.get_width()*0.58, val3 + 0.012, f"{val3:.3f}", ha="left", va="bottom", fontsize=7.5, color="#922b21", fontweight="bold")

    ax2.set_xticks(x)
    ax2.set_xticklabels([f"$d={d}$" for d in ds_bar])
    ax2.set_ylabel(r"Certified $\mathrm{CMLSI}(\mathcal{L}_{\mathrm{dep}}^{(d)})$ lower bound")
    ax2.set_title(r"(b) Sharpened Complete MLSI Constants $1 + 2/d^2$")
    ax2.set_xlim(-0.55, 3.72)
    ax2.set_ylim(0.85, 1.62)
    ax2.grid(True, axis="y", alpha=0.25)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.95, fontsize=8.0)

    fig.savefig(OUT / "fig1_depolarizing_curvature_ladder.pdf")
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), gridspec_kw={"wspace": 0.28})

    # Panel (a): Conserved-weight boundary linearization convergence on qubit depolarizing (exact analytic curves!)
    def L_mean(a, b):
        return (a - b) / (np.log(a) - np.log(b))

    ws = np.logspace(-24, -1.5, 220)
    # 1. CQ zero-entanglement witness on d=2: rho0 = w*(I/2), rho1 = (1-w)*diag(1-eps, eps), eps = 1e-4, X = |0><1|
    eps = 1e-4
    r_cq = []
    for w in ws:
        a = w * 0.5
        b0 = (1.0 - w) * (1.0 - eps)
        b1 = (1.0 - w) * eps
        # A(p) = 0.5*Lambda(a, b0) + 0.25*(Lambda(a, b1) + Lambda(a, b0)) = 0.75*Lambda(a, b0) + 0.25*Lambda(a, b1)
        # Wait: exact derivative wrt s along dp/ds = 0.5 - p (so db0/ds = (1-w)*(0.5 - (1-eps)), db1/ds = (1-w)*(0.5 - eps))
        def A_cq(q0, q1):
            return 0.75 * L_mean(a, (1.0 - w) * q0) + 0.25 * L_mean(a, (1.0 - w) * q1)
        h = 1e-7 * eps
        dq0 = 0.5 - (1.0 - eps)
        dq1 = 0.5 - eps
        A0 = A_cq(1.0 - eps, eps)
        dA = (A_cq(1.0 - eps + h * dq0, eps + h * dq1) - A_cq(1.0 - eps - h * dq0, eps - h * dq1)) / (2 * h)
        r_cq.append(1.0 + 0.5 * dA / A0)

    # 2. Entangled singlet witness on d=2: rho0 = w*(I/4), rho1 = (1-w)*((1-eps)|Psi-><Psi-| + eps I/4)
    # Exact spectrum of sigma1: l_hi = 1 - 3*eps/4 (mult 1), l_lo = eps/4 (mult 3); L(sigma1) = I/4 - sigma1!
    # For X = SWAP - I/2: 2*Gamma_1(X, X) = 3*|Psi-><Psi-| + (3/4)*(I - |Psi-><Psi-|)... check exact weights:
    # At |Psi->: <Psi-|2*Gamma_1|Psi-> = 3; at each triplet |t_j>: <t_j|2*Gamma_1|t_j> = 3/4 + 1/4 = 1!
    # Therefore exact bimodule A(w) = 3 * Lambda(w/4, (1-w)*l_hi) + 3 * Lambda(w/4, (1-w)*l_lo)!
    r_cb = []
    l_hi = 1.0 - 0.75 * eps
    l_lo = 0.25 * eps
    for w in ws:
        a = w * 0.25
        def A_cb(qh, ql):
            return 3.0 * L_mean(a, (1.0 - w) * qh) + 3.0 * L_mean(a, (1.0 - w) * ql)
        h = 1e-7 * eps
        dqh = 0.25 - l_hi
        dql = 0.25 - l_lo
        A0 = A_cb(l_hi, l_lo)
        dA = (A_cb(l_hi + h * dqh, l_lo + h * dql) - A_cb(l_hi - h * dqh, l_lo - h * dql)) / (2 * h)
        r_cb.append(1.0 + 0.5 * dA / A0)

    logw = -np.log10(ws)
    ax1.plot(logw, r_cq, color="#117864", lw=2.2, label=r"Zero-entanglement CQ $\rho_w^{\mathrm{CQ}} \to \frac{5}{6}$")
    ax1.plot(logw, r_cb, color="#b03a2e", lw=2.2, label=r"Entangled singlet $\rho_w^{\mathrm{cb}} \to \frac{3}{4}$")
    ax1.axhline(1.0, color="#1b4f72", ls=":", lw=1.4, label=r"Single-qubit $\kappa_{\mathrm{CM}}(\mathcal{L}_{\mathrm{dep}}^{(2)}) = 1$")
    ax1.axhline(5.0/6.0, color="#117864", ls="--", lw=1.2)
    ax1.axhline(0.75, color="#b03a2e", ls="--", lw=1.2)
    ax1.axhline(0.70, color="#7d3c98", ls="-.", lw=1.2, label=r"MWZ24 complete intertwining $\frac{7}{10}$")

    ax1.set_xlabel(r"Conserved-weight exponent $-\log_{10}(w)$")
    ax1.set_ylabel(r"Nonlinear Hessian ratio $\mathrm{Hess}_{\mathrm{CM}} / \mathcal{A}$")
    ax1.set_title(r"(a) Boundary Linearization on Qubit Depolarizing ($\varepsilon = 10^{-4}$)")
    ax1.set_xlim(1.5, 24)
    ax1.set_ylim(0.68, 1.15)
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.95, fontsize=7.8)

    # Panel (b): Non-tracial Gibbs depolarizing L_sigma on qubits (p_min in (0, 1/2])
    pm = np.linspace(0.002, 0.5, 400)
    k_ppt_g = 0.5 + pm / (1.0 + pm)
    k_cb_g  = 0.5 + 1.0 / (1.0 / pm + 1.0 / (1.0 - pm))  # = 0.5 + pm*(1-pm)
    k_mwz_g = 0.5 + (pm / 2.0) / (1.0 + pm / 2.0)  # complete Pimsner-Popa C_cb = p_min/d

    ax2.plot(pm, k_ppt_g, color="#117864", lw=2.2, label=r"Exact $\kappa_{\mathrm{BE}}^{\mathrm{PPT}} = \kappa_{\mathrm{BE}}^{\mathrm{sep}} = \frac{1}{2}+\frac{p_{\min}}{1+p_{\min}}$")
    ax2.plot(pm, k_cb_g,  color="#b03a2e", lw=2.2, label=r"Exact $\kappa_{\mathrm{BE}}^{\mathrm{cb}} = \frac{1}{2}+\frac{1}{\mathrm{Tr}(\sigma^{-1})} = \frac{1}{2}+p_{\min}(1-p_{\min})$")
    ax2.fill_between(pm, k_cb_g, k_ppt_g, color="#e74c3c", alpha=0.14, label=r"Thermal entanglement gap (vanishes as $T \to 0$)")
    ax2.axhline(0.5, color="#555555", ls=":", lw=1.2)

    # Mark exact certified points p_min = 0.1, 0.2, 0.3, 0.5
    for p0 in [0.1, 0.2, 0.3, 0.5]:
        ax2.plot(p0, 0.5 + p0/(1+p0), "s", color="#117864", ms=5)
        ax2.plot(p0, 0.5 + p0*(1-p0), "D", color="#b03a2e", ms=5)

    ax2.annotate(r"Infinite temp. ($p_{\min}=\frac{1}{2}$):" + "\n" + r"$\frac{3}{4} < \frac{5}{6}$ (max gap $\frac{1}{12}$)",
                 xy=(0.485, 0.788), xytext=(0.245, 0.625),
                 arrowprops=dict(arrowstyle="->", color="#2c3e50", lw=1.0), fontsize=7.9, color="#2c3e50")
    ax2.annotate(r"Thermal freezing ($T\to 0$): gap $\sim p_{\min}^3 \to 0$",
                 xy=(0.05, 0.547), xytext=(0.12, 0.52),
                 arrowprops=dict(arrowstyle="->", color="#555555", lw=1.0), fontsize=8.0, color="#555555")

    ax2.set_xlabel(r"Minimal Gibbs eigenvalue $p_{\min} = \lambda_{\min}(\sigma)$")
    ax2.set_ylabel(r"Exact Bakry–Émery curvature $\kappa(\mathcal{L}_\sigma)$")
    ax2.set_title(r"(b) Non-Tracial Qubit Gibbs Depolarizing $\mathcal{L}_\sigma$ (Thm. 4.1)")
    ax2.set_xlim(0.0, 0.52)
    ax2.set_ylim(0.49, 0.87)
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.95, fontsize=7.6)

    fig.savefig(OUT / "fig2_boundary_linearization_and_gibbs.pdf")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("GENERATED BOTH CYCLE 08 VECTOR PDF FIGURES OK")
