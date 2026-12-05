# Exact-Rational Lean 4 Mechanization of Marton Sequential Maximal Coupling, Sharp Leaf-Rectangle Restoration, and Optimal Omega(n^(2/3)) Scaling for Gap Hamming Distance Disambiguations

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)  
**Record:** `ARR-2026-08SHSTASY28VGB31` v2 (Major Extended Edition; supersedes v1)  
**Date:** 2026-12-04

## Abstract

Version 2 delivers a standalone, zero-import exact-rational (`RatQ`) Lean 4.36.0 mechanization (`lean/GhdDisambigProtocol.lean`, 35/35 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (`0/0/0`) exact-Q Python verifier (`src/verify_ghd_disambig_v2.py`, `4/4 pytest -W error`) accompanying Dahiya et al. (arXiv:2611.32837). It establishes:

1. **Finite-support leaf-rectangle restoration and sharp 6/25 > 1/5 bound (Theorems 2.1--2.2):** Optimal leaf-flipping error reduction (`leaf_flip_strictly_reduces_error`) and constructive existence of a 1-leaf `A* x B*` whose mass and both marginals `mu(A*), nu(B*)` are at least `(alpha - eps)/|L|` (`leaf_restoration_sharp`), tightening `1/(5*2^d)` to `6/(25*2^d)` at `alpha = 1/4, eps = 1/100`.
2. **Full 2^m-support Marton sequential maximal coupling and universal collision theorem (Theorem 3.1):** Exact convexity of collision probability (`colProb_convex`) and universal bound `col(Z) <= ||mu||_infty` (`marton_collision_le_maxProb`) for all dimensions `m`, all distributions `BoolDist m` on `{0,1}^m`, and all coordinate masks `I`, together with exact sharpness on the 4-bit even-parity distribution (`even_parity_4bit_collision_sharp`, `col(Z) = ||mu||_infty = 1/8`).
3. **Exact Boolean Hamming XOR-lift and planted-support GHD contradiction (Theorem 4.1):** Triangle inequality, XOR-lift, and planted-support bound `hdist(x,y) <= 2*Delta_T + m_T <= gamma*n` (`planted_support_ghd_contradiction`).
4. **Complete round-constant provenance and Pareto optimality of Omega(gamma^(4/3) n^(2/3)) (Theorem 4.2):** Zero-axiom Lean derivation of `69/400 < 1/5`, `1/2 - 1/100 - 1/50 = 47/100`, `47/100 - 69/400 = 119/400 > 1/4`, and `4 d^3 <= C^2 gamma^4 n^2`, paired with exact-Q iterative recurrence trajectories.

See `paper.pdf` for complete definitions, proofs, tables, and the Explicit Verification Boundary.
