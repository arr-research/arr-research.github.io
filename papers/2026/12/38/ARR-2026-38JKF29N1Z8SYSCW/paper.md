# Finite-Dimensional Quantum Sub-Riemannian Curvature Collapse to -infinity, the Sharp Dimensional Phase Transition (d = 2, 3, 4, >= 5) of Non-Commutative Entropic Ricci Curvature, and Non-Commutative Berger-Sphere Sum-of-Squares Recovery

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-38JKF29N1Z8SYSCW` · **Version:** `v1` · **Date:** `2026-12-04`

## Abstract

Every finite reversible Markov chain on a finite graph has a strictly finite discrete Bakry-Emery curvature kappa_BE > -infinity, whereas infinite-dimensional sub-Riemannian diffusions such as the Heisenberg sub-Laplacian fail every CD(K, infinity) lower bound (kappa = -infinity, Juillet 2009). We prove that in non-commutative quantum geometry, sub-Riemannian curvature collapse to -infinity already occurs in finite-dimensional matrix algebras M_d(C) for ergodic, tracial, GNS-symmetric Lindblad semigroups, and we determine the exact four-regime dimensional phase transition across d = 2, 3, 4, and d >= 5. (1) Qubit rigidity (d = 2): Every ergodic diffusive or symmetric unitary QMS on M_2(C) reduces identically (including Carlen-Maas action and Bochner forms) to a canonical Pauli dephasing channel L_gamma (gamma_1 >= gamma_2 >= gamma_3 >= 0, gamma_2 > 0) satisfying kappa_theta^cb(L) >= min_{gamma_a > 0} (gamma_1 gamma_2 + gamma_1 gamma_3 + gamma_2 gamma_3) / (gamma_1 + gamma_2 + gamma_3 - gamma_a) > 0 for every symmetric Kubo-Ando operator mean theta (with exact equality kappa_CM^cb = kappa_BE = lambda_1 = +1 and Gamma_2(X,X) - Gamma(X,X) = 2|z_3|^2 I_2 for the spin-1/2 sub-Laplacian). (2) Qutrit sign-flip and universal global finiteness (d = 3): Every ergodic diffusive generator on M_3(C) satisfies kappa_BE^sa(L) > -infinity globally via traceless skew-Hermitian rigidity and compactness of S(C^3), yet strict negative complete entropic Ricci curvature already appears at d = 3 for both the three-matrix integer octahedral unitary QMS L_{S_4} (lambda_1 = (5 - sqrt(17))/2 > 0, kappa_theta^cb <= kappa_theta(L_{S_4} x id_{M_2}) <= kappa_BE^sa <= -1/14 < 0) and the diffusive spin-1 sub-Laplacian L_sub^(3) (lambda_1 = 1, kappa_BE^sa <= -64/185 < 0, kappa_BE <= -1). (3) Master Depth-3 Quantum Krylov Collapse and minimal dimension d = 4: Whenever B = B^* annihilates the 2-step Krylov space V_2(psi), we prove <psi|Gamma(B,B)|psi> = <psi|Gamma_2(B,B)|psi> = <psi|Gamma(A,B)|psi> = 0 and <psi|Gamma_2(A,B)|psi> = (1/2) sum_{j,k} <[H_k,A]psi, B[H_k,H_j^2]psi>; whenever its real part is nonzero, testing A + t B drives kappa_theta^cb(L) = kappa_theta(L x id_{M_2}) = kappa_BE^sa(L) = -infinity for every boundary-linear Kubo-Ando mean theta in C_lin. We exhibit an explicit 4x4 pure-integer ergodic generator (H_1, H_2) on M_4(C) (lambda_1 = (3 - sqrt(5))/2 > 0) with <e_0|Gamma(A+tB)|e_0> = 2 and <e_0|Gamma_2(A+tB)|e_0> = 11 + t -> -infinity. (4) Universal spin-j sub-Laplacian collapse (d = 2j + 1 >= 5): Every canonical 2-generator spin-j sub-Laplacian L_sub^(d)(X) = -[J_z,[J_z,X]] - [J_x,[J_x,X]] (lambda_1 = 1, j >= 2) collapses to kappa_theta^cb = kappa_theta(L x id_{M_2}) = -infinity at |j-2> with Gamma = j/2 + 4 and squared slope 36 j (2j-1)(j-1)^2(2j-3)^2 > 0. (5) Non-commutative su(2) Berger-sphere SOS recovery: Restoring -eps [J_y,[J_y,.]] (eps > 0) recovers kappa_theta^cb(L_w^(d)) >= min_cyc (w_a^2 w_b^2 - w_c^2(w_a-w_b)^2)/(2 w_a w_b w_c) uniformly across all d >= 2 and every symmetric Kubo-Ando mean theta (giving min(1 - 1/(2 eps), 1/(2 eps)) for (1,1,eps) and +1/2 for the isotropic Casimir). (6) Pointwise finiteness of symmetric unitary QMS: Every finite symmetric unitary QMS on M_d(C) has identically vanishing depth-3 leak and strictly finite kappa_BE(L_S; psi) > -infinity at every pure state |psi>. Verified by 21 audited standalone Lean 4.36.0 theorems (-DwarningAsError=true, 0 sorry, standard axioms only), an AST-audited zero-float SymPy suite, and an 80-digit mpmath Daleckii-Krein direct Carlen-Maas Hessian audit. Public MIT repository: https://github.com/lluiseriksson/quantum-subriemannian-ricci-collapse (v1.0.2).

## Full Text Extract

Finite-Dimensional Quantum Sub-Riemannian
Curvature Collapse to −∞, the Sharp Dimensional
Phase Transition (d = 2, 3, 4, ≥5) of Non-Commutative
Entropic Ricci Curvature, and Non-Commutative
Berger-Sphere Sum-of-Squares Recovery
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
Every ﬁnite reversible Markov chain on a ﬁnite graph has a strictly ﬁnite discrete Bakry–
Émery curvature κBE > −∞, whereas inﬁnite-dimensional sub-Riemannian diﬀusions such
as the Heisenberg sub-Laplacian fail every CD(K, ∞) lower bound (κ = −∞, Juillet 2009).
We show that in non-commutative quantum geometry, sub-Riemannian curvature collapse to
−∞already occurs in ﬁnite-dimensional matrix algebras Md(C) for ergodic, tracial, GNS-
symmetric Lindblad semigroups, and we determine the exact dimensional phase transition
across d = 2, d = 3, d = 4, and d ≥5:
1. Qubit rigidity (d = 2): Every ergodic tracial GNS-symmetric diﬀusive Lindblad generator
L(X) = −P
k[Hk, [Hk, X]] or symmetric unitary generator LS(X) = P
s ws(U ∗
s XUs −X)
on M2(C) is unitarily equivalent to a canonical Pauli dephasing channel Lγ (γ1 ≥γ2 ≥
γ3 ≥0, γ2 > 0) with identical Carlen–Maas action and Bochner forms, and by a direct
discrete Ando-concavity SOS bound satisﬁes κcb
θ (L) ≥minγa>0
γ1γ2+γ1γ3+γ2γ3
γ1+γ2+γ3−γa
> 0 for
every symmetric Kubo–Ando mean θ (with exact equality κcb
CM = κBE = λ1 = +1 and
Γ2(X, X) −Γ(X, X) = 2|z3|2I2 ⪰0 for every X = z0I2 + P3
a=1 zaσa ∈M2(C) under the
spin-1/2 sub-Laplacian).
2. Qutrit sign-ﬂip and universal global ﬁniteness (d = 3): Every ergodic diﬀusive Lindblad
generator on M3(C) satisﬁes κsa
BE(L) > −∞globally (via traceless skew-Hermitian rigidity
and compactness of S(C3)). Yet strict negative complete entropic Ricci curvature already
appears at d = 3: both for the three-matrix integer octahedral unitary semigroup LS4
(λ1 = 5−
√
17
2
> 0, κcb
θ
≤κθ(LS4 ⊗idM2) ≤κsa
BE ≤−1
14 < 0) and for the diﬀusive spin-1
sub-Laplacian L(3)
sub (λ1 = 1, κsa
BE ≤−64
185 < 0, κBE ≤−1).
3. Depth-3 Quantum Krylov Collapse and minimal dimension d = 4: For any diﬀusive
generator L(X) = −Pr
k=1[Hk, [Hk, X]] on Md(C), any unit vector |ψ⟩, and any B =
B∗annihilating the 2-step Krylov space V2(ψ) = span{|ψ⟩, Hk|ψ⟩, HjHk|ψ⟩}, we prove
⟨ψ|Γ(B, B)|ψ⟩= ⟨ψ|Γ2(B, B)|ψ⟩= ⟨ψ|Γ(A, B)|ψ⟩= 0 and the exact master depth-3
identity
⟨ψ|Γ2(A, B)|ψ⟩= 1
2
r
X
j,k=1

[Hk, A]ψ, B [Hk, H2
j ]ψ

.
Whenever its real part is nonzero, testing Xt = A+tB drives κsa
BE(L) = −∞, whence One-
Qubit Ancilla Collapse yields κcb
θ (L) = κθ(L ⊗idM2) = −∞for every boundary-linear
Kubo–Ando mean θ ∈Clin (including Carlen–Maas θlog, Wigner–Yanase–Dyson means,
power means Lp for p ∈(0, 1], and the identric mean). We exhibit an explicit 4 × 4 pure-
integer ergodic generator (H1, H2) on M4(C) (λ1 = 3−
√
5
2
> 0) with ⟨e0|Γ(A+tB)|e0⟩= 2
and ⟨e0|Γ2(A + tB)|e0⟩= 11 + t →−∞.
1
AIRR.SCIENCE  ·  ARR-2026-38JKF29N1Z8SYSCW v1  [Mathematical Physics]  4 Dec 2026


4. Universal spin-j sub-Laplacian collapse (d ≥5): For every d = 2j + 1 ≥5 (all integer
and half-integer spins j ≥2), the canonical ergodic 2-generator spin-j sub-Laplacian
L(d)
sub(X) = −[Jz, [Jz, X]] −[Jx, [Jx, X]] (λ1 = 1) collapses at |ψ⟩= |j −2⟩with ⟨j −
2|Γ(A + tB)|j −2⟩= j
2 + 4 and ⟨j −2|Γ2(A + tB)|j −2⟩= C(j) + 8a0a1a2
2a2
3t →−∞,
proving κcb
θ (L(d)
sub) = κθ(L(d)
sub ⊗idM2) = −∞for all d ≥5.
5. Non-commutative su(2) Berger-sphere sum-of-squares recovery: Restoring the bracket-
generated third axis −ε[Jy, [Jy, ·]] (ε > 0) recovers ﬁnite complete curvature uniformly
across all d ≥2 and every symmetric Kubo–Ando operator mean θ via an exact non-
commutative operator sum-of-squares identity paired with a self-contained ﬁnite-dimensional
unitary-invariance and Ando-concavity Bochner argument, matching Milnor’s left-invariant
Ricci tensor on SU(2): κcb
θ (L(d)
w ) ≥mincyc
w2
aw2
b−w2
c(wa−wb)2
2wawbwc
(yielding min(1 −1
2ε, 1
2ε) for
(1, 1, ε) and + 1
2 > 0 uniformly for the full Casimir ε = 1).
6. Pointwise ﬁniteness of unitary QMS: By contrast, every ﬁnite symmetric unitary (auto-
morphism) generator LS on Md(C) has identically vanishing depth-3 leak and strictly
ﬁnite pointwise Bakry–Émery curvature κBE(LS; ψ) > −∞at every pure state |ψ⟩.
Core algebraic identities, matrix witnesses, trivial-commutant ergodicity certiﬁcates, 5-level
symbolic spin-j identities, and the abstract non-commutative ∗-algebra completion-of-the-
square identity (21 audited theorems in total) are mechanically veriﬁed in standalone Lean 4.36.0
(zero sorry, zero external dependencies, standard axioms only), cross-checked by an AST-
audited zero-ﬂoat SymPy suite and an 80-digit mpmath Daleckii–Krein direct evaluation of the
Carlen–Maas Hessian on M4 ⊗M2, M3 ⊗M2, and M5 ⊗M2.
Keywords: Quantum Markov semigroups, Carlen–Maas entropic Ricci curvature, Bakry–Émery
Γ2-calculus, sub-Riemannian curvature collapse, Krylov subspace obstruction, spin-j sub-Laplacian,
Berger sphere, sum of squares, Lean 4 formal veriﬁcation.
MSC 2020: 46L57, 81S22, 58J65, 53C17, 49Q22, 68V20.
1
Introduction
Non-commutative Ricci curvature lower bounds for quantum Markov semigroups (QMS)—formulated
either via Carlen–Maas entropic optimal transport [3, 4], Wirth–Zhang complete gradient esti-
mates [13], or operator-valued Bakry–Émery Γ2-calculus [10, 11, 2]—govern complete modiﬁed
logarithmic Sobolev inequalities (CMLSI), rapid decoherence, and quantum transport-entropy
inequalities. A foundational structural question is whether ﬁnite-dimensionality enforces a ﬁnite
curvature ﬂoor, as it does classically: on any ﬁnite reversible weighted graph G = (V, E, w),
the Bakry–Émery curvature κBE(G) is unconditionally ﬁnite (κBE(G) > −∞), because whenever
Γ(g, g)(x) = 0 and Γ2(g, g)(x) = 0, the function g is constant on the entire 2-ball B2(x), anni-
hilating every cross-term Γ2(f, g)(x) = 0. By contrast, in inﬁnite-dimensional sub-Riemannian
geometry, Juillet [9] proved that the Heisenberg group fails every Lott–Sturm–Villani CD(K, ∞)
bound (κ = −∞), a phenomenon driven by the non-commuting horizontal distribution failing
full ellipticity.
In this paper we demonstrate that ﬁnite-dimensional non-commutative matrix algebras Md(C)
already exhibit genuine sub-Riemannian curvature collapse to −∞, and we map out the exact four-
regime dimensional phase diagram (d = 2, d = 3, d = 4, and d ≥5; summarized in Table 1 and
Figure 1).
The underlying mechanism is remarkably simple and purely non-commutative. For a classical
graph or a unitary automorphism generator LS(X) = P
s ws(U∗
s XUs −X), the Γ2-form is sym-
metric in Krylov depth: whenever B lies in ker Γ(·, ·)||ψ⟩∩ker Γ2(·, ·)||ψ⟩, both L(Γ(A, B)) and
Γ(A, LB) vanish at |ψ⟩(Theorem 7.1). For a diﬀusive double-commutator Lindblad generator
L(X) = −Pr
k=1[Hk, [Hk, X]], however, expanding −[Hj, [Hj, P ∗
APB]] produces the asymmetric
right-acting term −P ∗
APBH2
j , which pairs depth-1 derivatives [Hk, A]|ψ⟩directly with depth-3
Krylov vectors B[Hk, H2
j ]|ψ⟩—completely bypassing ⟨ψ|Γ2(B, B)|ψ⟩, which penalizes only depth-
2 states V2(ψ) (Theorem 4.3). Combining this algebraic obstruction with the universal One-Qubit
2


Table 1: Exact four-regime dimensional phase diagram of complete entropic Ricci curvature κcb
CM
and Bakry–Émery curvature κsa
BE for ergodic tracial GNS-symmetric Lindblad semigroups on
Md(C).
Dim. d
System
Symmetric Unitary QMS LS
Diﬀusive Lindblad L = −P
k[Hk, [Hk, ·]]
d = 2
Qubit M2(C)
Always > 0 (κcb
CM > 0;
Thm. 3.1)
Always > 0 (κcb
CM > 0; Thm. 3.1)
d = 3
Qutrit M3(C)
Can be < 0 (LS4 ≤−1
14);
pointwise > −∞
Can be < 0 (L(3)
sub ≤−64
185); globally
κsa
BE > −∞(Thm. 3.2)
d = 4
2-Qubit M4(C)
Pointwise > −∞at every |ψ⟩
(Thm. 7.1)
Collapses to −∞! (4 × 4 integer
(H1, H2); Thm. 4.3)
d ≥5
Qudit Md(C)
Pointwise > −∞at every |ψ⟩
(Thm. 7.1)
Canonical spin-j L(d)
sub collapses to
−∞! (Thm. 5.1)
0
0.2
0.4
0.6
0.8
1
1.2
1.4
1.6
1.8
2
2.2
−4
−2
0
Full Casimir ε = 1: + 1
2 (∀d ≥2)
ε = 1
2 (sign ﬂip)
d = 2 (ε = 0): +1
d = 3 (ε = 0): ﬁnite ≤−64
185
ε = 0, d ≥5 (and d = 4 integer (H1, H2)):
κcb
θ = κθ(L ⊗idM2) = κsa
BE = −∞!
Third-axis weight ε in L(d)
ε
= −[Jz, [Jz, ·]] −[Jx, [Jx, ·]] −ε[Jy, [Jy, ·]]
Lower curvature bound κMilnor(ε)
Berger lower bound κcb
CM(L(d)
ε ) ≥min(1 −
1
2ε, 1
2ε) (∀d ≥2)
Figure 1: Berger-sphere curvature recovery (Theorem 6.1) versus ﬁnite-dimensional quantum
sub-Riemannian collapse at ε = 0 (Theorems 3.1–5.1). For every ε > 0 and every d ≥2, the
non-commutative su(2) sum-of-squares identity guarantees κcb
CM(L(d)
ε ) ≥min(1 −1
2ε, 1
2ε) > −∞,
peaking at +1
2 for the isotropic Casimir (ε = 1). At ε = 0, d = 2 remains +1, d = 3 turns
negative yet globally ﬁnite, and every d ≥5 collapses to −∞.
3


Ancilla Collapse inequality κcb
θ (L) ≤κθ(L ⊗idM2) ≤κsa
BE(L) established in [5] immediately col-
lapses complete Carlen–Maas entropic Ricci curvature (and every boundary-linear θ-entropic Ricci
curvature) to −∞in ﬁnite dimension d = 4 and across the entire canonical spin-j sub-Laplacian
tower d = 2j + 1 ≥5.
Relation to prior work.
In [5], it was proved that tensoring any ﬁnite-dimensional tracial
GNS-symmetric QMS with a single qubit ancilla M2(C) collapses its θ-entropic Ricci curvature
below κsa
BE(L), resolving exact complete curvatures of complete graphs and depolarizing channels;
in [6], the author proved the coplanar-axis dichotomy on M2(C) and ADE subgroup curvature
chasms; and in [7, 8], negative entropic Ricci curvature was obtained on magnetic hypercube
vector-bundle lifts ℓ∞(V ) ⊗Mr+1(C) down to ﬁnite ﬂoors 2 −d. None of those works exhibited
either (i) negative complete entropic curvature on a single-system ergodic unitary or diﬀusive
QMS on M3(C), (ii) exact collapse κcb
CM = −∞on a ﬁnite-dimensional ergodic QMS, or (iii) the
sharp dimensional thresholds d = 2 →3 →4 →5 and non-commutative Berger-sphere SOS
recovery proved here.
2
Preliminaries:
Operator Γ2-Calculus and One-Qubit Ancilla
Collapse
Let M = Md(C) equipped with the normalized trace τ(X) = 1
d Tr(X), Hilbert–Schmidt inner
product ⟨X, Y ⟩τ = τ(X∗Y ), and positive deﬁnite density matrices D+(M) = {ρ ∈M : ρ >
0, τ(ρ) = 1}. We consider two canonical families of tracial GNS-symmetric (unital, self-adjoint
in L2(M, τ)) Lindblad generators L : M →M:
1. Diﬀusive (double-commutator) generators: Given Hermitian jump operators H1, . . . , Hr ∈
Md(C)sa,
L(X) = −
r
X
k=1
[Hk, [Hk, X]],
(1)
with ∗-derivations ∂kX := i[Hk, X] satisfying ∂k(X∗) = (∂kX)∗and L(X) = Pr
k=1 ∂2
k(X).
2. Symmetric unitary (automorphism) generators: Given a ﬁnite family of unitaries {Us}s∈S ⊂
U(d) closed under adjoints (Us−1 = U∗
s ) with positive symmetric weights ws = ws−1 > 0,
LS(X) =
X
s∈S
ws
 U∗
s XUs −X
 = −1
2
X
s∈S
ws [U∗
s , [Us, X]],
(2)
whose canonical Carlen–Maas commutator derivations ∂sX := [Us, X] (weighted by 1
2ws)
satisfy the untwisted Leibniz rule ∂s(XY ) = (∂sX)Y + X(∂sY ) and reproduce the exact
relative-entropy gradient ﬂow [3, 4].
For Bakry–Émery computations we also write the
unitarily equivalent twisted diﬀerences ˜∂sX := U∗
s XUs −X = −U∗
s ∂sX, which satisfy
˜∂s(X)∗˜∂s(Y ) = (∂sX)∗(∂sY ) identically.
A generator L is ergodic (primitive) if ker L = CId; equivalently, for (1), the commutant {H1, . . . , Hr}′ =
CId, and for (2), {Us : s ∈S}′ = CId. Its spectral gap is λ1(L) := min{λ > 0 : λ ∈Spec(−L)}.
Deﬁnition 2.1 (Non-Commutative Carré du Champ and Bakry–Émery Curvature). For any
tracial GNS-symmetric Lindblad generator L on Md(C), deﬁne the sesquilinear forms (linear in
the second argument)
Γ(X, Y ) := 1
2
 L(X∗Y ) −L(X∗)Y −X∗L(Y )
,
(3)
Γ2(X, Y ) := 1
2L(Γ(X, Y )) −1
2
 Γ(X, LY ) + Γ(LX, Y )
.
(4)
4


For (1), an immediate expansion yields Γ(X, Y ) = Pr
k=1[Hk, X]∗[Hk, Y ]; for (2), Γ(X, Y ) =
1
2
P
s∈S ws(U∗
s XUs −X)∗(U∗
s Y Us −Y ).
The self-adjoint Bakry–Émery curvature κsa
BE(L) ∈
[−∞, ∞) is the supremum of all κ ∈R such that
Γ2(X, X) ⪰κ Γ(X, X)
∀X ∈Md(C)sa
(5)
in the Loewner positive semideﬁnite order on Md(C) (equivalently, ⟨ψ|Γ2(X, X)|ψ⟩≥κ⟨ψ|Γ(X, X)|ψ⟩
for all unit |ψ⟩∈Cd and all X ∈Md(C)sa). Dropping the self-adjointness restriction (X ∈Md(C)
arbitrary) deﬁnes κBE(L) ≤κsa
BE(L), and κcb
BE(L) := infm≥1 κBE(L ⊗idMm). We also denote the
pointwise curvature at a ﬁxed pure state |ψ⟩∈S(Cd) by κBE(L; ψ) := inf{⟨ψ|Γ2(X, X)|ψ⟩/⟨ψ|Γ(X, X)|ψ⟩:
X ∈Md(C), ⟨ψ|Γ(X, X)|ψ⟩> 0}.
Deﬁnition 2.2 (Carlen–Maas θ-Entropic Ricci Curvature and Clin). Let θ(a, b) = b f(a/b) be a
symmetric Kubo–Ando operator mean in the boundary-linear class Clin, meaning limx→+∞f(ax)/f(x) =
a for all a > 0 (this includes the logarithmic mean θlog(a, b) =
a−b
ln a−ln b of Carlen–Maas, all Wigner–
Yanase–Dyson means α ∈(0, 1), all Kubo–Ando power means Lp with p ∈(0, 1], and the identric
mean [5]). For ρ ∈D+(M) with spectral decomposition ρ = P
i λi|ui⟩⟨ui|, let Λθ(ρ) act in the
eigenbasis of ρ by Schur multiplication (Λθ(ρ)Y )ij = θ(λi, λj)Yij. For Ψ ∈Msa, the θ-action and
Bochner forms are
AL,θ(ρ, Ψ) := ⟨∂Ψ, Λθ(ρ)∂Ψ⟩,
(6)
BL,θ(ρ, Ψ) := Re⟨∂(−LΨ), Λθ(ρ)∂Ψ⟩+ 1
2⟨∂Ψ, (DΛθ(ρ)[Lρ])∂Ψ⟩,
(7)
where ⟨∂X, ∂Y ⟩= τ(Γ(X, Y )) (explicitly, P
k τ([Hk, X]∗Λθ(ρ)[Hk, Y ]) for (1) and 1
2
P
s∈S wsτ([Us, X]∗Λθ(ρ)[Us, Y
for (2)).
The θ-entropic Ricci curvature κθ(L) ∈[−∞, ∞) is the supremum of all κ ∈R
with BL,θ(ρ, Ψ) ≥κ AL,θ(ρ, Ψ) for all ρ ∈D+(M) and Ψ ∈Msa; we write κCM := κθlog and
κcb
θ (L) := infm≥1 κθ(L ⊗idMm).
We record the universal ancilla collapse theorem from [5], which bridges operator-order Bakry–
Émery witnesses directly to complete Carlen–Maas curvature.
Proposition 2.3 (One-Qubit and Two-Qubit Ancilla Collapse [5]). For every ﬁnite-dimensional
tracial GNS-symmetric QMS L on Md(C) and every symmetric Kubo–Ando operator mean θ ∈
Clin,
κcb
θ (L) ≤κθ(L ⊗idM2) ≤κsa
BE(L),
κcb
θ (L) ≤κθ(L ⊗idM4) ≤κBE(L).
(8)
Mechanism summary. For any ﬁxed µ ∈D+(Md(C)) and X ∈Md(C)sa, testing L ⊗idM2 at
ρε ∝µ ⊗|0⟩⟨0| + εId ⊗|1⟩⟨1| and Ψ = X ⊗σx satisﬁes L(Id) = 0 on the |1⟩⟨1| block (eliminating
the singular ∂2θ(λa, ε) term), while θ ∈Clin forces θ(λa, ε)/θ(1, ε) →λa and ∂1θ(λa, ε)/θ(1, ε) →
1 as ε →0+.
Thus BL⊗idM2,θ(ρε, Ψ)/AL⊗idM2,θ(ρε, Ψ) →τ(µ Γ2(X, X))/τ(µ Γ(X, X)).
Tak-
ing µ = (1 −δ)|ψ⟩⟨ψ| + δ
dId and letting δ →0+ (after ε →0+) yields κθ(L ⊗idM2) ≤
⟨ψ|Γ2(X, X)|ψ⟩/⟨ψ|Γ(X, X)|ψ⟩. The M4 bound follows from the Hermitian dilation ˜X =
  0
X
X∗0

on Md ⊗M2.
3
Qubit Rigidity (d = 2) and Qutrit Sign-Flip with Global Finite-
ness (d = 3)
Theorem 3.1 (Qubit Universal Positivity, d = 2). Let L be any ergodic tracial GNS-symmetric
QMS on M2(C) that is either diﬀusive (1) or symmetric unitary (2). Writing G = Pr
k=1 vkvT
k ⪰0
where Hk = ckI2 + 1
2vk · σ (vk ∈R3) in the diﬀusive case, or G = P
s∈S 2ws sin2(θs/2) ˆnsˆnT
s ⪰0
where Us = eiϕs(cos θs
2 I2+i sin θs
2 ˆns·σ) in the unitary case, let γ1 ≥γ2 ≥γ3 ≥0 be the eigenvalues
of G (with γ2 > 0 by ergodicity). Then L is unitarily equivalent to the canonical Pauli dephasing
channel Lγ(X) = 1
2
P3
a=1 γa(σaXσa −X) with identical Carlen–Maas action and Bochner forms
5


AL,θ = ALγ,θ and BL,θ = BLγ,θ for every symmetric Kubo–Ando operator mean θ and every
ancilla size m ≥1. Moreover, for every symmetric Kubo–Ando mean θ,
κcb
θ (L) ≥min
γa>0
γ1γ2 + γ1γ3 + γ2γ3
γ1 + γ2 + γ3 −γa
=





γ2
(γ3 = 0),
γ3 +
γ1γ2
γ1 + γ2
(γ3 > 0)
> 0,
(9)
and for θ ∈Clin we have κsa
BE(L) ≥κBE(L) ≥κcb
θ (L) > 0, with exact equality κcb
θ (L) = κBE(L) =
κsa
BE(L) = λ1(L) = γ2 whenever γ3 = 0 (and κcb
θ (L) = 3
2γ1 when γ1 = γ2 = γ3). In particular, for
the spin-1/2 sub-Laplacian L(2)
sub(X) = −[ σx
2 , [ σx
2 , X]] −[ σy
2 , [ σy
2 , X]] and any X = z0I2 + z1σx +
z2σy + z3σz ∈M2(C),
Γ2(X, X) −Γ(X, X) = 2|z3|2I2 ⪰0,
(10)
giving κcb
θ (L(2)
sub) = κBE(L(2)
sub) = λ1(L(2)
sub) = +1 > 0 for every θ ∈Clin.
Proof. In the diﬀusive case, [Hk, X] = 1
2[vk·σ, X]; in the unitary case, [Us, X] = ieiϕs sin(θs/2)[ˆns·
σ, X].
In both cases, for any m ≥1, any ρ ∈D+(M2 ⊗Mm), and any Ψ ∈(M2 ⊗Mm)sa,
sesquilinearity of (u, v) 7→τ([u · σ ⊗Im, Ψ]∗Λθ(ρ)[v · σ ⊗Im, Ψ]) yields
AL,θ(ρ, Ψ) = 1
4
3
X
a=1
γa τ
 [σ′
a ⊗Im, Ψ]∗Λθ(ρ)[σ′
a ⊗Im, Ψ]
,
where σ′
a = ˆea · σ in the orthonormal eigenbasis {ˆe1, ˆe2, ˆe3} of G. Lifting this SO(3) rotation
to Ad(V ) (V ∈SU(2)) conjugates (L, AL,θ, BL,θ) identically to Lγ(X) = 1
2
P3
a=1 γa(σaXσa −X)
with Lγ(σa) = −(γb + γc)σa ({a, b, c} = {1, 2, 3}), which is ergodic if and only if γ2 > 0.
To prove (9) self-containedly for every symmetric Kubo–Ando mean θ and every m ≥1, write
Ψ = I2 ⊗X0 + P3
k=1 σk ⊗Xk and upq := σp ⊗Xq (p̸ = q), and let ⟨U, V ⟩ρ,θ := τ(U∗Λθ(ρ)V ). For
each a ∈{1, 2, 3} with cyclic complement (b, c), we have [σa ⊗Im, Ψ] = 2i(ucb −ubc) =: 2i e(a)
−, so
ALγ,θ(ρ, Ψ) = P3
a=1 γa∥e(a)
−∥2
ρ,θ. By Ando’s concavity theorem [1], for every ﬁxed Y ∈M2 ⊗Mm
and every symmetric Kubo–Ando mean θ, the map t 7→fb(t) := τ(Y ∗Λθ((1−t)ρ+t(σb⊗Im)ρ(σb⊗
Im))Y ) is concave on [0, 1], hence
τ
 Y ∗(DΛθ(ρ)[(σb⊗Im)ρ(σb⊗Im)−ρ])Y
 = f′
b(0) ≥fb(1)−fb(0) = ∥(σb⊗Im)Y (σb⊗Im)∥2
ρ,θ−∥Y ∥2
ρ,θ.
Setting Y = [σa ⊗Im, Ψ] = 2i(ucb −ubc), conjugation by σa ⊗Im ﬂips Y 7→−Y (contributing
0), while conjugation by σb ⊗Im or σc ⊗Im sends ucb −ubc 7→±(ucb + ubc) =: ±e(a)
+ . Meanwhile
[σa ⊗Im, −Lγ(Ψ)] = 2i
 (γa + γc)ucb −(γa + γb)ubc
.
Substituting ucb =
1
2(e(a)
+ + e(a)
−) and
ubc = 1
2(e(a)
+ −e(a)
−) into the a-th summand of BLγ,θ(ρ, Ψ) gives
Ba(ρ, Ψ) ≥γa
h4γa + γb + γc
4
∥e(a)
−∥2
ρ,θ −γb −γc
2
Re⟨e(a)
−, e(a)
+ ⟩ρ,θ + γb + γc
4
∥e(a)
+ ∥2
ρ,θ
i
= γa
hγb + γc
4
e(a)
+ −γb −γc
γb + γc
e(a)
−

2
ρ,θ + γ1γ2 + γ1γ3 + γ2γ3
γb + γc
∥e(a)
−∥2
ρ,θ
i
≥γa
γ1γ2 + γ1γ3 + γ2γ3
γb + γc
∥e(a)
−∥2
ρ,θ
for every active direction γa > 0 (where γb + γc > 0 since γ2 > 0; the algebraic SOS identity is
veriﬁed in Lean 4.36.0 as d2_pauli_ando_concavity_sos and in zero-ﬂoat SymPy). Summing
over active a yields (9).
For θ ∈Clin, Proposition 2.3 gives κsa
BE ≥κBE ≥κcb
θ
> 0.
When
γ3 = 0, testing X = σ1 gives Γ2(σ1, σ1) = γ2Γ(σ1, σ1), so κsa
BE(L(γ1,γ2,0)) ≤γ2 = λ1 matches (9)
with equality; when γ1 = γ2 = γ3, (9) equals 3
2γ1, matching the exact depolarizing curvature [5].
Entrywise expansion veriﬁes (10) (checked in Lean 4.36.0 as d2_spin_half_exact_bochner_gap).
At d = 3, universal positivity shatters immediately—both for symmetric unitary QMS and for
diﬀusive Lindblad generators—yet global ﬁniteness still holds unconditionally for every ergodic
diﬀusive generator.
6


Theorem 3.2 (Qutrit Sign-Flip and Universal Global Finiteness, d = 3).
(a) Universal global ﬁniteness: Every ergodic diﬀusive Lindblad generator L(X) = −Pr
k=1[Hk, [Hk, X]]
on M3(C) satisﬁes κsa
BE(L) > −∞(uniformly over all |ψ⟩∈S(C3) and all X ∈M3(C)sa).
(b) Strict negative complete curvature (unitary S4 QMS): Let
R3 =



0
1
0
0
0
1
1
0
0


,
R2 =



0
1
0
1
0
0
0
0
−1


∈SO(3) ⊂SU(3),
and deﬁne LS4(X) := (RT
3 XR3−X)+(R3XRT
3 −X)+(R2XR2−X) on M3(C). Then LS4 is
strictly ergodic with exact traceless spectrum
 5−
√
17
2
, 1, 3(2), 4, 5+
√
17
2
, 5(2)	 (λ1 = 5−
√
17
2
≈
0.438447 > 0). For the (unnormalized) pure-integer vector |ψ⟩= (1, −1, 0)T (whose Rayleigh
quotient is scale-invariant) and Hermitian matrix
XS4 = i



0
1
−2
−1
0
2
2
−2
0


∈M3(C)sa,
we have ⟨ψ|Γ(XS4, XS4)|ψ⟩= 7 and ⟨ψ|Γ2(XS4, XS4)|ψ⟩= −1
2, hence for every θ ∈Clin,
κcb
θ (LS4) ≤κθ(LS4 ⊗idM2) ≤κsa
BE(LS4) ≤−1
14 < 0 < λ1(LS4).
(11)
(c) Strict negative complete curvature (diﬀusive spin-1 sub-Laplacian): Let L(3)
sub(X) =
−[Jz, [Jz, X]] −[Jx, [Jx, X]] on M3(C) with Jz = diag(1, 0, −1) and Jx =
1
√
2
 0 1 0
1 0 1
0 1 0

. Then
L(3)
sub is ergodic with λ1 = 1. At the (unnormalized) vector |ψ⟩= (1, i, −1)T with Xsa =

9
i
0
−i 0 −i
0
i −9

∈M3(C)sa, we have ⟨ψ|Γ(Xsa, Xsa)|ψ⟩= 185 and ⟨ψ|Γ2(Xsa, Xsa)|ψ⟩= −64,
giving
κcb
θ (L(3)
sub) ≤κθ(L(3)
sub ⊗idM2) ≤κsa
BE(L(3)
sub) ≤−64
185 < 0
(∀θ ∈Clin).
(12)
Moreover, at |m = 0⟩= (0, 1, 0)T with non-Hermitian Xnh =

3 0 −1
0 0
0
1 0 −3

, ⟨0|Γ|0⟩= 4 and
⟨0|Γ2|0⟩= −4, yielding κθ(L(3)
sub ⊗idM4) ≤κBE(L(3)
sub) ≤−1.
Proof. Part (a). Fix any unit vector |ψ⟩∈S(C3), and set V1(ψ) := span{|ψ⟩, H1|ψ⟩, . . . , Hr|ψ⟩} ⊆
C3. If dim V1(ψ) = 1, then C|ψ⟩is a common 1-dimensional eigenspace of all Hermitian Hk, so
the orthogonal projection |ψ⟩⟨ψ| commutes with every Hk, contradicting ergodicity {Hk}′ = CI3.
Hence dim V1(ψ) ≥2 for every |ψ⟩∈S(C3).
Now suppose X ∈M3(C)sa is traceless and satisﬁes ⟨ψ|Γ(X, X)|ψ⟩= 0, i.e., Pk|ψ⟩= 0 for all
k, where Pk := [Hk, X]. Because Pk|ψ⟩= 0, both ⟨ψ|Γ(X, LX)|ψ⟩= 0 and ⟨ψ|Γ(LX, X)|ψ⟩= 0,
while
⟨ψ|L(P ∗
k Pk)|ψ⟩= −
r
X
j=1
⟨ψ|
 H2
j P ∗
k Pk −2HjP ∗
k PkHj + P ∗
k PkH2
j
|ψ⟩= 2
r
X
j=1
∥PkHj|ψ⟩∥2.
Hence ⟨ψ|Γ2(X, X)|ψ⟩= Pr
j,k=1 ∥[Hk, X]Hj|ψ⟩∥2 ≥0. Suppose equality holds: then each matrix
Mk := [Hk, X] annihilates V1(ψ). Because both Hk and X are Hermitian, Mk is skew-Hermitian
(M∗
k = −Mk) and traceless (Tr Mk = 0). Choosing an orthonormal basis {u0, u1, u2} of C3 with
u0, u1 ∈V1(ψ), we have Mku0 = Mku1 = 0. By skew-Hermiticity, ⟨u0|Mk|u2⟩= −⟨u2|Mk|u0⟩= 0
and ⟨u1|Mk|u2⟩= −⟨u2|Mk|u1⟩= 0. Finally, Tr Mk = 0 forces ⟨u2|Mk|u2⟩= 0, so Mk = 0
7


identically (mechanically veriﬁed in Lean 4.36.0 as d3_traceless_skew_hermitian_rigidity).
Therefore [Hk, X] = 0 for all k, so by ergodicity X ∈CI3, contradicting Tr X = 0 and X̸ = 0.
Thus for every |ψ⟩∈S(C3) and every nonzero traceless X ∈M3(C)sa, ⟨ψ|Γ(X, X)|ψ⟩=
0 =⇒⟨ψ|Γ2(X, X)|ψ⟩> 0. Suppose for contradiction that κsa
BE(L) = −∞. Then there exist unit
vectors |ψn⟩∈S(C3) and traceless Hermitian matrices Xn ∈M3(C)sa with ∥Xn∥2 = 1 such that
⟨ψn|Γ(Xn, Xn)|ψn⟩> 0 and ⟨ψn|Γ2(Xn, Xn)|ψn⟩/⟨ψn|Γ(Xn, Xn)|ψn⟩→−∞. By compactness of
S(C3) × {X ∈M3(C)sa : Tr X = 0, ∥X∥2 = 1}, passing to a subsequence gives (|ψn⟩, Xn) →
(|ψ∗⟩, X∗). Since ⟨ψn|Γ2(Xn, Xn)|ψn⟩is uniformly bounded, we must have ⟨ψ∗|Γ(X∗, X∗)|ψ∗⟩=
0 and ⟨ψ∗|Γ2(X∗, X∗)|ψ∗⟩≤0, contradicting strict positivity of ⟨ψ∗|Γ2(X∗, X∗)|ψ∗⟩!
Hence
κsa
BE(L) > −∞globally on M3(C).
Parts (b) and (c). The spectra and exact inner-product evaluations ⟨ψ|Γ(XS4, XS4)|ψ⟩= 7,
⟨ψ|Γ2(XS4, XS4)|ψ⟩= −1
2, ⟨ψ|Γ(Xsa, Xsa)|ψ⟩= 185, ⟨ψ|Γ2(Xsa, Xsa)|ψ⟩= −64, and ⟨0|Γ(Xnh, Xnh)|0⟩=
4, ⟨0|Γ2(Xnh, Xnh)|0⟩= −4 are pure ﬁnite matrix arithmetic, mechanically veriﬁed in Lean 4.36.0
(d3_octahedral_S4_negative_witness, d3_spin1_sublaplacian_witnesses) and zero-ﬂoat SymPy.
Inequalities (11)–(12) follow immediately from Proposition 2.3.
Remark 3.3 (Self-adjointness in Theorem 3.2(a)). The skew-Hermiticity of [Hk, X] when X ∈
M3(C)sa is essential in the proof of Theorem 3.2(a), because a non-Hermitian X can produce
a rank-1 nilpotent traceless commutator Mk = |u⟩⟨w| (u ⊥w).
For self-adjoint observables,
however, κsa
BE(L) > −∞holds unconditionally for every ergodic diﬀusive generator on M3(C),
establishing that d = 4 is the exact minimal dimension for self-adjoint collapse κsa
BE(L) = −∞.
4
The Depth-3 Quantum Krylov Collapse Theorem and Minimal
Dimension d = 4
We now prove the central algebraic mechanism of ﬁnite-dimensional sub-Riemannian curvature
collapse.
Deﬁnition 4.1 (2-Step Krylov Subspace). For Hermitian operators H1, . . . , Hr ∈Md(C)sa and
a vector |ψ⟩∈Cd, deﬁne the 2-step Krylov subspace
V2(ψ) := span
|ψ⟩, Hk|ψ⟩, HjHk|ψ⟩: 1 ≤j, k ≤r
	 ⊆Cd.
Theorem 4.2 (Master Depth-3 Quantum Krylov Collapse Theorem). Let L(X) = −Pr
k=1[Hk, [Hk, X]]
be a diﬀusive Lindblad generator on Md(C), let |ψ⟩∈Cd be a unit vector, and let B ∈Md(C)sa
satisfy B|v⟩= 0 for all |v⟩∈V2(ψ). Then:
(i) ⟨ψ|Γ(B, B)|ψ⟩= 0, ⟨ψ|Γ2(B, B)|ψ⟩= 0, and ⟨ψ|Γ(A, B)|ψ⟩= 0 for every A ∈Md(C).
(ii) For every A ∈Md(C),
⟨ψ|Γ2(A, B)|ψ⟩= 1
2
r
X
j,k=1

[Hk, A]ψ, B [Hk, H2
j ]ψ
.
(13)
(iii) Consequently, if there exists A ∈Md(C)sa such that
clin := Re
r
X
j,k=1

[Hk, A]ψ, B [Hk, H2
j ]ψ
̸ = 0,
(14)
then Xt := A + tB ∈Md(C)sa (t ∈R) satisﬁes ⟨ψ|Γ(Xt, Xt)|ψ⟩= ⟨ψ|Γ(A, A)|ψ⟩> 0
(constant in t) and ⟨ψ|Γ2(Xt, Xt)|ψ⟩= ⟨ψ|Γ2(A, A)|ψ⟩+ clin t →−∞as t →−sgn(clin)∞.
Therefore, for every symmetric Kubo–Ando mean θ ∈Clin,
κcb
θ (L) = κθ(L ⊗idM2) = κsa
BE(L) = −∞.
(15)
8


Proof. Set Pk := [Hk, A] and Qk := [Hk, B]. Since B annihilates V2(ψ) = span{|ψ⟩, Hj|ψ⟩, HkHj|ψ⟩}:
Qk|ψ⟩= Hk(B|ψ⟩) −B(Hk|ψ⟩) = 0,
QkHj|ψ⟩= Hk(BHj|ψ⟩) −B(HkHj|ψ⟩) = 0
(∀j, k).
Hence ⟨ψ|Γ(B, B)|ψ⟩= P
k ∥Qk|ψ⟩∥2 = 0, ⟨ψ|Γ(A, B)|ψ⟩= P
k⟨Pkψ, Qkψ⟩= 0, and ⟨ψ|Γ2(B, B)|ψ⟩=
P
j,k ∥QkHj|ψ⟩∥2 = 0, proving (i).
For (ii), evaluate the three pieces of ⟨ψ|Γ2(A, B)|ψ⟩= 1
2⟨ψ|L(Γ(A, B))|ψ⟩−1
2⟨ψ|Γ(A, LB)|ψ⟩−
1
2⟨ψ|Γ(LA, B)|ψ⟩:
• Since Qk|ψ⟩= 0, ⟨ψ|Γ(LA, B)|ψ⟩= P
k⟨[Hk, LA]ψ, Qkψ⟩= 0.
• Since Qk|ψ⟩= 0 and QkHj|ψ⟩= 0, expanding L(P ∗
k Qk) = −P
j(H2
j P ∗
k Qk −2HjP ∗
k QkHj +
P ∗
k QkH2
j ) kills the ﬁrst two terms at |ψ⟩, leaving
1
2⟨ψ|L(Γ(A, B))|ψ⟩= −1
2
X
j,k
⟨Pkψ, QkH2
j ψ⟩= −1
2
X
j,k
⟨Pkψ, (HkBH2
j −BHkH2
j )ψ⟩
= +1
2
X
j,k
⟨Pkψ, BHkH2
j ψ⟩,
because H2
j |ψ⟩∈V2(ψ) implies BH2
j |ψ⟩= 0.
• Next, (LB)|ψ⟩= −P
j(H2
j B −2HjBHj + BH2
j )|ψ⟩= 0 (as B kills |ψ⟩, Hj|ψ⟩, H2
j |ψ⟩), and
(LB)Hk|ψ⟩= −P
j(H2
j BHk−2HjBHjHk+BH2
j Hk)|ψ⟩= −P
j BH2
j Hk|ψ⟩(as B kills Hk|ψ⟩
and HjHk|ψ⟩). Therefore [Hk, LB]|ψ⟩= Hk(LB)|ψ⟩−(LB)Hk|ψ⟩= + P
j BH2
j Hk|ψ⟩, giving
−1
2⟨ψ|Γ(A, LB)|ψ⟩= −1
2
X
j,k
⟨Pkψ, BH2
j Hkψ⟩.
Adding the two nonzero terms yields ⟨ψ|Γ2(A, B)|ψ⟩= 1
2
P
j,k⟨Pkψ, B(HkH2
j −H2
j Hk)ψ⟩, which
is (13).
For (iii), note that clin̸ = 0 forces [Hk, A]|ψ⟩̸ = 0 for at least one k, so ⟨ψ|Γ(A, A)|ψ⟩=
P
k ∥[Hk, A]|ψ⟩∥2 > 0.
By (i)–(ii) and sesquilinearity, ⟨ψ|Γ(Xt, Xt)|ψ⟩= ⟨ψ|Γ(A, A)|ψ⟩> 0
and ⟨ψ|Γ2(Xt, Xt)|ψ⟩= ⟨ψ|Γ2(A, A)|ψ⟩+ 2t Re⟨ψ|Γ2(A, B)|ψ⟩= ⟨ψ|Γ2(A, A)|ψ⟩+ clint. Sending
t →−sgn(clin)∞gives κsa
BE(L) = −∞, and Proposition 2.3 immediately yields (15).
Notice that every diagonal term j = k in (13) vanishes identically because [Hk, H2
k] = 0:
collapse requires genuinely non-commuting pairs [Hk, H2
j ]̸ = 0 together with a codimension ≥1
2-step Krylov subspace V2(ψ) ⊊Cd. By Theorem 3.2(a), the smallest possible dimension for an
ergodic collapse is d = 4 (two qubits), and d = 4 is indeed sharp!
Theorem 4.3 (Minimal-Dimension Pure-Integer Ergodic Collapse on M4(C)). On M4(C), deﬁne
the two pure-integer symmetric matrices
H1 =





0
0
0
0
0
1
0
0
0
0
0
1
0
0
1
0




,
H2 =





0
1
0
0
1
0
1
0
0
1
0
0
0
0
0
0




,
and L4(X) := −[H1, [H1, X]] −[H2, [H2, X]]. Then:
(a) L4 is strictly ergodic ({H1, H2}′ = CI4) with exact traceless characteristic polynomial
det(λI15 + L4|tr=0) = (λ −3)(λ2 −7λ + 9)(λ2 −3λ + 1)(λ3 −17λ2 + 81λ −108)
× (λ3 −9λ2 + 21λ −12)(λ4 −15λ3 + 64λ2 −84λ + 32),
and exact spectral gap λ1(L4) = 3−
√
5
2
≈0.381966 > 0.
9


(b) Setting |ψ⟩= |e0⟩= (1, 0, 0, 0)T , B = |e3⟩⟨e3| = diag(0, 0, 0, 1), and A = |e0⟩⟨e2| + |e2⟩⟨e0|,
we have V2(|e0⟩) = span{|e0⟩, |e1⟩, |e2⟩} ⊥|e3⟩, so B|V2(|e0⟩) = 0, and for every t ∈R,
⟨e0|Γ(A + tB, A + tB)|e0⟩= 2,
⟨e0|Γ2(A + tB, A + tB)|e0⟩= 11 + t.
(16)
Consequently, κcb
θ (L4) = κθ(L4 ⊗idM2) = κsa
BE(L4) = −∞for every θ ∈Clin.
Proof. For (a), if X ∈M4(C) commutes with H1 and H2, comparing entries of H1X = XH1 and
H2X = XH2 directly forces X = X00I4 (mechanically veriﬁed in Lean 4.36.0 as d4_ergodic_trivial_commutant
exact factored characteristic polynomial and Sturm root isolation λ1 = 3−
√
5
2
< 2
5 veriﬁed in zero-
ﬂoat SymPy). For (b), H1|e0⟩= 0, H2|e0⟩= |e1⟩, H1|e1⟩= |e1⟩, and H2|e1⟩= |e0⟩+ |e2⟩, so
V2(|e0⟩) = span{|e0⟩, |e1⟩, |e2⟩} is annihilated by B = |e3⟩⟨e3|. Applying (13), the unique nonzero
term is (j, k) = (2, 1): [H1, H2
2]|e0⟩= H1(|e0⟩+ |e2⟩) −0 = |e3⟩, [H1, A]|e0⟩= H1|e2⟩−0 = |e3⟩,
so ⟨e0|Γ2(A, B)|e0⟩= 1
2⟨e3, Be3⟩= 1
2, giving slope clin = 1 and (16) (mechanically veriﬁed for all
t ∈Z in Lean 4.36.0 as d4_exact_linear_collapse and d4_kappa_BE_unbounded_below).
5
Universal Spin-j Sub-Laplacian Collapse for All d ≥5
Our next theorem shows that −∞collapse is not an exotic artifact of hand-crafted matrices: it
strikes the most canonical two-generator quantum sub-Laplacian in mathematical physics across
every irreducible representation of spin j ≥2 (d = 2j + 1 ≥5).
Let Jx, Jy, Jz ∈Md(C)sa be the standard d-dimensional (d = 2j + 1, j ∈1
2Z≥1) irreducible
spin-j representation of su(2) with [Jx, Jy] = iJz (cyclic), acting on the orthonormal weight basis
{|j −k⟩}2j
k=0 by
Jz|j−k⟩= (j−k)|j−k⟩,
Jx|j−k⟩= ak|j−k−1⟩+ak−1|j−k+1⟩,
ak := 1
2
q
(k + 1)(2j −k)
(with a−1 = a2j = 0). Deﬁne the 2-generator spin-j sub-Laplacian
L(d)
sub(X) := −[Jz, [Jz, X]] −[Jx, [Jx, X]].
(17)
Because {Jz, Jx} generates the full irreducible representation of su(2), L(d)
sub is strictly ergodic on
Md(C) for every d ≥2, with identical spectral gap λ1(L(d)
sub) = 1 (attained on the dipole operators
Jz and Jx, since L(d)
sub(Jz) = −Jz and L(d)
sub(Jx) = −Jx).
Theorem 5.1 (Universal Spin-j Sub-Laplacian Collapse for All d ≥5). For every d = 2j +1 ≥5
(all integer and half-integer spins j ≥2), let |ψ⟩:= |j −2⟩, deﬁne the orthogonal vector
|v⊥⟩:= a2a3|j⟩−a0a1|j −4⟩,
and set B := |v⊥⟩⟨v⊥| ∈Md(C)sa and A := |j⟩⟨j −2| + |j −2⟩⟨j| ∈Md(C)sa. Then B annihilates
V2(|j −2⟩), and for every t ∈R,
⟨j −2|Γ(A + tB, A + tB)|j −2⟩= a2
0 + 4 = j
2 + 4 > 0,
(18)
⟨j −2|Γ2(A + tB, A + tB)|j −2⟩= ⟨j −2|Γ2(A, A)|j −2⟩+ 8 a0a1a2
2a2
3 t,
(19)
where the squared linear slope satisﬁes
(8 a0a1a2
2a2
3)2 = 36 j(2j −1)(j −1)2(2j −3)2 > 0
∀j ≥2.
(20)
Consequently, for every d ≥5 and every boundary-linear Kubo–Ando mean θ ∈Clin,
κcb
θ
 L(d)
sub
 = κθ
 L(d)
sub ⊗idM2
 = κsa
BE
 L(d)
sub
 = −∞.
(21)
10


Proof. Because Jz is diagonal and Jx changes k by ±1, the 2-step Krylov subspace at |ψ⟩= |j−2⟩
(k = 2) is spanned by |j −2⟩, |j −1⟩, |j −3⟩, and the single linear combination
J2
x|j −2⟩= a0a1|j⟩+ (a2
1 + a2
2)|j −2⟩+ a2a3|j −4⟩.
Thus ⟨v⊥|w⟩= 0 for every |w⟩∈V2(|j −2⟩), so B = |v⊥⟩⟨v⊥| annihilates V2(|j −2⟩).
Cru-
cially, Theorem 4.2(i)–(ii) guarantees that ⟨j −2|Γ(B, B)|j −2⟩= ⟨j −2|Γ2(B, B)|j −2⟩=
⟨j −2|Γ(A, B)|j −2⟩= 0 and that ⟨j −2|Γ2(A, B)|j −2⟩= 1
2
P
r,s⟨[Hs, A]|j −2⟩, B[Hs, H2
r ]|j −2⟩⟩
depends solely on vectors of V3(|j −2⟩) projected onto supp(B) ⊆span{|j⟩, |j −4⟩}—never
involving coupling constants a4, a5, . . . (even though naive fourth-order products in Γ2(B, B)
touch k = 5, those a4-terms cancel identically by Theorem 4.2(i)). Likewise, since supp(A) ⊆
span{|j⟩, |j −2⟩}, evaluating Γ2(A, A) at |j −2⟩reaches at most k = 4. This exact indepen-
dence from a4, a5, . . . is independently conﬁrmed on the 7-level symbolic truncation k = 0, . . . , 6
in zero-ﬂoat SymPy, while the resulting 5-level symbolic polynomial identities are mechani-
cally checked in Lean 4.36.0 (spin_j_all_d_gamma1_constant, spin_j_all_d_gamma2_BB_zero,
spin_j_all_d_gamma2_AB_slope). Evaluating (13) directly: [Jz, A]|j −2⟩= 2|j⟩and [Jz, J2
x]|j −
2⟩= 2a0a1|j⟩−2a2a3|j −4⟩, whence
⟨j −2|Γ2(A, B)|j −2⟩= 1
2

2|j⟩, |v⊥⟩⟨v⊥|
 2a0a1|j⟩−2a2a3|j −4⟩
 = 4 a0a1a2
2a2
3.
Doubling gives the linear slope 8a0a1a2
2a2
3, whose square simpliﬁes to (20) and is strictly positive
for all j ≥2 (spin_j_slope_sq_strictly_positive).
Moreover, [Jz, A]|j −2⟩= 2|j⟩and
[Jx, A]|j −2⟩= Jx|j⟩−A(a1|j −1⟩+a2|j −3⟩) = a0|j −1⟩, giving ⟨j −2|Γ(A, A)|j −2⟩= 22 +a2
0 =
a2
0 + 4 = j
2 + 4. Sending t →−∞and applying Proposition 2.3 completes the proof.
Remark 5.2 (Why spin-3/2 (d = 4) avoids the depth-3 collapse). For d = 4 (j = 3/2), the spin-
3/2 sub-Laplacian L(4)
sub is invariant under the SO(2) rotation group e−iθJy in the (Jz, Jx)-plane,
and dim V2(ψ) = 3 < 4 holds across the Bloch sphere S2 of SU(2) coherent states |ψθ,ϕ⟩=
e−iϕJze−iθJy| + 3/2⟩. At | + 3/2⟩, V ⊥
2
= span{| −3/2⟩} is 1-dimensional, so any Hermitian B
annihilating V2 is a scalar multiple of | −3/2⟩⟨−3/2|, which commutes with Jz ([Jz, B] = 0) and
kills the unique non-diagonal (j, k) = (x, z) pairing in (13); the same depth-3 cancellation holds
across the coherent-state locus S2. Numerically across weight, coherent, and random states, L(4)
sub
attains ﬁnite negative curvature bounds (κsa
BE ≤−5.2867, κBE ≤−9.3721) with zero Schur leaks.
Thus d = 5 (j = 2) is the sharp threshold for canonical spin-j sub-Laplacians, whereas d = 4
(Theorem 4.3) is the sharp threshold over all ergodic diﬀusive generators on Md(C).
6
Non-Commutative su(2) Berger-Sphere Sum-of-Squares Recov-
ery
Strikingly, restoring an arbitrarily small weight ε > 0 on the bracket-generated third axis Jy =
−i[Jz, Jx] instantly destroys the −∞collapse across all dimensions d ≥2 simultaneously! For
any positive weights w = (w1, w2, w3) ∈R3
>0, consider the anisotropic su(2) Lindblad generator
on Md(C),
L(d)
w (X) := −
3
X
a=1
wa [Ja, [Ja, X]] =
3
X
a=1
wa δ2
a(X),
δa(X) := i[Ja, X],
(22)
where (J1, J2, J3) = (Jx, Jy, Jz).
The ∗-derivations δa satisfy [δa, δb] = −εabcδc.
Deﬁne the
symmetrized second derivatives Hab := 1
2(δaδb + δbδa)(X) and ﬁrst derivatives ga := δa(X).
Theorem 6.1 (Non-Commutative su(2) Berger-Sphere Operator SOS Identity). For every d ≥2,
every ancilla size m ≥1, every w = (w1, w2, w3) ∈R3
>0, and every (not necessarily self-adjoint)
11


operator X ∈Md(C) ⊗Mm(C) (writing δa := δa ⊗idMm), the iterated carré du champ satisﬁes
the exact non-commutative operator sum-of-squares identity
Γ(L(d)
w ⊗idMm)
2
(X, X) =
3
X
a=1
w2
a H∗
aaHaa +
X
cyc (a,b,c)
2wawb Q∗
abQab +
X
cyc (a,b,c)
Rc(w) g∗
cgc,
(23)
where
Qab := Hab + wc(wa −wb)
2wawb
gc,
Rc(w)
wc
= w2
aw2
b −w2
c(wa −wb)2
2wawbwc
.
(24)
Consequently, setting κMilnor(w) := mincyc (a,b,c)
Rc(w)
wc , we have uniformly for all d ≥2 and every
symmetric Kubo–Ando operator mean θ:
κcb
BE
 L(d)
w
 ≥κMilnor(w) > −∞,
κcb
θ
 L(d)
w
 ≥κMilnor(w) > −∞.
(25)
In particular, for the Berger family w = (1, 1, ε) (ε > 0) and every symmetric Kubo–Ando mean
θ,
κcb
θ
 L(d)
ε
 ≥min

1 −1
2ε, 1
2ε

(∀d ≥2, ∀ε > 0),
(26)
and for the isotropic SO(3) Casimir (ε = 1), κcb
θ (L(d)
Casimir) ≥+1
2 > 0 uniformly for all d ≥2.
Proof. Since each δa is a ∗-derivation, δ2
b(g∗
aga) = (δ2
bga)∗ga + 2(δbga)∗(δbga) + g∗
a(δ2
bga). Substi-
tuting into Γ2(X, X) = 1
2
P
a,b wawb
 δ2
b(g∗
aga)−g∗
a(δaδ2
bX)−(δaδ2
bX)∗ga
 cancels the δ2
bδa vs. δaδ2
b
terms up to commutators:
Γ2(X, X) =
3
X
a,b=1
wawb
h
(δbga)∗(δbga) + 1
2g∗
a([δ2
b, δa]X) + 1
2([δ2
b, δa]X)∗ga
i
.
The diagonal terms a = b give P3
a=1 w2
aH∗
aaHaa. For each cyclic triple (a, b, c) (where [δa, δb] = −δc,
[δb, δc] = −δa, [δc, δa] = −δb):
• Since δbga = Hab + 1
2gc and δagb = Hab −1
2gc, the two squared terms sum to
wawb
(Hab + 1
2gc)∗(Hab + 1
2gc) + (Hab −1
2gc)∗(Hab −1
2gc)
 = 2wawbH∗
abHab + 1
2wawbg∗
cgc.
• Using [δ2
a, δc] = δa[δa, δc] + [δa, δc]δa = +2Hab and [δ2
b, δc] = −2Hab, the cross terms involving
Hab and gc sum to
wc(wa −wb)
 g∗
cHab + H∗
abgc
.
Completing the operator square—which requires no commutativity between Hab and gc—gives
2wawbH∗
abHab+wc(wa−wb)(g∗
cHab+H∗
abgc)+1
2wawbg∗
cgc = 2wawbQ∗
abQab+w2
aw2
b −w2
c(wa −wb)2
2wawb
g∗
cgc,
proving (23) identically (the abstract non-commutative ∗-algebra completion-of-the-square step
and Milnor weight formulas are mechanically veriﬁed in Lean 4.36.0 as su2_berger_sos_abstract_star_ring
and su2_berger_milnor_curvature_formulas, and the full d = 3 operator expansion of (23) is
cross-checked in zero-ﬂoat SymPy). Since H∗
aaHaa ⪰0 and Q∗
abQab ⪰0, dropping them yields
Γ2(X, X) ⪰κMilnor(w) P
c wcg∗
cgc = κMilnor(w)Γ(X, X) for all m ≥1, establishing the ﬁrst bound
of (25).
To establish the second bound κcb
θ (L(d)
w ) ≥κMilnor(w) completely self-containedly on Md(C)⊗
Mm(C) for every symmetric Kubo–Ando operator mean θ (matching Milnor’s classical formula
[12]), ﬁx m ≥1, ρ ∈D+(Md⊗Mm), and Ψ ∈(Md⊗Mm)sa. Let αb(t)(Z) := eit(Jb⊗Im)Ze−it(Jb⊗Im)
be the unitary automorphism group with
d
dt

t=0αb(t) = δb and
d2
dt2

t=0αb(t) = δ2
b. By unitary
12


invariance of τ and unitary covariance Λθ(UρU∗)(UY U∗) = UΛθ(ρ)(Y )U∗, every ﬁxed Y ∈
Md ⊗Mm satisﬁes
τ
 (αb(−t)Y )∗Λθ(ρ)(αb(−t)Y )
 = τ
 Y ∗Λθ(αb(t)ρ)Y

∀t ∈R.
Diﬀerentiating both sides twice at t = 0 (note Λθ(ρ) is C∞on D+(Md ⊗Mm) by Loewner–Pick
analyticity of operator-monotone functions on (0, ∞)) and dividing by 2 yields the exact identity
τ
 (δbY )∗Λθ(ρ)(δbY )
+Re τ
 (δ2
bY )∗Λθ(ρ)Y
 = 1
2τ
 Y ∗(DΛθ(ρ)[δ2
bρ])Y
+1
2τ
 Y ∗(D2Λθ(ρ)[δbρ, δbρ])Y
.
By Ando’s concavity theorem [1], ρ 7→τ(Y ∗Λθ(ρ)Y ) is concave on D+(Md ⊗Mm) for every
symmetric Kubo–Ando operator mean θ, so τ(Y ∗(D2Λθ(ρ)[δbρ, δbρ])Y ) ≤0. Setting Y = ga =
δaΨ and substituting the resulting lower bound for 1
2τ(g∗
a(DΛθ(ρ)[δ2
bρ])ga) into BL(d)
w ⊗idMm,θ(ρ, Ψ)
yields, in the positive-deﬁnite inner product ⟨U, V ⟩ρ,θ := τ(U∗Λθ(ρ)V ),
BL(d)
w ⊗idMm,θ(ρ, Ψ) ≥
3
X
a,b=1
wawb
h
∥δbga∥2
ρ,θ + Re⟨[δ2
b, δa]Ψ, ga⟩ρ,θ
i
=
3
X
a=1
w2
a∥Haa∥2
ρ,θ +
X
cyc (a,b,c)
2wawb∥Qab∥2
ρ,θ +
X
cyc (a,b,c)
Rc(w)∥gc∥2
ρ,θ
≥κMilnor(w) AL(d)
w ⊗idMm,θ(ρ, Ψ),
where the middle equality is the exact same su(2) algebraic completion of the square proved
above, applied directly in the Hilbert space (Md(C) ⊗Mm(C), ⟨·, ·⟩ρ,θ). Taking the inﬁmum over
ρ, Ψ, m proves (25)–(26).
7
Structural Dichotomy: Pointwise Finiteness of Unitary QMS
Why does the depth-3 Krylov collapse occur for diﬀusive Lindblad generators (1) at d = 4 and
d ≥5, yet never occurs at any ﬁxed pure state for symmetric unitary (automorphism) generators
(2)? The reason is an exact cancellation of the asymmetric depth-3 channel.
Theorem 7.1 (Pointwise Finiteness of Symmetric Unitary QMS). Let LS(X) = P
s∈S ws(U∗
s XUs−
X) be any ﬁnite symmetric unitary QMS (2) on Md(C) (d ≥2), and ﬁx any unit vector
|ψ⟩∈S(Cd). For any B ∈Md(C):
(i) If ⟨ψ|Γ(B, B)|ψ⟩= 0, then ⟨ψ|Γ2(B, B)|ψ⟩= 1
4
P
r,s∈S wrws∥(∂sB)Ur|ψ⟩∥2 ≥0.
(ii) If ⟨ψ|Γ(B, B)|ψ⟩= 0 and ⟨ψ|Γ2(B, B)|ψ⟩= 0, then ⟨ψ|Γ2(A, B)|ψ⟩= 0 identically for every
A ∈Md(C).
(iii) Consequently, the pointwise Bakry–Émery curvature is strictly ﬁnite at every pure state:
κBE(LS; ψ) > −∞for all |ψ⟩∈S(Cd).
Proof. Write ˜∂sX := U∗
s XUs−X, so Γ(X, Y ) = 1
2
P
s ws(˜∂sX)∗(˜∂sY ). If ⟨ψ|Γ(B, B)|ψ⟩= 0, then
(˜∂sB)|ψ⟩= 0 for all s ∈S. Consequently ⟨ψ|Γ(B, LSB)|ψ⟩= ⟨ψ|Γ(LSB, B)|ψ⟩= 0, while
⟨ψ|Γ2(B, B)|ψ⟩= 1
2⟨ψ|LS(Γ(B, B))|ψ⟩= 1
4
X
r,s∈S
wrws

⟨ψ|U∗
r (˜∂sB)∗(˜∂sB)Ur|ψ⟩−∥(˜∂sB)|ψ⟩∥2
= 1
4
X
r,s∈S
wrws ∥(˜∂sB)Ur|ψ⟩∥2 ≥0,
proving (i). If ⟨ψ|Γ2(B, B)|ψ⟩= 0 as well, then (˜∂sB)Ur|ψ⟩= 0 for all r, s ∈S (in addition to
(˜∂sB)|ψ⟩= 0). Now take any A ∈Md(C) and examine the three terms of ⟨ψ|Γ2(A, B)|ψ⟩:
13


1.
1
2⟨ψ|LS(Γ(A, B))|ψ⟩= 1
4
P
r,s wrws
 ⟨(˜∂sA)Urψ, (˜∂sB)Urψ⟩−⟨(˜∂sA)ψ, (˜∂sB)ψ⟩
 = 0 −0 = 0.
2. −1
2⟨ψ|Γ(LSA, B)|ψ⟩= −1
4
P
s ws⟨˜∂s(LSA)ψ, (˜∂sB)ψ⟩= 0.
3. For −1
2⟨ψ|Γ(A, LSB)|ψ⟩, compute ˜∂s(LSB)|ψ⟩= U∗
s (LSB)Us|ψ⟩−(LSB)|ψ⟩. Here (LSB)|ψ⟩=
P
r wr(˜∂rB)|ψ⟩= 0, and (LSB)Us|ψ⟩= P
r wr(˜∂rB)Us|ψ⟩= 0. Hence ˜∂s(LSB)|ψ⟩= 0, so
this third term also vanishes identically.
This proves (ii). Letting A1(ψ) ⪰0 and A2(ψ) =

A2,pos
A2,pos,ker
A∗
2,pos,ker
A2,ker

be the ﬁnite-dimensional
Hermitian matrices of ⟨ψ|Γ(·, ·)|ψ⟩and ⟨ψ|Γ2(·, ·)|ψ⟩on ran A1(ψ)⊕ker A1(ψ), if ran A1(ψ) = {0}
then κBE(LS; ψ) = +∞vacuously. Otherwise, (i)–(ii) state that A2,ker ⪰0 and ker A2,ker ⊆
ker A2,pos,ker (equivalently ran A∗
2,pos,ker ⊆ran A2,ker). Hence the generalized Schur complement
S(ψ) = A2,pos−A2,pos,kerA+
2,kerA∗
2,pos,ker is a ﬁnite Hermitian matrix on ran A1(ψ), giving κBE(LS; ψ) =
λmin(A−1/2
1,posS(ψ)A−1/2
1,pos) > −∞.
8
Mechanized Veriﬁcation and Direct Carlen–Maas Cross-Audit
Every algebraic identity, spectrum, ergodicity certiﬁcate, and witness in this paper is indepen-
dently veriﬁed across three complementary layers (archived in the public companion repository
https://github.com/lluiseriksson/quantum-subriemannian-ricci-collapse):
1. Standalone Lean 4.36.0 formalization (lean/QuantumSubRiemannianCollapse.lean,
lean/AuditAxioms.lean): 21 audited mathematical theorems compiled with lean -DwarningAsError=tru
zero external dependencies, zero sorry, and only standard Lean axioms (propext, Classical.choice,
Quot.sound), covering Theorem 3.1 (spin-1/2 exact Bochner gap and Pauli Ando-concavity
SOS), Theorem 3.2 (traceless skew-Hermitian rigidity over Z[i], octahedral S4, and spin-1 sub-
Laplacian witnesses), Theorem 4.3 (trivial-commutant ergodicity over Z[i], V2-annihilation,
exact linear collapse, unbounded-below κsa
BE, and depth-3 commutator hit), Theorem 5.1 (5-
level symbolic polynomial identities for Γ, Γ2(B, B) = 0, linear slope 8a0a1a2
2a2
3, and slope
positivity for all 2j ≥4), and Theorem 6.1 (abstract non-commutative ∗-algebra completion-
of-the-square identity, concrete 2×2 check, Milnor Berger formulas, and isotropic +1
2 Casimir
bound).
2. AST-audited zero-ﬂoat SymPy veriﬁer (python/verify_zero_float.py): Enforces
zero ﬂoat literals, zero float() casts, and zero .evalf()/.N() calls by AST inspection,
verifying all 5 theorem suites including exact Sturm root isolation for λ1(L4) = 3−
√
5
2
, the
7-level symbolic spin-j independence from a4, a5, the Theorem 3.1 Pauli SOS identity, and
the full d = 3 symbolic su(2) operator expansion of (23).
3. Direct 80-digit Carlen–Maas entropic Hessian evaluation (python/verify_cm_direct_m2.py):
First veriﬁes the commutator-derivation entropy gradient ﬂow d
dtD(ρt∥I) = −A and d2
dt2 D(ρt∥I) =
2B on a generic positive density matrix for LS4, then evaluates the literal Carlen–Maas Hessian
ratio BL⊗idM2,θlog(ρδ,ε, Ψ)/AL⊗idM2,θlog(ρδ,ε, Ψ) via the exact Daleckii–Krein divided-diﬀerence
Fréchet derivative DΛθlog(ρ)[Lρ] (computing the bounded eigenbasis transforms in IEEE-754
complex128 and the singular logarithmic-mean tensors Θ, D1 in 80-digit mpmath precision
at δ = 10−10, ε = 10−500).
Table 2 conﬁrms direct numerical convergence to our exact
Bakry–Émery limits.
9
Open Problems
1. Unassisted (m = 1) Carlen–Maas ﬁniteness vs. ancilla-induced collapse to −∞:
In our
numerical tests without ancilla (m = 1) on L4 at near-pure states ρε = (1 −ε)|e0⟩⟨e0| + ε
4I4,
the Carlen–Maas ratio B/A diverged to +∞rather than −∞. Does κCM(L4) > −∞remain
14


Table 2: Direct 80-digit mpmath Daleckii–Krein evaluation of the literal Carlen–Maas entropic
Ricci Hessian B/A on Md(C) ⊗M2(C) at ρδ,ε ∝((1 −δ)|ψ⟩⟨ψ| + δ
dId) ⊗|0⟩⟨0| + εId ⊗|1⟩⟨1|
(δ = 10−10, ε = 10−500) and Ψ = X ⊗σx, conﬁrming Theorems 3.2–5.1. For d = 5 spin-2, t
parametrizes A+tB5 with |vp⟩= (1, 0, 0, 0, −1)T (B5 = 2
3BThm. 5.1, exact BE limit (46+4
√
6 t)/5).
System on Md(C) ⊗M2(C)
Observable parameter
Direct BCM/ACM
Exact BE limit
d = 3 Octahedral S4 unitary (Thm. 3.2b)
XS4
−0.065653
−1/14 = −0.071429
d = 3 Spin-1 sub-Laplacian (Thm. 3.2c)
Xsa
−0.342418
−64/185 = −0.345946
d = 4 Integer (H1, H2) (Thm. 4.3)
t = 0
+5.5216
+5.5000
d = 4 Integer (H1, H2) (Thm. 4.3)
t = −100
−44.4784
−44.5000
d = 4 Integer (H1, H2) (Thm. 4.3)
t = −500
−244.4768
−244.5000
d = 4 Integer (H1, H2) (Thm. 4.3)
t = −2000
−994.3764
−994.5000
d = 5 Spin-2 sub-Laplacian (Thm. 5.1)
t = 0
+9.2466
+9.2000
d = 5 Spin-2 sub-Laplacian (Thm. 5.1)
t = −100
−186.7122
−186.7592
d = 5 Spin-2 sub-Laplacian (Thm. 5.1)
t = −1000
−1950.0236
−1950.3918
ﬁnite without ancilla, which would yield an extreme inﬁnite ancilla chasm κCM(L4) > −∞=
κCM(L4 ⊗idM2)?
2. Global ﬁniteness of symmetric unitary QMS: Theorem 7.1 establishes pointwise ﬁniteness
κBE(LS; ψ) > −∞at every ﬁxed |ψ⟩∈S(Cd). Can a rank-drop sequence |ψn⟩→|ψ∗⟩drive
infψ κBE(LS; ψ) = −∞for some ergodic unitary QMS on Md(C) (d ≥4), or is κBE(LS) > −∞
globally ﬁnite for every ﬁnite unitary QMS?
3. Higher-rank compact Lie sub-Laplacians: For general irreducible representations of SU(N)
(N ≥3) and step-2 bracket-generating sub-Laplacians, what is the exact minimal representa-
tion dimension triggering depth-3 Krylov collapse to −∞?
AI Assistance Disclosure.
Portions of the symbolic exploration, Lean 4 formalization, zero-
ﬂoat SymPy veriﬁcation, and manuscript preparation were conducted with AI assistance (Google
Antigravity) under the research direction of Lluis Eriksson. All mathematical statements, proofs,
Lean 4 proofs, and computational certiﬁcates have been mechanically veriﬁed.
Data and Code Availability.
All Lean 4.36.0 proofs, AST-audited zero-ﬂoat SymPy veriﬁers,
and 80-digit Carlen–Maas cross-audits are publicly available under the MIT license at https:
//github.com/lluiseriksson/quantum-subriemannian-ricci-collapse. This manuscript is
licensed under CC-BY-4.0 and its metadata under CC0-1.0.
References
[1] T. Ando, Concavity of certain maps on positive deﬁnite matrices and applications to
Hadamard products, Linear Algebra Appl. 26 (1979), 203–241.
[2] M. Brannan, L. Gao, and M. Junge, Complete logarithmic Sobolev inequalities via Ricci
curvature bounded below, Adv. Math. 394 (2022), 108129.
[3] E. A. Carlen and J. Maas, Gradient ﬂow and entropy inequalities for quantum Markov semi-
groups with detailed balance, J. Funct. Anal. 273 (2017), no. 5, 1810–1869.
[4] E. A. Carlen and J. Maas, Non-commutative calculus, optimal transport and functional in-
equalities in dissipative quantum systems, J. Stat. Phys. 178 (2020), no. 2, 319–378.
15


[5] L. Eriksson,
One-Qubit Ancilla Collapse of Non-Commutative Entropic Ricci Cur-
vature to Bakry–Émery Curvature,
Exact Complete Curvature of Depolarizing and
q-Deformed Channels,
and Entropic Curvature Sign-Flip on Trees,
AIRR.SCIENCE,
ARR-2026-4K24A83R019AAV62 (2026).
[6] L.
Eriksson,
Coplanar-Axis
Dichotomy
in
SU(2),
Non-Abelian
Equivariant
Trans-
ference,
Complete ADE Finite Gauge-Subgroup Curvature Chasms,
Exact Complete
Curvature
of
Kn,n,
and
Minimal
Regular
K3/Qutrit
Separation,
AIRR.SCIENCE,
ARR-2026-4VYMTGKXKQ9H3T5C (2026).
[7] L. Eriksson, Aharonov–Bohm Curvature Discontinuity, Exact Spectral Plaquette Formulas on
Magnetic Hypercubes, and Holonomy-Induced Entropic Ricci Sign-Flip of Gauge-Covariant
Quantum Markov Semigroups, AIRR.SCIENCE, ARR-2026-3XBC589PAR9ZGV7M (2026).
[8] L. Eriksson, Universal Non-Abelian Hypercube Plaquette Formula, Sum-of-Squares Floor
2 −d, Z2 Bipartite Uniqueness, and Cliﬀord Half-Flux Separation, AIRR.SCIENCE,
ARR-2026-73AH3V0WVK8A0RXJ (2026).
[9] N. Juillet, Geometric inequalities and generalized Ricci bounds in the Heisenberg group, Int.
Math. Res. Not. IMRN (2009), no. 13, 2347–2373.
[10] M. Junge and Q. Zeng, Noncommutative Bennett and Rosenthal inequalities, Ann. Probab.
43 (2015), no. 6, 3079–3127.
[11] H. Li, M. Junge, and N. LaRacuente, Graph Hörmander systems, arXiv:2006.14578 (2020).
[12] J. Milnor, Curvatures of left invariant metrics on Lie groups, Adv. Math. 21 (1976), no. 3,
293–329.
[13] M. Wirth and H. Zhang, Complete gradient estimates of quantum Markov semigroups, Comm.
Math. Phys. 387 (2021), no. 2, 761–791.
16
