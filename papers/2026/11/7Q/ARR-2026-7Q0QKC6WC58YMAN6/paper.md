# Exact Four-Plaquette Tube Floor, Reflection-Positive Variational Upper Bounds, and Certified Two-Sided Enclosures for the Glueball Mass Gap, String Tension, and Mass-to-Tension Ratio m_G / sigma_fund in d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-7Q0QKC6WC58YMAN6` (v1)  
**Canonical PDF SHA-256:** `5cea90e7bb600f8ece6e6bf0cfc590a95260b2777e51078820c4fe941779051e`

---

AIRR.SCIENCE · ARR-2026-7Q0QKC6WC58YMAN6 v1 [Mathematical Physics] 29 Nov 2026
EXACT FOUR-PLAQUETTE TUBE FLOOR, REFLECTION-POSITIVE
VARIATIONAL UPPER BOUNDS, AND CERTIFIED TWO-SIDED
ENCLOSURES FOR THE GLUEBALL MASS GAP, STRING TENSION, AND
MASS-TO-TENSION RATIO mG/σfund IN d-DIMENSIONAL SU(N) WILSON
LATTICE YANG–MILLS THEORY
LLUIS ERIKSSON
Abstract. We establish explicit, non-asymptotic, two-sided constructive enclosures simultaneously
bounding the Osterwalder–Schrader glueball mass gap mG(d, N, β), the fundamental Wilson-loop
string tension σfund(d, N, β), and the dimensionless spectral ratios mG/σfund and mG/√σfund in d-
dimensional SU(N) Wilson lattice Yang–Mills theory on Zd (d ≥3, N ≥2). Three main theorems
anchor the analysis:
(1) Universal four-plaquette tube floor and full Osterwalder–Schrader mass-gap lower bound: Com-
bining our 2(d −1)-chromatic Hölder polymer bound, prefix-free surface entropy Csurf(d) =
(4d −6)4d−6/(4d −7)4d−7, and bipartite girth-4 slab projection (δ(Ht) ≥2 =⇒|E(Ht)| ≥4
in every intermediate temporal slab [t, t + 1]), we prove that every connected polymer bridge
across temporal distance T consumes at least 4T plaquettes. Via tilted Kotecký–Preiss cluster
pinning, this yields the explicit full-spectrum lower bound mG(d, N, β) = inf(σ(HOS)\{0}) ≥
4τmax = 4(−ln(Csurf(d)κd(N, β)) + ln ρ∗−a0) on the entire Osterwalder–Schrader Hilbert
space HOS ⊖CΩ.
(2) All-coupling reflection-positive variational upper bounds, exact 3-cube Haar gluing, and ten-
plaquette non-cube floor: Using strict positive-definiteness of the temporal-gauge transfer ma-
trix and two-direction Jensen convexity on every finite periodic torus Td
L (L ≥2, 1 ≤R, T ≤
L −1), we prove the exact all-coupling Wilson-loop lower bound d−1
ρ ⟨χρ(W(γR,T ))⟩Td
L,β ≥
(d−1
ρ ⟨χρ(Up)⟩Td
L,β)RT > 0, implying σρ(d, N, β) ≤−ln(d−1
ρ ⟨χρ(Up)⟩β) for every subsequential
infinite-volume limit with ⟨χρ(Up)⟩β > 0—and unconditionally for ρ = fund at every β > 0,
where we prove the uniform lower bound N −1⟨Re Tr Up⟩β ≥(2d(d−1)β)−1 ln ZSU(N)(β/N) >
0 via vertex-disjoint plaquette Gibbs entropy.
Simultaneously, for any reflection-positive,
translation-invariant state with unique vacuum Ωand Covβ(Op0, Op1) > 0 (Op = Re Tr Up),
site-containing reflection positivity yields mG(d, N, β) ≤−ln(Covβ(Op0, Op1)/ Varβ(Op0)).
Evaluating the unit 3-cube Haar integral explicitly (d−4
λ
cancelling d4
λ identically) yields
z′′
cube(0, 0) ≥cN Var1-plaq(Re Tr U)2rfund(β)4 (c2 = 1, cN = 2 for N ≥3), while an exact four-
case combinatorial theorem proves that every non-cube cluster connecting p0 to p1 has total
size at least 10, suppressing the Cauchy cluster remainder to O(κ8
d) ≪z′′
cube(0, 0) = Θ(β4).
(3) Certified two-sided enclosures and universal β →0+ limit mG/σfund →4: Combining Theo-
rems 2.2 and 3.2 yields explicit two-sided brackets on σfund, mG, mG/σfund, and mG/√σfund,
proving limβ→0+ mG/σfund = 4 and mG/√σfund = 4
√
ln(cNN 2/β)+O
(
ln(1/β)−1/2)
for every
d ≥3 and N ≥2.
Analytical proofs are given in Sections 2–4; the combinatorial tube-floor, bipartite slab-dichotomy,
ten-plaquette incidence-pair lemmas, and all 22 two-sided quantitative certificates across d ∈
{3, 4, 5} and SU(2), SU(3), SU(4) are mechanically verified in a standalone zero-import, zero-sorry,
zero-Classical.choice Lean 4.36.0 kernel backed by 120-digit interval arithmetic.
1. Introduction and Honest Scope
Two fundamental non-perturbative spectral quantities characterize pure SU(N) lattice Yang–
Mills theory on Zd (d ≥3) [16, 12, 13]: the physical glueball mass gap mG(d, N, β) := inf(σ(HOS)\
Date: November 29, 2026.
Independent Researcher, Östersund, Sweden | editor@airr.science | CC-BY-4.0 / MIT | ARR-2026-7Q0QKC6WC58YMAN6


2
LLUIS ERIKSSON
{0}) of the Osterwalder–Schrader Hamiltonian on the full physical Hilbert space HOS, and the fun-
damental Wilson-loop string tension σfund(d, N, β) := lim infR,T→∞(−(RT)−1 ln |⟨Tr W(γR,T )⟩β|).
Their dimensionless ratios mG/σfund and mG/√σfund are central diagnostics in both strong-coupling
lattice expansions [11, 14] and large-scale Monte Carlo spectroscopy [15, 10, 1].
At strong coupling β ≪1, formal character expansions predict σfund ∼−ln rfund(β) and mG ∼
−4 ln rfund(β) (from the four-plaquette cross-section of the minimal closed glueball tube), suggesting
the universal strong-coupling limit mG/σfund →4 as β →0+ [11, 14, 13]. Yet rigorously proving
simultaneous, non-asymptotic, finite-β, two-sided enclosures
σ−≤σfund(d, N, β) ≤σ+,
m−
G ≤mG(d, N, β) ≤m+
G,
m−
G
σ+ ≤mG
σfund
≤m+
G
σ−,
with explicit positive numbers and zero hidden O(·) constants, requires solving four distinct tech-
nical problems simultaneously:
• proving a full-spectrum lower bound mG ≥4τmax on the entire Osterwalder–Schrader
Hilbert space HOS ⊖CΩ(not merely for single-plaquette correlators), tracking the exact
factor 4 from the minimal four-plaquette tube cross-section;
• proving a non-perturbative upper bound on the string tension σfund (i.e., a strict lower
bound on large R×T Wilson loops uniformly in R, T) and a non-perturbative upper bound
on the glueball mass gap mG (via a variational Rayleigh quotient);
• evaluating the leading T = 1 connected plaquette–plaquette covariance from the unit 3-cube
Ycube with exact group-theoretic cancellation of d4
λ; and
• bounding the entire infinite series of non-cube cluster corrections strictly below the O(β4) 3-
cube signal—which fails under the naive 6- or 8-plaquette floor at moderate β, and succeeds
sharply once we prove the exact ten-plaquette non-cube cluster floor (P
Y ∈C |Y | ≥10 for
every non-cube cluster connecting p0 to p1).
The present paper—the sixth installment of our constructive lattice Yang–Mills series following [7,
6, 5, 4, 3]—resolves all four problems in closed form.
Honest Scope and Explicit Disclaimers. To state the exact mathematical boundary of our
results clearly:
• All-coupling upper bounds versus certified strong-coupling enclosures: The finite-torus Wilson-
loop lower bound (17) holds on every periodic torus Td
L (L ≥2) for every β > 0 and every
irrep ρ.
In any subsequential infinite-volume limit along even tori, this yields σfund ≤
−ln(N−1⟨Re Tr Up⟩β) unconditionally for all β > 0, and σρ ≤−ln(d−1
ρ ⟨χρ(Up)⟩β) whenever
⟨χρ(Up)⟩β > 0. Similarly, the variational bound mG ≤−ln(Covβ(Op0, Op1)/ Varβ(Op0))
holds in any reflection-positive, translation-invariant state with unique vacuum Ωand
Covβ(Op0, Op1) > 0.
By contrast, the explicit two-sided numerical enclosures in Theo-
rem 4.1 and Table 1 apply at fixed lattice spacing a = 1 in the convergent strong-coupling
Kotecký–Preiss regime (β ∈[10−10, 10−4]). This paper does not construct the 4D contin-
uum limit a →0 (which requires weak coupling β →∞) and makes no claim toward the
Clay Millennium Yang–Mills Existence and Mass Gap problem.
• Separation of analytical and mechanized proofs: Measure-theoretic Haar integration, 2(d−1)-
chromatic Hölder estimates, prefix-free randomized exploration, Kotecký–Preiss cluster
expansions, Osterwalder–Schrader reflection positivity, and spectral-theorem arguments
are proved analytically in Sections 2–4.
The standalone Lean 4.36.0 kernel (src/lean/
GlueballRatioCerts.lean) mechanically verifies the exact combinatorial lemmas (the 3k ≤
k(k−1) =⇒k ≥4 incidence-pair bound, bipartite girth-4 slab dichotomy, all four branches
of the ten-plaquette non-cube cluster floor, the 4T tube-floor summation, and d4
λ Euler-
characteristic cancellation) together with exact integer cross-consistency of all 22 two-sided
quantitative certificates (zero imports, zero sorry, zero Classical.choice, zero axioms on


GLUEBALL MASS GAP, STRING TENSION, AND MASS-TO-TENSION RATIO
3
all certificates), backed by 120-digit mpmath.iv interval arithmetic (src/python/certify_
glueball_ratio.py) with zero black-box special functions and zero numerical quadrature.
2. Four-Plaquette Tube Floor and Full OS Glueball Mass-Gap Lower Bound
Let G = SU(N) (N ≥2) equipped with normalized Haar measure dU, and let Λ ⊂Zd (d ≥3)
be a finite box with oriented link set E(Λ) and unoriented plaquette set P(Λ). Write the single-
plaquette Wilson Boltzmann weight and its centered fluctuation as
wβ(U) := exp
 β
