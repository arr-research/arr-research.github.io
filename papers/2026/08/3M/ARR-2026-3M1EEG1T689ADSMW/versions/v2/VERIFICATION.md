# Verification Report — `ARR-2026-3M1EEG1T689ADSMW` (v2)

- **Repository:** <https://github.com/lluiseriksson/four-level-inverse-commutator-cost-v2> (tag `v1.0.5`, commit `875d2cf`)
- **Canonical PDF:** `paper.pdf` (SHA-256: `33bda8783ea367f6ae4507d1d5fa257bd21ef52b1f3ff931ef2c468d77f78085`, 17 pages, 793095 bytes)
- **PDF Presentation Gate:** Passed (`AIRR.SCIENCE · ARR-2026-3M1EEG1T689ADSMW v2 [Quantum Physics] 5 Dec 2026`, 14.5pt bold serif left-margin vertical stamp)

## 1. Standalone Lean 4.36.0 Formalization (`ARR-VERIFY-1.0` Level L2)

Toolchain: `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` (zero Mathlib, zero external imports).

Commands executed cleanly with exit code 0:
```bash
lean -DwarningAsError=true -o lean/InverseCommutatorCostV2.olean lean/InverseCommutatorCostV2.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
```

All 28 exported theorems compile with zero warnings, zero `sorry`, zero `native_decide`, and depend solely on standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):
- General-$d$: `partialSum_nonneg_of_antitone_traceless`, `weighted_shift_telescoping`, `general_d_spike_exact`, `general_d_weighted_shift_upper_bound`
- $d=4$ Horn LP & constructors: `d4_table1_lower_bound`, `hornTriplesD4_count`, `d4_upper_central_all_41_horn`, `d4_upper_outer_all_41_horn`, `d4_lower_central_all_41_horn`, `d4_lower_outer_all_41_horn`, `outerC_exact`, `centralC_exact`, `reflection_involution_exact`, `outer_upper_radicands_nonneg`, `central_upper_weights_exact`
- Rank, tax & loop constants: `minimal_optimal_rank_equals_inertia`, `trace_norm_tax_bounds`, `trace_norm_tax_central_subbound`, `trace_norm_tax_lower_eq_iff`, `trace_norm_tax_upper_eq_iff`, `three_kick_equilateral_constants`
- $d=5$ Weyl+Lidskii to Horn transition: `lidskiiTriplesD5_count` (56), `weylLidskiiTriplesD5_count` (68), `d5_lidskii_relaxation_exact`, `d5_weyl_lidskii_relaxation_exact`, `d5_non_lidskii_lower_11`, `d5_witness_matrix_exact`, `d5_witness_numeric_closure`

## 2. AST-Audited Zero-Float SymPy Verifier & Test Suite

Commands executed cleanly with exit code 0:
```bash
python src/python/ast_zero_float_audit.py
python src/python/verify_commutator_cost_v2.py
pytest -W error -v
```

Observed results:
- `ZERO_FLOAT_AST_CLEAN: verify_commutator_cost_v2.py`
- `d=4` Horn triples: `41` (`10+21+10`), SHA-256 `ce6066ad733ecb382c2db2a9f4f6da52998b614833881757359fd48e0de0caf4`
- `d=5` Horn triples: `142` (`15+56+56+15`), SHA-256 `9120fa475514cfcb1bbdb74737d8585af33bba0baf160be286bbd9f62ab187ba`
- `d=5` witness `F_5 = diag(4,4,-2,-3,-3)`: `p_Lid = (8,8,4,0,0)` satisfies all 56 Lidskii–Wielandt inequalities AND all 68 Weyl+Lidskii inequalities (`kappa_5^Lid = kappa_5^WL = 10 < 11 = kappa_5`), lifted by `({1,2,4}; {1,2,4}; {1,2,5})` (`c^(2)_((1),(1)) = 1`) and attained by explicit rank-3 5x5 matrix `C_5`.
- `pytest -W error -v`: `6 passed in 1.37s`.

## 3. Independent Numerical LP Campaign (Separated from Zero-Float Path)

Script: `src/python/generate_figures_and_lp.py` (SciPy/HiGHS, deterministic seeds):
- `d=4` (`N=768`, seed `20260810`): max discrepancy from closed formula `4.44e-16`, max direct constructor Frobenius residual `1.21e-15`.
- `d=5` (`N=768`, seed `20261205`): `56/768` (`7.3%`) exhibit strict gap against both the 56-inequality Lidskii–Wielandt relaxation and the full 68-inequality Weyl+Lidskii relaxation, max sampled relative gap `6.16%`.
