# Exact Hypercube Spectral-Influence Towers, Four-Level Noise-Sensitivity Sandwiches, Bonami--Schwartz--Zippel Anticoncentration, and Self-Contained Quantitative Arrow--FKN Stability

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical Source of Truth:** `paper.pdf` (8 pages)

**Verification Repository:** https://github.com/lluiseriksson/boolean-fourier-arrow-geometry (`v1.0.1`)

---

Exact Hypercube Spectral-Influence Towers,
Four-Level Noise-Sensitivity Sandwiches,
Bonami–Schwartz–Zippel Anticoncentration, and
Self-Contained Quantitative Arrow–FKN Stability
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
November 29, 2026
Abstract
We establish four self-contained, non-asymptotic harmonic-analytic, hypercontractive,
and social-choice theorems for functions f : {−1, +1}n →R (n ≥1) on the uniform
discrete hypercube. First, from the Walsh–Fourier degree spectrum Wk(f) := P
|S|=k ˆf(S)2,
we derive the bilaplacian Cauchy–Schwarz floor E[(Lf)2] Var(f) ≥I[f]2, Bhatia–Davis
variance-sharpened degree-spread sandwiches for non-homogeneous functions, and the strict
monotone Boolean total-influence ceiling I[f] ≤
p
n W1(f) < √n for every n ≥2 (attaining
√n only for n = 1, f(x) = x1). Second, proving semigroup-time log-convexity of t 7→
Stabe−t[f] and applying spectral Jensen convexity, we establish an exact two-sided noise-
stability sandwich and a strictly tightened four-level noise-sensitivity chain δ Var(f) ≤
δW1(f) + 2δ(1 −δ)(Var(f) −W1(f)) ≤NSδ[f] ≤Var(f)
2
(1 −(1 −2δ)I[f]/ Var(f)) ≤δI[f]
for all nonconstant Boolean f and δ ∈[0, 1/2]. Third, we give a six-line inductive proof
of Bonami’s (2, 4) hypercontractivity ∥Tρf∥4 ≤∥f∥2 (|ρ| ≤1/
√
3), paired with the sharp
hypercube Schwartz–Zippel support floor P(f ̸= 0) ≥2−d (attained by d-conjunctions) and
Paley–Zygmund–Bonami tail anticoncentration P(|f| > t∥f∥2) ≥(1 −t2)29−d. Fourth, for
3-candidate impartial-culture voting rules f : {−1, +1}n →{−1, +1}, we prove the sharp
two-sided Arrow–Kalai cycle sandwich 2
9(1−W1(f))+ 7
9E[f]2 ≤P(Cycle(f)) ≤1
3(1−W1(f))+
2
3E[f]2 (exact on Maj3 and XOR2) and combine our (2, 4) theorem with the exact degree-1
fourth-moment identity to yield unconditional explicit-constant Friedgut–Kalai–Naor and
quantitative Arrow stability: εdict(f) ≤min( 1
2, 325
2 (1 −W1(f))) ≤min( 1
2, 2925
4
P(Cycle(f))).
All four theorems are verified across 200 deterministic test cases (including exact 6n impartial-
culture enumeration) to 10−14 precision.
1
Introduction and Notation
Equip the discrete hypercube {−1, +1}n (n ≥1) with the uniform probability measure. Every
function f : {−1, +1}n →R admits a unique Walsh–Fourier expansion [5]
f(x) =
X
S⊆[n]
ˆf(S) χS(x),
χS(x) :=
Y
i∈S
xi,
ˆf(S) := E
f(x)χS(x)
,
(1)
with level-k spectral weight Wk(f) := P
|S|=k ˆf(S)2 (0 ≤k ≤n), Parseval identity E[f2] =
Pn
k=0 Wk(f), mean E[f] = ˆf(∅), variance Var(f) = Pn
k=1 Wk(f), and Fourier degree deg(f) :=
max{|S| : ˆf(S) ̸= 0} for f ̸≡0 (with the convention deg(0) := 0). Let x⊕i denote x with its i-th
bit negated. The i-th coordinate influence, total influence, and hypercube Laplacian are defined
1


