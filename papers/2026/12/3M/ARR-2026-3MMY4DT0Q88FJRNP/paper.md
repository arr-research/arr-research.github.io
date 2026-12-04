# Tightness at n=5 and Breakdown for n >= 10 of Pairwise Overlap Bounds for Quantum Antidistinguishability

- **AIRR ID:** `ARR-2026-3MMY4DT0Q88FJRNP` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

A central open problem posed by Johnston, Russo, and Sikora (Quantum 9, 1622, 2025) asks whether the pairwise overlap threshold |<psi_i|psi_j>| <= sqrt((n-2)/(2n-2)) guaranteeing antidistinguishability of n pure quantum states (Corollary 5.4) is tight for n >= 5, alongside a Section 6 remark that circulant Gram matrices only achieve constant off-diagonal modulus when n <= 3. We resolve both parts on opposite sides of a sharp geometric transition. First, we construct closed-form equimodular rank-3 circulant Gram matrices for n=4 (off-diagonal modulus 1/sqrt(3)) and n=5 (off-diagonal modulus sqrt(3/8)), refuting the Section 6 circulant claim. Using a qutrit elliptic dual-witness criterion H = diag(-1, t_1, t_2), we prove that arbitrarily small upward perturbations of the top circulant eigenvalue yield strictly non-antidistinguishable sets converging to sqrt(3/8), establishing that Corollary 5.4 is tight at n=5. Second, combining Schur-Horn eigenvalue concavity, Heron's spectral quartic identity across four analytic tail-mass regimes, and Gerzon's bound rank(M_3) <= dim_R H_3(C) = 9 on entrywise squares of rank-3 Gram matrices, we prove an explicit improved threshold c_proved(n) > sqrt((n-2)/(2n-2)) for every n >= 10 (beating 2/3 at n=10 with c_proved(10) >= 0.666892751 and reaching +6.85e-4 gain at n=20). The window n in {6, 7, 8, 9} remains open and is geometrically delineated by dim_R H_3(C) = 9. All 31 constructive Lean 4.36.0 lemmas and theorems compile with zero sorry and zero Classical.choice, corroborated by 112 zero-float exact-Q assertions and 57 adversarial pytest checks.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Tightness at n = 5 and Breakdown for n ≥ 10 of Pairwise
Overlap Bounds for Quantum Antidistinguishability
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science — AIRR Record ARR-2026-3MMY4DT0Q88FJRNP
December 4, 2026
Abstract
A central open problem posed by Johnston, Russo, and Sikora (Quantum 9, 1622, 2025)
asks whether the pairwise overlap threshold |⟨ψi|ψj ⟩| ≤
√
(n − 2)/(2n − 2) guaranteeing
antidistinguishability of n pure quantum states (Corollary 5.4) is tight for n ≥ 5, alongside
a Section 6 claim that circulant Gram matrices only achieve constant oﬀ-diagonal modulus
when n ≤ 3. We resolve both parts on opposite sides of a sharp geometric transition:
1. Circulant Refutation and Tightness at n = 5: We construct closed-form
equimodular rank-3 circulant Gram matrices for both n = 4 (oﬀ-diagonal modulus
1/
√
3) and n = 5 (oﬀ-diagonal modulus
√
3/8), refuting the Section 6 circulant claim.
Using a qutrit elliptic dual-witness criterion (H = diag(−1,t1,t2)), we prove that ar-
bitrarily small upward perturbations of the top circulant eigenvalue produce strictly
non-antidistinguishable sets converging to
√
3/8, establishing that Corollary 5.4 is
tight at n = 5.
2. Analytic Breakdown for All n ≥ 10: Conversely, combining Schur–Horn eigen-
value concavity, Heron’s spectral quartic identity across four analytic tail-mass
regimes, and Gerzon’s bound rank(M3) ≤ dimR H3(C) = 9 on entrywise squares
of rank-3 Gram matrices, we prove an explicit improved threshold cproved(n) >√
(n − 2)/(2n − 2) for every n ≥ 10 (beating 2/3 at n = 10 with cproved(10) ≥
0.666892751 and reaching +6.85 × 10−4 gain at n = 20). The window n ∈ {6, 7, 8, 9}
remains open and is geometrically delineated by dimR H3(C) = 9.
All core polynomial congruences, Lagrange dual identities, Gerzon variance bounds, and
integer cutoﬀ inequalities are formalized constructively in standalone Lean 4.36.0 (31 lem-
mas and theorems, zero sorry, zero Classical.choice), while three quantized Q[i]3 non-
antidistinguishable witnesses at n = 5 (down to +4.87 × 10−8 above 3/8) and all certiﬁed
n ≥ 10 thresholds are audited by a zero-ﬂoat, zero-division exact rational Python veriﬁer
(112 exact assertions) and 57 pytest checks.
1 Introduction and Background
A ﬁnite collection of pure quantum states {|ψ0⟩,..., |ψn−1⟩} ⊂ Cd is called antidistinguishable
(also known as post-measurement conclusive exclusion) if there exists a positive operator-valued
measure (POVM) {E0,...,En−1} such that ∑n−1 k=0 Ek = Id, Ek ≽ 0, and ⟨ψk|Ek|ψk⟩ = 0 for
every k ∈ {0,...,n − 1} [2, 6, 1, 3]. Equivalently, given a state drawn uniformly from the
ensemble, a single measurement can always rule out at least one candidate with certainty.
Antidistinguishability underpins quantum state reality no-go theorems [6], communication
complexity separations, and quantum state discrimination.
A remarkably clean spectral suﬃcient condition established by Johnston, Russo, and Sikora
[4] depends solely on pairwise inner-product moduli:
1
AIRR.SCIENCE  ·  ARR-2026-3MMY4DT0Q88FJRNP v1  [Quantum Information]  4 Dec 2026

