# Exact Non-Perturbative Bounds for Finite-Temperature Lattice QCD Quark-Number Susceptibilities and Baryon-Number Fluctuations: SU(2) Pseudoreality, Exact 2D and 1D SU(2)/SU(3) Confinement Cancellation, and O(m^-8) 4D Bakry-Emery Concentration

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-14G2EYY2E18GJ8XA` (v1)  
**Canonical PDF SHA-256:** `d605beafba910816a5cf27462e17bea543063e62e2053e666dd76e097b40eff6`

---

EXACT NON-PERTURBATIVE BOUNDS FOR FINITE-TEMPERATURE
LATTICE QCD QUARK-NUMBER SUSCEPTIBILITIES AND
BARYON-NUMBER FLUCTUATIONS: SU(2) PSEUDOREALITY, EXACT 2D
AND 1D SU(2)/SU(3) CONFINEMENT CANCELLATION, AND O(m−8) 4D
BAKRY–ÉMERY CONCENTRATION
LLUÍS ERIKSSON
Abstract. We establish three cluster-expansion-free non-perturbative theorems for the finite-
temperature quark-number susceptibility χq
2 :=
1
NV ∂2
µq ln ZQCD(µq)

µq=0 and Hasenfratz–Karsch
baryon-number fluctuations in SU(N) lattice QCD (N ≥2) with Nf ∈Z≥0 unrooted staggered
flavors on D-dimensional even periodic-spatial / anti-periodic-temporal tori Λ = TD−1
Ns
× TNτ
(Ns, Nτ ≥4, temperature T = 1/Nτ, bare quark mass m > 0).
First, at every gauge cou-
pling β ≥0 and flavor number Nf ≥0, we prove that the configuration-wise quark-number
density nq(U) :=
1
NV Tr(NDG) is purely imaginary, satisfies the exact O(m−4) trace identity
nq(U) = −
1
m2NV Tr(NDD3
hopM) (giving |nq(U)| ≤
D2√
D
2m2(m2+D2)), and vanishes identically for
every U ∈SU(2)|E| in all dimensions D ≥1 by pseudoreality (χq,disc
2
≡0); for general N ≥
2, charge-conjugation symmetry yields all-coupling disconnected suppression χq
2 = Nf⟨χconn
q
⟩−
N 2
f NV ⟨|nq|2⟩≤Nf⟨χconn
q
⟩, while in arbitrary static non-Abelian magnetic backgrounds (UD = IN),
anticommutation {DD, Dsp} = {ND, Dsp} = 0 yields strictly positive Matsubara bounds valid
down to m = 0. Second, we derive purely rational closed forms in two benchmark models: (i)
in 2D free staggered theory (Ns ∈{4, 6, 8, 12}, even Nτ ≥4, m ∈Q≥0), Chebyshev polynomials
yield exact rational susceptibilities (including chiral checkpoints 10/9, 22/25, 29/36, 58/75, 15/14);
and (ii) in 1D anti-periodic SU(2) and SU(3) lattice QCD (Nf = 2), exact Weyl polynomials
prove exact algebraic color confinement in SU(3), where both
2
3c4 and
1
3c2 cancel identically be-
tween connected and disconnected parts, dropping χq,1D
2
from O(c−2) to the three-quark baryon
threshold 3Nτc−3 (χq,1D
2
/(Nf⟨χconn
q
⟩3) ∼
9
2c →0).
Third, in 4D Bakry–Émery lattice QCD
(κQCD > 0), exact trace cancellations Tr(N4Dhop) = Tr(D2
4 + N 2
4 ) = 0 and ϵ-parity projec-
tion prove O(m−8) gradient ceilings ∥∇HS Im nq(U)∥2
HS ≤Bn(m)/(NV ) and ∥∇HSχconn
q
(U)∥2
HS ≤
Bχ(m)/(NV ), yielding the volume-independent two-sided non-perturbative susceptibility sandwich
Nf⟨χconn
q
⟩−N 2
f Bn(m)/κQCD ≤χq
2 ≤Nf⟨χconn
q
⟩(sharpening the naive O(m−2) ceiling by > 294.1×
at m = 12) and O((NV )−1) variance and Herbst concentration for χconn
q
. All 24 benchmark rows
are certified in exact rational and 140-digit interval arithmetic, cross-checked by 4/4 numerical
and 4D SU(3) finite-difference tests, and checked as discrete inequalities in standalone zero-axiom
Lean 4.36.0.
1. Introduction and Main Contributions
Quark-number susceptibilities χq
2(T) measure thermal fluctuations of conserved baryon charge
in finite-temperature Quantum Chromodynamics and serve as primary lattice indicators of de-
confinement and chiral crossover [15, 9, 8, 7, 1, 5, 3]. In the staggered fermion formulation with
Hasenfratz–Karsch exponential chemical potential µq [11, 9, 13, 6], evaluating χq
2 at µq = 0 avoids
the finite-density sign problem while decomposing the susceptibility into a connected single-quark
response Nf⟨χconn
q
⟩and a disconnected quark-number-fluctuation subtraction −N2
f NV ⟨|nq|2⟩. In
the confined phase below Tc, color-singlet projection forces strong cancellations between these two
terms because isolated quarks cannot propagate thermally, whereas in two-color QCD (SU(2))
Date: November 30, 2026.
1


2
LLUÍS ERIKSSON
pseudoreality eliminates the fermion sign problem and forces the disconnected term to vanish iden-
tically [10].
This paper establishes three cluster-expansion-free non-perturbative theorems governing nq(U),
χconn
q
(U), and χq
2:
• Theorem 2.1 (All-coupling Hasenfratz–Karsch structure, SU(2) pseudoreality,
and chiral static-magnetic envelopes): At every β ≥0, Nf ≥0, and m > 0, we prove
nq(U) ∈iR, derive the exact O(m−4) trace representation nq(U) = −
1
m2NV Tr(NDD3
hopM)
and uniform ceiling |nq(U)| ≤
D2√
D
2m2(m2+D2), prove nq(U) ≡0 identically for all U ∈SU(2)|E|
in every dimension D ≥1 (hence χq,disc
2
≡0), establish all-coupling disconnected suppression
χq
2 ≤Nf⟨χconn
q
⟩, and prove strictly positive static-magnetic Matsubara envelopes valid down
to m = 0.
• Theorem 3.1 (Purely rational 2D susceptibilities and exact 1D SU(2)/SU(3) color-
confinement cancellation): Using exact Chebyshev identities, we prove χconn,2D
q
(m, Ns, Nτ) ∈
Q for all Ns ∈{4, 6, 8, 12}, even Nτ ≥4, and m ∈Q≥0 (giving exact chiral check-
points 10/9, 22/25, 29/36, 58/75, 15/14). In 1D anti-periodic SU(2) and SU(3) lattice QCD
(Nf = 2) [4, 14], exact Weyl polynomials yield closed rational formulas for connected, dis-
connected, and full susceptibilities, proving exact algebraic cancellation of both 2
3c4 and
1
3c2 in SU(3) so that χq,1D
2
drops from O(c−2) to the three-quark baryon threshold 3Nτc−3.
• Theorem 4.1 (O(m−8) 4D Bakry–Émery concentration and two-sided suscepti-
bility sandwich): Whenever κQCD > 0 [2, 12], exact trace cancellations Tr(N4Dhop) =
Tr(D2
4 + N 2
4 ) = 0 and ϵ-parity projection yield O(m−8) gradient ceilings Bn(m)/(NV )
and Bχ(m)/(NV ). Applying the Bakry–Émery Poincaré inequality to Im nq(U) cancels
the volume factor NV identically, yielding the volume-independent two-sided sandwich
Nf⟨χconn
q
⟩−N2
f Bn(m)/κQCD ≤χq
2 ≤Nf⟨χconn
q
⟩(with certified > 294.1× sharpening over
the naive O(m−2) bound at m = 12) together with O((NV )−1) variance and Herbst con-
centration for χconn
q
.
Organization. Section 2 sets up the Hasenfratz–Karsch staggered action and proves Theo-
rem 2.1. Section 3 proves Theorem 3.1 for 2D free staggered theory and 1D SU(2)/SU(3) Nf = 2
lattice QCD. Section 4 proves Theorem 4.1 via exact trace-cancellation identities and Bakry–Émery
logarithmic Sobolev inequalities. Section 5 reports all 24 certified benchmark rows (Tables 1–3)
and Figure 1. Section 6 documents reproducibility, independent numerical and 4D SU(3) finite-
difference cross-checks, standalone zero-axiom Lean 4.36.0 checking of the discrete exported bounds,
and physical scope boundaries.
2. Hasenfratz–Karsch Setup, SU(2) Pseudoreality, and Static-Magnetic Floors
Let Λ := TD−1
Ns
× TNτ (D ≥1) be an even hypercubic torus with Ns, Nτ ≥4 even (Vs := ND−1
s
,
Vs := 1 when D = 1, V := VsNτ, temperature T := 1/Nτ, link set E of size |E| = DV ). For
each oriented link (x, µ) ∈E carrying Uµ(x) ∈SU(N) (N ≥2), define staggered signs ηµ(x) :=
(−1)
∑µ−1
ν=1 xν (η1 ≡1), temporal anti-periodic boundary sign σ+
µ (x) := −1 if µ = D and xD = Nτ −1
(and +1 otherwise), σ−
µ (x) := σ+
µ (x −ˆµ), and site parity ϵ(x) := (−1)
∑D
µ=1 xµ.
With bare quark mass m > 0 and bare quark chemical potential µq ∈R, the Hasenfratz–Karsch
staggered Dirac operator D(U; µq) on ℓ2(Λ; CN) is
D(U; µq) := mI + Dsp(U) + 1
2

eµqTD(U) −e−µqTD(U)†
,
(1)
where (TD(U)ψ)(x) := ηD(x)σ+
D(x)UD(x)ψ(x + ˆD) is unitary (T †
DTD = TDT †
D = I) and Dsp(U) is
the spatial staggered hopping operator (Dsp ≡0 when D = 1). At µq = 0, D(U) := D(U; 0) =


QUARK-NUMBER SUSCEPTIBILITY AND BARYON-NUMBER FLUCTUATION BOUNDS
3
mI + Dhop(U) with Dhop = Dsp + DD, where
DD(U) := 1
2
 TD(U) −TD(U)†
,
ND(U) := ∂D(U; µq)
∂µq

µq=0
= 1
2
 TD(U) + TD(U)†
,
(2)
and ∂2
µqD(U; 0) = DD(U). By unitarity of TD and the staggered link shifts,
D†
D = −DD = ϵDDϵ,
N †
D = ND = −ϵNDϵ,
∥DD∥op, ∥ND∥op ≤1,
∥Dhop∥2
HS = D
2 NV,
∥DD∥2
HS = ∥ND∥2
HS = 1
2NV.
(3)
At µq = 0, D†
hop = −Dhop = ϵDhopϵ has purely imaginary paired spectrum {±iλj} (λj ∈[0, D]),
so det D(U) ≥mNV > 0, G(U) := D(U)−1 satisfies ϵGϵ = G†, and G = G+ + G−splits into
even-parity Hermitian G+ := mM and odd-parity skew-Hermitian G−:= −DhopM, where M :=
(m2I −D2
hop)−1.
With Wilson plaquette action SW (U) := −β
N
P
p Re Tr Up (β ≥0, γ := β/N2) and Nf ∈Z≥0
unrooted degenerate staggered flavors, ZQCD(µq) :=
R  det D(U; µq)
Nf e−SW (U) Q
e∈E dHaar(Ue) is
positive at µq = 0 with probability measure dµQCD(U) and expectation ⟨·⟩. Define the configuration-
wise quark-number density, connected susceptibility, and full quark-number susceptibility:
nq(U) :=
1
NV
∂ln det D(U; µq)
∂µq

µq=0
=
1
NV Tr
 ND(U)G(U)

,
(4)
χconn
q
(U) :=
1
NV
∂2 ln det D(U; µq)
∂µ2q

µq=0
=
1
NV

Tr
 DD(U)G(U)

−Tr
 (ND(U)G(U))2
,
(5)
χq
2 :=
1
NV
∂2 ln ZQCD(µq)
∂µ2q

µq=0
.
(6)
Theorem 2.1 (All-coupling Hasenfratz–Karsch structure, SU(2) pseudoreality, and static-magnetic
floors). Let D ≥1, N ≥2, Ns, Nτ ≥4 even, β ≥0, Nf ∈Z≥0, and m > 0.
(1) (Purely imaginary density and exact O(m−4) trace identity.) For every U ∈SU(N)|E|,
nq(U) ∈iR,
Tr
 NDDhop

= 0,
nq(U) = −
1
m2NV Tr
 NDD3
hopM

,
(7)
and hence
|nq(U)| ≤
D2√
D
2m2(m2 + D2).
(8)
(2) (Exact SU(2) pseudoreality vanishing.) If N = 2, then nq(U) = 0 identically for every
U ∈SU(2)|E| in every dimension D ≥1; consequently χq,disc
2
≡0 and χq
2 ≡Nf⟨χconn
q
⟩at
all β ≥0 and Nf ≥0.
(3) (All-coupling disconnected suppression and reality of χconn
q
.) For every N ≥2 and U ∈
SU(N)|E|, χconn
q
(U) ∈R, Tr(D2
D + N 2
D) = 0, ⟨nq⟩= 0, and
χq
2 = Nf⟨χconn
q
⟩−N2
f NV ⟨|nq|2⟩≤Nf⟨χconn
q
⟩.
(9)
(4) (Chiral-limit-safe static-magnetic Matsubara envelopes.) Suppose D ≥2 and U = (Usp, IN)
is a static magnetic background (Uµ(x) independent of xD for µ < D, UD(x) ≡IN). Writing
Dsp,s for the spatial operator restricted to CNVs, we have nq(Usp, IN) = 0 and, for every
m ≥0 (including the exact chiral limit m = 0),
χconn
q
(Usp, IN) = Nτ
NVs
TrCNVs


1
cosh
 Nτ arcsinh
q
m2 −D2sp,s

+ 1

,
(10)


4
LLUÍS ERIKSSON
yielding the strictly positive universal bounds
Nτ
cosh
 Nτ arcsinh
p
m2 + (D −1)2
+ 1
≤χconn
q
(Usp, IN) ≤
Nτ
cosh
 Nτ arcsinh m

+ 1.
(11)
Proof. (1) Using N †
D = ND, ϵGϵ = G†, and ϵNDϵ = −ND,
nq(U) =
1
NV Tr(G†N †
D) =
1
NV Tr(ϵGϵND) = −1
NV Tr(GND) = −nq(U),
so nq(U) ∈iR. Next, since ND is supported solely on temporal links, Tr(NDDsp) = 0, while
Tr(NDDD) = 1
4 Tr
 (TD + T †
D)(TD −T †
D)

= 1
4 Tr
 T 2
D −(T †
D)2
= 0,
because T †
DTD = TDT †
D = I cancel and T 2
D shifts xD 7→xD + 2 with zero diagonal blocks for
Nτ ≥4. Because ND is odd under ϵ and G+ = mM is even, Tr(NDG+) = 0, leaving nq(U) =
1
NV Tr(NDG−) = −1
NV Tr(NDDhopM). Using the resolvent identity M =
1
m2 I +
1
m2 D2
hopM and
Tr(NDDhop) = 0 immediately gives (7). Since
λ2
m2+λ2 ≤
D2
m2+D2 for all eigenvalues ±iλj of Dhop
(λj ∈[0, D], j = 1, . . . , NV ),
∥D3
hopM∥2
HS =
NV
X
j=1
λ6
j
(m2 + λ2
j)2 ≤

D2
m2 + D2
2 NV
X
j=1
λ2
j =
D4
(m2 + D2)2 · D
2 NV,
whence |nq(U)| ≤
1
m2NV ∥ND∥HS∥D3
hopM∥HS ≤
D2√
D
2m2(m2+D2).
(2) For N = 2, let J := iσ2 ⊗IV . Every Ue ∈SU(2) satisfies JU ∗
e J−1 = Ue, and all staggered
signs ηµ, σ±
µ and factors e±µq are real.
Hence JD(U; µq)∗J−1 = D(U; µq) for all µq ∈R, so
det D(U; µq) = det D(U; µq) ∈R. Because det D(U; 0) ≥m2V > 0, ln det D(U; µq) is real near
µq = 0, forcing nq(U) ∈R ∩iR = {0}.
(3) Conjugating (5) with ϵ and using ϵDDϵ = D†
D, ϵNDϵ = −N †
D, and ϵGϵ = G† gives
Tr(DDG) = Tr(DDG) and Tr((NDG)2) = Tr((−NDG)2) = Tr((NDG)2), so χconn
q
(U) ∈R. Like-
wise, D2
D + N 2
D = 1
2(T 2
D + (T †
D)2) has zero diagonal blocks for Nτ ≥4, so Tr(D2
D + N 2
D) = 0.
Under charge conjugation U 7→U ∗(which preserves Haar measure, SW (U ∗) = SW (U), and
det D(U ∗) = det D(U)), D(U ∗; µq) = D(U; µq)∗implies nq(U ∗) = nq(U) = −nq(U), so ⟨nq⟩= 0.
Differentiating ln ZQCD(µq) twice at µq = 0 and using nq(U)2 = −|nq(U)|2 yields (9).
(4) In a static magnetic background U = (Usp, IN), TD = ηD(x) ⊗Sap, where Sap is the Nτ × Nτ
anti-periodic temporal shift and ηD(x) = (−1)
∑D−1
µ=1 xµ anticommutes with every spatial hopping
term in Dsp,s. Hence Dsp anticommutes with both DD and ND. Fourier transforming along xD
with anti-periodic Matsubara frequencies ωr = (2r+1)π
Nτ
(r = 0, . . . , Nτ −1) diagonalizes Sap with
eigenvalues eiωr, so on each eigenspace of −D2
sp,s with eigenvalue λ2
s ∈[0, (D −1)2] (effective mass
ms :=
p
m2 + λ2s, µs := arcsinh ms), the block determinant at chemical potential µq equals
Nτ−1
Y
r=0

m2
s + sin2(ωr −iµq)
1/2
= 21−Nτ 
cosh(Nτµs) + cosh(Nτµq)

,
which is strictly positive even at m = 0 (cosh(Nτµs) + 1 ≥2). Differentiating its logarithm once at
µq = 0 gives nq(Usp, IN) = 0; differentiating twice gives
1
Nτ
∂2
∂µ2q
ln
 cosh(Nτµs) + cosh(Nτµq)

µq=0
=
Nτ
cosh(Nτµs) + 1,
which averages over the spectrum of −D2
sp,s to (10). Monotonicity of x 7→(cosh(Nτ arcsinh √x) +
1)−1 on [0, ∞) yields (11).
□


QUARK-NUMBER SUSCEPTIBILITY AND BARYON-NUMBER FLUCTUATION BOUNDS
5
3. Exact 2D Rational Susceptibilities and 1D SU(2)/SU(3) Confinement
Cancellation
Let Tk(x) denote the k-th Chebyshev polynomial of the first kind (T0(x) = 1, T1(x) = x,
Tk+1(x) = 2xTk(x) −Tk−1(x)). Because cosh(2 arcsinh √u) = 1 + 2u, for every even Nτ ≥2 we
have the exact polynomial identity
cosh
 Nτ arcsinh √u

= TNτ/2(1 + 2u) ∈Z[u].
(12)
Theorem 3.1 (Exact 2D rational susceptibilities and 1D SU(2)/SU(3) confinement cancellation).
Let Nτ ≥4 be even.
(1) (Exact purely rational 2D free staggered susceptibility.) On Λ = TNs ×TNτ at U ≡IN with
spatial momenta pj = 2πj/Ns (j = 0, . . . , Ns −1),
χconn,2D
q
(m, Ns, Nτ) = Nτ
Ns
Ns−1
X
j=0
1
TNτ/2
 1 + 2(m2 + sin2 pj)

+ 1.
(13)
For every Ns ∈{4, 6, 8, 12} and every m ∈Q≥0, sin2 pj ∈{0, 1
4, 1
2, 3
4, 1} ⊂Q and hence
χconn,2D
q
(m, Ns, Nτ) ∈Q. In particular, at the exact chiral limit m = 0 and at m ∈{ 1
2, 1},
χconn,2D
q
(0, Ns, 4) = 10
9 , 22
25, 29
36, 58
75
(Ns = 4, 6, 8, 12),
χconn,2D
q
(0, 6, 6) = 15
14,
χconn,2D
q
  1
2, 6, 4

= 4
9,
χconn,2D
q
(1, 6, 4) = 34
243.
(14)
(2) (Exact 1D SU(2) and SU(3) Nf = 2 Weyl polynomials and color-confinement cancellation.)
On the 1D anti-periodic temporal ring TNτ with Nf = 2 dynamical staggered flavors and
c := cosh(Nτ arcsinh m) = TNτ/2(1 + 2m2) > 1 (m > 0), the reduced partition functions are
Z2(c) = c4 + 3
2c2 + 1
8 and Z3(c) = c6 −1
2c4 + c3 + 3
16c2 −3
8c + 1
8, and the exact connected,
disconnected, and full quark-number susceptibilities are:
SU(2) :
Nf⟨χconn,1D
q
⟩2 = χq,1D
2

SU(2) = Nτ
3c2 + 1
2
c4 + 3
2c2 + 1
8
,
χq,disc,1D
2

SU(2) ≡0;
(15)
SU(3) :
Nf⟨χconn,1D
q
⟩3 = Nτ
2
3c4 + 5
3c3 + 1
3c2 −19
24c + 11
24
Z3(c)
,
(16)
N2
f NNτ⟨|n1D
q |2⟩3 = Nτ
2
3c4 −4
3c3 + 1
3c2 + 1
3c + 1
12
Z3(c)
,
(17)
χq,1D
2

SU(3) = Nf⟨χconn,1D
q
⟩3 −N2
f NNτ⟨|n1D
q |2⟩3 = Nτ
3c3 −9
8c + 3
8
Z3(c)
.
(18)
Consequently, in SU(3), both 2
3c4 and 1
3c2 cancel identically between (16) and (17), reducing
χq,1D
2
|SU(3) from the O(c−2) connected decay to the three-quark color-singlet baryon threshold
3Nτc−3(1 + O(c−2)), with exact survival ratio
R3(c) :=
χq,1D
2

SU(3)
Nf⟨χconn,1D
q
⟩3
=
3c3 −9
8c + 3
8
2
3c4 + 5
3c3 + 1
3c2 −19
24c + 11
24
= 9
2c + O(c−2) −−−→
c→∞0.
(19)
Proof. (1) At U ≡IN on TNs × TNτ , the eigenvalues of −D2
sp,s are sin2 pj (j = 0, . . . , Ns −1).
Substituting (12) into (10) yields (13). For Nτ = 4, T2(1 + 2u) + 1 = 2(1 + 2u)2; for Nτ = 6,
T3(1 + 2u) + 1 = 2(1 + u)(1 + 4u)2. Evaluating (13) on the exact rational lists sin2 pj ∈{0, 1}
(Ns = 4), {0, 3
4} (Ns = 6), {0, 1
2, 1} (Ns = 8), and {0, 1
4, 3
4, 1} (Ns = 12) produces (14) directly


6
LLUÍS ERIKSSON
(e.g., at m = 0, Ns = 6, Nτ = 4:
4
6(2 · 1
2 + 4 ·
1
2(5/2)2 ) = 2
3 · 33
25 = 22
25; at m = 1
2, Ns = 6, Nτ = 4:
u ∈{ 1
4, 1}, giving 4
6(2 ·
1
2(3/2)2 + 4 ·
1
2·9) = 2
3( 4
9 + 2
9) = 4
9).
(2) In temporal gauge on TNτ , all link matrices are absorbed into a single Polyakov loop W ∈
SU(N) on the final link with eigenvalues {eiθa}N
a=1 (P
a θa ≡0 (mod 2π)). Expanding the block-
tridiagonal determinant along the temporal ring yields the exact anti-periodic 1D identity [4, 14]
det D1(W; µq) = 2(1−Nτ)N
N
Y
a=1

c + cos(θa −iNτµq)

,
(20)
where cos(θa −iNτµq) = cos θa cosh(Nτµq) + i sin θa sinh(Nτµq). Differentiating ln det D1(W; µq)
at µq = 0 yields the exact configuration-wise expressions
n1D
q (W) = i
N
N
X
a=1
sin θa
c + cos θa
,
χconn,1D
q
(W) = Nτ
N
N
X
a=1
c cos θa + 1
(c + cos θa)2 .
(21)
For Nf = 2, the Haar-weighted determinant factor is wN(W) := QN
a=1(c+cos θa)2. Multiplying (21)
and |n1D
q (W)|2 by wN(W) cancels every denominator (c +cos θa)2 identically, leaving pure Laurent
polynomials in za := eiθa:
• For SU(2) (θ1 = −θ2 = θ, Weyl density 2
π sin2 θ dθ on [0, π]): w2(θ) = (c + cos θ)4 integrates
to Z2(c) = c4 + 3
2c2 + 1
8, n1D
q (W) ≡0, and 2
R π
0 (c cos θ + 1)(c + cos θ)2 2
π sin2 θ dθ = 3c2 + 1
2,
proving (15).
• For SU(3) (z3 = (z1z2)−1, Weyl Vandermonde weight V3(z1, z2) := 1
6
Q
1≤a<b≤3(za−zb)(z−1
a −
z−1
b )): extracting the constant term [z0
1z0
2] of w3V3, 2(c cos θ1 + 1)(c + cos θ2)2(c + cos θ3)2V3
(by S3 permutation symmetry), and
 4 sin2 θ1(c + cos θ2)2(c + cos θ3)2 + 8 sin θ1 sin θ2(c +
cos θ1)(c + cos θ2)(c + cos θ3)2
V3 yields Z3(c), (16), and (17).
Subtracting (17) from (16) cancels 2
3c4 and 1
3c2 identically, giving (18) (which independently equals
Nτ
3Z3(c)∂2
(Nτµq)Z3(c, µq)

0) and (19).
□
4. O(m−8) 4D Bakry–Émery Concentration and Two-Sided Susceptibility Sandwich
Equip SU(N)|E| in D = 4 dimensions (Ns, Nτ ≥4 even) with the bi-invariant Hilbert–Schmidt
product metric ⟨X, Y ⟩HS := Tr(X†Y ) on su(N), for which RicHS = N
2 I. Along a geodesic Ue(s) =
esηeUe (η = (ηsp, ηtmp) ∈su(N)|E|), the Wilson plaquette Hessian (6 plaquettes per link in 4D for
Ns, Nτ ≥4) and staggered fermion Hessian (Nf unrooted flavors) satisfy
RicHS + HessHS(SW + SF ) ⪰κQCDI,
κQCD := N
1
2 −24γ

−Nf
m + 1
2m2 ,
(22)
where γ := β/N2 [2, 12]. Specifically, HessHS SF (η, η) = Nf Tr
 (GD′)2 −GD′′
, where ∥D′∥2
HS =
1
2∥η∥2
HS, ∥D′′∥1 ≤∥η∥2
HS, ∥G∥op ≤
1
m, ∥G−∥op ≤
1
2m, and Tr(G+D′′) = 0 (by ϵ-parity) yield
| HessHS SF (η, η)| ≤Nf(
1
2m2 +
1
2m)∥η∥2
HS = Nf m+1
2m2 ∥η∥2
HS. Whenever κQCD > 0, dµQCD satisfies
the logarithmic Sobolev inequality with constant κQCD, implying both the Poincaré variance bound
VarµQCD(F) ≤
1
κQCD supU ∥∇HSF(U)∥2
HS and the Herbst sub-Gaussian tail bound µQCD(|F −⟨F⟩| ≥
δ) ≤2 exp(−
κQCDδ2
2 supU ∥∇HSF∥2
HS ).


QUARK-NUMBER SUSCEPTIBILITY AND BARYON-NUMBER FLUCTUATION BOUNDS
7
Define for m > 0 the purely rational 4D gradient constants Bn(m) := min
 Bbase
n
(m), Bcanc
n
(m)

and Bχ(m) := min
 Bbase
χ
(m), Bcanc
χ
(m)

, where
Bbase
n
(m) := m2 + 4m + 8
8m4
,
Bcanc
n
(m) :=
2176
m4(m2 + 16)2 ,
(23)
Bbase
χ
(m) := 13m2 + 12m + 4
2m6
,
Bcanc
χ
(m) := (30m2 + 128)2 + (94m2 + 128)2
m8(m2 + 16)2
.
(24)
Theorem 4.1 (O(m−8) 4D Bakry–Émery concentration and two-sided susceptibility sandwich).
Let D = 4, N ≥2, Ns, Nτ ≥4 even, m > 0, β ≥0, and Nf ∈Z≥0.
(1) (Uniform O(m−8) Hilbert–Schmidt gradient ceilings.) For every gauge configuration U ∈
SU(N)|E|,
∥∇HS Im nq(U)∥2
HS ≤Bn(m)
NV
,
∥∇HSχconn
q
(U)∥2
HS ≤Bχ(m)
NV
.
(25)
In particular, both gradient ceilings decay as O(m−8/(NV )) as m →∞, sharpening the
naive O(m−2) ceiling Bbase
n
(m) by Bbase
n
(m)/Bn(m) =
m6
17408(1 + O(m−1)).
(2) (Volume-independent two-sided non-perturbative susceptibility sandwich.) If κQCD > 0,
then for every N ≥3 (while for N = 2 the disconnected term vanishes identically),
Nf⟨χconn
q
⟩−
N2
f Bn(m)
κQCD
≤χq
2 ≤Nf⟨χconn
q
⟩.
(26)
(3) (Volume-independent variance and sub-Gaussian Herbst concentration for χconn
q
.) If κQCD >
0, then for every δ > 0,
VarµQCD
 χconn
q

≤
Bχ(m)
κQCD NV ,
µQCD
χconn
q
(U) −⟨χconn
q
⟩
 ≥δ

≤2 exp
 −cχNV δ2
,
(27)
with volume-independent Herbst rate cχ :=
κQCD
2Bχ(m).
Proof. (1) Along any tangent vector η = (ηsp, ηtmp) ∈su(N)|E|, the link variations satisfy the exact
Hilbert–Schmidt isometries
∥dDsp[ηsp]∥2
HS = 1
2∥ηsp∥2
HS,
∥dD4[ηtmp]∥2
HS = ∥dN4[ηtmp]∥2
HS = 1
2∥ηtmp∥2
HS,
(28)
because forward and backward matrix blocks occupy disjoint off-diagonal positions and each con-
tributes 1
4∥ηe∥2
HS. Note also that for every λ ∈[0, 4] and m > 0,
λ2
m2 + λ2 ≤
16
m2 + 16,
λ2
(m2 + λ2)2 =
1
m2 + λ2 ·
λ2
m2 + λ2 ≤
16
m2(m2 + 16),
(29)
whence ∥G−∥2
op ≤
16
m2(m2+16), ∥G−∥HS = ∥DhopM∥HS ≤
√
2
m2
√
NV (since ∥Dhop∥HS =
√
2NV ), and
∥D3
hopM∥HS ≤
16
√
2
m2+16
√
NV .
Gradient of Im nq(U). Differentiating (4) and using Tr((dN4)G+) = 0 (odd–even parity) gives
dnq[η] =
1
NV
h
Tr
 (dN4[ηtmp])G−

−Tr
 GN4G dD[η]
i
.
For the base bound, ∥G−∥HS ≤
1
2m
√
NV and ∥GN4G∥HS ≤
1
m2
√
NV yield via (28) and orthogo-
nality of ηsp and ηtmp:
∥∇HS Im nq∥2
HS ≤
1
NV
"
1
2m4 + 1
2
 1
2m + 1
m2
2#
= Bbase
n
(m)
NV
.


8
LLUÍS ERIKSSON
For the O(m−8) cancelled bound, differentiate the exact identity Tr(N4Dhop) ≡0 from Theo-
rem 2.1(1):
Tr
 (dN4[ηtmp])Dhop + N4 dD[η]

= 0.
Adding
1
m2NV times this zero trace to dnq[η] and discarding even-parity terms (whose trace against
the odd-parity operator dD vanishes identically) gives
dnq[η] =
1
NV
h
Tr
 Atmp dN4[ηtmp]

−Tr
 Ball dD[η]
i
,
(30)
where Atmp := G−+
1
m2 Dhop = −1
m2 D3
hopM and Ball := (G+N4G+ −
1
m2 N4) + G−N4G−. Writing
G+ −1
mI =
1
mD2
hopM (with operator norm ≤
16
m(m2+16)) and using ∥N4∥HS =
1
√
2
√
NV together
with (29):
∥Atmp∥HS ≤
16
√
2
m2(m2 + 16)
√
NV ,
G+N4G+ −1
m2 N4

HS
=


G+ −1
mI

N4G+ + 1
mN4

G+ −1
mI

HS
≤
16
√
2
m2(m2 + 16)
√
NV ,
∥G−N4G−∥HS ≤∥G−∥2
op∥N4∥HS ≤
8
√
2
m2(m2 + 16)
√
NV ,
whence ∥Ball∥HS ≤
24
√
2
m2(m2+16)
√
NV .
Applying Cauchy–Schwarz and (28) to (30) yields spatial
bound
1
√
2∥Ball∥HS ≤
24
m2(m2+16)
√
NV and temporal bound
1
√
2(∥Atmp∥HS+∥Ball∥HS) ≤
40
m2(m2+16)
√
NV .
By Hilbert–Schmidt duality across the orthogonal subspaces ηsp ⊥ηtmp,
∥∇HS Im nq(U)∥2
HS ≤
242 + 402
m4(m2 + 16)2NV =
2176
m4(m2 + 16)2NV = Bcanc
n
(m)
NV
.
Gradient of χconn
q
(U). Differentiating (5) and discarding even-parity traces against odd-parity
variations yields
dχconn
q
[η] =
1
NV
h
Tr
 G−dD4[ηtmp]

−Tr
 GD4G dD[η]

−2 Tr
 GN4G dN4[ηtmp]

+ 2 Tr
 GN4GN4G dD[η]
i
.
For the O(m−4) base bound, ∥G−∥HS ≤
√
2
m2
√
NV , ∥GD4G∥HS, ∥GN4G∥HS ≤
1
√
2m2
√
NV , and
∥2GN4GN4G∥HS ≤
√
2
m3
√
NV give via (28) spatial coeﬀicient
1
2m2 +
1
m3 =
m+2
2m3 and temporal
coeﬀicient
1
m2 +
1
2m2 +
1
m2 +
1
m3 = 5m+2
2m3 , whose sum of squares is (m+2)2+(5m+2)2
4m6
= 13m2+12m+4
2m6
=
Bbase
χ
(m).
For the O(m−8) cancelled bound, differentiate the exact identity Tr(D4Dhop + N 2
4 ) = Tr(D2
4 +
N 2
4 ) ≡0 from Theorem 2.1(3) (using Tr(D4Dsp) = 0):
Tr
 Dhop dD4[ηtmp] + D4 dD[η] + 2N4 dN4[ηtmp]

= 0.
Adding
1
m2NV times this zero trace to dχconn
q
[η] and projecting each coeﬀicient onto its odd-parity
component yields
dχconn
q
[η] =
1
NV
h
Tr
 Atmp dD4[ηtmp]

−2 Tr
 Ball dN4[ηtmp]

+ Tr
 Csp dD[η]
i
,
(31)
where Csp := −
 G+D4G+ −
1
m2 D4

−G−D4G−+ 2
 GN4GN4G

odd. The first two terms satisfy
the same
24
√
2
m2(m2+16)
√
NV bound as Ball (since ∥D4∥HS =
1
√
2
√
NV ), while
 GN4GN4G

odd = G+N4G+N4G−+ G+N4G−N4G+ + G−N4G+N4G+ + G−N4G−N4G−.


QUARK-NUMBER SUSCEPTIBILITY AND BARYON-NUMBER FLUCTUATION BOUNDS
9
Each of the three single-G−terms has HS norm ≤∥G+∥2
op∥N4∥2
op∥G−∥HS ≤
√
2
m4
√
NV , and the
triple-G−term has HS norm ≤∥G−∥2
op∥N4∥2
op∥G−∥HS ≤
16
√
2
m4(m2+16)
√
NV . Hence ∥2(GN4GN4G)odd∥HS ≤
2
√
2(3m2+64)
m4(m2+16)
√
NV , giving
1
√
2∥Csp∥HS ≤24m2 + 6m2 + 128
m4(m2 + 16)
√
NV = 30m2 + 128
m4(m2 + 16)
√
NV ,
and for temporal links
1
√
2
 ∥Atmp∥HS + 2∥Ball∥HS + ∥Csp∥HS

≤16m2 + 48m2 + 30m2 + 128
m4(m2 + 16)
√
NV = 94m2 + 128
m4(m2 + 16)
√
NV .
Summing the squares yields ∥∇HSχconn
q
(U)∥2
HS ≤Bcanc
χ
(m)/(NV ), completing (25).
(2) Because nq(U) ∈iR and ⟨nq⟩= 0 by Theorem 2.1, ⟨|nq|2⟩= VarµQCD(Im nq). Applying the
Bakry–Émery Poincaré inequality to Im nq with (25) yields ⟨|nq|2⟩≤
Bn(m)
κQCDNV , so N2
f NV ⟨|nq|2⟩≤
N2
f Bn(m)
κQCD
(with NV cancelling identically). Inserting this into (9) establishes (26).
(3) Applying the Bakry–Émery Poincaré and Herbst inequalities to χconn
q
with (25) yields (27).
□
5. Certified 140-Digit Benchmarks and Diagnostics
All 24 benchmark rows across Tables 1–3 are computed in exact rational arithmetic (fractions.Fraction)
and cross-checked in 140-digit interval arithmetic (mpmath.iv, mp.mp.dps = mp.iv.dps = 140,
zero special functions, zero quadrature), with outward-rounded 6-decimal brackets [L, U] format-
ted via exact integer divmod.
Table 1. Certified exact rational 2D free staggered quark-number susceptibilities
χconn,2D
q
(m, Ns, Nτ) (Theorem 3.1(1)) vs. exact static-magnetic Matsubara envelopes
[Envlo, Envhi] (Theorem 2.1(4), D = 2).
Row
(m, Ns, Nτ)
Exact χconn,2D
q
Certified Bracket [L, U]
Envlo
Envhi
1
(0, 4, 4)
10/9
[1.111111, 1.111112]
0.222222
2.000000
2
(0, 6, 4)
22/25
[0.880000, 0.880000]
0.222222
2.000000
3
(0, 8, 4)
29/36
[0.805555, 0.805556]
0.222222
2.000000
4
(0, 12, 4)
58/75
[0.773333, 0.773334]
0.222222
2.000000
5
(0, 6, 6)
15/14
[1.071428, 1.071429]
0.060000
3.000000
6
(0, 12, 8)
5902284/7491169
[0.787898, 0.787899]
0.013840
4.000000
7
(1/2, 4, 4)
232/441
[0.526077, 0.526078]
0.163265
0.888889
8
(1/2, 6, 4)
4/9
[0.444444, 0.444445]
0.163265
0.888889
9
(1/2, 8, 6)
1609/7560
[0.212830, 0.212831]
0.037037
0.600000
10
(1, 6, 4)
34/243
[0.139917, 0.139918]
0.080000
0.222223
6. Reproducibility, Independent Verification, and Physical Scope
(1) Exact rational and 140-digit certification: Running certify_quark_number.py re-
generates data/certs_quark_number.json (all 24 rows of Tables 1–3) using exact rational
Chebyshev polynomials (fractions.Fraction) cross-checked at mp.mp.dps = mp.iv.dps
= 140 with zero special functions and zero numerical quadrature.


10
LLUÍS ERIKSSON
Table 2. Certified 1D anti-periodic SU(2) and SU(3) (Nf = 2) connected, discon-
nected, and full quark-number susceptibilities and exact color-confinement survival
ratios RN = χq,1D
2
/(Nf⟨χconn
q
⟩N) (Theorem 3.1(2)).
Row
(SU(N), m, Nτ)
Nf⟨χconn
q
⟩N
N 2
f NNτ⟨|nq|2⟩N
Full χq,1D
2
Ratio RN
1
(SU(2), 1/2, 4)
[0.883945, 0.883946]
[0.000000, 0.000000]
[0.883945, 0.883946]
[1.000000, 1.000000]
2
(SU(2), 1/2, 6)
[0.218626, 0.218627]
[0.000000, 0.000000]
[0.218626, 0.218627]
[1.000000, 1.000000]
3
(SU(2), 1, 4)
[0.041331, 0.041332]
[0.000000, 0.000000]
[0.041331, 0.041332]
[1.000000, 1.000000]
4
(SU(3), 1/2, 4)
[0.383508, 0.383509]
[0.106701, 0.106702]
[0.276806, 0.276807]
[0.721774, 0.721775]
5
(SU(3), 1/2, 6)
[0.063633, 0.063634]
[0.038934, 0.038935]
[0.024699, 0.024700]
[0.388147, 0.388148]
6
(SU(3), 1, 4)
[0.010614, 0.010615]
[0.008171, 0.008172]
[0.002443, 0.002444]
[0.230175, 0.230176]
Table 3. Certified 4D Bakry–Émery curvature κQCD, disconnected sandwich
width N2
f Bn(m)/κQCD (0 identically for SU(2)),
connected variance ceiling
NV VarµQCD(χconn
q
) ≤Bχ(m)/κQCD, Herbst rate cχ = κQCD/(2Bχ(m)), and
O(m−8) sharpening factor Gn := Bbase
n
(m)/Bn(m) (Theorem 4.1).
Row
(N, Nf, m, γ)
κQCD ≥
N 2
f Bn/κQCD ≤
NV Var(χconn
q
) ≤
cχ ≥
Gain Gn ≥
1
(3, 2, 3, 1/200)
0.695555
0.247185
0.154815
3.229681
1.041187×
2
(3, 2, 5, 1/200)
0.900000
0.009206
0.011695
42.753949
5.117934×
3
(3, 2, 8, 1/200)
0.999375
0.000333
0.000391
1279.200000
38.235294×
4
(3, 2, 10, 1/100)
0.670000
0.000097
0.000112
4482.337615
114.400735×
5
(3, 2, 12, 1/100)
0.689722
0.000024
0.000028
18383.829090
294.117647×
6
(3, 4, 8, 1/200)
0.858750
0.001547
0.000455
1099.200000
38.235294×
7
(2, 2, 5, 1/100)
0.280000
0.000000
0.037591
13.301228
5.117934×
8
(2, 2, 10, 1/100)
0.410000
0.000000
0.000183
2742.923018
114.400735×
m
RN
0.0
0.5
1.0
1.5
0.0
0.25
0.50
0.75
1.00
—
SU(2) (R2 ≡1)
—
SU(3), Nτ = 4
—
SU(3), Nτ = 6
(a) 1D Nf = 2 confinement survival RN
m
log10(N 2
f Bn/κ)
3
5
8
10
12
-5
-4
-3
-2
-1
0
294×
—
Naive O(m−2)
—
Cancelled O(m−8)
(b) 4D SU(3) sandwich width (γ =
1
200)
Figure 1. Diagnostic benchmarks for Theorems 3.1 and 4.1. (a) Exact 1D Nf = 2
confinement survival ratio RN = χq,1D
2
/(Nf⟨χconn
q
⟩N): SU(2) remains identically 1
by pseudoreality, while SU(3) plunges like 9/(2c) as O(c−2) cancels identically to the
three-quark baryon threshold O(c−3). (b) Log-scale 4D SU(3) (Nf = 2, γ = 1/200)
disconnected sandwich ceiling N2
f Bn(m)/κQCD comparing the naive O(m−2) bound
against the trace-cancelled O(m−8) bound (> 294.1× sharper at m = 12).


QUARK-NUMBER SUSCEPTIBILITY AND BARYON-NUMBER FLUCTUATION BOUNDS
11
(2) Independent 4/4 numerical and 4D SU(3) finite-difference verification:
Run-
ning pytest -q tests/test_quark_number.py passes all 4/4 tests: (i) direct 2D ma-
trix inversion for all 10 Table 1 rows (including chiral m = 0) to < 10−12; (ii) 25,000-
sample Haar Monte Carlo for 1D SU(2)/SU(3) Nf = 2 connected, disconnected, and full
susceptibilities; (iii) exact 4D SU(2) pseudoreality (|nq(U)| < 10−14), 4D SU(3) static-
magnetic chiral m = 0 susceptibility matching (10) to < 10−12, exact 4D trace identities
Tr(N4Dhop) = Tr(D2
4 + N 2
4 ) = 0 (< 10−13), and central finite-difference 4D SU(3) link
gradients matching the subtracted O(m−4) operators in (30) and (31) to < 10−10; and (iv)
independent 100-digit Matsubara recomputation.
(3) Standalone zero-axiom Lean 4.36.0 checking: Running generate_lean.py followed
by lean -DwarningAsError=true on lean/QuarkNumberCerts.lean passes with 0 warn-
ings, 0 sorry, and 0 axioms across all 4 theorems (#print axioms reports does not
depend on any axioms for every theorem). We explicitly state the formalization bound-
ary: QuarkNumberCerts.lean mechanically certifies all 24 exported discrete inequalities
across Tables 1–3 via definitional reflection (rfl), whereas the analytic derivations of The-
orems 2.1, 3.1, and 4.1 are proved in Sections 2–4.
(4) Physical scope boundaries: Theorem 2.1(1)–(3) holds at every β ≥0 and Nf ∈Z≥0
(unrooted staggered fields; physical two-flavor QCD uses Nf = 2 unrooted staggered fields
corresponding to 8 continuum tastes, or rooted determinants outside this paper’s scope).
The m = 0 Matsubara floor in Theorem 2.1(4) requires static temporal gauge links UD = IN,
and Theorem 3.1 treats 2D free and 1D interacting rings without transverse magnetic gluons.
Theorem 4.1 requires the strong-coupling heavy-quark Bakry–Émery positivity condition
κQCD > 0 (γ < 1/48 at Nf = 0, m ≳2), lying outside the weak-coupling continuum chiral-
crossover regime; extending volume-independent non-perturbative concentration bounds
into weak coupling remains open.
References
[1] C. R. Allton, S. Ejiri, S. J. Hands, O. Kaczmarek, F. Karsch, E. Laermann, and C. Schmidt. Equation of state
for two flavor QCD at nonzero chemical potential. Physical Review D, 68(1):014507, 2003.
[2] Dominique Bakry, Ivan Gentil, and Michel Ledoux. Analysis and Geometry of Markov Diffusion Operators.
Springer, 2014.
[3] A. Bazavov et al. Fluctuations and correlations of net baryon number, electric charge, and strangeness: A
comparison of lattice QCD results with the hadron resonance gas model. Physical Review D, 86(3):034509, 2012.
[4] Neven Bilić and Krešimir Demeterfi. One-dimensional QCD with finite chemical potential. Physics Letters B,
212(1):83–87, 1988.
[5] Szabolcs Borsányi, Zoltán Fodor, Sándor D. Katz, Stefan Krieg, Claudia Ratti, and Kálmán Szabó. Fluctuations
of conserved charges at finite temperature from lattice QCD. Journal of High Energy Physics, 2012(1):138, 2012.
[6] Christof Gattringer and Christian B. Lang. Quantum Chromodynamics on the Lattice: An Introductory Presen-
tation. Springer, 2010.
[7] Rajiv V. Gavai and Sourendu Gupta. Quark number susceptibilities, strangeness and dynamical confinement.
Physical Review D, 64(7):074506, 2001.
[8] Steven Gottlieb, W. Liu, D. Toussaint, R. L. Renken, and R. L. Sugar. Quark-number susceptibility of high-
temperature QCD. Physical Review Letters, 59(20):2247–2250, 1987.
[9] P. Hasenfratz and F. Karsch. Chemical potential on the lattice. Physics Letters B, 125(4):308–310, 1983.
[10] J. B. Kogut, M. A. Stephanov, D. Toublan, J. J. M. Verbaarschot, and A. Zhitnitsky. QCD-like theories at finite
baryon density. Nuclear Physics B, 582(1–3):477–513, 2000.
[11] John Kogut and Leonard Susskind. Hamiltonian formulation of Wilson’s lattice gauge theories. Physical Review
D, 11(2):395–408, 1975.
[12] Michel Ledoux. The Concentration of Measure Phenomenon. American Mathematical Society, 2001.
[13] István Montvay and Gernot Münster. Quantum Fields on a Lattice. Cambridge University Press, 1994.
[14] L. Ravagli and J. J. M. Verbaarschot. QCD in one dimension at nonzero chemical potential. Physical Review D,
76(5):054506, 2007.
[15] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.


12
LLUÍS ERIKSSON
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science
URL: https://airr.science/papers/ARR-2026-14G2EYY2E18GJ8XA/
