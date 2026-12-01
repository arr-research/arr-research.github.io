# Exact Four-Dimensional D_4 Color-0 Interaction-Graph Chromaticity (chi(G_1)=16), Universal Plaquette-Transitive Linearized Bianchi Defect-Energy Law with Non-Abelian K_4 Star Bounds, and Plaquette-Polymer Entropy vs. Hodge-1 Spectral Stiffness

EXACT FOUR-DIMENSIONAL D4 COLOR-0 INTERACTION-GRAPH
CHROMATICITY (χ(G1) = 16), UNIVERSAL PLAQUETTE-TRANSITIVE LINEARIZED
BIANCHI DEFECT-ENERGY LAW WITH NON-ABELIAN K4 STAR BOUNDS, AND
PLAQUETTE-POLYMER ENTROPY VS. HODGE-1 SPECTRAL STIFFNESS
LLUIS ERIKSSON
Abstract. Four-dimensional lattice Yang–Mills theory on the body-centered hypercubic (D4) lattice enjoys
exact O(k4) rotational isotropy, 3-colorable equilateral-triangle plaquettes permitting exact Color-0 block
decimation, and regular K4 tetrahedron Bianchi cells, yet the global combinatorial and spectral tradeoffs
governing multiscale decimation and large-field polymer suppression on D4 versus Z4 remain unquantified.
We prove three unconditional theorems resolving these structural invariants for every even torus size L ≥4.
First, integrating out the Color-0 sublattice I0 in the canonical 3-coloring E = I0 ⊔I1 ⊔I2 induces an
interaction graph G1 on Y = I1 ⊔I2 whose Color-0 stars form K16 cliques. Using the explicit direction-wise
parity coloring ϕd({x, x + d}) := (xa + xb) mod 2 for each root direction d = ea ± eb ∈D1 ∪D2, we prove
that ω(G1) = χ(G1) = 16, ω(G1[I1]) = χ(G1[I1]) = 8, and α(G1) = α(G1[I1]) = |E|/24 = L4/4, with every
color class intersecting every Color-0 star in exactly one link, while multi-star overlap collapses the regular
degrees to deg(G1) = 72 (40% below naive 8×15 = 120) and deg(G1[I1]) = 32 ( 3
7 below 8×7 = 56). Second,
for any finite connected plaquette-transitive 2-cell complex K = (V, E, F), we prove the universal linearized
Bianchi defect-energy law κBianchi(K) = P −1
p0,p0 = |F|/ rank(d1) = |F|/(|E| −|V | + 1 −b1(K)), yielding
32|V |
11|V |−3 →32
11 on D4 ( 4096
1405 at L = 4) versus
2L4
L4−1 →2 on Z4 ( 512
255 at L = 4). Proving the exact bivector
isotropy identity βD4 =
1
2 βZ4 = N/g2
0 for all N ≥2 reveals that the continuum-normalized linearized
defect-energy ratio is
8
11 < 1. In the full non-Abelian theory on any compact G ⊂U(N), the 3 disjoint-cap
regular K4 tetrahedra around every triangle prove ∑
T ∈StarK4 (T0) SW (UT ) ≥2SW (UT0), strictly exceeding
Z4’s bare 9
5 3-cube bound by 10
9 . Third, we prove analytically the exact link-graph clustering coeﬀicients
Clink(D4) =
72
210 =
12
35 >
56
190 =
28
95 = Clink(Z4), certify the Bethe-tree Fuss–Catalan entropy hierarchy
µBethe(∆) < e∆< e(∆+ 1) (showing only +0.052656 link-polymer entropy cost on D4 vs. +1.314646 on
vertex-sharing polymers due to ∆vert = 264 vs. 72), and prove the exact Hodge-1 arithmetic stiffness ratio
¯λ(D4)/¯λ(Z4) = 96/11
8
= 12
11 . All 24 certified rows across Tables 1–3 are verified by an ast-audited zero-float
Q/140-digit certifier (4/4 pytest) and a zero-axiom Lean 4.36.0 kernel.
1. Introduction
In four-dimensional constructive lattice Yang–Mills theory [7, 1], the body-centered hypercubic (D4) lattice
[2, 3] offers major geometric advantages over Z4: its 24-root coordination shell achieves exact O(k4) rotational
isotropy, its elementary plaquettes are equilateral triangles admitting a canonical 3-coloring E = I0 ⊔I1 ⊔I2
for exact single-step Color-0 link integration, and its minimal closed Bianchi surfaces are 4-triangle regular K4
tetrahedra rather than 6-square 3-cubes. Quantifying whether these local advantages translate into sharper
multi-step decoupling (Menz–Otto conditional log-Sobolev decimation [6]) and stronger Peierls / Kotecký–
Preiss large-field polymer suppression [5] requires exact control of three global invariants: the chromatic
and packing geometry of the post-decimation interaction graph G1, the linearized and non-Abelian Bianchi
defect-energy stiffness under physical continuum normalization, and the plaquette-polymer cluster entropy
versus Hodge-1 spectral stiffness.
We establish three unconditional theorems resolving all three questions:
(1) Theorem 2.1 (Exact 4D D4 Color-0 Interaction Graph G1): Proves ω(G1) = χ(G1) = 16,
ω(G1[I1]) = χ(G1[I1]) = 8, α(G1) = α(G1[I1]) = |E|/24, exact perfect-hitting-set partitioning of
every Color-0 star, and exact regular degrees deg(G1) = 72 and deg(G1[I1]) = 32 for every even
L ≥4.
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-6AA2NN2VZT9YQT4N v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
(2) Theorem 3.1 (Universal Plaquette-Transitive Bianchi Law and Non-Abelian K4 Star
Bound): Proves κBianchi(K) = |F|/ rank(d1) on any plaquette-transitive complex, proves exact
all-N continuum normalization βD4 = 1
2βZ4 yielding the physical ratio
8
11 < 1, and establishes the
unconditional non-Abelian K4 star bound 2SW (UT0) > 9
5SW (UT0).
(3) Theorem 4.1 (Polymer Clustering, Bethe-Tree Entropy, and Hodge-1 Stiffness): Proves
the exact link-graph clustering coeﬀicients 12
35 vs. 28
95, sharp Bethe-tree Fuss–Catalan entropy bounds
µBethe(∆) < e∆< e(∆+1) separating link vs. vertex polymer costs, and the exact Hodge-1 arithmetic
mean nonzero eigenvalue ratio 96/11
8
= 12
11.
2. Exact 4D D4 Color-0 Interaction Graph G1
For every even integer L ≥4, define the periodic 4D D4 torus ΛL := {x ∈(Z/LZ)4 : P3
µ=0 xµ ≡0
(mod 2)}, with |V | = L4/2 vertices. Its 12 positive nearest-neighbor root directions partition canonically
into the three perfect matchings of coordinate pairs {0, 1, 2, 3}:
D0 := {e0 ± e1, e2 ± e3},
D1 := {e0 ± e2, e1 ± e3},
D2 := {e0 ± e3, e1 ± e2}.
(1)
Because L ≥4, d̸ ≡−d (mod L) for every d ∈D := D0 ⊔D1 ⊔D2 and no wrap-around triangles occur
(u−v ≡d0 (mod L) with u, v ∈D ∪(−D) forces u−v = d0 in Z4 since |uµ −vµ −(d0)µ| ≤3 < 4 ≤L). Thus
each undirected edge e = {x, x + d} ∈E has a unique direction d ∈D and color c(e) ∈{0, 1, 2}, partitioning
E = I0 ⊔I1 ⊔I2 with |Ic| = 4|V | and |E| = 12|V | = 6L4. Each elementary equilateral triangle T ∈F
(|F| = 32|V | = 16L4) contains exactly one link of each color. Every Color-0 link e0 ∈I0 belongs to exactly
8 triangles whose 16 non-Color-0 links are pairwise distinct and form the Color-0 star S(e0) ⊂Y := I1 ⊔I2
(|S(e0) ∩I1| = |S(e0) ∩I2| = 8). Integrating out all links in I0 independently induces the interaction graph
G1 = (Y, EG1) where distinct u, v ∈Y are adjacent iff {u, v} ⊂S(e0) for some e0 ∈I0, and its restriction
G1[I1] to Color-1 links.
Theorem 2.1 (Exact 4D D4 Color-0 Interaction Graph G1 for All Even L ≥4). For every even L ≥4 on
the 4D D4 torus ΛL:
(a) (Explicit algebraic parity coloring and exact chromatic/clique/independence numbers.)
For each
direction d = ea + seb ∈D1 ∪D2 (a < b, s ∈{±1}) and each undirected edge e = {x, x + d} of
direction d, the parity ϕd(e) := (xa + xb) mod 2 is independent of the choice of endpoint x vs. x + d
and well-defined on (Z/LZ)4. The 16 classes Jd,ϵ := {e ∈Y : dir(e) = d, ϕd(e) = ϵ} (ϵ ∈{0, 1})
partition Y into 16 independent sets of G1 of size |E|/24 = |V |/2 = L4/4 each, and every Color-0
star S(e0) intersects each Jd,ϵ in exactly one link. Consequently,
ω(G1) = χ(G1) = 16,
ω(G1[I1]) = χ(G1[I1]) = 8,
α(G1) = α(G1[I1]) = |E|
24 = |V |
2
= L4
4 .
(2)
(b) (Exact regular degrees and multi-star overlap collapse.) Both G1 and G1[I1] are vertex-transitive
regular graphs with exact degrees independent of even L ≥4:
deg(G1) = 72 =

