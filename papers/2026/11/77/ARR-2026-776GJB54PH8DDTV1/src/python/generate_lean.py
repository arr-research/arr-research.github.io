"""Generate standalone zero-import, true zero-axiom Lean 4.36.0 benchmark
certificate kernel for YM-60 (ARR-2026-776GJB54PH8DDTV1).
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "certs_u1a_axial.json"
OUT_LEAN = ROOT / "lean" / "U1aAxialCerts.lean"


def emit_conj(exprs: list[str], indent: str = "  ") -> str:
    return ("\n" + indent + "&& ").join(exprs)


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    t1 = data["table1_1d_su2_u1a"]
    t2 = data["table2_4d_gap_envelope"]
    t3 = data["table3_4d_qcd_u1a_be"]

    # 1. Table 1: universal chiral-to-U(1)_A bound 2*Sigma^2 < Delta < Delta_inf
    t1_checks = [
        f"(ilt 0 {r['two_sig_sq_lo_12']} && ilt {r['two_sig_sq_lo_12']} {r['delta_lo_12']}"
        f" && ile {r['delta_lo_12']} {r['delta_hi_12']} && ilt {r['delta_hi_12']} {r['delta_inf_lo_12']})"
        for r in t1
    ]
    # Monotone growth with N_tau at m=1/4 (rows 0, 4, 6) and m=1/2 (rows 1, 5, 7)
    t1_ntau = [
        f"(ilt {t1[0]['delta_hi_12']} {t1[4]['delta_lo_12']} && ilt {t1[4]['delta_hi_12']} {t1[6]['delta_lo_12']})",
        f"(ilt {t1[1]['delta_hi_12']} {t1[5]['delta_lo_12']} && ilt {t1[5]['delta_hi_12']} {t1[7]['delta_lo_12']})",
    ]

    # 2. Table 2: strict 4D spectral-gap ordering 0 < lb_4d < gap_ub < ub_all
    t2_checks = [
        f"(ilt 0 {r['lb_4d_lo_12']} && ilt {r['lb_4d_lo_12']} {r['gap_ub_hi_12']} && ilt {r['gap_ub_hi_12']} {r['ub_all_hi_12']})"
        for r in t2
    ]

    # 3. Table 3: 4D dynamical QCD Bakry-Emery U(1)_A bounds > 0
    t3_checks = [
        f"(ilt 0 {r['kappa_lo_12']} && ilt 0 {r['var_ub_hi_12']} && ilt 0 {r['cov_ub_hi_12']} && ilt 0 {r['c_A_lo_12']})"
        for r in t3
    ]
    # Large-N tightening at gamma=1/100, m=3 across N = 3, 4, 6, 8
    qcd_n = [r for r in t3 if r["gamma_num"] == 1 and r["gamma_den"] == 100 and r["m_num"] == 3]
    t3_large_n = [
        f"(ilt {qcd_n[i+1]['var_ub_hi_12']} {qcd_n[i]['var_ub_hi_12']}"
        f" && ilt {qcd_n[i+1]['cov_ub_hi_12']} {qcd_n[i]['cov_ub_hi_12']}"
        f" && ilt {qcd_n[i]['c_A_lo_12']} {qcd_n[i+1]['c_A_lo_12']})"
        for i in range(len(qcd_n) - 1)
    ]

    lean_src = f"""-- Standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificate kernel
-- Paper: YM-60 (ARR-2026-776GJB54PH8DDTV1)
-- Topic: Axial U(1)_A Symmetry Breaking and Restoration in SU(N) Lattice QCD
-- Scale: 10^12 outward-rounded integers from 140-digit mpmath.iv interval arithmetic.

namespace U1aAxialCerts

def ile (a b : Int) : Bool := decide (a <= b)
def ilt (a b : Int) : Bool := decide (a < b)
def ieq (a b : Int) : Bool := ile a b && ile b a

def checkTable1U1aBounds : Bool :=
  {emit_conj(t1_checks)}

def checkTable1NtauMonotone : Bool :=
  {emit_conj(t1_ntau)}

def checkTable2GapEnvelope : Bool :=
  {emit_conj(t2_checks)}

def checkTable3QcdBounds : Bool :=
  {emit_conj(t3_checks)}

def checkTable3LargeN : Bool :=
  {emit_conj(t3_large_n)}

def checkTotalRows : Bool :=
  ieq ({len(t1)} + {len(t2)} + {len(t3)}) 22

theorem table1_1d_su2_u1a_certified : checkTable1U1aBounds = true := rfl
theorem table1_1d_ntau_monotone_certified : checkTable1NtauMonotone = true := rfl
theorem table2_4d_gap_envelope_certified : checkTable2GapEnvelope = true := rfl
theorem table3_4d_qcd_u1a_certified : checkTable3QcdBounds = true := rfl
theorem table3_4d_qcd_large_n_certified : checkTable3LargeN = true := rfl
theorem total_22_rows_certified : checkTotalRows = true := rfl

#print axioms table1_1d_su2_u1a_certified
#print axioms table1_1d_ntau_monotone_certified
#print axioms table2_4d_gap_envelope_certified
#print axioms table3_4d_qcd_u1a_certified
#print axioms table3_4d_qcd_large_n_certified
#print axioms total_22_rows_certified

end U1aAxialCerts
"""
    OUT_LEAN.parent.mkdir(parents=True, exist_ok=True)
    OUT_LEAN.write_text(lean_src, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT_LEAN} ({len(lean_src.splitlines())} lines).")


if __name__ == "__main__":
    main()
