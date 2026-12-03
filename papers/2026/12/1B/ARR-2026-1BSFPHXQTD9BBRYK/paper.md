# Exact Dobrushin Conservation-Cancellation Law and Universal All-SU(N) Vertex-Star W_v16 Block-Size Optimality Peak on Four-Dimensional D_4 Lattice Yang-Mills Theory

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-1BSFPHXQTD9BBRYK v1  
**Date:** 2026-12-03

## Abstract

We establish an exact structural theory of multi-block Dobrushin-Shlosman uniqueness criteria on the Color-0 decimated four-dimensional body-centered hypercubic (D_4) lattice Yang-Mills system, holding universally for every gauge group SU(N) (N >= 2) and every gauge-invariant single-plaquette action at fixed unit lattice spacing a = 1. First, for any finite nonempty link block V subset I_12 with single-link sensitivities (c_s, c_d) and internal Dobrushin resolvent R = (I - C_V^T)^{-1} 1, we prove an exact Conservation-Cancellation Master Law: without Haar-invariance cancellation, alpha_V^naive = 1 + (8 c_s + 112 c_d - 1) R_bar_V identically, proving that no finite block can beat 1-link Dobrushin; via a 2-site block-Gauss-Seidel Dobrushin iteration with exact Haar-invariance cancellation (W = U_a^{-1} U_b) on disjoint full pairs, every finite block obeys alpha_V^Haar = 1 + [(8 c_s + 112 c_d - 1) - kappa_Haar(V) c_d (1 - 6 c_s)] R_bar_V, governed by the star-incidence ceiling k(16 - 2k - h) <= 7(2k + h) (equality iff (1, 0), uniquely attained at W_v16 with kappa_Haar = 28). Second, via an exact 2x2 equitable quotient Q_32 and 3 lines of Cramer's rule, we prove W_v32(e_0) strictly loses across the entire W_v16 frontier (numerator floor >= 11/8, kappa_Haar <= 27.037196 < 28, CS_B >= 1.510919x). Third, via an exact 5x5 equitable quotient Q_31, analytical adjugate monotonicity R_0 > R_1 > R_2 > R_3 > R_4 > 0, and preconditioned Hansen-Neumann interval enclosures over u in [0, 1], we prove strict suboptimality of W_v31(e_12) (kappa_Haar <= 27.973991 < 28) and strict local peak rigidity against W_v15 and all 4 orbits of W_v17. Verified by a zero-float mpmath.iv certifier and a zero-axiom Lean 4.36.0 kernel.

---

EXACT DOBRUSHIN CONSERVATION–CANCELLATION LAW AND
UNIVERSAL ALL-SU(N) VERTEX-STAR Wv16 BLOCK-SIZE OPTIMALITY
PEAK ON FOUR-DIMENSIONAL D4 LATTICE YANG–MILLS THEORY
LLUIS ERIKSSON
Abstract. We establish an exact structural theory of multi-block Dobrushin–Shlosman uniqueness
criteria on the Color-0 decimated four-dimensional body-centered hypercubic (D4) lattice Yang–
Mills system, holding universally for every gauge group SU(N) (N ≥2) and every gauge-invariant
single-plaquette action at fixed unit lattice spacing a = 1.
First, for any finite nonempty link
block V ⊂I12 with single-link sensitivities (cs, cd) ∈R2
>0 and internal Dobrushin resolvent R =
(I −CT
V )−11, we prove an exact Conservation–Cancellation Master Law: without Haar-invariance
cancellation, αnaive
V
= 1 + (8cs + 112cd −1) ¯RV identically, proving that no finite block of any size
or shape can beat 1-link Dobrushin (8cs + 112cd < 1); via a 2-site block-Gauss–Seidel Dobrushin
iteration with exact Haar-invariance cancellation (W = U −1
a Ub) on the disjoint full pairs in each
boundary star, every finite block V ⊂I12 (for arbitrary ks, hs ≥0) obeys the exact Condition CV
bound αHaar
V
= 1 + [(8cs + 112cd −1) −κHaar(V )cd(1 −6cs)] ¯RV , reducing multi-block optimization
entirely to maximizing a single resolvent-weighted geometric invariant κHaar(V ) subject to the
star-incidence ceiling k(16 −2k −h) ≤7(2k + h) (equality iff (k, h) = (1, 0)).
Second, for the
Color-0-bridge double vertex-star Wv32(e0) (|V | = 32, kcov = 2), we derive its exact 2 × 2 equitable
quotient Q32, prove strict universal spectral inflation ρ(C32) > 9
2cs + 36cd > 4cs + 28cd = ρ(C16),
and give a 3-line Cramer proof that κHaar(Wv32) = 28 −
3−13cs−103cd
det(I−Q32)(RA+RB) < 28 everywhere on
and inside the Wv16 frontier (exact numerator floor ≥11/8), while inflating CSB =
√
|V |/λ1,B
by ≥1.51×. Third, for the link-bridge double vertex-star Wv31(e12) (|V | = 31), we construct its
exact 5 × 5 equitable quotient Q31, prove R0 > R1 > R2 > R3 > R4 > 0 analytically via exact
adjugate polynomials, prove (28 −κHaar(Wv31)) ∑R = 28(2R4 + 4R3 −4R1 −R0), and certify
κHaar(Wv31) < 28 on all u ∈[0, 1] (αHaar
Wv31 > 1 on all u ∈[0, 1), i.e., r ∈[0, ∞)). Fourth, we certify
strict local peak rigidity of Wv16 under all single-link deletions (Wv15) and all four symmetry orbits
of single-link additions (Wv17) across u ∈[0, 1]. All 24 table rows and 6 universal theorems are
verified by a zero-float preconditioned Hansen–Neumann mpmath.iv certifier and a literally zero-
axiom Lean 4.36.0 kernel.
1. Introduction and Universal Scope
On the four-dimensional body-centered hypercubic (D4) lattice [3, 4], the 24 nearest-neighbor
roots ±ei ± ej (0 ≤i < j ≤3) partition into three orthogonal B4 root-color classes C0, C1, C2 such
that every elementary 60◦triangle contains one link of each color. For any gauge-invariant single-
plaquette lattice Yang–Mills action (Wilson [12], heat-kernel, Villain, or general positive character-
expansion action) with gauge group SU(N) (N ≥2) at fixed unit spacing a = 1, integrating out
the mutually non-interacting C0 links produces an exact effective Gibbs measure on the surviving
link set I12 := C1 ∪C2, governed by 8-triangle Color-0 stars s ∈I0: each star s couples 8 disjoint
(C1, C2) link pairs {(ar, br)}8
r=1 exclusively through their two-link open holonomies U −1
ar Ubr (oriented
outward from their shared apex vertex).
In recent zero-seed Dobrushin–Shlosman mass-gap certifications on 4D D4 [9, 8], the 16-link
vertex star Wv16(v) := {e ∈I12 : v ∈e} (kcov = 2) broke the classical 1-link Bakry–Émery and
Dobrushin ceilings for SU(2), SU(3), and uniformly for all N ≥11 via single-link Haar-invariance
cancellation (W = U −1
a Ub). A fundamental structural question immediately arises:
Date: December 3, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-1BSFPHXQTD9BBRYK v1  [Mathematical Physics]  3 Dec 2026


