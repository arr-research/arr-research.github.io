# All-kappa SUSY-Darboux/Barta SU(2) Staple Spectral Gaps, Exact All-N Wilson Center Metastability (N >= 5), Pure-Linear-Area chi^2-SDPI, and the Universal Single-Link W_1-Dobrushin Wall

ALL-κ SUSY–DARBOUX/BARTA SU(2) STAPLE SPECTRAL GAPS, EXACT ALL-N
WILSON CENTER METASTABILITY (N ≥5), PURE-LINEAR-AREA χ2-SDPI, AND
THE UNIVERSAL SINGLE-LINK W1-DOBRUSHIN WALL
LLUIS ERIKSSON
Abstract. Global logarithmic Sobolev inequalities (LSI) fail generically in weak-coupling compact lattice
Yang–Mills theory, raising the question of which functional inequalities survive uniformly in the inverse
coupling β and volume. We prove three unconditional theorems isolating the exact mechanisms that break
global LSI and single-link contraction, together with the linear-area and Poincaré replacements that bypass
them. First, using the exact radial conjugation of −∆S3 to −∂2
θ −1, a supersymmetric Darboux factorization
e
H0 = AA† = H1 + κ cos θ, and positive Barta witnesses, we prove that every single-link SU(2) staple
conditional law νκ(dU) ∝eκ cos θ dHaar in any dimension d ≥2 satisfies the all-κ spectral gap floor λ1(νκ) ≥
max( 3
2 , 1
4 κ) (and ≥1
4 κ+ 3
2 for κ ≥24), whereas an explicit antipodal Gaussian witness forces CLS(νκ) ≥2
3 −
O( log κ
κ
) (CLS/CP = Ω(κ)). For the fundamental single-plaquette Wilson potential V (U) = 1 −1
N Re Tr(U)
on SU(N), we establish a complete all-N phase trichotomy: unique local minimum for N ∈{2, 3}, degenerate
cubic monkey saddles ±iI4 for N = 4, and for every N ≥5 strict center local minima e2πik/NIN separated
from IN by the exact minimax barrier ∆VN = cos( 2π
N ) −N−2
N
cos(
π
N−2 ) > 0, forcing exponential blowup
of both CP and CLS even on a single plaquette. Second, on the adjoint SU(2) double-well, Z2-symmetry
and Kato’s modulus identity yield a Christoffel–Super-Poincaré inequality onto VZ2 = span{1, sgn(cos θ)}
(ΛVZ2 = 2, CV = 1) with linearly growing sector-orthogonal gap λop(V ⊥
Z2) ≥max( 3
2 , 1
2 β), an exact three-line
Schwinger–Dyson argument yields the sharp parity-flip gap 1−b1/2(β) ≥
3
4(β+2) , and at pure linear physical
area n = O(β) (without log β or Holley–Stroock factors) we certify a volume-uniform SU(2) down-up gap
(and all-N fundamental-channel contraction) γgap ≥
1
2 , prior-free SU(2) χ2-SDPI ηχ2(Tn,β) < 0.01243,
Birkhoff–Sinkhorn contraction τ(Tn,β) < 0.2023, and reverse-KL stability ≥0.8437.
Third, we derive
the sharp non-commutative SU(N) staple Bakry–Émery curvature lower bound (attained on 2 × 2 blocks
and on su(N) for N ≥4), prove that the single-link W1-Dobrushin row sum obeys P
e′∼e RW1
e,e′(γ) ≥
3I2(4(d−1)γ)/I1(4(d−1)γ) →3 > 1 in every dimension d ≥2 (breaking down at βDob(4) = x∗/6 ≈0.2408),
and prove a K-scale Law-of-Total-Variance Poincaré telescoping theorem requiring only conditional Poincaré
and linear gradient distortion. All 24 certified numerical entries are verified by a zero-float 140-digit interval
certifier (4/4 pytest) and a zero-axiom Lean 4.36.0 kernel.
1. Introduction
In four-dimensional lattice Yang–Mills theory with compact gauge group G = SU(N) and Wilson ac-
tion [9], naive applications of Bakry–Émery curvature [2], Holley–Stroock perturbation [7], or single-link
Dobrushin contraction [6] confront structural obstructions as the inverse coupling β grows. Understanding
precisely where each classical inequality breaks down—and which gauge-covariant functional inequalities sur-
vive uniformly in β and lattice volume—is essential for multiscale renormalization-group (RG) approaches
to the continuum mass gap [4].
This paper establishes three sharp, self-contained theorems that separate genuine obstructions from by-
passable artifacts across single-link conditionals, single-plaquette Wilson actions, adjoint PSU(2) sectors,
block-decimation kernels, and multiscale RG chains:
(1) Theorem 2.1 (SUSY–Darboux/Barta Staple Gaps, Antipodal LSI Separation, and All-
N Wilson Trichotomy): On SU(2) ∼= S3, the radial centrifugal term vanishes identically (c3 =
(3−1)(3−3)
4
= 0), allowing an exact supersymmetric Darboux factorization and explicit positive Barta
witnesses [3] that prove λ1(νκ) ≥max( 3
2, 1
4κ) for every κ ≥0 without any small-field cutoff. Yet even
on this single link, an antipodal Gaussian witness forces CLS(νκ) ≥2
3 −O( log κ
κ ), proving CLS/CP =
Ω(κ). Passing to SU(N), we uncover an exact single-plaquette phase trichotomy: N ∈{2, 3} has
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-07B3DXCRZ48VHA9G v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
a unique local minimum; N = 4 develops flat cubic monkey saddles at ±iI4; and every N ≥5
develops strict center local minima ζk
NIN (1 ≤k < N/4) guarded by the exact minimax barrier
∆VN = cos( 2π
N ) −N−2
N
cos(
π
N−2) > 0, forcing exponential blowup of both CP and CLS even on a
single plaquette.
(2) Theorem 3.1 (Christoffel–Super-Poincaré, Adjoint PSU(2) Parity-Flip Gap, and Pure-
Linear-Area χ2-SDPI / Birkhoff–Sinkhorn Contraction): On the adjoint SU(2) double-well
µadj
β (dU) ∝eβ cos2 θ dHaar, Z2-symmetry and Kato’s modulus identity yield a Christoffel–Super-
Poincaré bound against VZ2 = span{1, sgn(cos θ)} (Christoffel constant ΛVZ2 = 2, CV := ΛVZ2 −1 = 1,
independent of β) with a linearly growing sector-orthogonal gap λop(V ⊥
Z2) ≥max( 3
2, 1
2β) via exact
positive Barta witnesses (including a three-term witness with crossover β∗= 128
7 ), bypassing the
O(β3/2e−β) topological freezing of λ1. A three-line Schwinger–Dyson integration by parts yields
the sharp adjoint PSU(2) gap 1 −a1(β) ≥
2
β+2 and parity-flip gap 1 −b1/2(β) ≥
3
4(β+2).
For
n-plaquette convolutions Tn,β(U, V ) = w∗n
β (UV −1), pure linear physical area n = O(β)—with
zero log β factor and zero Holley–Stroock overhead—certifies a volume-independent SU(2) down-up
block-Gibbs gap (and all-N fundamental-channel contraction) γgap ≥1
2, prior-free SU(2) χ2-SDPI
ηχ2(Tn,β) < 0.01243, Birkhoff–Sinkhorn contraction [5] τ(Tn,β) < 0.2023, and two-sided reverse-KL
stability ≥0.8437.
(3) Theorem 4.1 (Sharp Non-Commutative Staple Curvature, Universal Single-Link W1-
Dobrushin Wall = 3, and K-Scale Law-of-Total-Variance Gap Preservation): On SU(N)
in any dimension d ≥2, we prove the sharp non-commutative Bakry–Émery staple curvature bound
Ric + Hess VSe ⪰[ N
2 +γ(σmin cos2 ˜θ
2 −σmax sin2 ˜θ
2)]g (exact equality attained on 2×2 blocks). Despite
this Θ(γ) single-link curvature inside Lüscher’s small-field tube [8], we prove that single-link W1-
Dobrushin contraction universally fails in weak coupling in every dimension d ≥2: P
e′∼e RW1
e,e′(γ) ≥
3I2(4(d −1)γ)/I1(4(d −1)γ) →3 > 1, breaking down at γDob(d) =
x∗
4(d−1) where I2(x∗)/I1(x∗) =
1
3 (x∗≈1.4445482, βDob(4) ≈0.2408).
Finally, we replace nonlinear global LSI telescoping by
a K-scale Law-of-Total-Variance Poincaré telescoping bound requiring only conditional Poincaré
inequalities and linear gradient distortion, controlled uniformly in K by the two-loop Basel product
Q(1 + g4
k) < e1/(bc0).
Throughout, G = SU(N) (N ≥2) carries the bi-invariant Hilbert–Schmidt Riemannian metric ⟨X, Y ⟩=
Tr(X†Y ) on su(N), for which RicG = N
2 g; for N = 2 this identifies SU(2) isometrically with the sphere
S3(
√
2) of radius
√
2 (geodesic angle θ ∈[0, π] via
1
2 Tr(U) = cos θ, metric ds2 = 2(dθ2 + sin2 θ dΩ2
S2),
∆Gf = 1
2(∂2
θ + 2 cot θ ∂θ + sin−2 θ ∆S2)f).
2. SUSY–Darboux/Barta Staple Gaps, Antipodal LSI Separation, and All-N Wilson
Center Metastability
Theorem 2.1 (All-κ SU(2) Staple Gap, Antipodal LSI Separation, and All-N Wilson Trichotomy). Equip
G = SU(N) (N ≥2) with ⟨X, Y ⟩= Tr(X†Y ) (RicG = N
2 g).
(a) (All-κ SU(2) single-link staple spectral gap.) For any SU(2) lattice configuration in any dimension
d ≥2, every single-link staple sum Se = P
p∋e Wp factors identically as Se = reVe with re =
√det Se ∈[0, 2(d −1)] and Ve ∈SU(2), so the conditional law of Ue is the S3 von Mises–Fisher
measure νκ(dU) = Z−1
κ eκ cos θ dHaar(U) (κ = 2γre ≥0, θ = arccos( 1
2 Tr(UV †
e ))). Its exact Dirichlet
spectral gap λ1(νκ) = CP(νκ)−1 obeys:
λ1(νκ) ≥3
2
(∀κ ≥0),
λ1(νκ) ≥1
4κ + 3
2
(∀κ ≥24),
λ1(νκ) ≥max
3
2, 1
4κ

