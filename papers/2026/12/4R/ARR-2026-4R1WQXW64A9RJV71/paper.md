# Quantum Spectral Spread Phase Transition ((2/sqrt(3))n -> sqrt(2)n), Bipartite Persistence, and Quaternionic Exactness on Turan Blowups Across R, C, H

- **AIRR ID:** `ARR-2026-4R1WQXW64A9RJV71` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

Breen, Riasanovsky, Tait, and Urschel (Comm. AMS 2 (2022), 417-480) proved that the maximum adjacency spectral spread lambda_1 - lambda_n of an n-vertex unsigned graph is (2/sqrt(3))n + O(1), while for bipartite graphs the maximum is 2*sqrt(floor(n/2)*ceil(n/2)) <= n. We determine the exact fate of both extremal spread theorems across unit-modulus Hermitian connections over R, C, and H. First, bipartite maximum spread persists universally over R, C, H with zero gain, whereas general-graph maximum spread jumps linearly to sqrt(2)n already over R = {+-1}, pinned inside [sqrt(2n^2 - 4n + 3), sqrt(2n^2 - 2n)] for all n >= 2 via balanced signed complete graphs M_{a,b}. Second, on balanced Turan blowups T(ka, k) = K_k[a] (a >= 1), we prove via non-commutative right-factorization and Minkowski light-cone geometry in R^{1,d} that the Turan-Frobenius ceiling sqrt(2(k-1)/k) n is attained over F iff k <= dim_R(F) + 1 (T(2a,2)/R, T(3a,3)/C, T(4a,4) and T(5a,5)/H via Kronecker blowups of regular simplices), producing infinite families where H strictly beats C. Third, we certify complete four-tier maximum-spread separations across all 64 4-vertex graphs (sqrt(17) < 2*sqrt(5) < 2 + 2*sqrt(2) < 2*sqrt(6), proving s^C(K_4) = 2 + 2*sqrt(2) without calculus via c_0 + c_1^2/16 >= 1) and all 1024 5-vertex graphs (2*sqrt(7) < sqrt(33) < 2*sqrt(5+2*sqrt(5)) <= s_max^C(5) < 2*sqrt(10)), backed by constructive Lean 4.36.0 and zero-float Python verification.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Quantum Spectral Spread Phase Transition
( 2√ 3 n → √ 2 n), Bipartite Persistence, and Quaternionic
Exactness on Turán Blowups Across R, C, H
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-4R1WQXW64A9RJV71 (v1)
MSC 2020: 05C50, 05C22, 05C35, 15A42, 15B33
Abstract
Breen, Riasanovsky, Tait, and Urschel (Comm. Amer. Math. Soc. 2 (2022), 417–480)
resolved the Gregory–Hershkowitz–Kirkland spread conjecture by proving that the max-
imum adjacency spectral spread λ1 − λn of an n-vertex unsigned graph is 2√ 3 n + O(1)
(attained by split graphs K⌊n/3⌋ ∨ K⌈2n/3⌉), while for bipartite graphs the maximum is
2
√
⌊n/2⌋⌈n/2⌉ ≤ n. Motivated also by recent Hermitian spread estimates of Kumar and
Shekhawat (arXiv:2610.02923, October 2026), we determine the exact fate of both ex-
tremal spread theorems across unit-modulus Hermitian connections A(G, ω) over the normed
division algebras F ∈ {R, C, H}. First, we establish a sharp dichotomy: bipartite maximum
spread 2
√
⌊n/2⌋⌈n/2⌉ persists universally over R, C, H with zero gain, whereas general-graph
maximum spread undergoes a massive +
(√
2 − 2√ 3 ) n ≈ +0.2595n linear phase transition
already over R = {±1}. Specifically, balanced signed complete graphs M⌊n/2⌋,⌈n/2⌉ pin
sF max(n) inside the bounded-width interval [ √ 2n2 − 4n + 3, √ 2n2 − 2n] for every n ≥ 2
and every F ∈ {R, C, H} (within [0, 1√ 2 ) of the Frobenius ceiling). Second, for k-colorable
graphs, Turán’s theorem gives s(H) ≤
√
2(k − 1)/k n; on every balanced Turán blowup
T (ka, k) = Kk[a] (a ≥ 1), we prove via non-commutative right-factorization and Minkowski
light-cone geometry in R1,d that this Turán–Frobenius ceiling is attained over F if and only
if k ≤ dimR(F) + 1 (T (2a, 2)/R, T (3a, 3)/C, and T (4a, 4), T (5a, 5)/H via Kronecker blowups
of regular simplices), establishing infinite families with strict separation sC(T (4a, 4)) <
sH(T (4a, 4)) = √ 3 2 n and sC(T (5a, 5)) < sH(T (5a, 5)) = √ 8 5 n. Third, we certify com-
plete four-tier maximum-spread separations across all 64 labeled 4-vertex graphs (su max(4) =√
17 < 2
√
5 < 2 + 2
√
2 < 2
√
6, proving sC(K4) = 2 + 2 √ 2 without calculus via c0 + c2 1 16 ≥ 1)
and all 1024 labeled 5-vertex graphs (2
√
7 <
√
33 < 2(5 + 2
√
5)1/2 ≤ sC max(5) < 2 √ 10).
Core algebraic identities and finite quaternion/µ4/Gram certificates are formalized in stan-
dalone constructive Lean 4.36.0 (7 theorems, zero Classical.choice, zero sorry) and an
AST-audited zero-float Python suite.
1 Introduction and Main Results
The spectral spread of a Hermitian matrix H with real right-eigenvalues λ1(H) ≥ · · · ≥ λn(H)
is s(H) := λ1(H) − λn(H). Gregory, Hershkowitz, and Kirkland [2] initiated the extremal study
of s(A(G)) over n-vertex simple graphs G, and Breen, Riasanovsky, Tait, and Urschel [1] proved
that for suﬀiciently large n, the maximum unsigned spread is su max(n) = 2√ 3 n + O(1) (attained
uniquely by the split graph K⌊n/3⌋ ∨K⌈2n/3⌉), while over n-vertex bipartite graphs the maximum
1
AIRR.SCIENCE  ·  ARR-2026-4R1WQXW64A9RJV71 v1  [math.CO]  1 Dec 2026

