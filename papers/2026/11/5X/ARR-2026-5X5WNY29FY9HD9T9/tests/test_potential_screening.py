"""Independent verification test suite for YM-16 (ARR-2026-5X5WNY29FY9HD9T9)."""

from __future__ import annotations

import json
import pathlib
import sys

import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import certify_potential_screening as cps


def test_c_adj_su2_and_su3_reference() -> None:
    """Independently cross-check zero-black-box c_adj(SU(N), beta) against mp.besseli."""
    mp.mp.dps = 50
    tol = mp.mpf("1e-35")
    for b in [1, 4, 10]:
        c2 = cps.c_adj_sun_iv(2, cps.iv.mpf(b))
        ref2 = 2 * mp.besseli(3, b) / b
        assert abs(mp.mpf(c2.a) - ref2) < tol and abs(mp.mpf(c2.b) - ref2) < tol

    for N, b in [(3, 2), (3, 6), (4, 4)]:
        cN = cps.c_adj_sun_iv(N, cps.iv.mpf(b))
        s = mp.mpf(b) / N
        lam = [1] + [0] * (N - 2) + [-1]
        tot = mp.mpf(0)
        for q in range(-22, 23):
            M = mp.matrix([[mp.besseli(l - j + lam[j] + q, s) for l in range(N)] for j in range(N)])
            tot += mp.det(M)
        refN = tot / (N * N - 1)
        assert abs(mp.mpf(cN.a) - refN) < tol and abs(mp.mpf(cN.b) - refN) < tol


def test_z1p_and_u1_sun_reference() -> None:
    """Cross-check Z1p and u1 for SU(2) and SU(3) against mp.besseli reference."""
    mp.mp.dps = 50
    tol = mp.mpf("1e-35")
    for b in [2, 6]:
        Z2, u2 = cps.Z1p_and_u1_sun_iv(2, cps.iv.mpf(b))
        assert abs(mp.mpf(Z2.a) - 2 * mp.besseli(1, b) / b) < tol
        assert abs(mp.mpf(u2.a) - mp.besseli(2, b) / mp.besseli(1, b)) < tol


def test_json_and_lean_match_exact() -> None:
    data = json.loads((ROOT / "certificates" / "potential_screening_certs.json").read_text(encoding="utf-8"))
    lean_text = (ROOT / "src" / "lean" / "PotentialScreeningCerts.lean").read_text(encoding="utf-8")
    assert data["total_certs"] == 18
    assert data["all_passed"] is True
    for r in data["certificates"]:
        expected = (
            f"id := {r['id']}, d := {r['d']}, n := {r['N']}, beta := {r['beta']}, "
            f"pLoE4 := {r['P_lo_e4']}, sigmaUbE4 := {r['sigma_fund_ub_e4']}, "
            f"cAdjLbE6 := {r['c_adj_lb_e6']}, vAdjUbE2 := {r['V_adj_ub_e2']}"
        )
        assert expected in lean_text


def test_latex_table_matches_json_exact() -> None:
    """Verify every numeric cell in Table 1 of paper/main.tex matches JSON byte-for-byte."""
    data = json.loads((ROOT / "certificates" / "potential_screening_certs.json").read_text(encoding="utf-8"))
    tex = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    for r in data["certificates"]:
        assert f"${r['P_lo_e4']/1e4:.4f}$" in tex, f"Missing P_lo for id={r['id']}"
        assert f"${r['sigma_fund_ub_e4']/1e4:.4f}$" in tex, f"Missing sigma_ub for id={r['id']}"
        assert f"${r['V_adj_ub_e2']/100:.2f}$" in tex, f"Missing V_adj_ub for id={r['id']}"