(∀κ ≥0). (1)
(b) (Single-link antipodal LSI separation.) Even on a single SU(2) link, the smooth antipodal Gaussian
witness fκ(U) = exp(−κ
2 (π −θ)2) yields
CLS(νκ) ≥2
3 −O
log κ
κ

(κ →∞),
(2)
so CLS(νκ)/CP(νκ) = Ω(κ) →+∞globally, whereas on any geodesic cap Bθ0(Ve) (θ0 ∈(0, π/2))
Bakry–Émery gives CLS(νκ|Bθ0 ) ≤(1 + κ
2 cos θ0)−1 = O(κ−1).


BEYOND GLOBAL LSI IN LATTICE YANG–MILLS
3
(c) (Complete all-N single-plaquette Wilson phase trichotomy.) Consider the single-plaquette Wilson
potential V (U) = 1 −1
N Re Tr(U) on SU(N) with density µ1,N,γ(dU) ∝e−γNV (U) dHaar(U).
• For N ∈{2, 3}, IN is the unique local minimum; every nontrivial critical point has strictly
negative Hessian curvature (cos(2π/N) ∈{−1, −1
2}).
• For N = 4, I4 is the unique strict local minimum while ±iI4 are flat cubic monkey saddles
(∇V = 0, Hess V = 0).
• For every N ≥5, each center element ζk
NIN = e2πik/NIN (1 ≤k < N/4) is a strict local
minimum with Hess V (ζk
NIN) =
1
N cos( 2πk
N )g ≻0, separated from IN by the exact strictly
positive minimax barrier
∆VN := cos
2π
N

−N −2
N
cos

π
N −2

> 0
(∀N ≥5),
(3)
which moreover obeys the universal analytic lower bound ∆VN ≥2(N−π2)
N 2
> 0 for all N ≥10.
Consequently, for every N ≥5 and every γ ≥1, both CP(µ1,N,γ) and CLS(µ1,N,γ) blow up
exponentially in γ even on a single plaquette:
CLS(µ1,N,γ) ≥CP(µ1,N,γ) ≥cN γ−(N 2−1) eγN∆VN .
(4)
Proof. Part (a).
Since any real linear combination of SU(2) matrices is a scalar multiple of an SU(2)
matrix, Se = reVe with re = √det Se ≥0 and Ve ∈SU(2) (arbitrary if re = 0).
By left-invariance,
set Ve = I2. Decomposing L2(νκ) into S2 spherical harmonics of degree ℓ≥0 and applying the unitary
ground-state conjugation ψ(θ) = sin θ e
κ
2 cos θ u(θ) converts the reversible generator −Lκ = −∆G+ 1
2κ sin θ ∂θ
identically into 1
2Hℓon L2((0, π), dθ) with Dirichlet boundary conditions, where (by exact cancellation of
the S3 centrifugal constant c3 = (3−1)(3−3)
4
= 0)
Hℓ= −∂2
θ + ℓ(ℓ+ 1)
sin2 θ
+ κ2
4 sin2 θ −3
2κ cos θ −1.
Clearly Hℓ⪰H1 for all ℓ≥1. For the radial sector ℓ= 0, the ground state is ψ0,0(θ) = sin θ e
κ
2 cos θ and
H0 = A†A with A = ∂θ −cot θ + κ
2 sin θ. Its supersymmetric Darboux partner
eH0 := AA† = −∂2
θ +
2
sin2 θ + κ2
4 sin2 θ −1
2κ cos θ −1 = H1 + κ cos θ
is isospectral to H0 on ψ⊥
0,0, so 2λ1(νκ) = min{λmin(H1), λmin( eH0)}. For any strictly positive smooth trial
function Ψ on (0, π) vanishing at {0, π} with f/Ψ bounded, Barta’s identity [3] gives
R π
0 (|f ′|2 + W|f|2) dθ =
R π
0 Ψ2|(f/Ψ)′|2 dθ +
R π
0 |f|2 HΨ
Ψ dθ, hence λmin(H) ≥inf(0,π)
HΨ
Ψ .
For ψα(θ) = sin2 θ e
α
2 cos θ > 0, exact differentiation with x = cos θ ∈[−1, 1] yields
H1ψα
ψα
= 3 +
5
2α −3
2κ

x + κ2 −α2
4
(1 −x2),
eH0ψα
ψα
= 3 +
5
2α −1
2κ

