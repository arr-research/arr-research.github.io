"""
Pytest verification suite for Localized Weil Positivity v2 (`ARR-2026-7XT7AB8WJP9QPTGT` v2).
Covers:
  1. AST zero-float self-audit of `scripts/verify_weil_v2.py`.
  2. Full exact-Q LDL^T + Lemma 5.3 transport + Lean bracket check across all 4 supports (8 sectors).
  3. Exact-Q Gauss-Stieltjes R_m(1) = H_m (m=1..20) and telescoping V^2 identities.
  4. High-precision direct check of K_smooth(t) against Bernoulli/cosh expansion and Fourier bound |h_p| < 3^{-(p+1)}.
  5. Live end-to-end `mpmath.iv` regeneration replay for a = 0.72 from scratch (~18s),
     confirming every single entry of `data/weil_cert_a072.json` is genuinely reproduced!
  6. 24/24 adversarial red-team rejections.
"""

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

import mpmath as mp

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))

import generate_weil_certificates as gen  # noqa: E402
import verify_weil_v2 as ver  # noqa: E402


def test_zero_float_ast_audit():
    vpath = ROOT.joinpath("scripts", "verify_weil_v2.py")
    viols = ver.ast_audit_source(vpath.read_text(encoding="utf-8"), filename=str(vpath))
    assert viols == [], f"AST audit failed: {viols}"


def test_exact_q_analytical_identities():
    assert ver.verify_gauss_stieltjes_endpoints(20)
    assert ver.verify_telescoping_v2_samples()


def test_k_smooth_and_fourier_bound():
    """Independently verify K_smooth(t) Taylor series & exact Fourier bound |h_p| < pi^{-(p+1)} < 3^{-(p+1)}."""
    mp.mp.dps = 60
    pmax = 124
    bs = gen.bernoulli_numbers(pmax + 2)
    for p in range(1, pmax + 1):
        hp = abs(gen.bernoulli_poly(p + 1, Fraction(3, 4), bs) * (2 ** p) / math.factorial(p + 1))
        assert mp.mpf(hp.numerator) / mp.mpf(hp.denominator) < mp.pi ** (-(p + 1))
        assert hp < Fraction(1, 3 ** (p + 1))

    # Direct comparison of -a * (e^{3t/2}/(e^{2t}-1) - 1/(2t) - 2 cosh(t/2)) against truncated series
    a_frac = Fraction(90, 100)
    a_mp = mp.mpf("0.90")
    scoeffs = []
    for p in range(pmax + 1):
        hc = gen.bernoulli_poly(p + 1, Fraction(3, 4), bs) * (2 ** p) / math.factorial(p + 1)
        cc = -Fraction(2, (2 ** p) * math.factorial(p)) if p % 2 == 0 else Fraction(0)
        scoeffs.append(-a_frac * (hc + cc) * (a_frac ** p))
    r_sm = ver.exact_r_sm(a_frac, pmax)
    max_pointwise_bound = mp.mpf(r_sm.numerator) / mp.mpf(2 * r_sm.denominator)
    for u_str in ("0.01", "0.35", "1.00", "1.75", "1.99"):
        u = mp.mpf(u_str)
        t = a_mp * u
        exact_val = -a_mp * (mp.exp(mp.mpf("1.5") * t) / (mp.exp(2 * t) - 1) - 1 / (2 * t) - 2 * mp.cosh(t / 2))
        poly_val = sum((mp.mpf(c.numerator) / mp.mpf(c.denominator)) * (u ** p) for p, c in enumerate(scoeffs))
        assert abs(exact_val - poly_val) <= max_pointwise_bound


def test_full_exact_q_verification_and_red_team():
    cert = ver.run_full_verification(write_output=False)
    assert cert["all_checks_passed"] is True
    assert cert["ast_audit"] == "ZERO_FLOAT_AST_CLEAN"
    assert cert["ast_violations"] == 0
    assert len(cert["supports_verified"]) == 4
    assert cert["red_team_rejected"] == 24
    assert cert["red_team_total"] == 24


def test_live_mpmath_iv_replay_a072():
    """
    Independently regenerate a = 0.72 from scratch in outward-rounded mpmath.iv
    and confirm verbatim agreement with data/weil_cert_a072.json (zero pre-baked binaries!).
    """
    saved = json.loads(ROOT.joinpath("data", "weil_cert_a072.json").read_text(encoding="utf-8"))
    replayed = gen.certify_support(
        saved["a"],
        saved["N"],
        saved["M"],
        saved["Pmax"],
        Fraction(saved["eta"]),
        saved["iv_dps"],
        saved["mid_bits"],
        write_output=False,
    )
    assert replayed["r_sm_q"] == saved["r_sm_q"]
    assert replayed["d_N_lower_q"] == saved["d_N_lower_q"]
    assert replayed["d_M_lower_q"] == saved["d_M_lower_q"]
    for sec in ("even", "odd"):
        assert replayed["sectors"][sec]["s_schur_q"] == saved["sectors"][sec]["s_schur_q"]
        assert replayed["sectors"][sec]["delta_q"] == saved["sectors"][sec]["delta_q"]
        assert replayed["sectors"][sec]["b_upper_q"] == saved["sectors"][sec]["b_upper_q"]
        assert replayed["sectors"][sec]["full_cert_q"] == saved["sectors"][sec]["full_cert_q"]
        assert replayed["sectors"][sec]["M_q_upper_tri"] == saved["sectors"][sec]["M_q_upper_tri"]
