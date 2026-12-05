# Complex-Strip Analyticity, Exact D_4 l_1-Shell Generating Function, and Two-Zone Discrete Summation-by-Parts Combes-Thomas Bounds for the Strictly OS-Reflection-Positive Blocking Kernel Q_OS

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-04NRECNHPF95B96Y v1  
**Date:** 2026-12-04

## Abstract

We establish three self-contained, zero-float theorems governing exact D_4 lattice shell combinatorics, complex-momentum strip invertibility, and two-zone discrete summation-by-parts (discrete IBP) Combes-Thomas bounds for the strictly Osterwalder-Schrader reflection-positive (OS-RP) blocking kernel Q_OS (kappa = 5/2) on the four-dimensional D_4 -> 2D_4* -> 2D_4 root-lattice hierarchy. First, we prove the exact closed-form D_4 l_1-shell cardinality formula N_{D_4}^{l_1}(2s) = (32/3)s(2s^2 + 1) (s >= 1), the cumulative l_1-ball polynomial B_{D_4}^{l_1}(2s) = 1 + (16/3)s(s^3 + 2s^2 + 2s + 1), the exact closed-form rational infinite tail T_{D_4}(S, q) = sum_{s >= S} N_{D_4}^{l_1}(2s) q^s for all S >= 1 and 0 < q < 1 (zero truncation error; 0/1 telescoping residual verified against brute-force enumeration through s = 8), and the Jacobi odd-divisor l_2-shell law N_{D_4}^{l_2}(2m) = 24 sigma_odd(m). Second, defining all bare lattice operators inline and applying two-sided outward-rounded Rump Neumann-series certification (max q <= 4.68e-16, scalar gauge denominator |d_0^{(1)*} M_1^{-1} d_0^{(1)}| >= 0.322) to the two-step 12x12 Woodbury operator M_2(z_2) at z_2(eta, u_hat) = (1/2)(k_0 + i eta u_hat) (k_0 = (1/5, 3/10, 2/5, 1/10)) across four crystallographic rays (+ax0, +ax1, +dg, +fd) and eight discrete strip levels eta in {0, 2/5, 7/10, 9/10, 19/20, 1, 21/20, 11/10}, we certify strict invertibility (||M_2^{-1}||_inf^{-1} >= 0.11273 at eta = 11/10, |Im z_2| = 11/20), strict spatial +ax1 dominance at every nonzero eta, and two-sided anisotropy enclosures ax1/ax0 in [1.0911, 1.2773]. Third, we prove the exact discrete second-order IBP Fourier identity, prove algebraically that k = 0 is the unique global maximizer of |Delta_h^2 (k - i delta)^{-1} / h^2| for all 0 < h <= 2 sqrt(3) delta, and combine discrete IBP strictly inside its exact admissible inner zone 2 <= ||x||_1 <= 2 S_1 (h(S_1) = 3/(4 S_1), guaranteeing h|x_mu| <= 3/2 < pi/2 everywhere) with the globally valid 0th-order outer tail M_0 T_{D_4}(S_1+1, e^{-1}) across S_1 = 4..11 (rho_IBP in [0.11460, 0.53843], T_{D_4}(S_1+1, e^{-1}) dropping from 44.144 to 0.422). All 24 table rows pass zero-float Fraction/mpmath.iv certification, 4/4 automated tests, and five literally zero-axiom Lean 4.36.0 theorems.

---