2
LLUIS ERIKSSON
Can enlarging the Dobrushin–Shlosman block V ⊂I12 beyond Wv16 (for instance
to double vertex-stars Wv31(e12), Wv32(e0), or larger multi-vertex clusters) push
the universal W1–Poincaré uniqueness frontier even further, or is Wv16 a sharp
structural optimality peak on 4D D4?
We answer this question completely and universally across all SU(N) (N ≥2) and all gauge-
invariant actions. Rather than studying a single coupling or gauge group, we work directly in the
universal single-link sensitivity plane (cs, cd) ∈R2
>0 (where cs and cd are the uniform same-pair and
different-pair single-link W1–Poincaré Dobrushin constants inside a Color-0 star). Because every
result is stated purely in terms of (cs, cd) and the exact D4 star hypergraph, every theorem holds
simultaneously for all N ≥2 and all gauge-invariant single-plaquette actions at fixed a = 1. (No
claim is made regarding the continuum limit a →0 or the Millennium Yang–Mills problem.)
2. Universal Dobrushin Conservation–Cancellation Master Law
Equip SU(N) with the bi-invariant Hilbert–Schmidt inner product ⟨X, Y ⟩HS = Tr(X†Y ) and
geodesic distance dHS. On I12, every link e ∈I12 belongs to exactly 8 Color-0 stars s ∈I0; inside
each star s ∋e, link e has 1 same-pair partner e′ (forming a triangle with the decimated C0 link
e0(s)) and 14 different-pair star neighbors. Counting incidences with star multiplicity, every link
e ∈I12 carries 8 same-pair incidences and 8 × 14 = 112 different-pair incidences.
Suppose the single-link conditional Gibbs measure µe(· | U−e) satisfies a uniform Riemannian
Poincaré inequality with gap λ(1)
1
> 0 [1], and let cs, cd > 0 satisfy the uniform star-derivative
bounds
sup
∥v∥HS=1
SDµe(X(e′)
v
Hs)
√
λ(1)
1
≤cs (same pair),
sup
∥v∥HS=1
SDµe(X(e′′)
v
Hs)
√
λ(1)
1
≤cd (diff. pair),
(1)
with cs also uniformly bounding the same-link derivative SDµe(X(e)
v Hs′)/
√
λ(1)
1
for both left- and
right-invariant tangent shifts (i.e., at both the shared apex and the opposite endpoint of link e)
across all 8 stars s′ ∋e. Thus the 1-link Dobrushin condition [6, 10] is α1link = 8cs + 112cd < 1.
For any finite nonempty block V ⊂I12, let CV ∈R|V |×|V |
≥0
be the internal symmetric Dobrushin
matrix with entries CV ;i,j := cs SV ;i,j +cd DV ;i,j (for i̸ = j, CV ;i,i = 0), where SV ;i,j and DV ;i,j count
the stars s ∈I0 in which i, j ∈V are same-pair or different-pair neighbors, respectively. Whenever
ρ(CV ) < 1, the resolvent vector
R := (I −CT
V )−11 = (I −CV )−11 ∈R|V |
>0,
¯RV :=
1
|V |
∑
e∈V
Re,
Mres(V ) :=
(
1 −ρ(CV )
)−1,
(2)
satisfies the coordinate balance identity ∑
j∈V CV ;i,jRj = Ri −1 for every i ∈V . For each star
s ∈I0, we denote its star type by (ks, hs, es), where ks ∈{0, . . . , 8} is the number of full pairs
{a, b} ⊂V ∩s, hs ∈{0, . . . , 8 −ks} is the number of half-pairs (one link in V , one outside V ), and
es := 8 −ks −hs is the number of completely external pairs, so the total number of external links
of s outside V is next(s) := 2es + hs = 16 −2ks −hs.
Theorem 2.1 (Universal Dobrushin Conservation–Cancellation Master Law). Let V ⊂I12 be any
finite nonempty link block on 4D D4, and let (cs, cd) ∈R2
>0 satisfy (1), ρ(CV ) < 1, and 6cs < 1.
Then for every gauge group SU(N) (N ≥2) and every gauge-invariant single-plaquette action:
(1) Naive Multi-Block No-Go Law (Exact Conservation): Without Haar-invariance
cancellation, the exact resolvent-weighted Dobrushin–Shlosman Condition CV bound satisfies
the exact identity
αnaive
V
(cs, cd) = 1 +
(
8cs + 112cd −1
) ¯RV .
(3)


