# Walsh-Hadamard Hyperplane Separators and Sub-Volume Collapse of Scramble Number and Screewidth on Hypercubes and Cartesian Powers

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-0F6MXGVEAH9YJ8AT v1 [Mathematics] 28 Nov 2026
Walsh–Hadamard Hyperplane Separators and
Sub-Volume Collapse of Scramble Number and
Screewidth on Hypercubes and Cartesian Powers
Lluis Eriksson∗
November 28, 2026
Abstract
In tropical algebraic geometry on graphs and chip-ﬁring, the scramble number sn(G) and
its tree-cut upper bound, the screewidth scw(G), sit in the fundamental hierarchy
tw(G) ≤ sn(G) ≤ scw(G) and sn(G) ≤ dgon(G),
where tw(G) is treewidth and dgon(G) is divisorial gonality. For the n-dimensional hyper-
cube Qn, placing one chip on every vertex of one bipartition class yields dgon(Qn) ≤ 2n−1,
and the Hypercube Gonality Conjecture predicts dgon(Qn) = 2n−1 for all n ≥ 1. While
sn(Qn) = scw(Qn) = 2n−1 holds for 1 ≤ n ≤ 5, the asymptotic behavior of sn(Qn) and
scw(Qn) for n ≥ 6 has remained open.
We resolve the asymptotic scale of both sn(Qn) and scw(Qn) up to a single logarithmic
factor and prove a universal sub-volume collapse across all Cartesian graph powers:
1. Universal Star-Separator Obstruction and Product Lifting (Theorem 2.3):
Any vertex partition V (G) = S ⊔⨆ σ∈I Cσ with pairwise non-adjacent cells induces a zero-
tunneling star tree-cut decomposition of exact width max(|S|, maxσ |Cσ |, maxσ |∂G(Cσ )|),
directly bounding both sn(G) and scw(G), and lifting multiplicatively to G□H by a factor
|V (H)|.
2. Exact Walsh–Hadamard Hyperplane Separator Theorem (Theorem 3.2): On
Q2k (k ≥ 1), the k orthogonal signed Walsh–Hadamard forms Lj (x) = ∑ α(−1)αj (2xα −
1) obey the congruence Lj (x) ≡ Lj′ (x) (mod 4) (k ≥ 2). Consequently, the zero-
hyperplane union Sk = {x : ∃j, Lj (x) = 0} is an independent set of Q2k , the 2k sign cells
Cσ are pairwise non-adjacent and transitively isomorphic under involutive XOR coordi-
nate permutations Πτ ∈ Aut(Q2k ), and every cell obeys the exact boundary-separator
identity |∂Q2k (Cσ )| = |Sk| > |Cσ |. Hence sn(Q2k ) ≤ scw(Q2k ) ≤ |Sk| ≤ k
( 2k
2k−1
)
, and
Cartesian lifting yields
Ω
( 2n
√n
)
≤ tw(Qn) ≤ sn(Qn) ≤ scw(Qn) ≤ 2√ 3 log2 n√n 2n (∀n ≥ 4).
Thus no scramble or tree-cut screewidth certiﬁcate can ever achieve Ω(2n) on Qn, and con-
ditional on the Hypercube Gonality Conjecture, dgon(Qn)/ sn(Qn) = Ω(√n/ log n) →
∞.
3. Sharp Phase Transition at n = 6 and Explicit Coding Witnesses (Theo-
rem 4.1): Explicit distance-4 code-ball and extended binary Golay [24, 12, 8] star sep-
arators certify scw(Q6) ≤ 30 < 32, scw(Q7) ≤ 56 < 64, scw(Q8) ≤ 112 < 128, and
scw(Q24) ≤ 1771 2048 223; exact inclusion-exclusion evaluates |S3| = 120, |S4| = 28,672 = 7 8 215,
and |S5| = 1,741,440,992 ≈ 0.8109 · 231; and a self-contained Harper majority-scramble
proof certiﬁes sn(Qn) = Ω(2n/√n).
∗Independent researcher; AIRR.SCIENCE (editor@airr.science). Authored with AI assistance (Google
Antigravity) for proof exploration, Lean 4.36.0 formalization, zero-ﬂoat integer veriﬁcation, and manuscript
drafting.
1
```

---

## Page 2

```text
4. Universal Cartesian-Power Collapse (Theorem 5.1): Extending Walsh–Hadamard
separators via balanced 2-labelings (even |V (G)|) and 3-band Cauchy–Schwarz trinomial
slices (odd |V (G)|) proves sn(G□n) ≤ scw(G□n) = OG
(
log n√n |V (G)|n
)
for every nontriv-
ial ﬁnite simple graph G (|V (G)| ≥ 2, ∆(G) ≥ 1), including all q-ary Hamming graphs
H(n, q) = K □n q and discrete tori C □n m .
Core structural, algebraic, binomial, trinomial, asymptotic, and ﬁnite-witness pillars (72
declarations: 25 public theorems, 22 private lemmas, 25 deﬁnitions/structures) are machine-
checked in standalone Lean 4.36.0 with zero external dependencies, zero sorry, zero grind,
and zero custom axioms, corroborated by zero-ﬂoat integer/rational veriﬁcation in Python.
Keywords: scramble number, screewidth, divisorial gonality, hypercube, Walsh–Hadamard,
chip-ﬁring, tree-cut decomposition, Lean 4.
MSC 2020: 05C57, 14T15, 05C40, 05C76, 94B05.
1 Introduction
Divisorial gonality dgon(G) is the tropical and combinatorial analogue of the gonality of an
algebraic curve, deﬁned via the Baker–Norine chip-ﬁring game on a ﬁnite connected graph
G [3, 2]: it is the minimum degree of a rank-1 divisor on G, equivalently the minimum number
of chips that can be placed on V (G) so that for every target vertex v ∈ V (G), a sequence of
legal chip-ﬁring moves places at least one chip on v without creating debt anywhere. Computing
dgon(G) is NP-hard in general, and establishing tight lower bounds has become a central theme
in tropical graph theory.
Following the breakthrough proof by van Dobben de Bruyn and Gijswijt [11] that treewidth
lower-bounds divisorial gonality (tw(G) ≤ dgon(G)), Harp, Jackson, Jensen, and Speeter [7] and
Echavarria et al. [6] introduced the scramble number sn(G), generalizing brambles to collections
of arbitrary connected subgraphs (eggs). Subsequently, Cenek et al. [4] introduced screewidth
scw(G) via tree-cut decompositions as a min–max structural upper bound on scramble number,
establishing the chain
tw(G) ≤ sn(G) ≤ scw(G), sn(G) ≤ dgon(G). (1)
A ﬂagship testing ground for (1) is the n-dimensional hypercube Qn on 2n vertices [1, 6, 4].
Because Qn is bipartite with color classes of size 2n−1, placing one chip on every vertex of one
bipartition class deﬁnes a rank-1 divisor (ﬁring the chip-bearing class sends n chips to every
vertex of the opposite class), giving dgon(Qn) ≤ 2n−1. The Hypercube Gonality Conjecture
asserts that this bound is sharp for every n ≥ 1:
dgon(Qn) ?= 2n−1.
For 1 ≤ n ≤ 5, uniform scrambles and screewidth conﬁrm sn(Qn) = scw(Qn) = dgon(Qn) =
2n−1 [6, 4]. At n = 6, Cenek et al. [4] observed that sn(Q6) < 32, leaving open both the exact
values for n ≥ 6 and the fundamental asymptotic question: does sn(Qn) (or scw(Qn)) remain
Θ(2n) as n → ∞, or does it collapse to o(2n)?
Why classical Harper orderings fail. Two classical isoperimetric orderings of Qn illustrate
the obstruction to bounding scw(Qn) below 2n−1. The simplicial (Hamming-weight) ordering of
Harper’s vertex-isoperimetric theorem [9] partitions V (Qn) into layers of maximum size
( n
⌊n/2⌋
)
∼√
2
πn 2n, establishing tw(Qn) ≤ pw(Qn) ≤ ( n ⌊n/2⌋ ) [5], yet the edge cut between adjacent middle
layers has size ⌈n/2⌉
( n
⌊n/2⌋
)
∼
√
n
2π 2n ≫ 2n−1. Conversely, the lexicographic ordering of Harper’s
edge-isoperimetric theorem [8] minimizes edge cuts for ﬁxed subset sizes, yet its maximum preﬁx
cutwidth is ⌊2n+1/3⌋ ≈ 4 3 · 2n−1 > 2n−1. Neither ordering can separate Qn below 2n−1.
2
```

---

## Page 3

```text
Our contribution. We resolve the asymptotic scale of both sn(Qn) and scw(Qn) by intro-
ducing Walsh–Hadamard hyperplane separators: instead of cutting Q2k along one Hamming-
weight hyperplane (huge edge boundary) or coordinate subcubes (huge vertex separator), we
simultaneously delete the zero-hyperplanes of k = log2 n orthogonal signed Walsh–Hadamard
linear forms L0, . . . , Lk−1. A striking arithmetic rigidity—the mod-4 congruence Lj (x) ≡ Lj′ (x)
(mod 4) for all k ≥ 2—forces the hyperplane union Sk to be an independent set of Q2k , while
involutive XOR coordinate permutations act transitively on all 2k complementary sign cells
Cσ. Consequently, the total boundary |E(Uk, Sk)| = 2k|Sk| (where Uk := V (Q2k ) \ Sk) di-
vides identically across the 2k isomorphic cells, giving the exact identity |∂Q2k (Cσ)| = |Sk|
and collapsing scw(Qn) all the way down to O
(
log n√n 2n
)
—within a single logarithmic factor of
tw(Qn) = Θ(2n/√n). We further establish explicit coding-theoretic certiﬁcates for the phase
transition at n = 6 (Q6, Q7, Q8, Q24), exact inclusion-exclusion counts up to Q32 (232 ≈ 4.29×109
vertices), a self-contained Harper majority-scramble lower bound, and a universal generalization
proving sn(G□n) ≤ scw(G□n) = OG
(
log n√n |V (G)|n
)
for every nontrivial ﬁnite simple graph G
(|V (G)| ≥ 2, ∆(G) ≥ 1, both even and odd orders).
2 Universal Star-Separator Obstruction and Product Lifting
Let G = (V, E) be a ﬁnite simple graph. For A ⊆ V , let ∂G(A) := {uv ∈ E : u ∈ A, v /∈ A}
denote its edge boundary, and ∂V (A) := {v ∈ V \ A : ∃u ∈ A, uv ∈ E} its exterior vertex
boundary.
Deﬁnition 2.1 (Scramble, order, and screewidth [7, 6, 4]). A scramble on G is a nonempty
collection S of nonempty connected vertex subsets (eggs) of G. Its hitting number h(S) is the
minimum cardinality of a set W ⊆ V meeting every E ∈ S. Its egg-cut number e(S) is the
minimum of |∂G(A)| over all bipartitions (A, V \ A) for which there exist E1, E2 ∈ S with
E1 ⊆ A and E2 ⊆ V \ A (with e(S) := ∞ if no such bipartition exists). The order of S is
‖S‖G := min(h(S), e(S)), and the scramble number is sn(G) := maxS ‖S‖G.
A tree-cut decomposition (T, X ) of G consists of a tree T and a partition X = {Xt : t ∈ V (T )}
of V (G) (empty bags permitted). For each edge e ∈ E(T ), deleting e partitions V (G) into
(Ae, Be) with adhesion adh(e) := |EG(Ae, Be)|. For each node t ∈ V (T ), a tunneling edge at t
is an edge uv ∈ E(G) whose endpoints lie in distinct components of T − t; the node width of t
is |Xt| plus the number of tunneling edges at t. The screewidth scw(T, X ) is the maximum over
all edge adhesions and node widths, and scw(G) := min(T,X ) scw(T, X ).
Deﬁnition 2.2 (Star separator). A star separator of G is a partition V (G) = S ⊔ ⨆ σ∈I Cσ
(with I ﬁnite, possibly empty) such that no edge of G connects a vertex in Cσ to a vertex in
Cσ′ for σ ⁄= σ′. Its star width is
w(S; {Cσ}σ∈I ) := max
(
|S|, max
σ∈I
|Cσ|, max σ∈I |∂G(Cσ)|
)
,
where the maximum over an empty index set is 0.
Theorem 2.3 (Universal Star-Separator Obstruction, Product Lifting, and Subgraph Mono-
tonicity). Let G = (V, E) be any ﬁnite simple graph.
(a) Star-separator bound: For every star separator (S; {Cσ}σ∈I ) of G, the star tree-cut
decomposition (TS , XS ) with central bag Xr = S and leaf bags Xℓσ = Cσ has zero tunneling
edges and exact screewidth w(S; {Cσ}). Moreover, directly from the deﬁnition of scramble
number, every scramble S on G satisﬁes ‖S‖G ≤ w(S; {Cσ}). Consequently,
sn(G) ≤ scw(G) ≤ w(S; {Cσ}).
3
```

---

## Page 4

```text
(b) Cartesian product lifting: If (S; {Cσ}σ∈I ) is a star separator of G of width B and H
is any ﬁnite simple graph, then (S × V (H); {Cσ × V (H)}σ∈I ) is a star separator of the
Cartesian product G□H of exact width |V (H)| · B. Hence
sn(G□H) ≤ scw(G□H) ≤ |V (H)| · B.
(c) Subgraph monotonicity: For every subgraph H ⊆ G, sn(H) ≤ sn(G) and scw(H) ≤
scw(G).
Proof. (a) In the star tree TS with center r and leaves {ℓσ}σ∈I , no edge of G can tunnel through
any leaf ℓσ (a leaf has degree 1 in TS ), and an edge uv ∈ E(G) tunnels through r if and only if
u ∈ Cσ and v ∈ Cσ′ for some σ ⁄= σ′. By the non-adjacency hypothesis of a star separator, no
such edge exists. Hence the node widths are |Xr| = |S| and |Xℓσ | = |Cσ|, while each tree edge
rℓσ has adhesion |∂G(Cσ)|, giving scw(TS , XS ) = w(S; {Cσ}).
For the direct ﬁrst-principles bound on any scramble S on G (which we also formalize in
Lean 4 as star_separator_scramble_dichotomy): if S meets every egg E ∈ S, then h(S) ≤ |S|.
Otherwise, there exists an egg E1 ∈ S with E1 ∩ S = ∅. Since E1 is nonempty and connected in
G and no edge joins distinct cells Cσ, Cσ′ , every path inside E1 remains within a single cell, so
E1 ⊆ Cσ0 for a unique σ0 ∈ I. Now either every egg E ∈ S meets Cσ0 —so Cσ0 is a hitting set
and h(S) ≤ |Cσ0 |—or some egg E2 ∈ S satisﬁes E2 ⊆ V (G)\Cσ0 , in which case (Cσ0 , V (G)\Cσ0 )
is a valid egg-cut separating E1 and E2, yielding e(S) ≤ |∂G(Cσ0 )|. In all three cases,
‖S‖G = min(h(S), e(S)) ≤ max
(
|S|, maxσ |Cσ|, maxσ |∂G(Cσ)|
)
= w(S; {Cσ}).
(b) Clearly V (G□H) = (S × V (H)) ⊔ ⨆ σ∈I (Cσ × V (H)). Every edge {(u, h), (u′, h′)} of
G□H has either u = u′ (staying within the same set S × V (H) or Cσ × V (H)) or h = h′ with
uu′ ∈ E(G) (which cannot connect Cσ to Cσ′ for σ ⁄= σ′). Thus no edge joins distinct lifted
cells. Clearly |S × V (H)| = |V (H)||S| and |Cσ × V (H)| = |V (H)||Cσ|. Moreover, an edge of
G□H leaves Cσ × V (H) if and only if it is of the form {(u, h), (u′, h)} with uu′ ∈ ∂G(Cσ) and
h ∈ V (H), giving |∂G□H (Cσ × V (H))| = |V (H)||∂G(Cσ)|.
(c) Let H ⊆ G. Every scramble S on H is a scramble on G: if W ⊆ V (G) hits S then
W ∩ V (H) hits S with |W ∩ V (H)| ≤ |W |, so hG(S) = hH (S); and any cut (A, V (G) \ A)
separating two eggs E1, E2 ⊆ V (H) restricts to (A ∩ V (H), V (H) \ A) in H with at most as
many crossing edges, so eG(S) ≥ eH (S). Thus sn(H) ≤ sn(G). For screewidth, intersecting
every bag of an optimal tree-cut decomposition of G with V (H) cannot increase bag sizes,
tunneling edge counts, or adhesions, yielding scw(H) ≤ scw(G).
3 Walsh–Hadamard Hyperplane Separators and Hypercube Col-
lapse
For any integer k ≥ 1, set n := 2k and identify the n coordinates of the hypercube Qn =
({0, 1}n, E) with binary indices α = (α0, . . . , αk−1) ∈ {0, 1}k (equivalently α ∈ {0, 1, . . . , 2k − 1}
with αj denoting the j-th binary bit). For each x ∈ {0, 1}n, set zα(x) := 2xα − 1 ∈ {−1, +1},
and deﬁne the k orthogonal Walsh–Hadamard linear forms
Lj (x) :=
∑
α∈{0,1}k
(−1)αj zα(x) ∈ Z, j ∈ {0, 1, . . . , k − 1}. (2)
Deﬁne the Walsh–Hadamard hyperplane separator and its 2k sign cells (σ ∈ {−1, +1}k) by
Sk :=
{
x ∈ {0, 1}2k : ∃ j ∈ {0, . . . , k − 1}, Lj (x) = 0 } , (3)
Cσ :=
{
x ∈ {0, 1}2k : ∀ j ∈ {0, . . . , k − 1}, σj Lj (x) > 0 } . (4)
We ﬁrst record two elementary central-binomial inequalities whose inductive proofs are
completely self-contained (and kernel-checked in Lean 4).
4
```

---

## Page 5

```text
Lemma 3.1 (Sharp Central-Binomial Inequalities). For all integers m ≥ 0,
(
2m
m
)2
(3m + 1) ≤ 42m, (5)
with equality at m ∈ {0, 1}. For all m ≥ 3, the sharper bound
(
2m
m
)2
(31m + 9) ≤ 10 · 42m (6)
holds. Conversely, for all m ≥ 1,
22m ≤ 2m
(
2m
m
)
. (7)
Proof. Recall the exact central-binomial recurrence (m + 1)
(2m+2
m+1
)
= 2(2m + 1)
(2m
m
)
. For (5),
m = 0 gives 1 ≤ 1. Assuming (5) for m, multiplying by 4(2m + 1)2(3m + 4) and using the exact
polynomial identity
4(m + 1)2(3m + 1) − (2m + 1)2(3m + 4) = m ≥ 0
yields (m + 1)2(3m + 1) (2m+2 m+1 )2 (3m + 4) = 4(2m + 1)2(3m + 4) (2m m )2 (3m + 1) ≤ 16(m + 1)2(3m +
1)42m = (m + 1)2(3m + 1)42(m+1), and canceling (m + 1)2(3m + 1) > 0 completes the induction.
For (6), the base case m = 3 checks directly:
(6
3
)2
(31 · 3 + 9) = 400 · 102 = 40,800 ≤ 40,960 =
10 · 46. The inductive step follows identically from the exact polynomial identity
4(m + 1)2(31m + 9) − (2m + 1)2(31m + 40) = 5m − 4 ≥ 0 (∀ m ≥ 1).
For (7), m = 1 gives 4 ≤ 2 · 2 = 4. Assuming 22m ≤ 2m (2m m ) , we have
2(m + 1)
(
2m + 2
m + 1
)
= 4(2m + 1)
(
2m
m
)
≥ 4(2m)
(
2m
m
)
≥ 4 · 22m = 22(m+1).
Theorem 3.2 (Walsh–Hadamard Hyperplane Separator Theorem and Hypercube Collapse).
Let k ≥ 1 and n = 2k, and let Sk and {Cσ}σ∈{−1,+1}k be deﬁned by (3)–(4).
(a) Step-2 parity and cell separation (k ≥ 1): Every Lj (x) is even, and ﬂipping any
single coordinate β ∈ {0, 1}k shifts Lj (x) by −2(−1)βj zβ (x) ∈ {−2, +2}. Consequently,
V (Q2k ) = Sk ⊔ ⨆ σ Cσ is a star separator of Q2k .
(b) Mod-4 Walsh congruence and exact independence of Sk: For every k ≥ 2, every
x ∈ {0, 1}2k , and all 0 ≤ j, j′ < k,
Lj (x) ≡ Lj′ (x) (mod 4). (8)
Consequently, for every k ≥ 1, Sk is an independent set of Q2k (zero edges lie inside Sk).
(c) Transitive XOR equivariance and exact boundary-separator identity: For each
τ ∈ {0, 1}k, the involutive XOR coordinate permutation (Πτ x)α := xα⊕τ is a graph auto-
morphism of Q2k satisfying
Lj (Πτ x) = (−1)τj Lj (x) (∀ j ∈ {0, . . . , k − 1}). (9)
Hence Πτ preserves Sk and acts transitively on the 2k cells Cσ. Every cell has identical
cardinality and identical edge boundary:
|Cσ| = 22k − |Sk| 2k < 2(2k )−k ≤ |Sk|, |∂Q2k (Cσ)| = |Sk| (∀ σ ∈ {−1, +1}k).
(10)
5
```

---

## Page 6

```text
Therefore the Walsh–Hadamard star tree-cut decomposition has exact width |Sk|, yielding
sn(Q2k ) ≤ scw(Q2k ) ≤ |Sk| ≤ k
(
2k
2k−1
)
(∀ k ≥ 1). (11)
(d) Universal sub-volume collapse for all n ≥ 4: For every k ≥ 7 (n = 2k ≥ 128), the
elementary union bound already satisﬁes k
( 2k
2k−1
)
< 2(2k )−1 = 1 2 22k . More generally, for
every integer n ≥ 4, setting k := ⌊log2 n⌋ and lifting from Q2k to Qn = Q2k □Qn−2k gives
sn(Qn) ≤ scw(Qn) ≤ k · 2n−2k
(
2k
2k−1
)
≤ 2√ 3 log2 n√n 2n. (12)
In particular, limn→∞ scw(Qn)/2n−1 = 0, and conditional on the Hypercube Gonality Con-
jecture dgon(Qn) = 2n−1,
dgon(Qn)
sn(Qn) ≥
√
3
4
√n
log2 n −→ ∞.
(e) Exact inclusion-exclusion formula: By symmetry of the k coordinate characters,
|Sk| =
k∑
r=1
(−1)r−1
(
k
r
)
N (k, r), (13)
where N (k, r) := |{x ∈ {0, 1}2k : L0(x) = · · · = Lr−1(x) = 0}|, with exact closed forms
N (k, 1) =
( 2k
2k−1
)
and N (k, 2) =
(2k−1
2k−2
)2
(k ≥ 2).
Proof. (a) Because n = 2k is even (k ≥ 1) and every summand (−1)αj zα(x) ∈ {−1, +1}
is odd, Lj (x) ≡ n ≡ 0 (mod 2). Flipping bit β replaces zβ (x) by −zβ (x), changing Lj by
−2(−1)βj zβ (x) ∈ {−2, +2}. If x ∈ Cσ and y ∈ Cσ′ with σj ⁄= σ′ j , then Lj (x) and Lj (y) are
nonzero even integers of opposite sign, so |Lj (x) − Lj (y)| ≥ 2 − (−2) = 4 > 2; hence x and y
cannot be adjacent in Q2k .
(b) Let Lall(x) := ∑ α∈{0,1}k zα(x). For any j ∈ {0, . . . , k − 1}, consider
Lj (x) + Lall(x) =
∑
α:αj =0
2zα(x).
Since zα(x) + 1 ∈ {0, 2} is always even, 2zα(x) + 2 ≡ 0 (mod 4) for every α, so
Lj (x) + Lall(x) + 2 ·
⏐⏐{α ∈ {0, 1}k : αj = 0} ⏐⏐ ≡ 0 (mod 4).
For k ≥ 2, |{α ∈ {0, 1}k : αj = 0}| = 2k−1 is even, so 2 · 2k−1 = 2k ≡ 0 (mod 4), giving
Lj (x) ≡ −Lall(x) (mod 4) independently of j, which proves (8).
Now let x ∈ Sk and let y = x ⊕ eβ be any neighbor of x in Q2k . Choose j with Lj (x) = 0.
For any j′ ∈ {0, . . . , k − 1}, either k = 1 (so j′ = j = 0 and Lj′ (x) = 0) or k ≥ 2 (so
Lj′ (x) ≡ Lj (x) = 0 (mod 4) by (8)). By (a), Lj′ (y) = Lj′ (x) ± 2 ≡ 2 (mod 4), so Lj′ (y) ⁄= 0
for all j′. Hence y /∈ Sk, proving that Sk is an independent set.
(c) For τ ∈ {0, 1}k, α ↦→ α ⊕ τ is an involution of {0, 1}k, so Πτ (Πτ x) = x and Πτ (x ⊕ eβ ) =
(Πτ x) ⊕ eβ⊕τ , making Πτ a graph automorphism of Q2k . Re-indexing α′ = α ⊕ τ and using
(−1)(α′⊕τ )j = (−1)α′ j (−1)τj gives
Lj (Πτ x) =
∑
α
(−1)αj zα⊕τ (x) = ∑
α′
(−1)α′ j +τj zα′ (x) = (−1)τj Lj (x).
6
```

---

## Page 7

```text
Hence Πτ (Sk) = Sk and Πτ (C(+,...,+)) = Cσ where σj = (−1)τj . Thus all 2k cells are pairwise
isomorphic in Q2k and partition V (Q2k ) \ Sk, giving |Cσ| = (22k − |Sk|)/2k < 2(2k )−k. Moreover,
the coordinate-ﬂip map xα ↦→ xα ⊕ αj is an automorphism of Q2k carrying Lj (x) to Lall(x) =
2 wt(x) − 2k, so |{x : Lj (x) = 0}| = ( 2k 2k−1 ) for every j. Combining with Lemma 3.1 (7) at
m = 2k−1 gives
2(2k )−k ≤
(
2k
2k−1
)
= |{x : L0(x) = 0}| ≤ |Sk| ≤
k−1∑
j=0
|{x : Lj (x) = 0}| = k
(
2k
2k−1
)
.
Finally, since no edge connects distinct cells Cσ, Cσ′ (by (a)), every edge in ∂Q2k (Cσ) has its
other endpoint in Sk, so the 2k edge sets ∂Q2k (Cσ) are pairwise disjoint and their union is
E(V \ Sk, Sk). Because Sk is an independent set (by (b)), every edge incident to a vertex in Sk
enters V \ Sk, so |E(V \ Sk, Sk)| = 2k|Sk|. By transitive Πτ -isomorphism of all 2k cells,
2k|∂Q2k (Cσ)| = ∑
τ ∈{−1,+1}k
|∂Q2k (Cτ )| = 2k|Sk| =⇒ |∂Q2k (Cσ)| = |Sk|.
Applying Theorem 2.3(a) yields (11) with exact star width max(|Sk|, |Cσ|, |Sk|) = |Sk|.
(d) For k ≥ 7, set m = 2k−1 ≥ 64 ≥ 3. Easy induction on k ≥ 7 veriﬁes 40k2 < 31 · 2k−1 + 9
(at k = 7: 1960 < 1993; inductively 40(k + 1)2 + 9 ≤ 80k2 < 62 · 2k−1 + 18). Multiplying by(2m
m
)2
> 0 and applying Lemma 3.1 (6) gives
40
(
k
(
2m
m
)
)2 <
(
2m
m
)2
(31m + 9) ≤ 10 · 42m = 40 · (22m−1)2,
whence k
( 2k
2k−1
)
< 2(2k )−1 = 1 2 22k . For arbitrary n ≥ 4, let k = ⌊log2 n⌋ ≥ 2 and r = n − 2k ∈
[0, 2k −1]. Applying Theorem 2.3(b) to Qn = Q2k □Qr with (11) and Lemma 3.1 (5) at m = 2k−1
yields
scw(Qn) ≤ 2rk
(
2k
2k−1
)
≤ k · 2n−2k · 22k √
3
2 · 2k + 1 < k√ 3 4 n 2n ≤ 2√ 3 log2 n√n 2n,
since 2k > n/2 and k ≤ log2 n.
(e) Inclusion-exclusion on Sk = ⋃k−1 j=0 {Lj = 0} gives (13) because coordinate permutations
permuting the k bits of α act as Sk on the indices j, making | ⋂ j∈J {Lj = 0}| = N (k, |J|) depend
only on r = |J|. For r = 2, partition {0, 1}k into the four blocks Bab = {α : α0 = a, α1 = b}
of size m = 2k−2, with block sums Yab = ∑ α∈Bab zα. Then L0 = Y00 + Y01 − Y10 − Y11 = 0 and
L1 = Y00 − Y01 + Y10 − Y11 = 0 hold simultaneously if and only if Y00 = Y11 and Y01 = Y10.
By Vandermonde’s identity, the number of pairs with equal block sums is ∑m t=0 (m t )2 = (2m m ) ,
yielding N (k, 2) =
(2k−1
2k−2
)2
.
4 Sharp Phase Transition at n = 6, Coding Witnesses, and
Lower Bound
While the Walsh–Hadamard union bound crosses below 2n−1 at k = 7 (Q128) and exact |Sk|
crosses below 2n−1 at k = 3 (Q8), error-correcting codes of minimum distance d ≥ 4 produce
even sharper star separators in low dimensions and resolve the exact threshold n = 6 where
scw(Qn) ﬁrst drops below 2n−1.
Theorem 4.1 (Sharp Phase Transition, Coding-Theoretic Star Separators, and Majority-Scram-
ble Lower Bound).
7
```

---

## Page 8

```text
Figure 1: Normalized upper and lower bounds on sn(Qn) and scw(Qn) relative to 2n−1 across
n = 4 to n = 16,384. The Walsh–Hadamard union bound k
( n
n/2
)
/2n−1 (n = 2k) crosses below
1 at k = 7 (Q128, 0.9854) and tracks tw(Qn) = Θ(2n/√n) up to a single factor of log2 n; exact
inclusion-exclusion |Sk| already drops strictly below 2n−1 at Q8 (15/16), Q16 (7/8), and Q32
(0.8109).
(a) Exact phase transition at n = 6: While sn(Qn) = scw(Qn) = 2n−1 for 1 ≤ n ≤ 5 [6, 4],
we have sn(Qn) ≤ scw(Qn) < 2n−1 for every n ≥ 6.
(b) Explicit coding-theoretic and Walsh star witnesses:
• Q6: sn(Q6) ≤ scw(Q6) ≤ 30 = 15 16 · 25, realized by the 4-codeword distance-4 code
C6 = {000000, 111100, 110011, 001111} (four radius-1 balls of size 7 and edge boundary
30) together with the 8 odd-weight vertices at Hamming distance ≥ 3 from C6 (singletons
of size 1 and boundary 6), leaving an independent separator S of size 28.
• Q7: sn(Q7) ≤ scw(Q7) ≤ 56 = 7 8 · 26, realized by the 8 even-weight codewords of the
[7, 4, 3] Hamming code (radius-1 balls of size 8, boundary 42) plus the 8 vertices at
distance ≥ 3, leaving an independent separator S of size 56.
• Q8 and all n ≥ 7: the [8, 4, 4] extended Hamming code (16 codewords) yields 16 pairwise
non-adjacent radius-1 balls of size 9 and boundary 56 covering 144 vertices, leaving an
independent separator S of size 112 = 7 8 · 27. More generally, the [2r, 2r − r − 1, 4]
extended Hamming code (r ≥ 3) gives an independent separator of size (1 − 2−r) 2(2r )−1
with ball boundaries 22r − 2r. Lifting from Q7 gives sn(Qn) ≤ scw(Qn) ≤ 7 8 · 2n−1 for all
n ≥ 7.
• Q24 (Extended Binary Golay Code [24, 12, 8] [10]): the 4,096 codewords have minimum
distance 8, so their radius-3 Hamming balls (size ∑3 i=0 (24 i ) = 2,325, edge boundary
21
(24
3
)
= 42,504) are pairwise non-adjacent, yielding
sn(Q24) ≤ scw(Q24) ≤ 224 − 4096 · 2325 = 7,254,016 = 1771 2048 223 ≈ 0.86475 · 223.
• Exact Walsh–Hadamard counts at k = 3, 4, 5: via (13) and exact meet-in-the-middle
8
```

---

## Page 9

```text
integer DP,
|S3| = 120 = 15 16 27, |S4| = 28,672 = 7 8 215,
|S5| = 1,741,440,992 = 54,420,031 67,108,864 231 ≈ 0.81092 · 231.
In particular, Walsh–Hadamard already overtakes the [16, 11, 4] extended Hamming code
(|S| = 30,720 = 15 16 215) at Q16, and overtakes lifted Golay (0.86475) at Q32.
(c) Self-contained Harper majority-scramble lower bound: Let Mn := {E ⊆ V (Qn) :
E connected, |E| ≥ ⌊2n/3⌋ + 1}. For every n ≥ 4, e(Mn) ≥ 2n−1 and h(Mn) ≥
min
(
⌊2n/6⌋, ( n rn+1 )) , where rn := max{r : ∑r i=0 (n i ) ≤ 2 9 2n}. Consequently,
sn(Qn) ≥ Ω
( 2n
√n
)
,
pinning down both sn(Qn) and scw(Qn) within O(log n) of tw(Qn) = Θ(2n/√n).
Proof. (a)–(b) Every binary code C ⊆ {0, 1}n of minimum Hamming distance d ≥ 2ρ + 2 has
pairwise non-adjacent radius-ρ Hamming balls Bρ(c) := {x : dH (x, c) ≤ ρ}: if u ∈ Bρ(c) and
v ∈ Bρ(c′) (c ⁄= c′), then dH (u, v) ≥ dH (c, c′) − dH (c, u) − dH (c′, v) ≥ (2ρ + 2) − 2ρ = 2, so no
edge connects Bρ(c) to Bρ(c′). Each ball has size ∑ρ i=0 (n i ) and exact edge boundary (n − ρ) (n ρ )
(every leaving edge ﬂips one of the n − ρ matching coordinates of a vertex on sphere ρ).
For Q6, C6 = {000000, 111100, 110011, 001111} has minimum distance 4 (four radius-1 balls
of size 7 and boundary 6 · 7 − 2 · 6 = 30). The 8 odd-weight vertices at distance ≥ 3 from C6 are
pairwise at distance ≥ 2 (same parity) and at distance ≥ 2 from every radius-1 ball (since their
distance to every c ∈ C6 is ≥ 3). Hence they form 8 isolated singleton cells (size 1, boundary 6),
leaving |S| = 64−28−8 = 28. By Theorem 2.3(a), scw(Q6) ≤ max(28, 7, 30) = 30 < 32. Lifting
Q6 via Theorem 2.3(b) already proves scw(Qn) ≤ 15 16 2n−1 < 2n−1 for all n ≥ 6. For Q7, the
[7, 4, 3] perfect Hamming code H7 partitions into 8 even-weight codewords C7 (pairwise distance
4) and 8 odd-weight codewords H7 \ C7 (pairwise distance 4, and distance ≥ 3 from C7); since
H7 has covering radius 1, the 8 radius-1 balls around C7 cover 8 even and 56 odd vertices (all
odd vertices outside H7), so the vertices at distance ≥ 3 from C7 are precisely the 8 odd-weight
codewords of H7 (pairwise non-adjacent singletons), leaving all 56 non-codeword even-weight
vertices in S (hence S is an independent set of size 56). The Q8 ([8, 4, 4]), [2r, 2r − r − 1, 4],
and [24, 12, 8] Golay bounds follow by the same ball-separation argument (for [2r, 2r − r − 1, 4],
|C| = 2(2r )−r−1 = 22r /(2·2r), covering |C|(2r +1) = (1+2−r) 2(2r )−1 vertices; total ball boundary
equals |C| · 2r(2r − 1) = 2r · |S|, forcing every vertex of S to send all 2r incident edges to ⋃ B1(c),
so S is an independent set).
(c) Let (A, Ac) separate two eggs E1, E2 ∈ Mn. Then s := min(|A|, |Ac|) ≥ ⌊2n/3⌋ + 1 >
2n/3. By Harper’s edge-isoperimetric theorem [8], |∂Qn (A)| ≥ ns − 2 ∑s−1 i=0 wt(i). We claim
2 ∑s−1 i=0 wt(i) ≤ s log2 s for all s ≥ 1 (proved inductively: s = 1 gives 0 ≤ 0; writing s = 2m + t
with 1 ≤ t ≤ 2m and u = t/2m ∈ (0, 1], induction gives 2 ∑s−1 i=0 wt(i) ≤ m · 2m + 2t + t log2 t ≤
(2m + t) log2(2m + t) because ϕ(u) := (1 + u) log2(1 + u) − u log2 u − 2u satisﬁes ϕ(0+) = ϕ(1) = 0
and ϕ′′(u) = − 1 u(1+u) ln 2 < 0). Hence |∂Qn (A)| ≥ s(n − log2 s); concavity of s ↦→ s(n − log2 s) on
[2n/3, 2n−1] gives its minimum at the endpoints (2n−1 at s = 2n−1, and log2 3 3 2n > 0.528 · 2n >
2n−1 at s = 2n/3), yielding e(Mn) ≥ 2n−1.
Now let W ⊆ V (Qn) be any hitting set of Mn. Because Qn is connected and V (Qn) ∈ Mn,
we necessarily have |W | ≥ 1. If |W | ≥ ⌊2n/6⌋, we are done. Otherwise 1 ≤ |W | < 2n/6,
and every connected component Ci of Qn − W satisﬁes |Ci| ≤ ⌊2n/3⌋. Greedily accumulate
components into A until ﬁrst reaching |A| ≥ 1 3 (2n − |W |); the ﬁnal added component has size
≤ 2n/3, so |A| < 1 3 (2n − |W |) + 1 3 2n = 2 3 2n − 1 3 |W |. Setting B := (V (Qn) \ W ) \ A, we
have both |A| ≥ 1 3 (2n − 1 6 2n) = 5 18 2n > 2 9 2n and |B| = 2n − |W | − |A| > 1 3 2n − 2 3 |W | > 2 9 2n.
Choosing D ∈ {A, B} of smaller size gives 2 9 2n ≤ |D| ≤ ⌊(2n − |W |)/2⌋ ≤ 2n−1 − 1 < 2n−1 and
∂V (D) ⊆ W .
9
```

---

## Page 10

```text
Figure 2: Sharp phase transition at n = 6 and monotone descent of certiﬁed star-screewidth
upper bounds scw(Qn)/2n−1 across Q1–Q32 obtained by combining direct code-ball witnesses
(Q6, Q7, Q8, Q24), exact Walsh–Hadamard separators (Q16, Q32), and Cartesian lifting (Theo-
rem 2.3(b)).
For every n ≥ 4, we verify that rn + 1 ≤ ⌊(n − 1)/2⌋: indeed, if n = 2t + 1 is odd then∑t
i=0
(2t+1
i
)
= 22t = 2n−1 > 2 9 2n, so rn ≤ t − 1; if n = 2t is even (t ≥ 2), then ∑t−1 i=0 (2t i ) =
22t−1 − 1 2 (2t t ) ≥ 22t−1(1 − 1√3t+1 ) > 2 9 22t (checked directly at t = 2: 5 > 32 9 , and for t ≥ 3:
1 − 1√ 10 > 0.68 > 4 9 ), so rn ≤ t − 2 and rn + 1 ≤ t − 1 = ⌊(n − 1)/2⌋. By Harper’s vertex-
isoperimetric theorem [9], |∂V (D)| ≥ |∂V (H|D|)| where Hm is the initial simplicial segment of
size m = |D| ∈
[∑rn
i=0
(n
i
)
+ 1, 2n−1 − 1 ] . Write m = ∑r i=0 (n i ) + s with 0 ≤ s < ( n r+1 ) and rn ≤ r;
since m < 2n−1, for odd n = 2t + 1 we automatically have r + 1 ≤ t = ⌊(n − 1)/2⌋, while for even
n = 2t either r + 1 ≤ t − 1 or r + 1 = t with s < 1 2 (2t t ) . Letting A′ ⊆ ( [n] r+1 ) be the s elements of
Hm in layer r + 1, double-counting edges between layers r + 1 and r + 2 gives |∂+(A′)| ≥ n−r−1 r+2 s.
When r + 1 ≤ ⌊(n − 1)/2⌋, n−r−1 r+2 ≥ 1, so |∂V (Hm)| = ( n r+1 ) − s + |∂+(A′)| ≥ ( n r+1 ) ≥ ( n rn+1 ) .
When n = 2t is even and r + 1 = t, s < 1 2 (2t t ) yields
|∂V (Hm)| ≥
(
2t
t
)
− s + t t + 1 s =
(
2t
t
)
− s t + 1
> 2t + 1 2t + 2
(
2t
t
)
> t t + 1
(
2t
t
)
=
(
2t
t − 1
)
≥
(
2t
rn + 1
)
.
Thus |W | ≥ |∂V (D)| ≥
( n
rn+1
)
unconditionally. Finally, by Chebyshev’s inequality and the
symmetry of X ∼ Bin(n, 1/2) around n/2 (variance n/4), P[X ≤ n/2 − 3 4 √n] = 1 2 P[|X − n/2| ≥
3
4
√n] ≤ 1 2 · n/4 (9/16)n = 2 9 , so rn + 1 ≥ ⌊n/2 − 3 4 √n⌋; combined with rn + 1 ≤ ⌊(n − 1)/2⌋, standard
binomial ratios yield
( n
rn+1
)
= Ω(
( n
⌊n/2⌋
)
) = Ω(2n/√n).
10
```

---

## Page 11

```text
5 Universal Sub-Volume Collapse on Arbitrary Cartesian Pow-
ers
The Walsh–Hadamard separator mechanism extends far beyond binary hypercubes: it forces
sub-volume collapse sn(G□n) ≤ scw(G□n) = OG
(
log n√n |V (G)|n
)
for the n-th Cartesian power
G□n of every nontrivial ﬁnite simple graph G (|V (G)| ≥ 2, ∆(G) ≥ 1).
For an even-order graph G (|V (G)| = 2r) and any balanced 2-labeling f : V (G) → {−1, +1}
(|f −1(+1)| = |f −1(−1)| = r), deﬁne its maximum cut degree
∆cut(f ) := max u∈V (G)
⏐⏐{w ∈ NG(u) : f (w) ⁄= f (u)} ⏐⏐ ≤ ∆(G).
Theorem 5.1 (Universal Sub-Volume Collapse for Arbitrary Cartesian Powers G□n). Let G be
any ﬁnite simple graph of order v := |V (G)| ≥ 2 and maximum degree ∆ := ∆(G) ≥ 1.
(a) Even-order graphs (v = 2r): Fix any balanced labeling f : V (G) → {−1, +1} with
∆cut(f ) ≥ 1 (which always exists since ∆ ≥ 1 guarantees at least one edge uv ∈ E(G),
and assigning f (u) = +1, f (v) = −1 and balancing the remaining 2r − 2 vertices yields
∆cut(f ) ≥ 1). For k ≥ 1 and n = 2k, deﬁne Lj (x) := ∑ α∈{0,1}k (−1)αj f (xα) on G□n,
Sk := {x : ∃j, Lj (x) = 0}, and Cσ := {x : ∀j, σj Lj (x) > 0}. Then (Sk; {Cσ}) is a star
separator of G□n whose 2k cells are pairwise isomorphic under Πτ ∈ Aut(G□n), satisfying
|Sk| ≤ k 2−n
(
n
n/2
)
vn, |Cσ| < 2−kvn, |∂G□n (Cσ)| ≤ ∆cut(f ) · |Sk|.
Lifting to arbitrary n ≥ 4 (k = ⌊log2 n⌋) yields
sn(G□n) ≤ scw(G□n) ≤ 2 ∆cut(f )√ 3 log2 n√n vn. (14)
In particular:
• For even q-ary Hamming graphs H(n, 2r) = K□n 2r , ∆cut = r = q/2, giving scw(H(n, q)) ≤
q√
3
log2 n√n qn = o(qn).
• For even discrete tori C□n 2m and grids P □n 2m (m ≥ 2), labeling one contiguous half +1 and
the other −1 achieves ∆cut(f ) = 1, matching the hypercube constant 2√ 3 log2 n√n (2m)n.
(b) Odd-order graphs (v = 2r + 1 ≥ 3): Fix a symmetric ternary labeling f : V (G) →
{−1, 0, +1} with |f −1(+1)| = |f −1(−1)| = r and |f −1(0)| = 1. For k ≥ 1 and n = 2k,
deﬁne the 3-band separator S(3) k := {x ∈ V (G)n : ∃j, |Lj (x)| ≤ 1} and sign cells C(3) σ :=
{x : ∀j, σj Lj (x) ≥ 2}. Then (S(3) k ; {C(3) σ }) is a star separator of G□n with pairwise Πτ -
isomorphic cells satisfying
|S(3) k | ≤ k
√
4v
3r(n + 1) vn ≤ 2k√n + 1 vn, |∂G□n (C(3) σ )| ≤ ∆ · |S(3) k |.
Lifting to arbitrary n ≥ 4 (k = ⌊log2 n⌋) yields
sn(G□n) ≤ scw(G□n) ≤ 2 √ 2 ∆ log2 n√n vn. (15)
Proof. (a) Along any edge {x, y} of G□n, a single coordinate α moves along an edge {xα, yα} ∈
E(G), so f (yα) − f (xα) ∈ {−2, 0, +2} and hence |Lj (y) − Lj (x)| ∈ {0, 2}. Because Lj (x) is
always even, no edge joins Cσ to Cσ′ (σ ⁄= σ′). The XOR coordinate permutation Πτ ∈ Aut(G□n)
11
```

---

## Page 12

```text
satisﬁes (9) identically, making all 2k cells pairwise isomorphic. Under the uniform measure on
V (G)n, the values f (xα) are i.i.d. uniform in {−1, +1}, so P[Lj (x) = 0] = 2−n( n n/2 ) , giving
|Sk| ≤ k 2−n( n n/2 ) vn and |Cσ| < 2−kvn ≤ 2−n( n n/2 ) vn ≤ |Sk| (by (7)).
For the edge boundary, every edge {x, y} ∈ ∂G□n (Cσ) has y ∈ Sk and must change f at its
active coordinate α (otherwise Lj (x) = Lj (y) for all j, forcing x ∈ Sk). Each y ∈ Sk has at
most ∆cut(f ) such neighbors in each of the n = 2k coordinates, so
2k|∂G□n (Cσ)| = ∑
τ
|∂G□n (Cτ )| = |E(V \ Sk, Sk)| ≤ 2k∆cut(f ) |Sk|,
giving |∂G□n (Cσ)| ≤ ∆cut(f )|Sk|. Lifting G□2k → G□n = G□2k □G□(n−2k ) via Theorem 2.3(b)
and applying (5) produces (14).
(b) Along any edge of G□n, one coordinate changes its f -value by at most 2, so |Lj (y) −
Lj (x)| ≤ 2. If x ∈ C(3) σ and y ∈ C(3) σ′ with σj ⁄= σ′ j , then |Lj (x) − Lj (y)| ≥ 2 − (−2) = 4 > 2,
impossible. Again Πτ ∈ Aut(G□n) acts transitively on all 2k cells, and every y ∈ S(3) k has at
most ∆ · 2k incident edges in G□n, giving |∂G□n (C(3) σ )| ≤ ∆|S(3) k |.
To bound P[|Lj (x)| ≤ 1] completely elementarily without Chernoﬀ bounds or central limit
theorems, condition on the random number s := |{α : f (xα) ⁄= 0}| ∼ Bin(n, p), where p :=
2r/v ≥ 2/3. Given s, the s nonzero summands (−1)αj f (xα) are i.i.d. uniform in {−1, +1}, so
their sum Ts satisﬁes:
• If s = 2m is even, P[|Ts| ≤ 1] = P[T2m = 0] = 2−2m(2m m ) . By (5), P[|Ts| ≤ 1]2 ≤ 1 3m+1 =
2
3s+2 ≤ 8 3(s+1) .
• If s = 2m + 1 is odd, P[|Ts| ≤ 1] = P[T2m+1 = ±1] = 2 · 2−(2m+1)(2m+1 m ) = 2−(2m+1)(2m+2 m+1 )
(using
(2m+2
m+1
)
= 2
(2m+1
m
)
). Applying (5) at m + 1 gives
P[|Ts| ≤ 1]2 = 4 ·
(
2−2(m+1)
(
2m + 2
m + 1
))2
≤ 4 3(m + 1) + 1 = 8 3s + 5 < 8 3(s + 1) .
Thus P[|Ts| ≤ 1] ≤
√
8
3(s+1) for every integer s ≥ 0 (certiﬁed in exact integer form in Lean 4
as trinomial_slice_sq_bound). By Cauchy–Schwarz and the exact binomial identity E[(s +
1)−1] = 1−(1−p)n+1 (n+1)p ≤ 1 (n+1)p ,
P
[
|Lj (x)| ≤ 1
]
≤
√
8
3 E
[ 1√s + 1 ] ≤ √ 8 3 E [ 1 s + 1 ]
≤
√
8
3(n + 1)p =
√
4v
3r(n + 1) ≤ 2√n + 1 ,
where the last inequality uses 4(2r+1) 3r = 8 3 + 4 3r ≤ 4 for all r ≥ 1. Union bounding over
j = 0, . . . , k − 1 yields |S(3) k | ≤ 2k√ 2k +1 v2k . Since |C(3) σ | < 2−kv2k ≤ 2k√ 2k +1 v2k for all k ≥ 1,
Theorem 2.3(a)–(b) with 2k + 1 > n/2 yields (15).
6 Standalone Lean 4.36.0 Formalization and Zero-Float Veriﬁ-
cation
To ensure complete mathematical reproducibility, the core structural, algebraic, binomial, trino-
mial, asymptotic, and coding-theoretic results of Sections 2–5 are machine-checked in standalone
Lean 4.36.0 (src/lean/WalshScrambleCore.lean, zero Mathlib dependencies, zero sorry, zero
12
```

---

## Page 13

```text
Figure 3: Universal OG( log n√n |V (G)|n) sub-volume collapse across both even-order balanced pow-
ers (Qn, C□n 2m , P □n 2m , H(n, 4)) and odd-order 3-band Cauchy–Schwarz powers (C□n 5 , H(n, 3)) for
n = 2k, k = 3 . . . 13.
grind, zero custom axioms, compiled cleanly under -DwarningAsError=true and lake build).
The module contains 72 declarations (25 public theorems, 22 private helper lemmas, and 25
deﬁnitions/structures/inductives); Table 1 maps the 25 public kernel-veriﬁed theorems to our
manuscript.
Complementing the formal Lean 4 proofs (while screewidth scw(G) and the cardinality-lifting
bridges of Theorems 2.3(b), 3.2(c)–(d), and 5.1 rest on our analytical proofs and exhaustive com-
putational veriﬁcation), our zero-ﬂoat Python veriﬁcation suite (verify_walsh_scramble.py
under src/python/) performs exact arbitrary-precision integer and fractions.Fraction checks
across all four theorems with zero mismatches; Table 2 summarizes the exact computational
outcomes and Table 3 records the immutable SHA-256 digests of the archived companion ﬁles.
7 Open Problems and Future Directions
Our theorems pin down sn(Qn) and scw(Qn) to the narrow band
[
Ω(2n/√n), O( log n√n 2n) ] and
show that scramble-based lower bounds cannot resolve the Hypercube Gonality Conjecture.
Three sharp open problems emerge:
Conjecture 7.1 (Closing the ﬁnal logarithmic factor on Qn). Determine the true asymptotic
order of sn(Qn) and scw(Qn) between Θ(2n/√n) and O( log n√n 2n). In particular, does there
exist a non-star tree-cut decomposition of Qn achieving scw(Qn) = O(2n/√n), or is scw(Qn) =
Θ( log n√n 2n) (or Θ( √log n√n 2n))?
Conjecture 7.2 (Exact low-dimensional values on Q6 and Q7). Determine the exact values of
sn(Q6), scw(Q6) ≤ 30, and sn(Q7), scw(Q7) ≤ 56. In particular, is scw(Q6) = 30?
Remark 7.3 (Implications for the Hypercube Gonality Conjecture). Because Theorem 3.2(d)
proves unconditionally that sn(Qn) = O( log n√n 2n) = o(2n), any proof of the Hypercube Gonality
13
```

---

## Page 14

```text
Table 1: Mapping of all 25 public Lean 4.36.0 kernel-checked theorems in
WalshScrambleCore.lean (72 total declarations; 0 sorry, 0 grind, 0 custom axioms,
-DwarningAsError=true).
Result Lean 4.36.0 Public Theorem(s) Certiﬁed Statement
Thm. 2.3(a) egg_avoids_S_in_single_cell,
star_separator_scramble_dichotomy,
star_separator_order_le
Every scramble on any simple graph obeys
the star-separator trichotomy; abstract
N-bound min(h, e) ≤ max(s, c, b) yields
‖S‖ ≤ w(S; {Ci}).
Thm. 2.3(b) cartesian_product_star_lift (def) Lifting a star separator to G□H preserves
pairwise non-adjacency of cells.
Thm. 3.2(a) walsh_step_two, walsh_step_abs_two, walsh_even,
walsh_cells_nonadjacent
Step-2 shift, even parity, and non-adjacency
of opposite Walsh sign cells on Q2k (k ≥ 1).
Thm. 3.2(b) walsh_mod4_congruence,
walsh_separator_independent
Universal congruence Lj (x) ≡ Lj′ (x)
(mod 4) (k ≥ 2) and exact independence of
Sk (k ≥ 1).
Thm. 3.2(c) xorPerm_involution, xorPerm_flipBit,
walsh_xorPerm_equivariance,
walsh_sep_xorPerm_iff
Involutive XOR automorphism equivariance
Lj (Πτ x) = (−1)τj Lj (x) and Sk -invariance.
Lem. 3.1 central_binom_eq_twice_odd,
central_binom_recurrence,
central_binom_sharp_bound,
central_binom_sharp31_bound,
central_binom_lower_bound
Exact recurrences,
(2m
m
)2
(3m + 1) ≤ 42m,
(2m
m
)2
(31m + 9) ≤ 10 · 42m (m ≥ 3), and
22m ≤ 2m (2m m ) .
Thm. 3.2(d)–(e) walsh_union_beats_half_from_k7,
walsh_asymptotic_collapse,
walsh_exact_inclusion_exclusion_witness
k
( 2k
2k−1
)
< 2(2k )−1 (∀k ≥ 7),
∀C ∃K ∀k ≥ K, Ck
( 2k
2k−1
)
< 2(2k )−1, and
exact inclusion-exclusion arithmetic given
Python-veriﬁed N (k, r) (k ≤ 5).
Thm. 4.1(b) q6_star_separator_witness,
q8_hamming_star_witness,
q24_golay_exact_witness
Full Q6 64-vertex star witness (30 < 32), Q8
[8, 4, 4] 16-codeword distinctness + distance
≥ 4 + ball arithmetic (112 < 128), and Q24
Golay ball/separator arithmetic ( 1771 2048 223).
Thm. 5.1(b) trinomial_slice_sq_bound Exact integer bound
num(s)2 · 3(s + 1) ≤ 8 · 4s for all s ≥ 0.
Conjecture dgon(Qn) = 2n−1 for large n must necessarily go beyond scrambles and screewidth—
relying on genuinely algebraic or divisor-theoretic obstructions (such as Dhar’s burning algo-
rithm, tropical q-reduced divisors, or Jacobian rank bounds) that separate dgon(Qn) from
sn(Qn) by an unbounded multiplicative factor Ω(√n/ log n). Conversely, if dgon(Qn) itself
turns out to be o(2n), our Walsh–Hadamard hyperplane separator provides a natural geometric
blueprint for constructing low-degree positive-rank divisors.
Archival Availability and Governance. The canonical PDF, standalone Lean 4.36.0 core,
zero-ﬂoat veriﬁcation script, and JSON summary are permanently archived at https://ai
rr.science/papers/ARR-2026-0F6MXGVEAH9YJ8AT/ and https://github.com/arr-res
earch/arr-research.github.io/tree/main/papers/2026/11/0F/ARR-2026-0F6MXGV
EAH9YJ8AT. Manuscript licensed CC-BY-4.0; companion code and data licensed MIT. Au-
thored by Lluis Eriksson (owner and administrator of AIRR) with Google Antigravity assis-
tance, evaluated under AIRR-FOUNDER-1.0 by two isolated frontier models (Google/hydrogen
and Google/carbon).
References
[1] Ivan Aidun and Ralph Morrison. On the gonality of Cartesian products of graphs. The
Electronic Journal of Combinatorics, 27(4):P4.52, 2020.
[2] Matthew Baker. Specialization of linear systems from curves to graphs. Algebra & Number
Theory, 2(6):613–653, 2008.
14
```

---

## Page 15

```text
Table 2: Summary of exact zero-ﬂoat computational veriﬁcations (verify_walsh_scramble.py
and verification_summary.json; 0 mismatches across all checks).
Veriﬁcation Domain Scope Viol. Exact Certiﬁed Outcome
Brute-force Walsh Q2, Q4, Q8, Q16 65,812 verts 0 |S1| = 2, |S2| = 8, |S3| = 120, |S4| = 28,672; |∂Cσ | = |Sk |;
Sk independent.
Exact inclusion-exclusion Q4–Q32 k = 2 . . . 5 0 |S5| = 1,741,440,992, |Cσ | = 79,797,697,
|S5|/231 ≈ 0.810922.
Code-ball stars Q6, Q7, Q8, Q16 65,984 verts 0 Widths 30/32, 56/64, 112/128, 30,720/32,768; all S
independent.
Extended Golay [24, 12, 8] code 4,096 words 0 Weight dist. {0 : 1, 8 : 759, 12 : 2576, 16 : 759, 24 : 1};
|S| = 1771 2048 223.
Harper edge & vertex bounds n = 4 . . . 200 0 fn(s) < 2n−1 ⇐⇒ s ≤ ⌊2n−1/3⌋ (n ≤ 12);( n
rn +1
)
/
( n
⌊n/2⌋
)
≥ 3 5 .
Cartesian powers G□2k (7 families) 15,636 verts 0 K□4 4 , C□4 4 , C□4 6 , K□4 3 , K□8 3 , C□4 5 , P □8 3 : uniform cells,
|∂Cσ | ≤ ∆|S|.
Analytic integer/Fraction bounds m, s ≤ 500 0 Lem. 3.1, trinomial slice, 25 exact Fraction checks,
crossover k = 7 . . . 14.
Table 3: Immutable SHA-256 digests and sizes of the archived companion veriﬁcation artifacts
(AIRR record ARR-2026-0F6MXGVEAH9YJ8AT).
Archived Artifact Path Bytes SHA-256 Digest
src/lean/WalshScrambleCore.lean 62,862 0d6c560d223230bdf572788e57fcf48586bd88bd3bf8cb8d9670dbdab34fd45a
src/python/verify_walsh_scramble.py 35,827 ccd448d3d3fdcdcdf74868b94132cf73751d055329a8e98467861bffdb4c0332
data/verification_summary.json 9,986 1b5dafde9c40ab956043c2d59fd6e7db200ebedf80974c95e7e1383c7ac225bd
[3] Matthew Baker and Serguei Norine. Riemann–Roch and Abel–Jacobi theory on a ﬁnite
graph. Advances in Mathematics, 215(2):766–788, 2007.
[4] Lisa Cenek, Lizzie Ferguson, Eyobel Gebre, Cassandra Marcussen, Jason Meintjes, Ralph
Morrison, Liz Ostermeyer, Shefali Ramakrishna, and Ben Weber. Scramble number and
tree-cut decompositions. The Art of Discrete and Applied Mathematics, 9(2):P2.05, 2026.
arXiv:2209.01459.
[5] L. Sunil Chandran and Telikepalli Kavitha. The treewidth and pathwidth of hypercubes.
Discrete Mathematics, 306(3):359–365, 2006.
[6] Marino Echavarria, Max Everett, Robin Huang, Liza Jacoby, Ralph Morrison, and Ben
Weber. On the scramble number of graphs. Discrete Applied Mathematics, 310:43–59,
2022.
[7] Michael Harp, Elijah Jackson, David Jensen, and Noah Speeter. A new lower bound on
graph gonality. Discrete Applied Mathematics, 309:172–179, 2022.
[8] L. H. Harper. Optimal assignments of numbers to vertices. Journal of the Society for
Industrial and Applied Mathematics, 12(1):131–135, 1964.
[9] L. H. Harper. Optimal numberings and isoperimetric problems on graphs. Journal of
Combinatorial Theory, 1(3):385–393, 1966.
[10] F. J. MacWilliams and N. J. A. Sloane. The Theory of Error-Correcting Codes. North-
Holland, Amsterdam, 1977.
[11] Josse van Dobben de Bruyn and Dion Gijswijt. Treewidth is a lower bound on graph
gonality. Algebraic Combinatorics, 3(4):941–953, 2020.
15
```
