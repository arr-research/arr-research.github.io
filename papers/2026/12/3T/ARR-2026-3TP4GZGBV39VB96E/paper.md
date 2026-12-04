# Zero-Seed Infinite-Volume Gibbs Uniqueness and Exponential Decay for Four-Dimensional O(a^4)-Improved D_4 Lattice Yang-Mills Theory via Exact Universal All-SU(N) V_24 Vertex-Star Haar Cancellation

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-3TP4GZGBV39VB96E v1  
**Date:** 2026-12-04

## Abstract

We construct the minimal 3-orbit strictly planar O(a^4)-improved lattice Yang-Mills action D4_Sym_Oa4 on the four-dimensional D_4 root lattice with exact rational weights (44/15, -2/5, 7/240) on elementary triangles, planar 60/120-degree rhombi, and planar 2x2 equilateral 6-link triangles, and prove a universal all-SU(N) (N >= 2) V_24 vertex-star Haar-invariance contraction law alpha_{V_24} <= ((286/15)c_1 + (849623/1800)c_1^2)/(1 - (91/3)c_1) certifying zero-seed infinite-volume Gibbs uniqueness and exponential decay of correlations at unit spacing a = 1 up to beta = 3007/50000 = 0.06014 for SU(2) (2.970x Bakry-Emery) and beta = 1807/20000 = 0.09035 for SU(3) (1.983x Bakry-Emery), strictly beating the O(a^2)-improved bent-chair action D4_Sym_Chair. All 24 rows across Tables 1-3 are certified in zero-float exact rational and outward-rounded mpmath.iv arithmetic (4/4 pytest) and backed by 5/5 literally zero-axiom Lean 4.36.0 theorems. Because w_rh = -2/5 < 0 violates lattice Osterwalder-Schrader reflection positivity, all results are explicitly scoped to Dobrushin-Shlosman Gibbs uniqueness and exponential decay at a = 1.

---

ZERO-SEED INFINITE-VOLUME GIBBS UNIQUENESS AND EXPONENTIAL
DECAY FOR FOUR-DIMENSIONAL O(a4)-IMPROVED D4 LATTICE
YANG–MILLS THEORY VIA EXACT UNIVERSAL ALL-SU(N) V24
VERTEX-STAR HAAR CANCELLATION
LLUÍS ERIKSSON
Abstract. We construct and rigorously analyze the minimal 3-orbit strictly planar O(a4)-improved
lattice Yang–Mills action D4_Sym_Oa4 on the four-dimensional D4 root lattice,
SO(a4)(U) = β

44
15
∑
△
(1 −P△) −2
5
∑
♢
(1 −P♢) +
7
240
∑
△2×2
(1 −P△2×2)

