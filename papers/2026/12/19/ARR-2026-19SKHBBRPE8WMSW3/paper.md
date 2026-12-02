# Mutually Unbiased Bases, Quaternionic Elevation of the Cameron-Goethals-Seidel-Shult -2 Threshold, and Exact Bloch-Sphere Dichotomy on Complete Multipartite Blowups Across R, C, H

- **AIRR ID:** `ARR-2026-19SKHBBRPE8WMSW3` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

The classical theorem of Cameron, Goethals, Seidel, and Shult (1976) classifies connected unweighted graphs with least adjacency eigenvalue lambda_min(G) >= -2 via generalized line graphs and root-system representations in E_8, and Chen, Liu, Shan, and Stanic (arXiv:2611.11870, November 2026) extend this classification to real marked and signed graphs. We determine the exact maximal least eigenvalue lambda_min^{F,max}(G) = max_{omega in Omega_F(G)} lambda_min(A(G,omega)) achievable by unit-modulus F-Hermitian edge-gain adjacency matrices across R, C, and H on complete multipartite blowups K_k[a] and hypercubes Q_d. First, we prove a universal H-ceiling lambda_min(A(K_k[a],omega)) <= -sqrt(a) and an exact equivalence: lambda_min^{F,max}(K_k[a]) = -sqrt(a) iff there exist k mutually unbiased bases MUB_F(k,a) in F^a, in which case A has exact two-eigenvalue spectrum {(k-1)sqrt(a)^(a), -sqrt(a)^((k-1)a)}. Second, via the right-H-invariant Hopf-Bloch map Phi: S(F^2) -> S^d, we prove the exact Bloch-sphere dichotomy lambda_min^{F,max}(K_k[2]) = -sqrt(2) iff k <= dim_R(F)+1 (k <= 2/R, k <= 3/C, k <= 5/H), together with exact real collapse lambda_min^{R,max}(K_k[2]) = -2 for all k >= 3 (exhaustive 128-class zero-float Sturm audit of K_3[2]) and strict separations R < C on K_3[2] and C < H on K_4[2], K_5[2] via explicit zero-denominator matrices in (Z[sqrt(2)] (x) H)^{2k x 2k}. Third, we prove sharp crossing of the CGSS -2 barrier on claw-rich non-line graphs: K_4[3] (-3 -> -sqrt(3) > -2 over Z[zeta_12], strictly blocked at <= -2 over R), K_5[4] (-4 -> -2 over {+-1, +-i} obeying A_20^2 = 6 A_20 + 16 I_20, strictly < -2 over R since max MUB_R(4) = 3), and hypercubes Q_d (Huang real signings saturating the universal H-ceiling -sqrt(d)), verified in constructive Lean 4.36.0 and zero-float exact rational Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Mutually Unbiased Bases, Quaternionic Elevation of
the Cameron–Goethals–Seidel–Shult −2 Threshold,
and Exact Bloch-Sphere Dichotomy on Complete
Multipartite Blowups Across R, C, H
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
The classical theorem of Cameron, Goethals, Seidel, and Shult (1976) classifies con-
nected unweighted graphs with least adjacency eigenvalue λmin(G) ≥ −2 via generalized
line graphs and root-system representations in E8, and recent work by Chen, Liu, Shan,
and Stanić (2026) extends this classification to real marked and signed graphs. Motivated
by these structural barriers, we determine the exact maximal least eigenvalue λF,max min (G) :=
maxω∈ΩF (G) λmin(A(G, ω)) achievable by unit-modulus F-Hermitian edge-gain adjacency ma-
trices across all three associative normed division algebras F ∈ {R, C, H} on complete mul-
tipartite blowups Kk[a] and hypercubes Qd. First, we prove a universal Cauchy-interlacing
ceiling λmin(A(Kk[a], ω)) ≤ −√a over H and establish an exact if-and-only-if characteriza-
tion: λF,max min (Kk[a]) = −√a if and only if there exist k mutually unbiased bases (MUB(k, a))
in Fa, in which case every attaining matrix has the exact two-eigenvalue spectrum {(k −
1)√a(a), −√a((k−1)a)}. Second, via the right-H-invariant Hopf–Bloch map Φ : S(F2) →
Sd ⊂ Rd+1 (d = dimR F ∈ {1, 2, 4}), we prove the exact Bloch-sphere dichotomy on cross-
polytopes Kk[2]: λF,max min (Kk[2]) = − √ 2 if and only if k ≤ dimR(F) + 1 (k ≤ 2 over
R, k ≤ 3 over C, k ≤ 5 over H). Combined with an exhaustive zero-float Faddeev–
LeVerrier and Sturm audit of all 128 real switching classes of K3[2], this proves exact
real collapse λR,max min (Kk[2]) = −2 for all k ≥ 3 and yields strict division-algebra separa-
tions R < C on K3[2] and C < H on both K4[2] and K5[2], realized by explicit zero-
denominator matrices in (Z[
√
2] ⊗ H)2k×2k. Third, we demonstrate sharp elevation across
the −2 barrier on claw-rich non-line graphs: on K4[3] (λu min = −3), a real K3,3 parity ob-
struction enforces λR,max min (Kk[3]) ≤ −2, whereas a Z[ζ12] four-MUB construction elevates
λC,max min (K4[3]) = − √ 3 > −2 strictly; on K5[4] (λu min = −4), we prove max MUBR(4) = 3 so
λR,max min (Kk[4]) < −2 (k ≥ 4), whereas a pure {±1, ±i}-gain five-MUB construction satisfies
A2 20 = 6A20 + 16I20 and hits λC,max min (K5[4]) = −2; and on hypercubes Qd, Huang’s real sign-
ings saturate the universal H-ceiling −
√
d, lifting Q3 and Q4 into the λmin ≥ −2 regime while
obstructing d ≥ 5 even over H. Core algebraic identities and finite certificates are machine-
checked in standalone constructive Lean 4.36.0 (zero sorryAx, zero Classical.choice) and
zero-float exact rational Python.
1 Introduction
The celebrated Cameron–Goethals–Seidel–Shult (CGSS) theorem [3] characterizes connected
unweighted simple graphs whose adjacency matrix satisfies λmin(A(G)) ≥ −2: every such graph
is either a generalized line graph (whose adjacency matrix arises as a Gram matrix in the root
system Dn) or one of finitely many exceptional graphs embedded in the root lattice E8 (having
1
AIRR.SCIENCE  ·  ARR-2026-19SKHBBRPE8WMSW3 v1  [Mathematics]  2 Dec 2026

at most 36 vertices and maximum degree at most 28). Extending this spectral threshold beyond
unweighted graphs, Chen, Liu, Shan, and Stanić [4] recently established a CGSS-type theorem
for marked and signed graphs, where each edge carries a real sign in {±1} [9].
A natural algebraic and spectral question immediately arises: when the edge weights are
promoted from real signs {±1} = S(R) to complex unit phases S(C) = U (1) [5] or unit quater-
nions S(H) = Sp(1) [10, 7], which graphs can be spectrally elevated above their unweighted
or real-signed least eigenvalue—and in particular, when can claw-rich non-line graphs with
λu min(G) ≤ −2 cross strictly above or onto the CGSS −2 barrier?
Definition 1.1 (F-Hermitian Gain Adjacency Matrices and Maximal Least Eigenvalue). Let
G = (V, E) be a finite simple graph on n = |V | vertices, and let F ∈ {R, C, H} with real dimension
d = dimR(F) ∈ {1, 2, 4} and unit sphere S(F) = {z ∈ F : |z| = 1}. An F-unitary gain function
on G assigns to each oriented edge (u, v) a weight ω(u, v) ∈ S(F) obeying ω(v, u) = ω(u, v);
denote the compact space of all such gains by ΩF(G) ∼= S(F)|E|. The associated F-Hermitian
gain adjacency matrix A(G, ω) ∈ Hn(F) has entries A(G, ω)uv = ω(u, v) if {u, v} ∈ E and 0
otherwise. By Zhang [10, Section 4 and Corollary 6.2], the real-algebra embedding χC : Hn×n →
C2n×2n maps Hn(H) to complex Hermitian matrices whose eigenvalues come in identical pairs;
thus A(G, ω) has n real right eigenvalues λ1 ≥ · · · ≥ λn = λmin(A(G, ω)) (matching the distinct
multiplicities of χC(A(G, ω)) halved). We define the F-maximal least eigenvalue
λF,max min (G) := max ω∈ΩF(G) λmin(A(G, ω)),
and write λu min(G) := λmin(A(G, +1)) for the unweighted graph. Clearly λu min(G) ≤ λR,max min (G) ≤
λC,max min (G) ≤ λH,max min (G).
Let Kk[a] denote the complete k-partite blowup graph with k ≥ 2 independent parts of
equal size a ≥ 1 (n = ka vertices, (k − 1)a-regular,
(k
2
)
a2 edges, and unweighted spectrum
{(k − 1)a(1), 0(k(a−1)), −a(k−1)}, so λu min(Kk[a]) = −a). When a = 2, Kk[2] is the k-dimensional
cross-polytope (cocktail-party) graph, which sits right on the CGSS boundary λu min(Kk[2]) = −2.
When a ≥ 3, Kk[a] contains induced claws K1,3 and lies strictly below −2 (λu min(Kk[a]) = −a ≤
−3). Recall that k orthonormal bases represented by unitary matrices U1, . . . , Uk ∈ U (a, F)
(meaning U ∗ r Ur = Ia) are mutually unbiased—written MUBF(k, a)—if every entry of U ∗ r Us
(r ⁄= s) has modulus 1/√a [8, 1, 2].
1.1 Main Results
Theorem 1.1 (Universal MUB–CGSS Equivalence on Complete Multipartite Blowups). Let
F ∈ {R, C, H}, k ≥ 2, and a ≥ 1.
(a) Universal H-Ceiling: For every ω ∈ ΩH(Kk[a]),
λmin
(
A(Kk[a], ω)
)
≤ −√a.
(b) Exact MUB Characterization: Equality λF,max min (Kk[a]) = −√a holds if and only if
there exist k mutually unbiased bases MUBF(k, a) in Fa.
(c) Exact Two-Eigenvalue Rigidity: Whenever λmin(A(Kk[a], ω)) = −√a, the matrix
A = A(Kk[a], ω) has exact two-eigenvalue spectrum
spec(A) =
{
(k − 1)√a(a), −√a((k−1)a)}
and obeys the quadratic minimal polynomial A2 = (k − 2)√a A + (k − 1)a Ika.
2

