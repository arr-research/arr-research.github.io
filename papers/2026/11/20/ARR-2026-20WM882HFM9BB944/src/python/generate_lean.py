"""
Generates standalone zero-import, zero-axiom Lean 4.36.0 kernel
lean/SymanzikRectQcdCerts.lean for YM-56 from code/certs_symanzik_rect.json.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_symanzik_rect.json"
LEAN_OUT = BASE / "lean" / "SymanzikRectQcdCerts.lean"


def fmt_int(v: int) -> str:
    return f"({v})" if v < 0 else str(v)


def main() -> None:
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = d["table1_symanzik_penalty"]
    t2 = d["table2_2p_su2_symanzik"]
    t3 = d["table3_be4d_symanzik"]
    scale = d["scale"]

    lines: list[str] = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel for YM-56",
        "-- Symanzik / Luscher-Weisz 1x2 Rectangular-Loop Improved SU(N) Lattice Gauge Theory",
        "",
        "namespace SymanzikRectQcdCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        f"def scale : Int := {scale}",
        "",
        "structure Row1 where",
        "  row : Nat",
        "  k_sym_hi : Int",
        "  g_max_lo : Int",
        "  df_hi : Int",
        "",
        "structure Row2 where",
        "  row : Nat",
        "  f2p_lo : Int",
        "  f2p_hi : Int",
        "  p12_lo : Int",
        "  p12_hi : Int",
        "",
        "structure Row3 where",
        "  row : Nat",
        "  N : Nat",
        "  N_f : Nat",
        "  kap_lo : Int",
        "  v_p12_hi : Int",
        "  v_cov_hi : Int",
        "  c_12_lo : Int",
        "",
        "def table1 : List Row1 := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ row := {r['row']}, k_sym_hi := {fmt_int(r['k_sym_hi'])}, "
            f"g_max_lo := {fmt_int(r['g_max_lo'])}, df_hi := {fmt_int(r['df_hi'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table2 : List Row2 := ["]
    for r in t2:
        lines.append(
            f"  {{ row := {r['row']}, f2p_lo := {fmt_int(r['f2p_lo'])}, f2p_hi := {fmt_int(r['f2p_hi'])}, "
            f"p12_lo := {fmt_int(r['p12_lo'])}, p12_hi := {fmt_int(r['p12_hi'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table3 : List Row3 := ["]
    for r in t3:
        lines.append(
            f"  {{ row := {r['row']}, N := {r['N']}, N_f := {r['N_f']}, "
            f"kap_lo := {fmt_int(r['kap_lo'])}, v_p12_hi := {fmt_int(r['v_p12_hi'])}, "
            f"v_cov_hi := {fmt_int(r['v_cov_hi'])}, c_12_lo := {fmt_int(r['c_12_lo'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkRow1 (r : Row1) : Bool :=",
        "  ile (24 * scale) r.k_sym_hi && ilt 0 r.g_max_lo && ile 0 r.df_hi",
        "",
        "def checkRow2 (r : Row2) : Bool :=",
        "  ile r.f2p_lo r.f2p_hi && ilt (-scale) r.p12_lo && ile r.p12_lo r.p12_hi && ilt r.p12_hi scale",
        "",
        "def checkRow3 (r : Row3) : Bool :=",
        "  ilt 0 r.kap_lo && ilt 0 r.v_p12_hi && ilt 0 r.v_cov_hi && ilt 0 r.c_12_lo",
        "",
        "def allCheck1 : Bool := table1.all checkRow1",
        "def allCheck2 : Bool := table2.all checkRow2",
        "def allCheck3 : Bool := table3.all checkRow3",
        "",
        "-- Strict ordering of curvature threshold gamma_max: Wilson > Symanzik > Iwasaki > DBW2 (rows 1,2,6,8):",
        "def thresholdOrder : Bool :=",
        f"  ilt {fmt_int(t1[1]['g_max_lo'])} {fmt_int(t1[0]['g_max_lo'])} && "
        f"ilt {fmt_int(t1[5]['g_max_lo'])} {fmt_int(t1[1]['g_max_lo'])} && "
        f"ilt {fmt_int(t1[7]['g_max_lo'])} {fmt_int(t1[5]['g_max_lo'])}",
        "",
        "-- Strict 4D large-N Symanzik variance decay and Herbst growth (rows 6 -> 7 -> 8, N=4->6->8):",
        "def largeNSymanzik : Bool :=",
        f"  ilt {fmt_int(t3[6]['v_p12_hi'])} {fmt_int(t3[5]['v_p12_hi'])} && "
        f"ilt {fmt_int(t3[7]['v_p12_hi'])} {fmt_int(t3[6]['v_p12_hi'])} && "
        f"ilt {fmt_int(t3[5]['c_12_lo'])} {fmt_int(t3[6]['c_12_lo'])} && "
        f"ilt {fmt_int(t3[6]['c_12_lo'])} {fmt_int(t3[7]['c_12_lo'])}",
        "",
        "theorem ym56_counts : (table1.length, table2.length, table3.length) = (8, 6, 8) := rfl",
        "theorem ym56_table1_ok : allCheck1 = true := rfl",
        "theorem ym56_table2_ok : allCheck2 = true := rfl",
        "theorem ym56_table3_ok : allCheck3 = true := rfl",
        "theorem ym56_threshold_order : thresholdOrder = true := rfl",
        "theorem ym56_largeN_symanzik : largeNSymanzik = true := rfl",
        "",
        "end SymanzikRectQcdCerts",
        "",
        "#print axioms SymanzikRectQcdCerts.ym56_counts",
        "#print axioms SymanzikRectQcdCerts.ym56_table1_ok",
        "#print axioms SymanzikRectQcdCerts.ym56_table2_ok",
        "#print axioms SymanzikRectQcdCerts.ym56_table3_ok",
        "#print axioms SymanzikRectQcdCerts.ym56_threshold_order",
        "#print axioms SymanzikRectQcdCerts.ym56_largeN_symanzik",
        "",
    ]
    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {LEAN_OUT}")


if __name__ == "__main__":
    main()