,
Pℓ:= 1
N Re Tr Uℓ,
combining elementary triangles (32/site), planar 60◦/120◦rhombi (48/site), and planar 2 × 2 equi-
lateral 6-link triangles (32/site; 112 loops/site total). First, exact rational polynomial multiplication
proves simultaneous cancellation of O(a2) and both isotropic and W(F4)-anisotropic O(a4) contin-
uum transverse plane-wave dispersion artifacts (c0 = 1, c2 = 0, c4 = 0 along axis, 2-diagonal, and
3-diagonal directions via an exact 5/4 anisotropy ratio lock across all three orbits). Second, we
prove that all 480 loops touching the 24-link vertex-star block V24(v0) (96 triangles, 192 rhombi,
192 2 × 2 triangles) split strictly as adjacent (2, m −2) pairs, and establish a universal all-SU(N)
(N ≥2) V24 Haar-invariance contraction law
αV24 ≤
286
15 c1 + 849623
1800 c2
1
1 −91
3 c1
,
αV24 < 1 ⇐⇒c1 < cV24
1,crit ≈0.01736252 (+18.87% vs. 1-link).
Combining this with exact Barta–Darboux (SU(2), λ1 ≥3/2) and 3-block Peter–Weyl Schur-
complement (SU(3)) single-link spectral gaps proves zero-seed infinite-volume Gibbs uniqueness and
exponential decay of correlations at unit spacing a = 1 up to β =
3007
50000 = 0.06014 for SU(2) (2.970×
Bakry–Émery) and β =
1807
20000 = 0.09035 for SU(3) (1.983× Bakry–Émery), strictly outperforming
the O(a2)-improved bent-chair action D4_Sym_Chair (β = 0.05714 and 0.08599). Because wrh =
−2
5 < 0 violates lattice Osterwalder–Schrader reflection positivity, all results are explicitly scoped
to Dobrushin–Shlosman Gibbs uniqueness and exponential decay at a = 1.
All 24 rows across
Tables 1–3 are certified in zero-float exact rational and outward-rounded mpmath.iv arithmetic
(4/4 pytest) and backed by 5/5 literally zero-axiom Lean 4.36.0 theorems.
1. Introduction, Main Theorem, and Epistemic Scope
In four-dimensional lattice Yang–Mills theory [7], the body-centered hypercubic (D4) root lat-
tice [1] eliminates O(a2) rotational anisotropy automatically because its Weyl group W(F4) admits
no degree-4 anisotropic polynomial invariant. Extending Symanzik’s improvement program [6, 5]
to O(a4) on D4 requires cancelling not only isotropic O(a2) and O(a4) dispersion terms, but also
the leading W(F4)-anisotropic O(a4) artifact.
At the same time, constructive strong-coupling
Dobrushin–Shlosman uniqueness proofs [2] via vertex-star V24 Haar-invariance cancellation [4] break
down if 6-link loops intersect V24(v0) on non-adjacent edges or in (1, 5)/(3, 3) splits.
We prove that adding planar 2×2 equilateral 6-link triangles to elementary triangles and planar
60◦/120◦rhombi solves both problems simultaneously: (i) all three planar orbits share the exact
O(a4) anisotropy ratio cdiag2
4
/caxis
4
= 5/4, yielding the unique rational weights (wtri, wrh, w2×2) =
( 44
15, −2
5,
7
240) with vanishing O(a2) and O(a4) transverse plane-wave dispersion defects; and (ii)
Date: December 4, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-3TP4GZGBV39VB96E v1  [Mathematical Physics]  4 Dec 2026


