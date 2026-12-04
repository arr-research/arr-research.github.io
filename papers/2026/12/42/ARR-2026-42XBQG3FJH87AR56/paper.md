# Universal Integral Smith Normal Forms of Combinatorial Hodge Laplacians on Cubical Complexes: Exact Kunneth Splitting, Up/Down Gram-Duality Reciprocity, Hypercube Layer Laws, and Discrete Torus Invariance

- **AIRR ID:** `ARR-2026-42XBQG3FJH87AR56` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish an exact integral Smith normal form (SNF) theory over Z for the combinatorial Hodge Laplacians L_k(X) = d_k^T d_k + d_{k+1} d_{k+1}^T, up-Laplacians L_k^{up}(X), and down-Laplacians L_k^{down}(X) of finite cubical cell complexes X. First, by exact alternating-sign cancellation (-1)^{p-1} + (-1)^p = 0 of mixed cellular cross-terms, we prove an exact integral Cubical Hodge Kunneth Splitting L_k(X x Y) = (+) _{p+q=k} (L_p(X) (x) I_{f_q(Y)} + I_{f_p(X)} (x) L_q(Y)) over Z; specializing to the d-dimensional cubical hypercube Q_d = [0,1]^d yields L_k(Q_d) = (L(Q_{d-k}) + 2k I)^{(+) C(d,k)} together with the explicit unimodular recursion L(Q_{r+1}) + cI ~_Z I_{2^r} (+) (L(Q_r)+cI)(L(Q_r)+(c+2)I). Second, we prove a general Integral Up/Down Gram-Duality Theorem for arbitrary torsion-free boundary matrices d_k = U_1 V_1 (SNF(d_k) = (1^r, 0)): although L_{k-1}^{up} and L_k^{down} are isospectral over R, over Z they are unimodularly equivalent to V_1 V_1^T (+) 0 and U_1^T U_1 (+) 0, governed by the exact Spectral-Torsion Reciprocity Law |Tors(coker L_{k-1}^{up})| * |Tors(coker L_k^{down})| = prod_{lambda>0} lambda(L_k^{down}); for every connected graph G on n vertices and m edges this yields SNF(L_1^{down}(G)) = (1^{n-2}, n, 0^{m-n+1}). Third, we derive completely gcd-free closed-form SNFs for the top three hypercube Hodge layers L_d(Q_d), L_{d-1}(Q_d), L_{d-2}(Q_d) and prove SNF(L_{d-1}(dQ_d)) = SNF(L_{d-1}^{down}(Q_d)) = (1^{d-1}, d-1, 4(d-1), (4d(d-1))^{d-2}, 0) for all d >= 2. Fourth, we prove SNF(L_1(P_m)) = (1^{m-2}, m) and exact d-Torus Hodge Invariance L_k(C_{m_1} x ... x C_{m_d}) = L(C_{m_1} [] ... [] C_{m_d})^{(+) C(d,k)}. Verified on 117 exact zero-float integer assertions and 15 constructive lemmas in standalone Lean 4.36.0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of
Combinatorial Hodge Laplacians on Cubical
Complexes: Exact Künneth Splitting, Up/Down
Gram-Duality Reciprocity, Hypercube Layer Laws, and
Discrete Torus Invariance
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish an exact integral Smith normal form (SNF) theory over Z for the combinatorial
Hodge Laplacians Lk(X) = ∂T k ∂k + ∂k+1∂T k+1, up-Laplacians Lup k (X) = ∂k+1∂T k+1, and down-
Laplacians Ldown k (X) = ∂T k ∂k of finite cubical cell complexes X. First, by exact alternating-
sign cancellation (−1)p−1 + (−1)p = 0 of mixed cellular boundary/coboundary cross-terms, we
prove an exact integral Cubical Hodge Künneth Splitting Lk(X × Y ) = ⨁ p+q=k(Lp(X) ⊗
Ifq (Y ) + Ifp (X) ⊗ Lq (Y )) over Z; specializing to the d-dimensional cubical hypercube Qd = [0, 1]d
yields Lk(Qd) = (L(Qd−k) + 2kI2d−k )⊕(d k) together with the explicit unimodular recursion
L(Qr+1)+cI ∼Z I2r ⊕(L(Qr )+cI)(L(Qr )+(c+2)I) (Theorem 2.1). Second, we prove a general In-
tegral Up/Down Gram-Duality Theorem for arbitrary torsion-free boundary matrices ∂k = U1V1
(SNF(∂k) = (1r , 0)): although Lup k−1 and Ldown k are isospectral over R, over Z they are unimodu-
larly equivalent to the distinct row- and column-space Gram matrices V1V T 1 ⊕0 and U T 1 U1⊕0, gov-
erned by the exact Spectral-Torsion Reciprocity Law | Tors(coker Lup k−1)| · | Tors(coker Ldown k )| =∏
λ>0 λ(Ldown k ) (Theorem 3.1); for every connected graph G on n vertices and m edges, this gives
the graph-independent law SNF(Ldown 1 (G)) = (1n−2, n, 0m−n+1) (Corollary 3.2). Third, we de-
rive completely gcd-free closed-form SNFs for the top three hypercube Hodge layers Ld(Qd) =
(2d), Ld−1(Qd) ∼Z (1d, (4d(d − 1))d), and Ld−2(Qd) ∼Z (12, 4(d − 1), 4(d − 2)(d − 1)d)⊕(d 2)
(d ≥ 2), and via cellular Poincaré duality on the cubical boundary sphere ∂Qd ∼= Sd−1 prove
SNF(Ld−1(∂Qd)) = SNF(Ldown d−1 (Qd)) = (1d−1, d − 1, 4(d − 1), (4d(d − 1))d−2, 0) (Theorem 4.1).
Fourth, we prove exact 1D Dirichlet path laws SNF(L1(Pm)) = (1m−2, m) and exact d-Torus
Hodge Invariance Lk(Cm1 × · · · × Cmd ) = L(Cm1 □ · · · □Cmd )⊕(d k) for all d ≥ 1 and 0 ≤ k ≤ d
(Theorem 5.1). Verified on 117 exact zero-float integer assertions and supported by 15 construc-
tive scalar/combinatorial lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let X be a finite cubical cell complex [5] with fk(X) elementary k-cubes (k ≥ 0), free abelian chain
groups Ck(X; Z) ∼= Zfk (X), and integer cellular boundary matrices ∂k : Ck(X; Z) → Ck−1(X; Z)
satisfying ∂k−1∂k = 0. Following Eckmann [3] and Horak and Jost [4], the k-th combinatorial Hodge
Laplacian on X decomposes into its down- and up-components:
Lk(X) = Ldown k (X) + Lup k (X), Ldown k (X) := ∂T k ∂k, Lup k (X) := ∂k+1∂T k+1.
For any integer matrix M ∈ ZN ×N , its Smith normal form SNF(M ) = diag(s1, . . . , sr, 0, . . . , 0) over
Z (si > 0, si | si+1) is unique up to unimodular equivalence M ∼Z N (P M Q = N with P, Q ∈
1
AIRR.SCIENCE  ·  ARR-2026-42XBQG3FJH87AR56 v1  [math.CO]  4 Dec 2026

GLN (Z)) [7]. At k = 0, L0(X) = Lup 0 (X) = L(X (1)) is the classical graph Laplacian of the 1-skeleton,
whose cokernel torsion is the critical group K(X (1)) [6]; in higher dimensions, Tors(cokerZ Lup k (X))
is the higher-dimensional critical (sandpile) group of Duval, Klivans, and Martin [2].
Relation to prior work and main contributions. On the d-dimensional hypercube graph
Qd, Bai [1] determined the odd-prime components of the 0-dimensional critical group K(Qd) =
Tors(coker L(Qd)) (while the 2-Sylow structure has been a celebrated open challenge in algebraic
combinatorics). On simplicial complexes, Duval, Klivans, and Martin [2] established simplicial
matrix-tree theorems and critical groups of simplex skeletons, and Horak and Jost [4] analyzed
real spectra of simplicial Hodge Laplacians. By contrast, the integral Smith normal form theory
of cubical Hodge Laplacians across all cell dimensions 0 ≤ k ≤ d—especially the non-isospectral
integral divergence between Lup k−1 and Ldown k , exact higher-dimensional hypercube layer SNFs, cu-
bical boundary spheres ∂Qd, and discrete cubical d-tori—has not been systematically developed in
operator form. We establish four exact theorems over Z:
1. Theorem 2.1 (Integral Cubical Hodge Künneth Splitting): Exact block-diagonal matrix
equality for Lk(X × Y ), exact hypercube shift reduction Lk(Qd) = (L(Qd−k) + 2kI)⊕(d k), and
an explicit unimodular recursion stepping r → r + 1.
2. Theorem 3.1 (Up/Down Integral Gram-Duality & Reciprocity): Explains why Lup k−1 =
∂k∂T k and Ldown k = ∂T k ∂k have wildly different integral SNFs despite identical real nonzero spec-
tra, proves their exact reciprocity product law, and derives the universal graph law SNF(Ldown 1 (G)) =
(1n−2, n, 0m−n+1) (Corollary 3.2).
3. Theorem 4.1 (Closed-Form Hypercube Layers & Boundary Spheres): Proves com-
pletely gcd-free closed-form SNFs for Ld(Qd), Ld−1(Qd), Ld−2(Qd), and the boundary sphere
Ld−1(∂Qd) = Ldown d−1 (Qd) for all d ≥ 2.
4. Theorem 5.1 (Cubical Grids and d-Torus Hodge Invariance): Proves SNF(L1(Pm)) =
(1m−2, m) and exact block-diagonal invariance Lk(Td) = L(Td)⊕(d k) for every discrete d-torus
Td = Cm1 × · · · × Cmd .
Honest Verification Scope. We separate three verification layers explicitly: (a) Analytical proofs
in Sections 2–5 prove Theorems 2.1–5.1 and Corollary 3.2 over Z for all stated cubical complexes and
dimensions; (b) Exact zero-float Python verification (src/python/verify_f119_cubical_hodge.py,
self-AST-audited with ast_floats=0 and ast_divs=0) independently verifies 117 exact integer as-
sertions across five suites—including literal Künneth matrix equality, explicit unimodular P M Q =
R and Bareiss | det P | = | det Q| = 1 checks for the hypercube recursion, explicit Gram fac-
torizations ∂k = U1V1 and reciprocity checks on Q2, Q3, P3 × P3, C3 × C3, closed-form hyper-
cube/sphere/path/torus SNFs, and all ten rows of Table 1—serialized to data/f119_exact_verification.json;
and (c) Auxiliary Lean 4.36.0 formalization (src/lean/CubicalHodgeSNFCore.lean, standalone
Mathlib-free, compiled under -DwarningAsError=true with zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool) formally proves 15 constructive Nat/Int sign-cancellation, binomial,
determinant, Euler-characteristic, and divisibility-chain lemmas supporting Theorems 2.1–5.1. The
Lean file certifies only these 15 scalar and combinatorial identities; chain-complex constructions,
Gram factorizations, and Euclidean SNFs are proved analytically and checked computationally in
Python, not formalized in Lean.
2 Integral Cubical Hodge Künneth Splitting and Hypercube Re-
cursion
Theorem 2.1 (Integral Cubical Hodge Künneth Splitting and Hypercube Shift Law). (i) Exact In-
tegral Künneth Splitting: Let X and Y be finite cubical complexes equipped with the standard
2

