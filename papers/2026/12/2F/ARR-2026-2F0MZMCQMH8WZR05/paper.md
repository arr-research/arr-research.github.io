# Exact Four-Dimensional D_4 Color-0 Star Hypergraph Tilings and k-Monomial Stein Invariance, All-SU(N) Determinant-Channel Anomalies in Two-Block Courant-Fischer Gaps (N = 4), and Universal 2-Weingarten m_6-Cancellation

EXACT FOUR-DIMENSIONAL D4 COLOR-0 STAR HYPERGRAPH TILINGS AND
k-MONOMIAL STEIN INVARIANCE, ALL-SU(N) DETERMINANT-CHANNEL
ANOMALIES IN TWO-BLOCK COURANT–FISCHER GAPS (N = 4), AND
UNIVERSAL 2-WEINGARTEN m6-CANCELLATION
LLUIS ERIKSSON
Abstract. Non-perturbative strong-coupling mass-gap certification for four-dimensional SU(N) lattice
Yang–Mills theory on the body-centered hypercubic (D4) lattice via Color-0 block decimation and Wasser-
stein W1-Dobrushin contraction hinges on three exact structural problems: multi-link block tiling of the
Color-0 star hypergraph, sharp two-block Courant–Fischer spectral constants on SU(N), and sharp all-N
2-Weingarten control of 7-staple star partition functions.
We establish three unconditional, closed-form
theorems. First, on the infinite 4D D4 lattice (and every even periodic torus ΛL = D4/(LZ)4, L ≥4),
we prove the exact pairwise Color-0 star-overlap distribution (72 distinct neighbors in G1, including 8
four-star partners of signature (1, 3)), construct an explicit translation-invariant 2-link perfect matching
B2, and prove via the bipartition V± = {x ∈D4 : x0 + x1 ≡0, 1 (mod 2)} that every fixed Color-0
root direction r0 induces an exact partition B16(r0) of all remaining links Y
= I1 ∪I2 into pairwise-
disjoint 16-link Color-0 stars. Combining this with universal k-monomial product-Laplacian Stein invariance
(∑k
j=1 ∥∇ej (−LB)−1f∥L2 = λ−1/2
1
∥f∥L2 for all k ≥1), we prove the exact leading-order ℓ1 block contrac-
tion ladder 168 →148 →130 →84 for k = 1, 2, 4, 16—an exact factor-2 reduction (84/168 = 1/2, boosting
cF by
√
2×). Second, for all N ≥3 and fundamental perturbations V1(U) = 2 Re Tr(C†U) acting on the
normalized fundamental eigenspace H1 ⊂L2(SU(N)), we prove the exact sharp suprema over ∥C∥HS = 1
and ∥ψ1∥2 = 1 with explicit sum-of-squares defect identities and universal maximizers: δ⋆
diag(3) = 1/
√
3 vs.
δ⋆
diag(N) ≡0 for all N ≥4; fourth-moment kurtosis C4
4(N)⋆= 3 for all N ≥3, N̸ = 4 vs. C4
4(4)⋆= 7
2 ;
and two-block off-diagonal variance β⋆
oﬀ(N)2 =
4
N for all N ≥3, N̸ = 4 vs. β⋆
oﬀ(4)2 = 5
4 —an exact +25%
one-dimensional determinant-channel anomaly proved via the unitary Hodge star ⋆: ∧2C4 →∧2C4. Third,
for any s ≥4 unitary staples S1, . . . , Ss ∈SU(N), we prove the universal double-trace 2-Weingarten lower
bound Qs(a) ≥s2−s+2
8s(s−1) (m2 −s)2 −(s−2)m2+s
2
(exact = 3
(s
4
)
at alignment; at s = 7, global minimum −1449
44
at m2
∗= 182
11 , sharpening −105 by 220
69 ), the (N2 −1)× m6-cancellation operator collapse Dc(1) =
1
N2−1 ,
and sharp Hilbert–Schmidt and operator-norm bounds for the r = 2 + 4 matrix B1+3 = Nc2
F (αM −βW).
All 24 rows in Tables 1–3 are verified by an ast-audited zero-float Q/140-digit certifier (4/4 pytest) and a
zero-axiom Lean 4.36.0 kernel.
1. Introduction
In four-dimensional SU(N) lattice Yang–Mills theory [8], replacing the hypercubic lattice Z4 by the
body-centered hypercubic lattice D4 [1, 4] decomposes the 12 positive root directions into three mutually
orthogonal quadruples (Colors 0, 1, 2) such that every minimal equilateral triangle carries exactly one link of
each color. Integrating out the triangle-independent Color-0 link class I0 yields an exact effective interaction
on Y = I1 ∪I2 indexed by 8-staple Color-0 stars Star(e0) (e0 ∈I0). Extending constructive Dobrushin–
Shlosman W1-contraction [5, 6] to multi-link blocks and arbitrary rank N ≥3 relies on exact D4 hypergraph
geometry and exact SU(N) Weingarten integration [7, 2, 3].
We prove three unconditional, self-contained theorems:
(1) Theorem 2.1 (4D D4 Color-0 Star Hypergraph, Bipartite 16-Link Tiling, and k-Monomial
Stein Invariance): Establishes the exact Color-0 star-overlap counts (72 distinct neighbors in
G1), an explicit translation-invariant 2-link perfect matching B2, an infinite-volume exact partition
B16(r0) of Y into pairwise-disjoint 16-link Color-0 stars, and the exact ℓ1 Stein contraction ladder
168 →148 →130 →84 (k = 1, 2, 4, 16).
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-2F0MZMCQMH8WZR05 v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
(2) Theorem 3.1 (Exact All-SU(N) Two-Block Courant–Fischer Constants and the N =
4 Determinant-Channel Anomaly): Proves exact sharp suprema with sum-of-squares defect
identities for δ⋆
diag(N), C4
4(N)⋆, and β⋆
oﬀ(N)2, revealing an exact +25% jump at N = 4 ( 5
4 vs.
4
N ,
and 7
2 vs. 3) driven by the unique one-dimensional degree-4 det U channel on SU(4).
(3) Theorem 4.1 (Universal All-s 2-Weingarten Lower Bound, (N 2 −1)× m6-Cancellation,
and B1+3 Norm Bounds): Proves an exact all-s spectral-Gram lower bound on double-trace 2-
Weingarten sums (exact at alignment; global minimum −1449
44
at s = 7), the exact (N 2 −1)× rank-1
cancellation in the different-staple quotient derivative, and one-line Hilbert–Schmidt and operator-
norm bounds for the combined r = 2 + 4 coupling matrix B1+3 = Nc2
F (αM −βW).
2. 4D D4 Color-0 Star Hypergraph Tilings and k-Monomial Stein Invariance
Recall D4 = {x ∈Z4 : P3
µ=0 xµ ≡0 (mod 2)} with 24 nearest-neighbor roots Φ(D4) = {±ei ± ej : 0 ≤
i < j ≤3} (∥r∥2 = 2). Its 12 positive roots partition into three mutually orthogonal quadruples:
Φ0 = {(1, 1, 0, 0), (1, −1, 0, 0), (0, 0, 1, 1), (0, 0, 1, −1)}
(Color 0, directions 0, . . . , 3),
Φ1 = {(1, 0, 1, 0), (1, 0, −1, 0), (0, 1, 0, 1), (0, 1, 0, −1)}
(Color 1, directions 4, . . . , 7),
Φ2 = {(1, 0, 0, 1), (1, 0, 0, −1), (0, 1, 1, 0), (0, 1, −1, 0)}
(Color 2, directions 8, . . . , 11).
On D4 (or any even periodic torus ΛL = D4/(LZ)4, L ≥4, with |V | = L4/2, |E| = 12|V |, |T| = 32|V |), let
Ic denote the set of edges in color class c ∈{0, 1, 2} (|Ic| = 4|V |) and Y := I1 ∪I2 (|Y | = 8|V |). Because
each Φc is pairwise orthogonal, no two edges of the same color can form a triangle; every minimal equilateral
triangle has one edge of each color, and every Color-0 edge e0 ∈I0 sits in exactly 8 triangles forming the
16-link Color-0 star Star(e0) = {(e(a)
1 , e(a)
2 )}8
a=1 ⊂I1 × I2. Conversely, every link y ∈Y belongs to exactly
8 Color-0 stars. Denote by G1 the interaction graph on Y where two links are adjacent if they co-occur in
at least one Color-0 star.
Theorem 2.1 (D4 Color-0 Star Hypergraph, Exact 2-Link and 16-Link Tilings, and k-Monomial Stein
Invariance). On the infinite 4D D4 lattice (and every even periodic torus ΛL, L ≥4):
(a) (Exact pairwise star-overlap distribution.) Every link y1 ∈I1 has exactly 72 distinct neighbors in
G1, decomposing by color class and star-overlap signature (nsame, ndiﬀ) (number of stars where y1
and y′ share the same staple vs. distinct staples) into:
• in I1: 8 neighbors with (0, 1) and 24 neighbors with (0, 2) (8 · 1 + 24 · 2 = 56 slots);
• in I2: 32 neighbors with (0, 1) and 8 four-star partners with (1, 3) (32 · 1 + 8 · 4 = 64 slots).
(b) (Explicit 2-link perfect matching and exact infinite-volume 16-link Color-0 star tiling.) For any finite
block B ⊂Y and Color-0 star e0 ∈I0, let (kin(e0), nfull(e0)) denote the number of links of B in
Star(e0) and the number of staples of Star(e0) with both links in B.
(i) Pairing each outgoing link out(v, d1) (d1 ∈{4, 5, 6, 7}) with out(v, d1 +4) at the same tail vertex
v yields a translation-invariant perfect matching B2 partitioning 100% of Y into 2-link blocks
B2 = {y1, y2}, each sharing 4 Color-0 stars (1 same-staple, 3 diff-staple) and touching 12 stars
in total (star-incidence histogram (kin, nfull): {(1, 0) : 8, (2, 0) : 3, (2, 1) : 1}).
(ii) Partition D4 = V+ ⊔V−with V+ := {x ∈D4 : x0 + x1 ≡0 (mod 2)} and V−:= {x ∈
D4 : x0 + x1 ≡1 (mod 2)}.
For every fixed Color-0 root r0 ∈Φ0, the family B16(r0) :=
{Star({x, x + r0}) : x ∈V+} is an exact partition of 100% of Y = I1 ∪I2 into pairwise-disjoint
16-link Color-0 stars. Each block B16 = Star(e0) has exact star-incidence histogram (kin, nfull):
{(16, 8) : 1, (4, 2) : 12, (4, 0) : 12, (1, 0) : 16}.
(c) (Universal k-monomial product-Laplacian Stein invariance and contraction ladder.) Let B ⊂Y be
any finite block equipped with Haar⊗|B| on SU(N)|B| (Hilbert–Schmidt metric ⟨X, Y ⟩HS = −Tr(XY ),
single-link Casimir gap λ1 = N 2−1
N
) and product Laplacian −LB = P
e∈B(−∆e). For any funda-
mental monomial f(u) = 2 Re Tr(W †uσ1
e1 · · · uσk
ek ) (W ∈MN(C), σj ∈{±1}) depending on k ≥1
distinct links in B, the zero-mean Poisson solution ϕ = (−LB)−1f =
1
kλ1 f satisfies
k
X
j=1
∥∇ejϕ∥L2 = k ·
√λ1
kλ1
∥f∥L2 =
1
√λ1
∥f∥L2,
∥∇Bϕ∥L2(ℓ2) =
1
√k λ1
∥f∥L2.
(1)