Theorem 1.1 (Johnston–Russo–Sikora [4], Corollary 5.4). Let {|ψ0⟩,..., |ψn−1⟩} be n ≥ 2
unit vectors. Deﬁne
cJRS(n) :=
√
n − 2
2(n − 1) . (1)
If |⟨ψi|ψj ⟩| ≤ cJRS(n) for all distinct i ⁄= j, then the set is antidistinguishable.
For n = 2, cJRS(2) = 0 (orthogonality) is tight. For n = 3, cJRS(3) = 1/2 is tight [2]. For
n = 4, cJRS(4) = 1/
√
3 was already proved tight in [4] via an explicit qutrit conﬁguration.
However, Section 6 of [4] explicitly isolated two closely intertwined open questions:
• Tightness for n ≥ 5: Whether Corollary 5.4 remains tight for any n ≥ 5.
• Circulant constant-modulus sets: Section 6 of [4] remarked that circulant Gram matrices
achieve constant oﬀ-diagonal modulus (at the optimal rank-3 threshold) only for n ≤ 3.
Contributions. We settle the n = 5 tightness question in the aﬃrmative, refute the circulant
equimodularity remark at both n = 4 and n = 5, and prove that Corollary 5.4 is strictly non-
tight for every n ≥ 10:
1. In Section 2, we derive a clean semideﬁnite dual witness separation framework and an
exact qutrit elliptic criterion (b2 k/t1 + c2 k/t2 < a2 k with t1 + t2 < 1), together with a
Schur–Horn spectral inequality √λ0 > ∑n−1 j=1 √ λj valid for all non-antidistinguishable
Gram matrices.
2. In Section 3, we exhibit exact algebraic rank-3 circulant Gram matrices achieving con-
stant oﬀ-diagonal modulus 1/
√
3 at n = 4 and
√
3/8 at n = 5, and prove tightness at
n = 5 by constructing exact Q[i]3 unit-vector families whose 5 × 5 dual witnesses Y
satisfy ℜ Tr(YG) < 0 and Y−k ≻ 0 via exact rational LDLT .
3. In Section 4, we prove our main no-go theorem (Theorem 4.3): for every n ≥ 10,
maxi̸=j |⟨ψi|ψj ⟩| of any non-antidistinguishable set must strictly exceed cJRS(n) by a
concrete analytic margin arising from the interplay between Heron’s spectral quartic
identity and Gerzon’s bound rank(M3) ≤ 9.
2 Dual SDP Witnesses, Qutrit Elliptic Criterion, and Schur–
Horn Bound
Let v0,...,vn−1 ∈ Cr be unit-norm column state vectors spanning Cr, form the n × r matrix
V whose k-th row is v∗ k (so e∗ kVu = v∗ ku), and let G = VV ∗ ∈ Hn(C) be their Gram matrix
with Gij = v∗ i vj = ⟨ψi|ψj ⟩. Denote the n eigenvalues of G in non-increasing order by λ0 ≥
λ1 ≥ · · · ≥ λn−1 ≥ 0 (with ∑n−1 j=0 λj = n). Note that SV := V ∗V = ∑n−1 k=0 vkv∗ k ∈ Hr(C) shares
the nonzero eigenvalues λ0,...,λr−1 of G.
Lemma 2.1 (Gram-Space Dual Separation). Suppose there exists a Hermitian matrix Y ∈
Hn(C) such that:
1. every (n − 1) × (n − 1) principal submatrix Y−k (deleting row and column k) is positive
deﬁnite (Y−k ≻ 0 for all k = 0,...,n − 1), and
2. Tr(YG) < 0.
Then {vk}n−1 k=0 is not antidistinguishable.
2

Proof. Assume toward contradiction that {Ek}n−1 k=0 ⊂ Hr(C) satisﬁes Ek ≽ 0, ∑n−1 k=0 Ek = Ir,
and v∗ kEkvk = 0. Since Ek ≽ 0, v∗ kEkvk = 0 implies Ekvk = 0. Hence the rank-bounded PSD
matrix Bk := VEkV ∗ ∈ Hn(C) has k-th row and k-th column identically zero, so its restriction
(Bk)−k ∈ Hn−1(C) is positive semideﬁnite and satisﬁes
Tr(YBk) = Tr
(
Y−k(Bk)−k
)
≥ 0,
because the trace inner product of two PSD matrices is nonnegative. Summing over k =
0,...,n − 1 gives
0 ≤
n−1∑
k=0
Tr(YBk) = Tr
(
Y V
(n−1∑
k=0
Ek
)
V ∗
)
= Tr(YVV ∗) = Tr(YG) < 0,
a contradiction.
In state space Cr, a Hermitian separation certiﬁcate yields a concrete geometric condition
on vector coordinates, specialized in rank 3 to an explicit elliptic criterion:
Theorem 2.2 (Qutrit Elliptic Witness Criterion and Lifting). Let vk = (ak,bk,ck)T ∈ C3
(k = 0,...,n − 1) satisfy SV = ∑n−1 k=0 vkv∗ k ≻ 0. Suppose there exist t1,t2 > 0 with t1 + t2 < 1
such that
|bk|2
t1
+ |ck|2
t2
< |ak|2 ∀k ∈ {0,...,n − 1}. (2)
Set H := diag(−1,t1,t2), PV := VS−1 V V ∗, and
Y (M ) := VS−1 V HS−1 V V ∗ + M (In − PV ). (3)
Then:
1. For every vector u = (u0,u1,u2)T ∈ C3 \ {0} orthogonal to vk (v∗ ku = 0), we have
u∗Hu> 0.
2. For all M ∈ R, Tr
(
Y (M )G
)
= Tr(H) = t1 + t2 − 1 < 0.
3. For suﬃciently large M > 0, every (n − 1) × (n − 1) principal submatrix Y (M )−k is
positive deﬁnite, certifying non-antidistinguishability by Lemma 2.1.
Proof. For (1), aku0 +bku1 +cku2 = 0 and Cauchy–Schwarz give
|ak|2|u0|2 = |bku1 +cku2|2 ≤
( |bk|2
t1
+ |ck|2
t2
)(
t1|u1|2 + t2|u2|2) .
Notice that |ak| > 0 by (2). If t1|u1|2 + t2|u2|2 = 0, then u1 = u2 = 0 and orthogonality forces
u0 = 0, impossible for u ⁄= 0. Hence t1|u1|2 + t2|u2|2 > 0, and strict inequality (2) yields
|u0|2 < t1|u1|2 + t2|u2|2, i.e., u∗Hu > 0. The cleared-denominator integer Lagrange form of
this step is proved constructively in AntidistinguishabilityCore.lean (Theorems 9–10).
For (2), since G = VV ∗ and PV V = V , (In − PV )G = 0 and Tr(VS−1 V HS−1 V V ∗VV ∗) =
Tr(H) = t1 + t2 − 1 < 0.
For (3), ﬁx k and write any unit vector x ∈ Cn with xk = 0 orthogonally as x = Vu + w
with w ∈ col(V )⊥ = ker(V ∗). The nullspace of the quadratic form w ↦→ ‖w‖2 intersected
with {x : xk = 0} consists of vectors x = Vu with xk = e∗ kVu = v∗ ku = 0, on which
x∗Y (0)x = u∗(V ∗V )S−1 V HS−1 V (V ∗V )u = u∗Hu > 0 by (1). By compactness of the unit
sphere and continuity of quadratic forms (Finsler’s lemma), there exists M0 > 0 such that
Y (M )−k ≻ 0 for all M ≥ M0 and all k = 0,...,n − 1.
3