by
Ii[f] := E


 
f(x) −f(x⊕i)
2
!2
,
I[f] :=
n
X
i=1
Ii[f],
Lf :=
X
S⊆[n]
|S| ˆf(S)χS.
(2)
For Boolean f : {−1, +1}n →{−1, +1}, Ii[f] = P(f(x) ̸= f(x⊕i)) and E[f2] = 1.
Relation to prior work.
Discrete Fourier analysis of Boolean functions [5], Bonami’s (2, 4)
hypercontractivity [2], Kalai’s Fourier proof of Arrow’s theorem [4], and the Friedgut–Kalai–
Naor (FKN) degree-1 structure theorem [3] are pillars of theoretical computer science and
discrete harmonic analysis. Here we provide a completely self-contained, elementary unification
establishing four sharp non-asymptotic quantitative refinements: (i) Bhatia–Davis degree-spread
influence bounds and strict I[f] < √n (n ≥2) for monotone Boolean functions (Theorem 2.1);
(ii) a strictly sharpened four-level noise-sensitivity chain bracketed between degree-2 and spectral-
Jensen envelopes (Theorem 3.1); (iii) self-contained Bonami (2, 4) hypercontractivity paired
with the exact 2−d hypercube Schwartz–Zippel floor and Paley–Zygmund anticoncentration
(Theorem 4.1); and (iv) a sharp [2/9, 1/3] Arrow–Kalai cycle sandwich together with an explicit-
constant, self-contained FKN and quantitative Arrow stability theorem proved directly from our
(2, 4) theorem (Theorem 5.1).
2
Spectral-Influence Towers and Monotone Boolean Ceilings
Theorem 2.1 (Spectral-Influence Tower, Bhatia–Davis Spread, and Strict √n Ceiling). Let
f : {−1, +1}n →R (n ≥1).
(a) (Exact Spectral Identity, Discrete Poincaré, and Bilaplacian Floor.)
I[f] =
n
X
k=1
k Wk(f) ≥Var(f),
E
(Lf)2 Var(f) ≥I[f]2,
(3)
with Poincaré equality iff deg(f) ≤1, and Cauchy–Schwarz equality iff f is constant or
f −E[f] is homogeneous of a single Fourier degree k ≥1.
(b) (Variance-Sharpened Degree-Spread Sandwiches.) Suppose f is nonconstant, and let dmin :=
min{k ≥1 : Wk(f) > 0}, d := deg(f), ¯k := I[f]/ Var(f), and σ2
K := E[(Lf)2]/ Var(f)−¯k2 ≥
0. Then dmin ≤¯k ≤d, d −dmin ≥2σK, and whenever f −E[f] is non-homogeneous
(dmin < ¯k < d),
dmin +
σ2
K
d −¯k ≤¯k ≤d −
σ2
K
¯k −dmin
.
(4)
(c) (Monotone Boolean Influence Identity and Strict √n Ceiling.) If f : {−1, +1}n →{−1, +1}
is monotone (x ≤y coordinatewise =⇒f(x) ≤f(y)), then Ii[f] = ˆf({i}) ≥0 for every
i ∈[n], and
I[f] =
n
X
i=1
ˆf({i}) ≤
q
n W1(f) ≤
q
n Var(f) ≤√n,
(5)
with I[f] =
p
n W1(f) iff all coordinates have equal influence, and I[f] = √n iff n = 1 and
f(x) = x1; for every n ≥2, the strict inequality I[f] < √n holds universally.
Proof. Part (a). Since 1
2(f(x) −f(x⊕i)) = P
S∋i ˆf(S)χS(x), Parseval gives Ii[f] = P
S∋i ˆf(S)2.
Summing over i ∈[n] counts each S exactly |S| times, proving I[f] = Pn
k=1 kWk(f) ≥
Pn
k=1 Wk(f) = Var(f) (equality iff Wk(f) = 0 for all k ≥2, i.e., deg(f) ≤1).
Since
E[(Lf)2] = Pn
k=1 k2Wk(f), Cauchy–Schwarz yields (Pn
k=1 kWk)2 ≤(Pn
k=1 k2Wk)(Pn
k=1 Wk)
with equality iff Wk(f) is supported on at most one index k ≥1.
2


