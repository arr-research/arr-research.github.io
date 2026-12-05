# Holomorphic Strip-Amplification Cascades and Multi-Step Linearized Telescoping for Balaban Renormalization-Group Fixed Points Beyond the Single-Step Banach Barrier

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-7AWPF1AS2H9CFADE v1  
**Date:** 2026-12-05

## Abstract

We establish a self-contained Banach-space and complex-strip analyticity framework that extends fixed-point existence, local uniqueness, and quantitative ball enclosures for scale-coarsening renormalization-group (RG) operators far beyond the single-step Banach contraction barrier ||DF(H_0)||_eta = 1. First, we prove the sharp quadratic Newton-Banach fixed-point ball theorem under ||DF(H_0)|| <= theta_0 < 1, ||F(H_0) - H_0|| <= Delta, and sup (1/2)||D^2 F|| <= M, deriving the cancellation-free radius r_* = 2 Delta / ((1 - theta_0) + sqrt((1 - theta_0)^2 - 4 M Delta)), sharp worst-case ball Lipschitz bound theta_ball = 1 - sqrt((1 - theta_0)^2 - 4 M Delta), and an explicit scalar extremal proving unimprovable sharpness whenever 4 M Delta > (1 - theta_0)^2. Second, for scale-amplifying holomorphic RG maps F : X_{eta_k} -> X_{eta_{k+1}} (eta_{k+1} <= b eta_k, b > 1), we prove both the 1-step strip-amplification cascade and an exact m-step linearized telescoping enclosure r_k^{tele}(m) = L_{k-m->k} r_{k-m} + sum_{s=0}^{m-1} L_{k-s->k}(Delta_{k-s} + M_{k-s} r_{k-s-1}^2) that strictly improves 1-step propagation whenever A := DF(H_0) is submultiplicative (L_{k-2->k} < L_{k-2->k-1} L_{k-1->k}) while preserving every intermediate defect and quadratic remainder (making it immune to nilpotent counterexamples). Third, on the periodic Wiener algebra A_eta(T) equipped with the true exponential norm ||f||_{A_eta} = sum_{n in Z} |f_hat_n| e^{eta |n|} (||cos||_{A_eta} = e^eta), we prove the exact decimation isometry ||T_b||_{A_eta -> A_{b eta}} = 1 and high-harmonic contraction ||T_b||_{dot{A}_eta -> dot{A}_{eta'}} = e^{-(b eta - eta')}, certifying in 48-digit outward-rounded mpmath.iv arithmetic both an explicit analytical Wiener RG model across eta in [0, 3] (crossing the linear barrier ln 2 ~= 0.69315 up to theta_0(3) > 38.7 in 3 strip-doubling hops) and a complete self-contained 8-level b = sqrt(2) ladder through eta = 1.6971 (theta_same = 6.8400). All 24 table rows pass standalone zero-float certification, 4/4 tests, and five literally zero-axiom Lean 4.36.0 theorems.

---

