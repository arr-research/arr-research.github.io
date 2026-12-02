# Four-Dimensional Euclidean-Ball Bessel-IMS Localization, Operator-Square Convexity Floors, Finite-Torus Polyakov-Twist Bianchi Stiffness, and p-Iterated Brillouin-Torus Combes-Thomas Tail Bounds

FOUR-DIMENSIONAL EUCLIDEAN-BALL BESSEL–IMS LOCALIZATION,
OPERATOR-SQUARE CONVEXITY FLOORS, FINITE-TORUS POLYAKOV-TWIST
BIANCHI STIFFNESS, AND p-ITERATED BRILLOUIN-TORUS COMBES–THOMAS
TAIL BOUNDS
LLUIS ERIKSSON
Abstract. We establish three self-contained analytical theorems that tighten key quantitative bottlenecks
in four-dimensional Euclidean lattice Yang–Mills renormalization-group (RG) and small-field/large-field sta-
bility analyses, accompanied by zero-float rational and 140-digit outward-rounded interval certification (24
rows across three tables) and a standalone zero-axiom Lean 4.36.0 arithmetic certificate.
First (Theo-
rem 2.1), we prove that the four-dimensional Euclidean R-ball radial Bessel–IMS ground state ϕR(r) =
(R/r) J1(j1,1r/R) 1r<R ∈H1
0(BR) ∩W 1,∞(R4) uniquely minimizes the Dirichlet Rayleigh quotient on BR
at λ1(BR) = j2
1,1/R2, lowering the single-window localization energy at fixed support circumradius R
relative to the maximal inscribed 4-cube QR = (−R/2, R/2)4 ⊂BR by the universal ratio 4π2/j2
1,1 ∈
[2.688904546034, 2.688904546035]; we prove exact link-transitive partition-of-unity normalization ∑
s∈Λf χs(xe)2 ≡
1 on both Z4 and D4; and we establish the sharp operator-square triangle convexity lower bound (B0 +
∆B)†(B0 + ∆B) ⪰(√λ0 −σmax)2
+I, improving naive linear perturbation splitting by the exact quadratic
surplus +σ2
max. Second (Theorem 3.1), on the finite four-torus ΛL = Z4
L := (Z/LZ)4 (L ≥2) equipped with
a flat Abelian Polyakov-loop connection α ∈[0, 2π)4, we derive the exact Bianchi-closed projection weight
p(01)(L; α) and stiffness κBianchi(L; α) = 1/p(01)(L; α), proving that any isotropic connection α = (θ, θ, θ, θ)
with non-trivial Polyakov loops Wµ = eiLθ̸ = 1 (equivalently θ /∈2π
L Z, in particular α = (π/L)4) enforces
the L-independent exact law κBianchi ≡2, whereas any isotropic trivial-loop connection (including α = 0)
yields κBianchi = 2L4/(L4 −1) > 2 and anisotropic twists at L = 2 break S4 symmetry and depress stiff-
ness strictly below 2: κBianchi(2; π
2 , π
2 , 0, 0) = 12
7
and κBianchi(2; π
2 , 0, 0, 0) = 105
59 . Third (Theorem 4.1),
we prove the exact p-iterated Brillouin-torus Laplacian integration-by-parts (IBP) Combes–Thomas Green-
function identity on any full-rank Bravais lattice Λ ⊂Rd via a direct linear homotopy, and evaluate the
four-dimensional spherical-shell tail integrals I0, I1 in closed form via Q0(u) = u3 + 3u2 + 6u + 6 and
Q1(u) = u + 1 (u = µR > 0), establishing the unconditional strict radial-shell amplification ρ0/1(u) =
Q0(u)/(u2Q1(u)) = 1 + (2u2 + 6u + 6)/(u2(u + 1)) > 1 for all u > 0, together with the exact b = 2 coarse
cell-volume ratio Vcell(2Z4)/Vcell(2D∗
4) = 2 and the 140-digit normalized p = 1 tail value 5π2/(4e4) at
(R, µ, Vcell) = (4, 1, 8).
1. Introduction
Rigorous multiscale renormalization-group (RG) constructions of four-dimensional Euclidean lattice Yang–
Mills theory [9, 1, 2], both on the standard hypercubic lattice Z4 and on the more isotropic body-centered
hypercubic (D4) lattice [3, 5], rely repeatedly on three quantitative analytical mechanisms: (i) spatial IMS
localization [6] and spectral-floor perturbation bounds for positive factorized gauge Hessians H = B†B;
(ii) exact linearized Bianchi constraints governing how a localized plaquette defect distributes energy across
a finite four-torus ΛL = Z4
L := (Z/LZ)4 in the presence of flat Polyakov-loop (’t Hooft) twists [7]; and
(iii) exponential Combes–Thomas [4] decay estimates for block-gauge propagators G∞(X) whose exterior
tails P
∥X∥2≥R ∥G∞(X)∥op must be summed across 4D space.
In practice, coarse estimates at each of these three steps waste significant numerical factors that compound
across RG scales. Using inscribed hypercubic rather than spherical Dirichlet localization windows of the
same support circumradius R in R4 inflates the Dirichlet ground-state energy by more than 2.68×; linearizing
(B0+∆B)†(B0+∆B) discards an entire positive quadratic surplus +∥∆B∥2
op; ignoring the interplay between
finite-torus zero modes and anisotropic Polyakov twists misses the fact that broken S4 symmetry can depress
2020 Mathematics Subject Classification. 81T25, 81T13, 35P15, 47A55.
Key words and phrases. Lattice Yang–Mills theory, IMS localization, Bessel Dirichlet ground state, operator-square pertur-
bation bound, Polyakov-loop twists, Bianchi projection stiffness, Combes–Thomas decay, Brillouin-torus integration by parts.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-4CJ85QR0TE9T9R3H v1  [Mathematical physics]  2 Dec 2026