Theorem 1.2 (Exact Bloch-Sphere Dichotomy on Kk[2] and Strict R < C < H Separations).
For every division algebra F ∈ {R, C, H} of real dimension d = dimR(F) ∈ {1, 2, 4} and every
integer k ≥ 2:
(a) Exact Hopf–Bloch Threshold:
λF,max min (Kk[2]) = − √ 2 ⇐⇒ k ≤ dimR(F) + 1 (k ≤ 2/R, k ≤ 3/C, k ≤ 5/H),
and whenever k ≥ dimR(F) + 2, compactness forces the strict inequality λF,max min (Kk[2]) <
−
√
2.
(b) Exact Real Collapse for All k ≥ 3: An exhaustive zero-float Faddeev–LeVerrier and
Sturm audit of all 27 = 128 real switching classes of K3[2] proves λR,max min (K3[2]) = −2. By
Cauchy interlacing on induced K3[2] subgraphs,
λR,max min (Kk[2]) = λu min(Kk[2]) = −2 for every k ≥ 3.
(c) Strict Division-Algebra Hierarchy with Explicit Zero-Denominator Certifi-
cates: Explicit scaled matrices M2k =
√
2 A(Kk[2], ωMUB) ∈ (Z[
√
2] ⊗ H)2k×2k satisfy
M 2 6 = 2M6 + 8I6 (over Z[ √ 2, i]), M 2 8 = 4M8 + 12I8, and M 2 10 = 6M10 + 16I10, establishing
strict separations:
on K3[2] : − 2 = λR,max min (K3[2]) < − √ 2 = λC,max min (K3[2]) = λH,max min (K3[2]),
on K4[2], K5[2] : − 2 = λR,max min (Kk[2]) ≤ λC,max min (Kk[2]) < − √ 2 = λH,max min (Kk[2]).
Theorem 1.3 (Quantum Elevation Across the CGSS −2 Barrier on Non-Line Graphs). Non-
line regular graphs with λu min(G) ≤ −3 exhibit sharp division-algebra transitions across the CGSS
−2 threshold:
(a) Strict R-vs-C Crossing on K4[3]: Every matrix B ∈ {±1}3×3 satisfies σmax(B) ≥ 2,
forcing λR,max min (Kk[3]) ≤ −2 for all k ≥ 2. Over C, four MUBs in C3 yield an explicit 12th-
root-of-unity gain matrix A12 ∈ Z[ζ12]12×12 obeying A2 12 = 2 √ 3 A12 + 9I12 and elevating
K4[3] (λu min = −3) strictly past −2:
λR,max min (K4[3]) ≤ −2 < − √ 3 = λC,max min (K4[3]) = λH,max min (K4[3]).
(b) Real Obstruction vs. Gaussian-Unit Boundary Attainment on K5[4]: The max-
imum number of real MUBs in R4 is 3 (only two normalized real Hadamard bases ex-
ist alongside I4), so Theorem 1.1 forces λR,max min (Kk[4]) < −2 strictly for every k ≥ 4.
Over C, five stabilizer MUBs in C4 produce a pure {±1, ±i}-gain matrix A20 ∈ H20(C)
satisfying A2 20 = 6A20 + 16I20, elevating K5[4] (λu min = −4) onto the CGSS boundary
λC,max min (K5[4]) = −2.
(c) Prime-Power Wootters–Fields Family and Hypercubes Qd: For every prime power
q and 2 ≤ k ≤ q + 1, Wootters–Fields MUBs [8] yield λC,max min (Kk[q]) = −√q, elevating
−q to −√q. On the d-dimensional hypercube Qd (λu min(Qd) = −d), bipartite symmetry
and Frobenius trace force the universal ceiling λmin(A(Qd, ω)) ≤ −
√
d over H, which is
already saturated over R by Huang’s recursive signing Hd (H 2 d = dI2d ) [6]; hence Q3
(−3 → −
√
3 > −2) and Q4 (−4 → −2) enter the CGSS regime over R, whereas Qd
(d ≥ 5) remains strictly below −2 even over H.
3

