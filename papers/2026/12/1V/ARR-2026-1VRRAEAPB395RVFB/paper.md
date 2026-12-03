# Universal Integral Hodge 1-Laplacian Smith Normal Forms: Combined Boundary-Coboundary Factorization, Cone Block-Decoupling, Suspension Quadratic Factorization, and Exact Fibonacci-Lucas Wheel and O_{Q(sqrt(3))} Bipyramid Laws

- **AIRR ID:** `ARR-2026-1VRRAEAPB395RVFB` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-03

## Abstract

For any finite 2-dimensional simplicial complex K = (V, E, F) with oriented boundary matrices d_1 in Z^{V x E} and d_2 in Z^{E x F} (d_1 d_2 = 0), the full integral Hodge 1-Laplacian is L_1(K) := L_1^{down}(K) + L_1^{up}(K) = d_1^T d_1 + d_2 d_2^T in Z^{E x E}. While its real spectrum is the union of the nonzero spectra of L_0(K) and L_2^{down}(K) together with b_1(K) zeros, over Z the orthogonal sublattices B^1 := im(d_1^T) and B_1 := im(d_2) glue with nontrivial finite index, coupling graph critical groups K_0(K), integral homology torsion H_1(K; Z), and higher cycle lattices. We establish a unified constructive Smith normal form (SNF_Z) theory for L_1(K) across general 2-complexes and two universal topological constructions. First, introducing the combined boundary-coboundary matrix D(K) := [d_1^T | d_2] in Z^{E x (V+F)}, we prove L_1(K) = D(K)D(K)^T ~=_Z D G_K D whenever b_1(K) = 0 (where D = SNF_Z(D(K))), yielding universal determinantal-divisor squaring D_k(D(K))^2 | D_k(L_1(K)), the Universal Hodge Determinant Squaring Law det L_1(K) = |V| det(Gram(Z_2(K))) |K_0(K)|^2 |H_1(K; Z)|^2, and minimal 6-vertex witnesses of strictly non-split orthogonal gluing torsion (including the minimal 6-vertex projective plane RP^2_6). Second, for the simplicial cone C(G) over any finite simple graph G on n >= 2 vertices (connected or disconnected), we prove exact off-diagonal cancellation L_1(C(G)) = (L_0(G) + I_n + J_n) (+) (I_m + B_G^T B_G) and coker(L_1(C(G))) ~= K_0(C(G))^2 (+) Z/(n+1)Z, producing exact closed-form SNFs for C(K_n), triangulated path fans C(P_n) (F_{2n}), and filled wheels C(C_n) (exact Lucas L_n for odd n and 5-disjoint Fibonacci F_n for even n). Third, for the simplicial suspension Sigma G of any graph G, we prove unimodular quadratic factorization L_1(Sigma G) ~_Z I_n (+) (L_0(G)(L_0(G) + 2 I_n) + (n + 2) J_n) (+) (2 I_m + B_G^T B_G), exact nullity c(G) - 1, odd-prime Sylvester duality with L_0(G) + 2 I_n, and complete closed-form SNFs for all complete-graph suspensions Sigma K_n (n >= 3). Fourth, via Cassini factorizations of the O_{Q(sqrt(3))} transfer matrix T_4 = [[4, -1], [1, 0]], we determine the exact base-block SNF SNF_Z(4 I_n - A(C_n)) and exact full determinants det L_1(Sigma C_n) for all triangulated 2-sphere bipyramids Sigma C_n (n >= 3). Twenty core scalar lemmas are formally proved in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four theorems are verified across 115 finite benchmark instances by an AST-audited pure-Python zero-float suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Hodge 1-Laplacian Smith Normal
Forms: Combined Boundary–Coboundary
Factorization, Cone Block-Decoupling, Suspension
Quadratic Factorization, and Exact Fibonacci–Lucas
Wheel and OQ( √ 3) Bipyramid Laws
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 3, 2026
Abstract
For any finite 2-dimensional simplicial complex K = (V,E,F ) with oriented boundary
matrices ∂1 ∈ ZV ×E and ∂2 ∈ ZE×F (∂1∂2 = 0), the full integral Hodge 1-Laplacian is
L1(K) := Ldown 1 (K) + Lup 1 (K) = ∂T 1 ∂1 + ∂2∂T 2 ∈ ZE×E . While its real spectrum is the
union of the nonzero spectra of L0(K) and Ldown 2 (K) together with b1(K) zeros, over the
integers Z the orthogonal sublattices B1 := im(∂T 1 ) and B1 := im(∂2) glue with nontrivial
finite index, coupling graph critical groups K0(K), integral homology torsion H1(K; Z), and
higher cycle lattices. We establish a unified constructive Smith normal form (SNFZ) theory
for L1(K) across general 2-complexes and two universal topological constructions. First,
introducing the combined boundary–coboundary matrix D(K) := [∂T 1 | ∂2] ∈ ZE×(V +F ), we
prove L1(K) = D(K)D(K)T ∼=Z DGK D whenever b1(K) = 0 (where D = SNFZ(D(K))),
yielding the universal determinantal-divisor squaring law Dk(D(K))2 | Dk(L1(K)) for all
1 ≤ k ≤ E, the Universal Hodge Determinant Squaring Law
det L1(K) = |V | · det
(
Gram(Z2(K))
)
· |K0(K)|2 · |H1(K; Z)|2,
and minimal 6-vertex witnesses of strictly non-split orthogonal gluing torsion (a non-cone
triangulated disk, a 6-vertex 2-tree, and the minimal 6-vertex projective plane RP 2 6 ). Second,
for the simplicial cone C(G) over any finite simple graph G on n ≥ 2 vertices (connected
or disconnected), we prove exact off-diagonal cancellation L1(C(G)) = (L0(G) + In + Jn) ⊕
(Im + BT GBG) and the universal abelian-group splitting coker(L1(C(G))) ∼= K0(C(G)) ⊕
K0(C(G))⊕Z/(n+ 1)Z, producing exact closed-form SNFs for complete-graph cones C(Kn),
triangulated path fans C(Pn) (even-index Fibonacci F2n), and filled wheels C(Cn) (exact
Lucas Ln for odd n and 5-disjoint Fibonacci Fn for even n). Third, for the simplicial
suspension ΣG of any graph G, we prove the unimodular quadratic factorization L1(ΣG) ∼Z
In ⊕
(
L0(G)(L0(G) + 2In) + (n + 2)Jn
)
⊕ (2Im + BT GBG), showing nullity(L1(ΣG)) = c(G) −
1, odd-prime Sylvester duality with L0(G) + 2In, and complete closed-form SNFs for all
complete-graph suspensions ΣKn (n ≥ 3). Fourth, via Cassini factorizations of the OQ( √ 3)
transfer matrix T4 =
(
4 −1
1 0
)
, we determine the exact base-block SNF SNFZ(4In − A(Cn))
and exact full determinants det L1(ΣCn) = 2n3(n + 2)q4 k (odd n = 2k + 1) and 72n3(n +
2)w4 m (even n = 2m) for all triangulated 2-sphere bipyramids ΣCn (n ≥ 3). Twenty core
scalar arithmetic, 5-disjointness, multiplicity, and divisibility lemmas are formally proved
in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0
sorryAx), and all four theorems are verified across 115 finite benchmark instances by an
AST-audited pure-Python zero-float exact-integer suite.
1
AIRR.SCIENCE  ·  ARR-2026-1VRRAEAPB395RVFB v1  [math.CO]  3 Dec 2026

