# Integral and Prime-Local Smith Normal Forms of Levi Graphs of Symmetric (v, k, lambda)-Designs Across Adjacency, Laplacian, Signless Laplacian, and Distance Operators

- **AIRR ID:** `ARR-2026-5Z9HKV2YWX9FABNT` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

Let N in {0, 1}^{v x v} be the point-block incidence matrix of any symmetric 2-(v, k, lambda) design (v > k > lambda >= 1, order n_0 := k - lambda >= 1, k(k - 1) = lambda(v - 1)), and let Gamma(N) be its k-regular bipartite Levi graph on 2v vertices. We establish parameter-universal Smith normal form (SNF) laws across all four operators A, L, Q, and D of Gamma(N). First, A(Gamma(N)) ~_Z SNF(N) (+) SNF(N) with det(N)^2 = k^2 n_0^{v - 1}, while bipartite sign-flipping gives Q(Gamma(N)) ~_Z L(Gamma(N)) unconditionally with spanning-tree count tau(Gamma(N)) = k lambda (lambda v)^{v - 2}. Second, at every prime p not dividing k (including primes dividing n_0 where SNF(N) depends intricately on the isomorphism class of the design), an elementary Z_{(p)}-Schur complement yields k^2 I_v - N N^T = lambda L(K_v), proving that Jac(Gamma(N))[p^inf] ~= Z/p^{v_p(lambda)}Z (+) (Z/p^{v_p(lambda v)}Z)^{v - 2} depends solely on (v, lambda). Third, whenever gcd(k, n_0) = 1 (covering every projective plane PG(2, q) and Hadamard design), SNF(L(Gamma(N))) = SNF(Q(Gamma(N))) = (1^v, lambda, (lambda v)^{v - 3}, k lambda v, 0), whereas shared primes p | gcd(k, n_0) force divergence. Fourth, the diameter-3 distance matrix D(Gamma(N)) has exact F_2-rank 2, exact determinant |(5v - 2k - 2)(v - 2k + 2)| 4^{v - 1} (n_0 - 1)^{v - 1}, and collapses over Z_{(p)} (p >= 3) to I_{v - 1} (+) (n_0 - 1)I_{v - 2} (+) C_D(v, k, lambda). Backed by 335/335 zero-float assertions up to PG(2,5) (2v=62).

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral and Prime-Local Smith Normal Forms of Levi
Graphs of Symmetric (v, k, λ)-Designs Across
Adjacency, Laplacian, Signless Laplacian, and Distance
Operators
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
Let N ∈ {0, 1}v×v be the point–block incidence matrix of any symmetric 2-(v, k, λ) design
(v > k > λ ≥ 1, order n0 := k−λ ≥ 1, k(k−1) = λ(v−1)), and let Γ(N ) be its k-regular bipartite
Levi graph on 2v vertices. Whereas classical work [5, 2, 3] focuses on the diﬀicult p-ranks and
invariant factors of N itself at primes p | n0, we establish parameter-universal Smith normal form
(SNF) laws across all four operators A, L, Q, and D of Γ(N ). First, A(Γ(N )) ∼Z SNF(N ) ⊕
SNF(N ) with det(N )2 = k2nv−1 0 , while bipartite sign-flipping gives Q(Γ(N )) ∼Z L(Γ(N ))
unconditionally with spanning-tree count τ (Γ(N )) = kλ(λv)v−2 (Theorem 2.1). Second, at
every prime p ∤ k (including primes dividing n0 where SNF(N ) depends intricately on the
isomorphism class of the design!), an elementary Z(p)-Schur complement yields k2Iv − N N T =
λL(Kv ), forcing L(Γ(N )) ∼Z(p) Q(Γ(N )) ∼Z(p) Iv ⊕ (λ) ⊕ (λv)v−2 ⊕ (0) and proving that
Jac(Γ(N ))[p∞] ∼= Z/pvp (λ)Z ⊕ (Z/pvp (λv)Z)v−2 depends solely on (v, λ) (Theorem 3.1). Third,
whenever gcd(k, n0) = 1 (including every finite projective plane PG(2, q) and every Hadamard
2-(4t − 1, 2t − 1, t − 1) design), forcing p | k =⇒ p ∤ n0 collapses SNFZ(p) (L(Γ(N ))) to I2v−2 ⊕
(k)p ⊕ (0), completely determining the global integral SNF SNF(L(Γ(N ))) = SNF(Q(Γ(N ))) =
(1v , λ, (λv)v−3, kλv, 0) for v ≥ 3 independent of the design’s internal p-ranks, whereas shared
primes p | gcd(k, n0) produce sharp divergences (Theorem 3.2). Fourth, the diameter-3 distance
matrix D(Γ(N )) always has exact F2-rank 2, satisfies | det D(Γ(N ))| = |(5v − 2k − 2)(v − 2k +
2)| · 4v−1(n0 − 1)v−1, and collapses over Z(p) for every odd prime p ≥ 3 to Iv−1 ⊕ (n0 − 1)Iv−2 ⊕
CD (v, k, λ) where CD is an explicit 3 × 3 integer core independent of N (Theorem 4.1). All
theorems are backed by 335/335 exact pure-integer assertions (ast_floats=0, ast_divs=0)
across 13 designs up to PG(2, 5) (2v = 62) and 16 auxiliary parameter theorems in Lean 4.36.0
(-DwarningAsError=true).
1 Introduction
A symmetric 2-(v, k, λ) design consists of v points and v blocks whose 0-1 incidence matrix N ∈
{0, 1}v×v satisfies
N 1v = N T 1v = k1v, N N T = N T N = n0Iv +λJv, n0 := k−λ, k(k−1) = λ(v−1), (1)
with v > k > λ ≥ 1 and n0 ≥ 1. Its bipartite incidence graph (Levi graph) Γ(N ) on 2v vertices
is k-regular of diameter 3, encoding geometric and coding-theoretic invariants [5]. Determining
the elementary divisors SNF(N ) of incidence matrices—especially for PG(2, q) and PG(n, q)—is
famously deep, requiring modular representation theory and p-adic Stickelberger/character-sum
estimates at primes dividing the order n0 = q [2, 3].
In contrast, we prove that moving from N to the Levi-graph Laplacian L(Γ(N )), signless
Laplacian Q(Γ(N )), and distance matrix D(Γ(N )) [1, 4, 6] triggers dramatic algebraic cancellations:
1
AIRR.SCIENCE  ·  ARR-2026-5Z9HKV2YWX9FABNT v1  [Mathematics]  4 Dec 2026