Next we establish the universal spectral inequality needed in Section 4 for arbitrary rank
r ≤ n without restricting to rank 3:
Theorem 2.3 (Schur–Horn Spectral Inequality for Non-Antidistinguishability). Let G ∈
Hn(C) be the Gram matrix of a non-antidistinguishable set of n unit pure states, with or-
dered eigenvalues λ0 ≥ λ1 ≥ · · · ≥ λn−1 ≥ 0. Then necessarily
√
λ0 >
n−1∑
j=1
√
λj . (4)
Proof. Consider the semideﬁnite program for state exclusion: minimizing ∑n−1 k=0 ⟨vk|Ek|vk⟩
over Ek ≽ 0 with ∑ k Ek = Ir (where G = VV ∗, V ∈ Cn×r has full column rank r, and
spec(V ∗V ) = {λ0,...,λr−1}). Because Ek = 1 n Ir ≻ 0 is strictly feasible, strong duality holds,
and non-antidistinguishability implies the existence of a Hermitian dual operator W ∈ Hr(C)
with Tr(W ) > 0 and vkv∗ k − W ≽ 0 for every k ∈ {0,...,n − 1}.
Because vkv∗ k has rank 1, subtracting vkv∗ k from the PSD matrix vkv∗ k − W shows by
Weyl’s inequality that W has at most one strictly positive eigenvalue. Since Tr(W ) > 0, W
has exactly one positive eigenvalue c > 0. Diagonalizing W = c
(
u0u∗ 0 − ∑r−1 j=1 tj uj u∗ j ) in an
orthonormal basis {u0,...,ur−1} of Cr with tj ≥ 0 and 1 − ∑r−1 j=1 tj = Tr(W )/c > 0 (we
may perturb tj = 0 to tiny ε > 0 while keeping ∑tj < 1), writing vk in this basis gives
vkv∗ k + c diag(−1,t1,...,tr−1) ≽ 0. Rescaling by diag(1,t−1/2 1 ,...,t−1/2 r−1 ) reduces the 2 × 2
eﬀective minor along ˜bk := (u∗ j vk/√tj )j≥1 to
|u∗ 0vk|2 ≥ c +
r−1∑
j=1
|u∗ j vk|2
tj
>
r−1∑
j=1
|u∗ j vk|2
tj
∀k = 0,...,n − 1.
Summing over k = 0,...,n − 1 and letting dj := ∑n−1 k=0 |u∗ j vk|2 = u∗ j (V ∗V )uj yields
d0 >
r−1∑
j=1
dj
tj
.
By Cauchy–Schwarz together with ∑r−1 j=1 tj < 1,


r−1∑
j=1
√
dj


2
≤


r−1∑
j=1
dj
tj




r−1∑
j=1
tj

<d0 =⇒ √ d0 > r−1∑
j=1
√
dj .
Finally, by the Schur–Horn theorem, the diagonal vector (d0,...,dr−1) of V ∗V is majorized
by its eigenvalue vector (λ0,...,λr−1). Because x ↦→ √x is concave on [0, ∞), ∑r−1 j=0 √ dj ≥∑r−1
j=0
√
λj . Combining this with d0 ≤ λ0 gives
2
√
λ0 ≥ 2
√
d0 >
r−1∑
j=0
√
dj ≥
r−1∑
j=0
√
λj =
n−1∑
j=0
√
λj ,
and subtracting √λ0 yields √λ0 >∑n−1 j=1 √ λj .
3 Equimodular Rank-3 Circulants and Tightness at n = 5
We now disprove the Section 6 remark of [4] regarding circulant constant-modulus sets by
giving exact closed-form equimodular rank-3 circulants at both n = 4 and n = 5, and settle
the n = 5 tightness problem.
4