--- PAGE ---

is su,bip max (n) = 2 √ ⌊n/2⌋⌈n/2⌉. Local and global spread bounds for Hermitian Aα-matrices of
mixed graphs were also recently investigated by Kumar and Shekhawat [4].
For a real associative normed division algebra F ∈ {R, C, H} of real dimension d = dimR(F) ∈
{1, 2, 4}, a unit-modulus connection [3, 6] is a map ω : ⃗E(G) → S(F) := {z ∈ F : |z| = 1}
satisfying ω(v, u) = ω(u, v), with Hermitian adjacency matrix A(G, ω) ∈ Fn×n whose real right-
eigenvalues [7, Corollary 6.2] satisfy ∑n i=1 λi = 0 and ∑n i=1 λ2 i = 2m (m = |E(G)|). Define
sF(G) := sup
ω: ⃗E(G)→S(F)
s
(
A(G, ω)
)
, sF max(n) := max |V (G)|=n sF(G),
with su(G) and su max(n) denoting the unsigned (ω ≡ +1) quantities. By Cauchy–Schwarz and
Frobenius conservation, every unit-modulus quaternionic connection H = A(G, ω) ∈ Hn×n
satisfies the universal Frobenius spread ceiling
s(H) = λ1(H) − λn(H) ≤
√
2
(
λ1(H)2 + λn(H)2) ≤ 2√m, (1)
with equality if and only if λ1(H) = −λn(H) = √m and λ2(H) = · · · = λn−1(H) = 0.
Our first theorem establishes a stark dichotomy between bipartite graphs (universal per-
sistence with zero gain) and general graphs (a +
(√
2 − 2√ 3 ) n linear phase transition pinning
sF max(n) within 1√ 2 of the Frobenius ceiling for every n ≥ 2).
Theorem 1.1 (Bipartite Spread Persistence and the 2√ 3 n → √ 2 n Phase Transition). (a)
(Universal bipartite persistence across R, C, H.) For every bipartite graph G on n ≥ 2
vertices and every unit-modulus quaternionic connection H = A(G, ω) ∈ Hn×n,
s(H) ≤ 2
√
m(G) ≤ 2
√
⌊n/2⌋⌈n/2⌉ ≤ n,
with equality attained already unsigned on the balanced complete bipartite graph K⌊n/2⌋,⌈n/2⌉.
Hence su,bip max (n) = sR,bip max (n) = sC,bip max (n) = sH,bip max (n) = 2 √ ⌊n/2⌋⌈n/2⌉ for all n ≥ 2.
(b) (General-graph phase transition and bounded-width pinning.) For every n ≥ 2, let
a := ⌊n/2⌋, b := ⌈n/2⌉, and define the balanced real signed complete graph Ma,b :=( Ja−Ia Ja×b
Jb×a −(Jb−Ib)
)
∈ {0, ±1}n×n. Its exact spectral spread is √ 2n2 − 4n + 4 for even n and
√
2n2 − 4n + 3 for odd n. Consequently, for every n ≥ 2 and every F ∈ {R, C, H},
√
2 n −
√
2 <
√
2n2 − 4n + 3 ≤ sR max(n) ≤ sC max(n) ≤ sH max(n) ≤ √ 2n2 − 2n < √ 2 n − 1√ 2 .
(2)
In particular, limn→∞ sF max(n)/n = √ 2 universally across R, C, H (strictly exceeding 2√ 3 n
for every n ≥ 6, Lean Theorem 1), with the additive gap
√
2n2 − 2n − sF max(n) pinned
inside [0, 1√ 2 ) for all n ≥ 2 (vanishing for 2 ≤ n ≤ dimR(F) + 1 and strictly positive inside
(0, 1√ 2 ) for all n ≥ dimR(F) + 2).
Our second theorem resolves the extremal spread problem for k-colorable graphs and bal-
anced Turán blowups T (ka, k) := Kk[a] (k independent parts of equal size a ≥ 1), uncovering
a sharp division-algebra exactness threshold k ≤ dimR(F) + 1 that produces infinite families of
graphs on which H strictly beats C.
Theorem 1.2 (Turán–Frobenius Quantum Spread Hierarchy and Quaternionic Exactness on
T (ka, k)). Let k ≥ 2 and F ∈ {R, C, H} with d = dimR(F) ∈ {1, 2, 4}.
(a) (Universal Turán–Frobenius ceiling.) Every k-colorable graph G on n vertices and every
unit-modulus quaternionic connection H = A(G, ω) ∈ Hn×n satisfy
s(H) ≤ 2
√
m(G) ≤ 2
√
t(n, k) ≤
√
2(k − 1)
k n,
where t(n, k) is the Turán edge number [5].
2

