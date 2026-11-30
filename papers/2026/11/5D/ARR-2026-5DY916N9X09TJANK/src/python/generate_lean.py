#!/usr/bin/env python3
"""Generate standalone zero-import, zero-axiom Lean 4.36.0 kernel for YM-46 (Static-Light HQET)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CERT_PATH = ROOT / "data" / "static_light_hqet_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "StaticLightHqetCerts.lean"


def main():
    d = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t1 = d["heavy_light_floors"]
    t2 = d["murnaghan_nakayama_1d"]
    t3 = d["be4d_heavy_light"]

    c1 = []
    for r in t1:
        ebs_lo = r["E_B_st_lb"]["lo_i"]
        els_lo = r["E_Lb_st_lb"]["lo_i"]
        ebw_hi = r["E_B_w_lb"]["hi_i"]
        elw_hi = r["E_Lb_w_lb"]["hi_i"]
        hyp_hi = r["hyp_ub"]["hi_i"]
        c1.append(f"ilt 0 {ebw_hi} && ilt {ebw_hi} {ebs_lo} && ilt {elw_hi} {els_lo} && ilt 0 {hyp_hi}")

    c2 = []
    for r in t2:
        ci_lo, ci_hi = r["C_B_inf"]["lo_i"], r["C_B_inf"]["hi_i"]
        sh_lo, sh_hi = r["thermal_shift"]["lo_i"], r["thermal_shift"]["hi_i"]
        ce_lo, ce_hi = r["C_B_exact"]["lo_i"], r["C_B_exact"]["hi_i"]
        c2.append(f"ilt 0 {ce_lo} && ile {ce_lo} {ce_hi} && ile ({ci_lo} + {sh_lo}) {ce_hi} && ile {ce_lo} ({ci_hi} + {sh_hi})")

    c3 = []
    for r in t3:
        kq_lo = r["kappa_qcd"]["lo_i"]
        vb_hi = r["var_B_ub"]["hi_i"]
        vp_hi = r["var_P_ub"]["hi_i"]
        cv_hi = r["cov_BP_ub"]["hi_i"]
        c3.append(f"ilt 0 {kq_lo} && ilt 0 {vb_hi} && ilt 0 {vp_hi} && ilt 0 {cv_hi}")

    # Monotonicity: at g=1/100, m=3 (rows 4,6,7: N=4,6,8), Var(B_t) and |Cov(B_t, P_x)| strictly decrease!
    # Also verify exact sign alternation of Murnaghan-Nakayama thermal shift: N=2 negative (row 0), N=3 positive (row 2), N=4 negative (row 5).
    lean_src = f"""-- YM-46: Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Benchmark Kernel
-- Static-Quark and Heavy-Light SU(N) Lattice QCD (Eichten-Hill HQET, 22 benchmarks, scale 10^12)

namespace StaticLightHqetCerts

def ile (a b : Int) : Bool := decide (a <= b)
def ilt (a b : Int) : Bool := decide (a < b)
def ieq (a b : Int) : Bool := ile a b && ile b a

def checkHeavyLightFloors : Bool :=
  {" && ".join(c1)}

def checkMurnaghanNakayama1D : Bool :=
  {" && ".join(c2)}

def checkBE4DHeavyLight : Bool :=
  {" && ".join(c3)}

def checkHqetStructure : Bool :=
  ilt ({t2[0]["thermal_shift"]["hi_i"]}) 0 &&
  ilt 0 ({t2[2]["thermal_shift"]["lo_i"]}) &&
  ilt ({t2[5]["thermal_shift"]["hi_i"]}) 0 &&
  ilt {t3[6]["var_B_ub"]["hi_i"]} {t3[4]["var_B_ub"]["lo_i"]} &&
  ilt {t3[7]["var_B_ub"]["hi_i"]} {t3[6]["var_B_ub"]["lo_i"]} &&
  ilt {t3[6]["cov_BP_ub"]["hi_i"]} {t3[4]["cov_BP_ub"]["lo_i"]} &&
  ilt {t3[7]["cov_BP_ub"]["hi_i"]} {t3[6]["cov_BP_ub"]["lo_i"]}

theorem heavy_light_floors_ok : checkHeavyLightFloors = true := by rfl
theorem murnaghan_nakayama_1d_ok : checkMurnaghanNakayama1D = true := by rfl
theorem be4d_heavy_light_ok : checkBE4DHeavyLight = true := by rfl
theorem hqet_structure_ok : checkHqetStructure = true := by rfl

theorem all_static_light_hqet_certificates_ok :
    checkHeavyLightFloors = true ∧ checkMurnaghanNakayama1D = true ∧
    checkBE4DHeavyLight = true ∧ checkHqetStructure = true :=
  ⟨heavy_light_floors_ok, murnaghan_nakayama_1d_ok, be4d_heavy_light_ok, hqet_structure_ok⟩

#print axioms heavy_light_floors_ok
#print axioms murnaghan_nakayama_1d_ok
#print axioms be4d_heavy_light_ok
#print axioms hqet_structure_ok
#print axioms all_static_light_hqet_certificates_ok

end StaticLightHqetCerts
"""
    LEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    LEAN_PATH.write_text(lean_src, encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_PATH} ({len(lean_src.splitlines())} lines)")


if __name__ == "__main__":
    main()
