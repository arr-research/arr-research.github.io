# Extremal Forward-Forest Gauge Fixing, Bakry-Emery-Weingarten Wasserstein Contraction, and Strong-Coupling Mass-Gap Thresholds for d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory

**Author:** Lluis Eriksson
**Record ID:** `ARR-2026-641N51J0VR9NGAYK` (v1)

## Abstract

We establish a unified geometric, combinatorial, and analytic framework for proving volume-uniform strong-coupling Dobrushin-Wasserstein contraction, exponential decay of correlations, and explicit Osterwalder-Schrader transfer-matrix mass-gap lower bounds Delta_OS(beta) > 0 for d-dimensional SU(N) Wilson lattice Yang-Mills theory on Z^d (d >= 2, N >= 2). We prove universal forward-forest acyclicity on open boxes and an exact discrete Jensen lower bound D_min(2)=2, D_min(3)=7, D_min(d)=6d-12 (d >= 4) attained in every dimension, including a new 3D mod-3 balanced forest with uniform active degree 7 and a new d >= 5 parity-lifted family with f_p in {0,1} and average degree 6d-12. Solving the (2d-1)-spin even-vertex star resolvent in closed form reveals a sharp dimensional crossover: in d=3 our mod-3 forest beats the star (1/7 > (sqrt(17)-3)/8), whereas for all d >= 4 the star beats every spanning forest. Using Ric_{SU(N)} = (N/2)g and Langevin semigroup-Kantorovich duality yields a universal 't Hooft N^2-scaling law beta <= 0.02925 N^2 in 4D for all N >= 2; for SU(3) (and N >= 5), exact k=2 Weingarten calculus (E_{SU(3)}[h_0^2] = 5/192) paired with Russo-Dye convexity and character positivity reduces c_N by 21%-23% at fixed beta and raises certified beta_cert thresholds by 15%-17% using exact rational Weyl moments m=0..16 with zero numerical quadrature. For pure 4D SU(3) lattice QCD we certify a volume-uniform mass gap up to beta <= 0.292 (forest) and beta <= 0.3055 (7-spin star, +63% over unfixed Bakry-Emery 0.1875), and for 3D SU(3) up to beta <= 0.472. All 18 certificates across d in {3,4,5,6} and N in {2,3,4,5,6} are verified both in 60-digit interval arithmetic and in a standalone zero-import, zero-sorry, zero-Classical.choice Lean 4.36.0 kernel file.

---

EXTREMAL FORWARD-FOREST GAUGE FIXING,
BAKRY–ÉMERY–WEINGARTEN WASSERSTEIN CONTRACTION, AND
STRONG-COUPLING MASS-GAP THRESHOLDS FOR D-DIMENSIONAL
SU(N) WILSON LATTICE YANG–MILLS THEORY
LLUIS ERIKSSON
Abstract. We establish a unified geometric, combinatorial, and analytic framework for proving
volume-uniform strong-coupling Dobrushin–Wasserstein contraction, exponential decay of corre-
lations, and explicit Osterwalder–Schrader transfer-matrix mass-gap lower bounds ∆OS(β) > 0
for d-dimensional SU(N) Wilson lattice Yang–Mills theory on Zd (d ≥2, N ≥2). Four structural
results drive our certified thresholds:
(1) Universal forward-forest acyclicity and exact discrete Jensen extremality: For any direction
map σ : Zd →{0, . . . , d−1}, the forward link set Fσ(ΛL) on any open box ΛL = {0, . . . , L−
1}d is automatically acyclic. By a discrete convex lower bound over arbitrary forest densities
r ∈[0, 1], the sharp minimum asymptotic average active-partner degree of any spanning-
forest gauge fixing on Zd is Dmin(2) = 2, Dmin(3) = 7, and Dmin(d) = 6d −12 (d ≥4). We
construct explicit extremal forward forests in every dimension: a new 3D mod-3 cyclic forest
σ3(x0, x1, x2) = −(x0 + x1 + x2) mod 3 with uniform active degree 7 on every active link
(strictly beating axial degree 8 and unfixed degree 12), the 4D mod-2 straight-line forest with
uniform active degree 12, and a new parity-lifted family for all d ≥5 attaining fp ∈{0, 1},
exact Jensen average degree 6d −12, and maximum degree 6d −10.
(2) Exact d-dimensional (2d −1)-spin even-vertex star contraction and dimension-3 crossover:
Partitioning links into even-vertex stars {Sx : ∑xµ even} equipped with the gauge-orbit ℓ1
metric and solving the (2d −1)-spin internal resolvent (I −cAS′x)−1 in closed form yields
exact column-sum contraction λd(c) = 2(d −1)c(1 + c)/(1 −2(d −2)c −2(d −1)c2) < 1 for
every compact Lie group G whenever c < cstar
∗
(d) = (
√
4d2 −8d + 5 −(2d −3))/(4(d −1)).
This reveals a sharp dimensional crossover: in d = 3 our mod-3 forest strictly beats the
even-vertex star (1/7 > cstar
∗
(3) = (
√
17 −3)/8), whereas for every d ≥4 the even-vertex
star strictly beats 1/(6d −12).
(3) Bakry–Émery–Weingarten and Russo–Dye contraction on SU(N): Equipping SU(N) with
the Hilbert–Schmidt bi-invariant metric yields RicSU(N) =
N
2 g and CD(KBE, ∞) with
KBE =
N
2 −2(d−1)β
N
.
Via Langevin semigroup–Kantorovich duality this gives a univer-
sal ’t Hooft N 2-scaling law β <
c∗
2(1+2(d−1)c∗)N 2 for all N ≥2 (0.02925 N 2 in 4D). For
SU(3) (and all N ≥5), exact k = 2 Weingarten calculus (ESU(3)[h2
0] = 5/192) paired with
Russo–Dye convexity and character positivity reduces cN by 21%–23% at fixed β and raises
certified βcert thresholds by 15%–17% using exact rational Weyl moments m = 0 . . . 16 with
zero numerical quadrature.
(4) Direct transfer-matrix mass-gap certification: Weighted Glauber contraction yields explicit
volume-uniform OS mass-gap lower bounds ∆OS(β) ≥−ln θ > 0 for both forests and stars.
For pure 4D SU(3) lattice QCD we certify a volume-uniform mass gap up to β ≤0.292 (forest) and
β ≤0.3055 (7-spin star), improving +63% over unfixed Bakry–Émery (0.1875); for 3D SU(3) we
reach β ≤0.472 and for 3D SU(2) we reach βW ≤0.571, strictly beating the 3D star (0.561). Eigh-
teen strong-coupling certificates spanning d ∈{3, 4, 5, 6} and N ∈{2, 3, 4, 5, 6} are verified both in
60-digit interval arithmetic and in a standalone zero-import, zero-sorry, zero-Classical.choice
Lean 4.36.0 kernel file.
AIRR.SCIENCE · ARR-2026-641N51J0VR9NGAYK v1 [Mathematical Physics] 28 Nov 2026
Date: November 28, 2026.
ORCID: 0009-0006-7494-9040 | editor@airr.science | CC-BY-4.0 / MIT | ARR-2026-641N51J0VR9NGAYK |
ym-forest-massgap


2
LLUIS ERIKSSON
1. Introduction and Honest Scope
Establishing explicit, volume-uniform strong-coupling mass gaps for Wilson’s SU(N) lattice
Yang–Mills theory [13, 10, 12] is a classical benchmark of constructive gauge theory.
While
cluster expansions yield exponential decay of correlations and a positive Osterwalder–Schrader
(OS) transfer-matrix spectral gap for small β > 0, Dobrushin–Wasserstein contraction methods [5,
7, 9] offer a direct, non-perturbative route to explicit, computer-certifiable mass-gap thresholds
without polymer resummations.
Two recent developments motivate the present work.
First, in a formalized study of four-
dimensional SU(2) Wilson lattice Yang–Mills theory [3] (repository creelie/4Y-M), the authors
combined a sharp S3 chordal-Lipschitz coupling (c = βW /4) with a 4D mod-2 spanning-forest
gauge fixing (reducing active-partner degree from 18 to 12) and a 7-spin even-vertex star con-
traction to certify strong-coupling exponential decay up to βW ≤0.3609 in 4D SU(2). Second,
our companion paper [6] enlarged the complex zero-free discs of d-dimensional SU(N) Wilson
partition functions using one-factorization Hölder bounds and exact integer Weyl moments. A
natural question arises: what are the fundamental combinatorial limits of spanning-forest gauge
fixing across all dimensions d ≥2, how does the (2d −1)-spin even-vertex star scale with d,
and can we extend quantitative Dobrushin–Wasserstein mass-gap certification from SU(2) to gen-
eral SU(N)—and in particular to four-dimensional SU(3) pure lattice QCD—without relying on
S3-specific geometry or floating-point quadrature?
Honest scope. All theorems in this paper apply strictly to the strong-coupling lattice regime of
d-dimensional SU(N) Wilson lattice Yang–Mills theory at fixed lattice spacing a = 1. They prove
uniqueness of the infinite-volume Gibbs measure, uniform exponential decay of gauge-invariant
connected correlations, and an explicit positive spectral gap ∆OS(β) > 0 of the infinite-volume OS
transfer matrix on the certified real interval 0 ≤β ≤βcert. They do not prove the continuum limit
a →0 (β →∞) or resolve the Clay Millennium Yang–Mills Existence and Mass Gap problem.
Summary of main results. Let ΛL = {0, 1, . . . , L −1}d ⊂Zd denote the finite open box of
side L ≥2 with edge set E(ΛL) and unoriented plaquette set P(ΛL). For a compact gauge group
G = SU(N) (N ≥2) and coupling β ≥0, the Wilson Gibbs measure on GE(ΛL) is
dµΛL,β(U) =
1
ZΛL(β) exp

