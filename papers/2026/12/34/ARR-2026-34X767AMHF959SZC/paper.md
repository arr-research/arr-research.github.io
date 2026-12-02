# Exact p-Rank, Stickelberger Carry Transfer-Matrix Smith Normal Form, and Intermediate-Power Collapse of Gram Matrices for Square-Order Paley Optimal-Eigenfunction Bases

- **AIRR ID:** `ARR-2026-34X767AMHF959SZC` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

De Bruyn, Goryainov, Xie, Yan, and Zullo (arXiv:2611.25727, November 2026) proved that multiplicative translates of the shifted optimal (q+1)-support eigenfunction h(x) = f_1(x + 1) of the square-order Paley graph P(q^2) (q = p^r odd prime power) form a basis of C[F_{q^2}^*] splitting into bases of the two nonprincipal eigenspaces. We determine the complete integer Smith Normal Form (SNF) of H_nz(P(p^{2r})) and of its Bose-Mesner Gram matrices G_nz and G_sq for every odd prime power q = p^r. First, we prove the exact Z-diagonal congruence H_nz = (-1)^{(q+1)/2} D_chi M_q D_chi to the {0,1} incidence matrix M_q of non-homogeneous affine lines in AG(2, q)\{0}; for primes q = p (r = 1), this combines with (H_nz^T - T)H_nz = p I and |det(H_nz)| = p^{binom(p,2)} to force SNF_Z(H_nz) = diag(1^{binom(p+1,2)-1}, p^{binom(p,2)}) in three elementary lines. Second, for all odd prime powers q = p^r (r >= 1), unramified p-adic DFT and Stickelberger's theorem yield the exact 2x2 cyclic-carry transfer-matrix generating polynomial sum_{j=0}^r mu_j(p,r) t^j = tr(M_p(t)^r) - 1 - p^r t^r, proving exact p-rank binom(p+1,2)^r - 1, interior palindromic duality mu_j = mu_{r-j} (1 <= j <= r-1), boundary jump mu_0 - mu_r = q - 1, and closed forms for r = 1, 2, 3. Third, via p-adic unimodular Schur reduction we prove complete intermediate-power collapse for G_nz and G_sq = G_nsq over Z: SNF_Z(G_nz) = diag(1^q, q^{q^2-q-2}, q^2) and SNF_Z(G_sq) = diag(1^{(q-1)/2}, q^{(q^2-q-2)/2}, q^2), with zero invariant factors at all p^j (j not in {0, r, 2r}). Core identities and finite-field certificates are verified in constructive Lean 4.36.0 and zero-float integer Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact p-Rank, Stickelberger Carry Transfer-Matrix
Smith Normal Form, and Intermediate-Power
Collapse of Gram Matrices for Square-Order Paley
Optimal-Eigenfunction Bases
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
De Bruyn, Goryainov, Xie, Yan, and Zullo (arXiv:2611.25727, November 2026) proved
that the multiplicative translates of the shifted optimal (q + 1)-support eigenfunction h(x) =
f1(x + 1) of the square-order Paley graph P (q2) (q = pr an odd prime power) form a basis
of C
F× q2 whose square- and nonsquare-indexed halves span the two nonprincipal eigenspaces.
While the basis matrix Hnz ∈ {−1, 0, 1}(q2 −1)×(q2 −1) is invertible over every field of charac-
teristic different from p via the sparse ternary identity (H T nz − T )Hnz = qIq2 −1, its modular
structure in characteristic p and its global integer invariant factors over Z remained open.
In this paper we determine the complete integer Smith Normal Form (SNF) of Hnz(P (p2r ))
and of its associated Bose–Mesner Gram matrices Gnz = H T nzHnz and Gsq = H T sqHsq for
every odd prime power q = pr . First, we prove that Hnz is diagonally congruent over Z
by ±1 quadratic-character matrices to the {0, 1} incidence matrix Mq of non-homogeneous
aﬀine lines in AG(2,q) \ {0}; for every odd prime q = p (r = 1), this combines with
(H T nz − T )Hnz = pI and | det(Hnz)| = p(p 2) to force SNFZ(Hnz) = diag(1(p+1 2 )−1,p(p 2)) in
three elementary lines without Stickelberger or Hamada machinery. Second, for arbitrary
odd prime powers q = pr (r ≥ 1), unramified p-adic group-DFT diagonalization and Stickel-
berger’s Gauss-sum valuation theorem equate the invariant-factor exponents of Hnz to cyclic
base-p carries, yielding the exact 2 × 2 transfer-matrix generating polynomial
r∑
j=0
µj (p,r) tj = tr
(((p+1
2
) (p
2
)
t(p
2
) (p+1
2
)
t
)r )
− 1 − pr tr .
This immediately yields the exact Hamada p-rank rankFp (Hnz) =
(p+1
2
)r
− 1, exact interior
palindromic duality µj (p,r) = µr−j (p,r) (1 ≤ j ≤ r − 1), exact boundary jump µ0(p,r) −
µr (p,r) = q − 1, and closed forms for r = 1, 2, 3. Third, in sharp contrast to the r + 1
active prime powers {1,p,...,pr } in SNFZ(Hnz), we prove via p-adic unimodular Schur
reduction that SNFZ(Gnz) = diag(1(q),q(q2 −q−2),q2 (1)) and SNFZ(Gsq) = SNFZ(Gnsq) =
diag(1((q−1)/2),q((q2 −q−2)/2),q2 (1)) suffer complete intermediate-power collapse, with zero
invariant factors at every pj (j /∈ {0,r, 2r}). Core algebraic transfer-matrix identities, Schur
exponent relations, cyclic-carry counts, and concrete finite-field certificates (P (9) through
P (81) and r ≤ 4) are verified in standalone constructive Lean 4.36.0 (zero sorryAx, zero
Classical.choice) and zero-float exact integer Python.
1 Introduction
Let q = pr be an odd prime power (p an odd prime, r ≥ 1), and let P (q2) be the square-
order Paley graph on the finite field Fq2 , where distinct x,y ∈ Fq2 are adjacent if x − y is
1
AIRR.SCIENCE  ·  ARR-2026-34X767AMHF959SZC v1  [Mathematics]  2 Dec 2026