2
LLUIS ERIKSSON
single-plaquette Bianchi stiffness strictly below its infinite-volume value 2; and bounding exterior 4D Combes–
Thomas sums without Brillouin-torus Laplacian integration by parts (IBP) retains an r3e−µr radial weight
instead of re−µr, forgoing a dimensionless radial-shell amplification factor ρ0/1(u) = I0/(R2I1) that equals 8
at u = µR = 1 (and diverges as 6/u2 as u →0+), while the net p = 1 versus p = 0 propagator tail ratio
equals (A0(µ)/A2(µ)) R2ρ0/1(µR).
The purpose of this paper is to isolate and prove exact, sharp analytical laws for all three mechanisms
(Sections 2–4) and to document zero-float rational and 140-digit outward-rounded interval verification along-
side a zero-axiom Lean 4.36.0 arithmetic certificate (Section 5). All proofs are completely self-contained, and
every certified numerical constant in Tables 1–3 can be verified directly from the closed-form expressions
proved in the text.
2. Four-Dimensional Bessel–IMS Localization and Operator-Square Floors
Let BR := {x ∈R4 : |x| < R} denote the open Euclidean 4-ball of radius R > 0, where | · | is the standard
Euclidean norm on R4, and let QR := (−R/2, R/2)4 ⊂BR denote the maximal axis-aligned open 4-cube
inscribed in BR (whose vertices (±R/2, ±R/2, ±R/2, ±R/2) lie on ∂BR at radius
p
4(R/2)2 = R). Let J1
denote the Bessel function of the first kind of order 1 [8], and let j1,1 > 0 be its first positive zero.
For a Bravais lattice Λf ⊂R4 (either Z4 with edge length 1 or D4 = {x ∈Z4 : P4
µ=1 xµ ∈2Z} with
nearest-neighbor edge length
√
2), let E(Λf) denote the set of undirected nearest-neighbor edges e = {u, v},
and let xe := 1
2(u + v) denote the midpoint of e.
Theorem 2.1 (4D Bessel–IMS Ground State, Link Normalization, and Operator-Square Convexity).
(a) Exact 4D ball Dirichlet ground state and universal circumradius-fixed ball-vs.-cube ratio. Define the
radial function ϕR : R4 →[0, ∞) by
ϕR(r) := J1(j1,1r/R)
r/R
1r<R,
r = ∥x∥2,
(1)
with removable singularity ϕR(0) = j1,1/2. Then ϕR ∈C∞(BR)∩C(BR)∩H1
0(BR) (and its zero extension
belongs to W 1,∞(R4), with a radial derivative jump on ∂BR), is strictly positive on BR, vanishes on ∂BR,
and is the unique (up to positive scaling) Dirichlet ground state of −∆on BR, with exact eigenvalue
λ1(BR) = j2
1,1/R2.
Moreover, for any locally finite partition of unity {χs} ⊂W 1,∞(R4) satisfying
P
s χs(x)2 ≡1, the continuum IMS identity holds in quadratic-form sense for every ψ ∈H1(R4):
Z
R4 |∇ψ|2 dx =
X
s
Z
R4 |∇(χsψ)|2 dx −
Z
R4
X
s
|∇χs|2
|ψ|2 dx.
(2)
For any single window χ ∈H1
0(BR) \ {0} supported inside a ball of circumradius R, the Dirichlet
Rayleigh quotient obeys ∥∇χ∥2
L2/∥χ∥2
L2 ≥λ1(BR) = j2
1,1/R2, with equality uniquely for multiples of ϕR;
consequently, whenever supp(χs) ⊂BR + s, each window satisfies
R
|∇χs|2 dx ≥(j2
1,1/R2)
R
χ2
s dx. At
fixed support circumradius R, this optimal ball eigenvalue improves upon the maximal inscribed 4-cube
eigenvalue λ1(QR) = 4π2/R2 by the exact scale-independent ratio
λ1(QR)
λ1(BR) = 4π2
j2
1,1
∈[2.688904546034, 2.688904546035].
(3)
(b) Exact link-transitive normalization on Z4 and D4. Let Λf ∈{Z4, D4} with nearest-neighbor edge length
ℓe := ∥u −v∥2 (ℓe = 1 for Z4, ℓe =
√
2 for D4), and let ϕ : [0, ∞) →[0, ∞) be any compactly supported
radial profile with ϕ(ℓe/2) > 0 (for example ϕ = ϕR with R > ℓe/2). Then the discrete midpoint sum
Z0(xe) :=
X
s∈Λf
ϕ(∥xe −s∥2)2
(4)
is strictly positive and independent of the edge e ∈E(Λf). Consequently, the rescaled lattice windows
χs(xe) := ϕ(∥xe −s∥2)/√Z0 satisfy the exact uniform partition of unity P
s∈Λf χs(xe)2 ≡1 for every
e ∈E(Λf).


BESSEL–IMS LOCALIZATION, POLYAKOV-TWIST BIANCHI STIFFNESS, AND IBP TAILS
3
(c) Sharp operator-square triangle convexity bound. Let B0, ∆B ∈B(H1, H2) be bounded linear operators
between Hilbert spaces such that B†
0B0 ⪰λ0I for some λ0 > 0 and ∥∆B∥op ≤σmax. Then for every
θ ∈(0, 1),
(B0 + ∆B)†(B0 + ∆B) ⪰(1 −θ) B†
0B0 −1 −θ
θ
∆B†∆B ⪰

(1 −θ)λ0 −1 −θ
θ
σ2
max

