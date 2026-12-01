"""Adversarial pytest suite for hbar-perfect-edmonds-clifford."""

from fractions import Fraction
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "python"))

import verify_hbar_clifford as vhc  # noqa: E402


def test_ast_zero_float_purity() -> None:
    audit = vhc.cert5_ast_zero_float_audit(ROOT / "python" / "verify_hbar_clifford.py")
    assert audit["ast_pure_zero_float"] is True
    assert audit["float_literals"] == 0
    assert audit["float_calls"] == 0
    assert audit["forbidden_imports"] == []


def test_edmonds_majorana_line_graphs() -> None:
    res = vhc.cert1_edmonds_majorana_line_graphs()
    assert res["line_graphs"]["L(K_5)"]["theta_over_beta"] == "5/4"
    assert res["line_graphs"]["L(K_6)"]["vertices"] == 15
    assert res["line_graphs"]["L(K_6)"]["qubits"] == 2
    assert res["line_graphs"]["L(K_8)"]["vertices"] == 28
    assert res["line_graphs"]["L(K_8)"]["qubits"] == 3
    assert res["non_h_perfect_certificates"]["L(K_5)"]["blossom_gap"] == "1/2"
    assert res["non_h_perfect_certificates"]["L(K_7)"]["blossom_gap"] == "1/2"


def test_menon_sym2_conservation_and_hadamard() -> None:
    res = vhc.cert2_symplectic_sym2_menon_family()
    assert res["G_3"]["srg"] == [16, 10, 6, 6]
    assert res["G_3"]["sym2_36x36_exact_identity_verified"] is True
    assert res["G_3"]["theta_over_beta"] == "4/3"
    assert res["G_4"]["srg"] == [64, 36, 20, 20]
    assert res["G_4"]["theta_over_beta"] == "8/5"
    assert res["G_5"]["srg"] == [256, 136, 72, 72]
    assert res["G_5"]["theta_over_beta"] == "16/9"


def test_clifford_square_and_odd_antiholes() -> None:
    res = vhc.cert3_clifford_square_and_odd_antiholes(ROOT / "data")
    assert res["C_7_bar"]["self_duality_S_C7bar_iso_C7bar"] is True
    for m in [7, 9, 11, 13, 15]:
        entry = res[f"C_{m}_bar"]
        assert entry["clifford_square_is_Cm2"] is True
        assert entry["topological_prod_B_eq_plus_I"] is True
        assert entry["fendley_prod_eq_minus_Zall"] is True
        assert entry["strictly_gt_2"] is True


def test_m8_star_exact_qsqrt2_and_m9b() -> None:
    res = vhc.cert4_m8_star_and_minimal_forbidden()
    m8 = res["M_8_star"]
    assert m8["c7_bar_free"] is True
    assert m8["alpha_unweighted_eq_beta_eq_theta_eq_chibar"] == 3
    assert m8["alpha_weighted_exhaustive_256"] == 3
    assert m8["symbolic_det_H2_minus_28_plus_20sqrt2_eq_0"] is True
    assert m8["symbolic_nullity"] == 2
    assert Fraction(m8["integer_witness_exact_num"], m8["integer_witness_exact_den"]) > 3
    assert res["M_10_star_unweighted_twin"]["alpha_unweighted_exhaustive_1024"] == 3
    m9b = res["M_9b_claw_free"]
    assert m9b["alpha_exhaustive_512"] == 2
    assert m9b["c7_bar_free_all_36"] is True
    assert Fraction(m9b["integer_witness_exact_num"], m9b["integer_witness_exact_den"]) > 2


def test_adversarial_c5_cannot_beat_two() -> None:
    """Adversarial falsification check: C_5 is hbar-perfect (beta = 2); test C_5 cubic Majorana realization."""
    gs = vhc.majorana_paulis(2)
    As = []
    for j in range(5):
        ph1, x1, z1, qq = vhc.pauli_mul(gs[j], gs[(j + 1) % 5])
        ph2, x2, z2, _ = vhc.pauli_mul((x1, z1, qq), gs[(j + 2) % 5])
        As.append(((1 + ph1 + ph2) & 3, (x2, z2, qq)))
    # Test multiple basis & superposition integer states: all must satisfy sum <A_j>^2 <= 2 * ||psi||^4!
    for re_v, im_v in [
        ([1, 0, 0, 0], [0, 0, 0, 0]),
        ([1, 1, 1, 1], [0, 0, 0, 0]),
        ([2, -1, 3, 1], [1, 2, -1, 0]),
        ([3, 2, -2, 5], [-1, 3, 1, -2]),
    ]:
        n2 = sum(a * a + b * b for a, b in zip(re_v, im_v))
        tot = sum(vhc.pauli_expectation_int(p, ph, re_v, im_v) ** 2 for ph, p in As)
        assert tot <= 2 * n2 * n2


def test_verification_summary_reproducible() -> None:
    path = ROOT / "data" / "verification_summary.json"
    assert path.exists()
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["cert5_ast_zero_float_audit"]["ast_pure_zero_float"] is True
    assert len(data["master_sha256"]) == 64
