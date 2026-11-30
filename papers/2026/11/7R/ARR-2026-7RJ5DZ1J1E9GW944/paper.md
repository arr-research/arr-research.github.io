# Exact Chebyshev Equioscillation, Riesz--Bernstein--Schur--Markov Derivative Extremals, Squared-Fejér Jackson Moduli, and Positive-Fourier Chebyshev Lebesgue Envelopes

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical Source of Truth:** `paper.pdf` (9 pages)

**Verification Repository:** https://github.com/lluiseriksson/constructive-approximation-extremals (`v1.0.1`)

---

Exact Chebyshev Equioscillation,
Riesz–Bernstein–Schur–Markov Derivative Extremals,
Squared-Fejér Jackson Moduli, and Positive-Fourier
Chebyshev Lebesgue Envelopes
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
November 29, 2026
Abstract
We present a unified, completely self-contained, non-asymptotic treatment of four cor-
nerstone extremal and stability theorems in constructive approximation theory on [−1, 1]
and the circle R/2πZ. First, via a multiplicity-credit root-counting argument on the n + 1
Chebyshev extrema ηk = cos(kπ/n), we prove Chebyshev’s sharp monic minimax theorem
∥p∥∞≥21−n (n ≥1) with unique attainment at eTn = 21−nTn, together with the de la
Vallée Poussin lower bound and exact monomial error En(xn+1) = 2−n for all n ≥0. Sec-
ond, from a six-line Fejér-kernel derivation of the 2n-node Riesz trigonometric derivative
interpolation identity, we establish Bernstein’s sharp trigonometric and interior algebraic
bounds, Schur’s boundary-collar comparison against nUn−1 = T ′
n, and the full global
Markov inequality ∥p′∥∞≤n2∥p∥∞for every p ∈Pn, with uniqueness p = ±∥p∥∞Tn
certified via exact alternating Chebyshev–Lobatto derivative weights ℓ′
0(1) = (2n2 + 1)/6
and ℓ′
k(1) = (−1)k2/(ck(1 −ηk)).
Third, by exact Parseval evaluation of the squared-
Fejér (Jackson) kernel Jm—obtaining normalization cm = m(2m2 + 1)/3 and exact second
trigonometric moment
3
2(2m2+1)—we prove explicit non-asymptotic trigonometric and al-
gebraic Jackson bounds En(f) ≤(1 + π
√
3) ω(f, 1/n) and En(f) ≤π
√
3
n+1L for L-Lipschitz
functions for every n ≥1 (strict whenever f is nonconstant, resp. L > 0). Fourth, via a
positive-coefficient cosine expansion of the alternating Chebyshev interpolant Fn(θ) and
a π
n-periodic cotangent majorant, we prove the exact Chebyshev-root Lebesgue constant
identity Λn(Zn) = λn(1) = 1
n
Pn
r=1 cot (2r−1)π
4n
=
1{n odd}
n
+ 2
n
P⌊n/2⌋−1
k=0
csc (2k+1)π
2n
together
with the universal logarithmic sandwich 2
π ln n + 2
π ln 4
π < Λn(Zn) ≤2
π ln n + 1 for all n ≥1.
All identities and envelopes are verified across 172 deterministic numerical checks.
1
Introduction and Relation to Prior Work
Constructive approximation theory rests on four tightly interlocking pillars linking minimax
optimality, inverse derivative inequalities, direct modulus-of-continuity convergence rates, and
polynomial interpolation stability: Chebyshev’s equioscillation and monic minimax theorem [3],
the Bernstein–Markov–Schur polynomial derivative inequalities [6, 1, 7, 8], Jackson’s direct
approximation theorems via positive trigonometric kernels [5], and the logarithmic Lebesgue
constant of Chebyshev-node Lagrange interpolation [4, 2, 9]. While standard monographs treat
these pillars through separate complex-analytic, functional-analytic, or asymptotic arguments,
every non-asymptotic sharp constant admits a short, elementary, fully self-contained algebraic-
trigonometric proof.
Throughout, let ∥f∥∞:= supx∈[−1,1] |f(x)| for f ∈C([−1, 1]), let Pn denote the real algebraic
polynomials of degree at most n, let En(f) := infq∈Pn ∥f −q∥∞, and let C2π denote continuous
1


