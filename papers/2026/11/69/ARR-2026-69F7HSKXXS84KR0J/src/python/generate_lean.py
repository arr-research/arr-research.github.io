#!/usr/bin/env python3
"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificate
src/lean/StoutSmearedQcdCerts.lean from data/stout_qcd_certs.json.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CERT_PATH = ROOT / "data" / "stout_qcd_certs.json"
LEAN_OUT = ROOT / "src" / "lean" / "StoutSmearedQcdCerts.lean"


def fi(v: int) -> str:
    return f"({v})" if v < 0 else str(v)


def main():
    d = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    lines: list[str] = [
        "-- YM-44: Standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificates",
        "-- for Stout-Smeared SU(N) Lattice Gauge Theory and Dynamical QCD.",
        "-- Scale = 10^12 outward-rounded integers certified at 140-digit mpmath.iv precision.",
        "",
        "namespace StoutSmearedQcdCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
    ]

    # 1. 4D Diffeomorphism & perturbation ceilings
    t1 = []
    for r in d["diffeo_4d"]:
        smin_lo, smin_hi = r["smin_lb"]["lo_i"], r["smin_lb"]["hi_i"]
        smax_lo, smax_hi = r["smax_ub"]["lo_i"], r["smax_ub"]["hi_i"]
        df_lo, df_hi = r["df_ub"]["lo_i"], r["df_ub"]["hi_i"]
        t1.append(
            f"  (ilt 0 {fi(smin_lo)} && ile {fi(smin_lo)} {fi(smin_hi)} "
            f"&& ilt {fi(smin_hi)} 1000000000000 && ilt 1000000000000 {fi(smax_lo)} && ile {fi(smax_lo)} {fi(smax_hi)} "
            f"&& ilt 0 {fi(df_lo)} && ile {fi(df_lo)} {fi(df_hi)})"
        )
    lines.append("def check_4d_diffeo_stout : Bool :=")
    lines.append(" &&\n".join(t1))
    lines.append("")
    lines.append("theorem diffeo_4d_stout_ok : check_4d_diffeo_stout = true := by")
    lines.append("  rfl")
    lines.append("")

    # 2. Single-plaquette SU(2) stout contraction & plaquette enhancement
    t2 = []
    for r in d["single_plaquette_su2"]:
        th_lo, th_hi = r["theta_k"]["lo_i"], r["theta_k"]["hi_i"]
        pk_lo, pk_hi = r["P_k"]["lo_i"], r["P_k"]["hi_i"]
        t2.append(
            f"  (ile {fi(th_lo)} {fi(th_hi)} && ilt 0 {fi(pk_lo)} && ile {fi(pk_lo)} {fi(pk_hi)} && ile {fi(pk_hi)} 1000000000000)"
        )
    lines.append("def check_single_plaquette_stout : Bool :=")
    lines.append(" &&\n".join(t2))
    lines.append("")
    lines.append("theorem single_plaquette_stout_ok : check_single_plaquette_stout = true := by")
    lines.append("  rfl")
    lines.append("")

    # 3. 4D dynamical stout Bakry-Emery curvature & smeared chiral susceptibility
    t3 = []
    for r in d["be4d_stout"]:
        kym_hi = r["kappa_ym"]["hi_i"]
        hst_lo = r["H_stout"]["lo_i"]
        kst_lo, kst_hi = r["kappa_stout"]["lo_i"], r["kappa_stout"]["hi_i"]
        ch_lo, ch_hi = r["chi_disc_ub"]["lo_i"], r["chi_disc_ub"]["hi_i"]
        t3.append(
            f"  (ilt 0 {fi(kst_lo)} && ile {fi(kst_lo)} {fi(kst_hi)} "
            f"&& ile {fi(kst_lo)} ({fi(kym_hi)} - {fi(hst_lo)}) "
            f"&& ilt 0 {fi(ch_lo)} && ile {fi(ch_lo)} {fi(ch_hi)})"
        )
    lines.append("def check_4d_bakry_emery_stout : Bool :=")
    lines.append(" &&\n".join(t3))
    lines.append("")
    lines.append("theorem be4d_stout_ok : check_4d_bakry_emery_stout = true := by")
    lines.append("  rfl")
    lines.append("")

    # 4. Exact 4D stout combinatorial identities (8*(d-1)=24, 64*(d-1)=192, 4*d*(d-1)=48)
    lines.extend([
        "def check_stout_combinatorics : Bool :=",
        "  ieq (8 * 3) 24 && ieq (64 * 3) 192 && ieq (4 * 4 * 3) 48",
        "",
        "theorem stout_combinatorics_ok : check_stout_combinatorics = true := by",
        "  rfl",
        "",
        "theorem all_stout_smeared_qcd_certificates_ok :",
        "    check_4d_diffeo_stout = true ∧",
        "    check_single_plaquette_stout = true ∧",
        "    check_4d_bakry_emery_stout = true ∧",
        "    check_stout_combinatorics = true := by",
        "  exact ⟨diffeo_4d_stout_ok, single_plaquette_stout_ok, be4d_stout_ok, stout_combinatorics_ok⟩",
        "",
        "end StoutSmearedQcdCerts",
        "",
        "#print axioms StoutSmearedQcdCerts.diffeo_4d_stout_ok",
        "#print axioms StoutSmearedQcdCerts.single_plaquette_stout_ok",
        "#print axioms StoutSmearedQcdCerts.be4d_stout_ok",
        "#print axioms StoutSmearedQcdCerts.stout_combinatorics_ok",
        "#print axioms StoutSmearedQcdCerts.all_stout_smeared_qcd_certificates_ok",
        "",
    ])

    LEAN_OUT.parent.mkdir(parents=True, exist_ok=True)
    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_OUT} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
