# Parametric Double-Gadget Capacity, Exact 12-Vertex Forest Minimality, Extremal Transition-Graph Classification, and Exact-Z Realizations for Pseudolinear Polygon Intersections

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-7Y0JB8HMBD8VEAWG` (`v1`)  
**Date:** 2026-12-01

## Abstract

For two simple pseudolinear polygons P and Q with odd side counts m, n >= 3 in a common simple affine pseudoline arrangement, Bakaev (arXiv:2611.37919v1) recently settled the Ackerman-Keszegh-Rote pseudolinear generalization of the 1993 Dillencourt-Mount-Saalfeld conjecture, proving the sharp upper bound X(P, Q) <= (m - 1)(n - 1) + 2 via a topological Eight-Side Lemma and a disjointness-graph cycle-rank inequality c - mu <= 4 => c - mu <= 3. Working cleanly above Bakaev's combinatorial interface, we establish four structural sharpenings and constructive verification results: (1) an exact parametric double-gadget capacity law k <= mu(U) + min(mu(U), 2D) + 6 + 1_{D >= 1} <= 2*mu(U) + 7 governed by the number D of double gadgets at a component U, together with the uniqueness characterization k_surv = 7 <=> (D_surv = 1 and k_P = k_Q = 4) and an exact 12-vertex minimality theorem V_min(k_surv = 7) = V_min(k_surv = 6; D_surv = 0) = 12, certified by explicit minimal bipartite tree and forest witnesses; (2) a complete extremal transition-graph classification at equality X = (m - 1)(n - 1) + 2 (c - mu = 3), establishing unconditional ceilings for two triangles (c <= 5), star-plus-triangle (c <= 6), two distinct stars (c <= 7), and pure-gadget common stars (D = 0 => c <= 5, whence every D = 0 extremal pair satisfies c <= 7), a strict parity gap of at least 2 above each ceiling, and large-component rigidity (c >= 8) forcing a common star H ~= K_{1,c-1} with at most one cyclic leaf component and D >= ceil((c - 6)/2) double gadgets at center U; (3) a standalone pure Lean 4.36.0 formalization of all ten headline theorems (0 sorry, 0 warnings, 0 Classical.choice, 0 Lean.ofReduceBool), including a literally zero-axiom intuitionistic proof of the pairwise-incident Star-or-Triangle dichotomy; and (4) universal straight-sided sharp constructions across all three parity classes and simultaneous k-triangle systems attaining 3k(k - 1) crossings, backed by exact-Z strict-general-position certificates in Lean 4 (rfl) and an AST-audited zero-float Python suite (0/0/0) up to m, n <= 11 and k = 5 (60 crossings).

## Verification Artifacts

- Standalone Lean 4.36.0 formalization (`lean -DwarningAsError=true`, 10 theorems, zero `sorry`, zero `Classical.choice`, zero custom axioms): `lean/PseudolinearIntersectionsSharp.lean`
- Deterministic pure-Python zero-float verifier (`pytest` 4/4 pass): `src/verify_pseudolinear_intersections_sharp.py`, `tests/test_pseudolinear_intersections_sharp.py`
- SHA-256-sealed JSON certificate ledger: `data/pseudolinear_intersections_sharp_certs.json`