2π-periodic real functions equipped with ∥g∥∞:= supθ∈R |g(θ)| and best degree-n trigonometric
approximation error Etrig
n
(g). Here we establish four self-contained theorems valid for every integer
n ≥1: (i) Chebyshev monic minimax optimality with an airtight multiplicity-credit uniqueness
proof and the de la Vallée Poussin lower bound (Theorem 2.1); (ii) the Fejér-kernel proof of Riesz’s
derivative identity, Bernstein’s interior inequality, Schur’s collar envelope, and Markov’s global n2
inequality with Chebyshev–Lobatto uniqueness (Theorem 3.1); (iii) exact Parseval normalization
and second trigonometric moment of the squared-Fejér kernel yielding explicit non-asymptotic
Jackson bounds (Theorem 4.1); and (iv) the positive-Fourier-coefficient proof of the exact
Chebyshev-root Lebesgue constant, its dual cotangent–cosecant identity, and an elementary
calculus proof of the universal logarithmic sandwich 2
π ln n + 2
π ln 4
π < Λn(Zn) ≤
2
π ln n + 1
(Theorem 5.1).
2
Chebyshev Equioscillation and Monic Minimax Optimality
For every integer n ≥0 and x ∈[−1, 1], define the Chebyshev polynomial of the first kind
Tn(x) := cos(n arccos x) and, for n ≥0, the second kind Un(cos θ) := sin((n+1)θ)
sin θ
(θ ∈(0, π),
extended continuously to ±1). For n ≥1, let ηk := cos(kπ/n) (k = 0, . . . , n) denote the n + 1
Chebyshev–Lobatto extrema and zj := cos (2j−1)π
2n
(j = 1, . . . , n) the n Chebyshev roots.
Theorem 2.1 (Chebyshev Minimax Monic Theorem and de la Vallée Poussin Lower Bound). (a)
(Exact Recurrence, Extrema, and Boundary Derivatives.) T0(x) = 1, T1(x) = x, and
Tn+1(x) = 2xTn(x) −Tn−1(x) for all n ≥1. For every n ≥1, Tn ∈Pn has leading
coefficient 2n−1, ∥Tn∥∞= 1, Tn(ηk) = (−1)k (0 ≤k ≤n), Tn(zj) = 0 (1 ≤j ≤n),
T ′
n(x) = nUn−1(x), and T ′
n(±1) = (±1)n−1n2.
(b) (Sharp Monic Minimax Theorem with Unique Attainment.) For every n ≥1 and every
monic polynomial p(x) = xn + Pn−1
j=0 cjxj,
∥p∥∞≥21−n,
(1)
with equality if and only if p = eTn := 21−nTn.
(c) (de la Vallée Poussin Lower Bound and Monomial Error.) Let f ∈C([−1, 1]), p ∈Pn
(n ≥0), and −1 ≤x0 < x1 < · · · < xn+1 ≤1 be points on which r := f −p strictly
alternates in sign (r(xk)r(xk+1) < 0 for 0 ≤k ≤n). Then
En(f) ≥
min
0≤k≤n+1 |f(xk) −p(xk)|.
(2)
In particular, for every n ≥0, En(xn+1) = 2−n, uniquely attained by p∗
n(x) = xn+1 −
2−nTn+1(x).
Proof. Part (a). Writing x = cos θ (θ ∈[0, π]), the sum-to-product identity cos((n + 1)θ) +
cos((n−1)θ) = 2 cos θ cos(nθ) yields the three-term recurrence, which by induction shows Tn ∈Pn
has leading coefficient 2n−1 for all n ≥1. Direct evaluation gives Tn(ηk) = cos(kπ) = (−1)k,
∥Tn∥∞= 1, and Tn(zj) = cos((j −1/2)π) = 0.
Differentiating Tn(cos θ) = cos(nθ) gives
−sin θ T ′
n(cos θ) = −n sin(nθ), i.e., T ′
n(x) = nUn−1(x); taking θ →0+ gives T ′
n(1) = n2, and
parity Tn(−x) = (−1)nTn(x) gives T ′
n(−1) = (−1)n−1n2.
Part (b). Suppose p is monic of degree n with ∥p∥∞≤21−n and p ̸= eTn, so q := eTn −p ∈
Pn−1 \ {0} obeys (−1)kq(ηk) = 21−n −(−1)kp(ηk) ≥0 for all k = 0, . . . , n. Let m(x) denote the
multiplicity of x ∈[−1, 1] as a root of q. At any interior extremum ηk (1 ≤k ≤n −1) where
q(ηk) = 0, we have (−1)kp(ηk) = 21−n = ∥p∥∞, so p attains an interior global extremum at ηk
and hence p′(ηk) = 0 = eT ′
n(ηk), forcing m(ηk) ≥2. Assign one unit of root-multiplicity credit to
each of the n closed subintervals Ij := [ηj, ηj−1] (j = 1, . . . , n) as follows: if neither endpoint
2