--- PAGE ---

(b) (Exact division-algebra dichotomy on balanced Turán blowups T (ka, k).) For every a ≥ 1
(n = ka),
sF( T (ka, k) ) =
√
2(k − 1)
k n = 2a
√(k
2
)
⇐⇒ k ≤ dimR(F) + 1. (3)
Specifically, for every a ≥ 1, the exact Turán–Frobenius ceiling is attained via Kronecker
blowups Hk ⊗ Ja of regular (k − 1)-simplices in S(F):
• over R on T (2a, 2) = Ka,a (sR = n);
• over C on T (3a, 3) via A(K3, i) ⊗ Ja (sR(T (3a, 3)) < sC(T (3a, 3)) = 2√ 3 n);
• over H on T (4a, 4) via 1√ 6 Q4 ⊗ Ja (sC(T (4a, 4)) < sH(T (4a, 4)) = √ 3 2 n) and on
T (5a, 5) via H5 ⊗ Ja (sC(T (5a, 5)) < sH(T (5a, 5)) =
√
8
5 n);
• while for k ≥ 6, sH(T (ka, k)) <
√
2(k−1)
k n strictly even over H.
Our third theorem certifies exact four-tier maximum-spread separations across ALL labeled
graphs of orders n = 4 and n = 5, proving the exact complex maximum sC max(4) = 2 + 2 √ 2
without calculus via a quadratic trace–determinant inequality c0 + c2 1 16 ≥ 1.
Theorem 1.3 (Exact Four-Tier Maximum Spectral Spread at Orders n = 4 and n = 5). (a)
(Complete closed-form four-tier separation across all 64 labeled 4-vertex graphs.)
su max(4) = √ 17 < sR max(4) = 2 √ 5 < sC max(4) = 2 + 2 √ 2 < sH max(4) = 2 √ 6. (4)
Here su max(4) = √ 17 is attained by unsigned K4 − e; sR max(4) = 2 √ 5 by M2,2 on K4;
sC max(4) = 2 + 2 √ 2 by the µ4 tournament Atour,4 on K4 (proved sharp over the entire
unit torus (S1)6 via c0 + c2 1 16 ≥ 1 and asymmetric δ2-negativity, Lean Theorems 2–3); and
sH max(4) = 2 √ 6 by the regular-tetrahedron matrix 1√ 6 Q4 on K4.
(b) (Strict four-tier separation across all 1024 labeled 5-vertex graphs.)
su max(5) = 2 √ 7 < sR max(5) = √ 33 < 2(5 + 2 √ 5)1/2 ≤ sC max(5) < sH max(5) = 2 √ 10. (5)
Here su max(5) = 2 √ 7 is attained by unsigned K5 − e; sR max(5) = √ 33 by M2,3 on K5
(certified exhaustively over all 32 real classes of K5 − e, all 64 real classes of K5, and
Frobenius ceiling 2
√
8 <
√
33 for m ≤ 8); 2(5 + 2
√
5)1/2 > 2 √ 9 = 6 by the circulant µ4
tournament Atour,5 on K5 ((Atour,5)ab = +i for (b − a) mod 5 ∈ {1, 2} and −i for {3, 4});
sC max(5) < 2 √ 10 by Theorem 1.2(b) and compactness of (S1)10; and sH max(5) = 2 √ 10 by
the regular 4-simplex H5 on K5.
Theorem 1.4 (Constructive Lean 4.36.0 Core and Zero-Float Certification). The bipartite,
phase-transition, and additive-pinning inequalities (Theorem 1), the homogeneous K4 ring in-
equality S4(p2 + q2 + r2) ≤ 2S6 + p2q2r2 and asymmetric δ2-negativity bound (Theorems 2–3),
Turán scaling constants (Theorem 4), explicit rfl matrix certificates for A(K3, i) and Q4 =√
6H4 (Theorem 5), Minkowski Gram negative-eigenspace certificates for Jk − Ik at k ∈ {3, 4, 6}
(Theorem 6), and the exact four-tier chains (4)–(5) (Theorem 7) are formalized in the stan-
dalone Mathlib-free Lean 4.36.0 module src/lean/QuantumSpreadPhaseTransitionCore.lean
(-DwarningAsError=true, zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool).
Independently, the AST-audited zero-float Python suite src/python/verify_quantum_spread_
phase_transition.py (AST_FLOATS=0, AST_DIVS=0, --no-write supported) executes exhaus-
tive Faddeev–LeVerrier and rational Sturm audits across all 64 4-vertex graphs, all 1024 5-vertex
graphs, all 32 real K5 − e classes, all 64 real K5 classes, Ma,b for n = 3, . . . , 9, and explicit
Kronecker blowups T (6, 3) and T (8, 4).
3

