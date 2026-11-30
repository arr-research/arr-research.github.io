"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 formal certificate
lean/ScreeningMassCerts.lean for YM-85 (ARR-2026-0HA9ZD2SWC9X2B63).
Every check uses `ile := decide (a <= b)` and `ilt := decide (a < b)`, proved strictly by `rfl`.
"""

import json
import os
from fractions import Fraction

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "certs_screening_mass.json")
LEAN_DIR = os.path.join(BASE_DIR, "lean")
os.makedirs(LEAN_DIR, exist_ok=True)
LEAN_PATH = os.path.join(LEAN_DIR, "ScreeningMassCerts.lean")


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    t1 = data["table1_2d_thermal"]
    t2 = data["table2_1d_suN"]
    t3 = data["table3_4d_be"]

    lines = [
        "-- YM-85 (ARR-2026-0HA9ZD2SWC9X2B63): Standalone zero-import, zero-axiom Lean 4.36.0",
        "-- formal certificate for all 24 exported discrete inequalities and exact rational",
        "-- Bakry-Emery spatial screening bounds (proved strictly by rfl).",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "",
        "structure T1Row where",
        "  mNum : Int",
        "  mDen : Int",
        "  ns : Int",
        "  nt : Int",
        "  z : Int",
        "  mthLo : Int",
        "  mthHi : Int",
        "  cscrLo : Int",
        "  cscrHi : Int",
        "  phiSqLo : Int",
        "  phiSqHi : Int",
        "  cinfLo : Int",
        "  cinfHi : Int",
        "",
        "structure T2Row where",
        "  nCol : Int",
        "  mNum : Int",
        "  mDen : Int",
        "  ns : Int",
        "  z : Int",
        "  cscrLo : Int",
        "  cscrHi : Int",
        "  phiSqLo : Int",
        "  phiSqHi : Int",
        "  cinfLo : Int",
        "  cinfHi : Int",
        "",
        "structure T3Row where",
        "  nCol : Int",
        "  nf : Int",
        "  mVal : Int",
        "  z : Int",
        "  kNum : Int",
        "  kDen : Int",
        "  kappaLo : Int",
        "  bLo : Int",
        "  bHi : Int",
        "  nvLo : Int",
        "  nvHi : Int",
        "  cLo : Int",
        "  cHi : Int",
        "  gLo : Int",
        "  gHi : Int",
        "",
        "def SCALE12 : Int := 1000000000000",
        "def SCALE24 : Int := 1000000000000000000000000",
        "def SCALE4  : Int := 10000",
        "",
        "def checkT1 (r : T1Row) : Bool :=",
        "  ilt 0 r.mthLo && ile r.mthLo r.mthHi &&",
        "  ilt 0 r.cscrLo && ile r.cscrLo r.cscrHi &&",
        "  ile r.cscrHi r.phiSqHi &&",
        "  ile r.phiSqLo r.phiSqHi &&",
        "  ilt 0 r.cinfLo && ile r.cinfLo r.cinfHi",
        "",
        "def checkT2 (r : T2Row) : Bool :=",
        "  ilt 0 r.cscrLo && ile r.cscrLo r.cscrHi &&",
        "  ile r.cscrHi r.phiSqHi &&",
        "  ile r.phiSqLo r.phiSqHi &&",
        "  ilt 0 r.cinfLo && ile r.cinfLo r.cinfHi",
        "",
        "def checkT3 (r : T3Row) : Bool :=",
        "  let kapOk := ilt 0 r.kNum && ilt 0 r.kDen && ile (r.kappaLo * r.kDen) (r.kNum * SCALE12)",
        "  let bOk := ilt 0 r.bLo && ile r.bLo r.bHi",
        "  -- NV*Var = B / kappa => nvLo * kNum <= bHi * kDen and bLo * kDen <= nvHi * kNum",
        "  let nvOk := ilt 0 r.nvLo && ile r.nvLo r.nvHi &&",
        "              ile (r.nvLo * r.kNum) (r.bHi * r.kDen) &&",
        "              ile (r.bLo * r.kDen) (r.nvHi * r.kNum)",
        "  -- c_scr = kappa / (2 B) => 2 * cLo * bLo * kDen <= kNum * SCALE24 * SCALE4 <= 2 * cHi * bHi * kDen",
        "  let cOk := ilt 0 r.cLo && ile r.cLo r.cHi &&",
        "             ile (2 * r.cLo * r.bLo * r.kDen) (r.kNum * SCALE24 * SCALE4) &&",
        "             ile (r.kNum * SCALE24 * SCALE4) (2 * r.cHi * r.bHi * r.kDen)",
        "  -- Gain = (6 / m^6) / B => gLo * bLo * m^6 <= 6 * SCALE24 * SCALE4 <= gHi * bHi * m^6",
        "  let m6 := r.mVal * r.mVal * r.mVal * r.mVal * r.mVal * r.mVal",
        "  let gOk := ilt 0 r.gLo && ile r.gLo r.gHi &&",
        "             ile (r.gLo * r.bLo * m6) (6 * SCALE24 * SCALE4) &&",
        "             ile (6 * SCALE24 * SCALE4) (r.gHi * r.bHi * m6)",
        "  kapOk && bOk && nvOk && cOk && gOk",
        "",
        "def table1Rows : List T1Row := [",
    ]

    for r in t1:
        lines.append(
            f"  {{ mNum := {r['m_num']}, mDen := {r['m_den']}, ns := {r['Ns']}, nt := {r['Nt']}, z := {r['z']}, "
            f"mthLo := {r['mth_lo']}, mthHi := {r['mth_hi']}, cscrLo := {r['cscr_lo']}, cscrHi := {r['cscr_hi']}, "
            f"phiSqLo := {r['phi_sq_lo']}, phiSqHi := {r['phi_sq_hi']}, cinfLo := {r['cinf_lo']}, cinfHi := {r['cinf_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["", "]", "", "def table2Rows : List T2Row := ["]

    for r in t2:
        lines.append(
            f"  {{ nCol := {r['N']}, mNum := {r['m_num']}, mDen := {r['m_den']}, ns := {r['Ns']}, z := {r['z']}, "
            f"cscrLo := {r['cscr_lo']}, cscrHi := {r['cscr_hi']}, phiSqLo := {r['phi_sq_lo']}, phiSqHi := {r['phi_sq_hi']}, "
            f"cinfLo := {r['cinf_lo']}, cinfHi := {r['cinf_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["", "]", "", "def table3Rows : List T3Row := ["]

    for r in t3:
        N, Nf, m = r["N"], r["Nf"], r["m"]
        kap_q = Fraction(N) * Fraction(26, 100) - (Fraction(Nf * (m + 1), 2 * m * m) if Nf > 0 else 0)
        lines.append(
            f"  {{ nCol := {N}, nf := {Nf}, mVal := {m}, z := {r['z']}, "
            f"kNum := {kap_q.numerator}, kDen := {kap_q.denominator}, kappaLo := {r['kappa_lo']}, "
            f"bLo := {r['B24_lo']}, bHi := {r['B24_hi']}, nvLo := {r['nv_var24_lo']}, nvHi := {r['nv_var24_hi']}, "
            f"cLo := {r['cscr4_lo']}, cHi := {r['cscr4_hi']}, gLo := {r['gain4_lo']}, gHi := {r['gain4_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "theorem ym85_table1_2d_thermal_certified : table1Rows.all checkT1 = true := rfl",
        "theorem ym85_table2_1d_suN_certified : table2Rows.all checkT2 = true := rfl",
        "theorem ym85_table3_4d_be_certified : table3Rows.all checkT3 = true := rfl",
        "theorem ym85_total_count : table1Rows.length + table2Rows.length + table3Rows.length = 24 := rfl",
        "",
        "#print axioms ym85_table1_2d_thermal_certified",
        "#print axioms ym85_table2_1d_suN_certified",
        "#print axioms ym85_table3_4d_be_certified",
        "#print axioms ym85_total_count",
        "",
    ]

    with open(LEAN_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print(f"Generated {LEAN_PATH} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
