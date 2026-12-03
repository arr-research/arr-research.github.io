# Zero-Seed Infinite-Volume Gibbs Uniqueness and Exponential Decay for the Four-Dimensional D_4 O(a^2)-Improved Symanzik Square-Plaquette Action via Monochromatic Decimation Obstruction and Vertex-Star V_24 Haar-Invariance Cancellation

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-1RHJ8WJ8MT8HCTF2 v1  
**Date:** 2026-12-03

## Abstract

We establish zero-seed infinite-volume Gibbs uniqueness and explicit exponential decay of correlations at fixed unit lattice spacing a = 1 for the four-dimensional body-centered hypercubic (D_4) O(a^2)-improved Symanzik square-plaquette lattice Yang-Mills action S_{Sym-Sq}(U) = beta [2 sum_{tri} (1 - P_tri) - (1/3) sum_{sq90} (1 - P_{sq90})] with gauge groups SU(2) and SU(3). First, we prove a structural Monochromatic Decimation Obstruction: every planar 90-degree square of D_4 lies inside a single B_4 root-color class, obstructing single-color decimation. Second, we prove a universal all-SU(N) vertex-star V_24 Dobrushin-Shlosman W_1-Poincare contraction law via exact single-link Haar-invariance cancellation: alpha_{V_24} <= (10 c_1 + (440/3) c_1^2)/(1 - 18 c_1) < 1 iff c_1 < (sqrt(771) - 21)/220, beating 1-link Dobrushin (1/38) by +16.88% for all N >= 2. Third, combining a 4-line Barta-Darboux spectral gap lambda_1 >= 3/2 on SU(2) with a new exact 2-Weingarten skew-Hermitian cancellation identity on SU(3) (beta_off^2 <= (17/12)||C_V||_HS^2, ||H_1 f||_2^2 <= (25/12)||C||_HS^2), we certify zero-seed uniqueness up to beta = 2131/20000 (2.9833x BE; 1.2786x unimproved D_4 Wilson BE) for SU(2) and beta = 14647/100000 (1.8227x BE) for SU(3). Because the -1/3 counterterm breaks lattice OS reflection positivity, our results strictly certify infinite-volume Gibbs uniqueness and correlation decay at a = 1 without claiming OS-RP or continuum mass-gap reconstruction.

---

ZERO-SEED INFINITE-VOLUME GIBBS UNIQUENESS AND EXPONENTIAL
DECAY FOR THE FOUR-DIMENSIONAL D4 O(a2)-IMPROVED SYMANZIK
SQUARE-PLAQUETTE ACTION VIA MONOCHROMATIC DECIMATION
OBSTRUCTION AND VERTEX-STAR V24 HAAR-INVARIANCE
CANCELLATION
LLUIS ERIKSSON
Abstract. We establish zero-seed infinite-volume Gibbs uniqueness and explicit exponential decay
of correlations at fixed unit lattice spacing a = 1 for the four-dimensional body-centered hyper-
cubic (D4) O(a2)-improved Symanzik square-plaquette lattice Yang–Mills action SSym-Sq(U) =
β
[
2 ∑
△(1−P△)−1
3
∑
□90(1−P□90)
]
with gauge groups SU(2) and SU(3). First, we prove a struc-
tural Monochromatic Decimation Obstruction: every planar 90◦square □90 of D4 lies entirely inside
a single B4 root-color class (2304 = 768 C0 + 768 C1 + 768 C2 on the L = 4 torus), so single-color
decimation leaves C0 links mutually coupled and is strictly obstructed. Second, working directly on
the un-decimated D4 lattice, we prove a universal all-SU(N) vertex-star V24 Dobrushin–Shlosman
W1–Poincaré contraction law via exact single-link Haar-invariance cancellation (W = U †
e1Ue2 in-
side the law of total covariance): αV24 ≤
10c1+ 440
3 c2
1
1−18c1
< 1 ⇐⇒c1 <
√
771−21
220
≈0.0307586, strictly
improving the 1-link threshold 1/38 by +16.88% for every N ≥2. Third, combining an elemen-
tary 4-line Barta–Darboux proof of λ1(µr) ≥3/2 and Chebyshev variance contraction on SU(2)
with a new exact 2-Weingarten skew-Hermitian cancellation identity on SU(3) (β2
oﬀ≤17
12∥CV ∥2
HS,
∥H1f∥2
2 ≤25
12∥C∥2
HS), we certify zero-seed infinite-volume uniqueness and exponential decay up to
β = 2131/20000 = 0.10655 (2.9833× Symanzik Bakry–Émery, and 1.2786× unimproved D4 Wilson
Bakry–Émery) for SU(2) and β = 14647/100000 = 0.14647 (1.8227× Symanzik Bakry–Émery) for
SU(3), alongside an exact non-Poincaré direct W1 meridian comparison tier on SU(2). Because
the −1
3 planar-square counterterm breaks lattice Osterwalder–Schrader reflection positivity, our
results strictly certify infinite-volume Gibbs uniqueness and Dobrushin–Shlosman correlation decay
at a = 1 without claiming lattice reflection positivity or continuum mass-gap reconstruction. All
24 table rows and 5 structural theorems are verified by a standalone zero-float mpmath.iv certifier
and a zero-axiom Lean 4.36.0 kernel.
1. Introduction and Scope
On the four-dimensional body-centered hypercubic lattice D4 = {x ∈Z4 : x0 + x1 + x2 + x3 ≡0
(mod 2)} [3, 4], the 24 nearest-neighbor roots ±ei ± ej (0 ≤i < j ≤3) partition into three
orthogonal B4 root-color classes:
C0 = {±e0 ± e1, ±e2 ± e3},
C1 = {±e0 ± e2, ±e1 ± e3},
C2 = {±e0 ± e3, ±e1 ± e2}.
(1)
Because every elementary 60◦triangle △of D4 contains one link of each color (C0, C1, C2), the
unimproved Wilson triangle action [15] admits exact single-color C0-decimation. At tree level, how-
ever, the pure triangle action carries O(a2) rotational discretization errors. Following Symanzik’s
improvement program [14, 11], adding the 18 planar 90◦squares □90 per site cancels the leading
O(a2) rotational artifacts via the O(a2)-improved Symanzik square-plaquette action
SSym-Sq(U) = β

2
X
△
(1 −P△(U)) −1
3
X
□90
(1 −P□90(U))

,
Pℓ(U) := 1
N Re Tr(Uℓ),
(2)
Date: December 3, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-1RHJ8WJ8MT8HCTF2 v1  [Mathematical Physics]  3 Dec 2026


