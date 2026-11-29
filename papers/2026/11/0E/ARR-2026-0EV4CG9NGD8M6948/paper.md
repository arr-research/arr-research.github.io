# Anisotropic Hubbard-Stratonovich Sub-Gaussian Concentration, Spectral-Span Glauber Gaps, Free-Energy Sandwiches, and Projective Stability for Frustrated Ising Spin Systems

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical Source of Truth:** `paper.pdf` (11 pages)

**Verification Repository:** https://github.com/lluiseriksson/ising-hubbard-spectral-geometry (`v1.0.2`)

---

Anisotropic Hubbard–Stratonovich Sub-Gaussian
Concentration, Spectral-Span Glauber Gaps,
Free-Energy Sandwiches, and Projective Stability for
Frustrated Ising Spin Systems
Lluis Eriksson
Independent Researcher, ¨Ostersund, Sweden
editor@airr.science
November 29, 2026
Abstract
We establish four self-contained, non-asymptotic structural theorems governing concentra-
tion, spectral mixing, variational free energy, and measure perturbation stability for finite Ising
spin systems µJ,h(σ) ∝exp( 1
2σ⊤Jσ + ⟨h, σ⟩) on {−1, +1}n (n ≥2) with arbitrary symmetric
(possibly frustrated) coupling matrix J = J⊤and external field h ∈Rn. Exploiting diagonal
shift invariance µJ+D,h = µJ,h across diagonal matrices D satisfying 0 ≺A := J + D ≺In
(nonempty whenever the spectral span ∆λ(J) := λmax(J) −λmin(J) < 1), we first combine
the Hubbard–Stratonovich Gaussian decomposition Y = Aσ + ξ (ξ ∼N(0, A)) with the
Brascamp–Lieb inequality on exponentially tilted log-concave marginals to prove the exact
anisotropic sub-Gaussian cumulant bound ln E[exp⟨w, σ −Eσ⟩] ≤1
2w⊤(In −A)−1w for all
w ∈Rn. This yields the anisotropic covariance ceiling Cov(σ) ⪯(In −A)−1, the spectral-
span bound ∥Cov(σ)∥op ≤(1 −∆λ(J))−1, and exact external-field KL and Total Variation
perturbation bounds. Second, via an elementary eight-line variance-chain proof combining
product Efron–Stein, Brascamp–Lieb, and conditional variance monotonicity, we prove the
universal continuous-time heat-bath Glauber spectral-gap floor λ1(−LG) ≥1 −λmax(A)
for every admissible shift 0 ≺A = J + D ≺In, yielding λ1(−LG) ≥1 −∆λ(J) > 0
whenever ∆λ(J) < 1, for arbitrary frustrated couplings and external fields. Third, as-
suming diag(J) = 0 and centering Hubbard–Stratonovich at the unique shifted mean-field
fixed point m∗= tanh(Am∗+ h), we derive a closed-form two-sided free-energy sandwich
−FJ,h(m∗) ≤ln Z(J, h) ≤−FJ,h(m∗) −1
2
Pn
i=1 di(1 −(m∗
i )2) −1
2 ln det(In −A) whose zero-
field gap cancels all first-order terms in A and expands as 1
4 tr(J2) + 1
4 tr(D2) + O(n∥A∥3
op),
explicitly isolating the positive second-order shift overhead 1
4 tr(D2) > 1
4λmin(J)2 for J ̸= 0.
Fourth, for arbitrary temperatures we prove exact Hilbert projective stability bounds for
joint coupling-and-field perturbations (J1, h1) →(J2, h2), yielding sharp nonlinear hyperbolic
Total Variation tanh(dH/4) and Jeffreys-divergence dH tanh(dH/4) bounds together with a
high-temperature magnetization Lipschitz law. All four theorems are verified against exact
2n partition sums and 2n × 2n Glauber generators across 240 spin-glass benchmarks with
zero violations.
Keywords: Ising model, frustrated spin glasses, Hubbard–Stratonovich transform, Brascamp–
Lieb inequality, sub-Gaussian concentration, Glauber spectral gap, mean-field free energy, Hilbert
projective metric.
MSC 2020: 82B20, 60E15, 60J27, 82C22, 62H22.
1
AIRR.SCIENCE  ·  ARR-2026-0EV4CG9NGD8M6948 v1  [math-ph]  29 Nov 2026


1
Introduction
Finite Ising spin systems on the hypercube {−1, +1}n (n ≥2), defined for any real symmetric
coupling matrix J = J⊤∈Rn×n and external field h ∈Rn by
µJ,h(σ) :=
1
Z(J, h) exp
1
2σ⊤Jσ + ⟨h, σ⟩

,
Z(J, h) :=
X
σ∈{−1,+1}n
exp
1
2σ⊤Jσ + ⟨h, σ⟩