4D D4 STAR TILINGS, SU(4) DETERMINANT ANOMALY, AND 2-WEINGARTEN BOUNDS
3
Consequently, with khalf := kin −2nfull and next := 8−nfull −khalf, the leading-order ℓ1 Stein per-link
sensitivity (in units of sddiﬀ/√λ1, where sddiﬀ:=
√
2N c2
F is the L2(Haar) norm of a single-pair
derivative of the leading Color-0 Hamiltonian H(2)
B (u) = −P
e0 2Nc2
F
P
a<b Re Tr(S†
aSb))
Sℓ1(B) :=
1
|B|
X
e0∈I0

7khalf(e0) + 2next(e0)
 nfull(e0) + khalf(e0)

obeys the exact contraction ladder
Sℓ1(B1) = 168,
Sℓ1(B2) = 148 = 37
42 · 168,
Sℓ1(B⋆
4) = 130 = 65
84 · 168,
Sℓ1(B16) = 84 = 1
2 · 168,
(2)
where B⋆
4 is any of the 12 optimal 2-staple blocks inside Star(e0) (histogram {(1, 0) : 8, (2, 0) :
8, (4, 2) : 2}), boosting the leading-order cF contraction threshold by
p
42/37,
p
84/65, and
√
2,
respectively.
Proof. Part (a). By Weyl-group transitivity on D4, take y1 = {0, r1} with r1 = (1, 0, 1, 0) ∈Φ1. The 8
Color-0 edges e0 forming a triangle with y1 are the 4 edges at 0 along r0 ∈Φ0 with r0 · r1 = +1 (namely
(1, ±1, 0, 0) and (0, 0, 1, ±1)) together with the 4 edges at r1 along −r0 with (−r0)·(−r1) = +1. Each such e0
has 8 staples in Star(e0), of which one contains y1 and its partner y2 = {r0, r1} ∈I2 (or {0, r1 −r0}). Direct
enumeration of the 8×15 = 120 non-y1 link slots across these 8 stars yields 8 links in I1 occurring once (0, 1)
and 24 occurring twice (0, 2) (8+48 = 56), and in I2, 32 links occurring once (0, 1) and 8 vertex-incident links
occurring 4 times—once as y1’s same-staple partner and three times in distinct staples (1, 3) (32 + 32 = 64),
for 72 distinct neighbors in total.
Part (b). For (i), pairing d1 ∈{4, 5, 6, 7} with d2 = d1 + 4 ∈{8, 9, 10, 11} maps (1, 0, ±1, 0) ↔(1, 0, 0, ±1)
and (0, 1, 0, ±1) ↔(0, 1, ±1, 0); in every pair, r1 ·r2 = +1, so r1 −r2 ∈Φ0 closes a unique shared same-staple
triangle, and the pair shares 3 additional Color-0 stars in distinct staples. Because each vertex v has a unique
outgoing edge in every direction, B2 is a bijection between I1 and I2 partitioning 100% of Y .
For (ii), every Color-0 root r0 ∈Φ0 has r0,0 + r0,1 ∈{0, ±2}, so both endpoints of every e0 ∈I0 lie in
the same class (V+ or V−). Conversely, every root r ∈Φ1 ∪Φ2 has exactly one nonzero coordinate in {0, 1}
and one in {2, 3}, so r0 + r1 ≡1 (mod 2) and every link y ∈Y connects a unique endpoint v+ ∈V+ to a
unique endpoint v−∈V−. Fix any r0 ∈Φ0. At v+ ∈V+, exactly two r0-edges lie in V+: e+ = {v+, v+ + r0}
and e−= {v+ −r0, v+}. Because the displacement r = v−−v+ ∈±(Φ1 ∪Φ2) satisfies r · r0 ∈{±1} (never
0), we have ∥r −r0∥2 = 2 (hence y ∈Star(e+) and y /∈Star(e−)) if r · r0 = +1, and ∥r + r0∥2 = 2 (hence
y ∈Star(e−) and y /∈Star(e+)) if r · r0 = −1. Every y ∈Y thus belongs to exactly one star in B16(r0).
Exhaustive root-shell enumeration of B16 = Star(e0) gives 1 star with (16, 8), 12 with (4, 2), 12 with (4, 0),
and 16 with (1, 0) (16 + 48 + 48 + 16 = 128 = 16 × 8).
Part (c). Because f(u) = 2 Re Tr(W †uσ1
e1 · · · uσk
ek ) is a linear combination of matrix coeﬀicients of the
fundamental representation in each variable uej independently, (−∆ej)f = λ1f for every j = 1, . . . , k and
(−∆e)f = 0 for e /∈{e1, . . . , ek}.
Hence (−LB)f = (kλ1)f, ϕ =
1
kλ1 f, and by integration by parts
∥∇ejϕ∥2
L2 =
1
(kλ1)2 ⟨f, (−∆ej)f⟩=
1
k2λ1 ∥f∥2
L2.
Summing ∥∇ejϕ∥L2 over j = 1, . . . , k yields (1).
In the
leading-order Color-0 star Hamiltonian on B, each star e0 with nfull full staples, khalf half-staples, and next
purely external staples contributes 7 interacting staple pairs for each of the khalf external partners in half-
staples and (nfull + khalf) interacting pairs for each of the 2next external links in purely external staples; by
(1), each interacting pair contributes weight 1 (in units of sddiﬀ/√λ1) independently of whether it involves
1, 2, or 3 internal links. Summing over the exact histograms gives 8·21 = 168 (k = 1), (8·21+3·38+1·14)/2 =
296/2 = 148 (k = 2), and (16 · 21 + 12 · 60 + 12 · 24)/16 = 1344/16 = 84 (k = 16). Inside Star(e0), the
8 triangle apices form the vertices of a 3-cube Q3 relative to e0, so the
 8