cellular product chain complex Ck(X × Y ; Z) = ⨁ p+q=k Cp(X; Z) ⊗ Cq(Y ; Z) and boundary
∂⊗(x ⊗ y) = (∂X x) ⊗ y + (−1)px ⊗ (∂Y y) for x ∈ Cp(X). Ordering k-cells by (p, q)-blocks, the
k-th cubical Hodge Laplacian satisfies the exact integral block-diagonal equality
Lk(X × Y ) =
⨁
p+q=k
(
Lp(X) ⊗ Ifq (Y ) + Ifp(X) ⊗ Lq(Y )
)
(∀ k ≥ 0). (1)
(ii) Hypercube Hodge Shift Law: For the d-dimensional cubical hypercube Qd = [0, 1]d (d ≥ 1) and
every 0 ≤ k ≤ d, up to k-cell block ordering,
Lk(Qd) =
(
L(Qd−k) + 2k I2d−k
)⊕(d k) . (2)
(iii) Recursive Shifted-Hypercube Unimodular Collapse: For every r ≥ 0 and every c ∈ Z,
L(Qr+1) + cI2r+1 ∼Z I2r ⊕ ( L(Qr) + cI2r )( L(Qr) + (c + 2)I2r ) . (3)
Proof. (i) Restrict the boundary ∂⊗ k and coboundary (∂⊗ k+1)T to the (p, q) summand (p + q = k):
∂⊗ k ⏐⏐ (p,q) = ∂X p ⊗ Ifq (Y ) + (−1)pIfp(X) ⊗ ∂Y q ,
(∂⊗ k+1)T ⏐⏐ (p,q) = (∂X p+1)T ⊗ Ifq (Y ) + (−1)pIfp(X) ⊗ (∂Y q+1)T .
Computing the diagonal (p, q) → (p, q) block of Lk(X × Y ) = (∂⊗ k )T ∂⊗ k + ∂⊗ k+1(∂⊗ k+1)T yields
(
(∂X p )T ∂X p +∂X p+1(∂X p+1)T ) ⊗Ifq (Y )+Ifp(X)⊗ ( (∂Y q )T ∂Y q +∂Y q+1(∂Y q+1)T ) = Lp(X)⊗Ifq (Y )+Ifp(X)⊗Lq(Y ).
For the off-diagonal block mapping (p, q) → (p − 1, q + 1), (∂⊗ k )T ∂⊗ k contributes (−1)p−1∂X p ⊗
(∂Y q+1)T (passing through (p − 1, q)), whereas ∂⊗ k+1(∂⊗ k+1)T contributes (−1)p∂X p ⊗ (∂Y q+1)T (pass-
ing through (p, q + 1)). Their sum vanishes identically over Z because (−1)p−1 + (−1)p = 0
(kunneth_cross_term_cancel); by symmetry, the (p, q) → (p + 1, q − 1) block also vanishes iden-
tically. All other off-diagonal blocks vanish by degree, proving (1).
(ii) For the 1-dimensional unit interval I = [0, 1] (f0 = 2, f1 = 1, ∂1 = (−1, 1)T ), L0(I) =( 1 −1
−1 1
)
= L(Q1) and L1(I) = (2) (1 × 1). Iterating (1) d times over Qd = I × · · · × I, each k-cell
block corresponds to a binary choice (p1, . . . , pd) ∈ {0, 1}d with ∑d j=1 pj = k ( (d k ) blocks in total).
The k coordinates with pj = 1 each contribute +2I, while the d − k coordinates with pj = 0 form
the Kronecker sum L(Q1) ⊕kron · · · ⊕kron L(Q1) = L(Qd−k), proving (2).
(iii) Set M := L(Qr) + (c + 1)I2r . Since L(Qr+1) = L(Q1) ⊗ I2r + I2 ⊗ L(Qr), we have L(Qr+1) +
cI2r+1 =
(
M −I2r
−I2r M
)
. Left-multiplying by P =
( I 0
M I
)
∈ GL2r+1 (Z) and right-multiplying by
Q =
( 0 I
I M
)
∈ GL2r+1 (Z) gives diag(−I2r , M 2 − I2r ). Because M 2 − I2r = (M − I2r )(M + I2r ) =
(L(Qr) + cI2r )(L(Qr) + (c + 2)I2r ) (hypercube_shift_step_id), this proves (3).
3 Universal Integral Gram-Duality and Up/Down Reciprocity
Over R, Lup k−1 = ∂k∂T k and Ldown k = ∂T k ∂k share the exact same nonzero eigenvalues. Over Z, however,
their Smith normal forms differ dramatically—for example, on the 3-cube Q3, SNF(Lup 1 (Q3)) =
(14, 6, 07) has torsion order 6, whereas SNF(Ldown 2 (Q3)) = (12, 2, 8, 24, 0) has torsion order 384.
Theorem 3.1 explains this phenomenon completely for arbitrary torsion-free boundary matrices.
Theorem 3.1 (Universal Integral Gram-Duality and Spectral-Torsion Reciprocity). Let B ∈ Zp×q
be any integer matrix of rank r ≥ 1 whose Smith normal form consists solely of units and zeros:
SNF(B) = (1r, 0, . . . , 0) (in particular, B = ∂k for any finite cell complex X whose integral homology
Hk−1(X; Z) is torsion-free). Choose U ∈ GLp(Z) and V ∈ GLq(Z) with U BV =
( Ir 0
0 0
)
, and write
B = U1V1 where U1 ∈ Zp×r consists of the first r columns of U −1 (a Z-basis of imZ(B)) and
V1 ∈ Zr×q consists of the first r rows of V −1 (a Z-basis of imZ(BT )). Then:
3