COMPLEX-STRIP ANALYTICITY, EXACT D4 ℓ1-SHELL GENERATING
FUNCTION, AND TWO-ZONE DISCRETE SUMMATION-BY-PARTS
COMBES–THOMAS BOUNDS FOR THE STRICTLY
OS-REFLECTION-POSITIVE BLOCKING KERNEL QOS
LLUIS ERIKSSON
Abstract. We establish three self-contained, zero-float theorems governing exact D4 lattice shell
combinatorics, complex-momentum strip invertibility, and two-zone discrete summation-by-parts
(discrete IBP) Combes–Thomas bounds for the strictly Osterwalder–Schrader reflection-positive
(OS-RP) blocking kernel QOS (κ = 5/2) on the four-dimensional D4 →2D∗
4 →2D4 root-lattice
hierarchy. First, we prove the exact closed-form D4 ℓ1-shell cardinality formula N ℓ1
D4(2s) = 32
3 s(2s2+
1) (s ≥1), the cumulative ℓ1-ball polynomial Bℓ1
D4(2s) = 1+ 16
3 s(s3 +2s2 +2s+1), the exact closed-
form rational infinite tail TD4(S, q) = ∑
s≥S N ℓ1
D4(2s)qs for all S ≥1 and 0 < q < 1 (zero truncation
error; 0/1 telescoping residual verified against brute-force enumeration through s = 8), and the
Jacobi odd-divisor ℓ2-shell law N ℓ2
D4(2m) = 24 σodd(m). Second, defining all bare lattice operators
inline and applying two-sided outward-rounded Rump Neumann-series certification (max q ≤4.68×
10−16, scalar gauge denominator |d(1)∗
0
M −1
1
d(1)
0 | ≥0.322) to the two-step 12×12 Woodbury operator
M2(z2) at z2(η, ˆu) =
1
2(k0 + iηˆu) (k0 = ( 1
5, 3
10, 2
5, 1
10)) across four crystallographic rays (+ax0,
+ax1, +dg, +fd) and eight discrete strip levels η ∈E8 = {0, 2
5, 7
10, 9
10, 19
20, 1, 21
20, 11
10}, we certify
strict invertibility (∥M −1
2
∥−1
∞≥0.11273 at η = 11/10, i.e. | Im z2| = 11/20), strict spatial +ax1
dominance at every η ∈E8 \ {0}, and two-sided anisotropy enclosures ax1/ax0 ∈[1.0911, 1.2773].
Third, we prove the exact discrete second-order IBP Fourier identity, prove algebraically that k = 0
is the unique global maximizer of |∆2
h(k −iδ)−1/h2| for all 0 < h ≤2
√
3 δ, and combine discrete
IBP strictly inside its exact admissible inner zone 2 ≤∥x∥1 ≤2S1 (h(S1) =
3
4S1 , guaranteeing
h|xµ| ≤3
2 < π
2 everywhere) with the globally valid 0th-order outer tail M0TD4(S1 + 1, e−1) across
S1 = 4, . . . , 11 (ρIBP ∈[0.11460, 0.53843], TD4(S1 + 1, e−1) dropping from 44.144 to 0.422). All
24 table rows pass zero-float Q/mpmath.iv certification, 4/4 automated tests, and five literally
zero-axiom Lean 4.36.0 theorems.
1. Introduction
In Balaban’s multiscale renormalization-group (RG) approach to four-dimensional lattice gauge
theory [1, 2, 3], real-space exponential localization of block-averaged fluctuation propagators is
deduced via Paley–Wiener / Combes–Thomas complex-momentum analyticity [4]: if a periodic
Fourier-space symbol G(z) is holomorphic on an open complex strip | Im zµ| < η0 + ε (ε > 0),
shifting the contour of integration yields exponential decay |C(x)| ≤Ce−η0∥x∥1. Closing infinite-
volume ℓ1 estimates P
x∈D4 |C(x)| < ∞rigorously without uncontrolled truncation tails requires:
(1) an exact closed-form formula for the infinite D4 lattice shell tail TD4(S, e−2η0) [5]; and
(2) sharp, two-sided complex-strip inverse-norm control for the strictly Osterwalder–Schrader
reflection-positive (OS-RP) blocking kernel QOS [7, 6], paired with an integration-by-parts
(IBP) scheme that avoids both δ−3 Cauchy blow-up near poles and invalid unbounded-
coordinate extrapolations.
In standard continuous second-order IBP, differentiating eik·x twice brings down 1/x2
µ at the
cost of ∥∂2
µG∥, which suffers a 2/δ3 Cauchy blow-up when a complex-strip pole lies at distance
Date: December 4, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-04NRECNHPF95B96Y v1  [Mathematical Physics]  5 Dec 2026


2
LLUIS ERIKSSON
δ > 0 beyond the contour. Symmetric discrete second-order summation by parts (∆2
µ,hG(k) =
G(k + heµ) −2G(k) + G(k −heµ)) replaces h2x2
µ by 4 sin2(hxµ/2) while capping the singular
numerator at 2/(δ(δ2 +h2)) for 0 < h ≤2
√
3 δ. Because h2/(4 sin2(hxµ/2)) is bounded by
π2
8x2µ only
on 0 < h|xµ| ≤π/2 (and becomes unbounded as h|xµ| approaches 2πZ>0), rigorous infinite-volume
bounds must restrict fixed-step discrete IBP strictly to a finite inner zone 2 ≤∥x∥1 ≤2S1 with
2S1h ≤π/2 and close the outer infinite tail ∥x∥1 ≥2(S1 + 1) using globally valid 0th-order (or
continuous IBP) bounds summed in closed form via TD4(S1 + 1, e−2η0).
In this paper we prove three self-contained theorems establishing: (i) the exact D4 ℓ1-shell
generating function, exact rational infinite tail TD4(S, q), and Jacobi odd-divisor ℓ2-shell law (The-
orem 2.1); (ii) two-sided outward-rounded Rump complex-strip invertibility and crystallographic
anisotropy of the two-step QOS(κ = 5/2) Woodbury operator across four ray families at eight
discrete strip levels (Theorem 3.1); and (iii) the exact discrete summation-by-parts Fourier iden-
tity, global k = 0 maximizer proof for 0 < h ≤2
√
3 δ, and airtight two-zone hybrid infinite-D4
Combes–Thomas bounds (Theorem 4.1).
Remark 1.1 (Epistemic Scope). All lattice-combinatorial identities in Section 2 and the discrete-IBP
and two-zone inequalities in Section 4 are exact analytical theorems over all of D4. The complex-
strip inverse-norm certificates in Section 3 verify the free (Gaussian/Abelian) two-step QOS(κ =
5/2) Woodbury operator M2(z2) at fixed unit fine spacing a = 1 along four crystallographic rays
anchored at k0 = ( 1
5, 3
10, 2
5, 1
10) at the eight discrete levels η ∈E8 (| Im z2| = η/2 ≤11/20). We
make no claims regarding continuous strip intervals between grid points, full-Brillouin-zone infima,
non-Abelian large-field stability, or the continuum Yang–Mills mass gap.
2. Exact D4 ℓ1-Shell Generating Function and Closed-Form Rational Tail
Recall that D4 := {x ∈Z4 : x0 + x1 + x2 + x3 ≡0 (mod 2)}. Every x ∈D4 has even ℓ1-norm
∥x∥1 := P3
µ=0 |xµ| = 2s (s ∈Z≥0) and even squared ℓ2-norm ∥x∥2
2 := P3
µ=0 x2
µ = 2m (m ∈Z≥0).
Denote the corresponding shell cardinalities by
Nℓ1
D4(2s) := #{x ∈D4 : ∥x∥1 = 2s},
N ℓ2
D4(2m) := #{x ∈D4 : ∥x∥2
2 = 2m}.
Theorem 2.1 (Exact D4 ℓ1-Shell Law, Closed-Form Rational Tail, and ℓ2-Shell Contrast).
(1) Exact ℓ1-Shell Generating Function and Polynomials: For all |t| < 1 and q = t2,
X
x∈D4
t∥x∥1 = 1
2
"1 + t
1 −t
4
+
1 −t
1 + t
4#
= 1 + 32q(1 + q)2
(1 −q)4
.
(1)
Consequently, for every integer s ≥1, the exact ℓ1-shell count and cumulative ℓ1-ball count
Bℓ1
D4(2s) := 1 + Ps
j=1 Nℓ1
D4(2j) are given by
Nℓ1
D4(2s) = 32
3 s(2s2 + 1),
Bℓ1
D4(2s) = 1 + 16
3 s(s3 + 2s2 + 2s + 1).
(2)
(2) Exact Closed-Form Infinite Tail: For every cutoff integer S ≥1 and every q ∈(0, 1),
the infinite ℓ1-tail sum TD4(S, q) := P∞
s=S Nℓ1
D4(2s)qs equals the exact rational function
TD4(S, q) =
32qS
3(1 −q)4
h
S(2S2+1)(1−q)3+(6S2+6S+3)q(1−q)2+(12S+12)q2(1−q)+12q3i
. (3)
(3) Exact Jacobi-Theta ℓ2-Shell Law: For every m ≥1, the ℓ2-shell cardinality obeys the
odd-divisor law Nℓ2
D4(2m) = 24 σodd(m) := 24 P
e|m, 2∤e e (distinct from Jacobi’s 8 P
d|n,4∤d d
on Z4), with Nℓ2
D4(2k+1) = 24 for all k ≥0.


