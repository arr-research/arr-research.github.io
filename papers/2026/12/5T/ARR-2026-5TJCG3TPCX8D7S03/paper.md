# Sharpened Uniform All-N (forall N >= 11) Infinite-Volume Mass Gaps on Four-Dimensional D4 SU(N) Heat-Kernel Yang-Mills via Exact Homogeneous-Degree Moments, Convex Binary-Entropy Tails, and Perron-Frobenius 3-Block Spectral Gaps

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-5TJCG3TPCX8D7S03 v1  
**Date:** 2026-12-03

## Abstract

We establish a sharply strengthened hierarchy of uniform all-N (forall N >= N_0) zero-seed infinite-volume mass-gap theorems for four-dimensional reflection-positive D_4 SU(N) heat-kernel lattice Yang-Mills theory at unit spacing a = 1, pushing the uniform 't Hooft heat-kernel threshold tau(N) = ln N + C_0 strictly below C_0 = 3 for every N >= 12 and down to C_0 = 2.703 for every N >= 100. First, we prove an exact SU(N) = U(N) homogeneous-degree no-collision identity showing ||Tr U||_{L^{2k}(SU(N))} <= (k!)^{1/(2k)} and ||Tr(U^2)||_{L^{2k}(SU(N))} <= (2^k k!)^{1/(2k)} for every k >= 1 and every N >= 2, together with exact subfactorial adjoint moments (9^{1/4}, 265^{1/6} for N >= 6) and a zero-subtraction degree >= 3 generating-function identity that splits all five degree-2 irreps out of the Lichnerowicz shift C_0 -> C_0 - ln(q-1). Second, we separate r = 2, 3, 4, 5 explicitly and prove strict convexity f_N''(x) > 0 and left-endpoint monotonicity h'(x) >= 1 - ln(4/3) + C > 0.7123 + C for the binary-entropy tail on [6/N, 1/2]. Third, we combine Z_N N-ality odd-moment vanishing on L^q(1 + delta_F) (q < N_0), degree-3 telescoping with exact rational asymmetric Holder exponents, and a Parseval L^2(Haar) remainder-gradient bound. Fourth, we prove entrywise monotonicity of the 3x3 Peter-Weyl matrix B_23(N) for N >= 7, yielding a uniform Perron-Frobenius 3-block spectral-gap floor lam_pure/N >= 0.9865 (forall N >= 11). On 4D D_4 W_{v16}, we certify alpha_{W_{v16}}(N) < 1 and an exponential mass gap for every N >= N_0 at C_0 = 3.013 (N >= 11, -0.427 vs prior 3.44), 2.992 (N >= 12), 2.946 (N >= 13), 2.882 (N >= 15), 2.808 (N >= 20), 2.760 (N >= 30), 2.728 (N >= 50), and 2.703 (N >= 100). Verified by a zero-float outward-rounded mpmath.iv certifier and a literally zero-axiom Lean 4.36.0 kernel.

---

SHARPENED UNIFORM ALL-N (∀N ≥11) INFINITE-VOLUME MASS GAPS
ON FOUR-DIMENSIONAL D4 SU(N) HEAT-KERNEL YANG–MILLS VIA
EXACT HOMOGENEOUS-DEGREE MOMENTS, CONVEX
BINARY-ENTROPY TAILS, AND PERRON–FROBENIUS 3-BLOCK
SPECTRAL GAPS
LLUIS ERIKSSON
Abstract. We establish a sharply strengthened hierarchy of uniform all-N (∀N ≥N0) zero-seed
infinite-volume mass-gap theorems for four-dimensional reflection-positive D4 SU(N) heat-kernel
lattice Yang–Mills theory at unit spacing a = 1, pushing the uniform ’t Hooft heat-kernel threshold
τ(N) = ln N+C0 strictly below C0 = 3 for every N ≥12 and down to C0 = 2.703 for every N ≥100.
Four new uniform-in-N analytic theorems drive this advance. First, we prove an exact SU(N) =
U(N) homogeneous-degree no-collision identity showing that ∥Tr U∥L2k(SU(N)) ≤(k!)1/(2k) and
∥Tr(U 2)∥L2k(SU(N)) ≤(2kk!)1/(2k) hold for every k ≥1 and every N ≥2 without any k ≤N
restriction, together with exact subfactorial adjoint moments (∥χadj∥L4 = 91/4, ∥χadj∥L6 = 2651/6
for all N ≥6). Combined with an exact zero-subtraction degree-≥3 generating-function identity,
this splits all five degree-2 irreps {adj, Sym2, Sym2, Λ2, Λ2} out of the Lichnerowicz hypercontractive
shift C0 7→C0 −ln(q −1). Second, we separate exterior powers r = 2, 3, 4, 5 explicitly and prove
strict convexity f ′′
N(x) > 0 and left-endpoint monotonicity h′(x) ≥1 −ln(4/3) + C > 0.7123 + C
for the exact binary-entropy tail on [6/N, 1/2] (N ≥max(N0, 12)). Third, we combine ZN N-ality
odd-moment vanishing on Lq(1+δF ) (q < N0), degree-3 telescoping with exact rational asymmetric
Hölder exponents, and a Parseval L2(Haar) remainder-gradient operator bound. Fourth, we prove
entrywise monotonicity of the 3 × 3 Peter–Weyl L = 2 →L ≥3 matrix B23(N) for N ≥7, yielding
a uniform Perron–Frobenius 3-block Schur spectral-gap floor λpure/N ≥0.9865 (∀N ≥11). On 4D
D4 Wv16, we certify αWv16(N) < 1 and an exponential mass gap for every N ≥N0 at C0 = 3.013
(N ≥11, −0.427 vs. prior 3.44), 2.992 (N ≥12, −0.448), 2.946 (N ≥13), 2.882 (N ≥15), 2.808
(N ≥20), 2.760 (N ≥30), 2.728 (N ≥50), and 2.703 (N ≥100). All 24 table rows and 5 algebraic
theorems are verified by a zero-float outward-rounded mpmath.iv certifier and a literally zero-axiom
Lean 4.36.0 kernel.
1. Introduction and Main Uniform All-N Mass-Gap Theorem
In four-dimensional lattice gauge theory at unit spacing a = 1, establishing an explicit, uniform-
in-N strong-coupling region in which the infinite-volume Gibbs measure of SU(N) Yang–Mills
theory is unique, reflection positive, and possesses a strictly positive Osterwalder–Schrader mass gap
for every N ≥N0 simultaneously is a central benchmark of constructive gauge theory [11, 10, 3, 4].
On the four-dimensional D4 root lattice (24 nearest neighbors per site, 8 triangular plaquettes per
link, 12-color monochromatic decimation into the independent color-0 sublattice I12), the reflection-
positive heat-kernel (Villain–Menotti–Onofri) lattice action [10] assigns to each triangular plaquette
t with holonomy Wt ∈SU(N) the Boltzmann weight
Kt(Wt) :=
X
R∈\
SU(N)
dR e−tC2(R) χR(Wt) = 1 + δF (Wt) + δrem(Wt),
(1)
where dR = dim R, C2(R) is the quadratic Casimir under the Hilbert–Schmidt inner product
⟨X, Y ⟩HS = Tr(X†Y ) on su(N) with C2(F) = (N2 −1)/N and RicSU(N) = N/2, δF (W) :=
Date: December 3, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-5TJCG3TPCX8D7S03 v1  [Mathematical Physics]  3 Dec 2026


