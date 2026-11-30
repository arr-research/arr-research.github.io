"""Generate standalone zero-import, true zero-axiom Lean 4.36.0 certificate file
for YM-97 (ARR-2026-2JQ1YSQGSX8QK972).
"""
from __future__ import annotations

import json
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-baryon-strangeness-correlation-cbs-bounds")
DATA_FILE = WORK / "data" / "certs_cbs.json"
LEAN_DIR = WORK / "lean"
LEAN_DIR.mkdir(parents=True, exist_ok=True)
LEAN_FILE = LEAN_DIR / "BaryonStrangenessCbsCerts.lean"


def fmt_int(n: int) -> str:
    return f"({n})" if n < 0 else str(n)


def main() -> None:
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    t1 = data["table1_1d_cbs"]
    t2 = data["table2_heavy_s_limit"]
    t3 = data["table3_4d_be_2p1"]

    lines: list[str] = [
        "-- YM-97: Standalone zero-import, true zero-axiom Lean 4.36.0 certificates",
        "-- Paper ID: ARR-2026-2JQ1YSQGSX8QK972",
        "-- All 4 theorems proved strictly by `rfl` with ZERO axioms.",
        "",
        "namespace BaryonStrangenessCbsCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure Row1D where",
        "  rowId : Nat",
        "  c21Lo : Int",
        "  c21Hi : Int",
        "  c11Lo : Int",
        "  c11Hi : Int",
        "",
        "structure RowLim where",
        "  rowId : Nat",
        "  c21Lo : Int",
        "  c21Hi : Int",
        "  c11Lo : Int",
        "  c11Hi : Int",
        "",
        "structure Row4D where",
        "  rowId : Nat",
        "  kapLo : Int",
        "  devHi1e12 : Int",
        "  sgapHi1e12 : Int",
        "  varHi1e12 : Int",
        "  gainLo1e3 : Int",
        "",
        "def table1 : List Row1D := [",
    ]
    for i, r in enumerate(t1):
        comma = "," if i + 1 < len(t1) else ""
        lines.append(
            f"  {{ rowId := {r['row']}, c21Lo := {fmt_int(r['cbs21_lo_1e6'])}, c21Hi := {fmt_int(r['cbs21_hi_1e6'])}, "
            f"c11Lo := {fmt_int(r['cbs11_lo_1e6'])}, c11Hi := {fmt_int(r['cbs11_hi_1e6'])} }}{comma}"
        )
    lines.extend(["]", "", "def table2 : List RowLim := ["])
    for i, r in enumerate(t2):
        comma = "," if i + 1 < len(t2) else ""
        lines.append(
            f"  {{ rowId := {r['row']}, c21Lo := {fmt_int(r['c21_inf_lo_1e6'])}, c21Hi := {fmt_int(r['c21_inf_hi_1e6'])}, "
            f"c11Lo := {fmt_int(r['c11_inf_lo_1e6'])}, c11Hi := {fmt_int(r['c11_inf_hi_1e6'])} }}{comma}"
        )
    lines.extend(["]", "", "def table3 : List Row4D := ["])
    for i, r in enumerate(t3):
        comma = "," if i + 1 < len(t3) else ""
        lines.append(
            f"  {{ rowId := {r['row']}, kapLo := {fmt_int(r['kappa_lo_1e6'])}, "
            f"devHi1e12 := {fmt_int(r['dev_bs_hi_1e12'])}, sgapHi1e12 := {fmt_int(r['s_gap_hi_1e12'])}, "
            f"varHi1e12 := {fmt_int(r['var_dsig_hi_1e12'])}, gainLo1e3 := {fmt_int(r['gain_lo_1e3'])} }}{comma}"
        )
    lines.extend([
        "]",
        "",
        "def checkRow1D (r : Row1D) : Bool :=",
        "  ilt 0 r.c21Lo && ile r.c21Lo r.c21Hi &&",
        "  ilt 0 r.c11Lo && ile r.c11Lo r.c11Hi &&",
        "  (match r.rowId with",
        "   | 2 => ieq r.c21Lo 1000000 && ieq r.c21Hi 1000000",
        "   | 3 | 4 | 5 => ilt 1000000 r.c21Lo && ilt 1000000 r.c11Lo",
        "   | _ => ilt r.c21Hi 1000000 && ilt r.c11Hi 1000000)",
        "",
        "def checkRowLim (r : RowLim) : Bool :=",
        "  ilt 0 r.c21Lo && ile r.c21Lo r.c21Hi &&",
        "  ilt 0 r.c11Lo && ile r.c11Lo r.c11Hi &&",
        "  (match r.rowId with",
        "   | 1 | 2 => ilt 1000000 r.c21Lo && ilt 1000000 r.c11Lo",
        "   | 3 => ilt 1000000 r.c21Lo && ilt r.c11Hi 1000000",
        "   | _ => ilt r.c21Hi 1000000 && ilt r.c11Hi 1000000)",
        "",
        "def checkRow4D (r : Row4D) : Bool :=",
        "  ilt 0 r.kapLo && ilt 0 r.devHi1e12 && ilt 0 r.sgapHi1e12 &&",
        "  ilt 0 r.varHi1e12 && ile 14200 r.gainLo1e3",
        "",
        "def all1D : List Row1D -> Bool",
        "  | [] => true",
        "  | r :: rs => checkRow1D r && all1D rs",
        "",
        "def allLim : List RowLim -> Bool",
        "  | [] => true",
        "  | r :: rs => checkRowLim r && allLim rs",
        "",
        "def all4D : List Row4D -> Bool",
        "  | [] => true",
        "  | r :: rs => checkRow4D r && all4D rs",
        "",
        "def allSummary : Bool :=",
        "  ieq (Int.ofNat table1.length) 10 &&",
        "  ieq (Int.ofNat table2.length) 6 &&",
        "  ieq (Int.ofNat table3.length) 8 &&",
        "  all1D table1 && allLim table2 && all4D table3",
        "",
        "theorem ym97_table1_1d_cbs_certified : all1D table1 = true := rfl",
        "theorem ym97_table2_heavy_s_certified : allLim table2 = true := rfl",
        "theorem ym97_table3_4d_be_certified : all4D table3 = true := rfl",
        "theorem ym97_full_24row_suite_certified : allSummary = true := rfl",
        "",
        "#print axioms ym97_table1_1d_cbs_certified",
        "#print axioms ym97_table2_heavy_s_certified",
        "#print axioms ym97_table3_4d_be_certified",
        "#print axioms ym97_full_24row_suite_certified",
        "",
        "end BaryonStrangenessCbsCerts",
        "",
    ])
    LEAN_FILE.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_FILE} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
