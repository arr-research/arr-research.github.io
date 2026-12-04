# Universal Chebyshev Smith Normal Forms of Path Prisms, Cycle Prisms, and Empty or Complete Coronas Across Adjacency, Laplacian, and Signless Laplacian Matrices

- **AIRR ID:** `ARR-2026-7RBKBDCJQF911900` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We determine exact integral Smith normal forms (SNFs) over Z for Cartesian path prisms G box P_r (r >= 1), Cartesian cycle prisms G box C_r (r >= 3), empty coronas G o Kbar_m (m >= 1), and complete coronas G o K_m (m >= 1) across arbitrary finite simple graphs G on n >= 1 vertices simultaneously for the adjacency matrix A, the combinatorial Laplacian L = D - A, and the signless Laplacian Q = D + A. Defining monic normalized Chebyshev polynomials of the second kind by S_{-1}(X)=0, S_0(X)=I_n, S_1(X)=X, and S_{k+1}(X)=X S_k(X)-S_{k-1}(X), explicit GL_{nr}(Z) block elimination gives A(G box P_r) ~_Z I_{n(r-1)} (+) S_r(A), L(G box P_r) ~_Z I_{n(r-1)} (+) L S_{r-1}(L+2I_n), and Q(G box P_r) ~_Z I_{n(r-1)} (+) Q S_{r-1}(Q+2I_n). For cycle prisms G box C_r, collapsing the r-2 intermediate layers extracts a universal 2n x 2n Chebyshev core over Z[D] independent of ambient size. For empty coronas G o Kbar_m, A depends only on (n,m), while L and Q preserve reduced cokernels identically, and complete coronas yield closed-form rank-1 bordered reductions.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Chebyshev Smith Normal Forms of Path
Prisms, Cycle Prisms, and Empty or Complete
Coronas Across Adjacency, Laplacian, and Signless
Laplacian Matrices
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We determine exact integral Smith normal forms (SNFs) over Z for Cartesian path prisms
G □ Pr (r ≥ 1), Cartesian cycle prisms G □ Cr (r ≥ 3), empty coronas G ◦ K m (m ≥ 1),
and complete coronas G ◦ Km (m ≥ 1) across arbitrary finite simple graphs G on n ≥ 1
vertices simultaneously for the adjacency matrix A, the combinatorial Laplacian L = D − A,
and the signless Laplacian Q = D + A. Defining monic normalized Chebyshev polynomials
of the second kind by S−1(X) = 0, S0(X) = In, S1(X) = X, and Sk+1(X) = XSk(X) −
Sk−1(X), explicit GLnr (Z) block elimination gives A(G□Pr ) ∼Z In(r−1) ⊕Sr (A), L(G□Pr ) ∼Z
In(r−1) ⊕ LSr−1(L + 2In), and Q(G □ Pr ) ∼Z In(r−1) ⊕ QSr−1(Q + 2In) (Theorem 2.3). For
cycle prisms G □ Cr , collapsing the r − 2 intermediate layers extracts a universal 2n × 2n
Chebyshev core over Z[D] parameterized by Y = −sD for (D, s) ∈{(A, +1), (L+2In, −1), (Q+
2In, +1)}, independent of r (Theorem 3.1). For empty coronas G ◦ K m, A(G ◦ K m) ∼Z
I2n ⊕ 0n(m−1) depends only on (n, m), while L(G ◦ K m) ∼Z Imn ⊕ L(G) and Q(G ◦ K m) ∼Z
Imn ⊕ Q(G) preserve reduced cokernels identically (Theorem 4.1). For complete coronas G ◦
Km, true-twin clique collapse yields A(G ◦ Km) ∼Z Imn ⊕ ((m − 1)A − mIn) (m ≥ 1) and,
for all m ≥ 2, exact (m ± 1)In(m−2) torsion shelves plus explicit 2n × 2n cores for L(G ◦
Km) and Q(G ◦ Km) (Theorem 5.1). All results are verified by 661/661 pure-integer SNF
assertions in Python (ast_floats=0, ast_divs=0) and 16 auxiliary scalar lemmas in Mathlib-
free Lean 4.36.0 (-DwarningAsError=true).
1 Introduction
Determining the integral Smith normal form SNF(M ) = diag(d1, . . . , dN ) (d1 | d2 |···| dN over
Z, with di ≥ 0) of graph matrices recovers the full invariant-factor decomposition of the cokernel
ZN /M ZN , sharpening scalar determinant invariants to abelian group structure [7]. For Cartesian
products such as n-cubes [1], dual planar or circulant families [2], and prism or Möbius-ladder
graphs [4], the Laplacian critical group Jac(G) frequently admits Chebyshev parametrizations
over Z, whereas corona products G ◦ H introduced by Frucht and Harary [5] have mostly been
studied via eigenvalues or restricted critical-group families [8, 3]. Prior SNF treatments generally
address a single operator (L or distance matrices [6]) on specialized base graphs.
In this work we establish universal integral reductions over Z for four product and corona
families—path prisms G □ Pr, cycle prisms G □ Cr, empty coronas G ◦ Km, and complete coronas
G ◦ Km—simultaneously across A, L, and Q for any finite simple graph G on n ≥ 1 vertices.
Honest Verification Scope. Analytical proofs of Theorems 2.3–5.1 and Corollary 3.2
hold for all finite simple graphs G (n ≥ 1) and all parameters r ≥ 1 (or r ≥ 3
1
AIRR.SCIENCE  ·  ARR-2026-7RBKBDCJQF911900 v1  [Universal Chebyshev...]  4 Dec 2026

for cycles) and m ≥ 1 (or m ≥ 2 for complete-corona L, Q blocks). The companion
script (verify_f128_chebyshev_prism_corona_snf.py) checks 661/661 exact integer asser-
tions across 12 test graphs (K1, K2, K3, P3, P4, C4, K4, Paw, C5, K2,3, Bull, and K3 ⊔ K2) un-
der an AST purity check forbidding float literals and division operators (/). The Lean 4.36.0
file ChebyshevPrismCoronaSNFCore.lean formalizes 16 auxiliary scalar dimension, Chebyshev
Sk(±2), pivot-cancellation, and 2 × 2 determinant identities under -DwarningAsError=true with
zero non-core axioms; it does not formalize n × n integer matrices or general Z-module SNF
classification.
2 Path Prisms G □ Pr and Monic Chebyshev Collapse
Write M ∼Z N if N = U M V for unimodular integer matrices U, V ∈ GLN (Z), and order vertices
of G □ H layerwise as (v1, hj ), . . . , (vn, hj ) for j = 0, . . . , |V (H)|− 1.
Definition 2.1 (Normalized Chebyshev Matrix Polynomials). For any square matrix X ∈ Zn×n,
define Sk(X) ∈ Zn×n by
S−1(X) = 0, S0(X) = In, S1(X) = X, Sk+1(X) = XSk(X)−Sk−1(X) (k ≥ 1), (1)
so Sk(X) = Uk(X/2) is the monic normalization of the classical Chebyshev polynomial of the
second kind.
Lemma 2.2 (Block-Tridiagonal Path Collapse). Let r ≥ 2, s ∈{+1, −1}, and B0, D, B1 ∈ Zn×n.
Consider the nr × nr block-tridiagonal matrix
Tr(B0, D, B1; s) =