2
LLUIS ERIKSSON
2Ne−tC2(F) Re Tr(W), and δrem(W) := P
R/∈{1,F, ¯F} dRe−tC2(R)χR(W). In the ’t Hooft scaling
t = τ(N)
N
= ln N + C0
N
,
γ(N) :=
1
2Nt =
1
2(ln N + C0),
(2)
the prior infinite-family theorem [6] proved uniform Wv16 contraction αWv16(N) < 1 for every
N ≥11 at C0 = 3.44 (3.06 for N ≥20, 2.96 for N ≥50), using r ≤3 exterior-power splitting,
2-block Courant–Fischer spectral gaps, and unsplit Lichnerowicz hypercontractivity on δrem.
The primary bottleneck in [6] was twofold: (i) the five degree-2 irreps adj, Sym2, Sym2, Λ2, and
Λ2 dominated the shifted hypercontractive norm ∥δrem∥Lq because shifting C0 7→C0 −ln(q −1)
artificially inflated their O(e−2C0) weights by (q−1)2–(q−1)4; and (ii) for r ≥4 exterior powers, the
coarse +1 Stirling envelope and 2-block Courant–Fischer ceiling C2(L = 2) ≈2N wasted substantial
spectral and entropic slack. In this work we eliminate all of these bottlenecks simultaneously via
four new uniform-in-N theorems (Theorems 2.1–4.1), yielding our main infinite-family theorem.
Theorem 1.1 (Sharpened Uniform All-N Mass-Gap Hierarchy on 4D D4 SU(N) Heat-Kernel).
Consider the 4D D4 reflection-positive SU(N) heat-kernel lattice Yang–Mills theory at unit lattice
spacing a = 1 with parameter t ≥(ln N + C0)/N (equivalently γ ≤
1
2(ln N+C0)). For each threshold
pair (N0, C0) in Table 2—in particular,
∀N ≥11 :
C0 = 3013
1000 = 3.013
(αWv16(N) ≤0.953197 < 1, mDS ≥0.023967),
(3)
∀N ≥12 :
C0 = 374
125 = 2.992 < 3
(αWv16(N) ≤0.952820 < 1, mDS ≥0.024164),
(4)
∀N ≥20 :
C0 = 351
125 = 2.808
(αWv16(N) ≤0.985121 < 1, mDS ≥0.007495),
(5)
∀N ≥50 :
C0 = 341
125 = 2.728
(αWv16(N) ≤0.972326 < 1, mDS ≥0.014032),
(6)
∀N ≥100 :
C0 = 2703
1000 = 2.703
(αWv16(N) ≤0.925593 < 1, mDS ≥0.038660),
(7)
the 16-link vertex-star Dobrushin–Shlosman Condition CV on the color-0 decimated effective mea-
sure satisfies αWv16(N) < 1 uniformly for every integer N ≥N0. Consequently, the infinite-volume
Gibbs state is unique, Osterwalder–Schrader reflection positive, and has a strictly positive mass gap
m(N) ≥mDS > 0 at unit lattice spacing a = 1.
Remark 1.2 (Fixed Lattice Spacing Scope). Every bound in Theorem 1.1 is proved strictly at
fixed unit lattice spacing a = 1 in the strong-coupling heat-kernel regime t ≥(ln N + C0)/N
(γ(N) ≲
1
2 ln N ). No continuum a →0 reconstruction is claimed.
2. Exact SU(N) = U(N) Homogeneous-Degree Moments and Zero-Subtraction
Degree-2 Splitting
A common misconception when bounding character Lq norms on SU(N) is that Diaconis–
Shahshahani Gaussian moment bounds [2] fail once k ≥N because of det(U) = 1 determinant
invariants. For homogeneous degree-k polynomials paired with their complex conjugates, the exact
opposite is true.
Theorem 2.1 (Exact SU(N) = U(N) Homogeneous-Degree No-Collision Moments and Degree-2
Splitting). Let dU denote normalized Haar measure on SU(N).
(1) Exact SU(N) = U(N) Moment Equality: For every homogeneous symmetric polynomial
P ∈Λm of degree m ≥1 in the eigenvalues of U and every N ≥2,
Z
SU(N)
|P(U)|2 dU =
Z
U(N)
|P(U)|2 dU =
X
λ⊢m, ℓ(λ)≤N
|cλ|2 ≤
X
λ⊢m
|cλ|2,
(8)


SHARPENED UNIFORM ALL-N MASS GAP ON 4D D4 SU(N) HEAT-KERNEL YANG–MILLS
3
where P = P
λ⊢m cλsλ is the Schur expansion of P. In particular, for every k ≥1 and
every N ≥2:
Z
SU(N)
| Tr U|2k dU ≤k!,
Z
SU(N)
| Tr(U 2)|2k dU ≤2kk!.
(9)
(2) Unshifted Degree-2 Character Lq Bounds: For every N ≥4 we have ∥χadj∥L4 = 91/4,
for every N ≥6 we have ∥χadj∥L6 = 2651/6, and for every integer q ≥2 and every N ≥2
(with non-integer q > 2 handled by log-convex Lyapunov interpolation between consecutive
integers),
∥χadj∥Lq ≤(q!)1/q + 1,
(10)
while for every N ≥2 and every even q = 2k ≥4 (and odd q by log-convex Lyapunov
interpolation between q −1 and q + 1),
max
 ∥χSym2∥L2k, ∥χΛ2∥L2k

≤1
2

