# Exact Non-Perturbative Bounds for Finite-Temperature SU(N) Lattice Yang-Mills Theory: Polyakov-Loop Effective Actions, Dobrushin Confinement, and Anisotropic Bakry-Emery Controls

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-7GQC2S7HEJ8BEV94` (v1)  
**Canonical PDF SHA-256:** `f2ec0b971ce92a34964f048fc6b70d6bf3e9d603ef900ea4f420f7c0d6bf3075`

---

EXACT NON-PERTURBATIVE BOUNDS FOR FINITE-TEMPERATURE
SU(N) LATTICE YANG–MILLS THEORY: POLYAKOV-LOOP EFFECTIVE
ACTIONS, DOBRUSHIN CONFINEMENT, AND ANISOTROPIC
BAKRY–ÉMERY CONTROLS
LLUÍS ERIKSSON
Abstract. We establish four cluster-expansion-free, rigorous non-perturbative theorems for ﬁnite-
temperature SU(N) lattice Yang–Mills theory on periodic thermal tori ΛNτ ,L = TNτ × Td−1
L
(Nτ ≥2, L ≥2, d ∈{2, 3, 4}, N ≥2) with anisotropic temporal and spatial Wilson couplings
(βt, βs). First, at βs = 0 (exact temporal-plaquette gauge theory), we prove the exact Svetitsky–
Yaﬀe reduction for SU(2) to a (d −1)-dimensional Polyakov-loop spin model with pair Boltzmann
weight Weﬀ(Px, Py; βt, Nτ) = P
j∈1
2 Z≥0(I2j+1(βt)/I1(βt))Nτ χj(Px)χj(Py) and derive the exact
closed-form (1+1)D ﬁnite-temperature Polyakov-loop correlator ⟨L(0)L(r)⟩= 1
4(I2(βt)/I1(βt))Nτ r
and electric screening mass m2D
el
= Nτ ln(I1(βt)/I2(βt)). Second, using a sharp total-variation os-
cillation lemma for tilted probability measures (dTV(νR, ν) ≤(
√
b −√a)/(
√
b + √a) for R ∈[a, b]),
we prove that the exact Dobrushin interdependence coeﬃcient on Zd−1 (and Td−1
L
, L ≥3) satisﬁes
Cx,y ≤η(βt, Nτ) := P∞
k=1(k+1)2(Ik+1(βt)/I1(βt))Nτ (with Cx,y ≤2η/(1+η2) on Td−1
2
, preserving
the same row-sum contraction). Whenever αDob(d, βt, Nτ) := 2(d −1)η(βt, Nτ) < 1, Dobrushin’s
uniqueness theorem guarantees a unique Z2-center-symmetric conﬁned inﬁnite-volume Gibbs mea-
sure on Zd−1 and exponential decay of Polyakov-loop correlations with explicit screening mass
mconf ≥ln(1/αDob) > 0, certifying conﬁnement up to βt = 4.18147 in 4D (Nτ = 8) and βt = 4.72831
in 3D (Nτ = 8).
Third, at βs = 0 across all βt ≥0 and ﬁnite L ≥2, positive-semideﬁnite
transfer-matrix monotonicity yields exact dimensional monotonicity of the interaction pressure ex-
cess ∆pd,L(βt, Nτ) ≥∆pd−1,L(βt, Nτ) ≥· · · ≥∆p2,L(βt, Nτ) ≥0, complemented for η < 1 by the
explicit strong-coupling sandwich (d −1) ln(1 −η)/Nτ ≤∆pd,L(βt, Nτ) ≤(d −1) ln(1 + η)/Nτ.
Fourth, for the full anisotropic 4D SU(N) theory with couplings βt = γtN 2 ≥0 and βs = γsN 2 ≥0
satisfying κaniso(4, γt, γs) := 1
2 −max(24γt, 8γt + 16γs) > 0 across all N ≥2, Bakry–Émery cur-
vature yields spatial-volume-uniform O(1/N 2) Polyakov-loop variance bounds N 2 Var(Re L(x)) ≤
Nτ/κaniso and sub-Gaussian Herbst concentration P(| Re L(x)| ≥δ) ≤2 exp(−κaniso
2Nτ N 2δ2). All 25
quantitative benchmarks are certiﬁed in 140-digit outward-rounded interval arithmetic (zero black-
box special functions, zero quadrature), cross-checked via direct 64 × 64 Gauss–Legendre SU(2)
ladder integration and ﬁnite-diﬀerence gradient tests, and their integer-scaled (1012) inequalities
are mechanically veriﬁed in a standalone zero-import, zero-axiom Lean 4.36.0 kernel.
1. Introduction
Finite-temperature SU(N) Yang–Mills theory on a thermal torus ΛNτ,L
=
TNτ × Td−1
L
(T
=
(aNτ)−1) exhibits a fundamental competition between ZN-center-symmetric conﬁne-
ment at low temperature (small βt or large Nτ) and spontaneous center-symmetry breaking
into a deconﬁned quark–gluon plasma at high temperature, probed by the Polyakov loop
L(x) =
1
N Tr QNτ−1
t=0
U(t,x),0 [8, 10, 11, 3, 12, 7].
While classical proofs of the conﬁned phase
typically rely on intricate polymer cluster expansions [3], integrating out the spatial links in the
strong-spatial-coupling limit βs = 0 reduces the d-dimensional gauge theory exactly to a (d −1)-
dimensional Svetitsky–Yaﬀe eﬀective spin model [11] amenable to direct functional-analytic and
Dobrushin uniqueness methods [5, 9, 6].
Date: November 29, 2026.
1


2
LLUÍS ERIKSSON
In this paper we establish four cluster-expansion-free, rigorous non-perturbative theorems for
ﬁnite-temperature SU(N) lattice Yang–Mills theory:
(1) Exact Svetitsky–Yaﬀe reduction and (1 + 1)D closed-form solution (Theo-
rem 2.1): At βs = 0 on TNτ × Td−1
L
(Nτ, L ≥2), exact SU(2) character convolution
yields the pair weight Weﬀ(Px, Py; βt, Nτ) and exact (1 + 1)D Polyakov-loop correlator
⟨L(0)L(r)⟩= 1
4(I2(βt)/I1(βt))Nτr with electric screening mass m2D
el = Nτ ln(I1(βt)/I2(βt)).
(2) Cluster-expansion-free Dobrushin conﬁnement in (2 + 1)D and (3 + 1)D (The-
orem 3.2): Using a sharp total-variation oscillation bound for tilted probability mea-
sures (Lemma 3.1), we prove Cx,y ≤η(βt, Nτ) on Zd−1 (and Td−1
L
for L ≥3, with
Cx,y ≤2η/(1 + η2) for L = 2), establishing a unique center-symmetric inﬁnite-volume
Gibbs measure on Zd−1 and exponential decay |⟨L(0)L(x)⟩µ∞| ≤2α∥x∥1
Dob /(1 −αDob) when-
ever αDob = 2(d −1)η(βt, Nτ) < 1—certifying rigorous conﬁnement up to βt = 4.18147 in
4D (Nτ = 8) and βt = 4.72831 in 3D (Nτ = 8).
(3) All-βt transfer-matrix monotonicity and pressure enclosures at βs = 0 (The-
orem 4.1): For every βt ≥0, Nτ ≥2, and ﬁnite L ≥2, transfer-matrix positivity
yields exact dimensional monotonicity of the interaction pressure excess ∆pd,L(βt, Nτ) ≥
∆pd−1,L(βt, Nτ) ≥· · · ≥∆p2,L(βt, Nτ) ≥0, complemented by explicit interaction pressure
sandwiches (d −1) ln(1 −η)/Nτ ≤∆pd,L(βt, Nτ) ≤(d −1) ln(1 + η)/Nτ whenever η < 1.
(4) Full anisotropic 4D SU(N) Bakry–Émery Polyakov-loop bounds (Theorem 4.2):
For couplings βt = γtN2 ≥0 and βs = γsN2 ≥0 satisfying κaniso(4, γt, γs) =
1
2 −
max(24γt, 8γt + 16γs) > 0 across all N ≥2, Bakry–Émery curvature yields spatial-volume-
uniform O(1/N2) Polyakov-loop variance bounds and sub-Gaussian Herbst concentration [1,
2].
All 25 benchmarks across Tables 1–3 are certiﬁed in 140-digit outward-rounded interval arith-
metic (mpmath.iv, mp.mp.dps = 140, mp.iv.dps = 140, zero black-box special functions, zero
quadrature), cross-checked via direct 64 × 64 Gauss–Legendre SU(2) ladder integration and ﬁnite-
diﬀerence tests, and their integer-scaled (1012) inequalities are mechanically veriﬁed in a standalone
zero-import, zero-axiom Lean 4.36.0 kernel (FiniteTempPolyakovCerts.lean) [4].
2. Exact Svetitsky–Yaffe Reduction and (1 + 1)D Finite-Temperature Solution
Let ΛNτ,L := TNτ ×Td−1
L
(Nτ ≥2, L ≥2, d ∈{2, 3, 4}) carry link gauge variables U(t,x),µ ∈SU(N)
(µ ∈{0, 1, . . . , d −1}), with temporal plaquettes Pt (in the (0, j)-planes, 1 ≤j ≤d −1) and spatial
plaquettes Ps (in the (j, k)-planes, 1 ≤j < k ≤d −1). The anisotropic Wilson gauge partition
function [13] is
ZΛNτ ,L(βt, βs) :=
Z
SU(N)|E| exp

−βt
X
p∈Pt
Ep(U) −βs
X
p∈Ps
Ep(U)

dU,
(1)
where Ep(U) := 1−1
N Re Tr(Up). At each spatial site x ∈Td−1
L
, deﬁne the Polyakov-loop holonomy
and trace
Px :=
Nτ−1
Y
t=0
U(t,x),0 ∈SU(N),
L(x) := 1
N Tr(Px).
(2)
Multiplying every temporal link on a single time slice t = 0 by a central element z ∈ZN ⊂
Z(SU(N)) leaves every plaquette Up and Haar measure dU invariant while transforming L(x) 7→
zL(x), so ⟨L(x)⟩= 0 identically on every ﬁnite ΛNτ,L.
Theorem 2.1 (Exact Svetitsky–Yaﬀe reduction at βs = 0 and (1 + 1)D closed-form solution). Let
N = 2, βs = 0, βt > 0, Nτ ≥2, and L ≥2, with c0(βt; 2) := 2I1(βt)/βt and orthonormal SU(2)
characters χj(U) = sin((2j + 1)θ)/ sin θ (j ∈1
2Z≥0, dj = 2j + 1).


EXACT NON-PERTURBATIVE BOUNDS FOR FINITE-TEMPERATURE SU(N) YANG–MILLS
3
(1) Exact (d −1)-dimensional eﬀective Polyakov-loop partition function: Integrating
out all Nτ(d −1)Ld−1 spatial links yields
ZΛNτ ,L(βt, 0) =
 e−βtc0(βt; 2)
Nτ(d−1)Ld−1 Z
SU(2)Ld−1
Y
⟨x,y⟩
Weﬀ(Px, Py; βt, Nτ)
Y
x
dPx,
(3)
where the product runs over all (d −1)Ld−1 nearest-neighbor spatial bonds of Td−1
L
and the
strictly positive pair Boltzmann weight is
Weﬀ(Px, Py; βt, Nτ) =
X
j∈1
2 Z≥0
 λj(βt)
Nτ χj(Px) χj(Py),
λj(βt) := I2j+1(βt)
I1(βt)
∈(0, 1].
(4)
(2) Exact (1 + 1)D (d = 2) Polyakov-loop correlator and electric screening mass: On
TNτ × TL, taking the spatial thermodynamic limit L →∞at ﬁxed separation r ≥1 yields
lim
L→∞⟨L(0)L(r)⟩d=2 = 1
4
I2(βt)
I1(βt)
Nτr
,
m2D
el (βt, Nτ) := −lim
r→∞
1
r ln⟨L(0)L(r)⟩d=2 = Nτ ln
I1(βt)
I2(βt)

.
(5)
Proof. For part (1), ﬁx a spatial bond ⟨x, y⟩and its temporal ladder of Nτ plaquettes Upt =
U(t,x),0Vt+1U†
(t,y),0V †
t (t = 0, . . . , Nτ −1, VNτ ≡V0). Because βs = 0, the spatial links {Vt}Nτ−1
t=0
be-
long exclusively to this ladder and decouple across distinct spatial bonds. Expanding each temporal
plaquette weight in orthonormal SU(2) characters gives
eβt 1
2 Tr Upt =
X
jt∈1
2 Z≥0
˜cjt(βt) χjt(Upt),
˜cj(βt) =
Z
SU(2)
eβt cos θχj(θ) dU = 2dj
βt
I2j+1(βt).
Integrating sequentially over the Nτ −1 interior rungs V1, . . . , VNτ−1 using
R χj(AV )χj′(V †B) dV =
δj,j′
dj χj(AB) forces j0 = · · · = jNτ−1 = j and produces d−(Nτ−1)
j
χj(PxV0P †
yV †
0 ). Finally, integrating
over V0 via
R χj(PxV0P †
yV †
0 ) dV0 =
1
dj χj(Px)χj(Py) (and χj is real on SU(2)) yields a total factor
˜cj(βt)Nτ /dNτ
j
= c0(βt; 2)Nτ (I2j+1(βt)/I1(βt))Nτ , where all Nτ factors of dj cancel identically! Fi-
nally, changing variables on each temporal column to Px (integrating out the Nτ −1 redundant
temporal links per column by Haar invariance) gives (3)–(4); strict positivity Weﬀ> 0 follows
directly from its integral representation as a Haar average of strictly positive exponentials.
For part (2), in d = 2 the spatial lattice is a 1D ring TL.
By character orthogonality
R χj(P)χj′(P) dP
= δj,j′, the ring partition function is Zring =
P
j λj(βt)NτL, while since
L(x) = 1
2χ1/2(Px),
⟨L(0)L(r)⟩TL = 1
4
P
j λNτr
j
P
j′ λNτ(L−r)
j′
R χ1/2χjχj′ ·
R χ1/2χjχj′
P
j λNτL
j
.
Because λ0 = 1 > λ1/2 = I2/I1 > λ1 > · · · > 0, as L →∞only j′ = 0 survives in the (L −r) leg
(forcing j = 1/2 by
R χ1/2χjχ0 = δj,1/2), yielding (5).
□
3. Cluster-Expansion-Free Dobrushin Confinement in (2 + 1)D and (3 + 1)D
We ﬁrst prove the elementary sharp total-variation oscillation lemma for tilted probability mea-
sures that drives our Dobrushin uniqueness bound.
Lemma 3.1 (Sharp total-variation oscillation bound). Let ν be a probability measure on a mea-
surable space Ω, and let R : Ω→[a, b] be a measurable function with 0 < a ≤b. Deﬁne the tilted


4
LLUÍS ERIKSSON
probability measure dνR := (
R R dν)−1R dν. Then
dTV(νR, ν) := 1
2
Z
Ω

R
R R dν −1
 dν ≤
√
b −√a
√
b + √a
,
(6)
and equality is attained on the two-point distribution putting mass
√a
√a+
√
b on b and
√
b
√a+
√
b on a.
Proof. Set ¯R :=
R R dν ∈[a, b]. Using
R (R −¯R) dν = 0, we have dTV(νR, ν) = ¯R−1 R (R −¯R)+ dν.
For every r ∈[a, b], convexity of r 7→(r −¯R)+ implies (r −¯R)+ ≤b−¯R
b−a (r −a) (exact at r = a and
r = b). Integrating against ν gives
dTV(νR, ν) ≤
b −¯R
¯R(b −a)( ¯R −a) =
1
b −a

a + b −¯R −ab
¯R

.
By AM–GM, ¯R + ab
¯R ≥2
√
ab (with equality at ¯R =
√
ab, realized by the stated two-point distribu-
tion), whence
dTV(νR, ν) ≤a + b −2
√
ab
b −a
=
(
√
b −√a)2
(
√
b −√a)(
√
b + √a)
=
√
b −√a
√
b + √a
.
□
Now deﬁne the SU(2) Polyakov-loop bond oscillation and Dobrushin contraction coeﬃcient for
d ∈{3, 4} (spatial coordination number zs := 2(d −1)):
η(βt, Nτ) :=
∞
X
k=1
(k + 1)2
Ik+1(βt)
I1(βt)
Nτ
,
αDob(d, βt, Nτ) := 2(d −1) η(βt, Nτ).
(7)
Theorem 3.2 (Dobrushin conﬁnement, unique center-symmetric phase, and exponential Polyakov
decay). Let d ∈{3, 4}, N = 2, βs = 0, Nτ ≥2, and suppose βt > 0 satisﬁes αDob(d, βt, Nτ) < 1.
Then for the exact eﬀective Polyakov-loop spin system (3)–(4):
(1) On Zd−1 and on every ﬁnite-volume torus Td−1
L
with L ≥3, every nearest-neighbor entry
of Dobrushin’s interdependence matrix satisﬁes Cx,y ≤η(βt, Nτ) (and Cx,y = 0 for non-
adjacent x, y), hence supx
P
y Cx,y ≤αDob(d, βt, Nτ) < 1. On Td−1
2
(L = 2), each adjacent
pair shares two spatial bonds in (3), giving Cx,y ≤
2η
1+η2 , which preserves the strict row-sum
contraction P
y Cx,y ≤(d −1)
2η
1+η2 < 2(d −1)η = αDob < 1 because each site has only d −1
distinct neighbors.
(2) On Zd−1, there exists a unique inﬁnite-volume Gibbs measure µ∞, which is strictly Z2-
center-symmetric (⟨L(x)⟩µ∞= 0, proving absence of deconﬁnement).
(3) On Zd−1, the Polyakov-loop two-point correlation decays exponentially in the ℓ1 spatial
separation: deﬁning mconf(d, βt, Nτ) := −lim sup∥x∥1→∞
1
∥x∥1 ln |⟨L(0)L(x)⟩µ∞|,
⟨L(0)L(x)⟩µ∞
 ≤
2
1 −αDob
 αDob
∥x∥1,
mconf(d, βt, Nτ) ≥ln

1
αDob(d, βt, Nτ)

> 0.
(8)
Proof. Write Weﬀ(P, Q; βt, Nτ) = 1 + ∆(P, Q) where ∆(P, Q) = P∞
k=1 λk/2(βt)Nτ χk/2(P)χk/2(Q).
Since |χk/2(P)| ≤k + 1 for all P ∈SU(2), |∆(P, Q)| ≤η(βt, Nτ) < 1, so Weﬀ(P, Q) ∈[1 −η, 1 + η]
uniformly on SU(2)2. Fix a site x on Zd−1 (or Td−1
L
with L ≥3) and two boundary conﬁgurations
ω, ω′ diﬀering only at a single nearest neighbor y (∥x −y∥1 = 1). Then x and y share exactly one
spatial bond, so the conditional single-site Gibbs measure γx(· | ω′) is the tilt of ν := γx(· | ω) by
the ratio R(Px) := Weﬀ(Px, ω′
y)/Weﬀ(Px, ωy), which satisﬁes
a := 1 −η
1 + η ≤R(Px) ≤1 + η
1 −η =: b
∀Px ∈SU(2).


EXACT NON-PERTURBATIVE BOUNDS FOR FINITE-TEMPERATURE SU(N) YANG–MILLS
5
Applying Lemma 3.1 gives
p
b/a = 1+η
1−η and therefore
Cx,y :=
sup
ω=ω′ oﬀy
dTV
 γx(· | ω′), γx(· | ω)
 ≤
1+η
1−η −1
1+η
1−η + 1 = η(βt, Nτ).
On Td−1
2
(L = 2), x+ˆej ≡x−ˆej (mod 2), so x and y are joined by two distinct bonds in (3); the tilt
ratio is R(Px)2 ∈[a2, b2], and Lemma 3.1 gives Cx,y ≤b−a
b+a =
2η
1+η2 , whence P
y Cx,y ≤(d−1)
2η
1+η2 <
2(d −1)η = αDob < 1, completing part (1). On Zd−1, supx
P
y Cx,y ≤2(d −1)η = αDob < 1, so
Dobrushin’s uniqueness theorem [5, 6] guarantees a unique inﬁnite-volume Gibbs measure µ∞,
which inherits the exact Z2 center symmetry of the speciﬁcation (⟨L(x)⟩µ∞= 0), proving part (2).
Finally, for L(0), L(x) ∈[−1, 1] (oscillation δ(L) = 2), Dobrushin’s covariance decay theorem [9, 6]
yields
⟨L(0)L(x)⟩µ∞
 =
Covµ∞(L(0), L(x))
 ≤1
2δ(L)2
∞
X
n=∥x∥1
(Cn)0,x ≤2
∞
X
n=∥x∥1
αn
Dob =
2 α∥x∥1
Dob
1 −αDob
,
proving (8).
□
4. Pressure Sandwiches, Dimensional Monotonicity, and Anisotropic 4D
Bakry–Émery Bounds
Deﬁne the ﬁnite-volume per-site free-energy density fd,L(βt, Nτ) := (NτLd−1)−1 ln ZΛNτ ,L(βt, 0)
and the interaction pressure excess ∆pd,L(βt, Nτ) := (NτLd−1)−1 ln
R Q
⟨x,y⟩Weﬀ(Px, Py) dP, so that
by (3), fd,L(βt, Nτ) = (d −1)(ln c0(βt; 2) −βt) + ∆pd,L(βt, Nτ) (extending c0(0; 2) = 1, λj(0) = δj,0
by continuity at βt = 0).
Theorem 4.1 (All-βt transfer-matrix monotonicity and pressure sandwiches at βs = 0). Let N = 2,
βs = 0, Nτ ≥2, and L ≥2.
(1) Exact ﬁnite-L dimensional monotonicity: For every βt ≥0 and every d ≥3,
fd,L(βt, Nτ) ≥fd−1,L(βt, Nτ) +
 ln c0(βt; 2) −βt
,
(9)
equivalently ∆pd,L(βt, Nτ) ≥∆pd−1,L(βt, Nτ) ≥· · · ≥∆p2,L(βt, Nτ) ≥0. In particular, the
interaction pressure excess ∆pd,L(βt, Nτ) is non-negative for all βt ≥0 (and strictly positive
for every βt > 0) and all ﬁnite L ≥2.
(2) Certiﬁed strong-coupling interaction pressure sandwich: Whenever η(βt, Nτ) < 1,
for every ﬁnite L ≥2,
d −1
Nτ
ln
 1 −η(βt, Nτ)
 ≤∆pd,L(βt, Nτ) ≤d −1
Nτ
ln
 1 + η(βt, Nτ)
.
(10)
Proof. For part (1), the pair kernel Weﬀ(P, Q; βt, Nτ) = P
j λNτ
j χj(P)χj(Q) deﬁnes a positive-
semideﬁnite trace-class Hilbert–Schmidt operator W ≥0 on L2(SU(2)) whose nonzero eigenvalues
are λNτ
j
> 0 on the orthonormal class functions χj (while non-class functions lie in ker W) and
which satisﬁes W1 = 1 (hence W1/21 = 1). Splitting Td−1
L
into L slices of Td−2
L
, let M be the
strictly positive intra-slice multiplication operator with ⟨1, M1⟩= Zslice, and deﬁne the positive-
semideﬁnite trace-class slice-to-slice transfer operator ˜T := (W⊗Ld−2)1/2M(W⊗Ld−2)1/2 ≥0, whose
trace satisﬁes Tr(˜TL) =
R Q
⟨x,y⟩Weﬀ(Px, Py) dP.
Applying Jensen’s inequality to the spectral
measure of ˜T ≥0 tested on the unit vector 1 (using (W⊗Ld−2)1/21 = 1) gives
Tr(˜TL) ≥⟨1, ˜T1⟩L = ⟨1, M1⟩L = ZL
slice.
Taking (NτLd−1)−1 ln(·) directly gives ∆pd,L(βt, Nτ) ≥∆pd−1,L(βt, Nτ), which is equivalent to (9).
For the base case d = 2, Zring = P
j λj(βt)NτL ≥λNτL
0
= 1 (with strict inequality for βt > 0 since


6
LLUÍS ERIKSSON
λ1/2(βt) > 0), giving ∆p2,L(βt, Nτ) ≥0 (strictly positive for βt > 0). Part (2) follows immediately
from 1 −η ≤Weﬀ(Px, Py) ≤1 + η across all (d −1)Ld−1 spatial bonds.
□
Finally, we lift the βs = 0 and N = 2 restrictions completely in the strong-coupling anisotropic
window using Bakry–Émery curvature [1, 2].
Theorem 4.2 (Full anisotropic 4D SU(N) Bakry–Émery Polyakov-loop variance and concentra-
tion). Let Λ = TNτ × T3
L (Nτ ≥2, L ≥2), N ≥2, and consider the full anisotropic 4D Wilson
measure (1) with βt = γtN2 ≥0 and βs = γsN2 ≥0 satisfying
κaniso(4, γt, γs) := 1
2 −max
 24γt, 8γt + 16γs
 > 0.
(11)
Then uniformly in spatial volume L3 and color rank N ≥2, the Polyakov loop L(x) obeys
N2 Varµ
 Re L(x)
 ≤
Nτ
κaniso(4, γt, γs),
Pµ
Re L(x)
 ≥δ

≤2 exp

−κaniso(4, γt, γs)
2Nτ
N2δ2

(12)
for every δ > 0 (and identically for Im L(x)).
Proof. Set St(U) := P
p∈Pt Ep(U) and Ss(U) := P
p∈Ps Ep(U), and equip SU(N)|E| with the bi-
invariant Hilbert–Schmidt metric ⟨X, Y ⟩HS = P
e∈E Tr(X†
eYe), for which Ric = N
2 I. For any single
plaquette p ∈P and tangent vector X = (Xe)e∈E, Cauchy–Schwarz yields |⟨X, (Hess Ep)X⟩HS| ≤
4
N
P
e∈∂p ∥Xe∥2
HS. In 4D, each temporal link e ∈Et belongs to 6 temporal plaquettes (contributing
≤24γtN∥Xe∥2
HS to Hess(γtN2St+γsN2Ss)), whereas each spatial link e ∈Es belongs to 2 temporal
plaquettes and 4 spatial plaquettes (contributing ≤(8γt + 16γs)N∥Xe∥2
HS). Hence
Ric + Hess
 γtN2St + γsN2Ss
 ≥N κaniso(4, γt, γs) I > 0.
By the Bakry–Émery theorem [1, 2], µ satisﬁes LSI(ρ) with ρ := Nκaniso(4, γt, γs).
For the
mean-zero observable g(U) := Re L(x) =
1
N Re Tr(QNτ−1
t=0
U(t,x),0), varying any one of the
Nτ distinct temporal links U(t,x),0 by Xt ∈su(N) yields |⟨∇tg, Xt⟩HS| =
1
N | Re Tr(YtPx)| ≤
1
N ∥Yt∥HS∥Px∥HS = N−1/2∥Xt∥HS, where Yt ∈su(N) is a unitary conjugate of Xt (so ∥Yt∥HS =
∥Xt∥HS), whence ∥∇g∥2
HS ≤Nτ/N globally on SU(N)|E|.
Applying the Poincaré inequality
Varµ(g) ≤ρ−1 R ∥∇g∥2
HS dµ and Herbst’s sub-Gaussian lemma Pµ(|g| ≥δ) ≤2 exp(−ρδ2/(2∥∇g∥2
HS,∞))
immediately proves (12).
□
5. Certified 140-Digit Benchmarks and Independent Verification
All 25 benchmarks in Tables 1–3 were certiﬁed by certify_finite_temp_polyakov.py in
mpmath.iv at 140-digit precision (mp.mp.dps = 140, mp.iv.dps = 140, zero black-box special
functions, zero quadrature), outward-rounded directly via mp.floor/mp.ceil at scale 1012. Lower
bounds (≥) are conservatively ﬂoored and upper bounds (≤) ceiled at 10−6.
Independent Veriﬁcation and Lean 4.36.0 Benchmark Kernel. Our repository provides
a four-part test suite (test_finite_temp_polyakov.py, 4/4 passing) and a standalone 94-line
Lean 4.36.0 kernel (FiniteTempPolyakovCerts.lean):
• Direct 64 × 64 Gauss–Legendre SU(2) ladder integration: Conﬁrms the exact character
expansion (4) at Nτ = 2 to 10−12 across βt ∈{0.8, 2.0} and θ ∈{0, 0.9, π}.
• Direct gradient and TV-oscillation tests: Veriﬁes ∥∇Re L(x)∥2
HS ≤Nτ/N on SU(2) and
SU(3) (Nτ ∈{2, 4, 6}) by central ﬁnite diﬀerences, and veriﬁes sharpness of Lemma 3.1 to
10−13.
• Independent 80-digit cross-check and parity: All 25 rows in Tables 1–3 are independently
recomputed at 80-digit precision and matched verbatim across JSON, Lean 4.36.0, and
LaTeX.


EXACT NON-PERTURBATIVE BOUNDS FOR FINITE-TEMPERATURE SU(N) YANG–MILLS
7
Table 1. Certiﬁed 140-digit (1 + 1)D electric screening mass m2D
el
(5) (conserva-
tively ﬂoored at 10−6), Dobrushin contraction αDob, rigorous conﬁnement mass lower
bound mconf (8), and strong-coupling interaction pressure sandwich (10) for SU(2)
at βs = 0.
d
Nτ
βt
m2D
el
αDob ≤
mconf ≥
∆pd,L ∈
3
2
1/2
4.179502
0.248712
1.391462
[−0.064195, 0.060322]
3
4
3/2
4.266780
0.226084
1.486851
[−0.029091, 0.027491]
3
4
2
3.346893
0.574682
0.553938
[−0.077550, 0.067122]
3
8
4
3.347828
0.569314
0.563324
[−0.038384, 0.033268]
4
2
1/2
4.179502
0.373068
0.985997
[−0.096293, 0.090483]
4
4
3/2
4.266780
0.339126
1.081386
[−0.043636, 0.041236]
4
4
2
3.346893
0.862023
0.148473
[−0.116325, 0.100683]
4
6
3
3.394609
0.816373
0.202884
[−0.073128, 0.063784]
4
8
4
3.347828
0.853970
0.157859
[−0.057576, 0.049901]
Table 2. Certiﬁed 140-digit SU(2) Dobrushin conﬁnement threshold brackets
[βlo
t , βhi
t ] at βs = 0 (Theorem 3.2): because βt 7→Ik+1(βt)/I1(βt) is strictly increas-
ing on (0, ∞) (by the monotonicity of modiﬁed Bessel ratios βt 7→Iν+1(βt)/Iν(βt)),
αDob(d, βt, Nτ) is strictly increasing in βt, so every βt ≤βlo
t
is provably conﬁned
with a unique center-symmetric Gibbs measure (αDob(βlo
t ) < 1 < αDob(βhi
t )).
d
Nτ
βlo
t (conﬁned)
βhi
t
(witness)
αDob(βlo
t ) ≤
αDob(βhi
t ) ≥
3
2
1.01035
1.01036
0.999987
1.000005
3
4
2.41265
2.41266
0.999992
1.000003
3
6
3.60717
3.60718
0.999995
1.000002
3
8
4.72831
4.72832
0.999995
1.000001
4
2
0.82214
0.82215
0.999987
1.000010
4
4
2.09996
2.09997
0.999989
1.000002
4
6
3.18131
3.18132
0.999995
1.000004
4
8
4.18147
4.18148
0.999997
1.000005
Table 3. Certiﬁed 140-digit full anisotropic 4D SU(N) Bakry–Émery curva-
ture ﬂoor κaniso, spatial-volume-uniform O(1/N2) Polyakov-loop variance bound
N2 Var(Re L), and Herbst concentration rate cP = κaniso/(2Nτ) valid for all N ≥2
(Theorem 4.2).
Nτ
γt
γs
κaniso ≥
N 2 Var(Re L) ≤
cP ≥
2
0
0
0.500000
4.000000
0.125000
4
1/100
1/100
0.260000
15.384616
0.032500
4
1/80
1/200
0.199999
20.000001
0.024999
4
1/60
1/60
0.099999
40.000001
0.012499
6
1/100
1/100
0.260000
23.076924
0.021666
6
1/60
0
0.099999
60.000001
0.008333
8
1/100
1/100
0.260000
30.769231
0.016250
8
1/50
1/50
0.019999
400.000001
0.001249


8
LLUÍS ERIKSSON
Nτ
βDob
t
(d, Nτ)
0
2
4
6
8
0
1.25
2.50
3.75
5.00
3D SU(2) (βs = 0)
4D provably conﬁned
(a) Dobrushin conﬁnement thresholds
βt
mconf lower bound (4D)
0
1
2
3
4
0
1.0
2.0
3.0
4.0
Nτ = 4
Nτ = 8
(b) 4D Polyakov conﬁnement mass ﬂoor
Figure 1. Certiﬁed ﬁnite-temperature SU(2) conﬁnement proﬁles at βs = 0 (The-
orem 3.2).
(a) Certiﬁed Dobrushin conﬁnement thresholds βDob
t
(d, Nτ) growing
nearly linearly with Nτ up to 4.18147 (4D) and 4.72831 (3D) at Nτ = 8. (b) Certi-
ﬁed Polyakov-loop conﬁnement screening mass lower bound mconf ≥ln(1/αDob) in
4D.
• Zero-axiom Lean 4.36.0 benchmark kernel: The ﬁle FiniteTempPolyakovCerts.lean com-
piles cleanly with -DwarningAsError=true, 0 warnings, 0 sorry, and #print axioms re-
porting zero axioms across all ﬁve theorems certifying the 25 integer-scaled (1012) inequali-
ties and coordination/Hessian combinatorics (the analytical proofs are given in Sections 2–
4).
6. Scope and Limitations
(1) Strong-spatial-coupling limit βs = 0 in Theorems 2.1–4.1: The exact Svetitsky–Yaﬀe re-
duction (3)–(4) and resulting high-βt Dobrushin conﬁnement thresholds hold at βs = 0.
Extending the Dobrushin conﬁnement threshold to isotropic coupling βs = βt requires con-
trolling non-local spatial plaquette couplings induced after integrating out spatial links.
(2) Deconﬁned phase and continuum critical temperature: Theorem 3.2 proves conﬁnement
below βDob
t
(d, Nτ), while Theorem 4.2 controls the full anisotropic theory at βs ≥0 on the
Bakry–Émery strong-coupling window max(24γt, 8γt+16γs) < 1/2. Rigorous determination
of the 4D continuum deconﬁnement temperature Tc/√σ remains open.
Data and Code Availability
All veriﬁcation scripts (certify_finite_temp_polyakov.py, generate_lean.py), certiﬁed 140-
digit data (finite_temp_polyakov_certs.json), independent tests (test_finite_temp_polyakov.py),
and the standalone zero-axiom Lean 4.36.0 benchmark kernel (FiniteTempPolyakovCerts.lean)
are archived online at:
https://airr.science/papers/ARR-2026-7GQC2S7HEJ8BEV94/
References
1. Dominique Bakry and Michel Émery, Diﬀusions hypercontractives, Séminaire de Probabilités XIX 1983/84, Lec-
ture Notes in Mathematics, vol. 1123, Springer, 1985, pp. 177–206.
2. Dominique Bakry, Ivan Gentil, and Michel Ledoux, Analysis and geometry of Markov diﬀusion operators,
Grundlehren der mathematischen Wissenschaften, vol. 348, Springer, 2014.
3. Christian Borgs and Erhard Seiler, Lattice Yang–Mills theory at nonzero temperature and the conﬁnement prob-
lem, Communications in Mathematical Physics 91 (1983), no. 3, 329–380.


EXACT NON-PERTURBATIVE BOUNDS FOR FINITE-TEMPERATURE SU(N) YANG–MILLS
9
4. Leonardo de Moura and Sebastian Ullrich, The Lean 4 theorem prover and programming language, Automated
Deduction – CADE 28, Lecture Notes in Computer Science, vol. 12699, Springer, 2021, pp. 625–635.
5. Roland L. Dobrushin, The description of a random ﬁeld by means of conditional probabilities and conditions of
its regularity, Theory of Probability and its Applications 13 (1968), no. 2, 197–224.
6. Hans-Otto Georgii, Gibbs measures and phase transitions, 2nd ed., De Gruyter Studies in Mathematics, vol. 9,
De Gruyter, 2011.
7. Jens Langelage and Owe Philipsen, The deconﬁnement transition of ﬁnite density QCD with heavy quarks from
strong coupling series, Journal of High Energy Physics 2010 (2010), no. 1, 089.
8. Alexander M. Polyakov, Thermal properties of gauge ﬁelds and quark liberation, Physics Letters B 72 (1978),
no. 4, 477–480.
9. Barry Simon, The statistical mechanics of lattice gases, vol. 1, Princeton University Press, 1993.
10. Leonard Susskind, Lattice models of quark conﬁnement at high temperature, Physical Review D 20 (1979), no. 10,
2610–2618.
11. Benjamin Svetitsky and Laurence G. Yaﬀe, Critical behavior at ﬁnite-temperature conﬁnement transitions, Nu-
clear Physics B 210 (1982), no. 4, 423–447.
12. E. T. Tomboulis and L. G. Yaﬀe, Finite temperature SU(2) lattice gauge theory, Communications in Mathematical
Physics 100 (1985), no. 3, 313–341.
13. Kenneth G. Wilson, Conﬁnement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
Email address: https://airr.science/papers/ARR-2026-7GQC2S7HEJ8BEV94/
