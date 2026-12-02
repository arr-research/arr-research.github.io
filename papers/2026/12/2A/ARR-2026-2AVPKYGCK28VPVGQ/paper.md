# Exact Graham-Pollak Distance Inertia Breakdown on k-Trees: The Turan Determinant Law for 2-Paths, Four-Band Toeplitz Spectral Density, and Adjacency-Distance Threshold Bifurcation

- **AIRR ID:** `ARR-2026-2AVPKYGCK28VPVGQ` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Every ordinary tree (1-tree) T on n >= 2 vertices satisfies the classical Graham-Pollak theorem: det(D(T)) = (-1)^{n-1}(n-1)2^{n-2} with exact distance inertia (1, 0, n-1). Motivated by the recent characterization of k-trees with lambda_2(A) <= 1 by Geng, Guo, and Park (arXiv:2611.25559, 2026), we determine precisely how and where Graham-Pollak distance inertia survives or breaks down across canonical k-tree families (k >= 2). First, for 2-paths P_n^2 (n >= 2), we prove the exact rank-2 identity D(P_n^2) = (1/2)D(P_n) + (1/4)J_n - (1/4)ss^T, yielding the Turan determinant law det(D(P_n^2)) = (-1)^{n-1} floor(n^2/4), universal inertia (1, 0, n-1), and a sharp two-sided cap converging monotonically up to -1/4. Second, for every k-path P_n^k, an explicit double-difference congruence B_k D(P_n^k) B_k^T reduces D(P_n^k) to an exact four-band Toeplitz matrix with smooth symbol p_k(theta) = -8 sin(k*theta/2) sin(theta/2) cos((k-1)*theta/2), proving a sharp k = 2 -> 3 transition with exact Szego positive-inertia density floor((k-1)/2)ceil((k-1)/2)/(k(k-1)) -> 1/4 for all k >= 3, and det(Q(P_{k+3}^k)) = 8 - k yielding exact singularity at P_{11}^8 and exact breakdown onset n_crit(k) = k + 3 for all k >= 9. Third, we prove the exact k-star inertia threshold (k-2)m < 2(k-1) and a three-regime adjacency-distance bifurcation on symmetric multi-starred k-trees T_k(a^{k+1}): exact duality for k in {2,3}, coincident criticality with enhanced kernel n_0(D) = 5 at (4,2), and premature symmetric-block breakdown at a = 1 for all k >= 5. Core algebraic identities and finite inverses are proved in constructive Lean 4.36.0 and certified by zero-float exact-rational Sylvester elimination.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Graham–Pollak Distance Inertia Breakdown on
k-Trees: The Turán Determinant Law for 2-Paths,
Four-Band Toeplitz Spectral Density, and
Adjacency–Distance Threshold Bifurcation
Lluis Eriksson∗
December 2, 2026
Abstract
Every ordinary tree (1-tree) T on n ≥ 2 vertices satisﬁes the classical Graham–Pollak
theorem [5]: det(D(T )) = (−1)n−1(n − 1)2n−2, with exact distance inertia (n+, n0, n−) =
(1, 0, n − 1). Motivated by the recent complete characterization of k-trees with second-largest
adjacency eigenvalue λ2(A) ≤ 1 by Geng, Guo, and Park (arXiv:2611.25559, 2026), we
determine precisely how and where the Graham–Pollak distance inertia law survives or breaks
down across the canonical families of k-trees (k ≥ 2). First, for 2-paths P 2 n (n ≥ 2), we prove
an exact rank-2 matrix identity D(P 2 n ) = 1 2 D(Pn) + 1 4 Jn − 1 4 ssT (sj = (−1)j−1), from which
the Graham–Lovász inverse formula [4] yields the Turán determinant law (Theorem 2.1):
det
(
D(P 2 n ) ) = (−1)n−1
⌊ n2
4
⌋
,
universal Graham–Pollak inertia (1, 0, n − 1) for all n ≥ 2, and the explicit two-sided analytic
sandwich − 1 4 sec2( 2π n ) ≤ λ2(D(P 2 n )) ≤ − 1 4 sec2( π 2n ) < − 1 4 for all n ≥ 5 (so λ2(D(P 2 n )) ↑
−1/4). Second, for every k-path P k n (k ≥ 1), we construct an explicit (n − k − 1) × n double-
diﬀerence congruence Tn−k−1(pk) := BkD(P k n )BT k that eliminates the singular Toeplitz poles
and reduces D(P k n ) to an exact four-band Toeplitz matrix with smooth bounded symbol
pk(θ) = −2 + 2 cos θ − 2 cos((k − 1)θ) + 2 cos(kθ) = −8 sin( kθ 2 ) sin( θ 2 ) cos( k−1 2 θ) (Theorem 3.1).
Applying Sylvester interlacing and Grenander–Szegő’s ﬁrst limit theorem [6] proves a sharp
phase transition at k = 2 → 3: for every k ≥ 3, Graham–Pollak inertia breaks down with
linear positive-inertia growth obeying the exact asymptotic density
lim
n→∞
n+
(
D(P k n ) )
n = ⌊(k − 1)/2⌋⌈(k − 1)/2⌉ k(k − 1) −→ 1 4 .
Furthermore, for P k k+3 (k ≥ 3), the 3 × 3 symmetric quotient has exact determinant
det(Q(P k k+3)) = 8 − k, proving exact singularity at P 8 11 and exact sharp breakdown onset
ncrit(k) = k + 3 for all k ≥ 9 (Theorem 3.2). Third, connecting directly to Geng–Guo–
Park [3], we prove the exact k-star inertia criterion (k − 2)m < 2(k − 1) for Sk+m,k = Kk ∨ Km
and establish a three-regime adjacency–distance threshold bifurcation on symmetric multi-
starred k-trees Tk(ak+1) (Theorem 4.1): exact duality λ2(A) ≤ 1 ⇐⇒ λ2(D) ≤ 0 holds
for k ∈ {2, 3} (both critical at a = 2 with multiplicity k), coincident criticality with
enhanced kernel n0(D) = 5 occurs at (k, a) = (4, 2), and symmetric-block breakdown
det(QD ) = (k2 − 2k − 4)a − 2k > 0 already triggers n+(D) = 2 at a = 1 (strictly below
λ2(A) ≤ 1) for all k ≥ 5. All algebraic cores—including the universal 2-path decomposition,
Turán determinant identities, four-band congruence vanishing for all k, z, Szegő density
identities, det(Q) = 8 − k, and kernel-decided exact 2-path inverses—are formally proved in
strictly constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx), and every ﬁnite matrix
family is independently certiﬁed by an AST-audited zero-ﬂoat exact-rational Sylvester inertia
suite.
∗Independent Researcher, Östersund, Sweden. Correspondence: editor@airr.science. AIRR Record:
ARR-2026-2AVPKYGCK28VPVGQ (v1, 2026-12-02).
1
AIRR.SCIENCE  ·  ARR-2026-2AVPKYGCK28VPVGQ v1  [Mathematics]  2 Dec 2026