I.
(5)
When 0 < σmax < √λ0, the right-hand side of (5) is uniquely maximized on (0, 1) at θ⋆= σmax/√λ0 ∈
(0, 1), yielding the sharp spectral lower bound (which also holds trivially for σmax = 0 via supθ∈(0,1) and
for σmax ≥√λ0 by positivity)
(B0 + ∆B)†(B0 + ∆B) ⪰
 p
λ0 −σmax
2
+ I.
(6)
This bound strictly improves the linearized split floor λ0−2√λ0σmax by the exact quadratic gain +σ2
max >
0 for all σmax ∈(0, √λ0), and is attained whenever there exists a unit vector v with ∥B0v∥= √λ0 and
∆Bv = −(σmax/√λ0)B0v.
Proof. Part (a). In four-dimensional spherical coordinates, the radial Laplacian acts on f(r) by −∆f(r) =
−f ′′(r)−3
rf ′(r). Setting f(r) = r−1u(r) gives f ′(r) = r−1u′(r)−r−2u(r) and f ′′(r) = r−1u′′(r)−2r−2u′(r)+
2r−3u(r), whence
−∆
 r−1u(r)

= −1
r

u′′(r) + 1
r u′(r) −1
r2 u(r)

.
Choosing u(r) = R J1(j1,1r/R) and applying the order-1 Bessel differential equation z2J′′
1 (z) + zJ′
1(z) +
(z2 −1)J1(z) = 0 at z = j1,1r/R yields −∆ϕR(r) = (j1,1/R)2ϕR(r) for all r ∈(0, R). From the power series
J1(z) = z
2
P∞
k=0
(−1)k(z/2)2k
k!(k+1)!
, the quotient J1(z)/z is an even entire function of z with value 1/2 at z = 0;
thus ϕR(x) = j1,1 · J1(j1,1∥x∥2/R)
j1,1∥x∥2/R
is smooth on BR with ϕR(0) = j1,1/2 and bounded gradient on BR (hence
its zero extension lies in H1
0(BR) ∩W 1,∞(R4)). Since j1,1 is the first positive zero of J1, ϕR > 0 on BR and
ϕR|∂BR = 0. By Krein–Rutman uniqueness of the positive Dirichlet ground state on the connected bounded
domain BR, λ1(BR) = j2
1,1/R2, and by the variational characterization of λ1(BR) every χ ∈H1
0(BR) \ {0}
satisfies ∥∇χ∥2
L2/∥χ∥2
L2 ≥j2
1,1/R2 with equality uniquely for multiples of ϕR. For the quadratic-form IMS
identity (2), local finiteness of {χs} ⊂W 1,∞(R4) implies P
s χs∇χs = 0 a.e. (by differentiating P
s χ2
s ≡1
weakly), so for every ψ ∈H1(R4),
X
s
|∇(χsψ)|2 =
X
s
 χ2
s|∇ψ|2 + |∇χs|2|ψ|2 + 2χs∇χs · Re(ψ∇ψ)

= |∇ψ|2 +
X
s
|∇χs|2
|ψ|2
a.e.,
and integrating over R4 gives (2). Finally, on QR = (−R/2, R/2)4, separation of variables gives the ground
state Q4
µ=1 cos(πxµ/R) with eigenvalue λ1(QR) = 4(π/R)2 = 4π2/R2, establishing (3).
Part (b). The Euclidean symmetry group Isom(Λf) equals Z4 ⋊W(B4) for Λf = Z4 and D4 ⋊W(F4)
for Λf = D4, where the Weyl group W(B4) acts transitively on the 8 nearest-neighbor vectors {±eµ} of
Z4 and W(D4) ⊂W(F4) acts transitively on the 24 minimal vectors {±eµ ± eν : µ < ν} of D4. Because
Λf acts transitively on vertices by translation, Isom(Λf) acts transitively on E(Λf). Given any two edges
e, e′ ∈E(Λf), pick an isometry T ∈Isom(Λf) with T(e) = e′. Then T(xe) = xe′ and T(Λf) = Λf, so
Z0(xe′) =
X
s′∈Λf
ϕ(∥xe′ −s′∥2)2 =
X
s∈Λf
ϕ(∥T(xe) −T(s)∥2)2 =
X
s∈Λf
ϕ(∥xe −s∥2)2 = Z0(xe).
Positivity follows from Z0(xe) ≥2ϕ(ℓe/2)2 > 0 (the two endpoints of e), and finiteness follows from compact
support of ϕ. Dividing by Z0 gives P
s∈Λf χs(xe)2 ≡1.
Part (c). For any v ∈H1 and any θ ∈(0, 1), Cauchy–Schwarz and Young’s inequality give
2 Re⟨B0v, ∆Bv⟩≥−2∥B0v∥∥∆Bv∥≥−θ∥B0v∥2 −1
θ∥∆Bv∥2.
Adding ∥B0v∥2 + ∥∆Bv∥2 to both sides produces
∥(B0 + ∆B)v∥2 ≥(1 −θ)∥B0v∥2 +

1 −1
θ

∥∆Bv∥2 = (1 −θ)∥B0v∥2 −1 −θ
θ
∥∆Bv∥2,


