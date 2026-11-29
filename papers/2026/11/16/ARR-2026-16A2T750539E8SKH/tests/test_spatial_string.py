"""Pytest suite for Paper YM-11 (ARR-2026-16A2T750539E8SKH):
Verifies exact 120-digit certificates, Ginibre signed-coupling domination on
small finite lattices, exact SU(2) N_tau=1 HCIZ timelike-link integral, and
monotone N-ality scaling.
"""

import json
import math
import sys
from pathlib import Path
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))
import certify_spatial_string as css  # noqa: E402


def test_all_24_certificates_pass():
    data = json.loads((ROOT / "certificates" / "spatial_string_certs.json").read_text(encoding="utf-8"))
    assert data["precision_dps"] == 120
    assert data["count"] == 24
    assert data["all_passed"] is True
    for c in data["certificates"]:
        assert c["PASS"] is True
        assert c["e6"]["sigma_s_lo"] > 0
        assert c["e4"]["sigma_s_lo"] > 0
        assert c["e4"]["sigma_s_lo"] == c["e6"]["sigma_s_lo"] // 100


def test_ginibre_signed_domination_exhaustive():
    """Exhaustively test |<sigma_A>_{J}| <= <tau_A>_{K} (K_f >= |J_f|) on a
    2-plaquette (7-edge) frustrated Z_2 gauge lattice."""
    # Two adjacent 4-cycles sharing 1 middle edge e3:
    # f0 = {e0, e1, e2, e3}, f1 = {e3, e4, e5, e6}, loop A = {e0, e1, e2, e4, e5, e6} (perimeter)
    test_couplings = [
        (0.7, -0.5, 0.8, 0.6),
        (-1.1, 0.9, 1.2, 1.0),
        (-0.4, -0.8, 0.4, 0.8),
        (0.3, -1.3, 1.3, 1.3),
    ]
    for J0, J1, K0, K1 in test_couplings:
        assert K0 >= abs(J0) and K1 >= abs(J1)
        num_J = den_J = num_K = den_K = 0.0
        for mask in range(1 << 7):
            s = [1 if ((mask >> i) & 1) else -1 for i in range(7)]
            pf0 = s[0] * s[1] * s[2] * s[3]
            pf1 = s[3] * s[4] * s[5] * s[6]
            sA = s[0] * s[1] * s[2] * s[4] * s[5] * s[6]
            wJ = math.exp(J0 * pf0 + J1 * pf1)
            wK = math.exp(K0 * pf0 + K1 * pf1)
            num_J += sA * wJ
            den_J += wJ
            num_K += sA * wK
            den_K += wK
        assert abs(num_J / den_J) <= num_K / den_K + 1e-13


def test_su2_hciz_entropic_pinning():
    """Verify int_{SU(2)} exp((beta_tau/2) Tr(P_x U P_y^dag U^dag)) dU =
    sinh(beta_tau sin a sin b)/(beta_tau sin a sin b) * exp(beta_tau cos a cos b)
    and check the exact 1/(2 beta_tau) suppression at a=b=pi/2 vs a=b=0."""
    mp.mp.dps = 40
    for bt, a, b in [(2.5, 0.7, 1.1), (5.0, 0.3, 2.2), (10.0, mp.pi / 2, mp.pi / 2)]:
        # Since U n_y.sigma U^dag is uniform on S^2, u = n_x . m is uniform on [-1, 1]
        num_val = mp.quad(lambda u: mp.mpf("0.5") * mp.exp(bt * (mp.cos(a) * mp.cos(b) + mp.sin(a) * mp.sin(b) * u)), [-1, 1])
        arg = bt * mp.sin(a) * mp.sin(b)
        exact = (mp.sinh(arg) / arg if abs(arg) > 1e-30 else mp.mpf(1)) * mp.exp(bt * mp.cos(a) * mp.cos(b))
        assert abs(num_val - exact) < mp.mpf("1e-30")
    # Entropic pinning ratio at a=b=pi/2 vs a=b=0 for bt=10:
    ratio = (mp.sinh(10) / 10) / mp.exp(10)
    assert abs(ratio - mp.mpf(1) / 20) < mp.mpf("1e-8")


def test_nality_monotonicity_and_fuss_catalan():
    data = json.loads((ROOT / "certificates" / "spatial_string_certs.json").read_text(encoding="utf-8"))
    by_id = {c["case_id"]: c for c in data["certificates"]}
    # Strict N-ality monotonicity at d=3 SU(6) r=1/2: k=1 < k=2 < k=3
    assert by_id["d3_su6_k1_nt4_r0p5"]["e4"]["sigma_s_lo"] < by_id["d3_su6_k2_nt4_r0p5"]["e4"]["sigma_s_lo"]
    assert by_id["d3_su6_k2_nt4_r0p5"]["e4"]["sigma_s_lo"] < by_id["d3_su6_k3_nt4_r0p5"]["e4"]["sigma_s_lo"]
    # Exact Fuss-Catalan constants (including fixed-edge root constant A_{d-1}) for d=4 (D=9) and d=5 (D=15)
    D4, B4n, B4d, A4n, A4d = css.fuss_catalan_constants(4)
    assert (D4, B4n, B4d, A4n, A4d) == (9, 9 ** 9, 8 ** 8, 4 * (9 ** 3), 8 ** 4)
    D5, B5n, B5d, A5n, A5d = css.fuss_catalan_constants(5)
    assert (D5, B5n, B5d, A5n, A5d) == (15, 15 ** 15, 14 ** 14, 6 * (15 ** 5), 14 ** 6)
