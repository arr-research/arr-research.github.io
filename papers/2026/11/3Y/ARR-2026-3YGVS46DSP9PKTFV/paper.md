# Exact Divisorial Gonality Sequences of Complete Split Graphs, Hirzebruch F_1 Duality, Gonality-Tightness Classification, and Universal Blow-Up Bounds for Complete Multipartite Graphs

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-3YGVS46DSP9PKTFV v1 [Mathematics] 29 Nov 2026
Exact Divisorial Gonality Sequences of Complete
Split Graphs,
Hirzebruch F1 Duality, Gonality-Tightness
Classification,
and Universal Blow-Up Bounds for Complete
Multipartite Graphs
Lluis Eriksson∗
November 29, 2026
Abstract
In Baker–Norine divisor theory on finite graphs, the divisorial gonality sequence
(γr (G))r≥1 records the minimum degree of a divisor of rank at least r. While Cools and
Panizzut (2017) proved that the complete graph Kd has the exact gonality sequence of a
smooth plane curve of degree d, and van Dobben de Bruyn and Gijswijt (2020) determined
the first gonality γ1(Kn1 ,...,nℓ ) = N − maxi ni of every complete multipartite graph, exact
higher gonality sequences beyond complete graphs and graphs of low treewidth have
remained largely open.
We establish four main theorems unifying chip-firing combinatorics on complete split
and complete multipartite graphs with the linear-series geometry of blow-ups of P2:
1. Exact Divisorial Gonality Sequence of Complete Split Graphs and Hirze-
bruch F1 Correspondence (Theorem 3.5): For every complete split graph
Sa,b = Ka ∨ Kb (a ≥ 2, b ≥ 1) of genus g = 1 2 (a − 1)(a + 2b − 2), we prove that for
every r ≥ 1,
γr (Sa,b) = min


 g + r, min 0≤u≤a−1, m≥0
m+u≤a+b−2, R(u,m)≥r
(
ma + u(a + b) −
(
R(u, m) − r
))


 ,
where R(u, m) = (u+1)m+
(u+2
2
)
−1. This matches the gonality sequence of a smooth
curve of class (a + b)H − bE on the Hirzebruch surface F1 = Blp(P2) and recovers
Cools–Panizzut (2017) as the b = 1 slice Sa,1 = Ka+1. The proof combines a clique-
sink superstable characterization, a complete inductive Fixed-S Master Inequality on
a+b, and an exact Serre involution (u, m) ↔ (a−2−u, b−1−m) on [0, a−2]×[0, b−1].
2. Initial Linear Regime, Tightness, and Brill–Noether Slope Violations on
Sa,b (Theorem 4.1): From Theorem 3.5, we determine the exact low-rank values
γ1 = a, γ2 = min(2a, a+b), and γ3 = min(3a, 2a+b−1) (a ≥ 3), prove that the exact
maximal initial linear regime where γr (Sa,b) = ra is rlin(a, b) = ⌊b/a⌋ + ⌈b/a⌉, prove
that γ3/3 > γ2/2 holds for a ≥ 4 if and only if a ≥ b + 3, and identify S4,2 (g = 9) as
the unique non-violating complete split graph across all 4 ≤ a ≤ 15, 1 ≤ b ≤ 30.
∗Independent researcher; AIRR.SCIENCE (editor@airr.science). Authored with AI assistance (Google
Antigravity) for proof exploration, standalone Lean 4.36.0 formalization, zero-float integer verification, and
manuscript drafting.
1
```

---

## Page 2

```text
3. Universal Multi-Point Blow-Up Rank Lower Bound for Complete Multi-
partite Graphs (Theorem 5.2): For every complete multipartite graph Kn1 ,...,nℓ
(ℓ ≥ 2, N = ∑ i ni) and every part-uniform divisor U (c1, . . . , cℓ) with 0 ≤ ci ≤
N − ni − 1, we prove by borrowing induction that
r
(
U (c1, . . . , cℓ)
)
≥ Φ(c1, . . . , cℓ)
:= max
0≤k≤c(1) +c(2)
[(k + 2
2
)
− 1 −
ℓ∑
i=1
((k − ci)+ + 1
2
)]
.
Exhaustive symmetry-quotiented Dhar DP on 14 general complete multipartite
graphs up to g = 19 (43,194 canonical orbits) shows 14/14 exact full-sequence
coincidence with the resulting upper bound, motivating Conjecture 5.4.
4. Exact Second Gonality and Complete Gonality-Tightness Rigidity (The-
orem 6.2): For every complete multipartite graph G = Kn1 ,...,nℓ with ℓ ≥ 3,
1 ≤ n1 ≤ · · · ≤ nℓ, and N ≥ 4, we prove
γ1(G) = N − nℓ, γ2(G) = min
(
2(N − nℓ), N
)
.
Consequently, Kn1 ,...,nℓ is gonality-tight (γ2 = γ1 + 1, answering the question of
Fessler–Jensen–Kelsey–Owen 2024 and Dropuljić–Len 2025 for complete multipartite
graphs) if and only if nℓ = 1, i.e. G = KN .
All four algebraic and combinatorial cores (85 declarations: 66 public theorems and
19 definitions; 0 sorry, 0 grind, 0 custom axioms under -DwarningAsError=true) are
machine-checked in standalone Mathlib-free Lean 4.36.0 (lean/MultipartiteGonalityC
ore.lean), backed by exact zero-float integer verification (python/verify_multiparti
te_gonality.py) over 25 complete split graphs (422,045 orbits), 420 parameter pairs, 14
complete multipartite graphs (43,194 orbits), and 2,316 exact Dhar rank checks.
Keywords: Baker–Norine theory, chip-firing, divisorial gonality sequence, complete split
graphs, complete multipartite graphs, Hirzebruch surface F1, gonality-tight graphs, Lean 4
formalization.
MSC 2020: 05C57, 14T20, 14H51, 05C50.
1 Introduction
In their foundational work establishing a discrete Riemann–Roch theorem on finite graphs,
Baker and Norine [2] introduced a combinatorial rank function r(D) on the divisor group
Div(G) governed by the chip-firing dynamics of Björner, Lovász, and Shor [3] and Dhar’s
burning algorithm [5]. Mirroring the classical Brill–Noether gonality sequence of a smooth
projective curve, the divisorial gonality sequence (γr(G))r≥1 of a finite connected graph G of
genus g = |E(G)| − |V (G)| + 1 is defined by
γr(G) := min
{
deg(D) : D ∈ Div(G), r(D) ≥ r
}
.
By Baker–Norine Riemann–Roch, γr(G) = g + r for all r ≥ g, while the non-trivial special
range 1 ≤ r < g encodes delicate combinatorial and tropical-geometric invariants of G.
Determining exact gonality sequences for structured infinite graph families has proven
remarkably subtle. Cools and Panizzut [4] computed the complete divisorial gonality sequence
of the complete graph Kd (g =
(d−1
2
)
), proving that γr(Kd) = kd−h whenever r = 1 2 k(k+3)−h
with 1 ≤ k ≤ d − 3 and 0 ≤ h ≤ k—matching verbatim the classical gonality sequence of a
smooth plane curve of degree d in P2. For the first gonality γ1(G), van Dobben de Bruyn and
Gijswijt [8] proved that treewidth is a lower bound on γ1(G) and deduced the exact formula
γ1(Kn1,...,nℓ ) =
ℓ∑
i=1
ni − max 1≤i≤ℓ ni
2
```

---

## Page 3

```text
for every complete multipartite graph. Subsequent work by Aidun, Dean, Morrison, Yu, and
Yuan [1] established general structural properties, monotonicity bounds, and Brill–Noether
slope phenomena for graph gonality sequences. Most recently, Fessler, Jensen, Kelsey, and
Owen [7] initiated the study of the semigroup of graph gonality sequences and posed the
classification problem for gonality-tight graphs satisfying γ2(G) = γ1(G)+1, a question further
investigated by Dropuljić and Len [6] via quasi-banana decompositions.
Despite these advances, no exact closed-form gonality sequence had been proved for any
non-complete dense family of complete multipartite graphs—not even for complete split graphs
Sa,b = Ka ∨ Kb ∼= K1,...,1,b (with a singleton parts and one independent set of size b), which
form the natural one-parameter deformation of Ka+1 = Sa,1.
1.1 Overview of Main Results and Proof Architecture
This paper resolves the exact divisorial gonality sequence of all complete split graphs, estab-
lishes a universal blow-up lower bound on part-uniform ranks for all complete multipartite
graphs, and completely determines γ2 and gonality-tightness for all complete multipartite
graphs with ℓ ≥ 3 parts:
• Complete Split Graphs and Hirzebruch F1 Duality (Section 3, Theorem 3.5):
For every a ≥ 2 and b ≥ 1, Sa,b has genus g =
(a+b−1
2
)
−
(b
2
)
= 1 2 (a − 1)(a + 2b − 2),
identical to the arithmetic genus of a smooth curve C ⊂ F1 = Blp(P2) in the linear
system |(a + b)H − bE|. Theorem 3.5 proves that γr(Sa,b) coincides for every r ≥ 1
with the linear-series gonality formula on F1, parameterized by integer lattice pairs
(u, m) representing classes (u + m)H − mE. Our purely discrete proof introduces: (i) a
clique-sink superstable characterization (Lemma 3.1), (ii) a complete inductive Fixed-S
Master Inequality on a + b (Lemma 3.3) coupled with a direct k < u inversion bound
(Lemma 3.4), and (iii) an exact discrete Serre involution (u, m) ↔ (a − 2 − u, b − 1 − m)
on [0, a − 2] × [0, b − 1] (Lemma 3.2) that swaps the degree and rank witness inequalities
for d ∈ [g, 2g − 2].
• Piecewise Structure, Linear Regime, and Brill–Noether Slopes (Section 4,
Theorem 4.1): Analyzing Theorem 3.5 yields exact formulas for γ1, γ2, γ3, the exact
maximal initial linear regime rlin(a, b) = ⌊b/a⌋ + ⌈b/a⌉ (a ≥ 3), the exact r = 2 Brill–
Noether slope-violation threshold a ≥ b + 3 (a ≥ 4), and the discovery that S4,2 (g = 9)
is the unique complete split graph with a ≥ 4 exhibiting monotone non-increasing slopes
γr/r across 4 ≤ a ≤ 15, 1 ≤ b ≤ 30.
• Universal Multi-Point Blow-Up Bound for Kn1,...,nℓ (Section 5, Theorem 5.2):
Generalizing the Hirzebruch F1 single-point blow-up to an ℓ-point blow-up Blp1,...,pℓ (P2),
Theorem 5.2 proves that every part-uniform divisor U (c1, . . . , cℓ) (0 ≤ ci ≤ N − ni − 1)
on any complete multipartite graph Kn1,...,nℓ has rank at least Φ(c1, . . . , cℓ). The proof
is an elementary borrowing induction (Lemma 5.1) requiring zero case-splitting on top
coordinates once Φ is expressed over all k ≥ 0 and truncated via a peak-cutoff lemma.
Exhaustive exact Dhar DP on 14 general complete multipartite graphs (43,194 canonical
orbits, up to g = 19) yields 14/14 exact full-sequence matches with the induced upper
bound, leading to Conjecture 5.4.
• Exact γ2 and Complete Gonality-Tightness Rigidity (Section 6, Theorem 6.2):
For every complete multipartite graph with ℓ ≥ 3 parts and N ≥ 4 vertices, we prove
γ2(Kn1,...,nℓ ) = min(2(N − nℓ), N ) by combining Theorem 5.2 with a sharp cut lower
bound (Lemma 6.1) separating the |U | ≥ 3, |B| ≥ 3 regime from the exact equality loci
|U | = 2 and |B| = 2. As an immediate corollary, Kn1,...,nℓ (ℓ ≥ 3, N ≥ 4) is gonality-tight
if and only if it is a complete graph KN .
3
```

---

## Page 4

```text
Table 1: Mapping of main mathematical cores to standalone Lean 4.36.0 theorems in
MultipartiteGonalityCore.lean (85 declarations: 66 theorems, 19 definitions; 0 sorry,
0 grind, 0 custom axioms).
Paper Result Lean 4.36.0 Theorem(s) Formalized Content
Lemma 3.2
(Thm. 3.5)
hirzebruch_serre_deg,
hirzebruch_serre_rank,
hirzebruch_box_reduction,
hirzebruch_serre_dual_witness
Exact u = a − 1 boundary d − R = g, box
reduction to [0, a − 2] × [0, b − 1], exact Serre
involution swapping witness inequalities.
Lemma 3.3
(Thm. 3.5)
next_nonS_bound,
fixedS_master_ineq,
hirzebruch_bridge_k_ge_u,
hirzebruch_deg_excess_k_ge_u
Complete inductive proof on a + b (Cases 1, 2a,
2b) and exact k ≥ u degree-rank bridge to F1.
Lemma 3.4
(Thm. 3.5)
k_lt_u_direct_bound Inversion double-counting bound for the k < u
regime.
Theorem 4.1 split_linear_regime_lb,
split_bn_slope_violation_r2,
split_gonality_tight_iff
Hirzebruch-candidate lower bound on 1 ≤ r ≤
rlin(a, b) = ⌊b/a⌋ + ⌈b/a⌉, r = 2 slope violation
a ≥ b + 3, split tightness b = 1.
Lemma 5.1
(Thm. 5.2)
phi_borrowing_pos,
multipartite_borrowing_step,
phiVal_noninc_above_top2
Positivity of non-borrowed parts, single-step ≤
ci + 1 drop for all k ≥ 0, and k ≤ c(1) + c(2)
peak cutoff.
Lemma 6.1 &
Thm. 6.2
multipartite_burn_cut_strict_3x3,
multipartite_gonality_tight_iff
Strict 3 × 3 cut bound ≥ min(2(N − nmax), N )
and complete multipartite tightness rigidity
nℓ = 1.
All four algebraic and combinatorial proof cores are formally verified in standalone Mathlib-
free Lean 4.36.0 (lean/MultipartiteGonalityCore.lean); Table 1 summarizes the theorem-
to-Lean correspondence.
2 Preliminaries
Let G = (V, E) be a finite, simple, connected graph of genus g = |E| − |V | + 1. A divisor on
G is a formal integer combination D = ∑ v∈V D(v) ev ∈ Div(G) ∼= ZV , with degree deg(D) =∑
v∈V D(v). We write D ≥ 0 (and call D effective) if D(v) ≥ 0 for all v ∈ V . Firing a
subset A ⊆ V produces the linearly equivalent divisor D′ = D − ∑ v∈A ∑ w∈V \A, vw∈E (ev − ew);
two divisors D, D′ are linearly equivalent (D ∼ D′) if D − D′ lies in the image of the graph
Laplacian.
The Baker–Norine rank r(D) is −1 if D is not linearly equivalent to any effective divisor,
and otherwise the largest integer r ≥ 0 such that D − E is linearly equivalent to an effective
divisor for every effective divisor E ≥ 0 of degree r [2]. Equivalently, r(D) ≥ 0 if and only if
D has an effective representative, and
r(D) = 1 + min
v∈V
r(D − ev) whenever r(D) ≥ 0. (1)
Let KG = ∑ v∈V (degG(v)−2) ev be the canonical divisor of degree 2g −2. Baker and Norine [2,
Theorem 1.12] proved the Riemann–Roch identity
r(D) − r(KG − D) = deg(D) − g + 1 (∀ D ∈ Div(G)). (2)
Fix a sink vertex q ∈ V . A divisor D ∈ Div(G) is q-reduced if D(v) ≥ 0 for all v ⁄= q
and every nonempty subset A ⊆ V \ {q} contains a vertex v ∈ A with D(v) < |NG(v) \ A|
(the out-degree of v from A). A configuration c : V \ {q} → Z≥0 is q-superstable if the divisor∑
v̸=q c(v)ev is q-reduced. Every divisor D is linearly equivalent to a unique q-reduced divisor
4
```

---

## Page 5

```text
Dq, and r(D) ≥ 0 if and only if Dq(q) ≥ 0 [2]. By Dhar’s burning algorithm [5], c is q-
superstable if and only if starting a fire at q and iteratively burning any vertex v ⁄= q whose
number of already-burned neighbors strictly exceeds c(v) burns all of V .
We also call an effective divisor D ≥ 0 stable if D(v) < degG(v) for every v ∈ V . By
Björner, Lovász, and Shor [3], whenever D ≥ 0 has degree deg(D) < |E(G)|, iteratively
toppling any vertex with D(v) ≥ degG(v) terminates in a finite number of steps at a stable
effective divisor D′ ∼ D.
The following elementary duality lemma links Baker–Norine rank directly to q-superstable
configurations on any connected graph.
Lemma 2.1 (Universal q-Reduced Obstruction Duality). For every connected graph G =
(V, E) and every divisor D ∈ Div(G) with r(D) ≥ 0,
r(D) + 1 ≤ min
D′∼D, q∈V
c q-superstable