B0 sIn
sIn D . . .
. . . D sIn
sIn B1

 . (2)
Define P0 = In, P1 = B0, Pk+1 = DPk − Pk−1 for 1 ≤ k ≤ r − 2, and Pr = B1Pr−1 − Pr−2. Then
Tr(B0, D, B1; s) ∼Z In(r−1) ⊕ Pr. (3)
Proof. Index block rows and columns by 0, 1, . . . , r − 1, and put αk = (−s)k for k ≥ 0 (noting
s2 = 1). We eliminate block rows 0, . . . , r − 2 against block columns 1, . . . , r − 1 in GLnr(Z).
Specifically, we prove by induction on k ∈{0, . . . , r −2} that after eliminating steps 0, . . . , k −1: (i)
block rows {0, . . . , k − 1} and block columns {1, . . . , k} decouple as ⊕k j=1 sIn; (ii) in the remaining
(r − k) × (r − k) active submatrix on rows {k, . . . , r − 1} and columns {0, k + 1, . . . , r − 1}, block
row k has (αkPk+1, sIn) at columns (0, k + 1) and 0 elsewhere; (iii) block row k + 1 has sαkPk
at column 0, Mk+1 at column k + 1 (where Mk+1 = D for k < r − 2, and Mr−1 = B1), sIn at
column k + 2 if k < r − 2, and 0 in all remaining active columns; and (iv) rows > k + 1 are
unperturbed in active columns.
At k = 0, row 0 has (B0, sIn) = (α0P1, sIn) and row 1 has sIn = sα0P0 in col 0. Assuming the
invariant at step k ≤ r − 2, apply the unimodular column shear col0 ← col0 − s colk+1(αkPk+1).
Since row k has sIn at col k + 1, this zeroes entry (k, 0) without changing any other entry of row k.
Simultaneously, entry (k + 1, 0) becomes
sαkPk − sMk+1αkPk+1 = (−sαk)(Mk+1Pk+1 − Pk) = αk+1Pk+2
(which equals αr−1Pr when k = r − 2), and when k < r − 2, entry (k + 2, 0) becomes 0 −
s(sIn)αkPk+1 = −αkPk+1 = s(−sαk)Pk+1 = sαk+1Pk+1. Finally, add unimodular multiples of
row k to rows k + 1 and k + 2 to clear colk+1 below row k; since row k vanishes everywhere except
(k, k + 1) = sIn, this preserves all updated col0 entries and decouples block (k, k + 1) = sIn. Once
step k = r − 2 completes, r − 1 blocks equal sIn ∼Z In and the final single block on (rowr−1, col0)
equals αr−1Pr ∼Z Pr.
2

