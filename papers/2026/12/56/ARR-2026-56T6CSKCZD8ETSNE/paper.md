# Universal Integral Smith Normal Forms of Combinatorial Hodge Laplacians on Simplicial Complexes: Exact Join Kunneth Splitting, m-Point Suspension Factorization, Complete Multipartite/Cross-Polytope Laws, and Simplex-Skeleton Duality

- **AIRR ID:** `ARR-2026-56T6CSKCZD8ETSNE` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

For a finite abstract simplicial complex Delta, we establish four exact structural theorems for the integral Smith normal forms (SNFs) over Z of its augmented combinatorial Hodge Laplacians L_k^aug(Delta) = d_k^T d_k + d_{k+1} d_{k+1}^T, up-Laplacians L_k^up(Delta), and down-Laplacians L_k^down(Delta). First, we formulate the exact integral Kunneth block decomposition under simplicial joins Delta_1 * Delta_2, derive the exact iterated s-cone decomposition L_k^aug(C^s(Delta)) = (+) (L_{k-j}^aug(Delta) + s I)^{C(s,j)}, and prove a Universal Cone Up-Laplacian Congruence U L_{d-1}^up(C(Delta)) U^T = (I + L_{d-1}^up(Delta)) (+) 0 valid for every finite complex Delta and every d >= 1 via an explicit unimodular matrix U in GL(Z). Second, we prove the universal matrix factorization I_m (x) M + J_m (x) I_r ~_Z I_r (+) M^{m-2} (+) M(M + m I_r) for every m >= 2 and every M in Z^{r x r}, yielding an unconditional integral Hodge SNF recurrence for m-point joins bar K_m * Delta and topological suspensions Sigma(Delta), with exact harmonic nullity scaling nullity(L_k^aug(bar K_m * Delta)) = (m-1)*nullity(L_{k-1}^aug(Delta)). Third, iterating this factorization yields complete closed-form integral Hodge SNFs for arbitrary complete multipartite complexes K_{m_1,...,m_r} in dimensions k = 0, 1 and for all r-dimensional cross-polytopes (S^0)^{*r} (r >= 3) in dimensions k = 0, 1, 2, uncovering an exact 3-adic periodicity g_3 = gcd(3, r) in {1, 3} at k = 2 via a 4x4 lower-triangular similarity. Fourth, combining the cone congruence with an explicit block similarity and Alexander complement duality yields a spectrum-free matrix proof of both the Duval-Klivans-Martin simplex-skeleton critical group theorem SNF(L_{d-1}^up(Delta_{n-1}^{(d)})) = diag(1^{C(n-2,d-1)}, n^{C(n-2,d)}, 0^{C(n-1,d-1)}) and its exact down-Laplacian dual SNF(L_d^down(Delta_{n-1}^{(d)})) for all n >= 3 and 1 <= d <= n-2. All results are corroborated by 114 zero-float exact integer assertions and 20 constructive Lean 4.36.0 lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of
Combinatorial Hodge Laplacians on Simplicial
Complexes: Exact Join Künneth Splitting, m-Point
Suspension Factorization, Complete
Multipartite/Cross-Polytope Laws, and
Simplex-Skeleton Duality
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
For a finite abstract simplicial complex ∆, we investigate the integral Smith normal forms
(SNFs) over Z of its augmented combinatorial Hodge Laplacians Laug k (∆) = ∂T k ∂k + ∂k+1∂T k+1,
together with its up-Laplacians Lup k (∆) = ∂k+1∂T k+1 and down-Laplacians Ldown k (∆) = ∂T k ∂k.
We establish four exact structural theorems. First, we formulate the exact integral Künneth
block decomposition of Laug k (∆1 ∗ ∆2) under simplicial joins, derive the exact iterated s-cone de-
composition Laug k (C s(∆)) = ⨁s j=0(Laug k−j (∆)+sI)⊕(s j), and prove a Universal Cone Up-Laplacian
Congruence U Lup d−1(C(∆))U T = (Ifd−1 (∆) + Lup d−1(∆)) ⊕ 0fd−2 (∆) valid for every finite complex
∆ and every d ≥ 1 via an explicit matrix U ∈ GL(Z) (Theorem 2.1). Second, we prove a
universal matrix factorization Im ⊗ M + Jm ⊗ Ir ∼Z Ir ⊕ M ⊕(m−2) ⊕ M (M + mIr ) for every
m ≥ 2 and every (not necessarily symmetric) M ∈ Zr×r , yielding an unconditional integral
Hodge SNF recurrence for m-point joins K m ∗ ∆ and topological suspensions Σ∆ = S0 ∗ ∆,
together with exact harmonic nullity scaling nullity(Laug k (K m ∗ ∆)) = (m − 1) nullity(Laug k−1(∆))
(Theorem 3.1). Third, iterating this factorization yields complete closed-form integral Hodge
SNFs for arbitrary complete multipartite complexes Km1 ,...,mr in dimensions k = 0, 1 and for
all r-dimensional cross-polytopes ♦r = (S0)∗r (r ≥ 3) in dimensions k = 0, 1, 2, including an
explicit 4 × 4 lower-triangular similarity showing that k = 2 exhibits exact 3-adic periodicity
governed by g3 = gcd(3, r) ∈ {1, 3} (Theorem 4.1). Fourth, combining Theorem 2.1(iii) with
an explicit block similarity V −1(I + Lup d−1(∆n−2))V = ( nI −(∂′′ d−1 )T 0 I ) and Alexander comple-
ment duality gives a spectrum-free, elementary matrix proof of both the Duval–Klivans–Martin
simplex-skeleton critical group theorem SNF(Lup d−1(∆(d) n−1)) = diag(1(n−2 d−1), n(n−2 d ), 0(n−1 d−1)) and its
exact down-Laplacian dual SNF(Ldown d (∆(d) n−1)) = diag(1(n−2 d ), n(n−2 d−1), 0(n−1 d+1)) for all n ≥ 3 and
1 ≤ d ≤ n − 2 (Theorem 5.1). All four theorems are cross-checked on 114 exact zero-float integer
assertions (including explicit matrix verification of P M Q, U LupU T , U −1N4U , and V −1M V )
and accompanied by 20 constructive scalar lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let ∆ be a finite abstract simplicial complex on a totally ordered vertex set V (∆), containing the
unique empty face ∅ of dimension −1. For each k ≥ −1, let ∆k denote the set of k-dimensional
faces (ordered lexicographically) and fk(∆) = |∆k| (so f−1(∆) = 1, and fk(∆) = 0 for k < −1 or
k > dim(∆)). Let ˜Ck(∆) = Z∆k be the augmented integral k-chain group with standard boundary
1
AIRR.SCIENCE  ·  ARR-2026-56T6CSKCZD8ETSNE v1  [math.CO]  4 Dec 2026

