"""Generate standalone zero-import true zero-axiom Lean 4.36.0 certificate file for YM-94."""
from __future__ import annotations

import json
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-offdiagonal-flavor-strangeness-susceptibility-bounds")
DATA = json.loads((WORK / "data" / "certs_offdiagonal_flavor.json").read_text(encoding="utf-8"))
LEAN_DIR = WORK / "lean"
LEAN_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    t1 = DATA["table1_1d_1plus1"]
    t2 = DATA["table2_1d_2plus1"]
    t3 = DATA["table3_4d_be"]

    lines = [
        "-- YM-94 (ARR-2026-391Z8YSV04990R48): Standalone zero-import true zero-axiom Lean 4.36.0",
        "-- verification of all 24 exported discrete benchmark inequalities (Tables 1-3).",
        "-- Analytic proofs (Theorems 2.1, 3.1, 4.1) are proved in paper/main.tex.",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure Row1P1 where",
        "  row : Nat",
        "  usLo : Int",
        "  usHi : Int",
        "  uuLo : Int",
        "  uuHi : Int",
        "  ssLo : Int",
        "  ssHi : Int",
        "",
        "structure Row2P1 where",
        "  row : Nat",
        "  udLo : Int",
        "  udHi : Int",
        "  usLo : Int",
        "  usHi : Int",
        "",
        "structure Row4DUS where",
        "  row : Nat",
        "  kappaLo : Int",
        "  chiUsCeil12 : Int",
        "  varDsigHi : Int",
        "  gainLo3 : Int",
        "",
        "def table1 : List Row1P1 := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ row := {r['row']}, usLo := {r['chi_us_lo_1e6']}, usHi := {r['chi_us_hi_1e6']}, "
            f"uuLo := {r['chi_uu_lo_1e6']}, uuHi := {r['chi_uu_hi_1e6']}, "
            f"ssLo := {r['chi_ss_lo_1e6']}, ssHi := {r['chi_ss_hi_1e6']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table2 : List Row2P1 := ["]
    for r in t2:
        lines.append(
            f"  {{ row := {r['row']}, udLo := {r['chi_ud_lo_1e6']}, udHi := {r['chi_ud_hi_1e6']}, "
            f"usLo := {r['chi_us_lo_1e6']}, usHi := {r['chi_us_hi_1e6']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table3 : List Row4DUS := ["]
    for r in t3:
        lines.append(
            f"  {{ row := {r['row']}, kappaLo := {r['kappa_lo_1e6']}, chiUsCeil12 := {r['chi_us_ceil_1e12']}, "
            f"varDsigHi := {r['var_dsig_hi_1e6']}, gainLo3 := {r['gain_lo_1e3']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def check1P1 (r : Row1P1) : Bool :=",
        "  ile r.usLo r.usHi && ilt 0 r.uuLo && ile r.uuLo r.uuHi && ilt 0 r.ssLo && ile r.ssLo r.ssHi",
        "",
        "def check2P1 (r : Row2P1) : Bool :=",
        "  ile r.udLo r.udHi && ilt r.udHi 0 && ile r.usLo r.usHi",
        "",
        "def check4DUS (r : Row4DUS) : Bool :=",
        "  ilt 0 r.kappaLo && ilt 0 r.chiUsCeil12 && ilt 0 r.varDsigHi && ilt 1000 r.gainLo3",
        "",
        "def allCheck {α : Type} (f : α → Bool) : List α → Bool",
        "  | [] => true",
        "  | x :: xs => f x && allCheck f xs",
        "",
        "theorem ym94_table1_1plus1_valid : allCheck check1P1 table1 = true := rfl",
        "",
        "theorem ym94_table2_2plus1_ud_neg_valid : allCheck check2P1 table2 = true := rfl",
        "",
        "theorem ym94_table3_4d_be_valid : allCheck check4DUS table3 = true := rfl",
        "",
        "theorem ym94_sign_reversal_and_counts :",
        f"    (ieq table1.length 10 && ieq table2.length 6 && ieq table3.length 8 &&",
        f"     ilt 0 ({t1[1]['chi_us_lo_1e6']}) && ilt ({t1[4]['chi_us_hi_1e6']}) 0 &&",
        f"     ilt 0 ({t2[1]['chi_us_lo_1e6']}) && ilt ({t2[4]['chi_us_hi_1e6']}) 0 &&",
        f"     ilt 1000000 ({t3[6]['gain_lo_1e3']})) = true := rfl",
        "",
        "#print axioms ym94_table1_1plus1_valid",
        "#print axioms ym94_table2_2plus1_ud_neg_valid",
        "#print axioms ym94_table3_4d_be_valid",
        "#print axioms ym94_sign_reversal_and_counts",
    ]
    out_path = LEAN_DIR / "OffDiagonalFlavorCerts.lean"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"WROTE {out_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
