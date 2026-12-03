import ast
import json
import pathlib
import sys
import uuid
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import certify_ym191 as c191  # noqa: E402


def crockford_prefix(u: uuid.UUID, length: int = 16) -> str:
    alphabet = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
    num = u.int
    out = []
    while num:
        num, rem = divmod(num, 32)
        out.append(alphabet[rem])
    return "".join(reversed(out)).rjust(26, "0")[:length]


def test_zero_float_and_uuid_integrity():
    src = (ROOT / "certify_ym191.py").read_text(encoding="utf-8")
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

    rec_uuid = uuid.UUID(c191.RECORD_ID.split(":")[-1])
    assert rec_uuid.version == 4
    assert c191.PAPER_ID == f"ARR-2026-{crockford_prefix(rec_uuid)}"
    ver_uuid = uuid.UUID(c191.VERSION_ID.split(":")[-1])
    assert ver_uuid.version == 4


def test_certified_json_and_casimir_audit():
    data = json.loads((ROOT / "certified_ym191.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == c191.PAPER_ID
    assert data["record_id"] == c191.RECORD_ID
    assert data["version_id"] == c191.VERSION_ID
    assert data["total_rows"] == 24
    assert len(data["table1_rep_constants"]) == 8
    assert len(data["table2_universal_sweep"]) == 8
    assert len(data["table3_4d_ym_applications"]) == 8
    assert data["casimir_floor_audit"] == {
        "SU(3)": "32/3",
        "SU(4)": "39/4",
        "SU(5)": "64/5",
        "SU(6)": "21/2",
        "SU(7)": "96/7",
        "SU(8)": "135/8",
    }


def test_fresh_rational_probes_su3_and_su7():
    # Fresh SU(3) probe at s = 9/10 (not in Table 2):
    s_iv = c191.iv_frac(Fraction(9, 10))
    cV = c191.iv_rat(4, 3) * s_iv
    Vmax = (c191.iv.mpf(8) / c191.iv.sqrt(c191.iv.mpf(3))) * s_iv
    l2, l3 = c191.spectral_gaps_suN_iv(3, cV, Vmax, use_split_su3=True)
    assert float(l3.a) > float(l2.b)
    assert float(l3.a) > 1.25

    # Fresh SU(7) probe (not in Table 2, generic N >= 7):
    c2_7 = c191.c2_L2_min_iv(7)
    Vmax7 = c191.iv_rat(17, 20) * c2_7
    cV7 = Vmax7 / (c191.iv.mpf(2) * c191.iv.sqrt(c191.iv.mpf(7)))
    l2_7, l3_7 = c191.spectral_gaps_suN_iv(7, cV7, Vmax7, use_split_su3=False)
    assert float(l3_7.a) > 2.0 * float(l2_7.b)


def test_symsq_record_and_wilson_breakthroughs():
    data = json.loads((ROOT / "certified_ym191.json").read_text(encoding="utf-8"))
    t3 = data["table3_4d_ym_applications"]
    # Row 4: NEW SU(3) D4 Symanzik Square V_24 record at 1577/10000 (> 1.96x BE!):
    r4 = t3[3]
    assert r4["beta_exact"] == "1577/10000"
    assert Fraction(r4["alpha_V24_hi"]) < 1
    assert Fraction(r4["vs_BE_lo"]) > Fraction(196, 100)
    # Row 6 (Z^4 Wilson beta=3/4) & Row 8 (D4 Wilson beta=11/20): 2-block DEAD, 3-block ALIVE!
    assert t3[5]["lam_2blk_lo"] == "DEAD"
    assert Fraction(t3[5]["lam_3blk_lo"]) > Fraction(18, 100)
    assert t3[7]["lam_2blk_lo"] == "DEAD"
    assert Fraction(t3[7]["lam_3blk_lo"]) > Fraction(27, 100)