((2k)!)1/(2k) + (2kk!)1/(2k)
.
(11)
(3) Zero-Subtraction Degree-≥3 Generating-Function Remainder: Let U1, U2 ∈(0, 1),
set A0 := 1 + 2U1 + 3U 2
1 , A1 :=
4U3
1
(1−U1)2 , B1 := 2U2, B2 :=
3U2
2
(1−U2)2 , and let 1 +
E≥3 ≥Q⌊N/2⌋
r=3 (1 −Ur)−2.
Then removing the 8 irreps of fundamental-box degree ≤2
({1, F, ¯F, adj, Sym2, Sym2, Λ2, Λ2}) satisfies the exact zero-subtraction identity
(A0 + A1)(1 + B1 + B2)(1 + E≥3) −(A0 + B1) = A1 + (2U1 + 3U 2
1 + A1)B1
+ (A0 + A1)B2 + (A0 + A1)(1 + B1 + B2)E≥3.
(12)
Proof. For (1), expand P(U) = P
λ⊢m, ℓ(λ)≤N cλsλ(U) in polynomial irreducible characters of U(N).
Two U(N)-irreps Vλ, Vµ (λ, µ ⊢m, ℓ(λ), ℓ(µ) ≤N) restrict to isomorphic SU(N)-irreps if and only if
λi−µi = c (1 ≤i ≤N) for some c ∈Z. Summing over i = 1, . . . , N yields cN = |λ|−|µ| = m−m =
0 =⇒c = 0 (formalized constructively in Lean 4.36.0 Theorem 2), so all distinct partitions of m
remain pairwise orthogonal on SU(N). Parseval’s identity on SU(N) therefore coincides identically
with U(N), proving (8).
Setting P = pk
1 = (Tr U)k gives P
λ⊢k(fλ)2 = k! by the Robinson–
Schensted correspondence [12], while setting P = pk
2 = (Tr U 2)k gives ⟨pk
2, pk
2⟩Λ = z(2k) = 2kk! in
the Hall inner product [9], proving (9).
For (2), χadj(U) = | Tr U|2 −1. By (8), for N ≥2k, E[| Tr U|2j] = j! for all 0 ≤j ≤k, so
E[χ4
adj] = P4
j=0
 4
j

(−1)4−jj! = !4 = 9 (N ≥4) and E[χ6
adj] = !6 = 265 (N ≥6, Lean 4.36.0
Theorem 2). For general q ≥2, Minkowski’s inequality and (9) give ∥χadj∥Lq ≤∥| Tr U|2∥Lq + 1 =
∥Tr U∥2
L2q +1 ≤(q!)1/q+1. Likewise χSym2 /Λ2(U) = 1
2((Tr U)2±Tr(U 2)), so Minkowski’s inequality
with (9) yields ∥χSym2 /Λ2∥L2k ≤1
2(∥(Tr U)2∥L2k + ∥Tr(U 2)∥L2k) = 1
2(∥Tr U∥2
L4k + ∥Tr(U 2)∥L2k) ≤
1
2(((2k)!)1/(2k) + (2kk!)1/(2k)), proving (11).
For (3), in the Weyl-dimension factorized generating function P
R d2
Re−2τC2(R)/N ≤Q⌊N/2⌋
r=1 (1 −
Ur)−2 [6], the r = 1 factor (1 −U1)−2 = P∞
k=0(k + 1)U k
1 = A0 + 4U3
1 −3U4
1
(1−U1)2
≤A0 + A1 collects
{1, F, ¯F, adj, Sym2, Sym2} in A0, while the r = 2 factor (1 −U2)−2 ≤1 + B1 + B2 collects {Λ2, Λ2}
in B1. Expanding (A0 + A1)(1 + B1 + B2)(1 + E≥3) and cancelling A0 + B1 gives (12) identically
(Lean 4.36.0 Theorem 1), with every remaining term strictly non-negative.
□
Applying Theorem 2.1 directly to the heat-kernel remainder δrem = δdeg 2 + δdeg≥3 splits the Lq
norm at Cq := C0 −ln(q −1) as
∥δrem∥Lq ≤wadj∥χadj∥Lq + 2(wSym2 + wΛ2)∥χSym2 /Λ2∥Lq + B0,deg≥3(Cq),
(13)


4
LLUIS ERIKSSON
where the unshifted, strictly monotone-decreasing-in-N (N ≥N0) degree-2 L2-weights are
wadj = e−2C0,
wSym2 = 1
2

1 + 1
N0

e−2C0,
wΛ2 = 1
2 exp
 2
N0
+ 4
N2
0

ln N0 −2C0

1 −1
N0
−2
N2
0

.
At q = 2, Peter–Weyl orthogonality sharpens (13) to
 w2
adj + 2w2
Sym2 + 2w2
Λ2 + B0,deg≥3(C0)21/2.
For gradient norms
√
N∥∇aδrem∥Lq (q ≥3), the five degree-2 irreps avoid the s-shift completely:
since C2(R)/N ≤c2,max := 2(1 + 1/N0) and ρLS ≥N/2 [1], Lichnerowicz hypercontractivity yields
√
N∥∇aχR∥Lq ≤
 1 −N−2
0
−1/2p
C2(R)/N (q −1)C2(R)/N,
while on χadj = | Tr U|2 −1 the Leibniz rule |∇aχadj| ≤2| Tr U| |∇a Tr U| and Cauchy–Schwarz
give
√
N∥∇aχadj∥Lq ≤2∥Tr U∥L2q
√
N∥∇a Tr U∥L2q ≤2(q!)1/(2q)(2q −1) (using
√
N∥∇a Tr U∥L2 =
p
NC2(F)/(N2 −1) = 1 and C2(F)/N < 1). For the degree-≥3 remainder δdeg≥3, the elementary
inequality xe−2sx ≤(2se)−1 (x, s > 0) yields for every auxiliary shift s ∈(0, Cq):
X
R∈deg≥3
d2
R
NC2(R)
N2 −1 e−2(ln N+Cq)C2(R)/N ≤B0,deg≥3(Cq −s)2
(1 −N−2
0 ) · 2se ,
(14)
which is minimized over the exact rational grid s ∈{ 2
25, 9
50, 7
20, 3
5, 19
20, 27
20}.
3. Explicit r = 2, 3, 4, 5 Splitting and Convex Binary-Entropy Exterior-Power Tail
To bound the exterior-power generating-function tail E≥3 uniformly for all N ≥N0 ≥11 without
+1 Stirling bloat, we separate r ∈{2, 3, 4, 5} explicitly and prove exact convexity and monotonicity
on 6 ≤r ≤⌊N/2⌋.
Theorem 3.1 (Monotone r = 2, . . . , 5 Splitting and Convex Binary-Entropy Tail on [6/N, 1/2]).
Let N ≥N0 ≥10 and C > 0, with τ(N) = ln N + C.
(1) For each r ∈{2, 3, 4, 5}, the r-th fundamental weight Ur(N; C) := d2
Λre−2τ(N)C2(Λr)/N
satisfies
Ur(N; C) ≤
1
(r!)2 exp
2r(r −1)
N0
+ 2r2
N2
0