2

= 28 staple pairs partition
into 12 edge-adjacent pairs (sharing 2 stars at (4, 2), giving (8 · 21 + 8 · 38 + 2 · 24)/4 = 520/4 = 130), 12
face-diagonal pairs (histogram {(1, 0) : 12, (2, 0) : 8, (4, 2) : 1}, giving 580/4 = 145), and 4 body-diagonal
pairs ({(1, 0) : 16, (2, 0) : 6, (4, 2) : 1}, giving 588/4 = 147), proving optimality of B⋆
4 with Sℓ1(B⋆
4) = 130
and (2).
□


4
LLUIS ERIKSSON
Table 1. Certified Q/140-digit brackets for Theorem 2.1. All pairwise overlaps, B2, B16(r0),
and the ℓ1 Stein ladder are exhaustively verified over exact integers on both L = 4 (128
vertices, 1536 edges, 4096 triangles) and L = 6 (648 vertices, 7776 edges, 20736 triangles)
4D D4 tori.
Row Certified Quantity
Exact Formula / Witness Certified Bracket
1
Distinct G1 Color-0 star neighbors of y1 ∈I1
8 + 24 + 32 + 8 = 72
[72.00000000, 72.00000000]
2
Single-link (k = 1) leading ℓ1 Stein sensitivity
8 · 7 + 112 · 1 = 168
[168.00000000, 168.00000000]
3
Matched 2-link block (k = 2) per-link ℓ1 sensitivity
296/2 = 148 ( 37
42 · 168)
[148.00000000, 148.00000000]
4
Matched 2-link block (k = 2) leading cF boost
√
168/148 =
√
42/37
[1.06542720, 1.06542721]
5
Optimal 4-link (2-staple) block per-link ℓ1 sensitivity
520/4 = 130 ( 65
84 · 168)
[130.00000000, 130.00000000]
6
Optimal 4-link (2-staple) block leading cF boost
√
168/130 =
√
84/65
[1.13679712, 1.13679713]
7
Bipartite 16-link star block (k = 16) per-link sensitivity 1344/16 = 84 ( 1
2 · 168)
[84.00000000, 84.00000000]
8
Bipartite 16-link star block leading cF boost
√
168/84 =
√
2
[1.41421356, 1.41421357]
3. Exact All-SU(N) Two-Block Courant–Fischer Constants and the N = 4 Determinant
Anomaly
In two-block Courant–Fischer spectral-gap bounds on SU(N) (N ≥3) for single-link Schrödinger operators
−∆HS + Veﬀwith fundamental potential V1(U) := 2 Re Tr(C†U) (C ∈MN(C)), the Rayleigh–Ritz Schur
complement on the fundamental eigenspace H1 := {2 Re Tr(A†U) : A ∈MN(C)} (with ∥ψ1∥2
L2(SU(N)) =
2
N ∥A∥2
HS) is governed by three universal Haar constants: the worst-case diagonal coupling δ⋆
diag(N), the
fourth-moment kurtosis C4
4(N)⋆, and the worst-case off-diagonal block norm β⋆
oﬀ(N).
We determine all
three exactly for every N ≥3.
Theorem 3.1 (Exact All-SU(N) Two-Block Spectral Constants and the N = 4 Determinant-Channel
Anomaly). Let N ≥3, C ∈MN(C) with ∥C∥HS > 0, V1(U) := 2 Re Tr(C†U), and ψ1(U) := 2 Re Tr(A†U) ∈
H1 normalized to ∥ψ1∥L2(SU(N)) = 1 (equivalently ∥A∥2
HS = N
2 ).
(a) (Exact diagonal coupling dichotomy.)
δ⋆
diag(N) :=
sup
∥C∥HS=1, ∥ψ1∥2=1
⟨ψ1, V1ψ1⟩
 =



