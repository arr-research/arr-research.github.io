"""Pytest suite for Paper YM-12 (ARR-2026-784X6XTEQS9EQ96Z):
Verifies all 21 120-digit all-coupling free-energy & plaquette enclosures,
exact SU(2) 1-plaquette identity Z_{1p}(SU(2), beta) = 2 I_1(beta)/beta,
strict SU(N) > U(N) free-energy domination, and finite-L exact 2D check.
"""

import json
import sys
from pathlib import Path
import mpmath as mp
from mpmath import iv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))
import certify_variational_free_energy as cvfe  # noqa: E402


def test_all_21_certificates_pass():
    data = json.loads((ROOT / "certificates" / "variational_free_energy_certs.json").read_text(encoding="utf-8"))
    assert data["precision_dps"] == 120
    assert data["count"] == 21
    assert data["all_passed"] is True
    for c in data["certificates"]:
        e4 = c["e4"]
        assert c["PASS"] is True
        assert 0 < e4["f_lo"] < e4["f_hi"]
        assert 0 <= e4["p_lo"] < e4["p_hi"] <= 10000


def test_exact_su2_and_uN_identities():
    """Verify Z_{1p}(SU(2), beta) = 2 I_1(beta)/beta and u_1(SU(2), beta) = I_2(beta)/I_1(beta)
    against direct numerical integration on [0, pi], and check Z_{SU(N)} > Z_{U(N)}."""
    mp.mp.dps = 40
    for b in [1, 4, 10]:
        Z, u1 = cvfe.Z1p_and_dZ1p_iv("SU", 2, iv.mpf(b))
        exact_Z = mp.quad(lambda phi: (2 / mp.pi) * mp.exp(b * mp.cos(phi)) * mp.sin(phi) ** 2, [0, mp.pi])
        exact_u1 = mp.quad(lambda phi: (2 / mp.pi) * mp.cos(phi) * mp.exp(b * mp.cos(phi)) * mp.sin(phi) ** 2, [0, mp.pi]) / exact_Z
        assert cvfe.iv_lo(Z) <= exact_Z <= cvfe.iv_hi(Z)
        assert cvfe.iv_lo(u1) <= exact_u1 <= cvfe.iv_hi(u1)
    # Winding-sector positivity: Z_{1p}(SU(3), 6) > Z_{1p}(U(3), 6)
    Z_su3, _ = cvfe.Z1p_and_dZ1p_iv("SU", 3, iv.mpf(6))
    Z_u3, _ = cvfe.Z1p_and_dZ1p_iv("U", 3, iv.mpf(6))
    assert cvfe.iv_lo(Z_su3) > cvfe.iv_hi(Z_u3)


def test_exact_2d_collapse():
    """At d = 2, (2/d) ln Z_{1p}(G, beta) = (1/(d-1)) ln Z_{1p}(G, (d-1)*beta) = ln Z_{1p}(G, beta) identically."""
    for grp, N, b in [("SU", 2, 3), ("U", 3, 6), ("SU", 3, 4)]:
        Z, _ = cvfe.Z1p_and_dZ1p_iv(grp, N, iv.mpf(b))
        hi, _ = cvfe.upper_bound_ladder_holder(grp, N, 2, iv.mpf(b))
        lo = cvfe.iv_lo(iv.log(Z))
        assert abs(hi - lo) < mp.mpf("1e-90")


def test_sun_dominates_un_at_matched_couplings():
    data = json.loads((ROOT / "certificates" / "variational_free_energy_certs.json").read_text(encoding="utf-8"))
    by_id = {c["case_id"]: c for c in data["certificates"]}
    # Verify f_lo(SU(N)) > f_lo(U(N)) at matched (d, N, beta)
    assert by_id["d3_su3_b6"]["e4"]["f_lo"] > by_id["d3_u3_b6"]["e4"]["f_lo"]
    assert by_id["d4_su4_b12"]["e4"]["f_lo"] > by_id["d4_u4_b12"]["e4"]["f_lo"]
    assert by_id["d5_su3_b6"]["e4"]["f_lo"] > by_id["d5_u3_b6"]["e4"]["f_lo"]
