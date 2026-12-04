# Standalone Lean 4 Mechanization of Kelly's Edge Lemma, Lovasz's 1972 Edge Reconstruction Theorem, Formal n=4 Threshold Sharpness, and Exact Prime Legendre Valuation

Canonical source of truth: `paper.pdf` (`ARR-2026-01PYB3Q92196PV85` v2).

--- Page 1 ---
Standalone Lean 4 Mechanization of Kelly’s Edge
Lemma, Lovász’s 1972 Edge Reconstruction Theorem,
Formal n = 4 Threshold Sharpness, and Exact Prime
Legendre Valuation
Major Revision (v2) of ARR-2026-01PYB3Q92196PV85
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We
present
a
complete,
standalone,
zero-dependency
Lean
4.36.0
mecha-
nization
(EdgeReconV2.lean,
2,200
lines,
zero
Mathlib
imports,
compiled
with
-DwarningAsError=true, zero sorry, zero native_decide, and zero custom axioms)
of the foundational combinatorial theorems of graph edge reconstruction together with
repaired arithmetic and degree-excess kernels. This major revision (v2) completely replaces
v1’s decoupled arithmetic fragments with real ﬁnite simple graphs (SimpleGraph n),
real symmetric-group permutations (Perm n with duplicate-free complete enumeration
allPerms n of Sn), real edge-decks (EdgeDeckIso), and complete machine-checked proofs
across four pillars: (1) complement edge-count identity 2(|E(G)| + |E(G)|) = n(n −1),
single-edge deletion, and embedding-to-isomorphism rigidity at equal edge counts; (2) iso-
morphism
invariance
of
embedding
counts
and
Kelly’s
Edge-Reconstruction
Lemma
(|E(G)| −|E(F)|) emb(F, G) = ∑
e∈E(G) emb(F, G −e), proving that the edge-deck DE(G)
uniquely determines emb(F, G) for every proper subgraph F with |E(F)|
<
|E(G)|;
(3)
pointwise
and
global
alternating
inclusion–exclusion
over
all
2|E(X)|
edge
sub-
sets,
edge-deck
diﬀerence
cancellation,
Lovász’s 1972 Edge Reconstruction Theorem
(4|E(G)| > n(n −1) ∧DE(G) ∼= DE(H) =⇒G ∼= H), and a constructive proof of threshold
sharpness at n = 4, m = 3 via K1,3̸ ∼= K3⊔K1 with identical edge-decks at 4m = 12 = n(n−1);
and (4) exact prime Legendre p-adic factorial valuation νp(R!) = ∑s
j=1⌊R/pj⌋(with repaired
explicit hypotheses IsPrime p and R < ps), graph-level Handshaking and high-degree excess
over H≥∆, and cross-multiplied scaled density closure eliminating v1’s vacuous ﬂoor division.
AuditAxioms.lean veriﬁes all 20 primary theorems (12 strictly in {propext, Quot.sound};
8 adding only Classical.choice), paired with an AST-audited zero-ﬂoat Python certiﬁer
(2,720 AST nodes, 0 violations) and a 6/6 passing adversarial red-team suite.
Subjects: Mathematics; Computer and information sciences.
Companion repository (MIT, tagged v1.0.0):
https://github.com/lluiseriksson/edge-reconstruction-certificates-v2
1
Introduction, Resolution of v1 Defects, and Epistemic Scope
Harary’s Edge Reconstruction Conjecture (1964) asserts that every ﬁnite simple graph G on n
vertices with m = |E(G)| ≥4 edges is uniquely determined up to isomorphism by its multiset of
single-edge-deleted cards DE(G) = {G −e : e ∈E(G)}. Two classical pillars anchor the entire
theory: Kelly’s Edge Lemma [1] (showing that DE(G) determines the number of embeddings
1
AIRR.SCIENCE  ·  ARR-2026-01PYB3Q92196PV85 v2  [Mathematics]  4 Dec 2026


--- Page 2 ---
of every graph F with |E(F)| < |E(G)|) and Lovász’s 1972 Edge Reconstruction Theorem [2]
(proving via alternating inclusion–exclusion over edge subsets that every graph with m > 1
2
(n
2
) is
edge-reconstructible, a bound that is strictly sharp at n = 4, m = 3 because K1,3 and K3 ⊔K1
share identical edge-decks).
Later work by Müller [3] lowered the suﬃcient density to m >
n log2 n, and recent linear-density approaches combine graph degree-excess decompositions, p-
adic Legendre factorial bounds, and multi-term error closures.
1.1
Complete Resolution of v1 Structural Defects
Version 1 of ARR-2026-01PYB3Q92196PV85 was downgraded during calibrated screening because
its Lean artifact formalized only 18 decoupled integer/list inequalities without real graphs, per-
mutations, or edge-decks, while exhibiting three concrete technical errors: (i) Proposition 1
conﬂated the truncated Legendre sum ∑s
j=1⌊R/pj⌋(valid as an upper bound for all p ≥2) with
exact νp(R!) without requiring primality and ps > R; (ii) Table 1 #18 wrote S1, E3, W < m/1034
without specifying numeric type (vacuously false in N ﬂoor division at m = 4000) and mixed
10−34 with 10−59; and (iii) C14 mismatched degree-excess indexing over H5 vs. Hk−1 and refer-
enced undeﬁned external operators Hw(P), γhi. Table 1 summarizes how v2 completely resolves
every defect using Lean 4 [4].
Table 1: Exact defect-by-defect resolution from v1 to v2 of ARR-2026-01PYB3Q92196PV85.
v1 Defect
Root Cause in v1
Complete Resolution in v2
No real graphs, Sn, or
edge-decks in Lean
Only 18 decoupled arithmetic/list
fragments
Real SimpleGraph n, Perm n, allPerms n,
EdgeDeckIso, Kelly’s Lemma, and full Lovász
1972 Theorem + n = 4 sharpness
(Thms. 2.1–3.4)
Proposition 1 conﬂated
truncated Legendre sum
with νp(R!)
Omitted primality and ps > R
hypotheses
Clean split: universal bound
(p −1)L(p, s, R) ≤R for all p ≥2 (Thm. 4.1)
vs. exact νp(R!) = L(p, s, R) for IsPrime p
and R < ps (Thm. 4.2)
Vacuous m/1034 ﬂoor
division in Table 1 #18
Unspeciﬁed numeric type;
4000/1034 = 0 in N
Exact cross-multiplied scaled closure
BS1, BE3, BW < m =⇒B(S1 + E3 + W) <
3m and S1 + E3 + W < m for every B ≥3
(Thm. 4.3)
C14 degree-excess index
mismatch
Abstract sum without graph
vertices
Graph-level Handshaking and uniﬁed excess
over H≥∆= {u : degG(u) ≥∆} for all ∆≥1
(Thm. 4.3)
Undeﬁned external
operators (Hw, γhi)
Relied on unprinted external
monograph
Self-contained PDF with complete proofs of
all 20 audited Lean theorems, 2,720-node
zero-ﬂoat veriﬁer, and 6/6 red-team suite
1.2
Explicit Epistemic Scope Boundary
To ensure strict epistemic precision:
1. 100% machine-checked in Lean 4.36.0 (EdgeReconV2.lean, 2,200 lines, 20 audited
theorems, zero sorry, zero custom axioms): Real ﬁnite simple graphs, complement
edge-count identity, edge deletion, complete duplicate-free symmetric group Sn enumera-
tion, embedding-to-isomorphism rigidity, isomorphism invariance, Kelly’s Edge Lemma, edge-
deck determination of proper subgraphs, pointwise and global Lovász alternating inclusion–
exclusion over all 2|E(X)| subsets, Lovász’s 1972 Edge Reconstruction Theorem (4|E(G)| >
n(n −1) =⇒G ∼= H), formal sharpness at n = 4, m = 3 (K1,3̸ ∼= K3 ⊔K1), universal trun-
cated Legendre upper bound, prime multiplicativity of νp, exact prime Legendre factorial
valuation (R < ps), graph-level Handshaking and high-degree excess over H≥∆, and exact
cross-multiplied scaled density closure.
2


