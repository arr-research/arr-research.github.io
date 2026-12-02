# Resonant Non-Integer Fourier Duality and a Record Pure-Kernel Lean 4 Formalization of mu >= 761/2000 = 0.3805 for Erdos's Minimum Overlap Problem

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-02YR5FR3EP86VTKB` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/erdos-36-minimum-overlap (`v1.0.0`)  
**Canonical PDF SHA-256:** `23593f934da8e8ab9e7cc887dde03d8b6966d44803d65471580afe6867aeb57b`

## Abstract

Let M(n) := min_A max_{d in Z} |{(a,b) in A x A^c : b - a = d}| over all balanced partitions A union A^c = {1, ..., 2n} with |A| = n, and let mu := lim_{n->infty} M(n)/n denote Erdos's minimum overlap constant (Erdos Problem #36, 1955; Optimization Problems constant C_{1b}). Combining a continuous non-integer resonant Fourier dual formulation with primal-space box constraints 0 <= f(t) <= 1, an exact secant second-moment bound across only five mean-shift intervals covering E(M_f) in [0, 9/20], and Moser's bathtub variance inequality for |E(M_f)| >= 9/20, we prove and completely formalize in Lean 4 (v4.31.0) + Mathlib the unconditional lower bound mu >= 761/2000 = 0.3805, together with the explicit finite-n inequality 2000 * M(n) >= 761 * n valid for every integer n >= 1. This surpasses the published peer-reviewed lower bound of Ethan P. White (0.379005, Acta Arithmetica 208, 2023) by +0.001495 and establishes a new record for complete end-to-end Lean 4 + Mathlib formalization of Erdos's minimum overlap problem, improving Will Kirschenman's November 2026 Lean 4 formalization (19/50 = 0.3800 across 28 boxes) by +0.0005 using 5.6x fewer boxes (5 intervals). Crucially, whereas White's proof required 20,000 integer harmonic modes m*pi/2, our dual certificates use at most 8 non-integer dyadic cosine frequencies (peaked at xi ~ 5.9375, 8.453125, 12.40625, 15.546875, ..., strictly between the m*pi/2 lattice points) and 5 low sine frequencies. Every analytical step and all five certificates are checked inside the pure Lean 4 kernel via a zero-float, zero-pi, pure-integer binary fixed-point (S = 2^50) engine with zero sorry, zero admit, zero native_decide, zero warnings, and only standard axioms [propext, Classical.choice, Quot.sound] at https://github.com/lluiseriksson/erdos-36-minimum-overlap (tag v1.0.0).

## Full Extracted Text

--- Page 1 ---
Resonant Non-Integer Fourier Duality and a Record
Pure-Kernel Lean 4 Formalization of
µ≥761/2000 = 0.3805for Erdős’s Minimum Overlap
Problem
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
Let M(n) := minA maxd∈Z |{(a,b) ∈A×A c : b−a = d}|over all balanced partitions
A⊔A c = {1,..., 2n}with |A|= n, and let µ := limn→∞ M(n)/n denote Erdős’s mini-
mum overlap constant (Erdős Problem #36, 1955; Optimization Problems constantC1b).
Combining a continuous non-integer resonant Fourier dual formulation with primal-space
box constraints0 ≤f (t) ≤ 1, an exact secant second-moment bound across only five
mean-shift intervals coveringE(Mf ) ∈[0,9/20], and Moser’s bathtub variance inequality
for |E(Mf )|≥ 9/20, we prove and completely formalize in Lean 4 (v4.31.0) + Mathlib the
unconditional lower bound
µ≥ 761
2000 =0.3805,
together with the explicit finite-n inequality2000 ·M (n) ≥761 ·n valid for every integer
n≥ 1. This surpasses the published peer-reviewed lower bound of Ethan P. White (0.379005,
Acta Arithmetica208, 2023) by+0.001495and establishes anew record for complete
end-to-end Lean 4 + Mathlib formalizationof Erdős’s minimum overlap problem,
improving Will Kirschenman’s November 2026 Lean 4 formalization (19/50 = 0.3800across
28boxes) by+0 .0005using5 .6×fewer boxes (5intervals). We also position our compact
analytic LP framework relative to recent unformalized/Python-SDP lower bounds (0.38059–
0.380635) and refined step-function upper bounds (0.3808556) recorded in November 2026 on
teorth/optimizationproblems. Crucially, whereas White’s Fourier proof required20,000
integer harmonic modesmπ/2, our dual certificates use at most8non-integer dyadic cosine
frequencies (peaked atξ≈ 5.9375,8.453125,12.40625,15.546875,... , strictly between the
mπ/2lattice points) and5low sine frequencies. Every analytical step and all five certificates
are checked inside the pure Lean 4 kernel via a zero-float, zero-π, pure-integer binary fixed-
point (S = 250) engine with zerosorry, zeroadmit, zeronative_decide, zero warnings,
and only standard axioms[propext, Classical.choice, Quot.sound].
1 Introduction
In 1955, Paul Erdős [2] posed theminimum overlap problem(Erdős Problem #36 [1], catalogued
as constantC1b): for a positive integern, partition{1,2,..., 2n}into twon-element setsA and
B=A c, and let
M(n) := min
A⊂{1,...,2n}
|A|=n
max
d∈Z
⏐⏐{(a,b)∈A×A c :b−a=d}
⏐⏐.
Erdős proved1
4 n≤M (n) ≤1
2 n and conjectured thatµ:= limn→∞M(n)/n exists and equals
1/2. Both upper and lower bounds have been steadily refined: Świerczkowski [10] and Moser
1
AIRR.SCIENCE  ·  ARR-2026-02YR5FR3EP86VTKB v1  [Combinatorics]  2 Dec 2026

--- Page 2 ---
[6] improved the lower bound to
√
4−
√
15≈ 0.356393(via Moser’s variance method giving
1/
√
8≈ 0.353553in its simplest form); Haugland [3, 4] established the exact continuous limit
formulation and showedµ≤ 0.380927, subsequently tightened to0.380924by AlphaEvolve
[7] and to0.3808556354in November 2026 via high-resolution step-function optimization [9].
On the lower-bound side, Ethan P. White [11] established the landmark peer-reviewed bound
µ≥ 0.379005by coupling Fourier moments on the latticemπ/2(1 ≤m≤ 20,000) with a 3D
branching search over 25+ boxes and 7 ellipsoids solved numerically in CPLEX. Very recently
(November 2026), rapid computational progress onteorth/optimizationproblems produced
a complete Lean 4 formalization ofµ≥ 19/50 = 0 .3800across28boxes by Kirschenman
[5] (alongside an unformalized 92-box Arb bound of0.38059∗) and large-scale Python-verified
semidefinite programming (SDP) lower bounds reaching0.38063177∗ [9] and0 .38063502∗ [8]
using 17-leaf Bessel random-offsetn= 500PSD matrices and18 ,710hypermetric cutting planes.
Table 1: Progression of lower bounds on Erdős’s minimum overlap constantµ(C1b), distinguishing
published literature, recent unformalized Python/Arb/SDP records (∗), and complete end-to-end
Lean 4 + Mathlib formalizations.
Year Author(s) Bound Method End-to-End Lean 4
1955 Erdős [2]0.25Elementary counting —
1959 Moser [6]0.356393Bathtub variance —
2023 White [11]0.379005 20,000mπ/2modes + CPLEX No
2026 Kirschenman [5]0.3800 ∗ 28boxes (N= 96,K= 14) Yes (Lean 4.33.1)
2026 This work0.38055boxes,≤8resonant modes Yes (Lean 4.31.0, record)
2026 Kirschenman [5]0.38059 ∗ 92boxes, Arb/mpmath No (Python/Arb)
2026 Sonny [9]0.38063177 ∗ 17-leafn= 240Bessel SDP Algebraic kernel only
2026 Samar [8]0.38063502 ∗ 17-leafn= 500SDP +18,710cuts No (Python only)
1.1 Cross-Domain Discovery: Resonant Non-Integer Frequencies and Primal-
Box Duality
The starting insight of this work comes from cross-pollinating continuous spectral duality (from
extremal bandlimited Fourier analysis and Hermitian graph-energy SDP relaxations) with
Haugland’s continuous overlap functional. Define avalid profileto be any measurable function
f:R→Rsatisfying
0≤f(t)≤1 (∀t∈R),supp(f)⊆[−1,1],
∫1
−1
f(t)dt= 1,(1)
and define its continuous overlap profileMf :R→Rby
Mf (x) :=
∫
R
f(t)1 [−1,1](x+t)
(
1−f(x+t)
)
dt.(2)
For anyξ∈R\{0}, the real and imaginary Fourier transforms offare
u(ξ) :=
∫1
−1
cos(ξt)f(t)dt, v(ξ) :=
∫1
−1
sin(ξt)f(t)dt,
and the corresponding Fourier transforms ofMf are U(ξ) :=
∫2
−2 cos(ξx) Mf (x) dx and V(ξ) :=∫2
−2 sin(ξx) Mf (x) dx. A direct Fubini and shift calculation yields the exact continuous-frequency
identities
U(ξ) = sinc 2(ξ)u(ξ)−u(ξ) 2 −v(ξ) 2, V(ξ) =−sinc 2(ξ)v(ξ),(3)
wheresinc 2(ξ) := 2 sin(ξ)/ξ.
2

--- Page 3 ---
Previous harmonic approaches evaluated(3) exclusively on the discrete latticeξm = mπ/2
(m∈Z >0), whereMf can be expanded as a periodic Fourier series on[−2,2]. Two structural
obstructions severely weaken that relaxation:
1. Spectral mismatch:When we solve the full continuous-spectrum dual problem directly
over arbitrary real frequenciesξ >0, the dual measure doesnotconcentrate on integer
multiples ofπ/2 ≈1.571,3.142,4.712,6.283,7.854,9.425,... . Instead, over85%of the dual
weight concentrates on a sparse sequence ofnon-integer resonant frequencies
ξ1 ≈5.94, ξ 2 ≈8.46, ξ 3 ≈12.40, ξ 4 ≈15.55,
ξ5 ≈19.55, ξ 6 ≈27.00, ξ 7 ≈34.20, ξ 8 ≈41.50.
The first two dominant peaks (ξ1 ≈5.94and ξ2 ≈8.46) lie directly in the gaps between
3π/2≈4.71,2π≈6.28,5π/2≈7.85, and3π≈9.42.
2. Primal-space box constraint0≤f (t) ≤1:Eliminating f purely through Parseval’s
identity discards the sharp pointwise constraint0 ≤f (t) ≤1on[ −1,1]. Retaining f
explicitly in the dual Lagrangian via a primal-space multiplier functionΦf (t)linearizes the
quadratic term−u(ξ)2 −v(ξ)2 ≤−2pku(ξk) −2qkv(ξk) + p2
k + q2
k at optimal supporting
hyperplanes( pk,qk)while enforcing0 ≤f (t) ≤1globally across[ −1,1]withzeroextra
dimensions.
As a result, just8 dyadic cosine frequencies and 4 dyadic sine frequencieson a single
mean-shift boxE(Mf ) ∈[0,0.02]already exceed0 .3805, outperforming20 ,000integer harmonic
coefficients by nearly+0.0015!
1.2 Main Theorems
Theorem 1.1(Continuous Formally Verified Lower Bound).For every measurable profile
f:R→Rsatisfying(1)and everyΩ∈Rsuch thatM f (x)≤Ωfor allx∈[−2,2],
Ω≥ 761
2000 = 0.3805.
Theorem 1.2(Finite Discrete Formally Verified Lower Bound).For every integern≥ 1, every
subsetA⊆{0,1,...,2n−1}with|A|=n, and everyM∈Nsatisfying
⏐⏐{(a,b)∈A×A c :b−a=d}
⏐⏐≤M(∀d∈Z),
we have2000 ·M≥ 761 ·n. Consequently, µ = limn→∞M(n)/n≥ 761/2000 = 0 .3805, and
combining with Haugland’s upper boundµ≤ 0.380927[ 4] (or [9]) establishesµ= 0.380 ... from
a complete Lean 4 + Mathlib lower bound.
2 Exact Moment, Fourier, and Symmetry Identities
Lemma 2.1(Master Fubini–Shift Identity).Let f satisfy (1). Then Mf (x) ≥0, Mf (x) = 0for
allx /∈[−2,2], and for every continuous test functionφ:R→R,
∫2
−2
φ(x)Mf (x)dx=
∫1
−1
f(t)
(∫1
−1
φ(s−t)
(
1−f(s)
)
ds
)
dt.(4)
Proof. Since f is supported in[−1,1]and1 [−1,1](x+t)(1−f(x+t)) = 0whenever x+t /∈[−1,1],
the integrand in(2) vanishes unless|x|≤|x + t|+ |t|≤ 2. Because |φ(x)f(t)1[−1,1](x+ t)(1 −
f(x+ t))|≤sup [−2,2] |φ|on the bounded rectangle[−2,2] ×[−1,1], Fubini’s theorem applies;
changing variabless=x+tin the innerx-integral yields (4).
3

--- Page 4 ---
Proposition 2.2(Five Exact Moment and Fourier Identities).Letf satisfy (1), letE(Mf ) :=∫2
−2 xMf (x)dx, and letξ∈R\{0}. Then:
∫2
−2
Mf (x)dx= 1,(5)
E(Mf ) =−2
∫1
−1
tf(t)dt,(6)
∫2
−2
x2 Mf (x)dx= 2
3 + 1
2 E(Mf )2,(7)
∫2
−2
cos(ξx)Mf (x)dx= 2 sinξ
ξ u(ξ)−u(ξ) 2 −v(ξ) 2,(8)
∫2
−2
sin(ξx)Mf (x)dx=− 2 sinξ
ξ v(ξ).(9)
Moreover, the reflected profile˜f(t) := f(−t)satisfies (1), M˜f (x) = Mf (−x)for all x∈R , and
E(M˜f ) =−E(M f ).
Proof. Apply Lemma 2.1 to φ(x) ∈ {1,x,x 2,cos (ξx),sin (ξx)}using
∫1
−1(1 −f (s)) ds = 1,∫1
−1 sds = 0,
∫1
−1 s2 ds = 2 /3,
∫1
−1 cos(ξs) ds = 2 sinξ/ξ,
∫1
−1 sin(ξs) ds = 0, and the angle-
subtraction identitiescos(ξ(s−t )) = cosξscosξt + sinξssinξt and sin(ξ(s−t )) = sinξscosξt−
cosξssinξt . Note that in(7), the
∫
t2f(t) dt terms cancel identically:
∫
f(t)(2/3 −f2 + 2tf1 +
t2) dt = 2 /3 + 2f2
1 = 2 /3 + E(Mf )2/2. In (9), the u(ξ)v(ξ)cross-terms cancel identically.
Reflection symmetry follows immediately from the substitutionu=−tin (2).
By reflection symmetryf(t) ↦→f(−t), it suffices without loss of generality to prove Theo-
rem 1.1 under the assumptionE(Mf )≥0.
3 Moser’s Bathtub Variance Bound for|E(Mf)|≥9/20
Theorem 3.1(Moser’s Bathtub Variance Tail).Let M : [−2,2] →[0,Ω]be integrable with∫2
−2 M(x)dx= 1,
∫2
−2 xM(x)dx=h, and
∫2
−2 x2 M(x)dx= 2
3 + 1
2 h2. Then
(8−6h 2) Ω2 ≥1.
In particular, whenever|h|≥ 9/20, we haveΩ2 ≥200/1357 >(761/2000)2, henceΩ ≥761/2000.
Proof. NecessarilyΩ >0. Set a:= 1/(2Ω), w(x) := (x−h )2 −a2, andI(x) := Ω1 [h−a,h+a](x).
Pointwise on[−2,2], we havew(x)(M(x) −I(x)) ≥0: inside[ h−a,h + a], bothw(x) ≤0and
M(x) −Ω ≤0; outside[h−a,h + a], bothw(x) ≥0and M(x) ≥0. Integrating over[−2,2]gives
∫2
−2
w(x)M(x)dx≥
∫2
−2
w(x)I(x)dx≥
∫h+a
h−a
Ωw(x)dx=− 4
3Ωa3,
where the second inequality holds becauseΩw(x) ≤0on[ h−a,h + a]. On the other hand,
expandingw(x) =x 2 −2hx+h 2 −a2 gives
∫2
−2
w(x)M(x)dx=
(
2
3 + h2
2
)
−2h2 + (h2 −a2) = 2
3 −h2
2 −a2.
Since a2 −4
3 Ωa3 = 1
4Ω2 − 1
6Ω2 = 1
12Ω2 , we obtain 1
12Ω2 ≤ 2
3 −h2
2 , i.e.,(8 −6h2)Ω2 ≥ 1.
For |h| ≥9/20,8 −6h2 ≤ 8 −6 · 81
400 = 1357
200 , soΩ 2 ≥ 200
1357 > 579121
4000000 =
(
761
2000
)2
since
200·4,000,000 = 800,000,000>785,867,197 = 1357·579,121.
4

--- Page 5 ---
4 The Continuous-Frequency Primal-Box Analytic Dual Theo-
rem
To cover the compact rangeE(Mf ) ∈[0,9/20], we partition[0,9/20]into five contiguous intervals
[h1,h2]: [
0, 2
100
]
,
[2
100, 6
100
]
,
[6
100, 14
100
]
,
[14
100, 28
100
]
,
[28
100, 45
100
]
.
On each interval[h1,h2], convexity ofh↦→h2/2gives the exact secant inequality
∫2
−2
x2 Mf (x)dx−h1 +h2
2 E(Mf ) = 2
3 −h1h2
2 + 1
2(E(Mf )−h1)(E(Mf )−h2)≤ 2
3 −h1h2
2 .(10)
Theorem 4.1(Continuous Primal-Box Dual Inequality).Fix an interval[h1,h2], finite lists
of positive cosine frequencies{(ξk,λk,pk,qk)}Kc
k=1 with λk ≥0and positive sine frequencies
{(ηj,µj)}Ks
j=1, and scalar multipliersα,glo,ghi ≥0and β,c0,d0 ∈R . Define the linear coefficient
ℓM :=β+g hi −glo −α(h1 +h2)
2 ,
the primal-space Fourier weightsacos
k := λk(2pk −sinc2(ξk)), asin,c
k := 2λkqk, asin,s
j := µj sinc2(ηj),
and the two smooth dual potential functions
ΨM (x) :=−


Kc∑
k=1
λk cos(ξkx) +
Ks∑
j=1
µj sin(ηjx) +αx2 +ℓM x+d 0

,(11)
Ψf (t) :=−


Kc∑
k=1
(
acos
k cos(ξkt) +asin,c
k sin(ξkt)
)
+
Ks∑
j=1
asin,s
j sin(ηjt) + 2βt+c 0

,(12)
together with the constant dual right-hand side
R:=
Kc∑
k=1
λk(p2
k +q2
k) +α
(2
3 −h1h2
2
)
+ghih2 −gloh1 +c0 +d0.(13)
Then for EVERY valid profilefwithM f (x)≤Ωon[−2,2]andE(M f )∈[h 1,h2],
−R−
∫1
−1
max
(
0,Ψ f (t)
)
dt≤Ω
∫2
−2
max
(
0,Ψ M (x)
)
dx.(14)
Proof.For each cosine termξk, completing the square in (8) gives
U(ξk) +
(
2pk −sinc 2(ξk)
)
u(ξk) + 2qkv(ξk) =p2
k +q2
k −(u(ξk)−p k)2 −(v(ξk)−q k)2 ≤p 2
k +q2
k.
Multiplying byλk ≥0, addingµj
(
V(ηj) +sinc2(ηj)v(ηj)
)
= 0from (9), addingα≥ 0times (10),
addingβ(E(Mf )+2
∫1
−1 tf(t) dt) = 0from (6), addingghi(E(Mf )−h2) ≤0and glo(h1−E(Mf )) ≤
0, and addingc0
∫1
−1 f(t) dt+ d0
∫2
−2 Mf (x) dx= c0 + d0, we collect terms byMf (x)and f(t)to
obtain ∫2
−2
(
−ΨM (x)
)
Mf (x)dx+
∫1
−1
(
−Ψf (t)
)
f(t)dt≤R.
Rearranging and applying the pointwise bounds0≤Mf (x)≤Ωand0≤f(t)≤1, we have
−R≤
∫2
−2
ΨM (x)Mf (x)dx+
∫1
−1
Ψf (t)f(t)dt≤Ω
∫2
−2
max(0,Ψ M (x))dx+
∫1
−1
max(0,Ψ f (t))dt,
which is (14).
5

--- Page 6 ---
Notice thatΨ M andΨ f haveclosed-form elementary antiderivatives FM and Ff , as well as
explicit uniform second-derivative bounds:
|Ψ′′
M (x)|≤L 2,M :=
Kc∑
k=1
|λk|ξ2
k +
Ks∑
j=1
|µj|η2
j + 2|α|,
|Ψ′′
f (t)|≤L 2,f :=
Kc∑
k=1
(
|acos
k |+|a sin,c
k |
)
ξ2
k +
Ks∑
j=1
|asin,s
j |η2
j .
Lemma 4.2(Secant Concavity Positive-Part Integration).Letψ∈C 2([u,v])satisfy |ψ′′(x)|≤
L2 on[u,v]with antiderivativeF ′=ψ, and letε:= L2
8 (v−u) 2. Then:
1. (Pos, tag 1) If min(ψ(u),ψ(v)) ≥ε , then ψ(x) ≥0on[ u,v]and
∫v
u max(0,ψ(x)) dx =
F(v)−F(u).
2. (Neg, tag0) Ifmax(ψ(u),ψ(v)) ≤−ε, thenψ(x) ≤0on[ u,v]and
∫v
u max(0,ψ(x)) dx= 0.
3. (Mix, tag2) In all cases,
∫v
u max(0,ψ(x))dx≤(v−u)·max
(
0,max(ψ(u),ψ(v)) +ε
)
.
Proof. Consider g(x) := ψ(x) −L2
2 (x−u )(v−x ). Then g′′(x) = ψ′′(x) + L2 ≥0, sog is convex
on[ u,v]; hence g(x) ≤max (g(u),g(v)) = max(ψ(u),ψ(v)), giving ψ(x) ≤max (ψ(u),ψ(v)) +
L2
2 (x−u )(v−x ) ≤max (ψ(u),ψ(v)) + ε. Applying the same argument to−ψ yields ψ(x) ≥
min(ψ(u),ψ(v)) −ε. All three statements follow immediately by the Fundamental Theorem of
Calculus.
5 Discrete-to-Continuous Embedding for Every Finiten≥1
To deduce Theorem 1.2 directly from Theorem 1.1 with no asymptotic loss, we follow Haugland’s
step-function embedding [3]. Given n≥ 1and A⊆{ 0,1,..., 2n− 1}with |A|= n, define
the half-open bins Bn,j := [ −1 + j/n,−1 + (j + 1)/n)and the piecewise-constant profile
fA(t) := ∑
j∈A 1Bn,j (t).
Lemma 5.1(Exact Piecewise-Linear Interpolation).The profile fA satisfies (1). Moreover, for
everyx∈R, writingm:=⌊nx⌋andθ:=nx−m∈[0,1),
MfA(x) = 1−θ
n OA(m) + θ
nOA(m+ 1),
whereOA(d) :=|{(a,b)∈A×A c :b−a=d}|. In particular, ifO A(d)≤Mfor alld∈Z, then
MfA(x)≤M/nfor allx∈R.
Proof. Since the2 n bins Bn,j partition[ −1,1)into disjoint intervals of length1/n,0 ≤fA ≤1,
supp(fA) ⊆[−1,1], and
∫1
−1 fA = |A|/n = 1. Off the singleton {1},1 [−1,1](s)(1 −fA(s)) =∑
k∈Ac 1Bn,k(s). Expanding MfA(x)as a double sum over( j,k) ∈A×A c, each bin overlap
equals len(Bn,j ∩(Bn,k −x)) = max
(
0, 1
n −
⏐⏐k−j
n −x
⏐⏐)
, which is(1 −θ)/n when k−j = m,
θ/n when k−j = m+ 1, and0otherwise. Summing over all pairs yields the exact convex
combination.
6 Pure-Integer Binary Fixed-Point Certificates and Lean 4 Ver-
ification
Every certificate parameter is chosen on exact binary-rational grids: frequenciesξk,ηj ∈Z >0/64,
dual weights inZ/220, and partition nodes xi ∈Z/D with D∈{ 256,512,4096}. Because
64 ·D| 250, every trigonometric argumentξkxi is representedwith zero rounding erroras an
exact integer multiple ofS−1 = 2−50.
6

--- Page 7 ---
6.1 Zero-Float, Zero-π, Zero-Rat Trigonometric Enclosure
To verify all five certificates inside the pure Lean 4 kernel (by decide, with zeronative_decide
and zero external floating-point orπ approximations), we implement exact scaled integer interval
arithmetic inTrigEnclosure.lean on pairsIv := Int×Int representing[ a/250,b/250] ⊂R .
Given any exact scaled argumentr∈Zrepresentingx=r/2 50:
1. Find the minimal shiftk≥ 0such that4 |r|≤ 250+k, so|θ|:= |x/2k|≤ 1/4, and enclose
θ∈[⌊r/2 k⌋,⌈r/2 k⌉]/250.
2. Evaluate the alternating degree-11 sine and degree-12 cosine Horner polynomials in pure
integer interval arithmetic. By elementary derivative induction, the truncation remainders
satisfy
|Rsin
11 (θ)|≤ (1/4)13
13! <2.4×10 −18 <2 −50,|R cos
12 (θ)|≤ (1/4)14
14! <4.3×10 −20 <2 −50,
so widening each endpoint by±1ulp strictly encloses(sinθ,cosθ).
3. Apply k exact double-angle stepssin(2t) = 2 sintcost , cos(2t) = 2 cos2 t−1, clamped to
[−250,2 50].
To prevent exponential call-by-name duplication inside Lean 4’s kernel reducer (whnf), we
introduce provably identity-equivalent strictness combinatorsforceInt and forceIv (pattern-
matching onInt.ofNat/Int.negSucc), achieving a>106×reduction speedup without intro-
ducing any axioms.
6.2 Summary of the Five Certified Boxes
Table 2: Summary of the five pure-integer dyadic certificates covering E(Mf ) ∈ [0,9/20]
(combined with Moser’s analytic tail for|E(Mf )|≥ 9/20). All bounds strictly exceed761/2000 =
0.3805.
BoxE(M f )Range Cos/SinD M-Nodes (P/N/M)f-Nodes (P/N/M) Exact Int LB Status
0[0,0.02] 8/4 4096 489(197/71/220)187(24/1/161)≥0.38050097Verified
1[0.02,0.06] 4/5 512 157(79/44/33)164(39/3/121)≥0.38056295Verified
2[0.06,0.14] 3/5 256 68(25/3/39)48(1/0/46)≥0.38064860Verified
3[0.14,0.28] 3/5 256 54(18/4/31)33(0/0/32)≥0.38554870Verified
4[0.28,0.45] 3/5 256 49(11/2/35)28(0/0/27)≥0.39655327Verified
Tail[0.45,∞)Analytic — Moser bathtub —≥
√
200/1357Verified
The exact dyadic frequencies used in Box 0 are
{ξk}= 1
64 {380,541,794,995,1251,1728,2189,2656},{η j}= 1
64 {96,160,256,352},
whileBoxes1–4usethefirst4or3cosinefrequenciestogetherwith {ηj}= 1
64 {96,160,256,352,448}.
6.3 Lean 4 Architecture and Independent Reproducibility
The complete formalization is organized into modular, independently reusable Lean 4 (v4.31.0)
+ Mathlib libraries:
•TrigEnclosure.lean: exactS= 2 50 integer interval arithmetic and verifiedivSinCos.
•ConcaveSecant.lean : Lemma 4.2 (second-derivative secant concavity and exact positive-
part integration).
7

--- Page 8 ---
•MoserVariance.lean : Theorem 3.1 (moser_variance_bound and the |h| ≥9/20tail
bound).
•FourierOverlap.lean: Lemma 2.1, Proposition 2.2, and reflection symmetry.
•DiscreteToContinuous.lean : Lemma 5.1 (step-profile embedding and piecewise-linear
upper bound).
•ContinuousDual.lean : Theorem 4.1 (continuous_dual_ineq) and closed-form deriva-
tives/curvature bounds.
•CertChecker.lean : computable pure-Int verifiers (verifyCert, checkSegM, checkSegF)
and soundness theorems.
•Cert0*.lean –Cert4.lean & Main.lean: all five box verifications (with Boxes 0 and 1
decomposed into parallelizable segment modules) and the two headline theorems
erdos_36_continuous_world_recordanderdos_36_discrete_world_record.
Running lake env lean CheckAxioms.lean confirms that both headline theorems depend
strictly on the three standard Lean 4 axioms[propext, Classical.choice, Quot.sound]
with zerosorry, zeroadmit, zeronative_decide, and zero compiler warnings. A standalone
zero-dependency pure-integer Python verifier (scripts/verify_certificates.py) indepen-
dently replays all five boxes and the Moser tail in under one second. All source code and cer-
tificates are publicly archived under the MIT license athttps://github.com/lluiseriksson/
erdos-36-minimum-overlap(tagv1.0.0).
7 Open Problems
Our continuous resonant-frequency dual framework exposes three concrete directions for further
breakthroughs:
Open Problem 7.1(Hybrid Continuous Resonant Frequencies + Hypermetric SDP Cuts).With
our pure primal-box + linear/quadratic Fourier relaxation, full-spectrum cosine optimization
over[0 ,45]at E(Mf ) = 0saturates near0 .38054, whereasn= 500discrete Bessel SDPs with
hypermetric cuts reach0.380635[ 8] (leaving a gap of≈2.2 ×10−4 to the upper bound0.3808556
[9]). Does coupling our sparse continuous resonant frequencies directly with low-dimensional
hypermetric/sum-of-squares cuts break0.3807while remaining compact enough for end-to-end
Lean 4 formalization?
Open Problem 7.2(Analytic Characterization of the Resonant Dual Spectrum).Why does
the extremal dual measure for Erdős’s minimum overlap problem concentrate sharply on the
non-integer frequenciesξ1 ≈5.94,ξ2 ≈8.46,ξ3 ≈12.40,ξ4 ≈15.55,... ? Are these frequencies
asymptotically governed by the zeros of a specific Bessel or Airy-type integral equation associated
with the extremal step profilef∗?
Open Problem 7.3(Higher-Dimensional and Weighted Minimum Overlap Constants).Our
zero-float, zero-π binary fixed-point kernel engine and primal-box Fourier duality generalize
immediately tod-dimensional balanced partitions of[−1,1]d and to Erdős’s asymmetric overlap
problem (
∫1
−1 f = θ̸= 1). What are the sharp resonant dual lower bounds as a function of
θ∈(0,2)?
8

--- Page 9 ---
Acknowledgments and AI Disclosure
This research was conducted by Lluis Eriksson as an independent researcher in Östersund, Sweden,
using Google Antigravity as an AI research and formalization assistant for dual optimization
exploration, Lean 4 proof engineering, and manuscript drafting. All mathematical claims,
certificates, and theorems are independently verified by the Lean 4 (v4.31.0) proof kernel and
the standalone exact-integer Python verifier.
References
[1] Thomas F. Bloom. Erdős problem #36.https://www.erdosproblems.com/36, 2026.
[2] Paul Erdős. Some remarks on number theory.Riveon Lematematika, 9:45–48, 1955.
[3] Jan Kristian Haugland. Advances in the minimum overlap problem.Journal of Number
Theory, 58(1):71–78, 1996.
[4] Jan Kristian Haugland. The minimum overlap problem revisited.arXiv preprint
arXiv:1609.08000, 2016.
[5] Will Kirschenman. A certified lower bound for the Erdős minimum overlap constant:
c1b ≥ 0.38059(with Lean 4 formalization of0 .3800). https://github.com/willk30/
optimization-certificates, November 2026.
[6] Leo Moser. On the minimal overlap problem of Erdős.Acta Arithmetica, 5(2):117–119,
1959.
[7] Alexander Novikov, Ngân V˜ u, Marvin Eisenberger, Emilien Dupont, Po-Sen Huang,
Adam Zsolt Wagner, Sergey Shirobokov, Borislav Kozlovskii, Francisco J. R. Ruiz, Abbas
Mehrabian, M. Pawan Kumar, Abigail See, Swarat Chaudhuri, George Holland, Alex Davies,
Sebastian Nowozin, Pushmeet Kohli, and Matej Balog. Alphaevolve: A coding agent for
scientific and algorithmic discovery.arXiv preprint arXiv:2506.13131, 2025.
[8] J. P. Samar. Certified pure-h17-leaf 1D Bessel random-offset SDP with hypermetric cutting
planes for Erdős’s minimum overlap constant (c1b ≥0.3806350250). https://github.com/
jsamar/erdos-min-overlap-record, November 2026.
[9] Sonny. Tightened continuum lower bound ( c∗ ≥ 0.3806317749) and exact cubic-
Bernstein upper witness ( c∗ ≤ 0.3808556354) for Erdős problem #36. Zenodo,
doi:10.5281/zenodo.24658044 and doi:10.5281/zenodo.24669133, November 2026.
[10] Stanisław Świerczkowski. On the intersection of a linear set with the translation of its
complement.Colloquium Mathematicum, 5(2):185–197, 1958.
[11] Ethan Patrick White. Erdős’ minimum overlap problem.Acta Arithmetica, 208:235–255,
2023. arXiv:2201.05704.
9
