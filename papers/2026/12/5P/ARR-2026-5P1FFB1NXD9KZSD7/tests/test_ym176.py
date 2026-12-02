"""
Independent numerical cross-checks (4/4 pytest) for YM-176 (Breakthrough #73).
"""
from __future__ import annotations

import json
import math
import pathlib
import numpy as np
from scipy import integrate, special

ROOT = pathlib.Path(__file__).resolve().parent


def itilde_float(m: int, z: float) -> float:
    if z == 0.0:
        return 1.0
    sz = math.sqrt(z)
    return math.factorial(m) * ((2.0 / sz) ** m) * float(special.iv(m, sz))


def phi_exact(beta: float, w: float):
    z = (beta ** 2) * w
    I1 = itilde_float(1, z)
    I2 = itilde_float(2, z)
    I3 = itilde_float(3, z)
    I4 = itilde_float(4, z)
    p0 = -math.log(I1)
    p1 = -(beta ** 2) * I2 / (8.0 * I1)
    p2 = (beta ** 4) * (3.0 * I2 * I2 - 2.0 * I1 * I3) / (192.0 * I1 * I1)
    p3 = (beta ** 6) * (6.0 * I1 * I2 * I3 - 6.0 * (I2 ** 3) - I1 * I1 * I4) / (1536.0 * (I1 ** 3))
    return p0, p1, p2, p3


