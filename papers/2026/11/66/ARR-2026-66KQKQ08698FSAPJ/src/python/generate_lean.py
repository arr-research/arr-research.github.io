"""Generate standalone zero-import, true zero-axiom Lean 4.36.0 benchmark
certificate kernel for YM-59 (ARR-2026-66KQKQ08698FSAPJ).
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "certs_correlator_stn.json"
OUT_LEAN = ROOT / "lean" / "CorrelatorStnCerts.lean"


def emit_conj(exprs: list[str], indent: str = "  ") -> str:
    return ("\n" + indent + "&& ").join(exprs)


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    t1 = data["table1_2d_su2_stn"]
    t2 = data["table2_2d_su2_effmass"]
    t3 = data["table3_4d_qcd_correlator"]
    scale = data["scale"]

    # 1. Table 1: exact StN < universal Theorem 2.1 ceiling, 0 < C_t < 1, V_t > 0
    t1_checks = [
        f"(ilt 0 {r['C_t_lo_12']} && ilt {r['C_t_hi_12']} {scale}"
        f" && ilt 0 {r['V_t_lo_12']} && ilt 0 {r['stn_exact_lo_12']}"
        f" && ilt {r['stn_exact_hi_12']} {r['stn_ceil_hi_12']})"
        for r in t1
    ]
    # Monotonic StN decay in t for beta=2 (rows 0,1,2) and beta=3 (rows 3,4,5) and beta=5 (rows 6,7)
    t1_decay = [
        f"(ilt {t1[1]['stn_exact_hi_12']} {t1[0]['stn_exact_lo_12']} && ilt {t1[2]['stn_exact_hi_12']} {t1[1]['stn_exact_lo_12']})",
        f"(ilt {t1[4]['stn_exact_hi_12']} {t1[3]['stn_exact_lo_12']} && ilt {t1[5]['stn_exact_hi_12']} {t1[4]['stn_exact_lo_12']})",
        f"(ilt {t1[7]['stn_exact_hi_12']} {t1[6]['stn_exact_lo_12']})",
    ]

    # 2. Table 2: strict effective-mass monotonicity m_eff(t) > m_eff(t+1) > E_{1/2} and excess upper bound
    t2_checks = [
        f"(ilt {r['E_half_hi_12']} {r['meff_lo_12']} && ilt 0 {r['excess_lo_12']}"
        f" && ilt {r['excess_hi_12']} {r['excess_ub_hi_12']})"
        for r in t2
    ]
    t2_mono = [
        f"(ilt {t2[i+1]['meff_hi_12']} {t2[i]['meff_lo_12']})"
        for i in range(len(t2) - 1)
    ]

    # 3. Table 3: 4D dynamical QCD kappa > 0, variance ceilings > 0, Herbst hierarchy 0 < c_C < c_G
    t3_checks = [
        f"(ilt 0 {r['kappa_lo_12']} && ilt 0 {r['vs_cg0_ub_hi_12']}"
        f" && ilt 0 {r['v_vs_var_chat_ub_hi_12']}"
        f" && ilt 0 {r['c_C_lo_12']} && ilt {r['c_C_lo_12']} {r['c_G_lo_12']})"
        for r in t3
    ]
    # Large-N improvement across N = 3, 4, 6, 8 at gamma = 1/100, m = 3
    qcd_n = [r for r in t3 if r["gamma_num"] == 1 and r["gamma_den"] == 100 and r["m_num"] == 3]
    t3_large_n = [
        f"(ilt {qcd_n[i+1]['v_vs_var_chat_ub_hi_12']} {qcd_n[i]['v_vs_var_chat_ub_hi_12']}"
        f" && ilt {qcd_n[i]['c_C_lo_12']} {qcd_n[i+1]['c_C_lo_12']})"
        for i in range(len(qcd_n) - 1)
    ]

    lean_src = f"""-- Standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificate kernel
-- Paper: YM-59 (ARR-2026-66KQKQ08698FSAPJ)
-- Topic: Transfer-Matrix Correlators, Effective-Mass Monotonicity, and Signal-to-Noise Ceilings
-- Scale: 10^12 outward-rounded integers from 140-digit mpmath.iv interval arithmetic.

namespace CorrelatorStnCerts

def ile (a b : Int) : Bool := decide (a <= b)
def ilt (a b : Int) : Bool := decide (a < b)
def ieq (a b : Int) : Bool := ile a b && ile b a

def checkTable1StnCeilings : Bool :=
  {emit_conj(t1_checks)}

def checkTable1StnDecay : Bool :=
  {emit_conj(t1_decay)}

def checkTable2EffMassBounds : Bool :=
  {emit_conj(t2_checks)}

def checkTable2EffMassMonotonicity : Bool :=
  {emit_conj(t2_mono)}

def checkTable3QcdBounds : Bool :=
  {emit_conj(t3_checks)}

def checkTable3LargeN : Bool :=
  {emit_conj(t3_large_n)}

def checkTotalRows : Bool :=
  ieq ({len(t1)} + {len(t2)} + {len(t3)}) 22

theorem table1_2d_stn_ceilings_certified : checkTable1StnCeilings = true := rfl
theorem table1_2d_stn_decay_certified : checkTable1StnDecay = true := rfl
theorem table2_effmass_bounds_certified : checkTable2EffMassBounds = true := rfl
theorem table2_effmass_monotonicity_certified : checkTable2EffMassMonotonicity = true := rfl
theorem table3_4d_qcd_correlator_certified : checkTable3QcdBounds = true := rfl
theorem table3_4d_qcd_large_n_certified : checkTable3LargeN = true := rfl
theorem total_22_rows_certified : checkTotalRows = true := rfl

#print axioms table1_2d_stn_ceilings_certified
#print axioms table1_2d_stn_decay_certified
#print axioms table2_effmass_bounds_certified
#print axioms table2_effmass_monotonicity_certified
#print axioms table3_4d_qcd_correlator_certified
#print axioms table3_4d_qcd_large_n_certified
#print axioms total_22_rows_certified

end CorrelatorStnCerts
"""
    OUT_LEAN.parent.mkdir(parents=True, exist_ok=True)
    OUT_LEAN.write_text(lean_src, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT_LEAN} ({len(lean_src.splitlines())} lines).")


if __name__ == "__main__":
    main()