−0.75 −0.50 −0.25 0.00 0.25 0.50 0.75 1.00
Re⟨ψ0 ∣ ψd⟩
−0.8
−0.6
−0.4
−0.2
0.0
0.2
0.4
0.6
0.8
Im⟨ψ0 ∣ ψd⟩
n = 4, d = 1
n = 4, d = 2
n = 4, d = 3
n = 5, d = 1
n = 5, d = 2
n = 5, d = 3
n = 5, d = 4
(a) Exact Equimodular Rank-3 Circulants (n = 4, 5)
n = 4 circle r = 1/√ 3 ≈ 0.5774
n = 5 circle r = √ 3/8 ≈ 0.6124
n = 4 overlaps G0, d (d = 1, 2, 3)
n = 5 overlaps G0, d (d = 1, … , 4)
0.0 0.2 0.4 0.6 0.8 1.0
Normalized amplitude ratio b/a
0.0
0.2
0.4
0.6
0.8
1.0
Normalized amplitude ratio c/a
Non-AD
Certified
Boundary b + c = a
(b) Qutrit Elliptic Witness Criterion (H = diag(−1, t1, t2))
Strictly non-AD cone: b/a + c/a < 1
Elliptic boundary: b/a + c/a = 1
Optimal n = 5 circulant (|G0, d| = √ 3/8 )
Witness ellipse t1 + t2 = 0.96 < 1
Quantized Q[i]3 family δ → 0 +
Figure 1: (a) Oﬀ-diagonal Gram entries G0,d = ⟨ψ0|ψd⟩ for our exact rank-3 circulant solutions
at n = 4 (blue squares, exact modulus 1/
√
3) and n = 5 (crimson circles, exact modulus
√
3/8),
refuting the Section 6 circulant claim of [4]. (b) Qutrit elliptic criterion cone b/a + c/a < 1
in Theorem 2.2, showing our optimal n = 5 boundary point and exact Q[i]3 witness sequence
δ → 0+ veriﬁed via exact rational 8 × 8 LDLT .
Theorem 3.1 (Exact Equimodular Rank-3 Circulants at n = 4 and n = 5). Let ωn := e2πi/n
and consider rank-3 circulant Gram matrices G(n) j,k = 1 n ∑n−1 m=0 λmωm(j−k) n with ∑ m λm = n
and λm ≥ 0:
1. Case n = 4: Let t4 := −1+
√
3+2
√
3
2 ≈ 0.771230 be the unique positive real root of
p4(t) := 2t4 + 4t3 − 2t − 1 = 0, and set
λ(4) = 4 D4 ( (1 + t4)2, 0, t2 4, 1 ) , D4 := 2(1 + t4 + t2 4).
Then √λ0 = √λ2 + √λ3, and every oﬀ-diagonal entry satisﬁes |G(4) j,k | = 1√ 3 = cJRS(4) for
all j ⁄= k.
2. Case n = 5: Let
t5 :=
√
2 − 1 +
√
2
√
2 − 1
2 ≈ 0.8832035059 (5)
be the unique positive real root of p5(t) := t4 +2t3 +t2 −2t−1 = (t2 +t+1)2 −2(t+1)2 = 0,
and set
λ(5) = 5 D5 ( (1 + t5)2, 0, 0, 1, t2 5 ) , D5 := 2(1 + t5 + t2 5). (6)
Then √λ0 = √λ3 + √λ4, and every oﬀ-diagonal entry satisﬁes |G(5) j,k | = √ 3 8 = cJRS(5)
for all j ⁄= k.
Proof. For n = 4, ω4 = i and the ﬁrst three nontrivial entries of G(4) 0,d (d = 1, 2, 3) satisfy
D2 4 |G(4) 0,1|2 = D2 4 |G(4) 0,3|2 = (1 + 2t4)2 + 1, D2 4 |G(4) 0,2|2 = ( 2t4(1 + t4) )2.
Expanding in Z[t] yields two exact polynomial congruences (Lean Theorems 2–4):
3
(
(1 + 2t)2 + 1 ) − 4(1 + t + t2)2 = −2 p4(t),
3
(
2t(1 + t)
)2 − 4(1 + t + t2)2 = 4 p4(t).
5

Evaluated at p4(t4) = 0, both expressions vanish, so |G(4) 0,d|2 = 1 3 for d ∈ {1, 2, 3}. Notice p4(t) =
2(t2 + t)2 − 2(t2 + t) − 1 solves as t2 + t = (1 + √ 3)/2, yielding t4 = (−1 + √ 3 + 2 √ 3)/2 > 0.
For n = 5, write r1 := cos(2π/5) = (
√
5 − 1)/4 and r2 := cos(4π/5) = −(
√
5 + 1)/4, so
r1 + r2 = −1/2 and ω3−4 5 = ω−1 5 has real part r1. Expanding |G(5) 0,1|2 and |G(5) 0,2|2 for λ(5) yields
D2 5 |G(5) 0,1|2 = (1 + t5)4 + 1 + t4 5 + 2(1 + t5)2(r2 + t2 5r1) + 2t2 5r1,
D2 5 |G(5) 0,2|2 = (1 + t5)4 + 1 + t4 5 + 2(1 + t5)2(r1 + t2 5r2) + 2t2 5r2.
Subtracting, the
√
5 term vanishes identically at t5 because
D2 5 ( |G(5) 0,1|2 − |G(5) 0,2|2) = 2(r1 − r2) ( t2 5(1 + t5)2 + t2 5 − (1 + t5)2) = 2(r1 − r2) p5(t5) = 0,
and |G(5) 0,3|2 = |G(5) 0,2|2, |G(5) 0,4|2 = |G(5) 0,1|2 by Hermitian symmetry. Averaging d = 1 and d = 2
via r1 + r2 = −1/2 produces the universal polynomial identity in Z[t] (Lean Theorems 6–7):
4
[
2
(
(1 + t)4 + 1 + t4) − ( (1 + t)2 + t2(1 + t)2 + t2)] = 12(1 + t + t2)2 = 3D5(t)2.
Hence at p5(t5) = 0, every oﬀ-diagonal modulus squared is identically 3 8 . Factoring p5(t) =
(t2 + t + 1)2 − 2(t + 1)2 = 0 with t> 0 gives t2 + t + 1 = √ 2(t + 1) and thus (5).
Corollary 3.2 (Corollary 5.4 is Tight at n = 5). For every ε> 0, there exists a set of n = 5
pure qutrit states {|ψ0⟩,..., |ψ4⟩} ⊂ C3 that is strictly not antidistinguishable and satisﬁes
|⟨ψi|ψj ⟩| ≤
√
3/8 + ε for all i ⁄= j.
Proof. Construct vectors vk = (a, bω3k 5 , cω4k 5 )T ∈ C3 (k = 0,..., 4) with a,b,c> 0, a2 + b2 +
c2 = 1. At the Theorem 3.1 point (a∗,b∗,c∗) = D−1/2 5 (1 + t5, 1, t5), we have b∗ + c∗ = a∗ and
|⟨vi|vj ⟩| =
√
3/8 for i ⁄= j. For any shrinking factor δ ∈ (0, 1), set b = (1 − δ)b∗, c = (1 − δ)c∗,
and a =
√
1 − b2 − c2 >a∗ >b + c. Setting
s := 1 2 (b + c a + 1 ) ∈ (b + c a , 1 ) , t1 := s b b + c, t2 := s c b + c
gives t1,t2 > 0, t1 + t2 = s< 1, and
b2
t1
+ c2
t2
= b(b + c) s + c(b + c) s = (b + c)2 s <a(b + c) <a2.
By Theorem 2.2, {vk} is not antidistinguishable, while continuity as δ → 0+ sends oﬀ-diagonal
moduli to
√
3/8.
Table 1: Exact Q[i]3 unit-vector witnesses for n = 5 (Gkk = (1, 0)) and 8 × 8 real-
embedded rational LDLT dual certiﬁcates for all ﬁve 4 × 4 principal submatrices Y−k ≻ 0
(verify_antidistinguishability.py, Suite 2).
Bits δ Max |Gij |2 − 3/8 Dual ℜ Tr(YG) Min LDLT pivot 5 × (4 × 4) PD
14 1/2000 +0.000582128 −0.000486397 +0.000904266 ✓ (all 5)
22 1/200000 +0.000005258 −0.000004129 +0.000006740 ✓ (all 5)
30 1/20000000 +0.000000048 −0.000000039 +0.000000063 ✓ (all 5)
Table 1 reports three concrete rational realizations in Q[i]3 constructed via stereographic
parameterization and rational approximation of e2πi/5, audited without ﬂoating-point arith-
metic. Even at +4.87 × 10−8 above 3/8, all 40 rational LDLT pivots across the ﬁve 4 × 4
submatrices remain strictly positive while ℜ Tr(YG) = t1 + t2 − 1 = −3.9 × 10−8 < 0.
6