,
(1)
sit at the intersection of statistical physics, Markov chain mixing, high-dimensional probability,
and graphical models [6, 7, 8]. A classical high-temperature uniqueness and mixing criterion is
Dobrushin’s ℓ∞condition maxi
P
j̸=i |Jij| < 1 [5]. Recent advances via Polchinski renormaliza-
tion, Hubbard–Stratonovich decompositions, and spectral independence [2, 4, 3] revealed that
the sharper spectral condition ∆λ(J) := λmax(J) −λmin(J) < 1 suffices for covariance bounds
and rapid Glauber mixing even on dense frustrated spin glasses where maxi
P
j |Jij| ≫1.
The unifying algebraic mechanism is diagonal shift invariance: because σ2
i = 1 for every
σ ∈{−1, +1}n, replacing J by A := J + D for any diagonal matrix D = diag(d1, . . . , dn) shifts
the energy by the constant 1
2 tr(D) and leaves the Gibbs measure invariant (µJ+D,h = µJ,h),
while multiplying the partition function by e
1
2 tr(D). Whenever D can be chosen so that 0 ≺
A = J + D ≺In, the auxiliary Gaussian variable Y = Aσ + ξ (ξ ∼N(0, A) independent of σ)
renders σ | Y an exact product Rademacher measure while giving the marginal density p(y) a
uniformly strictly log-concave potential U(y) with ∇2U(y) ⪰A−1 −In ≻0.
In this work we exploit this single Hubbard–Stratonovich mechanism to deliver four concise,
self-contained, sharp non-asymptotic theorems:
1. Anisotropic sub-Gaussian concentration and external-field KL/TV stability: By applying
the Brascamp–Lieb inequality [1] to exponentially tilted log-concave densities pv(y) ∝
e⟨v,y⟩−U(y), we obtain the exact anisotropic CGF bound ln E[e⟨w,σ−Eσ⟩] ≤1
2w⊤(In −A)−1w
for all w ∈Rn without requiring Herbst’s log-Sobolev machinery, simultaneously yielding
Cov(σ) ⪯(In −A)−1 and sharp KL/TV field perturbation bounds.
2. Elementary Glauber spectral-gap floor: Using only product Efron–Stein, Brascamp–Lieb,
Cauchy–Schwarz, and conditional variance monotonicity, we prove in eight lines that the
continuous-time heat-bath Glauber generator LG satisfies λ1(−LG) ≥1 −λmax(A) for
every admissible shift 0 ≺A = J +D ≺In, and hence λ1(−LG) ≥1−∆λ(J) > 0 whenever
∆λ(J) < 1, for every frustrated J and every external field h.
3. Two-sided free-energy sandwich: Centering the Gaussian integral at the unique shifted mean-
field fixed point m∗= tanh(Am∗+ h), we prove a closed-form two-sided bound trapping
ln Z(J, h) between −FJ,h(m∗) and an explicit log-determinant Hubbard–Stratonovich
ceiling whose zero-field (h = 0) gap cancels identically at first order in A and expands at
second order as 1
4 tr(J2) + 1
4 tr(D2) + O(n∥A∥3
op).
4. Projective stability across arbitrary temperatures: Without high-temperature restrictions,
we bound Hilbert’s projective distance dH(µ1, µ2) under joint coupling-and-field shifts
(J1, h1) →(J2, h2), yielding sharp nonlinear Total Variation tanh(dH/4) and Jeffreys-
divergence dH tanh(dH/4) bounds alongside a high-temperature magnetization Lipschitz
law.
Notation and Preliminaries
For any symmetric matrix M ∈Rn×n, λmin(M) ≤· · · ≤λmax(M) denote its eigenvalues,
∆λ(M) := λmax(M) −λmin(M) ≥0 its spectral span, and ∥M∥op := max(|λmax(M)|, |λmin(M)|)
its operator norm.
We write M ≻0 (resp. M ⪰0) for positive (semi)definiteness.
The
2


binary entropy is H2(p) := −p ln p −(1 −p) ln(1 −p) for p ∈(0, 1), and for probability
distributions µ, ν on {−1, +1}n with full support, Hilbert’s projective distance [9] is dH(µ, ν) :=
maxσ ln(µ(σ)/ν(σ)) −minτ ln(µ(τ)/ν(τ)), Total Variation is ∥µ −ν∥TV := 1
2
P
σ |µ(σ) −ν(σ)|,
Kullback–Leibler divergence is DKL(µ∥ν) := P
σ µ(σ) ln(µ(σ)/ν(σ)), and Jeffreys divergence is
DJ(µ, ν) := DKL(µ∥ν) + DKL(ν∥µ).
We recall the finite-dimensional Brascamp–Lieb inequality [1]: if p(y) ∝e−U(y) is a probability
density on Rn with U ∈C2(Rn) and ∇2U(y) ⪰H ≻0 uniformly for all y ∈Rn, then every
smooth g ∈L2(p) satisfies
Varp(g(Y )) ≤Ep
h
∇g(Y )⊤(∇2U(Y ))−1∇g(Y )
i
≤Ep
h
∇g(Y )⊤H−1∇g(Y )
i
.
(2)
2
Anisotropic Hubbard–Stratonovich Sub-Gaussian Concentra-
tion
We first record the exact Hubbard–Stratonovich Gaussian channel and its log-concave marginal
potential.
Lemma 2.1 (Hubbard–Stratonovich Gaussian Channel). Let J = J⊤∈Rn×n, h ∈Rn, and
let D = diag(d1, . . . , dn) be any diagonal matrix such that A := J + D ≻0. Let σ ∼µJ,h and
ξ ∼N(0, A) be independent, and set Y := Aσ + ξ ∈Rn. Then:
(a) The conditional law of σ given Y = y is the product Rademacher distribution
µ(σ | Y = y) =
n
Y
i=1
eσi(yi+hi)
2 cosh(yi + hi),
(3)
with conditional mean E[σi | Y = y] = tanh(yi + hi) and conditional covariance Cov(σ |
Y = y) = diag(sech2(yi + hi)).
(b) The marginal Lebesgue density of Y is p(y) = C−1e−U(y) with potential
U(y) := 1
2y⊤A−1y−
n
X
i=1
ln
 2 cosh(yi +hi)

