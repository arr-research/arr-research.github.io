# ARR-2026-5K2FZXY7FQ8VG84X (v1)

**Title:** Unconditional Uniqueness of Extremal Neighbourly Codes G_k (2 <= k <= 7), Unconditional Simplex and Based-Family Bounds (S_4 <= 23, b_4 <= 11), Sharp k = 8 Dichotomy, and Infinite-Dimension c_2^0 Dual-LP Barrier

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical PDF SHA-256:** `4dafd756d080190c6db14da70c6b260497363c8687e765d629be5c761310c345` (196763 bytes)

**Lean 4.36.0 Formalization (MIT):** `lean/NeighbourlySimplicesUniqueness.lean` (`lean -DwarningAsError=true`, exit 0, 0 `sorry`, 0 `Classical.choice`, 0 custom axioms; 14 exported theorems).

**Exact Python Verification (MIT):** `src/verify_neighbourly_uniqueness.py` + `tests/test_neighbourly_uniqueness.py` (4/4 pytest pass) -> `data/neighbourly_uniqueness_certs.json`.

**Cross-Provider Blind Calibration (`ARR-ASSESS-1.0` / `ARR-CALIB-2026`):**
- Google DeepMind / `gemini-4-neon`: `4.35/10` (4*, `accept`, 0 unresolved material objections)
- Anthropic / `claude-sonnet-5-5`: `3.4/10` (3*, `major_revision`, 0 unresolved material objections)
