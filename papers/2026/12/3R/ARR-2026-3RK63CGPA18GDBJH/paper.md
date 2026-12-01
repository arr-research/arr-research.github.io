# Hybrid Exterior-Power Action No-Go Dichotomy, Global Nonlinear K_4 Coercivity on SU(N)^3, and Antipodal Cut-Locus Burgers Caustics in SU(2) Heat Flows

HYBRID EXTERIOR-POWER ACTION NO-GO DICHOTOMY, GLOBAL
NONLINEAR K4 COERCIVITY ON SU(N)3, AND ANTIPODAL CUT-LOCUS
BURGERS CAUSTICS IN SU(2) HEAT FLOWS
LLUIS ERIKSSON
Abstract. We prove three exact, non-perturbative theorems addressing structural trade-offs and
barriers in SU(N) lattice Yang–Mills theory (N ≥2). First, we prove that the standard 1-plaquette
Wilson specific heat obeys the universal weak-coupling law CW
V (β) = N2−1
2
(
1 −
1
2β + O(β−2)
)
with
N-independent coeﬀicient cW
1 (N) ≡−1
2 for every N ≥2 (via exact 2N 2 −2N 2 = 0 cancellation
between the su(N) Wick quartic trace and the bi-invariant Haar Jacobian). Analyzing the 100%
character-positive hybrid family Vλ(U) = (1 −λ)VW(U) + λVext(U) (λ ∈[0, 1]), we prove an exact
no-go dichotomy: simultaneous eradication of all nontrivial center local minima/flat saddles (λ >
λcenter(N) =
(N−1) cos(2π/N)
1+(N−1) cos(2π/N)) and non-positive O(β−1) specific-heat correction (λ ≤λCV (N) =
6
(N−2)(N−3)(N+1)) admits an exact open window λ ∈(0, 3
5] at N = 4, but is strictly impossible
(λCV (N) < λcenter(N)) for every N ≥5. Second, for the D4 minimal tetrahedron K4 in Hamiltonian
path-tree gauge Tpath, we prove the exact global Frobenius–Dirichlet identity yielding sharp two-
sided nonlinear coercivity (2−
√
2) ∑3
j=1 dF (Uj, IN) ≤SK4(U1, U2, U3) ≤(2+
√
2) ∑3
j=1 dF (Uj, IN)
across the entire compact group SU(N)3 for every N ≥2, with zero small-field assumption and
exact condition number 3 + 2
√
2. Third, analyzing the inviscid Hopf–Lax / Burgers limit v(θ, τ) =
minϕ∈[0,π]{−cos ϕ+ (θ−ϕ)2
2τ
} of the SU(2) Wilson Polchinski–BBD heat flow (τ = βt), we prove exact
antipodal cut-locus curvature blow-up v′′(π, τ) = −
1
1−τ →−∞as τ →1−and construct exact
closed-form post-shock cusps (τ > 1) with maximal antipodal slope jump 2 at τ = π
2 (v(π, π
2 ) =
π
4 < 1). All 24 rows across Tables 1–3 are verified by a zero-float 140-digit certifier, 4/4 pytest
suites, and four standalone zero-axiom Lean 4.36.0 kernel theorems.
1. Introduction
Recent efforts to bypass weak-coupling and center-sector obstructions in four-dimensional SU(N)
lattice Yang–Mills theory [9, 7, 5, 3, 4, 2, 1] raise three sharp, testable questions:
(1) Can a character-positive hybrid action Vλ = (1−λ)VW +λVext simultaneously kill all center
local minima and avoid O(β−1) specific-heat overshoot? While Vext eliminates all nontrivial
center local minima (N ≥5) and flat saddles (4 | N), it incurs a normalized O(N3/β)
specific-heat overshoot c1(1, N)/β for N ≥4 (unnormalized O(N5/β)). Theorem 2.1 re-
solves the convex interpolation completely: an open window (0, 3
5] exists at N = 4, whereas
a strict no-go gap separates the two thresholds for every N ≥5.
(2) Does the cubic-free path-tree gauge Tpath on a minimal 3-dimensional tetrahedral subcell K4
(as in D4 triangular-plaquette formulations [4]) yield global nonlinear coercivity across all
of SU(N)3? Theorem 3.1 shows that the 4-triangle Wilson action on K4 equals an exact
Dirichlet graph-Laplacian quadratic form in the matrix differences Uj −IN, yielding sharp
global constants 2 ∓
√
2 with zero small-field truncation.
(3) Why does the Polchinski–BBD heat-flow Bakry–Émery method encounter a sharp weak-
coupling barrier on SU(2)? Theorem 4.1 identifies the exact antipodal cut-locus Burgers
caustic at τ∗= 1 (t∗= 1/β), with v′′(π, τ) = −
1
1−τ →−∞and explicit closed-form shock
cusps for τ > 1.
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-3RK63CGPA18GDBJH v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
Sections 2–4 prove Theorems 2.1, 3.1, and 4.1. Section 5 summarizes the zero-float 140-digit,
pytest, and standalone zero-axiom Lean 4.36.0 certification (Tables 1–3 and Figure 1), and Sec-
tion 6 states the honest physical scope.
2. Universal Wilson Specific Heat and Hybrid Vλ No-Go Dichotomy
For N ≥2 and λ ∈[0, 1], define the character-positive hybrid single-plaquette potential on
SU(N):
Vλ(U) := (1 −λ)VW(U) + λVext(U),
(1)
where VW(U) = 1 −1
N Re Tr(U) and Vext(U) =
2HN−1
N
−
1
N(N−1)
∑N−1
p=1
(N−2
p−1
)−1χΛp(U).
Both
potentials are nonnegative with unique zero at IN, satisfy Hess VW(IN) = Hess Vext(IN) =
1
N gHS,
and preserve Osterwalder–Seiler reflection positivity for all β > 0. Let Zλ(β) :=
∫
SU(N) e−βVλ(U) dU
and CV (λ, β) := β2 d2
dβ2 log Zλ(β).
Theorem 2.1 (Wilson cW
1 ≡−1
2 universality and hybrid Vλ no-go dichotomy). For every N ≥2
and λ ∈[0, 1] (Table 1):
(1) (Exact all-N Wilson specific-heat universality.) As β →∞,
CW
V (β) = N2 −1
2
(
1 −1
2β + O(β−2)
)
,
(2)
i.e. cW
1 (N) ≡−1
2 identically for every N ≥2.
(2) (Exact hybrid thresholds.) Along (1), CV (λ, β) = N2−1
2
(
1 + c1(λ,N)
β
+ O(β−2)
)
as β →∞,
with exact O(β−1) coeﬀicient
c1(λ, N) = −1
2 + λ(N −2)(N −3)(N + 1)
12
,
(3)
so c1(λ, N) ≤0 holds for N ≥4 if and only if λ ≤λCV (N) :=
6
(N−2)(N−3)(N+1).
Si-
multaneously, every nontrivial center element zk = e2πik/NIN (1 ≤k ≤N −1) satisfies
Hess Vλ(zk) ≺0 if and only if (for N ≥4)
λ > λcenter(N) :=
(N −1) cos(2π/N)
1 + (N −1) cos(2π/N).
(4)
(3) (Exact N = 4 window vs. all-N ≥5 no-go.) At N = 4, λcenter(4) = 0 < 3
5 = λCV (4),
yielding a nonempty simultaneous window λ ∈(0, 3
5]. Conversely, for every N ≥5,
λCV (N) < λcenter(N),
(5)
starting at N = 5 with 1
6 < 1 −
1
√
5 ∈[0.552786, 0.552787] and N = 6 with
1
14 < 5
7.
Proof. (1) Let {Ta}d
a=1 (d := N2 −1) be a gHS-orthonormal basis of su(N) with Tr(T †
aTb) =
−Tr(TaTb) = δab. Its completeness relation ∑d
a=1(Ta)ij(Ta)kl = −(δilδjk−1
N δijδkl) gives ∑d
a=1 T 2
a =
−d
N IN and, for any traceless M ∈su(N), ∑d
a=1 TaMTa =
1
N M. Under the Gaussian measure
∝exp(−β
2N ∥Z∥2
HS) dZ with Z = ∑
a xaTa and ⟨xaxb⟩0 = N
β δab, Wick’s theorem gives
⟨Tr(Z4)⟩0 = N2
β2