--- Page 3 ---
2. Explicitly outside formal scope: This paper does not formalize Müller’s m > n log2 n
theorem, linear-density (m ≥1000n) analytic van der Corput / Charlier / Lie-commutator
edge reconstruction arguments, or Kruskal MST / bridge-restriction group decompositions;
rather, it provides a self-contained, zero-dependency Lean 4 formalization of the classical
Kelly–Lovász edge-reconstruction core together with exact repaired p-adic Legendre and
degree-excess kernels.
2
Pillars 1–2: Finite Simple Graphs, Sn, Edge-Decks, and Kelly’s
Edge Lemma
A ﬁnite simple undirected graph on vertex set Fin n is modeled by SimpleGraph n (symmet-
ric, loopless Boolean adjacency adj). Let allPairs n enumerate all canonical ordered pairs
(u, v) with u < v, let graphEdgeList G := (allPairs n).ﬁlter (G.adj), and let |E(G)| =
graphEdgeCount G. The complement G = complGraph G has G.adj u v = (u̸ = v) ∧¬G.adj u v,
and delEdge G a b deletes the single undirected edge {a, b}.
Theorem 2.1 (Canonical Pair Count, Complement Identity, and Edge Deletion). Lean 4:
length_allPairs, edgeCount_add_compl, edgeCount_delEdge.
For every n ∈N and G : SimpleGraph n:
1. 2 · |allPairs n| = n(n −1);
2. 2 · (|E(G)| + |E(G)|) = n(n −1);
3. If G.adj a b = true, then |E(delEdge G a b)| + 1 = |E(G)|.
Proof. For (1), each u ∈Fin n contributes n −1 −u pairs (u, v) with u < v, and induction gives
2 ∑n−1
u=0(n −1 −u) = n(n −1). For (2), every pair (u, v) ∈allPairs n has u̸ = v and therefore
belongs to exactly one of E(G) or E(G). For (3), deleting {a, b} removes the unique canonical
pair (min(a, b), max(a, b)) from the duplicate-free list graphEdgeList G, reducing its length by
1.
We represent permutations π ∈Sn as bijections Perm n with explicit inverse (fwd, inv,
left_inv, right_inv) and construct allPerms n inductively by extending each (k, σ) ∈Fin(n+
1) × Sn via extendPerm k σ (mapping n 7→k and i < n to skipFin k (σ(i))). A permutation
π is a subgraph embedding of F into G (IsSubgraphEmb F G π) if F.adj u v = true
=⇒
G.adj (π(u)) (π(v)) = true, and a graph isomorphism (IsGraphIso G H π) if both π embeds
G into H and π−1 embeds H into G. Let emb(F, G) := embCount F G := |{π ∈allPerms n :
IsSubgraphEmb F G π = true}|.
Theorem
2.2
(Complete
Sn
Enumeration,
Embedding
Rigidity,
and
Counting
Bounds). Lean 4:
mem_allPerms,
nodup_allPerms,
subgraphEmb_eq_edgeCount_implies_iso,
embCount_pos_self_and_zero_of_more_edges.
For every n ∈N and F, G, H : SimpleGraph n:
1. allPerms n is duplicate-free and contains every π : Perm n.
2. If IsSubgraphEmb G H π = true and |E(G)| = |E(H)|, then IsGraphIso G H π = true.
3. emb(G, G) ≥1 (witnessed by idn ∈Sn), and whenever |E(G)| < |E(F)|, emb(F, G) = 0.
Proof. Part (1) follows by induction on n using the exact inverse pair extendPerm /
restrictPerm and injectivity of extendPerm.
For (2), π maps the duplicate-free list E(G)
injectively (via mapCanonEdge) into E(H). Because both lists are duplicate-free of equal cardi-
nality, the image covers all of E(H) (nodup_subset_eq_length_mem), so π−1 embeds H into G.
For (3), idn embeds G into G, while any embedding of F into G injects E(F) into E(G), forcing
|E(F)| ≤|E(G)|.
3


