# Integral Smith Normal Forms of Rook's Graphs, Arbitrary-Dimensional Box Distance Tensors, and Hamming Graphs

- **AIRR ID:** `ARR-2026-31AW0JXA6X97CV7E` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We determine exact integral Smith normal forms (SNF) over Z for the Cartesian box family Gamma(n) = K_{n_1} [] ... [] K_{n_d} (d >= 2, n_i >= 2) across the combinatorial Laplacian L, signless Laplacian Q, and shortest-path Hamming distance matrix D. First, for every asymmetric Rook's graph K_m [] K_n (2 <= m <= n), unimodular Kronecker-basis reduction and bipartite spanning-tree elimination prove SNF(L(K_m [] K_n)) = (1^{m+n-2}, (m+n)^{mn-2m-2n+5}, (g(m+n))^{m-2}, (n(m+n))^{n-m}, (l(m+n))^{m-2}, 0) with g = gcd(m,n) and l = lcm(m,n), whereas SNF(D(K_m [] K_n)) = (1^{m+n-2}, 2mn-m-n, 0^{(m-1)(n-1)}) and Q ~_Z L iff (m,n)=(2,2). Second, for arbitrary d-dimensional boxes of ambient order N = prod n_i, mixed-mode tensor annihilation collapses D to R-d unit pivots plus a (1+d)x(1+d) arrowhead matrix M_{d+1}(n), and a p-adic pigeonhole analysis of arrowhead minors yields SNF(D) = (1^{R-d+2}, G_1, ..., G_{d-2}, Phi/prod G_j, 0^{N-R-1}) with R = sum(n_i-1) and Phi = d prod n_i - sum prod_{i!=j} n_i. Specializing n_i = q recovers SNF(D(H(d,q))) = (1^{d(q-1)-(d-2)}, q^{d-2}, dq(q-1), 0^{q^d - d(q-1) - 1}). Backed by 135/135 zero-float Python assertions through N = 1,399,680 and 16 Lean 4.36.0 core theorems under -DwarningAsError=true.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Rook’s Graphs,
Arbitrary-Dimensional Box Distance Tensors, and
Hamming Graphs
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We determine the exact integral Smith normal forms (SNF) over Z for the Cartesian box
family Γ(n) = Kn1 □Kn2 □ · · · □Knd (d ≥ 2, ni ≥ 2) across the combinatorial Laplacian L,
signless Laplacian Q, and shortest-path Hamming distance matrix D. First, for every asym-
metric Rook’s graph Km□Kn (2 ≤ m ≤ n), unimodular Kronecker-basis reduction followed by
bipartite spanning-tree elimination in Km−1,n−1 proves SNF(L(Km□Kn)) = (1m+n−2, (m +
n)mn−2m−2n+5, (g(m + n))m−2, (n(m + n))n−m, (ℓ(m + n))m−2, 0) with g = gcd(m, n)
and ℓ = lcm(m, n), whereas SNF(D(Km□Kn)) = (1m+n−2, 2mn − m − n, 0(m−1)(n−1)) and
Q ∼=Z L if and only if (m, n) = (2, 2). Second, for arbitrary d-dimensional boxes of ambi-
ent order N = ∏d i=1 ni, the congruence Un1 ⊗ · · · ⊗ Und annihilates all N − R − 1 mixed
tensor modes (R = ∑d i=1(ni − 1)) and collapses D(□d i=1Kni ) to (R − d) unit pivots plus a
(1 + d) × (1 + d) arrowhead matrix Md+1(n); a p-adic pigeonhole analysis of (k × k) arrow-
head minors yields SNF(D(□d i=1Kni )) = (1R−d+2, G1, . . . , Gd−2, Φ/∏d−2 j=1 Gj , 0N −R−1),
where G1 | · · · | Gd−2 are the (d − 2) smallest p-adic sorted invariants of (n1, . . . , nd)
and Φ = d ∏ ni − ∑ j ∏ i̸=j ni. Third, specializing ni = q yields SNF(D(H(d, q))) =
(1d(q−1)−(d−2), qd−2, dq(q − 1), 0qd −d(q−1)−1) for all d ≥ 2, q ≥ 2, while the same mixed-
mode annihilation shows rank D(G1□G2) ≤ n1 + n2 − 1 for arbitrary connected graphs.
Pure-integer Python verification passes 135/135 assertions through 5D boxes of order N =
1,399,680 (ast_floats = 0, ast_divs = 0), supported by 16 Lean 4.36.0 core theorems un-
der -DwarningAsError=true.
1 Introduction and Preliminaries
Integral Smith normal forms (SNF) of graph Laplacians and distance matrices capture torsion
invariants of critical groups and integral cut/flow lattices beyond ordinary real eigenvalues [6, 1,
3, 4, 2]. For Cartesian products G1□G2 [5], the Laplacian spectrum is simply additive (λi(G1) +
µj (G2)), yet integral equivalence M ∼Z M ′ (two-sided GLN (Z) action, with diagonal invariant
factors ordered s1 | s2 | · · · | srank and trailing zeros) is far subtler because Kronecker eigenspaces
need not split integrally over Z. On the shortest-path metric side, Hou and Woo [4] raised the
problem of characterizing distance SNFs across structured graph products, where metric additivity
d((u1, u2), (v1, v2)) = dG1 (u1, v1)+dG2 (u2, v2) induces massive low-rank collapse relative to ambient
order N = ∏d i=1 ni.
1
AIRR.SCIENCE  ·  ARR-2026-31AW0JXA6X97CV7E v1  [Frontier Mathematic...]  4 Dec 2026

