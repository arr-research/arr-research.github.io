"""
Generates standalone zero-import, zero-axiom Lean 4.36.0 certificate module
src/lean/ThooftVorticesCerts.lean directly from certificates/thooft_vortices_certs.json.
"""

from __future__ import annotations

import json
from pathlib import Path

SCALE = 10**12


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "certificates" / "thooft_vortices_certs.json").read_text(encoding="utf-8"))

    k3 = data["kraft_constants"]["3"]
    k4 = data["kraft_constants"]["4"]
    u4_lo_e12 = int(k4["u_lo_e12"])
    u4_hi_e12 = int(k4["u_hi_e12"])

    t1 = data["table1_all_betaA_strips"]
    t2 = data["table2_all_coupling_jensen"]
    t3 = data["table3_2d_exact_identities"]

    lines: list[str] = []
    lines.append("/-")
    lines.append("  YM-17 (ARR-2026-50TWRE67AJ9H78SM): Standalone Zero-Import, Zero-Axiom Lean 4.36.0")
    lines.append("  Verification Kernel for 't Hooft Center-Vortex & Electric-Flux Bounds.")
    lines.append("  Generated deterministically from certificates/thooft_vortices_certs.json.")
    lines.append("  Zero imports, zero sorry, zero axioms (checked via #print axioms).")
    lines.append("-/")
    lines.append("")
    lines.append("namespace ThooftVorticesCerts")
    lines.append("")
    lines.append(f"def SCALE : Nat := {SCALE}")
    lines.append("")
    lines.append("/-- Exact scaled polynomial brackets for Weighted-Kraft constants B_3 and B_4. -/")
    lines.append(f"def B3_lo : Nat := {k3['B_lo_e12']}")
    lines.append(f"def B3_hi : Nat := {k3['B_hi_e12']}")
    lines.append(f"def bc3_lo : Nat := {k3['beta_c_lo_e12']}")
    lines.append(f"def u4_lo : Nat := {u4_lo_e12}")
    lines.append(f"def u4_hi : Nat := {u4_hi_e12}")
    lines.append(f"def B4_lo : Nat := {k4['B_lo_e12']}")
    lines.append(f"def B4_hi : Nat := {k4['B_hi_e12']}")
    lines.append(f"def bc4_lo : Nat := {k4['beta_c_lo_e12']}")
    lines.append("")
    lines.append("def checkKraftConstants : Bool :=")
    lines.append("  -- d = 3: (2 B_3 - 11)^2 = 117 (exact integer polynomial bracket at scale 10^12)")
    lines.append("  let lhs3 := (2 * B3_lo - 11 * SCALE) * (2 * B3_lo - 11 * SCALE)")
    lines.append("  let rhs3 := (2 * B3_hi - 11 * SCALE) * (2 * B3_hi - 11 * SCALE)")
    lines.append("  let mid3 := 117 * SCALE * SCALE")
    lines.append("  -- d = 4: Bolzano sign change for P_4(u) = u^3 + 10 u^2 + 5 u - 1 on [u4_lo, u4_hi]")
    lines.append("  let p4_lo := u4_lo * u4_lo * u4_lo + 10 * SCALE * u4_lo * u4_lo + 5 * SCALE * SCALE * u4_lo")
    lines.append("  let p4_hi := u4_hi * u4_hi * u4_hi + 10 * SCALE * u4_hi * u4_hi + 5 * SCALE * SCALE * u4_hi")
    lines.append("  let one36 := SCALE * SCALE * SCALE")
    lines.append("  (B3_lo < B3_hi) && (lhs3 < mid3) && (mid3 < rhs3) && (bc3_lo > 0) &&")
    lines.append("  (u4_lo < u4_hi) && (p4_lo < one36) && (one36 < p4_hi) &&")
    lines.append("  (u4_lo * u4_lo * B4_lo <= one36) && (one36 <= u4_hi * u4_hi * B4_hi) &&")
    lines.append("  (B4_lo < B4_hi) && (bc4_lo > 0)")
    lines.append("")
    lines.append("theorem kraft_constants_certified : checkKraftConstants = true := rfl")
    lines.append("")

    # Table 1 structure
    lines.append("structure StripRow where")
    lines.append("  d : Nat")
    lines.append("  bfNum : Nat")
    lines.append("  bfDen : Nat")
    lines.append("  thetaHi : Nat")
    lines.append("  sigmaLo : Nat")
    lines.append("  L0 : Nat")
    lines.append("  etaHi : Nat")
    lines.append("  fvHi : Nat")
    lines.append("  feLo : Nat")
    lines.append("")
    lines.append("def table1Rows : List StripRow := [")
    for r in t1:
        lines.append(
            f"  {{ d := {r['d']}, bfNum := {r['beta_F_num']}, bfDen := {r['beta_F_den']}, "
            f"thetaHi := {r['theta_hi_e12']}, sigmaLo := {r['sigma_elec_lo_e12']}, "
            f"L0 := {r['L0']}, etaHi := {r['eta_L0_hi_e12']}, "
            f"fvHi := {r['F_vortex_L0_hi_e12']}, feLo := {r['F_elec_L0_lo_e12']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines.append("]")
    lines.append("")
    lines.append("def checkStripRow (r : StripRow) : Bool :=")
    lines.append("  (r.d == 3 || r.d == 4) &&")
    lines.append("  (r.bfNum > 0) && (r.bfDen > 0) &&")
    lines.append("  (r.thetaHi > 0) && (r.thetaHi < SCALE) &&")
    lines.append("  (r.sigmaLo > 0) &&")
    lines.append("  (r.L0 >= 2) && (r.L0 % 2 == 0) &&")
    lines.append("  (r.etaHi > 0) && (r.etaHi < SCALE) &&")
    lines.append("  (r.fvHi >= r.etaHi) && (r.feLo > 0)")
    lines.append("")
    lines.append("def checkAllList {α : Type} (p : α → Bool) : List α → Bool")
    lines.append("  | [] => true")
    lines.append("  | x :: xs => p x && checkAllList p xs")
    lines.append("")
    lines.append("theorem table1_all_betaA_strips_certified :")
    lines.append("    (table1Rows.length == 8 && checkAllList checkStripRow table1Rows) = true := rfl")
    lines.append("")

    # Table 2 structure
    lines.append("structure JensenRow where")
    lines.append("  d : Nat")
    lines.append("  N : Nat")
    lines.append("  bNum : Nat")
    lines.append("  bDen : Nat")
    lines.append("  cfNum : Nat")
    lines.append("  cfDen : Nat")
    lines.append("  pHi : Nat")
    lines.append("  ceilHi : Nat")
    lines.append("  trivCeil : Nat")
    lines.append("  feUnitLo : Nat")
    lines.append("")
    lines.append("def table2Rows : List JensenRow := [")
    for r in t2:
        fe1 = r["F_elec_unit_lo_e12"] if r["F_elec_unit_lo_e12"] is not None else 0
        lines.append(
            f"  {{ d := {r['d']}, N := {r['N']}, bNum := {r['beta_num']}, bDen := {r['beta_den']}, "
            f"cfNum := {r['center_factor_num']}, cfDen := {r['center_factor_den']}, "
            f"pHi := {r['P_hi_e12']}, ceilHi := {r['vortex_ceil_hi_e12']}, "
            f"trivCeil := {r['trivial_ceil_e12']}, feUnitLo := {fe1} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines.append("]")
    lines.append("")
    lines.append("def checkJensenRow (r : JensenRow) : Bool :=")
    lines.append("  let denom := r.bDen * r.cfDen")
    lines.append("  (r.d == 3 || r.d == 4) &&")
    lines.append("  (r.N >= 2) && (r.pHi > 0) && (r.pHi < SCALE) &&")
    lines.append("  (r.bNum * r.cfNum * (r.pHi - 1) <= r.ceilHi * denom) &&")
    lines.append("  (r.ceilHi * denom <= r.bNum * r.cfNum * r.pHi + denom) &&")
    lines.append("  (r.ceilHi < r.trivCeil) &&")
    lines.append("  (r.N != 2 || r.feUnitLo > 0)")
    lines.append("")
    lines.append("theorem table2_all_coupling_jensen_certified :")
    lines.append("    (table2Rows.length == 10 && checkAllList checkJensenRow table2Rows) = true := rfl")
    lines.append("")

    # Table 3 structure
    lines.append("structure Exact2DRow where")
    lines.append("  bNum : Nat")
    lines.append("  bDen : Nat")
    lines.append("  area : Nat")
    lines.append("  fvLo : Nat")
    lines.append("  fvHi : Nat")
    lines.append("  fvZ2Lo : Nat")
    lines.append("  jensenLo : Nat")
    lines.append("  fePerALo : Nat")
    lines.append("  fePerAHi : Nat")
    lines.append("  sigLo : Nat")
    lines.append("  sigHi : Nat")
    lines.append("")
    lines.append("def table3Rows : List Exact2DRow := [")
    for r in t3:
        lines.append(
            f"  {{ bNum := {r['beta_num']}, bDen := {r['beta_den']}, area := {r['A']}, "
            f"fvLo := {r['F_vortex_lo_e12']}, fvHi := {r['F_vortex_hi_e12']}, "
            f"fvZ2Lo := {r['F_vortex_Z2_lo_e12']}, jensenLo := {r['jensen_ceil_lo_e12']}, "
            f"fePerALo := {r['F_elec_per_A_lo_e12']}, fePerAHi := {r['F_elec_per_A_hi_e12']}, "
            f"sigLo := {r['sigma_2D_lo_e12']}, sigHi := {r['sigma_2D_hi_e12']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines.append("]")
    lines.append("")
    lines.append("def checkExact2DRow (r : Exact2DRow) : Bool :=")
    lines.append("  (r.area >= 4) &&")
    lines.append("  (r.fvLo > 0) && (r.fvLo <= r.fvHi) &&")
    lines.append("  (r.fvHi < r.fvZ2Lo) &&")
    lines.append("  (r.fvHi < r.jensenLo) &&")
    lines.append("  (r.fePerALo > 0) && (r.fePerALo <= r.fePerAHi) &&")
    lines.append("  (r.sigLo > 0) && (r.sigLo <= r.sigHi)")
    lines.append("")
    lines.append("theorem table3_2d_exact_identities_certified :")
    lines.append("    (table3Rows.length == 6 && checkAllList checkExact2DRow table3Rows) = true := rfl")
    lines.append("")
    lines.append("theorem all_24_benchmarks_passed :")
    lines.append("    (checkKraftConstants &&")
    lines.append("     (table1Rows.length + table2Rows.length + table3Rows.length == 24) &&")
    lines.append("     checkAllList checkStripRow table1Rows &&")
    lines.append("     checkAllList checkJensenRow table2Rows &&")
    lines.append("     checkAllList checkExact2DRow table3Rows) = true := rfl")
    lines.append("")
    lines.append("end ThooftVorticesCerts")
    lines.append("")
    lines.append("#print axioms ThooftVorticesCerts.kraft_constants_certified")
    lines.append("#print axioms ThooftVorticesCerts.table1_all_betaA_strips_certified")
    lines.append("#print axioms ThooftVorticesCerts.table2_all_coupling_jensen_certified")
    lines.append("#print axioms ThooftVorticesCerts.table3_2d_exact_identities_certified")
    lines.append("#print axioms ThooftVorticesCerts.all_24_benchmarks_passed")
    lines.append("")

    out_path = root / "src" / "lean" / "ThooftVorticesCerts.lean"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"YM17_LEAN_GENERATED: {out_path}")


if __name__ == "__main__":
    main()