4
LLUIS ERIKSSON
which is the first inequality in (5); the second follows from ∥B0v∥2 ≥λ0∥v∥2 and ∥∆Bv∥2 ≤σ2
max∥v∥2.
Define g(θ) := (1 −θ)λ0 −1−θ
θ σ2
max = λ0 + σ2
max −(θλ0 + σ2
max/θ).
When 0 < σmax < √λ0, g′(θ) =
−λ0 + σ2
max/θ2 vanishes uniquely on (0, 1) at θ⋆= σmax/√λ0 ∈(0, 1), with g′′(θ) = −2σ2
max/θ3 < 0, giving
g(θ⋆) = λ0 + σ2
max −2√λ0σmax = (√λ0 −σmax)2.
When σmax = 0, letting θ →0+ in (5) gives λ0I;
when σmax ≥√λ0, (6) holds trivially by positivity. Finally, (√λ0 −σmax)2 −(λ0 −2√λ0σmax) = σ2
max, and
equality holds on any unit vector v with ∥B0v∥= √λ0 and ∆Bv = −(σmax/√λ0)B0v, since ∥(B0+∆B)v∥2 =
(1 −σmax/√λ0)2∥B0v∥2 = (√λ0 −σmax)2.
□
Remark 2.2 (Fixed circumradius vs. equal volume, and coarse sublattices). The ratio 4π2/j2
1,1 ≈2.6889
in (3) compares windows of the same support circumradius R, which is the natural constraint for range-
R cluster/overlap graphs; because Vol(BR)/ Vol(QR) = π2/2 ≈4.9348, comparing a 4-ball and 4-cube of
equal 4-volume yields the smaller Faber–Krahn shape factor (4π2/j2
1,1)(π2/2)−1/2 = 4
√
2π/j2
1,1 ≈1.2102.
Furthermore, in Theorem 2.1(b), summing over every fine-lattice site s ∈Λf yields constant Z0(xe) at edge
midpoints (not everywhere on continuum R4); restricting centers to a coarse sublattice bΛf (b ≥2) breaks
edge transitivity and requires explicit bounds on spatial variations of Z0(xe).
3. Finite-Torus Polyakov-Twist Bianchi Projection and Stiffness
Consider the four-dimensional periodic hypercubic torus ΛL = Z4
L := (Z/LZ)4 of integer side length L ≥2,
equipped with a flat Abelian background connection α = (α0, α1, α2, α3) ∈[0, 2π)4. The constant link phases
eiαµ have trivial plaquette holonomies (zero curvature) and Polyakov loops Wµ = eiLαµ around the four torus
cycles. On the Hilbert spaces Ω1(ΛL) ∼= ℓ2(ΛL; C4) of lattice 1-forms and Ω2(ΛL) ∼= ℓ2(ΛL; C6) of oriented
plaquette 2-forms (indexed by ordered coordinate pairs 0 ≤µ < ν ≤3, with inner product ⟨u, v⟩:= P ujvj
linear in the first slot), the twisted lattice exterior derivative dα : Ω1(ΛL) →Ω2(ΛL) acts by
(dαA)µν(x) =
 eiαµAν(x + ˆeµ) −Aν(x)

−
 eiανAµ(x + ˆeν) −Aµ(x)

.
Using the unitary discrete Fourier transform Aν(x) = L−2 P
k∈bΛL eik·xAν(k) on bΛL := 2π
L {0, 1, . . . , L −1}4,
setting the shifted momentum q := k + α and real difference symbol sµ(qµ) := 2 sin(qµ/2) (so eiqµ −1 =
ieiqµ/2sµ(qµ)), and applying the diagonal unitary half-step transformations ˜Aµ(q) := e−iqµ/2Aµ(k) and
˜Fµν(q) := e−i(qµ+qν)/2Fµν(k), the operator ˜dα diagonalizes fiberwise in momentum space as
( ˜dα ˜A)µν(q) = i
 sµ(qµ) ˜Aν(q) −sν(qν) ˜Aµ(q)

,
0 ≤µ < ν ≤3.
(7)
Let Πim dα : Ω2(ΛL) →Ω2(ΛL) be the orthogonal projection onto the exact (Bianchi-closed) subspace
im dα, and let δp0 ∈Ω2(ΛL) denote the unit indicator 2-form supported on a single plaquette p0 in the (01)-
plane. Since L ≥2, s0(k0 + α0) cannot vanish simultaneously at k0 = 0 and k0 = 2π/L, so p(01)(L; α) :=
∥Πim dαδp0∥2
2 > 0 for every L ≥2 and α ∈[0, 2π)4, and the single-plaquette Bianchi stiffness constant is
well-defined by
κBianchi(L; α) :=
1
p(01)(L; α) =
min
F ∈im dα
Fp0=1
∥F∥2
2.
(8)
By translation invariance, both quantities depend on p0 only through its coordinate plane (01), and the
variational equality in (8) holds by Cauchy–Schwarz (1 = |⟨δp0, F⟩|2 ≤∥Πim dαδp0∥2
2∥F∥2
2 for all F ∈im dα
with Fp0 = 1, attained uniquely at F ⋆= Πim dαδp0/p(01)(L; α)).
Theorem 3.1 (Finite-Torus Polyakov-Twist Bianchi Projection and Stiffness Laws). For every integer L ≥2
and every flat Polyakov twist α ∈[0, 2π)4:
(a) Exact Fourier projection symbol. At every shifted momentum q = k+α with ∥s(q)∥2
2 := P3
µ=0 sµ(qµ)2 >
0, the diagonal (01), (01) matrix element of Πim ˜dα(q) is
P(01),(01)(q) =
s0(q0)2 + s1(q1)2
s0(q0)2 + s1(q1)2 + s2(q2)2 + s3(q3)2 ,
(9)
while P(01),(01)(q) = 0 whenever s(q) = 0. Consequently,
p(01)(L; α) = 1
L4
X
k∈bΛL
s(k+α)̸=0
s0(k0 + α0)2 + s1(k1 + α1)2
P3
µ=0 sµ(kµ + αµ)2
.
(10)


