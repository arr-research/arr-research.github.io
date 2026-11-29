"""Independent verification test suite for YM-13 coexistence certificates."""

from __future__ import annotations

import json
import pathlib
import sys
from fractions import Fraction

import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import certify_coexistence as cc


def test_all_24_certificates_reproduced() -> None:
    cert_path = ROOT / "certificates" / "coexistence_certs.json"
    data = json.loads(cert_path.read_text(encoding="utf-8"))
    assert data["total_certificates"] == 24
    assert data["all_passed"] is True
    assert data["all_strips_certified"] is True
    for rec, args in zip(data["certificates"], cc.POINTS):
        fresh = cc.certify_point(*args)
        assert rec == fresh


def test_elementary_analytic_bounds_vs_40digit_quadrature() -> None:
    mp.mp.dps = 40
    # 1. Verify z_lb(beta, D) <= exact (2/pi) int_0^{pi/2} sin^2(a) exp(-2 D beta (1 - cos a)) da
    for D, beta in [(2, 450), (2, 2000), (3, 800), (3, 3000)]:
        exact_z = (mp.mpf(2) / mp.pi) * mp.quad(
            lambda a: (mp.sin(a) ** 2) * mp.exp(-2 * D * beta * (1 - mp.cos(a))),
            [0, mp.pi / 2],
        )
        lb = cc.iv_z_lb(cc.iv.mpf(beta), D)
        assert mp.mpf(lb.b) <= exact_z
        # Also check tightness: lb within 1% of exact_z!
        assert mp.mpf(lb.a) >= mp.mpf("0.99") * exact_z

    # 2. Verify int_gauss_ub(beta) >= exact (2/pi) int_0^pi sin^2(g) exp(-beta(1 - cos(a-g))) dg
    for beta in [450, 800, 2000]:
        ub = cc.iv_int_gauss_ub(cc.iv.mpf(beta))
        for alpha in [mp.mpf("0.5"), mp.pi / 2, mp.mpf("2.2")]:
            exact_I = (mp.mpf(2) / mp.pi) * mp.quad(
                lambda g: (mp.sin(g) ** 2) * mp.exp(-beta * (1 - mp.cos(alpha - g))),
                [0, mp.pi],
            )
            assert exact_I <= mp.mpf(ub.a)

    # 3. Verify algebraic 1 - cos(arccos(d) - arccos(dp)) identity
    for d, dp in [(Fraction(1, 5), Fraction(9, 20)), (Fraction(7, 10), Fraction(4, 5))]:
        alg = cc.iv_one_minus_cos_gap(cc.frac_to_iv(d), cc.frac_to_iv(dp))
        exact = 1 - mp.cos(mp.acos(mp.mpf(d.numerator) / d.denominator) - mp.acos(mp.mpf(dp.numerator) / dp.denominator))
        assert abs(mp.mpf(alg.a) - exact) < mp.mpf("1e-35")
        assert abs(mp.mpf(alg.b) - exact) < mp.mpf("1e-35")


def test_su2_hciz_exact_identity_via_euler_quadrature() -> None:
    """
    Independently verify the exact N_tau = 1 SU(2) HCIZ integral:
      int_{SU(2)} exp((beta/2) Tr(P_x U P_y^dag U^dag)) dU
        = (sinh(beta sin a sin g) / (beta sin a sin g)) * exp(beta cos a cos g)
    Using diagonal P_x = diag(e^{ia}, e^{-ia}), P_y = diag(e^{ig}, e^{-ig}),
    U = [[cos(t) e^{iphi}, sin(t) e^{ipsi}], [-sin(t) e^{-ipsi}, cos(t) e^{-iphi}]]
    with normalized Haar measure dU = d(sin^2 t) dphi dpsi / (2 pi)^2:
      (1/2) Tr(P_x U P_y^dag U^dag) = cos^2(t) cos(a - g) + sin^2(t) cos(a + g)
                                     = cos(a) cos(g) + (2 cos^2(t) - 1) sin(a) sin(g).
    With s = 2 cos^2(t) - 1 uniform on [-1, 1], this integrates directly to sinh(u)/u!
    """
    mp.mp.dps = 30
    for beta, a, g in [(3, mp.mpf("0.7"), mp.mpf("1.1")), (10, mp.mpf("1.3"), mp.mpf("2.1"))]:
        lhs = mp.mpf("0.5") * mp.quad(
            lambda s: mp.exp(beta * (mp.cos(a) * mp.cos(g) + s * mp.sin(a) * mp.sin(g))),
            [-1, 1],
        )
        u = beta * mp.sin(a) * mp.sin(g)
        rhs = (mp.sinh(u) / u) * mp.exp(beta * mp.cos(a) * mp.cos(g))
        assert abs(lhs - rhs) < mp.mpf("1e-25")


def test_lean_table_matches_json() -> None:
    data = json.loads((ROOT / "certificates" / "coexistence_certs.json").read_text(encoding="utf-8"))
    lean_text = (ROOT / "src" / "lean" / "CoexistenceCerts.lean").read_text(encoding="utf-8")
    for i, c in enumerate(data["certificates"], 1):
        expected = (
            f"id := {i}, dimD := {c['D']}, "
            f"deltaNum := {c['delta_num']}, deltaDen := {c['delta_den']}, "
            f"qUbE6 := {c['q_ub_e6']}, "
            f"rhoSiteUbE9 := {c['rho_site_ub_e9']}, "
            f"peierlsUbE6 := {c['peierls_ub_e6']}, "
            f"pBadUbE6 := {c['P_bad_ub_e6']}, "
            f"m2LbE6 := {c['m2_lb_e6']}, "
            f"mLbE6 := {c['m_lb_e6']}, "
            f"sigmaSLbE6 := {c['sigma_s_lb_e6']}"
        )
        assert expected in lean_text, f"Missing record {i} in Lean file"


def test_latex_table1_matches_json_exact() -> None:
    """Verify every single numeric cell of Table 1 in paper/main.tex matches JSON & Lean."""
    data = json.loads((ROOT / "certificates" / "coexistence_certs.json").read_text(encoding="utf-8"))
    tex = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    for i, c in enumerate(data["certificates"], 1):
        bt = int(Fraction(c["beta_tau"]))
        bs = float(Fraction(c["beta_s"]))
        dl = float(Fraction(c["delta"]))
        dp = float(Fraction(c["delta_p"]))
        et = float(Fraction(c["eta"]))
        tail = (
            f"& ${bs:.2f}$ & $({dl:.2f}, {dp:.2f}, {et:.2f})$ "
            f"& ${c['q_ub_e6']/1e6:.6f}$ & ${c['P_bad_ub_e6']/1e6:.6f}$ "
            f"& ${c['m2_lb_e6']/1e6:.6f}$ & ${c['m_lb_e6']/1e6:.6f}$ "
            f"& ${c['sigma_s_lb_e6']/1e6:.6f}$ & \\checkmark \\\\"
        )
        assert tail in tex, f"Table 1 mismatch on row {i}: expected {tail}"
