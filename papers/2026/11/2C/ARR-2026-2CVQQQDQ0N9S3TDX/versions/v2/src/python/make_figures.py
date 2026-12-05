#!/usr/bin/env python3
"""Generate publication-quality dual-panel figure from verification_report.json."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    rep = json.loads((root / "verification_report.json").read_text(encoding="utf-8"))

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.labelsize": 10,
        "axes.titlesize": 10.5,
        "legend.fontsize": 8.2,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=240)

    # Panel (a): Exact Binary-Box Partition (Z, S, D) as fraction of 3^n for optimal codes n=1..5
    profs = rep["pillar1_codes_and_boxes"]["optimal_codes_verified"]
    ns = [p["n"] for p in profs]
    x = np.arange(len(ns))
    z_frac = [100.0 * p["Z"] / p["three_pow_n"] for p in profs]
    s_frac = [100.0 * p["S"] / p["three_pow_n"] for p in profs]
    d_frac = [100.0 * p["D"] / p["three_pow_n"] for p in profs]

    w = 0.56
    ax1.bar(x, d_frac, w, label=r"Double-occupied boxes $D / 3^n$", color="#1b5e91", edgecolor="black", linewidth=0.5)
    ax1.bar(x, s_frac, w, bottom=d_frac, label=r"Single-occupied boxes $S / 3^n$", color="#e69f00", edgecolor="black", linewidth=0.5)
    bottom_z = [d + s for d, s in zip(d_frac, s_frac)]
    ax1.bar(x, z_frac, w, bottom=bottom_z, label=r"Empty boxes $Z / 3^n$", color="#c9d6df", edgecolor="black", linewidth=0.5)

    for i, p in enumerate(profs):
        lbl = f"M={p['M']}\n({p['Z']},{p['S']},{p['D']})"
        ax1.text(x[i], 103.0, lbl, ha="center", va="bottom", fontsize=7.5)

    ax1.set_xticks(x)
    ax1.set_xticklabels([f"n={n}\n($3^n={p['three_pow_n']}$)" for n, p in zip(ns, profs)], fontsize=8.5)
    ax1.set_ylim(0, 124)
    ax1.set_ylabel("Share of all $3^n$ binary boxes (%)")
    ax1.set_title("(a) Optimal Trifferent Codes: Exact $(Z, S, D)$ Partition")
    ax1.legend(loc="lower left", framealpha=0.92)
    ax1.grid(axis="y", linestyle=":", alpha=0.45)

    # Panel (b): Exact Rational Artanh Enclosure Precision (-log10 width) vs q
    encs = rep["pillar4_artanh_enclosures"]["enclosures"]
    styles = {
        "ln_2": (r"$\ln 2$ ($\chi = 1/3$)", "#1b5e91", "o-"),
        "ln_9_over_5": (r"$\ln(9/5)$ ($\chi = 2/7$)", "#2b8a3e", "s--"),
        "ln_3_over_2": (r"$\ln(3/2)$ ($\chi = 1/5$)", "#d95f02", "^-."),
        "ln_1_162579": (r"$\ln(1.162579)$ ($\chi \approx 0.0752$)", "#7b2cbf", "D-"),
    }
    for e in encs:
        qs = [lv["q"] for lv in e["levels"]]
        prec = [lv["width_lt_10_neg"] for lv in e["levels"]]
        label, color, fmt = styles[e["name"]]
        ax2.plot(qs, prec, fmt, color=color, linewidth=1.8, markersize=5.5, label=label)

    ax2.set_xticks([2, 4, 8, 12])
    ax2.set_xlabel("Artanh truncation order $q$")
    ax2.set_ylabel(r"Certified decimal digits ($-\lfloor \log_{10}(\mathrm{width}) \rfloor$)")
    ax2.set_title("(b) Universal Geometric Tail Precision (Theorem 17)")
    ax2.legend(loc="upper left", framealpha=0.92)
    ax2.grid(True, linestyle=":", alpha=0.45)

    plt.tight_layout(pad=1.2)
    out = root / "paper" / "fig1_trifferent_certificates.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=240)
    plt.close(fig)
    print(f"[OK] Saved {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