COMPLEX-STRIP ANALYTICITY AND TWO-ZONE D4 DISCRETE-IBP BOUNDS FOR QOS
3
Table 1. Exact brute-force enumeration audit of D4 ℓ1-shell counts Nℓ1
D4(2s), cumu-
lative balls Bℓ1
D4(2s), Jacobi ℓ2-shell counts Nℓ2
D4(2s), and exact closed-form rational
tails TD4(s, 1/4) (0/1 telescoping residual across all 8 rows).
Row
s
∥x∥1
N ℓ1
D4(2s)
Bℓ1
D4(2s)
N ℓ2
D4(2s)
TD4(s, 1/4) (exact Q)
Decimal
Telesc. Err.
1
1
2
32
33
24
3200/81
39.50617
0
2
2
4
192
225
24
2552/81
31.50617
0
3
3
6
608
833
96
1580/81
19.50617
0
4
4
8
1408
2241
24
1621/162
10.00617
0
5
5
10
2720
4961
144
365/81
4.50617
0
6
6
12
4672
9633
96
4795/2592
1.84992
0
7
7
14
7392
17025
192
3677/5184
0.70930
0
8
8
16
11008
28033
24
10705/41472
0.25813
0
Proof. (1) Over Z, P
n∈Z t|n| = 1+t
1−t, so over Z4 we have P
x∈Z4 t∥x∥1 =
  1+t
1−t
4. Since x ∈D4 iff
∥x∥1 is even, projecting onto even powers of t yields the first equality of (1). Expanding (1 ± t)8
over the common denominator 2(1 −t2)4 gives
(1 + t)8 + (1 −t)8
2(1 −t2)4
−1 = (1 + 28q + 70q2 + 28q3 + q4) −(1 −4q + 6q2 −4q3 + q4)
(1 −q)4
= 32q(1 + q)2
(1 −q)4
.
Using (1 −q)−4 = P∞
n=0
 n+3
3

qn, the coeﬀicient of qs (s ≥1) in 32q(1 + 2q + q2)(1 −q)−4 is
32
s + 2
3

+ 2
s + 1
3

+
s
3

= 32
6

s(s + 1)(s + 2) + 2(s −1)s(s + 1) + (s −2)(s −1)s

= 32
3 s(2s2 + 1).
Notice 3 | s(2s2 +1) for all s ∈Z since s ≡0, 1, 2 (mod 3) gives 2s2 +1 ≡1, 0, 0 (mod 3). Summing
Ps
j=1 j3 = 1
4s2(s + 1)2 and Ps
j=1 j = 1
2s(s + 1) yields Bℓ1
D4(2s) = 1 + 16
3 s(s3 + 2s2 + 2s + 1).
(2) Write P(s) := s(2s2 + 1) = 2s3 + s and expand P(S + k) via Newton forward differences:
∆0P(S) = S(2S2+1), ∆1P(S) = 6S2+6S+3, ∆2P(S) = 12S+12, ∆3P(S) = 12, and ∆rP(S) = 0
for r ≥4. Substituting P(S + k) = P3
r=0
 k
r

∆rP(S) and P∞
k=r
 k
r

qk = qr(1 −q)−(r+1) gives
∞
X
k=0
P(S + k)qS+k = qS
3
X
r=0
∆rP(S) qr
(1 −q)r+1 =
qS
(1 −q)4
3
X
r=0
∆rP(S) qr(1 −q)3−r,
and multiplying by 32/3 yields (3).
(3) The theta series of D4 is ΘD4(z) = 1
2(θ3(z)4 + θ4(z)4), where Jacobi’s four-square theorem
states θ3(z)4 = 1+8 P
n≥1
 P