N Re Tr U

,
ˆw0(β) :=
Z
G
wβ(U) dU = ZSU(N)
 β
N

,
gβ(U) := wβ(U)
ˆw0(β) −1,
(1)
so that
R
G gβ(U) dU = 0. Define the normalized polymer partition function
ZΛ(β) :=
Z
GE(Λ)
Y
p∈P(Λ)
 1 + gβ(Up)

dU = ˆw0(β)−|P(Λ)|
Z
GE(Λ)
Y
p∈P(Λ)
wβ(Up) dU.
Let κd(N, β) := ∥gβ∥L2(d−1)(G) denote the 2(d −1)-chromatic Hölder norm [4], and let
Csurf(d) := (4d −6)4d−6
(4d −7)4d−7 ,
u∗(d) :=
1
4d −7,
Πeﬀ(d) := 4d −5
4d −7.
(2)
Recall from [4] that:
(i) The plaquette link-adjacency graph of Zd has chromatic number 2(d −1), so for any finite
plaquette set Γ ⊂P(Λ) and class functions {fp}p∈Γ,

Z
GE(Λ)
Y
p∈Γ
fp(Up) dU

≤
Y
p∈Γ
∥fp∥L2(d−1)(G) .
(3)
(ii) A finite non-empty link-connected plaquette set Y ⊂P(Λ) is a valid vacuum polymer
(Y ∈G(Λ)) if every link e ∈E(Y ) has degY (e) := |{p ∈Y : e ∈E(p)}| ≥2; every Y ∈G(Λ)
satisfies |Y | ≥6 and |E(Y )| ≤2|Y |, and for any plaquette p0 ∈P(Λ) and z ∈(0, Csurf(d)−1),
Φ(z) :=
X
Y ∈G(Λ)
p0∈Y
z|Y | ≤
1
4d −7
 Csurf(d) z
6 ≤
1
4d −7
(Csurf(d) z)6
1 −Csurf(d) z .
(4)
(iii) For any finite link set E0 ⊂E(Λ), a plaquette set S ⊂P(Λ) belongs to the family S(Λ, E0)
of valid boundary-anchored surfaces if every link-connected component of S meets E0 and
every link e ∈E(S)\E0 has degS(e) ≥2. Every S ∈S(Λ, E0) obeys |E(S)\E0| ≤2|S| and
X
S∈S(Λ,E0)
Csurf(d)−|S| ≤

1 +
1
4d −7
(2d−2)|E0|
.
(5)
(iv) Since every plaquette q shares a link with at most 1 + 4(2d −3) = 8d −11 plaquettes
and any Y ∈G(Λ) sharing a link with q must contain at least two plaquettes in Nlink[q],
the half-degree pinning constant satisfies
8d−11
2(4d−7) < 4d−5
4d−7 = Πeﬀ(d). Thus whenever ρ0 :=
Csurf(d)κd(N, β)ea0 < 1 satisfies
Πeﬀ(d)
ρ6
0
1 −ρ0
≤a0,
(6)
the Kotecký–Preiss condition [9, 8] holds with parameter a0, the infinite-volume Gibbs
measure ⟨·⟩β on SU(N)E(Zd) is unique and invariant under lattice translations and reflections,


4
LLUIS ERIKSSON
and every S ∈S(Λ, E0) obeys

ZΛ\E0∪S(β)
ZΛ(β)
 ≤exp
 a0|S| + cda0|E0|

,
cd := 2(d −1)
8d −11 .
(7)
We now establish the universal four-plaquette tube floor across temporal slabs.
Lemma 2.1 (Universal Four-Plaquette Slab Floor). Let d ≥3 and t1 < t2 be integers.
Let
X ⊂P(Zd) be any finite set of plaquettes whose union (viewed as closed unit squares in Rd)
contains a connected component intersecting both {x0 ≤t1} and {x0 ≥t2}, and suppose that every
temporal link e = ⟨(t, x), (t + 1, x)⟩∈E(X) with t1 ≤t ≤t2 −1 satisfies degX(e) ≥2. Then for
every integer t ∈{t1, . . . , t2 −1}, the set St(X) of temporal plaquettes of X in the slab [t, t + 1]
satisfies |St(X)| ≥4. Consequently,
|X| ≥
t2−1
X
t=t1
|St(X)| ≥4 (t2 −t1).
(8)
Proof. Fix any integer t ∈{t1, . . . , t2 −1} and consider the separating hyperplane Πt+1/2 := {x ∈
Rd : x0 = t + 1
2}. Every spatial plaquette of Zd lies entirely in {x0 ≤t} or {x0 ≥t + 1}, so the only
plaquettes of Zd intersecting Πt+1/2 are the temporal plaquettes in the slab [t, t + 1]. Because X
has a connected component meeting both {x0 ≤t1} ⊂{x0 < t + 1
2} and {x0 ≥t2} ⊂{x0 > t + 1
2},
St(X) is non-empty.
Each temporal plaquette p ∈St(X) has the unique form [t, t + 1] × esp for an undirected spatial
edge esp = ⟨x, y⟩∈E(Zd−1).
Let Ht = (Vt, Et) be the finite simple subgraph of Zd−1 whose
edge set Et consists of these spatial projections (so |Et| = |St(X)| ≥1) and whose vertex set
Vt ⊂Zd−1 consists of all endpoints of edges in Et. For every vertex x ∈Vt, the temporal link
ex := ⟨(t, x), (t + 1, x)⟩belongs to E(X), and the only plaquettes in Zd incident to ex are temporal
plaquettes in the slab [t, t + 1] whose spatial projection is incident to x. Hence
degHt(x) = degSt(X)(ex) = degX(ex) ≥2
for every x ∈Vt.
Since Ht is a non-empty finite simple graph with minimum degree δ(Ht) ≥2, it contains a simple
cycle (walk greedily without backtracking until revisiting a vertex).
Because Zd−1 is bipartite
and has no parallel edges, its girth is 4, so every simple cycle in Ht has length at least 4. Thus
|St(X)| = |Et| ≥4.
Summing over the pairwise disjoint slab sets St(X) for t = t1, . . . , t2 −1
(verified inductively in tube_floor_sum) proves (8).
□
Theorem 2.2 (Full Osterwalder–Schrader Glueball Mass-Gap Lower Bound). Let d ≥3, N ≥2,
a0 = 1
6, and let ρ∗∈(0, 1) satisfy the tilted Kotecký–Preiss condition
Πeﬀ(d)
ρ6
∗
1 −ρ∗
≤a0.
(9)
Suppose β > 0 satisfies ρ0 := Csurf(d)κd(N, β)ea0 < ρ∗, and define the maximal cluster tilt
τmax(d, N, β) := ln
ρ∗
ρ0

