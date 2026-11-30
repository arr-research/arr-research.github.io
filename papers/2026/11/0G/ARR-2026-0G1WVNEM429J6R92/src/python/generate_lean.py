"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel
for YM-49 (WittenVenezianoCerts.lean) from certs_witten_veneziano.json.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_witten_veneziano.json"
LEAN_OUT = BASE / "lean" / "WittenVenezianoCerts.lean"


def wrap_int(n: int) -> str:
    return f"({n})" if n < 0 else str(n)


def main() -> None:
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = d["table1_bpst_all_beta"]
    t2 = d["table2_2d_u1_exact"]
    t3 = d["table3_be4d_witten_veneziano"]
    scale = d["scale"]

    lines = [
        "/-!",
        "  YM-49: Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Arithmetic Kernel",
        "  Witten-Veneziano Topological Susceptibility, Lattice BPST Action Bound,",
        "  2D U(1) Charge Renormalization, and 4D Bakry-Emery Large-N Concentration.",
        "  All 22 certified rows at scale 10^12 from 140-digit mpmath.iv.",
        "-/",
        "",
        "namespace WittenVenezianoCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        f"def S : Int := {scale}",
        "",
        "-- Table 1: All-coupling 4D Lattice BPST & Clover Ceilings (8 rows)",
        "def checkTable1 : Bool :=",
    ]

    t1_exprs = []
    for r in t1:
        qm = wrap_int(r["q_max_hi"])
        sb = wrap_int(r["s_bpst_lo"])
        ql = wrap_int(r["q_l1_ceil_hi"])
        t1_exprs.append(f"  ilt 0 {qm} && ilt 0 {sb} && ilt 0 {ql} && ilt {ql} {qm}")
    # Check BPST growth from N=3 beta=5.7 (row 3) to beta=6.2 (row 5)
    t1_exprs.append(f"  ilt {wrap_int(t1[2]['s_bpst_lo'])} {wrap_int(t1[3]['s_bpst_lo'])}")
    t1_exprs.append(f"  ilt {wrap_int(t1[3]['s_bpst_lo'])} {wrap_int(t1[4]['s_bpst_lo'])}")
    lines.append(" &&\n".join(t1_exprs))
    lines.append("")
    lines.append("theorem table1_bpst_certified : checkTable1 = true := rfl")
    lines.append("")

    lines.append("-- Table 2: Exact 2D U(1) Topological Susceptibility & Z_Q (6 rows)")
    lines.append("def checkTable2 : Bool :=")
    t2_exprs = []
    for r in t2:
        glo, ghi = wrap_int(r["chi_geo_lo"]), wrap_int(r["chi_geo_hi"])
        slo, shi = wrap_int(r["chi_sin_lo"]), wrap_int(r["chi_sin_hi"])
        zlo, zhi = wrap_int(r["z_q_lo"]), wrap_int(r["z_q_hi"])
        tlo, thi = wrap_int(r["chi_sin_tor_lo"]), wrap_int(r["chi_sin_tor_hi"])
        t2_exprs.append(
            f"  ilt 0 {slo} && ile {slo} {shi} && ilt {shi} {glo} && ile {glo} {ghi} && "
            f"ilt 0 {zlo} && ile {zlo} {zhi} && ilt {zhi} S && "
            f"ilt 0 {tlo} && ile {tlo} {thi}"
        )
    # Monotone Z_Q increase with beta (rows 1 -> 2 -> 3 -> 5 -> 6)
    t2_exprs.append(f"  ilt {wrap_int(t2[0]['z_q_hi'])} {wrap_int(t2[1]['z_q_lo'])}")
    t2_exprs.append(f"  ilt {wrap_int(t2[1]['z_q_hi'])} {wrap_int(t2[2]['z_q_lo'])}")
    t2_exprs.append(f"  ilt {wrap_int(t2[2]['z_q_hi'])} {wrap_int(t2[4]['z_q_lo'])}")
    t2_exprs.append(f"  ilt {wrap_int(t2[4]['z_q_hi'])} {wrap_int(t2[5]['z_q_lo'])}")
    lines.append(" &&\n".join(t2_exprs))
    lines.append("")
    lines.append("theorem table2_2d_u1_certified : checkTable2 = true := rfl")
    lines.append("")

    lines.append("-- Table 3: 4D Dynamical Bakry-Emery Witten-Veneziano Large-N Bounds (8 rows)")
    lines.append("def checkTable3 : Bool :=")
    t3_exprs = []
    for r in t3:
        kp = wrap_int(r["kappa_qcd_lo"])
        ct = wrap_int(r["chi_top_ceil_hi"])
        cq = wrap_int(r["c_q_lo"])
        t3_exprs.append(f"  ilt 0 {kp} && ilt 0 {ct} && ilt 0 {cq}")
    # Quenched N-invariance of chi_top ceiling & c_Q across N=2,3,4,6 (rows 1..4)
    for i in range(3):
        t3_exprs.append(f"  ieq {wrap_int(t3[i]['chi_top_ceil_hi'])} {wrap_int(t3[i+1]['chi_top_ceil_hi'])}")
        t3_exprs.append(f"  ieq {wrap_int(t3[i]['c_q_lo'])} {wrap_int(t3[i+1]['c_q_lo'])}")
    # Dynamical N_f=2, m=4 large-N quenched-dominance tightening: N=6 -> N=12 (row 7 -> row 8)
    t3_exprs.append(f"  ilt {wrap_int(t3[7]['chi_top_ceil_hi'])} {wrap_int(t3[6]['chi_top_ceil_hi'])}")
    t3_exprs.append(f"  ilt {wrap_int(t3[6]['c_q_lo'])} {wrap_int(t3[7]['c_q_lo'])}")
    lines.append(" &&\n".join(t3_exprs))
    lines.append("")
    lines.append("theorem table3_be4d_certified : checkTable3 = true := rfl")
    lines.append("")
    lines.append("theorem all_22_rows_certified : checkTable1 && checkTable2 && checkTable3 = true := rfl")
    lines.append("")
    lines.append("end WittenVenezianoCerts")
    lines.append("")

    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_OUT} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