1 Introduction
Since Eckmann’s foundational introduction of discrete harmonic chains and combinatorial Lapla-
cians on cell complexes [6], the spectral and algebraic theory of higher-dimensional Hodge Lapla-
cians has become a cornerstone of algebraic and topological combinatorics [5, 7]. For a finite
2-dimensional simplicial complex K = (V,E,F ) equipped with oriented boundary operators
∂1 : ZE → ZV and ∂2 : ZF → ZE satisfying ∂1∂2 = 0, the full integral Hodge 1-Laplacian is the
symmetric positive semidefinite integer matrix
L1(K) := Ldown 1 (K) + Lup 1 (K) = ∂T 1 ∂1 + ∂2∂T 2 ∈ ZE×E. (1)
Over the rationals Q, discrete Hodge theory yields an orthogonal direct-sum decomposition
QE = im(∂T 1 ) ⊕ im(∂2) ⊕ ker(L1(K)) with kerQ(L1(K)) ∼= H1(K; Q) [6, 7]. Over the integers
Z, Duval, Klivans, and Martin [3, 4] generalized Kirchhoff’s Matrix-Tree Theorem and graph
critical groups [2, 8, 1] to higher dimensions by studying the one-sided (upper and lower) reduced
combinatorial Laplacians Lup i and Ldown i , whose cokernels define the simplicial critical groups
Ki(K) enumerated by torsion-weighted simplicial spanning trees.
By contrast, the integral Smith normal form SNFZ(L1(K)) of the full two-sided Hodge 1-
Laplacian (1) has received far less systematic study [9, 10]. Even on the simplest 2-simplex
∆2 (V = 3,E = 3,F = 1), the one-sided components have SNFZ(Ldown 1 (∆2)) = diag(1, 3, 0)
and SNFZ(Lup 1 (∆2)) = diag(1, 0, 0), yet their sum is L1(∆2) = 3I3 with SNFZ(L1(∆2)) =
diag(3, 3, 3) and determinant 27—revealing a strong integral gluing interaction between im(∂T 1 )
and im(∂2) inside ZE.
In this paper we resolve the integral Smith normal form structure of L1(K) across four main
theorems:
1. Combined Boundary–Coboundary Factorization, Determinantal-Divisor Squar-
ing, and Universal Hodge Determinant Squaring Law (Theorem 2.1): Writing
D(K) := [∂T 1 | ∂2] ∈ ZE×(V +F ) gives L1(K) = D(K)D(K)T ∼=Z DGKD for every fi-
nite connected 2-complex with b1(K) = 0. This yields canonical two-step gluing exact
sequences, universal determinantal-divisor squaring Dk(D(K))2 | Dk(L1(K)), the exact
determinant law det L1(K) = |V |·det(Gram(Z2(K)))·|K0(K)|2 ·|H1(K; Z)|2, and minimal
6-vertex witnesses demonstrating non-split gluing torsion and homology-torsion squaring
on RP 2 6 .
2. Universal Cone Block-Decoupling and Exact Fibonacci–Lucas Laws (Theo-
rem 3.1): For the simplicial cone C(G) over any finite simple graph G on n ≥ 2 vertices
(connected or disconnected), the off-diagonal incidence blocks of Ldown 1 and Lup 1 cancel iden-
tically, yielding L1(C(G)) = (L0(G) + In + Jn) ⊕ (Im + BT GBG) and coker(L1(C(G))) ∼=
K0(C(G)) ⊕ K0(C(G)) ⊕ Z/(n + 1)Z, together with exact closed-form classifications for
complete-graph cones C(Kn), path fans C(Pn), and filled wheels C(Cn).
3. Universal Suspension Quadratic Factorization and Complete-Graph Suspen-
sion Law (Theorem 4.1): For the simplicial suspension ΣG of any graph G, off-diagonal
cancellation and unimodular block elimination yield L1(ΣG) ∼Z In ⊕
(
L0(G)(L0(G) +
2In) + (n + 2)Jn
)
⊕ (2Im + BT GBG), capturing exact nullity c(G) − 1, odd-prime Sylvester
duality with L0(G) + 2In, and a complete closed-form classification for all complete-graph
suspensions ΣKn (n ≥ 3).
4. Exact OQ( √ 3) Pell–Lucas Bipyramid Law (Theorem 5.1): For all triangulated 2-
sphere bipyramids ΣCn (n ≥ 3), exact Cassini factorizations of Tn 4 −I2 classify SNFZ(4In−
A(Cn)) across odd and even n and establish exact closed-form determinants det L1(ΣCn) =
2n3(n + 2)q4 k (odd n = 2k + 1) and 72n3(n + 2)w4 m (even n = 2m).
2

Notation and Conventions. Throughout, X ∼=Z Y denotes unimodular congruence (UXUT =
Y with U ∈ GLk(Z)) and X ∼Z Y denotes unimodular equivalence (UXV = Y with U,V ∈
GLk(Z)) [9]. For an integer matrix M ∈ Zr×c of rank ρ, its Smith normal form SNFZ(M ) =
diag(s1,...,sρ, 0,..., 0) is written in unit-first ascending divisibility order s1 | s2 | · · · | sρ
with si > 0, and Dk(M ) := ∏k i=1 si(M ) (1 ≤ k ≤ ρ) denotes its k-th determinantal divisor
(the greatest common divisor of all k × k minors of M ). For a prime p, Zp denotes the ring
of p-adic integers and SNFZp (M ) denotes the local Smith normal form over Zp. For a con-
nected graph G with combinatorial Laplacian L0(G) = BGBT G, its critical (sandpile) group
is K0(G) := tors(Z|V (G)|/L0(G)Z|V (G)|) of order τ0(G) = |K0(G)| [2, 8]. For any 2-complex
K = (V,E,F ) we fix an arbitrary total ordering on V to orient each edge e = {u<v} as u → v
and each triangle t = {a<b<c} with boundary ∂2(t) = [a,b] + [b,c] − [a,c]; reorienting edges
or triangles conjugates L1(K) by a signed diagonal matrix in GLE(Z), leaving SNFZ(L1(K))
and the unimodular congruence class invariant.
2 Combined Boundary–Coboundary Factorization and Univer-
sal Determinant Squaring Law
Let K = (V,E,F ) be a finite connected 2-dimensional simplicial complex with E := |E(K)| ≥ 1.
Set B1 := im(∂T 1 ) ⊂ ZE, Z1 := ker(∂1) ⊂ ZE, B1 := im(∂2) ⊆ Z1, and Z2(K) := ker(∂2) ⊆ ZF .
Since Z2(K) is a saturated sublattice of ZF of rank b2(K), det(Gram(Z2(K))) denotes the Gram
determinant det(WTW ) of any Z-basis W ∈ ZF ×b2 of Z2(K) (equal to 1 by convention when
b2(K) = 0).
Theorem 2.1 (Combined Factorization, Determinantal-Divisor Squaring, and Universal Deter-
minant Law). Let K = (V,E,F ) be any finite connected 2-dimensional simplicial complex with
b1(K) = 0 (allowing arbitrary finite integral homology torsion H1(K; Z) = Z1/B1 and arbitrary
b2(K) ≥ 0), and define the combined boundary–coboundary matrix
D(K) :=
[
∂T 1 ⏐⏐ ∂2 ] ∈ ZE×(|V |+|F |).
(i) Combined Gram Factorization and Two-Step Gluing Exact Sequences: L1(K) =
D(K)D(K)T identically, with im(D(K)) = B1 ⊕ B1 ⊆ ZE of full rank E, fitting into
canonical short exact sequences of finite abelian groups:
0 −→ B1 ⊕ B1
L1(ZE) −→ coker
(
L1(K)
)
−→ ZE
B1 ⊕ B1 −→ 0, (2)
0 −→ H1(K; Z) −→ ZE B1 ⊕ B1 −→ K0(K) −→ 0. (3)
In particular, |ZE/(B1 ⊕ B1)| = |K0(K)| · |H1(K; Z)|.
(ii) Unimodular Congruence and Determinantal-Divisor Squaring: Writing D(K) =
U [D | 0]W with U ∈ GLE(Z), W ∈ GL|V |+|F |(Z), and D = diag(d1,...,dE) = SNFZ(D(K)),
we have
L1(K) ∼=Z DGK D, (4)
where GK ∈ ZE×E is the leading E × E positive-definite symmetric principal submatrix of
WWT . Consequently, for every 1 ≤ k ≤ E,
Dk
(
D(K)
)2 ⏐⏐⏐ Dk ( L1(K) ) . (5)
3

