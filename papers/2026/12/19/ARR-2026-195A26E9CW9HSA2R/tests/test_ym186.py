"""Adversarial pytest suite (4/4 tests) for YM-186 (ARR-2026-195A26E9CW9HSA2R)."""

from __future__ import annotations

import json
import pathlib
import sys
import uuid
from fractions import Fraction
from mpmath import mp

CODE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(CODE_DIR))
import certify_ym186 as cy

CROCKFORD = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"


def _crockford_prefix(u: uuid.UUID) -> str:
    n = u.int
    chars = []
    for _ in range(26):
        chars.append(CROCKFORD[n & 31])
        n >>= 5
    return "".join(reversed(chars))[:16]


def test_1_zero_float_ast_and_uuid_crockford_integrity():
    audit = cy.ast_zero_float_audit(CODE_DIR / "certify_ym186.py")
    assert audit["float_literals"] == []
    assert audit["float_calls"] == []
    assert audit["banned_imports"] == []

    data = json.loads((CODE_DIR / "certified_ym186.json").read_text(encoding="utf-8"))
    rec_uuid = uuid.UUID(data["record_id"].split(":")[-1])
    assert data["paper_id"] == "ARR-2026-" + _crockford_prefix(rec_uuid)
    assert data["total_rows"] == 24
    assert len(data["table1_geometry_8rows"]) == 8
    assert len(data["table2_coupling_sweep_8rows"]) == 8
    assert len(data["table3_budget_ablation_8rows"]) == 8


def test_2_live_d4_L4_and_L6_wv16_two_covering_and_zero_40():
    # Live independent verification on L=4 and L=6 periodic 4D D_4!
    for L in (4, 6):
        d4 = cy.build_d4_torus_L(L)
        assert d4["nV"] == (L ** 4) // 2
        assert d4["nE"] == 12 * d4["nV"]
        assert d4["nT"] == 32 * d4["nV"]
        ec = d4["edge_color"]
        I12 = [e for e in range(d4["nE"]) if ec[e] in (1, 2)]
        assert len(I12) == 8 * d4["nV"]
        # Check exact 2-covering of W_v16(v) on L
        deg12 = [0] * d4["nV"]
        for e in I12:
            u, v = d4["edges"][e]
            deg12[u] += 1
            deg12[v] += 1
        assert all(d == 16 for d in deg12)

    geom = cy.build_and_verify_wv16_and_b16_d4()
    assert geom["wv16_star_types"] == {(2, 1): 32, (8, 0): 8}
    assert geom["wv16_star_types"].get((4, 0), 0) == 0
    assert geom["wv16_star_types"].get((1, 0), 0) == 0
    assert geom["wv16_star_types"].get((4, 2), 0) == 0
    assert geom["anchor_groups"] == {"nM3": 64, "nM2": 96, "nU1": 64}
    assert geom["b16_star_types"] == {(16, 8): 1, (4, 2): 12, (4, 0): 12, (1, 0): 16}


def test_3_independent_shattering_one_twelfth_and_monotonicity():
    data = json.loads((CODE_DIR / "certified_ym186.json").read_text(encoding="utf-8"))
    t2 = data["table2_coupling_sweep_8rows"]
    # Verify strict monotonicity of alpha_merged across increasing beta milestones
    alphas = [mp.mpf(r["alpha_merged_hi"]) for r in t2]
    for i in range(len(alphas) - 1):
        assert alphas[i] < alphas[i + 1] < mp.mpf(1)

    # Independent fresh probe at an interior coupling beta = 337/1000 = 0.33700 (> 1/12!)
    geom = cy.build_and_verify_wv16_and_b16_d4()
    probe = cy.certify_wv16_wilson_iv(Fraction(337, 1000), geom, M_boxes=24, n_sub_q=16)
    assert probe["certified"] is True
    assert probe["exceeds_one_twelfth"] is True
    assert mp.mpf(probe["cos_psi_iv"][0]) > mp.mpf(1) / mp.mpf(12)
    assert mp.mpf(probe["alpha_merged_hi"]) < mp.mpf(90) / mp.mpf(100)


def test_4_multistar_merger_decisiveness_and_zq_jensen_improvement():
    data = json.loads((CODE_DIR / "certified_ym186.json").read_text(encoding="utf-8"))
    t2 = {r["milestone"]: r for r in data["table2_coupling_sweep_8rows"]}
    t3 = {r["component"]: r for r in data["table3_budget_ablation_8rows"]}

    # At beta = 0.34436 (8609/25000): unmerged fails (>1), merged certifies (<1)!
    r344 = t2["Wv16_max_record"]
    assert mp.mpf(r344["alpha_sep_hi"]) > mp.mpf(1)
    assert mp.mpf(r344["alpha_merged_hi"]) < mp.mpf(1)
    assert mp.mpf(r344["cos_psi_iv"][0]) > mp.mpf(1) / mp.mpf(12)
    assert mp.mpf(r344["m_ds_graph_lo"]) > mp.mpf(0)

    # Verify exact Z_Q-Variance Jensen improvement: cost_T1 < cost_T1_naive at both points
    c335 = t3["cost_T1_vs_naive"]["beta_033500"]
    c344 = t3["cost_T1_vs_naive"]["beta_034436"]
    assert mp.mpf(c335[0]) < mp.mpf(c335[1])
    assert mp.mpf(c344[0]) < mp.mpf(c344[1])

    # Verify additive budget closure: T1 + T2 + dg_21 + dg_80 <= alpha_merged_hi + tiny rounding slack
    for key, col in [("Strict_over_1_12", "beta_033500"), ("Wv16_max_record", "beta_034436")]:
        s = (
            mp.mpf(t3["T1_merged_hi"][col])
            + mp.mpf(t3["T2_merged_hi"][col])
            + mp.mpf(t3["dg_21_2stars_hi"][col])
            + mp.mpf(t3["dg_80_4partners_hi"][col])
        )
        assert abs(s - mp.mpf(t2[key]["alpha_merged_hi"])) < mp.mpf(1) / mp.mpf(10000)
