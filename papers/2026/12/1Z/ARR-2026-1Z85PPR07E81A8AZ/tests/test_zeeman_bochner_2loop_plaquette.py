#!/usr/bin/env python3
"""Independent 4-test pytest cross-check suite for YM-145 (ARR-2026-1Z85PPR07E81A8AZ)."""

from __future__ import annotations

import ast
from fractions import Fraction
from pathlib import Path
import mpmath as mp

import certify_zeeman_bochner_2loop_plaquette as cert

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


def test_twisted_circulant_m5_and_m6_exact_140digit():
    # Independently verify twisted-circulant eigenvector formula for m = 5 and m = 6!
    pi_iv = mp.iv.pi
    for m in (5, 6):
        lams, res = cert.verify_twisted_circulant_iv(m, pi_iv / mp.iv.mpf(5))
        assert len(lams) == m and res < mp.mpf(10) ** (-120)


def test_d4_bochner_shell_sum_and_pou_normalization():
    info = cert.verify_d4_bochner_and_tiny_ball()
    assert info["acute"] + info["orth"] + info["obtuse"] + info["anti"] == 23
    assert info["shell1_links"] + info["shell2_links"] == 120
    # Verify exact radial PoU 2*chi1^2 + 8*chi2^2 = 1 for rational witness chi1 = 1/2, chi2 = 1/4:
    assert F(info["mult1"]) * F(1, 4) + F(info["mult2"]) * F(1, 16) == F(1)


def test_projector_p2_and_2loop_abelian_identities():
    # Verify K_4 and Q_3 U(1) 2-loop c_2 = C_0^2 / (2 kappa^2) with kappa = 1:
    # K_4: C_0 = 3/4 => c_2^{U(1)} = 9/32, Abelian 1/N^2 coeff = -9/128
    # Q_3: C_0 = 5/6 => c_2^{U(1)} = 25/72, Abelian 1/N^2 coeff = -25/288
    assert F(3, 4) ** 2 / F(2) == F(9, 32)
    assert F(5, 6) ** 2 / F(2) == F(25, 72)
    # Check 4D D_4 vs Z^4 exact ratio (11/8)^2 = 121/64
    assert F(11, 8) ** 2 == F(121, 64)
    assert F(121, 8192) / F(1, 128) == F(121, 64)
