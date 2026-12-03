#!/usr/bin/env python3
"""
Independent 4-suite verification test suite for YM-181 (ARR-2026-2YQ53P57EQ9919FB, Breakthrough #78):
  1. Zero-float AST audit + 24/24 certified rows schema, positivity, & ceiling-breaking checks.
  2. Standalone L=8 D_4 B_64 tiling, zero-mixed-star, 4-orbit, B_ext=0 interior, & Theta_0 reflection invariance.
  3. High-precision S^3 Bessel derivative identities, C_cov3(0) = 1/8, & 2D quadrature verification on S^3.
  4. 20,000-sample deterministic S^3 von Mises-Fisher Monte Carlo verification of variance & odd-quadratic covariance.
"""
from __future__ import annotations

import json
import math
import pathlib
import random
import sys
from fractions import Fraction

import pytest
from mpmath import iv, mp

CODE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(CODE_DIR))
import certify_ym181 as ym


def test_zero_float_ast_and_24_certified_rows():
    cert_path = CODE_DIR / "certify_ym181.py"
    n_lit, n_call = ym.audit_zero_float(cert_path)
    assert n_lit == 0 and n_call == 0, f"Expected 0/0 floats, got {n_lit}/{n_call}"

    json_path = CODE_DIR / "certified_ym181.json"
    assert json_path.exists(), "Run certify_ym181.py first to generate certified_ym181.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-2YQ53P57EQ9919FB"
    assert data["precision_dps"] == 50
    assert data["total_rows"] == 24
    assert data["all_certified"] is True
    assert data["zero_float_audit"] == {"float_literals": 0, "float_calls": 0}

    t1 = data["table1_b16_frontier"]
    t2 = data["table2_b64_frontier"]
    t3 = data["table3_anatomy_comparison"]
    assert len(t1) == 8 and len(t2) == 8 and len(t3) == 8

    # Table 1: B_16 breaks both 1-link (0.29501) and 2-link adversarial (0.30983) ceilings
    for row in t1:
        assert row["certified_B16"] is True
        a_b16 = Fraction(row["alpha_B16_hi"])
        lam_p = Fraction(row["lam_P_lo"])
        m_iso = Fraction(row["m_iso_lo"])
        assert 0 < a_b16 < 1
        assert lam_p > 0 and m_iso > 0
    # T1-R1 at beta=3147/10000 breaks 1-link (alpha_1link > 1) and 2-link (0.30983)
    assert Fraction(t1[0]["beta_rational"]) == Fraction(3147, 10000)
    assert Fraction(t1[0]["alpha_1link_hi"]) > 1
    assert Fraction(t1[0]["alpha_B16_hi"]) < 1
    assert Fraction(t1[0]["u1_lo"]) > Fraction(78, 1000)

    # Table 2: B_64 64-link hyper-block with Collatz-Wielandt rho_C < 1 & zero B_ext on Orbits 2,3
    for row in t2:
        assert row["certified_B64"] is True
        rho_c = Fraction(row["rho_C_cw_hi"])
        theta = Fraction(row["theta_B64_hi"])
        lam_p = Fraction(row["lam_P_b64_lo"])
        assert 0 < rho_c < 1
        assert 0 < theta < 1
        assert lam_p > 0
        b_ext = [Fraction(x) for x in row["B_ext_orb_hi"]]
        assert len(b_ext) == 4
        assert b_ext[0] > 0 and b_ext[1] > 0
        assert b_ext[2] == 0 and b_ext[3] == 0, f"Interior Orbits 2 & 3 must have B_ext == 0, got {b_ext}"
    # T2-R1 at beta=3092/10000 strictly exceeds 1-link Haar-W_1 ceiling 0.29501
    assert Fraction(t2[0]["beta_rational"]) == Fraction(3092, 10000)
    assert Fraction(t2[0]["beta_rational"]) > Fraction(29501, 100000)
    assert Fraction(t2[0]["theta_B64_hi"]) < 1

    # Table 3: Joint head-to-head + S^3 Bessel anatomy
    for row in t3:
        assert row["certified_both"] is True
        assert Fraction(row["alpha_B16_hi"]) < 1
        assert Fraction(row["theta_B64_hi"]) < 1
        assert Fraction(row["rho_C_cw_hi"]) < 1
        c_cov3 = Fraction(row["C_cov3_hi"])
        assert Fraction(12, 100) <= c_cov3 <= Fraction(16, 100)