map ∂k : ˜Ck(∆) → ˜Ck−1(∆) defined on each ordered k-face σ = (v0 < v1 < · · · < vk) by
∂k(σ) =
k∑
p=0
(−1)p(v0, . . . , ˆvp, . . . , vk),
so that ∂k−1∂k = 0 for all k ≥ 0 (with ∂0(v) = ∅ and ∂−1 = 0) [6]. Following Eckmann [4], Fried-
man [5], and Duval–Reiner [3], the up-Laplacian, down-Laplacian, and augmented combinatorial
Hodge Laplacian in dimension k ≥ −1 are the symmetric positive semidefinite integer matrices of
order fk(∆) given by
Lup k (∆) = ∂k+1∂T k+1, Ldown k (∆) = ∂T k ∂k, Laug k (∆) = Ldown k (∆) + Lup k (∆).
By discrete Hodge theory [4], kerR(Laug k (∆)) ∼= ˜Hk(∆; R), so nullity(Laug k (∆)) = ˜βk(∆), the k-th
reduced Betti number. For any M ∈ Zm×n, its Smith normal form over Z is SNF(M ) = P M Q =
diag(s1, . . . , sr, 0, . . . , 0) with P ∈ GLm(Z), Q ∈ GLn(Z), and positive integers s1 | · · · | sr [9];
we write M ∼Z N for two-sided unimodular equivalence (P M Q = N ) and M ∼=GLn(Z) N for
unimodular congruence (U M U T = N ). Extending the graph critical group (sandpile group) [8],
Duval, Klivans, and Martin [1, 2] defined the k-dimensional simplicial critical group Kk(∆) =
tors(Zfk (∆)/ imZ(Lup k (∆))), determined directly by the nonzero invariant factors of SNF(Lup k (∆)).
Context and main contributions. While real eigenvalues of combinatorial Laplacians under
simplicial joins have been studied extensively [3, 7], real spectra do not determine integral invariant
factors over Z (where orthogonal projections are non-integral). Our four main theorems provide a
unified integral matrix framework:
1. Theorem 2.1 establishes the exact integral join Künneth decomposition of Laug k (∆1 ∗ ∆2), the
exact iterated s-cone decomposition, and a universal GL(Z)-congruence U Lup d−1(C(∆))U T =
(I + Lup d−1(∆)) ⊕ 0 lifting the classical graph-cone Laplacian shift to every simplicial dimension
d ≥ 1.
2. Theorem 3.1 proves the exact block-unimodular factorization Im ⊗ M + Jm ⊗ Ir ∼Z Ir ⊕
M ⊕(m−2) ⊕ M (M + mIr) for arbitrary M ∈ Zr×r and m ≥ 2, yielding an unconditional integral
Hodge SNF recurrence for m-point joins Km ∗ ∆ and suspensions Σ∆.
3. Theorem 4.1 derives complete closed-form Hodge SNFs for arbitrary complete multipartite
complexes Km1,...,mr in dimensions k = 0, 1 and for all r-dimensional cross-polytopes ♦r =
(S0)∗r (r ≥ 3) in dimensions k = 0, 1, 2, uncovering an exact 3-adic periodicity g3 = gcd(3, r) ∈
{1, 3} at k = 2 via a 4 × 4 lower-triangular similarity.
4. Theorem 5.1 combines Theorem 2.1(iii) with an explicit block similarity V −1(I+Lup d−1(∆n−2))V
and Alexander complement duality to give a self-contained, spectrum-free six-line matrix proof
of the Duval–Klivans–Martin simplex-skeleton critical group theorem [2] together with its exact
down-Laplacian dual SNF(Ldown d (∆(d) n−1)).
Honest Verification Scope. We distinguish three verification tiers transparently: (a) Analyti-
cal proofs in Sections 2–5 prove all four matrix-level theorems over Z for all parameters; (b) Exact
zero-float Python verification (src/python/verify_f115_simplicial_hodge.py, self-AST-audited
with ast_floats=0 and ast_divs=0) independently verifies 114 exact integer assertions across five
suites—including explicit matrix-multiplication checks of P (Im ⊗ M + Jm ⊗ Ir)Q, U Lup d−1(C(∆))U T ,
U −1N4(c)U , and V −1(I+Lup d−1(∆n−2))V , plus every row of Table 1—serialized to data/f115_exact_verification.json;
and (c) Auxiliary Lean 4.36.0 formalization (src/lean/SimplicialHodgeSNFCore.lean, standalone
Mathlib-free, compiled under -DwarningAsError=true with zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool) formally proves 20 constructive scalar Nat-arithmetic, divisibility,
and Pascal/Alexander binomial lemmas supporting Theorems 2.1–5.1. The Lean file certifies only
these 20 auxiliary scalar lemmas; all matrix-level unimodular equivalences, congruences, and simi-
larities are proved analytically and checked computationally in exact integer Python, not formalized
in Lean.
2

