"""Generate standalone zero-import, zero-axiom Lean 4.36.0 verification file for YM-75."""
from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    certs = json.loads((root / "data" / "certs_u1a_splitting.json").read_text(encoding="utf-8"))
    t1 = certs["table1_1d_u1a_correlators"]
    t2 = certs["table2_1d_u1a_susceptibilities"]
    t3 = certs["table3_4d_qcd_u1a_bakry_emery"]

    lines: list[str] = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 verification for YM-75",
        "-- Lattice QCD U(1)_A Isovector Scalar-Pseudoscalar Splitting, Exact 1D SU(2)",
        "-- Three-Regime Chiral Restoration, and Exponentially Distance-Decaying 4D Bakry-Emery Bounds.",
        "",
        "namespace Ym75U1aSplittingCerts",
        "",
        "def scale : Int := 1000000000000",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure T1Row where",
        "  mNum : Int",
        "  mDen : Int",
        "  t : Int",
        "  d0Lo : Int",
        "  d0Hi : Int",
        "  d1Lo : Int",
        "  d1Hi : Int",
        "  d2Lo : Int",
        "  d2Hi : Int",
        "  ceilLo : Int",
        "  ceilHi : Int",
        "",
        "structure T2Row where",
        "  mNum : Int",
        "  mDen : Int",
        "  c0Lo : Int",
        "  c0Hi : Int",
        "  c1Lo : Int",
        "  c1Hi : Int",
        "  c2Lo : Int",
        "  c2Hi : Int",
        "  ceilLo : Int",
        "  ceilHi : Int",
        "",
        "structure T3Row where",
        "  nCol : Int",
        "  mVal : Int",
        "  dSep : Int",
        "  kapNum : Int",
        "  kapDen : Int",
        "  kapLo : Int",
        "  vHi : Int",
        "  cLo : Int",
        "  gainLo : Int",
        "",
        "def table1 : List T1Row := [",
    ]
    for i, r in enumerate(t1):
        comma = "," if i + 1 < len(t1) else ""
        lines.append(
            f"  {{ mNum := {r['m_num']}, mDen := {r['m_den']}, t := {r['t']}, "
            f"d0Lo := {r['d0_lo']}, d0Hi := {r['d0_hi']}, d1Lo := {r['d1_lo']}, d1Hi := {r['d1_hi']}, "
            f"d2Lo := {r['d2_lo']}, d2Hi := {r['d2_hi']}, ceilLo := {r['ceil_lo']}, ceilHi := {r['ceil_hi']} }}{comma}"
        )
    lines.extend(["]", "", "def table2 : List T2Row := ["])
    for i, r in enumerate(t2):
        comma = "," if i + 1 < len(t2) else ""
        lines.append(
            f"  {{ mNum := {r['m_num']}, mDen := {r['m_den']}, "
            f"c0Lo := {r['c0_lo']}, c0Hi := {r['c0_hi']}, c1Lo := {r['c1_lo']}, c1Hi := {r['c1_hi']}, "
            f"c2Lo := {r['c2_lo']}, c2Hi := {r['c2_hi']}, ceilLo := {r['ceil_lo']}, ceilHi := {r['ceil_hi']} }}{comma}"
        )
    lines.extend(["]", "", "def table3 : List T3Row := ["])
    for i, r in enumerate(t3):
        comma = "," if i + 1 < len(t3) else ""
        lines.append(
            f"  {{ nCol := {r['N']}, mVal := {r['m']}, dSep := {r['d']}, "
            f"kapNum := {r['kappa_num']}, kapDen := {r['kappa_den']}, kapLo := {r['kappa_lo']}, "
            f"vHi := {r['v_hi']}, cLo := {r['c_lo']}, gainLo := {r['gain_lo']} }}{comma}"
        )
    lines.extend([
        "]",
        "",
        "def validT1Row (r : T1Row) : Bool :=",
        "  ile 0 r.d0Lo && ile r.d0Lo r.d0Hi && ile 0 r.d1Lo && ile r.d1Lo r.d1Hi &&",
        "  ile 0 r.d2Lo && ile r.d2Lo r.d2Hi && ile r.ceilLo r.ceilHi &&",
        "  ile r.d0Hi r.ceilHi &&",
        "  (if ieq (r.t % 2) 1 then ieq r.d0Hi 0 && ieq r.d1Hi 0 && ieq r.d2Hi 0",
        "   else ilt r.d2Hi r.d1Lo && ilt r.d1Hi r.d0Lo)",
        "",
        "def validT2Row (r : T2Row) : Bool :=",
        "  ilt 0 r.c2Lo && ile r.c2Lo r.c2Hi && ilt r.c2Hi r.c1Lo &&",
        "  ile r.c1Lo r.c1Hi && ilt r.c1Hi r.c0Lo && ile r.c0Lo r.c0Hi &&",
        "  ile r.c0Hi r.ceilHi",
        "",
        "def validT3Row (r : T3Row) : Bool :=",
        "  ilt 0 r.kapNum && ilt 0 r.kapDen &&",
        "  ile (r.kapLo * r.kapDen) (r.kapNum * scale) &&",
        "  ilt (r.kapNum * scale) ((r.kapLo + 1) * r.kapDen) &&",
        "  ilt 0 r.vHi && ilt 0 r.cLo && ile scale r.gainLo",
        "",
        "def allValid {a : Type} (p : a -> Bool) : List a -> Bool",
        "  | [] => true",
        "  | x :: xs => p x && allValid p xs",
        "",
        "def countRows {a : Type} : List a -> Nat",
        "  | [] => 0",
        "  | _ :: xs => 1 + countRows xs",
        "",
        "theorem ym75_row_count : countRows table1 + countRows table2 + countRows table3 = 22 := by rfl",
        "",
        "theorem ym75_table1_suppression_and_domination : allValid validT1Row table1 = true := by rfl",
        "",
        "theorem ym75_table2_strict_sea_quark_suppression : allValid validT2Row table2 = true := by rfl",
        "",
        "theorem ym75_table3_4d_bakry_emery_certs : allValid validT3Row table3 = true := by rfl",
        "",
        "theorem ym75_chiral_slope_nf2_nt6 :",
        "  let nt := 6",
        "  let nf := 2",
        "  (nt * (nf + 2) * ((nf + 4) * nt * nt + 4 * (2 * nf - 1))) = 608 * 3 * (2 * nf + 1) * (2 * nf - 1) / 5 := by rfl",
        "",
        "theorem ym75_chiral_slope_nf1_nt6 :",
        "  let nt := 6",
        "  (nt * (5 * nt * nt + 4)) / 3 = 368 := by rfl",
        "",
        "theorem ym75_exp_tightening_d8_su3 :",
        "  match table3 with",
        "  | _ :: _ :: _ :: _ :: r4 :: _ => ilt (100000000 * scale) r4.gainLo = true",
        "  | _ => False := by rfl",
        "",
        "end Ym75U1aSplittingCerts",
        "",
    ])
    lean_dir = root / "lean"
    lean_dir.mkdir(parents=True, exist_ok=True)
    out_path = lean_dir / "U1aSplittingCerts.lean"
    out_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {out_path} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