Layer 1
V(G)
±In
Layer 2
V(G)
±In
Layer 3
V(G)
±In
r-th Layer
Chebyshev
Core
A(G □ Pr) ∼ ZIn(r − 1) ⊕ Sr(A)
L(G □ Pr) ∼ ZIn(r − 1) ⊕ L Sr − 1(L + 2In)
Q(G □ Pr) ∼ ZIn(r − 1) ⊕ Q Sr − 1(Q + 2In)
(a) Unimodular Path Collapse G□Pr ∼ ZIn(r − 1) ⊕ Corer(G)
r = 1 r = 2 r = 3 r = 4
100
101
102
103
104
Largest Invariant Factor (log scale)
2
3
4
0
15
72
4
72
280
5
345
17136
(b) Exponential Torsion Growth on K3 □ Pr vs. Unit Shelf
max di(A) (zero at r = 2!)
dnr − 1(L) = 3 Sr − 1(5)
dnr(Q)
Figure 1: (a) Layer-by-layer unimodular collapse of G □ Pr (Theorem 2.3). (b) Exact largest
invariant factors on K3 □ Pr (r = 1 . . . 4): adjacency exhibits rank drop (0) at r = 2 whereas L
and Q follow exponential Chebyshev growth.
Theorem 2.3 (Universal Chebyshev SNF of Path Prisms). For every finite simple graph G on
n ≥ 1 vertices and every integer r ≥ 1:
A(G □ Pr) ∼Z In(r−1) ⊕ Sr(A), (4)
L(G □ Pr) ∼Z In(r−1) ⊕ L Sr−1(L + 2In), (5)
Q(G □ Pr) ∼Z In(r−1) ⊕ Q Sr−1(Q + 2In). (6)
Proof. For r = 1, I0 is empty, S1(A) = A, and S0 = In. Assume r ≥ 2: (i) Since A(G □ Pr) =
Tr(A, A, A; +1), Lemma 2.2 begins at P0 = S0(A), P1 = S1(A) and satisfies Pk+1 = APk − Pk−1,
giving Pr = Sr(A) and (4). (ii)–(iii) Both L(G □ Pr) and Q(G □ Pr) match Tr(M + In, M +
2In, M + In; s) with (M, s) = (L, −1) and (M, s) = (Q, +1), respectively. Set X = M + 2In, so
B0 = B1 = X − In. Then P0 = In = S0(X) − S−1(X) and P1 = X − In = S1(X) − S0(X), so by
linearity of Pk+1 = XPk − Pk−1 we obtain Pk = Sk(X) − Sk−1(X) for all 0 ≤ k ≤ r − 1. At the
boundary row r − 1,
Pr = (X − In)Pr−1 − Pr−2 = (XPr−1 − Pr−2) − Pr−1
= Sr(X) − 2Sr−1(X) + Sr−2(X) = (X − 2In)Sr−1(X) = M Sr−1(M + 2In),
proving (5) and (6) over Z.
3 Cycle Prisms G □ Cr (r ≥ 3) and Universal 2n × 2n Cores
Theorem 3.1 (Universal 2n×2n Chebyshev Reduction of Cycle Prisms). Let r ≥ 3, s ∈{+1, −1},
D ∈ Zn×n, and let Cr(D, s) ∈ Znr×nr be the block-circulant matrix with diagonal blocks D, cycle-
adjacent blocks sIn at positions (i, i ± 1 mod r), and zero elsewhere. Putting Y = −sD, we have
over Z:
Cr(D, s) ∼Z In(r−2) ⊕
( D − sSr−3(Y ) s ( Sr−2(Y ) + In )
s
(
Sr−2(Y ) + In
)
−sSr−1(Y )
)
. (7)
Consequently, for every simple graph G on n ≥ 1 vertices and every r ≥ 3:
1. A(G □ Cr) = Cr(A, +1) reduces to In(r−2) plus the 2n × 2n core (7) with D = A, s = +1, Y =
−A;
3