2 Exact Join Künneth Splitting and Universal Cone Congruence
Given two finite simplicial complexes ∆1 and ∆2 on disjoint ordered vertex sets (with all vertices
of ∆1 preceding those of ∆2), their simplicial join is ∆1 ∗ ∆2 = {σ ∪ τ : σ ∈ ∆1, τ ∈ ∆2}, where
dim(σ ∪ τ ) = dim(σ) + dim(τ ) + 1. Ordering (∆1 ∗ ∆2)k by grouping pairs (σ, τ ) ∈ (∆1)i × (∆2)j
with i + j = k − 1 gives the canonical integral isomorphism
˜Ck(∆1 ∗ ∆2) = ⨁
i+j=k−1
˜Ci(∆1) ⊗Z ˜Cj (∆2)
with boundary operator ∂k(σ ⊗ τ ) = (∂(1) i σ) ⊗ τ + (−1)i+1σ ⊗ (∂(2) j τ ). Writing C(∆) = {v} ∗ ∆
for the cone over ∆ (with v preceding all vertices of ∆) and Cs(∆) = ∆s−1 ∗ ∆ for the s-fold cone
(s ≥ 1), we obtain:
Theorem 2.1 (Exact Integral Join Künneth Splitting and Universal Cone Congruence). Let ∆, ∆1, ∆2
be finite simplicial complexes.
(i) Exact integral Künneth block decomposition: For every k ≥ −1, in the canonical join face
basis,
Laug k (∆1 ∗ ∆2) = ⨁
i+j=k−1
(
Laug i (∆1) ⊗ Ifj (∆2) + Ifi(∆1) ⊗ Laug j (∆2) ) . (1)
(ii) Iterated s-cone formula: For every s ≥ 1 and every k ≥ −1,
Laug k ( Cs(∆) ) = s⨁
j=0
(
Laug k−j (∆) + sIfk−j (∆)
)⊕(s j) , (2)
where summands with k − j < −1 or fk−j (∆) = 0 are empty. In particular, for the full
(n − 1)-simplex ∆n−1 = Cn({∅}), Laug k (∆n−1) = nI( n k+1) for all −1 ≤ k ≤ n − 1.
(iii) Universal Cone Up-Laplacian GL(Z)-Congruence: For every d ≥ 1, ordering (C(∆))d−1 =
∆d−1 ⊔ ({v} ∗ ∆d−2), the unimodular matrix
U =
(Ifd−1(∆) 0
∂∆ d−1 Ifd−2(∆)
)
∈ GLfd−1(C(∆))(Z)
satisfies the exact integral congruence
U Lup d−1 ( C(∆) ) U T = ( Ifd−1(∆) + Lup d−1(∆) ) ⊕ 0fd−2(∆). (3)
Proof. (i) Write ∂ = ∂(1) ⊗ I + ε ⊗ ∂(2), where ε(σ) = (−1)i+1σ on ˜Ci(∆1). Notice that ε is
symmetric (εT = ε, ε2 = I) and anticommutes with both ∂(1) and (∂(1))T : for σ ∈ (∆1)i, ∂(1)(εσ) =
(−1)i+1∂(1)σ = −ε(∂(1)σ). Computing ∂T ∂ + ∂∂T on ˜Ci(∆1) ⊗ ˜Cj (∆2):
∂T ∂ = ( (∂(1))T ∂(1)) ⊗ I + I ⊗ ( (∂(2))T ∂(2)) + ( (∂(1))T ε ) ⊗ ∂(2) + ( ε∂(1)) ⊗ (∂(2))T ,
∂∂T = ( ∂(1)(∂(1))T ) ⊗ I + I ⊗ ( ∂(2)(∂(2))T ) + ( ∂(1)ε ) ⊗ (∂(2))T + ( ε(∂(1))T ) ⊗ ∂(2).
Because (∂(1))T ε + ε(∂(1))T = 0 and ε∂(1) + ∂(1)ε = 0, every off-diagonal cross-term connecting
distinct (i, j) pairs cancels identically over Z, leaving (1) (cf. [3, 7]).
(ii) For a single vertex {v}, f−1({v}) = f0({v}) = 1 and ∂0 = (1), so Laug −1 ({v}) = (1) and
Laug 0 ({v}) = (1). Applying (1) once gives Laug k (C(∆)) = (Laug k (∆) + I) ⊕ (Laug k−1(∆) + I), and
induction on s ≥ 1 yields (2). Applying (2) to the void complex {∅} (f−1 = 1, Laug −1 = (0)) gives
Laug k (∆n−1) = nI( n k+1).
3

