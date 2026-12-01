# ARR-2026-7NA84XP1YP9P7AQ4 (v1)

**Title:** Boundary Collision Laws, Unconditional All-k Cohen-Macaulay Stabilization, and Sharp 5-Element Diameter Thresholds for Sumset Gap-Mass Undershoot

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical PDF SHA-256:** `788c987e80dc6ae70baf4fe0522d3272e0c0a26b4d844d3506452a30d2fd9c72` (162420 bytes)

**Lean 4.36.0 Formalization (MIT):** `lean/SumsetUndershootNonCMSharp.lean` (`lean -DwarningAsError=true`, exit 0, 0 `sorry`, 0 `Classical.choice`; 9 theorems, 3 zero-axiom, verbatim audit in `data/lean_axioms_audit.txt`).

**Exact Python Verification (MIT):** `src/verify_sumset_undershoot_noncm_sharp.py` + `tests/test_sumset_undershoot_noncm_sharp.py` (4/4 pytest pass, AST 0/0/0 zero-float) -> `data/sumset_undershoot_noncm_sharp_certs.json`.

**Cross-Provider Blind Calibration (`ARR-ASSESS-1.0` / `ARR-CALIB-2026`):**
- Google DeepMind / `gemini-4-neon`: `4.15/10` (4*, `accept`, 0 unresolved material objections)
- Anthropic / `claude-sonnet-5-5`: `2.4/10` (2*, `minor_revision`, 0 unresolved material objections)