2
LLUIS ERIKSSON
with bare coupling g2
0 = N/β, where Ue ∈SU(N) lives on oriented nearest-neighbor links e ∈E(D4)
and Uℓis the ordered plaquette holonomy.
Constructing rigorous non-perturbative uniqueness proofs for (2) encounters two obstacles absent
from unimproved D4 Wilson theory:
(1) Monochromatic Decimation Obstruction: Every planar 90◦square □90 uses two orthogonal
roots r1, r2 (r1 ·r2 = 0), which automatically belong to the same color class Cc. Hence 100%
of planar squares are monochromatic (Cc, Cc, Cc, Cc), so conditioning on C1 ∪C2 leaves C0
links coupled in interacting 4-link squares and strictly blocks exact single-color decimation.
(2) Negative-Weight Curvature Inflation and OS-RP Caveat: Because the −1
3 counterterm is
non-positive, worst-case Hessian norms add in absolute value, inflating the per-link in-
teraction weight sum from 16 to 38 and collapsing the 1-link Bakry–Émery threshold
βBE = N2/112 to 1/28 ≈0.035714 (SU(2)) and 9/112 ≈0.080357 (SU(3)). Moreover,
as established in [13, 12], negative-weight extended plaquettes break lattice Osterwalder–
Schrader reflection positivity (OS-RP).
Remark 1.1 (Explicit OS-RP No-Go and Fixed-Spacing Scope). Because the planar 90◦square
term in (2) carries negative coupling −1
3, the lattice Gibbs measure dµΛ,β ∝e−SSym-Sq(U) Q
e∈Λ dUe
does not satisfy lattice Osterwalder–Schrader reflection positivity. Accordingly, every theorem in
this paper strictly certifies infinite-volume Gibbs uniqueness and exponential decay of connected
correlations (finite Dobrushin–Shlosman correlation length ξ < ∞, explicit decay rate mDS > 0)
at fixed unit lattice spacing a = 1 in the Dobrushin–Shlosman framework [7, 8, 10]. We make
no claim of lattice OS-RP, transfer-matrix spectral positivity, or continuum a →0 Yang–Mills
mass-gap reconstruction.
2. Metric Conventions, Monochromatic Obstruction, and V24 Geometry
On SU(N), equip su(N) = {X ∈CN×N : X† = −X, Tr X = 0} with the bi-invariant Hilbert–
Schmidt inner product ⟨X, Y ⟩HS := Tr(X†Y ) and geodesic distance dHS. In an orthonormal basis
{Ea}N2−1
a=1
with Ea =
i
√
2λa (Tr(λaλb) = 2δab), standard Riemannian identities [1] give
RicSU(N) = N
2 ,
−∆HSUij = N2 −1
N
Uij,
λ1(Haar) = N2 −1
N
,
λ2(Haar) = 6 (N = 3).
(3)
Thus SU(2) ∼= S3(
√
2) has Ric = 1, λ1(Haar) = 3/2, while SU(3) has Ric = 3/2, λ1(Haar) = 8/3
on 3 ⊕¯3, and λ2(Haar) = λ8 = 6 (since λ6 = 20
3 > 6).
Theorem 2.1 (Monochromatic Decimation Obstruction and V24 Combinatorics). On the four-
dimensional D4 lattice with action (2):
(1) Monochromatic Square Obstruction: Every site of D4 accounts for 12 links, 32 trian-
gles, and 18 planar 90◦squares. Two non-collinear nearest-neighbor roots r1, r2 (r2̸ = ±r1)
are orthogonal (r1 · r2 = 0) if and only if they belong to the same color class Cc. Hence
all 18 planar squares per site are 100% monochromatic: 6 in C0, 6 in C1, and 6 in C2
(2304 = 768 + 768 + 768 on the L = 4 periodic torus of 128 sites).
Conditioning on
C1 ∪C2 leaves C0 links mutually coupled through 6 monochromatic squares per link, strictly
obstructing exact single-color decimation.
(2) Disjoint Per-Link Neighborhoods: Each link e ∈E(D4) belongs to 8 triangles (16
neighbor links, weight |w△| = 2) and 6 planar 90◦squares (18 neighbor links, weight |w□| =
1/3). The two neighbor sets are strictly disjoint (16 ∩18 = ∅), yielding per-link interaction
weight sum W1link = 16 · 2 + 18 · 1
3 = 38 and staple weight sum Wstaple = 8 · 2 + 6 · 1
3 = 18.
(3) Vertex-Star V24(v) Covering: For each vertex v ∈D4, let V24(v) := {e ∈E(D4) : v ∈e}
(|V24| = 24, covering multiplicity kcov = 2).
The plaquettes intersecting V24(v) consist


ZERO-SEED UNIQUENESS FOR 4D D4 SYMANZIK SQUARE-PLAQUETTE YANG–MILLS
3
exclusively of 96 triangles of type (2, 1) (2 internal links, 1 external link) and 72 planar
squares of type (2, 2) (2 internal links, 2 external links). Moreover:
(a) All 96 external triangle links and 144 external square links are pairwise distinct and
mutually disjoint (240 distinct external links; zero multi-touching and zero triangle–
square overlap).
(b) Every unordered internal pair {e1, e2} ⊂V24(v) belongs to at most one plaquette of
SSym-Sq (96 + 72 = 168 pairs share a unique plaquette; the other 108 share none).
(c) Every link e ∈V24(v) has internal weight Wint = 18 inside V24(v), and the external
weight per block link is Wext = (96 · 1 · 2 + 72 · 2 · 1
3)/24 = (192 + 48)/24 = 10.
Proof. By D4 Weyl transitivity, fix v = 0 and e0 = (0, r0) with r0 = (1, 1, 0, 0) ∈C0. The roots
orthogonal to r0 are precisely ±(1, −1, 0, 0), ±(0, 0, 1, 1), ±(0, 0, 1, −1), all six in C0, whereas the
only remaining roots in C0 are ±r0 (collinear with r0); thus non-collinear r1, r2 satisfy r1 · r2 = 0 iff
they share a color class Cc, generating 6 monochromatic C0 squares (0, r0, r0 + r, r) per link. The
roots with r0 · r = 1 are 4 in C1 and 4 in C2, generating 8 triangles whose 16 neighbor links lie
in C1 ∪C2, hence disjoint from the 18 C0 square neighbors. For V24(0), any plaquette containing
e1 = (0, r1) turns at 0 along a second root r2: r1 · r2 = 1 gives a (2, 1) triangle with external link
{r1, r2} (24 · 8/2 = 96), while r1 · r2 = 0 gives a (2, 2) square with external links {r1, r1 + r2} and
{r2, r1 + r2} (24 · 6/2 = 72). Each external triangle link {r1, r2} has both endpoints at squared
Euclidean norm 2 (uniquely recovering {r1, r2}), whereas each external square link {ri, r1 + r2}
(i ∈{1, 2}) has one endpoint ri at squared norm 2 and one endpoint r1 + r2 at squared norm 4
(uniquely recovering the unordered pair {r1, r2} = {ri, (r1+r2)−ri} even though three squares meet
at the norm-4 vertex r1+r2). This establishes zero multi-touching, zero triangle–square overlap, and
uniqueness of the shared plaquette per internal pair. All assertions are audited exhaustively on the
L = 4 torus in certify_ym189.py and verified in Lean 4.36.0 (Theorem 1 of lean/Core.lean).
□
Proposition 2.2 (Exact 1-Link Bakry–Émery Threshold for All SU(N)). For every N ≥2, the
1-link Bakry–Émery curvature-dominance criterion for (2) holds whenever
RicSU(N) −∥B∥op > 38
N β ⇐⇒N
2 > 18 + 38
N
β = 56
N β ⇐⇒β < βSym-Sq
BE
(N) := N2
112.
(4)
In particular, βSU(2)
BE
= 1
28 ≈0.035714 (g2
0 = 56) and βSU(3)
BE
=
9
112 ≈0.080357 (g2
0 = 112
3 ≈37.3333).
Proof. For any link e, the single-link Hamiltonian is H1(Ue) = Re Tr(UeB) with B = 2β
N
P8
t=1 St −
β
3N
P6
q=1 Qq, so ∥B∥op ≤18
N β. Along any unit-HS tangent vector X ∈su(N) (Tr(X†X) = 1),
| d2
dt2