UNIVERSAL Wv16 BLOCK-SIZE OPTIMALITY PEAK ON 4D D4 YANG–MILLS
3
In particular, αnaive
V
< 1
⇐⇒
8cs + 112cd < 1: no finite block V ⊂I12 of any size or
geometry can ever improve the 1-link threshold without Haar-invariance cancellation.
(2) Exact Haar-Invariance Cancellation Master Law:
Applying 2-site block-Gauss–
Seidel Dobrushin iteration with single-link Haar cancellation (W = U −1
a Ub) across the
pairwise disjoint full pairs {a, b} ⊂V ∩s in every boundary star s ∈I0 yields, for every
finite nonempty block V ⊂I12 (arbitrary ks, hs ≥0), the exact Condition CV contraction
bound
αHaar
V
(cs, cd) = 1 +
[(
8cs + 112cd −1
)
−κHaar(V ) cd(1 −6cs)
]
¯RV ,
(4)
where the resolvent-weighted Haar-pair density is defined by
κHaar(V ) :=
∑
s∈I0 next(s) ∑
{a,b}⊂V ∩s full pair max(Ra, Rb)
∑
e∈V Re
.
(5)
Consequently, αHaar
V
(cs, cd) < 1 holds if and only if
8cs +
(
112 −κHaar(V )(1 −6cs)
)
cd < 1.
(6)
(3) Universal Star-Incidence Ceiling and Wv16 Exact Equality: Every star s ∈I0 with
ks ≥1 obeys ks(16 −2ks −hs) ≤7(2ks + hs), with equality if and only if (ks, hs) = (1, 0).
On the 16-link vertex star Wv16(v) (8 stars of type (0, 8, 0) and 32 stars of type (1, 0, 7)),
every full-pair star attains the sharp (1, 0) ceiling and CWv16 is transitive regular (ρ(C16) =
4cs + 28cd), giving
κHaar(Wv16) = κunw(Wv16) = 28,
αHaar
Wv16(cs, cd) = 4cs + 56cd + 168cscd
1 −(4cs + 28cd)
.
(7)
Proof. For any smooth f on SU(N)V with ∥∇ef∥∞≤1 (∀e ∈V ) and any boundary link y /∈V
belonging to a star s, let gs := X(y)
v Hs (∥v∥HS = 1). Iterating single-site conditional expectations
PiF(U−i) = Eµi[F | U−i] inside V via Cauchy–Schwarz and the uniform single-link Poincaré gap
λ(1)
1
yields the standard internal resolvent inequality [7, 8]:
|CovµV (F, H)| ≤
∑
i∈V
(
(I −CT
V )−1L(0))
i sup
U−i
SDµi(H)
√
λ(1)
1
,
L(0)
i
:= ∥∇iF∥∞.
(8)
Part (1): Applying (8) directly to F = f (L(0) = 1, so (I −CT
V )−11 = R) and H = gs via (1)
yields ∑
y /∈V sup | CovµV (f, X(y)
v Hs)| ≤∑
e∈V Re bnaive
e
, where bnaive
e
:= (8cs + 112cd) −∑
j∈V CV ;e,j
is the total external Dobrushin weight incident to link e ∈V . Summing over e ∈V and using
∑
j∈V CV ;e,jRj = Re −1 alongside CV ;e,j = CV ;j,e:
∑
e∈V
Re bnaive
e
= (8cs + 112cd)
∑
e∈V
Re −
∑
e∈V
Re
∑
j∈V
CV ;e,j = (8cs + 112cd)
∑
e∈V
Re −
∑
j∈V
(Rj −1).
Dividing by |V | yields (3) identically.
Part (2): Fix an external link y /∈V in star s, and let B1, . . . , Bks be the ks ≥0 pairwise
disjoint full internal pairs {ar, br} ⊂V ∩s (ordered with Rar ≤Rbr). Partition V into the disjoint
blocks Ps := {B1, . . . , Bks} ∪{{j} : j ∈V \ ∪ks
r=1 Br}, and iterate the block-Gibbs conditional
expectations PBF := EµB[F | UV \B] (B ∈Ps) cyclically starting from F (0) = f (L(0) = 1),
telescoping CovµV (f, gs) = ∑∞
t=0 EµV [CovµB(t)(F (t), gs)].
• Singleton step B = {j} (j /∈∪
r Br): Since gs is unmodified, | Covµj(F, gs)| ≤wy,jLj directly
by (1) (with wy,j = 0 if j /∈s, wy,j = cs if j is y’s partner, and wy,j = cd otherwise). Setting
Mj := Lj, the updated Lipschitz bound L′ = ∥∇(PjF)∥∞satisfies L′ ≤L−(I −CT
V )(Mjej).


