"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel
for YM-53 (BifundProductQcdCerts.lean) from certs_bifund_product.json.
"""
from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_bifund_product.json"
LEAN_OUT = BASE / "lean" / "BifundProductQcdCerts.lean"


def wrap_int(n: int) -> str:
    return f"({n})" if n < 0 else str(n)


def main() -> None:
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = d["table1_all_beta_bifund"]
    t2 = d["table2_1d_su2xsu2"]
    t3 = d["table3_be4d_product"]
    scale = d["scale"]

    lines = [
        "/-!",
        "  YM-53: Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Arithmetic Kernel",
        "  Bifundamental SU(N_c) x SU(N_w) Product-Group Lattice Gauge Theory:",
        "  All-Coupling Trace-Sum-Rule Free-Energy Sandwiches, Exact 1D SU(2)xSU(2)",
        "  Inter-Sector Polyakov Locking, and 4D Product-Manifold Bakry-Emery Bounds.",
        "  All 22 certified rows at scale 10^12 from 140-digit mpmath.iv.",
        "-/",
        "",
        "namespace BifundProductQcdCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        f"def S : Int := {scale}",
        "",
        "-- Table 1: All-coupling 4D SU(N_c) x SU(N_w) bifundamental bounds (8 rows)",
        "def checkTable1 : Bool :=",
    ]

    t1_exprs = []
    for r in t1:
        sl = wrap_int(r["sig_lo"])
        dl = wrap_int(r["df_lo"])
        dh = wrap_int(r["df_hi"])
        am = wrap_int(r["amax_lo"])
        t1_exprs.append(f"  ilt 0 {sl} && ilt {dl} {dh} && ilt 0 {am}")
    lines.append(" &&\n".join(t1_exprs))
    lines.append("")
    lines.append("theorem table1_bifund_certified : checkTable1 = true := rfl")
    lines.append("")

    lines.append("-- Table 2: Exact 1D SU(2) x SU(2) bifundamental Polyakov locking (6 rows)")
    lines.append("def checkTable2 : Bool :=")
    t2_exprs = []
    for r in t2:
        fl, fh = wrap_int(r["f1d_lo"]), wrap_int(r["f1d_hi"])
        cl, ch = wrap_int(r["cor_lo"]), wrap_int(r["cor_hi"])
        t2_exprs.append(f"  ile {fl} {fh} && ilt 0 {cl} && ile {cl} {ch} && ilt {ch} (2 * S / 5)")
    # Strict monotonic decay of <P_c P_w>_{1D}^{anti} with mass at N_tau=2 (rows 1 -> 2 -> 3)
    t2_exprs.append(f"  ilt {wrap_int(t2[1]['cor_hi'])} {wrap_int(t2[0]['cor_lo'])}")
    t2_exprs.append(f"  ilt {wrap_int(t2[2]['cor_hi'])} {wrap_int(t2[1]['cor_lo'])}")
    lines.append(" &&\n".join(t2_exprs))
    lines.append("")
    lines.append("theorem table2_1d_su2xsu2_certified : checkTable2 = true := rfl")
    lines.append("")

    lines.append("-- Table 3: 4D Dynamical Product-Manifold Bakry-Emery Decoupling (8 rows)")
    lines.append("def checkTable3 : Bool :=")
    t3_exprs = []
    for r in t3:
        kb = wrap_int(r["kbif_lo"])
        vc = wrap_int(r["v_cov_hi"])
        cp = wrap_int(r["c_pc_lo"])
        t3_exprs.append(f"  ilt 0 {kb} && ilt 0 {vc} && ilt 0 {cp}")
    # Tightening of inter-sector plaquette covariance from (3,2) -> (4,3) -> (6,4) at m=15, gamma=1/100 (rows 2 -> 7 -> 8)
    t3_exprs.append(f"  ilt {wrap_int(t3[6]['v_cov_hi'])} {wrap_int(t3[1]['v_cov_hi'])}")
    t3_exprs.append(f"  ilt {wrap_int(t3[7]['v_cov_hi'])} {wrap_int(t3[6]['v_cov_hi'])}")
    lines.append(" &&\n".join(t3_exprs))
    lines.append("")
    lines.append("theorem table3_be4d_product_certified : checkTable3 = true := rfl")
    lines.append("")
    lines.append("theorem all_22_rows_certified : checkTable1 && checkTable2 && checkTable3 = true := rfl")
    lines.append("")
    lines.append("end BifundProductQcdCerts")
    lines.append("")

    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_OUT} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