max ( 0, D′(q) + 1 ) + ∑
v̸=q
max
(
0, D′(v) − c(v) )

 .
Proof. Fix any D′ ∼ D, any sink q ∈ V , and any q-superstable configuration c on V \ {q}.
Define the effective divisor E ≥ 0 by E(q) = max(0, D′(q)+1) and E(v) = max(0, D′(v)−c(v))
for all v ⁄= q. Then (D′ − E)(q) = min(D′(q), −1) ≤ −1, and for every v ⁄= q we have
(D′ − E)(v) = min(D′(v), c(v)) ≤ c(v). Consider the divisor F := −eq + ∑ v̸=q c(v)ev. Because
c is q-superstable, F is q-reduced with F (q) = −1, so r(F ) = −1. Since D′ − E ≤ F
pointwise, F − (D′ − E) ≥ 0, whence r(D′ − E) ≤ r(F ) = −1. Therefore D − E ∼ D′ − E
has no effective representative, so by definition of Baker–Norine rank, r(D) < deg(E), i.e.
r(D) + 1 ≤ deg(E).
For positive integers n1, . . . , nℓ (ℓ ≥ 2) with N = ∑ℓ i=1 ni, the complete multipartite graph
Kn1,...,nℓ has vertex set partitioned into independent sets P1, . . . , Pℓ of sizes |Pi| = ni, with an
edge between u ∈ Pi and v ∈ Pj whenever i ⁄= j. Thus every v ∈ Pi has degree N − ni. A
divisor U (c1, . . . , cℓ) is part-uniform if it places ci chips on every vertex of Pi (1 ≤ i ≤ ℓ). The
complete split graph Sa,b = Ka ∨ Kb (a ≥ 2, b ≥ 1) is the special case K1,...,1,b with a singleton
parts (forming a clique Ka) and one independent set Ib of size b; its vertex count, edge count,
and genus are
|V (Sa,b)| = a + b, |E(Sa,b)| =
(a
2
)
+ ab, g(Sa,b) = (a − 1)(a + 2b − 2) 2 .
3 Exact Gonality Sequence of Complete Split Graphs
Throughout this section we fix a ≥ 2 and b ≥ 1 and write g = g(Sa,b) = 1 2 (a − 1)(a + 2b − 2).
For integers u, m ≥ 0, define the Hirzebruch F1 rank and degree functions
R(u, m) := (u + 1)m +
(u + 2
2
)
− 1, da,b(u, m) := ma + u(a + b). (3)
On the Hirzebruch surface F1 = Blp(P2) with hyperplane class H and exceptional divisor E
(H 2 = 1, E2 = −1, H · E = 0), a smooth curve C ∈ |(a + b)H − bE| has arithmetic genus(a+b−1
2
)
−
(b
2
)
= g(Sa,b), and the linear system |(u + m)H − mE| on F1 has intersection degree
(u+m)(a+b)−mb = da,b(u, m) with C and ambient projective dimension
(u+m+2
2
)
−1−
(m+1
2
)
=
R(u, m) (which coincides with the restricted projective dimension on C inside the canonical
box 0 ≤ u ≤ a − 2, 0 ≤ m ≤ b − 1, where H 0(F1, O(L − C)) = 0).
5
```

---

## Page 6

```text
3.1 Clique-Sink Superstable Configurations and Exact Serre Duality
Lemma 3.1 (Clique-Sink Superstable Characterization on Sa,b). Let q ∈ Ka be a clique
sink in Sa,b, and let a nonnegative configuration on V (Sa,b) \ {q} have sorted clique values
0 ≤ x1 ≤ · · · ≤ xa−1 and sorted independent-set values 0 ≤ y1 ≤ · · · ≤ yb. Define
ci := (i − 1) + #{j ∈ {1, . . . , b} : yj ≤ i − 1} (1 ≤ i ≤ a − 1).
Then (x1, . . . , xa−1; y1, . . . , yb) is q-superstable if and only if yb ≤ a − 1 and xi ≤ ci for every
1 ≤ i ≤ a − 1.
Proof. Because every vertex of Ib is adjacent solely to Ka, once t vertices of Ka (including q)
have burned, an unburned vertex wj ∈ Ib burns if and only if yj ≤ t − 1. Conversely, every
vertex of Ka \ {q} is adjacent to all other vertices of Sa,b; hence when exactly i vertices of
Ka (namely q and the first i − 1 non-sink clique vertices) have burned, the number of burned
vertices in Ib is mi := #{j : yj ≤ i − 1}, so the i-th non-sink clique vertex vi has exactly
i + mi = ci + 1 burned neighbors. It therefore burns if and only if xi ≤ ci. By induction on
i = 1, . . . , a − 1, all of Ka burns if and only if xi ≤ ci for every 1 ≤ i ≤ a − 1; once all a vertices
of Ka have burned, all of Ib burns if and only if yb ≤ a − 1.
Lemma 3.2 (Hirzebruch F1 Serre Involution and Box Reduction). Let a ≥ 2 and b ≥ 1.
(a) For every m ≥ 0, da,b(a − 1, m) − R(a − 1, m) = g.
(b) For every u, m ≥ 0, R(u + 1, m) = R(u, m + 1) + (m + 1) and da,b(u + 1, m) = da,b(u, m +
1) + b.
(c) For every (u, m) ∈ [0, a − 2] × [0, b − 1], setting (u′, m′) = (a − 2 − u, b − 1 − m) ∈
[0, a − 2] × [0, b − 1] yields
da,b(u, m) + da,b(u′, m′) = 2g − 2, R(u, m) − R(u′, m′) = da,b(u, m) − g + 1.
(d) Assume a ≥ 3, and suppose d ∈ [g, 2g − 2] and r > d − g. Set d′ = 2g − 2 − d ≤ g − 2 and
r′ = r −(d−g +1) ≥ 0. If there exists (u0, m0) with 0 ≤ u0 ≤ a−1, m0 ≥ 0, R(u0, m0) ≥
r′, and d′ ≥ da,b(u0, m0) − (R(u0, m0) − r′), then there exists (u, m) ∈ [0, a − 2] × [0, b − 1]
such that R(u, m) ≥ r and d ≥ da,b(u, m) − (R(u, m) − r).
Proof. Parts (a)–(c) are direct polynomial identities (formally verified in Lean 4 as hirzeb
ruch_top_u_diff, hirzebruchR_shift, hirzebruchDeg_shift, hirzebruch_serre_deg,
and hirzebruch_serre_rank). For (d), observe first that if u0 = a − 1 then (a) gives
da,b(a − 1, m0) − (R(a − 1, m0) − r′) = g + r′ ≥ g > g − 2 ≥ d′, a contradiction; hence u0 ≤ a − 2.
Whenever m0 ≥ b, replacing (u0, m0) by (u0 + 1, m0 − 1) strictly increases R by m0 ≥ 1 and
changes da,b − R by b − m0 ≤ 0 by (b), so both witness inequalities are preserved; moreover
u0 can never reach a − 1 since da,b − R ≤ d′ − r′ ≤ g − 2 < g. Inducting on m0 produces
(u′, m′) ∈ [0, a − 2] × [0, b − 1] satisfying R(u′, m′) ≥ r′ and d′ ≥ da,b(u′, m′) − (R(u′, m′) −
r′) (hirzebruch_box_reduction). Finally, setting (u, m) = (a − 2 − u′, b − 1 − m′) and
substituting (c) shows that the two inequalities swap roles identically:
R(u, m) − r =
(
R(u′, m′) + g − 1 − da,b(u′, m′) ) − ( r′ + d − g + 1 )
= d′ − ( da,b(u′, m′) − R(u′, m′) + r′) ≥ 0,
d −
(
da,b(u, m) − R(u, m) + r
)
= R(u′, m′) − r′ ≥ 0.
6
```

---

## Page 7

```text
3.2 The Inductive Fixed-S Master Inequality
The combinatorial heart of Theorem 3.5 is an exact integer inequality controlling the degree
cost of any stable divisor on Sa,b against its clique-sink obstruction excess.
Lemma 3.3 (Fixed-S Master Inequality). Let a ≥ 2 and b ≥ 0 be integers. Let 0 ≤ x0 ≤
x1 ≤ · · · ≤ xa−1 ≤ a + b − 2 and 0 ≤ y1 ≤ · · · ≤ yb ≤ a − 1 be sorted integer sequences, and
set ci := (i − 1) + #{j : yj ≤ i − 1} for 1 ≤ i ≤ a − 1. Let S ⊆ {1, . . . , a − 1} have cardinality
u = |S| and satisfy
xj ≤ cj (∀ j /∈ S) and xs ≥ cs (∀ s ∈ S).
Define
ΨS := x0 +
∑
s∈S
(xs −cs), ∆S :=
∑
s∈S
(s−1)−
(u
2
)
, ∆Y :=
b∑
j=1
(
yj +#{s ∈ S : s−1 ≥ yj }−u
)
,
and k :=
⌈(
ΨS +
(u
2
))
/(u + 1)
⌉
. Then ∆S ≥ 0, ∆Y ≥ 0, and
(a − 1 − u) k ≤
∑
j∈{1,...,a−1}\S
xj + ∆S + ∆Y . (4)
Proof. First, ∆S = ∑ s∈S #{j < s : j /∈ S} ≥ 0 by counting inversions between S and its
complement, and each summand of ∆Y is nonnegative because {s ∈ S : s − 1 < yj } has size
at most yj , so yj + #{s ∈ S : s − 1 ≥ yj } ≥ |S| = u.
We prove (4) by induction on a + b ≥ 2. If u = a − 1, the left-hand side is 0 and the
right-hand side is nonnegative. If u = 0, then ΨS = x0, k = x0, and ∑a−1 j=1 xj ≥ (a − 1)x0.
Assume henceforth 1 ≤ u ≤ a − 2 (hence a ≥ 3).
Case 1: b ≥ 1 and yb = a − 1. Drop yb, cap x′ i := min(xi, a + b − 3) for 0 ≤ i ≤ a − 1,
and keep S unchanged. Since yb = a − 1 > i − 1 for all i ≤ a − 1, every threshold c′ i = ci ≤
(a − 2) + (b − 1) = a + b − 3 is preserved, so x′ j = xj ≤ c′ j for j /∈ S and x′ s ≥ c′ s for s ∈ S.
Capping drops each of x0 and the u terms xs − cs (s ∈ S) by at most 1, so Ψ′ S ≥ ΨS − (u + 1)
and hence k ≤ k′ + 1. Meanwhile ∆′ S = ∆S and ∆′ Y = ∆Y − (a − 1 − u) (since yb = a − 1
exceeds every s − 1). Adding (a − 1 − u) to the induction hypothesis on (a, b − 1) yields (4).
Case 2: b = 0 or yb ≤ a − 2. Here every yj ≤ a − 2, so for every 1 ≤ i ≤ a − 2,
ci ≤ (a − 3) + b = a + b − 3. Cap x′ i := min(xi, a + b − 3) for 0 ≤ i ≤ a − 2; both inequalities
x′ j = xj ≤ cj (j /∈ S) and x′ s ≥ cs (s ∈ S) persist on {1, . . . , a − 2}.
Subcase 2a: a − 1 /∈ S. Drop xa−1 and keep S, y on (a − 1, b) (so u′ = u, ∆′ S = ∆S ,
∆′ Y = ∆Y , and ∑ j /∈S′ x′ j = ∑ j /∈S xj − xa−1).
• If xa−1 ≤ a + b − 3, then x′ i = xi for all i ≤ a − 2, so k′ = k. Moreover, for every s ∈ S,
since xs ≥ cs ≥ s − 1, we have (xs − cs) + (s − 1) ≤ xs ≤ xa−1; summing over s ∈ S and
adding x0 ≤ xa−1 yields ΨS +
(u
2
)
≤ ΨS + ∑ s∈S (s − 1) ≤ (u + 1)xa−1, hence k ≤ xa−1.
Adding k ≤ xa−1 to the induction hypothesis on (a − 1, b) gives (4).
• If xa−1 = a+b−2, then Ψ′ S ≥ ΨS −(u+1) gives k ≤ k′ +1. We also claim k ≤ u+b (Next-
Non-S Bound, next_nonS_bound): enumerate S = {s1 < · · · < su}. Since a − 1 /∈ S,
each sr has a least index j(r) /∈ S with j(r) > sr. All integers in (sr, j(r)) lie in S, so
j(r) − sr ≤ u − r + 1; hence
(xsr −csr )+(r−1) ≤
(
cj(r) −(sr −1)
)
+(r−1) ≤
(
j(r)−1+b−sr +1
)
+(r−1) ≤ u+b.
Likewise the least j0 /∈ S satisfies j0 − 1 ≤ u, so x0 ≤ xj0 ≤ cj0 ≤ u + b. Summing over
r = 1, . . . , u and adding x0 gives ΨS +
(u
2
)
≤ (u + 1)(u + b), so k ≤ u + b. Therefore
(a − 1 − u)k − (a − 2 − u)k′ ≤ (a − 2 − u) + k ≤ a + b − 2 = xa−1, closing the induction
on (a − 1, b).
7
```

---

## Page 8

```text
Subcase 2b: a − 1 ∈ S. Let t := #{s ∈ S \ {a − 1} : xs = a + b − 2}. Every j /∈ S
satisfies j ≤ a − 2 and xj ≤ cj ≤ a + b − 3, so by monotonicity of x, every element of
T := {s ∈ S \ {a − 1} : xs = a + b − 2} ∪ {a − 1} (of cardinality t + 1) exceeds all a − 1 − u
elements outside S. By the inversion identity, ∆S ≥ (a − 1 − u)(t + 1).
• If k ≤ t + 1, then (a − 1 − u)k ≤ (a − 1 − u)(t + 1) ≤ ∆S , and (4) holds immediately.
• If k ≥ t + 2, pass to (a − 1, b) with S′ = S \ {a − 1} (u′ = u − 1). Because u ≤ a − 2, some
j /∈ S exists, giving x0 ≤ xj ≤ a + b − 3 and hence x′ 0 = x0. Also ca−1 = (a − 2) + b =
a + b − 2 ≥ xa−1, so xa−1 − ca−1 = 0, and capping reduces xs − cs by 1 solely on the t
indices with xs = a + b − 2. Thus Ψ′ S′ ≥ ΨS − t, so
Ψ′ S′ +
(u − 1
2
)
≥ (u + 1)(k − 1) + 1 − t − (u − 1) = u(k − 2) + 1 + (k − t) > u(k − 2),
forcing k′ ≥ k − 1. Meanwhile ∆′ S′ = ∆S − (a − 1 − u), ∆′ Y ′ = ∆Y (as a − 2 ≥ yj for all
j), and ∑ j /∈S′ x′ j = ∑ j /∈S xj . Adding (a − 1 − u) to the induction hypothesis on (a − 1, b)
completes the proof.
Lemma 3.4 (Direct k < u Inversion Bound). Under the hypotheses of Lemma 3.3, assume
moreover that xs ≥ cs + 1 for every s ∈ S. Then
(a − 1 − u) u ≤
∑
j∈{1,...,a−1}\S
xj + ∆S .
Proof. Double-counting inversions gives ∆S = ∑ j /∈S #{s ∈ S : s > j}. For any j /∈ S, let
qj = #{s ∈ S : s < j}. If qj = 0, then #{s ∈ S : s > j} = u, so xj + #{s ∈ S : s > j} ≥ u.
If qj ≥ 1, let s∗ = max{s ∈ S : s < j}; then s∗ ≥ qj , and since x is nondecreasing, xj ≥ xs∗ ≥
cs∗ + 1 ≥ s∗ ≥ qj . Hence xj + #{s ∈ S : s > j} ≥ qj + (u − qj ) = u for every j /∈ S. Summing
over all a − 1 − u indices j /∈ S yields the claim (k_lt_u_direct_bound).
3.3 Proof of Theorem 3.5
Theorem 3.5 (Exact Divisorial Gonality Sequence of Complete Split Graphs). For every
a ≥ 2, b ≥ 1, and r ≥ 1, the r-th divisorial gonality of the complete split graph Sa,b = Ka ∨ Kb
of genus g = 1 2 (a − 1)(a + 2b − 2) is given by
γr(Sa,b) = min


 g + r, min 0≤u≤a−1, m≥0
