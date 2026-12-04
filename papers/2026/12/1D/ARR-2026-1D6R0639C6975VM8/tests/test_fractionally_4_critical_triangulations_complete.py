#!/usr/bin/env python3
"""Pytest regression suite for OV-62 (ARR-2026-1D6R0639C6975VM8)."""

import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_fractionally_4_critical_triangulations_complete as v


def test_ast_hygiene() -> None:
    assert v.self_ast_audit(SRC_DIR.joinpath("verify_fractionally_4_critical_triangulations_complete.py")) == (0, 0, 0)


def test_block_and_table1_audit() -> None:
    assert v.run_m1_structure()["status"] == "PASS"
    assert v.run_m2_lemma2_part1()["indep_sets_A_open"] == 1060
    assert v.run_m3_colorings_unimodular_table1()["edges_covered"] == 51


def test_exact_all_t_hall_ratio_and_affine_law() -> None:
    m4, m5 = v.run_m4_m5_exact_all_t_hall_ratio_and_affine_law()
    assert m4["rho_G1_exact"] == "15/4"
    assert m4["rho_Gt_exact_all_t_ge_2"] == "11/3"
    assert m4["automaton_states"] == 162
    assert m4["max_3V_minus_11alpha_all_t_ge_2"] == 0
    assert m5["max_2V_minus_7alpha_all_t_ge_2"] == 2
    assert m5["period_blocks"] == 2 and m5["delta_V"] == 14 and m5["delta_alpha"] == 4


def test_conservation_and_linear_gap_gluing() -> None:
    m6 = v.run_m6_conservation_and_linear_gap_gluing()
    assert m6["status"] == "PASS"
    assert m6["max_single_block_deletion_excess"] == 2
    assert m6["primal_27_verified"] == 27