In this paper, we solve both problems cleanly for Cartesian boxes □d i=1Kni (d ≥ 2, ni ≥ 2) and
establish a universal Cartesian rank bound. Notice that M ∼=Z M ′ denotes symmetric congruence
M ′ = U M U ⊤ with U ∈ GLN (Z).
• Section 2 determines SNF(L(Km□Kn)), SNF(D(Km□Kn)), and the unique bipartite parity
point Q ∼=Z L for Rook’s graphs (Theorem 2.1).
• Section 3 introduces an exact Kronecker-difference basis Un1 ⊗· · ·⊗Und collapsing D(□d i=1Kni )
of arbitrary dimension d ≥ 2 to an explicit (1 + d) × (1 + d) arrowhead matrix Md+1 and
derives its global SNF via p-adic minor gcd sorting (Theorem 3.1).
• Section 4 derives the uniform Hamming graph law SNF(D(H(d, q))), characterizes
L(H(d, q)) ∼=Z Q(H(d, q)) (q = 2), and proves the universal rank bound rank D(G1□G2) ≤
n1 + n2 − 1 for arbitrary connected factors (Theorem 4.1).
• Section 5 reports our 135/135 zero-float Python suite and 16 Lean 4.36.0 theorems.
2 Asymmetric Rook’s Graphs: L, D, and Non-Bipartite Q
For 2 ≤ m ≤ n, Rook’s graph Km□Kn has N = mn vertices, regularity m + n − 2, Laplacian
L(Km□Kn) = L(Km) ⊗ In + Im ⊗ L(Kn), signless Laplacian Q = 2(m + n − 2)Imn − L, and distance
matrix D(Km□Kn) = D(Km) ⊗ Jn + Jm ⊗ D(Kn), where D(Kk) = Jk − Ik.
Theorem 2.1 (Rook’s Graph Global SNF and Bipartite Rigidity). Let 2 ≤ m ≤ n, set g =
gcd(m, n) and ℓ = mn/g = lcm(m, n). Then:
(i) Over Z, the combinatorial Laplacian satisfies
SNF(L(Km□Kn)) =
(
1m+n−2, (m + n)mn−2m−2n+5, (g(m + n))m−2,
(n(m + n))n−m, (ℓ(m + n))m−2, 0 ) ,
where the factors (m + n), g(m + n), n(m + n), ℓ(m + n) merge cleanly when g = 1 or m = n.
(ii) The distance matrix collapses to exact rank m + n − 1 and SNF
SNF(D(Km□Kn)) =
(
1m+n−2, 2mn − m − n, 0(m−1)(n−1)) .
(iii) Over Z, Q(Km□Kn) ∼=Z L(Km□Kn) if and only if (m, n) = (2, 2) (isomorphic to C4); for all
(m, n) ̸= (2, 2), det Q(Km□Kn) > 0.
Proof. (i) Define unimodular Pk =
( 1 0
1k−1 Ik−1
)
∈ GLk(Z) with P −1 k =
( 1 0
−1k−1 Ik−1
)
. Direct
multiplication gives
P −1 k L(Kk)Pk =
(0 −1⊤ k−1
0 kIk−1
)
.
Applying (P −1 m ⊗P −1 n ) on the left and (Pm⊗Pn) on the right to L(Km□Kn) and grouping coordinates
(i, j) as {(0, 0)}, boundary sets B1 = {(β, 0)}m−1 β=1 and B2 = {(0, α)}n−1 α=1, and interior C = {(β, α) :
1 ≤ β ≤ m − 1, 1 ≤ α ≤ n − 1} makes column (0, 0) identically zero (isolating 01) and leaves the
(mn) × (mn − 1) block matrix
~L =