1 Introduction and Preliminaries
For a ﬁnite simple connected graph G = (V, E) on n ≥ 2 vertices, let A(G) and D(G) denote
its adjacency matrix and shortest-path distance matrix, respectively, with eigenvalues ordered
λ1 ≥ λ2 ≥ · · · ≥ λn and inertia triple (n+, n0, n−) counting strictly positive, zero, and strictly
negative eigenvalues [1, 2]. In their seminal 1971 paper, Graham and Pollak [5] discovered that
the distance determinant of any tree T on n vertices is completely independent of the tree’s
topology:
det(D(T )) = (−1)n−1(n − 1)2n−2, (n+, n0, n−)(D(T )) = (1, 0, n − 1). (1)
Graham and Lovász [4] later established the explicit inverse D(T )−1 in terms of the graph Lapla-
cian L(T ).
Recall that a k-tree (k ≥ 1) is deﬁned recursively by starting from the complete graph Kk+1
and iteratively adjoining a new simplicial vertex adjacent to an existing k-clique; 1-trees are pre-
cisely ordinary trees. Recently, Geng, Guo, and Park [3] completely characterized all k-trees whose
second-largest adjacency eigenvalue satisﬁes λ2(A(G)) ≤ 1, including exact equality multiplicities
and minimal forbidden induced subgraphs. Their work naturally raises the companion distance-
spectral question: when does the Graham–Pollak distance inertia law (n+, n0, n−) = (1, 0, n − 1)
persist on k-trees for k ≥ 2, how fast does n+(D) grow once it breaks, and how does the distance
threshold λ2(D) ≤ 0 compare to the Geng–Guo–Park adjacency threshold λ2(A) ≤ 1?
Deﬁnition 1.1 (Canonical k-Tree Families and Double-Diﬀerence Operator). Fix integers k ≥ 1
and n ≥ k + 1.
(i) The k-path P k n is the k-th power of the path Pn on vertex set {1, . . . , n}, where i ∼ j iﬀ
1 ≤ |i − j| ≤ k. Its distance matrix is exact Toeplitz:
D(P k n )ij = gk(|i − j|), gk(d) :=
⌈ d
k
⌉
(d ≥ 0). (2)
(ii) For n > k + 1, let Bk ∈ Z(n−k−1)×n be the double-diﬀerence matrix with rows
(Bkx)r := xr − xr+1 − xr+k + xr+k+1 (1 ≤ r ≤ n − k − 1). (3)
(iii) The k-star Sk+m,k := Kk ∨ Km (m ≥ 1) joins a central k-clique to m independent simplicial
vertices.
(iv) For k ≥ 2 and a ≥ 1, the symmetric multi-starred k-tree Tk(ak+1) on (k + 1)(a + 1) vertices
consists of a core clique Kk+1 = {v1, . . . , vk+1} together with a simplicial leaves attached
to each of the k + 1 facets Kk+1 \ {vi}. Every Tk(ak+1) is a k-tree of diameter 2.
We denote the all-ones vector by 1n ∈ Rn, Jn := 1n1T n , the alternating sign vector by s :=
(1, −1, 1, −1, . . . , (−1)n−1)T ∈ {±1}n, and the path Laplacian by L(Pn) ∈ Zn×n.
2 The Turán Determinant Law and Sharp Spectral Cap for 2-
Paths P 2 n
While general 2-trees can break Graham–Pollak inertia (as Section 4 demonstrates for T2(33)),
the linear 2-path P 2 n satisﬁes a remarkably rigid rank-2 algebraic identity that preserves Graham–
Pollak inertia for all n ≥ 2 (including the degenerate base P 2 2 = K2) and replaces the exponential
factor (n − 1)2n−2 of (1) by the quadratic Turán number ⌊n2/4⌋.
Theorem 2.1 (Turán Determinant Law, Inertia, and Sharp Spectral Cap for P 2 n ). For every
integer n ≥ 2, the distance matrix D(P 2 n ) satisﬁes:
2

