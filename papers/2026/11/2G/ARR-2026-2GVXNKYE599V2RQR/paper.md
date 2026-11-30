# Non-Asymptotic Spectral Graph Theory and Extremal Combinatorics: Asymmetric Irregular Expander Mixing, Three-Node Shorting Effective Resistance, Finite-Diameter Alon-Boppana, and Spectral Triangle Supersaturation

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical Source of Truth:** `paper.pdf` (9 pages)

**Verification Repository:** https://github.com/lluiseriksson/spectral-graph-extremal-geometry (`v1.0.0`)

---

Non-Asymptotic Spectral Graph Theory and Extremal
Combinatorics: Asymmetric Irregular Expander
Mixing, Three-Node Shorting Effective Resistance,
Finite-Diameter Alon–Boppana, and Spectral Triangle
Supersaturation
Lluis Eriksson
Independent Researcher, ¨Ostersund, Sweden
editor@airr.science
November 29, 2026
Abstract
We present four self-contained, explicit, non-asymptotic quantitative theorems across spec-
tral graph theory, electrical network geometry, expansion, and extremal combinatorics, com-
bining streamlined proofs of classical pillars with explicit constant sharpenings and equal-
ity characterizations.
First, for general irregular weighted graphs G = (V, E, w) with nor-
malized adjacency eigenvalues 1 = µ1 ≥µ2 ≥· · · ≥µn ≥−1, we record the asymmet-
ric two-sided irregular Expander Mixing Lemma µn vol(S)(1 −vol(S)
vol(G)) ≤e(S, S) −vol(S)2
vol(G) ≤
µ2 vol(S)(1 −vol(S)
vol(G))—strictly tighter than the symmetric max(|µ2|, |µn|) ceiling whenever
0 ≤µ2 < |µn| and 0 < vol(S) < vol(G)—together with the volume-weighted Hoffman
independent-set ceiling and normalized chromatic floor χ(G) ≥1 + (−µn)−1 (Theorem 2.1).
Second, via an exact four-line Dirichlet-energy restriction, we prove the piecewise three-node
shorting effective-resistance lower bound Reff(u, v) ≥du+dv−2wuv
dudv−w2uv
for du + dv > 2wuv (and w−1
uv
on K2), attained exactly on Kn, on the two left vertices of K2,m, and on K2 (improving the
spectral floor 2/λn by 22.5× on a 45-vertex hub graph), paired with the leverage-score spanning-
tree survival law τ(G \ e) = (1 −ℓe)τ(G) and the sharp uniform all-pairs resistance-inflation
ceiling RG\e
eff (u, v) ≤(1−ℓe)−1RG
eff(u, v) (Theorem 3.1). Third, for completeness we include self-
contained proofs of Nilli’s finite-diameter Alon–Boppana floor λ2(G) ≥2
√
d −1−2√d−1−1
k
(k =
⌊(diam(G) −2)/2⌋) for connected d-regular graphs (d ≥3, D ≥4) and the weighted Cheeger–
Buser conductance sandwich h(G)2
2
≤1 −µ2 ≤2h(G) (Theorem 4.1). Fourth, we prove Niki-
forov’s spectral Tur´an bound λ1(G) ≤
p
2m(1 −1/ω(G)) in two lines from Motzkin–Straus, and
establish a strictly sharper spectral supersaturation triangle floor t(G) ≥1
6(λ3
1 −(2m −λ2
1)3/2)
that strictly dominates the classical Bollob´as–Nikiforov bound 1
3λ1(λ2
1 −m) across the entire
super-Mantel regime √m < λ1 <
√
2m, improving the near-Mantel leading coefficient by the
exact factor 3/2 and capturing 95.3% of exact triangles on K12,12 + 45 (Theorem 5.1). All
results are deterministically verified in an MIT-licensed Python suite.
1
Introduction and Scope
Quantitative spectral graph theory connects combinatorial structure to linear-algebraic invariants
through four classical pillars: the Expander Mixing Lemma and Hoffman’s ratio bound [1, 2], elec-
trical effective resistance and Kirchhoff’s matrix-tree theory [3], the Alon–Boppana and Cheeger–
Buser expansion bounds [4, 1], and extremal Tur´an–Motzkin–Straus spectral bounds [5, 6]. Four
recurring quantitative loosenesses appear in standard formulations: (i) symmetric EML bounds
max(|µ2|, |µn|) inflate internal-edge ceilings on near-bipartite graphs where |µn| ≫µ2, while unnor-
malized Hoffman chromatic bounds degrade in the presence of high-degree hubs; (ii) the spectral
1


