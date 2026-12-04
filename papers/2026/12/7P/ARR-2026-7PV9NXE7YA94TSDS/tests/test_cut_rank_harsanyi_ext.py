import ast
import hashlib
import json
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

import verify_cut_rank_harsanyi_ext as mod  # noqa: E402


def test_m1_master_majorization_and_spectral():
    res = mod.verify_m1_master_majorization_and_spectral()
    assert res["status"] == "PASS"
    assert len(res["structured_cases"]) == 8
    assert res["random_interlaced_majorization_verified"] == 200


def test_m2_alphasmall_second_order():
    res = mod.verify_m2_alphasmall_second_order()
    assert res["status"] == "PASS"
    assert len(res["matching_games_verified"]) == 5
    assert res["uniform_ln3_grid_pairs_verified"] == 192


def test_m3_sii_golden_ratio_and_bernoulli():
    res = mod.verify_m3_sii_golden_ratio_and_bernoulli()
    assert res["status"] == "PASS"
    assert len(res["golden_ratio_lower_bounds"]) == 9
    assert len(res["bernoulli_superexp_growth"]) == 13
    assert res["bernoulli_superexp_growth"][-1]["abs_BN_floor"] == 1425517


def test_ast_zero_float_and_deterministic_json():
    src_path = SRC_DIR.joinpath("verify_cut_rank_harsanyi_ext.py")
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    divs = [n for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)]
    float_calls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    assert (len(floats), len(divs), len(float_calls)) == (0, 0, 0)

    c1 = mod.build_certificates()
    c2 = mod.build_certificates()
    assert c1["cert_sha256"] == c2["cert_sha256"]

    json_path = Path(__file__).resolve().parent.parent.joinpath("data").joinpath("cut_rank_harsanyi_ext_certs.json")
    assert json_path.exists()
    loaded = json.loads(json_path.read_text(encoding="utf-8"))
    assert loaded["cert_sha256"] == c1["cert_sha256"]
    assert len(hashlib.sha256(json_path.read_bytes()).hexdigest()) == 64