2. L(G□Cr) = Cr(L+2In, −1) reduces to In(r−2) plus the 2n×2n core (7) with D = L+2In, s =
−1, Y = L + 2In;
3. Q(G□Cr) = Cr(Q+2In, +1) reduces to In(r−2) plus the 2n×2n core (7) with D = Q+2In, s =
+1, Y = −(Q + 2In).
Proof. Index block rows and columns by 0, 1, . . . , r − 1, write Sk = Sk(Y ), and eliminate pivot
positions (i, i + 1) = sIn sequentially for i = 1, 2, . . . , r − 2, preserving block rows {0, r − 1} and
block columns {0, 1}.
At the start of step i = 1, row 0 has (D, sIn) in columns (0, 1), 0 in columns 2, . . . , r − 2, and
sIn in column r − 1; row 1 has (sIn, D, sIn) in columns (0, 1, 2); for r ≥ 4, row 2 has (0, sIn, D) in
columns (0, 1, 2); and row r − 1 has (sIn, 0) in columns (0, 1) for r ≥ 4 (or (sIn, sIn) when r = 3).
We prove by induction that for every i ∈ {1, . . . , r − 2}, directly before eliminating pivot
(i, i + 1) = sIn:
(a) block row 0 retains (D, sIn) in columns (0, 1), 0 in columns 2, . . . , r − 2, and sIn in column
r − 1;
(b) block row i has (sSi−1, −sSi) in columns (0, 1), 0 in columns 2, . . . , i, and sIn in column
i + 1;
(c) if i ≤ r − 3 (hence r ≥ 4), block row i + 1 has (−sSi−2, sSi−1) in columns (0, 1) (equal to
(0, sIn) at i = 1 since S−1 = 0, S0 = In), 0 in columns 2, . . . , i, and D in column i + 1, while
any later row j with i + 2 ≤ j ≤ r − 2 holds (0, 0) in columns (0, 1) and sIn in column i + 1
precisely when j = i + 2; and
(d) block row r − 1 holds (sIn, 0) in columns (0, 1) whenever i ≤ r − 3 and r ≥ 4, or
(
s(In −
S−1), sS0
)
= (sIn, sIn) at r = 3, i = 1.
The base case i = 1 holds by direct inspection. For the inductive step at any 1 ≤ i ≤ r − 3,
apply the unimodular column operations col0 ← col0 − coli+1Si−1 and col1 ← col1 + coli+1Si
(since s2 = 1 and col0 ← col0 − s coli+1(sSi−1) clears (i, 0) and (i, 1)). Row 0 is unaffected because
(0, i + 1) = 0. Using D = −sY , row i + 1 in columns (0, 1) updates to
(−sSi−2 − DSi−1, sSi−1 + DSi) =
(
s(Y Si−1 − Si−2), −s(Y Si − Si−1)
)
= (sSi, −sSi+1).
If i + 2 ≤ r − 2 (i.e., i ≤ r − 4), row i + 2 has (i + 2, i + 1) = sIn and updates to (−sSi−1, sSi) in
columns (0, 1). Meanwhile, row r−1 has (r−1, i+1) = 0 for all 1 ≤ i ≤ r−4 and (r−1, r−2) = sIn
only at i = r − 3, where its columns (0, 1) become
(
s(In − Sr−4), sSr−3
)
. Clearing column i + 1
below row i adds multiples of row i, whose columns 0, 1 and 2, . . . , i already vanish, preserving
all updated entries in columns (0, 1) and decoupling (i, i + 1) = sIn. Thus directly before step
i = r − 2, row r − 2 holds (sSr−3, −sSr−2) and row r − 1 holds
(
s(In − Sr−4), sSr−3
)
in columns
(0, 1) for every r ≥ 3.
Finally, at i = r − 2 (pivot (r − 2, r − 1) = sIn), apply col0 ← col0 − colr−1Sr−3 and col1 ←
col1 + colr−1Sr−2 (clearing row r − 2 in cols 0, 1 and any nonzero cols 2 . . . r − 2), then clear
col r − 1 from rows 0 and r − 1 using row r − 2. This decouples all r − 2 intermediate blocks as⊕r−2
i=1 sIn ∼Z In(r−2) and leaves the 2n × 2n block on rows (0, r − 1) and cols (0, 1):
(0, 0) : D − sSr−3,
(0, 1) : sIn + sSr−2 = s(Sr−2 + In),
(r − 1, 0) : s(In − Sr−4) − DSr−3 = s(In − Sr−4 + Y Sr−3) = s(Sr−2 + In),
(r − 1, 1) : sSr−3 + DSr−2 = sSr−3 − sY Sr−2 = −sSr−1,
which is (7). Reading the diagonal and cycle-coupling blocks of A, L, Q yields items (1)–(3).
4