x + κ2 −α2
4
(1 −x2).
Setting α = 3
5κ for H1 and α = 1
5κ for eH0 annihilates the linear term in x and gives 3 + 4
25κ2(1 −x2) ≥3
and 3 + 6
25κ2(1 −x2) ≥3, proving λ1(νκ) ≥3
2 for all κ ≥0.
For κ ≥24, take the positive two-term Barta witness Ψ(θ) = ψκ(θ)+eκ/4ψ0(θ). Then H1Ψ
Ψ
= w(x)Qκ(x)+
(1 −w(x))Q0(x) where w(x) = (1 + e
κ
2 ( 1
2 −x))−1 ∈(0, 1), Qκ(x) = 3 + κx, and Q0(x) = 3 −3
2κx + κ2
4 (1 −x2).
We check three subintervals of [−1, 1]:
• On x ∈[−1, 1
2], Qκ(x) ≥3 −κ and Q0(x) ≥3 −3
4κ +
3
16κ2. More directly, for x ≤1
2 we have
w(x) ≤
1
2; using
κ2
4 (1 −x2) −3
2κx ≥
3
16κ2 −3
4κ on [0, 1
2] and ≥0 on [−1, 0] while splitting at
x ∈[−1, 1
2] with Ψ1 = ψκ + eκ/4ψ0: at x ≤
1
2 −6
κ, w(x) ≤e−3, so (1 −w)Q0 + wQκ ≥(1 −
e−3)(3 +
3
16κ2 −3
4κ) + e−3(3 −κ) ≥3 + 1
2κ for all κ ≥24 (on x ≤0, w ≤e−κ/4 ≤e−6 and
Q0 ≥3 + 3
2κ|x| + κ2
4 (1 −x2), whose minimum on [−1, 0] occurs at x = −1 with Q0(−1) = 3 + 3
2κ,
giving (1 −e−6)(3 + 3
2κ) + e−6(3 −κ) > 3 + 1
2κ).
• On x ∈[ 1
2 −6
κ, 1
2], Qκ(x) ≥3 + 1
2κ −6 and Q0(x) ≥3 +
3
16κ2 −3
4κ, while w ≤1
2, so the convex
combination is ≥1
2(Qκ + Q0) ≥3 + 3
32κ2 −1
8κ −3 ≥3 + 1
2κ for κ ≥24 (in fact for κ ≥12).


4
LLUIS ERIKSSON
• On x ∈[ 1
2, 1 −6
κ], Qκ(x) ≥3 + 1
2κ and Q0(x) ≥3 −3
2κ + κ2
4 · 6
κ(2 −6
κ) = 3 + 3
2κ −9 ≥3 + 1
2κ for
κ ≥9, so both terms exceed 3 + 1
2κ.
• On x ∈[1−6
κ, 1], 1−w(x) ≤(1+e
κ
4 −3)−1 ≤e−3 (for κ ≥24), Qκ(x) ≥κ−3, and Q0(x) ≥3−3
2κ >
−3
2κ, so wQκ + (1 −w)Q0 ≥(1 −e−3)(κ −3) −3
2κe−3. At κ = 24 this equals 21(1 −e−3) −36e−3 ∈
[18.16213710, 18.16213711] > 15 = 3 + 24
2 , and its derivative in κ is 1 −5
2e−3 > 1
2, so it exceeds
3 + 1
2κ for all κ ≥24.
For eH0, we apply the single positive two-term witness eΨ(θ) = ψκ(θ) + eκ/4ψ−κ/5(θ) globally on all of (0, π)
(no gluing at x = 0). Then eH0 eΨ/eΨ = ˜w(x) eQκ(x) + (1 −˜w(x)) eQ−κ/5(x), with ˜w(x) = (1 + e
3κ
5 ( 5
12 −x))−1,
eQκ(x) = 3 + 2κx, and eQ−κ/5(x) = 3 −κx + 6
25κ2(1 −x2). For every κ ≥6:
• On [−1, 0], ˜w ≤(1 + eκ/4)−1, eQκ ≥3 −2κ, and concave eQ−κ/5 ≥min(3 + κ, 3 +
6
25κ2) = 3 + κ,
giving ≥3 + κ(1 −3 ˜w) > 1
2κ for κ ≥6 (since ˜w ≤(1 + e3/2)−1 < 1
5) and ≥3 + 1
2κ for κ ≥8 (since
˜w ≤(1 + e2)−1 < 1
8).
• On [0, 5
12], ˜w ≤1
2 and concave eQ−κ/5 ≥eQ−κ/5( 5
12) = 3 −5
12κ + 119
600κ2 ≥3 + 1
2κ; if eQκ ≥eQ−κ/5 both
exceed 3 + 1
2κ, otherwise the convex combination is ≥1
2( eQκ + eQ−κ/5) = 3 + 1
2κx + 3
25κ2(1 −x2) ≥
3 + 119
1200κ2 ≥3 + 1
2κ (as κ ≥6 > 600
119).
• On [ 5
12, 3
4], ˜w ≥1
2 and eQκ ≥3+ 5
6κ > 3+ 1
2κ; if eQ−κ/5 < eQκ then ≥1
2( eQκ+ eQ−κ/5) ≥3+ 5
24κ+ 21
400κ2 ≥
3 + 1
2κ (as κ ≥6 > 50
9 ).
• On [ 3
4, 1], ˜w ≥(1 + e−κ/5)−1 ≥(1 + e−6/5)−1 >
3
5, eQκ ≥3 + 3
2κ, and eQ−κ/5 ≥3 −κ, giving
≥3 + κ( 5
2 ˜w −1) > 3 + 1
2κ.
Thus λmin( eH0) ≥3 + 1
2κ for all κ ≥8 (and ≥1
2κ for all κ ≥6). Similarly, for H1 on κ ∈[6, 24] with
Ψ = ψκ + eκ/4ψ0: on [−1, 0], w ≤e−3/2 < 1
4 and concave Q0 ≥3 + 3
2κ give ≥3 + 7
8κ > 1
2κ; on [0, 1
2], w ≤1
2
and Qκ ≥3, Q0 ≥Q0( 1
2) ≥3 give ≥1
2(Qκ + Q0) ≥3 + 3
32κ2 −3
8κ = 1
2κ + 3
32(κ −14
3 )2 + 23
24 > 1
2κ; on [ 1
2, 3
4],
w ≥1
2 and Qκ ≥3 + 1
2κ give ≥min(Qκ, 1
2(Qκ + Q0)) ≥3 −
3
16κ +
7
128κ2 = 1
2κ +
7
128(κ −44
7 )2 + 47
56 > 1
2κ;
on [ 3
4, 1], w ≥(1 + e−κ/8)−1, Qκ ≥3 + 3
4κ, and Q0 ≥3 −3
2κ give wQκ + (1 −w)Q0 −1
2κ ≥3 + κ
4 (9w −8).
Setting s = κ/8 > 0, this is positive iff (2s + 3)es > 16s −3; using es ≥1 + s + s2
2 + s3
6 and y = s −1 ≥−1,
(2s + 3)(1 + s + s2
2 + s3
6 ) −(16s −3) = 1
3 + 11
6 y + 10y2 + 17
6 y3 + 1
3y4 ≥1
3 + 11
6 y + 43
6 y2 > 0 (discriminant
−223
36 < 0). Together with λ1(νκ) ≥3
2 ≥1
4κ on [0, 6], this proves (1).
Part (b). Near the antipode s = π −θ ≪1, the density is Z−1
κ
sin2 s e−κ cos s = Θ(κ3/2e−2κs2e
κ
2 s2+O(κs4)).
For fκ(s) = e−α
2 s2 with α > κ
2 , Gaussian integration gives Eνκ[f 2
κ] = Θ(κ3/2e−2κ(2α −κ)−3/2),
Entνκ(f 2
κ)
E[f 2κ]
= 2κ −O(log κ),
E(fκ, fκ)
E[f 2κ]
= E[α2s2f 2
κ]
2E[f 2κ]
=
3α2
2(2α −κ)
 1 + O(κ−1)

.
By the exact identity
α2
2α−κ −κ = (α−κ)2
2α−κ ≥0, the optimum α = κ yields CLS(νκ) ≥
Ent(f 2
κ)
2E(fκ,fκ) ≥2
3 −O( log κ
κ ).
On Bθ0(Ve), Ric + Hess(−κ cos θ) = (1 + κ
2 cos θ)g ≥(1 + κ
2 cos θ0)g.
Part (c). Every critical point of V (U) = 1 −1
N Re Tr(U) on SU(N) is conjugate to diag(eiθ1, . . . , eiθN )
with sin θ1 = · · · = sin θN and P
j θj ∈2πZ. Along X = iH ∈su(N) (H† = H, ⟨X, X⟩= Tr(H2)),
d2
dt2

