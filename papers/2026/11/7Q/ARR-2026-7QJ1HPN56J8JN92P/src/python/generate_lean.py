"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 formal certificate
lean/GlueballPlaqCerts.lean for YM-86 (ARR-2026-7QJ1HPN56J8JN92P).
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "certs_glueball.json")
LEAN_DIR = os.path.join(BASE_DIR, "lean")
os.makedirs(LEAN_DIR, exist_ok=True)
LEAN_PATH = os.path.join(LEAN_DIR, "GlueballPlaqCerts.lean")


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    t1 = data["table1_2d_su2"]
    t2 = data["table2_2d_su3_thermo"]
    t3 = data["table3_4d_be"]

    lines = [
        "-- YM-86 (ARR-2026-7QJ1HPN56J8JN92P): Standalone zero-import, zero-axiom Lean 4.36.0",
        "-- formal certificate for all 26 exported discrete inequalities and exact rational",
        "-- 4D Bakry-Emery 0++ glueball bounds (proved strictly by rfl).",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "",
        "structure T1Row where",
        "  betaNum : Int",
        "  lVal : Int",
        "  pLo : Int",
        "  pHi : Int",
        "  varLo : Int",
        "  varHi : Int",
        "  cppLo : Int",
        "  cppHi : Int",
        "  chiLo : Int",
        "  chiHi : Int",
        "",
        "structure T2Row where",
        "  betaNum : Int",
        "  u3Lo : Int",
        "  u3Hi : Int",
        "  chi3Lo : Int",
        "  chi3Hi : Int",
        "  u2Lo : Int",
        "  u2Hi : Int",
        "  chi2Lo : Int",
        "  chi2Hi : Int",
        "",
        "structure T3Row where",
        "  nCol : Int",
        "  nf : Int",
        "  kNum : Int",
        "  kDen : Int",
        "  kappaLo : Int",
        "  chiHi : Int",
        "  corrHi : Int",
        "  cOLo : Int",
        "  cCLo : Int",
        "",
        "def SCALE : Int := 1000000000000",
        "",
        "def checkT1 (r : T1Row) : Bool :=",
        "  let area := r.lVal * r.lVal",
        "  ilt 0 r.pLo && ile r.pLo r.pHi && ile r.pHi SCALE &&",
        "  ilt 0 r.varLo && ile r.varLo r.varHi &&",
        "  ile 0 r.cppLo && ile r.cppLo r.cppHi &&",
        "  ilt 0 r.chiLo && ile r.chiLo r.chiHi &&",
        "  ile (r.varLo + (area - 1) * r.cppLo) r.chiHi &&",
        "  ile r.chiLo (r.varHi + (area - 1) * r.cppHi)",
        "",
        "def checkT2 (r : T2Row) : Bool :=",
        "  ilt 0 r.u3Lo && ile r.u3Lo r.u3Hi && ile r.u3Hi SCALE &&",
        "  ilt 0 r.chi3Lo && ile r.chi3Lo r.chi3Hi &&",
        "  ilt 0 r.u2Lo && ile r.u2Lo r.u2Hi && ile r.u2Hi SCALE &&",
        "  ilt 0 r.chi2Lo && ile r.chi2Lo r.chi2Hi",
        "",
        "def checkT3 (r : T3Row) : Bool :=",
        "  let kapOk := ilt 0 r.kNum && ilt 0 r.kDen && ile (r.kappaLo * r.kDen) (r.kNum * SCALE)",
        "  -- chi_ceil = 16 / (3 N kappa) => 16 * kDen * SCALE <= 3 * N * kNum * chiHi",
        "  let chiOk := ile (16 * r.kDen * SCALE) (3 * r.nCol * r.kNum * r.chiHi)",
        "  -- corr_ceil = 64 / (3 N kappa) => 64 * kDen * SCALE <= 3 * N * kNum * corrHi",
        "  let corrOk := ile (64 * r.kDen * SCALE) (3 * r.nCol * r.kNum * r.corrHi)",
        "  -- cO = 3 N kappa / 32 => 32 * kDen * cOLo <= 3 * N * kNum * SCALE",
        "  let cOOk := ile (32 * r.kDen * r.cOLo) (3 * r.nCol * r.kNum * SCALE)",
        "  -- cC = 3 N kappa / 128 => 128 * kDen * cCLo <= 3 * N * kNum * SCALE",
        "  let cCOk := ile (128 * r.kDen * r.cCLo) (3 * r.nCol * r.kNum * SCALE)",
        "  kapOk && chiOk && corrOk && cOOk && cCOk",
        "",
        "def table1Rows : List T1Row := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ betaNum := {r['beta_num']}, lVal := {r['L']}, pLo := {r['P_lo']}, pHi := {r['P_hi']}, "
            f"varLo := {r['var_lo']}, varHi := {r['var_hi']}, cppLo := {r['cpp_lo']}, cppHi := {r['cpp_hi']}, "
            f"chiLo := {r['chi_lo']}, chiHi := {r['chi_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table2Rows : List T2Row := ["]
    for r in t2:
        lines.append(
            f"  {{ betaNum := {r['beta_num']}, u3Lo := {r['u3_lo']}, u3Hi := {r['u3_hi']}, "
            f"chi3Lo := {r['chi3_lo']}, chi3Hi := {r['chi3_hi']}, u2Lo := {r['u2_lo']}, u2Hi := {r['u2_hi']}, "
            f"chi2Lo := {r['chi2_lo']}, chi2Hi := {r['chi2_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table3Rows : List T3Row := ["]
    for r in t3:
        lines.append(
            f"  {{ nCol := {r['N']}, nf := {r['Nf']}, kNum := {r['k_num']}, kDen := {r['k_den']}, "
            f"kappaLo := {r['kappa_lo']}, chiHi := {r['chi_hi']}, corrHi := {r['corr_hi']}, "
            f"cOLo := {r['cO_lo']}, cCLo := {r['cC_lo']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "theorem ym86_table1_2d_su2_certified : table1Rows.all checkT1 = true := rfl",
        "theorem ym86_table2_2d_su3_certified : table2Rows.all checkT2 = true := rfl",
        "theorem ym86_table3_4d_be_certified : table3Rows.all checkT3 = true := rfl",
        "theorem ym86_total_count : table1Rows.length + table2Rows.length + table3Rows.length = 26 := rfl",
        "",
        "#print axioms ym86_table1_2d_su2_certified",
        "#print axioms ym86_table2_2d_su3_certified",
        "#print axioms ym86_table3_4d_be_certified",
        "#print axioms ym86_total_count",
        "",
    ]
    with open(LEAN_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print(f"Generated {LEAN_PATH} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
