# Integral Smith Normal Forms of Levi Laplacians and Diameter-4 Distance Matrices of Affine Planes and Asymmetric 2-Designs

- **AIRR ID:** `ARR-2026-70DP5EWSMA89KT1Y` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We determine exact integral Smith normal forms (SNF) over Z for the Levi (point-block incidence) graphs Gamma(N) of asymmetric 2-(v, b, r, k, lambda) BIBDs and finite affine planes AG(2, q) across structural Laplacians (L, Q) and the diameter-4 distance matrix (D). First, for every 2-BIBD, bipartite sign-flipping yields Q(Gamma(N)) ~= L(Gamma(N)), Schur complementation away from p | k collapses L(Gamma(N)) ~_{Z_{(p)}} I_b (+) lambda L(K_v) (SNF_{Z_{(p)}} = (1^b, lambda, (lambda v)^{v-2}, 0)), and dual elimination for p nmid r localizes torsion into kr I_b - N^T N. Second, combining localizations via Z_{(p)}-idempotent parallel-class decomposition establishes globally over Z that every affine plane AG(2, q) (q >= 2) has SNF(L) = SNF(Q) = (1^{q^2+q}, q, (q^2)^{q^2-q-2}, (q^3)^q, 0), erasing composite prime-power torsion such as 2^2 in SNF(N(AG(2,4))). Third, for D(Gamma(AG(2, q))), exact spectral and F_2-rank decomposition yields d_1 = d_2 = 1, 2 | d_{i>=3}, the q = 2 nullity-5 singularity, signed determinant (-1)^{q^2}(q+1)(5q^3-16q^2+20q-8) 2^{2q^2+q-2} (q-2)^{q^2+q-1}, and odd-q SNF (1^2, 2^{q^2-1}, (2q-4)^{q^2+q-2}, 2(q-2)(q+1)(5q^3-16q^2+20q-8)) verified directly for q in {3,5,7}. Verified by 79/79 zero-float Python assertions and 16 Lean 4.36.0 core theorems.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Levi Laplacians and
Diameter-4 Distance Matrices of Aﬀine Planes and
Asymmetric 2-Designs
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We determine the exact integral Smith normal forms (SNF) over Z for the Levi (point–block
incidence) graphs Γ(N ) of asymmetric 2-(v, b, r, k, λ) balanced incomplete block designs (BIBDs)
and finite aﬀine planes AG(2, q) across both structural Laplacians (L, Q) and the diameter-
4 shortest-path distance matrix (D). While the Z-invariant factors of the incidence matrix
N ∈ {0, 1}v×b can separate non-isomorphic designs—for instance SNF(N ) = (111, 23, 6) on
PG(3, 2) versus (112, 22, 6) on Pasch-switched STS(15), or intermediate 2-torsion (19, 22, 45)
on composite AG(2, 4)—we prove three rigidity theorems showing how Γ(N ) separates design-
invariant arithmetic from p-local block intersection geometry.
First, for every asymmetric 2-(v, b, r, k, λ) BIBD, bipartite sign-flip gives Q(Γ(N )) ∼=Z
L(Γ(N )), Schur complementation away from p | k collapses L(Γ(N )) ∼Z(p) Ib ⊕ λL(Kv ) (com-
pletely independent of isomorphism class), and dual elimination when p ∤ r localizes torsion
into M (N ) = krIb − N ⊤N . Second, combining p ∤ q and p | q via Z(p)-idempotent parallel-
class decomposition establishes globally over Z that every aﬀine plane AG(2, q) of order q ≥ 2
satisfies SNF(L(Γ(AG(2, q)))) = SNF(Q(Γ(AG(2, q)))) = (1q2 +q , q, (q2)q2 −q−2, (q3)q , 0),
erasing composite intermediate prime-power torsion such as 22 at q = 4. Third, for the
diameter-4 distance matrix D(Γ(AG(2, q))), exact spectral and F2-rank decomposition gives
d1 = d2 = 1, 2 | di (i ≥ 3), the q = 2 nullity-5 singularity, closed-form signed determi-
nant (−1)q2 (q + 1)(5q3 − 16q2 + 20q − 8) 22q2 +q−2(q − 2)q2 +q−1, and the odd-q SNF formula
(12, 2q2 −1, (2q − 4)q2 +q−2, 2(q − 2)(q + 1)(5q3 − 16q2 + 20q − 8)) (verified directly for q ∈ {3, 5, 7},
with odd q ≥ 9 discussed in Section 5). Pure-integer Python verification passes 79/79 assertions
through q = 7 (ast_floats = 0, ast_divs = 0), supported by 16 Lean 4.36.0 core theorems
under -DwarningAsError=true.
1 Introduction and Related Work
Invariant factors of incidence matrices N ∈ {0, 1}v×b of finite geometries and 2-designs are classical
algebraic discriminants whose p-ranks distinguish non-isomorphic designs with identical parame-
ters [5, 2, 3]. Much less is understood about the global integral Smith normal form of the bipartite
Levi graph Γ(N ) on v + b vertices, where point and block degrees (r and k) differ whenever the
design is asymmetric (v < b, r > k). Critical-group studies of L(G) [1, 6] and signless Laplacians
Q(G) [4] have focused primarily on regular graphs or symmetric structures, leaving open the ques-
tion of which invariant factors of N survive in L(Γ(N )), Q(Γ(N )), and the shortest-path metric
D(Γ(N )).
1
AIRR.SCIENCE  ·  ARR-2026-70DP5EWSMA89KT1Y v1  [Frontier Mathematic...]  4 Dec 2026

