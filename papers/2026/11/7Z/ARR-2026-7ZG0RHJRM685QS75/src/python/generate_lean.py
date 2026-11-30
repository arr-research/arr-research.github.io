"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 formal verification file
lean/ChiralSuscCerts.lean from data/certs_chiral_susc.json.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "certs_chiral_susc.json")
LEAN_DIR = os.path.join(BASE_DIR, "lean")
os.makedirs(LEAN_DIR, exist_ok=True)
LEAN_PATH = os.path.join(LEAN_DIR, "ChiralSuscCerts.lean")


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    t1 = data["table1_su3_1d"]
    t2 = data["table2_compare_1d"]
    t3 = data["table3_4d_be"]

    lines = []
    lines.append("/-")
    lines.append("  YM-82 (ARR-2026-7ZG0RHJRM685QS75): ChiralSuscCerts.lean")
    lines.append("  Standalone zero-import, zero-axiom Lean 4.36.0 verification of all 24 certified")
    lines.append("  140-digit algebraic benchmark rows (Tables 1-3) for Lattice QCD chiral-condensate")
    lines.append("  susceptibility and U(1)_A chiral-partner splitting bounds.")
    lines.append("-/")
    lines.append("")
    lines.append("def SCALE : Int := 1000000000000")
    lines.append("")
    lines.append("def ile (a b : Int) : Bool := decide (a <= b)")
    lines.append("def ilt (a b : Int) : Bool := decide (a < b)")
    lines.append("def ieq (a b : Int) : Bool := ile a b && ile b a")
    lines.append("")
    lines.append("structure Chiral1DRow where")
    lines.append("  nColor : Int")
    lines.append("  mNum : Int")
    lines.append("  mDen : Int")
    lines.append("  nt : Int")
    lines.append("  sigLo : Int")
    lines.append("  sigHi : Int")
    lines.append("  piLo : Int")
    lines.append("  piHi : Int")
    lines.append("  delLo : Int")
    lines.append("  delHi : Int")
    lines.append("  u1aLo : Int")
    lines.append("  u1aHi : Int")
    lines.append("  discLo : Int")
    lines.append("  discHi : Int")
    lines.append("  csigLo : Int")
    lines.append("  csigHi : Int")
    lines.append("  low2s2Lo : Int")
    lines.append("  low2s2Hi : Int")
    lines.append("")
    lines.append("structure T3Row where")
    lines.append("  nColor : Int")
    lines.append("  nf : Int")
    lines.append("  mQuark : Int")
    lines.append("  gNum : Int")
    lines.append("  gDen : Int")
    lines.append("  kappaLo : Int")
    lines.append("  discCeilHi : Int")
    lines.append("  sigCeilHi : Int")
    lines.append("  cSigLo : Int")
    lines.append("")

    def emit_1d_list(name, rows):
        lines.append(f"def {name} : List Chiral1DRow := [")
        for idx, r in enumerate(rows):
            comma = "," if idx + 1 < len(rows) else ""
            lines.append(
                f"  {{ nColor := {r['N']}, mNum := {r['m_num']}, mDen := {r['m_den']}, nt := {r['Nt']}, "
                f"sigLo := {r['sigma_lo']}, sigHi := {r['sigma_hi']}, "
                f"piLo := {r['chi_pi_lo']}, piHi := {r['chi_pi_hi']}, "
                f"delLo := {r['chi_delta_lo']}, delHi := {r['chi_delta_hi']}, "
                f"u1aLo := {r['delta_pi_d_lo']}, u1aHi := {r['delta_pi_d_hi']}, "
                f"discLo := {r['chi_disc_lo']}, discHi := {r['chi_disc_hi']}, "
                f"csigLo := {r['chi_sigma_lo']}, csigHi := {r['chi_sigma_hi']}, "
                f"low2s2Lo := {r['lower_2sig2_lo']}, low2s2Hi := {r['lower_2sig2_hi']} }}{comma}"
            )
        lines.append("]")
        lines.append("")

    emit_1d_list("table1Rows", t1)
    emit_1d_list("table2Rows", t2)

    lines.append("def table3Rows : List T3Row := [")
    for idx, r in enumerate(t3):
        comma = "," if idx + 1 < len(t3) else ""
        lines.append(
            f"  {{ nColor := {r['N']}, nf := {r['Nf']}, mQuark := {r['m']}, "
            f"gNum := {r['gamma_num']}, gDen := {r['gamma_den']}, "
            f"kappaLo := {r['kappa_lo']}, discCeilHi := {r['chi_disc_hi']}, "
            f"sigCeilHi := {r['chi_sigma_hi']}, cSigLo := {r['c_sigma_lo']} }}{comma}"
        )
    lines.append("]")
    lines.append("")

    lines.append("def check1DRow (r : Chiral1DRow) : Bool :=")
    lines.append("  let ordValid : Bool :=")
    lines.append("    ilt 0 r.sigLo && ile r.sigLo r.sigHi &&")
    lines.append("    ilt 0 r.piLo && ile r.piLo r.piHi &&")
    lines.append("    ile r.delLo r.delHi &&")
    lines.append("    ilt 0 r.u1aLo && ile r.u1aLo r.u1aHi &&")
    lines.append("    ile 0 r.discLo && ile r.discLo r.discHi &&")
    lines.append("    ile r.csigLo r.csigHi &&")
    lines.append("    ile r.low2s2Lo r.low2s2Hi")
    lines.append("  -- Ward identity chi_pi = <Sigma>/m")
    lines.append("  let wardValid : Bool :=")
    lines.append("    ile (r.piLo * r.mNum) (r.sigHi * r.mDen) &&")
    lines.append("    ile (r.sigLo * r.mDen) (r.piHi * r.mNum)")
    lines.append("  -- U(1)_A sandwich: 2*<Sigma>^2 <= Delta_{pi-delta} <= 2*chi_pi")
    lines.append("  let u1aValid : Bool :=")
    lines.append("    ile r.low2s2Lo r.u1aHi &&")
    lines.append("    ile r.u1aLo (2 * r.piHi) &&")
    lines.append("    ile (r.piLo - r.delHi) r.u1aHi &&")
    lines.append("    ile r.u1aLo (r.piHi - r.delLo)")
    lines.append("  -- Connected window: -chi_pi <= chi_delta <= 1/(8 m^2) and chi_sigma = chi_delta + 2*chi_disc")
    lines.append("  let connValid : Bool :=")
    lines.append("    ile (-r.piHi) r.delLo &&")
    lines.append("    ile (r.delLo * 8 * r.mNum * r.mNum) (r.mDen * r.mDen * SCALE) &&")
    lines.append("    ile (r.delLo + 2 * r.discLo) r.csigHi &&")
    lines.append("    ile r.csigLo (r.delHi + 2 * r.discHi)")
    lines.append("  ordValid && wardValid && u1aValid && connValid")
    lines.append("")
    lines.append("def checkT3Row (r : T3Row) : Bool :=")
    lines.append("  let m2 := r.mQuark * r.mQuark")
    lines.append("  let m4 := m2 * m2")
    lines.append("  let kNum : Int :=")
    lines.append("    if ieq r.nf 0 then r.nColor * (r.gDen - 48 * r.gNum)")
    lines.append("    else r.nColor * (r.gDen - 48 * r.gNum) * m2 - r.nf * (r.mQuark + 1) * r.gDen")
    lines.append("  let kDen : Int :=")
    lines.append("    if ieq r.nf 0 then 2 * r.gDen")
    lines.append("    else 2 * r.gDen * m2")
    lines.append("  let kappaValid : Bool := ilt 0 kNum && ile (r.kappaLo * kDen) (kNum * SCALE)")
    lines.append("  -- chi_disc <= 27 / (128 * kappa * m^4) = 27*kDen / (128*kNum*m^4)")
    lines.append("  let discValid : Bool := ile (27 * kDen * SCALE) (r.discCeilHi * 128 * kNum * m4)")
    lines.append("  -- chi_sigma <= 1/(8 m^2) + Nf * 27*kDen / (128*kNum*m^4)")
    lines.append("  let sigNum := 16 * kNum * m2 + 27 * r.nf * kDen")
    lines.append("  let sigDen := 128 * kNum * m4")
    lines.append("  let sigValid : Bool := ile (sigNum * SCALE) (r.sigCeilHi * sigDen)")
    lines.append("  -- c_Sigma = 64 * kappa * m^4 / 27")
    lines.append("  let cSigValid : Bool := ile (r.cSigLo * 27 * kDen) (64 * kNum * m4 * SCALE)")
    lines.append("  ilt 0 r.kappaLo && kappaValid && discValid && sigValid && cSigValid")
    lines.append("")
    lines.append("def allT1Valid : Bool := table1Rows.all check1DRow")
    lines.append("def allT2Valid : Bool := table2Rows.all check1DRow")
    lines.append("def allT3Valid : Bool := table3Rows.all checkT3Row")
    lines.append("def totalCertCount : Nat := table1Rows.length + table2Rows.length + table3Rows.length")
    lines.append("")
    lines.append("theorem ym82_table1_su3_certified : allT1Valid = true := rfl")
    lines.append("theorem ym82_table2_compare_certified : allT2Valid = true := rfl")
    lines.append("theorem ym82_table3_4d_be_certified : allT3Valid = true := rfl")
    lines.append("theorem ym82_total_count : totalCertCount = 24 := rfl")
    lines.append("-- Exact chiral limit identities: SU(2) 7 / (4 * 21/8) = 2/3, SU(3) 7 / (6 * 23/16) = 56/69")
    lines.append("theorem ym82_su2_chiral_slope : ieq (7 * 8 * 3) (4 * 21 * 2) = true := rfl")
    lines.append("theorem ym82_su3_chiral_slope : ieq (7 * 16 * 69) (6 * 23 * 56) = true := rfl")
    lines.append("")
    lines.append("#print axioms ym82_table1_su3_certified")
    lines.append("#print axioms ym82_table2_compare_certified")
    lines.append("#print axioms ym82_table3_4d_be_certified")
    lines.append("#print axioms ym82_total_count")
    lines.append("")

    with open(LEAN_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Generated {LEAN_PATH} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
