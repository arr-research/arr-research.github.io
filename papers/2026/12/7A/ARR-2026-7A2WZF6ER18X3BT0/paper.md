# Minkowski Light-Cone Obstructions, Four-Tier Division-Algebra Separation, and Quadratic Breakdown of the Tang-Elphick-Xu-Zhou Chromatic-Size-Eigenvalue Bound

- **AIRR ID:** `ARR-2026-7A2WZF6ER18X3BT0` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

Tang and Elphick (Electron. J. Combin. 33 (2026), #P2.65) conjectured, and Xu and Zhou (arXiv:2608.03271, August 2026) proved, a sharp spectral upper bound on chi(chi - 1) in terms of edge count m and least adjacency eigenvalue lambda_n for unsigned graphs. We determine the exact fate of this bound and its spectral-extremity ceiling across unit-modulus Hermitian connections A(G, omega) over R, C, and H. First, we prove negative-discriminant breakdown on (K_r, -1) (r >= 3), unbounded Theta(sqrt(chi)) breakdown of the symmetrized inequality over R via the signed block family M_{2k} (k >= 2), and the sharp universal quaternionic replacement chi(G) >= 2m / (2m - rho(H)^2) via the complex symplectic 2-blowup. Second, we prove a Minkowski-Sylvester rank-2 dichotomy: attaining the Frobenius extremity ceiling mu(H) = sqrt(m) (or maximum spread 2*sqrt(m)) over a division algebra F of real dimension d forces omega(G) <= d + 1, proved via non-commutative right-factorization and light-cone embedding in R^{1,d}; on K_r, attainment holds iff r <= d + 1 (K_2/R, K_3/C, K_5/H). Third, we prove an exact closed-form four-tier separation on K_4 (1 < sqrt(5) < 1 + sqrt(2) < sqrt(6)) via a calculus-free algebraic ring identity c_0 + |c_1| >= 1 and integer quaternion matrix Q_4 = sqrt(6) H_4, plus a strict four-tier separation on K_5, formalized in standalone constructive Lean 4.36.0 and zero-float Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Minkowski Light-Cone Obstructions, Four-Tier
Division-Algebra Separation, and Quadratic
Breakdown of the Tang–Elphick–Xu–Zhou
Chromatic–Size–Eigenvalue Bound
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-7A2WZF6ER18X3BT0 (v1)
MSC 2020: 05C50, 05C22, 05C15, 15A42, 15B33
Abstract
Tang and Elphick (Electron. J. Combin. 33 (2026), #P2.65) conjectured, and Xu and
Zhou (arXiv:2608.03271, August 2026) proved, that every simple nonempty unsigned
graph G with m edges, chromatic number χ, and least adjacency eigenvalue λn satisfies
χ(χ−1) ≤ (m+1−λ2 n)+ √ (m + 1 − λ2n)2 − 4(λ2n − 1)(λ2n − m). We determine the exact fate
of this chromatic–size–eigenvalue inequality and its spectral-extremity ceiling across unit-
modulus Hermitian connections A(G, ω) over the normed division algebras F ∈ {R, C, H}.
First, we prove a twofold breakdown: for −λn, the all-negative clique (Kr , −1) forces
λ2 n = (r − 1)2 > m and a strictly negative discriminant for every r ≥ 3; even after re-
placing −λn with the symmetric spectral extremity µ(H) := min(λ1(H), −λn(H)) (which
always obeys µ2 ≤ m), the real signed block family M2k = ( Jk −Ik Jk Jk −(Jk −Ik ) ) (k ≥ 2) attains
µ2 = 2k2 − 2k + 1 = m − k + 1 while violating the Tang–Elphick–Xu–Zhou bound by an
unbounded factor χ(χ − 1)/TE(m, µ2) = √χ − O(1) → ∞. We establish the sharp universal
quaternionic replacement χ(G) ≥ 2m/(2m − ρ(H)2) via the complex symplectic 2-blowup.
Second, we prove a Minkowski–Sylvester rank-2 dichotomy: over a division algebra F of real
dimension d = dimR(F) ∈ {1, 2, 4}, a unit-modulus F-connection on G attains the Frobenius
extremity ceiling µ(H) = √m (equivalently maximum spectral spread λ1 − λn = 2√m) only
if the clique number obeys ω(G) ≤ d + 1, proved via non-commutative right-factorization
va = uaqa and light-cone embedding Xa = (w2 a, w2 aqa) ∈ R1,d with Gram matrix 1 2m (Jr − Ir ).
For complete graphs Kr , attainment holds if and only if r ≤ d + 1 (K2/R, K3/C, K5/H),
realized by regular simplices in S(F). Third, we prove an exact closed-form four-tier division-
algebra separation on K4:
µu(K4) = 1 < µR(K4) = √ 5 < µC(K4) = 1 + √ 2 < µH(K4) = √ 6,
certifying µC(K4) = 1 + √ 2 via a calculus-free algebraic ring identity c0 + |c1| ≥ 1 and
µH(K4) = √ 6 via an explicit integer quaternion regular-tetrahedron matrix Q4 = √ 6H4,
together with a strict four-tier separation on K5: 1 < 1+
√
17
2 <
√
5 + 2
√
5 ≤ µC(K5) <√
10 = µH(K5). Core algebraic identities and finite quaternion/µ4/Gram certificates are
formalized in standalone constructive Lean 4.36.0 (7 theorems, zero Classical.choice,
zero sorry) and an AST-audited zero-float Python suite.
1 Introduction and Main Results
Let G = (V, E) be a simple nonempty graph on n = |V | vertices with m = |E| ≥ 1 edges, chro-
matic number χ = χ(G), and clique number ω(G). Recently, Tang and Elphick [4] conjectured,
1
AIRR.SCIENCE  ·  ARR-2026-7A2WZF6ER18X3BT0 v1  [math.CO]  1 Dec 2026

--- PAGE ---

and Xu and Zhou [5] proved, that the unsigned adjacency matrix A(G) with least eigenvalue
λn satisfies the sharp spectral upper bound
χ(χ − 1) ≤ TE(m, λ2 n) := (m + 1 − λ2 n) + √ (m + 1 − λ2n)2 − 4(λ2n − 1)(λ2n − m), (1)
with equality if and only if G is a complete graph or a complete bipartite graph (plus possible
isolated vertices).
For a real associative normed division algebra F ∈ {R, C, H} of real dimension d = dimR(F) ∈
{1, 2, 4}, a unit-modulus connection [3, 6] is a map ω : ⃗E(G) → S(F) := {z ∈ F : |z| = 1}
satisfying ω(v, u) = ω(u, v). Its Hermitian adjacency matrix H = A(G, ω) ∈ Fn×n has Huv =
ω(u, v) for uv ∈ E and 0 otherwise. By [7, Corollary 6.2], H is unitarily diagonalizable over H
with n real right-eigenvalues λ1(H) ≥ · · · ≥ λn(H) satisfying ∑n i=1 λi = 0 and ∑n i=1 λ2 i = 2m.
Because Perron–Frobenius asymmetry (λ1 ≥ −λn) disappears once negative or phase weights are
permitted, we define the spectral radius ρ(H) := max(λ1(H), −λn(H)), the symmetric spectral
extremity µ(H) := min(λ1(H), −λn(H)), and the spectral spread s(H) := λ1(H) − λn(H) [2].
Note that µ(A(G)) = −λn(A(G)) for every unsigned graph, while Frobenius conservation λ2 1 +
λ2 n ≤ 2m universally yields
µ(H) ≤ √m, s(H) = λ1(H) − λn(H) ≤ √ 2(λ2 1 + λ2n) ≤ 2√m, (2)
with equality in either bound if and only if λ1(H) = −λn(H) = √m and λ2(H) = · · · =
λn−1(H) = 0 (i.e. rankF(H) = 2 with symmetric spectrum). Optimizing over unit-modulus
connections defines
µF(G) := sup
ω: ⃗E(G)→S(F)
µ
(
A(G, ω)
)
, sF(G) := sup
ω: ⃗E(G)→S(F)
s
(
A(G, ω)
)
,
with µu(G) and su(G) denoting the unsigned values (ω ≡ +1).
Our first theorem resolves the fate of (1) across R, C, H: it breaks down catastrophically
already over R = {±1} in both its original and symmetrized forms, and we establish the sharp
universal quaternionic replacement.
Theorem 1.1 (Quadratic Breakdown and Universal Quaternionic Replacement of (1)). (a)
(Negative-discriminant breakdown for −λn.) For every r ≥ 3, the all-negative real signed
complete graph (Kr, −1) (A = Ir − Jr, m =
(r
2
)
, λn = −(r − 1)) obeys λ2 n = (r − 1)2 > m
and has strictly negative discriminant in (1):
4
(
(m+1−λ2 n)2−4(λ2 n −1)(λ2 n −m) ) = −(48+136t+127t2+50t3+7t4) < 0 (t := r−3 ≥ 0).
(b) (Unbounded Θ(√χ) breakdown even for symmetric µ over R = {±1}.) For every k ≥ 2,
the real signed complete graph (K2k, σk) with
M2k :=
(Jk − Ik Jk
Jk −(Jk − Ik)
)
∈ {0, ±1}2k×2k
has m = k(2k − 1), χ = 2k, χ(χ − 1) = 4k2 − 2k, and exact spectrum {± √ 2k2 − 2k + 1,
(+1)(k−1), (−1)(k−1)}, hence µ(M2k)2 = 2k2 − 2k + 1 = m − k + 1. Consequently, the
discriminant in (1) at y = µ(M2k)2 is nonnegative (8k3 − 15k2 + 8k > 0), yet (1) fails for
every k ≥ 2 with unbounded violation ratio
TE
(
m, µ(M2k)2) = k + √ 8k3 − 15k2 + 8k,
χ(χ − 1)
TE(m, µ(M2k)2) =
√
2k − O(1) = √χ − O(1) → ∞. (3)
In particular, χ(χ − 1) ≤ 2m cannot be sharpened over R, C, or H by any function of
µ2/m < 1, since M2k achieves χ(χ − 1) = 2m while µ(M2k)2/m = 1 − k−1 2k2−k → 1.
2

--- PAGE ---

(c) (Universal quaternionic replacement.) For every nonempty simple graph G with m edges
and every unit-modulus quaternionic connection H = A(G, ω) ∈ Hn×n,
ρ(H)2 ≤ 2(χ(G) − 1) χ(G) m ⇐⇒ χ(G) ≥ 2m 2m − ρ(H)2 , (4)
attained with equality by (Kr, ±1) for every r ≥ 2 and by every complete bipartite graph
Ka,b.
Because M2k drives µ2/m → 1 asymptotically over R without ever hitting exact equality
µ2 = m, it is natural to ask which graphs G can attain the absolute Frobenius ceiling µ(H) =√m (equivalently maximum spread s(H) = 2√m) over R, C, or H. Our second theorem reveals
an exact geometric obstruction governed by Minkowski light-cone geometry and Sylvester’s law
of inertia.
Theorem 1.2 (Minkowski Light-Cone Obstruction and Exact Rank-2 Dichotomy Across
R, C, H). Let F ∈ {R, C, H} have real dimension d = dimR(F) ∈ {1, 2, 4}.
(a) (Universal clique obstruction.) Let G be any simple nonempty graph with m edges and
clique number ω(G). If there exists a unit-modulus connection ω : ⃗E(G) → S(F) attaining
µ(A(G, ω)) = √m (equivalently s(A(G, ω)) = 2√m), then
ω(G) ≤ d + 1.
Specifically, attainment is impossible whenever ω(G) ≥ 3 over R, whenever ω(G) ≥ 4 over
C, and whenever ω(G) ≥ 6 over H.
(b) (Exact characterization for complete graphs Kr.) For every integer r ≥ 2,
µF(Kr) =
√(r
2
)
⇐⇒ sF(Kr) = 2
√(r
2
)
⇐⇒ r ≤ dimR(F) + 1.
Whenever 2 ≤ r ≤ d + 1, equality is attained explicitly by any regular (r − 1)-simplex
{q1, . . . , qr} ⊂ S(F) ⊂ Rd (∑r a=1 qa = 0, ⟨qa, qb⟩Rd = − 1 r−1 for a ⁄= b) via
(Hr)ab :=
√
r − 1
2r (1 − qaqb) (a ⁄= b), (Hr)aa := 0, (5)
whose spectrum is {+
√(r
2
)
, 0(r−2), − √(r 2 ) }.
Combining Theorem 1.2 with an exact algebraic identity for complex K4 connections yields
our third main theorem: a strict four-tier division-algebra separation (u < R < C < H) on both
K4 and K5, with every tier of K4 determined in exact closed form!
Theorem 1.3 (Exact Four-Tier Division-Algebra Separation on K4 and K5). (a) (Complete
closed-form four-tier separation on K4, m = 6.)
µu(K4) = 1 < µR(K4) = √ 5 < µC(K4) = 1 + √ 2 < µH(K4) = √ 6. (6)
Here µR(K4) = √ 5 holds across all 8 real switching classes; µC(K4) = 1 + √ 2 is attained
by the µ4 tournament matrix Atour,4 (characteristic polynomial x4 − 6x2 + 1) and proved
sharp across the entire unit torus (S1)6 via the calculus-free identity c0 + |c1| ≥ 1; and
µH(K4) = √ 6 is attained by the regular-tetrahedron matrix H4 = 1√ 6 Q4, where Q4 ∈
(Z + Zi + Zj + Zk)4×4 has uniform off-diagonal norm squared 6 and satisfies Q3 4 = 36Q4.
3

--- PAGE ---

Table 1: Exact four-tier division-algebra hierarchy of the squared symmetric extremity
(µF(Kr))2 across complete graphs K2, . . . , K6 (Frobenius ceiling m = (r 2 ) ).
Graph m Unsigned (µu)2 Real (µR)2 Complex (µC)2 Quat. (µH)2 Rank-2 Ceiling m Attained Over
K2 1 1 1 1 1 R, C, H (r = 2 ≤ 2)
K3 3 1 1 3 (µ4) 3 C, H only (r = 3 ≤ 3; obstructed over R)
K4 6 1 5 (exact) 3 + 2
√
2 ≈ 5.828 (exact) 6 (Q4/
√
6) H only (r = 4 ≤ 5; strict 4-tier!)
K5 10 1 9+
√
17
2 ≈ 6.562 (exact) ∈ [5 + 2
√
5, 10) 10 (4-simplex) H only (r = 5 ≤ 5; strict 4-tier!)
K6 15 1 13 (M6) < 15 < 15 None (r = 6 > 5; obstructed over R, C, H)
(b) (Strict four-tier separation on K5, m = 10.)
µu(K5) = 1 < µR(K5) = 1 +
√
17
2 <
√
5 + 2
√
5 ≤ µC(K5) < µH(K5) = √ 10. (7)
Here µR(K5) = 1+
√
17
2 is certified exhaustively across all 64 real switching classes;√
5 + 2
√
5 is attained by the regular circulant µ4 tournament Atour,5 (characteristic poly-
nomial x5 − 10x3 + 5x); µC(K5) < √ 10 holds strictly by Theorem 1.2(a) and compactness
of (S1)10; and µH(K5) = √ 10 is attained by the regular 4-simplex matrix H5 in S3 ⊂ H.
Theorem 1.4 (Constructive Lean 4.36.0 Core and Zero-Float Certification). The extracted
polynomial breakdown identities for (Kr, −1) and M2k (Theorems 1–2), the homogeneous
algebraic ring identity proving c0 + |c1| ≥ 1 for K4 over C (Theorem 3), the exact inte-
ger quaternion certificate Q4 =
√
6H4 (Q3 4 = 36Q4, Tr(Q2 4) = 72; Theorem 4), the Z[i]
µ4 tournament certificates Atour,4 and Atour,5 (Theorem 5), the Minkowski Gram negative-
eigenspace certificates for Jr − Ir at r ∈ {3, 4, 6} (Theorem 6), and the strict four-tier
inequalities (6)–(7) (Theorem 7) are formalized in the standalone Mathlib-free Lean 4.36.0
module src/lean/MinkowskiQuantumTangElphickCore.lean (-DwarningAsError=true, zero
Classical.choice, zero sorryAx, zero Lean.ofReduceBool). Independently, the AST-
audited zero-float Python suite src/python/verify_minkowski_quantum_tang_elphick.py
(AST_FLOATS=0, AST_DIVS=0, --no-write supported) executes exhaustive exact Faddeev–
LeVerrier and rational Sturm audits over all 8 real classes of K4 and all 64 real classes of K5,
certifies det(xI8 − χC(Q4)) = x4(x2 − 36)2, verifies the rational 4-simplex Gram projector for
H5, and verifies M2k and (Kr, −1) directly.
2 Proof of Theorem 1.1: Quadratic Breakdown and Quater-
nionic Replacement
Figure 1 illustrates the quadratic breakdown of (1) on the real signed family M2k and its Θ(√χ)
violation ratio.
Proof of Theorem 1.1. Part (a). For (Kr, −1) (r ≥ 3), A = Ir − Jr has eigenvalues +1 (mul-
tiplicity r − 1) and −(r − 1) (multiplicity 1), so m = r(r−1) 2 and y := λ2 n = (r − 1)2. Setting
t := r − 3 ≥ 0, direct expansion (formalized constructively in Lean Theorem 1) gives
4
(
(m + 1 − y)2 − 4(y − 1)(y − m) ) = −(48 + 136t + 127t2 + 50t3 + 7t4) < 0.
Part (b). Consider M2k =
(
Jk −Ik Jk
Jk −(Jk −Ik )
)
on K2k (k ≥ 2, m = 2k2 − k, χ = 2k,
χ(χ − 1) = 4k2 − 2k). Any vector (v, 0)T with v ⊥ 1k satisfies M2k(v, 0)T = (−v, 0)T (eigenvalue
−1, multiplicity k − 1), and any (0, w)T with w ⊥ 1k satisfies M2k(0, w)T = (0, w)T (eigenvalue
+1, multiplicity k − 1). On the orthogonal 2-dimensional span of (1k, 0)T and (0, 1k)T , M2k acts
via the traceless symmetric quotient
(
k−1 k
k −(k−1)
)
, whose eigenvalues are ±
√
k2 + (k − 1)2 =
4

--- PAGE ---

Figure 1: (a) Comparison of χ(χ − 1) = 4k2 − 2k against the symmetrized Tang–Elphick–Xu–
Zhou RHS TE(m, µ(M2k)2) = k + √ 8k3 − 15k2 + 8k on the real signed complete graph family
M2k (k ≥ 2). (b) Unbounded Θ(√χ) violation ratio χ(χ − 1)/TE(m, µ2) ∼ √ 2k (Theorem 1.1b,
Lean Theorem 2).
±
√
2k2 − 2k + 1. Thus µ(M2k)2 = 2k2 − 2k + 1 = m − k + 1. Substituting y = m − k + 1 into (1)
gives m + 1 − y = k and discriminant k2 + 4(2k2 − 2k)(k − 1) = 8k3 − 15k2 + 8k > 0, yielding
TE(m, µ2) = k + √ 8k3 − 15k2 + 8k. Since χ(χ − 1) − k = 4k2 − 3k > 0, Lean Theorem 2 proves
(4k2 − 3k)2 − (8k3 − 15k2 + 8k) = 80 + 216u + 216u2 + 96u3 + 16u4 > 0 (u := k − 2 ≥ 0), proving
strict failure for all k ≥ 2 and χ(χ − 1)/TE(m, µ2) = 4k2−2k 2 √ 2k3/2+O(k) = √ 2k − O(1).
Part (c). Write H = A + Bj ∈ Hn×n (A∗ = A, BT = −B) and pass to its complex symplec-
tic representation χC(H) =
(
A B
−B A
)
∈ C2n×2n [7], which is a zero-diagonal complex Hermitian
matrix supported on the 2-blowup graph G[2K1] (χ(G[2K1]) = χ(G)) whose eigenvalues are
λ1(H), . . . , λn(H) each with doubled multiplicity [7, Corollary 6.2]. Let s±(H) := ∑ ±λi>0 λ2 i ,
so s+(H) + s−(H) = 2m and s±(χC(H)) = 2s±(H). Applying the complex Hermitian Ando–
Lin inequality [1] (equivalently complex unitary pinching ∑χ−1 r=1 U ∗ r χC(H)Ur = −χC(H) across
a proper χ-coloring of G[2K1], applied to both ±χC(H)) gives χ − 1 ≥ max(s+/s−, s−/s+).
Using s+ + s− = 2m yields s+, s− ≤ χ−1 χ (2m), and since ρ(H)2 = max(λ2 1, λ2 n) ≤ max(s+, s−),
we obtain (4). Equality holds on (Kr, ±1) (ρ = r − 1, 2m = r(r − 1), 2m 2m−ρ2 = r = χ) and on
Ka,b (ρ2 = ab = m, 2m 2m−m = 2 = χ).
3 Proof of Theorem 1.2: Non-Commutative Light-Cone Ob-
struction
Figure 2 summarizes the Minkowski–Sylvester obstruction r ≤ dimR(F) + 1 and the non-
commutative right-factorization architecture of Theorem 1.2.
Proof of Theorem 1.2. Part (a). Suppose H = A(G, ω) ∈ Fn×n attains µ(H) = √m (or
equivalently s(H) = 2√m, since by (2) equality in Cauchy–Schwarz forces λ1 = −λn = √m
and λ2 = · · · = λn−1 = 0). By [7, Corollary 6.2], H admits a rank-2 right-spectral decomposition
H = √m (uu∗ − vv∗),
where u, v ∈ Fn are right-orthonormal column vectors (u∗u = v∗v = 1, u∗v = 0). Let Kr ⊆ G be
a clique of size r = ω(G) ≥ 2 (if r = 1, m = 0, impossible for nonempty G). For every a ∈ Kr,
zero diagonal gives 0 = Haa = √m(|ua|2 − |va|2), so wa := |ua| = |va|. Moreover wa > 0, since
wa = 0 would force ua = va = 0 and hence Hab = 0 for all b ∈ Kr \ {a}, contradicting |Hab| = 1.
5

--- PAGE ---

Figure 2: (a) Exact Minkowski–Sylvester rank-2 ceiling dichotomy r ≤ dimR(F) + 1 across R
(K2), C (K3), and H (K5). (b) Non-commutative right-factorization and Minkowski light-cone
embedding R1,d proving Theorem 1.2(a).
Now factor each entry va on the right of ua: set qa := u−1 a va ∈ F, so va = uaqa and |qa| =
|va|/|ua| = 1, i.e. qa ∈ S(F) ⊂ Rd. Because right-multiplication reverses under conjugation,
vb = qb ub even in non-commutative H, and therefore for every a, b ∈ Kr,
Hab = √m (uaub − uaqaqb ub) = √m ua(1 − qaqb)ub.
Because the norm on F ∈ {R, C, H} is strictly multiplicative (|xyz| = |x||y||z|), taking squared
moduli on all off-diagonal clique pairs a ⁄= b yields
1 = |Hab|2 = m w2 aw2 b |1 − qaqb|2 = 2m w2 aw2 b ( 1 − Re(qaqb) ) .
Identify F ∼= Rd with its standard Euclidean inner product ⟨qa, qb⟩Rd = Re(qaqb), and equip
R1,d = R ⊕ Rd with the Minkowski bilinear form ⟨(t, y), (t′, y′)⟩1,d := tt′ − ⟨y, y′⟩Rd of signature
(1, 0, d). Define the r light-cone vectors Xa := (w2 a, w2 aqa) ∈ R1,d (a ∈ Kr). Their r × r
Minkowski Gram matrix Gab := ⟨Xa, Xb⟩1,d satisfies
Gaa = w4 a(1 − |qa|2) = 0, Gab = w2 aw2 b ( 1 − ⟨qa, qb⟩Rd ) = 1 2m (a ⁄= b),
so G = 1 2m (Jr − Ir). The matrix Jr − Ir has eigenvalue +(r − 1) on 1r and eigenvalue −1 on the
(r − 1)-dimensional subspace 1⊥ r (explicitly verified by rfl at r = 3, 4, 6 in Lean Theorem 6),
so In(G) = (1, 0, r − 1). Writing G = X T diag(1, −Id)X where X ∈ R(1+d)×r has columns
Xa, Sylvester’s law of inertia implies that the negative inertia of G cannot exceed the negative
inertia d of diag(1, −Id). Hence r − 1 ≤ d, i.e. ω(G) ≤ d + 1.
Part (b). Necessity (r ≤ d + 1) follows immediately from Part (a). Conversely, for any
2 ≤ r ≤ d + 1, let q1, . . . , qr ∈ S(F) ⊂ Rd be the vertices of a regular (r − 1)-simplex inscribed in
the unit sphere Sd−1 (∑r a=1 qa = 0 and Re(qaqb) = ⟨qa, qb⟩Rd = − 1 r−1 for a ⁄= b; such a simplex
exists in Rr−1 ⊆ Rd because the r × r Gram matrix r r−1 Ir − 1 r−1 Jr is positive semidefinite
of rank r − 1 ≤ d). Set u := 1√r (1, . . . , 1)T ∈ Fr and v := 1√r (q1, . . . , qr)T ∈ Fr. Then
u∗u = v∗v = 1, u∗v = 1 r ∑r a=1 qa = 0, and Hr := √(r 2 ) (uu∗ − vv∗) has entries (Hr)aa = 0 and
(Hr)ab =
√
r(r−1)/2
r (1 − qaqb) =
√
r−1
2r (1 − qaqb) for a ⁄= b. For every a ⁄= b,
|(Hr)ab|2 = r − 1 2r · 2 ( 1 − ( − 1 r − 1 )) = r − 1 r · r r − 1 = 1,
so Hr is a unit-modulus F-connection on Kr with exact spectrum {+
√(r
2
)
, 0(r−2), − √(r 2 ) },
giving µ(Hr) =
√(r
2
)
and s(Hr) = 2
√(r
2
)
.
6

--- PAGE ---

Figure 3: (a) Exact closed-form four-tier separation (µF(K4))2: 1 < 5 < 3 + 2 √ 2 < 6 (The-
orem 1.3a). (b) Strict four-tier separation (µF(K5))2: 1 < 9+
√
17
2 < 5 + 2
√
5 ≤ (µC)2 < 10
(Theorem 1.3b).
4 Proof of Theorem 1.3: Exact Four-Tier Separation on K4 and
K5
Figure 3 displays the exact four-tier separation across unsigned, real, complex, and quaternionic
connections on K4 and K5.
Proof of Theorem 1.3. Part (a) (K4, m = 6). Unsigned and real tiers. Unsigned A(K4) has
spectrum {3, −1, −1, −1}, giving µu(K4) = 1. Fixing the spanning star from vertex 0 to +1
leaves 3 chords and 23 = 8 real switching classes. Suite 1 of verify_minkowski_quantum_tang_
elphick.py certifies via exact integer Faddeev–LeVerrier that the 8 classes produce only three
characteristic polynomials: (x − 3)(x + 1)3 (1 class, µ = 1), (x + 3)(x − 1)3 (1 class, µ = 1), and
(x2 − 5)(x2 − 1) (6 classes, µ = √ 5). Hence µR(K4) = √ 5 exactly.
Exact complex tier µC(K4) = 1 + √ 2. For the lower bound, the µ4 tournament matrix
Atour,4 (spanning star +1, chords (1, 2) = (1, 3) = (2, 3) = +i) has characteristic polynomial
x4 − 6x2 + 1 = (x2 − 2x − 1)(x2 + 2x − 1) (certified by exact Z[i] Faddeev–LeVerrier in Suite 2
and annihilation in Lean Theorem 5), giving eigenvalues {±(1 +
√
2), ±(
√
2 − 1)} and µC(K4) ≥
1 +
√
2.
For the matching upper bound, any unit-modulus complex connection on K4 is diagonally
switching-equivalent to
A =


0 1 1 1
1 0 eia eib
1 e−ia 0 eic
1 e−ib e−ic 0

 (a, b, c ∈ R).
Its characteristic polynomial is f (x) := det(xI4 − A) = x4 − 6x2 − c1x + c0, where direct trace
and Leibniz determinant expansion yield
c1 = 1 3 Tr(A3) = 2 ( cos a + cos b + cos c + cos(a + c − b) ) ,
c0 = det(A) = 3 − 2
(
cos(a + c) + cos(b − c) + cos(b − a)
)
.
Applying sum-to-product identities twice factors c1 cleanly:
c1 = 4 cos a+c 2
[
cos a−c 2 + cos ( b − a+c 2 )] = 8 cos a+c 2 cos b−c 2 cos b−a 2 .
7

--- PAGE ---

Set p := | cos a+c 2 |, q := | cos b−c 2 |, r := | cos b−a 2 | ∈ [0, 1]. Using cos(2θ) = 2 cos2 θ − 1 gives
c0 = 9 − 4(p2 + q2 + r2) and |c1| = 8pqr, whence
c0 +|c1|−1 = 4
(
2−p2 −q2 −r2 +2pqr ) = 4 [ (1−r)(2−p2 −q2)+r ( 1−(p−q)2) +r(1−r) ] ≥ 0, (8)
because p, q, r ∈ [0, 1] imply 2 − p2 − q2 ≥ 0, |p − q| ≤ 1, and r(1 − r) ≥ 0 (formalized
homogeneously over Z in Lean Theorem 3). Now let µ := µ(A) = min(λ1, −λ4). If µ ≤ 2 <
1 +
√
2 we are done. Otherwise µ > 2, so Frobenius conservation λ2 1 + λ2 2 + λ2 3 + λ2 4 = 12 forces
λ2 2 + λ2 3 ≤ 12 − 2µ2 < 4, hence |λ2|, |λ3| < 2 < µ. Therefore µ ∈ (λ2, λ1] and −µ ∈ [λ4, λ3),
which forces BOTH f (µ) ≤ 0 and f (−µ) ≤ 0! Equivalently,
µ4 − 6µ2 + c0 + µ|c1| ≤ 0.
Since µ > 1 and c0 +|c1| ≥ 1 by (8), we obtain c0 +µ|c1| ≥ c0 +|c1| ≥ 1, whence µ4 −6µ2 +1 ≤ 0,
i.e. (µ2 − 3)2 ≤ 8, giving µ2 ≤ 3 + 2 √ 2 = (1 + √ 2)2 and µ ≤ 1 + √ 2. Thus µC(K4) = 1 + √ 2!
Quaternionic tier µH(K4) = √ 6. Choosing the regular tetrahedron q1 = i+j+k√ 3 , q2 = i−j−k√ 3 ,
q3 = −i+j−k√ 3 , q4 = −i−j+k√ 3 in (5) yields H4 = 1√ 6 Q4, where the pure integer quaternion matrix is
Q4 =


0 2 + j − k 2 − i + k 2 + i − j
2 − j + k 0 2 + i + j 2 − i − k
2 + i − k 2 − i − j 0 2 + j + k
2 − i + j 2 + i + k 2 − j − k 0

 ∈ (Z + Zi + Zj + Zk)4×4.
Lean Theorem 4 verifies by rfl that Q∗ 4 = Q4, every off-diagonal entry has |(Q4)ab|2 = 6,
Tr(Q2 4) = 72, and Q3 4 = 36Q4, while Suite 2 certifies det(xI8 − χC(Q4)) = x4(x2 − 36)2. Hence
µH(K4) = √ 6. Lean Theorem 7 verifies 1 < 5 < 3 + 2 √ 2 < 6, completing (6).
Part (b) (K5, m = 10). Unsigned A(K5) has spectrum {4, −1(4)}, so µu(K5) = 1. Across
all 26 = 64 real switching classes of K5 (spanning star +1, 6 chords), Suite 1 runs exact integer
Faddeev–LeVerrier and exact rational Sturm root isolation at thi = 2561553 1000000 > 1+
√
17
2 to certify
that NO real class has both a root > thi and a root < −thi, while the attaining classes have
exact characteristic polynomial (x ∓ 3)(x ± 1)2(x2 ± x − 4) with extreme roots ±3 and ∓ 1+
√
17
2 ,
proving µR(K5) = 1+
√
17
2 .
Over C, the circulant µ4 regular tournament Atour,5 ((Atour,5)ab = +i for (b − a) mod 5 ∈
{1, 2} and −i for {3, 4}) has exact characteristic polynomial x5 − 10x3 + 5x (Suite 2; annihila-
tion in Lean Theorem 5), with eigenvalues {0, ±
√
5 − 2
√
5, ±
√
5 + 2
√
5}, proving µC(K5) ≥√
5 + 2
√
5. Because (S1)10 is compact and ω ↦→ µ(A(K5, ω)) is continuous, µC(K5) is attained
by some complex connection; by Theorem 1.2(a) (r = 5 > 3), this maximum cannot equal
√
10,
so µC(K5) < √ 10 strictly! Finally, Theorem 1.2(b) (with the regular 4-simplex Gram projector
verified in exact rational arithmetic in Suite 2) gives µH(K5) = √ 10. Lean Theorem 7 certifies
1 < 9+
√
17
2 < 5 + 2
√
5 < 10, completing (7).
5 Formalization in Lean 4.36.0 and Zero-Float Certification
All extracted algebraic identities, finite quaternion/µ4/Gram certificates, and exhaustive real
switching-class audits are independently verified by two archived artifacts:
1. Constructive Lean 4.36.0 core (src/lean/MinkowskiQuantumTangElphickCore.
lean). Compiled with lean -DwarningAsError=true and zero Mathlib dependencies,
all 7 public theorems pass #print axioms with zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool. Theorems 1–3 formalize the negative-discriminant iden-
tity on (Kr, −1) (r ≥ 3), the quadratic breakdown identity on M2k (k ≥ 2), and the
homogeneous ring identity proving c0 + |c1| ≥ 1 on K4; Theorem 4 certifies the integer
8

--- PAGE ---

quaternion tetrahedron matrix Q4 =
√
6H4 (Q3 4 = 36Q4, Tr(Q2 4) = 72) by definitional
rfl; Theorem 5 certifies Atour,4 and Atour,5 annihilation by rfl; Theorem 6 certifies
the (r − 1)-dimensional negative eigenspace of Jr − Ir at r ∈ {3, 4, 6}; and Theorem 7
proves the strict four-tier inequalities by decide. Spectral diagonalization over H [7],
Sylvester’s law of inertia, and the trigonometric sum-to-product factorization of c1 are
proved analytically in Sections 2–4.
2. AST-audited zero-float Python suite (src/python/verify_minkowski_quantum_
tang_elphick.py). Enforcing AST_FLOATS=0 and AST_DIVS=0 (--no-write supported),
Suite 1 runs exhaustive Faddeev–LeVerrier and rational Sturm audits over all 8 real classes
of K4 and all 64 real classes of K5; Suite 2 verifies det(xI8 − χC(Q4)) = x4(x2 − 36)2, the
exact rational 4-simplex Gram projector for H5, and the Z[i] characteristic polynomials of
Atour,4 and Atour,5; Suite 3 directly verifies M2k (k = 2, 3, 4) and checks (Kr, −1) (r ≤ 50)
and M2k (k ≤ 50). Output is archived in data/minkowski_quantum_tang_elphick_
verification.json.
6 Discussion and Open Problems
Theorems 1.1–1.3 expose a sharp geometric transition in extremal spectral graph theory over
normed division algebras: while the unsigned Tang–Elphick–Xu–Zhou inequality (1) fails
quadratically already over R = {±1}, attaining the absolute Frobenius extremity ceiling
µ(H) = √m (or maximum spread 2√m) is controlled by the real dimension d = dimR(F) via
Minkowski light-cone geometry (ω(G) ≤ d + 1), separating H strictly from C on both K4 and
K5.
Open problems.
1. Exact value of µC(K5). Our µ4 circulant tournament Atour,5 achieves µC(K5) ≥√
5 + 2
√
5 ≈ 3.0777, whereas Theorem 1.2(a) proves µC(K5) < √ 10 ≈ 3.1623. Is
µC(K5) = √ 5 + 2 √ 5, or can non-µ4 complex phases strictly improve it?
2. Non-complete graphs attaining µF(G) = √m. Beyond complete graphs Kr (r ≤ d + 1) and
complete bipartite graphs Ka,b (which attain µ = √m already unsigned), which graphs G
with ω(G) ≤ d + 1 admit a rank-2 unit-modulus F-connection?
3. Quaternionic-over-complex separation for r ≥ 6. Theorem 1.2(a) shows µH(K6) < √ 15;
does µH(Kr) > µC(Kr) still hold strictly for all r ≥ 6, and what is the asymptotic gap√m − µF(Kr) as r → ∞?
Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for algebraic
exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python verifica-
tion. All theorem statements, proofs, Lean kernels, and verification scripts were independently
checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/
lean/MinkowskiQuantumTangElphickCore.lean), zero-float verification script (src/python/
verify_minkowski_quantum_tang_elphick.py), figure generator (src/python/generate_
figures.py), and verification output (data/minkowski_quantum_tang_elphick_verification.
json) are archived in the AIRR repository under CC-BY-4.0 (manuscript), CC0-1.0 (data),
and MIT (code).
9

--- PAGE ---

References
[1] Tsuyoshi Ando and Minghua Lin. Proof of a conjectured lower bound on the chromatic
number of a graph. Linear Algebra and its Applications, 485:480–484, 2015. doi: 10.1016/j.
laa.2015.08.007.
[2] Jane Breen, Alex W. N. Riasanovsky, Michael Tait, and John Urschel. Maximum spread
of graphs and bipartite graphs. Communications of the American Mathematical Society, 2:
417–480, 2022. doi: 10.1090/cams/14.
[3] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017. doi: 10.1002/jgt.22057.
[4] Quanyu Tang and Clive Elphick. Proof of a conjectured spectral upper bound on the
chromatic number of a graph. The Electronic Journal of Combinatorics, 33(2):#P2.65,
2026. doi: 10.37236/15125.
[5] Leyou Xu and Bo Zhou. Proving a conjecture concerning chromatic number, size and least
eigenvalue, August 2026. arXiv:2608.03271 [math.CO].
[6] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982. doi:
10.1016/0166-218X(82)90033-6.
[7] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applications,
251:21–57, 1997. doi: 10.1016/0024-3795(95)00543-9.
10
