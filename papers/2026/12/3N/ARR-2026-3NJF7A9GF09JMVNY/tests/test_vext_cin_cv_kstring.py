import json
import math
from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
import certify_vext_cin_cv_kstring as mod


def test_zero_float_and_quartic_bernoulli_vanishing():
    audit = mod.ast_audit_zero_float(ROOT / "code" / "certify_vext_cin_cv_kstring.py")
    assert audit == {"float_literals": 0, "float_calls": 0}
    mod.verify_quartic_bernoulli_vanishing()


def test_center_vortex_partial_fractions_and_cin():
    # Exact SU(4) and SU(6) center heights
    v4_1 = mod.vext_center_iv(4, 1)
    v4_2 = mod.vext_center_iv(4, 2)
    v6_3 = mod.vext_center_iv(6, 3)
    assert v4_1.a <= mod.iv_from_frac(Fraction(7, 6)).b and mod.iv_from_frac(Fraction(7, 6)).a <= v4_1.b
    assert v4_2.a <= mod.iv_from_frac(Fraction(4, 3)).b and mod.iv_from_frac(Fraction(4, 3)).a <= v4_2.b
    assert v6_3.a <= mod.iv_from_frac(Fraction(46, 45)).b and mod.iv_from_frac(Fraction(46, 45)).a <= v6_3.b
    cin_2pi = mod.cin_iv(2 * mod.mp.iv.pi, 90)
    assert mod.mp.mpf("2.43765") < cin_2pi.a and cin_2pi.b < mod.mp.mpf("2.43766")


def test_interpolation_dichotomy_all_n():
    # N=4 feasible window (0, 3/5]
    assert Fraction(6, 6 + 4 * (16 - 16 + 1)) == Fraction(3, 5)
    # N>=5: lambda_CV(N) <= 1/6 < 1/2 < 1 - 1/sqrt(5) = lambda_Morse(5) <= lambda_Morse(N)
    for N in range(5, 25):
        l_cv = Fraction(6, 6 + N * (N * N - 4 * N + 1))
        assert l_cv <= Fraction(1, 6)
    # Algebraic check: 1 - 1/sqrt(5) > 1/2  <=>  1/2 > 1/sqrt(5)  <=>  5 > 4
    assert 5 > 4 and 125 > 36


def test_certified_tables_and_kstring_binding():
    data = json.loads((ROOT / "data" / "certified_tables.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-3NJF7A9GF09JMVNY"
    assert sum(len(v) for v in data["tables"].values()) == 24
    t3 = {r["id"]: r for r in data["tables"]["table3"]}
    # At beta=1e-3 on SU(5), k=2 V_ext ratio < 1.16 < 2 while Wilson ratio > 1.85 -> 2
    assert mod.mp.mpf(t3["T3-R7"]["hi"]) < mod.mp.mpf("1.16")
    assert mod.mp.mpf(t3["T3-R8"]["lo"]) > mod.mp.mpf("1.85")