(iii) Order (C(∆))d = ∆d ⊔ ({v} ∗ ∆d−1) and (C(∆))d−1 = ∆d−1 ⊔ ({v} ∗ ∆d−2). Because v
precedes every vertex of ∆, for any τ ∈ ∆d−1 we have ∂C(∆) d (v ∪ τ ) = τ − v ∪ ∂∆ d−1(τ ). Hence the
boundary matrix ∂C(∆) d takes the exact block form
∂C(∆) d =
(∂∆ d Ifd−1(∆)
0 −∂∆ d−1
)
.
Multiplying on the left by U =
( I 0
∂∆ d−1 I
)
(which has det(U ) = 1) and using ∂∆ d−1∂∆ d = 0 yields
U ∂C(∆) d =
(∂∆ d Ifd−1(∆)
0 0
)
.
Therefore U Lup d−1(C(∆))U T = (U ∂C(∆) d )(U ∂C(∆) d )T = (∂∆ d (∂∆ d )T + Ifd−1(∆)) ⊕ 0fd−2(∆), proving (3).
3 Universal m-Point Join and Suspension Factorization
Let Km denote the 0-dimensional simplicial complex consisting of m ≥ 2 isolated vertices (no edges);
its augmented Laplacians are Laug −1 (Km) = (m) and Laug 0 (Km) = Jm (the m × m all-ones matrix).
At m = 2, K2 = S0 and K2 ∗ ∆ = Σ∆ is the topological suspension of ∆.
Theorem 3.1 (Universal m-Point Join and Suspension Factorization).
(i) Universal matrix factorization over Z: For every integer m ≥ 2 and every integer matrix
M ∈ Zr×r (arbitrary, not necessarily symmetric), there exist explicit block-unimodular matrices
P, Q ∈ GLmr(Z) such that
P
(
Im ⊗ M + Jm ⊗ Ir
)
Q = Ir ⊕ M ⊕(m−2) ⊕ M (M + mIr). (4)
(ii) Exact m-point join Hodge recurrence: For every finite simplicial complex ∆, every m ≥ 2, and
every dimension k ≥ 0,
Laug k (Km ∗ ∆) ∼Z Ifk−1(∆) ⊕ ( Laug k (∆) + mIfk (∆) )
⊕
(
Laug k−1(∆) )⊕(m−2) ⊕ Laug k−1(∆) ( Laug k−1(∆) + mIfk−1(∆) ) . (5)
In particular, for the topological suspension Σ∆ = S0 ∗ ∆ (m = 2),
Laug k (Σ∆) ∼Z Ifk−1(∆) ⊕ ( Laug k (∆) + 2Ifk (∆) ) ⊕ Laug k−1(∆) ( Laug k−1(∆) + 2Ifk−1(∆) ) .
(iii) Exact harmonic nullity transfer: For every finite complex ∆, every m ≥ 2, and every k ≥ 0,
nullity
(
Laug k (Km ∗ ∆) ) = (m − 1) nullity ( Laug k−1(∆) ) . (6)
Proof. (i) View A = Im ⊗ M + Jm ⊗ Ir as an m × m array of r × r blocks, with M + Ir on the block
diagonal and Ir in every off-diagonal block. Apply six elementary block operations over Z (each
corresponding to left or right multiplication by a block-elementary matrix of determinant ±1):
1. Subtract block-row m from block-rows 1, . . . , m − 1. Block-row i (1 ≤ i ≤ m − 1) becomes
(0, . . . , M, . . . , 0 | −M ), while block-row m remains (Ir, . . . , Ir | M + Ir).
2. Add block-columns 1, . . . , m − 1 to block-column m. Block-column m becomes 0 in block-rows
1, . . . , m − 1, and M + mIr in block-row m.
4

E2*C5
(k=1)
E3*C5
(k=1)
E4*C5
(k=1)
E2*C5
(k=2)
E3*C5
(k=2)
E4*C5
(k=2)
0
5
10
15
20
25
Matrix order fk(Em * C5)
null=0
null=0
null=0
null=1
null=2
null=3
(a) Exact m-point factorization & nullity shift (Thm. 3.1)
Unit Ifk − 1
Shifted Lk + mI
Copies L⊕(m − 2) k − 1
Quadratic Lk − 1(Lk − 1+mI)
C(C5)
d-1=0
C(C5)
d-1=1
C(T4)
d-1=0
C(T4)
d-1=1
C(T4)
d-1=2
C(S2)
d-1=0
C(S2)
d-1=1
C(S2)
d-1=2
0
2
4
6
8
10
12
Matrix order fd − 1(C(Δ))
5+1
5+5
4+1
4+4
1+4 4+1
6+4 4+6
(b) Universal cone congruence ULup d − 1UT (Thm. 2.1(iii))
Nonsingular I + Lup d − 1(Δ)
Zero block 0fd − 2(Δ)
Figure 1: (a) Block-dimension decomposition and exact harmonic nullity transfer nullity(Laug k (Km ∗
C5)) = (m − 1) nullity(Laug k−1(C5)) (Theorem 3.1). (b) Rank/nullity split realized by the ex-
plicit GL(Z)-congruence U Lup d−1(C(∆))U T = (I + Lup d−1(∆)) ⊕ 0fd−2(∆) (Theorem 2.1(iii)) across
C(C5), C(T4), C(S2).
3. For each i ∈ {2, . . . , m − 1}, subtract block-column 1 from block-column i (clearing (m, i) to
0 and placing −M at (1, i) while leaving (i, i) = M unchanged), and then add block-row i to
block-row 1 (restoring (1, i) = 0 without modifying block-row m). Now block-rows and block-
columns 2, . . . , m−1 are completely decoupled as M ⊕(m−2), leaving on blocks {1, m} the 2r ×2r
matrix
( M 0
Ir M +mIr
)
.
4. Subtract M × (block-row m) from block-row 1: the {1, m} block becomes
(
0 −M (M +mIr )
Ir M +mIr
)
.
5. Subtract (block-column 1) × (M + mIr) from block-column m: the {1, m} block becomes(
0 −M (M +mIr )
Ir 0
)
.
6. Negate block-row 1 and permute block-rows (m, 2, . . . , m−1, 1) and block-columns (1, 2, . . . , m−
1, m) to obtain Ir ⊕ M ⊕(m−2) ⊕ M (M + mIr).
(ii) By Theorem 2.1(i), since Laug −1 (Km) = (m) and Laug 0 (Km) = Jm, we have the exact direct
sum
Laug k (Km ∗ ∆) = ( Laug k (∆) + mIfk (∆) ) ⊕ ( Im ⊗ Laug k−1(∆) + Jm ⊗ Ifk−1(∆) ) .
Applying (4) to the second summand with M = Laug k−1(∆) yields (5).
(iii) Since every combinatorial Hodge Laplacian Laug j (∆) is symmetric positive semidefinite and
m ≥ 2, both Laug k (∆)+mI and Laug k−1(∆)+mI are strictly positive definite (hence nonsingular over Q).
Consequently, nullity(Laug k (∆) + mI) = 0 and nullity(M (M + mI)) = nullity(M ) for M = Laug k−1(∆).
Reading the total nullity off (5) gives 0+0+(m−2) nullity(M )+nullity(M ) = (m−1) nullity(M ).
4 Complete Multipartite Complexes and r-Dimensional Cross-Polytopes
For integers r ≥ 2 and m1, . . . , mr ≥ 2, the complete multipartite simplicial complex is the r-fold
join Km1,...,mr = Km1 ∗ · · · ∗ Kmr (whose 1-skeleton is the complete multipartite graph). When
m1 = · · · = mr = 2, ♦r = (S0)∗r is the boundary complex of the r-dimensional cross-polytope (a
triangulated (r − 1)-sphere: the 4-cycle for r = 2, the octahedron for r = 3, the 16-cell for r = 4).
Recall the elementary identity for any integers a, b and m ≥ 2:
aIm + bJm ∼Z