K2[2] K3[2] K4[2] K5[2] K6[2]
−2.2
−2.0
−1.8
−1.6
−1.4
−1.2
Maximal least eigenvalue λ, max min
ℂ < −√ 2 ℍ < −√ 2
(a) Exact Bloch-Sphere Dichotomy k ≤ dimℝ () + 1
CGSS barrier λmin = −2
Universal ceiling −√ 2 ≈ − 1.414
λℝ, max min (Kk[2]) (exact)
ℂ attains −√ 2  (k ≤ 3)
ℍ attains −√ 2  (k ≤ 5)
−4.0 −3.5 −3.0 −2.5 −2.0 −1.5
Least eigenvalue λmin (A(K3[2], ω))
0
5
10
15
20
25
30
35Number of switching classes
Real max = −2
(exact, 128/128) ℂ elevation
−√ 2 ≈ − 1.414
(b) Exhaustive Real Switching Audit of K3[2] vs. ℂ-MUB
ℂ-MUB M6/√ 2 : −√ 2
All 27 = 128 real classes
Figure 1: Exact Bloch-sphere MUB dichotomy on cross-polytopes Kk[2] (Theorem 1.2). (a)
Attainment of the universal −
√
2 ceiling occurs if and only if k ≤ dimR(F) + 1, yielding strict
separations R < C at k = 3 and C < H at k = 4, 5, while real signings collapse to −2 for all
k ≥ 3. (b) Exhaustive zero-float audit of all 128 real switching classes of K3[2] (14 distinct
characteristic polynomials; 19 classes attaining −2 exactly and 109 strictly below −2) compared
with the complex MUB elevation to −
√
2.
2 Proof of Theorem 1.1: Universal MUB–CGSS Equivalence
We work directly through the injective R-algebra homomorphism χC : Hm×n → C2m×2n of
Zhang [10, Section 4], defined by writing M = M1 + M2j (M1, M2 ∈ Cm×n) and setting
χC(M ) =
( M1 M2
−M2 M1
)
.
Crucially, χC(XY ) = χC(X)χC(Y ), χC(X ∗) = χC(X)∗, χC(In) = I2n, and for every H ∈ Hn(H)
the complex Hermitian matrix χC(H) ∈ H2n(C) has the same eigenvalues as H with doubled
multiplicities [10, Corollary 6.2]. In particular, H ≽ 0 over H (all right eigenvalues nonnegative)
is equivalent to χC(H) ≽ 0 in H2n(C), and Cauchy’s interlacing theorem applies verbatim to
principal submatrices of H via χC.
Proof of Theorem 1.1. Partition the vertex set of Kk[a] into its k independent parts of size a,
so that A = A(Kk[a], ω) ∈ Hka(F) has a × a block form Arr = 0 and Ars = Brs ∈ S(F)a×a
(r ⁄= s) with Bsr = B∗ rs.
(a) Universal ceiling. Fix any distinct parts r ⁄= s. The induced subgraph on parts
r and s is Ka,a, with principal submatrix Abip rs = ( 0 Brs B∗ rs 0 ) ∈ H2a(H). By the quaternionic
singular value decomposition [10, Theorem 7.2], Brs = U ΣV ∗ with U, V ∈ U (a, H) and Σ =
diag(σ1, . . . , σa) ≥ 0, so the eigenvalues of Abip rs are {±σm}a m=1. Computing the real trace of
B∗ rsBrs gives a∑
m=1
σ2 m = Re tr(B∗ rsBrs) =
a∑
p,q=1
|(Brs)pq|2 = a2,
because every entry of Brs lies on S(H). Consequently σmax(Brs) ≥ √a, hence λmin(Abip rs ) =
−σmax(Brs) ≤ −√a. Applying Cauchy interlacing to the principal submatrix χC(Abip rs ) of χC(A)
yields λmin(A) ≤ −√a.
(b, ⇒) Necessity of MUBF(k, a). Assume λmin(A) = −√a, so P := A + √a Ika ≽ 0,
equivalently χC(P ) ≽ 0. For each r ⁄= s, the 2a × 2a principal submatrix Prs =
( √aIa Brs
B∗ rs √aIa
)
4

