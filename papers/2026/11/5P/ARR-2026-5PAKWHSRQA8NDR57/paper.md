# Exact Non-Perturbative Bounds for Lattice QCD in External Magnetic Fields: All-Coupling Charged-Pion Diamagnetic Inequalities, Exact Rational-Flux Staggered Harper-Hofstadter Magnetic Catalysis, and Uniform-in-B 4D Bakry-Emery Concentration

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-5PAKWHSRQA8NDR57` (v1)  
**Canonical PDF SHA-256:** `16f4da5b05c41b78ada5a41c47aeb0906963712b96c3b4193394402d5b26e4fd`

---

EXACT NON-PERTURBATIVE BOUNDS FOR LATTICE QCD IN EXTERNAL
MAGNETIC FIELDS: ALL-COUPLING CHARGED-PION DIAMAGNETIC
INEQUALITIES, EXACT RATIONAL-FLUX STAGGERED
HARPER–HOFSTADTER MAGNETIC CATALYSIS, AND UNIFORM-IN-B 4D
BAKRY–ÉMERY CONCENTRATION
LLUÍS ERIKSSON
Abstract. We establish three cluster-expansion-free non-perturbative theorems for SU(N) lattice
QCD (N ≥2) with Nf = 2 unrooted staggered quark flavors (u, d) of bare mass m > 0 and electric
charges (qu, qd) ∈R2 coupled to an arbitrary external background U(1) magnetic field B ∈R on D-
dimensional even periodic-spatial / anti-periodic-temporal tori Λ = TN1 × · · · × TND−1 × TNτ
(D ≥2, Nµ ≥4 even).
First, at every gauge coupling β ≥0, every U ∈SU(N)|E|, and
every background U(1) magnetic phase configuration, we prove strict sign-problem-free deter-
minant positivity det Dm(U; qf, B) ≥mNV > 0, establish exact charge-conjugation neutrality
symmetry ⟨Cπ0,u(t; B)⟩QCD,B = ⟨Cπ0,d(t; B)⟩QCD,B for qu = −qd and temporal-reflection real-
ity ⟨Cloc
π+(t; B)⟩QCD,B ∈R for every static spatial magnetic field (uD ≡1, covering Landau
gauge in D ≥3 for arbitrary qu, qd ∈R), prove pointwise and unquenched ensemble charged-
pion diamagnetic inequalities |Cloc
π+(t; U, B)| ≤
√
Cloc
π0,u(t; U, B)Cloc
π0,d(t; U, B) and |C[K]
π+ (t; U, B)| ≤
√
Cwall
π0,u(t; U, B)Cwall
π0,d(t; U, B) ≤Φ(d(t), m)2 (for every unit-modulus kernel |K(x, y)| = 1, uni-
formly in B, qu, qd), and prove the exact magnetic chiral-condensate Ward identity Σ(U; q, B) =
m ∑
t Cwall
π0,q(t; U, B). Second, in 2D and finite-temperature 3D free staggered Harper–Hofstadter
backgrounds (U ≡IN, quantized flux Φ = qB = 2πp/L on L × L and L × L × Nτ), exact Bloch-
sector factorizations prove flat-band Landau spectra {08, 28} on 4 × 4 (Φ = π/2), {012, ( 3
2)24} on
6 × 6 (Φ = π/3), and {012, ( 3−
√
3
2
)12, ( 3+
√
3
2
)12} on 6 × 6 (Φ = 2π/3).
Because these spectra
form strict Schur-majorization chains with identical trace
1
Vs Tr(−D2
12) = 1, Karamata’s convex-
ity inequality simultaneously proves strict magnetic catalysis ∆Σ(m; Φ) > 0 (with exact ratio-
nal closed forms ∆Σ4×4(m; π
2 ) =
1
2m(m2+1)(m2+2) and ∆Σ6×6(m; π
3 ) =
1
4m(m2+3/4)(m2+3/2)) and
strict diamagnetic free-energy increase ∆f(m; Φ) > 0 for every m > 0 and every even Nτ ≥4.
Third, in 4D dynamical SU(N) lattice QCD in an arbitrary external magnetic field B, unitar-
ity of the U(1) magnetic phases yields a completely B-independent Bakry–Émery curvature floor
κQCD := N( 1
2 −24γ) −m+1
m2
and uniform-in-B gradient ceilings for both the magnetic catalysis
difference ∆Σ(U; q, B) and the gauge-invariant local charged-pion correlator Re Cloc
π+(t; U, B) (de-
caying exponentially at rate 4 arcsinh(m)), proving volume-independent O((NV )−1) variance and
sub-Gaussian Herbst concentration whenever κQCD > 0. All 24 benchmark rows are certified in
exact rational and 140-digit purely algebraic interval arithmetic, cross-checked by 4/4 numerical
and 4D SU(3) × U(1)B finite-difference tests, and checked as discrete inequalities in standalone
zero-axiom Lean 4.36.0.
1. Introduction and Main Contributions
The response of strongly interacting matter to external magnetic fields B — encompassing mag-
netic catalysis of the chiral condensate, diamagnetic stabilization of the vacuum free energy, and
the magnetic mass splitting and polarizability of charged versus neutral pions — is a flagship non-
perturbative problem in lattice Quantum Chromodynamics [6, 3, 2]. Because an external magnetic
field couples to quarks through unitary U(1) link phases uµ(x; qf, B) = eiqfAµ(x), Euclidean lattice
Date: November 30, 2026.
1


2
LLUÍS ERIKSSON
QCD in a magnetic field avoids the complex-action sign problem entirely [12, 11], opening the way
to rigorous all-coupling correlation inequalities and non-perturbative concentration bounds.
This paper establishes three cluster-expansion-free non-perturbative theorems:
• Theorem 2.1 (Zero sign problem, neutrality symmetry, temporal-reflection real-
ity, all-coupling charged-pion diamagnetic inequalities, and uniform-in-B Combes–
Thomas floor): At every β ≥0, N ≥2, m > 0, qu, qd ∈R, and arbitrary background
U(1) magnetic links, we prove det Dm(U; qf, B) ≥mNV > 0, establish charge-conjugation
neutrality symmetry for qu = −qd and temporal-reflection reality ⟨Cloc
π+(t; B)⟩QCD,B ∈R for
static spatial magnetic fields (uD ≡1, arbitrary qu, qd), prove pointwise and unquenched
ensemble charged-pion diamagnetic inequalities for both Cloc
π+ and any unit-modulus dressed
correlator C[K]
π+ , establish the B-independent Combes–Thomas floor Φ(d(t), m)2 (implying
Mπ+(B) ≥1
2(Mπ0,u(B) + Mπ0,d(B)) ≥2 arcsinh(m)), and verify the exact magnetic chiral
Ward identity.
• Theorem 3.1 (Exact rational-flux staggered Harper–Hofstadter Landau spectra
and Schur-majorization proof of 2D/3D magnetic catalysis and diamagnetism):
On 4×4 (Φ = π/2) and 6×6 (Φ ∈{π/3, 2π/3}) staggered Harper–Hofstadter tori [7], exact
magnetic-translation isospectrality and explicit 4 × 4 / 6 × 6 Bloch factorizations yield flat-
band Landau spectra obeying strict Schur majorization at constant trace
1
Vs Tr(−D2
12) =
1.
Karamata’s convexity inequality simultaneously establishes strict magnetic catalysis
∆Σ(m; Φ) > 0 (with exact rational formulas) and strict diamagnetic free-energy increase
∆f(m; Φ) > 0 in both 2D and finite-temperature 3D (L × L × Nτ) for all m > 0 and all
even Nτ ≥4.
• Theorem 4.1 (Uniform-in-B 4D Bakry–Émery curvature, magnetic-catalysis
variance, and 4 arcsinh(m) charged-pion concentration): In 4D dynamical SU(N)
lattice QCD with Nf = 2 flavors (qu, qd) in an arbitrary external magnetic field B, unitar-
ity of uµ(x; qf, B) leaves both the nearest-neighbor γ5-parity bound ∥G(x + ˆµ, x)∥op ≤
1
2m
and the Bakry–Émery curvature floor κQCD := N( 1
2 −24γ) −m+1
m2 completely independent
of B and (qu, qd), yielding uniform-in-B O((NV )−1) variance and sub-Gaussian Herbst
concentration [1, 9] for ∆Σ(U; q, B) and Re Cloc
π+(t; U, B) (with 4 arcsinh(m) exponential
sharpening exceeding 2.091 × 1011× at (m, d) = (4, 6)).
2. Lattice QCD in External Magnetic Fields and All-Coupling Diamagnetic
Bounds
Let Λ := TN1 × · · · × TND−1 × TNτ (D ≥2) be an even hypercubic torus with even side lengths
Nµ ≥4, spatial volume Vs := QD−1
µ=1 Nµ, total volume V := VsNτ, oriented link set E (|E| =
DV ), and periodic temporal distance d(t) := min(t, Nτ −t) (time-slice indices such as τ + t are
understood modulo Nτ). Let U = {Uµ(x) ∈SU(N)} (N ≥2) be the non-Abelian gauge field and let
u(q, B) = {uµ(x; q, B) ∈U(1)} be any static (or general) background U(1) link phase configuration
for electric charge q ∈R and magnetic field parameter B ∈R. In particular, labeling sites by
canonical representatives xµ ∈{0, . . . , Nµ −1}, a uniform quantized magnetic flux Φf := qfB
through every (1, 2)-plaquette (ΦfN1N2 ∈2πZ) is realized in Landau gauge by
u1(x; qf, B) := e−iΦfN1x2 δx1,N1−1,
u2(x; qf, B) := eiΦfx1,
uµ(x; qf, B) := 1 (µ ≥3).
(1)
With staggered signs ηµ(x) := (−1)
∑µ−1
ν=1 xν (η1 ≡1), anti-periodic temporal sign σ+
µ (x) (−1 if µ = D
and xD = Nτ −1, +1 otherwise), and site parity ϵ(x) := (−1)
∑D
µ=1 xµ, the magnetic staggered Dirac


CHARGED-PION DIAMAGNETIC BOUNDS AND HARPER–HOFSTADTER MAGNETIC CATALYSIS
3
operator [13, 8, 10, 5] is Dm(U; q, B) := mI + Dhop(U; q, B) (m > 0), where
 Dhop(U; q, B)ψ

(x) := 1
2
D
X
µ=1
ηµ(x)

σ+
µ (x)uµ(x; q, B)Uµ(x)ψ(x+ˆµ)−σ+
µ (x−ˆµ)uµ(x −ˆµ; q, B)Uµ(x−ˆµ)†ψ(x−ˆµ)

.
(2)
Set G(U; q, B) := Dm(U; q, B)−1 and write Gf := G(U; qf, B) for f ∈{u, d}. With Wilson action
SW (U) := −β
N
P
p Re Tr Up (summed over unoriented elementary plaquettes p = (x; µ < ν), β ≥0,
γ := β/N2) and Nf = 2 dynamical flavors (qu, qd), the magnetic QCD measure is
dµQCD,B(U) ∝det Dm(U; qu, B) det Dm(U; qd, B) e−SW (U) Y
e∈E
dHaar(Ue).
(3)
For each flavor f ∈{u, d}, define the chiral condensate Σ(U; qf, B) :=
1
NV Tr Gf, the magnetic
catalysis difference ∆Σ(U; qf, B) := Σ(U; qf, B) −Σ(U; qf, 0), the SU(N) × U(1)B-gauge-invariant
neutral local-coincidence and wall-to-wall pseudoscalar correlators, and the SU(N)-gauge-invariant
local-coincidence (also invariant under static spatial U(1)B gauge transformations preserving uD ≡
1) and unit-modulus dressed (|K(x, y)| = 1, including static U(1)B-invariant Schwinger phases)
charged-pion (π+ = ¯dϵu) correlators:
Cloc
π0,f(t; U, B) :=
1
NV
Nτ−1
X
τ=0
X
x
Gf(x, τ + t; x, τ)
2
HS,
Cwall
π0,f(t; U, B) :=
1
NV
Nτ−1
X
τ=0
X
x,y
Gf(y, τ + t; x, τ)
2
HS,
(4)
Cloc
π+(t; U, B) :=
1
NV
Nτ−1
X
τ=0
X
x
Trc

Gu(x, τ + t; x, τ) Gd(x, τ + t; x, τ)†
,
(5)
C[K]
π+ (t; U, B) :=
1
NV
Nτ−1
X
τ=0
X
x,y
K(x, y) Trc

Gu(y, τ + t; x, τ) Gd(y, τ + t; x, τ)†
.
(6)
Recall the one-parameter temporal Combes–Thomas envelope Φ(d, m) := inf0≤α<arcsinh m
e−αd
m−sinh α [4].
Theorem 2.1 (Zero sign problem, charge-conjugation reality, and all-coupling charged-pion dia-
magnetic bounds). Let D ≥2, N ≥2, Nµ ≥4 even, m > 0, β ≥0, qu, qd ∈R, and let
uµ(x; qf, B) ∈U(1) satisfy uµ(x; −q, B) = uµ(x; q, B) (as in (1)). For every U ∈SU(N)|E|, every
t ∈{0, . . . , Nτ −1}, and every unit-modulus kernel |K(x, y)| = 1:
(1) (Sign-problem-free positivity and magnetic Ward identity.) Dhop(U; qf, B)† = −Dhop(U; qf, B) =
ϵDhop(U; qf, B)ϵ, ϵGfϵ = G†
f, det Dm(U; qf, B) ≥mNV > 0, and
Σ(U; qf, B) = m
Nτ−1
X
t=0
Cwall
π0,f(t; U, B) ∈

m
m2 + D2 , 1
m

.
(7)
In particular, dµQCD,B in (3) is a strictly positive probability measure for every B ∈R.
(2) (Charge-conjugation neutrality symmetry and temporal-reflection reality.)
Under U 7→
U, Dm(U; q, B) = Dm(U; −q, B); hence if qu = −qd = q, then ⟨Cloc
π0,u(t; B)⟩QCD,B =
⟨Cloc
π0,d(t; B)⟩QCD,B (and likewise for Cwall
π0,f). Moreover, whenever the background magnetic
field is static and purely spatial (uµ(x; qf, B) xD-independent for µ < D and uD ≡1,
covering Landau gauge (1) in all D ≥3), temporal reflection gives ⟨Cloc
π+(t; B)⟩QCD,B ∈R
identically for arbitrary qu, qd ∈R.


4
LLUÍS ERIKSSON
(3) (Pointwise and ensemble charged-pion diamagnetic inequalities and uniform-in-B mass
floor.)
Cloc
π+(t; U, B)
 ≤
q
Cloc
π0,u(t; U, B) Cloc
π0,d(t; U, B) ≤1
2

Cloc
π0,u(t; U, B) + Cloc
π0,d(t; U, B)

,
(8)
C[K]
π+ (t; U, B)
 ≤
q
Cwall
π0,u(t; U, B) Cwall
π0,d(t; U, B) ≤Φ
 d(t), m
2,
(9)
with Cloc
π0,f(t; U, B) ≤Cwall
π0,f(t; U, B) ≤Φ(d(t), m)2. Taking expectations under dµQCD,B gives
⟨Cloc
π+(t; B)⟩QCD,B
 ≤
q
⟨Cloc
π0,u(t; B)⟩QCD,B ⟨Cloc
π0,d(t; B)⟩QCD,B ≤Φ
 d(t), m
2
(10)
(and identically with loc →[K], wall). Whenever the zero-temperature (Nτ →∞taken prior
to t →∞) exponential decay rates MX(B) := −limt→∞1
t ln |⟨CX(t; B)⟩| exist, Mπ+(B) ≥
1
2(Mπ0,u(B) + Mπ0,d(B)) ≥2 arcsinh(m) (and Mπ+(B) ≥Mπ0(B) ≥2 arcsinh(m) for qu =
−qd) for every B ∈R and β ≥0.
Proof. (1) Because every link phase uµ(x; qf, B) ∈U(1) has unit modulus, Dhop(U; qf, B) is skew-
Hermitian and anticommutes with ϵ, so its non-zero eigenvalues occur in ±iλ pairs (λ ∈R>0).
Hence det Dm(U; qf, B) = mdim ker Dhop Q
λ>0(m2 + λ2) ≥mNV > 0.
Since Dm + D†
m = 2mI
implies Gf + G†
f = 2mG†
fGf, taking
1
NV Tr yields Σ(U; qf, B) =
m
NV ∥Gf∥2
HS = m P
t Cwall
π0,f(t; U, B),
and ∥Dhop∥op ≤D gives
m
m2+D2 ≤Σ(U; qf, B) ≤1
m.
(2) Because m, ηµ, σ+
µ ∈R and uµ(x; q, B) = uµ(x; −q, B), entrywise conjugation of (2) gives
Dm(U; q, B) = Dm(U; −q, B), so G(U; −q, B) = G(U; q, B) and det Dm(U; −q, B) = det Dm(U; q, B) =
det Dm(U; q, B).
Because SW (U) = SW (U) and Haar measure on SU(N)|E| is invariant under
U 7→U, when qu = −qd = q the measure dµQCD,B is invariant under U 7→U, under which
Cloc/wall
π0,u
(t; U, B) = Cloc/wall
π0,d
(t; U, B), proving neutrality symmetry.
For reality under a static
purely spatial magnetic field (uµ xD-independent for µ < D, uD ≡1), define temporal reflection
(Rtψ)(x, xD) := ψ(x, Nτ −1 −xD), spatial parity ϵs(x) := (−1)
∑D−1
µ=1 xµ = ηD(x), and the reflected
gauge field U ′
µ(x, xD) := Uµ(x, Nτ −1 −xD) (µ < D), U ′
D(x, xD) := UD(x, Nτ −2 −xD mod Nτ)†.
Since ϵs anticommutes with every spatial hop while commuting with ηD, and Rt reverses tempo-
ral links (mapping the anti-periodic boundary link (Nτ −1 →0) to the backward boundary link
(0 →Nτ −1) with the same sign −1), we obtain (ϵsRt)Dm(U ′; qf, B)(ϵsRt)−1 = Dm(U; qf, B)†
for every qf ∈R. Consequently det Dm(U ′; qf, B) = det Dm(U; qf, B), SW (U ′) = SW (U) (mea-
sure invariance under U 7→U ′), and Gf(U ′)(x,Nτ−1−τ),(x,Nτ−1−τ−t) = (Gf(U)(x,τ+t),(x,τ))†. Setting
τ ′ := Nτ −1 −τ −t (mod Nτ) gives
Cloc
π+(t; U ′, B) =
1
NV
X
τ ′,x
Trc

Gu(U)†
(x,τ+t),(x,τ) Gd(U)(x,τ+t),(x,τ)

= Cloc
π+(t; U, B),
forcing ⟨Cloc
π+(t; B)⟩QCD,B ∈R identically for arbitrary qu, qd ∈R.
(3) Applying Cauchy–Schwarz first to Trc(AB†) (| Trc(AB†)| ≤∥A∥HS∥B∥HS) and then to the
finite sums over (τ, x) (or (τ, x, y) with |K(x, y)| = 1) yields (8) and the first inequality of (9)
(with AM–GM giving the arithmetic-mean ceiling). For any 0 ≤α < arcsinh m, temporal Combes–
Thomas conjugation Wα(x) := eαρ(xD) (where ρ(u) := min(|u−τ|, Nτ −|u−τ|)) leaves spatial links
untouched and multiplies forward temporal hops by e−α(ρ(xD+1)−ρ(xD)) and backward temporal hops
by e+α(ρ(xD)−ρ(xD−1)); because |uD(x; qf, B)| = 1, Re(WαDmW −1
α ) ⪰(m −sinh α)I > 0 uniformly
in B, qf, U. Hence ∥Πτ+tGfΠτ∥op ≤Φ(d(t), m), and since rank(Πτ+tGfΠτ) ≤NVs,
Cloc
π0,f(t; U, B) ≤Cwall
π0,f(t; U, B) =
1
NV
Nτ−1
X
τ=0
∥Πτ+tGfΠτ∥2
HS ≤Φ
 d(t), m
2.


CHARGED-PION DIAMAGNETIC BOUNDS AND HARPER–HOFSTADTER MAGNETIC CATALYSIS
5
Integrating (8) against the positive measure dµQCD,B and applying Cauchy–Schwarz in U gives (10);
taking −1
t ln as t →∞(with Φ(t, m) = O(t e−t arcsinh m) via m −sinh α = O(t−1)) gives Mπ+(B) ≥
1
2(Mπ0,u(B) + Mπ0,d(B)) ≥2 arcsinh(m).
□
3. Exact Rational-Flux Staggered Harper–Hofstadter Magnetic Catalysis and
Diamagnetism
Consider free staggered fermions (U ≡IN, N ≥1; since Dm(IN; Φ) = IN ⊗Dm(1; Φ) splits
identically across colors, we work on the single-color space N = 1, equivalently normalizing per
color by 1/(NV )) on the 2D torus T2
L (L ∈{4, 6}) and the finite-temperature 3D torus T2
L × TNτ
(Nτ ≥4 even, anti-periodic in x3) in uniform rational magnetic flux Φ = qB = 2πp/L through
every (1, 2)-plaquette. Because ΦL = 2πp ∈2πZ, the Landau gauge (1) has zero boundary phase
(u1 ≡1, u2(x1, x2) = eiΦx1). Define the per-color 2D and 3D chiral condensates and free-energy
shifts (V2 := L2, V3 := L2Nτ):
Σ2D(m; Φ) := 1
V2
Tr
 m(m2 −D12(Φ)2)−1
,
∆f2D(m; Φ) :=
1
2V2
ln det(m2 −D12(0)2)
det(m2 −D12(Φ)2),
(11)
Σ3D(m; Φ, Nτ) := 1
V3
Tr
 Dm(1; Φ)−1
,
∆f3D(m; Φ, Nτ) := 1
V3
ln det Dm(1; 0)
det Dm(1; Φ),
(12)
with magnetic catalysis differences ∆Σ2D(m; Φ) := Σ2D(m; Φ)−Σ2D(m; 0) and ∆Σ3D(m; Φ, Nτ) :=
Σ3D(m; Φ, Nτ) −Σ3D(m; 0, Nτ). Write F0(u; Nτ) :=
1
Nτ
PNτ−1
r=0 (u + sin2 ωr)−1 (ωr := (2r+1)π
Nτ
) and
d1D(u; Nτ) := 21−Nτ (TNτ/2(1 + 2u) + 1) (so QNτ−1
r=0 (u + sin2 ωr) = d1D(u; Nτ)2 and F0(u; Nτ) ∈Q
for u ∈Q>0 via Chebyshev polynomials Tk, Uk).
Theorem 3.1 (Exact Harper–Hofstadter Landau spectra and Schur-majorization catalysis / dia-
magnetism). Let m > 0 and Nτ ≥4 be even.
(1) (Exact flat-band Landau spectra and strict Schur majorization.) The eigenvalue multisets
spec(−D12(Φ)2) (with multiplicities as superscripts) are:
4 × 4 :
spec(0) =

04, 18, 24	
≺spec
  π
2

=

08, 28	
,
(13)
6 × 6 :
spec(0) =

04, ( 3
4)16, ( 3
2)16	
≺spec
  π
3

=

012, ( 3
2)24	
≺spec
  2π
3

=

012, ( 3−
√
3
2
)12, ( 3+
√
3
2
)12	
,
(14)
where every spectrum has identical trace
1
L2 Tr(−D12(Φ)2) = 1, and ≺denotes strict Schur
majorization (each arrow is a symmetric mean-preserving spread of a degenerate level).
(2) (Exact rational 2D magnetic catalysis and diamagnetic free-energy increase.)
For every
m > 0,
∆Σ4×4
 m; π
2

=
1
2m(m2 + 1)(m2 + 2) > 0,
∆f4×4
 m; π
2

= 1
8 ln (m2 + 1)2
m2(m2 + 2) > 0,
(15)
∆Σ6×6
 m; π
3

=
1
4m(m2 + 3
4)(m2 + 3
2) > 0,
∆f6×6
 m; π
3

= 1
9 ln (m2 + 3
4)2
m2(m2 + 3
2) > 0,
(16)
Σ6×6
 m; 2π
3

−Σ6×6
 m; π
3

=
m
2(m2 + 3
2)(m4 + 3m2 + 3
2) > 0,
∆f6×6
 m; 2π
3

> ∆f6×6
 m; π
3

> 0,
(17)
with Σ2D(m; Φ) ∈Q for all m ∈Q>0 even at Φ = 2π
3 (by Galois cancellation of ±
√
3).


6
LLUÍS ERIKSSON
(3) (Exact finite-temperature 3D magnetic catalysis and diamagnetism at all even Nτ ≥4.)
For every m > 0 and every even Nτ ≥4,
∆Σ4×4×Nτ
 m; π
2 , Nτ

> 0,
∆f4×4×Nτ
 m; π
2 , Nτ

> 0,
∆Σ6×6×Nτ
 m; π
3 , Nτ

> 0,
∆f6×6×Nτ
 m; π
3 , Nτ

> 0,
(18)
with exact Chebyshev rational condensates Σ4×4×Nτ (m; π
2 , Nτ) = m
2 (F0(m2; Nτ) + F0(m2 +
2; Nτ)) and Σ6×6×Nτ (m; π
3 , Nτ) = m
3 (F0(m2; Nτ) + 2F0(m2 + 3
2; Nτ)).
Proof. (1) At Φ = 0, Fourier transforming gives eigenvalues sin2(2πj1/L) + sin2(2πj2/L), imme-
diately yielding {04, 18, 24} (L = 4) and {04, ( 3
4)16, ( 3
2)16} (L = 6). At Φ = 2πp/L, D12(Φ) is
translation-invariant in x2, so Fourier transforming in x2 (k2 = 2πj/L, j = 0, . . . , L −1) decouples
D12(Φ) into L independent L × L matrices
D1D(k2) := 1
2(S −ST ) + i diag

(−1)x1 sin(k2 + Φx1)
L−1
x1=0,
where (Sψ)(x1) := ψ(x1 + 1 mod L). Conjugating D1D(k2) by the cyclic shift S sends x1 7→x1 + 1,
multiplying the diagonal by −1 and shifting k2 7→k2 +Φ; conjugating further by R := diag((−1)x1)
flips the sign of S −ST so (RS)D1D(k2)(RS)† = −D1D(k2 + Φ) and hence H1D(k2) := −D1D(k2)2
is unitarily equivalent to H1D(k2 + Φ). For (L, p) = (4, 1) and (6, 1), gcd(p, L) = 1 implies all
L sectors are isospectral to k2 = 0; for (L, p) = (6, 2), (RS)H1D(k2)(RS)† = H1D(k2 + 2π
3 ) links
{0, 2, 4} and {1, 3, 5}, while conjugating directly by R alone flips both S −ST and sin(k2 + Φx1) =
−sin(k2 + π + Φx1), giving RD1D(k2)R† = −D1D(k2 + π) and hence RH1D(k2)R† = H1D(k2 + π),
linking j = 0 to j = 3 so all 6 sectors are again isospectral to k2 = 0. Direct computation of the
k2 = 0 characteristic polynomial det(λI + D1D(0)2) gives:
• L = 4, Φ = π
2 (diag = i(0, −1, 0, 1)): det(λI −H1D(0)) = λ2(λ −2)2, giving {08, 28}.
• L = 6, Φ = π
3 (diag = i(0, −
√
3
2 ,
√
3
2 , 0, −
√
3
2 ,
√
3
2 )): det(λI −H1D(0)) = λ2(λ −3
2)4, giving
{012, ( 3
2)24}.
• L = 6, Φ = 2π
3 (diag = i(0, −
√
3
2 , −
√
3
2 , 0,
√
3
2 ,
√
3
2 )): det(λI −H1D(0)) = λ2(λ2 −3λ + 3
2)2,
whose quadratic roots are 3±
√
3
2
, giving (14).
Each transition in (13)–(14) replaces identical pairs {u0, u0} by {u0 −δ, u0 + δ} (18 →{04, 24};
( 3
4)16 →{08, ( 3
2)8}; ( 3
2)24 →{( 3−
√
3
2
)12, ( 3+
√
3
2
)12}), establishing strict Schur majorization at con-
stant mean 1.
(2) Substituting (13)–(14) into (11) and combining fractions yields (15)–(17) directly; in par-
ticular, at Φ = 2π
3 ,
1
m2+(3−
√
3)/2 +
1
m2+(3+
√
3)/2 =
2m2+3
m4+3m2+3/2 ∈Q. Positivity also follows im-
mediately from Karamata’s inequality applied to the strictly convex functions gΣ(u) :=
m
m2+u
(g′′
Σ(u) =
2m
(m2+u)3 > 0) and gf(u) := −1
2 ln(m2 + u) (g′′
f(u) =
1
2(m2+u)2 > 0).
(3) On T2
L × TNτ , D12(Φ) anticommutes with η3(x1, x2) = (−1)x1+x2; pairing eigenmodes on
span{ψ, η3ψ} (and pairing chiral zero modes via Trker D12(η3) = 0) and Fourier transforming in
x3 expresses Σ3D(m; Φ, Nτ) =
1
L2
P
λ2∈spec(−D2
12) mF0(m2 + λ2; Nτ) and −1
V3 ln det Dm(I; Φ) =
1
L2
P
λ2
 −
1
2Nτ
PNτ−1
r=0
ln(m2+sin2 ωr+λ2)

. Because both u 7→mF0(m2+u; Nτ) =
1
Nτ
P
r
m
m2+sin2 ωr+u
and u 7→−
1
2Nτ
P
r ln(m2 + sin2 ωr + u) are strictly convex on u ≥0 for every m > 0 and ev-
ery even Nτ ≥4, Karamata’s inequality on the strict majorization chains (13)–(14) immediately
proves (18).
□


CHARGED-PION DIAMAGNETIC BOUNDS AND HARPER–HOFSTADTER MAGNETIC CATALYSIS
7
4. Uniform-in-B 4D Bakry–Émery Magnetic Catalysis and Charged-Pion
Concentration
Equip SU(N)|E| in D = 4 dimensions (Nµ ≥4 even) with the bi-invariant Hilbert–Schmidt
metric ⟨X, Y ⟩HS := Tr(X†Y ) on su(N) (RicHS = N
2 I). Define the B-independent Nf = 2 Bakry–
Émery curvature floor and distance-decaying charged-pion gradient ceiling (Mα := (m −sinh α)−1,
S0(d, α) := d + 1 +
2
e2α−1, ST(d, α) := max(2d, S0(d, α))):
κQCD := N
1
2 −24γ

−m + 1
m2 ,
(19)
Bπ+(d, m) := min
 2
m6 ,
inf
0<α<arcsinh m 2
 1 + 2e2α
M6
αe−4αdST(d, α)2

.
(20)
Theorem 4.1 (Uniform-in-B 4D Bakry–Émery curvature, catalysis variance, and charged-pion
concentration). Let D = 4, N ≥2, Nµ ≥4 even, m > 0, β ≥0, qu, qd ∈R, and let uµ(x; qf, B) ∈
U(1) be arbitrary background magnetic link phases.
(1) (Uniform-in-B Bakry–Émery curvature and Hilbert–Schmidt gradient ceilings.)
Setting
SF (U; B) := −ln det Dm(U; qu, B) −ln det Dm(U; qd, B), on SU(N)|E|,
RicHS + HessHS
 SW + SF (·; B)

⪰κQCD I,
(21)
and for every U ∈SU(N)|E|, every f ∈{u, d}, and every t ∈{0, . . . , Nτ −1},
∇HS∆Σ(U; qf, B)
2
HS ≤
2
m4NV ,
∇HS Re Cloc
π+(t; U, B)
2
HS ≤Bπ+(d(t), m)
NV
.
(22)
(2) (Volume-independent variance and sub-Gaussian Herbst concentration in external B̸ = 0.)
If κQCD > 0, then under the positive measure dµQCD,B in (3), for every δ > 0,
VarµQCD,B
 ∆Σ(qf, B)

≤
2
m4κQCD NV ,
µQCD,B
∆Σ −⟨∆Σ⟩
 ≥δ

≤2 exp

−m4κQCD
4
NV δ2

,
(23)
VarµQCD,B
 Re Cloc
π+(t; B)

≤Bπ+(d(t), m)
κQCD NV
,
µQCD,B
Re Cloc
π+ −⟨Re Cloc
π+⟩
 ≥δ

≤2 exp
 −cπ+NV δ2
,
(24)
with Herbst rate cπ+ :=
κQCD
2Bπ+(d(t),m) independent of B, qu, qd.
Proof. (1) Along any geodesic Ue(s) = esηeUe (η ∈su(N)|E|), each link touches 6 unoriented
plaquettes in 4D (4 distinct links per plaquette for Nµ ≥4), giving | HessHS SW (η, η)| ≤24γN∥η∥2
HS.
For each flavor f ∈{u, d}, unitarity |ue(qf, B)| = 1 implies ∥D′
f[η]∥2
HS = 1
2∥η∥2
HS, ∥Gf∥op ≤1
m, and
the nearest-neighbor γ5-parity bound ∥Gf(x + ˆµ, x)∥op = ∥−Dhop,f(m2 −D2
hop,f)−1(x + ˆµ, x)∥op ≤
supλ≥0
λ
m2+λ2 =
1
2m. Hence | Tr((GfD′
f)2)−Tr(GfD′′
f)| ≤(
1
2m2 + 1
2m)∥η∥2
HS = m+1
2m2 ∥η∥2
HS uniformly
in B and qf; summing over f ∈{u, d} gives (21).
For ∆Σ(U; qf, B) = Σ(U; qf, B) −Σ(U; qf, 0), since dΣ(U; q, B)[η] = −1
NV Re Tr(G2D′[η]) satis-
fies ∥∇HSΣ∥2
HS ≤
1
(NV )2 ∥G2∥2
HS · 1
2 ≤
1
2m4NV (using ∥G2∥HS ≤m−2√
NV and ∥D′[η]∥2
HS = 1
2∥η∥2
HS),
the inequality ∥a −b∥2 ≤2∥a∥2 + 2∥b∥2 yields ∥∇HS∆Σ∥2
HS ≤
2
m4NV .
For Re Cloc
π+(t; U, B), define the spatial-site-diagonal slice-shift operators Md := P
τ,x Px,τG†
dPx,τ+t
and Mu := P
τ,x Px,τ+tGuPx,τ (where Px,τ projects onto site (x, τ)).
Differentiating (5) using
dGu = −Gu(dDu)Gu and d(G†
d) = +G†
d(dDd)G†
d, and taking the Hermitian adjoint inside Re Tr on


8
LLUÍS ERIKSSON
the d-quark term (with dDd[η]† = −dDd[η]) yields
d Re Cloc
π+(t; U, B)[η] = −1
NV Re
h
Tr
 Ku dDu[η]

+Tr
 Kd dDd[η]
i
,
Ku := GuMdGu,
Kd := GdM†
uGd.
(25)
For the base ceiling 2/m6, distinct (τ, x) blocks are orthogonal, so ∥Md∥2
HS = NV Cloc
π0,d(t; U, B) ≤
NV
m2 and ∥Mu∥2
HS ≤NV
m2 , giving ∥Ku∥HS, ∥Kd∥HS ≤
1
m3
√
NV ; triangle inequality and ∥dDf[η]∥HS =
1
√
2∥η∥HS yield ∥∇HS Re Cloc
π+∥2
HS ≤
2
m6NV .
For the 4 arcsinh(m) bound (d := d(t) ≥1, 0 < α < arcsinh m), each time-slice block ΠτMdΠτ+t
is block-diagonal in x with N × N entries Gd(x, τ + t; x, τ)†, so ∥ΠτMdΠτ+t∥op = maxx ∥Gd(x, τ +
t; x, τ)∥op ≤Mαe−αd (uniformly in B, by Combes–Thomas conjugation), and identically for
ΠτM†
uΠτ+t. Therefore, for each time slice u ∈TNτ ,
ΠuKuΠu

HS ≤
Nτ−1
X
τ=0
∥ΠuGuΠτ∥op ∥ΠτMdΠτ+t∥op ∥Πτ+tGuΠu∥HS
≤M3
αe−αdp
NVs
Nτ−1
X
τ=0
e−α(dist(u,τ)+dist(τ+t,u)),
and identically for ΠuKdΠu. Writing Nτ = 2d+2L (L ≥0), r(τ) := dist(u, τ)+dist(τ +t, u)−d ≥0,
and f(L) := P
τ e−αr(τ), we have f(0) = 2d and f(L) = (d + 1)(1 + e−2αL) + 2 PL−1
k=1 e−2αk
for L ≥1; since f(L + 1) −f(L) = e−2αL((d + 1)e−2α −(d −1)) has constant sign for L ≥
1, f(L) ≤max(2d, S0(d, α)) = ST(d, α) uniformly in even Nτ ≥2d.
Hence ∥ΠuKfΠu∥HS ≤
M3
αe−2αdST(d, α)√NVs, while for adjacent temporal slices (u, u+1), dist(τ+t, u+1) ≥dist(τ+t, u)−
1 and dist(u+1, τ) ≥dist(u, τ)−1 give ∥ΠuKfΠu+1∥HS, ∥Πu+1KfΠu∥HS ≤eαM3
αe−2αdST(d, α)√NVs
for each f ∈{u, d}. At each slice u, both u- and d-flavor traces depend on the same tangent vector
ηu: summing the two spatial magnitudes gives (2 ·
1
√
2)2 = 2, and summing both flavors across
both forward and backward temporal blocks (each with link-variation norm 1
2∥ηtmp,u∥HS) gives
(2 · 1
2 · eα + 2 · 1
2 · eα)2 = 4e2α.
Summing orthogonal spatial and temporal slice squares over
u = 0, . . . , Nτ −1, dividing by (NV )2, and minimizing over α ∈(0, arcsinh m) proves (22).
(2) Whenever κQCD > 0, the Bakry–Émery Poincaré and Herbst inequalities [1, 9] applied
to (21)–(22) yield (23)–(24).
□
5. Certified 140-Digit Benchmarks and Diagnostics
All 24 benchmark rows across Tables 1–3 are certified via exact rational arithmetic (fractions.Fraction)
and true 140-digit purely algebraic interval arithmetic (mpmath.iv, mp.mp.dps = mp.iv.dps =
140, zero black-box special functions, zero quadrature, exact integer outward rounding; logarithms
evaluated via repeated interval square-root argument reduction and Taylor series with explicit
remainder bounds).
6. Reproducibility, Independent Verification, and Physical Scope
(1) Exact rational and 140-digit algebraic certification: The script certify_magnetic_polarizability
regenerates certs_magnetic_polarizability.json (all 24 rows of Tables 1–3) via ex-
act rational arithmetic (fractions.Fraction) and true 140-digit purely algebraic interval
arithmetic (mp.mp.dps = mp.iv.dps = 140, zero black-box special functions, zero quad-
rature, exact integer outward rounding; Table 3 evaluates (20) on s = sinh α =
k
40m,
k ∈{1, . . . , 39}).


CHARGED-PION DIAMAGNETIC BOUNDS AND HARPER–HOFSTADTER MAGNETIC CATALYSIS
9
Table
1. Certified
2D
staggered
Harper–Hofstadter
magnetic
catalysis
∆Σ2D(m; Φ) > 0 and diamagnetic free-energy increase ∆f2D(m; Φ) > 0 (The-
orem 3.1(1)–(2)).
Rows 5–10 demonstrate the exact strict majorization chain
Φ = 0 ≺π/3 ≺2π/3 on 6 × 6.
Row
(L × L, Φ, m)
Exact Σ2D
Exact ∆Σ2D
∆Σ2D Bracket
∆f2D Bracket
1
(4 × 4, π/2, 1/4)
68/33
512/561
[0.912655, 0.912656]
[0.271239, 0.271240]
2
(4 × 4, π/2, 1/2)
10/9
16/45
[0.355555, 0.355556]
[0.127706, 0.127707]
3
(4 × 4, π/2, 1)
2/3
1/12
[0.083333, 0.083334]
[0.035960, 0.035961]
4
(4 × 4, π/2, 2)
5/12
1/120
[0.008333, 0.008334]
[0.005102, 0.005103]
5
(6 × 6, π/3, 1/2)
6/7
2/7
[0.285714, 0.285715]
[0.091853, 0.091854]
6
(6 × 6, 2π/3, 1/2)
34/37
90/259
[0.347490, 0.347491]
[0.138670, 0.138671]
7
(6 × 6, π/3, 1)
3/5
2/35
[0.057142, 0.057143]
[0.022548, 0.022549]
8
(6 × 6, 2π/3, 1)
7/11
36/385
[0.093506, 0.093507]
[0.043854, 0.043855]
9
(6 × 6, π/3, 2)
9/22
1/209
[0.004784, 0.004785]
[0.002805, 0.002806]
10
(6 × 6, 2π/3, 2)
49/118
135/12331
[0.010948, 0.010949]
[0.006989, 0.006990]
Table 2. Certified finite-temperature 3D staggered Harper–Hofstadter (L×L×Nτ)
magnetic catalysis ∆Σ3D > 0 and diamagnetic free-energy increase ∆f3D > 0 (The-
orem 3.1(3)).
Row
(L × L × Nτ, Φ, m)
Σ3D(m; Φ, Nτ)
∆Σ3D(m; Φ, Nτ)
∆f3D(m; Φ, Nτ)
1
(4 × 4 × 4, π/2, 1/2)
[0.424242, 0.424243]
[0.069264, 0.069265]
[0.049414, 0.049415]
2
(4 × 4 × 6, π/2, 1/2)
[0.492307, 0.492308]
[0.098005, 0.098006]
[0.058151, 0.058152]
3
(4 × 4 × 4, π/2, 1)
[0.476190, 0.476191]
[0.038095, 0.038096]
[0.021794, 0.021795]
4
(6 × 6 × 4, π/3, 1/2)
[0.370370, 0.370371]
[0.049382, 0.049383]
[0.031964, 0.031965]
5
(6 × 6 × 6, π/3, 1/2)
[0.418181, 0.418182]
[0.072727, 0.072728]
[0.038671, 0.038672]
6
(6 × 6 × 4, π/3, 1)
[0.444444, 0.444445]
[0.024691, 0.024692]
[0.013087, 0.013088]
Table 3. Certified uniform-in-B 4D Bakry–Émery (Nf = 2, arbitrary qu, qd, B ∈
R) concentration benchmarks (Theorem 4.1, evaluated on the rational grid s =
sinh α =
k
40m, k ∈{1, . . . , 39}):
curvature κQCD, catalysis variance ceiling
NV Var(∆Σ), local charged-pion variance ceiling NV Var(Re Cloc
π+), and Herbst rate
cπ+.
Row
(N, m, d, γ)
κQCD ≥
NV Var(∆Σ) ≤
NV Var(Re Cloc
π+) ≤
cπ+ ≥
1
(3, 2, 2, 1/200)
0.390000
0.320513
8.013 × 10−2
6.239 × 100
2
(3, 2, 4, 1/200)
0.390000
0.320513
1.637 × 10−3
3.055 × 102
3
(3, 3, 2, 1/200)
0.695555
0.035499
3.945 × 10−3
1.267 × 102
4
(3, 3, 4, 1/200)
0.695555
0.035499
6.287 × 10−7
7.953 × 105
5
(3, 3, 6, 1/200)
0.695555
0.035499
7.135 × 10−12
7.007 × 1010
6
(3, 4, 4, 1/100)
0.467500
0.016712
4.071 × 10−9
1.228 × 108
7
(3, 4, 6, 1/100)
0.467500
0.016712
4.995 × 10−15
1.001 × 1014
8
(2, 3, 4, 1/100)
0.075555
0.326798
5.788 × 10−6
8.639 × 104
(2) Independent 4/4 numerical and 4D SU(3) × U(1)B verification: Running pytest
-q on test_magnetic_polarizability.py passes all 4/4 tests: (i) direct 2D Harper–
Hofstadter matrix inversion and log-determinants for all 10 Table 1 rows to < 10−12; (ii) di-
rect 3D finite-temperature inversion and log-determinants for all 6 Table 2 rows to < 10−12;


10
LLUÍS ERIKSSON
m
∆Σ2D
0.3
0.6
0.9
1.2
1.5
0.0
0.2
0.4
0.6
0.8
4 × 4, Φ = π
2
6 × 6, Φ = 2π
3
6 × 6, Φ = π
3
(a) 2D magnetic catalysis ∆Σ2D
m
∆f2D
0.3
0.6
0.9
1.2
1.5
0.00
0.10
0.20
0.30
4 × 4, Φ = π
2
6 × 6, Φ = 2π
3
6 × 6, Φ = π
3
(b) 2D diamagnetic shift ∆f2D
Figure 1. Exact 2D staggered Harper–Hofstadter magnetic response from Theo-
rem 3.1(2) across m ∈[0.3, 1.5]. (a) Magnetic catalysis ∆Σ2D(m; Φ) > 0, displaying
the exact 6 × 6 strict majorization ordering ∆Σ( 2π
3 ) > ∆Σ( π
3 ) > 0 and the O(m−1)
chiral enhancement driven by lowest-Landau-level zero modes. (b) Simultaneous
diamagnetic free-energy increase ∆f2D(m; Φ) > 0 obeying the identical majoriza-
tion ordering.
(iii) exact 4D SU(3)×U(1)B checks of determinant positivity, charge conjugation, pointwise
local and Schwinger-dressed charged-pion diamagnetic inequalities, nearest-neighbor bound
∥G(x + ˆµ, x)∥op ≤
1
2m, and central finite-difference link gradients of Re Cloc
π+(t = 2; U, B)
matching (25) to < 10−10; and (iv) independent 100-digit recomputation.
(3) Standalone zero-axiom Lean 4.36.0 checking: Running generate_lean.py and lean
-DwarningAsError=true on MagneticPolarizabilityCerts.lean passes with 0 warnings,
0 sorry, and 0 axioms across all 4 theorems (#print axioms reports does not depend on
any axioms for every theorem). Formalization boundary: the Lean certificate mechanically
checks the 24 exported discrete inequalities via definitional reflection (rfl), whereas the
analytic derivations of Theorems 2.1, 3.1, and 4.1 are proved in Sections 2–4.
(4) Physical scope boundaries: Theorem 2.1 holds at every β ≥0 and arbitrary B ∈R
for unrooted staggered quarks (Nf = 2).
Theorem 3.1 analyzes exact non-interacting
staggered Harper–Hofstadter lattices (U ≡IN, capturing valence Landau-level magnetic
catalysis and diamagnetism, rather than the finite-temperature sea-quark inverse magnetic
catalysis observed near the chiral crossover in interacting QCD [3]). Theorem 4.1(1) holds
at every β ≥0, whereas the Bakry–Émery concentration bounds of Theorem 4.1(2) require
the strong-coupling heavy-quark condition κQCD > 0 (e.g., m > 1.474 at N = 3, γ = 1/200);
extending uniform-in-B concentration into weak-coupling continuum QCD remains open.
References
[1] Dominique Bakry, Ivan Gentil, and Michel Ledoux. Analysis and Geometry of Markov Diffusion Operators.
Springer, 2014.
[2] G. S. Bali, B. B. Brandt, G. Endrődi, and B. Gläßle. Meson masses in electromagnetic fields with Wilson
fermions. Physical Review D, 97(3):034505, 2018.
[3] G. S. Bali, F. Bruckmann, G. Endrődi, Z. Fodor, S. D. Katz, and A. Schäfer. QCD quark condensate in external
magnetic fields. Physical Review D, 86(7):071502, 2012.
[4] J.-M. Combes and L. Thomas. Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators.
Communications in Mathematical Physics, 34:251–270, 1973.
[5] Christof Gattringer and Christian B. Lang. Quantum Chromodynamics on the Lattice: An Introductory Presen-
tation. Springer, 2010.


CHARGED-PION DIAMAGNETIC BOUNDS AND HARPER–HOFSTADTER MAGNETIC CATALYSIS
11
[6] V. P. Gusynin, V. A. Miransky, and I. A. Shovkovy. Catalysis of dynamical flavor symmetry breaking by a
magnetic field in 2 + 1 dimensions. Physical Review Letters, 73(26):3499–3502, 1994.
[7] Douglas R. Hofstadter. Energy levels and wave functions of Bloch electrons in rational and irrational magnetic
fields. Physical Review B, 14(6):2239–2249, 1976.
[8] John Kogut and Leonard Susskind. Hamiltonian formulation of Wilson’s lattice gauge theories. Physical Review
D, 11(2):395–408, 1975.
[9] Michel Ledoux. The Concentration of Measure Phenomenon. American Mathematical Society, 2001.
[10] István Montvay and Gernot Münster. Quantum Fields on a Lattice. Cambridge University Press, 1994.
[11] Cumrun Vafa and Edward Witten. Restrictions on symmetry breaking in vector-like gauge theories. Nuclear
Physics B, 234(1):173–188, 1984.
[12] Don Weingarten. Mass inequalities for QCD. Physical Review Letters, 51(20):1830–1833, 1983.
[13] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science
URL: https://airr.science/papers/ARR-2026-5PAKWHSRQA8NDR57/
