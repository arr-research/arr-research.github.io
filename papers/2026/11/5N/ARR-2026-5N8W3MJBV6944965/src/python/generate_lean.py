"""
Generates standalone zero-import, zero-axiom Lean 4.36.0 kernel
lean/QcdQedMCerts.lean for YM-57 from code/certs_qcd_qedm.json.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_qcd_qedm.json"
LEAN_OUT = BASE / "lean" / "QcdQedMCerts.lean"


def fmt_int(v: int) -> str:
    return f"({v})" if v < 0 else str(v)


def main() -> None:
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = d["table1_quenched_em"]
    t2 = d["table2_1d_su2_qedm"]
    t3 = d["table3_be4d_qcd_qedm"]
    scale = d["scale"]

    lines: list[str] = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel for YM-57",
        "-- Dynamical 4D Lattice QCD + Massive-Photon Electrodynamics (QED_M)",
        "",
        "namespace QcdQedMCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        f"def scale : Int := {scale}",
        "",
        "structure Row1 where",
        "  row : Nat",
        "  q_ceil_hi : Int",
        "  pw_cap_hi : Int",
        "  a2_cap_hi : Int",
        "",
        "structure Row2 where",
        "  row : Nat",
        "  N_tau : Nat",
        "  fe_lo : Int",
        "  fe_hi : Int",
        "  dfem_lo : Int",
        "  dfem_hi : Int",
        "",
        "structure Row3 where",
        "  row : Nat",
        "  N : Nat",
        "  kap_lo : Int",
        "  v_cov_hi : Int",
        "  em_dyn_hi : Int",
        "  c_g_lo : Int",
        "",
        "def table1 : List Row1 := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ row := {r['row']}, q_ceil_hi := {fmt_int(r['q_ceil_hi'])}, "
            f"pw_cap_hi := {fmt_int(r['pw_cap_hi'])}, a2_cap_hi := {fmt_int(r['a2_cap_hi'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table2 : List Row2 := ["]
    for r in t2:
        lines.append(
            f"  {{ row := {r['row']}, N_tau := {r['N_tau']}, fe_lo := {fmt_int(r['fe_lo'])}, "
            f"fe_hi := {fmt_int(r['fe_hi'])}, dfem_lo := {fmt_int(r['dfem_lo'])}, "
            f"dfem_hi := {fmt_int(r['dfem_hi'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += ["]", "", "def table3 : List Row3 := ["]
    for r in t3:
        lines.append(
            f"  {{ row := {r['row']}, N := {r['N']}, kap_lo := {fmt_int(r['kap_lo'])}, "
            f"v_cov_hi := {fmt_int(r['v_cov_hi'])}, em_dyn_hi := {fmt_int(r['em_dyn_hi'])}, "
            f"c_g_lo := {fmt_int(r['c_g_lo'])} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkRow1 (r : Row1) : Bool :=",
        "  ilt 0 r.q_ceil_hi && ilt r.q_ceil_hi r.pw_cap_hi && ilt 0 r.a2_cap_hi",
        "",
        "def checkRow2 (r : Row2) : Bool :=",
        "  ile r.fe_lo r.fe_hi && ilt 0 r.dfem_lo && ile r.dfem_lo r.dfem_hi",
        "",
        "def checkRow3 (r : Row3) : Bool :=",
        "  ilt 0 r.kap_lo && ilt 0 r.v_cov_hi && ilt 0 r.em_dyn_hi && ilt 0 r.c_g_lo",
        "",
        "def allCheck1 : Bool := table1.all checkRow1",
        "def allCheck2 : Bool := table2.all checkRow2",
        "def allCheck3 : Bool := table3.all checkRow3",
        "",
        "-- Strict monotonicity of 1D EM free-energy shift with e_f (rows 1 -> 2 -> 3):",
        "def emShiftMono : Bool :=",
        f"  ilt {fmt_int(t2[0]['dfem_hi'])} {fmt_int(t2[1]['dfem_lo'])} && "
        f"ilt {fmt_int(t2[1]['dfem_hi'])} {fmt_int(t2[2]['dfem_lo'])}",
        "",
        "-- Strict 4D gluon-photon decoupling as N grows at m_gamma=3/2 (rows 7 -> 8, N=6->8):",
        "def gluePhotDecouple : Bool :=",
        f"  ilt {fmt_int(t3[7]['v_cov_hi'])} {fmt_int(t3[6]['v_cov_hi'])} && "
        f"ilt {fmt_int(t3[6]['c_g_lo'])} {fmt_int(t3[7]['c_g_lo'])}",
        "",
        "theorem ym57_counts : (table1.length, table2.length, table3.length) = (8, 6, 8) := rfl",
        "theorem ym57_table1_ok : allCheck1 = true := rfl",
        "theorem ym57_table2_ok : allCheck2 = true := rfl",
        "theorem ym57_table3_ok : allCheck3 = true := rfl",
        "theorem ym57_em_shift_mono : emShiftMono = true := rfl",
        "theorem ym57_glue_phot_decouple : gluePhotDecouple = true := rfl",
        "",
        "end QcdQedMCerts",
        "",
        "#print axioms QcdQedMCerts.ym57_counts",
        "#print axioms QcdQedMCerts.ym57_table1_ok",
        "#print axioms QcdQedMCerts.ym57_table2_ok",
        "#print axioms QcdQedMCerts.ym57_table3_ok",
        "#print axioms QcdQedMCerts.ym57_em_shift_mono",
        "#print axioms QcdQedMCerts.ym57_glue_phot_decouple",
        "",
    ]
    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {LEAN_OUT}")


if __name__ == "__main__":
    main()