,
∇2U(y) = A−1 −diag
 sech2(yi +hi)

. (4)
In particular, whenever 0 ≺A ≺In, ∇2U(y) ⪰A−1 −In ≻0 uniformly for all y ∈Rn.
Proof. Since σ2
i = 1, µJ,h(σ) = µA,h(σ) = Z(A, h)−1 exp(1
2σ⊤Aσ + ⟨h, σ⟩). The joint density of
(σ, Y ) at (σ, y) is proportional to
exp
1
2σ⊤Aσ + ⟨h, σ⟩−1
2(y −Aσ)⊤A−1(y −Aσ)

= exp

−1
2y⊤A−1y + ⟨y + h, σ⟩

,
where the quadratic term 1
2σ⊤Aσ cancels identically. Summing over σ ∈{−1, +1}n yields the
marginal factor Qn
i=1 2 cosh(yi + hi), proving both (3) and (4). Since d2
dt2 ln cosh(t) = sech2(t) ∈
(0, 1], we have ∇2U(y) = A−1 −diag(sech2(yi + hi)) ⪰A−1 −In; when 0 ≺A ≺In, A−1 ≻In,
so A−1 −In ≻0.
Theorem 2.2 (Anisotropic Sub-Gaussian Concentration, Covariance Ceiling, and Field Stability).
Let J = J⊤∈Rn×n, h ∈Rn, and let D = diag(d1, . . . , dn) satisfy 0 ≺A := J + D ≺In.
(a) Exact anisotropic sub-Gaussian CGF bound. For every w ∈Rn,
ln EµJ,h[exp⟨w, σ −Eσ⟩] ≤1
2 w⊤(In −A)−1w,
(5)
and consequently, for every w ∈Rn \ {0} and every t ≥0, PµJ,h(⟨w, σ −Eσ⟩≥t) ≤
exp
 −t2/(2 w⊤(In −A)−1w)

(while at w = 0 the centered statistic vanishes identically).
3


(b) Anisotropic and spectral-span covariance ceilings. The spin covariance matrix
Σ(J, h) := CovµJ,h(σ) satisfies
Σ(J, h) ⪯(In −A)−1.
(6)
In particular, whenever ∆λ(J) = λmax(J) −λmin(J) < 1, letting D = (−λmin(J) + ε)In
with ε →0+ yields
Σ(J, h) ⪯
 (1 + λmin(J))In −J
−1 ⪯
1
1 −∆λ(J) In.
(7)
(c) External-field KL and TV stability. For any second external field h2 ∈Rn, setting
∆h := h2 −h,
DKL(µJ,h∥µJ,h2) ≤1
2 ∆h⊤(In −A)−1∆h,
∥µJ,h −µJ,h2∥TV ≤1
2
q
∆h⊤(In −A)−1∆h.
(8)
Proof. (a) Let Y = Aσ + ξ as in Lemma 2.1, and define the cumulant generating function
ΨY (v) := ln E[exp⟨v, Y −EY ⟩] for v ∈Rn. Since ∇2U(y) ⪰H := A−1 −In ≻0, ΨY is finite and
C∞on Rn. For any fixed v ∈Rn, the Hessian ∇2ΨY (v) equals the covariance matrix Covpv(Y )
under the exponentially tilted density pv(y) ∝exp(⟨v, y⟩−U(y)). Because adding the linear
term −⟨v, y⟩to U(y) leaves the Hessian unchanged (∇2(U(y)−⟨v, y⟩) = ∇2U(y) ⪰H), applying
the Brascamp–Lieb inequality (2) to g(y) = ⟨u, y⟩under pv yields
u⊤∇2ΨY (v) u = Varpv(⟨u, Y ⟩) ≤u⊤H−1u
∀u, v ∈Rn.
Since ΨY (0) = 0 and ∇ΨY (0) = 0, Taylor’s theorem with integral remainder gives ΨY (v) =
R 1
0 (1 −s) v⊤∇2ΨY (sv) v ds ≤1
2v⊤H−1v for all v ∈Rn. On the other hand, independence of σ
and ξ ∼N(0, A) gives
ΨY (v) = ln EµJ,h[exp⟨Av, σ −Eσ⟩] + 1
2v⊤Av.
Subtracting 1
2v⊤Av and setting v := A−1w (valid since A ≻0), we observe the exact matrix
identity
A−1 (A−1 −In)−1 −A

A−1 = A−1 A(In −A)−1 −A

A−1 =
 (In −A)−1 −In

A−1 = (In −A)−1,
which proves (5). Applying Markov’s inequality to exp(λ⟨w, σ −Eσ⟩) and optimizing over λ > 0
gives the tail bound.
(b) Dividing (5) (at εw) by 1
2ε2 and letting ε →0 yields w⊤Σ(J, h)w ≤w⊤(In −A)−1w
for all w ∈Rn, proving (6). If ∆λ(J) < 1, then for every ε ∈(0, 1 −∆λ(J)) the uniform shift
Dε := (−λmin(J) + ε)In satisfies 0 ≺J + Dε ≺In; letting ε →0+ in (6) yields (7).
(c) Directly from (1),
DKL(µJ,h∥µJ,h2) = ln Z(J, h2)
Z(J, h) −⟨∆h, EµJ,h[σ]⟩= ln EµJ,h

exp⟨∆h, σ −EµJ,h[σ]⟩