(iii) Universal Hodge Determinant Squaring Law: det(GK) = |V | · det(Gram(Z2(K))),
and therefore
det
(
L1(K)
)
= |V | · det
(
Gram(Z2(K))
)
· |K0(K)|2 · |H1(K; Z)|2. (6)
In particular, det(GK) = |V | whenever b2(K) = 0, and det(GK) = |V | · |F | whenever K
is a triangulated closed orientable 2-manifold (b2(K) = 1, where Z2(K) is spanned by the
fundamental class with entries ±1 on all |F | triangles).
(iv) Minimal 6-Vertex Non-Split Gluing Witnesses: Neither (2) nor the cone-splitting
formula of Theorem 3.1 holds for general acyclic 2-complexes: both the 6-vertex non-
cone triangulated disk (F = 4: {1, 3, 5}, {0, 1, 5}, {1, 2, 3}, {3, 4, 5}) and the 6-vertex 2-tree
(F = 4: {0, 1, 2}, {1, 2, 3}, {2, 3, 4}, {1, 3, 5}) have H1 = 0, b2 = 0, and K0 ∼= Z/3Z⊕Z/18Z,
yet coker(L1) ∼= Z/27Z ⊕ Z/648Z ̸∼= K0 ⊕ K0 ⊕ Z/6Z. Moreover, the minimal 6-vertex
real projective plane RP 2 6 (E = 15,F = 10, H1 = Z/2Z, b2 = 0, K0 = (Z/6Z)4) satisfies
SNFZ(L1(RP 2 6 )) = diag(18, 22, 6, 364) and det L1(RP 2 6 ) = 6 · (64)2 · 22 = 4 · 69 = 40 310 784.
Proof. (i) Directly from block multiplication, D(K)D(K)T = [∂T 1 | ∂2]
[ ∂1
∂T 2
]
= ∂T 1 ∂1 + ∂2∂T 2 =
L1(K). Since ∂1∂2 = 0, the sublattices B1 = im(∂T 1 ) and B1 = im(∂2) are orthogonal in
ZE, so B1 ∩ B1 = {0} and im(D(K)) = B1 + B1 = B1 ⊕ B1. Because b1(K) = 0, we have
rank(B1) = |V | − 1 (since K is connected) and rank(B1) = rank(Z1) = E − (|V | − 1), so B1 ⊕ B1
has full rank E. Since L1(K)(ZE) = D(K)(D(K)T ZE) ⊆ im(D(K)) = B1 ⊕ B1 ⊆ ZE, the third
isomorphism theorem gives (2). Similarly, B1 ⊕ B1 ⊆ B1 ⊕ Z1 ⊆ ZE gives
0 −→ B1 ⊕ Z1
B1 ⊕ B1 −→ ZE B1 ⊕ B1 −→ ZE B1 ⊕ Z1 −→ 0.
The left term is canonically isomorphic to Z1/B1 = H1(K; Z). For the right term, the boundary
surjection ∂1 : ZE ↠ im(∂1) has kernel Z1 and maps B1 ⊕ Z1 onto ∂1(∂T 1 ZV ) = im(L0(K));
hence ZE/(B1 ⊕ Z1) ∼= im(∂1)/ im(L0(K)) = K0(K) (since im(∂1) = 1⊥ V ∩ ZV is saturated in
ZV ), proving (3).
(ii) Since rank(D(K)) = E, its Smith normal form factorization reads D(K) = U [D | 0]W
with U ∈ GLE(Z), W ∈ GL|V |+|F |(Z), and D = diag(d1,...,dE) (di > 0). Substituting into
L1(K) = D(K)D(K)T gives
U −1L1(K)(U −1)T = [D | 0] (WWT )
[D
0
]
= DGK D,
where GK ∈ ZE×E is the upper-left E × E principal submatrix of WWT , proving (4). For any
1 ≤ k ≤ E and any index sets I,J ⊆ {1,...,E} of cardinality k, the (I,J) minor of DGKD
equals (∏ i∈I di)(∏ j∈J dj) det((GK)I,J ). Since d1 | d2 | · · · | dE, both ∏ i∈I di and ∏ j∈J dj
are divisible by Dk(D) = ∏k i=1 di. Hence Dk(D(K))2 divides every k × k minor of DGKD,
proving (5).
(iii) Set N0 := |V | + |F | and r0 := N0 − E = 1 + b2(K). From D(K)W −1 = U [D | 0], the
last r0 columns of W −1 form a Z-basis KW ∈ ZN0×r0 of kerZ(D(K)). Because B1 ∩ B1 = {0},
a vector (x, y) ∈ ZV ⊕ ZF satisfies ∂T 1 x + ∂2y = 0 if and only if ∂T 1 x = 0 and ∂2y = 0; hence
kerZ(D(K)) = Z1V ⊕ Z2(K) is an orthogonal direct sum in ZV ⊕ ZF . Therefore its Gram
matrix KT WKW is the lower-right r0 × r0 principal submatrix of (W −1)TW −1 = (WWT )−1, and
its determinant equals
det(KT WKW ) = ∥1V ∥2 · det ( Gram(Z2(K)) ) = |V | · det ( Gram(Z2(K)) ) .
By Jacobi’s complementary minor theorem applied to the unimodular matrix WWT ∈ SLN0 (Z)
(det(WWT ) = 1), the leading E × E principal minor det(GK) of WWT equals the comple-
mentary lower-right r0 × r0 principal minor det(KT WKW ) of (WWT )−1. Taking determinants
4