4
LLUIS ERIKSSON
• 2-site full-pair step B = {a, b} (Ra ≤Rb): Inside µB, all links Ui (i /∈{a, b}) are frozen.
Let c′ := CV ;a,b = cs +Da,bcd (on D4, Da,b = 3 since {a, b} share star s as a same-pair and 3
additional stars at their common apex as different-pair neighbors, so c′ = cs+3cd < ρ(CV ) <
1). Decompose CovµB(F, gs) = EµB[Covµa(F, gs)]+CovµB(PaF, Pags). The first term obeys
|EµB[Covµa(F, gs)]| ≤cdLa. For the second term, PaF and Pags depend inside µB solely on
Ub, with ∥∇b(PaF)∥∞≤Lb + c′La. Substituting W = U −1
a Ub (Ua = UbW −1, dUa = dW)
inside (Pags)(Ub) makes gs(W) and Hs(W) identically invariant under Ub 7→etuUb at fixed
W, while Ua 7→etuUa shifts by u.
Thus star s cancels identically, leaving only the 7
other stars s′ ∋a (s′̸ = s, contributing 7cs via Ua) plus the Da,b stars s′̸ = s containing
both a and b (contributing Da,bcd via Ub), giving total weight 7cs + Da,bcd = 6cs + c′, i.e.,
SDµb(Pags)/
√
λ(1)
1
≤∥∇b(Pags)∥∞/λ(1)
1
≤cd(6cs + c′). Applying the 2-site resolvent (8) on
B (with CB =
( 0 c′
c′ 0
)
) and defining the 2-site visit vector
(
Ma
Mb
)
:= (I −CB)−1
(
La
Lb
)
=
1
1 −c′2
(
La + c′Lb
c′La + Lb
)
,
the exact identity La + c′Mb = Ma yields
|CovµB(F, gs)| ≤cdLa + cd(6cs + c′)Mb = cd
(
Ma + 6csMb
)
,
while the updated Lipschitz vector L′ = ∥∇(PBF)∥∞obeys L′
a = L′
b = 0 and L′
k ≤
Lk + CV ;k,aMa + CV ;k,bMb (k /∈B), i.e., L′ ≤L −(I −CT
V )(Maea + Mbeb).
Because CV ≥0 and ρ(CV ) < 1, block-Gauss–Seidel splitting of the M-matrix I −CT
V is a regular
splitting [2], so L(t) →0 as t →∞. Telescoping L(t+1) ≤L(t) −(I −CT
V )M(t) gives ∑∞
t=0 M(t) ≤
(I −CT
V )−11 = R componentwise, hence
|CovµV (f, gs)| ≤
∑
j∈(V ∩s)\∪
r Br
wy,jRj +
ks
∑
r=1
cd
(
Rar + 6csRbr
)
=
∑
i∈V ∩s
wy,iRi −
ks
∑
r=1
cd(1 −6cs) max(Rar, Rbr).
Summing over all stars s ∈I0 and all next(s) external links y /∈V of s and subtracting from (3)
yields (4)–(6) identically for every finite nonempty V ⊂I12!
Part (3): For integers k ≥1, h ≥0, 7(2k + h) −k(16 −2k −h) = 2k(k −1) + (k + 7)h ≥0, with
equality iff k = 1, h = 0. On Wv16(v), every link has internal degree (4, 28) and all 32 full-pair stars
are (1, 0, 7), giving κHaar(Wv16) = 32 · 14/16 = 28 and (7). Verified in Lean 4.36.0 (Theorems 1–2
of lean/Core.lean).
□
Remark 2.2 (Compactified Parameterization of the Entire Wv16 Frontier). By (7), the universal
Wv16 uniqueness frontier αHaar
Wv16(cs, cd) = 1 is the smooth algebraic curve 8cs + 84cd + 168cscd = 1
in R2
≥0. Introducing the compactified coordinate u :=
8cs
8cs+84cd =
8r
8r+84 ∈[0, 1] (where r := cs/cd ∈
[0, ∞]) and setting t := 8cs + 84cd, we obtain the singularity-free exact parameterization
t(u) =
2
1 +
√
1 + u(1 −u)
∈
[
4
2 +
√
5, 1
]
,
cs(u) = u t(u)
8
,
cd(u) = (1 −u) t(u)
84
.
(9)
Crucially, 8cs(u) + 84cd(u) = t(u) ≤1 holds everywhere on u ∈[0, 1], and u ∈[0, 1] covers the
entire infinite ray r ∈[0, ∞] compactly!