,
so (5) with w = ∆h proves the first inequality in (8).
Pinsker’s inequality ∥µ −ν∥TV ≤
q
1
2DKL(µ∥ν) yields the second.
4


3
Elementary Spectral-Span Glauber Gap Floor
Let LG be the continuous-time heat-bath (Glauber) generator on {−1, +1}n reversible with
respect to µ = µJ,h:
(LGf)(σ) :=
n
X
i=1
 Eµ[f(σ) | σ−i] −f(σ)

,
whose Dirichlet form is EG(f, f) := −⟨f, LGf⟩L2(µ) = Pn
i=1 Eµ

Varµ(f(σ) | σ−i)

. The spectral
gap of −LG is λ1(−LG) := inf{EG(f, f)/ Varµ(f) : Varµ(f) > 0}.
Theorem 3.1 (Universal Spectral-Span Glauber Spectral-Gap Floor). Let J = J⊤∈Rn×n,
h ∈Rn, and let D = diag(d1, . . . , dn) satisfy 0 ≺A := J + D ≺In. Then for every function
f : {−1, +1}n →R,
Varµ(f) ≤
1
1 −λmax(A) EG(f, f),
(9)
and hence λ1(−LG) ≥1 −λmax(A). In particular, whenever ∆λ(J) < 1,
λ1(−LG) ≥1 −∆λ(J) > 0.
(10)
Proof. Let Y = Aσ + ξ as in Lemma 2.1, and set g(y) := E[f(σ) | Y = y]. By the law of total
variance,
Varµ(f(σ)) = EY

Var(f(σ) | Y )

+ VarY (g(Y )).
(11)
For each fixed y ∈Rn, µ(· | Y = y) is a product measure on {−1, +1}n (Lemma 2.1(a)), so the
discrete Efron–Stein inequality gives
Var(f(σ) | Y = y) ≤
n
X
i=1
E

Var(f(σ) | σ−i, Y = y) | Y = y

.
(12)
Next, for any i ∈[n], let σ(i+) and σ(i−) denote the spin configurations obtained from
σ by setting coordinate i to +1 and −1, respectively, while keeping σ−i fixed, and write
f(σ) = ai(σ−i) + σiDif(σ−i) where Dif(σ−i) := 1
2(f(σ(i+)) −f(σ(i−))). Differentiating g(y) =
P
σ f(σ) Q
j
eσj(yj+hj)
2 cosh(yj+hj) with respect to yi and using conditional independence of σi and σ−i
given Y = y gives
∂g(y)
∂yi
= Cov(f(σ), σi | Y = y) = E[Dif(σ−i) | Y = y] Var(σi | Y = y).
Since Var(f(σ) | σ−i, Y = y) = (Dif(σ−i))2 Var(σi | Y = y) and Var(σi | Y = y) = sech2(yi +
hi) ≤1, Cauchy–Schwarz yields
∂g(y)
∂yi
2
≤E[(Dif)2 | Y = y] Var(σi | Y = y)2 ≤E

Var(f(σ) | σ−i, Y = y) | Y = y

.
Summing over i ∈[n] gives ∥∇g(y)∥2
2 ≤Pn
i=1 E[Var(f(σ) | σ−i, Y = y) | Y = y]. Applying the
Brascamp–Lieb inequality (2) to g(Y ) with ∇2U(y) ⪰A−1 −In ⪰1−λmax(A)
λmax(A) In gives
VarY (g(Y )) ≤
λmax(A)
1 −λmax(A) EY

∥∇g(Y )∥2
2

≤
λmax(A)
1 −λmax(A)
n
X
i=1
E

Var(f(σ) | σ−i, Y )

.
(13)
Adding the expectation of (12) and (13) into (11) and observing 1 +
λmax(A)
1−λmax(A) =
1
1−λmax(A)
yields
Varµ(f) ≤
1
1 −λmax(A)
n
X
i=1
E

Var(f(σ) | σ−i, Y )

≤
1
1 −λmax(A)
n
X
i=1
E

Var(f(σ) | σ−i)

,
where the final step uses conditional variance monotonicity E[Var(f | σ−i, Y )] ≤E[Var(f | σ−i)]
(additional conditioning reduces expected conditional variance).
This proves (9).
Taking
D = (−λmin(J) + ε)In with ε →0+ establishes (10).
5


4
Two-Sided Shifted Mean-Field Free-Energy Sandwich
For any m ∈(−1, 1)n, define the naive mean-field (Gibbs–Bogoliubov) variational free energy
FJ,h(m) := −1
2m⊤Jm −⟨h, m⟩−
n
X
i=1
H2
1 + mi
2

.
(14)
Theorem 4.1 (Shifted Mean-Field Convexity and Exact Free-Energy Sandwich). Let J = J⊤∈
Rn×n with diag(J) = 0, h ∈Rn, and let D = diag(d1, . . . , dn) satisfy 0 ≺A := J + D ≺In.
(a) Unique shifted mean-field fixed point. The shifted variational free energy FA,h(m) :=
FJ,h(m) −1
2
Pn
i=1 dim2
i is (1 −λmax(A))-strongly convex on (−1, 1)n and admits a unique
global minimizer m∗∈(−1, 1)n, which is the unique solution of m∗= tanh(Am∗+ h).
(b) Exact two-sided free-energy sandwich. With m∗∈(−1, 1)n as in part (a),
−FJ,h(m∗) ≤ln Z(J, h) ≤−FJ,h(m∗) −1
2
n
X
i=1
di
 1 −(m∗
i )2
−1
2 ln det(In −A).
(15)
In particular, at h = 0 (where m∗= 0), the sandwich gap reduces to
0 ≤ln Z(J, 0) −n ln 2 ≤−1
2 ln det(In −A) −1
2 tr(A) = 1
2
n
X
k=1
 −ln(1 −λk(A)) −λk(A)