We resolve this interplay systematically for asymmetric 2-(v, b, r, k, λ) BIBDs and finite aﬀine
planes AG(2, q) (v = q2, b = q2 + q, r = q + 1, k = q, λ = 1). Notice that M ∼R M ′ denotes
unimodular equivalence M ′ = U M V with U, V ∈ GLN (R) (and ∼=Z denotes congruence M ′ =
U M U ⊤), with nonzero invariant factors ordered s1 | s2 | · · · | srank. Section 2 establishes prime-
away Schur collapse and dual block localization (Theorem 2.1), illustrating why non-isomorphic
Steiner triple systems STS(13) (separated by Pasch-configuration counts 13 vs. 8 despite sharing
incidence SNF(N ) = (112, 3)) and STS(15) (separated by incidence 2-ranks 11 vs. 12) exhibit
completely invariant Levi Laplacians. Section 3 derives the exact global SNF of L(Γ(AG(2, q)))
and Q(Γ(AG(2, q))) for arbitrary order q ≥ 2 via local-global Z(p) module splitting (Theorem 3.1).
Section 4 solves the diameter-4 distance matrix D(Γ(AG(2, q))) (Theorem 4.1), and Section 5
summarizes our zero-float Python and Lean 4.36.0 verification artifacts.
2 Prime-Away Schur Collapse for Asymmetric 2-Designs
Let N ∈ {0, 1}v×b be the point–block incidence matrix of a 2-(v, b, r, k, λ) BIBD (k < v, λ ≥ 1), so
N 1b = r1v, 1⊤ v N = k1⊤ b , vr = bk, λ(v − 1) = r(k − 1), and N N ⊤ = (r − λ)Iv + λJv. Its bipartite
Levi graph Γ(N ) has Laplacian and signless Laplacian
L(Γ(N )) =
( rIv −N
−N ⊤ kIb
)
, Q(Γ(N )) =
(rIv N
N ⊤ kIb
)
.
Theorem 2.1 (Bipartite Switching and p-Local Schur Collapse). For every 2-(v, b, r, k, λ) BIBD
with incidence matrix N :
(i) Unconditionally over Z, diag(Iv, −Ib) L(Γ(N )) diag(Iv, −Ib) = Q(Γ(N )), so SNF(L(Γ(N ))) =
SNF(Q(Γ(N ))).
(ii) For every prime p ∤ k,
L(Γ(N )) ∼Z(p) Ib ⊕ λL(Kv), giving SNFZ(p) (L(Γ(N ))) = SNFZ(p)
(
1b, λ, (λv)v−2, 0 ) ,
matching the exact invariant factors (λ, (λv)v−2, 0) of λL(Kv). Consequently, every prime p ∤
k yields invariant factors depending solely on (v, b, λ), completely independent of isomorphism
class.
(iii) Dual elimination: for every prime p ∤ r,
L(Γ(N )) ∼Z(p) Iv ⊕ M (N ), M (N ) := krIb − N ⊤N.
In particular, whenever gcd(r, k) = 1, every prime p | k satisfies p ∤ r and is governed entirely
by the b × b block-intersection complement M (N ).
Proof. Part (i) follows directly by negating all b block rows and columns. For (ii), whenever p ∤ k,
k ∈ Z× (p) is invertible over the localization Z(p). Performing unimodular block elimination over Z(p)
on kIb via
(Iv k−1N
0 Ib
) ( rIv −N
−N ⊤ kIb
) ( Iv 0
k−1N ⊤ Ib
)
=
(rIv − k−1N N ⊤ 0
0 kIb
)
reduces the top-left v×v Schur complement using N N ⊤ = (r−λ)Iv +λJv and λ(v−1) = r(k−1) =⇒
rk − r + λ = λv (Lean 4 theorem bibd_schur_identity):
rIv − k−1N N ⊤ = k−1( (rk − r + λ)Iv − λJv ) = k−1λ(vIv − Jv) = k−1λL(Kv).
2

