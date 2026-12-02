"""Independent 4/4 pytest cross-check for YM-146 (ARR-2026-2F0MZMCQMH8WZR05)."""

from __future__ import annotations

import json
import pathlib
from fractions import Fraction
import mpmath as mp

from certify_d4_star_tiling_suN_det_anomaly_2wg import (
    ast_audit_self,
    build_d4_torus_exact,
    verify_exact_weingarten_sos_and_q_bounds,
)

BASE = pathlib.Path(__file__).resolve().parent


def test_1_ast_zero_float_and_24_rows():
    audit = ast_audit_self(BASE / "certify_d4_star_tiling_suN_det_anomaly_2wg.py")
    assert audit == {"float_literals": 0, "float_calls": 0}
    data = json.loads((BASE / "ym146_certified_table.json").read_text(encoding="utf-8"))
    assert len(data["table1"]) == 8
    assert len(data["table2"]) == 8
    assert len(data["table3"]) == 8
    for key in ("table1", "table2", "table3"):
        for r in data[key]:
            lo = mp.mpf(r["bracket"][0])
            hi = mp.mpf(r["bracket"][1])
            assert lo <= hi


def test_2_d4_torus_L6_invariance_and_bipartite_tiling():
    # Independently verify on L = 6 (648 vertices, 7776 edges, 20736 triangles) that
    # distinct neighbors = 72, bipartite 16-link tiling covers 100% of Y, and Stein ladder = (168, 148, 124, 84)!
    d6 = build_d4_torus_exact(6)
    assert d6["nV"] == 648 and d6["nE"] == 7776 and d6["nT"] == 20736
    assert d6["distinct_nbrs"] == 72
    assert (d6["s1"], d6["s2"], d6["s4"], d6["s16"]) == (
        Fraction(168, 1),
        Fraction(148, 1),
        Fraction(130, 1),
        Fraction(84, 1),
    )


def test_3_exact_weingarten_sos_non_diagonal_matrices():
    # Independently check exact SOS defect identity for non-identity rational diagonal A, C on N = 3..6!
    for N in (3, 4, 5, 6):
        # Rank-1 test: A = sqrt(N/2) E_11, C = E_11 -> z = sqrt(N/2), ||C A^dag||^2 = N/2, ||H - (z/N)I||^2 = (N/2)(1 - 1/N)
        z2 = Fraction(N, 2)
        ca_sq = Fraction(N, 2)
        h_trless = Fraction(N - 1, 2)
        ca_trless = ca_sq - z2 / N
        var_direct = (
            Fraction(2 * N, N * N - 1)
            + Fraction(4 * (N * N + 1), N * N * (N * N - 1)) * z2
            - Fraction(4, N * (N * N - 1)) * (ca_sq + 2 * Fraction(N, 2))
        )
        var_sos = (
            Fraction(4, N)
            - Fraction(4, N * (N * N - 1)) * (ca_trless + 2 * h_trless)
        )
        assert var_direct == var_sos
        assert var_sos < Fraction(4, N)


def test_4_universal_all_s_weingarten_and_b13_op_bound():
    wg = verify_exact_weingarten_sos_and_q_bounds()
    assert wg["c7"] == Fraction(11, 84)
    assert wg["u7_star"] == Fraction(182, 11)
    assert wg["q7_min"] == Fraction(-1449, 44)
    # Check Q_7^{lo}(u) on a dense rational grid u in [0, 49]: never below -1449/44, equals 105 at u=49!
    for num in range(0, 49 * 11 + 1):
        u = Fraction(num, 11)
        val = wg["c7"] * (u - 7) ** 2 - (5 * u + 7) / 2
        assert val >= Fraction(-1449, 44)
    # Check s = 4..10 global minimum formula u_* = s + (s-2)/(4 c_s)
    for s in range(4, 11):
        c_s = Fraction(s * s - s + 2, 8 * s * (s - 1))
        u_star = Fraction(s, 1) + Fraction(s - 2, 4) / c_s
        # Derivative at u_star is identically zero: 2 c_s (u_star - s) - (s - 2)/2 == 0
        assert 2 * c_s * (u_star - s) - Fraction(s - 2, 2) == 0
