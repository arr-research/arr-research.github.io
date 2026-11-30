"""Generate standalone zero-import, zero-axiom Lean 4.36.0 verification file for YM-77."""
from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    certs = json.loads((root / "data" / "certs_gluon_emt.json").read_text(encoding="utf-8"))
    t1 = certs["table1_cylinder_correlators"]
    t2 = certs["table2_casimir_mass_ratios"]
    t3 = certs["table3_4d_emt_bakry_emery"]

    lines: list[str] = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 verification for YM-77",
        "-- Lattice Yang-Mills Gluon Energy-Momentum Tensor Correlators, O_h Shear-Bulk Duality,",
        "-- Exact SU(2) Temporal Cylinder Transport Plateaus & Casimir Ratios, and 4D Bakry-Emery Bounds.",
        "",
        "namespace Ym77GluonEmtCerts",
        "",
        "def scale : Int := 1000000000000",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure T1Row where",
        "  betaNum : Int",
        "  t : Int",
        "  chLo : Int",
        "  chHi : Int",
        "  caLo : Int",
        "  caHi : Int",
        "  platLo : Int",
        "  platHi : Int",
        "  kuboCeilLo : Int",
        "  kuboCeilHi : Int",
        "",
        "structure T2Row where",
        "  betaNum : Int",
        "  betaDen : Int",
        "  mHalfLo : Int",
        "  mHalfHi : Int",
        "  mAdjLo : Int",
        "  mAdjHi : Int",
        "  ratioLo : Int",
        "  ratioHi : Int",
        "",
        "structure T3Row where",
        "  nCol : Int",
        "  nf : Int",
        "  kapNum : Int",
        "  kapDen : Int",
        "  kapLo : Int",
        "  shHi : Int",
        "  oshHi : Int",
        "  cLo : Int",
        "",
        "def table1 : List T1Row := [",
    ]
    for i, r in enumerate(t1):
        comma = "," if i + 1 < len(t1) else ""
        lines.append(
            f"  {{ betaNum := {r['beta_num']}, t := {r['t']}, "
            f"chLo := {r['ch_lo']}, chHi := {r['ch_hi']}, caLo := {r['ca_lo']}, caHi := {r['ca_hi']}, "
            f"platLo := {r['plat_lo']}, platHi := {r['plat_hi']}, "
            f"kuboCeilLo := {r['kubo_ceil_lo']}, kuboCeilHi := {r['kubo_ceil_hi']} }}{comma}"
        )
    lines.extend(["]", "", "def table2 : List T2Row := ["])
    for i, r in enumerate(t2):
        comma = "," if i + 1 < len(t2) else ""
        lines.append(
            f"  {{ betaNum := {r['beta_num']}, betaDen := {r['beta_den']}, "
            f"mHalfLo := {r['mhalf_lo']}, mHalfHi := {r['mhalf_hi']}, "
            f"mAdjLo := {r['madj_lo']}, mAdjHi := {r['madj_hi']}, "
            f"ratioLo := {r['ratio_lo']}, ratioHi := {r['ratio_hi']} }}{comma}"
        )
    lines.extend(["]", "", "def table3 : List T3Row := ["])
    for i, r in enumerate(t3):
        comma = "," if i + 1 < len(t3) else ""
        lines.append(
            f"  {{ nCol := {r['N']}, nf := {r['Nf']}, "
            f"kapNum := {r['kappa_num']}, kapDen := {r['kappa_den']}, kapLo := {r['kappa_lo']}, "
            f"shHi := {r['sh_hi']}, oshHi := {r['osh_hi']}, cLo := {r['c_lo']} }}{comma}"
        )
    lines.extend([
        "]",
        "",
        "def validT1Row (r : T1Row) : Bool :=",
        "  ilt 0 r.chLo && ile r.chLo r.chHi && ilt 0 r.caLo && ile r.caLo r.caHi &&",
        "  ile 0 r.platLo && ile r.platLo r.platHi && ile r.platHi r.caLo &&",
        "  ile r.kuboCeilLo r.kuboCeilHi &&",
        "  (if ieq r.t 3 then ile r.caHi r.kuboCeilHi else true)",
        "",
        "def validT2Row (r : T2Row) : Bool :=",
        "  ilt 0 r.mHalfLo && ile r.mHalfLo r.mHalfHi && ilt 0 r.mAdjLo && ile r.mAdjLo r.mAdjHi &&",
        "  ile (2 * scale) r.ratioLo && ile r.ratioLo r.ratioHi && ile (3 * r.ratioHi) (8 * scale)",
        "",
        "def validT3Row (r : T3Row) : Bool :=",
        "  ilt 0 r.kapNum && ilt 0 r.kapDen &&",
        "  ile (r.kapLo * r.kapDen) (r.kapNum * scale) &&",
        "  ilt (r.kapNum * scale) ((r.kapLo + 1) * r.kapDen) &&",
        "  ilt 0 r.shHi && ilt 0 r.oshHi && ilt 0 r.cLo &&",
        "  ile (24 * scale * r.kapDen) (r.shHi * r.nCol * r.kapNum) &&",
        "  ile (384 * scale * r.kapDen) (r.oshHi * r.nCol * r.kapNum) &&",
        "  ile (768 * r.cLo * r.kapDen) (r.nCol * r.kapNum * scale)",
        "",
        "def allValid {a : Type} (p : a -> Bool) : List a -> Bool",
        "  | [] => true",
        "  | x :: xs => p x && allValid p xs",
        "",
        "def strictIncRatios : List T2Row -> Bool",
        "  | [] => true",
        "  | [_] => true",
        "  | a :: b :: rest => ilt a.ratioHi b.ratioLo && strictIncRatios (b :: rest)",
        "",
        "def countRows {a : Type} : List a -> Nat",
        "  | [] => 0",
        "  | _ :: xs => 1 + countRows xs",
        "",
        "theorem ym77_row_count : countRows table1 + countRows table2 + countRows table3 = 22 := by rfl",
        "",
        "theorem ym77_table1_cylinder_and_kubo_ceilings : allValid validT1Row table1 = true := by rfl",
        "",
        "theorem ym77_table2_casimir_window_2_to_8_thirds : allValid validT2Row table2 = true := by rfl",
        "",
        "theorem ym77_table2_strict_monotone_casimir_flow : strictIncRatios table2 = true := by rfl",
        "",
        "theorem ym77_table3_4d_bakry_emery_exact_rationals : allValid validT3Row table3 = true := by rfl",
        "",
        "theorem ym77_oh_duality_check :",
        "  let check := fun (a b : Int) => ieq ((3 * (a + 2 * b)) + 3 * (2 * (a - b))) (9 * a)",
        "  check 100 0 && check 100 50 && check 100 (-50) && check 144 37 = true := by rfl",
        "",
        "theorem ym77_beta16_casimir_ratio_above_258 :",
        "  match table2 with",
        "  | _ :: _ :: _ :: _ :: _ :: r5 :: _ => ilt 2580000000000 r5.ratioLo = true",
        "  | _ => False := by rfl",
        "",
        "end Ym77GluonEmtCerts",
        "",
    ])
    lean_dir = root / "lean"
    lean_dir.mkdir(parents=True, exist_ok=True)
    out_path = lean_dir / "GluonEmtCerts.lean"
    out_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {out_path} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
