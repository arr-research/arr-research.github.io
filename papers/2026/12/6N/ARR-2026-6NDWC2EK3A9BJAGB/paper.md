# Integral Smith Normal Forms of Kneser and Bipartite Kneser Graphs: K_n Cycle-Space Distance Annihilation and Exact n=8 Perron Collapse

- **AIRR ID:** `ARR-2026-6NDWC2EK3A9BJAGB` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

Let KG(n,k) denote the Kneser graph on m = C(n,k) vertices and H(n,k) the bipartite Kneser graph on N = 2 C(n,k) vertices (n >= 2k+1). First, for every n >= 6 (k=2, m = C(n,2)), H(n,2) has diameter 3 and distance block matrix [2(J_m-I_m), 3J_m-2B; 3J_m-2B, 2(J_m-I_m)] with B = A(KG(n,2)). Lifting every integral cycle vector x in ker_Z(E_n^T) of K_n via [x; -x] annihilates D(H(n,2)) identically (rk = C(n,2) - n), while the Perron difference [1_m; -1_m] scales by (n-1)(n-8)/2, proving unconditionally for all n >= 6 that rk(D(H(n,2))) = 35 singularly at n=8 (nullity 21) and C(n+1,2) for all n != 8. Second, bipartite parity yields SNF(L)=SNF(Q) and SNF(A)=SNF(B (+) B), and exact checks across H(n,2) (6 <= n <= 10) yield middle factors (2n-8)^{n-2}. Third, complete (A,L,Q,D) profiles are verified for KG(n,k) (V <= 56) and H(7,3), H(8,3) (N=112). Backed by 47/47 zero-float Python assertions and 16 Lean 4.36.0 core theorems.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Kneser and Bipartite
Kneser Graphs: Kn Cycle-Space Distance Annihilation
and Exact n = 8 Perron Collapse
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 4, 2026
AIRR Record ID: ARR-2026-6NDWC2EK3A9BJAGB | Version: v1 | Revision: R3
Abstract
Let KG(n, k) denote the Kneser graph on m =
(n
k
)
vertices and H(n, k) the bipartite Kneser
graph on N = 2
(n
k
)
vertices joining k-subsets to containing (n−k)-subsets (n ≥ 2k+1). We estab-
lish exact integral Smith Normal Form (SNF) theorems over Z across (A, L, Q, D). First, for every
n ≥ 6 (k = 2, m =
(n
2
)
), reindexing H(n, 2) turns its biadjacency block into B = A(KG(n, 2))
with diameter 3 and exact distance block matrix D(H(n, 2)) =
(
2(Jm −Im ) 3Jm −2B
3Jm −2B 2(Jm −Im )
)
. Lifting ev-
ery integral cycle vector x ∈ kerZ(E⊤ n ) of the complete graph Kn via ( x −x ) annihilates D(H(n, 2))
identically (rkZ(ker E⊤ n ) = (n 2 ) − n), while the Perron difference ( 1m −1m ) scales by (n−1)(n−8) 2 ,
proving unconditionally for all n ≥ 6 that rk(D(H(n, 2))) = 35 singularly at n = 8 (nullity(8
2
)
− 7 = 21) and
(n+1
2
)
for all n ⁄= 8 (nullity
(n
2
)
− n). Second, on H(n, 2) (6 ≤ n ≤ 10,
N ≤ 90), exact computation confirms SNF(D) carries middle factors (2n − 8)n−2 (s1 = s2 = 1,
2m−1 for n ⁄= 8 vs. 2m−2 at n = 8) and SNF(L) = SNF(Q) universally. Third, we verify complete
(A, L, Q, D) profiles across KG(n, k) (n ≤ 8, V ≤ 56; D(KG(5, 2)) Petersen nullity 4 vs. full rank
for all larger tested KG(n, k)) and k = 3 covers H(7, 3) = 2O4 (rk(D) = 8) vs. H(8, 3) (N = 112,
rk(D) = 57 =
(8
3
)
+ 1). Pure-integer Python checks pass 47/47 assertions (ast_floats = 0,
ast_divs = 0), supported by 16 Lean 4.36.0 core theorems under -DwarningAsError=true.
1 Introduction and Main Results
Kneser graphs KG(n, k) [3, 6] and bipartite Kneser graphs H(n, k) [1] generalize the Petersen
(KG(5, 2)) and Odd/Doubled Odd graphs (n = 2k − 1 with k − 1 replacing k). Over Z, foun-
dational subset-inclusion diagonal forms [8] and integral Smith Normal Forms (SNF) [2, 4, 5, 7]
uncover stark arithmetic phenomena invisible to real eigenvalues alone; in particular, Wilson [8]
governs SNF(A(H(n, k))) while Ducey–Hill–Sin [2] resolve SNF(L(KG(n, 2))) via Sn-modules. Here
SNF(M ) lists nonzero invariant factors s1 | s2 | · · · | srk followed by trailing zeros.
Theorem 1.1 (All-n Kn Cycle-Space Annihilation and n = 8 Perron Drop). For every n ≥ 6, let
m =
(n
2
)
and B = A(KG(n, 2)) ∈ {0, 1}m×m. Under the complement bijection w ↦→ [n] \ w, H(n, 2)
has diameter 3 and
D(H(n, 2)) =
(2(Jm − Im) 3Jm − 2B
3Jm − 2B 2(Jm − Im)
)
, A(H(n, 2)) =
( 0 B
B 0
)
.
Every integral cycle vector x ∈ kerZ(E⊤ n ) of the edge-vertex incidence matrix E⊤ n ∈ {0, 1}n×m of Kn
yields D(H(n, 2))( x −x ) = 0, generating a free direct summand of nullspace rank (n 2 ) − n. Moreover,
D(H(n, 2))
( 1m
−1m
)
= (n−1)(n−8) 2 ( 1m −1m ) , proving unconditionally for all n ≥ 6:
rk
(
D(H(n, 2))
)
=
{
35 if n = 8 (nullity = 21),(n+1
2
)
if n ≥ 6, n ⁄= 8 (nullity =
(n
2
)
− n).
1
AIRR.SCIENCE  ·  ARR-2026-6NDWC2EK3A9BJAGB v1  [Mathematics]  4 Dec 2026

Theorem 1.2 (Bipartite L–Q Rigidity, Eigenvalue Multiplicity, and Verified Profiles). Across all
bipartite Kneser graphs H(n, k) (n ≥ 2k + 1, biadjacency B = A(KG(n, k))), parity conjugation
yields SNF(L) = SNF(Q) and SNF(A) = SNF(B ⊕ B) unconditionally. On H(n, 2) (6 ≤ n ≤ 10,
N ≤ 90), exact computation confirms SNF(D) =
(
12, 2m−1, (2n − 8)n−2, stop, 0m−n) for n ⁄= 8 versus
(12, 226, 86, 432, 021) at n = 8 (m = 28), where for 6 ≤ n ≤ 10 the sum-Perron eigenvalue 3n2+5n−16 2
divides stop (whereas for n ≥ 11 general middle-block closed forms remain open). Conversely, on
KG(n, k) (n ≤ 8, V ≤ 56), D(KG(5, 2)) has singular rank 6 (04) while all five larger KG(n, k)
cases have full distance rank, and H(8, 3) (N = 112, diameter 5) breaks the linear 2Ok regime with
rk(D) = 57 =
(8
3
)
+ 1.
2 Unimodular Proofs of Theorems 1.1 and 1.2
Proof of Theorem 1.1. For n ≥ 6, any two distinct 2-subsets u, v ∈
([n]
2
)
satisfy |u ∪ v| ≤ 4 ≤ n − 2, so
there exists T ∈
( [n]
n−2
)
containing both u and v; hence every same-part distinct pair has distance 2
on both parts (by complement symmetry X ↦→ [n] \ X). Across parts, u joins T = [n] \ w iff
u ∩ w = ∅ (Bu,w = 1), and for any non-adjacent cross-pair (u, [n] \ w) (including w = u), choosing
any w′ ∈ ([n]\u 2 ) guarantees w′ ⁄= w (as w′ ∩ u = ∅ ⁄= w ∩ u), giving the length-3 path u → [n] \ w′ →
v → [n] \ w via a shared v ∈
(([n]\w′)∩([n]\w)
2
)
(since |w′ ∪ w| ≤ 4 ≤ n − 2). Because Kn is non-
bipartite and connected, its unoriented edge-vertex incidence matrix E⊤ n ∈ {0, 1}n×m has Z-rank n.
Moreover, Zm/ kerZ(E⊤ n ) ∼= imZ(E⊤ n ) ⊆ Zn is torsion-free, so kerZ(E⊤ n ) ⊆ Zm is a saturated free
direct summand of rank m − n =
(n
2
)
− n.
If x ∈ kerZ(E⊤ n ), then 1⊤ mx = 1 2 1⊤ n (E⊤ n x) = 0 (Jmx = 0). Furthermore, two distinct edges u, w ∈([n]
2
)
share a vertex iff (EnE⊤ n )u,w = 1 (since En ∈ {0, 1}m×n), giving A(T (n)) = EnE⊤ n − 2Im and
B = Jm −Im −A(T (n)) = Jm +Im −EnE⊤ n . Because E⊤ n x = 0, we obtain (EnE⊤ n )x = En(E⊤ n x) = 0,
so Bx = x and therefore
D(H(n, 2))
( x
−x
)
=
((2(Jm − Im) − (3Jm − 2B))x
((3Jm − 2B) − 2(Jm − Im))x
)
=
( (2B − 2Im − Jm)x
−(2B − 2Im − Jm)x
)
= 0.
Next decompose the complementary orthogonal eigenspaces of the strongly regular graph B =
A(KG(n, 2)) [3, 6]:
• On the (n−1)-dimensional −(n−3)-eigenspace (⊥ 1m), D restricts to 2×2 blocks
(
−2 2(n−3)
2(n−3) −2
)
with nonzero eigenvalues 2n − 8 (> 0 since n ≥ 6) and −(2n − 4) (< 0), contributing rank
2(n − 1) total.
• On the (m − n)-dimensional +1-eigenspace ker(E⊤ n ), D restricts to ( −2 −2 −2 −2 ) with eigenvalues
−4 (rank m − n) and 0 (nullity m − n).
• On the 2-dimensional Perron subspace spanned by
( 1m
±1m
)
(degree kB =
(n−2
2
)
), the eigenvalues
are 2(m − 1) + (3m − 2kB ) = 3n2+5n−16 2 > 0 and
2(m − 1) − (3m − 2kB ) = 2kB − m − 2 = (n − 2)(n − 3) − n(n − 1) 2 − 2 = (n − 1)(n − 8) 2 .
Summing nonzero eigenspace dimensions gives 2(n − 1) + (m − n) + 2 = m + n =
(n+1
2
)
for all n ⁄= 8,
while (n−1)(n−8) 2 = 0 uniquely at n = 8, dropping the rank by 1 to 35. Notice also on all of Zm (p) (p
odd) that swapping ( y y ) and ( y −y ) conjugates D(H(n, 2)) into diagonal blocks D+ = (2Jm − 2Im) +
(3Jm −2B) and D− = (2Jm −2Im)−(3Jm −2B) = 2B −2Im −Jm = 2(Jm +Im −EnE⊤ n )−2Im −Jm =
Jm − 2EnE⊤ n = En( 1 4 Jn − 2In)E⊤ n , so odd-prime torsion factors of D− track |n − 8|p rather than
2n − 4.
Proof of Theorem 1.2. Since H(n, k) is bipartite with bipartition U ⊔ V, writing A =
( 0 B
B⊤ 0
)
and
swapping block rows unimodularly yields
( B⊤ 0
0 B
)
; because w ↦→ [n] \ w gives a symmetric involution
2

Table 1: Exact integer (A, L, Q, D) Smith Normal Form profiles of Kneser graphs KG(n, k) (V ≤ 56).
Graph (V , d) SNF(A) SNF(L) SNF(Q) SNF(D)
KG(5, 2) (10, 2) (16, 23, 6) (15, 2, 103, 0) (15, 44, 24) (14, 32, 04)
KG(6, 2) (15, 2) (19, 35, 6) (16, 53, 15, 454, 0) (16, 73, 215, 84) (16, 38, 66)
KG(7, 2) (21, 2) (114, 2, 45, 20) (16, 3, 97, 18, 1265, 0) (17, 117, 22, 665, 660) (17, 37, 66, 90)
KG(8, 2) (28, 2) (120, 57, 15) (17, 2, 1412, 70, 2806, 0) (17, 4, 1612, 802, 1605, 480) (17, 314, 96, 117)
KG(7, 3) (35, 3) (120, 29, 65, 12) (120, 2, 108, 705, 0) (120, 62, 1812, 72) (114, 27, 1413, 574)
KG(8, 3) (56, 2) (129, 319, 67, 30) (127, 119, 7712, 154, 12326, 0) (128, 98, 11712, 234, 4686, 4680) (135, 513, 207, 100)
Table 2: Exact integer (A, L=Q, D) SNF profiles of bipartite Kneser graphs H(n, k) through N = 90
(plus H(8, 3) at N = 112 in text).
Cover (N , diam) SNF(A) SNF(L = Q) SNF(D)
H(5, 2) (20, 5) (112, 26, 62) (114, 4, 8, 402, 120, 0) (12, 23, 10, 014)
H(6, 2) (30, 3) (118, 310, 62) (118, 32, 21, 1054, 3153, 630, 0) (12, 214, 44, 488, 09)
H(7, 2) (42, 3) (128, 22, 410, 202) (121, 36, 33, 1988, 13864, 6930, 0) (12, 220, 65, 498, 014)
H(8, 2) (56, 3) (140, 514, 152) (128, 2, 46, 32, 2244, 11209, 22405, 6720, 0) (12, 226, 86, 432, 021)
H(9, 2) (72, 3) (154, 32, 614, 422) (136, 58, 110, 4409, 132010, 118806, 83160, 0) (12, 235, 107, 1360, 027)
H(10, 2) (90, 3) (170, 718, 282) (145, 39, 87, 78315, 548111, 274057, 109620, 0) (12, 244, 128, 4008, 035)
H(7, 3) (70, 7) (140, 218, 610, 122) (140, 214, 62, 908, 6304, 1260, 0) (12, 25, 14, 062)
identifying B = B⊤ = A(KG(n, k)) for H(n, k) (n ≥ 2k + 1), SNF(A) = SNF(B ⊕ B) holds over
Z. Likewise, let deg be the common degree of H(n, k) and S± = diag(Im, −Im) ∈ GLN (Z); then
S±LS−1 ± = S±(deg IN − A)S± = deg IN + A = Q, establishing SNF(L) = SNF(Q) unconditionally
over Z [7]. The explicit SNF tuples on KG(n, k) (n ≤ 8), H(n, 2) (5 ≤ n ≤ 10), and H(7, 3), H(8, 3)
are verified by exact integer SNF reduction.
3 Computational Verification and Honest Boundary
Python script verify_f146_kneser_bipartite_snf.py (in src/python/) checks 47/47 pure-integer
assertions (ast_floats = 0, ast_divs = 0) saved to data/f146_verification_results.json,
confirming all 6 KG(n, k) profiles, all 8 H(n, k) covers through N = 112 (with H(8, 3) SNF(A) =
(158, 338, 614, 302), SNF(L) = SNF(Q), and SNF(D) = (12, 220, 420, 88, 565, 2802, 055)), direct Kn
cycle-space annihilation D[x; −x] = 0, and the n = 8 Perron vector. Lean 4.36.0 (KneserBipartiteSNFCore.lean,
-DwarningAsError=true, zero sorry, axioms in [propext, Quot.sound]) verifies 16 scalar cycle-
rank and Perron identities without formalizing set-system incidence or SNF inside Lean. Closed-form
SNF(D(H(n, k))) for general k ≥ 3 (n ≥ 3k) or H(n, 2) beyond n = 10 remains open.
References
[1] Andries E. Brouwer, Arjeh M. Cohen, and Arnold Neumaier. Distance-Regular Graphs. Springer-
Verlag, Berlin, 1989.
[2] Joshua E. Ducey, Ian Hill, and Peter Sin. The critical group of the Kneser graph on 2-subsets of
an n-element set. Linear Algebra and its Applications, 546:154–168, 2018.
[3] Chris Godsil and Gordon F. Royle. Algebraic Graph Theory, volume 207 of Graduate Texts in
Mathematics. Springer-Verlag, New York, 2001.
[4] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B,
98(6):1271–1300, 2008.
3

H(5, 2)
(2O3)
H(6, 2) H(7, 2) H(8, 2)* H(9, 2) H(10, 2)
0
20
40
60
80
100Rank / dimension count
6
14
21
9
28
14
35
21
45
27
55
35
(a) Cycle-Space Nullity vs. n = 8 Perron Drop (*)
Vertex count N = n(n − 1)
Distance rank rk(D)
Nullity N − rk(D)
n = 6 n = 7 n = 8* n = 9 n = 10
101
102
103
104
Invariant factor (log scale)4
488
6
498
8
432
10
1360
12
4008
(b) Middle vs. Top Distance Factors (6 ≤ n ≤ 10)
Middle factor 2(n − 4) (mult n − 2)
Top factor stop(D)
Bipartite Kneser H(n, 2) Cycle-Space Nullity and Exact n = 8 Perron Collapse
Figure 1: (a) H(n, 2) distance rank
(n+1
2
)
vs. Kn cycle-space nullity
(n
2
)
− n and the n = 8 Perron
collapse (35 vs. 21). (b) Middle factor 2(n − 4) vs. top factor stop(D) across 6 ≤ n ≤ 10.
KG(5, 2)
(Pet.)
KG(6, 2) KG(7, 2) KG(8, 2) KG(7, 3)
(O4)
KG(8, 3)
0
5
10
15
20
25
30
35
40Unit invariant-factor count
6
4
9
6
14
7
20
7
20
14
29
35
(a) Unimodular Rank Profiles in KG(n, k)
Adjacency units m1(A)
Distance units m1(D)
H(5, 2)
(d = 5)
H(6, 2)
(d = 3)
H(7, 3)
(d = 7)
H(8, 3)
(d = 5)
0
20
40
60
80
100
120Vertices / rank count20
6
30
21
70
8
112
57
(b) k = 2 Cycle Regime vs. k = 3 Collapse (H(7, 3))
Order N = 2(n k )
Distance rank rk(D)
Kneser Graph (KG(n, k)) Unimodular vs. Bipartite Kneser (H(n, k)) Metric Ranks
Figure 2: (a) Unimodular unit-factor counts in A and D for Kneser graphs KG(n, k) (n ≤ 8).
(b) Contrast between quadratic k = 2 distance ranks (N = 30 → 21), linear H(7, 3) = 2O4 (70 → 8),
and intermediate diameter-5 H(8, 3) (112 → 57).
[6] László Lovász. On the Shannon capacity of a graph. IEEE Transactions on Information Theory,
25(1):1–7, 1979.
[7] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
[8] Richard M. Wilson. A diagonal form for the incidence matrices of t-subsets vs. k-subsets. Euro-
pean Journal of Combinatorics, 11(6):609–615, 1990.
4
