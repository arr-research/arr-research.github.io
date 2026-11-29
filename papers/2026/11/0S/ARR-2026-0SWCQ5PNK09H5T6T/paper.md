# Exact Extremal Rigidity and a Dimensional Phase Transition for Diamond-Saturated Families in Boolean Lattices and Hypergrids

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
Exact Extremal Rigidity and a Dimensional Phase
Transition for Diamond-Saturated Families in
Boolean Lattices and Hypergrids
Lluis Eriksson∗
November 29, 2026
Abstract
In April 2026, Ivan and Jaffe settled a long-standing problem in extremal poset theory
by proving that the induced saturation number of the diamond poset D2 in the Boolean
lattice 2[n] is sat∗(2[n], D2) = n + 1, and conjectured that every extremal diamond-saturated
family of size n + 1 is either a maximal chain, the bottom star {∅} ∪
([n]
1
)
, or the top
star {[n]} ∪
( [n]
n−1
)
. Simultaneously, Çiçeksiz, Falgas-Ravry, Lato, and Sharifzadeh initiated
induced poset saturation in the hypergrid [t]n, proving a general Ω(√n) dichotomy.
We resolve the extremal classification part of Ivan and Jaffe’s conjecture for every n ≥ 1
(leaving the second clause |F | ≥ 2n−c open; Pillar A is proved self-containedly while Pillar B
builds on Ivan and Jaffe’s hypercube-layer bounds in Proposition 3.1) and uncover a sharp
dimensional rigidity phase transition at n = 2 versus n ≥ 3 across all finite mixed hypergrids
H = ∏n i=1[ti] (ti ≥ 2, rank R = ∑n i=1(ti − 1)):
1. Boolean Extremal Rigidity (Theorem 1.1): For every n ≥ 1, a diamond-saturated
family F ⊆ 2[n] has |F | = n + 1 if and only if F is a maximal chain, {∅} ∪ ([n] 1 ) , or
{[n]} ∪
( [n]
n−1
)
(count n! + 2 for n ≥ 2, and 1 for n = 1). In particular, every interior
diamond-saturated family (∅, [n] /∈ F ) satisfies |F | ≥ n + 2 for all n ≥ 3.
2. Hypergrid Jump-Step Lower Bound and Dimensional Phase Transition (Theorem 1.2):
Every boundary-anchored diamond-saturated family F ⊆ ∏n i=1[ti] (containing 0 or
t − 1) satisfies |F | ≥ R + 1. For every dimension n ≥ 3 and all t1, . . . , tn ≥ 2, ex-
act boundary-anchored rigidity holds: a boundary-anchored diamond-saturated family
satisfies |F | = R + 1 if and only if F is a maximal chain or a generalized coordinate
star S0, St−1 (count
( R
t1 −1,...,tn −1
)
+ 2). In stark contrast, at dimension n = 2, rigidity
breaks down whenever max(t1, t2) ≥ 3 in both the boundary-anchored and interior
regimes, witnessed by explicit families Yt1 ,t2 , It1 ,t2 , and Tt of size R + 1.
3. Sharp Singleton-Branch Stability (Theorem 1.3): Any non-star rooted diamond-saturated
family F ⊆ 2[n] (n ≥ 3, ∅ ∈ F , [n] /∈ F ) containing r1 ≥ 2 singletons satisfies
|F | ≥ 1 + r1(n − r1 + 1) ≥ 2n − 1, sharp at both r1 = 2 and r1 = n − 1.
4. Birkhoff Sub-Rank Collapse (Theorem 1.4): In the rank-k distributive lattice O(Bk) of
downsets of the k-element broom poset (k ≥ 3), sat∗(O(Bk), D2) = 3 (even among top-
anchored families) while rk(O(Bk))+1 = k +1 → ∞, demonstrating that distributivity
alone is insuﬀicient to force linear rank growth.
The poset structural cores, the general mixed-hypergrid Jump-Step Theorem and threshold
injection, the Pillar B and stability arithmetic closure cores, the infinite broom upper bound
sat∗(O(Bk), D2) ≤ 3 for all k ≥ 3, and five concrete 2D non-rigidity witnesses are formal-
ized in standalone Mathlib-free Lean 4.36.0 (35/35 public theorems strictly constructive,
zero Classical.choice, zero sorry) alongside exhaustive pure-stdlib zero-float Python
verification.
∗AIRR.SCIENCE Independent Research Lab (editor@airr.science).
1
AIRR.SCIENCE
```

---

## Page 2

```text
1 Introduction
Given a finite ambient poset (L, ≤) and a fixed finite poset P , a subset F ⊆ L is induced P -free
if no induced subposet of (F, ≤) is isomorphic to P , and induced P -saturated in L if F is induced
P -free while F ∪ {x} contains an induced copy of P for every x ∈ L \ F. The induced saturation
number sat∗(L, P ) is the minimum cardinality of an induced P -saturated family in L. Initiated
for set systems by Gerbner et al. [6] and formalized in the induced Boolean setting L = 2[n]
by Ferrara, Kay, Kramer, Martin, Reiniger, Smith, and Sullivan [4], induced poset saturation
has developed rapidly through the log2 n dichotomy of Keszegh, Lemons, Martin, Pálvölgyi,
and Patkós [9], the Ω(√n) dichotomy of Freschi, Piga, Sharifzadeh, and Treglown [5], and the
polynomial upper bound of Bastide, Groenland, Ivan, and Johnston [1].
Among all target posets, the 4-element diamond poset D2 (a bottom a, a top d, and two
incomparable middle elements b ‖ c with a < b, c < d) has served as the flagship benchmark.
Any maximal chain in 2[n] is D2-saturated of size n + 1, as are the bottom star S∅ := {∅} ∪ ([n] 1 )
and the top star S[n] := {[n]} ∪ ( [n] n−1 ) . Ferrara et al. [4] showed that any D2-saturated family
containing ∅ or [n] has size at least n + 1, whereas lower bounds for general families stalled
at Ω(√n) until Ivan and Jaffe established first linear growth [7] and then, in April 2026, the
exact saturation number sat∗(2[n], D2) = n + 1 [8]. In their concluding remarks [8, Section 4,
Conjecture 21], Ivan and Jaffe explicitly posed the extremal classification problem:
Conjecture [8]. Let F ⊆ 2[n] be diamond-saturated. If |F | = n+1, then F is either a
maximal chain, {∅}∪
([n]
1
)
, or {[n]}∪
( [n]
n−1
)
. Moreover, if ∅, [n] /∈ F , then |F | ≥ 2n−c
for some universal constant c.
In parallel, Çiçeksiz, Falgas-Ravry, Lato, and Sharifzadeh [3] extended induced poset sat-
uration from the hypercube 2[n] ∼= [2]n to the general hypergrid [t]n, proving a dichotomy
between O(1) and Ω(√n) growth and highlighting the structural obstructions caused by losing
consecutive-level biregularity when t ≥ 3.
1.1 Main Results
We resolve the first part of Ivan and Jaffe’s conjecture completely for all n ≥ 1, determine the
exact boundary-anchored saturation number and extremal rigidity phase transition across all
finite mixed hypergrids H = ∏n i=1[ti] (where [ti] := {0, 1, . . . , ti − 1} with coordinatewise order
and rank R := ∑n i=1(ti − 1)), establish sharp quadratic stability for singleton-branch rooted
Boolean families, and identify the exact Birkhoff lattice boundary at which linear rank growth
collapses.
For a mixed hypergrid H = ∏n i=1[ti] with minimum 0 = (0, . . . , 0) and maximum t − 1 =
(t1 − 1, . . . , tn − 1), define the generalized bottom star and generalized top star by
S0 := {0} ∪ {rei : 1 ≤ i ≤ n, 1 ≤ r ≤ ti − 1}, St−1 := {(t − 1) − x : x ∈ S0},
each of exact cardinality R + 1. A family F ⊆ H is boundary-anchored if 0 ∈ F or t − 1 ∈ F,
and interior if 0, t − 1 /∈ F .
Theorem 1.1 (Complete Resolution of Ivan and Jaffe’s Boolean Extremal Rigidity Conjecture).
For every integer n ≥ 1, an induced diamond-saturated family F ⊆ 2[n] satisfies |F | = n + 1 if
and only if F is a maximal chain, the bottom star {∅} ∪
([n]
1
)
, or the top star {[n]} ∪
( [n]
n−1
)
. In
particular:
(i) The exact number of extremal diamond-saturated families in 2[n] is 1 for n = 1 and n! + 2
for every n ≥ 2.
(ii) Every interior diamond-saturated family F ⊆ 2[n] (∅, [n] /∈ F ) satisfies |F | ≥ n + 2 for all
n ≥ 3 (and no interior diamond-saturated family exists for n ∈ {1, 2}).
2
```

---

## Page 3

```text
Extending from 2[n] to arbitrary mixed hypergrids reveals an unexpected dimensional phase
transition: rigidity is not a Boolean artifact of t = 2, nor does it break merely because t ≥ 3—
rather, rigidity holds universally in all dimensions n ≥ 3 for all t1, . . . , tn ≥ 2, and fails sharply
at dimension n = 2 whenever max(t1, t2) ≥ 3.
Theorem 1.2 (Universal Dimensional Phase Transition for Hypergrid Rigidity). Let H =∏n
i=1[ti] with n ≥ 1, ti ≥ 2, and rank R = ∑n i=1(ti − 1).
(a) Universal boundary-anchored lower bound (all n ≥ 1, all ti ≥ 2): Every boundary-anchored
diamond-saturated family F ⊆ H satisfies |F | ≥ R + 1 = 1 + ∑n i=1(ti − 1) (in particular,
|F | ≥ (t − 1)n + 1 in [t]n).
(b) Exact rigidity for all dimensions n ≥ 3 and all t1, . . . , tn ≥ 2: A boundary-anchored
diamond-saturated family F ⊆ H achieves |F | = R + 1 if and only if F is a maximal
chain, S0, or St−1. Consequently, the exact count of boundary-anchored extremal families
in H is
( R
t1−1,...,tn−1
)
+ 2.
(c) Sharp breakdown at dimension n = 2: On [t1] × [t2] with max(t1, t2) ≥ 3 (without loss of
generality t1 ≥ 3 and t2 ≥ 2 by coordinate symmetry), rigidity fails in both the boundary-
anchored and interior regimes at size R + 1 = t1 +t2 −1, witnessed by the rooted non-chain,
non-star family
Yt1,t2 := {(r, 0) : 0 ≤ r ≤ t1−2}∪{(t1−2, s) : 1 ≤ s ≤ t2−2}∪{(t1−1, t2−2), (t1−2, t2−1)},
the interior size-(R + 1) family (0, (t1 − 1, t2 − 1) /∈ It1,t2 )
It1,t2 := {(r, 0) : 1 ≤ r ≤ t1 − 1} ∪ {(0, s) : 1 ≤ s ≤ t2 − 1} ∪ {(1, 1)},
and, for t1 = t2 = t ≥ 3, the anti-diagonal family Tt := {(0, y) : 0 ≤ y ≤ t − 1} ∪ {(x, t −
1 − x) : 1 ≤ x ≤ t − 1}.
Returning to 2[n], we next prove a sharp stability gap above n+1 for rooted non-star families
with at least two singleton children, complemented by an exhaustive stability census of 2[3] and
2[4].
Theorem 1.3 (Sharp Singleton-Branch Stability on 2[n]). Let n ≥ 3, and let F ⊆ 2[n] be
diamond-saturated with ∅ ∈ F , [n] /∈ F , and F ⁄= {∅} ∪
([n]
1
)
. If F contains r1 ≥ 2 singletons,
then r1 ≤ n − 1 and
|F | ≥ 1 + r1(n − r1 + 1) ≥ 2n − 1.
Equality |F | = 2n − 1 is achieved for every n ≥ 3 at both endpoints r1 = n − 1 (the double-star
Rn := {∅} ∪ {{i}, {i, n} : 1 ≤ i ≤ n − 1}) and r1 = 2 (the double-chain Cn := {∅, {n}} ∪
{{1, . . . , k} : 1 ≤ k ≤ n − 1} ∪ {{n} ∪ {2, . . . , k} : 2 ≤ k ≤ n − 1}).
Finally, by Birkhoff’s representation theorem [2], every finite distributive lattice is isomor-
phic to the downset lattice O(P ) of its poset P of join-irreducibles (of rank rk(O(P )) = |P |),
and O(P ) is a hypergrid ∏n i=1[ti] if and only if P is a disjoint union of chains. We prove
that distributivity alone is insuﬀicient for linear rank growth: there exist arbitrarily large-rank
distributive lattices whose diamond saturation number collapses to a constant.
Theorem 1.4 (Birkhoff Threshold: Infinite Sub-Rank Collapse in Non-Hypergrid Distributive
Lattices). For every integer k ≥ 3, let Bk denote the k-element broom poset consisting of a
(k − 2)-chain c1 < · · · < ck−2 topped by two incomparable leaves a, b (ck−2 < a, b). Then the
finite distributive lattice Lk := O(Bk) has rank rk(Lk) = k, yet
sat∗(Lk, D2) = 3,
achieved by the 3-element top-anchored family {Ta, Tb, Tab} where Ta = {c1, . . . , ck−2, a}, Tb =
{c1, . . . , ck−2, b}, and Tab = Bk.
3
```

---

## Page 4

```text
Figure 1: Boolean extremal rigidity and stability hierarchy. (a) Comparison of the exact
extremal threshold sat∗(2[n], D2) = n + 1 (Theorem 1.1: chains and stars only), the Pillar B
interior exclusion gap |F | ≥ n + 2, the sharp 2n − 1 singleton-branch rooted stability floor
(Theorem 1.3), and exhaustive interior minima 2n on 2[3], 2[4]. (b) Quadratic lower bound
1 + r1(n − r1 + 1) at n = 7 (sharp at r1 = 2 via C7 and r1 = 6 via R7) alongside the exhaustive
2[4] census breakdown.
2 Hypergrid Jump-Step Engine and Dimensional Phase Transi-
tion: Proof of Theorem 1.2
We prove Theorem 1.2 first, as its t1 = · · · = tn = 2 specialization immediately yields the
boundary-anchored half (Pillar A) of Theorem 1.1 for all n ≥ 3.
Throughout this section, let H = ∏n i=1[ti] with ti ≥ 2 and R = ∑n i=1(ti − 1), where
coordinate indices range over i ∈ {1, . . . , n} and coordinate values range over [ti] := {0, . . . , ti −
1}. For x ∈ H, i ∈ {1, . . . , n}, and r ∈ {0, . . . , ti − 1}, write setCoord(x, i, r) for the point
obtained by replacing xi with r while leaving all coordinates j ⁄= i unchanged, and write
rk(x) := ∑n j=1 xj .
We begin with two elementary poset facts (both formalized in Lean 4 as not_incomp_
below_of_bot_mem, not_incomp_of_bot_top_mem, and rooted_missing_below_must_be_middle):
• Out-Tree Lemma: If F ⊆ H is diamond-free and 0 ∈ F, then for every d ∈ F, the set
{y ∈ F : y < d} is totally ordered (a chain); consequently, the Hasse diagram of F is an
out-tree rooted at 0, and every v ∈ F \ {0} has a unique immediate parent p(v) ∈ F. If
both 0, t − 1 ∈ F , then F is a chain (hence a maximal chain of size R + 1 when saturated).
• Rooted Middle-Placement Lemma: If 0 ∈ F is diamond-free and x ∈ H \ F lies strictly
below some d0 ∈ F , then in any induced diamond {a, b, c, d} ⊆ F ∪ {x}, x cannot be the
bottom (else 0 < {b, c} < d lies in F) nor the top (else 0 < {b, c} < d0 lies in F); thus x
must be a middle element.
Lemma 2.1 (Hypergrid Jump-Step Lemma). Let F ⊆ H = ∏n i=1[ti] be diamond-saturated with
0 ∈ F . Then for every coordinate i ∈ [n] and every threshold r ∈ {1, . . . , ti − 1}, there exists
u ∈ F such that ui < r and setCoord(u, i, r) ∈ F .
Proof. Consider the axis point ei,r := rei = setCoord(0, i, r) ∈ H. If ei,r ∈ F, we may take
u = 0. Otherwise ei,r /∈ F . Every element of F below ei,r has zero coordinates for all j ⁄= i and
therefore forms a chain; hence ei,r cannot be the top of a diamond, nor can it be the bottom
(since 0 ∈ F ). By saturation, ei,r is a middle element of a diamond with some top d0 ∈ F ,
giving at least one crossing pair (b, d) = (0, d0) ∈ F 2 satisfying b < d, bi < r, and r ≤ di.
4
```

---

## Page 5

```text
Among all pairs (b, d) ∈ F 2 with b < d, bi < r, and r ≤ di, choose one maximizing rk(b),
and set T := setCoord(b, i, r) ∈ H. Clearly b < T ≤ d. If T ∈ F , taking u = b completes the
proof. Suppose instead that T /∈ F ; then T < d, so by the Rooted Middle-Placement Lemma,
saturation at T yields b′, d′ ∈ F with T < d′, b′ < d′, and T ‖ b′. Because both b < T < d′ and
b′ < d′ lie in F, the Out-Tree Lemma forces b and b′ to be comparable; we cannot have b′ ≤ b
(as b < T would imply b′ < T , contradicting T ‖ b′), so b < b′ and hence rk(b′) > rk(b). Because
b ≤ b′ implies b′ j ≥ bj = Tj for all j ⁄= i while T ⁄≤ b′, necessarily b′ i < Ti = r; meanwhile T < d′
gives d′ i ≥ Ti = r. Thus (b′, d′) is a crossing pair with rk(b′) > rk(b), contradicting maximality.
(Formally verified constructively in Lean 4 by jump_step_exists.)
Remark 2.2. Notice why Lemma 2.1 uses setCoord(u, i, r) (allowing ui < r − 1) rather
than insisting on a unit step ui = r − 1: in [3] × [2], the diamond-saturated family J3,2 =
{(0, 0), (0, 1), (1, 1), (2, 0)} contains the jump edge (0, 0) → (2, 0) and has no unit-step edge
increasing coordinate 1 from 1 to 2. In the Boolean case ti = 2 (r = 1), ui < 1 automatically
forces ui = 0, so every jump step is a unit bit-flip.
Lemma 2.3 (Unique-Coordinate Threshold Injection). Let F ⊆ H be diamond-free with 0 ∈ F .
If u, u′ ∈ F , i, i′ ∈ [n], ui < r, u′ i′ < r′, and w := setCoord(u, i, r) = setCoord(u′, i′, r′) ∈ F ,
then i = i′ and r = r′.
Proof. Since u < w and u′ < w in F, the Out-Tree Lemma forces u and u′ to be comparable.
If i ⁄= i′, then ui < r = wi = u′ i (so u′ ⁄≤ u) and u′ i′ < r′ = wi′ = ui′ (so u ⁄≤ u′), a
contradiction. Hence i = i′, and then r = wi = wi′ = r′. (Formally verified in Lean 4 by
jump_step_target_injective.)
Proof of Theorem 1.2. (a) Universal lower bound. By order duality (x ↦→ (t − 1) − x),
assume 0 ∈ F . By Lemma 2.1, each of the R = ∑n i=1(ti − 1) threshold pairs (i, r) (1 ≤ i ≤ n,
1 ≤ r ≤ ti − 1) admits a vertex v(i, r) = setCoord(u, i, r) ∈ F \ {0} with u ∈ F and ui < r. By
Lemma 2.3, the map (i, r) ↦→ v(i, r) is injective into F \ {0}, whence |F | ≥ 1 + R.
(b) Exact rigidity for all n ≥ 3 and all t1, . . . , tn ≥ 2. For suﬀiciency, every maximal
chain C ⊆ H has size R+1, is trivially diamond-free, and for any x /∈ C the largest c− ∈ C below
x and smallest c+ ∈ C above x differ in rank by at least 2, so any c∗ ∈ C with c− < c∗ < c+
yields the induced diamond c− < {x, c∗} < c+. Likewise, S0 has size 1 + R, is a rooted out-tree
(hence diamond-free), and any x /∈ S0 has at least two nonzero coordinates i ⁄= j, forming the
induced diamond 0 < {xiei, xj ej } < x; duality gives the same for St−1.
For necessity, let F ⊆ H be boundary-anchored with |F | = R + 1. By duality, assume 0 ∈ F .
If t − 1 ∈ F , the Out-Tree Lemma forces F to be a chain, hence a maximal chain of size R + 1.
Assume now that t − 1 /∈ F .
Because |F \ {0}| = R, the injection (i, r) ↦→ v(i, r) from part (a) is a bijection: every non-
root vertex v ∈ F \ {0} is v(i, r) for a unique threshold (i, r), with an ancestor u < v differing
from v only in coordinate i. Since any intermediate element z ∈ F with u ≤ z < v also satisfies
zj = vj for all j ⁄= i, the immediate parent p(v) of v in the out-tree F satisfies p(v)j = vj for all
j ⁄= i and p(v)i < r = vi. In other words, every cover edge of F increases a single coordinate i
to a unique threshold value r. Consequently, for every (i, r) and every x ∈ F ,
xi = r =⇒ v(i, r) ≤ x (1)
(as the last edge along 0 → x modifying coordinate i must set it to r, hence must enter v(i, r)).
Write vi := v(i, ti − 1) for the unique vertex setting coordinate i to its maximum ti − 1.
Let c1, . . . , cm (m ≥ 1) be the children of 0 in F, and let Cq := {x ∈ F : cq ≤ x} be the
subtree rooted at cq. Because each cover edge (0, cq) modifies one coordinate, each child has
the form cq = rqeiq with 1 ≤ rq ≤ tiq − 1; since distinct children of 0 are incomparable, the
coordinates i1, . . . , im are pairwise distinct. Moreover, the subtrees C1, . . . , Cm are pairwise
disjoint, and x ∈ F satisfies x ≥ cq if and only if x ∈ Cq. We split on whether m ≥ 2 or m = 1.
5
```

---

## Page 6

```text
Case 1: m ≥ 2. For every j ∈ [n], let π(j) ∈ {1, . . . , m} be the unique branch index such
that vj ∈ Cπ(j); by (1), every x ∈ F with xj = tj − 1 belongs to Cπ(j).
1. Claim 1.1: π(iq) = q for every q ∈ {1, . . . , m}. Suppose for contradiction that π(iq) =
k ⁄= q. Then rq < tiq − 1 (else cq = (tiq − 1)eiq would give cq ∈ Cq ∩ Ck). Consider
S′ := (tiq − 1)eiq /∈ F . Every element of F below S′ lies on the iq-axis (a chain), while
any D ∈ F with D > S′ satisfies Diq = tiq − 1 (so D ∈ Ck) and D > S′ > cq (so D ∈ Cq),
impossible since Ck ∩ Cq = ∅. Thus S′ cannot form a diamond with F, contradicting
saturation.
2. Claim 1.2: m = n. Suppose there exists a coordinate j /∈ {i1, . . . , im}. Let k := π(j),
pick any ℓ ∈ {1, . . . , m} \ {k} (since m ≥ 2), and consider S := (tj − 1)ej + rℓeiℓ /∈ F .
Any D ∈ F with D ≥ S satisfies Dj = tj − 1 =⇒ D ∈ Ck and D ≥ cℓ =⇒ D ∈ Cℓ,
impossible since Ck ∩ Cℓ = ∅; hence nothing in F lies above S. Meanwhile, any nonzero
y ∈ F with y ≤ S has support inside {j, iℓ}; since j /∈ {i1, . . . , im}, the only child of 0
below S is cℓ, so every such y satisfies y ∈ Cℓ, yiℓ = rℓ, and yw = 0 for all w /∈ {j, iℓ}. Thus
{y ∈ F : y ≤ S} is totally ordered by coordinate j (a chain), contradicting saturation at
S.
3. Claim 1.3: ri = 1 for every i ∈ [n] (using n ≥ 3). Reindex so ci = riei for each i ∈ [n].
Suppose for contradiction that r1 ≥ 2. Since every element of C1 has coordinate 1 at least
r1, the vertex v(1, r1 − 1) lies in some branch Ck with k ⁄= 1. Because n ≥ 3, choose a
third coordinate ℓ ∈ [n] \ {1, k}, and consider S := (r1 − 1)e1 + rℓeℓ. Any D ∈ F with
D ≥ S lies in Cℓ (as D ≥ cℓ) and cannot have D1 ≥ r1 (else D ≥ c1 =⇒ D ∈ C1,
contradicting C1 ∩ Cℓ = ∅); hence D1 = r1 − 1, which by (1) forces D ≥ v(1, r1 − 1) ∈ Ck,
contradicting Ck ∩ Cℓ = ∅. In particular, taking D = S shows S /∈ F , and no element of
F lies above S. Conversely, since r1 − 1 < r1, c1 ⁄≤ S, so the only child of 0 below S is
cℓ; as above, {y ∈ F : y ≤ S} has yℓ = rℓ and support in {1, ℓ}, forming a chain. Thus
S /∈ F forms no diamond with F, contradiction.
Hence ci = ei for all i ∈ [n]. For any x ∈ F , if xi ≥ 1 and xj ≥ 1 for i ⁄= j, then x ≥ ci and
x ≥ cj give x ∈ Ci ∩ Cj = ∅, impossible. Therefore every x ∈ F \ {0} is supported on a single
coordinate, forcing F = S0.
Case 2: m = 1 (using n ≥ 3). Reindexing coordinates so that i1 = 1, 0 has a unique child
c1 = r1e1, so every x ∈ F \ {0} satisfies x1 ≥ r1 ≥ 1. Consider S0 := (0, t2 − 1, . . . , tn − 1) /∈ F .
Only 0 lies below S0 in F, so saturation forces some D ∈ F with D > S0; since t − 1 /∈ F , this
forces t1 ≥ 3 and D = (d1, t2 − 1, . . . , tn − 1) with 1 ≤ d1 ≤ t1 − 2 (if t1 = 2, then D1 ≥ 1 = t1 − 1
would give D = t − 1 ∈ F , contradiction).
Crucially, because D attains the maximum value tj − 1 in every coordinate j ≥ 2, every
y ∈ F with y1 ≤ d1 satisfies y ≤ D, and hence by the Out-Tree Lemma lies on the single chain
ΓD := {y ∈ F : y ≤ D}. In particular, all n − 1 vertices v2, . . . , vn lie on ΓD (as Dj = tj − 1
implies vj ≤ D by (1)). Relabel {2, . . . , n} as j1, . . . , jn−1 in their order along ΓD:
0 < vj1 < vj2 < · · · < vjn−1 ≤ D.
Because n ≥ 3, we have n − 1 ≥ 2, so vj1 < vjn−1 strictly. Meanwhile, v1 = v(1, t1 − 1) has
(v1)1 = t1 − 1 > d1, so v1 /∈ ΓD; also vjn−1 ⁄≤ v1 (else v1 would have (v1)j = tj − 1 for all j ≥ 2
as well as (v1)1 = t1 − 1, giving v1 = t − 1 /∈ F ). Thus v1 ‖ vjn−1 .
Let pmin ∈ ΓD be the lowest vertex on ΓD that has a child outside ΓD (such a vertex exists
since v1 /∈ ΓD). Then every x ∈ F with x1 > d1 satisfies x > pmin. Furthermore, pmin < vjn−1
(if pmin ≥ vjn−1 , then v1 > pmin ≥ vjn−1 gives v1 = t − 1, contradiction). We consider two
positions of pmin on ΓD:
6
```

---

## Page 7

```text
• Subcase 2a: pmin ≥ vj1 . Then (pmin)j1 = tj1 − 1 ≥ 1. Define W ∈ H by Wj1 := 0 and
Wq := tq − 1 for all q ⁄= j1. Any z ∈ F with z ≥ W has z1 = t1 − 1 =⇒ z ≥ v1 and
zjn−1 = tjn−1 −1 =⇒ z ≥ vjn−1 , impossible since v1 ‖ vjn−1 in the out-tree F; thus W /∈ F
and nothing in F lies above W . Conversely, any y ∈ F with y ≤ W has yj1 = 0 < (pmin)j1 ,
so y ⁄≥ pmin, forcing y ∈ ΓD (a chain). This contradicts saturation at W .
• Subcase 2b: pmin < vj1 . Then pmin < vj1 < vjn−1 . Let qﬁrst be the first vertex strictly
above pmin on ΓD whose incoming cover edge increases some coordinate ℓ ∈ {2, . . . , n}
(so (qﬁrst)ℓ > (pmin)ℓ, while every vertex on ΓD strictly below qﬁrst has coordinate j at
most (pmin)j for every j ≥ 2). Note that qﬁrst ≤ vj1 (since vj1 itself lies strictly above pmin
on ΓD and its incoming cover edge increases coordinate j1 ∈ {2, . . . , n}). Because n ≥ 3,
choose a coordinate k ∈ {2, . . . , n} \ {ℓ}; then qﬁrst ≤ vj1 ≤ vk.
Define M := {x ∈ F : x1 > d1 and xj = (pmin)j for all j /∈ {1, k}}. Notice that M is
nonempty: by definition of pmin, pmin has a child z∗ ∈ F \ ΓD; since z∗ /∈ ΓD forces z∗ 1 >
d1 ≥ (pmin)1 and the cover edge (pmin, z∗) changes only a single coordinate, z∗ j = (pmin)j
for all j ≥ 2, so z∗ ∈ M. Choose M ∈ M maximizing Mk. We have Mk < tk − 1:
otherwise M ≥ vk ≥ qﬁrst by (1), giving Mℓ ≥ (qﬁrst)ℓ > (pmin)ℓ = Mℓ, impossible.
Now set W := setCoord(M, k, tk − 1) ∈ H. Note that Wk = tk − 1 while Wℓ = (pmin)ℓ <
(qﬁrst)ℓ ≤ (vk)ℓ, so W ⁄≥ vk and thus W /∈ F . Moreover, any z ∈ F with z ≥ W satisfies
both z > M (as W > M ) and z ≥ vk (by (1) since zk = tk − 1); by the Out-Tree
Lemma, M and vk would have to be comparable, impossible because M1 > d1 ≥ (vk)1
while (vk)k = tk − 1 > Mk. Hence nothing in F lies above W . On the other hand, let
y ∈ F satisfy y ≤ W :
– If y1 ≤ d1, then y ∈ ΓD, and yℓ ≤ Wℓ = (pmin)ℓ < (qﬁrst)ℓ forces y < qﬁrst, whence
yj ≤ (pmin)j ≤ Mj for all j ≥ 2 and y1 ≤ d1 < M1, i.e., y ≤ M .
– If y1 > d1, then y > pmin, so (pmin)j ≤ yj ≤ Wj = (pmin)j for all j /∈ {1, k}, placing
y ∈ M. By maximality of Mk, yk ≤ Mk; since also y1 ≤ W1 = M1, we have y ≤ M .
Thus every y ∈ F with y ≤ W satisfies y ≤ M , so {y ∈ F : y ≤ W } is a chain,
contradicting saturation at W .
Case 2 is impossible, establishing part (b). The exact count
( R
t1−1,...,tn−1
)
+2 follows immediately
since maximal chains in H biject with coordinate-step words using each coordinate i exactly
ti − 1 times, and S0, St−1 are non-chains for n ≥ 3.
(c) Sharp breakdown at n = 2 (max(t1, t2) ≥ 3). Assume without loss of generality
t1 ≥ 3 and t2 ≥ 2, so R + 1 = t1 + t2 − 1.
• Rooted family Yt1,t2 : It has cardinality (t1 − 1) + (t2 − 2) + 2 = t1 + t2 − 1 and is an out-tree
rooted at (0, 0) with a single trunk to q = (t1 − 2, t2 − 2) forking into (t1 − 1, t2 − 2) and
(t1 − 2, t2 − 1), hence diamond-free, non-chain, and non-star. For any (x, y) /∈ Yt1,t2 :
if (x, y) = (t1 − 1, t2 − 1), then q < {(t1 − 1, t2 − 2), (t1 − 2, t2 − 1)} < (x, y) is a
diamond; if x = t1 − 1 and 0 ≤ y ≤ t2 − 3 (when t2 ≥ 3), then (t1 − 2, y) < {(t1 −
2, y + 1), (x, y)} < (t1 − 1, t2 − 2) is a diamond; and if 0 ≤ x ≤ t1 − 3 and y ≥ 1, then
(x, 0) < {(x + 1, 0), (x, y)} < (t1 − 2, t2 − 1) is a diamond.
• Interior family It1,t2 : It has cardinality (t1 − 1) + (t2 − 1) + 1 = t1 + t2 − 1 and omits
both (0, 0) and (t1 − 1, t2 − 1) (since t1 ≥ 3 =⇒ (1, 1) ⁄= (t1 − 1, t2 − 1)). The two chains
{(r, 0) : r ≥ 1} and {(0, s) : s ≥ 1} are mutually incomparable, and (1, 1) lies only above
(1, 0) and (0, 1), which have no common lower bound in It1,t2 ; hence It1,t2 is diamond-free.
For saturation: (0, 0) < {(1, 0), (0, 1)} < (1, 1) is a diamond, and for any missing (x, y)
with x ≥ 1, y ≥ 1, either x ≥ 2 (giving (1, 0) < {(1, 1), (x, 0)} < (x, y)) or y ≥ 2 (giving
(0, 1) < {(1, 1), (0, y)} < (x, y)).
7
```

---

## Page 8

```text
Figure 2: Dimensional phase transition for hypergrid extremal rigidity. (a) Exhaustive
rooted jump-step out-tree census from verify_diamond_rigidity.py: the count of non-star
rooted extremal families of size R + 1 grows rapidly in dimension n = 2 (2, 5, 13, 39 across
[3] × [2], [4] × [2], [3]2, [4] × [3]) and drops abruptly to exact zero across all n ≥ 3 hypergrids
([3] × [2]2, [4] × [2]2, [3]2 × [2], [3]3), confirming Theorem 1.2(b)–(c). (b) Grid geometry of four
Lean 4-certified 2D non-rigidity witnesses (Y3,2, I3,2, J3,2, T3).
• Anti-diagonal family Tt (t1 = t2 = t ≥ 3): It has cardinality t + (t − 1) = 2t − 1, is an
out-tree rooted at (0, 0) (where each (x, t − 1 − x) lies above (0, 0), . . . , (0, t − 1 − x) and
is incomparable to all other (x′, t − 1 − x′)), hence diamond-free. For any missing (x, y)
(x ≥ 1): if x + y < t − 1, then (0, y) < {(x, y), (0, y + 1)} < (x, t − 1 − x) is a diamond; if
x + y > t − 1, then (0, 0) < {(0, y), (x, t − 1 − x)} < (x, y) is a diamond (note y > t − 1 − x
and x ≥ 1 guarantee (0, y) ‖ (x, t − 1 − x)).
3 Boolean Extremal Rigidity: Proof of Theorem 1.1
For n = 1, 2[1] = {∅, {1}} is the unique diamond-saturated family (simultaneously a maximal
chain and both stars). For n = 2, no interior family exists (any F ⊆ {{1}, {2}} allows adding ∅
without creating a diamond), while any boundary-anchored family of size 3 is a maximal chain
(2 chains), {∅, {1}, {2}}, or {{1}, {2}, {1, 2}}, giving count 4 = 2! + 2.
For n ≥ 3, the boundary-anchored case (∅ ∈ F or [n] ∈ F ) is already completely proved
by Theorem 1.2(b) with t1 = · · · = tn = 2. It remains to prove Pillar B: every interior
diamond-saturated family F ⊆ 2[n] (∅, [n] /∈ F , n ≥ 3) satisfies |F | ≥ n + 2.
We build on the layer decomposition of Ivan and Jaffe [8, Sections 2–3], proving the separa-
tion and boundary-witness properties directly below so that Pillar B relies externally only on
their three general hypercube-layer bounds (Proposition 3.1), and strengthening their Section 4
counting arguments at all three critical bottlenecks. For an interior diamond-saturated family
F ⊆ 2[n] (∅, [n] /∈ F ):
• A and X denote the families of minimal and maximal elements of F, respectively, with
mA := maxA∈A |A|, W := {i ∈ [n] : i /∈ ∪ A∈A A}, and W := ∩ X∈X X.
• B is the set of inclusion-maximal sets B ∈ 2[n] \ F that contain no element of F (i.e.,
A ⁄⊆ B for all A ∈ A, so by saturation every B ∈ B must be the bottom element of an
induced diamond with three elements in F); G(B) ⊆ F is the set of middle elements of
diamonds whose bottom lies in B. Dually, Y is the set of inclusion-minimal sets Y ∈ 2[n] \F
contained in no element of F (i.e., Y ⁄⊆ X for all X ∈ X ), and H(Y) ⊆ F is the set of
8
```

---

## Page 9

```text
middle elements of diamonds whose top lies in Y. (Note that B contains the subfamily
BIJ ⊆ B of [8], which additionally excludes subsets of minimal elements: any strictly
larger F-avoiding set also avoids being contained in a minimal element, so maximality
within BIJ implies maximality within B, and dually YIJ ⊆ Y. Thus G(BIJ) ⊆ G(B) and
H(YIJ) ⊆ H(Y), so all lower bounds in Proposition 3.1 hold a fortiori while preserving all
immediate properties and Lemma 3.5.)
• Immediate self-contained properties: (1) A∩H(Y) = ∅ and X ∩G(B) = ∅ (every M ∈ G(B)
is a middle vertex of a diamond B < {M, M ′} < D with D ∈ F , so M < D =⇒ M /∈ X ;
dually for H(Y); cf. [8, Proposition 19]); (2) for every B ∈ B and every i /∈ B, maximality
of B forces B ∪ {i} to contain some Ai ∈ A with i ∈ Ai (cf. [8, Lemma 8]), and dually for
every Y ∈ Y and j ∈ Y there exists Xj ∈ X with Y \ {j} ⊆ Xj and j /∈ Xj ; (3) whenever
W ⁄= ∅, there automatically exist incomparable A ∈ A and X0 ∈ X : indeed, if every A ∈ A
were contained in every X ∈ X , then U := ∪ A∈A A ⊆ X for all X ∈ X , so no F ∈ F
could satisfy F ⊆ W = [n] \ U (as every F ∈ F contains some nonempty A ∈ A ⊆ U )
and no F ∈ F could satisfy W ⊆ F (as F ⊆ X ∈ X would force X ⊇ U ∪ W = [n] /∈ F),
leaving W /∈ F completely isolated in F ∪ {W }, contradicting saturation.
The sole external input used in Pillar B is the following trio of general hypercube-layer
bounds from Ivan and Jaffe [8], which hold for every interior diamond-saturated family F ⊆ 2[n]
with no upper bound on |F |:
Proposition 3.1 (Hypercube-Layer Bounds, Ivan and Jaffe [8]). Let F ⊆ 2[n] be an interior
diamond-saturated family. Then:
(a) |A ∪ G(B)| ≥ n + 1 − mA − |W | and dually |X ∪ H(Y)| ≥ n + 1 − maxX∈X (n − |X|) − |W |
[8, Corollary 15].
(b) If W ⁄= ∅ and F1 := {M ∈ G(B) : W ⊆ M }, then |F1 ∪ A| ≥ n + 1 − |W | [8, Corollary 17],
and for every A ∈ A and every i ∈ W there exist Xi, Xi ∪ {i} ∈ F with i /∈ Xi and A ⊆ Xi
(from the upward-step proof of [8, Lemma 6] as applied in [8, Section 4], where i /∈ Xi
holds by construction).
We now establish the five self-contained lemmas needed to push |F | ≥ n + 1 to |F | ≥ n + 2,
starting with a short direct proof that A and X are disjoint (strengthening [8, Proposition 18]).
Lemma 3.2 (Minimal–Maximal Separation). If F ⊆ 2[n] is an interior diamond-saturated
family containing an element E ∈ A ∩ X , then |F | ≥ n + 1 + ⌈n/2⌉. In particular, whenever
|F | ≤ n + 1, we have A ∩ X = ∅.
Proof. Suppose E ∈ A ∩ X ; since ∅, [n] /∈ F, we have 1 ≤ |E| ≤ n − 1. For each i ∈ E,
the set E \ {i} /∈ F has no element of F below it (as E ∈ A), so saturation gives a diamond
E\{i} < {Pi, Ci} < Di in F. At least one middle vertex, say Pi, omits i (else E ⊆ Pi, Ci gives the
diamond E < {Pi, Ci} < Di in F), so Pi ∩E = E \{i} and |Pi| ≥ |E|. Because E ∈ X is maximal
and Di ⁄= E, we cannot have E ⊆ Di, so Di ∩ E = E \ {i} and |Di| ≥ |Pi| + 1 ≥ |E| + 1. Set
S1 := {Pi : i ∈ E} (|S1| = |E|) and T1 := {Di : i ∈ E} (|T1| = |E|, since Di∩E = E\{i} uniquely
identifies i). Note T1 ∩S1 = ∅ (if Di = Pi′ then E \{i} = E \{i′}, forcing i = i′ and contradicting
Pi ⊊ Di). Dually, for each j /∈ E, E ∪ {j} yields a diamond Lj < {Qj , Rj } < E ∪ {j}
with Lj , Qj , Rj ∈ F , Qj ∪ E = Lj ∪ E = E ∪ {j}, |Qj | ≤ |E|, and |Lj | ≤ |E| − 1, giving
S2 := {Qj : j /∈ E} (|S2| = n − |E|) and T2 := {Lj : j /∈ E} (|T2| = n − |E|) with T2 ∩ S2 = ∅.
We verify that {E}, T1, T2, S1 ∪ S2 are pairwise disjoint: every element of T1 has size ≥ |E| + 1
(hence is disjoint from {E}∪S2 ∪T2) and T1 ∩S1 = ∅ by the index-uniqueness check above; dually,
every element of T2 has size ≤ |E| − 1 (hence is disjoint from {E} ∪ S1 ∪ T1) and T2 ∩ S2 = ∅;
and E /∈ S1 ∪ S2 since Pi ∩ E = E \ {i} ⁄= E and Qj ∪ E = E ∪ {j} ⁄= E. Consequently,
|F | ≥ 1 + |T1| + |T2| + |S1 ∪ S2| ≥ 1 + |E| + (n − |E|) + max(|E|, n − |E|) ≥ n + 1 + ⌈n/2⌉.
9
```

---

## Page 10

```text
Lemma 3.3 (Non-Unique Extrema). If F ⊆ 2[n] is diamond-saturated with [n] /∈ F (resp.
∅ /∈ F ), then |X | ≥ 2 (resp. |A| ≥ 2).
Proof. First, F cannot be empty: if F = ∅ then [n] /∈ F could be added without forming
a diamond, contradicting saturation; hence |X | ≥ 1. Suppose for contradiction that X =
{X} is a unique maximal element of F. Since X ⁄= [n], pick j ∈ [n] \ X and set s := X ∪
{j} /∈ F . Every element y ∈ F satisfies y ⊆ X ⊊ s, so nothing in F lies above s. By
saturation, s must be the top of a diamond a < {b, c} < s with a, b, c ∈ F . Since b, c ⊆ X
and b ‖ c, neither b nor c equals X, so a < {b, c} < X is already an induced diamond in F, a
contradiction. The statement |A| ≥ 2 follows by complementation. (Formally verified in Lean 4
by no_unique_maximal_below_missing.)
Lemma 3.4 (Strict Cardinality Separation). Let F ⊆ 2[n] be an interior diamond-saturated
family. For every minimal element A ∈ A, |{F ∈ F : |F | ≥ |A|}| ≥ |A| + 1. Dually, for every
maximal element X ∈ X , |{F ∈ F : |F | ≤ |X|}| ≥ n − |X| + 1.
Proof. Fix A ∈ A. For each i ∈ A, the set A \ {i} does not belong to F and has no element
of F below it, so A \ {i} must be the bottom of a diamond A \ {i} < {Bi, Ci} < Di with
Bi, Ci, Di ∈ F. At least one of Bi, Ci does not contain i (otherwise A ⊆ Bi, Ci would give the
diamond A < {Bi, Ci} < Di in F); call this set Pi ∈ F . Then Pi ∩ A = A \ {i} and Pi ⁄= A \ {i},
so |Pi| ≥ |A| and Pi ⁄= A. Since Pi ∩ A = A \ {i} uniquely identifies i, the |A| sets {Pi : i ∈ A}
are pairwise distinct and distinct from A itself, yielding |A| + 1 elements of F of size at least
|A|. The dual bound follows by complementation.
Lemma 3.5 (Extended Disjointness of G(B) and H(Y)). If F ⊆ 2[n] is interior diamond-
saturated with |F | ≤ n + 1, then G(B) ∩ H(Y) = ∅.
Proof. Suppose for contradiction that P ∈ G(B) ∩ H(Y). By definition of G(B) and H(Y),
there exist B ∈ B, Y ∈ Y, and M, D, R, Q ∈ F forming two diamonds B < {P, M } < D and
Q < {P, R} < Y . Since F is diamond-free, P ∩ M contains no element of F (else A ⊆ P ∩ M
for some A ∈ A would yield the diamond A < {P, M } < D in F); as B ⊆ P ∩ M , maximality
of B ∈ B forces B = P ∩ M ∈ B. Dually, P ∪ R is contained in no element of F, so minimality
of Y ∈ Y forces Y = P ∪ R ∈ Y (cf. [8, Proposition 20]). By immediate property (2) above
(cf. [8, Lemma 8]), for every i /∈ P ∩ M there exists Ai ∈ A ⊆ F with Ai ⊆ (P ∩ M ) ∪ {i} and
i ∈ Ai; choose one such Ai per i /∈ P ∩ M and let S1 := {Ai : i /∈ P ∩ M } (|S1| = n − |P ∩ M |).
Dually, for every j ∈ P ∪ R choose one Uj ∈ X ⊆ F with (P ∪ R) \ {j} ⊆ Uj and j /∈ Uj , and
let S2 := {Uj : j ∈ P ∪ R} (|S2| = |P ∪ R|).
Because |P ∩ M | ≤ |P | − 1 and |P ∪ R| ≥ |P | + 1, we have
|S1| + |S2| = n − |P ∩ M | + |P ∪ R| ≥ n + 2.
If |S1 ∩ S2| = 0, then |F | ≥ |S1 ∪ S2| ≥ n + 2, a contradiction. Otherwise let Z ∈ S1 ∩ S2. Since
every set in S1 has size at most |P ∩ M | + 1 and every set in S2 has size at least |P ∪ R| − 1,
|P | ≤ |P ∪ R| − 1 ≤ |Z| ≤ |P ∩ M | + 1 ≤ |P |,
forcing |Z| = |P |, P ∩ M = P \ {b} for some b ∈ P , and P ∪ R = P ∪ {a} for some a /∈ P .
Moreover, (P ∪ {a}) \ {j} ⊆ Z ⊆ (P \ {b}) ∪ {i} forces either (i, j) = (b, a) with Z = P , or
(i, j) = (a, b) with Z = (P \ {b}) ∪ {a}. Thus S1 ∩ S2 ⊆ {P, (P \ {b}) ∪ {a}} and |S1 ∩ S2| ∈ {1, 2}.
Now observe two dual exclusions:
1. If P ∈ S2, then D /∈ S1 ∪ S2: Because |D| > |P | = |P ∩ M | + 1, D /∈ S1. If D ∈ S2
corresponded to ℓ ∈ P ∪ {a}, then (P ∪ {a}) \ {ℓ} ⊆ D and ℓ /∈ D; since P ⊊ D, ℓ /∈ P ,
forcing ℓ = a, which contradicts P ∈ S2 already being the unique element of S2 chosen
for index a (as P ⁄= D).
10
```

---

## Page 11

```text
2. If P ∈ S1, then Q /∈ S1 ∪ S2: Because |Q| < |P | = |P ∪ R| − 1, Q /∈ S2. If Q ∈ S1
corresponded to ℓ /∈ P \ {b}, then Q ⊆ (P \ {b}) ∪ {ℓ} and ℓ ∈ Q; since Q ⊊ P , ℓ ∈ P ,
forcing ℓ = b, which contradicts P ∈ S1 already being the unique element of S1 chosen for
index b (as P ⁄= Q).
Consequently:
• If |S1 ∩ S2| = 1, then |S1 ∪ S2| ≥ n + 1, and at least one of P (if P /∈ S1 ∪ S2), D (if
P ∈ S2), or Q (if P ∈ S1) lies in F \ (S1 ∪ S2), giving |F | ≥ n + 2.
• If |S1 ∩ S2| = 2, then |S1 ∪ S2| ≥ n and P ∈ S1 ∩ S2, so both D and Q lie in F \ (S1 ∪ S2);
since |Q| < |P | < |D|, Q ⁄= D, giving |F | ≥ |S1 ∪ S2 ∪ {Q, D}| ≥ n + 2.
(The arithmetic closure is verified in Lean 4 by pillar_b_gh_counting_core.) In every case
|F | ≥ n + 2, a contradiction.
Proof of Theorem 1.1 (Pillar B: |F | ≥ n + 2 for interior F, n ≥ 3). Suppose for contradiction
that F ⊆ 2[n] (n ≥ 3) is interior diamond-saturated with |F | ≤ n+1. By Lemma 3.2, A∩X = ∅;
together with A ∩ H(Y) = X ∩ G(B) = ∅ and Lemma 3.5, the sets A ∪ G(B) and X ∪ H(Y) are
completely disjoint.
Case 1: W = W = ∅. If maxA∈A |A| ≥ minX∈X |X| + 1, pick A ∈ A and X ∈ X achieving
these extremes. By Lemma 3.4, the disjoint sets {F ∈ F : |F | ≥ |A|} and {F ∈ F : |F | ≤ |X|}
yield
|F | ≥ (|A| + 1) + (n − |X| + 1) = n + 2 + (|A| − |X|) ≥ n + 3,
contradiction. Otherwise minX∈X |X| ≥ maxA∈A |A|, and Proposition 3.1(a) immediately yields
|F | ≥ |A ∪ G(B)| + |X ∪ H(Y)|
≥
(
n + 1 − max
A∈A
|A|
)
+
(
n + 1 − max
X∈X
(n − |X|)
)
= n + 2 + min
X∈X
|X| − max
A∈A
|A| ≥ n + 2,
contradiction (verified in Lean 4 by pillar_b_case1_bound).
Case 2: W ⁄= ∅ or W ⁄= ∅. By complementation, assume W ⁄= ∅. Set F1 := {M ∈
G(B) : W ⊆ M }. Since W ⁄= ∅ is contained in every M ∈ F1 whereas every A ∈ A is
disjoint from W , we have F1 ∩ A = ∅, and Proposition 3.1(b) gives |F1| + |A| ≥ n + 1 − |W |.
By immediate property (3) above, fix an incomparable pair A ∈ A and X0 ∈ X , and by
Proposition 3.1(b) choose for each i ∈ W elements Xi, Xi ∪ {i} ∈ F with i /∈ Xi and A ⊆ Xi.
Let F2 := {Xi, Xi ∪ {i} : i ∈ W } ⊆ F , viewed as a graph with edges {Xi, Xi ∪ {i}} (i ∈ W ).
As in [8, Section 4], this graph is a forest with |W | edges and some number t ≥ 1 of connected
components, so |F2| = |W | + t. Moreover, |F2 ∩ A| ≤ 1 (only A itself can lie in F2 ∩ A), and
each connected component of F2 contains at most one vertex of F1 (since toggling elements of
W one by one cannot move from one superset of W to a distinct superset of W ).
Let chit ≤ t be the number of connected components of F2 that intersect F1. Then
|F1 ∪ F2 ∪ A| ≥ |F1| + |A| + (|W | + t) − chit − |F2 ∩ A| ≥ n + (t − chit).
• If chit < t, then |F1 ∪ F2 ∪ A| ≥ n + 1. Since X0 ∈ X is incomparable to A (so X0 /∈ F2),
X0 /∈ A, and X0 /∈ F1 ⊆ G(B), adding X0 gives |F | ≥ n + 2.
• If chit = t, then every connected component C of F2 contains a vertex MC ∈ F1 ⊆ G(B)
with W ⊆ MC . Because every edge in C toggles only an element of W , every vertex
Y ∈ C satisfies Y \ W = MC \ W , and therefore
Y = (Y \ W ) ∪ (Y ∩ W ) = (MC \ W ) ∪ (Y ∩ W ) ⊆ (MC \ W ) ∪ W = MC .
Since MC ∈ G(B) is a middle vertex of a diamond formed upon inserting some bottom
B0 ∈ B into F, MC is strictly contained in the top element X ′ ∈ F of that diamond,
11
```

---

## Page 12

```text
and thus no vertex Y ∈ F2 can be maximal in F. That is, X ∩ F2 = ∅. Combined with
X ∩ F1 = ∅ and X ∩ A = ∅, the entire maximal layer X is disjoint from F1 ∪ F2 ∪ A. By
Lemma 3.3, |X | ≥ 2, yielding
|F | ≥ |F1 ∪ F2 ∪ A| + |X | ≥ n + 2.
(The arithmetic closure is verified in Lean 4 by pillar_b_case2_bound.) This contradiction
proves |F | ≥ n + 2 for every interior diamond-saturated family on n ≥ 3, completing the proof
of Theorem 1.1.
4 Sharp Singleton-Branch Stability and Birkhoff Collapse
Proof of Theorem 1.3. Let F ⊆ 2[n] (n ≥ 3) be diamond-saturated with ∅ ∈ F , [n] /∈ F , and
F ⁄= {∅} ∪
([n]
1
)
. Let I1 := {i ∈ [n] : {i} ∈ F } (|I1| = r1 ≥ 2) be the singleton children of ∅ in
the out-tree F. Note r1 ≤ n − 1: if r1 = n, then F contains the bottom star {∅} ∪
([n]
1
)
, which
is already diamond-saturated, forcing F = {∅} ∪
([n]
1
)
.
For each a ∈ I1, let Ca := {F ∈ F : {a} ⊆ F } be the subtree rooted at {a}; the subtrees
{Ca : a ∈ I1} are pairwise vertex-disjoint. Fix any a ∈ I1 and any coordinate x ∈ [n] \ I1. We
claim that Ca contains a single-step cover edge (B, B ∪ {x}) with x /∈ B.
Indeed, consider S := {a, x} ∈ 2[n]. If S ∈ F , then ({a}, {a, x}) is the desired cover edge in
Ca. Suppose S /∈ F . What lies below S in F? Because x /∈ I1, {x} /∈ F , so the only elements
of F strictly below {a, x} are ∅ and {a} (a chain). Hence S cannot be the top of a diamond,
nor the bottom (since ∅ ∈ F ), so saturation forces S to be a middle element of a diamond with
some top D0 ∈ F; since {a} ⊊ S ⊊ D0, we have D0 ∈ Ca. Now, among all pairs (B, D) ∈ C2 a
with B ⊊ D, x /∈ B, and x ∈ D (nonempty since ({a}, D0) is one), choose one maximizing |B|,
and set T := B ∪ {x}. Clearly B ⊊ T ⊆ D. If T ∈ F, then (B, B ∪ {x}) lies in Ca. Otherwise
T /∈ F satisfies T ⊊ D, so by the Rooted Middle-Placement Lemma, saturation at T yields
B′, D′ ∈ F with T ⊊ D′, B′ ⊊ D′, and T ‖ B′. Since {a} ⊆ B ⊊ T ⊊ D′, we have D′ ∈ Ca; by
the Out-Tree Lemma, B and B′ are comparable, forcing {a} ⊆ B ⊊ B′ ⊊ D′ (so B′ ∈ Ca) with
x /∈ B′ (else T = B ∪ {x} ⊆ B′) and x ∈ D′, contradicting maximality of |B|.
By Lemma 2.3 (applied to 2[n]), the n − r1 single-step targets B ∪ {x} (x ∈ [n] \ I1) are
pairwise distinct vertices of Ca \ {{a}}, so |Ca| ≥ 1 + (n − r1) for every a ∈ I1. Summing over
the r1 disjoint subtrees Ca plus ∅ yields
|F | ≥ 1 +
∑
a∈I1
|Ca| ≥ 1 + r1(n − r1 + 1) ≥ 2n − 1,
where the last inequality is the identity r1(n − r1 + 1) − (2n − 2) = (r1 − 2)(n − 1 − r1) ≥ 0 for
2 ≤ r1 ≤ n − 1 (verified in Lean 4 by singleton_branch_quadratic_bound).
For sharpness across all n ≥ 3:
• Double-star Rn (r1 = n − 1, size 2n − 1): Every {i, n} (1 ≤ i ≤ n − 1) has only
∅ < {i} below it, so Rn is an out-tree (diamond-free). For S /∈ Rn: if S = {n}, then
∅ < {{1}, {n}} < {1, n}; if |S| ≥ 2 and n /∈ S, pick i ⁄= j ∈ S giving ∅ < {{i}, {j}} < S; if
|S| ≥ 3 and n ∈ S, pick i ⁄= j ∈ S \ {n} giving ∅ < {{i, n}, {j, n}} < S.
• Double-chain Cn (r1 = 2, size 2n − 1): Write Uk := {1, . . . , k} and Vk := {n} ∪ {2, . . . , k}
(1 ≤ k ≤ n − 1, with V1 = {n}). Every Uk contains 1 and lacks n, while every Vk contains
n and lacks 1, so Cn consists of ∅ below two mutually incomparable chains (diamond-free).
For S /∈ Cn: if 1, n ∈ S, then ∅ < {{1}, {n}} < S; if 1 ∈ S, n /∈ S, let k = max S ≥ 2
(so S ⊊ Uk since S ⁄= Uk) and pick the smallest j ∈ {2, . . . , k} \ S, giving the diamond
Uj−1 < {Uj , S} < Uk (as j /∈ S and k ∈ S \ Uj force S ‖ Uj ); if n ∈ S, 1 /∈ S, let
12
```

---

## Page 13

```text
Figure 3: Birkhoff sub-rank collapse in non-hypergrid distributive lattices. (a) Com-
parison between the hypergrid anchored lower bound rk(L) + 1 = k + 1 (Theorem 1.2(a)) and
the exact constant saturation number sat∗(O(Bk), D2) = 3 for the rank-k broom distributive
lattices (k = 3, . . . , 12, Theorem 1.4), together with small non-hypergrid distributive lattices
O(N ), O(D2) (sat∗ = 4 < 5). (b) Hasse diagram of O(B5) illustrating how every stem downset
forms an induced diamond beneath the 3-element top-anchored family {Ta, Tb, Tab}.
k = max(S \ {n}) ≥ 2 and pick the smallest j ∈ {2, . . . , k} \ S, symmetrically giving
Vj−1 < {Vj , S} < Vk; if 1, n /∈ S, then S ⁄= ∅ satisfies S ⊊ Un−1 and S ‖ {1}, giving
∅ < {S, {1}} < Un−1.
Proof of Theorem 1.4. Let k ≥ 3 and Lk = O(Bk). Every downset of the broom poset Bk is
either one of the k−1 chain downsets Dj := {c1, . . . , cj } (0 ≤ j ≤ k−2, with D0 = ∅) or one of the
three top downsets Ta, Tb, Tab; hence |Lk| = k + 2 and rk(Lk) = |Bk| = k. Because Lk contains
an induced diamond (e.g., ∅ < {Ta, Tb} < Tab) and adding a single element to any family of size
at most 2 yields at most 3 < 4 elements, we immediately have sat∗(Lk, D2) ≥ 3. Conversely,
F := {Ta, Tb, Tab} has height 2 (so it cannot contain a 3-chain x < y < z, hence is diamond-free),
contains the top element Tab, and for every missing element Dj ∈ Lk \ F (0 ≤ j ≤ k − 2) we
have Dj < {Ta, Tb} < Tab with Ta ‖ Tb, forming an induced diamond. Thus sat∗(Lk, D2) = 3.
(Formally verified for all k ≥ 3 in Lean 4 by broom_top3_diamond_saturated.)
5 Formal Verification in Lean 4.36.0 and Exhaustive Computa-
tional Census
5.1 Lean 4.36.0 Constructive Formalization
Core structural, hypergrid, counting, and infinite-collapse theorems are formalized in the stan-
dalone, Mathlib-free Lean 4.36.0 module DiamondRigidityCore.lean (828 lines, 35,995 bytes,
SHA-256 c3114bc9e5cf473e8b5d83d672faae1bbd66c435a47e2a09c4e11a474f299e62), which
compiles standalone with zero warnings under lean -DwarningAsError=true and zero external
dependencies. Exhaustive #print axioms auditing confirms that all 35/35 public theorems are
strictly constructive (16/35 zero-axiom, 19/35 depending only on [propext, Quot.sound]),
with zero Classical.choice and zero sorry. Formalized results include:
• not_incomp_below_of_bot_mem, not_incomp_of_bot_top_mem,
no_unique_maximal_below_missing (the core unique-maximum obstruction under-
lying Lemma 3.3), and rooted_missing_below_must_be_middle;
13
```

---

## Page 14

```text
Table 1: Exhaustive hypergrid extremal census from verify_diamond_rigidity.py.
The fourth column reports the exact boundary-anchored saturation number sat∗ anch(H, D2) =
R + 1 (Theorem 1.2(a)); for every row with a non-dashed fifth column, full exhaustive search
over all subsets of size ≤ R + 1 confirms unconditional sat∗(H, D2) = R + 1 as well, whereas
for [4] × [3] we have sat∗ ≤ 6 and for the three larger 3D grids unconditional sat∗ remains
open (Section 6, Problem 1). The sixth column reports the count of rooted non-chain, non-
star extremal families of size R + 1 omitting t − 1: obtained from the full exhaustive census
for [2]2 and [2]3 (anchored_nonstandard = 0) and from exhaustive enumeration of all single-
coordinate jump-step rooted out-trees (Lemmas 2.1–2.3) for the remaining eight grids.
Hypergrid H Dim n Rank R sat∗ anch Full Extremal (Ch/St/Non-std/Int) Rooted Non-Star Rigid?
[2]2 2 2 3 4 (2 / 2 / 0 / 0) 0 Yes
[3] × [2] 2 3 4 10 (3 / 2 / 4 / 1) 2 No
[4] × [2] 2 4 5 20 (4 / 2 / 10 / 4) 5 No
[3]2 2 4 5 43 (6 / 2 / 26 / 9) 13 No
[5] × [2] 2 5 6 35 (5 / 2 / 18 / 10) — No
[4] × [3] 2 5 6 — 39 No
[2]3 3 3 4 8 (6 / 2 / 0 / 0) 0 Yes
[3] × [2]2 3 4 5 14 (12 / 2 / 0 / 0) 0 Yes
[4] × [2]2 3 5 6 — 0 Yes
[3]2 × [2] 3 5 6 — 0 Yes
[3]3 3 6 7 — 0 Yes
Table 2: Exhaustive Boolean census (2[1]–2[4]) and Birkhoff distributive lattice col-
lapse. All numbers are reproduced deterministically by verify_diamond_rigidity.py to
data/verification_summary.json.
Boolean 2[n] sat∗ Ext (n! + 2) Rooted 2nd Int min Lattice O(P ) |L| rk +1 sat∗ all sat∗ anch
2[1] 2 1 (0 non-std) — — O(V2) 5 4 3 3
2[2] 3 4 (0 non-std) — — O(Λ2) 5 4 3 3
2[3] 4 8 (0 non-std) 5 (6 fam.) 6 (1 fam.) O(N ) 8 5 4 4
2[4] 5 26 (0 non-std) 7 (139 fam.) 8 (16 fam.) O(D2) 6 5 4 4
O(Bk ) (k = 3..12) k + 2 k + 1 3 3
• jump_step_from_crossing, jump_step_exists (full general-dimension, general-mixed-
hypergrid proof of Lemma 2.1), and jump_step_target_injective (full proof of
Lemma 2.3, establishing the injection behind Theorem 1.2(a));
• pillar_b_gh_counting_core, pillar_b_case1_bound, pillar_b_case2_bound, and
singleton_branch_quadratic_bound (exact arithmetic closure cores of Lemmas 3.5, The-
orem 1.1 Pillar B, and Theorem 1.3);
• broom_top3_diamond_saturated (full proof of the upper bound sat∗(O(Bk), D2) ≤ 3 in
Theorem 1.4 for all k ≥ 3);
• Five zero-axiom rfl-certified 2D non-rigidity witnesses:
y32_rooted_nonstar_saturated, i32_interior_extremal_saturated,
j32_jump_edge_extremal_saturated, t3_antidiag_extremal_saturated, and
i33_interior_extremal_saturated.
The higher-level case analyses of Theorem 1.2(b), the set-theoretic construction of S1, S2, F1, F2
in Theorem 1.1 Pillar B (building on [8]), and the general-n verification of Rn, Cn in Theorem 1.3
are proved in Sections 2–4 and cross-checked computationally in Python.
14
```

---

## Page 15

```text
5.2 Pure-Stdlib Zero-Float Computational Census
The deterministic pure-standard-library Python verifier verify_diamond_rigidity.py writes
all results in Tables 1–2 and Figures 1–3 to data/verification_summary.json, certifying: (i)
exhaustive Boolean censuses for n ∈ {1, 2, 3, 4} (exact extremal counts 1, 4, 8, 26, zero non-
standard extremal families, exact second-minimum rooted non-star sizes 5 and 7, and exact
minimum interior sizes 6 and 8); (ii) full exhaustive hypergrid censuses on 7 grids ([2]2, [3] ×
[2], [4] × [2], [3]2, [5] × [2], [2]3, [3] × [2]2) plus exhaustive rooted jump-step out-tree censuses on
8 grids up to [3]3; (iii) direct verification of Yt1,t2 , It1,t2 , and Tt across all 20 pairs 3 ≤ t1 ≤ 6,
2 ≤ t2 ≤ 6; (iv) direct verification of Rn and Cn for 3 ≤ n ≤ 7; (v) exhaustive Birkhoff collapse
on 5 small non-hypergrid lattices and exact sat∗(O(Bk), D2) = 3 for 3 ≤ k ≤ 12; and (vi) direct
verification of Lemmas 3.3–3.4 on all 16 minimum interior families of 2[4] and 40 interior families
of 2[5].
6 Discussion and Open Directions
Our results settle extremal uniqueness for the diamond in 2[n] and identify both the dimensional
threshold (n = 2 versus n ≥ 3) and the lattice-theoretic threshold (hypergrids versus general
Birkhoff lattices) governing diamond saturation. Three natural problems remain open:
1. Unanchored hypergrid saturation for n ≥ 3: Theorem 1.2(a)–(b) proves sat∗ anch(∏n i=1[ti], D2) =
R+1 with exact rigidity for n ≥ 3, and our exhaustive census on [3]×[2]2 confirms sat∗([3]×
[2]2, D2) = 5 with zero interior extremal families. Determining whether sat∗(∏n i=1[ti], D2) =
R + 1 unconditionally (including interior families) for all n ≥ 3 and ti ≥ 2 remains open;
note that extending Ivan and Jaffe’s Boolean interior argument to ti ≥ 3 must navigate
the loss of consecutive-level biregularity noted in [3].
2. Second-minimum rooted stability for r1 ∈ {0, 1}: Theorem 1.3 proves |F | ≥ 2n − 1
whenever a non-star rooted diamond-saturated family F ⊆ 2[n] has r1 ≥ 2 singletons, and
our exhaustive census of 2[4] shows |F | ≥ 7 = 2n − 1 across all r1 ∈ {0, 1, 2, 3} (with r1 = 0
contributing 3 families and r1 = 1 contributing 84). Resolving whether |F | ≥ 2n − 1 holds
unconditionally for r1 ∈ {0, 1} and all n ≥ 5, or whether r1 = 1 with large non-singleton
children admits families of size cn with c < 2, is an inviting stability question.
3. Linear interior lower bound in 2[n]: Theorem 1.1(ii) proves |F | ≥ n + 2 whenever
∅, [n] /∈ F (n ≥ 3), while the second half of Ivan and Jaffe’s conjecture [8] asks for
|F | ≥ 2n − c (matching our exhaustive minima 6 = 2(3) in 2[3] and 8 = 2(4) in 2[4]).
AI Assistance and Reproducibility Disclosure
This research, including proof discovery, Lean 4.36.0 formalization, zero-float Python verifi-
cation, and manuscript preparation, was developed using Google Antigravity autonomous re-
search tooling under the direction of Lluis Eriksson. All mathematical claims are backed by
complete human-readable proofs, standalone Lean 4.36.0 kernel verification, and deterministic
pure-standard-library Python scripts archived with the AIRR record.
References
[1] Paul Bastide, Carla Groenland, Maria-Romina Ivan, and Tom Johnston. A polynomial
upper bound for poset saturation. European Journal of Combinatorics, 129:103970, 2025.
doi:10.1016/j.ejc.2024.103970.
15
```

---

## Page 16

```text
[2] Garrett Birkhoff. Rings of sets. Duke Mathematical Journal, 3(3):443–454, 1937.
doi:10.1215/S0012-7094-37-00334-X.
[3] R. Altar Çiçeksiz, Victor Falgas-Ravry, Sabrina Lato, and Maryam Sharifzadeh. Induced
poset saturation in the hypergrid. arXiv preprint arXiv:2604.12641 [math.CO], 2026.
[4] Michael Ferrara, Bill Kay, Lucas Kramer, Ryan R. Martin, Benjamin Reiniger, Heather C.
Smith, and Eric Sullivan. The saturation number of induced subposets of the Boolean lattice.
Discrete Mathematics, 340(10):2479–2487, 2017. arXiv:1701.03010.
[5] Andrea Freschi, Simón Piga, Maryam Sharifzadeh, and Andrew Treglown. The induced
saturation problem for posets. Combinatorial Theory, 3(3):Paper No. 9, 15 pp., 2023.
arXiv:2207.03974.
[6] Dániel Gerbner, Balázs Keszegh, Nathan Lemons, Cory Palmer, Dömötör Pálvölgyi, and
Balázs Patkós. Saturating Sperner families. Graphs and Combinatorics, 29(5):1355–1364,
2013. doi:10.1007/s00373-012-1195-6.
[7] Maria-Romina Ivan and Sean Jaffe. The saturation number for the diamond is linear. arXiv
preprint arXiv:2507.05122 [math.CO], 2025.
[8] Maria-Romina Ivan and Sean Jaffe. The exact saturation number for the diamond. arXiv
preprint arXiv:2604.06521 [math.CO], 2026.
[9] Balázs Keszegh, Nathan Lemons, Ryan R. Martin, Dömötör Pálvölgyi, and Balázs Patkós.
Induced and non-induced poset saturation problems. Journal of Combinatorial Theory,
Series A, 184:105497, 2021. arXiv:2003.04282.
16
```