1 −2
5

(8 × 15),
deg(G1[I1]) = 32 =

1 −3
7

(8 × 7).
(3)
Proof. Part (a). For d = ea + seb (s ∈{±1}), (x + d)a + (x + d)b = xa + xb + (1 + s) ≡xa + xb (mod 2)
because 1 + s ∈{0, 2} is even; since L is even, ϕd({x, x + d}) = (xa + xb) mod 2 is well-defined on ΛL. Take
any Color-0 edge e0 = {x, x + d0} with d0 ∈D0 and any d = ea + seb ∈D1 ∪D2. Because (1) partitions
the six coordinate pairs into three disjoint matchings, supp(d0) intersects {a, b} in exactly one coordinate
c ∈{a, b}, with {c′} = {a, b} \ {c} and {k} = supp(d0) \ {c}. Writing d0 = σcec + σkek and d = scec + sc′ec′
(σc, σk, sc, sc′ ∈{±1}), the common neighbors w of x and x+d0 producing an edge of direction d in S(e0) are
uniquely determined by ⟨±d0, ±d⟩= 1, namely w1 = x + ϵd (attached to x) and w2 = x + d0 −ϵd (attached
to x + d0), where ϵ := σcsc ∈{±1} (both satisfy ∥(x + d0) −w1∥2
2 = ∥w2 −x∥2
2 = ∥σkek −ϵsc′ec′∥2
2 = 2). By
endpoint invariance of ϕd, the edge {x, w1} has parity (xa + xb) mod 2, whereas {x + d0, w2} has parity
 (x + d0)a + (x + d0)b