PG(3, 2)
2-rank(N) = 11
Pasch-Switched
2-rank(N) = 12
0
5
10
15
20
25
30Invariant-Factor Unit Count
11
28
12
28
(a) Non-Isomorphic STS(15): N Splits, L/Q Collapses
Unit count si(N) = 1 (11 vs 12)
Unit count si(L) = si(Q) = 1 (28 = 28)
(6,10,5,3,2) (7,14,6,3,2) STS(13) STS(15)
0
10
20
30
40
50Top Finite Factor stop(L) 36
42
39
45
(b) Top Finite Factor stop(L) Across Benchmark Designs
Figure 1: (a) Non-isomorphic STS(15) contrast: incidence matrix N separates PG(3, 2) (rankF2 =
11) from Pasch-switched STS(15) (rankF2 = 12), whereas Theorem 2.1(ii) forces identical unit
counts 28 = 28 in SNF(L) and SNF(Q). (b) Observed top finite invariant factor stop(L) across the
k = 3 asymmetric BIBD benchmarks in Table 1.
Since k ∈ Z× (p) and SNF(λL(Kv)) = (λ, (λv)v−2, 0), kIb ∼Z(p) Ib and k−1λL(Kv) ∼Z(p) λL(Kv),
giving SNFZ(p) (1b, λ, (λv)v−2, 0) over Z(p) (with p-divisibility inherited from both λ and v, e.g. 513
at p = 5 in STS(15)).
For (iii), whenever p ∤ r, r ∈ Z× (p), so symmetrically eliminating rIv via
( Iv 0
r−1N ⊤ Ib
)
on the
left and
(Iv r−1N
0 Ib
)
on the right yields rIv ⊕ (kIb − r−1N ⊤N ) ∼Z(p) Iv ⊕ (krIb − N ⊤N ).
Figure 1 illustrates a striking consequence on STS(15) (2-(15, 35, 7, 3, 1)): PG(3, 2) has incidence
SNF(N ) = (111, 23, 6) whereas a single Pasch switch yields (112, 22, 6), yet because 2 ∤ k = 3, Theo-
rem 2.1(ii) forces SNF(L) and SNF(Q) to agree identically at p = 2 (and globally, (128, 38, 4513, 0)).
3 Exact Global Laplacian SNF of Aﬀine Planes AG(2, q)
Let AG(2, q) be any finite aﬀine plane of order q ≥ 2 (Desarguesian or non-Desarguesian): v = q2
points, b = q2 + q lines partitioned into q + 1 parallel classes of q mutually disjoint lines each,
r = q + 1, k = q, λ = 1, and gcd(r, k) = gcd(q + 1, q) = 1.
Theorem 3.1 (Global AG(2, q) Levi Laplacian Classification). For every aﬀine plane AG(2, q) of
order q ≥ 2, the integral Smith normal form over Z of both L(Γ(AG(2, q))) and Q(Γ(AG(2, q)))
depends solely on q:
SNF
(
L(Γ(AG(2, q)))
)
= SNF
(
Q(Γ(AG(2, q)))
)
=
(
1q2+q, q, (q2)q2−q−2, (q3)q, 0 ) .
In particular, for composite orders q = ps (s ≥ 2), all intermediate p-rank torsion present in
SNF(N ) disappears globally in L(Γ) and Q(Γ).
Proof. Because q2 + q + 1 + (q2 − q − 2) + q + 1 = 2q2 + q matches the vertex count (Lean 4
ag_snf_factor_count), we determine SNFZ(p) (L) at every prime p via the local-global principle.
3

