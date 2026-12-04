import hashlib
import json
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_szf_affine_projective as v


def test_ast_audit():
    assert v.self_ast_audit() == (0, 0, 0)


def test_prime_power_filter():
    assert [q for q in range(2, 26) if v.is_prime_power(q)] == [
        2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25
    ]


def test_m1_realizations_and_u2q():
    m1 = v.verify_m1_realizations_and_u2q()
    assert m1["pass"] is True
    assert m1["u26_verified"] is True and m1["u26_loops"] == 4
    assert m1["ag22_verified"] is True
    assert m1["fano_pg22_verified"] is True and m1["fano_loops"] == 3 and m1["fano_flat_count"] == 16


def test_m2_lemma_repairs_and_pg():
    m2 = v.verify_m2_lemma_repairs_and_pg()
    assert m2["pass"] is True
    assert m2["ag32_paper_vs_true"] == [7, 14]
    assert m2["ag_line_excess_prime_power_pairs"] == 104
    assert m2["pg2_prime_power_planes_checked"] == 13
    assert m2["pg3plus_prime_power_geometries_checked"] == 98
    assert m2["pg32_pts_vs_lines"] == [15, 35]


def test_report_canonical_digest():
    cert_path = Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
    stored = json.loads(cert_path.read_text(encoding="utf-8"))
    fresh = v.build_report()
    assert fresh == stored
    payload = {k: val for k, val in stored.items() if k != "sha256"}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    assert hashlib.sha256(canonical).hexdigest() == stored["sha256"]