0 Re Tr(UetXB)| = | Re Tr(X†XBU)| ≤∥B∥op, giving self-curvature ≥
N
2 −18
N β.
For any
neighbor e′ sharing plaquette p (weight |wp|) and unit-HS vectors X, Y ∈su(N), the cross-Hessian
satisfies |∂t∂s
βwp
N Re Tr(UeetXesY Ue′Sp)| ≤β|wp|
N ∥X∥HS∥Y ∥HS = β|wp|
N . Summing over the 34 neigh-
bors (weight sum 38) yields N
2 −18
N β > 38
N β ⇐⇒β < N 2/112.
□
3. Universal All-SU(N) Vertex-Star V24 Haar-Invariance Contraction
Suppose the single-link conditional measure µe(· | U−e) of (2) satisfies a uniform Riemannian
Poincaré inequality Varµe(h) ≤(λ(1)
1 )−1Eµe[∥∇eh∥2
HS] with spectral gap λ(1)
1
> 0, and let c1 > 0
satisfy the unit-weight directional standard-deviation bound
sup
U−e
sup
∥v∥HS=1
SDµe
  β
N Re Tr(UeAv)

q
λ(1)
1
≤c1
(5)


4
LLUIS ERIKSSON
for every matrix Av = V1vV2 (V1, V2 ∈SU(N), v ∈su(N), ∥v∥HS = 1). By Kantorovich–Rubinstein
duality and Cauchy–Schwarz, for any 1-Lipschitz function h on SU(N),
Covµe
 h, X(e′)
v
Hp
 ≤SDµe(h) SDµe
 X(e′)
v
Hp

≤∥∇eh∥∞
q
λ(1)
1
|wp|
q
λ(1)
1
c1 = |wp| c1 ∥∇eh∥∞,
(6)
so the single-link Dobrushin matrix satisfies Ce,e′ ≤|wp| c1 whenever e, e′ share plaquette p, and
the 1-link Dobrushin condition is α1link = 38c1 < 1 (c1 < 1/38).
Crucially, (5) bounds both
neighbor-link derivatives X(e′)
v
Hp and same-link derivatives X(e)
v Hp with the exact same constant
|wp|
q
λ(1)
1
c1, since Ue and Ue′ enter Re Tr(Up) symmetrically.
We now adapt the exact single-link Haar-invariance cancellation theorem of [9, Theorem 2.1] to
the mixed-sign D4 triangle–square vertex star V24(v).
Theorem 3.1 (Universal All-SU(N) V24 Haar-Invariance Contraction Law). Let c1 > 0 satisfy (5)
with αint := 18c1 < 1. Consider the V24 = V24(v) block conditional Gibbs measure µV24(· | η) of
(2) on SU(N) for any N ≥2. Then the Dobrushin–Shlosman Condition CV24 contraction factor
satisfies
αV24 :=
1
|V24|
X
y /∈V24
sup
η∼yη′
P
e∈V24 W1(πeµV24(· | η), πeµV24(· | η′))
dHS(ηy, η′y)
≤10c1 + 440
3 c2
1
1 −18c1
.
(7)
Hence αV24 < 1 holds whenever
440c2
1 + 84c1 < 3 ⇐⇒c1 < cV24
1,crit :=
√
771 −21
220
≈0.03075858,
(8)
strictly improving the 1-link threshold 1/38 ≈0.02631579 by +16.88% universally for all N ≥2.
Whenever αV24 < 1, the infinite-volume Gibbs measure of (2) is unique and connected correlations
of bounded local Lipschitz observables F, G decay exponentially in the line-graph distance distD4 on
E(D4) (where two distinct links lie at distance 1 iff they share a vertex of D4):
Covµβ(F, G)
 ≤C(F, G) exp
 −mDS distD4(supp F, supp G)

,
mDS := −1
2 ln αV24 > 0.
(9)
Proof. Fix an external boundary link y /∈V24 touching V24 through its unique plaquette p (The-
orem 2.1(3a)) of weight |wy| ∈{2, 1/3}, containing internal links e1, e2 ∈V24 oriented outward
from v. Let g(U †
e1Ue2) := X(y)
v Hp(U †
e1Ue2, ηy) (∥v∥HS = 1) be the unit-speed directional derivative
of the block Hamiltonian with respect to ηy, and let f(UV24) be any smooth function satisfying
∥∇ef∥∞≤1 for all e ∈V24. By Kantorovich–Rubinstein duality along a geodesic connecting η to
η′, the block W1 sensitivity at y is bounded by supf,v | CovµV24(f, g)|.
First recall the standard internal Dobrushin resolvent inequality on V24: for any smooth F, H on
SU(N)V24 with initial coordinate Lipschitz bounds L(0)
i
:= ∥∇iF∥∞and internal Dobrushin matrix
Ci,j = |wij|c1 (row sums identically αint = 18c1 < 1), iterating single-site conditional expectations
PiF(U−i) := Eµi[F | U−i] (which propagate gradients via ∥∇j(PiF)∥∞≤∥∇jF∥∞+ Ci,j∥∇iF∥∞)
yields
CovµV24(F, H)
 ≤