diag
(
|b|, 0m−1) if a = 0,
diag
(
g, |a|m−2, |a(a + mb)| g ) if a ⁄= 0, g = gcd(a, b). (7)
5

Theorem 4.1 (Complete Multipartite Complexes and r-Dimensional Cross-Polytopes).
(i) Complete multipartite complexes Km1,...,mr (r ≥ 2, mi ≥ 2, N = ∑r i=1 mi): In dimension
k = 0,
Laug 0 (Km1,...,mr ) ∼Z
r⨁
i=1
diag
(
1, (N − mi)mi−2, N (N − mi) ) . (8)
In particular, for balanced Kmr (mi = m), SNF(Laug 0 (Kmr )) = diag(1r, ((r−1)m)r(m−2), (r(r−
1)m2)r). In dimension k = 1, writing cij = N − mi − mj for each 1 ≤ i < j ≤ r,
Laug 1 (Km1,...,mr ) ∼Z ⨁
1≤i<j≤r
(
Imi ⊕ (cij Imi +Jmi )⊕(mj −2) ⊕ ( cij (cij +mj )Imi +(2cij +mi+mj )Jmi )) ,
(9)
where every summand diagonalizes over Z via (7). In particular, for balanced Kmr with r ≥ 3
(c = (r − 2)m > 0), each of the
(r
2
)
blocks is unimodularly equivalent over Z to the diagonal
matrix
diag
(
12m−2, c(m−2)2 , g, ( c(c + m) )2m−4, c(c + m) · r(r − 1)m2
g
)
,
where g = gcd(c(c + m), 2(c + m)) = (r − 1)m gcd((r − 2)m, 2).
(ii) r-Dimensional Cross-Polytopes ♦r = (S0)∗r (r ≥ 3): Setting ck = 2(r − 1 − k) and g3 =
gcd(3, r) ∈ {1, 3}, the exact integral Hodge SNFs in dimensions k = 0, 1, 2 are:
SNF
(
Laug 0 (♦r) ) = diag ( 1r, ( 4r(r − 1) )r) , (10)
SNF
(
Laug 1 (♦r) ) = diag ( 12(r 2), ( 2(c1 + 2) )(r 2), ( c1(c1 + 2)(c1 + 4) 2 )(r 2)) , (11)
SNF
(
Laug 2 (♦r) ) = diag ( 14(r 3), 2(r 3), ( (c2 + 2)(c2 + 4) )(r 3), ( g3(c2 + 2)(c2 + 4) )(r 3),
( c2(c2 + 2)(c2 + 4)(c2 + 6)
2g3
)(r 3))
. (12)
(At r = 3, c2 = 0, g3 = 3, and the final entry of (12) is 0, matching ˜β2(♦3) = 1.)
Proof. Iterating Theorem 2.1(i) across Km1,...,mr = Km1 ∗ · · · ∗ Kmr decomposes Laug k (Km1,...,mr )
into
( r
k+1
)
orthogonal blocks indexed by subsets S ⊆ {1, . . . , r} of size k + 1:
Laug k (Km1,...,mr ) = ⨁
S⊆{1,...,r}
|S|=k+1
(
cS I∏ i∈S mi + ∑
i∈S
I ⊗ · · · ⊗ Jmi ⊗ · · · ⊗ I
)
, cS :=
∑
j /∈S
mj . (13)
(i) For k = 0, each singleton S = {i} gives (N − mi)Imi + Jmi , which reduces via (7) (with b = 1,
so g = 1) to diag(1, (N − mi)mi−2, N (N − mi)), proving (8). For k = 1, each pair S = {i, j} (i < j)
has block Imj ⊗Mi +Jmj ⊗Imi where Mi = cij Imi +Jmi . Applying Theorem 3.1(i) with m = mj and
M = Mi gives Imi ⊕M ⊕(mj −2) i ⊕Mi(Mi +mj Imi ). Since J 2 mi = miJmi , expanding Mi(Mi +mj Imi ) =
(cij Imi + Jmi )((cij + mj )Imi + Jmi ) yields cij (cij + mj )Imi + (2cij + mi + mj )Jmi , proving (9). In the
balanced case mi = m with r ≥ 3, a + mb = c(c + m) + 2m(c + m) = (c + 2m)(c + m) = r(r − 1)m2
(multipartite_k1_top_factor).
(ii) Specializing (13) to m1 = · · · = mr = 2, every subset S of size k + 1 has the identical block
Mk(ck) = ckI2k+1 + J ⊕Kron(k+1) 2 where ck = 2(r − 1 − k) is even.
• k = 0: M0(c0) = c0I2 + J2 ∼Z diag(1, c0(c0 + 2)) = diag(1, 4r(r − 1)) (cross_k0_factor),
giving (10).
6