--- Page 4 ---
Two graphs G, H : SimpleGraph n have isomorphic edge-decks (EdgeDeckIso G H) if
|E(G)| = |E(H)| and there exists a bijection ϕ: Fin |E(G)| →Fin |E(H)| such that G −ei ∼=
H −e′
ϕ(i) for every i.
Theorem 2.3 (Isomorphism Invariance and Kelly’s Edge-Reconstruction Lemma). Lean 4:
embCount_iso_invariant, kelly_edge_lemma, kelly_edge_deck_determines_proper_subgraphs.
For every n ∈N and F, G, H : SimpleGraph n:
1. If G1 ∼= G2, then emb(F, G1) = emb(F, G2).
2. Kelly’s Edge Lemma: If |E(F)| ≤|E(G)|, then
(|E(G)| −|E(F)|
) · emb(F, G) =
∑
e∈E(G)
emb(F, G −e).
3. Edge-deck determination: If EdgeDeckIso G H and |E(F)| < |E(G)|, then emb(F, G) =
emb(F, H).
Proof. For (1), left-composition π 7→τ ◦π by an isomorphism τ : G1 ∼= G2 bijects embeddings
of F into G1 with embeddings of F into G2. For (2), expand the right-hand side as a double
sum over e ∈E(G) and π ∈allPerms n, then exchange summation order (sum_map_double).
For a ﬁxed π, if π does not embed F into G then it cannot embed F into any G −e (inner
sum 0). If π embeds F into G, then π embeds F into G −e if and only if e /∈π(E(F)); since
|π(E(F))| = |E(F)| inside E(G), exactly |E(G)| −|E(F)| edges survive. Summing over all π
yields (|E(G)| −|E(F)|) emb(F, G). For (3), reindex the deck sum via the edge-deck bijection ϕ
and apply (1) to each paired card G −ei ∼= H −e′
ϕ(i), yielding (|E(G)| −|E(F)|) emb(F, G) =
(|E(G)|−|E(F)|) emb(F, H); canceling the positive factor |E(G)|−|E(F)| > 0 gives emb(F, G) =
emb(F, H).
3
Pillar 3:
Lovász’s 1972 Edge Reconstruction Theorem and
Formal n = 4 Sharpness
For any edge list S, let graphOfEdges S be the simple graph with edge set S, let allSubsets L
enumerate all 2|L| sublists of L, and let altSign k := (−1)k ∈Z.
Theorem
3.1
(Pointwise and Global Lovász Alternating Inclusion–Exclusion). Lean 4:
lovasz_inclusion_exclusion_perm, lovasz_inclusion_exclusion_global.
For every n ∈N and X, G : SimpleGraph n:
1. For every π ∈Sn and every non-diagonal edge list E,
1π(E)⊆E(G) =
∑
S⊆E
(−1)|S| 1π(S)⊆E(G)
in Z.
2. Summing over all π ∈Sn gives the exact complement-embedding identity:
emb(X, G) =
∑
S⊆E(X)
(−1)|S| emb(graphOfEdges S, G)
in Z.
Proof. Part (1) is proved by structural induction on E:
prepending an edge e splits
allSubsets(e :: E) into sublists S ⊆E (sign (−1)|S|) and e :: S (sign −(−1)|S|, indicator
1π(e)∈E(G)·1π(S)⊆E(G)), factoring the sum as (1−1π(e)∈E(G))·1π(E)⊆E(G) = 1π(e::E)⊆E(G). Part (2)
sums (1) over π ∈allPerms n and swaps summation order (sumIntList_swap).
4


