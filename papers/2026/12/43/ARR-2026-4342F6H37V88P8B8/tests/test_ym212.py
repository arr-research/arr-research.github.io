import json
import pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "certified_ym212.json"


def test_ym212_schema_and_ast_audit():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["paper_id"] == "ARR-2026-4342F6H37V88P8B8"
    assert d["ast_audit"] == {"float_literals": 0, "float_calls": 0, "forbidden_imports": 0}
    assert d["total_rows"] == 24
    assert len(d["table1"]) == 8
    assert len(d["table2"]) == 8
    assert len(d["table3"]) == 8


def test_ym212_table1_wf4_irreducibility_and_schur_superdecoupling():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["global_checks"]["wf4_order"] == 1152
    t1 = d["table1"]
    assert t1[0]["dim"] == 4 and t1[0]["norm_sq"] == 1 and t1[0]["mult_in_Vopt"] == 0
    assert t1[1]["dim"] == 8 and t1[1]["norm_sq"] == 1 and t1[1]["mult_in_Vopt"] == 1
    # Degrees d = 1, 2, 3, 5 have zero multiplicity in V_opt; d = 4 has multiplicity 2
    assert t1[2]["mult_in_Vopt"] == 0
    assert t1[3]["mult_in_Vopt"] == 0
    assert t1[4]["mult_in_Vopt"] == 0
    assert t1[5]["mult_in_Vopt"] == 2
    assert t1[6]["mult_in_Vopt"] == 0


def test_ym212_table2_basepoint_obstruction_and_exact_1_over_18():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["global_checks"]["t3_diag_lex_phi_plus"] == [6, 4, 2, 0]
    t2 = d["table2"]
    for row in t2:
        assert row["iso_err"] == "0"
        assert row["formula_err"] == "0"
        e1, e2, e3 = Fraction(row["eig1"]), Fraction(row["eig2"]), Fraction(row["eig3"])
        assert Fraction(0, 1) <= e1 <= e2 <= e3 <= Fraction(1, 18)
        assert e1 + e2 + e3 == Fraction(row["trace"])
    # e_0 != e_2 != e_3 proves explicit W(F_4) breaking; e_3 achieves exact 1/18
    assert t2[0]["eig3"] == "1/27"
    assert t2[2]["eig3"] == "1/18"
    assert t2[3]["eig1"] == "0" and t2[3]["eig3"] == "1/18"


def test_ym212_table3_midpoint_zero_oa4_and_basis_independent_oa6():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["global_checks"]["exact_wf4_invariance_Sphys"] is True
    t3 = d["table3"]
    for row in t3:
        assert row["mid_oa4_exact"] == "0"
        assert Fraction(row["base_oa4_rat"]) > Fraction(0, 1)
        assert Fraction(row["v4_fsq_rat"]) > Fraction(0, 1)
    # Exact W(F_4) restoration on basis-independent S_phys: e_0..e_3 and dg4 match identically
    for idx in (1, 2, 3, 7):
        assert t3[idx]["c6_phys_lo"] == t3[0]["c6_phys_lo"]
        assert t3[idx]["c6_phys_hi"] == t3[0]["c6_phys_hi"]
    assert t3[5]["c6_phys_lo"] == t3[6]["c6_phys_lo"]
    assert t3[5]["c6_phys_hi"] == t3[6]["c6_phys_hi"]