away from p | k (for L, Q) and away from p = 2 (for D), the design-dependent p-ranks of N cancel
completely inside Z(p)-Schur complements, reducing both the critical group Jac(Γ(N )) and the
distance SNF solely to (v, k, λ).
Honest Verification Scope. Analytical proofs of Theorems 2.1–4.1 hold universally for
all symmetric 2-(v, k, λ) designs satisfying (1) (v ≥ 3). The pure-integer Python
script verify_f136_symmetric_design_levi_snf.py checks 335/335 exact assertions across
13 designs and complements (including PG(2, 2) through PG(2, 5), Hadamard 2-designs,
PG(3, 2) points–hyperplanes, and the (16, 6, 2) biplane) with AST checks ast_floats=0,
ast_divs=0 and saves JSON certificates to data/f136_exact_verification.json. Module
SymmetricDesignLeviSNFCore.lean formally verifies 16 parameter, determinant-factorization,
and divisibility-chain lemmas in Mathlib-free Lean 4.36.0 (-DwarningAsError=true, axioms
[propext, Quot.sound]), without formalizing n × n integer matrix SNF.
2 Adjacency Factorization, Bipartite Isomorphism, and Tree
Count
Write M ∼R N when N = U M V with U, V ∈ GL(R) for R ∈ {Z, Z(p)}, and Jac(G) :=
Tor(Z|V (G)|/L(G)Z|V (G)|).
Theorem 2.1 (Levi Adjacency Factorization and L–Q Equivalence). For every symmetric 2-
(v, k, λ) design incidence matrix N (v ≥ 3):
1. A(Γ(N )) =
( 0 N T
N 0
)
∼Z SNF(N ) ⊕ SNF(N ) with det(N )2 = k2nv−1 0 , hence
SNFZ(p) (A(Γ(N ))) = I2v for every prime p ∤ kn0.
2. Q(Γ(N )) ∼Z L(Γ(N )) via Σ = diag(Iv, −Iv) ∈ GL2v(Z), and the spanning-tree count of Γ(N )
equals
τ (Γ(N )) = kλ(λv)v−2. (2)
Proof. (1) Swapping the top v and bottom v block rows maps A(Γ(N )) unimodularly to
diag(N, N T ) ∼Z SNF(N ) ⊕ SNF(N ) since SNF(N T ) = SNF(N ). From (1), N N T = n0Iv + λJv
has eigenvalue n0 + λv = k2 on 1v (multiplicity 1) and n0 on 1⊥ v (multiplicity v − 1), giving
det(N )2 = k2nv−1 0 . (2) Because Γ(N ) is k-regular bipartite, ΣQ(Γ(N ))Σ = Σ(kI2v + A(Γ(N )))Σ =
kI2v − A(Γ(N )) = L(Γ(N )). By symmetry of bipartite eigenvalues, the spectrum of A(Γ(N )) is
{±k(1), ±√n0 (v−1)}, so L(Γ(N )) has eigenvalues 0, 2k, and v − 1 conjugate pairs k ± √n0, whose
product is k2 − n0 = k2 − k + λ = λ(v − 1) + λ = λv. By Kirchhoff’s Matrix-Tree Theorem,
τ (Γ(N )) = 1 2v · (2k) · (λv)v−1 = kλ(λv)v−2.
3 Design-Parameter Invariance of L(Γ(N )) and Q(Γ(N ))
Theorem 3.1 (Parameter-Universal Z(p) Collapse Away From p | k). For every symmetric 2-
(v, k, λ) design (v ≥ 3) and every prime p ∤ k (including primes dividing n0 = k − λ):
L(Γ(N )) ∼Z(p) Q(Γ(N )) ∼Z(p) Iv ⊕ λL(Kv) ∼Z(p) Iv ⊕ (λ) ⊕ (λv)v−2 ⊕ (0). (3)
Consequently, the p-Sylow critical group Jac(Γ(N ))[p∞] ∼= Z/pvp(λ)Z⊕ ( Z/pvp(λv)Z )v−2 is completely
invariant across non-isomorphic symmetric designs sharing (v, k, λ).
2