Part (b).
Define a spectral degree random variable K ∈[dmin, d] by P(K = k) :=
Wk(f)/ Var(f), so E[K] = ¯k and Var(K) = σ2
K. Because (d −K)(K −dmin) ≥0, taking expec-
tations yields σ2
K ≤(d −¯k)(¯k −dmin) (Bhatia–Davis [1]); Popoviciu’s bound σ2
K ≤1
4(d −dmin)2
gives d −dmin ≥2σK, and dividing by d −¯k > 0 or ¯k −dmin > 0 when dmin < ¯k < d proves (4).
Part (c). Let x(i→±1) denote x with xi set to ±1. By monotonicity and Boolean range
{−1, +1}, the discrete derivative Dif(x) := 1
2(f(x(i→+1)) −f(x(i→−1))) takes values in {0, 1},
so Dif(x)2 = Dif(x) identically. Taking expectations gives Ii[f] = E[Dif] = E[xif(x)] =
ˆf({i}) ≥0. Applying Cauchy–Schwarz to Pn
i=1 1 · ˆf({i}) yields I[f] ≤
q
n Pn
i=1 ˆf({i})2 =
p
nW1(f) ≤
p
n Var(f) ≤√n (as Var(f) ≤E[f2] = 1), with first equality iff all ˆf({i}) coincide.
If I[f] = √n, equality throughout forces W1(f) = E[f2] = 1 and ˆf({i}) = 1/√n for every i,
so f(x) =
1
√n
Pn
i=1 xi; evaluating at x = (1, . . . , 1) gives f(1, . . . , 1) = √n ∈{−1, +1}, forcing
n = 1 and f(x) = x1.
3
Noise-Stability Semigroup and Four-Level Noise-Sensitivity
Chain
For ρ ∈[−1, 1], the Bonami–Beckner noise operator is Tρf(x) := P
S⊆[n] ρ|S| ˆf(S)χS(x), with noise
stability Stabρ[f] := E[f(x) Tρf(x)] = Pn
k=0 ρkWk(f). For Boolean f : {−1, +1}n →{−1, +1}
and bit-flip probability δ ∈[0, 1/2], the noise sensitivity is NSδ[f] := P(f(x) ̸= f(y)) =
1−Stab1−2δ[f]
2
where y flips each bit of x independently with probability δ (so ρ = 1−2δ ∈[0, 1]) [5].
Theorem 3.1 (Noise-Stability Convexity and Four-Level Noise-Sensitivity Chain). Let f :
{−1, +1}n →R (n ≥1) be nonconstant, and adopt 0a := 0 for a > 0.
(a) (Semigroup-Time Log-Convexity and Two-Sided Stability Sandwich.)
On [0, 1], ρ 7→
Stabρ[f] is nondecreasing and convex with
d
dρStabρ[f]

ρ=1 = I[f], while in semigroup time
t ≥0, t 7→ln Stabe−t[f] is convex on [0, ∞). Moreover, for every ρ ∈[0, 1],
E[f]2+Var(f) ρI[f]/ Var(f) ≤Stabρ[f] ≤E[f]2+ρ W1(f)+ρ2 Var(f)−W1(f)
 ≤E[f]2+ρ Var(f),
(6)
with left equality (for ρ ∈(0, 1)) iff f −E[f] is homogeneous of a single Fourier degree, and
middle equality (for ρ ∈(0, 1)) iff deg(f) ≤2.
(b) (Four-Level Boolean Noise-Sensitivity Chain.) For every nonconstant Boolean f : {−1, +1}n →
{−1, +1} and every δ ∈[0, 1/2],
δ Var(f) ≤δ W1(f)+2δ(1−δ)
 Var(f)−W1(f)
 ≤NSδ[f] ≤Var(f)
2

1 −(1 −2δ)I[f]/ Var(f)
≤δ I[f].
(7)
Proof. Part (a). Differentiating Stabρ[f] = Pn
k=0 ρkWk(f) gives Stab′
ρ[f] = Pn
k=1 kρk−1Wk(f) ≥
0, Stab′′
ρ[f] = Pn
k=2 k(k −1)ρk−2Wk(f) ≥0 on [0, 1], and Stab′
1[f] = I[f]. Setting S(t) :=
Stabe−t[f] = Pn
k=0 e−ktWk(f) > 0, Cauchy–Schwarz yields
S′′(t)S(t) −S′(t)2 =
 n
