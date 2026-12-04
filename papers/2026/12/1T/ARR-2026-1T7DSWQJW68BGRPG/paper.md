# Universal Incidence-Schur Duality for Line-Graph and k-Subdivision Smith Normal Forms: Exact Prime-Local Critical Group Isomorphisms, Complete Line-Graph Signless Laplacian Laws for K_n and K_{d,d}, and Exact k-Subdivision Invariant-Factor Lifting

- **AIRR ID:** `ARR-2026-1T7DSWQJW68BGRPG` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-03

## Abstract

We establish a unified integral Smith normal form (SNF) framework for the Laplacian L and signless Laplacian Q of line graphs L(G) and the Laplacian of uniform k-subdivisions S_k(G). First, for any connected d-regular simple graph G on n vertices and m = nd/2 edges, block-Schur complement factorizations over Z and Z_{(p)} yield short, unified proofs of prime-local duality coker(L(L(G)))_{tors,(p)} ~= coker(Q(G) + (2d - 2)I_n)_{(p)} for every prime p not dividing 2d and coker(Q(L(G)))_{(p)} ~= coker(Q(G) + (2d - 4)I_n)_{(p)} for every prime p not dividing 2d - 4, together with exact GL_m(Z) compression via two edge-disjoint spanning trees in regular bipartite graphs. Second, using odd-unicyclic spanning-subgraph packings and block reduction, we derive complete closed-form integral SNFs for both L(L(K_n)) and Q(L(K_n)) (n >= 4), exposing an exact odd/even 2-adic prefix dichotomy and (3n - 8) invariant-factor scaling in Q(L(K_n)). Third, via an 8x8 unimodular core reduction, we derive complete closed-form integral SNFs for both L(L(K_{d,d})) and Q(L(K_{d,d})) (d >= 2), revealing the exact even-d intermediate 2-adic factor (2d - 4)(3d - 4)/2 in Q(L(K_{d,d})). Fourth, for any connected simple graph G and every k >= 1, cycle-space Gram scaling C(S_k(G))C(S_k(G))^T = k C(G)C(G)^T yields the exact k-subdivision invariant-factor lifting law for Jac(S_k(G)) and SNF(L(S_k(G))). All statements are backed by 89 zero-float, zero-division (AST-audited) exact integer Euclidean SNF checks and 23 standalone constructive Lean 4.36.0 natural-number lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Incidence–Schur Duality for Line-Graph
and k-Subdivision Smith Normal Forms:
Exact Prime-Local Critical Group Isomorphisms,
Complete Line-Graph Signless Laplacian Laws for Kn
and Kd,d, and Exact k-Subdivision Invariant-Factor
Lifting
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 3, 2026
Abstract
We establish a uniﬁed integral Smith normal form (SNF) framework linking the Lapla-
cian L(G) and signless Laplacian Q(G) of a ﬁnite graph G to the corresponding operators
on its line graph L(G) and k-subdivision Sk(G). First, using a three-line incidence–Schur
block identity, we prove Universal Incidence–Schur Duality (Theorem 2.1) for every d-regular
graph G (n vertices, m = nd/2 edges, d ≥ 3): (i) for every prime p ∤ 2d, the p-Sylow critical
groups satisfy Jac(L(G))(p) ∼= Jac(G)(p); (ii) for every prime p ∤ (2d − 4), the line-graph
signless Laplacian satisﬁes coker(Q(L(G)))(p) ∼= coker(Q(G) + (2d − 4)In)(p); and (iii) when-
ever G is d-regular bipartite (d ≥ 4) admitting two edge-disjoint spanning trees T1, T2, both
L(L(G)) and Q(L(G)) are integrally similar over GLm(Z) to (2d)Im−2(n−1) ⊕ BL(G) and
(2d − 4)Im−2(n−1) ⊕ BQ(G). Second, applying explicit edge-disjoint odd-unicyclic spanning
packings of Kn and spanning-tree packings of Kd,d, we derive complete closed-form integral
SNFs for BOTH L(L(Kn)) and Q(L(Kn)) across all n ≥ 4 (Theorem 3.1) and BOTH
L(L(Kd,d)) and Q(L(Kd,d)) across all d ≥ 2 (Theorem 4.1), exposing sharp odd/even
2-adic parity splits in Q(L(Kn)) and Q(L(Kd,d)). Third, via cycle-space Gram duality
C(Sk(G))C(Sk(G))T = k C(G)C(G)T , we prove the Universal Exact k-Subdivision Lift-
ing Law (Theorem 5.1): for every connected graph G with Betti number β = m − n + 1
and nontrivial critical-group invariant factors 1 < s1 | · · · | sr , one has Jac(Sk(G)) ∼=
(Z/kZ)β−r ⊕ ⨁r i=1 Z/(ksi)Z for all k ≥ 1. Core N-arithmetic multiplicity, bound, and divis-
ibility laws (23/23 lemmas) are machine-checked in a standalone Mathlib-free Lean 4.36.0
core (0 Classical.choice, 0 sorryAx, -DwarningAsError=true), and every matrix theo-
rem is independently cross-veriﬁed by an AST-audited zero-ﬂoat, zero-division Python suite
across 89 exact checks.
MSC 2020: 05C50, 05C76, 15A21, 15B36.
Keywords: line graph; subdivision graph; Smith normal form; critical group; signless Lapla-
cian; Schur complement; Lean 4 formalization.
1 Introduction
For a ﬁnite connected simple graph G = (V, E) with n = |V | vertices, m = |E| edges, and
unoriented vertex–edge incidence matrix B = B(G) ∈ {0, 1}n×m, the classical graph Laplacian
L(G) = ∆(G) − A(G) and signless Laplacian Q(G) = ∆(G) + A(G) = BBT encode two
1
AIRR.SCIENCE  ·  ARR-2026-1T7DSWQJW68BGRPG v1  [math.CO]  3 Dec 2026

