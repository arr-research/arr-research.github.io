import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CERT = ROOT / "code" / "certify_ym216.py"
OUT = ROOT / "data" / "certified_ym216.json"


def _load():
    if not OUT.exists():
        res = subprocess.run([sys.executable, str(CERT)], capture_output=True, text=True, check=True)
        assert "CERTIFIED_YM216_OK" in res.stdout
    return json.loads(OUT.read_text(encoding="utf-8"))


def test_ast_zero_float_and_row_count():
    data = _load()
    assert data["paper_id"] == "ARR-2026-7CGHWPRQN19V3RX7"
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0, "forbidden_imports": 0}
    assert data["total_rows"] == 24
    assert len(data["table1"]) == 8
    assert len(data["table2"]) == 8
    assert len(data["table3"]) == 8


def test_table1_zeeman_toeplitz_exact_saturation():
    data = _load()
    t1 = data["table1"]
    for r in t1:
        assert float(r["sat_err_hi"]) < 1e-44
        assert float(r["cot_lo"]) <= float(r["cot_hi"])
        assert float(r["zeeman_abs_lo"]) > 1.0
    gc = data["global_checks"]
    assert float(gc["dimless_z4_over_d4_lo"]) >= 1.393
    assert float(gc["cont_z4_over_d4_lo"]) >= 2.090


def test_table2_all_n_geometric_tower_uniform_closure():
    data = _load()
    t2 = data["table2"]
    assert t2[0]["G_n_rat"] == "1/1"
    assert t2[-1]["n"] == "inf" and t2[-1]["G_n_rat"] == "2"
    for r in t2:
        assert float(r["eps_schur_lo"]) >= 1.63e-4
        assert float(r["eps_zeem_lo"]) > float(r["eps_schur_lo"])
        assert float(r["zeem_gain_lo"]) >= 1.14
    assert float(t2[-1]["zeem_gain_lo"]) >= 1.59


def test_table3_wraparound_tail_decay():
    data = _load()
    t3 = data["table3"]
    tails = [float(r["tail_hi"]) for r in t3]
    assert all(tails[i] > tails[i + 1] for i in range(len(tails) - 1))
    assert float(t3[-1]["tail_hi"]) < 1e-3
    assert float(t3[-1]["rel_pct_hi"]) < 0.13
    assert float(t3[-1]["eps_inf_lo"]) >= 2.80e-4