of Ij is a zero of q, then q(ηj) and q(ηj−1) have strictly opposite signs, so by the Intermediate
Value Theorem q has at least one root strictly inside (ηj, ηj−1), credited to Ij; if an interior
node ηk (1 ≤k ≤n −1) has q(ηk) = 0, its multiplicity m(ηk) ≥2 supplies one credit to Ik and
one credit to Ik+1; and if η0 = 1 (resp. ηn = −1) is a root, its multiplicity ≥1 supplies one
credit to I1 (resp. In). Every subinterval Ij receives at least 1 credit without over-allocating any
root’s multiplicity, so q has at least n roots in [−1, 1] counted with multiplicity—contradicting
0 ̸= q ∈Pn−1 [3].
Part (c). Let µ := min0≤k≤n+1 |r(xk)| > 0. If some q ∈Pn satisfied ∥f −q∥∞< µ, then
q−p = r−(f −q) would share the strict sign of r(xk) at all n+2 points x0 < · · · < xn+1, yielding
at least n+1 distinct zeros of q −p ∈Pn, whence q ≡p, contradicting ∥f −q∥∞< µ ≤∥f −p∥∞.
For f(x) = xn+1, every q ∈Pn makes xn+1 −q(x) a monic polynomial of degree n + 1, so (1)
yields En(xn+1) = 2−n with unique minimizer p∗
n = xn+1 −eTn+1.
3
Riesz–Bernstein–Schur–Markov Derivative Extremals
Theorem 3.1 (Riesz Interpolation, Bernstein Interior Bound, and Global Schur–Markov
Inequality). Let n ≥1 be an integer.
(a) (Exact Riesz–Fejér Derivative Identity and Sharp Bernstein Trigonometric Bound.) For
every degree-≤n real trigonometric polynomial S(θ) = a0 +Pn
m=1(am cos(mθ)+bm sin(mθ))
and every θ ∈R, with ϕk := (2k−1)π
2n
(k = 1, . . . , 2n),
S′(θ) = 1
4n
2n
X
k=1
(−1)k−1 S(θ + ϕk)
sin2(ϕk/2),
1
4n
2n
X
k=1
1
sin2(ϕk/2) = n.
(3)
Consequently, ∥S′∥∞≤n∥S∥∞, with equality for nonzero S if and only if S(θ) = A cos(nθ)+
B sin(nθ).
(b) (Bernstein Interior Bound, Schur Collar Envelope, and Global Markov Inequality.) For
every p ∈Pn,
|p′(x)| ≤





n
√
1 −x2 ∥p∥∞≤n2∥p∥∞,
|x| ≤cos π
2n,
|T ′
n(x)| ∥p∥∞≤n2∥p∥∞,
cos π
2n ≤|x| ≤1.
(4)
In particular, ∥p′∥∞≤n2∥p∥∞on [−1, 1]. Moreover, the Chebyshev–Lobatto Lagrange basis
{ℓk}n
k=0 at ηk = cos(kπ/n) obeys
ℓ′
0(1) = 2n2 + 1
6
> 0,
ℓ′
k(1) = (−1)k · 2
ck(1 −ηk)
(1 ≤k ≤n, cn = 2, ck = 1 for 1 ≤k ≤n−1),
(5)
so (−1)kℓ′
k(1) > 0 for all k = 0, . . . , n, and equality ∥p′∥∞= n2∥p∥∞holds if and only if
p = ±∥p∥∞Tn (for nonzero p, attained exclusively at x = ±1 when n ≥2, and everywhere
on [−1, 1] when n = 1).
Proof. Part (a). By translation invariance and linearity, it suffices to verify (3) at θ = 0 for
eimθ (−n ≤m ≤n). Recall the Fejér kernel identity Kn−1(ϕ) := Pn−1
j=−(n−1)(1 −|j|/n)eijϕ =
1
n
  sin(nϕ/2)
sin(ϕ/2)
2. Since nϕk/2 = (2k−1)π
4
, we have sin2(nϕk/2) = 1
2 and sin(nϕk) = (−1)k−1 for
every k = 1, . . . , 2n, whence
1
4n sin2(ϕk/2) = 1
2Kn−1(ϕk). Using (−1)k−1 = (einϕk −e−inϕk)/(2i),
1
4n
2n
X
k=1
(−1)k−1
eimϕk
sin2(ϕk/2) = 1
4i
n−1
X
j=−(n−1)

1 −|j|
n
 2n
X
k=1

ei(n+j+m)ϕk −ei(−n+j+m)ϕk

.
3


