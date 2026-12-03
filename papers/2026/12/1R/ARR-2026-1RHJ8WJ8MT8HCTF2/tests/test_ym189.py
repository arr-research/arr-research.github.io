import ast
import json
import pathlib
import sys
import uuid
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import certify_ym189 as c189  # noqa: E402


def crockford_prefix(u: uuid.UUID, length: int = 16) -> str:
    alphabet = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
    num = u.int
    out = []
    while num:
        num, rem = divmod(num, 32)
        out.append(alphabet[rem])
    return "".join(reversed(out)).rjust(26, "0")[:length]


def test_zero_float_and_uuid_integrity():
    src = (ROOT / "certify_ym189.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = []
    float_calls = []
    banned_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits.append(node.lineno)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls.append(node.lineno)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names = (
                [a.name for a in node.names]
                if isinstance(node, ast.Import)
                else ([node.module] if node.module else [])
            )
            for nm in names:
                if nm and nm.split(".")[0] in {"numpy", "scipy", "math"}:
                    banned_imports.append((node.lineno, nm))
    assert float_lits == [], f"Float literals found: {float_lits}"
    assert float_calls == [], f"float() calls found: {float_calls}"
    assert banned_imports == [], f"Banned imports found: {banned_imports}"

    rec_uuid = uuid.UUID(c189.RECORD_ID.split(":")[-1])
    assert rec_uuid.version == 4
    assert c189.PAPER_ID == f"ARR-2026-{crockford_prefix(rec_uuid)}"
    ver_uuid = uuid.UUID(c189.VERSION_ID.split(":")[-1])
    assert ver_uuid.version == 4


def test_certified_json_and_live_d4_geometry():
    data = json.loads((ROOT / "certified_ym189.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == c189.PAPER_ID
    assert data["record_id"] == c189.RECORD_ID
    assert data["version_id"] == c189.VERSION_ID
    assert data["total_rows"] == 24
    assert len(data["table1_geometry_and_thresholds"]) == 8
    assert len(data["table2_su2_sweep"]) == 8
    assert len(data["table3_su3_sweep"]) == 8

    geom = c189.audit_d4_sym_square_geometry_L4()
    assert geom == data["geometry_audit_L4"]
    assert geom["nV_L4"] == 128
    assert geom["nE_L4"] == 1536
    assert geom["nT_L4"] == 4096
    assert geom["nS_L4"] == 2304
    assert geom["sq_monochromatic_counts"] == {"C0": 768, "C1": 768, "C2": 768}
    assert geom["tris_per_link"] == 8
    assert geom["sq90_per_link"] == 6
    assert geom["tri_sq_overlap"] == 0
    assert geom["V24_size"] == 24
    assert geom["V24_k_cov"] == 2
    assert geom["V24_tri_21"] == 96
    assert geom["V24_sq_22"] == 72
    assert geom["V24_ext_tri"] == 96
    assert geom["V24_ext_sq"] == 144
    assert geom["V24_ext_overlap"] == 0
    assert geom["V24_max_plaqs_per_internal_pair"] == 1


def test_fresh_rational_probes_su2_and_su3():
    # Fresh SU(2) probe not in Table 2: beta = 1/15
    p2 = c189.certify_su2_row(Fraction(1, 15), n_r=16)
    assert float(p2["alpha_v24"].b) < float(p2["alpha_1link_p"].a)
    assert float(p2["alpha_v24"].b) < 1.0
    assert float(p2["alpha_1link_p"].b) < 1.0

    # Fresh SU(3) probe not in Table 3: beta = 11/100
    p3 = c189.certify_su3_row(Fraction(11, 100))
    assert float(p3["alpha_v24"].b) < float(p3["alpha_1link_p"].a)
    assert float(p3["alpha_v24"].b) < 1.0
    assert float(p3["lam1_lo"].a) > 1.7


def test_frontier_decisiveness_and_hierarchy():
    data = json.loads((ROOT / "certified_ym189.json").read_text(encoding="utf-8"))
    su2_r8 = data["table2_su2_sweep"][-1]
    assert su2_r8["beta_exact"] == "2131/20000"
    assert Fraction(su2_r8["alpha_V24_hi"]) < 1
    assert Fraction(su2_r8["alpha_1link_P_hi"]) > 1
    assert Fraction(su2_r8["alpha_W1_nolam_hi"]) > 1
    assert Fraction(su2_r8["vs_BE_lo"]) > Fraction(298, 100)

    su3_r8 = data["table3_su3_sweep"][-1]
    assert su3_r8["beta_exact"] == "14647/100000"
    assert Fraction(su3_r8["alpha_V24_hi"]) < 1
    assert Fraction(su3_r8["alpha_1link_P_hi"]) > 1
    assert Fraction(su3_r8["tilt_L1_hi"]) > 1
    assert Fraction(su3_r8["vs_BE_lo"]) > Fraction(1822, 1000)

    for row in data["table2_su2_sweep"] + data["table3_su3_sweep"]:
        assert row["certified_V24"] is True
        assert Fraction(row["alpha_V24_hi"]) < Fraction(row["alpha_1link_P_hi"])
