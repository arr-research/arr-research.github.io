import json
from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
import certify_bch_zero_cubic_k4_hypercube as mod


def test_zero_float_and_bch_exact_rational():
    audit = mod.ast_audit_zero_float(ROOT / "code" / "certify_bch_zero_cubic_k4_hypercube.py")
    assert audit == {"float_literals": 0, "float_calls": 0}
    bch = mod.verify_bch_exact_rational()
    assert bch["bch_tr_z2_comm_coeff"] == Fraction(-1, 12)
    assert bch["bch_v_comm_coeff_N1"] == Fraction(-1, 24)
    assert bch["cubic_3link_coeff_N1"] == Fraction(-1, 2)


def test_bernoulli_o_z6_and_su3_consistency():
    bern = mod.verify_bernoulli_o_z6_exact()
    assert bern["c4_single"] == 0 and bern["c6_single"] == 0
    assert bern["c22"] == Fraction(-1, 48)
    assert bern["c42"] == Fraction(1, 1440)
    assert bern["c33"] == Fraction(-1, 2160)
    assert bern["c222"] == Fraction(-1, 1440)


def test_k4_path_vs_star_and_hypercube_obstruction():
    tr = mod.verify_k4_and_hypercubes()
    assert tr["tr_path_inv"] == Fraction(5, 2) and tr["tr_star_inv"] == Fraction(9, 4)
    assert tr["q3_zero_cubic_frac"] == Fraction(5, 16)
    assert tr["q4_gray"] == {1: 7, 2: 10, 3: 4, 4: 3}
    assert tr["q4_axial"] == {1: 11, 2: 6, 3: 0, 4: 7}


def test_certified_tables_json_complete():
    data = json.loads((ROOT / "data" / "certified_tables.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-4TYQPE37SK8SRB2A"
    assert sum(len(v) for v in data["tables"].values()) == 24
    t2 = {r["id"]: r for r in data["tables"]["table2"]}
    t3 = {r["id"]: r for r in data["tables"]["table3"]}
    assert t2["T2-R2"]["lo"] == "0.00000000" and t2["T2-R4"]["lo"] == "0.00000000"
    assert t3["T3-R1"]["lo"] == "0.00000000" and t3["T3-R5"]["lo"] == "3.00000000"
