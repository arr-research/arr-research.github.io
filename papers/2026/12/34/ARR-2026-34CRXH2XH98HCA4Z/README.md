# Bound Entanglement Drops Quantum Ricci Curvature

**Non-Decomposable Curvature Entanglement Witnesses, Re-Entrant $\mathrm{SO}(3)$ Phases, and Curvature Sign-Flips**

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)
- **Licenses:** MIT (code, Lean 4 proofs, certificates), CC-BY-4.0 (manuscript), CC0-1.0 (metadata)
- **Governance:** AIRR-FOUNDER-1.0 (assisted by Google Antigravity)

## Summary of Machine-Verified Results

1. **Universal Three-Tier Quantum Ricci Curvature Hierarchy & Qubit Collapse ($d=2$):**
   $$\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}) \le \kappa_{\mathrm{BE}}^{\mathrm{PPT}}(\mathcal{L}) \le \kappa_{\mathrm{BE}}(\mathcal{L}),$$
   with exact Størmer–Woronowicz collapse $\kappa_{\mathrm{BE}}^{\mathrm{PPT}}(\mathcal{L}) = \kappa_{\mathrm{BE}}(\mathcal{L})$ for every tracial qubit QMS ($d=2$).
2. **Exact Irreducible Quartic Law on the $\mathrm{SO}(3)$ Spin-1 Casimir Laplacian $\mathcal{L}_{\mathrm{Cas}}^{(3)}$:**
   $$\kappa_{\mathrm{BE}}^{\mathrm{cb}} = \frac{1}{2} \;<\; \kappa_{\mathrm{BE}}^{\mathrm{PPT}} = c^* \in \left(\frac{7285}{10000}, \frac{7286}{10000}\right) \;<\; 1 = \kappa_{\mathrm{BE}},$$
   where $c^* \approx 0.728547700136$ is the unique root in $(\frac{3}{5}, 1)$ of $c^4 - 26 c^3 + 173 c^2 - 184 c + 52 = 0$, derived from the exact radical-free $8$-dimensional $\mathrm{SO}(3)\times\mathbb{Z}_2$ Wigner-$6j$ commutant ($T_8^2 = I_8$, $W T_8 = T_8^T W$), with primal & dual optimality proved over $\mathbb{Q}[c]/(f(c))$ and $\kappa_{\mathrm{BE}} = 1$ proved analytically via an exact $4\times 4 \oplus 4\times 4$ block decomposition.
3. **Four-Phase Re-Entrant $\mathrm{SO}(3)$ Phase Diagram on $\mathcal{L}_s = (1-s)\mathcal{L}_{\mathfrak{so}(3)} + s\mathcal{L}_{\mathfrak{p}}$:**
   Zero-float certified across all four phases ($s = 0$, Phase II pinch $s = \frac{1}{10}$ with gap $\le \frac{51}{100000}$, Phase III strict $>19\times$ re-entrance at $s = \frac{1}{5}$ with gap $\ge \frac{12617}{1250050}$, and Phase IV exact decomposability at isotropic depolarizing $s = \frac{1}{2}$ [purely co-positive $P=0$, $\kappa=\frac{9}{2}$] and pure symmetric space $s = 1$ [$\kappa = \frac{14}{3}$]).
4. **First Bound-Entanglement-Induced Quantum Ricci Curvature Sign-Flip ($\mathcal{L}_0^{(3)} + \frac{8}{25}\mathcal{L}_{\mathrm{dep}}$):**
   $$\kappa_{\mathrm{BE}}^{\mathrm{cb}} \le -\frac{952551}{685675} < -\frac{1}{10} \le \kappa_{\mathrm{BE}}^{\mathrm{PPT}} \le -\frac{6138301}{300495200} < -\frac{1}{50} < \mathbf{0} < +\frac{1}{100} \le \kappa_{\mathrm{BE}}$$
   certified via exact $24\times 24$ Gaussian-integer Bareiss certificates and a $48\times 48$ pure-integer $\mathrm{Sym}^2(\mathbb{C}^3)$ DPS-2 certificate, proving the unshifted $\mathbf{M}_{\Gamma_2}$ itself is a non-decomposable entanglement witness.
5. **Zero-Float Resolution of Open Problem 2 of `ARR-2026-4CS3XH1KG58WZ82S` ($\mathbf{M}_{\mathrm{BG}}(2, c)$):**
   $$c_{\mathrm{BG}}^{\mathrm{cb}}(2) = \frac{1}{2} < \frac{11}{20} \le c_{\mathrm{BG}}^{\mathrm{PPT}}(2) \le \frac{12300}{20521} < \frac{3}{5} < \frac{7}{10} \le c_{\mathrm{BG}}^{(m=1)}(2).$$

## Reproducing All Verification Artifacts

### 1. AST-Audited Zero-Float SymPy Verifier (`python/verify_zero_float.py`)
```bash
python python/verify_zero_float.py
```
Expected status: `ZERO_FLOAT_AST_CLEAN`, all 5 suites passing with
`master_sha256 = 0839a77df7eacf7f6ac341c7ef93c0261f95d7846ce163dabb292b6cceed98d3`.

### 2. Standalone Zero-Mathlib Lean 4.36.0 Formalization (`lean/`)
```bash
cd lean
lean -DwarningAsError=true -o BoundEntanglementCurvature.olean BoundEntanglementCurvature.lean
LEAN_PATH=. lean -DwarningAsError=true AuditAxioms.lean
```
Expected status: `31/31` theorems compiled with `0 sorry`, `0 warnings`, standard axioms only (`19/31` Choice-free, `5/31` axiom-free).
