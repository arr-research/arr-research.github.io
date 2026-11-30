"""Generate standalone zero-import, zero-axiom Lean 4.36.0 certificate file
for YM-70 (ym-pion-decay-pcac-bounds) from data/certs_pion_decay_pcac.json."""
from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "data" / "certs_pion_decay_pcac.json").read_text(encoding="utf-8"))
    t1 = data["table1_1d_su2_nf2_mass_scan"]
    t2 = data["table2_1d_su2_sea_quark_screening"]
    t3 = data["table3_4d_qcd_bakry_emery"]

    lines = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 certificate kernel for YM-70:",
        "-- Exact Non-Perturbative Bounds for Lattice QCD Pseudoscalar Decay Constants,",
        "-- Axial Ward-Takahashi Identities, 1D SU(2) Polyakov-Blindness Dichotomy, and",
        "-- 4D Bakry-Emery Concentration (22 certified rows, scale 10^12).",
        "",
        "namespace PionDecayPcacCerts",
        "",
        "def S : Int := 1000000000000",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "structure T1Row where",
        "  mNum : Int",
        "  mDen : Int",
        "  sigLo : Int",
        "  sigHi : Int",
        "  iapLo : Int",
        "  iapHi : Int",
        "  rgLo : Int",
        "  rgHi : Int",
        "  fpi2Lo : Int",
        "  fpi2Hi : Int",
        "  cap0Lo : Int",
        "  cap0Hi : Int",
        "",
        "structure T2Row where",
        "  nt : Int",
        "  sig1Lo : Int",
        "  sig1Hi : Int",
        "  sig2Lo : Int",
        "  sig2Hi : Int",
        "  ratLo : Int",
        "  ratHi : Int",
        "  rg1Lo : Int",
        "  rg1Hi : Int",
        "  rg2Lo : Int",
        "  rg2Hi : Int",
        "",
        "structure T3Row where",
        "  nc : Int",
        "  gNum : Int",
        "  gDen : Int",
        "  m : Int",
        "  kapNum : Int",
        "  kapDen : Int",
        "  kapLo : Int",
        "  vsHi : Int",
        "  vpHi : Int",
        "  vaHi : Int",
        "  caLo : Int",
        "",
        "def table1 : List T1Row := [",
    ]
    for r in t1:
        lines.append(
            f"  {{ mNum := {r['m_num']}, mDen := {r['m_den']}, "
            f"sigLo := {r['sig_lo']}, sigHi := {r['sig_hi']}, "
            f"iapLo := {r['iap_lo']}, iapHi := {r['iap_hi']}, "
            f"rgLo := {r['rg_lo']}, rgHi := {r['rg_hi']}, "
            f"fpi2Lo := {r['fpi2_lo']}, fpi2Hi := {r['fpi2_hi']}, "
            f"cap0Lo := {r['cap0_lo']}, cap0Hi := {r['cap0_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def table2 : List T2Row := [",
    ]
    for r in t2:
        lines.append(
            f"  {{ nt := {r['Nt']}, "
            f"sig1Lo := {r['sig_nf1_lo']}, sig1Hi := {r['sig_nf1_hi']}, "
            f"sig2Lo := {r['sig_nf2_lo']}, sig2Hi := {r['sig_nf2_hi']}, "
            f"ratLo := {r['ratio_sig_lo']}, ratHi := {r['ratio_sig_hi']}, "
            f"rg1Lo := {r['rg_nf1_lo']}, rg1Hi := {r['rg_nf1_hi']}, "
            f"rg2Lo := {r['rg_nf2_lo']}, rg2Hi := {r['rg_nf2_hi']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def table3 : List T3Row := [",
    ]
    for r in t3:
        lines.append(
            f"  {{ nc := {r['N']}, gNum := {r['gamma_num']}, gDen := {r['gamma_den']}, m := {r['m']}, "
            f"kapNum := {r['kappa_num']}, kapDen := {r['kappa_den']}, "
            f"kapLo := {r['kappa_lo']}, vsHi := {r['var_sig_hi']}, "
            f"vpHi := {r['var_pp_hi']}, vaHi := {r['var_ap_hi']}, caLo := {r['c_ap_lo']} }},"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "-- Check Table 1: ordering, universal PCAC sandwich cap0 <= I_AP <= 3 * cap0 (Nt=6),",
        "-- spectral cap Sig <= 1/m, R_GMOR in (0, 1), and Fpi2 = R_GMOR * I_AP consistency.",
        "def checkT1Row (r : T1Row) : Bool :=",
        "  ilt 0 r.sigLo && ile r.sigLo r.sigHi &&",
        "  ilt 0 r.iapLo && ile r.iapLo r.iapHi &&",
        "  ilt 0 r.rgLo && ile r.rgLo r.rgHi && ilt r.rgHi S &&",
        "  ilt 0 r.fpi2Lo && ile r.fpi2Lo r.fpi2Hi &&",
        "  ilt 0 r.cap0Lo && ile r.cap0Lo r.cap0Hi &&",
        "  -- Universal PCAC sandwich: C_AP(0) <= I_AP <= (Nt/2) C_AP(0) with Nt/2 = 3",
        "  ile r.cap0Lo r.iapHi && ile r.iapLo (3 * r.cap0Hi) &&",
        "  -- Spectral cap: m * Sigma <= 1",
        "  ile (r.mNum * r.sigLo) (r.mDen * S) &&",
        "  -- Exact R_GMOR = 2*m*I_AP / Sigma cross-check",
        "  ile (r.rgLo * r.sigLo * r.mDen) (2 * r.mNum * r.iapHi * S) &&",
        "  ile (2 * r.mNum * r.iapLo * S) (r.rgHi * r.sigHi * r.mDen) &&",
        "  -- Exact Fpi2 = R_GMOR * I_AP cross-check",
        "  ile (r.fpi2Lo * S) (r.rgHi * r.iapHi) &&",
        "  ile (r.rgLo * r.iapLo) (r.fpi2Hi * S)",
        "",
        "def checkAllT1 : List T1Row -> Bool",
        "  | [] => true",
        "  | r :: rs => checkT1Row r && checkAllT1 rs",
        "",
        "-- Check Table 2: strict sea-quark chiral screening (Sig2 < Sig1), exact 4|Nt Polyakov",
        "-- blindness (R1 overlaps R2 at Nt=4,8 and equals exact 4/9 and 36/49), and strict",
        "-- enhancement R2 > R1 at Nt=6,10.",
        "def checkT2Row (r : T2Row) : Bool :=",
        "  ilt 0 r.sig2Lo && ile r.sig2Lo r.sig2Hi &&",
        "  ilt r.sig2Hi r.sig1Lo && ile r.sig1Lo r.sig1Hi &&",
        "  ilt 0 r.ratLo && ile r.ratLo r.ratHi && ilt r.ratHi S &&",
        "  ile (r.ratLo * r.sig1Lo) (r.sig2Hi * S) &&",
        "  ile (r.sig2Lo * S) (r.ratHi * r.sig1Hi) &&",
        "  ilt 0 r.rg1Lo && ile r.rg1Lo r.rg1Hi && ilt r.rg1Hi S &&",
        "  ilt 0 r.rg2Lo && ile r.rg2Lo r.rg2Hi && ilt r.rg2Hi S &&",
        "  (if ieq (r.nt % 4) 0 then (ile r.rg1Lo r.rg2Hi && ile r.rg2Lo r.rg1Hi) else ilt r.rg1Hi r.rg2Lo)",
        "",
        "def checkAllT2 : List T2Row -> Bool",
        "  | [] => true",
        "  | r :: rs => checkT2Row r && checkAllT2 rs",
        "",
        "-- Check Table 3: exact rational verification of kappa_QCD, V*Var(Sigma), V*Var(C_PP),",
        "-- V*Var(C_AP), and Herbst rate c_AP for Nf = 2 dynamical 4D QCD.",
        "def checkT3Row (r : T3Row) : Bool :=",
        "  let m2 := r.m * r.m",
        "  let m4 := m2 * m2",
        "  let m6 := m4 * m2",
        "  -- Exact kappa_QCD = N*(1/2 - 24*gNum/gDen) - (m+1)/m^2",
        "  let lhsKap := r.kapNum * (2 * r.gDen * m2)",
        "  let rhsKap := r.kapDen * (r.nc * (r.gDen - 48 * r.gNum) * m2 - 2 * r.gDen * (r.m + 1))",
        "  ilt 0 r.kapNum && ilt 0 r.kapDen && ieq lhsKap rhsKap &&",
        "  -- kapLo <= kapNum/kapDen * S",
        "  ile (r.kapLo * r.kapDen) (r.kapNum * S) &&",
        "  -- V*Var(Sigma) <= 1 / (2*N*m^4*kappa) <= vsHi / S",
        "  ile (r.kapDen * S) (r.vsHi * 2 * r.nc * m4 * r.kapNum) &&",
        "  -- V*Var(C_PP) <= 2 / (N*m^6*kappa) <= vpHi / S",
        "  ile (2 * r.kapDen * S) (r.vpHi * r.nc * m6 * r.kapNum) &&",
        "  -- V*Var(C_AP) <= (m^2 + 4) / (N*m^6*kappa) <= vaHi / S",
        "  ile ((m2 + 4) * r.kapDen * S) (r.vaHi * r.nc * m6 * r.kapNum) &&",
        "  -- c_AP = N*m^6*kappa / (2*(m^2 + 4)) >= caLo / S",
        "  ile (r.caLo * 2 * (m2 + 4) * r.kapDen) (r.nc * m6 * r.kapNum * S)",
        "",
        "def checkAllT3 : List T3Row -> Bool",
        "  | [] => true",
        "  | r :: rs => checkT3Row r && checkAllT3 rs",
        "",
        "-- Check certified intermediate-mass peaks in Table 1 (Sig at m=2/5, I_AP at m=1/4,",
        "-- R_GMOR at m=1/2, Fpi2 at m=7/20).",
        "def checkPeaks : Bool :=",
        "  match table1 with",
        "  | [r0, _, _, r3, r4, r5, r6, _, _, r9] =>",
        "    -- Sig peak at m=2/5 (r5) strictly exceeds endpoints r0, r9 and neighbors r4, r6",
        "    ilt r0.sigHi r5.sigLo && ilt r4.sigHi r5.sigLo && ilt r6.sigHi r5.sigLo && ilt r9.sigHi r5.sigLo &&",
        "    -- I_AP peak at m=1/4 (r3) strictly exceeds endpoints r0, r9 and r4",
        "    ilt r0.iapHi r3.iapLo && ilt r4.iapHi r3.iapLo && ilt r9.iapHi r3.iapLo &&",
        "    -- R_GMOR peak at m=1/2 (r6) strictly exceeds r5 and r9",
        "    ilt r5.rgHi r6.rgLo && ilt r9.rgHi r6.rgLo &&",
        "    -- Fpi2 peak at m=7/20 (r4) strictly exceeds r3, r5, r0, r9",
        "    ilt r0.fpi2Hi r4.fpi2Lo && ilt r3.fpi2Hi r4.fpi2Lo && ilt r5.fpi2Hi r4.fpi2Lo && ilt r9.fpi2Hi r4.fpi2Lo",
        "  | _ => false",
        "",
        "-- Check exact rational Polyakov-blindness values at Nt=4 (R=4/9) and Nt=8 (R=36/49) for m=1/4",
        "-- plus monotone increase of screening ratio Sig2/Sig1 -> 1 across Nt=4,6,8,10.",
        "def checkPolyakovBlindnessAndScreening : Bool :=",
        "  match table2 with",
        "  | [a4, a6, a8, a10] =>",
        "    -- Nt=4: 4/9 enclosed in [rg1Lo, rg1Hi] and [rg2Lo, rg2Hi]",
        "    ile (a4.rg1Lo * 9) (4 * S) && ile (4 * S) (a4.rg1Hi * 9) &&",
        "    ile (a4.rg2Lo * 9) (4 * S) && ile (4 * S) (a4.rg2Hi * 9) &&",
        "    -- Nt=8: 36/49 enclosed in [rg1Lo, rg1Hi] and [rg2Lo, rg2Hi]",
        "    ile (a8.rg1Lo * 49) (36 * S) && ile (36 * S) (a8.rg1Hi * 49) &&",
        "    ile (a8.rg2Lo * 49) (36 * S) && ile (36 * S) (a8.rg2Hi * 49) &&",
        "    -- Monotone vanishing of sea-quark screening ratio Sig2/Sig1 -> 1",
        "    ilt a4.ratHi a6.ratLo && ilt a6.ratHi a8.ratLo && ilt a8.ratHi a10.ratLo",
        "  | _ => false",
        "",
        "-- Check large-N scaling of c_AP at fixed gamma=1/100, m=3 across N=3,4,6,8",
        "def checkLargeN : Bool :=",
        "  match table3 with",
        "  | [_, n3, _, _, n4, _, n6, n8] =>",
        "    ilt n3.caLo n4.caLo && ilt n4.caLo n6.caLo && ilt n6.caLo n8.caLo &&",
        "    ilt n8.vaHi n6.vaHi && ilt n6.vaHi n4.vaHi && ilt n4.vaHi n3.vaHi",
        "  | _ => false",
        "",
        "theorem thm_table1_valid : checkAllT1 table1 = true := rfl",
        "theorem thm_table2_valid : checkAllT2 table2 = true := rfl",
        "theorem thm_table3_valid : checkAllT3 table3 = true := rfl",
        "theorem thm_intermediate_mass_peaks : checkPeaks = true := rfl",
        "theorem thm_polyakov_blindness_and_screening : checkPolyakovBlindnessAndScreening = true := rfl",
        "theorem thm_large_n_concentration : checkLargeN = true := rfl",
        "theorem thm_row_count : ieq (table1.length + table2.length + table3.length) 22 = true := rfl",
        "",
        "end PionDecayPcacCerts",
        "",
    ]

    lean_dir = root / "lean"
    lean_dir.mkdir(parents=True, exist_ok=True)
    out = lean_dir / "PionDecayPcacCerts.lean"
    out.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Wrote {out} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