2
LLUÍS ERIKSSON
every loop touching V24(v0) splits strictly as an adjacent (2, m −2) pair, yielding a completely self-
contained, universal all-SU(N) (N ≥2) quadratic V24 contraction law that certifies infinite-volume
Gibbs uniqueness and exponential decay up to β = 0.06014 (SU(2)) and β = 0.09035 (SU(3)).
Theorem 1.1 (Zero-Seed O(a4) D4 Gibbs Uniqueness and Exponential Decay). For the 3-orbit
strictly planar action SO(a4) on four-dimensional D4 with weights (wtri, wrh, w2×2) = ( 44
15, −2
5,
7
240):
(1) (Exact O(a4) transverse plane-wave cancellation.)
For transverse abelian plane waves
Aµ(x) = εµeitk·x (k · ε = 0), the continuum dispersion ratio RO(a4)(tk) = c0 + c2(t|k|)2 +
c4(t|k|)4 + O(t6) satisfies c0 = 1, c2 = 0, and c4 = 0 identically along axis k = (1, 0, 0, 0),
2-diagonal k = (1, 0, 1, 0), and 3-diagonal k = (1, 0, 1, 1) (with ε = e2, k · ε = 0; in fact
c4(k) ≡0 for all transverse k by the exact 1 : 26 : 256 planar orbit ratio).
(2) (Certified zero-seed SU(2) and SU(3) Gibbs uniqueness and exponential decay.) At unit
lattice spacing a = 1, the infinite-volume Gibbs measure of SO(a4) is unique and gauge-
invariant correlations decay exponentially with strictly positive rate mDS ≥−1
2 ln αV24 > 0
per D4 line-graph hop for all 0 ≤β ≤
3007
50000 = 0.06014 on SU(2) (2.970× Bakry–Émery
β(2)
BE =
5
247) and all 0 ≤β ≤1807
20000 = 0.09035 on SU(3) (1.983× Bakry–Émery β(3)
BE = 45
988).
Remark 1.2 (Explicit Osterwalder–Schrader Reflection-Positivity and Scope Caveat). Because
SO(a4) carries the negative rhombus weight wrh = −2
5 < 0, it does not satisfy lattice Osterwalder–
Schrader reflection positivity (OS-RP), and Theorem 1.1(1) addresses classical abelian plane-wave
dispersion rather than non-abelian dimension-8 operators or 1-loop radiative corrections. Conse-
quently, Theorem 1.1(2) rigorously establishes infinite-volume Gibbs uniqueness and exponential
decay of correlations (finite correlation length ξ < ∞) in the Dobrushin–Shlosman sense at fixed
a = 1, without claiming a reflection-positive Hilbert-space transfer-matrix gap or a continuum limit
(a →0).
2. Exact O(a4) Rational Dispersion and V24 Pair-Angle Geometry
Let D4 = {x ∈Z4 : P4
µ=1 xµ ∈2Z} with 24 nearest-neighbor roots Φ(D4) = {±eµ ± eν :
1 ≤µ < ν ≤4} (using 1-based indices µ ∈{1, 2, 3, 4}).
For a smooth transverse plane wave
Aµ(x) = εµeitk·x with ε = e2 and k · e2 = 0, the exact line-integral link phase on edge (x, x + r) is
R 1
0 (r · A(x + sr)) ds = r2
P∞
n=0
(it)n
(n+1)!
(k·(x+r))n+1−(k·x)n+1
k·r
(or r2
(it)n
n! (k · x)n if k · r = 0). Summing
around a closed loop ℓproduces Φℓ(t) = P∞
n=1(it)nan(ℓ) with an(ℓ) ∈Q, whence the normalized
continuum dispersion ratio RO(tk) :=
1
4t2|k|2
P
ℓ∈O/site |Φℓ(t)|2 = c0 + c2(t|k|)2 + c4(t|k|)4 + O(t6)
has exact rational coeﬀicients:
c0 =
1
4|k|2
X
ℓ
a2
1,
c2 =
1
4|k|4
X
ℓ
(a2
2 −2a1a3),
c4 =
1
4|k|6
X
ℓ
(a2
3 + 2a1a5 −2a2a4).
Proposition 2.1 (Exact O(a4) Dispersion and V24 Geometry). On four-dimensional D4:
(1) With ε = e2 (k · ε = 0), along k = (1, 0, 0, 0) the three planar orbits yield exact rational
triples (c0, c2, caxis
4
):
Otri :

1, −1
18,
1
720

,
Orh :

6, −2
3,
13
360

,
O2×2 :

16, −32
9 , 16
45

.
Along 2-diagonal k = (1, 0, 1, 0), (c0, c2) are unchanged while cdiag2
4
=
5
4caxis
4
identically
for all three orbits ( 1
576, 13
288, 4
9).
Hence the unique rational solution (wtri, wrh, w2×2) =
( 44
15, −2
5,
7
240) satisfies c0 = 1, c2 = 0, caxis
4
= 0, cdiag2
4
= 0, and cdiag3
4
= 0 (at k = (1, 0, 1, 1))
simultaneously.