.
(16)
All first-order terms in A cancel in (16), and since diag(J) = 0 implies tr(JD) = 0, the
upper bound expands at high temperature as 1
4 tr(A2) + O(n∥A∥3
op) = 1
4 tr(J2) + 1
4 tr(D2) +
O(n∥A∥3
op), decomposing into the exact second-order Ising expansion 1
4 tr(J2) plus the
strictly positive Hubbard–Stratonovich shift overhead 1
4 tr(D2) > 1
4λmin(J)2 (for any J ̸= 0,
where diag(J) = 0 forces λmin(J) < 0 and A = J + D ≻0 prevents A →J).
Proof. (a) Extending H2 continuously to [0, 1] via H2(0) = H2(1) = 0, the function FA,h is
continuous on the compact hypercube [−1, 1]n and therefore attains a global minimum there.
On the open cube (−1, 1)n, direct differentiation gives
∂
∂mi
 −H2(1+mi
2
)

= arctanh(mi) and
∂2
∂m2
i
 −H2(1+mi
2
)

=
1
1−m2
i ≥1. Therefore
∇2FA,h(m) = diag

1
1 −m2
i

−A ⪰In −A ⪰(1 −λmax(A))In ≻0
∀m ∈(−1, 1)n.
As |mi| →1, arctanh(mi) →±∞while (Am + h)i remains bounded, so no boundary point of
[−1, 1]n can be a minimizer; hence FA,h attains a unique interior global minimum m∗∈(−1, 1)n
characterized by ∇FA,h(m∗) = arctanh(m∗) −(Am∗+ h) = 0, i.e., m∗= tanh(Am∗+ h).
(b) For the lower bound, let νm∗(σ) := Qn
i=1
1+σim∗
i
2
be the product distribution on {−1, +1}n
with mean m∗. By nonnegativity of KL divergence DKL(νm∗∥µJ,h) ≥0 and diag(J) = 0 (so
Eνm∗[σ⊤Jσ] = (m∗)⊤Jm∗),
ln Z(J, h) = Eνm∗
1
2σ⊤Jσ + ⟨h, σ⟩−ln νm∗(σ)

+ DKL(νm∗∥µJ,h) ≥−FJ,h(m∗).
For the upper bound, set ˜h := Am∗+ h = arctanh(m∗) and note the algebraic identity
1
2σ⊤Jσ + ⟨h, σ⟩= −1
2 tr(D) −1
2(m∗)⊤Am∗+ 1
2(σ −m∗)⊤A(σ −m∗) + ⟨˜h, σ⟩.
6


Using the Gaussian integral exp(1
2x⊤Ax) = EG∼N(0,A)[exp⟨G, x⟩] at x = σ −m∗and summing
over σ ∈{−1, +1}n gives
Z(J, h) = e−1
2 tr(D)−1
2 (m∗)⊤Am∗EG∼N(0,A)
"
exp
 
−⟨G, m∗⟩+
n
X
i=1
ln
 2 cosh(Gi + ˜hi)

!#
.
Because d2
dt2 ln(2 cosh t) = sech2 t ≤1, Taylor’s theorem yields ln(2 cosh(Gi+˜hi)) ≤ln(2 cosh ˜hi)+
Gi tanh(˜hi) + 1
2G2
i . Since tanh(˜hi) = m∗
i , the linear term ⟨G, tanh(˜h) −m∗⟩vanishes identically,
leaving
Z(J, h) ≤exp
 
−1
2 tr(D) −1
2(m∗)⊤Am∗+
n
X
i=1
ln(2 cosh ˜hi)
!
EG∼N(0,A)

exp
1
2∥G∥2
2

.
For 0 ≺A ≺In, the Gaussian expectation evaluates exactly to det(In −A)−1/2. Moreover, using
ln(2 cosh ˜hi) −m∗
i ˜hi = H2(1+m∗
i
2
) (since ˜hi = arctanh(m∗
i )) and ⟨˜h, m∗⟩= (m∗)⊤Am∗+ ⟨h, m∗⟩,
the prefactor exponent equals
−1
2 tr(D) + 1
2(m∗)⊤Am∗+ ⟨h, m∗⟩+
n
X
i=1
H2
1 + m∗
i
2

