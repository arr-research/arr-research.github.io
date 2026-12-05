# Permanent vs. Determinant in Modern Tensor Ranks

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
**Licenses:** Manuscript `CC-BY-4.0`; Lean 4 formalization and Python verification suite `MIT`.

## Main Results

Directly contrasting recent breakthroughs on the determinant tensor $\det_n$ (Lampert–Moshkovitz, `arXiv:2509.06294`), we establish a sharp structural chasm between the permanent tensor $\mathrm{perm}_n$, the determinant tensor $\det_n$, and general symmetric-group immanants $\mathrm{imm}_\lambda$ across all modern tensor rank parameters (slice rank $\mathrm{sr}$, partition rank $\mathrm{pr}$, geometric rank $\mathrm{gr}$, analytic rank $\mathrm{ar}_{\mathbb{F}_q}$, and subrank $Q$):

1. **Universal Slice Rank & Discrete Coordinate Laplace Rigidity (Theorem 2.1):**
   - Proves $\mathrm{sr}_{\mathbb{F}}(\mathrm{perm}_n) = \mathrm{sr}_{\mathbb{F}}(\det_n) = n$ for every $n \ge 2$ and every field $\mathbb{F}$ via Hall's Marriage Theorem and reverse-RREF lower-triangularization.
   - Proves the universal non-mixed subspace dichotomy for all $n \ge 3$ and all fields $\mathbb{F}$ (no mixed codimension tuple $(r_1, \dots, r_n)$ with $\sum r_k = n$ can annihilate $\mathrm{perm}_n$ or $\det_n$).
   - Proves **Discrete Coordinate Laplace Rigidity of $\mathrm{perm}_n$** for every $n \ge 3$ and every field $\mathbb{F}$ with $\mathrm{char}(\mathbb{F}) \ne 2$: every minimal slice-rank-$n$ annihilating subspace tuple $(W_1, \dots, W_n)$ of $\mathrm{perm}_n$ is strictly one of the $2n$ coordinate Laplace tuples ($n$ row tuples, $n$ column hyperplane tuples), with zero continuous $\mathrm{GL}_n$ hyperplane moduli — contrasting sharply with $\det_n$'s continuous $\mathbb{P}^{n-1}$ family and collapsing discontinuously at $\mathrm{char}(\mathbb{F}) = 2$.
2. **Exact Characteristic-2 Geometric/Partition-Rank Collapse & Immanant Dichotomies (Theorem 3.2):**
   - Exact weighted-$S_3$ parity discriminant $\Delta_3(a) = a(\mathrm{id})a(123)a(132) + a(12)a(13)a(23)$ characterizing $\mathrm{gr}_{\mathbb{F}}(T_a) = 2 \iff \Delta_3(a) = 0$.
   - Exact closed-form finite-field analytic rank counts over all $\mathbb{F}_q$: $q^4 + q^3 - q$ for $\det_3$, $5q^3 - 6q^2 + 3q - 1$ for $\mathrm{perm}_3$ (odd $q$), and $(2q - 1)^3$ for $\mathrm{imm}_{(2,1)}$ (odd $q$).
   - **All-Odd-Characteristic Proof for $\mathrm{perm}_4$:** $\mathrm{gr}_{\mathbb{F}}(\mathrm{perm}_4) = \mathrm{pr}_{\mathbb{F}}(\mathrm{perm}_4) = \mathrm{sr}_{\mathbb{F}}(\mathrm{perm}_4) = 4$ for **every** field $\mathbb{F}$ of characteristic $\ne 2$ (via explicit $\mathbb{Z}$-Nullstellensatz identities on $L_4$ with multipliers $1, 1, 4, 2^4 \cdot 1023311$ paired with complementary subspace $L_4'$ closing $p = 1023311$), vs. $\mathrm{gr}_{\mathbb{F}_2}(\mathrm{perm}_4) = 2 < \mathrm{pr}_{\mathbb{F}_2}(\mathrm{perm}_4) = 3 < \mathrm{sr}_{\mathbb{F}_2}(\mathrm{perm}_4) = 4$ in characteristic $2$.
   - **Pure Circulant $n = 5$ Full-Rank Certification:** $\mathrm{gr}(\mathrm{perm}_5) = \mathrm{pr}(\mathrm{perm}_5) = \mathrm{sr}(\mathrm{perm}_5) = 5$ over $\mathbb{F}_5, \mathbb{F}_7, \mathbb{Q}, \mathbb{C}$, plus full-rank rigidity $\mathrm{gr}_{\mathbb{C}}(T) = \mathrm{pr}_{\mathbb{C}}(T) = \mathrm{sr}_{\mathbb{C}}(T) = 4$ for all four non-determinant $S_4$ immanants and $T_{A_4}$.
3. **Universal Fiber-Matrix Rank Dichotomy & Borel–Laplace Affine Disjointness (Theorem 4.1):**
   - For all $n \ge 3$, the determinant fiber matrix $B_{\det}(M')$ has universal rank $\le 2$, whereas $B_{\mathrm{perm}}([I_{n-2} \mid \mathbf{1} \mid \mathbf{1}])$ has exact determinant $(-1)^{n-1} 2^{n-2} \ne 0$ over **every** field of characteristic $\ne 2$.
   - Formal algebraic Borel–Laplace functional $\mathcal{L}[t^k] = k!$ proves $V_n(\mathrm{perm}_n) \cap ([\operatorname{diag}(x) \mid \mathbf{0}] + J_{n-1,n}) = \emptyset$ for every $n \ge 2$ and every field of characteristic $0$ or $p > n - 1$.
4. **Exact Universal Subrank of $\det_n$ and $\perm_3$ (Theorem 5.1):**
   - For every $n \ge 2$ and every field $\mathbb{F}$, the $I_n + C_n$ cyclic restriction annihilates all $2^n - 2$ mixed terms, proving $Q_{\mathbb{F}}(\det_n) = 2$ identically and $Q_{\mathbb{F}}(\mathrm{perm}_n) \ge 2$, while the rank-$\ge 2$ contraction barrier yields $Q_{\mathbb{F}}(\mathrm{perm}_3) = 2$ over every field $\mathbb{F}$.

## Verification

### Layer 1: Standalone Lean 4.36.0 (Zero Mathlib, Zero `sorry`, `-DwarningAsError=true`)
```bash
cd lean
lean -DwarningAsError=true -o PermanentDeterminantTensorRank.olean PermanentDeterminantTensorRank.lean
LEAN_PATH=. lean -DwarningAsError=true AuditAxioms.lean
```
Audits **18 universal theorems** (including the full 16-variable symplectic Pfaffian `det_4` partition-rank-3 identity over $\mathbb{Z}$ and the formal `Fin n -> Bool` cyclic mixed-term collision theorem) using core Lean axioms only (`propext`, `Classical.choice`, `Quot.sound`).

### Layer 2: AST-Audited Zero-Float Python / SymPy Suite
```bash
pytest -v
python scripts/verify_perm_det_chasm.py
```
Runs 5/5 exact symbolic tests (`ZERO_FLOAT_AST_CLEAN`).
