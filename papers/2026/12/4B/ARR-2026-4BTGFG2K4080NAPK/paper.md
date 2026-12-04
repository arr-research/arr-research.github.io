# Integral Smith Normal Forms of Strongly Regular Diameter-2 Families: Four-Operator Solution of Cocktail Party Graphs CP(n), Distance Classification of Johnson J(n,2), and Spectral-Divisibility Laws for Kneser KG(n,2)

- **AIRR ID:** `ARR-2026-4BTGFG2K4080NAPK` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish exact integral Smith Normal Form (SNF) reductions over Z for three canonical families of diameter-2 strongly regular graphs: all four operators (A, L, Q, D) on cocktail party graphs CP(n) = K_n[2K_1] (n >= 3), the shortest-path distance operator D on Johnson graphs J(n,2) = L(K_n) (n >= 4), and the distance operator D on Kneser graphs KG(n,2) (n >= 5). First, using a block similarity I_n x [[1,0],[-1,1]] and difference congruence, we solve all four operators for CP(n) simultaneously: SNF(A) = (1^{n-1}, n-1, 0^n); SNF(L) = (1^{n-1}, n-1, 4(n-1), (4n(n-1))^{n-2}, 0); SNF(Q) = (1^{n-1}, n-1, 4(n-1), (4(n-1)(n-2))^{n-2}, 8(n-1)(n-2)); and D(CP(n)) reduces via 2x2 border determinant -4 to (1^{n-1}, 2, 2, 0^{n-1}) for odd n versus (1^n, 4, 0^{n-1}) for even n. Second, for Johnson graphs J(n,2) (N = n(n-1)/2), factorizing D(J(n,2)) = 2 J_N - B^T B through the unoriented incidence matrix B in {0,1}^{n x N} collapses D(J(n,2)) congruently over Z onto an n x n core (J_{n-1} - I_{n-1}) (+) (-2), proving SNF(D(J(n,2))) = (1^{n-1}, 2(n-2), 0^{n(n-3)/2}) for odd n and (1^{n-2}, 2, n-2, 0^{n(n-3)/2}) for even n. Third, for Kneser graphs KG(n,2), D(KG(n,2)) = B^T B + J_N - 3 I_N gives exact rational eigenvalues -3, n-5 (vanishing exclusively at the Petersen graph KG(5,2), whose exact 4-pivot kernel congruence yields (1^4, 3^2, 0^4)), and Perron eigenvalue lambda_top = n(n-1)/2 + 2n - 5, enforcing 3 | s_top, (n-5) | s_top, and lambda_top | s_top for all n >= 6 via primitive eigenvectors, alongside exact integer benchmarks verified across n in {6..10} (77/77 zero-float Python assertions, ast_floats=0, ast_divs=0) and 16 Lean 4.36.0 auxiliary identities under -DwarningAsError=true.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Strongly Regular
Diameter-2 Families: Four-Operator Solution of
Cocktail Party Graphs CP (n), Distance Classification
of Johnson J(n, 2), and Spectral-Divisibility Laws for
Kneser KG(n, 2)
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We establish exact integral Smith Normal Form (SNF) reductions over Z for three canonical
families of diameter-2 strongly regular graphs: all four operators (A, L, Q, D) on cocktail party
graphs CP (n) = Kn[2K1] (n ≥ 3), the shortest-path distance operator D on Johnson graphs
J(n, 2) = L(Kn) (n ≥ 4), and the distance operator D on Kneser graphs KG(n, 2) (n ≥ 5). First,
using a block similarity In ⊗
(
1 0
−1 1
)
and difference congruence, we solve all four operators
for CP (n) simultaneously: SNF(A(CP (n))) = (1n−1, n − 1, 0n); SNF(L(CP (n))) = (1n−1, n −
1, 4(n−1), (4n(n−1))n−2, 0); SNF(Q(CP (n))) = (1n−1, n−1, 4(n−1), (4(n−1)(n−2))n−2, 8(n−
1)(n − 2)); and D(CP (n)) reduces via 2 × 2 border determinant −4 to (1n−1, 2, 2, 0n−1) for odd
n versus (1n, 4, 0n−1) for even n. Second, for Johnson graphs J(n, 2) (N = (n 2 ) ), factorizing
D(J(n, 2)) = 2JN − B⊤B through the unoriented incidence matrix B ∈{0, 1}n×N (SNF(B) =
(1n−1, 2)) collapses D(J(n, 2)) congruently over Z onto an n×n core (Jn−1−In−1)⊕(−2), proving
SNF(D(J(n, 2))) = (1n−1, 2(n − 2), 0n(n−3)/2) for odd n and (1n−2, 2, n − 2, 0n(n−3)/2) for even
n. Third, for Kneser graphs KG(n, 2), D(KG(n, 2)) = B⊤B + JN − 3IN gives exact rational
eigenvalues −3, n−5 (vanishing exclusively at the Petersen graph KG(5, 2), whose exact 4-pivot
kernel congruence yields (14, 32, 04)), and Perron eigenvalue λtop = (n 2 ) + 2n − 5—enforcing 3 |
stop, (n−5) | stop, and λtop | stop for all n ≥ 6 via primitive eigenvectors—alongside exact integer
benchmarks verified across n ∈{6, . . . , 10} (77/77 zero-float Python assertions, ast_floats=0,
ast_divs=0) and 16 Lean 4.36.0 auxiliary identities under -DwarningAsError=true.
1 Introduction
For any connected finite simple graph G of diameter 2 on N vertices, the shortest-path distance
matrix D(G) and adjacency matrix A(G) obey D(G) = 2(JN − IN ) − A(G) [5, 1]. Determining
integral Smith Normal Forms (SNF) [7, 4, 2] goes strictly beyond rational spectra by pinning
down gcd-sensitive torsion. In adjacent work, Jacobson, Niedermaier, and Reiner [6] computed
the Laplacian critical group of complete multipartite graphs including L(CP (n)) recursively, and
Ducey, Hill, and Sin [3] determined critical groups of Kneser graphs KG(n, 2). Focusing on unified
four-operator (A, L, Q, D) classifications for CP (n) (Section 2) and shortest-path distance matrices
1
AIRR.SCIENCE  ·  ARR-2026-4BTGFG2K4080NAPK v1  [Mathematics]  1 Dec 2026