--- PAGE ---

Table 1: Summary of quantum spectral spread across unsigned, real (R), complex (C), and
quaternionic (H) unit-modulus connections.
Graph Class / Order Unsigned su Real Signed sR Complex sC Quaternionic sH Structural Phenomenon
Bipartite (n ≥ 2) 2
√
⌊n/2⌋⌈n/2⌉ Same Same Same Universal persistence (zero gain)
General (n ≥ 2) 2√ 3 n + O(1) [1] ∈ [ √ 2n2 − 4n + 3, √ 2n2 − 2n] Same interval Same interval + (√ 2 − 2√ 3 ) n phase transition
T (3a, 3) (a ≥ 1) 3a = n < 2√ 3 n 2√ 3 n (A(K3, i) ⊗ Ja) 2√ 3 n Complex exactness; R obstructed
T (4a, 4) (a ≥ 1) 4a = n <
√
3
2 n <
√
3
2 n
√
3
2 n (H4 ⊗ Ja) Infinite H > C separation
T (5a, 5) (a ≥ 1) 5a = n <
√
8
5 n <
√
8
5 n
√
8
5 n (H5 ⊗ Ja) Infinite H > C separation
Order n = 4 (all 64)
√
17 ≈ 4.123 2
√
5 ≈ 4.472 2 + 2
√
2 ≈ 4.828 2
√
6 ≈ 4.899 Exact closed-form 4-tier
Order n = 5 (all 1024) 2
√
7 ≈ 5.292
√
33 ≈ 5.745 ∈ [2(5 + 2
√
5)1/2, 2 √ 10) 2 √ 10 ≈ 6.325 Strict 4-tier separation
Figure 1: (a) Normalized maximum spread sF max(n)/n showing the + (√ 2− 2√ 3 ) n phase transition
above Breen–Riasanovsky–Tait–Urschel [1] alongside universal bipartite persistence at 1. (b)
Additive gap
√
2n(n − 1) − s(Ma,b) converging monotonically to 1√ 2 ≈ 0.7071 (Theorem 1.1b).
2 Proof of Theorem 1.1: Bipartite Persistence and Phase Tran-
sition
Figure 1 displays both the 2√ 3 n → √ 2n phase transition (versus bipartite persistence at 1) and
the tight additive constant pinning inside (0, 1√ 2 ).
Proof of Theorem 1.1. Part (a). Let G = (U ⊔ W, E) be bipartite on n = |U | + |W | vertices,
so m(G) ≤ |U ||W | ≤ ⌊n/2⌋⌈n/2⌉ ≤ n2/4 (Lean Theorem 1 proves (a + b)2 − 4ab = (a −
b)2 ≥ 0). By (1), every unit-modulus quaternionic connection H = A(G, ω) obeys s(H) ≤
2
√
m(G) ≤ 2
√
⌊n/2⌋⌈n/2⌉ ≤ n. Unsigned K⌊n/2⌋,⌈n/2⌉ has eigenvalues ±
√
⌊n/2⌋⌈n/2⌉ (and 0
with multiplicity n − 2), attaining exact equality.
Part (b). For any n-vertex graph G, m ≤
(n
2
)
= n(n−1) 2 , so (1) yields s(H) ≤ √ 2n(n − 1) =√
2n2 − 2n universally over H. For the matching lower bound over R = {±1}, form Ma,b on Kn
with a = ⌊n/2⌋, b = ⌈n/2⌉. Any vector (u, 0)T with u ⊥ 1a is a (−1)-eigenvector (multiplicity
a−1), and any (0, w)T with w ⊥ 1b is a (+1)-eigenvector (multiplicity b−1). On the orthogonal
2-dimensional span of ( 1√a 1a, 0)T and (0, 1√ b 1b)T , Ma,b reduces to the 2 × 2 symmetric quotient
Qa,b =
(a − 1 √ ab√
ab −(b − 1)
)
.
Its eigenvalues have difference
√
(a + b − 2)2 + 4ab = √ (n − 2)2 + 4ab.
• If n = 2k is even (a = b = k), λ± = ±
√
2k2 − 2k + 1 with |λ±| ≥ 1 (k ≥ 1), giving exact
spread
√
4(2k2 − 2k + 1) = √ 2n2 − 4n + 4.
4

