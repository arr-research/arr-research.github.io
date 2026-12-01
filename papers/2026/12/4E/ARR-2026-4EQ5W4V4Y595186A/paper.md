# Sharp Median Eigenvalue (HL-Index) and Average Energy Laws over Signed, Complex Magnetic, and Quaternionic Graphs: The Platonic +i-Flux Monopole Classification and Three-Tier Quantum Separation

- **AIRR ID:** `ARR-2026-4EQ5W4V4Y595186A` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

We determine the exact sharp laws for the median eigenvalue magnitude (HL-index) R(G, omega) and average energy E(G, omega)/n of signed (R), complex magnetic (C), and quaternionic (H) adjacency operators A(G, omega) with unit-modulus connections omega: E(G) -> S(F). First, we prove universal parity-refined ceilings R(G, omega), E(G, omega)/n <= sqrt(d_bar) for even n = 2r (equality iff G is d-regular and A^2 = d I_n) and R(G, omega) <= sqrt((r/(r+1)) d_bar) for odd n = 2r + 1, together with universal real Clifford/Jordan-Wigner pi-flux hypercube saturation A(Q_d^pi)^2 = d I_{2^d} for every d >= 1 (breaking Mohar's planar bipartite subcubic bound R <= 1 by sqrt(3) at d = 3). Second, we prove the Platonic +i-Flux Monopole Classification: a spherical triangulation T admits uniform +i-flux iff 4 | F iff 2 | n, and the only regular spherical triangulations satisfying A^2 = d I_n over C or H are the Tetrahedron (d=3, Q=1), Octahedron (d=4, Q=2), and Icosahedron (d=5, Q=5) over Z[i], while an odd-wheel holonomy parity obstruction blocks R on both the Tetrahedron and Icosahedron (strict topological R < C separation). Third, we prove complete three-tier separation R < C < H on odd complete graphs K_{2r+1} (r >= 2): parity saturation is equivalent to a (2r+1)-vector ETF in F^r, universal integrality (c^2(r+1) != 2) strictly blocks R for all r >= 2, quadratic-residue Paley difference sets yield an infinite prime family p = 2r+1 == 3 (mod 4) attaining R_C(K_p) = (p-1)/sqrt(p+1) > R_R(K_p), and at the unique complex-Gerzon window K_5 (4 < 5) both R and C are strictly blocked while the regular 4-simplex on S^4 = HP^1 gives an explicit K_5^H matrix over Q(sqrt(6))[i,j,k] attaining R_H(K_5) = sqrt(8/3). We also show outerplanar C_4^(1-) breaks Chen-Wang-Zhang's sqrt(5)-1 minor-closed bound (R = sqrt(2)). Core integer algebraic lemmas and finite certificates are verified in standalone constructive Lean 4.36.0 (8 theorems, zero Classical.choice, zero sorry) and an AST-audited zero-float Z/Q/Z[i]/Q(sqrt(6))[i,j,k] Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Sharp Median Eigenvalue (HL-Index) and Average
Energy Laws over Signed, Complex Magnetic, and
Quaternionic Graphs: The Platonic +i-Flux
Monopole Classification and Three-Tier Quantum
Separation
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-4EQ5W4V4Y595186A (v1)
MSC 2020: 05C50, 05C22, 05C10, 15A42, 42C15
Abstract
The median eigenvalue magnitude (HL-index) R(G) = max{|λ⌊(n+1)/2⌋|, |λ⌈(n+1)/2⌉|}
and average energy E(G)/n = 1 n ∑n i=1 |λi| of unsigned graphs have witnessed major break-
throughs in 2026, including Acharya, Jiang, and Zhang’s resolution of Mohar’s bounded-
degree problems (arXiv:2603.27434) and Chen, Wang, and Zhang’s sharp bound R(G) ≤√
5 − 1 for K4-minor-free and K2,3-minor-free graphs (arXiv:2608.09353). Here we deter-
mine the exact sharp laws for R(G, ω) and E(G, ω)/n across signed, complex magnetic, and
quaternionic adjacency operators A(G, ω) with unit-modulus edge connections ω : E(G) →
S(F) (F ∈ {R, C, H}).
We establish four main results. First, we prove universal parity-refined ceilings R(G, ω) ≤√ ¯d and E(G, ω)/n ≤ √ ¯d for even n = 2r (with equality in either if and only if G is
d-regular and A(G, ω)2 = dIn) and R(G, ω) ≤ √ r r+1 ¯d for odd n = 2r + 1 (with equal-
ity if and only if A(G, ω) is a two-eigenvalue Hermitian signature matrix with spectrum
{+
√
r
r+1
¯d
(r+1)
, −
√
r+1
r
¯d
(r)
} up to sign). In stark contrast to unsigned graphs—where
A(G)2 = dIn is impossible for every d ≥ 2—the Clifford/Jordan–Wigner π-flux hypercubes
Qπ d satisfy A(Qπ d )2 = dI2d over R for every d ≥ 1, saturating both R and E/n at √ d (and
at d = 3 breaking Mohar’s planar bipartite subcubic theorem R ≤ 1 by
√
3×). Second,
we prove the Platonic +i-Flux Monopole Classification: a spherical triangulation T admits
a uniform +i-flux U (1)-connection if and only if 4 | F ⇐⇒ 2 | n, and the only regular
spherical triangulations satisfying A(T, ω)2 = dIn over C or H are the three simplicial Pla-
tonic solids—Tetrahedron (d = 3, Q = 1), Octahedron (d = 4, Q = 2), and Icosahedron
(d = 5, Q = 5)—all realized over Z[i], whereas an odd-wheel holonomy parity obstruction
forbids real signed solutions on both the Tetrahedron and the Icosahedron (proving strict
topological R < C separation). Third, we prove complete three-tier division-algebra sep-
aration R < C < H on odd complete graphs K2r+1 (r ≥ 2): parity-ceiling saturation is
equivalent to a (2r + 1)-vector equiangular tight frame (ETF) in Fr ; a universal integrality
obstruction (c2(r + 1) ⁄= 2) strictly blocks R for every r ≥ 2, the quadratic-residue Paley
difference sets yield an infinite prime family p = 2r + 1 ≡ 3 (mod 4) (p = 7, 11, 19, 23, . . . ,
beginning with the Fano plane PG(2, 2) on K7) attaining RC(Kp) = p−1√p+1 strictly above
RR(Kp), and at the unique complex-Gerzon window K5 (r = 2, 4 < 5) both R and C
are strictly blocked while the regular 4-simplex on S4 ∼= HP1 yields an explicit K H 5 ma-
trix over Q(
√
6)[i, j, k] attaining RH(K5) =
√
8/3. We also show that even the outerpla-
nar C (1−) 4 breaks Chen–Wang–Zhang’s √ 5 − 1 bound (R = √ 2). Core integer algebraic
1
AIRR.SCIENCE  ·  ARR-2026-4EQ5W4V4Y595186A v1  [math.CO]  1 Dec 2026

--- PAGE ---

lemmas and finite certificates are formalized in a standalone constructive Lean 4.36.0 mod-
ule (8 theorems, zero Classical.choice, zero sorry) alongside an AST-audited zero-float
Z/Q/Z[i]/Q(
√
6)[i, j, k] Python suite.
1 Introduction and Main Results
Let G = (V, E) be a simple undirected graph on n = |V | ≥ 2 vertices with e(G) = |E| edges,
average degree ¯d = 2e(G)/n, and maximum degree ∆. For a Hermitian matrix M ∈ Fn×n over a
real associative normed division algebra F ∈ {R, C, H} with real eigenvalues λ1(M ) ≥ λ2(M ) ≥
· · · ≥ λn(M ) (right-eigenvalues for F = H [10]), define the median eigenvalue magnitude (or
HL-index, introduced by Fowler and Pisanski [4] and Mohar [5, 6]) and the average energy per
vertex [8] by
R(M ) := max
{
|λ⌊(n+1)/2⌋(M )|, |λ⌈(n+1)/2⌉(M )|
}
, E(M ) n := 1 n n∑ i=1 |λi(M )|. (1)
For unsigned graphs (M = A(G)), Mohar [5] proved that every bipartite planar subcubic graph
(∆ ≤ 3) satisfies R(G) ≤ 1, and subsequently investigated sharp degree-dependent bounds [6].
Recently, Acharya, Jiang, and Zhang [1] resolved Mohar’s bounded-degree median eigenvalue
problems for all but finitely many degrees and sharpened average energy bounds generalizing van
Dam, Haemers, and Koolen [8], while Chen, Wang, and Zhang [2] proved the sharp minor-closed
bound
R(G) ≤
√
5 − 1 ≈ 1.236068 (2)
for every unsigned K4-minor-free or K2,3-minor-free graph G.
In this paper we study R(G, ω) := R(A(G, ω)) and E(G, ω)/n := E(A(G, ω))/n for signed
(F = R [9]), complex magnetic (F = C), and quaternionic (F = H) adjacency matrices A(G, ω),
where ω : E(G) → S(F) := {z ∈ F : |z| = 1} satisfies ω(v, u) = ω(u, v), A(G, ω)uv = ω(u, v) for
uv ∈ E(G), and A(G, ω)uv = 0 otherwise. Because frustration removes the nonnegative Perron
eigenvector that constrains unsigned spectra, signed and magnetic connections dramatically
reshape both the HL-index and average energy, unlocking exact saturation of universal Frobenius
bounds as well as genuine topological and Gerzon-type separations across R < C < H.
Theorem 1.1 (Parity-Refined Universal Ceilings, Rigidity, and Clifford Hypercube Saturation).
Let F ∈ {R, C, H}, let G = (V, E) be any simple graph on n ≥ 2 vertices with average degree
¯d = 2e(G)/n and maximum degree ∆, and let ω : E → S(F) be any unit-modulus connection.
(a) (Even order n = 2r.) Both the HL-index and average energy satisfy
R(G, ω) ≤
√
¯d ≤ √ ∆, E(G, ω) n ≤ √ ¯d ≤ √ ∆. (3)
Equality holds in either bound (for ¯d > 0) if and only if G is d-regular (d = ¯d) and
A(G, ω)2 = dIn, in which case A(G, ω) has spectrum {+ √ d (r) , − √ d (r) } and attains equality
in both bounds simultaneously.
(b) (Odd order n = 2r + 1.) The HL-index satisfies the strictly tighter parity ceiling
R(G, ω) ≤
√ r
r + 1
¯d ≤
√ r
r + 1 ∆, (4)
with equality (for ¯d > 0) if and only if A(G, ω) has precisely two distinct eigenvalues:
+
√
r
r+1
¯d (multiplicity r + 1) and −
√
r+1
r
¯d (multiplicity r), or the negated spectrum.
2

--- PAGE ---

(c) (Unsigned impossibility vs. universal real Clifford saturation.) Over unsigned graphs (ω ≡
+1), A(G)2 = dIn has no solution for any d ≥ 2. By contrast, over R, the Clifford/Jordan–
Wigner π-flux hypercube Qπ d on 2d vertices (bipartite, d-regular, ω(x, x⊕ej ) = (−1)
∑
s<j xs )
satisfies A(Qπ d )2 = dI2d for every integer d ≥ 1, simultaneously achieving R(Qπ d ) =
E(Qπ d )/2d = √ d. In particular, Qπ 3 is planar, bipartite, and cubic with R(Qπ 3 ) = √ 3,
breaking Mohar’s unsigned planar bipartite subcubic bound R(G) ≤ 1 [5] by a factor of√
3.
Theorem 1.2 (Platonic +i-Flux Monopole Classification and Real Odd-Wheel Obstruction).
Let T be a spherical triangulation (a 3-connected maximal planar graph) on n ≥ 4 vertices with
F = 2n − 4 triangular faces.
(a) (Dirac flux quantization.) T admits a U (1)-connection ω : E(T ) → S(C) whose ori-
ented holonomy around every positively oriented triangle equals +i if and only if 4 | F ,
equivalently if and only if n is even (corresponding to integer total monopole charge
Q = F/4 = (n − 2)/2 ∈ Z>0).
(b) (Complete classification of regular spherical triangulations with A2 = dIn.) A d-regular
spherical triangulation T admits a unit-modulus connection ω : E(T ) → S(F) (F ∈ {C, H})
satisfying A(T, ω)2 = dIn if and only if T is one of the three simplicial Platonic solids:
• Tetrahedron K4 (d = 3, n = 4, F = 4, Q = 1, R =
√
3),
• Octahedron K2,2,2 (d = 4, n = 6, F = 8, Q = 2, R = 2),
• Icosahedron (d = 5, n = 12, F = 20, Q = 5, R =
√
5).
In all three cases, the uniform +i-flux connection over Z[i] achieves A(T, ωi)2 = dIn and
saturates both R =
√
d and E/n =
√
d.
(c) (Odd-wheel real obstruction and topological R < C separation.) If a graph G contains
a vertex v whose neighborhood induces an odd cycle C2m+1 (a local odd wheel W2m+1),
then A(G, ω)2 = dIn has no solution over R. Consequently, neither the Tetrahedron nor
the Icosahedron (nor any 5-regular spherical triangulation) admits a real signed A2 = dIn,
establishing strict topological separation R < C on both. (Among the remaining two
Platonic solids, the Cube Qπ 3 attains A2 = 3I8 over R via π-flux on its 6 square faces,
while the Dodecahedron admits no solution over R, C, H because all 60 distance-2 vertex
pairs share a unique common neighbor cuv = 1.)
Theorem 1.3 (Three-Tier Division-Algebra Separation R < C < H and Minor-Closed Break-
down). For each F ∈ {R, C, H} and graph G, write RF(G) := supω:E(G)→S(F) R(G, ω).
(a) (ETF equivalence, universal real integrality obstruction, infinite Paley R < C family, and
unique complex-Gerzon R, C < H window.) For every odd n = 2r + 1 (r ≥ 2), RF(K2r+1)
attains the parity ceiling λ+(r) :=
√
2r2
r+1 of (4) if and only if Fr admits a (2r + 1)-vector
equiangular tight frame (ETF) with Welch inner-product modulus
√
r+1
2r2 . In particular:
• Universal real non-attainment (∀ r ≥ 2): Saturation forces A2 + √ 2 r+1 A =
2rI2r+1, which has no solution over R because c2(r + 1) = 2 has no integer solution
for r ≥ 2; hence RR(K2r+1) <
√
2r2
r+1 strictly for every r ≥ 2.
• Infinite Paley R < C family (p = 2r + 1 ≡ 3 (mod 4) prime): For every prime
p ≡ 3 (mod 4) (p = 7, 11, 19, 23, . . . , starting with the Fano plane PG(2, 2) Singer
difference set D = {1, 2, 4} ⊂ Z/7Z on K7), the quadratic-residue Paley difference
set D = (F× p )2 ⊂ Z/pZ constructs a cyclic complex ETF matrix A(KC p ) attaining
RC(Kp) = p−1√p+1 > RR(Kp) (for K7, RC(K7) = 3√ 2 ≈ 2.121320 > RR(K7)).
3

--- PAGE ---

Table 1: Summary of unsigned vs. signed/magnetic/quaternionic HL-index R(G, ω) across major
graph families.
Graph Family Unsigned Bound Real R Complex C Quaternionic H
d-regular (d ≥ 2) <
√
d (no A2 = dI) √ d (Qπ d ) √ d √ d
Planar bipartite subcubic ≤ 1 [5]
√
3 (Qπ 3 ) √ 3 √ 3
K4-minor-free ≤
√
5 − 1 [2] ≥
√
2 (C (1−) 4 ), < 2 ≥ √ 2, < 2 ≥ √ 2, < 2
K2,3-minor-free (K4) ≤
√
5 − 1 [2] RR(K4) = 1 RC(K4) =
√
3
√
3
Planar (e ≤ 3n − 6) <
√
6 ≥ 2 (K ± 2,2,2), < √ 6 ≥ √ 5 (IcoC), < √ 6 ≥ √ 5, < √ 6
Odd K5 (r = 2) R(K5) = 1 RR(K5) = 1 RC(K5) <
√
8/3 RH(K5) =
√
8/3
Odd Kp (p ≡ 3 mod 4 prime) R(Kp) = 1 RR(Kp) < p−1√p+1 RC(Kp) = p−1√p+1 p−1√p+1
• Unique complex-Gerzon R, C < H window (K5, r = 2): Comparing 2r + 1
against the real, complex, and quaternionic Gerzon bounds
(r+1
2
)
, r2, and 2r2 − r
in Fr isolates r = 2 as the unique odd order where complex Gerzon (4 < 5) strictly
blocks both R and C (with RR(K5) = 1 by exact exhaustive audit and RC(K5) <√
8/3), and r = 3 (K7) as the only additional real-Gerzon window (6 < 7). Over H,
stereographic projection of the regular 4-simplex on S4 ∼= HP1 yields an explicit unit-
modulus matrix A(KH 5 ) ∈ Q( √ 6)[i, j, k]5×5 satisfying A2 + 2√ 6 A = 4I5 with spectrum
{+
√
8/3
(3)
, −
√
6
(2)
}, proving RH(K5) =
√
8/3 ≈ 1.632993.
(b) (Breakdown of Chen–Wang–Zhang’s minor-closed bound.) Over K4-minor-free (series-
parallel) and outerplanar graphs (e ≤ 2n − 3), RF(G) < 2 universally for F ∈ {R, C, H},
while the outerplanar bipartite signed cycle C(1−) 4 attains RR(C(1−) 4 ) = √ 2 ≈ 1.414214 >√
5−1 (breaking (2)) and is the unique connected K4-minor-free graph satisfying A2 = dIn
(d ≥ 2). Over K2,3-minor-free graphs, K4 yields RR(K4) = 1 <
√
3 = RC(K4). Over
all planar graphs (e ≤ 3n − 6), RF(G) <
√
6 ≈ 2.449490 universally, while the +i-flux
Icosahedron reaches
√
5 ≈ 2.236068.
Theorem 1.4 (Constructive Lean 4.36.0 Core and Zero-Float Exact Verification). The
core integer algebraic lemmas underlying Theorems 1.1–1.3—specifically the parity HL-index
reduction (given the Cauchy–Schwarz hypothesis), Euler flux quantization, the simplicial
Platonic degree classification, the inductive odd-wheel real obstruction, universal real integrality
c2(r + 1) ⁄= 2, the Gerzon parity windows, the KH 5 norm and polynomial identities, and the
strict separation inequalities—are formalized in the standalone Mathlib-free Lean 4.36.0 module
src/lean/MagneticMedianPlatonicCore.lean (8 public theorems, -DwarningAsError=true,
zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). Independently, the AST-
audited zero-float Python suite src/python/verify_magnetic_median.py (AST_FLOATS=0,
AST_DIVS=0) verifies entry-by-entry all three +i-flux Platonic Z[i] matrices, the real signed
Octahedron, all six Clifford hypercubes Qπ 1 , . . . , Qπ 6 , the exact Q( √ 6)[i, j, k] matrix A(KH 5 ),
the quadratic-residue Paley difference sets for p ∈ {7, 11, 19, 23}, the 60 cuv = 1 pairs of the
Dodecahedron, and exhaustive Faddeev–LeVerrier plus rational Sturm audits of all 729 signed
graphs on n = 4 and all switching classes of K± 4 and K± 5 .
2 Proof of Theorem 1.1: Parity Ceilings and Clifford Hyper-
cubes
Let A = A(G, ω) ∈ Fn×n (F ∈ {R, C, H}) be Hermitian with zero diagonal and |Auv| = 1 for
uv ∈ E(G). For any M ∈ Fn×n, define the real trace TrR(M ) := Re(Tr(M )) = ∑n u=1 Re(Muu).
Via the standard symplectic embedding χ : Hn×n ↪→ C2n×2n [10], every Hermitian A ∈ Fn×n is
4

--- PAGE ---

unitarily diagonalizable (A = U ΛU ∗) with n real eigenvalues λ1 ≥ · · · ≥ λn (right-eigenvalues
for F = H, each appearing with doubled multiplicity in χ(A)) that depend continuously on the
entries of A—hence R(G, ω) is continuous on the compact unit-sphere product S(F)e(G)—and
satisfy
n∑
i=1
λi = TrR(A) = 0,
n∑
i=1
λ2 i = TrR(A2) = ∑
u,v
|Auv|2 = 2e(G) = n ¯d. (5)
Proof of Theorem 1.1. Parts (a) and (b) (Parity-refined Cauchy–Schwarz bounds and
rigidity). Let m ∈ {1, . . . , n − 1} and k := n − m ≥ 1. Suppose λm ≥ t ≥ 0. Then the m
largest eigenvalues satisfy λ1 ≥ · · · ≥ λm ≥ t ≥ 0, so
Q1 :=
m∑
i=1
λ2 i ≥ mt2, S :=
m∑
i=1
λi ≥ mt ≥ 0.
By (5), the remaining k eigenvalues sum to −S, so Cauchy–Schwarz gives kQ2 ≥ S2 ≥ m2t2
where Q2 := ∑n i=m+1 λ2 i . Multiplying Q1 ≥ mt2 by k and adding kQ2 ≥ m2t2 yields (Lean
Theorem 1)
m(m + k)t2 ≤ k(Q1 + Q2) = kn ¯d =⇒ t ≤
√
k
m
¯d. (6)
Since m + k = n, we now specialize by parity of n:
• For even n = 2r: let R(G, ω) = max(|λr|, |λr+1|). Replacing ω by −ω (which negates
the spectrum and preserves R) if necessary, we may assume t := R(G, ω) = λr ≥ 0.
Setting m = k = r in (6) gives R(G, ω) ≤
√ ¯d ≤ √ ∆. For ¯d > 0, equality forces
λ1 = · · · = λr =
√ ¯d (from Q1 = rt2) and λr+1 = · · · = λ2r = − √ ¯d (from rQ2 = S2 =
r2t2), which is equivalent to A2 = ¯dIn. Comparing diagonals gives du = (A2)uu = ¯d
for every u ∈ V , so G is d-regular (d = ¯d). For average energy, Cauchy–Schwarz gives
(∑n i=1 |λi|)2 ≤ n ∑n i=1 λ2 i = n2 ¯d, so E(G, ω)/n ≤ √ ¯d, with equality (for ¯d > 0) if and only
if |λi| =
√ ¯d for all i, equivalently A2 = ¯dIn (which forces n even because ∑ λi = 0).
• For odd n = 2r + 1: here R(G, ω) = |λr+1|. Replacing ω by −ω if needed so that
t := λr+1 ≥ 0, setting m = r+1 and k = r in (6) yields R(G, ω) ≤
√
r
r+1
¯d ≤ √ r r+1 ∆. For
¯d > 0, equality holds if and only if λ1 = · · · = λr+1 = t and λr+2 = · · · = λ2r+1 = − r+1 r t
(up to overall sign).
Part (c) (Unsigned impossibility and Clifford hypercube saturation). If ω ≡ +1
(unsigned) and d ≥ 2, any d-regular graph contains a vertex w with two distinct neighbors u, v,
so (A(G)2)uv = |N (u) ∩ N (v)| ≥ 1 > 0, making A(G)2 = dIn impossible.
Over R, let d ≥ 1 and identify V (Qd) = {0, 1}d with the standard basis of (R2)⊗d. Define
the real symmetric Pauli matrices σx = ( 0 1 1 0 ) and σz = ( 1 0 0 −1 ) , which satisfy σ2 x = σ2 z = I2 and
σxσz = −σz σx. For each j ∈ {1, . . . , d}, set
Γj := σ⊗(j−1) z ⊗ σx ⊗ I ⊗(d−j) 2 ∈ {0, ±1}2d×2d .
Then Γj is symmetric with (Γj )x,y = (−1)
∑
s<j xs if y = x ⊕ ej and 0 otherwise, so A(Qπ d ) :=∑d
j=1 Γj is a real signed adjacency matrix of the d-dimensional hypercube Qd. Because Γ2 j = I2d
and Γj Γℓ + ΓℓΓj = 0 for all j ⁄= 𝓁, we obtain immediately
A(Qπ d )2 =
d∑
j=1
Γ2 j + ∑
1≤j<ℓ≤d
(Γj Γℓ + ΓℓΓj ) = dI2d .
By part (a), R(Qπ d ) = E(Qπ d )/2d = √ d. For d = 3, Q3 is planar, bipartite, and 3-regular, so
R(Qπ 3 ) = √ 3 exceeds Mohar’s unsigned bound 1 [5] by √ 3×.
5

--- PAGE ---

Figure 1: Complete Platonic +i-flux monopole classification (Theorem 1.2): uniform +i-flux
over Z[i] saturates A2 = dIn on all three simplicial Platonic solids (K4, Octahedron, Icosahe-
dron), while the odd-wheel obstruction forbids real solutions on K4 and Icosahedron and cuv = 1
blocks the Dodecahedron over R, C, H.
3 Proof of Theorem 1.2: The Platonic +i-Flux Monopole Clas-
sification
Figure 1 summarizes the complete classification of all five Platonic solids and spherical triangu-
lations.
Proof of Theorem 1.2. Part (a) (Dirac flux quantization). Embed the spherical triangula-
tion T on the oriented 2-sphere S2, orienting each of the F triangular faces counterclockwise.
Since every face has 3 edges and every edge bounds 2 faces with opposite orientations, 2e = 3F ;
combined with Euler’s formula n − e + F = 2, this gives F = 2n − 4 and e = 3n − 6 (Lean
Theorem 2).
• Necessity: For any U (1)-connection ω : E(T ) → S(C), the product of the oriented
face holonomies h(f ) := ω(u, v)ω(v, w)ω(w, u) over all F faces cancels every edge weight
against its inverse ω(u, v)ω(v, u) = 1, hence ∏ f h(f ) = 1. If h(f ) = +i for every face f ,
then iF = 1, so 4 | F ⇐⇒ 2 | n (Lean Theorem 2).
• Suﬀiciency: Suppose 4 | F . Fix a spanning tree T of T and set ω(e) = 1 on all n − 1 edges
of T . The dual graph T ∗ is connected, and the dual edges not crossing T form a spanning
tree T ∗ of T ∗ on the F faces (since e − (n − 1) = F − 1). Root T ∗ at an arbitrary face f0
and traverse T ∗ from the leaves inward: each non-root face f has a unique undetermined
edge (its parent dual edge in T ∗), whose weight in {±1, ±i} is uniquely determined by
h(f ) = +i. Finally, at the root face f0, all three boundary edges are determined and
satisfy h(f0) =
(∏
f ̸=f0 h(f )
)−1 = i−(F −1) = i1−F = +i because 4 | F . Thus every face
has holonomy +i, with integer monopole charge Q = F/4 = (n − 2)/2.
Part (b) (Classification of regular spherical triangulations). If T is a d-regular
spherical triangulation, then d ≥ 3 (by 3-connectivity), dn = 2e = 3F , and n − e + F = 2,
which forces (6 − d)n = 12. As formalized in Lean Theorem 3, the only integer solutions
with d ≥ 3, n ≥ 4 are (d, n, F ) ∈ {(3, 4, 4), (4, 6, 8), (5, 12, 20)}, corresponding uniquely to the
6

--- PAGE ---

Tetrahedron (K4), Octahedron (K2,2,2), and Icosahedron. All three have 4 | F , so by part (a)
each admits a uniform +i-flux connection ωi : E(T ) → {±1, ±i}.
To prove A(T, ωi)2 = dIn in all three cases, consider any pair of distinct vertices u ⁄= v.
Observe the diamond cancellation rule: whenever two adjacent oriented triangles (u, a, v) and
(v, b, u) share the edge uv (or (u, a, b) and (v, b, a) share the edge ab), the 4-cycle u → a → v →
b → u bounds two triangles with the same orientation and therefore has holonomy (+i)(+i) =
−1, meaning ωi(u, a)ωi(a, v) + ωi(u, b)ωi(b, v) = 0.
• On K4, every distinct pair u ⁄= v is adjacent and shares two triangles, so (A2)uv = 0 by
diamond cancellation.
• On the Octahedron K2,2,2, every adjacent pair shares two triangles ( =⇒ (A2)uv = 0).
Every non-adjacent (antipodal) pair (u, v) has 4 common neighbors w1, w2, w3, w4 form-
ing an equatorial 4-cycle; for each r ∈ Z/4Z, the 4-cycle u → wr → v → wr+1 → u
bounds two triangles (u, wr, wr+1) and (v, wr+1, wr) with total holonomy (+i)(+i) =
−1, so ωi(u, wr+1)ωi(wr+1, v) = −ωi(u, wr)ωi(wr, v). Thus the four terms alternate
+z, −z, +z, −z and sum to 0.
• On the Icosahedron, every adjacent pair shares 2 triangles ( =⇒ (A2)uv = 0); every
distance-2 pair (u, v) shares exactly 2 common neighbors w1, w2 that are themselves ad-
jacent, so u → w1 → v → w2 → u bounds the two triangles (u, w1, w2) and (v, w2, w1)
with holonomy (+i)(+i) = −1 ( =⇒ (A2)uv = 0); and antipodal pairs have distance 3
(cuv = 0).
Hence A(T, ωi)2 = dIn for all three simplicial Platonic solids (independently checked entry-by-
entry in Suite 1 of verify_magnetic_median.py).
Part (c) (Odd-wheel real obstruction and remaining Platonic solids). Suppose G
contains a hub vertex v0 whose neighborhood induces an odd cycle w0 − w1 − · · · − w2m − w0
(a local wheel W2m+1 with indices taken in Z/(2m + 1)Z), and suppose A(G, ω)2 = dIn over
R (ω ∈ {±1}). By gauge switching at w0, . . . , w2m (conjugating A by a diagonal sign matrix,
which preserves A2 = dIn), we may assume ω(v0, wj ) = +1 for every j ∈ Z/(2m + 1)Z. Then
for each j, the common neighbors of v0 and wj are precisely wj−1 and wj+1, so
0 = (A2)v0,wj = ω(v0, wj−1)ω(wj−1, wj ) + ω(v0, wj+1)ω(wj+1, wj ) = sj−1 + sj ,
where sj := ω(wj , wj+1) ∈ {±1}. Thus sj+1 = −sj for every j. Stepping 2m + 1 times around
the odd cycle yields s0 = s2m+1 = (−1)2m+1s0 = −s0, impossible for s0 ∈ {±1} (formalized
inductively in Lean Theorem 4). Since every vertex of K4 has a W3 neighborhood and every
vertex of the Icosahedron (or any 5-regular spherical triangulation) has a W5 neighborhood,
neither admits a real signed A2 = dIn. Because Theorem 1.1(a) characterizes equality R(T, ω) =√
d by A(T, ω)2 = dIn and the space {±1}e(T ) of real signings is finite, it follows immediately that
RR(K4) <
√
3 = RC(K4) and RR(Ico) <
√
5 = RC(Ico) strictly. By contrast, the Octahedron
has even degree 4 and admits an explicit real signed A2 = 4I6 (verified in Suite 1), the Cube
Qπ 3 attains A2 = 3I8 over R by Theorem 1.1(c), and the Dodecahedron has 60 distance-2 pairs
with cuv = 1 common neighbor, so |(A2)uv| = 1 ⁄= 0 for every unit-modulus connection over
R, C, H.
4 Proof of Theorem 1.3: Three-Tier Separation R < C < H and
Minor-Closed Breakdown
Proof of Theorem 1.3. Part (a) (ETF equivalence, universal real integrality, Paley R <
C family, and KH 5 ). Fix r ≥ 2 and n = 2r + 1, so ¯d = 2r on Kn and the parity ceiling (4) is
7

--- PAGE ---

Figure 2: (a) Comparison of n = 2r + 1 against the real, complex, and quaternionic Gerzon
bounds in Fr, isolating the two unique separation windows r = 2 (K5: R, C < H) and r = 3
(K7: R < C). (b) Certified exact HL-index jumps across division-algebra tiers.
λ+ :=
√
2r2
r+1 = r
√
2
r+1 , with partner eigenvalue −λ− := −
√
2(r + 1) = −(r + 1)
√
2
r+1 , whence
λ+ + λ− = (2r + 1)
√
2
r+1 , λ− − λ+ =
√
2
r+1 , and λ+λ− = 2r.
By Theorem 1.1(b), A = A(Kn, ω) attains R(Kn, ω) = λ+ if and only if (after possibly
replacing A by −A) A has eigenvalues +λ+ (multiplicity r + 1) and −λ− (multiplicity r),
equivalently (A − λ+In)(A + λ−In) = 0. Setting
P := 1 λ+ + λ− ( λ+In − A ) ∈ Fn×n,
this holds if and only if P is a rank-r orthogonal projection over F with constant diagonal
Puu = λ+ λ++λ− = r 2r+1 and constant off-diagonal modulus
|Puv| = 1 λ+ + λ− = 1 2r + 1
√
r + 1
2 (u ⁄= v).
Scaling G := 2r+1 r P yields G2 = 2r+1 r G, Guu = 1, and |Guv| = √ r+1 2r2 < 1 for u ⁄= v; thus G =
U ∗U is the Gram matrix of a (2r + 1)-vector equiangular tight frame (ETF) u1, . . . , u2r+1 ∈ Fr
attaining the Welch bound α :=
√
r+1
2r2 . Conversely, any (2r + 1)-vector ETF in Fr yields a
rank-r orthogonal projection P = r 2r+1 G and hence a zero-diagonal unit-modulus Hermitian
matrix A = λ+In − (λ+ + λ−)P on K2r+1 attaining R(K2r+1, ω) = λ+.
• Universal real integrality obstruction (∀ r ≥ 2): From (A − λ+In)(A + λ−In) = 0 we obtain
A2 +
√
2
r + 1 A = 2rI2r+1.
For any u ⁄= v, comparing the (u, v) entry gives (A2)uv + √ 2 r+1 Auv = 0. If F = R,
then Auv ∈ {±1} and (A2)uv ∈ Z, forcing the integer c := −(A2)uvAuv ∈ Z to satisfy
c2(r + 1) = 2, which has no integer solution for any r ≥ 2 (Lean Theorem 5). Because
{±1}(2r+1 2 ) is finite, RR(K2r+1) < λ+(r) strictly for every r ≥ 2.
• Infinite Paley R < C family (p = 2r + 1 ≡ 3 (mod 4) prime): Let p ≡ 3 (mod 4) be any
prime (infinitely many by Dirichlet’s theorem) and let D = (F× p )2 ⊂ Z/pZ be the set of
8

--- PAGE ---

r = (p − 1)/2 nonzero quadratic residues modulo p. Since −1 /∈ D, D is a classical Paley
(p, r, λ)-difference set with λ = p−3 4 = r−1 2 , meaning every nonzero d ∈ Z/pZ has exactly
λ representations a − b ≡ d (mod p) with a, b ∈ D (for p = 7, D = {1, 2, 4} is the Fano
plane PG(2, 2) Singer difference set [7]). With ζ = e2πi/p, define the rank-r partial Fourier
projection Qjℓ := 1 p ∑ a∈D ζ a(j−ℓ), which has diagonal r/p. For j ⁄= 𝓁,
⏐⏐⏐ ∑
a∈D
ζ a(j−ℓ)
⏐⏐⏐ 2 = ∑
a,b∈D
ζ (a−b)(j−ℓ) = r + λ
p−1∑
d=1
ζ d(j−ℓ) = r − λ = r + 1 2 ,
so |Qjℓ| = 1 p
√
r+1
2 . Setting A(KC p ) := p−1√p+1 Ip − 2p√p+1 Q produces a zero-diagonal
unit-modulus complex Hermitian matrix with eigenvalues + p−1√p+1 (multiplicity p+1 2 ) and
−√p + 1 (multiplicity p−1 2 ), proving RC(Kp) = p−1√p+1 > RR(Kp) for every prime p ≡ 3
(mod 4) (verified zero-float for p ∈ {7, 11, 19, 23} in Suite 2).
• Gerzon bounds and the unique complex-Gerzon R, C < H window (K5, r = 2): For any
(2r + 1)-vector ETF u1, . . . , u2r+1 ∈ Fr, the rank-1 orthogonal projections Πi = uiu∗ i ∈
Hermr(F) satisfy (using Re(pq) = Re(qp) for p, q ∈ H)
TrR(ΠiΠj ) = Re
(
Tr(uiu∗ i uj u∗ j ) ) = Re ( (u∗ i uj )(u∗ j ui) ) = |⟨ui, uj ⟩|2,
so their Gram matrix in the Euclidean space (Hermr(F), TrR) is (1 − α2)In + α2Jn with
α2 = r+1 2r2 < 1, which is strictly positive definite. Thus Π1, . . . , Π2r+1 are R-linearly
independent, giving the Gerzon bound [3]
2r + 1 ≤ dimR Hermr(F) =



r(r + 1)/2 (F = R),
r2 (F = C),
2r2 − r (F = H).
By Lean Theorem 6, 2r + 1 ≤ r(r + 1)/2 for all r ≥ 4, leaving r = 3 (6 < 7 ≤ 9) as
the second real-Gerzon window and r = 2 (K5: 3 < 5, 4 < 5, 6 ≥ 5) as the unique odd
order where complex Gerzon strictly blocks both R and C. By continuity of R(K5, ω) on
the compact torus S(C)10, RC(K5) < √ 8/3 strictly (and Suite 2 exhaustively certifies
RR(K5) = 1 over all 64 switching classes of K± 5 ).
To construct A(KH 5 ) explicitly over H, identify the quaternionic projective line HP1
with the 4-sphere S4 = {(t, x) ∈ R × H : t2 + |x|2 = 1} via the map (t, x) ↦→ u =(√
(1 + t)/2, x/
√
2(1 + t)
)
∈ H2, which satisfies |⟨up, uq⟩|2 = 1+p·q 2 . Place 5 vertices of
a regular 4-simplex on S4: p0 = (1, 0) and pa = ( − 1 4 , √ 15 4 qa ) (a = 1, 2, 3, 4), where
qa = 1√ 3 ta ∈ Im(H) for the four tetrahedral vectors t1 = (1, 1, 1), t2 = (1, −1, −1),
t3 = (−1, 1, −1), t4 = (−1, −1, 1). Then pi · pj = − 1 4 for all i ⁄= j, giving unit vectors
u0 = (1, 0) and ua = (
√
3/8,
√
5/8 qa) with |⟨ui, uj ⟩|2 = 3 8 . Setting Aij := − √ 8/3 ⟨ui, uj ⟩
for i ⁄= j yields A0a = Aa0 = −1 and, for a ⁄= b ∈ {1, 2, 3, 4},
Aab =
√
6
18
(
−2 + 5 2 (ta × tb) ) ∈ Q( √ 6)[i, j, k],
where each nonzero component of ta × tb is ±2 (so Aab has exact squared norm 6 324 (22 +
52 + 52) = 6·54 324 = 1; Lean Theorem 7). Direct multiplication in Q( √ 6)[i, j, k] (verified
zero-float in Suite 2) proves A(KH 5 )2 + 2√ 6 A(KH 5 ) = 4I5 with TrR(A) = 0. The roots
of t2 + 2√ 6 t − 4 = 0 are + √ 8/3 and − √ 6 (multiplicities 3 and 2 by zero trace), hence
RH(K5) =
√
8/3.
9

--- PAGE ---

Figure 3: (a) Universal
√
d saturation by real Clifford hypercubes Qπ d alongside the odd-n parity
curve and Platonic landmarks below the planar ceiling
√
6. (b) Exhaustive zero-float Sturm
distribution of R(G, σ) across all 729 signed graphs on n = 4, showing the 24 signed C(1−) 4
extremals at
√
2 and the complex +i-flux jump to
√
3 on KC 4 .
Part (b) (Minor-closed breakdown and planar ceiling). Every K4-minor-free (series-
parallel) graph on n ≥ 2 vertices has e(G) ≤ 2n − 3, so ¯d = 2e/n < 4 and Theorem 1.1(a)–(b)
gives RF(G) <
√
4 = 2. Moreover, every K4-minor-free graph has minimum degree δ(G) ≤ 2;
hence any connected d-regular K4-minor-free graph with d ≥ 2 is a cycle Cn (d = 2). For n = 3
or n ≥ 5, Cn has a pair of vertices with cuv = 1 common neighbor, forbidding A2 = 2In; for n = 4,
the single-negative-edge cycle C(1−) 4 satisfies A(C(1−) 4 )2 = 2I4 with spectrum {+ √ 2 (2) , − √ 2 (2) },
so RR(C(1−) 4 ) = √ 2 > √ 5 − 1 (breaking (2); Lean Theorem 8). Suite 2 exhaustively certifies
that among all 729 signed graphs on n = 4, R ≤
√
2 with equality exclusively on the 24 labeled
odd-signed 4-cycles. Over K2,3-minor-free graphs, K4 gives RR(K4) = 1 <
√
3 = RC(K4)
(Theorem 1.2(b)–(c) and Suite 2). Finally, every planar graph on n ≥ 3 vertices satisfies e(G) ≤
3n − 6, so ¯d < 6 and RF(G) < √ 6, while the +i-flux Icosahedron reaches √ 5 (Figure 3).
5 Formalization in Lean 4.36.0 and Zero-Float Certification
Every core integer algebraic lemma and finite witness is independently audited by two archived
artifacts:
1. Constructive Lean 4.36.0 core (src/lean/MagneticMedianPlatonicCore.lean,
239 lines). Compiled with lean -DwarningAsError=true with zero Mathlib dependen-
cies, all 8 public theorems (thm1_parity_hl_cauchy_schwarz through thm8_minor_closed_
and_quantum_inequalities) pass an exhaustive #print axioms check showing only
[propext, Quot.sound] (zero axioms for thm8), zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool. In accordance with strict scope transparency, the Lean
module formalizes the integer algebraic cores—including the parity reduction given the
Cauchy–Schwarz hypothesis hCS, Euler quantization, the simplicial Platonic degree classi-
fication, the inductive odd-wheel obstruction, universal real integrality c2(r + 1) ⁄= 2, the
Gerzon parity windows, the KH 5 norm and polynomial identities, and the strict separation
inequalities—while spectral diagonalization, continuity, and Fourier/quaternionic matrix
realizations are proved analytically in Sections 2–4 and verified algebraically in Python.
10

--- PAGE ---

2. AST-audited zero-float Python suite (src/python/verify_magnetic_median.py).
Enforcing AST_FLOATS=0 and AST_DIVS=0, Suite 1 constructs and checks entry-by-entry
the +i-flux Z[i] matrices of the Tetrahedron (4 × 4), Octahedron (6 × 6), and Icosahedron
(12 × 12), the real signed Octahedron, and all six Clifford hypercubes Qπ 1 , . . . , Qπ 6 (up to
64×64). Suite 2 verifies A(KH 5 )2 + 2√ 6 A(KH 5 ) = 4I5 and |Aij |2 = 1 exactly in Q( √ 6)[i, j, k],
verifies the quadratic-residue Paley difference sets (F× p )2 mod p for p ∈ {7, 11, 19, 23} (in-
cluding the Fano plane at p = 7), counts the 60 cuv = 1 distance-2 pairs of the Dodeca-
hedron, and executes exact Faddeev–LeVerrier plus rational Sturm isolation over all 729
signed graphs on n = 4 (isolating all 24 signed C(1−) 4 extremals), all 8 switching classes of
K± 4 (max R = 1), and all 64 switching classes of K± 5 (max R = 1). Output is archived in
data/magnetic_median_verification.json (--no-write supported).
6 Discussion, Scope Boundaries, and Open Problems
Our results expose a deep structural contrast between unsigned and frustrated spectral graph
theory. Whereas unsigned graphs of degree d ≥ 2 can never saturate the Cauchy–Schwarz
ceiling
√
d for either median eigenvalues or average energy [1, 6, 8], real Clifford hypercubes
saturate
√
d for every d ≥ 1, complex +i-flux monopoles saturate
√
d across all three simplicial
Platonic solids (resolving an odd-wheel obstruction that blocks R on K4 and the Icosahedron),
and quaternionic geometry saturates the odd-5 parity ceiling
√
8/3 on K5 where the complex
Gerzon bound strictly blocks C.
Open problems.
1. Exact planar and K4-minor-free suprema. For K4-minor-free graphs we proved
√
2 ≤
sup RF(G) ≤ 2 (and for planar graphs
√
5 ≤ sup RC(G) ≤
√
6). Does any connected
K4-minor-free signed or magnetic graph exceed
√
2 (or any planar graph exceed
√
5)?
2. Exact value of RC(K5) and RR(K7). By Theorem 1.3(a), 1 ≤ RC(K5) <
√
8/3 and
RR(K7) < 3/
√
2. What are the exact maxima RC(K5) and RR(K7)?
3. Higher-genus +i-flux monopoles. On a 6-regular triangulation of the torus (F = 2n,
4 | F ⇐⇒ 2 | n), every vertex has even degree 6, so +i-flux exists for all even n; however,
straight length-2 paths give cuv = 1, preventing A2 = 6In. What is the supremum of
RC(G) over toroidal graphs?
Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for algebraic
exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python verifica-
tion. All theorem statements, proofs, Lean kernels, and verification scripts were independently
checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/lean/
MagneticMedianPlatonicCore.lean), zero-float verification script (src/python/verify_
magnetic_median.py), figure generator (src/python/generate_figures.py), and verification
output (data/magnetic_median_verification.json) are archived in the AIRR repository
under CC-BY-4.0 (manuscript), CC0-1.0 (data), and MIT (code).
References
[1] Hricha Acharya, Zilin Jiang, and Shengtong Zhang. Bounds on median eigenvalues of
graphs of bounded degree. arXiv preprint arXiv:2603.27434, 2026.
11

