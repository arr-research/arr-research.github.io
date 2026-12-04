# Exact All-SU(N) Signed-Star Covariant Cubic Cancellation, Six-Pattern Block Classification, and Rhombus Global Optimality Across the Four-Dimensional D_4 O(a^2) Symanzik Simplex

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-7487Z0A3188AJSQG v1  
**Date:** 2026-12-04

## Abstract

We establish an exact, closed-form, all-SU(N) (N >= 2) classification of the flat-vacuum covariant third-derivative tensor D^3 S(I) on the unwrapped infinite four-dimensional D_4 root lattice across the entire two-parameter O(a^2) tree-level Symanzik-improved gauge-action simplex S_{lambda,mu} = (1 - lambda - mu) S_{Sym,Sq} + lambda S_{Sym,Ch} + mu S_{Sym,Rh}. Proving a universal prefix-indicator rank-one Lie-bracket collapse lemma and exhaustively classifying all 664 nonzero (j,k)-blocks across the 78 loops (115 links) in the infinite-D_4 local star of e_0, we show that the 4-tuple (c_tri, c_sq, c_ch, c_rh) takes exactly six sign-canonical patterns with 0 sign flips on Delta_2 and 32 triple-overlap blocks carrying all destructive triangle-chair-rhombus interference. Consequently, the normalized signed-star cubic norm is globally affine across Delta_2: N(lambda, mu) = 30 + 22*lambda - (2/3)*mu with cancellation 4(3*lambda + mu)/(3(15 + 15*lambda + mu)), independently of N >= 2. This proves unique global optimality of D4_Sym_Rhombus (88/3 = 22/9 Wilson, 1/12 cancellation), maximum cancellation of D4_Sym_Chair (2/15 = 13.3333%), zero cancellation of D4_Sym_Square (30 = 5/2 Wilson), and exact zero-two-loop SU(3) norm 3630394249/78125000 (11.4163% cancellation). All 24 rows across Tables 1-3 are certified in zero-float Fraction arithmetic (4/4 pytest) and 5/5 literally zero-axiom Lean 4.36.0 theorems.

---

