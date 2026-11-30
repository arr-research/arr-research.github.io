"""Generate standalone zero-import true zero-axiom Lean 4.36.0 certificate file for YM-91."""
from __future__ import annotations

import json
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-meson-dispersion-relation-momentum-bounds")
DATA = json.loads((WORK / "data" / "certs_meson_dispersion.json").read_text(encoding="utf-8"))
LEAN_DIR = WORK / "lean"
LEAN_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    t1 = DATA["table1_2d_momentum"]
    t2 = DATA["table2_2d_dispersion"]
    t3 = DATA["table3_4d_be"]

    lines = [
        "-- YM-91 (ARR-2026-0XC8YP5EVA8HWV0M): Standalone zero-import true zero-axiom Lean 4.36.0",
        "-- verification of all 24 exported discrete benchmark inequalities (Tables 1-3).",
        "-- Analytic proofs (Theorems 2.1, 3.1, 4.1) are proved in paper/main.tex.",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure Row2DMom where",
        "  row : Nat",
        "  cpLo : Int",
        "  cpHi : Int",
        "  deltaLo : Int",
        "  deltaHi : Int",
        "  ctHi : Int",
        "",
        "structure RowDisp where",
        "  row : Nat",
        "  effLo : Int",
        "  effHi : Int",
        "  thrLo : Int",
        "  thrHi : Int",
        "  chiRatLo : Int",
        "  chiRatHi : Int",
        "  lbChiLo : Int",
        "",
        "structure Row4D where",
        "  row : Nat",
        "  kappaLo : Int",
        "  varHi18 : Int",
        "  herbstLo3 : Int",
        "  gainLo3 : Int",
        "",
        "def table1 : List Row2DMom := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ row := {r['row']}, cpLo := {r['cp_lo_1e6']}, cpHi := {r['cp_hi_1e6']}, "
            f"deltaLo := {r['delta_lo_1e6']}, deltaHi := {r['delta_hi_1e6']}, ctHi := {r['ct_hi_1e6']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def table2 : List RowDisp := [",
    ]
    for r in t2:
        lines.append(
            f"  {{ row := {r['row']}, effLo := {r['e_eff_lo_1e6']}, effHi := {r['e_eff_hi_1e6']}, "
            f"thrLo := {r['e_thr_lo_1e6']}, thrHi := {r['e_thr_hi_1e6']}, "
            f"chiRatLo := {r['chi_rat_lo_1e6']}, chiRatHi := {r['chi_rat_hi_1e6']}, lbChiLo := {r['lb_chi_lo_1e6']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def table3 : List Row4D := [",
    ]
    for r in t3:
        lines.append(
            f"  {{ row := {r['row']}, kappaLo := {r['kappa_lo_1e6']}, varHi18 := {r['var_hi_1e18']}, "
            f"herbstLo3 := {r['c_herbst_lo_1e3']}, gainLo3 := {r['gain_lo_1e3']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkMom (r : Row2DMom) : Bool :=",
        "  ilt 0 r.cpLo && ile r.cpLo r.cpHi && ile 0 r.deltaLo && ile r.deltaLo r.deltaHi &&",
        "  ile (r.cpHi + r.deltaLo) r.ctHi",
        "",
        "def checkDisp (r : RowDisp) : Bool :=",
        "  ilt 0 r.effLo && ile r.effLo r.effHi && ilt 0 r.thrLo && ile r.thrLo r.thrHi &&",
        "  ile r.effLo r.thrHi && ile r.lbChiLo r.chiRatLo && ile r.chiRatLo r.chiRatHi &&",
        "  ile r.chiRatHi 1000000",
        "",
        "def check4D (r : Row4D) : Bool :=",
        "  ilt 0 r.kappaLo && ilt 0 r.varHi18 && ilt 0 r.herbstLo3 && ile 1000 r.gainLo3",
        "",
        "def allCheck {α : Type} (f : α → Bool) : List α → Bool",
        "  | [] => true",
        "  | x :: xs => f x && allCheck f xs",
        "",
        "theorem ym91_table1_momentum_valid : allCheck checkMom table1 = true := rfl",
        "",
        "theorem ym91_table2_dispersion_valid : allCheck checkDisp table2 = true := rfl",
        "",
        "theorem ym91_table3_4d_be_valid : allCheck check4D table3 = true := rfl",
        "",
        f"theorem ym91_counts_and_hundred_billion_gain :",
        f"    (ieq table1.length 10 && ieq table2.length 6 && ieq table3.length 8 &&",
        f"     ieq {t1[4]['cp_lo_1e6']} {t1[5]['cp_lo_1e6']} &&",
        f"     ilt 550000000000 {t3[4]['gain_lo_1e3']} &&",
        f"     ilt 200000000000000 {t3[6]['gain_lo_1e3']}) = true := rfl",
        "",
        "#print axioms ym91_table1_momentum_valid",
        "#print axioms ym91_table2_dispersion_valid",
        "#print axioms ym91_table3_4d_be_valid",
        "#print axioms ym91_counts_and_hundred_billion_gain",
    ]
    out_path = LEAN_DIR / "MesonDispersionCerts.lean"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"WROTE {out_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