By geometric summation on ϕk = (2k−1)π
2n
, P2n
k=1 eirϕk = 2n(−1)q if r = 2nq (q ∈Z) and 0
otherwise. For m = 0, | ± n + j| ∈[1, 2n −1] is never a multiple of 2n, giving 0 = i · 0. For
1 ≤m ≤n, n + j + m ∈[2, 3n −1] hits 2n solely at j = n −m (contributing −2n), while
−n + j + m ∈[−2n + 2, n −1] hits 0 solely at j = n −m (contributing +2n), both with
Fejér weight 1 −n−m
n
= m
n ; subtracting gives 1
4i · m
n · (−4n) = im. Conjugation gives the case
−n ≤m ≤−1, proving the first identity in (3) [7]. Evaluating at S(θ) = sin(nθ) at θ = 0
gives the weight sum n, and the triangle inequality immediately gives ∥S′∥∞≤n∥S∥∞[1]. If
|S′(θ0)| = n∥S∥∞> 0, then every term (−1)k−1S(θ0 + ϕk) must equal σ∥S∥∞for a common
sign σ ∈{±1}; each θ0 + ϕk is therefore a global extremum of S, so S′(θ0 + ϕk) = 0 as well.
Hence R(θ) := S(θ) −σ∥S∥∞sin(n(θ −θ0)) has double zeros at all 2n distinct points θ0 + ϕk
(mod 2π), meaning the degree-≤2n algebraic polynomial znR(θ) (z = eiθ) has at least 4n roots
counted with multiplicity and must vanish identically.
Part (b). Setting S(θ) := p(cos θ) gives S′(θ) = −sin θ p′(cos θ), so Part (a) yields |p′(x)| ≤
n
√
1−x2 ∥p∥∞for all x ∈(−1, 1).
For |x| ≤z1 := cos π
2n, concavity of sin on [0, π/2] gives
√
1 −x2 ≥sin π
2n ≥2
π · π
2n = 1
n (strictly > 1
n for n ≥2), establishing the first line of (4).
For the boundary collar x ∈[z1, 1], assume without loss of generality ∥p∥∞≤1 and set
q(x) := p′(x)/n ∈Pn−1, so |q(zk)| ≤1/ sin θk = |Un−1(zk)| at all n Chebyshev roots zk = cos θk
(θk = (2k−1)π
2n
). Because the n −1 roots of Un−1 are cos(kπ/n) < z1 (for n ≥2, and U0 ≡1
for n = 1), Un−1 is strictly positive and nondecreasing on [z1, 1] (strictly increasing on [z1, 1]
for n ≥2 by Rolle’s theorem, as all n −2 roots of U′
n−1 lie below cos(π/n) < z1), with
Un−1(1) = n. Suppose for contradiction that |q(x0)| > Un−1(x0) at some x0 ∈(z1, 1]; replacing
q by ±q so q(x0) > Un−1(x0) > 0 and setting λ := Un−1(x0)/q(x0) ∈(0, 1), the polynomial
h := Un−1 −λq ∈Pn−1 satisfies (−1)k−1h(zk) ≥(1 −λ)/ sin θk > 0 for all k = 1, . . . , n. Thus h
has at least n −1 distinct roots in (zn, z1) plus an n-th distinct root at x0 > z1, forcing h ≡0,
contradicting h(z1) > 0 [8]. Hence |p′(x)| ≤nUn−1(x) = T ′
n(x) ≤n2 on [z1, 1]; replacing x by
−x covers [−1, −z1], proving (4) and Markov’s bound ∥p′∥∞≤n2∥p∥∞[6].
Finally, the Lagrange polynomials for {ηk}n
k=0 are ℓk(x) = (−1)k+1(1−x2)T ′
n(x)
ckn2(x−ηk)
(1 ≤k ≤n)
and ℓ0(x) =
(1+x)T ′
n(x)
2n2
.
Differentiating at x = 1 immediately yields ℓ′
k(1) =
(−1)k2
ck(1−ηk) for
k ≥1. Differentiating the Chebyshev differential equation (1−x2)T ′′
n −xT ′
n + n2Tn = 0 once and
evaluating at x = 1 gives T ′′
n(1) = n2(n2−1)
3
, whence ℓ′
0(1) = T ′
n(1)+2T ′′
n (1)
2n2
= 2n2+1
6
> 0, proving (5).
For the equality characterization, p ≡0 trivially satisfies p = ±∥p∥∞Tn; assume therefore that
p ̸≡0 (∥p∥∞> 0). For n ≥2, both interior inequalities in (4) are strict on (−1, 1) (since sin π
2n >
1
n and T ′
n(x) < n2 on [z1, 1)), so ∥p′∥∞= n2∥p∥∞forces max(|p′(1)|, |p′(−1)|) = n2∥p∥∞, i.e.,
|p′(1)| = n2∥p∥∞or |p′(−1)| = n2∥p∥∞. By (5), Pn
k=0 |ℓ′
k(1)| = Pn
k=0(−1)kℓ′
k(1) = T ′
n(1) = n2,
so |p′(1)| = | Pn
k=0 p(ηk)ℓ′
k(1)| = n2∥p∥∞holds iff p(ηk) = σ(−1)k∥p∥∞for a common sign
σ ∈{±1} and all k = 0, . . . , n, uniquely identifying p = σ∥p∥∞Tn (and symmetrically if
|p′(−1)| = n2∥p∥∞, replacing p(x) by p(−x) gives the same unique family p = ±∥p∥∞Tn,
which then attains |p′(±1)| = n2∥p∥∞at both endpoints). For n = 1, p(x) = ax + b satisfies
∥p∥∞= |a| + |b|, so |p′(x)| = |a| = ∥p∥∞iff b = 0, again giving p = ±∥p∥∞T1 (attained
everywhere on [−1, 1]).
4
Squared-Fejér Kernel Moments and Non-Asymptotic Jackson
Bounds
For g ∈C2π (or f ∈C([−1, 1])) and δ > 0, define the modulus of continuity ω(g, δ) :=
sup|t−s|≤δ |g(t) −g(s)|. Note that for every u ≥0 and δ > 0, setting k := ⌊u/δ⌋and subdividing
an interval of length u into k + 1 subintervals of length ≤δ gives ω(g, u) ≤(k + 1) ω(g, δ) ≤
(1 + u/δ) ω(g, δ).
4