fundamental integral lattices [1, 6, 8]. The torsion subgroup of coker(L(G)) = Zn/L(G)Zn
is the critical (sandpile/Jacobian) group Jac(G), whose cyclic decomposition is determined by
the integral Smith normal form SNF(L(G)) = diag(s1, . . . , sn−1, 0) (s1 | · · · | sn−1, | Jac(G)| =∏n−1
i=1 si = τ (G), the spanning-tree count of G) [3, 4, 7].
Two of the most classical graph transformations are the line graph L(G) (vertex set E, two
edges adjacent when they share an endpoint) and the k-subdivision Sk(G) (replacing every edge
of G by a path of length k ≥ 1). Berget, Manion, Maxwell, Potechin, and Reiner [2] investigated
the critical group Jac(L(G)) of line graphs of regular graphs, and Levine [5] established exact
quotient relations for directed line graphs of regular digraphs. However, the signless Laplacian
Q(L(G)) of line graphs of regular graphs has not received an analogous prime-local duality
or closed-form SNF classiﬁcation, and an elementary uniﬁed matrix treatment encompassing
L(L(G)), Q(L(G)), and L(Sk(G)) simultaneously has been lacking.
Main contributions. Using the incidence identities BBT = Q(G) and BT B = A(L(G)) +
2Im, we establish four interlocking theorems:
1. Universal Incidence–Schur Duality (Theorem 2.1): For every d-regular graph G
(d ≥ 3), exact (n + m) × (n + m) block Schur complements yield elementary three-line
proofs of both the p-local critical group isomorphism Jac(L(G))(p) ∼= Jac(G)(p) (p ∤ 2d) and
the new signless-Laplacian duality coker(Q(L(G)))(p) ∼= coker(Q(G) + (2d − 4)In)(p) (p ∤
(2d − 4)). Whenever G is d-regular bipartite (d ≥ 4) admitting two edge-disjoint spanning
trees, exact GLm(Z) similarity compresses both L(L(G)) and Q(L(G)) to 2(n−1)×2(n−1)
cores.
2. Complete Classiﬁcation of L(Kn) (Theorem 3.1): Exploiting two edge-disjoint odd-
unicyclic spanning subgraphs of Kn (n ≥ 5), we establish the exact closed-form integral
SNFs of both L(L(Kn)) and Q(L(Kn)) across all n ≥ 4, resolving the odd/even 2-adic
preﬁx dichotomy ((1n−1, 4) versus (1n−2, 22)) and the (3n − 8) signless-Laplacian factor.
3. Complete Classiﬁcation of L(Kd,d) (Theorem 4.1): Exploiting two edge-disjoint
spanning trees of Kd,d (d ≥ 4), we prove the exact closed-form SNFs of both L(L(Kd,d))
and Q(L(Kd,d)) for all d ≥ 2, exposing a sharp odd/even 2-adic splitting in Q(L(Kd,d))
(an extra factor (2d−4)(3d−4) 2 at even d ≥ 4).
4. Universal Exact k-Subdivision Lifting (Theorem 5.1): Using cycle-space Gram
duality C(Sk(G))C(Sk(G))T = k C(G)C(G)T , we prove for every connected graph G and
every k ≥ 1 the exact closed-form SNF of L(Sk(G)) directly in terms of SNF(L(G)) and
the cycle rank β = m − n + 1.
2 Universal Incidence–Schur Duality for Line Graphs
Throughout, A ∼Z B denotes unimodular equivalence over Z, A ≈Z B denotes integral similarity
(B = XAX −1, X ∈ GLm(Z)), and M(p) := M ⊗Z Z(p) denotes localization at a prime p. Recall
that for any d-regular graph G on n vertices with m = nd/2 edges, every vertex of L(G) has
degree 2d − 2, and since BT B = A(L(G)) + 2Im,
L(L(G)) = (2d−2)Im−A(L(G)) = 2dIm−BT B, Q(L(G)) = (2d−2)Im+A(L(G)) = (2d−4)Im+BT B.
(1)
Theorem 2.1 (Universal Incidence–Schur Duality and Bipartite Tree Compression). Let G be
a connected d-regular simple graph on n vertices with m = nd/2 edges (d ≥ 3) and unoriented
incidence matrix B ∈ {0, 1}n×m. Then:
2