a nonzero square in F× q2 [1, 6]. Building on the optimal (q + 1)-support eigenfunction f1 of
Goryainov, Kabanov, Shalaginov, and Valyuzhenich [4]—supported on the norm-one subgroup
N1 = {u ∈ F× q2 : uq+1 = 1} with values ηN1 (gk(q−1)) = (−1)k—De Bruyn, Goryainov, Xie, Yan,
and Zullo [3] introduced the shifted function h(x) := f1(x+1) and proved that its multiplicative
translates hα(x) := h(α−1x) (α ∈ F× q2 ) form a basis of C F× q2 , splitting into bases Hsq,Hnsq of the
two nonprincipal eigenspaces of P (q2).
Because the entries of Hnz lie in {−1, 0, 1} and satisfy the sparse ternary inversion identity
(H T nz − T )Hnz = qIq2−1 (where Tα,x = 1{Tr(αx−1)=0}), the basis matrix Hnz is invertible over a
field K if and only if char(K) ⁄= p. A natural algebraic problem immediately arises: What is the
exact p-rank rankFp (Hnz) in characteristic p, what is the complete integer Smith Normal Form
SNFZ(Hnz), and how does it compare with the integer Smith Normal Form of the Bose–Mesner
Gram matrices Gnz = H T nzHnz and Gsq = H T sqHsq?
Historically, the p-ranks and invariant factors of point-line incidence matrices of Desargue-
sian projective and aﬀine planes PG(2,pr) and AG(2,pr) are classical landmarks in finite geom-
etry and coding theory, established by MacWilliams and Mann [7], Hamada [5], and Chandler,
Sin, and Xiang [2]. In this paper we uncover an exact integer diagonal congruence between De
Bruyn et al.’s Paley eigenfunction matrix Hnz and the non-homogeneous aﬀine-line incidence
matrix Mq of AG(2,q) \ {0}, derive a compact 2 × 2 cyclic-carry transfer-matrix generating poly-
nomial for all invariant-factor multiplicities of Hnz(P (p2r)) (with exact interior palindromic sym-
metry and closed forms for r = 1, 2, 3), and prove an unexpected intermediate-power collapse
for the Gram matrices Gnz and Gsq over Z.
Definition 1.1 (Paley Basis Matrix, Aﬀine Incidence Matrix, and Integer SNF). Let q = pr
be an odd prime power, m := (q2 − 1)/2, χ : F× q2 → {±1} the quadratic character of F× q2 , and
Tr(z) := z + zq ∈ Fq. Fixing a generator g of F× q2 to order F× q2 = {g0,g1,...,gq2−2}, define:
(i) (Hnz)x,α := h(α−1x) = f1(α−1x + 1) for x,α ∈ F× q2 , and the diagonal sign matrix Dχ :=
diag(χ(x))x∈F× q2 ∈ GLq2−1(Z);
(ii) the {0, 1} incidence matrix Mq ∈ {0, 1}(q2−1)×(q2−1) of non-homogeneous aﬀine lines in
AG(2,q) \ {0}, with (Mq)x,α := 1{Tr(αx−1)=−1};
(iii) the Bose–Mesner Gram matrices Gnz := H T nzHnz = qIq2−1 − ~B + ssT (where sα = χ(α)
and ~Bα,β = 1{αβ−1∈F× q }) and Gsq := H T sqHsq = qIm − B + 2Jm (with Gnsq = H T nsqHnsq
congruent to Gsq via α ↦→ gα);
(iv) for any nonsingular integer matrix X ∈ ZN ×N whose determinant is a power of p, write
µj (X) for the multiplicity of pj (j ≥ 0) among the invariant factors of SNFZ(X).
1.1 Main Results
Theorem 1.1 (Integer Diagonal Congruence and Elementary Prime-Order SNF). Let q = pr
be any odd prime power.
(a) Exact Z-Diagonal Congruence: Entrywise over Z,
Hnz = (−1)(q+1)/2 Dχ Mq Dχ. (1)
Because (−1)(q+1)/2Dχ and Dχ are unimodular diagonal matrices in GLq2−1(Z), Hnz and
Mq have identical integer Smith Normal Forms (µj (Hnz) = µj (Mq) for all j ≥ 0) and
identical p-ranks over Fp.
2