mod 2 =
 xa + xb + (d0)c

mod 2 =
 xa + xb + 1

mod 2.
Hence every star S(e0) contains exactly one edge from each of the 16 classes Jd,ϵ. In particular, no two edges in
Jd,ϵ share a star, so each Jd,ϵ is an independent set of G1 of size |V |/2 = |E|/24, giving a proper 16-coloring of
G1 (χ(G1) ≤16) and a proper 8-coloring of G1[I1] (χ(G1[I1]) ≤8). Conversely, each star S(e0) is a K16 clique


4D D4 COLOR-0 G1 CHROMATICITY, BIANCHI LAW, AND POLYMER ENTROPY
3
Table 1. Certified Q/140-digit brackets for Theorem 2.1. Exact invariants hold for every
even L ≥4 on 4D D4 and are verified explicitly on L = 4 (|V | = 128, |E| = 1536, |F| = 4096)
and L = 6 (|V | = 648, |E| = 7776, |F| = 20736).
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
G1 clique & chromatic number ω(G1) = χ(G1)
16 (parity classes Jd,ϵ)
[16.00000000, 16.00000000]
2
G1[I1] clique & chromatic number
8 (Color-1 classes)
[8.00000000, 8.00000000]
3
Max independent-set edge density α(G1)/|E|
1/24 (1/16 of |Y |)
[0.04166666, 0.04166667]
4
L = 4 4D D4 max independent set α(G1)
|E|/24 = 1536/24 = 64
[64.00000000, 64.00000000]
5
Exact regular degree deg(G1) on Y (even L ≥4)
72 (injective for L ≥4)
[72.00000000, 72.00000000]
6
G1 multi-star collapse ratio 1 −72/(8 × 15)
48/120 = 2/5
[0.40000000, 0.40000000]
7
Exact regular degree deg(G1[I1]) (even L ≥4)
32 (injective for L ≥4)
[32.00000000, 32.00000000]
8
G1[I1] multi-star collapse ratio 1 −32/(8 × 7)
24/56 = 3/7
[0.42857142, 0.42857143]
in G1 and S(e0)∩I1 is a K8 clique in G1[I1], so χ(G1) ≥ω(G1) ≥16 and χ(G1[I1]) ≥ω(G1[I1]) ≥8. Finally,
every independent set J ⊂Y contains at most 1 link from each of the |I0| = 4|V | cliques S(e0), while every
link in Y lies in exactly 8 Color-0 stars; double counting gives 8|J| ≤|I0| = 4|V | =⇒|J| ≤|V |/2 = |E|/24,
which is achieved by every Jd,ϵ, proving (2).
Part (b). The symmetry group of ΛL preserving D0 acts transitively on Y (and on I1), so G1 and G1[I1]
are regular. Fix e∗= {0, e0 + e2} ∈I1 on infinite D4 ⊂Z4. Its 8 incident Color-0 links e0 are the 4 links
attached to 0 ({0, e0±e1}, {0, e2±e3}) and the 4 links attached to e0+e2 ({e0+e2, e2±e1}, {e0+e2, e0±e3}).
Counting distinct edges per direction across all 8 stars S(e0):
• For d ∈D1 (4 directions): d = e0 + e2 yields 8 distinct parallel neighbors at basepoints (0, ±1, ±1, 0)
and (±1, 0, 0, ±1); d = e0−e2 yields 8 distinct basepoints (0, 0, 0, 0), (1, 0, 1, 0), (−1, 0, 1, 0), (0, 0, 2, 0),
(0, ±1, 1, 0), and (0, 0, 1, ±1); and d = e1 ±e3 each yield 8 distinct basepoints (for e1 +e3: (0, 0, 0, 0),
(1, 0, 1, 0), (0, −1, 1, 0), (0, 0, 1, −1), (1, −1, 0, 0), (1, 0, 0, −1), (0, −1, 0, −1), (1, −1, 1, −1)), giving
deg(G1[I1]) = 4 × 8 = 32.
• For d ∈D2 (4 directions): all four directions are equivalent under the stabilizer of e∗(swapping (0, 2)
and flipping signs of e1, e3). For d = e0 + e3, the 8 stars produce 10 distinct basepoints (0, 0, 0, 0),
(1, 0, 1, 0), (−1, 0, 1, 0), (0, 0, 1, −1), (1, 0, 0, −1), (−1, 0, 0, −1), (0, ±1, 1, 0), and (0, ±1, 0, −1), giving
4 × 10 = 40 neighbors in I2 and hence deg(G1) = 32 + 40 = 72.
Every neighbor vertex lies in [−1, 2] × [−1, 1] × [−1, 2] × [−1, 1], and within each direction d the basepoint
coordinate differences satisfy |pµ −qµ| ≤2 < 4 ≤L. Therefore the quotient map D4 →ΛL is strictly
injective on the closed G1-neighborhood of e∗for every even L ≥4, proving (3) unconditionally.
□
3. Universal Plaquette-Transitive Bianchi Law and Non-Abelian K4 Star Bound
Let K = (V, E, F) be a finite connected oriented 2-dimensional cell complex with coboundary operators
d0 : RV →RE and d1 : RE →RF (d1d0 = 0), first real Betti number b1(K) := dim(ker d1/ im d0), and
rank(d1) ≥1. For a fixed plaquette p0 ∈F, define the linearized Bianchi defect stiffness
κBianchi(K) := min