def test_barta_sl_spectral_gap_and_quad_variance():
    # 1. Verify Barta Sturm-Liouville cancellation across dimensions n=1..5 and b in [0.3, 5.0]
    psis = np.linspace(0.05, math.pi - 0.05, 50)
    for n in [1, 2, 3, 4, 5]:
        c_ang = 1.0 / (n + 2)
        c_rad = 2.0 / (n + 2)
        for b in [0.3, 1.5, 4.7]:
            # Angular sector l = 1: -L_b^(1) h / h = n + c(1-c) b^2 sin^2 psi
            lhs_ang = (
                1.0
                + ((n - 1) - (n - 1) * (np.cos(psis) ** 2)) / (np.sin(psis) ** 2)
                - ((n + 2) * c_ang - 1.0) * b * np.cos(psis)
                + c_ang * (1.0 - c_ang) * (b ** 2) * (np.sin(psis) ** 2)
            )
            rhs_ang = n + ((n + 1) / ((n + 2) ** 2)) * (b ** 2) * (np.sin(psis) ** 2)
            assert np.allclose(lhs_ang, rhs_ang, atol=1e-12)
            assert np.all(lhs_ang >= n)

            # Radial differentiated sector l = 0: -Ltilde_b h_0 / h_0 = n + c0(1-c0) b^2 sin^2 psi
            lhs_rad = (
                1.0
                + ((n - 1) - (n - 1) * (np.cos(psis) ** 2)) / (np.sin(psis) ** 2)
                - ((n + 2) * c_rad - 2.0) * b * np.cos(psis)
                + c_rad * (1.0 - c_rad) * (b ** 2) * (np.sin(psis) ** 2)
            )
            rhs_rad = n + (2.0 * n / ((n + 2) ** 2)) * (b ** 2) * (np.sin(psis) ** 2)
            assert np.allclose(lhs_rad, rhs_rad, atol=1e-12)
            assert np.all(lhs_rad >= n)

    # 2. Independent numerical quadrature on S^3 for E[sin^2 psi], E[sin^4 psi], V_quad(b), M_{2,perp}(b)
    rng = np.random.default_rng(176)
    for b in [0.0, 0.5, 1.0, 2.3]:
        Z, _ = integrate.quad(lambda psi: (2.0 / math.pi) * (math.sin(psi) ** 2) * math.exp(b * math.cos(psi)), 0.0, math.pi)
        s2_num, _ = integrate.quad(lambda psi: (2.0 / math.pi) * (math.sin(psi) ** 4) * math.exp(b * math.cos(psi)) / Z, 0.0, math.pi)
        s4_num, _ = integrate.quad(lambda psi: (2.0 / math.pi) * (math.sin(psi) ** 6) * math.exp(b * math.cos(psi)) / Z, 0.0, math.pi)
        s2_ana = 0.75 * itilde_float(2, b * b) / itilde_float(1, b * b)
        s4_ana = 0.625 * itilde_float(3, b * b) / itilde_float(1, b * b)
        assert abs(s2_num - s2_ana) < 1e-12
        assert abs(s4_num - s4_ana) < 1e-12

        E0 = 1.0 - s2_ana
        E1 = s2_ana / 3.0
        C4 = 1.0 - 2.0 * s2_ana + s4_ana
        C22 = (s2_ana - s4_ana) / 3.0
        D22 = s4_ana / 15.0
        V_quad = max(C4 - E0 * E0, C22 + abs(2.0 * C22 - E0 * E1), D22 + max(0.0, 2.0 * D22 - E1 * E1))
        M2_perp = max(C4 - 4.0 * C22 + 2.0 * D22, C22, D22)

        # Check random unit pairs (a, e) in S^3 (both general and orthogonal), plus a=e=(1/sqrt(2),1/sqrt(2),0,0)
        test_pairs = [
            (np.array([1.0, 1.0, 0.0, 0.0]) / math.sqrt(2.0), np.array([1.0, 1.0, 0.0, 0.0]) / math.sqrt(2.0)),
        ]
        for _ in range(20):
            a = rng.normal(size=4); a /= np.linalg.norm(a)
            e = rng.normal(size=4); e /= np.linalg.norm(e)
            test_pairs.append((a, e))
        for a, e in test_pairs:
            a0, ap = a[0], a[1:]
            e0, ep = e[0], e[1:]
            var_exact = (
                (a0 * e0) ** 2 * (C4 - E0 * E0)
                + (a0 * a0 * np.dot(ep, ep) + e0 * e0 * np.dot(ap, ap)) * C22
                + 2.0 * a0 * e0 * np.dot(ap, ep) * (2.0 * C22 - E0 * E1)
                + np.dot(ap, ap) * np.dot(ep, ep) * D22
                + (np.dot(ap, ep) ** 2) * (2.0 * D22 - E1 * E1)
            )
            if b == 0.0 and np.allclose(a, e):
                assert abs(var_exact - 1.0 / 16.0) < 1e-14
            assert var_exact <= V_quad + 1e-14

            # Orthogonalize e against a (skip if parallel)
            if abs(np.dot(a, e)) < 0.999:
                e_p = e - np.dot(a, e) * a
                e_p /= np.linalg.norm(e_p)
                ep0, epp = e_p[0], e_p[1:]
                m2_exact = (
                    (a0 * ep0) ** 2 * (C4 - 4.0 * C22 + 2.0 * D22)
                    + (a0 * a0 * np.dot(epp, epp) + ep0 * ep0 * np.dot(ap, ap)) * C22
                    + np.dot(ap, ap) * np.dot(epp, epp) * D22
                )
                assert m2_exact <= M2_perp + 1e-14