ZERO-SEED GIBBS UNIQUENESS FOR 4D O(a4)-IMPROVED D4 YANG–MILLS
3
(2) Let V24(v0) := {e ∈E(D4) : v0 ∈e} (|V24| = 24, uniform 2-covering of E(D4)). Every loop
of D4_Sym_Oa4 touching V24(v0) contains exactly two consecutive links (e1, e2) ⊂V24(v0)
(zero (1, 5), (3, 3), or non-adjacent splits), classifying by outward root dot product r1 · r2 ∈
{+1, −1, −2} (60◦, 120◦, 180◦):
• 96 triangles of split (2, 1) (next = 1), all on 60◦pairs (1 per 60◦pair);
• 192 rhombi of split (2, 2) (next = 2): 96 at 60◦corners and 96 at 120◦corners;
• 192 2 × 2 triangles of split (2, 4) (next = 4): 96 at 60◦corners and 96 at 180◦collinear
midpoints (8 loops per 180◦pair).
(3) The total absolute pair weights We1,e2 := P
ℓ∋e1,e2 |wℓ| and per-link Dobrushin weights are
W60◦= 44
15 + 2
5 +
7
240 = 269
80 ,
W120◦= 2
5,
W180◦= 8 ·
7
240 = 7
30,
(1)
and Wop = Wint = 91
3 , A := Wext
2
= 286
15 , W1lk = Wint + 2A = 1027
15 .
Proof. Part (1) is established by exact polynomial multiplication in code/certify_ym196.py and
verified in cleared-denominator arithmetic in zero-axiom Lean 4.36.0 (thm1). Part (2) holds because
every simple closed cycle passing through v0 enters v0 along one edge of V24(v0) and immediately
exits along an adjacent edge of V24(v0); all three loop families are simple cycles (programmatically
audited on the L = 4 D4 torus), with the 96 unordered 60◦pairs, 96 120◦pairs, and 12 180◦pairs
of V24(v0) receiving the exact counts above. Summing |wℓ| gives (1) (Lean thm2–thm3).
□
3. Universal All-SU(N) V24 Haar-Invariance Contraction Law and Single-Link
Bounds
Equip SU(N) (N ≥2) with the bi-invariant Hilbert–Schmidt metric ⟨X, Y ⟩HS = Tr(X†Y )
(RicHS = N
2 gHS, λHaar
1
= N2−1
N
). Suppose the single-link conditional measure µe(· | U−e) satis-
fies a uniform Poincaré inequality with gap λ(1)
1
> 0 and a unit-weight sensitivity bound
sup
U−e
sup
∥v∥HS=1
SDµe
  β
N Re Tr(UeAv)

q
λ(1)
1
≤c1
(2)
for every Av = V1vV2 (V1, V2 ∈SU(N), v ∈su(N), ∥v∥HS = 1). Then the single-link Dobrushin
matrix obeys Ce,e′ ≤|wℓ|c1 per shared loop ℓ, and the 1-link Dobrushin condition is α1lk = W1lkc1 <
1. Orient all 24 links of V24(v0) outward from v0.
Theorem 3.1 (Universal All-SU(N) V24 Haar-Invariance Contraction Law). For any gauge action
on D4 whose loops touching V24(v0) split strictly as adjacent (2, m −2) pairs with internal weight
Wint and pair weights We1,e2, suppose (2) holds with αint := Wintc1 < 1. Then for every N ≥2,
the V24 Dobrushin–Shlosman Condition CV24 contraction factor satisfies
αV24 := 1
24
X
y /∈V24
CV24(y) ≤A c1 + B c2
1
1 −Wint c1
,
(3)
A := 1
24
X
ℓ∩V24̸=∅
next(ℓ) |wℓ|,
B := 1
24
X
ℓ∩V24̸=∅
next(ℓ) |wℓ|
 Wint −2We1(ℓ),e2(ℓ)

.
In particular, for D4_Sym_Oa4, Wint = 91
3 , A = 286
15 , and B = 849623
1800 , so αV24 < 1 holds universally
for all N ≥2 whenever
849623 c2
1 + 88920 c1 < 1800 ⇐⇒c1 < cV24
1,crit =
√
3506013000 −44460
849623
≈0.01736252,
(4)
beating the 1-link threshold
15
1027 ≈0.01460565 by +18.875%! Whenever αV24 < 1, the infinite-
volume Gibbs measure is unique and correlations decay exponentially at rate mDS ≥−1
2 ln αV24 > 0
per line-graph hop.