X
p∈F
(d1A)2
p : A ∈RE, (d1A)p0 = 1


.
(4)
For a compact matrix group G ⊂U(N), let SW (U) := 1−1
N Re Tr(U) =
1
2N ∥IN −U∥2
F denote the normalized
Wilson plaquette action, where ∥M∥2
F := Tr(M †M).
Theorem 3.1 (Bianchi Law, Continuum Ratio
8
11, and K4 Star Bound).
(a) (Universal plaquette-transitive linearized Bianchi law.) If the automorphism group of K acts tran-
sitively on unoriented 2-cells F, then the orthogonal projector P := d1(d⊤
1 d1)+d⊤
1 onto im(d1) ⊂RF
has constant diagonal Pp,p = rank(d1)/|F|, and
κBianchi(K) =
1
Pp0,p0
=
|F|
rank(d1) =
|F|
|E| −|V | + 1 −b1(K).
(5)


4
LLUIS ERIKSSON
(b) (Exact 4D D4 vs. Z4 stiffness and continuum-normalized defect-energy ratio
8
11.) On the 4D D4
torus (all even L ≥4, b1 = 4) and the 4D Z4 torus (all L ≥3, b1 = 4),
κBianchi(D4, L) =
32|V |
11|V | −3
L→∞
−−−−→32
11,
κBianchi(Z4, L) =
6L4
3L4 −3 =
2L4
L4 −1
L→∞
−−−−→2.
(6)
Moreover, matching the classical Yang–Mills continuum action density
1
2g2
0
P
µ,ν Tr(F †
µνFµν) fixes
βD4 = 1
2βZ4 = N
g2
0 for every N ≥2, yielding the exact infinite-volume continuum-normalized single-
plaquette linearized defect-energy ratio
βD4 κBianchi(D4, ∞)
βZ4 κBianchi(Z4, ∞)
= 1
2 · 32/11
2
=
8
11 < 1.
(7)
(c) (Unconditional non-Abelian 4D D4 regular-tetrahedron K4 Bianchi star bound.) On 4D D4 (all
even L ≥4), every triangle T0 ∈F lies in exactly 3 regular K4 tetrahedra whose 3-triangle caps are
pairwise disjoint, forming a 10-triangle star StarK4(T0). For every compact G ⊂U(N) and every
connection U ∈GE,
X
T ∈StarK4(T0)
SW (UT ) ≥

1 + 3
3

