# ARR-2026-7Y0JB8HMBD8VEAWG (v2)

**Parametric Double-Gadget Capacity, Exact 12-Vertex Forest Minimality, Extremal Transition-Graph Classification, and Exact-$\mathbb{Z}$ Realizations for Pseudolinear Polygon Intersections**

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden · `editor@airr.science`)
- **Record ID:** `ARR-2026-7Y0JB8HMBD8VEAWG`
- **Version:** `v2` (`arr:version:92494d62-6f36-4197-8792-a48c3f221699`) · **Date:** `2026-12-05`
- **Canonical PDF (`paper.pdf`) SHA-256:** `252c92ad07057b657bb8d9955ab25b375638ba0d9dce2006695b0d3b90bb9b9b`
- **Python Verification Digest (`CERT_SHA256`):** `f827ea8af6286bd714a75020c6cfea65ff9ae3f8a21592baf977ea86d8180e7f`

## Summary of Results

Working explicitly above a self-contained four-part combinatorial axiom interface **(A1)–(A4)** isolating the topological and cut-allocation inputs of Bakaev (`arXiv:2611.37919v1`), this manuscript proves and machine-verifies:

1. **Post-deletion monotonicity, degree-2 confinement, and forest edge-counting cap (Lemma 3.1):**
   - Induced-forest nearness preservation under vertex deletion $F = U - W$ (proved in Lean 4 with **zero axioms**);
   - Finite-list degree-2 confinement $|V_2| \le 2D$ and deletion accounting $k_{\mathrm{del}} \le \mu(U) + \min(\mu(U), 2D)$ from explicit (A2b)+(A2c);
   - Direct forest edge-counting proof of both the $K_3$ Forest Rule and $D_{\mathrm{surv}} = 0 \implies k_P, k_Q \le 3$.
2. **Parametric double-gadget capacity law, $k_{\mathrm{surv}} = 7$ uniqueness, and exact 12-vertex minimality (Theorem 3.2):**
   - $k \le \mu(U) + \min(\mu(U), 2D) + 6 + \mathbf{1}_{D \ge 1} \le 2\mu(U) + 7$, strictly sharper whenever $D = 0$ or $2D < \mu(U)$;
   - $k_{\mathrm{surv}} = 7 \iff (D_{\mathrm{surv}} = 1 \wedge k_P = k_Q = 4)$;
   - $V_{\min}(k_{\mathrm{surv}} = 7) = V_{\min}(k_{\mathrm{surv}} = 6; D_{\mathrm{surv}} = 0) = 12$ via constructive finite-set injection $\mathrm{Fin}\,12 \hookrightarrow \mathrm{Fin}\,V$ and Lean `rfl`-certified witnesses $T_{12}$ and $F_{12}$.
3. **Complete exhaustive extremal transition-graph classification at $X = (m-1)(n-1)+2 \iff c = \mu + 3$ (Theorem 4.2 & Table 1):**
   - Covers **all** $c \ge 3$ across all five regimes (including $c \in \{3, 4\}$ for star-plus-triangle and two distinct stars, and both $3 \le c \le 7$ and $c \ge 8$ for $D \ge 1$ common stars), with exact ceilings, $\Delta X \ge 2$ parity gap above each ceiling, unconditional $c \le 7$ for every $D = 0$ extremal pair, and large-component rigidity ($c \ge 8$) forcing a common star $H \cong K_{1,c-1}$ with $\sum_{V \ne U}\mu(V) \le 1$ and $D \ge \lceil(c - 6)/2\rceil$.
4. **Explicit closed-form all-parity integer constructions and corrected full transition graphs (Theorem 5.1 & Table 2):**
   - Odd--odd $(m-1)(n-1)+2$ ($H \cong K_3$, 3 double gadgets): 25/25 verified ($m, n \in \{3,5,7,9,11\}$), 25/25 full strict GP;
   - Even--even $mn$ ($H \cong C_m \sqcup C_n$): 16/16 verified ($m, n \in \{4,6,8,10\}$), 16/16 full strict GP;
   - Even--odd $m(n-1)$ ($H \cong C_n$): 20/20 verified ($\{4,6,8,10\} \times \{3,5,7,9,11\}$), 20/20 full strict GP;
   - Multi-triangle $3k(k-1)$ ($k \in \{3, 4, 5\} \to 18, 36, 60$): 3/3 full strict GP.

## Reproduction Commands

### 1. Lean 4.36.0 Formalization (0 imports, 0 sorry, 0 warnings, 0 Classical.choice, 0 Lean.ofReduceBool)
```bash
lean -DwarningAsError=true lean/PseudolinearIntersectionsSharp.lean
```
Produces exit code `0` and the exact 14-theorem axiom audit recorded verbatim in `data/lean_axioms_audit.txt`:
- **No axioms (empty set):** `post_deletion_nearness_preserved`, `pairwise_incident_star_or_triangle`
- **`[propext]` only (`rfl` certificates):** `forest_k7_tree_witness_zero_axiom`, `forest_k6_d0_witness_zero_axiom`, `exact_polygon_extremal_and_transition_certs`
- **`[propext, Quot.sound]` only:** `crossing_euler_parity_bound`, `degree_two_confinement_bound`, `forest_pure_family_cap_three`, `parametric_double_gadget_capacity`, `card_le_of_injective_fin`, `vertex_minimality_from_six_disjoint_bases`, `bakaev_upper_bound_all_cases`, `extremal_transition_classification`, `multi_polygon_uniform_sum_bound`

### 2. Zero-Float Exact-$\mathbb{Z}$ Python Verifier & Pytest Suite
```bash
python3 -W error src/verify_pseudolinear_intersections_sharp.py
pytest -W error -v tests/test_pseudolinear_intersections_sharp.py
```
Runs `6/6` tests passing, confirms `0` float literals / `0` `float()` calls / `0` `ast.Div` nodes / `0` disallowed imports, and reproduces `data/verification_report.json` (`CERT_SHA256 = f827ea8af6286bd714a75020c6cfea65ff9ae3f8a21592baf977ea86d8180e7f`).

### 3. LaTeX Compilation
```bash
pdflatex paper.tex && bibtex paper && pdflatex paper.tex && pdflatex paper.tex
```
Compiles cleanly with `0` overfull hboxes and `0` warnings.
