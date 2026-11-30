"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 verification kernel
for YM-69 (HeavyQuarkDiffusionCerts.lean).
"""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "data" / "certs_heavy_quark_diffusion.json").read_text(encoding="utf-8"))
    t1 = data["table1_su2_ring_Nt4"]
    t2 = data["table2_su2_ring_Nt_scaling"]
    t3 = data["table3_4d_qcd_hq_diffusion"]
    scale = data["scale"]

    lines: list[str] = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 certification kernel for YM-69:",
        "-- Heavy-Quark Momentum Diffusion, Color-Electric Correlators G_E(tau),",
        "-- Exact SU(2) Casimir Identity, and 4D Bakry-Emery Concentration (22 rows).",
        "",
        "namespace YM69HeavyQuarkDiffusionCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        f"def SCALE : Int := {scale}",
        "",
        "structure RingRow where",
        "  nt      : Int",
        "  betaNum : Int",
        "  betaDen : Int",
        "  ge0Lo   : Int",
        "  ge0Hi   : Int",
        "  geClmLo : Int",
        "  geClmHi : Int",
        "  rhoLo   : Int",
        "  rhoHi   : Int",
        "",
        "def table1 : List RingRow := [",
    ]
    for r in t1:
        lines.append(
            f"  ⟨{r['Nt']}, {r['beta_num']}, {r['beta_den']}, {r['ge0_lo']}, {r['ge0_hi']}, "
            f"{r['ge_clm_lo']}, {r['ge_clm_hi']}, {r['rho_gl_lo']}, {r['rho_gl_hi']}⟩,"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def table2 : List RingRow := [",
    ]
    for r in t2:
        lines.append(
            f"  ⟨{r['Nt']}, {r['beta_num']}, {r['beta_den']}, {r['ge0_lo']}, {r['ge0_hi']}, "
            f"{r['ge_clm_lo']}, {r['ge_clm_hi']}, {r['rho_gl_lo']}, {r['rho_gl_hi']}⟩,"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "structure QcdRow where",
        "  nCol    : Int",
        "  gNum    : Int",
        "  gDen    : Int",
        "  nf      : Int",
        "  mass    : Int",
        "  kTau    : Int",
        "  kappaLo : Int",
        "  vvar0Hi : Int",
        "  c0Lo    : Int",
        "  vvar1Hi : Int",
        "  c1Lo    : Int",
        "",
        "def table3 : List QcdRow := [",
    ]
    for r in t3:
        lines.append(
            f"  ⟨{r['N']}, {r['gamma_num']}, {r['gamma_den']}, {r['Nf']}, {r['m']}, {r['K_tau']}, "
            f"{r['kappa_lo']}, {r['VVar0_hi']}, {r['c0_lo']}, {r['VVar_tau_hi']}, {r['c_tau_lo']}⟩,"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkRingRow (r : RingRow) : Bool :=",
        "  ilt 0 r.ge0Lo && ile r.ge0Lo r.ge0Hi && ilt r.ge0Hi SCALE &&",
        "  ilt 0 r.geClmLo && ile r.geClmLo r.geClmHi &&",
        "  ilt 0 r.rhoLo && ile r.rhoLo r.rhoHi && ilt r.rhoHi SCALE &&",
        "  -- Exact Bianchi/Gauss-law ceiling: (Nt - 1) * G_E^CLM < G_E(0)",
        "  ilt ((r.nt - 1) * r.geClmHi) r.ge0Lo &&",
        "  -- Exact ratio rho_GL = (Nt - 1) * G_E^CLM / G_E(0)",
        "  ile (r.rhoLo * r.ge0Lo) ((r.nt - 1) * r.geClmHi * SCALE) &&",
        "  ile ((r.nt - 1) * r.geClmLo * SCALE) (r.rhoHi * r.ge0Hi)",
        "",
        "def checkQcdRow (r : QcdRow) : Bool :=",
        "  let den := 2 * r.gDen * r.mass * r.mass",
        "  let num := r.nCol * (r.gDen - 48 * r.gNum) * r.mass * r.mass - r.nf * r.gDen * (r.mass + 1)",
        "  ilt 0 num && ilt 0 r.kappaLo &&",
        "  ile (r.kappaLo * den) (num * SCALE) &&",
        "  -- Exact rational checks: VVar0 >= 16/(3 N kappa), c0 <= 3 N kappa / 32",
        "  ile (16 * den * SCALE) (3 * r.vvar0Hi * r.nCol * num) &&",
        "  ile (32 * r.c0Lo * den) (3 * r.nCol * num * SCALE) &&",
        "  -- Exact rational checks: VVar1 >= K_tau/(3 N kappa), c1 <= 3 N kappa / (2 K_tau)",
        "  ile (r.kTau * den * SCALE) (3 * r.vvar1Hi * r.nCol * num) &&",
        "  ile (2 * r.kTau * r.c1Lo * den) (3 * r.nCol * num * SCALE) &&",
        "  ilt r.c1Lo r.c0Lo",
        "",
        "-- Theorem 1: Row counts (10 + 4 + 8 = 22)",
        "theorem row_counts : (table1.length == 10 && table2.length == 4 && table3.length == 8) = true := by rfl",
        "",
        "-- Theorem 2: All 10 N_tau = 4 closed-ring rows certified (0 < (Nt-1) G_E^CLM < G_E(0))",
        "theorem table1_all_certified : table1.all checkRingRow = true := by rfl",
        "",
        "-- Theorem 3: Certified intermediate peak of G_E^CLM at beta = 3 and monotone Gauss-law saturation rho_GL",
        "def checkPeakAndSat : Bool :=",
        "  match table1 with",
        "  | [r05, r1, r2, r25, r3, r35, r4, r6, r8, r12] =>",
        "    ilt r25.geClmHi r3.geClmLo && ilt r35.geClmHi r3.geClmLo &&",
        "    ilt r4.geClmHi r35.geClmLo && ilt r6.geClmHi r4.geClmLo &&",
        "    ilt r05.rhoHi r1.rhoLo && ilt r1.rhoHi r2.rhoLo && ilt r2.rhoHi r25.rhoLo &&",
        "    ilt r25.rhoHi r3.rhoLo && ilt r3.rhoHi r35.rhoLo && ilt r35.rhoHi r4.rhoLo &&",
        "    ilt r4.rhoHi r6.rhoLo && ilt r6.rhoHi r8.rhoLo && ilt r8.rhoHi r12.rhoLo",
        "  | _ => false",
        "",
        "theorem ring_peak_and_gauss_law_saturation : checkPeakAndSat = true := by rfl",
        "",
        "-- Theorem 4: All 4 N_tau-scaling rows at beta = 3 certified and strictly decaying in N_tau",
        "def checkNtDecay : Bool :=",
        "  table2.all checkRingRow &&",
        "  match table2 with",
        "  | [n3, n4, n6, n8] =>",
        "    ilt n4.geClmHi n3.geClmLo && ilt n6.geClmHi n4.geClmLo && ilt n8.geClmHi n6.geClmLo &&",
        "    ilt n4.rhoHi n3.rhoLo && ilt n6.rhoHi n4.rhoLo && ilt n8.rhoHi n6.rhoLo",
        "  | _ => false",
        "",
        "theorem ring_nt_decay_certified : checkNtDecay = true := by rfl",
        "",
        "-- Theorem 5: All 8 dynamical 4D QCD heavy-quark electric concentration rows certified",
        "theorem table3_all_certified : table3.all checkQcdRow = true := by rfl",
        "",
        "-- Theorem 6: Strict large-N growth of Herbst rates c0, c1 across N = 3, 4, 6, 8",
        "def checkLargeN : Bool :=",
        "  match table3 with",
        "  | [_, r3, _, _, r4, _, r6, r8] =>",
        "    ilt r3.c0Lo r4.c0Lo && ilt r4.c0Lo r6.c0Lo && ilt r6.c0Lo r8.c0Lo &&",
        "    ilt r3.c1Lo r4.c1Lo && ilt r4.c1Lo r6.c1Lo && ilt r6.c1Lo r8.c1Lo",
        "  | _ => false",
        "",
        "theorem qcd_large_n_hq_concentration : checkLargeN = true := by rfl",
        "",
        "end YM69HeavyQuarkDiffusionCerts",
        "",
    ]

    lean_path = root / "lean" / "HeavyQuarkDiffusionCerts.lean"
    lean_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"WROTE {lean_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