Step 1 (p ∤ q): Since λ = 1 and k = q, Theorem 2.1(ii) gives L(Γ(AG(2, q))) ∼Z(p) Ib ⊕ L(Kq2 ).
Because SNF(L(Kq2 )) = (1, (q2)q2−2, 0) and q2 ∈ Z× (p), SNFZ(p) (L) = (12q2+q−1, 0) for every prime
p ∤ q.
Step 2 (p | q): Since gcd(q+1, q) = 1, p ∤ r = q+1, so Theorem 2.1(iii) gives L(Γ) ∼Z(p) Iq2 ⊕MAG(q)
with MAG(q) = q(q + 1)Ib − N ⊤N . Ordering the b = q(q + 1) lines by the q + 1 parallel classes,
two distinct lines in the same class are disjoint (dot product 0) while two lines in different classes
intersect in a unique point (dot product 1). Hence
N ⊤N = qIb + (Jq+1 − Iq+1) ⊗ Jq, MAG(q) = q2Ib + Iq+1 ⊗ Jq − Jb = q2Ib − (Jq+1 − Iq+1) ⊗ Jq.
Within each class c ∈ {0, . . . , q}, apply the unimodular matrices Uq, Vq ∈ SLq(Z) where Uq replaces
row 0 by the class row sum 1⊤ q (fixing rows 1 . . . q − 1) and Vq subtracts column 0 from columns
1 . . . q − 1 (fixing column 0). Because Uq(q2Iq)Vq = q2Iq and Uq(−Jq)Vq vanishes outside column 0
where it equals (−q, −1, . . . , −1)⊤, permuting the (q +1) class-0 indices ahead of the (q +1)(q −1) =
q2 − 1 difference indices transforms (Iq+1 ⊗ Uq)MAG(q)(Iq+1 ⊗ Vq) integrally into the 2 × 2 block
lower-triangular matrix
R =
( (q2 + q)Iq+1 − qJq+1 0
−(Jq+1 − Iq+1) ⊗ 1q−1 q2Iq2−1
)
.
Inside each class c, rows (c, 1 . . . q − 1) are identical in the left block, so subtracting row (c, 1) from
rows (c, 2 . . . q−1) and adding columns (c, 2 . . . q−1) back into column (c, 1) splits off (q+1)(q−2) =
q2 − q − 2 isolated diagonal entries q2, leaving a 2(q + 1) × 2(q + 1) system
~R =
((q2 + q)Iq+1 − qJq+1 0
Iq+1 − Jq+1 q2Iq+1
)
.
Since p | q =⇒ (q + 1) ∈ Z× (p), the orthogonal projections Π0 = 1 q+1 Jq+1 and Π1 = Iq+1 − Π0 lie in
Z(q+1)×(q+1) (p) , giving the exact Z(p)-module splitting Zq+1 (p) = Z(p)1q+1 ⊕ kerZ(p) (1⊤ q+1) of ranks 1 + q.
Restricting ~R to each summand acts via:
• on Z(p)1q+1 (Jq+1 = q + 1):
( 0 0
−q q2
)
∼Z(p)
(q 0
0 0
)
;
• on kerZ(p) (1⊤ q+1) (Jq+1 = 0, rank q): q copies of
(q(q + 1) 0
1 q2
)
∼Z(p)
(1 0
0 q3(q + 1)
)
∼Z(p)
(1 0
0 q3
)
.
Reassembling all blocks with Iq2 from Theorem 2.1(iii) gives SNFZ(p) (L) =
SNFZ(p)
(
1q2+q, q, (q2)q2−q−2, (q3)q, 0 ) for every p | q, which combined with Step 1 yields the
claimed global SNF over Z.
4 Exact Spectrum, Determinant, and SNF of D(Γ(AG(2, q)))
The Levi graph Γ(AG(2, q)) has diameter 4: any two distinct points lie on a unique line (distance 2);
a non-incident point–line pair (x, ℓ) admits any non-parallel line through x meeting ℓ (distance 3);
two non-parallel lines intersect (distance 2); and two distinct parallel lines are joined via any
4