BESSEL–IMS LOCALIZATION, POLYAKOV-TWIST BIANCHI STIFFNESS, AND IBP TAILS
5
(b) Exact L-independent isotropic twist law vs. untwisted periodic torus.
Whenever α = (θ, θ, θ, θ) is
isotropic with θ /∈2π
L Z (in particular, the anti-periodic twist α = (π/L, π/L, π/L, π/L)), every mode has
s(k + α)̸ = 0 and
p(01)(L; θ, θ, θ, θ) = 1
2,
κBianchi(L; θ, θ, θ, θ) = 2
for all L ≥2.
(11)
By contrast, on the untwisted periodic torus α = (0, 0, 0, 0), the unique zero mode k = 0 drops out of (10),
giving
p(01)(L; 0) = L4 −1
2L4 ,
κBianchi(L; 0) =
2L4
L4 −1 > 2
for all L ≥2.
(12)
(c) Anisotropic symmetry breaking and sub-2 stiffness depression at L = 2. Breaking S4 coordinate sym-
metry by applying a half-twist π/2 only along directions intersecting the (01)-plane depresses κBianchi
strictly below the infinite-volume value 2: specifically, at L = 2,
p(01)
 2; π
2 , π
2 , 0, 0

= 7
12,
κBianchi
 2; π
2 , π
2 , 0, 0

= 12
7 < 2,
(13)
p(01)
 2; π
2 , 0, 0, 0

= 59
105,
κBianchi
 2; π
2 , 0, 0, 0

= 105
59 < 2.
(14)
Proof. Part (a). Fix q = k + α. If s(q) = 0, then ˜dα(q) = 0 and hence Πim ˜dα(q) = 0. Suppose now that
∥s(q)∥2
2 > 0. From (7), for any ˜A ∈C4,
∥˜dα(q) ˜A∥2
2 =
X
0≤µ<ν≤3
|sµ ˜Aν −sν ˜Aµ|2
= 1
2
3
X
µ,ν=0
 s2
µ| ˜Aν|2 + s2
ν| ˜Aµ|2 −2sµsν Re( ˜Aν ˜Aµ)

= ∥s(q)∥2
2∥˜A∥2
2 −|⟨s(q), ˜A⟩|2.
Hence ker ˜dα(q) = Cs(q), and on its orthogonal complement s(q)⊥⊂C4 the operator ˜dα(q)† ˜dα(q) equals
∥s(q)∥2
2Is(q)⊥. Therefore, the orthogonal projection onto im ˜dα(q) is Πim ˜dα(q) = ∥s(q)∥−2
2
˜dα(q) ˜dα(q)†. Eval-
uating the diagonal entry on the basis vector e01 ∈C6 corresponding to the (01)-plane gives
P(01),(01)(q) = ⟨e01, Πim ˜dα(q) e01⟩= ∥˜dα(q)†e01∥2
2
∥s(q)∥2
2
.
By (7),
⟨˜dα(q) ˜A, e01⟩= i(s0 ˜A1 −s1 ˜A0) = ⟨˜A, (is1, −is0, 0, 0)⟩,
so ˜dα(q)†e01 = (is1, −is0, 0, 0) and ∥˜dα(q)†e01∥2
2 = s2
0 + s2
1, proving (9). Since the discrete Fourier transform
is unitary and the diagonal half-step phase transformation preserves diagonal matrix elements, Parseval’s
identity yields p(01)(L; α) = L−4 P
k∈bΛL P(01),(01)(k + α), which is (10).
Part (b). For any isotropic twist α = (θ, θ, θ, θ), the coordinate permutation group S4 acts transitively on
the four coordinate axes while preserving both bΛL and the set {k ∈bΛL : s(k + α)̸ = 0}. Consequently, the
sum Sµ := P
s(k+α)̸=0 sµ(kµ + θ)2/∥s(k + α)∥2
2 is independent of µ ∈{0, 1, 2, 3}. Summing over µ = 0, 1, 2, 3
yields 4S0 = #{k ∈bΛL : s(k + α)̸ = 0}, whence p(01)(L; θ4) = (S0 + S1)/L4 =
1
2L4 #{k : s(k + α)̸ = 0}. If
θ /∈2π
L Z, then kµ + θ /∈2πZ for all kµ ∈2π
L Z, so all L4 modes are nonzero and (11) follows. If θ = 0, then
s(k) = 0 if and only if k = (0, 0, 0, 0), leaving L4 −1 nonzero modes and establishing (12).
Part (c). At L = 2, each coordinate momentum takes kµ ∈{0, π}. An untwisted axis (αµ = 0) gives
s2
µ = 4 sin2(kµ/2) ∈{0, 4}, whereas a half-twisted axis (αµ = π/2) gives s2
µ = 4 sin2((kµ + π/2)/2) ∈{2, 2}
identically on both modes.
• For α = ( π
2 , π
2 , 0, 0), every one of the 16 modes has s2
0 = s2
1 = 2 (so s2
0+s2
1 = 4 > 0), while (s2
2, s2
3) ∈{0, 4}2
yields s2
2 + s2
3 = 0 on 4 modes, 4 on 8 modes, and 8 on 4 modes. Hence (10) gives
p(01)
 2; π
2 , π
2 , 0, 0

= 1
16

4 · 4
4 + 8 · 4
8 + 4 · 4
12

= 4 + 4 + 4
3
16
= 7
12,
and inverting yields κBianchi = 12/7 < 2, proving (13).


6
LLUIS ERIKSSON
• For α = ( π
2 , 0, 0, 0), every mode has s2
0 = 2 (so all 16 modes are nonzero), while each of the 8 pat-
terns (s2
1, s2
2, s2
3) ∈{0, 4}3 occurs with multiplicity 2. Grouping by s2
1 ∈{0, 4} and the sum s2
2 + s2
3 ∈
{0, 4, 4, 8}, (10) evaluates to
p(01)
 2; π
2 , 0, 0, 0

= 2
16
2
2 + 2 · 2
6 + 2
10

+
6
6 + 2 · 6
10 + 6
14

= 1
8
28
15 + 92
35