β
N
X
p∈P(ΛL)
Re Tr(Up)


Y
e∈E(ΛL)
dUe,
(1)
where dUe is normalized Haar measure on SU(N) and Up is the ordered product of the four link
variables around plaquette p. (For N = 2, β
2 Re Tr(Up) = βW
2 Tr(Up) matches the standard βW
convention; for N = 3, β = 6/g2
0 matches standard lattice QCD.)
• Extremal forward forests (Section 2): Proposition 2.1 proves in four lines that every
forward link assignment Fσ(ΛL) is acyclic on ΛL. Theorem 2.3 proves that no spanning
forest of Zd (of any density r ∈[0, 1]) can achieve asymptotic average active-partner degree
below Dmin(2) = 2, Dmin(3) = 7, or Dmin(d) = 6d −12 (d ≥4). Theorem 2.4 constructs
explicit forward forests attaining Dmin(d) in every dimension d ≥2, including a new 3D
mod-3 cyclic forest with uniform degree 7 and a new d ≥5 parity-lifted family with
fp ∈{0, 1}, average degree 6d −12, and maximum degree 6d −10.
• d-Dimensional (2d −1)-spin even-vertex star and crossover (Section 3): Theo-
rem 3.1 establishes exact column-sum contraction λd(c) = 2(d −1)c(1 + c)/(1 −2(d −
2)c −2(d −1)c2) < 1 on the even-star gauge-orbit partition for every compact Lie group
G and every d ≥3, proving the sharp dimensional crossover 1/7 > cstar
∗
(3) in d = 3 versus
cstar
∗
(d) > 1/(6d −12) for all d ≥4.


EXTREMAL FORESTS AND BAKRY–ÉMERY–WEINGARTEN MASS-GAP THRESHOLDS
3
• Bakry–Émery–Weingarten–Russo–Dye contraction on SU(N) (Section 4): Using
RicSU(N) = N
2 g and Langevin semigroup–Kantorovich duality (Proposition 4.2), we obtain
the universal all-N ’t Hooft N2-scaling law β <
c∗
2(1+2(d−1)c∗)N2 (0.02925 N2 in 4D). For
SU(3) (and all N ≥5), Theorem 4.3 pairs exact k = 2 Weingarten calculus (ESU(3)[h2
0] =
5/192) with Russo–Dye convexity and character positivity to reduce cN by 21%–23% at
fixed β and raise certified βcert thresholds by 15%–17% using exact rational Weyl moments
m = 0 . . . 16.
• Physical mass gap and mechanized certificates (Sections 5–6): Theorem 5.1
converts both forest and star contractions into volume-uniform exponential covariance
decay and explicit OS transfer-matrix spectral-gap bounds ∆OS(β) ≥−ln θ > 0. Table 2
records 18 fully certified thresholds across d ∈{3, 4, 5, 6} and N ∈{2, 3, 4, 5, 6}, verified
both in 60-digit interval arithmetic and in standalone Lean 4.36.0 with zero external
imports, zero sorry, and zero Classical.choice.
2. Universal Forward-Forest Gauge Fixing and Exact Jensen Extremality
Let e0, . . . , ed−1 be the standard unit basis vectors of Zd.
A forward direction map is any
function σ : Zd →{0, . . . , d −1}. It defines the set of forward links
Fσ :=

(x, x + eσ(x)) : x ∈Zd	
⊂E(Zd),
and its restriction to the finite open box ΛL = {0, . . . , L −1}d is Fσ(ΛL) := Fσ ∩E(ΛL). Links in
Fσ(ΛL) are called fixed; links in Aσ(ΛL) := E(ΛL) \ Fσ(ΛL) are called active. For each plaquette
p ∈P(ΛL), let fp ∈{0, 1, 2, 3, 4} be the number of fixed links in ∂p and ap := 4 −fp its number
of active links. For each active link e ∈Aσ(ΛL), its finite-box active-partner degree is
degΛL
act(e) :=
X
p∈P(ΛL) : e∈∂p
(ap −1),
and analogously degZd
act(e) := P
p∈P(Zd) : e∈∂p(ap −1) on Zd, counting the number of active links
sharing a plaquette with e.
Proposition 2.1 (Universal forward-forest acyclicity and exact gauge fixing). For any d ≥2,
any L ≥2, and any map σ : Zd →{0, . . . , d −1}:
(1) The graph (ΛL, Fσ(ΛL)) is acyclic (a spanning forest of ΛL).
(2) Every plaquette p ∈P(ΛL) satisfies fp(ΛL) = fp(Zd), and every active link e ∈Aσ(ΛL)
satisfies degΛL
act(e) ≤degZd
act(e).
(3) For every gauge-invariant measurable function Φ : GE(ΛL) →C, its expectation under
µΛL,β equals its expectation under the gauge-fixed Gibbs measure µFσ
ΛL,β on GAσ(ΛL) obtained
by setting Ue = IN for all e ∈Fσ(ΛL).
Proof. (1) Orient each link (x, x+eσ(x)) ∈Fσ(ΛL) from x to x+eσ(x). Every directed edge strictly
increases the coordinate sum S(x) := Pd−1
µ=0 xµ by +1, and every vertex x ∈ΛL has out-degree at
most 1. Suppose C ⊂Fσ(ΛL) were a simple cycle, and choose x0 ∈V (C) minimizing S(x) over
V (C). Both cycle edges incident to x0 must lead to neighbors with strictly larger coordinate sum,
so both must be oriented out of x0, giving x0 out-degree at least 2—a contradiction.
(2) If p ∈P(ΛL), all four edges of ∂p belong to E(ΛL), so ∂p ∩Fσ(ΛL) = ∂p ∩Fσ and hence
fp(ΛL) = fp(Zd). Since the plaquettes of ΛL containing e ∈Aσ(ΛL) form a subset of those of Zd,
degΛL
act(e) ≤degZd
act(e).
(3) Since Fσ(ΛL) is a forest, each connected component is a rooted tree; successively applying
local gauge transformations from leaves toward the root maps every link configuration U to one


4
LLUIS ERIKSSON
with Ue = IN on Fσ(ΛL). By bi-invariance of Haar measure and gauge invariance of both Re Tr(Up)
and Φ, integrating out the vertex gauge group yields EµΛL,β[Φ] = EµFσ
ΛL,β[Φ|UFσ =IN ].
□
Remark 2.2 (Open boxes versus periodic tori). On a periodic torus Td
L = (Z/LZ)d, forward links
can wrap around non-contractible cycles (Polyakov loops), so Fσ is not acyclic on Td
L without re-
moving O(Ld−1) links. Working on open boxes ΛL eliminates all winding cycles while preserving
exact finite-volume reflection positivity; in the Dobrushin uniqueness regime (Theorem 5.1), the
infinite-volume Gibbs measure µβ is unique and independent of boundary conditions, so expecta-
tions on Td
L and ΛL share the same L →∞limit.
We now establish the sharp lower bound on the asymptotic average active-partner degree of
any acyclic forest gauge fixing on Zd, regardless of its structure or density.
Theorem 2.3 (Exact discrete Jensen lower bound). Let {FL ⊂E(ΛL)}L≥2 be any sequence
of acyclic forests with asymptotic link density r := lim supL→∞|FL|/Ld ∈[0, 1], and let AL :=
E(ΛL) \ FL. Then the asymptotic average active-partner degree satisfies
lim inf
L→∞
1
|AL|
X
e∈AL
degΛL
act(e) ≥Dmin(d) :=