def test_b64_and_b16_d4_geometry_and_reflection_symmetry():
    same16, diff16, sigs, sigs_k2, sigs_k3, sigs_k4 = ym.build_b16_exact_graph()
    assert len(same16) == 16 and len(diff16) == 16
    assert all(sum(same16[i]) == 4 and sum(diff16[i]) == 29 for i in range(16))
    assert len(sigs) == 7 and len(sigs_k2) >= 1 and len(sigs_k3) >= 1 and len(sigs_k4) >= 1

    g64 = ym.build_b64_infvol_geometry()
    assert g64["nB"] == 64
    assert len(g64["link_idx_in_blk"]) == 16384
    assert [g64["link_orb4"].count(o) for o in range(4)] == [16, 16, 16, 16]
    expected_star_counts = {
        (1, 0): 16, (2, 0): 8, (2, 1): 8, (4, 0): 20,
        (4, 2): 36, (8, 0): 10, (8, 4): 10, (16, 8): 5,
    }
    assert g64["star_type_counts"] == expected_star_counts
    # Verify ZERO mixed stars across all 113 touched stars
    assert sum(expected_star_counts.values()) == 113
    for e0, full_st, single_st, ext_st in g64["star_records"]:
        assert len(full_st) == 0 or len(single_st) == 0
        assert len(full_st) + len(single_st) + len(ext_st) == 8

    # Verify interior Orbits 2 & 3 have ZERO purely external staples on single-link stars (hence B_ext == 0 identically!)
    for o in (2, 3):
        rep = g64["link_orb4"].index(o)
        ext_single_staples = sum(len(rec[3]) for (rec, is_f, _) in g64["link_stars"][rep] if not is_f)
        assert ext_single_staples == 0, f"Orbit {o} must have 0 external staples on single-link stars, got {ext_single_staples}"

    # Verify D_4 site-plane reflection Theta_0: (x1, x2, x3, x4) -> (x1, x2, x3, -x4) mod L
    # preserves D_4 parity, preserves Lambda_64, and preserves shift set S_64!
    L = 8
    b1 = (-1, 1, 0, 0)
    b2p = (1, 1, 0, 0)
    b3 = (0, 0, 1, 1)
    b4 = (0, 0, 1, -1)
    def theta0(v):
        return (v[0], v[1], v[2], (-v[3]) % L)
    # Basis action: Theta_0 fixes b1, b2' and swaps b3 <-> b4
    assert theta0(b1) == (b1[0], b1[1], b1[2], b1[3] % L)
    assert theta0(b2p) == (b2p[0], b2p[1], b2p[2], b2p[3] % L)
    assert theta0(b3) == (b4[0], b4[1], b4[2], b4[3] % L)
    assert theta0(b4) == (b3[0], b3[1], b3[2], b3[3] % L)
    shifts = {(0, 0, 0, 0), tuple(x % L for x in b1), tuple(x % L for x in b2p),
              tuple((b1[k] + b2p[k]) % L for k in range(4))}
    assert {theta0(s) for s in shifts} == shifts