X
i∈V24
 (I −CT )−1L(0)
i
sup ∥∇iH∥HS
λ(1)
1
.
(10)
Now decompose CovµV24(f, g) via the law of total covariance with respect to the single link e1:
CovµV24(f, g) = EµV24

Covµe1(f, g)

+ CovµV24(Pe1f, Pe1g).
(11)


ZERO-SEED UNIQUENESS FOR 4D D4 SYMANZIK SQUARE-PLAQUETTE YANG–MILLS
5
• Term 1 (Single-link covariance at e1): By (5) and the single-link Poincaré inequality on
µe1,
EµV24

Covµe1(f, g)
 ≤∥∇e1f∥∞sup SDµe1(g)
q
λ(1)
1
≤|wy| c1.
• Term 2 (Conditioned covariance via exact Haar-invariance cancellation): Set F := Pe1f
and H := Pe1g. Since F is independent of Ue1, L(0)
e1 = 0 and L(0)
i
≤1 + Ce1,i for i̸ = e1, i.e.,
L(0) ≤1 −(I −CT )ee1. Since (I −CT )−1 has nonnegative entries and row/column sums
(1 −αint)−1,
 (I −CT )−1L(0)
i ≤
 (I −CT )−11 −ee1

i =
1
1 −18c1
(∀i ∈V24 \ {e1}).
Now evaluate the directional derivative X(i)
u (Pe1g) (∥u∥HS = 1) for each i ∈V24 \ {e1}:
(1) For i ∈V24 \ {e1, e2}, g(U †
e1Ue2) does not depend on Ui, so
X(i)
u (Pe1g) = Covµe1

g,
X
p′∋e1,i
X(i)
u Hp′

.
By Cauchy–Schwarz and (5),
|X(i)
u (Pe1g)| ≤SDµe1(g)
X
p′∋e1,i
SDµe1(X(i)
u Hp′) ≤λ(1)
1 |wy|c1Ce1,i.
Taking sup∥u∥HS=1 gives ∥∇i(Pe1g)∥HS ≤λ(1)
1 |wy|c1Ce1,i.
Summing over i̸ = e1, e2
yields P
i̸=e1,e2 Ce1,i = (18 −|wy|)c1.
(2) For i = e2, perform the bi-invariant Haar change of variables W := U †
e1Ue2 (Ue1 =
Ue2W −1, dUe1 = dW) inside the single-link conditional integral (Pe1g)(U−e1):
(Pe1g)(U−e1) =
R
SU(N) g(W) exp
 Hp(W, ηy) + P
p′∋e1, p′̸=p Hp′(Ue2W −1, U−e1)

dW
R
SU(N) exp
 Hp(W, ηy) + P
p′∋e1, p′̸=p Hp′(Ue2W −1, U−e1)

dW
.
(12)
Under left translation Ue2 7→etuUe2 at fixed W, both g(W) and Hp(W, ηy) are iden-
tically invariant, while Ue1 = Ue2W −1 7→etuUe1 shifts by the exact same unit vector
u. By Theorem 2.1(3b), p is the unique plaquette containing both e1 and e2, so no
remaining p′ ∋e1 (p′̸ = p) depends on Ue2. Differentiating at t = 0 and reverting to
Ue1 yields the exact cancellation of plaquette p:
X(e2)
u
(Pe1g) = Covµe1

g,
X
p′∋e1, p′̸=p
X(e1)
u
Hp′

,
(13)
evaluated on the exact same single-link measure µe1 (zero staple-norm inflation!). Ap-
plying Cauchy–Schwarz and (5) to each p′ ∋e1 (p′̸ = p, total weight 18 −|wy|) gives
∥∇e2(Pe1g)∥HS ≤λ(1)
1 |wy|c1(18 −|wy|)c1.
Substituting both terms into (10) yields the exact per-link boundary influence bound
CovµV24(f, g)
 ≤|wy|c1 + 2(18 −|wy|)c1
1 −18c1
|wy|c1 = 1 + (18 −2|wy|)c1
1 −18c1
|wy|c1.
(14)
Averaging over |V24| = 24 across the 96 external triangle links (|wy| = 2, 96/24 = 4) and 144
external square links (|wy| = 1/3, 144/24 = 6) yields
αV24 ≤4 · 2 · (1 + 14c1)c1 + 6 · 1
3 ·
 1 + 52
3 c1

c1
1 −18c1
= 10c1 + 440
3 c2
1
1 −18c1
,
(15)


6
LLUIS ERIKSSON
proving (7) and (8).
In the line-graph metric distD4 on E(D4), every internal link e ∈V24(v)
shares vertex v with every other link of V24(v) (diameter 1), and every boundary link y ∈∂V24(v)
shares an endpoint with at least one internal link e′ ∈V24(v), so every jump from e ∈V24(v) to
y ∈∂V24(v) has line-graph distance distD4(e, y) ≤2. Standard Dobrushin–Shlosman block-iteration
contraction [8] therefore yields a unique infinite-volume Gibbs state and (9) with exponential decay
rate mDS = −1
2 ln αV24. All cleared-denominator identities are verified in Lean 4.36.0 (Theorem 2
of lean/Core.lean).
□
4. SU(2) Exact 4-Line Barta–Darboux Gap and Closed-Form V24 Frontier
For N = 2, every single-link conditional Hamiltonian
H1(U) = β
8
X
t=1
Re Tr(USt) −β
6
6
X
q=1
Re Tr(UQq)
is a real linear combination of SU(2) matrices, hence is bi-invariantly conjugate to H1(U) = r cos θ
on S3(
√
2), where θ ∈[0, π] is the polar angle ( 1
2 Tr(U) = cos θ) and 0 ≤r ≤18β (8·2β+6· β
3 = 18β).
Let dµr(θ) ∝er cos θ sin2 θ dθ be the resulting von Mises–Fisher measure on S3(
√
2).
Theorem 4.1 (Exact 4-Line Barta–Darboux Gap and Closed-Form SU(2) V24 Threshold). For
every field strength r ≥0, the single-link conditional measure µr on (SU(2), ⟨·, ·⟩HS) satisfies:
(1) Uniform Spectral Gap: λ1(µr) ≥3
2 = λ1(Haar).
(2) Uniform Unit-Weight Sensitivity: (5) holds with cSU(2)
1
=
β
2
√
3 for all β > 0.
(3) Closed-Form Frontiers:
(a) 1-link W1–Poincaré: α1link = 19β
√
3 < 1 ⇐⇒β <
√
3
19 ≈0.0911606 (2.5525 × βSU(2)
BE
).
(b) V24 Haar-invariance: αV24 < 1 ⇐⇒
β < βSU(2)
V24
:= 3
√
257 −21
√
3
110
≈0.1065508
(g2
0 ≈18.7704),
(16)
exceeding 2.9834× Symanzik Bakry–Émery (1/28), 1.1688× 1-link Poincaré (
√
3/19),
and 1.2786× unimproved D4 Wilson-triangle 1-link Bakry–Émery (1/12 ≈0.083333).
Proof. By SO(3) rotational symmetry around θ = 0, the Dirichlet operator −Lr = −∆HS−∇H1·∇
on L2(µr) decomposes into angular-momentum sectors m = 0, 1, 2, . . . on (0, π), with S3(
√
2) radial
operator
−Lr,mϕ(θ) = −1
2