satisfies χC(Prs) ≽ 0. Taking the complex Schur complement of the positive-definite top-left
block √a I2a yields
√a I2a − 1√a χC(Brs)∗χC(Brs) ≽ 0 =⇒ χC ( aIa − B∗ rsBrs ) ≽ 0.
However, tr
(
χC(aIa −B∗ rsBrs) ) = 2a2 −2 Re tr(B∗ rsBrs) = 2a2 −2a2 = 0. A positive semidefinite
complex Hermitian matrix with zero trace vanishes identically, and injectivity of χC forces
B∗ rsBrs = aIa for all 1 ≤ r ⁄= s ≤ k. (1)
Next, partition P into its first a × a block √a Ia, its top row block C = [B12, B13, . . . , B1k] ∈
Fa×(k−1)a, and its trailing (k − 1)a × (k − 1)a principal submatrix Prest. Taking the Schur
complement of χC(√a Ia) = √a I2a ≻ 0 inside χC(P ) ≽ 0 gives
χC(S) ≽ 0, where S := Prest − 1√a C∗C ∈ H(k−1)a(F).
For every r ∈ {2, . . . , k}, the (r, r) diagonal a × a block of S equals √a Ia − a−1/2B∗ 1rB1r = 0
by (1). Thus χC(S) ≽ 0 has trace zero, forcing χC(S) = 0 and hence S = 0. Reading off the
(r, s) off-diagonal block (2 ≤ r ⁄= s ≤ k) of S = 0 yields the exact cocycle identity
Brs = 1√a B∗ 1rB1s.
Set U1 := Ia ∈ U (a, F) and Ur := a−1/2B1r for 2 ≤ r ≤ k. By (1), each Ur satisfies U ∗ r Ur = Ia, so
Ur ∈ U (a, F). Moreover, for every 1 ≤ r ⁄= s ≤ k, U ∗ r Us = a−1/2Brs (for r = 1, U ∗ 1 Us = a−1/2B1s;
for s = 1, U ∗ r U1 = a−1/2B∗ 1r = a−1/2Br1). Since every entry of Brs has modulus 1, every entry
of U ∗ r Us has modulus 1/√a. Thus {U1, . . . , Uk} is a MUBF(k, a) family in Fa.
(b, ⇐) Suﬀiciency and (c) Two-Eigenvalue Rigidity. Conversely, suppose U1, . . . , Uk ∈
U (a, F) form a MUBF(k, a) family. Define Brs := √a U ∗ r Us for r ⁄= s; then every entry of
Brs lies in S(F) and Bsr = B∗ rs, defining ω ∈ ΩF(Kk[a]). Form the block row matrix W :=
[U1, U2, . . . , Uk] ∈ Fa×ka. Then W ∗W has Ia on diagonal a × a blocks and a−1/2Brs off-diagonal,
so
A + √a Ika = √a W ∗W.
Hence χC(A + √a Ika) = √a χC(W )∗χC(W ) ≽ 0, proving λmin(A) ≥ −√a (and equality by
part (a)). Since each square matrix Ur ∈ U (a, F) obeys χC(Ur)∗χC(Ur) = I2a, it also obeys
χC(Ur)χC(Ur)∗ = I2a and thus UrU ∗ r = Ia, giving W W ∗ = ∑k r=1 UrU ∗ r = kIa. Therefore,
(
A + √a Ika )2 = a W ∗(W W ∗)W = ka W ∗W = k√a ( A + √a Ika ) .
Expanding gives A2 = (k−2)√a A+(k−1)a Ika. Consequently every eigenvalue of χC(A+√a Ika)
is either k√a or 0; since tr(χC(A+√a Ika)) = 2ka√a, the multiplicity of k√a in χC(A+√a Ika) is
2a and that of 0 is 2(k−1)a. Halving multiplicities yields spec(A) = {(k−1)√a(a), −√a((k−1)a)},
and the necessity proof shows every attaining matrix has the form √a W ∗W − √a Ika and hence
shares this exact spectrum.
3 Proof of Theorem 1.2: Hopf–Bloch Dichotomy and R < C < H
Separations
To specialize Theorem 1.1 to cross-polytopes Kk[2] (a = 2), we require a right-H-invariant
Hopf–Bloch map over all three division algebras F ∈ {R, C, H}. Care with non-commutativity
is essential: columns of U ∈ U (2, H) are defined up to right multiplication u ↦→ uα (α ∈ S(H)),
so the off-diagonal Bloch coordinate must be ordered as 2u1u2 rather than 2u1u2.
5

