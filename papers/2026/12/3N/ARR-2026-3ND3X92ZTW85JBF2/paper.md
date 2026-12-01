# Explicit Rational Spectral Lower Bounds, Optimal Resolvent Ceilings, Universal Antipodal-Quotient Compression, and Pure-Geodesic Design Curves on Gr_{2,4} and SO(3)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-3ND3X92ZTW85JBF2` (`v1`)  
**Date:** 2026-12-01

## Abstract

Ehler, Karner, and Lopez-Gomez (arXiv:2611.34992v1) established the existence of asymptotically optimal t-design curves on Gr_{2,4} (ell ~ t^3), SO(3) (ell ~ t^2), and Gr_{1,d} = RP^{d-1} (ell ~ t^{d-2}), leaving sharp non-asymptotic lower constants, spectral-weight optimality, and antipodal-quotient constant compressions open. We establish four machine-certified refinements: (1) a universal ring-level Frobenius isometry ||dP(u,v;du,dv)||_F^2 = ||du||^2 + ||dv||^2 for P: (S^2 x S^2)/{+-1} -> Gr_{2,4}; (2) exact harmonic dimension dim Pol_k(Gr_{2,4}) = C((k+1)^2+1, 2) and the Perfect-Square Isotropic Energy Miracle 4 S_1(k) = (k+1)^2 S_0(k) for all k >= 1, yielding the explicit square-root-free rational bound ell_{Gr}(Gamma_{2k}) >= (k+1)^3 + (k+1) - 2/(k+1) > (2k)^3/8, paired with exact SO(3) harmonic sums under g_{SO(3)} = (1/2)g_F = 4g_{S^3}; (3) an exact Cauchy-Schwarz global optimality theorem proving that resolvent weights w_alpha^* = (1 + tau_* lambda_alpha)^{-1} globally maximize the spectral Agmon functional over all L^2 weights, with closed-form Plancherel ceilings R_{Gr}(a_*) ~ 1.052548 (+5.255%, C_opt ~ 0.131568) and R_{SO(3)}(a_*) ~ 1.068378 (+6.838%, C_opt ~ 0.796322), plus multi-level exact rational boosts (k = 2..5) beating the King-Mixon S^3 lift at both t = 2 (11.023 > 8.450, +30.5%) and t = 4 (27.713 > 27.377, reversing uniform 26.493 < 27.377); and (4) universal 2x-4x antipodal-quotient length compression eliminating the antipodal-doubling penalty across Gr_{2,4}, SO(3), and Gr_{1,d}, realized by a single great-circle 1-design (2*pi), a connected 18-great-circle 8-regular Eulerian geodesic 3-design Gamma_3^oct on 18 quotient vertices (36*pi), a 36-segment {0,+-1} (1,1)-geodesic 2-design union, and an exact Q(sqrt(6)) algebraic root (12x^2+12x-5=0). All 8 discrete/algebraic headline theorems compile in standalone zero-import, zero-Classical.choice Lean 4.36.0 (1257 lines, 2 zero-axiom theorems) paired with an AST-audited zero-float Python suite (4/4 pytest).

## Verification Artifacts

- Standalone Lean 4.36.0 formalization (`lean -DwarningAsError=true`, 8 theorems, zero `sorry`, zero `Classical.choice`, 2 literally zero-axiom theorems): `lean/DesignCurvesGr24SO3Sharp.lean` + `data/lean_axioms_audit.txt`
- Deterministic pure-Python AST-audited zero-float verifier (`pytest` 4/4 pass): `src/verify_design_curves_gr24_so3_sharp.py`, `tests/test_design_curves_gr24_so3_sharp.py`
- SHA-256-sealed JSON certificate ledger: `data/design_curves_gr24_so3_sharp_certs.json`