4
LLUÍS ERIKSSON
Proof. We generalize the single-link Haar-invariance cancellation method of [4] to arbitrary loop
lengths m ≥3 and multi-loop pair overlaps We1,e2. Fix an external link y /∈V24 and a single
loop ℓ∋y touching V24 on adjacent edges (e1, e2) (summing over all loops ℓ∋y by linearity of
covariance). Let g(U †
e1Ue2) := X(y)
v Hℓ(U †
e1Ue2, ηy) (∥v∥HS = 1) and let f(UV24) satisfy ∥∇ef∥∞≤1
for all e ∈V24. Recall the internal Dobrushin resolvent inequality on V24 (with coordinate Lipschitz
vector L(0)
i
:= ∥∇iF∥∞and internal Dobrushin matrix Ci,j = Wi,jc1, row sums identically αint =
Wintc1 < 1):
CovµV24(F, H)
 ≤
X
i∈V24
 (I −CT )−1L(0)
i
sup ∥∇iH∥HS
λ(1)
1
.
(5)
Decompose CovµV24(f, g) = E[Covµe1(f, g)] + CovµV24(Pe1f, Pe1g), where Pe1h := Eµe1[h | U−e1].
(1) Term 1 (outside the resolvent): By (2) and the single-link Poincaré inequality on µe1,
|E[Covµe1(f, g)]| ≤∥∇e1f∥∞sup SDµe1(g)/
q
λ(1)
1
≤|wℓ| c1.
(2) Term 2 (all 23 remaining links i ∈V24 \ {e1}): Set F = Pe1f and H = Pe1g. Since F is
independent of Ue1, L(0)
e1 = 0 and L(0)
i
≤1 + Ce1,i (i̸ = e1), i.e. L(0) ≤1 −(I −CT )ee1,
whence ((I −CT )−1L(0))i ≤(1 −Wintc1)−1 for all i ∈V24 \ {e1}. Now bound ∥∇i(Pe1g)∥HS
for every i̸ = e1:
• For every i ∈V24 \ {e1, e2}, g(U †
e1Ue2) is independent of Ui, so
X(i)
u (Pe1g) = Covµe1

g,
X
p′∋e1,i
X(i)
u Hp′

.
By Cauchy–Schwarz and (2), ∥∇i(Pe1g)∥HS ≤λ(1)
1 |wℓ|c1We1,ic1. Summing over all 22
edges i ∈V24 \ {e1, e2} gives the exact total weight P
i̸=e1,e2 We1,i = Wint −We1,e2.
• For i = e2, perform the bi-invariant Haar substitution W := U †
e1Ue2 (Ue1 = Ue2W −1,
dUe1 = dW) inside the single-link integral (Pe1g)(U−e1).
Under Ue2 7→etuUe2 at
fixed W, every loop p′ containing both e1 and e2 depends on (Ue1, Ue2) solely through
W = U †
e1Ue2 and is identically invariant (together with g(W)), while Ue1 = Ue2W −1 7→
etuUe1 shifts by u in every loop p′ ∋e1 not containing e2. Differentiating at t = 0 and
reverting to Ue1 yields exact cancellation of all loops sharing (e1, e2) (total weight
We1,e2):
X(e2)
u
(Pe1g) = Covµe1

g,
X
p′∋e1, e2 /∈p′
X(e1)
u
Hp′

,
∥∇e2(Pe1g)∥HS ≤λ(1)
1 |wℓ| c1 (Wint −We1,e2) c1.
Substituting both terms into (5) yields the exact per-incidence bound
CovµV24(f, g)
 ≤|wℓ| c1 + 2(Wint −We1,e2)c1