Lemma 3.1 (Non-Commutative Quaternionic Hopf–Bloch Identity). Let F ∈ {R, C, H} with
d = dimR(F) and real Euclidean inner product ⟨x, y⟩Rd := Re(xy) on F. For any vector
u = (u1, u2)T ∈ F2, define
Φ(u) :=
(
|u1|2 − |u2|2, 2u1u2 ) ∈ R × F ∼= Rd+1.
Then for every u, v ∈ F2 with |u1|2 + |u2|2 = |v1|2 + |v2|2 = 1:
(i) Φ(uα) = Φ(u) for every α ∈ S(F), and ‖Φ(u)‖2 Rd+1 = 1 (so Φ(u) ∈ Sd).
(ii) The inner product u∗v = u1v1 + u2v2 ∈ F satisfies the exact identity
|u∗v|2 = 1 + ⟨Φ(u), Φ(v)⟩Rd+1
2 . (2)
Proof. Right invariance holds because (u1α)(u2α) = u1ααu2 = u1u2 and |umα|2 = |um|2.
Likewise ‖Φ(u)‖2 = (|u1|2 − |u2|2)2 + 4|u1|2|u2|2 = (|u1|2 + |u2|2)2 = 1. For (2), expand
2|u1v1 + u2v2|2 using |x + y|2 = |x|2 + |y|2 + 2 Re(xy), multiplicativity |xy|2 = |x|2|y|2, and the
cyclic invariance Re(pq) = Re(qp) in H:
Re
(
(u1v1)(u2v2)
)
= Re
(
u1v1v2u2
)
= Re
(
v1v2u2u1
)
= Re
(
(u2u1)(v1v2)
)
= Re
(
(u1u2)(v2v1)
)
= Re
(
(u1u2)(v1v2)
)
= ⟨u1u2, v1v2⟩Rd .
Hence
2|u∗v|2 = 2|u1|2|v1|2 + 2|u2|2|v2|2 + 4⟨u1u2, v1v2⟩Rd
= (|u1|2 + |u2|2)(|v1|2 + |v2|2) + (|u1|2 − |u2|2)(|v1|2 − |v2|2) + ⟨2u1u2, 2v1v2⟩Rd
= 1 + ⟨Φ(u), Φ(v)⟩Rd+1 .
Proof of Theorem 1.2. (a) Exact Hopf–Bloch threshold. By Lemma 3.1(ii), two unit vec-
tors u, u⊥ ∈ F2 are orthogonal (|u∗u⊥|2 = 0) if and only if Φ(u⊥) = −Φ(u). Thus each
orthonormal basis {ur, u⊥ r } of F2 maps to an antipodal pair {±xr} ⊂ Sd ⊂ Rd+1. Moreover,
two orthonormal bases {ur, u⊥ r } and {us, u⊥ s } are mutually unbiased (|u∗ r us|2 = |u∗ r u⊥ s |2 = 1/2)
if and only if ⟨xr, xs⟩Rd+1 = 0. Since Rd+1 admits at most d + 1 pairwise orthogonal unit
vectors, MUBF(k, 2) exists only if k ≤ d + 1 = dimR(F) + 1. Conversely, for k ≤ d + 1, let
e1 = 1, e2 = i, e3 = j, e4 = k be the standard R-basis of H (taking the first d elements in F),
and define the d + 1 explicit unitary matrices
U0 = I2, Ur = 1√ 2 ( 1 1 er −er ) ∈ U (2, F) (1 ≤ r ≤ d). (3)
The first column of U0 has Bloch vector (1, 0) ∈ R × F, while the first column of Ur (1 ≤
r ≤ d) has Bloch vector (0, er) ∈ R × F. These d + 1 vectors form an orthonormal basis of
Rd+1, so {U0, U1, . . . , Ud} is an explicit MUBF(d + 1, 2) family. Theorem 1.1 therefore yields
λF,max min (Kk[2]) = − √ 2 ⇐⇒ k ≤ d + 1. Since ΩF(Kk[2]) ∼= S(F)2k(k−1) is compact and
ω ↦→ λmin(A(Kk[2], ω)) is continuous, whenever k ≥ d + 2 the maximum is attained and satisfies
λF,max min (Kk[2]) < − √ 2 strictly.
(b) Exact real collapse for all k ≥ 3. The graph K3[2] has 6 vertices, 12 edges, and cycle
rank 12 − 5 = 7; fixing a spanning tree T of 5 edges, every real signing is switching-equivalent
to one of 27 = 128 chord signings on E(K3[2]) \ T [9]. Our zero-float Python suite computes
the exact integer characteristic polynomial of all 128 switching classes via Faddeev–LeVerrier
and tests λmin ≤ −2 via exact rational Sturm sequences (Section 5): there are 14 distinct
characteristic polynomials, 19 classes attain λmin = −2 exactly (including the unweighted graph
with characteristic polynomial (x − 4)x3(x + 2)2), and 109 classes have λmin < −2. Hence
6

