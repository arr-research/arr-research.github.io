"""100%-live zero-float pytest suite for OV-79 (ARR-2026-2DSFKCFZKS9KYBYH).

Recomputes every direct Gaussian rank, FWHT eigenvalue table, Lucas vanishing set,
even-weight independent code E_{p-1}, and exact Z[omega] integer Krawtchouk spectrum
live, asserting full dictionary equality live == pinned (zero self-hash tautology),
AST audit (0, 0, 0), explicit Table 1-2 values, and Lean 4 axiom-log consistency.
"""

from __future__ import annotations

import json
import pathlib
import sys

WORK_DIR = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK_DIR / "src"))

import verify_mod_p_hamming_capacity as ver  # noqa: E402


def test_zero_float_ast_audit() -> None:
    src_path = WORK_DIR / "src" / "verify_mod_p_hamming_capacity.py"
    assert ver.ast_audit(src_path) == (0, 0, 0)


def test_live_recomputation_matches_pinned_report_exactly() -> None:
    live = ver.compute_full_report()
    pinned = json.loads((WORK_DIR / "data" / "verification_report.json").read_text(encoding="utf-8"))
    assert live == pinned


def test_explicit_flagship_tables_and_thresholds() -> None:
    live = ver.compute_full_report()

    # Exact sporadic non-divisible modular rank drops (Table 1)
    vt = live["vanishing_table"]
    assert vt["3"]["0"] == [1] and vt["3"]["1"] == [] and vt["3"]["2"] == []
    assert vt["5"]["0"] == [1, 3] and all(vt["5"][str(r)] == [] for r in (1, 2, 3, 4))
    assert vt["7"]["0"] == [1, 3, 5] and vt["7"]["3"] == [4]
    assert vt["11"]["0"] == [1, 3, 5, 7, 9]
    assert vt["11"]["3"] == [6] and vt["11"]["4"] == [8] and vt["11"]["6"] == [8]

    # Exact FWHT sporadic drop at p = 7, n = 10: poly_ub = 848, drop = C(10, 4) = 210 => rank = 638!
    fwht_map = {(r["p"], r["n"]): r for r in live["fwht_checks"]}
    assert fwht_map[(3, 6)]["rank"] == 16 and fwht_map[(3, 6)]["drop"] == 6
    assert fwht_map[(3, 9)]["rank"] == 37 and fwht_map[(3, 9)]["drop"] == 9
    assert fwht_map[(5, 5)]["rank"] == 16 and fwht_map[(5, 5)]["drop"] == 15
    assert fwht_map[(5, 10)]["rank"] == 256 and fwht_map[(5, 10)]["drop"] == 130
    assert fwht_map[(7, 7)]["rank"] == 64 and fwht_map[(7, 7)]["drop"] == 63
    assert fwht_map[(7, 10)]["rank"] == 638 and fwht_map[(7, 10)]["drop"] == 210

    # Exact Z[omega] separation thresholds for p = 3 (Table 2)
    assert live["p3_first_any_separation"] == 32
    assert live["p3_first_exact_capacity_separation"] == 33
    assert live["p3_permanent_separation_from"] == 49
    p3_map = {r["n"]: r for r in live["p3_spectrum"]}
    assert p3_map[33]["rank_F3"] == 529 and p3_map[33]["strictly_beats_haemers"] is True
    assert p3_map[36]["rank_F3"] == 631 and p3_map[36]["strictly_beats_haemers"] is False
    assert p3_map[42]["rank_F3"] == 862 and p3_map[42]["strictly_beats_haemers"] is True
    assert p3_map[45]["rank_F3"] == 991 and p3_map[45]["strictly_beats_haemers"] is True
    assert p3_map[48]["rank_F3"] == 1129 and p3_map[48]["strictly_beats_haemers"] is False
    assert all(p3_map[n]["strictly_beats_haemers"] for n in range(49, 61))


def test_lean_axiom_audit_zero_classical_choice() -> None:
    text = (WORK_DIR / "data" / "lean_axioms_audit.txt").read_text(encoding="utf-8")
    assert "Classical.choice" not in text
    assert "sorryAx" not in text
    for thm in (
        "strong_product_supermultiplicative",
        "kronecker_fits_strong_product",
        "fitting_diagonal_rows_linearly_independent",
        "even_weight_code_is_independent_mod_p",
        "mod_p_fermat_matrix_fits_graph",
        "antipodal_complement_invariance_mod_p",
        "antipodal_odd_walsh_character_vanishes",
        "exact_p3_permanent_separation_inequality",
    ):
        assert f"ModPHammingCapacity.{thm}" in text
