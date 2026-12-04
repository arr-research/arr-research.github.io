# The Stabilizer and Hypergraph-State Chromatic Chasm

**Exact Quantum–Classical Coloring Phase Transitions Across Qubit Graph States, Complex Flat Stabilizers, and Odd-Prime Reed–Muller Hierarchies**

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)

## Main Results

1. **Universal Quantum Chromatic Rigidity & Disjunctive Amplification (Theorem 2.1):**
   For every prime $p \ge 2$ and every modulus-one phase family containing the $p^n$ linear Fourier characters, all five quantum/spectral coloring invariants collapse identically to $\omega = \vartheta(\overline{\Gamma}) = \xi_f = \xi = \chi_q = p^n$, while separable tensor products induce exact disjunctive products with strictly multiplicative independence number $\alpha(G \ast H) = \alpha(G)\,\alpha(H)$.
2. **Odd-Prime Stabilizer Collapse vs. Cubic Qutrit Breakdown (Theorem 3.1):**
   - For every odd prime $p \ge 3$ and every $n \ge 1$, quadratic flat stabilizer orthogonality graphs satisfy $\chi(\Gamma_{\mathrm{GRM}_p}(2,n)) = \chi_q = p^n$ (zero quantum–classical gap).
   - Ascending to cubic non-Clifford phases ($r = 3$) breaks classical $p^n$-colorability immediately on two qutrits: $\Gamma_{\mathrm{GRM}_3}(3,2)$ ($2187$ vertices, exact $5$-level spectrum, Hoffman bound $9$) contains a $14$-block ($126$-vertex) uncoverable core certifying $\alpha \le 225$, $\chi \ge 10 > 9 = \chi_q$, and $\chi/\chi_q \ge (27/25)^{\lfloor n/2 \rfloor}$ for all $n \ge 2$.
3. **Real Qubit Graph-State Phase Transition at $n = 4$ (Theorem 4.1):**
   - $\chi(\Gamma_{\mathrm{RM}}(2,n)) = \chi_q = 2^n$ for $n \in \{1, 2, 3\}$ via codimension-$2$ minority-flat colorings.
   - At $n = 4$ ($1024$ vertices, only $1/32$ of $\Omega(16)/\{\pm 1\}$): exact $5$-level spectrum $435^{(1)}, 51^{(35)}, 3^{(840)}, -29^{(120)}, -45^{(28)}$, analytic zero-bent extension theorem, exact $\alpha = 36$, explicit $5$-dimensional linear coset $32$-coloring, $16 = \chi_q < 29 \le \chi \le 32$ (giving $\chi(\Omega(16)) \ge 29$), and $\chi/\chi_q \ge (16/9)^{\lfloor n/4 \rfloor}$ for all $n \ge 4$.
4. **Complex Flat Stabilizer Phase Transition at $n = 3$ (Theorem 5.1):**
   - Adjoining single-qubit $S$-gates ($\Gamma_{\mathrm{Stab}}^{\mathrm{flat}}(n,2)$ on $\mathbb{F}_2^{\binom{n}{2}} \times \mathbb{Z}_4^n$) keeps $\chi = \chi_q = 2^n$ for $n \le 2$ but breaks one qubit earlier at $n = 3$ ($512$ vertices in $\{\pm 1, \pm i\}^8$): exact $9$-level spectrum with Hoffman tightness $1+161/23 = 8$, exact $\alpha = 36$, $8 = \chi_q < 15 \le \chi \le 27$, and strictly steeper chasm $\chi/\chi_q \ge (16/9)^{\lfloor n/3 \rfloor}$ for all $n \ge 3$.
5. **Pure Sign-Free Graph-State Contrast (Theorem 6.1):**
   - Stripping $Z$-Paulis ($b = 0$) leaves $n = 4$ bipartite ($\chi = 2$ by odd edge-count parity across all $10$ balanced generators) before triangles emerge at $n = 5$.

## Verification

- **Lean 4.36.0 standalone (`lean/StabilizerChromaticChasm.lean`, `lean/AuditAxioms.lean`):** 20 declarations (`0 sorry`, `-DwarningAsError=true`, standard core axioms only), including a complete zero-Mathlib proof of `disjunctive_indep_card_le`.
- **AST-audited zero-float Python (`scripts/verify_stabilizer_chromatic.py`, `tests/test_stabilizer_chromatic.py`):** Exact integer, `Fraction`, $\mathbb{Z}[i]$, and $\mathbb{Z}[\omega_p]$ certification (`6/6 pytest`).

```bash
lean -DwarningAsError=true -o lean/StabilizerChromaticChasm.olean lean/StabilizerChromaticChasm.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
python scripts/verify_stabilizer_chromatic.py
pytest -v
```
