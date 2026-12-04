# Universal Integral Gromov-Product Congruence for Graph Distance Matrices: Topology Invariance of Weighted Block-Cut Graphs, Pairwise-Coprime Weighted Trees, Mixed Clique/Odd-Cycle Scalar Arrows, and Bipartite Cactus Collapse

- **AIRR ID:** `ARR-2026-5YV4MYKDFN89BT4P` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish a unified integral congruence and Smith normal form (SNF) theory over Z for the distance matrix D(G) of arbitrary connected edge-weighted graphs decomposed along cut vertices into 2-connected blocks B_1, ..., B_b. First, rooting the block-cut tree at any vertex v_0 and letting p(x) denote the unique entry cut-vertex of the block containing x, we prove that the explicit unit lower-triangular matrix P in GL_N(Z) (det P = 1) defined by (Pf)(v_0) = f(v_0) and (Pf)(x) = f(x) - f(p(x)) satisfies an exact Gromov-product block-arrow congruence P D(G) P^T = BlockArrow(d_{B_i}, D_tilde(B_i, v_i)), where D_tilde(B_i, v_i)_{x,y} = d_{B_i}(x,y) - d_{B_i}(v_i, x) - d_{B_i}(v_i, y) = -2(x|y)_{v_i}^{B_i}. Whenever every block B_i is vertex-transitive, this upgrades the determinant theorem of Graham, Hoffman, and Hosoya and the unweighted block-graph SNF invariance of Chen and Hou to complete GL_N(Z) integral congruence invariance independent of block-cut tree topology. Second, specializing to edge-weighted trees (T, w) yields a two-line derivation of the Bapat-Kirkland-Neumann determinant formula, the uniform-weight law SNF(D(T, w*1)) = (w^2, (2w)^{n-3}, 2w(n-1)), and the exact closed-form SNF(D(T, w)) = (1^2, 2^{m-3}, 2g, 2SP/g) (g = gcd(P, S), S = sum w_i, P = prod w_i) for all trees with pairwise-coprime odd edge weights (m >= 3 edges). Third, via an exact first-difference integral congruence transforming the odd-cycle Gromov block D_tilde(C_{2k+1}, 0) into -tridiag(1, 2, 1) with coupling 1_{2k}, we prove a unified (b+1) x (b+1) scalar-arrow collapse for arbitrary mixed clique-and-odd-cycle block-cut graphs, yielding closed-form SNFs for uniform clique-block graphs B(K_r^{(b)}) and uniform odd-cycle cacti C(C_{2k+1}^{(b)}). Fourth, we prove that every bipartite cactus (K = sum k_i >= 2) collapses over Z to D(T_{1+K}) (+) 0_{sum(k_i-1)}, giving SNF(D(G)) = (1^2, 2^{K-2}, 2K, 0^{sum(k_i-1)}) independently of both block-cut topology and cycle partition. All four theorems are corroborated on 164/164 exact zero-float, zero-division integer assertions in Python, accompanied by 16 constructive scalar/cancellation lemmas in standalone Lean 4.36.0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Gromov-Product Congruence for
Graph Distance Matrices: Topology Invariance of
Weighted Block-Cut Graphs, Pairwise-Coprime
Weighted Trees, Mixed Clique/Odd-Cycle Scalar
Arrows, and Bipartite Cactus Collapse
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish a unified integral congruence and Smith normal form (SNF) theory over Z for
the distance matrix D(G) of arbitrary connected edge-weighted graphs decomposed along cut
vertices into 2-connected blocks B1, . . . , Bb. First, rooting the block-cut tree at any vertex v0
and letting p(x) denote the unique entry cut-vertex of the block containing x, we prove that the
explicit unit lower-triangular matrix P ∈ GLN (Z) (det P = 1) defined by (P f )(v0) = f (v0) and
(P f )(x) = f (x)−f (p(x)) satisfies an exact Gromov-product block-arrow congruence P D(G)P T =
BlockArrow(dBi , ~D(Bi, vi)), where ~D(Bi, vi)x,y = dBi (x, y) − dBi (vi, x) − dBi (vi, y) = −2(x |
y)Bi vi (Theorem 2.1). Whenever every block Bi is vertex-transitive (cliques, cycles, weighted
edges, hypercubes, etc.), this upgrades the determinant theorem of Graham, Hoffman, and
Hosoya and the unweighted block-graph SNF invariance of Chen and Hou to complete GLN (Z)
integral congruence invariance independent of block-cut tree topology (Corollary 2.2). Sec-
ond, specializing to edge-weighted trees (T, w) (wi ∈ Z≥1) yields a two-line derivation of
the Bapat–Kirkland–Neumann determinant formula, the uniform-weight law SNF(D(T, w1)) =
(w2, (2w)n−3, 2w(n − 1)), and the exact closed-form SNF SNF(D(T, w)) = (12, 2m−3, 2g, 2SP/g)
(g = gcd(P, S), S = ∑ wi, P = ∏ wi) for all trees with pairwise-coprime odd edge weights (m ≥ 3
edges) (Theorem 3.1). Third, via an exact first-difference integral congruence transforming the
odd-cycle Gromov block ~D(C2k+1, 0) into − tridiag(1, 2, 1) with coupling 12k, we prove a unified
(b + 1) × (b + 1) scalar-arrow collapse for arbitrary mixed clique-and-odd-cycle block-cut graphs,
yielding closed-form SNFs for uniform clique-block graphs B(K (b) r ) and uniform odd-cycle cacti
C(C (b) 2k+1) (Theorem 4.2). Fourth, we prove that every bipartite cactus (arbitrary even cycles C2ki
and bridges K2 glued in any block-cut tree) collapses over Z to D(T1+K ) ⊕ 0∑(ki −1) (K = ∑ ki),
giving SNF(D(G)) = (12, 2K−2, 2K, 0 ∑(ki −1)) independently of both block-cut topology and cy-
cle partition (Theorem 5.1). All four theorems are corroborated on 164/164 exact zero-float,
zero-division integer assertions in Python, accompanied by 16 constructive scalar/cancellation
lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let G = (V, E, w) be a connected finite simple graph on N = |V | ≥ 2 vertices equipped with
positive integer edge weights we ∈ Z≥1, and let D(G) = (dG(x, y))x,y∈V ∈ ZN ×N be its shortest-path
distance matrix [2]. For an integer matrix M ∈ ZN ×N , its unique Smith normal form SNF(M ) =
(s1, . . . , sr, 0N −r) (si > 0, si | si+1) classifies unimodular equivalence M ∼Z N (U M V = N , U, V ∈
GLN (Z)) [8]; we write M ∼=Z N for the stronger relation of integral congruence (P M P T = N ,
P ∈ GLN (Z)), which simultaneously preserves both SNF(M ) and the quadratic form (hence inertia
and discriminant lattice) of M .
1
AIRR.SCIENCE  ·  ARR-2026-5YV4MYKDFN89BT4P v1  [Mathematics]  4 Dec 2026

