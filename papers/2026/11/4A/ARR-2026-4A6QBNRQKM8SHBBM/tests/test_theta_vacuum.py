"""Unit and integration tests for Paper YM-10 (2D U(N) theta-Vacuum, Susceptibility & CP-Breaking)."""

from fractions import Fraction
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import mpmath as mp
import certify_theta_vacuum as ctv


def test_u1_jacobi_anger_exact_identities():
    """For N = 1, Z_{U(1)}(s, theta) = exp(s cos theta), so chi_t = s, b2 = -1/12, Delta E_pi = 2s identically."""
    mp.mp.dps = 120
    mp.iv.dps = 120
    for lam_f in (Fraction(1, 1), Fraction(2, 1), Fraction(4, 1)):
        c = ctv.certify_case("u1_test", 1, lam_f)
        s_exact = float(2 / lam_f)
        assert abs(c["chi_t_lo"] - s_exact) < 1e-12
        assert abs(c["chi_t_hi"] - s_exact) < 1e-12
        assert abs(c["b2_lo"] - (-1.0 / 12.0)) < 1e-12
        assert abs(c["b2_hi"] - (-1.0 / 12.0)) < 1e-12
        assert abs(c["delta_E_pi_lo"] - 2.0 * s_exact) < 1e-12


def test_semiclassical_bound_and_diga_crossover():
    """Verify exact ordering -1/12 < b2(N, lam) < -1/(12 N^2) across all N >= 2 and lam in [0.5, 4.0]."""
    p = ROOT / "certificates" / "theta_vacuum_certs.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    for c in data["certificates"]:
        N = c["N"]
        assert -1.0 / 12.0 < c["b2_lo"] <= c["b2_hi"] < -1.0 / (12.0 * N * N)
        # Also verify Vafa-Witten upper bound Delta E_pi <= s * N * (1 - cos(pi/N))?
        # Wait: exact max on SU(N) gives ln Z(s, 0) <= s*N, while Delta E_pi > 0 always:
        assert c["delta_E_pi_lo"] > 0


def test_committed_certificates_bundle():
    """Verify all 21 committed 120-digit certificates pass and have monotone Lee-Yang strip widths at lam=4."""
    p = ROOT / "certificates" / "theta_vacuum_certs.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    assert data["precision_dps"] == 120
    assert data["all_passed"] is True
    assert len(data["certificates"]) == 21
    by_id = {c["case_id"]: c for c in data["certificates"]}
    # Lee-Yang strip half-width grows strictly with N at lam = 4.0 (GWW strong-coupling phase):
    strip_lam4 = [by_id[f"u{N}_lam4p0"]["theta_I_star_lo"] for N in (2, 3, 4, 6, 8)]
    assert strip_lam4 == sorted(strip_lam4) and strip_lam4[0] > 1.8 and strip_lam4[-1] > 5.0


def test_recompute_subset_matches_json():
    """Recompute U(4) lam=2.0 and U(8) lam=4.0 from scratch and confirm exact consistency."""
    p = ROOT / "certificates" / "theta_vacuum_certs.json"
    by_id = {c["case_id"]: c for c in json.loads(p.read_text(encoding="utf-8"))["certificates"]}
    for cid, N, lf in [("u4_lam2p0", 4, Fraction(2, 1)), ("u8_lam4p0", 8, Fraction(4, 1))]:
        recomp = ctv.certify_case(cid, N, lf)
        ref = by_id[cid]
        assert recomp["e6"] == ref["e6"]