SW (UT0) = 2 SW (UT0) > 9
5 SW (UT0),
(8)
exceeding the Z4 3-cube star coeﬀicient 9
5 = 1 + 4
5 by the exact bare factor 10
9 (and giving ratio 5
9
under the 1
2 continuum coupling normalization).
Proof. Part (a).
Since K is connected, dim(im d0) = |V | −1, so dim(ker d1) = |V | −1 + b1(K) and
rank(d1) = |E|−|V |+1−b1(K). For any f = d1A ∈im(d1) with fp0 = 1, orthogonality of P (P 2 = P = P ⊤)
and Cauchy–Schwarz yield
1 = ⟨ep0, f⟩= ⟨ep0, Pf⟩= ⟨Pep0, f⟩≤∥Pep0∥2 ∥f∥2 =
p
Pp0,p0 ∥f∥2,
so ∥f∥2
2 ≥P −1
p0,p0, with equality achieved by f∗:= P −1
p0,p0Pep0 ∈im(d1) (note Pp0,p0 > 0 because rank(d1) ≥1
and Pp,p is constant across F). Every cell automorphism induces a signed permutation matrix commuting
with P, keeping Pp,p independent of p ∈F; hence |F|Pp0,p0 = Tr(P) = rank(d1), proving (5).
Part (b). For every even L ≥4, the 2-complex (V, E, F) of ΛL is the 2-skeleton of the regular 16-cell
honeycomb {3, 3, 4, 3} tiling the 4-torus T 4 [3] (equivalently, every non-triangle minimal 4-cycle such as
0 →e0 + e1 →2e0 →e0 −e1 →0 is bounded by four triangles meeting at apex e0 + e2), so b1(D4, L) =
b1(T 4) = 4 (and similarly b1(Z4, L) = 4 for L ≥3).
Substituting |E| = 12|V |, |F| = 32|V | (D4) and
|E| = 4|V |, |F| = 6|V | (Z4) into (5) immediately gives (6). For continuum normalization, scale D4 by lattice
spacing a so nearest neighbors have length
√
2a and the fundamental cell has volume vol(R4/aD4) = 2a4
per site. Each triangle T = (x, x + u, x + v) has oriented bivector area Σµν(T) = 1
2(uµvν −uνvµ) satisfying
P
µ<ν Σµν(T)2 = Area(T)2 = (
√
3
2 a2)2 =
3
4a4.
Averaging over the 96 triangles touching x (each with
weight 1
3, i.e., 32 triangles per site) yields 1
3
P
T ∋x
P
µ<ν Σµν(T)2 = 32 · 3
4a4 = 24a4. By W(D4) signed-
permutation symmetry of the 96 triangles touching x (verified by exact rational summation in our certifier),
1
3
P
T ∋x Σµν(T)Σρσ(T) = 4a4(δµρδνσ −δµσδνρ) ( 24
6 = 4 per coordinate plane), and the O(a5) centroid-to-
vertex curvature-gradient term vanishes identically by inversion symmetry T 7→−T about x. Thus for a
smooth gauge field with curvature Fµν(x),
1
3
X
T ∋x
SW (UT ) =
1
6N
X
T ∋x
Tr


 X
µ<ν
Σµν(T)Fµν(x)
!† X
ρ<σ
Σρσ(T)Fρσ(x)
!
+ O(a6),
so dividing by the unit-cell volume 2a4 gives action density 4a4
2a4 · 1
2N
P
µ<ν Tr(F †
µνFµν) =
1
2N
P
µ,ν Tr(F †
µνFµν),
exactly twice the Z4 density
1
4N
P
µ,ν Tr(F †
µνFµν). Therefore βD4 = 1
2βZ4 = N
g2
0 for all N ≥2, proving (7).
Part (c). By D4 transitivity, take T0 = (0, e0+e1, e0+e2). A vertex w ∈D4 is a common nearest neighbor
of all three vertices of T0 iff ∥w∥2
2 = ∥w −(e0 +e1)∥2
2 = ∥w −(e0 +e2)∥2
2 = 2, i.e., w0 +w1 = w0 +w2 = 1 with
two coordinates ±1. The exact solution set consists of the 3 apices w ∈{e1 + e2, e0 + e3, e0 −e3} (pairwise
distinct modulo every even L ≥4). Each apex wr (r ∈{1, 2, 3}) forms a regular K4 tetrahedron whose
3-triangle cap consists of the faces joining wr to the three edges of T0; because the three apices are distinct,