d|n, 4∤d d

zn [5]. Extracting the coeﬀicient of z2m partitions the divisors
d | 2m with 4 ∤d by their 2-adic valuation v2(d) ∈{0, 1}: the divisors with v2(d) = 0 are precisely
the odd divisors e | m, while the divisors with v2(d) = 1 are precisely d = 2e with e | m odd. Hence
P
d|2m, 4∤d d = (1 + 2) P
e|m, 2∤e e = 3 σodd(m), giving Nℓ2
D4(2m) = 8 · 3 σodd(m) = 24 σodd(m).
□
Table 1 verifies all formulas of Theorem 2.1 against direct brute-force integer enumeration of
every x ∈D4 with ∥x∥1 ≤16 (28,033 lattice vectors) and checks exact rational telescoping
Ps−1
j=1 Nℓ1
D4(2j)(1/4)j + TD4(s, 1/4) = 3200
81
(0/1 residual across all s = 1, . . . , 8).
3. Self-Contained Complex-Strip Invertibility and Anisotropy of QOS(κ = 5/2)
To make this section completely self-contained, we specify every constituent operator of the two-
step D4 →2D∗
4 →2D4 hierarchy explicitly. Let Φ(D4) := {±ei ± ej : 0 ≤i < j ≤3} denote
the 24 unit-length roots of D4 (∥r∥2
2 = 2), and let Φ+(D4) = (r0, . . . , r11) be the 12 positive roots


4
LLUIS ERIKSSON
whose first nonzero coordinate is positive, sorted lexicographically. Under the Hadamard-scaled
blocking map M(x) := (x0 + x1, x0 −x1, x2 + x3, x2 −x3), the intermediate lattice 2D∗
4 = M(D4)
has 24 shortest vectors Φ(2D∗
4) := M(Φ(D4)) (∥w∥2
2 = 4) and 12 lexicographically positive roots
Φ+(2D∗
4) = (w0, . . . , w11), while the Step-2 coarse lattice 2D4 has positive roots Φ+(2D4) :=
(2r0, . . . , 2r11).
For any directed edge (x, x + v) with v ∈Φ (either Φ(D4) or Φ(2D∗
4)), define its canonical link
encoding canon(x, v) := (x, ℓ, +1) if v = vℓ∈Φ+ and (x + v, ℓ, −1) if −v = vℓ∈Φ+.
• Bare triangular Hessian H0(z) ∈C12×12: There are 32 translation-inequivalent unit trian-
gles T = (0, r1, r1 + r2) anchored at the origin (r1, r2, r1 + r2 ∈Φ(D4) with r1 · r2 = −1).
Encoding the three oriented boundary edges of T as (bj, ℓj, sj) = canon(vj−1, vj −vj−1)
(j = 1, 2, 3), define the 1 × 12 curl row cT (z)ℓ:= P
j: ℓj=ℓsjeiz·bj and the analytic continu-
ation
H0(z) := 1
2
32
X
T=1
cT (−z)T cT (z).
(4)
• Discrete exterior derivatives d(0)
0 (z), d(1)
0 (z) ∈C12×1: For z ∈C4, set
 d(0)
0 (z)

ℓ:= eiz·rℓ−1
(rℓ∈Φ+(D4)),
 d(1)
0 (z)

