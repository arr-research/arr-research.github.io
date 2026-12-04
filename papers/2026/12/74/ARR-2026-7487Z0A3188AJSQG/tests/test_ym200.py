from __future__ import annotations

import ast
import json
import pathlib
import sys
from fractions import Fraction

CODE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(CODE_DIR))
import certify_ym200 as c200  # noqa: E402


def test_1_zero_float_and_no_forbidden_imports():
    src = (CODE_DIR / "certify_ym200.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = [
        n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    float_calls = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    forbidden = {"numpy", "scipy", "math"}
    bad_imports = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name.split(".")[0] in forbidden:
                    bad_imports.append((n.lineno, a.name))
        elif isinstance(n, ast.ImportFrom):
            mod = (n.module or "").split(".")[0]
            if mod in forbidden:
                bad_imports.append((n.lineno, mod))
    assert float_lits == [], f"Float literals found: {float_lits}"
    assert float_calls == [], f"float() calls found: {float_calls}"
    assert bad_imports == [], f"Forbidden imports found: {bad_imports}"


def test_2_exact_d4_orbit_counts_and_six_block_patterns():
    _, _, pos_idx, tris, sqs, rhs, chs = c200.enumerate_d4_loop_families()
    assert (len(tris), len(sqs), len(rhs), len(chs)) == (32, 18, 48, 144)
    st_t = c200.build_infinite_star_of_e0(pos_idx, tris)
    st_s = c200.build_infinite_star_of_e0(pos_idx, sqs)
    st_r = c200.build_infinite_star_of_e0(pos_idx, rhs)
    st_c = c200.build_infinite_star_of_e0(pos_idx, chs)
    assert (len(st_t), len(st_s), len(st_r), len(st_c)) == (8, 6, 16, 48)
    fam = {
        "tri": c200.build_family_tensor_map(st_t),
        "sq": c200.build_family_tensor_map(st_s),
        "rh": c200.build_family_tensor_map(st_r),
        "ch": c200.build_family_tensor_map(st_c),
    }
    assert (len(fam["tri"]), len(fam["sq"]), len(fam["rh"]), len(fam["ch"])) == (48, 72, 192, 440)
    # Out-of-table rational simplex probe: (lam, mu) = (2/7, 3/7)
    lm, mm = Fraction(2, 7), Fraction(3, 7)
    w = c200.simplex_weights(lm, mm)
    assert c200.verify_tree_level_and_oa2(w) == (Fraction(1), Fraction(0))
    ev = c200.eval_action_exact(w, fam)
    assert ev["signed_norm"] == Fraction(30) + Fraction(22) * lm - Fraction(2, 3) * mm
    assert ev["unsigned_1loop"] == Fraction(30) + Fraction(30) * lm + Fraction(2) * mm


def test_3_exact_five_benchmark_actions():
    data = json.loads((CODE_DIR / "certified_ym200.json").read_text(encoding="utf-8"))
    by_name = {r["action"]: r for r in data["table2"]}
    assert by_name["D4_Wilson_Tri"]["signed_exact"] == "12"
    assert by_name["D4_Sym_Rhombus"]["signed_exact"] == "88/3"
    assert by_name["D4_Sym_Rhombus"]["cancel_exact"] == "1/12"
    assert by_name["D4_Sym_Square"]["signed_exact"] == "30"
    assert by_name["D4_Sym_Square"]["cancel_exact"] == "0"
    assert by_name["D4_Sym_Chair"]["signed_exact"] == "52"
    assert by_name["D4_Sym_Chair"]["cancel_exact"] == "2/15"
    assert by_name["D4_Sym_Zero2Loop"]["nnz_blocks"] == 504


def test_4_certified_json_24_rows_and_global_affine_law():
    data = json.loads((CODE_DIR / "certified_ym200.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-7487Z0A3188AJSQG"
    assert data["all_pass"] is True
    assert data["total_rows"] == 24
    assert data["affine_on_simplex"] is True
    assert data["n_unique_patterns"] == 6
    assert data["n_sign_flip_patterns"] == 0
    assert len(data["table1"]) == 8 and len(data["table2"]) == 8 and len(data["table3"]) == 8
    for r in data["table3"]:
        assert r["delta_vs_affine"] == "0"
