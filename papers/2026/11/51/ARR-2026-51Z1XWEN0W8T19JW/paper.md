# Exact Non-Perturbative Bounds for Lattice QCD Vector-Meson (rho) Correlators and Pseudoscalar-Vector Weingarten Splittings: All-Coupling Parity-Block Envelopes, Exact 2D and 1D SU(2)/SU(3) Algebraic Solutions, and Exponentially Distance-Decaying 4D Bakry-Emery Concentration

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-51Z1XWEN0W8T19JW` (v1)  
**Canonical PDF SHA-256:** `97bc31c3a0019408f05cd376c218b27ad9e43e51ffc16ca62b11a931d8d39bbd`

---

EXACT NON-PERTURBATIVE BOUNDS FOR LATTICE QCD
VECTOR-MESON (ρ) CORRELATORS AND PSEUDOSCALAR–VECTOR
WEINGARTEN SPLITTINGS: ALL-COUPLING PARITY-BLOCK
ENVELOPES, EXACT 2D AND 1D SU(2)/SU(3) ALGEBRAIC SOLUTIONS,
AND EXPONENTIALLY DISTANCE-DECAYING 4D BAKRY–ÉMERY
CONCENTRATION
LLUÍS ERIKSSON
Abstract. We establish three cluster-expansion-free non-perturbative theorems for flavor-non-
singlet local staggered vector-meson (ρk) correlators Cρk(t; U), Goldstone pseudoscalar (π) dom-
inance, and pseudoscalar–vector Weingarten splittings ∆π−ρk(t; U) := Cπ(t; U) −Cρk(t; U) in
SU(N) lattice QCD (N ≥2) on D-dimensional even periodic-spatial / anti-periodic-temporal
tori Λ = TD−1
Ns
× TNτ (Ns, Nτ ≥4, bare quark mass m > 0).
First, at every gauge coupling
β ≥0 and flavor number Nf ≥0, we prove configuration-wise Weingarten dominance |Cρk(t; U)| ≤
Cπ(t; U) ≤Φ(d(t), m)2 (with d(t) := min(t, Nτ −t) and Φ the exact one-parameter Combes–Thomas
envelope), identify ∆π−ρk(t; U) identically as twice the odd-parity spatial-displacement block sum
2
NV
∑
yD−xD≡t, xk̸≡yk (mod 2) ∥G(y, x; U)∥2
HS ≥0, and establish the exact susceptibility Ward hier-
archy ∑Nτ −1
t=0
Cρk(t; U) ≤∑Nτ −1
t=0
Cπ(t; U) = Σ(U)/m ≤1/m2. Second, we derive purely algebraic
closed forms in two benchmark settings: (i) in 2D free staggered theory (Ns ∈{4, 6, 8, 12}), 2 × 2
Brillouin-zone folding proves exact odd-t equality C2D
ρ1 (t) ≡C2D
π (t) together with exact even-t
splitting driven by (m2 −sin2 pj)/(m2 + sin2 pj), exhibiting a light-quark sign change of C2D
ρ1 (0) at
m∗≈0.3799 (Ns = 6, Nτ = 8); and (ii) in 1D anti-periodic SU(2) and SU(3) lattice QCD with
Nf = 2 dynamical staggered flavors, exact rational Weyl polynomials yield closed-form ⟨C1D
π (t)⟩.
Third, in 4D strong-coupling Bakry–Émery lattice QCD (κQCD := N( 1
2 −24γ) −Nf m+1
2m2 > 0, γ :=
β/N 2), two-sided temporal Combes–Thomas conjugation proves monotone exponential gradient de-
cay ∥∇HSCπ(t)∥2
HS, ∥∇HSCρk(t)∥2
HS ≤B(t, m)/(NV ) and ∥∇HS∆π−ρk(t)∥2
HS ≤4B(t, m)/(NV ) at
asymptotic rate 4 arcsinh(m), yielding volume-independent variance and sub-Gaussian Herbst con-
centration with certified gains > 1.972×106× at (m, t) = (3, 4) and > 3.694×1011× at (m, t) = (3, 6)
over the distance-independent 6/m6 ceiling. All 24 benchmark rows are certified in 140-digit purely
algebraic interval arithmetic, cross-checked by 4/4 numerical and 4D SU(3) finite-difference tests,
and checked as discrete inequalities in standalone zero-axiom Lean 4.36.0.
1. Introduction and Main Contributions
The mass hierarchy between the lightest pseudoscalar (π) and vector (ρ) mesons is one of the cor-
nerstone non-perturbative phenomena of Quantum Chromodynamics [16, 12, 6]. In his celebrated
QCD inequality paper, Weingarten [15] (followed by Witten [17] and reviewed in [13]) proved that
the positive-definiteness of the fermion determinant at zero chemical potential forces the Euclidean
pion two-point function to dominate every flavor-non-singlet meson correlator configuration-by-
configuration, implying Mρ ≥Mπ in the infinite-volume limit.
For Kogut–Susskind staggered
fermions [10, 9, 7, 8], local single-site meson correlators carry alternating spatial and temporal
taste phases ϕM(x) ∈{±1} that cleanly separate the Goldstone pseudoscalar π (γ5 ⊗ξ5, phase +1)
from the local vector-meson channel ρk (γk ⊗ξk, 1−−in 4D, with oscillating (−1)t opposite-parity
partner γkγ4γ5 ⊗ξkξ4ξ5, 1+−in 4D or scalar 1⊗1 in 2D; spatial Wick phase (−1)xk). Despite their
ubiquity in lattice hadron spectroscopy [5], three quantitative non-perturbative questions remain
under-systematized in closed, cluster-expansion-free form:
Date: November 30, 2026.
1


2
LLUÍS ERIKSSON
(1) What explicit, all-coupling upper envelopes control Cπ(t; U), |Cρk(t; U)|, and the Wein-
garten splitting ∆π−ρk(t; U) := Cπ(t; U) −Cρk(t; U) on finite D-dimensional SU(N) tori,
and what is the exact algebraic structure of ∆π−ρk(t; U)?
(2) What exact purely algebraic (quadratic-radical and rational) benchmarks calibrate Cρk(t)
and ∆π−ρk(t) against Cπ(t) in 2D staggered theory (capturing both odd-t cancellation and
even-t sign flips) and in interacting 1D SU(2)/SU(3) Nf = 2 lattice QCD?
(3) In 4D dynamical SU(N) lattice QCD, do the Monte Carlo estimators Cρk(t; U) and ∆π−ρk(t; U)
satisfy volume-independent variance and sub-Gaussian concentration bounds that sharpen
monotonically and exponentially with Euclidean separation t?
This work answers all three questions without cluster expansions, polymer resummations, or
black-box numerical approximations:
• Theorem 2.1 (All-coupling Weingarten dominance, parity-block identity, and
Combes–Thomas ceilings): At every β ≥0, N ≥2, Nf ≥0, and m > 0, we prove
|Cρk(t; U)| ≤Cπ(t; U) ≤Φ(d(t), m)2, show that ∆π−ρk(t; U) equals twice the odd-parity
spatial-displacement block sum (hence ∆π−ρk(t; U) ≥0 pointwise), and establish the exact
susceptibility Ward hierarchy P
t Cρk(t; U) ≤P
t Cπ(t; U) = Σ(U)/m ≤1/m2.
• Theorem 3.1 (Exact 2D π–ρ1 splitting and exact 1D SU(2)/SU(3) Nf = 2 closed
forms): Via 2 × 2 Brillouin-zone folding we prove C2D
ρ1 (t) ≡C2D
π (t) for every odd t and
derive the exact even-t splitting with mode factor (m2 −sin2 pj)/(m2 + sin2 pj), which is
purely algebraic in quadratic radicals for Ns ∈{4, 6, 8, 12} and predicts a sign reversal of
C2D
ρ1 (0) for light quarks (m < m∗≈0.3799 at Ns = 6, Nτ = 8). Alongside this, exact Weyl
integration on SU(2) and SU(3) yields rational closed forms for the 1D anti-periodic Nf = 2
correlator ⟨C1D
π (t)⟩.
• Theorem 4.1 (Exponentially distance-decaying 4D Bakry–Émery concentra-
tion): Using the unitary invariance of the diagonal spatial-phase matrix Φk = diag((−1)xk)
under temporal Combes–Thomas conjugation, we prove that Cρk(t; U) satisfies the exact
same exponentially decaying Hilbert–Schmidt gradient ceiling B(t, m)/(NV ) as Cπ(t; U)
(and ∆π−ρk(t; U) satisfies 4B(t, m)/(NV )), yielding monotone exponential sharpening at
asymptotic rate 4 arcsinh(m) and a certified gain > 3.694 × 1011× at (m, t) = (3, 6).
Organization. Section 2 sets up the staggered lattice QCD action, local π and ρk correla-
tors, and proves Theorem 2.1. Section 3 proves Theorem 3.1 for the 2D staggered splitting and
1D SU(2)/SU(3) Nf = 2 models. Section 4 proves Theorem 4.1 via Bakry–Émery logarithmic
Sobolev inequalities and two-sided temporal conjugation. Section 5 presents all 24 certified 140-
digit benchmark rows (Tables 1–3) and Figure 1. Section 6 documents full reproducibility, inde-
pendent numerical/finite-difference cross-checks, standalone zero-axiom Lean 4.36.0 checking of the
discrete exported bounds, and physical scope boundaries.
2. Lattice Setup, Staggered π and ρk Correlators, and All-Coupling Envelopes
Let Λ := TD−1
Ns
× TNτ be a D-dimensional hypercubic torus (D ≥2) with even side lengths
Ns, Nτ ≥4, spatial slice volume Vs := ND−1
s
, total volume V := VsNτ, and oriented link set
E := {(x, µ) : x ∈Λ, µ ∈{1, . . . , D}} (|E| = DV ). We write x = (x1, . . . , xD−1, xD) with Euclidean
time coordinate xD ∈{0, . . . , Nτ −1} and periodic temporal distance d(t) := min(t, Nτ −t) for
t ∈{0, . . . , Nτ −1}. Each oriented link carries a gauge variable Uµ(x) ∈SU(N) (N ≥2).
Define the staggered sign factors ηµ(x) := (−1)
∑µ−1
ν=1 xν (with η1(x) ≡1), the anti-periodic
temporal boundary sign σ+
µ (x) := −1 if µ = D and xD = Nτ −1 and σ+
µ (x) := +1 otherwise, and
the site parity operator
ϵ(x) := (−1)
∑D
µ=1 xµ.


VECTOR-MESON (ρ) CORRELATORS AND WEINGARTEN SPLITTINGS
3
For bare quark mass m > 0, the staggered Dirac operator D(U) = mI + Dhop(U) acts on ψ ∈
ℓ2(Λ; CN) by
 D(U)ψ

(x) := mψ(x) + 1
2
D
X
µ=1
ηµ(x)

σ+
µ (x)Uµ(x)ψ(x + ˆµ) −σ−
µ (x)Uµ(x −ˆµ)†ψ(x −ˆµ)

,
(1)
where σ−
µ (x) := σ+
µ (x −ˆµ).
Because Dhop(U)† = −Dhop(U) and ϵDhop(U)ϵ = −Dhop(U), the
spectrum of Dhop(U) is purely imaginary and symmetric around 0 (±iλj, λj ≥0), whence ϵD(U)ϵ =
D(U)†, det D(U) = Q
j(m2 + λ2
j)1/2 ≥mNV > 0 is strictly positive, and the fermion propagator
G(U) := D(U)−1 satisfies the exact staggered γ5-Hermiticity identity
ϵG(U)ϵ = G(U)†
⇐⇒
G(x, y; U) = ϵ(x)ϵ(y) G(y, x; U)†
(∀x, y ∈Λ).
(2)
With Wilson plaquette action SW (U) := −β
N
P
p∈P Re Tr Up (β ≥0, γ := β/N2) and Nf ∈Z≥0
degenerate staggered flavors (SF (U) := −Nf ln det D(U), globally real-analytic on SU(N)|E|), the
lattice QCD probability measure is
dµQCD(U) :=
1
ZQCD
exp
 −SW (U) −SF (U)
 Y
e∈E
dHaar(Ue),
(3)
which is strictly positive for all β ≥0, Nf ≥0, and m > 0.
Consider local flavor-non-singlet staggered meson operators Ms(x) := ζs(x) ¯χu(x)χd(x) with sign
factors ζs(x) ∈{±1} [7, 8]. By (2), absorbing the standard Euclidean Grassmann sign into the sink
conjugation so that Cπ ≥0, the connected Wick contraction at fixed gauge field U is
ζs(y)ζs(x) TrCN
 G(y, x; U)G(x, y; U)

= ζs(y)ζs(x)ϵ(y)ϵ(x)
G(y, x; U)
2
HS.
For the Goldstone pseudoscalar π (γ5 ⊗ξ5), ζπ(x) = ϵ(x) gives ζπ(y)ζπ(x)ϵ(y)ϵ(x) = +1. For the
local vector meson ρk polarized along spatial axis k ∈{1, . . . , D −1} (γk ⊗ξk under the standard
staggered dictionary Ω(x) = γx1
1 · · · γxD
D , with oscillating (−1)t opposite-parity partner γkγ4γ5 ⊗
ξkξ4ξ5 in 4D or scalar 1⊗1 in 2D), ζρk(x) = (−1)xkϵ(x) = (−1)
∑
µ̸=k xµ gives ζρk(y)ζρk(x)ϵ(y)ϵ(x) =
ϕk(y)ϕk(x) = (−1)xk−yk, where ϕk(x) := (−1)xk.
Averaging over all source sites x ∈Λ and
summing over spatial displacements at Euclidean temporal separation t ∈{0, . . . , Nτ −1} defines
the volume-averaged zero-spatial-momentum correlators and their Weingarten splitting:
Cπ(t; U) :=
1
NV
X
x,y∈Λ
yD−xD≡t
(mod Nτ)
G(y, x; U)
2
HS,
(4)
Cρk(t; U) :=
1
NV
X
x,y∈Λ
yD−xD≡t
(mod Nτ)
(−1)xk−yk G(y, x; U)
2
HS,
(5)
∆π−ρk(t; U) := Cπ(t; U) −Cρk(t; U).
(6)
Let Σ(U) :=
1
NV Tr G(U) =
m
NV Tr
 (D†D)−1
denote the chiral condensate observable, and define
the optimal one-parameter temporal Combes–Thomas envelope [4] for d ≥0 and m > 0 by
Φ(d, m) :=
inf
α∈[0,arcsinh m)
e−αd
m −sinh α =







1
m,
dm ≤1,
z−d
∗
m −1
2(z∗−z−1
∗),
dm > 1,
(7)
where z∗:=
 dm +
p
d2(m2 + 1) −1

/(d + 1) > 1.


4
LLUÍS ERIKSSON
Theorem 2.1 (All-Coupling Weingarten Dominance, Parity-Block Identity, and Combes–Thomas
Envelopes). Let D ≥2, N ≥2, Ns, Nτ ≥4 even, m > 0, k ∈{1, . . . , D−1}, and t ∈{0, . . . , Nτ −1}.
For every gauge configuration U ∈SU(N)|E| (and hence after averaging over µQCD at every β ≥0
and Nf ≥0):
(1) Exact parity-block Weingarten splitting and dominance:
∆π−ρk(t; U) =
2
NV
X
x,y∈Λ
yD−xD≡t
(mod Nτ)
xk̸≡yk
(mod 2)
G(y, x; U)
2
HS ≥0,
Cρk(t; U)
 ≤Cπ(t; U).
(8)
In particular, ⟨Cρk(t)⟩µQCD ≤⟨Cπ(t)⟩µQCD and ⟨∆π−ρk(t)⟩µQCD ≥0.
(2) All-coupling temporal Combes–Thomas ceiling: Let Q(D)
s
be the orthogonal projection
onto time slice xD = s. Then
Q(D)
s+tG(U)Q(D)
s

op ≤Φ
 d(t), m

,
Cρk(t; U)
 ≤Cπ(t; U) ≤Φ
 d(t), m
2,
0 ≤∆π−ρk(t; U) ≤2 Φ
 d(t), m
2.
(9)
(3) Exact susceptibility Ward hierarchy:
Nτ−1
X
t=0
Cρk(t; U) ≤
Nτ−1
X
t=0
Cπ(t; U) = Σ(U)
m
≤1
m2 ,
Nτ−1
X
t=0
∆π−ρk(t; U) ≤2Σ(U)
m
≤2
m2 .
(10)
Proof. For part (1), since 1 −(−1)xk−yk equals 0 when xk ≡yk (mod 2) and 2 when xk̸ ≡yk
(mod 2), subtracting (5) from (4) gives the identity in (8) directly.
Because every summand
∥G(y, x; U)∥2
HS ≥0 and |(−1)xk−yk| = 1, both ∆π−ρk(t; U) ≥0 and |Cρk(t; U)| ≤Cπ(t; U) follow
pointwise in U; positivity of dµQCD preserves these inequalities upon expectation.
For part (2), fix s ∈TNτ , define the 1-Lipschitz temporal distance ρs(x) := distTNτ (xD, s), and let
(Mαψ)(x) := eαρs(x)ψ(x) for α ∈[0, arcsinh m). Conjugating D(U) gives Dα(U) := MαD(U)M−1
α .
Because ρs depends only on xD, all spatial hopping terms (µ < D) commute with Mα and remain
skew-Hermitian, while the temporal hopping term yields a Hermitian part Re Dα(U) := 1
2(Dα(U)+
Dα(U)†) = mI + Rα(U), where Rα(U) has off-diagonal temporal edge blocks
−1
2ηD(z)σ+
D(z) sinh
 α(ρs(z + ˆD) −ρs(z))

UD(z),
−1
2ηD(z)σ−
D(z) sinh
 α(ρs(z) −ρs(z −ˆD))

UD(z −ˆD)†
at (z, z + ˆD) and (z, z −ˆD) respectively. Since |ρs(z ± ˆD) −ρs(z)| ≤1, each site has two temporal
neighbors contributing at most 2 · 1
2 sinh α = sinh α to ∥Rα(U)∥op, so Re Dα(U) ⪰(m −sinh α)I
and hence ∥Dα(U)−1∥op ≤(m −sinh α)−1. Writing Q(D)
s+tG(U)Q(D)
s
= Q(D)
s+tM−1
α Dα(U)−1MαQ(D)
s
and noting ∥Q(D)
s+tM−1
α ∥op = e−αd(t) and ∥MαQ(D)
s
∥op = 1 yields
Q(D)
s+tG(U)Q(D)
s

op ≤
e−αd(t)
m −sinh α.
Setting z = eα ≥1, differentiating ln[z−d/(m −1
2(z −z−1))] yields the stationary quadratic (d +
1)z2
∗−2dmz∗−(d −1) = 0, whose unique root z∗> 1 exists precisely when dm > 1 (otherwise the
infimum occurs at α = 0, giving 1/m), proving the first inequality in (9). Since Q(D)
s+tG(U)Q(D)
s
is
an NVs × NVs matrix, its squared Hilbert–Schmidt norm satisfies
Q(D)
s+tG(U)Q(D)
s
2
HS ≤NVs
Q(D)
s+tG(U)Q(D)
s
2
op ≤NVs Φ
 d(t), m
2.


VECTOR-MESON (ρ) CORRELATORS AND WEINGARTEN SPLITTINGS
5
Summing over s = 0, . . . , Nτ −1 and dividing by NV = NVsNτ proves Cπ(t; U) ≤Φ(d(t), m)2;
combining with part (1) gives |Cρk(t; U)| ≤Φ(d(t), m)2 and ∆π−ρk(t; U) ≤Cπ(t; U) + |Cρk(t; U)| ≤
2Φ(d(t), m)2.
For part (3), summing (4) over t ∈{0, . . . , Nτ −1} gives
1
NV ∥G(U)∥2
HS =
1
NV Tr(G(U)†G(U)).
Using D†D = m2I −D2
hop and Tr(Dhop(D†D)−1) = 0 (by ϵ-chiral symmetry, since ϵDhopϵ = −Dhop
whereas ϵ(D†D)−1ϵ = (D†D)−1), we have
Σ(U) =
1
NV Tr
 (mI −Dhop)(D†D)−1
=
m
NV Tr
 (D†D)−1
= m
Nτ−1
X
t=0
Cπ(t; U),
and Tr((D†D)−1) ≤NV/m2 completes (10).
□
3. Exact 2D Staggered π–ρ1 Splitting and Exact 1D SU(2)/SU(3) Solutions
We next derive two completely algebraic benchmark families that verify Theorem 2.1 without any
numerical quadrature or transcendental approximations: (i) the 2D free staggered torus (U ≡I),
where spatial momentum pj = 2πj/Ns produces an exact closed-form splitting ∆2D
π−ρ1(t) with both
odd-t cancellation and a light-quark sign flip of C2D
ρ1 (0); and (ii) interacting 1D anti-periodic SU(2)
and SU(3) lattice QCD with Nf = 2 dynamical staggered quarks.
Theorem 3.1 (Exact 2D π–ρ1 Splitting and Exact 1D SU(2)/SU(3) Nf = 2 Solutions). Let m > 0
and Ns, Nτ ≥4 be even, and write µ := arcsinh(m) (so eµ = m +
√
m2 + 1 and cosh2 µ = m2 + 1).
(1) Exact 2D staggered C2D
π (t), C2D
ρ1 (t), and ∆2D
π−ρ1(t): On TNs × TNτ at U ≡I, set
pj := 2πj/Ns, mj :=
q
m2 + sin2 pj, and µj := arcsinh(mj) for j = 0, . . . , Ns −1. Then
for every t ∈{0, . . . , Nτ −1}:
C2D
π (t) = 1
Ns
Ns−1
X
j=0
Tt(µj)
(m2
j + 1) cosh2  Nτ
2 µj
,
(11)
C2D
ρ1 (t) =







1
Ns
Ns−1
X
j=0
m2 −sin2 pj
m2 + sin2 pj
sinh2 ( Nτ
2 −t)µj

(m2
j + 1) cosh2  Nτ
2 µj
,
t even,
C2D
π (t),
t odd,
(12)
where Tt(µj) := sinh2(( Nτ
2 −t)µj) for even t and Tt(µj) := cosh2(( Nτ
2 −t)µj) for odd t.
Consequently, ∆2D
π−ρ1(t) ≡0 for all odd t (and also at t = Nτ/2 whenever 4 | Nτ, where
sinh(( Nτ
2 −t)µj) = 0 makes C2D
π (Nτ/2) = C2D
ρ1 (Nτ/2) = 0), whereas for all even t̸ = Nτ/2,
∆2D
π−ρ1(t) = 2
Ns
Ns−1
X
j=0
sin2 pj
m2 + sin2 pj
sinh2 ( Nτ
2 −t)µj

(m2
j + 1) cosh2  Nτ
2 µj
 > 0.
(13)
For Ns ∈{4, 6, 8, 12}, the values sin2 pj lie in {0, 1
4, 1
2, 3
4, 1}, so (11)–(13) are purely algebraic
in quadratic radicals of m. Moreover, for every even Ns ≥4 and t = 0, C2D
ρ1 (0) becomes
strictly negative for suﬀiciently small m > 0 (e.g., C2D
ρ1 (0) < 0 for 0 < m < m∗≈0.3799
at Ns = 6, Nτ = 8, and m∗≈0.2101 at Ns = 4, Nτ = 8), reflecting the sign-reversing
(m2 −sin2 pj) weight.
(2) Universal 1D anti-periodic identity: In D = 1 (Λ = TNτ , Nτ ≥4 even, anti-periodic
temporal BCs) with SU(N) Polyakov loop W = QNτ−1
t=0
U(t) having eigenvalues {eiθa}N
a=1, set


6
LLUÍS ERIKSSON
c := cosh(Nτµ) and S := sinh(Nτµ). Then for every W ∈SU(N) and t ∈{0, . . . , Nτ −1},
C1D
π (t; W) =
1
m2 + 1
(
S2s2(W) −2τt s1(W),
t even,
2τt s1(W) −S2s2(W),
t odd,
(14)
where sk(W) := 1
N
PN
a=1(c + cos θa)−k (k = 1, 2), τt := sinh((Nτ −t)µ) sinh(tµ) for even t,
and τt := cosh((Nτ −t)µ) cosh(tµ) for odd t.
(3) Exact 1D SU(2) and SU(3) Nf = 2 algebraic expectations: Under the Nf = 2 Haar-
weighted measure ∝(det D1(W))2 dW (where det D1(W) = 2(1−Nτ)N QN
a=1(c + cos θa) [3,
14]), the normalized partition polynomials ZN(c) :=
R
SU(N)
QN
a=1(c+cos θa)2 dW and second-
moment polynomials JN(c) :=
R
SU(N)
PN
b=1(c + cos θb)−2 QN
a=1(c + cos θa)2 dW are exact
rational polynomials:
Z2(c) = c4 + 3
2c2 + 1
8,
J2(c) = 2c2 + 1
2,
(15)
Z3(c) = c6 −1
2c4 + c3 + 3
16c2 −3
8c + 1
8,
J3(c) = 3c4 + c2 −c + 11
16.
(16)
Hence ⟨s1⟩N =
Z′
N(c)
2NZN(c), ⟨s2⟩N =
JN(c)
NZN(c), and ⟨C1D
π (t)⟩N is given by substituting ⟨s1⟩N, ⟨s2⟩N
into (14). As Nτ →∞at fixed t, ⟨C1D
π (t)⟩N →e−2tµ/(m2 + 1) for every N ≥2.
Proof. For part (1), because η1(x) = 1 and η2(x) = (−1)x1, spatial Fourier modes pj = 2πj/Ns
couple only in pairs (pj, pj + π) at each anti-periodic temporal Matsubara frequency ωr = (2r +
1)π/Nτ (r = 0, . . . , Nτ −1). In this 2 × 2 basis the free staggered Dirac operator and its inverse
take the exact block form
bD(pj, ωr) =

m + i sin pj
i sin ωr
i sin ωr
m −i sin pj

,
bG(pj, ωr) =
1
m2
j + sin2 ωr

m −i sin pj
−i sin ωr
−i sin ωr
m + i sin pj

,
with m2
j = m2 + sin2 pj.
Inverting the temporal Fourier transform gives G((x1, t), (0, 0)) =
1
Ns
PNs−1
j=0
eipjx1[(m −i sin pj)Ft(mj) + Ht(mj)] (since summing over the full spatial Brillouin zone
j = 0, . . . , Ns −1 collects both coupled partners (pj, pj + π) identically), where
Ft(mj) := 1
Nτ
Nτ−1
X
r=0
eiωrt
m2
j + sin2 ωr
,
Ht(mj) := 1
Nτ
Nτ−1
X
r=0
−i sin ωr eiωrt
m2
j + sin2 ωr
.
Under the Brillouin-zone shift ωr 7→ωr + π (valid since Nτ is even), eiωrt 7→(−1)teiωrt and
sin ωr 7→−sin ωr, while sin2 ωr is invariant. Hence Ft(mj) = 0 for all odd t and Ht(mj) = 0 for
all even t. Evaluating the exact 1D anti-periodic lattice Green’s function (equivalently matching
the difference equation (m2
j + 1
2)gt −1
4(gt+2 + gt−2) = δt,0 on TNτ with anti-periodic BCs, and
Ht(mj) = 1
2(Ft−1(mj) −Ft+1(mj))) yields
Ft(mj) =
sinh
 ( Nτ
2 −t)µj

mj
q
m2
j + 1 cosh
  Nτ
2 µj

(t even),
Ht(mj) =
cosh
 ( Nτ
2 −t)µj

q
m2
j + 1 cosh
  Nτ
2 µj

(t odd).


VECTOR-MESON (ρ) CORRELATORS AND WEINGARTEN SPLITTINGS
7
For even t, Parseval’s identity in x1 gives C2D
π (t) =
1
Ns
P
j |m−i sin pj|2Ft(mj)2 =
1
Ns
P
j m2
jFt(mj)2,
while inserting (−1)x1 shifts one momentum argument by π (sin(pj + π) = −sin pj), giving
C2D
ρ1 (t) = 1
Ns
Ns−1
X
j=0
(m −i sin pj)(m −i sin(pj + π)) Ft(mj)2 = 1
Ns
Ns−1
X
j=0
(m2 −sin2 pj) Ft(mj)2,
where the cross term 2im sin pj vanishes by pj ↔−pj symmetry. Substituting Ft(mj)2 yields (11)–
(13) for even t. For odd t, G((x1, t), (0, 0)) =
1
Ns
P
j eipjx1Ht(mj); because Ht(mj) depends on
pj only through sin2 pj, it is π-periodic in pj, so its spatial inverse Fourier transform vanishes
identically on every odd x1. Consequently (−1)x1 ≡+1 on the support of G((x1, t), (0, 0)), proving
C2D
ρ1 (t) = C2D
π (t) =
1
Ns
P
j Ht(mj)2 and ∆2D
π−ρ1(t) = 0 for every odd t. For Ns = 6, Nτ = 8, t = 0,
the two modes with sin2 pj = 0 carry positive weight +1 while the four modes with sin2 pj = 3/4
carry weight (m2−3/4)/(m2+3/4) < 0 for m <
√
3/2; as m ↓0 the zero-mode factor tanh2(4µ) →0
whereas the four nonzero modes converge to −4 tanh2(4 arcsinh(
√
3/2))/(6 · 7/4) < 0, so C2D
ρ1 (0)
crosses zero strictly below
√
3/2 (at m∗≈0.3799).
For part (2), in axial gauge U(t) = IN (0 ≤t ≤Nτ −2) and U(Nτ −1) = W, diagonalizing
W = V diag(eiθ1, . . . , eiθN )V † yields eigenmode boundary condition GNτ (θ) = −eiθG0(θ) and source
equation mG0 + 1
2(G1 + e−iθGNτ−1) = 1, giving
Gt(θ) = (eNτµ + eiθ)e−tµ −(−1)t(e−Nτµ + eiθ)etµ
2 cosh µ (c + cos θ)
.
For even t, the numerator is 2 sinh((Nτ −t)µ) −2eiθ sinh(tµ), whose squared modulus via cos θ =
(c + cos θ) −c and sinh2((Nτ −t)µ) + sinh2(tµ) + 2c sinh((Nτ −t)µ) sinh(tµ) = S2 equals 4[S2 −
2τt(c+cos θ)]. For odd t, the numerator is 2 cosh((Nτ −t)µ)+2eiθ cosh(tµ), whose squared modulus
via cosh2((Nτ −t)µ) + cosh2(tµ) −2c cosh((Nτ −t)µ) cosh(tµ) = −S2 equals 4[2τt(c + cos θ) −S2].
Dividing by 4(m2 + 1)(c + cos θ)2 and averaging over a = 1, . . . , N establishes (14).
For part (3), direct Weyl integration on SU(2) (normalized weight 2
π sin2 θ dθ on [0, π] with eigen-
values e±iθ) and SU(3) (normalized Vandermonde weight
1
6(2π)2
Q
1≤a<b≤3 |eiθa −eiθb|2 dθ1 dθ2 on
[−π, π]2 with θ3 = −θ1 −θ2) yields (15)–(16). Differentiating ZN(c) gives Z′
N(c) = 2
R
SU(N)
P
b(c+
cos θb)−1 Q
a(c + cos θa)2 dW, so ⟨s1⟩N = Z′
N(c)/(2NZN(c)) and ⟨s2⟩N = JN(c)/(NZN(c)). As
Nτ →∞, since | cos θa| ≤1, we have uniformly in W ∈SU(N) that c =
1
2eNτµ(1 + o(1)),
s1(W) = c−1(1 + O(c−1)), and s2(W) = c−2(1 + O(c−1)), while 2τt/c −S2/c2 →e−2tµ (for odd t)
and S2/c2 −2τt/c →e−2tµ (for even t), yielding ⟨C1D
π (t)⟩N →e−2tµ/(m2 + 1) for every N ≥2.
□
4. Exponentially Distance-Decaying 4D Bakry–Émery Concentration
Let Λ = T3
Ns ×TNτ be a 4D periodic-spatial / anti-periodic-temporal torus with even side lengths
Ns, Nτ ≥4 (Vs = N3
s , V = VsNτ, |E| = 4V ). Endowing SU(N)|E| with the bi-invariant Hilbert–
Schmidt Riemannian metric (RicHS = N
2 I) and setting γ := β/N2 ≥0, define the Bakry–Émery
curvature lower bound
κQCD := N
1
2 −24γ

−Nf
m + 1
2m2 .
(17)
For 0 ≤t ≤Nτ/2 and bare quark mass m > 0, define the squared gradient prefactor and monotone
exponential gain over the t = 0 baseline B(0, m) =
6
m6 :
B(t, m) := 4 Φ(t, m)2
"
1
2Φ
 t
2, m
4
+ Φ
max(t −1, 0)
2
, m
4#
,
Gain(t, m) := B(0, m)
B(t, m) .
(18)


8
LLUÍS ERIKSSON
Theorem 4.1 (Exponentially Distance-Decaying 4D Bakry–Émery Concentration for Cπ, Cρk,
and ∆π−ρk). Assume κQCD > 0 on Λ = T3
Ns × TNτ (Ns, Nτ ≥4 even, N ≥2, Nf ∈Z≥0,
γ = β/N2 ≥0, m > 0). Then µQCD satisfies the logarithmic Sobolev inequality LSI(κQCD), and
for every k ∈{1, 2, 3}, every 0 ≤t ≤Nτ/2, every U ∈SU(N)|E|, and every u > 0:
(1) Uniform two-sided temporal Combes–Thomas Hilbert–Schmidt gradient ceil-
ings:
max
∇HSCπ(t; U)
2
HS,
∇HSCρk(t; U)
2
HS

≤B(t, m)
NV
,
∇HS∆π−ρk(t; U)
2
HS ≤4B(t, m)
NV
.
(19)
(2) Volume-independent variance and sub-Gaussian Herbst concentration: For M ∈
{π, ρk}, with cM(t, m) :=
κQCD
2B(t,m) and c∆(t, m) :=
κQCD
8B(t,m),
NV VarµQCD
 CM(t)

≤B(t, m)
κQCD
,
NV VarµQCD
 ∆π−ρk(t)

≤4B(t, m)
κQCD
,
(20)
µQCD
 |CM(t) −E[CM(t)]| ≥u

≤2 exp
 −cM(t, m) NV u2
,
µQCD
 |∆π−ρk(t) −E[∆π−ρk(t)]| ≥u

≤2 exp
 −c∆(t, m) NV u2
.
(21)
As t increases (0 ≤t ≤Nτ/2), B(t, m) is monotonically non-increasing (strictly decreasing
once tm > 1, and for all t ≥0 whenever m > 1) and decays exponentially at asymptotic
rate 4 arcsinh(m) (up to polynomial factors), sharpening both the variance ceiling and the
Herbst exponent without any short-distance dip.
Proof. We first verify LSI(κQCD) via the Bakry–Émery criterion [1, 11, 2]. Because Ns, Nτ ≥4,
no elementary plaquette repeats a link; along Ue(τ) = eτηeUe (ηe ∈su(N)), Cauchy–Schwarz
gives | d2
dτ 2 Re Tr Up|τ=0| ≤(P
e∈p ∥ηe∥HS)2 ≤4 P
e∈p ∥ηe∥2
HS, and each link in 4D participates in 6
plaquettes, giving | HessHS SW (η, η)| ≤24γN∥η∥2
HS. For SF (U) = −Nf ln det D(U), each oriented
link e contributes a 2 × 2 site block to D′ with prefactor 1
2, so ∥D′∥2
HS = 1
4
P
e(∥ηe∥2
HS + ∥η†
e∥2
HS) =
1
2∥η∥2
HS, and similarly ∥D′′∥1 ≤∥η∥2
HS. Writing H := D†D ⪰m2I and G−:= DhopH−1, we have
∥D−1∥op ≤m−1, ∥G−∥op ≤supλ≥0
λ
m2+λ2 =
1
2m, and Tr(mH−1D′′) = 0 (as H−1 commutes while
D′′ anticommutes with ϵ), giving
HessHS SF (η, η)
 = Nf
Tr(D−1D′D−1D′)+Tr(G−D′′)
 ≤Nf
 1
2m2 + 1
2m

∥η∥2
HS = Nf
m + 1
2m2 ∥η∥2
HS.
Hence RicHS + HessHS(SW + SF ) ⪰κQCDI, proving LSI(κQCD) whenever κQCD > 0.
For part (1), fix k ∈{1, 2, 3} and 0 ≤t ≤Nτ/2, and let ΦM denote the unitary Hermitian
diagonal matrix acting on ℓ2(Λ; CN) by (Φπψ)(x) = ψ(x) for M = π and (Φρkψ)(x) = (−1)xkψ(x)
for M = ρk. Observe that ΦM commutes with every time-slice projection Q(4)
s
and with every
temporal weight Mα (since ρr(x) := distTNτ (x4, r) depends only on x4). Define the block-shifted
operator and sensitivity kernel
W M
t
:=
Nτ−1
X
s=0
Q(4)
s
ΦMG(U)†ΦM Q(4)
s+t,
KM
t
:= G(U) W M
t
G(U).
Since CM(t; U) =
1
NV
PNτ−1
s=0
Tr
 Q(4)
s+tGΦMQ(4)
s G†ΦM

, differentiating along Ue(τ) = eτηeUe yields
deCM(t)[ηe] = −2
NV Re Tr
 KM
t
∂eD[ηe]

= −ηµ(x)σ+
µ (x)
NV
Re TrCN

ηe
 Uµ(x)(KM
t )x+ˆµ,x + (KM
t )x,x+ˆµUµ(x)†
,
(22)


VECTOR-MESON (ρ) CORRELATORS AND WEINGARTEN SPLITTINGS
9
so ∥∇eCM(t)∥HS ≤
1
NV (∥(KM
t )x+ˆµ,x∥HS + ∥(KM
t )x,x+ˆµ∥HS). Because ΦM is unitary and commutes
with Q(4)
s , the block-diagonal operator norm of W M
t
satisfies
∥W M
t ∥op =
max
0≤s<Nτ
Q(4)
s ΦMG†ΦMQ(4)
s+t

op =
max
0≤s<Nτ
Q(4)
s G†Q(4)
s+t

op ≤Φ(t, m)
by Theorem 2.1(2) (since d(t) = t for 0 ≤t ≤Nτ/2). Fixing any time slice r ∈TNτ and conjugating
by (Mαψ)(x) := eαρr(x)ψ(x) (α ∈[0, arcsinh m)) gives
KM
t
= Mα D−α(U)−1  M−1
α W M
t M−1
α

Dα(U)−1 Mα.
Here ∥D±α(U)−1∥op ≤(m −sinh α)−1, while each block (s, s + t) of M−1
α W M
t M−1
α
is scaled by
e−α(ρr(s)+ρr(s+t)) ≤e−αt via the triangle inequality ρr(s) + ρr(s + t) ≥distTNτ (s, s + t) = t, so
∥M−1
α W M
t M−1
α ∥op ≤e−αtΦ(t, m).
Using ∥Q(4)
r Mα∥op = ∥MαQ(4)
r ∥op = 1 and ∥Q(4)
r+1Mα∥op =
∥MαQ(4)
r+1∥op = eα and optimizing over α ∈[0, arcsinh m) yields
Q(4)
r KM
t Q(4)
r

op ≤Φ(t, m) Φ
 t
2, m
2
,
max
Q(4)
r+1KM
t Q(4)
r

op,
Q(4)
r KM
t Q(4)
r+1

op

≤Φ(t, m) Φ
max(t −1, 0)
2
, m
2
,
(23)
where for t = 0 the direct bound ∥KM
0 ∥op ≤∥G∥3
op ≤m−3 = Φ(0, m)3 closes the second inequality.
For the 3V spatial links (µ ∈{1, 2, 3}), squaring (22) gives
∇(x,µ)CM(t)
2
HS ≤
2
N2V 2
(KM
t )x+ˆµ,x
2
HS +
(KM
t )x,x+ˆµ
2
HS

.
Because Ns ≥4, the six spatial nearest-neighbor offsets ±ˆ1, ±ˆ2, ±ˆ3 inside time slice x4 = r occupy
pairwise disjoint N × N sub-blocks of the NVs × NVs operator Q(4)
r KM
t Q(4)
r , whence
3
X
µ=1
X
x∈Λ
∇(x,µ)CM(t)
2
HS ≤
2
N2V 2
Nτ−1
X
r=0
NVs
Q(4)
r KM
t Q(4)
r
2
op ≤
2
NV Φ(t, m)2 Φ
 t
2, m
4
.
For the V temporal links (µ = 4), Minkowski’s inequality on ℓ2(Λ) applied to ∥∇(x,4)CM(t)∥HS ≤
1
NV (∥(KM
t )x+ˆ4,x∥HS+∥(KM
t )x,x+ˆ4∥HS) together with P
x4=r ∥(KM
t )x+ˆ4,x∥2
HS ≤NVs∥Q(4)
r+1KM
t Q(4)
r ∥2
op
(and symmetrically for Q(4)
r KM
t Q(4)
r+1) gives
X
x∈Λ
∇(x,4)CM(t)
2
HS ≤
4
NV Φ(t, m)2 Φ
max(t −1, 0)
2
, m
4
.
Adding the spatial and temporal sums proves the first inequality in (19) for both M = π and M =
ρk. For ∆π−ρk(t) = Cπ(t) −Cρk(t), the triangle inequality ∥∇HS∆π−ρk(t)∥HS ≤∥∇HSCπ(t)∥HS +
∥∇HSCρk(t)∥HS ≤2
p
B(t, m)/(NV ) immediately proves the second inequality in (19). Part (2)
then follows from Poincaré’s inequality and Herbst’s sub-Gaussian concentration bound under
LSI(κQCD) [2].
□
5. Certified 140-Digit Benchmarks and Visual Diagnostics
Tables 1–3 report all 24 certified benchmark rows computed in purely algebraic 140-digit interval
arithmetic (mp.mp.dps = mp.iv.dps = 140, zero black-box special functions, zero quadrature)
with exact outward rounding via integer divmod from 1012-scaled (Tables 1–2) and 1024-scaled
(Table 3) integer enclosures. Table 1 verifies the exact 2D staggered correlators C2D
π (t), C2D
ρ1 (t), and
Weingarten splitting ∆2D
π−ρ1(t) (Theorem 3.1(1)) across Ns ∈{4, 6, 8, 12} and m ∈{1/4, 1/2, 1, 2},
confirming |C2D
ρ1 (t)| ≤C2D
π (t) ≤Φ(d(t), m)2 and ∆2D
π−ρ1(t) > 0 at even t, while Figure 1(a) displays


10
LLUÍS ERIKSSON
the smooth m-dependence on Ns = 6, Nτ = 8, t = 0, highlighting the sign reversal C2D
ρ1 (0) < 0 for
m < m∗≈0.3799 (where ∆2D
π−ρ1(0) > C2D
π (0)). Table 2 certifies the exact interacting 1D anti-
periodic SU(2) and SU(3) Nf = 2 correlators (Theorem 3.1(3)) against Φ(d(t), m)2 and the Nτ →∞
limit e−2tµ/(m2 + 1). Table 3 and Figure 1(b) certify the 4D Bakry–Émery variance ceilings for
Cρk(t) (identical to Cπ(t)) and ∆π−ρk(t), the Herbst exponent c∆(t, m) = κQCD/(8B(t, m)), and
the monotone exponential gain Gain(t, m) = B(0, m)/B(t, m) at γ = 1/100, reaching certified gains
> 1.972 × 106× at (m, t) = (3, 4) and > 3.694 × 1011× at (m, t) = (3, 6) (and > 1.39 × 1014× at
(m, t) = (4, 6)).
Table 1. Certified 140-digit purely algebraic 2D staggered pseudoscalar C2D
π (t),
local vector C2D
ρ1 (t), Weingarten splitting ∆2D
π−ρ1(t) = C2D
π (t) −C2D
ρ1 (t), and all-
coupling Combes–Thomas ceiling Φ(d(t), m)2 on TNs ×TNτ (Theorems 2.1 and 3.1).
m Ns Nτ
t
C2D
π (t) interval
C2D
ρ1 (t) interval
∆2D
π−ρ1(t) interval
Φ(d(t), m)2 interval
1/4
4
8 0 [0.511605, 0.511606] [0.056606, 0.056607] [0.454999, 0.455000] [16.000000, 16.000000]
1/4
4
8 2 [0.059499, 0.059500] [0.047851, 0.047852] [0.011647, 0.011648] [16.000000, 16.000000]
1/2
4
8 0 [0.589166, 0.589167] [0.234255, 0.234256] [0.354911, 0.354912]
[4.000000, 4.000000]
1/2
4
8 2 [0.045343, 0.045344] [0.038100, 0.038101] [0.007243, 0.007244]
[4.000000, 4.000000]
1/2
6
8 0 [0.577077, 0.577078] [0.078807, 0.078808] [0.498269, 0.498270]
[4.000000, 4.000000]
1/2
6
8 2 [0.036438, 0.036439] [0.022597, 0.022598] [0.013840, 0.013841]
[4.000000, 4.000000]
1/2
8
8 2 [0.034013, 0.034014] [0.015269, 0.015270] [0.018744, 0.018745]
[4.000000, 4.000000]
1/2
12
8 2 [0.033333, 0.033334] [0.010393, 0.010394] [0.022940, 0.022941]
[4.000000, 4.000000]
1
6
8 2 [0.007604, 0.007605] [0.005040, 0.005041] [0.002563, 0.002564]
[0.577796, 0.577797]
2
6
8 2 [0.000468, 0.000469] [0.000385, 0.000386] [0.000083, 0.000084]
[0.026835, 0.026836]
Table 2. Certified 140-digit exact 1D anti-periodic SU(2) and SU(3) Nf = 2 pseu-
doscalar correlators ⟨C1D
π (t)⟩N computed from the exact rational Weyl polynomi-
als (15)–(16), compared with the all-coupling ceiling Φ(d(t), m)2 and the Nτ →∞
limit e−2tµ/(m2 + 1).
N
m
Nτ
t
⟨C1D
π (t)⟩N interval
Φ(d(t), m)2 interval
e−2tµ/(m2 + 1) interval
2
1/2
6
1
[0.322852, 0.322853]
[4.000000, 4.000000]
[0.305572, 0.305573]
2
1/2
6
2
[0.117543, 0.117544]
[4.000000, 4.000000]
[0.116718, 0.116719]
3
1/2
6
1
[0.315777, 0.315778]
[4.000000, 4.000000]
[0.305572, 0.305573]
3
1/2
6
2
[0.129272, 0.129273]
[4.000000, 4.000000]
[0.116718, 0.116719]
3
1/2
6
3
[0.093252, 0.093253]
[3.325499, 3.325500]
[0.044582, 0.044583]
3
1
6
2
[0.015134, 0.015135]
[0.577796, 0.577797]
[0.014718, 0.014719]
Table 3. Certified 4D Bakry–Émery concentration bounds at γ = 1/100 (The-
orem 4.1, valid on any 4D torus with even Ns ≥4 and even Nτ ≥max(4, 2t),
e.g. Nτ ≥12 at t = 6): exact curvature lower bound κQCD, outward-rounded up-
per bounds on NV Var(Cρk(t)) (identical for Cπ(t)) and NV Var(∆π−ρk(t)), lower
bound on the Weingarten-splitting Herbst rate c∆(t, m) = κQCD/(8B(t, m)), and
monotone exponential gain Gain(t, m) = B(0, m)/B(t, m) (at t = 0, Gain = 1 ex-
actly, reported via its outward interval lower bound 9.999 × 10−1).
N
Nf
m
t
κQCD ≥
NV Var(Cρk (t)) ≤
NV Var(∆π−ρk (t)) ≤
c∆(t, m) ≥
Gain(t, m) ≥
3
0
3
0
0.780000
1.056 × 10−2
4.221 × 10−2
1.184 × 101
9.999 × 10−1
3
0
3
2
0.780000
1.651 × 10−4
6.604 × 10−4
7.571 × 102
6.391 × 101
3
0
3
4
0.780000
5.351 × 10−9
2.141 × 10−8
2.336 × 107
1.972 × 106
3
0
3
6
0.780000
2.857 × 10−14
1.143 × 10−13
4.376 × 1012
3.694 × 1011
3
2
3
2
0.335555
3.838 × 10−4
1.536 × 10−3
3.257 × 102
6.391 × 101
3
2
3
4
0.335555
1.244 × 10−8
4.975 × 10−8
1.005 × 107
1.972 × 106
3
2
3
6
0.335555
6.640 × 10−14
2.656 × 10−13
1.882 × 1012
3.694 × 1011
4
2
3
4
0.595555
7.008 × 10−9
2.804 × 10−8
1.783 × 107
1.972 × 106


VECTOR-MESON (ρ) CORRELATORS AND WEINGARTEN SPLITTINGS
11
m
Correlator at t = 0
0.0
0.5
1.0
1.5
2.0
−0.4
−0.2
0.0
0.2
0.4
0.6
0.8
m∗≈0.3799
C2D
π (0)
C2D
ρ1 (0)
∆2D
π−ρ1(0)
(a) 2D (Ns = 6, Nτ = 8, t = 0): π–ρ1 splitting
t
log10 Gain(t, m)
0
1
2
3
4
5
6
0
3
6
9
12
15
m = 4
m = 3 (Table 3)
m = 2
(b) 4D monotone exponential concentration gain
Figure 1. Exact diagnostic curves from Theorems 3.1 and 4.1.
(a) Exact 2D
staggered C2D
π (0), C2D
ρ1 (0), and ∆2D
π−ρ1(0) at Ns = 6, Nτ = 8 versus m, displaying
the sign reversal C2D
ρ1 (0) < 0 below m∗≈0.3799. (b) 4D monotone exponential
concentration gain log10 Gain(t, m) = log10(B(0, m)/B(t, m)) versus t ∈{0, . . . , 6}
for m ∈{2, 3, 4}, reaching > 3.69 × 1011× at (m, t) = (3, 6) and > 1.39 × 1014× at
(m, t) = (4, 6).
6. Reproducibility, Independent Cross-Checks, and Physical Scope
(1) True 140-digit purely algebraic interval arithmetic: All 24 rows of Tables 1–3 are
generated by code/certify_vector_rho.py with mp.mp.dps = mp.iv.dps = 140, using
only rational arithmetic and mp.iv.sqrt (zero black-box special functions, zero quadrature)
and exact integer divmod outward rounding.
(2) Independent 4/4 numerical and 4D SU(3) finite-difference verification: The test
suite in tests/test_vector_rho.py (4/4 passing under pytest) independently verifies:
(i) Weingarten dominance |Cρk| ≤Cπ ≤Φ(d(t), m)2, ∆π−ρk ≥0, and P
t Cπ(t) = Σ/m
on random 4D SU(3) configurations; (ii) exact 2D matrix inversion matching Table 1 to
< 10−11, exact 1D anti-periodic matrix inversion matching (14) to < 10−13, and 25,000-
sample Haar SU(3) Monte Carlo matching Table 2; (iii) central finite-difference verification
(< 10−8) of full 4D SU(3) Riemannian gradients of Cπ(t), Cρ1(t), and ∆π−ρ1(t) confirming
Theorem 4.1’s ceilings B(t, m)/(NV ) and 4B(t, m)/(NV ); and (iv) independent 100-digit
recomputation of all 24 rows.
(3) Standalone zero-axiom Lean 4.36.0 checking of exported discrete bounds: The
file lean/VectorRhoCerts.lean (generated by code/generate_lean.py) compiles under
lean (-DwarningAsError=true) with 0 imports, 0 sorry, and 0 axioms, checking via rfl all
24 exported discrete inequalities across Tables 1–3 (orderings, parity dominance, Combes–
Thomas ceilings, and rational Bakry–Émery product/gain relations). The analytical deriva-
tions of Theorems 2.1–4.1 are proved mathematically in Sections 2–4; the Lean artifact
formally certifies the exported finite numerical tables rather than the continuum/analytic
proofs.
(4) Physical scope boundaries: Theorem 2.1 holds at all β ≥0 and Nf ≥0 for every
m > 0 on finite tori, providing rigorous upper envelopes and pointwise Weingarten domi-
nance rather than a strict positive continuum mass splitting Mρ −Mπ > 0 (which requires
non-perturbative dynamical symmetry breaking beyond strong coupling). Theorem 3.1 cov-
ers free 2D staggered fermions (capturing lattice taste-splitting and light-quark sign flips)
and interacting 1D SU(2)/SU(3) Nf = 2 rings (without transverse gluons). Theorem 4.1
operates in the strong-coupling heavy-quark Bakry–Émery regime κQCD > 0 (γ < 1/48 for


12
LLUÍS ERIKSSON
Nf = 0), providing non-asymptotic finite-volume concentration guarantees complementary
to weak-coupling Monte Carlo simulations in the continuum scaling window.
References
[1] Dominique Bakry and Michel Émery. Diffusions hypercontractives. Séminaire de Probabilités XIX, Lecture Notes
in Mathematics, 1123:177–206, 1985.
[2] Dominique Bakry, Ivan Gentil, and Michel Ledoux. Analysis and Geometry of Markov Diffusion Operators.
Springer, 2014.
[3] Neven Bilić and Krešimir Demeterfi. One-dimensional QCD with finite chemical potential. Physics Letters B,
212(1):83–87, 1988.
[4] J.-M. Combes and L. Thomas. Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators.
Communications in Mathematical Physics, 34(4):251–270, 1973.
[5] Thomas DeGrand and Carleton DeTar. Lattice Methods for Quantum Chromodynamics. World Scientific, 2006.
[6] Christof Gattringer and Christian B. Lang. Quantum Chromodynamics on the Lattice: An Introductory Presen-
tation. Springer, 2010.
[7] Maarten F. L. Golterman. Staggered mesons. Nuclear Physics B, 273(3–4):663–676, 1986.
[8] Gregory W. Kilcup and Stephen R. Sharpe. A tool kit for staggered fermions. Nuclear Physics B, 283:493–550,
1987.
[9] H. Kluberg-Stern, A. Morel, O. Napoly, and B. Petersson. Flavours of Lagrangian Susskind fermions. Nuclear
Physics B, 220(4):447–470, 1983.
[10] John Kogut and Leonard Susskind. Hamiltonian formulation of Wilson’s lattice gauge theories. Physical Review
D, 11(2):395–408, 1975.
[11] Michel Ledoux. Concentration of measure and logarithmic Sobolev inequalities. Séminaire de Probabilités
XXXIII, Lecture Notes in Mathematics, 1709:120–216, 1999.
[12] István Montvay and Gernot Münster. Quantum Fields on a Lattice. Cambridge University Press, 1994.
[13] Shmuel Nussinov and Melissa A. Lampert. QCD inequalities. Physics Reports, 362(4):193–301, 2002.
[14] L. Ravagli and J. J. M. Verbaarschot. QCD in one dimension at nonzero chemical potential. Physical Review D,
76(5):054506, 2007.
[15] Don Weingarten. Mass inequalities for QCD. Physical Review Letters, 51(20):1830–1833, 1983.
[16] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.
[17] Edward Witten. Some inequalities among hadron masses. Physical Review Letters, 51(26):2351–2354, 1983.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science
URL: https://airr.science/papers/ARR-2026-51Z1XWEN0W8T19JW/