X
k=0
k2e−ktWk(f)
!  n
X
k=0
e−ktWk(f)
!
−
 n
X
k=0
ke−ktWk(f)
!2
≥0,
so (ln S(t))′′ ≥0 on [0, ∞). For (6), the case ρ = 0 reduces to E[f]2 = E[f]2. For ρ ∈(0, 1],
the function k 7→ρk is strictly convex on [1, ∞) when ρ < 1; applying Jensen’s inequality
to the spectral degree distribution K (P(K = k) = Wk(f)/ Var(f), E[K] = I[f]/ Var(f))
yields Pn
k=1 ρkWk(f)/ Var(f) ≥ρI[f]/ Var(f), with equality for ρ ∈(0, 1) iff K is a.s. constant.
3


Conversely, for k ≥2 and ρ ∈[0, 1], ρk ≤ρ2 ≤ρ gives Pn
k=2 ρkWk(f) ≤ρ2(Var(f) −W1(f)) ≤
ρ(Var(f) −W1(f)), with middle equality for ρ ∈(0, 1) iff Wk(f) = 0 for all k ≥3.
Part (b). Since f ∈{−1, +1}, 1 −E[f]2 = Var(f). Substituting ρ = 1 −2δ ∈[0, 1] into
NSδ[f] = 1−Stabρ[f]
2
and applying (6): the left inequality in (6) yields NSδ[f] ≤Var(f)
2
(1 −
(1 −2δ)¯k) where ¯k = I[f]/ Var(f) ≥1. By Bernoulli’s inequality for real exponent ¯k ≥1 and
2δ ∈[0, 1], (1 −2δ)¯k ≥1 −2δ¯k (equivalently by convexity of u 7→(1 −u)¯k at u = 0), so
Var(f)
2
(1 −(1 −2δ)¯k) ≤δ¯k Var(f) = δI[f]. The middle inequality in (6) gives
NSδ[f] ≥1 −ρ
2
W1(f) + 1 −ρ2
2
 Var(f) −W1(f)
 = δ W1(f) + 2δ(1 −δ)
 Var(f) −W1(f)
.
Finally, since δ ∈[0, 1/2] implies 2δ(1 −δ) ≥δ and Var(f) ≥W1(f), the right-hand side is at
least δW1(f) + δ(Var(f) −W1(f)) = δ Var(f), completing (7).
4
Bonami (2, 4) Hypercontractivity and Anticoncentration Floors
Theorem 4.1 (Bonami (2, 4) Hypercontractivity, Schwartz–Zippel Floor, and Anticoncentration).
Let f : {−1, +1}n →R (n ≥1).
(a) (Bonami (2, 4) Hypercontractivity and Degree-d Kurtosis Ceiling.) For every |ρ| ≤1/
√
3,
∥Tρf∥4 ≤∥f∥2,
and if deg(f) ≤d :
∥f∥4 ≤3d/2∥f∥2
 E[f4] ≤9d(E[f2])2.
(8)
(b) (Sharp Hypercube Schwartz–Zippel Floor and Paley–Zygmund Anticoncentration.) If f ̸≡0
has Fourier degree d := deg(f) ≥0, then
P
 f(x) ̸= 0
 ≥2−d,
P
 |f(x)| > t∥f∥2
 ≥(1 −t2)2
