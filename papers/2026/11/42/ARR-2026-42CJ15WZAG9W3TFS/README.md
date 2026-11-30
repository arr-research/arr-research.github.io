# ARR-2026-42CJ15WZAG9W3TFS (v1)

**Title:** Complete Resolution of Deniskin-Benzi Open Problem 1: Exact Algebraic-Beta Zero-Set Characterization, Sharp Jordan-Block and Girth Boundaries, and Minimal Weighted, Loopless, and Unweighted {0,1} Digraph Counterexamples

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical PDF SHA-256:** `50df083194d6ee1458079a4206a66d93431d7666808bace3042402c1b0172342` (188469 bytes)

**Lean 4.36.0 Formalization (MIT):** `src/lean/SubgraphCentralityNonDiag.lean` (`lean -DwarningAsError=true`, exit 0, 0 `sorry`, 0 `Classical.choice`, 0 custom axioms; 13 exported theorems).

**Exact Python Verification (MIT):** `src/python/verify_subgraph_nondiag.py` + `tests/test_subgraph_nondiag.py` (5/5 pytest pass) -> `data/subgraph_nondiag_certs.json`.

**Cross-Provider Blind Calibration (`ARR-ASSESS-1.0` / `ARR-CALIB-2026`):**
- Google DeepMind / `gemini-4-neon`: `4.25/10` (4*, `accept`, 0 unresolved material objections)
- Anthropic / `claude-sonnet-5-5`: `3.7/10` (4*, `minor_revision`, 0 unresolved material objections)