(i) Laplacian Prime-Local Duality: For every prime p ∤ 2d,
coker
(
L(L(G))
)
(p)
∼= coker ( L(G) ) (p), and hence Jac ( L(G) ) (p) ∼= Jac(G)(p). (2)
(ii) Signless Laplacian Prime-Local Duality: For every prime p ∤ (2d − 4),
coker
(
Q(L(G))
)
(p)
∼= coker ( Q(G) + (2d − 4)In ) (p). (3)
(iii) Bipartite Edge-Disjoint Spanning-Tree Compression: Suppose G is bipartite (d ≥
4, so m ≥ 2n > 2(n − 1)) and admits two edge-disjoint spanning trees T1, T2 ⊂ E(G).
Let ~B ∈ {0, 1}(n−1)×m be obtained by deleting one row v0 of B, let c ∈ {±1}n−1 satisfy
rowv0 (B) = cT ~B, and set M := In−1 + ccT ∈ Z(n−1)×(n−1) and G ~B := ~B ~BT . Then over
GLm(Z),
L(L(G)) ≈Z (2d)Im−2(n−1) ⊕ BL(G), BL(G) :=
(
2dIn−1 − G ~B M 0
−M 2dIn−1
)
, (4)
Q(L(G)) ≈Z (2d − 4)Im−2(n−1) ⊕ BQ(G), BQ(G) :=
(
(2d − 4)In−1 + G ~B M 0
M (2d − 4)In−1
)
.
(5)
Proof. For (i), consider the (n + m) × (n + m) block matrix ML :=
( In B
BT 2dIm
)
. Left-multiplying
by
( In 0
−BT Im
)
and right-multiplying by
(
In −B
0 Im
)
(both in GLn+m(Z)) yields ML ∼Z In ⊕(2dIm −
BT B) = In ⊕ L(L(G)). On the other hand, over Z(p) for any prime p ∤ 2d, the integer 2d
is a unit, so
(
In −(2d)−1B
0 Im
)
and
( In 0
−(2d)−1BT Im
)
lie in GLn+m(Z(p)) and transform ML into
(In − (2d)−1BBT ) ⊕ (2dIm). Since 2dIn − BBT = 2dIn − Q(G) = L(G) and 2d ∈ Z× (p), we
obtain In ⊕ L(L(G)) ∼Z(p) L(G) ⊕ Im, which yields (2) upon passing to cokernels and torsion
subgroups.
For (ii), set tQ := 2d − 4 > 0 (since d ≥ 3) and form MQ :=
( −In B
BT tQIm
)
. Left- and right-
eliminating BT and B via the top-left −In over Z gives MQ ∼Z (−In) ⊕ (tQIm + BT B) ∼Z
In ⊕ Q(L(G)). Over Z(p) for any prime p ∤ tQ, eliminating via the bottom-right tQIm gives
MQ ∼Z(p) (−In − t−1 Q BBT ) ⊕ (tQIm) ∼Z(p) (tQIn + Q(G)) ⊕ Im, proving (3).
For (iii), since G is bipartite with bipartition L⊔R (v0 ∈ R), ∑ u∈L rowu(B) = ∑ w∈R roww(B),
so rowv0 (B) = cT ~B where cu = +1 (u ∈ L) and cw = −1 (w ∈ R \ {v0}). Thus B = (In−1 cT )~B
and BT B = ~BT M ~B with M = In−1 + ccT . Because T1, T2 are spanning trees of a bipartite
graph, their reduced (n − 1) × (n − 1) incidence submatrices satisfy ~BT1 , ~BT2 ∈ GLn−1(Z) [1].
Ordering E(G) = T1 ⊔ T2 ⊔ E3 (|E3| = m − 2(n − 1)), set
X :=
(~BT1 ~B\T1
0 Im−(n−1)
)
∈ GLm(Z), W :=
(
( ~BT T2 )−1 0
− ~BT E3 ( ~BT T2 )−1 Im−2(n−1)
)
∈ GLm−(n−1)(Z).
Then ~BX −1 = [In−1 0], X ~BT = ( G~B ~BT \T1 ) , and W ~BT \T1 = (In−1 0 ) . For any scalar t and sign ∓,
conjugating tIm ∓ ~BT M ~B ﬁrst by X and then by diag(In−1, W ) yields
(
In−1 0
0 W
)
X(tIm ∓ ~BT M ~B)X −1
(
In−1 0
0 W −1
)
=
(
tIn−1 ∓ G ~B M 0
∓M tIn−1
)
⊕ tIm−2(n−1),
proving (4) at (t, ∓) = (2d, −) and (5) at (t, ∓) = (2d − 4, +).
3