Theorem 4.1 (Exact Squared-Fejér Moments and Explicit Non-Asymptotic Jackson Bounds). (a)
(Exact Normalization and Second Trigonometric Moment.) For every integer m ≥1, the
nonnegative even degree-(2m −2) trigonometric polynomial kernel
Jm(t) := 1
cm
sin(mt/2)
sin(t/2)
4
,
cm := m(2m2 + 1)
3
,
(6)
satisfies exact unit mass, exact second trigonometric moment, and explicit first moment:
1
2π
Z π
−π
Jm(t) dt = 1,
1
2π
Z π
−π
sin2
 t
2

Jm(t) dt =
3
2(2m2 + 1),
1
2π
Z π
−π
|t| Jm(t) dt < π
√
3
2m .
(7)
(b) (Explicit Non-Asymptotic Trigonometric and Algebraic Jackson Bounds.) For every integer
n ≥1, every g ∈C2π, and every f ∈C([−1, 1]),
Etrig
n
(g) ≤(1 + π
√
3) ω

g, 1
n

,
En(f) ≤(1 + π
√
3) ω

f, 1
n

,
(8)
with strict inequality whenever g (resp. f) is nonconstant. Moreover, if g ∈C2π (resp.
f ∈C([−1, 1])) is L-Lipschitz (ω(·, u) ≤Lu, L ≥0), then
Etrig
n
(g) ≤π
√
3
n + 1 L,
En(f) ≤π
√
3
n + 1 L,
(9)
with strict inequality whenever L > 0.
Proof. Part (a). Since
  sin(mt/2)
sin(t/2)
2 = Pm−1
j=−(m−1)(m −|j|)eijt, Parseval’s identity gives
1
2π
Z π
−π
sin(mt/2)
sin(t/2)
4
dt =
m−1
X
j=−(m−1)
(m −|j|)2 = m2 + 2
m−1
X
r=1
r2 = m(2m2 + 1)
3
= cm,
confirming unit mass.
For the second trigonometric moment, factor sin(t/2)
  sin(mt/2)
sin(t/2)
2 =
sin(mt/2)sin(mt/2)
sin(t/2) and use sin(mt/2)
sin(t/2) = Pm−1
r=0 ei(r−(m−1)/2)t together with 2i sin(mt/2) = eimt/2 −
e−imt/2:
2i sin
mt
2
 sin(mt/2)
sin(t/2)
=
m−1
X
r=0
ei(r+1/2)t −
−1
X
s=−m
ei(s+1/2)t.
Because the 2m half-integer frequencies r + 1/2 (r = −m, . . . , m −1) are mutually orthogonal
on [−π, π] (their pairwise differences are nonzero integers) and each has modulus 1, Parseval’s
identity yields
1
2π
Z π
−π
4 sin2
 t
2
 sin(mt/2)
sin(t/2)
4
dt = 2m =⇒
1
2π
Z π
−π
sin2
 t
2

Jm(t) dt = m/2
cm
=
3
2(2m2 + 1).
Since |t| ≤π| sin(t/2)| on [−π, π] (by concavity of sin on [0, π/2]), Cauchy–Schwarz and 2(2m2 +
1) > 4m2 yield
1
2π
Z π
−π
|t| Jm(t) dt ≤π
 1
2π
Z π
−π
sin2
 t
2

Jm(t) dt
1/2
= π
s
3
2(2m2 + 1) < π
√
3
2m .
Part (b). Fix n ≥1 and set m := ⌊n/2⌋+ 1, so 2m −2 ≤n and 2m ≥n + 1 > n. The
convolution (Jm ∗g)(θ) :=
1
2π
R π
−π g(θ −t) Jm(t) dt is a trigonometric polynomial of degree
≤2m −2 ≤n [5]. By unit mass, nonnegativity of Jm, and (7),
|g(θ) −(Jm ∗g)(θ)| ≤1
2π
Z π
−π
|g(θ) −g(θ −t)| Jm(t) dt ≤1
2π
Z π
−π
ω(g, |t|) Jm(t) dt.
5


If g is L-Lipschitz (L ≥0), ω(g, |t|) ≤L|t|, giving Etrig
n
(g) ≤π
√
3
2m L ≤π
√
3
n+1L (strict whenever
L > 0 by (7)). For general g ∈C2π, applying ω(g, |t|) ≤(1 + n|t|) ω(g, 1/n) yields Etrig
n
(g) ≤(1 +
π
√
3 n
2m ) ω(g, 1/n) ≤(1 + π
√
3) ω(g, 1/n) (with 1 + π
√
3 ≈6.4414, strict whenever g is nonconstant
so ω(g, 1/n) > 0). For f ∈C([−1, 1]), define the even function g(θ) := f(cos θ) ∈C2π. Since
| cos θ1 −cos θ2| ≤|θ1 −θ2|, we have ω(g, u) ≤ω(f, u). Because Jm and g are even, Jm ∗g is an
even trigonometric polynomial of degree ≤n, hence (Jm ∗g)(θ) = p(cos θ) for a unique p ∈Pn
with ∥f −p∥∞= ∥g −Jm ∗g∥∞, yielding the algebraic bounds in (8)–(9).
5
Exact Chebyshev Lebesgue Constant and Logarithmic Enve-
lope
For n ≥1 and any n distinct nodes X = {x1, . . . , xn} ⊂[−1, 1], let (IXf)(x) := Pn
j=1 f(xj) ℓj(x) ∈
Pn−1 be the Lagrange interpolation operator, λX(x) := Pn
j=1 |ℓj(x)| its Lebesgue function, and
Λn(X) := ∥IX∥C→C = maxx∈[−1,1] λX(x) its Lebesgue constant.
Theorem 5.1 (Positive-Fourier Chebyshev Lebesgue Constant and Universal Logarithmic
Sandwich). Let Zn = {zj = cos θj}n
j=1 with θj = (2j−1)π
2n
(n ≥1).
(a) (Lebesgue Stability Inequality.)
For every f ∈C([−1, 1]) and every n-point node set
X ⊂[−1, 1],
∥f −IXf∥∞≤
 1 + Λn(X)
 En−1(f).
