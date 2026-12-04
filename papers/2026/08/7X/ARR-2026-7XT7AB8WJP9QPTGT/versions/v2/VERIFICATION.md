# Independent Verification Summary (ARR-2026-7XT7AB8WJP9QPTGT v2)

- Lean 4.36.0 (`src/lean/LocalizedWeilV2.lean`, 816 lines, 28 public theorems): `-DwarningAsError=true`, 0 sorry, 0 native_decide, 0 custom axioms (`AUDIT_EXIT=0` across all 28 theorems, including pure-kernel `by decide` coercivity transport certificates for a = 0.72, 0.80, 0.85, 0.90).
- AST-audited zero-float verifier (`src/python/verify_weil_v2.py`): `ZERO_FLOAT_AST_CLEAN` (0 violations: zero floats, zero `ast.Div`, zero float-library imports), exact-Q `r_sm` recomputation, 8/8 exact-Q unpivoted `LDL^T` parity certifications, Lemma 4.2 transport & Lean bracket linkage, Gauss-Stieltjes `R_m(1) = H_m` (m=1..20), telescoping `V^2` identities, and 24/24 red-team attacks rejected.
- Full scratch generator (`src/python/generate_weil_certificates.py`) + pytest suite (`src/python/test_weil_v2.py`, 5/5 passing): live scratch `mpmath.iv` regeneration replay of a = 0.72 (19.8 s) matches `data/weil_cert_a072.json` bit-for-bit.
- `master_sha256`: `38d7bc4560d9fff0ffa86aa21c00f1b189a45490d94738481164e5fe4e99dafe`.
- Public MIT repository & release v1.0.0: https://github.com/lluiseriksson/localized-weil-positivity-v2