4D D4 COLOR-0 G1 CHROMATICITY, BIANCHI LAW, AND POLYMER ENTROPY
5
Table 2. Certified Q/140-digit brackets for Theorem 3.1. Explicit finite-volume witnesses
use L = 4 (D4: |V | = 128, |E| = 1536, |F| = 4096, rank d1 = 1405; Z4: |V | = 256, |E| =
1024, |F| = 1536, rank d1 = 765); continuum normalization holds for all N ≥2 (βD4 =
1
2βZ4).
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
4D D4 (L = 4) Bianchi projector diagonal Pp0,p0
1405/4096
[0.34301757, 0.34301758]
2
4D D4 (L = 4) linearized stiffness κBianchi(D4, 4)
4096/1405
[2.91530249, 2.91530250]
3
4D D4 infinite-volume stiffness κBianchi(D4, ∞)
32/11
[2.90909090, 2.90909091]
4
4D Z4 (L = 4) linearized stiffness κBianchi(Z4, 4)
1536/765 = 512/255
[2.00784313, 2.00784314]
5
Bare linearized Bianchi ratio κ(D4, ∞)/κ(Z4, ∞)
(32/11)/2 = 16/11
[1.45454545, 1.45454546]
6
Continuum-normalized linearized defect ratio
1
2 · 16
11 = 8/11 < 1
[0.72727272, 0.72727273]
7
Non-Abelian D4 K4-star Wilson lower bound
1 + 3/3 = 2 (vs. Z4 9/5)
[2.00000000, 2.00000000]
8
Bare non-Abelian star advantage D4/Z4
2/(9/5) = 10/9
[1.11111111, 1.11111112]
the 3 × 3 = 9 cap triangles are pairwise distinct and distinct from T0. In each tetrahedron K(r)
4 , fixing a
spanning tree rooted at 0 (e.g. setting the three edges incident to 0 to IN) expresses UT0 = eUTr,1 eUTr,2 eUTr,3,
where each eUTr,j is conjugate to UTr,j (or its inverse). By unitary invariance of the Frobenius norm and the
triangle inequality, ∥IN −UT0∥F ≤P3
j=1 ∥IN −UTr,j∥F . Squaring and applying Cauchy–Schwarz gives
SW (UT0) =
1
2N ∥IN −UT0∥2
F ≤
3
2N
3
X
j=1
∥IN −UTr,j∥2
F = 3
3
X
j=1
SW (UTr,j).
Dividing by 3, summing over the 3 disjoint caps r = 1, 2, 3, and adding SW (UT0) proves (8) (by comparison,
on Z4 for L ≥3 each square lies in 4 disjoint 5-face 3-cube caps, giving 1 + 4
5 = 9
5).
□
4. Plaquette-Polymer Clustering, Bethe-Tree Entropy, and Hodge-1 Stiffness
In Kotecký–Preiss [5] and Klarner [4] cluster expansions for large-field plaquette polymers, two plaquettes
p̸ = q ∈F are link-adjacent (resp. vertex-adjacent) if they share at least one edge (resp. vertex), defining
regular plaquette adjacency graphs of degrees ∆link and ∆vert. For any ∆-regular graph (∆≥3), the number
of connected n-vertex induced subgraphs (connected site polymers) containing a fixed root is bounded above
by the exact rooted lattice-animal count on the ∆-regular Bethe tree, given by the Fuss–Catalan formula
tn(∆) =
∆
(∆−1)n + 1
(∆−1)n + 1
n −1

(n ≥1),
(9)
with exponential growth rate µBethe(∆) := limn→∞tn(∆)1/n = (∆−1)∆−1
(∆−2)∆−2 . For a cell complex K = (V, E, F),
let ¯λd⊤
1 d1(K) := Tr(d⊤
1 d1)/ rank(d1) denote the exact arithmetic mean of the nonzero eigenvalues of the
Hodge-1 curl-curl operator d⊤
1 d1.
Theorem 4.1 (Polymer Clustering, Bethe Entropy, and Hodge-1 Stiffness).
For every even L ≥4 on 4D
D4 and every L ≥3 on 4D Z4 (with L ≥4 for Clink(Z4)):
(a) (Exact adjacency degrees and analytic link-graph clustering coeﬀicients.)
The plaquette-polymer
degrees are ∆link(D4) = 21 vs. ∆link(Z4) = 20 and ∆vert(D4) = 264 vs. ∆vert(Z4) = 72 ( 11
3 ×).
Moreover, for all even L ≥4 on D4 and all L ≥4 on Z4, the local clustering coeﬀicients of the
link-adjacency graphs (fraction of neighbor pairs of a fixed plaquette p0 that themselves share a link)
are
Clink(D4) = 3
 7
2

+ 3 · 3
 21
2

=
72
210 = 12
35 > 28
95 =
56
190 = 4
 5
2

+ 4 · 4
 20
2

= Clink(Z4)
(10)
(at L = 3 on Z4, two opposite-edge pairs wrap around the 3-cycle, giving Clink(Z4, 3) =
58
190 = 29
95).
(b) (Strict Bethe-tree–Klarner–KP entropy hierarchy and link-vs.-vertex separation.) For every integer
∆≥3,
µBethe(∆) = (∆−1)∆−1
(∆−2)∆−2 < e(∆−1) < e∆< e(∆+ 1).
(11)