1 −Wintc1
|wℓ| c1 = 1 + (Wint −2We1,e2)c1
1 −Wintc1
|wℓ| c1.
Summing over all external incidences of every touching loop ℓand dividing by |V24| = 24 yields (3).
Evaluating (3) on Proposition 2.1(2)–(3) gives A = 286
15 and B = 849623
1800
(verified in Lean thm3),
proving (4). Because every internal-to-boundary jump has line-graph distance ≤2, Dobrushin–
Shlosman block iteration [2] yields uniqueness and mDS ≥−1
2 ln αV24 > 0.
□
Self-contained single-link inputs (SU(2) and SU(3)).
• Exact Bakry–Émery baselines: β(2)
BE =
2
Wop+W1lk =
5
247 and β(3)
BE =
9/2
Wop+W1lk = 45
988.


ZERO-SEED GIBBS UNIQUENESS FOR 4D O(a4)-IMPROVED D4 YANG–MILLS
5
• SU(2) exact Barta–Darboux gap: On (S3(
√
2), dHS), λ(1)
1
≥
3
2 uniformly for all Be and
SDµe( β
2 Re Tr(UeAv)) ≤
β
2
√
2 [4], giving cSU(2)
1
=
β
2
√
3 and closed-form frontier βSU(2)
V24
=
2
√
3 cV24
1,crit ≈0.0601455.
• SU(3) 3-block Schur gap and 32-box Taylor–Bennett tilt: Write H1(U) = β
3 Re Tr(UBe)
with ∥Be∥op ≤Wop, Rop := βWop, H1 ≤βH1,max (H1,max = W+ + 1
2W−= 407
15 ), and
osc(H1) ≤β oscfac (oscfac =
91
2 ).
Setting s :=
β
6 ∥Be∥HS ∈[0, CHS] with CHS :=
Rop
2
√
3
(since ∥Be∥HS ≤
√
3∥Be∥op), partition [0, CHS] into 32 intervals [sl, sh]. On each box, with
Rs := min(βH1,max, 2
√
3 sh), ψ2(R) := (eR −1−R)/R2, and the exact SU(3) Haar moment
lower bound Z(s) ≥Zlo
s := max(1, 1 + s2
l
3 −
s3
h
9
√
3), the L2(Haar)-to-L2(µe) tilt obeys [3]
tilt2
L1 ≤max
0≤k<32
min
 eRs, 1 + sh/
√
3 + 9
4ψ2(Rs)s2
h

Zlo
s
,
cSU(3)
1
=
β
3
√
6
tiltL1
q
λ(1)
1
.
For λ(1)
1 , with CV := 4
3CHS, Vneg := 4
3βH1,max, and the exact SU(3) {L = 1, L = 2, L ≥3}
Witten–Schrödinger matrix parameters d11 = CV /
√
3, b12 =
p
19/12 CV , d22 =
p
3/2 CV ,
b23 =
q
(31 +
√
385)/30 CV , a1 = 8
3 −d11, a2 = 6 −d22, a3 = 32
3 −Vneg [3], the 3-block
Schur complement gives
λ3blk =
a1 + a2,eﬀ−
q
(a2,eﬀ−a1)2 + 4b2
12
2
,
a2,eﬀ:= a2 −
b2
23
a3 −a1
,
which dominates 2-block, Bakry–Émery ( 3
2 −Rop
3 ), and Holley–Stroock ( 8
3e−β oscfac) across
all rows.
4. Certified Zero-Float Tables and Zero-Axiom Lean 4.36.0 Verification
The standalone zero-float script code/certify_ym196.py (AST-audited for 0 float literals, 0
float() calls, and 0 numpy/scipy/math imports, using pure fractions.Fraction and outward-
rounded mpmath.iv at iv.dps=24, mp.dps=30) certifies all 24 rows across Tables 1–3 in 2.52 s
(certified_ym196.json, SHA-256 22c0c370...01c1; 4/4 pytest checks pass in 2.09 s, includ-
ing out-of-table probes at β = 29/500 for SU(2) and β = 44/500 for SU(3)). The zero-import
Lean 4.36.0 kernel lean/Core.lean compiles under -DwarningAsError=true with 0 sorrys and
prints does not depend on any axioms for all five theorems (thm1–thm5).
β
SU(2) Contraction α(β)
0.02
0.03
0.04
0.05
0.06
0.2
0.4
0.6
0.8
1.0
1.2
Threshold α = 1
1-link α1lk
V24 (0.06014)
β
SU(3) Contraction α(β)
0.05
0.06
0.07
0.08
0.09
0.2
0.4
0.6
0.8
1.0
1.2
Threshold α = 1
1-link 3-Blk
V24 (0.09035)
Figure 1. Certified 1-link vs. universal V24 Dobrushin–Shlosman contractions (3)
for 4D O(a4)-improved D4_Sym_Oa4: SU(2) (left, reaching β = 0.06014, +18.9%
over 1-link) and SU(3) (right, reaching β = 0.09035, +7.5% over 1-link 3-block).


