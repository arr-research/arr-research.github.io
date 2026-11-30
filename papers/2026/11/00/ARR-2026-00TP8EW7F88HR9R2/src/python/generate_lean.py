"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel
for YM-52 (NondegFlavorQcdCerts.lean) from certs_nondeg_flavor.json.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_nondeg_flavor.json"
LEAN_OUT = BASE / "lean" / "NondegFlavorQcdCerts.lean"


def wrap_int(n: int) -> str:
    return f"({n})" if n < 0 else str(n)


def main() -> None:
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = d["table1_all_beta_nondeg"]
    t2 = d["table2_1d_su2_3f"]
    t3 = d["table3_be4d_3f"]
    scale = d["scale"]

    lines = [
        "/-!",
        "  YM-52: Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Arithmetic Kernel",
        "  Non-Degenerate (1+1+1)-Flavor SU(N) Lattice QCD: Geometric/RMS Determinant",
        "  Sandwich, Kaon/Pion Axial Ward Identities, Exact 1D SU(2) 3-Flavor",
        "  Partition Function, and 4D Bakry-Emery Isospin & Strangeness Controls.",
        "  All 22 certified rows at scale 10^12 from 140-digit mpmath.iv.",
        "-/",
        "",
        "namespace NondegFlavorQcdCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        f"def S : Int := {scale}",
        "",
        "-- Table 1: All-coupling 4D non-degenerate flavor sandwiches (8 rows)",
        "def checkTable1 : Bool :=",
    ]

    t1_exprs = []
    for r in t1:
        cl, ch = wrap_int(r["chi_lo"]), wrap_int(r["chi_hi"])
        ll, lh = wrap_int(r["lr_lo"]), wrap_int(r["lr_hi"])
        t1_exprs.append(f"  ilt 0 {cl} && ilt {cl} {ch} && ilt 0 {ll} && ilt {ll} {lh}")
    lines.append(" &&\n".join(t1_exprs))
    lines.append("")
    lines.append("theorem table1_nondeg_certified : checkTable1 = true := rfl")
    lines.append("")

    lines.append("-- Table 2: Exact 1D (1+1+1)-flavor SU(2) free-energy sandwich (6 rows)")
    lines.append("def checkTable2 : Bool :=")
    t2_exprs = []
    for r in t2:
        gl, gh = wrap_int(r["f_geo_lo"]), wrap_int(r["f_geo_hi"])
        nl, nh = wrap_int(r["f_nd_lo"]), wrap_int(r["f_nd_hi"])
        rl, rh = wrap_int(r["f_rms_lo"]), wrap_int(r["f_rms_hi"])
        t2_exprs.append(
            f"  ile {gl} {gh} && ilt {gh} {nl} && ile {nl} {nh} && ilt {nh} {rl} && ile {rl} {rh}"
        )
    lines.append(" &&\n".join(t2_exprs))
    lines.append("")
    lines.append("theorem table2_1d_3f_certified : checkTable2 = true := rfl")
    lines.append("")

    lines.append("-- Table 3: 4D Dynamical (1+1+1)-Flavor Bakry-Emery Controls (8 rows)")
    lines.append("def checkTable3 : Bool :=")
    t3_exprs = []
    for r in t3:
        kp = wrap_int(r["kappa_qcd_lo"])
        vi = wrap_int(r["v_var_iso_hi"])
        vc = wrap_int(r["v_cov_us_hi"])
        ci = wrap_int(r["c_iso_lo"])
        t3_exprs.append(f"  ilt 0 {kp} && ilt 0 {vi} && ilt 0 {vc} && ilt 0 {ci}")
    # Tightening with smaller isospin splitting m_d = 6 -> 11/2 (row 1 -> row 2)
    t3_exprs.append(f"  ilt {wrap_int(t3[1]['v_var_iso_hi'])} {wrap_int(t3[0]['v_var_iso_hi'])}")
    # Large-N O(N^-2) tightening for (4,5,8) across N = 4 -> 6 -> 8 (rows 4 -> 7 -> 8)
    t3_exprs.append(f"  ilt {wrap_int(t3[6]['v_cov_us_hi'])} {wrap_int(t3[3]['v_cov_us_hi'])}")
    t3_exprs.append(f"  ilt {wrap_int(t3[7]['v_cov_us_hi'])} {wrap_int(t3[6]['v_cov_us_hi'])}")
    lines.append(" &&\n".join(t3_exprs))
    lines.append("")
    lines.append("theorem table3_be4d_3f_certified : checkTable3 = true := rfl")
    lines.append("")
    lines.append("theorem all_22_rows_certified : checkTable1 && checkTable2 && checkTable3 = true := rfl")
    lines.append("")
    lines.append("end NondegFlavorQcdCerts")
    lines.append("")

    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_OUT} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