(i) Exact Integral Gram Equivalences:
U (BBT )U T = (V1V T 1 ) ⊕ 0p−r, V T (BT B)V = (U T 1 U1) ⊕ 0q−r. (4)
(ii) Exact Spectral-Torsion Reciprocity Law: Both Gcoim := V1V T 1 and Gim := U T 1 U1 are r × r
positive-definite integer Gram matrices satisfying
⏐⏐ Tors(cokerZ(BBT )) ⏐⏐ · ⏐⏐ Tors(cokerZ(BT B)) ⏐⏐ = det(V1V T 1 ) · det(U T 1 U1) = r∏
j=1
λj (BBT ), (5)
where λ1, . . . , λr > 0 are the nonzero eigenvalues of BBT (equivalently of BT B).
Proof. (i) From U BV =
( Ir 0
0 0
)
we have B = U −1( Ir 0 0 0 ) V −1 = U1V1, with U U1 = ( Ir 0 ) and
V1V =
(
Ir 0
)
. Direct matrix multiplication gives
U (BBT )U T = (U U1)(V1V T 1 )(U U1)T = (V1V T 1 ) ⊕ 0p−r,
V T (BT B)V = (V1V )T (U T 1 U1)(V1V ) = (U T 1 U1) ⊕ 0q−r,
proving (4). (ii) Since rank(U1) = rank(V1) = r, both Gram matrices Gcoim = V1V T 1 and Gim =
U T 1 U1 are symmetric positive definite, so | Tors(cokerZ(BBT ))| = det(V1V T 1 ) and | Tors(cokerZ(BT B))| =
det(U T 1 U1). Finally, the nonzero eigenvalues of BBT = U1(V1V T 1 )U T 1 coincide with the r eigenval-
ues of (U T 1 U1)(V1V T 1 ) (by cyclic invariance of characteristic polynomials), whose product equals
det(U T 1 U1) det(V1V T 1 ), proving (5).
Corollary 3.2 (Universal Graph Edge-Down Law and Top-Cell Hypercube Duality). (i) For ev-
ery finite connected simple graph G on n ≥ 2 vertices and m edges with oriented incidence
matrix ∂1 ∈ Zn×m, the edge-down Laplacian Ldown 1 (G) = ∂T 1 ∂1 has graph-independent Smith
normal form
SNF
(
Ldown 1 (G) ) = ( 1n−2, n, 0m−n+1) , (6)
and Theorem 3.1(ii) recovers Kirchhoff’s identity τ (G) · n = ∏n−1 j=1 λj (L(G)).
(ii) For every d-dimensional cubical hypercube Qd (d ≥ 1), the top boundary ∂d ∈ Z2d×1 has
SNF(Lup d−1(Qd)) = (1, 02d−1) and SNF(Ldown d (Qd)) = (2d).
Proof. (i) For any connected graph G on n vertices, ∂1 is totally unimodular of rank r = n − 1, so
SNF(∂1) = (1n−1, 0) and imZ(∂1) = {x ∈ Zn : ∑n i=1 xi = 0} (the root lattice An−1, independent
of E(G)). Taking the standard Z-basis uj = ej+1 − ej (1 ≤ j ≤ n − 1) as the columns of U1,
the Gram matrix U T 1 U1 is the (n − 1) × (n − 1) Cartan matrix tridiag(−1, 2, −1), whose well-
known SNF is (1n−2, n) (also proved directly in Theorem 5.1(i) below). Theorem 3.1(i) immediately
yields (6) (graph_edge_down_mult_sum), and since | Tors(coker L(G))| = τ (G), (5) yields τ (G)·n =∏n−1
j=1 λj (L(G)). (ii) The unique d-cell of Qd has 2d boundary (d − 1)-cells with signs ±1, so ∂d is a
2d × 1 column vector u ∈ {±1}2d. Thus U1 = u (U T 1 U1 = (2d)) and V1 = (1) (V1V T 1 = (1)), giving
SNF(Lup d−1(Qd)) = (1, 02d−1) (hypercube_top_up_mult_sum) and SNF(Ldown d (Qd)) = (2d).
4 Closed-Form Hypercube Hodge Layers and Cubical Boundary
Spheres
Theorem 4.1 (Closed-Form Top Three Hypercube Hodge Layers and Boundary Spheres). (i) Top
layer k = d (d ≥ 1): SNF(Ld(Qd)) = (2d).
(ii) Codimension-1 layer k = d − 1 (d ≥ 2): Over Z,
SNF
(
Ld−1(Qd)
)
=
(
1d, ( 4d(d − 1) )d) . (7)
4