--- Page 5 ---
Theorem
3.2
(Lovász
Edge-Deck
Diﬀerence
Cancellation).
Lean
4:
lovasz_edge_deck_difference_identity.
If EdgeDeckIso G H and |E(X)| = |E(G)|, then
emb(X, G) −emb(X, H) = (−1)|E(X)| (emb(X, G) −emb(X, H)
)
in Z.
Proof. Subtract Theorem 3.1(2) for G and H.
In the duplicate-free list allSubsets(E(X)),
every sublist S̸ = E(X) has |S| < |E(X)| = |E(G)|, so |E(graphOfEdges S)| ≤|S| < |E(G)|. By
Kelly’s Edge Lemma (Theorem 2.3(3)), emb(graphOfEdges S, G) = emb(graphOfEdges S, H)
for every proper sublist S̸ = E(X), canceling all 2|E(X)| −1 proper terms and leaving only
S = E(X).
Theorem
3.3
(Lovász’s
1972
Edge
Reconstruction
Theorem).
Lean
4:
lovasz_edge_reconstruction_theorem.
For every n ∈N and every pair of graphs G, H : SimpleGraph n, if EdgeDeckIso G H
and n(n −1) < 4|E(G)| (equivalently |E(G)| >
1
2
(n
2
)), then there exists π
∈Sn with
IsGraphIso G H π = true.
Proof. From |E(G)| = |E(H)|, Theorem 2.1(2), and n(n −1) < 4|E(G)|, both complements
satisfy |E(G)| < |E(G)| and |E(H)| < |E(G)|. By Theorem 2.2(3), emb(G, G) = emb(G, H) = 0.
Setting X = G in Theorem 3.2 gives (−1)|E(G)|(emb(G, G) −emb(G, H)) = 0; multiplying by
(−1)|E(G)| yields emb(G, H) = emb(G, G) ≥1. Extracting any π witnessing emb(G, H) ≥1 and
applying Theorem 2.2(2) yields IsGraphIso G H π = true.
Theorem 3.4 (Formal Sharpness of Lovász’s Threshold at n
=
4, m
=
3). Lean 4:
lovasz_threshold_sharp_n4_m3.
On n
=
4 vertices, the star K1,3 (graphK13) and triangle-plus-isolated-vertex K3 ⊔K1
(graphK3Iso) satisfy:
1. 4|E(K1,3)| = 12 = 4(4 −1) (exact equality at the Lovász threshold);
2. EdgeDeckIso K1,3 (K3 ⊔K1) (all three cards of both graphs are isomorphic to P3 ⊔K1);
3. ∀π ∈S4, IsGraphIso K1,3 (K3 ⊔K1) π = false.
Proof. Explicit permutations pair all three edge-deleted cards: (0 2)(1 3) for card 0, (0 1)(2 3) for
card 1, and id4 for card 2. Conversely, if π were an isomorphism K1,3 ∼= K3 ⊔K1, then since
vertex 0 is adjacent to 1, 2, 3 in K1,3, all four images π(0), π(1), π(2), π(3) would lie in {0, 1, 2},
contradicting π(π−1(3)) = 3.
4
Pillar 4: Exact Prime Legendre Valuation, Degree-Excess, and
Scaled Closure
Let legendreSum p s R := ∑s
j=1⌊R/pj⌋and let padicVal p m denote the exact p-adic valuation
νp(m) deﬁned by well-founded division recursion for p ≥2.
Theorem 4.1 (Universal Truncated Legendre Upper Bound and Prime Multiplicativity). Lean 4:
legendre_truncated_upper_bound, padicVal_mul.
1. For every integer p ≥2 (prime or composite) and all s, R ∈N, (p−1) legendreSum p s R ≤R.
2. If IsPrime p and a, b > 0, then νp(ab) = νp(a) + νp(b).
Proof. For (1), induction on k proves the stronger invariant (p−1) legendreSum p k R+⌊R/pk⌋≤
R using p⌊R/pk+1⌋≤⌊R/pk⌋. For (2), write a = pνp(a)qa and b = pνp(b)qb with p ∤qa and
p ∤qb; then pνp(a)+νp(b) | ab, and Euclid’s primality lemma precludes p | qaqb, giving νp(ab) =
νp(a) + νp(b).
5


