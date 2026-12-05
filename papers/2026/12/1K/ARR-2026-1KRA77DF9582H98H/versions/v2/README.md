# Dihedral Symmetry, Quaternion Sign-Parity Rigidity, Valid Prefix Bounds, and Complete Certification of Graham's Rearrangement Conjecture for All Groups of Order |G| <= 14

- **Record ID:** `ARR-2026-1KRA77DF9582H98H` (Version 2)
- **Version ID:** `arr:version:d8db0ba5-1db7-4d7d-aaa1-5f4bb0110821`
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)
- **Date:** 2026-12-05
- **Canonical PDF:** `paper.pdf`
- **Canonical PDF SHA-256:** `883d08eefdf52c5a3e781b1795dcb10c16d470fca2e76883821acb6f920a0908`

## Overview of Version 2 Upgrades

This v2 release expands the v1 formalization and verification suite across four major dimensions:

1. **Full List-Level Dihedral $D_k$ Formalization (`lean/GrahamRearrangementSymmetry.lean`):**
   - Standalone zero-import Lean 4.36.0 (`lean -DwarningAsError=true`), **18 public theorems** (`0 sorry`, `0 warnings`, `0 custom axioms`, `0 Lean.ofReduceBool`).
   - Preserves all 8 v1 theorems and adds full abstract-group (`GroupOps G`) list-level proofs of the dihedral identities ($\tau^2 = \mathrm{id}$, $\tau\rho\tau = \rho^{-1}$), $\rho$-invariance of $\calV_1$ with explicit unwrapping of cyclic wrap-around pairs $(s_k, s_1)$, $\tau$-invariance of $\calV_{\mathrm{str}}$ and $\calV_1$, reflection-conjugation parity preservation $(c+2u)\bmod 2m \equiv c\pmod 2$, odd-$k$ and even-$k$ fixed-point obstructions, cyclic-shift freeness on duplicate-free lists, and the machine-checked $S_3$ sharpness witness ($v_1 = 4 \not\equiv 0 \pmod 8$).
2. **Complete In-Kernel Lean 4.36.0 Proof of $Q_8$ Non-Sequenceability & Free $\Aut(Q_8)$-Orbit Rigidity:**
   - Directly proves `q8_enum_complete` (soundness and completeness of the structurally recursive pruned enumerator over all permutations of any target list in $Q_8$), `q8_non_sequenceable_and_s7_rigidity` ($\calV_{\mathrm{str}}(Q_8, S_7) = \emptyset$, $\calV_1(Q_8, S_7) = \emptyset$, $p_7 = -1$, and $(r_1, r_{-1}) \in \{(3,6),(4,3)\}$ across all $7! = 5{,}040$ permutations with zero reliance on external citation), `q8_s6_rigidity_complete`, and `q8_exact_counts_and_free_aut_orbits` (certifying $|\Aut(Q_8)| = 24$ and exact $48 = 24 + 24$ disjoint free $\Aut(Q_8)$-orbit decompositions for both $S_6$ and $S_7$).
3. **Genuine Pairwise Non-Isomorphism & Live Full-Census Pytest (`src/`, `tests/`):**
   - Pure integer / `fractions.Fraction` verifier (`AST_AUDIT = (0, 0, 0)`).
   - Certifies group axioms and genuine pairwise non-isomorphism across all 26 nontrivial groups of order $2 \le |G| \le 14$ via distinct isomorphism-invariant fingerprints `(order, abelian, element-order multiset, |Z(G)|, |[G,G]|, conjugacy-class size multiset)` plus fallback exact bijection search.
   - `pytest -v -W error` recomputes **live** all 26 groups ($34{,}060$ nonempty subsets), all 793 exact $|G| \le 8$ multiplicity/symmetry checks, $Q_8$ free $\Aut(Q_8)$-orbits, and byte-exact agreement with `data/verification_report.json` (`sha256_16 = 769acad1307d544e`) in ~4.3 s.
4. **Calibrated Citations, Mathematical Precision, and Clean Typesetting:**
   - Accurately attributes Gordon (1961) for the abelian sequenceability classification and cites verified literature (`Gordon1961`, `Graham1971`, `Keedwell1981`, `Anderson1987`, `Ollis2013`, `Ollis2020`, `Costa2022`, `Kravitz2024`, `BedertKravitz2024`).
   - Calibrates Proposition 5.1 honestly as elementary falling-factorial / Weierstrass exposure inequalities alongside Theorem 5.2's universal $m$-prefix density and deterministic greedy bounds.

## Reproducibility Commands

```bash
# 1. Verify standalone Lean 4.36.0 formalization (0 imports, 0 warnings, 0 sorry)
lean -DwarningAsError=true lean/GrahamRearrangementSymmetry.lean

# 2. Run zero-float Python verifier (regenerates data/verification_report.json)
python3 src/verify_graham_rearrangement_symmetry.py

# 3. Run full live pytest verification suite (4/4 passing under -W error)
pytest -v -W error tests/test_graham_rearrangement_symmetry.py

# 4. Verify bundle SHA-256 manifest
sha256sum -c MANIFEST.sha256
```

## Bundle Contents

- `paper.pdf` — Canonical compiled manuscript (12 pages, A4, zero overfull hboxes > 2 pt)
- `paper.tex`, `refs.bib` — LaTeX source and BibTeX bibliography
- `paper.md`, `paper.txt` — Markdown and plain-text renderings
- `lean/GrahamRearrangementSymmetry.lean` — Standalone Lean 4.36.0 formalization (18 public theorems)
- `lean-toolchain` — `leanprover/lean4:v4.36.0`
- `data/lean_axioms_audit.txt` — Verbatim `#print axioms` audit for all 18 public Lean theorems
- `src/verify_graham_rearrangement_symmetry.py` — Zero-float exact verifier (`AST (0, 0, 0)`)
- `tests/test_graham_rearrangement_symmetry.py` — Live full-census pytest suite (`4/4` tests)
- `data/verification_report.json` — Pinned canonical verification report (`sha256_16 = 769acad1307d544e`)
- `CITATION.cff`, `LICENSES/README.md`, `MANIFEST.sha256` — Metadata, licensing, and SHA-256 manifest
