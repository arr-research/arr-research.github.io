#!/usr/bin/env python3
"""Automated test suite for YM-218 (4/4 tests)."""
import json
import pathlib
import subprocess
import sys
import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parent.parent
CERT_SCRIPT = ROOT / "code" / "certify_ym218.py"
CERT_JSON = ROOT / "code" / "certified_ym218.json"


def _load_cert():
    if not CERT_JSON.exists():
        res = subprocess.run([sys.executable, str(CERT_SCRIPT)], capture_output=True, text=True, check=True)
        assert "CERTIFIED_YM218_OK" in res.stdout
    return json.loads(CERT_JSON.read_text(encoding="utf-8"))


def test_zero_float_ast_and_row_count():
    data = _load_cert()
    assert data["ast_audit"]["zero_float_pass"] is True
    assert data["ast_audit"]["float_literals"] == 0
    assert data["ast_audit"]["float_calls"] == 0
    assert data["ast_audit"]["forbidden_imports"] == []
    assert data["summary"]["total_rows"] == 24
    assert data["summary"]["all_certified"] is True


def test_table1_exact_sun_determinant_floor():
    data = _load_cert()
    t1 = data["table1_sun_plaquette_floor"]
    assert len(t1) == 8
    # N=2, delta=1 -> exact E_min = 1.0 (2x U(N))
    r2 = t1[1]
    assert r2["N"] == 2 and r2["delta"] == "1"
    assert mp.mpf(r2["E_min"]["lo"]) == mp.mpf(1) and mp.mpf(r2["E_min"]["hi"]) == mp.mpf(1)
    # N=3, delta=2 -> exact E_min = 4.0 (2x U(N))
    r5 = t1[4]
    assert r5["N"] == 3 and r5["delta"] == "2"
    assert mp.mpf(r5["E_min"]["lo"]) <= mp.mpf(4) <= mp.mpf(r5["E_min"]["hi"])
    # Strict dominance over U(N) for all 8 rows
    for row in t1:
        assert mp.mpf(row["ratio_vs_UN"]["lo"]) > mp.mpf(1)


def test_table2_nonabelian_bianchi_free_group_and_17_over_7():
    data = _load_cert()
    bg = data["bianchi_free_group"]
    assert bg["free_group_lassos_verified"] is True
    assert bg["d4_tet_count"] == 3 and bg["d4_tet_other_faces"] == 9
    assert bg["d4_oct_count"] == 3 and bg["d4_oct_other_faces"] == 21
    assert bg["d4_33_total_star"] == 31 and bg["d4_33_pairwise_disjoint"] is True
    assert bg["z4_cube_count"] == 4 and bg["z4_total_star"] == 21
    t2 = data["table2_bianchi_star_floors"]
    assert len(t2) == 8
    # D4 3+3 gain over Z4 4-cube exceeds 1.349 for SU(2) and SU(3) at delta=1/2
    assert mp.mpf(t2[2]["gain_vs_Z4"]["lo"]) > mp.mpf("1.349")
    assert mp.mpf(t2[5]["gain_vs_Z4"]["lo"]) > mp.mpf("1.345")


def test_table3_fp_clique_hierarchy_and_d4_compact_star_dominance():
    data = _load_cert()
    t3 = data["table3_kp_fp_polymer_thresholds"]
    assert len(t3) == 8
    # Strict KP > Dob > FP ordering on ALL 8 rows (including singleton-clique block rows 7-8!)
    for row in t3:
        assert mp.mpf(row["alpha_FP"]["hi"]) < mp.mpf(row["alpha_Dob"]["lo"])
        assert mp.mpf(row["alpha_Dob"]["hi"]) < mp.mpf(row["alpha_KP"]["lo"])
    # D4 3-tet beats both Z4 4-cube and D4 3+3 in critical beta_LF at SU(3), delta=1/2
    beta_z4 = mp.mpf(t3[0]["beta_LF_FP"]["lo"])
    beta_d4t = mp.mpf(t3[1]["beta_LF_FP"]["hi"])
    beta_d433 = mp.mpf(t3[2]["beta_LF_FP"]["lo"])
    assert beta_d4t < beta_d433 < beta_z4
    assert mp.mpf(t3[1]["gain_vs_Z4_beta"]["lo"]) > mp.mpf("1.35")
    # Block-level B2(D4) Voronoi (Delta=24) beats B2(Z4) Moore (Delta=80) by > 1.4x
    assert t3[6]["Delta"] == 80 and t3[7]["Delta"] == 24
    assert mp.mpf(t3[7]["gain_vs_Z4_beta"]["lo"]) > mp.mpf("1.41")