−1⊤ m−1 −1⊤ n−1 0
diag(mIm−1, nIn−1) −B(Km−1,n−1)
0 0 (m + n)I(m−1)(n−1)

 ,
2

where B(Km−1,n−1) ∈ {0, 1}(m+n−2)×(m−1)(n−1) is the unoriented bipartite incidence matrix of
Km−1,n−1. Let T be a spanning tree of Km−1,n−1 (rooted at α = 1, |T | = m + n − 3 edges).
Every non-tree chord e′ = (β, α) /∈ T is a Z-linear combination (with alternating signs ±1 along its
unique T -path) of the columns of T inside −B(Km−1,n−1); subtracting that column combination
from column e′ zeroes out e′ in the top m + n − 1 rows while introducing multiples of (m + n) in the
T -rows of the bottom block, which row operations using row e′ (having (m + n) solely in column
e′) immediately clear. This splits off (m − 1)(n − 1) − (m + n − 3) = mn − 2m − 2n + 4 direct
summands of (m + n).
In the remaining (2m + 2n − 4) × (2m + 2n − 5) block over boundary plus T , summing the
(m − 1) β-rows minus the (n − 1) α-rows eliminates −BT entirely from row α = 1, leaving relation
ρ = [m1⊤ m−1, −n1⊤ n−1 | 0], while the remaining (m + n − 3) boundary rows form [D0 | E0], where
D0 ∈ Z(m+n−3)×(m+n−2) is obtained from diag(mIm−1, nIn−1) by deleting row α = 1 and E0 ∈
GLm+n−3(Z) is the unimodular reduced tree matrix (det ±1). Clearing D0 against E0 via column
operations and clearing (m + n)Im+n−3 via row operations extracts (m + n − 3) unit pivots 1 and
converts the bottom (m+n−3) tree rows into −(m+n)E−1 0 D0. Left-multiplying those bottom (m+
n−3) rows by −E0 ∈ GLm+n−3(Z) restores (m+n)D0. Row 0 ([−1⊤ m−1, −1⊤ n−1 | 0]) then eliminates
column α = 1 via 1 more unit pivot (total 1m+n−2), leaves (m+n)D0 = (m+n) diag(mIm−1, nIn−2)
untouched (since col α = 1 of D0 is zero), and shifts row ρ into (m + n)[1⊤ m−1, 0⊤ n−2] (subtracting
−col(α = 1) adds n to every m in β-columns). Factoring (m + n) out of all (m + n − 2) remaining
rows yields [1⊤ m−1, 0⊤ n−2] stacked over diag(mIm−1, nIn−2): replacing row β = 1 by the signed sum
∑m−1
β=1 Rβ − mRρ zeroes out row β = 1, leaving
(1 1⊤ m−2
0 mIm−2
)
⊕ nIn−2 ∼Z 1 ⊕ diag(mIm−2, nIn−2).
That isolated 1 supplies the (mn − 2m − 2n + 5)-th copy of m + n, while diag(mIm−2, nIn−2) pairs
(m − 2) copies of g = gcd(m, n) with (m − 2) copies of ℓ = lcm(m, n) alongside (n − m) leftover
copies of n (verified via Lean 4 rook_laplacian_count and rook_tau_n_exponent).
(ii) This follows immediately as the d = 2 specialization of Theorem 3.1 below (Φ(m, n) =
2mn − m − n by Lean 4 rook_arrowhead_det).
(iii) A connected graph satisfies L(G) ∼=Z Q(G) iff it is bipartite. Now Km□Kn contains triangles
K3 whenever max(m, n) ≥ 3, so it is bipartite iff m = n = 2 (C4), where 0 is a Laplacian eigenvalue;
when (m, n) ̸= (2, 2), every eigenvalue of Q(Km□Kn) is 2(m + n − 2) − λ with λ ∈ {0, m, n, m + n},
all strictly positive (specifically m + n − 4 > 0 for λ = m + n when m + n ≥ 5), so det Q > 0.
3 Arbitrary d-Dimensional Box Distance Tensor Collapse
Consider Γ(n) = □d i=1Kni (d ≥ 2, ni ≥ 2, N = ∏d i=1 ni, R = ∑d i=1(ni − 1)). Ordering vertices
lexicographically, its shortest-path Hamming distance matrix admits the rank-d additive Kronecker
form
D(Γ(n)) =
d∑
i=1
Jn1 ⊗ · · · ⊗ Jni−1 ⊗ (Jni − Ini ) ⊗ Jni+1 ⊗ · · · ⊗ Jnd .
Theorem 3.1 (d-Dimensional Box Arrowhead Collapse and Sorted GCD Law). For every d ≥ 2
and integers n1, . . . , nd ≥ 2, let N = ∏d i=1 ni, R = ∑d i=1(ni − 1), and
Φ(n) := d
d∏
i=1
ni −
d∑
j=1
∏
i̸=j
ni.
3

