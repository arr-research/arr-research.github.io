#!/usr/bin/env python3
"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificate
src/lean/CloverQcdCerts.lean from data/clover_qcd_certs.json.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CERT_PATH = ROOT / "data" / "clover_qcd_certs.json"
LEAN_OUT = ROOT / "src" / "lean" / "CloverQcdCerts.lean"


def fi(v: int) -> str:
    return f"({v})" if v < 0 else str(v)


def main():
    d = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    lines: list[str] = [
        "-- YM-42: Standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificates",
        "-- for Clover-Improved (Sheikholeslami-Wohlert) SU(N) Lattice QCD.",
        "-- Scale = 10^12 outward-rounded integers certified at 140-digit mpmath.iv precision.",
        "",
        "namespace CloverQcdCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
    ]

    # 1. 4D All-coupling positivity window & Abelian vs non-Abelian dichotomy
    t1 = []
    for r in d["all_beta_4d"]:
        dna_lo, dna_hi = r["delta_na"]["lo_i"], r["delta_na"]["hi_i"]
        dab_lo, dab_hi = r["delta_ab"]["lo_i"], r["delta_ab"]["hi_i"]
        dc_lo, dc_hi = r["df_dc_ub"]["lo_i"], r["df_dc_ub"]["hi_i"]
        ds_lo, ds_hi = r["df_shift_ub"]["lo_i"], r["df_shift_ub"]["hi_i"]
        t1.append(
            f"  (ilt 0 {fi(dna_lo)} && ile {fi(dna_lo)} {fi(dna_hi)} "
            f"&& ilt {fi(dna_hi)} {fi(dab_lo)} && ile {fi(dab_lo)} {fi(dab_hi)} "
            f"&& ilt 0 {fi(dc_lo)} && ile {fi(dc_lo)} {fi(dc_hi)} "
            f"&& ilt 0 {fi(ds_lo)} && ile {fi(ds_lo)} {fi(ds_hi)})"
        )
    lines.append("def check_4d_all_beta_clover : Bool :=")
    lines.append(" &&\n".join(t1))
    lines.append("")
    lines.append("theorem all_beta_4d_clover_ok : check_4d_all_beta_clover = true := by")
    lines.append("  rfl")
    lines.append("")

    # 2. 2D constant SU(2) 4-plaquette clover average (peak ||M_clov|| = 1/4 at r = 1/2!)
    t2 = []
    for r in d["exact_2d_su2"]:
        fn_lo, fn_hi = r["f_norm"]["lo_i"], r["f_norm"]["hi_i"]
        mn_lo, mn_hi = r["m_clov_norm"]["lo_i"], r["m_clov_norm"]["hi_i"]
        dt_lo, dt_hi = r["det_k0"]["lo_i"], r["det_k0"]["hi_i"]
        dp_hi = r["delta_2d_pow4"]["hi_i"]
        c = (
            f"(ilt 0 {fi(fn_lo)} && ile {fi(fn_lo)} {fi(fn_hi)} && ile {fi(fn_hi)} 500000000000 "
            f"&& ilt 0 {fi(mn_lo)} && ile {fi(mn_lo)} {fi(mn_hi)} && ile {fi(mn_hi)} 250000000000 "
            f"&& ile {fi(dp_hi)} {fi(dt_lo)} && ile {fi(dt_lo)} {fi(dt_hi)})"
        )
        if r["sin2_alpha"] == "1/2":
            c = f"({c} && ieq {fi(mn_lo)} 250000000000 && ieq {fi(mn_hi)} 250000000000 && ieq {fi(fn_lo)} 500000000000 && ieq {fi(fn_hi)} 500000000000)"
        t2.append("  " + c)
    lines.append("def check_2d_constant_su2_clover : Bool :=")
    lines.append(" &&\n".join(t2))
    lines.append("")
    lines.append("theorem exact_2d_su2_clover_ok : check_2d_constant_su2_clover = true := by")
    lines.append("  rfl")
    lines.append("")

    # 3. 4D dynamical clover Bakry-Emery curvature & susceptibility ceiling
    t3 = []
    for r in d["be4d_clover"]:
        kym_hi = r["kappa_ym"]["hi_i"]
        hsw_lo = r["H_sw"]["lo_i"]
        ksw_lo, ksw_hi = r["kappa_sw"]["lo_i"], r["kappa_sw"]["hi_i"]
        ch_lo, ch_hi = r["chi_csw_ub"]["lo_i"], r["chi_csw_ub"]["hi_i"]
        t3.append(
            f"  (ilt 0 {fi(ksw_lo)} && ile {fi(ksw_lo)} {fi(ksw_hi)} "
            f"&& ile {fi(ksw_lo)} ({fi(kym_hi)} - {fi(hsw_lo)}) "
            f"&& ilt 0 {fi(ch_lo)} && ile {fi(ch_lo)} {fi(ch_hi)})"
        )
    lines.append("def check_4d_bakry_emery_clover : Bool :=")
    lines.append(" &&\n".join(t3))
    lines.append("")
    lines.append("theorem be4d_clover_ok : check_4d_bakry_emery_clover = true := by")
    lines.append("  rfl")
    lines.append("")

    # 4. Exact 4D algebraic coefficient identities (6 plaquettes/link, 4 corners, 24 HS, 48 trace norm)
    lines.extend([
        "def check_clover_combinatorics : Bool :=",
        "  ieq (6 * 4) 24 && ieq (2 * 24) 48 && ieq (2 * 48) 96 && ieq (4 * 3 * 3 * 2) 72",
        "",
        "theorem clover_combinatorics_ok : check_clover_combinatorics = true := by",
        "  rfl",
        "",
        "theorem all_clover_qcd_certificates_ok :",
        "    check_4d_all_beta_clover = true ∧",
        "    check_2d_constant_su2_clover = true ∧",
        "    check_4d_bakry_emery_clover = true ∧",
        "    check_clover_combinatorics = true := by",
        "  exact ⟨all_beta_4d_clover_ok, exact_2d_su2_clover_ok, be4d_clover_ok, clover_combinatorics_ok⟩",
        "",
        "end CloverQcdCerts",
        "",
        "#print axioms CloverQcdCerts.all_beta_4d_clover_ok",
        "#print axioms CloverQcdCerts.exact_2d_su2_clover_ok",
        "#print axioms CloverQcdCerts.be4d_clover_ok",
        "#print axioms CloverQcdCerts.clover_combinatorics_ok",
        "#print axioms CloverQcdCerts.all_clover_qcd_certificates_ok",
        "",
    ])

    LEAN_OUT.parent.mkdir(parents=True, exist_ok=True)
    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_OUT} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
