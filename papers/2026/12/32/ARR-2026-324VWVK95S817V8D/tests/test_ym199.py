from __future__ import annotations

import ast
import json
import pathlib
import sys
from fractions import Fraction
from mpmath import mp

CODE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(CODE_DIR))
import certify_ym199 as c199  # noqa: E402


def test_1_zero_float_and_no_forbidden_imports():
    src = (CODE_DIR / "certify_ym199.py").read_text(encoding="utf-8")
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
    assert float_lits == [], f"Found float literals: {float_lits}"
    assert float_calls == [], f"Found float() calls: {float_calls}"
    assert bad_imports == [], f"Found forbidden imports: {bad_imports}"


def test_2_bbg_origin_ldlt_and_s3_invariance():
    U_hi = mp.mpf("0.60")
    d_hi = mp.mpf("0.45")
    ev = c199.CumulantTaylorBBG_IV(8, 8, 4, U_hi, d_hi)
    mid = c199.frac_to_mp(Fraction(1, 6))
    lo0, hi0, ga0, _, _, _, _, _ = ev.eval_point(mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.mpf(0), mid)
    assert lo0 <= mid <= hi0
    assert hi0 - lo0 < mp.mpf("1e-4")
    assert ga0 < mp.mpf("1e-9")

    # S_3 permutation invariance check at an asymmetric point (x1, x2, x3, phi)
    x1, x2, x3 = mp.mpf("1.2"), mp.mpf("0.7"), mp.mpf("0.3")
    ph = mp.pi / 3
    lo_a, hi_a, ga_a, _, _, _, _, _ = ev.eval_point(x1, x2, x3, ph, mid)
    lo_b, hi_b, ga_b, _, _, _, _, _ = ev.eval_point(x2, x3, x1, ph, mid)
    assert abs(lo_a - lo_b) < mp.mpf("1e-3")
    assert abs(hi_a - hi_b) < mp.mpf("1e-3")
    assert abs(ga_a - ga_b) < mp.mpf("1e-6")


def test_3_live_weak_coupling_certification():
    ok, d = c199.certify_su3_wilson_bbg_2ndorder_iv(
        Fraction(2, 5), max_phi_evals=250, tol_frac=Fraction(1, 40)
    )
    assert ok is True
    assert mp.mpf(d["alpha_Wv16_hi"]) < mp.mpf("0.60")
    assert mp.mpf(d["lam1_lo"]) > mp.mpf("2.0")
    assert mp.mpf(d["m_DS_lo"]) > mp.mpf("0.25")


def test_4_certified_json_24_rows_and_beta0572_record():
    jpath = CODE_DIR / "certified_ym199.json"
    assert jpath.exists(), "certified_ym199.json missing"
    data = json.loads(jpath.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-324VWVK95S817V8D"
    assert data["all_pass"] is True
    assert data["total_rows"] == 24
    assert len(data["table1"]) == 8
    assert len(data["table2"]) == 8
    assert len(data["table3"]) == 8

    for r in data["table1"]:
        assert r["status"] == "PASS"
    for r in data["table2"]:
        assert mp.mpf(r["alpha_Wv16_hi"]) < mp.mpf(1)
        assert mp.mpf(r["m_DS_lo"]) > mp.mpf(0)
        assert mp.mpf(r["lam1_lo"]) > mp.mpf("1.8")

    rec = data["table2"][-1]
    assert rec["beta_exact"] == "143/250"
    assert mp.mpf(rec["vs_BE_ratio"]) > mp.mpf("1.700")
    assert mp.mpf(rec["vs_YM193_ratio"]) > mp.mpf("1.085")
    assert mp.mpf(rec["alpha_1link_hi"]) > mp.mpf(1)
    assert mp.mpf(rec["alpha_Wv16_hi"]) < mp.mpf(1)
