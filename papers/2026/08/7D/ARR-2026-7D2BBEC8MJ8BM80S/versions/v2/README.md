# ARR-2026-7D2BBEC8MJ8BM80S (Version 2)

**Title:** Cellulation-Independent Boundary Gauge Averaging and Sharp Class-Sector Gaps in Two-Dimensional Yang–Mills  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
**Version ID:** `arr:version:c1ce5b96-abeb-49c4-b2ed-6830c164d4e8`  
**Date:** 2026-12-05  
**Canonical PDF (`paper.pdf`) SHA-256:** `b3831514b4b18de2b90694ea3a2358f80fad0f683a4a87badb501781f5082d6e`

## Version 2 Summary

Version 2 resolves all structural, topological, formalization, and editorial defects identified in Version 1:

1. **Formal Definition of Regular Finite PL Cellulation (Definition 3.1) & PL Radial Cut (Lemma 3.5):** Excludes loops, pinched faces, and wild non-PL edges so PL general position in Lemma 3.5 is self-contained (including explicit bigon subdivision and duplicated cut vertices $w_1^\pm, w_2^\pm$).
2. **Pointwise Fixed-Boundary Disk Collapse (Lemma 3.6) & Repaired Radial-Cut Disintegration (Lemma 3.7):**
   - Lemma 3.6 proves fixed-boundary disk collapse *pointwise* for every frozen boundary assignment $u_{\partial D}$ via a boundary-rooted internal spanning forest $T_{\mathrm{int}}$ ($k_v = 1$ on all boundary vertices $V(\partial D)$) and planar dual-tree Migdal face merging, closing any tied-vs-untied cut-edge gap.
   - Lemma 3.7 explicitly handles arbitrary radial-cut lengths $m \ge 1$ ($k_{w_1} = k_{w_2} = 1$), tracks boundary prefix paths $a_1, b_1$, applies the Haar bi-invariant shift $x = a_1^{-1} y b_1$, and uses centrality of $A_D$, leading to Proposition 3.8 and Theorem 3.9.
3. **Nontrivial Group Hypothesis ($\dim(\mathsf{G}) \ge 1$):** Added throughout Theorem 1.1, Section 5, Theorem 5.1, Corollary 5.2, and Proposition 5.4, with Remark 1.2 isolating the degenerate case $\mathsf{G} = \{1\}$.
4. **All-$L^2$ Parseval Strict Reflection Positivity (Appendix A):** Direct Parseval proof of strict positivity for all $F \in L^2_{\mathrm{cl}}(\mathsf{G}) \setminus \{0\}$.
5. **Self-Contained Standalone Verification Payload:**
   - `lean/YangMillsClassGapCore.lean` (`lean-toolchain` = `leanprover/lean4:v4.36.0`): 44/44 public theorems audited in `data/lean_axioms_audit.txt` (17 zero-axiom, 25 `[propext]`/`[propext, Quot.sound]`, 2 `[propext, Classical.choice, Quot.sound]`), 0 `sorry`, 0 warnings under `lean -DwarningAsError=true`, 0 custom axioms, 0 `ofReduceBool`/`trustCompiler`.
   - `src/verify_ym2d_v2.py` & `tests/test_ym2d_v2.py`: stdlib-only exact-`Fraction`/`Int` (AST 0/0/0, 7/7 `pytest -W error`), directly integrating 5 multi-edge $S_3$ annular cellulations (including a strictly regular zero-pinched-vertex 2-quadrilateral annulus and a 3-face cellulation with a genuine interior vertex) and 3 multi-edge $Q_8$ annular cellulations plus exact rational Chebyshev/Catalan $\mathrm{SU}(2)$ Weyl character orthogonality.

## Independent Reproduction

```bash
lean -DwarningAsError=true lean/YangMillsClassGapCore.lean
python3 src/verify_ym2d_v2.py
pytest -W error -v tests/test_ym2d_v2.py
sha256sum -c MANIFEST.sha256
```

## Bundle Inventory

- `paper.pdf`, `paper.tex`, `refs.bib`, `paper.md`, `paper.txt`
- `lean-toolchain`, `lean/YangMillsClassGapCore.lean`, `data/lean_axioms_audit.txt`
- `src/verify_ym2d_v2.py`, `tests/test_ym2d_v2.py`, `data/verification_report.json`
- `README.md`, `CITATION.cff`, `LICENSES/README.md`, `MANIFEST.sha256`