Combined Boundary-Coboundary Matrix  D(K) = [d_1^T | d_2]
L_1(K) = D(K) D(K)^T  ~=_Z  D * G_K * D   (Theorem 2.1)
det L_1(K) = |V| * det(Gram(Z_2)) * |K_0(K)|^2 * |H_1(K; Z)|^2
Cone C(G)  (Theorem 3.1)
Off-diag +B_G & -B_G cancel!
coker(L_1) ~= K_0 + K_0 + Z/(n+1)Z
Exact Fibonacci / Lucas laws
Suspension Sigma(G)  (Theorem 4.1)
Spoke: L_0(L_0+2I) + (n+2)J_n
Base: 2I_m + B_G^T B_G
Exact Sigma(K_n) & O_{Q(sqrt(3))}
Non-Cone Gluing Anomaly & Homology Torsion  (Theorem 2.1)
D_k(D(K))^2 | D_k(L_1(K)) universally for all 1 <= k <= E
Non-cone disk & 2-tree (6v): K_0 = (3, 18) -> L_1 = (27, 648) [non-split]
Minimal RP^2_6 (H_1 = Z/2Z): K_0 = (6^4) -> L_1 = (2^2, 6, 36^4)
(a) Universal Integral Hodge 1-Laplacian Architecture
3 4 5 6 7 8 9 10 11 12 13 14 15 16
Rim length n  (E = 2n edges)
1
2
3
4
5
log10 s2n(L1(C(Cn)))
g=3 g=2 g=11
g=4
(b) Filled Wheel C(Cn) Top Invariant Factor (3 ≤ n ≤ 16)
Odd n: log10 ((n + 1)Ln/gn)
Even n: log10 (5(n + 1)Fn/hn)
Figure 1: (a) Architectural summary of the combined boundary–coboundary factorization
L1(K) = D(K)D(K)T ∼=Z DGKD (Theorem 2.1), Cone decoupling (Theorem 3.1), Suspen-
sion quadratic factorization (Theorem 4.1), and non-split gluing anomalies. (b) Top invariant
factor log10 s2n(L1(C(Cn))) of filled wheels across 3 ≤ n ≤ 16, highlighting gcd spikes (Theo-
rem 3.1(ii)).
of (4) yields det L1(K) = (det D)2 det(GK) = |K0(K)|2|H1(K; Z)|2 · |V | det(Gram(Z2(K))),
establishing (6).
(iv) Direct exact-integer SNF evaluation (verified in verify_f100_hodge1_laplacian.py,
Suites 1 and 5) certifies all three 6-vertex complexes verbatim; for the non-cone disk and 2-tree,
the split prediction K0 ⊕ K0 ⊕ Z/6Z has invariant factors (3, 3, 6, 18, 18) (five non-unit factors),
whereas L1 has (27, 648) (only two non-unit factors, same determinant 17 496 = 6 · 542).
3 Universal Cone Block-Decoupling and Exact Fibonacci–Lucas
Laws
Given any finite simple graph G = (V (G),E(G)) on n := |V (G)| ≥ 2 vertices and m :=
|E(G)| ≥ 0 edges (not necessarily connected), its simplicial cone C(G) has vertex set {v∗}⊔V (G)
(|V | = n + 1), n + m edges (n spokes {v∗,v} and m base edges e ∈ E(G)), and m triangles
{v∗,u,v} (e = {u,v} ∈ E(G)). Note that C(G) is contractible, so H1(C(G); Z) = 0 and
b2(C(G)) = 0.
Theorem 3.1 (Universal Cone Hodge 1-Laplacian Decoupling and Exact Family Classifica-
tions). Let G be any finite simple graph on n ≥ 2 vertices with m = |E(G)| edges, oriented
vertex–edge incidence matrix BG ∈ Zn×m, and combinatorial Laplacian L0(G) = BGBT G.
(i) Universal Exact Block-Decoupling and Abelian-Group Splitting: Ordering the
edges of C(G) as n spokes (v∗ → v) followed by m base edges (u → v), the off-diagonal
incidence blocks of Ldown 1 (C(G)) and Lup 1 (C(G)) cancel identically:
L1
(
C(G)
)
=
(
L0(G) + In + Jn
)
⊕
(
Im + BT GBG ) . (7)
Furthermore, In ⊕ (Im + BT GBG) ∼Z Im ⊕ (L0(G) + In) and L0(G) + In + Jn ∼Z (n + 1) ⊕ ~M
where ~M satisfies 1 ⊕ ~M ∼Z L0(G) + In. Consequently, for every finite simple graph G
on n ≥ 2 vertices (connected or disconnected),
coker
(
L1(C(G))
) ∼= K0 ( C(G) ) ⊕ K0 ( C(G) ) ⊕ Z/(n + 1)Z, (8)
5

where K0(C(G)) ∼= Zn/(L0(G) + In)Zn ∼= coker(Ldown 2 (C(G))), and det L1(C(G)) = (n +
1)τ0(C(G))2.
(ii) Exact Closed-Form Cone Classifications: Let Fk (F0 = 0,F1 = 1) and Lk (L0 =
2,L1 = 1) denote the Fibonacci and Lucas numbers.
• Complete-Graph Cones C(Kn) (n ≥ 2, E = n+
(n
2
)
): SNFZ(L1(C(Kn))) = diag
(
1(n 2)−n+1, (n+
1)2n−1) for n ≥ 3 (and diag(33) at n = 2), contrasting with the full 2-skeleton ∆(2) n−1
of the (n − 1)-simplex, which satisfies L1(∆(2) n−1) = nI(n 2) identically.
• Triangulated Path Fans C(Pn) (n ≥ 2, E = 2n − 1): With gn := gcd(n + 1,F2n),
SNFZ
(
L1(C(Pn))
)
= diag
(
12n−4, gn, F2n, (n + 1)F2n gn ) , det L1 ( C(Pn) ) = (n+1)F 2 2n.
(9)
• Filled Wheels C(Cn) (n ≥ 3, E = 2n): For odd n ≥ 3, with gn := gcd(n + 1,Ln),
SNFZ
(
L1(C(Cn))
)
= diag
(
12n−5, gn, L3 n, (n + 1)Ln gn ) , det L1 ( C(Cn) ) = (n+1)L4 n.
(10)
For even n ≥ 4, with gn := gcd(n + 1,Fn) and hn := gcd(n + 1, 5Fn) (satisfying
hn/gn ∈ {1, 5} unconditionally because 5 never divides both Fn and n + 1),
SNFZ
(
L1(C(Cn))
)
= diag
(
12n−5, gn, Fn, hn gn Fn, 5Fn, 5(n + 1)Fn hn ) , (11)
with det L1(C(Cn)) = 25(n + 1)F 4 n .
Proof. (i) Orienting apex v∗ < v for all v ∈ V (G), the boundary matrices of C(G) in the
spoke-then-base edge ordering are
∂1 =
(−1T n 0T m
In BG
)
∈ Z(n+1)×(n+m), ∂2 =
(−BG
Im
)
∈ Z(n+m)×m,
since each triangle {v∗,u,v} (with u < v) has boundary [v∗,u] + [u,v] − [v∗,v] = e − BGee.
(Notice ∂1∂2 = 0 because 1T nBG = 0T .) Multiplying directly yields
Ldown 1 (C(G)) = ∂T 1 ∂1 =
(In + Jn BG
BT G BT GBG
)
, Lup 1 (C(G)) = ∂2∂T 2 =
(L0(G) −BG
−BT G Im
)
.
Summing these two matrices cancels +BG and −BG identically, proving (7).
For the lower-right block Im + BT GBG, consider the (n + m) × (n + m) integral block matrix
E1 :=
( In −BG
BT G Im
)
. Unimodular Schur elimination over Z gives
( In 0
−BT G Im
)
E1
(In BG
0 Im
)
= In⊕
(
Im+BT GBG ) , (In BG 0 Im ) E1 ( In 0 −BT G Im ) = ( In+L0(G) ) ⊕Im,
proving In ⊕ (Im + BT GBG) ∼Z Im ⊕ (L0(G) + In) over Z. (Note also that Ldown 2 (C(G)) =
∂T 2 ∂2 = Im + BT GBG and that deleting the apex row and column of L0(C(G)) yields the reduced
Laplacian L0(G) + In, confirming K0(C(G)) ∼= Zn/(L0(G) + In)Zn ∼= coker(Ldown 2 (C(G))).)
For the upper-left block M +Jn, where M := L0(G)+In satisfies M 1n = 1n and 1T nM = 1T n ,
let U0 ∈ SLn(Z) have row 1 equal to 1T n and rows 2,...,n equal to eT 2 ,..., eT n , and let V0 ∈
SLn(Z) have column 1 equal to e1 and columns 2,...,n equal to e2 − e1,..., en − e1. Since
1T nV0 = (1, 0,..., 0), we have
U0MV0 =
( 1 0T
w ~M
)
, U0(M + Jn)V0 =
(n + 1 0T
v ~M
)
,
6

