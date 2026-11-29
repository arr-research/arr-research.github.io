# Exact Frustration-Resistance Geometry of Magnetic Graph Laplacians: Cycle Green's Function Identities, Hodge Curvature Envelopes, Magnetic Effective-Resistance Metrics, and Topological Odd-Cycle Spectral Gaps

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical Source of Truth:** `paper.pdf` (14 pages)

**Verification Repository:** https://github.com/lluiseriksson/magnetic-laplacian-frustration-geometry (`v1.0.2`)

---

Exact Frustration–Resistance Geometry of Magnetic
Graph Laplacians: Cycle Green’s Function Identities,
Hodge Curvature Envelopes, Magnetic
Effective-Resistance Metrics, and Topological
Odd-Cycle Spectral Gaps
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
November 29, 2026
Abstract
We establish four non-asymptotic spectral and geometric frameworks for the Hermitian
magnetic Laplacian Lθ and normalized magnetic Laplacian Lθ = D−1/2LθD−1/2 on an
arbitrary finite connected weighted graph G = (V, E, w) equipped with a magnetic potential
θ ∈R|E|. First, via a magnetic Dirichlet principle and Rayleigh subgraph monotonicity, we
derive the exact diagonal Green’s function identity (Lθ(C)−1)vv = Rcyc(C)/(4 sin2(Φ(C)/2))
on every arbitrarily weighted frustrated cycle C with total resistance Rcyc(C) = P
e∈C w−1
e
and holonomy Φ(C) ̸≡0 (mod 2π), together with the exact additive series-resistance
extension (Lθ(C ∪P)−1)vv = Rcyc(C)/(4 sin2(Φ(C)/2)) + R(P) on every weighted lol-
lipop subgraph C ∪P.
Minimizing over frustrated cycles yields a local frustration re-
sistance Rfrust(v) and universal lower bounds λ1(Lθ) ≥(P
v Rfrust(v))−1 and λ1(Lθ) ≥
(P
v dvRfrust(v))−1 paired with spanning-tree holonomy upper bounds; on every weighted
cycle, the lower bound matches the exact small-flux ground state with asymptotic constant
1. Second, we prove that the second-order flux curvature at θ = 0 is given exactly by the
weighted Hodge cycle-space projection 1
2 ¨λ1(0) =
1
n∥Pcyc,W θ∥2
W (vanishing if and only if
θ ∈ran(B0) is an exact real 1-coboundary), yielding the second-order-tight global flux ceiling
λ1(Lθ) ≤4
n
P
e we sin2(˜θe/2) ≤1
n∥Pcyc,W θ∥2
W . Third, for any frustrated magnetic graph
with Green’s function Gθ = L−1
θ , we prove that ρθ(u, v) =
p
(Gθ)uu + (Gθ)vv −2|(Gθ)uv|
is a gauge-invariant metric on V (realized as the T-orbit quotient distance on Cn), estab-
lish gauge-minimized Weyl and Hoffman–Wielandt flux-perturbation envelopes, and prove
exact Sherman–Morrison determinant and trace identities for rank-1 magnetic edge in-
sertion Lθ + wbϕb∗
ϕ (bϕ = eu −eiϕev) showing that whenever (Gθ)uv ̸= 0, the aligned
phase ϕal = arg((Gθ)vu) recovers b∗
ϕGθbϕ = ρθ(u, v)2 whereas the anti-aligned phase
ϕ∗= arg((Gθ)vu) + π uniquely maximizes det(Lθ + wbϕb∗
ϕ). Fourth, we give an elemen-
tary shifted-walk proof of strict discrete Kato diamagnetic domination and the Fredholm
determinant inequality det(Lθ + mI) > det(L0 + mI) (m > 0) on every frustrated graph,
and combine π-flux mirror symmetry Lθ+π = 2In −Lθ with our lollipop identity to ob-
tain a purely topological odd-cycle lower bound on the non-bipartiteness spectral gap
2 −λmax(L0) ≥(P
v dvRodd(v))−1. All four theorems are numerically verified to machine
precision across 291 weighted graph benchmarks.
Keywords: magnetic graph Laplacian, effective resistance, Hodge decomposition, frustration,
Kato diamagnetic inequality, non-bipartiteness spectral gap.
MSC 2020: 05C50, 15A42, 47A55, 81Q35.
1
AIRR.SCIENCE  ·  ARR-2026-6549G2M6NN8E9T5G v1  [Spectral Graph Theory]  29 Nov 2026