--- PAGE ---

Figure 2: (a) Normalized Turán–Frobenius ceiling
√
2(k − 1)/k across k = 2, . . . , 7, showing
exact attainment over R (k = 2), C (k = 3), and H (k = 4, 5), and Minkowski obstruction for
k ≥ 6. (b) Spread hierarchy on T (4a, 4) (n = 4a), where H4 ⊗ Ja achieves the exact ceiling√
3/2 n while sC(T (4a, 4)) < √ 3/2 n strictly for all a ≥ 1 (Theorem 1.2b).
• If n = 2k + 1 is odd (a = k, b = k + 1), Qk,k+1 has trace −1 and determinant −2k2, so
λ± = −1±
√
8k2+1
2 satisfy λ+ ≥ 1 and λ− ≤ −2 < −1 for all k ≥ 1, giving exact spread√
8k2 + 1 = √ 2(n − 1)2 + 1 = √ 2n2 − 4n + 3.
Suite 2 of verify_quantum_spread_phase_transition.py directly verifies these exact charac-
teristic polynomials via integer Faddeev–LeVerrier for n = 3, . . . , 9. Finally, Lean Theorem 1
proves 2(n − 1)2 < 2n2 − 4n + 3 and 2(2n2 − 2n) < (2n − 1)2 for all n ≥ 1, establishing (2), and
proves 4n2 < 3(2n2 − 4n + 3) for all n ≥ 6.
3 Proof of Theorem 1.2: Turán Blowups and Minkowski Ob-
struction
Figure 2 displays both the Turán–Frobenius exactness threshold k ≤ dimR(F) + 1 and the
blowup spread hierarchy on T (4a, 4).
Proof of Theorem 1.2. Part (a). A k-colorable graph G is Kk+1-free, so Turán’s theorem [5]
gives m(G) ≤ t(n, k) ≤ k−1 2k n2. Applying (1) yields s(H) ≤ 2 √ m(G) ≤ √ 2(k − 1)/k n.
Part (b). On T (ka, k) = Kk[a], the edge count is m =
(k
2
)
a2 = k−1 2k n2, so the Turán–
Frobenius ceiling equals 2√m = 2a √(k 2 ) .
Necessity (k ≤ d + 1). Suppose a unit-modulus F-connection H = A(T (ka, k), ω) ∈ Fn×n
achieves s(H) = 2√m. By (1), λ1(H) = −λn(H) = √m and all other n − 2 eigenvalues vanish,
so by [7, Corollary 6.2], H = √m(uu∗ − vv∗) for right-orthonormal u, v ∈ Fn. Pick one vertex
vp from each of the k independent parts of T (ka, k) to form a k-clique Kk ⊆ T (ka, k). For each
p ∈ {1, . . . , k}, 0 = Hvpvp = √m(|uvp |2 − |vvp |2) gives wp := |uvp | = |vvp | > 0 (as |Hvpvq | = 1 for
q ⁄= p). Factoring on the right via qp := u−1 vp vvp ∈ S(F) ⊂ Rd gives vvp = uvp qp and vvq = qq uvq ,
whence
Hvpvq = √m uvp (1 − qpqq)uvq , 1 = |Hvpvq |2 = 2m w2 pw2 q ( 1 − ⟨qp, qq⟩Rd ) (p ⁄= q).
Lifting to the light-cone vectors Xp := (w2 p, w2 pqp) ∈ R1,d under the Minkowski form
⟨(t, y), (t′, y′)⟩1,d = tt′ − ⟨y, y′⟩Rd produces the k × k Gram matrix Gpq = ⟨Xp, Xq⟩1,d =
1
2m (Jk − Ik)pq of signature (1, 0, k − 1) (Lean Theorem 6). By Sylvester’s law of inertia,
5

--- PAGE ---