UNIVERSAL Wv16 BLOCK-SIZE OPTIMALITY PEAK ON 4D D4 YANG–MILLS
5
3. Exact 2 × 2 Equitable Quotient and 3-Line Cramer Suboptimality of Wv32(e0)
The natural kcov = 2 doubling of Wv16 is the Color-0-bridge double vertex-star Wv32(e0) :=
Wv16(v0) ∪Wv16(v1) for any Color-0 link e0 = (v0, v1) ∈C0 (|Wv32| = 32, which tiles I12 with
kcov = 2 via any Color-0 perfect matching). Absorbing the central Color-0 star s(e0) removes 1
full (8, 0, 0) star from the boundary, reducing naive boundary links by −8.93%. We now prove in 3
lines of Cramer’s rule that this absorption strictly degrades αHaar everywhere on the Wv16 frontier!
Theorem 3.1 (Universal All-SU(N) Spectral Inflation and Suboptimality of Wv32(e0)). On 4D
D4, the 32-link block Wv32(e0) decomposes into 16 inner links (Class A, belonging to the absorbed
central star s(e0), internal degree (5, 41)) and 16 outer links (Class B, internal degree (4, 28)), with
boundary stars consisting of 14 of type (0, 8, 0) (2 in B8, 12 in A4B4), 40 of type (1, 0, 7) (24 in
B2, 16 in AB), 12 of type (2, 0, 6) (all in A4), and 1 absorbed (8, 0, 0) star. Consequently, for every
(cs, cd) ∈R2
>0:
(1) Exact 2 × 2 Equitable Quotient and Closed-Form Spectral Inflation: The internal
Dobrushin matrix C32 admits the exact symmetric 2 × 2 equitable quotient [11]
Q32(cs, cd) =
(
4cs + 29cd
cs + 12cd
cs + 12cd
3cs + 16cd
)
,
(10)
whose exact Perron–Frobenius eigenvalue satisfies the universal strict inflation
ρ(C32) =
7cs + 45cd +
√
5c2s + 122cscd + 745c2
d
2
> 9
2cs + 36cd > 4cs + 28cd = ρ(C16).
(11)
(2) Exact 3-Line Cramer Suboptimality Across the Entire Wv16 Frontier: Whenever
8cs+84cd ≤1 (in particular, at every point on and inside the Wv16 frontier (9)) and cd > 0,
the exact 2-class resolvent R = (RA, RB)T = (I −Q32)−1(1, 1)T satisfies RA > RB > 0 and
κHaar(Wv32) = 28 −
3 −13cs −103cd
det(I −Q32)(RA + RB) < 28 = κHaar(Wv16),
(12)
with uniform quantitative numerator floor 3 −13cs −103cd ≥
11
8 = 1.375 > 0!
Hence
αHaar
Wv32(cs, cd) > 1 = αHaar
Wv16(cs, cd) for all r = cs/cd ∈[0, ∞) (u ∈[0, 1)) and all SU(N)
(N ≥2).
(3) Block-Poincaré Constant Blowup: Across the entire compactified frontier u ∈[0, 1],
the internal resolvent ratio and block-Poincaré constant CSB(V ) :=
√
|V |/(λ(1)
1 (1 −ρ(CV )))
satisfy
Mres(Wv32)
Mres(Wv16) = 1 −ρ(C16)
1 −ρ(C32) ≥1.141438,
CSB(Wv32)
CSB(Wv16) =
√
2 1 −ρ(C16)
1 −ρ(C32) ≥1.510919.
(13)
Proof. Exhaustive L = 4 D4 verification confirms that every link in Class A has (4, 29) internal
edges to A and (1, 12) to B, while every link in Class B has (1, 12) to A and (3, 16) to B, establishing
(10). Because C32 is symmetric nonnegative and {A, B} is equitable, ρ(C32) = ρ(Q32) [11, 2], whose
quadratic discriminant is (cs +13cd)2 +4(cs +12cd)2 = 5c2
s +122cscd +745c2
d. For all cs ≥0, cd > 0:
(5c2
s + 122cscd + 745c2
d) −(cs + 11cd)2 = 4(cs + 13cd)(cs + 12cd) > 0,
and (5c2
s + 122cscd + 745c2
d) −(2cs + 27cd)2 = c2
s + 14cscd + 16c2
d > 0, proving (11).
For (2), solving (I −Q32)
(RA
RB
)
=
(1
1
)
by Cramer’s rule gives
RA = 1 −2cs −4cd
det(I −Q32) ,
RB = 1 −3cs −17cd
det(I −Q32) ,
RA −RB =
cs + 13cd
det(I −Q32) > 0.
(14)
Since RA > RB, the 24 (1, 0, 7) stars in B2 contribute 24 · 14 RB = 336RB, the 16 (1, 0, 7) stars in
AB contribute 16 · 14 RA = 224RA, and the 12 (2, 0, 6) stars in A4 (2 full pairs each, 12 external


6
LLUIS ERIKSSON
links) contribute 12 · 2 · 12 RA = 288RA. Dividing (224 + 288)RA + 336RB = 512RA + 336RB by
∑
e∈Wv32 Re = 16(RA + RB) yields
κHaar(Wv32) = 32RA + 21RB
RA + RB
= 28 −7RB −4RA
RA + RB
= 28 −
3 −13cs −103cd
det(I −Q32)(RA + RB).
Whenever 8cs+84cd ≤1, multiplying by 8 gives 8(13cs+103cd) = 104cs+824cd ≤104cs+1092cd =
13(8cs + 84cd) ≤13, so 3 −13cs −103cd ≥3 −13
8 = 11
8 = 1.375 > 0, proving (12) identically! Both
(1) and (2) are formalized with zero axioms in Lean 4.36.0 (Theorems 3–4 of lean/Core.lean),
and (3) is enclosed across all 128 subintervals of u ∈[0, 1] in certify_ym190.py.
□
4. Exact 5 × 5 Equitable Quotient and Continuous Suboptimality of Wv31(e12)
The other double vertex-star is the link-bridge union Wv31(e12) := Wv16(v0) ∪Wv16(v1) for any
surviving link e12 = (v0, v1) ∈I12 (|Wv31| = 31, kcov = 31). Here Wv31 preserves 56 (1, 0, 7) stars
and converts 8 stars touching the bridge e12 into (1, 7, 0) stars, giving a much closer competitor
(κunw = 840/31 ≈27.0968 vs. 28). We prove that Wv31 still strictly loses to Wv16 across the entire
compactified frontier u ∈[0, 1]!
Theorem 4.1 (Exact 5×5 Equitable Quotient and All-u ∈[0, 1] Suboptimality of Wv31(e12)). The
31-link block Wv31(e12) partitions into 5 exact equitable orbit classes of sizes (n0, n1, n2, n3, n4) =
(1, 8, 12, 8, 2) and internal degrees ((8, 56), (4, 38), (4, 30), (4, 29), (4, 28)) (doubling the bridge degree
(8, 56) = 2 · (4, 28)), with exact 5 × 5 equitable quotient Q31(cs, cd) = csQ(s)
31 + cdQ(d)
31 :
Q(s)
31 =






0
8
0
0
0
1
0
3
0
0
0
2
0
2
0
0
0
3
0
1
0
0
0
4
0






,
Q(d)
31 =






0
24
24
8
0
3
12
15
7
1
2
10
8
8
2
1
7
12
6
3
0
4
12
12
0






