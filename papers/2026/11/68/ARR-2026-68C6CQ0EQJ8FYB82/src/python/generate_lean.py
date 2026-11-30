"""
Generates standalone zero-import, zero-axiom Lean 4.36.0 kernel
lean/HigherRepCasimirCerts.lean for YM-54 from code/certs_higher_rep_casimir.json.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_higher_rep_casimir.json"
LEAN_OUT = BASE / "lean" / "HigherRepCasimirCerts.lean"


def fmt_int(v: int) -> str:
    return f"({v})" if v < 0 else str(v)


def main() -> None:
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = d["table1_char_casimir"]
    t2 = d["table2_2d_su2_casimir"]
    t3 = d["table3_be4d_polyakov"]
    scale = d["scale"]

    lines: list[str] = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel for YM-54",
        "-- Higher-Representation Polyakov Loops and Casimir Scaling in SU(N) Lattice Gauge Theory",
        "",
        "namespace HigherRepCasimirCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        f"def scale : Int := {scale}",
        "",
        "structure Row1 where",
        "  row : Nat",
        "  N : Nat",
        "  pa_min_lo : Int",
        "  ca_cf_lo : Int",
        "  ca_cf_hi : Int",
        "  cs2_cf_lo : Int",
        "  ca2_cf_lo : Int",
        "",
        "structure Row2 where",
        "  row : Nat",
        "  two_j : Nat",
        "  sig_half_lo : Int",
        "  sig_half_hi : Int",
        "  sig_j_lo : Int",
        "  sig_j_hi : Int",
        "  R_lo : Int",
        "  R_hi : Int",
        "",
        "structure Row3 where",
        "  row : Nat",
        "  N : Nat",
        "  N_tau : Nat",
        "  N_f : Nat",
        "  kap_lo : Int",
        "  v_var_hi : Int",
        "  v_cov_hi : Int",
        "  c_R_lo : Int",
        "",
        "def table1 : List Row1 := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ row := {r['row']}, N := {r['N']}, pa_min_lo := {fmt_int(r['pa_min_lo'])}, "
            f"ca_cf_lo := {fmt_int(r['ca_cf_lo'])}, ca_cf_hi := {fmt_int(r['ca_cf_hi'])}, "
            f"cs2_cf_lo := {fmt_int(r['cs2_cf_lo'])}, ca2_cf_lo := {fmt_int(r['ca2_cf_lo'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table2 : List Row2 := ["]
    for r in t2:
        lines.append(
            f"  {{ row := {r['row']}, two_j := {r['two_j']}, "
            f"sig_half_lo := {fmt_int(r['sig_half_lo'])}, sig_half_hi := {fmt_int(r['sig_half_hi'])}, "
            f"sig_j_lo := {fmt_int(r['sig_j_lo'])}, sig_j_hi := {fmt_int(r['sig_j_hi'])}, "
            f"R_lo := {fmt_int(r['R_lo'])}, R_hi := {fmt_int(r['R_hi'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table3 : List Row3 := ["]
    for r in t3:
        lines.append(
            f"  {{ row := {r['row']}, N := {r['N']}, N_tau := {r['N_tau']}, N_f := {r['N_f']}, "
            f"kap_lo := {fmt_int(r['kap_lo'])}, v_var_hi := {fmt_int(r['v_var_hi'])}, "
            f"v_cov_hi := {fmt_int(r['v_cov_hi'])}, c_R_lo := {fmt_int(r['c_R_lo'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkRow1 (r : Row1) : Bool :=",
        "  ilt r.pa_min_lo 0 && ilt (2 * scale) r.ca_cf_lo && ile r.ca_cf_lo r.ca_cf_hi &&",
        "  ilt (2 * scale) r.cs2_cf_lo && ile 0 r.ca2_cf_lo && ilt r.ca2_cf_lo (2 * scale)",
        "",
        "-- Strict sub-Casimir scaling 3/(2(j+1)) < R_j(beta) < 1, i.e., 3*scale < (two_j + 2)*R_lo",
        "def checkRow2 (r : Row2) : Bool :=",
        "  ilt 0 r.sig_half_lo && ile r.sig_half_lo r.sig_half_hi &&",
        "  ilt r.sig_half_hi r.sig_j_lo && ile r.sig_j_lo r.sig_j_hi &&",
        "  ilt (3 * scale) ((Int.ofNat r.two_j + 2) * r.R_lo) &&",
        "  ile r.R_lo r.R_hi && ilt r.R_hi scale",
        "",
        "def checkRow3 (r : Row3) : Bool :=",
        "  ilt 0 r.kap_lo && ilt 0 r.v_var_hi && ilt 0 r.v_cov_hi && ilt 0 r.c_R_lo",
        "",
        "def allCheck1 : Bool := table1.all checkRow1",
        "def allCheck2 : Bool := table2.all checkRow2",
        "def allCheck3 : Bool := table3.all checkRow3",
        "",
        "-- Strict 2D monotonicity of R_1(beta) as beta increases (rows 1 -> 2 -> 3):",
        "def r1Monotone : Bool :=",
        f"  ilt {fmt_int(t2[0]['R_hi'])} {fmt_int(t2[1]['R_lo'])} && ilt {fmt_int(t2[1]['R_hi'])} {fmt_int(t2[2]['R_lo'])}",
        "",
        "-- Strict 4D large-N decay of V_s Var(P_A) and growth of Herbst rate c_A (rows 7 -> 8):",
        "def largeNDecay : Bool :=",
        f"  ilt {fmt_int(t3[7]['v_var_hi'])} {fmt_int(t3[6]['v_var_hi'])} && "
        f"ilt {fmt_int(t3[7]['v_cov_hi'])} {fmt_int(t3[6]['v_cov_hi'])} && "
        f"ilt {fmt_int(t3[6]['c_R_lo'])} {fmt_int(t3[7]['c_R_lo'])}",
        "",
        "theorem ym54_counts : (table1.length, table2.length, table3.length) = (8, 6, 8) := rfl",
        "theorem ym54_table1_ok : allCheck1 = true := rfl",
        "theorem ym54_table2_ok : allCheck2 = true := rfl",
        "theorem ym54_table3_ok : allCheck3 = true := rfl",
        "theorem ym54_r1_monotone : r1Monotone = true := rfl",
        "theorem ym54_largeN_decay : largeNDecay = true := rfl",
        "",
        "end HigherRepCasimirCerts",
        "",
        "#print axioms HigherRepCasimirCerts.ym54_counts",
        "#print axioms HigherRepCasimirCerts.ym54_table1_ok",
        "#print axioms HigherRepCasimirCerts.ym54_table2_ok",
        "#print axioms HigherRepCasimirCerts.ym54_table3_ok",
        "#print axioms HigherRepCasimirCerts.ym54_r1_monotone",
        "#print axioms HigherRepCasimirCerts.ym54_largeN_decay",
        "",
    ]
    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {LEAN_OUT}")


if __name__ == "__main__":
    main()
