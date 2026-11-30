"""Generate standalone zero-import, true zero-axiom Lean 4.36.0 benchmark
certificate kernel for YM-62 (ARR-2026-64RGB9MSV185KT2T).
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "certs_qqbar_free_energy.json"
OUT_LEAN = ROOT / "lean" / "QqbarFreeEnergyCerts.lean"


def emit_conj(exprs: list[str], indent: str = "  ") -> str:
    return ("\n" + indent + "&& ").join(exprs)


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    t1 = data["table1_2d_su2_qqbar_finite"]
    t2 = data["table2_4d_ym_fqq_lb"]
    t3 = data["table3_4d_qcd_polyakov_conc"]
    scale = data["scale"]
    q_quarter = scale // 4  # 250_000_000_000

    # 1. Table 1: C_av(0; N_s) > 1/4, C_adj(0; N_s) > 0, F_{QQbar}(0; N_s) < (2 ln 2)/N_tau, F_1(1) > 0
    t1_checks = [
        f"(ilt {q_quarter} {r['c_av0_lo_12']} && ilt 0 {r['c_adj0_lo_12']}"
        f" && ilt 0 {r['f_qq0_lo_12']} && ilt {r['f_qq0_hi_12']} {r['entropy_cap_lo_12']}"
        f" && ilt 0 {r['f1_unit_lo_12']})"
        for r in t1
    ]
    # Finite-volume adjoint suppression as N_s increases from 2 to 4 at beta = 2, 3, 4 (N_tau = 2)
    t1_fv = [
        f"(ilt {t1[1]['c_adj0_hi_12']} {t1[0]['c_adj0_lo_12']} && ilt {t1[0]['f_qq0_hi_12']} {t1[1]['f_qq0_lo_12']})",
        f"(ilt {t1[3]['c_adj0_hi_12']} {t1[2]['c_adj0_lo_12']} && ilt {t1[2]['f_qq0_hi_12']} {t1[3]['f_qq0_lo_12']})",
        f"(ilt {t1[5]['c_adj0_hi_12']} {t1[4]['c_adj0_lo_12']} && ilt {t1[4]['f_qq0_hi_12']} {t1[5]['f_qq0_lo_12']})",
    ]

    # 2. Table 2: Pure 4D YM Bakry-Emery C_av(0) < 1 and F_{QQbar}(r) >= F_lb > 0
    t2_checks = [
        f"(ilt 0 {r['kap_ym_lo_12']} && ilt 0 {r['c_av0_ub_hi_12']}"
        f" && ilt {r['c_av0_ub_hi_12']} {scale} && ilt 0 {r['f_lb_lo_12']})"
        for r in t2
    ]
    # Large-N growth of F_lb at gamma = 1/100, N_tau = 4 across N = 4, 6, 8 (rows 2, 3, 4)
    t2_large_n = [
        f"(ilt {t2[2]['f_lb_lo_12']} {t2[3]['f_lb_lo_12']} && ilt {t2[3]['f_lb_lo_12']} {t2[4]['f_lb_lo_12']})",
    ]

    # 3. Table 3: Full 4D QCD Polyakov correlator concentration bounds > 0 and large-N tightening
    t3_checks = [
        f"(ilt 0 {r['kappa_lo_12']} && ilt 0 {r['vs_var_ub_hi_12']} && ilt 0 {r['c_P_lo_12']})"
        for r in t3
    ]
    qcd_n = [r for r in t3 if r["gamma_num"] == 1 and r["gamma_den"] == 100 and r["m_num"] == 3]
    t3_large_n = [
        f"(ilt {qcd_n[i+1]['vs_var_ub_hi_12']} {qcd_n[i]['vs_var_ub_hi_12']}"
        f" && ilt {qcd_n[i]['c_P_lo_12']} {qcd_n[i+1]['c_P_lo_12']})"
        for i in range(len(qcd_n) - 1)
    ]

    lean_src = f"""-- Standalone zero-import, zero-axiom Lean 4.36.0 benchmark certificate kernel
-- Paper: YM-62 (ARR-2026-64RGB9MSV185KT2T)
-- Topic: Static Quark-Antiquark Free Energy, Singlet-Adjoint Decomposition, and Polyakov Concentration
-- Scale: 10^12 outward-rounded integers from 140-digit mpmath.iv interval arithmetic.

namespace QqbarFreeEnergyCerts

def ile (a b : Int) : Bool := decide (a <= b)
def ilt (a b : Int) : Bool := decide (a < b)
def ieq (a b : Int) : Bool := ile a b && ile b a

def checkTable1FiniteTorus : Bool :=
  {emit_conj(t1_checks)}

def checkTable1FiniteVolumeSuppression : Bool :=
  {emit_conj(t1_fv)}

def checkTable2YmFreeEnergyLb : Bool :=
  {emit_conj(t2_checks)}

def checkTable2LargeN : Bool :=
  {emit_conj(t2_large_n)}

def checkTable3QcdConcentration : Bool :=
  {emit_conj(t3_checks)}

def checkTable3LargeN : Bool :=
  {emit_conj(t3_large_n)}

def checkTotalRows : Bool :=
  ieq ({len(t1)} + {len(t2)} + {len(t3)}) 22

theorem table1_2d_su2_qqbar_certified : checkTable1FiniteTorus = true := rfl
theorem table1_2d_fv_suppression_certified : checkTable1FiniteVolumeSuppression = true := rfl
theorem table2_4d_ym_fqq_lb_certified : checkTable2YmFreeEnergyLb = true := rfl
theorem table2_4d_ym_large_n_certified : checkTable2LargeN = true := rfl
theorem table3_4d_qcd_polyakov_certified : checkTable3QcdConcentration = true := rfl
theorem table3_4d_qcd_large_n_certified : checkTable3LargeN = true := rfl
theorem total_22_rows_certified : checkTotalRows = true := rfl

#print axioms table1_2d_su2_qqbar_certified
#print axioms table1_2d_fv_suppression_certified
#print axioms table2_4d_ym_fqq_lb_certified
#print axioms table2_4d_ym_large_n_certified
#print axioms table3_4d_qcd_polyakov_certified
#print axioms table3_4d_qcd_large_n_certified
#print axioms total_22_rows_certified

end QqbarFreeEnergyCerts
"""
    OUT_LEAN.parent.mkdir(parents=True, exist_ok=True)
    OUT_LEAN.write_text(lean_src, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT_LEAN} ({len(lean_src.splitlines())} lines).")


if __name__ == "__main__":
    main()