EXACT ALL-SU(N) SIGNED-STAR COVARIANT CUBIC CANCELLATION,
SIX-PATTERN BLOCK CLASSIFICATION, AND RHOMBUS GLOBAL
OPTIMALITY ACROSS THE FOUR-DIMENSIONAL D4 O(A2) SYMANZIK
SIMPLEX
LLUÍS ERIKSSON
Abstract. We establish an exact, closed-form, all-SU(N) (N ≥2) classification of the flat-vacuum
covariant third-derivative tensor D3S(I) on the unwrapped infinite four-dimensional D4 root lattice
across the entire two-parameter O(a2) tree-level Symanzik-improved gauge-action simplex
Sλ,µ(U) := (1 −λ −µ) SSym,Sq(U) + λ SSym,Ch(U) + µ SSym,Rh(U),
(λ, µ) ∈∆2 := {λ ≥0, µ ≥0, λ + µ ≤1},
spanning the standard three-family 4-loop Symanzik basis of planar 90◦squares (18/site), bent 60◦
chairs (144/site), and planar 60◦/120◦rhombi (48/site) with elementary triangles (32/site). First,
we prove from Lie-algebraic anti-Hermiticity that for every compact gauge group SU(N) (N ≥2)
and every oriented simple m-link loop P containing a reference link e⋆, the diagonal cubic block
∂kH(P )
e⋆,e⋆(I) vanishes identically while every off-diagonal block (j̸ = e⋆, k ∈P) collapses to a single
universal Lie-bracket tensor
2
N cP (j, k) Tr(X⋆[Xj, Xk]) with |cP (j, k)| = 1
4 determined by an exact
prefix indicator. Second, exhaustively classifying all 664 distinct nonzero (j, k)-blocks across the 78
loops (115 links) in the infinite-D4 local star of e⋆reveals that the 4-tuple (ctri, csq, cch, crh) takes
exactly six sign-canonical patterns—with 32 triple-overlap blocks ( 1
4, 0, 3
4, 1
4) carrying all destructive
triangle–chair–rhombus interference and 0 sign flips on ∆2. Consequently, the exact normalized
block-ℓ1 signed-star cubic norm is globally aﬀine across ∆2:
N(λ, µ) = 30 + 22λ −2
3µ,
N(λ, µ)
NWil
= 5
2 + 11
6 λ −1
18µ,
Cancel(λ, µ) =
4(3λ + µ)
3(15 + 15λ + µ),
independently of N ≥2. This proves that D4_Sym_Rhombus (λ, µ) = (0, 1) is the unique global
minimum on ∆2 ( 88
3
=
22
9 × Wilson,
1
12 = 8.3333% cancellation), D4_Sym_Chair (1, 0) achieves
the unique maximum cancellation ( 2
15 = 13.3333%), D4_Sym_Square (0, 0) has identically zero
cancellation (30 =
5
2× Wilson), and evaluating the exact law at the 10-digit rational bench-
mark λ∗
SU(3) = 7485930176/1010 (µ = 0) yields 3630394249
78125000
≈46.4690464 (3.8724205× Wilson) and
11.4163% cancellation. All 24 rows across Tables 1–3 are certified in zero-float fractions.Fraction
arithmetic (4/4 pytest) and backed by 5/5 literally zero-axiom Lean 4.36.0 theorems.
1. Introduction and Scope
In constructive renormalization-group (RG) analyses of four-dimensional non-Abelian lattice
Yang–Mills theory [6, 1], the block-ℓ1 local-star cubic derivative norm
∥D3S(U)∥blk
⋆
:=
X
j,k
∥∂kHe⋆,j(U)∥2,2,2
which bounds the simultaneous (ℓ∞, ℓ∞) →ℓ∞multilinear operator norm of D3S(U) at link e⋆,
enters into Newton–Kantorovich saddle-point stability, background-field covariance, and multi-loop
Date: December 4, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-7487Z0A3188AJSQG v1  [Mathematical Physics]  4 Dec 2026


2
LLUÍS ERIKSSON
effective-action bounds. On the four-dimensional D4 root lattice [2], removing O(a2) tree-level dis-
cretization errors [5, 4] pairs elementary triangles (m = 3) with the three-family 4-link Symanzik ba-
sis: planar 90◦squares (Planar_Square_90), planar 60◦/120◦rhombi (Planar_Rhombus_60_120),
and non-planar 60◦bent chairs (Bent_Chair_2_4).
In [3], exact O(a2) spectral improvement and prefix-indicator collapse were established for single-
orbit pairings on D4. However, multi-loop-improved D4 lattice actions—such as convex mixtures
along the edge between D4_Sym_Square and D4_Sym_Chair designed to cancel two-loop plaque-
tte shifts—combine multiple 4-loop families simultaneously, creating multi-way overlaps among
triangles, squares, rhombi, and bent chairs on the unwrapped infinite-D4 local star of a link e⋆.
Determining whether multi-family interference produces destructive cancellation, constructive am-
plification, or piecewise sign flips across the full two-parameter O(a2) Symanzik simplex ∆2 has
not previously been resolved in closed form.
Remark 1.1 (Scope and Physical Boundaries). All theorems in this work are exact algebraic,
Lie-theoretic, and combinatorial identities at the flat classical vacuum U = I on the unwrapped
infinite four-dimensional D4 root lattice for every compact gauge group SU(N) (N ≥2). They
provide exact tree-level and block-ℓ1 local-star cubic derivative constants (C2 inputs to finite-ball
Newton–Kantorovich and RG estimates) at fixed lattice spacing, and do not by themselves establish
curved-background estimates (U̸ = I), construct a non-perturbative continuum limit (a →0), or
resolve the Clay Millennium Yang–Mills Existence and Mass Gap Problem.
2. All-SU(N) Prefix-Indicator Collapse and Six-Pattern Classification
2.1. Universal All-SU(N) Prefix-Indicator Cubic Tensor Lemma. Let G = SU(N) (N ≥2)
with Lie algebra su(N) = {X ∈CN×N : X† = −X, Tr X = 0}.
Fix a reference lattice link
e⋆:= ((0, 0, 0, 0), 0). For an oriented simple closed m-link lattice loop P = (ℓσ0
0 , ℓσ1
1 , . . . , ℓσm−1
m−1 )
(σr ∈{+1, −1}) containing e⋆at position i0 ∈{0, . . . , m −1} (ℓi0 = e⋆), with holonomy UP :=
Qm−1
r=0 U σr
ℓr and single-loop action SP (U) := 1 −1
N Re Tr(UP ), define the prefix holonomy Pr :=
Q
s<r U σs
ℓs (P0 = I), the edge variation operator Ar(U) := σr AdP use
r
with P use
r
:= Pr+1 if σr = +1
and P use
r
:= Pr if σr = −1, and the left-invariant covariant directional derivative ∂XkF(U) :=
d
dt

