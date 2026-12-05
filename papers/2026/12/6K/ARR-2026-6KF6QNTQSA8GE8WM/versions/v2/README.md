# ARR-2026-6KF6QNTQSA8GE8WM v2 — Centered-Moment Parity Decoupling, Vandermonde Minimal-Support Rigidity, Adjacent-Pair 4-Weight Palindromic Deficit-3 Classification, and Mod-p and Mod-2 Binomial Congruences for the von zur Gathen--Roche Conjecture

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)
Supersedes: `ARR-2026-6KF6QNTQSA8GE8WM` v1 (`arr:version:b468f53e-e241-464b-8678-239d90f01526`)
Version ID (v2): `arr:version:df2df4c4-0a33-4177-8f1d-26597a4979cd`
Canonical PDF SHA-256: `25fa7863dfb9f67c6c3ec42cf7343cb7226522c863b1eb652ff8ab0a619fe884` (551572 bytes)

## Summary of Version 2

Version 2 addresses every scope, formalization, bibliographic, and typesetting issue identified in v1:

- **Calibrated title and explicit 3-tier scope boundary:** Reframed from "Exact Unimodal Deficit-3 Classification" / "$p$-Adic Obstructions" to "Adjacent-Pair 4-Weight Palindromic Deficit-3 Classification" and "Mod-$p$ and Mod-$2$ Binomial Congruences", with explicit separation between universally mechanized Lean 4.36.0 theorems, analytical prose proofs, and finite exact integer censuses (Abstract, Remark 1.1, Table 3).
- **Upgraded standalone Lean 4.36.0 kernel (`lean/OV82_VonZurGathenRoche.lean`):** Expanded from 10 to **39 public theorems** (zero external imports, zero `sorry`, zero warnings under `-DwarningAsError=true`, zero custom axioms; all 39 public theorems audited verbatim in `data/lean_axioms_audit.txt`), adding universal proofs of:
  - centered-moment parity decoupling (`centeredMoment_parity_decoupling`), palindromic vanishing (`centeredMoment_palindromic_zero`), constant-function vanishing (`centeredMoment_const_zero`), and self-dual vanishing (`centeredMoment_selfDual_zero`);
  - Pascal finite-difference and single-variable restriction inheritance (`polyMoment_succ`, `restriction_inheritance_zero`, `restriction_inheritance_one`);
  - 2- and 3-point Vandermonde non-vanishing, trivial kernels, 3-point Lagrange invariance, and minimal-support lower bounds (`vander2_det_ne_zero`, `vander2_kernel_trivial`, `vander3_det_ne_zero`, `vander3_lagrange_invariance`, `vander3_kernel_trivial`, `min_support_2weight_cannot_d2`, `min_support_3weight_cannot_d3`);
  - universal mod-2 Lucas congruences (`binom_pow2_sub_one_odd`, `binom_pow2_even`, `binom_pow2_sub_two_parity`), Fermat $2^a+1$ obstruction (`fermat_ballot_mod2_obstruction`), Mersenne $2^a-1$ mod-4 obstruction (`mersenne_ballot_mod4_obstruction`), and universal odd-prime mod-$p$ ballot obstruction (`binom_prime_sub_one_mod`, `odd_prime_no_palindromic_deficit3`);
  - all v1 adjacent/unimodal deficit-2/3/4 theorems and composite $3 \mid (n+1)$ / finite witness theorems preserved with exact 1:1 documentation.
- **Exact zero-float Python suite (`src/verify_ov82_vzgr.py` & `tests/test_ov82_vzgr.py`):** Stdlib-only, AST-audited (0 float literals, 0 `float()` calls, 0 `/` true-division operators, 0 external numeric imports), reports measured integer runtime in ms via `time.perf_counter_ns` (~1.1 s on Linux), outputs deterministic `data/verification_report.json` (`SHA256_16 = 7c8089ebaedddc66`), and passes 7/7 tests under `pytest -W error`.
- **Clean presentation & expanded bibliography:** 11 verified references (1878–2026, including O'Donnell 2014, Castro–Medina 2011/2014, Cusick–Stănică 2017, Paturi 1992, and Sun–Wang 2026) in `refs.bib`, zero LaTeX warnings, zero overfull hboxes, and verified bold Page-1 vertical left-margin AIRR branding stamp.

## Reproducibility

```bash
lean -DwarningAsError=true lean/OV82_VonZurGathenRoche.lean
python src/verify_ov82_vzgr.py
pytest -W error tests/test_ov82_vzgr.py
```