The algebraic theory of graph distance matrices began with Graham and Pollak’s celebrated
theorem [6] that det D(T ) = (−1)n−1(n − 1)2n−2 for every unweighted tree T on n vertices, followed
by Graham, Hoffman, and Hosoya’s block-decomposition determinant formula [4], Graham and
Lovász’s tree distance polynomials [5], and Bapat, Kirkland, and Neumann’s weighted-tree determi-
nant and Laplacian inverse formulas [1]. Over the integers Z, Hou and Woo [7] proved that every
unweighted tree on n ≥ 3 vertices has SNF(D(T )) = (12, 2n−3, 2(n − 1)), and Chen and Hou [3]
proved that the Smith normal form of the distance matrix of an unweighted block graph (whose
2-connected blocks are cliques) depends only on the multiset of clique sizes and not on how the
blocks are interconnected, obtaining closed-form SNFs for uniform clique-block graphs.
Main contributions beyond prior work. We introduce an explicit unit lower-triangular Gromov-
product congruence P ∈ GLN (Z) (det P = 1) that simultaneously generalizes and unifies [6, 4, 1, 7,
3]:
1. Theorem 2.1 & Corollary 2.2 (Universal Integral Gromov-Product Congruence):
Upgrades determinant and unweighted-clique SNF invariance to exact GLN (Z) integral congru-
ence for arbitrary weighted cut-vertex-decomposed graphs (including weighted cliques, odd and
even cycles, weighted edges, and hypercubes).
2. Theorem 3.1 (Weighted Trees): Reduces any weighted tree (T, w) in one step to a symmet-
ric arrow matrix, giving a two-line determinant proof and an exact closed-form SNF (12, 2m−3, 2g, 2SP/g)
(g = gcd(P, S)) for all pairwise-coprime odd edge weights.
3. Theorem 4.2 (Mixed Clique & Odd-Cycle Scalar Arrow): Discovers an exact first-
difference integral congruence mapping the odd-cycle Gromov block ~D(C2k+1, 0) to − tridiag(1, 2, 1)
with coupling 12k, collapsing arbitrary mixed clique-and-odd-cycle block-cut graphs to a (b +
1) × (b + 1) scalar arrow matrix and giving closed-form SNFs for both uniform clique-block
graphs and uniform odd-cycle cacti C(C(b) 2k+1).
4. Theorem 5.1 (Universal Bipartite Cactus Collapse): Proves via antipodal Gromov can-
cellation that every bipartite cactus (even cycles C2ki and bridges K2) satisfies D(G) ∼Z
D(T1+K ) ⊕ 0∑(ki−1) (K = ∑ ki), depending only on the total half-perimeter K and nullity∑(ki − 1)—independent of both block-cut topology and how K is partitioned into cycles!
Honest Verification Scope. We separate three verification layers explicitly: (1) all four main the-
orems are proved analytically over Z in Sections 2–5; (2) src/python/verify_f123_gromov_distance_snf.py
executes 164/164 exact arbitrary-precision integer assertions (AST self-audited with ast_floats=0,
ast_divs=0) across five suites—including explicit congruence P D(G)P T = BlockArrow and Bareiss
det P = 1 checks across four distinct block-cut topologies in Suite 1, explicit odd-cycle Cartan con-
gruence checks in Suite 3a, and exact SNF-equality assertions for all ten showcase rows in Suite 5—
saving results to data/f123_exact_verification.json; (3) src/lean/GromovDistanceSNFCore.lean
formalizes 16 auxiliary scalar, algebraic-cancellation, multiplicity, and divisibility-chain lemmas
in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, zero Classical.choice, zero
sorryAx, zero Lean.ofReduceBool). The Lean 4 file does not formalize graph shortest paths or
matrix-level Smith normal forms; those rest on our analytical proofs and exact Python verification.
2 Universal Integral Gromov-Product Congruence
Let G = (V, E, w) be a connected edge-weighted graph on N ≥ 2 vertices with 2-connected blocks
(biconnected components) B1, . . . , Bb. Fix an arbitrary root vertex v0 ∈ V . Because the block-cut
graph of G is a tree, each block Bi contains a unique vertex vi ∈ V (Bi) closest to v0 (its entry
cut-vertex, with vi = v0 for blocks incident to v0), and the sets V ◦ i := V (Bi) \ {vi} (1 ≤ i ≤ b) form
a partition of V \ {v0} (so N = 1 + ∑b i=1(|V (Bi)| − 1)). For every non-root vertex x ∈ V ◦ i , set
2