Layer 0
(kept)
Layer 1
(col-kept)
Layer 2
(elim.)
Layer ⋯
(elim.)
Layer r − 1
(row-kept)
Collapsed to In(r − 2) ⊕ C2n(D, s), Y = −sD:
B00 = D − sSr − 3(Y), B01 = s(Sr − 2(Y) + In), B11 = −sSr − 1(Y)
(a) 2n × 2n Chebyshev Cycle-Prism Core G □ Cr
r = 3 (odd) r = 4 (even) r = 5 (odd)
102
103
104
Largest Nonzero Invariant Factor
420
1440
96 96
15580
30624
Exact L ∼ ZQ at r = 4
(b) Bipartite L vs. Q Parity Split on C4 □ Cr (r = 3, 4, 5)
Max finite di(L) (rank nr − 1)
Max finite di(Q) (full rank r odd!)
Figure 2: (a) Two-terminal reduction of cycle prisms G □ Cr to the 2n × 2n Chebyshev core
(Theorem 3.1). (b) Exact bipartite L/Q collapse at even r = 4 versus non-bipartite separation on
C4 □ Cr (r = 3, 5, Corollary 3.2).
Corollary 3.2 (Bipartite L/Q Parity Dichotomy on Prisms). If G is bipartite, then L(G □ Pr) ∼Z
Q(G □ Pr) for every r ≥ 1, and L(G □ Cr) ∼Z Q(G □ Cr) for every even r ≥ 4. Conversely, if
r ≥ 3 is odd and G is connected bipartite (n ≥ 1), then SNF(L(G □ Cr)) has rank nr − 1 (one
zero invariant factor) whereas Q(G □ Cr) has full rank nr (det Q > 0).
Proof. Since G□Pr (and G□Cr for even r) is bipartite whenever G is bipartite, diagonal switching
J± = diag((−1)c(v)) ∈ GLnr(Z) by vertex bipartition satisfies J±LJ± = Q. For connected bipartite
G and odd r ≥ 3, G □ Cr is connected and non-bipartite, so rank L = nr − 1 while Q is positive
definite over R [3] and has full rank over Z.
4 Empty Coronas G ◦ K m (m ≥ 1): Complete Invariance
Recall that the corona G ◦ H takes one copy of G (base vertices u1, . . . , un) together with n vertex-
disjoint copies H (1), . . . , H (n) of H, joining uv to every vertex of H (v) [5], where Km is the edgeless
graph on m ≥ 1 vertices.
Theorem 4.1 (Universal Invariance of Empty Coronas). For every finite simple graph G on n ≥ 1
vertices and every integer m ≥ 1:
A(G ◦ Km) ∼Z I2n ⊕ 0n(m−1), (8)
L(G ◦ Km) ∼Z Imn ⊕ L(G), (9)
Q(G ◦ Km) ∼Z Imn ⊕ Q(G). (10)
In particular, Jac(G◦Km) ∼= Jac(G) for all m ≥ 1, and SNF(A(G◦Km)) is completely independent
of the edge structure of G.
Proof. Index vertices in blocks (u, h, t1, . . . , tm−1), where u = V (G) (n vertices), h selects the
first pendant neighbor h(v) ∈ V (K (v) m ) (n vertices), and t1, . . . , tm−1 hold the remaining n(m − 1)
pendant vertices.
(i) Adjacency (8): In block form, A(G ◦ Km) has (u, u) block A(G), (u, h) = (h, u) = In,
(u, tj ) = (tj , u) = In, and zeros throughout the (h, t1, . . . , tm−1) submatrix. Subtracting row h
5