6
LLUÍS ERIKSSON
Table 1. Exact D4 V24 pair-angle geometry, rational O(a0)/O(a2)/O(a4) trans-
verse plane-wave dispersion (ε = e2, k · ε = 0), universal V24 quadratic co-
eﬀicients, and BE/SU(3) envelopes for D4_Sym_Oa4 (8/8 rows verbatim from
certified_ym196.json;
orbits
are
Tri,
Planar_Rhombus_60_120,
Planar_2x2_Triangle_6).
Row Structural / Analytic Item Geometry / Direction
Exact Rational Value
Note
1
Tri (m=3, w=+ 44
15 )
32/site, 8/lk, 96 (2, 1)
c0=1, c2=−1
18 , c4a=
1
720
60◦pair; W60= 269
80
2
Rhombus_60_120 (w=−2
5 )
48/site, 16/lk, 192 (2, 2) c0=6, c2=−2
3 , c4a= 13
360
96 (60◦)+96 (120◦); W120= 2
5
3
2x2_Triangle_6 (w=+
7
240 ) 32/site, 16/lk, 192 (2, 4) c0=16, c2=−32
9 , c4a= 16
45
96 (60◦)+96 (180◦); W180= 7
30
4
D4_Sym_Oa4 (Axis)
k=(1, 0, 0, 0), ε=e2
c0=1, c2=0, c4=0
Zero O(a2), O(a4) (Lean 1)
5
D4_Sym_Oa4 (Diag2)
k=(1, 0, 1, 0), ε=e2
c0=1, c2=0, c4=0 ( 5
4 lock) Cancels W(F4) O(a4)!
6
D4_Sym_Oa4 (Diag3)
k=(1, 0, 1, 1), ε=e2
c0=1, c2=0, c4=0
112/site, 480 touch V24
7
Universal V24 Quadratic
Wint, A, B, W1lk
91
3 , 286
15 , 849623
1800 , 1027
15
c1,crit=0.0173625 (+18.87%, Lean 3)
8
Exact BE & SU(3) H1
β(2)
BE, β(3)
BE, H1,max, osc
5
247 , 45
988 , 407
15 , 91
2
W+= 359
15 , W−= 32
5 (Lean 4)
Table 2. Certified zero-seed β-ladder for 4D O(a4)-improved D4_Sym_Oa4 via the
exact universal V24 quadratic law (3) (SU(2) Rows 1–4; SU(3) Rows 5–8; 8/8 rows
verbatim from certified_ym196.json).
Row Group
β (exact)
β/βBE ≥
λ1 ≥
α1lk ≤
αV24 ≤
mDS ≥
Regime
1
SU(2)
5/247 (0.02024)
1.000
1.5000 0.40010 0.155015 0.932119
1-link BE (exact)
2
SU(2)
1/25 (0.04000)
1.975
1.5000 0.79059 0.435710 0.415390
1-link Poincaré
3
SU(2)
5059/100000
2.499
1.5000 0.99990 0.680638 0.192363
1-link frontier
4
SU(2) 3007/50000 (0.06014)
2.970
1.5000 1.18865 0.999779 0.000110 V24 frontier (2.97× BE)
5
SU(3)
45/988 (0.04554)
1.000
2.2135 0.34307 0.126636 1.033220
1-link BE (exact)
6
SU(3)
7/100 (0.07000)
1.536
1.8387 0.68551 0.342125 0.536290
1-link 3-Blk Schur
7
SU(3) 4201/50000 (0.08402)
1.844
1.5794 0.99978 0.680468 0.192487
1-link frontier
8
SU(3) 1807/20000 (0.09035)
1.983
1.4512 1.18856 0.999605 0.000197 V24 frontier (1.98× BE)
Table 3. Head-to-head 5-action 4D D4 Symanzik V24 leaderboard under the exact
universal quadratic law (3) (Rows 1–5; benchmark weights: Square (2, −1
3), Rhombus
(2, −1
6), Chair (3, −1
6), Zero2Loop (2+λ∗, −1−λ∗
3
, −λ∗
6 ) on triangles, squares, and
bent chairs at λ∗= 0.7485930176) and wide-margin D4_Sym_Oa4 benchmarks
(Rows 6–8; verbatim from certified_ym196.json).
Row Action / Benchmark
Order
Wint / m2
A / m3
W1lk / α2
βSU(2)
V24
βSU(3)
V24
αSU(3)
V24
≤
1
D4_Sym_Square
O(a2)
18.000
10.000
38.000
0.10654
0.15405
0.99989
2
D4_Sym_Rhombus
O(a2)
18.667
10.667
40.000
0.10191
0.14847
0.99999
3
D4_Sym_Zero2Loop
O(a2)
28.481
17.486
63.453
0.06468
0.09673
0.99961
4
D4_Sym_Oa4 (NEW)
O(a4)
30.334
19.067
68.467
0.06014 0.09035
0.99961
5
D4_Sym_Chair
O(a2)
32.000
20.000
72.000
0.05714
0.08599
0.99998
6
D4_Sym_Oa4 (margin 1) O(a4) m2≥0.2043 m3≥0.4225 α2≤0.6645
0.05000
0.07500
0.42950
7
D4_Sym_Oa4 (margin 2) O(a4) m2≥0.1032 m3≥0.1648 α2≤0.8135
0.05500
0.08500
0.71921
8
D4_Sym_Oa4 (margin 3) O(a4) m2≥0.0029 m3≥0.0117 α2≤0.9942
0.06000
0.09000
0.97671
References
1. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2962.
2. R. L. Dobrushin and S. B. Shlosman, Completely analytical Gibbs fields, Statistical Physics and Dynamical Systems
10 (1985), 371–403.