K3[2] K4[2] K5[2] K4[3] K5[4] Q3 Q4 Q5
−5.0
−4.5
−4.0
−3.5
−3.0
−2.5
−2.0
−1.5
Least eigenvalue λmin
ℂ ℍ ℍ
ℂ
ℂ
ℝ
ℝ
ℝ
Quantum Elevation Across the Cameron--Goethals--Seidel--Shult −2 Barrier
CGSS-elevated regime (λmin ≥ − 2)
Unweighted λu min
Real λℝ, max min  (or upper bound on K4[3], K5[4])
Optimal  ∈ {ℝ, ℂ, ℍ} MUB / Huang gain
Figure 2: Quantum elevation across the Cameron–Goethals–Seidel–Shult −2 barrier (Theo-
rem 1.3). Hatched orange bars denote proved real upper bounds (λR,max min (K4[3]) ≤ −2 and
λR,max min (K5[4]) < −2), whereas solid blue and purple bars show exact C- and H-MUB attain-
ment. On K4[3], complex 12th-root gains cross strictly above −2 to −
√
3 where all real signings
are blocked; on K5[4], Gaussian-unit gains reach −2 where all real signings lie strictly below
−2; on Q3 and Q4, Huang’s real signings already saturate the universal H-ceiling −
√
d.
λR,max min (K3[2]) = −2. For any k ≥ 3 and any ω ∈ ΩR(Kk[2]), restricting to an induced K3[2]
and applying Cauchy interlacing gives λmin(A(Kk[2], ω)) ≤ λR,max min (K3[2]) = −2, while the
unweighted signing achieves λu min(Kk[2]) = −2. Thus λR,max min (Kk[2]) = −2 for all k ≥ 3.
(c) Explicit zero-denominator certificates. Setting Wr :=
√
2 Ur ∈ (Z[
√
2] ⊗ H)2×2
from (3), the off-diagonal 2 × 2 blocks of M2k :=
√
2 A(Kk[2], ωMUB) are 2U ∗ r Us = W ∗ r Ws
(0 ≤ r ⁄= s < k), which have zero denominators in Z[
√
2] ⊗ H and squared quaternionic norm 2
on every edge of Kk[2]. Multiplying Theorem 1.1(c) by 2 yields M 2 2k = 2(k −2)M2k +4(k −1)I2k,
giving M 2 6 = 2M6 + 8I6 (purely in Z[ √ 2, i]6×6), M 2 8 = 4M8 + 12I8, and M 2 10 = 6M10 + 16I10.
Combining parts (a) and (b) immediately produces the strict inequalities on K3[2] (R < C) and
on K4[2], K5[2] (C < H).
4 Proof of Theorem 1.3: Crossing the CGSS −2 Barrier
Proof of Theorem 1.3. (a) Strict R-vs-C crossing on K4[3]. Let B ∈ {±1}3×3 be any real
±1 matrix, and let G = BT B. Every diagonal entry of G is 3, while every off-diagonal entry
gpq = ∑3 t=1 BtpBtq is a sum of three ±1’s and is therefore odd, hence |g12| ≥ 1. The 2 × 2
principal submatrix
(
3 g12
g12 3
)
of G has largest eigenvalue 3 + |g12| ≥ 4. By Cauchy interlacing,
λmax(BT B) ≥ 4, so σmax(B) ≥ 2. (Our zero-float Python suite also confirms directly across
all 29 = 512 matrices B ∈ {±1}3×3 that every one satisfies λmax(BT B) ≥ 4, with 192 hitting
4 exactly.) Since K3,3 is an induced subgraph of Kk[3] for all k ≥ 2, Cauchy interlacing yields
λR,max min (Kk[3]) ≤ − minB∈{±1}3×3 σmax(B) = −2.
Over C, let ζ = eiπ/6 ∈ Z[ζ12] so that ω3 = ζ 4, i = ζ 3, and √ 3 = ζ + ζ −1 = 2ζ − ζ 3 ∈ Z[ζ12].
Define the four Wootters–Fields [8] MUBs Ur = 3−1/2Vr ∈ U (3, C) (r = 0, 1, 2, 3) by V0 = √ 3 I3
and
V1 =


1 1 1
1 ω3 ω2 3
1 ω2 3 ω3

 , V2 =


1 1 1
ω3 ω2 3 1
ω3 1 ω2 3

 , V3 =


1 1 1
ω2 3 1 ω3
ω2 3 ω3 1

 .
7

