# Structural AM u SBP^{coC_=P[1 pos]} <= BQP_0 Sandwich, Exact Minimal r* = 7 Product-Copy Amplification, and Non-Asymptotic Zero-Farkas Geometric Lagrange Measures for BQP_p

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-6WW0M7TB2Q8D6TJD` (`v1`)  
**Date:** 2026-12-01

## Abstract

In Aaronson's model of quantum computation under l_p-norm measurement probabilities (BQP_p), it is known that PP <= BQP_p <= PSPACE for all real p != 2 and BQP_{2k} = PP for every even integer 2k >= 4, while the unrelativized equality BQP_p =? PP for non-even p >= 0 remains open. We establish four explicit structural, amplification, and constructive moment-matching theorems for BQP_p accompanied by a standalone zero-Classical.choice Lean 4.36.0 formalization and exact-Q / gate-level Python verification: (1) an explicit relativizing structural sandwich AM u coAM u SBP^{coC_=P[1 pos]} <= BQP_0 <= PP^{C_=P[1 q/p]} realized over {H, X, CNOT, Toffoli} with a single-copy AM acceptance gap 224/321 > 2/3 vs. 1/4 < 1/3, yielding an independent structural proof of BQP_0^O != PP^O via Vereshchagin's oracle and proving the unrelativized barrier BQP_0 = PP => AM <= PP; (2) universal product-copy polynomial-gap amplification for all real p >= 0 via disjoint tensor copies and reversible classical threshold voting (with the all-r binomial decomposition proved in Lean 4), together with the exact minimality of r* = 7 odd majority copies for canonical SBP^{coC_=P[1 pos]} parameters (r = 5 fails both 2/3 and 1/3, whereas r = 7 achieves > 0.686 vs. < 0.323 < 1/3), contrasting cleanly with the exponential-gap Bebel-Yuen obstruction; (3) an explicit zero-Farkas geometric Lagrange divided-difference measure on squared grid nodes t_0 = 0, t_j = M^{-2(d+1-j)} in G_{2M^d} obeying the exact non-asymptotic adjacent-term identity |w_j|t_j^alpha/(|w_{j+1}|t_{j+1}^alpha) = M^{2(j-alpha)}(1-M^{-2j})/(1-M^{-2(d+1-j)}), yielding the uniform ratio lower bound > ((1-2M^{-2})/2)M^{2*delta_alpha}, pinpointing exact even-integer cancellation, and extending to quartic nodes t_j = M^{-4(d+1-j)} for exact-Q separation at fractional exponents p in {1/2, 3/2, 5/2}; and (4) closure equivalence with P_{tt}^{PP^O} = P^{PP[O(log n)]^O} via Fortnow-Reingold. All ten headline Lean 4.36.0 theorems compile cleanly (0 sorry, 0 Classical.choice, 1 axiom-free theorem, 3 rfl certificates) alongside a 14-qubit exact-integer simulator and AST-audited zero-float Python suite (0/0/0).

## Verification Artifacts

- Standalone Lean 4.36.0 formalization (`lean -DwarningAsError=true`, 10 theorems, zero `sorry`, zero `Classical.choice`): `lean/BQPpAMSandwichSharp.lean` + verbatim audit `data/lean_axioms_audit.txt`
- Deterministic pure-Python zero-float verifier (`pytest` 4/4 pass): `src/verify_bqpp_am_sandwich_sharp.py`, `tests/test_bqpp_am_sandwich_sharp.py`
- SHA-256-sealed JSON certificate ledger: `data/bqpp_am_sandwich_sharp_certs.json`