2
∑
a,b
Tr(T 2
a T 2
b ) +
∑
a,b
Tr(TaTbTaTb)


= N2
β2
(
2 · d2
N + 1
N
d
∑
b=1
Tr(T 2
b )
)
= N2
β2 · d(2d −1)
N
= Nd(2N2 −3)
β2
.


HYBRID Vλ NO-GO, GLOBAL K4 COERCIVITY, AND ANTIPODAL BURGERS CAUSTIC
3
Expanding VW(eZ) =
1
2N ∥Z∥2
HS −
1
24N Tr(Z4) + O(∥Z∥6) together with the bi-invariant Haar Ja-
cobian J(Z) = det
( sinh( 1
2 ad Z)
1
2 ad Z
)
= exp
( 1
24 Tradj((ad Z)2) + O(∥Z∥4)
)
= exp
(
−N
12∥Z∥2
HS + O(∥Z∥4)
)
(where ⟨∥Z∥2
HS⟩0 = Nd
β ), standard Laplace asymptotics on the compact group SU(N) (justified
because Vλ ≥0 vanishes uniquely at IN—since |χΛp(U)| ≤
(N
p
)
with equality for p = 1 only
at IN—with nondegenerate Hessian
1
N gHS) yield the O(β−1) coeﬀicient of log ZW(β) and permit
term-by-term differentiation in β:
AW
N = −N2d
12 +
1
24N · Nd(2N2 −3) = d
24
(
−2N2 + 2N2 −3
)
= −d
8.
Applying β2 d2
dβ2 to log ZW(β) = const−d
2 log β + AW
N
β +O(β−2) yields CW
V (β) = d
2 + 2AW
N
β
+O(β−2) =
d
2
(
1 −1
2β + O(β−2)
)
, proving (2).
(2) By Euler’s Beta integral
∫1
0 tp−1(1 −t)N−1−p dt =
(
(N −1)
(N−2
p−1
))−1 applied to det((1 −
t)IN + tU) = ∑N
p=0(1 −t)N−ptpχΛp(U), we have Φext(U) :=
1
N(N−1)
∑N−1
p=1
(N−2
p−1
)−1χΛp(U) =
1
N
∫1
0
det((1−t)IN+tU)−(1−t)N−tN
t(1−t)
dt. Writing det((1 −t)IN + teZ) = exp
(∑∞
m=2
κm(t)
m!
Tr(Zm)
)
where
log(1 −t + tez) = ∑∞
m=1
κm(t)
m! zm, differentiating F(z) :=
∫1
0
log(1−t+tez)−tz
t(1−t)
dt yields F ′(z) =
∫1
0
ez−1
1−t+tez dt = z, hence F(z) = z2
2 and
∫1
0
κm(t)
t(1−t) dt = δm,2 for all m ≥2. Thus all single-trace terms
Tr(Zm) (m ≥3) cancel identically, while the quadratic square term yields 1
2
∫1
0
( 1
2 t(1−t) Tr Z2)2
t(1−t)
dt =
∥Z∥4
HS
48
, proving Vext(eZ) =
1
2N ∥Z∥2
HS −
1
48N ∥Z∥4
HS + O(∥Z∥6) (with Hess Vext(IN) =
1
N gHS). With
⟨∥Z∥4
HS⟩0 = N2d(d+2)
β2
, its O(β−1) coeﬀicient in log Zext(β) is Aext
N = −N2d
12 + Nd(d+2)
48
= Nd(N2−4N+1)
48
,
giving cext
1 (N) = N(N2−4N+1)
12
. By linearity of the first-order cumulant in the quartic perturbation
Vλ = (1 −λ)VW + λVext,
c1(λ, N) = (1 −λ)
(
−1
2
)
+ λN(N2 −4N + 1)
12
= −1
2 + λN3 −4N2 + N + 6
12
= −1
2 + λ(N −2)(N −3)(N + 1)
12
,
proving (3).
At each center element zk (1 ≤k ≤N −1), χΛp(zkeZ) = e2πikp/NχΛp(eZ) gives
Hess VW(zk) = cos(2πk/N)
N
gHS, while for Vext each term contributes
1
N(N−1) cos(2πkp/N) gHS (since
(N−2
p−1
)−1 p(N−p)
N(N−1)
(N
p
)
= 1), and ∑N−1
p=1 cos(2πkp/N) = −1 yields Hess Vext(zk) = −
1
N(N−1)gHS.
Because max1≤k≤N−1 cos(2πk/N) = cos(2π/N), Hess Vλ(zk) ≺0 for all 1 ≤k ≤N −1 iff
(1 −λ) cos(2π/N)
N
−
λ
N(N−1) < 0, which for N ≥4 (cos(2π/N) ≥0) rearranges directly to (4).
(3) At N = 4, cos(π/2) = 0 gives λcenter(4) = 0 and λCV (4) =
6
2·1·5 = 3
5. At N = 5, cos(2π/5) =
√
5−1
4
gives (N −1) cos(2π/5) =
√
5 −1, hence λcenter(5) =
√
5−1
√
5
= 1 −
1
√
5 > 1
6 = λCV (5) (since
1
√
5 < 5
6 ⇐⇒36 < 125). For every N ≥6, cos(2π/N) ≥cos(π/3) = 1
2 implies (N −1) cos(2π/N) ≥
5
2 > 1 =⇒λcenter(N) ≥5
7 > 1
2, whereas λCV (N) ≤λCV (6) =
1
14 < 1
2, proving (5) for all N ≥5.
□
3. Global Nonlinear Coercivity on SU(N)3 for K4 in Path-Tree Gauge
On a minimal 3-dimensional tetrahedral cell K4 (V = {0, 1, 2, 3}, 6 edges, 4 triangular plaque-
ttes; as arises in D4 triangular-plaquette formulations [4], where full 4-cells are 16-cells/24-cells),
gauge-fixing the Hamiltonian path spanning tree Tpath = {(0, 1), (1, 2), (2, 3)} to IN leaves three
independent link variables U1 := U02, U2 := U13, U3 := U03 ∈SU(N) with triangular plaquette


