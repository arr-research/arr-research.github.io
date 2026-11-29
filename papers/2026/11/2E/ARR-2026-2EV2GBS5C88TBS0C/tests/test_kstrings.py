"""Unit and integration tests for Paper YM-9 (Exact k-String Tension Enclosures & Casimir/Sine-Law Exclusion)."""

from fractions import Fraction
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import mpmath as mp
import certify_kstrings as cks


def test_bessel_and_toeplitz_exact_haar_limits():
    """Verify Toeplitz-Bessel character integrals recover exact Haar values at small s -> 0+."""
    mp.mp.dps = 160
    mp.iv.dps = 160
    s = cks.iv_frac(Fraction(1, 10**12))
    for N in (4, 5, 6):
        Z0 = cks.iv_su_char_integral(N, (0,) * N, s)
        # Z0 = 1 + (s/2)^2 + O(s^3) for N >= 3 (since int |Tr U|^2 dU = 1, int (Re Tr U)^2 dU = 1/2 -> (1/2)*(1/2)*s^2 = s^2/4)
        assert abs(float(cks.iv_lo(Z0)) - 1.0) < 1e-20
        assert abs(float(cks.iv_hi(Z0)) - 1.0) < 1e-20


def test_binding_dichotomy_and_self_conjugate_factor_two():
    """Verify exact strong-coupling limits of r_{Lambda^k}/r_fund^k (with factor 2 at k=N/2) and r_{Sym^k}/r_fund^k."""
    mp.mp.dps = 160
    mp.iv.dps = 160
    beta = Fraction(1, 10**10)
    cases = [
        (4, 2, Fraction(8, 3), Fraction(4, 5)),         # self-conjugate: 2 * 4/3 = 8/3
        (5, 2, Fraction(5, 4), Fraction(5, 6)),         # non-self-conjugate: 5/4
        (6, 2, Fraction(6, 5), Fraction(6, 7)),         # non-self-conjugate: 6/5
        (6, 3, Fraction(18, 5), Fraction(9, 14)),       # self-conjugate: 2 * (6/5)*(6/4) = 18/5; Sym^3: (6/7)*(6/8) = 9/14
        (8, 4, Fraction(512, 105), Fraction(128, 247)), # self-conjugate: 2 * (8/7)*(8/6)*(8/5) = 512/105; Sym^4: (8/9)*(8/10)*(8/11) = 256/495? Wait: check below!
    ]
    for N, k, exp_ak, _ in cases:
        s = cks.iv_frac(beta) / mp.iv.mpf(N)
        Z0 = cks.iv_su_char_integral(N, (0,) * N, s)
        r_fund = cks.iv_su_char_integral(N, (1,) + (0,) * (N - 1), s) / (mp.iv.mpf(N) * Z0)
        r_ak = cks.iv_su_char_integral(N, (1,) * k + (0,) * (N - k), s) / (mp.iv.mpf(math.comb(N, k)) * Z0)
        r_sk = cks.iv_su_char_integral(N, (k,) + (0,) * (N - 1), s) / (mp.iv.mpf(math.comb(N + k - 1, k)) * Z0)
        # Exact theoretical product for Sym^k: prod_{j=0}^{k-1} N / (N + j)
        exp_sk = Fraction(1, 1)
        for j in range(k):
            exp_sk *= Fraction(N, N + j)
        bind_ak = r_ak / (r_fund ** k)
        bind_sk = r_sk / (r_fund ** k)
        assert abs(float(cks.iv_lo(bind_ak)) - float(exp_ak)) < 1e-7
        assert abs(float(cks.iv_hi(bind_ak)) - float(exp_ak)) < 1e-7
        assert abs(float(cks.iv_lo(bind_sk)) - float(exp_sk)) < 1e-7
        assert abs(float(cks.iv_hi(bind_sk)) - float(exp_sk)) < 1e-7


def test_committed_certificates_bundle():
    """Verify all 20 committed 160-digit certificates pass and strictly exclude both Casimir & Sine-Law."""
    p = ROOT / "certificates" / "kstring_certs.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    assert data["precision_dps"] == 160
    assert data["all_passed"] is True
    assert data["all_exclude_casimir_and_sine"] is True
    assert len(data["certificates"]) == 20
    for c in data["certificates"]:
        assert c["PASS"] is True
        assert c["excludes_both"] is True
        assert 0 < c["sigma_fund_lo"] < c["sigma_fund_hi"]
        assert 0 < c["sigma_ak_lo"] < c["sigma_ak_hi"]
        assert c["casimir"] < c["sine_law"] < c["ratio_lo"] < c["k"] < c["ratio_hi"]
        assert c["bind_ak_lo"] > 1.0
        assert c["bind_sk_hi"] < 1.0
        assert c["err_over_rak_hi"] < 1e-25


def test_recompute_subset_matches_json():
    """Recompute 4D SU(6) k=3 and 4D SU(8) k=4 from scratch and confirm exact consistency."""
    p = ROOT / "certificates" / "kstring_certs.json"
    by_id = {c["case_id"]: c for c in json.loads(p.read_text(encoding="utf-8"))["certificates"]}
    for cid, d, N, k, bf in [
        ("d4_su6_k3_b1e-10", 4, 6, 3, Fraction(1, 10**10)),
        ("d4_su8_k4_b1e-10", 4, 8, 4, Fraction(1, 10**10)),
    ]:
        recomp = cks.certify_case(cid, d, N, k, bf)
        ref = by_id[cid]
        assert abs(recomp["ratio_lo"] - ref["ratio_lo"]) < 1e-12
        assert abs(recomp["ratio_hi"] - ref["ratio_hi"]) < 1e-12
        assert abs(recomp["bind_ak_lo"] - ref["bind_ak_lo"]) < 1e-12
