# Sharp Linear Breakdown and Universal 8/27 n^2 Persistence of Mojallal's Maximum Laplacian Energy Theorem Across R, C, H

- **AIRR ID:** `ARR-2026-4608QM4HZB8DDSZ5` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

In September 2026, Seyed Ahmad Mojallal (arXiv:2609.06442) resolved the Vinagre-Del-Vecchio-Justo-Trevisan maximum Laplacian energy conjecture, proving that among all unsigned connected graphs of order n > 4, the pineapple graph PA_{n, 1+floor(2n/3)} uniquely maximizes LE(G) = sum |lambda_i(L(G)) - d_bar|, achieving (8/27) n^2 + (2/9) n + 2/3 for n = 3k. We determine the exact fate of this extremal law under unit-modulus connections over R, C, and H. First, we prove universal quaternionic (8/27) n^2 persistence via a degree-deviation sandwich |LE(G, omega) - s(G)| <= 2 sqrt(2m min(k*, n - k*)) and a self-contained proof of Nikiforov's sharp bound s(G) < (8/27) n^2, forcing max LE(G, omega) = (8/27) n^2 + O(n^{3/2}). Second, we prove a sharp linear +n/12 breakdown of pineapple optimality across both R and C: on the complete split graph S(3k, k) with +1 on K_k and H H* = alpha J_k + gamma I_k, LE attains its unique stationary maximum at x* = (3k^2 + 5k)/4 (3:5 ratio), where both Schur-complement radicals collapse identically to sqrt(4k^2 + 5k) and yield (8/27) n^2 + (11/36) n - 25/64 + O(n^{-1}). Explicit bordered-DFT connections saturate x* for all n = 12m >= 24, while pure-real Sylvester Hadamard blocks establish the same +n/12 - O(1) linear breakdown over R = {+-1} starting at n = 18. Third, we prove exact small-order hierarchies at n = 4 (strict three-tier separation 6 < 2 + 2 sqrt(5) < 4 sqrt(3) across all 64 labeled graphs), n = 5 (single imaginary triangle on K_5 giving 6 + 2 sqrt(3) > 9.2), and n = 6 (real Paley C_6 giving 6 sqrt(5) > 38/3). Extracted scalar identities and finite matrix certificates are formalized in standalone constructive Lean 4.36.0 (7 theorems, zero Classical.choice, zero sorry) and an AST-audited zero-float Python verification suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Sharp Linear Breakdown and Universal 8 27 n2
Persistence of Mojallal’s Maximum Laplacian Energy
Theorem Across R, C, H
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-4608QM4HZB8DDSZ5 (v1)
MSC 2020: 05C50, 05C22, 05B20, 15A42, 05C35
Abstract
In September 2026, Seyed Ahmad Mojallal (arXiv:2609.06442) resolved the long-
standing Vinagre–Del-Vecchio–Justo–Trevisan maximum Laplacian energy conjecture,
proving that among all unsigned connected graphs of order n > 4, the pineapple
graph PAn,1+⌊2n/3⌋ uniquely maximizes LE(G) := ∑n i=1 |λi(L(G)) − ¯d(G)|, achieving
LE(PA3k,2k+1) = 8 27 n2 + 2 9 n + 2 3 for n = 3k. We determine the exact fate of this ex-
tremal law when edges carry unit-modulus connection weights ω : ⃗E(G) → S(F) over
the real (R), complex (C), and quaternionic (H) division algebras. First, we prove
universal quaternionic 8 27 n2 persistence: for every simple graph G on n ≥ 2 vertices
with m edges and degree deviation s(G) := ∑ v∈V |dv − ¯d|, every quaternionic connec-
tion obeys the sandwich |LE(G, ω) − s(G)| ≤ 2
√
2m · min(k∗, n − k∗), which together
with a self-contained four-line proof of Nikiforov’s sharp bound s(G) ≤ 8 27 n2 forces
max|V |=n, ω∈S(H) LE(G, ω) = 8 27 n2 + O(n3/2). Second, we prove a sharp linear + 1 12 n
breakdown of pineapple optimality across both R and C: on the connected complete split
graph S(3k, k) = Kk ∨ K2k with +1 on Kk and a cross block H ∈ S(F)k×2k obeying
HH ∗ = αJk + γIk, the exact Laplacian energy attains its unique stationary maximum
at x∗ = 3k2 +5k 4 (border-to-orthogonal ratio 3 : 5), where both Schur-complement radicals
collapse identically to
√
4k2 + 5k and yield LE(x∗) = 8 27 n2 + 11 36 n − 25 64 + O(n−1). Explicit
bordered-DFT connections H C m = [J4m×3m | W4m×5m] saturate x∗ identically for all
n = 12m ≥ 24, while pure-real Sylvester Hadamard blocks H R p ∈ {±1}a×2a (b2 = 2p, p ≥ 3)
establish the same + 1 12 n − O(1) linear breakdown over R = {±1} starting at n = 18. Third,
we establish exact finite-order quantum hierarchies at n = 4 (strict three-tier separation
6 < 2 + 2
√
5 < 4
√
3 across all 64 labeled graphs), n = 5 (single imaginary triangle on K5
giving 6 + 2
√
3 > 9.2), and n = 6 (real Paley conference matrix C6 giving 6
√
5 > 38 3 ).
Extracted scalar identities and explicit finite matrix certificates are formalized in standalone
constructive Lean 4.36.0 (7 theorems, zero Classical.choice, zero sorry) alongside an
AST-audited zero-float Python suite.
1 Introduction and Main Results
Let G = (V, E) be a simple undirected graph on n = |V | ≥ 2 vertices and m = |E| edges, with
degree sequence d1 ≥ · · · ≥ dn and average degree ¯d := 2m n . Write ⃗E(G) := {(u, v) : uv ∈ E}
for the oriented arc set. Over a real associative normed division algebra F ∈ {R, C, H}, a
unit-modulus connection is a map ω : ⃗E(G) → S(F) := {z ∈ F : |z| = 1} satisfying ω(v, u) =
ω(u, v) (representing signed graphs for F = R [7], complex magnetic graphs for F = C [1], and
1
AIRR.SCIENCE  ·  ARR-2026-4608QM4HZB8DDSZ5 v1  [math.CO]  1 Dec 2026
quaternionic connections for F = H [8]). Its Hermitian adjacency matrix A(G, ω) ∈ Fn×n has
entries A(G, ω)uv = ω(u, v) for uv ∈ E and 0 otherwise, and its positive semidefinite connection
Laplacian is
L(G, ω) := D(G) − A(G, ω) ∈ Fn×n, (1)
which admits a unitary right-eigenvalue decomposition over F with n real eigenvalues λ1(L) ≥
· · · ≥ λn(L) ≥ 0 [8]. Writing TrR(M ) := ∑n v=1 Re(Mvv) for the real-part trace of a Hermitian
matrix M ∈ Hn×n (invariant under unitary conjugation and equal to ∑n i=1 λi(M ) by [8, Theo-
rem 5.4]), we have TrR(L(G, ω)) = 2m and TrR(L(G, ω)2) = ∑n v=1 d2 v + 2m independently of ω.
Extending the Gutman–Zhou Laplacian energy [2] to unit-modulus connections, we define
LE(G, ω) :=
n∑
i=1
⏐⏐λi ( L(G, ω) ) − ¯d(G) ⏐⏐, LE F max(n) := sup
|V (G)|=n, G connected
ω: ⃗E(G)→S(F)
LE(G, ω), (2)
and write LE u max(n) for the maximum over unsigned connected graphs of order n (matching
Mojallal’s connected framework [3]; Theorem 1.1 and our n = 4 audit in Theorem 1.3(a) hold
without the connectedness restriction as well).
In September 2026, Mojallal [3] resolved the Vinagre–Del-Vecchio–Justo–Trevisan conjec-
ture [6], proving that for every n > 4 the pineapple graph PAn,1+⌊2n/3⌋ (a clique Kα with
n − α pendant leaves attached to one hub vertex) uniquely maximizes LE(G) among unsigned
connected graphs of order n, giving
LE u max(3k) = LE ( PA3k,2k+1 ) = 8k2 + 2k + 2 3 = 8 27 n2 + 2 9 n + 2 3 (n = 3k ≥ 6). (3)
The purpose of this paper is to determine whether Mojallal’s quadratic scaling 8 27 n2 and pineap-
ple extremality survive when signed (R), complex magnetic (C), or quaternionic (H) edge con-
nections are permitted. Our answer is a sharp dichotomy: the quadratic constant 8 27 persists
universally across R, C, H, whereas pineapple optimality breaks down by a linearly growing mar-
gin + 1 12 n already over pure real signs R = {±1} (and at every small order n = 4, 5, 6).
Theorem 1.1 (Universal Quaternionic 8 27 n2 Persistence and Degree-Deviation Sandwich). Let
G = (V, E) be any simple graph on n ≥ 2 vertices with m = |E| edges and degree deviation
s(G) := ∑ v∈V |dv − ¯d| [4]. For every quaternionic connection ω : ⃗E(G) → S(H):
(a) (Quaternionic degree-deviation sandwich.) Let k∗ := |{i : λi(L(G, ω)) > ¯d}| and kd :=
|{v : dv > ¯d}|. Then
s(G) − 2
√
2m · min(kd, n − kd) ≤ LE(G, ω) ≤ s(G) + 2
√
2m · min(k∗, n − k∗). (4)
(b) (Self-contained Nikiforov ceiling.) Writing A := {v : dv > ¯d} and k := |A|, the exact
edge-decomposition identity
s(G) = 2 n [ 2(n − k)e(A) + (n − 2k)e(A, ¯A) − 2k e( ¯A) ]
yields s(G) < 8 27 n2 for every simple graph G on n ≥ 2 vertices.
(c) (Universal 8 27 persistence across R, C, H.) Combining (a)–(b) with (3) gives
8
27 n2 + 2 9 n − O(1) ≤ LE R max(n) ≤ LE C max(n) ≤ LE H max(n) ≤ 8 27 n2 + √ 2 n3/2. (5)
Our second main theorem constructs explicit connected real and complex complete split
graphs that strictly surpass Mojallal’s unsigned pineapple maximum by a linearly growing mar-
gin + 1 12 n.
2
Theorem 1.2 (Linear + 1 12 n Breakdown of Pineapple Optimality and Exact 3 : 5 Bor-
dered-Orthogonal Split Law). Let k ≥ 2 and consider the connected complete split graph
S(3k, k) := Kk ∨ K2k of order n = 3k, equipped with +1 on every edge of Kk and a cross block
H ∈ S(F)k×2k (F ∈ {R, C, H}) satisfying HH ∗ = αJk + γIk (so 1k is an eigenvector of HH ∗
with eigenvalue x := kα + γ ∈ [0, 2k2], and 1⊥ k has uniform eigenvalue γ = 2k2−x k−1 ).
(a) (Exact two-parameter Laplacian energy and unique 3 : 5 stationary collapse.) For every
such H,
LE
(
S(3k, k), (+1, H)
)
= 2k2 − k 3 + √ k2 + 4x + (k − 1) √ 4k2 + 4(2k2 − x) k − 1 . (6)
As a strictly concave function of x ∈ [0, 2k2], (6) attains its unique global maximum at
x∗ = 3k2 + 5k 4 , (7)
where both radicals collapse identically to
√
4k2 + 5k (Lean Theorem 2), yielding
LE(x∗) = 2k2 − k 3 +k √ 4k2 + 5k = 8 3 k2 + 11 12 k− 25 64 +O(k−1) = 8 27 n2 + 11 36 n− 25 64 +O(n−1).
(8)
Non-asymptotically, LE(x∗) > LE(PA3k,2k+1) for every k ≥ 5, and LE(x∗) −
LE(PA3k,2k+1) > k 4 − 3 2 = n 12 − 3 2 for every k ≥ 7 (Lean Theorem 3).
(b) (Exact complex DFT saturation for every n = 12m ≥ 24.) Set k = 4m, b1 = 3m, b2 = 5m,
and H C m := [J4m×3m | W4m×5m] ∈ S(C)4m×8m, where W4m×5m consists of any 4m non-
constant rows of the Discrete Fourier Matrix F5m. Then H C m(H C m)∗ = 3mJ4m + 5mI4m
attains x = x∗ identically, proving
LE C max(12m) − LE u max(12m) ≥ LE ( S(12m, 4m), (+1, H C m) ) − LE ( PA12m,8m+1 )
= n 12 − 203 192 + O(n−1) (9)
(strictly positive for every m ≥ 2, i.e. n = 12m ≥ 24).
(c) (Pure-real {±1} linear breakdown via Sylvester/Paley Hadamard blocks.) Whenever a
normalized real Hadamard matrix Hb2 (first row +1b2 ) of order b2 ≥ 8 exists (e.g. b2 = 2p,
p ≥ 3, or Paley orders b2 = q + 1 for prime powers q ≡ 3 (mod 4) [5]), choose a :=
⌊ 4 5 b2 + 1 2 ⌋ ≤ b2 − 1, b1 := 2a − b2 ≥ 1, n = 3a, and let H R := [Ja×b1 | Wa×b2 ] ∈ {±1}a×2a
where Wa×b2 consists of a non-constant rows of Hb2 . Then H R(H R)T = b1Ja + b2Ia and
LE
(
S(3a, a), (+1, H R) ) − LE u max(3a) = n 12 − O(1),
strictly beating Mojallal’s unsigned pineapple already at p = 3 (n = 18, a = 6, b1 = 4,
b2 = 8, exact LE = 22 + 2
√
41 + 20
√
11 ≈ 101.139 > 302 3 ≈ 100.667; Lean Theorems 6–7).
Our third main theorem resolves the exact small-order quantum landscape at n = 4, 5, 6,
revealing a strict three-tier separation unsigned < R < C = H across all graphs of order 4.
Theorem 1.3 (Exact Small-Order Quantum Hierarchies at n = 4, 5, 6). (a) (n = 4: strict
three-tier separation across all 64 labeled graphs.)
LE u max(4) = 6 < 2 + 2 √ 5 ≈ 6.472 = LE R max(4) < 4 √ 3 ≈ 6.928 = LE C max(4) = LE H max(4).
(10)
Here 4
√
3 is the unique global quaternionic Cauchy–Schwarz ceiling across all 4-vertex
graphs (achieved only on K4, where ∑(dv − ¯d)2 + 2m = 12) and is saturated over {±i}
by the 4 × 4 Hermitian skew-conference matrix S4 (S2 4 = 3I4, Lean Theorem 4).
3
Table 1: Exact comparison of Mojallal’s unsigned maximum Laplacian energy [3] versus signed
(R), complex (C), and quaternionic (H) connection Laplacians.
Regime / Order n Unsigned Max LE u max(n) Real Signed LE R max(n) Complex / Quat. LE C/H max(n) Extremal Witness / Gap
n = 4 (all 64 graphs) 6 (exact) 2 + 2
√
5 ≈ 6.472 (exact) 4
√
3 ≈ 6.928 (exact) Strict 3-tier via S2 4 = 3I4 (Thm 1.3a)
n = 5 46 5 = 9.200 (PA5,4) ≥ 9.200 (K5 real < 9.2) ≥ 6 + 2 √ 3 ≈ 9.464 (µ4) Single imag. triangle ∆i on K5 (Thm 1.3b)
n = 6 38 3 ≈ 12.667 (PA6,5) ≥ 6 √ 5 ≈ 13.416 ≥ 6 √ 5 ≈ 13.416 Real Paley C2 6 = 5I6 (Thm 1.3c)
n = 18 (p = 3 Sylvester) 302 3 ≈ 100.667 ≥ 22 + 2 √ 41 + 20 √ 11 ≈ 101.139 ≥ 22 + 2 √ 41 + 20 √ 11 ≈ 101.139 Real H18 = [J6×4 | W6×8] (Thm 1.2c)
n = 12m ≥ 24 8 27 n2 + 2 9 n + 2 3 8 27 n2 + 11 36 n − O(1) (Hadamard) ≥ 8 27 n2 + 11 36 n − 25 64 Exact 3 : 5 split gap + n 12 (Thm 1.2b–c)
All n ≥ 2 (upper ceiling) ≤ 8 27 n2 + O(n) ≤ 8 27 n2 + √ 2 n3/2 ≤ 8 27 n2 + √ 2 n3/2 Universal 8 27 n2 persistence (Thm 1.1)
(b) (n = 5: complex µ4 breakdown beating both PA5,4 and all real signings of K5.) Equipping
K5 with a single directed imaginary triangle (1, 2) = (2, 3) = (3, 1) = +i and +1 on the
remaining 7 edges gives L(K5, ∆i) ∈ Z[i]5×5 with exact spectrum {1, 4 − √ 3, 5, 4 + √ 3, 6}
(Lean Theorem 5), yielding
max
σ:E(K5)→{±1}
LE(K5, σ) < 46 5 = LE u max(5) < 6 + 2 √ 3 ≈ 9.464 ≤ LE C max(5).
(c) (n = 6: real signed Cauchy–Schwarz saturation on K6.) The symmetric Paley conference
matrix C6 ∈ {0, ±1}6×6 (C2 6 = 5I6, Lean Theorem 6) yields spec(L(K6, C6)) = {(5 −√
5)(3), (5 + √ 5)(3)} and strictly beats Mojallal’s unsigned maximum:
LE u max(6) = 38 3 ≈ 12.667 < 6 √ 5 ≈ 13.416 ≤ LE R max(6).
Theorem 1.4 (Constructive Lean 4.36.0 Core and Zero-Float Certification). The ex-
tracted scalar algebraic identities underlying Theorems 1.1–1.2 (the sum-of-squares identity
4n3 − 27k2(n − k) = (3k − 2n)2(n + 3k), the 3 : 5 radical collapse at x∗ = 3k2+5k 4 , and the
finite-k linear breakdown inequalities for k ≥ 5 and k ≥ 7) together with explicit list-matrix
rfl checks of S2 4 = 3I4, L(K5, ∆i), C2 6 = 5I6, and H18H T 18 = 4J6 + 8I6 and zero-axiom
strict separation inequalities are formalized in the standalone Mathlib-free Lean 4.36.0 module
src/lean/QuantumLaplacianEnergyCore.lean (7 public theorems, -DwarningAsError=true,
zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). Independently, the
AST-audited zero-float Python suite src/python/verify_quantum_laplacian_energy.py
(AST_FLOATS=0, AST_DIVS=0, --no-write supported) executes the exhaustive 64-graph n = 4
three-tier Sturm/interval audit, the 64-class real K5 audit and exact Z[i]/Z characteristic
polynomials for S4, L(K5, ∆i), C6, and the pure-real Sylvester Hadamard family (p = 3..6,
n = 18, 39, 78, 153) plus the 3 : 5 stationary family (m = 2..20).
2 Proof of Theorem 1.1: Universal Quaternionic 8 27 n2 Persis-
tence
Figure 1 illustrates the universal 8 27 n2 asymptotic envelope alongside the 3 : 5 bordered-
orthogonal split architecture of Theorem 1.2.
Proof of Theorem 1.1. Part (a) (Quaternionic degree-deviation sandwich). Because∑n
i=1(λi(L(G, ω)) − ¯d) = TrR(L(G, ω)) − n ¯d = 0, the absolute-deviation sum satisfies
LE(G, ω) = 2
k∗ ∑
i=1
(
λi(L) − ¯d ) = 2 max 1≤k≤n−1
( k∑
i=1
λi(L) − k ¯d
)
, (11)
where k∗ := |{i : λi(L) > ¯d}| (if k∗ ∈ {0, n}, then L = ¯dIn and (4) holds trivially). By the
quaternionic spectral theorem [8, Theorem 5.4], L(G, ω) is unitarily diagonalizable over H, so
4
Figure 1: (a) Normalized Laplacian energy LE(G, ω)/n2 showing universal 8 27 persistence across
R, C, H (Theorem 1.1) alongside Mojallal’s unsigned pineapple and our 3 : 5 bordered-orthogonal
split family. (b) Block architecture of the 3 : 5 bordered-orthogonal complete split graph
S(12m, 4m) (Theorem 1.2).
for any 1 ≤ k ≤ n − 1, letting U ∈ Hn×k have orthonormal columns (U ∗U = Ik) spanning the
top k right-eigenvectors of L(G, ω) and extending U to a unitary matrix [U | U⊥] ∈ Hn×n gives
k∑
i=1
λi(L) = TrR
(
U ∗L(G, ω)U ) = TrR ( U ∗D(G)U ) − TrR ( U ∗A(G, ω)U ) .
For the diagonal term, setting rv := ∑k j=1 |Uvj |2, the unitarity of [U | U⊥] forces 0 ≤ rv ≤ 1 for
every v ∈ V and ∑ v∈V rv = TrR(U ∗U ) = k, whence
TrR
(
U ∗D(G)U ) = ∑
v∈V
dvrv ≤
k∑
i=1
d↓ i ,
and therefore TrR(U ∗D(G)U ) − k ¯d ≤ ∑k i=1(d↓ i − ¯d) ≤ 1 2 s(G). For the off-diagonal adjacency
term, letting α1, . . . , αk ∈ R be the eigenvalues of the Hermitian matrix U ∗A(G, ω)U and using∑k
j=1 α2 j = TrR((U ∗AU )2) ≤ TrR(U ∗A2U ) ≤ TrR(A2) = 2m (since In − U U ∗ ⪰ 0 implies
TrR(AU U ∗A(In − U U ∗)) ≥ 0), Cauchy–Schwarz yields | TrR(U ∗AU )| = | ∑k j=1 αj | ≤ √ 2mk.
Moreover, because TrR(A(G, ω)) = 0, we have TrR(U ∗AU ) = − TrR(U ∗ ⊥AU⊥), so the identical
argument on U⊥ ∈ Hn×(n−k) yields | TrR(U ∗AU )| ≤ √ 2m(n − k). Setting k = k∗ gives the
upper bound in (4):
LE(G, ω) ≤ s(G) + 2
√
2m · min(k∗, n − k∗).
For the lower bound, let Ud ∈ Rn×kd be the coordinate frame supported on the kd vertices with
dv > ¯d. By (11) and the quaternionic Ky Fan variational principle (applied via the unitary
diagonalization of L),
1
2 LE(G, ω) ≥ TrR(U ∗ d LUd) − kd ¯d = 1 2 s(G) − TrR(U ∗ d AUd) ≥ 1 2 s(G) − √ 2m · min(kd, n − kd),
establishing (4).
Part (b) (Self-contained Nikiforov ceiling s(G) < 8 27 n2). Let A := {v : dv > ¯d} of size
k = |A|. If k = 0 then s(G) = 0; otherwise 1 ≤ k ≤ n − 1 and
s(G) = 2
(∑
v∈A
dv − k ¯d
)
= 2 n ( (n − k) ∑ v∈A dv − k ∑ v /∈A dv ) .
5
Figure 2: (a) Exact linear excess LE(S, H) − LE(PAn,1+⌊2n/3⌋) for the complex 3 : 5 bordered-
DFT family (n = 12m) and pure-real Sylvester Hadamard family (b2 = 2p, p = 3..6, n =
18, 39, 78, 153), matching the asymptote n 12 − 203 192 . (b) Concave optimization curve g(β) =√1 + 4β − β − 1 pinning down the unique optimal ratio β∗ = 3/4 (b1 : b2 = 3 : 5).
Writing e(A), e(A, ¯A), and e( ¯A) for the edge counts inside A, between A and ¯A, and inside
¯A, we have ∑ v∈A dv = 2e(A) + e(A, ¯A) and ∑ v /∈A dv = 2e( ¯A) + e(A, ¯A). Substituting (Lean
Theorem 1) gives
s(G) = 2 n [ 2(n − k)e(A) + (n − 2k)e(A, ¯A) − 2k e( ¯A) ] .
Using 0 ≤ e(A) ≤
(k
2
)
, 0 ≤ e(A, ¯A) ≤ k(n − k), and e( ¯A) ≥ 0:
• If 2k ≥ n (so n − 2k ≤ 0), maximizing with e(A) =
(k
2
)
and e(A, ¯A) = e( ¯A) = 0 gives
s(G) ≤ 2 n k(k − 1)(n − k) < 2 n k2(n − k).
• If 2k < n (so n − 2k > 0), maximizing with e(A) =
(k
2
)
, e(A, ¯A) = k(n − k), and e( ¯A) = 0
gives s(G) ≤ 2 n [ (n − k)k(k − 1) + (n − 2k)k(n − k) ] = 2 n k(n − k)(n − k − 1) < 2 n (n − k)2k.
In either case, setting t ∈ {k, n − k} and invoking the exact sum-of-squares identity 4n3 −
27t2(n − t) = (3t − 2n)2(n + 3t) ≥ 0 (Lean Theorem 1) yields t2(n − t) ≤ 4 27 n3, hence s(G) < 2
n · 4 27 n3 = 8 27 n2.
Part (c). Since 2m ≤ n(n−1) < n2 and min(k∗, n−k∗) ≤ n 2 , we have 2 √ 2m · min(k∗, n − k∗) <
2
√
n2 · n 2 = √ 2 n3/2, giving the upper bound in (5) across all simple graphs (connected or
disconnected). For the lower bound for arbitrary n = 3k + r (r ∈ {0, 1, 2}, k ≥ 2), the
connected pineapple PAn,2k+1 has Laplacian spectrum {n(1), (2k + 1)(2k−1), 1(k+r−1), 0(1)} and
2m = 4k2 + 4k + 2r − 2, whence LE(PAn,2k+1) = 2 ( 4k2 + 3k + r − 1 − 2k 4k2+4k+2r−2 3k+r ) =
8
27 n2 + 2 9 n − O(1), establishing (5).
3 Proof of Theorem 1.2: Linear + 1 12 n Breakdown and the 3 : 5
Split Law
Figure 2 displays both the exact linear + 1 12 n excess of our bordered-DFT and pure-real Sylvester
Hadamard families over Mojallal’s unsigned pineapple maximum and the concave optimization
curve g(β) = √1 + 4β − β − 1 peaking uniquely at β∗ = 3 4 (b1 : b2 = 3 : 5).
Proof of Theorem 1.2. First, verify Mojallal’s exact pineapple formula (3) for PA3k,2k+1 (k ≥ 1):
the clique K2k+1 has one hub v0 of degree 3k − 1 and 2k non-hub clique vertices of degree 2k,
6
while the k − 1 pendant leaves attached to v0 have degree 1, giving 2m = (2k + 1)(2k) + 2(k −
1) = 4k2 + 4k − 2 and ¯d = 4k2+4k−2 3k ∈ (1, 2k + 1). Vectors supported on the non-hub clique
summing to 0 give eigenvalue 2k + 1 (multiplicity 2k − 1); vectors supported on the leaves
summing to 0 give eigenvalue 1 (multiplicity k − 2); the constant vector 13k gives 0, the vector
(3k − 1, −1, . . . , −1)T gives 3k, and the trace 2m forces the remaining eigenvalue to equal 1.
Hence spec(L(PA3k,2k+1)) = {3k(1), (2k + 1)(2k−1), 1(k−1), 0(1)} and
LE
(
PA3k,2k+1
)
= 2
(
3k + (2k − 1)(2k + 1) − 2k · 4k2 + 4k − 2 3k ) = 8k2 + 2k + 2 3 .
Part (a). On S(3k, k) = Kk ∨ K2k with +1 on Kk and cross block H ∈ S(F)k×2k satisfying
HH ∗ = αJk + γIk, the k clique vertices have degree 3k − 1, the 2k independent-set vertices
have degree k, 2m = k(3k − 1) + 2k2 = 5k2 − k, and ¯d = 5k−1 3 . The connection Laplacian is
L =
(3kIk − Jk −H
−H ∗ kI2k
)
.
Because HH ∗ = αJk + γIk commutes with 3kIk − Jk, pick a unitary basis {u1, . . . , uk} of Fk
with u1 = 1√ k 1k and u2, . . . , uk ∈ 1⊥ k . Writing x := kα + γ ≥ 0 (the eigenvalue of HH ∗ on
u1) and noting TrR(HH ∗) = 2k2 =⇒ γ = 2k2−x k−1 ≥ 0, the invariant 2-dimensional subspaces
span{(uj , 0), (0, H ∗uj )} (or (uj , 0) alone if H ∗uj = 0) decompose L orthogonally into:
• one 2 × 2 block
(
2k −√x
−√x k
)
with eigenvalues λ± 1 = 3k±
√
k2+4x
2 ;
• (k − 1) identical 2 × 2 blocks
( 3k −√γ
−√γ k
)
with eigenvalues λ± j = 2k ± √ k2 + γ;
• and the orthogonal complement ker(H) of dimension k (plus any zero mode if x = 0 or
γ = 0), contributing k eigenvalues equal to k.
Since x, γ ≥ 0 and k ≥ 2, every upper branch satisfies λ+ 1 ≥ 2k > 5k−1 3 = ¯d and λ+ j ≥ 3k > ¯d,
while every lower branch and every ker(H) eigenvalue satisfies λ− 1 , λ− j , k ≤ k < 5k−1 3 = ¯d.
Summing the k eigenvalues strictly above ¯d gives
LE
(
S(3k, k), (+1, H)
)
= 2
(
λ+ 1 + (k − 1)λ+ 2 − k · 5k − 1 3 )
= 2k2 − k 3 + √ k2 + 4x + (k − 1) √ 4k2 + 4(2k2 − x) k − 1 ,
proving (6). Differentiating with respect to x ∈ (0, 2k2) gives
dLE
dx = 2√ k2 + 4x − 2√ 4k2 + 4(2k2−x) k−1 ,
which is strictly decreasing (so LE(x) is strictly concave) and vanishes uniquely when k2 +
4x = 4k2 + 4(2k2−x) k−1 , i.e. 4kx = 3k3 + 5k2 ⇐⇒ x∗ = 3k2+5k 4 ∈ (0, 2k2) for all k ≥ 2. At
x = x∗, both radicals equal √ 4k2 + 5k identically (Lean Theorem 2), yielding (8). Expanding
k
√
4k2 + 5k = 2k2
√
1 + 5 4k = 2k2 + 5 4 k − 25 64 + O(k−1) gives LE(x∗) = 8 3 k2 + 11 12 k − 25 64 + O(k−1).
Non-asymptotically, LE(x∗) > LE(PA3k,2k+1) ⇐⇒ k √ 4k2 + 5k > 2k2 + k + 2 3 ⇐⇒ 9k2(4k2 +
5k) > (6k2 + 3k + 2)2, and LE(x∗) − LE(PA3k,2k+1) > k 4 − 3 2 ⇐⇒ 144k2(4k2 + 5k) >
(24k2 + 15k − 10)2, both proved unconditionally for all k ≥ 5 and k ≥ 7 respectively in Lean
Theorem 3.
7
Figure 3: (a) Exact small-order Laplacian energy comparison at n = 4, 5, 6 across unsigned
graphs, real signed graphs (R), and complex/quaternionic connections (C, H) (Theorem 1.3).
(b) Summary of the four constructive Lean 4.36.0 rfl matrix certificates (S4, L(K5, ∆i), C6,
and H18).
Part (b) (Complex 3 : 5 bordered-DFT saturation). For n = 12m (k = 4m, b1 = 3m,
b2 = 5m), let W ∈ S(C)4m×5m consist of rows 1, . . . , 4m of the DFT matrix (F5m)rs = e2πirs/(5m)
(excluding the constant row r = 0). Then W 15m = 0 and W W ∗ = 5mI4m, so H C m := [J4m×3m |
W ] satisfies H C m(H C m)∗ = J4m×3mJ ∗ 4m×3m + W W ∗ = 3mJ4m + 5mI4m. Thus x = (4m)(3m) +
5m = 12m2 + 5m = 3(4m)2+5(4m) 4 = x∗ identically! Subtracting LE(PA12m,8m+1) = 128 3 m2 + 8
3 m + 2 3 gives (9), strictly positive for every m ≥ 2 (as k = 4m ≥ 8 ≥ 5).
Part (c) (Pure-real Sylvester/Paley Hadamard family). Given any normalized real
Hadamard matrix Hb2 ∈ {±1}b2×b2 of order b2 ≥ 8 (first row +1b2 ), take any a = ⌊ 4 5 b2 + 1 2 ⌋ ≤
b2 − 1 rows from rows 2, . . . , b2 to form W ∈ {±1}a×b2 , so W 1b2 = 0 and W W T = b2Ia. Setting
b1 := 2a − b2 = 3 4 a + O(1) and H R := [Ja×b1 | W ] ∈ {±1}a×2a gives H R(H R)T = b1Ja + b2Ia
and x = ab1 + b2 = 3 4 a2 + O(a). Because LE(x) has vanishing first derivative at x∗, the O(a)
perturbation |x − x∗| = O(a) perturbs LE by only O(a−1) = O(1), preserving the full linear
excess a 4 − O(1) = n 12 − O(1). At b2 = 8 (p = 3, a = 6, b1 = 4, n = 18), x = 32 and γ = 8, giving
exact LE = 22 + 2
√
41 + 20
√
11 ≈ 101.139 > 302 3 ≈ 100.667 (certified in Lean Theorems 6–7
and Suite 3 for p = 3, 4, 5, 6).
4 Proof of Theorem 1.3: Exact Small-Order Quantum Hierar-
chies
Figure 3 summarizes the exact small-order quantum hierarchies at n = 4, 5, 6 and the construc-
tive Lean 4.36.0 algebraic witnesses.
Proof of Theorem 1.3. Part (a) (n = 4 three-tier separation). For any graph G on n = 4
vertices and any ω : ⃗E(G) → S(H), Cauchy–Schwarz gives
LE(G, ω) =
4∑
i=1
|λi − ¯d| ≤
vuu√4 4∑
i=1
(λi − ¯d)2 = √ 4S2(G), S2(G) := 4∑
v=1
(dv − ¯d)2 + 2m.
Suite 1 of verify_quantum_laplacian_energy.py evaluates S2(G) in exact integer arithmetic
over all 64 labeled 4-vertex graphs and certifies that S2(G) attains its unique maximum S2(K4) =
0 + 12 = 12 on K4, yielding the universal ceiling LE H max(4) ≤ √ 48 = 4 √ 3. Over {±i}, the
8
4 × 4 Hermitian skew-conference matrix S4 ∈ Z[i]4×4 with upper triangle (0, 1) = (0, 2) =
(0, 3) = (1, 2) = (2, 3) = +i and (1, 3) = −i obeys S2 4 = 3I4 (Lean Theorem 4 and Suite 1),
so spec(L(K4, S4)) = {(3 −
√
3)(2), (3 + √ 3)(2)} and LE(K4, S4) = 4 √ 3, proving LE C max(4) =
LE H max(4) = 4 √ 3.
Over unsigned graphs and real {±1} signings, Suite 1 enumerates all 64 labeled 4-vertex
graphs and every real spanning-forest switching class, computing exact Faddeev–LeVerrier char-
acteristic polynomials and rigorous zero-float rational Sturm bisection intervals for LE(G, σ):
• Unsigned: exactly 23 labeled graphs (1 copy of K4, 6 of K4 − e, 12 paw graphs, and 4 of
K3 ⊔ K1) attain LE = 6, and all other 41 labeled graphs satisfy LE < 6 strictly; hence
LE u max(4) = 6.
• Real signed (R): flipping one edge of K4 to −1 gives characteristic polynomial (x −
2)(x − 4)(x2 − 6x + 4) with spectrum {3 − √ 5, 2, 4, 3 + √ 5} ( ¯d = 3) and exact LE =
2+2
√
5 ≈ 6.47214, while every non-isomorphic switching class across all 64 labeled graphs
has rational interval upper bound strictly below 647213 100000 < 2 + 2 √ 5.
Lean Theorem 7 certifies 6 < 2 + 2
√
5 < 4
√
3, establishing (10).
Part (b) (n = 5 complex µ4 breakdown). On K5 with vertices {0, 1, 2, 3, 4}, assign +i
to the directed triangle (1, 2), (2, 3), (3, 1) (with −i on reversed arcs) and +1 to all remaining
7 edges. The vectors v1 = (3, 2, 2, 2, 3)T , v5 = (1, 0, 0, 0, −1)T , and v6 = (1, −1, −1, −1, 1)T are
pairwise orthogonal eigenvectors of L(K5, ∆i) with eigenvalues 1, 5, 6; on their 2-dimensional
orthogonal complement W = span{(0, 1, −1, 0, 0)T , (0, 0, 1, −1, 0)T }, the matrix satisfies (L −
4I5)2|W = 3IW (Lean Theorem 5) and TrR(L − 4I5)|W = (20 − 1 − 5 − 6) − 8 = 0, forcing
the remaining two eigenvalues to be 4 ±
√
3 (also verified via exact Z[i] Faddeev–LeVerrier
characteristic polynomial (x−1)(x−5)(x−6)(x2−8x+13) in Suite 2). With ¯d = 4, LE(K5, ∆i) =
3 +
√
3 + 1 +
√
3 + 2 = 6 + 2
√
3 ≈ 9.46410 > 46 5 = LE(PA5,4) (Lean Theorem 7). Suite 2 also
exhaustively checks all 64 real switching classes of K5 and certifies that every real signing of K5
satisfies LE(K5, σ) < 46 5 .
Part (c) (n = 6 real Paley breakdown). The symmetric Paley conference matrix
C6 ∈ {0, ±1}6×6 satisfies C2 6 = 5I6 and Tr(C6) = 0 (Lean Theorem 6 and Suite 2), so
spec(L(K6, C6)) = {(5 −
√
5)(3), (5 + √ 5)(3)} and LE(K6, C6) = 6 √ 5 > 38 3 = LE(PA6,5) (Lean
Theorem 7).
5 Formalization in Lean 4.36.0 and Zero-Float Certification
All extracted scalar algebraic identities and finite matrix certificates are checked independently
by two archived artifacts:
1. Constructive Lean 4.36.0 core (src/lean/QuantumLaplacianEnergyCore.lean).
Compiled with lean -DwarningAsError=true and zero Mathlib dependencies, all 7 pub-
lic theorems pass #print axioms with zero Classical.choice, zero sorryAx, and zero
Lean.ofReduceBool (Theorems 1–3 depend only on [propext, Quot.sound], Theo-
rems 4–6 only on [propext], and Theorem 7 on zero axioms). Theorems 1–3 formalize
the extracted scalar integer identities (Nikiforov’s sum-of-squares 4n3 − 27k2(n − k) =
(3k − 2n)2(n + 3k) and edge decomposition, the 3 : 5 radical collapse at 4x∗ = 3k2 + 5k,
and the cleared-denominator finite-k linear breakdown inequalities for k ≥ 5, 7); Theo-
rems 4–6 verify by definitional rfl the explicit list-matrix certificates S2 4 = 3I4, L(K5, ∆i)
eigensystem and (L − 4I)2 = 3I on the 2-dimensional complement, C2 6 = 5I6, and
H18H T 18 = 4J6 + 8I6; Theorem 7 proves the cleared-denominator separation inequalities
by decide. Quaternionic unitary diagonalization [8], Ky Fan variational bounds, calculus
concavity, and ring embeddings Z[i] ↪→ C are proved analytically in Sections 2–4.
9
2. AST-audited zero-float Python suite (src/python/verify_quantum_laplacian_
energy.py). Enforcing AST_FLOATS=0 and AST_DIVS=0 (--no-write supported), Suite 1
runs the exhaustive 64-graph n = 4 three-tier audit (S2(G) maximum, unsigned maxi-
mum 6, real switching-class maximum 2 + 2
√
5, and Z[i] check of S4); Suite 2 verifies
Z[i] Faddeev–LeVerrier on L(K5, ∆i), all 64 real switching classes of K5 strictly below
46
5 , and Paley C6; Suite 3 verifies the pure-real Sylvester Hadamard bordered split family
(p = 3..6, n = 18, 39, 78, 153) via exact integer Gram identities and math.isqrt lower
bounds beating Mojallal’s pineapple, plus the 3 : 5 stationary family (m = 2..20). Output
is archived in data/quantum_laplacian_energy_verification.json.
6 Discussion and Open Problems
Theorems 1.1–1.3 establish a sharp persistence-versus-breakdown dichotomy for Mojallal’s
September 2026 maximum Laplacian energy theorem [3]: while the leading quadratic constant
8
27 n2 is universally indestructible across all signed, complex magnetic, and quaternionic connec-
tions, the unsigned pineapple maximizer is beaten by a linearly growing + 1 12 n margin already
over pure real signs {±1} via 3 : 5 bordered-Hadamard complete split graphs.
Open problems.
1. Exact linear constant of LE R max(n) and LE C max(n). Theorem 1.1 bounds LE H max(n) ≤
8
27 n2 + √ 2 n3/2, while Theorem 1.2 attains 8 27 n2 + 11 36 n − O(1). Can any graph-connection
pair (G, ω) exceed 8 27 n2 + O(n) (e.g. by Θ(n3/2)), or is LE H max(n) = 8 27 n2 + c∗n + o(n) with
c∗ = 11 36 ?
2. Global optimality of x∗ = 3k2+5k 4 over non-commuting H ∈ S(H)k×2k. Does (8) remain
the exact global maximum of LE(S(3k, k), (+1, H)) over all unit-modulus cross blocks
H ∈ S(H)k×2k without the commutation assumption HH ∗ = αJk + γIk?
3. Asymptotic real-vs-complex separation in LE C max(n) − LE R max(n). At n = 4, LE C max(4) >
LE R max(4) strictly. Does strict real-vs-complex separation LE C max(n) > LE R max(n) occur
for infinitely many orders n (or for all n where Hadamard matrices of near-optimal order
b2 ≈ 5 12 n fail to exist)?
Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for algebraic
exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python verifica-
tion. All theorem statements, proofs, Lean kernels, and verification scripts were independently
checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/lean/
QuantumLaplacianEnergyCore.lean), zero-float verification script (src/python/verify_
quantum_laplacian_energy.py), figure generator (src/python/generate_figures.py), and
verification output (data/quantum_laplacian_energy_verification.json) are archived in
the AIRR repository under CC-BY-4.0 (manuscript), CC0-1.0 (data), and MIT (code).
References
[1] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017. doi: 10.1002/jgt.22057.
10
[2] Ivan Gutman and Bo Zhou. Laplacian energy of a graph. Linear Algebra and its Applications,
414(1):29–37, 2006. doi: 10.1016/j.laa.2005.09.008.
[3] Seyed Ahmad Mojallal. A proof of the maximum Laplacian energy conjecture for connected
graphs via a sharp eigenvalue-sum bound, September 2026. arXiv:2609.06442 [math.CO].
[4] Vladimir Nikiforov. Eigenvalues and degree deviation in graphs. Linear Algebra and its
Applications, 414(1):347–360, 2006. doi: 10.1016/j.laa.2005.10.011.
[5] Raymond E. A. C. Paley. On orthogonal matrices. Journal of Mathematics and Physics, 12
(1–4):311–320, 1933. doi: 10.1002/sapm1933121311.
[6] Cybele T. M. Vinagre, Renata R. Del-Vecchio, Dagoberto A. R. Justo, and Vilmar Trevisan.
Maximum Laplacian energy among threshold graphs. Linear Algebra and its Applications,
439(5):1479–1495, 2013. doi: 10.1016/j.laa.2013.04.022.
[7] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982. doi:
10.1016/0166-218X(82)90033-6.
[8] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applications,
251:21–57, 1997. doi: 10.1016/0024-3795(95)00543-9.
11