(10)
(b) (Exact Positive-Fourier Identity and Global Maximum at x = ±1.)
The alternating
Chebyshev-root interpolant Fn(θ) := Pn
r=1(−1)r−1ℓr(cos θ) has strictly positive cosine coeffi-
cients:
Fn(θ) = 1{n odd}
n
+ 2
n
X
1≤j≤n−1
n−j odd
cos(jθ)
sin
 (n−j)π
2n
.
(11)
Consequently, Λn(Zn) is attained at x = ±1 and satisfies the exact dual identity
Λn(Zn) = λZn(±1) = 1
n
n
X
r=1
cot
(2r −1)π
4n

= 1{n odd}
n
+ 2
n
⌊n/2⌋−1
X
k=0
1
sin
 (2k+1)π
2n
.
(12)
(c) (Universal Non-Asymptotic Logarithmic Sandwich.) For every integer n ≥1,
2
π ln n + 2
π ln
 4
π

< Λn(Zn) ≤2
π ln n + 1,
(13)
with equality on the right if and only if n = 1. Hence ∥f −IZnf∥∞≤
 2 + 2
π ln n
En−1(f).
Proof. Part (a). For any q ∈Pn−1, IXq = q, so ∥f −IXf∥∞≤∥f −q∥∞+ ∥IX(f −q)∥∞≤
(1 + Λn(X))∥f −q∥∞; taking the infimum over q ∈Pn−1 gives (10).
Part (b).
By discrete orthogonality of {Tj}n−1
j=0 on the Chebyshev roots Zn (namely
Pn
s=1 cos(jθs) cos(mθs) = n
2 δj,m for 1 ≤j, m ≤n −1, n for j = m = 0, and 0 for j ̸= m), each
Lagrange basis function expands as ℓr(cos θ) = 1
n + 2
n
Pn−1
j=1 cos(jθr) cos(jθ). Multiplying by
(−1)r−1 = sin(nθr) and summing over r = 1, . . . , n, note that for any integer m with 2n ∤m,
multiplying Pn
r=1 sin(mθr) by 2 sin mπ
2n telescopes to 1 −cos(mπ) = 1 −(−1)m, giving 0 if m is
even and 1/ sin mπ
2n if m is odd. Applying sin(nθr) cos(jθr) = 1
2(sin((n + j)θr) + sin((n −j)θr))
for 1 ≤j ≤n −1, both n + j and n −j share parity, and when n −j is odd we have
sin (n+j)π
2n
= sin (n−j)π
2n
> 0, yielding Pn
r=1(−1)r−1 cos(jθr) = 1/ sin (n−j)π
2n
. Combined with
1
n
Pn
r=1(−1)r−1 = 1{n odd}/n, this proves (11). Since every cosine coefficient in (11) is positive,
Fn(θ) ≤Fn(0) for all θ ∈R.
6


On the other hand, from T ′
n(zr) = n(−1)r−1/ sin θr we have ℓr(cos θ) = (−1)r−1
n
cos(nθ) sin θr
cos θ−cos θr .
Using the trigonometric identity
2 sin θr
cos θ−cos θr = cot θr−θ
2
+ cot θr+θ
2
= cot θr−θ
2
−cot (2π−θr)−θ
2
and
setting ϕs := (2s−1)π
2n
(s = 1, . . . , 2n, so ϕ2n+1−r = 2π −θr), the triangle inequality yields, for
every θ ∈[0, π] \ {θr},
λZn(cos θ) = | cos(nθ)|
2n
n
X
r=1
cot θr −θ
2
−cot ϕ2n+1−r −θ
2
 ≤| cos(nθ)|
2n
2n
X
s=1
cot ϕs −θ
2
 =: Φn(θ).