(a) Exact rank-2 decomposition:
D(P 2 n ) = 1 2 D(Pn) + 1 4 Jn − 1 4 ssT . (4)
(b) Exact Turán determinant law:
det
(
D(P 2 n ) ) = (−1)n−1 ⌊ n 2 ⌋ ⌈ n 2 ⌉ = (−1)n−1 ⌊ n2 4 ⌋ . (5)
(c) Universal Graham–Pollak inertia and sharp two-sided spectral cap: D(P 2 n ) has
exact inertia (1, 0, n − 1) for every n ≥ 2, with λ2(D(P 2 n )) ≤ − 1 4 cos2(π/(2n)) < − 1 4 for all
n ≥ 2. Moreover, for every n ≥ 5,
− 1 4 cos2(2π/n) ≤ λ2 ( D(P 2 n ) ) ≤ − 1 4 cos2(π/(2n)) < − 1 4 , (6)
and consequently limn→∞ λ2(D(P 2 n )) = − 1 4 .
Proof. (a) For any i, j ∈ {1, . . . , n}, let d = |i − j|. If d is even, then ⌈d/2⌉ = d/2 and sisj =
(−1)i−j = 1, so 1 2 d + 1 4 (1 − sisj ) = d/2. If d is odd, then ⌈d/2⌉ = (d + 1)/2 and sisj = −1,
so 1 2 d + 1 4 (1 − sisj ) = (d + 1)/2. This identity holds identically for all i, j (formally veriﬁed in
Lean 4.36.0 via thm1_twopath_rank2_identity).
(b) Let A := 1 2 D(Pn). By (1), det(A) = 2−n(−1)n−1(n − 1)2n−2 = (−1)n−1(n−1) 4 . By Graham
and Lovász [4], the exact inverse of D(Pn) is
D(Pn)−1 = − 1 2 L(Pn) + 1 2(n − 1) (e1 + en)(e1 + en)T ,
so A−1 = −L(Pn) + 1 n−1 (e1 + en)(e1 + en)T . Writing D(P 2 n ) = A + U CU T with U = [1n, s] ∈
Rn×2 and C = 1 4 diag(1, −1), the matrix determinant lemma gives det(D(P 2 n )) = det(A) det(I2 +
CU T A−1U ). We evaluate the entries of U T A−1U directly using L(Pn)1n = 0 and sT L(Pn)s =∑n−1
j=1 (sj − sj+1)2 = 4(n − 1):
1T n A−11n = 4 n − 1 , 1T n A−1s = 2(1 + (−1)n−1) n − 1 , sT A−1s = −4(n − 1) + (1 + (−1)n−1)2 n − 1 .
Case 1 (n = 2m even): 1 + (−1)n−1 = 0, so
I2 + CU T A−1U =
(1 + 1 n−1 0
0 1 + (n − 1)
)
=
( n
n−1 0
0 n
)
,
with determinant n2 n−1 , yielding det(D(P 2 n )) = (−1)n−1(n−1) 4 · n2 n−1 = (−1)n−1m2.
Case 2 (n = 2m + 1 odd): 1 + (−1)n−1 = 2, so
I2 + CU T A−1U =
( n
n−1
1
n−1
− 1 n−1 n − 1 n−1
)
,
whose determinant equals n(n(n−1)−1)+1 (n−1)2 = (n−1)(n2−1) (n−1)2 = n2−1 n−1 (formally veriﬁed in Lean 4.36.0
via thm2_twopath_turan_determinant_law), yielding det(D(P 2 n )) = (−1)n−1(n−1) 4 · n2−1 n−1 =
(−1)n−1m(m + 1). Both cases unify to (5).
(c) For any nonzero x ∈ 1⊥ n , deﬁne its preﬁx sums yr := ∑r i=1 xi for 1 ≤ r ≤ n − 1, with
y0 = yn = 0. Summation by parts gives
xT D(Pn)x = 2 ∑
1≤i<j≤n
(j − i)xixj = 2
n−1∑
r=1

∑
i≤r
xi



∑
j>r
xj

 = −2
n−1∑
r=1
y2 r = −2∥y∥2.
3

Since xr = yr − yr−1 (1 ≤ r ≤ n), we have ∥x∥2 = yT LDiry, where LDir ∈ Z(n−1)×(n−1) is the
tridiagonal Dirichlet path Laplacian with 2 on the diagonal and −1 on the super/sub-diagonals.
Its eigenvalues are 4 sin2( jπ 2n ) (1 ≤ j ≤ n−1), so λmax(LDir) = 4 cos2( π 2n ). Hence for every nonzero
x ∈ 1⊥ n ,
xT D(P 2 n )x
∥x∥2 = 1 2 xT D(Pn)x ∥x∥2 − (sT x)2 4∥x∥2 ≤ −∥y∥2 yT LDiry ≤ − 1 4 cos2(π/(2n)) < − 1 4 .
By the Courant–Fischer min-max theorem (restricting to the (n − 1)-dimensional subspace 1⊥ n ),
λ2(D(P 2 n )) ≤ − 1 4 cos2(π/(2n)) < − 1 4 , while 1T n D(P 2 n )1n > 0 gives λ1(D(P 2 n )) > 0; thus the inertia
is (1, 0, n − 1) for all n ≥ 2.
For the lower bound in (6) (n ≥ 5), deﬁne two orthogonal eigenvectors y(2), y(4) ∈ Rn−1 of
LDir by y(m) r := (−1)r sin ( mπr n ) (1 ≤ r ≤ n − 1, y(m) 0 = y(m) n = 0, m ∈ {2, 4}), with corresponding
LDir-eigenvalues µm = 2 + 2 cos( mπ n ) = 4 cos2( mπ 2n ), and set x(m) r := y(m) r − y(m) r−1 (1 ≤ r ≤ n).
For each m ∈ {2, 4}: (i) 1T n x(m) = y(m) n − y(m) 0 = 0; (ii) sT x(m) = ∑n r=1(−1)r−1(y(m) r − y(m) r−1) =
−2 ∑n−1 r=1 sin ( mπr n ) = 0 identically by odd symmetry r ↔ n − r (as sin(mπ − α) = − sin α for
even m); and (iii) (x(2))T x(4) = (y(2))T LDiry(4) = 0. Since W := span(x(2), x(4)) ⊂ 1⊥ n ∩ s⊥
has dimension 2, there exists a nonzero vector x = c2x(2) + c4x(4) ∈ W orthogonal to the top
eigenvector u1 of D(P 2 n ). Letting y = c2y(2) +c4y(4), we have xT D(P 2 n )x = −∥y∥2 = −(c2 2∥y(2)∥2 +
c2 4∥y(4)∥2) and ∥x∥2 = µ2c2 2∥y(2)∥2+µ4c2 4∥y(4)∥2 ≥ µ4∥y∥2 = 4 cos2( 2π n )∥y∥2 (since 0 < π n < 2π n < π 2
for n ≥ 5). By the Courant–Fischer characterization λ2(D(P 2 n )) = maxv⊥u1, v̸=0 vT D(P 2 n )v ∥v∥2 , we
obtain
λ2
(
D(P 2 n ) ) ≥ xT D(P 2 n )x ∥x∥2 ≥ − 1 4 cos2(2π/n) ,
completing (6). Moreover, because P k n is an isometric induced subgraph of P k n+1 for every k ≥ 1,
D(P k n ) is a principal submatrix of D(P k n+1), so Cauchy interlacing implies that λ2(D(P 2 n )) is
monotone non-decreasing in n; hence λ2(D(P 2 n )) ↑ − 1 4 .
3 Four-Band Toeplitz Congruence, Szegő Positive-Inertia Den-
sity, and Exact Onsets on P k n
For k ≥ 3, the distance matrix D(P k n ) undergoes a dramatic spectral phase transition. Direct
Fourier analysis of gk(d) = ⌈d/k⌉ yields a singular symbol with poles at θ = 2πj/k. We completely
bypass these singularities by applying the ﬁnite-bandwidth double-diﬀerence congruence Bk of
(3).
Theorem 3.1 (Exact Four-Band Toeplitz Congruence and Szegő Positive-Inertia Density Law).
Fix k ≥ 1 and n > k + 1, and set m := n − k − 1. Let T (k) m := BkD(P k n )BT k ∈ Zm×m.
(a) Exact four-band Toeplitz reduction: T (k) m is a symmetric Toeplitz matrix whose (r, s)-
entry depends only on z = |r − s| and equals the z-th Fourier cosine coeﬃcient of the smooth
trigonometric polynomial
pk(θ) := −2 + 2 cos θ − 2 cos
(
(k − 1)θ
)
+ 2 cos(kθ) = −8 sin
( kθ
2
)
sin
( θ
2
)
cos
( k − 1
2 θ
)
. (7)
Explicitly, for k = 1, (T (1) m )rs equals −4 (z = 0), +2 (z = 1), and 0 (z ≥ 2); for k = 2, it
equals −2 (z = 0), 0 (z = 1), +1 (z = 2), and 0 (z ≥ 3); and for every k ≥ 3, it equals −2
(z = 0), +1 (z = 1), −1 (z = k − 1), +1 (z = k), and 0 for all other z ≥ 0.
(b) Uniform Sylvester interlacing: For every k ≥ 1 and n > k + 1,
⏐⏐n+ ( D(P k n ) ) − n+ ( T (k) n−k−1 )⏐⏐ ≤ k + 1. (8)
4