ϕ′′(θ) + (2 cot θ −r sin θ)ϕ′(θ) −m(m + 1)
sin2 θ
ϕ(θ)

.
Since m ≥2 carries a strictly larger centrifugal potential than m = 1, the spectral gap equals
λ1(µr) = min(λ(0)
1 (µr), λ(1)
0 (µr)).
• Sector m = 0: Differentiating −Lr,0u = λu for the first non-constant radial eigenfunction
(strictly monotone, so v := −u′ > 0 on (0, π)) yields A0v = λv, where A0v := −1
2[v′′ +
(2 cot θ −r sin θ)v′ −(
2
sin2 θ + r cos θ)v]. Evaluating A0 on the strictly positive test function
ψ0(θ) := eα cos θ sin θ > 0 with α := −2r
5 cancels (5α + 2r) cos θ ≡0 identically:
A0ψ0
ψ0
= 3
2 + 1
2

(5α + 2r) cos θ −α(α + r) sin2 θ

= 3
2 + 3
25r2 sin2 θ ≥3
2,
(17)
whence λ(0)
1 (µr) ≥3/2 by Barta’s inequality [2].


ZERO-SEED UNIQUENESS FOR 4D D4 SYMANZIK SQUARE-PLAQUETTE YANG–MILLS
7
• Sector m = 1: Evaluating −Lr,1 on ψ1(θ) := eα cos θ sin θ > 0 with α := −r
5 cancels
(5α + r) cos θ ≡0 identically:
−Lr,1ψ1
ψ1
= 3
2 + 1
2

(5α + r) cos θ −α(α + r) sin2 θ

= 3
2 + 2
25r2 sin2 θ ≥3
2,
(18)
whence λ(1)
0 (µr) ≥3/2 and therefore λ1(µr) ≥3/2 for all r ≥0.
Next, for any unit-HS tangent vector v ∈su(2) and V1, V2 ∈SU(2), we have v =
1
√
2Q with
Q ∈SU(2), so Av = V1vV2 =
1
√
2W (W ∈SU(2)) and X(U) := β
2 Re Tr(UAv) =
β
√
2 cos ϕ(U), where
cos ϕ(U) = c0 cos θ +
p
1 −c2
0 sin θ(ˆn · ˆe1) with c0 = 1
2 Tr(W) ∈[−1, 1]. By SO(3) symmetry,
Varµr(cos ϕ) = c2
0 Varµr(cos θ) + (1 −c2
0) 1
3Eµr[sin2 θ].
Because ∥∇HS cos θ∥2
HS = 1
2 sin2 θ on S3(
√
2), applying the spectral gap λ1(µr) ≥3
2 to cos θ immedi-
ately gives Varµr(cos θ) ≤2
3Eµr[ 1
2 sin2 θ] = 1
3Eµr[sin2 θ]. Moreover, since sin2 θ is symmetric around
θ = π/2 and u = cos2 θ 7→cosh(r√u) is increasing on [0, 1], Chebyshev’s association inequality
yields
Eµr[cos2 θ] = EHaar[cos2 θ cosh(r cos θ)]
EHaar[cosh(r cos θ)]
≥EHaar[cos2 θ] = 1
4,
so 1
3Eµr[sin2 θ] = 1
3(1−Eµr[cos2 θ]) ≤1
4 for all r ≥0. Therefore Varµr(X) ≤β2
2 · 1
4 = β2
8 , SDµr(X) ≤
β
2
√
2, and cSU(2)
1
= β/(2
√
2)
√
3/2
=
β
2
√
3. Substituting c1 =
β
2
√
3 into Theorem 3.1 yields (16). All cleared-
denominator inequalities are verified in Lean 4.36.0 (Theorems 3 and 5 of lean/Core.lean).
□
Auxiliary Zero-λ1 Direct W1 Meridian Comparison Tier. To benchmark our Poincaré-
based bounds against a purely non-Poincaré coupling in Table 2, we also certify a direct W1
meridian bound on S3(
√
2).
Perturbing H1(U) = r cos θ by a unit-weight neighbor derivative
X(U) =
β
√
2 cos ϕ decomposes into parallel (cos θ) and perpendicular (sin θ cos φ) directions. Along
the parallel direction, the exact 1D monotone quantile coupling of dµr(θ) = Z(r)−1er cos θ sin2 θ dθ
yields the exact geodesic sensitivity (
√
2 radius factor cancels the 1/
√
2 in X)
C∥(r) =
1
Z(r)2
ZZ
0≤θ1<θ2≤π
(θ2 −θ1)(cos θ1 −cos θ2) er(cos θ1+cos θ2) sin2 θ1 sin2 θ2 dθ1 dθ2.
(19)
Along the perpendicular direction (x1 = cos t, t ∈[0, π], with H1(U) = r sin t (ˆn · ˆe0) on the
orthogonal S2 fibers), disintegrating S3(
√
2) over the S2 fiber direction yields conditional density
proportional to er(ˆn·ˆe0) sin t sin2 t dt on t ∈[0, π]. Because the perturbation ε cos t is strictly odd
around t = π/2 on every S2 fiber, the S2 marginal experiences zero O(ε) drift, and exact fiberwise
1D quantile coupling along t ∈[0, π] integrates over S2 to the exact perpendicular W1 sensitivity
C⊥(r) =
R π/2
0
  π
2 −t

sin2 t cos t sinh(r sin t)
r sin t
dt
R π/2
0
sin2 t sinh(r sin t)
r sin t
dt
=
R π/2
0
 1