p(x) := vi. Order V in topological block order starting at v0 followed by V ◦ 1 , . . . , V ◦ b so that p(x)
precedes x in the ordering for every x ⁄= v0.
For each block Bi rooted at vi, define its local distance vector dBi ∈ Z|V ◦ i | by (dBi )x := dBi (vi, x)
and its symmetric Gromov-product matrix ~D(Bi, vi) ∈ Z|V ◦ i |×|V ◦ i | by
~D(Bi, vi)x,y := dBi (x, y) − dBi (vi, x) − dBi (vi, y) = −2 (x | y)Bi vi (x, y ∈ V ◦ i ).
Theorem 2.1 (Universal Integral Gromov-Product Block-Arrow Congruence). Let P ∈ GLN (Z)
be the unit lower-triangular matrix (det P = 1) defined by (P f )(v0) = f (v0) and (P f )(x) = f (x) −
f (p(x)) for all x ∈ V \ {v0}. Then in the topological block ordering (v0, V ◦ 1 , . . . , V ◦ b ),
P D(G) P T =


0 dT B1 dT B2 · · · dT Bb
dB1 ~D(B1, v1) 0 · · · 0
dB2 0 ~D(B2, v2) · · · 0 ... ... ... . . . ...
dBb 0 0 · · · ~D(Bb, vb)

 . (1)
Proof. Because p(x) strictly precedes x in the ordering for every x ⁄= v0, P is unit lower-triangular
with det P = 1. Compute the entries of M := P D(G)P T directly:
• Root entry (v0, v0): Mv0,v0 = dG(v0, v0) = 0.
• Root row/column (v0, y) for y ∈ V ◦ j : Every shortest path from v0 to y passes through the
cut-vertex p(y) = vj , so dG(v0, y) = dG(v0, vj ) + dBj (vj , y). Hence
Mv0,y = dG(v0, y) − dG(v0, p(y)) = dBj (vj , y) = (dBj )y,
and My,v0 = Mv0,y by symmetry.
• Diagonal block (x, y) ∈ V ◦ i × V ◦ i : Here p(x) = p(y) = vi, and shortest paths between vertices of
the same block Bi stay inside Bi, so
Mx,y = dG(x, y) − dG(vi, y) − dG(x, vi) + dG(vi, vi) = ~D(Bi, vi)x,y.
• Off-diagonal block (x, y) ∈ V ◦ i × V ◦ j (i ⁄= j): Without loss of generality, Bj is not an ancestor of
Bi in the rooted block-cut tree. Then removing vj = p(y) separates V ◦ j from {v0} ∪ V (Bi)
(which contains both x and p(x)), so dG(x, y) = dG(x, vj ) + dBj (vj , y) and dG(p(x), y) =
dG(p(x), vj ) + dBj (vj , y). Substituting both identities into Mx,y = dG(x, y) − dG(p(x), y) −
dG(x, vj ) + dG(p(x), vj ) yields exact cancellation Mx,y = 0.
This proves (1).
Corollary 2.2 (Complete Integral Topology Invariance). If every 2-connected weighted block Bi
(1 ≤ i ≤ b) is vertex-transitive (for example, any weighted clique K(wi) ni , weighted cycle C(wi) mi ,
weighted edge K(wi) 2 , or weighted hypercube Q(wi) di ), then the pair (dBi , ~D(Bi, vi)) is independent of
the choice of attachment vertex vi ∈ V (Bi) up to simultaneous permutation. Consequently, both the
GLN (Z) integral congruence class and the full Smith normal form SNF(D(G)) depend only on the
multiset of weighted blocks {B1, . . . , Bb}, and are completely independent of how the blocks are glued
along any block-cut tree.
3 Edge-Weighted Trees and Pairwise-Coprime Odd Weights
Theorem 3.1 (Integral SNF of Edge-Weighted Trees). Let (T, w) be any tree on n ≥ 3 vertices
with m = n − 1 positive integer edge weights w = (w1, . . . , wm) ∈ Zm ≥1. Set S := ∑m i=1 wi and
P := ∏m i=1 wi.
3

(i) Exact arrow congruence and Bapat–Kirkland–Neumann determinant: By Theorem 2.1,
D(T, w) ∼=Z Atree(w) :=


0 w1 · · · wm
w1 −2w1 · · · 0
... ... . . . ...
wm 0 · · · −2wm

 , det D(T, w) = (−1)m2m−1SP.