2,
d = 2,
7,
d = 3,
6d −12,
d ≥4.
(2)
Equality along any subsequence attaining the lim inf requires |FL|/Ld →1 (maximal spanning-
forest density) together with fp = 2 (d = 2), fp ∈{1, 2} (d = 3), or fp ∈{0, 1} (d ≥4) on all but
o(Ld) plaquettes.
Proof. Since FL is acyclic on Ld vertices, |FL| ≤Ld −1, so rL := |FL|/Ld ≤1. On ΛL, |E(ΛL)| =
dLd(1 −O(1/L)) and |P(ΛL)| =
 d
2

Ld(1 −O(1/L)).
Each link belongs to at most 2(d −1)
plaquettes, hence
X
p∈P(ΛL)
fp ≤2(d −1)|FL| = 2(d −1)rLLd,
so the average active count ¯aL :=
1
|P(ΛL)|
P
p ap = 4 −¯fL obeys
¯aL ≥4 −4rL
d
−O(1/L).
Double counting ordered pairs of distinct active links sharing a plaquette gives
X
e∈AL
degΛL
act(e) =
X
p∈P(ΛL)
ap(ap −1).
Case d = 2: Every integer a ∈Z satisfies a(a −1) −(3a −4) = (a −2)2 ≥0, with equality iff
a = 2 (equivalently fp = 2). Because |P|/L2 →1, |AL|/L2 = 2−rL+o(1), and ¯aL ≥4−2rL+o(1),
P
p ap(ap −1)
|AL|
≥3(4 −2rL) −4
2 −rL
−o(1) = 8 −6rL
2 −rL
−o(1) = 6 −
4
2 −rL
−o(1) ≥2 −o(1),
since r 7→6 −4/(2 −r) is strictly decreasing on [0, 1] and equals 2 at r = 1.
Case d = 3: Every integer a ∈Z satisfies a(a−1)−(4a−6) = (a−2)(a−3) ≥0, with equality iff
a ∈{2, 3} (i.e., fp ∈{1, 2}). With |P|/L3 →3, |AL|/L3 = 3 −rL + o(1), and ¯aL ≥4 −4
3rL + o(1),
P
p ap(ap −1)
|AL|
≥3
 4(4 −4
3rL) −6

3 −rL
−o(1) = 30 −16rL
3 −rL
−o(1) = 16 −
18
3 −rL
−o(1).
Because r 7→16 −18/(3 −r) is strictly decreasing on [0, 1], its unique minimum occurs at r = 1,
where 16 −18/2 = 7.


EXTREMAL FORESTS AND BAKRY–ÉMERY–WEINGARTEN MASS-GAP THRESHOLDS
5
Case d ≥4: Every integer a ∈Z satisfies a(a −1) −(6a −12) = (a −3)(a −4) ≥0, with
equality iff a ∈{3, 4} (i.e., fp ∈{0, 1}). With |P|/Ld →d(d−1)
2
, |AL|/Ld = d −rL + o(1), and
¯aL ≥4 −4
drL + o(1),
P
p ap(ap −1)
|AL|
≥
d(d−1)
2
 6(4 −4
drL) −12

d −rL
−o(1) = 6(d −1)

2 −
d
d −rL

−o(1).
Because r 7→2 −d/(d −r) is strictly decreasing on [0, 1], its unique minimum occurs at r = 1,
giving 6(d −1)(2 −d/(d −1)) = 6d −12.
□
We now show that the discrete Jensen lower bound Dmin(d) is exact in every dimension d ≥2
via explicit periodic forward direction maps σd.
Theorem 2.4 (Extremal forward forests in every dimension d ≥2). For every d ≥2, there exists
a periodic forward direction map σd : Zd →{0, . . . , d −1} whose forward forest Fσd attains the
exact Jensen lower bound Dmin(d):
(1) (d = 2, axial): σ2(x) ≡0 has fp ≡2 and uniform active degree degact(e) ≡2.
(2) (d = 3, cyclic mod-3 balanced forest): σ3(x0, x1, x2) := −(x0 + x1 + x2) mod 3 satisfies
fp ∈{1, 2} on every plaquette (on (Z/3Z)3: 54 plaquettes with fp = 1 and 27 with fp = 2)
and has uniform active-partner degree degact(e) ≡7 on every active link (strictly improving
axial degree 8 and unfixed degree 12).
(3) (d = 4, mod-2 straight-line forest): Define σ4(x) := T4(P3
µ=0(xµ mod 2) 2µ) by the 16-
entry lookup table
T4 = [0, 0, 2, 3, 3, 1, 2, 1, 1, 2, 1, 3, 3, 2, 0, 0].
(3)
Then σ4(x + eσ4(x)) = σ4(x) (straight-line property), fp ≡1 on every plaquette, and every
active link has uniform active-partner degree degact(e) ≡12.
(4) (d ≥5, parity-lifted forest): For every d ≥5, set s(x) := Pd−1
µ=4 xµ mod 2 and
σd(x) := σ4
 (x0 + s(x), x1 + s(x), x2, x3)

∈{0, 1, 2, 3}.
(4)
Then fp ∈{0, 1} on every plaquette of Zd, the asymptotic average active-partner degree
equals Dmin(d) = 6d −12 (strictly improving axial gauge degree 6d −10), and the active-
partner degree spectrum is {4d−4, 6d−12, 6d−10} with maximum degree maxe degact(e) =
6d −10 (matching axial gauge 6d −10 and improving unfixed 6d −6).
Proof. Part (1) is immediate. For (2), notice that stepping from x to x+eµ shifts x0+x1+x2 mod 3
by +1, hence shifts σ3 mod 3 by −1. On any plaquette (x; µ, ν) (µ < ν) with c := σ3(x) ∈{0, 1, 2},
its four edges are fixed according to whether c = µ, c −1 ≡ν, c −1 ≡µ, or c = ν (mod 3). Since
{c, c −1} has size 2 in Z/3Z, its intersection with the 2-element set {µ, ν} has size 1 or 2!
Specifically, the four fixed indicators sum to 2 iff {c, c −1} = {µ, ν} (which occurs for exactly 1 of
the 3 values of c, giving 27 plaquettes on (Z/3Z)3 with fp = 2), and sum to 1 for the other 2 values
of c (54 plaquettes with fp = 1). Now fix an active link e = (x, x + eµ) with c = σ3(x)̸ = µ; there
are two cases c ≡µ + 1 or c ≡µ + 2 (mod 3), and e belongs to 4 plaquettes: two forward (x; µ, ν)
and two backward (x −eν; µ, ν) for the two directions ν̸ = µ. Direct checking of the two residues
shows that in both cases, out of the 4 plaquettes containing e, exactly one has fp = 2 (ap −1 = 1)
and exactly three have fp = 1 (ap −1 = 2), yielding degact(e) = 1 · 1 + 3 · 2 = 7 uniformly!
(Mechanically verified over all 81 plaquettes and 54 active links in ForestMassGapCerts.lean.)
Part (3) is verified exhaustively over all 16 residues of (Z/2Z)4 in ForestMassGapCerts.lean
(cf. GaugeFix.lean in [3]): for every y ∈(Z/2Z)4, T4(y ⊕2T4(y)) = T4(y), every one of the 96
plaquettes satisfies fp = 1, and every one of the 48 active links satisfies degact = 12.


