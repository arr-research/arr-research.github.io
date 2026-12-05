#!/usr/bin/env python3
"""
Generate publication-grade vector PDF figures for Cycle 09:
  - fig1_universal_phase_diagram.pdf
  - fig2_nontracial_and_ppt_breaking.pdf
Also exports high-DPI PNG previews into scratch/c09_figs for visual inspection.
"""
import json
import os
from fractions import Fraction
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec

HERE = os.path.dirname(os.path.abspath(__file__))
CERT_PATH = os.path.join(HERE, "..", "verify", "c09_exact_certificate.json")
PREVIEW_DIR = os.environ.get("C09_PREVIEW_DIR")
if PREVIEW_DIR:
    os.makedirs(PREVIEW_DIR, exist_ok=True)

with open(CERT_PATH, "r", encoding="utf-8") as f:
    CERT = json.load(f)

plt.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Times New Roman"],
    "mathtext.fontset": "stix",
    "axes.linewidth": 0.9,
    "axes.edgecolor": "#2c3e50",
    "xtick.color": "#2c3e50",
    "ytick.color": "#2c3e50",
    "text.color": "#1a252f",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 5.4), gridspec_kw={"width_ratios": [1.22, 1.0]})
    fig.subplots_adjust(left=0.17, right=0.98, top=0.89, bottom=0.19, wspace=0.27)

    # Panel (a): 12 Certified Takesaki Subalgebras
    labels_map = [
        ("tracial_pinch_d2",       r"Pinch $\mathbb{C}^2$ ($d=2$)",           1.0),
        ("tracial_block_M2_M1",    r"$M_2 \oplus \mathbb{C}$ ($d=3$)",        1.0),
        ("tracial_pinch_d3",       r"Pinch $\mathbb{C}^3$ ($d=3$)",           5 / 6),
        ("tracial_pinch_d4",       r"Pinch $\mathbb{C}^4$ ($d=4$)",           3 / 4),
        ("tracial_pt_M2_I2",       r"$M_2 \otimes I_2$ ($d=4$)",              3 / 4),
        ("nontracial_depol_d2",    r"NT Depol $\sigma=(0.7,0.3)$",          19 / 26),
        ("tracial_block_I2_I1",    r"$I_2 \oplus I_1$ ($d=3$)",               3 / 4),
        ("nontracial_block_I2_I1", r"NT $I_2(0.7,0.3)\oplus I_1$",          11 / 16),
        ("nontracial_pt_M2_I2",    r"NT $M_2\otimes I_2(0.8,0.2)$",          None),
        ("tracial_block_I2_I2",    r"$I_2 \oplus I_2$ ($d=4$)",              7 / 10),
        ("tracial_pt_M2_I3",       r"$M_2 \otimes I_3$ ($d=6$)",              9 / 14),
        ("nontracial_depol_d3",    r"NT Depol $\sigma=(0.5,0.3,0.2)$",        2 / 3),
    ]

    s1 = CERT["suite1_universal_cb"]
    y_pos = np.arange(len(labels_map))[::-1]

    mwz_vals, cb_vals, sep_vals, names = [], [], [], []
    for key, label, ksep in labels_map:
        entry = s1[key]
        mwz_vals.append(float(Fraction(entry["mwz24_intertwining_lb"])))
        cb_vals.append(float(Fraction(entry["kappa_CM_cb"])))
        sep_vals.append(ksep)
        names.append(label)

    ax1.axvline(0.5, color="#95a5a6", ls=":", lw=1.0, zorder=1)
    ax1.text(0.504, -0.55, r"$\frac{1}{2}$", fontsize=8.5, color="#7f8c8d", va="bottom")

    for i, y in enumerate(y_pos):
        ax1.axhline(y, color="#ecf0f1", lw=0.7, zorder=0)
        ax1.plot([mwz_vals[i], cb_vals[i]], [y, y], color="#1f6feb", lw=2.3, zorder=2)
        if sep_vals[i] is not None and sep_vals[i] > cb_vals[i] + 1e-9:
            ax1.plot([cb_vals[i], sep_vals[i]], [y, y], color="#d94848", lw=1.8, ls="--", zorder=2)

    ax1.scatter(mwz_vals, y_pos, s=42, color="#6c757d", marker="s", zorder=4,
                label=r"MWZ24 bound $\frac{1}{2}+\frac{C_{\mathrm{cb}}}{1+C_{\mathrm{cb}}}$")
    ax1.scatter(cb_vals, y_pos, s=56, color="#0d47a1", marker="o", zorder=5,
                label=r"Exact $\kappa_{\mathrm{CM}}^{\mathrm{cb}} = \frac{1}{2}+C_{\mathrm{cb}}$ (Thm. 3.3)")

    sep_x = [v for i, v in enumerate(sep_vals) if v is not None and v > cb_vals[i] + 1e-9]
    sep_y = [y_pos[i] for i, v in enumerate(sep_vals) if v is not None and v > cb_vals[i] + 1e-9]
    ax1.scatter(sep_x, sep_y, s=58, color="#c0392b", marker="D", zorder=5,
                label=r"Exact $\kappa_{\mathrm{CM}}^{\mathrm{sep}}=\kappa_{\mathrm{CM}}^{\mathrm{CQ}}$ (strict drop)")

    idx_pt23 = 10
    k_ppt_ub = 1854220191 / 2994434263
    ax1.scatter([k_ppt_ub], [y_pos[idx_pt23]], s=80, color="#e67e22", marker="*", zorder=6,
                label=r"Tiles UPB PPT bound on $M_2\otimes I_3$")

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(names, fontsize=8.4)
    ax1.set_xlim(0.49, 1.055)
    ax1.set_ylim(-0.7, len(labels_map) - 0.3)
    ax1.set_xlabel(r"Entropic Ricci Curvature Lower Bound $\kappa$", fontsize=10)
    ax1.set_title(r"(a) Universal Improvement over MWZ24 & Entanglement Drop", fontsize=10.5, pad=10, fontweight="bold")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="lower right", fontsize=7.6, frameon=True, framealpha=0.95, edgecolor="#d0d7de")

    # Panel (b): Complete (n, m) Phase Diagram for non-trivial m in {2,3,4,5}, n in {1,2,3,4,5}
    max_n = 5
    ax2.set_xlim(0.5, max_n + 0.5)
    ax2.set_ylim(1.5, 5.5)

    for n in range(1, max_n + 1):
        for m in range(2, 6):
            if n >= m:
                fc, ec = "#d1fae5", "#10b981"
                k_cb = Fraction(1, 2) + Fraction(1, m * m)
                txt = rf"$\frac{{{k_cb.numerator}}}{{{k_cb.denominator}}}$"
                sub = "0 drop"
                tc = "#065f46"
            elif n == 1:
                fc, ec = "#fef3c7", "#d97706"
                k_cb = Fraction(1, 2) + Fraction(1, m * m)
                k_sp = Fraction(1, 2) + Fraction(1, m + 1)
                txt = rf"$\frac{{{k_cb.numerator}}}{{{k_cb.denominator}}}<\frac{{{k_sp.numerator}}}{{{k_sp.denominator}}}$"
                sub = "PPT = Sep"
                tc = "#92400e"
            else:
                fc, ec = "#fee2e2", "#e11d48"
                k_cb = Fraction(1, 2) + Fraction(1, m * m)
                k_sp = Fraction(1, 2) + Fraction(1, n * m + 1)
                txt = rf"$\frac{{{k_cb.numerator}}}{{{k_cb.denominator}}}<\frac{{{k_sp.numerator}}}{{{k_sp.denominator}}}$"
                sub = "PPT < Sep" if (n == 2 and m == 3) else "BE regime"
                tc = "#9f1239"

            rect = mpatches.FancyBboxPatch(
                (n - 0.44, m - 0.44), 0.88, 0.88,
                boxstyle="round,pad=0.02,rounding_size=0.08",
                facecolor=fc, edgecolor=ec, lw=1.2 if not (n == 2 and m == 3) else 2.5, zorder=2
            )
            ax2.add_patch(rect)
            ax2.text(n, m + 0.14, txt, ha="center", va="center", fontsize=8.5 if n < m else 9.2, color=tc, zorder=3)
            ax2.text(n, m - 0.22, sub, ha="center", va="center", fontsize=7.2, color=tc,
                     fontweight="bold" if (n == 2 and m == 3) else "normal", zorder=3)

    # Staircase boundary separating strict-drop (n < m) from zero-drop (n >= m) — never crosses cell text!
    stair_x = [1.5, 1.5, 2.5, 2.5, 3.5, 3.5, 4.5, 4.5]
    stair_y = [1.5, 2.5, 2.5, 3.5, 3.5, 4.5, 4.5, 5.5]
    ax2.plot(stair_x, stair_y, color="#047857", lw=2.2, ls="--", zorder=5)
    ax2.scatter([2.33], [3.33], s=90, color="#e11d48", marker="*", zorder=6)

    ax2.set_xticks(range(1, max_n + 1))
    ax2.set_yticks([2, 3, 4, 5])
    ax2.set_xlabel(r"Kept factor dimension $n$ in $\mathcal{N}=M_n(\mathbb{C})\otimes I_m$", fontsize=9.8)
    ax2.set_ylabel(r"Traced multiplicity $m \geq 2$", fontsize=9.8)
    ax2.set_title(r"(b) Exact $(n,m)$ Phase Diagram for $\mathcal{E}_{M_n\otimes I_m}$", fontsize=10.5, pad=10, fontweight="bold")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    legend_patches = [
        mpatches.Patch(facecolor="#d1fae5", edgecolor="#10b981", label=r"Zero Drop ($n\geq m$, Thm. 4.1)"),
        mpatches.Patch(facecolor="#fef3c7", edgecolor="#d97706", label=r"PPT Collapse ($n=1<m$)"),
        mpatches.Patch(facecolor="#fee2e2", edgecolor="#e11d48", label=r"Non-Decomp. ($1<n<m$; $\star$ Thm. 4.2)"),
    ]
    ax2.legend(handles=legend_patches, loc="upper center", bbox_to_anchor=(0.48, -0.15),
               ncol=2, fontsize=7.5, frameon=True, framealpha=0.96, edgecolor="#d0d7de")

    pdf_path = os.path.join(HERE, "fig1_universal_phase_diagram.pdf")
    fig.savefig(pdf_path, bbox_inches="tight")
    if PREVIEW_DIR:
        fig.savefig(os.path.join(PREVIEW_DIR, "fig1_universal_phase_diagram.png"), dpi=180, bbox_inches="tight")
    plt.close(fig)
    print("Saved:", pdf_path)