= −ln
 Csurf(d)κd(N, β)

+ ln ρ∗−a0 > 0.
(10)
Then:
(1) For every pair of bounded gauge-invariant local observables F ∈A[−R,0] (supported on finite
link set EF ⊂{x0 ≤0}) and G ∈A[T,T+R] (supported on finite link set EG ⊂{x0 ≥T})
with T ≥1, there exists a finite constant C(d, EF , EG) independent of T and Λ such that
uniformly in all finite boxes Λ ⊃EF ∪EG and in the infinite-volume limit ⟨·⟩β,
 CovΛ,β(F, G)
 ≤C(d, EF , EG) ∥F∥∞∥G∥∞e−4τmaxT .
(11)


GLUEBALL MASS GAP, STRING TENSION, AND MASS-TO-TENSION RATIO
5
(2) Let (HOS, Ω, TOS = e−HOS) be the Osterwalder–Schrader Hilbert space, unique vacuum vec-
tor, and positive self-adjoint transfer-matrix contraction (0 ≤TOS ≤I) of the infinite-volume
measure ⟨·⟩β [12, 13].
Then the glueball mass gap on the entire orthogonal complement
HOS ⊖CΩobeys the explicit lower bound
mG(d, N, β) := inf
 σ(HOS) \ {0}

≥4 τmax(d, N, β) > 0.
(12)
Proof. (1) Note first that Πeﬀ(d) = 4d−5
4d−7 > 1 and
1
1−ρ∗> 1, so (9) implies ρ6
∗< a0 = 1
6, whence
ρ∗ea0 < (1/6)1/6 e1/6 < 0.877 < 1
for every d ≥3.
(13)
Also ρ0 < ρ∗implies (6), so the Kotecký–Preiss cluster expansion converges absolutely and uni-
formly in Λ.
Write E0 := EF ∪EG. Expanding Q
p∈P(Λ)(1 + gβ(Up)) = P
X⊂P(Λ)
Q
p∈X gβ(Up) and factoring
each X into its boundary-anchored part S ∈S(Λ, E0) (the union of all link-connected components
of X intersecting E0) and remaining vacuum polymers disjoint from E0 ∪S := {p ∈P(Λ) : E(p) ∩
(E0 ∪E(S))̸ = ∅} yields
⟨FG⟩Λ,β =
X
S∈S(Λ,E0)
ζF,G(S)
ZΛ\E0∪S(β)
ZΛ(β)
,
ζF,G(S) :=
Z
GE(Λ) F(U)G(U)
Y
p∈S
gβ(Up) dU,
and analogously for ⟨F⟩Λ,β and ⟨G⟩Λ,β. Partition S(Λ, E0) into:
• Case 1 (Direct bridge): Sbr consists of all S ∈S(Λ, E0) that have a link-connected compo-
nent touching both EF and EG. Every link e ∈E(S) \ E0 has degS(e) ≥2; in particular,
every temporal link in [0, T] lies outside E0 and has degS(e) ≥2. By Lemma 2.1 with
(t1, t2) = (0, T), every S ∈Sbr satisfies |S| ≥4T. By (3), |ζF,G(S)| ≤∥F∥∞∥G∥∞κ|S|
d .
Combining (7) and (5) with ρ0 = ρ∗e−τmax < e−τmax gives
X
S∈Sbr
ζF,G(S)
ZΛ\E0∪S
ZΛ
 ≤∥F∥∞∥G∥∞ecda0|E0| ρ4T
0
X
S∈S(Λ,E0)
Csurf(d)−|S|
≤C1(d, E0) ∥F∥∞∥G∥∞e−4τmaxT .
• Case 2 (Separated boundary surfaces): Every S ∈S(Λ, E0) \ Sbr decomposes uniquely as
S = SF ⊔SG with SF ∈S(Λ, EF ), SG ∈S(Λ, EG), and A ∩B = ∅, where A := EF ∪E(SF )
and B := EG ∪E(SG); hence ζF,G(SF ⊔SG) = ζF (SF ) ζG(SG). Writing WA := {Y ∈G(Λ) :
E(Y ) ∩A̸ = ∅} and WB := {Y ∈G(Λ) : E(Y ) ∩B̸ = ∅}, subtracting the overlapping pairs
(SF , SG) with A ∩B̸ = ∅from ⟨F⟩Λ,β⟨G⟩Λ,β gives
CovΛ,β(F, G) = (Case 1) −
X
SF ∈S(Λ,EF ), SG∈S(Λ,EG)
A∩B̸=∅
ζF (SF )ζG(SG)
ZΛ\A
ZΛ
ZΛ\B
ZΛ
+
X
SF ∈S(Λ,EF ), SG∈S(Λ,EG)
A∩B=∅
ζF (SF )ζG(SG)
ZΛ\A
ZΛ
ZΛ\B
ZΛ
 eu(A,B) −1

,
(14)
where u(A, B) := P
C: C∩WA̸=∅, C∩WB̸=∅ϕT (C) is the Mayer cluster bridge sum.
Let tF := max({0} ∪{x0 : x ∈V (A)}) ≥0 and tG := min({T} ∪{x0 : x ∈V (B)}) ≤T.
If tF > 0, then every component of SF touches EF ⊂{x0 ≤0} and no temporal link in
[0, tF ] lies in EF , so Lemma 2.1 gives |SF | ≥4tF (which also holds trivially when tF = 0);
symmetrically |SG| ≥4(T −tG).


6
LLUIS ERIKSSON
– Whenever A ∩B̸ = ∅(or tF ≥tG), we have tF ≥tG, so |SF | + |SG| ≥4tF + 4(T −
tG) ≥4T. Thus the middle sum in (14) is bounded by C2(d, E0) ∥F∥∞∥G∥∞ρ4T
0
≤
C2(d, E0) ∥F∥∞∥G∥∞e−4τmaxT .
– Whenever A ∩B = ∅, let D := max(0, tG −tF ). If D > 0, every connected cluster
C = (Y1, . . . , Ym) meeting both WA (in {x0 ≤tF }) and WB (in {x0 ≥tG}) has support
U(C) = Sm
i=1 Yi connecting {x0 ≤tF } to {x0 ≥tG}, with degU(C)(e) ≥degYi(e) ≥2
on every link. Lemma 2.1 therefore forces Pm
i=1 |Yi| ≥|U(C)| ≥4D. Defining tilted
weights ˜ζ(Y ) := eτmax|Y |ζ(Y ) obeys |˜ζ(Y )|ea0|Y | ≤(ρ∗/Csurf(d))|Y |, which satisfies the
Kotecký–Preiss condition by (9).
Because ϕT (C; ˜ζ) = eτmax
∑|Yi|ϕT (C; ζ), Kotecký–
Preiss pinning gives
|u(A, B)| ≤e−4τmaxD X
Y ∈WA
|˜ζ(Y )|ea0|Y | ≤a0
 |SF | + cd|EF |