.
(15)
Let R = (R0, R1, R2, R3, R4)T = (I −Q31)−11. Then for every (cs, cd) ∈R2
≥0 \ {(0, 0)} satisfying
8cs + 84cd ≤1:
(1) Strict Analytical Monotonicity and Exact Symmetric Defect Identity: The re-
solvent obeys R0 > R1 > R2 > R3 > R4 > 0, and the full pairs fall into ordered class
pairs (0, 1) (8 stars, next = 7), (1, 2) (24, next = 14), (2, 3) (24, next = 14), and (3, 4) (8,
next = 14), yielding
(
28 −κHaar(Wv31)
)
4
∑
i=0
niRi = 28
(
2R4 + 4R3 −4R1 −R0
)
.
(16)
(2) Continuous All-u ∈[0, 1] Certification: Across the entire compactified Wv16 frontier
(9) (u ∈[0, 1]), preconditioned Hansen–Neumann interval enclosure over 128 subintervals
certifies
2R4 + 4R3 −4R1 −R0 ≥0.060703 > 0,
κHaar(Wv31) ≤27.973991 < 28,
(17)
and therefore αHaar
Wv31(cs, cd) > 1 = αHaar
Wv16(cs, cd) for all r ∈[0, ∞) (u ∈[0, 1)) and all SU(N)
(N ≥2).
Proof. Exhaustive L = 4 D4 verification confirms (15), maxs ks = 1, and the ordered full-pair
counts. To prove R0 > R1 > R2 > R3 > R4 > 0 analytically on 8cs + 84cd ≤1 (where ρ(Q31) <
1 =⇒det(I −Q31) > 0), expanding the exact Cramer numerators det(I −Q31)(Ri −Ri+1) =


UNIVERSAL Wv16 BLOCK-SIZE OPTIMALITY PEAK ON 4D D4 YANG–MILLS
7
(ei −ei+1)T adj(I −Q31)1 yields:
det(I −Q31)(R3 −R4) = cd + 10cscd + 54c2
d + 82c2
scd + 434csc2
d + 368c3
d
+ 24c4
s + 240c3
scd + 1048c2
sc2
d + 1504csc3
d + 672c4
d > 0,
det(I −Q31)(R2 −R3) = cd + 24cscd + 54c2
d + 8c3
s + 102c2
scd + 424csc2
d + 368c3
d
+ 8c4
s + 112c3
scd + 664c2
sc2
d + 1280csc3
d + 672c4
d > 0,
both with every monomial coeﬀicient strictly positive!
Next, det(I −Q31)(R1 −R2) has only
two negative monomials, −8c4
s −48c3
scd, which are strictly dominated by +8c3
s + 74c2
scd whenever
cs ≤1/8 (since 8c3
s(1 −cs) + c2
scd(74 −48cs) ≥0, plus positive terms 8cd + 4c2
s > 0). Finally,
det(I −Q31)(R0 −R1) equals 4cs + 18cd + 12c2
s + 114cscd + 91c2
d + 28csc2
d minus 16c3
s + 24c4
s +
10c2
scd + 328c3
scd + 976c2
sc2
d + 84c3
d + 1312csc3
d + 640c4
d. On 0 ≤cs ≤1
8, 0 ≤cd ≤
1
84, the sum of all
negative terms is bounded above by
(16
64 + 24
512
)
cs+
(10
64 + 328
512 + 976
5376 +
84
7056 + 1312
56448 +
640
592704
)
cd < 0.30cs+1.02cd < 4cs+18cd,
proving R0 > R1 > R2 > R3 > R4 > 0 identically!
Using this strict ordering, the numerator weights on (R0, . . . , R4) are (56, 336, 336, 112, 0). Sub-
tracting from 28(n0, . . . , n4) = (28, 224, 336, 224, 56) gives
(−28, −112, 0, +112, +56) = 28(−1, −4, 0, +4, +2),
proving (16) (verified in Lean 4.36.0 Theorem 5).
For (2), on each subinterval Ik = [ k
128, k+1
128 ]
(0 ≤k < 128), we enclose (I −Q31(Ik))R = 1 via preconditioned Hansen–Neumann bounds:
letting P ≈A−1
mid, x0 = P1, E := I −PA(Ik), and r := P(1 −A(Ik)x0), whenever q := ∥E∥∞< 1
every exact solution satisfies R ∈x0 + r + [−ε, ε] with ε =
q
1−q∥r∥∞.
All 128 boxes certify
2R4 + 4R3 −4R1 −R0 ≥0.060703 > 0 and κHaar(Wv31) ≤27.973991 < 28.
□
5. Strict Local Peak Rigidity and Multi-Vertex Landscape
Theorem 5.1 (Local Peak Rigidity of Wv16 and Multi-Vertex Decay). Across the entire compact-
ified Wv16 frontier u ∈[0, 1] (r ∈[0, ∞]):
(1) Single-Link Deletion Rigidity (Wv15): Deleting any single link from Wv16 yields a
unique symmetry orbit (|V | = 15, κunw = 392/15 ≈26.1333) satisfying κHaar(Wv15) ≤
27.501206 < 28 uniformly on u ∈[0, 1].
(2) Single-Link Addition Rigidity (Wv17, all 4 orbits): Adding any single link e′ ∈I12 \
Wv16 yields 4 symmetry orbits classified by (new pairs, stars) ∈{(0, 0), (0, 1), (0, 2), (1, 4)},
with unweighted densities
448
17 , 447
17 , 446
17 , 452
17
< 28.
Every orbit satisfies κHaar(Wv17) ≤
27.928711 < 28 uniformly on u ∈[0, 1].
(3) Multi-Vertex Cluster and Bulk Decay: Larger vertex clusters suffer accelerating in-
ternal star absorption: the 3-vertex triangle cluster Wv46 has κunw = 1190/46 ≈25.870, 1D
vertex chains give 25, 2D planes give 20–160/7 ≈22.857, 3D slabs give 40/3 ≈13.333,
and radius-R lattice balls decay as κunw(BR) = O(R−1) →0 because bulk stars have
(ks, hs) = (8, 0) =⇒next(s) = 0.
Proof. To avoid interval wrapping on symmetric pairs (Ra = Rb) in 15 × 15 and 17 × 17 systems,
we rewrite max(Ra, Rb) = 1
2(Ra + Rb + |Ra −Rb|) and evaluate both the grouped linear defect
DV = 28 ∑Ri−∑m max(Ra, Rb) and every pair difference (ea−eb)T R directly via preconditioned
linear functionals wT x0 + (wT P)(1 −Ax0) ± ∥w∥1ε, eliminating correlation wrapping identically
on symmetric pairs. Running over 32 subintervals covering u ∈[0, 1] certifies (1) and (2) across all
5 perturbation orbits. Part (3) follows from exact L = 4 enumeration and Lean 4.36.0 Theorem 6,
plus bulk star saturation 16 −2(8) = 0 inside BR.
□