2×2 2×3 3×4 3×6 4×4 4×6 5×7
0
5
10
15
20
25
30
35
40Invariant-Factor Multiplicity
4
6
12
18
16
24
35
(a) Exact Multiplicities in SNF(L(Rook(m, n)))
1m + n − 2 (unit pivots)
(m + n)-bulk
{g, n, ℓ}(m + n) bridge
01 corank
2×2 2×3 3×4 3×6 4×4 4×6 5×7
101
102
103
104
Top Finite Invariant Factor (log scale)
null=1
null=2
null=6
null=10 null=9
null=15
null=24
(b) Distance Collapse rank(D) vs Full-Rank Q
stop(Q) (det Q > 0 for N > 4)
stop(D) = 2mn − m − n
Figure 1: (a) Exact invariant-factor multiplicity breakdown of SNF(L(Km□Kn)) matching Theo-
rem 2.1(i) (1m+n−2, (m + n)-bulk, {g, n, ℓ}(m + n)-bridge, 01). (b) Distance collapse (rank(D) =
m + n − 1, nullity (m − 1)(n − 1)) contrasted against full-rank signless Laplacian Q (det Q > 0 for
mn > 4).
For each prime p | ∏d i=1 ni, sort the p-adic valuations vp(nπ(1)) ≤ · · · ≤ vp(nπ(d)) and define
the sorted gcd invariants G1 | G2 | · · · | Gd−2 via vp(Gj ) := vp(nπ(j)) (1 ≤ j ≤ d − 2), noting∏d−2
j=1 Gj = ∆d(Md+1) = gcd|S|=d−2
∏
i∈S ni | Φ(n). Then:
(i) Under unimodular congruence Un1 ⊗ · · · ⊗ Und (Uk ∈ GLk(Z)), D(Γ(n)) is Z-congruent to the
direct sum 0N −R−1 ⊕ ~D, and SNF( ~D) = (1R−d) ⊕ SNF(Md+1(n)), where
Md+1(n) =


0 n1 − 1 n2 − 1 · · · nd − 1
1 −n1 0 · · · 0
1 0 −n2 · · · 0
... ... ... . . . ...
1 0 0 · · · −nd

 ∈ Z(d+1)×(d+1), | det Md+1(n)| = Φ(n).
(ii) Globally over Z, the complete distance Smith normal form is
SNF
(
D(□d i=1Kni ) ) = ( 1R−d+2, G1, G2, . . . , Gd−2, Φ(n)∏d−2
j=1 Gj
, 0N −R−1
)
,
where the block (G1, . . . , Gd−2) is empty when d = 2.
Proof. (i) Define the unimodular difference matrix Uk ∈ GLk(Z) (det Uk = 1) with row 0 equal
to e⊤ 0 = (1, 0, . . . , 0) and row t equal to e⊤ t − e⊤ 0 (1 ≤ t ≤ k − 1). Since Uk1k = e0, we have
UkJkU ⊤ k = (Uk1k)(Uk1k)⊤ = E0,0 and direct multiplication yields
Uk(Jk − Ik)U ⊤ k =
( 0 1⊤ k−1
1k−1 −Ik−1 − Jk−1
)
.
Applying (Un1 ⊗ · · · ⊗ Und ) by symmetric congruence to D(Γ(n)), every factor Unj Jnj U ⊤ nj = E0,0
vanishes whenever any nonzero coordinate t ≥ 1 appears in slot j. Consequently, every row or
4