4
LLUIS ERIKSSON
holonomies W012 = U †
1, W123 = U †
2, W013 = U2U †
3, and W023 = U1U †
3. For any U, V ∈SU(N),
define the normalized squared Frobenius distance
dF (U, V ) :=
1
2N ∥U −V ∥2
HS = 1 −1
N Re Tr(UV †).
(6)
The total 4-triangle Wilson action on K4 in Tpath gauge is then
SK4(U1, U2, U3) := dF (U1, IN) + dF (U2, IN) + dF (U1, U3) + dF (U2, U3).
(7)
Theorem 3.1 (Sharp global nonlinear coercivity on SU(N)3 for K4 in Tpath gauge). For every
N ≥2 and every triple (U1, U2, U3) ∈SU(N)3 (Table 2):
(2 −
√
2)
3
∑
j=1
dF (Uj, IN) ≤SK4(U1, U2, U3) ≤(2 +
√
2)
3
∑
j=1
dF (Uj, IN).
(8)
Both constants 2 −
√
2 ∈[0.585786, 0.585787] and 2 +
√
2 ∈[3.414213, 3.414214] are globally sharp
(condition number 2+
√
2
2−
√
2 = 3 + 2
√
2 ∈[5.828427, 5.828428]), and hold across the entire compact
group SU(N)3 without any small-field assumption.
Proof. Set Xj := Uj −IN ∈CN×N (j = 1, 2, 3). Because Uj −U3 = Xj −X3, (6)–(7) rewrite
identically as the real inner-product quadratic form
2N SK4(U1, U2, U3) = ∥X1∥2
HS + ∥X2∥2
HS + ∥X1 −X3∥2
HS + ∥X2 −X3∥2
HS
=
3
∑
a,b=1
(LDir)ab Re Tr(X†
aXb),
LDir :=