9d
∀t ∈[0, 1).
(9)
Equality in P(f ̸= 0) ≥2−d is attained for every 0 ≤d ≤n by the d-conjunction Qd
i=1
1+xi
2 .
Proof. Part (a). We prove ∥Tρf∥4 ≤∥f∥2 for |ρ| ≤1/
√
3 by induction on n ≥0 [2, 5]. For n = 0,
f is constant and ∥Tρf∥4 = |f| = ∥f∥2. For n ≥1, decompose f(x′, xn) = g(x′) + xnh(x′) where
x′ ∈{−1, +1}n−1, so ∥f∥2
2 = ∥g∥2
2 + ∥h∥2
2 and Tρf(x′, xn) = Tρg(x′) + ρxnTρh(x′). Averaging
over xn ∈{−1, +1} cancels odd powers of xn, yielding
∥Tρf∥4
4 = Ex′(Tρg)4 + 6ρ2(Tρg)2(Tρh)2 + ρ4(Tρh)4.
By Cauchy–Schwarz, E[(Tρg)2(Tρh)2] ≤∥Tρg∥2
4∥Tρh∥2
4. Since ρ2 ≤1/3 implies 6ρ2 ≤2 and
ρ4 ≤1/9 < 1, the inductive hypothesis ∥Tρg∥4 ≤∥g∥2 and ∥Tρh∥4 ≤∥h∥2 gives
∥Tρf∥4
4 ≤∥g∥4
2 + 2∥g∥2
2∥h∥2
2 + ∥h∥4
2 =
 ∥g∥2
2 + ∥h∥2
2
2 = ∥f∥4
2.
If deg(f) ≤d, set u := P
|S|≤d 3|S|/2 ˆf(S)χS, so f = T1/
√
3u. Applying ∥T1/
√
3u∥4 ≤∥u∥2 gives
∥f∥4 ≤(P
|S|≤d 3|S| ˆf(S)2)1/2 ≤3d/2∥f∥2.
Part (b). We prove P(f ̸= 0) ≥2−d by induction on d ≥0. For d = 0, f is a nonzero
constant and P(f ̸= 0) = 1 = 20. For d ≥1, pick a coordinate i ∈[n] occurring in some
monomial χS with |S| = d and ˆf(S) ̸= 0, and decompose f(x) = g(x−i) + xih(x−i). Then
h ̸≡0 and deg(h) ≤d −1. For every x−i with h(x−i) ̸= 0, the values g(x−i) + h(x−i) and
g(x−i) −h(x−i) differ by 2h(x−i) ̸= 0, so at least one choice of xi ∈{−1, +1} yields f(x) ̸= 0.
Thus P(f ̸= 0) ≥1
2P(h ̸= 0) ≥1
2 · 2−(d−1) = 2−d. For the d-conjunction Qd
i=1
1+xi
2 , its support is
{x : x1 = · · · = xd = 1} of measure 2−d and its degree is d.
4


For the tail inequality, set Z := f2 ≥0 and fix t ∈[0, 1). Splitting the expectation at
{Z > t2E[Z]} and applying Cauchy–Schwarz gives
E[Z] ≤t2E[Z] + E
Z 1{Z>t2E[Z]}
 ≤t2E[Z] +
q
E[Z2] P(Z > t2E[Z]).
Rearranging and squaring yields P(|f| > t∥f∥2) ≥(1 −t2)2(E[f2])2/E[f4] ≥(1 −t2)2/9d
via (8).
5
Quantitative Arrow’s Theorem and Self-Contained FKN Sta-
bility
Consider n ≥1 voters choosing pairwise among three candidates {A, B, C} under the impartial
culture model: each voter i independently selects one of the 6 strict rankings uniformly at
random. Encode voter i’s pairwise preferences by (xi, yi, zi) ∈{−1, +1}3, where xi = +1 ⇐⇒
A ≻i B, yi = +1
⇐⇒
B ≻i C, and zi = +1
⇐⇒
C ≻i A.
A Boolean voting rule
f : {−1, +1}n →{−1, +1} applied identically to all three pairs produces a non-transitive
Condorcet cycle precisely on the event Cycle(f) := {f(x) = f(y) = f(z)}. Define the non-linear
spectral energy η(f) := 1 −W1(f) and the dictator distance
εdict(f) :=
min
i∈[n], s∈{−1,+1} P
 f(x) ̸= sxi
 = 1 −max1≤i≤n | ˆf({i})|
2
.
(10)
Theorem 5.1 (Sharp Arrow–Kalai Cycle Sandwich and Self-Contained FKN–Arrow Stability).
Let f : {−1, +1}n →{−1, +1} (n ≥1) be any Boolean voting rule, with η(f) = 1 −W1(f).
(a) (Exact Kalai Cycle Identity and Sharp [2/9, 1/3] Sandwich.)
P
 Cycle(f)
 = 1 + 3 Stab−1/3[f]