for the same (n − 1) × (n − 1) integer matrix ~M (hence M ∼Z 1 ⊕ ~M immediately). Because
1n = ne1 + ∑n j=2(ej − e1) = V0(n, 1T n−1)T and (M + Jn)1n = (n + 1)1n, applying U0(M + Jn)
to 1n yields
U0(M + Jn)V0
( n
1n−1
)
=
( n(n + 1)
nv + ~M 1n−1
)
= (n + 1)U01n = (n + 1)
( n
1n−1
)
.
Reading the lower n − 1 rows gives nv + ~M 1n−1 = (n + 1)1n−1, which rearranges directly to
v = (n + 1)(v − 1n−1) + ~M 1n−1.
Setting P :=
( 1 0T
−(v − 1n−1) In−1
)
∈ SLn(Z) and Q :=
( 1 0T
−1n−1 In−1
)
∈ SLn(Z) yields
P
(n + 1 0T
v ~M
)
Q =
(n + 1 0T
0 ~M
)
= (n + 1) ⊕ ~M.
Combining both blocks of (7) proves (8).
(ii) We specialize (8) to the three families:
• For G = Kn, L0(Kn)+In = (n+1)In −Jn ∼Z diag(1, (n+1)n−1), so K0(C(Kn)) ∼= (Z/(n+
1)Z)n−1; (8) gives (n + 1)2(n−1)+1 = (n + 1)2n−1 padded by n + (n 2 ) − (2n − 1) = (n 2 ) − n + 1
units (verified in Lean 4.36.0 as cone_kn_mult_sum). By contrast, in ∆(2) n−1 every pair of
adjacent edges spans a unique triangle, cancelling all off-diagonal entries of Ldown 1 + Lup 1
and leaving diagonal 2 + (n − 2) = n, i.e., L1(∆(2) n−1) = nI(n 2) [6, 5].
• For G = Pn (n ≥ 2), L0(Pn)+In is the n×n tridiagonal matrix with diagonal (2, 3,..., 3, 2)
and off-diagonal −1. Because the superdiagonal consists entirely of −1 (units), deleting
row 1 and column n leaves an upper-triangular (n − 1) × (n − 1) submatrix of determinant
(−1)n−1, so Dn−1(L0(Pn)+In) = 1 and SNFZ(L0(Pn)+In) = diag(1n−1, det(L0(Pn)+In)).
Writing ak for the leading k × k principal minor (a1 = 2 = F3, a2 = 5 = F5, ak+1 =
3ak − ak−1 = F2k+1), expanding on the last row gives det(L0(Pn) + In) = 2an−1 − an−2 =
2F2n−1 − F2n−3 = F2n. Thus K0(C(Pn)) ∼= Z/F2nZ, and (8) yields Z/F2nZ ⊕ Z/F2nZ ⊕
Z/(n + 1)Z ∼= Z/gnZ ⊕ Z/F2nZ ⊕ Z/((n + 1)F2n/gn)Z, proving (9).
• For G = Cn (n ≥ 3), L0(Cn) + In = 3In − A(Cn) is the reduced Laplacian of the wheel
graph Wn+1, whose critical group is classically K0(Wn+1) ∼= (Z/LnZ)2 for odd n ≥ 3 and
Z/FnZ⊕Z/(5Fn)Z for even n ≥ 4 [2, 8]. For odd n, substituting into (8) gives (Z/LnZ)4 ⊕
Z/(n + 1)Z, whose invariant factors are (gn,Ln,Ln,Ln, (n + 1)Ln/gn), proving (10). For
even n, (8) gives (Z/FnZ)2 ⊕ (Z/5FnZ)2 ⊕ Z/(n + 1)Z. Because 5 | Fn ⇐⇒ 5 | n and
gcd(n,n+1) = 1, 5 never divides both Fn and n+1 (proved constructively in Lean 4.36.0 as
fib_div5_iff and five_not_both_fib_and_succ). Comparing prime-power elementary
divisors at every prime p: for p ̸= 5, vp(gn) = vp(hn) = min(vp(n + 1),vp(Fn)), yield-
ing invariant-factor valuations (vp(gn),vp(Fn),vp(Fn),vp(Fn),vp(Fn) + vp(n + 1) − vp(gn));
at p = 5, if 5 | Fn then v5(n + 1) = 0 so v5(gn) = v5(hn) = 0 and the 5-parts are
(1,Fn,5,Fn,5, 5Fn,5, 5Fn,5), while if 5 ∤ Fn and 5 | (n + 1) then v5(gn) = 0, v5(hn) = 1,
and the 5-parts are (1, 1, 5, 5, (n + 1)5), matching (11) in every case (chains verified in
Lean 4.36.0 as wheel_odd_chain_1–wheel_even_ratio_dvd_five).
7

2 4 6 8 10 12 14
1-based invariant-factor index i
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
log10 si(L1)
(a) Cone C(Kn) vs. Complete 2-Skeleton Δ(2) n − 1
C(K4) (E = 10)
Δ(2) 3  (E = 6)
C(K5) (E = 15)
Δ(2) 4  (E = 10)
s5 s6 s7 s8 s9
Top five invariant-factor positions (i = 5, … , 9)
0.0
0.5
1.0
1.5
2.0
2.5
3.0
log10 si
3
1
3
1
6
1
18
27
18
648
(b) Non-Split Gluing Anomaly on 6-Vertex Disk & 2-Tree
Split model K0 ⊕ K0 ⊕ ℤ/6ℤ
Actual L1 (Non-cone disk / 2-tree)
Figure 2: (a) Exact invariant-factor staircases of complete-graph cones C(Kn) versus complete
2-skeletons ∆(2) n−1 (Theorem 3.1(ii)). (b) Non-split orthogonal gluing anomaly on the minimal 6-
vertex non-cone disk and 2-tree: the actual Hodge 1-Laplacian fuses (3, 3, 6, 18, 18) into (27, 648)
with identical determinant 17 496 (Theorem 2.1(iv)).
4 Universal Suspension Quadratic Factorization and Complete-
Graph Suspensions
Given any finite simple graph G = (V (G),E(G)) on n ≥ 2 vertices and m = |E(G)| edges
with c(G) connected components, its simplicial suspension ΣG has vertex set {p+,p−} ⊔ V (G)
(|V | = n + 2), 2n + m edges (n upper spokes {p+,v}, n lower spokes {p−,v}, and m base edges
e ∈ E(G)), and 2m triangles ({p+,u,v} and {p−,u,v} for each e = {u,v} ∈ E(G)).
Theorem 4.1 (Universal Suspension Hodge 1-Laplacian Factorization and ΣKn Classification).
Let G be any finite simple graph on n ≥ 2 vertices with m = |E(G)| edges, c(G) connected
components, oriented incidence matrix BG ∈ Zn×m, and Laplacian L0(G) = BGBT G.
(i) Exact Off-Diagonal Cancellation and Unimodular Quadratic Factorization:
Ordering edges as upper spokes, lower spokes, and base edges gives
L1(ΣG) =
( A In
In A
)
⊕
(
2Im + BT GBG ) ∼Z In ⊕ Pspoke(G) ⊕ Pbase(G), (12)
where A := L0(G) + In + Jn,
Pspoke(G) := A2 −In = L0(G) ( L0(G)+2In ) +(n+2)Jn, Pbase(G) := 2Im +BT GBG.
(ii) Exact Nullity, Odd-Prime Duality, and F2-Rank of the Base Block: nullity(L1(ΣG)) =
c(G) − 1 = b1(ΣG), so L1(ΣG) is nonsingular if and only if G is connected. Over Z[1/2],
In ⊕ Pbase(G) ∼Z[1/2] Im ⊕ (L0(G) + 2In), while for connected G, rankF2 (Pbase(G)) =
2⌊(n − 1)/2⌋.
(iii) Complete-Graph Suspension Classification ΣKn (n ≥ 3, m =
(n
2
)
, E = 2n + m):
The spoke block simplifies identically to the scalar matrix Pspoke(Kn) = n(n + 2)In, while
the base block Pbase(Kn) = 2Im + BT Kn BKn has exact Smith normal form:
SNFZ
(
Pbase(Kn)
)
=



