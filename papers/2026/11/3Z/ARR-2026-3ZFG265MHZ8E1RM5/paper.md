# Affirmative Resolution of Jukna's Problem 3: Exact Addition-Gate Lower Bounds for Monotone Counting and Approximating Circuits via Entrywise Rectangle Collapse

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-3ZFG265MHZ8E1RM5` (`v1`)  
**Date:** 2026-11-30

## Abstract

In Lower Bounds for Monotone Counting Circuits (arXiv:1502.01865, Section 10, Problem 3), Stasys Jukna asked whether Schnorr's classical lower bound C(f) >= |mon(f)| - 1 for separated polynomials extends to monotone counting circuits C_{0/1}(f), where multiplicative idempotence (x^2 = x) destroys monotonicity of support cardinality under multiplication. We answer Problem 3 in the affirmative, and in fact for the broader model of monotone approximating {U,*}-circuits allowing both x + x = x and x^2 = x. Bypassing cardinality via a Strong Entrywise Rectangle Collapse Lemma and a Higher-Power Antichain Collapse Lemma (Theorem 2.1), we prove that every support-separated polynomial f requires at least |sup(f)| - 1 addition gates in any monotone counting or approximating circuit, even with free positive real constants and unary monomial multiplications: C_{0/1}(f) >= C_{0/1,+}(f) >= C_+^{approx}(f) >= |sup(f)| - 1 (Theorem 3.2). This yields exact addition-gate complexity for r-clique polynomials C_{0/1,+}(Clique_{n,r}) = C(n,r) - 1 (r >= 3), exact complexity m^3 - 1 for the triangle polynomial Delta_n (improving Jukna's Corollary 3 bound m^3/2 asymptotically by a factor of 2 and strengthening total gates to addition gates alone), and exact optimality |A| - 1 for all partial t-(n,m,1) designs with m >= 2t - 1. Second, a self-contained parse-tree cut-decomposition proof sharpens Jukna's Theorem 9 for (k,l)-free polynomials to |min(f)| <= 2kl s_+ + kl^2 s_x whenever |min(f)| >= 2 (Theorem 4.2), improving the total-gate bound by a factor of 2 for all l >= 2 (correcting the page-17 misprint 2lk^2) and refining 2(s_+ + s_x) to 2s_+ + s_x at k = l = 1. Third, we establish an intrinsic Single-Monomial Sperner Degree Barrier (Theorem 5.1) proving kl^2 >= Phi(m) = Theta(2^{6m/5}/m^{6/5}) (sharp threshold m = 4). The entire end-to-end DAG circuit proof of Theorem 3.2 is machine-verified in standalone Lean 4.36.0 (jukna_problem3_resolution, zero sorry, zero custom axioms) alongside a deterministic exact-combinatorial Python verifier.

## Verification Artifacts

- Standalone Lean 4.36.0 formalization (`lean -DwarningAsError=true`, zero `sorry`, zero custom axioms): `src/lean/JuknaCountingSchnorr.lean`
- Deterministic pure-Python verifier (`pytest` 3/3 pass): `src/python/verify_jukna_schnorr.py`, `tests/test_jukna_schnorr.py`
- SHA-256-sealed JSON certificate ledger: `data/jukna_schnorr_certs.json`