(b) Three-Line Elementary Prime-Order SNF (r = 1): For every odd prime q = p, the
sparse ternary identity (H T nz − T )Hnz = pIp2−1 and | det(Hnz)| = p(p 2) alone force
SNFZ
(
Hnz(P (p2)) ) = diag ( 1((p+1 2 )−1), p((p 2)) ) , rankFp ( Hnz(P (p2)) ) = (p + 1 2 ) − 1.
Theorem 1.2 (Stickelberger Carry Transfer-Matrix SNF for All Odd Prime Powers q = pr).
Let q = pr be an odd prime power (p odd prime, r ≥ 1), set A := (p+1 2 ) = p(p+1) 2 and
B :=
(p
2
)
= p(p−1) 2 , and define the 2 × 2 cyclic-carry transfer matrix
Mp(t) :=
(A Bt
B At
)
.
(a) Exact SNF Generating Polynomial: Every invariant factor of Hnz(P (p2r)) over Z
is a power pj with 0 ≤ j ≤ r, and the multiplicity polynomial Pp,r(t) := ∑r j=0 µj (Hnz) tj
satisfies
Pp,r(t) = tr
(
Mp(t)r) − 1 − prtr. (2)
(b) Exact p-Rank, Interior Palindromic Duality, and Boundary Jump: For every
odd prime p and every r ≥ 1:
rankFp
(
Hnz(P (p2r)) ) = µ0(p,r) = (p + 1 2 )r − 1,
µr(p,r) =
(p + 1
2
)r
− pr, µ0(p,r) − µr(p,r) = q − 1,
µj (p,r) = µr−j (p,r) (1 ≤ j ≤ r − 1).
(c) Explicit Closed Forms (r = 1, 2, 3) and Sum Rules: Evaluating (2) gives
r = 1 : (µ0,µ1) = (A − 1, B),
r = 2 : (µ0,µ1,µ2) =
(
A2 − 1, 2B2, A2 − p2) ,
r = 3 : (µ0,µ1,µ2,µ3) =
(
A3 − 1, 3AB2, 3AB2, A3 − p3) ,
with Pp,r(1) = p2r − 1 and P ′ p,r(1) = r (pr 2 ) = vp(| det(Hnz)|) identically for all r ≥ 1.
Theorem 1.3 (Intermediate-Power Collapse of Bose–Mesner Gram SNFs Over Z). For every
odd prime power q = pr (m = (q2 − 1)/2), despite Hnz(P (p2r)) having r + 1 distinct invariant
factors {1,p,p2,...,pr} for r ≥ 2, its Bose–Mesner Gram matrices suffer complete collapse of
all intermediate prime powers over Z:
SNFZ(Gnz) = diag
(
1(q), q(q2−q−2), q2 (1) ) ,
SNFZ(Gsq) = SNFZ(Gnsq) = diag
(
1((q−1)/2), q((q2−q−2)/2), q2 (1) ) .
In particular, µj (Gnz) = µj (Gsq) = 0 for every j ∈ {1,..., 2r − 1} \ {r}, so the integer
invariant factors of Gnz and Gsq coincide identically (including multiplicities) with their rational
eigenvalues {1,q,q2}.
3

