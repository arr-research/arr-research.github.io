"""Generate standalone zero-import, zero-axiom Lean 4.36.0 certificate checker for YM-89."""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "certs_qgp_pressure.json")
LEAN_DIR = os.path.join(BASE_DIR, "lean")
os.makedirs(LEAN_DIR, exist_ok=True)
LEAN_PATH = os.path.join(LEAN_DIR, "QgpPressureCerts.lean")


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    t1 = data["table1_2d_qgp"]
    t2 = data["table2_1d_suN"]
    t3 = data["table3_4d_be"]

    lines = [
        "/-- YM-89 (ARR-2026-4KD9JT8Z049YBTE3): Standalone zero-import, zero-axiom Lean 4.36.0",
        "    certificate checker for all 24 exported discrete/rational bounds on finite-temperature",
        "    lattice QCD QGP energy density, pressure, and enthalpy anisotropy. All proofs close by `rfl`. -/",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "",
        "structure T1Row where",
        "  eLo : Int",
        "  eHi : Int",
        "  sLo : Int",
        "  sHi : Int",
        "  aLo : Int",
        "  aHi : Int",
        "  lLo : Int",
        "  lHi : Int",
        "",
        "structure T2Row where",
        "  eLo : Int",
        "  eHi : Int",
        "  iLo : Int",
        "  iHi : Int",
        "  pLo : Int",
        "  pHi : Int",
        "",
        "structure T3Row where",
        "  kNum : Int",
        "  kDen : Int",
        "  beNum : Int",
        "  beDen : Int",
        "  baNum : Int",
        "  baDen : Int",
        "  kLo : Int",
        "  veHi : Int",
        "  vaHi : Int",
        "  ceLo : Int",
        "  caLo : Int",
        "",
        "def checkT1 (r : T1Row) : Bool :=",
        "  let s12 : Int := 1000000000000",
        "  ilt 0 r.lLo && ile r.lLo r.lHi && ile r.lLo r.eHi && ile r.eLo r.eHi && ile r.eHi s12 &&",
        "  ile 0 r.sLo && ile r.sLo r.sHi && ilt 0 r.aLo && ile r.aLo r.aHi &&",
        "  ile (r.eLo - r.sHi) r.aHi && ile r.aLo (r.eHi - r.sLo) && ile (r.eLo + r.sLo) s12",
        "",
        "def checkT2 (r : T2Row) : Bool :=",
        "  let s12 : Int := 1000000000000",
        "  ilt 0 r.eLo && ile r.eLo r.eHi && ilt r.eHi s12 &&",
        "  ilt 0 r.iLo && ile r.iLo r.iHi && ilt s12 r.pLo && ile r.pLo r.pHi",
        "",
        "def checkT3 (r : T3Row) : Bool :=",
        "  let s12 : Int := 1000000000000",
        "  ilt 0 r.kNum && ilt 0 r.kDen && ilt 0 r.kLo &&",
        "  ile (r.kLo * r.kDen) (r.kNum * s12) &&",
        "  ile (r.beNum * r.kDen * s12) (r.veHi * r.beDen * r.kNum) &&",
        "  ile (r.baNum * r.kDen * s12) (r.vaHi * r.baDen * r.kNum) &&",
        "  ile (2 * r.ceLo * r.beNum * r.kDen) (r.kNum * r.beDen * s12) &&",
        "  ile (2 * r.caLo * r.baNum * r.kDen) (r.kNum * r.baDen * s12)",
        "",
        "def allCheck {a : Type} (p : a -> Bool) : List a -> Bool",
        "  | [] => true",
        "  | x :: xs => p x && allCheck p xs",
        "",
        "def table1 : List T1Row := [",
    ]
    for i, r in enumerate(t1):
        comma = "," if i + 1 < len(t1) else ""
        lines.append(
            f"  {{ eLo := {r['eps_lo']}, eHi := {r['eps_hi']}, sLo := {r['sp_lo']}, sHi := {r['sp_hi']}, "
            f"aLo := {r['af_lo']}, aHi := {r['af_hi']}, lLo := {r['lb_lo']}, lHi := {r['lb_hi']} }}{comma}"
        )
    lines.append("]")
    lines.append("")
    lines.append("def table2 : List T2Row := [")
    for i, r in enumerate(t2):
        comma = "," if i + 1 < len(t2) else ""
        lines.append(
            f"  {{ eLo := {r['eps_lo']}, eHi := {r['eps_hi']}, iLo := {r['inf_lo']}, iHi := {r['inf_hi']}, "
            f"pLo := {r['ep_lo']}, pHi := {r['ep_hi']} }}{comma}"
        )
    lines.append("]")
    lines.append("")
    lines.append("def table3 : List T3Row := [")
    for i, r in enumerate(t3):
        comma = "," if i + 1 < len(t3) else ""
        lines.append(
            f"  {{ kNum := {r['k_num']}, kDen := {r['k_den']}, beNum := {r['be_num']}, beDen := {r['be_den']}, "
            f"baNum := {r['ba_num']}, baDen := {r['ba_den']}, kLo := {r['kappa_lo']}, "
            f"veHi := {r['ve_hi']}, vaHi := {r['va_hi']}, ceLo := {r['ce_lo']}, caLo := {r['ca_lo']} }}{comma}"
        )
    lines.extend([
        "]",
        "",
        "theorem ym89_table1_2d_qgp_certified : allCheck checkT1 table1 = true := rfl",
        "theorem ym89_table2_1d_suN_certified : allCheck checkT2 table2 = true := rfl",
        "theorem ym89_table3_4d_be_certified : allCheck checkT3 table3 = true := rfl",
        "theorem ym89_total_count : table1.length + table2.length + table3.length = 24 := rfl",
        "",
        "#print axioms ym89_table1_2d_qgp_certified",
        "#print axioms ym89_table2_1d_suN_certified",
        "#print axioms ym89_table3_4d_be_certified",
        "#print axioms ym89_total_count",
        "",
    ])

    with open(LEAN_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print(f"Generated {LEAN_PATH} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