1
√
3,
N = 3,
0,
all N ≥4,
(3)
so |⟨ψ1, V1ψ1⟩| ≤δ⋆
diag(N)∥C∥HS for every C ∈MN(C), with equality at N = 3 iff A = eiϕ
√
2 U0 and
C = ±∥C∥HS e−2iϕ
√
3 U0 for some U0 ∈SU(3) and ϕ ∈R.
(b) (Exact fourth-moment kurtosis and N = 4 determinant jump.)
C4
4(N)⋆:=
sup
∥ψ1∥2=1
ESU(N)

ψ4
1

=



7
2,
N = 4,
3,
all N ≥3, N̸ = 4.
(4)
For N̸ = 4, E[ψ4
1] = 3 −
12
N(N 2−1)∥A†A −1
2IN∥2
HS; for N = 4, E[ψ4
1] = 3 −1
5∥A†A −1
2I4∥2
HS +
2ℜdet(A) ≤7
2, with simultaneous equality at A =
1
√
2U0 (U0 ∈SU(4)).
(c) (Exact off-diagonal two-block variance and +25% N = 4 determinant-channel anomaly.)
β⋆
oﬀ(N)2 :=
sup
∥C∥HS=1, ∥ψ1∥2=1
VarSU(N)
 V1ψ1

=





5
4,
N = 4,
4
N ,
all N ≥3, N̸ = 4.
(5)


4D D4 STAR TILINGS, SU(4) DETERMINANT ANOMALY, AND 2-WEINGARTEN BOUNDS
5
With z := Tr(C†A) and H := 1
2(C†A + A†C), the (2, 2) Weingarten part satisfies the exact sum-of-
squares defect identity
Var(2,2)(V1ψ1) =
4
N −4(N 2 −2)
N 2(N 2 −1)
N
2 −(ℜz)2

−
4(Im z)2
N 2(N 2 −1)
−
4
N(N 2 −1)
CA† −¯z
N IN

2
HS + 2
H −ℜz
N IN

2
HS

≤
4
N ,
(6)
while at N = 4 the unique one-dimensional (4, 0)+(0, 4) determinant channel adds 1
3ℜ([t2] det(tC† +
A†)) ≤1
4 via the unitary Hodge star ⋆: ∧2C4 →∧2C4, with exact simultaneous equality 4
4 + 1
4 = 5
4
at A =
1
√
2U0, C = ± 1
2U0 (U0 ∈SU(4)).
Proof. Part (a). Expanding V1ψ2
1 produces monomials of bidegrees (3, 0), (2, 1), (1, 2), (0, 3) in (U, ¯U). Un-
der center rotations U 7→e2πi/NU, (2, 1) and (1, 2) acquire phase e±2πi/N̸ = 1 and vanish for all N ≥
3; (3, 0) and (0, 3) acquire phase e±6πi/N and therefore vanish identically for all N ≥4.
At N = 3,
R
SU(3) Ui1j1Ui2j2Ui3j3 dU =
1
6εi1i2i3εj1j2j3.
By SVD A = eiϕV ΣW † with V, W ∈SU(3), ϕ ∈R, and
Σ = diag(a1, a2, a3) (ak ≥0, P a2
k =
3
2), left/right SU(3) invariance replaces C by ˜C := e2iϕV †CW
(preserving ∥˜C∥HS = ∥C∥HS) and yields
⟨ψ1, V1ψ1⟩
 = 2