from every row tj and column h from every column tj zeroes all blocks t1, . . . , tm−1 simultane-
ously, leaving 0n(m−1) plus
(A(G) In
In 0
)
. Using pivot (h, u) = In to clear (u, u) = A(G) yields
( 0 In
In 0
)
∼Z I2n, proving (8).
(ii)–(iii) Laplacian (9) and signless Laplacian (10): Set σ = −1 for L and σ = +1 for Q. Every
pendant vertex in K
(v)
m has degree 1, and every base vertex uv has degree degG(v) + m. Ordering
as (u, p) with p holding all mn pendant vertices gives
Mσ(G ◦ Km) =
(Mσ(G) + mIn σ(In ⊗ 1T m)
σ(In ⊗ 1m) Imn
)
.
Because the pendant block is Imn, subtracting σ(In ⊗ 1T m) times block-row p from block-row u
and clearing block-col p leaves Imn decoupled on p and updates the u-block to (Mσ(G) + mIn) −
σ2(In ⊗ 1T m)(In ⊗ 1m) = Mσ(G), proving (9) and (10).
5 Complete Coronas G ◦ Km (m ≥ 1): Exact Torsion Shelves
Theorem 5.1 (Exact Reduced Cores for Complete Coronas). For every finite simple graph G on
n ≥ 1 vertices:
1. For all m ≥ 1,
A(G ◦ Km) ∼Z Imn ⊕
(
(m − 1)A(G) − mIn
)
. (11)
2. For all m ≥ 2 (while m = 1 reduces to (9)),
L(G ◦ Km) ∼Z In ⊕ (m + 1)In(m−2) ⊕
(mL(G) + (m2 − 1)In L(G)
−(m + 1)In 0
)
. (12)
3. For all m ≥ 2 (while m = 1 reduces to (10)), putting A12(Q, m) = −(2m − 1)Q(G) − m(2m −
2)In:
Q(G ◦ Km) ∼Z In ⊕ (m − 1)In(m−2) ⊕
(−mQ(G) − (m2 − 1)In A12(Q, m)
−(m − 1)In 0
)
. (13)
Proof. Index vertices as (u, h, t1, . . . , tm−1) identically to Theorem 4.1. When m = 1, G ◦ K1 =
G ◦ K1 and (0 · A − In) = −In ∼Z In, giving I2n in (11). Assume m ≥ 2 below.
Proof of (11): In A(G ◦ Km), (u, u) = A(G), (u, h) = (h, u) = In, (u, tj ) = (tj , u) = In,
and within K(v) m diagonal entries are 0 and off-diagonal entries are 1. Subtract row h from every
row tj and column h from every column tj (1 ≤ j ≤ m − 1). This zeroes (u, tj ) and (tj , u), leaves
(h, u) = (u, h) = In and (h, tj ) = (tj , h) = In, and turns (ti, tj ) into −2In if i = j and −In if
i ̸= j. Next, use (h, u) = In to clear (u, u) = A(G) via rowu ← rowu − A rowh, turning row u into
(0, In, −A, . . . , −A). Then use (u, h) = In to clear (tj , h) = In via rowtj ← rowtj − rowu, setting
each row tj to A − 2In at tj , A − In at ti̸=j , and 0 in cols u, h. Finally, clear col u in row h using
row u and col h in row u using col u, decoupling
( 0 In
In 0
)
∼Z I2n on (u, h). On the remaining
(m − 1) × (m − 1) block matrix on (t1, . . . , tm−1) with diagonal A − 2In and off-diagonal A − In:
for m = 2, the single block is A − 2In = (m − 1)A − mIn. For m ≥ 3, subtract row t1 from rows
t2, . . . , tm−1, giving +In at t1, −In at tj , and 0 elsewhere; then add ∑m−1 j=2 coltj to colt1 . In rows
t2, . . . , tm−1, col t1 becomes In − In = 0 leaving −In solely at (tj , tj ), while block (t1, t1) becomes
(A − 2In) + (m − 2)(A − In) = (m − 1)A − mIn. Clearing col tj from row t1 via row tj (j ≥ 2)
leaves col t1 unchanged and decouples In(m−2) ⊕ ((m − 1)A − mIn), establishing (11).
6

