"""Generate standalone zero-import zero-axiom Lean 4.36.0 certificate file for YM-90."""
from __future__ import annotations

import json
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-quark-number-susceptibility-chemical-bounds")
DATA = json.loads((WORK / "data" / "certs_quark_number.json").read_text(encoding="utf-8"))
LEAN_DIR = WORK / "lean"
LEAN_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    t1 = DATA["table1_2d_exact"]
    t2 = DATA["table2_1d_suN"]
    t3 = DATA["table3_4d_be"]

    lines = [
        "-- YM-90 (ARR-2026-14G2EYY2E18GJ8XA): Standalone zero-import zero-axiom Lean 4.36.0",
        "-- verification of all 24 exported discrete benchmark inequalities (Tables 1-3).",
        "-- Analytic proofs (Theorems 2.1, 3.1, 4.1) are proved in paper/main.tex.",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "",
        "structure Row2D where",
        "  row : Nat",
        "  chiLo : Int",
        "  chiHi : Int",
        "  envLo : Int",
        "  envHi : Int",
        "",
        "structure Row1D where",
        "  row : Nat",
        "  nColor : Nat",
        "  connLo : Int",
        "  connHi : Int",
        "  discLo : Int",
        "  discHi : Int",
        "  fullLo : Int",
        "  fullHi : Int",
        "  ratioLo : Int",
        "  ratioHi : Int",
        "",
        "structure Row4D where",
        "  row : Nat",
        "  nColor : Nat",
        "  kappaLo : Int",
        "  discUbHi : Int",
        "  varChiHi : Int",
        "  herbstLo : Int",
        "  gainLo : Int",
        "",
        "def table1 : List Row2D := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ row := {r['row']}, chiLo := {r['chi_lo_1e6']}, chiHi := {r['chi_hi_1e6']}, "
            f"envLo := {r['env_lo_1e6']}, envHi := {r['env_hi_1e6']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def table2 : List Row1D := [",
    ]
    for r in t2:
        lines.append(
            f"  {{ row := {r['row']}, nColor := {r['N']}, "
            f"connLo := {r['conn_lo_1e6']}, connHi := {r['conn_hi_1e6']}, "
            f"discLo := {r['disc_lo_1e6']}, discHi := {r['disc_hi_1e6']}, "
            f"fullLo := {r['full_lo_1e6']}, fullHi := {r['full_hi_1e6']}, "
            f"ratioLo := {r['ratio_lo_1e6']}, ratioHi := {r['ratio_hi_1e6']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def table3 : List Row4D := [",
    ]
    for r in t3:
        lines.append(
            f"  {{ row := {r['row']}, nColor := {r['N']}, "
            f"kappaLo := {r['kappa_lo_1e6']}, discUbHi := {r['disc_ub_hi_1e6']}, "
            f"varChiHi := {r['var_chi_nv_hi_1e6']}, herbstLo := {r['c_herbst_lo_1e6']}, "
            f"gainLo := {r['gain_n_lo_1e6']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "def check2D (r : Row2D) : Bool :=",
        "  ilt 0 r.chiLo && ile r.chiLo r.chiHi && ile r.envLo r.chiLo && ile r.chiHi r.envHi",
        "",
        "def check1D (r : Row1D) : Bool :=",
        "  let basic := ilt 0 r.fullLo && ile r.fullLo r.fullHi && ile r.connLo r.connHi &&",
        "               ile 0 r.discLo && ile r.discLo r.discHi && ile r.fullLo r.connHi &&",
        "               ilt 0 r.ratioLo && ile r.ratioLo r.ratioHi && ile r.ratioHi 1000000",
        "  match r.nColor with",
        "  | 2 => basic && ieq r.discLo 0 && ieq r.discHi 0 && ieq r.ratioLo 1000000",
        "  | _ => basic && ilt 0 r.discLo && ilt r.ratioHi 1000000",
        "",
        "def check4D (r : Row4D) : Bool :=",
        "  let basic := ilt 0 r.kappaLo && ile 0 r.discUbHi && ilt 0 r.varChiHi &&",
        "               ilt 0 r.herbstLo && ile 1000000 r.gainLo",
        "  match r.nColor with",
        "  | 2 => basic && ieq r.discUbHi 0",
        "  | _ => basic && ilt 0 r.discUbHi",
        "",
        "def allCheck {α : Type} (f : α → Bool) : List α → Bool",
        "  | [] => true",
        "  | x :: xs => f x && allCheck f xs",
        "",
        "theorem ym90_table1_valid : allCheck check2D table1 = true := rfl",
        "",
        "theorem ym90_table2_confinement_valid : allCheck check1D table2 = true := rfl",
        "",
        "theorem ym90_table3_4d_be_valid : allCheck check4D table3 = true := rfl",
        "",
        f"theorem ym90_row_count_and_sharpening :",
        f"    (table1.length == 10 && table2.length == 6 && table3.length == 8 &&",
        f"     ile 294000000 {t3[4]['gain_n_lo_1e6']} && ilt 18000000000 {t3[4]['c_herbst_lo_1e6']}) = true := rfl",
        "",
        "#print axioms ym90_table1_valid",
        "#print axioms ym90_table2_confinement_valid",
        "#print axioms ym90_table3_4d_be_valid",
        "#print axioms ym90_row_count_and_sharpening",
    ]
    out_path = LEAN_DIR / "QuarkNumberCerts.lean"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"WROTE {out_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