∂1 (k = 1) ∂2 (k = 2) ∂3 (k = 3)
100
101
102
103
Exact integer order (log scale)
(a) Up/Down Gram-Duality Reciprocity on Q3 (Thm. 3.1)
|Tors(up k − 1)| = det(V1VT 1 )
|Tors(down k )| = det(UT 1 U1)
Spectral product ∏
λ > 0
λ
2 3 4 5 6
Dimension d (∂Qd ≅ Sd − 1)
101
103
105
107
109
1011
1013
Exact integer torsion order (log)
(b) Deleting the Top d-Cell: Qd vs ∂Qd (Thm. 4.1)
Full cube det d − 1(Qd) = (4d(d − 1))d
Boundary sphere |Tors d − 1(∂Qd)|
Figure 1: (a) Up/Down Integral Gram-Duality Reciprocity on the 3-cube Q3 (Theorem 3.1): across
∂1, ∂2, ∂3, the product of the distinct up- and down-torsion orders equals the exact nonzero eigenvalue
product (384 · 8 = 3072, 6 · 384 = 2304, 1 · 6 = 6). (b) Torsion-order drop when deleting the top
d-cell of Qd to form the cubical sphere ∂Qd ∼= Sd−1 (Theorem 4.1).
(iii) Codimension-2 layer k = d − 2 (d ≥ 2): For every integer k ≥ 0,
SNF
(
L(Q2) + 2kI4
)
=
(
12, 4(k + 1), 4k(k + 1)(k + 2) ) . (8)
Consequently, for d = 2, SNF(L0(Q2)) = (12, 4, 0), and for every d ≥ 3,
SNF
(
Ld−2(Qd)
)
=
(
12(d 2), ( 4(d − 1) )(d 2), ( 4(d − 2)(d − 1)d )(d 2)) . (9)
(iv) Cubical Boundary Sphere ∂Qd ∼= Sd−1 (d ≥ 2): Deleting the unique top d-cell of Qd leaves
Lk(∂Qd) = Lk(Qd) for 0 ≤ k ≤ d − 2, while at k = d − 1, Ld−1(∂Qd) = Ldown d−1 (Qd) is integrally
congruent to the graph Laplacian L(K2,...,2) of the d-dimensional cross-polytope 1-skeleton,
yielding
SNF
(
Ld−1(∂Qd)
)
= SNF
(
Ldown d−1 (Qd) ) = ( 1d−1, d − 1, 4(d − 1), ( 4d(d − 1) )d−2, 0 ) . (10)
Proof. (i) By (2), Ld(Qd) = L(Q0) + 2dI1 = (2d).
(ii) By (2), Ld−1(Qd) = (L(Q1) + 2(d − 1)I2)⊕d. Setting k = d − 1, L(Q1) + 2kI2 = ( 2k+1 −1 −1 2k+1 ) ,
whose unit pivot −1 gives SNF = (1, (2k+1)2−1) = (1, 4k(k+1)) = (1, 4d(d−1)) (layer_dm1_det_id),
proving (7).
(iii) By (3) at r = 1, c = 2k, L(Q2) + 2kI4 ∼Z I2 ⊕ (L(Q1) + 2kI2)(L(Q1) + (2k + 2)I2). Since
(2k + 1)(2k + 3) + 1 = 4(k + 1)2, explicit multiplication yields
(2k + 1 −1
−1 2k + 1
) (2k + 3 −1
−1 2k + 3
)
=
( 4(k + 1)2 −4(k + 1)
−4(k + 1) 4(k + 1)2
)
= 4(k + 1)
(k + 1 −1
−1 k + 1
)
.
Because the 2 × 2 matrix
( k+1 −1
−1 k+1
)
has unit pivot −1 and determinant (k + 1)2 − 1 = k(k + 2),
its SNF is (1, k(k + 2)), proving (8) (layer_dm2_det_id, layer_dm2_div_chain). Substituting
k = d − 2 into (2) gives (9) since 1 | 4(d − 1) | 4(d − 2)(d − 1)d for all d ≥ 3 (and at d = 2, 4 · 0 = 0).
(iv) The 2d facets ((d − 1)-cells) of Qd correspond bijectively to the 2d vertices {(±ei)}d i=1 of the
dual cross-polytope βd (1-skeleton K2,...,2 = Kd[K2]). Choosing each facet’s orientation as induced
from ∂d(Qd) = ∑ F F (a diagonal sign flip Σ ∈ GL2d(Z)), every pair of non-opposite facets F1, F2
shares a unique (d − 2)-cell with opposite induced signs (contributing −1 to ∂T d−1∂d−1), opposite
facets share no (d − 2)-cell (contributing 0), and each facet has 2(d − 1) boundary (d − 2)-cells
(diagonal entry 2(d−1)). Hence Σ Ldown d−1 (Qd) Σ = L(Kd[K2]). To compute SNF(L(Kd[K2])) directly:
5