m+u≤a+b−2, R(u,m)≥r
(
da,b(u, m) −
(
R(u, m) − r
))


 , (5)
where R(u, m) = (u + 1)m +
(u+2
2
)
− 1 and da,b(u, m) = ma + u(a + b).
Proof. Upper bound. By Baker–Norine Riemann–Roch (2), γr(Sa,b) ≤ g+r. For any admissible
(u, m) with 0 ≤ u ≤ a−1, m ≥ 0, m+u ≤ a+b−2, and R(u, m) ≥ r, consider the part-uniform
divisor Du,m on Sa,b = K1,...,1,b placing m + u chips on each of the a clique vertices and u chips
on each of the b independent-set vertices. Because m + u ≤ a + b − 2 = deg(v) − 1 for v ∈ Ka
and u ≤ a − 1 = deg(w) − 1 for w ∈ Ib, Theorem 5.2 (proved independently in Section 5)
evaluates at k = m + u to give
r(Du,m) ≥ Φ(m + u, . . . , m + u| {z }
a
, u) ≥
(m + u + 2
2
)
− 1 −
(m + 1
2
)
= R(u, m) ≥ r.
Subtracting R(u, m) − r arbitrary chips from Du,m lowers the rank by at most R(u, m) − r
(by (1)), producing a divisor of rank at least r and degree deg(Du,m) − (R(u, m) − r) =
da,b(u, m) − (R(u, m) − r).
8
```

---

## Page 9

```text
Lower bound. Let D be any divisor on Sa,b of degree d and rank r = r(D) ≥ 1. If d ≥ g + r,
then d already meets the g + r term in (5); assume d < g + r. In particular, by (2), d ≤ 2g − 2.
Case a = 2. Here g = b. For d ≤ 2b − 2, the graph S2,b admits a degree-2 rank-1
divisor (placing 1 chip on each clique vertex, or equivalently D0,1), and r(D) ≤ d/2 holds
for all d ≤ 2b − 2 by the discrete Clifford inequality 2r(D) ≤ d [2, Corollary 3.5]; hence
d ≥ 2r = d2,b(0, r) − (R(0, r) − r), which is attained by (u, m) = (0, r) for 1 ≤ r ≤ b − 1 (since
0 + r ≤ b = a + b − 2).
Case a ≥ 3 and d ≤ g − 1. Since g − 1 <
(a
2
)
+ ab = |E(Sa,b)|, Björner–Lovász–Shor
stabilization [3] yields a stable effective divisor D′ ∼ D, so D′(v) ≤ a + b − 2 for all v ∈ Ka and
D′(w) ≤ a − 1 for all w ∈ Ib. Sort the clique values as 0 ≤ x0 ≤ x1 ≤ · · · ≤ xa−1 ≤ a + b − 2
and the independent-set values as 0 ≤ y1 ≤ · · · ≤ yb ≤ a − 1. Choose the minimum-chip
clique vertex q (with D′(q) = x0) as sink, and define ci := (i − 1) + #{j : yj ≤ i − 1}
(1 ≤ i ≤ a − 1) and S := {i ∈ {1, . . . , a − 1} : xi > ci} of size u = |S|. The configuration
(min(x1, c1), . . . , min(xa−1, ca−1); y1, . . . , yb) is q-superstable by Lemma 3.1, so Lemma 2.1
gives
r + 1 ≤ (x0 + 1) +
∑
s∈S
(xs − cs) = ΨS + 1, hence r ≤ ΨS .
Expanding the total degree d = x0 + ∑ s∈S xs + ∑ j /∈S xj + ∑b j=1 yj and using ∑ s∈S cs =∑
s∈S (s − 1) + ∑b j=1 #{s ∈ S : s − 1 ≥ yj } yields the exact identity
d−ΨS =
∑
j /∈S
xj +
∑
s∈S
(s−1)+
b∑
j=1
(
yj +#{s ∈ S : s−1 ≥ yj }
)
=
∑
j /∈S
xj +∆S +∆Y +
(u
2
)
+bu.
(6)
Let k := ⌈(ΨS +
(u
2
)
)/(u + 1)⌉.
• If k ≥ u, set m := k − u ≥ 0. By definition of k, ΨS +
(u
2
)
≤ (u + 1)k, which rearranges
identically to ΨS ≤ R(u, m) (hirzebruch_bridge_k_ge_u), so R(u, m) ≥ ΨS ≥ r.
Combining (6) with Lemma 3.3 gives d−ΨS ≥ (a−1−u)k+
(u
2
)
+bu = da,b(u, m)−R(u, m)
(hirzebruch_deg_excess_k_ge_u), hence d ≥ da,b(u, m) − (R(u, m) − r). Finally, m +
u = k ≤ a + b − 2 because x0 ≤ a + b − 2 and every s ∈ S has (xs − cs) + (s − 1) ≤ xs ≤
a + b − 2, giving ΨS +
(u
2
)
≤ (u + 1)(a + b − 2).
• If k < u, set m := 0. Then ΨS +
(u
2
)
≤ (u+1)(u−1) = u2 −1, so ΨS ≤ (u+2 2 ) −1 = R(u, 0)
and R(u, 0) ≥ r. Combining (6) with Lemma 3.4 and ∆Y ≥ 0 gives d − ΨS ≥ (a − 1 −
u)u+
(u
2
)
+bu = u(a+b)−R(u, 0) = da,b(u, 0)−R(u, 0), hence d ≥ da,b(u, 0)−(R(u, 0)−r),
with 0 + u ≤ a − 1 ≤ a + b − 2.
Case a ≥ 3 and g ≤ d ≤ 2g − 2. Since d < g + r, the dual divisor D′ = KSa,b − D has
degree d′ = 2g − 2 − d ∈ [0, g − 2] and rank r′ = r − (d − g + 1) ≥ 0 by (2). If r′ = 0, then
d = g + r − 1 and r = d − g + 1 ≤ g − 1, which is already witnessed by the canonical pair
(u, m) = (a − 2, b − 1) since da,b(a − 2, b − 1) = 2g − 2 and R(a − 2, b − 1) = g − 1, giving
da,b(a−2, b−1)−(R(a−2, b−1)−r) = g +r −1 = d. If r′ ≥ 1, the d′ ≤ g −1 case applied to D′
produces (u0, m0) with 0 ≤ u0 ≤ a−1, R(u0, m0) ≥ r′, and d′ ≥ da,b(u0, m0)−(R(u0, m0)−r′).
Lemma 3.2(d) then produces (u, m) ∈ [0, a − 2] × [0, b − 1] (note m + u ≤ a + b − 3 < a + b − 2)
with R(u, m) ≥ r and d ≥ da,b(u, m) − (R(u, m) − r).
Remark 3.6 (Recovery of Cools–Panizzut [4]). Setting b = 1 gives Sa,1 = Ka+1 (d = a+1). For
any candidate (u, m) achieving a value strictly below g + r, Lemma 3.2(a) excludes u = a − 1,
and iterative application of the shift identities in Lemma 3.2(b) ((u, m) ↦→ (u + 1, m − 1)
whenever m ≥ b = 1) reduces to [0, a − 2] × {0}, where da,1(u, 0) = u(a + 1) = ud and
R(u, 0) = 1 2 u(u + 3) for 1 ≤ u ≤ d − 3, recovering Cools–Panizzut [4, Theorem 1.1] identically.
9
```

---

## Page 10

```text
4 Linear Regime, Tightness, and Brill–Noether Slopes on Sa,b
Theorem 3.5 converts every structural question about γr(Sa,b) into exact integer arithmetic
on the Hirzebruch lattice.
Theorem 4.1 (Structural Properties of γr(Sa,b)). Let a ≥ 2 and b ≥ 1.
(i) Hyperelliptic Case (a = 2): γr(S2,b) = 2r for 1 ≤ r ≤ b − 1, and γr(S2,b) = b + r for
r ≥ b.
(ii) Exact Low-Rank Values (a ≥ 3):
γ1(Sa,b) = a, γ2(Sa,b) = min(2a, a + b), γ3(Sa,b) = min(3a, 2a + b − 1).
(iii) Exact Initial Linear Regime (a ≥ 3): The largest integer rlin(a, b) ≥ 1 such that
γr(Sa,b) = ra for all 1 ≤ r ≤ rlin(a, b) is
rlin(a, b) =
⌊ b
a
⌋
+
⌈ b
a
⌉
.
(iv) Complete Split Gonality-Tightness (a ≥ 2): Sa,b is gonality-tight (γ2(Sa,b) =
γ1(Sa,b) + 1) if and only if b = 1, i.e. Sa,b = Ka+1.
(v) Brill–Noether Slope Violation at r = 2 (a ≥ 4): The normalized slope strictly
increases from r = 2 to r = 3, i.e. γ3(Sa,b)/3 > γ2(Sa,b)/2, if and only if a ≥ b + 3.
Proof. Part (i) follows directly from Theorem 3.5 for a = 2, where g = b and the only
candidates with u ∈ {0, 1} are (0, m) giving 2m − (m − r) = m + r ≥ 2r (attained at m = r
for 1 ≤ r ≤ b − 1) and (1, m) giving d2,b(1, m) − (R(1, m) − r) = b + r by Lemma 3.2(a).
For (iii), write b = qa+t with q = ⌊(b−1)/a⌋ ≥ 0 and 1 ≤ t ≤ a, and set r0 := ⌊b/a⌋+⌈b/a⌉,
which equals 2q + 1 if t < a and 2q + 2 if t = a. First, (u, m) = (0, r) is admissible for all
1 ≤ r ≤ r0 since r0 ≤ 2q + 2 ≤ qa + t + a − 2 = a + b − 2 (as a ≥ 3), giving γr(Sa,b) ≤ ra.
Second, g +r ≥ ra holds for every 1 ≤ r ≤ r0 because 2g/(a−1) = a+2qa+2t−2: when t < a,
2r0 = 4q + 2 < a + 2qa + 2t − 2 (as a ≥ 3 and t ≥ 1 imply 2(a − 2)q + (a − 3) + (2t − 1) ≥ 1),
and when t = a, 2r0 = 4q + 4 < 2qa + 3a − 2 (as 2(a − 2)q + (3a − 6) ≥ 3). Third, for any
candidate (u, m) with 1 ≤ u ≤ a − 1 and h := R(u, m) − r ≥ 0, setting s := 2m + u + 1 gives
2R(u, m) = (u + 1)s + u − 1 and the exact identity
2
(
da,b(u, m) − h − ra
)
= 2ub + 2(a − 1)h − usa.
If sa ≤ 2b, the right-hand side is trivially nonnegative. If sa > 2b, then s ≥ 2q + 1: when
t < a and s = 2q + 1, parity forces u ≥ 2 and 2h ≥ 2(u − 1), giving 2ub + 2(a − 1)h − usa ≥
2u + 2(a − 1)(u − 1) − ua = (u − 2)a + 2 > 0; when t < a and s = 2q + 2 + δ (δ ≥ 0),
2h ≥ 3u−1+(u+1)δ, and because (a−1)(u+1)−ua = a−u−1 ≥ 0 and (a−1)(3u−1)+2u ≥ 2ua,
the expression is nonnegative; when t = a, sa > 2b = (2q + 2)a forces s = 2q + 3 + δ (δ ≥ 0),
2h ≥ 4u − 2 + (u + 1)δ, and (a − 1)(4u − 2) ≥ ua for a ≥ 3, u ≥ 1 (split_linear_regime_lb).
Thus γr(Sa,b) = ra for all 1 ≤ r ≤ r0. Conversely, at r = r0 + 1, the pair (1, q) (when t < a,
giving R(1, q) = 2q + 2 and degree (2q + 1)a + t < (2q + 2)a) or (1, q + 1) (when t = a, giving
R(1, q + 1) = 2q + 4 and degree (2q + 3)a − 1 < (2q + 3)a) strictly beats (r0 + 1)a, proving
rlin(a, b) = r0.
For (ii), γ1(Sa,b) = a follows from (iii) since rlin ≥ 1. For any candidate (u, m) with
0 ≤ u ≤ a − 1, observe that da,b(u, m) − R(u, m) = m(a − 1 − u) + f (u), where f (u) :=
u(a + b) −
(u+2
2
)
+ 1. Because f (u + 1) − f (u) = a + b − u − 2 ≥ b ≥ 1 for 0 ≤ u ≤ a − 2 and
m(a − 1 − u) ≥ 0, every candidate with u ≥ 1 satisfies da,b(u, m) − R(u, m) ≥ f (1) = a + b − 2,
10
```

---

## Page 11

```text
Figure 1: Exact divisorial gonality sequences of complete split graphs Sa,b (Theorem 3.5) and
the exact initial linear regime rlin(a, b) = ⌊b/a⌋ + ⌈b/a⌉ (Theorem 4.1(iii)). Panel (a) displays
γr(S5,b) (1 ≤ b ≤ 5, up to g = 26), showing the b = 1 complete-graph baseline S5,1 = K6 and
the Hirzebruch F1 step structure for b ≥ 2. Panel (b) plots the staircase growth of rlin(a, b)
for a ∈ {3, 4, 5, 6}.
with equality at (1, 0) (where R(1, 0) = 2 and 0 + 1 ≤ a + b − 2), while u = 0 with m ≥ 2 gives
da,b(0, m) − (R(0, m) − 2) = m(a − 1) + 2 ≥ 2a (attained at (0, 2) since a + b − 2 ≥ 2); since
g +2 ≥ min(2a, a+b) for a ≥ 3, this yields γ2(Sa,b) = min(2a, a+b). Similarly for r = 3: u = 0
requires m ≥ 3 and gives at least 3a (and whenever 3a ≤ 2a + b − 1, we have b ≥ a + 1 ≥ 4,
so a + b − 2 ≥ 5 ≥ 3 and (0, 3) is admissible); u = 1 requires m ≥ 1 (as R(1, 0) = 2 < 3) and
gives da,b(1, m) − (R(1, m) − 3) ≥ (a − 2) + f (1) + 3 = 2a + b − 1 (attained at (1, 1), where
R(1, 1) = 4 and 1 + 1 ≤ a + b − 2); u ≥ 2 gives at least f (2) + 3 = 2a + 2b − 2 ≥ 2a + b − 1;
and g + 3 ≥ 2a + b − 1 for a ≥ 3, b ≥ 1, yielding γ3(Sa,b) = min(3a, 2a + b − 1). Parts (iv)
and (v) follow immediately from (i) and (ii): for a = 2, γ2 = 3 = γ1 + 1 iff b = 1, and
for a ≥ 3, min(2a, a + b) = a + 1 ⇐⇒ b = 1 (split_gonality_tight_iff); for a ≥ 4,
2 min(3a, 2a + b − 1) > 3 min(2a, a + b) ⇐⇒ a ≥ b + 3 (split_bn_slope_violation_r2).
Figure 1 illustrates the exact gonality sequences γr(S5,b) and the staircase law rlin(a, b).
Figure 2 highlights the Brill–Noether slope profiles γr(Sa,b)/r and the gonality gap γ2 − γ1:
across all 420 parameter pairs (a, b) ∈ [2, 15] × [1, 30] verified by our zero-float engine, S4,2
(g = 9, gonality sequence 4, 6, 9, 10, 12, 14, 15, 16, 18) is the unique complete split graph with
a ≥ 4 exhibiting no Brill–Noether slope violation γr+1/(r + 1) > γr/r across the entire special
range 1 ≤ r < g.
5 Universal Blow-Up Rank Lower Bound for Complete Multi-
partite Graphs
We now generalize the upper-bound construction of Theorem 3.5 from Sa,b to arbitrary com-
plete multipartite graphs Kn1,...,nℓ (ℓ ≥ 2). For any tuple c = (c1, . . . , cℓ) ∈ Zℓ ≥0 and integer
k ≥ 0, define
ϕ(c; k) :=
(k + 2
2
)
− 1 −
ℓ∑
i=1
((k − ci)+ + 1
2
)
, Φ(c) := max
k≥0
max
(
0, ϕ(c; k)
)
, (7)
where x+ = max(0, x). Geometrically, if C ⊂ Blp1,...,pℓ (P2) is a curve of class N H − ∑ℓ i=1 niEi
(whose arithmetic genus
(N −1
2
)
− ∑ i (ni 2 ) equals the graph genus g(Kn1,...,nℓ ) identically), then
11
```

---

## Page 12

```text
Figure 2: Brill–Noether slope profiles and gonality-tightness phase diagram for Sa,b (Theo-
rem 4.1). Panel (a) compares γr(Sa,b)/r for the unique monotone a ≥ 4 graph S4,2 against
violating curves S5,1 = K6, S5,2, and S5,4 (arrows mark strict upward jumps). Panel (b) maps
γ2(Sa,b) − γ1(Sa,b) = min(a, b) (for a ≥ 3), isolating the unique gonality-tight column b = 1
(Sa,1 = Ka+1) and marking r = 2 slope violations (a ≥ b + 3) with asterisks.
ϕ(c; k) is the expected projective dimension of the linear system |kH −∑ℓ i=1(k−ci)+Ei| passing
with multiplicity (k − ci)+ through the ℓ blown-up points pi.
Lemma 5.1 (Borrowing Positivity, Single-Step Drop, and Peak Cutoff). Let ℓ ≥ 2 and c =
(c1, . . . , cℓ) ∈ Zℓ ≥0.
(a) Peak Cutoff: If p ⁄= q are distinct indices with cp + cq ≤ k, then ϕ(c; k + 1) ≤
ϕ(c; k). In particular, letting c(1) ≥ c(2) be the two largest coordinates of c, Φ(c) =
max0≤k≤c(1)+c(2) max(0, ϕ(c; k)).
(b) Borrowing Positivity: Fix i ∈ {1, . . . , ℓ}. If ci + 1 ≤ ϕ(c; k) for some k ≥ 0, then
cj ≥ 1 for every j ⁄= i.
(c) Single-Step Borrowing Drop: If cj ≥ 1 for every j ⁄= i, let c(i) be obtained from c by
keeping ci fixed and replacing cj with cj − 1 for all j ⁄= i. Then for every k ≥ 0,
ϕ(c; k) ≤ max
(
0, ϕ(c(i); (k − 1)+) ) + ci + 1.
Proof. For (a), increasing k to k + 1 increases
(k+2
2
)
by k + 2, while for each t ∈ {p, q}
(since ct ≤ k) the term
((k−ct)++1
2
)
increases by k + 1 − ct; all other subtracted terms are
nondecreasing. Thus ϕ(c; k + 1) − ϕ(c; k) ≤ (k + 2) − (k + 1 − cp) − (k + 1 − cq) = cp + cq − k ≤ 0
(phiVal_noninc_above_top2).
For (b), suppose cj = 0 for some j ⁄= i. Then ∑ t ((k−ct)++1 2 ) ≥ (k+1 2 ) + ((k−ci)++1 2 ) , so
ϕ(c; k) ≤
(k+2
2
)
− 1 −
(k+1
2
)
−
((k−ci)++1
2
)
= k −
((k−ci)++1
2
)
≤ k − (k − ci)+ ≤ ci, contradicting
ci + 1 ≤ ϕ(c; k) (phi_borrowing_pos).
For (c), if k = 0 then ϕ(c; 0) = 0 and the bound is trivial. If k ≥ 1, then for every j ⁄= i,
since cj ≥ 1, we have (k − 1) − (cj − 1) = k − cj identically, so every non-i term in the sum is
unchanged. Meanwhile
(k+2
2
)
drops by k + 1, and the i-th subtracted term drops by (k − ci)+.
Therefore
ϕ(c; k) − ϕ(c(i); k − 1) = (k + 1) − (k − ci)+ ≤ ci + 1,
with exact equality whenever k ≥ ci (multipartite_borrowing_step).
12
```

---

## Page 13

```text
Theorem 5.2 (Universal Part-Uniform Rank Lower Bound for Complete Multipartite
Graphs). Let G = Kn1,...,nℓ (ℓ ≥ 2, N = ∑ℓ i=1 ni). For every tuple c = (c1, . . . , cℓ) with
0 ≤ ci ≤ N − ni − 1 (1 ≤ i ≤ ℓ), the part-uniform divisor U (c) satisfies
r
(
U (c)
)
≥ Φ(c). (8)
Consequently, for every r ≥ 1,
γr(Kn1,...,nℓ ) ≤ γPU r (Kn1,...,nℓ ) := min


 g + r, min 0≤ci≤N −ni−1
