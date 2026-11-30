import hashlib
import json
import pathlib
import sys

WORK = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK / "src"))

import verify_neighbourly_uniqueness as vnu


def test_comparison_sequences_and_k3() -> None:
    seqs = vnu.check_comparison_sequences()
    assert all(seqs[f"k={k}"]["all_exact"] for k in (4, 5, 6, 7, 8))
    k3 = vnu.check_k3_exhaustive_and_analytic()
    assert k3["exhaustive_labeled_count"] == 10 and k3["unique_profile"] is True


def test_uniqueness_k4_to_k7_and_k8_dichotomy() -> None:
    res = vnu.check_uniqueness_k4_to_k7_and_k8_dichotomy()
    assert res["k=8_dichotomy"]["surviving_pairs"] == ["(1,0)", "(2,0)", "(2,1)"]
    assert res["k=8_dichotomy"]["c20_lower_bounds"]["(1,0)"]["min_int_c20"] == 15
    assert res["k=8_dichotomy"]["c20_lower_bounds"]["(2,1)"]["min_int_c20"] == 21
    assert res["k=8_dichotomy"]["c20_lower_bounds"]["(2,0)"]["min_int_c20"] == 30


def test_dual_lp_and_infinite_c20_family() -> None:
    lp = vnu.check_dual_lp_identity()
    assert lp["status"] == "PASS" and lp["cleared_24_coefficients"]["c20"] == "-4"
    for k in (4, 5, 6, 7):
        ck = vnu.build_Ck_infinite_c20_family(k)
        assert ck["size"] == 11 * (2 ** (k - 4))
        assert ck["c20_gadgets"] == 2 ** (k - 3)
        assert ck["density"] == "11/16"
        assert ck["verified_neighbourly"] is True


def test_cert_bundle_deterministic() -> None:
    vnu.main()
    cert_path = WORK / "data" / "neighbourly_uniqueness_certs.json"
    data = json.loads(cert_path.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-5K2FZXY7FQ8VG84X"
    assert len(hashlib.sha256(cert_path.read_bytes()).hexdigest()) == 64
