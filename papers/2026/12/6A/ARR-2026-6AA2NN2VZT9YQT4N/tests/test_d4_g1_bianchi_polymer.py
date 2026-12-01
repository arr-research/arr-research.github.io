import json
import math
from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
import certify_d4_g1_bianchi_polymer as mod


def test_zero_float_and_g1_invariants():
    audit = mod.ast_audit_zero_float(ROOT / "code" / "certify_d4_g1_bianchi_polymer.py")
    assert audit == {"float_literals": 0, "float_calls": 0}
    d4_4 = mod.verify_d4_torus(4)
    d4_6 = mod.verify_d4_torus(6)
    assert d4_4["deg_G1"] == d4_6["deg_G1"] == 72
    assert d4_4["deg_G1_I1"] == d4_6["deg_G1_I1"] == 32
    assert d4_4["alpha_G1"] == 64 and d4_6["alpha_G1"] == 324


def test_bianchi_and_k4_star_identities():
    # Finite-L and infinite-volume Bianchi stiffness
    for L in (4, 6, 8):
        nV_d4 = (L ** 4) // 2
        kappa_d4 = Fraction(32 * nV_d4, 11 * nV_d4 - 3)
        assert kappa_d4 > Fraction(32, 11)
        nV_z4 = L ** 4
        kappa_z4 = Fraction(6 * nV_z4, 3 * nV_z4 - 3)
        assert kappa_z4 > Fraction(2, 1)
    assert Fraction(32, 11) / Fraction(2, 1) == Fraction(16, 11)
    assert Fraction(1, 2) * Fraction(16, 11) == Fraction(8, 11)
    assert Fraction(1, 1) + Fraction(3, 3) == Fraction(2, 1) > Fraction(9, 5)


def test_clustering_and_bethe_tree_hierarchy():
    # Exact analytic clustering decomposition: 3*C(7,2)+3*3 = 72 and 4*C(5,2)+4*4 = 56
    assert 3 * math.comb(7, 2) + 3 * 3 == 72
    assert 4 * math.comb(5, 2) + 4 * 4 == 56
    assert Fraction(72, math.comb(21, 2)) == Fraction(12, 35)
    assert Fraction(56, math.comb(20, 2)) == Fraction(28, 95)
    # Bethe-tree < Klarner < KP for all four graphs
    for Delta in (20, 21, 72, 264):
        ln_b = mod.ln_mu_bethe_iv(Delta)
        ln_klarner = 1 + mod.mp.iv.log(mod.mp.iv.mpf(Delta))
        ln_kp = 1 + mod.mp.iv.log(mod.mp.iv.mpf(Delta + 1))
        assert ln_b.b < ln_klarner.a and ln_klarner.b < ln_kp.a


def test_certified_tables_json_complete():
    data = json.loads((ROOT / "data" / "certified_tables.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-6AA2NN2VZT9YQT4N"
    assert sum(len(v) for v in data["tables"].values()) == 24
    t1 = {r["id"]: r for r in data["tables"]["table1"]}
    assert t1["T1-R6"]["lo"] == "0.40000000" and t1["T1-R6"]["hi"] == "0.40000000"
    t3 = {r["id"]: r for r in data["tables"]["table3"]}
    assert t3["T3-R7"]["lo"] == "8.72727272" and t3["T3-R7"]["hi"] == "8.72727273"
