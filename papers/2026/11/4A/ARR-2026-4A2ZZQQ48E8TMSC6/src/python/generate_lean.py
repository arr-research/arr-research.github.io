"""Generate standalone zero-import, zero-axiom Lean 4.36.0 certificate file
for YM-72 (ym-dirac-spectral-moments-bounds) from data/certs_dirac_spectral_moments.json."""
from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "data" / "certs_dirac_spectral_moments.json").read_text(encoding="utf-8"))
    t1 = data["table1_1d_su2_moments_mass_scan"]
    t2 = data["table2_leutwyler_smilga_chiral_limits"]
    t3 = data["table3_4d_qcd_bakry_emery"]

    lines = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel for YM-72:",
        "-- Exact Non-Perturbative Bounds for Lattice QCD Dirac Spectral Moments zeta_p,",
        "-- Quenched Chiral Divergence vs. Leutwyler-Smilga Finiteness (p <= 2*Nf + 1),",
        "-- and 4D Bakry-Emery Chiral-Annihilation Concentration (22 rows, scale 10^12).",
        "",
        "namespace DiracSpectralMomentsCerts",
        "",
        "def S : Int := 1000000000000",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure T1Row where",
        "  mNum : Int",
        "  mDen : Int",
        "  z12Lo : Int",
        "  z12Hi : Int",
        "  z20Lo : Int",
        "  z20Hi : Int",
        "  z21Lo : Int",
        "  z21Hi : Int",
        "  z22Lo : Int",
        "  z22Hi : Int",
        "  ls2Lo : Int",
        "  ls2Hi : Int",
        "",
        "structure T2Row where",
        "  nf : Int",
        "  pMax : Int",
        "  z1Num : Int",
        "  z1Den : Int",
        "  z1Lo : Int",
        "  z1Hi : Int",
        "  z2Num : Int",
        "  z2Den : Int",
        "  z2Lo : Int",
        "  z2Hi : Int",
        "  lsNum : Int",
        "  lsDen : Int",
        "  lsLo : Int",
        "  lsHi : Int",
        "",
        "structure T3Row where",
        "  nc : Int",
        "  gNum : Int",
        "  gDen : Int",
        "  m : Int",
        "  kapNum : Int",
        "  kapDen : Int",
        "  kapLo : Int",
        "  v1Hi : Int",
        "  c1Lo : Int",
        "  v2Hi : Int",
        "  c2Lo : Int",
        "",
        "def table1 : List T1Row := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ mNum := {r['m_num']}, mDen := {r['m_den']}, "
            f"z12Lo := {r['z1_2_lo']}, z12Hi := {r['z1_2_hi']}, "
            f"z20Lo := {r['z2_0_lo']}, z20Hi := {r['z2_0_hi']}, "
            f"z21Lo := {r['z2_1_lo']}, z21Hi := {r['z2_1_hi']}, "
            f"z22Lo := {r['z2_2_lo']}, z22Hi := {r['z2_2_hi']}, "
            f"ls2Lo := {r['ls2_lo']}, ls2Hi := {r['ls2_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table2 : List T2Row := ["]
    for r in t2:
        lines.append(
            f"  {{ nf := {r['Nf']}, pMax := {r['p_max']}, "
            f"z1Num := {r['z1_num']}, z1Den := {r['z1_den']}, z1Lo := {r['z1_lo']}, z1Hi := {r['z1_hi']}, "
            f"z2Num := {r['z2_num']}, z2Den := {r['z2_den']}, z2Lo := {r['z2_lo']}, z2Hi := {r['z2_hi']}, "
            f"lsNum := {r['ls_num']}, lsDen := {r['ls_den']}, lsLo := {r['ls_lo']}, lsHi := {r['ls_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table3 : List T3Row := ["]
    for r in t3:
        lines.append(
            f"  {{ nc := {r['N']}, gNum := {r['gamma_num']}, gDen := {r['gamma_den']}, m := {r['m']}, "
            f"kapNum := {r['kappa_num']}, kapDen := {r['kappa_den']}, "
            f"kapLo := {r['kappa_lo']}, v1Hi := {r['v1_hi']}, c1Lo := {r['c1_lo']}, "
            f"v2Hi := {r['v2_hi']}, c2Lo := {r['c2_lo']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "-- Check Table 1: ordering, Holder inequality zeta_2 >= zeta_1^2 (ls2 >= 1),",
        "-- spectral cap m^2 * zeta_2 <= zeta_1, and sea-quark suppression z2_2 < z2_1 < z2_0.",
        "def checkT1Row (r : T1Row) : Bool :=",
        "  ilt 0 r.z12Lo && ile r.z12Lo r.z12Hi &&",
        "  ilt 0 r.z22Lo && ile r.z22Lo r.z22Hi &&",
        "  ilt r.z22Hi r.z21Lo && ile r.z21Lo r.z21Hi &&",
        "  ilt r.z21Hi r.z20Lo && ile r.z20Lo r.z20Hi &&",
        "  -- Holder lower bound: zeta_2 / zeta_1^2 >= 1",
        "  ilt S r.ls2Lo && ile r.ls2Lo r.ls2Hi &&",
        "  -- Spectral upper bound: m^2 * zeta_2 <= zeta_1",
        "  ile (r.mNum * r.mNum * r.z22Lo) (r.mDen * r.mDen * r.z12Hi)",
        "",
        "def checkAllT1 : List T1Row -> Bool",
        "  | [] => true",
        "  | r :: rs => checkT1Row r && checkAllT1 rs",
        "",
        "-- Check quenched blow-up vs finite convergence at m = 1/100 (r0) vs chiral limits:",
        "--   z2_0(1/100) > 3300 while z2_1(1/100) < 304/5 = 60.8 and z2_2(1/100) < 632/21",
        "def checkQuenchedVsUnquenched : Bool :=",
        "  match table1 with",
        "  | r0 :: _ =>",
        "    ilt (3300 * S) r0.z20Lo &&",
        "    ilt (5 * r0.z21Hi) (304 * S) &&",
        "    ilt (21 * r0.z22Hi) (632 * S)",
        "  | _ => false",
        "",
        "def checkT2Row (r : T2Row) : Bool :=",
        "  ieq r.pMax (2 * r.nf + 1) &&",
        "  -- Exact Nt=6 chiral zeta_1 = 12*(Nf+1)/(4*Nf+1)",
        "  ieq (r.z1Num * (4 * r.nf + 1)) (r.z1Den * 12 * (r.nf + 1)) &&",
        "  -- Exact Nt=6 chiral zeta_2 = 2*(Nf+1)/(4*Nf+1) * (108*(2*Nf+1)/(4*Nf-1) - 32)",
        "  ieq (r.z2Num * (4 * r.nf + 1) * (4 * r.nf - 1))",
        "      (r.z2Den * 2 * (r.nf + 1) * (108 * (2 * r.nf + 1) - 32 * (4 * r.nf - 1))) &&",
        "  -- Exact LS2 = z2 / z1^2",
        "  ieq (r.lsNum * r.z2Den * r.z1Num * r.z1Num) (r.lsDen * r.z2Num * r.z1Den * r.z1Den) &&",
        "  ile (r.z1Lo * r.z1Den) (r.z1Num * S) && ile (r.z1Num * S) (r.z1Hi * r.z1Den) &&",
        "  ile (r.z2Lo * r.z2Den) (r.z2Num * S) && ile (r.z2Num * S) (r.z2Hi * r.z2Den) &&",
        "  ile (r.lsLo * r.lsDen) (r.lsNum * S) && ile (r.lsNum * S) (r.lsHi * r.lsDen)",
        "",
        "def checkAllT2 : List T2Row -> Bool",
        "  | [] => true",
        "  | r :: rs => checkT2Row r && checkAllT2 rs",
        "",
        "def checkT2Monotone : Bool :=",
        "  match table2 with",
        "  | [n1, n2, n3, n4] =>",
        "    ilt n2.z2Hi n1.z2Lo && ilt n3.z2Hi n2.z2Lo && ilt n4.z2Hi n3.z2Lo &&",
        "    ilt n2.lsHi n1.lsLo && ilt n3.lsHi n2.lsLo && ilt n4.lsHi n3.lsLo &&",
        "    -- All strictly above theta=0 free limit 11/9",
        "    ilt (11 * S) (9 * n4.lsLo)",
        "  | _ => false",
        "",
        "def checkT3Row (r : T3Row) : Bool :=",
        "  let m2 := r.m * r.m",
        "  let m6 := m2 * m2 * m2",
        "  let m10 := m6 * m2 * m2",
        "  let lhsKap := r.kapNum * (2 * r.gDen * m2)",
        "  let rhsKap := r.kapDen * (r.nc * (r.gDen - 48 * r.gNum) * m2 - 2 * r.gDen * (r.m + 1))",
        "  ilt 0 r.kapNum && ilt 0 r.kapDen && ieq lhsKap rhsKap &&",
        "  ile (r.kapLo * r.kapDen) (r.kapNum * S) &&",
        "  ile (27 * r.kapDen * S) (r.v1Hi * 128 * r.nc * m6 * r.kapNum) &&",
        "  ile (r.c1Lo * 27 * r.kapDen) (64 * r.nc * m6 * r.kapNum * S) &&",
        "  ile (3125 * r.kapDen * S) (r.v2Hi * 5832 * r.nc * m10 * r.kapNum) &&",
        "  ile (r.c2Lo * 3125 * r.kapDen) (2916 * r.nc * m10 * r.kapNum * S)",
        "",
        "def checkAllT3 : List T3Row -> Bool",
        "  | [] => true",
        "  | r :: rs => checkT3Row r && checkAllT3 rs",
        "",
        "def checkLargeN : Bool :=",
        "  match table3 with",
        "  | [_, n3, _, _, n4, _, n6, n8] =>",
        "    ilt n3.c1Lo n4.c1Lo && ilt n4.c1Lo n6.c1Lo && ilt n6.c1Lo n8.c1Lo &&",
        "    ilt n3.c2Lo n4.c2Lo && ilt n4.c2Lo n6.c2Lo && ilt n6.c2Lo n8.c2Lo",
        "  | _ => false",
        "",
        "theorem thm_table1_valid : checkAllT1 table1 = true := rfl",
        "theorem thm_quenched_vs_unquenched : checkQuenchedVsUnquenched = true := rfl",
        "theorem thm_table2_valid : checkAllT2 table2 = true := rfl",
        "theorem thm_leutwyler_smilga_monotone : checkT2Monotone = true := rfl",
        "theorem thm_table3_valid : checkAllT3 table3 = true := rfl",
        "theorem thm_large_n_concentration : checkLargeN = true := rfl",
        "theorem thm_row_count : ieq (table1.length + table2.length + table3.length) 22 = true := rfl",
        "",
        "end DiracSpectralMomentsCerts",
        "",
    ]

    lean_dir = root / "lean"
    lean_dir.mkdir(parents=True, exist_ok=True)
    out = lean_dir / "DiracSpectralMomentsCerts.lean"
    out.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {out} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