ln N0 −2C

r −r(r −1)
N0
−r2
N2
0

,
(15)
which is strictly decreasing in N ≥N0 for all N0 ≥10.
(2) For 6 ≤r ≤⌊N/2⌋(empty for N = 11; present for N ≥N6 := max(N0, 12)), set
x = r/N ∈[6/N, 1/2] and define
fN(x) := −(1 −x) ln N −ln x −1 −x
x
ln(1 −x) −C(1 −x).
(16)
Then dΛre−τ(N)C2(Λr)/N ≤erfN(r/N), fN is strictly convex on (0, 1/2] (f′′
N(x) > 0), and
h(x) := f6/x(x) satisfies
h′(x) ≥1 −ln
4
3

+ C > 2
3 + C > 0
∀x ∈(0, 1/2].
(17)
Hence fN(x) ≤M6(N6; C) := max
 fN6(6/N6), fN6(1/2)

uniformly for all N ≥N6 and
6 ≤r ≤⌊N/2⌋. Whenever M6 < 0 and e12M6 < 1,
⌊N/2⌋
Y
r=6
(1 −Ur)−2 ≤1 + Ep6,
Ep6 := L6eL6,
L6 :=
2e12M6
(1 −e2M6)(1 −e12M6).
(18)


SHARPENED UNIFORM ALL-N MASS GAP ON 4D D4 SU(N) HEAT-KERNEL YANG–MILLS
5
Proof. For (1),
 N
r

≤Nr/r! and C2(Λr)/N = r(N−r)(N+1)
N2
= r−r(r−1)
N
−r2
N2 (exact identity verified
in Lean 4.36.0 Theorem 3). Thus the exponent of N in N2re−2(ln N)C2(Λr)/N is
  2r(r−1)
N
+ 2r2
N2

ln N.
Since
d
dN
  ln N
N

= 1−ln N
N2
< 0 and
d
dN
  ln N
N2

= 1−2 ln N
N3
< 0 for all N ≥3, while C2(Λr)/N is strictly
increasing in N, (15) is strictly decreasing in N ≥N0.
For (2),
 N
r

≤eNH2(x) with H2(x) = −x ln x −(1 −x) ln(1 −x), and C2(Λr)/N = r(N−r)(N+1)
N2
>
r(1 −x), giving dΛre−τC2(Λr)/N ≤erfN(x). Differentiating g(x) := −ln x −1−x
x ln(1 −x) twice gives
g′(x) = ln(1−x)
x2
(exact cancellation of ±1/x) and
f′′
N(x) = g′′(x) = ϕ(x)
x3 ,
ϕ(x) := −2 ln(1 −x) −
x
1 −x.
Since ϕ(0) = 0 and ϕ′(x) =
1−2x
(1−x)2 > 0 on (0, 1/2), we have ϕ(x) > 0 on (0, 1/2], proving strict
convexity f′′
N(x) > 0. Therefore maxx∈[6/N,1/2] fN(x) = max(fN(6/N), fN(1/2)). For the right
endpoint, fN(1/2) = −1
2 ln N + 2 ln 2 −1
2C is manifestly decreasing in N. For the left endpoint,
h(x) = f6/x(x) = x ln(6/x) −ln 6 −1−x
x ln(1 −x) −C(1 −x) has derivative
h′(x) = ln
6
x

−1 + ln(1 −x) + x
x2
+ C.
Because ln(1−x)+x
x2
= −P∞
n=0
xn
n+2 is strictly decreasing on (0, 1/2], it attains its minimum 4(ln 1
2 +
1
2) = 2 −4 ln 2 at x = 1/2, while ln(6/x) −1 ≥ln 12 −1. Adding gives h′(x) ≥ln 12 + 1 −4 ln 2 +
C = 1 −ln(4/3) + C >
2
3 + C (since e1/3 > 1 + 1
3 +
1
18 =
25
18 >
4
3, Lean 4.36.0 Theorem 4).
Thus fN(6/N) = h(6/N) is strictly decreasing in N ≥N6, proving fN(x) ≤M6(N6; C). Finally,
Ur ≤e2rM6 yields
ln
⌊N/2⌋
Y
r=6
(1 −Ur)−2 ≤2
∞
X
m=1
∞
X
r=6
e2mrM6 = 2
∞
X
m=1
e12mM6
1 −e2mM6 ≤
2e12M6
(1 −e2M6)(1 −e12M6) = L6,
and eL6 −1 ≤L6eL6 = Ep6 proves (18).
□
4. Uniform All-N ZN N-ality, Degree-3 Telescoping, Parseval Gradients, and
Perron–Frobenius 3-Block Spectral Gaps
We combine the degree-2-split norms of Sections 2–3 with four further uniform-in-N ingredients
on the color-0 decimated 4D D4 Wv16 effective interaction [6, 5]:
Theorem 4.1 (Uniform All-N ZN Moments, Parseval L2-Gradient, and Perron–Frobenius 3-Block
Gap). Let N ≥N0 ≥11 and t = (ln N + C0)/N.
(1) Exact ZN Odd-Moment Vanishing on 1 + δF and Degree-3 Telescoping: For every
odd k with 1 ≤k < N (whether N is even or odd),
R
SU(N)
Qk
a=1 δF (USa) dU = 0 identically
because every monomial has odd ZN N-ality m with |m| ≤k < N, hence m̸ ≡0 (mod N).
Consequently: (a) for every even q < N0, ∥1+δF ∥q
Lq = Pq/2
j=0
  q
2j

∥δF ∥2j
L2j (with exact Gauss-
ian moments E[(2 Re Tr U)2j] = (2j)!/j! for 2j < N0); and (b) in the degree-3 telescoping
of NZ1F,L2 (respectively degree-2 telescoping of N3/2y1F,L2), all triple-fundamental inte-
grals
R
δF (USa)δF (USb)δF (USc) dU and
R
δF (∇δF )δF dU vanish identically for all N ≥4.
Each remaining term is bounded via exact rational asymmetric Hölder exponents pi ∈Q≥2
(P p−1
i
≤1) and log-convex Lyapunov interpolation on q ∈[2, 12].
(2) Exact Parseval L2(Haar) Remainder-Gradient Bound: For every unit X ∈su(N)
(∥X∥HS = 1), writing Cq := C0 −ln(q −1), τq := ln N + Cq, and tq := τq/N (q ≥2), the