HOLOMORPHIC STRIP-AMPLIFICATION CASCADES AND MULTI-STEP
LINEARIZED TELESCOPING FOR BALABAN RENORMALIZATION-GROUP
FIXED POINTS BEYOND THE SINGLE-STEP BANACH BARRIER
LLUIS ERIKSSON
Abstract. We establish a self-contained Banach-space and complex-strip analyticity framework
that extends fixed-point existence, local uniqueness, and quantitative ball enclosures for scale-
coarsening renormalization-group (RG) operators far beyond the single-step Banach contraction
barrier ∥DF(H0)∥η = 1.
First, we prove the sharp quadratic Newton–Banach fixed-point ball
theorem under ∥DF(H0)∥≤θ0 < 1, ∥F(H0) −H0∥≤∆, and sup 1
2∥D2F∥≤M, deriving the
cancellation-free radius r∗= 2∆/((1 −θ0) +
√
(1 −θ0)2 −4M∆), sharp worst-case ball Lipschitz
bound θball = 1 −
√
(1 −θ0)2 −4M∆, and an explicit scalar extremal proving unimprovable sharp-
ness whenever 4M∆> (1 −θ0)2. Second, for scale-amplifying holomorphic RG maps F : Xηk →
Xηk+1 (ηk+1 ≤bηk, b > 1), we prove both the 1-step strip-amplification cascade and an exact m-step
linearized telescoping enclosure rtele
k
(m) = Lk−m→k rk−m + ∑m−1
s=0 Lk−s→k(∆k−s + Mk−sr2
k−s−1)
that strictly improves 1-step propagation whenever A := DF(H0) is submultiplicative (Lk−2→k <
Lk−2→k−1Lk−1→k) while preserving every intermediate defect and quadratic remainder (making it
immune to nilpotent counterexamples). Third, on the periodic Wiener algebra Aη(T) equipped with
the true exponential norm ∥f∥Aη = ∑
n∈Z | ˆfn|eη|n| (∥cos ∥Aη = eη), we prove the exact decima-
tion isometry ∥Tb∥Aη→Abη = 1 and high-harmonic contraction ∥Tb∥˙Aη→˙Aη′ = e−(bη−η′), certifying
in 48-digit outward-rounded mpmath.iv arithmetic both an explicit analytical Wiener RG model
across η ∈[0, 3] (crossing the linear barrier ln 2 ≈0.69315 up to θ0(3) > 38.7 in 3 strip-doubling
hops) and a complete self-contained 8-level b =
√
2 ladder through η = 1.6971 (θsame = 6.8400).
All 24 table rows pass standalone zero-float certification, 4/4 tests, and five literally zero-axiom
Lean 4.36.0 theorems.
1. Introduction
In Balaban’s multiscale renormalization-group (RG) program for four-dimensional lattice gauge
theories [1, 2], real-space exponential localization of fixed-point effective actions and fluctuation
propagators depends on certifying the existence, local uniqueness, and quantitative norm enclosure
of the RG fixed point H∗= F(H∗) on wide complex momentum strips | Im zµ| ≤η. When one ap-
plies a direct single-step Banach or Newton–Kantorovich contraction argument [5] on a fixed Banach
space Xη of strip-η holomorphic symbols, the Fréchet derivative norm θ0(η) := ∥DF(H0)∥Xη→Xη
grows rapidly with η because complexified propagators and blocking symbols amplify exponentially
as eη. Consequently, direct single-step contraction hits a hard barrier θ0(η) = 1 at a relatively nar-
row strip (e.g. η = ln 2 ≈0.69315 in the Wiener model below, or η ≈0.50 for the four-dimensional
D4 Qsym RG operator), even though the true fixed point H∗remains holomorphic on much wider
strips.
In this paper we resolve this barrier conceptually and quantitatively through three self-contained
theorems:
(1) Sharp Quadratic Newton–Banach Ball Theorem and Exact Extremal Obstruc-
tion (Theorem 2.1): For any C2 map F on a Banach space X with ∥DF(H0)∥≤
θ0 < 1, ∥F(H0) −H0∥≤∆, and sup 1
2∥D2F∥≤M, the exact discriminant criterion
Date: December 5, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-7AWPF1AS2H9CFADE v1  [Mathematical Physics]  5 Dec 2026