(2)
(ii) Uniform weights (wi = w for all i): SNF(D(T, w1)) = (w2, (2w)n−3, 2w(n − 1)) (recovering
Hou–Woo [7] at w = 1).
(iii) Pairwise-coprime odd weights (m ≥ 3, wi odd, gcd(wi, wj ) = 1 for i ⁄= j): With g := gcd(P, S),
SNF
(
D(T, w)
)
=
(
12, 2m−3, 2g, 2SP g ) . (3)
Proof. (i) Every block of (T, w) is a single weighted edge K(wi) 2 with dBi = (wi) and ~D(Bi, vi) =
(−2wi), so (1) directly yields D(T, w) ∼=Z Atree(w). Applying the rational Schur complement of
−2 diag(w1, . . . , wm) gives
det Atree(w) =
( m∏
i=1
(−2wi)
)(
0 −
m∑
i=1
w2 i
−2wi
)
= (−1)m2m−1SP,
giving a two-line proof of [1].
(ii) Factoring w from Atree(w1) reduces to w = 1. In Atree(1), subtract row 2 from rows 3, . . . , n
and col 2 from cols 3, . . . , n, then pivot on (1, 2) = 1 and (2, 1) = 1: this decouples I2 and leaves
−2(Im−1 + Jm−1) on rows/cols 3 . . . n, whose SNF is (2m−2, 2m) = (2n−3, 2(n − 1)).
(iii) Let M := Atree(w) (n = m + 1 ≥ 4) with pairwise-coprime odd weights w1, . . . , wm. We
determine the exact r-primary SNF of M at every prime r [8]:
• At r = 2: Every wi is odd, hence a unit in Z(2). Scaling row i + 1 by w−1 i ∈ Z× (2) (1 ≤ i ≤ m)
transforms M over Z(2) into 

0 w1 · · · wm
1 −2 · · · 0
... ... . . . ...
1 0 · · · −2

 .
Subtracting row 2 from rows 3, . . . , n and pivoting on (2, 1) = 1 decouples I1 and leaves on
rows {1, 3, . . . , n} and cols {2, . . . , n} a matrix whose row 1 is (w1, . . . , wm) (with w1 ∈ Z× (2))
and whose remaining m − 1 rows are (2, 0, . . . , −2, . . . , 0) (all divisible by 2). Pivoting on
(1, 2) = w1 ∈ Z× (2) decouples a second unit I1 and leaves −2 ( Im−1 + w−1 1 1m−1(w2, . . . , wm) ) ,
an (m − 1) × (m − 1) matrix of determinant ±2m−1S/w1. Factoring out −2 leaves Im−1 +
w−1 1 1m−1(w2, . . . , wm), a rank-1 update of Im−1 with determinant 1 + w−1 1 ∑m i=2 wi = w−1 1 S.
Subtracting row 1 from rows 2, . . . , m − 1 in this rank-1 update decouples Im−2 and leaves a
single entry of 2-adic valuation v2(S), so its 2-primary SNF is (1m−2, 2v2(S)). Multiplying back
by 2 yields SNFZ(2) (M ) = (12, 2m−2, 2 · 2v2(S)).
• At any odd prime r: Then 2 ∈ Z× (r). Because w1, . . . , wm are pairwise coprime, r divides at most
one weight wk. If r ∤ P , then −2 diag(w1, . . . , wm) ∈ GLm(Z(r)), decoupling Im and leaving the
Schur complement 1 2 S of r-valuation vr(S), so SNFZ(r) (M ) = (1m, rvr (S)). If r | wk (for a unique
k, so r ∤ wj for all j ⁄= k), every −2wj (j ⁄= k) is a unit in Z(r) and decouples Im−1, leaving the
exact 2 × 2 Schur-complement core on {0, k}:
Ck =
( 1
2
∑
j̸=k wj wk
wk −2wk
)
=
( 1
2 (S − wk) wk
wk −2wk
)
.
4