2
0
−1
0
2
−1
−1
−1
2

.
Notice LDir is the Dirichlet graph Laplacian of the 4-cycle IN −U1 −U3 −U2 −IN with boundary
pinned at IN. Expanding det(µI3 −LDir) = (µ −2)
(
(µ −2)2 −2
)
gives exact eigenvalues µ1 =
2 −
√
2, µ2 = 2, and µ3 = 2 +
√
2, with orthonormal eigenvectors v2 =
1
√
2(1, −1, 0)⊤and v1,3 =
1
2(1, 1, ±
√
2)⊤. Applying Rayleigh–Ritz entrywise to the real and imaginary components of each
matrix entry (X1, X2, X3)pq ∈C3 and summing over 1 ≤p, q ≤N yields
(2 −
√
2)
3
∑
j=1
∥Xj∥2
HS ≤2N SK4(U1, U2, U3) ≤(2 +
√
2)
3
∑
j=1
∥Xj∥2
HS.
Dividing by 2N proves (8).
Sharpness of 2 ∓
√
2 follows by taking U1 = U2 = exp(iθH) and
U3 = exp(±i
√
2θH) for a nonzero H = H†, Tr H = 0 as θ →0, where Xj = iθH + O(θ2) (j = 1, 2)
and X3 = ±i
√
2θH + O(θ2) align with v1 and v3 (Table 2, Rows 6–7 give explicit Q[i] SU(2)
witnesses achieving 23/39 ≈0.5897 and 131/39 ≈3.3590).
□
4. Antipodal Cut-Locus Burgers Caustic for the SU(2) Wilson Heat Flow
In the Polchinski–Bauerschmidt–Bodineau–Dagallier (BBD) heat-flow approach to log-Sobolev
inequalities [2, 1], the renormalized potential Vt(θ) := −log(Pteβ cos θ) of the SU(2) ∼= S3 Wilson
measure (θ ∈[0, π]) obeys ∂tVt = 1
2∆S3Vt −1
2|∇Vt|2 with V0(θ) = −β cos θ, where on class functions
∆S3 = ∂2
θ + 2 cot θ ∂θ.
Rescaling vβ(θ, τ) :=
1
βVτ/β(θ) yields ∂τvβ + 1
2|∂θvβ|2 =
1
2β∆S3vβ.
By
Varadhan’s short-time heat-kernel asymptotics on S3 [8] (limβ→∞1
β log pτ/β(x, y) = −dS3(x,y)2
2τ
)
together with the geodesic triangle inequality dS3(x, y) ≥|θ(x) −θ(y)| (attained along meridians),
the β →∞vanishing-viscosity limit [6] is the 1-dimensional Hopf–Lax solution
v(θ, τ) := min
ϕ∈R
{
−cos ϕ + (θ −ϕ)2
2τ
}
= min
ϕ∈[0,π]
{
−cos ϕ + (θ −ϕ)2
2τ
}
(θ ∈[0, π], τ > 0),
(9)