6
LLUIS ERIKSSON
shifted gradient multiplier obeys for every irrep R /∈{1, F, ¯F}:
√
N∥dπR(X)∥ope−tqC2(R) ≤M1,rem(q) := max

2e( 1
2 −x2) ln N0−Cqx2, √x3 e(1−x3) ln N0−Cqx3
(19)
whenever 2τqx3 ≥1 (and with √x3e−τqx3 replaced by (2τq)−1/2e−1/2 if 2τqx3 < 1), where
x2 := 2(1−N−1
0 −2N−2
0 ) and x3 := 3(1−2N−1
0 −3N−2
0 ). By Peter–Weyl Parseval orthogonal-
ity and Nelson hypercontractivity on the convolution h(U) :=
R
SU(N)(∇Xδrem)(vU †)G(v) dv,
∥
√
N h∥L2(SU(N)) ≤min
 B1,rem,
√
N(q), M1,rem(q)

∥G∥Lq′(SU(N))
1
q + 1
q′ = 1

,
(20)
which replaces the L∞norm
√
NZ1rem,∇by the sharper L2(Haar) norm
√
NZ1rem,∇,L2 in
the same-staple covariance without introducing any P
R d2
R divergence.
(3) Uniform Perron–Frobenius 3-Block Gap: For the single-link fundamental-mode Gibbs
measure dν1(U) ∝eH1(U) dU (H1(U) = 2 Re Tr(UC) with ∥H1∥∞≤8xF , ∥H1∥L2 ≤4
√
2
N xF ,
hence ∥C∥HS ≤
4
√
N xF and ∥CV ∥HS = N2−1
2N ∥C∥HS ≤2
√
N xF ), the Peter–Weyl 3-block
decomposition 1⊥= H1⊕H2⊕H≥3 has exact ZN center-parity diagonal vanishing δ11(N) =
δ22(N) = 0 for all N ≥6 [7], with uniform off-diagonal couplings
β12(N)
N
≤2
N0
s
4 +
2
N2
0 −1 xF ,
β23(N)
N
≤2
s
λmax(B23(N0))
N0
xF ,
(21)
where B23(N) > 0 is the explicit 3 × 3 symmetric L = 2 →L ≥3 Peter–Weyl coupling
matrix [7] whose every entry is strictly decreasing in N ≥7.
Writing a1 := 1 −N−2
0 ,
a3 := x3 −4xF > a1, and a2,eﬀ:= x2 −(β23/N)2/(a3 −a1) > 0, the exact 3-block Schur
complement yields
λ1(ν1)
N
≥λpure/N := a1 + a2,eﬀ−
p
(a2,eﬀ−a1)2 + 4(β12/N)2
2
,
(22)
and Holley–Stroock perturbation by Hrem [8] gives λ1(µ)/N ≥cgap := e−osc(Hrem) λpure/N.
Proof. Part (1) follows directly from invariance of Haar measure under the center shift U 7→
e2πi/NU: every monomial Qk
a=1 Tr(U σaSσa
a ) (σa ∈{±1}) acquires phase e2πim/N with m = P σa
odd and |m| ≤k < N, so m̸ ≡0 (mod N) and the integral vanishes.
For (2), every degree-2 irrep R ∈{adj, Sym2, Λ2} is a subrepresentation of F ⊗¯F or F ⊗F,
so ∥dπR(X)∥op ≤2∥X∥op ≤2∥X∥HS = 2; since C2(R)/N ≥x2 > 1/2,
√
N · 2e−tqC2(R) ≤
2e( 1
2 −x2) ln N0−Cqx2 is strictly decreasing in N ≥N0. For any R with x := C2(R)/N ≥x3 > 1,
the Casimir identity P
a(−dπR(Ta)2) = C2(R)I implies ∥dπR(X)∥op ≤
p
C2(R) =
√
Nx, so
√
N∥dπR(X)∥ope−tqC2(R) ≤√x e(1−x) ln N−Cqx, which is strictly decreasing in x ≥x3 when 2τqx3 ≥
1 (else maximized at x∗= (2τq)−1) and in N ≥N0 since 1 −x3 < 0, proving (19). For the con-
volution h(U) =
R
SU(N)(∇Xδrem)(vU †)G(v) dv, the R-th Peter–Weyl matrix Fourier coeﬀicient is
bh(R) = e−tC2(R)dπR(X) bG(R) (R ∈rem). By Parseval’s identity on SU(N),
∥
√
N h∥2
L2(SU(N)) =
X
R∈rem
dR Ne−2tC2(R)∥dπR(X) bG(R)∥2
HS
≤M1,rem(q)2 X
R∈rem
dR e−2(t−tq)C2(R)∥bG(R)∥2
HS.
Since t−tq = ln(q−1)
N
and ρLS(SU(N)) ≥N/2 [1], Nelson hypercontractivity on e−(t−tq)(−∆) : Lq′ →
L2 (e2ρLS(t−tq) ≥q −1 = 2−1
q′−1) bounds the second sum by ∥G∥2
Lq′, while Hölder’s inequality directly
gives the alternative bound B1,rem,
√
N(q)∥G∥Lq′; taking the minimum proves (20).


SHARPENED UNIFORM ALL-N MASS GAP ON 4D D4 SU(N) HEAT-KERNEL YANG–MILLS
7
For (3), Theorem 2.2 of [7] gives β12(N)2 ≤
2(2N2−1)
N(N2−1) ∥CV ∥2
HS ≤
4
N2
 4 +
2
N2−1

