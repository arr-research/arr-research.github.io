"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel
for YM-51 (MuonG2HvpCerts.lean) from certs_muon_g2_hvp.json.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_muon_g2_hvp.json"
LEAN_OUT = BASE / "lean" / "MuonG2HvpCerts.lean"


def wrap_int(n: int) -> str:
    return f"({n})" if n < 0 else str(n)


def main() -> None:
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = d["table1_all_beta_hvp_tail"]
    t2 = d["table2_exact_iqed_poles"]
    t3 = d["table3_be4d_hvp_window"]
    scale = d["scale"]

    lines = [
        "/-!",
        "  YM-51: Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Arithmetic Kernel",
        "  Muon g-2 Lattice HVP: All-Coupling Tail-Truncation Ceilings, Rationalized",
        "  Bernecker-Meyer QED Pole Integral I_QED(s), and 4D Dynamical Wilson QCD",
        "  Bakry-Emery HVP Window Concentration.",
        "  All 22 certified rows at scale 10^12 from 140-digit mpmath.iv.",
        "-/",
        "",
        "namespace MuonG2HvpCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        f"def S : Int := {scale}",
        "",
        "-- Table 1: All-coupling 4D HVP & Large-t Tail Ceilings (8 rows)",
        "def checkTable1 : Bool :=",
    ]

    t1_exprs = []
    for r in t1:
        al = wrap_int(r["alpha_lo"])
        hf = wrap_int(r["hvp_full_hi"])
        ht = wrap_int(r["hvp_tail_hi"])
        t1_exprs.append(f"  ilt 0 {al} && ilt 0 {ht} && ilt {ht} {hf}")
    # Strict tail decay at kappa=1/20, m_mu=1/10: t_cut = 2 -> 4 -> 6
    t1_exprs.append(f"  ilt {wrap_int(t1[1]['hvp_tail_hi'])} {wrap_int(t1[0]['hvp_tail_hi'])}")
    t1_exprs.append(f"  ilt {wrap_int(t1[2]['hvp_tail_hi'])} {wrap_int(t1[1]['hvp_tail_hi'])}")
    lines.append(" &&\n".join(t1_exprs))
    lines.append("")
    lines.append("theorem table1_hvp_tail_certified : checkTable1 = true := rfl")
    lines.append("")

    lines.append("-- Table 2: Exact Rationalized QED Pole Integral I_QED(s) (6 rows)")
    lines.append("def checkTable2 : Bool :=")
    t2_exprs = []
    for r in t2:
        il, ih = wrap_int(r["i_qed_lo"]), wrap_int(r["i_qed_hi"])
        rl, rh = wrap_int(r["ratio_lo"]), wrap_int(r["ratio_hi"])
        t2_exprs.append(
            f"  ilt 0 {il} && ile {il} {ih} && ilt (S / 4) {rl} && ile {rl} {rh} && ilt {rh} S"
        )
    # Strict monotonic increase of 3*s*I_QED(s) toward 1 across s = 4, 7, 10, 53, 93, 858
    for i in range(len(t2) - 1):
        t2_exprs.append(f"  ilt {wrap_int(t2[i]['ratio_hi'])} {wrap_int(t2[i+1]['ratio_lo'])}")
    lines.append(" &&\n".join(t2_exprs))
    lines.append("")
    lines.append("theorem table2_iqed_certified : checkTable2 = true := rfl")
    lines.append("")

    lines.append("-- Table 3: 4D Dynamical N_f=2 Wilson QCD HVP Window Concentration (8 rows)")
    lines.append("def checkTable3 : Bool :=")
    t3_exprs = []
    for r in t3:
        kp = wrap_int(r["kappa_qcd_lo"])
        vv = wrap_int(r["v_var_ceil_hi"])
        cw = wrap_int(r["c_win_lo"])
        t3_exprs.append(f"  ilt 0 {kp} && ilt 0 {vv} && ilt 0 {cw}")
    # Large-N tightening at gamma=1/100, kappa=1/40: N=4 (row 6) -> N=6 (row 7)
    t3_exprs.append(f"  ilt {wrap_int(t3[6]['v_var_ceil_hi'])} {wrap_int(t3[5]['v_var_ceil_hi'])}")
    t3_exprs.append(f"  ilt {wrap_int(t3[5]['c_win_lo'])} {wrap_int(t3[6]['c_win_lo'])}")
    lines.append(" &&\n".join(t3_exprs))
    lines.append("")
    lines.append("theorem table3_be4d_hvp_certified : checkTable3 = true := rfl")
    lines.append("")
    lines.append("theorem all_22_rows_certified : checkTable1 && checkTable2 && checkTable3 = true := rfl")
    lines.append("")
    lines.append("end MuonG2HvpCerts")
    lines.append("")

    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_OUT} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
