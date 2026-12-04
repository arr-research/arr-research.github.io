import ast
import json
import pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
CERT_PY = ROOT / "code" / "certify_ym208.py"
DATA_JSON = ROOT / "data" / "certified_ym208.json"


def test_zero_float_ast():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float)), "Float literal forbidden"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float", "float() call forbidden"
        if isinstance(node, ast.Import):
            for al in node.names:
                assert al.name.split(".")[0] not in ("numpy", "scipy", "math")
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in ("numpy", "scipy", "math")


def test_24_rows_and_theorem1_exact_zero_distortion():
    d = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    assert d["total_rows"] == 24
    assert len(d["table1"]) == 8 and len(d["table2"]) == 8 and len(d["table3"]) == 8
    t1 = d["table1"]
    assert t1[0]["trace_M0"] == "48" and t1[1]["trace_M0"] == "144"
    assert t1[1]["residual_frob2_at_scale"] == "0" and t1[1]["exact_zero_distortion"] is True
    for r in t1[2:5]:
        assert Fraction(r["min_residual_frob2_over_R"]) > 0
        assert r["exact_zero_distortion"] is False
    for r in t1[5:8]:
        assert r["residual_frob2_at_scale"] == "0" and r["exact_zero_distortion"] is True


def test_theorem2_infinite_lattice_5plane_os_rp():
    d = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    assert d["half_plane_x0_eq_half_preserves_D4"] is False
    oa = d["full_5plane_os_audit"]
    for p in ("axis_site_x0_eq_0", "diag_site_sum_eq_0", "diag_mid_sum_eq_2"):
        assert oa[p]["Triangles"]["n_strict_per_cell"] == 0 and oa[p]["Triangles"]["os_rp_preserved"] is True
        assert oa[p]["Bent_Tetra_Cycle_2_2"]["n_strict_per_cell"] == 0 and oa[p]["Bent_Tetra_Cycle_2_2"]["os_rp_preserved"] is True
        assert oa[p]["Planar_Square_90"]["os_rp_preserved"] is True
        assert oa[p]["Planar_Rhombus_60_120"]["os_rp_preserved"] is False
        assert oa[p]["Bent_Chair_2_4"]["os_rp_preserved"] is True
    for p in ("root_site_x0px1_eq_0", "root_link_x0px1_eq_1"):
        assert oa[p]["Triangles"]["os_rp_preserved"] is True
        for f4 in ("Bent_Tetra_Cycle_2_2", "Planar_Square_90", "Planar_Rhombus_60_120", "Bent_Chair_2_4"):
            assert oa[p][f4]["os_rp_preserved"] is False


def test_theorem3_and_4_d3_d4_linear_scaling_and_v24_mass_gap():
    d = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    assert d["exact_max_abs_D3S_BT_minus_3Tri"] == "3/4"
    assert d["exact_max_abs_D4S_BT_minus_3Tri"] == "3/8"
    assert d["v24_neighbor_profile"]["tri_int_sum"] == 8
    assert d["v24_neighbor_profile"]["bt_int_sum"] == 24
    assert d["v24_neighbor_profile"]["bt_ext_sum"] == 48
    t3 = d["table3"]
    for r in t3[:5]:
        al = Fraction(r["alpha"])
        assert Fraction(r["d3_norm_exact"]) == Fraction(12) + Fraction(24) * al
        assert Fraction(r["d4_norm_exact"]) == Fraction(9) + Fraction(15) * al
        assert r["d3_cancel_pct"] == "0.00" and r["d4_cancel_pct"] == "0.00"
        assert Fraction(r["su2_beta_max"]) > 0
        assert Fraction(r["su2_alpha_v24_at_005_hi"]) < 1
        assert Fraction(r["su2_m_ds_at_005_lo"]) > 0
    for r in t3[5:]:
        assert Fraction(r["d3_cancel_pct"]) > 25
        assert Fraction(r["d4_cancel_pct"]) > 30