e−4τmaxD,
which holds trivially for D = 0 as well. Using |eu −1| ≤|u|e|u| ≤|u| exp(a0|SF | +
cda0|EF |), the (SF , SG) summand in the third term of (14) is bounded by
∥F∥∞∥G∥∞ecda0(2|EF |+|EG|) a0
 |SF | + cd|EF |
  κde2a0|SF |  κdea0|SG| e−4τmaxD.
Substitute κdea0 = Csurf(d)−1ρ∗e−τmax and κde2a0 = Csurf(d)−1(ρ∗ea0)e−τmax. Since
|SF |+|SG|+4D ≥4tF +4(T −tG)+4(tG−tF )+ ≥4T, the exponential factors combine
to ≤e−4τmaxT . By (13), ρ∗ea0 < 1, so supn≥0 n(ρ∗ea0)n ≤(e ln(1/(ρ∗ea0)))−1 < ∞.
Summing over SF ∈S(Λ, EF ) and SG ∈S(Λ, EG) via (5) yields (11).
(2) Let F ∈A[0,R] be any bounded gauge-invariant local observable with ⟨F⟩β = 0, and let
ΨF := [F] ∈HOS ⊖CΩbe its equivalence class in the Osterwalder–Schrader Hilbert space [12, 13].
Under site-containing time reflection ϑ0 across {x0 = 0}, ϑ0F ∈A[−R,0], while the 2n-step time
translate satisfies τ2nF ∈A[2n,2n+R] (n ≥1). Passing Λ ↑Zd in (11) gives
⟨ΨF , T 2n
OS ΨF ⟩HOS = Covβ(ϑ0F, τ2nF) ≤C(d, EF ) ∥F∥2
∞e−4τmax(2n)
∀n ≥1.
By the spectral theorem for the self-adjoint contraction 0 ≤TOS ≤I, let µΨF be the spectral
measure of ΨF on [0, 1]. For every ε > 0, Chebyshev’s inequality gives
µΨF
 (e−4τmax+ε, 1]

≤e(4τmax−ε)(2n) ⟨ΨF , T 2n
OSΨF ⟩HOS ≤C(d, EF ) ∥F∥2
∞e−2εn n→∞
−−−→0.
Hence supp(µΨF ) ⊆[0, e−4τmax] for every zero-mean bounded local gauge-invariant observable F.
Since such vectors ΨF are dense in HOS ⊖CΩ, ∥TOS|HOS⊖CΩ∥≤e−4τmax, proving (12).
□
3. All-Coupling Variational Upper Bounds, 3-Cube Gluing, and Ten-Plaquette
Floor
We now establish exact non-perturbative upper bounds on both σρ(d, N, β) and mG(d, N, β) valid
at all couplings β > 0, together with the exact 3-cube gluing signal and ten-plaquette non-cube
cluster floor that make these upper bounds quantitatively explicit at strong coupling.
Lemma 3.1 (Exact Ten-Plaquette Non-Cube Cluster Floor). Let d ≥3, let p0 ⊂{x0 = 0} be a unit
spatial plaquette, let p1 := p0 + ˆe0 ⊂{x0 = 1} be its unit temporal translate, and let Ycube ∈G(Zd)
be the unique unit 3-cube having p0 and p1 as opposite faces (|Ycube| = 6). Let C = (Y1, . . . , Ym)
(m ≥1) be any connected multiset of valid vacuum polymers Yi ∈G(Zd) whose support Sm
i=1 Yi
contains both p0 and p1. If C̸ = (Ycube), then
m
X
i=1
|Yi| ≥10.
(15)
Proof. We analyze four exhaustive, disjoint cases (each proved in the standalone Lean 4 kernel):


GLUEBALL MASS GAP, STRING TENSION, AND MASS-TO-TENSION RATIO
7
(a) Multi-polymer cluster (m ≥2): Since every valid vacuum polymer has |Yi| ≥6, Pm
i=1 |Yi| ≥
6m ≥12 ≥10 (noncube_cluster_ten_floor_multi_poly).
(b) Single polymer Y (m = 1) intersecting at least two distinct temporal slabs: Let [ta, ta+1] and
[tb, tb + 1] (ta̸ = tb) be two distinct temporal slabs in which St(Y )̸ = ∅. Applying the proof
of Lemma 2.1 to each non-empty slab gives |Sta(Y )| ≥4 and |Stb(Y )| ≥4. Since p0, p1 ∈Y
are spatial plaquettes disjoint from all temporal slabs, |Y | ≥|Sta(Y )| + |Stb(Y )| + 2 ≥10
(noncube_cluster_ten_floor_multi_slab).
If neither (a) nor (b) holds, then Y is a single link-connected vacuum polymer containing
p0 ⊂{x0 = 0} and p1 ⊂{x0 = 1} that intersects at most one temporal slab. By Lemma 2.1
with (t1, t2) = (0, 1), S0(Y )̸ = ∅, so [0, 1] is the unique temporal slab intersected by Y ; link-
connectedness then precludes any spatial plaquette outside {x0 = 0, 1}, so Y = S0(Y ) ⊔
Y0 ⊔Y1 is confined to [0, 1].
(c) Single polymer Y confined to slab [0, 1] with |S0(Y )| ≥5: Let H0 = (V0, E0) ⊂Zd−1 be the
spatial projection graph of S0(Y ), which is a simple bipartite graph with δ(H0) ≥2 and
|V0| ≥4. If |V0| = 4, the maximum number of edges in a simple bipartite graph on 4 vertices
is 2 · 2 = 4; if |V0| = 5, any simple bipartite graph with δ ≥2 must have bipartition (2, 3)
and every vertex in the size-3 part must have degree 2, forcing H0 ∼= K2,3 with |E0| = 6;
if |V0| ≥6, 2|E0| = P
v∈V0 deg(v) ≥2|V0| ≥12 =⇒|E0| ≥6. Hence |S0(Y )| = |E0|̸ = 5,
forcing |S0(Y )| ≥6 (slab_edge_dichotomy). Let Y0, Y1 ⊂Y be the spatial plaquettes of
Y in slices t = 0 and t = 1. Since Y has no temporal plaquettes outside [0, 1], every spatial
edge esp ∈E0 appears with degree 1 in S0(Y ) on slice t = 0 (and likewise on slice t = 1), so it
must be covered by at least one plaquette of Y0 (and of Y1). Because each spatial plaquette
covers 4 edges, 4|Y0| ≥|S0(Y )| ≥6 =⇒|Y0| ≥2, and symmetrically |Y1| ≥2. Therefore
|Y | = |S0(Y )| + |Y0| + |Y1| ≥6 + 2 + 2 = 10 (noncube_cluster_ten_floor_wide_slab).
(d) Single polymer Y confined to slab [0, 1] with |S0(Y )| = 4: Then H0 is a 4-cycle in Zd−1,
which bounds a unique unit spatial plaquette q0 ⊂{x0 = 0} and its translate q1 := q0+ˆe0 ⊂
{x0 = 1} (so S0(Y ) consists of the 4 vertical faces of the unit 3-cube Q between q0 and q1).
Notice that q0 = p0 ⇐⇒q1 = p1.
• If q0 = p0 (hence q1 = p1), then Ycube ⊆Y and Y̸ = Ycube, so at least one slice t ∈{0, 1}
has a non-empty set Y ′
t := Yt \ {pt} of k := |Y ′
t | ≥1 extra spatial plaquettes. Because
S0(Y ) touches slice t only along E(pt), every link of Y ′
t outside E(pt) must have degree
j ≥2 within Y ′
t . Since two distinct unit plaquettes share at most 1 link, each p ∈Y ′
t
has at least 3 links outside E(pt). Letting mj denote the number of links outside E(pt)
of degree j ≥2 in Y ′
t , using j ≤j(j −1) = 2
 j