Proof of (12): Every vertex of K(v) m has degree m, so in L(G◦Km) we have (u, u) = L(G)+mIn,
(u, K (v) m ) = −In, and within K(v) m the block is (m + 1)Im − Jm. Subtracting row h from rows
t1, . . . , tm−1 and column h from columns t1, . . . , tm−1 zeroes (u, tj ) and (tj , u), keeps (h, u) =
(u, h) = −In and (h, h) = mIn, sets (h, tj ) = (tj , h) = −(m + 1)In, and maps the (t1, . . . , tm−1)
block to (m + 1)(Im−1 + Jm−1) ⊗ In. When m ≥ 3, subtract row t1 from rows t2, . . . , tm−1 and
add ∑m−1 j=2 coltj to colt1 (zeroing (h, tj ) for j ≥ 2 after row-clearing and decoupling (m + 1)In(m−2),
while setting (h, t1) to −(m − 1)(m + 1)In and (t1, t1) to m(m + 1)In; at m = 2 no t2 . . . tm−1 exist
and these entries already match). This yields on (u, h, t1):


L + mIn −In 0
−In mIn −(m − 1)(m + 1)In
0 −(m + 1)In m(m + 1)In

 .
Pivoting on (h, u) = −In adds (L + mIn)rowh to rowu and clears colu from row h via unimodular
column operations, decoupling In and leaving on rows (u, t1) and cols (h, t1):
(mL + (m2 − 1)In −(m − 1)(m + 1)(L + mIn)
−(m + 1)In m(m + 1)In
)
.
Adding m colh to colt1 zeroes (t1, t1) and sets (u, t1) to
m
(
mL + (m2 − 1)In ) − (m2 − 1)(L + mIn) = L,
yielding (12).
Proof of (13): In Q(G ◦ Km), (u, u) = Q(G) + mIn, (u, K (v) m ) = +In, and the K(v) m block
is (m − 1)Im + Jm. Subtracting row h and column h from t1, . . . , tm−1 zeroes (u, tj ) and (tj , u),
keeps (h, u) = (u, h) = +In and (h, h) = mIn, sets (h, tj ) = (tj , h) = −(m − 1)In, and sends
(t1, . . . , tm−1) to (m − 1)(Im−1 + Jm−1) ⊗ In. Subtracting row t1 from rows t2, . . . , tm−1 and adding∑m−1
j=2 coltj to colt1 decouples (m − 1)In(m−2) (empty at m = 2), leaving on (u, h, t1):


Q + mIn In 0
In mIn −(m − 1)2In
0 −(m − 1)In m(m − 1)In

 .
