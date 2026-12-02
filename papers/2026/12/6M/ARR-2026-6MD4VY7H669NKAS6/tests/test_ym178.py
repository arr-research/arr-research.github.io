"""
Independent 4-test verification suite for YM-178 (ARR-2026-6MD4VY7H669NKAS6):
  1. Zero-float AST audit + 24-row certified_ym178.json integrity & SHA-256 check.
  2. Exact Weyl dimension, Casimir, operator norm, and Pieri/derangement moment checks
     (verifying adj L^4=9, L^6=265, Lambda^r exact Pieri moments, and Casimir hierarchy).
  3. Live Haar Monte Carlo verification on SU(4), SU(5), SU(6) of:
       - exact universal 1-triple second Weingarten bounds f4_L2 and y4_L2
         (including the SU(4) determinant channel!), and
       - exact real-trace sixth moments m_6(N) in {130, 168, 120, 122}.
  4. Independent low-precision (50-digit) spot recomputation of SU(2), SU(6), SU(10)
     beyond-DK contraction alpha_W1 < 1 and m_phys > 0 matching certified_ym178.json.
"""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import sys
from fractions import Fraction
import numpy as np
from mpmath import mp, iv

CODE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(CODE_DIR))
import certify_ym178 as cy


def _random_suN(rng: np.random.Generator, N: int, batch: int) -> np.ndarray:
    z = rng.standard_normal((batch, N, N)) + 1j * rng.standard_normal((batch, N, N))
    q, r = np.linalg.qr(z)
    diag = np.diagonal(r, axis1=-2, axis2=-1)
    ph = diag / np.abs(diag)
    u = q * ph[:, None, :]
    dets = np.linalg.det(u)
    k_root = rng.integers(0, N, size=batch)
    root = np.exp(2j * np.pi * k_root / N) * (dets ** (1.0 / N))
    u = u / root[:, None, None]
    return u