Direct computation shows V ∗ r Vr = 3I3 and every entry of V ∗ r Vs (1 ≤ r < s ≤ 3) is of the form
±(2ω3 + 1)ωt 3 = ±i √ 3 ωt 3 (squared modulus 3). Hence every block Brs = √ 3 U ∗ r Us = 3−1/2V ∗ r Vs
has ALL entries in {ζ m : 0 ≤ m ≤ 11} ⊂ S(C). By Theorem 1.1, the resulting Hermitian matrix
A12 ∈ Z[ζ12]12×12 obeys A2 12 = 2 √ 3 A12 + 9I12 and achieves λC,max min (K4[3]) = λH,max min (K4[3]) =
−
√
3 > −2 ≥ λR,max min (K4[3]).
(b) Real obstruction vs. Gaussian-unit attainment on K5[4]. Let U0, . . . , Uk−1 ∈ O(4)
form a real MUBR(k, 4) family. Left-multiplying all bases by U T 0 , we may assume U0 = I4. Every
remaining basis Ur (r ≥ 1) has entries in {±1/2}; scaling by 2 and normalizing the first entry
of each column to +1 maps every column into the 8-element set {+1} × {±1}3. An elementary
parity check (verified constructively in Lean 4.36.0 and Python) shows that among all 70 four-
element subsets of {+1}×{±1}3, there exist exactly two mutually orthogonal 4-tuples: the even-
parity Hadamard basis H+ (columns with 0 or 2 minus signs) and the odd-parity Hadamard
basis H− (columns with 1 or 3 minus signs). Hence max MUBR(4) = 3 (agreeing with the upper
bound d/2 + 1 of Boykin et al. [2]), so MUBR(k, 4) does not exist for any k ≥ 4. By Theorem 1.1
and compactness of ΩR(Kk[4]), we obtain λR,max min (Kk[4]) < −2 strictly for every k ≥ 4.
Over C, partition the 15 non-identity two-qubit Pauli matrices into the five commuting
triples {ZI, IZ, ZZ}, {XI, IX, XX}, {Y I, IY, Y Y }, {XY, Y Z, ZX}, and {XZ, Y X, ZY } [1].
Their joint eigenbases, scaled by 2, yield the five Gaussian-integer matrices V0 = 2I4 and
V1 =
( 1 1 1 1
1 −1 1 −1
1 1 −1 −1
1 −1 −1 1
)
, V2 =
( 1 1 1 1
i −i i −i
i i −i −i
−1 1 1 −1
)
, V3 =
( 1 1 1 1
−1 1 1 −1
i −i i −i
i i −i −i
)
, V4 =
( 1 1 1 1
−i i i −i
1 1 −1 −1
i −i i −i
)
.
Every Vr satisfies V ∗ r Vr = 4I4, and every entry of every cross-Gram matrix V ∗ r Vs (r ⁄= s) lies
in {±2, ±2i}. Consequently Brs = 2U ∗ r Us = 1 2 V ∗ r Vs has ALL entries in the four Gaussian units
{±1, ±i}! Thus A20 = A(K5[4], ωMUB) ∈ {0, ±1, ±i}20×20 has zero irrational entries, obeys
A2 20 = 6A20 + 16I20 (exact spectrum {+8(4), −2(16)}), and attains λC,max min (K5[4]) = −2.
(c) Prime powers and hypercubes Qd. For every prime power q, Wootters and Fields [8]
construct q + 1 mutually unbiased bases in Cq; Theorem 1.1 immediately yields λC,max min (Kk[q]) =
−√q for every 2 ≤ k ≤ q + 1 (Figure 3(b)). Finally, on the hypercube Qd (n = 2d, d-regular,
bipartite with bipartition V = V+ ⊔V−), let D = diag(±1) be +1 on V+ and −1 on V−. For every
ω ∈ ΩH(Qd), DA(Qd, ω)D = −A(Qd, ω), so spec(A(Qd, ω)) is symmetric about 0 and λmin(A) =
−λmax(A). Moreover, ∑2d m=1 λm(A)2 = Re tr(A2) = 2|E(Qd)| = d · 2d, forcing λmax(A)2 ≥ d
and hence λmin(A(Qd, ω)) ≤ −
√
d. Defining H1 = ( 0 1 1 0 ) and Hd = ( Hd−1 I I −Hd−1 ) ∈ ΩR(Qd) [6]
gives H 2 d = dI2d by induction, so λR,max min (Qd) = λH,max min (Qd) = − √ d. Thus Q3 (− √ 3 > −2) and
Q4 (−2) enter the CGSS regime over R, while for all d ≥ 5, −
√
d < −2 obstructs crossing even
over H.
5 Constructive Lean 4.36.0 and Zero-Float Exact-Q Verification
All finite algebraic certificates and combinatorial obstructions in Theorems 1.1–1.3 are verified
through two independent, strictly constructive artifacts:
1. Standalone Constructive Lean 4.36.0 (QuantumMUBCGSSElevationCore.lean):
Compiles under lean-DwarningAsError=true using zero Mathlib imports, zero sorryAx,
zero Classical.choice, and zero Lean.ofReduceBool (verified via #print axioms on
all seven theorems). Specifically, thm1 proves the universal 16-variable non-commutative
quaternionic Hopf–Bloch identity (Lemma 3.1) over integer quaternions HZ; thm2–thm4
verify Hermitian symmetry, exact Kk[2] support, unit-modulus normalization, complex-
subfield membership (k = 3), and M 2 2k = 2(k − 2)M2k + 4(k − 1)I2k for k = 3, 4, 5 in
Z[
√
2] ⊗ H; thm5 verifies the real K3,3 inner-product parity obstruction and the exact
8