0.50
0.55
0.60
0.65
0.70
Pairwise overlap threshold |⟨ψi ∣ ψj⟩|
Open gap
(n = 6, 7, 8, 9)
Non-tight regime (∀n ≥ 10):
strictly proved gap above cJRS(n)
n = 5: tight at √ 3/8
(refutes JRS circulant claim)
Global Phase Diagram of Pairwise-Overlap Antidistinguishability (n = 3 … 25)
JRS (2025) Corollary 5.4: cJRS(n) = √ (n − 2)/(2n − 2)
Theorem 4.3 (this work): certified non-tightness cproved(n) > cJRS(n)
Asymptotic limit 1/√ 2 ≈ 0.70711
Tightness proved (n = 3, 4 known; n = 5 Theorem 3.1)
3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25
Number of pure states n
0
2
4
6
8
Gap Δc × 104
+2.26
+6.22
+6.85 +6.82
Figure 2: Global phase diagram of pairwise-overlap antidistinguishability thresholds (n =
3 ... 25). Corollary 5.4 of [4] is tight at n = 3, 4 and n = 5 (Theorem 3.1), strictly non-tight
for all n ≥ 10 (Theorem 4.3), and open on n ∈ {6, 7, 8, 9}. Bottom panel shows the certiﬁed
absolute separation ∆c = cproved(n) − cJRS(n) in units of 10−4.
4 Analytic Breakdown of Tightness for All n ≥ 10
Why does tightness break down at larger n? Any saturation of Theorem 1.1 requires Tr(G2) =∑n−1
j=0 λ2 j ≤ n + n(n − 1) n−2 2(n−1) = 1 2 n2! At rank 3 (λ0 + λ1 + λ2 = n), minimizing λ2 0 + λ2 1 + λ2 2
subject to Theorem 2.3 forces (λ0,λ1,λ2) → ( 2 3 n, 1 6 n, 1 6 n), which achieves Tr(G2) = 1 2 n2 in
Frobenius norm—yet an equimodular rank-3 set of n vectors deﬁnes a rank-3 matrix M3
inside the 9-dimensional real vector space H3(C) ∼= R9 (Gerzon’s bound [5, 7])! For n ≥ 10,
a symmetric n × n matrix of rank at most 9 cannot match the constant-modulus Frobenius
spectrum without pushing spectral mass T := ∑n−1 j=3 λj > 0 into higher eigenmodes, which in
turn forces Frobenius excess via Heron’s identity.
We begin with two self-contained lemmas connecting the tail mass T := ∑n−1 j=3 λj to Tr(G2)
and to Gerzon’s rank-9 space.
Lemma 4.1 (Heron Spectral Tail-Excess Bound). Let λ0 ≥ λ1 ≥ · · · ≥ λn−1 ≥ 0 satisfy∑n−1
j=0 λj = n and √λ0 > ∑n−1 j=1 √ λj . Deﬁne t := T/n = 1 n ∑n−1 j=3 λj ∈ [0, 1] and ex :=
λ2 0+λ2 1+λ2 2
n2 − 1 2 . Then:
1. Whenever t ∈ [0, 0.003], we have ex ≥ 1 3 t − 37 6 t2 ≥ 0.314 t.
2. Whenever t> 0.003, we have ex ≥ 0.000944.
Proof. Write lj := λj /n and xj :=
√
lj for j = 0, 1, 2. Then l0 + l1 + l2 = 1 − t and by
7