t=0F(. . . , UℓketXk, . . . ).
Lemma 2.1 (Universal All-SU(N) Prefix-Indicator Cubic Tensor). For every N ≥2, every oriented
simple m-link loop P = (ℓσ0
0 , . . . , ℓσm−1
m−1 ) with ℓi0 = e⋆, and every pair of positions j, k ∈{0, . . . , m−
1}:
(1) (Diagonal vanishing.) When j = i0, the flat-vacuum third derivative ∂XkH(P)
e⋆,e⋆(I)[X⋆, Y⋆]
vanishes identically for all X⋆, Y⋆, Xk ∈su(N).
(2) (Off-diagonal rank-one bracket collapse.) When j̸ = i0, for every X⋆, Xj, Xk ∈su(N),
∂XkH(P)
e⋆,ℓj(I)[X⋆, Xj] = 2
N cP (ℓj, ℓk) Tr
 X⋆[Xj, Xk]

,
(1)
where the exact scalar prefix coeﬀicient is
cP (ℓj, ℓk) := σi0σjσk
2

1pref(k,j) −1pref(k,i0) −1
2 sgn(j −i0)

∈
n
−1
4, + 1
4
o
,
(2)
with 1pref(k,r) := 1 if k < r or (k = r and σr = +1), and 0 otherwise.
Proof. Under the left-invariant variation Uℓr 7→UℓretXr, conjugating by the prefix holonomy P use
r
pulls the infinitesimal generator to the left of UP :
UP 7−→exp
 tAr(U)(Xr)

UP + O(t2)
(because Pr(UℓretXr)Qr = Pr+1etXrP −1
r+1UP for σr = +1, while Pr(e−tXrU −1
ℓr )Qr = Pre−tXrP −1
r
UP
for σr = −1). Differentiating SP (U) = 1 −1
N Re Tr(UP ) twice (for a < b, differentiating first


EXACT ALL-SU(N) SIGNED-STAR CUBIC CANCELLATION ON THE 4D D4 SYMANZIK SIMPLEX
3
along a and then along b—since Aa(U) is independent of Uℓb—and applying cyclicity of trace
Tr(Aa(Xa)Ab(Xb)UP ) = Tr(UP Aa(Xa)Ab(Xb))) yields the exact covariant Hessian blocks
H(P)
a,b (U)[Xa, Xb] = −1
N Re Tr
 UP Aa(Xa)Ab(Xb)

(a < b),
H(P)
a,a (U)[X, Y ] = −1
2N Re Tr
 UP {Aa(X), Aa(Y )}

.
For (1), differentiating H(P)
a,a at U = I along Uℓk 7→etXk produces −σk
2N Re Tr(Xk{X, Y }) plus a
commutator term proportional to Re Tr([Xk, {X, Y }]). Because {X, Y } is Hermitian while Xk is
anti-Hermitian, (Xk{X, Y })† = −{X, Y }Xk, so Re Tr(Xk{X, Y }) = 0, and Tr([Xk, {X, Y }]) = 0
by cyclicity.
For (2), first assume i0 < j. At U = I, we have ˙UP (0) = σkXk, Ar(I) = σrid, and ˙Ar(0)(Xr) =
σrσk1pref(k,r)[Xk, Xr]. Differentiating H(P)
i0,j gives
∂XkH(P)
i0,j (I)[X⋆, Xj] = −σi0σjσk
N
Re Tr