t=0
V (UetX) =
1
N Re Tr(UH2) =
1
N
N
X
a,b=1
cos θa + cos θb
2
|Hab|2.
Thus at any center element ζk
NIN, Hess V (ζk
NIN) =
1
N cos( 2πk
N )g, which is negative definite for N ∈{2, 3},
vanishes identically for N = 4 at ±iI4 (where the cubic term ∓1
6N Tr(H3)̸ = 0 produces flat cubic monkey
saddles), and is strictly positive definite for every N ≥5 and 1 ≤k < N/4.
For N ≥5, set θ∗:=
π
N−2 ∈(0, π
3 ] and define the open conjugacy-invariant basin
BN :=
n
U ∈SU(N) : eigenangles θj ∈(−π, π −θ∗),
N
X
j=1
θj = 2π
o
.
Since 2π
N < π−
π
N−2 for all N ≥5, ζNIN ∈BN while IN /∈BN. We prove maxU∈∂BN
1
N Re Tr(U) = N−2
N
cos θ∗
in four lines via the tangent line LN(θ) := cos θ∗−(sin θ∗)(θ −θ∗). On [−π, π −θ∗], g(θ) = LN(θ) −cos θ


BEYOND GLOBAL LSI IN LATTICE YANG–MILLS
5
Table 1. Certified 140-digit outward-rounded brackets for Theorem 2.1 (Table 1). Rows
1–3 certify the SUSY–Darboux/Barta staple gap and antipodal LSI lower barrier; Rows 4–8
certify the exact all-N ≥5 single-plaquette center minimax barriers ∆VN = cos(2π/N) −
N−2
N
cos(π/(N −2)) and the universal N ≥10 analytic floor.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
All-κ SU(2) staple gap floor λ1(νκ)
≥3
2 (α = 3
5 κ, 1
5 κ Barta)
[1.50000000, 1.50000000]
2
2-term Barta boundary at κ = 24 (req. ≥15)
21(1 −e−3) −36e−3 > 15
[18.16213710, 18.16213711]
3
Antipodal single-link LSI barrier CLS(νκ)
≥2
3 −O( log κ
κ
) (α = κ)
[0.66666666, 0.66666667]
4
SU(5) center minimax barrier ∆V5
cos(2π/5) −3
5 cos(π/3)
[0.00901699, 0.00901700]
5
SU(6) center minimax barrier ∆V6
cos(π/3) −2
3 cos(π/4)
[0.02859547, 0.02859548]
6
SU(7) center minimax barrier ∆V7
cos(2π/7) −5
7 cos(π/5)
[0.04562052, 0.04562053]
7
SU(10) exact minimax barrier ∆V10
cos(π/5) −4
5 cos(π/8)
[0.06991336, 0.06991337]
8
Universal N ≥10 floor 2(N−π2)
N2
(N = 10)
(20 −2π2)/100 > 0
[0.00260791, 0.00260792]
satisfies g(θ∗) = 0 and g′(θ) = sin θ−sin θ∗, which is < 0 on [−π, θ∗) and > 0 on (θ∗, π−θ∗], so cos θ ≤LN(θ)
everywhere on [−π, π −θ∗].
• Face 1 (θN = π −θ∗, PN−1
j=1 θj = π + θ∗= (N −1)θ∗): PN
j=1 cos θj ≤−cos θ∗+ PN−1
j=1 LN(θj) =
−cos θ∗+ (N −1) cos θ∗= (N −2) cos θ∗, attained at θ1 = · · · = θN−1 = θ∗, θN = π −θ∗.
• Face 2 (θ1 = −π, PN
j=2 θj = 3π): PN
j=1 cos θj ≤−1+(N −1) cos θ∗−(2π−θ∗) sin θ∗< (N −2) cos θ∗.
Thus inf∂BN V −V (ζNIN) = cos( 2π
N ) −N−2
N
cos(
π
N−2) = ∆VN. Positivity for N ∈{5, 6, 7} is certified in
Table 1 (and in Lean 4); for N = 8, ∆V8 = 4
√
2−3
√
3
8
> 0 (since 32 > 27); for N = 9, π2 ∈(9, 10) yields
cos( 2π
9 ) ≥1 −2π2
81 > 61
81 > 3
4 while 7
9 cos( π
7 ) < 7
9(1 −9
98 +
100
57624) < 637
900 < 3
4; and for all N ≥10, cos( 2π
N ) ≥
1−2π2
N 2 and cos(
π
N−2) ≤1 give ∆VN ≥2(N−π2)
N 2
> 0. For γ ≥1, let ϕ be a smooth cutoff supported in BN equal
to 1 outside an inner collar of width c0γ−1 along ∂BN (where |∇ϕ| = O(γ), collar volume is O(γ−1), and V ≥
V (ζNIN)+∆VN −O(γ−1)). Since V (ζNIN) > V (IN) = 0, Laplace integration near IN gives µ1,N,γ(BN) ≤1
2
for large γ (and bounded away from 1 for all γ ≥1), while Laplace integration over a radius-γ−1/2 ball around
ζNIN gives Var(ϕ) ≥c1Z−1
1,N,γγ−(N 2−1)/2e−γNV (ζNIN) and E(ϕ, ϕ) ≤c2Z−1
1,N,γγ e−γN(V (ζNIN)+∆VN). The
normalizing factors Z−1
1,N,γ = Θ(γ(N 2−1)/2) cancel identically in the Rayleigh quotient, yielding CP(µ1,N,γ) ≥
cNγ−(N 2+1)/2eγN∆VN ≥cNγ−(N 2−1)eγN∆VN for all γ ≥1, proving (4).
□
3. Christoffel–Super-Poincaré, Adjoint PSU(2) Parity-Flip Gaps, and Pure-Linear-Area
χ2-SDPI
Theorem 3.1 (Christoffel–Super-Poincaré and Linear-Area χ2-SDPI).
(a) (Christoffel–Super-Poincaré bypass of adjoint SU(2) topological freezing.) For any reversible prob-
ability measure µ with self-adjoint generator −Lµ, Dirichlet form Eµ, and any finite-dimensional
−Lµ-invariant subspace V ∋1 with orthonormal basis {ea}M−1
a=0
and Christoffel ceiling ΛV :=
sup PM−1
a=0 |ea|2 (CV := ΛV −1), every f ∈H1(µ) (with ¯f := Eµf) obeys
Eµ(f, f) ≥λop(V ⊥)
 Varµ(f) −(ΛV −1)∥f −¯f∥2
L1(µ)

+,
(5)
where λop(V ⊥) := inf{Eµ(g, g)/∥g∥2
L2 : 0̸ = g ∈V ⊥∩H1(µ)}.
For the adjoint SU(2) plaquette
measure µadj
β (dU) ∝eβ cos2 θ dHaar(U) and the Z2-sector subspace VZ2 = span{1, sgn(cos θ)} (for
which ΛVZ2 = 2, CV = 1, independent of β; note sgn(cos θ) /∈H1), Z2-symmetry and Kato’s modulus
identity yield the same inequality (5) with ΛVZ2 −1 = 1, while the sector-orthogonal gap grows linearly:
λop(V ⊥
Z2) ≥max
3
2, 1
2β

(∀β ≥0),
(6)
bypassing the exponentially collapsing global gap λ1(µadj
β ) ≤Cβ3/2e−β.


6
LLUIS ERIKSSON
(b) (Exact three-line adjoint PSU(2) Schwinger–Dyson and parity-flip gaps.)
For the adjoint weight
wadj
β (U) = Z−1
β e
β
4 (Tr U)2 with character ratio a1(β) = 1
3Ewadj
β [χ1] (χ1 = 4 cos2 θ −1) and parity bias
b1/2(β) := Ewadj
β [| cos θ|], for every β > 0:
1 −a1(β) ≥
2
β + 2,
1 −b1/2(β) ≥3
8
 1 −a1(β)