The majorant Φn is even and π
n-periodic (shifting θ 7→θ + π
n cyclically permutes {ϕs} modulo
2π while preserving | cos(nθ)| and | cot(·/2)|), so every θ ∈R reduces to some ˜θ ∈[0, π
2n]. On
[0, π
2n), we have cos(n˜θ) > 0, cot ϕr−˜θ
2
> 0, and | cot ϕ2n+1−r−˜θ
2
| = cot ϕr+˜θ
2
> 0 for r = 1, . . . , n,
so Φn(˜θ) = Fn(˜θ) ≤Fn(0) (and at ˜θ =
π
2n, limθ→ϕ1 Φn(θ) = 1 = Fn(ϕ1) ≤Fn(0)). At θ = 0,
λZn(1) = 1
n
Pn
r=1
sin θr
1−cos θr = 1
n
Pn
r=1 cot(θr/2) = Fn(0) (and by symmetry λZn(−1) = λZn(1)),
proving (12) [4, 2].
Part (c). Because u 7→cot u is strictly decreasing on (0, π/2), comparing Riemann rectangles
on [ (2r−1)π
4n
, (2r+1)π
4n
] (r = 1, . . . , n −1) and [ (2n−1)π
4n
, π
2 ] (using
π
2n cot u > π
4n cot u >
R on the last
half-step) gives
π
2 Λn(Zn) = π
2n
n
X
r=1
cot
(2r −1)π
4n

>
Z π/2
π/(4n)
cot u du = ln

1
sin(π/(4n))

> ln
4n
π

,
since sin u < u for u > 0, establishing the strict lower bound in (13).
For the upper bound, n = 1 gives Λ1(Z1) = cot(π/4) = 1 =
2
π ln 1 + 1.
For n ≥2,
cot′′(u) = 2 cot u csc2 u > 0 makes cot u strictly convex on (0, π/2), so the midpoint inequality
on [ (r−1)π
2n
, rπ
2n] for r = 2, . . . , n yields
π
2n
n
X
r=2
cot
(2r −1)π
4n

<
Z π/2
π/(2n)
cot u du = ln

1
sin(π/(2n))

.
Setting u := π
2n ∈(0, π
4 ] for n ≥2 and multiplying by 2
π gives
Λn(Zn) < 1
n cot
u
2

+ 2
π ln

1
sin u

= 2
π ln n+ 2
π

f(u) + ln 2
π

,
f(u) := u cot
u
2

−ln
sin u
u

.
Using cot(u/2) −cot u = 1/ sin u and putting v := u/2 ∈(0, π/4], direct differentiation yields
f′(u) = 1
u +
1
sin u −
u
2 sin2(u/2) = sin2 v + v tan v −2v2
u sin2 v
.
On (0, π/4], sin v ≥v −v3/6 (so sin2 v ≥v2 −v4/3+v6/36) and tan v ≥v +v3/3 (as (tan v −v −
v3/3)′ = tan2 v −v2 > 0), whence sin2 v +v tan v −2v2 ≥v6/36 > 0. Thus f is strictly increasing
on (0, π/2], so for every n ≥2, f( π
2n) < f(π
2 ) = π
2 −ln 2
π, giving Λn(Zn) < 2
π ln n + 1.
6
Computational Verification and Numerical Illustrations
All four theorems were verified deterministically in IEEE-754 float64 arithmetic via the MIT-
licensed companion repository lluiseriksson/constructive-approximation-extremals. Across
172 structured checks—covering Chebyshev extrema and perturbed monic polynomials (n ≤
20, seed 20261129), Riesz derivative interpolation, Chebyshev–Lobatto weights, and random
polynomials against the Schur–Markov envelope (n ≤20, seed 20261130), exact squared-Fejér
moments (m ≤30) and Jackson convergence on |x| (n ≤64), and the dual cotangent–cosecant
Lebesgue identity and logarithmic sandwich (1 ≤n ≤128)—Table 1 and Figures 1–2 confirm
zero violations.
7