(c) Exact Szegő positive-inertia density law: For k ∈ {1, 2}, pk(θ) ≤ 0 identically (p1(θ) =
−8 sin2(θ/2), p2(θ) = −4 sin2 θ) and n+(D(P k n )) = 1 for all n ≥ 2. For every k ≥ 3,
n+(D(P k n )) grows linearly in n with exact asymptotic density
ρ+(k) := lim n→∞
n+
(
D(P k n ) )
n = ⌊(k − 1)/2⌋⌈(k − 1)/2⌉ k(k − 1) =



k − 1
4k k odd,
k − 2
4(k − 1) k even,
(9)
which satisﬁes 1 6 ≤ ρ+(k) < 1 4 for all k ≥ 3 and converges monotonically (in even/odd pairs)
to 1 4 as k → ∞.
Proof. (a) Index the four stencil pairs of (3) as (dα, cα)4 α=1 = ((0, 1), (1, −1), (k, −1), (k + 1, 1))
(valid without set-collapse even for k = 1). Then (BkD(P k n )BT k )r,s depends only on z = |r − s|
and equals
tk(z) =
4∑
α,β=1
cαcβ gk(|z + dα − dβ |)
= 4gk(z) − 2gk(|z + 1|) − 2gk(|z − 1|) + gk(|z + k − 1|) + gk(|z − k + 1|)
− 2gk(|z + k|) − 2gk(|z − k|) + gk(|z + k + 1|) + gk(|z − k − 1|).
For every d ≥ 0, gk(d + k) = gk(d) + 1 identically (including d = 0, since gk(k) = 1 = gk(0) + 1).
Hence for any z ≥ k + 1, every shifted argument above is nonnegative and the +1 shifts cancel
identically in pairs:
tk(z) =
(
gk(z + k − 1) + gk(z − k − 1) − 2gk(z − 1)
)
− 2
(
gk(z + k) + gk(z − k) − 2gk(z)
)
+
(
gk(z + k + 1) + gk(z − k + 1) − 2gk(z + 1)
)
= 0.
Direct evaluation on 0 ≤ z ≤ k (where gk(0) = 0, gk(d) = 1 for 1 ≤ d ≤ k, gk(d) = 2 for
k + 1 ≤ d ≤ 2k, and gk(2k + 1) = 3) gives the stated entries for all k ≥ 1 (with vanish-
ing for all k ≥ 1, z ≥ k + 1 and exact 0 ≤ z ≤ k entries for all k ≥ 2 formally proved in
Lean 4.36.0 via thm3_fourband_congruence_universal). Finally, the product-to-sum identity
2 cos θ − 2 cos((k − 1)θ) + 2 cos(kθ) − 2 = −8 sin( kθ 2 ) sin( θ 2 ) cos( k−1 2 θ) follows immediately from
cos(kθ) − cos((k − 1)θ) = −2 sin( 2k−1 2 θ) sin( θ 2 ) and cos θ − 1 = −2 sin2( θ 2 ).
(b) The matrix Bk ∈ Zm×n has full row rank m = n − k − 1, because its trailing m × m
submatrix (columns k + 2, . . . , n) is lower-triangular with +1 on every diagonal entry. Hence
BT k : Rm → Rn is injective onto an m-dimensional subspace Vm := im(BT k ) of codimension k + 1
in Rn. By Sylvester’s law of inertia, the eigenvalues of T (k) m = BkD(P k n )BT k have the exact same
positive, zero, and negative counts as the restriction of the quadratic form D(P k n ) to Vm. By
Cauchy’s interlacing theorem for a subspace of codimension k + 1, n+(T (k) m ) ≤ n+(D(P k n )) ≤
n+(T (k) m ) + (k + 1), proving (8).
(c) Because pk(θ) is a smooth real trigonometric polynomial whose zero set on [0, π] is ﬁnite
(hence of Lebesgue measure zero), Grenander–Szegő’s ﬁrst limit theorem [6] applies directly and
unconditionally to the Toeplitz sequence T (k) m :
lim
m→∞
n+
(
T (k) m )
m = 1 π meas { θ ∈ (0, π) : pk(θ) > 0 } .
On (0, π), sin(θ/2) > 0, while the zeros of cos( k−1 2 θ) in (0, π) are αj := (2j−1)π k−1 for 1 ≤ j ≤ M :=
⌊(k − 1)/2⌋ (note that when k = 2M + 2 is even, the next zero (2M +1)π k−1 = π lies at the right
endpoint, outside (0, π)), and the zeros of sin( kθ 2 ) in (0, π) are βj := 2jπ k for 1 ≤ j ≤ M . Because
(2j − 1)k < 2j(k − 1) < (2j + 1)k for every 1 ≤ j ≤ M , these 2M simple zeros strictly interlace:
0 < α1 < β1 < α2 < β2 < · · · < αM < βM < π.
5

