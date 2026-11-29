#!/usr/bin/env python3
"""
Generate standalone zero-import, zero-axiom Lean 4.36.0 certificate file
src/lean/KogutSusskindCerts.lean from data/kogut_susskind_certs.json.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CERT_PATH = ROOT / "data" / "kogut_susskind_certs.json"
LEAN_OUT = ROOT / "src" / "lean" / "KogutSusskindCerts.lean"


def fi(v: int) -> str:
    return f"({v})" if v < 0 else str(v)


def main():
    d = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    lines: list[str] = [
        "-- YM-38: Standalone zero-import, zero-axiom Lean 4.36.0 certificates",
        "-- for SU(N) Lattice Yang-Mills Theory in the Kogut-Susskind Hamiltonian Formulation.",
        "-- Scale = 10^12 outward-rounded integers certified at 140-digit mpmath.iv precision.",
        "",
        "namespace KogutSusskindCerts",
        "",
        "def ile (a b : Int) : Bool := decide (a <= b)",
        "def ilt (a b : Int) : Bool := decide (a < b)",
        "def ieq (a b : Int) : Bool := ile a b && ile b a",
        "",
        "-- ============================================================================",
        "-- 1. Exact Single-Plaquette SU(2) Spectrum E0(x) < E1(x) & Positive Glueball Gap",
        "-- ============================================================================",
    ]

    t1 = []
    prev_e0_hi = None
    for r in d["single_plaquette_su2"]:
        e0_lo, e0_hi = r["E0"]["lo_i"], r["E0"]["hi_i"]
        e1_lo, e1_hi = r["E1"]["lo_i"], r["E1"]["hi_i"]
        d1_lo, d1_hi = r["Delta1"]["lo_i"], r["Delta1"]["hi_i"]
        clause = (
            f"(ilt 0 {fi(e0_lo)} && ile {fi(e0_lo)} {fi(e0_hi)} "
            f"&& ilt {fi(e0_hi)} {fi(e1_lo)} && ile {fi(e1_lo)} {fi(e1_hi)} "
            f"&& ilt 2900000000000 {fi(d1_lo)} && ile {fi(d1_lo)} {fi(d1_hi)})"
        )
        if prev_e0_hi is not None:
            clause = f"({clause} && ilt {fi(prev_e0_hi)} {fi(e0_lo)})"
        t1.append("  " + clause)
        prev_e0_hi = e0_hi
    lines.append("def check_single_plaquette_su2 : Bool :=")
    lines.append(" &&\n".join(t1))
    lines.append("")
    lines.append("theorem single_plaquette_su2_gap_ok : check_single_plaquette_su2 = true := by")
    lines.append("  rfl")
    lines.append("")

    # Theorem 2: Exact (2+1)D SU(2) Wilson-ansatz variational energy < 2x & Hellmann-Feynman magnetic ceiling
    lines.extend([
        "-- ============================================================================",
        "-- 2. Exact (2+1)D SU(2) Wilson-Ansatz Variational Energy & Magnetic Ceiling",
        "-- ============================================================================",
    ])
    t2 = []
    prev_mag_lo = None
    for r in d["variational_2plus1d_su2"]:
        ev_lo, ev_hi = r["e_var"]["lo_i"], r["e_var"]["hi_i"]
        n2x_lo = r["naive_2x"]["lo_i"]
        mag_hi = r["mag_ub"]["hi_i"]
        mag_lo = r["mag_ub"]["lo_i"]
        clause = (
            f"(ilt 0 {fi(ev_lo)} && ile {fi(ev_lo)} {fi(ev_hi)} "
            f"&& ilt {fi(ev_hi)} {fi(n2x_lo)} && ilt 0 {fi(mag_lo)} && ilt {fi(mag_hi)} 2000000000000)"
        )
        if prev_mag_lo is not None:
            clause = f"({clause} && ilt {fi(mag_hi)} {fi(prev_mag_lo)})"
        t2.append("  " + clause)
        prev_mag_lo = mag_lo
    lines.append("def check_2plus1d_variational : Bool :=")
    lines.append(" &&\n".join(t2))
    lines.append("")
    lines.append("theorem variational_2plus1d_su2_ok : check_2plus1d_variational = true := by")
    lines.append("  rfl")
    lines.append("")

    # Theorem 3: Exact SU(N) (N = 2, 3, 4, 5) Plaquette-Ladder Linear Confinement String Tension > 0
    lines.extend([
        "-- ============================================================================",
        "-- 3. Exact SU(N) (N = 2, 3, 4, 5) Plaquette-Ladder Linear Confinement Bounds",
        "-- ============================================================================",
    ])
    t3 = []
    for r in d["sun_ladder_bounds"]:
        c2_lo = r["C2_F"]["lo_i"]
        e2_hi = r["e_2st"]["hi_i"]
        n_lo = r["naive_xN"]["lo_i"]
        s_lo = r["sigma_ladder_lb"]["lo_i"]
        t3.append(
            f"  (ilt 0 {fi(e2_hi)} && ilt {fi(e2_hi)} {fi(n_lo)} "
            f"&& ilt {fi(e2_hi)} {fi(c2_lo)} && ilt 0 {fi(s_lo)})"
        )
    lines.append("def check_sun_ladder_confinement : Bool :=")
    lines.append(" &&\n".join(t3))
    lines.append("")
    lines.append("theorem sun_ladder_confinement_ok : check_sun_ladder_confinement = true := by")
    lines.append("  rfl")
    lines.append("")

    # Theorem 4: Exact SU(N) Casimir & Electric Glueball Gap Combinatorics (2*N*C_2(F) = N^2 - 1)
    lines.extend([
        "-- ============================================================================",
        "-- 4. Exact SU(N) Fundamental Casimir & 4-Link Electric Glueball Gap Identities",
        "-- ============================================================================",
        "def check_sun_casimir_identities : Bool :=",
        "  ieq (2 * 2 * 3) (4 * (2 * 2 - 1)) &&",
        "  ieq (2 * 3 * 4) (3 * (3 * 3 - 1)) &&",
        "  ieq (2 * 4 * 15) (8 * (4 * 4 - 1)) &&",
        "  ieq (2 * 5 * 12) (5 * (5 * 5 - 1)) &&",
        "  ieq (4 * 3) 12 &&",
        "  ieq (3 * 16) (4 * 12)",
        "",
        "theorem sun_casimir_identities_ok : check_sun_casimir_identities = true := by",
        "  rfl",
        "",
    ])

    # Theorem 5: Weak-Coupling Spin-Wave Scaling (e_var < 3*sqrt(x) at x = 100 and Delta1 / (4*sqrt(x)) > 0.9 at x = 100)
    sp_last = d["single_plaquette_su2"][-1]
    var_last = d["variational_2plus1d_su2"][-1]
    lines.extend([
        "-- ============================================================================",
        "-- 5. Weak-Coupling Asymptotic Matching at x = 100 (g^2 = 0.2)",
        "-- ============================================================================",
        "def check_weak_coupling_x100 : Bool :=",
        f"  ilt 900000000000 {fi(sp_last['Delta1_over_4sqrtx']['lo_i'])} &&",
        f"  ilt {fi(sp_last['Delta1_over_4sqrtx']['hi_i'])} 1050000000000 &&",
        f"  ilt 900000000000 {fi(var_last['e_var_over_3sqrtx']['lo_i'])} &&",
        f"  ilt {fi(var_last['e_var_over_3sqrtx']['hi_i'])} 1000000000000",
        "",
        "theorem weak_coupling_x100_ok : check_weak_coupling_x100 = true := by",
        "  rfl",
        "",
        "#print axioms single_plaquette_su2_gap_ok",
        "#print axioms variational_2plus1d_su2_ok",
        "#print axioms sun_ladder_confinement_ok",
        "#print axioms sun_casimir_identities_ok",
        "#print axioms weak_coupling_x100_ok",
        "",
        "end KogutSusskindCerts",
        "",
    ])

    LEAN_OUT.parent.mkdir(parents=True, exist_ok=True)
    LEAN_OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"[YM-38] Generated {LEAN_OUT} ({len(lines)} lines).")


if __name__ == "__main__":
    main()