--- PAGE ---

[2] Zhengbo Chen, Yuzhenni Wang, and Xiao-Dong Zhang. The sharp upper bounds for the
median eigenvalues of graphs. arXiv preprint arXiv:2608.09353, 2026.
[3] Boumediene Et-Taoui. Quaternionic equiangular lines. Advances in Geometry, 20(2):273–
284, 2020. doi: 10.1515/advgeom-2019-0021.
[4] Patrick W. Fowler and Tomaž Pisanski. HOMO-LUMO maps for fullerenes. Acta Chimica
Slovenica, 57(3):513–517, 2010.
[5] Bojan Mohar. Median eigenvalues of bipartite planar graphs. MATCH Communications
in Mathematical and in Computer Chemistry, 70:79–84, 2013.
[6] Bojan Mohar. Median eigenvalues and the HOMO-LUMO index of graphs. Journal of
Combinatorial Theory, Series B, 112:78–92, 2015. doi: 10.1016/j.jctb.2014.12.004.
[7] James Singer. A theorem in finite projective geometry and some applications to number
theory. Transactions of the American Mathematical Society, 43(3):377–385, 1938. doi:
10.1090/S0002-9947-1938-1501951-4.
[8] Edwin R. van Dam, Willem H. Haemers, and Jack H. Koolen. Regular graphs with maximal
energy per vertex. Journal of Combinatorial Theory, Series B, 107:123–131, 2014. doi:
10.1016/j.jctb.2014.03.001.
[9] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982. doi:
10.1016/0166-218X(82)90033-6.
[10] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applica-
tions, 251:21–57, 1997. doi: 10.1016/0024-3795(95)00543-9.
12
