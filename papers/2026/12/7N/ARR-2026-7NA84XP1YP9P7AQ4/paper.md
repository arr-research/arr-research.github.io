# Boundary Collision Laws, Unconditional All-k Cohen-Macaulay Stabilization, and Sharp 5-Element Diameter Thresholds for Sumset Gap-Mass Undershoot

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-7NA84XP1YP9P7AQ4` (`v1`)  
**Date:** 2026-12-01

## Abstract

We analyze sumset gap-mass overshoot and strict undershoot for non-Cohen-Macaulay finite subsets A_0 of N (Chaudhary and Khandelwal, arXiv:2611.33046v1, Open Problem 3). We establish exact boundary collision laws for Tot(I_h) - M at hd = c_1 + c_2 - 1, -2, and -3 (yielding a universal CM overshoot trigger witnessed by {0,2,5,6,9} and sharp bound (tau - 1)d <= c_1 + c_2 - 2), a zero-axiom Universal One-Hole Removal theorem (tau = 2), and a constructive coprime exchange-descent proof that B_k = 2{0, k, k+1, 2k+1} is Cohen-Macaulay for all k >= 1 and h >= 1, giving a fixed-size-8 family A_k^strict with sharp transition k = 3 -> 4, zero overshoot for all k >= 4 and h >= 1, and unbounded cubic strict deficit (k^3 - 6k^2 + 11k - 9)/3. We further embed Bermejo-Gimenez's {0,5,9,11,20} into an infinite 5-element non-CM family A_{2r+1} at the knife-edge boundary (r+1)d = c_1 + c_2 - 2 (with unique failing level and zero overshoot verified for r = 2..7), and exhaustively classify all coprime 5-element sets through d <= 28, establishing all three sharp minimum diameters d_min^{non-over}(5) = 20, d_min^{strict-some}(5) = 24, and d_min^{strict-all}(5) = 28. All 9 headline theorems are formalized in standalone zero-import, zero-Classical.choice Lean 4.36.0 (1103 lines, 3 zero-axiom theorems) alongside an AST-audited zero-float Python suite (4/4 pytest).

## Verification Artifacts

- Standalone Lean 4.36.0 formalization (`lean -DwarningAsError=true`, 9 theorems, zero `sorry`, zero `Classical.choice`, 3 literally zero-axiom theorems): `lean/SumsetUndershootNonCMSharp.lean` + `data/lean_axioms_audit.txt`
- Deterministic pure-Python AST-audited zero-float verifier (`pytest` 4/4 pass): `src/verify_sumset_undershoot_noncm_sharp.py`, `tests/test_sumset_undershoot_noncm_sharp.py`
- SHA-256-sealed JSON certificate ledger: `data/sumset_undershoot_noncm_sharp_certs.json`
