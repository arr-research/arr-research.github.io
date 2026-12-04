import hashlib
import json
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_regular_semilattice_designs_t2_lp_complete as v


def test_ast_audit():
    assert v.self_ast_audit() == (0, 0, 0)


def test_m1_and_m2():
    m1 = v.check_m1_paper_examples()
    assert m1["pass"] is True and m1["examples_verified"] == 6
    m2 = v.check_m2_unified_schemes()
    assert (
        m2["pass"] is True
        and m2["schemes_verified"] == 25
        and m2["over_half_rank_qjohnson_count"] == 4
        and m2["short_qjohnson_grid_checked"] == 80
    )


def test_m3_hamming_families():
    m3 = v.check_m3_hamming_infinite_families()
    assert (
        m3["pass"] is True
        and m3["v_ary_pairs_verified"] == 25
        and m3["low_r_polys_certified"] is True
        and m3["remark_3_2_j_inv_coeffs"] == {"3": "1/2", "4": "5/2", "5": "8", "6": "21"}
    )


def test_m4_balanced_johnson():
    m4 = v.check_m4_balanced_johnson_family()
    assert m4["pass"] is True and m4["low_r_polys_certified"] is True


def test_report_canonical_digest():
    cert_path = Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
    stored = json.loads(cert_path.read_text(encoding="utf-8"))
    fresh = v.build_report()
    assert fresh == stored
    payload = {k: val for k, val in stored.items() if k != "sha256"}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    assert hashlib.sha256(canonical).hexdigest() == stored["sha256"]
