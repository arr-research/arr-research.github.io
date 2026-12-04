# Bidirectional Divergent (-infinity vs. +infinity) Representation Curvature Chasms on Finite Heisenberg Groups, Exact Divisor-Class and Pillai GCD-Sum Laws, Matrix-Pencil Stabilization of Complete Bakry-Emery Curvature, and Entanglement-Witness Chasms Across the Miller-Blichfeldt-Dickson SU(3) Subgroups

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-6SJDZXK0NV96MVZ6` (`v1`, 2026-12-04)  
**Canonical Source of Truth:** `paper.pdf` (SHA-256: `346ceb970ad90e7483db9bf5a7d6019cf37aa44a904ba181987bedd2f6c4fc78`)  
**Verification Repository:** https://github.com/lluiseriksson/heisenberg-su3-ricci-curvature-chasms (`v1.0.0`)

## Abstract

We resolve four structural problems at the interface of discrete Ricci curvature, non-commutative optimal transport, finite non-abelian representation theory, and quantum entanglement. First, on the finite Heisenberg groups H_3(Z/dZ) (d >= 2, order d^3) equipped with the full Weyl-Heisenberg generating set S_Weyl = {X^a, Z^b : 1 <= a, b <= d-1}, we prove that the 2(d-1) x 2(d-1) Bakry-Emery Schur complement splits orthogonally under X <-> Z into S_+^(d) = ((d+2)/2) I_{d-1} + L(G_comm(d)) >= ((d+2)/2) I_{d-1} and S_-^(d) = ((d+2)/2) I_{d-1} - 2 J_{d-1} + Q(G_comm(d)), where L and Q are the exact graph Laplacian and signless Laplacian of the divisibility-commutation graph G_comm(d) (a ~ b iff d | ab). For every prime p >= 2 this yields the exact closed form kappa_BE(Cay(H_3(F_p), S_Weyl)) = -3(p-2)/2 -> -infinity alongside the exact full Laplacian spectrum {0^(1), (p-sqrt(p))^(p(p-1)), p^(2(p-1)), (p+sqrt(p))^(p(p-1)), (2p)^((p-1)(p^2-p-1))} (spectral gap lambda_1 = p - sqrt(p) -> +infinity). Simultaneously, on the d-dimensional irreducible Schrodinger representation pi_d on M_d(C), a self-contained two-state Ando joint-concavity Bochner proof under the genuine Carlen-Maas commutator derivation nabla_s X = [pi_d(s), X] gives kappa_theta^cb(L_{pi_d, S_Weyl}) >= (d+2)/2 = kappa_BE^cb(L_{pi_d, S_Weyl}) -> +infinity for every symmetric Kubo-Ando mean theta and alpha_CMLSI >= d + 2 -> +infinity, establishing the first infinite-family bidirectional divergent (-infinity vs +infinity) representation curvature chasm, accompanied by a simultaneous exact Lin-Lu-Yau Ollivier-Ricci primal-dual chasm -(d-2) -> -infinity versus +d -> +infinity for all d >= 2. Second, for composite d we prove exact closed-form divisor-class radical laws for all prime squares d = p^2 and all distinct semiprimes d = pq (including the exact rational root -35/2 at d = 15), together with the universal Pillai gcd-sum bound kappa_BE <= -3(d-2)/2 + 2(P(d) - 2d + 1)/(d-1) <= -3(d-2)/2 + 8 sqrt(d) -> -infinity for all d >= 3, and the minimal 2-generator stability law kappa_BE(Cay(H_3(Z/dZ), S_2)) = 0, -3/2, -2, -2, ... (stabilizing identically at -2 for all d >= 4 and H_3(Z)) versus kappa_theta^cb(L_{pi_d, S_2}) >= 0. Third, for every symmetric QMS L on M_d(C) we prove exact finite-dimensional stabilization kappa_BE^cb(L) = kappa_BE(L x id_{M_d}) = kappa_BE^{cb,sa}(L) = kappa_BE^{sa}(L x id_{M_{2d}}) = sup{kappa : M_{Gamma_2} - kappa M_{Gamma_1} >= 0} on a single d(d^2-1) x d(d^2-1) Hermitian block pencil, while kappa_BE(L) >= kappa iff M_{Gamma_2} - kappa M_{Gamma_1} is block-positive on C^{d^2-1} x C^d; hence M_{Gamma_2} - kappa M_{Gamma_1} is a genuine quantum entanglement witness iff kappa_BE^cb(L) < kappa <= kappa_BE(L). Fourth, applying this 24x24 pencil via exact zero-float number-field LDL^H arithmetic across Q, Q(sqrt(5)), Q(i sqrt(3)), Q(sqrt(5), i sqrt(3)), and Q(zeta_7) certifies strict complete sign-flip chasms across all seven iconic Miller-Blichfeldt-Dickson SU(3) finite subgroups (Delta(27), Delta(54), octahedral S_4 with exact root (9 - sqrt(65))/4, icosahedral Sigma(60) ~= A_5, Klein Sigma(168) ~= PSL(2,7), Hessian Sigma(216*3), and Valentiner Sigma(360*3) ~= 3.A_6), and explicit scale-100 decomposable PPT witness decompositions M = P + Q^{T_B} certify both the octahedral S_4 ancilla drop (kappa_BE >= 9/10 > (9 - sqrt(65))/4 = kappa_BE^cb) and the first zero-float entanglement-induced curvature sign-flip on Sigma(36*3) (kappa_BE >= +1/10 > 0 > kappa_BE^cb). Verified by 23 audited standalone Lean 4.36.0 theorems (-DwarningAsError=true, 0 sorry, standard axioms only) and a 6-suite AST-audited zero-float SymPy verifier. Public MIT repository: https://github.com/lluiseriksson/heisenberg-su3-ricci-curvature-chasms (v1.0.0).

## Main Theorems

1. **Theorem 3.2 (Orthogonal Block-Laplacian Splitting & Bidirectional Divergent Chasm on $H_3(\mathbb{Z}/d\mathbb{Z})$):**
   Under $X \leftrightarrow Z$, the $2(d-1)\times 2(d-1)$ Bakry–Émery Schur complement splits into
   $S_+^{(d)} = \frac{d+2}{2} I_{d-1} + L(\mathcal{G}_{\mathrm{comm}}(d)) \succeq \frac{d+2}{2} I_{d-1}$
   and $S_-^{(d)} = \frac{d+2}{2} I_{d-1} - 2 J_{d-1} + Q(\mathcal{G}_{\mathrm{comm}}(d))$.
   For primes $p \ge 2$, $\kappa_{\mathrm{BE}}(\mathrm{Cay}(H_3(\mathbb{F}_p), S_{\mathrm{Weyl}})) = -\frac{3(p-2)}{2} \to -\infty$
   with exact full Laplacian spectrum $\{0^{(1)}, (p-\sqrt{p})^{(p(p-1))}, p^{(2(p-1))}, (p+\sqrt{p})^{(p(p-1))}, (2p)^{((p-1)(p^2-p-1))}\}$,
   while on the irreducible Schrödinger representation $\pi_d$ on $M_d(\mathbb{C})$, a two-state Ando joint-concavity Bochner proof
   under the Carlen–Maas commutator derivation $\nabla_s X = [\pi_d(s), X]$ yields
   $\kappa_\theta^{\mathrm{cb}}(\mathcal{L}_{\pi_d, S_{\mathrm{Weyl}}}) \ge \frac{d+2}{2} = \kappa_{\mathrm{BE}}^{\mathrm{cb}} \to +\infty$
   and $\alpha_{\mathrm{CMLSI}} \ge d+2 \to +\infty$, accompanied by the exact Lin–Lu–Yau primal-dual chasm $-(d-2) \to -\infty$ vs $+d \to +\infty$.

2. **Theorems 4.1 & 4.2 (Composite Divisor-Class Laws, Pillai GCD-Sum Divergence, and Minimal $S_2$ Stability):**
   Exact closed-form radical laws for prime squares $d=p^2$ and distinct semiprimes $d=pq$ (including the exact rational root $-35/2$ at $d=15$),
   the universal Pillai gcd-sum bound $\kappa_{\mathrm{BE}} \le -\frac{3(d-2)}{2} + \frac{2(P(d)-2d+1)}{d-1} \le -\frac{3(d-2)}{2} + 8\sqrt{d} \to -\infty$,
   and minimal 2-generator stability $\kappa_{\mathrm{BE}}(\mathrm{Cay}(H_3(\mathbb{Z}/d\mathbb{Z}), S_2)) = 0, -3/2, -2, -2, \dots$ vs $\kappa_\theta^{\mathrm{cb}} \ge 0$.

3. **Theorem 5.1 (Exact $M_d$-Stabilization Matrix Pencil & Entanglement-Witness Dichotomy):**
   For every symmetric QMS $\mathcal{L}$ on $M_d(\mathbb{C})$,
   $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}) = \kappa_{\mathrm{BE}}(\mathcal{L}\otimes\mathrm{id}_{M_d}) = \kappa_{\mathrm{BE}}^{\mathrm{cb,sa}}(\mathcal{L}) = \kappa_{\mathrm{BE}}^{\mathrm{sa}}(\mathcal{L}\otimes\mathrm{id}_{M_{2d}}) = \sup\{\kappa : \mathbf{M}_{\Gamma_2} - \kappa\mathbf{M}_{\Gamma_1} \succeq 0\}$,
   and $\mathbf{M}_{\Gamma_2} - \kappa\mathbf{M}_{\Gamma_1}$ is a genuine quantum entanglement witness if and only if
   $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}) < \kappa \le \kappa_{\mathrm{BE}}(\mathcal{L})$.

4. **Theorem 6.1 (Miller–Blichfeldt–Dickson $\mathrm{SU}(3)$ Curvature Atlas & PPT Entanglement Witnesses):**
   Exact zero-float number-field $24\times 24$ $\mathrm{LDL}^\dagger$ certification of complete sign-flip chasms across all seven iconic MBD $\mathrm{SU}(3)$ subgroups
   ($\Delta(27)$, $\Delta(54)$ with exact equality witness $5/2$, Octahedral $S_4$ with exact root $(9-\sqrt{65})/4$, Icosahedral $\Sigma(60)$, Klein $\Sigma(168)$, Hessian $\Sigma(216\times 3)$, Valentiner $\Sigma(360\times 3)$),
   plus explicit scale-100 decomposable PPT witness decompositions $\mathbf{M} = P + Q^{T_B}$ certifying the $S_4$ ancilla drop and the $\Sigma(36\times 3)$ entanglement-induced curvature sign-flip ($\kappa_{\mathrm{BE}} \ge +1/10 > 0 > \kappa_{\mathrm{BE}}^{\mathrm{cb}}$).

## Machine-Checked Verification

- **Lean 4.36.0 (`lean/HeisenbergSU3Chasms.lean`, `lean/AuditAxioms.lean`):** 23 standalone zero-Mathlib theorems, `-DwarningAsError=true`, `0 sorry`, standard core axioms `[propext, Classical.choice, Quot.sound]` only.
- **Zero-Float SymPy (`python/verify_zero_float.py`, `python/ppt_witnesses.json`):** AST-audited zero-float verification across 6 suites (100% pass).