AG(2,2) AG(2,3) AG(2,4) AG(2,5) AG(2,7)
0
10
20
30
40
50Invariant-Factor Multiplicity
(a) Exact Multiplicities in SNF(L(Γ(AG(2, q))))
1-factors (q2 + q)
q2-factors (q2 − q − 2)
q- and q3-factors (q + 1)
SNF(N) (v = 16) SNF(L) Nonzero (35)
0
5
10
15
20
25
30
35
40Invariant-Factor Count
22
4, 1610, 644
(b) Composite q = 4: 2-Torsion in N Vanishes in L(Γ)
Unit (1)
Intermediate 2-torsion (22 in N)
Pure 4-powers (4k)
Figure 2: (a) Exact global invariant-factor multiplicities of L(Γ(AG(2, q))) through q = 7. (b)
Collapse of intermediate 2-torsion on composite q = 4: SNF(N ) = (19, 22, 45) versus pure 4-power
global torsion SNF(L) = (120, 4, 1610, 644, 0).
transversal line (distance 4). Ordering lines by parallel classes gives the exact (q2+q+q2) = (2q2+q)-
order distance matrix
D(Γ(AG(2, q))) =
( 2Jv − 2Iv 3Jv,b − 2N
3Jb,v − 2N ⊤ 2Jb + 2(Iq+1 ⊗ Jq) − 4Ib
)
.
Theorem 4.1 (Diameter-4 Aﬀine-Plane Distance Spectrum, Determinant, and Parity SNF). For
every aﬀine plane AG(2, q) of order q ≥ 2:
(i) Exact spectrum over R: D(Γ(AG(2, q))) has eigenvalue 2(q − 2) with multiplicity q (on
{0v} × (ker 1⊤ q+1 ⊗ 1q)); q2 − 1 paired quadratic blocks λ2 + 6λ − 4(q − 2) = 0 (eigenvalues
−3 ± √4q + 1, each of multiplicity q2 − 1); and the 2 Perron eigenvalues of
P2(q) =
( 2q2 − 2 3q2 + q − 2
3q2 − 2q 2q2 + 4q − 4
)
, det P2(q) = −(q + 1)(5q3 − 16q2 + 20q − 8).
(ii) Exact signed determinant and q = 2 singularity: For q = 2, D(Γ(AG(2, 2))) has nullity
q2 + q − 1 = 5 (specifically SNF = (12, 22, 8, 05)). For every q ≥ 2,
det D(Γ(AG(2, q))) = (−1)q2 (q + 1)(5q3 − 16q2 + 20q − 8) 22q2+q−2(q − 2)q2+q−1.
(iii) Integral SNF parity and odd-q closure: rankF2 (D) = 2 unconditionally, forcing d1 =
d2 = 1 and 2 | di for all 3 ≤ i ≤ 2q2 + q. Moreover, each (yj , N ⊤yj ) block acts integrally
via A2(q) =
(−2 −2q
−2 −4
)
(SNF(A2) = (2, 2|q − 2|)); for all verified odd prime powers (q ∈
{3, 5, 7}),
SNF(D(Γ(AG(2, q)))) =
(
12, 2q2−1, (2q − 4)q2+q−2, 2(q − 2)(q + 1)(5q3 − 16q2 + 20q − 8) ) .
Proof. (i)–(ii) First, for every w = u⊗1q with 1⊤ q+1u = 0 (dim = q), each parallel class partitions all
q2 points so N (u ⊗ 1q) = (∑ c uc)1v = 0 and Jbw = 0; hence D(0v, w) = (0v, (2q − 4)w), producing
5