0 5 10 15 20 25 30
Nonzero invariant-factor index j
100
101
102
Invariant factor sj (log scale)
(a) Exact Hodge SNF Spectra on 4-Cube Q4 (Thms. 2.1, 4.1)
0(Q4) (f0 = 16)
1(Q4) (f1 = 32)
2(Q4) (f2 = 24)
3(Q4) (f3 = 8)
4(Q4) (f4 = 1)
2 3 4 5 6 7 8
Hypercube dimension d
101
102
103
Largest nonzero invariant factor (log)
(b) Closed-Form Top-3 Hypercube Hodge Laws (Thm. 4.1)
d(Qd): 2d
d − 1(Qd): 4d(d − 1)
d − 2(Qd): 4(d − 2)(d − 1)d (d ≥ 3)
Figure 2: (a) Complete nonzero Hodge SNF profiles across all five cell dimensions k ∈ {0, . . . , 4} of
the 4-dimensional hypercube Q4. (b) Exact closed-form largest invariant factors for the top three
Hodge layers Ld, Ld−1, Ld−2(Qd) across dimensions d ∈ {2, . . . , 8} (Theorem 4.1).
ordering the two opposite facets of each coordinate pair in slot-major order gives L(Kd[K2]) =(
2(d−1)Id−A(Kd) −A(Kd)
−A(Kd) 2(d−1)Id−A(Kd)
)
; subtracting block-row 1 from block-row 2 and adding block-col 2
to block-col 1 yields
(
2L(Kd) −A(Kd)
0 2(d−1)Id
)
(transpose-equivalent to
(
2L(Kd) 0
−A(Kd) 2(d−1)Id
)
). Conjugating
both blocks by the standard unimodular basis U, W (U (dId − Jd)U −1 = ( 0 −1T 0 dId−1 ) and 1T d−1W −1 =
(1, 0, . . . , 0)) decouples (d − 2) blocks
(
2d 0
1 2(d−1)
)
∼Z I1 ⊕ 4d(d − 1) and leaves a 4 × 4 matrix
reducing cleanly to (1, d − 1, 4(d − 1), 0) (sphere_layer_mult_sum, sphere_layer_div_chain),
proving (10).
5 Cubical Path Grids and Exact d-Torus Hodge Invariance
Theorem 5.1 (Cubical Path Dirichlet Law and Exact d-Torus Hodge Invariance). (i) 1D Cubical
Path Hodge Laplacians: For the m-vertex path complex Pm (m ≥ 2), L0(Pm) = L(Pm) has
SNF(L0(Pm)) = (1m−1, 0), while L1(Pm) = ∂T 1 ∂1 = tridiag(−1, 2, −1)(m−1)×(m−1) (the 1D
Dirichlet Laplacian) has SNF(L1(Pm)) = (1m−2, m).
(ii) 2D Cubical Grid Hodge Künneth: For any a, b ≥ 2, the cubical grid Pa × Pb satisfies L0(Pa ×
Pb) = L(Pa□Pb), L1(Pa × Pb) =
(
L1(Pa) ⊗ Ib + Ia−1 ⊗ L(Pb)
)
⊕
(
L(Pa) ⊗ Ib−1 + Ia ⊗ L1(Pb)
)
,
and L2(Pa × Pb) = L1(Pa) ⊗ Ib−1 + Ia−1 ⊗ L1(Pb) (the exact 2D discrete Dirichlet Laplacian).
(iii) Exact d-Torus Hodge Invariance: Let Td = Cm1 × · · · × Cmd be the d-dimensional cubical
discrete torus (d ≥ 1, mj ≥ 3). Then for every cell dimension 0 ≤ k ≤ d, up to cell ordering,
Lk
(
Cm1 × · · · × Cmd
)
= L
(
Cm1 □ · · · □Cmd
)⊕(d k). (11)
In particular, the k-th integral Hodge torsion group Tors(cokerZ Lk(Td)) is isomorphic to
K(Cm1 □ · · · □Cmd )⊕(d k), and nullity(Lk(Td)) = βk(Td) = (d k ) .
Proof. (i) For Pm (m ≥ 2), SNF(L(Pm)) = (1m−1, 0) because Pm is a tree (τ (Pm) = 1). Its
edge-down Laplacian L1(Pm) = ∂T 1 ∂1 is the (m − 1) × (m − 1) tridiagonal matrix with 2 on the
diagonal and −1 on the sub-/superdiagonals; by Corollary 3.2(i) with n = m and medges = m −
1 (zero nullity), SNF(L1(Pm)) = (1m−2, m) (path_dirichlet_mult_sum). (ii) Follows directly
from (1) applied to X = Pa and Y = Pb (grid_2d_euler_char). (iii) For the 1D cycle complex
Cm (m ≥ 3) with m vertices and m edges oriented cyclically (∂1(ej ) = v(j+1) mod m − vj ), both
6

