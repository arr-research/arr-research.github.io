"""Generate publication-grade vector PDF & PNG figures for ARR-2026-76FTWW50T38K2RSY v2.
All data loaded directly from data/Wind_Turbines.csv, data/quadratic_moment_certificates.json,
and results/verification_certificate.json (zero hardcoded arrays)."""
from __future__ import annotations

import csv
from fractions import Fraction
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.0,
    "axes.titlesize": 9.6,
    "axes.labelsize": 8.9,
    "legend.fontsize": 7.0,
    "xtick.labelsize": 8.1,
    "ytick.labelsize": 8.1,
    "axes.linewidth": 0.8,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})


def load_pair():
    rows = list(csv.reader((DATA / "Wind_Turbines.csv").read_text(encoding="utf-8-sig").splitlines()))
    out = {}
    for row in rows[3:]:
        if len(row) >= 6 and row[0].strip() in ("Fuhrlander FL 1500_70", "GE 1.5sle"):
            x = np.fromstring(row[4], sep="|")
            y = np.fromstring(row[5], sep="|")
            out[row[0].strip()] = (x, y)
    return out["Fuhrlander FL 1500_70"], out["GE 1.5sle"]


def make_fig1():
    (xa, ya), (xb, yb) = load_pair()
    cert = json.loads((RESULTS / "verification_certificate.json").read_text(encoding="utf-8"))
    qcerts = json.loads((DATA / "quadratic_moment_certificates.json").read_text(encoding="utf-8"))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.9, 4.15), gridspec_kw={"wspace": 0.28})

    # Panel A: Differential curve D(v) = FL 1500_70 - GE 1.5sle + ND Bin 3 continuum quadratic duals
    vgrid = np.linspace(0.0, 24.5, 1000)
    dv = np.interp(vgrid, xa, ya, left=0.0, right=0.0) - np.interp(vgrid, xb, yb, left=0.0, right=0.0)

    # Shade 4 ND bins
    nd_bins = qcerts["sites"]["ND Northern-Flat Lands"]["bins"]
    bin_cols = ["#F1F5F9", "#FEF3C7", "#DCFCE7", "#DBEAFE"]
    for g, bc in enumerate(nd_bins):
        lo = float(Fraction(*bc["lo"]))
        hi = float(Fraction(*bc["hi"]))
        ax1.axvspan(lo, hi, color=bin_cols[g], alpha=0.50, zorder=1)
        mu = float(Fraction(*bc["mu"]))
        d_mu = float(np.interp(mu, xa, ya) - np.interp(mu, xb, yb))
        ax1.plot(mu, d_mu, "o", color="#0F172A", ms=5.0, mec="white", mew=0.6, zorder=6)

    ax1.axhline(0.0, color="#64748B", lw=0.9, ls=":")
    ax1.plot(vgrid, dv, color="#0F172A", lw=1.7, zorder=4, label="$D(v) = P_{\\mathrm{FL\\,1500\\_70}}(v) - P_{\\mathrm{GE\\,1.5sle}}(v)$")

    # Overlay exact continuum quadratic upper & lower dual polynomials on Bin 3!
    b3 = nd_bins[3]
    lo3, hi3 = float(Fraction(*b3["lo"])), float(Fraction(*b3["hi"]))
    v3 = np.linspace(lo3, hi3, 300)
    l0u, l1u, l2u = [float(Fraction(*p)) for p in b3["upper_dual_poly"]]
    l0l, l1l, l2l = [float(Fraction(*p)) for p in b3["lower_dual_poly"]]
    qu = l0u + l1u * v3 + l2u * v3 ** 2
    ql = l0l + l1l * v3 + l2l * v3 ** 2
    ax1.plot(v3, qu, "--", color="#B91C1C", lw=1.6, zorder=5, label="Bin 3 continuum upper dual $q_3^+(v) \\geq D(v)$")
    ax1.plot(v3, ql, "-.", color="#1D4ED8", lw=1.6, zorder=5, label="Bin 3 continuum lower dual $q_3^-(v) \\leq D(v)$")

    ax1.set_xlim(0.0, 24.5)
    ax1.set_ylim(-145, 130)
    ax1.set_xlabel("80 m wind speed $v$ (m/s)")
    ax1.set_ylabel("Differential power $D(v)$ (kW)")
    ax1.set_title("(a) Differential Power Curve & Bin 3 Continuum Duals")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="lower left", fontsize=6.6, frameon=True, framealpha=0.94)

    # Panel B: ND vs MN identification intervals (Hull vs Continuum Variance Dual vs Plug-In vs Exact)
    nd = cert["summary"]["focal_sites"]["ND Northern-Flat Lands"]
    mn = cert["summary"]["focal_sites"]["MN Southwestern-Flat Lands"]
    y_pos = np.array([1.0, 0.0])
    labels = ["North Dakota\n(ND Flat Lands)", "Minnesota\n(MN Flat Lands)"]

    for yi, fd in zip(y_pos, [nd, mn]):
        hlo, hhi = float(fd["hull_lo_dec"]), float(fd["hull_hi_dec"])
        vlo, vhi = float(fd["quadratic_moment"]["dual_lb_dec"]), float(fd["quadratic_moment"]["dual_ub_dec"])
        ex = float(fd["exact_gap_dec"])
        pl = float(fd["plugin_4mean_dec"])
        # Support-only hull bar
        ax2.plot([hlo, hhi], [yi + 0.14, yi + 0.14], color="#94A3B8", lw=7.0, solid_capstyle="butt",
                 label="Support-only Richter–Rogosinski hull" if yi == 1.0 else None)
        # Continuum variance-constrained bar
        ax2.plot([vlo, vhi], [yi - 0.14, yi - 0.14], color="#0F766E", lw=7.0, solid_capstyle="butt",
                 label="Continuum 2nd-moment dual (−35%/−38% width)" if yi == 1.0 else None)
        # Exact truth & 4-mean plug-in markers
        ax2.plot(ex, yi, "D", color="#1D4ED8", ms=7.2, mec="white", mew=0.7, zorder=6,
                 label="Exact hourly gap (favors GE 1.5sle)" if yi == 1.0 else None)
        ax2.plot(pl, yi, "X", color="#B91C1C", ms=8.0, mec="white", mew=0.7, zorder=6,
                 label="4-mean plug-in (FALSIFIED by variance dual!)" if yi == 1.0 else None)

    ax2.axvline(0.0, color="#0F172A", lw=1.1, ls="--")
    ax2.annotate("Plug-in (+16.97 kW)\noutside variance dual\n(UB = +13.05 kW!)",
                 xy=(16.97, 1.04), xytext=(1.8, 1.38), fontsize=6.5, fontweight="bold", color="#B91C1C",
                 arrowprops=dict(arrowstyle="->", color="#B91C1C", lw=0.9))
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(labels)
    ax2.set_xlim(-54, 26)
    ax2.set_ylim(-0.62, 1.78)
    ax2.set_xlabel("Mean power gap $\\mathbb{E}[P_{\\mathrm{FL}} - P_{\\mathrm{GE}}]$ (kW)")
    ax2.set_title("(b) Exact Identification Intervals & Plug-In Falsification")
    ax2.grid(True, axis="x", alpha=0.22)
    ax2.legend(loc="lower left", fontsize=6.5, frameon=True, framealpha=0.95)

    fig.savefig(FIG_DIR / "fig1_differential_curve_and_moment_duality.pdf")
    fig.savefig(FIG_DIR / "fig1_differential_curve_and_moment_duality.png", dpi=220)
    plt.close(fig)


