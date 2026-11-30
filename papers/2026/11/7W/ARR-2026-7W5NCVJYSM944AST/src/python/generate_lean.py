"""Generate standalone zero-import, true zero-axiom Lean 4.36.0 benchmark
certificate kernel for YM-61 (ARR-2026-7W5NCVJYSM944AST).
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "certs_quark_kurtosis.json"
OUT_LEAN = ROOT / "lean" / "QuarkKurtosisCerts.lean"


def emit_conj(exprs: list[str], indent: str = "  ") -> str:
    return ("\n" + indent + "&& ").join(exprs)


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    t1 = data["table1_1d_su2_kurtosis"]
    t2 = data["table2_4d_pointwise_c2"]
    t3 = data["table3_4d_qcd_isovector_baryon"]
    scale = data["scale"]
    min_r42 = -(4 * scale) // 5  # -800_000_000_000
    max_r42 = 4 * scale          # 4_000_000_000_000

    # 1. Table 1: chi_2 > 0, -4/5 < R_42 < 4
    t1_checks = [
        f"(ilt 0 {r['chi2_lo_12']} && ilt ({min_r42}) ({r['r42_lo_12']})"
        f" && ile ({r['r42_lo_12']}) ({r['r42_hi_12']}) && ilt ({r['r42_hi_12']}) {max_r42})"
        for r in t1
    ]
    # Exact sign change across kurtosis crossing:
    # N_tau=2: m=1/10 (row 0) < 0, m=1/5 (row 1) < 0, m=1/4 (row 2) > 0, m=1/2 (row 3) > 0, m=1 (row 4) > 0
    # N_tau=4: m=1/10 (row 5) < 0, m=1/5 (row 6) > 0, m=1/2 (row 7) > 0
    t1_crossing = [
        f"(ilt ({t1[0]['r42_hi_12']}) 0 && ilt ({t1[1]['r42_hi_12']}) 0 && ilt 0 ({t1[2]['r42_lo_12']}))",
        f"(ilt ({t1[5]['r42_hi_12']}) 0 && ilt 0 ({t1[6]['r42_lo_12']}) && ilt 0 ({t1[7]['r42_lo_12']}))",
        f"(ilt ({t1[0]['r42_hi_12']}) ({t1[1]['r42_lo_12']}) && ilt ({t1[1]['r42_hi_12']}) ({t1[2]['r42_lo_12']}) && ilt ({t1[2]['r42_hi_12']}) ({t1[3]['r42_lo_12']}) && ilt ({t1[3]['r42_hi_12']}) ({t1[4]['r42_lo_12']}))",
    ]

    # 2. Table 2: exact 2:1 isovector vs single-flavor cap
    t2_checks = [
        f"(ilt 0 {r['c2_cap_hi_12']} && ilt {r['c2_cap_hi_12']} {r['chi2_i_cap_hi_12']})"
        for r in t2
    ]

    # 3. Table 3: 4D dynamical QCD kappa > 0, isovector-baryon deficit ceilings > 0, Herbst rate > 0
    t3_checks = [
        f"(ilt 0 {r['kappa_lo_12']} && ilt 0 {r['diff_ub_hi_12']}"
        f" && ilt 0 {r['diff_per_n_ub_hi_12']} && ilt 0 {r['c_num_lo_12']})"
        for r in t3
    ]
    # Large-N suppression of (chi_2^I - chi_2^B)/N at gamma=1/100, m=3 across N = 3, 4, 6, 8
    qcd_n = [r for r in t3 if r["gamma_num"] == 1 and r["gamma_den"] == 100 and r["m_num"] == 3]
    t3_large_n = [
        f"(ilt {qcd_n[i+1]['diff_per_n_ub_hi_12']} {qcd_n[i]['diff_per_n_ub_hi_12']}"
        f" && ilt {qcd_n[i+1]['diff_ub_hi_12']} {qcd_n[i]['diff_ub_hi_12']})"
        for i in range(len(qcd_n) - 1)
    ]

    lean_src = f"""-- Standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificate kernel
-- Paper: YM-61 (ARR-2026-7W5NCVJYSM944AST)
-- Topic: Quark-Number Susceptibility Cumulants, Kurtosis Crossing, and Isovector-Baryon Splitting
-- Scale: 10^12 outward-rounded integers from 140-digit mpmath.iv interval arithmetic.

namespace QuarkKurtosisCerts

def ile (a b : Int) : Bool := decide (a <= b)
def ilt (a b : Int) : Bool := decide (a < b)
def ieq (a b : Int) : Bool := ile a b && ile b a

def checkTable1KurtosisEnvelope : Bool :=
  {emit_conj(t1_checks)}

def checkTable1SignChange : Bool :=
  {emit_conj(t1_crossing)}

def checkTable2Pointwise : Bool :=
  {emit_conj(t2_checks)}

def checkTable3QcdBounds : Bool :=
  {emit_conj(t3_checks)}

def checkTable3LargeN : Bool :=
  {emit_conj(t3_large_n)}

def checkTotalRows : Bool :=
  ieq ({len(t1)} + {len(t2)} + {len(t3)}) 22

theorem table1_kurtosis_envelope_certified : checkTable1KurtosisEnvelope = true := rfl
theorem table1_kurtosis_sign_change_certified : checkTable1SignChange = true := rfl
theorem table2_pointwise_c2_certified : checkTable2Pointwise = true := rfl
theorem table3_4d_qcd_splitting_certified : checkTable3QcdBounds = true := rfl
theorem table3_4d_large_n_suppression_certified : checkTable3LargeN = true := rfl
theorem total_22_rows_certified : checkTotalRows = true := rfl

#print axioms table1_kurtosis_envelope_certified
#print axioms table1_kurtosis_sign_change_certified
#print axioms table2_pointwise_c2_certified
#print axioms table3_4d_qcd_splitting_certified
#print axioms table3_4d_large_n_suppression_certified
#print axioms total_22_rows_certified

end QuarkKurtosisCerts
"""
    OUT_LEAN.parent.mkdir(parents=True, exist_ok=True)
    OUT_LEAN.write_text(lean_src, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT_LEAN} ({len(lean_src.splitlines())} lines).")


if __name__ == "__main__":
    main()
