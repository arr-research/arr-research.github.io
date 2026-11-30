#!/usr/bin/env python3
"""Generate standalone zero-import, zero-axiom Lean 4.36.0 kernel for YM-45 (Naik/HISQ QCD)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CERT_PATH = ROOT / "data" / "naik_hisq_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "NaikHisqQcdCerts.lean"


def main():
    d = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t1 = d["all_field_ct"]
    t2 = d["exact_1d_three_pole"]
    t3 = d["be4d_naik"]

    c1 = []
    for r in t1:
        al_lo, al_hi = r["alpha_naik_lb"]["lo_i"], r["alpha_naik_lb"]["hi_i"]
        mp_lo = r["M_pi_naik_lb"]["lo_i"]
        mb_lo = r["M_bar_naik_lb"]["lo_i"]
        df_hi = r["df_ub"]["hi_i"]
        c1.append(f"ilt 0 {al_lo} && ile {al_lo} {al_hi} && ile {mp_lo} (2 * {al_hi}) && ile {mb_lo} ({r['N']} * {al_hi}) && ilt 0 {df_hi}")

    c2 = []
    for r in t2:
        e1_lo, e1_hi = r["E1_phys"]["lo_i"], r["E1_phys"]["hi_i"]
        e2_lo, e2_hi = r["E2_ghost"]["lo_i"], r["E2_ghost"]["hi_i"]
        en_hi = r["disp_err_naik"]["hi_i"]
        es_lo = r["disp_err_st"]["lo_i"]
        g_lo, g_hi = r["G_naik_t"]["lo_i"], r["G_naik_t"]["hi_i"]
        c2.append(f"ilt 0 {e1_lo} && ilt {e1_hi} {e2_lo} && ile {e2_lo} {e2_hi} && ilt {en_hi} {es_lo} && ilt 0 {g_lo} && ile {g_lo} {g_hi}")

    c3 = []
    for r in t3:
        ky_hi = r["kappa_ym"]["hi_i"]
        hn_lo, hn_hi = r["H_naik"]["lo_i"], r["H_naik"]["hi_i"]
        kn_lo = r["kappa_naik"]["lo_i"]
        ch_hi = r["chi_disc_ub"]["hi_i"]
        c3.append(f"ilt 0 {kn_lo} && ilt 0 {hn_lo} && ile {kn_lo} ({ky_hi} - {hn_lo}) && ilt 0 {ch_hi}")

    # Monotonicity: at g=1/100, m=3 (rows 6,7: N=6,8), chi strictly decreases; and m_* in (0.942809, 0.942810):
    m_star_lo = d["m_star"]["lo_i"]
    m_star_hi = d["m_star"]["hi_i"]
    e_star_lo = d["E_star"]["lo_i"]
    e_star_hi = d["E_star"]["hi_i"]

    lean_src = f"""-- YM-45: Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Benchmark Kernel
-- Naik-Improved and HISQ SU(N) Lattice QCD Bounds (22 benchmarks, scale 10^12)

namespace NaikHisqQcdCerts

def ile (a b : Int) : Bool := decide (a <= b)
def ilt (a b : Int) : Bool := decide (a < b)
def ieq (a b : Int) : Bool := ile a b && ile b a

def checkAllFieldCT : Bool :=
  {" && ".join(c1)}

def checkExact1DThreePole : Bool :=
  {" && ".join(c2)}

def checkBE4DNaik : Bool :=
  {" && ".join(c3)}

def checkNaikCombinatorics : Bool :=
  ieq (9 * 3 - 1) (26) &&
  ieq (9 * 3 + 3 * (-1)) (24) &&
  ieq (9 * 3 + 27 * (-1)) (0) &&
  ieq (81 + 9 * 1) (90) &&
  ieq (81 + 1) (82) &&
  ieq (9 * 3 + 9 * 1) (36) &&
  ilt 942809000000 {m_star_lo} && ilt {m_star_hi} 942810000000 &&
  ilt 1146215000000 {e_star_lo} && ilt {e_star_hi} 1146216000000 &&
  ilt {t3[7]["chi_disc_ub"]["hi_i"]} {t3[6]["chi_disc_ub"]["lo_i"]}

theorem all_field_ct_ok : checkAllFieldCT = true := by rfl
theorem exact_1d_three_pole_ok : checkExact1DThreePole = true := by rfl
theorem be4d_naik_ok : checkBE4DNaik = true := by rfl
theorem naik_combinatorics_ok : checkNaikCombinatorics = true := by rfl

theorem all_naik_hisq_qcd_certificates_ok :
    checkAllFieldCT = true ∧ checkExact1DThreePole = true ∧
    checkBE4DNaik = true ∧ checkNaikCombinatorics = true :=
  ⟨all_field_ct_ok, exact_1d_three_pole_ok, be4d_naik_ok, naik_combinatorics_ok⟩

#print axioms all_field_ct_ok
#print axioms exact_1d_three_pole_ok
#print axioms be4d_naik_ok
#print axioms naik_combinatorics_ok
#print axioms all_naik_hisq_qcd_certificates_ok

end NaikHisqQcdCerts
"""
    LEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    LEAN_PATH.write_text(lean_src, encoding="utf-8", newline="\n")
    print(f"Wrote {LEAN_PATH} ({len(lean_src.splitlines())} lines)")


if __name__ == "__main__":
    main()
