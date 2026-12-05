# ARR-2026-72B3PH7T2B9EFAGT (v2)

**Local Anisotropic Hessian Sharpness, Extended Asymmetric Obstruction Polytope, Quantitative Straight-Segment Criteria, and Higher-Dimensional Wedge Transfer for Abelian Sandpiles**

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden · `editor@airr.science`)
- **Date:** December 5, 2026
- **Record / Version:** `ARR-2026-72B3PH7T2B9EFAGT` · Version 2 (`arr:version:a6702f75-859d-453b-93c7-1cd471dc7637`)
- **Canonical PDF (`paper.pdf`) SHA-256:** `37b599dc352ce119c2768bda4527e6d409594aa3b9e04780e7d0887c4504808e`
- **Verification Report (`data/verification_report.json`) SHA-256:** `5468123556f295e9b82912a52d157429e8d7823aed1702a32b59dee174fcbb84`

## Summary of Version 2 Improvements

1. **Theorem 2.1 (Local 13-site Anisotropic Obstruction & Sharp Isotropic Threshold):**
   - Explicitly states Kalinin's baseline Lemma 2 (`B >= -I/8`, `c = 1/64`) in Proposition 1.1 so all improvement factors are 100% self-contained.
   - Clarifies that `c < 1/4` sharpness (`16x` barrier improvement) and the `8x` spectral floor to `-1` apply to the local 13-site integer-Hessian obstruction along Kalinin's barrier ray, while `P_2` itself contains anisotropic matrices with `lambda_min < -1` (explicit Lean-certified witness `B = [[0, -5/2], [-5/2, 4]]`).
   - Proves both sufficiency and exact sharpness of the `4x` isotropic membership threshold `lambda < 1/2` for `P_2` (with explicit witness `B = diag(-1/2, 1)` at `lambda = 1/2`) in both prose and Lean 4.
2. **Theorem 3.1 (Extended Asymmetric Obstruction Polytope `P_2^ext` & Active-Facet Bookkeeping):**
   - Cleanly separates the trivial Ring-1 obstruction half-space `{alpha + gamma > 0}` from `{alpha + gamma <= 0}`, proving that `P_2^{ext, alpha} cap {alpha + gamma <= 0}` has exactly four active outer boundary facets (`W2`–`W5`), plus `W1` at `c = 1/4` and the Lean-verified continuous family `W5(delta)` (`0 < delta < 1/12`).
   - Unifies obstruction terminology consistently across the manuscript, Figure 1, Lean docstrings, and Python verifier.
3. **Theorem 4.1 (Self-Contained Quantitative Straight-Segment Criterion):**
   - States all scaling-limit hypotheses explicitly inside Theorem 4.1 itself (`n_k -> inf`, uniform convergence on `D_r`, `R_{n_k}/sqrt(n_k) -> R`, Hausdorff convergence `n_k^{-1/2} S_{n_k} -> K`).
   - Establishes BOTH the sharp threshold `M(r) < r^2` (nonempty triangle `T_r` and straight segment of length `>= 2(2r - 2 sqrt(M(r))) > 0`) AND the strengthened half-triangle corollary `M(r) < r^2/4` (length `> 2r`), eliminating the `M(r) = 0` boundary-indexing edge case via the open interior `T_r^o` and direct evaluation at `(R_{n_k} - floor(sqrt(n_k) d), floor(sqrt(n_k) y))`.
4. **Theorem 5.1 (Higher-Dimensional Transfer on `Z^d` & Reflection Monotonicity):**
   - Clearly distinguishes two-variable cylindrical wedge barriers (`4c + eps < 1`, zero dimension degradation and universal sharpness at `c = 1/4` for all `d >= 2` via Lean-verified `discLapD_cylindrical_eq_discLap2D` and `cylindrical_W1_sharpness_all_d`) from all-coordinate symmetric barriers (`8c + 2eps < 1`, `c < 1/8` for `d >= 3`).
   - Supplies a complete, self-contained 6-line proof of reflection monotonicity on `Z^d` via half-integer hyperplane reflections and the least-action principle.
5. **Expanded Formal & Exact Verification:**
   - **Lean 4.36.0 (`lean/SandpileSharpHessianExt.lean`, 1,371 lines):** 23 public theorems, zero imports, `lean -DwarningAsError=true` exit 0, zero warnings, zero `sorry`, zero custom axioms (2 literally 0-axiom certificates, 19 `[propext, Quot.sound]`, 2 `[propext, Classical.choice, Quot.sound]`). Verbatim audit in `data/lean_axioms_audit.txt`.
   - **Python Exact Verifier (`src/verify_sandpile_sharp_hessian_ext.py`, `tests/test_sandpile_sharp_hessian_ext.py`):** `AST 0/0/0` zero-float policy, cap-free complete finite-simplex search on Ring 1 (no heuristic `+4` bound), `pytest -W error` 5/5 pass, deterministic JSON report in `data/verification_report.json`.

## Reproduction

```bash
# 1. Verify Lean 4.36.0 formalization (zero imports, zero warnings, zero sorry)
lean -DwarningAsError=true lean/SandpileSharpHessianExt.lean

# 2. Verify zero-float exact Python test suite and regenerate data/verification_report.json
pytest -v -W error tests/test_sandpile_sharp_hessian_ext.py
python src/verify_sandpile_sharp_hessian_ext.py

# 3. Verify bundle integrity
sha256sum -c MANIFEST.sha256
```