= −FJ,h(m∗) −1
2
n
X
i=1
di
 1 −(m∗
i )2
,
where we used (m∗)⊤Am∗−tr(D) = (m∗)⊤Jm∗−P
i di(1 −(m∗
i )2). Taking logarithms proves
(15). At h = 0, m∗= 0 solves m∗= tanh(Am∗) uniquely, FJ,0(0) = −n ln 2, and tr(D) = tr(A)
(since diag(J) = 0), yielding (16). Finally, expanding −ln(1 −λ) −λ = 1
2λ2 + O(|λ|3) and
using tr(A2) = tr(J2) + 2 tr(JD) + tr(D2) = tr(J2) + tr(D2) (as diag(J) = 0) gives the stated
second-order expansion; for any J ̸= 0 with diag(J) = 0, tr(J) = 0 implies λmin(J) < 0,
and if u ∈Rn is a unit eigenvector of J for λmin(J), then u⊤(J + D)u > 0 yields Pn
i=1 diu2
i >
−λmin(J) > 0, whence Cauchy–Schwarz and Pn
i=1 u4
i ≤(Pn
i=1 u2
i )2 = 1 give tr(D2) = Pn
i=1 d2
i ≥
(Pn
i=1 diu2
i )2/ Pn
i=1 u4
i > λmin(J)2.
5
Projective Stability Across Temperatures and Magnetization
Lipschitz Law
We finally prove joint coupling-and-field stability bounds valid at all temperatures (without
assuming ∆λ(J) < 1), together with a high-temperature magnetization Lipschitz law.
Theorem 5.1 (Hyperbolic Projective Stability and Magnetization Lipschitz Law). Let (J1, h1)
and (J2, h2) be two Ising specifications on {−1, +1}n with symmetric coupling matrices J1 = J⊤
1 ,
J2 = J⊤
2 satisfying diag(J1) = diag(J2) = 0, ∆J := J2 −J1, and ∆h := h2 −h1, inducing Gibbs
measures µ1 := µJ1,h1 and µ2 := µJ2,h2.
(a) Universal projective, TV, and Jeffreys bounds (all temperatures). Hilbert’s
projective distance satisfies
dH(µ1, µ2) ≤min



X
i̸=j
|∆Jij|, n
2 ∆λ(∆J)


+ 2∥∆h∥1.
(17)
Furthermore, the Total Variation and Jeffreys divergences obey the sharp nonlinear hyper-
bolic bounds
∥µ1 −µ2∥TV ≤tanh
dH(µ1, µ2)
4

,
DJ(µ1, µ2) ≤dH(µ1, µ2) tanh
dH(µ1, µ2)
4

.
(18)
7


(b) High-temperature magnetization Lipschitz law. At fixed J = J⊤admitting a diagonal
shift 0 ≺A := J + D ≺In, the mean magnetization map m(J, h) := EµJ,h[σ] satisfies
∥m(J, h2) −m(J, h1)∥2 ≤∥(In −A)−1∥op ∥h2 −h1∥2 ≤
1
1 −λmax(A)∥h2 −h1∥2,
(19)
and in particular ∥m(J, h2) −m(J, h1)∥2 ≤(1 −∆λ(J))−1∥h2 −h1∥2 whenever ∆λ(J) < 1.
Proof. (a) Directly from (1), ln(µ2(σ)/µ1(σ)) = 1
2σ⊤∆Jσ + ⟨∆h, σ⟩−ln(Z2/Z1). Taking the
oscillation over σ, τ ∈{−1, +1}n cancels the constant ln(Z2/Z1):
dH(µ1, µ2) ≤1
2 max
σ,τ
 σ⊤∆Jσ −τ ⊤∆Jτ

+ max
σ,τ ⟨∆h, σ −τ⟩.
The second term equals 2∥∆h∥1. For the first term, since |σiσj| = 1 and diag(∆J) = 0, we
have |σ⊤∆Jσ| ≤P
i̸=j |∆Jij|, giving 1
2(σ⊤∆Jσ −τ ⊤∆Jτ) ≤P
i̸=j |∆Jij|. Simultaneously, since
∥σ∥2
2 = ∥τ∥2
2 = n, the Rayleigh quotient gives σ⊤∆Jσ ≤nλmax(∆J) and τ ⊤∆Jτ ≥nλmin(∆J),
yielding 1
2(σ⊤∆Jσ −τ ⊤∆Jτ) ≤n
2 ∆λ(∆J). Combining both bounds proves (17).
For (18), let R := dH(µ1, µ2). If R = 0 then µ1 = µ2 and (18) is trivial. Assume R > 0, let
S+ := {σ : µ1(σ) ≥µ2(σ)} and S−:= {−1, +1}n \ S+, and set a := µ1(S+), b := µ2(S+), so
δ := ∥µ1 −µ2∥TV = a −b ∈(0, 1) and 0 < b < a < 1. Choosing σ+ ∈S+ with µ1(σ+)/µ2(σ+) ≥
a/b and σ−∈S−with µ1(σ−)/µ2(σ−) ≤(1 −a)/(1 −b) gives
eR ≥µ1(σ+)/µ2(σ+)
µ1(σ−)/µ2(σ−) ≥a(1 −b)
b(1 −a).
Writing s := a + b ∈(δ, 2 −δ) so a = (s + δ)/2 and b = (s −δ)/2, we have
a(1 −b)
b(1 −a) = (s + δ)(2 −s + δ)
(s −δ)(2 −s −δ) = (1 + δ)2 −(s −1)2
(1 −δ)2 −(s −1)2 ≥
1 + δ
1 −δ
2
,
since (1 + δ)2 > (1 −δ)2 and (s −1)2 ≥0 (equality at s = 1). Taking square roots and
solving for δ yields δ ≤eR/2−1
eR/2+1 = tanh(R/4). Finally, letting r(σ) := ln(µ1(σ)/µ2(σ)) and
c := 1
2(max r + min r) (so |r(σ) −c| ≤R/2 for all σ),
DJ(µ1, µ2) =
X
σ
 µ1(σ) −µ2(σ)
 r(σ) −c

≤R
2
X
σ
|µ1(σ) −µ2(σ)| = R ∥µ1 −µ2∥TV ≤R tanh
R
4