XkX⋆Xj + 1pref(k,i0)[Xk, X⋆]Xj + 1pref(k,j)X⋆[Xk, Xj]

.
For any anti-Hermitian X⋆, Xj, Xk ∈su(N), (XkX⋆Xj)† = −XjX⋆Xk, hence Re Tr(XkX⋆Xj) =
1
2 Tr(X⋆[Xj, Xk]). Moreover, [Xk, X⋆] ∈su(N) implies Tr([Xk, X⋆]Xj) ∈R equals Tr(X⋆[Xj, Xk]),
and Tr(X⋆[Xk, Xj]) = −Tr(X⋆[Xj, Xk]). Substituting all three identities yields
∂XkH(P)
i0,j (I)[X⋆, Xj] = σi0σjσk
N

1pref(k,j) −1pref(k,i0) −1
2

Tr
 X⋆[Xj, Xk]

.
When j < i0, symmetry H(P)
i0,j [X⋆, Xj] = H(P)
j,i0 [Xj, X⋆] and Tr(Xj[X⋆, Xk]) = −Tr(X⋆[Xj, Xk]) flip
the overall sign, changing −1
2 to + 1
2 and confirming (1)–(2). Finally, because i0̸ = j, the integer
difference 1pref(k,j) −1pref(k,i0) takes only values in {0, 1} when i0 < j and {−1, 0} when j < i0;
subtracting 1
2sgn(j −i0) always lands in {−1
2, + 1
2}, so |cP (ℓj, ℓk)| = 1
4 identically.
□
By Lemma 2.1, for any weighted multi-loop gauge action S(U) = P
F wF
P
P∈F SP (U), each
combined cubic block at (e⋆, j, k) is the exact scalar multiple c(j, k) := P
F wFcF(j, k) of the single
universal Lie-bracket tensor
2
N Tr(X⋆[Xj, Xk]). Letting
κN :=
sup
∥X⋆∥=∥Xj∥=∥Xk∥=1
2
N
Tr(X⋆[Xj, Xk])

denote the universal Lie-algebra constant (for any fixed Ad-invariant norm on su(N)), the block-ℓ1
local-star cubic norm factorizes as ∥D3S(I)∥blk
⋆
= κN N(S), where
N(S) :=
X
j,k
c(j, k)
,
U(S) :=
X
F
|wF|
X
P∈F: e⋆∈P
X
j̸=i0, k
cP (ℓj, ℓk)
 =
X
F
|wF| nF(e⋆) mF(mF −1)
4
.
Here U(S) is the unsigned single-loop sum (a single m-link loop has m(m −1) nonzero blocks and
exact norm m(m−1)
4
, equal to 3
2 for m = 3 and 3 for m = 4), and the exact signed-star cancellation
fraction is Cancel(S) := 1 −N(S)/U(S). Both N(S)/NWil and Cancel(S) are strictly independent
of N ≥2.
2.2. The 2-Parameter D4 O(a2) Symanzik Simplex and Six-Pattern Classification. The
D4 root system Φ(D4) = {±ei ± ej : 0 ≤i < j < 4} has 24 roots (12 positive roots). Simple
closed m ≤4 lattice loops up to D4 translation and reversal comprise elementary triangles (m = 3,
32/site) and four 4-link orbits distinguished by diagonal squared lengths: (4, 4), (2, 6), (2, 4), and
the regular-tetrahedron skew 4-cycle (2, 2) (72/site, 24 touching e⋆). Restricting to the standard


