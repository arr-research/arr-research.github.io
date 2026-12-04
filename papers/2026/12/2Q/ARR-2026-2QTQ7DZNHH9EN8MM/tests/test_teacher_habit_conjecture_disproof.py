import hashlib
import json
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_teacher_habit_conjecture_disproof as v


def test_ast_audit():
    assert v.self_ast_audit() == (0, 0, 0)


def test_pillar_1_superexp_disproof():
    p1 = v.verify_superexp_disproof()
    assert p1["pass"] is True
    assert len(p1["dp_verified_cases"]) == 9


def test_pillar_2_exp4_and_cascade():
    p2 = v.verify_exp4_disproof_and_cascade()
    assert p2["pass"] is True
    assert p2["D_6_at_n18_positive"] > 0
    assert len(p2["dp_verified_19_to_30"]) == 12
    assert p2["C10_i9_entrywise_neg_at_k"] == 25
    assert set(p2["cascade_exact_brackets"].keys()) == {"C2_star", "C3_star", "C4_star", "C5_star"}


def test_pillar_3_general_Ak_and_k4():
    p3 = v.verify_general_Ak_and_k4()
    assert p3["pass"] is True
    assert p3["k4_unique_exception"] == {"n": 7, "i": 4, "W_4_proportional": -8, "D_4_original": 0}


def test_report_canonical_digest():
    cert_path = Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
    stored = json.loads(cert_path.read_text(encoding="utf-8"))
    fresh = v.build_report()
    assert fresh == stored
    payload = {k: val for k, val in stored.items() if k != "sha256"}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    assert hashlib.sha256(canonical).hexdigest() == stored["sha256"]
