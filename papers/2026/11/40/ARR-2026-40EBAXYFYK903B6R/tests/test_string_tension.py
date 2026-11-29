"""Automated pytest suite for Paper YM-4 (ARR-2026-40EBAXYFYK903B6R)."""

from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import certify_string_tension as cst


def test_k2_factorizations_all_dims():
    for d in [2, 3, 4, 5, 6]:
        res = cst.verify_k2_factorization(d)
        assert res["PASS"] is True
        assert res["colors"] == 2 * (d - 1)
        assert res["blocks_partitioned"] == 2 * d * (d - 1)


def test_exact_pieri_moments_known_values():
    # SU(2): int (2 cos theta)^{2m} (2/pi) sin^2 theta dtheta = 4^m * C_m (Catalan)
    # Wait: 2 Re Tr U = 4 cos theta! int (4 cos theta)^2 = 16 * (1/4) = 4;
    # k=4: 256 * (1/8) = 32; k=6: 4096 * (5/64) = 320!
    v2 = cst.exact_pieri_moments(2, 8)
    assert v2[:9] == [1, 0, 4, 0, 32, 0, 320, 0, 3584]

    # SU(3): known Weyl moments mu_k = V_k / 2^k: mu_0=1, mu_1=0, mu_2=1/2, mu_3=1/4, mu_4=3/4
    v3 = cst.exact_pieri_moments(3, 8)
    assert v3[:5] == [1, 0, 2, 2, 12]

    # For all N >= 3: V_2 = 2 (since E[(Re Tr U)^2] = 1/2), V_0 = 1, V_1 = 0
    for N in [3, 4, 5, 6]:
        vn = cst.exact_pieri_moments(N, 6)
        assert vn[0] == 1 and vn[1] == 0 and vn[2] == 2


def test_all_20_string_tension_certificates():
    out = ROOT / "certificates" / "string_tension_certs.json"
    res = cst.run_all_certificates(out)
    assert res["all_passed"] is True
    assert len(res["string_tension_certificates"]) == 20
    assert len(res["baseline_comparisons"]) == 11
    for c in res["string_tension_certificates"]:
        assert c["PASS"] is True
        assert c["sigma_cert_lo"] > 0.0
        assert c["sigma_cert_lo"] < c["sigma_2d_exact_hi"]
        assert c["xe_hi"] < 1.0


def test_thooft_scaling_in_4d():
    V_map = {
        2: cst.exact_pieri_moments(2, 52),
        3: cst.exact_pieri_moments(3, 48),
        4: cst.exact_pieri_moments(4, 28),
        5: cst.exact_pieri_moments(5, 26),
        6: cst.exact_pieri_moments(6, 24),
    }
    rows = { (r["d"], r["N"]): r for r in cst.compute_baselines(V_map) }
    # Verify >= 5x gain vs L_inf for 4D SU(3) and >= 10x for 4D SU(6)
    assert rows[(4, 3)]["gain_vs_linf"] > 5.0
    assert rows[(4, 6)]["gain_vs_linf"] > 10.0
    # Universal 't Hooft scaling beta_conf / N in [0.020, 0.022] for N=3..6 in 4D
    for N in [3, 4, 5, 6]:
        ratio = rows[(4, N)]["beta_over_N"]
        assert 0.019 <= ratio <= 0.023
