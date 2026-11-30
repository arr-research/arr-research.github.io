"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel
for YM-50 (LuscherWeiszMultilevelCerts.lean) from certs_luscher_weisz.json.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_luscher_weisz.json"
LEAN_OUT = BASE / "lean" / "LuscherWeiszMultilevelCerts.lean"


def wrap_int(n: int) -> str:
    return f"({n})" if n < 0 else str(n)


def main() -> None:
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = d["table1_all_beta_contraction"]
    t2 = d["table2_2d_su2_multilevel"]
    t3 = d["table3_be4d_slab_decoupling"]
    scale = d["scale"]

    lines = [
        "/-!",
        "  YM-50: Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Arithmetic Kernel",
        "  Luscher-Weisz Multi-Level Factorization: All-Coupling Exponential Error",
        "  Reduction, Exact 2D SU(2) Rank-2 Transfer-Matrix Variance Ratios, and",
        "  4D Bakry-Emery Slab-Decoupling Curvature Gain.",
        "  All 22 certified rows at scale 10^12 from 140-digit mpmath.iv.",
        "-/",
        "",
        "namespace LuscherWeiszMultilevelCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        f"def S : Int := {scale}",
        "",
        "-- Table 1: All-coupling Luscher-Weisz Contraction & Variance Ceilings (8 rows)",
        "def checkTable1 : Bool :=",
    ]

    t1_exprs = []
    for r in t1:
        q1 = wrap_int(r["q1_hi"])
        qs = wrap_int(r["q_slab_hi"])
        vc = wrap_int(r["var_ceil_hi"])
        t1_exprs.append(f"  ilt 0 {q1} && ilt {q1} S && ilt 0 {qs} && ilt {qs} {q1} && ile 0 {vc} && ilt {vc} {qs}")
    lines.append(" &&\n".join(t1_exprs))
    lines.append("")
    lines.append("theorem table1_contraction_certified : checkTable1 = true := rfl")
    lines.append("")

    lines.append("-- Table 2: Exact 2D SU(2) Rank-2 Multi-Level Variance & SD Gain (6 rows)")
    lines.append("def checkTable2 : Bool :=")
    t2_exprs = []
    for r in t2:
        lpl, lph = wrap_int(r["lam_p_lo"]), wrap_int(r["lam_p_hi"])
        vl, vh = wrap_int(r["var_lw_lo"]), wrap_int(r["var_lw_hi"])
        gl, gh = wrap_int(r["sd_gain_lo"]), wrap_int(r["sd_gain_hi"])
        t2_exprs.append(
            f"  ilt 0 {lpl} && ile {lpl} {lph} && ilt {lph} S && "
            f"ile 0 {vl} && ile {vl} {vh} && "
            f"ilt S {gl} && ile {gl} {gh}"
        )
    # Monotone exponential SD gain increase across beta=2 rows (0 -> 1 -> 2)
    t2_exprs.append(f"  ilt {wrap_int(t2[0]['sd_gain_hi'])} {wrap_int(t2[1]['sd_gain_lo'])}")
    t2_exprs.append(f"  ilt {wrap_int(t2[1]['sd_gain_hi'])} {wrap_int(t2[2]['sd_gain_lo'])}")
    lines.append(" &&\n".join(t2_exprs))
    lines.append("")
    lines.append("theorem table2_2d_su2_certified : checkTable2 = true := rfl")
    lines.append("")

    lines.append("-- Table 3: 4D SU(N) Bakry-Emery Slab-Decoupling Curvature Gain (8 rows)")
    lines.append("def checkTable3 : Bool :=")
    t3_exprs = []
    for r in t3:
        kf = wrap_int(r["kappa_full_lo"])
        ks = wrap_int(r["kappa_slab_lo"])
        cs = wrap_int(r["c_slab_lo"])
        t3_exprs.append(f"  ilt {kf} {ks} && ilt 0 {ks} && ilt 0 {cs}")
    # Verify rows 4, 5, 6, 8 strictly beat negative full-torus curvature!
    for idx in (3, 4, 5, 7):
        t3_exprs.append(f"  ilt {wrap_int(t3[idx]['kappa_full_lo'])} 0 && ilt 0 {wrap_int(t3[idx]['kappa_slab_lo'])}")
    lines.append(" &&\n".join(t3_exprs))
    lines.append("")
    lines.append("theorem table3_be4d_slab_certified : checkTable3 = true := rfl")
    lines.append("")
    lines.append("theorem all_22_rows_certified : checkTable1 && checkTable2 && checkTable3 = true := rfl")
    lines.append("")
    lines.append("end LuscherWeiszMultilevelCerts")
    lines.append("")

    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_OUT} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