On (0, α1), both sin( kθ 2 ) > 0 and cos( k−1 2 θ) > 0, so pk(θ) < 0. Because every zero in (0, π) is
simple, pk(θ) changes sign at each αj and βj ; therefore, for both odd and even k ≥ 3, {θ ∈ (0, π) :
pk(θ) > 0} = ⋃M j=1(αj , βj ) identically. Summing the interval lengths gives
1
π
M∑
j=1
(βj − αj ) = 1 k M∑ j=1 2j − 1 k − 1 M∑ j=1 (2j − 1) = M (M + 1) k − M 2 k − 1 = M (k − 1 − M ) k(k − 1) ,
which equals ⌊(k−1)/2⌋⌈(k−1)/2⌉ k(k−1) . Combining this with (8) and m = n − k − 1 yields (9).
The strict upper bound 4M (k − 1 − M ) < k(k − 1) is formally certiﬁed in Lean 4.36.0
(thm4_szego_onset_kstar_and_duality).
We next determine the exact ﬁnite-order onset ncrit(k) at which D(P k n ) ﬁrst acquires a second
strictly positive eigenvalue.
Theorem 3.2 (Exact Breakdown Onset on P k n and the det(Q) = 8 − k Law). For every k ≥ 1,
the graph P k k+2 ∼= Kk+2 − e has exact distance inertia (1, 0, k + 1). For every k ≥ 3, the graph
P k k+3 has diameter 2 and its equitable 3-part palindromic partition A = {1, k + 3}, B = {2, k + 2},
C = {3, . . . , k + 1} has exact symmetric distance quotient
Q(P k k+3) =


2 3 k − 1
3 1 k − 1
2 2 k − 2

 , det ( Q(P k k+3) ) = 8 − k. (10)
Moreover, all eigenvalues of D(P k k+3) outside span(1A, 1B , 1C ) are strictly negative (−1 with
multiplicity k −2, plus the two negative eigenvalues −3±
√
5
2 on the anti-palindromic block span(e1 −
ek+3, e2 − ek+2)). Consequently:
(a) For 3 ≤ k ≤ 7, D(P k k+3) still has Graham–Pollak inertia (1, 0, k + 2);
(b) For k = 8, D(P 8 11) hits exact singularity with inertia (1, 1, 9) and det(D(P 8 11)) = 0;
(c) For every k ≥ 9, D(P k k+3) has exact inertia (2, 0, k + 1), so ncrit(k) = k + 3 is the exact sharp
onset of Graham–Pollak breakdown for all k ≥ 9.
Proof. In P k k+2 = Kk+2 − e, vertices {2, . . . , k + 1} are twins of mutual distance 1 (contributing −1
with mult k − 1), e1 − ek+2 has eigenvalue −2, and the 2 × 2 quotient on ({1, k + 2}, {2, . . . , k + 1})
is
( 2 k
2 k−1
)
with determinant −2 < 0, yielding exact inertia (1, 0, k + 1).
In P k k+3 (k ≥ 3), the only non-edges are (1, k + 2), (1, k + 3), and (2, k + 3), so diam(P k k+3) = 2.
On 1⊥ C (|C| = k − 1), D acts as −I (eigenvalue −1, mult k − 2). On the anti-palindromic subspace
span(e1 − ek+3, e2 − ek+2), D acts as
( −2 −1
−1 −1
)
, which has trace −3 < 0 and determinant +1 > 0,
hence two strictly negative eigenvalues −3±
√
5
2 . On the palindromic subspace span(1A, 1B , 1C ),
direct distance sums yield Q(P k k+3) in (10), whose eigenvalues coincide with the symmetrized 3×3
compression S1/2QS−1/2 (S = diag(2, 2, k − 1)). Direct expansion gives
det(Q) = 2
(
(k − 2) − 2(k − 1)
)
− 3
(
3(k − 2) − 2(k − 1)
)
+ (k − 1)(6 − 2) = 8 − k
(formally veriﬁed in Lean 4.36.0 via thm4_szego_onset_kstar_and_duality). Because Q has a
strictly positive Perron eigenvalue λ1 > 0 and its leading 2 × 2 submatrix ( 2 3 3 1 ) has determinant
−7 < 0 (hence one positive and one negative eigenvalue), Cauchy interlacing guarantees Q has at
least one strictly negative eigenvalue λmin(Q) < 0. Therefore, the sign of the middle eigenvalue
λ2(Q) is the opposite of sgn(det Q) = sgn(8 − k): λ2(Q) < 0 for k ≤ 7, λ2(Q) = 0 for k = 8,
and λ2(Q) > 0 for all k ≥ 9. Finally, since P k n is an isometric induced subgraph of P k n+1, Cauchy
interlacing guarantees that n+(D(P k n )) is monotone non-decreasing in n, so ncrit(k) = k + 3 is
indeed the exact onset for all k ≥ 9.
6

