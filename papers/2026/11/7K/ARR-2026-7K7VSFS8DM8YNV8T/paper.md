# Exact Non-Perturbative Bounds for Lattice Yang-Mills Polyakov-Loop Susceptibility: All-Coupling Reflection-Positivity Spectral Floors, Exact 2D SU(2) and SU(3) Closed Forms, and Volume-Independent 4D Bakry-Emery Confinement Ceilings

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-7K7VSFS8DM8YNV8T` (v1)  
**Canonical PDF SHA-256:** `83f7230534c755c1fa3eb9d27433f2846e640f2768e5015c3371d26aa438c29c`

---

EXACT NON-PERTURBATIVE BOUNDS FOR LATTICE YANG–MILLS
POLYAKOV-LOOP SUSCEPTIBILITY: ALL-COUPLING
REFLECTION-POSITIVITY SPECTRAL FLOORS, EXACT 2D SU(2) AND
SU(3) CLOSED FORMS, AND VOLUME-INDEPENDENT 4D BAKRY–ÉMERY
CONFINEMENT CEILINGS
LLUÍS ERIKSSON
Abstract. We prove three cluster-expansion-free, non-perturbative theorems for the Polyakov-
loop susceptibility χP (β) := Vs(⟨|L|2⟩β −|⟨L⟩β|2) in SU(N) lattice gauge theory (N ≥2). First, on
any (d+1)-dimensional periodic torus Td
Ns ×TNτ (d ≥1, Ns ≥2 even, Nτ ≥1) at arbitrary Wilson
coupling β ≥0, exact ZN center symmetry and positivity of the spatial transfer matrix T1 ⪰0
establish pointwise non-negativity and discrete log-convexity G1(x)2 ≤G1(x −1)G1(x + 1) of the
slice-averaged Polyakov correlator G1(x) := ⟨eL(x)eL(0)∗⟩β, yielding the all-coupling spectral suscep-
tibility floor χP (β) ≥N d−1
s
G1(0) (1+r1) PNs/2−1
j=0
rj
1 (equaling N d−1
s
G1(0)(1+r1)(1−rNs/2
1
)/(1−r1)
for r1 := G1(1)/G1(0) ∈[0, 1)) and exact strong-coupling value χP (0) = 1/N 2. Second, on the 2D
torus TNs × TNτ , exact Migdal–Rusakov character gluing yields the closed-form SU(2) finite-torus
susceptibility χSU(2)
P
(β; Ns, Nτ) =
1
4Znorm
P∞
k=0
(ak+ak+1)(aNs
k
−aNs
k+1)
ak−ak+1
(ak := (Ik+1(β)/I1(β))Nτ ), a
three-line Bessel Turán proof of strict finite-size ordering χSU(2)
P
(β; Ns, Nτ) <
1
4
(1+a1)(1−aNs
1
)
1−a1
<
1
4 coth(σSU(2)(β)Nτ/2) for all β > 0, and the exact thermodynamic formula χSU(N)
P
(β; ∞, Nτ) =
1
N2 coth(σSU(N)(β)Nτ/2) evaluated for physical SU(3) via the Bars–Green 3 × 3 Toeplitz Bessel de-
terminant. Third, on the 4D torus T3
Ns × TNτ (Ns, Nτ ≥4 even) inside the Bakry–Émery window
κQCD > 0, an exact pointwise complex gradient identity ∥∇HS Re L∥2
HS + ∥∇HS Im L∥2
HS =
Nτ
NVs (1 −
1
Vs
P⃗
x |L(⃗x)|2) proves the spatial-volume-independent confinement ceiling χconn
P
<
Nτ
NκQCD (ruling
out spontaneous ZN center-symmetry breaking in 4D pure Yang–Mills throughout γ = β/N 2 <
1/48), a self-bootstrapping volume-independent O(1/N 4) variance ceiling Varµβ(Vs|L|2) ≤
4N2
τ
N2κ2
YM ,
and volume-independent exponential tails for Vs|L|2.
All 26 benchmark rows (Tables 1–3) are
certified at true 140-digit interval precision (zero black-box special functions, zero quadrature),
cross-checked by four independent pytest tests, and formally verified in standalone zero-axiom
Lean 4.36.0.
1. Introduction
The Polyakov loop L(⃗x; U) :=
1
N Tr QNτ−1
τ=0
Ud+1(⃗x, τ) is the canonical order parameter for the
finite-temperature confinement–deconfinement transition in pure SU(N) Yang–Mills theory [6, 8].
Because exact ZN center symmetry forces ⟨L⟩β = 0 in any finite periodic volume, lattice studies
locate the deconfinement transition and quantify screening via the Polyakov-loop susceptibility
χP (β) := Vs⟨|L|2⟩β, which remains O(1) as Vs = Nd
s →∞in the confined phase and diverges
linearly as Θ(Vs) in a deconfined center-broken phase. Despite its central role in thermal lattice
QCD, rigorous cluster-expansion-free inequalities governing χP (β) across couplings, exact finite-
volume 2D benchmarks, and volume-independent 4D non-perturbative confinement ceilings remain
sparsely documented in self-contained certified form.
In this paper we prove three non-perturbative, cluster-expansion-free theorems:
Date: November 30, 2026.
1


2
LLUÍS ERIKSSON
(1) All-coupling reflection-positivity log-convexity and spectral susceptibility floor
(Theorem 2.1): On any (d+1)-dimensional periodic torus Td
Ns ×TNτ (d ≥1, Ns ≥2 even,
Nτ ≥1) at arbitrary β ≥0, positivity of the gauge-invariant spatial transfer matrix T1 ⪰
0 [5] yields G1(x) ≥0, discrete log-convexity G1(x)2 ≤G1(x −1)G1(x +1), and the explicit
susceptibility floor χP (β) ≥Nd−1
s
G1(0) (1 + r1) PNs/2−1
j=0
rj
1 (r1 := G1(1)/G1(0) ∈[0, 1),
simplifying to (1 + r1)(1 −rNs/2
1
)/(1 −r1)), alongside the exact strong-coupling identity
χP (0) = 1/N2.
(2) Exact 2D SU(2) finite-torus and SU(3) thermodynamic closed forms (Theorem 3.1):
Exact 2D character gluing [4, 7] gives χSU(2)
P
(β; Ns, Nτ) in closed form, proves via a three-
line Bessel Turán identity the strict ordering χSU(2)
P
(β; Ns, Nτ) < χTur
P
< χSU(2)
P
(β; ∞, Nτ)
for all β > 0, and gives χSU(N)
P
(β; ∞, Nτ) =
1
N2 coth(σSU(N)(β)Nτ/2), evaluated for physical
SU(3) via the Bars–Green 3 × 3 Toeplitz Bessel determinant [2].
(3) Volume-independent 4D Bakry–Émery confinement ceilings and O(1/N4) sus-
ceptibility variance (Theorem 4.1): On T3
Ns × TNτ (Ns, Nτ ≥4 even) inside the log-
arithmic Sobolev window κQCD > 0 [1, 3], an exact pointwise complex gradient identity
yields χconn
P
< Nτ/(NκQCD) uniformly in Vs (ruling out spontaneous ZN center-breaking
in 4D pure Yang–Mills for γ < 1/48), a self-bootstrapping Vs-independent O(1/N4) vari-
ance ceiling Varµβ(bχP ) ≤4N2
τ /(N2κ2
YM), and volume-independent exponential tails for
bχP = Vs|L|2.
All 26 benchmark rows (Tables 1–3) are certified in true 140-digit interval arithmetic (mp.mp.dps
= mp.iv.dps = 140, zero black-box special functions, zero quadrature), cross-checked by four
independent pytest tests, and verified in standalone zero-axiom Lean 4.36.0.
2. All-Coupling Center Symmetry and Reflection-Positivity Spectral Floor
Let Λ = Td
Ns × TNτ (d ≥1, Ns ≥2 even, Nτ ≥1, spatial volume Vs := Nd
s , spacetime volume
V := VsNτ). For link configurations U = {Uµ(x)}e=(x,µ)∈E ∈SU(N)|E| (N ≥2), the standard
Wilson action and probability measure at coupling β ≥0 are
SW (U) := β
X
p∈P

1 −1
N Re Tr Up

,
dµβ(U) := 1
Zβ
e−SW (U) dµH(U),
(1)
where P is the set of unoriented plaquettes of Λ and dµH is normalized product Haar measure. At
each spatial site⃗x = (x1,⃗x⊥) ∈Td
Ns, define the normalized Polyakov loop, spatial average, slice-x1
average, slice correlator, and susceptibility by
L(⃗x; U) := 1
N Tr
 Nτ−1
Y
τ=0
Ud+1(⃗x, τ)
!
,
L(U) := 1
Vs
X⃗
x∈Td
Ns
L(⃗x; U),
eL(x1; U) :=
1
Nd−1
s
X⃗
x⊥∈Td−1
Ns
L(x1,⃗x⊥; U),
G1(x1) :=

eL(x1) eL(0)∗
β,
bχP (U) := Vs |L(U)|2,
χP (β) := Vs

|L|2
β −
⟨L⟩β
2
.
(2)
Theorem 2.1 (All-Coupling Center Symmetry, Log-Convexity, and Spectral Susceptibility Floor).
For every d ≥1, every even Ns ≥2, every Nτ ≥1, every N ≥2, and every Wilson coupling β ≥0
under dµβ:
(1) Exact center symmetry and strong-coupling identity: ⟨L(⃗x)⟩β = 0 and χP (β) =
Vs⟨|L|2⟩β = Nd−1
s
PNs−1
x1=0 G1(x1) ∈(0, Vs], with exact strong-coupling value χP (0) =
1
N2 .


EXACT BOUNDS FOR LATTICE YANG–MILLS POLYAKOV-LOOP SUSCEPTIBILITY
3
(2) All-coupling spatial positivity, monotonicity, and discrete log-convexity: For
every x ∈{0, 1, . . . , Ns} (setting G1(Ns) := G1(0)),
G1(x) = G1(Ns −x) ≥0,
G1(x)2 ≤G1(x −1) G1(x + 1)
(1 ≤x ≤Ns −1),
(3)
and G1(0) ≥G1(1) ≥· · · ≥G1(Ns/2) ≥0, with G1(0) > 0.
(3) Sharp reflection-positivity spectral susceptibility floor: Setting r1 := G1(1)/G1(0) ∈
[0, 1],
χP (β) ≥χRP
P (β) := Nd−1
s
G1(0)
Ns−1
X
x=0
rmin(x,Ns−x)
1
= Nd−1
s
G1(0) (1 + r1)
Ns/2−1
X
j=0
rj
1,
(4)
which simplifies to Nd−1
s
G1(0) (1+r1)(1−rNs/2
1
)
1−r1
whenever r1 < 1, and equals VsG1(0) when
r1 = 1. In addition, Nd−1
s
G1(0) ≤χP (β) ≤VsG1(0) ≤Vs.
Proof. For part (1), the global ZN center transformation Ud+1(⃗x, 0) 7→e2πi/NUd+1(⃗x, 0) for all⃗x ∈
Td
Ns leaves every plaquette trace Up and the Haar measure invariant while multiplying L(⃗x; U) by
e2πi/N̸ = 1, so ⟨L(⃗x)⟩β = 0. Translation invariance gives χP (β) = Vs⟨|L|2⟩β = Nd−1
s
PNs−1
x1=0 G1(x1).
Because e−SW > 0 everywhere and L(⃗x; I) = 1, χP (β) > 0, while |L(⃗x)| ≤1 gives χP (β) ≤
Vs. At β = 0, distinct spatial sites have independent Haar temporal links, so ⟨L(⃗x)L(⃗y)∗⟩0 =
δ⃗x,⃗y
1
N2
R
SU(N) |χfund(W)|2 dW =
1
N2 δ⃗x,⃗y by Schur orthogonality, yielding χP (0) =
1
N2 .
For part (2), slice Λ along the spatial coordinate x1 ∈ZNs. In local axial gauge between a
pair of adjacent slices (equivalently, upon integrating out the inter-slice links U1), each inter-slice
plaquette in the (1, µ) plane (µ̸ = 1) carries weight exp( β
N Re Tr(Uµ(x1)Uµ(x1 + 1)†)). Expanding
the exponential in characters of SU(N),
exp
 β
N Re Tr W

=
∞
X
k=0
(β/(2N))k
k!
 χfund(W) + χfund(W)
k =
X
R∈\
SU(N)
cR(β) χR(W),
has strictly non-negative coeﬀicients cR(β) ≥0 for every irreducible representation R (and cR(β) >
0 for β > 0) because tensor products of representations decompose with non-negative integer
multiplicities. By Osterwalder–Seiler [5], integrating out the inter-slice gauge links yields a compact,
self-adjoint, positive semi-definite spatial transfer matrix T1 ⪰0 on the gauge-invariant slice Hilbert
space H⊥with eigenvalues {λn}n≥0 ⊂[0, ∞). Because eL(x1; U) depends only on temporal links
strictly within slice x1, it acts as a bounded multiplication operator bL on H⊥, yielding the exact
spectral representation (with the convention 00 := 1 matching T 0
1 = I at x ∈{0, Ns})
G1(x) = Tr
 T Ns−x
1
bL T x
1 bL†
Tr(T Ns
1
)
= 1
Z
X
n,m
wn,m λNs−x
n
λx
m,
wn,m :=
⟨n|bL|m⟩
2 ≥0.
(5)
From (5), G1(x) ≥0 and G1(Ns −x) = G1(x) (swapping n ↔m since wn,m = |⟨n|bL|m⟩|2 =
|⟨m|bL†|n⟩|2, and charge conjugation U 7→U leaves T1 invariant while mapping bL 7→bL†, so wn,m =
wm,n in a charge-conjugation-symmetric eigenbasis, or directly by spatial reflection x1 7→−x1 on
G1(x) = ⟨eL(x)eL(0)∗⟩β = ⟨eL(−x)eL(0)∗⟩β = G1(Ns −x)). For 1 ≤x ≤Ns −1, Cauchy–Schwarz
on (5) gives
G1(x) = 1
Z
X
n,m
√wn,m λ
Ns−x+1
2
n
λ
x−1
2
m
√wn,m λ
Ns−x−1
2
n
λ
x+1
2
m

≤
p
G1(x −1) G1(x + 1),
proving (3). Since x 7→G1(x) is symmetric about Ns/2 and log-convex, it is non-increasing on
{0, 1, . . . , Ns/2}, and G1(0) = ⟨|eL(0)|2⟩β > 0.


4
LLUÍS ERIKSSON
For part (3), if G1(x0) = 0 for some x0 ∈{1, . . . , Ns/2}, log-convexity forces G1(1) = 0, hence
r1 = 0 and (4) reduces to χP ≥Nd−1
s
G1(0), which holds by G1(x) ≥0. Otherwise G1(x) > 0
for all x, and (3) implies G1(1)
G1(0) ≤
G1(2)
G1(1) ≤· · · ≤
G1(x)
G1(x−1); telescoping yields G1(x) ≥G1(0) rx
1
for 0 ≤x ≤Ns/2, and by symmetry G1(x) ≥G1(0) rmin(x,Ns−x)
1
for all x ∈{0, . . . , Ns −1}.
Summing over x = 0, . . . , Ns −1 for even Ns = 2M gives 1 + 2 PM−1
k=1 rk
1 + rM
1 = (1 + r1) PM−1
j=0 rj
1,
establishing (4). Finally, 0 ≤G1(x) ≤G1(0) ≤1 gives Nd−1
s
G1(0) ≤χP (β) ≤VsG1(0) ≤Vs.
□
3. Exact 2D SU(2) Finite-Torus and SU(3) Thermodynamic Solutions
In d = 1 (the 2D periodic torus TNs × TNτ , Ns ≥2, Nτ ≥1), the Migdal–Rusakov character
expansion [4, 7] expresses the exact Boltzmann kernel of a 2D cylinder of area A with boundary
Polyakov holonomies W1, W2 ∈SU(N) as
KA(W1, W2) = c1(β)A
X
R∈\
SU(N)
uR(β)A χR(W1) χR(W2),
uR(β) :=
cR(β)
dR c1(β) ∈[0, 1],
(6)
where cR(β) :=
R
SU(N) e
β
N Re Tr U χR(U) dµH(U) and dR := χR(I) is the dimension of R. For SU(2),
irreducible representations are indexed by k = 2j ∈Z≥0 (dj = k+1), with uk/2(β) = Ik+1(β)/I1(β),
where In(β) = P∞
m=0
(β/2)2m+n
m!(m+n)! is the modified Bessel function. For SU(3), the single-plaquette
partition function c1(β) = ZSU(3)(β) obeys the exact Bars–Green Toeplitz Bessel determinant
identity [2]
ZSU(3)(3x) =
∞
X
n=−∞
det

I|j−k+n|(x)

1≤j,k≤3,
u3(β) = d
dβ ln ZSU(3)(β) =
d
dx

ZSU(3)(3x)

3 ZSU(3)(3x)

x=β/3
,
(7)
and the exact 2D fundamental string tension is σSU(N)(β) := −ln ufund(β) > 0.
Theorem 3.1 (Exact 2D SU(2) Finite-Torus and SU(N) Thermodynamic Susceptibility). On the
2D periodic torus TNs × TNτ (Ns ≥2, Nτ ≥1) at any Wilson coupling β > 0:
(1) Exact 2D SU(2) finite-torus correlator and susceptibility: Setting ak := (Ik+1(β)/I1(β))Nτ ∈
(0, 1] (k ≥0, a0 = 1) and Znorm := P∞
k=0 aNs
k , we have
G1(x) =
1
4Znorm
∞
X
k=0

ax
k aNs−x
k+1
+ ax
k+1 aNs−x
k

(0 ≤x ≤Ns),
(8)
G1(0) = 1
2 −
1
4Znorm
∈
1
4, 1
2

,
(9)
χSU(2)
P
(β; Ns, Nτ) =
1
4Znorm
∞
X
k=0
(ak + ak+1)(aNs
k
−aNs
k+1)
ak −ak+1
,
(10)
with weak-coupling flat-torus limit limβ→∞χSU(2)
P
(β; Ns, Nτ) = Ns
2 .
(2) Strict all-coupling finite-size ordering via Bessel Turán log-concavity: For every
β > 0, Ns ≥2, and Nτ ≥1,
χSU(2)
P
(β; Ns, Nτ) < χTur
P (β; Ns, Nτ) := 1
4
(1 + a1)(1 −aNs
1 )
1 −a1
< χSU(2)
P
(β; ∞, Nτ) = 1
4
1 + a1
1 −a1
. (11)


EXACT BOUNDS FOR LATTICE YANG–MILLS POLYAKOV-LOOP SUSCEPTIBILITY
5
(3) Exact 2D SU(N) thermodynamic susceptibility (N ≥2): For every N ≥2, β > 0,
and Nτ ≥1,
χSU(N)
P
(β; ∞, Nτ) :=
lim
Ns→∞χSU(N)
P
(β; Ns, Nτ) =
1
N2
1 + ufund(β)Nτ
1 −ufund(β)Nτ =
1
N2 coth
σSU(N)(β) Nτ
2

,
(12)
where for physical SU(3), u3(β) is given explicitly by (7).
Proof. Cutting TNs × TNτ along the temporal loops at spatial positions 0 and x yields two cylin-
ders of areas xNτ and (Ns −x)Nτ.
Integrating (6) over the boundary holonomies W1, W2 ∈
SU(N) with insertion L(W1)L(W2)∗=
1
N2 χfund(W1)χfund(W2) and applying Schur orthogonality
R
dW χR1(W)χfund(W)χR2(W) = NR2
R1,fund ∈{0, 1} (Pieri’s rule) yields
GSU(N)
1
(x) =
1
N2 Znorm
X
R1,R2
 NR2
R1,fund
2 uR1(β)xNτ uR2(β)(Ns−x)Nτ ,
Znorm =
X
R
uR(β)NsNτ .
(13)
For part (1), in SU(2) the Clebsch–Gordan rule j ⊗1
2 = (j + 1
2) ⊕(j −1
2) selects precisely
the adjacent pairs (k, k + 1) and (k + 1, k) for k ∈Z≥0, proving (8).
Setting x = 0 gives
G1(0) =
1
4Znorm
P∞
k=0(aNs
k+1 + aNs
k ) = 2Znorm−1
4Znorm
= 1
2 −
1
4Znorm (with Znorm > 1 for β > 0), prov-
ing (9).
Summing (8) over x = 0, . . . , Ns −1 using PNs−1
x=0 (ax
kaNs−x
k+1
+ ax
k+1aNs−x
k
) = (ak +
ak+1) PNs−1
x=0 ax
kaNs−1−x
k+1
= (ak + ak+1)
aNs
k −aNs
k+1
ak−ak+1 yields (10). Moreover, since 0 < ak+1 < ak, every
summand in (10) satisfies 2NsaNs
k+1 ≤(ak + ak+1) PNs−1
x=0 ax
kaNs−1−x
k+1
≤2NsaNs
k . Summing over
k ≥0 and dividing by 4Znorm yields the exact all-coupling two-sided bound
Ns
2

1 −
1
Znorm

≤χSU(2)
P
(β; Ns, Nτ) ≤Ns
2 .
As β →∞at fixed Ns, Nτ, ak = (Ik+1(β)/I1(β))Nτ →1 for each fixed k, whence Znorm =
P∞
k=0 aNs
k
→∞and limβ→∞χSU(2)
P
(β; Ns, Nτ) = Ns
2 (matching flat commuting holonomies on T2,
where 1
π
R π
0 cos2 θ dθ = 1
2).
For part (2), we first prove the strict Bessel Turán inequality In+1(β)2 > In(β)In+2(β) for all
n ≥0, β > 0 directly from the Bessel identities I′
n+1 =
1
2(In + In+2), I′
n = In+1 + n
βIn, and
I′
n+2 = In+1 −n+2
β In+2:
d
dβ

In+1(β)2 −In(β)In+2(β)

= In+1(In + In+2) −

In+1 + n
β In

In+2
−In

In+1 −n + 2
β
In+2

= 2
β In(β)In+2(β) > 0.
Since In+1(0)2 −In(0)In+2(0) = 0 for every n ≥0, integrating from 0 to β > 0 gives In+1(β)2 >
In(β)In+2(β). Consequently ρk := ak+1/ak = (Ik+2(β)/Ik+1(β))Nτ is strictly decreasing in k ≥0,
so 0 < ρk < ρ0 = a1 < 1 for all k ≥1. Rewriting (10) as a convex average over the probability
weights pk := aNs
k /Znorm > 0 (P∞
k=0 pk = 1),
χSU(2)
P
(β; Ns, Nτ) = 1
4
∞
X
k=0
pk fNs(ρk),
fNs(ρ) := (1 + ρ)(1 −ρNs)
1 −ρ
= 1 + 2
Ns−1
X
j=1
ρj + ρNs.
Because fNs is strictly increasing on [0, 1), fNs(ρk) < fNs(a1) for every k ≥1 (while pk > 0),
proving χSU(2)
P
(β; Ns, Nτ) < 1
4fNs(a1) < 1
4
1+a1
1−a1 , which is (11).
For part (3), at fixed β > 0 and Nτ ≥1, evaluating the character expansion exp( β
N Re Tr U) =
P
R cR(β)χR(U) at U = I yields P
R d2
RuR(β) = eβ/c1(β) < ∞, hence P
R uR(β)Nτ ≤P
R uR(β) ≤


6
LLUÍS ERIKSSON
eβ/c1(β) < ∞. Strict positivity of the Wilson density implies 0 < uR(β) < 1 for every R̸ = 1
(since χR(U) = dR only on a finite center subgroup), and trace-class summability gives umax :=
maxR̸=1 uR(β) < 1. Thus Znorm = 1 + P
R̸=1 uR(β)NsNτ →1 as Ns →∞. Moreover, by Pieri’s
rule every irrep R2 satisfies #{R1 : NR2
R1,fund = 1} ≤N, so the total summed contribution to χSU(N)
P
from all pairs with R1̸ = 1 and R2̸ = 1 in (13) is bounded by
1
N2Znorm
Ns−1
X
x=0
X
R1,R2̸=1
NR2
R1,fund uxNτ
R1 u(Ns−x)Nτ
R2
≤Ns
N u(Ns−1)Nτ
max
X
R̸=1
uR(β)Nτ
Ns→∞
−−−−→0.
The only surviving pairs are (R1, R2) = (1, fund) and (R1, R2) = (fund, 1) (each with multiplicity
1 and ufund = ufund by charge conjugation), yielding
lim
Ns→∞
1
N2
Ns−1
X
x=0

ufund(β)xNτ + ufund(β)(Ns−x)Nτ 
=
1
N2
 
1
1 −uNτ
fund
+
uNτ
fund
1 −uNτ
fund
!
=
1
N2
1 + ufund(β)Nτ
1 −ufund(β)Nτ ,
proving (12). For SU(3), enforcing P3
a=1 θa ≡0 (mod 2π) in the Weyl integral via P
n∈Z ein(θ1+θ2+θ3)
and applying the Andréief determinant identity yields (7).
□
4. Volume-Independent 4D Bakry–Émery Confinement Ceilings and O(1/N4)
Variance
On the 4D periodic torus Λ = T3
Ns ×TNτ with even side lengths Ns, Nτ ≥4 (Vs = N3
s , V = VsNτ,
|E| = 4V ), consider both pure Wilson Yang–Mills (Nf = 0) and dynamical staggered lattice QCD
(Nf ∈Z≥1, bare quark mass m > 0):
dµdyn(U) := 1
Z e−SW (U) det D(U)
Nf dµH(U),
γ := β
N2 ≥0,
(14)
where SW (U) is as in (1) and D(U) = mI + Dhop(U) is the standard antiperiodic 4D staggered
Dirac operator (D†
hop = −Dhop, ϵDϵ = D†, det D(U) > 0). Equip SU(N)|E| with the bi-invariant
Hilbert–Schmidt Riemannian metric ⟨X, Y ⟩HS = Tr(X†Y ) on su(N)|E| and define the Bakry–Émery
curvature lower bound
κQCD := N
1
2 −24γ

−Nf
m + 1
2m2 ,
κYM := N
1
2 −24γ

.
(15)
For general Nf ≥0, write χconn
P
:= Vs(Varµdyn(Re L) + Varµdyn(Im L)); for pure Yang–Mills (Nf =
0), exact ZN center symmetry gives ⟨L⟩= 0 and χP = χconn
P
= Eµβ[bχP ].
Theorem 4.1 (Volume-Independent 4D Confinement Ceiling, O(1/N4) Variance, and Exponential
Tails). Assume κQCD > 0 on Λ = T3
Ns × TNτ (Ns, Nτ ≥4 even, N ≥2, Nf ≥0, m > 0). Then
µdyn satisfies the logarithmic Sobolev inequality LSI(κQCD), and:
(1) Exact pointwise complex gradient identity and uniform Lipschitz bound: For
every U ∈SU(N)|E|,
∇HS Re L(U)
2
HS +
∇HS Im L(U)
2
HS = Nτ
NVs


1 −1
Vs
X⃗
x∈T3
Ns
L(⃗x; U)
2


≤Nτ
NVs
,
(16)
∇HS
 |L(U)|22
HS ≤4Nτ
NVs
|L(U)|2.
(17)


EXACT BOUNDS FOR LATTICE YANG–MILLS POLYAKOV-LOOP SUSCEPTIBILITY
7
(2) Spatial-volume-independent confinement ceiling and Herbst concentration: For
every Nf ≥0 and every u > 0, setting cL := NκQCD
2Nτ
,
χconn
P
≤
Nτ
NκQCD

1 −Eµdyn

|L(⃗0)|2
<
Nτ
NκQCD
,
(18)
µdyn
|L| −E|L|
 ≥u

≤2 exp
 −cL Vs u2
.
(19)
In pure Yang–Mills (Nf = 0, γ <
1
48), χP (β) <
Nτ
N2( 1
2 −24γ) uniformly in Vs, whence
limVs→∞Eµβ[|L|2] = 0 (strict absence of spontaneous ZN center-symmetry breaking).
(3) Self-bootstrapping volume-independent O(1/N4) variance and exponential tail
for bχP = Vs|L|2 (pure YM, Nf = 0): For every γ < 1
48 and every t >
Nτ
NκYM ,
Varµβ
 bχP

≤
4Nτ
NκYM
χP (β) ≤
4N2
τ
N2κ2
YM
=
4N2
τ
N4  1
2 −24γ
2 ,
(20)
µβ
 bχP ≥t

≤exp

−cL
 
√
t −
r
Nτ
NκYM
!2
.
(21)
Proof. Since Ns, Nτ ≥4, no plaquette repeats a link, RicHS =
N
2 I, and each link participates
in 6 plaquettes, giving | HessHS SW (η, η)| ≤24γN∥η∥2
HS.
For Nf ≥1, setting H := D†D =
m2I −D2
hop ⪰m2I and G−:= DhopH−1 yields ∥G−∥op ≤
1
2m, ∥D−1∥op ≤m−1, ∥D′∥2
HS = 1
2∥η∥2
HS,
∥D′′∥1 ≤∥η∥2
HS, and
d2
ds2 (−Nf ln det D) = Nf Tr(G−D′′) + Nf Tr((D−1D′)2) (by ϵ-chiral annihi-
lation Tr(mH−1D′′) = 0), so HessHS(−Nf ln det D) ≥−Nf m+1
2m2 I.
Thus RicHS + HessHS Veﬀ≥
κQCDI, establishing LSI(κQCD) by Bakry–Émery [1].
For part (1), spatial links do not enter L(U). Differentiating along the geodesic U4(⃗x, τ)(s) =
esη⃗x,τ U4(⃗x, τ) (η⃗x,τ ∈su(N)) gives
d
ds

s=0
L(U(s)) =
1
VsN
X⃗
x,τ
Tr
 η⃗x,τ Wτ(⃗x)

,
where Wτ(⃗x) := U4(⃗x, τ) · · · U4(⃗x, Nτ −1)U4(⃗x, 0) · · · U4(⃗x, τ −1) ∈SU(N) satisfies Tr Wτ(⃗x) =
NL(⃗x; U). For any M ∈CN×N, the orthogonal projection onto su(N) under ⟨X, Y ⟩HS = Tr(X†Y )
is Πsu(N)(M) = 1
2(M −M†) −Tr(M−M†)
2N
IN, and Re Tr(ηM) = ⟨η, −Πsu(N)(M)⟩HS for η ∈su(N).
Writing W = Wτ(⃗x), the (⃗x, τ) gradient components of Re L and Im L are −
1
VsN Πsu(N)(W) and
−
1
VsN Πsu(N)(−iW), respectively. Because 1
2(W −W †) and 1
2(W + W †) are orthogonal under the
real inner product Re⟨A, B⟩HS = Re Tr(A†B) (equivalently, by the parallelogram law),
Πsu(N)(W)
2
HS +
Πsu(N)(−iW)
2
HS =

W −W †
2

2
HS
+

W + W †
2

2
HS
−| Tr(W −W †)|2 + | Tr(W + W †)|2
4N
= ∥W∥2
HS −| Tr W|2
N
= N
 1 −|L(⃗x; U)|2
.
Summing over all τ ∈ZNτ and⃗x ∈T3
Ns proves (16). Similarly, d
ds|L|2 =
2
VsN
P⃗
x,τ Re Tr(η⃗x,τ L
∗Wτ(⃗x)).
Setting M = L
∗Wτ(⃗x) gives ∥Πsu(N)(M)∥2
HS ≤∥M∥2
HS = N|L|2, and summing over VsNτ temporal
links proves (17).


8
LLUÍS ERIKSSON
For part (2), applying Poincaré’s inequality Var(f) ≤κ−1
QCDE[∥∇HSf∥2
HS] under LSI(κQCD) to
Re L and Im L and summing via (16) gives (18) (strictly <
Nτ
NκQCD since |L(⃗0)|2 > 0 on an open
set). To handle the locus {L = 0} smoothly, define fε(U) :=
q
|L(U)|2 + ε2 ∈C∞(SU(N)|E|) for
ε > 0. By (17), ∥∇HSfε∥2
HS = ∥∇HS(|L|2)∥2
HS
4(|L|2+ε2)
≤
Nτ
NVs uniformly in U and ε > 0. Since 0 ≤fε −|L| ≤ε
pointwise,
(fε −Efε) −(|L| −E|L|)
 ≤2ε. For any u > 0 and 0 < ε < u/2, Herbst’s sub-Gaussian
bound [3] applied to fε gives
µdyn
|L| −E|L|
 ≥u

≤µdyn
fε −Efε
 ≥u −2ε

≤2 exp
 −cL Vs (u −2ε)2
;
letting ε →0+ proves (19).
For part (3) (Nf = 0, ⟨L⟩= 0), applying Poincaré’s inequality to bχP = Vs|L|2 via (17) yields
Varµβ
 bχP

= V 2
s Varµβ
 |L|2
≤V 2
s
κYM
Eµβ
 4Nτ
NVs
|L|2

=
4Nτ
NκYM
χP (β) ≤
4N2
τ
N2κ2
YM
,
proving (20).
Finally, Jensen’s inequality and (18) give Eµβ[|L|] ≤
q
Eµβ[|L|2] =
p
χP /Vs ≤
p
Nτ/(NκYMVs). For t >
Nτ
NκYM , setting u := (
√
t −
p
Nτ/(NκYM))/√Vs > 0, the same u −2ε
shift on the one-sided Herbst upper tail µβ(fε −Efε ≥u −2ε) ≤exp(−cLVs(u −2ε)2) as ε →0+
cancels Vs identically and proves (21).
□
Remark 4.2 (Dynamical quarks (Nf ≥1) and explicit center breaking). When Nf ≥1, quarks
explicitly break ZN center symmetry, so ⟨L⟩dyn̸ = 0 in general. Both (18) (bounding χconn
P
) and (19)
remain unconditionally valid; however, in (20) the expectation VsE[|L|2] = χconn
P
+Vs|⟨L⟩|2 acquires
an explicit O(Vs) center-breaking term, so we report (20) strictly for pure Yang–Mills (Nf = 0) in
Table 3.
5. Certified 140-Digit Benchmarks, Lean 4 Verification, and Cross-Checks
All 26 discrete benchmark rows (Tables 1–3) are certified by certify_polyakov_susc.py in true
140-digit interval arithmetic (mp.mp.dps = mp.iv.dps = 140) using convergent power series with
explicit rigorous geometric/factorial remainder tails for every modified Bessel function In(x), the
Bars–Green determinant sum (7), and σSU(3)(β) = −ln u3(β) via binary scaling plus the atanh
series (zero black-box special functions, zero quadrature), with exact rational integer rounding
in Table 3. The standalone zero-import, zero-axiom Lean 4.36.0 file PolyakovSuscCerts.lean
passes lean -DwarningAsError=true with zero warnings and zero axioms across 6 theorems proved
strictly by rfl (verifying χRP
P
≤χP ≤χTur
P
≤χ∞
P
on Table 1, χ∞
P
> 1/9 on Table 2, and
exact rational Bakry–Émery ceilings on Table 3). Four independent pytest tests pass: (1) direct
2D SU(2) 4 × 2 Metropolis Monte Carlo at β = 2 plus reflection-positivity log-convexity; (2)
25,000-sample Haar SU(3) importance-sampling cross-check of (7) at β ∈{1, 2, 3, 4}; (3) 4D SU(3)
central finite-difference verification of (16) (to < 10−9) and (17); and (4) independent 100-digit
recomputation of all 26 rows using mp.besseli and mp.log.
Artifacts are archived at https:
//airr.science/papers/ARR-2026-7K7VSFS8DM8YNV8T/.
6. Limitations and Scope
We record four clear scope boundaries:
(1) Strong-coupling 4D Bakry–Émery window: Theorem 4.1 requires κQCD > 0 (γ < 1/48 in
pure Yang–Mills, e.g., β < 3/16 for SU(3)), which lies deep in the confined phase and does
not reach the 4D deconfinement critical coupling βc(Nτ) or continuum scaling regime.
(2) Dimensionality of exact closed forms: Theorem 3.1 relies on exact 2D Migdal–Rusakov
cylinder gluing, which has no closed-form character factorization in 4D.


EXACT BOUNDS FOR LATTICE YANG–MILLS POLYAKOV-LOOP SUSCEPTIBILITY
9
Table 1. Certified 140-digit exact 2D SU(2) torus Polyakov-loop susceptibility
benchmarks (Theorems 2.1–3.1), displaying the complete certified sandwich χRP
P
≤
χP < χTur
P
< χ∞
P alongside G1(0) ∈(1/4, 1/2).
β
Ns
Nτ
G1(0) interval
χRP
P
interval
χP (β; Ns, Nτ ) interval
χTur
P
interval
χ∞
P
interval
1/2
4
2
[0.250000, 0.250001]
[0.257713, 0.257714]
[0.257772, 0.257773]
[0.257772, 0.257773]
[0.257772, 0.257773]
1
4
2
[0.250002, 0.250003]
[0.279782, 0.279783]
[0.280609, 0.280610]
[0.280609, 0.280610]
[0.280612, 0.280613]
2
4
2
[0.250309, 0.250310]
[0.356754, 0.356755]
[0.364930, 0.364931]
[0.365007, 0.365008]
[0.365459, 0.365460]
3
4
2
[0.252679, 0.252680]
[0.460877, 0.460878]
[0.481464, 0.481465]
[0.482766, 0.482767]
[0.488047, 0.488048]
4
4
2
[0.258535, 0.258536]
[0.573833, 0.573834]
[0.603601, 0.603602]
[0.609657, 0.609658]
[0.631874, 0.631875]
2
6
2
[0.250010, 0.250011]
[0.363220, 0.363221]
[0.365441, 0.365442]
[0.365443, 0.365444]
[0.365459, 0.365460]
2
8
2
[0.250000, 0.250001]
[0.365013, 0.365014]
[0.365459, 0.365460]
[0.365459, 0.365460]
[0.365459, 0.365460]
2
4
4
[0.250000, 0.250001]
[0.267929, 0.267930]
[0.268238, 0.268239]
[0.268238, 0.268239]
[0.268238, 0.268239]
4
4
4
[0.250308, 0.250309]
[0.356679, 0.356680]
[0.364848, 0.364849]
[0.364941, 0.364942]
[0.365393, 0.365394]
6
6
2
[0.259375, 0.259376]
[0.837771, 0.837772]
[0.897279, 0.897280]
[0.908810, 0.908811]
[0.945460, 0.945461]
Table 2. Certified 140-digit exact 2D SU(3) thermodynamic Polyakov-loop suscep-
tibility χSU(3)
P
(β; ∞, Nτ) = 1
9 coth(σSU(3)(β)Nτ/2) via the Bars–Green 3×3 Toeplitz
Bessel determinant (7) (strictly above the strong-coupling value 1/9 ≈0.111111).
β
Nτ
u3(β) interval
σSU(3)(β) interval
χSU(3)
P
(β; ∞, Nτ) interval
1
2
[0.060126, 0.060127]
[2.811303, 2.811304]
[0.111917, 0.111918]
2
2
[0.128627, 0.128628]
[2.050832, 2.050833]
[0.114849, 0.114850]
3
2
[0.203075, 0.203076]
[1.594179, 1.594180]
[0.120669, 0.120670]
4
2
[0.279619, 0.279620]
[1.274326, 1.274327]
[0.129959, 0.129960]
6
2
[0.422531, 0.422532]
[0.861490, 0.861491]
[0.159407, 0.159408]
3
4
[0.203075, 0.203076]
[1.594179, 1.594180]
[0.111489, 0.111490]
6
4
[0.422531, 0.422532]
[0.861490, 0.861491]
[0.118427, 0.118428]
9
4
[0.580375, 0.580376]
[0.544079, 0.544080]
[0.139550, 0.139551]
Table 3. Certified 4D Bakry–Émery spatial-volume-independent confinement ceil-
ings χconn
P
<
Nτ
Nκ (↑), pure-YM O(1/N4) susceptibility-estimator variance ceilings
Var(bχP ) (↑, marked — for Nf = 2 due to explicit center breaking), and Herbst
rates cL = Nκ
2Nτ (↓) from Theorem 4.1.
N
Nf
m
γ
Nτ
κ (↓)
χconn
P
ceiling (↑)
Var(bχP ) ceiling (↑)
cL (↓)
2
0
—
1/100
4
0.520000
3.846154
59.171598
0.130000
3
0
—
1/100
4
0.780000
1.709402
11.688217
0.292500
3
0
—
1/60
4
0.300000
4.444445
79.012346
0.112500
3
0
—
1/100
6
0.780000
2.564103
26.298488
0.195000
4
0
—
1/100
4
1.040000
0.961539
3.698225
0.520000
5
0
—
1/100
4
1.300000
0.615385
1.514793
0.812500
3
2
3
1/100
4
0.335555
3.973510
—
0.125833
3
2
4
1/100
4
0.467500
2.852050
—
0.175312
(3) Center-breaking quark fields: As noted in Remark 4.2, Theorem 4.1(3)’s volume-independent
O(1/N4) variance ceiling (20) requires exact ZN center symmetry (Nf = 0); for Nf ≥1,
the connected susceptibility ceiling (18) and Herbst bound (19) remain valid.
(4) Scope of Lean 4 verification: PolyakovSuscCerts.lean formally verifies all 26 discrete
interval inequalities and exact rational Bakry–Émery bounds in Tables 1–3; the analytical
proofs of Theorems 2.1–4.1 are verified by human inspection and four independent pytest
numerical checks.


10
LLUÍS ERIKSSON
β
χSU(2)
P
0
1
2
3
4
5
6
0.2
0.4
0.6
0.8
1.0
Ns = ∞exact
Ns = 6 exact
Ns = 4 exact
Ns = 4 RP floor χRP
P
(a) 2D SU(2) (Nτ = 2) exact vs. RP floor
γ
χP ceiling
0.000
0.004
0.008
0.012
0.016
0
1
2
3
4
5
6
SU(2)
SU(3)
SU(4)
SU(5)
(b) 4D pure YM (Nτ = 4) confinement ceiling
Figure 1. Exact 2D SU(2) Polyakov-loop susceptibility and 4D pure Yang–Mills
confinement ceilings. (a) Exact 2D SU(2) susceptibility χP (β; Ns, 2) for Ns = 4, 6, ∞
(Theorem 3.1, strictly ordered below Ns = ∞) contrasted with the all-coupling
reflection-positivity spectral floor χRP
P
at Ns = 4 (dashed, Theorem 2.1; dotted
line marks χP (0) = 1/4). (b) Spatial-volume-independent 4D Bakry–Émery con-
finement ceiling
Nτ
N2( 1
2 −24γ) (exhibiting explicit 1/N2 suppression) at Nτ = 4 for
N ∈{2, 3, 4, 5} vs. γ = β/N2 < 1/48 (Theorem 4.1; dots mark Table 3 benchmarks).
Within these rigorous boundaries, Theorems 2.1–4.1 establish all-coupling reflection-positivity
spectral floors, exact 2D SU(2) and SU(3) susceptibility benchmarks, and cluster-expansion-free
spatial-volume-independent 4D confinement ceilings and O(1/N4) estimator variance bounds.
References
[1] Dominique Bakry and Michel Émery. Diffusions hypercontractives. In Séminaire de Probabilités XIX, volume 1123
of Lecture Notes in Math., pages 177–206. Springer, 1985.
[2] Itzhak Bars and Frederic Green. Complete integration of U(N) lattice gauge theory in a large-N limit. Phys. Rev.
D, 20(12):3311–3330, 1979.
[3] Michel Ledoux. The Concentration of Measure Phenomenon, volume 89 of Mathematical Surveys and Monographs.
American Mathematical Society, Providence, RI, 2001.
[4] Alexander A. Migdal. Recursion equations in gauge field theories. Sov. Phys. JETP, 42(3):413–418, 1975.
[5] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Ann. Phys., 110(2):440–471, 1978.
[6] Alexander M. Polyakov. Thermal properties of gauge fields and quark liberation. Phys. Lett. B, 72(4):477–480,
1978.
[7] Boris Ye. Rusakov. Loop averages and partition functions in U(N) gauge theory on two-dimensional manifolds.
Mod. Phys. Lett. A, 5(9):693–703, 1990.
[8] Benjamin Svetitsky and Laurence G. Yaffe. Critical behavior at finite-temperature confinement transitions. Nucl.
Phys. B, 210(4):423–447, 1982.
Independent Researcher, Östersund, Sweden
URL: https://airr.science/papers/ARR-2026-7K7VSFS8DM8YNV8T/