6
LLUIS ERIKSSON
Hence replacing Z4 by D4 incurs a Bethe-tree upper-bound entropy excess of only
ln µBethe(21)
µBethe(20) ∈[0.05265590, 0.05265591]
(link),
ln µBethe(264)
µBethe(72) ∈[1.31464615, 1.31464616]
(vertex),
nearly 25× smaller on link-sharing polymers than on vertex-sharing polymers (and higher clustering
Clink(D4) > Clink(Z4) further suppresses true D4 link-polymer counts relative to the Bethe-tree upper
bound).
(c) (Exact Hodge-1 arithmetic spectral stiffness.) Since Tr(d⊤
1 d1) = P
e∈E degF (e),
¯λd⊤
1 d1(D4, L) =
96|V |
11|V | −3
L→∞
−−−−→96
11,
¯λd⊤
1 d1(Z4, L) =
24L4
3L4 −3
L→∞
−−−−→8,
(12)
giving exact bare arithmetic stiffness ratio ¯λ(D4, ∞)/¯λ(Z4, ∞) = 12
11 (and continuum-normalized ratio
6
11).
Proof. Part (a).
On D4, each edge lies in 8 triangles and each triangle T0 = (a, b, c) has 3 edges, so
∆link(D4) = 3(8 −1) = 21; on Z4, each edge lies in 6 squares and each square has 4 edges, so ∆link(Z4) =
4(6 −1) = 20. For vertex adjacency on D4, each site touches 96 triangles, each edge touches 8 triangles,
and the 3 vertices of T0 share 3 pairwise edges (with T0 itself counted on all 3 vertices and all 3 edges);
inclusion–exclusion gives ∆vert(D4) = 3 · 96 −3 · 8 + 1 −1 = 264 (since T0 is the unique triangle containing
all 3 vertices, the number of triangles sharing ≥1 vertex with T0 is 3(96) −3(8) + 1 = 265, minus T0 gives
264). Similarly on Z4 (L ≥3), partition the 24 squares touching a fixed corner of p0 by their overlap with
p0: p0 itself (1), 2 adjacent edges (2×5 = 10 other squares), and 13 squares meeting p0 solely at that corner;
hence ∆vert(Z4) = 4 · 5 + 4 · 13 = 72.
For link-graph clustering (10): on D4, partition the 21 link-neighbors of T0 = (a, b, c) into three groups
of 7 triangles sharing each edge of T0. Within each group all 7 triangles share that edge, forming a K7
clique contributing 3
 7
2

= 63 edges. Between two distinct groups, a triangle T1 = (a, b, w1) and a triangle
T2 = (a, c, w2) share an edge iff w1 = w2 (sharing edge {a, w1}), which occurs iff w1 is one of the 3 regular-K4
common neighbors of {a, b, c} from Theorem 3.1(c); each of the 3 apices produces
 3
2

= 3 cross-group edges,
totaling 3 · 3 = 9, and 63 + 9 = 72. On Z4 (L ≥4), the 20 link-neighbors of p0 partition into four K5
cliques contributing 4
 5
2

= 40 edges; two squares sharing distinct edges of p0 cannot wrap around opposite
edges since L ≥4, so they share an edge iff they meet at a common corner of p0 and extend along the same
orthogonal direction ±eρ (ρ /∈{µ, ν}), giving 4 corner-pairs per 3-cube across the 4 3-cubes containing p0,
i.e., 4 · 4 = 16 cross-group edges, and 40 + 16 = 56 (at L = 3, the two opposite-edge in-plane pairs also share
a wrap-around edge, giving 58). Dividing by
 21
2

= 210 and
 20
2