HYBRID Vλ NO-GO, GLOBAL K4 COERCIVITY, AND ANTIPODAL BURGERS CAUSTIC
5
where the restriction to [0, π] holds by evenness and 2π-periodicity of −cos ϕ.
Theorem 4.1 (Exact antipodal cut-locus caustic and post-shock cusp family). For the Hopf–Lax
flow (9) (Table 3):
(1) (Pre-shock curvature blow-up at θ = π.)
For every τ ∈(0, 1), the characteristic map
Φτ(ϕ) := ϕ + τ sin ϕ is a strictly increasing diffeomorphism of [0, π] onto [0, π], v(·, τ) is
C∞on [0, π] with Φτ(π) = π, and the antipodal second derivative blows up to −∞at the
exact caustic time τ∗= 1 (t∗= 1/β):
∂2
θv(π, τ) = −
1
1 −τ
τ→1−
−−−−−→−∞.
(10)
(2) (Post-shock antipodal cusp and closed-form shock benchmarks.)
For every τ > 1, the
equation ϕ∗+ τ sin ϕ∗= π has a unique solution ϕ∗(τ) ∈(0, π). The minimizers in (9) at
θ = π split symmetrically into ϕ∗(τ) and 2π −ϕ∗(τ), producing a non-differentiable shock
cusp with value strictly below the smooth continuation −cos π = 1 and exact antipodal slope
jump
v(π, τ) = −cos ϕ∗(τ) + τ
2 sin2 ϕ∗(τ) < 1,
∂θv(π−, τ) −∂θv(π+, τ) = 2 sin ϕ∗(τ) > 0
(11)
(for the even 2π-periodic extension across θ = π).
The slope jump attains its global
maximum 2 at the exact closed-form benchmark τ = π
2 (ϕ∗= π
2 ), where v(π, π
2 ) = π
4 ∈
[0.785398, 0.785399]; exact sister benchmarks occur at ϕ∗= 2π
3 (τ =
2π
3
√
3, v = 1
2 + π
√
3
12 ) and
ϕ∗= π
3 (τ =
4π
3
√
3, v = −1
2 + π
√
3
6 ).
Proof. (1) For τ ∈(0, 1), Φ′
τ(ϕ) = 1 + τ cos ϕ ≥1 −τ > 0 for all ϕ ∈R, so Φτ : R →R is a C∞
diffeomorphism fixing 0 and π. The stationarity condition ∂ϕ
(
−cos ϕ+ (θ−ϕ)2
2τ
)
= sin ϕ−θ−ϕ
τ
= 0 is
equivalent to Φτ(ϕ) = θ, with second ϕ-derivative cos ϕ + 1
τ > 0, so ϕ(θ, τ) = Φ−1
τ (θ) is the unique
global minimizer. By the envelope theorem, ∂θv(θ, τ) = θ−ϕ(θ,τ)
τ
= sin ϕ(θ, τ). Differentiating once
more gives
∂2
θv(θ, τ) = cos ϕ(θ, τ) ∂θϕ(θ, τ) =
cos ϕ(θ, τ)
1 + τ cos ϕ(θ, τ).
Evaluating at θ = π (ϕ = π, cos π = −1) yields ∂2
θv(π, τ) = −
1
1−τ →−∞as τ →1−.
(2) For τ > 1, let h(ϕ) := −cos ϕ + (π−ϕ)2
2τ
on [0, π]. Then h′(ϕ) = sin ϕ −π−ϕ
τ
= Φτ(ϕ)−π
τ
.
Note h(π) = 1, h′(π) = 0, and h′′(π) = −1 + 1
τ < 0, so ϕ = π is a strict local maximum
of h!
On (0, π), g(ϕ) := Φτ(ϕ) −π satisfies g(0) = −π < 0, g(π) = 0, g′(π) = 1 −τ < 0,
and g′′(ϕ) = −τ sin ϕ < 0 (strictly concave on (0, π)). By strict concavity, g has a unique root
ϕ∗(τ) ∈(0, π), with h′ < 0 on (0, ϕ∗) and h′ > 0 on (ϕ∗, π). Thus ϕ∗(τ) is the unique global
minimizer of h on [0, π] with v(π, τ) = h(ϕ∗(τ)) < h(π) = 1. Substituting π −ϕ∗= τ sin ϕ∗gives
v(π, τ) = −cos ϕ∗+ τ
2 sin2 ϕ∗. By symmetry, for θ = π−the unique minimizer approaches ϕ∗(τ) with
∂θv(π−, τ) = + sin ϕ∗(τ), while for θ = π+ it approaches 2π −ϕ∗(τ) with ∂θv(π+, τ) = −sin ϕ∗(τ),
yielding jump 2 sin ϕ∗(τ) ≤2 with equality iff ϕ∗=
π
2
⇐⇒
τ =
π
2 (v(π, π
2 ) =
π
4 ).
Direct
substitution of ϕ∗∈{ 2π
3 , π
3 } yields the stated closed forms.
□
5. Zero-Float 140-Digit, pytest, and Zero-Axiom Lean 4 Certification
All 24 rows across Tables 1–3 are verified by companion artifacts archived at AIRR record
ARR-2026-3RK63CGPA18GDBJH:
• certify_hybrid_k4_burgers.py: zero-float (ast-audited) exact rational and 140-digit in-
terval certifier;
• test_hybrid_k4_burgers.py: independent 4/4 pytest cross-check suite;