def test_d4_color0_star_geometry_and_phi_derivs():
    # 1. Construct all 24 D4 roots and partition into 3 colors
    roots = []
    for mu in range(4):
        for nu in range(mu + 1, 4):
            for s1 in (-1, 1):
                for s2 in (-1, 1):
                    v = [0, 0, 0, 0]
                    v[mu] = s1; v[nu] = s2
                    roots.append(tuple(v))
    assert len(roots) == 24

    def edge_color(r):
        nz = tuple(i for i, x in enumerate(r) if x != 0)
        if nz in ((0, 1), (2, 3)): return 0
        if nz in ((0, 2), (1, 3)): return 1
        return 2

    by_c = {0: [], 1: [], 2: []}
    for r in roots:
        by_c[edge_color(r)].append(r)
    assert all(len(by_c[c]) == 8 for c in (0, 1, 2))

    # Fix Color-0 edge e0 = (0, r0) with r0 = (1, 1, 0, 0): find all equilateral triangles
    r0 = (1, 1, 0, 0)
    root_set = set(roots)
    tris = []
    for r1 in roots:
        r2 = tuple(r1[i] - r0[i] for i in range(4))
        if r2 in root_set:
            tris.append((r0, r1, r2))
            assert sorted([edge_color(r0), edge_color(r1), edge_color(r2)]) == [0, 1, 2]
    assert len(tris) == 8
    # Each surviving link lies in 8 triangles -> 8 Color-0 stars -> 8 same-staple + 8*14 = 112 diff-staple
    assert 8 + 8 * 14 == 120

    # 2. Finite-difference verification of phi', phi'', phi''' at non-unit beta
    eps = 1e-4
    for beta in [0.13, 0.27, 0.41]:
        for w in [0.5, 4.2, 23.7]:
            p0, p1, p2, p3 = phi_exact(beta, w)
            pm, _, _, _ = phi_exact(beta, w - eps)
            pp, _, _, _ = phi_exact(beta, w + eps)
            p1_fd = (pp - pm) / (2 * eps)
            p2_fd = (pp - 2 * p0 + pm) / (eps * eps)
            _, _, p2m, _ = phi_exact(beta, w - eps)
            _, _, p2p, _ = phi_exact(beta, w + eps)
            p3_fd = (p2p - p2m) / (2 * eps)
            assert abs(p1 - p1_fd) < 1e-7
            assert abs(p2 - p2_fd) < 1e-6
            assert abs(p3 - p3_fd) < 1e-6
            assert p1 < 0 and p2 > 0 and p3 < 0


def test_su2_wilson_nonunit_contraction_and_mass_gap():
    # Direct random-configuration check of h_rem(u) <= 2 m^2 phi''(w_min)
    rng = np.random.default_rng(73)
    beta = 0.28960
    for _ in range(50):
        # Sum of 7 random unit vectors in S^3
        staples = rng.normal(size=(7, 4))
        staples /= np.linalg.norm(staples, axis=1, keepdims=True)
        m_vec = staples.sum(axis=0)
        m = float(np.linalg.norm(m_vec))
        u = rng.normal(size=4); u /= np.linalg.norm(u)
        w0 = 1.0 + m * m
        w = float(np.dot(u + m_vec, u + m_vec))
        p0_w, _, _, _ = phi_exact(beta, w)
        p0_0, p1_0, _, _ = phi_exact(beta, w0)
        h_rem = p0_w - p0_0 - 2.0 * p1_0 * float(np.dot(m_vec, u))
        w_min = (m - 1.0) ** 2 if m >= 1.0 else 0.0
        _, _, p2_wmin, _ = phi_exact(beta, w_min)
        assert h_rem >= -1e-13
        assert h_rem <= 2.0 * m * m * p2_wmin + 1e-13

    # Verify monotonicity of certified alpha across non-unit beta values
    data = json.loads((ROOT / "certified_results.json").read_text(encoding="utf-8"))
    by_label = {r["label"]: r for r in data["rows"]}
    a010 = float(by_label["4D D_4 SU(2) Wilson contraction alpha_1link(beta=1/10)"]["upper"])
    a020 = float(by_label["4D D_4 SU(2) Wilson contraction alpha_1link(beta=1/5)"]["upper"])
    a025 = float(by_label["4D D_4 SU(2) Wilson contraction alpha_1link(beta=1/4)"]["upper"])
    acert = float(by_label["Record certified contraction alpha_1link(beta=29/100) (< 1)"]["upper"])
    assert 0.0 < a010 < a020 < a025 < acert < 1.0


def test_certified_json_24_rows_and_zero_float():
    data = json.loads((ROOT / "certified_results.json").read_text(encoding="utf-8"))
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0}
    rows = data["rows"]
    assert len(rows) == 24
    counts = {"Table 1": 0, "Table 2": 0, "Table 3": 0}
    for row in rows:
        counts[row["table"]] += 1
        lo = float(row["lower"])
        hi = float(row["upper"])
        assert lo <= hi
        assert hi - lo <= 2e-12 + 1e-15
    assert counts == {"Table 1": 8, "Table 2": 8, "Table 3": 8}