= 190 yields (10).
Part (b). Applying Stirling’s formula to (9) gives tn(∆)1/n →(∆−1)∆−1
(∆−2)∆−2 = (∆−1)(1 +
1
∆−2)∆−2. Since
(1 +
1
m)m increases strictly to e for m = ∆−2 ≥1, we have (1 +
1
∆−2)∆−2 < e, immediately proving
µBethe(∆) < e(∆−1) < e∆< e(∆+ 1), i.e., (11). Direct 140-digit interval evaluation of ln µBethe(∆) =
(∆−1) ln(∆−1) −(∆−2) ln(∆−2) at ∆∈{21, 20, 264, 72} yields the certified brackets in Table 3.
Part (c). Because every column of d1 has degF (e) nonzero entries in {±1}, Tr(d⊤
1 d1) = P
e∈E degF (e)
equals 8|E| = 96|V | on D4 and 6|E| = 24|V | on Z4. Dividing by rank(d1) = 11|V | −3 (on D4) and 3|V | −3
(on Z4) yields (12) identically.
□
5. Verification Artifacts and Honest Scope
All 24 certified rows across Tables 1–3 are archived under ARR-2026-6AA2NN2VZT9YQT4N and verified by three
standalone artifacts:
(1) the ast-audited zero-float Q/140-digit verifier certify_d4_g1_bianchi_polymer.py (0 float literals, 0 float()
calls, verifying exact L = 4 and L = 6 4D D4 and L = 4 Z4 graphs, the exact 6 × 6 bivector isotropy
tensor, and all 24 strict outward-rounded interval endpoints);
(2) the 4/4 pytest suite test_d4_g1_bianchi_polymer.py; and
(3) D4G1BianchiPolymerCerts.lean, a standalone zero-axiom Lean 4.36.0 kernel compiled with zero warnings
(flag -DwarningAsError=true, #print axioms empty), certifying the G1 chromatic/collapse identities, finite-
and infinite-volume Bianchi and K4-star bounds, link-graph clustering dominance, and Hodge-1
stiffness ratios.


4D D4 COLOR-0 G1 CHROMATICITY, BIANCHI LAW, AND POLYMER ENTROPY
7
Table 3. Certified Q/140-digit brackets for Theorem 4.1 (L ≥4). Bethe-tree Fuss–Catalan
counts t1, . . . , t4 verified exactly: (1, 21, 630, 22120) for ∆= 21, (1, 20, 570, 19000) for ∆=
20, (1, 264, 104148, 48648688) for ∆= 264, (1, 72, 7668, 964464) for ∆= 72.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
4D D4 link-graph clustering Clink(D4)
72/210 = 12/35
[0.34285714, 0.34285715]
2
4D Z4 (L ≥4) link-graph clustering Clink(Z4)
56/190 = 28/95
[0.29473684, 0.29473685]
3
D4 link-polymer Bethe entropy ln µBethe(21)
20 ln 20 −19 ln 19
[3.97030486, 3.97030487]
4
Z4 link-polymer Bethe entropy ln µBethe(20)
19 ln 19 −18 ln 18
[3.91764896, 3.91764897]
5
Link-polymer Bethe entropy excess D4 −Z4
ln(µBethe(21)/µBethe(20))
[0.05265590, 0.05265591]
6
Vertex-polymer Bethe entropy excess D4 −Z4
ln(µBethe(264)/µBethe(72))
[1.31464615, 1.31464616]
7
D4 Hodge-1 arithmetic mean ¯λ(D4, ∞)
96/11 (L = ∞limit)
[8.72727272, 8.72727273]
8
Bare Hodge-1 stiffness ratio ¯λ(D4)/¯λ(Z4)
(96/11)/8 = 12/11
[1.09090909, 1.09090910]
D4/Z4 ratio
0.0
0.5
1.0
1.5
parity = 1
16
11
8
11
Bianchi
κ
10
9
5
9
K4/cube
star
12
11
6
11
Hodge-1
¯λ
Bare ratio
Physical (βD4 = 1
2 βZ4)
(a) Bare vs. physical D4/Z4 stiffness
ln µBethe(∆)
0
2
4
6
3.970 3.918
Link-sharing
(∆= 21 vs. 20)
6.570
5.256
Vertex-sharing
(∆= 264 vs. 72)
4D D4
4D Z4
+0.053
+1.315
(b) Bethe-tree polymer entropy
Figure 1. (a) Exact D4/Z4 ratios for linearized Bianchi stiffness ( 16
11 bare vs.
8
11 physical),
non-Abelian star lower bounds ( 10
9
bare vs.
5
9 physical), and Hodge-1 arithmetic mean
nonzero eigenvalue ( 12
11 bare vs.
6
11 physical) under βD4 = 1
2βZ4 (Theorems 3.1–4.1). (b)
Bethe-tree polymer entropy ln µBethe(∆): link-sharing polymers incur only +0.053 entropy
excess on D4 vs. Z4, whereas vertex-sharing polymers incur +1.315 due to ∆vert = 264 vs.
72.
Remark 5.1 (Honest scope). Theorems 2.1–4.1 are unconditional combinatorial, homological, and single-star
non-Abelian results and do not claim a proof of the 4D continuum Yang–Mills mass gap. In particular,
the physical-coupling ratio
8
11 < 1 in Theorem 3.1(b) and the +1.315 vertex-polymer entropy penalty in
Theorem 4.1(b) identify concrete quantitative tradeoffs that any multiscale D4 large-field Peierls or Balaban
RG argument must control alongside D4’s exact O(k4) isotropy and χ(G1) = 16 decimation structure.
References
[1] Tadeusz Bałaban. Propagators and renormalization transformations for lattice gauge theories. I. Communications in Math-
ematical Physics, 95(1):17–40, 1984.
[2] William Celmaster. Gauge theories on the body-centered hypercubic lattice. Physical Review D, 26(10):2955–2962, 1982.
[3] John H. Conway and Neil J. A. Sloane. Sphere Packings, Lattices and Groups. Springer, New York, 3rd edition, 1999.
[4] David A. Klarner. Cell growth problems. Canadian Journal of Mathematics, 19:851–863, 1967.
[5] Roman Kotecký and David Preiss. Cluster expansion for abstract polymer models. Communications in Mathematical
Physics, 103(3):491–498, 1986.
[6] Georg Menz and Felix Otto. Uniform logarithmic Sobolev inequalities for conservative spin systems with super-quadratic
single-site potential. Annals of Probability, 41(3B):2182–2224, 2013.
[7] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.

