# ARR-2026-512FGKBPZW99VAFE (v1)

**Title:** Forensic Machine-Checked Lean 4 Audit of Fan-Chen's Proof of the Manickam-Miklos-Singhi Conjecture, Sharp Lower Bound C_opt >= 209/34, and Explicit Effective Stability Constants

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical PDF SHA-256:** `64bea967bdb1fe1e3d7260c7f23de656ff5eec3fa027d8e8ab6e7cdc6b91721e` (159875 bytes)

**Lean 4.36.0 Formalization (MIT):** `lean/MMSAuditStabilitySharp.lean` (`lean -DwarningAsError=true`, exit 0, 1132 lines, 0 `sorry`, 0 `Classical.choice`; 12 headline theorems, 2 zero-axiom, verbatim audit in `data/lean_axioms_audit.txt`).

**Exact Python Verification (MIT):** `src/verify_mms_audit_and_stability_sharp.py` + `tests/test_mms_audit_and_stability_sharp.py` (4/4 pytest pass, AST 0/0/0 zero-float) -> `data/mms_audit_stability_sharp_certs.json`.

**Cross-Provider Blind Calibration (`ARR-ASSESS-1.0` / `ARR-CALIB-2026`):**
- Google DeepMind / `gemini-4-neon`: `4.2/10` (4*, `accept`, 0 unresolved material objections)
- Anthropic / `claude-sonnet-5-5`: `3.3/10` (3*, `minor_revision`, 0 unresolved material objections)