diag(1, 5, 10), n = 3,
diag
(
1n−1, 2(n 2)−2n+2, ( 2(n + 2) )n−1) , n ≥ 5 odd,
diag
(
1n−2, 2(n 2)−2n+3, n + 2, ( 2(n + 2) )n−2) , n ≥ 4 even.
(13)
8

Hence coker(L1(ΣKn)) ∼= (Z/n(n + 2)Z)n ⊕ coker(Pbase(Kn)) for all n ≥ 3.
Proof. (i) Ordering p+ <p− <v for all v ∈ V (G), the boundary matrices of ΣG are
∂1 =


−1T n 0T 0T
0T −1T n 0T
In In BG

 , ∂2 =


−BG 0
0 −BG
Im Im

 .
Direct multiplication gives
Ldown 1 =


In + Jn In BG
In In + Jn BG
BT G BT G BT GBG

 , Lup 1 =


L0(G) 0 −BG
0 L0(G) −BG
−BT G −BT G 2Im

 ,
whose sum cancels all four ±BG blocks identically to yield L1(ΣG) =
( A In
In A
)
⊕(2Im +BT GBG).
Multiplying the 2n × 2n spoke block on the left by
(In −A
0 In
)
∈ SL2n(Z) and on the right by
( 0 In
In 0
)
gives
(In −A
0 In
) ( A In
In A
) ( 0 In
In 0
)
=
(In − A2 0
A In
)
∼Z In ⊕ (A2 − In).
Since L0(G)Jn = JnL0(G) = 0 and J 2 n = nJn, expanding A2 − In = (L0(G) + Jn)(L0(G) + 2In +
Jn) = L0(G)(L0(G) + 2In) + (n + 2)Jn establishes (12).
(ii) Since Pbase(G) = 2Im + BT GBG ⪰ 2Im is strictly positive definite, ker(L1(ΣG)) has
the same dimension as ker(Pspoke(G)). Because L0(G)(L0(G) + 2In) ⪰ 0 and (n + 2)Jn ⪰ 0
are both positive semidefinite, x ∈ ker(Pspoke(G)) if and only if L0(G)x = 0 and 1T n x = 0,
which has dimension c(G) − 1. For odd-prime duality, letting E2 :=
( In −BG
BT G 2Im
)
, integral
elimination gives In ⊕ (2Im + BT GBG) ∼Z E2, while elimination over Z[1/2] using (2Im)−1 = 1 2 Im
gives E2 ∼Z[1/2] 1 2 (2In + L0(G)) ⊕ 2Im ∼Z[1/2] Im ⊕ (L0(G) + 2In). Modulo 2, BG ≡ Bunor(G)
is the unoriented incidence matrix of G, so Pbase(G) ≡ BT GBG (mod 2). For connected G,
kerF2 (BT G) = F21n and imF2 (BG) = 1⊥ n , whence 1n ∈ imF2 (BG) ⇐⇒ n is even, giving
rankF2 (Pbase(G)) = n − 1 (odd n) and n − 2 (even n), i.e., 2⌊(n − 1)/2⌋.
(iii) For G = Kn, L0(Kn) = nIn − Jn, so
Pspoke(Kn) = (nIn−Jn)
(
(n+2)In−Jn
)
+(n+2)Jn = n(n+2)In−(2n+2)Jn+nJn+(n+2)Jn = n(n+2)In.
For M0 := Pbase(Kn) = 2Im + BT Kn BKn , BKn BT Kn = nIn − Jn has eigenvalues 0 (mult. 1) and
n (mult. n − 1), so M0 has exactly two distinct eigenvalues: 2 (mult. m − n + 1) and n + 2
(mult. n − 1). Hence (M0 − 2Im)(M0 − (n + 2)Im) = 0, which rearranges to the exact integral
exponent identity
2(n + 2)Im = M0
(
(n + 4)Im − M0
)
, (14)
proving exp(Zm/M0Zm) | 2(n + 2) and det M0 = 2m−n+1(n + 2)n−1 for every n ≥ 3. At n = 3
(m = 3), L0(K3) + 2I3 = 5I3 − J3, det M0 = 50, rankF2 (M0) = 2, and exp | 10, uniquely forcing
SNFZ(M0) = diag(1, 5, 10). For n ≥ 4 (m ≥ n), L0(Kn) + 2In = (n + 2)In − Jn has SNFZ =
diag(1, (n + 2)n−2, 2(n + 2)) (subtracting col 1 from cols 2,...,n gives determinantal divisors
D1 = 1, Dk = (n + 2)k−1 for 2 ≤ k ≤ n − 1, and Dn = 2(n + 2)n−1). Just as in the line-graph
incidence exact sequence, M0Zm + BT Kn Zn = 2Zm + BT Kn Zn (since M0x = 2x + BT Kn (BKn x)),
giving a canonical exact sequence
0 −→ Z/2Z −→ Zn/(L0(Kn) + 2In)Zn ψ −−→ Zm/M0Zm −→ (Z/2Z)m−n+1 −→ 0,
9

0 5 10 15 20 25
1-based invariant-factor index i
0.00
0.25
0.50
0.75
1.00
1.25
1.50
1.75
log10 si(L1(ΣKn))
(a) Complete-Graph Suspension L1(ΣKn) Staircases
ΣK4 (E = 14)
ΣK5 (E = 20)
ΣK6 (E = 27)
3 4 5 6 7 8 9 10 11 12 13 14 15 16
Equatorial cycle length n  (E = 3n edges)
0
5
10
15
20
log10  magnitude
(b) ℚ(√ 3 ) Bipyramid ΣCn Determinant & Base Growth
Odd n: log10 det L1(ΣCn)
Even n: log10 det L1(ΣCn)
Odd base top: log10 (2qk)
Even base top: log10 (6wm)
Figure 3: (a) Exact invariant-factor staircases of complete-graph suspensions L1(ΣKn) for n =
4, 5, 6 (Theorem 4.1(iii)). (b) Exponential OQ( √ 3) growth of log10 det L1(ΣCn) and base-block
top invariant factors (2qk odd, 6wm even) for triangulated 2-sphere bipyramids ΣCn across
3 ≤ n ≤ 16 (Theorem 5.1).
where ψ(y) := BT Kn y (mod M0Zm) has kernel ⟨1n⟩ ∼= Z/2Z (since BT Kn 1n = 0 and (L0(Kn) +
2In)1n = 21n).
• Odd n ≥ 5: Then n + 2 is odd, so modding out ker(ψ) ∼= Z/2Z kills the entire 2-Sylow
subgroup of Zn/(L0(Kn) + 2In)Zn, leaving K := im(ψ) ∼= (Z/(n + 2)Z)n−1 of odd order.
By coprime splitting, Zm/M0Zm ∼= (Z/(n+2)Z)n−1 ⊕(Z/2Z)m−n+1; since m−n+1 ≥ n−1
for n ≥ 5, recombining yields diag(1n−1, 2m−2n+2, (2(n + 2))n−1).
• Even n ≥ 4: Then 1n generates the unique order-2 subgroup inside the unique maximal
cyclic summand Z/(2(n + 2))Z of Zn/(L0(Kn) + 2In)Zn (indeed (L0(Kn) + 2In)e1 =
(n + 2)e1 − 1n, so 1n ≡ (n + 2)e1 has 2-height v2(n + 2), which is attained only inside
the Z/(2(n + 2))Z summand!). Modding out ⟨1n⟩ therefore leaves K ∼= (Z/(n + 2)Z)n−1
of 2-rank n − 1. In the 2-Sylow extension 0 → K2 → E2 → (Z/2Z)m−n+1 → 0, we have
rank2(E2) = m−rankF2 (M0) = m−n+2, forcing (n−1)+(m−n+1)−(m−n+2) = n−2
doublings of summands of K2 (and m − 2n + 3 standalone copies of Z/2Z). Because
exp(E) | 2(n + 2) by (14), no copy of Z/(n + 2)Z can double twice; hence exactly n − 2
copies double to 2(n + 2) and 1 copy remains n + 2, proving (13).
(Multiplicity sums are verified in Lean 4.36.0 as susp_kn_base_odd_sum and susp_kn_base_even_sum.)
5 Exact OQ( √ 3) Pell–Lucas Bipyramid Classification
Specializing Theorem 4.1 to the cycle G = Cn (n ≥ 3) yields the triangulated 2-sphere bipyra-
mid ΣCn (|V | = n + 2,E = 3n, |F | = 2n, H1 = 0, b2 = 1; at n = 4, ΣC4 is the regular
octahedron). Define the OQ( √ 3) Chebyshev–Pell sequences (w0 = 0,w1 = 1,wk+2 = 4wk+1 − wk:
0, 1, 4, 15, 56, 209,... ) and its odd-index companion qk := wk+1 + wk (q0 = 1,q1 = 5,qk+2 =
4qk+1 − qk: 1, 5, 19, 71, 265, 989,... ).
Theorem 5.1 (OQ( √ 3) Pell–Lucas Bipyramid Hodge 1-Laplacian Law). For every integer n ≥ 3,
the triangulated 2-sphere bipyramid ΣCn has Pbase(Cn) = 2In + BT Cn BCn = 4In − A(Cn) (up to
edge-vertex relabeling), with exact Smith normal form and determinants:
10