(1,3,5) (3,5,7) (3,5,7,11) (1,3,5,7,11) (5,7,11,13)(3,5,7,11,13)
0
1
2
3
4
5
6
log10  invariant factor
g=3
g=15
g=1
g=3
g=1
g=39
(a) Pairwise-Coprime Odd Weighted Trees (Thm. 3.1)
log10 (2g) where g = gcd(P, S)
log10 (2SP/g)
K3, K4, K2, K3 K4, C5, K3 C3, C4, C5 (wt) Q3, K3, K2 Tree (3, 5, 7, 11) C4, C6, C4
0
1
2
3
4
5
log10 (max si(D(G)))
rank=9/9
rank=10/10
rank=9/10
rank=7/11
rank=5/5
rank=8/12
(b) Exact GLN(ℤ) Topology Invariance (4 Topologies Each)
Figure 1: (a) Exact pairwise-coprime odd weighted-tree law SNF(D(T, w)) = (12, 2m−3, 2g, 2SP/g)
across six weight tuples (Theorem 3.1). (b) Complete GLN (Z) topology invariance verified across
four distinct block-cut tree topologies per multiset in Suite 1 (Theorem 2.1).
Here det Ck = −wkS, and the gcd of the entries of Ck over Z(r) is gcdZ(r) (S − wk, wk) =
gcdZ(r) (S, wk) = rmin(vr (S),vr (wk )) = rvr (g)! Hence SNFZ(r) (Ck) = (rvr (g), rvr (wk S)−vr (g)), giving
SNFZ(r) (M ) = (1m−1, rvr (g), rvr (SP/g)).
Recombining all primes r yields (12, 2m−3, 2g, 2SP/g) (note g is odd since P is odd, so v2(2g) = 1
and v2(2SP/g) = 1 + v2(S)), proving (3) (Figure 1).
4 Unified Scalar-Arrow Reduction for Cliques and Odd Cycles
We next uncover an exact integral congruence reducing the Gromov-product block of every odd cycle
C2k+1 to the negated Cartan tridiagonal matrix − tridiag(1, 2, 1), enabling a unified (b + 1) × (b + 1)
scalar-arrow collapse for arbitrary mixed clique-and-odd-cycle block-cut graphs.
Lemma 4.1 (First-Difference Cartan Congruence for Odd Cycles). For any odd cycle C2k+1 (k ≥ 1)
with vertices 0, 1, . . . , 2k rooted at 0, let E ∈ GL2k(Z) be the unit first-difference matrix mapping
row i ↦→ row i − row (i − 1) for 2 ≤ i ≤ k and row i ↦→ row i − row (i + 1) for k + 1 ≤ i ≤ 2k − 1
(leaving rows 1 and 2k unchanged), and let Π ∈ GL2k(Z) permute indices into the interleaved order
(1, k + 1, 2, k + 2, . . . , k, 2k). Then with Uk := ΠE ∈ GL2k(Z) (| det Uk| = 1),
Uk dC2k+1 = 12k, Uk ~D(C2k+1, 0) U T k = − tridiag(1, 2, 1) ∈ Z2k×2k. (4)
Moreover, the bordered block
(
0 dT C2k+1
dC2k+1 ~D(C2k+1,0)
)
reduces over Z (keeping the (1, 1) root entry un-
touched) to I2k−1 plus the 2 × 2 scalar-arrow coupling
(
0 k(k+1)
1 −(2k+1)
)
.
Proof. In C2k+1, d(0, i) = i for 1 ≤ i ≤ k and d(0, i) = 2k + 1 − i for k + 1 ≤ i ≤ 2k, so
EdC2k+1 = 12k and hence UkdC2k+1 = 12k. For the Gromov matrix G = ~D(C2k+1, 0) and any upper-
arc row 1 ≤ r ≤ k, let δr(y) := d(r, y)−d(r −1, y) for 1 ≤ y ≤ 2k. Direct shortest-path evaluation on
C2k+1 gives δr(y) = +1 for y ∈ {1, . . . , r − 1} ∪ {r + k + 1, . . . , 2k}, δr(y) = 0 at the unique antipodal
vertex y = r + k, and δr(y) = −1 for y ∈ {r, . . . , r + k − 1}. Hence (EG)r,y = δr(y) − 1 equals 0 for
y ∈ {1, . . . , r − 1} ∪ {r + k + 1, . . . , 2k}, −1 at y = r + k, and −2 for y ∈ {r, . . . , r + k − 1}. Applying
ET on columns computes (EGET )r,c = (EG)r,c − (EG)r,c−1 for upper-arc columns 1 ≤ c ≤ k (with
column 0 taken as 0) and (EGET )r,j = (EG)r,j − (EG)r,j+1 for lower-arc columns k + 1 ≤ j ≤ 2k
(with column 2k + 1 taken as 0). Because c ≤ k < r + k, the upper-upper entry equals −2 at c = r
5