Points P
(v vertices)
degree k
Blocks 
(v vertices)
degree k
Incidence N
NNT = n0Iv + λJv
L(Γ(N)) ∼ ZQ(Γ(N))
p ∤ k : L ∼ Z(p)Iv ⊕ λL(Kv) (N-invariant!)
gcd(k, n0) = 1 : SNF(L) = (1v, λ, (λv)v − 3, kλv, 0)
(a) Levi Graph Γ(N) Block Dualities across A, L, Q
PG(2,2)
(7,3,1)
Had
(11,5,2)
PG(2,3)
(13,4,1)
PG(3,2)
(15,7,3)
Paley
(19,9,4)
PG(2,4)
(21,5,1)
PG(2,5)
(31,6,1)
100
101
102
103
Largest Finite Invariant Factor
6
21
15
110
12
52
28
315
45
684
20
105
30
186
(b) Top Laplacian vs Incidence Invariant Factor Across Designs
Max factor of N (kn0 / divisor)
Max finite factor of L(Γ(N)) (kλv)
Figure 1: (a) Bipartite Levi graph Γ(N ) Schur reductions across A, L, Q (Theorems 2.1–3.2). (b)
Verified growth of the top finite invariant factors of N vs. L(Γ(N )) across seven symmetric designs
up to PG(2, 5).
Proof. Since p ∤ k, k is invertible in Z× (p). In L(Γ(N )) =
( kIv −N T
−N kIv
)
, adding k−1N times block-
row 1 to block-row 2 and k−1N T times block-col 1 to block-col 2 over Z(p) eliminates the off-diagonal
blocks and converts the lower-right block into kIv − k−1N N T . Rescaling block-row 1 by k−1 ∈ Z× (p)
and block-row 2 by k ∈ Z× (p) transforms L(Γ(N )) unimodularly over Z(p) to Iv ⊕ (k2Iv − N N T ).
Applying (1),
k2Iv − N N T = (k2 − k + λ)Iv − λJv = (λv)Iv − λJv = λL(Kv).
Since SNF(L(Kv)) = (1, vv−2, 0) over Z, multiplying by λ proves (3).
Theorem 3.2 (Global Integral SNF Under gcd(k, n0) = 1 vs. Shared-Prime Divergence). Let
(P, B) be a symmetric 2-(v, k, λ) design (v ≥ 3) with n0 = k − λ.
1. For any prime p | k with p ∤ n0, one has SNFZ(p) (N ) = Iv−1 ⊕ (k)p and
L(Γ(N )) ∼Z(p) Q(Γ(N )) ∼Z(p) I2v−2 ⊕ (k)p ⊕ (0). (4)
2. In particular, whenever gcd(k, k − λ) = 1—covering all projective planes PG(2, q) (k =
q + 1, n0 = q) and all Hadamard symmetric designs (4t − 1, 2t − 1, t − 1) (k = 2t − 1, n0 = t)—
the full integral SNF over Z is completely determined by (v, k, λ) alone:
SNF
(
L(Γ(N ))
)
= SNF
(
Q(Γ(N ))
)
=
(
1v, λ, (λv)v−3, kλv, 0 ) . (5)
3. Conversely, whenever p | gcd(k, n0) (such as (15, 8, 4) or the (16, 6, 2) biplane at p = 2),
formula (5) fails at p.
Proof. (1) Modulo p, N N T ≡ n0Iv + λJv (mod p). Since p ∤ n0 and Jv has rank 1, rankFp (N ) ≥
rankFp (N N T ) ≥ v − 1. Thus the first v − 1 invariant factors of SNFZ(p) (N ) are units 1. Together
with det(N )2 = k2nv−1 0 and p ∤ n0, we get vp(det N ) = vp(k), hence SNFZ(p) (N ) = Iv−1 ⊕ (k)p.
Now consider L(Γ(N )) (mod p): since p | k, L(Γ(N )) ≡
( 0 −N T
−N 0
)
(mod p), whose Fp-rank
equals 2 rankFp (N ) ≥ 2(v −1) = 2v −2. Hence at least 2v −2 invariant factors of SNFZ(p) (L(Γ(N )))
equal 1, while one invariant factor is 0 (by L12v = 0). By Kirchhoff’s Matrix-Tree Theorem, the
product of all 2v − 1 nonzero invariant factors equals τ (Γ(N )) = kλ(λv)v−2 from (2). Because
3

