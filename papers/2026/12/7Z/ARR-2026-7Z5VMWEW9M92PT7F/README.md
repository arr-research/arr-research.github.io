# ARR-2026-7Z5VMWEW9M92PT7F (v1)

**Title:** Optimal 2D-Strip and Confocal-Ellipse Planar Sunflower Geometry (O(r^5) -> O(r^(8/3) log r) with Omega(r^(8/3)) Dyadic-Shell Barrier), Equality-Filter Trade-Offs, and Exact Parity-Split 200x/400x Sharp Thresholds for Majority-Differentiation Engines

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical PDF SHA-256:** `f7b555bb88da793c1212e3c8b99b3aaa8615dbdb9ef4932175544770b924add5` (193283 bytes)

**Lean 4.36.0 Formalization (MIT):** `lean/OpenAISunflowersSharpExt.lean` (`lean -DwarningAsError=true`, exit 0, 539 lines, 0 `sorry`, 0 `Classical.choice`; 8 headline theorems, verbatim audit in `data/lean_axioms_audit.txt`).

**Exact Python Verification (MIT):** `src/verify_openai_sunflowers_sharp.py` + `tests/test_openai_sunflowers_sharp.py` (4/4 pytest pass, AST 0/0/0 zero-float) -> `data/openai_sunflowers_sharp_certs.json`.

**Cross-Provider Blind Calibration (`ARR-ASSESS-1.0` / `ARR-CALIB-2026`):**
- Google DeepMind / `gemini-4-neon`: `3.4/10` (3*, `accept`, 0 unresolved material objections)
- Anthropic / `claude-sonnet-5-5`: `1.8/10` (2*, `minor_revision`, 0 unresolved material objections)