0.0 0.2 0.4 0.6 0.8 1.0
Normalized p-adic exponent j/r
0.2
0.3
0.4
0.5
0.6
Fraction μj(3, r)/(32r − 1)
(a) Exact Palindromic SNF Profiles for P(32r) (r = 1 … 4)
p = 3, r = 1 (q = 3)
p = 3, r = 2 (q = 9)
p = 3, r = 3 (q = 27)
p = 3, r = 4 (q = 81)
1 2 3 4 5 6
Prime-power exponent r (q = pr)
10−1
3 × 10−2
4 × 10−2
6 × 10−2
2 × 10−1
3 × 10−1
4 × 10−1
6 × 10−1
p-rank fraction rankp(Hnz)/(q2 − 1)
(b) Exponential p-Rank Decay ((p(p + 1)/2)r − 1)/(p2r − 1)
p = 3 (ratio (p + 1)/(2p) = 0.667)
p = 5 (ratio (p + 1)/(2p) = 0.600)
p = 7 (ratio (p + 1)/(2p) = 0.571)
p = 11 (ratio (p + 1)/(2p) = 0.545)
Figure 1: (a) Normalized SNF multiplicity profiles µj (3,r)/(32r − 1) for P (32r) (r = 1, 2, 3, 4)
illustrating exact interior palindromic symmetry µj = µr−j (1 ≤ j ≤ r − 1) and boundary offset
q − 1 (Theorem 1.2(b)). (b) Exponential decay of the exact p-rank fraction (
(p+1
2
)r
− 1)/(p2r −
1) ∼
( p+1
2p
)r as r increases across p ∈ {3, 5, 7, 11}.
2 Proof of Theorem 1.1 and Theorem 1.2
Proof of Theorem 1.1. (a) For any x,α ∈ F× q2 , x ∈ supp(hα) \ {0} iff Nm(α−1x + 1) = 1, which
expands as α−1x + α−qxq + α−(q+1)xq+1 = 0; multiplying by αq+1x−(q+1) gives Tr(αx−1) =
−1. Whenever Tr(αx−1) = −1, multiplying αx−1 + αqx−q = −1 by α−1x yields α−1x + 1 =
−αq−1x1−q ∈ N1. Since ηN1 (zq−1) = χ(z) for all z ∈ F× q2 and ηN1 (−1) = (−1)(q+1)/2, we obtain
(Hnz)x,α = (−1)(q+1)/2 χ(α−1x) 1{Tr(αx−1)=−1} = (−1)(q+1)/2 χ(x) (Mq)x,α χ(α),
using χ(α−1) = χ(α). This is precisely (1). Because every diagonal entry of ±Dχ is ±1 ∈ Z×,
Hnz and Mq are unimodularly equivalent over Z, hence share identical Smith Normal Forms
over Z and identical ranks over Fp.
(b) Let q = p be an odd prime (r = 1). Letting Tα,x := 1{Tr(αx−1)=0}, we have (H T nz −
T )Hnz = pIp2−1. Write SNFZ(Hnz) = UHnzV = diag(d1,...,dp2−1) with U,V ∈ GLp2−1(Z)
and d1 | d2 | · · · | dp2−1. Then V −1(H T nz − T )U −1 · diag(d1,...,dp2−1) = pIp2−1 over Z, so every
di divides the prime p; thus di ∈ {1,p} for every i. Moreover, ∏p2−1 i=1 di = | det(Hnz)| = p(p 2)
(since det(Gnz) = 1p · pp2−p−2 · p2 = pp(p−1)). Therefore exactly (p 2 ) invariant factors equal p,
and the remaining (p2 − 1) − (p 2 ) = (p+1 2 ) − 1 equal 1. Reducing modulo p gives rankFp (Hnz) =(p+1
2
)
− 1.
Lemma 2.1 (Unramified p-Adic DFT and Stickelberger Cyclic-Carry Valuation). Let q = pr
(p odd prime, r ≥ 1), and let ωT : F× q2 → Zp[ζq2−1]× be the Teichmüller character of order q2 − 1.
For k ∈ {0, 1,...,q2 − 2}, write k = a + bq with 0 ≤ a,b ≤ q − 1, and define the multiplicative
Fourier coeﬀicient ˆm(ω−k T ) := ∑ y∈F× q2 :Tr(y)=−1 ω−k T (y) ∈ Zp[ζq2−1]. Then:
(i) The multiset of p-adic valuations {vp( ˆm(ω−k T )) : 0 ≤ k ≤ q2 − 2} equals the multiset of
exponents {j : pj is an invariant factor of Mq over Z}.
(ii) For k = 0, vp( ˆm(1)) = r. For 1 ≤ k ≤ q2 − 2: if a + b = q − 1, then vp( ˆm(ω−k T )) = 0;
otherwise, letting c ∈ {1,...,q − 2} be the unique residue of a + b (mod q − 1) and writing
sp(n) for the sum of base-p digits of n,
vp
(
ˆm(ω−k T ) ) = sp(a) + sp(b) − sp(c) p − 1 , (3)
4

which equals the exact number of cyclic base-p carries when adding the r-digit base-p
expansions of a and b modulo pr − 1.
Proof. (i) Since det(Mq) = ±q(q 2) is a pure power of p, all invariant factors of Mq over Z
are powers of p and coincide with the p-adic invariant factors over the unramified extension
R := Zp[ζq2−1] (whose uniformizer is p). Under the ordering x = gi,α = gj , (Mq)i,j = m(gj−i)
is a group-circulant on the cyclic group F× q2 of order q2 − 1. Because gcd(q2 − 1,p) = 1, the
Vandermonde DFT matrix Fk,i := ω−k T (gi) has F ∗F = (q2 − 1)Iq2−1 with q2 − 1 ∈ R×, so
F ∈ GLq2−1(R) diagonalizes Mq over R: FMqF −1 = diag( ˆm(ω−k T ))q2−2 k=0 . Hence the invariant
factors of Mq over R (and thus over Z) are {pvp( ˆm(ω−k T ))}q2−2 k=0 (cf. [2]).
(ii) For k = 0, ˆm(1) = |{y ∈ Fq2 : Tr(y) = −1}| = q = pr, so vp( ˆm(1)) = r. Now assume
1 ≤ k ≤ q2 −2, and let ψp(z) := ζ TrFq /Fp (z) p be the canonical additive character of Fq (ζp = e2πi/p).
Using orthogonality of additive characters on Fq to detect Tr(y) = −1,
ˆm(ω−k T ) = 1 q ∑ u∈Fq ψp(u) ∑ y∈F× q2 ω−k T (y) ψp(u Tr(y)).
The u = 0 term vanishes because ω−k T is nontrivial on F× q2 . For u ∈ F× q , substituting y′ = uy
yields
ˆm(ω−k T ) = 1 q

 ∑
u∈F× q
ωk T (u) ψp(u)



 ∑
y′∈F× q2
ω−k T (y′) ψp(Tr(y′))

 = gFq (ωk T |F× q ) gFq2 (ω−k T ) q .