4
LLUÍS ERIKSSON
three-family O(a2) Symanzik 4-loop basis (excluding the (2, 2) skew tetrahedral cycle), the four
participating loop families are:
• Tri (m = 3): 32/site, ntri(e⋆) = 8, raw unit norm 8 × 3
2 = 12;
• Planar_Square_90 (m = 4, diagonals (4, 4)): 18/site, nsq(e⋆) = 6, unit norm 6 × 3 = 18;
• Planar_Rhombus_60_120 (m = 4, diagonals (2, 6)): 48/site, nrh(e⋆) = 16, unit norm 16 ×
3 = 48;
• Bent_Chair_2_4 (m = 4, diagonals (2, 4)): 144/site, nch(e⋆) = 48, unit norm 48 × 3 = 144.
Tree-level normalization (F 2
µν matched to Wilson) and O(a2) Symanzik improvement [3] impose
the two exact rational linear constraints
wtri + 3wsq + 12wch + 6wrh = 1,
wtri + 6wsq + 18wch + 12wrh = 0.
(3)
The three pure single-4-loop vertices solving (3) are D4_Sym_Square (2, −1
3, 0, 0), D4_Sym_Chair
(3, 0, −1
6, 0), and D4_Sym_Rhombus (2, 0, 0, −1
6) (verified in Lean thm2). Their convex hull is the
two-parameter O(a2)-improved simplex ∆2 = {(λ, µ) : λ ≥0, µ ≥0, λ + µ ≤1} with weights
wtri(λ, µ) = 2 + λ,
wsq(λ, µ) = −1 −λ −µ
3
,
wch(λ, µ) = −λ
6 ,
wrh(λ, µ) = −µ
6 .
(4)
As a concrete benchmark on the Square–Chair edge µ = 0, we also evaluate the exact rational
law at the 10-digit rational approximation λ∗
SU(3) := 7485930176/1010 = 116967659/156250000
corresponding to the numerical zero-two-loop SU(3) plaquette-shift point (D4_Sym_Zero2Loop).
Theorem 2.2 (Six-Pattern Classification and Global Aﬀine Cancellation Law on ∆2). On the
unwrapped infinite four-dimensional D4 root lattice, the union of all nonzero (j, k) cubic blocks
across the 78 loops (115 distinct links) of Tri, Sq, Ch, and Rh containing e⋆has cardinality exactly
664. Up to global sign reversal ±v, the 4-tuple of family coeﬀicients v(j, k) = (ctri, csq, cch, crh) takes
exactly six distinct values:
Pattern
(ctri, csq, cch, crh)
Count
Signed Value w(λ, µ)·v
Sign on ∆2
Block Contribution
P1
(0, 0, 0, 1
4)
160
−1
24µ
≤0
20
3 µ
P2
(0, 0, 1
4, 0)
384
−1
24λ
≤0
16λ
P3
(0, 1
4, 0, 0)
48
−1
12(1 −λ −µ)
≤0
4 −4λ −4µ
P4
(0, 1
4, 1, 0)
24
−1
12(1 + λ −µ)
≤0
2 + 2λ −2µ
P5
( 1
4, 0, 0, 0)
16
+ 1
4(2 + λ)
> 0
8 + 4λ
P6
( 1
4, 0, 3
4, 1
4)
32
+ 1
24(12 + 3λ −µ)
> 0
16 + 4λ −4
3µ
Because none of the six linear forms changes sign on ∆2, for every (λ, µ) ∈∆2 and every gauge
group SU(N) (N ≥2):
N(λ, µ) = 30 + 22λ −2
3µ,
U(λ, µ) = 30 + 30λ + 2µ,
(5)
N(λ, µ)
NWil
= 5
2 + 11
6 λ −1
18µ,
Cancel(λ, µ) =
4(3λ + µ)
3(15 + 15λ + µ).
(6)
Proof. Exact enumeration of the 78 infinite-D4 star loops via Lemma 2.1 partitions the 664 distinct
nonzero (j, k) blocks into P1–P6 with counts 160 + 384 + 48 + 24 + 16 + 32 = 664 (matching per-
family supports 16+32 = 48 for Tri, 48+24 = 72 for Sq, 160+32 = 192 for Rh, 384+24+32 = 440
for Ch, 648 for the three 4-loop families, and 504 for the 3-family Tri+Sq+Ch union; Lean thm1).
Geometrically, across the 8 triangles touching e⋆, the 8 × 2 = 16 pairs (j, k) with j, k̸ = e⋆, j̸ = k
form the triangle-only Pattern P5, whereas the 8 × 4 = 32 pairs with k ∈{e⋆, j} coincide with
3 identically-signed bent chairs (+ 3
4) and 1 identically-signed rhombus (+ 1
4), forming Pattern P6;
likewise the 6×4 = 24 pairs with k ∈{e⋆, j} on the 6 squares (for 2 of the 3 non-e⋆links per square,
namely the two adjacent 90◦edges) coincide with 4 identically-signed bent chairs (+1), forming
Pattern P4.