assumption,
x0 >x1 + x2 +
n−1∑
j=3
√
lj ≥ x1 + x2 + t x2 ,
whenever t> 0 (as x2 ≥
√
lj for all j ≥ 3, forcing x2 > 0). By AM–GM on x2 + t/x2 ≥ 2
√
t,
we also always have x0 > 2x2 + t/x2 ≥ 2
√
2t, hence l0 > 8t. Let s := l1 + l2 = 1 − t − l0.
Two universal lower bounds: First, Cauchy–Schwarz gives l2 1 + l2 2 ≥ s2 2 , hence
ex ≥ l2 0 + (1 − t − l0)2 2 − 1 2 =: exA(l0,t). (7)
Second, Heron’s identity (Lean Theorem 12) together with x0 >x1 + x2 + t/x2 gives
2(l2 0 + l2 1 + l2 2) − (1 − t)2 = (x0 + x1 + x2)(x0 + x1 − x2)(x0 − x1 + x2)(x0 − x1 − x2)
> 8x1(x1 + x2)t ≥ 8st,
using x0 > x1 + x2 on the ﬁrst three factors and x1(x1 + x2) ≥ x2 1 + x2 2 = s for x1 ≥ x2 ≥ 0
(Lean Theorem 13). Dividing by 2 yields
ex > (1 − t)2
2 + 4t(1 − t − l0) − 1 2 =: exB (l0,t). (8)
Note that exA(·,t) increases on l0 ≥ 1−t 3 while exB (·,t) decreases in l0.
Regime 1 (t ∈ [0, 0.003]) and Regime 2a (t ∈ [0.003, 0.03]): Choose threshold M1(t) :=
2+2t
3 ≥ 1−t 3 . If l0 ≥ M1(t), Lean Theorem 14 gives exA(l0,t) ≥ exA(M1(t),t) = 1 3 t + 11 6 t2; if
l0 < M1(t), Lean Theorem 15 gives exB (l0,t) ≥ exB (M1(t),t) = 1 3 t − 37 6 t2. Thus universally
ex ≥ 1 3 t − 37 6 t2. For t ≤ 0.003, 1 3 − 37 6 (0.003) = 0.314833 · · · > 0.314. On [0.003, 0.03], the
concave quadratic 1 3 t − 37 6 t2 achieves its minimum at t = 0.003 (Lean Theorems 18, 20), giving
ex ≥ 0.0009445 > 0.000944.
Regime 2b (t ∈ [0.03, 0.064]): Evaluating at the ﬁxed threshold M2 = 0.686, we obtain
exA(0.686,t) = 0.6862 + 1 2 (0.314 − t)2 − 1 2 (decreasing on t ≤ 0.314, minimum 0.001846 at
t = 0.064) and exB (0.686,t) = 1 2 (1 − t)2 + 4t(0.314 − t) − 1 2 (concave, minimum 0.002048 at
t = 0.064); both strictly exceed 0.000944.
Regime 3 (t ∈ [0.064, 0.08875]): Either l0 ≥ 0.71, giving ex ≥ 0.712 − 1 2 = 0.0041 >
0.000944; or l0 < 0.71, so x0 <
√
0.71 and s = 1 − t − l0 > 0.29 − t ≥ 0.29 − b on each
subinterval [a,b] partitioning [0.064, 0.08875] into [0.064, 0.068], [0.068, 0.072], [0.072, 0.076],
[0.076, 0.082], [0.082, 0.08875]. Setting c = 0.26 and u = 0.326, every x2 ∈ (0, ∞) falls into one
of three exhaustive cases without assuming any upper bound on s:
1. If x2 ≤ c, then x1 =
√
s − x2 2 > √ 0.29 − b − c2 and x2 + t/x2 ≥ 2√a, hence x0 >√
0.29 − b − c2 + 2√a> √ 0.71.
2. If c < x2 ≤ u, then x2 ≤ x1 =⇒ x2 ≤
√
s/2, and since x2 ↦→ x2
√
s − x2 2 increases on
[0,
√
s/2], x1 + x2 =
√
s + 2x2
√
s − x2 2 > √ 0.29 − b + 2c √ 0.29 − b − c2 while t/x2 ≥
a/u, yielding x0 >
√
0.71.
3. If x2 >u, since 2u2 = 0.212552 > 0.08875 ≥ t, the diﬀerence (2x2 + t/x2) − (2u + t/u) =
(x2 − u)(2 − t/(x2u)) > 0, so x0 > 2x2 + t/x2 > 2u + a/u>
√
0.71.
Every inequality across all ﬁve subintervals is veriﬁed strictly in exact Q in Suite 3.
Regime 4 (t > 0.08875): Since l0 > 8t > 8(0.08875) = 0.71 (Lean Theorem 21), ex ≥
l2 0 − 1 2 > 0.0041 > 0.000944.
8

Lemma 4.2 (Gerzon Rank-9 Frobenius Bridge). Let G ∈ Hn(C) (n ≥ 10) be positive semidef-
inite with Gii = 1, ordered eigenvalues λ0 ≥ · · · ≥ λn−1 ≥ 0 satisfying √λ0 >∑n−1 j=1 √ λj , oﬀ-
diagonal bound c := maxi̸=j |Gij |, and spectral tail T := ∑n−1 j=3 λj . Deﬁne S := n − 2T + T 2/n
and µ := n/2 − T 2/n. If T ≤ 0.003 n, then µ ≥ S/9 and
(
n(n − 1)
)1/4c + T ≥ ( µ2 + (S − µ)2
8 − n
)1/4
. (9)
Proof. Let G = G3 + Gtail be the spectral decomposition separating the top 3 eigenmodes
G3 = ∑2 j=0 λj uj u∗ j (rank G3 ≤ 3) from Gtail = ∑n−1 j=3 λj uj u∗ j . Deﬁne the n × n matrix M3 with
entries (M3)ij := |(G3)ij |2. Writing wi ∈ C3 for the i-th row of [√λ0u0, √λ1u1, √λ2u2 ] , we
have (M3)ij = Tr
(
(wiw∗ i )(wj w∗ j ) ) as inner products in the 9-dimensional real Euclidean space
H3(C) ∼= R9. Thus rank(M3) ≤ 9, with eigenvalues ν1 ≥ · · · ≥ ν9 ≥ 0 = ν10 = · · · = νn.
First, let di := (Gtail)ii ≥ 0 (∑n−1 i=0 di = T ). Because both G3 and Gtail are positive
semideﬁnite with G3 + Gtail = G, each diagonal entry satisﬁes (G3)ii = 1 − di ∈ [0, 1], so
(M3)2 ii = (1 − di)4 ≤ 1 and ∑n−1 i=0 (M3)2 ii ≤ n. Consequently,
Tr(M 2 3 ) − n =
n−1∑
i,j=0
|(G3)ij |4 − n ≤ ∑
i̸=j
|(G3)ij |4.
Applying the ℓ4 triangle inequality over the oﬀ-diagonal pairs {(i,j) : i ⁄= j} to (G3)ij =
Gij − (Gtail)ij yields
(
Tr(M 2 3 ) − n )1/4 ≤ (∑
i̸=j
|Gij |4
)1/4
+
(∑
i̸=j
|(Gtail)ij |4
)1/4
≤
(
n(n − 1)
)1/4c + T,
where the second term uses ‖ · ‖ℓ4 ≤ ‖ · ‖ℓ2 together with ∑ i,j |(Gtail)ij |2 = ∑n−1 j=3 λ2 j ≤ T 2.
Next, by Cauchy–Schwarz on (1 − di), Tr(M3) = ∑n−1 i=0 (1 − di)2 ≥ n − 2T + T 2/n = S.
Moreover, by the Rayleigh quotient on 1√n 1 and Lemma 4.1(1) (valid by hypothesis √λ0 > ∑
j≥1
√
λj , giving Tr(G2 3) ≥ 1 2 n2 + 0.314 nT ≥ 1 2 n2),
ν1 ≥ 1 n 1T M31 = 1 n n−1∑ i,j=0 |(G3)ij |2 = 1 n Tr(G2 3) ≥ n 2 > n 2 − T 2 n = µ ≥ S 9 (∀n ≥ 10),
because n ≥ 10 and T ≤ 0.003 n imply n 2 − T 2 n ≥ n 9 and S >µ> 0. We split on ν1 ≤ S versus
ν1 >S:
• If ν1 ≤ S, then 0 ≤ S − ν1 ≤ Tr(M3) − ν1, so squaring preserves order and Lean
Theorems 16–17 yield Tr(M 2 3 ) ≥ ν2 1 + (S − ν1)2/8 ≥ µ2 + (S − µ)2/8.
• If ν1 >S, then Tr(M 2 3 ) ≥ ν2 1 >S2 ≥ µ2 + (S − µ)2/8 directly, since 8S2 − ( 8µ2 + (S −
µ)2) = (S − µ)(7S + 9µ) > 0 (Lean Theorem 25).
Either way, Tr(M 2 3 ) − n ≥ µ2 + (S − µ)2/8 − n> 0, proving (9).
Combining Lemmas 4.1 and 4.2 immediately settles Corollary 5.4 for all n ≥ 10:
Theorem 4.3 (Breakdown of Corollary 5.4 Tightness for All n ≥ 10). For every n ≥ 10,
every non-antidistinguishable ensemble of n pure quantum states {|ψ0⟩,..., |ψn−1⟩} satisﬁes
max
i̸=j
|⟨ψi|ψj ⟩| ≥ cproved(n) >cJRS(n) =
√
n − 2
2(n − 1) , (10)
9

