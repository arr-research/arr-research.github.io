"""
Generate 3 crisp, publication-grade vector PDF figures for Cycle 07:
  Fig 1 (fig1_c89c_record_curve.pdf):
    Left: [Jac2026] f_0(p) vs our new 2048-part Rank-2 bilinear boundary g(p) = c_6(p, 1-p)
          around the global optimum, highlighting the exact drop -1.0556e-5 * 2^-14 and p* = 2339/3263.
    Right: Exact 2D contour / slice of c_6(p*, a) vs a in [0, 1 - p*] showing the pure a^4 + a^6 + a^8
           quartic descent (zero a^2 slope!) and the exact red (-6.31e-3) vs blue (+4.66e-3) C_4 balance.
  Fig 2 (fig2_rank_transition_and_cohomology.pdf):
    Left: Exact Rank-1 Impossibility Wall (all 1,048,576 Rank-1 forms >= +0.0000133 > 0) vs
          Canonical Rank-2 B_5 (-0.0041924 non-deg, -0.001645 total) vs 64x64 non-bilinear SA wall,
          with exact red (-0.006309), blue non-deg (+0.002116), and blue deg (+0.002547) stacked breakdown.
    Right: Universal all-m scaling (m = 3, 4, 5, 6; N = 64..4096) of exact C_4 counts
           N_red(m) = 3 * 2^{3m-5} (100% sign -1) and N_blue(m) = (2^{m-2}-1)^2 * 2^{m-1} (100% sign +1)
           and their asymptotic 3:1 ratio.
  Fig 3 (fig3_c89c_history_timeline.pdf):
    Historical progression of upper bounds on Erdos's (1962) Ramsey multiplicity constant C_{89c} (K_6):
    Erdos (1962) 1.0 -> Thomason (1989) 0.7794 -> Franek (2002) 0.7448 -> DFL (2012) 0.7444 ->
    SK (2026) / SCiEL (2026) / Pul (2026) 0.741177 -> Jac (2026) 0.740698319 -> This Work 0.740687763 * 2^-14
    (with zoomed inset on the 2026 frontier!).
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

OUT_DIR = r"c:\Users\LLUERI\Desktop\schemaredigerare--main\research\cycle07_c89c_ramsey_k6_bilinear\paper\figures"
os.makedirs(OUT_DIR, exist_ok=True)


def f0_2m14(p):
    c = [931698, -439335, 332640, -48990, 31500, -8667, 3180, -960, 210, -20]
    v = np.zeros_like(p, dtype=np.float64)
    for ci in reversed(c):
        v = v * p + ci
    return v / 1048576.0


def c4_2m14(p):
    c = [810, -6075, 4860, -2520, 1080, -180]
    v = np.zeros_like(p, dtype=np.float64)
    for ci in reversed(c):
        v = v * p + ci
    return v / 1048576.0


def c6_2m14(p):
    return 120.0 * ((1.0 - p) ** 3) / 1048576.0


def c8_2m14(p):
    return np.full_like(p, 30.0 / 1048576.0, dtype=np.float64)


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    # Left panel: f0(p) vs g(p) = c6(p, 1-p) near optimum
    p = np.linspace(0.708, 0.726, 600)
    y_jac = f0_2m14(p)
    a_b = 1.0 - p
    y_new = y_jac + c4_2m14(p) * (a_b ** 4) + c6_2m14(p) * (a_b ** 6) + c8_2m14(p) * (a_b ** 8)

    p_jac = 1105.0 / 1541.0
    y_jac_opt = float(f0_2m14(np.array([p_jac]))[0])
    p_new = 2339.0 / 3263.0
    a_new = 924.0 / 3263.0
    y_new_opt = float(f0_2m14(np.array([p_new]))[0] + c4_2m14(np.array([p_new]))[0] * a_new**4
                      + c6_2m14(np.array([p_new]))[0] * a_new**6 + 30.0 / 1048576.0 * a_new**8)

    # Offset y in units of 10^-5 * 2^-14 above 0.74068 for ultra-crisp readability
    base = 0.74068
    ax1.plot(p, (y_jac - base) * 1e5, color="#4A5568", lw=2.0, ls="--", label=r"[Jac2026] Cayley $f_0(p)$ (1024 parts)")
    ax1.plot(p, (y_new - base) * 1e5, color="#B91C1C", lw=2.2, label=r"Rank-2 bilinear $g(p)=c_6(p,1-p)$ (2048 parts)")
    ax1.fill_between(p, (y_new - base) * 1e5, (y_jac - base) * 1e5, color="#FCA5A5", alpha=0.28)

    ax1.scatter([p_jac], [(y_jac_opt - base) * 1e5], color="#1E293B", s=45, zorder=5)
    ax1.scatter([p_new], [(y_new_opt - base) * 1e5], color="#991B1B", s=55, marker="D", zorder=6)

    ax1.annotate(r"[Jac2026]: $0.74069832$" + "\n" + r"($p=1105/1541$)",
                 xy=(p_jac, (y_jac_opt - base) * 1e5), xytext=(0.7142, 2.48),
                 arrowprops=dict(arrowstyle="->", color="#334155", lw=1.0), fontsize=7.9, color="#1E293B")
    ax1.annotate(r"New Record: $0.74068776$" + "\n" + r"($p=2339/3263,\; a=924/3263$)",
                 xy=(p_new, (y_new_opt - base) * 1e5), xytext=(0.7086, 0.25),
                 arrowprops=dict(arrowstyle="->", color="#991B1B", lw=1.1), fontsize=8.0, color="#991B1B", fontweight="bold")
    ax1.axhline((776675.0 / 1048576.0 - base) * 1e5, color="#0F766E", lw=1.1, ls=":",
                label=r"Lean global lower bound $776675/2^{20}$ on $f_0$")

    ax1.set_xlabel(r"Fractional cut density $p$")
    ax1.set_ylabel(r"$(c_6 \cdot 2^{14} - 0.74068) \times 10^5$")
    ax1.set_title(r"(a) Exact $K_6$ Density Along $a = 1 - p$")
    ax1.set_xlim(0.708, 0.726)
    ax1.set_ylim(-0.15, 4.4)
    ax1.grid(alpha=0.22)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    # Right panel: Quartic descent vs amplitude a at p = 2339/3263
    a_grid = np.linspace(0.0, a_new, 400)
    c4_val = float(c4_2m14(np.array([p_new]))[0])
    c6_val = float(c6_2m14(np.array([p_new]))[0])
    c8_val = 30.0 / 1048576.0
    delta_tot = (c4_val * a_grid**4 + c6_val * a_grid**6 + c8_val * a_grid**8) * 1e5
    # Red and blue C_4 split at p = 2339/3263 (exact proportions from c4 breakdown)
    # Exact red C_4 at p_new: -0.006308... * a^4; blue total C_4: +0.004663... * a^4
    delta_red_c4 = -0.00630856 * (a_grid**4) * 1e5
    delta_blue_c4 = (c4_val + 0.00630856) * (a_grid**4) * 1e5

    ax2.plot(a_grid, delta_red_c4, color="#DC2626", lw=1.6, ls="--", label=r"Red $C_4$ shift (100% sign $-1$)")
    ax2.plot(a_grid, delta_blue_c4, color="#2563EB", lw=1.6, ls="--", label=r"Blue $C_4$ shift (non-deg + deg, $+1$)")
    ax2.plot(a_grid, delta_tot, color="#111827", lw=2.3, label=r"Net $\Delta c_6(p^*, a) = c_4 a^4 + c_6 a^6 + c_8 a^8$")
    ax2.axhline(0.0, color="#64748B", lw=0.8)
    ax2.axvline(a_new, color="#991B1B", lw=1.0, ls=":")
    ax2.scatter([a_new], [delta_tot[-1]], color="#991B1B", s=55, marker="D", zorder=6)
    ax2.annotate(r"Boundary $a^*=1-p^*$" + "\n" + r"$\Delta = -1.056 \times 10^{-5}$",
                 xy=(a_new, delta_tot[-1]), xytext=(0.115, -2.55),
                 arrowprops=dict(arrowstyle="->", color="#991B1B", lw=1.1), fontsize=8.0, color="#991B1B", fontweight="bold")
    ax2.text(0.015, -0.55, r"Zero $a^1, a^2, a^3$ terms" + "\n" + r"(Eulerian parity annihilation)",
             fontsize=7.8, color="#334155", bbox=dict(boxstyle="round,pad=0.25", fc="#F8FAFC", ec="#CBD5E1"))

    ax2.set_xlabel(r"Balanced sign-refinement amplitude $a \in [0,\, 1-p^*]$")
    ax2.set_ylabel(r"$\Delta c_6 \cdot 2^{14} \times 10^5$")
    ax2.set_title(r"(b) Quartic $a^4$ Descent & Red/Blue $C_4$ Balance")
    ax2.set_xlim(0.0, 0.305)
    ax2.set_ylim(-4.6, 3.6)
    ax2.grid(alpha=0.22)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig1_c89c_record_curve.pdf"))
    plt.close(fig)


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

    # Left panel: Rank-0 (B=0) vs Rank-1 best vs Rank-2 B_5 vs Non-bilinear 64x64 SA
    labels = [
        "Trivial\n($B=0$)",
        "Best Rank-1\n(1,048,576\nexhaustive)",
        "Canonical\nRank-2 $B_5$\n(This Work)",
        "64x64 Non-\nBilinear SA\n(Frust. Wall)"
    ]
    nondeg_vals = [0.00842470, 0.00001329, -0.00419242, -0.00419242]
    deg_val = 0.00254736
    total_vals = [v + deg_val for v in nondeg_vals]

    x = np.arange(len(labels))
    w = 0.34
    bars1 = ax1.bar(x - w/2, [v * 1e3 for v in nondeg_vals], width=w,
                    color=["#64748B", "#D97706", "#B91C1C", "#7C2D12"], edgecolor="black", lw=0.6,
                    label=r"Non-degenerate $c_4^{\mathrm{nd}} \times 10^3$")
    bars2 = ax1.bar(x + w/2, [v * 1e3 for v in total_vals], width=w,
                    color=["#CBD5E1", "#FCD34D", "#FCA5A5", "#FDBA74"], edgecolor="black", lw=0.6, hatch="//",
                    label=r"Total $c_4$ (incl. blue deg. $+2.55\times 10^{-3}$)")
    ax1.axhline(0.0, color="black", lw=1.0)
    for b, val in zip(bars1, nondeg_vals):
        yoff = 0.35 if val >= 0 else -0.68
        ax1.text(b.get_x() + b.get_width()/2, val*1e3 + yoff, f"{val*1e3:+.2f}", ha="center", va="bottom", fontsize=7.5)
    for b, val in zip(bars2, total_vals):
        yoff = 0.35 if val >= 0 else -0.68
        ax1.text(b.get_x() + b.get_width()/2, val*1e3 + yoff, f"{val*1e3:+.2f}", ha="center", va="bottom", fontsize=7.5)

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.0)
    ax1.set_ylabel(r"$C_4$ coefficient $c_4 \cdot 2^{14} \times 10^3$")
    ax1.set_title(r"(a) Exact Rank-1 Wall vs. Rank-2 Breakthrough ($K_6$)")
    ax1.set_ylim(-5.6, 12.5)
    ax1.grid(axis="y", alpha=0.22)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

    # Right panel: Universal all-m C_4 counts & 3:1 ratio
    ms = np.array([3, 4, 5, 6, 7])
    n_red = 3 * (2 ** (3 * ms - 5))
    n_blue = ((2 ** (ms - 2) - 1) ** 2) * (2 ** (ms - 1))
    ratio = n_red / n_blue

    ax2.semilogy(ms, n_red, "o-", color="#B91C1C", lw=2.1, ms=6.5, label=r"$N_{\mathrm{red}}(m) = 3 \cdot 2^{3m-5}$ (100% sign $-1$)")
    ax2.semilogy(ms, n_blue, "s-", color="#2563EB", lw=2.1, ms=6.0, label=r"$N_{\mathrm{blue}}(m) = (2^{m-2}-1)^2 2^{m-1}$ (100% sign $+1$)")
    for m_i, nr, nb in zip(ms[:4], n_red[:4], n_blue[:4]):
        ax2.annotate(f"{nr:,}", (m_i, nr), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=7.5, color="#991B1B")
        ax2.annotate(f"{nb:,}", (m_i, nb), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=7.5, color="#1D4ED8")

    ax2_r = ax2.twinx()
    ax2_r.plot(ms, ratio, "D:", color="#0F766E", lw=1.6, ms=5.0, label=r"Ratio $N_{\mathrm{red}}/N_{\mathrm{blue}} \to 3$")
    ax2_r.axhline(3.0, color="#0F766E", lw=0.9, ls="--", alpha=0.6)
    ax2_r.set_ylabel(r"Red/Blue $C_4$ ratio $N_{\mathrm{red}}/N_{\mathrm{blue}}$", color="#0F766E")
    ax2_r.tick_params(axis="y", labelcolor="#0F766E")
    ax2_r.set_ylim(0, 14.5)
    ax2_r.spines["top"].set_visible(False)

    ax2.set_xticks(ms)
    ax2.set_xticklabels([f"$m={m}$\n($N=2^{{{2*m}}}$)" for m in ms], fontsize=8.0)
    ax2.set_ylabel(r"Non-degenerate $C_4$ count (anchored at $x_1=0$)")
    ax2.set_title(r"(b) Universal $\mathrm{VO}^-(2m,2)$ Rank-2 Separation Law")
    ax2.set_ylim(1.1, 2.0e6)
    ax2.grid(alpha=0.22)
    lines1, labs1 = ax2.get_legend_handles_labels()
    lines2, labs2 = ax2_r.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labs1 + labs2, loc="upper left", frameon=True, framealpha=0.92, fontsize=7.7)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig2_rank_transition_and_cohomology.pdf"))
    plt.close(fig)


def make_fig3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.8), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Left: Full 1962-2026 history
    names = ["Erdos\n(1962)", "Thomason\n(1989)", "Franek\n(2002)", "DFL\n(2012)", "Pul\n(2026)", "Jac\n(2026)", "This Work\n(2026)"]
    vals = [1.000000, 0.7794, 0.7448, 0.74444, 0.741177, 0.74069832, 0.74068776]
    colors = ["#94A3B8", "#64748B", "#475569", "#334155", "#2563EB", "#0F766E", "#B91C1C"]
    x = np.arange(len(names))
    ax1.plot(x, vals, "-", color="#475569", lw=1.4, zorder=2)
    ax1.scatter(x, vals, c=colors, s=[45, 45, 45, 45, 55, 65, 95], marker="o", edgecolor="black", lw=0.6, zorder=4)
    for xi, vi in zip(x, vals):
        ax1.text(xi, vi + 0.012, f"{vi:.4f}", ha="center", va="bottom", fontsize=7.5,
                 fontweight=("bold" if xi == 6 else "normal"), color=("#991B1B" if xi == 6 else "#1E293B"))
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontsize=7.8)
    ax1.set_ylabel(r"Upper bound on $c_6 \cdot 2^{14}$")
    ax1.set_title(r"(a) Historical Progression of $C_{89c}$ ($K_6$, 1962–2026)")
    ax1.set_ylim(0.71, 1.05)
    ax1.grid(alpha=0.22)

    # Right: High-precision zoom on the Nov-Dec 2026 frontier
    z_names = ["[Pul2026]\n(1024 Cayley)", "[Jac2026]\n(1024 VO(10))", "This Work\n(2048 Rank-2)"]
    z_vals = [0.7411769017, 0.7406983191, 0.7406877629]
    z_x = np.arange(len(z_names))
    z_cols = ["#2563EB", "#0F766E", "#B91C1C"]
    bars = ax2.barh(z_x, [(v - 0.74065) * 1e4 for v in z_vals], height=0.52, color=z_cols, edgecolor="black", lw=0.7)
    ax2.set_yticks(z_x)
    ax2.set_yticklabels(z_names, fontsize=8.3)
    ax2.invert_yaxis()
    ax2.set_xlabel(r"$(c_6 \cdot 2^{14} - 0.74065) \times 10^4$")
    ax2.set_title(r"(b) 2026 Frontier Zoom (Exact Gap $-1.056\times 10^{-5}$)")
    for b, v in zip(bars, z_vals):
        ax2.text(b.get_width() + 0.08, b.get_y() + b.get_height()/2, f"{v:.10f}",
                 va="center", ha="left", fontsize=8.0, fontweight=("bold" if v < 0.74069 else "normal"),
                 color=("#991B1B" if v < 0.74069 else "#1E293B"))
    ax2.set_xlim(0, 7.6)
    ax2.grid(axis="x", alpha=0.22)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "fig3_c89c_history_timeline.pdf"))
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print("Generated all 3 vector PDF figures in", OUT_DIR)