EXACT ALL-SU(N) SIGNED-STAR CUBIC CANCELLATION ON THE 4D D4 SYMANZIK SIMPLEX
5
For every (λ, µ) ∈∆2, 1−λ−µ ≥0, 1+λ−µ ≥2λ ≥0, 2+λ ≥2 > 0, and 12+3λ−µ ≥11 > 0,
so every pattern has fixed sign across all of ∆2. Summing |w(λ, µ)·v| weighted by multiplicity gives
N(λ, µ) = (4 + 2 + 8 + 16) + (16 −4 + 2 + 4 + 4)λ +

20
3 −4 −2 −4
3

µ = 30 + 22λ −2
3µ,
while U(λ, µ) = 12(2+λ)+6(1−λ−µ)+24λ+8µ = 30+30λ+2µ (verified in Lean thm3). Taking
N/12 and 1 −N/U = (8λ + 8
3µ)/(30 + 30λ + 2µ) yields (6).
□
Corollary 2.3 (Global Rhombus Optimality, Maximum Chair Cancellation, and Rational Bench-
mark Evaluation). Across the entire two-parameter O(a2) Symanzik simplex ∆2 and every SU(N)
(N ≥2):
(1) (Unique global minimum.) Since ∂λN = +22 > 0 and ∂µN = −2
3 < 0, D4_Sym_Rhombus
(λ, µ) = (0, 1) uniquely minimizes the block-ℓ1 local-star cubic norm on ∆2, attaining
N(0, 1) = 88
3 < 30 = N(0, 0) (22
9 × Wilson, exact cancellation
1
12 = 8.3333%).
(2) (Unique maximum cancellation.) On ∆2, both partial derivatives of (6) are strictly positive:
∂λCancel(λ, µ) =
4(45 −12µ)
3(15 + 15λ + µ)2 =
4(15 −4µ)
(15 + 15λ + µ)2 > 0,
∂µCancel(λ, µ) =
4(15 + 12λ)
3(15 + 15λ + µ)2 =
4(5 + 4λ)
(15 + 15λ + µ)2 > 0,
forcing the global maximum onto the boundary λ+µ = 1. Along that edge, Cancel(λ, 1−λ) =
4(2λ+1)
3(16+14λ) has strictly positive derivative
24
(16+14λ)2 > 0, so D4_Sym_Chair (1, 0) uniquely
maximizes signed cancellation at Cancel(1, 0) =
2
15 = 13.3333% (N = 52 = 13
3 × Wilson),
whereas D4_Sym_Square (0, 0) has zero cancellation (N = 30 = 5
2× Wilson).
(3) (Exact evaluation at a prescribed SU(3) Square–Chair rational benchmark.)
Along the
Square–Chair edge S(λ) = (1 −λ)SSym,Sq + λSSym,Ch (µ = 0), perturbative two-loop SU(3)
plaquette-shift tuning motivates evaluating (5)–(6) at the prescribed 10-digit rational test
point λ∗
SU(3) := 7485930176/1010 = 116967659
156250000 (µ = 0); the two-loop perturbative root determi-
nation itself lies outside our flat-vacuum algebraic scope, while Theorem 2.2 directly certifies
the exact rational norm N(λ∗, 0) = 3630394249
78125000 ≈46.4690464 (
N
NWil = 3630394249
937500000 > 3.872420)
and exact cancellation
467870636
4098264885 ≈11.4163% (Lean thm4–thm5).
Note the geometric mechanism uncovered by Pattern P6: although 24 square–chair overlaps
occur (Pattern P4), wsq ≤0 and wch ≤0 share the same sign, so square–chair overlap is purely con-
structive. Every single unit of destructive signed-star cancellation (8λ + 8
3µ) originates exclusively
from the 32 triple-overlap triangle–chair–rhombus blocks of Pattern P6, where 3 identically-signed
bent chairs (+ 3
4) and 1 identically-signed rhombus (+ 1
4) destructively oppose the positive triangle
core (+ 1
4).
3. Certified Zero-Float Tables and Zero-Axiom Lean 4.36.0 Verification
The standalone zero-float certifier code/certify_ym200.py (AST-audited for 0 float literals,
0 float() calls, and 0 numpy, scipy, or math imports, using pure fractions.Fraction and
outward-rounded mpmath.iv at iv.dps=24, mp.dps=30) independently enumerates the D4 root
system and certifies all 24 rows across Tables 1–3 in 0.56 s (certified_ym200.json, SHA-256
57a2dd4c...66fa; 4/4 pytest checks pass in 2.40 s, including an out-of-table rational simplex
probe at (λ, µ) = (2/7, 3/7)). The zero-import Lean 4.36.0 kernel lean/Core.lean compiles cleanly
under -DwarningAsError=true with 0 sorrys and confirms zero axiom dependence for all five the-
orems (thm1–thm5).