(i) Odd equatorial cycles n = 2k + 1 ≥ 3:
SNFZ
(
Pbase(Cn)
)
= diag
(
1n−2, qk, 2qk ) , det L1(ΣCn) = 2n3(n + 2)q4 k, (15)
with det Pspoke(Cn) = n3(n + 2)q2 k and det Pbase(Cn) = 2q2 k.
(ii) Even equatorial cycles n = 2m ≥ 4:
SNFZ
(
Pbase(Cn)
)
= diag
(
1n−2, 2wm, 6wm ) , det L1(ΣCn) = 72n3(n + 2)w4 m, (16)
with det Pspoke(Cn) = 6n3(n + 2)w2 m and det Pbase(Cn) = 12w2 m.
Proof. Since Cn is a cycle, orienting all n edges cyclically identifies BT Cn BCn = L0(Cn) = 2In −
A(Cn), so Pbase(Cn) = 4In − A(Cn) is the cyclic tridiagonal matrix with diagonal 4 and off-
diagonal −1. Using the unit entries −1 along the superdiagonal of rows 1,...,n − 2 to eliminate
variables x3,...,xn in terms of (x1,x2) via the transfer recurrence
(xj+1
xj
)
= T4
( xj
xj−1
)
where
T4 :=
(4 −1
1 0
)
∈ SL2(Z), unimodular row and column elimination reduces
4In − A(Cn) ∼Z In−2 ⊕
(
Tn 4 − I2 ) .
By induction on n ≥ 1, Tn 4 =
(wn+1 −wn
wn −wn−1
)
, and det(T4) = 1 yields Cassini’s identity
w2 r+1 − 4wr+1wr + w2 r = 1 for every r ≥ 0, together with the duplication formulas w2r+1 =
w2 r+1 − w2 r and w2r = wr(wr+1 − wr−1) = 2wr(2wr − wr−1).
• Odd n = 2k + 1 ≥ 3: Substituting w2k+1 = (wk+1 + wk)(wk+1 − wk) = qk(wk+1 − wk),
w2k+2 − 1 = 2wk+1(2wk+1 − wk) − (w2 k+1 − 4wk+1wk + w2 k) = qk(3wk+1 − wk), and w2k + 1 =
2wk(wk+1 − 2wk) + (w2 k+1 − 4wk+1wk + w2 k) = qk(wk+1 − 3wk) yields the exact factorization
T 2k+1 4 − I2 = qk
(3wk+1 − wk −(wk+1 − wk)
wk+1 − wk −(wk+1 − 3wk)
)
.
The inner 2 × 2 matrix has determinant −(3wk+1 − wk)(wk+1 − 3wk) + (wk+1 − wk)2 =
−2(w2 k+1 −4wk+1wk +w2 k) = −2. Moreover, since wr+2 ≡ wr (mod 2) with w0 = 0,w1 = 1,
we have wk+1 − wk ≡ 1 (mod 2) (odd), so the entry gcd of the inner matrix is 1. Hence
SNFZ(T 2k+1 4 − I2) = diag(qk, 2qk) and det Pbase(Cn) = 2q2 k.
• Even n = 2m ≥ 4: Substituting w2m = 2wm(2wm − wm−1), w2m+1 − 1 = (w2 m+1 −
w2 m) − (w2 m+1 − 4wm+1wm + w2 m) = 2wm(2wm+1 − wm) = 2wm(7wm − 2wm−1), and
w2m−1 + 1 = (w2 m − w2 m−1) + (w2 m − 4wmwm−1 + w2 m−1) = 2wm(wm − 2wm−1) yields the
exact factorization
T 2m 4 − I2 = 2wm
(7wm − 2wm−1 −(2wm − wm−1)
2wm − wm−1 −(wm − 2wm−1)
)
.
The inner 2×2 matrix has determinant −(7wm −2wm−1)(wm −2wm−1)+(2wm −wm−1)2 =
−3(w2 m − 4wmwm−1 + w2 m−1) = −3. If 3 divided the entry 2wm − wm−1, then wm−1 ≡ 2wm
(mod 3), giving w2 m − 4wmwm−1 + w2 m−1 ≡ −3w2 m ≡ 0 (mod 3), contradicting Cassini’s
identity = 1. Hence the entry gcd of the inner matrix is 1, proving SNFZ(T 2m 4 − I2) =
diag(2wm, 6wm) and det Pbase(Cn) = 12w2 m.
Finally, for the spoke block Pspoke(Cn) = L0(Cn)(L0(Cn)+2In)+(n+2)Jn: on 1n, Pspoke(Cn)1n =
n(n+2)1n; on 1⊥ n , Pspoke(Cn) acts as L0(Cn)(L0(Cn)+2In), whose product of eigenvalues equals
det+(L0(Cn)) · det+(4In − A(Cn)). Because det+(L0(Cn)) = n · τ0(Cn) = n2 and 4In − A(Cn)
has eigenvalue 2 on 1n, we have det+(4In − A(Cn)) = 1 2 det Pbase(Cn) (= q2 k for odd n, 6w2 m for
even n). Multiplying gives det Pspoke(Cn) = n3(n + 2)q2 k (odd) and 6n3(n + 2)w2 m (even), and
multiplying by det Pbase(Cn) via (12) establishes (15)–(16). (Monotonicity, odd parity of qk, and
divisibility chains are verified in Lean 4.36.0 as pellW_mono_pair–bipyramid_edge_count.)
11

