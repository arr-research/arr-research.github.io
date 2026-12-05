import ast
import os
import sys

SRC_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

import verify_ov85 as v


def test_zero_float_ast_audit():
    src_path = os.path.join(SRC_DIR, "verify_ov85.py")
    with open(src_path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=src_path)
    float_lits = 0
    float_calls = 0
    truedivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            truedivs += 1
    assert (float_lits, float_calls, truedivs) == (0, 0, 0), (float_lits, float_calls, truedivs)


def test_multinomial_bfs_and_single_odd_invariance():
    t1 = v.verify_theorem1_multinomial_and_bfs()
    assert t1["double_sum_H_checked_up_to_a"] == 8
    assert len(t1["bfs_crosschecks"]) == 7
    t2 = v.verify_theorem2_single_odd_invariance()
    assert t2["single_odd_pairs_verified"] >= 14


def test_shells_and_g4m_exact():
    t3 = v.verify_theorem3_leading_and_shells()
    assert t3["b3_m9_gamma19"] == -105238440
    assert t3["shell_r3_reversals"]["9"]["reversal_to_pos_at_m"] == 19
    assert t3["shell_r3_reversals"]["9"]["monotone_cert_m_star"] == 19
    assert t3["shell_r3_reversals"]["10"]["reversal_to_pos_at_m"] == 11
    assert t3["shell_r3_reversals"]["10"]["monotone_cert_m_star"] == 11
    assert t3["shell_r3_reversals"]["11"]["monotone_cert_m_star"] == 9
    assert t3["shell_r3_reversals"]["12"]["monotone_cert_m_star"] == 9
    t4 = v.verify_theorem4_g4m_exact()
    assert len(t4) == 9
    assert t4[0]["leading_gamma"] == 20 and t4[1]["leading_gamma"] == 48


def test_dim33_ferroni_and_digest():
    r1 = v.run_all()
    t5 = r1["theorem5"]
    assert t5["ferroni_G8x5_exact_19_match"] is True
    assert t5["dim33_G58888_gamma"][15] == -236544
    assert t5["G8x6_positive_leading_gamma19"] == 3414116352
    assert t5["even_5tuple_census_count_d_le_34"] == 324
    assert t5["m3_simple_theta_all_positive_up_to_16_count"] == 800
    assert r1["sha256_16"] == "42fdee7352a3f9e9"