2
LLUIS ERIKSSON
κNK := 4M∆/(1 −θ0)2 < 1 yields the unique fixed point in B(H0, r∗) with cancellation-
free radius r∗= 2∆/((1 −θ0) +
p
(1 −θ0)2 −4M∆) and sharp worst-case Lipschitz bound
θball = 1 −
p
(1 −θ0)2 −4M∆, while 4M∆> (1 −θ0)2 admits an explicit scalar quadratic
obstruction with no real fixed point.
(2) Holomorphic Strip-Amplification Cascade and Exact Multi-Step Linearized
Telescoping (Theorem 3.1):
For any scale-coarsening map F
:
Xηk
→
Xηk+1
(ηk+1 ≤bηk, b > 1) across a nested Banach scale, a base fixed point H∗∈Bη0(H0, r0)
propagates rigorously to arbitrary widths ηN via rk+1 = ∆k+1 + Lk→k+1rk + Mk+1r2
k
even where same-strip ∥DF∥Xη→Xη ≫1. Moreover, iterating the exact Taylor identity
e = δj + Ae + Rj(e) yields the exact m-step linearized telescoping enclosure (8), which
strictly beats 1-step propagation whenever A := DF(H0) has submultiplicative multi-step
norm (Lk−2→k < Lk−2→k−1Lk−1→k) without omitting intermediate defects or quadratic
remainders.
(3) Exact Wiener-Algebra Decimation Isometry and Certified Applications (The-
orem 4.1): On the periodic Wiener algebra Aη(T) with true exponential norm ∥f∥Aη :=
P
n∈Z | ˆfn|eη|n| (∥cos ∥Aη = eη), we prove ∥Tb∥Aη→Abη = 1 and ∥Tb∥˙Aη→˙Aη′ = e−(bη−η′),
and certify in 48-digit outward-rounded mpmath.iv arithmetic [6] both an explicit nonlin-
ear Wiener RG model across η ∈[0, 3] (crossing ln 2 ≈0.69315 up to θ0(3) > 38.7 in 3
hops, Table 1) and a complete self-contained 8-level b =
√
2 ladder through η = 1.6971
(θsame = 6.8400, Tables 2–3, Figure 1).
Remark 1.1 (Epistemic Scope). Theorems 2.1, 3.1, and 4.1 are completely self-contained functional-
analytic theorems proved in full inline. Every entry of Table 1 is certified end-to-end from the
explicit Wiener-algebra operator (13) and the printed four-term rational polynomial f0 in (14).
Tables 2 and 3 print all exact rational conservative inputs (θ0, M, ∆, Lk−1→k, Lk−2→k) modeled on
the four-dimensional Gaussian D4 Qsym (κ = 4) RG ladder [4, 3], so every output enclosure in
Tables 2–3 is directly verifiable from the PDF alone; deriving the underlying lattice operator norms
on D4 lies outside the present paper, and we make no claims regarding interacting non-Abelian
large-field stability or the continuum Yang–Mills mass gap.
2. Sharp Quadratic Newton–Banach Fixed-Point Ball Theorem
Theorem 2.1 (Sharp Quadratic Newton–Banach Ball Theorem and Extremal Obstruction). Let
(X, ∥· ∥) be a Banach space, let H0 ∈X, and let F : U →X be C2-Fréchet differentiable on an
open neighborhood U of B(H0, R) (R > 0). Suppose there exist constants θ0 ∈[0, 1), ∆≥0, and
M > 0 such that
∥F(H0) −H0∥≤∆,
∥DF(H0)∥≤θ0,
sup
H∈B(H0,R)
1
2∥D2F(H)∥≤M,
(1)
and suppose the Newton–Kantorovich discriminant parameter satisfies
κNK :=
4M∆
(1 −θ0)2 < 1,
r∗:=
2∆
(1 −θ0) +
p
(1 −θ0)2 −4M∆
≤R.
(2)
Then:
(1) Existence, Local Uniqueness, and Sharp Worst-Case Contraction:
F maps
B(H0, r∗) into itself, admits a unique fixed point H∗∈B(H0, r∗), and satisfies the sharp
worst-case Lipschitz bound
∥F(H1) −F(H2)∥≤θball ∥H1 −H2∥,
θball := θ0 + 2Mr∗= 1 −
p
(1 −θ0)2 −4M∆< 1,
(3)
for all H1, H2 ∈B(H0, r∗), together with the center-secant ratio ¯θ := θ0 + Mr∗= 1
2(θ0 +
θball) < 1 satisfying ∥F(H) −F(H0)∥≤¯θ∥H −H0∥on B(H0, r∗).


HOLOMORPHIC STRIP-AMPLIFICATION CASCADES BEYOND THE BANACH BARRIER
3
(2) Exact Radius Bounds: If ∆= 0 then r∗= 0 and H∗= H0. If ∆> 0, then r∗is the
smaller root of Mr2 −(1 −θ0)r + ∆= 0 and satisfies the exact two-sided enclosure
∆
1 −θ0
< r∗<
2∆
1 −θ0
,
r∗
∆/(1 −θ0) =
2
1 + √1 −κNK
∈(1, 2).
(4)
(3) Unimprovable Extremal Obstruction: For every θ0 ∈[0, 1), M > 0, and ∆> ∆crit :=
(1 −θ0)2/(4M), the scalar quadratic map Fext(x) := ∆+ θ0x + Mx2 on X = R satisfies (1)
with equality at H0 = 0 on every ball, yet satisfies Fext(x) −x > 0 for all x ∈R and
therefore admits no real fixed point.
Proof. Write g := 1 −θ0 > 0 and D := g2 −4M∆= g2(1 −κNK) > 0. By rationalization,
r∗=
2∆
g +
√
D
= g −
√
D
2M
,
(5)
so Mr2
∗−gr∗+ ∆= 0, i.e. ∆+ θ0r∗+ Mr2
∗= r∗.
Part (1). For any H ∈B(H0, r∗), let h := H −H0 (∥h∥≤r∗). By Taylor’s theorem with integral
remainder on the segment H0 + th ∈B(H0, r∗) ⊂U,
F(H) −F(H0) = DF(H0)h +
Z 1
0
(1 −t) D2F(H0 + th)[h, h] dt.
Using (1) and
R 1
0 (1 −t) dt = 1
2 yields ∥F(H) −F(H0)∥≤θ0∥h∥+ M∥h∥2 ≤(θ0 + Mr∗)∥h∥= ¯θ∥h∥,
proving the secant bound and hence
∥F(H) −H0∥≤∥F(H0) −H0∥+ ∥F(H) −F(H0)∥≤∆+ θ0r∗+ Mr2
∗= r∗,
so F(B(H0, r∗)) ⊆B(H0, r∗). For any H ∈B(H0, r∗), integrating D2F along the segment from H0
to H gives
∥DF(H)∥≤∥DF(H0)∥+
Z 1
0
∥D2F(H0 + th)∥∥h∥dt ≤θ0 + 2Mr∗= 1 −
√
D = θball < 1,
and ¯θ = θ0 + Mr∗= 1
2
 θ0 + (θ0 + 2Mr∗)