0.0 0.2 0.4 0.6 0.8 1.0
Normalized frequency θ/π ∈ [0, 1]
−6
−4
−2
0
2
Four-band symbol pk(θ)
(a) Bounded Four-Band Toeplitz Symbols pk(θ)
k = 2: −4sin2 θ ≤ 0
k = 3 (1 pos. lobe)
k = 4 (1 pos. lobe)
k = 5 (2 pos. lobes)
1 3 5 7 9 11 13 15 17
Treewidth parameter k of k-path Pk n
0.00
0.05
0.10
0.15
0.20
0.25
Positive distance-inertia density n + /n
(b) Graham-Pollak Breakdown Density vs. Szego Limit
Exact Szego limit ⌊(k − 1)/2⌋⌈(k − 1)/2⌉ k(k − 1)
Numerical n + (D(Pk 240))/240
Asymptotic ceiling 1/4
Figure 1: (a) Bounded four-band Toeplitz symbols pk(θ) of (7): p2(θ) = −4 sin2 θ ≤ 0 everywhere,
whereas k ≥ 3 develops M = ⌊(k − 1)/2⌋ positive lobes. (b) Exact Szegő positive-inertia density
⌊(k−1)/2⌋⌈(k−1)/2⌉
k(k−1) → 1 4 compared against exact n+(D(P k 240))/240.
10 20 30 40 50
Order n of k-path Pk n
−0.5
0.0
0.5
1.0
1.5
2.0
2.5
Second-largest distance eigenvalue λ2(D(Pk n))
(a) Sharp Negative Caps (k = 1, 2) vs. Linear Blowup (k ≥ 3)
k = 1 (Pn, cap −1/2)
k = 2 (P2 n , cap −1/4)
k = 3 (P3 n , linear blowup)
k = 4 (P4 n , linear blowup)
3 4 5 6 7 8 9 10 11 12 13 14 15
Treewidth parameter k
6
8
10
12
14
16
18Critical order n
(b) Exact Onset ncrit(k) of Graham-Pollak Breakdown
Universal bound n = k + 3 (det Q = 8 − k)
First strict breakdown n + (D) ≥ 2
First non-negative λ2(D) ≥ 0
Exact zero P8 11 (det Q = 0)
Figure 2: (a) Sharp negative caps λ2(D(P 1 n )) ↑ −1/2 and λ2(D(P 2 n )) ↑ −1/4 (Theorem 2.1)
contrasted with linear blowup for k ≥ 3. (b) Exact breakdown onset ncrit(k) on P k n , hitting exact
singularity at P 8 11 (det Q = 0) and locking onto ncrit(k) = k + 3 for all k ≥ 9 (Theorem 3.2).
4 Adjacency–Distance Threshold Bifurcation on k-Stars and
Multi-Starred k-Trees
We now directly link Graham–Pollak distance inertia to the Geng–Guo–Park [3] classiﬁcation of
k-trees with λ2(A) ≤ 1.
Theorem 4.1 (k-Star Threshold and Three-Regime Bifurcation on Multi-Starred k-Trees).
(a) k-stars Sk+m,k = Kk ∨ Km (k ≥ 1, m ≥ 1): Every k-star satisﬁes λ2(A(Sk+m,k)) ≤ 0 < 1,
whereas the distance inertia of D(Sk+m,k) is governed by the sign of ∆star(k, m) := (k −
2)m − 2(k − 1):
• (1, 0, k + m − 1) iﬀ (k − 2)m < 2(k − 1) (always true for k ∈ {1, 2}, and for (3, m ≤ 3),
(4, m ≤ 2), (k ≥ 5, m ≤ 2));
• (1, 1, k + m − 2) iﬀ (k, m) ∈ {(3, 4), (4, 3)} (exact zero distance eigenvalue);
• (2, 0, k + m − 2) iﬀ (k − 2)m > 2(k − 1) (all remaining (k, m) with k ≥ 3).
7

