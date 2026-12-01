import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

import verify_sumset_undershoot_noncm_sharp as v


def test_ast_zero_float_audit():
    v.run_ast_audit()


def test_boundary_collisions_and_cm_overshoot():
    r_cm = v.analyze_set([0, 2, 8, 11])
    assert r_cm["tau"] == 0 and r_cm["mass"] == 18 and r_cm["tots"][0] == (1, 19)
    r_bg = v.analyze_set([0, 5, 9, 11, 20])
    assert r_bg["tau"] == 4 and r_bg["mass"] == 74 and r_bg["failing"] == [(3, [24])] and not r_bg["overshoot"]


def test_strict_d28_5elem_witnesses():
    cases = [
        ([0, 2, 5, 9, 28], 253, 3, 252, [8]),
        ([0, 7, 15, 16, 28], 180, 3, 178, [36]),
        ([0, 2, 9, 10, 28], 255, 3, 251, [8]),
        ([0, 6, 11, 18, 28], 146, 3, 143, [44]),
    ]
    for A, M, h, tot_h, F_h in cases:
        r = v.analyze_set(A)
        assert not r["overshoot"] and r["mass"] == M
        assert dict(r["tots"])[h] == tot_h
        assert dict(r["failing"])[h] == F_h


def test_cli_end_to_end():
    res = subprocess.run(
        [sys.executable, "-W", "error", str(SRC / "verify_sumset_undershoot_noncm_sharp.py")],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    assert "OVERALL: ALL PASS" in res.stdout
    assert (ROOT / "data" / "sumset_undershoot_noncm_sharp_certs.json").exists()