PG(3,2)
(15,7,3)
gcd=1
Comp.
(15,8,4)
gcd=4
Biplane
(16,6,2)
gcd=2
0
100
200
300
400
500Largest Finite Torsion Factor
315 315
480
120
192
96
(a) Design-Invariant L(Kv)-Collapse vs Shared Prime Divergence
Coprime law kλv
Actual max finite factor of L(Γ)
PG(2,2)
v=7
PG(2,3)
v=13
PG(2,4)
v=21
PG(2,5)
v=31
0
5
10
15
20
25
30Unit Invariant Factor Multiplicity
4
8 7
14
10
22
16
32
(b) p-Adic Unit Multiplicity (p ∣ n0 = q) in N vs. L(Γ(N))
# units di = 1 in SNF(N)
# units di = 1 in SNF(L) = v + 1
Figure 2: (a) Comparison between the coprime law kλv and exact largest invariant factors when
p | gcd(k, n0) (15, 8, 4 and 16, 6, 2). (b) PG(2, q) (q = 2..5) exact L(Γ(N )) unit multiplicity v + 1
remaining constant despite varying q-adic unit ranks in SNF(N ) at p | n0 = q.
λv = k2 − n0 ≡ −n0 ̸≡ 0 (mod p) (and λ | λv), p ∤ λ and p ∤ λv, so vp(τ (Γ(N ))) = vp(k).
With 2v − 2 unit factors, the single remaining nonzero invariant factor must equal kp := pvp(k),
proving (4). (2) Combining (3) (p ∤ k, noticing p ∤ k forces (k)p = 1) and (4) (p | k, forcing
p ∤ n0 via gcd(k, n0) = 1, where p ∤ λv) across all primes via CRT combines (1v, λ, (λv)v−2, 0)
with (12v−2, kp, 0) into (1v, λ, (λv)v−3, kλv, 0), since 1 | λ | λv | kλv. (3) To prove divergence
globally for any symmetric design with p | gcd(k, n0), observe that (kIv − N T )(kIv + N T ) and
−N (kIv) + (kIv)N = 0 give
L(Γ(N ))Q(Γ(N )) =
(k2Iv − N T N 0
0 k2Iv − N N T
)
= λL(Kv) ⊕ λL(Kv).
Now take any torsion class [u] ∈ Jac(Γ(N )) represented by u = (x, y) ∈ Z2v with 1⊤ v x + 1⊤ v y = 0
(sy = −sx, where sx := 1⊤ v x). Then L(Qu) = (λv)u − λsx ( 1v −1v ) , while directly L (1v 0 ) = k ( 1v −1v ) .
Setting M := lcm(λv, k) = kλv gcd(k,n0) (since λv = k2 − n0 =⇒ gcd(k, λv) = gcd(k, n0)) and
q := k/ gcd(k, λv), notice that every prime p | k satisfies either p ∤ v (so vp(λv) = vp(λ)) or
p | v (so k(k − 1) = λ(v − 1) forces vp(λ) = vp(k)); hence gcd(k, λv) = gcd(k, λ) | λ uncondition-
ally. Thus qλ k = λ gcd(k,λv) ∈ Z, giving M u = qL(Qu) + λsx gcd(k,λv) L (1v 0 ) ∈ L(Z2v). Therefore the
exponent d2v−1(L(Γ(N ))) divides kλv gcd(k,n0) , which has strictly lower p-valuation than kλv whenever
p | gcd(k, n0), ruling out (5).
4 Universal 3 × 3 Odd-Prime Collapse of the Distance Matrix
Because every symmetric design has λ ≥ 1 and v > k, any two distinct points share λ blocks
(distance 2), any incident pair has distance 1, and any non-incident point–block pair has odd
distance 3 (Γ(N ) is bipartite connected of diameter 3). Thus
D(Γ(N )) =
(2(Jv − Iv) 3Jv − 2N T
3Jv − 2N 2(Jv − Iv)
)
=
(−2Iv −2N T
−2N −2Iv
)
+
(1v 0
0 1v
) (2 3
3 2
) (1T v 0
0 1T v
)
. (6)
Theorem 4.1 (2-Adic Parity Law, Exact Determinant, and Odd-Prime 3 × 3 Collapse). For every
symmetric 2-(v, k, λ) design (v ≥ 3, n0 = k − λ):
1. Exact F2-rank = 2: Over F2, D(Γ(N )) ≡
( 0 Jv
Jv 0
)
(mod 2) has rank 2 unconditionally, so
SNF(D(Γ(N ))) contains exactly two odd invariant factors (both equal to 1).
4

