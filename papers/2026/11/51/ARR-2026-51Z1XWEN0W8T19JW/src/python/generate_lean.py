"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 formal certificate
lean/VectorRhoCerts.lean for YM-87 (ARR-2026-51Z1XWEN0W8T19JW).
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "certs_vector_rho.json")
LEAN_DIR = os.path.join(BASE_DIR, "lean")
os.makedirs(LEAN_DIR, exist_ok=True)
LEAN_PATH = os.path.join(LEAN_DIR, "VectorRhoCerts.lean")


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    t1 = data["table1_2d_pi_rho"]
    t2 = data["table2_1d_suN"]
    t3 = data["table3_4d_be"]

    lines = [
        "-- YM-87 (ARR-2026-51Z1XWEN0W8T19JW): Standalone zero-import, zero-axiom Lean 4.36.0",
        "-- formal certificate for all 24 exported discrete inequalities and exact rational",
        "-- 4D Bakry-Emery pi/rho/Delta concentration bounds (proved strictly by rfl).",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "",
        "structure T1Row where",
        "  ns : Int",
        "  nt : Int",
        "  t : Int",
        "  cpiLo : Int",
        "  cpiHi : Int",
        "  crhoLo : Int",
        "  crhoHi : Int",
        "  delLo : Int",
        "  delHi : Int",
        "  phiSqLo : Int",
        "  phiSqHi : Int",
        "",
        "structure T2Row where",
        "  nCol : Int",
        "  nt : Int",
        "  t : Int",
        "  cpiLo : Int",
        "  cpiHi : Int",
        "  phiSqLo : Int",
        "  phiSqHi : Int",
        "  cinfLo : Int",
        "  cinfHi : Int",
        "",
        "structure T3Row where",
        "  nCol : Int",
        "  nf : Int",
        "  mVal : Int",
        "  t : Int",
        "  kNum : Int",
        "  kDen : Int",
        "  kappaLo : Int",
        "  bLo : Int",
        "  bHi : Int",
        "  nvRhoLo : Int",
        "  nvRhoHi : Int",
        "  nvDelLo : Int",
        "  nvDelHi : Int",
        "  cDelLo : Int",
        "  cDelHi : Int",
        "  gLo : Int",
        "  gHi : Int",
        "",
        "def SCALE12 : Int := 1000000000000",
        "def SCALE24 : Int := 1000000000000000000000000",
        "def SCALE4  : Int := 10000",
        "",
        "def checkT1 (r : T1Row) : Bool :=",
        "  ilt 0 r.cpiLo && ile r.cpiLo r.cpiHi &&",
        "  ile r.crhoLo r.crhoHi &&",
        "  ile (-r.cpiHi) r.crhoLo && ile r.crhoHi r.cpiHi &&",
        "  ile 0 r.delLo && ile r.delLo r.delHi &&",
        "  ile (r.cpiLo - r.crhoHi) r.delHi && ile r.delLo (r.cpiHi - r.crhoLo) &&",
        "  ile r.cpiHi r.phiSqHi && ile r.phiSqLo r.phiSqHi",
        "",
        "def checkT2 (r : T2Row) : Bool :=",
        "  ilt 0 r.cpiLo && ile r.cpiLo r.cpiHi &&",
        "  ile r.cpiHi r.phiSqHi && ile r.phiSqLo r.phiSqHi &&",
        "  ilt 0 r.cinfLo && ile r.cinfLo r.cinfHi",
        "",
        "def checkT3 (r : T3Row) : Bool :=",
        "  let kapOk := ilt 0 r.kNum && ilt 0 r.kDen && ile (r.kappaLo * r.kDen) (r.kNum * SCALE12)",
        "  let bOk := ilt 0 r.bLo && ile r.bLo r.bHi",
        "  let rhoOk := ilt 0 r.nvRhoLo && ile r.nvRhoLo r.nvRhoHi &&",
        "               ile (r.nvRhoLo * r.kNum) (r.bHi * r.kDen) &&",
        "               ile (r.bLo * r.kDen) (r.nvRhoHi * r.kNum)",
        "  let delOk := ilt 0 r.nvDelLo && ile r.nvDelLo r.nvDelHi &&",
        "               ile (r.nvDelLo * r.kNum) (4 * r.bHi * r.kDen) &&",
        "               ile (4 * r.bLo * r.kDen) (r.nvDelHi * r.kNum)",
        "  let cOk := ilt 0 r.cDelLo && ile r.cDelLo r.cDelHi &&",
        "             ile (8 * r.cDelLo * r.bLo * r.kDen) (r.kNum * SCALE24 * SCALE4) &&",
        "             ile (r.kNum * SCALE24 * SCALE4) (8 * r.cDelHi * r.bHi * r.kDen)",
        "  let m6 := r.mVal * r.mVal * r.mVal * r.mVal * r.mVal * r.mVal",
        "  let gOk := ilt 0 r.gLo && ile r.gLo r.gHi &&",
        "             ile (r.gLo * r.bLo * m6) (6 * SCALE24 * SCALE4) &&",
        "             ile (6 * SCALE24 * SCALE4) (r.gHi * r.bHi * m6)",
        "  kapOk && bOk && rhoOk && delOk && cOk && gOk",
        "",
        "def table1Rows : List T1Row := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ ns := {r['Ns']}, nt := {r['Nt']}, t := {r['t']}, "
            f"cpiLo := {r['cpi_lo']}, cpiHi := {r['cpi_hi']}, crhoLo := {r['crho_lo']}, crhoHi := {r['crho_hi']}, "
            f"delLo := {r['delta_lo']}, delHi := {r['delta_hi']}, phiSqLo := {r['phi_sq_lo']}, phiSqHi := {r['phi_sq_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table2Rows : List T2Row := ["]
    for r in t2:
        lines.append(
            f"  {{ nCol := {r['N']}, nt := {r['Nt']}, t := {r['t']}, "
            f"cpiLo := {r['cpi_lo']}, cpiHi := {r['cpi_hi']}, phiSqLo := {r['phi_sq_lo']}, phiSqHi := {r['phi_sq_hi']}, "
            f"cinfLo := {r['cinf_lo']}, cinfHi := {r['cinf_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table3Rows : List T3Row := ["]
    for r in t3:
        lines.append(
            f"  {{ nCol := {r['N']}, nf := {r['Nf']}, mVal := {r['m']}, t := {r['t']}, "
            f"kNum := {r['k_num']}, kDen := {r['k_den']}, kappaLo := {r['kappa_lo']}, "
            f"bLo := {r['B24_lo']}, bHi := {r['B24_hi']}, nvRhoLo := {r['nv_rho24_lo']}, nvRhoHi := {r['nv_rho24_hi']}, "
            f"nvDelLo := {r['nv_del24_lo']}, nvDelHi := {r['nv_del24_hi']}, cDelLo := {r['cdel4_lo']}, cDelHi := {r['cdel4_hi']}, "
            f"gLo := {r['gain4_lo']}, gHi := {r['gain4_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "theorem ym87_table1_2d_pi_rho_certified : table1Rows.all checkT1 = true := rfl",
        "theorem ym87_table2_1d_suN_certified : table2Rows.all checkT2 = true := rfl",
        "theorem ym87_table3_4d_be_certified : table3Rows.all checkT3 = true := rfl",
        "theorem ym87_total_count : table1Rows.length + table2Rows.length + table3Rows.length = 24 := rfl",
        "",
        "#print axioms ym87_table1_2d_pi_rho_certified",
        "#print axioms ym87_table2_1d_suN_certified",
        "#print axioms ym87_table3_4d_be_certified",
        "#print axioms ym87_total_count",
        "",
    ]
    with open(LEAN_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print(f"Generated {LEAN_PATH} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