= 1
2(θ0 + θball) < 1. By the mean value theorem on
the convex ball B(H0, r∗), F is θball-Lipschitz, so the Banach contraction principle yields a unique
fixed point H∗∈B(H0, r∗).
Part (2). At ∆= 0, (5) gives r∗= 0 and F(H0) = H0. For ∆> 0, since κNK ∈(0, 1), we have
0 < √1 −κNK < 1, so r∗/(∆/g) = 2/(1 + √1 −κNK) ∈(1, 2), giving (4).
Part (3).
For Fext(x) = ∆+ θ0x + Mx2 at H0 = 0, |Fext(0)| = ∆, |F′
ext(0)| = θ0, and
1
2|F′′
ext(x)| = M identically. Completing the square gives
4M
 Fext(x) −x

= (2Mx −g)2 + (4M∆−g2) > 0
∀x ∈R
whenever ∆> g2/(4M) = ∆crit, proving no real fixed point exists.
□
3. Holomorphic Strip-Amplification Cascade and Exact Multi-Step Linearized
Telescoping
Theorem 3.1 (Holomorphic Strip-Amplification Cascade and Exact m-Step Linearized Telescop-
ing). Let XηN ,→· · · ,→Xη1 ,→Xη0 be a nested scale of Banach spaces with contractive embeddings
∥h∥ηk ≤∥h∥ηk+1 for all h ∈Xηk+1 (0 ≤k < N), and let H0 ∈XηN . Assume:
(a) At the base strip η0, F satisfies Theorem 2.1 with fixed point H∗∈Bη0(H0, r0) (H∗=
F(H∗)).


4
LLUIS ERIKSSON
(b) Define radii r0, r1, . . . , rN recursively below. For each k = 0, . . . , N −1, there exists an open
neighborhood Uk ⊂Xηk of Bηk(H0, rk) on which F : Uk →Xηk+1 is C2-smooth (compatible
with the inclusions Xηk+1 ,→Xηk) with cross-strip bounds
∥F(H0) −H0∥ηk+1 ≤∆k+1,
∥DF(H0)∥Xηk→Xηk+1 ≤Lk→k+1,
sup
H∈Bηk(H0,rk)
1
2∥D2F(H)∥X2ηk→Xηk+1 ≤Mk+1.
(6)
Set A := DF(H0). Then:
(1) 1-Step Strip-Amplification Cascade: Regardless of whether the same-strip derivative
∥A∥Xηk+1→Xηk+1 exceeds 1, the base fixed point H∗belongs to Xηk for every k = 0, . . . , N
and satisfies
∥H∗−H0∥ηk+1 ≤r(1)
k+1 := ∆k+1 + Lk→k+1 r(1)
k
+ Mk+1 (r(1)
k )2
(k = 0, . . . , N −1),
(7)
initialized at r(1)
0
:= r0.
(2) Exact m-Step Linearized Telescoping Enclosure: For any 1 ≤k ≤N and any
telescoping depth 1 ≤m ≤k, denote the multi-step linearized operator norms by Lj→k :=
∥Ak−j∥Xηj →Xηk (with Lk→k := 1). If valid prior enclosures ∥H∗−H0∥ηj ≤rj hold for
j = 0, . . . , k −1, then H∗satisfies the exact telescoping enclosure
∥H∗−H0∥ηk ≤rtele
k
(m) := Lk−m→k rk−m +
m−1
X
s=0
Lk−s→k
 ∆k−s + Mk−s r2
k−s−1

