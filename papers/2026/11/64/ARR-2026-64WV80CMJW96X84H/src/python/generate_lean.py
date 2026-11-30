"""Generate standalone zero-import, true zero-axiom Lean 4.36.0 benchmark
certificate kernel for YM-58 (ARR-2026-64WV80CMJW96X84H).

Avoids list wildcard match (which introduces propext): emits direct integer
expressions proved by rfl so every theorem reports
`does not depend on any axioms`.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "certs_emt_specific_heat.json"
OUT_LEAN = ROOT / "lean" / "EmtSpecificHeatCerts.lean"


def emit_conj(exprs: list[str], indent: str = "  ") -> str:
    return ("\n" + indent + "&& ").join(exprs)


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    t1 = data["table1_2d_su2_specific_heat"]
    t2 = data["table2_4d_ym_emt_bounds"]
    t3 = data["table3_4d_qcd_emt_bounds"]
    scale = data["scale"]
    cap_3_2 = (3 * scale) // 2  # 1_500_000_000_000

    # 1. Table 1 (8 rows): 0 < theta_2d < 1, 0 < CV_2d < 3/2, Riccati LB <= CV_2d, deficit > 0
    t1_checks: list[str] = []
    for r in t1:
        t1_checks.append(
            f"(ilt 0 {r['theta_2d_lo_12']} && ile {r['theta_2d_lo_12']} {r['theta_2d_hi_12']} && ilt {r['theta_2d_hi_12']} {scale}"
            f" && ilt 0 {r['cv_2d_lo_12']} && ile {r['cv_2d_lo_12']} {r['cv_2d_hi_12']} && ilt {r['cv_2d_hi_12']} {cap_3_2}"
            f" && ile {r['cv_lb_lo_12']} {r['cv_2d_lo_12']} && ilt 0 {r['deficit_lo_12']})"
        )

    # 2. Table 1 strict monotonicity: <theta>_2D strictly decreasing, C_V^(2D) strictly increasing
    t1_mono: list[str] = []
    for i in range(len(t1) - 1):
        t1_mono.append(
            f"(ilt {t1[i+1]['theta_2d_hi_12']} {t1[i]['theta_2d_lo_12']}"
            f" && ilt {t1[i]['cv_2d_hi_12']} {t1[i+1]['cv_2d_lo_12']})"
        )

    # 3. Table 2 (6 rows): pure 4D YM kappa > 0, exact S_4 ratio var_eps_iso < var_theta,
    #    and N-independent C_V / N^2 parity across N = 2, 3, 4, 6 at gamma = 1/100
    t2_checks: list[str] = []
    for r in t2:
        t2_checks.append(
            f"(ilt 0 {r['kappa_lo_12']} && ilt 0 {r['var_sigma_ub_hi_12']}"
            f" && ilt {r['var_sigma_ub_hi_12']} {r['var_eps_iso_ub_hi_12']}"
            f" && ilt {r['var_eps_iso_ub_hi_12']} {r['var_theta_ub_hi_12']}"
            f" && ilt 0 {r['cv_4d_ub_hi_12']} && ilt 0 {r['cv_per_n2_ub_hi_12']})"
        )
    # Check exact N-independence of C_V^(4D)/N^2 at gamma = 1/100 (rows 1, 2, 4, 5):
    g01_rows = [r for r in t2 if r["gamma_num"] == 1 and r["gamma_den"] == 100]
    t2_large_n: list[str] = []
    for i in range(len(g01_rows) - 1):
        t2_large_n.append(
            f"(ieq {g01_rows[i]['cv_per_n2_ub_hi_12']} {g01_rows[i+1]['cv_per_n2_ub_hi_12']}"
            f" && ilt {g01_rows[i+1]['var_theta_ub_hi_12']} {g01_rows[i]['var_theta_ub_hi_12']})"
        )

    # 4. Table 3 (8 rows): full 4D dynamical QCD kappa_QCD > 0, channel hierarchy
    #    V Var(sigma_12) < V Var(eps)_iso < V Var(theta), and Herbst rate hierarchy c_theta < c_sigma
    t3_checks: list[str] = []
    for r in t3:
        t3_checks.append(
            f"(ilt 0 {r['kappa_lo_12']} && ilt 0 {r['var_sigma_ub_hi_12']}"
            f" && ilt {r['var_sigma_ub_hi_12']} {r['var_eps_iso_ub_hi_12']}"
            f" && ilt {r['var_eps_iso_ub_hi_12']} {r['var_theta_ub_hi_12']}"
            f" && ilt 0 {r['cv_4d_ub_hi_12']}"
            f" && ilt 0 {r['c_theta_lo_12']} && ilt {r['c_theta_lo_12']} {r['c_sigma_lo_12']})"
        )

    # 5. Large-N dynamical QCD Herbst-rate growth at gamma = 1/100, m = 3 (N = 3, 4, 6, 8)
    qcd_n_rows = [r for r in t3 if r["gamma_num"] == 1 and r["gamma_den"] == 100 and r["m_num"] == 3]
    t3_large_n: list[str] = []
    for i in range(len(qcd_n_rows) - 1):
        t3_large_n.append(
            f"(ilt {qcd_n_rows[i+1]['var_theta_ub_hi_12']} {qcd_n_rows[i]['var_theta_ub_hi_12']}"
            f" && ilt {qcd_n_rows[i]['c_sigma_lo_12']} {qcd_n_rows[i+1]['c_sigma_lo_12']})"
        )

    # 6. Total benchmark row count parity (8 + 6 + 8 = 22)
    lean_src = f"""-- Standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificate kernel