N2x2
F (using
4(N2 −1) + 2 = 2(2N2 −1), Lean 4.36.0 Theorem 5). For B23(N) (N ≥7) with dadj = N2 −1,
dS = N(N+1)
2
, dΛ = N(N−1)
2
, d2;1 = N(N+2)(N−1)
2
, d11;1 = N(N−2)(N+1)
2
, dS3 = N(N+1)(N+2)
6
, dH =
N(N2−1)
3
, dΛ3 = N(N−1)(N−2)
6
, every entry
B00(N) = 4(N + 1)
N(N + 2) + 4(N −1)
N(N −2),
B11(N) =
N + 1
(N + 2)(N −1) +
3
2(N −1) +
3
N + 2,
B22(N) =
N −1
(N −2)(N + 1) +
3
2(N + 1) +
3
N −2,
B01(N) =
2(N + 1)
(N + 2)
p
N(N −1)
,
B02(N) =
2(N −1)
(N −2)
p
N(N + 1)
,
B12(N) =
3
2
√
N 2 −1
,
is strictly positive and strictly decreasing in N ≥7: indeed (N + 2)N(N + 2) < (N + 1)2(N + 3)
for all N ≥1 (Lean 4.36.0 Theorem 5), while
d
dN ln B01(N) =
1
(N + 1)(N + 2) −
2N −1
2N(N −1) < 0,
d
dN ln B02(N) = −
1
(N −1)(N −2) −
2N + 1
2N(N + 1) < 0
for all N ≥3, and the remaining fractions in B00, B11, B22, B12 have strictly negative derivatives for
N ≥7. By Perron–Frobenius monotonicity for entrywise non-negative matrices, λmax(B23(N)) ≤
λmax(B23(N0)) for all N ≥N0, proving (21). Let M3,unif(N0) be the uniform 3 × 3 tridiagonal
matrix with diagonal (a1, x2, a3) and off-diagonals −βhi
12/N0 and −βhi
23/N0. Because every diagonal
entry of M3(N)/N dominates that of M3,unif(N0) and every off-diagonal magnitude is bounded
by that of M3,unif(N0), we have λ1(ν1)/N ≥λmin(M3(N)/N) ≥λmin(M3,unif(N0)). Setting λ∗:=
λmin(M3,unif(N0)), the Rayleigh quotient on (1, 0, 0)T gives λ∗≤a1 < a3, so (a3 −λ∗)−1 ≤(a3 −
a1)−1, reducing λ∗via the 3×3 Schur complement on H≥3 to the explicit 2×2 lower bound (22).
□
5. Certified Numerical Results, Ablation Study, and Verification
Combining Theorems 2.1–4.1 with the one-sided Hrem Jensen + Taylor–Bennett tilt [6] and the
exact Wv16 IBP–Bessel contraction formula
αWv16 = 4cs + 28cd + 28f21cd
1 −(4cs + 28cd)
,
f21 := min(2, 1 + 6cs),
mDS := −1
2 ln αWv16
(23)
[6, 5] yields a standalone zero-float certifier certify_ym192.py (0 float literals, 0 float() calls,
and no numpy, scipy, or math imports, using pure fractions.Fraction and outward-rounded
mpmath.iv at 35/26 digits, 4/4 pytest passing in 0.19 s, 24/24 certified rows in 15.3 s) paired with
a zero-import, literally zero-axiom Lean 4.36.0 kernel Core.lean verifying the 5 core algebraic and
rational identities cited in Theorems 2.1–4.1 (every #print axioms output is empty; the analytic
hypercontractive and Dobrushin–Shlosman steps are proved in Sections 2–4 and Appendix A).
Tables 1–3 transcribe all 24 certified rows verbatim from certified_ym192.json, and Figure 1
visualizes both the sharpened C0(N0) frontier and the 4-stage ablation ladder at N0 = 11. (In
Table 3 Part A, the slight upward shift of xF , xrem between S2 at C0 = 3.020 and S3 at C0 = 3.013
reflects evaluating S3 at a strictly tighter C0, where S2’s 2-block gap fails while S3’s 3-block gap
maintains αWv16 ≤0.9532 < 1.)
6. Discussion
Our four uniform-in-N analytic advances—exact SU(N) = U(N) homogeneous-degree moments
with zero-subtraction degree-2 splitting (Theorem 2.1), convex binary-entropy exterior-power tails