6
LLUIS ERIKSSON
• HybridK4BurgersCerts.lean: four standalone zero-import, true zero-axiom Lean 4.36.0
kernel certificates (compiled with -DwarningAsError=true, #print axioms empty) veri-
fying the discrete rational and integer-algebraic cores of Theorems 2.1–4.1: (1) the (N −
2)(N −3)(N +1) specific-heat polynomial factorization, (2) the N = 4 window vs. N = 5, 6
no-go inequalities, (3) the LDir eigenvalue bracket and Q[i] SU(2) witness ratios, and (4)
the rational Burgers pre-shock and caustic inequalities.
N
λ
4
5
6
7
8
0
0.5
1.0
Open (0, 3
5 ]
λcenter(N)
λCV (N)
(a) Hybrid Vλ no-go (Table 1)
τ
v(π, τ)
0
1
2
0
0.5
1.0
Shock τ∗= 1
( π
2 , π
4 )
(b) Antipodal cusp (Table 3)
Figure 1. (a) Exact hybrid Vλ = (1−λ)VW +λVext no-go dichotomy: simultaneous
open window (0, 3
5] at N = 4 versus strict gap λCV (N) < λcenter(N) for all N ≥5
(Theorem 2.1, Table 1). (b) Exact antipodal value v(π, τ) of the SU(2) Hopf–Lax
flow: smooth plateau v = 1 for τ ≤1 breaking into a shock cusp at τ∗= 1 and
passing through ( π
2 , π
4 ) with maximal slope jump 2 (Theorem 4.1, Table 3).
Table 1. Certified all-N Wilson universality cW
1 (N) = −1
2 and hybrid Vλ thresholds
λcenter(N) vs. λCV (N) (Rows 1–8, Theorem 2.1).
Row
Certified Quantity
Exact / Method
10−6 Enclosure
Structural Note
1
Wilson 1-plaquette cW
1 (N) (N ≥2)
−1/2
[−0.500000, −0.500000]
Exact 2N2 −2N2 = 0 cancellation
2
SU(4) open window ceiling λCV (4)
3/5
[0.600000, 0.600000]
Simultaneous window (0, 3/5] exists
3
SU(5) center threshold λcenter(5)
1 −1/
√
5
[0.552786, 0.552787]
Strictly exceeds λCV (5) = 1/6
4
SU(5) CV ceiling λCV (5)
1/6
[0.166666, 0.166667]
First strict no-go dimension (N = 5)
5
SU(6) center threshold λcenter(6)
5/7
[0.714285, 0.714286]
Exact 10× above λCV (6)
6
SU(6) CV ceiling λCV (6)
1/14
[0.071428, 0.071429]
6/(4 · 3 · 7)
7
SU(7) center threshold λcenter(7)
140d iv
[0.789071, 0.789072]
Approaches 1 −1/N as N →∞
8
SU(7) CV ceiling λCV (7)
3/80
[0.037500, 0.037500]
6/(5 · 4 · 8), decays as 6/N3
Table 2. Certified global nonlinear K4 coercivity bounds on SU(N)3 and ex-
plicit Q[i] SU(2) witnesses (U1 =
3I+4iσ1
5
, U2 =
5I+12iσ2
13
, U3 =
2I+i(σ1+2σ2)
3
;
W1 = 40I+9iσ1
41
, W ±
3 = 35I±12iσ1
37
; Rows 1–8, Theorem 3.1).
Row
Certified Quantity
Exact
10−6 Enclosure
Structural Note
1
Sharp lower coercivity 2 −
√
2
2 −
√
2
[0.585786, 0.585787]
λmin(LDir), global on SU(N)3
2
Sharp upper coercivity 2 +
√
2
2 +
√
2
[3.414213, 3.414214]
λmax(LDir), global on SU(N)3
3
Condition number λmax/λmin
3 + 2
√
2
[5.828427, 5.828428]
Independent of N ≥2
4
Non-commuting Q[i] SK4(U1, U2, U3)
96/65
[1.476923, 1.476924]
Exact 4-triangle Wilson action
5
Non-commuting ratio SK4/ ∑dF
288/263
[1.095057, 1.095058]
Strictly inside [2 −
√
2, 2 +
√
2]
6
Lower sharpness witness (W1, W1, W +
3 )
23/39
[0.589743, 0.589744]
Within 0.7% of sharp 2 −
√
2
7
Upper sharpness witness (W1, W1, W −
3 )
131/39
[3.358974, 3.358975]
Within 1.7% of sharp 2 +
√
2
8
Antipodal SU(2) (−I, −I, I)
2
[2.000000, 2.000000]
SK4 = 8, ∑dF = 4 (even N)


HYBRID Vλ NO-GO, GLOBAL K4 COERCIVITY, AND ANTIPODAL BURGERS CAUSTIC
7
Table 3. Certified pre-shock antipodal curvature blow-up and exact closed-form
post-shock cusps of the SU(2) Wilson Hopf–Lax flow (Rows 1–8, Theorem 4.1).
Row
Certified Quantity
Exact
10−6 Enclosure
Structural Note
1
Pre-shock antipodal Hessian ∂2
θv(π, 1
2 )
−2
[−2.000000, −2.000000]
Exact −1/(1 −τ) at τ = 1/2
2
Pre-shock antipodal Hessian ∂2
θv(π, 9
10 )
−10
[−10.000000, −10.000000]
Diverges as τ →1−
3
Exact caustic shock time τ∗
1
[1.000000, 1.000000]
Corresponds to t∗= 1/β
4
Post-shock τ at ϕ∗= 2π/3
2π/(3
√
3)
[1.209199, 1.209200]
Slope jump 2 sin(2π/3) =
√
3
5
Post-shock cusp v(π,
2π
3
√
3 )
1
2 + π
√
3
12
[0.953449, 0.953450]
Strictly < 1 (cusp beats smooth)
6
Post-shock cusp v(π, π
2 ) (ϕ∗= π
2 )
π/4
[0.785398, 0.785399]
Exact closed form (< 1)
7
Maximal antipodal slope jump (τ = π
2 )
2
[2.000000, 2.000000]
Global max of 2 sin ϕ∗
8
Post-shock cusp v(π,
4π
3
√
3 ) (ϕ∗= π
3 )
−1
2 + π
√
3
6
[0.406899, 0.406900]
Slope jump
√
3
6. Discussion and Honest Physical Scope
Theorems 2.1–4.1 establish three exact, self-contained results informing non-Abelian lattice gauge
theory: (i) an exact no-go dichotomy proving that convex Wilson/exterior-power hybrids Vλ cannot
simultaneously eradicate spurious center local minima and avoid normalized O(N3/β) specific-heat
overshoot (c1(λ, N)/β, unnormalized O(N5/β)) for any N ≥5 (while leaving an open window (0, 3
5]
at N = 4); (ii) exact global nonlinear coercivity (2 −
√
2) ∑dF ≤SK4 ≤(2 +
√
2) ∑dF on all of
SU(N)3 for a 3-dimensional tetrahedral cell K4 in path-tree gauge; and (iii) exact antipodal cut-
locus curvature blow-up and closed-form shock cusps in the β →∞Hopf–Lax limit of the SU(2)
Wilson heat flow. We emphasize honestly that these results do not construct the 4D continuum
Yang–Mills measure or prove a uniform mass gap: Theorem 2.1 is a 1-plaquette weak-coupling result
restricted to the 1-parameter convex hull Vλ (leaving open general multi-representation positive-
character actions); Theorem 3.1 bounds a single K4 cell rather than coupled infinite-volume lattices;
and Theorem 4.1 analyzes the inviscid β →∞Hopf–Lax limit on 1-plaquette SU(2) (finite-β viscous
smoothing rounds the cusp on a scale O(β−1) with Hessian scaling as −O(β2)).
References
1. Omar Abdelghani, Roland Bauerschmidt, Hugo Vanneuville, and Wei Wu, Log-Sobolev inequality for the sinh-
Gordon model, arXiv preprint arXiv:2609.28091 (2026).
2. Roland Bauerschmidt, Thierry Bodineau, and Benoît Dagallier, Stochastic dynamics and the Polchinski equation:
an introduction, Probability Surveys 21 (2024), 200–290.
3. Gyan Bhanot and Michael Creutz, Variant actions and phase structure in lattice gauge theory, Physical Review D
24 (1981), no. 12, 3212–3217.
4. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2962.
5. Michael Creutz, Phase diagrams for coupled spin-gauge systems, Physical Review D 24 (1981), no. 4, 1002–1009.
6. Lawrence C. Evans, Partial differential equations, 2nd ed., Graduate Studies in Mathematics, vol. 19, American
Mathematical Society, Providence, RI, 2010.
7. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
8. S. R. S. Varadhan, On the behavior of the fundamental solution of the heat equation with variable coeﬀicients,
Communications on Pure and Applied Mathematics 20 (1967), no. 2, 431–455.
9. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science