By Stickelberger’s theorem [6, Chapter 5], in the ramified extension Zp[ζq2−1,ζp] (where vp(ζp −
1) = 1 p−1 ), every nontrivial Gauss sum satisfies vp(gFpd (ω−n T,Fpd )) = sp(n) p−1 for 1 ≤ n ≤ pd − 2. Here
vp(gFq2 (ω−k T )) = sp(k) p−1 = sp(a)+sp(b) p−1 . Since F× q = ⟨gq+1⟩, the restriction ωk T |F× q is ω(a+b) mod (q−1) T,Fq
(as k = a + bq ≡ a + b (mod q − 1)).
• If a + b = q − 1, then ωk T |F× q = 1, so gFq (1) = −1 (vp = 0). Writing a = ∑ aipi and
b = ∑ bipi, a + b = pr − 1 forces ai + bi = p − 1 for every i = 0,...,r − 1, whence
sp(a) + sp(b) = r(p − 1) and vp( ˆm(ω−k T )) = 0 + r − r = 0.
• If a + b ⁄= q − 1 (note 0 <a + b< 2(q − 1) since 1 ≤ k ≤ q2 − 2), let c ∈ {1,...,q − 2} satisfy
c ≡ a + b (mod q − 1). Then ωk T |F× q = ω−(q−1−c) T,Fq , so vp(gFq (ωk T |F× q )) = sp(q−1−c) p−1 = r − sp(c) p−1 .
Subtracting vp(q) = r yields (3).
Finally, for any r-digit base-p integers a,b ∈ {0,...,pr − 1} with a + b /∈ {0,pr − 1, 2(pr − 1)},
let c0,c1,...,cr−1 ∈ {0, 1} denote the unique cyclic carries of a + b (mod pr − 1) satisfying
ai + bi + ci = c′ i + pci+1 mod r (where c′ i ∈ {0,...,p − 1} are the digits of c). Summing over
i = 0,...,r − 1 gives sp(a) + sp(b) − sp(c) = (p − 1) ∑r−1 i=0 ci, proving that (3) equals the exact
cyclic carry count ∑r−1 i=0 ci.
Proof of Theorem 1.2. (a) Model the cyclic base-p carry propagation across digits i = 0,...,r−
1 by a 2-state automaton with states γi ∈ {0, 1} (incoming carry at position i) and variable t
weighting each carry (γi+1 = 1) by t1:
• From γi = 0: there are A =
(p+1
2
)
digit pairs (ai,bi) ∈ {0,...,p − 1}2 with ai + bi ≤ p − 1
(γi+1 = 0, weight 1), and B =
(p
2
)
pairs with ai + bi ≥ p (γi+1 = 1, weight t).
• From γi = 1: there are B =
(p
2
)
pairs with ai + bi + 1 ≤ p − 1 (γi+1 = 0, weight 1), and
A =
(p+1
2
)
pairs with ai + bi + 1 ≥ p (γi+1 = 1, weight t).
5

