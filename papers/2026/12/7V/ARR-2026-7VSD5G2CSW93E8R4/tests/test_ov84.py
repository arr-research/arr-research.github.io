import ast
import os
import sys

SRC_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src")
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

import verify_ov84 as v


def test_zero_float_ast_audit():
    src_path = os.path.join(SRC_DIR, "verify_ov84.py")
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
            # Allow Fraction division only? Actually enforce ZERO true-division '/' in entire file!
            truedivs += 1
    assert (float_lits, float_calls, truedivs) == (0, 0, 0), (float_lits, float_calls, truedivs)


def test_theorem1_and_theorem2_exact():
    t1 = v.verify_theorem1_treewidth_packing()
    assert len(t1) >= 12
    t2 = v.verify_theorem2_separator_constants()
    assert t2["planar_K_cubed_lt_3645_100_cubed"] is True
    assert t2["planar_all_n_ge_1_verified"] is True
    assert t2["unimodal_endpoint_identity_verified"] is True


def test_theorem3_apex_and_mincut():
    t3 = v.verify_theorem3_apex_families()
    recs = {r["r"]: r for r in t3["A_r_records"]}
    assert recs[2]["n"] == 25 and recs[2]["k_lower"] == 6 and recs[2]["min_cut_verified"] >= 8
    assert recs[3]["n"] == 73 and recs[3]["k_lower"] == 12 and recs[3]["min_cut_verified"] >= 15
    assert t3["tw_regime_pairs_verified"] > 500


def test_theorem4_dgrid_and_digest_reproducible():
    t4 = v.verify_theorem4_dgrid_isoperimetry()
    assert len(t4["canonical_path_audits"]) == 6
    assert t4["dgrid_scaling_verified"] == 44
    r1 = v.run_all()
    r2 = v.run_all()
    assert r1["sha256_16"] == r2["sha256_16"]