≥
3
4(β + 2),
(7)
both asymptotically sharp to leading order ( 2
β and
3
4β as β →∞).
(c) (Pure linear physical-area volume-uniform down-up gap, prior-free χ2-SDPI, Birkhoff–Sinkhorn, and
reverse-KL stability.) Let Tn,β(U, V ) = w∗n
β (UV −1) be the n-plaquette convolution kernel on SU(N)
(wβ(U) ∝e
β
N Re Tr U, cfund(β) = 1
N Ewβ[Re Tr U]), and define the decoupled M-block down-up operator
P (n)
DU := (T ⊗M
n,β )(T ⊗M
n,β )∗on L2(Haar⊗M).
• Volume-uniform down-up gap (SU(2)) and all-N fundamental-channel bound: For every N ≥2
and β > 0, Schwinger–Dyson yields cfund(β) ≤
2β
2β+N 2−1 ≤
2N 2β
2N 2β+N 2−1. On SU(2), all nontrivial
character ratios satisfy cd(β) = Id(β)/I1(β) ≤c2(β) = cfund(β), so by product-prior χ2-SDPI
tensorization ηχ2(Haar⊗M, T ⊗M
n,β ) = cfund(β)2n and for every M ≥1,
γgap
 P (n)
DU

= 1 −cfund(β)2n ≥1 −

2β
2β + N 2 −1
2n
≥1 −

2N 2β
2N 2β + N 2 −1
2n
(8)
(for N ≥3, the same lower bounds hold for the fundamental-channel contraction 1−cfund(β)2n,
and for γgap(P (n)
DU) whenever maxλ̸=triv |cλ(β)| = cfund(β)), achieving ≥1
2 uniformly in (M, β)
at pure linear area n = ⌈
N 2
N 2−1β + 1⌉(zero log β, zero Holley–Stroock factor).
• Prior-free global χ2-SDPI, Birkhoff–Sinkhorn, and reverse-KL contraction on SU(2): At pure
linear physical area n ≥⌈10 max(β, 1
2)⌉, uniformly for all β > 0 and every input distribution q
on SU(2):
∥w∗n
β −1∥∞≤0.20220399 < 1
4,
∥w∗n
β −1∥2
L2 ≤0.00991603,
ηχ2(Tn,β) ≤0.01242927 < 1
50,
(9)
the gauge-invariant Birkhoff–Sinkhorn Hilbert contraction obeys τ(Tn,β) ≤∥w∗n
β
−1∥∞< 1
4,
and for every ρ, D(Haar∥ρTn,β)
D(ρTn,β∥Haar) ∈[γ( 5
3), γ( 5
3)−1] ⊂[0.84370944, 1.1852422].
Proof. Part (a). When V ∋e0 ≡1 is −Lµ-invariant, writing h = f −¯f = PV h + PV ⊥h gives ⟨h, e0⟩= 0,
Eµ(PV h, PV ⊥h) = 0, and ∥PV h∥2
L2 = PM−1
a=1 |⟨h, ea⟩|2 ≤∥h∥2
L1∥PM−1
a=1 |ea|2∥∞= (ΛV −1)∥h∥2
L1. Hence
Eµ(f, f) = Eµ(PV h, PV h)+Eµ(PV ⊥h, PV ⊥h) ≥λop(V ⊥)∥PV ⊥h∥2
L2 = λop(V ⊥)(Varµ(f)−∥PV h∥2
L2)+, proving
(5).
For µadj
β
and VZ2 = span{1, sgn(cos θ)} (ΛVZ2 = 2, CV = 1), where sgn(cos θ) /∈H1, we bypass V -
invariance via the Z2-involution θ 7→π −θ: decompose h = f −¯f = h+ + h−into Z2-even and Z2-odd parts
(h± ∈H1). By Z2-invariance of µadj
β
and ∆G, E(h, h) = E(h+, h+)+E(h−, h−) and ∥h∥2
L2 = ∥h+∥2
L2+∥h−∥2
L2.
Since h+ is even and mean-zero, h+ ∈V ⊥
Z2 ∩H1, so E(h+, h+) ≥λop(V ⊥
Z2)∥h+∥2
L2. For the odd part h−,
|h−| ∈H1 is even and obeys Kato’s modulus identity E(|h−|, |h−|) = E(h−, h−) (since |∇|h−|| = |∇h−|
a.e.). Thus g := |h−| −E|h−| ∈V ⊥
Z2 ∩H1 satisfies E(h−, h−) = E(g, g) ≥λop(V ⊥
Z2)(∥h−∥2
L2 −(E|h−|)2).
Finally, E|h−| ≤
1
2(E|h(θ)| + E|h(π −θ)|) = ∥h∥L1, so summing even and odd parts yields E(f, f) ≥
λop(V ⊥
Z2)(Var(f) −∥f −¯f∥2
L1)+, proving (5) for VZ2 with ΛVZ2 −1 = 1.
Under ground-state conjugation ψ = sin θ e
β
2 cos2 θ v, −Ladj
β
becomes 1
2Hadj
ℓ
on (0, π) with Hadj
ℓ
= −∂2
θ +
ℓ(ℓ+1)
sin2 θ + β2 cos2 θ sin2 θ + β(1 −4 cos2 θ) −1. Functions in V ⊥
Z2 ∩H1 split into ℓ≥1 (governed by Hadj
1
) and
ℓ= 0 radial functions orthogonal to 1 and sgn(cos θ). Separating ℓ= 0 into even (Neumann BC at π
2 ) and
odd (Dirichlet BC at π
2 ) components on (0, π
2 )—both orthogonal to the ground state ψ0(θ) = sin θ e
β
2 cos2 θ
on (0, π
2 )—Dirichlet dominates Neumann, so both are bounded below by the Neumann-at- π
2 gap of Hadj
0
=
A†
adjAadj on (0, π
2 ), where Aadj = ∂θ −cot θ + β sin θ cos θ. Since ψ′
0( π
2 ) = 0, Aadj maps Neumann functions