Φ(c)≥r
( ℓ∑
i=1
nici −
(
Φ(c) − r
)
) 
 .
(9)
Proof. We prove r(U (c)) ≥ Φ(c) by induction on ∑ℓ j=1 cj ≥ 0. If Φ(c) = 0, then U (c) ≥ 0 is
effective, so r(U (c)) ≥ 0 = Φ(c). Suppose Φ(c) ≥ 1, and let E ≥ 0 be an arbitrary effective
divisor of degree Φ(c); we show that U (c) − E is linearly equivalent to an effective divisor.
• If E(v) ≤ ci for every part i and every v ∈ Pi, then U (c) − E ≥ 0 is already effective.
• Otherwise, there exist a part i and a vertex v ∈ Pi with E(v) ≥ ci + 1. Since deg(E) =
Φ(c), we have ci + 1 ≤ Φ(c), so choosing k ≥ 0 attaining Φ(c) = ϕ(c; k) yields ci + 1 ≤
ϕ(c; k). By Lemma 5.1(b), cj ≥ 1 for every j ⁄= i. Borrowing at v (i.e. firing V \ {v})
adds degG(v) = N − ni ≥ ci + 1 chips to v, leaves every other vertex of Pi unchanged,
and removes 1 chip from every vertex of Pj (j ⁄= i). Hence
U (c) − (ci + 1)ev ∼ U (c(i)) + ( N − ni − (ci + 1) ) ev ≥ U (c(i)),
where N −ni −(ci +1) ≥ 0 by the hypothesis ci ≤ N −ni −1. Set E′ := E −(ci +1)ev ≥ 0.
By Lemma 5.1(c), deg(E′) = Φ(c) − (ci + 1) ≤ Φ(c(i)). Moreover, since ℓ ≥ 2 and
every j ⁄= i has c(i) j = cj − 1, we have ∑ℓ j=1 c(i) j = ∑ℓ j=1 cj − (ℓ − 1) < ∑ℓ j=1 cj ,
while c(i) j ≤ cj ≤ N − nj − 1 persists for all j. By the induction hypothesis on c(i),
r(U (c(i))) ≥ Φ(c(i)) ≥ deg(E′), so U (c(i)) − E′ is linearly equivalent to an effective
divisor, and therefore so is U (c) − E ∼
(
U (c) − (ci + 1)ev
)
− E′ ≥ U (c(i)) − E′.
This establishes (8). Inequality (9) follows immediately by subtracting Φ(c)−r arbitrary chips
from U (c) whenever Φ(c) ≥ r, together with Baker–Norine Riemann–Roch (2).
Remark 5.3 (Sharpness and Multi-Point Blow-Up Conjecture). We tested (9) against our exact
symmetry-quotiented Dhar superstable DP across 14 general complete multipartite graphs
(43,194 canonical q-superstable orbits, up to g = 19 for K3,3,3 and g = 17 for K2,2,2,2), as well
as all 2,316 individual part-uniform divisors with g ≤ 12 (Table 2 and Figure 3). Remarkably,
γr(Kn1,...,nℓ ) = γPU r (Kn1,...,nℓ ) holds for every rank r ≥ 1 on all 14/14 graphs. This motivates
the following natural conjecture, already proved for KN [4], all complete split graphs Sa,b
(Theorem 3.5), all r = 1 [8], and all r = 2, ℓ ≥ 3 (Theorem 6.2 below).
Conjecture 5.4 (Complete Multipartite Blow-Up Exactness). For every ℓ ≥ 2, every
(n1, . . . , nℓ) ∈ Zℓ ≥1, and every r ≥ 1, equality holds in (9): γr(Kn1,...,nℓ ) = γPU r (Kn1,...,nℓ ).
6 Second Gonality and Gonality-Tightness Rigidity (ℓ ≥ 3)
We now prove exactness of γ2 and completely classify gonality-tight complete multipartite
graphs for all ℓ ≥ 3.
13
```

---

## Page 14

```text
Table 2: Exact divisorial gonality sequences of 14 complete multipartite graphs computed via
symmetry-quotiented Dhar superstable DP, compared against the universal blow-up upper
bound γPU r of Theorem 5.2 (14/14 exact full-sequence matches across 43,194 canonical orbits).
Graph G g Orbits (γ1, γ2) Exact Special Gonality Sequence (γ1, . . . , γg ) γ = γPU
K1,2,2 4 20 (3, 5) 3, 5, 6, 8 Exact
K1,2,3 6 50 (3, 6) 3, 6, 7, 9, 10, 12 Exact
K2,2,2 7 150 (4, 6) 4, 6, 8, 10, 11, 12, 14 Exact
K1,2,4 8 105 (3, 6) 3, 6, 8, 10, 11, 13, 14, 16 Exact
K1,1,2,2 8 225 (4, 6) 4, 6, 8, 10, 12, 13, 14, 16 Exact
K1,3,3 9 175 (4, 7) 4, 7, 8, 11, 12, 14, 15, 16, 18 Exact
K2,2,3 10 525 (4, 7) 4, 7, 9, 11, 13, 14, 16, 17, 18, 20 Exact
K1,1,2,3 11 735 (4, 7) 4, 7, 9, 11, 13, 15, 16, 18, 19, 20, 22 Exact
K1,2,2,2 12 1,323 (5, 7) 5, 7, 10, 12, 14, 15, 17, 19, 20, 21, 22, 24 Exact
K2,2,4 13 1,470 (4, 8) 4, 8, 10, 12, 14, 16, 18, 19, 20, 22, 23, 24, 26 Exact
K2,3,3 14 2,352 (5, 8) 5, 8, 10, 13, 15, 16, 18, 20, 21, 23, 24, 25, 26, 28 Exact
K1,1,3,3 15 3,136 (5, 8) 5, 8, 10, 13, 15, 17, 18, 20, 22, 23, 25, 26, 27, 28, 30 Exact
K2,2,2,2 17 16,464 (6, 8) 6, 8, 12, 14, 16, 18, 20, 22, 23, 24, 26, 28, 29, 30, 31, 32, 34 Exact
K3,3,3 19 16,464 (6, 9) 6, 9, 12, 15, 17, 18, 21, 23, 24, 26, 27, 29, 30, 32, 33, 34, 35, 36, 38 Exact
Figure 3: Exact divisorial gonality sequences of general complete multipartite graphs versus
the universal blow-up upper bound Φ(c1, . . . , cℓ) of Theorem 5.2. Panel (a) displays exact
DP values (solid markers) overlaid with γPU r (hollow circles) for K3,3,3, K2,2,2,2, K1,2,2,2, and
K2,2,3, demonstrating 100% coincidence. Panel (b) shows the canonical q-superstable orbit
counts and genera across all 14 exhaustively verified complete multipartite graphs.
Lemma 6.1 (Complete Multipartite Cut Lower Bound and 3 × 3 Separation). Let ℓ ≥ 3,
n1, . . . , nℓ ≥ 1 with N = ∑ℓ t=1 nt and nmax = maxt nt. Let 0 ≤ bt ≤ nt and ut = nt − bt
(1 ≤ t ≤ ℓ) satisfy btot = ∑ t bt ≥ 2, utot = ∑ t ut ≥ 2, and bt < btot for every t (i.e. the burned
set B meets at least two parts). Set cut(B, U ) := ∑ℓ t=1 ut(btot − bt). Then:
(a) cut(B, U ) ≥ min
(
2(N − nmax), N − 1
)
.
(b) If btot ≥ 3 and utot ≥ 3, then cut(B, U ) ≥ min
(
2(N − nmax), N
)
.
Proof. We first prove (b), formally verified in Lean 4 as multipartite_burn_cut_strict_3x3.
Choose a part p maximizing bp.
• Case A (bp ≤ 1): Every t satisfies btot − bt ≥ btot − 1, so cut(B, U ) ≥ utot(btot − 1) =
(utot − 1)(btot − 2) + N − 2 ≥ 2 · 1 + N − 2 = N .
• Case B (bp ≥ 2): Write U ′ = utot − up and B′ = btot − bp ≥ 1, so U ′ + B′ = N − np ≥
14
```

---

## Page 15

```text
N − nmax, and decompose
cut(B, U ) = upB′ + U ′bp + ∑
t̸=p
ut(B′ − bt).
– If up ≥ 2, then upB′ + U ′bp ≥ 2(U ′ + B′) ≥ 2(N − nmax).
– If up = 1, then U ′ ≥ 2 and upB′ + U ′bp = N − 1 + (U ′ − 1)(bp − 1) − 1. If U ′ ≥ 3
or bp ≥ 3, this is already at least N . If U ′ = bp = 2, choose q ⁄= p with bq ≥ 1 and
a third part r /∈ {p, q} (using ℓ ≥ 3). If ur ≥ 1, then ur(B′ − br) ≥ urbq ≥ 1; if
ur = 0, then br = nr ≥ 1, and picking any t ⁄= p with ut ≥ 1 (necessarily t ⁄= r)
gives ut(B′ − bt) ≥ utbr ≥ 1. Adding +1 gives cut(B, U ) ≥ (B′ + 4) + 1 = N .
– If up = 0, then U ′ = utot ≥ 3. Choose q maximizing uq. If uq = utot, then bt = nt
for all t ⁄= q, so cut(B, U ) ≥ utot(N − nq) ≥ 2(N − nmax). Otherwise uq ≤ utot − 1,
so ∑ t̸=p utbt ≤ uqB′, giving ∑ t̸=p ut(B′ − bt) ≥ (U ′ − uq)B′ ≥ B′, and hence
cut(B, U ) ≥ U ′bp + B′ = N + (U ′ − 1)(bp − 1) − 1 ≥ N + 1 > N .
For (a), the only remaining cases are utot = 2 and btot = 2.
• If utot = 2: if both vertices of U lie in one part Pp, then bt = nt for all t ⁄= p, so
cut(B, U ) = 2(N − np) ≥ 2(N − nmax); if U meets two distinct parts Pp, Pq, then a
third part Pr (ℓ ≥ 3) has ur = 0 and br = nr ≥ 1, so cut(B, U ) = 2btot − (bp + bq) =
btot + ∑ t /∈{p,q} bt ≥ (N − 2) + 1 = N − 1.
• If btot = 2: since B meets two distinct parts Pp, Pq (bp = bq = 1), every t /∈ {p, q}
has bt = 0 and ut = nt, so cut(B, U ) = up + uq + 2 ∑ t /∈{p,q} ut = utot + ∑ t /∈{p,q} nt ≥
(N − 2) + 1 = N − 1 (since ℓ ≥ 3).
Theorem 6.2 (Exact Second Gonality and Gonality-Tightness Rigidity). Let G = Kn1,...,nℓ
with ℓ ≥ 3, 1 ≤ n1 ≤ · · · ≤ nℓ, and N = ∑ℓ i=1 ni ≥ 4. Then
γ1(G) = N − nℓ, γ2(G) = min
(
2(N − nℓ), N
)
. (10)
In particular, Kn1,...,nℓ (ℓ ≥ 3, N ≥ 4) is gonality-tight (γ2(G) = γ1(G) + 1) if and only if
nℓ = 1, i.e. G = KN .
Proof. The formula γ1(G) = N − nℓ is due to van Dobben de Bruyn and Gijswijt [8]. For the
upper bound on γ2(G), observe that since ℓ ≥ 3 and N ≥ 4:
• Every part satisfies N − ni − 1 ≥ 1, so U (1, . . . , 1) is admissible in Theorem 5.2 with
degree N and Φ(1, . . . , 1) ≥ ϕ(1, . . . , 1; 1) =
(3
2
)
− 1 = 2, giving γ2(G) ≤ N .
• Every part i < ℓ satisfies N − ni ≥ 3 (hence N − ni − 1 ≥ 2): indeed, the ℓ − 1 ≥ 2 parts
other than Pi include Pℓ and sum to N − ni; if N − ni ≤ 2, then ℓ = 3 and every part
other than Pi has size 1, forcing nℓ = 1, whence ni ≤ nℓ = 1 and N = 3, contradicting
N ≥ 4. Hence U (2, . . . , 2, 0) is admissible in Theorem 5.2 with degree 2(N − nℓ) and
Φ(2, . . . , 2, 0) ≥ ϕ(2, . . . , 2, 0; 2) =
(4
2
)
− 1 −
(3
2
)
= 2, giving γ2(G) ≤ 2(N − nℓ).
For the lower bound, let D ∈ Div(G) be any divisor of degree d ≤ min(2(N − nℓ), N ) − 1 ≤
N − 1; we prove r(D) ≤ 1. Because ℓ ≥ 3 and N ≥ 4, every vertex has degree at least 2
and at least two vertices have degree at least 3, so |E(G)| ≥ N > d. Assuming r(D) ≥ 0,
Björner–Lovász–Shor stabilization [3] yields a stable effective divisor D′ ∼ D (D′(v) < degG(v)
for all v ∈ V ). Since deg(D′) = d ≤ N − 1 < N , some vertex q ∈ V has D′(q) = 0. Run Dhar’s
burning algorithm from q on D′, partitioning V into the burned set B ∋ q and unburned set
U = V \ B.
15
```

---

## Page 16

```text
• If U = ∅, then D′ is q-reduced with D′(q) = 0, so r(D′) = 0 ≤ 1.
• If |U | = 1, say U = {w}, then w did not burn despite all degG(w) of its neighbors
burning, forcing D′(w) ≥ degG(w), contradicting the stability of D′.
Thus |U | ≥ 2, and every v ∈ U satisfies D′(v) ≥ |NG(v) ∩ B|, whence d ≥ ∑ v∈U D′(v) ≥
cut(B, U ).
Case A: B is contained in a single part Pi (btot = bi ≥ 1). Then V \ Pi ⊆ U , and every
v ∈ V \ Pi satisfies D′(v) ≥ bi. Since d ≤ 2(N − nℓ) − 1 < 2(N − ni), there exists u ∈ V \ Pi
with D′(u) ≤ 1; combined with D′(u) ≥ bi ≥ 1, this forces bi = 1 (so B = {q}) and D′(u) = 1.
Consider D′ − eu ≥ 0 of degree d − 1 ≤ min(2(N − nℓ), N − 1) − 1, and run Dhar’s burning
algorithm from q on D′ − eu, producing burned set B1 and unburned set U1 = V \ B1. Because
(D′ − eu)(q) = 0 and (D′ − eu)(u) = 0 < 1 = |NG(u) ∩ {q}|, we have {q, u} ⊆ B1, so B1
meets at least two parts. We cannot have |U1| = 1 (the unique w ∈ U1 satisfies w ⁄= u,
so (D′ − eu)(w) = D′(w) < degG(w) by stability), nor |U1| ≥ 2 (else Lemma 6.1(a) gives
d − 1 ≥ cut(B1, U1) ≥ min(2(N − nℓ), N − 1) > d − 1). Therefore U1 = ∅, so D′ − eu is
q-reduced with (D′ − eu)(q) = 0, whence r(D′ − eu − eq) = −1 and r(D′) ≤ 1.
Case B: B meets at least two parts (btot ≥ 2). By Lemma 6.1(a), d ≥ cut(B, U ) ≥
min(2(N − nℓ), N − 1). Since d ≤ min(2(N − nℓ) − 1, N − 1), we must have d = cut(B, U ) =
N − 1 < 2(N − nℓ), with D′(v) = 0 for all v ∈ B and D′(v) = |NG(v) ∩ B| for all v ∈ U . By
Lemma 6.1(b), either |U | = 2 or |B| = 2.
• Subcase B1 (|U | = 2, say U = {w1, w2}): Consider D′ − ew1 ≥ 0 and burn from q. All
of B burns (as D′ = 0 on B), then w1 burns (as (D′ − ew1 )(w1) = |NG(w1) ∩ B| − 1 <
|NG(w1) ∩ B|), leaving w2 as the sole unburned vertex; since D′(w2) < degG(w2) by
stability, w2 also burns. Thus D′ − ew1 is q-reduced with value 0 at q, so r(D′) ≤ 1.
• Subcase B2 (|B| = 2, say B = {q, z} with q ∈ Pi, z ∈ Pj , i ⁄= j): From the proof of
Lemma 6.1(a), N − 1 = cut(B, U ) = (N − 2) + ∑ t /∈{i,j} nt forces ∑ t /∈{i,j} nt = 1, so ℓ = 3
and the third part Pk = {w} is a singleton with D′(w) = 2, while every v ∈ U ∩ (Pi ∪ Pj )
has D′(v) = 1. Consider D′ − ew ≥ 0 and burn from q: B = {q, z} burns, then w burns
(2 burned neighbors > 2 − 1 = 1), and then every v ∈ U ∩ Pi has 2 burned neighbors
(z, w) > 1 = D′(v) and every v ∈ U ∩ Pj has 2 burned neighbors (q, w) > 1 = D′(v), so
all of V burns. Thus D′ − ew is q-reduced with value 0 at q, so r(D′) ≤ 1.
This proves γ2(G) = min(2(N − nℓ), N ). Finally, since N − nℓ ≥ 2 for ℓ ≥ 3, we have
min(2(N − nℓ), N ) = (N − nℓ) + 1 ⇐⇒ nℓ = 1 (multipartite_gonality_tight_iff).
Remark 6.3 (The Bipartite Boundary ℓ = 2). For complete bipartite graphs Ka,b with 2 ≤ a ≤
b (excluding trees K1,b of genus 0), K2,2 = C4 has genus g = 1 with γ1 = 2 and γ2 = 3 = γ1 + 1,
whereas K2,b (b ≥ 3) is hyperelliptic of genus b − 1 ≥ 2 with γ1 = 2 and γ2 = 4 ⁄= 3. When
a ≥ 3, Theorem 5.2 yields Φ(1, 1) = ϕ((1, 1); 2) =
(4
2
)
− 1 − 2
(2
2
)
= 3 (while Φ(2, 0) = 2 for
b ≥ 3), so subtracting one chip from U (1, 1) gives γ2(Ka,b) ≤ min(2a, a + b − 1). In particular,
γ2(Ka,a) ≤ 2a − 1 < 2a = min(2a, a + b) for every a ≥ 3 (exact DP gives γ2(K3,3) = 5,
γ2(K3,4) = 6, and γ2(K4,4) = 7), showing that the ℓ ≥ 3 formula min(2(N − nℓ), N ) strictly
changes at ℓ = 2 even though γ2(Ka,b) > γ1(Ka,b) + 1 still persists for a ≥ 3. Thus restricting
Theorem 6.2 to ℓ ≥ 3, N ≥ 4 cleanly isolates both the exact formula (10) and the rigidity locus
G = KN .
16
```

---

## Page 17

```text
7 Formal Verification, Zero-Float Computation, and Repro-
ducibility
Every algebraic and combinatorial core of this paper is independently certified at two com-
plementary levels (while the graph-theoretic Baker–Norine, Björner–Lovász–Shor, and Dhar
reduction arguments bridging graph divisors to these integer cores are proved directly in Sec-
tions 2–6):
1. Standalone Lean 4.36.0 Formalization (MultipartiteGonalityCore.lean, pack-
aged under lean/ locally and src/lean/ in the AIRR bundle): A self-contained,
Mathlib-free Lean 4.36.0 library (117,471 bytes, 2,451 lines, 85 declarations: 66 pub-
lic theorems and 19 definitions; SHA-256 b075d406d733bf02...) packaged with
lean- toolchain and lakefile.toml. It compiles cleanly via lake build under
-DwarningAsError=true with 0 sorry, 0 grind, and 0 custom axioms (only standard
Lean kernel axioms propext, Classical.choice, and Quot.sound, verified via #print
axioms).
2. Exact Zero-Float Python Verifier (verify_multipartite_gonality.py, pack-
aged under python/ locally and src/python/ in the AIRR bundle): Pure integer
verification (zero floating-point operations in any mathematical assertion; matplotlib
imported lazily solely inside figure generation) executing four exhaustive test suites:
• Check 1 (Theorem 3.5): 25/25 complete split graphs Sa,b (1 ≤ b ≤ 7 for a ∈ {2, 3},
1 ≤ b ≤ 6 for a = 4, and 1 ≤ b ≤ 5 for a = 5; up to g = 26, 422,045 superstable
orbits) match (5) identically across the entire special range 1 ≤ r ≤ g (and r =
g + 1, g + 2 via Baker–Norine Riemann–Roch).
• Check 2 (Theorem 4.1): All 420 parameter pairs (a, b) ∈ [2, 15] × [1, 30] confirm the
exact low-rank formulas, rlin(a, b), Serre involution on [0, a − 2] × [0, b − 1], tightness
b = 1, r = 2 slope violations a ≥ b + 3, and the uniqueness of S4,2 among a ≥ 4
split graphs with no slope violation.
• Check 3 (Theorems 5.2 and 6.2): All 14 complete multipartite graphs in Table 2
(43,194 canonical orbits, up to g = 19) satisfy γr(G) = γPU r (G) for all r (14/14 exact
match) and γ2(G) = min(2(N − nℓ), N ); additionally, 2,316 direct part-uniform
Dhar rank evaluations (g ≤ 12) confirm r(U (c)) ≥ Φ(c) with 0 failures and 1,430
exact equalities.
• Check 4 (Lemma 5.1): 1,117 sorted borrowing-step transitions across ℓ ∈ {2, 3, 4, 5}
confirm positivity and the ≤ ci + 1 drop with 0 failures.
8 Conclusion
We have established the exact divisorial gonality sequence of all complete split graphs Sa,b via
a discrete Hirzebruch F1 correspondence, deduced their exact initial linear regime, gonality-
tightness, and Brill–Noether slope-violation structure, proved a universal multi-point blow-up
rank lower bound Φ for all complete multipartite graphs Kn1,...,nℓ , and settled γ2 and com-
plete gonality-tightness rigidity for all ℓ ≥ 3. Two natural open directions remain: resolving
Conjecture 5.4 in full generality (extending our Fixed-S Master Inequality from a single non-
singleton part to arbitrary ℓ-part tuples (n1, . . . , nℓ)), and characterizing whether S4,2 remains
the unique non-violating complete split graph for all a ≥ 4, b ≥ 1.
17
```

---

## Page 18

```text
References
[1] Ivan Aidun, Frances Dean, Ralph Morrison, Teresa Yu, and Julie Yuan. Gonality sequences
of graphs. SIAM Journal on Discrete Mathematics, 35(2):814–839, 2021.
[2] Matthew Baker and Serguei Norine. Riemann–Roch and Abel–Jacobi theory on a finite
graph. Advances in Mathematics, 215(2):766–788, 2007.
[3] Anders Björner, László Lovász, and Peter W. Shor. Chip-firing games on graphs. European
Journal of Combinatorics, 12(4):283–291, 1991.
[4] Filip Cools and Marta Panizzut. The gonality sequence of complete graphs. The Electronic
Journal of Combinatorics, 24(4):#P4.1, 2017.
[5] Deepak Dhar. Self-organized critical state of sandpile automaton models. Physical Review
Letters, 64(14):1613–1616, 1990.
[6] Šimun Dropuljić and Yoav Len. On gonality-tight graphs. arXiv:2511.19138 [math.CO],
2025.
[7] Austin Fessler, David Jensen, Elizabeth Kelsey, and Noah Owen. On the semigroup of
graph gonality sequences. Australasian Journal of Combinatorics, 88(3):343–361, 2024.
[8] Josse van Dobben de Bruyn and Dion Gijswijt. Treewidth is a lower bound on graph
gonality. Algebraic Combinatorics, 3(4):941–953, 2020.
18
```