Figure 3: (a) Exact closed-form four-tier maximum spread across all 64 labeled 4-vertex graphs:√
17 < 2
√
5 < 2 + 2
√
2 < 2
√
6 (Theorem 1.3a). (b) Strict four-tier maximum spread across all
1024 labeled 5-vertex graphs: 2
√
7 <
√
33 < 2(5 + 2
√
5)1/2 ≤ sC max(5) < 2 √ 10 (Theorem 1.3b).
embedding into R1,d of negative inertia d forces k − 1 ≤ d, i.e. k ≤ d + 1. Recall that
for any quaternionic Hermitian matrix H = A + Bj ∈ Hn×n (A∗ = A, BT = −B), its
complex symplectic representation χC(H) :=
(
A B
−B A
)
∈ C2n×2n [7, Section 4] is complex
Hermitian with the exact same real eigenvalues as H (each doubled in multiplicity), so
ω ↦→ s(A(T (ka, k), ω)) = s(χC(A(T (ka, k), ω))) is continuous on the compact unit-modulus
connection space S(F)m. Whenever k > d + 1, the supremum sF(T (ka, k)) is therefore attained
and strictly less than 2√m.
Suﬀiciency (2 ≤ k ≤ d + 1). Choose a regular (k − 1)-simplex {q1, . . . , qk} ⊂ S(F) ⊂ Rd
(∑k p=1 qp = 0, ⟨qp, qq⟩Rd = − 1 k−1 for p ⁄= q) and define the k × k unit-modulus Hermitian matrix
(Hk)pq :=
√
k−1
2k (1 − qpqq) (p ⁄= q, zero diagonal), which satisfies Hk =
√(k
2
)
(u0u∗ 0 − v0v∗ 0 )
with right-orthonormal u0 = 1√ k 1k, v0 = 1√ k (q1, . . . , qk)T . Forming the Kronecker blowup
Hk ⊗ Ja on T (ka, k) scales the two nonzero eigenvalues by a (since Ja = a · ( 1√a 1a)( 1√a 1a)T ),
yielding exact spectrum {+a
√(k
2
)
, 0(ka−2), −a
√(k
2
)
} and exact spread 2a
√(k
2
)
=
√
2(k−1)
k n.
Explicitly, H2 = A(K2, +1) (R); H3 is diagonally switching-equivalent to A(K3, i) (C, Lean
Theorem 5); H4 = 1√ 6 Q4 (H, integer quaternion regular tetrahedron in Lean Theorem 5); and
H5 (H, regular 4-simplex whose rational Gram projector G5 = 5 4 I5 − 1 4 J5 is verified in exact
rational arithmetic in Suite 3, which also directly verifies det(xI6 − A(K3, i) ⊗ J2) = x4(x2 − 12)
and det(xI16 − χC(Q4 ⊗ J2)) = x12(x2 − 144)2).
4 Proof of Theorem 1.3: Exact Four-Tier Spreads at n = 4 and
n = 5
Figure 3 displays the complete four-tier maximum-spread hierarchies across all 64 4-vertex
graphs and all 1024 5-vertex graphs.
Proof of Theorem 1.3. Part (a) (n = 4). Unsigned and real tiers. Suite 1 of verify_quantum_
spread_phase_transition.py runs exact integer Faddeev–LeVerrier and rational Sturm root
bracketing over all 64 labeled 4-vertex graphs, certifying that K4 − e (characteristic polynomial
x(x + 1)(x2 − x − 4), roots 0, −1, 1±
√
17
2 ) uniquely maximizes unsigned spread at su max(4) = √ 17.
Every 4-vertex graph G ⁄= K4 has m ≤ 5, so by (1) every quaternionic connection on G ⁄= K4
6

--- PAGE ---

