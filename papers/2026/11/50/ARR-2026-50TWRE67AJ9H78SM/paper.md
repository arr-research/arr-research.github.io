# Exact All-Coupling 't Hooft Center-Vortex Free-Energy Bounds, Four-Line Ginibre Vortex Domination, and Constructive Electric-Flux Area Laws in d-Dimensional SU(N) Lattice Yang-Mills Theory

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-50TWRE67AJ9H78SM` (v1)  
**Canonical PDF SHA-256:** `ea32af5a49a9210cf2a439ec1f6fd7677fba9843e8e9b52de5ff9e40a3f20fad`

---

AIRR.SCIENCE · ARR-2026-50TWRE67AJ9H78SM v1 [Mathematical Physics] 29 Nov 2026
EXACT ALL-COUPLING ’T HOOFT CENTER-VORTEX FREE-ENERGY
BOUNDS, FOUR-LINE GINIBRE VORTEX DOMINATION, AND
CONSTRUCTIVE ELECTRIC-FLUX AREA LAWS IN d-DIMENSIONAL SU(N)
LATTICE YANG–MILLS THEORY
LLUÍS ERIKSSON
Abstract. We prove four self-contained, cluster-expansion-free theorems governing ’t Hooft center-
vortex free energies Fvortex(z) and dual electric-flux free energies Felec(e) on d-dimensional periodic
hypercubic tori Td
L (d ≥2, Lµ ≥2) in SU(N) (N ≥2) lattice Yang–Mills theory:
(1) Exact electric-flux Fourier positivity and SU(2) self-duality: Via the commuting unitary ZN
center-twist operator Γ(z) on the Osterwalder–Seiler transfer matrix T , every electric-flux
partition function Zelec(e) is strictly positive for all pure Wilson couplings β > 0 (all L1 ≥2)
and for all SU(2) fundamental–adjoint (Bhanot–Creutz) couplings βF̸ = 0, βA ∈R (all even
L1 ≥2).
Consequently, Fvortex(e2πik/N) > 0 strictly for 1 ≤k ≤N −1, and for SU(2),
Felec(1) = −ln tanh( 1
2Fvortex(−1)) > 2e−Fvortex(−1) identically.
(2) All-coupling non-Abelian plaquette-weighted Jensen ceiling:
Charge-conjugation symmetry
and Jensen’s inequality yield 0 < Fvortex(Td
L; e2πik/N) ≤β(1 −cos 2πk
N )P (1,2)
Td
L
(SU(N), β)L⊥
for all β > 0.
Proving an exact d-way axial-gauge Hölder upper bound fΛL−1(β) ≤
2
d ln c0(SU(N), d
2β) and combining it with free-BC ladder/axial-gauge variational lower bounds
and periodic–free comparison certifies a strictly sub-trivial asymptotic ceiling P hi
d (SU(N), β) <
1 on isotropic tori across all couplings.
(3) Four-line Ginibre vortex domination and Weighted-Kraft electric-flux area law uniformly in
βA ∈R: For SU(2) Bhanot–Creutz theory on any torus Td
L (d ≥3), F SU(2)
vortex(−1; βF , βA) ≤
F Z2
vortex(−1; |βF |)
holds
for
all
βF , βA
∈
R.
A
prefix-free
Weighted-Kraft
queue-
closure encoding of connected closed mod-2 plaquette surfaces gives 1 −e−F SU(2)
vortex(−1) ≤
2L⊥(Bd tanh |βF |)L1L2 with exact algebraic constants B3 =
11+3
√
13
2
≈10.908327 and
B4 ≈42.902777, proving a strictly positive electric-flux string tension σSU(2)
elec
(βF , βA) ≥
−ln(Bd tanh |βF |) > 0 uniformly in βA ∈R whenever |βF | < artanh(1/Bd).
(4) Exact
2D
SU(N)
torus
identities:
On T2
L1,L2
of area A
=
L1L2,
Z2D
elec(e; A)
=
∑
|λ|≡e (mod N) cλ(β)A, proving σ2D
elec(SU(2), β) = −ln(I2(β)/I1(β)) = σ2D
1/2(β) > 0 for all
β > 0. Twenty-four 140-digit zero-quadrature mpmath.iv certificates and a standalone zero-
import, zero-axiom Lean 4.36.0 kernel (ThooftVorticesCerts.lean) verify all algebraic and
numerical inequalities.
1. Introduction and Honest Scope
In ’t Hooft’s formulation of confinement in SU(N) gauge theory on a periodic torus [13, 14],
inserting a center-group twist z = e2πik/NIN ∈Z(SU(N)) ∼= ZN into the plaquettes of a co-closed
(d −2)-dimensional stack Σ∗dual to the (1, 2)-plane forces a magnetic center-vortex flux through
the (1, 2)-plane. Its free-energy cost Fvortex(z) := −ln(Ztw(z)/Z0) is related by exact discrete ZN
Fourier transform to the electric-flux partition functions Zelec(e) [14, 7, 15, 6, 5]: exponential area-
law decay Fvortex(z) ∼L⊥e−σelecL1L2 is equivalent to a strictly positive ’t Hooft electric-flux string
tension σelec > 0 (confinement of color-electric flux), whereas non-vanishing vortex surface tension
Fvortex(z) ∼˜σL⊥signals deconfinement or screening of magnetic disorder.
Date: November 29, 2026.
Independent Researcher, Östersund, Sweden | https://airr.science/papers/ARR-2026-50TWRE67AJ9H78SM/


2
LLUÍS ERIKSSON
While classic Mack–Petkova [7, 8] and Tomboulis–Yaffe [15] comparisons relate SU(2) vortices
to Z2 gauge theory and reflection-positive Peierls bounds, a completely self-contained, cluster-
expansion-free treatment that simultaneously covers (i) exact all-coupling electric-flux positivity
across arbitrary signed adjoint couplings βA ∈R, (ii) sharp non-Abelian plaquette-weighted all-
coupling vortex ceilings for general SU(N), (iii) sharp prefix-free closed-surface entropy constants
B3, B4 yielding explicit finite-torus decay and all-βA electric-flux area laws, and (iv) machine-
verified high-precision certificates across 2D, 3D, and 4D does not appear in a single elementary
reference.
In this paper, we establish four self-contained theorems:
• Exact ’t Hooft electric-flux positivity and SU(2) self-duality (Section 2): Explicit verification
of the commuting ZN twist operator Γ(z) on the Osterwalder–Seiler transfer matrix T ,
covering both pure Wilson SU(N) (β > 0, all L1 ≥2) and arbitrary-βA SU(2) Bhanot–
Creutz actions (βF̸ = 0, βA ∈R, all even L1 ≥2).
• All-coupling non-Abelian Jensen ceilings via d-way axial-gauge Hölder bounds (Section 3):
Charge-conjugation elimination of ⟨Im Tr Up⟩plus a three-line d-way axial-gauge Hölder up-
per bound fΛL−1(β) ≤2
d ln c0(SU(N), d
2β) and axial-gauge Gibbs–Bogoliubov lower bounds
certifying strictly sub-trivial P hi
d (SU(N), β) < 1 across 3D/4D SU(2), SU(3), SU(4).
• Four-line Ginibre vortex domination and Weighted-Kraft queue-closure area law (Section 4):
Exact domination F SU(2)
vortex(−1; βF , βA) ≤F Z2
vortex(−1; |βF |) for all βF , βA ∈R combined with
a prefix-free queue-closure Kraft inequality giving B3 = 11+3
√
13
2
≈10.908327 and B4 ≈
42.902777 with no geometric-series prefactor, proving σSU(2)
elec
(βF , βA) ≥−ln(Bd tanh |βF |) >
0 uniformly for all βA ∈R whenever |βF | < artanh(1/Bd).
• Exact 2D SU(N) torus formulas and 24-benchmark 140-digit / zero-axiom Lean 4 audit
(Sections 5–6): Exact 2D electric-flux equality σ2D
elec = σ2D
1/2 = −ln(I2(β)/I1(β)), 24 zero-
quadrature mpmath.iv certificates, and a 5-theorem zero-axiom Lean 4.36.0 verifier.
Remark 1.1 (Honest Scope and Non-Claims). All results in this paper hold for finite-volume and
thermodynamic-limit lattice Yang–Mills theory at fixed lattice spacing a = 1. Theorems 2.1, 3.2,
and 5.1 hold at all couplings β > 0, whereas the constructive d ≥3 electric-flux area law in
Theorem 4.1 holds in the strong-fundamental strip |βF | < artanh(1/Bd) (uniformly for all βA ∈
(−∞, +∞)), well below the 4D weak-coupling scaling window. This paper does not construct a 4D
continuum limit or a continuum mass gap and does not claim any resolution of the Clay Millennium
Yang–Mills Existence and Mass Gap Problem.
2. Exact ’t Hooft Electric-Flux Fourier Positivity and SU(2) Self-Duality
Fix d ≥2, N ≥2, and a periodic hypercubic torus Td
L := ∏d
µ=1(Z/LµZ) with Lµ ≥2 for every
µ ∈{1, . . . , d}. Let E(Td
L) and P(Td
L) denote the sets of oriented links and unoriented plaquettes,
and set the transverse (d−2)-volume L⊥:= ∏d
µ=3 Lµ (with L⊥:= 1 when d = 2). Fix the co-closed
stack of (1, 2)-plaquettes
Σ∗:=
{
p = (0, 0, x⊥; 1, 2) ∈P(Td
L) : x⊥∈Td−2
L⊥
}
,
|Σ∗| = L⊥.
For any center element z = e2πik/NIN ∈Z(SU(N)) (k ∈{0, . . . , N −1}), define the twisted Wilson
partition function [16, 14]
Ztw(z) :=
∫
SU(N)|E| exp

β
N
∑
p/∈Σ∗
Re Tr(Up) + β
N
∑
p∈Σ∗
Re Tr(zUp)

∏
b∈E
dUb,
(1)


’T HOOFT CENTER-VORTEX BOUNDS AND CONSTRUCTIVE ELECTRIC-FLUX AREA LAWS
3
with untwisted partition function Z0 := Ztw(1). For SU(2), we also consider the two-parameter
fundamental–adjoint (Bhanot–Creutz) action [2] with (βF , βA) ∈R2:
ZBC
tw (z; βF , βA) :=
∫
SU(2)|E| exp

∑
p/∈Σ∗
βF
2 Tr(Up) +
∑
p∈Σ∗
βF
2 Tr(zUp) +
∑
p∈P
βA
3 Tradj(Up)

∏
b∈E
dUb,
(2)
noting that Tradj(zUp) = (Tr(zUp))2 −1 = (Tr Up)2 −1 = Tradj(Up) is strictly invariant under
z = ±I2. Define the ’t Hooft center-vortex free energy and discrete electric-flux partition functions
(e ∈{0, . . . , N −1}) by
Fvortex(z) := −ln Ztw(z)
Z0
,
Zelec(e) := 1
N
N−1
∑
k=0
e−2πike/N Ztw
(
e2πik/N)
.
Theorem 2.1 (Exact Electric-Flux Fourier Positivity and SU(2) Self-Duality). Let d ≥2, N ≥2,
and L1, . . . , Ld ≥2.
(1) (Pure Wilson SU(N) for all β > 0 and all L1 ≥2) For every e ∈{0, . . . , N −1}, Zelec(e) > 0
strictly. Consequently, for every non-trivial center twist 1 ≤k ≤N −1,
0 < Ztw
(
e2πik/N)
< Z0,
Fvortex
(
e2πik/N)
> 0.
(2) (SU(2) Bhanot–Creutz for arbitrary βA ∈R) The strict positivity ZBC
elec(e) > 0 (e ∈{0, 1})
holds for all L1 ≥2 whenever βF > 0 and βA ≥0, and holds for all even L1 ≥2 whenever
βF̸ = 0 and βA ∈R is arbitrary (including βA < 0).
(3) (Exact SU(2) electric-flux ordering and self-dual involution) Whenever Zelec(0), Zelec(1) > 0,
we have Zelec(0) > Zelec(1) > 0, and defining Felec(1) := −ln(Zelec(1)/Zelec(0)) > 0,
e−Felec(1) = tanh
(Fvortex(−1)
2
)
,
Felec(1) = −ln tanh
(Fvortex(−1)
2
)
> 2 e−Fvortex(−1).
(3)
Proof. Slice Td
L along direction 1 into L1 spatial slices Ω:= SU(N)Eslice, where Eslice consists of all
links orthogonal to direction 1. Let w(g) denote the single-plaquette Boltzmann weight: w(g) =
exp( β
N Re Tr g) for pure Wilson, or w(g) = exp( βF
2 Tr g + βA
3 Tradj g) for SU(2) Bhanot–Creutz.
Since w is real, smooth, strictly positive, and class-invariant with w(g−1) = w(g), its Peter–Weyl
expansion w(g) = ∑
λ∈\
SU(N) dλcλχλ(g) has real coeﬀicients cλ obeying ∑
λ d2
λ|cλ| < ∞. Following
Osterwalder–Seiler [10, 12], let Pgauge be the orthogonal projection onto gauge-invariant functions
Hphys := PgaugeL2(Ω), let W be the linkwise convolution operator with kernel ∏
e∈Eslice w(Ue(U ′
e)−1),
and let V(U) := ∏
p⊂slice w(Up) > 0. Since w is conjugation-invariant (class-invariant), W com-
mutes with Pgauge, and the self-adjoint, trace-class transfer matrix T := PgaugeV1/2WV1/2Pgauge
satisfies Z0 = TrHphys(T L1).
Let E∗:= {(0, x⊥; 2) : x⊥∈Td−2
L⊥} ⊂Eslice be the set of 2-directed links at x2 = 0, and define
the unitary ZN-representation Γ(z) on L2(Ω) by (Γ(z)ψ)(U) := ψ(U(z)), where (U(z))e := zUe for
e ∈E∗and Ue for e /∈E∗. Because z ∈Z(SU(N)) is central:
• Γ(z) commutes with every spatial gauge transformation Vx, hence with Pgauge.
• Every spatial plaquette p ⊂slice is invariant under U 7→U(z): if p lies in a (µ, ν)-plane
with 2 < µ < ν, it meets no link of E∗; if p lies in a (2, ν)-plane (ν ≥3) at x2 = 0, it
traverses two distinct links (0, x⊥; 2) and (0, x⊥+ ˆν; 2) of E∗(distinct since Lν ≥2) in
opposite orientations, contributing z · z−1 = IN. Hence Γ(z) commutes with V.
• On every link e ∈E∗, (zUe)(zU ′
e)−1 = Ue(U ′
e)−1, so Γ(z) commutes with W.


4
LLUÍS ERIKSSON
Thus Γ(z) commutes with T . Moreover, inserting Γ(z)T between slices x1 = 0 and x1 = 1 multiplies
precisely the temporal plaquettes p ∈Σ∗by z, giving the exact trace identity
Ztw(z) = TrHphys
(
Γ(z) T L1)
.
Decompose Hphys = ⊕N−1
e=0 He into the orthogonal eigenspaces of Γ via the projections Pe :=
1
N
∑N−1
k=0 e−2πike/NΓ(e2πik/N), and set Te := T |He.
Then Zelec(e) = TrHe(T L1
e
) for every e ∈
{0, . . . , N −1}.
To see that every sector He is non-zero, let P2(U) := ∏L2−1
x2=0 U(x2,0⊥;2) be a single spatial Polyakov
loop winding along direction 2. Then ψe(U) := (Tr P2(U))e ∈Hphys satisfies Γ(z)ψe = zeψe (since
P2 crosses E∗once) and ψe(I) = Ne ≥1, so ψe ∈He \ {0}.
Part (1) and βF > 0, βA ≥0 of Part (2): For pure Wilson β > 0, Re Tr(U) = 1
2(χfund(U) +
χfund(U)) is a non-negative linear combination of characters, and every λ ∈\
SU(N) appears in
(fund ⊕fund)⊗m for some m ≥0; hence cλ(β) > 0 strictly for every λ ∈\
SU(N). The same holds
for SU(2) Bhanot–Creutz when βF > 0, βA ≥0 since Tradj = χ1 is a character. In the Peter–
Weyl basis of L2(Ω), W is diagonal with strictly positive eigenvalues ∏
e cλe > 0, so T |Hphys > 0
strictly and Zelec(e) = TrHe(T L1
e
) > 0 for every L1 ≥2 and every e. Inverse Fourier transform
gives Ztw(e2πik/N) = ∑N−1
e=0 cos( 2πke
N )Zelec(e) < ∑N−1
e=0 Zelec(e) = Z0 (strict because Zelec(1) > 0
and cos( 2πk
N ) < 1 for 1 ≤k ≤N −1), while pointwise positivity of the real integrand in (1) gives
Ztw(z) > 0.
Arbitrary βA ∈R in Part (2): When βF̸ = 0 and βA ∈R is arbitrary, T0 and T1 are still
self-adjoint trace-class operators, so for every even L1 ≥2, T L1
e
= (T L1/2
e
)2 ≥0.
Moreover,
c0 =
∫
w(U) dU > 0, and because βF̸ = 0 implies w(−U)̸ = w(U), Peter–Weyl completeness
guarantees at least one half-integer j ∈Z≥0 + 1
2 with cj(βF , βA)̸ = 0. Then ψ(0) ≡1 ∈H0 and
ψ(j)(U) := χj(P2(U)) ∈H1 are non-zero eigenfunctions of W with non-zero eigenvalues c|Eslice|
0
and cL2
j c|Eslice|−L2
0
respectively.
Since V > 0 commutes with both Pgauge and Γ(z), the vectors
ϕ(0) := V−1/2ψ(0) ∈H0 and ϕ(1) := V−1/2ψ(j) ∈H1 satisfy ⟨ϕ(e), Teϕ(e)⟩= ⟨ψ(e), Wψ(e)⟩̸ = 0
(taking ψ(1) := ψ(j)), so Te̸ = 0 and hence TrHe((T L1/2
e
)2) > 0 for both e ∈{0, 1}.
Part (3): For N = 2, Z0 = Zelec(0) + Zelec(1) and 0 < Ztw(−1) = Zelec(0) −Zelec(1), giving
Zelec(0) > Zelec(1) > 0 and
e−Felec(1) = Zelec(1)
Zelec(0) = Z0 −Ztw(−1)
Z0 + Ztw(−1) = 1 −e−Fvortex(−1)
1 + e−Fvortex(−1) = tanh
(Fvortex(−1)
2
)
.
Finally, setting y := e−Fvortex(−1) ∈(0, 1), we have Felec(1) = ln 1+y
1−y = 2 ∑∞
m=0
y2m+1
2m+1 > 2y, complet-
ing the proof.
□
3. All-Coupling Non-Abelian Plaquette-Weighted Jensen Ceiling via d-Way
Axial-Gauge Hölder Bounds
We now bound Fvortex(z) from above for general SU(N) at all couplings β > 0 without in-
voking Abelian link shifts (which fail to distribute a non-Abelian center twist across plaquettes
because V /∈Z(SU(N)) does not commute with Ub). Write fTd
L(SU(N), β) := |P(Td
L)|−1 ln Z0(β),
let P (1,2)
Td
L
(SU(N), β) := ⟨1
N Re Tr Up⟩Td
L,β denote the (1, 2)-plane plaquette expectation (identical
for all p ∥(1, 2) by translation invariance), and let PTd
L(SU(N), β) := ∂βfTd
L(SU(N), β) denote
the orientation-averaged plaquette expectation (note that P (1,2)
Td
L
(SU(N), β) = PTd
L(SU(N), β) iden-
tically whenever d = 2 or Td
L is isotropic with L1 = · · · = Ld = L, by permutation symmetry


’T HOOFT CENTER-VORTEX BOUNDS AND CONSTRUCTIVE ELECTRIC-FLUX AREA LAWS
5
of coordinate axes). Let Z1(SU(N), h) :=
∫
SU(N) eh Re Tr U dU, c0(SU(N), β) := Z1(SU(N), β/N),
uN(h) := 1
N ∂h ln Z1(SU(N), h), and ΛN(h) := Nh uN(h) −ln Z1(SU(N), h).
Lemma 3.1 (Exact d-Way Axial-Gauge Hölder Upper Bound and Free-BC Lower Envelope). Let
d ≥2, N ≥2, β > 0, and let ΛL−1 := {0, . . . , L −1}d ⊂Td
L (L ≥2) denote the free-boundary hy-
percube with free energy per plaquette fΛL−1(SU(N), β) := |P(ΛL−1)|−1 ln ZΛL−1(SU(N), β). Then:
(1) (d-way axial-gauge Hölder upper bound)
fΛL−1(SU(N), β) ≤fhi
d (SU(N), β) := 2
d ln c0
(
SU(N), d
2β
)
.
(4)
(2) (Ladder and axial-gauge Gibbs–Bogoliubov lower bound) Setting
flo
d (SU(N), β) := max
(
2
d ln c0(SU(N), β),
sup
h≥0
{
β
(2
duN(h)2 + d −2
d
uN(h)4
)
−2
dΛN(h)
})
,
(5)
we have lim infL→∞fΛL−1(SU(N), β)
≥
flo
d (SU(N), β) (specifically,
the ladder term
2
d ln c0(SU(N), β) holds with zero O(L−1) error at every L ≥2, and the axial-gauge
Gibbs–Bogoliubov term carries only an O(L−1) link/plaquette ratio correction as L →∞).
(3) (Periodic–free comparison) |fTd
L(SU(N), β) −(1 −L−1)2fΛL−1(SU(N), β)| ≤2β/L.
Proof. (1) For each coordinate direction α ∈{1, . . . , d}, let Sα(U) :=
β
N
∑
µ̸=α
∑
p∥(α,µ) Re Tr(Up)
be the sum over the d −1 plaquette orientations containing direction α.
Every plaquette p ∥
(µ, ν) appears in exactly two sums (Sµ and Sν), so SW (U) = 1
2
∑d
α=1 Sα(U) = 1
d
∑d
α=1( d
2Sα(U)).
Applying d-way Hölder’s inequality with exponents (d, . . . , d) gives
ZΛL−1(β) ≤
d
∏
α=1
(∫
exp
(d
2Sα(U)
)
dU
)1/d
.
In the α-th integral on free-BC ΛL−1, the α-directed links form a forest (no cycles); setting U(x;α) =
IN by gauge invariance reduces every (α, µ)-plaquette (µ̸ = α) to W(x;µ) := U(x;µ)U −1
(x+ˆα;µ). Since
distinct µ̸ = α use disjoint sets of links, the change of variables (U(x;µ)) 7→(W(x;µ)) (retaining
the base-slice links at xα = 0) preserves Haar measure, so all |Pα| = 2
d|P(ΛL−1)| plaquettes in
Sα are simultaneously independent. Hence
∫
exp( d
2Sα) dU = c0(SU(N), d
2β)
2
d |P(ΛL−1)|, and taking
|P(ΛL−1)|−1 ln(·) proves (4).
(2) In the same axial gauge U(x;1) = IN for S1, iterating U(t+1,x⊥;µ) = W −1
(t,x⊥;µ)U(t,x⊥;µ) from
t = 0 gives U(x1,x⊥;µ) =
(∏0
t=x1−1 W −1
(t,x⊥;µ)
)
U(0,x⊥;µ) (left-ordered product from t = x1 −1 down
to 0) for every µ ≥2. Because the base-slice links U(0,x⊥;µ) are independent uniform Haar vari-
ables untouched by S1, every spatial plaquette p /∈P1 has ⟨Re Tr Up⟩S1 = 0. Jensen’s inequality
on
∫
eS1+(SW −S1)dU ≥ZS1e⟨SW −S1⟩S1 = c0(SU(N), β)
2
d |P(ΛL−1)| yields the exact ladder bound
fΛL−1(β) ≥
2
d ln c0(SU(N), β).
For the axial-gauge Gibbs–Bogoliubov bound, fix U(x;1) = IN
and take the product trial density ρh(U) := ∏
b∈Efree Z1(SU(N), h)−1eh Re Tr Ub on the remaining
(d −1)Ld−1(L −1) = ( 2
d + O(L−1))|P(ΛL−1)| links; by SU(N)-conjugation invariance Eρh[Ub] =
uN(h)IN, so each temporal plaquette (2 free links, fraction
2
d) has mean uN(h)2, each spatial
plaquette (4 free links, fraction d−2
d ) has mean uN(h)4, and Gibbs’ variational principle gives (5).


6
LLUÍS ERIKSSON
(3) The set P(Td
L) \ P(ΛL−1) has cardinality
(d
2
)
(2L −1)Ld−2 ≤2
L|P(Td
L)|, and each plaquette
contributes at most ±β to SW , giving e−β|∆P|ZΛL−1 ≤ZTd
L ≤e+β|∆P|ZΛL−1 and hence |fTd
L −(1 −
L−1)2fΛL−1| ≤2β/L.
□
Theorem 3.2 (All-Coupling Non-Abelian Plaquette-Weighted Jensen Ceiling). For every d ≥2,
N ≥2, β > 0, torus Td
L (Lµ ≥2), and non-trivial center twist z = e2πik/NIN (1 ≤k ≤N −1):
(1) (Exact finite-torus plaquette-weighted ceiling)
0 < Fvortex
(
Td
L; e2πik/N)
≤β
(
1 −cos 2πk
N
)
P (1,2)
Td
L
(SU(N), β) L⊥≤β
(
1 −cos 2πk
N
)
L⊥,
(6)
where P (1,2)
Td
L
(SU(N), β) = PTd
L(SU(N), β) = ∂βfTd
L(SU(N), β) whenever d = 2 or Td
L is
isotropic (L1 = · · · = Ld = L).
(2) (Strict sub-trivial asymptotic ceiling via convexity) On isotropic tori Td
L (L1 = · · · = Ld =
L), setting
P hi
d (SU(N), β) := inf
β2>β
fhi
d (SU(N), β2) −flo
d (SU(N), β)
β2 −β
< 1,
(7)
we have lim supL→∞PTd
L(SU(N), β) ≤P hi
d (SU(N), β) < 1 and hence
lim sup
L→∞
Fvortex
(
Td
L; e2πik/N)
Ld−2
≤β
(
1 −cos 2πk
N
)
P hi
d (SU(N), β) < β
(
1 −cos 2πk
N
)
.
(8)
In particular, for SU(2) (k = 1, 1 −cos π = 2), Theorem 2.1(3) yields the all-coupling
electric-flux decay-rate floor
lim inf
L→∞
ln F SU(2)
elec
(1; Td
L)
Ld−2
≥−2β P hi
d (SU(2), β) > −2β.
(9)
Proof. (1) Rewrite (1) as Ztw(z)/Z0 =
⟨
exp
( β
N
∑
p∈Σ∗Re Tr((z−1)Up)
)⟩
Td
L,β. By Jensen’s inequality
(⟨eX⟩≥e⟨X⟩),
Fvortex(z) ≤−β
N
∑
p∈Σ∗
[(
cos 2πk
N
−1
)
⟨Re Tr Up⟩Td
L,β −sin 2πk
N ⟨Im Tr Up⟩Td
L,β
]
.
Under complex conjugation Ub 7→Ub (which preserves SU(N), Haar measure, and the pure Wilson
action since Re Tr(Up) = Re Tr(Up)), Im Tr(Up) flips sign, so ⟨Im Tr Up⟩Td
L,β = 0.
Translation
invariance along Td−2
L⊥equates
1
N ⟨Re Tr Up⟩= P (1,2)
Td
L
(SU(N), β) ≤1 across all p ∈Σ∗, proving (6).
(2) On isotropic tori Td
L (L1 = · · · = Ld = L), coordinate permutation symmetry gives
P (1,2)
Td
L
(SU(N), β) = PTd
L(SU(N), β) = ∂βfTd
L(SU(N), β). Since β 7→fTd
L(SU(N), β) is convex with
derivative PTd
L(SU(N), β), for any β2 > β we have PTd
L(SU(N), β) ≤(fTd
L(β2) −fTd
L(β))/(β2 −
β).
Taking lim supL→∞and applying Lemma 3.1(1)–(3) yields lim supL→∞PTd
L(SU(N), β) ≤
P hi
d (SU(N), β).
Strict inequality P hi
d
< 1 holds because fhi
d (β2) < β2 for all β2 > 0 (since
c0(SU(N), α) =
∫
e
α
N Re Tr UdU < eα) while flo
d (β) > 0, so choosing β2 large gives (fhi
d (β2) −
flo
d (β))/(β2 −β) < 1 (since fhi
d (β2) = β2 −N2−1
d
ln β2 + O(1)). Combining with (6) proves (8), and
applying F SU(2)
elec
(1) > 2e−Fvortex(−1) from (3) yields (9).
□


’T HOOFT CENTER-VORTEX BOUNDS AND CONSTRUCTIVE ELECTRIC-FLUX AREA LAWS
7
4. Four-Line Ginibre Vortex Domination and Weighted-Kraft Electric-Flux Area
Law Uniformly in βA ∈R
We now prove exponential area-law decay of F SU(2)
vortex(−1; βF , βA) and a strictly positive
’t Hooft electric-flux string tension σSU(2)
elec
(βF , βA) > 0 uniformly across all adjoint couplings
βA ∈(−∞, +∞) in d ≥3 dimensions.
Let ZZ2
0 (β) :=
∫
{±1}|E| eβ ∑
p σpdσ and ZZ2
tw(−1; β) :=
∫
{±1}|E| eβ ∑
p γpσpdσ denote the untwisted and twisted Z2 lattice gauge partition functions on Td
L,
where dσ is uniform measure on {−1, +1}|E|, σp := ∏
b∈∂p σb, and γp := −1 for p ∈Σ∗and +1 for
p /∈Σ∗.
For each dimension d ≥3, let ρd ∈(0, 1) denote the unique positive root of the odd-subset
branching polynomial
Qd(ρ) :=
2d−3
∑
k=1
k odd
(2d −3
k
)
ρk+1 = ρ
2
[
(1 + ρ)2d−3 −(1 −ρ)2d−3]
= 1,
(10)
and set ud := ρ2
d ∈(0, 1) and Bd := ρ−4
d
= u−2
d
> 1. Explicitly:
• For d = 3 (2d −3 = 3): u2
3 + 3u3 −1 = 0, giving the exact closed forms
u3 =
√
13 −3
2
,
B3 = 11 + 3
√
13
2
∈[10.908326, 10.908327],
artanh(1/B3) ≥0.091931.
• For d = 4 (2d −3 = 5): P4(u) := u3 + 10u2 + 5u −1 = 0 (strictly increasing on u > 0 since
P ′
4(u) = 3u2 + 20u + 5 > 0), giving
u4 ∈[0.152671, 0.152672],
B4 = u−2
4
∈[42.902776, 42.902777],
artanh(1/B4) ≥0.023312.
Theorem 4.1 (Four-Line Ginibre Domination and All-βA Constructive Electric-Flux Area Law).
Let d ≥2, L1, . . . , Ld ≥2, and (βF , βA) ∈R2.
(1) (Exact Ginibre Z2 center-vortex domination for all d ≥2 and all βF , βA ∈R)
F SU(2)
vortex(−1; βF , βA) ≤F Z2
vortex(−1; |βF |)
∀d ≥2, ∀βF ∈R, ∀βA ∈R.
(11)
(2) (Prefix-free Weighted-Kraft closed-surface bound for d ≥3) For d ≥3, whenever |βF | ≤
artanh(1/Bd) (so θd := Bd tanh |βF | ≤1), uniformly for all βA ∈R,
1 −e−F SU(2)
vortex(−1;βF ,βA) ≤1 −e−F Z2
vortex(−1;|βF |) ≤2L⊥
(
Bd tanh |βF |
)L1L2.
(12)
(3) (Explicit finite-torus decay and all-βA electric-flux area law for d ≥3) For d ≥3, let
η := 2L⊥(Bd tanh |βF |)L1L2.
Whenever βF̸ = 0, L1 ≥2 is even (or any L1 ≥2 if
βF > 0, βA ≥0), and η < 1,
0 < F SU(2)
vortex(−1; βF , βA) ≤−ln(1 −η),
F SU(2)
elec
(1; βF , βA) ≥ln
(2 −η
η
)
> 0.
(13)
In particular, for every 0 < |βF | < artanh(1/Bd) and every βA ∈(−∞, +∞), the isotropic-
torus electric-flux string tension obeys the strictly positive lower bound
σSU(2)
elec
(βF , βA) := lim inf
L→∞
L even
F SU(2)
elec
(1; Td
L; βF , βA)
L2
≥−ln
(
Bd tanh |βF |
)
> 0.
(14)
Proof. (1) Substitute Ub 7→σbUb (σb ∈{−1, +1}) in (2) and average over uniform σ ∈{−1, +1}|E|.
By Haar invariance and Tradj(σpUp) = Tradj(Up), setting Jp(U) := βF
2 Tr(Up) ∈[−|βF |, |βF |] gives
ZBC
0
=
∫
dU eSadj(U)ZZ2(J(U)),
ZBC
tw (−1) =
∫
dU eSadj(U)Ztw
Z2(J(U)),


8
LLUÍS ERIKSSON
where ZZ2(J) :=
∫
dσ e
∑
p Jpσp and Ztw
Z2(J) :=
∫
dσ e
∑
p γpJpσp.
Fix any U ∈SU(2)|E| and set
β := |βF | ≥|Jp(U)|. Introducing two independent Z2 configurations σ, τ and substituting σb = ηbτb
(so σp = ηpτp) gives
Ztw
Z2(J) ZZ2
0 (β) −ZZ2(J) ZZ2
tw(−1; β)
=
∫
dη
∫
dτ
[
exp
(∑
p
(β + γpJpηp)τp
)
−exp
(∑
p
(γpβ + Jpηp)τp
)]
.
Define Kp(η) := β + γpJpηp ≥0 (non-negative because |Jp| ≤β and γpηp ∈{±1}). Observe that
γpKp(η) = γpβ + γ2
pJpηp = γpβ + Jpηp for every p ∈P! Expanding both exponentials in Taylor
series and integrating over τ yields
∫
dη
∑
(kp)∈Z|P|
≥0

∏
p∈P
Kp(η)kp
kp!



1 −
∏
p∈Σ∗
(−1)kp


∫
dτ
∏
p∈P
τ kp
p
≥0,
because Kp(η) ≥0, 1 −∏
p∈Σ∗(−1)kp ∈{0, 2}, and
∫
dτ ∏
p τ kp
p
∈{0, 1}. Multiplying by eSadj(U) >
0, integrating over U, dividing by ZBC
0
ZZ2
0 (β) > 0, and taking −ln(·) proves (11) (extending
Ginibre’s [4] and Mack–Petkova’s [7] domination to arbitrary signed βF , βA ∈R in four lines).
(2) Write β := |βF | and t := tanh β ∈[0, B−1
d ]. Expanding eβσp = cosh β(1+tσp) and integrating
over σ gives ZZ2
0 (β) = (cosh β)|P| ∑
S: ∂S=0 t|S| and ZZ2
tw(−1; β) = (cosh β)|P| ∑
S: ∂S=0(−1)|S∩Σ∗|t|S|,
summed over all closed mod-2 plaquette surfaces S ⊂P(Td
L) (every link has even degree degS(b) ≡0
(mod 2)). Thus
1 −e−F Z2
vortex(−1;β) =
2 ∑
∂S=0, |S∩Σ∗| odd t|S|
∑
∂S=0 t|S|
.
Every closed S decomposes into link-connected closed components; if |S ∩Σ∗| is odd, at least
one component S∗satisfies ∂S∗= 0 and |S∗∩Σ∗| odd, leaving a closed complement S′ = S \ S∗.
Dropping disjointness between S∗and S′ (all terms t|S′| > 0) cancels the denominator identically:
1 −e−F Z2
vortex(−1;β) ≤2
∑
S∗conn., ∂S∗=0
|S∗∩Σ∗| odd
t|S∗|.
(15)
We establish two combinatorial properties of every such S∗:
• Minimal area |S∗| ≥L1L2: For each (x1, x2) ∈TL1×TL2, let Σ∗(x1, x2) := {(x1, x2, x⊥; 1, 2) :
x⊥∈Td−2
L⊥}. Summing degS∗(b) ≡0 (mod 2) over all 2-directed links b = (x1 + 1, x2, x⊥; 2)
cancels every (2, ν)-plaquette (ν ≥3) modulo 2 (each contains two links of this set) and
leaves |S∗∩Σ∗(x1, x2)| + |S∗∩Σ∗(x1 + 1, x2)| ≡0 (mod 2).
Identically, summing over
1-directed links (x1, x2 + 1, x⊥; 1) gives |S∗∩Σ∗(x1, x2)| ≡|S∗∩Σ∗(x1, x2 + 1)| (mod 2).
Since |S∗∩Σ∗(0, 0)| is odd, every parallel stack Σ∗(x1, x2) contains at least one plaquette
of S∗, so |S∗| ≥L1L2.
• Weighted-Kraft queue-closure bound: Fix a root plaquette p0 ∈S∗∩Σ∗(|Σ∗| = L⊥choices).
Run the deterministic queue exploration starting from Sdisc = {p0}, unseen-link set, and
FIFO queue Q initialized with the 4 distinct boundary links of p0 (marked seen with parent
pparent(b) := p0). While Q is non-empty, pop the front link b and record the subset Ab :=
(S∗∩P(b)) \ {pparent(b)} of the 2d −3 other plaquettes incident on b (in a fixed canonical
ordering). Because degS∗(b) is even and pparent(b) ∈S∗, |Ab| = degS∗(b) −1 is odd. Add
every q ∈Ab \ Sdisc to Sdisc and push each of its unseen boundary links to Q with parent q.
Because S∗is link-connected, every link b ∈E(S∗) is pushed and popped exactly once, and
the algorithm halts precisely when Q empties; thus the transcript π(S∗) = (Ab1, . . . , Abm)


’T HOOFT CENTER-VORTEX BOUNDS AND CONSTRUCTIVE ELECTRIC-FLUX AREA LAWS
9
uniquely encodes S∗and forms a prefix-free code L on the infinite tree whose outgoing
edges at every node are labeled by odd subsets A ⊆{1, . . . , 2d −3}. Assigning edge weight
w(A) := ρ|A|+1
d
> 0, equation (10) ensures ∑
|A| odd w(A) = 1 at every node, so the cylinder-
set Kraft inequality gives ∑
π∈L W(π) ≤1, where
W(π(S∗)) =
∏
b∈E(S∗)
ρ
degS∗(b)
d
= ρ
∑
b∈E(S∗) degS∗(b)
d
= ρ4|S∗|
d
= B−|S∗|
d
(using ∑
b degS∗(b) = 4|S∗|, exact since Lµ ≥2 gives 4 distinct links per plaquette).
Because Bdt ≤1 and |S∗| ≥L1L2,
∑
S∗∋p0 conn., ∂S∗=0
|S∗|≥L1L2
t|S∗| =
∑
S∗∋p0 conn., ∂S∗=0
|S∗|≥L1L2
W(π(S∗)) (Bdt)|S∗| ≤(Bdt)L1L2 ∑
π∈L
W(π) ≤(Bdt)L1L2.
Summing over all L⊥choices of p0 ∈Σ∗and combining with (11) and (15) yields (12).
(3) When η < 1, (12) gives e−F SU(2)
vortex(−1) ≥1 −η > 0, hence F SU(2)
vortex(−1) ≤−ln(1 −η). By
Theorem 2.1(2)–(3), for even L1 ≥2 and βF̸ = 0, e−F SU(2)
elec
(1) = (1−e−Fvortex)/(1+e−Fvortex) ≤η/(2−
η), proving (13). Taking −ln(·)/L2 on Td
L (L⊥= Ld−2) as even L →∞gives lim inf L−2F SU(2)
elec
(1) ≥
−ln(Bd tanh |βF |) > 0, proving (14).
□
5. Exact 2D SU(N) Torus Center-Vortex and Electric-Flux Identities
In d = 2 dimensions on the periodic torus T2
L1,L2 of area A = L1L2 (L1, L2 ≥2), the Migdal–
Rusakov character expansion [9, 11] evaluates Ztw(z) and Zelec(e) in exact closed form, providing
an all-coupling benchmark against which Theorems 2.1, 3.2, and 4.1 can be tested directly.
Theorem 5.1 (Exact 2D SU(N) Torus Identities and σ2D
elec = σ2D
1/2). For every N ≥2, β > 0, and
2D torus T2
L1,L2 of area A = L1L2 ≥4:
(1) For every center element z = ζIN ∈Z(SU(N)) (ζ := e2πik/N ∈C) and electric flux
e ∈{0, . . . , N −1}, letting |λ| ∈{0, . . . , N −1} denote the N-ality of λ ∈
\
SU(N) (so
χλ(z) = dλζ|λ|),
Z2D
tw (z; A) =
∑
λ∈\
SU(N)
ζ|λ| cλ(β)A,
Z2D
elec(e; A) =
∑
λ∈\
SU(N)
|λ|≡e
(mod N)
cλ(β)A.
(16)
(2) For SU(2) (cj(β) = 2
βI2j+1(β), j ∈1
2Z≥0), modified Bessel functions obey the strict mono-
tonicity I0(β) > I1(β) > I2(β) > · · · > 0 for every β > 0. Consequently, the exact 2D
’t Hooft electric-flux string tension equals the fundamental Wilson string tension at every
coupling β > 0:
σ2D
elec(SU(2), β) := lim
A→∞
F 2D
elec(1; A)
A
= −ln I2(β)
I1(β) = σ2D
1/2(SU(2), β) > 0,
(17)
and for every finite A ≥4, 0 < F 2D
vortex(−1; A) < min
(
2 artanh((tanh β)A), 2βPT2(β; A)
)
.
Proof. (1) Expanding each plaquette weight w(Up) = ∑
λ dλcλ(β)χλ(Up) (with the single twisted
plaquette p∗∈Σ∗contributing χλ(zUp∗) = ζ|λ|χλ(Up∗)) and noting that on the oriented torus
each of the 2A links is traversed once in each direction by its two adjacent plaquettes, integrating
linkwise via Peter–Weyl orthogonality
∫
SU(N)
D(λ)
ab (U) D(µ)
cd (U) dU =
∫
SU(N)
D(λ)
ab (U) D(µ)
dc (U −1) dU = 1
dλ
δλµ δac δbd


10
LLUÍS ERIKSSON
yields the torus (g = 1, Euler characteristic 2 −2g = 0, prefactor d0
λ = 1) expansion Z2D
tw (z; A) =
∑
λ ζ|λ|cλ(β)A, and discrete Fourier transform gives Z2D
elec(e; A).
(2) For any integer n ≥0 and β > 0, integration by parts in the Poisson integral In(β) =
(β/2)n
√π Γ(n+ 1
2 )
∫1
−1 eβt(1 −t2)n−1/2dt yields In+1(β) =
(β/2)n
√π Γ(n+ 1
2 )
∫1
−1 t eβt(1 −t2)n−1/2dt, whence
In(β) −In+1(β) =
(β/2)n
√π Γ(n + 1
2)
∫1
−1
(1 −t) eβt(1 −t2)n−1/2 dt > 0.
Hence c0(β) > c1/2(β) > c1(β) > c3/2(β) > · · · > 0, so Z2D
elec(0; A) = c0(β)A(1 + o(1)) and
Z2D
elec(1; A) = c1/2(β)A(1 + o(1)) as A →∞, proving (17).
For finite A ≥4, Theorems 3.2(1)
and 4.1(1) (valid for all d ≥2) together with the exact 2D Z2 identity ZZ2,2D
tw
(−1; β, A)/ZZ2,2D
0
(β, A) =
(1 −(tanh β)A)/(1 + (tanh β)A) give the non-strict inequalities; both inequalities are strict because
Tr(Up∗) is non-constant on SU(2) (strict convexity in Jensen’s inequality) and the kp ≡1 closed-
torus term in the Ginibre expansion contributes strictly positive excess whenever |Jp(U)| < β on
an open set of U.
□
6. Certified 140-Digit Benchmarks and Zero-Axiom Lean 4 Audit
Tables 1–3 and Figure 1 report 24 rigorously certified benchmarks computed by certify_thooft_
vortices.py at 140-digit mpmath.iv precision with zero black-box special functions, zero numerical
quadrature (modified Bessel functions via truncated Maclaurin series + geometric tail bounds;
SU(N) Z1(SU(N), h) via the Bars–Green / Brower–Rossi–Tan Weyl–Toeplitz Bessel determinant [1,
3] with Hadamard sector tails), and direct mp.floor/mp.ceil outward integer rounding at scale
1012 (zero 64-bit IEEE-754 intermediate rounding).
(a) All-βA Tension LB (3D/4D SU(2))
0
0.02
0.04
0.06
0.08
0.10
0
0.5
1.0
1.5
2.0
2.5
3D (βc ≥0.0919)
4D (βc ≥0.0233)
Fundamental coupling |βF | (∀βA ∈R)
Tension LB σelec
(b) 2D SU(2) (A = 4): Exact vs. Ceilings
0
1
2
3
4
5
6
7
0
3
6
9
12
Z2 Ginibre (Thm 4.1)
Jensen 2βP2D
Exact F 2D
vortex
Wilson coupling β
Vortex energy Fvortex
Figure 1. Certified 140-digit non-perturbative bounds from Tables 1 and 3.
(a) Uniform-in-βA electric-flux string-tension lower bounds σSU(2)
elec
(βF , βA)
≥
−ln(Bd tanh |βF |) > 0 in 3D and 4D up to 94% of βc(d) = artanh(1/Bd) (Theo-
rem 4.1). (b) Exact 2D SU(2) torus vortex free energy (A = 4, Theorem 5.1) strictly
dominated across all couplings by both the non-Abelian Jensen ceiling 2βP2D (The-
orem 3.2) and the Z2 Ginibre bound (Theorem 4.1).
Remark 6.1 (Scope of Mechanical Verification in Zero-Axiom Lean 4.36.0). The standalone zero-
import Lean 4.36.0 file ThooftVorticesCerts.lean (src/lean/) compiles cleanly under lean
-DwarningAsError=true with exit code 0 and 0 axioms (not even propext, Quot.sound, or
Classical.choice), proving five theorems: kraft_constants_certified (verifying the exact
scaled polynomial root brackets (2B3 −11)2 = 117 for d = 3 and the Bolzano sign change of
P4(u) = u3 + 10u2 + 5u −1 plus u2
4B4 = 1 for d = 4), table1_all_betaA_strips_certified
(0 < θhi
d
< 1, σlo
elec > 0, even L0 ≥2, η(L0) < 1, F hi
vortex ≥η, F lo
elec > 0 across all 8


’T HOOFT CENTER-VORTEX BOUNDS AND CONSTRUCTIVE ELECTRIC-FLUX AREA LAWS
11
Table 1. Eight 140-digit certified all-βA electric-flux area-law and finite-torus
vortex-decay strips in 3D and 4D SU(2) Bhanot–Creutz lattice Yang–Mills theory
(Theorem 4.1; B3 ∈[10.908326, 10.908327], B4 ∈[42.902776, 42.902777]). Upper
bounds (θhi
d , F hi
vortex) are rounded strictly upward; lower bounds (σlo
elec, F lo
elec) strictly
downward; L0 is the minimal even torus length satisfying η(L0) = 2Ld−2
0
θL2
0
d
< 1.
d
|βF |
θhi
d (UB)
σlo
elec (∀βA ∈R)
L0
Fvortex(Td
L0) (UB)
Felec(Td
L0) (LB)
3
0.010
0.109080
2.215677
2
0.000567
8.169277
3
0.030
0.327152
1.117331
2
0.046904
3.753001
3
0.060
0.653716
0.425083
2
1.311153
0.552669
3
0.085
0.924982
0.077981
6
1.288729
0.565873
4
0.005
0.214513
1.539389
2
0.017085
4.762756
4
0.010
0.429014
0.846266
2
0.316086
1.853167
4
0.015
0.643494
0.440843
4
0.028050
4.266980
4
0.022
0.943709
0.057937
10
0.939821
0.825246
Table 2. Ten 140-digit all-coupling non-Abelian plaquette-weighted Jensen center-
vortex ceilings in 3D and 4D SU(2), SU(3), SU(4) Wilson theory (Theorem 3.2, funda-
mental twist z = e2πi/N). Trial field h∗indicates the axial-gauge Gibbs–Bogoliubov
lower bound when it beats the ladder bound 2
d ln c0(β); β∗
2 is the certified secant
anchor; Ceilhi := β(1 −cos 2π
N )P hi
d strictly improves the trivial ceiling β(1 −cos 2π
N ).
For SU(2), F ref
elec := −ln tanh(βP hi
d ) gives the unit-transverse dual floor while −Ceilhi
bounds lim inf L−(d−2) ln Felec(1; Td
L) in (9).
d
G
β
h∗
β∗
2
P hi
d (UB)
Ceilhi (UB)
Trivial
F ref
elec (LB)
3
SU(2)
1.0
—
1.978
0.564365
1.128729
2.0
0.670977
3
SU(2)
2.5
—
8.598
0.886151
4.430752
5.0
0.023812
3
SU(2)
6.0
10.3768
33.600
0.970866
11.650387
12.0
0.000017
4
SU(2)
1.0
—
2.484
0.717709
1.435418
2.0
0.485339
4
SU(2)
2.5
5.3910
14.000
0.950682
4.753410
5.0
0.017244
4
SU(2)
6.0
13.3611
33.600
0.982164
11.785963
12.0
0.000015
4
SU(3)
3.0
—
6.988
0.721259
3.245664
4.5
—
4
SU(3)
8.0
12.3333
44.800
0.959968
11.519606
12.0
—
4
SU(4)
6.0
—
14.009
0.735861
4.415165
6.0
—
4
SU(4)
14.0
14.9028
78.400
0.956461
13.390447
14.0
—
Table
3. Six 140-digit exact 2D SU(2) torus finite-area center-vortex and
electric-flux benchmarks (Theorem 5.1), verifying strict domination F 2D
vortex
<
min(F Z2,2D
vortex, 2βP2D)
and
rapid
convergence
of
F 2D
elec(1; A)/A
to
σ2D
1/2(β)
=
−ln(I2(β)/I1(β)) (exact self-duality residual | tanh(Fvortex/2) −e−Felec| < 10−120
on every row).
β
A
F 2D
vortex (LB)
F Z2,2D
vortex (UB)
2βP2D (UB)
F 2D
elec/A (LB)
σ2D
1/2 (LB)
1.0
4
0.006656
0.700123
0.486522
1.426310
1.426309
1.0
16
2.45 × 10−10
0.025624
0.480388
1.426309
1.426309
2.5
4
0.132396
3.613933
2.621433
0.679140
0.678859
2.5
16
3.83 × 10−5
2.231260
2.536001
0.678859
0.678859
6.0
4
0.674016
10.613706
9.364707
0.281133
0.270856
6.0
16
0.026239
9.227412
9.160245
0.270857
0.270856


12
LLUÍS ERIKSSON
strips), table2_all_coupling_jensen_certified (0 < P hi
d
< 1, exact 1-ulp arithmetic con-
sistency of β(1 −cos 2π
N )P hi
d
< β(1 −cos 2π
N ), and F ref
elec > 0 for SU(2) across all 10 rows),
table3_2d_exact_identities_certified (0 < F 2D
vortex < min(F Z2,2D
vortex, 2βP2D) across all 6 rows),
and all_24_benchmarks_passed. All transcendental interval arithmetic is performed at 140-digit
precision in certify_thooft_vortices.py and independently cross-checked at 50-digit precision
alongside exact Lean and LaTeX table parity in test_thooft_vortices.py (4/4 tests passing).
7. Discussion
The four theorems above organize the non-perturbative structure of ’t Hooft center vortices and
electric flux in lattice Yang–Mills theory using purely elementary, cluster-expansion-free methods:
transfer-matrix commutativity establishes exact electric-flux positivity and SU(2) self-duality across
all βA ∈R (even L1), charge conjugation plus the d-way axial-gauge Hölder envelope bounds
Fvortex strictly below the trivial coupling ceiling for general SU(N) at all β > 0, and four-line
Ginibre domination coupled to the prefix-free Weighted-Kraft queue-closure inequality certifies
exponential vortex decay and a strictly positive electric-flux string tension uniformly in βA ∈R up
to |βF | < artanh(1/Bd) (B3 ≈10.9083, B4 ≈42.9028). Extending the Ginibre center-domination
step to SU(N) (N ≥3) via ZN clock-model comparisons and combining multi-plaquette blocking
with Weighted-Kraft surface counting to enlarge βc(d) are natural directions for further work.
References
1. I. Bars and F. Green, Complete integration of U(N) lattice gauge theory in a large-N limit, Physical Review D
20 (1979), no. 12, 3311–3330.
2. G. Bhanot and M. Creutz, Variant actions and phase structure in lattice gauge theory, Physical Review D 24
(1981), no. 12, 3212–3217.
3. R. C. Brower, P. Rossi, and C.-I. Tan, The external field problem for QCD, Nuclear Physics B 190 (1981), no. 4,
699–718.
4. J. Ginibre, General formulation of Griﬀiths’ inequalities, Communications in Mathematical Physics 16 (1970),
no. 4, 310–328.
5. J. Greensite, The confinement problem in lattice gauge theory, Progress in Particle and Nuclear Physics 51 (2003),
no. 1, 1–83.
6. T. G. Kovács and E. T. Tomboulis, Computation of the vortex free energy in SU(2) gauge theory, Physical Review
Letters 85 (2000), no. 4, 704–707.
7. G. Mack and V. B. Petkova, Comparison of lattice gauge theories with gauge groups Z2 and SU(2), Annals of
Physics 123 (1979), no. 2, 442–467.
8.
, Suﬀicient condition for confinement of static quarks by a vortex condensation mechanism, Annals of
Physics 125 (1980), no. 1, 117–134.
9. A. A. Migdal, Recursion equations in gauge field theories, Soviet Physics JETP 42 (1975), no. 3, 413–418.
10. K. Osterwalder and E. Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2, 440–471.
11. B. Ye. Rusakov, Loop averages and partition functions in U(N) gauge theory on two-dimensional manifolds,
Modern Physics Letters A 5 (1990), no. 9, 693–703.
12. E. Seiler, Gauge theories as a problem of constructive quantum field theory and statistical mechanics, Lecture
Notes in Physics, vol. 159, Springer, Berlin, 1982.
13. G. ’t Hooft, On the phase transition towards permanent quark confinement, Nuclear Physics B 138 (1978), no. 1,
1–25.
14.
, A property of electric and magnetic flux in non-Abelian gauge theories, Nuclear Physics B 153 (1979),
141–160.
15. E. T. Tomboulis and L. G. Yaffe, Finite temperature SU(2) lattice gauge theory, Communications in Mathematical
Physics 100 (1985), no. 3, 313–341.
16. K. G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
URL: https://airr.science/papers/ARR-2026-50TWRE67AJ9H78SM/