Universal Incidence-Schur Duality (Theorem 2.1)
L(Line(G)) = 2d I_m - B^T B  <->  L(G)   (prime-local for p not dividing 2d)
Q(Line(G)) = (2d-4) I_m + B^T B  <->  Q(G)+(2d-4)I_n   (for p not dividing 2d-4)
Line Graphs of K_n and K_{d,d}
Thm. 3.1: Exact L & Q of Line(K_n)
Thm. 4.1: Exact L & Q of Line(K_{d,d})
Exact odd/even 2-adic parity splits
k-Subdivision Lifting (Thm. 5.1)
C(S_k(G)) C(S_k(G))^T = k C(G) C(G)^T
Jac(S_k(G)) ~= (Z/k)^{beta-r} (+) Z/(k s_i)
Exact for every connected graph G
Constructive Formalization & Exact Verification
23/23 strictly constructive Lean 4.36.0 lemmas (-DwarningAsError=true)
0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool
89/89 AST-audited zero-float exact-integer Python checks (AST_FLOATS=0)
(a) Universal Incidence-Schur Duality Architecture
0.0 2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0
1-based nonzero invariant-factor index i
0.0
0.5
1.0
1.5
2.0
2.5
3.0
log10 si
(b) Exact SNF Staircases on (K7) (m = 21)
Q((K7)): (16, 4, 88, 1045, 520) (factor 13)
L((K7)): (16, 4, 128, 845, 0) (factor 7)
Figure 1: Uniﬁed architecture of Theorems 2.1–5.1: (a) structural dependency diagram from
universal incidence–Schur duality to the complete line-graph and k-subdivision laws; (b) exact
nonzero SNF staircases of L(L(K7)) and Q(L(K7)) (m = 21), displaying the prime-local factors
7 and 13 = 3 · 7 − 8 predicted by Theorem 2.1.
3 Complete Classiﬁcation of L(L(Kn)) and Q(L(Kn))
For the complete graph Kn (n ≥ 4, d = n − 1, m =
(n
2
)
), its line graph L(Kn) is the triangular
Johnson graph J(n, 2). We use the elementary unimodular matrix Rk ∈ GLk(Z) (k ≥ 1) with
ﬁrst column e1 and remaining columns ej − e1 (2 ≤ j ≤ k), whose inverse R−1 k has ﬁrst row
1T k and remaining rows eT i (2 ≤ i ≤ k), satisfying R−1 k (aIk + bJk)Rk = ( a+kb 0 b1k−1 aIk−1 ) and
1T k Rk = (1, 0, . . . , 0).
Theorem 3.1 (Complete Line-Graph L and Q Classiﬁcation for Kn). Let n ≥ 4 and m =
(n
2
)
.
(i) Line-Graph Laplacian L(L(Kn)) (n ≥ 5):
SNF
(
L(L(Kn))
)
=
{
diag
(
1n−1, 4, (2n − 2)m−2n+1, (2n(n − 1))n−2, 0 ) if n ≥ 5 is odd,
diag
(
1n−2, 22, (2n − 2)m−2n+1, (2n(n − 1))n−2, 0 ) if n ≥ 6 is even.
(6)
(ii) Line-Graph Signless Laplacian Q(L(Kn)) (n ≥ 5): Setting c := 2n − 6 and w :=
(2n − 6)(3n − 8),
SNF
(
Q(L(Kn))
)
=
{
diag
(
1n−1, 4, cm−2n+1, wn−2, (n − 2)w ) if n ≥ 5 is odd,
diag
(
1n−2, 22, cm−2n+1, wn−2, (n − 2)w ) if n ≥ 6 is even. (7)
(iii) Boundary n = 4 (m = 6 < 2n = 8, octahedron L(K4) ∼= K2,2,2):
SNF
(
L(L(K4))
)
= diag(12, 2, 8, 24, 0), SNF ( Q(L(K4)) ) = diag(12, 2, 82, 16).
Proof. For n ≥ 5, we have m =
(n
2
)
≥ 2n (formally checked in Lean as kn_edge_bound). Let
B ∈ {0, 1}n×m be the incidence matrix of Kn on vertices {0, . . . , n−1}, and form P := ( 1T m B0..n−2 ) ∈
{0, 1}n×m. Since ∑n−1 v=0 rowv(B) = 21T m, we have B = CP where
C :=
(
0 In−1
2 −1T n−1
)
, C −1 =
( 1
2 1T n−1 1 2
In−1 0
)
, M := CT C =
(
4 −21T n−1
−21n−1 In−1 + Jn−1
)
.
4

Hence BT B = P T M P . For any n-edge spanning subgraph H of Kn, | det Inc(H)| = 2| det PH |
(since row 0 of PH equals 1 2 ∑n−1 v=0 rowv(Inc(H))). Because any connected unicyclic graph with
an odd cycle has | det Inc(H)| = 2 [1], the two edge-disjoint spanning 5-cycle-plus-star subgraphs
H1 := {{0, 1}, {1, 2}, {2, 3}, {3, 4}, {0, 4}} ∪ {{0, j} : 5 ≤ j ≤ n − 1},
H2 := {{0, 2}, {2, 4}, {1, 4}, {1, 3}, {0, 3}} ∪ {{1, j} : 5 ≤ j ≤ n − 1}
satisfy H1 ∩ H2 = ∅ and | det PH1 | = | det PH2 | = 1. By the exact same GLm(Z) similarity as in
Theorem 2.1(iii) (with PH1 , PH2 ∈ GLn(Z) and GP = P P T ), for any t ∈ Z and sign ∓,
tIm ∓ BT B ≈Z tIm−2n ⊕ B∓(t), B∓(t) :=
(
tIn ∓ GP M 0
∓M tIn
)
. (8)
Conjugating M by 1 ⊕ R−1 n−1 on the left and 1 ⊕ Rn−1 on the right splits oﬀ 1n−2 (from columns
2, . . . , n − 1 of In−1 + Jn−1, which have 1 on the diagonal and 0 in every other row) and leaves
the 2 × 2 core
( 4 −2
−2(n−1) n
)
of determinant 4 and entry GCD gcd(2, n). Thus
SNF(M ) =
{
diag(1n−1, 4) if n is odd,
diag(1n−2, 2, 2) if n is even.
Crucially, the largest invariant factor sn(M ) (4 for odd n, 2 for even n) divides BOTH tL =
2(n−1) and tQ = 2n−6 for every n ≥ 5! Hence tM −1 ∈ Zn×n and H∓(t) := tM −1 ∓GP ∈ Zn×n.
Left-multiplying B∓(t) by
(
In ±H∓(t)
0 In
)
clears the top-left block to
(
0 ±tH∓(t)
∓M tIn
)
, and writing
E(∓M )F = Σ = SNF(M ) (E, F ∈ GLn(Z)) and right-clearing tE via Σ−1(tE) ∈ Zn×n yields
B∓(t) ∼Z SNF(M ) ⊕ SNF
(
tH∓(t)
)
,
with global divisibility sn(M ) | t | tH∓(t) across all three summands. Since M −1 = C−1(C−1)T
and GP = C−1(BBT )(C−1)T = C−1Q(Kn)(C−1)T , we have the exact identity
H∓(t) = C−1( tIn ∓ Q(Kn) ) (C−1)T .
• Case (i) (t = 2(n−1), minus sign): Here tIn −Q(Kn) = L(Kn) = nIn −Jn. Because row 0
of C−1 is 1 2 1T n ∈ ker L(Kn) and rows 1, . . . , n − 1 of C−1 are [In−1 0], we obtain H−(2n −
2) = 01 ⊕ (nIn−1 − Jn−1). By Rn−1-conjugation, SNF(nIn−1 − Jn−1) = diag(1, nn−2),
so SNF((2n − 2)H−) = diag(2n − 2, (2n(n − 1))n−2, 0). Combining with SNF(M ) and
(2n − 2)Im−2n proves (6).
• Case (ii) (t = 2n − 6, plus sign): Here tIn + Q(Kn) = (3n − 8)In + Jn, so direct multipli-
cation gives
H+(2n − 6) =
(
n(n − 2) 2(n − 2)1T n−1
2(n − 2)1n−1 (3n − 8)In−1 + Jn−1
)
.
Conjugating by 1 ⊕ R−1 n−1 on the left and 1 ⊕ Rn−1 on the right leaves columns 2, . . . , n − 1
of the lower block equal to (3n − 8)ej , while rows 2, . . . , n − 1 share identical oﬀ-diagonal
entries (2(n − 2), 1) in columns (0, 1). Subtracting row 2 of the lower block from rows
3, . . . , n − 1 (and matching column additions) decouples (3n − 8)n−3, leaving the 3 × 3
block lower-triangular matrix

 n(n − 2) 2(n − 2) 0 2(n − 1)(n − 2) 4n − 9 0
2(n − 2) 1 3n − 8

 .
5

5 6 7 8 9 10 11 12
Order n of Kn
1.5
2.0
2.5
3.0
3.5
log10  invariant factor
(a) (Kn) Invariant-Factor Scaling (5 ≤ n ≤ 12)
Top Q((Kn)) = (n − 2)(2n − 6)(3n − 8)
Sub-top Q((Kn)) = (2n − 6)(3n − 8)
Top L((Kn)) = 2n(n − 1)
0 5 10 15 20 25 30 35
1-based invariant-factor index i
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
log10 si
(b) Odd/Even Parity Split in Q((Kd, d))
Q((K6, 6)) (even d = 6): (. . . , 4, 815, 56, 1128, 1120)
Q((K5, 5)) (odd d = 5): (. . . , 2, 68, 667, 528)
Figure 2: Line-graph SNF laws from Theorems 3.1 and 4.1: (a) log10 growth of the top invariant
factors of L(L(Kn)) and Q(L(Kn)) across 5 ≤ n ≤ 12; (b) exact SNF staircase comparison of
Q(L(K5,5)) (odd d = 5) and Q(L(K6,6)) (even d = 6), highlighting the 2-adic intermediate tier
56 = (2d−4)(3d−4) 2 at even d.
Its top-left 2 × 2 block has entry GCD 1 (since 4(n − 2) − (4n − 9) = 1) and determinant
(n − 2)(3n − 8), so it reduces unimodularly to diag(1, (n − 2)(3n − 8)). Since 3n − 8
divides (n − 2)(3n − 8), row 3 clears unimodularly without altering the diagonal, yielding
SNF(H+(2n − 6)) = diag(1, (3n − 8)n−2, (n − 2)(3n − 8)). Multiplying by c = 2n − 6 and
combining with SNF(M ) and cIm−2n proves (7).
Part (iii) follows by direct exact-integer SNF computation on the 6 × 6 matrices of L(K4)
(veriﬁed in Suite 2 of Section 6).
4 Complete Classiﬁcation of L(L(Kd,d)) and Q(L(Kd,d))
For the balanced complete bipartite graph Kd,d (n = 2d, m = d2, d ≥ 2), its line graph L(Kd,d)
is the d × d Rook graph H(2, d) = Kd□Kd.
Theorem 4.1 (Complete Line-Graph L and Q Classiﬁcation for Kd,d). Let d ≥ 2.
(i) Line-Graph Laplacian L(L(Kd,d)) (d ≥ 3):
SNF
(
L(L(Kd,d))
)
= diag
(
12d−2, (2d)(d−2)2+1, (2d2)2d−4, 0 ) . (9)
(ii) Line-Graph Signless Laplacian Q(L(Kd,d)) (d ≥ 3): Setting c := 2d − 4 and w :=
(2d − 4)(3d − 4),
SNF
(
Q(L(Kd,d))
)
=



diag
(
12d−2, 2, c(d−2)2−1, w2d−3, 2(d − 1)w ) if d ≥ 3 is odd,
diag
(
12d−2, 4, c(d−2)2−1, w 2 , w2d−4, 2(d − 1)w ) if d ≥ 4 is even.
(10)
(iii) Boundary d = 2 (L(K2,2) ∼= C4): SNF(L(L(K2,2))) = SNF(Q(L(K2,2))) = diag(12, 4, 0).
Proof. The cases d = 2 (4 × 4) and d = 3 (9 × 9, where m = 9 < 2(2d − 1) = 10) are veriﬁed
directly in Suite 3 of Section 6 (and d = 3 satisﬁes (9)–(10) identically). Assume now d ≥ 4.
Then Kd,d contains the two explicit edge-disjoint spanning trees
T1 := {(0, 0), (1, 0)} ∪ {(a, 0) : 3 ≤ a < d} ∪ {(0, 1), (2, 1)} ∪ {(1, b) : 2 ≤ b < d},
T2 := {(2, 0), (1, 1)} ∪ {(a, 1) : 3 ≤ a < d} ∪ {(0, 2), (2, 2), (3, 2)} ∪ {(0, b) : 3 ≤ b < d},
6

so Theorem 2.1(iii) applies with r = 2d − 1, m − 2r = d2 − 4d + 2, cvec = (1T d , −1T d−1)T ,
M = I2d−1 + cveccT vec, and G ~B = ( dId Jd,d−1 Jd−1,d dId−1 ) . Since cT veccvec = 2d − 1, we have SNF(M ) =
diag(12d−2, 2d) and M −1 = I2d−1 − 1 2d cveccT vec.
For (i), sr(M ) = 2d divides t = 2d, so the core BL(Kd,d) splits as SNF(M ) ⊕ SNF(2dH−)
where
H− := 2dM −1 − G ~B = (2dI2d−1 − cveccT vec) − G ~B = (dId − Jd) ⊕ (dId−1 − Jd−1),
with exact oﬀ-block cancellation (+Jd,d−1 − Jd,d−1 = 0). Since SNF(dId − Jd) = diag(1, dd−2, 0)
and SNF(dId−1 − Jd−1) = diag(1, dd−2), we get SNF(2dH−) = diag((2d)2, (2d2)2d−4, 0). Com-
bining with SNF(M ) = (12d−2, 2d) and (2d)Id2−4d+2 yields 1 + (d2 − 4d + 2) + 2 = (d − 2)2 + 1
copies of 2d, proving (9).
For (ii), direct multiplication gives G ~B cvec = (1T d , 0T d−1)T , whence
G ~B M = G ~B + (G ~B cvec)cT vec =
(
dId + Jd 0
Jd−1,d dId−1
)
.
Conjugating both blocks tI +G ~B M and M inside BQ(Kd,d) (t = c = 2d−4) by U := R−1 d ⊕R−1 d−1
on the left and U −1 = Rd ⊕ Rd−1 on the right leaves columns 3, . . . , d of block 1 and columns
3, . . . , d − 1 of block 2 completely decoupled after subtracting row 2 from rows ≥ 3 inside each
block. Each of the (d − 2) + (d − 3) = 2d − 5 decoupled 2 × 2 blocks equals
(
3d−4 0
1 2d−4
)
∼Z
diag(1, w), leaving the explicit 8 × 8 core B8(d) =
(
A4 0
M4 tI4
)
with
A4 =


4d − 4 0 0 0
1 3d − 4 0 0
d − 1 0 3d − 4 0
1 0 0 3d − 4

 , M4 =


d + 1 0 −d 0
1 1 −1 0
−(d − 1) 0 d 0
−1 0 1 1

 .
Pivoting on the unit entries (2, 2) and (4, 4) of M4 and the unit entry (2, 1) of A4 splits oﬀ 13,
and exact determinantal-divisor reduction (using gcd(2d, 2d − 4) = 2 for odd d versus 4 for even
d, while 3d − 4 is odd for odd d and even for even d, so w = (2d − 4)(3d − 4) splits oﬀ w/2 at
even d) yields
SNF(B8(d)) =
{
diag(13, 2, c, w2, 2(d − 1)w) if d is odd,
diag(13, 4, c, w/2, w, 2(d − 1)w) if d is even.
Combining (1, w)2d−5, the bulk cd2−4d+2, and SNF(B8(d)) gives (2d − 5) + 3 = 2d − 2 units and
(d2 − 4d + 2) + 1 = (d − 2)2 − 1 copies of c, establishing (10).
5 Universal Exact k-Subdivision Invariant-Factor Lifting
For any connected simple graph G = (V, E) with n = |V | vertices, m = |E| edges, and cycle
rank (ﬁrst Betti number) β := m−n+1, let Sk(G) (k ≥ 1) denote the graph on N = n+(k−1)m
vertices obtained by replacing each edge e ∈ E by a path of length k (k − 1 internal vertices of
degree 2).
Theorem 5.1 (Universal Exact k-Subdivision Lifting Law). Let G be any connected ﬁnite
simple graph with n vertices, m edges, Betti number β = m − n + 1, and critical group Jac(G) ∼=⨁r
i=1 Z/siZ (1 < s1 | · · · | sr, where r ≤ min(n − 1, β)). Then for every integer k ≥ 1,
Jac
(
Sk(G)
) ∼= (Z/kZ)β−r ⊕ r⨁
i=1
Z/(ksi)Z. (11)
7

1 2 3 4 5
Cycle-space invariant-factor index j (1 ≤ j ≤ β = 5)
0.0
0.5
1.0
1.5
2.0
log10 (ksj)
(a) Exact k-Scaling of Cycle-Space Factors on Sk(P4)
k = 1: (12, 2, 8, 24)
k = 2: (22, 4, 16, 48)
k = 3: (32, 6, 24, 72)
k = 4: (42, 8, 32, 96)
k = 5: (52, 10, 40, 120)
1 2 3 4 5 6 7 8
Subdivision length k
1
2
3
4
5
6
7
8
log10 |Jac(Sk(G))|
(b) Critical Group Order |Jac(Sk(G))| = kβ|Jac(G)|
K5 (β = 6, τ = 125)
K3, 4 (β = 6, τ = 432)
P4 (β = 5, τ = 384)
K4 (β = 3, τ = 16)
Figure 3: Universal k-subdivision lifting from Theorem 5.1: (a) exact linear k-scaling of all β = 5
cycle-space invariant factors of Sk(P4) (k = 1, . . . , 5); (b) critical group order | Jac(Sk(G))| =
kβ | Jac(G)| across K5, K3,4, P4, and K4.
Equivalently, for every k ≥ 2, the N × N Laplacian (N = n + (k − 1)m) has exact Smith normal
form
SNF
(
L(Sk(G))
)
= diag
(
1(k−2)m+2(n−1), kβ−r, ks1, . . . , ksr, 0 ) . (12)
Proof. Fix an arbitrary orientation of G with oriented vertex–edge incidence matrix D ∈
{0, ±1}n×m (L(G) = DDT ) and choose a spanning tree T ⊂ E (|T | = n − 1). Reordering edges
as T ⊔ (E \ T ) yields D = [DT D\T ], and the fundamental cycle matrix C(G) ∈ {0, ±1}β×m
with one row per cotree edge e ∈ E \ T takes the form C(G) = [CT Iβ ] with DC(G)T = 0. The
cut lattice C∗(G) = im(DT ) ⊂ Zm and cycle lattice C(G) = im(C(G)T ) ⊂ Zm are orthogonal
complements in Qm whose integral intersection with Zm is saturated (since deleting one row of
DT gives a unimodular (n−1)×(n−1) block and C(G) contains Iβ ). Consequently, the classical
cycle–cut duality isomorphism [3, 4, 6] identiﬁes the critical group with BOTH cokernels:
Jac(G) ∼= Zm/ ( C∗(G) ⊕ C(G) ) ∼= Zβ / ( C(G)C(G)T ) Zβ .
In particular, r ≤ β and SNF(C(G)C(G)T ) = diag(1β−r, s1, . . . , sr).
Now form Sk(G) by subdividing each oriented edge e of G into k consistently oriented
edges e(1), . . . , e(k). Deleting one edge from each cotree path still leaves a spanning tree of
Sk(G) (so β(Sk(G)) = β(G) = β), and the corresponding fundamental cycle matrix C(Sk(G)) ∈
{0, ±1}β×km is obtained from C(G) simply by repeating every column k times! Therefore,
C
(
Sk(G)
)
C
(
Sk(G)
)T = k · C(G)C(G)T . (13)
Taking Smith normal forms immediately gives
SNF
(
C
(
Sk(G)
)
C
(
Sk(G)
)T ) = diag ( kβ−r, ks1, . . . , ksr ) ,
proving (11). Since L(Sk(G)) has size N = n + (k − 1)m, one zero invariant factor, and all
remaining N − 1 − β = (k − 2)m + 2(n − 1) invariant factors equal to 1 (checked constructively
in Lean as subdiv_mult_sum), (12) follows.
8

6 Constructive Lean 4.36.0 Formalization and Zero-Float Exact
Veriﬁcation
1. Standalone Constructive Lean 4.36.0 Core. The ﬁle
src/lean/LineSubdivisionSNFCore.lean (191 lines, zero Mathlib imports) compiles
cleanly under Lean 4.36.0 with -DwarningAsError=true and proves 23 named N-arithmetic
lemmas in namespace LineSubdivisionCore: bipartite line-graph decoupling dimension
balance (bipartite_line_decoupling_dim); Kn edge packing bound 4n ≤ n(n − 1) for n ≥ 5
(kn_edge_bound); odd/even multiplicity conservation and divisibility chains for L(L(Kn))
and Q(L(Kn)) (l_line_kn_odd_mult, l_line_kn_even_mult, q_line_kn_odd_mult,
q_line_kn_even_mult, l_line_kn_odd_chain_1, l_line_kn_odd_chain_2,
l_line_kn_even_chain_1, q_line_kn_odd_chain_1, q_line_kn_even_chain_1,
q_line_kn_chain_2, q_line_kn_chain_3); multiplicity balances and divisibility chains for
L(L(Kd,d)) and Q(L(Kd,d)) (l_line_kdd_mult, l_line_kdd_chain, q_line_kdd_odd_mult,
q_line_kdd_even_mult, q_line_kdd_odd_chain_1, q_line_kdd_even_chain_1,
q_line_kdd_chain_top); and k-subdivision vertex conservation and divisibility lifting
(subdiv_mult_sum, subdiv_dvd_lift, subdiv_k_dvd_ks). An exhaustive #print axioms
audit conﬁrms 0 Classical.choice, 0 sorryAx, and 0 Lean.ofReduceBool. This Lean core
certiﬁes scalar N-arithmetic multiplicity, bound, and divisibility laws, whereas full matrix SNFs
are veriﬁed by the exact-integer Python engine below.
2. Zero-Float, Zero-Division Exact-Integer Python Suite (89/89 Checks). The
script src/python/verify_f105_line_subdivision.py enforces an upfront Python AST au-
dit conﬁrming AST_FLOATS=0 and AST_DIVS=0, verifying ﬁve suites totaling 89 exact checks via
arbitrary-precision Euclidean SNF:
1. Suite 1 (11 + 11 = 22 prime-local duality checks): Full-matrix veriﬁcation of Theo-
rem 2.1(i)–(ii) for both L(L(G)) and Q(L(G)) across 11 regular graphs: K4–K7, K3,3–K5,5,
hypercubes Q3, Q4, Prism P5, and the Petersen graph.
2. Suite 2 (7 complete line-graph checks): Full-matrix veriﬁcation of BOTH L(L(Kn))
and Q(L(Kn)) (Theorem 3.1) for all 4 ≤ n ≤ 10 (up to 45 × 45).
3. Suite 3 (6 complete bipartite line-graph checks): Full-matrix veriﬁcation of BOTH
L(L(Kd,d)) and Q(L(Kd,d)) (Theorem 4.1) for all 2 ≤ d ≤ 7 (up to 49 × 49).
4. Suite 4 (40 k-subdivision lifting checks): Full-matrix veriﬁcation of Theorem 5.1
across 10 connected graphs (C5, K2,3, K4, K5, K3,3, K3,4, P3, P4, W5, and Petersen) for all
k ∈ {2, 3, 4, 5} (up to 70 × 70 for S5(Petersen)).
5. Suite 5 (14 benchmark locks): Hardcoded veriﬁcation of all 14 rows in Table 1, seri-
alized verbatim to data/f105_exact_verification.json.
Acknowledgments and Transparency
This research was conducted by Lluis Eriksson under the AIRR.SCIENCE open-veriﬁcation
framework (AIRR-FOUNDER-1.0) with computational, formal-veriﬁcation, and drafting assis-
tance from Google Antigravity. All manuscript text and ﬁgures are released under CC-BY-4.0,
exact veriﬁcation data under CC0-1.0, and Lean 4 / Python veriﬁcation source code under
the MIT License. Exact full-precision integer values for all 14 rows of Table 1 are archived in
data/f105_exact_verification.json.
9

Table 1: Exact full-matrix Smith normal forms and nonzero invariant-factor products (| Jac |
for Laplacians, det for nonsingular Q) for 14 line-graph and k-subdivision benchmarks locked
by Suite 5 of verify_f105_line_subdivision.py.
Operator Dim Exact Smith Normal Form (run-length) Nonzero Product (| Jac | or det)
L(L(K5)) 10 14, 4, 8, 403, 0 2,048,000
Q(L(K5)) 10 14, 42, 283, 84 29,503,488
L(L(K6)) 15 14, 22, 104, 604, 0 518,400,000,000
Q(L(K6)) 15 14, 22, 64, 604, 240 16,124,313,600,000
L(L(K7)) 21 16, 4, 128, 845, 0 7.1929 × 1018 (exact 19 digits)
Q(L(K7)) 21 16, 4, 88, 1045, 520 4.2457 × 1020 (exact 21 digits)
Q(L(K8)) 28 16, 22, 1013, 1606, 960 6.4425 × 1029 (exact 30 digits)
L(L(K4,4)) 16 16, 85, 324, 0 34,359,738,368
Q(L(K4,4)) 16 16, 44, 16, 324, 192 824,633,720,832
L(L(K5,5)) 25 18, 1010, 506, 0 1.5625 × 1020 (exact 21 digits)
Q(L(K5,5)) 25 18, 2, 68, 667, 528 9.6757 × 1021 (exact 22 digits)
Q(L(K6,6)) 36 110, 4, 815, 56, 1128, 1120 2.1855 × 1035 (exact 36 digits)
L(S3(K5)) 25 118, 33, 153, 0 91,125
L(S4(P4)) 44 138, 42, 8, 32, 96, 0 393,216
References
[1] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
[2] Andrew Berget, Andrew Manion, Molly Maxwell, Aaron Potechin, and Victor Reiner. The
critical group of a line graph. Annals of Combinatorics, 16(3):449–488, 2012.
[3] Norman L. Biggs. Chip-ﬁring and the critical group of a graph. Journal of Algebraic
Combinatorics, 9(1):25–45, 1999.
[4] Robert Cori and Dominique Rossin. On the sandpile group of dual graphs. European Journal
of Combinatorics, 21(4):447–459, 2000.
[5] Lionel Levine. Sandpile groups and spanning trees of directed line graphs. Journal of
Combinatorial Theory, Series A, 118(2):350–364, 2011.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[7] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[8] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
10