2 3 4 5 7
Affine plane order q
0
10
20
30
40
50
60
70
80log10 |det D|
det=0
(null=5)
8.0
18.8
33.1
73.4
(a) Exact |det D(Γ(AG(2, q)))| (q = 2 Nullity 5)
log10 |det D| (q ≥ 3)
q = 2: det D = 0 (null = 5)
2 3 4 5 7
Affine plane order q
100
101
102
103
104
105
106
Invariant-Factor Magnitude (log, q ≥ 3)
344
680
11,412
85,040
q = 2: det D = 0,
2|q − 2| = 0 (null = 5)
(b) Parallel-Class Modulus 2|q − 2| vs. Top Factor stop(D)
Top factor stop(D) (q ≥ 3)
Parallel-class modulus 2|q − 2| (q ≥ 3)
Figure 3: (a) Growth of log10 | det D(Γ(AG(2, q)))| showing the q = 2 nullity-5 singularity. (b)
Parallel-class middle torsion 2|q − 2| versus top invariant factor stop(D) across q = 3, 4, 5, 7 (q = 2
vanishes identically).
eigenvalue 2(q − 2) with multiplicity q (vanishing at q = 2). Second, since N N ⊤ = qIv + Jv acts
as qI on ker(1⊤ v ) (dim = q2 − 1) and N ⊤N = qIb + (Jq+1 − Iq+1) ⊗ Jq acts as qI on ker(Iq+1 ⊗ 1⊤ q )
(dim = (q + 1)(q − 1) = q2 − 1), every orthogonal vector yj ∈ ker(1⊤ v ) forms a D-invariant 2-plane
span{(yj , 0), (0, N ⊤yj )} on which D acts via A2(q) =
(−2 −2q
−2 −4
)
. Its characteristic polynomial
is λ2 + 6λ − 4(q − 2) (Lean 4 distance_a2_charpoly) and det A2(q) = −4(q − 2) (vanishing once
per pair at q = 2, yielding nullity q + (q2 − 1) = 5 at q = 2). Third, on span{(1v, 0), (0, 1b)}, D
induces P2(q) whose determinant equals −(q + 1)(5q3 − 16q2 + 20q − 8) (Lean 4 distance_p2_det).
Multiplying (2(q − 2))q · (−4(q − 2))q2−1 · det P2(q) yields exact signed determinant (−1)q2 (q +
1)(5q3 − 16q2 + 20q − 8) 22q2+q−2(q − 2)q2+q−1 (notice (5 · 23 − 16 · 22 + 20 · 2 − 8) = 8 prevents any
odd factor shared between q − 2 and the cubic).
(iii) Any incident point–line pair (x, ℓ) furnishes a principal 2 × 2 submatrix
(0 1
1 0
)
of determi-
nant −1, forcing d1 = d2 = 1. Simultaneously, because Γ(AG(2, q)) is bipartite, distances within
the same vertex part are even and across opposite parts are odd, so D ≡
( 0 Jv,b
Jb,v 0
)
(mod 2) has
exact F2-rank 2, forcing 2 | di for all i ≥ 3, while SNF(A2) = (2, 2|q − 2|) isolates q2 − 1 copies of 2
and couples the q2 + q − 1 factors of 2|q − 2| with P2(q) (checked exactly at odd q = 3, 5, 7, whereas
composite even q = 4 shifts one power of 2 to yield (12, 214, 418, 8, 680) since 23 | 136).
5 Computational Verification and Honest Boundary
Script verify_f138_affine_plane_bibd_levi_snf.py verifies 79/79 pure-integer
Bareiss and Euclidean SNF assertions (ast_floats = 0, ast_divs = 0) recorded in
data/f138_verification_results.json (summarized in Table 1), covering STS(13)A,B ,
STS(15)PG(3,2) vs. STS(15)Pasch (including L, Q, D), λ = 2 BIBDs (7, 14, 6, 3, 2) and (6, 10, 5, 3, 2),
and AG(2, q) through q = 7 (computing full SNF(N ), SNF(L), SNF(Q), SNF(D) directly in-
script up to 105 × 105, plus MAG checks). Furthermore, AffinePlaneBIBDSNFCore.lean
6

