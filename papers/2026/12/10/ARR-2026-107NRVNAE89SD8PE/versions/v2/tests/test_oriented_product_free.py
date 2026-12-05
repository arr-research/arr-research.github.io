"""100%-live zero-float pytest suite for OV-78 (ARR-2026-107NRVNAE89SD8PE, v2).

Recomputes the entire 36-group census and Z_2..Z_27 cyclic table live with ZERO
hardcoded expected tables:
  1. Zero-float AST audit (0, 0, 0) on both verifier and test modules.
  2. Live full-dictionary equality against data/verification_report.json plus
     independent SHA-256 recomputation.
  3. Direct theorem-invariant and witness certification on every census group
     and every cyclic group (subgroup closure/normality for rigidity cases,
     involution-pair obstruction, odd-order parity, dihedral/dicyclic laws,
     Frobenius reversal, cyclic interval/pullback envelopes, degenerate Dic_1=Z_4).
  4. Independent shortcut-free exhaustive branch-and-bound cross-check across
     all finite groups of order <= 12.
  5. Complete Lean 4.36.0 axiom audit consistency across all 22 public theorems.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys

WORK_DIR = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK_DIR.joinpath("src")))

import verify_oriented_product_free as ver  # noqa: E402


def _assert_normal_subgroup(elems: set[int], tbl: list[list[int]], inv: list[int], expected_size: int) -> None:
    n = len(tbl)
    assert len(elems) == expected_size
    assert 0 in elems
    for a in elems:
        assert inv[a] in elems
        for b in elems:
            assert tbl[a][b] in elems
    for g in range(n):
        gi = inv[g]
        for h in elems:
            assert tbl[tbl[g][h]][gi] in elems


def test_zero_float_ast_audit() -> None:
    src_path = WORK_DIR.joinpath("src", "verify_oriented_product_free.py")
    test_path = WORK_DIR.joinpath("tests", "test_oriented_product_free.py")
    assert ver.ast_audit(src_path) == (0, 0, 0)
    assert ver.ast_audit(test_path) == (0, 0, 0)


def test_live_recomputation_matches_pinned_report_exactly() -> None:
    live = ver.compute_full_report()
    pinned_path = WORK_DIR.joinpath("data", "verification_report.json")
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    assert live == pinned
    assert live["version"] == 2
    assert live["groups_total"] == 36
    assert live["order_le_14_count"] == 26
    assert len(live["cyclic_table"]) == 26
    body = {k: v for k, v in live.items() if k != "sha256_16"}
    canon = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
    assert hashlib.sha256(canon).hexdigest()[:16] == live["sha256_16"]


def test_direct_group_witnesses_and_structural_theorems() -> None:
    live = ver.compute_full_report()
    groups_map = dict(ver.build_census_groups())
    gdata = live["groups"]

    for name, tbl in groups_map.items():
        inv = ver.verify_group_axioms(tbl)
        invar = ver.group_invariants(tbl, inv)
        row = gdata[name]
        n = row["order"]
        assert n == len(tbl) == invar["order"]

        # Re-verify every recorded witness directly against the Cayley table
        ver.verify_pf_witness(row["w_sym"], tbl, inv, "sym")
        ver.verify_pf_witness(row["w_inv"], tbl, inv, "inv")
        assert len(row["w_sym"]) == row["mu_sym"]
        assert len(row["w_inv"]) == row["mu_inv"]
        if row["mu"] is not None:
            ver.verify_pf_witness(row["w_gen"], tbl, inv, "gen")
            assert len(row["w_gen"]) == row["mu"]
            assert row["mu"] >= row["mu_sym"]
            assert row["mu"] >= row["mu_inv"]
            assert 2 * row["mu"] <= n
            assert (2 * row["mu"] == n) == invar["has_index2_normal"]
        else:
            assert row["mu_lower_bound"] == max(row["mu_sym"], row["mu_inv"])

        # Theorem 2.1(1) half-order coset rigidity: G \ w_sym is an index-2 normal subgroup
        assert (2 * row["mu_sym"] == n) == invar["has_index2_normal"]
        if invar["has_index2_normal"]:
            h2 = set(range(n)) - set(row["w_sym"])
            _assert_normal_subgroup(h2, tbl, inv, n // 2)

        # Theorem 2.1(2) third-order bound & coset rigidity: G \ (S u S^{-1}) is index-3 normal
        assert 3 * row["mu_inv"] <= n
        assert (3 * row["mu_inv"] == n) == invar["has_index3_normal"]
        if invar["has_index3_normal"]:
            s_set = set(row["w_inv"])
            s_inv = {inv[x] for x in s_set}
            assert s_set.isdisjoint(s_inv)
            h3 = set(range(n)) - s_set - s_inv
            _assert_normal_subgroup(h3, tbl, inv, n // 3)

        # Theorem 2.1(3) involution-pair obstruction
        assert 2 * row["mu_inv"] <= n - 1 - row["i2"]

        # Theorem 3.1(1)-(3) trivial/near-trivial classifications
        assert (row["mu_sym"] == 0) == (row["exponent"] in (1, 3))
        assert (row["mu_sym"] == 1) == (n == 2)
        assert (row["mu_inv"] == 0) == (row["exponent"] <= 2)

        # Remark 3.2 odd-order parity gap: every symmetric product-free set has even size
        if n % 2 == 1:
            assert row["mu_sym"] % 2 == 0

    # Theorem 4.1(1)-(3): Generalized dihedral collapse vs generalized dicyclic 1/4-density law
    for k in range(3, 11):
        dname = "S_3" if k == 3 else f"D_{k}"
        hname = f"Z_{k}"
        assert gdata[dname]["mu_inv"] == gdata[hname]["mu_inv"]
        assert 6 * gdata[dname]["mu_inv"] <= gdata[dname]["order"]
        assert 2 * gdata[dname]["mu_sym"] == gdata[dname]["order"]

    ct = live["cyclic_table"]
    for n_param in range(2, 7):
        dic_name = "Q_8" if n_param == 2 else f"Dic_{n_param}"
        dih_name = f"D_{2 * n_param}"
        assert 4 * gdata[dic_name]["mu_inv"] == gdata[dic_name]["order"]
        assert 2 * gdata[dic_name]["mu_inv"] >= 3 * ct[f"Z_{2 * n_param}"]["mu_inv"]
        if dih_name in gdata:
            assert gdata[dih_name]["mu_inv"] == ct[f"Z_{2 * n_param}"]["mu_inv"]
            assert 2 * gdata[dic_name]["mu_inv"] >= 3 * gdata[dih_name]["mu_inv"]
    assert 4 * gdata["Q_8xZ_2"]["mu_inv"] == gdata["Q_8xZ_2"]["order"]

    # Degenerate abelian case Dic(Z_2, 1) isomorphic to Z_4 still satisfies mu_inv = |Dic|/4 = 1
    dic1_tbl = ver.mul_dic(1)
    dic1_inv = ver.verify_group_axioms(dic1_tbl)
    dic1_invar = ver.group_invariants(dic1_tbl, dic1_inv)
    dic1_m_inv, dic1_w_inv = ver.exact_mu_inv_exhaustive(dic1_tbl, dic1_inv)
    assert dic1_invar["abelian"] and dic1_invar["exponent"] == 4
    assert 4 * dic1_m_inv == len(dic1_tbl)
    ver.verify_pf_witness(dic1_w_inv, dic1_tbl, dic1_inv, "inv")

    # Theorem 3.1(4): Frobenius order-3 collapse on F_21
    assert gdata["F_21"]["mu_sym"] == gdata["Z_7"]["mu_sym"]
    assert 3 * gdata["F_21"]["mu_inv"] == gdata["F_21"]["order"]
    assert gdata["F_21"]["mu_inv"] > 3 * gdata["F_21"]["mu_sym"]


def test_cyclic_envelopes_and_pullback_monotonicity() -> None:
    live = ver.compute_full_report()
    ct = live["cyclic_table"]
    for m in range(2, 28):
        tbl = ver.mul_cyclic(m)
        inv = ver.verify_group_axioms(tbl)
        row = ct[f"Z_{m}"]
        ver.verify_pf_witness(row["w_sym"], tbl, inv, "sym")
        ver.verify_pf_witness(row["w_inv"], tbl, inv, "inv")
        assert len(row["w_sym"]) == row["mu_sym"]
        assert len(row["w_inv"]) == row["mu_inv"]
        if m % 2 == 1:
            assert row["mu_sym"] % 2 == 0
        if m >= 3:
            # Universal cyclic density envelope: 1/4 - 1/(2m) <= mu_inv(Z_m)/m <= 1/3
            assert 4 * row["mu_inv"] >= m - 2
            assert 3 * row["mu_inv"] <= m
            assert (3 * row["mu_inv"] == m) == (m % 3 == 0)
            # Quotient pullback monotonicity for every nontrivial divisor d | m
            for d in range(2, m):
                if m % d == 0:
                    assert d * row["mu_inv"] >= m * ct[f"Z_{d}"]["mu_inv"]
                    assert d * row["mu_sym"] >= m * ct[f"Z_{d}"]["mu_sym"]


def test_shortcut_free_exhaustive_crosscheck_order_le_12() -> None:
    live = ver.compute_full_report()
    gdata = live["groups"]
    checked = 0
    for name, tbl in ver.build_census_groups():
        if len(tbl) > 12:
            continue
        inv = ver.verify_group_axioms(tbl)
        m_sym_ex, _ = ver.exact_mu_sym_exhaustive(tbl, inv)
        m_inv_ex, _ = ver.exact_mu_inv_exhaustive(tbl, inv)
        m_gen_ex, _ = ver.exact_mu_general_exhaustive(tbl, inv)
        assert m_sym_ex == gdata[name]["mu_sym"], f"Shortcut mismatch mu_sym on {name}"
        assert m_inv_ex == gdata[name]["mu_inv"], f"Shortcut mismatch mu_inv on {name}"
        assert m_gen_ex == gdata[name]["mu"], f"Shortcut mismatch mu on {name}"
        checked += 1
    assert checked == 23


def test_lean_axiom_audit_complete_and_zero_classical_choice() -> None:
    audit_path = WORK_DIR.joinpath("data", "lean_axioms_audit.txt")
    text = audit_path.read_text(encoding="utf-8")
    assert "\r" not in text, "lean_axioms_audit.txt must use LF line endings"
    assert "Classical.choice" not in text
    assert "Quot.sound" not in text
    assert "sorryAx" not in text
    expected_theorems = (
        "pf_disjoint_translate",
        "half_order_rigidity_subgroup",
        "inv_pf_three_sets_disjoint",
        "third_order_rigidity_normal_subgroup",
        "pullback_preserves_pf_sym_inv",
        "sym_pf_zero_iff_exp_three",
        "inv_pf_zero_iff_exp_le_two",
        "dih_inv_pf_contained_in_base",
        "dic_inv_pf_four_sets_disjoint",
        "cardFin_bijection",
        "cardFin_disjoint_add",
        "cardFin_three_disjoint_le",
        "cardFin_four_disjoint_le",
        "cardFin_two_compl_eq_of_sum_eq",
        "cardFin_compl_eq_of_sum_eq",
        "mu_le_div_two",
        "half_order_rigidity_end_to_end",
        "mu_inv_le_div_three",
        "third_order_rigidity_end_to_end",
        "involution_pair_bound",
        "dih_inv_pf_card_le_div_six",
        "dic_inv_pf_card_le_half",
    )
    lines = [ln for ln in text.splitlines() if ln.strip()]
    assert len(lines) == len(expected_theorems)
    for thm in expected_theorems:
        assert f"OrientedProductFreeDichotomy.{thm}" in text