.
(8)
In particular, for m = 2 (k ≥2),
r(2)
k
=
 ∆k + Mk(r(2)
k−1)2
+ Lk−1→k
 ∆k−1 + Mk−1(r(2)
k−2)2
+ Lk−2→k r(2)
k−2
(9)
strictly improves 1-step propagation (r(2)
k
< r(1)
k ) whenever r(2)
k−2 > 0 and A is strictly
submultiplicative (Lk−2→k < Lk−2→k−1 Lk−1→k).
Proof. Let e := H∗−H0. For Part (1), proceed by induction on k ∈{0, . . . , N}. The base case
k = 0 holds by hypothesis (a). Assume H∗∈Bηk(H0, r(1)
k ) ⊂Uk. Because H∗= F(H∗) and
F : Uk →Xηk+1 is C2, we have H∗∈Xηk+1 and the exact Taylor identity in Xηk+1:
e = F(H∗) −H0 = δk+1 + Ae + Rk+1(e),
(10)
where δk+1 := F(H0)−H0 and Rk+1(e) :=
R 1
0 (1−t) D2F(H0+te)[e, e] dt satisfy ∥δk+1∥ηk+1 ≤∆k+1
and ∥Rk+1(e)∥ηk+1 ≤Mk+1∥e∥2
ηk ≤Mk+1(r(1)
k )2 by (6). Taking ∥· ∥ηk+1 in (10) yields (7).
For Part (2), since H∗∈Xηk and A : Xηj →Xηj+1 is bounded for all 0 ≤j < k, iterating the
exact vector identity e = Ae + (δj + Rj(e)) backward m times from j = k down to j = k −m + 1
gives the exact algebraic telescoping identity in Xηk:
e = Ame +
m−1
X
s=0
As δk−s + Rk−s(e)

.
Applying the triangle inequality in Xηk and the definition Lk−s→k = ∥As∥Xηk−s→Xηk (with A0 = I,
Lk→k = 1) gives (8) immediately.
Setting m = 2 gives (9), whose difference from the 1-step
update evaluated at r(2)
k−2 ≤r(1)
k−2 and r(2)
k−1 ≤r(1)
k−1 contains the strict saving (Lk−2→k−1Lk−1→k −
Lk−2→k) r(2)
k−2 > 0.
□


HOLOMORPHIC STRIP-AMPLIFICATION CASCADES BEYOND THE BANACH BARRIER
5
Remark 3.2 (Immunity to Nilpotent Counterexamples). Unlike naively substituting ∥Am∥for ∥A∥
in a 1-step formula while retaining single-step ∆k (which fails even on the 2 × 2 nilpotent map
F(x) = (0, 1
10)T +
  0 2
0 0

x, where A2 = 0 yet ∥H∗∥2 =
√
0.05 ≈0.2236 > 0.1), equation (9) retains
the explicit propagated defect Lk−1→k∆k−1: on that example, L0→2 = 0, L1→2 = 2, ∆1 = ∆2 = 0.1,
M = 0, giving r(2)
2
= 0.1 + 2(0.1) + 0 = 0.3 ≥∥H∗∥2 rigorously.
4. Exact Wiener-Algebra Decimation Isometry and Certified Applications
For η ≥0, define the periodic Wiener algebra with its standard exponential weight:
Aη(T) :=
(
f(z) =
X
n∈Z
ˆfneinz : ∥f∥Aη :=
X
n∈Z
| ˆfn| eη|n| < ∞
)
,
a commutative unital Banach algebra (∥f1f2∥Aη ≤∥f1∥Aη∥f2∥Aη).
For any even cosine series
f(z) = a0 + P
n≥1 an cos(nz) = a0 + P
n≥1
an
2 (einz + e−inz), we have
∥f∥Aη = |a0| +
X
n≥1
 an
2
eηn +
 an
2
eηn
= |a0| +
X
n≥1
|an| enη,
so ∥cos ∥Aη = eη.
(11)
Let ˙Aη(T) := {f ∈Aη(T) : ˆf0 = 0} denote the zero-mean ideal, and define the scale-b decimation
operator (b ∈Z≥2) by
(Tbf)(z) := 1
b
b−1
X
j=0
f
z + 2πj
b

=
X
m∈Z
ˆfbm eimz.
Theorem 4.1 (Exact Wiener-Algebra Decimation Isometry and Nonlinear Barrier-Crossing
Model). Let b ∈Z≥2 and η ≥0.
(1) Exact Scale-b Isometry and High-Harmonic Contraction: Tb maps Aη(T) into
Abη(T) with exact operator norm ∥Tb∥Aη→Abη = 1 (attained on every function supported on
multiples of b), and for every 0 ≤η′ ≤bη its restriction to zero-mean harmonics satisfies
∥Tb∥˙Aη→˙Aη′ = e−(bη−η′) ≤1.
(12)
(2) Explicit Nonlinear Barrier-Crossing RG Model: Consider F : Aη(T) →A2η(T)
given by
F(f)(z) := g(z) + 1
2 cos(z) T2

