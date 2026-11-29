# Constructive Simultaneous Temporal Deconfinement and Spatial Confinement in (2+1)- and (3+1)-Dimensional Anisotropic SU(2) Lattice Yang-Mills Theory

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-0T8P9VVFY69KYSKD` (v1)  
**Canonical PDF SHA-256:** `8cb7fc63c0c0f20b07fba4d8a593f846387bf97d99376c9fe983133aaef57fda`

---

AIRR.SCIENCE · ARR-2026-0T8P9VVFY69KYSKD v1 [Mathematical Physics] 29 Nov 2026
CONSTRUCTIVE SIMULTANEOUS TEMPORAL DECONFINEMENT AND
SPATIAL CONFINEMENT IN (2 + 1)- AND (3 + 1)-DIMENSIONAL
ANISOTROPIC SU(2) LATTICE YANG–MILLS THEORY
LLUÍS ERIKSSON
Abstract. We prove explicit, non-asymptotic, computer-certified theorems establishing the simul-
taneous coexistence of temporal deconfinement (vanishing temporal string tension στ = 0, strictly
positive Polyakov-loop long-range order lim infL→∞⟨LxLy⟩TD
L ≥m2
∗> 0, diverging Polyakov sus-
ceptibility, and spontaneous Z2 center symmetry breaking) and strict spatial confinement (spatial
Wilson-loop area law σs ≥σs,∗> 0) on the exact same even periodic spatial tori TD
L (L →∞) in
(2 + 1)- and (3 + 1)-dimensional Nτ = 1 anisotropic SU(2) Wilson lattice Yang–Mills theory. Our
proof combines four self-contained ingredients: (i) exact dual-hyperplane reflection positivity on TD
L
(site-hyperplane reflections along the bond axis paired with Osterwalder–Seiler midpoint-split bond-
bisecting reflections along all D −1 transverse axes) yielding a D-dimensional parallel-bond chess-
board inequality; (ii) exact Z2 spatial link-flip symmetry Eτ,P [Tr Up] = 0, which by Jensen’s inequal-
ity eliminates all βs-loss from the partition-function denominator; (iii) a two-zone equatorial buffer
decomposition of the exact Nτ = 1 SU(2) Harish-Chandra–Itzykson–Zuber kernel whose symmetric
Hilbert–Schmidt transfer-kernel norm decays as O(β−(D−1)
τ
), paired with an elementary periodic-
torus wrapping-contour bound and exact 2D simple-polygon / 3D 9-slot breadth-first-search Fuss–
Catalan contour counts (B3 = 99/88); and (iv) exact uniform-in-βτ Ginibre Z2 gauge domination
on TD
L . Evaluating all closed-form elementary bounds in 120-digit mpmath.iv interval arithmetic
(with zero black-box special functions, zero numerical quadrature, and direct outward integer round-
ing) and mechanically checking the rational analytic inequalities and full Peierls-to-magnetization
certificate chain in standalone zero-import, zero-axiom Lean 4.36.0 (CoexistenceCerts.lean), we
certify 24 explicit coexistence points (12 in (2 + 1)D, 12 in (3 + 1)D) together with monotonicity
inequalities proving simultaneous στ = 0 and σs > 0 on the entire semi-infinite parameter strips
[ 450, ∞) × (0, 0.30 ] and [ 500, ∞) × (0, 0.50 ] in (2 + 1)D and [ 800, ∞) × (0, 0.04 ] in (3 + 1)D.
1. Introduction
A central qualitative prediction of finite-temperature non-Abelian gauge theory [14, 3] is the
coexistence, in the high-temperature deconfined phase, of temporal deconfinement—manifested by
spontaneous breaking of the global ZN center symmetry, long-range order of Polyakov loops, and
vanishing static quark–antiquark string tension στ = 0—with spatial confinement, manifested by a
strictly positive area-law string tension σs > 0 for large space-like Wilson loops lying inside a fixed
time slice. In their landmark work, Borgs and Seiler [3] (see also [2]) established this phenomenon
existentially for anisotropic lattice Yang–Mills theory at suﬀiciently large temporal coupling βτ and
suﬀiciently small spatial coupling βs, using reflection positivity, chessboard estimates [7, 13], and
cluster expansions. However, the existential thresholds in [3] leave open explicit, non-asymptotic
parameter domains where both στ = 0 (with a certified quantitative lower bound m∗> 0 on the
spontaneous Polyakov magnetization) and σs ≥σs,∗> 0 are proved to hold simultaneously on the
same finite-volume periodic tori as the spatial volume tends to infinity.
In this work we provide a completely self-contained, elementary, and quantitatively certified proof
of simultaneous temporal deconfinement and spatial confinement for Nτ = 1 anisotropic SU(2)
Wilson lattice Yang–Mills theory [15] in both physical spatial dimensions D ∈{2, 3} (spacetime
dimensions d = D+1 ∈{3, 4}). Our strategy bypasses high-temperature polymer cluster expansions
Date: November 29, 2026.
Independent Researcher, Östersund, Sweden | https://airr.science/papers/ARR-2026-0T8P9VVFY69KYSKD/


2
LLUÍS ERIKSSON
completely and achieves sharp, explicit, semi-infinite coexistence strips through four streamlined
mechanisms:
(1) Dual-hyperplane reflection positivity and parallel-bond chessboard inequality (Section 3):
On any even periodic spatial torus TD
L , a spatial bond e = ⟨x, x + ˆe1⟩lies strictly inside a
single slab between adjacent site-hyperplanes {z1 = m} and strictly on one side of every
transverse bond-bisecting hyperplane {zν = m + 1
2} (ν = 2, . . . , D). Combining elementary
Fubini site-hyperplane reflection positivity in direction 1 with Osterwalder–Seiler midpoint-
splitting bond-bisecting reflection positivity in directions 2, . . . , D yields the exact parallel-
bond chessboard bound P(F(A)) ≤P(F(E1))|A|/LD for all βτ, βs ≥0 without gauge fixing.
(2) Exact βs-free Jensen denominator and two-zone HCIZ transfer-kernel bound (Section 4):
Integrating out the spatial links at βs = 0 yields the exact Harish-Chandra–Itzykson–
Zuber (HCIZ) edge weight [11, 12] Wβτ (αx, αy) = sinh(βτ sin αx sin αy)
βτ sin αx sin αy
eβτ cos αx cos αy. Because
the temporal action is invariant under independent spatial link flips Ue 7→−Ue, we have
Eτ,P [Tr Up] = 0 identically, so Jensen’s inequality gives ZTD
L (βτ, βs) ≥Zτ,TD
L (βτ) with zero
βs-loss in the denominator. Introducing a two-zone equatorial buffer 0 < δ < δ′ < 1 con-
verts the D-dimensional chessboard numerator into LD−1 identical 1D symmetric Hilbert–
Schmidt ring traces Tr(KL
F ), whose per-site weight ρ(βτ, βs) decays as O(β−1
τ ) in (2 + 1)D
and O(β−2
τ ) in (3+1)D. Notice that Z2 symmetry breaking at Nτ = 1 is genuinely entropic–
Jacobian: along the SU(2) equator αx = αy = π/2, the Haar measure 2
π sin2 α is maximal,
but each of the D bonds per site (|E| = DLD) incurs a 1/(2βτ) penalty from sinh(βτ)/βτ,
beating the O(β−3/2
τ
) pole Haar-volume penalty whenever D ≥2.
(3) Self-contained periodic-torus Peierls argument and semi-infinite strips (Section 5): We
give an elementary combinatorial-topology treatment of non-wrapping vs. wrapping cutsets
on TD
L (proving wrapping probabilities vanish as O(LDqL/2) →0), paired with exact 2D
simple-polygon counts (≤n−2
2 3n−2) and 3D 9-slot breadth-first-search (BFS) Fuss–Catalan
plaquette counts (≤n−2
4
93
84 Bn
3 , B3 = 99/88 ≈23.0921) [6]. A six-line monotonicity proof
upgrades each certified point (βτ,0, βs,0) to the entire semi-infinite strip [βτ,0, ∞) × (0, βs,0].
(4) Simultaneous uniform-in-βτ spatial confinement on TD
L (Section 6): Splitting Ue = σe eUe
(σe ∈{±1}) and applying five-line Ginibre signed-coupling domination [10, 9, 6] directly
on TD
L yields σs(βτ, βs) ≥−ln tanh(βs) in (2 + 1)D (all βs > 0) and σs(βτ, βs) ≥
−ln(B3 tanh βs) in (3 + 1)D (all 0 < βs < artanh(88/99) ≈0.043332), uniformly for all
βτ ∈[0, ∞).
Compared with our earlier finite-temperature studies—which established temporal deconfinement
for effective Polyakov models [5] and uniform-in-βτ spatial confinement [6] separately—the present
paper unifies both sides into a single constructive theorem on the exact same periodic-torus Wilson
gauge ensemble TD
L and certifies 24 explicit coexistence points and semi-infinite parameter strips in
both (2+1)D and (3+1)D via 120-digit mpmath.iv interval arithmetic and zero-axiom Lean 4.36.0.
2. Model, Observables, and Exact Nτ = 1 HCIZ Kernel
Fix spatial dimension D ∈{2, 3} and an even integer L ≥4. Let Λ = TD
L = (Z/LZ)D denote
the D-dimensional periodic spatial torus with vertex set V (Λ) (|V (Λ)| = LD), undirected nearest-
neighbor edge set E(Λ) (|E(Λ)| = DLD), and unoriented elementary spatial plaquette set P(Λ)
(|P(Λ)| =
 D
2

LD). At each site x ∈Λ sits a temporal Polyakov-loop variable Px ∈SU(2) (repre-
senting the single periodic temporal link at Nτ = 1), and on each oriented spatial edge e = (x, y)
sits a spatial link variable Uxy = U †
yx ∈SU(2).
Definition 2.1 (Anisotropic Nτ
= 1 SU(2) Wilson Lattice Yang–Mills Measure). For cou-
plings βτ
≥0 and βs ≥0, the finite-volume Boltzmann probability measure µTD
L ; βτ,βs on


SIMULTANEOUS DECONFINEMENT AND SPATIAL CONFINEMENT IN SU(2) LATTICE YM
3
ΩL := SU(2)V (Λ) × SU(2)E(Λ) is
dµTD
L ; βτ,βs(P, U) :=
1
ZTD
L (βτ, βs) exp

βτSτ(P, U) + βsSs(U)

dP dU,
(1)
where dP = Q
x∈Λ dPx and dU = Q
e∈E(Λ) dUe are products of normalized Haar measures on SU(2),
and
Sτ(P, U) :=
X
⟨x,y⟩∈E(Λ)
1
2 Tr
 PxUxyP †
yU †
xy

,
Ss(U) :=
X
p∈P(Λ)
1
2 Tr(Up),
(2)
with Up = Ux1x2Ux2x3Ux3x4Ux4x1 the ordered holonomy around plaquette p. Note that 1
2 Tr(W) ∈
[−1, 1] is real and orientation-invariant for every W ∈SU(2).
The normalized fundamental Polyakov loop at site x ∈Λ is Lx :=
1
2 Tr(Px) ∈[−1, 1]. The
action (2) is invariant under the global Z2 center transformation Px 7→−Px (∀x ∈Λ), which sends
Lx 7→−Lx while leaving Sτ, Ss, and all spatial Wilson loops invariant. For a rectangular spatial
Wilson loop CR,S ⊂E(Λ) of side lengths R, S ≥1 lying in the (x1, x2) plane, let Ws(CR,S) :=
Q
e∈CR,S Ue denote its path-ordered holonomy. We define the infinite-volume temporal and spatial
string tensions on the same sequence of even periodic tori TD
L by
στ(βτ, βs) := lim sup
|x−y|→∞
lim sup
L→∞

−
1
|x −y| ln
⟨LxLy⟩TD
L ; βτ,βs


,
(3)
σs(βτ, βs) := lim inf
R,S→∞lim inf
L→∞

−1
RS ln
⟨1
2 Tr Ws(CR,S)⟩TD
L ; βτ,βs


,
(4)
where L →∞runs over even integers (and x, y ∈ZD are embedded canonically into TD
L for
L > 2 max(∥x∥∞, ∥y∥∞)).
Note that if lim infL→∞⟨LxLy⟩TD
L ; βτ,βs ≥m2
∗> 0 uniformly for all
x, y ∈ZD, then στ(βτ, βs) = 0 immediately.
Lemma 2.2 (Exact Nτ = 1 SU(2) HCIZ Edge Kernel). Let Px, Py ∈SU(2) have eigenvalues e±iαx
and e±iαy with αx, αy ∈[0, π] (so Lx = cos αx, Ly = cos αy). For every βτ ≥0,
Wβτ (αx, αy) :=
Z
SU(2)
exp
βτ
2 Tr
 PxUP †
yU †
dU = sinh(βτ sin αx sin αy)
βτ sin αx sin αy
exp(βτ cos αx cos αy),
(5)
where sinh 0
0
:= 1. Under the normalized Haar measure on SU(2), the class angle α ∈[0, π] has
probability density dν(α) := 2
π sin2 α dα.
Proof. By bi-invariance of the Haar measure dU, we may diagonalize Px = diag(eiαx, e−iαx) and
Py = diag(eiαy, e−iαy). Parameterizing U ∈SU(2) in Euler coordinates
U =

cos t eiϕ
sin t eiψ
−sin t e−iψ
cos t e−iϕ

,
t ∈[0, π/2],
ϕ, ψ ∈[0, 2π),
the normalized Haar measure is dU = d(sin2 t) dϕ
2π
dψ
2π , and direct matrix multiplication yields
1
2 Tr(PxUP †
yU †) = cos2 t cos(αx−αy)+sin2 t cos(αx+αy) = cos αx cos αy+(2 cos2 t−1) sin αx sin αy.
Setting s := 2 cos2 t −1 (uniform on [−1, 1]), integrating over ϕ, ψ gives 1, and integrating
1
2
R 1
−1 eβτs sin αx sin αy ds yields (5). The class-angle density dν(α) = 2
π sin2 α dα is the Weyl integra-
tion formula for SU(2).
□


4
LLUÍS ERIKSSON
3. Dual-Hyperplane Reflection Positivity and Chessboard Bounds
Fix an even torus Λ = TD
L (D ∈{2, 3}, L ≥4 even). We establish reflection positivity with respect
to two distinct families of reflection hyperplanes: site-hyperplanes (passing through vertices) and
bond-bisecting hyperplanes (passing through edge midpoints).
Theorem 3.1 (Dual-Hyperplane Reflection Positivity on TD
L ). Let βτ, βs ≥0 and L ≥4 be even.
(1) (Site-hyperplane reflection positivity) For any coordinate µ ∈{1, . . . , D} and m ∈Z/LZ,
let θ(m)
µ
be the reflection zµ 7→(2m −zµ) mod L across the site-hyperplane H(m)
µ
:= {z ∈
TD
L : zµ ∈{m, m+L/2}}, partitioning TD
L into closed half-tori H+ := {m ≤zµ ≤m+L/2}
and H−:= {m + L/2 ≤zµ ≤m + L} with H+ ∩H−= H(m)
µ
. Define (Θ(m)
µ
A)(P, U) :=
A(θ(m)
µ
P, θ(m)
µ
U) where (θP)x := Pθx and (θU)xy := Uθx,θy. Then for every bounded mea-
surable observable A supported on variables in H+,

A · Θ(m)
µ
A

TD
L ; βτ,βs ≥0.
(6)
(2) (Bond-bisecting reflection positivity) For any coordinate ν ∈{1, . . . , D} and m ∈Z/LZ,
let ˜θ(m)
ν
be the reflection zν 7→(2m + 1 −zν) mod L across the bond-bisecting hyperplane
Π(m)
ν
:= {zν ∈{m + 1
2, m + L
2 + 1
2}}, partitioning TD
L into disjoint half-tori Π+ := {m + 1 ≤
zν ≤m + L/2} and Π−:= TD
L \ Π+.
Define (eΘ(m)
ν
A)(P, U) := A(˜θ(m)
ν
P, ˜θ(m)
ν
U) with
(˜θP)x := P˜θx and (˜θU)xy := U˜θx,˜θy.
Then for every bounded measurable observable A
supported strictly on variables (Px)x∈Π+ and (Ue)e⊂Π+,

A · eΘ(m)
ν
A

TD
L ; βτ,βs ≥0.
(7)
Proof. (1) No spatial edge and no spatial plaquette crosses the site-hyperplane H(m)
µ
. Hence the
total weighted action Stot(P, U) := βτSτ(P, U)+βsSs(U) splits exactly as Stot(P, U) = S0(P0, U0)+
S+(P+, U+) + S−(P−, U−), where (P0, U0) are the variables supported on H(m)
µ
, S0 is real-valued,
and S−(P−, U−) = S+(θP−, θU−) because every temporal plaquette 1
2 Tr(PxUxyP †
yU †
xy) and spatial
plaquette 1
2 Tr(Up) is real and maps onto its exact reflected counterpart under θ(m)
µ
. By Fubini’s
theorem,
ZTD
L

A · Θ(m)
µ
A

=
Z
dP0 dU0 eS0(P0,U0)

Z
dP ◦
+ dU ◦
+ eS+(P+,U+)A(P+, U+)

2
≥0,
where (P ◦
+, U ◦
+) denotes the variables in H+ \ H(m)
µ
.
(2) Following Osterwalder and Seiler [13], for every spatial edge e = (x, ˜θx) crossing Π(m)
ν
(with
x ∈Π+), insert a pair of independent Haar variables Ve,+, Ve,−∈SU(2) via Ue = Ve,+V †
e,−, extending
the reflection by ˜θVe,+ := Ve,−. By Haar invariance,
R
dUe f(Ue) =
R
dVe,+ dVe,−f(Ve,+V †
e,−), and
every non-crossing term splits as S+ + eΘS+. For each crossing temporal plaquette on e = (x, ˜θx),
setting Ae,+ := V †
e,+PxVe,+ (supported on Π+) and recalling (eΘF)(P, U) = F(˜θP, ˜θU) gives
Tr
 PxUeP †
˜θxU †
e

= Tr
 (V †
e,+PxVe,+)(V †
e,−P˜θxVe,−)†
=
2
X
a,b=1
(Ae,+)ab (eΘ(Ae,+)ab).
Similarly, for each crossing spatial plaquette p = (x′, x, ˜θx, ˜θx′) crossing Π(m)
ν
on edges e = (x, ˜θx)
and e′ = (x′, ˜θx′), setting Bp,+ := V †
e′,+Ux′,xVe,+ (supported on Π+) and using U˜θx,˜θx′ = U †
˜θx′,˜θx =


SIMULTANEOUS DECONFINEMENT AND SPATIAL CONFINEMENT IN SU(2) LATTICE YM
5
(˜θUx′,x)† yields
Tr(Up) = Tr
 Ux′,xVe,+V †
e,−U˜θx,˜θx′Ve′,−V †
e′,+

=
2
X
a,b=1
(Bp,+)ab (eΘ(Bp,+)ab).
Expanding exp( βτ
2 Tr(· · · )) and exp( βs
2 Tr(· · · )) in power series with nonnegative coeﬀicients
(βτ/2)n
n!
, (βs/2)k
k!
≥0 expresses the crossing Boltzmann weight as a convergent sum of terms Cα · eΘCα
with Cα supported on Π+, so ⟨A · eΘ(m)
ν
A⟩= Z−1
TD
L
P
α
 R
dµ+ACα
2 ≥0.
□
We next recall and self-containedly prove the 1D chessboard inequality for arbitrary even L ≥
2 [7, 1], and combine site-hyperplane and bond-bisecting reflections to obtain our D-dimensional
parallel-bond chessboard estimate.
Lemma 3.2 (1D Chessboard Inequality for Arbitrary Even L). Let L ≥2 be even, and let ⟨·⟩
be a probability expectation on L slabs k ∈Z/LZ that is reflection-positive with respect to every
hyperplane separating adjacent slabs k −1 and k (for all k ∈Z/LZ). For any bounded nonnegative
observables F0, . . . , FL−1 supported on slabs 0, . . . , L −1 respectively,
*L−1
Y
k=0
Fk
+
≤
L−1
Y
k=0
*L−1
Y
j=0
Θ(j,k)Fk
+1/L
,
(8)
where Θ(j,k)Fk is the reflected copy of Fk placed in slab j by alternating reflections across the
inter-slab hyperplanes.
Proof. By bounded convergence it suﬀices to prove (8) with Fk replaced by Fk +ε ≥ε > 0 (then let
ε ↓0). Setting ∥Fk∥:= ⟨QL−1
j=0 Θ(j,k)Fk⟩1/L > 0, define for any L-tuple (G0, . . . , GL−1) of reflected
copies chosen from {F0, . . . , FL−1} the normalized functional
Φ(G0, . . . , GL−1) :=

 QL−1
k=0 Gk

QL−1
k=0 ∥Gk∥
.
Because the set of such L-tuples is finite (at most LL elements), Φ attains its maximum M ≥1
(since Φ(F0, . . . , Θ(L−1,0)F0) = 1). Among all maximizers, pick one with the longest contiguous run
of reflected copies of a single slab observable G∗(say occupying slabs 0, 1, . . . , r−1 with 1 ≤r ≤L).
If r < L, apply Cauchy–Schwarz with respect to the reflection hyperplane between slabs r −1 and
r (paired with the opposite hyperplane between r −1 + L/2 and r + L/2):
Φ(G0, . . . , GL−1)2 ≤Φ
 reflection of {r −L/2, . . . , r −1}

× Φ
 reflection of {r, . . . , r + L/2 −1}

≤M2.
Hence both factors equal M; in particular, the first factor is a maximizer whose contiguous run
of reflected copies of G∗has length 2r if r ≤L/2 (reflecting {0, . . . , r −1} across the hyperplane
into {r, . . . , 2r −1}) and length L if r > L/2 (since the entire half-torus {r −L/2, . . . , r −1} lies
inside {0, . . . , r −1} and reflects to fill all L slabs), in either case min(2r, L) > r, contradicting the
maximality of r. Thus r = L, so M = Φ(G∗, ΘG∗, . . . ) = 1, proving (8).
□
Fix a threshold δ ∈(0, 1) and partition SU(2) at each site x ∈TD
L into three disjoint regions:
G+
x := {Lx ≥δ},
G−
x := {Lx ≤−δ},
Bx := {|Lx| < δ}.
For each spatial edge e = ⟨u, v⟩∈E(TD
L ), define the symmetric bad-bond event
Fe :=
 {Lu ≥δ, Lv ≥δ} ∪{Lu ≤−δ, Lv ≤−δ}
c,
(9)
and for any edge subset A ⊆E(TD
L ), set F(A) := T
e∈A Fe. Denote by Eµ(TD
L ) := {⟨x, x + ˆeµ⟩: x ∈
TD
L } the LD bonds oriented along coordinate µ ∈{1, . . . , D}.


6
LLUÍS ERIKSSON
Theorem 3.3 (D-Dimensional Parallel-Bond and Site Chessboard Estimates). For every even
L ≥4, βτ, βs ≥0, δ ∈(0, 1), coordinate µ ∈{1, . . . , D}, and subset A ⊆Eµ(TD
L ),
PTD
L ; βτ,βs
 F(A)

≤

PTD
L ; βτ,βs
 F(E1(TD
L ))
|A|/LD
,
(10)
PTD
L ; βτ,βs(0 ∈B0) ≤

PTD
L ; βτ,βs
 \
z∈TD
L
Bz
1/LD
.
(11)
Proof. By lattice cubic symmetry we may take µ = 1 in (10). Slice E1(TD
L ) into L slabs Sk :=
{⟨(k, x⊥), (k + 1, x⊥)⟩: x⊥∈TD−1
L
} (k ∈Z/LZ). Each slab event F(A ∩Sk) depends solely on
the Polyakov loops in {k ≤z1 ≤k + 1} and is symmetric under endpoint swap Lu ↔Lv. By
site-hyperplane reflection positivity (Theorem 3.1(1)) across {z1 = m} and Lemma 3.2,
P(F(A)) ≤
L−1
Y
k=0

P


\
x⊥∈π⊥(A∩Sk)
G(x⊥)




1/L
,
where π⊥(A ∩Sk) ⊆TD−1
L
is the set of transverse coordinates of bonds in A ∩Sk and G(x⊥) :=
TL−1
j=0 F⟨(j,x⊥),(j+1,x⊥)⟩is supported solely on the 1D line at transverse coordinate x⊥. Crucially, for
every transverse direction ν ∈{2, . . . , D}, each line observable G(x⊥) lies strictly on one side of every
bond-bisecting hyperplane Π(m)
ν
and obeys eΘ(m)
ν
G(x⊥) = G(˜θ(m)
ν
x⊥). Applying Theorem 3.1(2) and
Lemma 3.2 sequentially along ν = 2, . . . , D yields
P


\
x⊥∈π⊥(A∩Sk)
G(x⊥)

≤

P
 F(E1(TD
L ))
|π⊥(A∩Sk)|/LD−1
.
Multiplying over k = 0, . . . , L−1 and using PL−1
k=0 |π⊥(A∩Sk)| = |A| establishes (10). Estimate (11)
follows identically by applying bond-bisecting reflection positivity (Theorem 3.1(2)) and Lemma 3.2
sequentially along all D coordinates ν = 1, . . . , D to the single-site indicator 1B0.
□
4. Exact βs-Free Denominator and Two-Zone Transfer-Kernel Bound
We now bound the right-hand sides of (10) and (11) by elementary closed-form functions of
(βτ, βs) using zero numerical quadrature and zero black-box special functions.
Lemma 4.1 (βs-Free Jensen Partition-Function Lower Bound). For every finite lattice Λ = TD
L
and all βτ, βs ≥0,
ZTD
L (βτ, βs) ≥Zτ,TD
L (βτ) :=
Z
SU(2)V (Λ)


Y
⟨x,y⟩∈E(Λ)
Wβτ (αx, αy)

dP.
(12)
Proof. Fix P ∈SU(2)V (Λ) and denote by Eτ,P [·] the expectation over U ∈SU(2)E(Λ) with prob-
ability weight proportional to eβτSτ(P,U)dU. For any single spatial plaquette p ∈P(Λ), pick an
edge e0 ∈p and perform the Haar-preserving involution Ue0 7→−Ue0 (leaving all other links un-
changed). Because Tr(Px(−Ue0)P †
y(−Ue0)†) = Tr(PxUe0P †
yU †
e0), the temporal action Sτ(P, U) is
strictly invariant, whereas Tr(Up) 7→−Tr(Up). Hence Eτ,P [Tr(Up)] = 0 for every p ∈P(Λ), so
Eτ,P [Ss(U)] = 0. By Jensen’s inequality,
Z
eβτSτ(P,U)+βsSs(U) dU = Zτ(P) Eτ,P

eβsSs(U)
≥Zτ(P) eβsEτ,P [Ss(U)] = Zτ(P),
where Zτ(P) = Q
⟨x,y⟩∈E(Λ) Wβτ (αx, αy) by Lemma 2.2. Integrating over dP yields (12).
□


SIMULTANEOUS DECONFINEMENT AND SPATIAL CONFINEMENT IN SU(2) LATTICE YM
7
Next we record two elementary closed-form integral bounds whose underlying rational inequalities
are mechanically certified in zero-axiom Lean 4.36.0.
Lemma 4.2 (Closed-Form Pole-Cap Lower Bound and Gaussian Upper Bound). For every β > 0
and D ∈{2, 3}, setting c := 2Dβ:
(1) (Denominator lower bound) Defining z(β, D) := 2
π
R π/2
0
sin2 α e−c(1−cos α) dα, we have
 e−DβLDZτ,TD
L (β)
1/LD
≥z(β, D) ≥zlb(β, D) :=
r
2
πc3

1 −3
4c

−2
√
2(c + 1)
πc2
e−c.
(13)
(2) (Gaussian kernel-integral upper bound) Uniformly for every α ∈[0, π],
2
π
Z π
0
sin2 γ e−β(1−cos(α−γ)) dγ ≤Ig(β) :=
r 8
πβ

1 + 1
4β

.
(14)
Proof. (1) Restricting every site x ∈TD
L to αx ∈[0, π/2] and using sinh u
u
≥1 (u ≥0) together with
the elementary identity
cos αx cos αy−1 = −(1−cos αx)−(1−cos αy)+(1−cos αx)(1−cos αy) ≥−(1−cos αx)−(1−cos αy),
each site has degree 2D in TD
L , so summing over all DLD edges decouples e−DβLDZτ,TD
L (β) ≥
  R π/2
0
e−2Dβ(1−cos α) dν(α)
LD
= z(β, D)LD. Substituting t = 1 −cos α ∈[0, 1] gives z(β, D) =
2
π
R 1
0
p
t(2 −t) e−ct dt. Since 2 −t −2(1 −t/2)2 = t(1 −t/2) ≥0 on [0, 1] (certified in Lean 4 by
denominator_sqrt_bound), we have √2 −t ≥
√
2(1 −t/2), whence
z(β, D) ≥2
√
2
π
Z ∞
0
t1/2e−ct dt −
Z ∞
1
t e−ct dt −1
2
Z ∞
0
t3/2e−ct dt

.
Using
R ∞
0 t1/2e−ct dt =
√π
2c3/2 ,
R ∞
0 t3/2e−ct dt = 3√π
4c5/2 , and
R ∞
1 t e−ct dt = c+1
c2 e−c yields (13).
(2) Using sin2 γ ≤1 and ϕ = γ −α, the integral is at most
2
π
R π−α
−α
e−β(1−cos ϕ) dϕ.
Dif-
ferentiating h(a) :=
R a+π
a
e−β(1−cos ϕ) dϕ gives h′(a) = e−β(1+cos a) −e−β(1−cos a), which is pos-
itive on [−π, −π/2) and negative on (−π/2, 0], so h(−α) ≤h(−π/2) = 2
R π/2
0
e−β(1−cos ϕ) dϕ.
Substituting u = sin(ϕ/2) ∈[0, 1/
√
2] gives 1 −cos ϕ = 2u2 and dϕ =
2 du
√
1−u2 .
On [0, 1/
√
2],
u2 ≤1/2 implies (1 + u2)2(1 −u2) = 1 + u2(1 −u2 −u4) ≥1 + 1
4u2 ≥1 (certified in Lean 4 by
gaussian_jacobian_bound), so (1 −u2)−1/2 ≤1 + u2. Therefore,
4
π
Z π/2
0
e−β(1−cos ϕ) dϕ = 8
π
Z 1/
√
2
0
e−2βu2
√
1 −u2 du
≤8
π
Z ∞
0
(1 + u2)e−2βu2 du = 8
π
 √π
2√2β +
√π
4(2β)3/2

,
which simplifies algebraically to Ig(β) =
q
8
πβ
 1 + 1
4β

.
□
We now introduce the two-zone equatorial buffer 0 < δ < δ′ < 1 and an auxiliary cutoff η ∈(0, 1).
Set B′ := {α ∈[0, π] : | cos α| < δ′} ⊃B = {| cos α| < δ}, s2
δ := 1 −δ2, s2
δ′ := 1 −(δ′)2, and define
the exact algebraic angular gap
g(δ, δ′) := 1 −cos(arccos δ −arccos δ′) = (δ′ −δ)2 +
 √
1 −δ2 −
p
1 −(δ′)22
2
> 0,
(15)


8
LLUÍS ERIKSSON
together with the closed-form single-edge and transfer-kernel constants
κtr(βτ; δ′, η) := max

1
2ηs2
δ′βτ
, exp

−(1 −η)2
2
s2
δ′βτ

,
κin(βτ; δ′) :=
1
2s2
δ′βτ
,
(16)
Mub(βτ, D; δ, δ′, η) := κtr(βτ; δ′, η)D−1 κin(βτ; δ′) Ig(βτ) + exp
 −βτ g(δ, δ′)

,
(17)
ρ(βτ, βs, D; δ, δ′, η) := exp
D
2

βs
 Mub(βτ, D; δ, δ′, η)
zlb(βτ, D)
,
(18)
ρsite(βτ, βs, D; δ) := exp
D
2

βs
 κin(βτ; δ)D Ig(βτ)
zlb(βτ, D)
.
(19)
Theorem 4.3 (Two-Zone Symmetric Transfer-Kernel Bound on TD
L ). Assume 0 < δ < δ′ < 1,
η ∈(0, 1), zlb(βτ, D) > 0, and κtr(βτ; δ′, η) ≤1. Then for every even L ≥4,

PTD
L ; βτ,βs
 F(E1(TD
L ))
1/LD
≤ρL(βτ, βs) := ρ(βτ, βs, D; δ, δ′, η) ·

1
Mub(βτ, D; δ, δ′, η)
1/L
,
(20)

PTD
L ; βτ,βs
 \
z∈TD
L
Bz
1/LD
≤ρsite,L(βτ, βs) := ρsite(βτ, βs, D; δ) ·

1
κin(βτ; δ)D Ig(βτ)
1/L
,
(21)
and consequently lim supL→∞ρL = ρ and lim supL→∞ρsite,L = ρsite, with ρ = O(β−(D−1)
τ
) as
βτ →∞at fixed (βs, δ, δ′, η).
Proof. First note two pointwise bounds on e−βWβ(α, γ) for α, γ ∈[0, π]. Since sinh u ≤1
2eu for
u > 0 and sinh u
u
≤eu for all u ≥0 (as 1 −e−2u ≤2u), we always have
e−βWβ(α, γ) ≤e−β(1−cos(α−γ)) ≤1,
e−βWβ(α, γ) ≤e−β(1−cos(α−γ))
2β sin α sin γ
(sin α sin γ > 0).
(22)
If α ∈B′ (so sin α > sδ′) and γ ∈[0, π] is arbitrary, split into two cases:
• If sin γ ≥ηsδ′, then sin α sin γ > ηs2
δ′, so (22) gives e−βWβ(α, γ) ≤
1
2ηs2
δ′β.
• If sin γ < ηsδ′, then 2 sin |α−γ|
2
≥| sin α −sin γ| > (1 −η)sδ′, hence 1 −cos(α −γ) =
2 sin2 α−γ
2
> (1−η)2
2
s2
δ′, and (22) gives e−βWβ(α, γ) ≤exp(−(1−η)2
2
s2
δ′β).
Hence e−βτ Wβτ (α, γ) ≤κtr ≤1 whenever at least one of α, γ lies in B′. In all four membership
cases of (α, γ) relative to B′, this implies the factored transverse bound
e−βτ Wβτ (α, γ) ≤κ
1
2 1B′(α)
tr
κ
1
2 1B′(γ)
tr
.
(23)
Now bound the numerator of P(F(E1(TD
L ))). Using Ss(U) ≤
 D
2

LD pointwise and integrating
out U via Lemma 2.2 yields
e−DβτLDZTD
L
 F(E1)

≤e(D
2)βsLD Z
[0,π]LD

Y
e∈E1
1F (αe) e−βτ Wβτ (αe)


×

Y
e∈E\E1
e−βτ Wβτ (αe)

dν⊗LD.


SIMULTANEOUS DECONFINEMENT AND SPATIAL CONFINEMENT IN SU(2) LATTICE YM
9
Applying (23) to every transverse edge e ∈E(TD
L ) \ E1(TD
L ) assigns to each site x a total factor
(κ1/2
tr )2(D−1)1B′(αx) = ψ(αx)2, where ψ(α) := κ
D−1
2
1B′(α)
tr
∈(0, 1]. Splitting ψ(αx)2 = ψ(αx)ψ(αx)
between the two edges of E1(TD
L ) incident to x factorizes the integral completely into LD−1 identical
1D periodic ring traces:
e−DβτLDZTD
L
 F(E1)

≤e(D
2)βsLD  Tr(KL
F )
LD−1
,
where KF is the bounded, symmetric, nonnegative Hilbert–Schmidt integral operator on the space
L2([0, π], dν) with kernel
KF (α, γ) := 1F (α, γ) e−βτ Wβτ (α, γ) ψ(α)ψ(γ) ∈[0, 1].
We bound the Schur norm M := supα∈[0,π]
R π
0 KF (α, γ) dν(γ):
• Suppose (α, γ) ∈F and at least one of α, γ lies outside B′ (say cos α ≥δ′ by α ↔γ and
θ 7→π −θ symmetry). Since (α, γ) ∈F and cos α ≥δ′ > δ, we must have cos γ < δ, so
γ −α > arccos δ −arccos δ′ ∈(0, π/2) and 1 −cos(α −γ) > g(δ, δ′). Since ψ ≤1, we get
KF (α, γ) ≤e−βτg(δ,δ′).
• If both α, γ ∈B′, then sin α sin γ > s2
δ′ and ψ(α)ψ(γ) = κD−1
tr
, so (22) and Lemma 4.2(2)
yield
Z
B′ KF (α, γ) dν(γ) ≤κD−1
tr
κin
2
π
Z π
0
sin2 γ e−βτ(1−cos(α−γ)) dγ ≤κD−1
tr
κin Ig(βτ).
Combining both contributions for α ∈B′ (and noting
R π
0 KF (α, γ) dν(γ) ≤e−βτg(δ,δ′) ≤Mub for
α /∈B′) yields M ≤Mub. Since KF is symmetric and Hilbert–Schmidt with real eigenvalues {λj}
satisfying |λj| ≤∥KF ∥2→2 ≤M (Schur’s test) and L ≥4 is even,
Tr(KL
F ) =
∞
X
j=1
λL
j
≤∥KF ∥L−2
2→2 ∥KF ∥2
HS
= ∥KF ∥L−2
2→2
ZZ
KF (α, γ)2 dν(α) dν(γ) ≤ML−1∥KF ∥∞≤ML−1
ub
,
using ∥KF ∥∞≤1. Dividing by the denominator lower bound e−DβτLDZTD
L (βτ, βs) ≥zlb(βτ, D)LD
(Lemmas 4.1 and 4.2(1)) and taking the LD-th root gives (20). For (21), every site lies in B so
every edge has both endpoints in B (sin α sin γ > s2
δ), giving transverse factor κin(βτ; δ)D−1 and
1D symmetric kernel KB(α, γ) := 1B(α)1B(γ)e−βτ Wβτ (α, γ)κin(βτ; δ)D−1 ≤1 with Schur norm
≤κin(βτ; δ)DIg(βτ), yielding (21) identically.
□
5. Constructive Temporal Deconfinement and Semi-Infinite Strips
To convert Theorem 4.3 into an explicit infinite-volume lower bound on ⟨LxLy⟩TD
L , we prove
two short combinatorial lemmas: a non-wrapping vs. wrapping dichotomy on TD
L and exact Peierls
contour counts in D ∈{2, 3}.
Define the growth constants and rooted-contour prefactors
µ2 := 3,
C2 := 1
9;
µ3 := B3 := 99
88 ≈23.092061,
C3 := 93
84 ≈0.177979.
(24)
Lemma 5.1 (Exact Peierls Contour Enumeration in Z2 and Z3). Let D ∈{2, 3} and n ≥2D be
even.
(1) (Connected sets containing a pinned dual (D −1)-cell) The number Nroot
n
(D) of connected
sets γ of n dual (D −1)-cells in (ZD)∗(adjacent via shared dual (D −2)-faces) containing a
fixed dual (D−1)-cell f0 satisfies Nroot
n
(3) ≤C3Bn
3 in D = 3. In D = 2, the number of simple
closed dual polygons of length n containing a fixed dual edge f0 is at most 3n−2 = C2µn
2.


10
LLUÍS ERIKSSON
(2) (Enclosing contours) Let U ⊂ZD be a finite connected set containing 0 whose complement
ZD \ U is connected, and let γ = (∂U)∗be its dual (D −1)-cell boundary. Then n = |γ|
is even with n ≥2D, γ is connected in (ZD)∗, in D = 2 γ is a simple closed dual polygon,
and the total number Nenc
n
(D) of such contours γ of size n enclosing 0 satisfies
Nenc
n
(D) ≤
n −2
2(D −1) CD µn
D.
(25)
Proof. (1) In D = 2, fixing a canonical orientation of the pinned dual edge f0 uniquely determines
the traversal of any simple closed dual polygon containing f0, leaving n−2 intermediate steps before
the n-th step closes back to the initial vertex of f0, with at most 3 non-backtracking directions per
step, giving ≤3n−2 = 1
93n. In D = 3, order the 4 boundary edges of every dual plaquette and the
3 other plaquettes incident to each edge canonically, and traverse any connected set γ of n dual
plaquettes containing f0 by breadth-first search (BFS) from f0 [6]: the root f0 scans 4 × 3 = 12
neighbor slots, whereas every non-root plaquette p ∈γ has all neighbors across its discovery edge
ein(p) already marked visited when p’s parent scanned ein(p), leaving at most 3 × 3 = 9 ordered
child slots. Hence Nroot
n
(3) ≤[zn]
 z(1+t(z))12
where t(z) = P∞
m=1 amzm solves t(z) = z(1+t(z))9
(all am ≥0). Evaluating at its radius of convergence zc = B−1
3
= 88/99 where t(zc) = 1/8 gives
Nroot
n
(3)zn
c ≤zc(1 + 1
8)12 = 88
99 · 912
812 = 93
84 = C3, proving Nroot
n
(3) ≤C3Bn
3 .
(2) Every line parallel to a coordinate axis enters and exits the finite set U an equal number of
times, so |∂U| is even and ≥2D (as |U| ≥1). Connectedness of γ = (∂U)∗when both U and
ZD \ U are connected is standard [4, Lemma 2.1]. In D = 2, no dual vertex v of γ can have
degree 4: if (0, 0), (1, 1) ∈U and (1, 0), (0, 1) ∈U c surround v, a path in U connecting (0, 0) to
(1, 1) closed by the diagonal segment inside [0, 1]2 forms a Jordan curve in R2 separating (1, 0)
from (0, 1), contradicting connectedness of U c; hence every dual vertex of γ has degree 2 and
γ is a simple closed polygon.
Finally, set kmax := max{m ≥0 : mˆe1 ∈U} + 1 ≥1, so the
dual cell f0 = ⟨(kmax −1)ˆe1, kmaxˆe1⟩∗lies in γ. Because U is connected and contains both 0 and
(kmax −1)ˆe1, U meets every (D −1)-dimensional slice {z1 = j} (0 ≤j ≤kmax −1), contributing at
least 2(D −1) transverse boundary edges per slice plus at least 2 faces perpendicular to ˆe1; hence
n = |γ| ≥2(D −1)kmax + 2, i.e. 1 ≤kmax ≤
n−2
2(D−1). Summing over the ≤
n−2
2(D−1) choices of f0
yields (25).
□
Theorem 5.2 (Constructive Temporal Deconfinement and Spontaneous Z2 Symmetry Breaking).
Let D ∈{2, 3}, βτ > 0, βs ≥0, 0 < δ < δ′ < 1, and η ∈(0, 1) satisfy the hypotheses of Theorem 4.3.
Set
q := µD ρ(βτ, βs, D; δ, δ′, η)1/D,
SP (q, D) :=
CD
D −1
q2D (D −1) −(D −2)q2
(1 −q2)2
.
(26)
If q < 1 and
m2
∗:= δ2 −(1 + δ2)

2ρsite(βτ, βs, D; δ) + 2SP (q, D)

> 0,
(27)
then:
(1) (Uniform long-range Polyakov order and στ = 0) For every x, y ∈ZD,
lim inf
L→∞

LxLy

TD
L ; βτ,βs ≥m2
∗> 0,
(28)
and hence στ(βτ, βs) = 0.
(2) (Diverging Polyakov susceptibility and spontaneous Z2 symmetry breaking) The finite-
volume susceptibility satisfies lim infL→∞L−2D P
x,y∈TD
L ⟨LxLy⟩TD
L ; βτ,βs ≥m2
∗> 0, and
there exist two distinct translation-invariant extremal infinite-volume Gibbs states µ+, µ−
at (βτ, βs) with µ+(L0) = −µ−(L0) ≥m∗> 0.


SIMULTANEOUS DECONFINEMENT AND SPATIAL CONFINEMENT IN SU(2) LATTICE YM
11
Proof. Fix x, y ∈ZD and let L > 4 max(∥x∥∞, ∥y∥∞) be even. On TD
L , define the opposite-cap
event Eopp
xy
:= {x ∈G+
x , y ∈G−
y } ∪{x ∈G−
x , y ∈G+
y } and the full bad-pair event Exy := {x ∈
Bx} ∪{y ∈By} ∪Eopp
xy . Pointwise on ΩL, LxLy ≥δ21Ecxy −1Exy = δ2 −(1 + δ2)1Exy, so by
translation invariance,
⟨LxLy⟩TD
L ≥δ2 −(1 + δ2)

2PTD
L (0 ∈B0) + PTD
L (Eopp
xy )

.
(29)
By Theorem 3.3 and Theorem 4.3, PTD
L (0 ∈B0) ≤ρsite,L →ρsite.
Now suppose Eopp
xy
occurs (so x and y lie in opposite caps G+ and G−). Call an edge e ∈E(TD
L )
good if e /∈Fe and bad if e ∈Fe, and let B := {e ∈E(TD
L ) : e ∈Fe}. Let Sx be the connected
component of x in the subgraph of good edges. Because every good edge preserves the cap sign,
every site in Sx shares the cap sign of x, so y /∈Sx and ∂Sx ⊆B.
Let Cy be the connected
component of y in TD
L \ Sx and set U := TD
L \ Cy. Then x ∈U, y ∈U c = Cy, both U and U c are
connected subsets of TD
L , and ∂U ⊆∂Sx ⊆B. Note that the resulting bad-edge separation ∂U ⊆B
holds identically whether (x, y) ∈G+ × G−or (x, y) ∈G−× G+. We split into two exhaustive
cases:
Case A (Non-wrapping): min(diam∞(U), diam∞(U c)) < L/2. For any site z ∈TD
L , let E(z)
denote the event that there exists a connected non-wrapping enclosing contour γ ⊆B∗around z
inside the contractible open box z + (−L/2, L/2)D ⊂TD
L (isometric to (−L/2, L/2)D ⊂ZD). If
diam∞(U) < L/2, then U lies inside an (L/2)D cube strictly within x + (−L/2, L/2)D, leaving
the entire connected complement U c (which contains the full boundary of the box) in the exterior;
hence the lifted set eU ⊂ZD has connected complement ZD \ eU (with no bounded pockets) and
γ = (∂U)∗witnesses E(x). Symmetrically, if diam∞(U c) < L/2, then γ = (∂U)∗witnesses E(y).
For any fixed contour γ = FD
µ=1 γµ of even size n ≥2D, picking the coordinate µ∗with |γµ∗| ≥n/D
and applying Theorem 3.3 and Theorem 4.3 gives
PTD
L (γ ⊆B∗) ≤PTD
L (F(γµ∗)) ≤ρ
|γµ∗|
L
≤ρn/D
L
.
(30)
Summing (30) over even n = 2k ≥2D via Lemma 5.1(2) (with qL := µDρ1/D
L
< 1 for all suﬀiciently
large L, using P∞
k=D(k −1)rk = rD((D −1) −(D −2)r)/(1 −r)2 for r = q2
L < 1) yields
PTD
L (E(x)) + PTD
L (E(y)) = 2PTD
L (E(0)) ≤2
∞
X
k=D
2k −2
2(D −1) CD q2k
L = 2SP (qL, D)
L→∞
−−−−→2SP (q, D).
(31)
Case B (Wrapping): diam∞(U) ≥L/2 and diam∞(U c) ≥L/2 (taking L ≥8 even). Let γ1 be
any connected component of (∂U)∗on the dual torus (TD
L )∗. We claim diam∞(γ1) ≥L/2. Suppose
for contradiction that diam∞(γ1) < L/2; then γ1 lies strictly inside a contractible box Q ⊂TD
L of
side L−2. Because every dual (D−2)-cell is incident to an even number (0, 2, 4) of dual (D−1)-cells
in ∂U, and any two (D −1)-cells sharing a (D −2)-cell lie in the same connected component, γ1
is itself a closed mod-2 (D −1)-cocycle in Q. Thus (∂V )∗= γ1 for a unique nonempty set V ⊂Q
with diam∞(V ) < L/2. Since every primal edge of ∂V (dual to γ1 ⊆(∂U)∗) has one endpoint in U
and one in U c, no path staying inside U (or inside U c) can cross ∂V . Connectedness of U and U c
therefore forces U ⊆V or U ⊆TD
L \ V , and U c ⊆V or U c ⊆TD
L \ V . Since V, TD
L \ V are nonempty
and U ⊔U c = TD
L , one of U, U c must equal V , contradicting min(diam∞(U), diam∞(U c)) ≥L/2.
Hence in Case B there exists a connected closed mod-2 cocycle γ1 ⊆B∗of size n = |γ1| ≥
diam∞(γ1) ≥L/2. In D = 2, every vertex of γ1 has even degree 2 or 4, so γ1 is a connected
Eulerian subgraph of (T2
L)∗admitting a closed trail of length n starting along a fixed root edge f0
with at most 3 non-backtracking outgoing choices at each of the remaining n −1 steps, giving at
most 3n−1 = 1
3µn
2 such sets containing f0. In D = 3, the 9-slot BFS bound of Lemma 5.1(1) gives
at most C3µn
3 connected plaquette sets of size n containing a fixed root plaquette f0. By union


12
LLUÍS ERIKSSON
bound over all DLD root cells on (TD
L )∗and (30), for all suﬀiciently large even L,
PTD
L (Case B) ≤DLD
∞
X
n=⌈L/2⌉
max(1/3, C3) qn
L = DLD max(1/3, C3) q⌈L/2⌉
L
1 −qL
L→∞
−−−−→0.
Since PTD
L (Eopp
xy ) ≤PTD
L (E(x)) + PTD
L (E(y)) + PTD
L (Case B), combining (29) and (31) proves (28)
and στ(βτ, βs) = 0.
(2) Because the lower bound in (29) is uniform over all x, y ∈TD
L , averaging over x, y ∈TD
L gives
1
L2D
X
x,y∈TD
L
⟨LxLy⟩TD
L ≥δ2 −(1 + δ2)
 2ρsite,L + 2SP (qL, D) + PTD
L (Case B)

L→∞
−−−−→m2
∗> 0.
By compactness of SU(2)ZD∪E(ZD), the periodic-torus measures µTD
L ; βτ,βs admit a translation-
invariant infinite-volume weak-limit Gibbs state µ satisfying µ(LxLy) ≥m2
∗for all x, y ∈ZD.
For cubes BN = {0, . . . , N −1}D, the spatial average ¯LN := |BN|−1 P
x∈BN Lx obeys µ(¯L2
N) ≥
m2
∗.
By the ergodic decomposition of translation-invariant Gibbs states [8, Theorem 14.17],
R
(ν(L0))2 dρµ(ν) = limN→∞µ(¯L2
N) ≥m2
∗> 0, where ρµ is supported on extremal translation-
invariant Gibbs states. Hence there exists an extremal translation-invariant Gibbs state µ+ with
µ+(L0) ≥m∗> 0, and its Z2 center-flipped image µ−satisfies µ−(L0) = −µ+(L0) ≤−m∗< 0.
□
Proposition 5.3 (Monotonicity Upgrade to Semi-Infinite Strips). Suppose (βτ,0, βs,0) satisfies
Theorem 5.2 with parameters (δ, δ′, η) and additionally
βτ,0 ≥
2
(1 −η)2(1 −(δ′)2)
and
βτ,0 ≥
3
2 g(δ, δ′).
(32)
Then Theorem 5.2 holds with at least the same lower bound m2
∗> 0 at every point (βτ, βs) in the
semi-infinite quarter-strip [βτ,0, ∞) × [0, βs,0].
Proof. With c = 2Dβ, rewrite ρ(β, βs) = e(D
2)βs c3/2Mub(β)
c3/2zlb(β,D) and ρsite(β, βs) = e(D
2)βs c3/2κin(β;δ)DIg(β)
c3/2zlb(β,D)
.
First, for all c > 0,
d
dc
 c3/2zlb(β, D)

=
r
2
π
3
4c2 + 2
√
2
π
e−c

c1/2 + 1
2c−1/2 + 1
2c−3/2

> 0,
so the denominator c3/2zlb(β, D) is strictly increasing on [βτ,0, ∞).
Second, β κtr(β; δ′, η) =
max
 1
2ηs2
δ′ , βe−1
2 (1−η)2s2
δ′β
is non-increasing for β ≥
2
(1−η)2s2
δ′ (where
d
dβ(βe−aβ) = (1−aβ)e−aβ ≤0
for aβ
≥
1);
hence β3/2κD−1
tr
κinIg
∝
(βκtr)D−1β−(D−1)(1 +
1
4β) is strictly decreasing on
[βτ,0, ∞) for all D ≥2.
Third, β3/2e−βg(δ,δ′) is strictly decreasing for β
≥
3
2g(δ,δ′), and
β3/2κin(β; δ)DIg(β) ∝β−(D−1)(1 +
1
4β) is strictly decreasing for all β > 0.
Finally, e(D
2)βs is
non-decreasing in βs.
Thus both ρ(βτ, βs) and ρsite(βτ, βs) are non-increasing in βτ and non-
decreasing in βs on [βτ,0, ∞) × [0, βs,0], preserving q < 1 and m2
∗> 0.
□
6. Simultaneous Uniform-in-βτ Spatial Confinement on TD
L
We now prove strict spatial confinement (σs > 0) on the exact same periodic tori TD
L (L →∞)
uniformly across all βτ ∈[0, ∞), following the Z2 sign-splitting and five-line Ginibre domination
method [9, 6].
Theorem 6.1 (All-βτ Spatial Area Law on TD
L ). Let D ∈{2, 3}, βs > 0, and βτ ∈[0, ∞) be
arbitrary. Then on the sequence of even periodic tori TD
L (L →∞):


SIMULTANEOUS DECONFINEMENT AND SPATIAL CONFINEMENT IN SU(2) LATTICE YM
13
(1) ((2 + 1)D, all βs > 0) For every βs > 0 and every βτ ∈[0, ∞),
σs(βτ, βs) ≥−ln tanh(βs) > 0.
(33)
(2) ((3 + 1)D, B3 tanh βs < 1) Whenever 0 < βs < artanh(88/99) ≈0.043332, for every
βτ ∈[0, ∞),
σs(βτ, βs) ≥−ln
 B3 tanh(βs)

> 0.
(34)
Proof. Write each spatial link as Ue = σe eUe with independent uniform σe ∈{±1} and Haar-
distributed eUe ∈SU(2). Because Tr(Px(σe eUe)P †
y(σe eUe)†) = Tr(Px eUeP †
y eU †
e) is independent of σ,
while 1
2 Tr(Up) = σ∂p· 1
2 Tr(eUp) and 1
2 Tr Ws(CR,S) = σCR,S · 1
2 Tr f
Ws(CR,S) with | 1
2 Tr f
Ws(CR,S)| ≤1,
conditioning on (P, eU) first and integrating over σ ∈{±1}E(TD
L ) gives


 1
2 Tr Ws(CR,S)

TD
L ; βτ,βs
 ≤
sup
|Jp|≤βs


σCR,S

TD
L ; Z2, {Jp}
,
(35)
where Jp(eU) := βs 1
2 Tr(eUp) ∈[−βs, βs] and eβτSτ(P,eU)ZZ2,TD
L (J(eU)) > 0.
By Ginibre’s signed-
coupling domination [9, 6]: changing variables (τ, σ) 7→(τ, η) with ηe := τeσe ∈{±1} in
Z(βs)Z(J)
 ⟨τCR,S⟩βs ± ⟨σCR,S⟩J

=
X
η
(1 ± ηCR,S)
X
τ
τCR,S exp
 X
p
(βs + Jpη∂p)τ∂p

≥0
(since βs + Jpη∂p ≥βs −|Jp| ≥0 and P
τ τB ≥0) yields |⟨σCR,S⟩TD
L ;Z2,J| ≤⟨τCR,S⟩TD
L ;Z2,βs uniformly
for all |Jp| ≤βs.
Set x := tanh(βs) ∈(0, 1) and expand Q
p∈P(TD
L )(1 + xτ∂p) for L > 2 max(R, S).
• In D = 2, the only closed mod-2 plaquette sets on T2
L are ∅and P(T2
L) (size L2), while the
only sets with boundary CR,S are int(CR,S) (size RS) and its complement (size L2 −RS).
Thus ⟨τCR,S⟩T2
L;Z2,βs = xRS+xL2−RS
1+xL2
→xRS as L →∞, proving (33).
• In D = 3, every term in ⟨τCR,S⟩T3
L;Z2,βs = (P
∂S=CR,S x|S|)/(P
∂S=∅x|S|) is strictly posi-
tive. Decomposing S = S0 ⊔S1 into the union S0 of edge-connected components touching
CR,S and the disjoint closed remainder S1, dropping disjointness cancels the denominator
identically: ⟨τCR,S⟩T3
L;Z2,βs ≤P
S0 x|S0|. Projecting S0 onto the (x1, x2) torus T2
L produces
a 2-chain with boundary CR,S, which must cover either int(CR,S) or T2
L \ int(CR,S), so
|S0| ≥min(RS, L2 −RS) = RS for all L > 2 max(R, S).
By the 9-slot BFS count of
Lemma 5.1(1) (which applies identically to primal plaquettes on T3
L via the self-duality
(T3
L)∗∼= T3
L, with 4 choices for the first plaquette containing a pinned edge e0 ∈CR,S,
giving ≤4C3Bm
3 components of size m), setting θ := B3x < 1 and picking any θ1 ∈(θ, 1)
gives
⟨τCR,S⟩T3
L;Z2,βs ≤
 θ
θ1
RS 
1 + 4C3θ1
1 −θ1
2(R+S)
.
Taking −1
RS ln(·), letting L →∞, R, S →∞, and θ1 →1−proves (34).
□
7. Certified Coexistence Points, Semi-Infinite Strips, and Zero-Axiom Lean 4
Verification
Combining Theorems 5.2 and 6.1 with Proposition 5.3 produces our main constructive co-
existence theorem, whose numerical bounds are rigorously certified at 120-digit precision in
src/python/certify_coexistence.py (mpmath.iv, zero black-box special functions, zero quad-
rature, exact algebraic gap (15), dependency-free tanh βs
=
1 −2/(e2βs + 1), and direct
outward integer extraction via mp.floor/mp.ceil with zero 64-bit floating-point intermedi-
ate rounding) and mechanically audited in standalone zero-import, zero-axiom Lean 4.36.0
(src/lean/CoexistenceCerts.lean).


14
LLUÍS ERIKSSON
Theorem 7.1 (Constructive Coexistence Certificates and Semi-Infinite Strips). For Nτ = 1
anisotropic SU(2) Wilson lattice Yang–Mills theory on even periodic tori TD
L (L →∞), every one
of the 24 parameter points listed in Table 1 satisfies simultaneously:
(1) temporal deconfinement (στ(βτ, βs) = 0), Polyakov long-range order lim infL→∞⟨LxLy⟩TD
L ≥
m2
∗> 0, and spontaneous Z2 center symmetry breaking with |µ±(L0)| ≥m∗> 0;
(2) strict spatial confinement σs(βτ, βs) ≥σs,∗> 0; and
(3) the monotonicity conditions (32), thereby certifying simultaneous temporal deconfinement
(στ = 0, |µ±(L0)| ≥m∗) and spatial confinement (σs > 0) across the entire semi-infinite
quarter-strip [βτ, ∞) × (0, βs].
In particular, simultaneous temporal deconfinement and spatial confinement hold throughout
 [ 450, ∞) × (0, 0.30 ]

∪
 [ 500, ∞) × (0, 0.50 ]

in (2 + 1)D (D = 2),
[ 800, ∞) × (0, 0.04 ]
in (3 + 1)D (D = 3).
(a) Certified Coexistence Strips
500
1000
1500
2000
2500
3000
0.01
0.04
0.10
0.30
0.50
(2 + 1)D strip
(12 certs)
(3 + 1)D strip
(12 certs)
Temporal coupling βτ
Spatial coupling βs (log)
(b) Spontaneous Z2 Magnetization m∗
500
1000
1500
2000
2500
3000
0.0
0.2
0.4
0.6
0.75
(2 + 1)D, βs = 0.05
(2 + 1)D, βs = 0.50
(3 + 1)D, βs = 0.01
(3 + 1)D, βs = 0.04
Temporal coupling βτ
Certified magnetization m∗
Figure 1. Constructive phase coexistence in (2 + 1)D and (3 + 1)D Nτ = 1
anisotropic SU(2) lattice Yang–Mills theory on periodic tori TD
L . (a) Certified semi-
infinite coexistence strips [βτ,0, ∞)×(0, βs,0] and the 24 certified points from Table 1.
(b) Certified spontaneous Z2 Polyakov magnetization lower bounds m∗> 0 versus
βτ (piecewise-linear segments connecting the discrete certified points from Table 1)
for representative βs slices whose uniform-in-βτ spatial string-tension lower bounds
are σs ≥2.996 (βs = 0.05) and σs ≥0.771 (βs = 0.50) in (2 + 1)D, and σs ≥1.465
(βs = 0.01) and σs ≥0.0799 (βs = 0.04) in (3 + 1)D.
Remark 7.2 (Scope of Mechanical Verification in Zero-Axiom Lean 4.36.0). The standalone zero-
import file src/lean/CoexistenceCerts.lean compiles under lean -DwarningAsError=true
with exit code 0 and #print axioms confirms that all five theorems depend on zero axioms (not
even propext, Quot.sound, or Classical.choice):
• denominator_sqrt_bound: exact N-form of 2 −t ≥2(1 −t/2)2 on [0, 1] (Lemma 4.2(1));
• gaussian_jacobian_bound:
exact N-form of (1 + u2)2(1 −u2) ≥1 for u2 ≤1/2
(Lemma 4.2(2));
• bfs_3d_constants_certified: exact rational brackets 23.092 < B3 = 99/88 < 23.093 and
0.1779 < C3 = 93/84 < 0.1780;
• total_coexistence_certificates and all_24_coexistence_certificates_verified:
exact cross-multiplied integer verification for all 24 records in Table 1 of qub < 1, the
closed-form Peierls sum SP (qub, D) ≤SP,ub, the union bound 2ρsite,ub + 2SP,ub ≤Pbad,ub,
the long-range order bound δ2 −(1 + δ2)Pbad,ub ≥m2
∗> 0, outward square-root rounding
m2
∗≥(m∗,lb)2 > 0, and strict spatial confinement σs,∗> 0.


SIMULTANEOUS DECONFINEMENT AND SPATIAL CONFINEMENT IN SU(2) LATTICE YM
15
Table 1. All 24 rigorously certified coexistence points (12 in (2 + 1)D, 12 in
(3 + 1)D) from 120-digit mpmath.iv interval arithmetic and zero-axiom Lean 4.36.0
(CoexistenceCerts.lean).
All lower bounds (m2
∗, m∗, σs,∗) are rounded strictly
downward and all upper bounds (qub, Pbad,ub) strictly upward at scale 106. Every
row additionally satisfies (32), certifying the entire semi-infinite strip [βτ, ∞)×(0, βs].
Dim
βτ
βs
(δ, δ′, η)
qub
Pbad,ub
m2
∗(LB)
m∗(LB)
σs,∗(LB)
Strip
(2 + 1)D
450
0.05
(0.40, 0.65, 0.78)
0.571367
0.078721
0.068683
0.262074
2.996565
✓
(2 + 1)D
450
0.15
(0.35, 0.60, 0.78)
0.550315
0.068787
0.045286
0.212805
1.904580
✓
(2 + 1)D
450
0.30
(0.35, 0.60, 0.78)
0.593176
0.096688
0.013967
0.118182
1.233358
✓
(2 + 1)D
500
0.05
(0.40, 0.65, 0.78)
0.540004
0.061516
0.088641
0.297726
2.996565
✓
(2 + 1)D
500
0.30
(0.35, 0.60, 0.80)
0.546754
0.068480
0.045631
0.213614
1.233358
✓
(2 + 1)D
500
0.50
(0.30, 0.55, 0.80)
0.559713
0.078132
0.004836
0.069541
0.771936
✓
(2 + 1)D
800
0.05
(0.55, 0.75, 0.80)
0.555982
0.066107
0.216395
0.465182
2.996565
✓
(2 + 1)D
800
0.30
(0.50, 0.70, 0.82)
0.533846
0.059317
0.175853
0.419348
1.233358
✓
(2 + 1)D
800
0.50
(0.50, 0.70, 0.82)
0.589991
0.092685
0.134143
0.366255
0.771936
✓
(2 + 1)D
1500
0.15
(0.65, 0.80, 0.84)
0.506173
0.044956
0.358550
0.598790
1.904580
✓
(2 + 1)D
2000
0.05
(0.75, 0.85, 0.84)
0.540932
0.059999
0.468751
0.684653
2.996565
✓
(2 + 1)D
2000
0.50
(0.70, 0.80, 0.84)
0.523444
0.057013
0.405050
0.636435
0.771936
✓
(3 + 1)D
800
0.01
(0.25, 0.50, 0.84)
0.626544
0.046919
0.012648
0.112463
1.465714
✓
(3 + 1)D
800
0.02
(0.25, 0.50, 0.84)
0.632841
0.050893
0.008426
0.091793
0.772667
✓
(3 + 1)D
800
0.03
(0.25, 0.50, 0.84)
0.639202
0.055248
0.003798
0.061627
0.367368
✓
(3 + 1)D
800
0.04
(0.20, 0.45, 0.84)
0.609812
0.037785
0.000703
0.026514
0.079920
✓
(3 + 1)D
1000
0.01
(0.40, 0.60, 0.84)
0.645788
0.060145
0.090231
0.300384
1.465714
✓
(3 + 1)D
1000
0.04
(0.40, 0.60, 0.84)
0.665455
0.077540
0.070053
0.264675
0.079920
✓
(3 + 1)D
1200
0.02
(0.45, 0.65, 0.84)
0.626224
0.046721
0.146317
0.382514
0.772667
✓
(3 + 1)D
1200
0.04
(0.45, 0.65, 0.84)
0.638874
0.055012
0.136348
0.369253
0.079920
✓
(3 + 1)D
1500
0.01
(0.55, 0.70, 0.86)
0.605556
0.035750
0.255935
0.505900
1.465714
✓
(3 + 1)D
1500
0.04
(0.55, 0.70, 0.86)
0.623998
0.045397
0.243370
0.493325
0.079920
✓
(3 + 1)D
2000
0.04
(0.60, 0.75, 0.86)
0.590546
0.029400
0.320015
0.565698
0.079920
✓
(3 + 1)D
3000
0.04
(0.70, 0.80, 0.88)
0.539397
0.014909
0.467785
0.683948
0.079920
✓
Transcendental bounds (exp, ln, √·, π, tanh) and the monotonicity checks (32) are verified in-
dependently at 120-digit outward-rounded interval precision in certify_coexistence.py and
cross-checked against 40-digit quadrature, Euler-angle integration, and Table 1 consistency in
test_coexistence.py (5/5 tests passing).
8. Discussion and Limitations
Our results demonstrate that the coexistence of temporal deconfinement (στ = 0, spontaneous
Z2 symmetry breaking) and spatial confinement (σs > 0) in (2 + 1)D and (3 + 1)D lattice Yang–
Mills theory admits an entirely elementary, non-asymptotic, cluster-expansion-free proof yielding
explicit semi-infinite certified strips on periodic tori TD
L . Several natural extensions remain open:
(1) Larger Nτ ≥2 and SU(N) (N ≥3): Extending the two-zone HCIZ transfer-kernel bound to
Nτ ≥2 requires controlling the Nτ-link convolution kernel along the temporal circle, while
extending to SU(3) requires replacing the 1-angle SU(2) HCIZ formula (5) by the 2-angle
Weyl-denominator SU(3) HCIZ determinant [11, 12] and replacing Ginibre domination in
D = 3 by the Z3-graded edge-touching Kotecký–Preiss expansion [6].
(2) Tighter βτ thresholds and larger βs in (3 + 1)D: In (3 + 1)D, our BFS spatial-confinement
threshold βs < artanh(88/99) ≈0.043332 can be enlarged toward the 3D Z2 gauge critical
coupling Kc ≈0.7614 by incorporating multi-plaquette Peierls or Kramers–Wannier dual
3D Ising estimates, while our βτ ≥800 threshold reflects the ρ1/3 directional Hölder loss
across the 3 spatial axes and could be sharpened via anisotropic contour counting.


16
LLUÍS ERIKSSON
(3) Continuum scaling limit: Like all fixed-Nτ lattice coexistence theorems, the present bounds
hold at fixed lattice temporal extent Nτ = 1 in the strongly anisotropic regime βτ ≫1 ≫βs;
establishing quantitative coexistence along lines of constant physical temperature T/Tc > 1
as Nτ →∞remains an outstanding open problem of constructive quantum field theory.
References
1. Marek Biskup, Reflection positivity and phase transitions in lattice spin models, Methods of Contemporary
Mathematical Statistical Physics, Lecture Notes in Mathematics, vol. 1970, Springer, 2009, pp. 1–86.
2. Christian Borgs, Translation symmetry breaking in four-dimensional lattice gauge theories, Communications in
Mathematical Physics 96 (1984), no. 2, 251–284.
3. Christian Borgs and Erhard Seiler, Lattice Yang–Mills theory at nonzero temperature and the confinement problem,
Communications in Mathematical Physics 91 (1983), no. 3, 329–380.
4. Jean-Dominique Deuschel and Agoston Pisztora, Surface order large deviations for high-density percolation, Prob-
ability Theory and Related Fields 104 (1996), no. 4, 467–482.
5. Lluís Eriksson, Constructive finite-temperature deconfinement and Polyakov-loop correlation bounds in lattice
Yang–Mills theory, AIRR Preprint ARR-2026-5VB0J0CEGG8RE990, 2026.
6.
, Constructive spatial string-tension lower bounds in finite-temperature SU(n) lattice Yang–Mills theory
across all temporal couplings, AIRR Preprint ARR-2026-16A2T750539E8SKH, 2026.
7. Jürg Fröhlich, Robert Israel, Elliott H. Lieb, and Barry Simon, Phase transitions and reflection positivity. I.
General theory and long range order, Communications in Mathematical Physics 62 (1978), no. 1, 1–34.
8. Hans-Otto Georgii, Gibbs measures and phase transitions, 2nd ed., de Gruyter, Berlin, 2011.
9. Jean Ginibre, General formulation of Griﬀiths’ inequalities, Communications in Mathematical Physics 16 (1970),
no. 4, 310–328.
10. Robert B. Griﬀiths, Correlations in Ising ferromagnets. I, Journal of Mathematical Physics 8 (1967), no. 3,
478–483.
11. Harish-Chandra, Differential operators on a semisimple Lie algebra, American Journal of Mathematics 79 (1957),
no. 1, 87–120.
12. Claude Itzykson and Jean-Bernard Zuber, The planar approximation. II, Journal of Mathematical Physics 21
(1980), no. 3, 411–421.
13. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
14. Benjamin Svetitsky and Laurence G. Yaffe, Critical behavior at finite-temperature confinement transitions, Nuclear
Physics B 210 (1982), no. 4, 423–447.
15. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
URL: https://airr.science/papers/ARR-2026-0T8P9VVFY69KYSKD/
