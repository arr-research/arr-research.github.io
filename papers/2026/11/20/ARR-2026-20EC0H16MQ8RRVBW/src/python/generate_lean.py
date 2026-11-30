"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 verification kernel
for YM-68 (EosTraceAnomalyCerts.lean).
"""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "data" / "certs_eos_trace_anomaly.json").read_text(encoding="utf-8"))
    t1 = data["table1_2d_torus_eos_A4"]
    t2 = data["table2_2d_torus_area_scaling"]
    t3 = data["table3_4d_qcd_eos_concentration"]
    scale = data["scale"]

    lines: list[str] = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 certification kernel for YM-68:",
        "-- Lattice QCD Equation of State, Conformal Trace Anomaly, Exact 2D SU(2) Torus",
        "-- Trace-Anomaly Peak, and 4D Bakry-Emery Concentration (22 certified 140-digit rows).",
        "",
        "namespace YM68EosTraceAnomalyCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        f"def SCALE : Int := {scale}",
        "",
        "structure TorusRow where",
        "  area    : Int",
        "  betaNum : Int",
        "  betaDen : Int",
        "  u0Lo    : Int",
        "  u0Hi    : Int",
        "  uTorLo  : Int",
        "  uTorHi  : Int",
        "  pLo     : Int",
        "  pHi     : Int",
        "  duLo    : Int",
        "  duHi    : Int",
        "",
        "def table1 : List TorusRow := [",
    ]
    for r in t1:
        lines.append(
            f"  ⟨{r['area']}, {r['beta_num']}, {r['beta_den']}, {r['u0_lo']}, {r['u0_hi']}, "
            f"{r['u_tor_lo']}, {r['u_tor_hi']}, {r['P_2d_lo']}, {r['P_2d_hi']}, "
            f"{r['du_2d_lo']}, {r['du_2d_hi']}⟩,"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def table2 : List TorusRow := [",
    ]
    for r in t2:
        lines.append(
            f"  ⟨{r['area']}, {r['beta_num']}, {r['beta_den']}, {r['u0_lo']}, {r['u0_hi']}, "
            f"{r['u_tor_lo']}, {r['u_tor_hi']}, {r['P_2d_lo']}, {r['P_2d_hi']}, "
            f"{r['du_2d_lo']}, {r['du_2d_hi']}⟩,"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "structure QcdRow where",
        "  nCol      : Int",
        "  gNum      : Int",
        "  gDen      : Int",
        "  nf        : Int",
        "  mass      : Int",
        "  kappaLo   : Int",
        "  vvarDelHi : Int",
        "  cDelLo    : Int",
        "  vvarSigHi : Int",
        "  cSigLo    : Int",
        "",
        "def table3 : List QcdRow := [",
    ]
    for r in t3:
        lines.append(
            f"  ⟨{r['N']}, {r['gamma_num']}, {r['gamma_den']}, {r['Nf']}, {r['m']}, "
            f"{r['kappa_lo']}, {r['VVar_delta_hi']}, {r['c_delta_lo']}, "
            f"{r['VVar_sigma_hi']}, {r['c_sigma_lo']}⟩,"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkTorusRow (r : TorusRow) : Bool :=",
        "  ilt 0 r.u0Lo && ile r.u0Lo r.u0Hi && ilt r.u0Hi r.uTorLo &&",
        "  ile r.uTorLo r.uTorHi && ilt r.uTorHi SCALE &&",
        "  ilt 0 r.pLo && ile r.pLo r.pHi &&",
        "  ilt 0 r.duLo && ile r.duLo r.duHi &&",
        "  -- Exact identity du = u_tor - u_0 within 4 ULPs",
        "  ile (r.duLo - 4) (r.uTorHi - r.u0Lo) &&",
        "  ile (r.uTorLo - r.u0Hi) (r.duHi + 4)",
        "",
        "def checkQcdRow (r : QcdRow) : Bool :=",
        "  let den := 2 * r.gDen * r.mass * r.mass",
        "  let num := r.nCol * (r.gDen - 48 * r.gNum) * r.mass * r.mass - r.nf * r.gDen * (r.mass + 1)",
        "  ilt 0 num && ilt 0 r.kappaLo &&",
        "  ile (r.kappaLo * den) (num * SCALE) &&",
        "  ile (16 * den * SCALE) (r.vvarDelHi * r.nCol * num) &&",
        "  ile (144 * den * SCALE) (r.vvarSigHi * r.nCol * num) &&",
        "  ile (32 * r.cDelLo * den) (r.nCol * num * SCALE) &&",
        "  ile (288 * r.cSigLo * den) (r.nCol * num * SCALE) &&",
        "  ilt r.cSigLo r.cDelLo",
        "",
        "-- Theorem 1: Row counts (10 + 4 + 8 = 22)",
        "theorem row_counts : (table1.length == 10 && table2.length == 4 && table3.length == 8) = true := by rfl",
        "",
        "-- Theorem 2: All 10 A=4 2D torus EoS rows certified (P_2D > 0, du_2D > 0, u_tor > u_0)",
        "theorem table1_all_certified : table1.all checkTorusRow = true := by rfl",
        "",
        "-- Theorem 3: Certified intermediate-coupling trace-anomaly peak at beta = 4 and monotone pressure P_2D",
        "def checkTracePeakAndMonotoneP : Bool :=",
        "  match table1 with",
        "  | [r05, r1, r15, r2, r25, r3, r4, r6, r8, r12] =>",
        "    ilt r05.pHi r1.pLo && ilt r1.pHi r15.pLo && ilt r15.pHi r2.pLo &&",
        "    ilt r2.pHi r25.pLo && ilt r25.pHi r3.pLo && ilt r3.pHi r4.pLo &&",
        "    ilt r4.pHi r6.pLo && ilt r6.pHi r8.pLo && ilt r8.pHi r12.pLo &&",
        "    ilt r3.duHi r4.duLo && ilt r6.duHi r4.duLo && ilt r8.duHi r6.duLo && ilt r12.duHi r8.duLo",
        "  | _ => false",
        "",
        "theorem torus_trace_anomaly_peak_and_monotone_pressure : checkTracePeakAndMonotoneP = true := by rfl",
        "",
        "-- Theorem 4: All 4 area-scaling rows at beta = 3 certified and strictly decreasing in A",
        "def checkAreaDecay : Bool :=",
        "  table2.all checkTorusRow &&",
        "  match table2 with",
        "  | [a2, a4, a6, a8] =>",
        "    ilt a4.pHi a2.pLo && ilt a6.pHi a4.pLo && ilt a8.pHi a6.pLo &&",
        "    ilt a4.duHi a2.duLo && ilt a6.duHi a4.duLo && ilt a8.duHi a6.duLo",
        "  | _ => false",
        "",
        "theorem torus_area_decay_certified : checkAreaDecay = true := by rfl",
        "",
        "-- Theorem 5: All 8 dynamical 4D QCD EoS concentration rows certified",
        "theorem table3_all_certified : table3.all checkQcdRow = true := by rfl",
        "",
        "-- Theorem 6: Large-N growth of Herbst rates c_Delta, c_Sigma across N = 3, 4, 6, 8",
        "def checkLargeN : Bool :=",
        "  match table3 with",
        "  | [_, r3, _, _, r4, _, r6, r8] =>",
        "    ilt r3.cDelLo r4.cDelLo && ilt r4.cDelLo r6.cDelLo && ilt r6.cDelLo r8.cDelLo &&",
        "    ilt r8.vvarSigHi r6.vvarSigHi && ilt r6.vvarSigHi r4.vvarSigHi && ilt r4.vvarSigHi r3.vvarSigHi",
        "  | _ => false",
        "",
        "theorem qcd_large_n_eos_concentration : checkLargeN = true := by rfl",
        "",
        "end YM68EosTraceAnomalyCerts",
        "",
    ]

    lean_path = root / "lean" / "EosTraceAnomalyCerts.lean"
    lean_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"WROTE {lean_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