(b) Symmetric multi-starred k-trees Tk(ak+1) (k ≥ 2, a ≥ 1): The second-largest adjacency
eigenvalue is λ2(A(Tk(ak+1))) = −1+√1+4a 2 with multiplicity k (so λ2(A) ≤ 1 ⇐⇒ a ≤ 2,
with exact equality λ2(A) = 1 of multiplicity k at a = 2). Meanwhile, the distance matrix
D(Tk(ak+1)) has:
• eigenvalue −2 of multiplicity (k + 1)(a − 1) on the intra-facet leaf subspaces;
• eigenvalues −3±√1+4a 2 each of multiplicity k on the 1⊥ k+1 sector (notice −3+√1+4a 2 =
λ2(A) − 1, hitting 0 with multiplicity k at a = 2 and becoming strictly positive for a ≥ 3);
• two eigenvalues from the symmetric 2 × 2 quotient QD =
(
k (k+2)√a
(k+2)√a 2((k+1)a−1)
)
on
span(ˆ1core, ˆ1leaves), with positive trace and exact determinant
det(QD) = (k2 − 2k − 4)a − 2k. (11)
Consequently, the comparison between Geng–Guo–Park (λ2(A) ≤ 1) and Graham–Pollak
non-positivity (λ2(D) ≤ 0) exhibits an exact three-regime bifurcation:
(i) Exact duality (k ∈ {2, 3}): det(QD) < 0 for all a ≥ 1, so λ2(A) ≤ 1 ⇐⇒ λ2(D) ≤ 0
for every a ≥ 1 (with exact simultaneous criticality at a = 2, where n0(A − I) =
n0(D) = k and n+(D) = 1, jumping to n+(D) = k + 1 for a ≥ 3).
(ii) Coincident criticality with enhanced kernel (k = 4): det(QD) = 4(a − 2), so T4(15)
satisﬁes both thresholds, T4(25) hits both simultaneously with enhanced distance kernel
multiplicity n0(D) = k + 1 = 5 (versus n0(A − I) = 4), and T4(a5) (a ≥ 3) jumps to
n+(D) = k + 2 = 6.
(iii) Premature symmetric-block breakdown (k ≥ 5): det(QD) ≥ k2 − 4k − 4 > 0 for every
a ≥ 1, so n+(D) = 2 already at a = 1 (strictly below the Geng–Guo–Park threshold
λ2(A) =
√
5−1
2 < 1), n+(D) = 2 with n0(D) = k at a = 2, and n+(D) = k + 2 for
a ≥ 3.
Proof. (a) On Sk+m,k = Kk ∨ Km, the adjacency matrix A has eigenvalues −1 (mult k − 1 on 1⊥ k ),
0 (mult m−1 on 1⊥ m), and the 2×2 orthonormal quotient ( k−1 √ km√ km 0 ) with determinant −km < 0
(one positive and one negative eigenvalue), proving λ2(A(Sk+m,k)) ≤ 0 < 1 for all k, m ≥ 1. For
the distance matrix D, the eigenvalues are −1 (mult k − 1 on 1⊥ k ), −2 (mult m − 1 on 1⊥ m), and
the 2 × 2 orthonormal quotient
(
k−1
√
km√
km 2(m−1)
)
, which has determinant 2(k − 1)(m − 1) − km =
(k − 2)m − 2(k − 1) = ∆star(k, m) and strictly positive trace whenever k + m ≥ 3 (at the base case
k = m = 1, S2,1 = K2 has trace 0 and det = −1 < 0, directly giving inertia (1, 0, 1)). Solving
(k − 2)m = 2(k − 1) ⇐⇒ (k − 2)(m − 2) = 2 over positive integers gives the unique zero solutions
(3, 4) and (4, 3).
(b) On Tk(ak+1), each leaf block Li (|Li| = a) contributes 0 to A and −2 to D on 1⊥ Li (total
mult (k + 1)(a − 1)). On the (2k + 2)-dimensional equitable subspace span(ei, ˆ1Li )k+1 i=1 , A acts as( Jk+1−Ik+1 √a(Jk+1−Ik+1)√a(Jk+1−Ik+1) 0 ) . Diagonalizing Jk+1 − Ik+1 splits this into:
• 1⊥ k+1 (Jk+1 − Ik+1 = −I, mult k): A-block ( −1 −√a −√a 0 ) with eigenvalues µ± = −1±√1+4a 2 .
Because diam(Tk(ak+1)) = 2 and Jn vanishes on 1⊥ k+1, D = 2(Jn − In) − A acts on this sector
as −2I − A, giving exact eigenvalues −2 − µ∓ = −3±√1+4a 2 = µ± − 1 (since µ+ + µ− = −1).
• span(ˆ1core, ˆ1leaves) (Jk+1 − Ik+1 = k, mult 1): A-block
(
k k√a
k√a 0
)
has eigenvalues k(1±√1+4a) 2 ,
where the positive Perron root strictly dominates µ+ for all k ≥ 2, a ≥ 1 (since k ≥ 2 > 1 and
k > −1), leaving λ2(A) = µ+ with multiplicity k; meanwhile D = 2(Jn − In) − A has diagonal
entries k and 2((k + 1)a − 1) and oﬀ-diagonal entry 2
√
(k + 1) · (k + 1)a − k√a = (k + 2)√a,
giving QD with det(QD) = 2k((k + 1)a − 1) − (k + 2)2a = (k2 − 2k − 4)a − 2k.
8

2 3 4 5 6 7 8 9 10
Treewidth parameter k in Tk(ak + 1)
1
2
3
4
5
6
Leaves per facet a
(1,0) (1,0) (1,0) (2,0) (2,0) (2,0) (2,0) (2,0) (2,0)
(1,2) (1,3) (1,5) (2,5) (2,6) (2,7) (2,8) (2,9) (2,10)
(3,0) (4,0) (6,0) (7,0) (8,0) (9,0) (10,0) (11,0) (12,0)
(3,0) (4,0) (6,0) (7,0) (8,0) (9,0) (10,0) (11,0) (12,0)
(3,0) (4,0) (6,0) (7,0) (8,0) (9,0) (10,0) (11,0) (12,0)
(3,0) (4,0) (6,0) (7,0) (8,0) (9,0) (10,0) (11,0) (12,0)
Adjacency threshold λ2(A) ≤ 1 (a ≤ 2)
det QD > 0 for k ≥ 5
Exact (n + (D), n0(D)) Bifurcation Map on Multi-Starred k-Trees Tk(ak + 1)
Both hold: λ2(A) < 1 & n + (D) = 1
Coincident criticality a = 2 (k = 2, 3: n0 = k; k = 4: n0 = 5)
Distance-only breakdown (n + (D) = 2, λ2(A) ≤ 1)
Both broken (a ≥ 3: λ2(A) > 1, n + (D) ≥ k + 1)
Figure 3: Complete (n+(D), n0(D)) bifurcation map for symmetric multi-starred k-trees Tk(ak+1)
(2 ≤ k ≤ 10, 1 ≤ a ≤ 6; Theorem 4.1), contrasting Geng–Guo–Park’s adjacency boundary
λ2(A) ≤ 1 (a ≤ 2) against distance inertia across the three exact regimes k ∈ {2, 3}, k = 4, and
k ≥ 5.
Evaluating the sign of det(QD) for k ∈ {2, 3}, k = 4, and k ≥ 5 yields the three regimes (i)–(iii)
directly.
5 Formal Lean 4.36.0 Proofs and Zero-Float Exact-Rational Ver-
iﬁcation
All core algebraic theorems and ﬁnite exact-inertia checks are backed by two self-contained veri-
ﬁcation artifacts shipped in this record:
(1) Strictly Constructive Lean 4.36.0 Core (src/lean/KTreeDistanceInertiaCore.lean):
Compiled standalone (Mathlib-free) under -DwarningAsError=true with exhaustive #print
axioms auditing conﬁrming 0 Classical.choice, 0 sorryAx, and 0 Lean.ofReduceBool
across all ﬁve theorems:
• thm1_twopath_rank2_identity: universal proof for all i, j ∈ N of 4⌈|i − j|/2⌉ = 2|i − j| +
1 − (−1)i(−1)j ;
• thm2_twopath_turan_determinant_law: universal even/odd Turán ﬂoor identities and
odd Schur polynomial cancellation n(n(n − 1) − 1) + 1 = (n − 1)(n2 − 1);
• thm3_fourband_congruence_universal: universal proof for all k, z ∈ N that the double-
diﬀerence Toeplitz entries vanish for all z ≥ k + 1 and match −2, +1, −1, +1 (for k ≥ 3)
and −2, 0, +1 (for k = 2);
• thm4_szego_onset_kstar_and_duality: universal proof of the Szegő density numerator
identity and strict upper bound < 1/4, det(Q(P k k+3)) = 8 − k, k-star threshold (k − 2)m −
2(k − 1), and 1 + 4a ≤ 9 ⇐⇒ a ≤ 2;
• thm5_twopath_exact_inverses_n4_n5_n6: kernel-decided ([propext] only) veriﬁcation
of D(P 2 n ) · (⌊n2/4⌋D(P 2 n )−1) = ⌊n2/4⌋In for n = 4, 5, 6.
Scope note: The analytic Grenander–Szegő limit theorem, Cauchy interlacing, and Graham–
Lovász matrix determinant lemma steps are proved mathematically in Sections 2–4; the Lean
9