8
LLUIS ERIKSSON
Table 1. (8/8) Certified universal all-SU(N) conservation–cancellation laws and
continuous all-u ∈[0, 1] (r ∈[0, ∞]) block-optimality enclosures.
# Universal Law / Theorem
Exact Formula / Structure
Continuous All-u ∈[0, 1] Enclosure
1
Naive multi-block no-go
αnaive
V
= 1 + (8cs + 112cd −1) ¯RV
Exact for every finite V ⊂I12
2
Haar-cancellation master law
αHaar
V
=
1 + [(8cs+112cd−1) −
κHcd(1−6cs)] ¯RV
Wv16 attains κHaar = 28 identically
3
Star-incidence ceiling
k(16 −2k −h) ≤7(2k + h), eq. iff (1, 0) Sharp on all 32 (1, 0, 7) stars of Wv16
4
Wv32 2 × 2 Cramer proof
7RB −4RA = (3−13cs −103cd)/ det >
0
Exact ≥11/8; κ32 ≤27.037196 < 28
5
Wv32 spectral & CSB blowup
ρ(C32) > 9
2 cs + 36cd > ρ(C16)
Mres ≥1.141438×; CSB ≥1.510919×
6
Wv31 5 × 5 equitable proof
(28
−
κ31) ∑R
=
28(2R4+4R3−4R1−R0)
Margin
≥
0.060703;
κ31
≤
27.973991 < 28
7
Local deletion rigidity (Wv15)
Wv16
minus
any
1
link
(|V |=15,
κunw=392/15)
max κ15 ≤27.501206 < 28 (all u)
8
Local addition rigidity (Wv17) Wv16 plus any 1 link (4 orbits, best
452/17)
max κ17 ≤27.928711 < 28 (all 4 or-
bits)
Table 2. (8/8) Certified universal all-SU(N) frontier sweep across r = cs/cd along
αHaar
Wv16(cs, cd) = 1, proving κ32 < κ31 < 28 and α32 > α31 > 1 uniformly.
# Exact r
cd (lo) ρ16 (hi) ρ31 (lo) ρ32 (lo)
κ31 (hi)
κ32 (hi)
α31 (lo)
α32 (lo)
CSB,32
Regime
1
0
0.011904
0.3334
0.4001
0.4303
27.8977
26.9864
1.002002
1.020717
1.5298× Pure cd limit
2
1/2
0.011242
0.3373
0.4017
0.4323
27.8854
26.9810
1.002054
1.019081
1.5280× cd-dominated
3
1
0.010661
0.3412
0.4036
0.4346 27.8752 26.9766 1.002061 1.017680 1.5266× Large-N limit
4
6/5
0.010448
0.3428
0.4044
0.4355 27.8716 26.9751 1.002055 1.017173 1.5261× SU(2)/SU(3)
5
2
0.009684
0.3487
0.4079
0.4395
27.8596
26.9701
1.002002
1.015398
1.5245× Moderate cs/cd
6
5
0.007666
0.3680
0.4210
0.4541
27.8344
26.9608
1.001663
1.011009
1.5217× High cs/cd
7
10
0.005757
0.3916
0.4392
0.4740
27.8212
26.9578
1.001182
1.007318
1.5210× Very high r
8
100
0.001107
0.4742
0.5110
0.5516
27.8528
26.9840
1.000109
1.000824
1.5315× Near cs = 1/8
6. Certified Zero-Float Tables, Visual Peak Profile, and Zero-Axiom Lean 4
Kernel
All 24 rows of Tables 1–3 are certified by the standalone script code/certify_ym190.py, au-
dited via Python’s ast module to contain zero float literals, zero float() calls, and zero
numpy/scipy/math imports; every coupling ratio is an exact fractions.Fraction and every nu-
merical enclosure uses outward-rounded mpmath.iv (iv.dps = 28, mp.dps = 36) with Collatz–
Wielandt Perron–Frobenius enclosures and preconditioned Hansen–Neumann solvers, passing 4/4
pytest checks including out-of-table rational probes at r = 3/4 and r = 7/3. All 6 universal the-
orems in lean/Core.lean compile under lean.exe with -DwarningAsError=true (Lean 4.36.0),
zero imports, zero sorry, and literally zero axioms (does not depend on any axioms, without
even propext or Quot.sound).
7. Discussion and Implications for Constructive Lattice Yang–Mills
Our results reveal a clean structural mechanism governing multi-block Dobrushin–Shlosman
criteria on 4D D4 lattice gauge theory. By Theorem 2.1, raw block enlargement without Haar-
invariance cancellation is mathematically sterile (αnaive
V
< 1
⇐⇒
α1link < 1), whereas with
single-link Haar-invariance cancellation every finite block is scored by the single geometric-spectral
invariant κHaar(V ). Enlarging Wv16 to Wv31, Wv32, or multi-vertex clusters simultaneously erodes
κHaar(V ) below 28 (Theorems 3.1–5.1) and inflates both ρ(CV ) and the block-Poincaré constant
CSB ∝
√
|V |/(1 −ρ(CV )) by > 51%, directly explaining why larger blocks fail to advance zero-seed
mass-gap thresholds on 4D D4 [9, 8]. Pushing constructive uniqueness beyond the Wv16 frontier