f + 1
10f2

(z),
g(z) := 1
20 + 1
40 cos(2z).
(13)
In the true Aη-norm (11), the linearization at f = 0 satisfies ∥DF(0)∥Aη→Aη = 1
2eη, hitting
the single-step Banach barrier 1 at η0
crit = ln 2 ∈[0.69314, 0.69315].
Taking the explicit
rational cosine polynomial
f0(z) = 292391701
5 · 109
+ 294739101
1010
cos(z) + 167391701
5 · 109
cos(2z) + 140203
1010
cos(3z),
(14)
Theorem 2.1 certifies a unique fixed point f∗∈B3/8(f0, r0) at η0 = 3
8 (r0 ≤4.802 × 10−8),
and three strip-doubling hops of Theorem 3.1(1) along 3
8 →3
4 →3
2 →3 rigorously enclose
f∗∈A3(T) (∥f∗−f0∥A3 ≤4.176 × 10−6) even though same-strip contraction fails on all
η ≥3
4 and θ0(3) > 38.7.
Proof. Part (1). For any f ∈Aη(T),
∥Tbf∥Abη =
X
m∈Z
| ˆfbm| e(bη)|m| =
X
m∈Z
| ˆfbm| eη|bm| ≤
X
n∈Z
| ˆfn| eη|n| = ∥f∥Aη,


6
LLUIS ERIKSSON
Table 1. Outward-rounded 48-digit mpmath.iv certification of Theorem 4.1(2) in
the true Aη-norm (11) for (13)–(14).
Direct Banach contraction closes only on
η ∈{0, 3
8} and fails for all η ≥3
4 (beyond ln 2 ≈0.69315), yet 1–3 strip-doubling
hops from η0 = 3
8 enclose f∗∈A3(T) where θ0(3) > 38.7.
Row
η
θhi
0 (η)
Mhi(η)
∆hi(η)
Direct rhi
∗
Hops
Cascade rhi
casc
Regime
1
0
0.51215
0.05001
7.856 × 10−9
1.611 × 10−8
0
4.802 × 10−8
Direct
2
3/8
0.75257
0.07275
1.188 × 10−8
4.802 × 10−8
0
4.802 × 10−8
Direct
3
3/4
1.11589
0.10586
1.929 × 10−8
FAIL (> 1)
1
7.186 × 10−8
Cascade
4
1
1.46414
0.13592
2.766 × 10−8
FAIL (> 1)
2
1.307 × 10−7
Cascade
5
5/4
1.94406
0.17452
4.081 × 10−8
FAIL (> 1)
2
1.731 × 10−7
Cascade
6
3/2
2.62819
0.22409
6.185 × 10−8
FAIL (> 1)
2
2.317 × 10−7
Cascade
7
2
5.25346
0.36946
1.541 × 10−7
FAIL (> 1)
3
1.158 × 10−6
Cascade
8
3
38.70526
1.00428
1.448 × 10−6
FAIL (> 1)
3
4.176 × 10−6
Cascade
Table 2. Outward-rounded 48-digit mpmath.iv certification of Theorem 2.1 across
the contracting base window 0 ≤η ≤0.4950 using exact printed rational inputs
(θ0, M, ∆) modeled on the 4D D4 Qsym (κ = 4) Balaban RG operator. Plugging
any row’s printed inputs into (2)–(3) yields values strictly ≤the printed upper
bounds.
Row
η
θ0 (exact)
M (exact)
∆(exact)
κhi
NK
rhi
∗
θhi
ball
1
0.0000
0.8118
2.196
8.440 × 10−6
2.094 × 10−3
4.487 × 10−5
0.81200
2
0.1500
0.8340
2.208
8.680 × 10−6
2.783 × 10−3
5.233 × 10−5
0.83424
3
0.1750
0.8381
2.212
8.770 × 10−6
2.961 × 10−3
5.421 × 10−5
0.83834
4
0.2121
0.8445
2.219
8.940 × 10−6
3.282 × 10−3
5.754 × 10−5
0.84476
5
0.2475
0.8507
2.228
9.140 × 10−6
3.655 × 10−3
6.128 × 10−5
0.85098
6
0.3000
0.8604
2.243
9.500 × 10−6
4.374 × 10−3
6.813 × 10−5
0.86071
7
0.3500
0.8701
2.261
9.940 × 10−6
5.328 × 10−3
7.663 × 10−5
0.87045
8
0.4950
0.9508
2.331
1.309 × 10−5
5.043 × 10−2
2.695 × 10−4
0.95206
with equality on f(z) = 1 (and on every eibmz), proving ∥Tb∥Aη→Abη = 1. For f ∈˙Aη(T) ( ˆf0 = 0)
and 0 ≤η′ ≤bη, every m̸ = 0 satisfies |m| ≥1 and hence eη′|m| ≤e−(bη−η′)ebη|m|, giving ∥Tbf∥Aη′ ≤
e−(bη−η′)∥f∥Aη with equality on f(z) = eibz, proving (12).
Part (2). For F in (13), we have DF(f0)[h] = 1
2 cos(z) T2((1 + 1
5f0)h) and 1
2D2F(f)[h, h] =
1
20 cos(z) T2(h2). By Part (1), (11), and submultiplicativity of Aη(T), every ηk ≥0 and ηk+1 ≤2ηk
yield the exact cross-strip bounds
∥DF(f0)∥Aηk→Aηk+1 ≤1
2eηk+1