3
ℜ( ¯˜C11a2a3 + ¯˜C22a3a1 + ¯˜C33a1a2)
 ≤2
3∥C∥HS
q
a2
2a2
3 + a2
3a2
1 + a2
1a2
2.
By Maclaurin’s inequality a2
2a2
3 + a2
3a2
1 + a2
1a2
2 ≤1
3(a2
1 + a2
2 + a2
3)2 = 3
4 (equality iff a1 = a2 = a3 =
1
√
2),
we obtain |⟨ψ1, V1ψ1⟩| ≤
1
√
3∥C∥HS, with equality iff Σ =
1
√
2I3 and ˜C = ± ∥C∥HS
√
3 I3, i.e., A = eiϕ
√
2 U0 and
C = ±∥C∥HS e−2iϕ
√
3 U0 (U0 := V W † ∈SU(3), ϕ ∈R), proving (3).
Part (b). Expanding ψ4
1 yields 6| Tr(A†U)|4 (bidegree (2, 2)) plus 2ℜ[Tr(A†U)4] (bidegrees (4, 0) + (0, 4)),
plus vanishing (3, 1) + (1, 3) terms. By the exact 2-Weingarten formula Wg2(id) =
1
N 2−1, Wg2((12)) =
−
1
N(N 2−1) [2]:
6
Z
SU(N)
| Tr(A†U)|4 dU =
12
N 2 −1

∥A∥4
HS −1
N Tr
 (A†A)2
= 3 −
12
N(N 2 −1)
A†A −1
2IN

2
HS ≤3,
using ∥A†A −1
2IN∥2
HS = Tr((A†A)2) −N
4 . For N̸ = 4, (4, 0) and (0, 4) vanish by ZN center invariance,
proving C4
4(N)⋆= 3. At N = 4,
R
SU(4) Ui1j1 · · · Ui4j4 dU =
1
24εi1···i4εj1···j4 gives 2ℜ
R
SU(4) Tr(A†U)4 dU =
2ℜdet(A†) = 2ℜdet(A). By AM–GM on singular values {τk}4
k=1 (P τ 2
k = 2), | det A| = τ1τ2τ3τ4 ≤( 2
4)2 = 1
4,
so 2ℜdet(A) ≤1
2 and E[ψ4
1] ≤3 + 1
2 = 7
2, attained simultaneously at A =
1
√
2U0 (U0 ∈SU(4)).
Part (c). Normalize ∥C∥HS = 1 and ∥A∥2
HS = N
2 . Note E[V1ψ1] =
2
N ℜz with z = Tr(C†A). The (2, 2)
contribution to E[V 2
1 ψ2
1] is 4I22(C, A, C, A) + 2ℜI22(C, C, A, A), where
I22(M1, M2, N1, N2) :=
Z
SU(N)
Tr(M †
1U) Tr(M †
2U) Tr(U †N1) Tr(U †N2) dU.
By 2-Weingarten index contraction:
4I22(C, A, C, A) =
4
N 2 −1
N
2 + |z|2 −1
N
 ∥CA†∥2
HS + ∥C†A∥2
HS

,
2ℜI22(C, C, A, A) =
4
N 2 −1

ℜ(z2) −1
N ℜTr
 (C†A)2
.
Using |z|2 + ℜ(z2) = 2(ℜz)2 and ∥C†A∥2
HS + ℜTr((C†A)2) = 2∥H∥2
HS (where H = 1
2(C†A + A†C), Tr H =
ℜz), subtracting ( 2
N ℜz)2, and decomposing ∥CA†∥2
HS = ∥CA† −
¯z
N IN∥2
HS + |z|2
N
(since Tr(CA†) = ¯z) and
∥H∥2
HS = ∥H −ℜz
N IN∥2
HS + (ℜz)2
N
yields (6) identically (as
2N
N 2−1 +
4(N 2−2)
N 2(N 2−1)
N
2 = 4(N 2−1)
N(N 2−1) = 4
N ). For N̸ = 4,
(4, 0) + (0, 4) vanishes, proving β⋆
oﬀ(N)2 = 4
N .
At N = 4, the (4, 0) + (0, 4) contribution is e40 = 2ℜ
R
SU(4) Tr(C†U)2 Tr(A†U)2 dU. Expanding via
1
24εε
yields e40 = 1
3ℜ([t2] det(tC† + A†)). On End(∧2C4) with ⟨X, Y ⟩HS = Tr(X†Y ), Laplace expansion of the
4 × 4 determinant gives the exact identity [t2] det(tC† + A†) = ⟨⋆(∧2C⊤)⋆, ∧2A†⟩HS, where the Hodge star


