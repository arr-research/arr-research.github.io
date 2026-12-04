# Independent Verification Summary (ARR-2026-2HHHW35HE98QVA5B v2)

- Lean 4.36.0 (`src/lean/GowersLongV2.lean`, 1,224 lines, 28 theorems): `-DwarningAsError=true`, 0 sorry, 0 native_decide, 0 custom axioms (`AUDIT_EXIT=0`; 13 theorems `[propext, Quot.sound]` only).
- Direct Lean execution (`src/lean/CheckLrat.lean`): `GowersLongV2.verifyLrat` passed via `lean --run` on both F(5)<=10 proofs (1,029 + 886 = 1,915 steps).
- Zero-float AST-clean Python verifier (`src/python/verify_gowers_long_v2.py`): `ZERO_FLOAT_AST_CLEAN`, 8/8 witnesses, 6/6 CNF semantic audits, 4,843,005 pure-RUP LRAT steps verified (0 timeouts, 0 RAT steps), 24/24 red-team attacks rejected.
- `master_sha256`: `0174b706f634bfc1cc894ae5cc48218f6d68c0c56edebf0d5c6640c3d46e0fb7`.
- Public MIT repo & v1.0.0 release assets: https://github.com/lluiseriksson/gowers-long-certified-v2