UNIVERSAL Wv16 BLOCK-SIZE OPTIMALITY PEAK ON 4D D4 YANG–MILLS
9
Table 3. (8/8) Certified block-size optimality landscape on 4D D4 at the large-N
frontier r = cs/cd = 1 (cs = cd ≈0.010662), showing the sharp unique peak at
Wv16(v) (|V | = 16).
#
Block V ⊂I12
|V |
κunw (exact)
κHaar (hi)
ρ(CV ) (hi)
αHaar
V
(lo)
CSB/CSB,16
Structure
1
1-link
1
0
0.0000
0.0000
1.279437
0.2029×
Dobrushin baseline
2
2-link pair
2
7
7.0001
0.0427
1.218914
0.2932×
Single internal pair
3
Link +8 partners (V9)
9
88/9
11.1745
0.2006
1.207884
0.6808×
Hub deg 8, rim 1
4
Wv15 (Wv16 −1 link)
15
392/15
26.3757
0.3191
1.023791
0.9523×
Deletion defect
5
Wv16(v) [PEAK]
16
28
28.0001
0.3412
0.999999
0.9999×
Transitive 4-reg.
6
Wv17 (Wv16 + 1 link)
17
452/17
27.0063
0.3454
1.015049
1.0340×
Best (1, 4) orbit
7
Wv31(e12) [5-class]
31
840/31
27.8752
0.4037
1.002061
1.4630×
Link-bridge (kcov=31)
8
Wv32(e0) [2-class]
32
53/2
26.9766
0.4347
1.017680
1.5266×
C0-bridge (kcov=2)
|V |
κHaar
(a) Optimality Peak at Wv16 (r = 1)
28
1
9
16
31
32
8
16
24
Wv16
Wv31
Wv32
V9
Wv15
u
αV −1
(b) Suboptimality Across u ∈[0, 1]
0
0.25
0.50
0.75
1
0.005
0.010
0.015
0.020
Wv32 (> 0 ∀u < 1)
Wv31 (> 0 ∀u < 1)
Wv16 baseline (0)
Figure 1. (a) Resolvent-weighted Haar-pair density κHaar(V ) vs. block size |V |
at the large-N frontier r = 1 (Table 3), displaying the sharp peak κHaar = 28 at
Wv16(v). (b) Universal contraction excess αHaar
V
−1 > 0 of Wv32 and Wv31 across
the entire compactified Wv16 frontier u =
8cs
8cs+84cd ∈[0, 1] (Table 2).
therefore requires genuinely new single-link or multi-link cancellation mechanisms (such as higher-
order non-linear block couplings or multiscale renormalization group steps [5]) rather than linear
enlargement of the Dobrushin–Shlosman block V . Establishing whether sup1≤|V |<∞κunw(V ) = 28
holds globally over all arbitrary finite subsets V ⊂I12 (as supported by all local perturbations,
slices, and stochastic hill-climbing audits) remains an attractive open extremal hypergraph problem
on D4.
References
1. Dominique Bakry, Ivan Gentil, and Michel Ledoux, Analysis and geometry of Markov diffusion operators,
Grundlehren der mathematischen Wissenschaften, vol. 348, Springer, Cham, 2014.
2. Abraham Berman and Robert J. Plemmons, Nonnegative matrices in the mathematical sciences, SIAM, Philadel-
phia, 1994.
3. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2957.
4.
, Average plaquette of SU(2) gauge theory on a body-centered hypercubic lattice, Physical Review Letters
52 (1984), no. 6, 403–406.
5. Sourav Chatterjee, Rigorous solution of strongly coupled SO(n) lattice gauge theory in the large n limit, Commu-
nications in Mathematical Physics 366 (2019), no. 1, 203–268.
6. Roland L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of
its regularity, Theory of Probability and Its Applications 13 (1968), no. 2, 197–224.


10
LLUIS ERIKSSON
7. Roland L. Dobrushin and Senya B. Shlosman, Constructive criterion for the uniqueness of Gibbs field, Statistical
Physics and Dynamical Systems, Birkhäuser, Boston, 1985, pp. 347–370.
8. Lluís Eriksson, Uniform all-n (∀n ≥11) infinite-family zero-seed mass gap theorem for four-dimensional D4
SU(n) heat-kernel Yang–Mills via vertex-star wv16 cancellation and one-sided hrem Jensen tilt, AI Research
Repository (airr.science), Paper ID ARR-2026-3RM02XEQ7S92E8BA, 2026.
9.
, Vertex-star wv16 Dobrushin–Shlosman condition cv on four-dimensional D4: Eliminating all (4, 0) bound-
ary stars, convex zq-variance bounds, and shattering the ⟨cos ψ⟩= 1/12 mass-gap ceiling for SU(2) Wilson
Yang–Mills, AI Research Repository (airr.science), Paper ID ARR-2026-195A26E9CW9HSA2R, 2026.
10. Hans-Otto Georgii, Gibbs measures and phase transitions, 2nd ed., De Gruyter, Berlin, 2011.
11. Chris Godsil and Gordon Royle, Algebraic graph theory, Graduate Texts in Mathematics, vol. 207, Springer, New
York, 2001.
12. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

