import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "verify_ising_v4.py"
RESULTS = ROOT / "results" / "ising_v4_verification.json"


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


def test_theorem1_and_theorem2_exact_invariants():
    data = json.loads(RESULTS.read_text(encoding="utf-8"))
    assert data["zero_float_ast_clean"] is True
    t1 = data["theorem1_z2_field"]
    assert t1["regimes_verified"] == 4
    assert t1["max_open_residual"] == "0"
    assert t1["max_periodic_residual"] == "0"
    t2 = data["theorem2_os_gns"]
    assert t2["horizons_verified"] == 4
    for h in t2["horizons"]:
        T = h["T"]
        assert h["algebra_dim"] == 2 ** (T + 1)
        assert h["gram_rank"] == 2
        assert h["nullspace_dim"] == 2 ** (T + 1) - 2
        assert h["explicit_null_basis_rank"] == h["nullspace_dim"]
        assert h["factorization_residual"] == "0"


def test_theorem3_potts_and_theorem4_ladder():
    data = json.loads(RESULTS.read_text(encoding="utf-8"))
    t3 = data["theorem3_potts"]
    assert len(t3["path_checks"]) == 4
    assert all(p["max_residual"] == "0" for p in t3["path_checks"])
    assert t3["antiferro_grid_points"] == 48
    for row in t3["floor_rows"]:
        if row["q"] >= 3:
            assert row["strictly_above_floor"] is True

    t4 = data["theorem4_ladder"]
    assert t4["ferro_grid_points"] == 25
    assert t4["rank1_at_x1_verified"] is True
    assert len(t4["antiferro_signature_checks"]) == 3
    assert all(c["signature"] == "(+, +, -, -)" for c in t4["antiferro_signature_checks"])


def test_red_team_and_deterministic_hash():
    data1 = json.loads(RESULTS.read_text(encoding="utf-8"))
    assert data1["red_team"]["rejected"] == 24
    assert data1["red_team"]["total_attacks"] == 24
    h1 = data1["master_sha256"]
    subprocess.run([sys.executable, str(SCRIPT)], check=True, capture_output=True)
    data2 = json.loads(RESULTS.read_text(encoding="utf-8"))
    assert data2["master_sha256"] == h1