−2 0 2 4 6 8 10
Eigenvalue (multiplicity in parentheses)
K3[2] (ℂ)
K4[2] (ℍ)
K5[2] (ℍ)
K4[3] (ℂ)
K5[4] (ℂ)
(4)
+2.83 (2)
(6)
+4.24 (2)
(8)
+5.66 (2)
(9)
+5.20 (3)
(16)
+8.00 (4)
(a) Exact Two-Eigenvalue MUB Certificates
CGSS −2 barrier
2 3 4 5 7 8 9 11 13
Prime-power part size q
−12
−10
−8
−6
−4
−2
Least eigenvalue λmin
(b) Wootters--Fields Elevation on Kq + 1[q]
Unweighted λu min (Kq + 1[q]) = −q
ℂ-MUB λℂ, max min (Kq + 1[q]) = −√ q
CGSS threshold −2
Quantum elevation gain q − √ q
Figure 3: (a) Exact two-eigenvalue spectra of the five machine-verified MUB certificates on
K3[2], K4[2], K5[2], K4[3], and K5[4] (Theorem 1.1(c)). (b) Asymptotic elevation q − √q across
the infinite prime-power Wootters–Fields family Kq+1[q] (q ∈ {2, 3, 4, 5, 7, 8, 9, 11, 13}).
Table 1: Summary of exact maximal least eigenvalues λF,max min (G) across F ∈ {R, C, H}, CGSS
−2 crossing status, and machine-verified algebraic certificates.
Graph G (n, deg) λu min λR,max min λC,max min λH,max min Certificate Ring / Status
K2[2] = C4 (4, 2) −2 −
√
2 −
√
2 −
√
2 Z[
√
2]; Thm 1.2
K3[2] (6, 4) −2 −2 −
√
2 −
√
2 Z[
√
2, i]; strict R < C
K4[2] (8, 6) −2 −2 < −
√
2 −
√
2 Z[
√
2] ⊗ H; strict C < H
K5[2] (10, 8) −2 −2 < −
√
2 −
√
2 Z[
√
2] ⊗ H; strict C < H
K6[2] (12, 10) −2 −2 < −
√
2 < −
√
2 Obstructed over H (6 > 5)
K4[3] (12, 9) −3 ≤ −2 −
√
3 −
√
3 Z[ζ12]; strict R ≤ −2 < C
K5[4] (20, 16) −4 < −2 −2 −2 Z[i] ({±1, ±i}); strict R < −2 = C
Q3 (8, 3) −3 −
√
3 −
√
3 −
√
3 H 2 3 = 3I8; R crosses −2
Q4 (16, 4) −4 −2 −2 −2 H 2 4 = 4I16; R hits −2
Q5 (32, 5) −5 −
√
5 −
√
5 −
√
5 H 2 5 = 5I32; obstructed over H
count of 2 normalized real Hadamard bases in R4; thm6 verifies the pairwise Eisenstein
Z[ω3] Gram identities for 4-MUB(C3) and Gaussian Z[i] Gram identities for 5-MUB(C4);
and thm7 verifies Huang’s H 2 3 = 3I8 with exact Q3 edge support alongside the CGSS
separation inequalities.
2. Zero-Float Exact Rational Python (verify_quantum_mub_cgss_elevation.py):
Passes an AST self-audit with AST_FLOATS=0 and AST_DIVS=0 (no floating-point literals,
calls, or / operators anywhere in the script). Suite 1 performs the exhaustive 128-class real
switching Faddeev–LeVerrier and Sturm audit of K3[2] (14 distinct polynomials; 19 hitting
−2, 109 strictly below −2). Suite 2 independently verifies M 2 2k = 2(k −2)M2k +4(k −1)I2k
for k ∈ {2, 3, 4, 5} and minimal division-algebra membership (R, C, H, H). Suite 3 verifies
all 512 matrices B ∈ {±1}3×3 (λmax(BT B) ≥ 4, 192 equalities), the full 12 × 12 Z[ζ12]
identity A2 12 = 2 √ 3 A12 + 9I12 on K4[3], max MUBR(4) = 3, and the full 20 × 20 Z[i]
identity A2 20 = 6A20 + 16I20 on K5[4]. Suite 4 verifies Huang’s H 2 d = dI2d and exact Qd
edge support for d = 1, 2, 3, 4, 5.
9

6 Discussion and Open Problems
Theorem 1.1 establishes a direct dictionary between mutually unbiased bases over R, C, H and
spectral extremality of Hermitian gain graphs on complete multipartite blowups. In particular,
the longstanding open problem of whether MUBC(4, 6) exists is strictly equivalent to whether
λC,max min (K4[6]) = − √ 6 or strictly smaller! Two concrete open questions stand out from Theo-
rems 1.2 and 1.3:
1. Exact complex optimum on K4[2] and K5[2]: Theorem 1.2 shows that −2 ≤
λC,max min (Kk[2]) < − √ 2 for k ∈ {4, 5}, whereas λH,max min (Kk[2]) = − √ 2. Determining the
exact algebraic value of λC,max min (K4[2]) (and whether four tetrahedral Bloch lines in S2 are
optimal) remains open.
2. Quaternionic MUBs in dimension a = 3 and K5[3]: Over C, at most 3+1 = 4 MUBs
exist in C3, so λC,max min (K5[3]) < − √ 3 strictly. Does H3 admit five mutually unbiased bases
(cf. [7]), which by Theorem 1.1 would yield a new strict C < H separation on K5[3] strictly
above the CGSS −2 threshold?
Declaration and Data Availability
This manuscript was prepared by Lluis Eriksson using Google Antigravity autonomous research
tooling under the AIRR-FOUNDER-1.0 protocol. All mathematical proofs, the standalone Lean
4.36.0 file (QuantumMUBCGSSElevationCore.lean), the zero-float verification script (verify_
quantum_mub_cgss_elevation.py), and the exact JSON output (f69_exact_verification.
json) are deposited publicly in the AIRR.SCIENCE record ARR-2026-19SKHBBRPE8WMSW3 under
CC-BY-4.0 (manuscript), CC0-1.0 (data), and MIT (code) licenses.
References
[1] Somshubhro Bandyopadhyay, P. Oscar Boykin, Vwani Roychowdhury, and Farrokh Vatan.
A new proof for the existence of mutually unbiased bases. Algorithmica, 32(4):512–528,
2002.
[2] P. Oscar Boykin, Meera Sitharam, Mohamad Tarifi, and Paweł Wocjan. Real mutually
unbiased bases. arXiv preprint quant-ph/0502024, 2005.
[3] Peter J. Cameron, Jean-Marie Goethals, Jaap J. Seidel, and Ernest E. Shult. Line graphs,
root systems, and elliptic geometry. Journal of Algebra, 43(1):305–327, 1976.
[4] Chaohui Chen, Muhuo Liu, Haiying Shan, and Zoran Stanić. A Cameron–Goethals–Seidel–
Shult theorem for marked graphs, 2026.
[5] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017.
[6] Hao Huang. Induced subgraphs of hypercubes and a proof of the sensitivity conjecture.
Annals of Mathematics, 190(3):949–955, 2019.
[7] Shayne Waldron. Tight frames over the quaternions and equiangular lines. Advances in
Computational Mathematics, 51:37, 2025.
[8] William K. Wootters and Brian D. Fields. Optimal state-determination by mutually unbi-
ased measurements. Annals of Physics, 191(2):363–381, 1989.
[9] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
10

[10] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applica-
tions, 251:21–57, 1997.
11
