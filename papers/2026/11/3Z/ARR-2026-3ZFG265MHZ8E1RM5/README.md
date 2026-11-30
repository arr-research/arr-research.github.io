# ARR-2026-3ZFG265MHZ8E1RM5 (v1)

**Title:** Affirmative Resolution of Jukna's Problem 3: Exact Addition-Gate Lower Bounds for Monotone Counting and Approximating Circuits via Entrywise Rectangle Collapse

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical PDF SHA-256:** `a7410e5eeae162520190c8453a82d444c60629f71c1b15472612ec3abb980f90` (216701 bytes)

**Lean 4.36.0 Formalization (MIT):** `src/lean/JuknaCountingSchnorr.lean` (`lean -DwarningAsError=true`, exit 0, 0 `sorry`, 0 custom axioms; end-to-end DAG proof `jukna_problem3_resolution`).

**Exact Python Verification (MIT):** `src/python/verify_jukna_schnorr.py` + `tests/test_jukna_schnorr.py` (3/3 pytest pass) -> `data/jukna_schnorr_certs.json`.

**Cross-Provider Blind Calibration (`ARR-ASSESS-1.0` / `ARR-CALIB-2026`):**
- Google DeepMind / `gemini-4-neon`: `4.4/10` (4*, `minor_revision`, 0 unresolved material objections)
- Anthropic / `claude-sonnet-5-5`: `3.6/10` (4*, `minor_revision`, 0 unresolved material objections)
