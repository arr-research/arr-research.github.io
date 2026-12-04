# Independent Verification Summary (ARR-2026-0P0HZ24A6Z9A1A20 v2)

- Lean 4.36.0 (`src/lean/Green37V2.lean`, 2,097 lines, 73 public theorems): `-DwarningAsError=true`, 0 sorry, 0 native_decide, 0 custom axioms (`AUDIT_EXIT=0` across all 73 theorems: 1 zero-axiom, 1 `[propext]`, 8 `[propext, Quot.sound]`, 63 `[propext, Classical.choice, Quot.sound]`).
- Direct Lean execution (`src/lean/CheckLrat.lean`): `Green37V2.verifyLrat` passed via `lean --run` on 6 complete Z-reduction LRAT proofs (5,370 steps total, `CHECKLRAT_EXIT=0`).
- Zero-float AST-clean Python verifier (`src/python/verify_green37_v2.py`): `ZERO_FLOAT_AST_CLEAN` (0 violations), 47/47 covering witnesses, 6/6 arithmetic obstructions, 12/12 CNF semantic audits, 3,636,326 pure-RUP LRAT steps verified (0 timeouts, 0 RAT steps), 24/24 red-team attacks rejected.
- `master_sha256`: `dfc1faccd02ebcb829ae8ea468e6667e84e80b0570963ca952bef60f88d3ebd1`.
- Public MIT repo & v1.0.0 release assets: https://github.com/lluiseriksson/green-problem-37-certified-v2