Table 1: Selected exact zero-ﬂoat Sylvester inertia and determinant certiﬁcates in
data/f73_exact_verification.json (AST_FLOATS=0, AST_DIVS=0).
k-Tree Family Order n Exact (n+, n0, n−) of D Theoretical Law Status
P 2 n (2 ≤ n ≤ 20) 2 . . . 20 (1, 0, n − 1) det = (−1)n−1⌊n2/4⌋, λ2 < −1/4 Exact
P 3 10 → P 3 12 10 → 12 (1, 1, 8) → (2, 1, 9) Onset ncrit(3) = 12 Exact
P 8 11 11 (1, 1, 9) det(Q(P 8 11)) = 8 − 8 = 0 Exact
P k k+3 (k = 9, 10, 11) 12, 13, 14 (2, 0, k + 1) det(Q) = 8 − k < 0 =⇒ ncrit = k + 3 Exact
P 3 60, P 4 60, P 5 60, P 6 60 60 n+ = 10, 11, 11, 13 Szegő limits 1 6 , 1 6 , 1 5 , 1 5 Exact
S7,3 = K3 ∨ K4, S7,4 = K4 ∨ K3 7 (1, 1, 5) ∆star = (k − 2)m − 2(k − 1) = 0 Exact
T2(23), T3(24) 9, 12 (1, 2, 6), (1, 3, 8) Exact duality n0(D) = n0(A − I) = k Exact
T4(25) 15 (1, 5, 9) Enhanced kernel n0(D) = k + 1 = 5 Exact
T5(16) 12 (2, 0, 10) Premature breakdown (λ2(A) = ϕ−1 < 1) Exact
module formally certiﬁes all discrete, algebraic, inequality, four-band vanishing, and ﬁnite
inverse cores.
(2) Zero-Float Exact-Rational Sylvester Inertia Suite (src/python/verify_ktree_
distance_inertia.py): Self-audited via Python’s ast module to contain AST_FLOATS=0
and AST_DIVS=0, using exact rational 1 × 1 and 2 × 2 congruent elimination over Q
(fractions.Fraction) to certify data/f73_exact_verification.json (Table 1):
• Suite 1: Exact det(D(P 2 n )) = (−1)n−1⌊n2/4⌋, inertia (1, 0, n − 1), and strict cap inertia
(1, 0, n − 1) of 4D(P 2 n ) + In (certifying λ2 < −1/4 without ﬂoats!) for all 2 ≤ n ≤ 20.
• Suite 2: Entrywise veriﬁcation of T (k) m = BkD(P k n )BT k and Sylvester bound |n+(D) −
n+(T )| ≤ k + 1 for 1 ≤ k ≤ 6.
• Suite 3: Exact breakdown onsets on P k n for 3 ≤ k ≤ 11 (conﬁrming exact zero at P 8 11
and ncrit(k) = k + 3 for k = 9, 10, 11), plus exact 60 × 60 rational Sylvester inertia for
k = 3, 4, 5, 6.
• Suite 4: Exact k-star inertias across all critical boundaries and exact (A−I, D) bifurcation
inertias on Tk(ak+1) for k ∈ {2, 3, 4, 5} and a ∈ {1, 2, 3}.
6 Open Problems
OP1. Complete classiﬁcation of 2-trees with Graham–Pollak inertia (1, 0, n − 1): Since
P 2 n and Sn,2 preserve (1, 0, n − 1) for all n while T2(33) breaks it, characterize all 2-trees
satisfying λ2(D(T )) < 0 in terms of forbidden induced subgraphs or 2-tree attachment
depth.
OP2. Closed-form inverse D(P 2 n )−1: The scaled exact inverses veriﬁed in Lean for n = 4, 5, 6
show a crisp parity-dependent banded-plus-rank-2 structure; deriving the universal entry-
wise formula for D(P 2 n )−1 via Sherman–Morrison–Woodbury on (4) would provide the
2-path analogue of Graham–Lovász [4].
OP3. Maximum positive distance-inertia density across all k-trees: Theorem 3.1(c)
attains asymptotic positive-inertia density 1 4 along k-paths as k → ∞; determine
sup{n+(D(T ))/|V (T )|} over all k-trees T for ﬁxed k ≥ 2.
Acknowledgments and Provenance Disclosure
This work was prepared and veriﬁed within the AIRR Research Registry (AIRR-FOUNDER-1.0)
with computational, formalization, and manuscript-preparation assistance from Google Antigrav-
ity. All mathematical claims, proofs, Lean 4.36.0 scripts, and zero-ﬂoat Python veriﬁcation suites
10

were audited and approved by the author. Manuscript text and ﬁgures are licensed under CC-
BY-4.0, veriﬁcation data under CC0-1.0, and source code under MIT.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear Algebra
and its Applications, 458:301–386, 2014.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer, New
York, 2012.
[3] Zihao Geng, Ji-Ming Guo, and Jongyook Park. k-trees with second largest eigenvalue at most
one. Preprint, arXiv:2611.25559, 2026.
[4] R. L. Graham and L. Lovász. Distance matrix polynomials of trees. Advances in Mathematics,
29(1):60–88, 1978.
[5] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. The Bell
System Technical Journal, 50(8):2495–2519, 1971.
[6] Ulf Grenander and Gábor Szegő. Toeplitz Forms and Their Applications. University of Cali-
fornia Press, Berkeley and Los Angeles, 1958.
11