0(C3 3 ) 1(C3 3 ) 2(C3 3 ) 3(C3 3 )
0
10
20
30
40
50
60Exact invariant-factor count
×C(3, 0) = 1
×C(3, 1) = 3 ×C(3, 2) = 3
×C(3, 3) = 1
Exact 3-Torus Hodge Invariance: k(C3 3 ) = L(C3 × C3 × C3)⊕C(3, k) (Thm. 5.1)
Unit pivots (sj = 1)
Non-unit torsion (sj > 1)
Betti nullity βk = C(3, k)
Figure 3: Exact 3-torus Hodge invariance on C3 × C3 × C3 (Theorem 5.1): unit-pivot counts, non-
unit torsion counts, and Betti nullities βk =
(3
k
)
all scale identically by
(3
k
)
across k ∈ {0, 1, 2, 3}.
L0(Cm) = ∂1∂T 1 and L1(Cm) = ∂T 1 ∂1 equal the identical m × m circulant Laplacian matrix L(Cm) =
circ(2, −1, 0, . . . , 0, −1). Substituting L0(Cmj ) = L1(Cmj ) = L(Cmj ) into the d-fold iteration of
Theorem 2.1(i), every one of the
(d
k
)
Künneth blocks (p1, . . . , pd) ∈ {0, 1}d (∑ pj = k) evaluates
identically to the d-fold Kronecker sum L(Cm1 □ · · · □Cmd ), proving (11) (torus_2d_euler_char).
6 Exact Computational Verification and Concluding Remarks
All four theorems were verified independently in src/python/verify_f119_cubical_hodge.py
(ast_floats=0, ast_divs=0) across 117 exact integer assertions in five suites:
• Suite 1 (51 assertions): Chain-complex verification ∂k∂k+1 = 0 and literal matrix equality for
Künneth splitting (1) across five products (P3 × P4, P3 × C4, C3 × C4, Q2 × P3, Q2 × C3), exact
hypercube shift equality (2) for d ∈ {1..4}, and explicit unimodular P M Q = R with Bareiss
| det P | = | det Q| = 1 for (3) across r ∈ {0..3}, c ∈ {0, 1, 2, 4, 6}.
• Suite 2 (16 assertions): Explicit unimodular Gram factorizations ∂k = U1V1, matrix-equality
checks of U (BBT )U T and V T (BT B)V , and exact reciprocity checks | Tors(Lup k−1)|·| Tors(Ldown k )| =
det(GimGcoim) across all boundary maps of Q2, Q3, P3 × P3, C3 × C3, plus universal graph edge-
down checks (6) across seven connected graphs.
• Suite 3 (12 assertions): Closed-form checks of (8) for k ∈ {0..8} and exact top-three layers
Ld, Ld−1, Ld−2(Qd) plus boundary spheres Ld−1(∂Qd) for d ∈ {2, 3, 4}.
• Suite 4 (28 assertions): Path Dirichlet SNFs (Theorem 5.1(i)) for m ∈ {2..10}, cycle identities
L0(Cm) = L1(Cm) = L(Cm) for m ∈ {3..8}, and literal d-torus block equality (11) across
C2 3 , C3 × C4, C4 × C5, and the 3-torus C3 3 .
• Suite 5 (10 assertions): Complete exact SNFs for all ten showcase instances in Table 1.
Open problems. Extending Theorem 4.1 to closed-form 2-adic invariant factors of shifted hy-
percube Laplacians L(Qr) + 2kI2r for arbitrary r ≥ 3 (the higher-dimensional analogue of Bai’s
0-dimensional hypercube critical group problem [1]), resolving closed-form SNFs of Lup k (Qd) and
Ldown k (Qd) in intermediate dimensions 1 ≤ k ≤ d − 2, and determining the exact SNF of 2D Dirich-
let grid Laplacians L2(Pa × Pb) remain natural open directions.
7

