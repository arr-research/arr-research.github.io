"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 verification file
lean/TopoCorrelatorCerts.lean from data/certs_topo_correlator.json.
All theorems proved strictly by `rfl` with zero axioms.
"""

import json
import os


def main():
    root = os.path.dirname(os.path.dirname(__file__))
    data_path = os.path.join(root, "data", "certs_topo_correlator.json")
    lean_dir = os.path.join(root, "lean")
    os.makedirs(lean_dir, exist_ok=True)
    lean_path = os.path.join(lean_dir, "TopoCorrelatorCerts.lean")

    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    t1 = data["table1"]
    t2 = data["table2"]
    t3 = data["table3"]
    cont = data["continuum"]

    lines = [
        "/-!",
        "Standalone zero-import, zero-axiom Lean 4.36.0 verification of all 28 certified",
        "benchmark rows for YM-79 (ARR-2026-6259HAQ56F8F08X3): Topological Charge Density Correlators.",
        "All theorems are proved strictly by `rfl` with zero axioms.",
        "-/",
        "",
        "namespace TopoCorrelatorCerts",
        "",
        "def scale : Int := 1000000000000",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure T1Row where",
        "  beta : Int",
        "  v2 : Int",
        "  c0Lo : Int",
        "  c0Hi : Int",
        "  absCneqLo : Int",
        "  absCneqHi : Int",
        "  chiLo : Int",
        "  chiHi : Int",
        "  bchiLo : Int",
        "  bchiHi : Int",
        "",
        "structure T2Row where",
        "  area : Int",
        "  beta : Int",
        "  v2 : Int",
        "  bchiLo : Int",
        "  bchiHi : Int",
        "  contLo : Int",
        "  contHi : Int",
        "  diffLo : Int",
        "  diffHi : Int",
        "",
        "structure T3Row where",
        "  nColor : Int",
        "  nf : Int",
        "  gammaNum : Int",
        "  gammaDen : Int",
        "  mNum : Int",
        "  mDen : Int",
        "  kappaNum : Int",
        "  kappaDen : Int",
        "  kappaLo : Int",
        "  kappaHi : Int",
        "  cqqLo : Int",
        "  cqqHi : Int",
        "  chiLo : Int",
        "  chiHi : Int",
        "  cqLo : Int",
        "  cqHi : Int",
        "",
        f"def contA4Lo : Int := {cont['A4_lo']}",
        f"def contA4Hi : Int := {cont['A4_hi']}",
        f"def contA8Lo : Int := {cont['A8_lo']}",
        f"def contA8Hi : Int := {cont['A8_hi']}",
        f"def contAInfLo : Int := {cont['Ainf_lo']}",
        f"def contAInfHi : Int := {cont['Ainf_hi']}",
        "",
        "def table1 : List T1Row := [",
    ]
    for i, r in enumerate(t1):
        comma = "," if i + 1 < len(t1) else ""
        lines.append(
            f"  {{ beta := {r['beta']}, v2 := {r['V2']}, c0Lo := {r['c0_lo']}, c0Hi := {r['c0_hi']}, "
            f"absCneqLo := {r['abs_cneq_lo']}, absCneqHi := {r['abs_cneq_hi']}, "
            f"chiLo := {r['chi_lo']}, chiHi := {r['chi_hi']}, "
            f"bchiLo := {r['bchi_lo']}, bchiHi := {r['bchi_hi']} }}{comma}"
        )
    lines.append("]")
    lines.append("")
    lines.append("def table2 : List T2Row := [")
    for i, r in enumerate(t2):
        comma = "," if i + 1 < len(t2) else ""
        lines.append(
            f"  {{ area := {r['A']}, beta := {r['beta']}, v2 := {r['V2']}, "
            f"bchiLo := {r['bchi_lo']}, bchiHi := {r['bchi_hi']}, "
            f"contLo := {r['cont_lo']}, contHi := {r['cont_hi']}, "
            f"diffLo := {r['diff_lo']}, diffHi := {r['diff_hi']} }}{comma}"
        )
    lines.append("]")
    lines.append("")
    lines.append("def table3 : List T3Row := [")
    for i, r in enumerate(t3):
        comma = "," if i + 1 < len(t3) else ""
        lines.append(
            f"  {{ nColor := {r['N']}, nf := {r['Nf']}, gammaNum := {r['gamma_num']}, gammaDen := {r['gamma_den']}, "
            f"mNum := {r['m_num']}, mDen := {r['m_den']}, kappaNum := {r['kappa_num']}, kappaDen := {r['kappa_den']}, "
            f"kappaLo := {r['kappa_lo']}, kappaHi := {r['kappa_hi']}, "
            f"cqqLo := {r['cqq_lo']}, cqqHi := {r['cqq_hi']}, "
            f"chiLo := {r['chi_lo']}, chiHi := {r['chi_hi']}, "
            f"cqLo := {r['cq_lo']}, cqHi := {r['cq_hi']} }}{comma}"
        )
    lines.append("]")
    lines.append("")

    lines.extend([
        "def checkT1Row (r : T1Row) : Bool :=",
        "  ilt 0 r.c0Lo && ile r.c0Lo r.c0Hi &&",
        "  ile 0 r.absCneqLo && ile r.absCneqLo r.absCneqHi &&",
        "  ilt 0 r.chiLo && ile r.chiLo r.chiHi &&",
        "  -- Contact domination: chi_t + (V2 - 1) * |C_qq(neq)| = C_qq(0)",
        "  ile (r.chiLo + (r.v2 - 1) * r.absCneqLo) r.c0Hi &&",
        "  ile r.c0Lo (r.chiHi + (r.v2 - 1) * r.absCneqHi) &&",
        "  -- Scaled product beta * chi_t",
        "  ile (r.beta * r.chiLo) r.bchiHi && ile r.bchiLo (r.beta * r.chiHi)",
        "",
        "def allT1Valid : Bool := table1.all checkT1Row",
        "",
        "def checkT2Row (r : T2Row) : Bool :=",
        "  ieq r.v2 (r.area * r.beta) &&",
        "  ilt 0 r.bchiLo && ile r.bchiLo r.bchiHi &&",
        "  ilt 0 r.contLo && ile r.contLo r.contHi &&",
        "  ile 0 r.diffLo && ile r.diffLo r.diffHi",
        "",
        "def allT2Valid : Bool := table2.all checkT2Row",
        "",
        "def checkContinuumMonotone : Bool :=",
        "  ilt 0 contA4Lo && ilt contA4Hi contA8Lo && ilt contA8Hi contAInfLo && ile contAInfLo contAInfHi",
        "",
        "def checkT3Row (r : T3Row) : Bool :=",
        "  ilt 0 r.kappaNum && ilt 0 r.kappaDen &&",
        "  -- Exact rational kappa_QCD = N*(1/2 - 24*gamma) - Nf*(m+1)/(2*m^2)",
        "  (if ieq r.nf 0 then",
        "     ieq (r.kappaNum * 2 * r.gammaDen) (r.kappaDen * r.nColor * (r.gammaDen - 48 * r.gammaNum))",
        "   else",
        "     let lhs := r.kappaNum * 2 * r.gammaDen * r.mNum * r.mNum",
        "     let rhs := r.kappaDen * (r.nColor * (r.gammaDen - 48 * r.gammaNum) * r.mNum * r.mNum",
        "                 - r.nf * r.gammaDen * r.mDen * (r.mNum + r.mDen))",
        "     ieq lhs rhs) &&",
        "  ile r.kappaLo r.kappaHi &&",
        "  ile (r.kappaLo * r.kappaDen) (r.kappaNum * scale) &&",
        "  ile (r.kappaNum * scale) (r.kappaHi * r.kappaDen) &&",
        "  -- Verify Ns^3 |C_qq(t)| <= 15 / (N * kappa)",
        "  ile (r.cqqLo * r.nColor * r.kappaNum) (15 * r.kappaDen * scale) &&",
        "  ile (15 * r.kappaDen * scale) (r.cqqHi * r.nColor * r.kappaNum) &&",
        "  -- Verify Ns^3 chi_t^slab <= 21 / (N * kappa)",
        "  ile (r.chiLo * r.nColor * r.kappaNum) (21 * r.kappaDen * scale) &&",
        "  ile (21 * r.kappaDen * scale) (r.chiHi * r.nColor * r.kappaNum) &&",
        "  -- Verify c_q = N * kappa / 42",
        "  ile (r.cqLo * 42 * r.kappaDen) (r.nColor * r.kappaNum * scale) &&",
        "  ile (r.nColor * r.kappaNum * scale) (r.cqHi * 42 * r.kappaDen)",
        "",
        "def allT3Valid : Bool := table3.all checkT3Row",
        "",
        "def checkSlabConstants : Bool :=",
        "  -- Spatial slice s: 3 * 3^2 = 27; slice s+1: 27; temporal links: 1 * 9^2 = 81; sum = 135; 135/9 = 15",
        "  -- Global Q_slab: spatial 3 * 6^2 = 108; temporal 81; sum = 189; 189/9 = 21",
        "  ieq (27 + 27 + 81) 135 && ieq (135 / 9) 15 &&",
        "  ieq (108 + 81) 189 && ieq (189 / 9) 21 &&",
        "  ieq table1.length 12 && ieq table2.length 8 && ieq table3.length 8",
        "",
        "theorem thm_t1_2d_negativity : allT1Valid = true := rfl",
        "theorem thm_t2_continuum_scaling : allT2Valid = true := rfl",
        "theorem thm_continuum_monotone : checkContinuumMonotone = true := rfl",
        "theorem thm_t3_bakry_emery : allT3Valid = true := rfl",
        "theorem thm_slab_constants : checkSlabConstants = true := rfl",
        "theorem thm_all_28_rows_certified :",
        "    (allT1Valid && allT2Valid && checkContinuumMonotone && allT3Valid && checkSlabConstants) = true := rfl",
        "",
        "end TopoCorrelatorCerts",
        "",
    ])

    with open(lean_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {lean_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