ℓ:= eiz·wℓ−1
(wℓ∈Φ+(2D∗
4)),
(5)
and for any matrix-valued analytic symbol A(z) write A(z)∗:= A(−z)T (so d(j)
0 (z)∗=
d(j)
0 (−z)T ∈C1×12).
• Strictly OS-RP blocking kernels Q(1)(z), Q(2)(z) ∈C12×12: For Step 1 (fine Φﬁne = Φ(D4),
coarse Φ+
coarse = Φ+(2D∗
4)) and Step 2 (Φﬁne = Φ(2D∗
4), Φ+
coarse = Φ+(2D4)), associate to
each coarse link wi ∈Φ+
coarse its set of minimal 2-step midpoints Mfull(wi) := {m ∈Φﬁne :
wi −m ∈Φﬁne}, and define the OS-RP equatorial subset
MOS(wi) :=
(
{m ∈Mfull(wi) : m0 = 0}
if (wi)0 = 0,
Mfull(wi)
if (wi)0̸ = 0,
so spatial coarse links (w0 = 0) average exclusively equatorial paths (4 paths/link in Step 1,
2 paths/link in Step 2) with zero x0 = 0 straddles, while temporal coarse links aver-
age all 6 minimal paths [6].
The 12 × 12 Fourier kernel entries are (with E(wi, m) :=
{canon(0, m), canon(m, wi −m)})
Q(s)(z)i,ℓ:=
1
|MOS(wi)|
X
m∈MOS(wi)
X
(b,ℓ′,σ)∈E(wi,m)
δℓ′,ℓσ eiz·b.
(6)
Fix stiffness κ = 5/2 and the 4 fine coset shifts
g(1) ∈π
2 {(0, 0, 0, 0), (2, 2, 0, 0), (2, 0, 2, 0), (2, 0, 0, 2)},
g(2) ∈π
2 {(0, 0, 0, 0), (2, 0, 0, 0), (1, 1, 1, 1), (−1, 1, 1, 1)}.


COMPLEX-STRIP ANALYTICITY AND TWO-ZONE D4 DISCRETE-IBP BOUNDS FOR QOS
5
At any complex Step-1 momentum z1 ∈C4 (with z1,a := z1 + g(1)
a ) and Step-2 momentum z2 ∈C4
(with z2,b := z2 + g(2)
b ), the recursive 12 × 12 Woodbury operators are defined by
M1(z1) := κ−1I12 + 1
4
3
X
a=0
Q(1)(z1,a)
 H0(z1,a) + d(0)
0 (z1,a)d(0)
0 (z1,a)∗−1Q(1)(z1,a)∗,
H1(z1) := M1(z1)−1 −M1(z1)−1d(1)
0 (z1)d(1)
0 (z1)∗M1(z1)−1
d(1)
0 (z1)∗M1(z1)−1d(1)
0 (z1)
,
(7)
M2(z2) := κ−1I12 + 1
4
3
X
b=0
Q(2)(z2,b)
 H1(z2,b) + d(1)
0 (z2,b)d(1)
0 (z2,b)∗−1Q(2)(z2,b)∗.
In coarse 2D4 momentum units zc(η, ˆu) := k0 + iηˆu anchored at k0 = ( 1
5, 3
10, 2
5, 1
10), the Step-2
argument in fine-lattice units is uniformly z2(η, ˆu) := 1
2zc(η, ˆu) = 1
2(k0 + iηˆu) (so | Im zc| = η and
| Im z2| = η/2). Because the equatorial restriction breaks W(F4) symmetry to W(B3), we probe all
four crystallographic unit rays:
ˆuax0 = (1, 0, 0, 0),
ˆuax1 = (0, 1, 0, 0),
ˆudg =
  1
√
2,
1
√
2, 0, 0

,
ˆufd =
  1
2, 1
2, 1
2, 1
2

.
(8)
Theorem 3.1 (Two-Sided Certified Complex-Strip Invertibility and Anisotropy of QOS(κ = 5/2)).
Let E8 := {0, 2
5, 7
10, 9
10, 19
20, 1, 21
20, 11
10} and U4 := {ˆuax0, ˆuax1, ˆudg, ˆufd}. At every pair (η, ˆu) ∈E8 × U4,
set z2(η, ˆu) := 1
2(k0 + iηˆu). Then:
(1) Every intermediate 12 × 12 matrix K0(z2,b + g(1)
a ) = H0 + d(0)
0 d(0)∗
0
, M1(z2,b), K1(z2,b) =
H1 + d(1)
0 d(1)∗
0
, and M2(z2(η, ˆu)) in (7) is rigorously invertible via Rump’s preconditioned
Neumann-series criterion (∥I −RA∥∞→∞≤4.68 × 10−16 < 1/2 across all 32 × 25 = 800
inversions in outward-rounded mpmath.iv at mp.dps=36, iv.dps=28), and every complex
scalar gauge denominator satisfies |d(1)
0 (z2,b)∗M1(z2,b)−1d(1)
0 (z2,b)| ≥3.22 × 10−1 > 0.
(2) Two-sided inverse-norm enclosures m2 ≤∥M2(z2(η, ˆu))−1∥∞→∞≤m2 hold verbatim as
listed in Table 2; at η = 1 (| Im z2| = 1/2), ∥M−1
2 ∥−1
∞≥0.11693, and at η = 11/10
(| Im z2| = 11/20), all four rays remain strictly nonsingular with ∥M−1
2 ∥−1
∞≥0.11273
(∥M−1
2 ∥∞∈[8.8705, 8.8706] along +ax1).
(3) At every nonzero discrete level η ∈E8 \ {0}, the spatial ray +ax1 strictly dominates the
inverse norm over +ax0, +dg, and +fd, certified via m2(ax1) > max{m2(ax0), m2(dg),
m2(fd)}, with certified two-sided anisotropy ratios ax1/ax0 ∈[1.0911, 1.2773] peaking at
[1.2772, 1.2773] for η = 7/10.
Proof. For any A ∈C12×12 and preconditioner R ∈C12×12, let E := I −RA and suppose ∥E∥∞≤
q < 1/2 (here ∥·∥∞is the induced ℓ∞→ℓ∞maximum absolute row-sum norm). Then RA = I −E
is invertible with A−1 = (I −E)−1R = R + E(I −E)−1R, yielding both the standard Rump upper
bound [8] ∥A−1∥∞≤
1
1−q∥R∥∞and the reverse-triangle lower bound
1 −2q
1 −q ∥R∥∞≤∥R∥∞−∥A−1 −R∥∞≤∥A−1∥∞≤
1
1 −q ∥R∥∞.
(9)
At each (η, ˆu) ∈E8 × U4, our certifier evaluates (4)–(7) in outward-rounded complex in-
terval arithmetic iv.mpc, applies (9) with zero-wrapping residual enclosures X0 + R(B −
AX0) + [−ρ, ρ] to every K0, M1, K1, M2 (max q ≤4.68 × 10−16), verifies |d(1)∗
0
M−1
1 d(1)
0 |lo ≥
0.322 > 0 on all 128 Step-2 coset evaluations, and computes rigorous two-sided ratio brackets
m2(ax1)/m2(ax0) ≤∥M−1
2,ax1∥∞/∥M−1
2,ax0∥∞≤m2(ax1)/m2(ax0) and strict dominance m2(ax1) >
max{m2(ax0), m2(dg), m2(fd)} for every η ∈E8 \ {0}.
□


6
LLUIS ERIKSSON
Table 2. Two-sided outward-rounded Rump Neumann-series enclosures [m2, m2]
for ∥M2(z2(η, ˆu))−1∥∞→∞at z2(η, ˆu) = 1
2(k0 + iηˆu) (κ = 5/2, max q ≤4.68 × 10−16,
|d(1)∗
0
M−1
1 d(1)
0 | ≥0.322). Here coercmin ≥is computed from the unrounded 28-digit
upper bound m2 before 4-decimal display rounding.
Row
η
∥M−1
2
∥ax0
∥M−1
2
∥ax1
∥M−1
2
∥dg
∥M−1
2
∥fd
ax1/ax0
coercmin ≥
1
0
[4.4682, 4.4683] [4.4682, 4.4683] [4.4682, 4.4683] [4.4682, 4.4683] [0.9999, 1.0001]
0.22380
2
2/5
[4.7781, 4.7782] [5.9931, 5.9932] [4.9775, 4.9776] [4.8940, 4.8941] [1.2542, 1.2543]
0.16685
3
7/10
[6.3310, 6.3311] [8.0861, 8.0862] [5.8099, 5.8100] [5.4536, 5.4537] [1.2772, 1.2773]
0.12366
4
9/10
[7.6586, 7.6587] [8.4084, 8.4085] [6.3735, 6.3736] [5.9415, 5.9416] [1.0979, 1.0980]
0.11892
5
19/20 [7.7594, 7.7595] [8.4667, 8.4668] [6.5004, 6.5005] [6.0808, 6.0809] [1.0911, 1.0912]
0.11810
6
1
[7.8065, 7.8066] [8.5518, 8.5519] [6.6280, 6.6281] [6.2288, 6.2289] [1.0954, 1.0955]
0.11693
7
21/20 [7.8519, 7.8520] [8.6743, 8.6744] [6.7587, 6.7588] [6.3859, 6.3860] [1.1047, 1.1048]
0.11528
8
11/10 [7.9236, 7.9237] [8.8705, 8.8706] [6.8948, 6.8949] [6.5529, 6.5530] [1.1195, 1.1196]
0.11273
4. Discrete Summation-by-Parts Identity and Two-Zone Hybrid D4 Bounds
Let G(z) be a 2πZ4-periodic (in particular D∗
4-periodic) matrix-valued symbol holomorphic on
an open complex strip {z ∈C4 : | Im zµ| < η0 + ε} for some ε > 0, with Fourier coeﬀicients
C(x) =
R
T4 eik·xG(k)
d4k
(2π)4 (x ∈D4). Let sgn(x) ∈{−1, 0, +1}4 denote the componentwise sign
vector (sgn(x)µ = 1 if xµ > 0, −1 if xµ < 0, 0 if xµ = 0), and define the symmetric second-order
finite-difference operator along coordinate µ with step h > 0:
(∆2
µ,hG)(z) := G(z + heµ) −2G(z) + G(z −heµ).
(10)
Theorem 4.1 (Discrete Summation-by-Parts, Global Pole Maximizer, and Two-Zone Hybrid D4
Bound).
(1) Exact Discrete IBP Identity and Admissible Inner Zone: For every x ∈D4 with
xµ̸ = 0, every h > 0 with h|xµ| /∈2πZ, and every η ∈[0, η0],
C(x) = −
e−η∥x∥1
4 sin2(hxµ/2)
Z
T4 eik·x  ∆2
µ,hG

(k + iη sgn(x)) d4k
(2π)4 .
(11)
Whenever 0 < h|xµ| ≤π/2, concavity of sin(u/2) on [0, π/4] gives
h2
4 sin2(hxµ/2) ≤π2
8
1
x2µ
.
(12)
In particular, if an integer inner cutoff S1 ≥1 and step h > 0 satisfy 2S1h ≤π/2, then for
every x ∈D4 in the finite inner zone 2 ≤∥x∥1 ≤2S1, selecting a coordinate µ attaining
|xµ| = ∥x∥∞≥∥x∥1/4 guarantees 0 < h|xµ| ≤h∥x∥1 ≤2S1h ≤π/2, hence (12) holds
universally across the entire inner zone with
h2
4 sin2(hxµ/2) ≤2π2
∥x∥2
1 .
(2) Global Pole-Proximity Reduction Theorem: For the simple-pole kernel fδ(z) := (z −
iδ)−1 (δ > 0) and any real step h satisfying 0 < h ≤2
√
3 δ, the scaled second difference
satisfies
(∆2
hfδ)(k)
h2
=
2
(k −iδ)
 (k −iδ)2 −h2,
sup
k∈R

(∆2
hfδ)(k)
h2
 =

(∆2
hfδ)(0)
h2
 =
2
δ(δ2 + h2),
(13)
strictly below supk∈R |f′′
δ (k)| = 2/δ3. Combining (12) and (13) on 0 < h|xµ| ≤π/2 yields
the exact discrete-to-continuous second-order IBP reduction ratio
ρIBP(δ, h) := π2
8
δ2
δ2 + h2 .
(14)


COMPLEX-STRIP ANALYTICITY AND TWO-ZONE D4 DISCRETE-IBP BOUNDS FOR QOS
7
(3) Airtight
Two-Zone
Hybrid
Infinite-D4
Bound:
Let M0
:=
sup |G|,
M2
:=
maxµ sup |∂2
µG|, and M2,h := maxµ sup |∆2
µ,hG/h2| over {z ∈C4 : | Im zµ| ≤η0}, and
let q := e−2η0. For any S1 ≥1 and h > 0 satisfying 2S1h ≤π/2 (setting Sout := S1 + 1),
X
x∈D4\{0}
|C(x)| ≤
S1
X
s=1
Nℓ1
D4(2s) min

M0, 2π2M2,h
(2s)2
, 16M2
(2s)2

qs
+ min

M0,
16M2
(2Sout)2

TD4(Sout, q),
(15)
where fixed-step discrete IBP is applied strictly inside 2 ≤∥x∥1 ≤2S1 and the infinite outer
tail ∥x∥1 ≥2Sout uses only globally valid bounds summed in exact closed form via (3).
Proof. (1) Since G is holomorphic on the open strip | Im zµ| < η0 + ε and 2πZ4-periodic, Cauchy’s
theorem shifts the contour k 7→k +iη sgn(x) without boundary terms, pulling out e−η∥x∥1. Shifting
k 7→k ∓heµ gives
Z
T4 eik·x (∆2
µ,hG)(k+iη sgn(x)) d4k
(2π)4 = (e−ihxµ −2+eihxµ)eη∥x∥1C(x) = −4 sin2(hxµ/2) eη∥x∥1C(x),
proving (11).
On u ∈(0, π/2], concavity of sin(u/2) on [0, π/4] implies sin(u/2) ≥
2
√
2
π
u
2, so
4 sin2(u/2) ≥
8
π2 u2, yielding (12).
For 2 ≤∥x∥1 ≤2S1 and |xµ| = ∥x∥∞≥∥x∥1/4, we have
0 < h|xµ| ≤h∥x∥1 ≤2S1h ≤π/2 and x−2
µ
≤16/∥x∥2
1, giving
h2
4 sin2(hxµ/2) ≤2π2
∥x∥2
1 .
(2) Direct algebra gives
1
k + h −iδ +
1
k −h −iδ −
2
k −iδ =
2(k −iδ)
(k −iδ)2 −h2 −
2
k −iδ =
2h2
(k −iδ)
 (k −iδ)2 −h2,
proving the first identity in (13). To prove k = 0 is the unique global maximizer over k ∈R, set
v := k2 + δ2 ≥δ2 and expand the squared denominator modulus:
g(v) := |k −iδ|2 |(k −iδ)2 −h2|2 = (k2 + δ2)
 (k2 −δ2 −h2)2 + 4k2δ2
= v
 (v −h2)2 + 4δ2h2
.
Differentiating gives g′(v) = 3v2 −4h2v + h4 + 4δ2h2, a convex quadratic in v with discriminant
∆g = 16h4 −12(h4 + 4δ2h2) = 4h2(h2 −12δ2). Whenever 0 < h ≤2
√
3 δ, we have ∆g ≤0, so
g′(v) ≥0 for all v ∈R (with at most one isolated double root) and g(v) is strictly increasing on
[δ2, ∞). Thus g(v) achieves its unique global minimum at v = δ2 (k = 0), where
p
g(δ2) = δ(δ2+h2),
proving (13) and (14).
(3) Partition D4 \{0} into the finite inner shells 1 ≤s ≤S1 and the infinite outer tail s ≥Sout =
S1 + 1. On each inner shell s ≤S1, the 0th-order Cauchy bound |C(x)| ≤M0qs, the continuous
second-order IBP bound |C(x)| ≤16M2
(2s)2 qs, and (by part (1)) the discrete second-order IBP bound
|C(x)| ≤2π2M2,h
(2s)2 qs all hold for every vector on the shell. On the outer tail s ≥Sout, the globally
valid bounds |C(x)| ≤M0qs and |C(x)| ≤
16M2
(2Sout)2 qs sum directly to min
 M0,
16M2
(2Sout)2

TD4(Sout, q),
proving (15).
□
Table 3 certifies the exact inner-zone vs. outer-tail trade-off across S1 = 4, . . . , 11 (Sout = S1+1 =
5, . . . , 12) at strip decay rate η0 = 1/2 (q = e−1), canonical pole margin δ = 3/50 (M0 = 50/3,
M2 = 250000/27), and exact rational inner-zone step h(S1) :=
3
4S1 . For every row, 2S1h(S1) =
3/2 < π/2 identically and h(S1)/δ =
25
2S1 ≤
25
8 < 2
√
3 (since 625 < 768), certifying both the
universal inner-zone admissibility of (12) and the global k = 0 maximality of (13).
Remark 4.2 (0th-Order vs. 2nd-Order IBP Trade-Off). For the unsmoothed single-pole kernel fδ at
small δ = 3/50, the 0th-order bound M0 = 50/3 yields a full-lattice sum M0TD4(1, e−1) ≤2299.33,


8
LLUIS ERIKSSON
Table 3. Outward-rounded certification of the Two-Zone Hybrid discrete-IBP vs.
outer-tail trade-off across S1 = 4, . . . , 11 (Sout = S1+1, η0 = 1/2, q = e−1, δ = 3/50,
M0 = 50/3, h(S1) =
3
4S1 , guaranteeing 2S1h(S1) = 3
2 < π
2 and h(S1) ≤25
8 δ < 2
√
3 δ
on every row).
Row
S1
Sout
h(S1)
h/δ
ρIBP ≤
TD4(Sout, e−1) ≤
M0TD4 ≤
Σdisc
in
≤
Σcont
in
≤
1
4
5
3/16
25/8
0.11460
44.14399
735.734
9.87 × 104
8.61 × 105
2
5
6
3/20
5/2
0.17017
25.81677
430.280
1.52 × 105
8.89 × 105
3
6
7
1/8
25/12
0.23102
14.23604
237.268
2.08 × 105
9.00 × 105
4
7
8
3/28
25/14
0.29453
7.49541
124.924
2.67 × 105
9.06 × 105
5
8
9
3/32
25/16
0.35849
3.80264
63.378
3.26 × 105
9.08 × 105
6
9
10
1/12
25/18
0.42121
1.87152
31.192
3.83 × 105
9.09 × 105
7
10
11
3/40
5/4
0.48145
0.89815
14.970
4.38 × 105
9.09 × 105
8
11
12
3/44
25/22
0.53843
0.42195
7.033
4.90 × 105
9.09 × 105
(a) QOS(κ=5/2) strip ∥M2(z2)−1∥∞
η
4
5
6
7
8
9
0.0
0.4
0.7
0.9 1.0 1.1
+ax1 (spatial)
+ax0 (temporal)
+dg (diagonal)
+fd (face-diag.)
(b) Two-zone trade-off across S1 = 4, . . . , 11
S1
0.0
0.2
0.4
0.6
0.8
1.0
4
5
6
7
8
9
10
11
TD4(S1+1, e−1)/50
Inner ratio ρIBP(S1)
Figure 1. (a) Two-sided Rump inverse-norm enclosures for ∥M2(z2(η, ˆu))−1∥∞→∞
at z2 = 1
2(k0 +iηˆu) across four crystallographic rays from Table 2 (η ∈E8, | Im z2| =
η/2 ≤11/20), showing strict +ax1 dominance for all η ∈E8 \ {0}. (b) Two-zone
hybrid trade-off across all eight inner cutoffs S1 = 4, . . . , 11 from Table 3: inner-
zone discrete-IBP reduction factor ρIBP(S1) (valid strictly inside 2 ≤∥x∥1 ≤2S1)
vs. normalized exact outer tail TD4(S1 + 1, e−1)/50.
already smaller than the pure 2nd-order IBP inner sums Σdisc
in
and Σcont
in
in Table 3 (which is
why (15) takes the per-shell minimum with M0). Table 3 reports the pure 2nd-order inner sums
Σdisc
in
= 16Cdisc,eﬀ
PS1
s=1 Nℓ1
D4(2s) (2s)−2e−s and Σcont
in
= 16M2
PS1
s=1 Nℓ1
D4(2s) (2s)−2e−s side-by-side
solely to exhibit the exact inner-zone reduction ratio ρIBP(S1) = Σdisc
in /Σcont
in
∈[0.11460, 0.53843] (up
to 8.73× sharper than continuous 2nd-order IBP at S1 = 4) alongside the exponentially decaying
exact outer tail M0TD4(Sout, e−1) (from 735.734 at Sout = 5 down to 7.033 at Sout = 12).
5. Discussion and Verification Summary
Together, Theorems 2.1–4.1 furnish two self-contained analytical tools for D4 lattice RG construc-
tions: (i) a truncation-free exact rational tail TD4(S, q) eliminating finite-box lattice-cutoff errors in
infinite-volume ℓ1 Combes–Thomas sums, and (ii) an airtight two-zone discrete summation-by-parts
mechanism capping near-pole second-order IBP growth strictly inside its exact admissible inner do-
main 2 ≤∥x∥1 ≤2S1 by ρIBP(δ, h) = π2
8
δ2
δ2+h2 while closing the infinite outer tail ∥x∥1 ≥2(S1 + 1)
via TD4(S1+1, e−2η0), paired with two-sided complex-strip invertibility certificates for QOS(κ = 5/2)
at z2 = 1
2(k0 + iηˆu) across η ∈E8.
Remark 5.1 (Reproducibility). Every operator, recurrence, and proof in Sections 2–4 is stated
completely inline so that all 24 rows of Tables 1–3 are independently reproducible from this manu-
script alone. The accompanying archive includes an AST-audited zero-float Fraction/mpmath.iv


COMPLEX-STRIP ANALYTICITY AND TWO-ZONE D4 DISCRETE-IBP BOUNDS FOR QOS
9
verification script (mp.dps=36, iv.dps=28), a 4-test automated suite, and a zero-import, literally
zero-axiom Lean 4.36.0 formalization of the five combinatorial and algebraic identities underlying
Theorems 2.1 and 4.1.
References
[1] T. Balaban. Propagators and renormalization transformations for lattice gauge theories. I. Comm. Math. Phys.,
95(1):17–40, 1984.
[2] T. Balaban. Averaging operations for lattice gauge theories. Comm. Math. Phys., 98(1):17–51, 1985.
[3] T. Balaban. Large field renormalization. II. Localization, exponentiation, and bounds for the R operation. Comm.
Math. Phys., 122(3):355–392, 1989.
[4] J. M. Combes and L. Thomas. Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators.
Comm. Math. Phys., 34(4):251–270, 1973.
[5] J. H. Conway and N. J. A. Sloane. Sphere Packings, Lattices and Groups. Springer-Verlag, New York, 3rd edition,
1999.
[6] L.
Eriksson.
Strictly
Osterwalder–Schrader
reflection-positive
two-parameter
anisotropic
blocking
kernel
QOS(κt, κs) on four-dimensional D4: Exact Schur–Woodbury equivalence, gauge-fixing independence, and con-
tinuum Maxwell invariance, 2026. AIRR preprint ARR-2026-6MV7WB72BQ88N8AJ.
[7] K. Osterwalder and E. Seiler. Gauge field theories on a lattice. Ann. Physics, 110(2):440–471, 1978.
[8] S. M. Rump. INTLAB — INTerval LABoratory. Developments in Reliable Computing, pages 77–104, 1999.

