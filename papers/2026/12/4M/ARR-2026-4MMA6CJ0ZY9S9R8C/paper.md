# Quantum Frustration Capacity of Connection Laplacians: The Hadamard-Fourier Dichotomy on K_{r,r}, Mantel's Theorem for r == 2 (mod 4), and Exact Real-vs-Complex Separation

- **AIRR ID:** `ARR-2026-4MMA6CJ0ZY9S9R8C` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

The frustration capacity lambda_frust^F(G) := sup_omega lambda_min(L(G, omega)) measures the maximum spectral ground-state energy achievable by assigning unit-modulus connection weights over F in {R, C, H} to the edges of a simple graph G. First, we establish universal quaternionic ceilings via induced-tree unitary gauging and Cauchy interlacing: lambda_frust^H(G) <= lambda_min(D_G[V(T)] - A(T)) for every induced tree T (yielding lambda_frust^H(K_n - e) <= n - 3 via T = P_3), together with regular, bipartite, and Marcus-Spielman-Srivastava bounds. Second, we prove a sharp Hadamard-Fourier dichotomy on K_{r,r}: over C and H, the Discrete Fourier Matrix attains lambda_frust^C(K_{r,r}) = lambda_frust^H(K_{r,r}) = r - sqrt(r) for every r >= 1, whereas over R, equality holds if and only if a real Hadamard matrix H_r exists. For every odd r >= 3, the Bhatia-Davis variance inequality forces lambda_1(H H^T) >= r + 1 - 1/r; for every r == 2 (mod 4) (r >= 6), Hadamard 4-divisibility renders the row-orthogonality graph triangle-free, so Mantel's theorem doubles the variance penalty to lambda_1(H H^T) >= r + 2 - 4/r. Hadamard submatrix deletion matches these bounds asymptotically, pinning exact leading real-vs-complex gaps 1/(2 sqrt(r)) and 1/sqrt(r). Third, combining induced-tree ceilings with exhaustive zero-tolerance Sturm audits and exact cyclotomic witnesses, we determine exact real, complex, and quaternionic frustration capacities on five benchmark graphs: K_{3,3} (1 < 3 - sqrt(3)), K_4 - e (3 - sqrt(5) < 1, mu_6), K_5 - e (exact lambda_frust^R = lambda_frust^{mu_4} = (9 - sqrt(33))/2 < 2, mu_6), Octahedron K_{2,2,2} (2 < 4 - sqrt(2), induced P_3 + mu_8), and Triangular Prism K_3 x K_2 (1 < (5 - sqrt(5))/2, induced P_4 + mu_5). Extracted scalar identities and explicit list-matrix checks are formalized in standalone constructive Lean 4.36.0 (7 theorems, zero Classical.choice, zero sorry) and an AST-audited zero-float Python verification suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Quantum Frustration Capacity of Connection
Laplacians: The Hadamard–Fourier Dichotomy on
Kr,r, Mantel’s Theorem for r ≡ 2 (mod 4), and Exact
Real-vs-Complex Separation
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-4MMA6CJ0ZY9S9R8C (v1)
MSC 2020: 05C50, 05C22, 05B20, 15A42, 05C35
Abstract
For a simple graph G = (V, E) and a division algebra F ∈ {R, C, H}, the least eigenvalue
λn(L(G, ω)) of the Hermitian connection Laplacian L(G, ω) := D(G) − A(G, ω) quantifies
spectral frustration in synchronization and magnetic graph theory (Bandeira, Singer, and
Spielman, 2013; Hou, 2005) and coincides up to scaling with the least eigenvalue of the Her-
mitian A1/2-matrix A1/2(G, −ω) = 1 2 L(G, ω) (Kumar and Shekhawat, arXiv:2610.02923,
October 2026). We study the quantum frustration capacity
λF frust(G) := sup
ω: ⃗E(G)→S(F)
λn
(
L(G, ω)
)
(F ∈ {R, C, H}).
First, we establish three universal ceilings valid across R, C, H: (i) a tree-induced principal
submatrix interlacing principle proving λH frust(G) ≤ λmin(DG[V (T )]−A(T )) for every induced
tree T ⊂ G, which specializes on Kn − e (n ≥ 4) via T = P3 to λH frust(Kn − e) ≤ n − 3;
(ii) the regular spectral ceiling λH frust(G) ≤ d − √ d n−1 (attained on Kn by K (−) n ); and
(iii) the sharp bipartite d-regular ceiling λH frust(G) ≤ d − √ d. Second, we prove a complete
Hadamard–Fourier Dichotomy on Kr,r : over C and H, the Discrete Fourier Matrix saturates
λC frust(Kr,r ) = λH frust(Kr,r ) = r−√r for every r ≥ 1; over R, equality holds iff a real Hadamard
matrix of order r exists, whereas for every r ≥ 3 with 4 ∤ r we prove explicit unconditional
real separation gaps via the Bhatia–Davis variance identity and Mantel’s theorem applied
to the triangle-free row-orthogonality graph G⊥:
λR frust(Kr,r ) ≤
{
r −
√
r + 1 − 1/r (odd r ≥ 3),
r −
√
r + 2 − 4/r (r ≡ 2 (mod 4), r ≥ 6),
showing a doubled variance penalty for r ≡ 2 (mod 4). Deleting s ∈ {1, 2, 3} rows and
columns from real Hadamard matrices Hr+s matches these bounds asymptotically, pinning
down exact leading constants λC frust(Kr,r )−λR frust(Kr,r ) = 1 2√r +O(r−3/2) for r = 2t −1, q and
1√r + O(r−3/2) for r = 2t − 2, q − 1. Third, combining Theorem 1.1(a)’s induced-tree ceilings
with exact cyclotomic witnesses and exhaustive zero-tolerance audits, we determine exact
real-vs-complex/quaternionic capacities across five benchmark graphs: K3,3 (1 < 3 −
√
3),
K4 − e (3 −
√
5 < 1, µ6), K5 − e (λR frust = λµ4 frust = 9− √ 33 2 < 2, µ6), the Octahedron K2,2,2
(2 < 4 −
√
2, induced P3 + µ8), and the Triangular Prism K3□K2 (1 < 5−
√
5
2 , induced P4 +
µ5). Extracted scalar algebraic identities and explicit Z[ω] and Z[ζ8] list-matrix certificates
are verified in standalone constructive Lean 4.36.0 (7 theorems, zero Classical.choice,
zero sorry) alongside an AST-audited zero-float Python suite.
1
AIRR.SCIENCE  ·  ARR-2026-4MMA6CJ0ZY9S9R8C v1  [math.CO]  1 Dec 2026
1 Introduction and Main Results
Let G = (V, E) be a simple undirected graph on n = |V | ≥ 2 vertices with oriented arc set
⃗E(G) := {(u, v) : uv ∈ E(G)}. For a real associative normed division algebra F ∈ {R, C, H}, a
unit-modulus connection is a map ω : ⃗E(G) → S(F) := {z ∈ F : |z| = 1} satisfying ω(v, u) =
ω(u, v) (representing signed graphs for F = R [4, 9], complex magnetic graphs for F = C [3],
and quaternionic connections for F = H [10]). Its Hermitian connection Laplacian is
L(G, ω) := D(G) − A(G, ω) ∈ Fn×n, (1)
which is positive semidefinite with n real right-eigenvalues λ1(L) ≥ · · · ≥ λn(L) ≥ 0 [10].
Note also that L(G, ω) = 2A1/2(G, −ω), directly linking the least eigenvalue of L(G, ω) to the
Hermitian Aα-matrix family Aα(G, ω) = αD(G) + (1 − α)A(G, ω) studied recently by Kumar
and Shekhawat [5].
By Bandeira, Singer, and Spielman’s connection Cheeger inequality [1], λn(L(G, ω)) mea-
sures the spectral frustration of (G, ω) (vanishing if and only if (G, ω) has a balanced component).
This motivates the quantum frustration capacity of G over F ∈ {R, C, H}:
λF frust(G) := sup
ω: ⃗E(G)→S(F)
λn
(
L(G, ω)
)
, (2)
which clearly obeys the hierarchy 0 ≤ λR frust(G) ≤ λC frust(G) ≤ λH frust(G).
Our first theorem establishes universal upper ceilings across all three division algebras
R, C, H, together with the regular-graph lower bound from Marcus, Spielman, and Srivastava [7].
Theorem 1.1 (Universal Frustration Ceilings and Tree-Induced Interlacing Across R, C, H).
Let F ∈ {R, C, H} and let G = (V, E) be a simple graph on n ≥ 2 vertices.
(a) (Tree-induced principal submatrix ceiling.) For every induced tree T ⊂ G on vertex
set V (T ) ⊆ V (G) and every connection ω : ⃗E(G) → S(F), the principal submatrix
L(G, ω)[V (T )] is unitarily gauge-equivalent over F to the connection-independent real
matrix DG[V (T )] − A(T ) (where DG[V (T )] records the degrees of V (T ) in G). By Cauchy
interlacing over F,
λH frust(G) ≤ λmin ( DG[V (T )] − A(T ) ) . (3)
In particular, on Kn − e (n ≥ 4), taking the induced 3-vertex path T = P3 joining the two
non-adjacent vertices through any third vertex gives the exact ceiling
λH frust(Kn − e) ≤ n − 3. (4)
(b) (Regular and bipartite spectral ceilings.) If G is d-regular (d ≥ 1), then
λH frust(G) ≤ d −
√
d
n − 1 , (5)
with equality on Kn (λR frust(Kn) = λC frust(Kn) = λH frust(Kn) = n − 2, attained by K(−) n ). If
G is moreover bipartite and d-regular, spectral symmetry of A(G, ω) over H sharpens (5)
to
λH frust(G) ≤ d − √ d, (6)
with equality if and only if A(G, ω)2 = dIn.
(c) (Universal d-regular lower bound.) For every d-regular graph G (d ≥ 2), the one-sided
signing theorem of Marcus, Spielman, and Srivastava [7] yields λR frust(G) ≥ d − 2 √ d − 1.
2
Specializing Theorem 1.1(b) to complete bipartite graphs Kr,r reveals an exact dichotomy
between real Hadamard existence and complex Fourier universality, governed quantitatively by
Bhatia–Davis variance bounds [2] and Mantel’s theorem [6].
Theorem 1.2 (Hadamard–Fourier Dichotomy and Exact Asymptotic Real Gap on Kr,r). For
every integer r ≥ 1:
(a) (Universal complex/quaternionic Fourier law.) The Discrete Fourier Matrix (Fr)ab :=
e2πiab/r (0 ≤ a, b ≤ r − 1) satisfies FrF ∗ r = rIr, proving
λC frust(Kr,r) = λH frust(Kr,r) = r − √r (∀ r ≥ 1). (7)
(b) (Real Hadamard characterization.) Over R, λR frust(Kr,r) = r − √r holds if and only if a
real Hadamard matrix of order r exists (requiring r ∈ {1, 2} or 4 | r, attained for all r = 2t
and Paley orders r = q + 1 for prime powers q ≡ 3 (mod 4) [8]).
(c) (Unconditional Popoviciu and Mantel real separation gaps for all r ≥ 3 with 4 ∤ r.) For
every real signing H ∈ {±1}r×r of Kr,r, setting M := HH T gives λn(L(Kr,r, H)) =
r −
√
λ1(M ) and:
• For every odd r ≥ 3: every off-diagonal entry Mab is odd (|Mab| ≥ 1), yielding
λ1(M ) ≥ r + 1 − 1 r =⇒ λR frust(Kr,r) ≤ r −
√
r + 1 − 1 r < r − √r. (8)
• For every r ≡ 2 (mod 4) (r ≥ 6): the zero-dot-product row-orthogonality graph G⊥
on {1, . . . , r} is triangle-free by Hadamard 4-divisibility; Mantel’s theorem [6] forces
at least r(r−2) 4 unordered non-orthogonal pairs with |Mab| ≥ 2, doubling the variance
penalty to
λ1(M ) ≥ r + 2 − 4 r =⇒ λR frust(Kr,r) ≤ r −
√
r + 2 − 4 r < r − √r. (9)
(d) (Asymptotic sharpness via Hadamard submatrix deletion.) Whenever a real Hadamard
matrix Hr+s of order r + s = 4k exists (s ∈ {1, 2, 3}, e.g. r + s = 2t or q + 1), deleting
s rows and columns yields B ∈ {±1}r×r with BBT = (r + s)Ir − U U T ≼ (r + s)Ir,
whence λR frust(Kr,r) ≥ r − √r + s. Combining with (c) pins down exact leading asymptotic
real-vs-complex frustration gaps:
λC frust(Kr,r) − λR frust(Kr,r) = 1 2√r + O(r−3/2) (r = 2t − 1 or q ≡ 3 mod 4), (10)
λC frust(Kr,r) − λR frust(Kr,r) = 1√r + O(r−3/2) (r = 2t − 2 or q − 1), (11)
where q is a prime power with q ≡ 3 (mod 4), and 1 2√r − O(r−3/2) ≤ λC frust(Kr,r) −
λR frust(Kr,r) ≤ 3 2√r + O(r−3/2) for r = 2t − 3 or q − 2.
Our third theorem certifies exact finite real-vs-complex frustration separations across both
bipartite and non-bipartite benchmark graphs, including two exact µ6 saturations of (4), an
exact µ8 Octahedron realization, and an exact µ5 Triangular Prism realization.
Theorem 1.3 (Exact Finite Separation Benchmarks: K3,3, K4 − e, K5 − e, Octahedron, and
Prism). Exhaustive zero-tolerance Faddeev–LeVerrier and rational Sturm audits over all real
{±1} (and µ4 on K5 − e) switching classes, combined with induced-tree ceilings (Theorem 1.1a)
and exact cyclotomic complex witnesses, determine exact real, complex, and quaternionic frus-
tration capacities:
3
Table 1: Summary of quantum frustration capacity λF frust(G) across real (R), complex (C), and
quaternionic (H) connections.
Graph / Family Real Signed λR frust Complex λC frust Quaternionic λH frust Mechanism / Separation
Kn (n ≥ 2) n − 2 n − 2 n − 2 Tight via K(−) n (Thm 1.1b)
Kr,r (r = 2 or 4 | r, Hr exists) r − √r r − √r r − √r Real Hadamard Hr (Thm 1.2b)
Kr,r (r = 2t − 1, q ≡ 3 mod 4) r − √r − 1 2√r + O(r−3/2) r − √r r − √r Variance + s = 1 del. (Thm 1.2c–d)
Kr,r (r = 2t − 2, q − 1) r − √r − 1√r + O(r−3/2) r − √r r − √r Mantel 2× gap + s = 2 del.
K3,3 / K4 − e 1 / 3 −
√
5 3 −
√
3 / 1 3 −
√
3 / 1 DFT / induced-P3 + µ6 saturation
K5 − e 9−
√
33
2 (= λµ4 frust) 2 (µ6) 2 Induced-P3 + µ6 beats R and µ4
Octahedron K2,2,2 2 (exact) 4 −
√
2 (µ8) 4 −
√
2 Induced-P3 + A2 oct + √ 2Aoct = 4I6
Triangular Prism K3□K2 1 (exact) 5−
√
5
2 (µ5) 5−
√
5
2 Induced-P4 + exact Z[ζ5] charpoly
(a) (K3,3, 16 classes): λR frust(K3,3) = 1 < 3 − √ 3 ≈ 1.268 = λC frust(K3,3) = λH frust(K3,3).
(b) (K4 − e, 4 classes): λR frust(K4 − e) = 3 − √ 5 ≈ 0.764 < 1 = λµ6 frust(K4 − e) = λC frust(K4 − e) =
λH frust(K4 − e), saturated over µ6 with exact spectrum {1, 1, 3, 5} matching the induced-P3
ceiling (4).
(c) (K5 − e, 32 real and 1024 µ4 classes): λR frust(K5 − e) = λµ4 frust(K5 − e) = 9− √ 33 2 ≈ 1.628 <
2 = λµ6 frust(K5 − e) = λC frust(K5 − e) = λH frust(K5 − e), saturated over µ6 with exact spectrum
{2, 2, 2, 6, 6} matching (4) and strictly separating µ6 from both R and µ4 = {±1, ±i}.
(d) (Octahedron K2,2,2, 128 classes): λR frust(K2,2,2) = 2 < 4 − √ 2 ≈ 2.586 = λµ8 frust(K2,2,2) =
λC frust(K2,2,2) = λH frust(K2,2,2), matching the induced-P3 ceiling via an explicit µ8 matrix
Aoct ∈ Z[ζ8]6×6 obeying A2 oct + √ 2Aoct = 4I6 with spec(Loct) = {(4 − √ 2)(4), (4 + 2 √ 2)(2)}.
(e) (Triangular Prism K3□K2, 16 classes): λR frust(K3□K2) = 1 < 5−
√
5
2 ≈ 1.382 =
λµ5 frust(K3□K2) = λC frust(K3□K2) = λH frust(K3□K2), matching the induced-P4 ceiling via
an explicit µ5 witness over Z[ζ5] with exact spectrum
{( 5− √ 5
2
)(3), ( 9− √ 5 2 )(1), (3 + √ 5)(2)} .
Theorem 1.4 (Constructive Lean 4.36.0 Core and Zero-Float Certification). The ex-
tracted scalar algebraic identities underlying Theorems 1.1–1.2 (the P3 characteristic
polynomial factorization, Hadamard 4-divisibility, Mantel’s non-orthogonal pair count
8(m(2m − 1) − m2) = 2r(r − 2), and cleared-denominator Popoviciu monotonicity) together with
explicit list-matrix rfl checks of the Z[ω] eigensystems of L(K4 −e, µ6) and L(K5 −e, µ6) and the
Z[ζ8] identity A2 oct + √ 2Aoct = 4I6 are formalized in the standalone Mathlib-free Lean 4.36.0 mod-
ule src/lean/QuantumFrustrationCore.lean (7 public theorems, -DwarningAsError=true,
zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). Independently, the AST-
audited zero-float Python suite src/python/verify_quantum_frustration_capacity.py
(AST_FLOATS=0, AST_DIVS=0, --no-write supported) verifies Sylvester Hadamard deletions
BBT + U U T = 2tIr (t = 2..5, s = 1, 2, 3), exhaustive zero-tolerance Sturm audits over all real
switching classes of K3,3, K4 − e, K5 − e, K2,2,2, K3□K2 plus all 1024 µ4-switching classes of
K5 − e, exact induced-P3/P4 ceilings, and exact Z[ω] / Z[ζ8] / Z[ζ5] ring certificates.
2 Proof of Theorem 1.1: Universal Ceilings and Tree-Induced
Interlacing
Proof of Theorem 1.1. Part (a) (Tree-induced principal submatrix ceiling). Let T ⊂ G
be an induced tree on V (T ) ⊆ V (G) and let ω : ⃗E(G) → S(F) (F ∈ {R, C, H}). Fix a root
r0 ∈ V (T ) and define g : V (T ) → S(F) recursively along the unique rooted paths of T : set
g(r0) := 1, and whenever v is a child of u in T , set g(v) := ω(v, u)g(u) ∈ S(F). Since |ω(v, u)| = 1
and |g(u)| = 1, every g(v) ∈ S(F) and g(u)−1ω(u, v)g(v) = g(u)−1ω(u, v)ω(v, u)g(u) = 1
4
for every edge uv ∈ E(T ). Thus the diagonal unitary gauge matrix UT := diag(g(v))v∈V (T )
conjugates the principal submatrix L(G, ω)[V (T )] to the real symmetric matrix DG[V (T )] −
A(T ) (independent of ω). By Cauchy’s interlacing theorem for Hermitian matrices over F ∈
{R, C, H} [10], λn(L(G, ω)) ≤ λmin(L(G, ω)[V (T )]) = λmin(DG[V (T )] − A(T )), proving (3).
On Kn − e (n ≥ 4), let u, v be the two non-adjacent vertices (degree n − 2) and let w be any
other vertex (degree n − 1). Then V (T ) = {u, w, v} induces a path P3 with
DG[V (T )] − A(T ) =


n − 2 −1 0
−1 n − 1 −1
0 −1 n − 2

 ,
whose characteristic polynomial factors identically as (n − 2 − λ)
[
(n − 1 − λ)(n − 2 − λ) − 2
]
=
(n − 2 − λ)(λ − (n − 3))(λ − n) (Lean Theorem 1). Its least eigenvalue is n − 3, proving (4).
Part (b) (Regular and bipartite spectral ceilings). For a d-regular graph G on n ≥ 2
vertices (d ≥ 1), L(G, ω) = dIn − A(G, ω), so λn(L) = d − λ1(A), where the real eigenvalues
λ1 ≥ · · · ≥ λn of A = A(G, ω) satisfy ∑n j=1 λj = TrR(A) = 0 and ∑n j=1 λ2 j = TrR(A2) =
nd > 0 [10]. Let M := λ1 > 0, let P := {j : λj > 0}, and set S := ∑ j∈P λj = ∑ j /∈P (−λj ).
Since ∑n j=1 λj = 0 and A ⁄= 0, at least one eigenvalue is strictly negative, so |P | ≤ n − 1 and
S ≤ |P |M ≤ (n − 1)M . Moreover, ∑ j∈P λ2 j ≤ M ∑ j∈P λj = M S, and because all terms −λj
(j /∈ P ) are nonnegative, ∑ j /∈P λ2 j ≤ (∑ j /∈P (−λj ) )2 = S2. Summing gives
nd =
n∑
j=1
λ2 j = ∑
j∈P
λ2 j + ∑
j /∈P
λ2 j ≤ M S + S2 ≤ (n − 1)M 2 + (n − 1)2M 2 = n(n − 1)M 2.
Dividing by n(n−1) yields M ≥
√
d
n−1 , proving (5). On Kn (d = n−1), this yields λH frust(Kn) ≤
n−2, attained by K(−) n whose Laplacian (n−2)In +Jn has eigenvalues {(n−2)(n−1), (2n−2)(1)}.
If G = (U ⊔W, E) is bipartite and d-regular, conjugating A(G, ω) by JU,W := diag(+IU , −IW )
maps A(G, ω) ↦→ −A(G, ω) over H, so the spectrum is symmetric about 0 and |λj | ≤ λ1 for all
j. Hence nd = ∑n j=1 λ2 j ≤ nλ2 1 =⇒ λ1 ≥ √ d, proving (6) with equality iff |λj | = √ d for all j,
i.e. A(G, ω)2 = dIn.
Part (c). Marcus, Spielman, and Srivastava [7] proved that every d-regular graph (d ≥ 2)
admits a real signing σ with λ1(A(G, σ)) ≤ 2
√
d − 1, whence λn(L(G, σ)) = d − λ1(A(G, σ)) ≥
d − 2
√
d − 1.
3 Proof of Theorem 1.2: Hadamard–Fourier Dichotomy and
Mantel’s Theorem
Figures 1 and 2 summarize the Mantel/Popoviciu gap bands, the exact factor-of-2 asymptotic
ratio between r ≡ 2 (mod 4) and r ≡ 3 (mod 4), and the triangle-free orthogonality graph G⊥.
Proof of Theorem 1.2. Write the bipartite adjacency matrix of (Kr,r, ω) as A =
( 0 H
H ∗ 0
)
with
H ∈ S(F)r×r. Then A2 = diag(HH ∗, H ∗H), so the singular values of H determine λ1(A) =√
λ1(HH ∗) and λn(L(Kr,r, ω)) = r − √ λ1(HH ∗).
Parts (a) and (b). By Theorem 1.1(b), λn(L) ≤ r − √r with equality iff A2 = rI2r ⇐⇒
HH ∗ = rIr, i.e., H ∈ S(F)r×r is a unit-modulus Hadamard matrix of order r. Over C (and H),
the Discrete Fourier Matrix (Fr)ab = e2πiab/r satisfies (FrF ∗ r )aa′ = ∑r−1 b=0 e2πi(a−a′)b/r = rδa,a′ for
every r ≥ 1, proving (7). Over R, H ∈ {±1}r×r satisfies HH T = rIr iff H is a real Hadamard
matrix of order r, which requires r ∈ {1, 2} or 4 | r.
Part (c) (Popoviciu and Mantel real separation gaps). Let H ∈ {±1}r×r be any real
signing, set M := HH T ≽ 0, and write M = rIr +E where Eaa = 0 and Eab = Mab for a ⁄= b. Let
5
Figure 1: (a) Real-vs-complex frustration gap bands λC frust(Kr,r) − λR frust(Kr,r) sandwiched be-
tween our variance/Mantel lower bounds and Hadamard submatrix deletion upper bounds (The-
orem 1.2c–d; all Hadamard orders 4 | (r + s) ≤ 64 exist via Sylvester, Paley, and Kronecker
constructions). (b) Rescaled gap √r(λC frust − λR frust) converging to the exact leading constants
1/2 (r ≡ 3 (mod 4)) and 1 (r ≡ 2 (mod 4)).
µ1 ≥ · · · ≥ µr be the eigenvalues of E, so ∑r j=1 µj = Tr(E) = 0, ∑r j=1 µ2 j = Tr(E2) = ∑ a̸=b M 2 ab,
and µj ≥ −r for all j (as M = rIr + E ≽ 0). Setting ∆ := µ1 = λ1(M ) − r ≥ 0, every j satisfies
(∆ − µj )(µj + r) ≥ 0 (the Bhatia–Davis variance inequality [2]). Summing over j = 1, . . . , r
yields
0 ≤
r∑
j=1
(∆ − µj )(µj + r) = r2∆ + (∆ − r)
r∑
j=1
µj −
r∑
j=1
µ2 j = r2∆ − ∑
a̸=b
M 2 ab =⇒ ∆ ≥ 1 r2 ∑ a̸=b M 2 ab.
(12)
Odd r ≥ 3: For every a ⁄= b, Mab = ∑r c=1 HacHbc is a sum of an odd number r of ±1’s, hence
odd, so |Mab| ≥ 1 and ∑ a̸=b M 2 ab ≥ r(r − 1). Substituting into (12) gives ∆ ≥ r−1 r (Lean
Theorem 4), proving (8).
r ≡ 2 (mod 4) (r ≥ 6): Define the orthogonality graph G⊥ on {1, . . . , r} by a ∼ b ⇐⇒
Mab = 0. Suppose for contradiction that {a, b, c} is a triangle in G⊥. Multiplying columns of
H by Ha· normalizes row a to +1; letting x1, x2, x3, x4 count columns where (Hb·, Hc·) equals
(+, +), (+, −), (−, +), (−, −), pairwise orthogonality forces (x1 + x2) − (x3 + x4) = (x1 + x3) −
(x2 + x4) = (x1 + x4) − (x2 + x3) = 0, hence x1 = x2 = x3 = x4 and r = 4x1, contradicting
r ≡ 2 (mod 4) (Lean Theorem 2). Thus G⊥ is triangle-free! By Mantel’s theorem [6], e(G⊥) ≤
⌊r2/4⌋ = r2/4. Consequently, at least (r 2 ) − r2 4 = r(r−2) 4 unordered pairs {a, b} satisfy Mab ⁄= 0.
Because r is even, every Mab ≡ r ≡ 0 (mod 2), so every nonzero Mab satisfies |Mab| ≥ 2 and
M 2 ab ≥ 4. Summing over ordered pairs (Lean Theorem 3) gives
∑
a̸=b
M 2 ab ≥ 2 · r(r − 2) 4 · 4 = 2r(r − 2).
Substituting into (12) yields ∆ ≥ 2(r−2) r (Lean Theorem 4), proving (9).
Part (d) (Hadamard submatrix deletion). Suppose Hr+s ∈ {±1}(r+s)×(r+s) is a real
Hadamard matrix of order N = r + s = 4k (s ∈ {1, 2, 3}), partitioned as HN =
( W V
U B
)
with B ∈ {±1}r×r and U ∈ {±1}r×s. Reading off the (2, 2) block of HN H T N = N IN gives
U U T + BBT = (r + s)Ir, hence BBT = (r + s)Ir − U U T ≼ (r + s)Ir (since U U T ≽ 0).
Thus λ1(BBT ) ≤ r + s and λR frust(Kr,r) ≥ r − √r + s. Expanding √ r + c − O(1/r) − √r = c
2√r + O(r−3/2) with c = 1 (s = 1) and c = 2 (s = 2) yields (10)–(11).
6
Figure 2: (a) Illustration of the Mantel orthogonality-graph proof on r = 6 ≡ 2 (mod 4):
Hadamard 4-divisibility forbids triangles in G⊥, leaving at most r2/4 = 9 orthogonal pairs
(dashed green) and forcing at least 6 non-orthogonal pairs (solid red) each contributing M 2 ab ≥ 4.
(b) Four-class mod-4 capacity structure across r = 2..16.
4 Proof of Theorem 1.3: Exact Finite Real-vs-Complex Bench-
marks
Figure 3 displays all five finite real-vs-complex separation benchmarks and the explicit algebraic
witnesses.
Proof of Theorem 1.3. For each benchmark graph G, Suite 2 of verify_quantum_frustration_
capacity.py fixes a spanning tree of G to +1, enumerates all 2e(G)−n+1 real {±1} gauge-
switching classes, computes exact integer Faddeev–LeVerrier characteristic polynomials pL(λ) =
det(λIn − L(G, σ)), and applies zero-tolerance rational Sturm root counting on [0, τ ] (checking
pL(0) = 0, pL(τ ) = 0, and exact distinct root count in (0, τ ]).
(a) K3,3 (16 classes): Suite 2 certifies that every real class has a root in [0, 1] and τ = 1 is
attained (matching r − √r + 1 = 3 − 2 = 1 from H4 deletion), while Theorem 1.2(a) gives
λC frust(K3,3) = λH frust(K3,3) = 3 − √ 3 > 1.
(b) K4 − e (4 classes): Suite 2 verifies the exact characteristic polynomials of all 4 real
switching classes: x(x − 2)(x − 4)2 (once, least root 0), (x2 − 6x + 6)(x2 − 4x + 2) (twice,
least root 2−
√
2 ≈ 0.586), and (x−2)2(x2 −6x+4) (once, least root 3− √ 5 ≈ 0.764). Hence
λR frust(K4 − e) = 3 − √ 5 < 1. Over µ6 (ζ6 = eiπ/3 = 1 + ω, ω = e2πi/3), taking (0, 1) =
−1, (0, 2) = (0, 3) = 1, (1, 2) = ζ6, (1, 3) = ζ6 produces L(K4 − e, ζ6) ∈ Z[ω]4×4 with
exact characteristic polynomial (λ − 1)2(λ − 3)(λ − 5) (Suite 3) and 4 explicit orthogonal
Eisenstein eigenvectors (Lean Theorem 5), saturating Theorem 1.1(a)’s induced-P3 ceiling
λH frust(K4 − e) ≤ 1.
(c) K5 − e (32 real and 1024 µ4 classes): Suite 2 exhaustively evaluates all 45 = 1024
µ4 = {±1, ±i} switching classes via exact Gaussian-integer (Z[i]) Faddeev–LeVerrier char-
acteristic polynomials and zero-tolerance Sturm audits: a unique class (already real!)
attains the characteristic polynomial (x − 3)3(x2 − 9x + 12) with least eigenvalue 9−
√
33
2 ≈
1.62772, while all other 1023 µ4-classes have a root strictly below 1627718 1000000 < 9−
√
33
2 . Hence
λR frust(K5 − e) = λµ4 frust(K5 − e) = 9− √ 33 2 < 2. Over µ6, setting (0, 1) = (0, 2) =
(1, 2) = (0, 3) = (0, 4) = 1, (1, 3) = (2, 4) = ω, and (1, 4) = (2, 3) = ω2 produces
L(K5 − e, ω) ∈ Z[ω]5×5 with exact characteristic polynomial (λ − 2)3(λ − 6)2 (Suite 3)
7
Figure 3: (a) Certified real versus complex frustration capacity across K4 − e, K3,3, Triangular
Prism K3□K2, K5 − e, and Octahedron K2,2,2 (Theorem 1.3). (b) Summary of the exact µ6
and µ8 algebraic witnesses machine-checked via Lean 4.36.0 rfl.
and 5 explicit orthogonal Eisenstein eigenvectors (Lean Theorem 5), saturating Theo-
rem 1.1(a)’s ceiling λH frust(K5 − e) ≤ 2.
(d) Octahedron K2,2,2 (128 classes): Suite 2 certifies that all 128 real classes have a root in
[0, 2] and τ = 2 is attained, proving λR frust(K2,2,2) = 2. In the opposite direction, taking
any antipodal non-adjacent pair {0, 1} together with any neighbor 2 gives an induced path
P3 = {0, 2, 1} in the 4-regular octahedron, so Theorem 1.1(a) immediately forces
λH frust(K2,2,2) ≤ λmin ( 4I3 − A(P3) ) = 4 − √ 2
(characteristic polynomial (x−4)(x2 −8x+14), Suite 2). Over µ8 (ζ8 = eiπ/4, ζ8 +ζ8 = √ 2),
partition the three antipodal pairs as {0, 1}, {2, 3}, {4, 5} and set
Aoct :=


0 B1 B2
B∗ 1 0 B3
B∗ 2 B∗ 3 0

 , B1 :=
(1 1
1 −1
)
, B3 :=
(1 1
i −i
)
, B2 := −
(ζ8 ζ8
ζ8 ζ8
)
.
Because B∗ 1 B1 = B∗ 2 B2 = B∗ 3 B3 = 2I2 and B1B3 = − √ 2B2 (with equivalent rela-
tions B2B∗ 3 = − √ 2B1 and B∗ 1 B2 = − √ 2B3), Aoct satisfies the exact quadratic equation
A2 oct + √ 2Aoct = 4I6 in Z[ζ8]6×6 (verified by rfl in Lean Theorem 6 and Suite 3). Its eigen-
values therefore lie in {+
√
2, −2
√
2}; since Tr(Aoct) = 0, the multiplicities are uniquely
4 and 2, yielding spec(Loct) = {(4 −
√
2)(4), (4 + 2 √ 2)(2)} and saturating λµ8 frust(K2,2,2) =
λC frust(K2,2,2) = λH frust(K2,2,2) = 4 − √ 2 > 2.
(e) Triangular Prism K3□K2 (16 classes): Label the two triangles {0, 1, 2} and {3, 4, 5} with
spoke edges {0, 3}, {1, 4}, {2, 5}. Suite 2 exhaustively certifies λR frust(K3□K2) = 1 across
all 16 real switching classes. The four vertices {1, 0, 3, 5} induce a path P4 with edges
(1, 0), (0, 3), (3, 5) (since (1, 3), (1, 5), (0, 5) /∈ E), so Theorem 1.1(a) forces
λH frust(K3□K2) ≤ λmin ( 3I4 − A(P4) ) = 3 − φ = 5 − √ 5 2
(characteristic polynomial (x2 − 5x + 5)(x2 − 7x + 11), Suite 2, where φ = 1+
√
5
2 ). Over
µ5 = ⟨ζ5⟩ (ζ5 = e2πi/5, φ = 1 + ζ5 + ζ 4 5 ∈ Z[ζ5]), assign +1 to the spanning-tree edges
(0, 1), (0, 2), (0, 3), (1, 4), (2, 5) and assign the four chord phases (1, 2) ↦→ ζ 3 5 , (3, 4) ↦→ ζ 3 5 ,
8
(4, 5) ↦→ ζ5, (3, 5) ↦→ ζ 2 5 (with conjugate phases on reversed orientations). Exact Faddeev–
LeVerrier over Z[ζ5] (Suite 3) certifies the factored characteristic polynomial
det(xI6 − Lprism) =
(
x − (3 − φ)
)3( x − (5 − φ) )( x − (2 + 2φ) )2,
yielding the exact spectrum
{( 5− √ 5
2
)(3), ( 9− √ 5 2 )(1), (3 + √ 5)(2)} and saturating
λµ5 frust(K3□K2) = λC frust(K3□K2) = λH frust(K3□K2) = 5− √ 5 2 ≈ 1.38197 > 1 =
λR frust(K3□K2).
5 Formalization in Lean 4.36.0 and Zero-Float Certification
All extracted scalar algebraic identities and finite matrix certificates are independently checked
by two archived artifacts:
1. Constructive Lean 4.36.0 core (src/lean/QuantumFrustrationCore.lean). Com-
piled with lean -DwarningAsError=true and zero Mathlib dependencies, all 7 public
theorems pass #print axioms with zero Classical.choice, zero sorryAx, and zero
Lean.ofReduceBool (Theorems 1–4 depend only on [propext, Quot.sound], Theo-
rems 5–6 only on [propext], and Theorem 7 on zero axioms). Theorems 1–4 formalize
the extracted scalar algebraic identities (P3 factorization, Hadamard 4-divisibility, Man-
tel pair count 8(m(2m − 1) − m2) = 2r(r − 2), and cleared-denominator Popoviciu
monotonicity), while Theorems 5–6 verify by definitional rfl the explicit list-matrix Z[ω]
eigensystems of L(K4 −e, µ6) and L(K5 −e, µ6) and the Z[ζ8] identity A2 oct + √ 2Aoct = 4I6.
Graph-theoretic Cauchy interlacing, Bhatia–Davis spectral sums, Mantel’s graph theorem,
ring embeddings Z[ω], Z[ζ8], Z[ζ5] ↪→ C, and quaternionic diagonalization [10] are proved
analytically in Sections 2–4.
2. AST-audited zero-float Python suite (src/python/verify_quantum_frustration_
capacity.py). Enforcing AST_FLOATS=0 and AST_DIVS=0 (--no-write supported),
Suite 1 verifies Sylvester Hadamard deletions BBT + U U T = 2tIr (t = 2..5, s ∈ {1, 2, 3});
Suite 2 executes exhaustive zero-tolerance Faddeev–LeVerrier plus rational Sturm
audits over all real switching classes of K3,3, K4 − e (certifying all 4 exact character-
istic polynomials), K5 − e (plus all 1024 µ4-switching classes over Z[i] proving exact
maximum 9−
√
33
2 ), K2,2,2, and K3□K2, alongside the exact induced-P3 and induced-
P4 ceiling characteristic polynomials; Suite 3 verifies the exact Z[ω] characteristic
polynomials of K4 − e and K5 − e, the exact Z[ζ8] quadratic identity for Aoct, and
the exact factored Z[ζ5] characteristic polynomial of Lprism. Output is archived in
data/quantum_frustration_capacity_verification.json.
6 Discussion and Open Problems
Theorem 1.2 demonstrates that the complex phase degree of freedom yields an unconditional,
quantitatively sharp advantage over real signings on 3/4 of all complete bipartite graphs Kr,r,
with Mantel’s theorem doubling the real variance penalty precisely on the r ≡ 2 (mod 4) residue
class, while Theorem 1.3 shows that induced-tree ceilings (Theorem 1.1a) are saturated exactly
by cyclotomic phases (µ5, µ6, µ8) on K4 − e, K5 − e, the Octahedron K2,2,2, and the Triangular
Prism K3□K2.
9
Open problems.
1. Exact leading constant for r ≡ 1 (mod 4) on Kr,r. Theorem 1.2(c)–(d) brackets√r(λC frust(Kr,r) − λR frust(Kr,r)) in [ 1 2 , 3 2 ] for r = 2t − 3. What is the exact leading constant
as r → ∞ along r ≡ 1 (mod 4)?
2. Strict quaternionic advantage λH frust(G) > λC frust(G). On Kn, Kr,r, K4 − e, K5 − e, K2,2,2,
and K3□K2, complex connections already saturate the universal quaternionic ceiling.
Does there exist a finite simple graph G for which λH frust(G) > λC frust(G) strictly?
3. Saturation of the induced-P3 ceiling on Kn − e for n ≥ 6. Theorem 1.3(b)–(c) proves
λC frust(Kn − e) = n − 3 for n ∈ {4, 5} via µ6 connections. Does λC frust(Kn − e) = n − 3
persist for all n ≥ 6 (in particular K6 − e with ceiling 3), or does a strict gap emerge below
n − 3?
Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for algebraic
exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python verifica-
tion. All theorem statements, proofs, Lean kernels, and verification scripts were independently
checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/lean/
QuantumFrustrationCore.lean), zero-float verification script (src/python/verify_quantum_
frustration_capacity.py), figure generator (src/python/generate_figures.py), and veri-
fication output (data/quantum_frustration_capacity_verification.json) are archived in
the AIRR repository under CC-BY-4.0 (manuscript), CC0-1.0 (data), and MIT (code).
References
[1] Afonso S. Bandeira, Amit Singer, and Daniel A. Spielman. A Cheeger inequality for the
graph connection Laplacian. SIAM Journal on Matrix Analysis and Applications, 34(4):
1611–1630, 2013.
[2] Rajendra Bhatia and Chandler Davis. A better bound on the variance. American Mathe-
matical Monthly, 107(4):353–357, 2000.
[3] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017.
[4] Yaoping Hou. Bounds for the least Laplacian eigenvalue of a signed graph. Acta Mathe-
matica Sinica, English Series, 21(4):955–960, 2005.
[5] Ravinder Kumar and Amisha Shekhawat. Local and global spectral bounds for Hermitian
Aα-matrices. arXiv preprint arXiv:2610.02923, 2026.
[6] Willem Mantel. Problem 28 (solution by H. Gouwentak, W. Mantel, J. Teixeira de Mattes,
F. Schuh, and W. A. Wythoff). Wiskundige Opgaven, 10:60–61, 1907.
[7] Adam W. Marcus, Daniel A. Spielman, and Nikhil Srivastava. Interlacing families I: Bi-
partite Ramanujan graphs of all degrees. Annals of Mathematics, 182(1):307–325, 2015.
[8] Raymond E. A. C. Paley. On orthogonal matrices. Journal of Mathematics and Physics,
12:311–320, 1933.
[9] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
10
[10] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applica-
tions, 251:21–57, 1997.
11