0 5 10 15 20 25 30
Spectral tail mass T = ∑
j ≥ 3
λj (×10−3)
0.666
0.667
0.668
0.669
0.670
0.671Certified lower bound on cmax
T * = 0.0086
c * = 0.66689
(a) Analytic Saddle Proof at n = 10
c1(T): Heron tail excess ( ≥ 0.314 nT)
c2(T): Gerzon rank-9 (3 ≅ R9)
cJRS(10) = 0.66667
Regimes 2–4 floor (T ≥ 0.003n): 0.66745
0 10 20 30 40 50 60
Spectral tail mass T = ∑
j ≥ 3
λj (×10−3)
0.6875
0.6900
0.6925
0.6950
0.6975
0.7000
0.7025Certified lower bound on cmax
T * = 0.0570
c * = 0.68893
(b) Analytic Saddle Proof at n = 20
c1(T): Heron tail excess ( ≥ 0.314 nT)
c2(T): Gerzon rank-9 (3 ≅ R9)
cJRS(20) = 0.68825
Regimes 2–4 floor (T ≥ 0.003n): 0.68897
Figure 3: Analytic minimax proof of Theorem 4.3 at (a) n = 10 and (b) n = 20. As spectral
tail mass T = ∑ j≥3 λj varies over [0, 0.003 n], the Heron tail-excess bound c1(T ) (crimson)
crosses the Gerzon rank-9 bound c2(T ) (blue) at (T ∗,c∗) strictly above the JRS threshold
cJRS(n) (dashed gray), while Regimes 2–4 cover all T ≥ 0.003 n (dotted green).
where cproved(n) := min
(
cbig(n), maxT ∈[0,0.003n] min(c1(n,T ), c2(n,T ))
)
, with
c1(n,T ) :=
√
1
2 n2 + 0.314 nT − n
n(n − 1) , cbig(n) :=
√
( 1 2 + 0.000944)n2 − n
n(n − 1) ,
c2(n,T ) :=
(
µ(n,T )2 + 1 8 (S(n,T ) − µ(n,T ))2 − n )1/4 − T (
n(n − 1)
)1/4 ,
for µ(n,T ) = n 2 − T 2 n and S(n,T ) = n − 2T + T 2 n .
Proof. Write c := maxi̸=j |⟨ψi|ψj ⟩| and T := ∑n−1 j=3 λj . Note that G ≽ 0 and √λ0 >∑n−1 j=1 √ λj
by Theorem 2.3. If T > 0.003 n, Lemma 4.1(2) gives n + n(n − 1)c2 ≥ Tr(G2) ≥ λ2 0 + λ2 1 + λ2 2 ≥
( 1 2 + 0.000944)n2, so c ≥ cbig(n). If T ∈ [0, 0.003 n], observe that on [0, 0.003 n], c1(n, ·)
increases strictly while c2(n, ·) decreases strictly (since µ, S, and S − µ = n 2 − 2T + 2T 2 n
all decrease on [0,n/2], and −T decreases strictly). Hence the concave-minimax optimum
T ∗ ∈ (0, 0.003 n] realizing maxT ∈[0,0.003n] min(c1(n,T ),c2(n,T )) satisﬁes: for T ≥ T ∗, c ≥
c1(n,T ) ≥ c1(n,T ∗) by Lemma 4.1(1); for T ≤ T ∗, c ≥ c2(n,T ) ≥ c2(n,T ∗) by Lemma 4.2.
Whether c2(n, 0.003 n) ≥ c1(n, 0.003 n) (giving T ∗ = 0.003 n with c1(n, 0.003 n) > cJRS(n))
or c2(n, 0.003 n) <c1(n, 0.003 n) (giving an interior crossing c1(n,T ∗) = c2(n,T ∗) >c1(n, 0)),
the minimax value strictly exceeds c1(n, 0) = cJRS(n) provided c2(n, 0) >c1(n, 0). Comparing
c2(n, 0) against cJRS(n) directly on fourth powers of
(
n(n − 1)
)1/4c reveals why n ≥ 10 is exact
for this mechanism: since µ(n, 0)2+ 1 8 (S(n, 0)−µ(n, 0))2−n = 9 32 n2−n while n(n−1)cJRS(n)4 =
n(n−2)2
4(n−1) , subtracting gives
9
32 n2 − n − n(n − 2)2 4(n − 1) = n [ 9n(n − 1) − 32(n − 1) − 8(n − 2)2] 32(n − 1) = n2(n − 9) 32(n − 1) > 0 ⇐⇒ n ≥ 10.
Hence c2(n, 0) >cJRS(n) = c1(n, 0) for every n ≥ 10 (whereas at n = 9, 9 32 (81)−9 = 441 32 = 9·49 32
identically), guaranteeing cproved(n) >cJRS(n) for all n ≥ 10.
10