6
LLUÍS ERIKSSON
Table 1. Exact infinite-D4 loop-star geometry, pairwise overlap structure, six-
pattern classification, and universal SU(N) scaling audits (8/8 rows verbatim from
certified_ym200.json). In Rows 2–4, “Action Links” counts the combined action
star |Links(Tri ∪F)| (family-only counts are 19, 49, 77). In Row 5, “/site” (210)
and “∋e⋆” (70) total the three 4-loop families, whereas “Action Links” (115) and
“Blocks/Cnt” (664) report the full 4-family union including the 16 Tri-only P5 blocks
(648 for the 4-loops alone). In Rows 6–8, “Blocks/Cnt” gives the audit cardinality
(6 patterns, 2 constraints, 1 universal |cP | value).
Row Structural Audit Item
/site ∋e⋆Action Links Blocks/Cnt Exact Invariant
Note
1
Triangles (m=3)
32
8
17
48
12 (3/2 per loop)
Exact baseline (0 internal ov.)
2
Planar_Square_90 (m=4)
18
6
35
72
18 (3 per loop)
0 tri–sq ov. (120 comb.)
3
Planar_Rhombus_60_120
48
16
49
192
48 (3 per loop)
32 tri–rh ov. (208 comb.)
4
Bent_Chair_2_4 (m=4)
144
48
77
440
144 (3 per loop)
32 tri–ch ov.; 136 ch–ch
5
Pairwise 4-Loop Overlaps
210
70
115
664
sq–ch:24, rh–ch:32 sq–rh:0; 3-fam union 504
6
Exact Block Sign Patterns 242
78
115
6
affine=True
0 sign-flip patterns on ∆2
7
Tree & O(a2) Identities
242
78
115
2
tree=1, O(a2)=0
Exact ∀(λ, µ) ∈∆2
8
Universal SU(N) Scaling
242
78
115
1
|cP (ℓj, ℓk)| = 1/4
N-independent ∀N ≥2
Table 2. Head-to-head exact all-SU(N) flat-vacuum cubic-norm and cancellation
audit across the five benchmark D4 actions and three simplex test points (8/8 rows
verbatim from certified_ym200.json).
Row Action / Point
Blocks U (exact) N (exact)
N (dec.)
N/NWil Cancel (exact) Cancel % Note
1
D4_Wilson_Tri
48
12
12
12.000000
1
0
0.0000%
O(a2) baseline
2
D4_Sym_Rhombus
208
32
88/3
29.333333
22/9
1/12
8.3333%
Global min on ∆2
3
D4_Sym_Square
120
30
30
30.000000
5/2
0
0.0000%
Zero cancellation
4
Mid Sq–Rh (0, 1
2 )
280
31
89/3
29.666667
89/36
4/93
4.3011%
Sq–Rh midpoint
5
Mid Sq–Ch ( 1
2 , 0)
504
45
41
41.000000
41/12
4/45
8.8889%
Sq–Ch midpoint
6
D4_Sym_Zero2Loop
504
819652977
15625000
3630394249
78125000
46.469046
3.872421
467870636
4098264885
11.4163% Zero 2-loop SU(3)
7
D4_Sym_Chair
456
60
52
52.000000
13/3
2/15
13.3333% Max cancel (2/15)
8
Barycenter ( 1
3 , 1
3 )
664
122/3
334/9
37.111111
167/54
16/183
8.7432%
Interior ∆2
Table 3. Exact two-parameter simplex verification of N(λ, µ) = 30 + 22λ −2
3µ
across all three vertices, three edges, and interior of ∆2 (∆aﬀ:= N −(30+22λ−2
3µ) ≡
0; 8/8 rows verbatim from certified_ym200.json).
Row
λ
µ
Blocks
U
N (exact) Aﬀine Pred. ∆aﬀ
Cancel (exact) Cancel % Location
1
0
0
120
30
30
30
0
0
0.0000%
Vertex: Sym_Sq
2
1/4
0
504
75/2
71/2
71/2
0
4/75
5.3333%
Sq–Ch edge
3
3/4
0
504
105/2
93/2
93/2
0
4/35
11.4286% Sq–Ch edge
4
1
0
456
60
52
52
0
2/15
13.3333% Vertex: Sym_Ch
5
0
1/3
280
92/3
268/9
268/9
0
2/69
2.8986%
Sq–Rh edge
6
0
1
208
32
88/3
88/3
0
1/12
8.3333%
Vertex: Sym_Rh
7
1/2 1/2
616
46
122/3
122/3
0
8/69
11.5942% Ch–Rh midpoint
8
1/4 1/2
664
77/2
211/6
211/6
0
20/231
8.6580%
Interior (1/4, 1/2)