4
,
2
9
 1−W1(f)
+7
9 E[f]2 ≤P
 Cycle(f)
 ≤1
3
 1−W1(f)
+2
3 E[f]2.
(11)
Left equality holds iff f is supported on Fourier degrees {0, 1, 3} (attained by Maj3 with
P(Cycle) = 1/18); right equality holds iff f is supported on {0, 1, 2} (attained by XOR2
with P(Cycle) = 1/3). In particular, P(Cycle(f)) = 0 iff f(x) = ±xi is a dictator or
anti-dictator.
(b) (Degree-1 Fourth-Moment Identity and Self-Contained Quantitative FKN / Arrow Stability.)
Letting g(x) := Pn
i=1 ˆf({i})xi, we have the exact identity
E
(g2 −1)2 = η(f)2 + 2
 
W1(f)2 −
n
X
i=1
ˆf({i})4
!
,
(12)
and every Boolean function f : {−1, +1}n →{−1, +1} satisfies the unconditional explicit-
constant stability bounds
εdict(f) ≤min
1
2, 325
2 η(f)

≤min
1
2, 2925
4
P
 Cycle(f)

.
(13)
Proof. Part (a). Among the 6 strict rankings of {A, B, C}, each coordinate xi, yi, zi is uniform
in {−1, +1}, while xiyi = +1 on exactly 2 rankings (A ≻B ≻C and C ≻B ≻A) and −1 on the
other 4, so E[xiyi] = E[yizi] = E[zixi] = −1/3. For any a, b, c ∈{−1, +1}, 1{a=b=c} = 1+ab+bc+ca
4
.
Taking expectations and using independence across voters gives Kalai’s identity [4]:
P
 Cycle(f)
 = 1 + 3 Stab−1/3[f]
4
=
n
X
k=0
ck Wk(f),
ck := 1 + 3(−1/3)k
4
,
5


since Pn
k=0 Wk(f) = E[f2] = 1. Inspecting ck: c0 = 1, c1 = 0, c2 = 1/3, c3 = 2/9, and for all
k ≥4, 2/9 < 1/4−31−k/4 ≤ck ≤1/4+31−k/4 < 1/3. Writing Pn
k=2 Wk(f) = 1−W0(f)−W1(f)
and bounding ck ∈[2/9, 1/3] for k ≥2 yields
W0(f) + 2
9
 1 −W0(f) −W1(f)
 ≤P
 Cycle(f)
 ≤W0(f) + 1
3
 1 −W0(f) −W1(f)
,
which simplifies directly to (11), with left equality iff Wk(f) = 0 for k /∈{0, 1, 3} and right
equality iff Wk(f) = 0 for k /∈{0, 1, 2}. If P(Cycle(f)) = 0, then (11) forces W1(f) = 1, so
f(x) = Pn
i=1 ˆf({i})xi ∈{−1, +1} everywhere; choosing xi = sgn( ˆf({i})) yields P
i | ˆf({i})| =
1 = P
i ˆf({i})2, hence P
i | ˆf({i})|(1 −| ˆf({i})|) = 0, forcing a unique i∗with | ˆf({i∗})| = 1 and
f(x) = ±xi∗.
Part (b). Write ai := ˆf({i}), so g(x) = Pn
i=1 aixi, E[g2] = P
i a2
i = W1(f), and expanding g4
on {−1, +1}n (where odd monomials vanish and x2
i = 1) gives E[g4] = P
i a4
i + 3 P
i̸=j a2
i a2
j =
3W1(f)2 −2 P
i a4
i . Therefore
E
(g2 −1)2 = E[g4] −2E[g2] + 1 = (1 −W1(f))2 + 2
 
