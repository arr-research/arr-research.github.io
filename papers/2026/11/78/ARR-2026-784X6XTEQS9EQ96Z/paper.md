# Exact All-Coupling Variational Free-Energy Enclosures, (d-1)-Ladder Holder Upper Bounds, Axial-Gauge Gibbs-Bogoliubov Lower Bounds, and Plaquette Brackets in d-Dimensional Lattice Yang-Mills Theory

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-784X6XTEQS9EQ96Z` (v1)  
**Canonical PDF SHA-256:** `9405fb5a5ad5c5801469601f447d42e4da3c0fe7cefe18a40497873591e2e652`

---

AIRR.SCIENCE · ARR-2026-784X6XTEQS9EQ96Z v1 [Mathematical Physics] 29 Nov 2026
EXACT ALL-COUPLING VARIATIONAL FREE-ENERGY ENCLOSURES,
(D −1)-LADDER HÖLDER UPPER BOUNDS, AXIAL-GAUGE
GIBBS–BOGOLIUBOV LOWER BOUNDS, AND PLAQUETTE BRACKETS IN
D-DIMENSIONAL LATTICE YANG–MILLS THEORY
LLUIS ERIKSSON
Abstract. We establish exact, non-perturbative, all-coupling (∀β > 0) two-sided enclosures on the
free energy per plaquette fΛL(G, β) := |P(ΛL)|−1 ln ZΛL(G, β) and average plaquette expectation
PΛL(G, β) = f ′
ΛL(G, β) of pure d-dimensional G ∈{SU(N), U(N)} Wilson lattice Yang–Mills theory
on finite boxes ΛL = {0, . . . , L}d ⊂Zd (d ≥2, N ≥2) with free boundary conditions, expressed
solely in terms of the exact single-plaquette integral Z1p(G, α):
(1) Exact (d−1)-ladder independence, finite-L Jensen lower bound, and multi-ladder Hölder upper
bound: Partitioning all
(d
2
)
plaquette orientations into d −1 axial-gauge-independent ladders
Ak := ∪k
i=1 Pi,k+1 (1 ≤k ≤d −1, ∑d−1
k=1 k =
(d
2
)
) yields, at every finite L ≥1 and every
β > 0,
2
d ln Z1p(G, β) ≤fΛL(G, β) ≤
inf
α1,...,αd−1>0
∑αk=1
1
(d
2
)
d−1
∑
k=1
k αk ln Z1p
(
G, β
αk
)
≤
1
d −1 ln Z1p
(
G, (d −1)β
)
,
improving naive
(d
2
)
-orientation Hölder by a factor of d/2 and collapsing identically to
fΛL(G, β) = ln Z1p(G, β) at d = 2.
(2) Axial-gauge Gibbs–Bogoliubov lower bound matching exact one-loop asymptotics:
Fixing
Ux,d ≡IN and applying Schur’s lemma to an i.i.d. link trial measure dνh ∝eh Re Tr UdU
yields, for every h ≥0, f axGB
d
(G, β; h) = β( 2
du2
1 + d−2
d u4
1) −2
d(Nhu1 −ln Z1p(G, Nh)), which
as β →∞reproduces both the exact leading slope β and the exact one-loop logarithmic
coeﬀicient −dim G
d
ln β (strictly improving un-gauge-fixed mean field’s −dim G
d−1 ln β).
(3) All-coupling convexity plaquette brackets and endpointwise SU(N) > U(N) domination: Strict
convexity of β 7→fΛL(G, β) turns every triple 0 < β1 < β < β2 into a rigorous all-coupling
asymptotic plaquette enclosure [lim infL→∞PΛL(G, β), lim supL→∞PΛL(G, β)] ⊆[P lo
d , P hi
d ]
without assuming existence of the thermodynamic limit (with a corresponding finite-L bracket
via (7)).
Twenty-one 120-digit zero-quadrature Python interval certificates (d ∈{3, 4, 5},
G ∈{SU(2), SU(3), SU(4), U(3), U(4)}, β ∈[1, 12]) and a standalone zero-import, zero-axiom
Lean 4.36.0 kernel verify all algebraic identities, outward-rounded integer-scaled bounds, and
strict endpointwise SU(N) > U(N) domination.
1. Introduction and Honest Scope
Non-perturbative bounds on the free-energy density fd(G, β) and average plaquette expecta-
tion Pd(G, β) = ⟨1
N Re Tr Up⟩of d-dimensional Wilson lattice Yang–Mills theory [11] serve as ex-
act anchors connecting strong-coupling expansions, mean-field approximations, and weak-coupling
perturbation theory [9, 7, 8, 1, 2, 10].
Unlike cluster expansions—which are confined to small
β—variational Gibbs–Bogoliubov and Hölder–decimation inequalities hold unconditionally for all
couplings β ∈(0, ∞), spanning strong coupling, the crossover region, and the deep weak-coupling
regime β →∞.
Date: November 29, 2026.
Independent Researcher, Östersund, Sweden | editor@airr.science | CC-BY-4.0 / MIT | ARR-2026-784X6XTEQS9EQ96Z


2
LLUIS ERIKSSON
In this twelfth installment of our constructive lattice Yang–Mills series (following Papers VII, X,
and XI [3, 5, 4]), we combine an exact (d−1)-ladder axial-gauge decomposition of the d-dimensional
plaquette set P(ΛL) with Schur-lemma axial-gauge Gibbs–Bogoliubov bounds and finite-volume
convexity to establish sharp, completely self-contained, all-coupling two-sided enclosures on both
fΛL(G, β) and PΛL(G, β) across all d ≥2 and G ∈{SU(N), U(N)}, certified at 120-digit precision
with zero numerical quadrature and backed by a zero-axiom Lean 4.36.0 kernel.
Remark 1.1 (Honest Scope and Non-Claims). All theorems apply to pure d-dimensional G ∈
{SU(N), U(N)} (N
≥2, d ≥2) Wilson lattice Yang–Mills theory on finite boxes ΛL =
{0, . . . , L}d ⊂Zd with free boundary conditions at fixed lattice spacing a = 1, for all cou-
plings β ∈(0, ∞).
All asymptotic (L →∞) bounds are stated directly for lim infL→∞and
lim supL→∞without assuming unproved existence of the thermodynamic limit. This paper does
not prove existence of the 4D continuum limit, does not establish a 4D continuum mass gap,
and does not claim any resolution of the Clay Millennium Yang–Mills Existence and Mass Gap
Problem.
2. Exact (d −1)-Ladder Decomposition, Jensen Lower Bound, and Multi-Ladder
Hölder Upper Bound
Fix d ≥2, L ≥1, G ∈{SU(N), U(N)} (N ≥2), and β > 0. On the d-dimensional box ΛL :=
{0, . . . , L}d ⊂Zd with free boundary conditions, each plaquette orientation (µ, ν) (1 ≤µ < ν ≤d)
contains exactly |Pµν(ΛL)| = L2(L + 1)d−2 plaquettes, so |P(ΛL)| =
(d
2
)
L2(L + 1)d−2, while the
total link count is |E(ΛL)| = d L(L + 1)d−1. The Wilson partition function and free energy per
plaquette are
ZΛL(G, β) :=
∫
GE(ΛL) exp

β
∑
p∈P(ΛL)
1
N Re Tr Up


∏
b∈E(ΛL)
dUb,
fΛL(G, β) :=
1
|P(ΛL)| ln ZΛL(G, β).
(1)
Let Z1p(G, α) :=
∫
G exp
( α
N Re Tr U
)
dU denote the exact single-plaquette integral (α > 0), which
evaluates with zero quadrature via the Toeplitz–Bessel determinant [6, 3]:
Z1p(U(N), α) =
det
1≤j,l≤N Ij−l
( α
N
)
,
Z1p(SU(N), α) =
∑
q∈Z
det
1≤j,l≤N Ij−l+q
( α
N
)
,
(2)
with the exact SU(2) closed form Z1p(SU(2), α) = 2I1(α)/α and strict winding-sector domination
Z1p(SU(N), α) > Z1p(U(N), α) for all N ≥2 and α > 0 [3, 5].
For each k ∈{1, . . . , d −1}, define the k-orientation axial ladder
Ak :=
k∪
i=1
Pi,k+1(ΛL),
|Ak| = k L2(L + 1)d−2,
P(ΛL) =
d−1
⊔
k=1
Ak
(3)
(since ∑d−1
k=1 k =
(d
2
)
, certified in Lean 4 by two_mul_triSum).
Lemma 2.1 (Exact Simultaneous Haar Independence of Every Axial Ladder Ak). Fix any k ∈
{1, . . . , d −1} and α > 0.
Under normalized Haar measure ∏
b∈E(ΛL) dUb on GE(ΛL), the |Ak|
plaquette holonomies {Up : p ∈Ak} are mutually independent Haar-distributed G-valued random
variables, and are jointly independent of all links with both endpoints in the bottom slice {xk+1 = 0}
and of all links parallel to directions µ > k + 1. In particular,
∫
GE(ΛL) exp

α
∑
p∈Ak
1
N Re Tr Up

∏
b
dUb =
(
Z1p(G, α)
)k L2(L+1)d−2
.
(4)


EXACT ALL-COUPLING VARIATIONAL FREE-ENERGY ENCLOSURES
3
Proof. The links of ΛL parallel to direction k + 1 form a disjoint union of (L + 1)d−1 vertical line
trees (containing no cycles). Performing the unique gauge transformation g anchored at g(x′,0) = IN
on the bottom slice {xk+1 = 0} that sets the gauge-transformed vertical links to IN (leaving all
links with both endpoints in {xk+1 = 0} untouched) preserves the normalized product Haar measure
identically (by left/right Haar invariance). In these axial-gauge variables, each p = ((x′, t); i, k+1) ∈
Ak (1 ≤i ≤k, 0 ≤t ≤L −1, where x′ ∈{0, . . . , L}d−1 omits coordinate k + 1) takes the form
˜Up = ˜U(x′,t),i ˜U †
(x′,t+1),i. For each transverse edge (x′, i) independently, holding the bottom-slice
link U(x′,0),i fixed, the recursive map ( ˜U(x′,1),i, . . . , ˜U(x′,L),i) 7→(V(x′,0),i, . . . , V(x′,L−1),i) given by
V(x′,t),i := ˜U(x′,t),i ˜U †
(x′,t+1),i is a Haar-measure-preserving diffeomorphism of GL onto GL. Hence
{V(x′,t),i} are i.i.d. Haar on G and independent of the vertical links (hence of g), of all bottom-slice
links, and of all links in directions µ > k+1. Because each original un-gauge-fixed holonomy satisfies
Up = g†
(x′,t)V(x′,t),i g(x′,t) and conjugation by any independent G-valued random matrix preserves
the i.i.d. Haar law, {Up : p ∈Ak} are i.i.d. Haar and jointly independent of the bottom-slice links
and all µ > k + 1 links, immediately yielding (4).
□
Theorem 2.2 (Exact All-Coupling Finite-L Ladder Jensen and Multi-Ladder Hölder Bounds).
For every d ≥2, L ≥1, G ∈{SU(N), U(N)} (N ≥2), and β > 0:
2
d ln Z1p(G, β) ≤fΛL(G, β) ≤
inf
α1,...,αd−1>0
∑d−1
k=1 αk=1
1
(d
2
)
d−1
∑
k=1
k αk ln Z1p
(
G, β
αk
)
.
(5)
In particular, uniform weights αk = (d −1)−1 and proportional weights αk = k/
(d
2
)
yield
fΛL(G, β) ≤
1
d −1 ln Z1p
(
G, (d −1)β
)
,
fΛL(G, β) ≤
d−1
∑
k=1
k2
(d
2
)2 ln Z1p
(
G,
(d
2
)
k β
)
,
(6)
and at d = 2 both sides of (5) collapse identically to fΛL(G, β) = ln Z1p(G, β).
Proof. Lower bound: Take k = d −1 (Ad−1 = ∪d−1
i=1 Pi,d), so |Ad−1|/|P(ΛL)| = (d −1)/
(d
2
)
= 2/d
identically at every finite L ≥1. Write ZΛL(G, β) = ZAd−1(G, β) EAd−1[exp(SP\Ad−1(U))], where
ZAd−1(G, β) = (Z1p(G, β))|Ad−1| by Lemma 2.1. In the axial-gauge variables (V, Ubot) of Lemma 2.1,
every link at height t ∈{0, . . . , L} satisfies U(x′,t),i = V †
(x′,t−1),i · · · V †
(x′,0),iU(x′,0),i. Consequently,
any transverse plaquette p = ((x′, t); µ, ν) /∈Ad−1 (1 ≤µ < ν ≤d −1) contains four distinct
bottom-slice Haar links U(x′,0),µ, U(x′+eµ,0),ν, U †
(x′+eν,0),µ, and U †
(x′,0),ν, none of which enter SAd−1.
Integrating over the single bottom-slice link U(x′,0),µ using
∫
G U dU = 0 (for both SU(N) and
U(N), N ≥2) yields EAd−1[ 1
N Re Tr Up] = 0 identically for every p /∈Ad−1. By Jensen’s inequality,
EAd−1[exp(SP\Ad−1)] ≥exp(0) = 1, proving the left-hand inequality of (5).
Upper bound: Using the disjoint partition P(ΛL) = ⊔d−1
k=1 Ak and Hölder’s inequality with expo-
nents pk = 1/αk > 1 for d ≥3 (∑d−1
k=1 1/pk = 1; trivial equality at d = 2 where A1 = P(ΛL) and
α1 = p1 = 1),
ZΛL(G, β) =
∫
d−1
∏
k=1
eSAk(U) dU ≤
d−1
∏
k=1
(∫
eSAk(U)/αk dU
)αk
=
d−1
∏
k=1
(
Z1p
(
G, β/αk
))k αk L2(L+1)d−2
by Lemma 2.1. Taking |P(ΛL)|−1 ln(·) cancels L2(L + 1)d−2 identically and proves (5)–(6).
□
Remark 2.3 (Factor-d/2 Sharpness over Orientation Hölder). Splitting P(ΛL) into all
(d
2
)
single-
orientation planes gives fΛL(G, β) ≤
(d
2
)−1 ln Z1p(G,
(d
2
)
β), whereas (6) replaces
(d
2
)
by d −1
(smaller by d/2, certified for all d ≥3 by Lean 4 ladder_holder_strictly_sharper). Since α 7→


4
LLUIS ERIKSSON
α−1 ln Z1p(G, α) is strictly increasing on (0, ∞) (by strict convexity of ln Z1p and ln Z1p(G, 0) = 0),
(d −1)−1 ln Z1p(G, (d −1)β) <
(d
2
)−1 ln Z1p(G,
(d
2
)
β) strictly for every d ≥3 and β > 0.
3. Axial-Gauge Gibbs–Bogoliubov Lower Bound and Exact One-Loop Matching
While the ladder lower bound 2
d ln Z1p(G, β) is sharp at strong coupling, its weak-coupling slope
is 2
dβ < β for d ≥3. To capture both the exact weak-coupling slope β and the exact one-loop
logarithmic coeﬀicient −dim G
d
ln β across all d ≥2, we apply the Gibbs–Bogoliubov variational
principle in axial gauge Ux,d ≡IN [2].
Define the single-link expectation u1(G, α) :=
d
dα ln Z1p(G, α) =
1
N E1p,α[Re Tr U] ∈[0, 1) for
α ≥0 (with exact SU(2) closed form u1(SU(2), α) = I2(α)/I1(α)).
Theorem 3.1 (Axial-Gauge Gibbs–Bogoliubov Lower Bound and One-Loop Asymptotic Match).
Let d ≥2, L ≥1, G ∈{SU(N), U(N)} (N ≥2), and β > 0.
(1) (Exact finite-L variational lower bound) For every trial field h ≥0, writing u1 := u1(G, Nh),
fΛL(G, β) ≥β
(2
d u2
1 + d −2
d
u4
1
)
−2
d
(
1 + 1
L
)(
Nh u1 −ln Z1p(G, Nh)
)
.
(7)
In particular, taking lim infL→∞yields
lim inf
L→∞fΛL(G, β) ≥faxGB
d
(G, β) := sup
h≥0
{
β
(2
d u2
1 + d −2
d
u4
1
)
−2
d
(
Nh u1 −ln Z1p(G, Nh)
)}
.
(8)
(2) (Exact weak-coupling one-loop matching) As β →∞,
faxGB
d
(G, β) = β −dim G
d
ln β + O(1),
(9)
where dim SU(N) = N2 −1 and dim U(N) = N2, reproducing both the exact leading slope
β and the exact one-loop logarithmic coeﬀicient −dim G
d
ln β of d-dimensional lattice Yang–
Mills theory (strictly improving un-gauge-fixed product mean field’s −dim G
d−1 ln β for every
d ≥3).
Proof. (1) Fixing the cycle-free axial gauge Ux,d ≡IN on ΛL = {0, . . . , L}d leaves exactly |Efree| =
(d−1)L(L+1)d−1 independent links, whose ratio to |P(ΛL)| =
(d
2
)
L2(L+1)d−2 is 2
d(1+ 1
L). Define
the normalized i.i.d. product trial measure dνh(U) := ∏
b∈Efree
eh Re Tr Ub
Z1p(G,Nh) dUb on GEfree. Because
each single-link factor is invariant under conjugation U 7→V UV † (∀V ∈G) and under U 7→U †,
the matrix expectation M := Eνh[Ub] commutes with every V ∈G and is Hermitian. By Schur’s
lemma on the irreducible fundamental representation of G on CN, M = cIN for a real scalar
c = 1
N Tr M = u1(G, Nh), and likewise Eνh[U †
b ] = u1IN.
Under the product measure νh:
• Each of the |Ad−1| = (d −1)L2(L + 1)d−2 plaquettes in Ad−1 (fraction 2
d of |P(ΛL)|) has
Up = Ub1U †
b2 for two distinct free links, giving Eνh[ 1
N Re Tr Up] = 1
N Re Tr((u1IN)2) = u2
1.
• Each of the remaining
(d−1
2
)
L2(L + 1)d−2 transverse plaquettes (fraction d−2
d
of |P(ΛL)|,
certified by Lean 4 ladder_partition_ratio) has Up = Ub1Ub2U †
b3U †
b4 for four distinct free
links, giving Eνh[ 1
N Re Tr Up] = 1
N Re Tr((u1IN)4) = u4
1.
By Jensen’s inequality (Gibbs–Bogoliubov variational principle),
ln ZΛL(G, β) = ln Eνh
[
exp
(
SΛL(U) −ln dνh
dU
)]
≥Eνh
[
SΛL(U)
]
−DKL
(
νh ∥Haar
)
.
Since DKL(ν(1)
h
∥Haar) = Nh u1 −ln Z1p(G, Nh) per free link, dividing by |P(ΛL)| yields (7)–(8).


EXACT ALL-COUPLING VARIATIONAL FREE-ENERGY ENCLOSURES
5
(2) In exponential coordinates U = exp(iH) near IN on G (H = H†, with Tr H = 0 for
SU(N)), Re Tr(eiH) = N −1
2 Tr(H2) + O(∥H∥3) has a unique non-degenerate global maximum
at U = IN on the dim(G)-dimensional manifold G. Standard Laplace asymptotics as h →∞yields
ln Z1p(G, Nh) = Nh−dim G
2
ln h+CG +O(h−1) and u1(G, Nh) = 1−dim G
2Nh +O(h−2) (differentiable
via holomorphic Laplace asymptotics on a complex cone around h > 0). Let gβ(h) denote the varia-
tional objective inside (8). Evaluating at h = β gives the lower bound gβ(β) = β −dim G
d
ln β +O(1).
For the matching upper bound on suph≥0 gβ(h), fix h0 ≥1 large enough that for all h ≥h0,
1 −u1(G, Nh) ≥
dim G
4Nh
and Nh u1(G, Nh) −ln Z1p(G, Nh) ≥
dim G
2
ln h −K0 for a constant
K0 = K0(G). On [0, h0], since u1(G, α) is strictly increasing (as u′
1 = Var1p,α( 1
N Re Tr U) > 0)
and DKL ≥0, we have θ0 := u1(G, Nh0) < 1 and gβ(h) ≤β θ2
0 < β −dim G
d
ln β + O(1) for all
large β. On [h0, ∞), since u1 ∈[0, 1) gives 2
du2
1 + d−2
d u4
1 ≤u1 ≤1 −cG
h (with cG := dim G
4N
> 0),
setting aG,d := dim G
d
> 0 yields gβ(h) ≤β −cGβ
h
−aG,d ln h + 2
dK0. Maximizing −cGβ
h
−aG,d ln h
over h > 0 gives its unique global maximum at hmax =
cG
aG,d β =
d
4N β, whence suph≥h0 gβ(h) ≤
β −aG,d ln β + O(1). Combining both regions establishes the exact asymptotic equality (9) (match-
ing the exact Gaussian-approximation coeﬀicient −1
2 · |Efree|
|P|
dim G = −dim G
d
).
□
4. All-Coupling Convexity Plaquette Brackets and Dual Verification
Combining Theorems 2.2 and 3.1, define for every β > 0 the asymptotic certified lower and upper
envelopes
flo
d (G, β) := max
(2
d ln Z1p(G, β), faxGB
d
(G, β)
)
,
fhi
d (G, β) :=
inf
∑αk=1
1
(d
2
)
d−1
∑
k=1
k αk ln Z1p
(
G, β
αk
)
.
(10)
Theorem 4.1 (All-Coupling Convexity Plaquette Expectation Brackets). For every d ≥2, L ≥1,
G ∈{SU(N), U(N)} (N ≥2), and β > 0, let PΛL(G, β) :=
1
|P(ΛL)|
∑
p∈P(ΛL)⟨1
N Re Tr Up⟩ΛL,β =
f′
ΛL(G, β) be the average plaquette expectation. Then β 7→fΛL(G, β) is strictly convex on (0, ∞)
(with f′′
ΛL(G, β) > 0 strictly, so PΛL(G, β) is strictly increasing in β), and for every pair 0 < β1 <
β < β2,
max
(
0, flo
d (G, β) −fhi
d (G, β1)
β −β1
)
≤lim inf
L→∞PΛL(G, β) ≤lim sup
L→∞
PΛL(G, β)
≤min
(
1, fhi
d (G, β2) −flo
d (G, β)
β2 −β
)
.
(11)
Proof. Differentiating (1) gives f′
ΛL(G, β) = PΛL(G, β) and
f′′
ΛL(G, β) = |P(ΛL)| VarΛL,β


1
|P(ΛL)|
∑
p∈P(ΛL)
1
N Re Tr Up

> 0
strictly (since the average plaquette trace is non-constant on the connected compact group GE(ΛL)
and the Boltzmann weight is strictly positive everywhere). By convexity of fΛL on (0, ∞), for every
L ≥1 and 0 < β1 < β < β2,
fΛL(G, β) −fΛL(G, β1)
β −β1
≤PΛL(G, β) ≤fΛL(G, β2) −fΛL(G, β)
β2 −β
.
Substituting the finite-L upper bound fΛL(G, βj) ≤fhi
d (G, βj) (j = 1, 2) from Theorem 2.2, taking
lim infL→∞on the left and lim supL→∞on the right, applying lim infL→∞fΛL(G, β) ≥flo
d (G, β)


6
LLUIS ERIKSSON
β
f4(SU(2), β)
3
6
9
12
2
4
6
8
10
y = β
fhi
4
(Prop. Hölder)
flo
4 (Ladder/axGB)
Slope y = β
(a) 4D SU(2) all-coupling enclosure
β
f4(SU(3), β)
3
6
9
12
2
4
6
8
10
y = β
fhi
4
(Prop. Hölder)
flo
4 (Ladder/axGB)
Slope y = β
(b) 4D SU(3) all-coupling enclosure
Figure 1. Certified 120-digit all-coupling free-energy bands [flo
4 (G, β), fhi
4 (G, β)]
enclosing [lim infL→∞fΛL(G, β), lim supL→∞fΛL(G, β)] (shorthand f4(G, β)) in 4D
for (a) SU(2) and (b) SU(3) (Table 1), tracking the exact weak-coupling slope y = β
and matching the exact one-loop −dim G
4
ln β coeﬀicient via the axial-gauge Gibbs–
Bogoliubov bound (Theorem 3.1).
from Theorems 2.2–3.1, and combining with 0 ≤PΛL(G, β) ≤1 (since fΛL(G, β) ≥fΛL(G, 0) = 0
and
1
N Re Tr Up ≤1) establishes (11).
□
5. Certified Quantitative Benchmarks and Dual Verification
All
21
all-coupling
benchmarks
in
Table
1
are
certified
by
certify_variational_free_energy.py
at
120-digit
mpmath.iv
precision
with
zero
black-
box special functions and zero numerical quadrature: every modified Bessel value Im(s) is enclosed
from its positive power series with monotone geometric tail, Toeplitz–Bessel determinants and
Jacobi derivative sums for N ≤4 are evaluated by pivot-free exact Leibniz expansion (with
weighted Hadamard sector tails for SU(N), N
≥3, and exact 2I1(α)/α for SU(2)), every
axial-gauge Gibbs–Bogoliubov lower bound is certified at the explicit rational trial field h∗printed
in Table 1, every upper bound evaluates the sharper of Uniform and Proportional multi-ladder
Hölder (6), every convexity plaquette bracket (11) maximizes over β1 ∈{ 1
4, 1
2, 2
3, 3
4, 4
5}β and
minimizes over β2 ∈{ 5
4, 3
2, 2, 3}β, and every outward-rounded four-decimal bound in Table 1 and
Lean 4 is computed directly via 120-digit mp.floor/mp.ceil with zero intermediate 64-bit float
rounding.
The
standalone
zero-import
Lean
4.36.0
file
VariationalFreeEnergyCerts.lean
compiles
cleanly
under
-DwarningAsError=true
with
0
sorry
and
0
ax-
ioms
(not
even
propext,
Quot.sound,
or
Classical.choice),
verifying
two_mul_triSum,
ladder_partition_ratio,
ladder_holder_strictly_sharper,
axial_gb_oneloop_improvement, all_21_variational_certs_valid (checking 0 < flo
d < fhi
d <
β and valid plaquette brackets across all 21 benchmarks), and sun_dominates_un_certified
(verifying strict endpointwise domination flo
d (SU(N)) > f lo
d (U(N)), fhi
d (SU(N)) > f hi
d (U(N)), and
P lo
d (SU(N)) > P lo
d (U(N)) at matched (d, N, β) alongside Z1p(SU(N), α) > Z1p(U(N), α), while
noting transparently that the two-sided enclosures [flo
d , f hi
d ] overlap).
References
1. Édouard Brézin and Jean-Michel Drouffe, Continuum limit of a Z2 lattice gauge theory, Nuclear Physics B 200
(1982), no. 1, 93–106.
2. Jean-Michel Drouffe and Jean-Bernard Zuber, Strong coupling and mean field methods in lattice gauge theories,
Physics Reports 102 (1983), no. 1–2, 1–119.


EXACT ALL-COUPLING VARIATIONAL FREE-ENERGY ENCLOSURES
7
3. Lluis Eriksson, Exact finite-N Borodin–Okounkov discrete Bessel enclosures, winding-sector SU(N)–U(N) split-
ting, and constructive non-asymptotic bounds for the Gross–Witten–Wadia third-order phase transition in 2D
lattice Yang–Mills theory, AIRR, ARR-2026-5NV93DX2G88CMRGR, 2026.
4.
, Exact finite-temperature spatial string tension enclosures, all-βτ ZN column-center reduction, and certified
area-law survival in d-dimensional SU(N) lattice Yang–Mills theory, AIRR, ARR-2026-16A2T750539E8SKH, 2026.
5.
, Exact θ-vacuum free-energy enclosures, topological susceptibility, dilute-instanton-to-Witten–Veneziano
kurtosis crossover, Lee–Yang zero-free strips, and constructive θ = π spontaneous CP-breaking in 2D U(N) lattice
Yang–Mills theory, AIRR, ARR-2026-4A6QBNRQKM8SHBBM, 2026.
6. David J. Gross and Edward Witten, Possible third-order phase transition in the large-N lattice gauge theory,
Physical Review D 21 (1980), no. 2, 446–453.
7. Leo P. Kadanoff, Notes on Migdal’s recursion formulas, Annals of Physics 100 (1976), no. 1–2, 359–394.
8. Gerhard Mack, Color screening and quark confinement, Physics Letters B 78 (1978), no. 2–3, 263–268.
9. Alexander A. Migdal, Recursion equations in gauge field theories, Soviet Physics JETP 42 (1975), no. 3, 413–418.
10. E. T. Tomboulis, Permanent confinement in four-dimensional non-Abelian lattice gauge theory, Physical Review
Letters 50 (1983), no. 12, 885–888.
11. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science


8
LLUIS ERIKSSON
Table 1. Twenty-one machine-certified 120-digit all-coupling asymptotic enclosures
[flo
d , f hi
d ] for [lim infL→∞fΛL, lim supL→∞fΛL] (shorthand fd) and convexity plaque-
tte brackets [P lo
d , P hi
d ] for [lim infL→∞PΛL, lim supL→∞PΛL] (shorthand Pd) across
d ∈{3, 4, 5} and G ∈{SU(2), SU(3), SU(4), U(3), U(4)}. Upper bounds evaluate the
sharper of Uniform and Proportional multi-ladder Hölder (6); plaquette brackets
optimize over β1 ∈{ 1
4, 1
2, 2
3, 3
4, 4
5}β and β2 ∈{ 5
4, 3
2, 2, 3}β. Every bracket is strictly
outward-rounded directly from 120-digit mp.floor/mp.ceil (zero 64-bit float round-
ing); h∗gives the exact rational axial-gauge trial field when axGB dominates the
ladder bound. All 21 rows pass both certify_variational_free_energy.py and
the zero-axiom Lean 4 kernel.
d
G
β
fd(G, β) enclosure
Pd(G, β) bracket
h∗
Bounds (Lo / Hi)
3
SU(2)
1
[0.0816, 0.2274]
[0.0882, 0.6844]
—
Ladder / Prop
3
SU(2)
4
[1.1674, 2.2318]
[0.3133, 1.0000]
32/5
axGB / Prop
3
SU(2)
10
[6.1934, 7.4895]
[0.6792, 1.0000]
187/10
axGB / Prop
3
SU(3)
2
[0.0820, 0.2650]
[0.0449, 0.4924]
—
Ladder / Unif
3
SU(3)
6
[0.8239, 2.2344]
[0.1510, 0.9187]
—
Ladder / Prop
3
SU(3)
12
[3.7167, 6.7376]
[0.3453, 1.0000]
66/5
axGB / Prop
3
U(3)
6
[0.6658, 1.8752]
[0.1201, 0.8645]
—
Ladder / Prop
4
SU(2)
1
[0.0612, 0.3076]
[0.0510, 0.8349]
—
Ladder / Prop
4
SU(2)
3
[0.7929, 1.7310]
[0.2702, 1.0000]
139/20
axGB / Prop
4
SU(2)
6
[3.2330, 4.3385]
[0.5835, 1.0000]
327/20
axGB / Prop
4
SU(2)
12
[8.6957, 9.9397]
[0.7738, 1.0000]
693/20
axGB / Prop
4
SU(3)
2
[0.0615, 0.3992]
[0.0259, 0.6966]
—
Ladder / Prop
4
SU(3)
6
[0.6179, 2.8487]
[0.0874, 1.0000]
—
Ladder / Prop
4
SU(3)
12
[4.9334, 7.7891]
[0.4517, 1.0000]
409/20
axGB / Prop
4
SU(4)
4
[0.1274, 0.8070]
[0.0266, 0.7077]
—
Ladder / Prop
4
SU(4)
12
[1.2446, 5.8000]
[0.0878, 1.0000]
—
Ladder / Prop
4
U(4)
12
[1.1239, 5.4031]
[0.0781, 1.0000]
—
Ladder / Prop
5
SU(2)
2
[0.3215, 1.0861]
[0.1405, 1.0000]
57/10
axGB / Prop
5
SU(2)
8
[5.4302, 6.4782]
[0.7240, 1.0000]
299/10
axGB / Prop
5
SU(3)
6
[1.0784, 3.2713]
[0.1739, 1.0000]
119/10
axGB / Prop
5
U(3)
6
[0.4668, 2.9327]
[0.0492, 1.0000]
229/20
axGB / Prop