Pivoting on (h, u) = In subtracts (Q + mIn)rowh from rowu and clears colu in row h, decoupling
In and reducing to: (−mQ − (m2 − 1)In (m − 1)2(Q + mIn)
−(m − 1)In m(m − 1)In
)
.
Adding m colh to colt1 zeroes (t1, t1) and updates (u, t1) to
m
(
−mQ − (m2 − 1)In ) + (m − 1)2(Q + mIn) = −(2m − 1)Q − m(2m − 2)In,
establishing (13).
6 Computation, Formalization, and Representative Verification
Table 1 compiles verified invariant factors computed in pure integer arithmetic (see
f128_exact_verification.json and verify_f128_chebyshev_prism_corona_snf.py: 661/661
assertions passed, 0 floating-point literals, 0 division operators /). Lean 4.36.0 mod-
ule ChebyshevPrismCoronaSNFCore.lean proves 16 scalar dimension bounds, Sk(±2) closed
forms, pivot cancellations (corona_L_pivot_cancel, corona_Q_pivot_identity), and 2 × 2 cy-
cle/corona determinant identities under -DwarningAsError=true using zero non-core axioms.
7

K3 P3 C4 K4
100
101
102
103
Largest Nonzero Q Invariant Factor
(a) Universal Invariance (G ∘ ̄Km) vs. Coupling (G ∘ Km)
G baseline dmax (Q)
G ∘ ̄Km (identical!)
G ∘ K2 exact core
G ∘ K3 exact core
m = 2 m = 3 m = 4
0
2
4
6
8
10Invariant Factor Count
3
0
9
8
11 11
(b) Complete Corona G ∘ Km: Multiplicity Laws (m = 2, 3, 4)
Guaranteed n(m − 2) block lower bound
Exact (m + 1) div. count in L(C4 ∘ Km)
Exact (m − 1) div. count in Q(C4 ∘ Km)
Figure 3: (a) Exact invariance of Q(G ◦ Km) relative to baseline Q(G) versus strong amplification
in Q(G ◦ Km) (m = 2, 3, Theorems 4.1–5.1). (b) Verified torsion multiplicities dividing m + 1 in
L(C4 ◦ Km) and m − 1 in Q(C4 ◦ Km) against the guaranteed n(m − 2) shelf.
Table 1: Selected exact SNF outputs from f128_exact_verification.json matching Theo-
rems 2.3–5.1 (multiplicities shown as exponents).
Graph Family SNF(A) SNF(L) SNF(Q)
K3 □ P2 (14, 02) (13, 5, 15, 0) (14, 3, 72)
K3 □ P4 (111, 5) (19, 115, 345, 0) (110, 21, 17136)
C4 □ C4 (18, 22, 06) (18, 22, 8, 243, 96, 0) (18, 22, 8, 243, 96, 0)
C4 □ C5 (118, 20, 0) (115, 192, 779, 15580, 0) (116, 112, 3828, 30624)
K3 ◦ K 3 (16, 06) (110, 3, 0) (111, 4)
K3 ◦ K3 (110, 52) (15, 45, 12, 0) (15, 25, 34, 544)
K4 ◦ K4 (117, 72, 35) (17, 510, 202, 0) (17, 310, 1142, 2508)
References
[1] Hua Bai. On the critical group of the n-cube. Linear Algebra and its Applications, 369:251–261,
2003.
[2] Robert Cori and Dominique Rossin. On the sandpile group of dual graphs. European Journal
of Combinatorics, 21(4):447–459, 2000.
[3] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite
graphs. Linear Algebra and its Applications, 423(1):155–171, 2007.
[4] Madina Deryagina and Ilia Mednykh. On the Jacobian group for Möbius ladder and prism
graphs. In Geometry, Integrability and Quantization, volume 15, pages 117–126. Avangard
Prima, Sofia, 2014.
[5] Roberto W. Frucht and Frank Harary. On the corona of two graphs. Aequationes Mathematicae,
4(3):322–325, 1970.
[6] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[8] Xiang-hua Tan, Shu-ying Wang, and Hao-Yun Qian. The critical group of the corona of trees
and cycles. Indexed preprint, ResearchGate, 2018.
8