3( π
2 −t) sin3 t −1
3 cos t + 1
9 cos3 t
′ sinh(r sin t)
r sin t
dt
R π/2
0
sin2 t sinh(r sin t)
r sin t
dt
(20)
(note C⊥(0) =
8
9π = C∥(0) by SO(4) Haar isotropy). Outward-rounded enclosures over r ∈[0, 18β]
in certify_ym189.py certify αW1,0λ = 38β supr∈[0,18β]
q
C∥(r)2 + C⊥(r)2 < 1 up to β ≈0.0573
(1.60 × βSU(2)
BE
).


8
LLUIS ERIKSSON
5. SU(3) Exact 2-Weingarten Skew-Hermitian Cancellation and V24 Frontier
For N = 3, the single-link Hamiltonian is H1(U) = 2β
3
P8
t=1 Re Tr(USt) −β
9
P6
q=1 Re Tr(UQq) =
2 Re Tr(UC), where C = 1
2B satisfies ∥B∥op ≤6β and s := ∥C∥HS ≤
√
3
2 ∥B∥op ≤3
√
3 β. Since
Re Tr(V ) ∈[−3
2, 3] for every V ∈SU(3), exact triangle–square extrema give
−10β ≤H1(U) ≤17β,
osc(H1) ≤27β,
V1 := 1
2∆HSH1 = −4
3H1 ≥−68
3 β,
(21)
with V1 = 2 Re Tr(UCV ) where CV = −4
3C and ∥CV ∥HS ≤4
√
3 β. We now prove an exact 2-
Weingarten skew-Hermitian cancellation identity that simultaneously sharpens both the 2-block
Courant–Fischer spectral gap and the L1 tilt bound.
Theorem 5.1 (SU(3) Exact 2-Weingarten Skew-Hermitian Cancellation, Spectral Gap, and Tilt).
Let H1(U) = 2 Re Tr(UC) with s = ∥C∥HS ≤3
√
3 β, and let dµ(U) = Z(B)−1eH1(U) dU on
(SU(3), ⟨·, ·⟩HS).
Let H1 = span{Uij, U ij} denote the fundamental–antifundamental eigenspace
(λHaar
1
= 8/3), and let P0, P1 be the Haar orthogonal projections onto constants and H1. Then:
(1) Exact Cubic Partition-Function Lower Bound: For all s = ∥C∥HS ≥0,
Z(B) ≥max

1, 1 + s2
3 −s3
9
√
3

.
(22)
(2) Exact Skew-Hermitian Cancellation on H1: For every real f ∈H1 with ∥f∥L2(Haar) =
1 and every V (U) = 2 Re Tr(UM0) (M0 ∈C3×3):
|⟨f, V f⟩Haar| ≤∥M0∥HS
√
3
,
(23)
∥(I −P0 −P1)(V f)∥2
L2(Haar) ≤17
12∥M0∥2
HS,
(24)
∥V f∥2
L2(Haar) ≤25
12∥M0∥2
HS.
(25)
(3) Sharpened 2-Block Courant–Fischer Gap and L1 Tilt: Setting δdiag :=
1
√
3∥CV ∥HS ≤
4β, βoﬀ:=
q
17
12∥CV ∥HS ≤2
√
17 β, am := 8
3 −δdiag, and dm := 6−68
3 β, whenever am, dm > 0
we have
λ1(µ) ≥max

am + dm −
q
(dm −am)2 + 4β2
oﬀ
2
, 3
2 −6β, 8
3e−27β

=: λ1,lo(β).
(26)
Moreover, with R(s) := min(17β, 2
√
3 s) and ψ2(R) := (eR −1 −R)/R2, every unit-
HS directional derivative gv(U) = β
3 Re Tr(UAv) (∥gv∥L2(Haar) =
β
3
√
6) obeys ∥gv∥L2(µ) ≤
β
3
√
6tiltL1(β), where
tiltL1(β)2 :=
sup
s∈[0,3
√
3β]
min
 eR(s), 1 +
s
√
3 + 25
12ψ2(R(s))s2
max
 1, 1 + s2
3 −
s3
9
√
3

,
(27)
yielding (5) with cSU(3)
1
(β) =
β
3
√
6 tiltL1(β)/
p
λ1,lo(β).
Proof. For (1), g(x) := ex −1 −x −x2
2 −x3
6 satisfies g′′(x) = ex −1 −x ≥0 on R, so g′ changes
sign once at x = 0 and g(x) ≥g(0) = 0 for all x ∈R. Since EHaar[H1] = 0, EHaar[H2
1] = 2
3s2, and
EHaar[H3
1] = 2ℜdet(C) ≥−2s3
3
√
3 (by EHaar[Tr(UC)3] = det(C) and AM–GM on singular values of


ZERO-SEED UNIQUENESS FOR 4D D4 SYMANZIK SQUARE-PLAQUETTE YANG–MILLS
9
C), integrating eH1 ≥1 + H1 + 1
2H2
1 + 1
6H3
1 and combining with Jensen Z(B) ≥eE[H1] = 1 proves
(22).
For (2), write any real unit vector f ∈H1 as f(U) =
√
3(Tr(UA) + Tr(U †A†)) with ∥A∥2
HS = 1
2,
and let R := ∥M0∥2
HS∥A∥2
HS =
1
2∥M0∥2
HS.
For (23), by center symmetry U 7→ωU (ω3 = 1),
⟨f, V f⟩Haar = 6ℜ
R
SU(3) Tr(UM0) Tr(UA)2 dU = 2ℜTr(M0 adj(A)).
If σ1, σ2, σ3 are the singu-
lar values of A (P σ2
i =
1
2), then ∥adj(A)∥2
HS = P
i<j σ2
i σ2
j ≤
1
3(P σ2
i )2 =
1
12, so |⟨f, V f⟩| ≤
2∥M0∥HS
1
2
√
3 = ∥M0∥HS/
√
3.
To prove (24) and (25), split V f = Y1+Y2 into degree ±2 (Y1 =
√
3(Tr(UM0) Tr(UA)+c.c.)) and
degree 0 (Y2 =
√
3(Z + ¯Z), Z := Tr(UM0) Tr(U †A†)). By center symmetry, Y1 ⊥Y2 in L2(Haar),
P0Y1 = 0, and P1Y2 = 0, so
∥(I −P0 −P1)(V f)∥2
2 ≤∥Y1∥2
2 + Var(Y2).
Write M := M0A† = H + K with H = H† and K = −K†, and set h := (Tr H)2, k := | Tr K|2,
t := ∥H∥2
HS, u := ∥K∥2
HS. Note that | Tr M|2 = h + k, ℜ((Tr M)2) = h −k, ∥M∥2
HS = t + u, and
ℜTr(M2) = t−u. Applying the exact SU(3) 2-Weingarten formula [6] (N2−1 = 8, N(N2−1) = 24)
to ∥Y1∥2
2 = 6 E[|Z|2] and Var(Y2) = 6(E[|Z|2] −|E[Z]|2 + ℜ(E[Z2] −E[Z]2)) with E[Z] = 1
3 Tr(M):
∥Y1∥2
2 = 6
1
8R + 1
8(h + k) −1
24∥M†
0A∥2
HS −1
24(t + u)

