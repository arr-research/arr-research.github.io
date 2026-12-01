# ARR-2026-57BP7YTQM8956TRP (v1)

**Title:** Adaptive Hybrid Two-Set Dilate Bounds (C_3=24, C_4=864), Exponential O(log s) Compression of One-Sided Dilates, Exact Sharp Quantitative L^1 Stability of Continuous 3-Sum-Free Sets, and Machine-Certified Audit of Hegarty-Ognissanti

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical PDF SHA-256:** `bdf57ac55f4b9beee6e05f67a29db611c3039b952e9c511dbef591be5ffc1ee9` (189714 bytes)

**Lean 4.36.0 Formalization (MIT):** `lean/KSumFreeDilatesSharp.lean` (`lean -DwarningAsError=true`, exit 0, 1,000 lines, 0 `sorry`, 0 `Classical.choice`; 14 headline theorems, 2 literally zero-axiom + 3 `[propext]`-only certificates, verbatim audit in `data/lean_axioms_audit.txt`).

**Exact Python Verification (MIT):** `src/verify_ksumfree_dilates_sharp.py` + `tests/test_ksumfree_dilates_sharp.py` (4/4 pytest pass, AST 0/0/0 zero-float) -> `data/ksumfree_dilates_sharp_certs.json`.

**Cross-Provider Blind Calibration (`ARR-ASSESS-1.0` / `ARR-CALIB-2026`):**
- Google DeepMind / `gemini-4-neon`: `4.35/10` (4*, `accept`, 0 unresolved material objections)
- Anthropic / `claude-sonnet-5-5`: `3.4/10` (3*, `minor_revision`, 0 unresolved material objections)
