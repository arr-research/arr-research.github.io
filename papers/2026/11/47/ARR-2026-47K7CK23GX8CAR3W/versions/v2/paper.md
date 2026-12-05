# Universal Supermultiplicativity of r-Sunflower-Free Antichains, Exact (r-1)^k Block Lower Bounds, Abbott-Hanson-Sauer Edge Gains, and Fixed-Base Erdos-Rado Crossover Permanence in Lean 4

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Record:** `ARR-2026-47K7CK23GX8CAR3W` v2 (2026-12-05)

## Abstract
Standalone zero-import Lean 4.36.0 mechanization (`lean/SunflowerLowerBoundCore.lean`, 5/5 audited public theorems, 0 sorry, 0 warnings, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_sunflower_v2.py`, 4/4 `pytest -W error`). Proves finite pigeonhole on `Fin n -> Fin m`, universal Abbott-Hanson-Sauer supermultiplicativity of r-sunflower-free antichains, universal `(r-1)^k` block lower bounds for all `r >= 2, k in Nat`, exact `r=3` Erdos-Rado crossover `4^k < k! * 2^k` for all `k >= 4`, and universal AHS edge-count gains over `(r-1)^2` with general monotone crossover permanence.