satisfies s(H) ≤ 2
√
5. On K4 (m = 6), Suite 1 exhaustively audits all 8 real switching classes,
yielding only (x ∓ 3)(x ± 1)3 (spread 4) and (x2 − 5)(x2 − 1) (spread 2 √ 5, attained by M2,2).
Hence sR max(4) = 2 √ 5 and any complex or quaternionic connection with spread > 2 √ 5 must
live on K4.
Exact complex tier sC max(4) = sC(K4) = 2 + 2 √ 2. The µ4 tournament Atour,4 (spanning
star +1, chords (1, 2) = (1, 3) = (2, 3) = +i) has characteristic polynomial x4 − 6x2 + 1 and
eigenvalues {±(1 +
√
2), ±(
√
2 − 1)}, giving sC(K4) ≥ 2 + 2 √ 2. For the converse, any unit-
modulus complex matrix on K4 is switching-equivalent to A with spanning star +1 and chords
eia, eib, eic (a, b, c ∈ R), with characteristic polynomial x4 − 6x2 − c1x + c0, where
c1 = 8 cos a+c 2 cos b−c 2 cos b−a 2 , c0 = 9 − 4(p2 + q2 + r2),
for p := | cos a+c 2 |, q := | cos b−c 2 |, r := | cos b−a 2 | ∈ [0, 1] (so |c1| = 8pqr). Adding the two
nonnegative products (1−p2)(1−q2) ≥ 0 and (1−p2q2)(1−r2) ≥ 0 yields p2 +q2 +r2 ≤ 2+p2q2r2
(formalized homogeneously over Z in Lean Theorem 2), and hence the universal complex K4
trace–determinant inequality
c0 + c2 1 16 = 9 − 4(p2 + q2 + r2) + 4p2q2r2 ≥ 1. (6)
Now write the four eigenvalues of A as λ1 = t + δ, λ4 = −t + δ, λ2 = −δ + u, λ3 = −δ − u (using∑ λi = 0; by replacing A with −A if needed we may take δ ≥ 0, u ≥ 0, and t = s(A) 2 > 0).
Matching symmetric power sums gives:
t2 + u2 + 2δ2 = 6, c1 = 2δ(t2 − u2) = 2δ(2t2 + 2δ2 − 6), c0 = (t2 − δ2)(u2 − δ2).
Eliminating u2 = 6 − t2 − 2δ2 and substituting into c0 + c2 1 16 yields the exact identity
c0 + c2 1 16 = (6t2 − t4) + δ2 [ (t4 − 8t2 + 3) + (2t2 − 3)δ2 + δ4 ] .
Suppose for contradiction that t > 1 +
√
2. Then t2 > 3 + 2 √ 2 > 5.8, while t2 + 2δ2 ≤ 6 forces
t2 ∈ (5.8, 6] and δ2 ∈ [0, 0.1). On this compact box, (t2 − 6)(t2 − 2) ≤ 0 =⇒ t4 − 8t2 + 12 ≤
0 =⇒ t4 − 8t2 + 3 ≤ −9, while (2t2 − 3)δ2 + δ4 < 9(0.1) + 0.01 = 0.91, so the bracket
multiplying δ2 is strictly negative (verified < 0 on the scaled integer grid in Lean Theorem 3).
Therefore 1 ≤ c0 + c2 1 16 ≤ 6t2 − t4, forcing (t2 − 3)2 ≤ 8 and t ≤ 1 + √ 2, a contradiction! Thus
sC max(4) = 2 + 2 √ 2.
Quaternionic tier. Theorem 1.2(b) at k = 4, a = 1 gives sH max(4) = sH(K4) = 2 √ 6. Lean
Theorem 7 verifies 17 < 20 < 12 + 8
√
2 < 24, completing (4).
Part (b) (n = 5). Suite 1 exhaustively audits all 1024 unsigned 5-vertex graphs via exact
integer Faddeev–LeVerrier and rational Sturm bracketing, certifying that K5 − e (characteristic
polynomial x(x+ 1)2(x2 −2x−6), extreme roots 1± √ 7) uniquely maximizes unsigned spread at
su max(5) = 2 √ 7. Over R = {±1}, any 5-vertex graph with m ≤ 8 satisfies s(H) ≤ 2 √ 8 = √ 32 <√
33 universally by (1); Suite 1 audits all 32 real switching classes of K5 − e (all strictly below√
33) and all 64 real switching classes of K5, certifying sR max(5) = √ 33 (attained by M2,3). Over
C, the circulant µ4 tournament Atour,5 on K5 ((Atour,5)ab = +i for (b − a) mod 5 ∈ {1, 2}, −i for
{3, 4}; characteristic polynomial x5 − 10x3 + 5x, verified in Suite 3 alongside Atour,4) achieves
2(5 + 2
√
5)1/2 > 6 = 2 √ 9 (exceeding every graph with m ≤ 9); by Theorem 1.2(b) (k = 5 > 3)
and compactness of (S1)10, sC max(5) = sC(K5) < 2 √ 10 strictly. Finally, Theorem 1.2(b) gives
sH max(5) = 2 √ 10. Lean Theorem 7 verifies 28 < 33 < 20 + 8 √ 5 < 40, completing (5).
5 Formalization in Lean 4.36.0 and Zero-Float Certification
All extracted scalar inequalities, finite matrix certificates, and exhaustive graph audits are
independently verified by two archived artifacts:
7

--- PAGE ---