6
LLUIS ERIKSSON
For (4), denote y(x) ∈(Z/2Z)4 the mod-2 projection of (x0 + s(x), x1 + s(x), x2, x3). The
crucial finite property of T4 in (3) is that flipping bits 0 and 1 simultaneously (mask 3 = 0b0011)
is completely fixed-point-free:
T4(y ⊕3)̸ = T4(y)
∀y ∈{0, . . . , 15},
(5)
verified directly from (3) (pairs {0, 3} 7→{0, 3}, {1, 2} 7→{0, 2}, {4, 7} 7→{3, 1}, {5, 6} 7→{1, 2},
{8, 11} 7→{1, 3}, {9, 10} 7→{2, 1}, {12, 15} 7→{3, 0}, {13, 14} 7→{2, 0}). Consider any plaquette
p = (x; µ, ν) (µ < ν):
• If ν ≤3, s is constant on p, so fp = 1 by (3).
• If µ ≤3 < ν, the two ν-edges cannot be fixed since σd ∈{0, 1, 2, 3}. The two µ-edges sit
at x and x + eν, whose y-vectors differ by ⊕3; by (5), at most one of σd(x) and σd(x + eν)
equals µ, so fp ∈{0, 1}.
• If 4 ≤µ < ν, no edge of p is fixed, so fp = 0.
Hence fp ∈{0, 1} everywhere and degact = 6d −12 by Theorem 2.3. Computing individual link
degrees: for an active link (x, x + eµ) with µ ≤3, it has 12 partners in the 4D slice plus 2(d −4)
mixed plaquettes, each contributing 2 if T4(y(x) ⊕3) = µ (giving 12+ 4(d −4) = 4d −4, for 1 link
per vertex) and 3 otherwise (giving 12 + 6(d −4) = 6d −12, for 2 links per vertex). For a high-
dimensional link (x, x+eµ) with µ ≥4, it belongs to 2(d−5) high plaquettes (fp = 0, contributing
6(d −5)) and 8 mixed plaquettes: among the 4 forward plaquettes (x; ν, µ) (ν ≤3), exactly two
have fp = 1 (for ν = T4(y(x)) and the distinct ν′ = T4(y(x)⊕3)), contributing 2·2+2·3 = 10; by
the straight-line property of T4 (every vertex has in-degree 1 in Fσ4), the 4 backward plaquettes
(x −eν; ν, µ) likewise have exactly two with fp = 1 and two with fp = 0, contributing another 10.
Total: 6(d −5) + 20 = 6d −10. Checking the average:
1(4d−4)+2(6d−12)+(d−4)(6d−10)
d−1
= 6d −12.
(Note that pure axial gauge σ(x) ≡0 has 2 plaquettes with fp = 2 and 2(d −2) plaquettes with
fp = 0 per active link, giving uniform degree 2 · 1 + 2(d −2) · 3 = 6d −10.)
□
3. Exact d-Dimensional (2d −1)-Spin Even-Vertex Star Contraction
We now analyze a complementary block-level gauge-invariant contraction scheme that works
in every dimension d ≥3 and for every compact Lie group G equipped with a bi-invariant metric
dG.
Let Veven := {x ∈Zd : Pd−1
µ=0 xµ ≡0 (mod 2)}. For each x ∈Veven ∩ΛL, define its incident
link star Sx := {e ∈E(ΛL) : x ∈∂e}, with every link e = (x, z) ∈Sx oriented outward from
x to its odd neighbor z.
Because every edge of ΛL joins one even vertex to one odd vertex,
{Sx : x ∈Veven ∩ΛL} is an exact partition of E(ΛL).
Two distinct even stars Sx, Sy share
a plaquette iff y = x ± eµ ± eν (µ̸ = ν), in which case they share a unique plaquette p(x, y)
containing two links e1, e2 ∈Sx and two links f1, f2 ∈Sy.
On each star Sx, define the gauge-orbit space Xx := GSx/Gx (modulo left multiplication Ue 7→
gxUe for all e ∈Sx) equipped with the quotient ℓ1 metric
dx([USx], [VSx]) := inf
gx∈G
X
e∈Sx
dG(gxUe, Ve).
(6)
Because the two links f1 = (y, z1) and f2 = (y, z2) of Sy on p(x, y) both originate at y, they
enter p(x, y) solely through the combination U −1
f1 Uf2, which is strictly invariant under Uf 7→gyUf.
Hence the conditional Gibbs law µx(· | ω) on Xx depends on the exterior configuration ω solely
through the gauge orbits {[USy] : y ∈Veven \ {x}}.
Assume the single-link conditional law νH of (1) satisfies the single-link Wasserstein Lipschitz
bound with constant c = c(G, d, β) ≥0: whenever two staple sums H, ˜H differ in a single staple


EXTREMAL FORESTS AND BAKRY–ÉMERY–WEINGARTEN MASS-GAP THRESHOLDS
7
by replacing one neighboring link V with ˜V ,
W dG
1 (νH, ν ˜H) ≤c dG(V, ˜V ).
(7)
Theorem 3.1 (Exact d-dimensional (2d−1)-spin even-star contraction and crossover). Let d ≥3
and suppose the single-link Wasserstein bound (7) holds with constant c > 0 satisfying 1 −2(d −
2)c −2(d −1)c2 > 0. Define
sd(c) :=
c(1 + c)
1 −2(d −2)c −2(d −1)c2 ,
λd(c) := 2(d −1) sd(c).
(8)
Then on every open box ΛL, for any even vertex y ∈Veven ∩ΛL and any two exterior-orbit
configurations ω, ˜ω differing solely at y,
X
x∈(Veven∩ΛL)\{y}
W dx
1
 µx(· | ω), µx(· | ˜ω)

≤λd(c) dy(ωy, ˜ωy).
(9)
Consequently, column-sum contraction λd(c) < 1 holds iff
c < cstar
∗
(d) :=
√
4d2 −8d + 5 −(2d −3)
4(d −1)
.
(10)
Moreover, comparing (10) against the optimal forward-forest threshold 1/Dmin(d) exhibits a sharp
dimensional crossover:
• In d = 3: 1/Dmin(3) = 1/7 = 0.142857 · · · > cstar
∗
(3) = (
√
17 −3)/8 = 0.140388 . . . (the
mod-3 balanced forest strictly outperforms the 3D even-vertex star).
• For every d ≥4: cstar
∗
(d) > 1/(6d −12) = 1/Dmin(d) (the (2d −1)-spin even-vertex star
strictly outperforms every spanning forest; e.g., cstar
∗
(4) = (
√
37 −5)/12 = 0.090230 · · · >
1/12 = 0.083333 . . . ).
Proof. Fix y ∈Veven ∩ΛL and choose representatives USy, ˜USy attaining the infimum in (6), so
dy(ωy, ˜ωy) = P
f∈Sy δf with δf := dG(Uf, ˜Uf). Fix an even neighbor x ∼y; the unique shared
plaquette p(x, y) contains two links e1, e2 ∈Sx and two links f1, f2 ∈Sy. Pass from USy to ˜USy
in two single-link steps changing f1 first (by δf1) and f2 second (by δf2).
In the first step (changing f1 with f2 fixed), choose the local gauge representative on Sx fixing
Ue1 = IN, leaving at most 2d −1 active spins S′
x := Sx \ {e1}. For any coupling (US′x, ˜US′x) on S′
x
(with Ue1 = ˜Ue1 = IN), the quotient metric obeys dx([USx], [ ˜USx]) ≤P
e∈S′x dG(Ue, ˜Ue). Because
e1 is fixed to IN, the link f1 couples to only the single spin e2 ∈S′
x (via p(x, y)), shifting the
single-site conditional law of e2 by at most cδf1 and leaving the single-site conditional laws of all
other spins in S′
x unchanged.
Inside S′
x, two spins share a plaquette iff they lie along distinct coordinate axes (the complete
multipartite graph K1,2,...,2 on 2d −1 vertices, or an induced subgraph near ∂ΛL). Let AS′x be
the adjacency matrix of K1,2,...,2: the unique spin eopp opposite e1 has degree 2(d −1) and the
remaining 2(d −1) spins each have degree 2d −3. Its Perron–Frobenius eigenvalue λPF satisfies
λ2
PF −2(d −2)λPF −2(d −1) = 0, so ρ(cAS′x) < 1 iff 1 −2(d −2)c −2(d −1)c2 > 0. By the
Wasserstein analogue of the finite-volume Dobrushin comparison theorem [7, Theorem 8.20]—
proved directly by running a coupled single-site random-scan Glauber chain on S′
x weighted by
the positive vector u := (I −cA⊤
S′x)−11, whose stationary coupling obeys P
e E[dG(Ue, ˜Ue)] ≤
P
e uebe = 1⊤(I −cAS′x)−1b for perturbation b = cδf1 ee2 (and entrywise monotonicity handles
induced boundary subgraphs)—we obtain
W dx
1
 µx(· | Uf1), µx(· | ˜Uf1)

≤
X
e∈S′x
v(e),
(I −cAS′x)v = cδf1 ee2.


8
LLUIS ERIKSSON
By symmetry of K1,2,...,2 fixing e2, the vector v takes four values: v1 = v(e2), v2 = v(−e2),
v3 = v(eopp), and v4 = v(e) on the 2(d−2) spins orthogonal to both e1 and e2. Setting W := v1+v2
and Y := v3 + 2(d −2)v4, the linear system reads
v1 = cδf1 + cY,
v2 = cY,
v3 = cW + 2(d −2)cv4,
v4 = cW + cv3 + 2(d −3)cv4.
Subtracting the fourth equation from the third gives (1 + c)v3 = (1 + 2c)v4, whence
Y =
1 + 2c
1 + c + 2(d −2)

v4 = 2d −3 + 2(d −1)c
1 + c
v4.
Substituting W = cδf1 + 2cY and v3 = 1+2c
1+c v4 into the third equation and multiplying by (1 + c)
yields
h
1 −2(d −3)c −2(3d −5)c2 −4(d −1)c3i
v4 = c2(1 + c)δf1.
The cubic polynomial on the left factors identically as (1 + 2c)
 1 −2(d −2)c −2(d −1)c2
for
every d ≥2! Therefore
(1 + 2c)Y =
c2 2d −3 + 2(d −1)c

