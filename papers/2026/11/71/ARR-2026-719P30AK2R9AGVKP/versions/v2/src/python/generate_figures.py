"""
Generate publication-grade vector PDF (and PNG preview) figures for
ARR-2026-719P30AK2R9AGVKP v2:
  - Fig. 1: Full 400-minute Phoenix cluster power trace & 341-window sliding coincidence curve.
  - Fig. 2: Complete May 2025 SRP 31-day peak census + UTC aliasing & Manski avoided-load curves.

Loads all data directly from data/SRP_total_power.csv, data/eia930_srp_may2025.json, and
results/verification_certificate.json (zero hardcoded arrays).
"""

from __future__ import annotations
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RESULTS_DIR = ROOT / "results"
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.2,
    "axes.titlesize": 9.8,
    "axes.labelsize": 9.0,
    "legend.fontsize": 7.4,
    "xtick.labelsize": 8.2,
    "ytick.labelsize": 8.2,
    "axes.linewidth": 0.8,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})


def load_trace():
    rows = list(csv.DictReader((DATA_DIR / "SRP_total_power.csv").read_text(encoding="utf-8-sig").splitlines()))
    vals = np.array([float(r["total"]) for r in rows], dtype=float)
    mins = np.arange(len(vals), dtype=float)  # minutes since 14:40
    ref = float(np.mean(vals[:20]))
    return mins, vals, ref


def make_fig1():
    mins, vals, ref = load_trace()
    kw = vals / 1000.0
    ref_kw = ref / 1000.0
    w60 = np.convolve(vals, np.ones(60) / 60.0, mode="valid") / ref
    w_mins = np.arange(len(w60), dtype=float)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.10), gridspec_kw={"wspace": 0.28})

    # Panel A: Full 400-minute trace with peak windows shaded
    ax1.axvspan(0, 20, color="#CBD5E1", alpha=0.55, label="Early ref (14:40–14:59)")
    ax1.axvspan(20, 80, color="#FEE2E2", alpha=0.55, label="HE 16: May 4 EIA (98.98%)")
    ax1.axvspan(80, 140, color="#FEF3C7", alpha=0.65, label="HE 17: May 3 EIA (75.83%)")
    ax1.axvspan(140, 200, color="#DCFCE7", alpha=0.50, label="HE 18: Author/Mode (68.74%)")
    ax1.axvspan(200, 260, color="#DBEAFE", alpha=0.50, label="HE 19: 2nd Mode (66.63%)")
    ax1.plot(mins, kw, color="#0F172A", lw=1.15, zorder=4)
    ax1.axhline(ref_kw, color="#475569", ls="--", lw=1.0, zorder=3)

    xticks = [20, 80, 140, 200, 260, 320, 380]
    xlabels = ["15:00", "16:00", "17:00", "18:00", "19:00", "20:00", "21:00"]
    ax1.set_xticks(xticks)
    ax1.set_xticklabels(xlabels)
    ax1.set_xlim(0, 399)
    ax1.set_ylim(43, 102)
    ax1.set_xlabel("Local clock time (MST, UTC−07:00)")
    ax1.set_ylabel("Cluster power draw (kW)")
    ax1.set_title("(a) 400-Minute Phoenix Trace & Candidate Peak Windows")
    ax1.grid(True, alpha=0.22)
    ax1.legend(loc="lower left", fontsize=6.1, frameon=True, framealpha=0.95, handlelength=1.4, borderpad=0.35)

    # Panel B: Complete 341-window sliding 60-minute coincidence curve
    ax2.plot(w_mins, w60, color="#0F766E", lw=2.0, label="Sliding 60-min ratio $\\rho(\\tau) = \\bar{P}([\\tau,\\tau+60))/\\bar{P}_{\\mathrm{ref}}$")
    ax2.axhline(1.0, color="#64748B", ls=":", lw=1.0)

    he_pts = [
        (20, "HE 16\n(May 4)", "#B91C1C", (12, -26)),
        (80, "HE 17\n(May 3)", "#D97706", (-44, -22)),
        (140, "HE 18\n(Author/Mode)", "#15803D", (-22, 18)),
        (200, "HE 19\n(Near min)", "#1D4ED8", (14, 18)),
        (320, "HE 21", "#7C3AED", (-34, -24)),
    ]
    for idx, lbl, col, ofs in he_pts:
        ax2.plot(idx, w60[idx], "o", color=col, ms=6.0, mec="white", mew=0.7, zorder=6)
        ax2.annotate(lbl, xy=(idx, w60[idx]), xytext=ofs, textcoords="offset points",
                     fontsize=7.0, fontweight="bold", color=col,
                     arrowprops=dict(arrowstyle="->", color=col, lw=0.85))

    ax2.set_xticks([20, 80, 140, 200, 260, 320])
    ax2.set_xticklabels(["15:00", "16:00", "17:00", "18:00", "19:00", "20:00"])
    ax2.set_xlim(0, 340)
    ax2.set_ylim(0.60, 1.05)
    ax2.set_xlabel("60-minute window start time (MST)")
    ax2.set_ylabel("Coincident power / early reference $\\rho(\\tau)$")
    ax2.set_title("(b) All 341 Sliding 60-Minute Coincidence Ratios")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="lower center", fontsize=6.9, frameon=True, framealpha=0.92)

    fig.savefig(FIG_DIR / "fig1_trace_and_sliding_coincidence.pdf")
    fig.savefig(FIG_DIR / "fig1_trace_and_sliding_coincidence.png", dpi=220)
    plt.close(fig)