Table 1: Deterministic verification across 172 checks (pytest -q: 4/4 passed in 5.41 s). All
identities hold to machine precision (10−17–10−12) and all inequalities hold with zero violations.
Theorem
Checks
Max Identity Error
Tightest Observed Ratio / Value
Thm. 2.1 (Chebyshev Minimax)
60
9.99×10−16 (Tn(ηk) = (−1)k)
min(∥pmonic∥∞/21−n) = 1.0227 > 1
Thm. 3.1 (Riesz–Schur–Markov)
55
1.88×10−12 (Riesz), 5.68×10−13
(Lobatto)
max(|p′|/(env∥p∥∞)) = 0.9174 ≤1
Thm. 4.1 (Squared-Fejér Jackson)
40
2.78×10−17 (exact sin2(t/2)
moment)
max(∥|x| −Jm ∗g∥∞/ π
√
3
n+1 ) = 0.4789 < 1
Thm. 5.1 (Chebyshev Lebesgue)
17
4.44×10−16 (cot–csc),
2.44×10−13 (max λn)
Λ128(Z128) = 4.0514 < 4.0889 =
2
π ln 128 + 1
−1.00
−0.75
−0.50
−0.25
0.00
0.25
0.50
0.75
1.00
Point x ∈[−1, 1]
0
10
20
30
40
50
60
70
Normalized derivative |p0(x)|/‖p‖∞
(a) Sharp Bernstein–Schur–Markov envelope (n = 8)
Thm. 3.1 Schur–Markov envelope ( ≤n2)
Extremal |T0
8(x)| (attains n2 = 64 at ±1)
Interior Bernstein n/√1 −x2
Global Markov ceiling n2 = 64
2
4
8
16
32
64
Polynomial degree n (log scale)
10−2
10−1
100
Uniform error on [−1, 1]
(b) Non-asymptotic Jackson & Chebyshev convergence (|x|)
Thm. 4.1 Lipschitz ceiling π√3
n + 1
Squared-Fejér error ‖|x| −Jm * g‖∞
Chebyshev interp. error ‖|x| −Zn + 1|x|‖∞
Bernstein asymptotic 0.28017/n
Figure 1: (a) Piecewise sharp Bernstein–Schur–Markov derivative envelope (4) for n = 8,
matching |T ′
8(x)| in the boundary collars |x| ≥cos(π/16) and attaining n2 = 64 uniquely at
x = ±1. (b) Non-asymptotic squared-Fejér Jackson convergence (9) and Chebyshev-node
interpolation error on f(x) = |x| (2 ≤n ≤64).
−1.00
−0.75
−0.50
−0.25
0.00
0.25
0.50
0.75
1.00
Point x ∈[−1, 1]
1.0
1.5
2.0
2.5
3.0
Lebesgue function λn(x)
(a) Chebyshev Lebesgue functions (maxima attained at x = ±1)
λ4(x) (Λ4 = 1.848)
λ8(x) (Λ8 = 2.287)
λ16(x) (Λ16 = 2.728)
100
101
102
Node count n (log scale)
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
4.0
Lebesgue constant Λn(Zn)
(b) Exact non-asymptotic logarithmic sandwich (1 ≤n ≤128)
Thm. 5.1 ceiling 2
πln n + 1
Exact Λn(Zn) = 1
n∑cot (2r −1)π
4n
Thm. 5.1 floor 2
πln n + 2
πln 4
π
Figure 2: (a) Chebyshev-root Lebesgue functions λn(x) for n ∈{4, 8, 16}, attaining their global
maxima Λn(Zn) at x = ±1 (12). (b) Exact Λn(Zn) across 1 ≤n ≤128 tightly enclosed by the
non-asymptotic logarithmic sandwich 2
π ln n + 2
π ln 4
π < Λn(Zn) ≤2
π ln n + 1 (13).
8


7
Scope and Limitations
Three structural boundaries merit explicit note:
1. Sharp Jackson–Favard constants and higher smoothness. Theorem 4.1 uses the elementary
squared-Fejér kernel Jm to obtain explicit non-asymptotic constants (1 + π
√
3 and π
√
3);
achieving the exact sharp Favard–Akhiezer–Krein constant π
2 for 1-Lipschitz functions or
O(n−rω(f(r), 1/n)) rates for Cr functions requires Favard’s optimal spline/trigonometric
multipliers or iterated Jackson convolutions [9].
2. Higher-order derivatives (V. A. Markov) and Lp norms. Theorem 3.1 treats first-order
uniform (L∞) derivatives; sharp bounds for k-th derivatives ∥p(k)∥∞≤T (k)
n (1)∥p∥∞
(V. A. Markov) and Lp analogues require further extremal comparison arguments.
3. Asymptotic Lebesgue constant precision. Theorem 5.1 proves the clean non-asymptotic ceiling
2
π ln n + 1 valid for all n ≥1; the exact asymptotic constant is 2
π(γ + ln 8
π) ≈0.962523 [2],
which sits only 0.0375 below the universal ceiling 1.
References
[1] S. N. Bernstein, Sur l’ordre de la meilleure approximation des fonctions continues par des polynômes
de degré donné, Mém. Acad. Roy. Belg. 4 (1912), 1–103.
[2] L. Brutman, On the Lebesgue function for polynomial interpolation, SIAM J. Numer. Anal. 15 (1978),
694–704.
[3] P. L. Chebyshev, Théorie des mécanismes connus sous le nom de parallélogrammes, Mém. Acad. Imp.
Sci. St.-Pétersbourg 7 (1854), 539–568.
[4] H. Ehlich and K. Zeller, Auswertung der Normen von Interpolationsoperatoren, Math. Ann. 164
(1966), 105–112.
[5] D. Jackson, Über die Genauigkeit der Annäherung stetiger Funktionen durch ganze rationale Funktionen
gegebenen Grades und trigonometrische Summen gegebener Ordnung, Dissertation, Göttingen, 1911.
[6] A. A. Markov, On a question of D. I. Mendeleev, Zap. Imp. Akad. Nauk St.-Pétersbourg 62 (1889),
1–24.
[7] M. Riesz, Eine trigonometrische Interpolationsformel und einige Ungleichungen für Polynome, Jahres-
ber. Deutsch. Math.-Verein. 23 (1914), 354–368.
[8] I. Schur, Über das Maximum des absoluten Betrages eines Polynoms in einem gegebenen Intervall,
Math. Z. 4 (1919), 271–287.
[9] L. N. Trefethen, Approximation Theory and Approximation Practice, SIAM, Philadelphia, 2013.
9
