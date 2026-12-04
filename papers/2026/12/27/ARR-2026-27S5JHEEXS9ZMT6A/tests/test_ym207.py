"""4/4 pytest suite for YM-207 (ARR-2026-27S5JHEEXS9ZMT6A)."""
import ast
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
CERT_PY = HERE / "certify_ym207.py"
CERT_JSON = HERE / "certified_ym207.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float literal: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("Forbidden float() call")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for m in mods:
                if m.split(".")[0] in ("numpy", "scipy", "math"):
                    raise AssertionError(f"Forbidden module import: {m}")


def test_exact_24_rows_and_1chain_zero_residual():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-27S5JHEEXS9ZMT6A"
    assert data["total_rows"] == 24
    assert len(data["table1_triangulation"]) == 8
    assert len(data["table2_bundling"]) == 8
    assert len(data["table3_stokes_dichotomy"]) == 8
    for r in data["table1_triangulation"]:
        assert r["bdy_err"] == "0"
    by_orb = {r["orbit"]: r for r in data["table1_triangulation"]}
    assert by_orb["Planar_Rhombus_60_120"]["lam1_area"] == "2"
    assert by_orb["Bent_Chair_2_4"]["lam1_area"] == "2"
    assert by_orb["Planar_Square_90"]["n_root_chords"] == 0
    assert by_orb["Planar_Square_90"]["lam1_area"] == "4"
    assert by_orb["Planar_2x2_Triangle_6"]["lam1_area"] == "4"
    assert by_orb["Planar_Hexagon_6"]["lam1_area"] == "6"


def test_skew_bundling_dichotomy():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    base = {r["action"]: r for r in data["table2_bundling"] if r["mode"] == "base_aligned"}
    assert base["D4_Sym_Rhombus"]["net_win"] is True
    assert base["D4_Sym_Oa4"]["net_win"] is True
    assert base["D4_Sym_Square"]["net_win"] is False


def test_nonabelian_su2_stokes_convergence():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    stokes_rows = data["table3_stokes_dichotomy"][:4]
    for r in stokes_rows:
        lo = float(r["val_3"])
        hi = float(r["val_4"])
        assert 0.95 < lo <= hi < 1.05, f"Non-O(theta^2) ratio: {r}"