--- Page 6 ---
Theorem 4.2 (Exact Prime Legendre Factorial Valuation (Repaired Proposition 1)). Lean 4:
legendre_prime_factorial_exact.
For every prime p (IsPrime p), every R ∈N, and every truncation depth s ∈N with R < ps:
νp(R!) =
s
∑
j=1
⌊R
pj
⌋
,
pνp(R!) | R!,
pνp(R!)+1 ∤R!.
Proof. Induct on R.
For R = 0, νp(1) = 0 = legendreSum p s 0.
For R →R + 1 with
R + 1 < ps, each term satisﬁes ⌊(R + 1)/pj⌋= ⌊R/pj⌋+ 1pj|(R+1); summing over j = 1, . . . , s
adds min(s, νp(R+1)) = νp(R+1) (since pνp(R+1) ≤R+1 < ps =⇒νp(R+1) < s). Combining
with Theorem 4.1(2) yields νp((R + 1)!) = νp(R + 1) + νp(R!) = legendreSum p s (R + 1).
Theorem 4.3 (Graph-Level Handshaking, High-Degree Excess, and Scaled Closure). Lean 4:
handshaking_and_high_degree_excess, scaled_density_contradiction_closure.
1. For every G : SimpleGraph n and ∆≥1, letting H≥∆:= {u ∈Fin n : degG(u) ≥∆}:
∑
u∈Fin n
degG(u) = 2|E(G)|
and
2|E(G)| ≤
∑
u∈H≥∆
degG(u) + (∆−1) n.
2. For any scale B ≥3 (e.g. B = 1034 or B = 1059), m ≥1, and S1, E3, W ∈N satisfying BS1 <
m, BE3 < m, and BW < m, we have B(S1 + E3 + W) < 3m and strictly S1 + E3 + W < m.
Proof. For (1), partition each vertex’s neighbors into v > u and v < u; by symmetry of G.adj and
double-sum exchange, each half sums to |E(G)|. Every vertex outside H≥∆has degree ≤∆−1,
bounding their combined contribution by (∆−1)n. For (2), adding the three inequalities gives
B(S1 + E3 + W) < 3m ≤Bm, whence S1 + E3 + W < m.
5
Mechanization Audit, Zero-Float Veriﬁcation, and Red-Team
Suite
5.1
Complete 20-Theorem Lean 4.36.0 Axiom Ledger
lean/EdgeReconV2.lean (2,200 lines, zero Mathlib imports) compiles cleanly under Lean 4.36.0
with -DwarningAsError=true (exit code 0, zero warnings, zero sorry, zero native_decide, zero
custom axioms). Table 2 lists all 20 primary theorems audited by lean/AuditAxioms.lean: 12
depend strictly on {propext, Quot.sound} and 8 add only Classical.choice.
5.2
Zero-Float Computational Certiﬁcates and Red-Team Veriﬁcation
The pure-stdlib certiﬁer scripts/verify_edge_recon_v2.py passes its self-AST zero-ﬂoat audit
(2,720 AST nodes, 0 violations) and emits verification_report.json:
1. Seven dense graphs plus sharp n = 4 boundary (Table 3, Figure 1a): Across
K4−e, K4, W4, K5−e, K5, K3,3, K6−3e (up to 6! = 720 permutations), independently veri-
ﬁes Kelly’s Edge Lemma across 5 proper subgraphs each, exact |Aut(G)| and emb(G, G) =
0, the full alternating inclusion–exclusion sum over up to 210
= 1,024 subsets, and
Handshaking/degree-excess across ∆∈{2, 3, 4, 5}. At the sharp boundary n = 4, m = 3, veri-
ﬁes K1,3̸ ∼= K3⊔K1, identical edge-decks, and the exact diﬀerence identity 0−6 = (−1)3(6−0).
2. Exact prime Legendre valuation up to 100! (Table 4, Figure 1b):
Across p ∈
{2, 3, 5, 7, 11} and R ∈{10, 25, 50, 100}, veriﬁes νp(R!) = legendreSum p s R by exact
arbitrary-precision division of R!, plus necessity counterexamples (p = 2, s = 1, R = 10:
5 < 8; composite p = 6, s = 2, R = 10: 1 < 4 while 5 · 1 ≤10).
6