6
LLUIS ERIKSSON
Table 2. Certified Q/140-digit brackets for Theorem 3.1.
Every sum-of-squares defect
identity is verified over exact rationals for N ∈{3, 4, 5, 6, 7} and independently cross-checked
on non-identity matrices in pytest.
Row Certified Quantity
Exact Formula / Witness Certified Bracket
1
SU(3) diagonal coupling δ⋆
diag(3)
1/
√
3 (0 for all N ≥4)
[0.57735026, 0.57735027]
2
All-N (N ≥3, N̸ = 4) 4th-moment kurtosis C4
4(N)⋆
3 (at A =
1
√
2 IN)
[3.00000000, 3.00000000]
3
SU(4) 4th-moment kurtosis C4
4(4)⋆(det channel)
3 + 1
2 = 7/2
[3.50000000, 3.50000000]
4
SU(3) off-diagonal variance β⋆
oﬀ(3)2
4/3
[1.33333333, 1.33333334]
5
SU(4) off-diagonal variance β⋆
oﬀ(4)2 (det channel)
1 + 1
4 = 5/4
[1.25000000, 1.25000000]
6
SU(5) off-diagonal variance β⋆
oﬀ(5)2
4/5
[0.80000000, 0.80000000]
7
SU(6) off-diagonal variance β⋆
oﬀ(6)2
4/6 = 2/3
[0.66666666, 0.66666667]
8
Relative N = 4 determinant-channel jump ( 5
4 −1)/1 1/4 (+25% anomaly)
[0.25000000, 0.25000000]
⋆: ∧2C4 →∧2C4 is unitary and X 7→⋆X⊤⋆preserves ∥·∥HS. By Cauchy–Schwarz and 4-variable Maclaurin’s
inequality e2(x) ≤3
8e1(x)2 on singular values {σk}4
k=1 (P σ2
k = 1) and {τk}4
k=1 (P τ 2
k = 2),
|e40| ≤1
3∥∧2 C∥HS ∥∧2 A†∥HS ≤1
3
r
3
8 · 3
2 = 1
4.
Summing Var(2,2) ≤1 and e40 ≤1
4 gives VarSU(4)(V1ψ1) ≤5
4, with simultaneous equality at A =
1
√
2U0,
C = ± 1
2U0 (U0 ∈SU(4)).
□
4. Universal All-s 2-Weingarten Lower Bound, m6-Cancellation, and B1+3 Norm Bounds
Let S1, . . . , Ss ∈SU(N) (s ≥4, N ≥3) be s unitary background staples in a decimated star (s = 7
on 4D D4; s = 5 on 4D Z4), with fundamental character coeﬀicient cF ∈(0, 1), fundamental perturbation
δF (W) := 2NcF Re Tr(W), sum M := Ps
j=1 Sj, normalized squared norm m2 :=
1
N ∥M∥2
HS ∈[0, s2], real
Gram matrix Gjk = ajk :=
1
N Re Tr(S†
jSk) (ajj = 1), row sums xj := (G1s)j =
1
N Re Tr(S†
jM) (Ps
j=1 xj =
m2), and weighted sum W := Ps
j=1 xjSj. In the character expansion of the s-staple background partition
function Zbg :=
R
SU(N)
Qs
j=1(1 + δF (USj) + δrem(USj)) dU, the pure-fundamental r = 4 double-trace (DT)
2-Weingarten integral of any four matrices A1, . . . , A4 ∈MN(C) is
IDT(A1, A2, A3, A4) := 4N 4c4
F
N 2 −1
 ℜ⟨A1, A2⟩ℜ⟨A3, A4⟩+ ℜ⟨A1, A3⟩ℜ⟨A2, A4⟩+ ℜ⟨A1, A4⟩ℜ⟨A2, A3⟩

,
so summing over 1 ≤i < j < k < l ≤s gives Z(4,F )
bg,DT = 4N 6c4
F
N 2−1 Qs(a), where
Qs(a) :=
X
1≤i<j<k<l≤s
 aijakl + aikajl + ailajk

.
(7)
In an 8-staple Color-0 star on D4 with active staple uS1 (S1 = IN w.l.o.g. by absorbing S1 into u) and 7
background staples relabeled S2, . . . , S8 (M7 := P8
j=2 Sj), the r = 2 fundamental coupling is Z(2,F )
1,F
(u) :=
P8
j=2
R
δF (Uu)δF (USj) dU = 2 Re Tr(u†[Nc2
F M7]), while combining r = 2 and r = 4 DT yields the coupling
matrix B1+3 := Nc2
F (αM7 −βW7).
Theorem 4.1 (Universal All-s 2-Weingarten Bound, (N 2 −1)× m6-Cancellation, and B1+3 Bounds). For
every s ≥4 and N ≥3:
(a) (Universal all-s spectral-Gram 2-Weingarten lower bound.) For all unitary S1, . . . , Ss ∈SU(N),
Qs(a) ≥Qlo
s (m2) := cs(m2 −s)2 −(s −2)m2 + s
2
,
cs := s2 −s + 2
8s(s −1) ,
(8)
with exact equality Qlo
s (s2) = 3
 s
4

at aligned staples S1 = · · · = Ss (m2 = s2).
For 4D D4
(s = 7), c7 = 11
84, Qlo
7 (49) = 105, and Qlo
7 attains its unique global minimum −1449
44
(certified in
[−32.93181819, −32.93181818]) at m2
∗= 182
11 , sharpening the naive triangle floor −105 by the exact
factor 220
69 . For 4D Z4 (s = 5), c5 = 11
80 and Qlo
5 (25) = 15.


4D D4 STAR TILINGS, SU(4) DETERMINANT ANOMALY, AND 2-WEINGARTEN BOUNDS
7
(b) (Exact (N 2 −1)× m6-cancellation operator and Pythagorean orthogonality.) Partition the 7 back-
ground staples {S2, . . . , S8} into one differentiated staple S2 (S′
2 := S2X, X ∈su(N), ∥X∥HS = 1)
and 6 spectators S3, . . . , S8 (M6 := P8
k=3 Sk, m2
6 :=
1
N ∥M6∥2
HS ∈[0, 36]), with y2 := ∂X,S2Z(2,F )
bg
=
2Nc2
F ℜ⟨S′
2, M6⟩.
Then the combined r = 2, r = 4 DT, and leading quotient-subtraction part of
∂X,S2(Z1,F /Zbg)(u) equals 2 Re Tr(u†Vmain) with
Vmain = Nc2
F

Mop(S′
2) −y2
Z2
bg
S2

,
where the real-linear operator Mop on MN(C) is
Mop = Ac I −Bc

T6 −1
6M6 ⊗R M6

+

2Nc2
F Dc −Bc
6

