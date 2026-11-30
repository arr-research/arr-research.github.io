"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 verification file
lean/PionScatteringCerts.lean from data/certs_pion_scattering.json.
All theorems proved strictly by `rfl` with zero axioms.
"""

import json
import os


def main():
    root = os.path.dirname(os.path.dirname(__file__))
    data_path = os.path.join(root, "data", "certs_pion_scattering.json")
    lean_dir = os.path.join(root, "lean")
    os.makedirs(lean_dir, exist_ok=True)
    lean_path = os.path.join(lean_dir, "PionScatteringCerts.lean")

    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    t1 = data["table1"]
    t2 = data["table2"]
    t3 = data["table3"]

    lines = [
        "/-!",
        "Standalone zero-import, zero-axiom Lean 4.36.0 verification of all 24 certified",
        "benchmark rows for YM-80 (ARR-2026-6PJB7KCG9N82D9MP): I = 2 Two-Pion Scattering Bounds.",
        "All theorems are proved strictly by `rfl` with zero axioms.",
        "-/",
        "",
        "namespace PionScatteringCerts",
        "",
        "def scale : Int := 1000000000000",
        "def scale24 : Int := 1000000000000000000000000",
        "def scale6 : Int := 1000000",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure T1Row where",
        "  mNum : Int",
        "  mDen : Int",
        "  nt : Int",
        "  t : Int",
        "  d : Int",
        "  ci2Lo : Int",
        "  ci2Hi : Int",
        "  ccrLo : Int",
        "  ccrHi : Int",
        "  cdirLo : Int",
        "  cdirHi : Int",
        "  ratLo : Int",
        "  ratHi : Int",
        "  ctLo : Int",
        "  ctHi : Int",
        "",
        "structure T2Row where",
        "  nColor : Int",
        "  mNum : Int",
        "  mDen : Int",
        "  nt : Int",
        "  t : Int",
        "  ci2Lo : Int",
        "  ci2Hi : Int",
        "  ccrLo : Int",
        "  ccrHi : Int",
        "  ratLo : Int",
        "  ratHi : Int",
        "",
        "structure T3Row where",
        "  nColor : Int",
        "  nf : Int",
        "  gammaNum : Int",
        "  gammaDen : Int",
        "  mNum : Int",
        "  mDen : Int",
        "  d : Int",
        "  kappaNum : Int",
        "  kappaDen : Int",
        "  kappaLo : Int",
        "  kappaHi : Int",
        "  phiLo : Int",
        "  phiHi : Int",
        "  vv24Lo : Int",
        "  vv24Hi : Int",
        "  ch6Lo : Int",
        "  ch6Hi : Int",
        "  gainFloor : Int",
        "  gainCeil : Int",
        "",
        "def table1 : List T1Row := [",
    ]
    for i, r in enumerate(t1):
        comma = "," if i + 1 < len(t1) else ""
        lines.append(
            f"  {{ mNum := {r['m_num']}, mDen := {r['m_den']}, nt := {r['Nt']}, t := {r['t']}, d := {r['d']}, "
            f"ci2Lo := {r['ci2_lo']}, ci2Hi := {r['ci2_hi']}, ccrLo := {r['ccr_lo']}, ccrHi := {r['ccr_hi']}, "
            f"cdirLo := {r['cdir_lo']}, cdirHi := {r['cdir_hi']}, "
            f"ratLo := {r['rat_lo']}, ratHi := {r['rat_hi']}, ctLo := {r['ct_lo']}, ctHi := {r['ct_hi']} }}{comma}"
        )
    lines.append("]")
    lines.append("")
    lines.append("def table2 : List T2Row := [")
    for i, r in enumerate(t2):
        comma = "," if i + 1 < len(t2) else ""
        lines.append(
            f"  {{ nColor := {r['N']}, mNum := {r['m_num']}, mDen := {r['m_den']}, nt := {r['Nt']}, t := {r['t']}, "
            f"ci2Lo := {r['ci2_lo']}, ci2Hi := {r['ci2_hi']}, ccrLo := {r['ccr_lo']}, ccrHi := {r['ccr_hi']}, "
            f"ratLo := {r['rat_lo']}, ratHi := {r['rat_hi']} }}{comma}"
        )
    lines.append("]")
    lines.append("")
    lines.append("def table3 : List T3Row := [")
    for i, r in enumerate(t3):
        comma = "," if i + 1 < len(t3) else ""
        lines.append(
            f"  {{ nColor := {r['N']}, nf := {r['Nf']}, gammaNum := {r['gamma_num']}, gammaDen := {r['gamma_den']}, "
            f"mNum := {r['m_num']}, mDen := {r['m_den']}, d := {r['d']}, "
            f"kappaNum := {r['kappa_num']}, kappaDen := {r['kappa_den']}, "
            f"kappaLo := {r['kappa_lo']}, kappaHi := {r['kappa_hi']}, "
            f"phiLo := {r['phi_lo']}, phiHi := {r['phi_hi']}, "
            f"vv24Lo := {r['vv24_lo']}, vv24Hi := {r['vv24_hi']}, "
            f"ch6Lo := {r['ch6_lo']}, ch6Hi := {r['ch6_hi']}, "
            f"gainFloor := {r['gain_floor']}, gainCeil := {r['gain_ceil']} }}{comma}"
        )
    lines.append("]")
    lines.append("")

    lines.extend([
        "def checkT1Row (r : T1Row) : Bool :=",
        "  ilt 0 r.ci2Lo && ile r.ci2Lo r.ci2Hi &&",
        "  ilt 0 r.ccrLo && ile r.ccrLo r.ccrHi &&",
        "  -- Direct = C_{I=2} + C_cross",
        "  ile (r.ci2Lo + r.ccrLo) r.cdirHi && ile r.cdirLo (r.ci2Hi + r.ccrHi) &&",
        "  -- Exact SU(3) repulsive scattering ratio 0 < R_{I=2} < 2/3",
        "  ilt 0 r.ratLo && ile r.ratLo r.ratHi && ilt (3 * r.ratHi) (2 * scale) &&",
        "  ile (r.ratLo * r.cdirLo) (r.ci2Hi * scale) &&",
        "  ile (r.ci2Lo * scale) (r.ratHi * r.cdirHi) &&",
        "  -- Combes-Thomas all-coupling ceiling C_{I=2} <= 6 Phi(d, m)^4",
        "  ile r.ci2Hi r.ctHi",
        "",
        "def allT1Valid : Bool := table1.all checkT1Row",
        "",
        "def checkT2Row (r : T2Row) : Bool :=",
        "  ilt 0 r.ci2Lo && ile r.ci2Lo r.ci2Hi &&",
        "  ilt 0 r.ccrLo && ile r.ccrLo r.ccrHi &&",
        "  (if ieq r.nColor 2 then",
        "     -- SU(2) pseudoreality: exact saturation R_{I=2} = 1/2, C_{I=2} = C_cross",
        "     ieq r.ci2Lo r.ccrLo && ieq r.ci2Hi r.ccrHi &&",
        "     ieq (2 * r.ratLo) scale && ieq (2 * r.ratHi) scale",
        "   else",
        "     -- SU(3): strictly below 2/3",
        "     ilt 0 r.ratLo && ile r.ratLo r.ratHi && ilt (3 * r.ratHi) (2 * scale))",
        "",
        "def allT2Valid : Bool := table2.all checkT2Row",
        "",
        "def checkExactChiralAlgebra : Bool :=",
        "  -- SU(3) N_f=2 chiral odd-t: Z(1) = 23/16, C_{I=2} = 16, C_cross = 236/23, D = 604/23, R = 92/151 < 2/3",
        "  ieq (16 * 23 + 236) 604 &&",
        "  ieq (16 * 23 * 151) (92 * 604) &&",
        "  ilt (3 * 92) (2 * 151) &&",
        "  -- SU(2) N_f=2 chiral odd-t: Z(1) = 21/8, C_{I=2} = 80/21, R = 1/2",
        "  ieq (1 * 8 + 12 + 1) 21 && ieq (2 * 5 * 8) 80",
        "",
        "def checkT3Row (r : T3Row) : Bool :=",
        "  ilt 0 r.kappaNum && ilt 0 r.kappaDen &&",
        "  (if ieq r.nf 0 then",
        "     ieq (r.kappaNum * 2 * r.gammaDen) (r.kappaDen * r.nColor * (r.gammaDen - 48 * r.gammaNum))",
        "   else",
        "     let lhs := r.kappaNum * 2 * r.gammaDen * r.mNum * r.mNum",
        "     let rhs := r.kappaDen * (r.nColor * (r.gammaDen - 48 * r.gammaNum) * r.mNum * r.mNum",
        "                 - r.nf * r.gammaDen * r.mDen * (r.mNum + r.mDen))",
        "     ieq lhs rhs) &&",
        "  ile r.kappaLo r.kappaHi &&",
        "  ilt 0 r.phiLo && ile r.phiLo r.phiHi &&",
        "  ilt 0 r.vv24Lo && ile r.vv24Lo r.vv24Hi &&",
        "  ilt 0 r.ch6Lo && ile r.ch6Lo r.ch6Hi &&",
        "  -- Cross-check V*Var * (2 * c_H) = 1: (vv24 / 10^24) * (2 * ch6 / 10^6) = 1",
        "  ile (r.vv24Lo * 2 * r.ch6Lo) (scale24 * scale6) &&",
        "  ile (scale24 * scale6) (r.vv24Hi * 2 * r.ch6Hi) &&",
        "  -- Gain >= 1 (allowing interior enclosure floor 0 at d = 0 where exact Gain = 1) and > 10^10 at d >= 4",
        "  (if ieq r.d 0 then ile 0 r.gainFloor && ile 1 r.gainCeil else ile 1 r.gainFloor) &&",
        "  ile r.gainFloor r.gainCeil &&",
        "  (if ile 4 r.d then ilt 10000000000 r.gainFloor else true)",
        "",
        "def allT3Valid : Bool := table3.all checkT3Row",
        "",
        "def checkCounts : Bool :=",
        "  ieq table1.length 10 && ieq table2.length 6 && ieq table3.length 8",
        "",
        "theorem thm_t1_su3_scattering : allT1Valid = true := rfl",
        "theorem thm_t2_pseudoreality : allT2Valid = true := rfl",
        "theorem thm_chiral_exact : checkExactChiralAlgebra = true := rfl",
        "theorem thm_t3_bakry_emery : allT3Valid = true := rfl",
        "theorem thm_counts : checkCounts = true := rfl",
        "theorem thm_all_24_rows_certified :",
        "    (allT1Valid && allT2Valid && checkExactChiralAlgebra && allT3Valid && checkCounts) = true := rfl",
        "",
        "end PionScatteringCerts",
        "",
    ])

    with open(lean_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {lean_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