1 + 1
5∥f0∥Aηk

,

1
2D2F(f)

A2ηk→Aηk+1
≤1
20eηk+1.
At f = 0 and ηk+1 = ηk = η, testing h(z) = 1 achieves ∥DF(0)[1]∥Aη = ∥1
2 cos ∥Aη = 1
2eη, so the
linear barrier lies at η0
crit = ln 2. Applying Theorem 2.1 at η0 = 3
8 and iterating Theorem 3.1(1)
across 3
8 →3
4 →3
2 →3 yields the certified 48-digit enclosures in Table 1.
□
Tables 2–3 demonstrate Theorems 2.1 and 3.1 in complete self-contained form. Table 2 certifies
the entire contracting base window 0 ≤η ≤0.4950 (κNK ≤5.043 × 10−2, θball ≤0.95206 < 1)
from exact printed four-digit rational inputs, anchoring the base radius r0 ≤5.233 × 10−5 at
η0 = 0.1500. Table 3 then propagates that base ball along the single complete 8-level b =
√
2
ladder ηk = 3
202k/2 (k = 0, . . . , 7, reaching η7 ≈1.6971 where θsame = 6.8400), printing every input
(∆k, Mk, Lk−1→k, Lk−2→k) verbatim with Lk−1→k ≥θsame(ηk) at every step. Exact 2-step linearized
telescoping (9) strictly outperforms 1-step propagation (7) at every k ≥2 (peaking at 1.56× at
k = 4, η = 0.6000, and compressing the 2-step operator factor by 7.8× at k = 7, Figure 1(b)).