def compute_nontracial_cm_hessian_curve():
    """Direct exact skewed GNS Carlen-Maas Hessian ratio on non-tracial qubit depolarizing L_sigma (p=0.3)."""
    p = 0.3
    s = np.array([1.0 - p, p])
    sigma = np.diag(s)
    d = 2

    def energy_A_blocks(rho0, rho1, X1, k_anc, log_inv_w):
        ev0, U0 = np.linalg.eigh(rho0)
        ev1, U1 = np.linalg.eigh(rho1)
        w = np.exp(-log_inv_w) if log_inv_w < 700.0 else 0.0
        total = 0.0
        for a in range(d):
            for b in range(d):
                Eab = np.zeros((d, d), dtype=complex)
                Eab[a, b] = (s[a] * s[b]) ** 0.25
                Lb = np.kron(Eab, np.eye(k_anc))
                C01 = U0.conj().T @ (Lb @ X1 - X1 @ Lb) @ U1
                C10 = U1.conj().T @ (Lb @ X1.conj().T - X1.conj().T @ Lb) @ U0
                ew = np.sqrt(s[b] / s[a])
                log_ratio_01 = np.log(((1.0 - w) * ev1[None, :]) / (ew * ew * ev0[:, None])) + log_inv_w
                M01 = ((1.0 - w) * ev1[None, :] / ew - w * ew * ev0[:, None]) / log_ratio_01
                log_ratio_10 = np.log((ew * ew * (1.0 - w) * ev1[:, None]) / (ev0[None, :])) + log_inv_w
                M10 = (ew * (1.0 - w) * ev1[:, None] - w * ev0[None, :] / ew) / log_ratio_10
                total += 0.5 * float(np.real(np.sum((np.abs(C01) ** 2) * M01 + (np.abs(C10) ** 2) * M10)))
        return total

    eps = 1e-5
    h = 1e-4 * eps  # 1e-9: silky-smooth central finite difference without cancellation jitter
    liws = np.logspace(np.log10(35.0), np.log10(1.0e4), 34)

    rho0_cq = sigma
    rho1_cq = (1.0 - eps) * np.array([[0.0, 0.0], [0.0, 1.0]], dtype=complex) + eps * sigma
    L1_cq = sigma - rho1_cq
    X_cq = np.array([[0.0, 1.0], [0.0, 0.0]], dtype=complex)

    cq_vals = []
    for liw in liws:
        A0 = energy_A_blocks(rho0_cq, rho1_cq, X_cq, 1, liw)
        dA = (energy_A_blocks(rho0_cq, rho1_cq + h * L1_cq, X_cq, 1, liw)
              - energy_A_blocks(rho0_cq, rho1_cq - h * L1_cq, X_cq, 1, liw)) / (2.0 * h)
        cq_vals.append(1.0 + 0.5 * dA / A0)

    rho0_ent = np.kron(sigma, np.eye(2) / 2.0)
    Om = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / np.sqrt(2.0)
    rho1_ent = (1.0 - eps) * np.outer(Om, Om.conj()) + eps * rho0_ent
    rho1_fix = np.kron(sigma, np.einsum("aiaj->ij", rho1_ent.reshape(2, 2, 2, 2)))
    L1_ent = rho1_fix - rho1_ent
    w_vec = np.array([1.0 / (1.0 - p), 0.0, 0.0, 1.0 / p], dtype=complex)
    e00 = np.array([1.0, 0.0, 0.0, 0.0], dtype=complex)
    X_cb = np.outer(e00, w_vec.conj()) - np.kron(np.eye(2), np.array([[1.0, 0.0], [0.0, 0.0]]))

    ent_vals = []
    for liw in liws:
        A0 = energy_A_blocks(rho0_ent, rho1_ent, X_cb, 2, liw)
        dA = (energy_A_blocks(rho0_ent, rho1_ent + h * L1_ent, X_cb, 2, liw)
              - energy_A_blocks(rho0_ent, rho1_ent - h * L1_ent, X_cb, 2, liw)) / (2.0 * h)
        ent_vals.append(1.0 + 0.5 * dA / A0)

    print("Non-tracial d=2 (p=0.3) smooth convergence check:")
    print(f"  CQ  at log(1/w)=1e4: {cq_vals[-1]:.8f} (exact 19/26 = {19/26:.8f})")
    print(f"  Ent at log(1/w)=1e4: {ent_vals[-1]:.8f} (exact 71/100 = {71/100:.8f})")
    return liws, cq_vals, ent_vals