BEYOND GLOBAL LSI IN LATTICE YANG–MILLS
7
at π
2 to Dirichlet functions at π
2 , so Hadj
0
|ψ⊥
0 is isospectral to the Darboux partner
eHadj
0
= AadjA†
adj = −∂2
θ +
2
sin2 θ + β2 cos2 θ sin2 θ −β −1
on L2((0, π
2 ), dθ) with Dirichlet BCs at {0, π
2 }. Setting u = cos2 θ ∈[0, 1] and p = u(1 −u) ∈[0, 1
4]:
• Lower bound Hadj
1
≥max(3, β): For ψa(θ) = sin2 θ eau, direct differentiation yields Hadj
1
ψa/ψa =
3 + 2a(6u −1) + β(1 −4u) + (β2 −4a2)p. Setting a = β
3 cancels u linearly and gives 3 + β
3 + 5
9β2p ≥
3+ β
3 ≥max(3, β) for all β ∈[0, 9
2]. For β ≥9
2, apply the two-term witness Ψ1 = ψβ/2 +eβ/4ψ0; then
(Hadj
1
−β)Ψ1/(sin2 θ e
β
2 u) = G1(β, u) := (3 + β(2u −1)) + e
β
2 ( 1
2 −u)(3 −4βu + β2p). On u ∈[ 1
2, 1],
setting z = β(u −1
2) ≥0 and using β2
4 −2β ≥−4 yields G1 ≥(3 + 2z) −e−z/2(1 + 4z + z2) > 0
for all z ≥0 because (3 + 2z)(1 + z
2 + z2
8 + z3
48) −(1 + 4z + z2) = 2 −z
2 + 3
8z2 +
5
16z3 +
1
24z4 > 0.
On u ∈[0, 1
2], set z = β( 1
2 −u) ∈[0, β
2 ] and note 3 −4βu + β2p = 3 + ( β
2 −z)( β
2 + z −4). For
β ≥6: if z ∈[0, 3
2], both 3 −2z ≥0 and 3 −4βu + β2p ≥min(3, 1
4(β −2)(β −6)) ≥0; if z ∈[ 3
2, β
2 ],
β
2 + z −4 ≥1
2 > 0, so G1 ≥(3 −2z) + 3ez/2 ≥6 −z
2 + 3
8z2 > 0. For β ∈[ 9
2, 6] (z ∈[0, 3]): if
z ∈[0, 1
2], 3 −2z ≥2 and ez/2(−1 + 4z −z2) ≥−e1/4 > −2; if z ∈[ 1
2, 3], −1 + 4z −z2 > 0 and
G1 ≥(3 −2z) + (1 + z
2 + z2
8 )(−1 + 4z −z2) = 1
8(16 + 12z + 7z2 −z4) ≥1
8(16 + 2z(6 −z)) > 2 > 0.
• Lower bound eHadj
0
≥max(3, β): For β ∈[0, 3], χ0(θ) = sin2 θ cos θ gives eHadj
0
χ0/χ0 = 8 −β + β2p ≥
5 > 3. For all β ≥0, the single-term positive Barta witness χquad(θ) = sin2 θ cos θ e−β
3 p vanishes at
{0, π
2 } and satisfies the exact polynomial identity
eHadj
0
χquad
χquad
−β = 8 + 4
3βu −40
3 βp + p(5 + 16p)
9
β2.
This quadratic in β is strictly positive on all u ∈[0, 1]: (i) on u ∈[0, 2
7], u ≥p and p ≤10
49 give
β-discriminant ≤16p
9 (49p −10) ≤0; (ii) on u ∈[ 2
7, 4
11], 1 −u ≤5
7
=⇒u ≥7
5p and p ≤
28
121 give
discriminant ≤
p
225(16784p −4000) < 0; (iii) on u ∈[ 4
11, 1], 1 −u ≤
7
11
=⇒u ≥11
7 p and p ≤1
4
give discriminant ≤
p
441(30608p −7840) < 0. (At large coupling β ≥β∗:=
128
7 , the three-term
witness χ(θ) = sin2 θ cos θ (e
β
2 u + e
3
8 β + e
7
16 β−β
2 u) independently mixes Qt,+(u) = 8 −4β + 8βu,
Qt,0(u) = 8−β +β2p [≥8+β on [ 1
8, 3
4] via
7
64β2
∗= 2β∗, Table 2 Row 2], and Qt,−(u) = 8+2β −8βu,
with all off-interval exponential leakages controlled by maxz≥0 8ze−z/2 = 16/e and AM–GM.)
Combining both sectors gives λop(V ⊥
Z2) = 1
2 min{λmin(Hadj
1
), λmin( eHadj
0
)} ≥max( 3
2, 1
2β) for all β ≥0.
Part (b). On SU(2) with ∆G = 1
2(∂2
θ +2 cot θ ∂θ), direct differentiation yields −∆G(cos2 θ) = 4 cos2 θ−1 =
χ1 and |∇(cos2 θ)|2 = 2 cos2 θ sin2 θ ≤2(1 −cos2 θ). Integration by parts against wadj
β
∝eβ cos2 θ gives
3a1(β) = E[χ1] = β E

|∇(cos2 θ)|2
≤2β E[1 −cos2 θ] = 3
2β
 1 −a1(β)

,
whence 1 −a1(β) ≥
2
β+2. Next, 1 −| cos θ| = 1−cos2 θ
1+| cos θ| ≥1−cos2 θ
2
, so taking expectations gives 1 −b1/2(β) ≥
1
2E[1 −cos2 θ] = 3
8(1 −a1(β)) ≥
3
4(β+2).
Part (c). On SU(N) with Hilbert–Schmidt metric ⟨X, Y ⟩= Tr(X†Y ), an orthonormal basis {Ta} of
su(N) obeys P
a T 2
a = −N 2−1
N
IN, so −∆G Re Tr(U) = N 2−1
N
Re Tr(U) and |∇Re Tr(U)|2 = PN
j=1 sin2 θj −
(Im Tr U)2
N
≤N −(Re Tr U)2
N
. Integration by parts against wβ(U) ∝e
β
N Re Tr U gives (N 2 −1)cfund ≤β(1 −
c2
fund) ≤2β(1 −cfund), hence cfund(β) ≤
2β
2β+N 2−1 ≤
2N 2β
2N 2β+N 2−1. Peter–Weyl diagonalizes Tn,β with eigen-
values cλ(β)n (ctriv = 1). On SU(2) (wβ(U) ∝e
β
2 Re Tr U = eβ cos θ), the d-dimensional irrep eigenvalue is
cd(β) =
1
dEwβ[ sin(dθ)
sin θ ] = Id(β)
I1(β) (d ≥1), which is strictly decreasing in d, so ηχ2(Haar, Tn,β) = c2(β)2n =
cfund(β)2n; product-prior tensorization to Haar⊗M yields (8).
For prior-free contraction on SU(2), Amos’s Bessel-ratio bound [1] gives Ik+1(β)/Ik(β) ≤
β
k+√
k2+β2 =
exp(−arcsinh(k/β)).
Since x 7→arcsinh(x)/x decreases on (0, ∞), whenever n ≥10 max(β, 1
2) we have
n arcsinh(1/β) ≥5 arcsinh(2) > 7.21 > 3 and n arcsinh(d/β) ≥5 arcsinh(4) > 10.47 > 5 for every d ≥2
(checking β ≥
1
2 via 10β arcsinh(k/β) ≥5 arcsinh(2k), and β ≤
1
2 via 5 arcsinh(k/β) ≥5 arcsinh(2k)).


8
LLUIS ERIKSSON
Table 2. Certified 140-digit outward-rounded brackets for Theorem 3.1 (Table 2). Witness
parameters: Row 3 uses β = 10; Row 4 uses SU(2), β = 6, n = ⌈4
3β + 1⌉= 9 (valid for all
volumes M ≥1); Rows 5–8 use n = ⌈10 max(β, 1
2)⌉and MRK = 5
3 (from ε < 1
4).
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Adjoint SU(2) Z2 Christoffel constant ΛVZ2
2 (CV = 1, all β ≥0)
[2.00000000, 2.00000000]
2
Adjoint 3-term Barta crossover threshold β∗
128/7 ( 7
64 β2
∗= 2β∗)
[18.28571428, 18.28571429]
3
Adjoint PSU(2) parity-flip gap at β = 10
3
4(β+2) =
1
16
[0.06250000, 0.06250000]
4
SU(2) linear-area down-up gap (β = 6, n = 9)
1 −(16/17)18 > 1
2 (all M)
[0.66420122, 0.66420123]
5
Linear-area (n = 10β) ∥w∗n −1∥∞& τ(T)
e−3(4 −3e−5 + e−10)/(1 −e−5)3
[0.20220398, 0.20220399]
6
Linear-area (n = 10β) ∥w∗n −1∥2
L2
e−6(4 −3e−10 + e−20)/(1 −e−10)3
[0.00991602, 0.00991603]
7
Prior-free global χ2-SDPI ηχ2(Tn,β)
≤∥w∗n −1∥2
2/(1 −∥w∗n −1∥∞)
[0.01242926, 0.01242927]
8
Reverse-KL stability floor γ(5/3) (ε < 1
4 )
2/3−ln(5/3)
(5/3) ln(5/3)−2/3
[0.84370944, 0.84370945]
Thus c2(β)n ≤e−3 and cd+1(β)n/cd(β)n ≤e−5 for all d ≥2, hence cd(β)n ≤e−3−5(d−2).
Applying
P∞
k=0(k + 2)2rk = 4−3r+r2
(1−r)3
at r = e−5 and r = e−10 certifies
∥w∗n
β −1∥∞≤
∞
X
d=2
d2cd(β)n ≤e−3(4 −3e−5 + e−10)
(1 −e−5)3
≤0.20220399 < 1
4,
and ∥w∗n
β
−1∥2
L2 = P∞
d=2 d2cd(β)2n ≤e−6(4−3e−10+e−20)
(1−e−10)3
≤0.00991603. Set ε := ∥w∗n
β
−1∥∞< 1
4. For
any probability densities p, q on SU(2), Cauchy–Schwarz yields ∥p −q∥2
L1 = (
R |p−q|
√q
√q dHaar)2 ≤χ2(p∥q).
Since
R
(p −q) dHaar = 0, we have (p −q)Tn,β = (p −q) ∗(w∗n
β −1), so Young’s convolution inequality gives
∥(p −q)Tn,β∥2
L2 ≤∥p −q∥2
L1∥w∗n
β −1∥2
L2 ≤∥w∗n
β −1∥2
L2 χ2(p∥q). Using qTn,β ≥1 −ε pointwise yields
χ2(pTn,β∥qTn,β) =
Z ((p −q)Tn,β)2
qTn,β
dHaar ≤
∥w∗n
β −1∥2
L2
1 −ε
χ2(p∥q),
certifying ηχ2(Tn,β) ≤
∥w∗n
β −1∥2
L2
1−ε
≤0.01242927 <
1
50. Since 1 −ε ≤w∗n
β
≤1 + ε, Birkhoff’s projective
contraction [5] gives τ(Tn,β) ≤tanh( 1
2 log 1+ε
1−ε) = ε < 1
4. Each output density ρ′ = ρTn,β satisfies 1 −ε ≤
ρ′ ≤1 + ε (ratio < 5
3), so γ( 5
3) =
2/3−ln(5/3)
(5/3) ln(5/3)−2/3 ∈[0.84370944, 0.84370945].
□
4. Sharp Staple Curvature, the Universal W1-Dobrushin Wall = 3, and K-Scale LTV
Telescoping
Theorem 4.1 (Staple Curvature, W1-Dobrushin Wall, and LTV Telescoping).
(a) (Sharp non-commutative SU(N) staple Bakry–Émery curvature.) Let Se = P2(d−1)
j=1
Wj ∈MN(C)
(N ≥2, d ≥2) have polar decomposition Se = RePe, with Re ∈U(N), Pe ⪰0 having singular values
between σmin(Se) and σmax(Se), and center U∗= e−iϕ/NRe ∈SU(N) (ϕ = arg det Re ∈(−π, π]).
Whenever U = U∗eY with Y ∈su(N), ∥Y ∥op ≤θ0, and ˜θ := θ0 + |ϕ|/N <
π
2 , the potential
VSe(U) = −γ Re Tr(US†
e) obeys the sharp bound
RicSU(N) + Hess VSe(U) ⪰
 N