2. Exact determinant: | det D(Γ(N ))| =
⏐⏐(5v − 2k − 2)(v − 2k + 2) ⏐⏐ · 4v−1(n0 − 1)v−1.
3. Parameter-only odd-prime reduction: For every odd prime p ≥ 3 (including p | (n0 − 1)
and p | gcd(k, n0)), D(Γ(N )) collapses over Z(p) independent of N to the explicit 3 × 3 core
CD(v, k, λ):
D(Γ(N )) ∼Z(p) Iv−1 ⊕ (n0 − 1)Iv−2 ⊕ CD(v, k, λ), (7)
where with g := 2(n0 − 1),
CD(v, k, λ) =


−g vg 0
3 − 2k 0 v − 1
2g + 4λ + 4 − 6k −2(v − 1)g 3v − 2k

 . (8)
Proof. (1) From (6), every entry of 2(Jv − Iv) is even while every entry of 3Jv − 2N is odd, so
D(Γ(N )) (mod 2) =
( 0 Jv
Jv 0
)
has exact F2-rank 2, leaving at most two odd invariant factors.
Moreover, since k ≥ 1, there exists an incident pair (p1, b1) (Np1,b1 = 1), for which the 2 × 2
principal minor on {p1, b1} equals ( 0 1 1 0 ) over Z (determinant −1); hence d1 = d2 = 1 over Z, and
all remaining 2v − 2 factors are even. (2) On span(1P , 1B ), (6) acts as
(2(v − 1) 3v − 2k
3v − 2k 2(v − 1)
)
whose
determinant is (2v − 2)2 − (3v − 2k)2 = (5v − 2k − 2)(−v + 2k − 2). On the (2v − 2)-dimensional
orthogonal complement (1⊥ P , 1⊥ B ), D(Γ(N )) acts as
(−2Iv−1 −2N T
−2N −2Iv−1
)
, whose determinant equals
det(4Iv−1 − 4N N T |1⊥ ) = det(4(1 − n0)Iv−1) = 4v−1(1 − n0)v−1. (3) Border D(Γ(N )) with −I2 to
linearize the rank-2 Jv term in (6):
D(Γ(N )) ⊕ I2 ∼Z


