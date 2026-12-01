#!/usr/bin/env python3
"""Independent pytest cross-checks (4/4) for YM-135 (ARR-2026-07B3DXCRZ48VHA9G)."""
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
import certify_susy_barta_alln_dobrushin as cert


def test_zero_float_ast_and_24_rows():
    audit = cert.ast_audit(cert.__file__)
    assert audit == {"float_literals": 0, "float_calls": 0}
    data_path = Path(__file__).resolve().parent.parent / "data" / "certified_tables.json"
    d = json.loads(data_path.read_text(encoding="utf-8"))
    assert d["paper_id"] == "ARR-2026-07B3DXCRZ48VHA9G"
    assert len(d["table1"]) == 8 and len(d["table2"]) == 8 and len(d["table3"]) == 8


def test_barta_and_antipodal_identities_exact():
    # Single-term Barta: H_1 at alpha=3k/5 gives 3 + (4/25)k^2(1-x^2); tH_0 at alpha=k/5 gives 3 + (6/25)k^2(1-x^2)
    for k in [Fraction(3), Fraction(24), Fraction(50)]:
        x_end = Fraction(1) - Fraction(6) / k
        q0_end = Fraction(3) - Fraction(3, 2) * k * x_end + k * k * (1 - x_end * x_end) / 4
        assert q0_end == Fraction(3) + Fraction(3, 2) * k
        # Antipodal minimization identity: a^2/(2a - k) - k == (a - k)^2/(2a - k)
        a = Fraction(5, 4) * k
        assert (a * a) / (2 * a - k) - k == ((a - k) ** 2) / (2 * a - k)


def test_staple_hessian_2x2_exact_characteristic_poly():
    for a, b, t in [(Fraction(6), Fraction(5), Fraction(1, 5)), (Fraction(10), Fraction(3), Fraction(1, 2))]:
        c = (1 - t * t) / (1 + t * t)
        s = (2 * t) / (1 + t * t)
        lam = (b - a * t * t) / (1 + t * t)
        assert (a * c - lam) * (b * c - lam) - ((a - b) * s / 2) ** 2 == 0
        assert (a + b) * c - 2 * lam == a - b >= 0


def test_ltv_telescoping_and_dobrushin_stoichiometry():
    for d in [2, 3, 4, 5, 12]:
        assert Fraction(6 * (d - 1), 2 * (d - 1)) == Fraction(3)
    # Exact LTV telescoping check for K = 10, L = 2
    L = Fraction(2)
    prod_k, sum_uv = Fraction(1), Fraction(0)
    for k in range(10):
        a_k = Fraction(1) / (L ** (10 - k))
        sum_uv += a_k * a_k * prod_k
        g2 = Fraction(1, 12 - k)
        prod_k *= (Fraction(1) + g2 * g2)
    assert sum_uv + prod_k <= prod_k * (Fraction(1) + Fraction(1, 3))