effective-resistance floor 2/λn collapses on irregular graphs with large maximum degree; (iii) asymp-
totic Alon–Boppana statements omit explicit finite-diameter remainders; and (iv) Mantel/Tur´an
thresholds certify zero triangles at λ1 ≤√m without quantifying how many triangles must appear
once λ1 > √m.
Sections 2–5 establish four completely explicit, self-contained non-asymptotic theorems ad-
dressing all four regimes, followed by deterministic numerical verification in Section 6 (https:
//github.com/lluiseriksson/spectral-graph-extremal-geometry, tag v1.0.0).
2
Asymmetric Irregular Expander Mixing and Normalized Hoff-
man Bounds
Let G = (V, E, w) be a finite undirected graph on n ≥2 vertices with symmetric nonnegative
weights Auv = wuv ≥0, zero diagonal (Auu = 0), strictly positive degrees du := P
v Auv > 0,
degree matrix D = diag(d1, . . . , dn), total volume vol(G) := P
u∈V du, subset volume vol(S) :=
P
u∈S du, and internal edge weight e(S, S) := P
u,v∈S Auv (counting each undirected edge inside S
twice). The normalized adjacency matrix M := D−1/2AD−1/2 is real symmetric with eigenvalues
1 = µ1 ≥µ2 ≥· · · ≥µn ≥−1 and top unit eigenvector ϕ1 := D1/21/
p
vol(G).
Theorem 2.1 (Asymmetric Irregular EML, Volume-Weighted Hoffman, and Normalized Chro-
matic Floor). Let G = (V, E, w) have n ≥2 vertices, no isolated vertices, and E ̸= ∅(so µn < 0).
(a) Asymmetric Two-Sided Irregular Expander Mixing. For every vertex subset S ⊆V ,
µn vol(S)

1 −vol(S)
vol(G)

≤e(S, S) −vol(S)2
vol(G)
≤µ2 vol(S)

1 −vol(S)
vol(G)

.
(1)
In particular, for every nontrivial subset S (0 < vol(S) < vol(G)), whenever 0 < µ2 < |µn| the
upper bound in (1) strictly improves the symmetric ceiling max(|µ2|, |µn|) vol(S)(1−vol(S)
vol(G)) by
the exact finite factor |µn|/µ2 > 1, while if µ2 = 0 < |µn| (e.g. complete bipartite graphs Ka,b
with a + b ≥3) the upper bound collapses to 0.
(b) Volume-Weighted Irregular Hoffman Ceiling and Normalized Chromatic Floor.
Every independent set I ⊆V (e(I, I) = 0) satisfies
vol(I)
vol(G) ≤
−µn
1 −µn
.
(2)
Consequently, the chromatic number χ(G) of any weighted graph G with E ̸= ∅and no isolated
vertices obeys
χ(G) ≥1 +
1
−µn
,
(3)
with exact equality on every unweighted complete graph Kn (µn = −
1
n−1, χ = n) and ev-
ery nonempty bipartite graph (µn = −1, χ = 2). Note that (3) and unnormalized Hoffman
1 + λ1/(−λn) coincide on regular graphs and are incomparable in general, though (3) can
substantially improve unnormalized Hoffman on hub-skewed irregular graphs.
Proof. (a) Let x := D1/21S ∈Rn. Then ∥x∥2
2 = vol(S), ⟨x, ϕ1⟩= vol(S)/
p
vol(G), and x⊤Mx =
1⊤
S A1S = e(S, S). Decomposing x = ⟨x, ϕ1⟩ϕ1 + x⊥with x⊥⊥ϕ1 gives
∥x⊥∥2
2 = ∥x∥2
2 −⟨x, ϕ1⟩2 = vol(S)

1 −vol(S)
vol(G)

,
e(S, S) −vol(S)2
vol(G) = x⊤
⊥Mx⊥.
Since Mϕ1 = ϕ1 and x⊥⊥ϕ1, the Rayleigh–Ritz theorem yields µn∥x⊥∥2
2 ≤x⊤
⊥Mx⊥≤µ2∥x⊥∥2
2,
proving (1).
2


(b) Because tr(M) = 0 and µ1 = 1, we have µn < 0.
Setting S = I with e(I, I) = 0
in the left inequality of (1) gives −vol(I)2
vol(G) ≥µnvol(I)(1 −vol(I)
vol(G)). If vol(I) = 0, (2) is trivial;
otherwise dividing by vol(I) > 0 and rearranging (1 −µn) vol(I)
vol(G) ≤−µn yields (2).
For any
proper k-coloring V = I1 ⊔· · · ⊔Ik into independent sets, summing (2) over j = 1, . . . , k gives
1 = Pk
j=1
vol(Ij)
vol(G) ≤k −µn
1−µn , hence k ≥1−µn
−µn = 1 +
1
−µn .
3
Three-Node Shorting Effective Resistance and Leverage Edge
Deletion
Let G = (V, E, w) be a connected weighted graph on n ≥2 vertices with positive edge weights
we > 0, combinatorial Laplacian L = D −A = P
e∈E webeb⊤
e (where be = eu −ev for e =
{u, v}), eigenvalues 0 = λ1 < λ2 ≤· · · ≤λn, Moore–Penrose pseudoinverse L+, effective resistance
RG
eff(u, v) := (eu −ev)⊤L+(eu −ev), edge leverage score ℓe := weRG
eff(e) ∈(0, 1], and weighted
spanning-tree sum τ(G) := P
T
Q
e∈T we = 1
n
Qn
i=2 λi(L) (Kirchhoff’s Matrix-Tree theorem).
Theorem 3.1 (Three-Node Shorting Resistance Floor and Leverage Edge-Deletion Stability). Let
G = (V, E, w) be connected with n ≥2.
(a) Exact Three-Node Shorting Effective-Resistance Floor.
For every pair of distinct
vertices u ̸= v with direct edge weight wuv ≥0 (wuv = 0 if {u, v} /∈E),
RG
eff(u, v) ≥



w−1
uv ,
du = dv = wuv,
du + dv −2wuv
dudv −w2uv
,
du + dv > 2wuv,
(4)
with equality iff the unit-potential harmonic function ϕ∗(ϕ∗
u = 1, ϕ∗
v = 0, (Lϕ∗)z = 0 for
z /∈{u, v}) is constant on V \ {u, v}—attained identically for every pair on Kn ( 2
n), for the
two left vertices of K2,m ( 2
m), and for every single-edge graph K2.
(b) Exact Spanning-Tree Survival and Uniform All-Pairs Resistance-Inflation Ceil-
ing. Let e = {a, b} ∈E be any non-bridge edge (equivalently ℓe = weRG
eff(e) < 1), and let G\e
denote the graph obtained by deleting e. Then
τ(G \ e) = (1 −ℓe) τ(G),
(5)
and every pair of vertices u, v ∈V obeys the exact Sherman–Morrison update and uniform
inflation ceiling
RG\e
eff (u, v) = RG
eff(u, v) + we
 (eu −ev)⊤L+be
2
1 −ℓe
≤RG
eff(u, v)
1 −ℓe
,
(6)
with exact equality in the upper bound at (u, v) = (a, b).
Proof. (a) By Dirichlet’s principle, RG
eff(u, v)−1 = min{ϕ⊤Lϕ : ϕ ∈Rn, ϕu = 1, ϕv = 0}, attained
uniquely by the harmonic potential ϕ∗. (Proof of this variational identity: ϕ⊤Lϕ = (ϕ−¯ϕ1)⊤L(ϕ−
¯ϕ1), and minimizing z⊤Lz subject to b⊤
uvz = 1 via KKT gives Lz = λbuv, z = λL+buv + c1,
λ = (b⊤
uvL+buv)−1 = RG
eff(u, v)−1, and z⊤Lz = λ.) Restricting the minimization to potentials
taking a constant value c ∈R on all of V \ {u, v} (with ϕu = 1, ϕv = 0) can only increase the
minimum:
RG
eff(u, v)−1 ≤min
c∈R
h
wuv(1 −0)2 + (du −wuv)(1 −c)2 + (dv −wuv)(0 −c)2i
.
Set a := du −wuv ≥0 and b := dv −wuv ≥0. If a + b = 0, the graph is K2 and RG
eff(u, v) = w−1
uv .
If a + b > 0, the strictly convex quadratic q(c) = wuv + a(1 −c)2 + bc2 is uniquely minimized at
3


c∗=
a
a+b with minimum value q(c∗) = wuv + ab
a+b =
dudv−w2
uv
du+dv−2wuv > 0. Taking reciprocals proves (4),
with equality iff ϕ∗belongs to the restricted subspace, i.e. is constant on V \ {u, v}.
(b) Let Le := L −webeb⊤
e be the Laplacian of G \ e, both acting on the (n −1)-dimensional
subspace U := 1⊥where L|U is invertible with inverse L+|U.
Since be ∈U, on U we have
Le = L(I −weL+beb⊤
e ). By the matrix determinant lemma on U,
det(Le|U) = det(L|U)
 1 −web⊤
e L+be

= det(L|U)(1 −ℓe),
which by Kirchhoff’s theorem τ(G) = 1
n det(L|U) proves (5) (and confirms G \ e is connected iff
ℓe < 1). Applying the Sherman–Morrison inverse formula on U to Le|U = L|U −webeb⊤
e gives
L+
e = L+ + weL+beb⊤
e L+
1 −ℓe
.
Pre- and post-multiplying by (eu −ev) yields the exact identity in (6). Because L+ ⪰0, Cauchy–
Schwarz in the L+-semi-inner product gives
 (eu−ev)⊤L+be
2 ≤
 (eu−ev)⊤L+(eu−ev)

(b⊤
e L+be) =
RG
eff(u, v) RG
eff(e). Multiplying by we/(1 −ℓe) yields
RG\e
eff (u, v) ≤RG
eff(u, v)

1 +
ℓe
1 −ℓe

= RG
eff(u, v)
1 −ℓe
,
with equality when (eu −ev) = ±be, i.e. (u, v) = (a, b).
4
Finite-Diameter Alon–Boppana and Irregular Cheeger–Buser
Expansion
For an unweighted connected d-regular graph G = (V, E) (d ≥3) with adjacency eigenvalues
d = λ1 > λ2 ≥· · · ≥λn, let diam(G) := maxu,v∈V distG(u, v). For any connected weighted graph
G = (V, E, w) with normalized adjacency eigenvalues 1 = µ1 > µ2 ≥· · · ≥µn, define its Cheeger
conductance
h(G) :=
min
∅̸=S⊊V
P
u∈S, v /∈S Auv
min
 vol(S), vol(V \ S)
.
Theorem 4.1 (Finite-Diameter Alon–Boppana Floor (Nilli [4]) and Weighted Cheeger–Buser [1]).
(a) Finite-Diameter Alon–Boppana Floor. Let G be a connected d-regular graph (d ≥3)
with diameter D := diam(G) ≥4, and set k := ⌊(D −2)/2⌋≥1. Then
λ2(G) ≥2
√
d −1 −2
√
d −1 −1
k
.
(7)
(b) Irregular Weighted Cheeger–Buser Conductance Sandwich. Every connected weighted
graph G = (V, E, w) on n ≥2 vertices satisfies
h(G)2
2
≤1 −µ2(G) ≤2 h(G).
(8)
Proof. (a) Pick vertices u0, v0 ∈V at graph distance D ≥2k + 2, and pick any neighbors u1 ∼u0
and v1 ∼v0 so that the edges e1 = {u0, u1} and e2 = {v0, v1} have sets S(1)
j
:= {x : dist(x, e1) = j}
and S(2)
j
:= {x : dist(x, e2) = j} for 0 ≤j ≤k −1. Because dist(e1, e2) ≥D −2 ≥2k, the balls
B1 := Sk−1
j=0 S(1)
j
and B2 := Sk−1
j=0 S(2)
j
are disjoint and have no edges between them (any edge
{x, y} with x ∈B1, y ∈B2 would yield dist(e1, e2) ≤(k −1) + 1 + (k −1) = 2k −1 < 2k). Define
f1(x) := (d −1)−j/2 on S(1)
j
(0 ≤j ≤k −1) and 0 outside B1, and f2 identically on B2. For
4


f = f1, every vertex in S(1)
0
= {u0, u1} already has one neighbor in S(1)
0
and every vertex in S(1)
j
(j ≥1) has at least one neighbor in S(1)
j−1, so every vertex in S(1)
j
(0 ≤j ≤k −1) has at most
d −1 neighbors in S(1)
j+1. Hence |S(1)
j+1| ≤(d −1)|S(1)
j |, so the shell weights wj := |S(1)
j |(d −1)−j
are non-increasing: w0 ≥w1 ≥· · · ≥wk−1, implying wk−1 ≤1
k
Pk−1
j=0 wj = 1
k∥f1∥2
2. Since edges
inside the same shell contribute (f1(x) −f1(y))2 = 0, the combinatorial Laplacian quadratic form
satisfies
f⊤
1 Lf1 ≤
k−2
X
j=0
|S(1)
j |(d −1)
 (d −1)−j/2 −(d −1)−(j+1)/22 + |S(1)
k−1|(d −1)(d −1)−(k−1)
= (d −2
√
d −1)
k−2
X
j=0
wj + (d −1)wk−1 = (d −2
√
d −1)∥f1∥2
2 + (2
√
d −1 −1)wk−1
≤

d −2
√
d −1 + 2
√
d −1 −1
k

∥f1∥2
2,
and identically for f2. Choose c1, c2 > 0 so that g := c1f1 −c2f2 obeys ⟨g, 1⟩= 0. Because B1, B2
are disjoint with no connecting edges, g⊤Lg = c2
1f⊤
1 Lf1 + c2
2f⊤
2 Lf2 and ∥g∥2
2 = c2
1∥f1∥2
2 + c2
2∥f2∥2
2,
whence d −λ2(G) = λ2(L) ≤g⊤Lg/∥g∥2
2 ≤d −2
√
d −1 + 2
√
d−1−1
k
, proving (7).
(b) For the upper bound, let S attain h(G) with vol(S) ≤vol(V \ S) and test Lnorm := I −M
with z := D1/2(1S −vol(S)
vol(G)1) ⊥ϕ1:
1 −µ2 ≤z⊤(I −M)z
∥z∥2
2
=
P
u∈S,v /∈S Auv
vol(S)(1 −vol(S)/vol(G)) ≤2
P
u∈S,v /∈S Auv
vol(S)
= 2 h(G).
For the lower bound, let v2 be the unit eigenvector of M for µ2, set y := D−1/2v2, and shift y by its
weighted median m (so vol({u : yu > m}) ≤1
2vol(G) and vol({u : yu < m}) ≤1
2vol(G)). Splitting
x := y −m1 into x+ = max(x, 0) and x−= max(−x, 0) yields x⊤Lx ≥x⊤
+Lx+ + x⊤
−Lx−and
x⊤Dx = x⊤
+Dx+ + x⊤
−Dx−≥y⊤Dy (since ⟨y, D1⟩= ⟨v2,
p
vol(G)ϕ1⟩= 0). Since y is orthogonal
to D1, x is not identically zero; by the mediant inequality applied to x⊤
+Lx+ + x⊤
−Lx−≤x⊤Lx
and x⊤
+Dx+ + x⊤
−Dx−= x⊤Dx, replacing v2 by −v2 if necessary ensures w := x+ ̸= 0 obeys
w⊤Lw/(w⊤Dw) ≤x⊤Lx/(x⊤Dx) ≤1 −µ2, with vol(supp(w)) ≤1
2vol(G) and maxu wu = 1 by
scaling. Letting St := {u : w2
u > t} (t ∈[0, 1)), co-area summation gives
R 1
0 vol(St) dt = w⊤Dw
and
Z 1
0
|∂St| dt =
X
{u,v}∈E
Auv|w2
u −w2
v| =
X
{u,v}∈E
Auv|wu −wv|(wu + wv)
≤
s X
{u,v}∈E
Auv(wu −wv)2
s X
{u,v}∈E
Auv(wu + wv)2.
The first square root is
√
w⊤Lw, and since (wu+wv)2 ≤2(w2
u+w2
v), the second is at most
√
2w⊤Dw.
Because vol(St) ≤1
2vol(G) for every t ∈[0, 1), |∂St| ≥h(G)vol(St), so h(G) w⊤Dw ≤
R 1
0 |∂St| dt ≤
p
2(w⊤Lw)(w⊤Dw). Squaring gives h(G)2/2 ≤w⊤Lw/(w⊤Dw) ≤1 −µ2, proving (8).
5
Motzkin–Straus Spectral Tur´an and Triangle Supersaturation
Let G = (V, E) be a simple unweighted graph on n ≥2 vertices with m = |E| edges, clique number
ω(G) ≥1, triangle count t(G) (number of K3 subgraphs, so tr(A3) = 6t(G)), and adjacency
eigenvalues λ1 ≥λ2 ≥· · · ≥λn.
Theorem 5.1 (Spectral Tur´an Ceiling and Exact Spectral Supersaturation Triangle Floor). Let
G = (V, E) be a simple unweighted graph with n ≥2 vertices and m = |E| ≥1 edges.
5


(a) Motzkin–Straus and Nikiforov Spectral Tur´an Ceiling. Writing ∆n := {p ∈Rn
≥0 :
Pn
i=1 pi = 1}, we have maxp∈∆n p⊤Ap = 1 −
1
ω(G), and the spectral radius obeys
λ1(G) ≤
s
2m

1 −
1
ω(G)

,
(9)
with exact equality on every balanced complete r-partite graph (when r | n) and every complete
bipartite graph Ka,b (where ω = 2 and λ1 =
√
ab = √m).
In particular, since λ1(G) ≥
2m/n, (9) implies Tur´an’s theorem m ≤1
2(1 −
1
ω(G))n2 directly.
(b) Sharpened Spectral Supersaturation Triangle Floor. Every simple graph G satisfies
t(G) ≥λ1(G)3 −
 2m −λ1(G)23/2
6
.
(10)
Across the entire super-Mantel regime √m < λ1(G) <
√
2m, (10) is strictly positive and
strictly dominates the classical Bollob´as–Nikiforov spectral triangle bound [7],
λ3
1 −(2m −λ2
1)3/2
6
> 2λ1(λ2
1 −m)
6
(∀√m < λ1 <
√
2m),
(11)
improving the near-Mantel leading coefficient in s := λ2
1/m −1 ↓0 by the exact factor 3/2
(from 2s to 3s). Moreover, on Kn, the ratio of (10) to the exact count
 n
3

is 1 −Θ(n−3/2).
Proof. (a) On the compact simplex ∆n, let p∗∈∆n maximize f(p) := p⊤Ap with minimum
support size s := |supp(p∗)|. If two distinct vertices i, j ∈supp(p∗) are non-adjacent (Aij = 0), then
for t ∈[−p∗
i , p∗
j] the vector p(t) := p∗+t(ei−ej) ∈∆n satisfies f(p(t)) = f(p∗)+2t((Ap∗)i−(Ap∗)j)
(linear in t since Aii = Ajj = Aij = 0). Maximality at t = 0 forces (Ap∗)i = (Ap∗)j, so f(p(−p∗
i )) =
f(p∗) with strictly smaller support, a contradiction. Hence supp(p∗) is a clique of size s ≤ω(G),
on which f(p∗) = (P
i∈supp(p∗) p∗
i )2 −P
i∈supp(p∗)(p∗
i )2 = 1−∥p∗∥2
2 ≤1−1/s ≤1−1/ω(G); equality
1 −1/ω(G) is attained by the uniform distribution on a maximum clique.
Now let x ∈Rn
≥0 be a nonnegative unit Perron eigenvector of A (Ax = λ1x, ∥x∥2 = 1), and set
pi := x2
i , so p ∈∆n. Applying Cauchy–Schwarz over the 2m ordered edges ⃗E := {(i, j) : {i, j} ∈
E},
λ1(G)2 =

X
(i,j)∈⃗E
xixj


2
≤| ⃗E|
X
(i,j)∈⃗E
x2
i x2
j = 2m (p⊤Ap) ≤2m

1 −
1
ω(G)

,
proving (9). Since λ1(G) ≥1⊤A1
1⊤1 = 2m
n , squaring gives 4m2
n2 ≤2m(1−
1
ω(G)), i.e. m ≤1
2(1−
1
ω(G))n2.
(b) Since G is simple, Pn
i=1 λ2
i = tr(A2) = 2m, so Pn
i=2 λ2
i = 2m −λ2
1 ≥0. By monotonicity
of ℓp norms (∥· ∥3 ≤∥· ∥2),

n
X
i=2
λ3
i
 ≤
n
X
i=2
|λi|3 ≤
 n
X
i=2
λ2
i
!3/2
= (2m −λ2
1)3/2.
Substituting into 6t(G) = tr(A3) = λ3
1 + Pn
i=2 λ3
i gives (10).
To prove strict dominance (11)
over Bollob´as–Nikiforov [7] for √m < λ1 <
√
2m, write λ2
1 = m(1 + s) with s ∈(0, 1), so
2m −λ2
1 = m(1 −s). Dividing m3/2 (1 + s)3/2 −(1 −s)3/2
> 2m3/2s√1 + s by m3/2√1 + s > 0
reduces it to (1 + s) −(1 −s)
q
1−s
1+s > 2s, equivalently (1 −s)
 1 −
q
1−s
1+s

> 0, which holds
identically for every s ∈(0, 1). Expanding as s ↓0 gives (1 + s)3/2 −(1 −s)3/2 = 3s + O(s3) versus
2s√1 + s = 2s+O(s2), proving the exact factor-3/2 near-Mantel improvement. On Kn, λ1 = n−1
and 2m = n(n −1) give (n−1)3−(n−1)3/2
n(n−1)(n−2)
= 1 −Θ(n−3/2).
6


6
Computational Verification and Quantitative Benchmarks
All four theorems, exact attainments (K10, K2,6, K12,18, edge-deletion resistance inflation), and
both figures are deterministically verified in our MIT-licensed companion repository (https:
//github.com/lluiseriksson/spectral-graph-extremal-geometry, tag v1.0.0; pytest -q
passes all 4 test modules in 0.44 s using fixed NumPy seeds 20261280–20261281).
Explicit benchmark instances: (i) for Theorem 2.1(a), an irregular C5 blow-up with part sizes
(5, 7, 5, 7, 6) plus 4 chords sampled with NumPy default rng(20261280) (n = 30, µ2 = 0.3583,
µn = −0.7992, tested on 30 subsets sampled with seed 20261281); (ii) for Theorems 2.1(b), 3.1,
and 4.1(b), a 45-vertex hub-skewed graph formed by K5 on {0, . . . , 4} joined at vertex 0 to 20
vertex-disjoint triangles (hub degree 44, peripheral degrees 2, λn(L) = 45); (iii) for Theorem 4.1(a),
4-regular circulants Cn(1, 2) (n ∈[20, 120], diameters D ∈[5, 30]); and (iv) for Theorem 5.1(b),
K12,12 augmented by the first k ∈[0, 45] internal edges in lexicographic order {(i, j) : 0 ≤i <
j < 12} within the first bipartition class. At k = 3 (m = 147, λ1 = 12.286, t = 36), (10) yields
23.96 versus Bollob´as–Nikiforov 16.19 (1.480× higher); at k = 45 (m = 189, λ1 = 16.607, t =
620), (10) yields 591.02 (95.3%) versus Bollob´as–Nikiforov 480.35 (77.5%, 1.230× higher). Table 1
summarizes the benchmarks.
Table 1: Quantitative verification across Theorems 2.1–5.1 (repo v1.0.0).
Theorem
Explicit Graph Instance
Classical Baseline
New Theorem Bound
Exact / Empirical
Thm. 2.1(a–b)
C5 blow-up (n = 30); hub graph (n = 45)
Sym. µ = 0.799; unnorm. Hoff. 2.198
Asym. µ2 = 0.358 (2.23×); norm. 3.000
All 30 subsets inside; χ = 5
Thm. 3.1(a–b)
Hub graph (n = 45), pair (5, 7); delete (1, 2)
Spectral 2/λn = 0.0444
Shorting 1.000 (22.5×); τ ratio 0.600, infl. ≤1.667
R(5, 7) = 1.333; emp. 0.600, 1.667
Thm. 4.1(a–b)
Circulant C120(1, 2) (d = 4, D = 30); hub
Ramanujan 2
√
3 = 3.4641
Nilli/AB 3.2881; h2/2 = 0.031 ≤1 −µ2 ≤0.500
λ2 = 3.9863; 1 −µ2 = 0.2685
Thm. 5.1(a–b)
K12,12 + 45 lex. edges (k = 3 / k = 45)
Bollob´as–Nikiforov 16.19 / 480.35
Thm. 5.1(b) 23.96 (1.48×) / 591.02 (95.3%)
Exact t(G) = 36 / 620
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
0.9
Volume fraction ρ = vol(S)/vol(G)
−60
−40
−20
0
20
40
60
Internal-edge deviation
(a) Asymmetric vs. Symmetric Irregular EML (C5 blow-up)
Symmetric EML μ vol(S)(1 −ρ)
Thm. 2.1(a) asymmetric upper μ2 vol(S)(1 −ρ)
Thm. 2.1(a) lower μn vol(S)(1 −ρ)
Exact e(S, S) −vol(S)2/vol(G)
0
200
400
600
800
1000
Vertex pairs sorted by Reff(u, v)
0.0
0.2
0.4
0.6
0.8
1.0
1.2
Effective resistance
(b) Effective-Resistance Floors on Hub-Skewed Graph (n = 45)
Exact Reff(u, v)
Thm. 3.1(a) 3-node shorting floor
Spectral 2/λn = 0.0444
Figure 1: (a) Theorem 2.1(a): asymmetric irregular EML upper ceiling µ2 vol(S)(1−ρ) vs. classical
symmetric ceiling µ vol(S)(1−ρ) (2.23× tighter) on the 30-vertex C5 blow-up. (b) Theorem 3.1(a):
exact three-node shorting resistance floor across all 990 vertex pairs of the 45-vertex hub graph,
improving spectral 2/λn = 0.0444 by up to 22.5×.
7


5
10
15
20
25
30
Graph diameter D
1.0
1.5
2.0
2.5
3.0
3.5
4.0
Second eigenvalue λ2(G)
(a) Finite-Diameter Alon–Boppana Spectral Floor (d = 4)
Exact λ2(Cn(1, 2)) (d = 4)
Thm. 4.1(a) Nilli/AB 2√d −1 −2√d −1 −1
k
Ramanujan limit 2√3 = 3.4641
0
10
20
30
40
Added internal edges k above Mantel threshold
0
100
200
300
400
500
600
Triangle count t(G)
(b) Spectral Supersaturation on K12, 12 + k Internal Edges
Exact triangle count t(G)
Thm. 5.1(b) 
λ3
1 −(2m −λ2
1)3/2
6
 (strictly stronger)
Bollobás–Nikiforov 
2λ1(λ2
1 −m)
6
Figure 2: (a) Theorem 4.1(a): Nilli’s finite-diameter Alon–Boppana floor 2
√
d −1 −2
√
d−1−1
k
approaching 2
√
3 = 3.4641 across 4-regular circulants Cn(1, 2) (D ≤30). (b) Theorem 5.1(b):
sharpened spectral triangle floor
1
6(λ3
1 −(2m −λ2
1)3/2) strictly dominating Bollob´as–Nikiforov
1
3λ1(λ2
1 −m) across all k ∈[3, 45] lexicographic edges added to K12,12 (591.02 vs. 480.35 against
exact t(G) = 620).
8


7
Conclusion
We have established four self-contained, sharp, non-asymptotic theorems spanning asymmetric
irregular expander mixing and normalized Hoffman chromatic bounds, three-node shorting effective
resistance and leverage-score edge-deletion stability, finite-diameter Alon–Boppana and irregular
Cheeger–Buser expansion, and Motzkin–Straus spectral Tur´an bounds with quantitative triangle
supersaturation.
References
[1] F. R. K. Chung, Spectral Graph Theory, CBMS Regional Conference Series in Mathematics,
Vol. 92, American Mathematical Society, Providence, RI, 1997.
[2] N. Alon and J. H. Spencer, The Probabilistic Method, 4th ed., Wiley, Hoboken, NJ, 2016.
[3] P. G. Doyle and J. L. Snell, Random Walks and Electric Networks, Carus Mathematical Mono-
graphs, Vol. 22, Mathematical Association of America, 1984.
[4] A. Nilli, On the second eigenvalue of a graph, Discrete Math. 91 (1991), 207–210.
[5] T. S. Motzkin and E. G. Straus, Maxima for graphs and a new proof of a theorem of Tur´an,
Canad. J. Math. 17 (1965), 533–540.
[6] V. Nikiforov, Some inequalities for the largest eigenvalue of a graph, Combin. Probab. Comput.
11 (2002), 179–189.
[7] B. Bollob´as and V. Nikiforov, Cliques and the spectral radius, J. Combin. Theory Ser. B 97
(2007), 859–865.
9