= 59
105,
and inverting gives κBianchi = 105/59 < 2, proving (14).
□
Remark 3.2 (Dual stiffening on transverse planes). At L = 2 with α = ( π
2 , π
2 , 0, 0), the sum of P(01),(01) and
P(23),(23) is identically 1 on all 16 modes, so a plaquette in the transverse untwisted plane (23) experiences
the complementary weight p(23) = 1 −
7
12 =
5
12 and an enhanced stiffness κBianchi,(23) =
12
5 > 2. Thus
anisotropic Polyakov twists redistribute Bianchi stiffness away from twisted planes into transverse planes.
4. p-Iterated Brillouin-Torus IBP Combes–Thomas Tail Bounds
Let Λ ⊂Rd be a full-rank Euclidean Bravais lattice with dual lattice Λ∗:= {y ∈Rd : y · x ∈Z ∀x ∈
Λ}, unit-cell covolume Vcell(Λ) := Vol(Rd/Λ), and Brillouin torus BZd := Rd/(2πΛ∗) of Lebesgue volume
|BZd| = (2π)d/Vcell(Λ). Let H(k) be an m×m matrix-valued Bloch symbol that is 2πΛ∗-periodic and admits
a holomorphic extension to the strip Sµ0 := {k ∈Cd : ∥Im k∥2 < µ0} (µ0 > 0) on which H(k) is invertible.
Its infinite-volume lattice Green function is
G∞(X) :=
Z
BZd
dk
|BZd| eik·X H(k)−1,
X ∈Λ.
(15)
Theorem 4.1 (p-Iterated Brillouin-Torus IBP Identity and 4D Spherical-Shell Tail Amplification).
(a) Exact p-iterated Combes–Thomas IBP identity. For every displacement X ∈Λ \ {0}, every integer
p ≥0, and every real shift vector γ ∈Rd with ∥γ∥2 < µ0,
G∞(X) = (−1)p e−γ·X
∥X∥2p
2
Z
BZd
dk
|BZd| eik·X ∆p
k
 H(k + iγ)−1
,
(16)
where ∆k = Pd
j=1 ∂2
kj is the Euclidean Laplacian on BZd. In particular, choosing γ = µX/∥X∥2 for
any 0 < µ < µ0 yields the pointwise decay bound
∥G∞(X)∥op ≤A2p(µ) e−µ∥X∥2
∥X∥2p
2
,
A2p(µ) :=
sup
∥γ∥2=µ
Z
BZd
dk
|BZd|
∆p
k
 H(k + iγ)−1
op.
(17)
(b) Exact 4D spherical-shell tail polynomials and unconditional strict excess. In dimension d = 4 (where
|S3| = 2π2), define for R > 0, µ > 0, Vcell > 0, and p ∈{0, 1} the exterior spherical-shell tail integral
Ip(R, µ; Vcell) :=
1
Vcell
Z
∥x∥2≥R
e−µ∥x∥2
∥x∥2p
2
d4x.
(18)
Setting u := µR > 0, these integrals evaluate in exact closed form to
I0(R, µ; Vcell) =
2π2
Vcell µ4 e−u Q0(u),
Q0(u) := u3 + 3u2 + 6u + 6,
(19)
I1(R, µ; Vcell) =
2π2
Vcell µ2 e−u Q1(u),
Q1(u) := u + 1.
(20)
Consequently, the dimensionless IBP tail amplification factor satisfies the exact strict excess identity
ρ0/1(u) :=
I0(R, µ; Vcell)
R2 I1(R, µ; Vcell) =
Q0(u)
u2Q1(u) = 1 + 2u2 + 6u + 6
u2(u + 1)
> 1
for all u > 0,
(21)
so I1(R, µ; Vcell) < R−2I0(R, µ; Vcell) unconditionally, and a p = 1 IBP tail bound improves upon the
p = 0 bound whenever A2(µ)/A0(µ) < R2ρ0/1(µR) = Q0(µR)/(µ2Q1(µR)).
(c) Exact b = 2 coarse 2Z4 vs. 2D∗
4 cell-volume ratio and benchmark tail.
For the b = 2 blocked four-
dimensional Bravais lattices 2Z4 and 2D∗
4 = 2Z4 ∪(2Z4 + (1, 1, 1, 1)), the covolumes are Vcell(2Z4) = 16
and Vcell(2D∗
4) = 24 · 1
2 = 8, giving the exact coarse cell-volume ratio
Vcell(2Z4)
Vcell(2D∗
4) = 2.
(22)


BESSEL–IMS LOCALIZATION, POLYAKOV-TWIST BIANCHI STIFFNESS, AND IBP TAILS
7
On 2D∗
4 at (R, µ) = (4, 1) (u = 4, Vcell = 8), the exact p = 1 spherical-shell tail integral is
I1(4, 1; 8) = 5π2
4e4 ∈[0.225960137731, 0.225960137732].
(23)
Proof. Part (a).
Fix X ∈Λ \ {0} and γ ∈Rd with ∥γ∥2 < µ0.
Set F(z) := eiz·X H(z)−1, which is
holomorphic on Sµ0 and 2πΛ∗-periodic in Re z (since X ∈Λ). Define the linear homotopy integral
Φ(t) :=
Z
BZd
dk
|BZd| F(k + itγ),
t ∈[0, 1].
For every t ∈[0, 1], ∥tγ∥2 ≤∥γ∥2 < µ0, so k + itγ remains strictly inside Sµ0 (even when Λ∗has no
orthogonal Z-basis, such as D∗
4 in part (c)). By holomorphicity of F, the Cauchy–Riemann equations give
∂tF(k+itγ) = i γ·∇kF(k+itγ). Differentiating under the integral sign and applying the divergence theorem
on the compact boundaryless torus BZd yields
Φ′(t) = i
Z
BZd
dk
|BZd| ∇k ·
 γ F(k + itγ)