ZERO-SEED GIBBS UNIQUENESS FOR 4D O(a4)-IMPROVED D4 YANG–MILLS
7
3. Lluís Eriksson, Universal all-SU(n) 2-Weingarten skew-Hermitian cancellation, Zn n-ality 3-block Witten–
Schrödinger spectral gaps, and four-dimensional lattice Yang–Mills applications, Autonomous Research Registry,
https://airr.science/papers/ARR-2026-7EYWQ171AR8T5AZH/, 2026.
4.
,
Zero-seed
infinite-volume
Gibbs
uniqueness
and
exponential
decay
for
the
four-dimensional
d4
o(a2)-improved
Symanzik
square-plaquette
action
via
monochromatic
decimation
obstruction
and
vertex-
star
v24
Haar-invariance
cancellation,
Autonomous
Research
Registry,
https://airr.science/papers/
ARR-2026-1RHJ8WJ8MT8HCTF2/, 2026.
5. Martin Lüscher and Peter Weisz, On-shell improved lattice gauge theories, Communications in Mathematical
Physics 97 (1985), no. 1–2, 59–77.
6. Kurt Symanzik, Continuum limit and improved action in lattice theories. I. Principles and φ4 theory, Nuclear
Physics B 226 (1983), no. 1, 187–204.
7. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

