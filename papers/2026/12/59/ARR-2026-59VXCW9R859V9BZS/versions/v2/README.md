# ARR-2026-59VXCW9R859V9BZS v2 — Incidence-Weight Perturbation Bounds, Squarefree-Modulus CRT Zero-Band Pascal Grid Complexity, Mixed Rotation Phase Transitions, and Low-Order Zarankiewicz Audits

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)
Supersedes: `ARR-2026-59VXCW9R859V9BZS` v1 (`arr:version:2121624a-cb1a-45b4-bbfa-b969b828e194`)
Version ID: `arr:version:58000674-7c86-4941-b27b-e741713e27cb`
Canonical PDF SHA-256: `0f3b67198ed7d2c703a5bf13ba39eaeaaf929e50e48c73f6c51fc745113fe1c4` (585396 bytes)

## Summary of Version 2
Version 2 upgrades `ARR-2026-59VXCW9R859V9BZS` v1 (refining and extending Zeng, Zeng, & Xue, `arXiv:2611.38084`) with a standalone, zero-import, zero-`Classical.choice` Lean 4.36.0 development (`lean/GridComplexitySharpExt.lean`, 1,914 lines, 29/29 audited public theorems: 24 using only `[propext, Quot.sound]` and 5 zero-axiom kernel certificates, 0 `sorry`, 0 warnings under `-DwarningAsError=true`) paired with an AST-audited (0/0/0) deterministic stdlib-only exact $\mathbb{Z}/\mathbb{Q}/\mathbb{Q}(\sqrt{2})$ Python verifier (`src/verify_grid_complexity_sharp_ext.py`, 7/7 `pytest -W error`, `data/verification_report.json` SHA-256 `8f550b2dd3e805455e7d5a7f23db11d40f584a9766feb6e9bca6f2b65951672c`).

Key v2 mathematical and formalization upgrades over v1:
- **Section 2 (Perturbation Bounds):** Formalized finite-grid bipartite incidence double-counting (`bipartite_incidence_double_count`, `single_multi_hit_partition_bound`, `perturbation_finite_grid_bound`) and universal sharpness for `d = 2, 3` across all `N >= 3` on `E = {0, ..., N-1} x {0}` (`perturbation_d2_sharp_all_N`, `perturbation_d3_sharp_all_N`).
- **Section 3 (Squarefree-Modulus Pascal Grid Complexity):** Formalized full Lucas's theorem on `binom` (`lucas_step`, `lucas_pow_split`), unconditional zero-band isolation on `binom` (`pascal_zero_band_isolation_mod_p`), universal single-slot carry evaluation (`carry_slot_lucas_eval`), general coprime CRT bijection (`crt_bijection_coprime`), and arbitrary-length pairwise-coprime CRT (`crt_list_exists_unique`). Added `M = 15` (225/225) and direct `math.comb(x + y, y) % M` full 1x2 grid verification (no Lucas shortcut) for `M = 6, 10, 15, 30`.
- **Section 4 (Mixed Rotations & Resonant Sub-Saturation):** Proved right-continuity invariance under cut-point collisions, explicit `lambda = 1/2` (odd `q`) supercritical separation, connected-interval preservation when removing equal-length arcs (`mu < 1/2`), monotonicity in `r_U = |U| <= min(n, q)`, universal mod-`q` cut-point collapse (`resonant_cutpoint_collapse_mod_q`), and universal resonant endpoint collapse for all `q >= 2` and `U <= Z/qZ` (`resonant_endpoint_collapse_exact`), plus exact `Q(sqrt(2))` irrational-angle Python verification.
- **Section 5 (DSS/KST & Elementary Low-Order Zarankiewicz Audit):** Formalized first-principles `K_{2,2}`-free Kővári–Sós–Turán (`bipartite_cherry_double_count`, `kst_k22_free_edge_bound`) and universal upper bounds `z(3,3;2,2) <= 6` and `z(4,4;2,2) <= 9` (`zarankiewicz_3x3_4x4_upper_bounds`), alongside the zero-axiom witness/exhaustive certificate for `q = 2, 3, 4`.

## Reproducibility
```bash
lean -DwarningAsError=true lean/GridComplexitySharpExt.lean
python src/verify_grid_complexity_sharp_ext.py
pytest -W error tests/test_grid_complexity_sharp_ext.py
```
