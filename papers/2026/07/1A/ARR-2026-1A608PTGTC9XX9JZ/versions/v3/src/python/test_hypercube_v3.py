import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "verify_hypercube_v3.py"
RESULTS = ROOT / "results" / "hypercube_v3_verification.json"


def test_verifier_runs_and_ast_clean():
    proc = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "ZERO_FLOAT_AST_CLEAN" in proc.stdout
    assert "RED_TEAM=24/24" in proc.stdout
    assert RESULTS.exists()


def test_birkhoff_cross_ratios_and_l1_attainment():
    data = json.loads(RESULTS.read_text(encoding="utf-8"))
    assert data["zero_float_ast_clean"] is True
    rows = data["theorem1_2_birkhoff"]["cross_ratio_rows"]
    assert len(rows) == 3
    for r in rows:
        L = r["L"]
        assert r["attaining_quadruples"] == 2 ** L
        assert r["kappa"] == str(3 ** L)
    l1 = data["theorem1_2_birkhoff"]["l1_attainment"]
    assert len(l1) == 6
    assert sum(1 for x in l1 if x["attains_infimum"]) == 2


def test_two_corner_sandwich_and_walsh_inertia():
    data = json.loads(RESULTS.read_text(encoding="utf-8"))
    t3 = data["theorem3_sharpness"]
    assert t3["sandwich_count"] == 30
    assert len(t3["comparison_rows"]) == 4

    t4 = data["theorem4_walsh_inertia"]
    assert t4["walsh_checks"] == 12
    for ic in t4["inertia_checks"]:
        N = ic["dim"]
        if ic["regime"] == "ferro_c3":
            assert ic["inertia"] == [N, 0, 0]
        elif ic["regime"] == "zero_c1":
            assert ic["inertia"] == [1, 0, N - 1]
        else:
            assert ic["inertia"] == [N // 2, N // 2, 0]


def test_red_team_and_deterministic_hash():
    d1 = json.loads(RESULTS.read_text(encoding="utf-8"))
    assert d1["red_team"]["rejected"] == 24
    assert d1["red_team"]["total_attacks"] == 24
    h1 = d1["master_sha256"]
    subprocess.run([sys.executable, str(SCRIPT)], check=True, capture_output=True)
    d2 = json.loads(RESULTS.read_text(encoding="utf-8"))
    assert d2["master_sha256"] == h1