• k = 1: From (9) with mi = mj = 2, M1(c1) ∼Z I2 ⊕ (c1(c1 + 2)I2 + 2(c1 + 2)J2). Because
c1 = 2(r − 2) is even, gcd(c1(c1 + 2), 2(c1 + 2)) = 2(c1 + 2), and by (7), SNF(M1(c1)) =
diag(1, 1, 2(c1 + 2), c1(c1 + 2)(c1 + 4)/2) (note 2(c1 + 2) | c1(c1 + 2)(c1 + 4)/2 since 4 | c1(c1 + 4)),
giving (11).
• k = 2: Set c = c2 = 2(r−3) ≥ 0. Applying Theorem 3.1(i) (m = 2) to M2(c) = I2⊗M1(c)+J2⊗I4
gives M2(c) ∼Z I4 ⊕ N4(c), where N4(c) = M1(c)(M1(c) + 2I4). Let U2 =
( 1 −1
0 1
)
∈ GL2(Z), so
U −1 2 J2U2 = ( 2 0 1 0 ) and U4 = U2 ⊗ U2 ∈ GL4(Z) transforms M1(c) = cI4 + J2 ⊗ I2 + I2 ⊗ J2 into
the lower-triangular matrix
U −1 4 M1(c)U4 =


c + 4 0 0 0
1 c + 2 0 0
1 0 c + 2 0
0 1 1 c

 .
Multiplying U −1 4 M1(c)U4 by U −1 4 M1(c)U4 + 2I4 yields the exact lower-triangular matrix
U −1 4 N4(c)U4 =


(c + 4)(c + 6) 0 0 0
2(c + 4) (c + 2)(c + 4) 0 0
2(c + 4) 0 (c + 2)(c + 4) 0
2 2(c + 2) 2(c + 2) c(c + 2)

 .
Subtract row 2 from row 3 (producing (0, −(c + 2)(c + 4), (c + 2)(c + 4), 0)) and add column 3
to column 2 (making row 3 equal to (0, 0, (c + 2)(c + 4), 0) and row 4 equal to (2, 4(c + 2), 2(c +
2), c(c + 2))). Because c is even, c(c + 2)/2 ∈ Z and every entry in column 1 and row 4 is even;
pivoting on (4, 1) = 2 clears row 4 and column 1, splitting off 2 and leaving on rows {1, 2, 3}
and columns {2, 3, 4} the 3 × 3 matrix
(c + 2)(c + 4)


−2(c + 6) −(c + 6) − c(c+6) 2
−3 −2 −c
0 1 0

 .
Pivoting on entry (3, 2) = 1 splits off (c+2)(c+4) and leaves (c+2)(c+4) times
(
−2(c+6) −c(c+6)/2
−3 −c
)
.
This 2×2 integer matrix has determinant 2c(c+6)− 3 2 c(c+6) = 1 2 c(c+6) and entry gcd gcd(2(c+
6), c(c + 6)/2, 3, c) = gcd(3, c) = gcd(3, 2(r − 3)) = gcd(3, r) = g3 ∈ {1, 3} (cross_k2_g3_mod3).
Hence its SNF is diag(g3, c(c + 6)/(2g3)) (including c = 0, where g3 = 3 and c(c + 6)/(2g3) = 0).
Since 2 | (c + 2)(c + 4) and g3 | c(c + 6)/(2g3) whenever 3 | c (because c = 6t gives c(c + 6)/6 =
6t(t+1) divisible by 3), the divisibility chain 1 | 2 | (c+2)(c+4) | g3(c+2)(c+4) | c(c+2)(c+4)(c+6) 2g3
holds for every r ≥ 3. Taking
(r
3
)
identical copies establishes (12).
5 Elementary Matrix Proof of Simplex-Skeleton Duality
Let ∆(d) n−1 denote the d-skeleton of the (n − 1)-simplex on {0, 1, . . . , n − 1} (n ≥ 3, 1 ≤ d ≤ n − 2).
Duval, Klivans, and Martin [2] proved via shifted-complex homology and spectral/combinatorial
methods that its (d − 1)-dimensional critical group is Kd−1(∆(d) n−1) ∼= (Z/nZ)(n−2 d ). Theorem 2.1(iii)
yields an immediate six-line, spectrum-free matrix proof of both SNF(Lup d−1(∆(d) n−1)) and its exact
down-Laplacian dual SNF(Ldown d (∆(d) n−1)).
Theorem 5.1 (Simplex-Skeleton Critical Group and Up/Down Hodge Duality). For every integer
n ≥ 3 and every 1 ≤ d ≤ n − 2,
SNF
(
Lup d−1 ( ∆(d) n−1 )) = diag ( 1(n−2 d−1), n(n−2 d ), 0(n−1 d−1)) , (14)
SNF
(
Ldown d ( ∆(d) n−1 )) = diag ( 1(n−2 d ), n(n−2 d−1), 0(n−1 d+1)) . (15)
7

