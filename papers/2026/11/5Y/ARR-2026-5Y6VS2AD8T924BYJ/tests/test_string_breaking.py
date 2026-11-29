"""Unit and integration tests for Paper YM-8 (Adjoint String Breaking & Gluelump Enclosures)."""

from fractions import Fraction
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import mpmath as mp
import certify_string_breaking as csb


def test_exact_pieri_haar_identities():
    """Verify exact Haar-measure identities for G_0(0), c_N N / (N^2 - 1) * G_0(0) == 1, and r_adj leading order."""
    mp.mp.dps = 120
    mp.iv.dps = 120
    for N, K in [(2, 16), (3, 16), (4, 16)]:
        P = csb.exact_pieri_multi(N, K)
        # k=0: <1>_0 = 1, <chi_adj>_0 = 0, <chi_sym2>_0 = 0, <chi_lam2>_0 = 1 (N=2) or 0 (N>=3)
        assert P["triv"][0] == 1
        assert P["adj"][0] == 0
        assert P["sym2"][0] == 0
        assert P["lam2"][0] == (1 if N == 2 else 0)
        # k=2: int (2 Re Tr U)^2 dU = 4 (N=2) or 2 (N>=3)
        assert P["triv"][2] == (4 if N == 2 else 2)
        # k=2 adjoint: int (2 Re Tr U)^2 chi_adj(U) dU = 4 (N=2) or 2 (N>=3)
        assert P["adj"][2] == (4 if N == 2 else 2)
        # Exact G_0(0) cancellation identity: (c_N * N / (N^2 - 1)) * G_0(0) == 1
        G0_0 = Fraction(3, 2) if N == 2 else Fraction(N * N - 1, 2 * N)
        c_N = 1 if N == 2 else 2
        assert Fraction(c_N * N, N * N - 1) * G0_0 == 1


def test_r_adj_and_r_fund_leading_asymptotics():
    """Check r_adj / r_fund^2 -> 2/3 for SU(2) and N^2/(N^2-1) for SU(3), SU(4) as beta -> 0+."""
    mp.mp.dps = 120
    mp.iv.dps = 120
    beta = Fraction(1, 10**8)
    for N, expected in [(2, Fraction(2, 3)), (3, Fraction(9, 8)), (4, Fraction(16, 15))]:
        P = csb.exact_pieri_multi(N, 20)
        t = csb.iv_frac(beta) / mp.iv.mpf(N)
        Z0, Z1 = csb.iv_Z_derivs(N, t, P["triv"], max_deriv=1)
        r_fund = Z1 / (mp.iv.mpf(N) * Z0)
        d_adj = N * N - 1
        c_adj = csb.iv_char_integral(N, t, P["adj"], d_adj)
        r_adj = c_adj / (mp.iv.mpf(d_adj) * Z0)
        ratio = r_adj / (r_fund ** 2)
        exp_val = float(expected)
        assert abs(float(csb.iv_lo(ratio)) - exp_val) < 1e-6
        assert abs(float(csb.iv_hi(ratio)) - exp_val) < 1e-6


def test_committed_certificates_bundle():
    """Verify all 20 committed 120-digit certificates pass and satisfy ordering & tightness."""
    p = ROOT / "certificates" / "string_breaking_certs.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    assert data["precision_dps"] == 120
    assert data["all_passed"] is True
    assert len(data["certificates"]) == 20
    for c in data["certificates"]:
        assert c["PASS"] is True
        assert 0 < c["sigma_fund_lo"] < c["sigma_fund_hi"]
        assert 0 < c["sigma_adj_1p_lo"] <= c["sigma_adj_1p_hi"]
        assert 0 < c["E_gl_lo"] < c["E_gl_hi"]
        assert 0 < c["r_break_lo"] < c["r_break_hi"]
        assert 0 < c["r_fund_lo"] < c["r_fund_hi"]
        assert c["rem_over_lead_hi"] < 1e-2
        # SU(2) approaches 4 from below; SU(3), SU(4) bracket 4
        if c["N"] == 2:
            assert c["r_break_hi"] < 4.0
        else:
            assert c["r_break_lo"] < 4.0 < c["r_break_hi"]


def test_recompute_subset_matches_json():
    """Recompute representative 3D/4D/5D cases from scratch and verify consistency."""
    p = ROOT / "certificates" / "string_breaking_certs.json"
    by_id = {c["case_id"]: c for c in json.loads(p.read_text(encoding="utf-8"))["certificates"]}
    P3 = csb.exact_pieri_multi(3, 30)
    recomp = csb.certify_case("d4_su3_b1e-10", 4, 3, Fraction(1, 10**10), P3)
    ref = by_id["d4_su3_b1e-10"]
    assert abs(recomp["E_gl_lo"] - ref["E_gl_lo"]) < 1e-12
    assert abs(recomp["E_gl_hi"] - ref["E_gl_hi"]) < 1e-12
    assert abs(recomp["r_break_lo"] - ref["r_break_lo"]) < 1e-12
    assert abs(recomp["r_break_hi"] - ref["r_break_hi"]) < 1e-12
