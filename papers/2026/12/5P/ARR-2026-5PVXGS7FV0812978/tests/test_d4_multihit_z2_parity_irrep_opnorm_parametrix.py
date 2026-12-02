"""Independent 4/4 pytest cross-check for YM-147 (ARR-2026-5PVXGS7FV0812978)."""

from __future__ import annotations

import json
import pathlib
from fractions import Fraction
import mpmath as mp

from certify_d4_multihit_z2_parity_irrep_opnorm_parametrix import (
    ast_audit_self,
    bessel_i_iv,
    verify_d4_multihit_and_transporter,
    verify_irrep_opnorm_and_casimir,
    verify_quotient_tilt_poly,
)

BASE = pathlib.Path(__file__).resolve().parent


def test_1_ast_zero_float_and_24_rows():
    audit = ast_audit_self(BASE / "certify_d4_multihit_z2_parity_irrep_opnorm_parametrix.py")
    assert audit == {"float_literals": 0, "float_calls": 0}
    data = json.loads((BASE / "ym147_certified_table.json").read_text(encoding="utf-8"))
    assert len(data["table1"]) == 8 and len(data["table2"]) == 8 and len(data["table3"]) == 8
    for key in ("table1", "table2", "table3"):
        for r in data[key]:
            assert mp.mpf(r["bracket"][0]) <= mp.mpf(r["bracket"][1])


def test_2_d4_L6_multihit_disjointness_and_transporter():
    d6 = verify_d4_multihit_and_transporter(6)
    assert d6["nV"] == 648 and d6["nT"] == 20736
    assert d6["eT_shared_tris"] == 0
    assert d6["n_paths_x0"] == 6


def test_3_su2_bessel_parity_identities_vs_quadrature():
    mp.mp.dps = 40
    b = mp.mpf(1)
    ZW1 = 2 * mp.besseli(1, b) / b
    ZW2 = 2 * mp.besseli(1, 2 * b) / (2 * b)
    # Cross-check exact Bessel formulas against direct Haar quadrature on S^3!
    w_odd_q = mp.quad(lambda p: (2 / mp.pi) * (mp.sin(p) ** 2) * ((mp.sinh(b * mp.cos(p)) / ZW1) ** 2), [0, mp.pi])
    w_odd_f = (ZW2 - 1) / (2 * ZW1 * ZW1)
    assert abs(w_odd_q - w_odd_f) < mp.mpf("1e-30")
    dw_odd_q = mp.quad(lambda p: (2 / mp.pi) * (mp.sin(p) ** 2) * (b ** 2 / 6) * (mp.sin(p) ** 2) * ((mp.cosh(b * mp.cos(p)) / ZW1) ** 2), [0, mp.pi])
    dw_full_q = mp.quad(lambda p: (2 / mp.pi) * (mp.sin(p) ** 2) * (b ** 2 / 6) * (mp.sin(p) ** 2) * ((mp.exp(b * mp.cos(p)) / ZW1) ** 2), [0, mp.pi])
    dw_odd_f = dw_full_q / 2 + (b ** 2) / (16 * ZW1 * ZW1)
    assert abs(dw_odd_q - dw_odd_f) < mp.mpf("1e-30")


def test_4_irrep_opnorm_and_quotient_tilt_exactness():
    ir = verify_irrep_opnorm_and_casimir()
    qt = verify_quotient_tilt_poly()
    assert ir["op_F3"] == Fraction(2, 3) and ir["op_Adj"] == Fraction(2, 1)
    assert qt["q_quarter"] == Fraction(40, 9) and qt["q_half"] == Fraction(8, 1)
    # Verify exact half-line inequality at extreme points a = 9/10, x = -9/10 and x = +10!
    a = Fraction(9, 10)
    q_a = Fraction(3 - 2 * a) / ((1 - a) ** 2)
    for x in (Fraction(-9, 10), Fraction(0, 1), Fraction(10, 1)):
        diff = 1 - 2 * x + q_a * x * x - Fraction(1, 1) / ((1 + x) ** 2)
        if x in (Fraction(-9, 10), Fraction(0, 1)):
            assert diff == 0
        else:
            assert diff > 0