and 0 for c ⁄= r; in the upper-lower block (k + 1 ≤ j ≤ 2k), the only nonzero differences occur at
j = r + k (giving (−1) − 0 = −1) and, whenever r ≥ 2, at j = r + k − 1 (giving (−2) − (−1) = −1).
Because the cycle reflection i ↔ 2k + 1 − i swaps upper-arc indices {1, . . . , k} with lower-arc indices
{2k, . . . , k + 1} while commuting with E, the lower-lower block of the symmetric matrix EGET is
likewise −2Ik. Under the interleaved permutation Π placing upper vertex r at position 2r − 1 and
lower vertex r + k at position 2r, every off-diagonal −1 links position 2r − 1 to 2r (and, for r ≥ 2,
to 2r − 2), proving UkGU T k = − tridiag(1, 2, 1) in (4).
Now let T + k := tridiag(1, 2, 1) ∈ Z2k×2k and consider ( 0 1T 2k 12k −T + k ) . Define the integer vector
y ∈ Z2k by y2t−1 = k + 1 − t and y2t = t for 1 ≤ t ≤ k. Direct substitution checks (T + k y)1 = 2k + 1,
(T + k y)2k = 1 + 2k = 2k + 1, (T + k y)2t−1 = (t − 1) + 2(k + 1 − t) + t = 2k + 1, and (T + k y)2t =
(k + 1 − t) + 2t + (k − t) = 2k + 1, so T + k y = (2k + 1)12k with 1T 2ky = ∑k t=1((k + 1 − t) + t) = k(k + 1).
Because det T + k = 2k + 1, the sublattice (−T + k )Z2k ⊂ Z2k has index 2k + 1. Since T + k is symmetric,
yT (−T + k ) = −(2k + 1)1T 2k ≡ 0T (mod 2k + 1), while y2 = 1 implies that x ↦→ yT x (mod 2k + 1)
maps Z2k onto Z/(2k + 1)Z; comparing indices yields the exact characterization (−T + k )Z2k = {x ∈
Z2k : yT x ≡ 0 (mod 2k + 1)}. Now define w := −4y + (2k + 1)2e2 ∈ Z2k. Then wT 12k =
−4k(k + 1) + (2k + 1)2 = 1 identically over Z, and since gcd(−4, 2k + 1) = 1, wT x ≡ −4yT x ≡ 0
(mod 2k + 1) ⇐⇒ x ∈ (−T + k )Z2k. Because wT 12k = 1, we have the unimodular direct-sum
splitting Z2k = ker(wT ) ⊕ Z12k. Choosing any Z-basis b1, . . . , b2k−1 of ker(wT ), setting M := [b1 |
· · · | b2k−1 | 12k] ∈ GL2k(Z), and defining L := M −1 ∈ GL2k(Z) gives simultaneously L12k = e2k
and eT 2kL = wT (since wT M = eT 2k). Consequently, z ∈ L(−T + k )Z2k ⇐⇒ M z ∈ (−T + k )Z2k ⇐⇒
wT (M z) ≡ 0 (mod 2k + 1) ⇐⇒ z2k ≡ 0 (mod 2k + 1), so L(−T + k )Z2k = Z2k−1 ⊕ (2k + 1)Z
identically. Hence there exists a unique R ∈ GL2k(Z) such that L(−T + k )R = I2k−1 ⊕ (−(2k + 1));
because L(−T + k )y = −(2k + 1)L12k = −(2k + 1)e2k = L(−T + k )(Re2k) and L(−T + k ) is injective,
Re2k = y, so 1T 2kR = (uT , 1T 2ky) = (uT , k(k + 1)) for some u ∈ Z2k−1. Multiplying ( 0 1T 2k 12k −T + k ) on
the left by diag(1, L) and on the right by diag(1, R) yields


0 uT k(k + 1)
0 I2k−1 0
1 0 −(2k + 1)

 .
