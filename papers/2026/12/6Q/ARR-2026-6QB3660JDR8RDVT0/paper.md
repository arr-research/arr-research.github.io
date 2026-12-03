# Exact Wilson-Bessel Measure Matching on S^3, Joint-Sign c_1^eta < 0 Operator-Norm Cancellation, Exact Five-Term G_2 Identities, and Multi-Star Anchor Grouping Certifying Four-Dimensional D_4 SU(2) Heat-Kernel Mass Gap to 1.365 gamma_DK

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-6QB3660JDR8RDVT0 v1  
**Date:** 2026-12-03

## Abstract

We establish a rigorous, zero-float, outward-rounded interval-certified infinite-volume mass gap and global Poincare spectral gap for four-dimensional SU(2) lattice Yang-Mills theory with the Menotti-Onofri heat-kernel action on the D_4 lattice up to coupling gamma = 1383/10000 = 0.1383 (t = 1/(4*gamma) = 2500/1383 ~ 1.807664), corresponding to 1.364966 gamma_DK where gamma_DK = 1/pi^2 is the Dobrushin-Kotecky heat-kernel benchmark, advancing our prior sixteen-link heat-kernel frontier (1.2405 gamma_DK) by +10.02% and reaching 96.18% of the single-link S^3 heat-kernel ceiling (gamma ~ 0.14380). Our proof rests on four analytical mechanisms on S^3 = SU(2): (i) exact Clebsch-Gordan Wilson-Bessel measure matching K_t(x) = c_W exp(beta_*(t) x)(1 + eta(x)) annihilating the spin-1/2 mode (|c_{1/2}^eta| < 1e-9) while proving strict negativity c_1^eta < 0 across the entire certified regime, yielding a strictly positive adjoint coupling q_+(x) = -c_1^eta (beta_*^2/24) I~_3(x)/I~_1(x) > 0 and extracting c_1^eta U_2 + c_{3/2}^eta U_3 + c_2^eta U_4 so that ||eta_{rem,3}||_inf <= 5.833e-5 (387x reduction); (ii) a joint-sign operator-norm theorem for h_W(beta_*) - G_1(s) that preserves the negative sign c_1^eta < 0 prior to taking norms on all three B_16 external star types (1,0), (4,2), and (4,0), together with exact (4,0) partner absorption proving ||(2 phi_{beta_*}'(w_0) - 8 q_0) I + 8 q_0 A_4||_op <= 2|phi_{beta_*}'(w_0)| + 8 q_0; (iii) an exact singularity-free five-term S^3 Bessel identity for E_{nu_{beta M}}[U_2(u . s_1) U_2(u . s_2)] paired with exact Peter-Weyl L^2/L^4(nu) identities U_2^2 = U_0 + U_2 + U_4 and U_2^4 = 3 U_0 + 6 U_2 + 6 U_4 + 3 U_6 + U_8; and (iv) an exact partner-disjoint multi-star anchor grouping of the 240 external boundary links of the sixteen-link color-0 block B_16 into 48 Group A, 48 Group B, and 48 Group C anchors (3+3+3 per block link) with zero double-counting. All cross-Hessian estimates use the uniform B_i != 0 Holley-Stroock factor c_lead = min(1, T_hs sqrt(1 - r_21(B_max^2)/4)) and consistent 2 u_i-normalized Stein remainders. The entire 24-row certificate is audited in zero-float mpmath.iv, verified by four independent numerical/combinatorial tests, and its five core algebraic identities are formally verified in Lean 4.36.0 with literally zero axioms. All results hold at fixed unit lattice spacing in the strong-coupling regime; continuum scaling remains open.

---

EXACT WILSON–BESSEL MEASURE MATCHING ON S3, JOINT-SIGN cη
1 < 0
OPERATOR-NORM CANCELLATION, EXACT FIVE-TERM G2 IDENTITIES,
AND MULTI-STAR ANCHOR GROUPING CERTIFYING
FOUR-DIMENSIONAL D4 SU(2) HEAT-KERNEL MASS GAP TO 1.365 γDK
LLUÍS ERIKSSON
Abstract. We establish a rigorous, zero-float, outward-rounded interval-certified infinite-volume
mass gap and global Poincaré spectral gap for four-dimensional SU(2) lattice Yang–Mills theory
with the Menotti–Onofri heat-kernel action on the D4 lattice up to coupling γ = 1383/10000 =
0.1383 (t = 1/(4γ) = 2500/1383 ≈1.807664), corresponding to 1.364966 γDK where γDK = 1/π2
is the Dobrushin–Kotecký heat-kernel benchmark, advancing our prior sixteen-link heat-kernel
frontier (1.2405 γDK) by +10.02% and reaching 96.18% of the single-link S3 heat-kernel ceiling
(γ ≈0.14380). Our proof rests on four analytical mechanisms on S3 ∼= SU(2): (i) exact Clebsch–
Gordan Wilson–Bessel measure matching Kt(x) = cW eβ∗(t)x(1 + η(x)) annihilating the spin-1/2
mode (|cη
1/2| < 10−9) while proving strict negativity cη
1 < 0 across the entire certified regime,
yielding a strictly positive adjoint coupling q+(x) = −cη
1(β2
∗/24)eI3(x)/eI1(x) > 0 and extracting
cη
1U2 + cη
3/2U3 + cη
2U4 so that ∥ηrem,3∥∞≤5.833 × 10−5; (ii) a joint-sign operator-norm theorem
for hW (β∗) −G1(s) that preserves the negative sign cη
1 < 0 prior to taking norms on all three
B16 external star types (1, 0), (4, 2), and (4, 0), together with exact (4, 0) partner absorption prov-
ing ∥(2ϕ′
β∗(w0) −8q0)I + 8q0A4∥op ≤2|ϕ′
β∗(w0)| + 8q0; (iii) an exact singularity-free five-term S3
Bessel identity for EνβM [U2(u · s1)U2(u · s2)] paired with exact Peter–Weyl L2/L4(ν) identities
U 2
2 = U0 + U2 + U4 and U 4
2 = 3U0 + 6U2 + 6U4 + 3U6 + U8; and (iv) an exact partner-disjoint
multi-star anchor grouping of the 240 external boundary links of the sixteen-link color-0 block
B16 into 48 Group A, 48 Group B, and 48 Group C anchors (3 + 3 + 3 per block link) with
zero double-counting.
All cross-Hessian estimates use the uniform Bi̸ = 0 Holley–Stroock fac-
tor clead = min(1, Ths
p
1 −r21(B2max)/4) and consistent 2ui-normalized Stein remainders.
The
entire 24-row certificate is audited in zero-float mpmath.iv, verified by four independent numeri-
cal/combinatorial tests, and its five core algebraic identities are formally verified in Lean 4.36.0
with literally zero axioms.
1. Introduction and Main Results
Constructing a nonperturbative mass gap for four-dimensional non-Abelian lattice gauge theories
beyond classical strong-coupling thresholds remains a central problem of constructive quantum field
theory [12, 9, 10, 6]. On the four-dimensional checkerboard lattice D4 = {x ∈Z4 : x1+x2+x3+x4 ∈
2Z} [1], the three-coloring of the 24 shortest root directions partitions every triangular plaquette into
one edge of each color c ∈{0, 1, 2}. Integrating out all color-0 link variables simultaneously yields
an exact, non-overlapping decomposition into eight-plaquette stars centered on color-0 edges, and
an exact infinite-volume tiling of the surviving color-{1, 2} edges by congruent sixteen-link blocks
B16 [4, 5].
Date: December 2026.
2020 Mathematics Subject Classification. 81T13, 81T25, 82B20, 60J60, 65G20.
Key words and phrases. Lattice Yang–Mills theory, heat-kernel action, D4 lattice, SU(2) mass gap, Wilson–
Bessel measure matching, Clebsch–Gordan projection, Dobrushin uniqueness, multi-star anchor grouping, interval
arithmetic, Lean 4 formalization.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-6QB3660JDR8RDVT0 v1  [Mathematical Physics]  3 Dec 2026


2
LLUÍS ERIKSSON
For the SU(2) Menotti–Onofri heat-kernel action [8], the plaquette weight is the heat kernel on
S3 ∼= SU(2) at diffusion time t = 1/(4γ) > 0:
Kt(x) :=
∞
X
n=0
(n + 1) e−t
2 n(n+2) Un(x),
x = 1
2 Tr(Up) ∈[−1, 1],
(1)
where Un(cos θ) = sin((n + 1)θ)/ sin θ are the Chebyshev polynomials of the second kind (the
irreducible characters χn/2 of SU(2) of dimension n+1 and quadratic Casimir C2(n/2) = 1
2n(n+2)
in the Hilbert–Schmidt metric gHS = 2gS3). Because the heat-kernel plaquette weight lacks the
simple exponential-linear structure eβx of the Wilson action, direct character-expansion bounds on
the decimated star Hamiltonian
hHK(s1, . . . , s8) := −log
Z
S3
8
Y
k=1
Kt(u · sk) dσ(u)
(2)
suffer from rapid growth of multi-staple remainder norms once γ approaches 0.137 (the direct B16
heat-kernel resolvent engine s2c breaks down at αs2c = 1.0061 > 1 by γ = 0.1375, and reaches
αs2c = 1.0728 at γ = 0.1383).
In this paper, we overcome that barrier by rewriting Kt(x) as an exact perturbation of an opti-
mally matched Wilson exponential weight cW eβ∗(t)x(1 + η(x)) and exploiting four exact structural
cancellations that had not previously been combined:
(1) Exact Clebsch–Gordan Wilson–Bessel Measure Matching and Strict Negativity
cη
1 < 0 (Section 2): choosing β∗(t) as an exact rational approximation to the root of the
spin-1/2 projection cη
1/2(β∗) = 0 eliminates the dipole discrepancy to |cη
1/2| < 10−9, certifies
cη
1 < 0 strictly across the entire regime, and extracts cη
1U2 + cη
3/2U3 + cη
2U4, collapsing the
residual perturbation from ∥η∥∞≤0.02259 down to ∥ηrem,3∥∞≤5.833×10−5 at γ = 0.1383
(a 387× reduction).
(2) Joint-Sign Operator-Norm Cancellation and (4, 0) Partner Absorption (Section 3):
separating hHK(s) = (hW (β∗; M8) −G1(s)) + R∆h(s) with G1(s) = −q+(β2
∗w) Q(s) and
q+ > 0 (forced by cη
1 < 0), we retain the exact opposite signs of ϕ′
β∗(w0) < 0 and +8q0 > 0
before taking spectral norms on Sk|s⊥
j for all three star types (1, 0), (4, 2), (4, 0), and absorb
the linear G1-partner operator directly into the (4, 0) partner matrix K(4,0) = (2ϕ′
β∗(w0) −
8q0)I + 8q0A4, which satisfies 2ϕ′
β∗(w0) + 24q0 < 0 and ∥K(4,0)∥op ≤2|ϕ′
β∗(w0)| + 8q0.
(3) Exact Five-Term S3 Bessel G2 Identity and Peter–Weyl L2/L4(ν) Control (Sec-
tion 4): we derive and verify an exact singularity-free five-term closed form for EνβM [U2(u ·
s1)U2(u · s2)], together with exact Peter–Weyl polynomial identities for U 2
2 and U 4
2 yielding
sharp binned-m L4(ν) bounds on E≥2.
(4) Exact Partner-Disjoint Multi-Star Anchor Grouping on B16 (Section 5): we prove
that the 240 external boundary links of B16 partition the 224 external (1, 0) diff-terms and
288 external (4, 2) full-staple terms with zero double-counting into 48 Group A, 48 Group B,
and 48 Group C shared-anchor groupings (3 + 3 + 3 per link), replacing arithmetic sums of
Term-1 operator norms with root-sum-of-squares conditional-on-anchor bounds.
Our main result is the following infinite-volume theorem.
Theorem 1.1 (Certified 4D D4 SU(2) Heat-Kernel Mass Gap to 1.365 γDK). Let µHK
Λ
denote
the finite-volume Gibbs measure of four-dimensional SU(2) Menotti–Onofri heat-kernel Yang–Mills
theory on a periodic D4 torus Λ of side length L ∈4N, equipped with the geodesic Hilbert–Schmidt
metric dHS (gHS = 2gS3, diamHS(SU(2)) =
√
2π, Haar spectral gap λHaar
1
= 3/2). For every exact


WILSON–BESSEL MATCHING, JOINT-SIGN CANCELLATION, AND MULTI-STAR D4 HK MASS GAP
3
γ
α(γ)
(a) B16 Contraction vs. γ
0.125
0.130
0.135
0.140
0.145
0.5
1.0
1.5
2.0
α = 1 (gap threshold)
YM-180
YM-182 (0.1383)
1-link ceil
αHK (JS+MS)
αs2c (Direct HK)
γ
magnitude
(b) Wilson–Bessel Matching (cη
1 < 0)
0.09
0.10
0.11
0.12
0.13
0.14
0.01
0.02
0.03
γ = 0.1383
∥η∥∞
−cη
1 > 0
100 ∥ηrem,3∥∞
Figure
1. Certified B16 heat-kernel frontier and Clebsch–Gordan matching
anatomy on 4D D4. (a) Joint-Sign + Multi-Star contraction αHK(γ) strictly domi-
nates direct-HK αs2c(γ), certifying αHK ≤0.975190 < 1 at γ = 1383/10000 = 0.1383
(1.365 γDK, 96.18% of the 1-link S3 ceiling 0.14380) where αs2c = 1.072784 > 1. (b)
Exact Clebsch–Gordan matching yields strictly negative cη
1 < 0 across the entire
range and collapses ∥η∥∞≤0.02259 by 387× to ∥ηrem,3∥∞≤5.833 × 10−5 at
γ = 0.1383.
rational coupling
γ ∈
n 10133
100000,
1257
10000,
129
1000,
133
1000,
271
2000,
137
1000,
69
500,
1383
10000
o
(and in particular at the frontier γ = 1383/10000 = 0.1383, t = 2500/1383 ≈1.807664, γ/γDK ≥
1.364966):
(a) The exact B16 block Dobrushin–Wasserstein contraction coeﬀicient satisfies αHK(γ) < 1; at
γ = 1383/10000, αHK ≤0.97519003 < 1 (whereas direct-HK s2c gives αs2c = 1.07278420 >
1).
(b) The infinite-volume Gibbs measure µHK
∞
is unique, invariant under D4 translations and
Osterwalder–Seiler reflections Θ0 and Θ1 = Tb3Θ0T −1
b3 (yielding a self-adjoint positive trans-
fer matrix T2 ≥0 for the two-step temporal translation x4 7→x4+2), and exhibits exponential
clustering of local gauge-invariant observables with certified isotropic mass gap
miso(γ) ≥1
2 log
1
αHK(γ) > 0,
miso(1383/10000) ≥0.01256146.
(c) The infinite-volume Glauber–Langevin generator satisfies a uniform global Poincaré inequal-
ity with spectral gap
λ∞
P (γ) ≥λ1,B16(γ) (1 −αHK(γ))2 > 0,
λ∞
P (1383/10000) ≥0.00055496.
All 24 benchmark rows in Tables 1–3 are certified in zero-float outward-rounded interval arithmetic
(mpmath.iv, AST_FLOATS=0/0, SHA-256 prefix 0fd3d879f37503cf).
2. Exact Clebsch–Gordan Wilson–Bessel Measure Matching on S3
Identify SU(2) ∼= S3 ⊂R4 via U = u0I + i P3
a=1 uaσa with u = (u0, u1, u2, u3) ∈S3, normalized
Haar measure dσ(u), and normalized modified Bessel functions
eIk(z) :=
∞
X
n=0
k!
n! (n + k)!
z
4
n
= 2kk!
zk/2 Ik(√z),
k ∈N, z ≥0.
(3)


4
LLUÍS ERIKSSON
For any t > 0 and any positive parameter β > 0, define the exact Wilson-matched factor and
relative discrepancy η(x) by
Kt(x) = cW eβx (1 + η(x)),
cW :=
Z
S3 e−βu0 Kt(u0) dσ(u),
(4)
so that
R
S3 η(u0) dσ(u) = 0 identically.
Theorem 2.1 (Exact Clebsch–Gordan Projection and Strict Negativity cη
1 < 0). For every k ∈Z≥0
and β ∈R, the Chebyshev-exponential S3 integral satisfies the exact closed-form identity
Jk(β) :=
Z
S3 e−βu0 Uk(u0) dσ(u) = (−β)k
2k k!
eIk+1(β2).
(5)
Consequently, the Peter–Weyl coeﬀicients cη
m/2(β) :=
R
S3 η(u0) Um(u0) dσ(u) (m ≥1) of η obey the
exact Clebsch–Gordan series
cW = S0(β, t),
cη
m/2(β) = Sm(β, t)
S0(β, t) ,
Sm(β, t) :=
∞
X
n=0
(n + 1) e−t
2 n(n+2)
n+m
X
k=|n−m|
k≡n+m (mod 2)
Jk(β).
(6)
Truncating (6) at Jpw = 14 whenever t > 0 satisfies the explicit tail-contraction condition
ρtail(t) :=
Jpw + 3
Jpw + 2
2
e−t
2 (2Jpw+5) ≤1
2
(7)
(which holds for all t ≥0.05, with ρtail(t) < 4 × 10−13 throughout the certified range t ≥1.7385)
incurs an explicit tail error bounded by
2(m + 1)(Jpw + 2)2 eβ e−t
2 (Jpw+1)(Jpw+3)
1 −e−t
2 (2Jpw+5)
.
(8)
For every coupling γ in Table 2 and the exact 10−9-scale rational β∗(t) certified in the companion
JSON certificate (for example, β∗= 67087337/250000000 at γ = 1383/10000), the outward-rounded
interval enclosures satisfy |cη
1/2| < 3 × 10−10 and strictly cη
1 < 0, so that
q+(x) := (−cη
1) β2
∗
24
eI3(x)
eI1(x)
> 0
for all x ≥0.
(9)
Moreover, setting
ηrem,3(x) := η(x) −cη
1U2(x) −cη
3/2U3(x) −cη
2U4(x)
(10)
automatically absorbs the tiny residual cη
1/2U1(x) without approximation, yielding an exact algebraic
identity η(x) ≡cη
1U2(x) + cη
3/2U3(x) + cη
2U4(x) + ηrem,3(x).
Proof. Using dσ(u) = 2
π sin2 θ dθ on θ ∈[0, π] with u0 = cos θ, we have Uk(cos θ) sin2 θ = sin((k +
1)θ) sin θ = 1
2[cos(kθ)−cos((k+2)θ)]. Using the modified Bessel integral 1
π
R π
0 e−β cos θ cos(mθ) dθ =
(−1)mIm(β) together with the recurrence Ik(β) −Ik+2(β) = 2(k+1)
β
Ik+1(β), we obtain
Jk(β) = (−1)k Ik(β) −Ik+2(β)

= 2(k + 1)(−β)k
βk+1
Ik+1(β) = (−β)k
2kk!
eIk+1(β2).
For (6), the SU(2) Clebsch–Gordan tensor product rule [11] gives
Un(x) Um(x) =
n+m
X
k=|n−m|
k≡n+m (mod 2)
Uk(x),
x ∈[−1, 1].


WILSON–BESSEL MATCHING, JOINT-SIGN CANCELLATION, AND MULTI-STAR D4 HK MASS GAP
5
Multiplying (1) by e−βxUm(x) and integrating term-by-term (justified by super-exponential decay
of e−t
2 n(n+2)) yields Sm(β, t). For the truncation tail n ≥n0 := Jpw + 1, we bound |Un(x)| ≤n + 1,
|Um(x)| ≤m + 1, and |e−βx| ≤eβ, so the n-th term has magnitude at most an := (m + 1)eβ(n +
1)2e−t
2 n(n+2). For every n ≥n0, the consecutive ratio obeys
an+1
an
=
n + 2
n + 1
2
e−t
2 (2n+3) ≤
n0 + 2
n0 + 1
2
e−t
2 (2n0+3) = ρtail(t) ≤1
2.
Summing the majorizing geometric series gives P∞
n=n0 an ≤an0/(1 −ρtail(t)) ≤2an0 ≤2an0/(1 −
rgeo) where rgeo := e−t
2 (2n0+3) ∈(0, 1), which is precisely (8). Finally, (10) is an exact definition;
strict negativity cη
1 < 0 is verified on each row of Table 2 via outward-rounded interval enclosures
of S2(β∗, t)/S0(β∗, t).
□
Remark 2.2 (Zero-Wrapping 64-Bin Tabulation of q+, q′
+, q′′
+). Writing rj1(x) := eIj(x)/eI1(x) and
using the exact Bessel derivative identity eI′
k(x) =
1
4(k+1) eIk+1(x), we obtain
r′
21 = r31
12 −r2
21
8 ,
r′
31 = r41
16 −r31r21
8
,
r′′
31 = r′
41
16 −r′
31r21 + r31r′
21
8
.
Evaluating q+(β2
∗w), q′
+(β2
∗w), q′′
+(β2
∗w) across 64 unit w-bins [k, k+1] (0 ≤k ≤63), each subdivided
into 4 sub-intervals, eliminates interval dependency wrapping in the cancellations r′
31 and r′′
31 by
over an order of magnitude.
3. Joint-Sign cη
1 < 0 Operator-Norm Cancellation and (4, 0) Partner Absorption
Substitute (4) into the eight-staple star integral (2) with staple sum M8 := P8
k=1 sk ∈R4,
w := ∥M8∥2 ∈[0, 64], and von Mises–Fisher measure dνβ∗M8(u) := eI1(β2
∗w)−1eβ∗u·M8 dσ(u) on S3:
hHK(s1, . . . , s8) = hW (β∗; M8) + ∆h(s) −8 log cW ,
hW (β∗; M8) := ϕβ∗(w) := −log eI1(β2
∗w),
(11)
where ∆h(s) := −log(1 + E(s)) and
E(s) := Eνβ∗M8
" 8
Y
k=1
(1 + η(u · sk)) −1
#
= G1(s) + G3/2(s) + G(1)
2 (s) + E1,rem,3(s) + E≥2(s). (12)
Here G1, G3/2, G(1)
2
are the exact one-staple expectations of cη
1U2, cη
3/2U3, cη
2U4, while the remaining
terms are
E1,rem,3(s) :=
8
X
k=1
Eνβ∗M8

ηrem,3(u · sk)

,
E≥2(s) := Eνβ∗M8
" 8
Y
k=1
(1 + ηk) −1 −
8
X
k=1
ηk
#
.
By the exact S3 Bessel moment identity EνβM [U2(u·sk)] = β2
24 r31(β2w) (4(sk·M)2−w) (Section 4),
we obtain
G1(s) = −q+(β2
∗w) Q(s),
Q(s) :=
8
X
k=1
 4(sk · M8)2 −w

,
(13)
with q+ > 0 strictly! Hence ∆h(s) = −log(1 + E(s)) = −G1(s) + R∆h(s), where
hHK(s)+8 log cW = ϕβ∗(w) + q+(β2
∗w) Q(s)
|
{z
}
Hjoint(s)
+R∆h(s),
R∆h := (E−log(1+E))−(E−G1). (14)
Theorem 3.1 (Joint-Sign Operator-Norm Cancellation and (4, 0) Partner Absorption). Fix an
external star type with kext ∈{7, 6, 4} external staples s1, . . . , skext ∈S3 (nin = 8 −kext ∈{1, 2, 4}
internal staples u1, . . . , unin ∈S3) and external staple sum Mk = Pkext
r=1 sr of norm m = ∥Mk∥,


6
LLUÍS ERIKSSON
baseline w0 = nin + m2, mcap := min(m, kext −1), and q0 := q+(β2
∗w0) > 0, q1 := q′
+(β2
∗w0),
q2 := q′′
+(β2
∗w0).
(a) Joint-sign cross-derivative operator on vj ∈s⊥
j
(1 ≤j ≤kext).
The leading linear-in-
internal-staple cross-derivative of Hjoint with respect to an external variation vj ⊥sj (∥vj∥=
1) evaluated at the external baseline Mk acts on each internal staple uℓvia
 DuℓDvjHjoint

Mk =

uℓ,
 Sk(sj) + 8q0 sjMT
k + Eq′,q′′,k(sj)

vj

,
(15)
where Sk(sj) : R4 →R4 is the symmetric operator
Sk(sj) :=
 2ϕ′
β∗(w0) + 8q0(sj · Mk −1)

I + 4ϕ′′
β∗(w0) MkMT
k + 8q0
X
1≤r≤kext
r̸=j
srsT
r ,
(16)
8q0 sjMT
k is the nonsymmetric rank-1 cross-term arising from Duℓ[8q0(sj ·M8)(vj ·M8)], and
Eq′,q′′,k(sj) collects the q1, q2 derivative terms from differentiating q+(β2
∗w) in q+(β2
∗w) Q(s).
Because ϕ′
β∗(w0) < 0, ϕ′′
β∗(w0) > 0, q0 > 0, and 0 ⪯P
r̸=j srsT
r ⪯(kext −1)I (with
sj · Mk ∈[smin, smax], smin = max(−m, 1
2(m2 + 1 −(kext −1)2)), smax = min(m, kext)), the
symmetric operator Sk(sj) satisfies
λminI ⪯Sk(sj) ⪯λmaxI,
(17)
with λmin = 2ϕ′
β∗(w0)+8q0(smin−1) and λmax = 2ϕ′
β∗(w0)+8q0(smax+kext−2)+4ϕ′′
β∗(w0)m2.
Since vj ⊥sj gives |vj · Mk| = |vj · (Mk −sj)| ≤mcap, the nonsymmetric term satisfies
∥8q0sjMT
k |s⊥
j →R4∥op ≤8q0mcap, and the total linear operator Tk(sj) := Sk(sj)+8q0sjMT
k +
Eq′,q′′,k(sj) obeys
∥Tk(sj)|s⊥
j →R4∥op ≤Ljoint,k(m) := max(|λmin|, |λmax|) + 8q0mcap
+ 16β2
∗|q1|mcapVk + 2β2
∗|q1|(dQk m + Qk) + 4β4
∗|q2|mcapQk m,
(18)
where Vk := min(kext(kext −1), (kext + 1)m), Qk := max(8m2 + 4nin, max(0, 4kext −8)m2),
and dQk := 8mmcap + 8(kext −1)m + 16mcap.
(b) Exact (4, 0) partner absorption. On a (4, 0) star (kext = 4, external staples s1, . . . , s4 with
sum M4 and A4 := P4
r=1 srsT
r , 0 ⪯A4 ⪯4I; internal single-link staples u1, u2, u3, u4 ∈
S3), differentiating Hjoint along a tangent variation v1 ⊥u1 (∥v1∥= 1) splits into the
linear external-plus-partner term ⟨v1, K(4,0)(M4 + P4
b=2 ub)⟩plus explicit quadratic and q′
+
remainders (P1–P4 below), where
K(4,0) :=
 2ϕ′
β∗(w0) −8q0

I + 8q0A4.
(19)
Whenever the certified negativity condition 2ϕ′
β∗(w0)+24q0 < 0 holds (verified on every box
of Table 1), K(4,0) is strictly negative definite and satisfies
 2ϕ′
β∗(w0) −8q0

I ⪯K(4,0) ⪯
 2ϕ′
β∗(w0) + 24q0

I ≺0 =⇒∥K(4,0)∥op ≤2|ϕ′
β∗(w0)| + 8q0.
(20)
Proof. Differentiating Hjoint(s) = ϕβ∗(w) + q+(β2
∗w)Q(s) along vj ⊥sj gives Dvjw = 2vj · M8 and
DvjQ(s) = 8(sj · M8)(vj · M8) + 8 P8
r=1(sr · M8)(sr · vj) −16(vj · M8). Differentiating once more
with respect to an internal staple uℓevaluated at the external baseline Mk (w0 = nin + m2, where
M8 = Mk + P
ℓuℓgives ∂uℓw|Mk = 2Mk and ∂uℓ[8q0(uℓ· M8)(uℓ· vj)] = 8q0vj reduces −16q0I to
−8q0I) produces Sk(sj)vj from (16), the nonsymmetric rank-1 term 8q0(vj · Mk)sj = 8q0sjMT
k vj,
and the q1, q2 terms
Eq′,q′′,k(sj)vj = 2β2
∗q1
h
(DvjQ|Mk) Mk + (vj · Mk) ∇uℓQ|Mk + Q|Mk vj
i
+ 4β4
∗q2 (vj · Mk) Q|Mk Mk.


WILSON–BESSEL MATCHING, JOINT-SIGN CANCELLATION, AND MULTI-STAR D4 HK MASS GAP
7
Since MkMT
k ⪰0 has top eigenvalue m2 and 0 ⪯P
r̸=j srsT
r ⪯(kext −1)I, Weyl’s inequality yields
(17). Bounding |vj ·Mk| ≤mcap, |Q|Mk| ≤Qk, |DvjQ|Mk| ≤dQk, and ∥Pkext
r=1(sr·Mk)sr−Mk∥≤Vk
yields (18). For (b), differentiating Hjoint along v1 ⊥u1 gives 2ϕ′
β∗(w0)v1 · (M4 + S3) (where S3 :=
u2+u3+u4) plus the Wilson w−w0 variation 2(ϕ′
β∗(w)−ϕ′
β∗(w0)) v1·(M4+S3) (bounded separately
by the split/Mres Wilson nonlinear budget dg40,p in Appendix B) plus q0Dv1Q(s) = −8q0v1 · (M4 +
S3) + 8q0
P4
r=1(sr · (M4 + S3))(sr · v1) + R(4,0)
quad, collecting the linear part into ⟨v1, K(4,0)(M4 + S3)⟩
while the remaining G1 terms split cleanly by subset size into 1-link (P1: 8q0[(u1 · M4)(v1 · M4) +
P4
r=1(sr ·u1)(sr ·v1)]), 2-link (P2, P3a: pairs (u1, ub) for b ∈{2, 3, 4}), 3-link (P3b: triples (u1, ub, uc)
for b̸ = c), and the q′
+ remainder (P4: (q+(β2
∗w)−q0)Dv1Q+2β2
∗q′
+(v1·M8)Q). Because 0 ⪯A4 ⪯4I,
K(4,0) has spectrum in [2ϕ′
β∗(w0) −8q0, 2ϕ′
β∗(w0) + 24q0]; negativity of the upper endpoint proves
(20) (formally verified in Lean 4: joint_sign_partner_absorption_bound).
□
4. Exact Singularity-Free Five-Term S3 Bessel G2 Identity and L4(ν) Bounds
Controlling the quadratic and higher multi-staple fluctuation E≥2(s) inside R∆h requires sharp
bounds on pairwise and fourth-order correlations of U2(u · sk) = 4(u · sk)2 −1 under νβM.
Theorem 4.1 (Exact Five-Term S3 Bessel G2 Identity and Peter–Weyl L2/L4(ν) Identities). Let
M ∈R4, β ≥0, b := β∥M∥, x := b2, and rk1 := eIk(x)/eI1(x). For any two unit vectors s1, s2 ∈S3
with σ := s1 · s2, a1 := s1 · M, and a2 := s2 · M:
(a) Exact five-term G2 identity (singularity-free at M = 0).
EνβM

U2(u · s1) U2(u · s2)

=
 1 −2r21 + 2
3r31

+ 4
3r31 σ2 −β2
12(2r31 −r41)(a2
1 + a2
2)
+ β2
3 r41 σ a1a2 + β4
120r51 a2
1a2
2.
(21)
In particular, at zero field (M = 0, rk1(0) = 1), (21) reduces to the exact Haar covariance
EHaar[U2(u · s1)U2(u · s2)] = 1
3(4σ2 −1).
(b) Exact Peter–Weyl L2 and L4 moments of U2. The Chebyshev identities
U2(x)2 = U0(x) + U2(x) + U4(x),
U2(x)4 = 3U0(x) + 6U2(x) + 6U4(x) + 3U6(x) + U8(x) (22)
hold identically on R, and for every even 2k ∈{2, 4, 6, 8} and every s ∈S3,
EνβM [U2k(u · s)]
 ≤(2k + 1)
b2k
4k(2k + 1)!
eI2k+1(b2)
eI1(b2)
.
(23)
Proof. For (a), decompose u = c ˆe + ρ ω where ˆe = M/∥M∥(M̸ = 0), c = cos θ, ρ = sin θ, and ω ∈
S2 ⊂ˆe⊥is uniformly distributed on S2 given θ. Averaging 16(u·s1)2(u·s2)2−4(u·s1)2−4(u·s2)2+1
over ω ∈S2 using ES2[ωiωj] = 1
3δij and ES2[ωiωjωkωl] = 1
15(δijδkl +δikδjl +δilδjk), and substituting
the exact S3 von Mises–Fisher moments
E[ρ2] = 3
4r21,
E[ρ4] = 5
8r31,
E[c2ρ2] = 3
4r21 −5
8r31,
E[c4] = 1 −3
2r21 + 5
8r31,
together with the exact Bessel ratio recurrences derived term-by-term from (3),
1 −r21 = x
24r31,
r21 −r31 = x
48r41,
r31 −r41 = x
80r51.
Writing ˆaj = aj/∥M∥and collecting powers of ˆa1, ˆa2, σ produces exact coeﬀicients
coeff(ˆa2
1 + ˆa2
2) = 4(r21 −r31) −4(1 −r21) = −x
12(2r31 −r41),
coeff(σˆa1ˆa2) = 16(r21 −r31) = x
3r41,
coeff(ˆa2
1ˆa2
2) = 16(1 −3r21 + 2r31) = 2x
3 (r31 −r41) = x2
120r51,


8
LLUÍS ERIKSSON
so every factor of ∥M∥−2 and ∥M∥−4 cancels identically via x = β2∥M∥2, yielding (21). Continuity
extends (21) to M = 0. For (b), U 2
2 = U0 + U2 + U4 follows from the SU(2) Clebsch–Gordan rule
1 ⊗1 = 0 ⊕1 ⊕2; squaring once more and applying U 2
2 = U0 + U2 + U4, U2U4 = U2 + U4 + U6, and
U 2
4 = U0+U2+U4+U6+U8 yields U 4
2 = 3U0+6U2+6U4+3U6+U8 (also formally verified in Lean 4:
peter_weyl_u2_power_sum_identities). Finally, by Peter–Weyl zonal-spherical factorization on
S3, EνβM [U2k(u · s)] = U2k(s·ˆe)
2k+1
R
S3 ebu0U2k(u0) dσ
eI1(b2)
; applying (5) (for −β 7→b) and |U2k(·)| ≤2k + 1
gives (23).
□
Combining (22)–(23) with Cauchy–Schwarz ∥ηjηk∥L2(ν) ≤∥η∥2
L4(ν) on each integer cap mcap ∈
{1, . . . , 8} produces tight binned-m bounds on E≥2, D1R∆h, and Hdiﬀ(R∆h) in certify_ym182.py.
5. Exact Partner-Disjoint Multi-Star Anchor Grouping on B16
Let T16 := {e0 ∈E0 : dir(e0) = (1, 1, 0, 0), x1(v0) + x2(v0) ≡0 (mod 2)} be the congruent
sublattice of color-0 edges whose 8-staple neighborhoods B16(e0) partition all color-{1, 2} edges of
D4 with zero overlap [4, 5] (on an L = 4 torus, |T16| = 64 blocks cover all 1024 color-{1, 2} edges).
Every link i ∈B16 has identical internal incidence (4 same-staple and 29 diff-staple pairs inside
B16) and touches exactly:
• 1 external star of type (1, 0) (contributing 14 external diff-staple boundary links per link i,
224 total across B16);
• 3 external stars of type (4, 2) (each star has 2 full internal staples and 12 external links,
contributing 12 × 12 × 2 = 288 = 16 × 18 internal-staple/external-link incidences);
• 3 external stars of type (4, 0) (4 single-link internal staples, 4 external staples).
In previous B16 analyses, the 224 (1, 0)-diff terms and 288 (4, 2)-staple terms were bounded sepa-
rately by triangle inequality. However, many of these external star variations act on the exact same
external boundary link y /∈B16 and couple linearly to the exact same shared anchor link u ∈B16.
Theorem 5.1 (Exact Multi-Star Anchor Partition and Partner Disjointness on B16). On the four-
dimensional D4 lattice, the 240 external boundary links y /∈B16 touching at least one (1, 0) or
(4, 2) star of B16 admit an exact, non-overlapping assignment of every (4, 2) full internal staple
{u1, u2} ⊂B16 to a unique anchor u ∈{u1, u2} (with partner p ∈{u1, u2} \ {u}) such that the
(y, u) pairs partition the entire set of 224 (1, 0)-diff terms and 288 (4, 2)-staple terms into:
(i) Group A: 48 anchors (3/link), each combining 1×(1, 0) and 2×(4, 2) with distinct partners
pa̸ = pb ∈B16 satisfying pa, pb /∈Star(e10), pa /∈Star(e42b), and pb /∈Star(e42a);
(ii) Group B: 48 anchors (3/link), each combining 2×(4, 2) with distinct partners pa̸ = pb ∈B16
satisfying pa /∈Star(e42b) and pb /∈Star(e42a);
(iii) Group C: 48 anchors (3/link), each combining 1 × (1, 0) and 1 × (4, 2) with partner
pa /∈Star(e10);
(iv) Ungrouped remainder: 128 (1, 0)-diff terms (8/link) and 48 (4, 2)-staple terms (3/link).
Exact conservation holds: 48+48+128 = 224 = 16×14 and 2(48)+2(48)+48+48 = 288 = 16×18
(formally verified in Lean 4:
b16_multistar_anchor_partition).
Define the 2ui-normalized
linear external-baseline coeﬀicients
¯xHK :=
sup
m∈[0,7]
Ljoint,7(m)
2
,
¯yHK :=
sup
m∈[0,6]
Ljoint,6(m)
2
,
(24)
where the factor 1/2 converts ⟨uℓ, Tk(sj)vj⟩into the 2uℓStein normalization ⟨2uℓ, 1
2Tk(sj)vj⟩. De-
noting by T1 := eHrem,osc the Barta–Sturm–Liouville single-link Term-1 constant (Appendix B), the


WILSON–BESSEL MATCHING, JOINT-SIGN CANCELLATION, AND MULTI-STAR D4 HK MASS GAP
9
total Term-1 contribution of all grouped anchors satisfies
T grouped
1
≤T1
√
3

3
q
¯x2
HK + 2¯y2
HK + 4µ1¯xHK¯yHK + 2µ11¯y2
HK
+ 3¯yHK
p
2 + 2µ11 + 3
q
¯x2
HK + ¯y2
HK + 2µ1¯xHK¯yHK

,
(25)
where µ1 and µ11 are the uniform 1-link and distinct-pair moment bounds under µB16.
Proof. The exact combinatorial counts (48, 48, 48, 128, 48) and all partner-disjointness inclusions
are verified exhaustively on the L = 4 D4 torus (which embeds the 2-neighborhood of B16 iso-
metrically into infinite-volume D4) inside build_b16_exact_graph_and_multistar and indepen-
dently checked by test_ym182.py. Crucially, by Theorem 3.1(a), the leading linear vectors v10 :=
1
2T7(sj)vj and v42a, v42b :=
1
2T6(sj)vj are evaluated at the external baseline Mk (kext ∈{7, 6})
and therefore depend exclusively on links outside B16; hence v10, v42a, v42b are deterministic con-
stants under the block conditional measure µB16. For each grouped (y, u) pair, conditioning the
single-link covariance on B16 \ {u} isolates the Term-1 vector multiplying 2u (written in the S3
quaternion product where a (4, 2) full staple has value u p with unit partner p ∈B16 \ {u}):
wA = v10 + v42apa + v42bpb (Group A), wB = v42apa + v42bpb (Group B), and wC = v10 + v42apa
(Group C). Taking EµB16[∥w∥2] with deterministic external vectors ∥v10∥≤¯xHK, ∥v42a∥, ∥v42b∥≤
¯yHK and distinct internal partners pa̸ = pb bounds cross-terms by 2µ1¯xHK¯yHK and 2µ11¯y2
HK, while
Cauchy–Schwarz yields E[∥w∥] ≤
p
E[∥w∥2].
Because the 2u Stein normalization already car-
ries sdνB(2u · e) ≤1, dividing by
√
2 ·
p
3/2 =
√
3 (geodesic dHS factor 1/
√
2 on Dvy times
λHaar
1
= 3/2 normalization) gives (25), while the remaining Term-2 pieces T2,1 = (Mstein −T1)+ and
T2,42 = (M42,2link −T1)+ (whenever M42,2link < M2link) are retained linearly in the ungrouped plus
partial sums (Appendix B).
□
6. Infinite-Volume Mass Gap, Global Poincaré Gap, and D4 Reflection Positivity
Theorem 6.1 (From B16 Contraction to Infinite-Volume Mass Gap, Global Poincaré, and T2 ≥0).
Suppose αHK(γ) < 1 on B16 with block spectral gap λ1,B16 := λ1,1(1 −αint) > 0. Then:
(a) Finite-torus weighted Neumann series and infinite-volume uniqueness. Let D = (Db,b′) be
the block Dobrushin interdependence matrix indexed by the B16 blocks of a finite D4 torus
Λ of side L ∈4N, so supb
P
b′̸=b Db,b′ ≤αHK < 1. Because each block b interacts only
with blocks b′ at temporal separation |x4(b) −x4(b′)| ≤2, for any 0 < m < 1
2 log(1/αHK)
the exponentially weighted matrix (Dm)b,b′ := em|x4(b)−x4(b′)|Db,b′ satisfies ∥Dm∥ℓ∞→ℓ∞≤
e2mαHK < 1. Hence (I −Dm)−1 = P∞
n=0 Dn
m converges uniformly in Λ, yielding exponential
decay of block-to-block influence uniformly in L and a unique infinite-volume Gibbs measure
µHK
∞
[2, 3] with isotropic correlation mass gap miso ≥1
2 log(1/αHK).
(b) Global Poincaré spectral gap. Inside each 16-link block B16, let Pih := Eµi[h] be the single-
link conditional expectation on L2(µB16), and define the continuous-time Glauber generator
LSG := P
i∈B16(Pi −I) with semigroup ft := etLSGf. For j̸ = i, differentiating Pih along a
unit tangent at j and applying Cauchy–Schwarz with the single-link Poincaré gap λ1,1 gives
|∇j(Pih)| ≤Eµi[|∇jh|] + sdµi(∇jHeﬀ)
q
Varµi(h) ≤Eµi[|∇jh|] + (Cint)ij (Eµi[∥∇ih∥2])1/2,
while ∇i(Pih) = 0, with symmetric matrix (Cint)ij := nsame(i, j) csame + ndiﬀ(i, j) cdiﬀof
uniform row sum αint = 4csame + 29cdiﬀ< 1. Setting Gi(h) := ∥∇ih∥L2(µB16) and G(h) :=
(Gi(h))i∈B16 yields entrywise G(PSGh) ≤
 I −
1
16(I −Cint)

G(h) for PSG :=
1
16
P
i Pi,
so the exponential product formula gives G(ft) ≤e−t(I−Cint)G(f) and hence ∥G(ft)∥2 ≤
e−t(1−αint)∥G(f)∥2. Since −d
dt VarµB16(ft) = 2 P
i E[Varµi(ft)] ≤
2
λ1,1 ∥G(ft)∥2
2, integrating


10
LLUÍS ERIKSSON
over t ∈[0, ∞) establishes the exact first-power block spectral gap
VarµB16(f) ≤
2
λ1,1
∥G(f)∥2
2
Z ∞
0
e−2t(1−αint) dt =
1
λ1,1(1 −αint)
X
i∈B16
∥∇if∥2
L2(µB16),
(26)
i.e. λ1,B16 ≥λ1,1(1−αint) (cf. [5]). Across distinct blocks, because the B16 tiling sublattice T16
is translation-invariant and centrally symmetric (x 7→−x maps every star incidence of (b, b′)
to (−b, −b′) with identical multi-star anchor counts), the uniform block interdependence
upper-bound matrix ¯D is symmetric ( ¯Db,b′ = ¯Db′,b), so its column sums equal its row sums
(supb′ P
b̸=b′ ¯Db,b′ = supb
P
b′̸=b ¯Db,b′ ≤αHK) and Schur’s test gives ∥¯D∥ℓ2→ℓ2 ≤αHK <
1.
Applying the tower property CovµΛ(EµB16[f], h) = CovµΛ(f, h) with the Zegarliński–
Dobrushin sweeping inequality [13] implies
VarµΛ(f) ≤
1
λ1,B16(1 −αHK)2 EµΛ

∥∇f∥2
HS

for all smooth cylinder functions f uniformly in Λ.
By weak convergence and density
of smooth Lipschitz cylinder functions in H1(µHK
∞), the infinite-volume Glauber–Langevin
generator has spectral gap λ∞
P ≥λ1,B16(1 −αHK)2 > 0.
(c) Osterwalder–Seiler reflection positivity and T2 ≥0 on D4. The site reflection Θ0(x) :=
(x1, x2, x3, −x4) preserves D4 and maps every triangular plaquette either onto itself or
into the opposite half-space, yielding reflection positivity ⟨Θ0F, F⟩µHK
∞
≥0 [9]. Although
(0, 0, 0, 1) /∈D4, the diagonal shift b3 := (0, 0, 1, 1) ∈D4 conjugates Θ0 into the shifted
D4-preserving reflection
Θ1 := Tb3Θ0T −1
b3 ,
Θ1(x1, x2, x3, x4) = (x1, x2, x3, 2 −x4),
which reflects across the hyperplane {x4 = 1} and satisfies Θ1T2 = Θ0 for the two-step
temporal translation T2(x) = x + (0, 0, 0, 2) ∈D4.
Consequently, the two-step transfer
matrix T2 on the physical Hilbert space HOS is self-adjoint and positive (T2 ≥0), and its
physical mass gap satisfies mphys ≥miso ≥1
2 log(1/αHK) > 0.
7. Certified Zero-Float Numerical Results and Formal Verification
The standalone certifier code/certify_ym182.py is strictly AST-audited to contain zero floating-
point literals and zero float() calls (AST_FLOATS=0/0), using only exact int/Fraction arithmetic
and outward-rounded interval arithmetic (mpmath.iv, mp.dps=36, iv.dps=28). Crucially, both
the direct-HK base engine and the joint-sign engine use the uniform Bi̸ = 0 Holley–Stroock cross-
Hessian leading factor
clead := min

1, Ths
q
1 −1
4r21(B2max)

(27)
(see Appendix A) and consistent 2ui-normalized Stein remainders ∆Hrem,0, ensuring uniform rigor
for all non-zero local fields Bi.
Tables 1–3 report all 24 certified rows (SHA-256 prefix 0fd3d879f37503cf). Table 1 establishes
the new 4D D4 SU(2) heat-kernel mass-gap frontier at γ = 1383/10000 = 0.1383 (1.364966 γDK,
αHK ≤0.975190 < 1), advancing our previous B16 heat-kernel record (γ = 0.1257, 1.2405 γDK [4])
by +10.02%. Table 2 certifies the exact Clebsch–Gordan Wilson–Bessel matching anatomy from
γ = 0.09 all the way to the 1-link S3 ceiling γ = 0.1438, proving cη
1 < 0 strictly and q+([0, 1]) > 0
on every row while verifying the exact five-term G2 sample value. Table 3 provides a head-to-
head comparison against the direct-HK baseline s2c and against ungrouped (1, 0) + (4, 2) bounds:
at γ = 0.1375 and γ = 0.1383, the joint-sign + multi-star engine certifies αHK ≤0.911597 and
0.975190 < 1 where direct-HK s2c already fails (1.006122 and 1.072784 > 1), while rows T3-R7
and T3-R8 quantify the exact residual budget up to the 1-link S3 ceiling γ = 0.14380.


WILSON–BESSEL MATCHING, JOINT-SIGN CANCELLATION, AND MULTI-STAR D4 HK MASS GAP
11
Table 1. Table 1 (8 rows): Certified 4D D4 SU(2) heat-kernel Joint-Sign + Multi-
Star B16 frontier (outward-rounded upper bounds on αHK, αint, clead and lower
bounds on γ/γDK, λ1,1, miso, λ∞
P ).
ID
γ
t = 1/(4γ)
γ/γDK ≥
β∗(t)
αHK ≤
αint ≤
λ1,1 ≥
miso ≥
λ∞
P ≥
T1-R1
1383/10000
1.807664
1.364966
0.2683493
0.97519003
0.36042636
1.40968134
0.01256146
0.00055496
T1-R2
69/500
1.811594
1.362005
0.2667436
0.95901714
0.36015833
1.40916117
0.02092316
0.00151439
T1-R3
137/1000
1.824817
1.352135
0.2614128
0.86736899
0.34071026
1.41583967
0.07114540
0.01642028
T1-R4
271/2000
1.845018
1.337331
0.2534802
0.75119293
0.31367600
1.42512045
0.14304638
0.06054889
T1-R5
133/1000
1.879699
1.312657
0.2404343
0.60008595
0.27362331
1.43876149
0.25534119
0.16714139
T1-R6
129/1000
1.937984
1.273178
0.2200402
0.43151670
0.22016282
1.45638539
0.42022453
0.36704193
T1-R7
1257/10000
1.988862
1.240609
0.2036876
0.33166276
0.18390442
1.46761276
0.55181831
0.53498774
T1-R8
10133/100000
2.467186
1.000087
0.0989629
0.05260610
0.04050144
1.49811740
1.47246167
1.29018311
Table 2. Table 2 (8 rows):
Exact Clebsch–Gordan Wilson–Bessel matching
anatomy from γ = 0.09 to the 1-link S3 ceiling γ = 0.1438, proving cη
1 < 0 strictly
and positive bin-0 enclosure q+([0, 1]) > 0 on w ∈[0, 1]. Each row uses an exact
10−9-scale rational β∗(t) (e.g. 67087337/250000000 at T2-R6, rounded to 7 digits be-
low); ∥ηrem,3∥∞is a conservative 64-bin first-order Taylor interval bound (h = 1/64).
For the canonical sample geometry ∥M∥= 2, σ = 1/2, s1 ·M = s2 ·M = 1, b = 2β∗,
the companion JSON certifies Gsamp
2
∈[0.00587384, 0.00587385] at T2-R6.
ID
γ
β∗(t)
cW ≥
|cη
1/2| ≤
cη
1 ≤
cη
3/2 ≤
∥η∥∞≤
∥ηrem,3∥∞≤q+([0, 1]) ≥
T2-R1
9/100
0.0620524 0.9995190 1.0 × 10−11 −0.00043641 0.00000857 0.00134467
0.00000212
0.00000006
T2-R2 10133/100000 0.0989629 0.9987780 2.4 × 10−10 −0.00106846 0.00003272 0.00334110
0.00000576
0.00000043
T2-R3
23/200
0.1539484 0.9970505 7.0 × 10−11 −0.00245766 0.00011352 0.00784775
0.00001546
0.00000242
T2-R4
1257/10000
0.2036876 0.9948529 2.5 × 10−10 −0.00412405 0.00024539 0.01340696
0.00002974
0.00000710
T2-R5
271/2000
0.2534802 0.9920598 1.7 × 10−10 −0.00613564 0.00044255 0.02028863
0.00005061
0.00001634
T2-R6
1383/10000
0.2683493 0.9911124 1.0 × 10−10 −0.00679700 0.00051499 0.02258604
0.00005833
0.00002028
T2-R7
141/1000
0.2829322 0.9901334 6.0 × 10−11 −0.00747104 0.00059230 0.02494356
0.00006663
0.00002476
T2-R8
719/5000
0.2982956 0.9890488 2.0 × 10−10 −0.00820739 0.00068056 0.02753670
0.00007620
0.00003021
Table
3. Table
3
(8
rows):
Head-to-head
comparison
of
αHK
:=
min(Sms
10+42, Sung
10+42) + S40 vs. Direct-HK baseline αs2c, grouped vs. ungrouped
(1, 0) + (4, 2) bounds, (4, 0) budget, audited clead, and R∆h cross-Hessian bound
through the 1-link ceiling γ = 0.14380 (on uncertified rows T3-R7/T3-R8, min
selects the tighter ungrouped branch).
ID
γ
Cert
αHK ≤
αs2c ≤
Sms
10+42 ≤
Sung
10+42 ≤
S40 ≤
clead ≤
HR∆h
diﬀ
≤
T3-R1
133/1000
Yes
0.60008595
0.64673188
0.26171724
0.27454379
0.33836872
0.88743954
0.00068452
T3-R2
271/2000
Yes
0.75119293
0.81960703
0.32862097
0.33853745
0.42257197
0.89233613
0.00093287
T3-R3
273/2000
Yes
0.82606135
0.90629475
0.36175521
0.36990996
0.46430614
0.89454036
0.00105412
T3-R4
137/1000
Yes
0.86736899
0.95441589
0.38002283
0.38713711
0.48734617
0.89569918
0.00112008
T3-R5
11/80
Yes
0.91159668
1.00612218
0.39956619
0.40551992
0.51203050
0.89689724
0.00118985
T3-R6
1383/10000
Yes
0.97519003
1.07278420
0.42667624
0.42970311
0.54851380
0.89791947
0.00130991
T3-R7
7/50
No
1.18591328
1.33317545
0.52124365
0.51932491
0.66658838
0.90351661
0.00160320
T3-R8
719/5000
No
1.87883025
2.20528480
0.83336392
0.80840784
1.07042241
0.91586465
0.00249254
In addition to the 24-row interval certificate, our companion suite provides two independent
layers of verification:
(1) Zero-Axiom Lean 4.36.0 Formalization (lean/Core.lean): compiled cleanly with
-DwarningAsError=true and zero sorry, with every #print axioms reporting “does not
depend on any axioms”. It formally verifies five theorems:


12
LLUÍS ERIKSSON
• b16_multistar_anchor_partition,
• joint_sign_partner_absorption_bound,
• peter_weyl_u2_power_sum_identities,
• five_term_g2_zero_field_identity,
• hk_frontier_dk_ratio_arithmetic.
(2) Four Independent Verification Tests (code/test_ym182.py, 4/4 passing in pytest):
(i) AST zero-float and 24/24-row schema/sign/frontier verification; (ii) standalone L = 4
D4 torus audit of the 240-link multi-star partition (48 + 48 + 48 anchors) and reflection
invariance under Θ0 and Θ1 = Tb3Θ0T −1
b3 ; (iii) direct 2000-node S3 numerical quadrature
confirming both (5) and the five-term G2 identity (21) to < 10−10; and (iv) random 4D
Rayleigh-quotient verification of (20) and (17) across 500 configurations.
Appendix A. Audited Bi̸ = 0 Cross-Hessian Factor and 2ui-Normalized Stein
Remainder
To prevent non-conservative Haar approximations when the local effective field Bi̸ = 0, every
L2(µi) cross-Hessian bound in both the direct-HK and joint-sign engines obeys the following exact
uniform estimate.
Lemma A.1 (Uniform Bi̸ = 0 Holley–Stroock Gradient Factor). Let µi be a single-link measure
on (S3, gHS = 2gS3) with density proportional to exp(Bi ·ui −Hrem(ui)), satisfying |Bi| ≤Bmax and
osc(Hrem) ≤Hrem,osc, and let Ths := exp(Hrem,osc/2). For every unit vector v ∈R4,
∇i(ui·v)

L2(µi) =
1
√
2 Eµi

1−(ui·v)21/2 ≤clead
√
2 ,
clead := min

1, Ths
q
1 −1
4r21(B2max)

. (28)
Proof. Since gHS = 2gS3, ∥∇i(ui · v)∥2
HS = 1
2(1 −(ui · v)2) ≤1
2, giving the trivial bound 1/
√
2.
On the other hand, under νBi the second moment of ui · v is minimized when v ⊥Bi, where
EνBi[(ui · v)2] = 1
4r21(|Bi|2). Because r21(x) = eI2(x)/eI1(x) is strictly decreasing on x ≥0, EνBi[1 −
(ui · v)2] ≤1 −1
4r21(B2
max). Applying the Holley–Stroock density-ratio factor eHrem,osc = T 2
hs [7]
yields (28).
□
Similarly, in the B16 heat-bath Stein identity for Eµ0[2u0 · e] = 1
2B0 · e −Ψ(B0) · e + ∆Hrem,0 · e
(with Ψ(B) := 2Φ(B) = g(|B|2)B, ∥D2Ψ(B)∥op ≤CDΦ(Bmax)|B|), the one-link tilt remainder
∆Hrem,0·e := Eµ0[2u0·e]−EνB0[2u0·e] satisfies both the uniform path-interpolation bound |∆Hrem,0·
e| ≤1
2ThsHrem,osc (since sdνB(2u0·e) ≤1 and sdµt(Hrem) ≤1
2Hrem,osc) and the Z2-parity Bessel odd-
quadratic covariance bound using exact factor 1 (consistent with sdνB(2u0·e) ≤1) on the odd-parity
and denominator remainder terms, and exact factor 1
2Ccov,3(Bmax) (since | CovνB(2u · e, (u · v)2)| ≤
Ccov,3(Bmax)|B| with Ccov,3(0) = 1/8) on the leading quadratic term 1
2(bs · S0)2.
Appendix B. Self-Contained B16 Resolvent, Remainder, and Moment Assembly
For full self-containedness of Theorem 1.1 and Tables 1–3, we record the explicit analytical
formulas implemented in code/certify_ym182.py:
(1) Single-link Barta–Sturm–Liouville base and character-expansion boxes.
With
fundamental character coeﬀicient cF := e−3t/2, on each k-staple box m ∈[mℓ, mh] ⊂[0, k]
(k ∈{7, 6, 4}) the exact Peter–Weyl character expansion ZHK(S0; S1, . . . , Sk) = Zbg(1 + bs ·
S0 + xrem) (detailed in [4, Sec. 2–3]) satisfies Zbg ≥Zmin := 1 + 2c2
F (m2
ℓ−k) + 32
3 c4
F S(k)
4,lo −
Zbg,rest,k > 0, |bs| ≤aℓ:= Nhi/Zmin, and |xrem| ≤εℓ:= Z1rem,∞/Zmin, where S(k)
4,lo is
the exact piecewise-quadratic lower bound on the quartic invariant S(k)
4
and Nhi bounds


WILSON–BESSEL MATCHING, JOINT-SIGN CANCELLATION, AND MULTI-STAR D4 HK MASS GAP
13
the dipole numerator ∥4c2
F Mk + 32
3 c4
F T3∥+ bF,rest,k. For k = 7, the minimax linear tilt
κℓ:=
1
2aℓlog 1+aℓ
1−aℓ(with κ7 := maxℓκℓ) yields per-star centered oscillation
h1,barta = −1
2 log(1 −a2
ℓ) −(1 −κℓ+ log κℓ) + log 1 −aℓ+ εℓ
1 −aℓ−εℓ
,
giving Hrem,osc = 8 maxℓh1,barta, single-link spectral gap λ1,1 = 3
2e−Hrem,osc, Ths = eHrem,osc/2,
T1 = eHrem,osc, and Bmax,barta = 8κ7 maxℓaℓ. The Bessel cubic/second-derivative/covariance
constants CDΦ(Bmax) and Ccov,3(Bmax) are outward-rounded maxima over 16 subintervals
of [0, B2
max] of 6|g′| + 4x|g′′| (with g(x) = 1
2(1 −r21(x))) and of the 8-bin odd-quadratic co-
variance envelope
p
((8s −2)/3)2A2 + 16s(1 −s)B2 (A = 3|g′|, B = 1
16r2
21−g′) [5, App. A].
(2) Internal block gap and k-link resolvent constants MS. On each 7-staple box, the
joint-sign raw single-link bounds are
sdjoint
diﬀ= Ths
Ljoint,7
2
√
2
+ 2
√
2 m ϕ′′
β∗(w0) sdquad +2
√
2 m2(mcap,6 + 1)|ϕ′′′
β∗(wmin)|
+ gdiﬀ
1,nl + HR∆h
diﬀ
p
λ1,1
,
Hjoint
diﬀ
= clead
2
Ljoint,7 + 2m ϕ′′
β∗(wmin) + 2m2(mcap,6 + 1)|ϕ′′′
β∗(wmin)|
+ 4q0(1 + m) + 2
√
2 gdiﬀ
1,nl + HR∆h
diﬀ,
paired with the direct-HK character-expansion bounds sdsame, sddir
diﬀ, Hraw
same, Hdir
diﬀ[4, Sec. 3]
upgraded with clead/
√
2 (Lemma A.1), taking
sddiﬀ:= min
 sddir
diﬀ, sdjoint
diﬀ

,
Hraw
diﬀ:= min
 Hdir
diﬀ, Hjoint
diﬀ

,
and setting csame = sdsame /
p
λ1,1, cdiﬀ= sddiﬀ/
p
λ1,1, hsame = Hraw
same/λ1,1, hdiﬀ=
Hraw
diﬀ/λ1,1, αint = 4csame + 29cdiﬀ, λ1,B16 = λ1,1(1 −αint) (proved in (26)), Mres = λ−1
1,B16,
and CSB = 4λ−1/2
1,B16. For any subset S ⊂B16 of size k = |S| with internal spectral radius
ρS and external column sums hj(S), defined by
ρS := max
i∈S
 ns,icsame + nd,icdiﬀ

,
hj(S) :=
X
i∈S
 ns,jihsame + nd,jihdiﬀ

,
the shared-neighbor ℓ2 conditioning constant is
MS := min

CSB,
s
k
λ1,1(1 −ρS)

1 +
 P
j∈B16\S hj(S)21/2
1 −αint



,
evaluated on the six exact B16 subsets {1-link, 2s42, 2d40, 340, 442, 440}.
(3) Binned-m E≥2 and R∆h derivative bounds. For each integer cap mc ∈{1, . . . , 8} with
bc = mcβ∗, Theorem 4.1(b) bounds ∥η∥L2(ν) ≤|cη
1|√1 + u2 + u4 +4|cη
3/2|+5|cη
2|+∥ηrem,3∥∞
and
∥η∥L4(ν) ≤min

∥η∥∞, |cη
1|(3 + 6u2 + 6u4 + 3u6 + u8)1/4 + 4|cη
3/2| + 5|cη
2| + ∥ηrem,3∥∞

,


14
LLUÍS ERIKSSON
with u2k = (2k + 1)
b2k
c
4k(2k+1)!
eI2k+1(b2
c)
eI1(b2c) . With E≥3 = (1 + ∥η∥∞)8 −1 −8∥η∥∞−28∥η∥2
∞,
Cauchy–Schwarz gives ∥F≥2∥L2(ν) ≤28∥η∥2
L4(ν) + E≥3 and |E≥2| ≤28∥η∥2
L2(ν) + E≥3. Dif-
ferentiating under the νβ∗M8 integral gives
D1E1,rem,3 =
 ∥η′
rem,3∥∞+ 8β∗∥ηrem,3∥∞
p
E[c2],
D1E≥2 = ∥η′∥L2∥P7 −1∥L2 + β∗
p
E[c2]∥F≥2∥L2,
with analogous D2 bounds via the exact S3 4th moments of Theorem 4.1(a). On each of 32
m-bins of [0, 8], S3 orthogonality |(si·M8)(vi·vj)+(si·vj)(vi·M8)| ≤m bounds D1G1, D2G1
(and similarly G3/2, G(1)
2 ); with (1+ E)lo > 0.85 and fracE := (|G1|max + Erem,tot)/(1+ E)lo
this yields
D1R∆h(mc) = fracE D1G1(mc) + (1 + E)−1
lo
 D1G3/2,2 + D1E1,rem,3 + D1E≥2

,
HR∆h
diﬀ(mc) = 1
2 fracE D2G1(mc) + 1
2(1 + E)−1
lo
 D2G3/2,2 + D2E1,rem,3 + D2E≥2

+ 1
2(1 + E)−2
lo (D1E)2.
(4) Moment bounds, coupled Stein fixed point, and final αHK assembly. The uniform
1-link and distinct-pair moment bounds under µB16 are
µ1 = µ11 = min

1, eHrem,osc  1
4Bmaxr21(B2
max) + 1

−1

,
µ2 = min

1, eHrem,osc 1 −3
4r21(B2
max)

.
Iterating the monotone 5-tuple coupled B16 heat-bath Stein operator F of [4, Sec. 4] (with
audited 2ui-normalized ∆Hrem,0 from Appendix A) on (Mstein, M2link, M42,2link, M3link,
M4link) and inflating by (1 + 10−10) certifies a strict post-fixed point F(M) ≤M, yielding
T2,1 = (Mstein −T1)+ and T2,42 = (M42,2link −T1)+ whenever M42,2link < M2link. Sweeping
nsw ∈{24, 32} m-boxes on each star type gives
Spart
10
= max
k

rem10 +
1
√
3
 8v(1,0)
lin
Mstein + 6v(1,0)
lin
T2,1

,
Spart
42
= max
k

rem42 +
1
√
3
 3v(4,2)
lin
M42,2link + 15v(4,2)
lin
T2,42

,
Sjoint
40
= max
k

1
√
3

3(mMstein + 3M2link)(|ϕ′
β∗| + 4q0) + 12MsteinLjoint,4

+ rem40

,
where rem40 = 3(dg40,p + dgG1
40,p) + 6(dg40,d + dgG1
40,d) + ∆hR∆h
40
incorporates Theorem 3.1(b)
and P1–P4, and S40 := min(Sjoint
40
, Ss2c
40 ). Finally,
Sms
10+42 := Spart
10
+ Spart
42
+ T grouped
1
,
αHK := min
 Sms
10+42, Sung
10+42

+ S40.
References
1. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2960.
2. R. L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of its
regularity, Theory of Probability and Its Applications 13 (1968), no. 2, 197–224.
3. R. L. Dobrushin and S. B. Shlosman, Constructive criterion for the uniqueness of Gibbs field, Statistical Physics
and Dynamical Systems (1985), 347–370.
4. Lluís Eriksson, Exact sixteen-link heat-bath block decimation and three-orbit matrix resolvent certification for
four-dimensional D4 SU(2) heat-kernel yang–mills, AI Research Repository (airr.science), Record ARR-2026-
8K2M7P4Q9N3X6V1R, 2026.


WILSON–BESSEL MATCHING, JOINT-SIGN CANCELLATION, AND MULTI-STAR D4 HK MASS GAP
15
5.
, Sixty-four-link hyper-block (B64) infinite-volume tiling of four-dimensional D4, entrywise vectorized
glauber–poincaré resolvents, and exact S3 bessel odd-quadratic covariance bounds breaking the 1-link haar-W1
and 2-link adversarial ceilings for SU(2) wilson yang–mills, AI Research Repository (airr.science), Record
ARR-2026-2YQ53P57EQ9919FB, 2026.
6. James Glimm and Arthur Jaffe, Quantum physics: A functional integral point of view, 2nd ed., Springer-Verlag,
New York, 1987.
7. Richard Holley and Daniel W. Stroock, Logarithmic Sobolev inequalities and stochastic Ising models, Journal of
Statistical Physics 46 (1987), no. 5–6, 1159–1194.
8. P. Menotti and E. Onofri, The action of SU(N) lattice gauge theory in terms of the heat kernel on the group
manifold, Nuclear Physics B 190 (1981), no. 2, 288–300.
9. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
10. Erhard Seiler, Gauge theories as a problem of constructive quantum field theory and statistical mechanics, Lecture
Notes in Physics, vol. 159, Springer-Verlag, Berlin, 1982.
11. Barry Simon, Representations of finite and compact groups, Graduate Studies in Mathematics, vol. 10, American
Mathematical Society, Providence, RI, 1996.
12. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
13. Boguslaw Zegarlinski, The strong decay to equilibrium for the stochastic dynamics of unbounded spin systems on
a lattice, Communications in Mathematical Physics 175 (1996), no. 2, 401–432.