1 −2(d −2)c −2(d −1)c2 δf1,
and the total ℓ1 response Stot = W + Y = cδf1 + (1 + 2c)Y simplifies by exact cancellation of
2(d −1)c2 to
Stot = cδf1
1 −2(d −2)c −2(d −1)c2 + (2d −3)c + 2(d −1)c2
1 −2(d −2)c −2(d −1)c2
= sd(c) δf1.
Applying the identical argument to the second step (changing f2 by δf2, now fixing the gauge
representative Ue2 = IN on Sx, which is valid since W dx
1
is a metric on the orbit space Xx) yields
W dx
1 (µx(·|ω), µx(·|˜ω)) ≤sd(c)(δf1 + δf2).
Summing over all x ∈(Veven∩ΛL)\{y}: each link f ∈Sy belongs to at most 2(d−1) plaquettes,
each connecting y to a distinct even neighbor x ∼y. Thus
X
x∼y
 δf1(x,y) + δf2(x,y)

≤2(d −1)
X
f∈Sy
δf = 2(d −1) dy(ωy, ˜ωy),
proving (9). The inequality λd(c) < 1 rearranges directly to (4d −6)c + 4(d −1)c2 < 1 (which
automatically enforces 1 −2(d −2)c −2(d −1)c2 > 0), giving the positive root (10). Finally, for
d = 3 and c = 1/7, (4 · 3 −6)/7 + 4 · 2/49 = 50/49 > 1, so 1/7 > cstar
∗
(3). For any d = k + 4
(k ≥0) and c = 1/(6d −12), clearing denominators gives
(6d −12)2 −
 (4d −6)(6d −12) + 4(d −1)

= 12k2 + 32k + 12 ≥12 > 0,
proving cstar
∗
(d) > 1/(6d −12) universally for all d ≥4.
□
Remark 3.2 (Structural obstruction to larger even-vertex clusters). One might ask whether group-
ing two diagonally adjacent even stars (15 spins after fixing 1 link) or the eight even vertices of
a 4D hypercube yields a larger linear resolvent threshold than cstar
∗
(4) = 0.09023. Direct matrix
inversion of the corresponding internal Dobrushin resolvents (I −cAblock)−1 shows the opposite:
the 2-even diagonal pair degrades the 4D SU(2) threshold from 0.3609 to 0.340, and the 8-even
hypercube degrades it to 0.267, because adding internal plaquettes increases ρ(cAblock) faster than
surface-to-volume ratios reduce boundary couplings.


EXTREMAL FORESTS AND BAKRY–ÉMERY–WEINGARTEN MASS-GAP THRESHOLDS
9
4. Bakry–Émery–Weingarten–Russo–Dye Contraction on SU(N)
We now derive explicit single-link Wasserstein Lipschitz constants c(G, d, β) in (7) for G =
SU(N) (N ≥2). Equip SU(N) with the bi-invariant Riemannian metric g induced by the Hilbert–
Schmidt inner product on su(N) = {X ∈MN(C) : X∗= −X, Tr X = 0},
g(X, Y ) = ⟨X, Y ⟩HS := Tr(X∗Y ) = −Tr(XY ),
and let dHS be the associated bi-invariant geodesic distance on SU(N).
Lemma 4.1 (Exact Ricci curvature and Wilson Hessian on SU(N)). For every N ≥2, the
bi-invariant manifold (SU(N), g) has constant Ricci curvature
RicSU(N) = N
2 g.
(11)
For any staple sum H = PM
j=1 Sj with Sj ∈SU(N) and M ≤2(d −1), the single-link Wilson
potential VH(U) := −β
N Re Tr(U ∗H) satisfies
Hess VH(U)(X, X) = β
N Tr
 (X∗X) Sym(U ∗H)

≥−Mβ
N ∥X∥2
HS ≥−2(d −1)β
N
∥X∥2
HS
(12)
for all X ∈su(N), where Sym(A) := 1
2(A + A∗). Hence the single-link Gibbs law dνH(U) =
Z(H)−1e−VH(U) dU satisfies the Bakry–Émery curvature-dimension condition CD(KBE, ∞) with
KBE(N, d, β) := N
2 −2(d −1)β
N
.
(13)
Proof. For a compact semisimple Lie group with bi-invariant metric g, the Ricci tensor equals
Ric(X, Y ) = −1
4B(X, Y ) [8], where B(X, Y ) = Tr(adX ◦adY ) is the Killing form. Because su(N)
is a real form of sl(N, C) whose Killing form is 2N Tr(XY ), we have Bsu(N)(X, Y ) = 2N Tr(XY ) =
−2N Tr(X∗Y ) = −2Ng(X, Y ), giving RicSU(N) = −1
4(−2Ng) = N
2 g. (As a check, (SU(2), g) is
isometric to S3(
√
2), whose Ricci tensor is
3−1
(
√
2)2 g = g = 2
2g.)
Along the geodesic γ(t) = UetX (X ∈su(N)), differentiating VH(γ(t)) = −β
N Re Tr(e−tXU ∗H)
twice at t = 0 and using −X2 = X∗X ⪰0 gives
Hess VH(U)(X, X) = −β
N Re Tr(X2U ∗H) = β
N Tr
 (X∗X) Sym(U ∗H)

.
Since X∗X ⪰0 and ∥Sym(U ∗H)∥op ≤∥U ∗H∥op = ∥H∥op ≤PM
j=1∥Sj∥op = M ≤2(d −1), we
obtain (12), and therefore RicνH = RicSU(N) + Hess VH ≥KBE(N, d, β) g.
□
Proposition 4.2 (Semigroup–Kantorovich L2-gradient bound and universal ’t Hooft N2-scaling).
Let N ≥2, d ≥2, and β ≥0 satisfy KBE(N, d, β) > 0. Define the uniform projected-gradient
variance supremum
GN(d, β) :=
sup
∥H∥op≤2(d−1)
A,B∈SU(N), ˆ
W∈su(N), ∥ˆ
W∥HS=1
EνH
h projsu(N)(U ∗A ˆWB)
2
HS
i
≤1.
(14)
Then the single-link Wasserstein bound (7) holds for (SU(N), dHS) with
cN(d, β) := (β/N)
p
GN(d, β)
KBE(N, d, β)
≤cBE
N (d, β) :=
β/N
N
2 −2(d−1)β
N
.
(15)
In particular, setting GN ≤1, any geometric contraction threshold c < c∗(forest or star) is
satisfied for every N ≥2 on the universal ’t Hooft N2-scaling window
β <
c∗
2
 1 + 2(d −1)c∗
 N2.
(16)


10
LLUIS ERIKSSON
For the 4D 7-spin star (c∗= (
√
37 −5)/12), this certifies a volume-uniform mass gap on β ≤
0.02925 N2 for all N ≥2 simultaneously; for the 3D mod-3 forest (c∗= 1/7), it certifies β ≤
0.04545 N2 for all N ≥2.
Proof. Suppose H and ˜H differ in a single staple AV B versus A ˜V B (A, B ∈SU(N); staples
containing V −1 follow identically since V −1
s
= e−sW V −1 and dHS is bi-invariant). Connect V to
˜V by a constant-speed minimizing geodesic Vs = V esW (s ∈[0, 1], W ∈su(N) with ∥W∥HS =
dHS(V, ˜V )), and set Hs := H −AV B + AVsB, so ˙Hs = AVsWB and ∥Hs∥op ≤2(d −1) for all
s ∈[0, 1]. Let νs := νHs, let Ls := ∆−∇VHs · ∇be its Langevin generator with semigroup
P (s)
t
= etLs, and let hs(U) := −∂sVHs(U) = β
N Re Tr(U ∗˙Hs).
By Lemma 4.1, νs satisfies CD(KBE, ∞), so the Bakry–Émery gradient commutation [1, 2] gives
|∇P (s)
t
ϕ| ≤e−KBEtP (s)
t
|∇ϕ| pointwise. For any smooth 1-Lipschitz test function ϕ : SU(N) →R
(∥∇ϕ∥∞≤1), symmetry of Ls in L2(νs) and ergodicity (P (s)
∞ϕ =
R
ϕ dνs) yield
d
ds
Z
ϕ dνs = Covνs(ϕ, hs) = −
Z ∞
0
d
dt
Z
(P (s)
t
ϕ) hs dνs

dt
=
Z ∞
0
Z
⟨∇P (s)
t
ϕ, ∇hs⟩HS dνs dt.
Applying Cauchy–Schwarz pointwise and |∇P (s)
t
ϕ| ≤e−KBEt gives

d
ds
Z
ϕ dνs
 ≤
Z ∞
0
e−KBEt dt

Eνs

∥∇hs∥HS

≤
1
KBE

Eνs