(M6 ⊗R M6),
(9)
with T6(V ) := P8
k=3 ℜ⟨Sk, V ⟩Sk, Ac := 1+N 4c2
F (m2
6−6)/(N 2−1)
Zbg
, Bc :=
2N 3c2
F
(N 2−1)Zbg , and
Dc(Zbg) :=
N 2
N 2−1Zbg −1
Z2
bg
=⇒
Dc(1) =
1
N 2 −1,
(10)
collapsing the leading O(m2
6) rank-1 coeﬀicient at Zbg = 1 by (N 2 −1)× ( 1
8 at SU(3),
1
15 at SU(4),
1
24
at SU(5),
1
48 at SU(7)). Moreover, T6 obeys the exact operator sandwich 1
6(M6 ⊗R M6) ⪯T6 ⪯6N I,
and ℜ⟨S′
2, S2⟩= Re Tr(X) = 0 yields exact Pythagorean orthogonality between AcS′
2 and −y2
Z2
bg S2.
(c) (Exact B1+3 Hilbert–Schmidt and operator-norm bounds.) For M = Ps
j=1 Sj, W = Ps
j=1 xjSj,
and any scalars α, β ≥0:
∥αM −βW∥2
HS ≤N

α2m2 −2αβ −sβ2
s
m4

whenever 2α ≥sβ, (11)
∥αM −βW∥op =
sup
∥X∥HS=1
∥(αM −βW)X†∥HS ≤sα −βm2
whenever α ≥βm.
(12)
Proof. Part (a). Set P2 := P
1≤j<k≤s ajk = m2−s
2
and rj := P
k̸=j ajk = xj −1. Expanding P 2
2 into identical
pairs, pairs sharing one index, and disjoint pairs gives the exact combinatorial identity
2Qs(a) = P 2
2 +
X
1≤j<k≤s
a2
jk −
s
X
j=1
r2
j.
By Cauchy–Schwarz over the
 s
2

unordered pairs, P
j<k a2
jk ≥
2
s(s−1)P 2
2 , so 1
2(P 2
2 +P
j<k a2
jk) ≥s2−s+2
8s(s−1)(m2−
s)2 = cs(m2 −s)2. For the row-sum term, because G = (ajk) is real symmetric positive semidefinite (G ⪰0)
with Tr(G) = s, every eigenvalue of G lies in [0, s], hence G2 ⪯sG. Consequently,
s
X
j=1
x2
j = 1⊤
s G21s ≤s 1⊤
s G1s = sm2,
and therefore Ps
j=1 r2
j = Ps
j=1(xj −1)2 = Ps
j=1 x2
j −2m2 + s ≤(s −2)m2 + s. Dividing by 2 yields
(8). At m2 = s2, direct simplification gives css2(s −1)2 −(s−2)s2+s
2
= s(s−1)(s−2)(s−3)
8
= 3
 s
4

. At s = 7,
c7 =
44
336 = 11
84, the vertex m2
∗= 7+
5
4c7 = 182
11 yields Qlo
7 ( 182
11 ) = 11
84( 105
11 )2 −987
22 = −1449
44 , and 105/ 1449
44 = 220
69 .
Part (b). Writing ∂X,S2(Z1,F /Zbg)(u) = 2 Re Tr(u†Vmain) and factoring out Nc2
F , the three contribu-
tions to Vmain/(Nc2
F ) are: (i) from Z(2,F )
1,F
/Zbg:
1
Zbg S′
2; (ii) from
1
Zbg
P
3≤k<l≤8 IDT(u, S′
2, Sk, Sl) (using
P
3≤k<l≤8 ℜ⟨Sk, Sl⟩= N
2 (m2
6 −6) and P
3≤k̸=l≤8 ℜ⟨S′
2, Sl⟩Sk = (M6 ⊗R M6 −T6)(S′
2)):
N 4c2
F
(N 2−1)Zbg (m2
6 −
6)S′
2 +
2N 3c2
F
(N 2−1)Zbg (M6 ⊗R M6 −T6)(S′
2); (iii) from the quotient subtraction −y2
Z2
bg Z(2,F )
1,F
(with M7 = S2 + M6
and y2M6 = 2Nc2
F (M6 ⊗R M6)(S′
2)): −2Nc2
F
Z2
bg (M6 ⊗R M6)(S′
2) −
y2
Z2
bg S2. Combining the S′
2 coeﬀicients gives
Ac, the −T6 coeﬀicient is −Bc, and adding the two (M6 ⊗R M6) coeﬀicients yields 2Nc2
F (
N 2
(N 2−1)Zbg −
1
Z2
bg ) =
2Nc2
F Dc(Zbg); adding and subtracting Bc
6 (M6⊗RM6) proves (9)–(10). For any V ∈MN(C), Cauchy–Schwarz
gives (ℜ⟨M6, V ⟩)2 = (P8
k=3 ℜ⟨Sk, V ⟩)2 ≤6 P8
k=3(ℜ⟨Sk, V ⟩)2 = 6ℜ⟨V, T6(V )⟩, proving 1
6(M6 ⊗R M6) ⪯T6,


8
LLUIS ERIKSSON
Table 3. Certified Q/140-digit brackets for Theorem 4.1.
Exact alignment equality
Qlo
s (s2) = 3
 s
4

