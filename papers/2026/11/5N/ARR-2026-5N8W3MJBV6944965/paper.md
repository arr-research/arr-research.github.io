# Exact Non-Perturbative Bounds for Dynamical 4D Lattice QCD + QED_M with Massive Proca Photons: Electromagnetic Pion-Splitting Ceilings, Exact 1D Coupled Gluon-Photon Free Energy, and Product-Manifold Bakry-Emery Decoupling

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-5N8W3MJBV6944965` (v1)  
**Canonical PDF SHA-256:** `f06d00a35d5928fd1d95aaa666b794065b943ae3b2f2502ac928e5038b317ae6`

---

EXACT NON-PERTURBATIVE BOUNDS FOR DYNAMICAL 4D LATTICE
QCD + QEDM WITH MASSIVE PROCA PHOTONS: ELECTROMAGNETIC
PION-SPLITTING CEILINGS, EXACT 1D COUPLED GLUON–PHOTON FREE
ENERGY, AND PRODUCT-MANIFOLD BAKRY–ÉMERY DECOUPLING
LLUÍS ERIKSSON
Abstract. We establish three cluster-expansion-free, rigorous non-perturbative theorems for
SU(N) lattice QCD (N ≥2) coupled to non-compact massive-photon electrodynamics (QEDM,
Proca mass mγ > 0, elementary charge e0 ≥0) on even periodic tori Λ = TNτ × Td−1
L
(Nτ, L ≥4
even). Because the non-compact Maxwell action
1
2
P
p Fp(A)2 ≥0 is convex quadratic, adding
the Proca mass term 1
2m2
γ∥A∥2
2 supplies a strictly positive curvature ﬂoor HessA SQEDM ≥m2
γIA
at every electromagnetic coupling e0 ≥0, overcoming the zero-Ricci obstruction of compact U(1).
First, at every gluon coupling β ≥0, every e0 ≥0, and every mγ > 0, we prove zero-sign-problem
determinant positivity det Dst(U, A; mf, ef) ≥mNV
f
> 0, exact charge-conjugation invariance
det Dst(U ∗, −A) = det Dst(U, A), the pointwise electromagnetic pion susceptibility deﬁcit bound
0 ≤∆χEM(U, A) :=
¯Σu+¯Σd
2m
−χπ+(U, A) =
1
2NV ∥Gu −Gd∥2
HS ≤min(d/m4, ∆e2∥A∥2
2/(4V m4)), and
the quenched QCD + QEDM all-β ceiling ⟨∆χEM⟩quenched ≤d ∆e2/(4m4m2
γ) (= ∆e2/(m4m2
γ) in
4D). Second, in 1D SU(2) + QEDM (Nτ ≥2 even, Cm := cosh(Nτ arsinh m)), integrating out both
the SU(2) holonomy and the Gaussian Proca photon holonomy yields the exact closed-form coupled
partition function ZSU(2)+QEDM
1D
(Nτ; m, ef, mγ) = 22−2Nτ (C2
m−1
4 + 1
2 exp(−2Nτe2
f/m2
γ)), certifying
a strictly positive, monotonically increasing diamagnetic electromagnetic free-energy shift ∆f EM
1D >
0. Third, for full dynamical 4D QCD+QEDM on SU(N)|E|×R|E| with Nf charged staggered quarks
(ef = qfe0), exact gluon–photon tangent orthogonality ∥D(f)′
st
∥2
HS =
1
2∥X∥2
HS +
Ne2
f
2 ∥a∥2
2 yields
positive product-manifold Bakry–Émery curvature κ := min(κglue, κphot) > 0, volume-uniform
LSI(κ), gluon–photon covariance decoupling V | Cov( ¯Pg, ¯Aµ)| ≤2/(
√
N κ), dynamical electromag-
netic pion-splitting ceiling ⟨∆χEM⟩dyn ≤∆e2/(m4κ), and Herbst concentration for ¯Pg at rate
cg = Nκ/8. All 22 benchmark rows across Tables 1–3 are certiﬁed in 140-digit outward-rounded
interval arithmetic, independently tested (4/4 pytest), and veriﬁed in a standalone zero-import,
zero-axiom Lean 4.36.0 kernel.
1. Introduction
Isospin-breaking hadron mass splittings (such as mπ+ −mπ0 and mn −mp) receive comparable
contributions from quark-mass diﬀerences and quantum electrodynamics (QED) [4, 6, 3]. On a
ﬁnite periodic lattice, coupling dynamical QED to SU(N) lattice QCD requires regulating the
photon zero mode; the QEDM formulation introduces a local photon Proca mass term 1
2m2
γ
P
e A2
e
on the non-compact photon ﬁeld A ∈R|E|, preserving locality and reﬂection positivity at ﬁxed
mγ > 0 [7]. From a constructive geometric perspective, QEDM resolves a fundamental obstruction
of compact U(1) gauge theory: whereas compact U(1)|E| is Ricci-ﬂat (RicU(1) = 0), the non-compact
QEDM action 1
2
P
p Fp(A)2 + 1
2m2
γ∥A∥2
2 is strictly convex quadratic on R|E| with uniform Hessian
lower bound m2
γIA at every QED coupling e0 ≥0, unlocking Bakry–Émery logarithmic Sobolev
inequalities [1, 2] on the full coupled gluon–photon conﬁguration space SU(N)|E| × R|E|.
In this paper we establish three self-contained, cluster-expansion-free non-perturbative theorems:
Date: November 30, 2026.
1


2
LLUÍS ERIKSSON
(1) All-coupling electromagnetic pion-splitting ceilings (Theorem 2.1): Uniformly
over every β ≥0, e0 ≥0, and mγ > 0, we establish determinant positivity, exact
charge-conjugation invariance det Dst(U∗, −A) = det Dst(U, A), pointwise electromag-
netic pion susceptibility deﬁcit bounds, and the exact quenched QCD + QEDM ceiling
⟨∆χEM⟩quenched ≤d ∆e2/(4m4m2
γ).
(2) Exact 1D SU(2)+QEDM coupled gluon–photon partition function (Theorem 3.1):
Integrating the coupled determinant over both SU(2) Haar measure and Gaussian Proca
photons yields ZSU(2)+QEDM
1D
(Nτ; m, ef, mγ) = 22−2Nτ (C2
m −1
4 + 1
2 exp(−2Nτe2
f/m2
γ)) and
strictly positive electromagnetic free-energy shift ∆fEM
1D > 0.
(3) Full dynamical 4D QCD+QEDM Bakry–Émery decoupling (Theorem 4.1): Trace-
lessness of su(N) yields exact gluon–photon tangent orthogonality ∥D(f)′
st ∥2
HS = 1
2∥X∥2
HS +
Ne2
f
2 ∥a∥2
2, positive product curvature κ = min(κglue, κphot) > 0, gluon–photon covari-
ance decoupling V | Cov( ¯Pg, ¯Aµ)| ≤2/(
√
N κ), dynamical electromagnetic splitting ceiling
⟨∆χEM⟩dyn ≤∆e2/(m4κ), and Herbst concentration for ¯Pg and ¯Aµ.
All 22 benchmark rows across Tables 1–3 are certiﬁed in true 140-digit outward-rounded inter-
val arithmetic (mpmath.iv with mp.mp.dps = 140 and mp.iv.dps = 140, zero black-box special
functions, zero quadrature), independently tested (4/4 pytest), and veriﬁed in a standalone zero-
import, zero-axiom Lean 4.36.0 kernel (QcdQedMCerts.lean) [5].
2. All-Coupling Electromagnetic Pion-Splitting Bounds in QCD + QEDM
Let Λ = TNτ × Td−1
L
(d ≥2, Nτ, L ≥4 even, V = |Λ|, |E| = dV ) carry SU(N) gluon links
Ue (N ≥2) and real non-compact photon links Ae ∈R, with unoriented-plaquette Wilson gluon
action SW (U) = β
N
P
p Re Tr(IN −Up) [9] and massive-photon QEDM action [7]:
SQEDM (A; mγ) := 1
2
X
p∈P1×1
Fp(A)2 + 1
2m2
γ
X
e∈E
A2
e,
(1)
where Fp(A) := A(x,µ) + A(x+ˆµ,ν) −A(x+ˆν,µ) −A(x,ν) is the lattice curl on plaquette p = (x; µ, ν)
and mγ > 0. A staggered quark ﬂavor f of bare mass mf > 0 and electric charge ef := qfe0 ∈R
couples to the U(N) link U(f)
e
:= eiefAeUe via [8]
Dst(U, A; mf, ef) := mfI + 1
2
d−1
X
µ=0
ηµ

U(f)
µ Tµ −T †
µ(U(f)
µ )†
,
ηµ(x) := (−1)
P
ν<µ xν.
(2)
For equal-mass u, d valence quarks (m > 0, charges eu = que0, ed = qde0, ∆e := eu −ed),
write Gf := Dst(U, A; m, ef)−1, ¯Σf := (NV )−1 Re Tr Gf, charged-pion susceptibility χπ+(U, A) :=
(NV )−1 Re Tr(G†
uGd), and electromagnetic susceptibility deﬁcit ∆χEM(U, A) :=
¯Σu+¯Σd
2m
−χπ+(U, A).
Theorem 2.1 (All-coupling positivity, charge conjugation, and electromagnetic pion-splitting ceil-
ings). Let d ≥2, N ≥2, Nτ, L ≥4 even, m, mγ > 0, β ≥0, and eu, ed ∈R (∆e := eu −ed).
(1) Zero sign problem and exact charge-conjugation invariance: Uniformly over every
(U, A) ∈SU(N)|E| × R|E|,
det Dst(U, A; mf, ef) ≥mNV
f
> 0,
det Dst(U∗, −A; mf, ef) = det Dst(U, A; mf, ef).
(3)


EXACT NON-PERTURBATIVE BOUNDS FOR DYNAMICAL 4D LATTICE QCD + QEDM
3
(2) Pointwise electromagnetic pion-splitting bound: For every (U, A) ∈SU(N)|E| ×R|E|,
0 ≤∆χEM(U, A) =
1
2NV ∥Gu −Gd∥2
HS ≤
1
V m4
X
e∈E
sin2
∆e Ae
2

(4)
≤min
 
d
m4 , ∆e2
4m4 · ∥A∥2
2
V
!
.
(3) All-β quenched QCD+QEDM ceiling: Under the quenched product measure µ0(dU, dA) ∝
e−SW (U)−SQEDM (A;mγ) dU dA, for every β ≥0 and every eu, ed ∈R,

A2
e

QEDM ≤
1
m2γ
(∀e ∈E),
0 ≤

∆χEM

quenched ≤
d ∆e2
4m4m2γ
 
=
∆e2
m4m2γ
in d = 4
!
.
(5)
Proof. For part (1), U(f)
e
∈U(N) is unitary, so Hf := −i̸ Dst(U, A; ef) is Hermitian and satisﬁes
ϵHfϵ = −Hf, yielding ±λj eigenvalue pairing and det Dst = Q
j(m2
f + λ2
j)1/2 ≥mNV
f
> 0. Entry-
wise complex conjugation gives (U(f)
e
(U∗, −A)) = (e−iefAeU∗
e ) = (U(f)
e
(U, A))∗, so Dst(U∗, −A) =
Dst(U, A)∗and det Dst(U∗, −A) = (det Dst(U, A))∗= det Dst(U, A), proving (3).
For part (2), (NV )−1 Tr(G†
fGf) = ¯Σf/m gives ∆χEM = (2NV )−1∥Gu −Gd∥2
HS ≥0. Using
Gu −Gd = Gu(Dd −Du)Gd, ∥Gf∥op ≤m−1, and disjointness of the 2|E| hopping blocks on
Nτ, L ≥4 even gives
∥Du −Dd∥2
HS =
X
e∈E
2 · N
4
eieuAe −eiedAe2 = 2N
X
e∈E
sin2
∆e Ae
2

.
Dividing by 2NV m4 and applying sin2 x ≤min(1, x2) with |E| = dV proves (4).
For part (3), SQEDM (A; mγ) = 1
2⟨A, (d∗d + m2
γI)A⟩is centered Gaussian with precision matrix
Q := d∗d + m2
γI ≥m2
γI (since d∗d ≥0). Operator monotonicity of matrix inversion gives Q−1 ≤
m−2
γ I, so ⟨A2
e⟩QEDM = (Q−1)ee ≤m−2
γ
for every e ∈E. Summing over |E| = dV links and taking
expectations in (4) proves (5).
□
3. Exact 1D SU(2) + QEDM Coupled Gluon–Photon Partition Function
Consider 1D SU(2) + QEDM (Nf = 1, bare mass m > 0, electric charge ef ∈R, Proca mass
mγ > 0) on the periodic temporal ring TNτ (Nτ ≥2 even) with normalized SU(2) Haar measure
dU and normalized Gaussian Proca measure dνmγ(A) := QNτ−1
τ=0
q
m2γ
2π e−1
2 m2
γA0(τ)2 dA0(τ):
ZSU(2)+QEDM
1D
(Nτ; m, ef, mγ) :=
Z
SU(2)Nτ ×RNτ det D(1D)
st
(U, A; m, ef) dU dνmγ(A).
(6)
Theorem 3.1 (Exact 1D SU(2)+QEDM partition function and diamagnetic EM free-energy shift).
For every even Nτ ≥2, every m, mγ > 0, and every ef ∈R, set Cm := cosh(Nτ arsinh m) > 1.
Then
ZSU(2)+QEDM
1D
(Nτ; m, ef, mγ) = 22−2Nτ
 
C2
m −1
4 + 1
2 exp
 
−
2Nτe2
f
m2γ
!!
,
(7)
∆fEM
1D (Nτ; m, ef, mγ) := f1D(ef = 0) −f1D(ef) = 1
Nτ
ln


C2
m + 1/4
C2m −1/4 + 1
2e−2Nτe2
f/m2γ

≥0,
(8)
where f1D(ef) := N−1
τ
ln ZSU(2)+QEDM
1D
. In particular, ∆fEM
1D
is strictly positive for ef̸ = 0 and
strictly increasing in e2
f/m2
γ, approaching
1
Nτ ln C2
m+1/4
C2m−1/4 as e2
f/m2
γ →∞.


4
LLUÍS ERIKSSON
Proof. Fixing (U, A), the coupled U(2) holonomy is eiΦW, where W := QNτ−1
τ=0
U0(τ) ∈SU(2)
(1
2 Tr W = cos ϕ, ϕ ∈[0, π]) and Φ := ef
PNτ−1
τ=0
A0(τ). For even Nτ, det D(1D)
st
(U, A; m, ef) =
22−2Nτ (Cm −cos(Φ + ϕ))(Cm −cos(Φ −ϕ)). Expanding via cos(Φ + ϕ) + cos(Φ −ϕ) = 2 cos Φ cos ϕ
and cos(Φ+ϕ) cos(Φ−ϕ) = cos2 Φ+cos2 ϕ−1 and integrating ﬁrst over SU(2) ( 2
π sin2 ϕ dϕ, ⟨1⟩= 1,
⟨cos ϕ⟩= 0, ⟨cos2 ϕ⟩= 1
4) yields
Z
SU(2)Nτ det D(1D)
st
(U, A; m, ef) dU = 22−2Nτ

C2
m −1
4 + 1
2 cos(2Φ)

.
Under dνmγ(A), the links A0(τ) are i.i.d. N(0, m−2
γ ), so Φ ∼N(0, Nτe2
f/m2
γ) and E[cos(2Φ)] =
exp(−2 Var(Φ)) = exp(−2Nτe2
f/m2
γ), proving (7)–(8).
□
4. Full Dynamical 4D QCD + QEDM Bakry–Émery Decoupling
Consider full dynamical 4D QCD + QEDM on Λ = TNτ × T3
L (Nτ, L ≥4 even, V = NτL3,
|E| = 4V , γ := β/N2 ≥0, mγ > 0) with Nf charged staggered quarks of bare masses mf > 0 and
electric charges ef = qfe0:
dµdyn(U, A) :=
1
Zdyn
e−SW (U)−SQEDM (A;mγ)−Sf(U,A) dU dA,
(9)
Sf(U, A) := −
Nf
X
f=1
ln det Dst(U, A; mf, ef).
Equip the product manifold MΛ
:= SU(N)|E| × R|E| with the product Riemannian met-
ric ⟨(X, a), ( eX, ea)⟩M
:=
P
e∈E(Tr(X†
e eXe) + aeeae), and deﬁne the average gluon plaquette
¯Pg(U) := (6V N)−1 P
p Re Tr Up and average directional photon ﬁeld ¯Aµ(A) := V −1 P
x∈Λ A(x,µ).
Theorem 4.1 (Full dynamical 4D QCD+QEDM Bakry–Émery LSI, decoupling, and EM splitting).
Let Λ = TNτ × T3
L (Nτ, L ≥4 even), N ≥2, γ := β/N2 ≥0, mγ > 0, and Nf ≥1 ﬂavors with
(mf, ef). Deﬁne
κglue := N
1
2 −24γ

−
Nf
X
f=1
 
2
mf
+
1
2m2
f
!
,
(10)
κphot := m2
γ −N
Nf
X
f=1
e2
f
 
2
mf
+
1
2m2
f
!
,
κ := min(κglue, κphot).
Whenever κ > 0, uniformly in lattice volume V :
(1) Product-manifold Bakry–Émery LSI and spectral gap: RicMΛ + Hess(SW +SQEDM +
Sf) ≥κ I, so µdyn satisﬁes LSI(κ),
Entµdyn(f2) ≤2
κ
Z
∥∇f∥2
M dµdyn,
and Poincaré spectral gap λ1 ≥κ.
(2) Gluon–photon covariance decoupling and Herbst concentration: Setting cg :=
Nκ/8 and cγ := κ/2,
V Varµdyn( ¯Pg) ≤
4
Nκ,
V Varµdyn( ¯Aµ) ≤1
κ,
V
Covµdyn( ¯Pg, ¯Aµ)
 ≤
2
√
N κ
,
(11)
and for every δ > 0, Pµdyn(| ¯Pg −⟨¯Pg⟩| ≥δ) ≤2 exp(−cgV δ2) and Pµdyn(| ¯Aµ| ≥δ) ≤
2 exp(−cγV δ2).


EXACT NON-PERTURBATIVE BOUNDS FOR DYNAMICAL 4D LATTICE QCD + QEDM
5
(3) Dynamical electromagnetic pion-splitting ceiling: For any valence pair (u, d) of equal
bare mass m > 0 and charge diﬀerence ∆e = eu −ed,

A2
e

µdyn ≤1
κ
(∀e ∈E),
0 ≤

∆χEM

µdyn ≤∆e2
m4κ.
(12)
Proof. For part (1), on MΛ = SU(N)|E| × R|E|, RicMΛ =
N
2 IU ⊕0A, | Hess SW (X, X)| ≤
24γN∥X∥2
HS, and Hess SQEDM (a, a) = ∥da∥2
2 + m2
γ∥a∥2
2 ≥m2
γ∥a∥2
2 for every a ∈R|E|. Along the
geodesic Ue(s) = UeesXe, Ae(s) = Ae + sae, each ﬂavor-f link U(f)
e
(s) = eiefAe(s)Ue(s) satisﬁes
(U(f)
e
)′(0) = U(f)
e
 Xe + iefaeIN
,
(U(f)
e
)′′(0) = U(f)
e
 X2
e + 2iefaeXe −e2
fa2
eIN
.
Because Xe ∈su(N) is traceless, Tr(X†
e(iefaeIN)) = 0, giving exact gluon–photon tangent orthogo-
nality ∥(U(f)
e
)′(0)∥2
HS = ∥Xe∥2
HS +Ne2
fa2
e; disjointness of the 2|E| hopping blocks on Nτ, L ≥4 even
gives ∥D(f)′
st ∥2
HS = 1
2∥X∥2
HS +
Ne2
f
2 ∥a∥2
2. For the Schatten-1 norm of (U(f)
e
)′′(0), ∥X2
e ∥1 = ∥Xe∥2
HS,
∥e2
fa2
eIN∥1 = Ne2
fa2
e, and by Cauchy–Schwarz and AM–GM,
∥2iefaeXe∥1 ≤2|efae|
√
N∥Xe∥HS ≤∥Xe∥2
HS + Ne2
fa2
e,
yielding ∥D(f)′′
st
∥1 ≤2∥X∥2
HS + 2Ne2
f∥a∥2
2.
Using ∥Gf∥op ≤m−1
f
in Hess(−ln det D(f)
st ) =
−Re Tr(GfD(f)′′
st
−(GfD(f)′
st )2) and summing over f = 1, . . . , Nf yields
| Hess Sf((X, a), (X, a))| ≤
Nf
X
f=1
 
2
mf
+
1
2m2
f
! 
∥X∥2
HS + Ne2
f∥a∥2
2

.
Combining Ricci, Wilson, QEDM, and fermion terms yields RicMΛ + Hess(SW + SQEDM + Sf) ≥
κglue∥X∥2
HS + κphot∥a∥2
2 ≥κ(∥X∥2
HS + ∥a∥2
2), proving LSI(κ) and λ1 ≥κ [1, 2].
For parts (2)–(3), ∥∇¯Pg∥2
M ≤
4
V N (6 unoriented plaquettes per link, 4V links), ∥∇¯Aµ∥2
M = V ·
V −2 = 1
V , and ∥∇Ae∥2
M = 1. Charge-conjugation symmetry (U, A) 7→(U∗, −A) (Theorem 2.1(1))
leaves dµdyn invariant, forcing ⟨Ae⟩µdyn = ⟨¯Aµ⟩µdyn = 0. Applying Poincaré, Cauchy–Schwarz, and
Herbst’s bound proves (11) and ⟨A2
e⟩µdyn = Varµdyn(Ae) ≤κ−1; taking expectations in (4) (with
d = 4) proves (12).
□
5. Certified 140-Digit Benchmarks and Independent Verification
All 22 benchmark rows across Tables 1–3 were certiﬁed by certify_qcd_qedm.py in mpmath.iv
at 140-digit precision (mp.mp.dps = 140, mp.iv.dps = 140, zero black-box special functions, zero
quadrature), outward-rounded via mp.floor/mp.ceil at scale 1012 in JSON/Lean and projected
by outward 6-decimal rounding into Tables 1–3.
Independent veriﬁcation passes 100% across all components:
• Zero-axiom Lean 4.36.0 kernel:
QcdQedMCerts.lean compiles cleanly under lean
-DwarningAsError=true with zero imports, zero sorry, and zero axioms, verifying all
22 certiﬁed benchmark inequalities at scale 1012 (including strict monotonicity of ∆fEM
1D in
ef and 4D gluon–photon decoupling on Table 3).
• Independent pytest suite (4/4 passing): (i) Explicit 2D 4 × 4 SU(3) × R|E| checks
conﬁrm (3)–(4) to < 10−12; (ii) 64 × 64 Gauss–Legendre × Gauss–Hermite quadrature
reproduces all 6 rows of Table 2 to < 10−11; (iii) explicit ﬁnite diﬀerences conﬁrm gluon–
photon tangent orthogonality ∥D(f)′
st ∥2
HS = 1
2∥X∥2
HS +
Ne2
f
2 ∥a∥2
2, ∥D(f)′′
st
∥1, and | Hess Sf|;
(iv) full JSON/Lean integer parity across all 22 rows.


6
LLUÍS ERIKSSON
Table 1. Certiﬁed 140-digit all-coupling (∀β ≥0) 4D quenched QCD+QEDM elec-
tromagnetic pion-splitting ceiling ⟨∆χEM⟩quenched ≤e2
0/(m4m2
γ) (∆q = 1), pointwise
cap 4/m4, and photon variance cap m−2
γ
(Theorem 2.1).
m
e0
mγ
⟨∆χEM⟩quenched ≤
4/m4 ≤
⟨A2
e⟩QEDM ≤
1/2 3/10 1/2
5.760001
64.000000
4.000000
1/2 3/10
1
1.440001
64.000000
1.000000
1
3/10 1/2
0.360001
4.000000
4.000000
1
3/10
1
0.090001
4.000000
1.000000
1
1/2
1
0.250000
4.000000
1.000000
2
3/10 1/2
0.022501
0.250000
4.000000
2
3/10
1
0.005626
0.250000
1.000000
3
3/10
1
0.001112
0.049383
1.000000
Table 2. Certiﬁed 140-digit exact 1D SU(2) + QEDM coupled gluon–photon free-
energy density f1D(ef) and diamagnetic electromagnetic shift ∆fEM
1D
= f1D(0) −
f1D(ef) > 0 at mγ = 1/2 (Theorem 3.1).
Nτ
m
ef
f1D(ef) ∈
∆f EM
1D ∈
2
1/2 1/5 [−0.284659, −0.284658] [0.049656, 0.049657]
2
1/2 1/2 [−0.344290, −0.344289] [0.109287, 0.109288]
2
1/2
1
[−0.346574, −0.346573] [0.111571, 0.111572]
4
1/4 1/2 [−0.854845, −0.854844] [0.053494, 0.053495]
4
1/2 1/2 [−0.418491, −0.418490] [0.010202, 0.010203]
6
1/2 1/2 [−0.423353, −0.423352] [0.001028, 0.001029]
Table 3. Certiﬁed 140-digit full dynamical 4D QCD+QEDM (Nf = 2, qu = +2/3,
qd = −1/3, e0 = 3/10) Bakry–Émery curvature κ = min(κglue, κphot), gluon–photon
covariance ceiling V | Cov( ¯Pg, ¯Aµ)|, dynamical EM splitting ceiling ⟨∆χEM⟩dyn, and
Herbst rate cg (Theorem 4.1).
N
γ
m mγ
κ ≥
V | Cov( ¯Pg, ¯Aµ)| ≤⟨∆χEM⟩dyn ≤
cg ≥
3 1/100 10
1
0.369999
3.120813
0.000025
0.138749
3 1/100 12
1
0.439722
2.625978
0.000010
0.164895
3
1/80 12
1
0.259722
4.445906
0.000017
0.097395
3 1/100 10 1/2 0.219249
5.266594
0.000042
0.082218
4 1/100 10
1
0.629999
1.587302
0.000015
0.314999
6 1/100 10
1
0.938499
0.870002
0.000010
0.703874
6 1/100 10 3/2 1.149999
0.709998
0.000008
0.862499
8 1/100 10 3/2 1.669999
0.423418
0.000006
1.669999
6. Scope and Limitations
We record the exact boundaries of our results:
(1) Finite photon Proca mass mγ > 0: Theorems 2.1–4.1 rely critically on the strictly
positive Proca mass mγ > 0 of QEDM [7]. Controlling the massless-photon limit mγ →0+
(after taking L →∞) requires separating long-range 1/r Coulomb interactions from short-
distance curvature bounds and remains open.
(2) Strong-coupling / heavy-quark Bakry–Émery window: Theorem 4.1 requires κ =
min(κglue, κphot) > 0, hence γ < 1/48, heavy bare masses mf, and m2
γ > N P
f e2
f( 2
mf +
1
2m2
f )


EXACT NON-PERTURBATIVE BOUNDS FOR DYNAMICAL 4D LATTICE QCD + QEDM
7
ef
∆f EM
1D
0.112
0
0.2
0.5
0.8
1.0
0
0.04
0.08
0.12
exact ∆fEM
1D (ef)
• certiﬁed Table 2 points
(a) 1D SU(2) + QEDM Diamagnetic Shift
N
Ceiling on V | Cov( ¯Pg, ¯Aµ)|
3
4
6
8
0
1
2
3
mγ = 1
mγ = 3/2
(b) 4D Gluon–Photon Covariance Decoupling
Figure 1. (a) Exact 1D SU(2) + QEDM diamagnetic electromagnetic free-energy
shift ∆fEM
1D (ef) at Nτ = 2, m = 1/2, mγ = 1/2 saturating at 1
2 ln(5/4) ≈0.1116
(Theorem 3.1). (b) 4D dynamical gluon–photon covariance ceiling V | Cov( ¯Pg, ¯Aµ)|
vs. N at Nf = 2, m = 10, γ = 1/100, e0 = 3/10 (Theorem 4.1).
(notice in Table 3 row 4 that lowering mγ to 1/2 makes κphot < κglue the bottleneck).
Extending to physical light quarks and weak gluon coupling remains open.
(3) No Millennium claim: Our theorems establish all-coupling quenched QCD+QEDM elec-
tromagnetic splitting bounds, an exact 1D coupled gluon–photon free energy, and strong-
coupling 4D QCD+QEDM Bakry–Émery decoupling; they do not establish a 4D continuum
Yang–Mills mass gap.
References
[1] Dominique Bakry and Michel Émery. Diﬀusions hypercontractives. In Séminaire de Probabilités XIX 1983/84,
volume 1123 of Lecture Notes in Mathematics, pages 177–206. Springer, 1985.
[2] Dominique Bakry, Ivan Gentil, and Michel Ledoux. Analysis and Geometry of Markov Diﬀusion Operators, volume
348 of Grundlehren der mathematischen Wissenschaften. Springer, 2014.
[3] Sz. Borsányi, S. Dürr, Z. Fodor, C. Hoelbling, S. D. Katz, S. Krieg, L. Lellouch, T. Lippert, A. Portelli, K. K.
Szabó, and B. C. Tóth. Ab initio calculation of the neutron-proton mass diﬀerence. Science, 347(6229):1452–1455,
2015.
[4] Roger Dashen. Chiral SU(3)⊗SU(3) as a symmetry of the strong interactions. Physical Review, 183(5):1245–1260,
1969.
[5] Leonardo de Moura and Sebastian Ullrich. The Lean 4 theorem prover and programming language. In Automated
Deduction – CADE 28, volume 12699 of Lecture Notes in Computer Science, pages 625–635. Springer, 2021.
[6] Anthony Duncan, Estia Eichten, and Hank Thacker. Electromagnetic splittings and light quark masses in lattice
QCD. Physical Review Letters, 76(21):3894–3897, 1996.
[7] Michael G. Endres, Andrea Shindler, Brian C. Tiburzi, and André Walker-Loud. Massive photons: An infrared
regularization scheme for lattice QCD+QED. Physical Review Letters, 117(7):072002, 2016.
[8] John Kogut and Leonard Susskind. Hamiltonian formulation of Wilson’s lattice gauge theories. Physical Review
D, 11(2):395–408, 1975.
[9] Kenneth G. Wilson. Conﬁnement of quarks. Physical Review D, 10(8):2445–2459, 1974.
Independent Researcher, Östersund, Sweden
URL: https://airr.science/papers/ARR-2026-5N8W3MJBV6944965/