EXACT ALL-SU(N) SIGNED-STAR CUBIC CANCELLATION ON THE 4D D4 SYMANZIK SIMPLEX
7
λ (Chair)
µ (Rhombus)
N =35
N =40
Sym_Sq (30)
Sym_Rh (88/3 min)
Sym_Ch (52)
λ∗
( 1
3 , 1
3 )
s ∈[0, 1]
Cancellation (%)
0.0
0.25
0.50
0.75
1.0
0
5
10
15
Zero2Loop (11.42%)
Sq–Ch (2/15)
Sq–Rh (1/12)
Figure 1. (Left) Two-parameter O(a2) Symanzik simplex ∆2 with aﬀine iso-norm
contours N(λ, µ) = 30 + 22λ −2
3µ, showing global minimum D4_Sym_Rhombus ( 88
3 )
and the rational benchmark λ∗
SU(3). (Right) Smooth exact all-SU(N) signed-star
cancellation fraction along the Square–Chair edge
4s
15(1+s) (solid red, reaching
2
15 =
13.33%) and Square–Rhombus edge
4s
3(15+s) (dashed teal, reaching
1
12 = 8.33%).


8
LLUÍS ERIKSSON
References
1. Tadeusz Balaban, Propagators and renormalization transformations for lattice gauge theories. I, Communications
in Mathematical Physics 95 (1984), no. 1, 17–40.
2. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2957.
3. Lluís Eriksson, Exact O(a2) spectral improvement, all-SU(N) prefix-indicator cubic block collapse, and rhombus
dominance in covariant vs. BCH cubic norms on four-dimensional D4 lattice Yang–Mills theory, AIRR Science,
ARR-2026-5PA01SY71P9MP9GS, 2026.
4. Martin Lüscher and Peter Weisz, On-shell improved lattice gauge theories, Communications in Mathematical
Physics 97 (1985), no. 1–2, 59–77.
5. Kurt Symanzik, Continuum limit and improved action in lattice theories I. Principles and ϕ4 theory, Nuclear
Physics B 226 (1983), no. 1, 187–204.
6. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