is verified over Q for all s ∈{4, . . . , 12}, and Qlo
7 (u) ≥−1449
44
is addi-
tionally checked across 540 rational grid points in pytest.
Row Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Universal s = 7 (D4 Color-0 bg) coeff. c7
(49 −7 + 2)/(8 · 7 · 6) = 11/84 [0.13095238, 0.13095239]
2
Universal s = 5 (Z4 bg) coeff. c5
(25 −5 + 2)/(8 · 5 · 4) = 11/80 [0.13750000, 0.13750000]
3
Exact s = 7 aligned value Qlo
7 (49)
3
(7
4
)
= 105
[105.00000000, 105.00000000]
4
Exact s = 7 global minimum location m2
∗
7 + 105/11 = 182/11
[16.54545454, 16.54545455]
5
Exact s = 7 global minimum floor Qlo
7 (182/11) −1449/44 (vs. naive −105)
[−32.93181819, −32.93181818]
6
Exact s = 7 floor sharpening ratio
105/(1449/44) = 220/69
[3.18840579, 3.18840580]
7
SU(3) Zbg = 1 residual m6-factor Dc(1)
1/(32 −1) = 1/8
[0.12500000, 0.12500000]
8
SU(4) Zbg = 1 residual m6-factor Dc(1)
1/(42 −1) = 1/15
[0.06666666, 0.06666667]
Sℓ1(Bk)
0
40
80
120
160
168 (1)
k = 1
single
148 ( 37
42 )
k = 2
pair
130 ( 65
84 )
k = 4
2-staple
84 ( 1
2 )
k = 16
Star(e0)
(a) D4 ℓ1 Stein ladder (k = 1..16)
N
β⋆
off(N)2/∥C∥2
HS
0
0.5
1.0
1.5
3
4
5
6
7
8
5/4 (+25%)
(2, 2) SOS: 4/N
N = 4 det: 5/4
(b) SU(N) two-block β⋆
oﬀ(N)2
Figure 1. (a) Exact leading-order ℓ1 Stein per-link sensitivity ladder on 4D D4 (Theo-
rem 2.1(c)), dropping from 168 (k = 1) to 148 (k = 2), 130 (k = 4), and 84 (k = 16, exact
factor-2 reduction via the infinite-volume bipartite Color-0 star tiling B16(r0)). (b) Exact
all-SU(N) off-diagonal two-block variance β⋆
oﬀ(N)2/∥C∥2
HS (Theorem 3.1(c)): the (2, 2) SOS
ceiling 4/N (dashed blue) holds with equality for all N̸ = 4, whereas N = 4 jumps by +25%
to 5
4 (red) via the unique degree-4 det U invariant.
while ∥Sk∥2
HS = N yields T6 ⪯6N I.
Finally, ℜ⟨S′
2, S2⟩= Re Tr(S†
2S2X) = Re Tr(X) = 0 because
X ∈su(N) is skew-Hermitian.
Part (c). Expanding ∥αM −βW∥2
HS = α2Nm2 −2αβN Ps
j=1 x2
j + β2Nx⊤Gx and applying x⊤Gx ≤
λmax(G)∥x∥2
2 ≤s Ps
j=1 x2
j gives ∥αM −βW∥2
HS ≤N(α2m2 −(2αβ −sβ2) Ps
j=1 x2
j); when 2α ≥sβ,
Cauchy–Schwarz Ps
j=1 x2
j ≥
1
s(P xj)2 =
1
sm4 proves (11).
For (12), since |xj| =
1
N | Re Tr(S†
jM)| ≤
1
N ∥Sj∥HS∥M∥HS = m, the hypothesis α ≥βm ensures α −βxj ≥0 for every j. Writing (αM −βW)X† =
Ps
j=1(α −βxj)SjX† and applying the triangle inequality with ∥SjX†∥HS = ∥X∥HS = 1 yields ∥(αM −
βW)X†∥HS ≤Ps
j=1(α −βxj) = sα −βm2, and taking sup∥X∥HS=1 gives ∥αM −βW∥op ≤sα −βm2.
□
5. Verification Artifacts and Honest Scope
All 24 certified rows across Tables 1–3 are archived under ARR-2026-2F0MZMCQMH8WZR05 and verified by three
standalone artifacts:
(1) the ast-audited zero-float Q/140-digit verifier (certify_d4_star_tiling_suN_det_anomaly_2wg.py), exhaustively
enumerating the L = 4 4D D4 torus, verifying B2, B16(r0), and exact rational Weingarten / SOS
identities;
(2) the 4/4 pytest suite (test_d4_star_tiling_suN_det_anomaly_2wg.py), independently replicating the D4 star
hypergraph and tiling on L = 6 (648 vertices, 20736 triangles), verifying the (2, 2) SOS defect identity
on rank-1 matrices, and checking Qlo
7 (u) ≥−1449
44
across 540 rational points; and
(3) D4StarTilingDetAnomaly2WgCerts.lean, a standalone zero-axiom Lean 4.36.0 kernel compiled with zero warn-
ings (-DwarningAsError=true, #print axioms empty).


4D D4 STAR TILINGS, SU(4) DETERMINANT ANOMALY, AND 2-WEINGARTEN BOUNDS
9
Remark 5.1 (Honest scope). Theorems 2.1–4.1 establish exact combinatorial tiling laws, exact Haar spectral
constants, and exact 2-Weingarten algebraic bounds for strong-coupling W1-Dobrushin analysis on 4D D4;
they do not claim a proof of the interacting 4D continuum Yang–Mills mass gap. Specifically, the contraction
ladder (2) gives the leading-order (Haar-background) ℓ1 Stein sensitivity without nonlinear internal block
propagation (I −Cint)−1, and Theorem 4.1 treats double-trace 2-Weingarten terms separately from single-
trace and higher-character remainders.
References
[1] William Celmaster. Gauge theories on the body-centered hypercubic lattice. Physical Review D, 26(10):2955–2963, 1982.
[2] Benoît Collins. Moments and cumulants of polynomial random variables on unitary groups, the Itzykson–Zuber integral,
and free probability. International Mathematics Research Notices, 2003(17):953–982, 2003.
[3] Benoît Collins and Piotr Śniady. Integration with respect to the Haar measure on unitary, orthogonal and symplectic group.
Communications in Mathematical Physics, 264(3):773–795, 2006.
[4] John H. Conway and Neil J. A. Sloane. Sphere Packings, Lattices and Groups. Springer-Verlag, New York, 3rd edition,
1999.
[5] R. L. Dobrushin. Prescribing a system of random variables by conditional distributions. Theory of Probability and Its
Applications, 15(3):458–486, 1970.
[6] R. L. Dobrushin and S. B. Shlosman. Constructive criterion for the uniqueness of Gibbs field. Statistical Physics and
Dynamical Systems (Progress in Physics), 10:347–370, 1985.
[7] Don Weingarten. Asymptotic behavior of group integrals in the limit of infinite rank. Journal of Mathematical Physics,
19(5):999–1001, 1978.
[8] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.