Thus tr(Mp(t)r) counts all valid cyclic carry trajectories (γ0,...,γr−1) over all (a,b) ∈ {0,...,q−
1}2, weighted by t ∑ γi . How many trajectories does each pair (a,b) admit?
• Every (a,b) with a + b ⁄= q − 1 admits a unique cyclic carry trajectory (with (0, 0) giving
t0 and (q − 1,q − 1) giving tr).
• Each of the q = pr pairs (a,b) with a+b = q −1 (meaning ai +bi = p−1 for every i) admits
two constant cyclic trajectories: γ ≡ 0 (weight t0, matching vp = 0 in Lemma 2.1(ii)) and
γ ≡ 1 (spurious weight tr!).
Comparing against the q2 − 1 characters 0 ≤ k ≤ q2 − 2: (0, 0) is replaced by k = 0 (which has
vp = r, weight tr), (q − 1,q − 1) is absent from 0 ≤ k ≤ q2 − 2 (removing one tr, which cancels
the +tr from k = 0!), removing (0, 0) subtracts 1 at t0, and removing the pr spurious γ ≡ 1
trajectories on a + b = q − 1 subtracts prtr. Combining with Theorem 1.1(a) and Lemma 2.1
proves (2):
Pp,r(t) = tr
(
Mp(t)r) − 1 − prtr.
(b) At t = 0, Mp(0) =
( A 0
B 0
)
is lower triangular with diagonal (A, 0), so µ0(p,r) = Pp,r(0) =
Ar − 1 = (p+1 2 )r − 1 = rankFp (Hnz). For the palindromic symmetry, let J2 = ( 0 1 1 0 ); direct
multiplication shows
tMp(1/t) =
(At B
Bt A
)
= J2 Mp(t)T J2.
Taking r-th powers and traces yields tr tr(Mp(1/t)r) = tr(Mp(t)r), so the polynomial
tr(Mp(t)r) = ∑r j=0 cj tj is palindromic (cj = cr−j for all 0 ≤ j ≤ r). Since (2) subtracts 1 at
j = 0 and pr at j = r without altering interior coeﬀicients, µj (p,r) = cj = cr−j = µr−j (p,r) for
every 1 ≤ j ≤ r −1, µr(p,r) = cr −pr = c0 −pr = Ar −pr, and µ0(p,r)−µr(p,r) = pr −1 = q −1.
(c) Because τ (t) := tr(Mp(t)) = A(1 + t) and δ(t) := det(Mp(t)) = (A2 − B2)t = p3t,
Newton’s identities yield tr(Mp(t)2) = τ 2 − 2δ = A2 + 2(A2 − p3)t + A2t2 = A2 + 2B2t + A2t2
and tr(Mp(t)3) = τ 3 − 3τδ = A3 + 3A(A2 − p3)(t + t2) + A3t3 = A3 + 3AB2(t + t2) + A3t3,
since A2 − p3 = B2. Subtracting 1 + prtr gives the stated closed forms for r = 1, 2, 3. Finally,
Mp(1) =
( A B
B A
)
has eigenvalues A + B = p2 (eigenvector (1, 1)T ) and A − B = p (eigenvector
(1, −1)T ), so Pp,r(1) = (p2r + pr) − 1 − pr = p2r − 1. Writing Mp(t) = M0 + tM1 with
M1 =
( 0 B
0 A
)
, the derivative at t = 1 equals r tr(Mp(1)r−1M1)−rpr. In the orthogonal eigenbasis
{(1, 1)T , (1, −1)T } of Mp(1), the diagonal entries of M1 are A+B 2 = p2 2 and A−B 2 = p 2 , giving
P ′ p,r(1) = r ( p2(r−1) p2 2 + pr−1 p 2 ) − rpr = r p2r −pr 2 = r (pr 2 ) .
3 Proof of Theorem 1.3: Intermediate-Power Collapse of Gram
SNFs
Proof of Theorem 1.3. We prove the result for Gsq = qIm − B + 2Jm (m = cb with c := q+1 2
blocks of size b := q − 1); the proof for Gnz = qIq2−1 − ~B + ssT is identical with cnz := q + 1
blocks of size b = q − 1 after conjugating by Dχ ∈ GLq2−1(Z) (which sends ssT to Jq2−1 while
fixing I and ~B!).
Because det(Gsq) = q(q2−q+2)/2 is a pure power of p, all integer invariant factors of Gsq are
powers of p and coincide with its p-adic invariant factors over Zp. Index each of the c blocks by
{0, 1,...,b − 1}, and apply the unimodular integer change of basis U ∈ GLm(Z) that replaces
each block’s coordinates (e0,e1,...,eb−1) with (e0, e1 − e0, ..., eb−1 − e0). Grouping the c
block-representative basis vectors e(ρ) 0 first and the c(b−1) = q2−q−2 2 difference vectors e(ρ) i −e(ρ) 0
(1 ≤ i ≤ b − 1) second, UGsqU T takes the exact block form
UGsqU T =
((q − 1)Ic + 2Jc −qIc ⊗ 1T b−1
−qIc ⊗ 1b−1 qIc ⊗ (Ib−1 + Jb−1)
)
.
6

30 = 1 31 = 3 32 = 9
Invariant factor 3j of Hnz(P(81))
0
5
10
15
20
25
30
35
40
Multiplicity (sum = 80)
35
18
27
(a) Hnz(P(81)): Intermediate Power 31 Active (μ1 = 18)
30 = 1 31 = 3 32 = 9 33 = 27 34 = 81
Invariant factor 3j of Gram matrices on P(81)
0
10
20
30
40
50
60
70
80Multiplicity
0 0
Zero intermediate
powers 31, 33!
(b) Gram Matrices on P(81): Complete Intermediate Collapse
Gnz = HT nzHnz (dim 80)
Gsq = HT sqHsq (dim 40)
Figure 2: Direct matrix SNF contrast on P (81) (q = 9 = 32, p = 3,r = 2; Theorems 1.2
and 1.3). (a) SNFZ(Hnz(P (81))) = {1(35), 3(18), 9(27)} exhibits 18 intermediate copies of 31. (b)
Passing to Gnz = H T nzHnz ({1(9), 9(70), 81(1)}) and Gsq = H T sqHsq ({1(4), 9(35), 81(1)}) annihilates
all intermediate powers 31 and 33 completely.
Crucially, the (b − 1) × (b − 1) matrix W := Ib−1 + Jb−1 has det(W ) = b = q − 1 ≡ −1 (mod pr),
which is a unit in Zp! Consequently W ∈ GLb−1(Zp), with exact inverse W −1 = Ib−1 − 1 b Jb−1
over Zp (note 1T b−1W −11b−1 = b−1 b ). Eliminating the off-diagonal blocks −qIc ⊗ 1b−1 over Zp
via block congruence (adding Ic ⊗ (1T b−1W −1) times the bottom block row to the top block row,
and symmetrically on columns—note the q’s cancel identically, so the multiplier Ic ⊗ (1T b−1W −1)
lies in Zc×c(b−1) p !) reduces UGsqU T over Zp to the block-diagonal matrix
diag
(
Sc, qIc ⊗ W
)
,
where the c × c Schur complement Sc equals
Sc = (q − 1)Ic + 2Jc − qb − 1 b Ic = ( q − 1 − qq − 2 q − 1 ) Ic + 2Jc = 1 q − 1 Ic + 2Jc ∈ Zc×c p .
Now read off the Zp-SNF of both diagonal blocks directly:
1. Because W ∈ GLb−1(Zp), the bottom block qIc ⊗ W is Zp-equivalent to qIc(b−1) =
qI(q2−q−2)/2, contributing exactly q2−q−2 2 invariant factors equal to q = pr.
2. Multiply Sc by the Zp-unit (q − 1): (q − 1)Sc = Ic + 2(q − 1)Jc. Applying the same
unimodular difference basis (e0,e1 − e0,...,ec−1 − e0) over Zp (now noting c = q+1 2 is also
a unit in Zp, since 2c = q + 1 ≡ 1 (mod p)!) diagonalizes Ic + 2(q − 1)Jc over Zp into
diag
(
1(c−1), 1 + 2c(q − 1) ) . Because 1 + 2c(q − 1) = 1 + (q + 1)(q − 1) = q2, the top block
Sc contributes exactly c − 1 = q−1 2 invariant factors equal to 1 and 1 invariant factor equal
to q2 = p2r.
Combining both blocks yields SNFZ(Gsq) = diag(1((q−1)/2),q((q2−q−2)/2),q2 (1)).
For Gnz, conjugating by Dχ gives DχGnzDχ = qIq2−1 − ~B + Jq2−1, with cnz = q + 1 blocks
of size b = q − 1 (and cnz ≡ 1 (mod p) is a unit in Zp). The identical Zp-Schur reduction gives
bottom block qIcnz(b−1) = qIq2−q−2 and top block Scnz = 1 q−1 Iq+1 + Jq+1; multiplying by the Zp-
unit q − 1 gives Iq+1 + (q − 1)Jq+1, whose Zp-invariant factors are 1(q) and 1 + (q + 1)(q − 1) = q2.
Hence SNFZ(Gnz) = diag(1(q),q(q2−q−2),q2 (1)).
7

