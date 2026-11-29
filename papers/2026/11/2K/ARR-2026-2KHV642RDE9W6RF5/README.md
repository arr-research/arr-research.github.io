# ARR-2026-2KHV642RDE9W6RF5 (v1)

**Title:** Homological Phase Transitions of Higher-Order Hodge Laplacians: Exact Block Green-Operator Laws, Universal Factor-of-2 Spectral-Gap Collapse, Integral Torsion-Lattice Duality, and Kirchhoff-Hodge Extremality  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (16 pages, SHA-256: `29574a43a494659e1b549891ac9a15d37d618c27baec39b8065851f80b1022d8`)  
**Verification Repository:** https://github.com/lluiseriksson/hodge-homological-transitions (`v1.0.2`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.1 (Exact Two-Regime Green Law & Universal Factor-of-2 Collapse):** 600 random weighted filtration steps in dimensions `k in {1, 2, 3}` (`43` preserving, `557` killing) matched exact Green-operator updates to max error `8.33e-15` / `1.62e-14`, determinant relative errors `<= 9.74e-15`, 100% exact Betti-transition sign detection, `376/376` strict Homological Braess collapses, and exact factor-of-2 saturation on `K_2 sqcup K_2 + e_w` (`0.50000075` at `w = 10^6`).
- **Theorem 3.1 (Integral Torsion-Lattice Duality):** Weighted Kalai-Kirchhoff factorization on `K_5^(2)` matched direct `det'` to `3.85e-16` with `sum R_2(sigma) = 6.000000000000`; exact `k=3` SymPy SNF checks with `|T_1(Y)| = 2` on both `RP^2 vee partial Delta_3` and face-glued `RP^2 cup_{Delta_2} partial Delta_3` gave `tau_2 / |T_1|^2 = 4 = det'(L_2^up)`.
- **Theorems 4.1 & 5.1 (Extremal Bounds & Exhaustive K_6 Split):** Exhaustive enumeration of all `C(20, 10) = 184,756` 10-triangle subsets of `K_6` (`46,608` torsion-free + `12` copies of `RP^2`, Kalai sum `46,656 = 6^6`), signed Petersen cubic law `A_signed^3 = 5 A_signed`, simplicial cones `v_0 * K_{n-1}` (`n=4..8`), Fibonacci fans `F_m` (`m=4..10`), and alternating cylinder/Mobius bands `B_r` (`r=5..12`) all verified to `< 1e-11`.
- **Automated test suite:** `3/3` pytest modules passing in `tests/test_hodge_transitions.py`.