2 + γ(σmin cos2 ˜θ
2 −σmax sin2 ˜θ
2)

g,
(10)
where σmin = σmin(Se) and σmax = σmax(Se).
Writing W := e−iϕ/NeY , the Rayleigh-quotient
bound λmin(Resym(WPe)) ≥σmin cos2 ˜θ
2 −σmax sin2 ˜θ
2 is attained with exact equality on 2 × 2 blocks
P = diag(σmax, σmin), and the full su(N) Hessian bound (10) is attained for every N ≥4 on block
pairs P ⊕P.
(b) (Exact universal single-link W1-Dobrushin wall = 3 for all d ≥2.) For d-dimensional SU(2) Wil-
son lattice gauge theory at coupling γ > 0 (β = 2γ), the single-link Wasserstein-W1 Dobrushin
interdependence matrix RW1
e,e′(γ) at the aligned background U ≡I satisfies
X
e′∼e
RW1
e,e′(γ) ≥6(d −1) ·
1
2(d −1) · I2
 4(d −1)γ

I1
 4(d −1)γ
 = 3 I2
 4(d −1)γ

I1
 4(d −1)γ

γ→∞
−−−−→3 > 1.
(11)


BEYOND GLOBAL LSI IN LATTICE YANG–MILLS
9
Consequently, single-link W1-Dobrushin contraction fails for every γ ≥γDob(d) :=
x∗
4(d−1), where
x∗∈[1.44454819, 1.44454820] uniquely solves I2(x∗)/I1(x∗) =
1
3 (in d = 4, γDob(4) ≈0.12038,
βDob(4) = 2γDob(4) ≈0.24076).
(c) (K-scale Law-of-Total-Variance Poincaré telescoping.) Let µ0
P0
−→µ1
P1
−→· · ·
PK−1
−−−−→µK be a K-scale
RG chain on scales ak = Lka0 (L > 1, aK = Λ−1
YM) whose conditional fluctuation laws satisfy only
a Poincaré inequality CP(µϕ
k) ≤cUVa2
k with linear gradient distortion Γk+1(Pkf) ≤κP
k Pk(Γk(f))
(κP
k ≥1) and terminal IR bound CP(µK) ≤cIRa2
K. Then
CP(µ0) ≤a2
K


K−1
Y
j=0
κP
j



cIR +
cUV
L2 −1

.
(12)
In particular, if κP
j ≤1 + g4
j with g2
j = (b(K −j + c0))−1 (b, c0 > 0), then QK−1
j=0 κP
j < exp(
1
b2c0 )
uniformly in the UV cutoff K.
Proof. Part (a). Writing U = U∗eY = ReW with W = e−iϕ/NeY ∈U(N), every eigenvalue eiωr of W obeys
|ωr| ≤˜θ < π
2 . Along a unit tangent vector X = iH ∈su(N) (H† = H, Tr H2 = 1), the Riemannian Hessian
of VSe(U) = −γ Re Tr(WPe) is
Hess VSe(U)[X, X] = γ Re Tr

H2 WPe + PeW †
2

= γ Tr
 H2 Resym(WPe)

.
Decompose W = cos(Ω) + i sin(Ω) with Hermitian Ω(∥Ω∥op ≤˜θ). For any unit vector v ∈CN, let u = W †v
and note that Re⟨v, WPev⟩= Re⟨u, Pev⟩. By the parallelogram identity applied to a± = 1
2(v ± u), since
∥a+∥2 + ∥a−∥2 = 1 and ∥a−∥2 = 1
4∥v −W †v∥2 = ⟨v, sin2(Ω/2)v⟩≤sin2(˜θ/2),
Re⟨u, Pev⟩= ⟨a+, Pea+⟩−⟨a−, Pea−⟩≥σmin(Se)∥a+∥2 −σmax(Se)∥a−∥2
≥σmin(Se) cos2
 ˜θ
2
!
−σmax(Se) sin2
 ˜θ
2
!
.
Adding RicSU(N) = N
2 g proves (10). Exact attainment of λmin(Resym(WPe)) occurs on 2 × 2 blocks P =
diag(a, b) (a ≥b > 0) with W = exp(i˜θσy) and v = (t, 1)⊤/
√
1 + t2 at t = tan(˜θ/2): ⟨v, Resym(WP)v⟩=
b−at2
1+t2 = b cos2(
˜θ
2) −a sin2(
˜θ
2) (e.g., a = 10, b = 3, t = 1
2 yields 3−10/4
5/4
= 2
5); for N ≥4, taking two copies
P ⊕P with W ⊕W and the traceless unit Hermitian H =
1
√
2(vv† ⊕(−vv†)) attains (10) with exact equality
on su(N).
Part (b). Every link e on Zd belongs to 2(d −1) plaquettes, each containing 3 other links e′̸ = e, giving
6(d −1) adjacent links e′ ∼e. At the aligned background U ≡I, Se = 2(d −1)I2, so κ = 2γ · 2(d −1) =
4(d −1)γ.
Perturbing a single neighbor Ue′ = exp(εX) (X ∈su(2), ∥X∥HS = 1, geodesic distance ε)
shifts Se by ±εX + O(ε2), translating the staple center Ve by geodesic distance δs =
ε
2(d−1) + O(ε2) along
±X.
The smooth test function φ(U) := Re Tr((U −I2)X†) obeys |⟨∇φ(U), Y ⟩| = | Re Tr(UY X†)| ≤
∥UY ∥HS∥X∥HS = ∥Y ∥HS, so φ is globally 1-Lipschitz with respect to the Hilbert–Schmidt geodesic met-
ric dG.
Using X†X =
1
2I2 on SU(2), the exact linear response against U = Ve(ε)U0 (U0 ∼νκ(I2)) is
d
dε

