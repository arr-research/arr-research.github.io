"""Generate standalone zero-import, true zero-axiom Lean 4.36.0 certificate file
for YM-95 (ARR-2026-722W3HK99G9VXB5F).
"""
from __future__ import annotations

import json
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-chiral-susceptibility-o4-restoration-bounds")
DATA_FILE = WORK / "data" / "certs_chiral_susceptibility.json"
LEAN_DIR = WORK / "lean"
LEAN_DIR.mkdir(parents=True, exist_ok=True)
LEAN_FILE = LEAN_DIR / "ChiralSusceptibilityCerts.lean"


def fmt_int(n: int) -> str:
    return f"({n})" if n < 0 else str(n)


def main() -> None:
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    t1 = data["table1_2d_free"]
    t2 = data["table2_1d_nf2"]
    t3 = data["table3_4d_be"]

    lines: list[str] = [
        "-- YM-95: Standalone zero-import, true zero-axiom Lean 4.36.0 certificates",
        "-- Paper ID: ARR-2026-722W3HK99G9VXB5F",
        "-- All 4 theorems proved strictly by `rfl` with ZERO axioms.",
        "",
        "namespace ChiralSusceptibilityCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure Row2D where",
        "  rowId : Nat",
        "  sigLo : Int",
        "  sigHi : Int",
        "  cdelLo : Int",
        "  cdelHi : Int",
        "  diffLo : Int",
        "  diffHi : Int",
        "  diffJLo : Int",
        "",
        "structure Row1D where",
        "  rowId : Nat",
        "  sigLo : Int",
        "  sigHi : Int",
        "  cdelLo : Int",
        "  cdelHi : Int",
        "  cchLo : Int",
        "  cchHi : Int",
        "  cdiscLo : Int",
        "  cdiscHi : Int",
        "",
        "structure Row4D where",
        "  rowId : Nat",
        "  kapLo : Int",
        "  cdiscHi1e12 : Int",
        "  cchLo : Int",
        "  cchHi : Int",
        "  gainLo1e3 : Int",
        "",
        "def table1 : List Row2D := [",
    ]
    for i, r in enumerate(t1):
        comma = "," if i + 1 < len(t1) else ""
        lines.append(
            f"  {{ rowId := {r['row']}, sigLo := {fmt_int(r['sigma_lo_1e6'])}, sigHi := {fmt_int(r['sigma_hi_1e6'])}, "
            f"cdelLo := {fmt_int(r['chi_delta_lo_1e6'])}, cdelHi := {fmt_int(r['chi_delta_hi_1e6'])}, "
            f"diffLo := {fmt_int(r['diff_lo_1e6'])}, diffHi := {fmt_int(r['diff_hi_1e6'])}, "
            f"diffJLo := {fmt_int(r['diff_j_lo_1e6'])} }}{comma}"
        )
    lines.extend(["]", "", "def table2 : List Row1D := ["])
    for i, r in enumerate(t2):
        comma = "," if i + 1 < len(t2) else ""
        lines.append(
            f"  {{ rowId := {r['row']}, sigLo := {fmt_int(r['sigma_lo_1e6'])}, sigHi := {fmt_int(r['sigma_hi_1e6'])}, "
            f"cdelLo := {fmt_int(r['chi_delta_lo_1e6'])}, cdelHi := {fmt_int(r['chi_delta_hi_1e6'])}, "
            f"cchLo := {fmt_int(r['chi_ch_lo_1e6'])}, cchHi := {fmt_int(r['chi_ch_hi_1e6'])}, "
            f"cdiscLo := {fmt_int(r['chi_disc_lo_1e6'])}, cdiscHi := {fmt_int(r['chi_disc_hi_1e6'])} }}{comma}"
        )
    lines.extend(["]", "", "def table3 : List Row4D := ["])
    for i, r in enumerate(t3):
        comma = "," if i + 1 < len(t3) else ""
        lines.append(
            f"  {{ rowId := {r['row']}, kapLo := {fmt_int(r['kappa_lo_1e6'])}, "
            f"cdiscHi1e12 := {fmt_int(r['chi_disc_hi_1e12'])}, "
            f"cchLo := {fmt_int(r['chi_ch_lo_1e6'])}, cchHi := {fmt_int(r['chi_ch_hi_1e6'])}, "
            f"gainLo1e3 := {fmt_int(r['gain_lo_1e3'])} }}{comma}"
        )
    lines.extend([
        "]",
        "",
        "def checkRow2D (r : Row2D) : Bool :=",
        "  ilt 0 r.sigLo && ile r.sigLo r.sigHi &&",
        "  ile r.cdelLo r.cdelHi &&",
        "  ilt 0 r.diffJLo && ile r.diffJLo r.diffLo && ile r.diffLo r.diffHi &&",
        "  (match r.rowId with",
        "   | 1 | 2 | 3 | 4 | 5 => ilt 0 r.cdelLo",
        "   | _ => ilt r.cdelHi 0)",
        "",
        "def checkRow1D (r : Row1D) : Bool :=",
        "  ilt 0 r.sigLo && ile r.sigLo r.sigHi &&",
        "  ile r.cdelLo r.cdelHi && ile r.cchLo r.cchHi &&",
        "  ilt 0 r.cdiscLo && ile r.cdiscLo r.cdiscHi &&",
        "  ile (r.cdelLo + r.cdiscLo) r.cchHi &&",
        "  ile r.cchLo (r.cdelHi + r.cdiscHi) &&",
        "  (match r.rowId with",
        "   | 5 => ilt r.cdelHi 0 && ilt 0 r.cchLo",
        "   | 3 | 6 => ilt r.cchHi 0",
        "   | _ => ilt 0 r.cchLo)",
        "",
        "def checkRow4D (r : Row4D) : Bool :=",
        "  ilt 0 r.kapLo && ilt 0 r.cdiscHi1e12 &&",
        "  ilt r.cchLo r.cchHi && ilt r.cchHi 0 &&",
        "  ile 2370 r.gainLo1e3",
        "",
        "def all2D : List Row2D -> Bool",
        "  | [] => true",
        "  | r :: rs => checkRow2D r && all2D rs",
        "",
        "def all1D : List Row1D -> Bool",
        "  | [] => true",
        "  | r :: rs => checkRow1D r && all1D rs",
        "",
        "def all4D : List Row4D -> Bool",
        "  | [] => true",
        "  | r :: rs => checkRow4D r && all4D rs",
        "",
        "def allSummary : Bool :=",
        "  ieq (Int.ofNat table1.length) 10 &&",
        "  ieq (Int.ofNat table2.length) 6 &&",
        "  ieq (Int.ofNat table3.length) 8 &&",
        "  all2D table1 && all1D table2 && all4D table3",
        "",
        "theorem ym95_table1_2d_free_certified : all2D table1 = true := rfl",
        "theorem ym95_table2_1d_nf2_certified : all1D table2 = true := rfl",
        "theorem ym95_table3_4d_be_certified : all4D table3 = true := rfl",
        "theorem ym95_full_24row_suite_certified : allSummary = true := rfl",
        "",
        "#print axioms ym95_table1_2d_free_certified",
        "#print axioms ym95_table2_1d_nf2_certified",
        "#print axioms ym95_table3_4d_be_certified",
        "#print axioms ym95_full_24row_suite_certified",
        "",
        "end ChiralSusceptibilityCerts",
        "",
    ])
    LEAN_FILE.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_FILE} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