column indexed by a multi-index α = (α1, . . . , αd) of Hamming weight |{i : αi ̸= 0}| ≥ 2 is
identically zero, isolating the exact 0N −R−1 direct summand.
On the surviving weight-0 (α = 0) and weight-1 (α = tei, 1 ≤ i ≤ d, 1 ≤ t ≤ ni − 1) submatrix
~D of order 1 + R, blocks i ̸= j do not interact except through row 0 and col 0, while diagonal
block i is −Ini−1 − Jni−1 bordered by 1ni−1 in col 0 and 1⊤ ni−1 in row 0. Within each block i
independently: (1) add columns 2 . . . ni − 1 into column 1, turning the border entry at (0, ci,1) into
ni − 1 and all entries of column ci,1 in rows 1 . . . ni − 1 into −ni; (2) subtract row 1 of block i
from each row 2 ≤ t ≤ ni − 1 of block i, which zeroes out col 0 and col ci,1 on rows 2 . . . ni − 1
and reduces subblock [2 . . . ni − 1] × [2 . . . ni − 1] to −Ini−2; and (3) clear row 0 (1⊤ ni−2) and row 1
(−1⊤ ni−2) in columns 2 . . . ni − 1 using those (ni − 2) unit pivots −1. Summing over 1 ≤ i ≤ d
splits off ∑d i=1(ni − 2) = R − d direct summands of 1 without perturbing any other coordinate,
leaving precisely the (1 + d) × (1 + d) arrowhead matrix Md+1(n). Cofactor expansion along rows
1 . . . d yields | det Md+1(n)| = ∑d j=1(nj − 1) ∏ i̸=j ni = Φ(n) (checked in Lean 4 for d = 3 by
box3_arrowhead_phi).
(ii) In Md+1(n), clearly ∆1 = 1. For 2 × 2 minors, rows {1, 2} and cols {0, 1} give determinant
det
(1 −n1
1 0
)
= n1, while rows {0, 1} and cols {0, 1} give determinant det
(0 n1 − 1
1 −n1
)
= −(n1−1);
since gcd(n1, n1 − 1) = 1, ∆2(Md+1) = 1 unconditionally, yielding two further unit pivots (total
1R−d+2).
Now let 3 ≤ k ≤ d and consider all k ×k minors of Md+1(n). First, for any subset S ⊂ {1, . . . , d}
with |S| = k−2 ≤ d−2, pick two distinct indices a, b /∈ S and consider the column set C0 = {0, b}∪S:
(1) with row set {a, b} ∪ S, the diagonal −ni (i ∈ S) and −nb in row b vs. 1 in col 0 of row a
produce determinant ±nb
∏
i∈S ni; (2) with row set {0, a} ∪ S, col b has (nb − 1) solely in row 0
while row a has (1, 0, . . . , 0) and rows i ∈ S have −ni on diagonal col i, producing determinant
±(nb − 1) ∏ i∈S ni. Since gcd(nb, nb − 1) = 1, their greatest common divisor divides ∏ i∈S ni,
forcing ∆k | gcd|S|=k−2
∏
i∈S ni. Conversely, consider any nonzero k × k submatrix Md+1[R, C]
with |R| = |C| = k: at most one column is col 0 and at most one row is row 0, leaving at least
k − 1 columns in {1, . . . , d}. Each column i ∈ C \ {0} is supported solely in row 0 (ni − 1) and
its diagonal row i (−ni). In the Leibniz expansion of det Md+1[R, C], any term choosing a nonzero
product must match every column i ∈ C \ {0} either to row i (contributing a factor −ni) or to
row 0; since row 0 can be matched at most once, every nonzero term in the determinant contains at
least |C \ {0}| − 1 ≥ k − 2 distinct factors ni (note that if ≥ 2 indices of C \ {0} fail to appear in R,
those columns vanish outside row 0 and make the submatrix rank-deficient, so det Md+1[R, C] = 0).
Thus every k × k minor is a Z-linear combination of (k − 2)-fold products ∏ i∈S ni (|S| = k − 2),
forcing gcd|S|=k−2
∏
i∈S ni | ∆k. By p-adic valuation sorting, ∆k = ∏k−2 j=1 Gj for 3 ≤ k ≤ d, so
dk = ∆k/∆k−1 = Gk−2 (3 ≤ k ≤ d) and dd+1 = | det Md+1(n)|/∆d = Φ(n)/ ∏d−2 j=1 Gj .
4 Uniform Hamming Specialization and General Cartesian Nullity
Theorem 4.1 (Hamming Distance SNF, Bipartiteness, and Universal Cartesian Rank).
(i) For every uniform Hamming graph H(d, q) = K□d q (d ≥ 2, q ≥ 2), all sorted gcd invariants
satisfy G1 = · · · = Gd−2 = q, Φ = dqd−1(q − 1), and
SNF(D(H(d, q))) =
(
1d(q−1)−(d−2), qd−2, dq(q − 1), 0qd−d(q−1)−1 ) .
5