,
Var(Y2) = 6
1
8R + 1
72(h + k) + 5
36(h −k) −1
24∥M†
0A∥2
HS −1
24(t + u) −1
12(t −u)

.
Summing the two lines, both skew-Hermitian coeﬀicients vanish identically: 1
8 + 1
72 −5
36 = 0 on k,
and −1
24 −1
24 + 1
12 = 0 on u! Thus
∥Y1∥2
2 + Var(Y2) = 6
1
4R + 5
18h −1
6t −1
12∥M†
0A∥2
HS

.
(28)
By 3 × 3 Cauchy–Schwarz, h = (Tr H)2 ≤3∥H∥2
HS = 3t (so −1
6t ≤−1
18h) and h ≤|⟨A, M0⟩|2 ≤R.
Dropping −1
12∥M†
0A∥2
HS ≤0 gives
∥Y1∥2
2 + Var(Y2) ≤6
1
4R +
 5
18 −1
18

h

≤6
1
4 + 2
9

R = 17
12∥M0∥2
HS,
proving (24)!
Adding back P0Y2: ∥P0Y2∥2
2 = 6(|E[Z]|2 + ℜ(E[Z]2)) =
4
3h = 6 · 2
9h raises the
coeﬀicient of h from
5
18 to 1
2, giving ∥V f∥2
2 ≤6( 1
4 + 4
9)R = 25
12∥M0∥2
HS, proving (25)!
For (3), conjugating −Lµ to the Witten Schrödinger operator LSch = −∆HS +V1 + 1
4∥∇H1∥2
HS ≥
−∆HS +V1 on 1⊥= H1 ⊕H≥2 gives (1, 1) block ≥8
3 −δdiag = am, (2, 2) block ≥6−68
3 β = dm, and
off-diagonal norm ≤βoﬀby (23)–(24). Taking the smallest eigenvalue of
  am
−βoﬀ
−βoﬀ
dm

alongside the
Bakry–Émery ( 3
2 −6β) and Holley–Stroock ( 8
3e−27β) lower bounds yields (26). Finally, applying
ex ≤1 + x + ψ2(R)x2 on (−∞, R] to x = H1(U) (R(s) = min(17β, 2
√
3 s) since |H1(U)| ≤2∥C∥1 ≤
2
√
3 s) together with (22), (23), and (25) proves (27).
□
Remark 5.2 (Baseline Hierarchy on SU(3)). Unlike SU(2) ∼= S3(
√
2), where a single-parameter S2-
fiber disintegration yields an exact zero-λ1 meridian bound beating βSU(2)
BE
= 1/28, on SU(3) the
Ricci curvature Ric = 3/2 already places the elementary 1-link Bakry–Émery baseline (Proposi-
tion 2.2) at βSU(3)
BE
= 9/112 ≈0.080357. Table 3 therefore benchmarks the three rigorously certified
SU(3) tiers—1-link Bakry–Émery (αBE =
112
9 β = β/βBE), 1-link sharpened 2-Block Courant–
Fischer Poincaré (α1link,P ), and un-decimated vertex-star V24 Haar cancellation (αV24)—together
with the certified spectral gap λ1,lo(β) and 2-Weingarten tilt tiltL1(β).