proves 16 public algebraic, determinant, and exponent-balance identities under Lean 4.36.0
(-DwarningAsError=true, axioms strictly within [propext, Quot.sound]), without formaliz-
ing matrix SNF algorithms inside Lean; additionally, the final 2 × 2 integer coupling inside
SNF(D(Γ(AG(2, q)))) for odd q ≥ 9 rests on verified q ∈ {3, 5, 7} computations alongside the
proved F2-rank, signed determinant, and A2(q) invariants.
Table 1: Selected verified exact invariant spectra from f138_verification_results.json.
Design / Plane (v + b) SNF(N ) SNF(L(Γ)) = SNF(Q(Γ)) SNF(D(Γ))
STS(13)A,B (39) (112, 3) (124, 33, 3911, 0) –
STS(15)PG(3,2) (50) (111, 23, 6) (128, 38, 4513, 0) (12, 247, 1498)
STS(15)Pasch (50) (112, 22, 6) (128, 38, 4513, 0) (12, 247, 1498)
BIBD(7, 14, 6, 3, 2) (21) (14, 22, 6) (112, 32, 6, 425, 0) –
BIBD(6, 10, 5, 3, 2) (16) (15, 3) (110, 6, 364, 0) –
AG(2, 2) (10) (13, 2) (16, 2, 82, 0) (12, 22, 8, 05)
AG(2, 3) (21) (16, 33) (112, 3, 94, 273, 0) (12, 218, 344)
AG(2, 4) (36) (19, 22, 45) (120, 4, 1610, 644, 0) (12, 214, 418, 8, 680)
AG(2, 5) (55) (115, 510) (130, 5, 2518, 1255, 0) (12, 224, 628, 11412)
AG(2, 7) (105) (128, 721) (156, 7, 4940, 3437, 0) (12, 248, 1054, 85040)
References
[1] Roland Bacher, Pierre de la Harpe, and Tatiana Nagnibeda. The lattice of integral flows and
the lattice of integral cuts on a finite graph. Bulletin de la Société Mathématique de France,
125(2):167–198, 1997.
[2] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[3] David B. Chandler, Peter Sin, and Qing Xiang. The invariant factors of the incidence matrices
of points and subspaces in PG(n, q) and AG(n, q). Transactions of the American Mathematical
Society, 358(11):4935–4957, 2006.
[4] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs.
Linear Algebra and its Applications, 423(1):155–171, 2007.
[5] Eric S. Lander. Symmetric Designs: An Algebraic Approach, volume 74 of London Mathematical
Society Lecture Note Series. Cambridge University Press, 1983.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
7