def test_bessel_identities_and_exact_quadrature_cov3():
    mp.dps = 40
    # 1. Derivative identity: d/dx Itilde_m(x) = Itilde_{m+1}(x) / (4*(m+1))
    for m in (1, 2, 3):
        x0 = mp.mpf("1.3")
        h = mp.mpf("1e-12")
        f_p = mp.mpf(ym.Itilde_iv(m, iv.mpf(x0 + h)).a)
        f_m = mp.mpf(ym.Itilde_iv(m, iv.mpf(x0 - h)).a)
        num_d = (f_p - f_m) / (2 * h)
        exact_d = mp.mpf(ym.Itilde_iv(m + 1, iv.mpf(x0)).a) / (4 * (m + 1))
        assert abs(num_d - exact_d) < mp.mpf("1e-10")

    # 2. Exact analytic limit at b -> 0 is 1/8 = 0.125; 8-bin outward interval enclosure yields sqrt(11)/24 <= 0.1382
    c_zero = ym.bessel_cov_odd_quad_iv(iv.mpf("0.0001"), n_sub=8)
    assert mp.mpf("0.125") <= mp.mpf(c_zero.b) < mp.mpf("0.13825")

    # 3. Direct 2D S^3 numerical quadrature check of Cov_{nu_b}(2 u.e, (u.m)^2) <= C_cov3(b) * b
    # On S^3, u = (cos t, sin t cos p, sin t sin p cos a, sin t sin p sin a),
    # with e = (1,0,0,0), m = (cos alpha, sin alpha, 0, 0), weight proportional to exp(b cos t) sin^2 t sin p.
    for b_val in (0.05, 0.5, 1.5):
        c_bound = float(mp.mpf(ym.bessel_cov_odd_quad_iv(iv.mpf(str(b_val)), n_sub=16).b))
        # Midpoint 2D quadrature on (t, p) in [0, pi]^2 (64 x 48 grid -> ~1e-8 accuracy)
        nt, np_ = 64, 48
        dt, dp = math.pi / nt, math.pi / np_
        Z = 0.0
        E_u0 = 0.0
        E_u0_sq = 0.0
        E_u1_sq = 0.0
        E_u0_cube = 0.0
        E_u0_u1_sq = 0.0
        for it in range(nt):
            t = (it + 0.5) * dt
            ct, st = math.cos(t), math.sin(t)
            wt = math.exp(b_val * ct) * (st * st) * dt
            for ip in range(np_):
                p = (ip + 0.5) * dp
                cp, sp = math.cos(p), math.sin(p)
                w = wt * sp * dp
                u0 = ct
                u1 = st * cp
                Z += w
                E_u0 += w * u0
                E_u0_sq += w * (u0 * u0)
                E_u1_sq += w * (u1 * u1)
                E_u0_cube += w * (u0 ** 3)
                E_u0_u1_sq += w * (u0 * u1 * u1)
        E_u0 /= Z; E_u0_sq /= Z; E_u1_sq /= Z; E_u0_cube /= Z; E_u0_u1_sq /= Z
        for alpha in (0.0, math.pi / 6, math.pi / 4, math.pi / 3, math.pi / 2):
            ca, sa = math.cos(alpha), math.sin(alpha)
            # E[(u.m)^2] = ca^2 E[u0^2] + sa^2 E[u1^2]
            # E[u0 (u.m)^2] = ca^2 E[u0^3] + sa^2 E[u0 u1^2]
            Em2 = ca * ca * E_u0_sq + sa * sa * E_u1_sq
            Eu0m2 = ca * ca * E_u0_cube + sa * sa * E_u0_u1_sq
            cov_exact = abs(2.0 * (Eu0m2 - E_u0 * Em2))
            assert cov_exact <= c_bound * b_val + 1e-6, (
                f"Quadrature Cov={cov_exact} exceeded C_cov3*b={c_bound * b_val} at b={b_val}, alpha={alpha}"
            )


def test_s3_vmf_monte_carlo_variance_and_covariance_bounds():
    rng = random.Random(2026181)

    def sample_s3_vmf(b: float, n_samples: int):
        # Exact acceptance-rejection on S^3 with density proportional to exp(b * u0)
        pts = []
        inv_eb = math.exp(-b)
        while len(pts) < n_samples:
            g = [rng.gauss(0.0, 1.0) for _ in range(4)]
            r = math.sqrt(sum(x * x for x in g))
            u = [x / r for x in g]
            if rng.random() <= math.exp(b * u[0]) * inv_eb:
                pts.append(u)
        return pts

    for b_val in (0.3, 1.2):
        pts = sample_s3_vmf(b_val, 20000)
        n = len(pts)
        # 1. Check Var(u.v) <= 1/4 + MC margin
        for v in ([1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.6, 0.8, 0.0, 0.0]):
            vals = [sum(u[k] * v[k] for k in range(4)) for u in pts]
            mean = sum(vals) / n
            var = sum((x - mean) ** 2 for x in vals) / n
            assert var <= 0.25 + 0.01

        # 2. Check quad_var_max_iv bound on Var((u.a)(u.b))
        v_gen_iv, _ = ym.quad_var_max_iv(iv.mpf(str(b_val)), n_sub=12)
        v_gen_hi = float(mp.mpf(v_gen_iv.b))
        for a, b_vec in (([1.0, 0.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0]),
                         ([1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0]),
                         ([0.6, 0.8, 0.0, 0.0], [0.0, 0.6, 0.8, 0.0])):
            qvals = [sum(u[k] * a[k] for k in range(4)) * sum(u[k] * b_vec[k] for k in range(4)) for u in pts]
            qm = sum(qvals) / n
            qvar = sum((x - qm) ** 2 for x in qvals) / n
            assert qvar <= v_gen_hi + 0.015

        # 3. Check odd-quadratic covariance |Cov(2 u0, (u.m)^2)| <= C_cov3 * b + MC margin
        c_cov3_hi = float(mp.mpf(ym.bessel_cov_odd_quad_iv(iv.mpf(str(b_val)), n_sub=12).b))
        u0_vals = [u[0] for u in pts]
        u0_m = sum(u0_vals) / n
        for m in ([1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.5, math.sqrt(0.75), 0.0, 0.0]):
            m2_vals = [sum(u[k] * m[k] for k in range(4)) ** 2 for u in pts]
            m2_m = sum(m2_vals) / n
            cov_mc = abs(2.0 * sum((u0_vals[i] - u0_m) * (m2_vals[i] - m2_m) for i in range(n)) / n)
            assert cov_mc <= c_cov3_hi * b_val + 0.015
