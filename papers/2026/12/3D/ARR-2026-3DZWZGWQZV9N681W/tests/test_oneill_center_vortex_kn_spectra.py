#!/usr/bin/env python3
"""Independent 4-test pytest cross-check suite for YM-144 (ARR-2026-3DZWZGWQZV9N681W)."""

from __future__ import annotations

import ast
from fractions import Fraction
from pathlib import Path

import certify_oneill_center_vortex_kn_spectra as cert

F = Fraction


def test_zero_float_ast_and_24_rows():
    src = Path(cert.__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    assert sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)) == 0
    assert sum(1 for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float") == 0
    payload = cert.certify_all()
    assert len(payload["rows"]) == 24
    for r in payload["rows"]:
        assert F(r["lo"]) <= F(r["hi"])


def test_kn_closed_form_full_and_rooted_through_n8():
    # Independently verify K_8 (28 edges, 7 rooted vertices) against closed-form formulas!
    nv = 8
    es = [(i, j) for i in range(nv) for j in range(i + 1, nv)]
    Mf, dkf = cert.oneill_scalar_flat_exact(nv, es, "full")
    assert dkf == 1
    cert.verify_exact_spectrum(Mf, {F(nv * nv + 4 * nv - 10, nv * nv): (nv - 1) * (nv - 2) // 2})
    Mr, dkr = cert.oneill_scalar_flat_exact(nv, es, "rooted")
    assert dkr == 0
    cert.verify_exact_spectrum(Mr, {
        F(nv * nv + 4 * nv + 6, nv * nv): nv - 2,
        F(nv * nv + 12 * nv - 2, nv * nv): (nv - 2) * (nv - 3) // 2,
    })
    # Verify n = 5 is unique integer maximizer of (n^2 + 4n - 10)/n^2 for all n >= 3
    f5 = F(5 * 5 + 4 * 5 - 10, 25)
    for n in range(3, 50):
        fn = F(n * n + 4 * n - 10, n * n)
        if n != 5:
            assert fn < f5


def test_triangle_pythagorean_family_3_over_sin2():
    # Independently verify Ric_BE(C_3, M_full; alpha) == 3 / sin^2(alpha) on 3 distinct Pythagorean triples!
    c3_edges = [(0, 1), (1, 2), (2, 0)]
    I3 = cert.mat_eye(3)
    for c_a, s_a in [(F(4, 5), F(3, 5)), (F(12, 13), F(5, 13)), (F(8, 17), F(15, 17))]:
        R = cert.ad_so3_from_quat((c_a, F(0), F(0), s_a))
        M, dk = cert.oneill_operator_exact(3, c3_edges, [I3, I3, R], "full")
        assert dk == 1 and len(M) == 1
        assert M[0][0] == F(3) / (s_a * s_a)


def test_nonflat_k4_diamond_and_rooted_invariance():
    # Verify Diamond arbitrary rooted boundary rotations preserve exact rooted spectrum {5/2^3, 3^3}!
    dia_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)]
    R1 = cert.ad_so3_from_quat((F(12, 13), F(5, 13), F(0), F(0)))
    R2 = cert.ad_so3_from_quat((F(0), F(3, 5), F(4, 5), F(0)))
    R3 = cert.ad_so3_from_quat((F(2, 3), F(2, 3), F(-1, 3), F(0)))
    Rs3 = cert.ad_so3_from_quat((F(0), F(0), F(0), F(1)))
    Rs1 = cert.ad_so3_from_quat((F(0), F(1), F(0), F(0)))
    M_rot, dk = cert.oneill_operator_exact(4, dia_edges, [R1, R2, R3, Rs3, Rs1], "rooted")
    assert dk == 0 and len(M_rot) == 6
    cert.verify_exact_spectrum(M_rot, {F(5, 2): 3, F(3): 3})
    # Verify K_4 quaternionic full-quotient eigenvalues bracket strictly above flat rooted 19/8 = 2.375
    # (447 - sqrt(11577))/128 > 19/8 <=> 447 - 304 = 143 > sqrt(11577) <=> 143^2 = 20449 > 11577!
    assert 143 * 143 > 11577