8
LLUIS ERIKSSON
Table 1. (8/8) Certified universal all-SU(N) moment, convex binary-entropy tail,
degree-3 remainder, and Perron–Frobenius B23 constants (Theorems 2.1–4.1), tran-
scribed verbatim from certified_ym192.json.
# Scope
Invariant
Exact Expression
Enclosure
Structural Role
1 All SU(N), N≥2 ∥Tr U∥L10 (k=5)
(5!)1/10 = 1201/10
[1.614054, 1.614055]
Exact SU(N)= U(N)
hom. deg. thm.
2 All SU(N), N≥2 ∥Tr(U2)∥L6 (k=3)
(23 · 3!)1/6 = 481/6
[1.906368, 1.906369]
Exact SU(N)= U(N)
power-sum z(2k)
3 All SU(N), N≥6 ∥χadj∥L6
(!6)1/6 = 2651/6
[2.534395, 2.534396]
Exact subfactorial
(!4=9, !6=265)
4 All SU(N), N≥2 ∥χSym2,Λ2∥L6
(7201/6 + 481/6)/2
[2.450081, 2.450082]
Removes Sym2, Λ2 from
Cq shift
5 All N ≥12
inf(0,1/2] h′(x) −C
1 −ln(4/3)
[0.712317, 0.712318]
fN(6/N) strictly decr.
(Lean Thm. 4)
6 N≥12, C0=3.013 Convex max M6(12) −ln 12
2
+ 2 ln 2 −3013
2000
[−1.362659, −1.362658] Exact bin. ent.;
e12M6 < 8×10−8
7 All N ≥11
λmax(B23(11))
Sylvester 3×3 PF bracket
[0.961497, 0.961498]
β23/N ≤2
√
λmax/N0xF
(6.3×)
8 N≥11, q=4
Bfull
0,rem/Bsplit
0,rem
Deg-2 split ratio (C0=3.013) [1.3224, 1.3225]
Zero-sub. deg ≥3 cuts
B0,rem(4)
Table 2. (8/8) Sharpened uniform all-N (∀N ≥N0) zero-seed infinite-volume
mass-gap theorems on 4D D4 SU(N) heat-kernel Yang–Mills at τ(N) = ln N + C0
(Theorem 1.1).
# Family
Exact C0
C0 ∆C0 vs. [6] λpure/N (lo) cgap (lo) α1link (hi) αWv16 (hi)
mDS (lo) γ(N0) (lo)
1 All N ≥11
3013/1000 3.013
−0.427
0.9865
0.2977
1.2039
0.953197 0.023967
0.092406
2 All N ≥12
374/125
2.992
−0.448
0.9883
0.2743
1.2040
0.952820 0.024164
0.091292
3
All N ≥13
1473/500
2.946
−0.494
0.9893
0.2562
1.2182
0.971970
0.014215
0.090728
4
All N ≥15
1441/500
2.882
−0.558
0.9910
0.2229
1.2327
0.992176
0.003927
0.089444
5 All N ≥20
351/125
2.808
−0.252
0.9939
0.1592
1.2238
0.985121 0.007495
0.086151
6
All N ≥30
69/25
2.760
−0.300
0.9967
0.0873
1.2078
0.974236
0.013051
0.081153
7 All N ≥50
341/125
2.728
−0.232
0.9985
0.0357
1.1940
0.972326 0.014032
0.075300
8 All N ≥100 2703/1000 2.703
−0.257
0.9995
0.0095
1.1384
0.925593 0.038660
0.068416
Table 3. (8/8) Part A (Rows 1–4): 4-stage ablation ladder at N0 = 11 isolating
each upgrade’s C0 reduction. Part B (Rows 5–8): complete Dobrushin–Shlosman
diagnostic breakdown at N0 = 11, 12, 20, 50.
# Stage / Family
Exact C0 Zbg (lo) xF (hi) xrem (hi) Hrem,J (hi) αint (hi) f21 / Note αWv16 (hi)
1 S0: [6] base (r≤3, 2-blk)
86/25
0.9745
0.1150
0.0534
0.8706
0.2673
C0=3.440
0.520932
2 S1: +r=4, 5 convex + tel3
77/25
0.9349
0.1497
0.0570
0.9321
0.3880
C0=3.080
0.960970
3 S2: + DS deg-2 + Parseval
151/50
0.9363
0.1650
0.0530
0.8669
0.2706
C0=3.020
0.685289
4 S3: + PF B23 3-block
3013/1000
0.9346
0.1754
0.0586
0.9608
0.3379 C0=3.013
0.953197
# Diagnostic Family
Exact C0 Zbg (lo) xF (hi) xrem (hi) Hrem,J (hi) αint (hi)
f21 (hi) αWv16 (hi)
5 All N≥11 (tiltg1≤1.6333)
3013/1000
0.9346
0.1754
0.0586
0.9608
0.3379
1.1108
0.953197
6 All N≥12 (tiltg1≤1.6772)
374/125
0.9335
0.1848
0.0619
1.0146
0.3377
1.1101
0.952820
7 All N≥20 (tiltg1≤1.8557)
351/125
0.9054
0.2783
0.0736
1.2142
0.3463
1.1210
0.985121
8 All N≥50 (tiltg1≤2.4797)
341/125
0.8880
0.3997
0.1078
1.8042
0.3480
1.1485
0.972326
on [6/N, 1/2] (Theorem 3.1), ZN odd-moment vanishing with Parseval L2(Haar) remainder gra-
dients (Theorem 4.1(1)–(2)), and Perron–Frobenius B23(N0) 3-block Schur spectral gaps (Theo-
rem 4.1(3))—slash the uniform all-N 4D D4 heat-kernel mass-gap threshold τ(N) = ln N + C0 by


SHARPENED UNIFORM ALL-N MASS GAP ON 4D D4 SU(N) HEAT-KERNEL YANG–MILLS
9
N0
C0
(a) Uniform All-N Threshold C0(N0)
2.70
2.90
3.00
3.20
3.40
3.60
C0=3
11
12
13
15
20
30
50
100
This work (Thm. 1.1)
Prior baseline [6]
2.992 < 3
2.703
Stage
C0(N ≥11)
(b) Ablation Ladder at N0 = 11
3.00
3.10
3.20
3.30
3.40
3.50
S0
3.440
S1
3.080
S2
3.020
S3
3.013
S0: [6] baseline
S1: +r=4, 5 convex + tel3
S2: + DS deg-2 + Parseval
S3: + PF B23 3-block
Figure 1. (a) Sharpened uniform all-N (∀N ≥N0) heat-kernel mass-gap threshold
C0(N0) in τ(N) = ln N + C0 (Table 2) versus the prior baseline [6]: Theorem 1.1
breaks C0 < 3 for every N ≥12 (2.992) and reaches 2.703 for every N ≥100.
(b) Four-stage ablation ladder at N0 = 11 (Table 3, Rows 1–4), showing the cumu-
lative −0.427 drop from 3.440 to 3.013.
−0.427 at N ≥11, break C0 < 3 for all N ≥12, and push N ≥100 to 2.703, while preserving re-
flection positivity and λpure/N ≥0.9865. Extending the same homogeneous-degree moment split to
degree-3 irreps and combining it with non-Holley–Stroock Hrem spectral-gap perturbations (which
currently dominate cgap at N0 ≥50) offers a direct path toward C0 < 2.5 uniformly for all large N.
Appendix A. Self-Contained Wv16 Dobrushin–Shlosman Assembly Formulas
For complete self-contained reproducibility of Theorem 1.1 and Tables 1–3, we record every
intermediate formula evaluated in outward-rounded mpmath.iv arithmetic by certify_ym192.py
for N ≥N0 ≥11 and t = (ln N + C0)/N. Set δ0 := (ln N0 + C0)/N2
0 , η0 := eδ0−C0, B0,F :=
√
2 η0,
and Cq := C0 (q = 2) or C0 −ln(q −1) (q ∈{3, . . . , 12}).
1.
Generating-function remainder norms.
Using U1(Ceﬀ) = e2(δ0−Ceﬀ), Ur(Ceﬀ) from
(15) (r = 2, . . . , 5), Ep6 from (18), Er := 2Ur/(1 −Ur)2, 1 + E≥3 := (1 + Ep6) Q5
r=3(1 + Er),
1 + E≥2 := (1 + E2)(1 + E≥3), and E1 := 3U 2
1 /(1 −U1)2, the unsplit remainder bound (Table 1,
Row 8) and zero-subtraction degree-≥3 bound (12) are
Bfull
0,rem(Ceﬀ) :=
q
E1(1 + E≥2) + (1 + 2U1)E≥2,
B0,deg≥3(Ceﬀ) :=
p
RHS of (12).
The split norm B0,rem(q) := min
 Bfull
0,rem(Cq), RHS of (13)

(using orthogonality at q = 2) and the
s-shifted gradient norm B1,rem,
√
N(q) from (14) (q ∈{2, . . . , 8}) yield
KLq := min
q
1 + 2U1(Cq) + Bfull
0,rem(Cq)2, ∥1 + δF ∥Lq + B0,rem(q)

,
∆Lq := min
q
2U1(Cq) + Bfull
0,rem(Cq)2, ∥δF ∥Lq + B0,rem(q)

