# Exact Rank-vs-lambda_2 Spectral Dichotomy, Schur-Zero Bridged Turan Families for All Ranks r >= 4, Sharp P_4/P_5/Paw Blowup Bounds, and Minimum-Order Counterexample (n = 66) to Duhamel-Cazenave Entries 631 & 642

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-78FH04CDV39EFB35` (`v1`)  
**Date:** 2026-12-01

## Abstract

Duhamel and Cazenave (arXiv:2611.03879v1, Entries 631 and 642) conjectured that every connected simple graph G of real adjacency rank r = rank(A(G)) satisfies lambda_2(G) <= 2^r and lambda_2(G) <= r^2. We resolve the global rank-versus-lambda_2 problem across all ranks r >= 0, all connected bipartite rank-4 graphs, and all twin-free 4-vertex rank-4 graphs (bipartite and non-bipartite): (1) an exact rank threshold dichotomy proving lambda_2(G) <= 0 unconditionally for every connected simple graph of rank r <= 3, whereas sup lambda_2(G) = +infty (linear in n) for every r >= 4, refuting every function bound lambda_2(G) <= f(r); (2) explicit Schur-zero bridged Turan families for all even ranks r = 2k >= 4 achieving lambda_2 = (r-2)/(2r)*(n-1) and all odd ranks r = 2k+1 >= 5 achieving lambda_2 = k(k-1)/(2k^2-1)*(n-1) (both tending to slope 1/2), certified by explicit {0, +-1} null vectors and antisymmetric eigenvectors; (3) the complete spectral classification of all connected bipartite rank-4 graphs (P_4 and P_5 blowups) and all twin-free 4-vertex rank-4 graphs (K_4, Paw, P_4), proving the sharp bounds lambda_2(P_4[w]) <= n/6 (unique equality P_4[2b,b,b,2b]), lambda_2(P_5[w]) <= (n - w_2)/4 <= (n - 1)/4 via an exact negative-square root-sandwich identity (unique equality P_5[a,a,1,a,a]), and the new non-bipartite theorem lambda_2(Paw[w]) <= n/10 via the zero-square-root cubic SOS identity 4P^3 - (6LP - 8L^3)^2 = 4(P - L^2)(P - 4L^2)^2 >= 0 (unique equality Paw[5a,a,2a,2a]); and (4) the sharp minimum-order bipartite counterexample at n = 66 (P_5[17,16,1,16,16] with exact rank 4 and lambda_2 > 16, alongside 40 exact n = 66 solutions, cutting 36 vertices off the prior n = 102 P_4-blowup, while every connected bipartite rank-4 graph on n <= 65 satisfies lambda_2 <= 16) and the unique minimal lambda_2 >= 17 counterexample at n = 69 (P_5[17,17,1,17,17], exact lambda_2 = 17). All eight headline Lean 4.36.0 theorems compile cleanly (0 sorry, 0 Classical.choice, including a literally zero-axiom matrix certificate across ranks r = 4..10) alongside an AST-audited zero-float Python suite (4/4 pytest).

## Verification Artifacts

- Standalone Lean 4.36.0 formalization (`lean -DwarningAsError=true`, 8 theorems, zero `sorry`, zero `Classical.choice`, 1 literally zero-axiom theorem): `lean/SpectralRankLambda2Sharp.lean` + `data/lean_axioms_audit.txt`
- Deterministic pure-Python zero-float verifier (`pytest` 4/4 pass): `src/verify_spectral_rank_lambda2_sharp.py`, `tests/test_spectral_rank_lambda2_sharp.py`
- SHA-256-sealed JSON certificate ledger: `data/spectral_rank_lambda2_sharp_certs.json`