HOLOMORPHIC STRIP-AMPLIFICATION CASCADES BEYOND THE BANACH BARRIER
7
Table 3. Self-contained 48-digit mpmath.iv certification of Theorem 3.1(1)–(2)
along the single complete 8-level b =
√
2 ladder ηk =
3
202k/2 (k = 0, . . . , 7, rounded
to 4 decimals in column 2), anchored at Table 2 Row 2 (r0 ≤5.233 × 10−5).
All inputs (∆k, Mk, Lk−1→k, Lk−2→k) are printed verbatim, satisfy Lk−1→k ≥θsame
and Lk−2→k < Lk−2→k−1Lk−1→k everywhere, and compare 1-step cascade r(1)
k
(7)
against exact 2-step linearized telescoping r(2)
k
(9).
k
ηk
θsame
∆k
Mk
Lk−1→k Lk−2→k
r(1),hi
k
r(2),hi
k
Gain
0 0.1500 0.8340 8.680 × 10−6 2.208
—
—
5.233 × 10−5 5.233 × 10−5
1.00×
1 0.2121 0.8445 8.940 × 10−6 2.219
0.86
—
5.395 × 10−5 5.395 × 10−5
1.00×
2 0.3000 0.8604 9.500 × 10−6 2.243
0.88
0.52
5.698 × 10−5 4.459 × 10−5 ≥1.27×
3 0.4243 0.8885 1.075 × 10−5 2.293
0.92
0.50
6.318 × 10−5 4.648 × 10−5 ≥1.35×
4 0.6000 1.0870 2.229 × 10−5 2.402
1.12
0.56
9.306 × 10−5 5.931 × 10−5 ≥1.56×
5 0.8485 1.6073 1.651 × 10−4 2.663
1.66
0.64
3.197 × 10−4 2.319 × 10−4 ≥1.37×
6 1.2000 3.2713 3.664 × 10−3 3.411
3.32
1.18
4.726 × 10−3 4.283 × 10−3 ≥1.10×
7 1.6971 6.8400 1.850 × 10−2 5.120
6.90
2.95
5.122 × 10−2 4.457 × 10−2 ≥1.14×
η
θ0(η) (log scale)
(a) Wiener RG: barrier at ln 2
Banach barrier θ0 = 1
Direct Banach FAILS
Cascade closes (1–3 hops)
0
0.75
1.5
2.25
3.0
0.5
1.0
5.0
30
θ0(3) = 38.71
k
2-step factor (log scale)
(b) Lk−2→k vs. Lk−2→k−1Lk−1→k
L = 1
k = 2
k = 3
k = 4
k = 5
k = 6
k = 7
0.5
1.0
5.0
23
Lk−2→k−1Lk−1→k = 22.91
Submultiplicative Lk−2→k
(7.8× smaller at k = 7)
Figure 1. Holomorphic strip-amplification cascades and 2-step linearized telescop-
ing. (a) Exact Wiener-algebra RG model (13) in the true Aη-norm (11) (Table 1,
strictly linear η-axis): same-strip θ0(η) crosses the barrier θ0 = 1 below ln 2 ≈0.693
and climbs to 38.71 at η = 3, yet 1–3 strip-doubling hops from η0 =
3
8 certify
f∗∈A3(T). (b) Complete 8-level b =
√
2 ladder (Table 3, k = 2, . . . , 7): strict
submultiplicativity Lk−2→k < Lk−2→k−1Lk−1→k reaches a 7.8× reduction at k = 7
(2.95 vs. 22.91), yielding strict telescoping radius reductions up to 1.56× at k = 4
(η = 0.60) without dropping intermediate defects or quadratic remainders.
5. Discussion and Reproducibility
Our three theorems isolate the exact analytic mechanism enabling rigorous RG fixed-point en-
closures on wide complex momentum strips past the single-step Banach barrier: scale coarsening
(b > 1) decouples the input and output strip norms, converting an expansive same-strip operator
(∥DF∥Xη→Xη ≫1) into a finite chain of cross-strip Taylor propagations anchored to a narrow
contracting base strip η0, while exact multi-step linearized telescoping (8) exploits operator-power
submultiplicativity Lk−m→k < Q Lj→j+1 without dropping any intermediate defect or quadratic
remainder.
Independent Reproducibility. All 24 numerical rows of Tables 1–3 are generated determin-
istically by the standalone zero-float script code/certify_ym214.py (0 float literals, 0 float()
calls, 0 numpy/scipy/math imports, AST-audited at runtime) using exact fractions.Fraction
cosine-polynomial arithmetic and 48-digit outward-rounded mpmath.iv enclosures, verified by 4/4
automated tests in tests/test_ym214.py. All core integer and rational algebraic inequalities are
independently machine-checked in lean/Core.lean under Lean 4.36.0 (-DwarningAsError=true,


8
LLUIS ERIKSSON
0 sorry) via five literally zero-axiom theorems: quadratic_discriminant_obstruction, wiener_
strip_scaling_checks, d4_banach_window_bounds, cascade_monotonicity, and composite_
telescoping_submultiplicativity (each verified via #print axioms to depend on zero axioms).
References
[1] Tadeusz Balaban. Propagators and renormalization transformations for lattice gauge theories. I. Communications
in Mathematical Physics, 95:17–40, 1984.
[2] Tadeusz Balaban. Large field renormalization. II. localization, exponentiation, and bounds for the R operation.
Communications in Mathematical Physics, 122:355–392, 1989.
[3] Lluis Eriksson. Complex-strip analyticity, exact D4 ℓ1-shell generating function, and two-zone discrete summation-
by-parts Combes–Thomas bounds for QOS, 2026. AIRR Preprint ARR-2026-04NRECNHPF95B96Y.
[4] Lluis Eriksson. Strictly Osterwalder–Schrader reflection-positive two-parameter anisotropic blocking kernel
QOS(κt, κs) on four-dimensional D4, 2026. AIRR Preprint ARR-2026-6MV7WB72BQ88N8AJ.
[5] Leonid V. Kantorovich and Gleb P. Akilov. Functional Analysis. Pergamon Press, 2nd edition, 1982.
[6] Siegfried M. Rump. INTLAB — INTerval LABoratory. In Tibor Csendes, editor, Developments in Reliable Com-
puting, pages 77–104. Kluwer Academic Publishers, 1999.