1. Constructive Lean 4.36.0 core (src/lean/QuantumSpreadPhaseTransitionCore.
lean). Compiled with lean -DwarningAsError=true and zero Mathlib dependencies,
all 7 public theorems pass #print axioms with zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool (Theorems 1–3 depend only on [propext, Quot.sound],
Theorems 4–6 only on [propext], and Theorem 7 on zero axioms). Theorem 1 formalizes
bipartite persistence ((a + b)2 − 4ab = (a − b)2 ≥ 0), the n ≥ 6 phase-transition inequality,
and the additive pinning inequalities (2); Theorems 2–3 formalize the homogeneous K4
quadratic inequality S4(p2 + q2 + r2) ≤ 2S6 + p2q2r2 and the asymmetric δ2-negativity
bound (< 0); Theorem 4 verifies Turán blowup scaling; Theorem 5 certifies A(K3, i)
and the integer quaternion tetrahedron Q4 =
√
6H4 by rfl; Theorem 6 certifies the
Minkowski Gram negative eigenspaces at k ∈ {3, 4, 6}; and Theorem 7 certifies (4)–(5)
by decide. Spectral diagonalization over H [7], Sylvester’s law of inertia, and Turán’s
theorem [5] are applied analytically in Sections 2–4.
2. AST-audited zero-float Python suite (src/python/verify_quantum_spread_
phase_transition.py). Enforcing AST_FLOATS=0 and AST_DIVS=0 (--no-write sup-
ported), Suite 1 executes exhaustive Faddeev–LeVerrier and exact rational Sturm audits
over all 64 4-vertex graphs, all 1024 5-vertex graphs, all 8 real K4 classes, all 32 real K5 −e
classes, and all 64 real K5 classes; Suite 2 verifies Ma,b for n = 3, . . . , 9; and Suite 3 directly
verifies A(K3, i) ⊗ J2 on T (6, 3), χC(Q4 ⊗ J2) on T (8, 4), the rational 4-simplex Gram pro-
jector G5 for H5 ⊗ Ja, and the exact Z[i] characteristic polynomials of Atour,4 and Atour,5.
Output is archived in data/quantum_spread_phase_transition_verification.json.
6 Discussion and Open Problems
Theorems 1.1–1.3 complete the global picture of spectral spread across normed division algebras:
bipartite spread is completely rigid (n), general-graph spread jumps linearly from 2√ 3 n to √ 2 n
already over R = {±1} and collapses to within 1√ 2 of the Frobenius ceiling, while balanced
Turán blowups T (ka, k) display an exact division-algebra threshold k ≤ dimR(F) + 1 yielding
infinite families separating H from C.
Open problems.
1. Exact asymptotic second-order constant in sF max(n). Equation (2) pins sF max(n) = √ 2 n −
cF + o(1) with cF ∈ [ 1√ 2 , √ 2]. What are the exact limits cR, cC, cH, and do complex or
quaternionic phases strictly decrease cF below
√
2?
2. Linear-gap separation on T (4a, 4) and T (3a, 3). Theorem 1.2(b) proves sC(T (4a, 4)) <√
3
2 n for every a ≥ 1. Does lim supa→∞ sC(T (4a, 4))/(4a) remain strictly below
√
3
2 (e.g.
equal to 1+
√
2
2 ≈ 0.9856
√
3
2 ), yielding a linear Θ(n) quaternionic-over-complex spread
separation?
3. Quantum spread of Aα-matrices. Extending Kumar and Shekhawat [4], how does the
2√
3 n →
√
2 n phase transition interpolate as a function of α ∈ [0, 1] for Aα(G, ω) =
αD(G) + (1 − α)A(G, ω)?
Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for algebraic
exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python verifica-
8

--- PAGE ---

tion. All theorem statements, proofs, Lean kernels, and verification scripts were independently
checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/lean/
QuantumSpreadPhaseTransitionCore.lean), zero-float verification script (src/python/
verify_quantum_spread_phase_transition.py), figure generator (src/python/generate_
figures.py), and verification output (data/quantum_spread_phase_transition_verification.
json) are archived in the AIRR repository under CC-BY-4.0 (manuscript), CC0-1.0 (data),
and MIT (code).
References
[1] Jane Breen, Alex W. N. Riasanovsky, Michael Tait, and John Urschel. Maximum spread
of graphs and bipartite graphs. Communications of the American Mathematical Society, 2:
417–480, 2022. doi: 10.1090/cams/14.
[2] David A. Gregory, Daniel Hershkowitz, and Stephen J. Kirkland. The spread of the
spectrum of a graph. Linear Algebra and its Applications, 332–334:23–35, 2001. doi:
10.1016/S0024-3795(00)00086-0.
[3] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017. doi: 10.1002/jgt.22057.
[4] Ravinder Kumar and Amisha Shekhawat. Local and global spectral bounds for Hermitian
Aα-matrices, October 2026. arXiv:2610.02923 [math.CO].
[5] Pál Turán. On an extremal problem in graph theory. Matematikai és Fizikai Lapok, 48:
436–452, 1941.
[6] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982. doi:
10.1016/0166-218X(82)90033-6.
[7] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applications,
251:21–57, 1997. doi: 10.1016/0024-3795(95)00543-9.
9
