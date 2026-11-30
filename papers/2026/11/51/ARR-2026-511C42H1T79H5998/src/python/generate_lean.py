#!/usr/bin/env python3
"""Generate standalone zero-import, zero-axiom Lean 4.36.0 kernel for YM-47 (GMOR & Banks-Casher)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CERT_PATH = ROOT / "data" / "gmor_banks_casher_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "GmorBanksCasherCerts.lean"


def fmt_int(x: int) -> str:
    return f"({x})" if x < 0 else str(x)


def main():
    d = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t1 = d["all_coupling_gmor"]
    t2 = d["exact_1d_2d_spectral"]
    t3 = d["be4d_chiral_conc"]

    c1 = []
    for r in t1:
        sl = fmt_int(r["Sigma_lb"]["lo_i"])
        cl = fmt_int(r["chi_pi_lb"]["lo_i"])
        cu = fmt_int(r["chi_pi_ub"]["hi_i"])
        cnl = fmt_int(r["chi_conn_lb"]["lo_i"])
        c1.append(f"ilt 0 {sl} && ilt 0 {cl} && ilt {cl} {cu} && ilt {cnl} {cu}")

    c2 = []
    for r in t2:
        s1l, s1h = fmt_int(r["Sigma_1D"]["lo_i"]), fmt_int(r["Sigma_1D"]["hi_i"])
        s2l, s2h = fmt_int(r["Sigma_2D"]["lo_i"]), fmt_int(r["Sigma_2D"]["hi_i"])
        p2l, p2h = fmt_int(r["chi_pi_2D"]["lo_i"]), fmt_int(r["chi_pi_2D"]["hi_i"])
        c2.append(f"ilt 0 {s2l} && ile {s2l} {s2h} && ilt {s2h} {s1l} && ile {s1l} {s1h} && ilt 0 {p2l} && ile {p2l} {p2h}")

    c3 = []
    for r in t3:
        kq = fmt_int(r["kappa_qcd"]["lo_i"])
        vp = fmt_int(r["V_var_chi_pi_ub"]["hi_i"])
        vc = fmt_int(r["V_var_chi_conn_ub"]["hi_i"])
        cs = fmt_int(r["c_Sigma_lb"]["lo_i"])
        c3.append(f"ilt 0 {kq} && ilt 0 {vp} && ilt {vp} {vc} && ilt 0 {cs}")

    # Verify sign transition of chi_conn_lb in d=4: m=2 (row 3) negative, m=5 (row 7) positive!
    # Verify large-N monotonicity at g=1/100, m=3 (rows 4,6,7: N=4,6,8): c_Sigma strictly increases!
    lean_src = f"""-- YM-47: Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Benchmark Kernel
-- Axial Ward Identity (GMOR), Banks-Casher Enclosures & 4D Chiral Concentration (22 benchmarks, scale 10^12)

namespace GmorBanksCasherCerts

def ile (a b : Int) : Bool := decide (a <= b)
def ilt (a b : Int) : Bool := decide (a < b)
def ieq (a b : Int) : Bool := ile a b && ile b a

def checkAllCouplingGMOR : Bool :=
  {" && ".join(c1)}

def checkExact1D2DSpectral : Bool :=
  {" && ".join(c2)}

def checkBE4DChiralConc : Bool :=
  {" && ".join(c3)}

def checkGmorStructure : Bool :=
  ilt {fmt_int(t1[3]["chi_conn_lb"]["hi_i"])} 0 &&
  ilt 0 {fmt_int(t1[7]["chi_conn_lb"]["lo_i"])} &&
  ilt {fmt_int(t3[4]["c_Sigma_lb"]["hi_i"])} {fmt_int(t3[6]["c_Sigma_lb"]["lo_i"])} &&
  ilt {fmt_int(t3[6]["c_Sigma_lb"]["hi_i"])} {fmt_int(t3[7]["c_Sigma_lb"]["lo_i"])} &&
  ilt {fmt_int(t3[6]["V_var_chi_pi_ub"]["hi_i"])} {fmt_int(t3[4]["V_var_chi_pi_ub"]["lo_i"])} &&
  ilt {fmt_int(t3[7]["V_var_chi_pi_ub"]["hi_i"])} {fmt_int(t3[6]["V_var_chi_pi_ub"]["lo_i"])}

theorem all_coupling_gmor_ok : checkAllCouplingGMOR = true := by rfl
theorem exact_1d_2d_spectral_ok : checkExact1D2DSpectral = true := by rfl
theorem be4d_chiral_conc_ok : checkBE4DChiralConc = true := by rfl
theorem gmor_structure_ok : checkGmorStructure = true := by rfl

theorem all_gmor_banks_casher_certificates_ok :
    checkAllCouplingGMOR = true ∧ checkExact1D2DSpectral = true ∧
    checkBE4DChiralConc = true ∧ checkGmorStructure = true :=
  ⟨all_coupling_gmor_ok, exact_1d_2d_spectral_ok, be4d_chiral_conc_ok, gmor_structure_ok⟩

#print axioms all_coupling_gmor_ok
#print axioms exact_1d_2d_spectral_ok
#print axioms be4d_chiral_conc_ok
#print axioms gmor_structure_ok
#print axioms all_gmor_banks_casher_certificates_ok

end GmorBanksCasherCerts
"""
    LEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    LEAN_PATH.write_text(lean_src, encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_PATH} ({len(lean_src.splitlines())} lines)")


if __name__ == "__main__":
    main()
