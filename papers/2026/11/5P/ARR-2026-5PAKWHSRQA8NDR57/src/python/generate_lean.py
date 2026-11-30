"""Generate standalone zero-import true zero-axiom Lean 4.36.0 certificate file for YM-93."""
from __future__ import annotations

import json
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-charged-pion-magnetic-polarizability-bounds")
DATA = json.loads((WORK / "data" / "certs_magnetic_polarizability.json").read_text(encoding="utf-8"))
LEAN_DIR = WORK / "lean"
LEAN_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    t1 = DATA["table1_2d_hh"]
    t2 = DATA["table2_3d_hh"]
    t3 = DATA["table3_4d_be"]

    lines = [
        "-- YM-93 (ARR-2026-5PAKWHSRQA8NDR57): Standalone zero-import true zero-axiom Lean 4.36.0",
        "-- verification of all 24 exported discrete benchmark inequalities (Tables 1-3).",
        "-- Analytic proofs (Theorems 2.1, 3.1, 4.1) are proved in paper/main.tex.",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure RowHH where",
        "  row : Nat",
        "  sigLo : Int",
        "  sigHi : Int",
        "  dsigLo : Int",
        "  dsigHi : Int",
        "  dfLo : Int",
        "  dfHi : Int",
        "",
        "structure Row4DB where",
        "  row : Nat",
        "  kappaLo : Int",
        "  varDsigHi : Int",
        "  varCpHi18 : Int",
        "  herbstLo3 : Int",
        "  gainLo3 : Int",
        "",
        "def table1 : List RowHH := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ row := {r['row']}, sigLo := {r['sigma_lo_1e6']}, sigHi := {r['sigma_hi_1e6']}, "
            f"dsigLo := {r['dsigma_lo_1e6']}, dsigHi := {r['dsigma_hi_1e6']}, "
            f"dfLo := {r['df_lo_1e6']}, dfHi := {r['df_hi_1e6']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["", "]", "", "def table2 : List RowHH := ["]
    for r in t2:
        lines.append(
            f"  {{ row := {r['row']}, sigLo := {r['sigma_lo_1e6']}, sigHi := {r['sigma_hi_1e6']}, "
            f"dsigLo := {r['dsigma_lo_1e6']}, dsigHi := {r['dsigma_hi_1e6']}, "
            f"dfLo := {r['df_lo_1e6']}, dfHi := {r['df_hi_1e6']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table3 : List Row4DB := ["]
    for r in t3:
        lines.append(
            f"  {{ row := {r['row']}, kappaLo := {r['kappa_lo_1e6']}, varDsigHi := {r['var_dsig_hi_1e6']}, "
            f"varCpHi18 := {r['var_cp_hi_1e18']}, herbstLo3 := {r['c_cp_lo_1e3']}, gainLo3 := {r['gain_lo_1e3']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkHH (r : RowHH) : Bool :=",
        "  ilt 0 r.sigLo && ile r.sigLo r.sigHi && ilt 0 r.dsigLo && ile r.dsigLo r.dsigHi &&",
        "  ilt r.dsigHi r.sigLo && ilt 0 r.dfLo && ile r.dfLo r.dfHi",
        "",
        "def check4DB (r : Row4DB) : Bool :=",
        "  ilt 0 r.kappaLo && ilt 0 r.varDsigHi && ilt 0 r.varCpHi18 && ilt 0 r.herbstLo3 && ile 1000 r.gainLo3",
        "",
        "def allCheck {α : Type} (f : α → Bool) : List α → Bool",
        "  | [] => true",
        "  | x :: xs => f x && allCheck f xs",
        "",
        "theorem ym93_table1_2d_catalysis_valid : allCheck checkHH table1 = true := rfl",
        "",
        "theorem ym93_table2_3d_catalysis_valid : allCheck checkHH table2 = true := rfl",
        "",
        "theorem ym93_table3_4d_be_valid : allCheck check4DB table3 = true := rfl",
        "",
        "theorem ym93_counts_and_monotonicity :",
        f"    (ieq table1.length 10 && ieq table2.length 6 && ieq table3.length 8 &&",
        f"     ilt {t1[4]['sigma_hi_1e6']} {t1[5]['sigma_lo_1e6']} &&",
        f"     ilt {t1[4]['df_hi_1e6']} {t1[5]['df_lo_1e6']} &&",
        f"     ilt 200000000000000 {t3[6]['gain_lo_1e3']}) = true := rfl",
        "",
        "#print axioms ym93_table1_2d_catalysis_valid",
        "#print axioms ym93_table2_3d_catalysis_valid",
        "#print axioms ym93_table3_4d_be_valid",
        "#print axioms ym93_counts_and_monotonicity",
    ]
    # fix stray blank line before ]
    clean_lines = [ln for idx, ln in enumerate(lines) if not (ln == "" and idx + 1 < len(lines) and lines[idx + 1] == "]")]
    out_path = LEAN_DIR / "MagneticPolarizabilityCerts.lean"
    out_path.write_text("\n".join(clean_lines) + "\n", encoding="utf-8", newline="\n")
    print(f"WROTE {out_path} ({len(clean_lines)} lines)")


if __name__ == "__main__":
    main()