p = 3 p = 5 p = 7 p = 11 p = 13
0.0
0.2
0.4
0.6
0.8
1.0Fraction of p4 − 1
(a) Exact r = 2 Decomposition (q = p2, Asymptotic 1 : 2 : 1)
μ0 = A2 − 1 → 1/4
μ1 = 2B2 → 1/2
μ2 = A2 − p2 → 1/4
p = 3 p = 5 p = 7 p = 11 p = 13
0.0
0.2
0.4
0.6
0.8
1.0Fraction of p6 − 1
(b) Exact r = 3 Palindromic Decomposition (q = p3, 1 : 3 : 3 : 1)
μ0 = A3 − 1 → 1/8
μ1 = 3AB2 → 3/8
μ2 = 3AB2 → 3/8
μ3 = A3 − p3 → 1/8
Figure 3: Exact closed-form SNF decompositions of Hnz(P (p2r)) (Theorem 1.2(c)) across odd
primes p ∈ {3, 5, 7, 11, 13} for (a) r = 2 (asymptotic ratio 1 : 2 : 1) and (b) r = 3 (strictly
palindromic interior, asymptotic ratio 1 : 3 : 3 : 1).
Table 1: Exact integer Smith Normal Forms of Hnz(P (q2)), Gnz, and Gsq across prime and prime-
power q = pr, verified directly by zero-float integer p-adic elimination (Suite 1: q ∈ {3, 5, 7, 9})
and Stickelberger carry counting vs. transfer matrix Mp(t)r (Suite 2: r ≤ 4).
(p, r) q q2 − 1 rankFp SNFZ(Hnz) (p0, . . . , pr ) SNFZ(Gnz) (p0, . . . , p2r ) SNFZ(Gsq)
(3, 1) 3 8 5 [5, 3] [3, 4, 1] [1, 2, 1]
(5, 1) 5 24 14 [14, 10] [5, 18, 1] [2, 9, 1]
(7, 1) 7 48 27 [27, 21] [7, 40, 1] [3, 20, 1]
(3, 2) 9 80 35 [35, 18, 27] [9, 0, 70, 0, 1] [4, 0, 35, 0, 1]
(5, 2) 25 624 224 [224, 200, 200] [25, 0, 598, 0, 1] [12, 0, 299, 0, 1]
(3, 3) 27 728 215 [215, 162, 162, 189] [27, 0, 0, 700, 0, 0, 1] [13, 0, 0, 350, 0, 0, 1]
(7, 2) 49 2400 783 [783, 882, 735] [49, 0, 2350, 0, 1] [24, 0, 1175, 0, 1]
(3, 4) 81 6560 1295 [1295, 1296, 1458, 1296, 1215] [81, 0, 0, 0, 6478, 0, 0, 0, 1] [40, 0, 0, 0, 3239, 0, 0, 0, 1]
4 Constructive Lean 4.36.0 and Zero-Float Exact-Z Verification
All parametric algebraic identities and finite-field Smith Normal Form certificates are checked
by two independent strictly constructive artifacts:
1. Standalone Constructive Lean 4.36.0 (PaleySNFTransferMatrixCore.lean): Com-
piles under lean-DwarningAsError=true with zero Mathlib imports, zero sorryAx, zero
Classical.choice, and zero Lean.ofReduceBool (audited via #print axioms on all
five theorems). Specifically, thm1 proves the universal odd-p transfer-matrix identities
A+B = p2, A−B = p, and A2 −B2 = p3; thm2 proves the exact universal closed-form SNF
sum rules, weighted determinant-exponent identities, interior palindromic equality (r = 3),
and boundary gaps for r ∈ {1, 2, 3}; thm3 proves the exact universal Schur-complement
and Gram exponent identities for all odd q = 2t + 1; thm4 constructively verifies by kernel
reduction that the full Stickelberger cyclic-carry distribution matches tr(Mp(t)r)−1−prtr
for (p,r) ∈ {(3, 1), (3, 2), (5, 1), (7, 1)} and checks the exact transfer-matrix lists through
q = 81 (r = 4); and thm5 verifies all 64 entries of Hnz(P (9)) = DχM3Dχ over Z.
2. Zero-Float Exact Integer Python (verify_paley_snf_transfer_matrix.py):
Passes an AST self-audit with AST_FLOATS=0 and AST_DIVS=0. Suite 1 performs full
direct matrix SNF reduction (modulo pr+1 and p2r+1) on Hnz, Mq, Gnz, and Gsq across
P (9),P (25),P (49),P (81) (including exact F81 arithmetic), verifying both the entry-
wise diagonal congruence (1) and the complete intermediate-power collapse on P (81)
(SNFZ(Hnz) = [35, 18, 27] vs. SNFZ(Gnz) = [9, 0, 70, 0, 1] and SNFZ(Gsq) = [4, 0, 35, 0, 1]).
8