Table 1: Exact integer-verified full Hodge 1-Laplacian Smith normal forms and
det L1(K) across 14 benchmark 2-dimensional simplicial complexes (all 14 rows match
data/f100_exact_verification.json verbatim).
Simplicial Complex K |V | E |F | SNFZ(L1(K)) det L1(K)
∆(2) 3 (K4 full 2-skel.) 4 6 4 diag(46) 4 096
C(K4) 5 10 6 diag(13, 57) 78 125
C(P5) [F10 = 55] 6 9 4 diag(17, 55, 330) 18 150
C(C4) [F4 = 3] 5 8 4 diag(14, 3, 153) 10 125
C(C5) [L5 = 11] 6 10 5 diag(16, 113, 66) 87 846
C(C8) [F8 = 21,g8 = 3] 9 16 8 diag(111, 3, 212, 105, 315) 43 758 225
C(C9) [L9 = 76,g9 = 2] 10 18 9 diag(113, 2, 763, 380) 333 621 760
Non-cone disk (6v, 4f) 6 9 4 diag(17, 27, 648) 17 496
RP 2 6 (H1 = Z/2Z) 6 15 10 diag(18, 22, 6, 364) 40 310 784
ΣK4 6 14 12 diag(16, 2, 6, 122, 244) 573 308 928
ΣK5 7 20 20 diag(111, 73, 14, 705) 8 070 721 400 000
ΣC4 (Octahedron) 6 12 8 diag(16, 83, 243) 7 077 888
ΣC5 (Bipyramid) 7 15 10 diag(111, 192, 95, 6650) 228 061 750
ΣC6 (Bipyramid) 8 18 12 diag(112, 32, 30, 90, 180, 1440) 6 298 560 000
6 Formal Lean 4.36.0 and Exact-Integer Verification
Every scalar arithmetic pillar and all four matrix theorems are independently checked across
finite benchmark instances by two companion artifacts archived with this manuscript:
1. Standalone Constructive Lean 4.36.0 Core (src/lean/Hodge1LaplacianSNFCore.
lean): A compact 235-line Mathlib-free Lean 4.36.0 module compiled with -DwarningAsError=true
(0 warnings, 0 errors). An exhaustive #print axioms audit over all 20 public theorems
confirms 0 occurrences of Classical.choice, sorryAx, or Lean.ofReduceBool (relying
solely on constructive kernel axioms propext and Quot.sound, or no axioms at all). Specif-
ically, the module formalizes period-5 Fibonacci divisibility and 5-disjointness (fib_mod5_
period, fib_div5_iff_step, fib_div5_iff, five_not_both_fib_and_succ), filled-wheel
divisibility chains and determinant product identities (wheel_odd_chain_1–wheel_even_
ratio_dvd_five), cone and suspension multiplicity conservation (cone_kn_mult_sum–
susp_kn_base_even_sum), and OQ( √ 3) Pell–Lucas monotonicity, parity, and divisibility
chains (pellW_mono_pair–bipyramid_edge_count). Honest scope: the Lean module cer-
tifies these exact scalar arithmetic, parity, multiplicity, and divisibility pillars, whereas
the matrix-level factorizations, exact sequences, and Smith normal form reductions are
proved mathematically in Sections 2–5 and verified on exact integer matrices in Python.
2. AST-Audited Pure-Python Zero-Float Exact-Integer Suite (src/python/verify_
f100_hodge1_laplacian.py): An AST self-audit confirms AST_FLOATS=0 and AST_DIVS=0
(no floating-point literals, no true-division operators; all Smith normal forms, Bareiss de-
terminants, F2-ranks, and matrix multiplications use pure-Python arbitrary-precision in-
tegers with standard-library modules only). The suite verifies 115 finite benchmark checks
across five suites (serialized to data/f100_exact_verification.json with all_passed=true):
Suite 1 (20 connected b1 = 0 simplicial complexes, including cones, triangulated 2-spheres,
non-cone disk, 2-trees, RP 2 6 , and a 7-vertex RP 2 subdivision: exact L1 = DDT , determinantal-
divisor squaring Dk(D)2 | Dk(L1) for all k, and the Universal Hodge Determinant Squaring
Law); Suite 2 (50 cone checks: 16 general connected and disconnected graphs, 9 complete-
graph cones C(Kn) and complete 2-skeletons ∆(2) n−1, 11 path fans C(Pn) for 2 ≤ n ≤ 12,
and 14 filled wheels C(Cn) for 3 ≤ n ≤ 16); Suite 3 (17 suspension checks: 12 diverse con-
nected and disconnected base graphs testing exact quadratic factorization, nullity c(G)−1,
12

odd-prime duality, and F2-rank, plus 5 complete-graph suspensions ΣKn for 3 ≤ n ≤ 7);
Suite 4 (14 bipyramid checks ΣCn across 3 ≤ n ≤ 16, with full 3n × 3n SNFZ(L1) ver-
ified directly for 3 ≤ n ≤ 8 and decoupled SNFZ(Pbase) plus exact Bareiss determinant
det Pspoke verified for all 3 ≤ n ≤ 16); and Suite 5 (14 explicit hardcoded assertions locking
every row of Table 1 verbatim).
7 Conclusion and Open Problems
We have developed a constructive integral Smith normal form theory for the full Hodge 1-
Laplacian L1(K) = ∂T 1 ∂1 + ∂2∂T 2 on 2-dimensional simplicial complexes, anchored by the com-
bined boundary–coboundary factorization L1(K) = D(K)D(K)T ∼=Z DGKD and Universal
Hodge Determinant Squaring Law (Theorem 2.1), exact cone block-decoupling and Fibonacci–
Lucas splitting laws (Theorem 3.1), universal suspension quadratic factorization and complete-
graph suspension classifications (Theorem 4.1), and exact OQ( √ 3) Pell–Lucas bipyramid laws
(Theorem 5.1). Three open problems naturally follow: (1) classifying the complete invariant-
factor spectrum of Pspoke(Cn) = L0(Cn)(L0(Cn) + 2In) + (n + 2)Jn for all triangulated 2-sphere
bipyramids ΣCn; (2) extending the combined boundary–coboundary factorization Lk(K) =
Dk(K)Dk(K)T to higher-dimensional Hodge k-Laplacians (k ≥ 2) and characterizing when the
gluing exact sequence (2) splits over Z for non-cone complexes; and (3) determining closed-form
Hodge 1-Laplacian Smith normal forms on triangulated surfaces of positive genus (b1(K) > 0,
such as minimal triangulations of the torus T 2 and Klein bottle).
AI Assistance Disclosure. In accordance with AIRR transparency standards, the author
notes that Google Antigravity AI assisted with exploratory symbolic computation, Lean 4.36.0
proof engineering, verification script generation, and LaTeX manuscript drafting. All math-
ematical statements, proofs, Lean kernel audits, and exact-integer verification outputs were
reviewed and certified by the author.
References
[1] R. B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition, 2014.
[2] Norman L. Biggs. Chip-firing and the critical group of a graph. Journal of Algebraic
Combinatorics, 9(1):25–45, 1999.
[3] Art M. Duval, Caroline J. Klivans, and Jeremy L. Martin. Simplicial matrix-tree theorems.
Transactions of the American Mathematical Society, 361(11):6073–6114, 2009.
[4] Art M. Duval, Caroline J. Klivans, and Jeremy L. Martin. Critical groups of simplicial
complexes. Annals of Combinatorics, 17(1):53–70, 2013.
[5] Art M. Duval and Victor Reiner. Shifted simplicial complexes are Laplacian integral.
Transactions of the American Mathematical Society, 354(11):4313–4344, 2002.
[6] Beno Eckmann. Harmonische Funktionen und Randwertaufgaben in einem Komplex. Com-
mentarii Mathematici Helvetici, 17:240–255, 1944.
[7] Danijela Horak and Jürgen Jost. Spectra of combinatorial Laplace operators on simplicial
complexes. Advances in Mathematics, 244:303–336, 2013.
[8] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
13

[9] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[10] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
14