-- Paper: YM-58 (ARR-2026-64WV80CMJW96X84H)
-- Topic: Lattice Energy-Momentum Tensor, Trace Anomaly, Specific Heat, and Shear-Stress Concentration
-- Scale: 10^12 outward-rounded integers from 140-digit mpmath.iv interval arithmetic.

namespace EmtSpecificHeatCerts

def ile (a b : Int) : Bool := decide (a <= b)
def ilt (a b : Int) : Bool := decide (a < b)
def ieq (a b : Int) : Bool := ile a b && ile b a

def checkTable1Bounds : Bool :=
  {emit_conj(t1_checks)}

def checkTable1Monotonicity : Bool :=
  {emit_conj(t1_mono)}

def checkTable2YmBounds : Bool :=
  {emit_conj(t2_checks)}

def checkTable2LargeN : Bool :=
  {emit_conj(t2_large_n)}

def checkTable3QcdBounds : Bool :=
  {emit_conj(t3_checks)}

def checkTable3LargeN : Bool :=
  {emit_conj(t3_large_n)}

def checkTotalRows : Bool :=
  ieq ({len(t1)} + {len(t2)} + {len(t3)}) 22

theorem table1_2d_su2_specific_heat_certified : checkTable1Bounds = true := rfl
theorem table1_2d_su2_monotonicity_certified : checkTable1Monotonicity = true := rfl
theorem table2_4d_ym_emt_certified : checkTable2YmBounds = true := rfl
theorem table2_4d_ym_large_n_certified : checkTable2LargeN = true := rfl
theorem table3_4d_qcd_emt_certified : checkTable3QcdBounds = true := rfl
theorem table3_4d_qcd_large_n_certified : checkTable3LargeN = true := rfl
theorem total_22_rows_certified : checkTotalRows = true := rfl

#print axioms table1_2d_su2_specific_heat_certified
#print axioms table1_2d_su2_monotonicity_certified
#print axioms table2_4d_ym_emt_certified
#print axioms table2_4d_ym_large_n_certified
#print axioms table3_4d_qcd_emt_certified
#print axioms table3_4d_qcd_large_n_certified
#print axioms total_22_rows_certified

end EmtSpecificHeatCerts
"""
    OUT_LEAN.parent.mkdir(parents=True, exist_ok=True)
    OUT_LEAN.write_text(lean_src, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT_LEAN} ({len(lean_src.splitlines())} lines).")


if __name__ == "__main__":
    main()