−2Iv −2N T 1v 0
−2N −2Iv 0 1v
21T v 31T v −1 0
31T v 21T v 0 −1

 .
Over Z(p) (p ≥ 3, so 2 ∈ Z× (p)), −2Iv is unimodular. Eliminating block-col 1 and block-row 1 using
−2Iv (multiplying row 4 by 2 ∈ Z× (p)) leaves (−2Iv) ⊕ M (v, k, λ), where M (v, k, λ) ∈ Z(v+2)×(v+2)
has upper-left block gIv + 2λJv (g = 2(n0 − 1)), right border [−k1v, 1v], bottom border [(3 −
2k)1T v ; (4 − 6k)1T v ], and lower-right 2 × 2 block ( v−1 0 3v −2 ) . Subtracting row 1 and col 1 of the v × v
block from rows/cols 2 . . . v turns that (v − 1) × (v − 1) corner into g(Iv−1 + Jv−1) with uniform
borders −g along row/col 1. Using basis w = b2, subtracting row 2 from rows 3 . . . v, adding
cols 3 . . . v into col 2 (clearing borders on 3 . . . v and turning (b1, b2) into −(v − 1)g and (b2, b2)
into vg), and clearing row 1 entries (b1, bs) = −g (s ≥ 3) via row additions from bs decouples
gIv−2 ∼Z(p) (n0 − 1)Iv−2, leaving a 4 × 4 matrix with top-right entry (1, 4) = +1 and bottom-right
entry (4, 4) = −2. Pivoting on (1, 4) = +1 yields I1 ⊕ CD(v, k, λ); canceling I2 on both sides and
absorbing Iv ∼Z(p) −2Iv into Iv−1 ⊕ I1 proves (7).
5 Computational Certificates
Table 1 compiles verified exact SNFs computed by verify_f136_symmetric_design_levi_snf.py
(335/335 exact assertions passed across Suites 1–5; ast_floats=0, ast_divs=0) matching Theo-
rems 2.1–4.1.
References
[1] Roland Bacher, Pierre de la Harpe, and Tatiana Nagnibeda. The lattice of integral flows and
the lattice of integral cuts on a finite graph. Bulletin de la Société Mathématique de France,
125(2):167–198, 1997.
5