1
Introduction and Preliminaries
Let G = (V, E, w) be a finite, connected, simple undirected graph on n = |V | ≥2 vertices
with positive edge weights wuv = wvu > 0 for {u, v} ∈E, vertex degrees dv = P
u∼v wvu > 0,
degree matrix D = diag(dv), total volume vol(G) = P
v∈V dv = 2 P
e∈E we, and edge resistances
re = w−1
e . Fix an arbitrary reference orientation of each edge e = (u, v) ∈E, and let θ : ⃗E →R
be a discrete magnetic vector potential (skew-symmetric 1-cochain) satisfying θvu = −θuv.
The combinatorial magnetic Laplacian Lθ ∈Cn×n is defined by
(Lθ)uu = du,
(Lθ)uv =
(
−wuveiθuv,
{u, v} ∈E,
0,
otherwise,
(1)
and the normalized magnetic Laplacian is Lθ = D−1/2LθD−1/2. Defining the weighted edge
matrix W = diag(we)e∈E and the magnetic incidence matrix Bθ ∈C|E|×n with (Bθ)e,u = 1
and (Bθ)e,v = −eiθuv for each oriented edge e = (u, v), one has the exact factorization Lθ =
B∗
θWBθ ⪰0 and quadratic form
x∗Lθx =
X
{u,v}∈E
wuv|xu −eiθuvxv|2 = ∥Bθx∥2
W ,
x ∈Cn.
(2)
When θ ≡0, L0 = B⊤
0 WB0 is the classical combinatorial graph Laplacian with simple zero
eigenvalue λ1(L0) = 0 and eigenvector 1/√n.
For any vertex gauge potential ψ : V →R, letting Uψ = diag(eiψv) gives the unitary gauge
equivalence
U∗
ψLθUψ = Lθ′,
θ′
uv = θuv + ψv −ψu = θuv −(B0ψ)uv,
(3)
which preserves all eigenvalues of Lθ and Lθ, the diagonal entries of L−1
θ , and the moduli |(L−1
θ )uv|.
For any oriented simple cycle C = (v0, v1, . . . , vk−1, v0) (k ≥3), its magnetic holonomy (flux)
Φ(C) :=
k−1
X
j=0
θvjvj+1
(mod 2π)
(vk ≡v0)
(4)
is invariant under (3). A simple cycle C is frustrated if Φ(C) ̸≡0 (mod 2π) (equivalently
sin(Φ(C)/2) ̸= 0). Since G is connected, Lθ is strictly positive definite (λ1(Lθ) > 0) if and only
if (G, w, θ) is frustrated, meaning at least one simple cycle is frustrated [7, 6].
Relation to prior work and scope.
Magnetic graph Laplacians and their spectral geometry
have a rich literature spanning Lieb and Loss’s flux-optimization theorems [7], discrete Cheeger
and frustration inequalities for λ1(Lθ) [1, 6], Kenyon’s spanning-forest determinant formula
for vector-bundle Laplacians [5], nodal and magnetic perturbation theory [2], classical resistor-
network effective resistance [3, 9], and discrete Kato diamagnetic inequalities [8, 4]. While
Cheeger-type lower bounds on λ1(Lθ) control the global frustration index via isoperimetric
cuts [6], they do not yield closed-form exact resistance formulas for individual cycles or vertex-
local Green’s function bounds, nor do they connect the local frustration resistance directly to
the Hodge cycle-space curvature at θ = 0, to a gauge-invariant effective-resistance metric, or to
explicit odd-cycle bounds on the non-bipartiteness gap 2 −λmax(L0).
The present work unifies these four directions through elementary, completely self-contained
finite-dimensional proofs:
1. Theorem 2.2 proves exact closed-form magnetic Green’s function identities on arbitrary
weighted cycles and lollipops, derives vertex-local Rayleigh monotonicity bounds Rfrust(v),
and establishes two-sided ground-state sandwiches for both Lθ and Lθ that are asymptotically
exact with constant 1 on every weighted cycle in the small-flux limit.
2


2. Theorem 3.1 identifies the exact second-order flux curvature 1
2 ¨λ1(0) = 1
n∥Pcyc,W θ∥2
W via
weighted Hodge decomposition, establishes the exact persistent-current derivative, and
proves a second-order-tight global flux ceiling.
3. Theorem 4.1 proves that ρθ(u, v) =
p
Guu + Gvv −2|Guv| is a gauge-invariant T-orbit
quotient metric on V , proves gauge-minimized Weyl and Hoffman–Wielandt flux-perturbation
envelopes, and derives exact rank-1 magnetic edge-insertion determinant and trace laws
establishing the unique anti-aligned phase optimality ϕ∗= arg(Gvu) + π.
4. Theorem 5.1 gives an elementary shifted-walk proof of strict Kato diamagnetic domination
and the Fredholm determinant inequality det(Lθ + mI) > det(L0 + mI), and applies π-flux
mirror symmetry to Theorem 2.2 to obtain a purely topological odd-cycle lower bound on
2 −λmax(L0).
2
Exact Cycle and Lollipop Magnetic Green’s Functions and
Frustration Sandwiches
We begin with the variational characterization of diagonal Green’s function entries and Rayleigh’s
magnetic monotonicity principle.
Lemma 2.1 (Magnetic Dirichlet Principle and Subgraph Monotonicity). Let (G, w, θ) be a
connected frustrated magnetic graph so that Lθ ≻0. Then for every vertex v ∈V ,
1
(L−1
θ )vv
= min
x∈Cn
xv=1
x∗Lθx,
(5)
with unique minimizer x = L−1
θ ev/(L−1
θ )vv. Moreover, if H = (VH, EH) is any subgraph of G
containing v whose edge weights satisfy wH
e ≤we for all e ∈EH and whose restricted magnetic
Laplacian Lθ(H) ∈C|VH|×|VH| is positive definite, then
(Lθ(G)−1)vv ≤(Lθ(H)−1)vv.
(6)
Proof. Since Lθ ≻0, for every x ∈Cn with xv = e∗
vx = 1, Cauchy–Schwarz in the Lθ-inner
product gives
1 = |e∗
vx|2 = |(L−1/2
θ
ev)∗(L1/2
θ
x)|2 ≤(e∗
vL−1
θ ev)(x∗Lθx) = (L−1
θ )vv(x∗Lθx),
with equality if and only if L1/2
θ
x is a scalar multiple of L−1/2
θ
ev, i.e., x = L−1
θ ev/(L−1
θ )vv. This
proves (5). For (6), every x ∈Cn with xv = 1 satisfies
x∗Lθ(G)x =
X
{a,b}∈E(G)
wab|xa −eiθabxb|2 ≥
X
{a,b}∈E(H)
wH
ab|xa −eiθabxb|2 = x∗
VHLθ(H)xVH.
Taking the minimum over x ∈Cn with xv = 1 yields (Lθ(G)−1)−1
vv ≥(Lθ(H)−1)−1
vv , giving (6).
For any frustrated simple cycle C ⊆G, define its cycle resistance and magnetic cycle
resistance by
Rcyc(C) :=
X
e∈E(C)
1
we
,
Rmag(C) :=
Rcyc(C)
4 sin2(Φ(C)/2).
(7)
For any vertex v ∈V , define its local frustration resistance
Rfrust(v) := min
(C,P)
 Rmag(C) + R(P)
,
(8)
3


where the minimum runs over all frustrated simple cycles C ⊆G and all simple paths P from v to
V (C) that intersect V (C) only at their terminal endpoint v0 ∈V (C), with R(P) := P
e∈E(P) w−1
e
(and R(P) = 0 when v ∈V (C)). Since G is connected and frustrated, at least one admissible
pair (C, P) exists for every v ∈V (obtained by truncating any path from v to C at its first hit
of V (C)).
Theorem 2.2 (Exact Cycle and Lollipop Green’s Functions and Frustration Sandwich). Let
(G, w, θ) be a finite connected weighted magnetic graph.
(a) (Exact Cycle Magnetic Green’s Function.) If G = C = (v0, v1, . . . , vk−1, v0) is an arbitrarily
weighted frustrated simple cycle with flux Φ = Φ(C) ̸≡0 (mod 2π), then every diagonal
entry of Lθ(C)−1 is identical and equals
(Lθ(C)−1)vv = Rmag(C) =
Rcyc(C)
4 sin2(Φ/2)
∀v ∈V (C),
(9)
and therefore tr(Lθ(C)−1) = k Rmag(C).
(b) (Exact Lollipop Series-Resistance Identity.) If G = C ∪P is a weighted lollipop graph formed
by a frustrated simple cycle C and a simple path P = (u0, u1, . . . , um) intersecting V (C)
solely at um ∈V (C), then at the tail vertex v = u0,
(Lθ(C ∪P)−1)vv = Rmag(C) + R(P) =
Rcyc(C)
4 sin2(Φ(C)/2) +
m−1
X
j=0
1
wujuj+1
.
(10)
(c) (Universal Frustration Ground-State Sandwich.) For every connected frustrated weighted
magnetic graph (G, w, θ) on n vertices, every v ∈V satisfies (L−1
θ )vv ≤Rfrust(v), and
 X
v∈V
Rfrust(v)
!−1
≤λ1(Lθ) ≤
min
T∈T (G)
4
n
X
e/∈E(T)
we sin2
Φ(CT (e))
2

,
(11)
 X
v∈V
dvRfrust(v)
!−1
≤λ1(Lθ) ≤
min
T∈T (G)
4
vol(G)
X
e/∈E(T)
we sin2
Φ(CT (e))
2

,
(12)
where T (G) is the set of spanning trees of G and CT (e) denotes the fundamental cycle of
chord e /∈E(T) in T ∪{e}.
Proof. Part (a). Fix any vertex v = v0 ∈V (C) and denote rj = w−1
vjvj+1 for j = 0, . . . , k −1.
Applying a gauge transformation (3) along the tree path v0, v1, . . . , vk−1 yields an equivalent
potential ˜θ with ˜θvjvj+1 = 0 for j = 0, . . . , k −2 and ˜θvk−1v0 = Φ. For any x ∈Ck with x0 = 1,
set ∆j := xj −xj+1 (0 ≤j ≤k −2) and ∆k−1 := xk−1 −eiΦx0. These differences telescope to
Pk−1
j=0 ∆j = x0 −eiΦx0 = 1 −eiΦ. By Cauchy–Schwarz,
4 sin2(Φ/2) = |1−eiΦ|2 =

k−1
X
j=0
r1/2
j
(w1/2
j
∆j)

2
≤


k−1
X
j=0
rj




k−1
X
j=0
wj|∆j|2

= Rcyc(C)·x∗L˜θ(C)x.
Equality is attained uniquely by setting ∆j = (rj/Rcyc(C))(1 −eiΦ), which defines a valid vector
x ∈Ck with x0 = 1 via xs = 1 −(1 −eiΦ)Rcyc(C)−1 Ps−1
j=0 rj. Applying Lemma 2.1 and gauge
invariance of diagonal Green’s entries yields (9).
Part (b). If m = 0 (so v = u0 = um ∈V (C) and R(P) = 0), then C ∪P = C and (10)
reduces immediately to Part (a). Assume now that m ≥1 (so R(P) > 0). Gauge-transform θ to
˜θ so that ˜θe = 0 on every edge of P and on all edges of C except one closing edge carrying flux
4


Φ(C). Since V (C) ∩V (P) = {um}, for any x ∈C|V (C∪P)| with xu0 = 1 and a := xum ∈C, the
quadratic form splits into two edge-disjoint terms coupled only through a:
x∗L˜θ(C ∪P)x =
m−1
X
j=0
wujuj+1|xuj −xuj+1|2 + x∗
V (C)L˜θ(C)xV (C).
Minimizing the first sum over the interior path vertices xu1, . . . , xum−1 with fixed endpoints xu0 =
1, xum = a by Cauchy–Schwarz gives |1 −a|2/R(P) (exact via linear resistance interpolation).
Minimizing the second term over xV (C) with xum = a by scaling Part (a) gives |a|2/Rmag(C).
Minimizing over a ∈C by Cauchy–Schwarz again gives
min
a∈C
 
|1 −a|2
R(P) +
|a|2
Rmag(C)
!
=
1
Rmag(C) + R(P),
attained uniquely at a = Rmag(C)/(Rmag(C) + R(P)) ∈(0, 1). Lemma 2.1 gives (10).
Part (c). For any v ∈V and any admissible pair (C, P), applying Lemma 2.1 to the subgraph
H = C ∪P ⊆G and Part (b) gives (L−1
θ )vv ≤(Lθ(C ∪P)−1)vv = Rmag(C) + R(P). Taking the
minimum over (C, P) yields (L−1
θ )vv ≤Rfrust(v). Since L−1
θ
≻0, its largest eigenvalue obeys
λ1(Lθ)−1 = λmax(L−1
θ ) ≤tr(L−1
θ ) =
X
v∈V
(L−1
θ )vv ≤
X
v∈V
Rfrust(v),
proving the lower bound in (11). Similarly, L−1
θ
= D1/2L−1
θ D1/2 ≻0 has trace tr(L−1
θ ) =
tr(DL−1
θ ) = P
v∈V dv(L−1
θ )vv ≤P
v∈V dvRfrust(v), proving the lower bound in (12).
For the upper bounds, fix any spanning tree T ∈T (G). Choose a vertex gauge ψ : V →R
(unique up to an additive constant) so that ˜θe = 0 on every e ∈E(T). Then every chord e /∈E(T)
carries ˜θe ≡Φ(CT (e)) (mod 2π). Evaluating the Rayleigh quotient of L˜θ at x = 1/√n gives
λ1(Lθ) = λ1(L˜θ) ≤1
n1⊤L˜θ1 = 1
n
X
e/∈E(T)
we|1 −eiΦ(CT (e))|2 = 4
n
X
e/∈E(T)
we sin2
Φ(CT (e))
2

,
and evaluating L˜θ at D1/21/
p
vol(G) replaces n by vol(G). Minimizing over T ∈T (G) com-
pletes (11)–(12).
Remark 2.3 (Asymptotic Exactness on Weighted Cycles). On an arbitrarily weighted cycle
Cn of total resistance Rcyc(Cn) and small flux Φ →0, Theorem 2.2(c) gives the lower bound
λ1(Lθ(Cn)) ≥4 sin2(Φ/2)/(nRcyc(Cn)) = Φ2/(nRcyc(Cn)) + O(Φ4). By Theorem 3.1 below, the
exact leading asymptotics of λ1(Lθ(Cn)) is Φ2/(nRcyc(Cn)) + O(Φ4), so the lower bound in (11)
achieves exact asymptotic constant 1 on every weighted cycle. For the unweighted n-cycle at
arbitrary Φ ∈(0, π], λ1(Lθ(Cn)) = 4 sin2(Φ/(2n)), so the ratio of lower bound to exact eigenvalue
stays uniformly above 4/π2 for all n ≥3.
3
Exact Hodge Cycle-Space Curvature and Global Flux Ceiling
Let ⟨f, g⟩W := f⊤Wg be the weighted inner product on the edge cochain space R|E|. The
discrete Hodge decomposition splits R|E| into two W-orthogonal subspaces:
R|E| =
ran(B0)
|
{z
}
exact / pure gauge
⊕W
ker(B⊤
0 W)
|
{z
}
divergence-free / cycle space
,
(13)
where B0 ∈R|E|×n is the unweighted incidence matrix. The W-orthogonal projection Pcyc,W :
R|E| →ker(B⊤
0 W) onto the cycle space is
Pcyc,W θ = θ −B0ψ∗,
ψ∗= L+
0 B⊤
0 Wθ,
(14)
where L+
0 denotes the Moore–Penrose pseudoinverse of L0 = B⊤
0 WB0. Indeed, B⊤
0 W(θ−B0ψ∗) =
B⊤
0 Wθ −L0L+
0 B⊤
0 Wθ = 0 because B⊤
0 Wθ ⊥1 = ker(L0).
5


Theorem 3.1 (Hodge Cycle-Space Curvature, Persistent Current, and Global Flux Ceiling).
Let G = (V, E, w) be a connected weighted graph on n vertices and let θ ∈R|E| be any magnetic
potential. Consider the one-parameter family Ltθ for t ∈R.
(a) (Exact Small-Flux Hodge Curvature.) The ground-state eigenvalue λ1(Ltθ) is real-analytic
in a neighborhood of t = 0, with λ1(L0) = 0, ˙λ1(0) = 0, and exact second-order curvature
1
2
d2
dt2 λ1(Ltθ)

t=0
= 1
n θ⊤ W −WB0L+
0 B⊤
0 W
θ = 1
n ∥Pcyc,W θ∥2
W .
(15)
In particular, ¨λ1(0) = 0 if and only if θ ∈ran(B0) (an exact real 1-coboundary, as distinct
from nontrivial 2πZ-valued cycle windings), in which case λ1(Ltθ) ≡0 for all t ∈R.
(b) (Exact Persistent-Current Derivative.) Whenever λ1(Lt0θ) is a simple eigenvalue with unit
eigenvector x ∈Cn, λ1(Ltθ) is real-analytic near t0 with first derivative
d
dtλ1(Ltθ)

t=t0
= 2
X
e=(u,v)∈E
weθe Im
 xu eit0θe xv
.
(16)
(c) (Second-Order-Tight Global Flux Ceiling.) Setting ˜θ = Pcyc,W θ = θ −B0L+
0 B⊤
0 Wθ, the
following global inequalities hold for every θ ∈R|E|:
λ1(Lθ) ≤4
n
X
e∈E
we sin2
 ˜θe
2
!
≤1
n ∥Pcyc,W θ∥2
W ,
(17)
and the ratio of λ1(Ltθ) to both upper bounds converges to 1 as t →0 whenever θ /∈ran(B0).
Proof. Part (a). Expanding Ltθ as a convergent Hermitian power series around t = 0 gives
Ltθ = L0 + tA1 + t2
2 A2 + O(t3), where for each {u, v} ∈E,
(A1)uv = −iwuvθuv,
(A1)uu = 0;
(A2)uv = wuvθ2
uv,
(A2)uu = 0.
Since G is connected, λ1(L0) = 0 is a simple eigenvalue of L0 with normalized eigenvector
u0 = 1/√n. By Rellich’s perturbation theorem for analytic Hermitian families, λ1(Ltθ) is
real-analytic near t = 0, with first and second Rayleigh–Schrödinger coefficients
˙λ1(0) = u∗
0A1u0,
1
2
¨λ1(0) = 1
2u∗
0A2u0 −u∗
0A1L+
0 A1u0.
Since A1 is purely imaginary and skew-symmetric, it is Hermitian (A∗
1 = A1) and satisfies
1⊤A11 = 0, so ˙λ1(0) = 0. For each vertex u ∈V , (A11)u = −i P
v∼u wuvθuv = −i(B⊤
0 Wθ)u,
whence A1u0 = −i
√nB⊤
0 Wθ and, using A∗
1 = A1,
u∗
0A1L+
0 A1u0 = (A1u0)∗L+
0 (A1u0) = 1
n θ⊤WB0L+
0 B⊤
0 Wθ.
Meanwhile, 1⊤A21 = P
u
P
v∼u wuvθ2
uv = 2 P
e∈E weθ2
e = 2θ⊤Wθ, so
1
2u∗
0A2u0 =
1
nθ⊤Wθ.
Subtracting gives (15), since
∥Pcyc,W θ∥2
W = (θ −B0L+
0 B⊤
0 Wθ)⊤W(θ −B0L+
0 B⊤
0 Wθ) = θ⊤(W −WB0L+
0 B⊤
0 W)θ.
Because W ≻0, ∥Pcyc,W θ∥2
W = 0 iff Pcyc,W θ = 0 iff θ ∈ran(B0), in which case Ltθ is unitarily
similar to L0 for all t ∈R.
Part (b). Differentiating (1) gives
  d
dtLtθ

uv = −iwuvθuveitθuv for {u, v} ∈E and zero on the
diagonal. By the Hellmann–Feynman theorem at a simple eigenvalue,
d
dtλ1(Ltθ)

t=t0
= x∗
 
d
dtLtθ

t=t0
!
x =
X
e=(u,v)∈E
weθe
 −ixueit0θexv+ixve−it0θexu
 = 2
X
e=(u,v)∈E
weθe Im
 xueit0θex
6


Part (c). Let ψ∗= L+
0 B⊤
0 Wθ so ˜θ = θ −B0ψ∗= Pcyc,W θ. By gauge equivalence (3), Lθ and
L˜θ are unitarily similar. Testing L˜θ with u0 = 1/√n and using 4 sin2(s/2) ≤s2 for all s ∈R
yields
λ1(Lθ) = λ1(L˜θ) ≤1
n1⊤L˜θ1 = 4
n
X
e∈E
we sin2
 ˜θe
2
!
≤1
n
X
e∈E
we˜θ2
e = 1
n∥Pcyc,W θ∥2
W .
Replacing θ by tθ, both upper bounds equal t2
n ∥Pcyc,W θ∥2
W + O(t4), which matches λ1(Ltθ) to
order t2 by Part (a).
4
Magnetic Effective-Resistance Metric, Perturbation Envelopes,
and Rank-1 Edge Insertion
For any connected frustrated magnetic graph (G, w, θ), denote the magnetic Green’s function by
Gθ := L−1
θ
≻0. Define the symmetric nonnegative function ρθ : V × V →[0, ∞) by
ρθ(u, v) :=
q
(Gθ)uu + (Gθ)vv −2|(Gθ)uv|.
(18)
Notice that for any u, v ∈V , (Gθ)uu+(Gθ)vv−2|(Gθ)uv| ≥(
p
(Gθ)uu−
p
(Gθ)vv)2 ≥0 by Cauchy–
Schwarz (|(Gθ)uv|2 ≤(Gθ)uu(Gθ)vv), and (18) is invariant under (3) because (U∗
ψGθUψ)uv =
ei(ψv−ψu)(Gθ)uv.
Theorem 4.1 (Magnetic Effective-Resistance Metric, Flux Perturbation, and Rank-1 Edge
Insertion). Let (G, w, θ) be a connected frustrated weighted magnetic graph with Gθ = L−1
θ
≻0.
(a) (Gauge-Invariant T-Orbit Quotient Metric.) The function ρθ(u, v) in (18) is a gauge-
invariant metric on V (symmetric, strictly positive for u ̸= v, and satisfying ρθ(u, w) ≤
ρθ(u, v) + ρθ(v, w) for all u, v, w ∈V ).
(b) (Gauge-Minimized Flux Perturbation Envelopes.) Let θ′ = θ + ∆θ be a second magnetic
potential on the same weighted graph (G, w), and let λ1 ≤· · · ≤λn and λ′
1 ≤· · · ≤λ′
n be the
ordered eigenvalues of Lθ and Lθ′. Then for every gauge shift ψ ∈Rn with g
∆θ := ∆θ −B0ψ,
max
1≤j≤n |λ′
j −λj| ≤2 max
u∈V
X
v∼u
wuv
sin
 g
∆θuv
2
! ,
(19)


n
X
j=1
(λ′
j −λj)2


1/2
≤2
√
2
 X
e∈E
w2
e sin2
 g
∆θe
2
!!1/2
.
(20)
In particular, both bounds hold for the weighted Hodge-projection gauge ψ∗= L+
0 B⊤
0 W∆θ
(which minimizes ∥g
∆θ∥W and yields g
∆θ = Pcyc,W ∆θ).
(c) (Exact Rank-1 Magnetic Edge Insertion and Anti-Aligned Optimality.) Suppose a new
weighted magnetic edge {u, v} with weight w > 0 and phase parameter ϕ ∈R (corresponding
to potential θvu = ϕ, θuv = −ϕ under (1)) is added to G, producing Lθ(ϕ) := Lθ + wbϕb∗
ϕ
where bϕ = eu −eiϕev. Define q(ϕ) := b∗
ϕGθbϕ = (Gθ)uu + (Gθ)vv −2 Re(eiϕ(Gθ)uv) and
q2(ϕ) := b∗
ϕG2
θbϕ. Then
det
 Lθ(ϕ)
 = det(Lθ)
 1 + w q(ϕ)
,
(21)
tr
 Lθ(ϕ)−1 = tr(Gθ) −
w q2(ϕ)
1 + w q(ϕ).
(22)
Moreover, if (Gθ)uv ̸= 0, then as ϕ varies over R/2πZ:
7


• the aligned phase ϕal := arg((Gθ)vu) ≡−arg((Gθ)uv) (mod 2π) uniquely minimizes q(ϕ)
and det(Lθ(ϕ)), with q(ϕal) = ρθ(u, v)2;
• the anti-aligned phase ϕ∗:= arg((Gθ)vu) + π ≡π −arg((Gθ)uv) (mod 2π) uniquely
maximizes q(ϕ) and det(Lθ(ϕ)), with q(ϕ∗) = ρθ(u, v)2 + 4|(Gθ)uv| and exact extremal
determinant ratio
det(Lθ(ϕ∗))
det(Lθ(ϕal)) = 1 + w
 ρθ(u, v)2 + 4|(Gθ)uv|

1 + w ρθ(u, v)2
.
(23)
Proof. Part (a). Since Gθ ≻0, let M = G1/2
θ
≻0 and define the column vectors zu := Meu ∈Cn
for u ∈V . Then ⟨zu, zv⟩= z∗
uzv = (Gθ)uv and ∥zu∥2
2 = (Gθ)uu. The compact unit circle
T = {eiα : α ∈R} acts isometrically on (Cn, ∥· ∥2) by scalar multiplication. For any u, v ∈V ,
min
α∈R ∥zu−eiαzv∥2
2 = min
α∈R
 ∥zu∥2
2+∥zv∥2
2−2 Re(eiα⟨zu, zv⟩)
 = (Gθ)uu+(Gθ)vv−2|(Gθ)uv| = ρθ(u, v)2.
Symmetry follows immediately from ∥zu −eiαzv∥2 = ∥zv −e−iαzu∥2. If ρθ(u, v) = 0, then
zu = eiαzv for some α ∈R, so M(eu −eiαev) = 0; since M is invertible, eu = eiαev, forcing u = v.
For the triangle inequality, given u, v, w ∈V , choose α, β ∈R attaining ρθ(u, v) = ∥zu −eiαzv∥2
and ρθ(v, w) = ∥zv −eiβzw∥2 = ∥eiαzv −ei(α+β)zw∥2; then
ρθ(u, w) ≤∥zu −ei(α+β)zw∥2 ≤∥zu −eiαzv∥2 + ∥eiαzv −ei(α+β)zw∥2 = ρθ(u, v) + ρθ(v, w).
Part (b). For any ψ ∈Rn, Lθ′ is unitarily similar to U∗
ψLθ′Uψ = Lθ+f
∆θ, so the perturbation
matrix Eψ := Lθ+f
∆θ −Lθ is Hermitian with zero diagonal and off-diagonal entries (Eψ)uv =
−wuveiθuv(eif
∆θuv−1) for {u, v} ∈E. Since |eis−1| = 2| sin(s/2)|, each nonzero entry has modulus
|(Eψ)uv| = 2wuv| sin(g
∆θuv/2)|. Applying Weyl’s inequality maxj |λ′
j −λj| ≤∥Eψ∥2 ≤∥Eψ∥∞=
maxu
P
v∼u |(Eψ)uv| yields (19). Applying the Hoffman–Wielandt inequality P
j(λ′
j −λj)2 ≤
∥Eψ∥2
F = 2 P
e∈E 4w2
e sin2(g
∆θe/2) yields (20).
Part (c). The matrix determinant lemma gives det(Lθ + wbϕb∗
ϕ) = det(Lθ)(1 + w b∗
ϕGθbϕ),
which is (21). The Sherman–Morrison formula gives
Lθ(ϕ)−1 = Gθ −
w Gθbϕb∗
ϕGθ
1 + w b∗
ϕGθbϕ
,
and taking the trace using tr(Gθbϕb∗
ϕGθ) = b∗
ϕG2
θbϕ = q2(ϕ) gives (22). Writing (Gθ)uv =
|(Gθ)uv|eiγ with γ = arg((Gθ)uv) ≡−arg((Gθ)vu) (mod 2π) (since Gθ is Hermitian), we have
q(ϕ) = (Gθ)uu + (Gθ)vv −2|(Gθ)uv| cos(ϕ + γ).
When |(Gθ)uv| > 0, cos(ϕ + γ) attains its unique maximum +1 at ϕal ≡−γ ≡arg((Gθ)vu)
(mod 2π), giving q(ϕal) = ρθ(u, v)2, and its unique minimum −1 at ϕ∗≡π −γ ≡arg((Gθ)vu)+π
(mod 2π), giving q(ϕ∗) = (Gθ)uu + (Gθ)vv + 2|(Gθ)uv| = ρθ(u, v)2 + 4|(Gθ)uv|. Substituting
into (21) yields (23).
Remark 4.2 (Metric vs. Squared Effective Resistance). In the unfrustrated case θ = 0, classical
effective resistance Reff(u, v) = (L+
0 )uu + (L+
0 )vv −2(L+
0 )uv itself satisfies the triangle inequality
via the discrete maximum principle, in addition to its square root
p
Reff(u, v) being Euclidean.
In the magnetic setting, the T-orbit quotient argument in Theorem 4.1(a) guarantees the triangle
inequality for ρθ(u, v) unconditionally for every Gθ ≻0, without requiring real-valued harmonic
potentials.
8


5
Strict Discrete Kato Diamagnetic Domination and Odd-Cycle
Non-Bipartiteness Gaps
We now connect magnetic Laplacians back to classical unweighted and weighted graphs via
diamagnetic domination and π-flux mirror symmetry. For any non-bipartite connected graph
G = (V, E, w), define for every vertex v ∈V its odd-cycle resistance
Rodd(v) := min
(C,P)
Rcyc(C)
4
+ R(P)

,
(24)
where the minimum runs over all odd simple cycles C ⊆G and all simple paths P from v to
V (C) meeting V (C) only at their terminal endpoint (with R(P) = 0 if v ∈V (C)).
Theorem 5.1 (Strict Kato Diamagnetic Domination, Determinant Inequality, and Odd-Cycle
Gap). Let (G, w, θ) be a finite connected weighted magnetic graph.
(a) (Discrete Kato Heat and Resolvent Domination.) For all t ≥0, all m > 0, and all u, v ∈V ,
(e−tLθ)uv
 ≤(e−tL0)uv,

 (Lθ + mIn)−1
uv
 ≤
 (L0 + mIn)−1
uv.
(25)
(b) (Strict Fredholm Determinant Inequality.) For every m > 0,
det(Lθ + mIn) ≥det(L0 + mIn),
(26)
with strict inequality for every m > 0 if and only if (G, w, θ) is frustrated.
(c) (π-Mirror Symmetry and Topological Odd-Cycle Non-Bipartiteness Gap Bound.) Shifting
every edge potential by π (mod 2π) (which preserves skew-symmetry in R/2πZ since π ≡−π
(mod 2π)) yields the exact operator identity
Lθ+π = 2In −Lθ.
(27)
In particular, taking θ = 0 (so θ + π ≡π (mod 2π) on every oriented edge), the non-
bipartiteness spectral gap 2 −λmax(L0) of any connected non-bipartite weighted graph (G, w)
equals λ1(Lπ) and satisfies the purely topological lower bound
2 −λmax(L0) = λ1(Lπ) ≥
 X
v∈V
dvRodd(v)
!−1
,
(28)
where on every arbitrarily weighted odd cycle C2k+1, (Lπ(C2k+1)−1)vv = Rcyc(C2k+1)/4
holds exactly for every v ∈V (C2k+1).
Proof. Part (a). Fix α > dmax := maxv∈V dv and set P0 := αIn −L0 and Pθ := αIn −Lθ. Then
(P0)uu = (Pθ)uu = α −du > 0, and for u ̸= v, |(Pθ)uv| = (P0)uv ≥0. By induction on k ≥0, for
all u, v ∈V ,
|(P k
θ )uv| ≤
X
w∈V
|(P k−1
θ
)uw| |(Pθ)wv| ≤
X
w∈V
(P k−1
0
)uw(P0)wv = (P k
0 )uv.
Summing the exponential series e−tLθ = e−αt P∞
k=0
tk
k!P k
θ entrywise gives |(e−tLθ)uv| ≤(e−tL0)uv
for all t ≥0. Multiplying by e−mt and integrating over t ∈[0, ∞) using (Lθ + mIn)−1 =
R ∞
0 e−mte−tLθ dt establishes the second inequality in (25).
Part (b). Setting u = v in (25) and noting that ((Lθ + µIn)−1)vv > 0 for all µ > 0, we
obtain tr((Lθ + µIn)−1) ≤tr((L0 + µIn)−1) for all µ > 0. Define f(µ) := ln det(Lθ + µIn) −
9


ln det(L0 + µIn). Then f′(µ) = tr((Lθ + µIn)−1) −tr((L0 + µIn)−1) ≤0 for all µ > 0, while
limM→∞f(M) = limM→∞ln det(In+M−1Lθ)
det(In+M−1L0) = 0. Therefore
f(m) = −
Z ∞
m
f′(µ) dµ ≥0 =⇒det(Lθ + mIn) ≥det(L0 + mIn).
If (G, w, θ) is unfrustrated, Lθ is unitarily similar to L0 and equality holds. Conversely, if
(G, w, θ) is frustrated, let C = (v0, v1, . . . , vk−1, v0) be a frustrated simple cycle with Φ(C) ̸≡0
(mod 2π). Expanding (P k
θ )v0v0 as a sum over all closed walks of length k based at v0 (including
self-loops of weight α −du > 0), two distinct walks contribute: the stationary self-loop walk
contributing (α −dv0)k > 0 (strictly positive real), and the simple cycle traversal C contributing
(Qk−1
j=0 wvjvj+1)eiΦ(C) /∈R≥0. By the strict complex triangle inequality (|a+b| < |a|+|b| whenever
a > 0 and b /∈R≥0), we have |(P k
θ )v0v0| < (P k
0 )v0v0 strictly. Hence (e−tLθ)v0v0 < (e−tL0)v0v0 for
all t > 0, so ((Lθ + µIn)−1)v0v0 < ((L0 + µIn)−1)v0v0 for all µ > 0, yielding f′(µ) < 0 strictly for
all µ > 0 and therefore det(Lθ + mIn) > det(L0 + mIn) strictly.
Part (c). Replacing every θuv by θuv + π negates every off-diagonal entry of Lθ while
leaving its diagonal D unchanged; hence Lθ+π = 2D −Lθ. Left- and right-multiplying by D−1/2
yields Lθ+π = 2In −Lθ.
Setting θ = 0 gives Lπ = 2In −L0, so λ1(Lπ) = 2 −λmax(L0).
Under the constant potential θ ≡π, the holonomy of any simple cycle C of length ℓis
Φ(C) ≡ℓπ (mod 2π), so sin2(Φ(C)/2) = 1 if ℓis odd and 0 if ℓis even. Thus the frustrated
cycles of (G, w, π) are precisely the odd simple cycles of G, with Rmag(C) = Rcyc(C)/4 and
Rfrust(v) = Rodd(v). Applying Theorem 2.2(a) and (12) yields (28) and the exact odd-cycle
identity (Lπ(C2k+1)−1)vv = Rcyc(C2k+1)/4.
Remark 5.2 (Concrete Scaling on Odd Cycles and Odd Lollipops). On an unweighted odd cycle
C2k+1 (n = 2k + 1, dv = 2, Rodd(v) = n/4), (28) immediately gives 2 −λmax(L0(Cn)) ≥2/n2
(compared with the exact value 1−cos(π/n) = π2
2n2 +O(n−4), within a constant factor π2/4 ≈2.47
for all odd n ≥3). Unlike global Cheeger-type non-bipartiteness inequalities [10, 6], (28) requires
no cut optimization and explicitly penalizes long bipartite tails attached to an odd cycle via the
additive series resistance R(P).
6
Computational Verification and Benchmarks
All identities and inequalities in Theorems 2.2–5.1 were tested numerically in double precision
(float64) via our reproducible verification suite across 291 weighted magnetic graph instances
spanning arbitrarily weighted cycles (k = 3, . . . , 18), weighted lollipops, connected Erdős–Rényi
multi-cycle networks (n = 5, . . . , 16), odd cycles (2k + 1 = 3, . . . , 13), and 2D periodic magnetic
tori (4 × 4, 5 × 5, 6 × 6).
Figure 1 illustrates the exact frustration sandwich and second-order-tight Hodge ceiling: on
the weighted 8-cycle in panel (a) (Rcyc(C8) = 7.413, wmin = 0.7), the Theorem 2.2(c) lower
bound (red dashed, 0.0674 at Φ = π) and the Theorem 3.1(c) Hodge ceiling (green dash-dot,
0.1664 at Φ = π) pinch the exact ground state λ1(Lθ) (blue solid, 0.1567 at Φ = π) with
asymptotic ratio 1 as Φ →0, while the looser spanning-tree upper bound (purple dotted) reaches
0.3500 at Φ = π; on the multi-cycle 10-vertex graph in panel (b), both the sin2 and quadratic
Hodge ceilings match λ1(Ltθ) to order t2 at the origin.
Figure 2 displays the two geometric phenomena from Theorems 4.1(c) and 5.1(c): panel (a)
verifies the exact phase dependence of rank-1 magnetic edge insertion on an 8-vertex frustrated
network, with the minimum determinant gain occurring at the aligned phase ϕal = arg(Gvu)
(where q(ϕal) = ρθ(u, v)2) and the unique maximum at the anti-aligned phase ϕ∗= ϕal + π;
panel (b) shows the logarithmic scaling of the exact non-bipartiteness gap 2 −λmax(L0) versus
the Theorem 5.1(c) topological lower bound on unweighted odd cycles C2k+1 and odd lollipops
L(2k + 1, 2) for 2k + 1 ∈{3, 5, . . . , 19}.
10


Table 1: Summary of numerical verification across 291 weighted magnetic graph benchmarks
(seed 20261129). All inequalities hold with zero violations up to float64 rounding.
Result
Verified Quantity / Margin
Instances
Observed Value
Thm. 2.2(a)
max |(Lθ(C)−1)vv −Rmag(C)| (k = 3 . . . 18)
64
1.95 × 10−10
Thm. 2.2(b)
max |(Lθ(C ∪P)−1)vv −(Rmag(C) + R(P))|
20
1.82 × 10−12
Thm. 2.2(c)
min(Rfrust(v) −(L−1
θ )vv)
60
−8.88 × 10−16
Thm. 2.2(c)
min(λ1(Lθ) −(P
Rfrust)−1) / min(tree UB −λ1)
60
+0.1345 / +0.1840
Thm. 2.2(c)
min(λ1(Lθ) −(P
dvRfrust)−1) / min(UB −λ1)
60
+0.0303 / +0.0320
Thm. 3.1(a)
max rel. err. of 1
2 ¨λ1(0) = 1
n∥Pcyc,W θ∥2
W (ε = 10−4)
50
5.87 × 10−7
Thm. 3.1(b)
max abs. err. of persistent-current derivative (16)
50
1.00 × 10−8
Thm. 3.1(c)
min( t2
n ∥Pcyc,W θ∥2
W −λ1(Ltθ))
50
+2.48 × 10−11
Thm. 3.1(a)
max pure-gauge residual (∥Pcyc,W θ∥2
W , λ1)
50
1.61 × 10−14
Thm. 4.1(a)
min distinct-triple slack ρθ(u, v) + ρθ(v, w) −ρθ(u, w)
40
+0.2716
Thm. 4.1(a)
max gauge invariance error of ρθ
40
3.33 × 10−16
Thm. 4.1(b)
min Weyl slack (19) / Hoffman–Wielandt slack (20)
40
+0.2498 / +0.2793
Thm. 4.1(c)
max rel. err. Sherman–Morrison det. (21) / trace (22)
40
1.34 × 10−15 / 9.61 × 10−16
Thm. 5.1(a)
min Kato heat slack / resolvent slack (25)
48
+6.77 × 10−7 / +8.53 × 10−5
Thm. 5.1(b)
min det(Lθ + mI)/ det(L0 + mI) (strictly > 1)
48
1.0238
Thm. 5.1(c)
max ∥Lθ+π −(2I −Lθ)∥∞/ odd-cycle Green’s err.
48
8.88 × 10−16 / 1.73 × 10−14
Thm. 5.1(c)
min((2 −λmax(L0)) −(P
dvRodd(v))−1)
48
+0.0408
Thm. 2.2(c)
2D magnetic tori (4 × 4, 5 × 5, 6 × 6; 3 fluxes; all bounds hold)
9
9/9 passed
0.2
0.4
0.6
0.8
1.0
Cycle magnetic flux Φ/π
0.00
0.05
0.10
0.15
0.20
0.25
0.30
0.35
Ground-state eigenvalue λ1(Lθ)
(a) Exact Frustration Sandwich on Weighted C8
Exact λ1(Lθ(C8))
Thm. 2.2 lower: 4sin2 (Φ/2)
nRcyc
Thm. 3.1 Hodge ceiling: 1
n‖Pcyc, Wθ‖2
W
Thm. 2.2 tree upper: 4wmin
n
sin2 (Φ/2)
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
Flux amplitude scaling t
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
Ground-state eigenvalue λ1(Ltθ)
(b) Second-Order-Tight Hodge Curvature & Ceiling
Exact λ1(Ltθ) (n = 10 graph)
Hodge sin2  ceiling: 4
n∑
e
wesin2 (t ̃θe/2)
Quadratic ceiling: t2
n‖Pcyc, Wθ‖2
W
Figure 1: (a) Exact ground-state eigenvalue λ1(Lθ) (blue solid, 0.1567 at Φ = π) on a weighted
8-cycle (Rcyc = 7.413, wmin = 0.7) versus flux Φ/π, pinched tightly between the Theorem 2.2(c)
lower bound (red dashed, 0.0674 at Φ = π) and the Theorem 3.1(c) Hodge ceiling (green dash-dot,
0.1664 at Φ = π), below the spanning-tree upper bound (purple dotted, 0.3500 at Φ = π).
(b) Flux-amplitude sweep t 7→λ1(Ltθ) on a 10-vertex multi-cycle weighted graph confirming
second-order tightness of the Hodge curvature and global flux ceilings at t = 0.
11


−1.00 −0.75 −0.50 −0.25
0.00
0.25
0.50
0.75
1.00
Phase offset (ϕ −ϕal)/π
1.3
1.4
1.5
1.6
1.7
Determinant amplification ratio
(a) Rank-1 Edge Insertion & Anti-Aligned Optimality
det(Lθ + wbϕb *
ϕ )/det(Lθ)
Aligned ϕal = arg(Gvu) (min)
Anti-aligned ϕ * = ϕal + π (max)
Trace reduction Δtr(L−1
θ )
4
6
8
10
12
14
16
18
Odd cycle length 2k + 1
10−2
10−1
Non-bipartiteness gap 2 −λmax(0)
(b) Topological Odd-Cycle Non-Bipartiteness Gap Bound
Exact 2 −λmax(0) on C2k + 1
Thm. 5.1 lower on C2k + 1 (2/n2)
Exact 2 −λmax(0) on lollipop L(2k+1, 2)
Thm. 5.1 lower on L(2k+1, 2)
0.025
0.050
0.075
0.100
0.125
0.150
0.175
0.200
Total resistance drop Δtr(L−1
θ )
Figure 2: (a) Exact determinant amplification ratio (21) and trace reduction (22) under rank-1
magnetic edge insertion on an 8-vertex frustrated graph as a function of (ϕ −ϕal)/π, peaking
uniquely at the anti-aligned phase ϕ∗= ϕal + π. (b) Exact non-bipartiteness spectral gap
2 −λmax(L0) and Theorem 5.1(c) odd-cycle lower bound on odd cycles C2k+1 and odd lollipops
L(2k + 1, 2).
12


7
Limitations and Reproducibility
Honest scope and limitations.
All four theorems apply to finite connected weighted
undirected graphs with positive edge weights and scalar U(1) edge phases.
We note two
structural connections and limitations. First, Theorems 2.2(a)–(b) and 5.1(b) can alternatively
be derived combinatorially from Kenyon’s cycle-rooted spanning forest (CRSF) determinant
expansion [5], whereas our proofs operate directly via variational Dirichlet minimization and
shifted-walk comparison. Second, on dense high-girth graphs or 2D magnetic tori with many
frustrated plaquettes (e.g., on the unweighted 6 × 6 torus at plaquette flux Φ = π, where
λ1 = 1.1716 vs. single-plaquette bound 1/36 ≈0.0278, or at Φ = π/2, where λ1 = 0.8847 vs.
single-plaquette bound 1/72 ≈0.0139), the vertex-wise trace bound λ−1
1
≤tr(L−1
θ ) ≤P
v Rfrust(v)
loses a factor scaling with n (and Θ(n2) on dense graphs such as complete graphs Kn, where
2 −λmax(L0) = (n −2)/(n −1) while single-triangle resistance yields 4/(3n(n −1))), because it
replaces the n eigenvalues of Lθ by a single worst-case mode and discards parallel multi-cycle
resistance paths. Moreover, computing the exact minimum Rfrust(v) over all simple cycles
for arbitrary edge phases can be combinatorially expensive on large general graphs, though
any admissible cycle-path pair (C, P) still provides a valid certified upper bound on (L−1
θ )vv.
Extending Theorem 2.2 to multi-cycle parallel-series bounds or non-Abelian SU(N) connection
Laplacians, and extending Theorem 3.1 to integer mod-2π cohomology minimization, remain
open directions. Likewise, while Theorem 4.1(a) establishes the triangle inequality for ρθ, whether
ρ2
θ itself satisfies a triangle inequality on general frustrated graphs is not claimed here.
Reproducibility.
All verification scripts, unit tests, figure generators, and JSON bench-
mark artifacts are archived under the MIT license at https://github.com/lluiseriksson/
magnetic-laplacian-frustration-geometry. Running pytest reproduces all 291 benchmark
checks and both vector figures deterministically under seed 20261129.
References
[1] A. S. Bandeira, A. Singer, and D. A. Spielman, A Cheeger inequality for the graph connection
Laplacian, SIAM J. Matrix Anal. Appl. 34 (2013), no. 4, 1611–1630.
[2] G. Berkolaiko, Nodal count of graph eigenfunctions via magnetic perturbation, Anal. PDE 6
(2013), no. 5, 1213–1233.
[3] F. R. K. Chung, Spectral Graph Theory, CBMS Regional Conference Series in Mathematics,
vol. 92, American Mathematical Society, Providence, RI, 1997.
[4] J. Dodziuk and V. Mathai, Kato’s inequality and asymptotic spectral properties for discrete
magnetic Laplacians, in The Ubiquitous Heat Kernel, Contemp. Math., vol. 398, Amer. Math.
Soc., 2006, pp. 69–81.
[5] R. Kenyon, Spanning forests and the vector bundle Laplacian, Ann. Probab. 39 (2011), no. 5,
1983–2017.
[6] C. Lange, S. Liu, N. Peyerimhoff, and O. Post, Frustration index and Cheeger inequalities
for discrete and continuous magnetic Laplacians, Calc. Var. Partial Differential Equations
54 (2015), no. 4, 4165–4196.
[7] E. H. Lieb and M. Loss, Fluxes, Laplacians, and Kasteleyn’s theorem, Duke Math. J. 71
(1993), no. 2, 337–363.
[8] B. Simon, Kato’s inequality and the comparison of semigroups, J. Funct. Anal. 32 (1979),
no. 1, 97–101.
13


[9] D. A. Spielman and N. Srivastava, Graph sparsification by effective resistances, SIAM J.
Comput. 40 (2011), no. 6, 1913–1926.
[10] L. Trevisan, Max cut and the smallest eigenvalue, SIAM J. Comput. 41 (2012), no. 6,
1769–1786.
14
