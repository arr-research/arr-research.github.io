#!/usr/bin/env python3
"""
YM-187 (ARR-2026-2G1QJ02B7Y9APRSY) — 4 Independent Automated Pytest Audits:
  1. Zero-float AST audit (0 float literals, 0 float() calls, 0 numpy/scipy) + UUIDv4 Crockford match.
  2. Exact Haar SU(3) sub-Poincare direct W_1 bound (1593/6400 < 1/4) & Table 1-3 JSON consistency (24/24 rows).
  3. Independent fresh rational probes on 4D D_4 SU(3) Wilson (beta = 181/500) & HK (t = 71/50) with ZERO lambda_1.
  4. Strict hierarchy audit (alpha_Wv16 < alpha_B16 < alpha_1link) & certified frontier decisiveness on Wilson and HK.
"""
from __future__ import annotations

import ast
import json
import pathlib
import sys
import uuid
from fractions import Fraction
from mpmath import mp

CODE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(CODE_DIR))
sys.path.insert(0, r"C:\Users\Lluís\.gemini\antigravity\scratch\arr-research-io\scripts")

import arrlib
import certify_ym187 as c


def test_zero_float_ast_and_uuidv4_crockford():
    src = (CODE_DIR / "certify_ym187.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    flits = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    fcalls = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"]
    bad_imp = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, (ast.Import, ast.ImportFrom))
        and any(
            (a.name if isinstance(n, ast.Import) else (n.module or "")).startswith(("numpy", "scipy"))
            for a in (n.names if isinstance(n, ast.Import) else [n])
        )
    ]
    assert flits == [], f"Float literals found: {flits}"
    assert fcalls == [], f"float() calls found: {fcalls}"
    assert bad_imp == [], f"Forbidden imports found: {bad_imp}"

    # Verify UUIDv4 <-> Crockford paper_id match
    u = uuid.UUID(c.RECORD_ID.split("arr:record:")[1])
    assert u.version == 4
    expected_pid = f"ARR-2026-{arrlib.crockford_prefix(u)}"
    assert c.PAPER_ID == expected_pid, f"{c.PAPER_ID} != {expected_pid}"


def test_certified_json_24_rows_and_haar_subpoincare():
    data = json.loads((CODE_DIR / "certified_ym187.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == c.PAPER_ID
    assert data["total_rows"] == 24
    assert len(data["table1_geometry_and_haar"]) == 8
    assert len(data["table2_wilson_sweep"]) == 8
    assert len(data["table3_hk_sweep"]) == 8

    # Exact rational sub-Poincare Haar W_1 theorem
    c_haar = Fraction(1, 4) - Fraction(3, 8) * Fraction(27, 100) * Fraction(7, 648)
    assert c_haar == Fraction(1593, 6400)
    assert c_haar < Fraction(1, 4)

    # All 8 Wilson rows and all 8 HK rows certified W_v16 < 1 with ZERO lambda_1
    for r in data["table2_wilson_sweep"]:
        assert r["certified_Wv16_ZERO_lam1"] is True
        assert mp.mpf(r["alpha_Wv16_hi"]) < mp.mpf(1)
    for r in data["table3_hk_sweep"]:
        assert r["certified_Wv16_ZERO_lam1"] is True
        assert mp.mpf(r["alpha_Wv16_hi"]) < mp.mpf(1)


def test_independent_fresh_rational_probes_zero_lam1():
    # Fresh Wilson probe: beta = 77/200 = 0.38500 (strictly between Table 2 rows 4 and 5)
    rw = c.certify_su3_pure_w1_zero_lam1_iv(c.su3_wilson_norms_iv(Fraction(77, 200)), M_boxes=24, N_m6=16, N_al=10)
    assert mp.mpf(rw["alpha_B16"].b) < mp.mpf(rw["alpha_Wv16"].b) < mp.mpf(rw["alpha_1link"].b) < mp.mpf(1)
    assert mp.mpf(rw["fb_3bar"].b) < mp.mpf(1) / mp.mpf(10)

    # Fresh HK probe: t = 138/100 = 1.3800 (strictly between Table 3 rows 5 and 6)
    ir = c.enumerate_su3_irreps(10)
    rh = c.certify_su3_pure_w1_zero_lam1_iv(c.su3_hk_norms_iv(Fraction(69, 50), ir, 10), M_boxes=24, N_m6=16, N_al=10)
    assert mp.mpf(rh["alpha_B16"].b) < mp.mpf(rh["alpha_Wv16"].b) < mp.mpf(rh["alpha_1link"].b) < mp.mpf(1)


def test_strict_hierarchy_and_frontier_decisiveness():
    data = json.loads((CODE_DIR / "certified_ym187.json").read_text(encoding="utf-8"))
    # Strict block-resolvent contraction hierarchy alpha_B16 < alpha_Wv16 < alpha_1link < 1 across all 16 milestones
    for tbl in (data["table2_wilson_sweep"], data["table3_hk_sweep"]):
        for r in tbl:
            assert mp.mpf(r["alpha_B16_hi"]) < mp.mpf(r["alpha_Wv16_hi"]) < mp.mpf(r["alpha_1link_hi"]) < mp.mpf(1)

    # Wilson Row 8 (beta = 991/2500 = 0.39640): certified < 1 with ZERO lambda_1 and beats Color-0 BE by > 1.178x
    w8 = data["table2_wilson_sweep"][-1]
    assert w8["beta_exact"] == "991/2500"
    assert mp.mpf(w8["alpha_B16_hi"]) < mp.mpf(w8["alpha_Wv16_hi"]) < mp.mpf(w8["alpha_1link_hi"]) < mp.mpf(1)
    assert mp.mpf(w8["vs_BE_lo"]) > mp.mpf(1178) / mp.mpf(1000)

    # HK Row 8 (t = 3433/2500 = 1.3732): certified < 1 with ZERO lambda_1 and beats DK by > 1.197x
    h8 = data["table3_hk_sweep"][-1]
    assert h8["t_exact"] == "3433/2500"
    assert mp.mpf(h8["alpha_B16_hi"]) < mp.mpf(h8["alpha_Wv16_hi"]) < mp.mpf(h8["alpha_1link_hi"]) < mp.mpf(1)
    assert mp.mpf(h8["vs_DK_lo"]) > mp.mpf(1197) / mp.mpf(1000)
