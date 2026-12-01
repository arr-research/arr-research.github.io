import json
from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
import certify_casimir_farkas_impossibility as mod


def test_zero_float_and_universal_casimir_law():
    audit = mod.ast_audit_zero_float(ROOT / "code" / "certify_casimir_farkas_impossibility.py")
    assert audit == {"float_literals": 0, "float_calls": 0}
    x1, x2 = (2, 1, 0, -1, -2), (4, 1, 0, -2, -3)
    r_fund = mod.exact_quartic_coeffs_sun((1, 0, 0, 0, 0), x1, x2)
    r_lam2 = mod.exact_quartic_coeffs_sun((1, 1, 0, 0, 0), x1, x2)
    r_adj = mod.exact_quartic_coeffs_sun((2, 1, 1, 1, 0), x1, x2)
    assert r_fund["gamma1"] == Fraction(-1, 2)
    assert r_lam2["gamma1"] == Fraction(11, 2)
    assert r_adj["gamma1"] == Fraction(25, 2)
    assert r_lam2["c4"] == Fraction(1, 120) and r_lam2["c22"] == Fraction(-1, 120)


def test_inverse_cartan_and_second_lowest_casimir():
    mod.verify_inverse_cartan_and_casimir_minima()
    for N in range(4, 11):
        c2_l2 = Fraction(2 * (N - 2) * (N + 1), N)
        g1_l2 = Fraction(N, 2) * (c2_l2 - N)
        assert g1_l2 == Fraction(N * N - 2 * N - 4, 2)
        assert g1_l2 >= Fraction(2, 1)


def test_universal_farkas_and_su5_su6_pareto():
    s5 = mod.mp.iv.sqrt(mod.mp.iv.mpf(5))
    farkas = (s5 - 2) / 4
    assert farkas.a > mod.mp.iv.mpf(59) / 1000
    min_g5 = (25 - 6 * s5) / 10
    assert min_g5.a > mod.mp.iv.mpf(115) / 100
    min_h5 = (5 * s5 - 6) / 24
    assert min_h5.a > mod.mp.iv.mpf(215) / 1000
    # SU(6) exact primal-dual optimality at 25/6
    assert Fraction(2, 3) * Fraction(-1, 2) + Fraction(1, 3) * Fraction(27, 2) == Fraction(25, 6)
    assert Fraction(10, 1) - Fraction(14, 3) > Fraction(25, 6)


def test_certified_tables_json_complete():
    data = json.loads((ROOT / "data" / "certified_tables.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-0PWETQ9RJ588HARK"
    assert sum(len(v) for v in data["tables"].values()) == 24
    assert data["n_su5_irreps_verified"] == 13
    t3 = {r["id"]: r for r in data["tables"]["table3"]}
    assert t3["T3-R2"]["lo"] == "1.75000000" and t3["T3-R3"]["lo"] == "0.20000000"
    assert t3["T3-R8"]["lo"] == "4.16666666"
