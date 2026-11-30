import sys
from pathlib import Path
import pytest

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))
import verify_derand_sunflower_sharp as vs


@pytest.fixture(scope="module")
def all_certs():
    return vs.run_all()


def test_ast_zero_float_purity(all_certs):
    assert all_certs["ast_zero_float_audit"] == {"float_literals": 0, "float_calls": 0, "div_ops": 0}


def test_method_of_moments_barrier(all_certs):
    c1 = all_certs["certificates"][0]
    assert c1["brute_force_instances"] == 5
    assert c1["sharp_thresholds_checked"] == 48
    assert c1["four_thirds_quad_bernoulli_checked"] == 48


def test_stirling_drop_forensic_and_repair(all_certs):
    c2 = all_certs["certificates"][1]
    assert c2["total_partitions_audited"] == 4360
    assert c2["cavalar_l1128_dropped_factor_p8_m4"] == 105


def test_even_and_odd_twise_codes(all_certs):
    c3 = all_certs["certificates"][2]
    assert c3["dual_bch_15_8_t4_tuples_checked"] == 1365
    assert c3["dual_golay_23_11_8_t6_exact_eq"] == 2048
    assert c3["ext_golay_24_12_8_self_dual_t7_exact_eq"] == 4096
    assert c3["ext_golay_vs_even6_gain"] == 1771


def test_unified_even_odd_krawtchouk_and_seal(all_certs):
    c4 = all_certs["certificates"][3]
    assert c4["pascal_gap_pairs_checked"] == 188
    assert all_certs["paper_id"] == "ARR-2026-4AFZZAA4FM8DCR4W"
    assert len(all_certs["sha256"]) == 64
