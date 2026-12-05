# Exact Complete Entropic Ricci Curvature of All Finite-Dimensional Conditional Expectations, Entanglement-Drop Dichotomy, and Bound-Entanglement Breaking of PPT Collapse

Companion MIT verification archive for AIRR record **`ARR-2026-162R2GHEFM9ZG8S4` (v1)** by **Lluis Eriksson** (`Independent Researcher, Östersund, Sweden`, `editor@airr.science`).

## Main Results
1. **Universal Non-Tracial Conserved-Weight Boundary Linearization (Theorem 2.1):** For every GNS-symmetric semigroup and entanglement class $\mathcal{C} \in \{\mathrm{CQ}, \mathrm{sep}, \mathrm{PPT}, \mathrm{cb}\}$, $\kappa_{\mathrm{CM},\Lambda}^{\mathcal{C}}(\mathcal{L}) \le \kappa_{\mathrm{BE},R}^{\mathcal{C}}(\mathcal{L})$.
2. **Exact Complete Entropic Ricci Curvature for Every Finite-Dimensional Conditional Expectation (Theorem 3.3):**
   $$\kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathcal{E}_{\mathcal{N},\sigma} - \mathrm{id}) = \frac{1}{2} + C_{\mathrm{cb}}(\mathcal{E}_{\mathcal{N},\sigma}) = \frac{1}{2} + \left(\sum_{\alpha=1}^r \mathrm{Tr}(\sigma_\alpha^{-1})\right)^{-1},$$
   universally improving Münch–Wirth–Zhang (2024, Prop. 3.14), sharpening $\mathrm{CMLSI} \ge 1 + 2 C_{\mathrm{cb}}$, and resolving Open Problem 1 of `ARR-2026-22F89RHN339RRRCD`.
3. **Complete Entanglement-Drop Dichotomy & Commutative PPT Collapse (Theorem 4.1):** Exact zero-drop characterization ($n_\alpha \ge m_\alpha$ for arbitrary faithful $\sigma$), tracial strict-drop formula, and commutative non-tracial PPT collapse.
4. **Bound-Entanglement Breaking of PPT Collapse (Theorem 4.2):** Pure-integer $6\times 3$ Tiles-UPB witness on $\mathcal{E}_{M_2(\mathbb{C})\otimes I_3} - \mathrm{id}$ certifying
   $$\frac{11}{18} = \kappa_{\mathrm{CM}}^{\mathrm{cb}} \le \kappa_{\mathrm{CM}}^{\mathrm{PPT}} \le \frac{1{,}854{,}220{,}191}{2{,}994{,}434{,}263} < \frac{31}{50} < \frac{9}{14} = \kappa_{\mathrm{CM}}^{\mathrm{sep}} = \kappa_{\mathrm{CM}}^{\mathrm{CQ}}$$
   (closing $>74.45\%$ of the gap and certifying non-decomposability of $\mathcal{E}_{M_2\otimes I_3}^* - \frac{1}{6}\mathrm{id}_6$).

## Verification Summary
- **Standalone `Init`-only Lean 4.36.0 (`lean/UniversalCondExpRicci.lean`):** 28 theorems, `-DwarningAsError=true`, zero `sorry`, zero `native_decide`, zero custom axioms.
- **AST-Audited Zero-Float SymPy (`verify/verify_zero_float.py`):** `ZERO_FLOAT_AST_CLEAN`, 5/5 suites passing, deterministic `master_sha256 = 4f002999a71d29b003218ff82c7d9dc3466c6032317a8a219230fcb239b919fd`.
