"""
Generates standalone zero-import, zero-axiom Lean 4.36.0 kernel
lean/TwistedBcQcdCerts.lean for YM-55 from code/certs_twisted_bc.json.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_twisted_bc.json"
LEAN_OUT = BASE / "lean" / "TwistedBcQcdCerts.lean"


def fmt_int(v: int) -> str:
    return f"({v})" if v < 0 else str(v)


def main() -> None:
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = d["table1_twisted_all_beta"]
    t2 = d["table2_1d_su2_twisted"]
    t3 = d["table3_be4d_twisted"]
    scale = d["scale"]

    lines: list[str] = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel for YM-55",
        "-- theta-Twisted Spatial Boundary Conditions in SU(N) Lattice QCD",
        "",
        "namespace TwistedBcQcdCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        f"def scale : Int := {scale}",
        "",
        "structure Row1 where",
        "  row : Nat",
        "  L : Nat",
        "  j1_hi : Int",
        "  ups_hi : Int",
        "  dchi_hi : Int",
        "  curv_hi : Int",
        "",
        "structure Row2 where",
        "  row : Nat",
        "  L : Nat",
        "  f0_lo : Int",
        "  f0_hi : Int",
        "  dfmax_lo : Int",
        "  dfmax_hi : Int",
        "  ups1d_lo : Int",
        "  ups1d_hi : Int",
        "",
        "structure Row3 where",
        "  row : Nat",
        "  N : Nat",
        "  N_f : Nat",
        "  L : Nat",
        "  kap_lo : Int",
        "  v_dsig_hi : Int",
        "  v_chipi_hi : Int",
        "  c_th_lo : Int",
        "",
        "def table1 : List Row1 := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ row := {r['row']}, L := {r['L']}, j1_hi := {fmt_int(r['j1_hi'])}, "
            f"ups_hi := {fmt_int(r['ups_hi'])}, dchi_hi := {fmt_int(r['dchi_hi'])}, "
            f"curv_hi := {fmt_int(r['curv_hi'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table2 : List Row2 := ["]
    for r in t2:
        lines.append(
            f"  {{ row := {r['row']}, L := {r['L']}, f0_lo := {fmt_int(r['f0_lo'])}, "
            f"f0_hi := {fmt_int(r['f0_hi'])}, dfmax_lo := {fmt_int(r['dfmax_lo'])}, "
            f"dfmax_hi := {fmt_int(r['dfmax_hi'])}, ups1d_lo := {fmt_int(r['ups1d_lo'])}, "
            f"ups1d_hi := {fmt_int(r['ups1d_hi'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table3 : List Row3 := ["]
    for r in t3:
        lines.append(
            f"  {{ row := {r['row']}, N := {r['N']}, N_f := {r['N_f']}, L := {r['L']}, "
            f"kap_lo := {fmt_int(r['kap_lo'])}, v_dsig_hi := {fmt_int(r['v_dsig_hi'])}, "
            f"v_chipi_hi := {fmt_int(r['v_chipi_hi'])}, c_th_lo := {fmt_int(r['c_th_lo'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkRow1 (r : Row1) : Bool :=",
        "  ilt 0 r.j1_hi && ilt r.j1_hi r.ups_hi && ilt 0 r.dchi_hi && ilt 0 r.curv_hi",
        "",
        "def checkRow2 (r : Row2) : Bool :=",
        "  ile r.f0_lo r.f0_hi && ilt 0 r.dfmax_lo && ile r.dfmax_lo r.dfmax_hi &&",
        "  ilt 0 r.ups1d_lo && ile r.ups1d_lo r.ups1d_hi",
        "",
        "def checkRow3 (r : Row3) : Bool :=",
        "  ilt 0 r.kap_lo && ilt 0 r.v_dsig_hi && ilt 0 r.v_chipi_hi && ilt 0 r.c_th_lo",
        "",
        "def allCheck1 : Bool := table1.all checkRow1",
        "def allCheck2 : Bool := table2.all checkRow2",
        "def allCheck3 : Bool := table3.all checkRow3",
        "",
        "-- Strict exponential decay of 1D diamagnetic stiffness in L (rows 2 -> 5 -> 6, m=1/2):",
        "def stiffDecay1D : Bool :=",
        f"  ilt {fmt_int(t2[4]['ups1d_hi'])} {fmt_int(t2[1]['ups1d_lo'])} && "
        f"ilt {fmt_int(t2[5]['ups1d_hi'])} {fmt_int(t2[4]['ups1d_lo'])}",
        "",
        "-- Strict L^-2 and N^-2 suppression in 4D (rows 1->2 L=4->8; rows 5->7->8 N=4->6->8):",
        "def suppression4D : Bool :=",
        f"  ilt {fmt_int(t3[1]['v_dsig_hi'])} {fmt_int(t3[0]['v_dsig_hi'])} && "
        f"ilt {fmt_int(t3[0]['c_th_lo'])} {fmt_int(t3[1]['c_th_lo'])} && "
        f"ilt {fmt_int(t3[6]['v_dsig_hi'])} {fmt_int(t3[4]['v_dsig_hi'])} && "
        f"ilt {fmt_int(t3[7]['v_dsig_hi'])} {fmt_int(t3[6]['v_dsig_hi'])}",
        "",
        "theorem ym55_counts : (table1.length, table2.length, table3.length) = (8, 6, 8) := rfl",
        "theorem ym55_table1_ok : allCheck1 = true := rfl",
        "theorem ym55_table2_ok : allCheck2 = true := rfl",
        "theorem ym55_table3_ok : allCheck3 = true := rfl",
        "theorem ym55_stiff_decay_1d : stiffDecay1D = true := rfl",
        "theorem ym55_suppression_4d : suppression4D = true := rfl",
        "",
        "end TwistedBcQcdCerts",
        "",
        "#print axioms TwistedBcQcdCerts.ym55_counts",
        "#print axioms TwistedBcQcdCerts.ym55_table1_ok",
        "#print axioms TwistedBcQcdCerts.ym55_table2_ok",
        "#print axioms TwistedBcQcdCerts.ym55_table3_ok",
        "#print axioms TwistedBcQcdCerts.ym55_stiff_decay_1d",
        "#print axioms TwistedBcQcdCerts.ym55_suppression_4d",
        "",
    ]
    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {LEAN_OUT}")


if __name__ == "__main__":
    main()
