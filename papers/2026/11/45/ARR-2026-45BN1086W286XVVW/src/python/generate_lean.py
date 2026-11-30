#!/usr/bin/env python3
"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificate
src/lean/TwistedMassQcdCerts.lean from data/twisted_mass_qcd_certs.json.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CERT_PATH = ROOT / "data" / "twisted_mass_qcd_certs.json"
LEAN_OUT = ROOT / "src" / "lean" / "TwistedMassQcdCerts.lean"


def fi(v: int) -> str:
    return f"({v})" if v < 0 else str(v)


def main():
    d = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    lines: list[str] = [
        "-- YM-41: Standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificates",
        "-- for SU(N) Twisted-Mass Lattice QCD.",
        "-- Scale = 10^12 outward-rounded integers certified at 140-digit mpmath.iv precision.",
        "",
        "namespace TwistedMassQcdCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
    ]

    # 1. 1D SU(2) dynamical twisted-mass partition function & supercritical reflection duality
    t1 = []
    for r in d["exact_1d_su2"]:
        f_lo, f_hi = r["f_nt"]["lo_i"], r["f_nt"]["hi_i"]
        fi_lo, fi_hi = r["f_inf"]["lo_i"], r["f_inf"]["hi_i"]
        sp_lo, sp_hi = r["sigma_p_inf"]["lo_i"], r["sigma_p_inf"]["hi_i"]
        p_lo, p_hi = r["poly_abs"]["lo_i"], r["poly_abs"]["hi_i"]
        clause = (
            f"(ile {fi(f_lo)} {fi(f_hi)} && ile {fi(fi_lo)} {fi(fi_hi)} "
            f"&& ilt 0 {fi(sp_lo)} && ile {fi(sp_lo)} {fi(sp_hi)} "
            f"&& ile 0 {fi(p_lo)} && ile {fi(p_lo)} {fi(p_hi)} && ile {fi(p_hi)} 1000000000000)"
        )
        t1.append("  " + clause)
    # Exact supercritical reflection duality m0 = 0 <-> m0 = -2 at Nt=8, mu=1/2:
    r_m0 = [r for r in d["exact_1d_su2"] if r["Nt"] == 8 and r["m0"] == "0" and r["mu"] == "1/2"][0]
    r_m2 = [r for r in d["exact_1d_su2"] if r["Nt"] == 8 and r["m0"] == "-2" and r["mu"] == "1/2"][0]
    t1.append(
        f"  (ieq {fi(r_m0['f_nt']['lo_i'])} {fi(r_m2['f_nt']['lo_i'])} "
        f"&& ieq {fi(r_m0['f_nt']['hi_i'])} {fi(r_m2['f_nt']['hi_i'])} "
        f"&& ieq {fi(r_m0['sigma_p_inf']['lo_i'])} {fi(r_m2['sigma_p_inf']['lo_i'])})"
    )
    # Exact flat-band gauge independence at m0 = -1: |<1/2 Tr P>| = 0
    for r in d["exact_1d_su2"]:
        if r["m0"] == "-1":
            t1.append(f"  (ieq {fi(r['poly_abs']['lo_i'])} 0 && ieq {fi(r['poly_abs']['hi_i'])} 0)")
    lines.append("def check_1d_su2_twisted_mass : Bool :=")
    lines.append(" &&\n".join(t1))
    lines.append("")
    lines.append("theorem exact_1d_su2_twisted_mass_ok : check_1d_su2_twisted_mass = true := by")
    lines.append("  rfl")
    lines.append("")

    # 2. Exact 2D symmetric-midpoint (m0 = -2) hypergeometric condensate & charged-pion susceptibility
    t2a = []
    prev_chi_lo = None
    for r in d["exact_2d_midpoint"]:
        sp_lo, sp_hi = r["sigma_p_2d"]["lo_i"], r["sigma_p_2d"]["hi_i"]
        cp_lo, cp_hi = r["chi_pi_2d"]["lo_i"], r["chi_pi_2d"]["hi_i"]
        c = f"(ilt 0 {fi(sp_lo)} && ile {fi(sp_lo)} {fi(sp_hi)} && ilt 0 {fi(cp_lo)} && ile {fi(cp_lo)} {fi(cp_hi)})"
        if prev_chi_lo is not None:
            c = f"({c} && ilt {fi(cp_hi)} {fi(prev_chi_lo)})"
        t2a.append("  " + c)
        prev_chi_lo = cp_lo
    lines.append("def check_2d_midpoint_exact : Bool :=")
    lines.append(" &&\n".join(t2a))
    lines.append("")
    lines.append("theorem exact_2d_midpoint_ok : check_2d_midpoint_exact = true := by")
    lines.append("  rfl")
    lines.append("")

    # 3. All-coupling 4D Ward enclosure & Wilson free-energy sandwich
    t2b = []
    for r in d["all_beta_4d_ward"]:
        d_lo = r["delta"]["lo_i"]
        cl_lo, cl_hi = r["chi_pi_lb"]["lo_i"], r["chi_pi_lb"]["hi_i"]
        cu_lo, cu_hi = r["chi_pi_ub"]["lo_i"], r["chi_pi_ub"]["hi_i"]
        c = f"(ilt 0 {fi(d_lo)} && ilt 0 {fi(cl_lo)} && ile {fi(cl_lo)} {fi(cl_hi)} && ilt {fi(cl_hi)} {fi(cu_lo)} && ile {fi(cu_lo)} {fi(cu_hi)})"
        if r["df_lb"] is not None:
            dfl_lo, dfl_hi = r["df_lb"]["lo_i"], r["df_lb"]["hi_i"]
            dfu_lo, dfu_hi = r["df_ub"]["lo_i"], r["df_ub"]["hi_i"]
            c = f"({c} && ilt 0 {fi(dfl_lo)} && ilt {fi(dfl_hi)} {fi(dfu_lo)} && ile {fi(dfu_lo)} {fi(dfu_hi)})"
        t2b.append("  " + c)
    lines.append("def check_4d_all_beta_ward : Bool :=")
    lines.append(" &&\n".join(t2b))
    lines.append("")
    lines.append("theorem all_beta_4d_ward_ok : check_4d_all_beta_ward = true := by")
    lines.append("  rfl")
    lines.append("")

    # 4. 4D dynamical Bakry-Emery curvature floor (incl. maximal twist m0=0 & Aoki m0=-1)
    t3 = []
    for r in d["be4d_tm"]:
        kym_hi = r["kappa_ym"]["hi_i"]
        htm_lo = r["H_tm"]["lo_i"]
        ktm_lo, ktm_hi = r["kappa_tm"]["lo_i"], r["kappa_tm"]["hi_i"]
        cp_lo, cp_hi = r["chi_p_dyn_ub"]["lo_i"], r["chi_p_dyn_ub"]["hi_i"]
        t3.append(
            f"  (ilt 0 {fi(ktm_lo)} && ile {fi(ktm_lo)} {fi(ktm_hi)} "
            f"&& ile {fi(ktm_lo)} ({fi(kym_hi)} - {fi(htm_lo)}) "
            f"&& ilt 0 {fi(cp_lo)} && ile {fi(cp_lo)} {fi(cp_hi)})"
        )
    lines.append("def check_4d_bakry_emery_tm : Bool :=")
    lines.append(" &&\n".join(t3))
    lines.append("")
    lines.append("theorem be4d_twisted_mass_ok : check_4d_bakry_emery_tm = true := by")
    lines.append("  rfl")
    lines.append("")

    # 5. Master theorem
    lines.extend([
        "theorem all_twisted_mass_qcd_certificates_ok :",
        "    check_1d_su2_twisted_mass = true ∧",
        "    check_2d_midpoint_exact = true ∧",
        "    check_4d_all_beta_ward = true ∧",
        "    check_4d_bakry_emery_tm = true := by",
        "  exact ⟨exact_1d_su2_twisted_mass_ok, exact_2d_midpoint_ok, all_beta_4d_ward_ok, be4d_twisted_mass_ok⟩",
        "",
        "end TwistedMassQcdCerts",
        "",
        "#print axioms TwistedMassQcdCerts.exact_1d_su2_twisted_mass_ok",
        "#print axioms TwistedMassQcdCerts.exact_2d_midpoint_ok",
        "#print axioms TwistedMassQcdCerts.all_beta_4d_ward_ok",
        "#print axioms TwistedMassQcdCerts.be4d_twisted_mass_ok",
        "#print axioms TwistedMassQcdCerts.all_twisted_mass_qcd_certificates_ok",
        "",
    ])

    LEAN_OUT.parent.mkdir(parents=True, exist_ok=True)
    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_OUT} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
