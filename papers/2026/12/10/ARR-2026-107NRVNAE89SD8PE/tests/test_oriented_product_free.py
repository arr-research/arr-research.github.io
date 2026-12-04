"""100%-live zero-float pytest suite for OV-78 (ARR-2026-107NRVNAE89SD8PE).

Recomputes the entire 36-group census and Z_2..Z_27 cyclic table live,
asserts exact element-by-element equality against data/verification_report.json
(no self-hash tautology), explicitly checks every flagship table entry,
passes the zero-float AST audit (0, 0, 0), and checks Lean axiom audit consistency.
"""

from __future__ import annotations

import json
import pathlib
import sys

WORK_DIR = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK_DIR / "src"))

import verify_oriented_product_free as ver  # noqa: E402


def test_zero_float_ast_audit() -> None:
    src_path = WORK_DIR / "src" / "verify_oriented_product_free.py"
    assert ver.ast_audit(src_path) == (0, 0, 0)


def test_live_recomputation_matches_pinned_report_exactly() -> None:
    live = ver.compute_full_report()
    pinned_path = WORK_DIR / "data" / "verification_report.json"
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    # True live-vs-pinned full dictionary comparison (NOT a self-hash tautology)
    assert live == pinned
    assert live["groups_total"] == 36
    assert live["order_le_14_count"] == 26
    assert len(live["cyclic_table"]) == 26


def test_explicit_table_rows_and_theorems() -> None:
    live = ver.compute_full_report()
    g = live["groups"]

    # Explicit assertion of all 18 non-abelian groups in Table 1:
    # (name -> (order, exp, i2, mu, mu_sym, mu_inv))
    expected_nonab = {
        "S_3": (6, 6, 3, 3, 3, 1),
        "D_4": (8, 4, 5, 4, 4, 1),
        "Q_8": (8, 4, 1, 4, 4, 2),
        "D_5": (10, 10, 5, 5, 5, 1),
        "A_4": (12, 6, 3, 4, 2, 4),
        "D_6": (12, 6, 7, 6, 6, 2),
        "Dic_3": (12, 12, 1, 6, 6, 3),
        "D_7": (14, 14, 7, 7, 7, 2),
        "D_8": (16, 8, 9, 8, 8, 2),
        "Dic_4": (16, 8, 1, 8, 8, 4),
        "Q_8xZ_2": (16, 4, 3, 8, 8, 4),
        "D_9": (18, 18, 9, 9, 9, 3),
        "D_10": (20, 10, 11, 10, 10, 2),
        "Dic_5": (20, 20, 1, 10, 10, 5),
        "F_21": (21, 21, 0, 7, 2, 7),
        "Dic_6": (24, 12, 1, 12, 12, 6),
        "S_4": (24, 12, 9, 12, 12, 5),
        "Heis_3(F_3)": (27, 3, 0, None, 0, 9),
    }
    for name, (order, exp_g, i2, mu, m_sym, m_inv) in expected_nonab.items():
        row = g[name]
        assert (row["order"], row["exponent"], row["i2"], row["mu"], row["mu_sym"], row["mu_inv"]) == (
            order, exp_g, i2, mu, m_sym, m_inv
        ), f"Mismatch on {name}: {row}"

    # Explicit assertion of all 26 cyclic mu_inv(Z_m) values in Table 2 (m = 2..27):
    expected_cyclic_inv = {
        2: 0, 3: 1, 4: 1, 5: 1, 6: 2, 7: 2, 8: 2, 9: 3, 10: 2, 11: 3,
        12: 4, 13: 3, 14: 4, 15: 5, 16: 4, 17: 4, 18: 6, 19: 5, 20: 5,
        21: 7, 22: 6, 23: 6, 24: 8, 25: 6, 26: 6, 27: 9,
    }
    ct = live["cyclic_table"]
    for m, exp_inv in expected_cyclic_inv.items():
        assert ct[f"Z_{m}"]["mu_inv"] == exp_inv, f"Mismatch on Z_{m}"


def test_lean_axiom_audit_zero_classical_choice() -> None:
    audit_path = WORK_DIR / "data" / "lean_axioms_audit.txt"
    text = audit_path.read_text(encoding="utf-8")
    assert "Classical.choice" not in text
    assert "sorryAx" not in text
    for thm in (
        "pf_disjoint_translate",
        "half_order_rigidity_subgroup",
        "inv_pf_three_sets_disjoint",
        "third_order_rigidity_normal_subgroup",
        "pullback_preserves_pf_sym_inv",
        "sym_pf_zero_iff_exp_three",
        "dih_inv_pf_contained_in_base",
        "dic_inv_pf_four_sets_disjoint",
    ):
        assert f"OrientedProductFreeDichotomy.{thm}" in text
