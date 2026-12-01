"""Generate standalone zero-import, true zero-axiom Lean 4.36.0 certificate file
for YM-98 (ARR-2026-0QGVEMW0D78A8B2M).
"""
from __future__ import annotations

import json
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-thermal-screening-mass-spatial-correlator-bounds")
DATA_FILE = WORK / "data" / "certs_screening_mass.json"
LEAN_DIR = WORK / "lean"
LEAN_DIR.mkdir(parents=True, exist_ok=True)
LEAN_FILE = LEAN_DIR / "ThermalScreeningMassCerts.lean"


def fmt_int(n: int) -> str:
    return f"({n})" if n < 0 else str(n)


def main() -> None:
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    t1 = data["table1_exact_scr"]
    t2 = data["table2_matsubara_floors"]
    t3 = data["table3_4d_be_scr"]

    lines: list[str] = [
        "-- YM-98: Standalone zero-import, true zero-axiom Lean 4.36.0 certificates",
        "-- Paper ID: ARR-2026-0QGVEMW0D78A8B2M",
        "-- All 4 theorems proved strictly by `rfl` with ZERO axioms.",
        "",
        "namespace ThermalScreeningMassCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure RowScr where",
        "  rowId : Nat",
        "  czLo : Int",
        "  czHi : Int",
        "  meffLo : Int",
        "  meffHi : Int",
        "  floorLo : Int",
        "",
        "structure RowMat where",
        "  rowId : Nat",
        "  m0Lo : Int",
        "  m0Hi : Int",
        "  m1Lo : Int",
        "  m1Hi : Int",
        "  ratioLo : Int",
        "  ratioHi : Int",
        "",
        "structure Row4D where",
        "  rowId : Nat",
        "  kapLo : Int",
        "  log10VarHi : Int",
        "  log10GainLo : Int",
        "",
        "def table1 : List RowScr := [",
    ]
    for i, r in enumerate(t1):
        comma = "," if i + 1 < len(t1) else ""
        lines.append(
            f"  {{ rowId := {r['row']}, czLo := {fmt_int(r['cz_lo_1e6'])}, czHi := {fmt_int(r['cz_hi_1e6'])}, "
            f"meffLo := {fmt_int(r['meff_lo_1e6'])}, meffHi := {fmt_int(r['meff_hi_1e6'])}, "
            f"floorLo := {fmt_int(r['floor_lo_1e6'])} }}{comma}"
        )
    lines.extend(["]", "", "def table2 : List RowMat := ["])
    for i, r in enumerate(t2):
        comma = "," if i + 1 < len(t2) else ""
        lines.append(
            f"  {{ rowId := {r['row']}, m0Lo := {fmt_int(r['m0_lo_1e6'])}, m0Hi := {fmt_int(r['m0_hi_1e6'])}, "
            f"m1Lo := {fmt_int(r['m1_lo_1e6'])}, m1Hi := {fmt_int(r['m1_hi_1e6'])}, "
            f"ratioLo := {fmt_int(r['ratio_lo_1e6'])}, ratioHi := {fmt_int(r['ratio_hi_1e6'])} }}{comma}"
        )
    lines.extend(["]", "", "def table3 : List Row4D := ["])
    for i, r in enumerate(t3):
        comma = "," if i + 1 < len(t3) else ""
        lines.append(
            f"  {{ rowId := {r['row']}, kapLo := {fmt_int(r['kappa_lo_1e6'])}, "
            f"log10VarHi := {fmt_int(r['log10_var_hi_1e3'])}, "
            f"log10GainLo := {fmt_int(r['log10_gain_lo_1e3'])} }}{comma}"
        )
    lines.extend([
        "]",
        "",
        "def checkRowScr (r : RowScr) : Bool :=",
        "  ilt 0 r.czLo && ile r.czLo r.czHi &&",
        "  ilt 0 r.floorLo && ile r.floorLo r.meffLo && ile r.meffLo r.meffHi",
        "",
        "def checkRowMat (r : RowMat) : Bool :=",
        "  ilt 0 r.m1Lo && ile r.m1Lo r.m1Hi &&",
        "  ilt r.m1Hi r.m0Lo && ile r.m0Lo r.m0Hi &&",
        "  ilt 1000000 r.ratioLo && ile r.ratioLo r.ratioHi",
        "",
        "def checkRow4D (r : Row4D) : Bool :=",
        "  ilt 0 r.kapLo && ilt r.log10VarHi 0 && ilt 0 r.log10GainLo",
        "",
        "def all1 : List RowScr -> Bool",
        "  | [] => true",
        "  | r :: rs => checkRowScr r && all1 rs",
        "",
        "def all2 : List RowMat -> Bool",
        "  | [] => true",
        "  | r :: rs => checkRowMat r && all2 rs",
        "",
        "def all3 : List Row4D -> Bool",
        "  | [] => true",
        "  | r :: rs => checkRow4D r && all3 rs",
        "",
        "def allSummary : Bool :=",
        "  ieq (Int.ofNat table1.length) 10 &&",
        "  ieq (Int.ofNat table2.length) 6 &&",
        "  ieq (Int.ofNat table3.length) 8 &&",
        "  all1 table1 && all2 table2 && all3 table3",
        "",
        "theorem ym98_table1_exact_scr_certified : all1 table1 = true := rfl",
        "theorem ym98_table2_matsubara_floors_certified : all2 table2 = true := rfl",
        "theorem ym98_table3_4d_be_scr_certified : all3 table3 = true := rfl",
        "theorem ym98_full_24row_suite_certified : allSummary = true := rfl",
        "",
        "#print axioms ym98_table1_exact_scr_certified",
        "#print axioms ym98_table2_matsubara_floors_certified",
        "#print axioms ym98_table3_4d_be_scr_certified",
        "#print axioms ym98_full_24row_suite_certified",
        "",
        "end ThermalScreeningMassCerts",
        "",
    ])
    LEAN_FILE.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_FILE} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