--- Page 7 ---
Table
2:
Complete
20-theorem
Lean
4.36.0
axiom
audit
(AuditAxioms.lean,
-DwarningAsError=true).
#
Lean Theorem Symbol
Paper Ref.
Veriﬁed Axiom Footprint
1
length_allPairs
Thm. 2.1
{propext, Quot.sound}
2
edgeCount_add_compl
Thm. 2.1
{propext, Quot.sound}
3
edgeCount_delEdge
Thm. 2.1
{propext, Quot.sound}
4
mem_allPerms
Thm. 2.2
{propext, Quot.sound}
5
nodup_allPerms
Thm. 2.2
{propext, Quot.sound}
6
subgraphEmb_eq_edgeCount_implies_iso
Thm. 2.2
{propext, Quot.sound}
7
embCount_pos_self_and_zero_of_more_edges
Thm. 2.2
{propext, Classical.choice, Quot.sound}
8
embCount_iso_invariant
Thm. 2.3
{propext, Classical.choice, Quot.sound}
9
kelly_edge_lemma
Thm. 2.3
{propext, Classical.choice, Quot.sound}
10
kelly_edge_deck_determines_proper_subgraphs
Thm. 2.3
{propext, Classical.choice, Quot.sound}
11
lovasz_inclusion_exclusion_perm
Thm. 3.1
{propext, Classical.choice, Quot.sound}
12
lovasz_inclusion_exclusion_global
Thm. 3.1
{propext, Classical.choice, Quot.sound}
13
lovasz_edge_deck_difference_identity
Thm. 3.2
{propext, Classical.choice, Quot.sound}
14
lovasz_edge_reconstruction_theorem
Thm. 3.3
{propext, Classical.choice, Quot.sound}
15
legendre_truncated_upper_bound
Thm. 4.1
{propext, Quot.sound}
16
padicVal_mul
Thm. 4.1
{propext, Quot.sound}
17
legendre_prime_factorial_exact
Thm. 4.2
{propext, Quot.sound}
18
handshaking_and_high_degree_excess
Thm. 4.3
{propext, Quot.sound}
19
scaled_density_contradiction_closure
Thm. 4.3
{propext, Quot.sound}
20
lovasz_threshold_sharp_n4_m3
Thm. 3.4
{propext, Quot.sound}
3. 6/6 adversarial red-team suite (tests/test_redteam.py): Tests AST tamper rejection,
Kelly card forgery detection, Lovász sharpness boundary, truncated/composite Legendre re-
jection, scaled closure vs. v1’s vacuous 4000//1059 = 0, and live Lean 4.36.0 compilation plus
exact 20-theorem name-by-name and 12/8 axiom-split veriﬁcation.
K1, 3 vs K3+K1
K4−e
K4
W4
K5−e
K5
K3, 3
K6−3e
0
2
4
6
8
10
12
14
Edges
sharp
+2
+3
+3
+4
+5
+1.5
+4.5
(a) Lovász Edge-Density Threshold & Sharpness (Thms. 3.3, 3.4)
Edge count |E(G)| (red: sharp boundary 4m = n(n −1))
Lovász threshold 1
2(n
2) = n(n −1)
4
10
25
50
100
Factorial argument R (verified by exact big-int divisibility up to 100! )
0
20
40
60
80
100
p-adic valuation νp(R! )
Dotted: bound R/(p −1)
(b) Exact Prime Legendre Valuation & Upper Bound (Thms. 4.1, 4.2)
p = 2: exact νp(R! ) (ν2(100! ) = 97)
p = 3: exact νp(R! ) (ν3(100! ) = 48)
p = 5: exact νp(R! ) (ν5(100! ) = 24)
p = 7: exact νp(R! ) (ν7(100! ) = 16)
p = 11: exact νp(R! ) (ν11(100! ) = 9)
Figure 1: Zero-ﬂoat computational veriﬁcation of Theorems 3.3, 3.4, 4.1, and 4.2. (a) Edge
counts vs. the Lovász threshold 1
2
(n
2
) across the sharp non-reconstructible n = 4, m = 3 pair
(K1,3 vs. K3 ⊔K1) and 7 dense benchmark graphs. (b) Exact prime Legendre valuations νp(R!)
veriﬁed by exact factorial divisibility up to 100! compared against the universal upper bound
R/(p −1).
Licensing, Provenance, and AI Assistance Disclosure
The manuscript text and ﬁgures are licensed under CC-BY-4.0; metadata and veriﬁcation JSON
data under CC0-1.0; and all Lean 4 proofs, Python scripts, and tests under the MIT License
at https://github.com/lluiseriksson/edge-reconstruction-certificates-v2 (release
v1.0.0). This work was produced with the assistance of Google Antigravity for Lean 4 proof
7