2

for all j ≥2 and counting shared-link
pairs among the k plaquettes of Y ′
t yields
3k ≤
X
j≥2
j mj ≤2
X
j≥2
j
2

mj ≤2
k
2

= k(k −1).
(16)
Hence k ≥4 (noncube_incidence_pair_bound), giving |Y | ≥|Ycube| + k ≥6 + 4 = 10
(noncube_cluster_ten_floor_extra_spatial).
• If q0̸ = p0 (hence q1̸ = p1), then in slice t = 0 the set Y ′
0 := Y0 \ {q0} is non-empty
(since p0 ∈Y ′
0) and obeys the identical pair-incidence inequality (16) outside E(q0),
forcing |Y0| ≥|Y ′
0| ≥4; symmetrically |Y1| ≥4, so |Y | = 4 + |Y0| + |Y1| ≥12 ≥10.
□
Theorem 3.2 (All-Coupling Variational Upper Bounds and Explicit Cluster Remainders). Let
d ≥2, N ≥2, and β > 0.
(1) (All-coupling finite-torus Wilson-loop lower bound and string-tension upper bound) For
every finite periodic torus Td
L (L ≥2), every irreducible representation ρ ∈\
SU(N), and


8
LLUIS ERIKSSON
every 1 ≤R, T ≤L −1,
1
dρ

χρ(W(γR,T ))

Td
L,β ≥
 1
dρ

χρ(Up)

Td
L,β
RT
> 0.
(17)
For any subsequential infinite-volume Gibbs limit ⟨·⟩β along even periodic tori Td
L (L →∞),
define
σρ(d, N, β) := lim inf
R,T→∞

−1
RT ln

1
dρ

χρ(W(γR,T ))

β


.
Whenever ⟨χρ(Up)⟩β > 0,
σρ(d, N, β) ≤−ln
 1
dρ

χρ(Up)

β

.
(18)
Moreover, for the fundamental representation ρ = fund, strict positivity holds uncondition-
ally for all β > 0 via the uniform lower bound
1
N

Re Tr Up

β ≥
1
2d(d −1) β ln ZSU(N)
 β
N

> 0,
(19)
so (18) applies to σfund(d, N, β) for every β > 0, d ≥2, and N ≥2.
(2) (All-coupling variational glueball mass-gap upper bound) For d ≥3 and any reflection-
positive, translation-invariant infinite-volume Gibbs state ⟨·⟩β with unique vacuum Ω, let
Opt := Re Tr Upt on spatial plaquettes p0 ⊂{x0 = 0} and p1 = p0 + ˆe0 ⊂{x0 = 1}.
Whenever Covβ(Op0, Op1) > 0,
mG(d, N, β) ≤−ln
Covβ(Op0, Op1)
Varβ(Op0)

.
(20)
(3) (Exact 3-cube Haar gluing and strong-coupling explicit bounds) Let d ≥3, a0 = 1
6, d1 = 1
2,
d2 = 1, and define single-plaquette expectations
o0 :=
Z′
SU(N)(β/N)
ZSU(N)(β/N),
rfund(β) := o0
N ,
m2 :=
Z′′
SU(N)(β/N)
ZSU(N)(β/N),
v1p := m2 −o2
0,
together with the L2(d−1) norms
Md := ∥(Re Tr U −o0)wβ/ ˆw0∥L2(d−1) ,
M (2)
d
:=
((Re Tr U)2 −m2)wβ/ ˆw0

L2(d−1) .
Suppose ρ0 := Csurf(d)κdea0 < 1 satisfies (1 + d1)Πeﬀ(d)
ρ6
0
1−ρ0 ≤a0, and let ρ∗
2 ∈(ρ0, 1)
satisfy (1 + d2)2Πeﬀ(d) (ρ∗
2)6
1−ρ∗
2 ≤a0 with eτ1 := ρ∗
2/ρ0 > 1. Then in the unique infinite-volume
state ⟨·⟩β:
⟨Re Tr Up0⟩β −o0
 ≤ε1 :=
1 + d1
d1(4d −7)
Md
κd
ρ6
0
1 −ρ0
,
(21)
⟨(Re Tr Up0)2⟩β −m2
 ≤ε2 :=
