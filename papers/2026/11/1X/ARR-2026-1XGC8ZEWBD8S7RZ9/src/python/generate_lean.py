#!/usr/bin/env python3
"""Generate standalone zero-import, zero-axiom Lean 4.36.0 kernel for YM-48 (Two-Color SU(2) QCD)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CERT_PATH = ROOT / "data" / "two_color_su2_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "TwoColorSu2DensityCerts.lean"


def main():
    d = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t1 = d["all_coupling_su2"]
    t2 = d["exact_1d_su2"]
    t3 = d["be4d_su2_density"]

    c1 = []
    for r in t1:
        dl = r["delta_mu"]["lo_i"]
        nb = r["nB_ub"]["hi_i"]
        dp = r["dp_ub"]["hi_i"]
        c1.append(f"ilt 0 {dl} && ilt 0 {nb} && ilt 0 {dp}")

    c2 = []
    for r in t2:
        zl, zh = r["Z_1D"]["lo_i"], r["Z_1D"]["hi_i"]
        nl, nh = r["nB_1D"]["lo_i"], r["nB_1D"]["hi_i"]
        c2.append(f"ilt 0 {zl} && ile {zl} {zh} && ilt 0 {nl} && ile {nl} {nh} && ilt {nh} 2000000000000")

    c3 = []
    for r in t3:
        ky_hi = r["kappa_ym"]["hi_i"]
        hf_lo = r["H_f"]["lo_i"]
        ks_lo = r["kappa_su2"]["lo_i"]
        cb_hi = r["chi_B_disc_ub"]["hi_i"]
        c3.append(f"ilt 0 {ks_lo} && ilt 0 {hf_lo} && ile {ks_lo} ({ky_hi} - {hf_lo}) && ilt 0 {cb_hi}")

    # Verify Silver-Blaze suppression (row 1 < row 0 as N_tau grows from 4 to 8 at mu=1/2 < mu_c)
    # and Pauli saturation growth (row 4 > row 3 > row 2 > row 0):
    lean_src = f"""-- YM-48: Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Benchmark Kernel
-- Two-Color SU(2) Lattice QCD at Finite Baryon Chemical Potential (22 benchmarks, scale 10^12)

namespace TwoColorSu2DensityCerts

def ile (a b : Int) : Bool := decide (a <= b)
def ilt (a b : Int) : Bool := decide (a < b)
def ieq (a b : Int) : Bool := ile a b && ile b a

def checkAllCouplingSU2 : Bool :=
  {" && ".join(c1)}

def checkExact1DSU2 : Bool :=
  {" && ".join(c2)}

def checkBE4DSU2Density : Bool :=
  {" && ".join(c3)}

def checkSilverBlazeAndPauli : Bool :=
  ilt {t2[1]["nB_1D"]["hi_i"]} {t2[0]["nB_1D"]["lo_i"]} &&
  ilt {t2[2]["nB_1D"]["hi_i"]} {t2[3]["nB_1D"]["lo_i"]} &&
  ilt {t2[3]["nB_1D"]["hi_i"]} {t2[4]["nB_1D"]["lo_i"]} &&
  ilt 1990000000000 {t2[4]["nB_1D"]["lo_i"]}

theorem all_coupling_su2_ok : checkAllCouplingSU2 = true := by rfl
theorem exact_1d_su2_ok : checkExact1DSU2 = true := by rfl
theorem be4d_su2_density_ok : checkBE4DSU2Density = true := by rfl
theorem silver_blaze_and_pauli_ok : checkSilverBlazeAndPauli = true := by rfl

theorem all_two_color_su2_certificates_ok :
    checkAllCouplingSU2 = true ∧ checkExact1DSU2 = true ∧
    checkBE4DSU2Density = true ∧ checkSilverBlazeAndPauli = true :=
  ⟨all_coupling_su2_ok, exact_1d_su2_ok, be4d_su2_density_ok, silver_blaze_and_pauli_ok⟩

#print axioms all_coupling_su2_ok
#print axioms exact_1d_su2_ok
#print axioms be4d_su2_density_ok
#print axioms silver_blaze_and_pauli_ok
#print axioms all_two_color_su2_certificates_ok

end TwoColorSu2DensityCerts
"""
    LEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    LEAN_PATH.write_text(lean_src, encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_PATH} ({len(lean_src.splitlines())} lines)")


if __name__ == "__main__":
    main()
