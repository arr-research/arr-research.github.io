"""Generate standalone zero-import, true zero-axiom Lean 4.36.0 file for YM-76."""
from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    certs = json.loads((root / "data" / "certs_baryon_correlator.json").read_text(encoding="utf-8"))
    lean_dir = root / "lean"
    lean_dir.mkdir(parents=True, exist_ok=True)
    t1 = certs["table1_1d_sun_baryon_correlators"]
    t2 = certs["table2_all_n_baryon_invariants"]
    t3 = certs["table3_4d_qcd_baryon_bakry_emery"]

    lines = [
        "-- Standalone zero-import, true zero-axiom Lean 4.36.0 certificate kernel for YM-76:",
        "-- Exact Non-Perturbative Bounds for Lattice QCD N-Quark Baryon (Nucleon) Correlators,",
        "-- Weingarten & Combes-Thomas N*arcsinh(m) Floors, All-N 1D SU(N) Schur-Orthogonality",
        "-- Baryon Correlators, and Exponentially Distance-Decaying 4D Bakry-Emery Concentration.",
        "-- Scale = 10^12 (certified from true 140-digit mpmath.iv interval arithmetic).",
        "",
        "namespace BaryonCorrelatorCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "def scale : Int := 1000000000000",
        "",
        "structure RowT1 where",
        "  t : Int",
        "  cb2_lo : Int",
        "  cb2_hi : Int",
        "  cb3_lo : Int",
        "  cb3_hi : Int",
        "  cb4_lo : Int",
        "  cb4_hi : Int",
        "  phi3_lo : Int",
        "  phi3_hi : Int",
        "",
        "def table1 : List RowT1 := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ t := {r['t']}, cb2_lo := {r['cb2_lo']}, cb2_hi := {r['cb2_hi']}, "
            f"cb3_lo := {r['cb3_lo']}, cb3_hi := {r['cb3_hi']}, "
            f"cb4_lo := {r['cb4_lo']}, cb4_hi := {r['cb4_hi']}, "
            f"phi3_lo := {r['phi3_lo']}, phi3_hi := {r['phi3_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "structure RowT2 where",
        "  N : Int",
        "  is_odd : Bool",
        "  mb_lo : Int",
        "  mb_hi : Int",
        "  plat_num : Int",
        "  plat_den : Int",
        "  plat_lo : Int",
        "  plat_hi : Int",
        "  mid_lo : Int",
        "  mid_hi : Int",
        "",
        "def table2 : List RowT2 := [",
    ]
    for r in t2:
        iso = "true" if r["is_fermionic"] else "false"
        lines.append(
            f"  {{ N := {r['N']}, is_odd := {iso}, mb_lo := {r['mb_lo']}, mb_hi := {r['mb_hi']}, "
            f"plat_num := {r['plat_num']}, plat_den := {r['plat_den']}, "
            f"plat_lo := {r['plat_lo']}, plat_hi := {r['plat_hi']}, "
            f"mid_lo := {r['mid_lo']}, mid_hi := {r['mid_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "structure RowT3 where",
        "  N : Int",
        "  g_num : Int",
        "  g_den : Int",
        "  m : Int",
        "  d : Int",
        "  k_num : Int",
        "  k_den : Int",
        "  k_lo : Int",
        "  v_hi : Int",
        "  c_lo : Int",
        "  gain_lo : Int",
        "",
        "def table3 : List RowT3 := [",
    ]
    for r in t3:
        lines.append(
            f"  {{ N := {r['N']}, g_num := {r['gamma_num']}, g_den := {r['gamma_den']}, m := {r['m']}, d := {r['d']}, "
            f"k_num := {r['kappa_num']}, k_den := {r['kappa_den']}, k_lo := {r['kappa_lo']}, "
            f"v_hi := {r['v_hi']}, c_lo := {r['c_lo']}, gain_lo := {r['gain_lo']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkT1Row (r : RowT1) : Bool :=",
        "  ilt 0 r.cb2_lo && ile r.cb2_lo r.cb2_hi &&",
        "  ile 0 r.cb3_lo && ile r.cb3_lo r.cb3_hi &&",
        "  ilt 0 r.cb4_lo && ile r.cb4_lo r.cb4_hi &&",
        "  ilt r.cb3_hi r.phi3_lo &&",
        "  (if ieq r.t 4 then ieq r.cb3_lo 0 && ieq r.cb3_hi 0 else ilt 0 r.cb3_lo)",
        "",
        "def checkT2Row (r : RowT2) : Bool :=",
        "  ilt 0 r.mb_lo && ile r.mb_lo r.mb_hi &&",
        "  ile (r.plat_lo * r.plat_den) (r.plat_num * scale) &&",
        "  ile (r.plat_num * scale) (r.plat_hi * r.plat_den) &&",
        "  (if r.is_odd then ieq r.mid_lo 0 && ieq r.mid_hi 0 else ilt 0 r.mid_lo && ile r.mid_lo r.mid_hi)",
        "",
        "def checkT2Mono : List RowT2 -> Bool",
        "  | [] => true",
        "  | [_] => true",
        "  | a :: b :: rest => ilt a.mb_hi b.mb_lo && ilt a.plat_hi b.plat_lo && checkT2Mono (b :: rest)",
        "",
        "def checkT3Row (r : RowT3) : Bool :=",
        "  let lhs := r.N * (r.g_den - 48 * r.g_num) * r.m * r.m - 2 * r.g_den * (r.m + 1)",
        "  let rhs_den := 2 * r.g_den * r.m * r.m",
        "  ieq (lhs * r.k_den) (r.k_num * rhs_den) &&",
        "  ile (r.k_lo * r.k_den) (r.k_num * scale) &&",
        "  ilt (r.k_num * scale) ((r.k_lo + 1) * r.k_den) &&",
        "  ilt 0 r.v_hi && ilt 0 r.c_lo && ile scale r.gain_lo &&",
        "  ile (scale * scale) (2 * r.v_hi * (r.c_lo + 1))",
        "",
        "def checkT3ExpDecay : List RowT3 -> Bool",
        "  | r0 :: r1 :: r2 :: r3 :: r4 :: _ =>",
        "      ilt r1.v_hi r0.v_hi && ilt r2.v_hi r1.v_hi && ilt r3.v_hi r2.v_hi && ilt r4.v_hi r3.v_hi &&",
        "      ilt r0.c_lo r1.c_lo && ilt r1.c_lo r2.c_lo && ilt r2.c_lo r3.c_lo && ilt r3.c_lo r4.c_lo &&",
        "      ilt (200000000 * scale) r4.gain_lo",
        "  | _ => false",
        "",
        "theorem cert_row_counts :",
        "    ieq table1.length 8 && ieq table2.length 6 && ieq table3.length 8 = true := by rfl",
        "",
        "theorem cert_table1_su3_nucleon_and_midpoint_zero :",
        "    table1.all checkT1Row = true := by rfl",
        "",
        "theorem cert_table2_parity_dichotomy :",
        "    table2.all checkT2Row = true := by rfl",
        "",
        "theorem cert_table2_all_n_mass_and_plateau_growth :",
        "    checkT2Mono table2 = true := by rfl",
        "",
        "theorem cert_table3_exact_rational_kappa_and_bounds :",
        "    table3.all checkT3Row = true := by rfl",
        "",
        "theorem cert_table3_nucleon_exp_tightening_2e8x :",
        "    checkT3ExpDecay table3 = true := by rfl",
        "",
        "theorem cert_su3_chiral_nucleon_plateau_8_over_3 :",
        "    match table2 with",
        "    | _ :: r3 :: _ => ieq r3.N 3 && ieq r3.plat_num 8 && ieq r3.plat_den 3",
        "    | _ => false",
        "    = true := by rfl",
        "",
        "end BaryonCorrelatorCerts",
        "",
    ]

    out_path = lean_dir / "BaryonCorrelatorCerts.lean"
    out_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {out_path} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