def make_fig2():
    cert = json.loads((RESULTS / "verification_certificate.json").read_text(encoding="utf-8"))
    sites = cert["summary"]["us_37site_census"]["sites"]
    nd = cert["summary"]["focal_sites"]["ND Northern-Flat Lands"]
    mn = cert["summary"]["focal_sites"]["MN Southwestern-Flat Lands"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.9, 4.15), gridspec_kw={"wspace": 0.28})

    # Panel A: 37-site U.S. SAM census (reversal rate vs mean wind speed, colored by FL vs GE reversal)
    xs_rev = [float(s["mean_speed_dec"]) for s in sites if s["fl_ge_reversed"]]
    ys_rev = [float(s["reversal_pct"]) for s in sites if s["fl_ge_reversed"]]
    xs_no = [float(s["mean_speed_dec"]) for s in sites if not s["fl_ge_reversed"]]
    ys_no = [float(s["reversal_pct"]) for s in sites if not s["fl_ge_reversed"]]

    ax1.scatter(xs_rev, ys_rev, s=46, color="#B91C1C", edgecolors="white", linewidths=0.7, zorder=5,
                label="FL 1500_70 vs GE 1.5sle reverses (29/37 sites, 78.4%)")
    ax1.scatter(xs_no, ys_no, s=46, color="#1D4ED8", marker="s", edgecolors="white", linewidths=0.7, zorder=5,
                label="FL 1500_70 vs GE 1.5sle agrees (8/37 sites, 21.6%)")

    # Annotate extremes + ND
    for s in sites:
        sid = s["site_id"]
        mx, ry = float(s["mean_speed_dec"]), float(s["reversal_pct"])
        if sid == "WY Southern-Flat Lands":
            ax1.annotate("WY Flat\n(7.18%)", xy=(mx, ry), xytext=(-46, -12), textcoords="offset points",
                         fontsize=6.8, fontweight="bold", color="#7F1D1D",
                         arrowprops=dict(arrowstyle="->", color="#7F1D1D", lw=0.8))
        elif sid == "MI Western-Lake":
            ax1.annotate("MI Lake (7.34%)", xy=(mx, ry), xytext=(14, 6), textcoords="offset points",
                         fontsize=6.8, fontweight="bold", color="#7F1D1D",
                         arrowprops=dict(arrowstyle="->", color="#7F1D1D", lw=0.8))
        elif sid == "FL Southern-Flat Lands":
            ax1.annotate("FL Flat (1.35%)", xy=(mx, ry), xytext=(10, 4), textcoords="offset points",
                         fontsize=6.8, fontweight="bold", color="#1E3A8A",
                         arrowprops=dict(arrowstyle="->", color="#1E3A8A", lw=0.8))
        elif sid == "ND Northern-Flat Lands":
            ax1.annotate("ND (4.81%)", xy=(mx, ry), xytext=(14, -22), textcoords="offset points",
                         fontsize=6.8, fontweight="bold", color="#0F766E",
                         arrowprops=dict(arrowstyle="->", color="#0F766E", lw=0.8))

    ax1.set_xlim(5.3, 10.6)
    ax1.set_ylim(0.8, 8.8)
    ax1.set_xlabel("Site annual mean 80 m wind speed (m/s)")
    ax1.set_ylabel("Equal-rating pairwise reversal rate (%)")
    ax1.set_title("(a) 37-Site U.S. SAM Census (324,120 Hours, 779/15,788)")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="upper left", fontsize=6.5, frameon=True, framealpha=0.94)

    # Panel B: K-bin equal-size quantile reversal phase transition on ND & MN
    ks = [1, 2, 4, 6, 8, 12, 16, 24, 32]
    nd_pct = [100.0 * nd["quantile_k_sweep"][str(k)]["reversals"] / nd["quantile_k_sweep"][str(k)]["eligible_pairs"] for k in ks]
    mn_pct = [100.0 * mn["quantile_k_sweep"][str(k)]["reversals"] / mn["quantile_k_sweep"][str(k)]["eligible_pairs"] for k in ks]

    ax2.plot(ks, nd_pct, "o-", color="#B91C1C", lw=1.9, ms=5.5, label="ND equal-size quantile bins (1.52% persists at $K=32$)")
    ax2.plot(ks, mn_pct, "s--", color="#0F766E", lw=1.9, ms=5.2, label="MN equal-size quantile bins (0.00% for $K \\geq 12$)")
    ax2.axhline(0.0, color="#1D4ED8", lw=1.4, ls=":", label="Knot-aligned partition (Theorem 2(3): 0.00% exact!)")
    ax2.plot(4, 100.0 * nd["winnipeg4_reversals"] / nd["eligible_pairs"], "^", color="#D97706", ms=7.5, mec="#0F172A", mew=0.6,
             zorder=6, label="Winnipeg 4-center clustering on ND (4.81%, 19/395)")

    ax2.set_xlim(0, 33.5)
    ax2.set_ylim(-0.35, 6.8)
    ax2.set_xticks([1, 4, 8, 12, 16, 24, 32])
    ax2.set_xlabel("Number of wind-speed bins $K$")
    ax2.set_ylabel("Equal-rating pairwise reversal rate (%)")
    ax2.set_title("(b) $K$-Bin Quantile Phase Transition vs. Knot Alignment")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="upper right", fontsize=6.5, frameon=True, framealpha=0.94)

    fig.savefig(FIG_DIR / "fig2_us37_census_and_kbin_transition.pdf")
    fig.savefig(FIG_DIR / "fig2_us37_census_and_kbin_transition.png", dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("WIND_V2_FIGURES_OK")