W1(f)2 −
n
X
i=1
a4
i
!
,
proving (12). Set p(x) := g(x)2 −1 (deg(p) ≤2). Because f(x)2 ≡1, |p| = |g −f| |g + f|, and
Cauchy–Schwarz gives
∥p∥1 ≤∥g −f∥2∥g + f∥2 =
q
η(f)
q
1 + 3W1(f) ≤2
q
η(f).
Applying Hölder’s inequality with exponents (3/2, 3) to |p|2 = |p|2/3|p|4/3 and Theorem 4.1(a)
(∥p∥4 ≤3∥p∥2 since deg(p) ≤2) gives
∥p∥2
2 ≤∥p∥2/3
1
∥p∥4/3
4
≤34/3∥p∥2/3
1
∥p∥4/3
2
=⇒∥p∥2 ≤9∥p∥1 ≤18
q
η(f),
hence E[(g2 −1)2] = ∥p∥2
2 ≤324 η(f). Comparing with (12) and using P
i a4
i ≤(maxi a2
i )W1(f)
yields
2W1(f)
 W1(f) −max
i
a2
i
 ≤324 η(f).
Whenever η(f) ≤1/2, we have W1(f) = 1 −η(f) ≥1/2, so W1(f) −maxi a2
i ≤324 η(f) and
1−maxi a2
i = η(f)+(W1(f)−maxi a2
i ) ≤325 η(f). Because |ai| ≤1 implies 1−|ai| ≤1−a2
i , we
obtain εdict(f) ≤325
2 η(f). When η(f) > 1/2, εdict(f) ≤1
2 < 325
2 η(f) holds trivially. Finally, (11)
gives η(f) ≤9
2P(Cycle(f)), so 325
2 η(f) ≤2925
4
P(Cycle(f)), proving (13) unconditionally.
6
Computational Verification and Numerical Illustrations
All four theorems were verified in deterministic IEEE-754 float64 arithmetic (seeds 20261129–
20261201) using the MIT-licensed companion repository lluiseriksson/boolean-fourier-
arrow-geometry. Our suite executes 200 structured and randomized hypercube tests via the
exact Fast Walsh–Hadamard Transform across dimensions n ∈{1..11}: (i) 50 monotone LTFs,
Majority/Dictator/Tribes witnesses, and random real functions checking Theorem 2.1; (ii) 50
Boolean functions across δ ∈[0.05, 0.45] verifying the four-level chain (7); (iii) 50 random
low-degree polynomials and d-conjunctions verifying Theorem 4.1; and (iv) 50 Boolean voting
rules on n ∈{3, 4, 5} verified directly against exact 6n-profile impartial-culture enumeration (up
to 7,776 profiles per rule). Table 1 and Figures 1–2 confirm zero violations across all 200 checks.
6