= 0
for all t ∈[0, 1].
Hence G∞(X) = Φ(0) = Φ(1) = e−γ·X R
BZd
dk
|BZd| eik·XH(k + iγ)−1.
Next, ∆keik·X = −∥X∥2
2 eik·X, so
for X̸ = 0, eik·X = (−∥X∥2
2)−p ∆p
k(eik·X). Since BZd is a compact smooth manifold without boundary
and both eik·X and H(k + iγ)−1 are smooth and 2πΛ∗-periodic, p applications of Green’s second identity
(integration by parts with vanishing boundary terms) move ∆p
k onto H(k + iγ)−1, establishing (16). Setting
γ = µX/∥X∥2 gives γ · X = µ∥X∥2 and ∥γ∥2 = µ < µ0, and moving the operator norm inside the integral
yields (17).
Part (b). In four-dimensional spherical coordinates d4x = |S3| r3 dr = 2π2r3 dr, substituting t = µr (so
t ≥u = µR) gives
I0(R, µ; Vcell) =
2π2
Vcell µ4
Z ∞
u
t3e−t dt,
I1(R, µ; Vcell) =
2π2
Vcell µ2
Z ∞
u
te−t dt.
Repeated exact integration by parts yields
R ∞
u te−t dt = e−u(u + 1) = e−uQ1(u) and
R ∞
u t3e−t dt = e−u(u3 +
3u2 + 6u + 6) = e−uQ0(u), proving (19)–(20). Taking the ratio gives
ρ0/1(u) =
I0
R2I1
=
Q0(u)
(µR)2Q1(u) = u3 + 3u2 + 6u + 6
u2(u + 1)
= u2(u + 1) + (2u2 + 6u + 6)
u2(u + 1)
= 1 + 2u2 + 6u + 6
u2(u + 1)
,
which is strictly greater than 1 for every u > 0, proving (21).
Part (c). The lattice D4 = {x ∈Z4 : P4
µ=1 xµ ∈2Z} has index 2 in Z4, so Vcell(D4) = 2 and its dual
lattice D∗
4 satisfies Vcell(D∗
4) = 1/Vcell(D4) = 1/2. Scaling by b = 2 in d = 4 multiplies covolumes by 24 = 16,
giving Vcell(2Z4) = 16 and Vcell(2D∗
4) = 16 · 1
2 = 8, whence (22). Substituting (R, µ, Vcell) = (4, 1, 8) (u = 4,
Q1(4) = 5) into (20) produces I1(4, 1; 8) = 2π2
8·12 e−4 · 5 = 5π2
4e4 , yielding (23).
□
5. Scope, Zero-Float Verification, and Lean 4 Arithmetic Certificate
Remark 5.1 (Scope). Theorems 2.1–4.1 establish self-contained exact localization, linearized finite-torus
Bianchi, and Brillouin-torus IBP shell-integral bounds.
They do not bound A2(µ)/A0(µ) for a specific
interacting block-gauge symbol H(k), nor do they establish non-Abelian Bianchi stiffness or coarse-sublattice
IMS gradient bounds; rather, they isolate the exact sharp baseline constants entering those downstream
estimates.
All 24 numerical entries in Tables 1–3 are directly verifiable from the closed-form expressions proved
in Sections 2–4. In the companion archival package (record ARR-2026-4CJ85QR0TE9T9R3H), they are additionally
reproduced by the zero-float Python script certify_bessel_ims_polyakov_ibp.py (0 float literals, 0 float() calls,
exact fractions.Fraction and 140-digit mpmath.iv outward rounding, JSON digest 569a1fc94dfcff9b), cross-
checked by the 4-test pytest suite test_bessel_ims_polyakov_ibp.py, and accompanied by the zero-import, zero-
axiom Lean 4.36.0 file BesselImsPolyakovIbpCerts.lean, which certifies by pure Nat kernel reduction (rfl) the finite
rational and integer arithmetic cores of Theorems 2.1–4.1 (leaving the analytical PDE, Hilbert-space, and
contour-homotopy proofs in the text).


