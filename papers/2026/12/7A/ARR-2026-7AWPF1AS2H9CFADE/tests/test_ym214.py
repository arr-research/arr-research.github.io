import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CERT = ROOT / "code" / "certify_ym214.py"
OUT = ROOT / "data" / "certified_ym214.json"


def _load():
    if not OUT.exists():
        res = subprocess.run([sys.executable, str(CERT)], capture_output=True, text=True, check=True)
        assert "CERTIFIED_YM214_R2_OK" in res.stdout
    return json.loads(OUT.read_text(encoding="utf-8"))


def test_ast_zero_float_and_row_count():
    data = _load()
    assert data["paper_id"] == "ARR-2026-7AWPF1AS2H9CFADE"
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0, "forbidden_imports": 0}
    assert data["total_rows"] == 24
    assert len(data["table1"]) == 8
    assert len(data["table2"]) == 8
    assert len(data["table3"]) == 8


def test_table1_true_wiener_norm_barrier_crossing():
    data = _load()
    t1 = data["table1"]
    assert data["global_checks"]["eta_crit_ln2_lo"] == "0.69314"
    assert data["global_checks"]["eta_crit_ln2_hi"] == "0.69315"
    # Under TRUE A_eta norm (||cos|| = e^eta), Direct closes on eta in {0, 3/8} and FAILS on eta >= 3/4!
    for r in t1[:2]:
        assert r["regime"] == "Direct"
        assert r["r_direct_hi"] != "FAIL (>1)"
    for r in t1[2:]:
        assert r["regime"] == "Cascade"
        assert r["r_direct_hi"] == "FAIL (>1)"
        assert float(r["theta0_hi"]) > 1.0
        assert float(r["r_cascade_hi"]) < 1e-5
    # At eta = 3, theta_0 > 38 yet 3-hop cascade encloses f*!
    assert float(t1[-1]["theta0_hi"]) > 38.0
    assert t1[-1]["hops"] == 3


def test_table2_d4_banach_window():
    data = _load()
    t2 = data["table2"]
    for r in t2:
        assert float(r["theta0_rat"]) < 1.0
        assert float(r["kappa_nk_hi"]) < 0.06
        assert float(r["theta_ball_hi"]) < 0.96
        assert float(r["r_star_hi"]) < 3e-4


def test_table3_telescoping_cascade_beats_1step():
    data = _load()
    t3 = data["table3"]
    assert t3[0]["k"] == 0 and t3[0]["eta_dec"] == "0.1500"
    assert float(t3[-1]["theta_same"]) > 6.8
    for r in t3[1:]:
        # Operator-norm monotonicity: L_{k-1->k} >= theta_same(eta_k)
        assert float(r["L_1step"]) >= float(r["theta_same"])
    for r in t3[2:]:
        # Exact 2-step linearized telescoping strictly beats 1-step propagation
        assert float(r["r_tele_hi"]) < float(r["r_1step_hi"])
        assert float(r["gain_lo"]) >= 1.10
    assert float(t3[4]["gain_lo"]) >= 1.50