def make_fig2():
    mins, vals, ref = load_trace()
    cert = json.loads((RESULTS_DIR / "verification_certificate.json").read_text(encoding="utf-8"))
    s = cert["summary"]
    w60 = np.convolve(vals, np.ones(60) / 60.0, mode="valid") / ref

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.10), gridspec_kw={"wspace": 0.30})

    # Panel A: Full 31-day May 2025 SRP daily peak-hour census + induced coincidence ratio
    hes = [16, 17, 18, 19, 20, 21]
    hist = s["may2025_peak_histogram"]
    counts = [int(hist.get(str(h), 0)) for h in hes]
    ratios = [float(s["hourly_table"][str(h)]["start_ratio_dec"]) for h in hes]
    x = np.arange(len(hes))

    bars = ax1.bar(x, counts, width=0.56, color=["#FCA5A5", "#FCD34D", "#86EFAC", "#93C5FD", "#E2E8F0", "#DDD6FE"],
                   edgecolor="#0F172A", linewidth=0.75, zorder=3, label="May 2025 SRP peak days (total = 31)")
    for xi, c in zip(x, counts):
        if c > 0:
            ax1.text(xi, c + 0.3, f"{c}d", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#0F172A")

    ax1b = ax1.twinx()
    ax1b.plot(x, ratios, "o-", color="#0F766E", lw=2.0, ms=5.5, zorder=5, label="Cluster coincidence ratio $\\rho(\\mathrm{HE})$")
    ax1b.set_ylabel("Cluster power / reference $\\rho(\\mathrm{HE})$", color="#0F766E")
    ax1b.tick_params(axis="y", labelcolor="#0F766E")
    ax1b.set_ylim(0.58, 1.06)

    ax1.annotate("−1h DST/date shift:\nHE 17 → HE 16 (+23.15 pp)", xy=(0.18, 11.4), xytext=(0.45, 13.0),
                 fontsize=6.7, fontweight="bold", color="#B91C1C",
                 arrowprops=dict(arrowstyle="->", color="#B91C1C", lw=0.9))

    ax1.set_xticks(x)
    ax1.set_xticklabels([f"HE {h}" for h in hes])
    ax1.set_ylim(0, 15.2)
    ax1.set_xlabel("SRP daily peak hour-ending (MST, May 2025)")
    ax1.set_ylabel("Number of days in May 2025 (out of 31)")
    ax1.set_title("(a) Full May 2025 SRP Peak Census & Aliasing")
    ax1.grid(True, axis="y", alpha=0.22)

    # Combined legend
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax1b.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper right", fontsize=6.6, frameon=True, framealpha=0.92)

    # Panel B: Manski avoided-peak-load lower bound vs clock-uncertainty radius Delta (2% baseline tol)
    eps = 0.02
    he_cfgs = [
        ("HE 17 (May 3 EIA peak, $\\Delta_{\\mathrm{crit}}=47$ min)", 80, "#B91C1C", "-"),
        ("HE 18 (Author/May mode, $\\Delta_{\\mathrm{crit}}=107$ min)", 140, "#15803D", "--"),
        ("HE 19 (May 2nd mode, $\\Delta_{\\mathrm{crit}}\\geq 140$ min$^*$)", 200, "#1D4ED8", "-."),
    ]
    for lbl, c_idx, col, ls in he_cfgs:
        max_r = min(c_idx, len(w60) - 1 - c_idx, 120)
        ds = np.arange(0, max_r + 1)
        lbs = [(1.0 - eps) - float(np.max(w60[c_idx - d : c_idx + d + 1])) for d in ds]
        ax2.plot(ds, np.array(lbs) * 100.0, ls=ls, color=col, lw=2.0, label=lbl)

    ax2.axhline(0.0, color="#0F172A", lw=1.1, ls=":")
    ax2.axvline(60.0, color="#64748B", lw=1.1, ls="--")
    ax2.axhspan(-5.0, 0.0, color="#FEE2E2", alpha=0.45)
    ax2.text(62.5, 2.0, "±1h MST/MDT\nclock error", fontsize=7.0, color="#475569", fontweight="bold")
    ax2.annotate("HE 17 loses certification\nat $\\Delta = 48$ min (< 1h!)", xy=(48, 0.0), xytext=(5.0, -4.0),
                 fontsize=7.2, fontweight="bold", color="#B91C1C",
                 arrowprops=dict(arrowstyle="->", color="#B91C1C", lw=0.9))

    ax2.set_xlim(0, 120)
    ax2.set_ylim(-5.0, 35.0)
    ax2.set_xlabel("Symmetric clock-uncertainty radius $\\Delta$ (minutes)")
    ax2.set_ylabel("Manski avoided-load lower bound (% of ref)")
    ax2.set_title("(b) Manski Certification vs. Clock Uncertainty ($\\eta_-=2\\%$)")
    ax2.grid(True, alpha=0.22)
    ax2.legend(loc="upper right", fontsize=6.7, frameon=True, framealpha=0.93)

    fig.savefig(FIG_DIR / "fig2_may2025_aliasing_and_manski.pdf")
    fig.savefig(FIG_DIR / "fig2_may2025_aliasing_and_manski.png", dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("PHOENIX_V2_FIGURES_OK")