Table 1: Deterministic verification across 200 hypercube instances (pytest -q: 4/4 passed
in 0.66 s). All exact spectral, fourth-moment, and 6n enumeration identities hold to machine
precision.
Theorem
Checks
Max Identity Error
Sharpest Attainment / Gain Summary
Thm. 2.1 (Influence & Monotone)
50
8.88×10−16 (Var, I)
Exact Ii = ˆf({i}) on all monotone LTFs;
strict I < √n (n ≥2)
Thm. 3.1 (4-Level Noise Chain)
50
—
Jensen ceiling cuts δI[f] down to 0.612×
at δ = 0.2
Thm. 4.1 (Bonami & SZ Floor)
50
0.0 (d-conj. SZ exactness)
max(∥T1/
√
3f∥4/∥f∥2) = 0.9609 ≤1;
exact 2−d on d-conjunctions
Thm. 5.1 (Arrow & FKN)
50
5.55×10−17 (6n enum.), 0.0
(Eq. (12))
Exact 1/18 (Maj3, left) and 1/3 (XOR2,
right); 0 FKN/Arrow violations
0.0
0.1
0.2
0.3
0.4
0.5
Bit-flip noise rate δ ∈[0, 1/2]
0.0
0.2
0.4
0.6
0.8
Noise sensitivity NSδ[f]
(a) Four-level noise-sensitivity chain (Maj5)
Linear ceiling δ I[f]
Thm. 3.1(b) Jensen ceiling
Exact NSδ[Maj5]
Thm. 3.1(b) degree-2 floor
Poincaré floor δ Var(f)
2
4
6
8
10
Dimension n (odd)
1.0
1.5
2.0
2.5
3.0
Total influence I[f]
(b) Monotone Boolean influence ceiling I[f] < √n
Strict ceiling √n (n ≥2)
Asymptotic √2/π √n
Exact I[Majn]
Poincaré floor I[Dictn] = 1
Figure 1: (a) Exact noise sensitivity NSδ[Maj5] strictly bracketed by the four-level chain (7),
illustrating how the spectral-Jensen ceiling and degree-2 floor substantially tighten the classical
bounds δ Var(f) and δI[f]. (b) Exact total influence I[Majn] (n ∈{1, 3, 5, 7, 9, 11}) lying strictly
below the universal monotone ceiling √n for all n ≥2.
0.0
0.2
0.4
0.6
0.8
1.0
Non-linear spectral energy η = 1 −W1(f)
0.00
0.05
0.10
0.15
0.20
0.25
0.30
0.35
Condorcet cycle probability Pr(Cycle(f))
(a) Exact Arrow--Kalai [2/9, 1/3] spectral sandwich
Upper ceiling 1
3(1 −W1) (deg ≤2)
Lower floor 2
9(1 −W1) (deg ∈{0, 1, 3})
Balanced rules (n = 4, 120 samples)
Dict
Maj3
Maj5
XOR2
0.0
0.2
0.4
0.6
0.8
1.0
Noise parameter ρ ∈[0, 1]
0.00
0.25
0.50
0.75
1.00
1.25
1.50
1.75
2.00
Hypercontractive ratio ‖Tρf‖4/‖f‖2
(b) Bonami (2, 4) contraction below ρ = 1/√3
3-conjunction 
3
∏
i = 1
1 + xi
2
Tribes2 × 2
Maj5
Bonami threshold ρ = 1/√3
Figure 2: (a) Exact Arrow–Kalai [2/9, 1/3] spectral sandwich (11) across 120 balanced 4-voter
rules plus exact boundary witnesses Dict, Maj3 (1/18), Maj5, and XOR2 (1/3). (b) Bonami
hypercontractive ratio ∥Tρf∥4/∥f∥2 dropping below 1 for every test function at ρ ≤1/
√
3.
7


7
Scope and Limitations
Three structural boundaries merit explicit note:
1. Uniform hypercube product measure. All four theorems rely on uniform i.i.d. coordinates on
{−1, +1}n (impartial culture in Theorem 5.1); extending Bonami (2, 4) hypercontractivity
to p-biased product measures µn
p replaces the threshold 1/
√
3 by a p-dependent factor
shrinking as p(1 −p) →0 [5].
2. Non-optimal explicit constants in FKN–Arrow. Theorem 5.1(b) prioritizes a six-line, com-
pletely self-contained proof directly from Bonami (2, 4) hypercontractivity, yielding explicit
constants (325/2, 2925/4) that are larger than the asymptotically sharper constants achiev-
able via specialized Gaussian invariance or sharp L4-moment analyses [3, 5].
3. Identical pairwise rule across candidates. Theorem 5.1 analyzes symmetric (neutral) 3-
candidate social welfare functions applying the same Boolean rule f to (A, B), (B, C), and
(C, A); asymmetric triples (f, g, h) require replacing Stab−1/3[f] by the three cross-stabilities
⟨f, T−1/3g⟩+ ⟨g, T−1/3h⟩+ ⟨h, T−1/3f⟩[4].
References
[1] R. Bhatia and C. Davis, A better bound on the variance, Amer. Math. Monthly 107 (2000),
no. 4, 353–357.
[2] A. Bonami, Étude des coefficients de Fourier des fonctions de Lp(G), Ann. Inst. Fourier
(Grenoble) 20 (1970), no. 2, 335–402.
[3] E. Friedgut, G. Kalai, and A. Naor, Boolean functions whose Fourier transform is concentrated
on the first two levels, Adv. Appl. Math. 29 (2002), no. 3, 427–437.
[4] G. Kalai, A Fourier-theoretic perspective on the Condorcet paradox and Arrow’s theorem,
Adv. Appl. Math. 29 (2002), no. 3, 412–426.
[5] R. O’Donnell, Analysis of Boolean Functions, Cambridge University Press, New York, 2014.
8
