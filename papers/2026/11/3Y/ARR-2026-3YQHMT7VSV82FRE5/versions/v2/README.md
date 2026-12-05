# ARR-2026-3YQHMT7VSV82FRE5 v2 — Universal Product-Polytope and Klee-Walkup Wedge Hirsch-Slack Invariance, Arbitrary-n Doubly-Stochastic Conservation, Product Graph Metrics, and Convex-Corner Enclosures in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-3YQHMT7VSV82FRE5` v1 (`arr:version:b126fe59-d542-4b92-91a2-9805eadee71a`)
Canonical PDF SHA-256: `85d2db573be7f5a97c418af2f3c28f4181adc0580f130bb104eeab26c143dda5` (306019 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/PolytopeDiameterCore.lean`, 7/7 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_polytope_diam_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/PolytopeDiameterCore.lean
python src/verify_polytope_diam_v2.py
pytest -W error tests/test_polytope_diam_v2.py
```
