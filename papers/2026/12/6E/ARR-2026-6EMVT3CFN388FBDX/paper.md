# Exponential Distance Rank Collapse and Exact All-n Integral Smith Normal Forms of Johnson Graphs J(n,k) and Halved Hypercubes 1/2 Q_d

- **AIRR ID:** `ARR-2026-6EMVT3CFN388FBDX` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

Let J(n,k) denote the Johnson graph on m = C(n,k) vertices (n > k >= 1) and 1/2 Q_d the halved hypercube on N = 2^{d-1} even-weight binary vertices joined at Hamming distance 2, across adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q), and shortest-path distance (D) matrices. We establish three unconditional all-parameter integral Smith Normal Form (SNF) theorems over Z. First, for all n > k >= 1, the subset-element incidence matrix M_{n,k} in {0,1}^{m x n} satisfies D(J(n,k)) = M_{n,k}(1/k J_n - I_n) M_{n,k}^T, collapsing distance rank unconditionally to rk(D(J(n,k))) = n with nullity C(n,k) - n. Second, for triangular graphs T(n) = J(n,2) (n >= 4), Gram evaluation on a Z-basis of im_Z(E_n^T) proves SNF(D(T(n))) = (1^{n-1}, 2(n-2), 0^{C(n,2)-n}) for every odd n >= 5 versus (1^{n-2}, 2, n-2, 0^{C(n,2)-n}) for every even n >= 4, paired with verified critical-group Laplacian laws through n=9. Third, for every halved hypercube 1/2 Q_d (d >= 3), an explicit integer coordinate expansion reduces D(1/2 Q_d) unimodularly over Z to a (d+1)x(d+1) minor of Schur determinant +-d, proving SNF(D(1/2 Q_d)) = (1^d, d, 0^{2^{d-1}-d-1}) for all d >= 4 (exponential nullity 2^{d-1}-d-1; (1^3, 3) at d=3). Finally, across the four cospectral SRG(28,12,6,4) graphs, Seidel switching eliminates T(8)'s 2-adic obstruction across all four (A,L,Q,D) operators while all three Chang graphs tie identically despite pairwise distinct K_4-vertex profiles. Backed by 90/90 zero-float Python assertions and 16 Lean 4.36.0 core theorems.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exponential Distance Rank Collapse and Exact All-n
Integral Smith Normal Forms of Johnson Graphs J(n, k)
and Halved Hypercubes 1 2 Qd
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 4, 2026
AIRR Record ID: ARR-2026-6EMVT3CFN388FBDX | Version: v1 | Revision: R3
Abstract
Let J(n, k) denote the Johnson graph on m =
(n
k
)
vertices (k-subsets adjacent at |S ∩ T | = k − 1,
n > k ≥ 1) and 1 2 Qd the halved hypercube on N = 2d−1 even-weight binary vertices joined at
Hamming distance 2, across adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q),
and shortest-path distance (D) matrices. We establish three unconditional all-parameter integral
Smith Normal Form (SNF) theorems over Z. First, for all n > k ≥ 1, the subset-element incidence
matrix Mn,k ∈ {0, 1}m×n satisfies D(J(n, k)) = Mn,k( 1 k Jn − In)M ⊤ n,k, collapsing distance rank
unconditionally to rk(D(J(n, k))) = n with nullity
(n
k
)
− n. Second, for triangular graphs T (n) =
J(n, 2) (n ≥ 4), Gram evaluation on a Z-basis of imZ(E⊤ n ) proves SNF(D(T (n))) = (1n−1, 2(n −
2), 0(n 2 )−n) for every odd n ≥ 5 versus (1n−2, 2, n−2, 0(n 2 )−n) for every even n ≥ 4, paired with verified
critical-group Laplacian laws through n = 9 (1n−1, 4 vs. 1n−2, 22). Third, for every halved hypercube
1
2 Qd (d ≥ 3), an explicit integer coordinate expansion reduces D( 1 2 Qd) unimodularly over Z to a (d+
1) × (d + 1) minor of Schur determinant ±d, proving SNF(D( 1 2 Qd)) = (1d, d, 02d−1 −d−1) for all d ≥ 4
(exponential nullity 2d−1 −d−1; (13, 3) at d = 3). Finally, across the four cospectral SRG(28, 12, 6, 4)
graphs, Seidel switching eliminates T (8)’s 2-adic obstruction across all four (A, L, Q, D) operators
(SNF(D) goes from (16, 2, 6, 020) to (17, 3, 020)) while all three Chang graphs tie identically despite
pairwise distinct K4-vertex profiles. Pure-integer Python checks pass 90/90 assertions (ast_floats
= 0, ast_divs = 0), supported by 16 Lean 4.36.0 core theorems under -DwarningAsError=true.
1 Introduction and Main Results
Distance-regular Johnson schemes J(n, k) and halved cubes 1 2 Qd [2] sit among the most classical families
in algebraic combinatorics, yet their integral Smith Normal Forms (SNF) [5–7] exhibit drastic rank
collapses invisible to eigenvalues alone. Here SNF(M ) denotes the nondecreasing nonzero invariant
factors s1 | · · · | srk followed by trailing zeros. At N = 28, Chang’s three exceptional mates [3, 4] share
all parameters SRG(28, 12, 6, 4) with T (8) = J(8, 2), providing an ideal testbed for Seidel-switching
2-ranks [1, 8] across (A, L, Q, D).
Theorem 1.1 (Unconditional Johnson Distance Collapse and Triangular Parity Law). For every n >
k ≥ 1 (m =
(n
k
)
), let Mn,k ∈ {0, 1}m×n denote the k-subset vs. singleton incidence matrix ((Mn,k)S,i =
1i∈S ). Then D(J(n, k)) = Mn,k
( 1
k Jn − In
)
M ⊤ n,k, and unconditionally over Z:
rk
(
D(J(n, k))
)
= n, nullity
(
D(J(n, k))
)
=
(n
k
)
− n.
Specialized to triangular graphs T (n) = J(n, 2), the distance matrix has exact integral Smith Normal
Form
SNF
(
D(T (n))
)
=
{(
1n−1, 2(n − 2), 0(n 2)−n) if n ≥ 5 is odd,(
1n−2, 2, n − 2, 0(n 2)−n) if n ≥ 4 is even.
1
AIRR.SCIENCE  ·  ARR-2026-6EMVT3CFN388FBDX v1  [Mathematics]  4 Dec 2026

Furthermore, for 5 ≤ n ≤ 9, exact computation gives SNF(L(T (n))) =
(
1n−1, 4, (2n−2) n2−5n+2 2 , (2n(n−
1))n−2, 0 ) for odd n versus ( 1n−2, 22, (2n − 2) n2−5n+2 2 , (2n(n − 1))n−2, 0 ) for even n (and (12, 2, 8, 24, 0)
at n = 4).
Theorem 1.2 (Exact Halved-Hypercube Distance SNF Collapse). For every integer d ≥ 3, let 1 2 Qd
denote the
(d
2
)
-regular halved cube on Vd = {x ∈ {0, 1}d : wt(x) ≡ 0 (mod 2)} (N = 2d−1). Then
D( 1 2 Qd) is unimodularly equivalent over Z to a (d + 1) × (d + 1) principal block plus zeros, giving
SNF(D( 1 2 Q3)) = (13, 3) (K4) and unconditionally for every d ≥ 4:
SNF
(
D
( 1
2 Qd
))
=
(
1d, d, 02d−1−d−1) , rk ( D( 1 2 Qd) ) = d + 1.
Proposition 1.3 (Order-28 Cospectral Chang Separation Across (A, L, Q, D)). On N = 28 vertices
(SRG(28, 12, 6, 4)), Seidel switching T (8) along a 4-matching (4K2), C8, or C3 ⊔C5 constructs the three
Chang graphs Chang1, Chang2, Chang3 [4, 8] (confirmed pairwise non-isomorphic via K4-per-vertex
histograms [(40, 28)], [(32, 4), (36, 24)], [(34, 24), (36, 4)], [(33, 10), (35, 18)]). All three Chang graphs tie
identically at SNF(A) = (18, 212, 87, 24), SNF(L) = (18, 1412, 56, 1126, 0), SNF(Q) = (18, 1012, 40, 1606, 960),
and SNF(D) = (17, 3, 020), strictly separated from T (8) (16 unit rank across A, L, Q, D and SNF(D) =
(16, 2, 6, 020)) by eliminating the 2-adic index-2 obstruction [1].
2 All-n and All-d Unimodular Proofs
Proof of Theorem 1.1. In J(n, k), each edge changes |S ∩ T | by at most 1, and for any S, T ∈
([n]
k
)
one
iteratively swaps a ∈ S \ T with b ∈ T \ S inside S ∪ T without auxiliary elements, giving shortest-
path distance d(S, T ) = k − |S ∩ T | = k − (Mn,kM ⊤ n,k)S,T for all n > k ≥ 1. Since Mn,k1n = k1m,
k1m1⊤ m = Mn,k( 1 k Jn)M ⊤ n,k, so D(J(n, k)) = Mn,k( 1 k Jn − In)M ⊤ n,k. For any i ̸= j in [n], n ≥ k + 1
provides a (k − 1)-subset R ⊆ [n] \ {i, j}, and M ⊤ n,k(eR∪{j} − eR∪{i}) = ej − ei, so imQ(M ⊤ n,k) spans 1⊥ n
together with ∑ S 1S = (n−1 k−1 ) 1n, yielding rkQ(Mn,k) = n. Since 1 k Jn − In has eigenvalues −1 on 1⊥ n
and n−k k > 0 on 1n, rk(D(J(n, k))) = n unconditionally.
Now let k = 2, so En := Mn,2 ∈ {0, 1}m×n is the unoriented edge-vertex incidence matrix of
connected non-bipartite Kn (n ≥ 4). Every column of E⊤ n lies in the even-sum lattice Λ = {y ∈
Zn : ∑ yi ≡ 0 (mod 2)} (of index 2 in Zn); taking v0 = e0 + e1 and vj = ej − e0 (1 ≤ j ≤ n − 1)
yields a determinant-±2 set whose elements satisfy v0 − v1 = 2e0, hence an exact Z-basis of Λ =
imZ(E⊤ n ) (matched by edge differences in Kn). Because Zm/ kerZ(E⊤ n ) ∼= Λ is free, splitting Zm =
kerZ(E⊤ n )⊕U reduces D(T (n)) over Z to 0m−n ⊕Gn, where Gn ∈ Zn×n is the Gram matrix of B(u, v) =
1
2 (∑ ui)(∑ vj ) − ∑ uivi on {v0, v1, . . . , vn−1}. Direct evaluation gives B(v0, v0) = 0, B(v0, vj ) = 1 − δj1
(1 ≤ j ≤ n − 1), and B(vi, vj ) = −(1 + δij ) (1 ≤ i, j ≤ n − 1). First, | det Gn| = 22| det( 1 2 Jn − In)| =
4 · n−2 2 = 2(n − 2). Second, deleting row/column v0 and row/column v1 leaves the (n − 2) × (n −
2) block −(In−2 + Jn−2) of determinant (−1)n−2(n − 1); deleting only v0 leaves −(In−1 + Jn−1) of
determinant (−1)n−1n; and replacing v1 by v0 gives det ( 0 1⊤ n−2 1n−2 −(In−2+Jn−2) ) = ±(n − 2) by Schur
complement on In−2 + Jn−2. By determinantal divisibility, dn−2 = s1 · · · sn−2 divides gcd(n − 1, n) = 1,
forcing s1 = · · · = sn−2 = 1, while dn−1 = s1 · · · sn−1 = sn−1 divides gcd(n, n − 2). For odd n ≥ 5,
gcd(n, n − 2) = 1 forces sn−1 = 1 and sn = 2(n − 2). For even n ≥ 4, sn−1 | 2, and Gn admits two
F2-independent null vectors modulo 2: first, x1 = (0, 1, . . . , 1)⊤ satisfies ∑n−1 j=1 vj ≡ 1n (mod 2) (as n is
even) and B(u, 1n) = ( n 2 − 1) ∑ ui ≡ 0 (mod 2) for every u ∈ Λ; second, x2 = (1, 1, 0, . . . , 0)⊤ satisfies
v0 + v1 = 2e1 ∈ 2Zn, and B(u, 2z) = (∑ ui)(∑ zj ) − 2 ∑ uizi ≡ 0 (mod 2) for every u ∈ Λ and z ∈ Zn
(so Gnx2 = −2e1 ≡ 0 (mod 2), and the mod-2 reduction ∑n−1 j=1 vj − 1n = −ne0 ∈ 2Zn preserves B(u, ·)
(mod 2) for n ≡ 2 (mod 4) as well). Thus dimF2 kerF2 (Gn) ≥ 2, forcing 2 | sn−1, hence sn−1 = 2 and
sn = n − 2.
Proof of Theorem 1.2. Since edges in 1 2 Qd flip two bits, geodesic distance on Vd satisfies d(x, y) = 1
2 wt(x ⊕ y) = 1 2 (wt(x) + wt(y)) − ⟨x, y⟩, which is aﬀine linear in (1, y1, . . . , yd). Let z0 = 0, zi = ei + ed
(1 ≤ i ≤ d − 1), and zd = e1 + e2 (d ≥ 3). For any x ∈ Vd, set cd = 1 2 wt(x) − xd ∈ Z (integer since
wt(x) is even), c1 = x1 − cd, c2 = x2 − cd, ci = xi (3 ≤ i ≤ d − 1), and c0 = 1 − xd − cd; directly
2

Table 1: Exact (A, L, Q, D) Smith Normal Form profiles of Johnson graphs J(n, k) (m ≤ 56) and
halved cubes 1 2 Qd (N ≤ 128).
Graph (N, deg, diam) SNF(A) SNF(L) SNF(Q) SNF(D)
T (4) (6, 4, 2) (12, 2, 03) (12, 2, 8, 24, 0) (12, 2, 82, 16) (12, 22, 02)
T (5) (10, 6, 2) (14, 25, 6) (14, 4, 8, 403, 0) (14, 42, 283, 84) (14, 6, 05)
T (6) (15, 8, 2) (14, 26, 44, 8) (14, 22, 104, 604, 0) (14, 22, 64, 604, 240) (14, 2, 4, 09)
T (7) (21, 10, 2) (16, 29, 65, 30) (16, 4, 128, 845, 0) (16, 4, 88, 1045, 520) (16, 10, 014)
T (8) (28, 12, 2) (16, 215, 86, 24) (16, 22, 1413, 1126, 0) (16, 22, 1013, 1606, 960) (16, 2, 6, 020)
T (9) (36, 14, 2) (18, 220, 107, 70) (18, 4, 1619, 1447, 0) (18, 4, 1219, 2287, 1596) (18, 14, 027)
J(6, 3) (20, 9, 3) (113, 32, 95) (16, 25, 102, 30, 60, 3604, 0) (16, 24, 4, 162, 482, 1444, 288) (14, 32, 014)
J(7, 3) (35, 12, 3) (119, 3, 12, 014) (119, 3, 12, 1808, 12605, 0) (119, 3, 12, 36, 1087, 18365, 3672) (16, 12, 028)
J(8, 3) (56, 15, 3) (127, 322, 216, 105) (115, 212, 188, 36, 25213, 5046, 0) (115, 212, 129, 966, 1927, 21126, 10560) (17, 15, 048)
1
2 Q3 (4, 3, 1) (13, 3) (1, 42, 0) (1, 22, 12) (13, 3) 1
2 Q4 (8, 6, 2) (13, 3, 04) (13, 3, 12, 482, 0) (13, 3, 12, 242, 48) (14, 4, 03) 1
2 Q5 (16, 10, 2) (16, 24, 45, 20) (15, 3, 124, 24, 964, 0) (16, 84, 16, 964, 960) (15, 5, 010) 1
2 Q6 (32, 15, 3) (121, 34, 157) (116, 2, 324, 2884, 14406, 0) (116, 2, 284, 1684, 8402, 16804, 3360) (16, 6, 025) 1
2 Q7 (64, 21, 3) (121, 336, 96, 63) (121, 37, 6, 248, 485, 240, 48014, 9606, 0) (121, 37, 6, 188, 366, 39614, 19806, 27720) (17, 7, 056) 1
2 Q8 (128, 28, 4) (Verified D-law; T (10) m = 45 also gives SNF(D) = (18, 2, 8, 035)) (18, 8, 0119)
T(5) T(6) T(7) T(8) T(9) T(10) J(6,3) J(7,3) J(8,3)
0
10
20
30
40
50
60Dimension / rank
10
5
15
6
21
7
28
8
36
9
45
10
20
6
35
7
56
8
(a) Johnson Distance Collapse (rk(D) = n)
Vertex order m = (n k )
Distance rank rk(D) = n
1
2Q3 1 2Q4 1 2Q5 1 2Q6 1 2Q7 1 2Q8
101
102
Order / rank (log scale)4 4
8
5
16
6
32
7
64
8
128
9
(b) Halved Hypercube Collapse (1 2Qd, d ≤ 8)
Order N = 2d − 1
Distance rank rk(D) = d + 1
Exponential Distance Rank Collapse in Johnson Graphs J(n, k) and Halved Cubes 1 2Qd
Figure 1: (a) Polynomial distance rank collapse rk(D(J(n, k))) = n across T (5)–T (10) and J(6, 3)–
J(8, 3). (b) Halved-cube distance collapse rk(D( 1 2 Qd)) = d + 1 out to N = 128 ( 1 2 Q8).
∑d
j=0 cj = 1 and ∑d j=0 cj zj = x, hence D(x, y) = ∑d j=0 cj D(zj , y) identically for every y ∈ Vd. Thus
unimodular row and column subtractions eliminate all 2d−1 − d − 1 non-basis rows/columns over Z,
giving D( 1 2 Qd) ∼Z D(d+1) sub ⊕ 02d−1−d−1.
At d = 3, D(4) sub = J4 − I4 has SNF = (13, 3). For all d ≥ 4, D(d+1) sub is symmetric with entries
1a̸=b except (D(d+1) sub )d,i = (D(d+1) sub )i,d = 2 for 3 ≤ i ≤ d − 1. Subtracting row 0 and column 0
from {1, . . . , d} sets row 0 and column 0 to [0, 1, . . . , 1] with pivots (0, 1) = (1, 0) = 1; subtracting
column 1 from columns {2, . . . , d} clears row 0 to e⊤ 1 , and subtracting row 1 from rows {2, . . . , d} clears
column 0 to e1 while preserving (1, 0) = (0, 1) = 1. Using those (0, 1) and (1, 0) pivots to eliminate
column 1 and row 1 isolates 12 ⊕ Kd−1, where Kd−1 on indices {2, . . . , d} has (d − 2) × (d − 2) block
−(Id−2 + Jd−2) and last row/column [−1, 0, . . . , 0, −2]. The (d − 2) × (d − 2) minor on {2, . . . , d − 1} has
determinant ±(d − 1), while the minor on rows {2, . . . , d − 1} and columns {3, . . . , d} expands along
column d (−e2) to determinant ±(d − 2). Since gcd(d − 1, d − 2) = 1, Kd−1 has d − 2 unit invariant
factors (s1 = · · · = sd = 1 overall). Finally, Schur complement on −(Id−2 + Jd−2) (whose inverse is
−(Id−2 − 1 d−1 Jd−2) with top-left entry − d−2 d−1 ) yields
| det Kd−1| = (d − 1)
⏐⏐⏐⏐−2 + d − 2 d − 1 ⏐⏐⏐⏐ = |−2(d − 1) + d − 2| = d,
proving SNF(D( 1 2 Qd)) = (1d, d, 02d−1−d−1) unconditionally for all d ≥ 4.
3

n = 4 n = 5 n = 6 n = 7 n = 8 n = 9 n = 10
0
2
4
6
8
10
12
14
16
18Invariant factor / unit count
2 2
4
6
4 4
6
10
6 6
8
14
8 8
(a) Triangular T(n) Parity Alternation in SNF(D)
Distance units m1(D)
Top factor stop(D) (odd: 2(n − 2), even: n − 2)
T(8) Chang1 Chang2 Chang3
0
2
4
6
8
10
12
Count / factor value (N = 28)
6 6 6
8
7
3
8
7
3
8
7
3
(b) T(8) vs. 3 Chang Graphs Across (A, L, Q, D)
Unit counts m1(A) = m1(L) = m1(Q)
Distance units m1(D)
Top distance factor stop(D)
Triangular T(n) Parity Law and Cospectral Order-28 Seidel-Switching 2-Torsion Split
Figure 2: (a) Triangular T (n) (4 ≤ n ≤ 10) parity alternation in SNF(D): 2(n − 2) for odd n vs. n − 2
for even n. (b) Uniform separation across (A, L, Q, D) between T (8) and the three non-isomorphic
Chang graphs at N = 28.
3 Computational Verification and Honest Boundary
The pure-integer Python suite src/python/verify_f148_johnson_halved_cube_chang_snf.py checks
90/90 assertions (ast_floats = 0, ast_divs = 0) saved to data/f148_verification_results.json,
confirming all J(n, 2) (4 ≤ n ≤ 10), J(k = 3) (6 ≤ n ≤ 8), and 1 2 Qd (3 ≤ d ≤ 8, N ≤ 128) profiles, the
explicit integer row-expansion identity across every vertex at d ∈ {4, 5, 6}, and SRG(28, 12, 6, 4) param-
eters, K4-histogram non-isomorphism, and uniform (A, L, Q, D) switching separation for T (8) vs. the
three Chang graphs. Lean 4.36.0 (JohnsonHalvedCubeSNFCore.lean, -DwarningAsError=true, zero
sorry, axioms in [propext, Quot.sound]) checks 16 scalar rank, determinant, and exponent lemmas
without formalizing matrices or Euclidean SNF inside Lean. All-n closed forms for SNF(D(J(n, k)))
at general k ≥ 3 and SNF(L( 1 2 Qd)) remain open.
References
[1] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly regular graphs.
Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[2] Andries E. Brouwer, Arjeh M. Cohen, and Arnold Neumaier. Distance-Regular Graphs. Springer-Verlag,
Berlin, 1989.
[3] Li-Chien Chang. The uniqueness and non-uniqueness of the triangular association schemes. Science Record,
3:604–613, 1959.
[4] Li-Chien Chang. Association schemes of partially balanced designs with parameters v = 28, n1 = 12, n2 = 15
and p2 11 = 4. Science Record, 4:12–18, 1960.
[5] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and Multilinear
Algebra, 56(6):611–626, 2008.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B, 98(6):
1271–1300, 2008.
[7] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
[8] Johan J. Seidel. A survey of two-graphs. In Colloquio Internazionale sulle Teorie Combinatorie (Roma,
1973), volume 17 of Atti dei Convegni Lincei, pages 481–511. Accademia Nazionale dei Lincei, Rome, 1976.
4