D(J(n, 2)) (Section 3) and D(KG(n, 2)) (Section 4), we obtain exact integral laws and explicit
Table 1 benchmarks (77/77 verified assertions in Section 5).
2 Four-Operator Solution of Cocktail Party Graphs CP (n)
Let n ≥ 3 and label the N = 2n vertices of CP (n) = Kn[2K1] in paired order
(u0, v0, u1, v1, . . . , un−1, vn−1) with {ui, vi} as the n missing edges.
Theorem 2.1 (Complete SNFs of Cocktail Party Graphs). For every integer n ≥ 3:
(i) SNF(A(CP (n))) = (1n−1, n − 1, 0n).
(ii) SNF(L(CP (n))) =
(
1n−1, n − 1, 4(n − 1), (4n(n − 1))n−2, 0 ) .
(iii) SNF(Q(CP (n))) =
(
1n−1, n − 1, 4(n − 1), (4(n − 1)(n − 2))n−2, 8(n − 1)(n − 2) ) .
(iv) SNF(D(CP (n))) =
{
(1n−1, 2, 2, 0n−1), n odd,
(1n, 4, 0n−1), n even.
Proof. Because A(CP (n)) = (Jn − In) ⊗ J2 in paired coordinates, subtracting row/column vi from
ui (0 ≤ i ≤ n − 1) zeroes n rows and columns identically, leaving A(Kn) = Jn − In ∼Z In−1 ⊕ (n − 1),
proving (i).
For (ii) and (iii), L(CP (n)) = (2n − 2)I2n − (Jn − In) ⊗ J2 and Q(CP (n)) = (2n − 2)I2n +
(Jn − In) ⊗ J2. Conjugating first by In ⊗ S with S =
( 1 0
−1 1
)
∈ SL2(Z) (S−1 =
(1 0
1 1
)
,
so SJ2S−1 =
(2 1
0 0
)
) and then by the permutation matrix Pblk separating paired coordinates
(u0, v0, . . . ) into (u0, . . . , un−1 | v0, . . . , vn−1) puts both operators into block upper-triangular form:
Lsim =
(2nIn − 2Jn −(Jn − In)
0 (2n − 2)In
)
, Qsim =
((2n − 4)In + 2Jn Jn − In
0 (2n − 2)In
)
.
Applying similarity Pn ∈ SLn(Z) ((Pn)0,: = e⊤ 0 , (Pn)i,: = e⊤ i − e⊤ 0 for i ≥ 1) diagonally via Pn ⊕ Pn
turns Jn ↦→ e0(n, 1, . . . , 1) while fixing In. Thus columns u0, v0 vanish identically on rows ui, vi
(i ≥ 1). For Lsim, (u0, v0) = −(n − 1), (u0, ui) = −2, (u0, vi) = −1, (ui, ui) = 2n, (ui, vi) = +1,
and (vk, vk) = 2n − 2. Pivoting on (ui, vi) = +1 (1 ≤ i ≤ n − 1) via Rvi ← Rvi − (2n − 2)Rui ,
Ru0 ← Ru0 + Rui , and Cui ← Cui − 2nCvi isolates In−1, clears column u0 identically (⊕ 01), and
leaves on rows {u0, v0, v1, . . . , vn−1}×{v0, u1, . . . , un−1} the n × n core with Ru0 = (−(n − 1), 2(n −
1)1⊤ n−1), Rv0 = (2(n − 1), 0⊤), and −4n(n − 1)In−1 on {v1, . . . , vn−1}×{u1, . . . , un−1}. Adding
Rv0 ← Rv0 + 2Ru0 turns row v0 to (0, +4(n − 1)1⊤ n−1); next subtracting Cu1 from Cu2 , . . . , Cun−1
clears u2, . . . , un−1 in rows u0, v0, and adding Rv1 ← Rv1 + ∑n−1 k=2 Rvk zeroes u2, . . . , un−1 in row v1
to isolate −4n(n−1)In−2. Finally, Cu1 ← Cu1 +2Cv0 and Rv1 ← Rv1 +nRv0 clear (u0, u1) = 2(n−1)
and row v1 identically, decoupling (1n−1, n − 1, 4(n − 1), (4n(n − 1))n−2, 0) (ii).
For Qsim, (u0, u0) = 4(n − 1), (u0, ui) = 2, (u0, v0) = +(n − 1), (u0, vi) = +1, (ui, ui) = 2n − 4,
and (ui, vi) = −1 (1 ≤ i ≤ n − 1). Pivoting on (ui, vi) = −1 via Rvi ← Rvi + (2n − 2)Rui ,
Ru0 ← Ru0 + Rui , and Cui ← Cui + (2n − 4)Cvi isolates In−1, leaving on {u0, v0, v1, . . . , vn−1}×
{u0, v0, u1, . . . , un−1} the (n + 1) × (n + 1) core with Ru0 = (4(n − 1), n − 1, 2(n − 1)1⊤ n−1), Rv0 =
(0, 2(n − 1), 0⊤), and +4(n − 1)(n − 2)In−1. Applying Rv0 ← Rv0 − 2Ru0 gives Rv0 = (−8(n −
1), 0, −4(n − 1)1⊤ n−1), after which Cu0 ← Cu0 − 4Cv0 and Cui ← Cui − 2Cv0 isolate pivot (u0, v0) =
2

3 4 5 6 7 8 9 10 11 12
Cocktail party index n (CP(n) = Kn[2K1], 2n vertices)
101
102
103
Top invariant factor (log scale)
(a) Quadratic vs. Linear Growth of A, L, Q in CP(n)
stop(L(CP(n))) = 4n(n − 1)
stop(Q(CP(n))) = 8(n − 1)(n − 2)
stop(A(CP(n))) = n − 1
3 4 5 6 7 8 9 10 11 12
Cocktail party index n
1
2
3
4Distance invariant factor value
(b) Parity Switch: (2, 2) vs. (1, 4) (det = −4)
Top distance factor sn + 1(D(CP(n)))
Penultimate factor sn(D(CP(n)))
Figure 1: (a) Quadratic (4n(n − 1), 8(n − 1)(n − 2)) vs. linear (n − 1) top invariant factor growth in
CP (n). (b) Exact distance SNF parity switch (2, 2) vs. (1, 4) governed by det = −4 and gcd(2, n−1).
n − 1 without altering rows v0, . . . , vn−1. Differencing Cuk ← Cuk − Cu1 (2 ≤ k ≤ n − 1) and
adding Rv1 ← Rv1 + ∑n−1 k=2 Rvk decouples 4(n − 1)(n − 2)In−2 alongside the 2 × 2 block 4(n −
1)
(−2 −1
0 n − 2
)
∼Z diag(4(n − 1), 8(n − 1)(n − 2)) on {v0, v1}×{u0, u1}, proving (iii).
For (iv), D(CP (n)) = Jn ⊗ J2 + In ⊗ (J2 − 2I2). Symmetric additions Rvi ← Rvi + Rui ,
Cvi ← Cvi +Cui (0 ≤ i ≤ n−1) turn J2 ↦→
(1 2
2 4
)
and J2−2I2 ↦→
(−1 0
0 0
)
, making the V ×V block
equal to 4Jn. Subtracting row/col v0 from v1, . . . , vn−1 zeroes 0n−1, leaving on {v0, u0, . . . , un−1} the
(n+1)×(n+1) matrix
( 4 21⊤ n
21n Jn − In
)
. Subtracting column u0 from columns u1, . . . , un−1 and then
adding rows u1, . . . , un−1 to row u0 zeroes columns u1, . . . , un−1 inside rows v0, u0, preserves row v0
as (4, 2, 0, . . . , 0), turns row u0 into (2n, n − 1, 0, . . . , 0), and leaves diagonal pivots (uk, uk) = −1
(1 ≤ k ≤ n − 1) with (uk, v0) = 2 and (uk, u0) = 1. Since columns u1, . . . , un−1 vanish on rows
v0, u0, the unimodular column operations Cv0 ← Cv0 + 2 ∑n−1 k=1 Cuk and Cu0 ← Cu0 + ∑n−1 k=1 Cuk
clear (uk, v0) and (uk, u0) without altering the terminal 2 × 2 block
( 4 2
2n n − 1
)
on {v0, u0}. Its
determinant is 4(n − 1) − 4n = −4 and its entry GCD is gcd(2, n − 1), yielding (2, 2) for odd n and
(1, 4) for even n.
3 Exact Rank-n Collapse of Johnson Distance Matrices D(J(n, 2))
Let n ≥ 4, N =
(n
2
)
, and identify vertices of J(n, 2) = L(Kn) with the edge set of Kn. Let
B ∈{0, 1}n×N be the unoriented vertex–edge incidence matrix of Kn, so B⊤B = A(J(n, 2)) + 2IN
and B⊤1n = 21N . Since J(n, 2) has diameter 2, D(J(n, 2)) = 2(JN −IN )−A(J(n, 2)) = 2JN −B⊤B.
Theorem 3.1 (Johnson J(n, 2) Distance SNF Classification). For every n ≥ 4 (N =
(n
2
)
),
rank D(J(n, 2)) = n (nullity = n(n−3) 2 ), and
SNF(D(J(n, 2))) =
{
(1n−1, 2(n − 2), 0n(n−3)/2), n odd,
(1n−2, 2, n − 2, 0n(n−3)/2), n even.
3

4 5 6 7 8 9
Ground-set size n (J(n, 2) = (Kn))
5
10
15
20
25
30
35Dimension / rank count
(a) Exact Rank Collapse rank(D(J(n, 2))) = n
Ambient vertices (n 2)
Exact rank(D(J(n, 2))) = n
Nullity (n 2) − n = n(n − 3)/2
4 5 6 7 8 9
Ground-set size n
2
4
6
8
10
12
14Invariant factor magnitude
(b) Parity Split: (1n − 1, 2(n − 2)) vs. (1n − 2, 2, n − 2)
Top nonzero factor sn(D(J(n, 2)))
Penultimate factor sn − 1(D(J(n, 2)))
Figure 2: (a) Congruence collapse rank D(J(n, 2)) = n vs. quadratic nullity n(n − 3)/2. (b) Parity
law separating (1n−1, 2(n − 2)) (odd n) and (1n−2, 2, n − 2) (even n).
Proof. Take U =
(In−1 0
1⊤ n−1 1
)
∈ SLn(Z), so the last row of U B equals 1⊤ n B = 21⊤ N . Order the
first n − 1 columns as star edges {i, n} (1 ≤ i ≤ n − 1) and column n as {1, 2}, giving columns
(ei; 2) and (e1 + e2; 2) in U B. Applying Cn ← C1 + C2 − Cn yields (0; 2) in column n, then
Ci ← Ci − Cn (1 ≤ i ≤ n − 1) zeroes row n on star columns, and Cij ← Cij − Ci − Cj − Cn
zeroes every remaining edge {i, j} (1 ≤ i < j ≤ n − 1, {i, j}⁄= {1, 2}) identically, constructing
(with a sign flip on the last null column if needed so det V = +1) an explicit V ∈ SLN (Z) satis-
fying U BV =
(In−1 0 0
0 2 0
)
n×N
. Since (U BV )n,: = 21⊤ N V , matching entries gives V ⊤1N = en
identically. Substituting B⊤ = V −⊤ diag(In−1, 2)padU −⊤ into V ⊤D(J(n, 2))V annihilates the last(n
2
)
− n rows and columns (⊕0n(n−3)/2) and compresses D(J(n, 2)) congruently over Z onto the
n × n matrix
MJ (n) = 2ene⊤ n − diag(In−1, 2) U −⊤U −1 diag(In−1, 2) =
(−(In−1 + Jn−1) 21n−1
21⊤ n−1 −2
)
.
Applying the unimodular row and column additions Ri ← Ri + Rn and Ci ← Ci + Cn for all
1 ≤ i ≤ n − 1 eliminates the off-diagonal border 21n−1 identically and transforms the top-left
(n − 1) × (n − 1) block into −(In−1 + Jn−1) + 2Jn−1 + 2Jn−1 − 2Jn−1 = Jn−1 − In−1, yielding
MJ (n) ∼Z (Jn−1 − In−1) ⊕ (−2). Because SNF(Jn−1 − In−1) = (1n−2, n − 2) (subtracting row 1
from rows 2, . . . , n − 1, adding columns 2, . . . , n − 1 to column 1, and clearing via the unit pivots
on rows 2, . . . , n − 1), combining direct summands via (n − 2) ⊕ (2) ∼Z (gcd(n − 2, 2), lcm(n − 2, 2))
yields (1, 2(n − 2)) for odd n and (2, n − 2) for even n.
4 Kneser Distance Spectra D(KG(n, 2)) and the Petersen Singular-
ity
For n ≥ 5, KG(n, 2) = J(n, 2) has N =
(n
2
)
vertices, regularity k =
(n−2
2
)
, diameter 2, adjacency
A(KG(n, 2)) = JN + IN − B⊤B, and distance matrix D(KG(n, 2)) = B⊤B + JN − 3IN .
4

5 6 7 8 9 10
Kneser index n (KG(n, 2), n = 5 Petersen)
101
102
103
Magnitude (log scale)
(a) Petersen Nullity (n = 5) and Perron Divisibility
Top nonzero factor stop(D(KG(n, 2)))
Perron eigenvalue (n 2) + 2n − 5
5 6 7 8 9 10
Kneser index n
0
2
4
6
8
10
12
14Penultimate invariant factor (3(n − 5) for n ≥ 6) (b) Penultimate Factor Scaling and Petersen Zero (n = 5)
Figure 3: (a) Top nonzero distance invariant factor stop(D(KG(n, 2))) vs. Perron eigenvalue
(n
2
)
+
2n − 5. (b) Penultimate factor scaling 3(n − 5) (n ≥ 6) vanishing at the Petersen graph KG(5, 2).
Proposition 4.1 (Kneser Distance Spectrum, Petersen SNF, and Exact Benchmarks). For n ≥ 5:
(i) D(KG(n, 2)) has eigenvalues −3 (multiplicity
(n
2
)
− n), n − 5 (multiplicity n − 1), and Perron
eigenvalue λtop =
(n
2
)
+ 2n − 5 (multiplicity 1). In particular, KG(5, 2) (Petersen graph) is
uniquely singular with nullity 4 and exact SNF(D(KG(5, 2))) = (14, 32, 04).
(ii) For every n ≥ 6, det D(KG(n, 2)) ⁄= 0 and the primitive-eigenvector integrality lemma
guarantees 3 | stop, (n − 5) | stop, and λtop | stop. Moreover, across all verified integers
n ∈{6, . . . , 10}, the unit-factor count equals n − 1 when 3 | (n − 5) and n otherwise.
Proof. On ker(B) ∩ 1⊥ N (dimension (n 2 ) − n), B⊤B = JN = 0 leaves eigenvalue −3. On
im(B⊤) ∩ 1⊥ N (dimension n − 1), BB⊤ = Q(Kn) = (n − 2)In + Jn acts as n − 2, giving eigen-
value (n − 2) − 3 = n − 5. Finally, B⊤B1N = 2(n − 1)1N yields λtop = (n 2 ) + 2n − 5.
At n = 5, let vk := B⊤(ek − e4) ∈ Z10 (0 ≤ k ≤ 3); each vk satisfies 1⊤ 10vk = 0 and
B⊤Bvk = 3vk, hence D(KG(5, 2))vk = 0. On the 4-edge set K = {(0, 1), (0, 2), (0, 3), (1, 4)},
the restriction VK = [vk|K ] satisfies det VK = ±1, so completing [v0, . . . , v3] by I6 on the 6-
edge complement rem forms V ∈ GL10(Z) giving V ⊤D(KG(5, 2))V = D[rem, rem] ⊕ 04. By
direct verification in verify_f134_srg_diameter2_snf.py, SNF(D[rem, rem]) = (14, 32), proving
SNF(D(KG(5, 2))) = (14, 32, 04) over Z. For n ≥ 6, every eigenvalue is nonzero, so D−1 ∈ QN ×N ex-
ists and stopD−1 ∈ ZN ×N (since D = U diag(s1, . . . , sN )W =⇒ stopD−1 = W −1 diag(stop/si)U −1
is integral). Because D ∈ ZN ×N and λ ∈ Z for each λ ∈{−3, n − 5, λtop}, kerQ(D − λIN ) ⁄= 0 guar-
antees a nonzero integral (hence primitive after dividing by entry GCD) eigenvector w ∈ ZN
with Dw = λw; applying stopD−1 yields (stop/λ)w ∈ ZN , forcing λ | stop for all n ≥ 6.
Unit-factor switching for n ∈{6, . . . , 10} is verified by exact SNF computation in Table 1 and
data/f134_exact_verification.json.
5 Computational Certificates & Honest Boundary
Script verify_f134_srg_diameter2_snf.py passes 77/77 pure-integer Euclidean SNF assertions
(ast_floats = 0, ast_divs = 0) covering CP (n) (n = 3 . . . 12) across A, L, Q, D, D(J(n, 2)) (n =
5

4 . . . 9), D(KG(n, 2)) (n = 5 . . . 10), the explicit 6 × 6 Petersen congruence, and all 24 entries of Ta-
ble 1 (all saved in data/f134_exact_verification.json). Module SRGDiameter2SNFCore.lean
proves 16 auxiliary scalar divisibility, rank-nullity, and determinant-product identities under
Lean 4.36.0 (-DwarningAsError=true, axioms strictly within [propext, Quot.sound]) without
formalizing matrix SNF algorithms directly; Kneser D(KG(n, 2)) unit-factor counts for n ≥ 6 are
certified through n = 10.
Table 1: Exact SNF benchmarks across A, L, Q, D stored in
data/f134_exact_verification.json.
Graph (N ) SNF(A) SNF(L) / SNF(Q) SNF(D)
CP (4) (8) (13, 3, 04) (13, 3, 12, 482, 0) / (13, 3, 12, 242, 48) (14, 4, 03)
CP (5) (10) (14, 4, 05) (14, 4, 16, 803, 0) / (14, 4, 16, 483, 96) (14, 2, 2, 04)
J(5, 2) (10) (14, 25, 6) (14, 4, 8, 403, 0) / (14, 42, 283, 84) (14, 6, 05)
J(6, 2) (15) (14, 26, 44, 8) (14, 22, 104, 604, 0) / (14, 22, 64, 604, 240) (14, 2, 4, 09)
KG(5, 2) (10) (16, 23, 6) (15, 2, 103, 0) / (15, 44, 24) (14, 32, 04)
KG(8, 2) (28) (120, 57, 15) (17, 2, 1412, 70, 2806, 0) / (17, 4, 1612, 802, 1605, 480) (17, 314, 96, 117)
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[2] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs.
Linear Algebra and its Applications, 423(1):155–171, 2007.
[3] Joshua E. Ducey, Ian Hill, and Peter Sin. The critical group of the Kneser graph on 2-subsets
of an n-element set. Linear Algebra and its Applications, 546:154–168, 2018.
[4] Jerrold W. Grossman, Devadatta M. Kulkarni, and Irwin E. Schochetman. On the minors of an
incidence matrix and its Smith normal form. Linear Algebra and its Applications, 218:213–224,
1995.
[5] Yaoping Hou and Ching Woo. Distance unimodular equivalence of graphs. Linear and Multi-
linear Algebra, 56(6):611–626, 2008.
[6] Brian Jacobson, Andrew Niedermaier, and Victor Reiner. Critical groups for complete multipar-
tite graphs and Cartesian products of complete graphs. Journal of Graph Theory, 44(3):231–250,
2003.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
6
