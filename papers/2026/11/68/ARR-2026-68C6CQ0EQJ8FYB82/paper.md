# Exact Non-Perturbative Bounds for Higher-Representation Polyakov Loops and Casimir Scaling in SU(N) Lattice Gauge Theory: Character Inequalities, Universal 2D Sub-Casimir Scaling via Riccati Comparison, and 4D Dynkin-Bakry-Emery Concentration

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-68C6CQ0EQJ8FYB82` (v1)  
**Canonical PDF SHA-256:** `8eebd2050197c21d564b156d67e3011204b6a1451bedc03edff230b1869aa6ff`

---

EXACT NON-PERTURBATIVE BOUNDS FOR HIGHER-REPRESENTATION
POLYAKOV LOOPS AND CASIMIR SCALING IN SU(N) LATTICE GAUGE
THEORY: CHARACTER INEQUALITIES, UNIVERSAL 2D SUB-CASIMIR
SCALING VIA RICCATI COMPARISON, AND 4D DYNKIN–BAKRY–ÉMERY
CONCENTRATION
LLUÍS ERIKSSON
Abstract. We establish three cluster-expansion-free, rigorous non-perturbative theorems govern-
ing higher-representation Polyakov loops, center-symmetry order parameters, and Casimir scal-
ing in SU(N) lattice gauge theory (N ≥2).
First, at every gauge coupling β ≥0 and ev-
ery lattice geometry, we prove exact pointwise Weyl character relations linking the fundamental
(F), adjoint (A), two-index symmetric (S2), and two-index antisymmetric (A2) Polyakov-loop
traces PR(W) := d−1
R Tr(ρR(W)):
the sharp adjoint ﬂoor PA(W) ≥−(N 2 −1)−1, the exact
weighted-sum identity N+1
2N PS2(W) + N−1
2N PA2(W) = PF (W)2, the universal all-coupling inequal-
ity N+1
2N Re PS2(W) + N−1
2N Re PA2(W) ≤(N2−1)PA(W )+1
N2
(exact equality for SU(2)), and the exact
Casimir sum rule C2(S2)+C2(A2)
C2(F )
= 2 C2(A)
C2(F ) −
8
N2−1. Second, in exact 2D SU(2) Wilson lattice gauge
theory, we prove universal strict sub-Casimir scaling across every spin j ∈1
2Z≥2 and every coupling
β ∈(0, ∞):
3
2(j + 1) < Rj(β) := σj(β)/σ1/2(β)
C2(j)/C2(1/2) < 1,
with limβ→0+ Rj(β) =
3
2(j+1) and limβ→∞Rj(β) = 1, via two self-contained diﬀerential proofs:
an exact derivative identity (I2
k −Ik−1Ik+1)′ = 2
β Ik−1Ik+1 > 0 (yielding the lower bound) and an
exact Riccati/ODE comparison α′
k(β) + 2 sinh αk(β) = 2k+1
β
combined with strict super-linearity
sinh(ckx) > ck sinh x for ck = 2k+1
3
> 1 (yielding the upper bound). Third, for full dynamical 4D
SU(N) lattice Yang–Mills and Nf-ﬂavor staggered QCD (Nτ, L ≥4 even, Vs = L3, γ := β/N 2 <
1/48, κQCD > 0), the exact Dynkin-index Hilbert–Schmidt identity ∥ρR(X)∥2
HS = dRC2(R)
NC2(F ) ∥X∥2
HS
cancels dR identically for every irreducible representation R of SU(N), proving exact Casimir-
scaling variance ceilings Vs Var(Re ¯PR) ≤
C2(R)
C2(F )
Nτ
NκQCD , cross-representation covariance ceilings
Vs| Cov(Re ¯PR1, Re ¯PR2)| ≤
√
C2(R1)C2(R2)
C2(F )
Nτ
NκQCD , and (for every nontrivial irreducible represen-
tation C2(R) > 0) Herbst sub-Gaussian concentration at rate cR = C2(F )
C2(R)
NκQCD
2Nτ
(O(N −2) variance
ceilings and Θ(N 2/Nτ) concentration rates at ﬁxed γ < 1/48, Nτ, and heavy m). All 22 bench-
mark rows across Tables 1–3 are certiﬁed in 140-digit outward-rounded interval arithmetic (zero
black-box special functions, zero quadrature), independently tested (4/4 pytest), and veriﬁed in a
standalone zero-import, zero-axiom Lean 4.36.0 kernel.
1. Introduction
Higher-representation Wilson and Polyakov loops probe the conﬁning ﬂux-tube dynamics and ZN
center-symmetry structure of SU(N) gauge theories beyond the fundamental quark sector [9, 7, 8].
Extensive lattice simulations have tested Casimir scaling of static potentials across fundamental
(F), adjoint (A), two-index symmetric (S2), and two-index antisymmetric (A2) sources [3, 5], raising
three foundational non-perturbative questions: what exact pointwise inequalities constrain higher-
representation Polyakov loops across arbitrary gauge couplings; whether the exact 2D SU(2) Wilson
string tensions obey strict sub-Casimir or super-Casimir scaling at ﬁnite coupling β > 0; and how
Date: November 30, 2026.
1


2
LLUÍS ERIKSSON
the variance and sub-Gaussian concentration of spatially averaged Polyakov loops ¯PR scale with the
representation R in dynamical 4D SU(N) lattice gauge theory via Bakry–Émery geometry [1, 2].
In this paper we answer all three questions via three self-contained, cluster-expansion-free non-
perturbative theorems:
(1) All-coupling SU(N) character identities and Casimir sum rules (Theorem 2.1):
Uniformly over every W ∈SU(N) (N ≥2) and every coupling β ≥0, we establish exact
Weyl character identities relating PF , PA, PS2, PA2, the sharp adjoint ﬂoor PA(W) ≥−(N2−
1)−1, the universal real-part inequality N+1
2N Re PS2 + N−1
2N Re PA2 ≤(N2−1)PA+1
N2
, and the
exact Casimir sum rule C2(S2)+C2(A2)
C2(F)
= 2 C2(A)
C2(F) −
8
N2−1.
(2) Universal strict sub-Casimir scaling in 2D SU(2) Wilson gauge theory (Theo-
rem 3.1): Using Migdal’s exact character expansion [6], we prove
3
2(j+1) < Rj(β) < 1 for
every spin j ∈1
2Z≥2 and every β > 0 via two elementary diﬀerential arguments (requiring
zero external Bessel inequalities): (I2
k −Ik−1Ik+1)′ = 2
βIk−1Ik+1 > 0 and Riccati comparison
on α′
k + 2 sinh αk = 2k+1
β
.
(3) 4D dynamical Dynkin–Bakry–Émery Casimir-scaling Polyakov concentration
(Theorem 4.1):
Using the exact Dynkin-index Hilbert–Schmidt norm ∥ρR(X)∥2
HS =
dRC2(R)
NC2(F) ∥X∥2
HS, the representation dimension dR cancels identically in the gradient norm
of Re ¯PR, proving universal Casimir-scaling variance ceilings, cross-representation covari-
ances, and Herbst sub-Gaussian concentration for every irreducible representation R of
SU(N).
All 22 benchmark rows across Tables 1–3 are certiﬁed in true 140-digit outward-rounded interval
arithmetic (mpmath.iv with mp.mp.dps = 140 and mp.iv.dps = 140, evaluating In(β) solely from
its exact positive power series with a rigorous geometric tail remainder, zero black-box special
functions, zero quadrature), independently tested (4/4 pytest), and veriﬁed in a standalone zero-
import, zero-axiom Lean 4.36.0 kernel (HigherRepCasimirCerts.lean) [4].
2. All-Coupling SU(N) Character Identities and Casimir Sum Rules
Let W
∈SU(N) (N
≥2) be any holonomy (in particular a Polyakov loop W(x) :=
QNτ−1
τ=0
U0(τ, x) on a periodic lattice Λ = TNτ × Td−1
L
).
For any irreducible representation R
of SU(N) of dimension dR and quadratic Casimir C2(R) (normalized so C2(F) = N2−1
2N ), deﬁne
the normalized character PR(W) := d−1
R Tr(ρR(W)). For the fundamental (F, dF = N), adjoint
(A, dA = N2 −1), two-index symmetric (S2, dS2 = N(N+1)
2
), and two-index antisymmetric (A2,
dA2 = N(N−1)
2
) representations, the quadratic Casimirs are
C2(F) = N2 −1
2N
,
C2(A) = N,
C2(S2) = (N −1)(N + 2)
N
,
C2(A2) = (N + 1)(N −2)
N
.
(1)
Theorem 2.1 (All-coupling higher-representation Polyakov-loop identities and Casimir sum rule).
Let N ≥2. Then uniformly over every W ∈SU(N) (and hence for expectations under any lattice
gauge or QCD measure at any coupling β ≥0):
(1) Adjoint identity and sharp ﬂoor:
PA(W) = N2|PF (W)|2 −1
N2 −1
∈

−
1
N2 −1, 1

,
⟨PA⟩≥N2|⟨PF ⟩|2 −1
N2 −1
,
(2)
with the lower bound −
1
N2−1 attained sharply on every traceless element W ∈SU(N) (e.g.
W0 = diag(eiϕ0, . . . , eiϕN−1) with ϕk = 2πk
N + π
N 12|N).


EXACT HIGHER-REPRESENTATION POLYAKOV-LOOP AND CASIMIR-SCALING BOUNDS
3
(2) Two-index Frobenius weighted-sum identity and universal real-part inequality:
N + 1
2N
PS2(W) + N −1
2N
PA2(W) = PF (W)2,
(3)
N + 1
2N
Re PS2(W) + N −1
2N
Re PA2(W) ≤|PF (W)|2 = (N2 −1)PA(W) + 1
N2
,
(4)
with exact equality throughout (4) when N = 2 (where A2 = 1 and S2 = A).
(3) Exact Casimir ratios and sum rule:
C2(A)
C2(F) =
2N2
N2 −1 ∈

2, 8
3

,
C2(S2)
C2(F) = 2(N + 2)
N + 1
∈

2, 8
3

,
C2(A2)
C2(F) = 2(N −2)
N −1
∈[0, 2), (5)
satisfying the exact identity C2(S2)
C2(F) + C2(A2)
C2(F) = 2 C2(A)
C2(F) −
8
N2−1.
Proof. For part (1), the decomposition F ⊗¯F = A ⊕1 gives TrA(W) = | TrF (W)|2 −1 =
N2|PF (W)|2 −1; dividing by dA = N2 −1 proves the identity and range in (2), while Jensen’s in-
equality ⟨|PF |2⟩≥|⟨PF ⟩|2 gives the expectation bound. For W0 = diag(eiϕk) with ϕk = 2πk
N + π
N 12|N,
PN−1
k=0 ϕk ∈2πZ (so det W0 = 1) and PN−1
k=0 eiϕk = 0, attaining PA(W0) = −(N2 −1)−1.
For part (2), the Frobenius character formulas on F ⊗F = S2 ⊕A2 are TrS2(W) = 1
2((TrF W)2 +
TrF (W 2)) and TrA2(W) = 1
2((TrF W)2 −TrF (W 2)). Summing gives dS2PS2(W) + dA2PA2(W) =
(TrF W)2 = N2PF (W)2; dividing by N2 proves (3). Applying Re(z) ≤|z| to z = PF (W)2 and
substituting |PF (W)|2 =
(N2−1)PA(W)+1
N2
proves (4); when N = 2, PF (W) ∈R, so PF (W)2 =
|PF (W)|2 ≥0 gives equality.
For part (3), dividing (1) by C2(F) =
N2−1
2N
immediately gives (5), and 2(N+2)
N+1
+ 2(N−2)
N−1
=
4N2−8
N2−1 = 2 2N2
N2−1 −
8
N2−1.
□
3. Universal Strict Sub-Casimir Scaling in Exact 2D SU(2) Wilson Gauge Theory
In 2D pure SU(2) Wilson lattice gauge theory on R2 (inﬁnite volume, plaquette weight e
β
2 TrF Up
with β > 0), Migdal’s exact character expansion [6] expresses the expectation of a planar Wilson
loop C enclosing area A in the spin-j irreducible representation (j ∈1
2Z≥1, dj = 2j + 1, C2(j) =
j(j + 1), C2(j)/C2(1/2) = 4
3j(j + 1)) as ⟨Pj(C)⟩= uj(β)A, with exact area-law string tension
σj(β) := −ln uj(β),
uj(β) := I2j+1(β)
I1(β)
∈(0, 1),
(6)
where Iν(β) = P∞
n=0
(β/2)ν+2n
n!(ν+n)! is the modiﬁed Bessel function of the ﬁrst kind. Deﬁne the exact
Casimir-scaling ratio
Rj(β) :=
σj(β)/σ1/2(β)
C2(j)/C2(1/2) =
3 σj(β)
4j(j + 1) σ1/2(β).
(7)
Theorem 3.1 (Universal strict sub-Casimir scaling in 2D SU(2) Wilson gauge theory). For every
spin j ∈1
2Z≥2 (j ≥1) and every coupling β ∈(0, ∞):
2j <
σj(β)
σ1/2(β) < 4
3j(j + 1),
equivalently
3
2(j + 1) < Rj(β) < 1.
(8)
Moreover, both endpoints are sharp asymptotic limits: limβ→0+ Rj(β) =
3
2(j+1) (strong-coupling
ﬂux-tube multiplicity scaling σj/σ1/2 →2j) and limβ→∞Rj(β) = 1 (exact continuum Casimir
scaling).


4
LLUÍS ERIKSSON
Proof. First verify (6): against the normalized SU(2) Weyl measure 2
π sin2 θ dθ on [0, π] with χj(θ) =
sin((2j+1)θ)
sin θ
,
cj(β) = 2
π
Z π
0
sin θ sin((2j + 1)θ) eβ cos θ dθ = I2j(β) −I2j+2(β) = 2(2j + 1)
β
I2j+1(β),
so uj(β) =
cj(β)
(2j+1)c0(β) = I2j+1(β)
I1(β) . For k = 1, r1(β) := I2(β)
I1(β) = u1/2(β) =
R π
0 sin2 θ cos θ eβ cos θ dθ
R π
0 sin2 θ eβ cos θ dθ
∈(0, 1)
strictly for all β > 0. Setting rk(β) := Ik+1(β)
Ik(β)
> 0 gives uj(β) = Q2j
k=1 rk(β).
Lower bound (exact derivative proof of Turán’s inequality): For every integer k ≥1 and β > 0,
the modiﬁed Bessel recurrences 2I′
k = Ik−1 + Ik+1, I′
k−1 = Ik + k−1
β Ik−1, and I′
k+1 = Ik −k+1
β Ik+1
yield the exact identity
d
dβ

Ik(β)2 −Ik−1(β)Ik+1(β)

= Ik(Ik−1 + Ik+1) −
h
Ik(Ik+1 + Ik−1) −2
β Ik−1Ik+1
i
= 2
β Ik−1(β)Ik+1(β) > 0.
Since Ik(0)2−Ik−1(0)Ik+1(0) = 0 for all k ≥1, integrating over (0, β) gives Ik(β)2 > Ik−1(β)Ik+1(β),
i.e. 0 < rk(β) < rk−1(β) ≤r1(β) < 1 for all k ≥2. Deﬁning αk(β) := −ln rk(β) > 0, we therefore
have σj(β) = P2j
k=1 αk(β), σ1/2(β) = α1(β) > 0, and αk(β) > αk−1(β) ≥α1(β) for all k ≥2.
Summing over k = 1, . . . , 2j yields σj(β) > 2j α1(β) = 2j σ1/2(β), proving the left inequalities
of (8).
Upper bound (exact Riccati/ODE comparison): Diﬀerentiating rk = Ik+1/Ik using I′
k+1 = Ik −
k+1
β Ik+1 and I′
k = Ik+1+ k
βIk yields the exact Riccati ODE r′
k(β) = 1−2k+1
β
rk(β)−rk(β)2. Dividing
by −rk(β) = −e−αk(β) gives
α′
k(β) + 2 sinh αk(β) = 2k + 1
β
(∀k ≥1, ∀β > 0).
(9)
Fix any k ≥2, set ck := 2k+1
3
> 1, and deﬁne w(β) := ckα1(β). As β →0+, rk(β) =
β
2(k+1)(1 +
O(β2)) gives αk(β) = ln 2(k+1)
β
+ O(β2), so w(β) −αk(β) = (ck −1) ln 1
β + O(1) →+∞as β →0+.
Thus w(β) > αk(β) on some interval (0, β0]. Suppose for contradiction that S := {β > 0 : w(β) ≤
αk(β)} is non-empty, and let β∗:= inf S ≥β0 > 0.
By continuity, w(β∗) = αk(β∗) > 0 and
w′(β∗) ≤α′
k(β∗), so
w′(β∗) + 2 sinh w(β∗) ≤α′
k(β∗) + 2 sinh αk(β∗) = 2k + 1
β∗
.
On the other hand, since ck > 1 and α1(β∗) > 0, the strictly positive power series sinh(ckx) −
ck sinh x = P∞
n=1
c2n+1
k
−ck
(2n+1)! x2n+1 > 0 (∀x > 0) and (9) at k = 1 give
w′(β∗) + 2 sinh w(β∗) > ckα′
1(β∗) + 2ck sinh α1(β∗) = ck · 3
β∗
= 2k + 1
β∗
,
a contradiction.
Therefore αk(β) <
2k+1
3
α1(β) for every k ≥2 and every β > 0.
Summing
k = 1, . . . , 2j using P2j
k=1(2k + 1) = (2j + 1)2 −1 = 4j(j + 1) yields σj(β) < 4
3j(j + 1)σ1/2(β),
proving the right inequalities of (8).
Finally, the power-series leading terms uj(β) ∼(β/2)2j
(2j+1)! as β →0+ give σj/σ1/2 →2j, while the
large-β asymptotics Iν(β) ∼
eβ
√
2πβ(1 −4ν2−1
8β
) give σj(β) ∼2j(j+1)
β
and hence Rj(β) →1.
□


EXACT HIGHER-REPRESENTATION POLYAKOV-LOOP AND CASIMIR-SCALING BOUNDS
5
4. 4D Dynamical Dynkin–Bakry–Émery Casimir-Scaling Polyakov Concentration
Consider full dynamical 4D SU(N) lattice Yang–Mills (Nf = 0) or Nf-ﬂavor staggered QCD
(Nf ≥1, bare mass m > 0) on the even periodic torus Λ = TNτ × T3
L (Nτ, L ≥4 even, V = NτL3,
spatial volume Vs := L3, |E| = 4V , γ := β/N2 ≥0), with normalized Haar product measure dU
on SU(N)|E|, unoriented-plaquette Wilson action SW (U) = β
N
P
p Re Tr(IN −Up), and symmetric-
diﬀerence staggered Dirac operator
Dst(U; m) := mI+̸ Dst(U),̸
Dst(U) := 1
2
3
X
µ=0
ηµ
 UµTµ −T †
µU†
µ
,
(10)
where ηµ(x) := (−1)
P
ν<µ xν. On even periodic Λ, H := −i̸ Dst(U) is Hermitian and anticommutes
with ϵ(x) := (−1)
P
µ xµ, so its eigenvalues come in ±λj(U) pairs and det Dst(U; m) = QNV
j=1(m2 +
λj(U)2)1/2 ≥mNV > 0 for every U (ensuring strict positivity of the measure for all Nf ≥0):
dµQCD(U) :=
1
ZQCD
e−SW (U) det Dst(U; m)
Nf dU.
(11)
For any irreducible representation R of SU(N), deﬁne the spatially averaged Polyakov loop
¯PR(U) :=
1
Vs
X
x∈T3
L
PR
 W(x)
,
W(x) :=
Nτ−1
Y
τ=0
U0(τ, x) ∈SU(N).
(12)
Theorem 4.1 (4D dynamical Dynkin–Bakry–Émery Casimir-scaling Polyakov concentration). Let
Λ = TNτ × T3
L (Nτ, L ≥4 even, Vs = L3), N ≥2, γ := β/N2 ≥0, and Nf ≥0 (with bare staggered
mass m > 0 if Nf ≥1). Deﬁne
κQCD(N, γ; Nf, m) := N
1
2 −24γ

−Nf
 1
m +
1
2m2

,
(13)
where the second term is 0 for pure Yang–Mills (Nf = 0). Whenever κQCD > 0, uniformly in
spatial volume Vs and for every irreducible representation R of SU(N):
(1) Volume-uniform LSI and spectral gap: Under the Hilbert–Schmidt metric ⟨X, Y ⟩HS =
P
e∈E Tr(X†
eYe), Ric + Hess(SW −Nf ln det Dst) ≥κQCD I, so µQCD satisﬁes LSI(κQCD),
EntµQCD(f2) ≤
2
κQCD
Z
∥∇f∥2
HS dµQCD,
and Poincaré spectral gap λ1 ≥κQCD.
(2) Exact Casimir-scaling variance and cross-representation covariance ceilings:
For any irreducible representations R, R1, R2 of SU(N),
Vs VarµQCD
 Re ¯PR
 ≤C2(R)
C2(F)
Nτ
NκQCD
,
(14)
Vs
CovµQCD
 Re ¯PR1, Re ¯PR2
 ≤
p
C2(R1)C2(R2)
C2(F)
Nτ
NκQCD
,
with the identical variance ceiling for Im ¯PR (and ¯PA = Re ¯PA is real).
(3) Inverse-Casimir Herbst sub-Gaussian concentration: For every nontrivial irre-
ducible representation R (C2(R) > 0), setting cR := C2(F)
C2(R)
NκQCD
2Nτ
, for every δ > 0,
PµQCD
Re ¯PR(U) −⟨Re ¯PR⟩
 ≥δ

≤2 exp
 −cR Vs δ2
(15)
(while for the trivial representation R = 1, C2(1) = 0 and ¯P1 ≡1 concentrates determin-
istically with zero variance). In particular, at ﬁxed γ < 1/48, Nτ, Nf, and ﬁxed m > 0 as


6
LLUÍS ERIKSSON
N →∞, for every ﬁxed-index representation R ∈{F, A, S2, A2} (N ≥3 for A2) one has
Vs Var(Re ¯PR) = O(N−2) and cR = Θ(N2).
Proof. For part (1), RicSU(N)|E| = N
2 I and | Hess SW (X, X)| ≤24γN∥X∥2
HS (6 unoriented plaque-
ttes per link in 4D). For Nf ≥1, along the geodesic Ue(s) = UeesXe, Nτ, L ≥4 even ensures that all
2|E| directed link blocks of D′
st in (10) are pairwise disjoint, giving ∥D′
st∥2
HS = 1
2∥X∥2
HS and ∥D′′
st∥1 ≤
∥X∥2
HS.
Using ∥D−1
st ∥op ≤m−1 in Hess(−ln det Dst)(X, X) = −Re Tr(D−1
st D′′
st −(D−1
st D′
st)2)
yields | Hess(−Nf ln det Dst)(X, X)| ≤Nf( 1
m +
1
2m2 )∥X∥2
HS, hence Ric + Hess(SW −Nf ln det Dst) ≥
κQCD I > 0, proving LSI(κQCD) and λ1 ≥κQCD [1, 2].
For parts (2)–(3), let {T a}N2−1
a=1
be an orthogonal basis of su(N) normalized by TrF ((T a)†T b) =
T(F) δab (T(F) =
1
2).
Because su(N) is simple (N ≥2), the Ad-invariant Hermitian form
Tr(ρR(X)†ρR(Y )) on su(N) is a non-negative scalar multiple T(R)
T(F) of TrF (X†Y ) (strictly positive
whenever R is nontrivial). Tracing the quadratic Casimir PN2−1
a=1
ρR(T a)†ρR(T a) = C2(R)IdR gives
dRC2(R) = (N2 −1)T(R); dividing by NC2(F) = (N2 −1)T(F) yields the exact Dynkin–Casimir
Hilbert–Schmidt norm identity
∥ρR(X)∥2
HS = T(R)
T(F) ∥X∥2
HS = dRC2(R)
NC2(F) ∥X∥2
HS
(∀X ∈su(N)).
(16)
Now perturb a single temporal link e = (τ, x, 0) along Ue(s) = UeesXe (spatial links do not enter
¯PR). By cyclic invariance of Tr, W(x; s) has derivative eXeW(x) with ∥eXe∥HS = ∥Xe∥HS. Since
ρR(W(x)) is unitary (∥ρR(W(x))∥HS = √dR), Cauchy–Schwarz and (16) cancel dR identically:

d
ds Re PR
 W(x; s)

s=0
= 1
dR
Re Tr
 ρR( eXe)ρR(W(x))

≤
√dR
dR
s
dRC2(R)
NC2(F) ∥Xe∥HS =
s
C2(R)
NC2(F) ∥Xe∥HS.
Thus ∥∇Ue Re ¯PR∥2
HS ≤
1
V 2
s
C2(R)
NC2(F) on each of the NτVs temporal links (and 0 on all spatial links).
Summing over all NτVs temporal links yields the uniform global Lipschitz bound
∥∇Re ¯PR∥2
HS ≤C2(R)
C2(F)
Nτ
NVs
=: L2
R.
Applying the Poincaré inequality Var(Re ¯PR) ≤κ−1
QCDL2
R and Cauchy–Schwarz | Cov(F, G)| ≤
p
Var(F) Var(G) proves (14) (with the identical bound for Im ¯PR), while for any nontrivial R
(C2(R) > 0, so LR > 0) Herbst’s sub-Gaussian tail bound P(|F −⟨F⟩| ≥δ) ≤2 exp(−κQCDδ2
2L2
R ) [2]
gives κQCD
2L2
R = C2(F)
C2(R)
NκQCD
2Nτ
Vs = cRVs, proving (15).
□
5. Certified 140-Digit Benchmarks and Independent Verification
All 22 benchmark rows across Tables 1–3 were certiﬁed by certify_higher_rep_casimir.py in
mpmath.iv at 140-digit precision (mp.mp.dps = 140, mp.iv.dps = 140), evaluating In(β) solely
from its exact positive power series truncated at 160 terms plus a strict geometric tail remainder
(zero black-box special functions, zero quadrature), outward-rounded via mp.floor/mp.ceil at
scale 1012 in JSON/Lean and projected by outward 6-decimal rounding into Tables 1–3.
Independent veriﬁcation passes 100% across all components:
• Zero-axiom Lean 4.36.0 kernel: HigherRepCasimirCerts.lean compiles cleanly under
lean -DwarningAsError=true with zero imports, zero sorry, and zero axioms, verifying
all 22 certiﬁed benchmark inequalities at scale 1012 (including strict sub-Casimir bounds
3
2(j+1) < Rj(β) < 1 on the 6 Table 2 points, strict increase across the certiﬁed R1 points,


EXACT HIGHER-REPRESENTATION POLYAKOV-LOOP AND CASIMIR-SCALING BOUNDS
7
Table 1. Certiﬁed 140-digit all-coupling (∀β ≥0) SU(N) sharp adjoint Polyakov-
loop ﬂoor PA ≥−(N2 −1)−1 and exact higher-representation Casimir ratios across
A, S2, A2 (Theorem 2.1).
N
PA(W) ≥
C2(A)/C2(F) ∈
C2(S2)/C2(F) ≥C2(A2)/C2(F) ≥
2
−0.333334 [2.666666, 2.666667]
2.666666
0.000000
3
−0.125000 [2.250000, 2.250000]
2.500000
1.000000
4
−0.066667 [2.133333, 2.133334]
2.399999
1.333333
5
−0.041667 [2.083333, 2.083334]
2.333333
1.500000
6
−0.028572 [2.057142, 2.057143]
2.285714
1.599999
8
−0.015874 [2.031746, 2.031747]
2.222222
1.714285
10 −0.010102 [2.020202, 2.020203]
2.181818
1.777777
12 −0.006994 [2.013986, 2.013987]
2.153846
1.818181
Table 2. Certiﬁed 140-digit exact 2D SU(2) Wilson string tensions σ1/2(β), σj(β),
and strict sub-Casimir scaling ratio Rj(β) ∈(
3
2(j+1), 1) via exact Bessel power series
plus geometric tail remainder (Theorem 3.1).
j
β
σ1/2(β) ∈
σj(β) ∈
Rj(β) ∈
1
1/2 [2.089751, 2.089752] [4.579836, 4.579837] [0.821838, 0.821839]
1
2
[0.836723, 0.836724] [2.011819, 2.011820] [0.901650, 0.901651]
1
5
[0.329420, 0.329421] [0.856778, 0.856779] [0.975325, 0.975326]
3/2
2
[0.836723, 0.836724] [3.445400, 3.445401] [0.823545, 0.823546]
3/2
5
[0.329420, 0.329421] [1.561088, 1.561089] [0.947778, 0.947779]
2
5
[0.329420, 0.329421] [2.422771, 2.422772] [0.919331, 0.919332]
Table 3. Certiﬁed 140-digit 4D dynamical SU(N) Bakry–Émery curvature κQCD,
Casimir-scaling Polyakov-loop variance ceiling Vs Var(Re ¯PR), fundamental–adjoint
covariance ceiling Vs| Cov(Re ¯PF , ¯PA)|, and Herbst concentration rate cR at Nτ = 4,
γ = 1/100 (Theorem 4.1).
N Nf
m
R
κQCD ≥Vs Var(Re ¯PR) ≤Vs| Cov(Re ¯PF , ¯PA)| ≤
cR ≥
3
0
—
F
0.779999
1.709402
2.564103
0.292499
3
0
—
A
0.779999
3.846154
2.564103
0.129999
3
0
— S2 0.779999
4.273505
2.564103
0.116999
3
2
6
A
0.418888
7.161804
4.774536
0.069814
4
0
—
A
1.040000
2.051283
1.404417
0.243749
4
0
— A2 1.040000
1.282052
1.404417
0.389999
6
2
5
A
1.119999
1.224490
0.853735
0.408333
8
2
5
A
1.639999
0.619435
0.434572
0.807187
and 4D large-N decay on Table 3; the all-β theorem itself rests on the analytic proof of
Section 3).
• Independent pytest suite (4/4 passing): (i) Random SU(N) matrices (N ∈{2, 3, 4, 6})
and sharp traceless W0 verify (2)–(4) to < 10−12; (ii) 128-node Gauss–Legendre Weyl
character quadrature (independent of Bessel series) reproduces all 6 rows of Table 2 to
< 10−11; (iii) explicit ﬁnite diﬀerences on random SU(3) and SU(4) Polyakov-loop lattices
conﬁrm ∥∇Re ¯PR∥2
HS ≤C2(R)
C2(F)
Nτ
NVs across F, A, S2, A2; (iv) full JSON/Lean integer parity
across all 22 rows.


8
LLUÍS ERIKSSON
β
Rj(β)
1
0
1
2
3
4
5
0.50
0.625
0.75
0.875
1.00
j = 1 (ﬂoor 0.75)
j = 3/2 (ﬂoor 0.60)
· · · j = 2 (ﬂoor 0.50)
(a) 2D SU(2) Sub-Casimir Scaling Rj(β) < 1
C2(R)/C2(F)
Ceiling on Vs Var(Re ¯PR)
0.5
1.0
1.5
2.0
2.5
0
1
2
3
4
5
F
A
S2
A2
A
SU(3) pure YM
SU(4) pure YM
(b) 4D Linear Casimir Variance Ceiling
Figure 1. (a) Exact 2D SU(2) Wilson sub-Casimir scaling ratio Rj(β) ∈(
3
2(j+1), 1)
for spins j = 1, 3/2, 2 with certiﬁed Table 2 markers (Theorem 3.1).
(b) Exact
linear scaling of the 4D dynamical Bakry–Émery Polyakov-loop variance ceiling
Vs Var(Re ¯PR) with the Casimir ratio C2(R)/C2(F) for SU(3) and SU(4) pure Yang–
Mills at Nτ = 4, γ = 1/100 (Theorem 4.1).
6. Scope and Limitations
We record the exact boundaries of our results:
(1) Exact 2D Wilson action vs. 4D string breaking: Theorem 3.1 applies to the exact
2D SU(2) Wilson lattice gauge theory, where adjoint loops have a non-zero area-law string
tension σ1(β) > 0 at all ﬁnite β > 0 (no dynamical gluons to screen adjoint ﬂux tubes in
2D). In 4D Yang–Mills, adjoint ﬂux tubes break at asymptotic distances into gluelumps, so
Casimir scaling holds only at intermediate distances [3, 5].
(2) Strong-coupling Bakry–Émery window:
Theorem 4.1 requires κQCD > 0, hence
γ = β/N2 < 1/48 (and heavy bare staggered mass when Nf ≥1). Extending volume-
uniform higher-representation Polyakov concentration across the 4D ﬁnite-temperature de-
conﬁnement phase transition [8] remains open.
(3) No Millennium claim: Our theorems establish all-coupling SU(N) character identities,
universal strict sub-Casimir scaling in 2D SU(2) Wilson gauge theory, and strong-coupling
4D Casimir-scaling Polyakov concentration; they do not establish a 4D continuum Yang–
Mills mass gap.
References
[1] Dominique Bakry and Michel Émery. Diﬀusions hypercontractives. In Séminaire de Probabilités XIX 1983/84,
volume 1123 of Lecture Notes in Mathematics, pages 177–206. Springer, 1985.
[2] Dominique Bakry, Ivan Gentil, and Michel Ledoux. Analysis and Geometry of Markov Diﬀusion Operators, volume
348 of Grundlehren der mathematischen Wissenschaften. Springer, 2014.
[3] Gunnar S. Bali. Casimir scaling of SU(3) static potentials. Physical Review D, 62(11):114503, 2000.
[4] Leonardo de Moura and Sebastian Ullrich. The Lean 4 theorem prover and programming language. In Automated
Deduction – CADE 28, volume 12699 of Lecture Notes in Computer Science, pages 625–635. Springer, 2021.
[5] Sedigheh Deldar. Static SU(3) potentials for sources in various representations. Physical Review D, 62(3):034509,
2000.
[6] A. A. Migdal. Recursion equations in gauge ﬁeld theories. Soviet Physics JETP, 42(3):413–418, 1975.
[7] A. M. Polyakov. Thermal properties of gauge ﬁelds and quark liberation. Physics Letters B, 72(4):477–480, 1978.
[8] Benjamin Svetitsky and Laurence G. Yaﬀe. Critical behavior at ﬁnite-temperature conﬁnement transitions. Nu-
clear Physics B, 210(4):423–447, 1982.
[9] Kenneth G. Wilson. Conﬁnement of quarks. Physical Review D, 10(8):2445–2459, 1974.


EXACT HIGHER-REPRESENTATION POLYAKOV-LOOP AND CASIMIR-SCALING BOUNDS
9
Independent Researcher, Östersund, Sweden
URL: https://airr.science/papers/ARR-2026-68C6CQ0EQJ8FYB82/