∥∇hs∥2
HS
1/2
.
Now ∇hs(U) = β
N projsu(N)(U ∗˙Hs) = β
N ∥W∥HS projsu(N)(U ∗(AVs) ˆWB) where ˆW = W/∥W∥HS ∈
su(N) has unit Hilbert–Schmidt norm.
Integrating over s ∈[0, 1] and taking the supremum
over 1-Lipschitz ϕ (Kantorovich–Rubinstein duality) proves (15). Since projsu(N) is an orthogonal
projection and U, AVs, B are unitary, ∥projsu(N)(U ∗AVs ˆWB)∥2
HS ≤∥ˆW∥2
HS = 1, giving GN ≤1
and solving cBE
N (d, β) < c∗yields (16).
□
To sharpen (15) substantially beyond the trivial bound GN ≤1, we exploit the fact that on
Haar-random U ∈SU(N) the projection onto skew-Hermitian matrices captures only half of the
squared norm (EHaar[∥projsu(N)(U ∗Y )∥2
HS] ≤1/2), while controlling the Gibbs tilt via exact k = 2
Weingarten calculus [4] and Russo–Dye convexity [11].
Theorem 4.3 (Exact Weingarten variance and Russo–Dye character-positivity bound). Let N =
3 or N ≥5, let M = 2(d −1), and let
ZSU(N)(t) :=
Z
SU(N)
exp
 t Re Tr(U)

dU.
(17)
Then the projected-gradient variance GN(d, β) in (14) satisfies
GN(d, β) ≤1
2 + κN
s
ZSU(N)
2Mβ
N