Table 1: Exact integral Hodge Smith normal forms verified in Suite 5 across Theorems 2.1–5.1
(exponents denote invariant-factor multiplicities).
Cubical Hodge Operator Theorem Order N Exact SNF(M ) over Z
L1(Q3) [3-cube edges] Thm. 2.1 / 4.1 12 (16, 83, 243)
Ldown 1 (Q3) [Gram dual] Thm. 3.1 / Cor. 3.2 12 (16, 8, 05)
Lup 1 (Q3) [Gram dual] Thm. 3.1 12 (14, 6, 07)
Ldown 2 (Q3) = L2(∂Q3) Thm. 3.1 / 4.1 6 (12, 2, 8, 24, 0)
L2(Q3) [3-cube faces] Thm. 4.1 6 (13, 243)
L2(Q4) [4-cube 2-cells] Thm. 4.1 24 (112, 126, 966)
L3(Q4) [4-cube 3-cells] Thm. 4.1 8 (14, 484)
L3(∂Q4) [3-sphere] Thm. 4.1 8 (13, 3, 12, 482, 0)
L2(P3 × P4) [2D Dirichlet] Thm. 5.1 6 (15, 2415)
L1(C3 × C4) [2-torus] Thm. 5.1 24 (114, 54, 352, 4202, 02)
Reproducibility and AI Assistance Disclosure. All scripts, Lean 4.36.0 source, verification
JSON, and figure generators are bundled with this record under open licenses (CC-BY-4.0 / CC0-1.0
/ MIT). Research workflow, symbolic prototyping, Python verification, Lean 4 formalization, and
manuscript drafting were assisted by Google Antigravity; all proofs, theorems, and computational
certificates were audited by the author.
References
[1] Hua Bai. On the critical group of the n-cube. Linear Algebra and its Applications, 369:251–261,
2003.
[2] Art M. Duval, Caroline J. Klivans, and Jeremy L. Martin. Simplicial matrix-tree theorems.
Transactions of the American Mathematical Society, 361(11):6073–6114, 2009.
[3] Beno Eckmann. Harmonische Funktionen und Randwertaufgaben in einem Komplex. Commen-
tarii Mathematici Helvetici, 17:240–255, 1944.
[4] Danijela Horak and Jürgen Jost. Spectra of combinatorial Laplace operators on simplicial
complexes. Advances in Mathematics, 244:303–336, 2013.
[5] Tomasz Kaczynski, Konstantin Mischaikow, and Marian Mrozek. Computational Homology,
volume 157 of Applied Mathematical Sciences. Springer, New York, 2004.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[7] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
8
