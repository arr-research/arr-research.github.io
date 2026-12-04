"""Generate publication-grade vector PDF figures for Cycle 04 paper."""
import math
import pathlib
import numpy as np
from scipy.linalg import eigvalsh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = pathlib.Path(__file__).resolve().parent.parent / "paper" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Serif"
plt.rcParams["mathtext.fontset"] = "dejavuserif"


def pillai(d):
    return sum(math.gcd(k, d) for k in range(1, d + 1))


def exact_S_minus_min(d):
    m = d - 1
    S = np.full((m, m), -2.0)
    for i in range(m):
        S[i, i] += 0.5 * (d + 2) + (math.gcd(i + 1, d) - 1)
        for j in range(m):
            if ((i + 1) * (j + 1)) % d == 0:
                S[i, j] += 1.0
    return float(eigvalsh(S)[0])


def fig1_heisenberg_chasm():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.5), dpi=150)

    ds = np.arange(2, 26)
    k_quantum = 0.5 * (ds + 2)
    k_lly_q = ds.astype(float)
    k_cay_be = np.array([exact_S_minus_min(int(d)) for d in ds])
    k_pillai = np.array([-1.5 * (d - 2) + 2.0 * (pillai(int(d)) - 2 * d + 1) / (d - 1) for d in ds])
    k_lly_cay = -(ds - 2).astype(float)

    primes = [d for d in ds if all(d % k != 0 for k in range(2, int(d**0.5) + 1))]
    psq = [4, 9, 25]
    semip = [6, 10, 14, 15, 21, 22]

    ax1.fill_between(ds, k_cay_be, k_quantum, color="#e0f2fe", alpha=0.45, label="Bidirectional Chasm")
    ax1.plot(ds, k_quantum, color="#0284c7", lw=2.3, label=r"Quantum $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_{\pi_d,S_{\mathrm{Weyl}}}) = \frac{d+2}{2} \leq \kappa_\theta^{\mathrm{cb}}$")
    ax1.plot(ds, k_lly_q, color="#059669", ls="--", lw=1.7, label=r"Quantum LLY $\kappa_{\mathrm{LLY}}^{\mathrm{unnorm}}(K_d \times K_d) = +d$")
    ax1.plot(ds, k_lly_cay, color="#d97706", ls="--", lw=1.7, label=r"Cayley LLY $\kappa_{\mathrm{LLY}}^{\mathrm{unnorm}} = -(d-2)$")
    ax1.plot(ds, k_pillai, color="#64748b", ls=":", lw=1.6, label=r"Universal Pillai bound $-\frac{3(d-2)}{2}+\frac{2(P(d)-2d+1)}{d-1}$")
    ax1.plot(ds, k_cay_be, color="#be123c", lw=1.8, alpha=0.75)
    ax1.scatter(primes, [-1.5 * (p - 2) for p in primes], color="#be123c", s=34, zorder=5, label=r"Primes $p$: exact $-\frac{3(p-2)}{2}$")
    ax1.scatter(psq, [exact_S_minus_min(d) for d in psq], color="#7c3aed", marker="s", s=42, zorder=6, label=r"Prime squares $p^2$ ($4, 9, 25$)")
    ax1.scatter([15], [-17.5], color="#0f172a", marker="D", s=46, zorder=7)
    ax1.annotate(r"$d=15$: exact $-35/2$", xy=(15, -17.5), xytext=(15.5, -11.5),
                 fontsize=8.5, arrowprops=dict(arrowstyle="->", color="#0f172a", lw=1.0))
    ax1.axhline(0, color="#334155", lw=0.8, alpha=0.6)
    ax1.set_xlabel(r"Heisenberg modulus $d$ in $H_3(\mathbb{Z}/d\mathbb{Z})$", fontsize=10)
    ax1.set_ylabel("Ricci Curvature", fontsize=10)
    ax1.set_title(r"(a) Bidirectional $(-\infty\;\mathrm{vs}\;+\infty)$ Chasm on $S_{\mathrm{Weyl}}$", fontsize=10.5, fontweight="bold")
    ax1.grid(True, ls=":", alpha=0.5)
    ax1.legend(fontsize=7.3, loc="lower left", framealpha=0.92)

    # Right panel: Prime expander gap p - sqrt(p) vs BE curvature -3(p-2)/2 AND S_2 stabilization
    ps_all = np.array([2, 3, 5, 7, 11, 13, 17, 19, 23], dtype=float)
    ax2.plot(ps_all, ps_all - np.sqrt(ps_all), "o-", color="#059669", lw=2.2, ms=5, label=r"Cayley spectral gap $\lambda_1 = p - \sqrt{p} \to +\infty$")
    ax2.plot(ps_all, 0.5 * (ps_all + 2), "s--", color="#0284c7", lw=2.0, ms=4.5, label=r"Symmetric block $\lambda_{\min}(S_+^{(p)}) = \frac{p+2}{2}$")
    ax2.plot(ps_all, -1.5 * (ps_all - 2), "D-", color="#be123c", lw=2.2, ms=5, label=r"Antisymmetric block $\kappa_{\mathrm{BE}} = -\frac{3(p-2)}{2} \to -\infty$")
    d_s2 = np.arange(2, 13)
    k_s2_cay = [0.0, -1.5] + [-2.0] * (len(d_s2) - 2)
    ax2.plot(d_s2, k_s2_cay, "^:", color="#d97706", lw=1.8, ms=5, label=r"Minimal $S_2$ Cayley: $0, -3/2, -2, -2,\dots$")
    ax2.axhline(0, color="#334155", lw=0.8, alpha=0.6)
    ax2.set_xlabel(r"Prime $p$ (or modulus $d$ for $S_2$)", fontsize=10)
    ax2.set_ylabel("Spectral Gap / Curvature", fontsize=10)
    ax2.set_title(r"(b) Spectral Expander Gap vs. Plunging Curvature & $S_2$ Law", fontsize=10.5, fontweight="bold")
    ax2.grid(True, ls=":", alpha=0.5)
    ax2.legend(fontsize=7.8, loc="lower left", framealpha=0.92)

    fig.tight_layout()
    fig.savefig(OUT / "fig1_heisenberg_bidirectional_chasm.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_su3_mbd():
    fig, ax = plt.subplots(figsize=(10.5, 4.6), dpi=150)

    labels = [
        r"$\Delta(27) = H_3(\mathbb{F}_3)$  ($|G|=27$, deg 4)",
        r"$\Delta(54)$  ($|G|=54$, deg 5)",
        r"Octahedral $S_4$  ($|G|=24$, deg 4)",
        r"Icosahedral $\Sigma(60)\cong A_5$  ($|G|=60$, deg 5)",
        r"Klein $\Sigma(168)\cong \mathrm{PSL}(2,7)$  ($|G|=168$, deg 5)",
        r"Hessian $\Sigma(216\times 3)$  ($|G|=648$, deg 6)",
        r"Valentiner $\Sigma(360\times 3)\cong 3\cdot A_6$  ($|G|=1080$, deg 5)",
        r"$\Sigma(36\times 3)$  [PPT Entanglement Sign-Flip]",
    ]
    cay = [-1.5, -1.5, -2.0, -2.9572, -3.0, -4.0, -3.0, -1.7656]
    cb  = [2.5,  2.5,  0.2344, 1.3045, 0.3747, 1.2272, 0.1260, -0.1714]
    y = np.arange(len(labels))[::-1]

    ax.barh(y, cay, height=0.38, color="#e11d48", alpha=0.82, label=r"Classical Cayley $\kappa_{\mathrm{BE}}(\mathrm{Cay}(G,S)) < 0$")
    cb_colors = ["#059669"] * 7 + ["#7c3aed"]
    ax.barh(y, cb, height=0.38, color=cb_colors, alpha=0.88, label=r"Certified Quantum $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_{\rho,S})$ (Exact $24\times 24$ Pencil)")

    # Plot PPT no-ancilla certified lower bounds for S_4 (>= 0.90) and Sigma(36*3) (>= 0.10)
    ax.scatter([0.90], [y[2]], color="#0284c7", marker="D", s=62, zorder=6, label=r"Certified PPT no-ancilla lower bound $\kappa_{\mathrm{BE}} \geq \kappa_{\mathrm{PPT}}$")
    ax.scatter([0.10], [y[7]], color="#0284c7", marker="D", s=62, zorder=6)
    ax.annotate(r"$\kappa_{\mathrm{BE}}\geq 9/10 > \frac{9-\sqrt{65}}{4}$", xy=(0.90, y[2]), xytext=(1.35, y[2] + 0.12),
                fontsize=8.2, color="#0369a1", arrowprops=dict(arrowstyle="->", color="#0284c7", lw=1.0))
    ax.annotate(r"Sign-flip: $\kappa_{\mathrm{BE}}\geq +1/10 > 0 > \kappa_{\mathrm{BE}}^{\mathrm{cb}}$", xy=(0.10, y[7]), xytext=(0.75, y[7] - 0.10),
                fontsize=8.2, color="#6d28d9", arrowprops=dict(arrowstyle="->", color="#6d28d9", lw=1.0))

    for yi, cv, qv in zip(y, cay, cb):
        ax.text(cv - 0.08, yi, f"{cv:+.2f}", va="center", ha="right", fontsize=8.3, color="#9f1239", fontweight="bold")
        if qv > 0:
            ax.text(qv + 0.08, yi, f"{qv:+.2f}", va="center", ha="left", fontsize=8.3, color="#065f46", fontweight="bold")

    ax.axvline(0, color="#0f172a", lw=1.1)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.0)
    ax.set_xlim(-4.75, 3.25)
    ax.set_xlabel("Bakry–Émery Ricci Curvature", fontsize=10)
    ax.set_title(r"Zero-Float Certified Curvature Chasms Across the Miller–Blichfeldt–Dickson $\mathrm{SU}(3)$ Finite Subgroups", fontsize=10.8, fontweight="bold")
    ax.grid(True, axis="x", ls=":", alpha=0.5)
    ax.legend(fontsize=8.0, loc="lower left", framealpha=0.94)

    fig.tight_layout()
    fig.savefig(OUT / "fig2_su3_mbd_chasms_and_ppt.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1_heisenberg_chasm()
    fig2_su3_mbd()
    print("Generated both vector PDF figures cleanly in", OUT)