.
(b) Because ∇hm(J, h) = ∇2
h ln Z(J, h) = Σ(J, h), integrating along ht := (1 −t)h1 + th2 and
applying Theorem 2.2(b) (∥Σ(J, ht)∥op ≤∥(In −A)−1∥op = (1 −λmax(A))−1) gives
∥m(J, h2) −m(J, h1)∥2 =

Z 1
0
Σ(J, ht)(h2 −h1) dt

2
≤∥(In −A)−1∥op∥h2 −h1∥2,
proving (19). Letting D = (−λmin(J) + ε)In with ε →0+ yields the ∆λ(J) bound.
6
Computational Verification and Explicit Benchmarks
All four theorems were verified programmatically against exact 2n partition functions and
exact 2n × 2n symmetrized Glauber generators via a self-contained Python suite (ising geo.py,
verify all.py, and test ising geo.py; four automated unit tests passing in 0.43 s) across 240
deterministic spin-glass instances using NumPy default rng streams.
In every suite below, each raw coupling matrix is drawn by symmetrizing an i.i.d. Gaussian
matrix M via Jraw = 1
2(M + M⊤) with zeroed diagonal (diag(Jraw) = 0), then rescaled to a
target spectral span ∆λ(J).
8


Table 1: Exact quantitative verification on trial 0 of each dimension block n ∈{4, 5, 6, 7} (seed
202643, Section 6). Every exact covariance norm, Glauber spectral gap, and log-partition
function lies strictly inside the closed-form bounds of Theorems 2.2–4.1.
Model
∆λ(J)
∥Σ∥op
(1 −∆λ)−1
λ1(−LG)
1 −∆λ
−FJ,h(m∗)
ln Z
UB (15)
Ising n4
0.5368
1.0202
2.1587
0.7864
0.4632
3.2980
3.3653
3.7030
Ising n5
0.3593
1.0638
1.5607
0.8572
0.6407
3.6370
3.6631
3.7884
Ising n6
0.4947
1.1071
1.9790
0.8273
0.5053
4.6360
4.7066
5.1053
Ising n7
0.6308
1.2913
2.7082
0.7202
0.3692
5.2774
5.3604
5.8542
0.0
0.2
0.4
0.6
0.8
Spectral span Δλ(J) = λmax(J) −λmin(J)
0.0
0.2
0.4
0.6
0.8
1.0
Glauber spectral gap λ1(−LG)
(a) Universal Glauber Spectral-Gap Floor (Theorem 3.1)
Random frustrated spin glasses (n = 6)
Curie–Weiss ferromagnet (n = 6, h = 0)
Theorem 3.1 floor 1 −Δλ(J)
0.2
0.4
0.6
0.8
Spectral span Δλ(J)
5.4
5.6
5.8
6.0
6.2
6.4
6.6
6.8
Log-partition function ln Z(J, h)
(b) Non-Asymptotic Free-Energy Sandwich (n = 7)
Theorem 4.1 free-energy sandwich
Exact ln Z(J, h) (27 sum)
Shifted mean-field lower bound −J, h(m * )
Hubbard–Stratonovich upper bound
Figure 1: (a) Exact continuous-time Glauber spectral gaps λ1(−LG) for 40 random frustrated
n = 6 spin glasses (fresh seed 202642) and the n = 6 Curie–Weiss ferromagnet (h = 0) compared
with the universal Theorem 3.1 floor 1 −∆λ(J). (b) Exact 27 log-partition function ln Z(J, h)
vs. the two-sided shifted mean-field sandwich (15) as spectral span varies (standalone n = 7 spin
glass, fresh seed 202643).
 Theorem 2.2 suite (seed 202641, 60 models, 300 CGF checks): Across n ∈{4, 6, 8}
(20 spin glasses per n; Mij ∼N(0, 0.352), rescaled to ∆λ(J) ∼Unif(0.2, 0.85), h ∼
N(0, 0.62), uniform shift d = −λmin(J) + 0.05(1 −∆λ(J)), 5 tilt vectors w ∼N(0, 0.52)
and field shift ∆h ∼N(0, 0.42) per model), the anisotropic CGF bound (5), covariance
ceiling (6), and external-field KL/TV bounds (8) all held with 0.0 violation.
 Theorem 3.1 suite (seed 202642, 60 exact Glauber generators): Across n ∈{4, 5, 6}
(20 frustrated spin glasses each; Mij ∼N(0, 0.42), rescaled to ∆λ(J) ∼Unif(0.15, 0.90),
h ∼N(0, 0.72)), exact diagonalization of D1/2
µ (−LG)D−1/2
µ
verified λ1(−LG) ≥1 −∆λ(J)
with 0.0 violation (Figure 1(a)).
 Theorem 4.1 suite (seed 202643, 60 spin glasses): Looping over n ∈{4, 5, 6, 7} (15
instances each; Mij ∼N(0, 0.42), rescaled to ∆λ(J) ∼Unif(0.2, 0.85), h ∼N(0, 0.52),
uniform shift d = −λmin(J) + 0.02(1 −∆λ(J))), both the lower and upper bounds in (15)
held with 0.0 violation across all 60 instances (Table 1, Figure 1(b)).
 Theorem 5.1 suite (seed 202644, 60 Ising pairs): Across n ∈{4, 6, 8} (20 pairs each;
J1 from M1,ij ∼N(0, 0.352) rescaled to ∆λ(J1) ∼Unif(0.2, 0.8), perturbation ∆J zero-
diagonal symmetrized from M2,ij ∼N(0, 0.22), h1 ∼N(0, 0.52), ∆h ∼N(0, 0.32)), the
Hilbert projective bound (17), hyperbolic TV and Jeffreys bounds (18), and magnetization
Lipschitz law (19) held with 0.0 violation (Figure 2(b)).
9