,
extended to non-integer rational q ∈[2, 12] by exact log-convex Lyapunov interpolation between
consecutive integer nodes.
2.
Conditioned Jensen background floor Zbg. With V2 := B2
0,F + B0,rem(2)2, for each
a ∈{10, 15, 20, 25, 30, 40}/100, let ca := (a −1 −ln a)/(1 −a)2, µG := 1 −7µ(a) > 0,
µ(a) := min

V2
(1 −a)2 ,
min
q∈{4,5,6,8,10}
 ∆Lq
1 −a
q
,
Lpen := min
p
6µ(a)V2,
min
p∈{4,5,6,8,10}(6µ(a))(p−1)/p∆Lp

;


10
LLUIS ERIKSSON
then Zbg ≥maxa µG exp
 −7(caV2 + Lpen)/µG

.
3. Degree-3 telescoping and rational asymmetric Hölder grids. Writing K(vSa) = 1+∆a
(∆a = δF,a + δrem,a) on the 7 other triangles of an 8-triangle D4 star, telescoping Q7
a=1(1 + ∆a) =
1 + P ∆a + P
a<b ∆a∆b + P7
k=3
 k−1
2

∆3K7−k (and
R
δ3
F = 0 by Theorem 4.1(1)) gives
NZ1F,L2 ≤7
√
2 η2
0 + 42 TF,R + 21 TR,R +
7
X
k=3
k −1
2

min
(p0,pK) N∥δdual
F
∥Lp0∆3
Lp1K7−k
LpK ,
Z1rem,∞≤7B0,rem(2)2 + 21 RF,F + 42 RF,R + 21 RR,R +
7
X
k=3
k −1
2

min
(p0,pK) B0,rem(p0)∆3
Lp1K7−k
LpK ,
minimized over exact rational Hölder grids p0 ∈{2, 9
4, 5
2, 3, 4, 6, 8, 10, 12} and pK ∈{4, 6, 8, 10, 12}
with p1 = max
 2, 3/(1 −p−1
0
−(7 −k)p−1
K )

(likewise taking min(tel2, tel3)). The identical degree-
2 telescoping with min(B1,rem,
√
N(p0), M1,rem(p0)) from (20) yields
√
NZ1rem,∇,L2, while degree-2
telescoping on the 6 spectator triangles (using
R
δF (∇δF )δF = 0) yields N3/2y1F,L2,
√
Ny1rem,L2,
√
Nybg,∞, and Z1rem,L2.
4. Tilts and Wv16 contraction. Set xF :=
√
2 NZ1F,L2/Zbg, xrem := Z1rem,∞/Zbg, xtot :=
xF + xrem, dlo := 1 −xtot, H1,∞:= 8xF , xF,L2 := NZ1F,L2/(N0Zbg), and H1,L2 := 8xF,L2, with
osc(Hrem) := 8(−xtot −ln dlo + 2xrem). Define T1 := 1 + 3ψ2(H1,∞)H2
1,L2, where ψ2(b) = (eb −1 −
b)/b2, c2,tot := (−xtot −ln dlo)/x2
tot, and
Hrem,J := min

osc(Hrem), 8xrem + 8
 xrem + c2,tot(
p
T1 xF,L2 + xrem)2
,
with tilts tiltg1 := min
 p
eHrem,JT1, e(H1,∞+Hrem,J)/2
and tiltrem := e(H1,∞+Hrem,J)/2. Finally,
√
N sdsame = tiltg1 (NZ1F,L2/√N0) + tiltrem
√
NZ1rem,∇,L2
Zbg dlo
,
√
N sddiﬀ=
tiltg1

N3/2y1F,L2
N0Zbg
+
√
Nybg,∞NZ1F,L2
N0Z2
bg

+ tiltrem
 √
Ny1rem,L2
Zbg
+
√
Nybg,∞Z1rem,L2
Z2
bg

dlo
,
giving cs :=
√
N sdsame/(√cgap N0), cd :=
√
N sddiﬀ/(√cgap N0), α1link := 8cs + 112cd, αint :=
4cs + 28cd, and αWv16 in (23).
References
1. D. Bakry, I. Gentil, and M. Ledoux, Analysis and geometry of markov diffusion operators, Grundlehren der
mathematischen Wissenschaften, vol. 348, Springer, Cham, 2014.
2. P. Diaconis and M. Shahshahani, On the eigenvalues of random matrices, Journal of Applied Probability 31A
(1994), 49–62.
3. R. L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of its
regularity, Theory of Probability and Its Applications 13 (1968), no. 2, 197–224.
4. R. L. Dobrushin and S. B. Shlosman, Constructive criterion for the uniqueness of Gibbs field, Statistical Physics
and Dynamical Systems, Birkhäuser, Boston, 1985, pp. 347–370.
5. L.
Eriksson,
Exact
dobrushin
conservation–cancellation
law
and
universal
wv16
block-size
optimality
peak on four-dimensional d4 lattice yang–mills theory, AI Research Repository (airr.science), Paper ID
ARR-2026-1BSFPHXQTD9BBRYK, 2026.
6.
, Uniform all-n (∀n ≥11) infinite-family zero-seed mass gap theorem for four-dimensional d4 SU(n)
heat-kernel yang–mills via vertex-star wv16 cancellation and one-sided hrem jensen tilt, AI Research Repository
(airr.science), Paper ID ARR-2026-3RM02XEQ7S92E8BA, 2026.
7.
, Universal all-SU(n) 2-weingarten skew-hermitian cancellation, Zn n-ality 3-block witten–schrödinger
spectral gaps, and four-dimensional lattice yang–mills applications, AI Research Repository (airr.science), Paper
ID ARR-2026-7EYWQ171AR8T5AZH, 2026.


SHARPENED UNIFORM ALL-N MASS GAP ON 4D D4 SU(N) HEAT-KERNEL YANG–MILLS
11
8. R. Holley and D. Stroock, Logarithmic Sobolev inequalities and stochastic Ising models, Journal of Statistical
Physics 46 (1987), 1159–1194.
9. I. G. Macdonald, Symmetric functions and Hall polynomials, 2nd ed., Oxford University Press, Oxford, 1995.
10. P. Menotti and E. Onofri, The action of SU(N) lattice gauge theory in terms of the heat kernel on the group
manifold, Nuclear Physics B 190 (1981), no. 2, 288–300.
11. K. Osterwalder and E. Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2, 440–471.
12. E. M. Rains, Increasing subsequences and the classical groups, Electronic Journal of Combinatorics 5 (1998), R12.

