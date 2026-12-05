import json
import pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "certified_ym211.json"


def test_ym211_schema_and_ast_audit():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["paper_id"] == "ARR-2026-04NRECNHPF95B96Y"
    assert d["ast_audit"] == {"float_literals": 0, "float_calls": 0, "forbidden_imports": 0}
    assert d["total_rows"] == 24
    assert len(d["table1"]) == 8
    assert len(d["table2"]) == 8
    assert len(d["table3"]) == 8


def test_ym211_table1_exact_shells_and_tail_telescoping():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    expected_l1 = [32, 192, 608, 1408, 2720, 4672, 7392, 11008]
    expected_l2 = [24, 24, 96, 24, 144, 96, 192, 24]
    for idx, row in enumerate(d["table1"]):
        assert row["N_l1"] == expected_l1[idx]
        assert row["N_l2"] == expected_l2[idx]
        assert row["telesc_err"] == "0"
    assert d["table1"][-1]["B_l1"] == 28033


def test_ym211_table2_two_sided_rump_and_strict_ax1_dominance():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    g = d["woodbury_global_checks"]
    assert g["all_nonzero_etas_strict_ax1_dom"] is True
    assert d["table2"][0]["eta_rat"] == "0"
    assert Fraction(d["table2"][0]["ratio_ax1_ax0_lo"]) <= Fraction(1, 1) <= Fraction(d["table2"][0]["ratio_ax1_ax0_hi"])
    for row in d["table2"][1:]:
        assert row["strict_ax1_dom"] is True
        assert Fraction(row["m2_ax1_lo"]) > Fraction(row["m2_ax0_hi"])
        assert Fraction(row["m2_ax1_lo"]) > Fraction(row["m2_dg_hi"])
        assert Fraction(row["m2_ax1_lo"]) > Fraction(row["m2_fd_hi"])
        assert Fraction(row["ratio_ax1_ax0_lo"]) > Fraction(1, 1)
        assert Fraction(row["ratio_ax1_ax0_lo"]) <= Fraction(row["ratio_ax1_ax0_hi"])


def test_ym211_table3_two_zone_hybrid_discrete_ibp():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["ibp_constants"]["delta_pole"] == "3/50"
    assert d["ibp_constants"]["nyquist_product_exact"] == "3/2"
    prev_tail = None
    prev_rho = None
    for row in d["table3"]:
        S1 = row["S1"]
        assert row["S_out"] == S1 + 1
        assert Fraction(row["h_rat"]) == Fraction(3, 4 * S1)
        rho = Fraction(row["rho_ibp_hi"])
        tail = Fraction(row["tail_out_hi"])
        assert Fraction(0, 1) < rho < Fraction(1, 1)
        if prev_tail is not None:
            assert tail < prev_tail
            assert rho > prev_rho
        prev_tail = tail
        prev_rho = rho
