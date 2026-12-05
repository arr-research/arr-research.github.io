import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CERT = ROOT / "code" / "certify_ym215.py"
OUT = ROOT / "data" / "certified_ym215.json"


def _load():
    if not OUT.exists():
        res = subprocess.run([sys.executable, str(CERT)], capture_output=True, text=True, check=True)
        assert "CERTIFIED_YM215_OK" in res.stdout
    return json.loads(OUT.read_text(encoding="utf-8"))


def test_ast_zero_float_and_row_count():
    data = _load()
    assert data["paper_id"] == "ARR-2026-0H54CWCGV782VRRK"
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0, "forbidden_imports": 0}
    assert data["total_rows"] == 26
    assert len(data["table1"]) == 10
    assert len(data["table2"]) == 8
    assert len(data["table3"]) == 8


def test_table1_osrp_hyperplane_classification():
    data = _load()
    t1 = data["table1"]
    # Exact 5 orbit counts: 32 triangles, 72 + 18 + 144 + 48 = 282 four-link loops
    counts = {r["orbit"]: r["n_per_site"] for r in t1[:5]}
    assert counts == {
        "Triangles": 32,
        "Bent_Tetra_2_2": 72,
        "Planar_Square_90": 18,
        "Bent_Chair_2_4": 144,
        "Planar_Rhombus_60_120": 48,
    }
    # Under Pi_0: first 4 YES, Rhombus NO (12/12 non-symmetric!)
    for r in t1[:4]:
        assert r["plane"] == "Pi_0" and r["os_rp_pos_w"] == "YES" and r["n_nonsym"] == 0
    assert t1[4]["orbit"] == "Planar_Rhombus_60_120" and t1[4]["os_rp_pos_w"] == "NO" and t1[4]["n_nonsym"] == 12
    # Under Pi_diag: Triangles is YES* (8/8 symmetric via disjoint bisecting links), ALL 4 four-link orbits fail!
    assert t1[5]["orbit"] == "Triangles" and t1[5]["plane"] == "Pi_diag" and t1[5]["n_cross"] == 8 and t1[5]["n_sym"] == 8 and t1[5]["n_nonsym"] == 0 and t1[5]["os_rp_pos_w"] == "YES*"
    for r in t1[6:]:
        assert r["plane"] == "Pi_diag" and r["os_rp_pos_w"] == "NO" and r["n_nonsym"] > 0


def test_table2_universal_optical_equipartition_and_ghost_freedom():
    data = _load()
    t2 = data["table2"]
    for r in t2:
        if r["L"] == 2:
            assert r["V"] == 8 and r["E1_exact_rat"] == "85/8"
        else:
            assert r["V"] == 128 and r["E1_exact_rat"] == "1405/128"
        assert float(r["eq_err_hi"]) < 1e-22
        assert float(r["max_rump_q"]) < 1e-18
        assert float(r["lam_opt_0_lo"]) > 1.0
        assert float(r["lam_min_nz_lo"]) > 0.5


def test_table3_all_sun_scaling():
    data = _load()
    t3 = data["table3"]
    # Row 2 is SU(3): c1_act(L=4) = 1405/96 = 14.63542, c1_act(inf) = 44/3
    su3 = t3[1]
    assert su3["group"] == "SU(3)"
    assert su3["c1_act_L4_rat"] == "1405/96"
    assert su3["c1_act_inf_rat"] == "44/3"
    for r in t3:
        assert float(r["c1_wil_tri_L4_lo"]) <= float(r["c1_wil_tri_L4_hi"])
        assert float(r["c1_rh_tri_L4_lo"]) <= float(r["c1_rh_tri_L4_hi"])