10
LLUIS ERIKSSON
Table 1. (8/8) Exact D4 Symanzik square-plaquette combinatorics, monochro-
matic decimation obstruction, and universal / closed-form analytic thresholds.
# Quantity
Exact Formula / Audit
Enclosure
Structural Significance
1
Planar 90◦squares (L=4) 2304 = 768 C0+768 C1+768 C2
18.000000/site
100% monochromatic ⇒C0 ob-
structed
2
Per-link neighborhoods
8△(16 nbs) +6□90 (18 nbs), 0 ovlp 38.000000
Weight sum 32+6 = 38; staple
norm 18
3
Vertex-star V24 covering
|V |=24, kcov=2, 96△+ 72□
10.000000
Ext. weight/link = 240/24 =
10
4
Universal V24 crit. c1
(
√
771 −21)/220 vs. 1/38
[0.030758, 0.030759] +16.88%
over
1/38
for
all
SU(N)
5
SU(2) Sym-Sq 1-link BE
βBE = 1/28 (g2
0 = 56)
[0.035714, 0.035715] Ric = 1 > 28β
6
SU(2) 1-link Poincaré
β =
√
3/19 (2.5525× BE)
[0.091160, 0.091161] 4-line Barta–Darboux λ1
≥
3/2
7
SU(2) V24 frontier
(3
√
257 −21
√
3)/110
[0.106550, 0.106551] 2.9834× BE; 1.2786× Wil. BE
(1/12)
8
SU(3) Sym-Sq 1-link BE
βBE = 9/112 (g2
0 = 112/3)
[0.080357, 0.080358] Ric
=
3/2
>
56
3 β;
H1
∈
[−10β, 17β]
Table 2. (8/8) Certified zero-seed SU(2) D4 Symanzik square-plaquette sweep
across all four tiers (βBE = 1/28). Bold rows certify αV24 < 1 where 1-link Poincaré
fails (α1link > 1).
#
Exact β
g2
0 (hi)
β/βBE (lo)
αW1,0λ (hi)
α1link,P (hi)
αV24 (hi)
mDS (lo)
Milestone
1
1/28
56.0001
0.9999
0.613864
0.391774
0.145733
0.962991
1-link BE boundary
2
1/20
40.0001
1.3999
0.868257
0.548483
0.236281
0.721367
Zero-λ1 meridian W1
3
1147/20000
34.8736
1.6057
1.001196
0.629110
0.293098
0.613625
Zero-λ1 W1 limit
4
3/40
26.6667
2.0999
1.326265
0.822725
0.467413
0.380271
Intermediate (2.10× BE)
5
1/12
24.0001
2.3333
1.482723
0.914138
0.573980
0.277580
Matches Wilson-Tri BE
6
2279/25000
21.9395
2.5524
1.631381
0.999994
0.692974
0.183382
1-link Poincaré frontier
7
1/10
20.0001
2.7999
1.801441
1.096966
0.855351
0.078121
V24 beats 1-link
8
2131/20000
18.7706
2.9833
1.928948
1.168817
0.999981
0.000009
V24 frontier (2.983×)
6. Certified Zero-Float Tables, Visual Summary, and Zero-Axiom Lean 4 Kernel
All 24 rows of Tables 1–3 are certified by the standalone script code/certify_ym189.py, au-
dited by Python’s ast module to contain zero float literals, zero float() calls, and zero
numpy/scipy/math imports; every coupling is an exact fractions.Fraction and every numeri-
cal enclosure uses outward-rounded mpmath.iv (iv.dps = 24, mp.dps = 30), passing 4/4 pytest
checks (including out-of-table rational probes at β = 1/15 for SU(2) and β = 11/100 for SU(3)) and
exhaustive L = 4 D4 torus enumeration. All 5 structural theorems in lean/Core.lean compile
cleanly under lean.exe -DwarningAsError=true (Lean 4.36.0) with zero imports, zero sorry,
and literally zero axioms (does not depend on any axioms).
7. Discussion and Open Directions
Our results demonstrate that even when a 4D improved lattice gauge action simultaneously
breaks single-color decimation (Theorem 2.1) and lattice OS reflection positivity (Remark 1.1), ex-
act un-decimated vertex-star V24 Haar-invariance cancellation (Theorem 3.1) combined with sharp
single-link spectral-gap and 2-Weingarten identities (Theorems 4.1–5.1) pushes rigorous zero-seed
infinite-volume uniqueness and exponential correlation decay far past the classical Bakry–Émery
barrier—in SU(2) even past the unimproved D4 Wilson Bakry–Émery threshold 1/12. Natural ex-
tensions include applying the universal V24 law (7) to large-N SU(N) Symanzik square actions (cf.


ZERO-SEED UNIQUENESS FOR 4D D4 SYMANZIK SQUARE-PLAQUETTE YANG–MILLS
11
Table 3. (8/8) Certified zero-seed SU(3) D4 Symanzik square-plaquette sweep us-
ing exact 2-Weingarten skew-Hermitian cancellation (βBE = 9/112, αBE = β/βBE).
Bold rows certify αV24 < 1 beyond 1-link Poincaré.
# Exact β
g2
0 (hi) αBE (lo)
λ1 (lo) tiltL1 (hi) α1link,P (hi)
αV24 (hi)
mDS (lo) Milestone
1
3/50
50.0001
0.7466
2.3210
1.1361
0.231369
0.074488
1.298565 Sub-BE benchmark
2
7/100
42.8572
0.8711
2.2337
1.1715
0.283708
0.095696
1.173291 Pre-BE benchmark
3
9/112
37.3334
0.9999
2.1308
1.2132
0.345356
0.123143
1.047207 1-link BE boundary
4
1/10
30.0001
1.2444
1.8964
1.3091
0.491564
0.200614
0.803187 1.244× BE
5
3/25
25.0001
1.4933
1.6028
1.4328
0.702256
0.351980
0.522091 1.493× BE
6
3469/25000
21.6201
1.7267
1.2801
1.5767
0.999905
0.692839
0.183479 1-link CF limit
7
71/500
21.1268
1.7671 1.2203
1.6046
1.066572 0.800797 0.111074 V24 beats 1-link
8
14647/100000 20.4821
1.8227 1.1359
1.6446
1.168694 0.999713 0.000143 V24 (1.823×)
β
α
(a) SU(2) D4 Symanzik Square
1
0.036
0.083
0.107
0.5
1.0
Sym BE
Wil BE
0λ1 W1
1-link P
V24 Haar
β
α
(b) SU(3) D4 Symanzik Square
1
0.040
0.080
0.120
0.146
0.5
1.0
Sym BE
1-link BE
1-link CF
V24 Haar
Figure 1. Certified Dobrushin and Dobrushin–Shlosman contraction factors α(β)
for the 4D D4 O(a2)-improved Symanzik square-plaquette action (2) (Tables 2–3).
On both SU(2) and SU(3), exact V24 Haar-invariance cancellation strictly beats 1-
link Poincaré by +16.88% in c1, reaching 2.983× BE (1.278× unimproved Wilson
BE) for SU(2) and 1.823× BE for SU(3).
[5, 9]) and exploring reflection-positive positive-weight improved actions on D4 where Dobrushin–
Shlosman decay combines with OS-RP to yield positive transfer-matrix mass gaps.
References
1. Dominique Bakry, Ivan Gentil, and Michel Ledoux, Analysis and geometry of Markov diffusion operators,
Grundlehren der mathematischen Wissenschaften, vol. 348, Springer, Cham, 2014.
2. József Barta, Sur la vibration fondamentale d’une membrane, Comptes Rendus Hebdomadaires des Séances de
l’Académie des Sciences 204 (1937), 472–474.
3. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2957.
4.
, Average plaquette of SU(2) gauge theory on a body-centered hypercubic lattice, Physical Review Letters
52 (1984), no. 6, 403–406.
5. Sourav Chatterjee, Rigorous solution of strongly coupled SO(n) lattice gauge theory in the large n limit, Commu-
nications in Mathematical Physics 366 (2019), no. 1, 203–268.
6. Benoît Collins, Moments and cumulants of polynomial random variables on unitary groups, the Itzykson–Zuber
integral, and free probability, International Mathematics Research Notices 2003 (2003), no. 17, 953–982.
7. Roland L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of
its regularity, Theory of Probability and Its Applications 13 (1968), no. 2, 197–224.
8. Roland L. Dobrushin and Senya B. Shlosman, Constructive criterion for the uniqueness of Gibbs field, Statistical
Physics and Dynamical Systems, Birkhäuser, Boston, 1985, pp. 347–370.


12
LLUIS ERIKSSON
9. Lluís Eriksson, Universal w1–poincaré Dobrushin–Shlosman vertex-star contraction beats Bakry–émery across
four-dimensional D4 SU(n) lattice Yang–Mills theory for all n ≥2, AI Research Repository (airr.science), Paper
ID ARR-2026-3RM02XEQ7S92E8BA, 2026.
10. Hans-Otto Georgii, Gibbs measures and phase transitions, 2nd ed., De Gruyter, Berlin, 2011.
11. Martin Lüscher and Peter Weisz, On-shell improved lattice gauge theories, Communications in Mathematical
Physics 97 (1985), no. 1–2, 59–77.
12. Pietro Menotti and Andrea Pelissetto, Reflection positivity and Gröbner basis for lattice gauge theories with
improved actions, Communications in Mathematical Physics 113 (1987), no. 3, 369–373.
13. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
14. Kurt Symanzik, Continuum limit and improved action in lattice theories I. Principles and φ4 theory, Nuclear
Physics B 226 (1983), no. 1, 187–204.
15. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