8
LLUIS ERIKSSON
Twist class / L
κBianchi
1.50
1.75
2.00
2.25
κ ≡2 (isotropic)
12
7
plane
L = 2
105
59
1-axis
L = 2
2
( π
L )4
all L
512
255
0
L = 4
32
15
0
L = 2
(a) Finite-torus Bianchi stiffness
u = µR
ρ0/1(u)
1
2
4
6
8
1
2
4
6
8
asymptote ρ = 1
(1, 8)
(2, 19
6 )
(4, 71
40 )
(8, 379
288 )
(b) 4D IBP tail amplification ρ0/1(u) > 1
Figure 1. Quantitative summary of Theorems 3.1 and 4.1. (a) Exact finite-torus Bianchi
stiffness κBianchi(L; α) on ΛL = Z4
L: isotropic non-trivial-loop twists (θ /∈
2π
L Z) enforce
κ ≡2 for all L ≥2, periodic untwisted tori satisfy κ = 2L4/(L4 −1) > 2, and S4-breaking
twists at L = 2 (plane twist ( π
2 , π
2 , 0, 0) and 1-axis twist ( π
2 , 0, 0, 0)) depress stiffness strictly
below 2 ( 12
7 and
105
59 ).
(b) Exact 4D IBP spherical-shell amplification factor ρ0/1(u) =
(u3 + 3u2 + 6u + 6)/(u2(u + 1)) > 1 across u = µR ∈[1, 8], with certified rational values
highlighted at u ∈{1, 2, 4, 8}.
Table 1. Certified 12-digit outward-rounded enclosures for Theorem 2.1 (4D Euclidean-ball
Bessel–IMS localization and sharp operator-square convexity).
Quantity
Exact Expression
Certified Lower
Certified Upper
First positive zero of J1
j1,1
3.831705970207
3.831705970208
4D unit-ball Dirichlet eigenvalue
j2
1,1
14.681970642123
14.681970642124
Inscribed 4-cube Dirichlet eigenvalue
4π2
39.478417604357
39.478417604358
4D ball-vs.-cube IMS ratio
4π2/j2
1,1
2.688904546034
2.688904546035
4D Bessel window origin value ϕR(0)
j1,1/2
1.915852985103
1.915852985104
Optimal weight θ⋆(4, 1
2)
1/4
0.250000000000
0.250000000000
Operator-square floor (
√
4 −1
2)2
9/4
2.250000000000
2.250000000000
Quadratic gain over linear split at (4, 1
2)
1/4
0.250000000000
0.250000000000
Table 2. Certified 12-digit outward-rounded enclosures for Theorem 3.1 (finite-torus Z4
L
flat Polyakov-twist Bianchi projection and stiffness).
Quantity
Exact Expression
Certified Lower
Certified Upper
Isotropic anti-periodic κBianchi(L; ( π
L)4)
2
2.000000000000
2.000000000000
Periodic untwisted κBianchi(2; 0)
32/15
2.133333333333
2.133333333334
Periodic untwisted κBianchi(4; 0)
512/255
2.007843137254
2.007843137255
Periodic untwisted κBianchi(6; 0)
2592/1295
2.001544401544
2.001544401545
Periodic untwisted κBianchi(8; 0)
8192/4095
2.000488400488
2.000488400489
Plane-twist projection p(01)(2; π
2 , π
2 , 0, 0)
7/12
0.583333333333
0.583333333334
Plane-twist stiffness κBianchi(2; π
2 , π
2 , 0, 0)
12/7
1.714285714285
1.714285714286
Single-axis stiffness κBianchi(2; π
2 , 0, 0, 0)
105/59
1.779661016949
1.779661016950
6. Conclusion
We have established three exact, sharp analytical results addressing localization, finite-volume gauge
constraints, and propagator tail summation in four-dimensional Euclidean lattice gauge theory.
In 4D,
switching from inscribed hypercubic to Euclidean-ball Bessel–IMS cutoffs of fixed support circumradius R
lowers Dirichlet localization energy by the exact universal factor 4π2/j2
1,1 ≈2.6889, while edge transitivity
ensures uniform discrete normalization on both Z4 and D4 and operator-square convexity recovers the exact


BESSEL–IMS LOCALIZATION, POLYAKOV-TWIST BIANCHI STIFFNESS, AND IBP TAILS
9
Table 3. Certified 12-digit outward-rounded enclosures for Theorem 4.1 (4D p-iterated
Brillouin-torus IBP spherical-shell tail bounds and cell-volume ratio).
Quantity
Exact Expression
Certified Lower
Certified Upper
4D p = 0 spherical tail polynomial Q0(1)
16
16.000000000000
16.000000000000
4D p = 1 IBP tail polynomial Q1(1)
2
2.000000000000
2.000000000000
4D IBP amplification factor ρ0/1(1)
8
8.000000000000
8.000000000000
4D IBP amplification factor ρ0/1(2)
19/6
3.166666666666
3.166666666667
4D IBP amplification factor ρ0/1(4)
71/40
1.775000000000
1.775000000000
4D IBP amplification factor ρ0/1(8)
379/288
1.315972222222
1.315972222223
Coarse cell-volume ratio Vcell(2Z4)/Vcell(2D∗
4)
2
2.000000000000
2.000000000000
4D p = 1 tail integral I1(4, 1; 8)
5π2/(4e4)
0.225960137731
0.225960137732
quadratic surplus +σ2
max. On finite four-tori ΛL = Z4
L, any isotropic connection with non-trivial Polyakov
loops (Wµ̸ = 1, i.e., θ /∈2π
L Z) locks the single-plaquette Bianchi stiffness identically at κBianchi = 2 for every
L ≥2, in contrast to both the trivial-loop excess 2L4/(L4−1) > 2 and the anisotropic S4-breaking depressions
12
7 and 105
59 below 2. Finally, p-iterated Brillouin-torus Laplacian integration by parts strictly amplifies 4D
spherical-shell tail decay across all u = µR > 0 via the exact excess ρ0/1(u)−1 = (2u2+6u+6)/(u2(u+1)) > 0,
combining directly with the 2× coarse cell-volume factor between 2Z4 and 2D∗
4 in four-dimensional multiscale
RG estimates.
References
1. Tadeusz Balaban, Propagators and renormalization transformations for lattice gauge theories. I, Communications in Math-
ematical Physics 95 (1984), no. 1, 17–40.
2.
, Large field renormalization. II. Localization, exponentiation, and bounds for the R operation, Communications in
Mathematical Physics 122 (1989), no. 3, 355–392.
3. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10, 2955–2960.
4. Jean-Michel Combes and Lawrence Thomas, Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators,
Communications in Mathematical Physics 34 (1973), no. 4, 251–270.
5. John H. Conway and Neil J. A. Sloane, Sphere packings, lattices and groups, 3rd ed., Springer, New York, 1999.
6. Hans L. Cycon, Richard G. Froese, Werner Kirsch, and Barry Simon, Schrödinger operators with application to quantum
mechanics and global geometry, Springer, Berlin, 1987.
7. Gerard ’t Hooft, A property of electric and magnetic flux in non-Abelian gauge theories, Nuclear Physics B 153 (1979),
141–160.
8. George Neville Watson, A treatise on the theory of bessel functions, 2nd ed., Cambridge University Press, Cambridge, 1944.
9. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

