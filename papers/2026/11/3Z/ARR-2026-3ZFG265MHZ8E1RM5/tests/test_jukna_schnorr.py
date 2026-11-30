import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import verify_jukna_schnorr as v


def test_theorem1():
    res = v.verify_theorem1_obstruction_and_collapse()
    assert res["status"] == "PASS"
    assert len(res["exponential_cardinality_obstruction_witnesses"]) == 7


def test_theorem2():
    res = v.verify_theorem2_circuit_reductions()
    assert res["status"] == "PASS"
    assert res["circuit_reductions"]["adversarial_random_dags_verified"] == 100


def test_corollaries_thm3_thm4():
    res = v.verify_corollaries_theorem3_and_theorem4()
    assert res["status"] == "PASS"
    # Verify single-monomial Sperner barrier makes Theorem 9 vacuous for Clique_{20, 6} (m = 15)
    c6 = [row for row in res["clique_thm2_vs_thm9_separation"] if row["r"] == 6][0]
    assert c6["thm2_exact_add_bound"] == 38759
    assert c6["unconditional_kl2_floor"] == 8000
    assert c6["thm9_sharpened_ceil_bound"] == 5
    assert c6["thm9_jukna_orig_ceil_bound"] == 3
    c7 = [row for row in res["clique_thm2_vs_thm9_separation"] if row["r"] == 7][0]
    assert c7["ratio_lt_one"] is True  # C(20,7)/Phi(21) < 1 -> trivial bound s >= 1
