"""
YM-198 (ARR-2026-3XH6E98J2W9HGR3M) — 4/4 Verification Test Suite.
"""
from __future__ import annotations

import ast
import json
import pathlib
from fractions import Fraction
from mpmath import iv, mp

import certify_ym198 as cert

mp.dps = 30
iv.dps = 24

ROOT = pathlib.Path(__file__).resolve().parent
CERT_PY = ROOT / "certify_ym198.py"
CERT_JSON = ROOT / "certified_ym198.json"


def test_1_zero_float_ast_audit():
    src = CERT_PY.read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    fcalls = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    bad_imp = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name.split(".")[0] in ("numpy", "scipy", "math"):
                    bad_imp.append(a.name)
        elif isinstance(n, ast.ImportFrom) and n.module and n.module.split(".")[0] in ("numpy", "scipy", "math"):
            bad_imp.append(n.module)
    assert floats == [], f"Float literals found: {floats}"
    assert fcalls == [], f"float() calls found: {fcalls}"
    assert bad_imp == [], f"Forbidden imports found: {bad_imp}"


def test_2_certified_json_24_rows_and_dk_shatter():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-3XH6E98J2W9HGR3M"
    assert data["total_rows"] == 24
    assert len(data["table1_audits"]) == 8
    assert len(data["table2_su13_frontier"]) == 8
    assert len(data["table3_su14_frontier"]) == 8
    # SU(13) Row 8 shatters DK = 1/pi^2
    r13 = data["table2_su13_frontier"][-1]
    assert r13["gamma_exact"] == "10153/100000"
    assert mp.mpf(r13["ratio_dk_lo"]) > mp.mpf(1)
    assert mp.mpf(r13["alpha_Wv16_hi"]) < mp.mpf(1)
    assert mp.mpf(r13["m_DS_lo"]) > mp.mpf(0)
    # SU(14) Row 8 reaches 10069/100000 (0.9937+ DK)
    r14 = data["table3_su14_frontier"][-1]
    assert r14["gamma_exact"] == "10069/100000"
    assert mp.mpf(r14["ratio_dk_lo"]) >= mp.mpf("0.9937")
    assert mp.mpf(r14["alpha_Wv16_hi"]) < mp.mpf(1)
    assert mp.mpf(r14["m_DS_lo"]) > mp.mpf(0)


def test_3_su13_su14_collision_and_lam3_audit():
    irr13 = cert.enumerate_suN_with_parity_and_op(13, 4)
    lam3_13 = cert.audit_lam3_free(13, irr13)
    assert len(irr13) == 1763
    assert sum(m for _, _, _, _, m in irr13) == 1819
    assert lam3_13 == iv.mpf(420) / iv.mpf(13)

    irr14 = cert.enumerate_suN_with_parity_and_op(14, 4)
    lam3_14 = cert.audit_lam3_free(14, irr14)
    assert len(irr14) == 1211
    assert sum(m for _, _, _, _, m in irr14) == 2379
    assert lam3_14 == iv.mpf(495) / iv.mpf(14)


def test_4_out_of_table_direct_reverification():
    # Out-of-table probe: SU(13) at gamma = 1014/10000 = 507/5000 (between Row 7 and Row 8, strictly > DK!)
    pieri13 = cert.compute_fund_pieri_exact(13)
    irr13 = cert.enumerate_suN_with_parity_and_op(13, 4)
    lam3_13 = cert.audit_lam3_free(13, irr13)
    gq = Fraction(507, 5000)
    t_mp = mp.mpf(gq.denominator) / (mp.mpf(26) * mp.mpf(gq.numerator))
    nm = cert.suN_hk_norms_ym198_iv(13, t_mp, irr13, 4, pieri13, use_top11=True)
    assert nm["matched_extra_irreps"] == 20
    ok, d = cert.certify_suN_ym198_iv(13, nm, lam3_13, M_boxes=20, N_m6=14, N_al=10)
    assert ok and mp.mpf(d["alpha_Wv16"].b) < mp.mpf(1)
    assert mp.mpf(d["m_ds"].a) > mp.mpf(0)