3 4 5 6 7 8 9 10
Cross-polytope parameter r (♢r = (S0)*r)
1.0
1.5
2.0
2.5
3.0
3.5
4.0
4.5
log10 (invariant factor)
(a) Cross-polytope Hodge SNFs & 3 ∣ r jumps (Thm. 4.1(ii))
k = 0 top: 4r(r − 1)
k = 1 top: c1(c1+2)(c1+4)/2
k = 2 6th: (c2+2)(c2+4)
k = 2 7th: g3(c2+2)(c2+4)
k = 2 top: c2⋯(c2+6)/(2g3)
0.0 0.2 0.4 0.6 0.8 1.0
Normalized nonzero factor index j/rank
0.0
0.5
1.0
1.5
2.0
2.5
3.0
log10 (sj)
(b) Multipartite & octahedral Hodge profiles (Thm. 4.1)
K3, 3, 3, Laug 0
K2, 3, 4, Laug 0
♢3, Laug 1
K3, 3, 3, Laug 1
Figure 2: (a) Growth of exact k = 0, 1, 2 invariant factors of Laug k (♦r) across 3 ≤ r ≤ 10 (The-
orem 4.1(ii)), highlighting the exact 3 | r periodicity (g3 = 3, gold markers at r = 3, 6, 9). (b)
Normalized nonzero Hodge SNF profiles of K3,3,3, K2,3,4, and ♦3 from Suite 5.
Proof. Identify ∆n−1 on {0, . . . , n − 1} as the cone C(∆n−2) with cone vertex 0 over ∆n−2 on
{1, . . . , n − 1}, and in turn ∆n−2 = C(∆n−3) with cone vertex 1 over ∆n−3 on {2, . . . , n − 1}. Notice
that Lup d−1(∆(d) n−1) = Lup d−1(∆n−1) depends only on ∂d. By Theorem 2.1(iii) applied to C(∆n−2),
Lup d−1(∆(d) n−1) ∼=GL(n d)(Z) ( I(n−1 d ) + Lup d−1(∆n−2) ) ⊕ 0(n−1 d−1).
By Theorem 2.1(ii), Laug d−1(∆n−2) = (n − 1)I(n−1 d ), so setting ∂′ = ∂∆n−2 d−1 gives
M := I(n−1 d ) + Lup d−1(∆n−2) = nI(n−1 d ) − (∂′)T ∂′.
Order the (d − 1)-faces of ∆n−2 as (∆n−3)d−1 (size
(n−2
d
)
) followed by {1} ∗ (∆n−3)d−2 (size
(n−2
d−1
)
),
and order the (d−2)-faces of ∆n−2 as (∆n−3)d−2 followed by {1}∗(∆n−3)d−3. Writing ∂′′ d−1 = ∂∆n−3 d−1
and ∂′′ d−2 = ∂∆n−3 d−2 , the cone boundary block structure gives
∂′ =
(
∂′′ d−1 I(n−2 d−1)
0 −∂′′ d−2
)
.
Define the unimodular matrix V =
( I(n−2 d ) 0
−∂′′ d−1 I(n−2 d−1)
)
∈ GL(n−1 d )(Z), with V −1 = ( I 0 ∂′′ d−1 I ) . Using
∂′′ d−2∂′′ d−1 = 0, we compute
∂′V =
(
0 I(n−2 d−1)
0 −∂′′ d−2
)
, (∂′)T (∂′V ) =
(
0 (∂′′ d−1)T
0 I(n−2 d−1) + (∂′′ d−2)T ∂′′ d−2
)
.
Multiplying on the left by V −1 gives
V −1(∂′)T ∂′V =
(
0 (∂′′ d−1)T
0 I(n−2 d−1) + ∂′′ d−1(∂′′ d−1)T + (∂′′ d−2)T ∂′′ d−2
)
.
By Theorem 2.1(ii) on ∆n−3, the (2, 2)-block is I + Laug d−2(∆n−3) = I + (n − 2)I = (n − 1)I(n−2 d−1).
Subtracting from nI(n−1 d ) yields the exact unimodular similarity
V −1M V =
(nI(n−2 d ) −(∂′′ d−1)T
0 I(n−2 d−1)
)
∼Z I(n−2 d−1) ⊕ nI(n−2 d ), (16)
8

d = 1 d = 2 d = 3 d = 4
0
1
2
3
4
5
6
7
Multiplicity of invariant factor n = 6
4
1
6
4 4
6
1
4
(a) Up/down multiplicity swap on Δ(d) 5  (Thm. 5.1)
multn(Lup d − 1) = (n − 2 d )
multn(Ldown d ) = (n − 2 d − 1)
1 2 3 4
Skeleton dimension d
2
4
6
8
10
Critical group exponent (n − 2 d ) in (ℤ/nℤ)(n − 2 d )
(b) Certified simplex-skeleton exponents via V−1MV
n = 4 (Δ(d) 3 )
n = 5 (Δ(d) 4 )
n = 6 (Δ(d) 5 )
n = 7 (Δ(d) 6 )
Figure 3: (a) Exact multiplicity swap between Lup d−1(∆(d) 5 ) and Ldown d (∆(d) 5 ) across d ∈ {1, 2, 3, 4}
(Theorem 5.1). (b) Critical group exponents
(n−2
d
)
in Kd−1(∆(d) n−1) ∼= (Z/nZ)(n−2 d ) certified across
n ∈ {4, 5, 6, 7} by explicit matrix verification of (16).
where the final equivalence simply adds (∂′′ d−1)T times the second block-row to the first. Adjoining
0(n−1 d−1) proves (14).
For (15), define the signed Alexander complement bijection Φk : (∆n−1)k → (∆n−1)n−2−k
sending σ ↦→ ¯σ = {0, . . . , n − 1} \ σ with sign ε(σ) = (−1)
∑
v∈σ v. For any τ ⊂ σ with σ \ τ = {x},
if x has position p in σ and position q in ¯τ = ¯σ ∪ {x}, then p + q = x (the number of vertices < x
in σ plus those in ¯σ equals x), so (−1)pε(σ) = (−1)qε(τ ). Hence the signed permutation matrices
Sd, Sd−1 satisfy Sd−1∂dST d = ∂T n−1−d, and therefore
Sd Ldown d (∆(d) n−1) ST d = Sd(∂T d ∂d)ST d = ∂n−1−d∂T n−1−d = Lup n−2−d(∆(n−1−d) n−1 ).
Replacing d by n−1−d in (14) and applying binomial symmetry
( n−2
n−2−d
)
=
(n−2
d
)
,
( n−2
n−1−d
)
=
(n−2
d−1
)
,
and
( n−1
n−2−d
)
=
(n−1
d+1
)
(simplex_alexander_duality) yields (15).
6 Exact Computational Verification and Showcase
The script src/python/verify_f115_simplicial_hodge.py executes 114 exact zero-float, zero-
true-division assertions (ast_floats=0, ast_divs=0) serialized to data/f115_exact_verification.json:
• Suite 1 (41 checks, Theorem 2.1): Exact join Künneth SNF equality across four multi-
dimensional joins (C4 ∗ P4, P4 ∗ T4, C5 ∗ K2, T4 ∗ K2), iterated cones C1, C 2 of C5 and T4, and ex-
plicit matrix-multiplication verification of the cone up-Laplacian congruence U Lup d−1(C(∆))U T =
(I + Lup d−1(∆)) ⊕ 0 across C(C5), C(T4), and C(S2) (det(U ) = 1).
• Suite 2 (39 checks, Theorem 3.1): Explicit construction and matrix verification of P, Q ∈
GLmr(Z) (det = ±1) satisfying (4) for m ∈ {2, 3, 4} on both non-symmetric and singular integer
matrices M , plus all 30 simplicial m-point joins Km ∗ C5, Km ∗ P4, and Km ∗ T4 across all
dimensions k ≥ 0, verifying (5) and (6).
• Suite 3 (13 checks, Theorem 4.1): Complete multipartite complexes K2,3,4, K3,3,3, K2,2,5, K2,3,3, K2,2,2,2
in dimensions k = 0, 1, plus all eight cross-polytope orders 3 ≤ r ≤ 10 in dimensions k = 0, 1, 2
including explicit verification of the lower-triangular similarity U −1 4 N4(c2)U4.
• Suite 4 (11 checks, Theorem 5.1): All simplex skeleta ∆(d) n−1 for n ∈ {4, 5, 6} (1 ≤ d ≤ n − 2)
and n = 7 (d ∈ {1, 2}, up to order 35), verifying (14)–(15) and explicit matrix equality (16) with
det(V ) = 1.
• Suite 5 (10 showcase assertions): Direct verification of every row of Table 1.
9

