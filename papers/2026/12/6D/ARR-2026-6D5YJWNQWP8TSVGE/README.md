# Curved Gauge-Covariant Trickling-Down on Simplicial Complexes

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
**Licenses:** Manuscript `CC-BY-4.0`; Lean 4 formalization and Python verification suite `MIT`.

## Main Results

We generalize Garland's local-to-global method and Oppenheim's trickling-down theorem from flat random walks to pure weighted simplicial complexes equipped with arbitrary curved unitary gauge connections $\mathcal{F} = \{U_{uv} \in \mathrm{U}(d)\}$ (covering $\mathbb{Z}_2$ signed complexes, $\mathrm{U}(1)$ magnetic complexes, and non-abelian $\mathrm{SU}(d)/\mathrm{U}(d)$ bundles):

1. **Exact Gauge-Covariant Garland Duality & Breaking Oppenheim's $1/2$ Barrier (Theorem 2.1):** Proves $\langle f, (I - P^{\mathcal{F}})f\rangle_\pi = \sum_v \pi(v)\langle f_v, (I_v - P_v^{\mathrm{hol}})f_v\rangle_{\pi_v}$ via triangle Wilson loops $W_{vuz} = U_{vu}U_{uz}U_{zv}$, derives universal two-sided non-uniform ($\sigma \ge 0$) curved trickling-down inequalities, and proves that on holonomy-balanced links ($\sigma = 0$),
   $$\lambda_{\max}(P^{\mathcal{F}}) \le T_\kappa(\mu) := \frac{2\mu}{1 + \sqrt{(1 - 2\mu)^2 + 4\mu\kappa}} < 1 \quad (\forall\,\kappa > 0,\;\mu \in (0, 1]),$$
   recovering Oppenheim's $\frac{\mu}{1-\mu}$ at $\kappa = 0$, breaking the $\mu = 1/2$ barrier for every $\kappa > 0$, and yielding $\lambda_{\max}(P^\sigma) \le \frac{\nu}{1+\nu}$ and frustration index $\iota(X,\sigma) \ge \frac{1}{2(1+\nu)}$ under pure $\mathbb{Z}_2$ frustration ($\kappa = 2$).
2. **Triangle-Harmonic Rigidity & Universal ETF / SIC-POVM Extremality (Theorem 3.1):** Proves that every real Seidel regular two-graph ($\mathbb{Z}_2$), every complex ETF and Zauner SIC-POVM ($\mathrm{U}(1)$), and every quaternionic ETF (non-abelian $\mathrm{SU}(2)$) of parameters $(n, r)$ ($1 < r < n$) has $\sigma = 0$ and saturates the upper curved bound with exact equality — and simultaneously saturates both upper and lower curved bounds whenever $2 \le r \le n - 2$ — entering $\mu \ge 1/2$ iff $r \le 4 - 4/n$, certified zero-float across all vertex links of seven benchmarks ($K_4$ $\mathbb{Z}_2$, $K_6$ icosahedron, $K_{10}$ Petersen, $K_{16}$ Clebsch, $K_4$ qubit SIC-POVM, $K_9$ Hesse qutrit SIC-POVM at $\mu = 4/7 > 1/2$, and non-abelian $K_6 \subset \mathbb{H}^2$ $\mathrm{SU}(2)$ ETF at $\mu = \sqrt{10}/4 > 1/2$).
3. **Fixed-Point Phase Transition & Arbitrary-Dimension Contraction (Theorem 4.1):** Proves $\mu^* = 1 - \kappa$ is the unique positive attracting fixed point for $\kappa \in (0, 1)$ (eliminating dimensional blow-up across arbitrary dimension $D \ge 2$ under gauge-invariant link bounds) while $\kappa \ge 1$ contracts globally to $0$, with $T_2^{(k)}(\nu) = \frac{\nu}{1+k\nu}$ saturated identically for every $D \ge 2$ by the all-minus $D$-simplex $K_{D+1}$ ($\lambda_{\max} = 1/D$).
4. **Continuous Non-Uniform ($\sigma > 0$) Saturation Phase Transition (Theorem 5.1):** On magnetic $K_{a,a,a}$ ($a \ge 2$) with triangle flux $\theta \in [0, \pi]$, the general non-uniform curved inequality undergoes a sharp transition at $\theta_c = \pi/2$ ($\sigma = 1$) into exact continuous saturation $\Lambda(\theta) = \cos(\theta/3)$ across the entire arc $\theta \in [\pi/2, \pi]$.

## Verification

### Layer 1: Standalone Lean 4.36.0 (Zero Mathlib, Zero `sorry`, `-DwarningAsError=true`)
```bash
lean -DwarningAsError=true -o lean/CurvedGaugeTricklingDown.olean lean/CurvedGaugeTricklingDown.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
```
Audits **20 universal theorems** over `Int`/`Nat` (certifying the reduced polynomial, radical-root, ETF discriminant collapse, $r \le 4 - 4/n$ criterion, dynamical-iteration, and magnetic-tripartite largest-root factorization identities) using core Lean axioms only (`propext`, `Classical.choice`, `Quot.sound`).

### Layer 2: AST-Audited Zero-Float Python / SymPy Suite
```bash
pytest -v
python scripts/verify_curved_trickling_down.py
```
Runs 5/5 exact symbolic tests across all vertex links of all 7 ETF/SIC-POVM benchmarks (including exact $K_4$ $\nu = -1/2$ and $\iota = 1/3$, all 6 links of non-abelian $K_6 \subset \mathbb{H}^2$, all-minus $D$-simplices $D = 2,3,4,5$, and $K_{1,1,1}, K_{2,2,2}, K_{3,3,3}$) with an AST zero-float self-audit (`ZERO_FLOAT_AST_CLEAN`).