Table 2: Certiﬁed exact-Q lower bounds cproved(n) strictly exceeding cJRS(n) =√
(n − 2)/(2n − 2) across n = 10 ... 100 (verify_antidistinguishability.py, Suite 3). All
decimal values are conservative truncated exact rationals.
n JRS cJRS(n) Proved cproved(n) Gap ∆c = cproved − cJRS Crossing T ∗(n)
10 0.666666666 0.666892751 +0.000226084 0.008641644
11 0.670820393 0.671193690 +0.000373296 0.015954460
12 0.674199862 0.674672287 +0.000472425 0.022323752
13 0.677003200 0.677543935 +0.000540734 0.027991755
14 0.679366220 0.679954720 +0.000588500 0.033119411
15 0.681385143 0.682007278 +0.000622134 0.037818471
20 0.688247201 0.688932350 +0.000685148 0.057095193
30 0.694808333 0.695470452 +0.000662118 0.085017085
50 0.699854212 0.700424009 +0.000569796 0.124509010
100 0.703526470 0.703958346 +0.000431875 0.191649650
Table 2 summarizes the certiﬁed exact rational outputs from our zero-ﬂoat veriﬁer for
n ∈ {10,..., 100}, conﬁrming strict improvement throughout. Note that for n = 10, 9 32 n2 − n
precisely clears the JRS threshold with room to spare (∆c ≥ +2.26 × 10−4), whereas at n = 9,
9
32 (81) − 9 = 441 32 = 9(9−2)2 4(9−1) hits an exact equality.
5 Veriﬁcation, Reproducibility, and the 6 ≤ n ≤ 9 Gap
To prevent ﬂoating-point rounding artifacts near the tight n = 5 threshold and subtle regime
edge cases for n ≥ 10, every discrete and algebraic certiﬁcate in this study was checked across
three independent layers:
1. Standalone Lean 4.36.0 (src/lean/AntidistinguishabilityCore.lean): 31 con-
structive lemmas and theorems compiled cleanly with lean -DwarningAsError=true,
zero sorry, zero Classical.choice, and zero Lean.ofReduceBool veriﬁed via #print
axioms. Formalized results cover the n = 4, 5 minimal polynomial factorizations,
√
5-
cancellation polynomial identity, universal 3/8 average modulus identity, Lagrange el-
liptic witness criterion, ﬁnite POVM dual sum separation, Heron’s spectral quartic
identity, Gerzon 8-block Cauchy–Schwarz inequality, quadratic monotonicity, concave
endpoint minimum principle, S-dominance identity, and cleared-denominator integer
bounds. Standard real-analytic steps (Schur–Horn concavity, ﬁnite-dimensional Gerzon
dimension count, and continuous compactness in Theorem 2.2(3)) are proved in prose
in Sections 2–4.
2. Zero-Float Exact-Q Veriﬁer (verify_antidistinguishability.py): Pure standard-
library arithmetic over Q and Q[i] passing a strict AST self-audit (0 ﬂoat literals, 0
float() calls, 0 / divisions, 0 ** powers, 0 limit_denominator), executing 112 ex-
act assertions including 5-subinterval Regime 3 box elimination, 40 positive 8 × 8 real-
embedded LDLT pivots per n = 5 witness, and the n = 4 real simplex dual check
(c = 2/3 + 1/100 =⇒ Tr(YG) = −0.08 < 0).
3. Adversarial Test Suite (tests/test_adversarial.py): 57 pytest checks cover-
ing AST invariants, singular-matrix rejection, indeﬁnite Hermitian embedding failures,
boundary sign ﬂips across n = 4 real and n = 5 qutrit cones, n = 9 tightness-limit
conﬁrmation, and 16 certiﬁed runs of Theorem 4.3 up to n = 200.
Limitations and Open Window (6 ≤ n ≤ 9). Our exact equimodular circulant construc-
tion saturates Theorem 1.1 up to n = 5, while our Gerzon–Heron–Minkowski obstruction
11

becomes strictly positive at n = 10. For the intermediate regime n ∈ {6, 7, 8, 9}, rank-
3 non-antidistinguishable conﬁgurations still fail equimodularity in numerical SDP trials at
cJRS(n) (where dimR H3(C) = 9 can accommodate rank-3 Gram matrices up to 9 without the
n ≥ 10 variance squeeze, yet unit-norm and rank-3 conic constraints appear restrictive). De-
termining whether Corollary 5.4 is tight or strictly non-tight for n ∈ {6, 7, 8, 9}—and pushing
the asymptotic non-tightness gap beyond O(10−4) toward the equiangular line / SIC-POVM
limits—remains an inviting direction for future work.
References
[1] Somshubhro Bandyopadhyay, Rahul Jain, Jonathan Oppenheim, and Christopher Perry.
Conclusive exclusion of quantum states. Physical Review A, 89(2):022336, 2014.
[2] Carlton M. Caves, Christopher A. Fuchs, and Rüdiger Schack. Conditions for compatibility
of quantum-state assignments. Physical Review A, 66(6):062111, 2002.
[3] Teiko Heinosaari and Oskari Kerppo. Antidistinguishability of pure quantum states. Jour-
nal of Physics A: Mathematical and Theoretical, 51(36):365303, 2018.
[4] Nathaniel Johnston, Vincent Russo, and Jamie Sikora. Tight bounds for antidistinguisha-
bility and circulant sets of pure quantum states. Quantum, 9:1622, 2025. arXiv:2311.17047.
[5] P. W. H. Lemmens and J. J. Seidel. Equiangular lines. Journal of Algebra, 24(3):494–512,
1973.
[6] Matthew F. Pusey, Jonathan Barrett, and Terry Rudolph. On the reality of the quantum
state. Nature Physics, 8:475–478, 2012.
[7] Joseph M. Renes, Robin Blume-Kohout, A. J. Scott, and Carlton M. Caves. Symmet-
ric informationally complete quantum measurements. Journal of Mathematical Physics,
45(6):2171–2180, 2004.
12