Table 1: Exact integral Smith normal forms of combinatorial Hodge, up-, and
down-Laplacians for ten representative simplicial complexes certified in Suite 5 of
data/f115_exact_verification.json (exponents denote multiplicities).
Complex & Operator Order Theorem Exact SNF over Z
Octahedron ♢3, Laug 1 12 Thm. 4.1(ii) (16, 83, 243)
Octahedron ♢3, Laug 2 8 Thm. 4.1(ii) (14, 2, 8, 24, 0)
16-cell ♢4, Laug 1 24 Thm. 4.1(ii) (112, 126, 966)
16-cell ♢4, Laug 2 32 Thm. 4.1(ii) (116, 24, 248, 1924)
K3,3,3, Laug 0 9 Thm. 4.1(i) (13, 63, 543)
K3,3,3, Laug 1 27 Thm. 4.1(i) (112, 33, 63, 186, 1623)
K2,3,4, Laug 0 9 Thm. 4.1(i) (15, 3, 45, 90, 1890)
Suspension Σ(C5), Laug 2 10 Thm. 3.1(ii) (17, 19, 95, 0)
Simplex skeleton ∆(2) 5 , Lup 1 15 Thm. 5.1 (14, 66, 05)
Simplex skeleton ∆(2) 5 , Ldown 2 20 Thm. 5.1 (16, 64, 010)
7 Open Problems and Disclosures
Three natural directions remain open: (1) characterizing the exact p-adic periodicity of SNF(Laug k (♦r))
for k ≥ 3 (extending the g3 = gcd(3, r) phenomenon at k = 2 to the 2k × 2k lower-triangular hyper-
cube operators U ⊗k 2 ); (2) determining whether the up-Laplacian critical group Kk(Km ∗ ∆) admits
an integral factorization analogous to Theorem 3.1(ii) for acyclic or Cohen–Macaulay complexes ∆;
and (3) extending the explicit block-similarity proof of Theorem 5.1 to shifted complexes [3] and
matroid independence complexes.
AI Disclosure, Funding, and Licensing (AIRR-FOUNDER-1.0). This research was conducted
by Lluis Eriksson as an independent researcher in Östersund, Sweden, with zero external funding and
no competing interests. In accordance with AIRR-FOUNDER-1.0, Google Antigravity assisted with
symbolic exploration, exact-integer verification scripting, Lean 4 scalar lemma formalization, figure
generation, and LATEX typesetting; all theorem statements, proof steps, and verification artifacts
were audited and certified by the author. The manuscript and figures are released under CC-BY-4.0,
data under CC0-1.0, and Python/Lean source code under the MIT License.
References
[1] Art M. Duval, Caroline J. Klivans, and Jeremy L. Martin. Simplicial matrix-tree theorems.
Transactions of the American Mathematical Society, 361(11):6073–6114, 2009.
[2] Art M. Duval, Caroline J. Klivans, and Jeremy L. Martin. Critical groups of simplicial complexes.
Annals of Combinatorics, 17(1):53–70, 2013.
[3] Art M. Duval and Victor Reiner. Shifted simplicial complexes are Laplacian integral. Transac-
tions of the American Mathematical Society, 354(11):4313–4344, 2002.
[4] Beno Eckmann. Harmonische Funktionen und Randwertaufgaben in einem Komplex. Commen-
tarii Mathematici Helvetici, 17:240–255, 1944.
[5] Joel Friedman. Computing Betti numbers via combinatorial Laplacians. Algorithmica, 21(4):331–
346, 1998.
[6] Allen Hatcher. Algebraic Topology. Cambridge University Press, Cambridge, 2002.
[7] Danijela Horak and Jürgen Jost. Spectra of combinatorial Laplace operators on simplicial
complexes. Advances in Mathematics, 244:303–336, 2013.
10

[8] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[9] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
11