−2.0
−1.5
−1.0
−0.5
0.0
0.5
1.0
1.5
2.0
Tilt parameter t
0
1
2
3
4
5
Log-MGF ln [et⟨w0, σ −σ⟩]
(a) Anisotropic Sub-Gaussian Concentration (Theorem 2.2)
Exact Ising CGF (σ2
exact = 0.914)
Anisotropic 1
2σ2
anisot2 (σ2
aniso = 2.121)
Isotropic 1
2σ2
isot2 (σ2
iso = 2.857)
0
1
2
3
4
5
6
Hilbert projective distance dH(μ1, μ2)
0.0
0.2
0.4
0.6
0.8
Total Variation ‖μ1 −μ2‖TV
(b) Hyperbolic Projective Stability (Theorem 5.1)
Random Ising pairs (J1, h1) →(J2, h2)
Sharp hyperbolic ceiling tanh(dH/4)
Figure 2: (a) Exact log-MGF ln E[et⟨w0,σ−Eσ⟩] along a unit direction ∥w0∥2 = 1 on a standalone
n = 7 spin glass (∆λ = 0.65, h ∼N(0, 0.52), shift d = −λmin(J) + 0.02(1 −0.65), fresh seed
202641) vs. the anisotropic Hubbard–Stratonovich ceiling 1
2w⊤(In −A)−1w and isotropic span
ceiling
1
2(1−∆λ)∥w∥2
2 (Theorem 2.2(a)). (b) Total Variation vs. Hilbert projective distance across
60 random n = 6 Ising pairs (fresh seed 202644) bounded by the sharp hyperbolic ceiling
tanh(dH/4) (Theorem 5.1(a)).
7
Discussion and Open Directions
The four theorems established above show that combining diagonal shift invariance A =
J + D ∈(0, In) with the Hubbard–Stratonovich channel Y = Aσ + ξ yields a unified, elementary
proof framework for sub-Gaussian concentration, Glauber spectral gaps, mean-field free-energy
sandwiches, and measure stability on arbitrary frustrated Ising spin systems. Three natural
directions remain open:
1. Optimal non-uniform diagonal shifts: Choosing a non-uniform diagonal matrix
D = diag(d1, . . . , dn) via semidefinite programming to minimize λmax(J + D) subject to
J + D ≻0 can strictly improve upon the uniform spectral span ∆λ(J) on heterogeneous-
degree graphs, tightening all four bounds simultaneously.
2. TAP Onsager correction in the free-energy upper bound: Replacing the global
quadratic ceiling ln cosh(Gi+˜hi) ≤ln cosh ˜hi+Gi tanh ˜hi+ 1
2G2
i by local curvature sech2(˜hi)
with controlled third-order remainder could tighten (15) toward the Thouless–Anderson–
Palmer (TAP) free energy in strong external fields.
3. Potts and multi-spin p-body extensions: Extending the Brascamp–Lieb tilted-CGF
proof of Theorem 2.2 and the eight-line Glauber gap proof of Theorem 3.1 to q-state Potts
models and p-spin tensor Hamiltonians is an appealing target.
Reproducibility and Data Availability
All analytical verifications, unit tests, and figure generation scripts are openly archived under
the MIT license (version v1.0.2) at:
https://github.com/lluiseriksson/ising-hubbard-spectral-geometry.
10


References
[1] H. J. Brascamp and E. H. Lieb, “On extensions of the Brunn–Minkowski and Pr´ekopa–Leindler
theorems, including inequalities for log concave functions, and with an application to the diffusion
equation,” Journal of Functional Analysis, vol. 22, no. 4, pp. 366–389, 1976.
[2] R. Bauerschmidt and T. Bodineau, “A very simple proof of the LSI for high temperature spin
systems,” Journal of Functional Analysis, vol. 276, no. 8, pp. 2582–2588, 2019.
[3] R. Eldan, F. Koehler, and O. Zeitouni, “A spectral condition for spectral gap: fast mixing in high-
temperature Ising models,” Probability Theory and Related Fields, vol. 182, no. 3–4, pp. 1035–1051,
2022.
[4] N. Anari, K. Liu, and S. Oveis Gharan, “Spectral independence in high-dimensional expanders and
applications to the hardcore model,” SIAM Journal on Computing, vol. 53, no. 6, pp. FOCS20-1–
FOCS20-37, 2024.
[5] R. L. Dobrushin, “The description of a random field by means of conditional probabilities and
conditions of its regularity,” Theory of Probability and Its Applications, vol. 13, no. 2, pp. 197–224,
1968.
[6] R. S. Ellis, Entropy, Large Deviations, and Statistical Mechanics. Springer, New York, 1985.
[7] M. J. Wainwright and M. I. Jordan, “Graphical models, exponential families, and variational
inference,” Foundations and Trends in Machine Learning, vol. 1, no. 1–2, pp. 1–305, 2008.
[8] M. M´ezard and A. Montanari, Information, Physics, and Computation. Oxford University Press,
2009.
[9] G. Birkhoff, “Extensions of Jentzsch’s theorem,” Transactions of the American Mathematical Society,
vol. 85, no. 1, pp. 219–227, 1957.
11