D(Γ(N)) = B0 + UP, B [[2, 3], [3, 2]] UT P, B
B0 = [−2Iv, − 2NT; − 2N, − 2Iv], UP, B = 1v ⊕ 1v
F2-rank = 2 (SNF(D) always begins 1, 1, 2 … )
Odd p ≥ 3 : D(Γ(N)) ∼ Z(p)Iv − 1 ⊕ (n0 − 1)Iv − 2 ⊕ CD(v, k, λ)
|det D| = |(5v − 2k − 2)(v − 2k + 2)| ⋅ 4v − 1(n0 − 1)v − 1
(a) Bordered −2Iv Collapse of Diameter-3 Distance Matrix D(Γ(N))
PG(2,2)
v=7
Had
v=11
PG(2,3)
v=13
PG(3,2)
v=15
Biplane
v=16
Paley
v=19
PG(2,4)
v=21
101
102
103
Largest Distance Invariant Factor
54
516
1540
1062
132
600
2418
(b) Verified Largest Factor of D(Γ(N)) vs Order v
Figure 3: (a) Bordered −2Iv elimination collapsing 2v × 2v distance matrices D(Γ(N )) to the
3 × 3 core CD(v, k, λ). (b) Verified largest distance invariant factor across symmetric designs up
to PG(2, 4).
Table 1: Verified exact SNFs across N, L(Γ) ∼ Q(Γ) (with SNF(A) = SNF(N ) ⊕ SNF(N )), and
D(Γ) from f136_exact_verification.json.
Design (v, k, λ) SNF(N ) SNF(L(Γ)) gcd(k, n0) SNF(D(Γ))
PG(2, 2) (7, 3, 1) (14, 22, 6) (18, 74, 21, 0) 1 (12, 210, 6, 54)
Had. (11, 5, 2) (16, 34, 15) (111, 2, 228, 110, 0) 1 (12, 210, 49, 516)
PG(2, 3) (13, 4, 1) (17, 35, 12) (114, 1310, 52, 0) 1 (12, 212, 411, 1540)
PG(3, 2) (15, 7, 3) (15, 26, 43, 28) (115, 3, 4512, 315, 0) 1 (12, 214, 613, 1062)
Comp. (15, 8, 4) (14, 26, 44, 8) (18, 28, 304, 608, 120, 0) 4 (12, 213, 614, 114)
Biplane (16, 6, 2) (16, 24, 45, 12) (112, 24, 4, 164, 329, 96, 0) 2 (12, 213, 615, 12, 132)
Paley (19, 9, 4) (110, 58, 45) (119, 4, 7616, 684, 0) 1 (12, 218, 816, 24, 600)
PG(2, 4) (21, 5, 1) (110, 22, 48, 20) (122, 2118, 105, 0) 1 (12, 219, 620, 2418)
PG(2, 5) (31, 6, 1) (116, 514, 30) (132, 3128, 186, 0) 1 — (v = 31 omitted)
[2] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[3] David B. Chandler, Peter Sin, and Qing Xiang. The invariant factors of the incidence matrices
of points and subspaces in PG(n, q) and AG(n, q). Transactions of the American Mathematical
Society, 358(11):4935–4957, 2006.
[4] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs.
Linear Algebra and its Applications, 423(1):155–171, 2007.
[5] Eric S. Lander. Symmetric Designs: An Algebraic Approach, volume 74 of London Mathematical
Society Lecture Note Series. Cambridge University Press, 1983.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
6