2x3x4 2x4x6 3x3x6 2x4x4x4 3x9x9x9 2x6x10
x15
6x10x15
x21
6x12x18
x30x36
101
102
103
104
105
106
Matrix Dimension / Rank (log scale)
7 10 10 11
27 30
49
98
(a) Vertex Dimension N vs Arrowhead Rank 1 + ∑(ni − 1)
Ambient vertices N = ∏ni
Exact rank(D) = 1 + ∑(ni − 1)
2x3x4 2x4x6 3x3x6 2x4x4x4 3x9x9x9 2x6x10
x15
6x10x15
x21
6x12x18
x30x36
100
101
102
103
104
105
Invariant-Factor Magnitude (log scale)
(1)
(2)
(3)
(2,4)
(3,9)
(1,2)
(1,3)
(6,6,6)
(b) Sorted GCD Bridge Gj vs Top Factor stop(D)
Top factor Φ/∏Gj
Bridge product 
d − 2
∏
j = 1
Gj
Figure 2: (a) Ambient dimension N = ∏ ni versus collapsed distance rank rank(D) = 1 + ∑(ni − 1)
through the 5D box (6, 12, 18, 30, 36) (N = 1,399,680 → rank = 98). (b) Sorted p-adic bridge
invariant product ∏d−2 j=1 Gj and exact top invariant factor Φ/ ∏ Gj .
(ii) Over Z, Q(H(d, q)) ∼=Z L(H(d, q)) if and only if q = 2 (hypercube Qd, which is bipartite); for
every q ≥ 3 and d ≥ 2, H(d, q) contains triangles and det Q(H(d, q)) > 0.
(iii) For ANY two connected finite graphs G1, G2 on n1, n2 ≥ 2 vertices, the metric additivity
identity D(G1□G2) = D(G1) ⊗ Jn2 + Jn1 ⊗ D(G2) together with Un1 ⊗ Un2 annihilates all
(n1 − 1)(n2 − 1) mixed indices, forcing
rank D(G1□G2) ≤ n1 + n2 − 1, nullity D(G1□G2) ≥ (n1 − 1)(n2 − 1).
Proof. (i) Specialize Theorem 3.1(ii) to n1 = · · · = nd = q: vp(Gj ) = vp(q) gives Gj = q (1 ≤ j ≤
d − 2), ∏d−2 j=1 Gj = qd−2, and Φ/qd−2 = dqd−1(q − 1)/qd−2 = dq(q − 1) (Lean 4 hamming_phi_factor
and hamming_dist_rank_count). (ii) H(d, q) has Kq fibers, so it is bipartite iff q = 2 (Qd);
for q ≥ 3, every Laplacian eigenvalue ∑d i=1 λi satisfies λi ∈ {0, q}, hence 2d(q − 1) − ∑ λi ≥
2d(q −1)−dq = d(q −2) > 0, forcing det Q > 0. (iii) Applying Un1 ⊗Un2 satisfies (Uni Jni U ⊤ ni ) = E0,0
regardless of the topology of G1 and G2. Thus every mixed entry ((t1, t2), ·) or (·, (t1, t2)) with
t1, t2 ≥ 1 vanishes identically, leaving at most 1 + (n1 − 1) + (n2 − 1) = n1 + n2 − 1 nonzero rows
and columns (Lean 4 cartesian_2d_nullity_sum).
5 Computational Verification and Honest Boundary
Script verify_f139_hamming_rook_box_snf.py checks 135/135 pure-integer Eu-
clidean SNF and rank assertions (ast_floats = 0, ast_divs = 0) saved in
data/f139_verification_results.json (Table 1): all 2 ≤ m ≤ n ≤ 8 Rook graphs (mn ≤ 48)
over (L, D, Q); full-N distance matrices up to 2 × 2 × 2 × 4 alongside Md+1 reduction up to 5D
(6, 12, 18, 30, 36) (N = 1,399,680); Hamming graphs H(d, q) (2 ≤ q ≤ 5, N ≤ 125, checking (L, Q, D)
on every H(d, q) in Table/JSON); and 12 non-complete Cartesian products (Pn, Cn, K2,3, W5,
Petersen) recorded in cartesian_summary confirming nullity(D) ≥ (n1 − 1)(n2 − 1) with strict
equality on P4□C5 (20 → rank 8, nullity 12). Lean 4.36.0 (HammingRookBoxSNFCore.lean,
6

H(2,2) H(3,2) H(4,2) H(5,2) H(2,3) H(3,3) H(4,3) H(3,4) H(3,5)
0
2
4
6
8
10
12
14Exact Distance Rank d(q − 1) + 1
r=3
r=4
r=5
r=6
r=5
r=7
r=9
r=10
r=13
(a) Hamming D(H(d, q)) Core Splits (1, qd − 2, dq(q − 1), 0)
Units 1d(q − 2) + 2
Middle block qd − 2 (d ≥ 3)
Top factor dq(q − 1)
2 3 4 5
Hamming Dimension d
0
10
20
30
40
50
60Top Finite Factor stop(D(H(d, q)))
(b) Top Distance Factor stop(H(d, q)) = dq(q − 1)
q=2: dq(q-1)
q=3: dq(q-1)
q=4: dq(q-1)
q=5: dq(q-1)
Figure 3: (a) Core SNF(D(H(d, q))) composition confirming 1d(q−2)+2, qd−2 middle torsion, and
rank d(q −1)+1. (b) Exact linear scaling stop(D(H(d, q))) = dq(q −1) verified across q ∈ {2, 3, 4, 5}.
-DwarningAsError=true, axioms strictly in [propext, Quot.sound]) verifies 16 scalar iden-
tity, determinant-balance, and concrete high-dimensional arithmetic checks without embedding
matrix-SNF algorithms inside Lean.
Table 1: Selected exact SNF values verified in f139_verification_results.json.
Graph / Box (N ) SNF(L) or Rank SNF(Q) SNF(D)
K2□K3 (6) (13, 5, 15, 0) (14, 3, 72) (13, 7, 02)
K3□K6 (18) (17, 95, 27, 544, 0) (18, 55, 403, 440, 6160) (17, 27, 010)
K4□K6 (24) (18, 109, 202, 602, 1202, 0) (18, 2, 68, 122, 602, 3602, 5760) (18, 38, 015)
K5□K7 (35) (110, 1219, 842, 4203, 0) (110, 4, 818, 1042, 15603, 7800) (110, 58, 024)
2 × 4 × 6 (48) rank(D) = 10 – (18, 2, 50, 038)
3 × 9 × 9 × 9 (2187) rank(D) = 27 – (124, 3, 9, 270, 02160)
6 × 10 × 15 × 21 (18900) rank(D) = 49 – (147, 3, 22800, 018851)
6 × 12 × 18 × 30 × 36 (1399680) rank(D) = 98 – (194, 63, 30024, 01399582)
H(5, 2) (32) rank(D) = 6 bipartite (∼=Z L) (12, 23, 10, 026)
H(3, 5) (125) rank(D) = 13 det Q > 0 (111, 5, 60, 0112)
References
[1] Roland Bacher, Pierre de la Harpe, and Tatiana Nagnibeda. The lattice of integral flows and
the lattice of integral cuts on a finite graph. Bulletin de la Société Mathématique de France,
125(2):167–198, 1997.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, 2012.
[3] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs.
Linear Algebra and its Applications, 423(1):155–171, 2007.
[4] Yaoping Hou and Chingwah Woo. Distance matrices of some graphs and their Smith normal
forms. Linear and Multilinear Algebra, 56(6):611–621, 2008.
[5] Wilfried Imrich and Sandi Klavžar. Product Graphs: Structure and Recognition. Wiley, 2000.
7

[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
8
