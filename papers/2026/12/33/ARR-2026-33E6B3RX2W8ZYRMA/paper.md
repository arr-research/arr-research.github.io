# Quantitative Strong-BMV Commutator Stability, Exact Phase-Boundary Monotonicity, Indefinite Parity Dichotomy, and All-m Palindromic l=2 Negativity

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-33E6B3RX2W8ZYRMA` (`v1`)  
**Date:** 2026-12-01

## Abstract

Recent work on strong Bessis-Moussa-Villani (BMV) commutativity characterizations (arXiv:2611.37945v1) established qualitative commutativity criteria for positive semidefinite and indefinite self-adjoint matrices and operators from positivity of the degree-1 Hurwitz products S_{m,1}(A, B) for infinitely many m >= 2, while showing that S_{m,2}(A, B) can fail to be positive semidefinite for noncommuting matrices. We upgrade these qualitative results into four sharp quantitative and all-m structural theorems. First (Theorem 2.1), from positivity of S_{m,1}(A, B) at a single exponent m >= 2 for PSD A, B, we give an elementary 3-line proof of the dimension-free, spectral-gap-independent commutator stability bound ||[A, B]||_F^2 <= (6/(m^2 - 1)) ||A||_op^2 ((Tr B)^2 - sum B_{ii}^2) <= (6/(m^2 - 1))(1 - 1/n) ||A||_op^2 (Tr B)^2, together with the exact m = 2 sharp ceiling 10*sqrt(5) - 22 attained at the golden-ratio point (rho_*, eta_*) = (phi^-3, phi^-1) and asymptotic constant c_* = sup_{u>0} 4 u^4 / sinh^2(u) ~ 4.881032 (Remark 2.2 also exhibits an explicit counterexample showing sum B_{ii}^2 cannot be replaced by Tr(B^2)). Second (Theorem 3.1), for indefinite self-adjoint A with spectral decomposition H_+ + H_- and PSD B, positivity of S_{m,1}(A, B) at a single even m forces B|_{H_-} = 0 and restores O(1/m) stability for [A, B], whereas for every odd m >= 3 explicit rank-1 witnesses yield S_{m,1}(A, B) > 0 with ||[A^2, B]||_F = Omega((ln m)/m). Third (Theorem 4.1), we prove strict all-m monotonicity eta_m(rho) > eta_{m+1}(rho) of the 2x2 phase boundary via an explicit positive-coefficient polynomial factorization of Delta_m(rho). Fourth (Theorem 5.1), we derive the exact closed form of S_{m,2} for 2x2 matrices and prove an unconditional all-m >= 3 palindromic positive-coefficient factorization -det S_{m,2}(diag(1, rho), 1 1^T) = (1 - rho)^2 sum_{k=0}^{2m-6} d_{m,k} rho^k > 0. Core scalar, Z[sqrt(5)], second-difference, and SOS positivity identities are machine-checked in standalone zero-dependency Lean 4.36.0 (-DwarningAsError=true, 12 theorems, zero sorry, zero Classical.choice) and an AST-audited zero-float Python verifier.

## Verification Artifacts

- Standalone Lean 4.36.0 formalization (`lean -DwarningAsError=true`, 12 theorems, zero `sorry`, zero `Classical.choice`, zero custom axioms): `lean/StrongBMVStabilitySharp.lean`
- Deterministic pure-Python zero-float verifier (`pytest` 4/4 pass): `src/verify_strong_bmv_stability_sharp.py`, `tests/test_strong_bmv_stability_sharp.py`
- SHA-256-sealed JSON certificate ledger: `data/strong_bmv_stability_sharp_certs.json`