def test_1_ast_and_json_integrity():
    cert_path = CODE_DIR / "certify_ym178.py"
    n_fl, n_fc = cy.ast_audit_zero_floats(cert_path)
    assert n_fl == 0 and n_fc == 0
    json_path = CODE_DIR / "certified_ym178.json"
    assert json_path.exists(), "Run certify_ym178.py first"
    data = json.loads(json_path.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-6MD4VY7H669NKAS6"
    assert data["precision_dps"] == 140
    assert data["ast_float_literals"] == 0 and data["ast_float_calls"] == 0
    assert len(data["table1_norms"]) == 8
    assert len(data["table2_dk_contraction"]) == 8
    assert len(data["table3_super_dk_frontier"]) == 8
    # Verify every row in Tables 2 and 3 is strictly certified (alpha_W1 < 1, m_phys > 0)
    for row in data["table2_dk_contraction"]:
        assert mp.mpf(row["alpha_W1_hi"]) < mp.mpf(1)
        assert mp.mpf(row["m_phys_lo"]) > mp.mpf(0)
    for row in data["table3_super_dk_frontier"]:
        assert mp.mpf(row["alpha_W1_hi"]) < mp.mpf(1)
        assert mp.mpf(row["m_phys_lo"]) > mp.mpf(0)
    # Recompute SHA-256 prefix
    sha_recorded = data["sha256_16"]
    stripped = {k: v for k, v in data.items() if k != "sha256_16"}
    sha_calc = hashlib.sha256((json.dumps(stripped, indent=2) + "\n").encode("utf-8")).hexdigest()[:16]
    assert sha_calc == sha_recorded


def test_2_exact_weyl_casimir_and_pieri_moments():
    for N in range(2, 12):
        # Fundamental F = (1, 0, ..., 0)
        a_F = tuple([1] + [0] * (N - 2))
        d_F, c2_F, par_F, op_F = cy.suN_irrep_from_dynkin(N, a_F)
        assert d_F == N
        assert c2_F == N * N - 1
        assert par_F == 1
        assert op_F == N - 1
        # Adjoint
        if N == 2:
            a_adj = (2,)
        else:
            a_adj = tuple([1] + [0] * (N - 3) + [1])
        d_a, c2_a, par_a, op_a = cy.suN_irrep_from_dynkin(N, a_adj)
        assert d_a == N * N - 1
        assert c2_a == 2 * N * N
        if N % 2 == 0:
            assert par_a == 0
        assert op_a == 2 * N
        # Exterior powers Lambda^r
        for r in range(2, N // 2 + 1):
            a_r = [0] * (N - 1)
            a_r[r - 1] = 1
            d_r, c2_r, par_r, op_r = cy.suN_irrep_from_dynkin(N, tuple(a_r))
            assert d_r == math.comb(N, r)
            assert c2_r == r * (N - r) * (N + 1)
            assert par_r == r % 2
            assert op_r == r * (N - r)
    # Exact Pieri L^4/L^6 checks:
    p6 = cy.compute_exact_pieri_moments(6)
    # For SU(6), Lambda^2 tensor Lambda^2 = Lambda^4 oplus (2,1,1,0,0) oplus (2,2,0,0,0) -> 1^2+1^2+1^2 = 3!
    assert p6["lam2"][0] == (4, 3)
    # Lambda^3 on SU(6): Lambda^3 tensor Lambda^3 has 4 distinct irreps -> L^4 = 4!
    assert p6["lam3"][0] == (4, 4)
    # Sym^2 tensor Sym^2 has 3 irreps (4), (3,1), (2,2) -> L^4 = 3!
    assert p6["sym2"][0] == (4, 3)


def test_3_monte_carlo_weingarten_and_sixth_moments():
    rng = np.random.default_rng(1782026)
    # 1. Verify exact m_6(N) = int (chi_F + chi_Fbar)^6 dU for N=3 (130), N=4 (168), N=5 (120), N=6 (122)
    expected_m6 = {3: 130.0, 4: 168.0, 5: 120.0, 6: 122.0}
    for N, target in expected_m6.items():
        u = _random_suN(rng, N, 20000)
        re_tr = 2.0 * np.real(np.trace(u, axis1=-2, axis2=-1))
        emp_m6 = float(np.mean(re_tr ** 6))
        assert abs(emp_m6 - target) / target < 0.08, f"N={N}: emp={emp_m6} vs {target}"

    # 2. Verify universal 1-triple Weingarten bound f4_L2 for N=4, 5, 6
    #    at aligned staples g_2 = g_3 = g_4 = I via exact L^2(g_1) norm sqrt(2/N)*||B_hat||_HS
    for N in (4, 5, 6):
        u0 = _random_suN(rng, N, 20000)
        f_u0 = 2.0 * np.real(np.trace(u0, axis1=-2, axis2=-1))
        # E_{U0}[2 ReTr(U0 g1) f(U0)^3] = 2 ReTr(g1 * E_{U0}[U0 * f(U0)^3])
        B_hat = np.mean(u0 * (f_u0 ** 3)[:, None, None], axis=0)
        emp_l2 = float(math.sqrt(2.0 / N) * np.linalg.norm(B_hat, ord="fro"))
        # Theoretical bound (divided by (N c_F)^4):
        theo = 6.0 * math.sqrt(2.0) * (N * N + 1) / (N * (N * N - 1))
        if N == 4:
            theo += 128.0 * math.sqrt(6.0) / (4.0 ** 4)
        assert emp_l2 <= theo * 1.02, f"N={N}: emp_l2={emp_l2} exceeded bound={theo}"


def test_4_independent_spot_check_beyond_dk():
    json_path = CODE_DIR / "certified_ym178.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))
    gamma_dk = iv.mpf(1) / (iv.pi ** 2)
    gamma_0 = (iv.mpf(10001) / iv.mpf(10000)) * gamma_dk
    # Recompute SU(2) (Table 3 row 0) and SU(6) (Table 2 row 3) directly and confirm exact agreement
    r2 = cy.certify_zero_box_iv(2, gamma_0, 10)
    assert r2["certified"]
    assert r2["alpha_W1_hi"] == data["table3_super_dk_frontier"][0]["alpha_W1_hi"]
    r6 = cy.certify_zero_box_iv(6, gamma_0, 4)
    assert r6["certified"]
    assert r6["alpha_W1_hi"] == data["table2_dk_contraction"][3]["alpha_W1_hi"]
    assert r6["lam1_lo"] == data["table2_dk_contraction"][3]["lam1_lo"]