−1,
where κN :=
(p
5/192,
N = 3,
1/(2N),
N ≥5.
(18)
Furthermore, for N = 3 and any 0 ≤t < 6, ZSU(3)(t) obeys the zero-quadrature exact rational
series enclosure
ZSU(3)(t) ≤
16
X
m=0
µm
m! tm +
(3t)17
17! (1 −3t/18),
(19)
where the exact rational moments µm :=
R
SU(3)(Re Tr U)m dU for m = 0, . . . , 16 are listed in
Table 1.


EXTREMAL FORESTS AND BAKRY–ÉMERY–WEINGARTEN MASS-GAP THRESHOLDS
11
Proof. Set Y := A ˆWB, so ∥Y ∥HS = 1 and Y ∗Y = B∗( ˆW ∗ˆW)B. For any M0 ∈MN(C), the real
orthogonal projection onto su(N) is projsu(N)(M0) = M0−M∗
0
2
−Tr(M0−M∗
0 )
2N
IN, whence
∥projsu(N)(M0)∥2
HS ≤

M0 −M∗
0
2

2
HS
= 1
2∥M0∥2
HS −1
2 Re Tr(M2
0 ).
Setting M0 = U ∗Y (so ∥M0∥HS = 1) gives ∥projsu(N)(U ∗Y )∥2
HS ≤1
2 + h0(U) where h0(U) :=
−1
2 Re Tr((U ∗Y )2).
Let ZY (U) := Tr((U ∗Y )2). Because ZY (U) is homogeneous of degree −2 in U and N ≥3,
EHaar[ZY (U)] = 0, so EHaar[h0] = 0. Similarly, ZY (U)2 is homogeneous of degree −4 in U; since
−4̸ ≡0 (mod N) whenever N = 3 or N ≥5 (the determinant invariant det U = 1 only contributes
at N = 4!), we have ESU(N)[ZY (U)2] = 0. Therefore
ESU(N)[h0(U)2] = 1
16 ESU(N)

Z2
Y + ZY
2 + 2|ZY |2
= 1
8 EU(N)

|ZY (U)|2
.
Evaluating EU(N)[|ZY (U)|2] = P EU(N)[UpqUrsUbaUdc]YbcYdaY ∗
qrY ∗
sp by the exact k = 2 unitary
Weingarten formula [4],
EU(N)[UpqUrsUbaUdc] = δpbδqaδrdδsc + δpdδqcδrbδsa
N2 −1
−δpbδqcδrdδsa + δpdδqaδrbδsc
N(N2 −1)
,
contracts the first two terms to (Tr(Y ∗Y ))2 = 1 each and the last two terms to Tr((Y ∗Y )2) each,
yielding
ESU(N)[h0(U)2] =
1
4(N2 −1)

1 −Tr((Y ∗Y )2)
N

.
For general N ≥5, Cauchy–Schwarz on the eigenvalues of Y ∗Y
⪰0 gives Tr((Y ∗Y )2) ≥
(Tr(Y ∗Y ))2/N = 1/N, hence ESU(N)[h2
0] ≤
1
4(N2−1)(1 −
1
N2 ) =
1
4N2 . For N = 3, the eigenval-
ues µ1, µ2, µ3 ∈R of the traceless unit-HS Hermitian matrix i ˆW satisfy P µk = 0 and P µ2
k = 1,
whence P
j<k µjµk = −1
2 and squaring gives P
j<k µ2
jµ2
k = 1
4, so Tr((Y ∗Y )2) = P µ4
k = 1−2( 1
4) =
1
2 identically for every unit-HS ˆW ∈su(3)! Thus
ESU(3)[h0(U)2] =
1
4(9 −1)

1 −1/2
3

=
5
192.
Next, since EHaar[h0] = 0, Cauchy–Schwarz yields
EνH[h0] = EHaar

h0
 dνH
dHaar −1

≤κN
p
χ2(νH ∥Haar).
By Jensen’s inequality, Z(H) = EHaar[e
β
N Re Tr(U∗H)] ≥e0 = 1, so
χ2(νH ∥Haar) = Z(2H)
Z(H)2 −1 ≤Z(2H) −1.
To bound max∥H∥op≤M Z(2H): the map H 7→Z(2H) =
R
SU(N) exp( 2β
N Re Tr(U ∗H)) dU is contin-
uous and convex on the compact convex operator-norm ball BM = {∥H∥op ≤M}. By the Bauer
maximum principle and the Russo–Dye theorem [11], its maximum is attained at an extreme point
H = MV with V ∈U(N). Writing V = eiϕW with W ∈SU(N) and ϕ ∈R, left Haar invariance
(U 7→WU) reduces Z(2MV ) to
Z(2MeiϕW) =
Z
SU(N)
exp

t Re(eiϕ Tr U)

dU =
X
a,b≥0
(t/2)a+b
a! b!
ca,b cos
 (a −b)ϕ

,


12
LLUIS ERIKSSON
where t = 2Mβ/N and ca,b :=
R
SU(N)(Tr U)a(Tr U)b dU. By Schur orthogonality,
ca,b = dim HomSU(N)
 1, N⊗a ⊗N
⊗b
∈Z≥0
is non-negative for every a, b ≥0.
Hence cos((a −b)ϕ) ≤1 termwise gives Z(2MeiϕW) ≤
Z(2MIN) = ZSU(N)(t), establishing (18).
Finally, on SU(3), | Re Tr U| ≤3 everywhere, so the tail P∞
m=17
µm
m! tm ≤P∞
m=17
(3t)m
m!
≤
(3t)17
17! (1−3t/18) for 3t < 18. Each exact rational moment µm in Table 1 is obtained with zero nu-
merical quadrature by constant-term extraction in the Weyl integration formula: on the maximal
torus (z1, z2, z−1
1 z−1
2 ) ∈T2, µm equals the constant term of 1
6|∆(z1, z2)|2  1
2(z1 + z2 + z−1
1 z−1
2
+
z−1
1
+ z−1
2
+ z1z2)
m, where ∆= (z1 −z2)(z1 −z−1
1 z−1
2 )(z2 −z−1
1 z−1
2 ).
□
Table 1. Exact rational SU(3) Haar moments µm =
R
SU(3)(Re Tr U)m dU for
m = 0, . . . , 16, computed by exact bivariate Laurent-polynomial constant-term
extraction (zero quadrature).
m
µm
m
µm
m
µm
0
1
6
65/32
12
86757/512
1
0
7
231/64
13
1597167/4096
2
1/2
8
973/128
14
7485621/8192
3
1/4
9
1995/128
15
35566531/16384
4
3/4
10
4347/128
16
171250365/32768
5
15/16
11
4785/64
Remark 4.4 (SU(2) sharp chordal-Lipschitz input). For G = SU(2) ∼= S3, the single-link Wilson
law is a von Mises–Fisher distribution on S3 ⊂R4. Equipping SU(2) with the bi-invariant chordal
distance dch(U, V ) = ∥U −V ∥2 (viewing U, V ∈S3 ⊂R4), the exact coupling of [3] establishes
the sharp single-link Wasserstein constant cSU(2)(βW ) = βW /4 for all βW ≥0, independent of
d. Combining c = βW /4 with Theorems 2.4 and 3.1 immediately certifies d-dimensional SU(2)
across d ∈{3, 4, 5, 6}.
5. Weighted Glauber Contraction and Physical Transfer-Matrix Mass Gap
We now convert both our extremal forward-forest contraction (θ = Dforc < 1) and our even-
vertex star contraction (θ = λd(c) < 1) directly into volume-uniform exponential correlation decay
and an explicit lower bound on the physical Osterwalder–Schrader transfer-matrix spectral gap.
Theorem 5.1 (Volume-uniform exponential decay and OS mass gap). Fix d ≥2, N ≥2, and
β ≥0, and let Λsym
L
:= {−L, . . . , L −1}d ⊂Zd denote the symmetric open box (a translate of
Λ2L, so Proposition 2.1, Theorem 3.1, and reflection positivity across x0 = −1/2 hold verbatim).
Suppose either:
(a) (Forward forest) σd is a forward map from Theorem 2.4 with maxe degZd
act(e) = Dfor and
θ := Dfor c(N, d, β) < 1; or
(b) (Even-vertex star) d ≥3 and θ := λd(c(N, d, β)) < 1 in Theorem 3.1.
Then the following hold:
(1) As L →∞, µΛsym
L
,β converges weakly to a unique, reflection-positive, translation-invariant
Gibbs measure µβ on SU(N)E(Zd).


EXTREMAL FORESTS AND BAKRY–ÉMERY–WEINGARTEN MASS-GAP THRESHOLDS
13
(2) For any two local gauge-invariant Lipschitz observables F supported in {x0 ≤0} and G
in {x0 ≥T} (T ∈N≥1) and any decay rate α ∈(0, −ln θ), there exists C(F, G, α) < ∞
independent of L and T such that
 CovµΛsym
L
,β(F, G)
 ≤C(F, G, α) e−αT
(20)
for all boxes Λsym
L
containing supp(F) ∪supp(G) (and hence also under µβ).
(3) On the Osterwalder–Schrader physical Hilbert space HOS of µβ with positive self-adjoint
contraction transfer matrix TOS and vacuum Ω, the physical mass gap satisfies
∆OS(β) := −ln∥TOS|Ω⊥∥≥−ln θ > 0.
(21)
Proof. We give the unified weighted Glauber proof covering both (a) and (b), abbreviating ΛL :=
Λsym
L
throughout. In case (a), gauge-fix Ue = IN on Fσd(ΛL) by Proposition 2.1 (which does not
enlarge the support of any gauge-invariant observable); index blocks by active links u ∈IL :=
Aσd(ΛL) with state space Xu = SU(N), metric du = dG, and temporal coordinate t(u) ∈1
2Z
(midpoint of link u).
In case (b), index blocks by even vertices u ∈IL := Veven ∩ΛL with
gauge-orbit state space Xu = SU(N)Su/SU(N), metric du from (6), and temporal coordinate
t(u) = u0 ∈Z. In both cases:
• Every pair of directly interacting blocks u ∼v shares a plaquette and therefore satisfies
|t(u) −t(v)| ≤1.
• For any v ∈IL and any two configurations ω, ˜ω differing solely at v, the column-sum
contraction reads P
u̸=v W du
1 (µu(·|ω), µu(·|˜ω)) ≤θ dv(ωv, ˜ωv) (in case (a), each active link
v has at most Dfor active partners, each shifting by at most c dG; in case (b), this is (9)).
Fix α ∈(0, −ln θ), so θα := eαθ < 1, and define positive temporal weights w(u) := e−α max(t(u),0)
for u ∈IL. Because |t(u)−t(v)| ≤1 whenever u ∼v, we have w(u) ≤eαw(v) for every interacting
pair u ∼v, and thus
X
u∈IL\{v}
w(u) W du
1
 µu(·|ω), µu(·|˜ω)

≤θα w(v) dv(ωv, ˜ωv).
(22)
Let B ⊂{u ∈IL : t(u) ≥T} be the finite block support of G, and let I◦
L := IL \ B. Fix two
configurations ξ, ˜ξ on B, and consider the random-scan Glauber Markov chain KB on Q
u∈I◦
L Xu
that picks u ∈I◦
L uniformly at random and resamples ωu ∼µu(· | ωI◦
L\{u}, ξB). Equip Q
u∈I◦
L Xu
with D◦
w(ω, ˜ω) := P
u∈I◦
L w(u) du(ωu, ˜ωu), and couple two copies (ω(n), ˜ω(n)) with boundary values
ξ, ˜ξ on B by selecting the same site u ∈I◦
L and using the optimal W du
1 -coupling at each step. By
the triangle inequality over single-block moves and (22),
E

D◦
w(ω(n+1), ˜ω(n+1))

≤

1 −1 −θα
|I◦
L|

E

D◦
w(ω(n), ˜ω(n))

+ θα
|I◦
L|
X
v∈B
w(v) dv(ξv, ˜ξv).
Since KB is uniquely ergodic with invariant law µΛL,β(· | ξB), passing to stationarity (n →∞)
yields a coupling πξ,˜ξ of µΛL,β(· | ξB) and µΛL,β(· | ˜ξB) satisfying
Eπξ,˜ξ

D◦
w(ω, ˜ω)

≤
θα
1 −θα
X
v∈B
w(v) dv(ξv, ˜ξv) ≤
θα
1 −θα
e−αT |B| Dmax,
where Dmax := supv diam(Xv, dv) ≤2d diam(G, dG) < ∞is independent of L. Since F is sup-
ported on {t(u) ≤0} where w(u) = 1, F is LF -Lipschitz with respect to D◦
w, so
EΛL[F | ωB = ξ] −EΛL[F | ωB = ˜ξ]
 ≤LF
θα
1 −θα
|B| Dmax e−αT .


14
LLUIS ERIKSSON
Averaging over the stationary law of (ωB, ˜ωB) yields (20) with constant
C(F, G, α) = ∥G −EG∥∞LF
θα
1 −θα
|B|Dmax,
which is manifestly independent of L and T.
The same boundary-freezing bound with B = ∂ΛR proves that the conditional expectation of
any local gauge-invariant observable is Cauchy as L →∞and independent of boundary conditions,
giving uniqueness of µβ. Reflection positivity of Wilson lattice Yang–Mills on open boxes ΛL [10,
12] passes to the weak limit µβ, defining the OS Hilbert space HOS and positive self-adjoint
contraction transfer matrix TOS. For any real-valued local gauge-invariant Lipschitz observable
F supported in {0 ≤x0 ≤R} (complex observables follow by linearity and antilinearity of Θ), its
time-reflection ΘF is supported in {−R ≤x0 ≤0} and its time-shift T t
OSF in {t ≤x0 ≤t + R}
(t ∈N≥1). Setting vF := [F −EµβF] ∈Ω⊥, (20) yields
⟨vF , T t
OSvF ⟩HOS = Covµβ(ΘF, T t
OSF) =
Z 1
0
λt dρvF (λ) ≤C(ΘF, F, α) e−αt
for all t ∈N≥1 and every α ∈(0, −ln θ). Hence supp(ρvF ) ⊂[0, e−α] for all α < −ln θ, i.e.,
supp(ρvF ) ⊂[0, θ] on a dense subspace of Ω⊥. Thus ∥TOS|Ω⊥∥≤θ, proving (21).
□
6. Certified Strong-Coupling Thresholds and Mechanized Verification
Table 2 compiles all 18 strong-coupling mass-gap certificates verified by our 60-digit rigor-
ous interval-arithmetic certifier (src/python/certify_massgap.py, mpmath.iv, 4/4 pytest tests
passing) and independently checked in pure exact rational and directed-rounding integer arith-
metic by our standalone Lean 4.36.0 kernel (src/lean/ForestMassGapCerts.lean, 0 imports, 0
sorry, 0 Classical.choice, compiling cleanly with -DwarningAsError=true). Figure 1 visual-
izes both the sharp d = 3 dimensional crossover and the 4D SU(N) ’t Hooft N2-scaling law with
the Weingarten–Russo–Dye jump at SU(3).
d
c∗
3
4
5
6
0.04
0.08
0.12
0.16
d = 3: Mod-3 forest (1/7)
beats star (0.1404)
(2d−1)-spin star
Jensen forest 1/Dmin(d)
· · · Axial gauge
−−Unfixed 1/(6d−6)
(a) Dimensional crossover (d = 3 vs. d ≥4)
N
βcert
2
3
4
5
6
0.3
0.6
0.9
1.2
SU(2) S3: 0.3609
SU(3) BEW star:
0.3055 (+63% vs.
unfixed BE)
−−’t Hooft 0.02925N2 (BE star)
• SU(3) Weingarten–Russo–Dye
• SU(2) sharp chordal (S3)
(b) 4D SU(N) mass-gap thresholds (N = 2 . . . 6)
Figure 1. Geometric crossover and SU(N) scaling of certified strong-coupling
mass-gap thresholds. (a) Single-link threshold c∗as a function of dimension d:
our 3D mod-3 balanced forest (1/7) strictly outperforms the 3D even-vertex star
(0.1404), whereas for all d ≥4 the (2d −1)-spin star strictly beats every spanning
forest. (b) Four-dimensional SU(N) thresholds following the universal ’t Hooft
N2-law 0.02925 N2 from Proposition 4.2, sharpened at SU(3) to β ≤0.3055 by
Theorem 4.3.


EXTREMAL FORESTS AND BAKRY–ÉMERY–WEINGARTEN MASS-GAP THRESHOLDS
15
Table 2. All 18 certified volume-uniform strong-coupling mass-gap thresholds for
d-dimensional SU(N) Wilson lattice Yang–Mills theory.
Every row is certified
both in 60-digit interval arithmetic (certify_massgap.py) and mechanically in
standalone Lean 4.36.0 (ForestMassGapCerts.lean). All displayed bounds are
strictly outwardly rounded (KBE and ∆OS rounded down; Zhi
2 , Ghi, chi, θhi rounded
up), so every printed inequality ∆OS(β) ≥−ln θhi > 0 holds verbatim.
Group
d
Method
βcert
β/N2
Klo
BE
Zhi
2
Ghi
chi
θhi
∆OS ≥
SU(2)
3
Mod-3 forest
0.5710
0.1428
—
—
—
0.14275
0.99925
7.50 × 10−4
SU(2)
3
5-spin star
0.5610
0.1403
—
—
—
0.14025
0.99823
1.77 × 10−3
SU(2)
4
7-spin star
0.3609
0.0902
—
—
—
0.09023
0.99990
1.00 × 10−4
SU(2)
5
9-spin star
0.2655
0.0664
—
—
—
0.06638
0.99955
4.50 × 10−4
SU(2)
6
11-spin star
0.2099
0.0525
—
—
—
0.05248
0.99932
6.80 × 10−4
SU(3)
3
BE + Mod-3 for.
0.4090
0.0454
0.954
—
1.000
0.14281
0.99966
3.40 × 10−4
SU(3)
3
BEW + Mod-3 for.
0.4720
0.0524
0.870
1.599
0.625
0.14285
0.99992
8.00 × 10−5
SU(3)
4
BE + Mod-2 for.
0.2490
0.0277
1.002
—
1.000
0.08284
0.99402
5.99 × 10−3
SU(3)
4
BE + 7-spin star
0.2630
0.0292
0.974
—
1.000
0.09001
0.99541
4.60 × 10−3
SU(3)
4
BEW + Mod-2 for.
0.2920
0.0324
0.916
1.493
0.614
0.08322
0.99857
1.43 × 10−3
SU(3)
4
BEW + 7-spin star
0.3055
0.0339
0.889
1.554
0.621
0.09021
0.99945
5.50 × 10−4
SU(3)
5
BE + 9-spin star
0.1950
0.0217
0.980
—
1.000
0.06633
0.99817
1.83 × 10−3
SU(3)
5
BEW + 9-spin star
0.2260
0.0251
0.897
1.535
0.618
0.06600
0.98882
1.12 × 10−2
SU(3)
6
BE + 11-spin star
0.1540
0.0171
0.986
—
1.000
0.05203
0.98316
1.69 × 10−2
SU(3)
6
BEW + 11-spin star
0.1800
0.0200
0.900
1.529
0.618
0.05238
0.99583
4.17 × 10−3
SU(4)
4
BE + 7-spin star
0.4680
0.0293
1.298
—
1.000
0.09014
0.99812
1.88 × 10−3
SU(5)
4
BE + 7-spin star
0.7310
0.0292
1.622
—
1.000
0.09010
0.99714
2.86 × 10−3
SU(6)
4
BE + 7-spin star
1.0530
0.0293
1.947
—
1.000
0.09014
0.99812
1.88 × 10−3
Mechanized Lean 4.36.0 verification. To eliminate floating-point rounding risk, the stan-
dalone Lean 4.36.0 kernel src/lean/ForestMassGapCerts.lean (with zero external library im-
ports and no Mathlib) mechanically checks:
(1) exhaustively over (Z/3Z)3 that σ3 has 54 plaquettes with fp = 1, 27 with fp = 2, and
uniform active degree 7 on all 54 active links;
(2) exhaustively over (Z/2Z)4 that T4 is straight-line, has fp ≡1, uniform degree 12, and
obeys (5);
(3) the universal d ≥4 crossover theorem (crossover_d_ge_4_star_beats_forest) and the
d = 3 reverse crossover (crossover_d3_forest_beats_star);
(4) the universal 4D ’t Hooft scaling law (hooft_N2_scaling_4d_star); and
(5) all 18 certificates in Table 2, proving ceiling-division soundness (ceilDiv_sound) for the
17-term SU(3) Weyl-moment enclosure (19) and eliminating all square roots via exact
rational witnesses.
Running #print axioms confirms that every theorem in the kernel depends on zero sorry and
zero Classical.choice axioms.
Limitations and open problems.
Three natural directions remain open.
First, while our
parity-lifted forest (4) attains the exact Jensen average degree 6d −12 in all d ≥5, its maximum
active degree is 6d−10; constructing a forward forest in d = 5 with uniform degree 18 (using all five
directions) is an attractive combinatorial question. Second, for N = 4, the degree-4 determinant
term ESU(4)[Z2
Y ] can be evaluated explicitly via the ε-tensor to unlock a Weingarten–Russo–Dye
jump for SU(4) analogous to SU(3). Third, our GN sharpening relies on χ2(νH∥Haar), which
grows exponentially in N2 at fixed ’t Hooft coupling u = β/N2; achieving a uniform large-N
improvement beyond 0.02925 N2 would require replacing χ2 by a dimension-free Talagrand or


16
LLUIS ERIKSSON
log-Sobolev transport bound under CD(KBE, ∞). Finally, all results here remain firmly within
the strong-coupling lattice phase and do not approach the continuum scaling limit β →∞.
Reproducibility and Code Availability
All verification artifacts—namely src/python/certify_massgap.py, tests/test_massgap.
py, certificates/massgap_certs.json, and src/lean/ForestMassGapCerts.lean—are pub-
licly archived at https://github.com/lluiseriksson/ym-forest-massgap and deposited along-
side this record on AIRR (ARR-2026-641N51J0VR9NGAYK).
References
[1] Dominique Bakry and Michel Émery. Diffusions hypercontractives. Séminaire de Probabilités XIX, Lecture
Notes in Mathematics, 1123:177–206, 1985.
[2] Dominique Bakry, Ivan Gentil, and Michel Ledoux. Analysis and Geometry of Markov Diffusion Operators,
volume 348 of Grundlehren der mathematischen Wissenschaften. Springer, Cham, 2014.
[3] A. Bhattacharjee and collaborators. Formalized strong-coupling mass gap and zero-free discs for four-
dimensional SU(2) lattice Yang–Mills theory. Preprint, 2026. Lean 4 formalization (creelie/4Y-M).
[4] Benoît Collins. Moments and cumulants of polynomial random variables on unitary groups, the Itzykson–Zuber
integral, and free probability. International Mathematics Research Notices, 2003(17):953–982, 2003.
[5] Roland L. Dobrushin. Prescribing a system of random variables by conditional distributions. Theory of Prob-
ability and Its Applications, 15(3):458–486, 1970.
[6] Lluis Eriksson. One-factorization polymer bounds and sharp complex zero-free discs for d-dimensional SU(N)
Wilson lattice Yang–Mills theory. AIRR, 2026. Record ARR-2026-6B99M5B5GM89WV1B, https://airr.science/
papers/ARR-2026-6B99M5B5GM89WV1B/.
[7] Hans-Otto Georgii. Gibbs Measures and Phase Transitions, volume 9 of De Gruyter Studies in Mathematics.
Walter de Gruyter, Berlin, 2nd edition, 2011.
[8] John Milnor. Curvatures of left invariant metrics on Lie groups. Advances in Mathematics, 21(3):293–329, 1976.
[9] Yann Ollivier. Ricci curvature of markov chains on metric spaces. Journal of Functional Analysis, 256(3):810–
864, 2009.
[10] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Annals of Physics, 110(2):440–471,
1978.
[11] Bernard Russo and Henry A. Dye. A note on unitary operators in C∗-algebras. Duke Mathematical Journal,
33(2):413–416, 1966.
[12] Erhard Seiler. Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics,
volume 159 of Lecture Notes in Physics. Springer, Berlin, 1982.
[13] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.
The Eriksson Programme, Independent Mathematical Physics Research
Email address: editor@airr.science