--- Page 8 ---
Table 3: Certiﬁed Kelly’s Edge Lemma, Lovász inclusion–exclusion, and |Aut(G)| across 7 dense
graphs + sharp boundary.
Graph G
n
|E(G)|
|E(G)|
|Aut(G)|
emb(G, G)
Kelly
IE subsets
4m > n(n−1)
K1,3 vs. K3 ⊔K1
4
3
3
6
0/6
sharp
8
No (12 = 12)
K4−e
4
5
1
4
0
5
32
Yes
K4
4
6
0
24
0
5
64
Yes
W4
5
8
2
8
0
5
256
Yes
K5−e
5
9
1
12
0
5
512
Yes
K5
5
10
0
120
0
5
1,024
Yes
K3,3
6
9
6
72
0
5
512
Yes
K6−3e
6
12
3
48
0
5
—
Yes
Table 4: Exact prime Legendre factorial valuations νp(R!) veriﬁed by exact big-integer division
up to 100!.
p
R
s
ps
νp(R!)
(p −1)νp
p
R
s
ps
νp(R!)
(p −1)νp
2
10
4
16
8
8
5
50
3
125
12
48
2
25
5
32
22
22
5
100
3
125
24
96
2
50
6
64
47
47
7
10
2
49
1
6
2
100
7
128
97
97
7
25
2
49
3
18
3
10
3
27
4
8
7
50
3
343
8
48
3
25
3
27
10
20
7
100
3
343
16
96
3
50
4
81
22
44
11
10
1
11
0
0
3
100
5
243
48
96
11
25
2
121
2
20
5
10
2
25
2
8
11
50
2
121
4
40
5
25
3
125
6
24
11
100
2
121
9
90
engineering, zero-ﬂoat veriﬁcation scripting, and manuscript preparation; all mathematical claims
are independently machine-checked by Lean 4.36.0 and reproduced by the public continuous-
integration suite.
References
[1] P. J. Kelly, “A congruence theorem for trees,” Paciﬁc Journal of Mathematics, vol. 7, no. 1,
pp. 961–968, 1957.
[2] L. Lovász, “A note on the line reconstruction problem,” Journal of Combinatorial Theory,
Series B, vol. 13, no. 3, pp. 309–310, 1972.
[3] V. Müller, “The edge reconstruction hypothesis is true for graphs with more than n · log2 n
edges,” Journal of Combinatorial Theory, Series B, vol. 22, no. 3, pp. 281–283, 1977.
[4] L. de Moura and S. Ullrich, “The Lean 4 theorem prover and programming language,” in
CADE-28, LNCS vol. 12699, Springer, pp. 625–635, 2021.
8