def make_fig2():
    liws, cq_vals, ent_vals = compute_nontracial_cm_hessian_curve()

    fig = plt.figure(figsize=(12.4, 5.2))
    outer = gridspec.GridSpec(1, 2, width_ratios=[1.05, 1.15], wspace=0.36,
                              left=0.07, right=0.98, top=0.89, bottom=0.13)

    # Panel (a)
    ax1 = fig.add_subplot(outer[0, 0])
    ax1.semilogx(liws, cq_vals, color="#c0392b", lw=2.3, marker="o", ms=4.2, markevery=3,
                 label=r"CQ witness $\mathcal{B}_{\log,\sigma}/\mathcal{A}_{\log,\sigma} \to \frac{19}{26}$")
    ax1.semilogx(liws, ent_vals, color="#0d47a1", lw=2.3, marker="s", ms=4.2, markevery=3,
                 label=r"Entangled witness $\mathcal{B}_{\log,\sigma}/\mathcal{A}_{\log,\sigma} \to \frac{71}{100}$")

    ax1.axhline(19 / 26, color="#c0392b", ls="--", lw=1.2, alpha=0.85)
    ax1.axhline(71 / 100, color="#0d47a1", ls="--", lw=1.2, alpha=0.85)
    ax1.axhline(163 / 242, color="#6c757d", ls=":", lw=1.4,
                label=r"MWZ24 bound $\frac{163}{242} \approx 0.6736$")

    ax1.axhspan(71 / 100, 19 / 26, color="#fdebd0", alpha=0.45, zorder=0)
    ax1.text(1400.0, 0.7204, r"Exact gap $\frac{27}{1300}$", fontsize=8.4, color="#7e5109",
             ha="center", va="center", fontweight="bold")

    # Place labels cleanly on the right-hand side (zero curve crossing!)
    ax1.text(9.8e3, 19 / 26 + 0.0045, r"$\kappa_{\mathrm{CM}}^{\mathrm{PPT}}=\kappa_{\mathrm{CM}}^{\mathrm{CQ}}=\frac{19}{26}$",
             fontsize=8.3, color="#c0392b", ha="right", va="bottom")
    ax1.text(9.8e3, 71 / 100 - 0.0045, r"$\kappa_{\mathrm{CM}}^{\mathrm{cb}}=\frac{71}{100}$",
             fontsize=8.3, color="#0d47a1", ha="right", va="top")

    ax1.set_xlim(32.0, 1.2e4)
    ax1.set_ylim(0.665, 0.815)
    ax1.set_xlabel(r"Boundary-weight parameter $\log(1/w)$ (logarithmic, $w \to 0^+$)", fontsize=9.6)
    ax1.set_ylabel(r"Carlen--Maas Hessian Ratio $\mathcal{B}_{\log,\sigma}(\rho_w, \Psi_X)/\mathcal{A}_{\log,\sigma}(\rho_w, \Psi_X)$", fontsize=8.9)
    ax1.set_title(r"(a) Non-Tracial $\mathcal{L}_\sigma$ ($d=2, \sigma=\mathrm{diag}(0.7,0.3)$): Open Prob. 1", fontsize=10.1, pad=10, fontweight="bold")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper right", fontsize=7.8, frameon=True, framealpha=0.95, edgecolor="#d0d7de")

    # Panel (b): Two cleanly stacked sub-axes (top: curvature number line; bottom: Bakry-Emery ratio bars)
    inner = gridspec.GridSpecFromSubplotSpec(2, 1, subplot_spec=outer[0, 1], height_ratios=[1.35, 1.0], hspace=0.58)
    ax2_top = fig.add_subplot(inner[0, 0])
    ax2_bot = fig.add_subplot(inner[1, 0])

    k_mwz = 3 / 5
    k_cb  = 11 / 18
    k_ub  = 1854220191 / 2994434263
    k_sep = 9 / 14

    y_line = 0.50
    ax2_top.set_xlim(0.594, 0.651)
    ax2_top.set_ylim(0.0, 1.0)
    ax2_top.plot([0.596, 0.649], [y_line, y_line], color="#2c3e50", lw=1.8, zorder=2)

    ax2_top.add_patch(mpatches.Rectangle((k_cb, y_line - 0.085), k_ub - k_cb, 0.17,
                                         facecolor="#fef3c7", edgecolor="#d97706", lw=1.4, zorder=3))
    ax2_top.add_patch(mpatches.Rectangle((k_ub, y_line - 0.085), k_sep - k_ub, 0.17,
                                         facecolor="#fee2e2", edgecolor="#e11d48", lw=1.4, hatch="///", alpha=0.85, zorder=3))

    pts = [
        (k_mwz, "#6c757d", "s", r"MWZ24" + "\n" + r"$\frac{3}{5}=0.6000$", -0.22, "top"),
        (k_cb,  "#0d47a1", "o", r"Exact $\kappa_{\mathrm{CM}}^{\mathrm{cb}}$" + "\n" + r"$\frac{11}{18}\approx 0.6111$", +0.22, "bottom"),
        (k_ub,  "#d97706", "*", r"Tiles UPB PPT UB" + "\n" + r"$\approx 0.61922 < \frac{31}{50}$", -0.22, "top"),
        (k_sep, "#c0392b", "D", r"Exact $\kappa_{\mathrm{CM}}^{\mathrm{sep}}=\kappa_{\mathrm{CM}}^{\mathrm{CQ}}$" + "\n" + r"$\frac{9}{14}\approx 0.6429$", +0.22, "bottom"),
    ]
    for x, col, mk, lbl, dy, va in pts:
        ax2_top.scatter([x], [y_line], s=100 if mk == "*" else 62, color=col, marker=mk, zorder=6)
        ax2_top.annotate(
            lbl, xy=(x, y_line + (0.085 if dy > 0 else -0.085)),
            xytext=(x, y_line + dy),
            ha="center", va=va, fontsize=8.0, color=col, fontweight="bold" if mk == "*" else "normal",
            arrowprops=dict(arrowstyle="-", color=col, lw=1.0)
        )

    ax2_top.text(0.5 * (k_ub + k_sep), y_line + 0.115, r"$74.45\%$ of gap ruled out!",
                 ha="center", va="bottom", fontsize=7.9, color="#9f1239", fontweight="bold")
    ax2_top.text(0.5 * (k_cb + k_ub), y_line - 0.115, r"$\kappa_{\mathrm{CM}}^{\mathrm{PPT}}$",
                 ha="center", va="top", fontsize=8.3, color="#92400e", fontweight="bold")

    ax2_top.set_yticks([])
    ax2_top.set_xticks([0.60, 0.61, 0.62, 0.63, 0.64, 0.65])
    ax2_top.tick_params(axis="x", labelsize=8.5)
    ax2_top.set_xlabel(r"Entropic Ricci Curvature $\kappa$ on $\mathcal{E}_{M_2(\mathbb{C})\otimes I_3} - \mathrm{id}$ ($d=6$)", fontsize=9.2)
    ax2_top.set_title(r"(b) Bound-Entanglement Breaking of PPT Collapse (Thm. 4.2)", fontsize=10.1, pad=10, fontweight="bold")
    ax2_top.spines["top"].set_visible(False)
    ax2_top.spines["right"].set_visible(False)
    ax2_top.spines["left"].set_visible(False)

    # Bottom sub-axis: Bakry-Emery ratio comparison
    cats = [r"Sep/CQ ($1/C$)", r"Tiles UPB ($\lambda_{\mathrm{Tiles}}$)", r"Entangled ($1/C_{\mathrm{cb}}$)"]
    vals = [6.0, 5274862407 / 714006119, 9.0]
    cols = ["#c0392b", "#e67e22", "#0d47a1"]
    bars = ax2_bot.barh(range(3), vals, color=cols, height=0.56, alpha=0.88, edgecolor="#1a252f", lw=0.75)
    ax2_bot.set_yticks(range(3))
    ax2_bot.set_yticklabels(cats, fontsize=8.2)
    ax2_bot.set_xlim(0, 11.4)
    ax2_bot.set_xlabel(r"Exact Bakry--Émery Ratio $\lambda = \mathrm{Tr}(\rho X^\dagger X)/\mathrm{Tr}(\rho_{\mathrm{fix}} X^\dagger X)$", fontsize=8.9)
    ax2_bot.spines["top"].set_visible(False)
    ax2_bot.spines["right"].set_visible(False)
    ax2_bot.tick_params(axis="x", labelsize=8.3)
    for bar, v, txt in zip(bars, vals, ["6 (exact)", "7.3877 (exact rat.)", "9 (exact)"]):
        ax2_bot.text(v + 0.18, bar.get_y() + bar.get_height() / 2, txt, va="center", ha="left", fontsize=8.0, fontweight="bold")

    pdf_path = os.path.join(HERE, "fig2_nontracial_and_ppt_breaking.pdf")
    fig.savefig(pdf_path, bbox_inches="tight")
    if PREVIEW_DIR:
        fig.savefig(os.path.join(PREVIEW_DIR, "fig2_nontracial_and_ppt_breaking.png"), dpi=180, bbox_inches="tight")
    plt.close(fig)
    print("Saved:", pdf_path)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
