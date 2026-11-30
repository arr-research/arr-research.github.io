# ARR-2026-7BPERK0VQE8JCTNF (v1)

**Title:** Exact 21.65x Window Compression, Infinite-Support Farkas Rigidity and Mode-Gap Blowup, and Complete Normalized-Matching Dichotomy for the Face Lattice of the Permutohedron

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical PDF SHA-256:** `92dcef377a842a4f3a76c7cea89de4ebda3c1d8eb8bfdda98b02db714c09db9e` (191999 bytes)

**Lean 4.36.0 Formalization (MIT):** `lean/PermutohedronHallSharp.lean` (`lean -DwarningAsError=true`, exit 0, 0 `sorry`, 0 `Classical.choice`, 0 custom axioms; 15 exported theorems).

**Exact Python Verification (MIT):** `src/verify_permutohedron_hall.py` + `tests/test_permutohedron_hall.py` (5/5 pytest pass) -> `data/permutohedron_hall_certs.json`.

**Cross-Provider Blind Calibration (`ARR-ASSESS-1.0` / `ARR-CALIB-2026`):**
- Google DeepMind / `gemini-4-neon`: `4.15/10` (4*, `accept`, 0 unresolved material objections)
- Anthropic / `claude-sonnet-5-5`: `3.2/10` (3*, `minor_revision`, 0 unresolved material objections)