0E[φ(Ve(ε)U0)] = ±
1
2(d−1)Eνκ[Re Tr(XU0X†)] = ±
1
2(d−1)Eνκ[cos θ] = ±
1
2(d−1)
I2(κ)
I1(κ).
By Kantorovich–
Rubinstein duality, each of the 6(d −1) neighbors contributes RW1
e,e′(γ) ≥
1
2(d−1)
I2(4(d−1)γ)
I1(4(d−1)γ), summing to (11).
Since x 7→I2(x)/I1(x) is strictly increasing from 0 to 1 on (0, ∞), 3I2(x)/I1(x) ≥1 for all x ≥x∗, where
x∗∈[1.44454819, 1.44454820] is the unique root of I2(x∗)/I1(x∗) = 1
3.
Part (c). Iterating the Law of Total Variance Varµk(f) = Eµk+1[Varµϕ
k(f)] + Varµk+1(Pkf) together with
CP(µϕ
k) ≤cUVa2
k and Γk+1(Pkf) ≤κP
k Pk(Γk(f)) gives
Varµ0(f) ≤


K−1
X
k=0
cUVa2
k


k−1
Y
j=0
κP
j

+ cIRa2
K


K−1
Y
j=0
κP
j



Eµ0[Γ0(f)].


10
LLUIS ERIKSSON
Table 3. Certified 140-digit outward-rounded brackets for Theorem 4.1 (Table 3). Explicit
witnesses: Row 1 uses 2 × 2 block P = diag(10, 3) and t = tan(˜θ/2) = 1
2; Rows 3–5 certify
the unique root x∗of I2(x∗)/I1(x∗) = 1
3 and 4D breakdown couplings; Rows 6–8 use K = 15,
b = 1, c0 = 2 (g2
k =
1
17−k, m = 17 −k ∈{3, . . . , 17}).
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Exact 2 × 2 staple Hessian (a = 10, b = 3, t = 1
2 )
(b −at2)/(1 + t2) = 2
5
[0.40000000, 0.40000000]
2
Universal single-link W1-Dobrushin limit (d ≥2)
6(d −1)/(2(d −1)) = 3 > 1
[3.00000000, 3.00000000]
3
Dobrushin wall root x∗: I2(x∗)/I1(x∗) = 1
3
unique root in ( 144
100 , 145
100 )
[1.44454819, 1.44454820]
4
4D SU(2) Dobrushin ceiling γDob(4)
x∗/12
[0.12037901, 0.12037902]
5
4D SU(2) Dobrushin ceiling βDob(4)
x∗/6 = 2γDob(4)
[0.24075803, 0.24075804]
6
K = 15 Basel sum P17
m=3 m−2 (<
1
bc0 = 1
2 )
exact rational < 1
2
[0.33780674, 0.33780675]
7
K = 15 LTV product Q17
m=3(1 + m−2)
Q(1 + g4
k) (g2
k = 1/m)
[1.38882678, 1.38882679]
8
UV-cutoff-free LTV ceiling e1/(b2c0)
e1/2 (b = 1, c0 = 2)
[1.64872127, 1.64872128]
N
∆VN
5
7
10
13
16
0.02
0.04
0.06
0.08
Exact ∆VN > 0 (∀N ≥5)
Floor 2(N−π2)
N2
(a) All-N ≥5 center minimax barrier
x = 4(d −1)γ
∑RW1
e,e′
0
2
4
6
8
10
1
2
3
Dobrushin threshold = 1
Universal limit = 3
x∗≈1.445
3 I2(x)/I1(x)
(b) Single-link W1-Dobrushin wall
Figure 1. (a) Exact single-plaquette Wilson center minimax barrier ∆VN = cos(2π/N) −
N−2
N
cos(π/(N −2)) > 0 for N ≥5, together with the universal N ≥10 analytic floor
2(N−π2)
N 2
. (b) Universal single-link W1-Dobrushin row-sum lower bound 3I2(x)/I1(x) (x =
4(d −1)γ, valid in all d ≥2), crossing the contraction ceiling 1 at x∗≈1.445 (βDob(4) ≈
0.241) and saturating at 3.
Since κP
j ≥1 and PK−1
k=0 a2
k = a2
K
PK
m=1 L−2m <
a2
K
L2−1, this implies (12). For g2
j = (b(K −j + c0))−1,
log QK−1
j=0 (1 + g4
j ) ≤P∞
m=c0+1
1
b2m2 <
1
b2c0 (and for b = 1, c0 = 2, P∞
m=3 m−2 =
π2
6 −5
4 <
1
2, giving
QK+2
m=3(1 + m−2) < e1/2 uniformly in K).
□
5. Verification Artifacts and Honest Scope
All 24 certified rows across Tables 1–3 are archived under ARR-2026-07B3DXCRZ48VHA9G and verified by three
independent standalone artifacts:
(1) the ast-audited zero-float Q/140-digit verifier certify_susy_barta_alln_dobrushin.py (0 float literals, 0
float() calls, strict outward-rounded interval endpoints);
(2) the 4/4 pytest suite test_susy_barta_alln_dobrushin.py (cross-checking Barta algebra, all-N minimax bar-
riers, linear-area χ2-SDPI, and W1-Dobrushin/LTV inequalities); and
(3) the zero-axiom Lean 4.36.0 kernel SusyBartaAllNDobrushinCerts.lean, checked via lean -DwarningAsError=true
(with #print axioms empty), certifying the Barta identities, the SU(5)–SU(10) barrier ratios, the adjoint
threshold 128
7 , the down-up gap, and the Dobrushin/Basel bounds.
Remark 5.1 (Honest scope). Theorems 2.1, 3.1, and 4.1 are unconditional within their stated domains and do
not claim a proof of the four-dimensional continuum Yang–Mills mass gap. Specifically: (i) Theorem 4.1(b)


BEYOND GLOBAL LSI IN LATTICE YANG–MILLS
11
proves that no single-link W1-Dobrushin contraction can enter weak coupling γ > γDob(d) in d ≥2, motivat-
ing gauge-covariant block decimation; (ii) Theorem 3.1(c)’s pure-linear-area χ2-SDPI applies cleanly to 2D
and hierarchical block convolutions w∗n
β , whereas on hypercubic Z4 adjacent blocks share non-commuting
2D faces; and (iii) lifting Theorem 4.1(c)’s K-scale LTV Poincaré telescoping to interacting 4D SU(N) RG
still requires controlling the O(g4
k) non-planar commutator distortion inside Lüscher’s small-field tube (now
strictly relaxed from nonlinear LSI to linear Poincaré).
References
[1] D. E. Amos. Computation of modified bessel functions and their ratios. Math. Comp., 28(125):239–251, 1974.
[2] Dominique Bakry, Ivan Gentil, and Michel Ledoux. Analysis and Geometry of Markov Diffusion Operators, volume 348 of
Grundlehren der mathematischen Wissenschaften. Springer, 2014.
[3] J. Barta. Sur la vibration fondamentale d’une membrane. C. R. Acad. Sci. Paris, 204:472–474, 1937.
[4] Roland Bauerschmidt and Thierry Bodineau. A very simple proof of the lsi for high temperature spin systems. J. Funct.
Anal., 276(8):2582–2588, 2019.
[5] Garrett Birkhoff. Extensions of jentzsch’s theorem. Trans. Amer. Math. Soc., 85(1):219–227, 1957.
[6] R. L. Dobrushin. Prescribing a system of random variables by conditional distributions. Theory Probab. Appl., 15(3):458–486,
1970.
[7] Richard Holley and Daniel W. Stroock. Logarithmic sobolev inequalities and stochastic ising models. J. Stat. Phys., 46(5–
6):1159–1194, 1987.
[8] Martin Lüscher. Topology of lattice gauge fields. Commun. Math. Phys., 85:39–48, 1982.
[9] Kenneth G. Wilson. Confinement of quarks. Phys. Rev. D, 10(8):2445–2459, 1974.