Subtracting uT times block-row 2 from row 1 clears uT without modifying the (1, 1) root entry 0 or
the (1, 3) entry k(k + 1), decoupling I2k−1 and leaving
(
0 k(k+1)
1 −(2k+1)
)
.
Theorem 4.2 (Unified Mixed Clique/Odd-Cycle Scalar-Arrow Collapse). Let G be any unweighted
block-cut graph whose b ≥ 1 blocks B1, . . . , Bb are cliques Kri (ri ≥ 2) and odd cycles C2ki+1 (ki ≥ 1),
glued in any block-cut tree topology. Define for each block i the pair (αi, βi) by
(αi, βi) :=
{
(ri − 1, ri), if Bi = Kri ,
(ki(ki + 1), 2ki + 1), if Bi = C2ki+1.
(i) Exact scalar-arrow reduction: With U0 := ∑b i=1(|V (Bi)| − 2),
D(G) ∼Z IU0 ⊕


0 α1 α2 · · · αb
1 −β1 0 · · · 0
1 0 −β2 · · · 0
... ... ... . . . ...
1 0 0 · · · −βb

 . (5)
(ii) Uniform clique-block graphs (Bi = Kr, r ≥ 2, b ≥ 2, recovering [3]):
SNF
(
D(B(K(b) r )) ) = ( 1b(r−2)+2, rb−2, b(r − 1)r ) . (6)
6

2 3 4 5 6
Number of clique blocks b
0
20
40
60
80
100
120Largest invariant factor
(a) Uniform Clique-Block Top Invariant Factor b(r − 1)r
B(K(b) 2 ) : b(r − 1)r
B(K(b) 3 ) : b(r − 1)r
B(K(b) 4 ) : b(r − 1)r
B(K(b) 5 ) : b(r − 1)r
2 3 4 5 6
Number of odd-cycle blocks b
0
100
200
300
400
500Largest invariant factor
(b) Uniform Odd-Cycle Cactus Top Factor bk(k + 1)(2k + 1)
C(C(b) 3 ) : 6b
C(C(b) 5 ) : 30b
C(C(b) 7 ) : 84b
Figure 2: Exact top invariant factors from Theorem 4.2: (a) uniform clique-block graphs B(K(b) r )
(b(r − 1)r); (b) uniform odd-cycle cacti C(C(b) 2k+1) (bk(k + 1)(2k + 1)).
(iii) Uniform odd-cycle cacti (Bi = C2k+1, k ≥ 1, b ≥ 2):
SNF
(
D(C(C(b) 2k+1)) ) = ( 1b(2k−1)+2, (2k + 1)b−2, bk(k + 1)(2k + 1) ) . (7)
Proof. (i) Apply Theorem 2.1 to D(G). On each clique block Kri ( ~D = −(Iri−1 + Jri−1), d = 1ri−1),
subtracting row 1 from rows 2, . . . , ri − 1 and adding cols 2, . . . , ri − 1 to col 1 produces a −Iri−2
block on rows/cols 2 . . . ri − 1 (with zero entries in the root column below row 1), leaving 1’s in
the root row and −1’s in row 1; adding rows 2, . . . , ri − 1 to the root row and subtracting them
from row 1 clears those remaining entries (without modifying the root (0, 0) entry), decoupling Iri−2
and leaving coupling (αi, βi) = (ri − 1, ri) with left column e1. On each odd-cycle block C2ki+1,
Lemma 4.1 decouples I2ki−1 = I|V (Bi)|−2 and leaves coupling (αi, βi) = (ki(ki + 1), 2ki + 1) with
left column e1 (again without touching the root entry). Applying these independent block-diagonal
reductions simultaneously yields (5).
(ii)–(iii) When all b ≥ 2 blocks have identical parameters (α, β) with gcd(α, β) = 1 (indeed
gcd(r − 1, r) = 1 for cliques, and gcd(k(k + 1), 2k + 1) = 1 for odd cycles because 2k + 1 is odd and
gcd(k, 2k + 1) = gcd(k + 1, 2k + 1) = 1!), consider the (b + 1) × (b + 1) scalar arrow matrix A with
top row (0, α, . . . , α), left column (0, 1, . . . , 1)T , and diagonal (0, −β, . . . , −β). Subtracting row 2
from rows 3, . . . , b + 1 and pivoting on (2, 1) = 1 decouples I1 and leaves on rows {1, 3, . . . , b + 1}
and cols {2, . . . , b + 1}: 

α α · · · α
β −β · · · 0
... ... . . . ...
β 0 · · · −β

 .
Adding cols 2, . . . , b to col 1 turns this into


bα α ··· α
0 −β ··· 0
... ... ... ...
0 0 ··· −β

. Because gcd(α, β) = 1, row 1 and
row 2 combine via Bézout’s identity on col 2 (α and −β) to decouple a second unit I1, turning
the surviving (b − 1) × (b − 1) block into diag(bαβ, −β, . . . , −β) (specifically, SNF = (βb−2, bαβ)).
Adding IU0 and I2 yields (6) and (7) (Figure 2).
5 Universal Bipartite Cactus Collapse to Trees
Remarkably, whereas odd-cycle cacti are always nonsingular, every bipartite cactus (every block is
an even cycle C2ki , ki ≥ 2, or a bridge C2 := K2, ki = 1) collapses integrally to the distance matrix
7

(4,4) (4,6) (6,6) (4,4,6) (2,4,6) (2,2,4,4) (6,8) (4,4,4,4)
0
2
4
6
8
10
12
Total vertex order N = 1 + 2K − b
(a) Exact Rank/Nullity Split of Bipartite Cacti (Thm. 5.1)
Rank = 1 + K (tree T1 + K)
Nullity = ∑(ki − 1)
(4,4) (4,6) (6,6) (4,4,6) (2,4,6) (2,2,4,4) (6,8) (4,4,4,4)
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0
Largest nonzero invariant factor 2K
2K=8
K=4
2K=10
K=5
2K=12
K=6
2K=14
K=7
2K=12
K=6
2K=12
K=6
2K=14
K=7
2K=16
K=8
(b) Partition-Invariant Top Factor 2K (K = ∑ki)
Figure 3: Exact bipartite cactus collapse across Suite 4 (Theorem 5.1): (a) rank 1 + K versus nullity
K − b = ∑(ki − 1); (b) partition-invariant top factor 2K.
of a single unweighted tree plus zero rows!
Theorem 5.1 (Universal Bipartite Cactus Collapse). Let G be any unweighted bipartite cactus on
N = 1 + ∑b i=1(2ki − 1) vertices whose b ≥ 1 blocks are even cycles C2ki (ki ≥ 2) and bridges K2
(ki = 1), glued in any block-cut tree topology. Set K := ∑b i=1 ki (the total half-perimeter) and
assume K ≥ 2. Then over Z,
D(G) ∼Z D(T1+K ) ⊕ 0K−b, SNF
(
D(G)
)
=
(
12, 2K−2, 2K, 0 ∑b i=1(ki−1) ) , (8)
where T1+K is any unweighted tree on 1 + K vertices. In particular, SNF(D(G)) depends only on
K and the nullity K − b = ∑b i=1(ki − 1), completely independent of both the block-cut tree topology
and how K is partitioned into even cycles and bridges.
Proof. Apply Theorem 2.1 to D(G). On each even cycle block C2k (k ≥ 2) with vertices 0, 1, . . . , 2k−
1 rooted at 0, every antipodal pair (i, k + i) (1 ≤ i ≤ k − 1) satisfies d(x, i) + d(x, k + i) = k =
d(x, 0)+d(x, k) for every vertex x ∈ C2k, and in particular d(0, i)+d(0, k+i) = i+(k−i) = k = d(0, k).
Therefore, in the local Gromov block ~D(C2k, 0) and coupling vector dC2k , for every i ∈ {1, . . . , k −1}:
(dC2k )i + (dC2k )k+i − (dC2k )k = i + (k − i) − k = 0,
~Di,x + ~Dk+i,x − ~Dk,x = ( d(x, i) + d(x, k + i) − d(x, k) − d(x, 0) ) − ( d(0, i) + d(0, k + i) − d(0, k) ) = 0.
Hence, adding row i and subtracting row k from row k + i (and symmetrically on columns) for each
i = 1, . . . , k − 1 clears rows and columns {k + 1, . . . , 2k − 1} identically to zero (decoupling 0k−1)
without altering the submatrix on {0, 1, . . . , k}! On {0, 1, . . . , k}, the shortest-path distances in C2k
coincide identically with the distances along the path Pk+1 of length k (dC2k (x, y) = |x − y| for all
0 ≤ x, y ≤ k). Thus the surviving k × k block ~D(C2k, 0)|{1,...,k} is identically ~D(Pk+1, 0), which by
Theorem 2.1 applied to the tree Pk+1 is GLk(Z)-congruent (fixing root 0) to k copies of (−2) with
coupling vector 1k! Doing this independently on every block B1, . . . , Bb decouples 0∑b i=1(ki−1) =
0K−b and leaves Atree(1K ) ∼=Z D(T1+K ). Applying Theorem 3.1(ii) at w = 1 proves (8) (Figure 3).
6 Exact Computational Verification and Concluding Remarks
All four theorems were verified in src/python/verify_f123_gromov_distance_snf.py (ast_floats=0,
ast_divs=0) across 164/164 exact integer assertions in five suites:
8

Table 1: Exact integral distance-matrix Smith normal forms verified in Suite 5 across Theorems 2.1–
5.1 (exponents denote invariant-factor multiplicities).
Weighted Block-Cut Graph Theorem Order N Exact SNF(D(G)) over Z
Weighted K3(1)–K4(2)–K2(3)–K3(5) [chain] Thm. 2.1 9 (16, 2, 30, 5040)
Q3(1) + K3(2) + K2(5) [chain] Thm. 2.1 11 (12, 24, 320, 04)
Weighted tree (3, 5, 7, 11) [g = 1] Thm. 3.1 5 (12, 22, 60060)
Weighted tree (1, 3, 5, 7, 11) [g = 3] Thm. 3.1 6 (12, 22, 6, 20790)
Uniform block graph B(K (3) 4 ) Thm. 4.2 10 (18, 4, 36)
Uniform odd cactus C(C (3) 5 ) Thm. 4.2 13 (111, 5, 90)
Mixed K4 + C5 + K3 [chain] Thm. 4.2 10 (19, 157)
Even cactus C(C4, C6) [K = 5] Thm. 5.1 9 (12, 23, 10, 03)
Even cactus C(C4, C4, C6) [K = 7] Thm. 5.1 12 (12, 25, 14, 04)
Bipartite cactus C(K2, C4, C6) [K = 6] Thm. 5.1 10 (12, 24, 12, 03)
• Suite 1 (60 assertions): Explicit congruence P D(G)P T = BlockArrow and Bareiss det P = 1
checks across six diverse weighted block multisets (including cliques, cycles, weighted trees,
and the 3-cube Q3) and four distinct block-cut tree topologies (star, chain_last, chain_mid,
branch), confirming Corollary 2.2.
• Suite 2 (32 assertions): Uniform weighted trees (n ∈ {4..7}, w ∈ {1, 3, 5}; 12 assertions) and
pairwise-coprime odd weighted trees (3) together with exact Bareiss determinant checks across
ten weight tuples (20 assertions).
• Suite 3 (42 assertions): Explicit first-difference Cartan congruence Uk ~D(C2k+1, 0)U T k = − tridiag(1, 2, 1)
with | det Uk| = 1 and Ukd = 12k for k ∈ {1..5} (15 assertions), unified mixed clique/odd-cycle
scalar-arrow checks across seven families (7 assertions), and closed-form uniform clique-block
and uniform odd-cycle cactus checks (20 assertions).
• Suite 4 (20 assertions): Bipartite cactus collapse (8) verified across ten even-cycle/bridge mul-
tisets in both star and chain_mid topologies.
• Suite 5 (10 assertions): Exact SNF-equality verification for all ten showcase instances in Table 1.
Open problems. Classifying the exact integral SNF of weighted trees with arbitrary (non-coprime)
integer weights, extending Lemma 4.1 to block-cut graphs containing complete bipartite blocks Kp,q
or Johnson/Hamming blocks, and determining when the distance Laplacian DL(G) = Tr(G)−D(G)
inherits analogous block-cut topology invariance remain open directions.
Reproducibility and AI Assistance Disclosure. All Python scripts, Lean 4.36.0 source, exact
verification JSON, and figure generators are bundled with this record under open licenses (CC-
BY-4.0 / CC0-1.0 / MIT). Research workflow, symbolic prototyping, Python verification, Lean 4
formalization, and manuscript drafting were assisted by Google Antigravity; all proofs, theorems,
and computational certificates were audited by the author.
References
[1] Ravindra B. Bapat, Stephen J. Kirkland, and Michael Neumann. On distance matrices and
Laplacians. Linear Algebra and its Applications, 401:193–209, 2005.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Jing Chen and Yaoping Hou. Smith normal form of distance matrix of block graphs. Annals of
Applied Mathematics, 32(1):20–29, 2016.
9

[4] Ronald L. Graham, Alan J. Hoffman, and Haruo Hosoya. On the distance matrix of a directed
graph. Journal of Graph Theory, 1(1):85–88, 1977.
[5] Ronald L. Graham and László Lovász. Distance matrix polynomials of trees. Advances in
Mathematics, 29(1):60–88, 1978.
[6] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching. The
Bell System Technical Journal, 50(8):2495–2519, 1971.
[7] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[8] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
10