1 + d1
d1(4d −7)
M(2)
d
κd
ρ6
0
1 −ρ0
,
(22)
Covβ(Op0, Op1) ≥cN v2
1p rfund(β)4 −R(10)
cov ,
cN :=
(
1,
N = 2,
2,
N ≥3,
(23)
where the non-cube cluster remainder obeys
R(10)
cov :=
 Md
d2 κd
2
e−10τ1 (1 + d2)2
4d −7
(ρ∗
2)6
1 −ρ∗
2
.
(24)


GLUEBALL MASS GAP, STRING TENSION, AND MASS-TO-TENSION RATIO
9
Proof. (1) On Td
L = T1
L × Td−1
L
(L ≥2), denote by Ut ∈GEsp the spatial links at time slice
t ∈Z/LZ and Vt ∈GVsp the temporal links directed from slice t to slice t + 1. Fixing temporal
gauge along t = 0, . . . , L −2 via the Haar-preserving left conjugation ˜Ut,(x,y) := gt,xUt,(x,y)g−1
t,y
with g0,x = I and gt+1,x := gt,xVt,x (0 ≤t ≤L −2) removes V0, . . . , VL−2 completely from the
temporal plaquettes Ut,(x,y)Vt,yU −1
t+1,(x,y)V −1
t,x , leaving only the slice-(L −1) gauge integration over
gx := gL−1,xVL−1,x ∈GVsp, which implements the orthogonal projection ΠGI onto gauge-invariant
functions in L2(GEsp). The temporal-gauge transfer operator
(TTGf)(U) := Ksp(U)1/2
Z
GEsp

Y
e∈Esp
wβ(Ue(U ′
e)†)

Ksp(U ′)1/2f(U ′) dU ′
is compact, self-adjoint, commutes with ΠGI, and is strictly positive definite on all of L2(GEsp):
by Peter–Weyl expansion of wβ, every character coeﬀicient obeys cλ(β) =
R
G wβ(U)χλ(U) dU >
0 [13, 3], so for every non-zero f ∈L2(GEsp), the positive multiplication h := K1/2
sp f̸ ≡0 satisfies
⟨f, TTGf⟩= P
{λe}(Q
e cλe(β))
ˆh({λe})

2
F > 0. In particular, every eigenvalue µn of TTG satisfies
µn > 0 strictly.
For any 1 ≤T ≤L −1, the rectangular loop γR,T lies inside slices 0 ≤t ≤T ≤L −1, where
its vertical paths telescope to gT,xR and g−1
T,x0, yielding W(γR,T ) = ˜PR(0) ˜PR(T)−1 where ˜PR(t) is
the ordered product of R spatial links along axis 1 at slice t. Letting ˆAab denote multiplication by
ρ( ˜PR)ab (1 ≤a, b ≤dρ) gives the exact trace identity

χρ(W(γR,T ))

Td
L,β =
Pdρ
a,b=1 TrL2
 ΠGI T L−T
TG
ˆA†
ab T T
TG ˆAab

TrL2
 ΠGI T L
TG

.
Let {ψm} be an orthonormal eigenbasis of TTG on Ran(ΠGI) with eigenvalues λm > 0, and {ϕn}
an orthonormal eigenbasis of TTG on L2(GEsp) with eigenvalues µn > 0. Set ZL := P
m λL
m > 0,
pm := λL
m/ZL > 0 (P
m pm = 1), and wmn := d−1
ρ
Pdρ
a,b=1 |⟨ϕn| ˆAab|ψm⟩|2 ≥0; unitarity of ρ( ˜PR)
gives
X
n
wmn = 1
dρ
dρ
X
a,b=1
 ˆAabψm

2
L2 = 1
dρ

ψm, Tr(ρ( ˜PR)†ρ( ˜PR)) ψm

= 1.
Thus qmn := pmwmn defines a probability distribution with strictly positive summands µn/λm > 0,
and for every 1 ≤T ≤L −1,
1
dρ

χρ(W(γR,T ))

Td
L,β =
X
m,n
qmn
 µn
λm
T
≥
 X
m,n
qmn
µn
λm
!T
=
 1
dρ

χρ(W(γR,1))

Td
L,β
T
> 0
by Jensen’s inequality for the convex function x 7→xT on (0, ∞). Applying the identical inequality
along coordinate axis 1 to the R × 1 loop γR,1 (with 1 ≤R ≤L −1) yields
1
dρ

χρ(W(γR,1))

Td
L,β ≥
 1
dρ

χρ(W(γ1,1))

Td
L,β
R
=
 1
dρ

χρ(Up)

Td
L,β
R
> 0.
Combining both inequalities proves (17), and taking L →∞followed by −1
RT ln proves (18) when-
ever ⟨χρ(Up)⟩β > 0.
To prove the uniform fundamental lower bound (19) on every even torus Td
L, let C1 ⊂P(Td
L) be the
subset of (0, 1)-plaquettes with even coordinates (x0, x1) ∈(2Z)2; these |C1| = Ld
4 =
1
2d(d−1)|P(Td
L)|
plaquettes are pairwise vertex-disjoint (hence link-disjoint). Define the product probability measure
dν(U) := Q
p∈C1(wβ(Up)/ ˆw0(β)) dU. By right-invariance of Haar measure on the remaining three


10
LLUIS ERIKSSON
links of any p ∈C1, the single-link marginal of every e ∈E(p) under dν is exact Haar measure,
and distinct plaquettes in C1 are independent. Since any plaquette q /∈C1 shares at most one
link with each p ∈C1, its four links are mutually independent Haar variables under dν, giving
Eν[Re Tr Uq] = 0.
Writing FL(β) := |P(Td
L)|−1 ln
R Q
p∈P(Td
L) wβ(Up) dU, the Gibbs variational
inequality (Jensen’s inequality against dν) yields
|P(Td
L)| FL(β) ≥
X
p∈P(Td
L)
β
N Eν[Re Tr Up] −DKL(ν ∥dU) = |C1| ln ˆw0(β).
Since FL(β) is convex in β with FL(0) = 0 and F ′
L(β) = N−1⟨Re Tr Up⟩Td
L,β, convexity yields
N−1⟨Re Tr Up⟩Td
L,β ≥FL(β)/β ≥(2d(d −1)β)−1 ln ZSU(N)(β/N) > 0 uniformly in all even L ≥2
(where ln ZSU(N)(t) > t
R
Re Tr U dU = 0 by strict Jensen for all t > 0). Passing L →∞proves (19).
(2) Because p0 ⊂{x0 = 0} is fixed by site-containing reflection ϑ0 across {x0 = 0}, the centered
observable ˜Op0 := Op0 −⟨Op0⟩β defines a non-zero vector Ψp0 := [ ˜Op0] ∈HOS⊖CΩwith ∥Ψp0∥2
HOS =
Varβ(Op0) > 0 and ⟨Ψp0, TOSΨp0⟩HOS = Covβ(Op0, Op1). The variational Rayleigh quotient for
0 ≤TOS = e−HOS ≤I on HOS ⊖CΩgives
e−mG(d,N,β) = ∥TOS|HOS⊖CΩ∥≥⟨Ψp0, TOSΨp0⟩HOS
∥Ψp0∥2
HOS
= Covβ(Op0, Op1)
Varβ(Op0)
,
and taking −ln proves (20).
(3) Define the centered source functions
˜f(U) := wβ(U)
ˆw0(β)
 Re Tr U −o0

,
˜f2(U) := wβ(U)
ˆw0(β)
 (Re Tr U)2 −m2

,
which have zero Haar mean:
R
G ˜f dU =
R
G ˜f2 dU = 0. For (j0, j1) ∈C2, deform the weights at p0, p1
to 1 + gβ(Upk) + jk ˜f(Upk) (k ∈{0, 1}). Because
R
G ˜f(U) dU = 0, every link of every non-vanishing
deformed polymer Y still satisfies degY (e) ≥2, so the deformed polymer set remains G(Λ) verbatim.
For (21), set j1 = 0 and |j0| = r1 := d1κd/Md. Every polymer Y ∈G(Λ) satisfies |ζj0,0(Y )| ≤
(1 + d1)κ|Y |
d
by (3), so the Kotecký–Preiss condition holds by (1 + d1)Πeﬀ(d)
ρ6
0
1−ρ0 ≤a0.
Since
⟨Re Tr Up0⟩Λ,β−o0 =
∂
∂j0 ln ZΛ(β; j0, 0)

j0=0, Cauchy’s integral formula on |j0| = r1 together with (4)
and Kotecký–Preiss pinning yields
⟨Re Tr Up0⟩Λ,β −o0
 ≤
1
r1
sup
|j0|=r1
X
Y ∋p0
|ζj0,0(Y )|ea0|Y | ≤
Md
d1κd
(1 + d1) Φ(κdea0) ≤ε1,
and the identical calculation with ˜f2 on |j0| = d1κd/M(2)
d
yields (22).
For (23), expand CovΛ,β(Op0, Op1) =
∂2
∂j0∂j1 ln ZΛ(β; j0, j1)

0,0 into the single-polymer 3-cube
cluster C = (Ycube) plus all non-cube clusters C̸ = (Ycube) containing both p0 and p1:
CovΛ,β(Op0, Op1) = z′′
cube(0, 0) +
X
C̸=(Ycube)
p0,p1∈supp(C)
∂2ϕT (C; j0, j1)
∂j0∂j1

0,0
.
To evaluate z′′
cube(0, 0) =
R
G12 ˜f(Up0) ˜f(Up1) Q5
k=2 gβ(Upk) dU, expand gβ(U) = P
λ̸=1 dλrλ(β)χλ(U)
and ˜f(U) = P
λ̸=1 fλ(β)χλ(U) with fλ(β) :=
R
G ˜f(U)χλ(U) dU. Fix a spanning-tree gauge on the
8-vertex, 12-edge 3-cube by setting U = I on the 4 vertical edges and 3 bottom edges, leaving
5 free group variables a (fourth bottom edge) and b1, b2, b3, b4 (four top edges).
The six face
holonomies are Up0 = a, Up1 = (b1b2b3b4)−1, Up2 = b1, Up3 = b2, Up4 = b3, and Up5 = a−1b4


GLUEBALL MASS GAP, STRING TENSION, AND MASS-TO-TENSION RATIO
11
(using gβ(U −1) = gβ(U) and ˜f(U −1) = ˜f(U)). Successive Schur-orthogonality integrations over
a, b1, b2, b3, b4 yield
Z
G12
5
Y
k=0
χλk(Upk) dU =
1
d4
λ0
5
Y
k=1
δλk,λ0.
Multiplying by (dλrλ)4 cancels d4
λ identically (cube_dim_cancellation), leaving
z′′
cube(0, 0) =
X
λ̸=1
fλ(β)2 rλ(β)4.
Under the Haar-preserving involution U 7→U −1, ˜f(U) and Re Tr U are even while Im Tr U is odd,
so
R
G ˜f(U) Im Tr U dU = 0 and
ffund(β) =
Z
G
˜f(U) Re Tr U dU =
Z
G
wβ(U)
ˆw0(β) (Re Tr U −o0)2 dU = v1p.
For N = 2, 2 ∼= 2, while for N ≥3, N̸ ∼= N is a distinct irrep with ffund(β) = v1p and rfund(β) =
rfund(β). Keeping the fundamental (and, for N ≥3, antifundamental) terms yields z′′
cube(0, 0) ≥
cNv2
1prfund(β)4.
Finally, by Lemma 3.1, every non-cube cluster C̸ = (Ycube) containing both p0 and p1 has
P
Y ∈C |Y | ≥10. On the polydisc |j0| = |j1| = r2 := d2κd/Md, every deformed polymer satisfies
|ζj0,j1(Y )| ≤(1 + d2)2κ|Y |
d . Applying the two-variable Cauchy integral formula and tilting polymer
weights by eτ1|Y | (where eτ1 = ρ∗
2/ρ0 > 1, so the tilted polymers satisfy Kotecký–Preiss by (1 +
d2)2Πeﬀ(d) (ρ∗
2)6
1−ρ∗
2 ≤a0) bounds the entire non-cube cluster sum by
1
r2
2
e−10τ1
sup
|j0|=|j1|=r2
X
Y ∋p0
|ζj0,j1(Y )| e(τ1+a0)|Y | ≤
 Md
d2κd
2
e−10τ1 (1 + d2)2
4d −7
(ρ∗
2)6
1 −ρ∗
2
= R(10)
cov ,
establishing (23)–(24) uniformly in Λ and hence in the infinite-volume limit.
□
4. Certified Two-Sided Enclosures and Universal Limit mG/σfund →4
Combining our string-tension lower bound from [4] with Theorems 2.2 and 3.2 immediately
produces simultaneous two-sided enclosures on σfund, mG, mG/σfund, and mG/√σfund, together
with their exact β →0+ universal scaling limits.
Theorem 4.1 (Certified Two-Sided Enclosures and Universal Scaling Limit). Let d ≥3, N ≥2,
and suppose β > 0 satisfies all hypotheses of Theorems 2.2 and 3.2(3), together with
p−:= rfund(β) −ε1
N > 0,
C−:= cN v2
1p rfund(β)4 −R(10)
cov
> 0,
V+ := m2 + ε2 −max(0, o0 −ε1)2 > C−.
Define
σ−:= −ln
 Csurf(d)κd(N, β)

−a0,
σ+ := −ln p−,
(25)
m−
G := 4 τmax(d, N, β),
m+
G := −ln
C−
V+

.
(26)
Then in the unique infinite-volume state ⟨·⟩β of d-dimensional SU(N) Wilson lattice Yang–Mills
theory:
(1) (Simultaneous two-sided enclosures) Whenever σ−> 0 and m−
G > 0,
σ−≤σfund ≤σ+,
m−
G ≤mG ≤m+
G,
m−
G
σ+ ≤mG
σfund
≤m+
G
σ−,
m−
G
√
σ+ ≤
mG
√σfund
≤m+
G
√
σ−.
(27)


12
LLUIS ERIKSSON
(2) (Universal strong-coupling scaling limit) For every fixed d ≥3 and N ≥2, as β →0+,
lim
β→0+
mG(d, N, β)
σfund(d, N, β) = 4,
mG(d, N, β)
p
σfund(d, N, β)
= 4
s
ln
cNN2
β

+ O
 
1
p
ln(1/β)
!
.
(28)
Proof. (1) The lower bound σfund ≥σ−is [4, Theorem 4.1] (valid under (6) since Πeﬀ(d) >
8d−11
2(4d−7)),
while Theorem 3.2(1) and (21) give N−1⟨Re Tr Up⟩β ≥p−> 0, hence σfund ≤−ln p−= σ+.
Likewise, Theorem 2.2(2) gives mG ≥m−
G, while (21)–(22) give Varβ(Op0) = ⟨O2
p0⟩β −⟨Op0⟩2
β ≤V+,
and Theorem 3.2(2)–(3) give mG ≤−ln(C−/V+) = m+
G. Monotonicity of division and square root
on (0, ∞) immediately yields (27).
(2) As β →0+ at fixed d ≥3 and N ≥2, exact Pieri moments [4, 2] give
R
G(Re Tr U)2 dU = 1/cN
(equal to 1 for N = 2 and 1
2 for N ≥3), whence v1p = c−1
N + O(β) and rfund(β) =
β
cNN2 + O(β2).
Simultaneously κd(N, β) = Θ(β) and Md, M (2)
d
= Θ(1), so ε1, ε2 = O(β5) and e−10τ1 = O(β10),
yielding R(10)
cov = O(β8) = o(β4) = o(cNv2
1prfund(β)4). Thus
σ−= ln(1/β) + O(1),
σ+ = ln(cNN2/β) + O(β),
m−
G = 4 ln(1/β) + O(1),
m+
G = 4 ln(cNN2/β) + O(β)
(noting that cNv2
1p/V+ = cN(c−1
N )2/c−1
N + O(β) = 1 + O(β) cancels universally for all N ≥2!).
Dividing m±
G by σ∓and
√
σ∓yields
4 ln(1/β) + O(1)
ln(1/β) + O(1)
≤
mG
σfund
≤4 ln(1/β) + O(1)
ln(1/β) + O(1) ,
proving both limits in (28).
□
5. Quantitative Certificates, Interval Arithmetic, and Lean 4 Kernel
To evaluate all quantities in Theorem 4.1 without black-box special functions or numerical
quadrature, src/python/certify_glueball_ratio.py uses 120-digit mpmath.iv outward inter-
val arithmetic:
• Exact integer Pieri moments V (N)
k
(0) =
R
SU(N)(2 Re Tr U)k dU are generated via pruned
dynamic programming up to Kmax = 40 (N = 2), 36 (N = 3), and 28 (N = 4), giv-
ing certified series enclosures on Z(j)
SU(N)(s) with rigorous exponential tails |Rj,K(s)| ≤
Nj(Ns)K−j+1eNs/(K −j + 1)!.
• Exact binomial expansion evaluates κ2(d−1)
d
from ZSU(N)(jβ/N) (j = 0, . . . , m) and M2(d−1)
d
from Z(j)
SU(N)(mβ/N) (j = 0, . . . , m) with m = 2(d −1), while M(2)
d
≤max(m2, N 2 −m2) ·
ZSU(N)(mβ/N)1/m/ ˆw0(β).
• All 22 certified cases across d ∈{3, 4, 5} and SU(2), SU(3), SU(4) pass both the 120-digit
verifier and its 4-test pytest suite, and are exported to certificates/glueball_ratio_
certs.json.
The standalone Lean 4.36.0 proof kernel src/lean/GlueballRatioCerts.lean compiles cleanly
under lean -DwarningAsError=true with zero imports, zero sorry, and zero Classical.choice.
It mechanically proves:
(1) noncube_incidence_pair_bound, slab_edge_dichotomy, all four branches of Lemma 3.1
(noncube_cluster_ten_floor_*), tube_floor_sum, and cube_dim_cancellation; and
(2) exact integer cross-consistency (ratioCertValid) of all 22 outward-rounded entries of Ta-
ble 1 via kernel reduction (by decide, zero axioms in #print axioms).


GLUEBALL MASS GAP, STRING TENSION, AND MASS-TO-TENSION RATIO
13
Table 1. All 22 machine-certified, strictly outward-rounded two-sided enclosures
on σfund, mG, mG/σfund, and mG/√σfund across 3D, 4D, and 5D SU(N) Wilson
lattice Yang–Mills theory (Theorem 4.1). Every bracket matches both the 120-digit
mpmath.iv certificate bundle and the exact integer Lean 4.36.0 theorems cert_* in
src/lean/GlueballRatioCerts.lean.
d
Group
β
σfund ∈[σ−, σ+]
mG ∈[m−
G, m+
G]
mG/σfund
mG/√σfund
R(10)
cov /z′′
cube
3D
SU(2)
10−4
[6.860, 10.597]
[25.408, 42.431]
[2.397, 6.186]
[7.80, 16.21]
≤4.4 × 10−2
3D
SU(2)
10−5
[9.162, 12.900]
[34.618, 51.597]
[2.683, 5.632]
[9.63, 17.05]
≤4.4 × 10−6
3D
SU(2)
10−7
[13.767, 17.505]
[53.039, 70.018]
[3.029, 5.086]
[12.67, 18.88]
≤4.4 × 10−14
3D
SU(3)
10−4
[7.510, 12.101]
[28.010, 48.530]
[2.314, 6.463]
[8.05, 17.71]
≤1.2 × 10−1
3D
SU(3)
10−5
[9.813, 14.404]
[37.221, 57.614]
[2.584, 5.872]
[9.80, 18.40]
≤1.2 × 10−5
3D
SU(3)
10−7
[14.418, 19.009]
[55.641, 76.034]
[2.927, 5.274]
[12.76, 20.03]
≤1.2 × 10−13
3D
SU(4)
10−4
[7.759, 12.677]
[29.007, 50.897]
[2.288, 6.560]
[8.14, 18.28]
≤1.8 × 10−1
3D
SU(4)
10−6
[12.365, 17.282]
[47.428, 69.125]
[2.744, 5.591]
[11.40, 19.66]
≤1.8 × 10−9
4D
SU(2)
2 × 10−5
[7.827, 12.207]
[29.348, 48.847]
[2.404, 6.241]
[8.39, 17.46]
≤2.3 × 10−2
4D
SU(2)
10−5
[8.520, 12.900]
[32.120, 51.599]
[2.489, 6.057]
[8.94, 17.68]
≤1.4 × 10−3
4D
SU(2)
10−7
[13.125, 17.505]
[50.541, 70.018]
[2.887, 5.335]
[12.07, 19.33]
≤1.4 × 10−11
4D
SU(2)
10−10
[20.033, 24.413]
[78.172, 97.649]
[3.202, 4.875]
[15.82, 21.82]
≤1.4 × 10−23
4D
SU(3)
2 × 10−5
[8.382, 13.711]
[31.570, 55.014]
[2.302, 6.564]
[8.52, 19.01]
≤1.6 × 10−1
4D
SU(3)
10−5
[9.075, 14.404]
[34.343, 57.624]
[2.384, 6.350]
[9.04, 19.13]
≤1.0 × 10−2
4D
SU(3)
10−7
[13.681, 19.009]
[52.763, 76.034]
[2.775, 5.558]
[12.10, 20.56]
≤1.0 × 10−10
4D
SU(3)
10−10
[20.588, 25.917]
[80.395, 103.665]
[3.102, 5.036]
[15.79, 22.85]
≤1.0 × 10−22
4D
SU(4)
10−5
[9.320, 14.979]
[35.323, 59.930]
[2.358, 6.431]
[9.12, 19.64]
≤1.6 × 10−2
4D
SU(4)
10−7
[13.926, 19.584]
[53.743, 78.336]
[2.744, 5.626]
[12.14, 21.00]
≤1.6 × 10−10
5D
SU(2)
5 × 10−6
[8.800, 13.593]
[33.270, 54.374]
[2.447, 6.179]
[9.02, 18.33]
≤3.7 × 10−3
5D
SU(2)
10−7
[12.712, 17.505]
[48.918, 70.018]
[2.794, 5.509]
[11.69, 19.64]
≤5.9 × 10−10
5D
SU(3)
5 × 10−6
[9.282, 15.097]
[35.197, 60.443]
[2.331, 6.512]
[9.05, 19.84]
≤5.5 × 10−2
5D
SU(3)
10−7
[13.194, 19.009]
[50.846, 76.034]
[2.674, 5.763]
[11.66, 20.94]
≤8.8 × 10−9
−log10 β (4D Wilson Lattice Yang–Mills)
mG/σfund
(a) Two-Sided mG/σfund Enclosures (4D)
2
3
4
5
6
7
5
6
7
8
9
10
exact limit 4
4D SU(3) band
4D SU(2) brackets
−log10 β (4D SU(3))
mG/√σfund
(b) 4D SU(3) Ratio mG/√σfund
5
10
15
20
25
5
6
7
8
9
10
Certified two-sided band
4
√
ln(18/β)
Figure 1. Certified two-sided spectral-ratio enclosures in 4D Wilson lattice Yang–
Mills theory from Table 1. (a) Enclosures on mG/σfund for 4D SU(3) (shaded band)
and 4D SU(2) (vertical brackets) tightening monotonically onto the exact universal
strong-coupling limit 4 (Theorem 4.1(2)).
(b) Enclosures on mG/√σfund for 4D
SU(3) bracketing the exact leading asymptote 4
p
ln(18/β).
Figure 1 illustrates the certified 4D enclosures: as β decreases from 2 × 10−5 to 10−10, the
non-cube cluster ratio R(10)
cov /z′′
cube(0, 0) drops from ≤0.16 to ≤10−22, and the certified 4D SU(3)


14
LLUIS ERIKSSON
bracket on mG/σfund tightens smoothly from [2.302, 6.564] to [3.102, 5.036] around the universal
limit 4.
Remark 5.1 (Reproducibility). The 120-digit certifier (src/python/certify_glueball_ratio.py),
test suite (tests/test_glueball_ratio.py), certificate bundle (certificates/glueball_ratio_
certs.json), and standalone Lean 4.36.0 kernel (src/lean/GlueballRatioCerts.lean) are pack-
aged with the archival record at https://airr.science/papers/ARR-2026-7Q0QKC6WC58YMAN6/.
References
1. Sourav Chatterjee, Yang–Mills for probabilists, Probability and Analysis in Interacting Physical Systems,
Springer Proceedings in Mathematics & Statistics 283 (2019), 1–16.
2. Persi Diaconis and Mehrdad Shahshahani, On the eigenvalues of random matrices, Journal of Applied
Probability 31A (1994), 49–62.
3. Lluis Eriksson, Exact effective Polyakov-loop reduction, Dobrushin screening mass gaps, and dual-reflection
Peierls deconfinement phase transitions in d-dimensional SU(N) lattice Yang–Mills theory, AIRR (2026),
ARR-2026-5VB0J0CEGG8RE990.
4.
, Exact plaquette chromatic number, prefix-free surface entropy, and certified volume-uniform
string-tension lower bounds for d-dimensional SU(N) Wilson lattice Yang–Mills theory, AIRR (2026),
ARR-2026-40EBAXYFYK903B6R.
5.
, Exact reflection positivity, character diagonalization, Riccati–Bessel bounds, and all-coupling
transfer-matrix mass gaps for L-link SU(N) Wilson cylinders and finite spatial-slab gauge theories, AIRR
(2026), ARR-2026-0P7ATP57G18YN90M.
6.
, Extremal forward-forest gauge fixing, Bakry–Émery–Weingarten Wasserstein contraction, and
strong-coupling mass-gap thresholds for d-dimensional SU(N) Wilson lattice Yang–Mills theory, AIRR (2026),
ARR-2026-641N51J0VR9NGAYK.
7.
, One-factorization polymer bounds and sharp complex zero-free discs for d-dimensional SU(N) Wilson
lattice Yang–Mills theory, AIRR (2026), ARR-2026-6B99M5B5GM89WV1B.
8. Sacha Friedli and Yvan Velenik, Statistical mechanics of lattice systems: A concrete mathematical introduction,
Cambridge University Press, Cambridge, 2017.
9. Roman Kotecký and David Preiss, Cluster expansion for abstract polymer models, Communications in
Mathematical Physics 103 (1986), no. 3, 491–498.
10. Biagio Lucini, Michael Teper, and Urs Wenger, Glueballs and k-strings in SU(N) gauge theories: calculations
with improved operators, Journal of High Energy Physics 2004 (2004), no. 06, 012.
11. Gernot Münster, Strong coupling expansions for the mass gap in lattice gauge theories, Nuclear Physics B 190
(1981), no. 2, 439–453.
12. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
13. Erhard Seiler, Gauge theories as a problem of constructive quantum field theory and statistical mechanics,
Lecture Notes in Physics, vol. 159, Springer-Verlag, Berlin, 1982.
14. Koichi Seo, Glueball mass estimate by strong coupling expansion in lattice gauge theories, Nuclear Physics B
209 (1982), no. 1, 200–216.
15. Michael J. Teper, SU(n) gauge theories in 2 + 1 dimensions, Physical Review D 59 (1998), no. 1, 014512.
16. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science
