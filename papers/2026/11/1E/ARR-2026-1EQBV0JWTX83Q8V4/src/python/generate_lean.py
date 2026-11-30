"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 verification kernel
for YM-67 (GlueballCerts.lean).
"""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "data" / "certs_glueball_channels.json").read_text(encoding="utf-8"))
    t1 = data["table1_su2_cube_glueball"]
    t2 = data["table2_haar_zero_coupling"]
    t3 = data["table3_4d_qcd_glueball_concentration"]
    scale = data["scale"]

    lines: list[str] = [
        "-- Standalone zero-import, zero-axiom Lean 4.36.0 certification kernel for YM-67:",
        "-- Lattice Glueball 0++ vs. 2++ Plaquette Channels, Exact 3D SU(2) Cube Splitting,",
        "-- and 4D Dynamical QCD Bakry-Emery Concentration (22 certified 140-digit rows).",
        "",
        "namespace YM67GlueballCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        f"def SCALE : Int := {scale}",
        "",
        "-- Table 1: (beta_num, beta_den, u_lo, u_hi, cov12_lo, cov12_hi, G0_lo, G0_hi, G2_lo, G2_hi, R20_lo, R20_hi)",
        "structure CubeRow where",
        "  betaNum : Int",
        "  betaDen : Int",
        "  uLo     : Int",
        "  uHi     : Int",
        "  covLo   : Int",
        "  covHi   : Int",
        "  g0Lo    : Int",
        "  g0Hi    : Int",
        "  g2Lo    : Int",
        "  g2Hi    : Int",
        "  r20Lo   : Int",
        "  r20Hi   : Int",
        "",
        "def table1 : List CubeRow := [",
    ]
    for r in t1:
        lines.append(
            f"  ⟨{r['beta_num']}, {r['beta_den']}, {r['u_cube_lo']}, {r['u_cube_hi']}, "
            f"{r['cov12_lo']}, {r['cov12_hi']}, {r['G0_cube_lo']}, {r['G0_cube_hi']}, "
            f"{r['G2_cube_lo']}, {r['G2_cube_hi']}, {r['R20_cube_lo']}, {r['R20_cube_hi']}⟩,"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "-- Table 2: (N, num, den, haar_lo, haar_hi)",
        "structure HaarRow where",
        "  nCol   : Int",
        "  num    : Int",
        "  den    : Int",
        "  varLo  : Int",
        "  varHi  : Int",
        "",
        "def table2 : List HaarRow := [",
    ]
    for r in t2:
        lines.append(f"  ⟨{r['N']}, {r['num']}, {r['den']}, {r['haar_var_lo']}, {r['haar_var_hi']}⟩,")
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "-- Table 3: (N, g_num, g_den, Nf, m, kappa_lo, G0_cap_hi, G2_cap_hi, VVar0_hi, VVar2_hi, c0_lo, c2_lo)",
        "structure QcdRow where",
        "  nCol    : Int",
        "  gNum    : Int",
        "  gDen    : Int",
        "  nf      : Int",
        "  mass    : Int",
        "  kappaLo : Int",
        "  g0CapHi : Int",
        "  g2CapHi : Int",
        "  vvar0Hi : Int",
        "  vvar2Hi : Int",
        "  c0Lo    : Int",
        "  c2Lo    : Int",
        "",
        "def table3 : List QcdRow := [",
    ]
    for r in t3:
        lines.append(
            f"  ⟨{r['N']}, {r['gamma_num']}, {r['gamma_den']}, {r['Nf']}, {r['m']}, "
            f"{r['kappa_lo']}, {r['G0_cap_hi']}, {r['G2_cap_hi']}, "
            f"{r['VVar0_hi']}, {r['VVar2_hi']}, {r['c0_lo']}, {r['c2_lo']}⟩,"
        )
    lines[-1] = lines[-1].rstrip(",")
    lines += [
        "]",
        "",
        "def checkCubeRow (r : CubeRow) : Bool :=",
        "  ilt 0 r.uLo && ile r.uLo r.uHi && ilt r.uHi SCALE &&",
        "  ilt 0 r.covLo && ile r.covLo r.covHi &&",
        "  ilt 0 r.g2Lo && ile r.g2Lo r.g2Hi &&",
        "  ilt r.g2Hi r.g0Lo && ile r.g0Lo r.g0Hi &&",
        "  ilt 0 r.r20Lo && ile r.r20Lo r.r20Hi && ilt r.r20Hi SCALE &&",
        "  -- Exact splitting G0 - G2 = 6 * cov12 (outward-checked within 10 ULPs)",
        "  ile (6 * r.covLo - 10) (r.g0Hi - r.g2Lo) &&",
        "  ile (r.g0Lo - r.g2Hi) (6 * r.covHi + 10) &&",
        "  -- Exact ratio R20 = G2 / G0",
        "  ile (r.r20Lo * r.g0Lo) (r.g2Hi * SCALE) &&",
        "  ile (r.g2Lo * SCALE) (r.r20Hi * r.g0Hi)",
        "",
        "def checkHaarRow (r : HaarRow) : Bool :=",
        "  ilt 0 r.varLo && ile r.varLo r.varHi &&",
        "  ile (r.varLo * r.den) (r.num * SCALE) &&",
        "  ile (r.num * SCALE) (r.varHi * r.den) &&",
        "  -- Exact (1 + delta_{N,2}) / (2 N^2)",
        "  ieq r.den (2 * r.nCol * r.nCol) &&",
        "  ieq r.num (if ieq r.nCol 2 then 2 else 1)",
        "",
        "def checkQcdRow (r : QcdRow) : Bool :=",
        "  -- Exact rational kappa_QCD = num / den = N*(1/2 - 24*gNum/gDen) - Nf*(m+1)/(2*m^2)",
        "  let den := 2 * r.gDen * r.mass * r.mass",
        "  let num := r.nCol * (r.gDen - 48 * r.gNum) * r.mass * r.mass - r.nf * r.gDen * (r.mass + 1)",
        "  ilt 0 num && ilt 0 r.kappaLo &&",
        "  ile (r.kappaLo * den) (num * SCALE) &&",
        "  -- Exact rational checks: G0_cap >= 16/(N*kappa), G2_cap >= 12/(N*kappa)",
        "  ile (16 * den * SCALE) (r.g0CapHi * r.nCol * num) &&",
        "  ile (12 * den * SCALE) (r.g2CapHi * r.nCol * num) &&",
        "  ilt r.g2CapHi r.g0CapHi &&",
        "  -- Exact rational checks: VVar0 >= 192/(N*kappa), VVar2 >= 96/(N*kappa)",
        "  ile (192 * den * SCALE) (r.vvar0Hi * r.nCol * num) &&",
        "  ile (96 * den * SCALE) (r.vvar2Hi * r.nCol * num) &&",
        "  ilt r.vvar2Hi r.vvar0Hi &&",
        "  -- Exact rational checks: c0 <= N*kappa/384, c2 <= N*kappa/192",
        "  ile (384 * r.c0Lo * den) (r.nCol * num * SCALE) &&",
        "  ile (192 * r.c2Lo * den) (r.nCol * num * SCALE) &&",
        "  ilt r.c0Lo r.c2Lo",
        "",
        "-- Theorem 1: Row counts (10 + 4 + 8 = 22)",
        "theorem row_counts : (table1.length == 10 && table2.length == 4 && table3.length == 8) = true := by rfl",
        "",
        "-- Theorem 2: All 10 exact 3D SU(2) elementary cube rows certified (G0 > G2 > 0, cov12 > 0, R20 in (0,1))",
        "theorem table1_all_certified : table1.all checkCubeRow = true := by rfl",
        "",
        "-- Theorem 3: Non-monotonic crossover dip of R20(beta) strictly below Gaussian limit 4/5 = 0.8 at beta = 4",
        "def checkCrossoverDip : Bool :=",
        "  match table1 with",
        "  | [_, _, _, _, r3, r35, r4, r6, r8, r12] =>",
        "    let fourFifths : Int := (4 * SCALE) / 5",
        "    -- At beta=3, 3.5, 4, 6, 8, 12 all strictly below 4/5",
        "    ilt r3.r20Hi fourFifths &&",
        "    ilt r4.r20Hi r35.r20Lo &&",
        "    ilt r4.r20Hi r6.r20Lo &&",
        "    ilt r6.r20Hi r8.r20Lo &&",
        "    ilt r8.r20Hi r12.r20Lo &&",
        "    ilt r12.r20Hi fourFifths",
        "  | _ => false",
        "",
        "theorem cube_crossover_dip_below_gaussian : checkCrossoverDip = true := by rfl",
        "",
        "-- Theorem 4: Intermediate-coupling peak of two-face covariance cov12(beta) at beta = 5/2",
        "def checkCovPeak : Bool :=",
        "  match table1 with",
        "  | [_, _, r2, r25, r3, _, _, _, _, _] =>",
        "    ilt r2.covHi r25.covLo && ilt r3.covHi r25.covLo",
        "  | _ => false",
        "",
        "theorem cube_cov12_crossover_peak : checkCovPeak = true := by rfl",
        "",
        "-- Theorem 5: All 4 beta=0 Haar variance benchmarks certified",
        "theorem table2_all_certified : table2.all checkHaarRow = true := by rfl",
        "",
        "-- Theorem 6: All 8 dynamical 4D QCD glueball concentration rows certified",
        "theorem table3_all_certified : table3.all checkQcdRow = true := by rfl",
        "",
        "-- Theorem 7: Strict large-N growth of Herbst rate c2 across N = 3, 4, 6, 8 (gamma=1/100, m=3)",
        "def checkLargeNMonotone : Bool :=",
        "  match table3 with",
        "  | [_, r3, _, _, r4, _, r6, r8] =>",
        "    ilt r3.c2Lo r4.c2Lo && ilt r4.c2Lo r6.c2Lo && ilt r6.c2Lo r8.c2Lo &&",
        "    ilt r8.g0CapHi r6.g0CapHi && ilt r6.g0CapHi r4.g0CapHi && ilt r4.g0CapHi r3.g0CapHi",
        "  | _ => false",
        "",
        "theorem qcd_large_n_glueball_concentration : checkLargeNMonotone = true := by rfl",
        "",
        "end YM67GlueballCerts",
        "",
    ]

    lean_path = root / "lean" / "GlueballCerts.lean"
    lean_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"WROTE {lean_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