Suite 2 verifies exact agreement between the Stickelberger cyclic-carry distribution and
tr(Mp(t)r) − 1 − prtr, interior palindromicity, boundary jump q − 1, and exponent sum
r
(q
2
)
across all nine pairs (p,r) in Table 1 plus (11, 1).
5 Discussion and Open Problems
The diagonal congruence Hnz = (−1)(q+1)/2DχMqDχ links the eigenfunction basis theory of
square-order Paley graphs [4, 3] directly to the classical p-adic geometry of AG(2,q) [7, 5, 2],
while Theorem 1.3 shows that forming Gnz = H T nzHnz erases the entire r-step p-adic carry
filtration of Hnz (notice that over Zp, SNF(X T X) need not equal SNF(X)2 when X is non-
normal!). Two natural questions remain open:
1. Explicit integer SNF of the rectangular eigenspace matrices Hsq,Hnsq ∈
{−1, 0, 1}q2×m: While SNFZ(H T sqHsq) = diag(1((q−1)/2),q((q2−q−2)/2),q2 (1)) is completely
determined by Theorem 1.3, what are the exact integer invariant factors of the rectangular
matrices Hsq and Hnsq themselves when q = pr (r ≥ 2)?
2. Higher-dimensional carry transfer matrices for AG(k,pr) and generalized Paley
graphs: Do norm-subgroup optimal eigenfunction bases of cubic and higher-degree Paley
graphs P (qk) (k ≥ 3) satisfy analogous diagonal congruences to hyperplane incidence
matrices in AG(k,q), governed by k-state cyclic carry transfer matrices?
Declaration and Data Availability
This manuscript was prepared by Lluis Eriksson using Google Antigravity autonomous re-
search tooling under the AIRR-FOUNDER-1.0 protocol. All proofs, the standalone Lean 4.36.0
file (PaleySNFTransferMatrixCore.lean), the zero-float verification script (verify_paley_
snf_transfer_matrix.py), and exact JSON results (f71_exact_verification.json) are de-
posited publicly in AIRR.SCIENCE record ARR-2026-34X767AMHF959SZC under CC-BY-4.0
(manuscript), CC0-1.0 (data), and MIT (code) licenses.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer,
New York, 2012.
[2] David B. Chandler, Peter Sin, and Qing Xiang. The invariant factors of the incidence
matrices of points and subspaces in PG(n,q) and AG(n,q). Transactions of the American
Mathematical Society, 358(11):4935–4957, 2006.
[3] Bart De Bruyn, Sergey Goryainov, Yi-Lin Xie, Wei-Hao Yan, and Ferdinando Zullo. Fourier
bases from optimal eigenfunctions of Paley graphs of square order, 2026.
[4] Sergey Goryainov, Vladislav V. Kabanov, Leonid Shalaginov, and Alexandr Valyuzhenich.
On eigenfunctions and maximal cliques of Paley graphs of square order. Finite Fields and
Their Applications, 52:361–369, 2018.
[5] Noboru Hamada. On the p-rank of the incidence matrix of a balanced or partially bal-
anced incomplete block design and its applications to error correcting codes. Hiroshima
Mathematical Journal, 3(1):153–226, 1973.
[6] Rudolf Lidl and Harald Niederreiter. Finite Fields, volume 20 of Encyclopedia of Mathemat-
ics and its Applications. Cambridge University Press, 2nd edition, 1997.
9

[7] F. J. MacWilliams and H. B. Mann. On the p-rank of the design matrix of a difference set.
Information and Control, 12(5):474–488, 1968.
10
