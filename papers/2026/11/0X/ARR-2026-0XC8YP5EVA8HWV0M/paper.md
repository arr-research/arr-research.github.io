# Exact Non-Perturbative Bounds for Lattice QCD Momentum-Projected Meson Correlators and Dispersion Relations: All-Coupling Momentum-Splitting Ward Sandwiches, Exact 2D Rational Benchmarks and Asymmetric Dispersion Crossover, and 4 arcsinh(m) 4D Bakry-Emery Concentration

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-0XC8YP5EVA8HWV0M` (v1)  
**Canonical PDF SHA-256:** `a5f65c5408457123a23724b3217cfd49add9f5d6379be1dcf01e63d0a4629776`

---

EXACT NON-PERTURBATIVE BOUNDS FOR LATTICE QCD
MOMENTUM-PROJECTED MESON CORRELATORS AND DISPERSION
RELATIONS: ALL-COUPLING MOMENTUM-SPLITTING WARD
SANDWICHES, EXACT 2D RATIONAL BENCHMARKS AND ASYMMETRIC
DISPERSION CROSSOVER, AND 4 arcsinh(m) 4D BAKRY–ÉMERY
CONCENTRATION
LLUÍS ERIKSSON
Abstract. We establish three cluster-expansion-free non-perturbative theorems for momentum-
projected flavor-non-singlet staggered Goldstone pseudoscalar correlators Ccos
π (t, p; U) :=
1
NV
P
yD−xD≡t cos(p·
(y −x))∥G(y, x; U)∥2
HS and finite-momentum splittings ∆π(t, p; U) := Cπ(t, 0; U) −Ccos
π (t, p; U)
in SU(N) lattice QCD (N ≥2) on D-dimensional even periodic-spatial / anti-periodic-temporal
tori Λ = TD−1
Ns
× TNτ (D ≥2, Ns, Nτ ≥4, bare quark mass m > 0).
First, at every gauge
coupling β ≥0 and flavor number Nf ∈Z≥0, we prove configuration-wise zero-momentum dom-
inance |Ccos
π (t, p; U)| ≤Cπ(t, 0; U) ≤Φ(d(t), m)2 (d(t) := min(t, Nτ −t)), establish the exact
operator-norm splitting identity ∆π(t, p; U) =
1
2NV
P
τ ∥Πτ+t(G −P †
pGPp)Πτ∥2
HS ≥0, prove the
exact Parseval point-to-point sum rule
1
Vs
P
p∈Bs Ccos
π (t, p; U) = Cpt
π (t; U) and Brillouin-zone cor-
ner identity Ccos
π (t, πˆek; U) ≡Cρk(t; U), and derive the universal chiral-condensate momentum-
susceptibility sandwich (1 −bp1(p)2
2m2 ) Σ(U)
m
≤χπ(p; U) ≤Σ(U)
m
where bp1(p) := 2 PD−1
µ=1 | sin(pµ/2)|.
Second, in 2D free staggered theory (Ns ∈{4, 6} for all momenta and Ns = 8 for even mo-
mentum index n, even Nτ ≥4, m ∈Q>0), exact Chebyshev representations of the Matsubara
Green’s functions Ft, Ht yield purely rational momentum correlators (including terminating-decimal
checkpoints 27/50, 7/20, 21/200, 1/20, 3/20, 1/100, 3/100 and Parseval sums 1/4, 4/25, 1/100, 1/25
at (m, Ns, Nτ) = (1/2, 6, 6)), prove exact odd-t Brillouin-zone reflection symmetry C2D
π (t, π −p) ≡
C2D
π (t, p), and establish via strict concavity of u 7→arcsinh
√
m2 + u an exact asymmetric lattice
dispersion crossover at p = π/2 where the one-rest-quark threshold E2D
thr(π/2; m) = arcsinh(m) +
arcsinh
√
m2 + 1 strictly beats the equal-momentum state 2 arcsinh
q
m2 + 1
2 for every m > 0.
Third, in 4D lattice QCD at every β ≥0 and Nf ≥0, unitary invariance of Pp under temporal
Combes–Thomas conjugation and an exact universal-in-Nτ circle triangle-inequality Schur supre-
mum prove uniform-in-p gradient ceilings ∥∇HSCcos
π (t, p; U)∥2
HS ≤B(d(t), m)/(NV ) decaying at
asymptotic rate 4 arcsinh(m); whenever κQCD > 0, Bakry–Émery Poincaré and Herbst inequali-
ties yield volume-independent variance sharpening exceeding 5.528 × 108× at (m, d) = (3, 6) and
2.091×1011× at (m, d) = (4, 6) over the distance-independent 2/m6 ceiling. All 24 benchmark rows
are certified in exact rational and 140-digit purely algebraic interval arithmetic, cross-checked by
4/4 numerical and 4D SU(3) finite-difference tests, and checked as discrete inequalities in standalone
zero-axiom Lean 4.36.0.
1. Introduction and Main Contributions
Extracting hadron dispersion relations EM(p) from momentum-projected Euclidean two-point
correlators CM(t, p) is a central diagnostic of relativistic covariance, discretization effects, and
finite-volume multi-particle thresholds in lattice Quantum Chromodynamics [13, 8, 10, 1, 11, 4, 5].
For staggered fermions [6, 7], non-zero spatial momentum p continuously connects the Goldstone
pseudoscalar channel (p = 0) across the spatial Brillouin zone Bs to the zone corners p = πˆek,
where the phase factor (−1)yk−xk transforms the correlator identically into the local vector-meson
channel Cρk(t; U) [12].
Date: November 30, 2026.
1


2
LLUÍS ERIKSSON
This work establishes three cluster-expansion-free non-perturbative theorems governing Ccos
π (t, p; U),
∆π(t, p; U), and finite-momentum lattice dispersion:
• Theorem 2.1 (All-coupling momentum dominance, splitting operator identity,
Parseval sum rule, and susceptibility Ward sandwich): At every β ≥0, N ≥2, Nf ≥
0, and m > 0, we prove |Ccos
π (t, p; U)| ≤Cπ(t, 0; U) ≤Φ(d(t), m)2, represent ∆π(t, p; U) ≥0
identically as
1
2NV
P
τ ∥Πτ+t(G−P †
pGPp)Πτ∥2
HS, establish the exact Parseval point-to-point
sum rule and Brillouin-zone corner identity Ccos
π (t, πˆek; U) ≡Cρk(t; U), and derive the
configuration-wise susceptibility sandwich (1 −bp1(p)2
2m2 ) Σ(U)
m
≤χπ(p; U) ≤Σ(U)
m .
• Theorem 3.1 (Purely rational 2D momentum correlators, odd-t reflection sym-
metry, and asymmetric dispersion crossover): Expressing the 2D Matsubara Green’s
functions Ft, Ht in Chebyshev polynomials eliminates all square roots, yielding exact ra-
tional C2D
π (t, p) (for Ns ∈{4, 6} at all n and Ns = 8 at even n) and exact Parseval sums
1/4, 4/25, 1/100, 1/25, proving odd-t reflection symmetry C2D
π (t, π −p) ≡C2D
π (t, p), and
proving via strict concavity of u 7→arcsinh
√
m2 + u that at p = π/2 the asymmetric one-
rest-quark threshold arcsinh(m) + arcsinh
√
m2 + 1 is the unique global minimum, strictly
below the equal-momentum state 2 arcsinh
q
m2 + 1
2 for every m > 0.
• Theorem 4.1 (Uniform-in-p 4 arcsinh(m) 4D Bakry–Émery concentration): At
every β ≥0 and Nf ≥0, unitary invariance of Pp under temporal Combes–Thomas con-
jugation [3] and an exact universal-in-Nτ circle triangle-inequality Schur supremum prove
∥∇HSCcos
π (t, p; U)∥2
HS ≤B(d(t), m)/(NV ) and ∥∇HS∆π(t, p; U)∥2
HS ≤4B(d(t), m)/(NV )
uniformly over all p ∈Bs; whenever κQCD > 0 [2, 9], this yields certified variance sharpen-
ing > 5.528 × 108× at (m, d) = (3, 6) and > 2.091 × 1011× at (m, d) = (4, 6).
2. Lattice Setup and All-Coupling Momentum-Splitting Theorems
Let Λ := TD−1
Ns
× TNτ (D ≥2) be an even hypercubic torus with even side lengths Ns, Nτ ≥4,
spatial volume Vs := ND−1
s
, total volume V := VsNτ, oriented link set E (|E| = DV ), periodic
temporal distance d(t) := min(t, Nτ −t), and spatial Brillouin zone Bs := 2π
Ns {0, . . . , Ns −1}D−1.
With staggered signs ηµ(x) := (−1)
Pµ−1
ν=1 xν (η1 ≡1), anti-periodic temporal sign σ+
µ (x) (−1 if
µ = D and xD = Nτ −1, +1 otherwise), and site parity ϵ(x) := (−1)
PD
µ=1 xµ, the staggered Dirac
operator D(U) = mI + Dhop(U) (m > 0, Ue ∈SU(N), N ≥2) acts by
(Dhop(U)ψ)(x) = 1
2
D
X
µ=1
ηµ(x)

σ+
µ (x)Uµ(x)ψ(x + ˆµ) −σ+
µ (x −ˆµ)Uµ(x −ˆµ)†ψ(x −ˆµ)

.
It satisfies D†
hop = −Dhop = ϵDhopϵ, det D(U) ≥mNV > 0, and γ5-Hermiticity ϵG(U)ϵ = G(U)†
(G(U) := D(U)−1). With Wilson action SW (U) := −β
N
P
p Re Tr Up (summed over unoriented
elementary plaquettes p = (x; µ < ν), β ≥0, γ := β/N2) and Nf ∈Z≥0 unrooted staggered flavors
(SF (U) := −Nf ln det D(U)), the probability measure dµQCD(U) ∝e−SW (U)−SF (U) Q
e∈E dHaar(Ue)
is strictly positive.
For any p ∈Bs, define the unitary diagonal spatial phase matrix (Ppψ)(x) := eip·xψ(x), the
time-slice projector Πτ onto xD = τ (with time-slice indices such as τ + t understood modulo
Nτ), the shifted propagator Gp(U) := P †
pG(U)Pp, and the ℓ1 lattice momentum norm bp1(p) :=
2 PD−1
µ=1 | sin(pµ/2)|. Define the parity-symmetrized momentum-projected Goldstone pseudoscalar
correlator, momentum splitting, momentum-projected susceptibility, point-to-point correlator, and
local staggered vector-meson correlator (with site-local vector phase ζρk(x) := (−1)xkϵ(x) for k ∈


MOMENTUM-PROJECTED MESON CORRELATORS AND LATTICE DISPERSION BOUNDS
3
{1, . . . , D −1}, so ζρk(y)ζρk(x)ϵ(y)ϵ(x) = (−1)yk−xk):
Ccos
π (t, p; U) :=
1
NV
X
x,y∈Λ
yD−xD≡t
cos
 p · (y −x)
 G(y, x; U)
2
HS
=
1
NV Re
Nτ−1
X
τ=0
Tr
 Πτ+tGp(U)ΠτG(U)†
,
(1)
∆π(t, p; U) := Cπ(t, 0; U) −Ccos
π (t, p; U),
χπ(p; U) :=
Nτ−1
X
t=0
Ccos
π (t, p; U),
(2)
Cpt
π (t; U) :=
1
NV
X
x∈TD−1
Ns
Nτ−1
X
τ=0
G(x, τ + t; x, τ; U)
2
HS,
Cρk(t; U) :=
1
NV
X
yD−xD≡t
(−1)yk−xkG(y, x; U)
2
HS.
(3)
Recall the chiral condensate Σ(U) :=
1
NV Tr G(U) = m PNτ−1
t=0
Cπ(t, 0; U) ∈(0, 1/m] and the exact
one-parameter temporal Combes–Thomas envelope [3]
Φ(d, m) :=
inf
0≤α<arcsinh m
e−αd
m −sinh α
(d ∈Z≥0, m > 0).
(4)
Theorem 2.1 (All-coupling momentum dominance, splitting identity, Parseval sum rule, and
susceptibility sandwich). Let D ≥2, N ≥2, Ns, Nτ ≥4 even, m > 0, β ≥0, and Nf ∈Z≥0. For
every U ∈SU(N)|E|, every t ∈{0, . . . , Nτ −1}, and every p ∈Bs:
(1) (Time-reversal symmetry and zero-momentum dominance.) Ccos
π (Nτ−t, p; U) = Ccos
π (t, p; U)
and
Ccos
π (t, p; U)
 ≤Cπ(t, 0; U) ≤Φ(d(t), m)2.
(5)
(2) (Exact operator-norm splitting representation and corner identity.)
∆π(t, p; U) =
2
NV
X
yD−xD≡t
sin2
p · (y −x)
2

∥G(y, x; U)∥2
HS =
1
2NV
Nτ−1
X
τ=0
Πτ+t
 G(U)−Gp(U)

Πτ

2
HS ≥0,
(6)
and at every Brillouin-zone corner p = πˆek (k ∈{1, . . . , D−1}), Ccos
π (t, πˆek; U) ≡Cρk(t; U).
(3) (Exact Parseval point-to-point sum rule.)
1
Vs
X
p∈Bs
Ccos
π (t, p; U) = Cpt
π (t; U) ≥0,
Nτ−1
X
t=0
Cpt
π (t; U) ≤Σ(U)
m
≤1
m2 .
(7)
(4) (Configuration-wise momentum-susceptibility Ward sandwich.)
0 ≤
Nτ−1
X
t=0
∆π(t, p; U) ≤bp1(p)2
2m3
Σ(U) ≤bp1(p)2
2m4 ,

1 −bp1(p)2
2m2
 Σ(U)
m
≤χπ(p; U) ≤Σ(U)
m
. (8)
Proof. (1) By γ5-Hermiticity, ∥G(x, y; U)∥HS = ∥G(y, x; U)∥HS, so swapping (x, y) 7→(y, x) in (1)
yields Ccos
π (Nτ −t, p; U) = Ccos
π (t, p; U). Since | cos(p · (y −x))| ≤1, |Ccos
π (t, p; U)| ≤Cπ(t, 0; U).
For any 0 ≤α < arcsinh m and fixed slice τ, define the temporal weight Wα(x) := eαρ(xD) with
1-Lipschitz periodic distance ρ(u) := min(|u −τ|, Nτ −|u −τ|) (ρ(τ) = 0, ρ(τ + t) = d(t)). Conju-
gation WαDW −1
α
multiplies forward temporal hops by e−α(ρ(xD+1)−ρ(xD)) and backward temporal


4
LLUÍS ERIKSSON
hops by e+α(ρ(xD)−ρ(xD−1)), leaving Re(WαDW −1
α ) ⪰(m−sinh α)I > 0 and hence ∥WαGW −1
α ∥op ≤
(m −sinh α)−1.
Therefore ∥Πτ+tGΠτ∥op = e−αd(t)∥Πτ+t(WαGW −1
α )Πτ∥op ≤Φ(d(t), m), and
Cπ(t, 0; U) =
1
NV
P
τ ∥Πτ+tGΠτ∥2
HS ≤
1
NV
P
τ(NVs)Φ(d(t), m)2 = Φ(d(t), m)2.
(2) Since 1 −cos θ = 2 sin2(θ/2) = 1
2|1 −e−iθ|2 and (G −Gp)(y, x) = (1 −e−ip·(y−x))G(y, x), (6)
follows immediately.
At p = πˆek, cos(π(yk −xk)) = (−1)yk−xk, matching the local staggered
vector-meson Wick phase ζρk(y)ζρk(x)ϵ(y)ϵ(x) = (−1)yk−xk.
(3) Character orthogonality on TD−1
Ns
gives 1
Vs
P
p∈Bs cos(p·(y−x)) = δy,x, yielding 1
Vs
P
p Ccos
π (t, p; U) =
Cpt
π (t; U) ≥0. Since Cpt
π (t; U) ≤Cπ(t, 0; U) termwise and P
t Cπ(t, 0; U) =
1
NV Tr(G†G) = Σ(U)
m
≤
1
m2 (from D† + D = 2mI =⇒G + G† = 2mG†G), (7) follows.
(4) Summing (6) over t = 0, . . . , Nτ −1 gives P
t ∆π(t, p; U) =
1
2NV ∥G−Gp∥2
HS. By the resolvent
identity, G −Gp = G(Dp −D)Gp (Dp := P †
pDPp). Because Pp commutes with mI and DD while
multiplying forward/backward hops along spatial axis µ < D by e±ipµ,
∥Dp −D∥op ≤
D−1
X
µ=1
1
2

|eipµ −1| + |e−ipµ −1|

= 2
D−1
X
µ=1
sin pµ
2
 = bp1(p).
Combining ∥G∥op ≤1
m and ∥Gp∥2
HS = ∥G∥2
HS = NV
m Σ(U) yields
Nτ−1
X
t=0
∆π(t, p; U) =
1
2NV ∥G(Dp −D)Gp∥2
HS ≤bp1(p)2
2m3 Σ(U) ≤bp1(p)2
2m4 .
Substituting χπ(p; U) = Σ(U)
m
−P
t ∆π(t, p; U) proves (8).
□
3. Exact Rational 2D Momentum Correlators and Asymmetric Dispersion
Crossover
On the 2D free torus TNs × TNτ (U ≡IN, Ns, Nτ ≥4 even, m > 0), let qj := 2πj/Ns (j =
0, . . . , Ns −1), mj :=
q
m2 + sin2 qj, µj := arcsinh mj, and ωr := (2r+1)π
Nτ
(r = 0, . . . , Nτ −1).
Define the even-t and odd-t anti-periodic temporal Matsubara Green’s functions
Ft(mj) := 1
Nτ
Nτ−1
X
r=0
eiωrt
m2
j + sin2 ωr
(t even),
Ht(mj) := 1
Nτ
Nτ−1
X
r=0
i sin ωr eiωrt
m2
j + sin2 ωr
(t odd).
(9)
Let Tk(x), Uk(x) be Chebyshev polynomials of the first and second kind, and define the odd-index
Chebyshev sequences sb(x) := sinh((2b + 1)µ)/ sinh µ (s0 = 1, s1 = 2x + 1, sb = 2xsb−1 −sb−2) and
ca(x) := cosh((2a + 1)µ)/ cosh µ (c0 = 1, c1 = 2x −1, ca = 2xca−1 −ca−2) at x := cosh(2µj) =
1 + 2m2
j.
Theorem 3.1 (Exact rational 2D momentum correlators, odd-t symmetry, and asymmetric disper-
sion crossover). Let Ns, Nτ ≥4 be even (K := Nτ/2), m > 0, and p = 2πn/Ns (n ∈{0, . . . , Ns−1}).


MOMENTUM-PROJECTED MESON CORRELATORS AND LATTICE DISPERSION BOUNDS
5
(1) (Purely rational Matsubara Green’s functions.) Writing d := d(t), r := K −d, and xj :=
1 + 2m2
j:
Ft(mj) = sgnt
sinh(rµj)
mj
q
m2
j + 1 cosh(Kµj)
=













0
(r = 0),
sgnt
2Ur/2−1(xj)
TK/2(xj)
(K even, r ≥2),
sgnt
s(r−1)/2(xj)
(1 + m2
j) c(K−1)/2(xj)
(K odd),
(10)
Ht(mj) = −
cosh(rµj)
q
m2
j + 1 cosh(Kµj)
=









−c(r−1)/2(xj)
TK/2(xj)
(K even),
−
Tr/2(xj)
(1 + m2
j) c(K−1)/2(xj)
(K odd),
(11)
where sgnt = +1 if t = 0 or 0 < t < K, sgnt = −1 if t > K, and sgnK = 0.
(2) (Exact 2D momentum convolution and odd-t Brillouin-zone reflection symmetry.)
C2D
π (t, p) =













1
Ns
Ns−1
X
j=0
 m2 + sin qj sin qj+n

Ft(mj)Ft(mj+n)
(t even),
1
Ns
Ns−1
X
j=0
Ht(mj)Ht(mj+n)
(t odd).
(12)
In particular, for every odd t, C2D
π (t, π −p) ≡C2D
π (t, p) identically across the full Brillouin
zone. For Ns ∈{4, 6} (all n) and Ns = 8 (even n), C2D
π (t, p) ∈Q for every m ∈Q>0,
yielding at (m, Ns, Nτ) = ( 1
2, 6, 6) the exact checkpoints C2D
π (0, p) ∈{ 27
50, 7
20, 21
200, 1
20} (p =
0, π
3 , 2π
3 , π), C2D
π (1, π
3 ) = C2D
π (1, 2π
3 ) =
3
20, C2D
π (3, π
3 ) =
3
100, and exact Parseval sums
Cpt,2D
π
(t) = 1
4, 4
25,
1
100, 1
25 (t = 0, 1, 2, 3).
(3) (Discrete dispersion threshold and exact asymmetric crossover at p = π/2.) For fixed even
Ns ≥4, the Nτ →∞exponential decay rate of C2D
π (t, p) along odd t (and lim inft→∞(−1
t ln |C2D
π (t, p)|)
over all t) is E2D
thr(p; m, Ns) = min0≤j<Ns(µj + µj+n).
(On even t, the prefactor m2 +
sin qj sin qj+n in (12) can vanish at symmetric minimizers when m = | sin(p/2)| and −p/2 ∈
2π
Ns Z, e.g. (Ns, p, m) = (12, π/3, 1
2), causing the even-t subsequence to decay at the next-
lowest mode sum.) In the infinite-spatial-volume limit (Ns →∞), the continuum-spatial
threshold E2D
thr(p; m) := minq∈[0,2π)(µ(q)+µ(q+p)) satisfies E2D
thr(p; m) ≤min(Esym(p; m), Easym(p; m))
with Esym(p; m) := 2 arcsinh
p
m2 + min(sin2(p/2), cos2(p/2)) and Easym(p; m) := arcsinh(m)+
arcsinh
p
m2 + sin2 p. Moreover, at the Brillouin-zone midpoint p = π/2, the asymmetric
one-rest-quark state is the unique global minimum for every m > 0:
E2D
thr
  π
2 ; m

= arcsinh(m) + arcsinh
p
m2 + 1 < 2 arcsinh
q
m2 + 1
2 = Esym
  π
2 ; m

(∀m > 0).
(13)
Proof. (1) Writing G1D
t (mj) := (D−1
1D)0,t =
1
Nτ
PNτ−1
r=0
eiωrt
mj−i sin ωr for the 1D anti-periodic staggered
resolvent on TNτ , we have Ft(mj) = m−1
j
Re G1D
t (mj) for even t and Ht(mj) = G1D
t (mj) < 0 for
odd t (opposite in sign to (D−1
1D)t,0), yielding the hyperbolic formulas. Substituting sinh(2bµ) =
2 sinh µ cosh µ Ub−1(x), cosh(2aµ) = Ta(x), and cosh2 µj = 1 + m2
j eliminates all square roots and
yields (10)–(11).
(2) Under spatial Fourier transform, η2(x) = (−1)x couples momentum qj to qj +π (sin(qj +π) =
−sin qj), block-diagonalizing D into 2 × 2 blocks
  m+i sin qj
i sin ωr
i sin ωr
m−i sin qj

of determinant m2
j + sin2 ωr.
Inverting and transforming back to position space gives, for y2 −x2 = t ≥0 (while for y2 −x2 = t−


6
LLUÍS ERIKSSON
Nτ < 0, temporal anti-periodicity multiplies G(y, x) by −1, which cancels in |G(y, x)|2), G(y, x) =
1
Ns
P
j eiqj(y1−x1)(m −i sin qj)Ft(mj) for even t and G(y, x) = −(−1)x1 1
Ns
P
j eiqj(y1−x1)Ht(mj) for
odd t. Applying Parseval’s theorem to P
y1−x1 cos(p(y1 −x1))|G(y, x)|2 (dropping the imaginary
cross term im(sin qj+n −sin qj) upon taking the real part) yields (12). For odd t, since sin2(qj +
π −p) = sin2(qj −p), reindexing qj 7→−qj yields C2D
π (t, π −p) = C2D
π (t, p). Evaluating (10)–(12) at
(m, Ns, Nτ) = ( 1
2, 6, 6) (m2
j ∈{ 1
4, 1}, F0 ∈{ 8
5, 7
10}, F2 ∈{ 2
5, 1
10}, H1 ∈{−3
5, −3
10}, H3 ∈{−2
5, −1
10})
produces all stated rational checkpoints and Parseval averages.
(3) As Nτ →∞at fixed t, |Ft(mj)|, |Ht(mj)| ≍e−µjt; for odd t, Ht(mj) < 0 everywhere so every
minimizer contributes strictly positively to (12), fixing the odd-t decay rate (and the overall lim inf)
at min0≤j<Ns(µj + µj+n). Evaluating µ(q) + µ(q + p) at q = −p
2, π−p
2
and q = 0 gives the upper
bound min(Esym, Easym). At p = π/2, sin2(q +π/2) = cos2 q = 1−sin2 q; letting u := sin2 q ∈[0, 1],
the function f(u) := arcsinh
√
m2 + u has f′(u) =
1
2
√
m2+u
√
1+m2+u > 0 and f′′(u) < 0 for all
u ≥0 and m > 0. Hence u 7→f(u) + f(1 −u) is strictly concave on [0, 1]: its unique global
minimum is achieved at the asymmetric endpoints u ∈{0, 1} (q ∈{0, π
2 , π, 3π
2 }), while the equal-
momentum points u = 1
2 (q ∈{ π
4 , 3π
4 , 5π
4 , 7π
4 }) are the global maxima, proving (13) identically for
every m > 0.
□
4. Uniform-in-p 4 arcsinh(m) 4D Bakry–Émery Concentration
Equip SU(N)|E| in D = 4 dimensions (Ns, Nτ ≥4 even) with the bi-invariant Hilbert–Schmidt
product metric ⟨X, Y ⟩HS := Tr(X†Y ) on su(N), for which RicHS =
N
2 I.
Along any geodesic
Ue(s) = esηeUe, each link touches 6 elementary plaquettes in 4D (4 distinct links per plaquette
for Ns, Nτ ≥4), giving | HessHS SW (η, η)| ≤24γN∥η∥2
HS, while for SF (U) = −Nf ln det D(U),
the sharp nearest-neighbor γ5-parity bound ∥G(x + ˆµ, x)∥op ≤
1
2m (from ϵ(x + ˆµ) = −ϵ(x) so
Godd = −Dhop(m2 −D2
hop)−1 has norm ≤supλ≥0
λ
m2+λ2 =
1
2m) gives | Tr(GD′′[η])| ≤
1
2m∥η∥2
HS and
| Tr((GD′[η])2)| ≤
1
2m2 ∥η∥2
HS, yielding the Bakry–Émery curvature lower bound
RicHS + HessHS(SW + SF ) ⪰κQCDI,
κQCD := N
1
2 −24γ

−Nf
m + 1
2m2 .
(14)
For d ∈Z≥0, m > 0, and 0 < α < arcsinh m, set Mα := (m −sinh α)−1, S0(d, α) := d + 1 +
2
e2α−1,
and the exact universal-in-Nτ circle Schur supremum ST(d, α) := max(2d, S0(d, α)), and define the
distance-dependent 4D gradient constant
B(d, m) := min
 2
m6 ,
inf
0<α<arcsinh m 2
 1 + 2e2α
M6
αe−4αdST(d, α)2

.
(15)
Theorem 4.1 (Uniform-in-p exponentially distance-decaying 4D Bakry–Émery concentration).
Let D = 4, N ≥2, Ns, Nτ ≥4 even, m > 0, β ≥0, and Nf ∈Z≥0.
(1) (Uniform-in-p Hilbert–Schmidt gradient ceilings.)
For every U ∈SU(N)|E|, every t ∈
{0, . . . , Nτ −1}, and every spatial momentum p ∈Bs,
∇HSCcos
π (t, p; U)
2
HS ≤B(d(t), m)
NV
,
∇HS∆π(t, p; U)
2
HS ≤4B(d(t), m)
NV
.
(16)
In particular, B(d, m) decays exponentially in d = d(t) at asymptotic rate 4 arcsinh(m).
(2) (Volume-independent variance and sub-Gaussian Herbst concentration.) If κQCD > 0, then
for every p ∈Bs, every t ∈{0, . . . , Nτ −1}, and every δ > 0,
VarµQCD
 Ccos
π (t, p)

≤B(d(t), m)
κQCD NV ,
µQCD
Ccos
π (t, p; U)−⟨Ccos
π (t, p)⟩
 ≥δ

≤2 exp
 −cHNV δ2
,
(17)
with Herbst rate cH :=
κQCD
2B(d(t),m) (and VarµQCD(∆π(t, p)) ≤4B(d(t),m)
κQCDNV , Herbst rate cH/4).


MOMENTUM-PROJECTED MESON CORRELATORS AND LATTICE DISPERSION BOUNDS
7
Proof. (1) Along any tangent vector η = (ηsp, ηtmp) ∈su(N)|E|, dD[η]† = −dD[η], dG = −G(dD)G,
and d(G†) = +G†(dD)G†. Differentiating (1) produces two traces; applying γ5-Hermiticity (ϵG†ϵ =
G, ϵ dD[η] ϵ = −dD[η], ϵPpϵ = Pp, ϵΠτϵ = Πτ) to the second trace transforms Tr( ˜K(−)
t,p dD[η]) into
−Tr(K(−)
t,p dD[η]) via ϵ( ˜K(−)
t,p )†ϵ = K(−)
t,p , yielding
dCcos
π (t, p)[η] = −1
NV Re Tr
 Kt,p dD[η]

,
Kt,p := K(+)
t,p + K(−)
t,p ,
(18)
where K(+)
t,p := PNτ−1
τ=0
GΠτPpG†Πτ+tP †
pG and K(−)
t,p := PNτ−1
τ=0
GΠτ+tP †
pG†ΠτPpG.
For the distance-independent ceiling 2/m6, write K(+)
t,p = GMt,pG with Mt,p := P
τ ΠτPpG†Πτ+tP †
p.
Because distinct τ occupy mutually orthogonal row- and column-slice blocks and Pp is unitary,
∥Mt,p∥2
HS = P
τ ∥ΠτG†Πτ+t∥2
HS = NV Cπ(t, 0; U) ≤
NV
m2 , so ∥Kt,p∥HS ≤2∥G∥2
op∥Mt,p∥HS ≤
2
m3
√
NV . Since ∥dD[η]∥2
HS = 1
2∥η∥2
HS, Cauchy–Schwarz gives ∥∇HSCcos
π (t, p)∥2
HS ≤
2
m6NV .
For the exponentially decaying bound, fix 0 < α < arcsinh m and let d := d(t) ≥1 (for d = 0,
2/m6 already applies). Because Pp is unitary and commutes with every temporal weight Wα(x4),
Combes–Thomas conjugation gives ∥ΠuGΠv∥op, ∥ΠuPpG†Πv∥op ≤Mαe−α dist(u,v) for all time slices
u, v ∈TNτ (where dist(u, v) := min(|u−v|, Nτ −|u−v|)). Consider a spatial-link diagonal time-slice
block (u, u) of K(+)
t,p :
ΠuK(+)
t,p Πu

HS ≤
Nτ−1
X
τ=0
∥ΠuGΠτ∥op ∥ΠτPpG†Πτ+t∥op ∥Πτ+tP †
pGΠu∥HS
≤M3
αe−αdp
NVs
Nτ−1
X
τ=0
e−α(dist(u,τ)+dist(τ+t,u)).
Write Nτ = 2d + 2L with integer L ≥0, and let r(τ) := dist(u, τ) + dist(τ + t, u) −d ≥0
and f(L) := PNτ−1
τ=0
e−αr(τ).
When L = 0 (Nτ = 2d, antipodal t = d), every slice satisfies
r(τ) = 0, giving f(0) = 2d.
When L ≥1, the shortest arc between u and u −t has d + 1
slices with r = 0, the antipodal arc has d + 1 slices with r = 2L, and each intermediate step
1 ≤k ≤L−1 has two slices with r = 2k, yielding f(L) = (d+1)(1+e−2αL)+2 PL−1
k=1 e−2αk. Hence
f(L+1)−f(L) = e−2αL (d+1)e−2α−(d−1)

has constant sign for all L ≥1: if (d+1)e−2α ≤d−1,
then f(L) decreases for L ≥1 with f(1) = (d + 1)(1 + e−2α) ≤2d = f(0); otherwise f(L) increases
to limL→∞f(L) = S0(d, α). Therefore, uniformly over every even Nτ ≥2d,
Nτ−1
X
τ=0
e−α(dist(u,τ)+dist(τ+t,u)) = e−αdf(L) ≤e−αd max
 2d, S0(d, α)

= e−αdST(d, α),
giving ∥ΠuKt,pΠu∥HS ≤2M3
αe−2αdST(d, α)√NVs (combining K(+)
t,p and K(−)
t,p ). For temporal links
connecting adjacent slices u and u + 1, the triangle inequality dist(τ + t, u + 1) ≥dist(τ +
t, u) −1 (on ΠuK(+)
t,p Πu+1) and dist(u + 1, τ) ≥dist(u, τ) −1 (on Πu+1K(+)
t,p Πu, and symmet-
rically for K(−)
t,p ) introduces at most a factor eα, so both off-diagonal blocks ∥ΠuKt,pΠu+1∥HS
and ∥Πu+1Kt,pΠu∥HS are bounded by 2eαM3
αe−2αdST(d, α)√NVs. For each time slice u, the spa-
tial block pairs with ∥dDsp,u∥HS =
1
√
2∥ηsp,u∥HS, whereas both forward and backward temporal
blocks dD+
tmp,u = ΠudD[ηtmp]Πu+1 and dD−
tmp,u = Πu+1dD[ηtmp]Πu (each of Hilbert–Schmidt
norm 1
2∥ηtmp,u∥HS) depend on the same temporal tangent vector ηtmp,u; adding their magnitudes
before squaring yields
Re Tr(Kt,p dDtmp,u)
 ≤
1
2 · 2eα + 1
2 · 2eα

M3
αe−2αdST(d, α)
p
NVs ∥ηtmp,u∥HS,


8
LLUÍS ERIKSSON
whose square carries coeﬀicient 4e2α (rather than 2e2α). Summing orthogonal spatial and temporal
link-slice squares over u = 0, . . . , Nτ −1 and dividing by (NV )2 yields
∇HSCcos
π (t, p; U)
2
HS ≤2
 1 + 2e2α
M6
αe−4αdST(d, α)2
NV
.
Minimizing over α ∈(0, arcsinh m) and combining with 2/m6 proves the first inequality in (16);
the second follows from ∆π = Cπ(t, 0) −Ccos
π (t, p) via ∥a −b∥2 ≤2∥a∥2 + 2∥b∥2.
(2) Under κQCD > 0, the Bakry–Émery Poincaré and Herbst inequalities [2, 9] applied to (16)
give (17).
□
5. Certified 140-Digit Benchmarks and Diagnostics
All 24 benchmark rows across Tables 1–3 are certified via exact rational Chebyshev arithmetic
(fractions.Fraction) and true 140-digit purely algebraic interval arithmetic (mpmath.iv with
mp.mp.dps = mp.iv.dps = 140, zero special functions, zero quadrature, zero float() rounding;
logarithms and arcsinh evaluated via repeated interval square-root argument reduction and Taylor
series with explicit remainder bounds).
Table 1. Certified exact rational 2D momentum-projected correlators C2D
π (t, p),
splittings ∆2D
π (t, p), and all-coupling Combes–Thomas ceilings Φ(d(t), m)2 (Theo-
rems 2.1 and 3.1). Rows 5–6 exhibit exact odd-t reflection equality C(1, π/3) =
C(1, 2π/3) = 3/20.
Row
(m, Ns, Nτ, t, p)
Exact C2D
π (t, p)
Bracket [L, U]
∆2D
π (t, p)
Φ(d, m)2 ≤
1
(1/2, 6, 6, 0, 0)
27/50
[0.540000, 0.540000]
[0.000000, 0.000000]
4.000000
2
(1/2, 6, 6, 0, π/3)
7/20
[0.350000, 0.350000]
[0.190000, 0.190000]
4.000000
3
(1/2, 6, 6, 0, 2π/3)
21/200
[0.105000, 0.105000]
[0.435000, 0.435000]
4.000000
4
(1/2, 6, 6, 0, π)
1/20
[0.050000, 0.050000]
[0.490000, 0.490000]
4.000000
5
(1/2, 6, 6, 1, π/3)
3/20
[0.150000, 0.150000]
[0.030000, 0.030000]
4.000000
6
(1/2, 6, 6, 1, 2π/3)
3/20
[0.150000, 0.150000]
[0.030000, 0.030000]
4.000000
7
(1/2, 6, 6, 2, π/3)
1/100
[0.010000, 0.010000]
[0.010000, 0.010000]
4.000000
8
(1/2, 6, 6, 3, π/3)
3/100
[0.030000, 0.030000]
[0.030000, 0.030000]
3.325500
9
(1/2, 8, 8, 1, π/2)
23224/174041
[0.133439, 0.133440]
[0.024981, 0.024982]
4.000000
10
(1, 6, 6, 1, π/3)
531/9680
[0.054855, 0.054856]
[0.003037, 0.003038]
1.000000
Table 2. Certified 2D dispersion benchmarks: exact ratio C(1, p)/C(3, p), two-step
effective energy Eeﬀ=
1
2 ln(C(1, p)/C(3, p)), discrete infinite-Nτ odd-t threshold
E2D
thr(p; m, Ns) (matching the asymmetric threshold (13) at p = π/2), and suscepti-
bility ratio χπ(p)/χπ(0) vs. Theorem 2.1(4) lower bound 1 −bp2
1/(2m2).
Row
(m, Ns, Nτ, p)
C(1, p)/C(3, p)
Eeﬀ
E2D
thr
χπ(p)/χπ(0)
LB ≥
1
(1/2, 6, 6, 0)
3/1
[0.549306, 0.549307]
[0.962423, 0.962424]
[1.000000, 1.000000]
1.000000
2
(1/2, 6, 6, π/3)
5/1
[0.804718, 0.804719]
[1.362585, 1.362586]
[0.700000, 0.700000]
−1.000000
3
(1/2, 8, 8, π/2)
5806/429
[1.302595, 1.302596]
[1.443635, 1.443636]
[0.522079, 0.522080]
−3.000000
4
(1, 6, 6, π/3)
59/4
[1.345621, 1.345622]
[1.973695, 1.973696]
[0.847457, 0.847458]
0.500000
5
(1, 8, 8, π/2)
42031/897
[1.923553, 1.923554]
[2.027589, 2.027590]
[0.733293, 0.733294]
0.000000
6
(2, 6, 6, π/3)
395/4
[2.296295, 2.296296]
[2.964759, 2.964760]
[0.946835, 0.946836]
0.875000


MOMENTUM-PROJECTED MESON CORRELATORS AND LATTICE DISPERSION BOUNDS
9
Table 3. Certified 4D Bakry–Émery uniform-in-p concentration benchmarks (The-
orem 4.1, evaluated on the rational grid s = sinh α =
k
40m, k ∈{1, . . . , 39}):
curvature κQCD, variance ceiling NV VarµQCD(Ccos
π (t, p)) ≤B(d, m)/κQCD, Herbst
rate cH = κQCD/(2B(d, m)), and sharpening gain G := (2/m6)/B(d, m) over the
distance-independent ceiling.
Row
(N, Nf, m, d, γ)
κQCD ≥
NV Var(Ccos
π ) ≤
cH ≥
Gain G ≥
1
(3, 2, 2, 2, 1/200)
0.390000
8.013 × 10−2
6.239 × 100
1.000 × 100×
2
(3, 2, 2, 4, 1/200)
0.390000
1.637 × 10−3
3.055 × 102
4.896 × 101×
3
(3, 2, 3, 2, 1/200)
0.695555
3.945 × 10−3
1.267 × 102
1.000 × 100×
4
(3, 2, 3, 4, 1/200)
0.695555
6.287 × 10−7
7.953 × 105
6.273 × 103×
5
(3, 2, 3, 6, 1/200)
0.695555
7.135 × 10−12
7.007 × 1010
5.528 × 108×
6
(3, 2, 4, 4, 1/100)
0.467500
4.071 × 10−9
1.228 × 108
2.565 × 105×
7
(3, 2, 4, 6, 1/100)
0.467500
4.995 × 10−15
1.001 × 1014
2.091 × 1011×
8
(2, 2, 3, 4, 1/100)
0.075555
5.788 × 10−6
8.639 × 104
6.273 × 103×
p
E(p)
0
π
3
π
2
2π
3
π
0.8
1.0
1.2
1.4
1.6
1.8
Esym
Easym
E2D
thr
(a) 2D dispersion crossover (m = 1
2)
d(t)
log10(B/κQCD)
0
1
2
3
4
5
6
-16
-12
-8
-4
0
m = 2
m = 3
m = 4
(b) 4D SU(3) variance (γ =
1
200)
Figure 1. Diagnostic benchmarks for Theorems 3.1 and 4.1. (a) Exact 2D dis-
persion threshold E2D
thr(p; 1
2) across the Brillouin zone p ∈[0, π]: near p = π/2,
strict concavity drives an asymmetric crossover where the one-rest-quark threshold
Easym(π/2) ≈1.4436 strictly beats the equal-momentum state Esym(π/2) ≈1.5668.
(b) Log-scale 4D SU(3) (Nf = 2, γ = 1/200) uniform-in-p Bakry–Émery vari-
ance ceiling B(d, m)/κQCD vs. distance-independent ceiling (dashed for m = 4),
illustrating 4 arcsinh(m) exponential sharpening whose γ-independent gain G =
(2/m6)/B(d, m) exceeds 5.528×108× at (m, d) = (3, 6) and 2.091×1011× at (m, d) =
(4, 6).
6. Reproducibility, Independent Verification, and Physical Scope
(1) Exact rational and 140-digit algebraic certification: Running the script certify_meson_dispersion
regenerates certs_meson_dispersion.json (all 24 rows of Tables 1–3) via exact Cheby-
shev rationals (fractions.Fraction) and true 140-digit purely algebraic interval arith-
metic (mp.mp.dps = mp.iv.dps = 140, zero special functions, zero quadrature, exact in-
teger outward rounding; Table 3 evaluates (15) on the rational grid s = sinh α =
k
40m,
k ∈{1, . . . , 39}).
(2) Independent 4/4 numerical and 4D SU(3) finite-difference verification: Running
pytest -q tests/test_meson_dispersion.py passes all 4/4 tests: (i) direct 2D matrix


10
LLUÍS ERIKSSON
inversion for all 10 Table 1 rows and exact Parseval point-to-point sums (1/4, 4/25, 1/100, 1/25)
to < 10−12; (ii) independent verification of all 6 Table 2 dispersion and susceptibility-
sandwich benchmarks; (iii) exact 4D SU(3) checks of the operator splitting identity (6), the
susceptibility sandwich (8), and central finite-difference link gradients at non-zero momen-
tum p = (π/2, 0, 0) matching (18) to < 10−10; and (iv) independent 100-digit recomputa-
tion of Tables 2–3 together with direct verification of the universal circle Schur supremum
ST(d, α) across even Nτ ∈{4, 6, 8, 10, 12, 20}.
(3) Standalone zero-axiom Lean 4.36.0 checking: Running generate_lean.py followed
by lean -DwarningAsError=true on lean/MesonDispersionCerts.lean passes with 0
warnings, 0 sorry, and 0 axioms across all 4 theorems (#print axioms reports does not
depend on any axioms for every theorem). We explicitly state the formalization boundary:
MesonDispersionCerts.lean mechanically certifies the 24 exported discrete inequalities
via definitional reflection (rfl), whereas the analytic derivations of Theorems 2.1, 3.1,
and 4.1 are proved in Sections 2–4.
(4) Physical scope boundaries: Theorem 2.1 holds at all β ≥0 and Nf ∈Z≥0 (unrooted
staggered fields). Theorem 3.1 studies the 2D free staggered theory without gauge interac-
tions, where the two-quark threshold governs the dispersion relation rather than a confined
single-pion bound state. Theorem 4.1(1) holds at every β ≥0 and Nf ≥0, whereas the
Bakry–Émery concentration bounds of Theorem 4.1(2) require κQCD > 0 (which holds for
every m > 0 whenever γ < 1/48 at Nf = 0, and imposes a heavy-quark threshold at Nf ≥1,
e.g. m > 1.474 at N = 3, Nf = 2, γ = 1/200); extending uniform-in-p non-perturbative con-
centration bounds into weak-coupling continuum lattice QCD remains open.
References
[1] R. Altmeyer, K. D. Born, M. Göckeler, R. Horsley, E. Laermann, and G. Schierholz. The hadron spectrum in
QCD with dynamical staggered fermions. Nuclear Physics B, 389(2):445–510, 1993.
[2] Dominique Bakry, Ivan Gentil, and Michel Ledoux. Analysis and Geometry of Markov Diffusion Operators.
Springer, 2014.
[3] J. M. Combes and L. Thomas. Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators.
Communications in Mathematical Physics, 34(4):251–270, 1973.
[4] Thomas DeGrand and Carleton DeTar. Lattice Methods for Quantum Chromodynamics. World Scientific, 2006.
[5] Christof Gattringer and Christian B. Lang. Quantum Chromodynamics on the Lattice: An Introductory Presen-
tation. Springer, 2010.
[6] Maarten F. L. Golterman. Staggered mesons. Nuclear Physics B, 273(3–4):663–676, 1986.
[7] Gregory W. Kilcup and Stephen R. Sharpe. A tool kit for staggered fermions. Nuclear Physics B, 283:493–550,
1987.
[8] John Kogut and Leonard Susskind. Hamiltonian formulation of Wilson’s lattice gauge theories. Physical Review
D, 11(2):395–408, 1975.
[9] Michel Ledoux. The Concentration of Measure Phenomenon. American Mathematical Society, 2001.
[10] Martin Lüscher. Two-particle states on a torus and their relation to the scattering matrix. Nuclear Physics B,
354(2–3):531–578, 1991.
[11] István Montvay and Gernot Münster. Quantum Fields on a Lattice. Cambridge University Press, 1994.
[12] Don Weingarten. Mass inequalities for QCD. Physical Review Letters, 51(20):1830–1833, 1983.
[13] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science
URL: https://airr.science/papers/ARR-2026-0XC8YP5EVA8HWV0M/
