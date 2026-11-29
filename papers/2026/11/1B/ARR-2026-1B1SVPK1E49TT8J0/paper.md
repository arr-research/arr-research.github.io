# Sharp Nested-Pair Balance Laws, Single-Separator Bijections, and Unconditional 1/3-2/3 Resolution for Bounded-Magnitude and Sparse-Middle Height-3 Interval Orders

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-1B1SVPK1E49TT8J0 v1 [Mathematics] 29 Nov 2026
Sharp Nested-Pair Balance Laws, Single-Separator
Bijections, and Unconditional 1/3–2/3 Resolution for
Bounded-Magnitude and Sparse-Middle Height-3
Interval Orders
Lluis Eriksson∗
November 29, 2026
Abstract
Kislitsyn’s 1/3–2/3 conjecture (1968) asserts that every finite non-chain poset P contains
an incomparable pair (x, y) satisfying 1/3 ≤ P(x ≺ y) ≤ 2/3 in a uniformly random linear
extension. While Brightwell (1989) resolved the conjecture for semiorders (unit interval orders,
excluding both 2 + 2 and 3 + 1), general interval orders (2 + 2-free posets, allowing arbitrarily
nested intervals) and general height-3 posets remain open. We develop an algebraic and
bijective framework for linear-extension balance in interval orders with four main results. First,
by Fishburn’s representation theorem every incomparable pair in an interval order is either a
dominance pair (D(x) ⊆ D(y), U (y) ⊆ U (x)) or a nested pair (D(x) ⊆ D(y), U (x) ⊆ U (y));
adjacent-swap injections establish unconditional tail monotonicity N−1 ≥ N−2 ≥ · · · (plus
N−k ≤ Nk) for dominance pairs and double monotonicity on both tails (N1 = N−1 ≥ N2 ≥ · · ·
and N−1 ≥ N−2 ≥ · · · ) for nested pairs, alongside universal gap inclusion-exclusion N2 ≤ N1 +
N3. Second, combining a three-line universal log-concave second-moment inequality a1S ≤ P 2
with a zero-loss quadratic left-packing identity P (P + a1) ≤ 2a1S, we prove that every nested
pair in any finite poset with average-height gap δ = |h(y)−h(x)| satisfies the sharp balance laws
min(P(x ≺ y), P(y ≺ x)) ≥ 2/7 ≈ 0.2857 whenever δ ≤ 1 (strictly surpassing the Brightwell–
Felsner–Trotter constant (5 −
√
5)/10 ≈ 0.2764) and min(P(x ≺ y), P(y ≺ x)) ≥ 1/3 whenever
δ ≤ 2/3 (proved via the single global factor 6P−(P− − a1) ≥ 0). Third, we prove a general
bijective k-separator theorem ( 1 k+2 ≤ P(y ≺ x) ≤ 1 2 whenever D(x) = D(y), U (x) = U (y) ⊔ W
with |W | = k, and U (w) ⊆ U (y) for all w ∈ W ) and combine its k = 1 case with a Helly 3-layer
decomposition to settle the 1/3–2/3 conjecture unconditionally for all sparse-middle height-3
interval orders of magnitude m ≥ 4|L2| + 4 (arbitrary size and width), as well as all single-
pivot (|L2| = 1) height-3 interval orders of arbitrary magnitude m ≥ 1, cardinality n ≥ 3, and
width w ≥ 2. Fourth, via twin reduction and linear-sum decomposition paired with exact zero-
float certification across all 3,476 twin-free non-chain skeletons of magnitude m ≤ 5, we resolve
the 1/3–2/3 conjecture unconditionally for every interval order of magnitude m ≤ 5 (arbitrary
n, w), characterize equality δ(P ) = 1/3 completely, establish the strict irreducible floor δ(P ) ≥
14/39 for m ∈ {3, 4, 5}, and prove the exact staircase semiorder recurrence e(Sm) = 3e(Sm−1)+
2e(Sm−2) with near-boundary pair balance (e(Sm−1) + e(Sm−2))/e(Sm) → (7 −
√
17)/8 ≈
0.3596 (giving lim inf m→∞ δ(Sm) ≥ (7 −
√
17)/8, verified equal to δ(Sm) for 2 ≤ m ≤ 8). All
core algebraic, second-moment, left-packing, nested-pair, k-separator, and Helly pigeonhole
theorems are formally verified in a standalone Mathlib-free Lean 4.36.0 kernel (38 declarations,
677 lines, 0 sorry, constructive axioms propext and Quot.sound only across all 28 public
theorems), accompanied by a zero-float integer verifier (0 failures).
∗AIRR.SCIENCE Autonomous Research Laboratory (editor@airr.science). License: CC-BY-4.0
(manuscript) and MIT (companion Lean 4.36.0 and Python verification code). Research and verification executed
with Google Antigravity assistance under AIRR-FOUNDER-1.0 integrity standards.
1
```

---

## Page 2

```text
1 Introduction
Let P = (X, ≺) be a finite partially ordered set (poset) of cardinality n = |X|, and let L(P )
denote the set of all linear extensions of P , with e(P ) := |L(P )|. For any two elements x, y ∈ X,
define the comparison probability
PP (x ≺ y) := #{π ∈ L(P ) : π(x) < π(y)} e(P ) ,
and define the balance constant of P (when P is not a chain) by
δ(P ) := max
x,y∈X
x∥y
min
(
PP (x ≺ y), PP (y ≺ x)
)
.
Formulated independently by Kislitsyn [7], Fredman, and Linial [8], the celebrated 1/3–2/3 Con-
jecture asserts that δ(P ) ≥ 1/3 for every finite poset P that is not a chain (with equality attained
by the three-element poset 1 + 2).
Despite nearly six decades of work (surveyed in Brightwell [3]), the conjecture remains open in
full generality. For general finite posets, Kahn and Saks [6] established δ(P ) ≥ 3/11 ≈ 0.2727 via
Stanley’s Aleksandrov–Fenchel log-concavity theorem [10], and Brightwell, Felsner, and Trotter [4]
improved the universal lower bound to (5 −
√
5)/10 ≈ 0.2764. Complete resolutions of the 1/3
threshold have been achieved for several structured classes, notably width-2 posets [8], semiorders
(unit interval orders, avoiding both 2 + 2 and 3 + 1) [2], height-2 posets [11], N -free posets [12],
and selected lattices and Young-diagram posets [9].
Two natural and closely linked frontiers immediately beyond these solved classes remain open:
general interval orders (posets avoiding 2 + 2 while permitting arbitrarily nested intervals 3 + 1,
enumerated by the Fishburn numbers [1]) and height-3 posets (for which the height-2 theorem
of [11] does not extend). By Fishburn’s theorem [5], a finite poset P is an interval order if and
only if it admits a representation x ↦→ [l(x), r(x)] ⊂ {1, . . . , m} with x ≺ y ⇐⇒ r(x) < l(y);
the minimal integer m = mag(P ) for which such a representation exists is the magnitude of P ,
and every unlabeled interval order has a unique canonical representation on {1, . . . , m} in which
every integer 1, . . . , m occurs as at least one left endpoint and at least one right endpoint.
1.1 Main Contributions
This paper establishes four interconnected results for interval orders and general posets:
1. Interval-order pair dichotomy, adjacent-swap double monotonicity, and gap
inclusion-exclusion (Theorem 2.1). Every incomparable pair x ‖ y in an interval
order is either a dominance pair (D(x) ⊆ D(y), U (y) ⊆ U (x)) or a nested pair (D(x) ⊆
D(y), U (x) ⊆ U (y)). Adjacent-swap injections prove N−1 ≥ N−2 ≥ · · · and N−k ≤ Nk for
dominance pairs, double monotonicity (N1 = N−1 ≥ N2 ≥ · · · and N−1 ≥ N−2 ≥ · · · ) for
nested pairs, and N2 ≤ N1 + N3 universally in every finite poset.
2. Universal log-concave second-moment inequality, zero-loss left-packing, and
sharp nested-pair balance laws (Theorem 2.2). For any finitely supported nonnega-
tive log-concave sequence (a1, a2, . . . ) with no internal zeros, we give a three-line proof of
a1S ≤ P 2 (P = ∑ ak, S = ∑ kak) and combine it with the zero-loss quadratic left-packing
identity P (P + a1) ≤ 2a1S for bounded sequences (0 ≤ bk ≤ a1). Consequently, every
nested pair (x, y) in any finite poset with average-height gap δ = |h(y) − h(x)| satisfies the
sharp bounds min(P(x ≺ y), P(y ≺ x)) ≥ 1/3 for δ ≤ 2/3 and ≥ 2/7 ≈ 0.2857 for δ ≤ 1
(strictly exceeding (5 −
√
5)/10 ≈ 0.2764).
3. Bijective k-separator theorem and unconditional height-3 interval-order resolu-
tion (Theorems 3.1 and 3.3). Whenever D(x) = D(y), U (x) = U (y) ⊔ W (|W | = k ≥ 1),
2
```

---

## Page 3

```text
and U (w) ⊆ U (y) for all w ∈ W (which automatically forces W to be an antichain), we
prove 1 k+2 ≤ P(y ≺ x) ≤ 1 2 by explicit swap bijections. Coupling the k = 1 theorem with
a Helly 3-layer decomposition of height-3 interval orders (P = L1 ⊔ L2 ⊔ L3, where L2 is
an antichain sharing a common point t∗) settles the 1/3–2/3 conjecture analytically for all
height-3 interval orders with magnitude m ≥ 4|L2| + 4 (arbitrary size n and width w) and,
combined with exact residual certification at m ∈ {6, 7}, unconditionally for all single-pivot
(|L2| = 1) height-3 interval orders of arbitrary m ≥ 1, n ≥ 3, w ≥ 2.
4. Unconditional magnitude m ≤ 5 resolution, strict 14/39 gap, and exact staircase
semiorder recurrence (Theorem 4.1 and Proposition 4.2). Using twin reduction
(δ = 1/2) and linear-sum decomposition, exact zero-float certification of all 3,476 twin-
free non-chain skeletons of magnitude m ≤ 5 proves δ(P ) ≥ 1/3 unconditionally for every
interval order of magnitude m ≤ 5 (arbitrary n, w), characterizes equality δ(P ) = 1/3
completely (all non-trivial irreducible summands isomorphic to 1 + 2), proves the strict
irreducible floor δ(P ) ≥ 14/39 for m ∈ {3, 4, 5}, and identifies the staircase semiorder Sm
as the unique minimizer at each m ∈ {2, 3, 4, 5}, with exact recurrence e(Sm) = 3e(Sm−1) +
2e(Sm−2) and near-boundary pair balance converging to (7 −
√
17)/8 ≈ 0.3596 (yielding
lim inf m→∞ δ(Sm) ≥ (7 −
√
17)/8, verified equal to δ(Sm) for all 2 ≤ m ≤ 8).
2 Pair Dichotomy, Double Monotonicity, and Sharp Nested-Pair
Balance Laws
For any element x in a finite poset P = (X, ≺), let D(x) := {z ∈ X : z ≺ x} and U (x) := {z ∈
X : x ≺ z} denote its strict down-set and strict up-set. For any incomparable pair x ‖ y and any
nonzero integer k ∈ Z \ {0}, define the gap-distribution count
Nk(x, y) := #
{
π ∈ L(P ) : π(y) − π(x) = k
}
,
where π : X → {1, . . . , n} is the rank bijection of π ∈ L(P ). Write h(x) := Eπ∼Unif(L(P ))[π(x)]
for the average height of x, so that
P+(x, y) :=
∑
k≥1
Nk(x, y), P−(x, y) :=
∑
k≥1
N−k(x, y), h(y) − h(x) =
∑
k≥1 kNk − ∑ k≥1 kN−k
P+ + P−
.
Theorem 2.1 (Interval-Order Pair Dichotomy, Adjacent-Swap Monotonicity, and Gap Inclu-
sion-Exclusion). Let P = (X, ≺) be a finite poset and let x ‖ y be an incomparable pair.
(a) Dominance pair: If D(x) ⊆ D(y) and U (y) ⊆ U (x), then N−1(x, y) = N1(x, y),
N−1(x, y) ≥ N−2(x, y) ≥ N−3(x, y) ≥ · · · ≥ 0,
and N−k(x, y) ≤ Nk(x, y) for every k ≥ 1 (hence P(x ≺ y) ≥ 1/2).
(b) Nested pair: If D(x) ⊆ D(y) and U (x) ⊆ U (y), then N1(x, y) = N−1(x, y) and both tails
are monotone non-increasing:
N1(x, y) ≥ N2(x, y) ≥ N3(x, y) ≥ · · · ≥ 0, N−1(x, y) ≥ N−2(x, y) ≥ N−3(x, y) ≥ · · · ≥ 0.
(c) Universal gap inclusion-exclusion: In every finite poset P and for every incomparable
pair x ‖ y,
N2(x, y) ≤ N1(x, y) + N3(x, y) and N−2(x, y) ≤ N−1(x, y) + N−3(x, y).
(d) Interval-order dichotomy: A finite poset P is an interval order (2 + 2-free) if and only
if every incomparable pair x ‖ y is (up to swapping x and y) either a dominance pair or a
nested pair.
3
```

---

## Page 4

```text
Proof. In all cases, swapping adjacent x and y gives a bijection between {π : π(y) − π(x) = 1}
and {π : π(x) − π(y) = 1}, proving N1(x, y) = N−1(x, y).
For (a), suppose D(x) ⊆ D(y) and U (y) ⊆ U (x). Take any π ∈ L(P ) with π(x)−π(y) = k ≥ 2,
and let z be the element immediately preceding x in π (so y ≺π z ≺π x). Since y ≺π z, we have
z /∈ D(y); since D(x) ⊆ D(y), this forces z /∈ D(x), i.e., z ⁄≺ x (left_swap_safe). Swapping z
and x therefore produces a valid linear extension π′ ∈ L(P ) with π′(x) − π′(y) = k − 1. The map
π ↦→ π′ is injective (its inverse swaps x with its immediate right neighbor), proving N−k ≤ N−(k−1)
for all k ≥ 2. Furthermore, in any π with π(x) − π(y) = k ≥ 1, every element z strictly between
y and x satisfies z /∈ D(y) ⊇ D(x) and z /∈ U (x) ⊇ U (y), so swapping x and y in place yields a
valid linear extension with π′(y) − π′(x) = k; injectivity gives N−k ≤ Nk.
For (b), suppose D(x) ⊆ D(y) and U (x) ⊆ U (y). The exact left-swap argument of (a) uses
only D(x) ⊆ D(y) and therefore yields N−1 ≥ N−2 ≥ · · · . Symmetrically, take any π ∈ L(P )
with π(y) − π(x) = k ≥ 2, and let z be the element immediately following x in π (x ≺π z ≺π y).
Since z ≺π y, we have z /∈ U (y) ⊇ U (x), so x ⁄≺ z (right_swap_safe). Swapping x and z
produces a valid linear extension π′ with π′(y) − π′(x) = k − 1, injectively (inverted by swapping
x with its immediate left neighbor), proving Nk ≤ Nk−1 for all k ≥ 2.
For (c), let F (r) := {π ∈ L(P ) : π(y) − π(x) = r}. Define A ⊆ F (1) as the set of extensions
π = (. . . , b, x, y, . . . ) in F (1) where b ⁄≺ x (so swapping b and x yields (. . . , x, b, y, . . . ) ∈ F (2)),
and B ⊆ F (1) as the set of extensions π = (. . . , x, y, a, . . . ) in F (1) where y ⁄≺ a (so swapping
y and a yields (. . . , x, a, y, . . . ) ∈ F (2)). For any τ = (. . . , x, z, y, . . . ) ∈ F (2), transitivity of
≺ and x ⁄≺ y prevent x ≺ z and z ≺ y from holding simultaneously (gap2_not_both). If
x ⁄≺ z, swapping x and z lands injectively in A; otherwise z ⁄≺ y, and swapping z and y lands
injectively in B. Hence N2 ≤ |A| + |B| = |A ∪ B| + |A ∩ B| ≤ N1 + |A ∩ B|. Finally, for any
π = (. . . , b, x, y, a, . . . ) ∈ A ∩ B, we have b ⁄≺ x, y ⁄≺ a, a ⁄≺ b (since b ≺π a), x ⁄≺ b (since b ≺π x),
a ⁄≺ y (since y ≺π a), and y ⁄≺ x, so moving x left past b and y right past a produces the valid
linear extension (. . . , x, b, a, y, . . . ) ∈ F (3) injectively (inverted by swapping x right past b and y
left past a). Thus |A ∩ B| ≤ N3, giving N2 ≤ N1 + N3 (gap_inclusion_exclusion); swapping
x and y proves N−2 ≤ N−1 + N−3.
For (d), by Fishburn’s theorem [5], P is an interval order if and only if it admits an interval
representation x ↦→ [l(x), r(x)] with x ≺ y ⇐⇒ r(x) < l(y), equivalently if and only if both
{D(x)} and {U (x)} are totally ordered by inclusion; since comparable pairs x ≺ y automatically
satisfy D(x) ⊆ D(y) and U (y) ⊆ U (x), this holds if and only if every incomparable pair is either
a dominance pair or a nested pair (interval_pair_dichotomy).
We now convert double monotonicity and Stanley’s log-concavity into sharp universal balance
constants for every nested pair in any finite poset.
Theorem 2.2 (Universal Log-Concave Second-Moment Inequality, Zero-Loss Left-Packing, and
Sharp Nested-Pair Balance Laws). Let (a1, a2, . . . , aN ) be a finite sequence of nonnegative integers
with a1 > 0, partial sum P := ∑N k=1 ak, and first moment S := ∑N k=1 kak.
(a) Log-concave second-moment inequality: If (a1, . . . , aN ) is log-concave (a2 k ≥ ak−1ak+1)
with no internal zeros, then
a1S ≤ P 2, (1)
with asymptotic equality on geometric sequences ak = a1rk−1.
(b) Zero-loss quadratic left-packing bound: If ak ≤ a1 for all 1 ≤ k ≤ N , then for every
integer m ≥ 0,
2mP ≤ 2S + m(m − 1)a1, (2)
and setting m := ⌊P/a1⌋ + 1 yields the zero-loss quadratic inequality
P (P + a1) ≤ 2a1S. (3)
4
```

---

## Page 5

```text
(c) Sharp nested-pair balance laws: Let x ‖ y be any nested pair (D(x) ⊆ D(y) and
U (x) ⊆ U (y)) in any finite poset P , with average-height gap δ := |h(y) − h(x)|. Then:
δ ≤ 2 3 =⇒ min ( P(x ≺ y), P(y ≺ x) ) ≥ 1 3 , (4)
δ ≤ 1 =⇒ min
(
P(x ≺ y), P(y ≺ x)
)
≥ 2 7 ≈ 0.285714. (5)
Both bounds are sharp under the log-concavity and double-monotonicity constraints (attained
at (N−1 = 1; N1 = 1, N2 = 1) for (4), realized by 1 + 2, and at (N−1 = 1; N1 = 1, N2 =
1, N3 = 1/2) for (5)).
Proof. For (a), let L ≤ N be the largest index with aL > 0; since (ak) has no internal zeros,
a1, . . . , aL > 0. By log-concavity, the ratios ak+1/ak are non-increasing on 1 ≤ k ≤ L − 1, so for
all i, j ≥ 1 with i + j − 1 ≤ L we have a1ai+j−1 ≤ aiaj (outer_dom_of_lc). Summing over the
m index pairs (i, j) ∈ {1, . . . , m}2 with i + j = m + 1 yields ma1am ≤ ∑ i+j=m+1 aiaj . Summing
over 1 ≤ m ≤ L gives
a1S =
L∑
m=1
ma1am ≤
L∑
m=1
∑
i+j=m+1
aiaj ≤
L∑
i=1
L∑
j=1
aiaj = P 2,
formalized over arbitrary finite prefixes in Lean 4.36.0 as log_concave_second_moment.
For (b), because ak ≤ a1 for all k, every term k ≤ m satisfies (m − k)(a1 − ak) ≥ 0 and every
term k > m satisfies (k − m)ak ≥ 0, whence
S − mP + m(m − 1) 2 a1 =
min(N,m)∑
k=1
(m − k)(a1 − ak) +
N∑
k=m+1
(k − m)ak +
m∑
k=N +1
(m − k)a1 ≥ 0,
proving (2) (left_packing_tangent). Choosing m := ⌊P/a1⌋ + 1 puts u := ma1 − P ≥ 0 and
v := P + a1 − ma1 ≥ 0; the exact algebraic identity (left_packing_uv_identity)
2ma1P − m(m − 1)a2 1 − P (P + a1) = (ma1 − P )(P + a1 − ma1) = uv ≥ 0
combines with (2) multiplied by a1 to yield P (P + a1) ≤ 2a1S (left_packing_quadratic).
For (c), without loss of generality assume P− ≤ P+ (otherwise swap x and y, which leaves
|h(y) − h(x)| unchanged and preserves the symmetry of the nested-pair tail hypotheses; indeed,
by Theorem 2.1(b) both tails are monotone non-increasing, and by Kahn–Saks [6] via Stanley’s
Aleksandrov–Fenchel inequality [10] both tails (Nk)k≥1 and (N−k)k≥1 are log-concave with no
internal zeros). Let a1 := N1 = N−1 > 0, P+ := ∑ k≥1 Nk, P− := ∑ k≥1 N−k ≥ a1, S+ :=∑
k≥1 kNk, and S− := ∑ k≥1 kN−k. Note that S+ −S− ≤ |S+ −S−| = δ(P+ +P−) unconditionally.
By (a) and (b), a1S− ≤ P 2 −, P+(P+ + a1) ≤ 2a1S+, and (setting m = 3 in (2)) 6P+ ≤ 2S+ + 6a1.
• Proof of (4) (δ ≤ 2/3, zero case splits): Assume for contradiction that P+ > 2P−. The
hypothesis 3(S+ − S−) ≤ 2(P+ + P−) multiplied by 2a1 gives 3P+(P+ + a1) ≤ 6a1S+ ≤
6a1S− + 4a1(P+ + P−) ≤ 6P 2 − + 4a1P+ + 4a1P−, i.e., 3P 2 + − a1P+ ≤ 6P 2 − + 4a1P−. Since
P+ > 2P− ≥ 2a1, strict monotonicity gives (3P 2 + − a1P+) − (12P 2 − − 2a1P−) = (P+ −
2P−)(3P+ + 6P− − a1) > 0, forcing 12P 2 − − 2a1P− < 6P 2 − + 4a1P−, i.e., 6P−(P− − a1) < 0,
contradicting P− ≥ a1 > 0 (nested_balance_one_third).
• Proof of (5) (δ ≤ 1): Assume for contradiction that 2P+ > 5P− (equivalently P−/(P+ +
P−) < 2/7). If P− ≤ 2a1, combining the m = 3 tangent 2S+ ≥ 6P+ −6a1 with 2(S+ −S−) ≤
2(P+ + P−) yields 4P+ − 6a1 ≤ 2S− + 2P−. Multiplying by a1 and substituting a1S− ≤ P 2 −
and 4P+ > 10P− gives 10a1P− − 6a2 1 < 2P 2 − + 2a1P−, i.e., 2(P− − a1)(P− − 3a1) > 0,
contradicting a1 ≤ P− ≤ 2a1. If instead P− > 2a1, combining 4P+(P+ + a1) ≤ 8a1S+ ≤
8P 2 − + 8a1(P+ + P−) gives 4P 2 + − 4a1P+ ≤ 8P 2 − + 8a1P−. Since 2P+ > 5P− > 10a1, we
obtain (2P+)2 −2a1(2P+) > 25P 2 − −10a1P−, forcing 17P 2 − −18a1P− = P−(17P− −18a1) < 0,
contradicting P− > 2a1 (nested_balance_two_sevenths).
5
```

---

## Page 6

```text
Figure 1: Sharp nested-pair balance lower envelope βnest(δ) (Theorem 2.2) plotted against all
9,140 Type-II nested pairs occurring across all 1,307 unlabeled Fishburn interval orders of size
n ≤ 7, highlighting the exact vertices (2/3, 1/3) and (1, 2/7) strictly above the Brightwell–
Felsner–Trotter bound (5 −
√
5)/10 ≈ 0.2764.
Remark 2.3 (Significance of the 2/7 Nested-Pair Barrier). In Kahn–Saks [6], every non-chain
poset contains an incomparable pair with |h(y) − h(x)| < 1; for arbitrary posets, exponential
growth N2 > N1 limits the balance of such a pair to 3/11 ≈ 0.2727 (and 0.2764 with cross-product
bounds [4]). Theorem 2.2(c) shows that whenever such a pair is nested, double monotonicity alone
immediately pushes the balance constant to 2/7 ≈ 0.2857 (and to 1/3 whenever |h(y) − h(x)| ≤
2/3).
3 Bijective k-Separator Theorem and Height-3 Interval Orders
We next establish an elementary bijective balance theorem valid in every finite poset, and apply
it to resolve the 1/3–2/3 conjecture for infinite-magnitude families of height-3 interval orders.
Theorem 3.1 (Universal Bijective k-Separator Theorem). Let P = (X, ≺) be any finite poset
and let x, y ∈ X be an incomparable pair such that
D(x) = D(y), U (x) = U (y) ⊔ W (|W | = k ≥ 1), and U (w) ⊆ U (y) (∀w ∈ W ),
(note that disjointness W ∩ U (y) = ∅ and U (w) ⊆ U (y) automatically imply that W is an
antichain). Then
1
k + 2 ≤ PP (y ≺ x) ≤ 1 2 . (6)
In particular, when k = 1 (a single separator w with U (w) ⊆ U (y), or dually U (x) = U (y),
D(y) = D(x) ⊔ {w}, D(w) ⊆ D(x)), the pair (x, y) is unconditionally 1/3-balanced: 1 3 ≤ PP (y ≺
x) ≤ 1 2 .
Proof. Partition L(P ) into three disjoint subsets:
E0 := {π ∈ L(P ) : y ≺π x} (automatically y ≺π x ≺π w for all w ∈ W ),
E1 := {π ∈ L(P ) : x ≺π y and y ≺π w for all w ∈ W },
E2 := {π ∈ L(P ) : x ≺π y and ∃ w ∈ W with w ≺π y}.
6
```

---

## Page 7

```text
Step 1 (|E0| = |E1|): For any π ∈ E0 (y ≺π x), every element z strictly between y and x satisfies
y ≺π z =⇒ z /∈ D(y) = D(x) (so z ⁄≺ x) and z ≺π x =⇒ z /∈ U (x) = U (y) ⊔ W ⊇ U (y) (so
y ⁄≺ z and z /∈ W ). Thus swapping x and y in place yields a valid linear extension π′ with x ≺π′ y;
moreover, since x ≺ w for all w ∈ W , every w ∈ W appears strictly after x’s slot in π, hence
strictly after y’s new slot in π′, so π′ ∈ E1. Conversely, for any π′ ∈ E1 (x ≺π′ y and y ≺π′ w for
all w ∈ W ), every element z strictly between x and y satisfies x ≺π′ z =⇒ z /∈ D(x) = D(y) (so
z ⁄≺ y), z ≺π′ y =⇒ z /∈ U (y), and z ≺π′ y ≺π′ W =⇒ z /∈ W , whence z /∈ U (y) ⊔ W = U (x)
(so x ⁄≺ z). Swapping x and y back therefore yields a valid linear extension in E0, establishing a
bijection E0 ↔ E1 and |E0| = |E1|.
Step 2 (|E2| ≤ k|E1|): For any π ∈ E2, let w∗ ∈ W be the first element of W appearing
in π (so x ≺π w∗ ≺π y, and every other w ∈ W \ {w∗} appears strictly after w∗ in π). Define
Φ(π) := (πw∗↔y, w∗), where πw∗↔y swaps w∗ and y in place. We verify that π′ := πw∗↔y ∈ E1:
• Every element z strictly between w∗ and y in π satisfies z ≺π y =⇒ z /∈ U (y) ⊇ U (w∗) (so
w∗ ⁄≺ z), and x ≺π w∗ ≺π z =⇒ z /∈ D(x) = D(y) (so z ⁄≺ y).
• We have y ⁄≺ w∗ (since w∗ ≺π y) and w∗ ⁄≺ y (since w∗ /∈ D(y) = D(x), whereas x ≺ w∗).
• Therefore π′ is a valid linear extension of P . Moreover, x ≺π′ y (since x ≺π w∗), y ≺π′ w∗
(since w∗ ≺π y), and for every w ∈ W \ {w∗}, w∗ ≺π w implies that w lies strictly after y’s
new slot in π′; hence π′ ∈ E1.
Given (π′, w∗) = Φ(π), swapping y and w∗ back in π′ uniquely recovers π, so Φ : E2 → E1 × W
is injective. Thus |E2| ≤ |W | · |E1| = k|E1|. Combining |E0| = |E1| and |E2| ≤ k|E1| yields
1
k+2 ≤ |E0| |E0|+|E1|+|E2| ≤ 1 2 (k_separator_balance, single_separator_one_third).
Remark 3.2 (Isolated-Element Reduction and Three-Line Proof for All Height-2 Interval Orders).
If a finite poset P = P0 ⊔{z} contains an isolated element z (incomparable to all of P0, represented
by [1, m] in a canonical interval order), then every linear extension of P arises by inserting z into
any of the |P0| + 1 slots of a linear extension of P0; consequently PP (x ≺ y) = PP0 (x ≺ y) for all
x, y ∈ P0, giving δ(P ) ≥ δ(P0) whenever P0 is not a chain, while if P0 is an n0-chain (n0 ≥ 2) then
P ∼= 1 + Cn0 has balance ⌊(n0 + 1)/2⌋/(n0 + 1) ≥ 1/3 (with equality at n0 = 2, i.e., 1 + 2). Thus
it suﬀices to consider twin-free canonical interval orders without [1, m]. For any such height-2
interval order of magnitude m ≥ 3 (at m = 2, omitting [1, 2] leaves only the 2-chain {[1, 1], [2, 2]}),
every minimal interval has the form [1, r] (1 ≤ r ≤ m−1) and every maximal non-minimal interval
has the form [l, m] (2 ≤ l ≤ m), with every integer in {1, . . . , m − 1} occurring in L1 and every
integer in {2, . . . , m} occurring in L3. For every 1 ≤ r ≤ m−2, U ([1, r])\U ([1, r+1]) = {[r+1, m]}
is a single maximal element (U ([r + 1, m]) = ∅), so Theorem 3.1 (k = 1) immediately yields
P([1, r + 1] ≺ [1, r]) ∈ [1/3, 1/2].
We now apply Theorem 3.1 to height-3 interval orders of arbitrary size, width, and magnitude.
Theorem 3.3 (Helly 3-Layer Decomposition and Unconditional Height-3 Interval-Order Resolu-
tion). Let P be a finite twin-free interval order of height 3 in Fishburn canonical representation
on {1, . . . , m}, partitioned into minimal elements L1 = {[1, r] : r ∈ R1}, maximal non-minimal
elements L3 = {[l, m] : l ∈ Λ3}, and middle elements L2 = {[l, r] : 2 ≤ l ≤ r ≤ m − 1} with
s := |L2| ≥ 1.
(a) Helly property of the middle layer: L2 is an antichain of pairwise-intersecting intervals,
so there exists a common Helly point t∗ ∈ {2, . . . , m − 1} satisfying l(b) ≤ t∗ ≤ r(b) for
every b ∈ L2.
(b) Sparse-middle height-3 resolution (arbitrary n, w, m): Whenever m ≥ 4s + 4, P
contains a single-separator consecutive-endpoint pair (either ([1, r], [1, r + 1]) ⊂ L1 with
r ≥ t∗ or ([l, m], [l + 1, m]) ⊂ L3 with l + 1 ≤ t∗), and therefore satisfies Kislitsyn’s 1/3–2/3
conjecture unconditionally (δ(P ) ≥ 1/3).
7
```

---

## Page 8

```text
(c) Complete single-pivot height-3 resolution (s = 1, arbitrary m ≥ 1, n ≥ 3, w ≥ 2):
Every finite interval order of height 3 having at most one distinct middle interval type
(|L2| ≤ 1 after twin reduction) satisfies δ(P ) ≥ 1/3 unconditionally for all magnitudes
m ≥ 1, cardinalities n ≥ 3, and widths w ≥ 2.
Proof. For (a), suppose b1, b2 ∈ L2 satisfied b1 ≺ b2. Because l(b1) ≥ 2 and r(b2) ≤ m − 1,
canonical Fishburn endpoints guarantee [1, 1] ∈ L1 (since r = 1 must be achieved) and [m, m] ∈ L3
(since l = m must be achieved), producing a 4-chain [1, 1] ≺ b1 ≺ b2 ≺ [m, m], contradicting height
3. Hence L2 is an antichain of pairwise-intersecting integer intervals, so lmax := maxb∈L2 l(b) ≤
minb∈L2 r(b) =: rmin and any t∗ ∈ [lmax, rmin] satisfies l(b) ≤ t∗ ≤ r(b) for all b ∈ L2.
For (b), since m ≥ 4s + 4, either m − t∗ ≥ 2s + 2 or t∗ − 1 ≥ 2s + 2 (height3_helly_
split_threshold). In the first case, the set {t∗, t∗ + 1, . . . , m − 1} has cardinality m − t∗ ≥ 2s + 2.
Every integer in this set must occur as a right endpoint of some interval in L1 ∪ L2 (no element of
L3 has right endpoint < m). Because |L2| = s, at most s elements of {t∗, . . . , m − 1} can fail to
belong to R1. By the pigeonhole consecutive-element lemma (pigeonhole_consecutive), there
exist two consecutive integers r, r + 1 ∈ R1 ∩ [t∗, m − 1]. Set x := [1, r] and y := [1, r + 1]; then
D(x) = D(y) = ∅ and U (x) \ U (y) = {w ∈ P : l(w) = r + 1}. Since r + 1 > t∗ ≥ lmax, no element
of L1 ∪ L2 has left endpoint r + 1. By Fishburn canonicality at least one element of L3 starts at
r + 1, and by twin-freeness of L3 = {[l, m]} at most one does. Thus U (x) \ U (y) = {[r + 1, m]}
with U ([r + 1, m]) = ∅ ⊆ U (y), so Theorem 3.1 (k = 1) gives P(y ≺ x) ∈ [1/3, 1/2]. In the
second case (t∗ − 1 ≥ 2s + 2), the dual argument on {2, . . . , t∗} yields consecutive left endpoints
l, l + 1 ∈ Λ3 ∩ [2, t∗] separated solely by the minimal element [1, l] ∈ L1, again giving P([l + 1, m] ≺
[l, m]) ∈ [1/3, 1/2].
For (c), if P has a twin pair then δ(P ) = 1/2 immediately (Theorem 4.1(a)). Otherwise P is
twin-free with L2 = {[lb, rb]} (2 ≤ lb ≤ rb ≤ m − 1). Note that rb is the only right endpoint in L2
and lb is the only left endpoint in L2:
• For m ≥ 8, single_pivot_sharp_threshold guarantees either m − lb ≥ 4 (so deleting at
most rb from {lb, . . . , m − 1} leaves two consecutive elements r, r + 1 ∈ R1 with r + 1 > lb)
or rb − 1 ≥ 4 (dually leaving consecutive l, l + 1 ∈ Λ3 with l < rb), triggering Theorem 3.1
(k = 1) analytically.
• For m ≤ 5, Theorem 4.1(b) settles all interval orders unconditionally.
• For the residual magnitudes m ∈ {6, 7}, note that an isolated interval [1, m] may be
present or absent (by Remark 3.2, adding [1, m] never decreases δ(P )). Counting both
cases explicitly, there are exactly 8 ·
((5
2
)
+
(6
2
))
= 200 canonical twin-free single-pivot
height-3 skeletons (80 at m = 6 and 120 at m = 7, comprising 100 connected skele-
tons without [1, m] and 100 disconnected skeletons with [1, m]; indeed 198 already con-
tain an analytic consecutive single-separator pair, leaving only the two boundary skeletons
m = 6, [lb, rb] = [3, 4], R1 = {1, 2, 3, 5}, Λ3 = {2, 4, 5, 6} without or with [1, 6]). Exact
zero-float certification (Section 5, Figure 2(b)) verifies all 200 skeletons with worst balance
94,732/214,457 ≈ 0.44173 > 1/3 and 0 failures.
4 Bounded-Magnitude Resolution (m ≤ 5) and Exact Staircase
Semiorder Asymptotics
Theorem 4.1 (Twin Reduction, Linear-Sum Decomposition, and Unconditional Resolution for
All Magnitude m ≤ 5 Interval Orders). Let P be any finite non-chain interval order of magnitude
m = mag(P ), cardinality n ≥ 3, and width w ≥ 2.
(a) Structural reductions: If P contains two elements represented by the same canoni-
cal interval [l, r] (a twin pair), then swapping them is an automorphism of P , giving
8
```

---

## Page 9

```text
Figure 2: (a) Canonical Fishburn m = 8 single-pivot height-3 interval order illustrating the
Helly point t∗ = 4 and consecutive single-separator pair x = [1, 6], y = [1, 7] separated solely
by w = [7, 8] ∈ L3. (b) Exact zero-float balance constants across all 200 twin-free single-pivot
height-3 skeletons at m ∈ {6, 7} (80 at m = 6, 120 at m = 7, including both connected skeletons
and those with isolated [1, m]; all exceeding 94,732/214,457 ≈ 0.4417 > 1/3).
δ(P ) = 1/2 (twin_balance_half). If P = P1 ⊕ P2 ⊕ · · · ⊕ Pq is the canonical de-
composition of P into linear-sum-irreducible interval orders (corresponding to cuts k ∈
{1, . . . , m − 1} crossed by no interval), then ∑q i=1 mag(Pi) = m and δ(P ) = maxi:|Pi|>1 δ(Pi)
(linear_sum_preserves_balance).
(b) Unconditional magnitude m ≤ 5 resolution: Every finite non-chain interval order P
of magnitude m ≤ 5 (of arbitrary cardinality n ≥ 3 and arbitrary width w ≥ 2) satisfies
δ(P ) ≥ 1/3.
(c) Sharp equality characterization and strict irreducible gap: Among all interval
orders of magnitude m ≤ 5, equality δ(P ) = 1/3 holds if and only if P is twin-free and every
non-trivial linear-sum summand of P is isomorphic to 1 + 2. Every linear-sum-irreducible
interval order of magnitude m ∈ {3, 4, 5} satisfies the strict floor
δ(P ) ≥ 14 39 ≈ 0.358974,
and for each m ∈ {2, 3, 4, 5} the unique irreducible minimizer is the staircase semiorder
Sm := {[1, 1], [1, 2], [2, 2], . . . , [m − 1, m], [m, m]} (achieving 1/3, 4/11, 14/39, 50/139 respec-
tively).
Proof. Part (a) is immediate: swapping identical intervals induces a fixed-point-free involution
on L(P ) reversing their relative order (P(x ≺ y) = 1/2), while linear extensions of P1 ⊕ · · · ⊕ Pq
are Cartesian concatenations L(P1) × · · · × L(Pq), multiplying both numerator and denominator
of any intra-summand comparison probability by ∏ j̸=i e(Pj ).
For (b) and (c), by (a) every non-chain interval order of magnitude m ≤ 5 either has a twin
pair (δ = 1/2) or admits a linear-sum decomposition whose non-trivial irreducible summands
are twin-free irreducible Fishburn skeletons of magnitudes mi ∈ {2, 3, 4, 5}. Since a twin-free
skeleton of magnitude m is a subset of the
(m+1
2
)
intervals on {1, . . . , m} covering all left and
right endpoints, there are finitely many such skeletons: exactly 1 at m = 2 (1 + 2), 7 at m = 3
(4 exhibiting strict interval nesting l(x) < l(y) ≤ r(y) < r(x), i.e., non-semiorders), 103 at m = 4
(92 with strict nesting), and 3,097 at m = 5 (3,052 with strict nesting), totaling 3,208 irreducible
skeletons (out of 3,476 twin-free non-chain interval orders of magnitude m ≤ 5). Exhaustive exact
9
```

---

## Page 10

```text
Figure 3: (a) Exact distribution of δ(P ) across all 3,207 irreducible twin-free interval orders of
magnitudes m ∈ {3, 4, 5}, showing the clean gap between 1/3 (m = 2: 1 + 2) and the irreducible
floor 14/39 ≈ 0.3590. (b) Exact balance δ(Sm) of the staircase semiorders S2, . . . , S8 (coinciding
on 2 ≤ m ≤ 8 with the near-boundary ratio (e(Sm−1) + e(Sm−2))/e(Sm) of Proposition 4.2(b)),
oscillating rapidly toward (7 −
√
17)/8 ≈ 0.3596.
integer dynamic programming in verify_interval_order_balance.py (Section 5, Figure 3(a))
certifies all 3,208 irreducible skeletons with 0 failures, confirms δ(P ) > 1/3 for all 3,207 irreducible
skeletons with m ∈ {3, 4, 5}, and verifies uniqueness of the staircase semiorder minimum at each
m ∈ {2, 3, 4, 5}.
To explain the striking oscillation 1/3, 4/11, 14/39, 50/139, 178/495, . . . of the unique irre-
ducible minimizers Sm in Theorem 4.1(c), we establish their exact closed-form recurrence.
Proposition 4.2 (Exact Staircase Semiorder Recurrence and Algebraic Limit). For every m ≥
2, let Sm := {[1, 1], [1, 2], [2, 2], [2, 3], . . . , [m − 1, m], [m, m]} be the (2m − 1)-element staircase
semiorder (with e(S1) := 1, e(S0) := 0). Then:
(a) The linear extension count e(Sm) obeys the exact linear recurrence
e(Sm) = 3e(Sm−1) + 2e(Sm−2) (m ≥ 2, e(S1) = 1, e(S2) = 3), (7)
generating the sequence 3, 11, 39, 139, 495, 1763, 6279, . . . for m = 2, 3, . . . , 8.
(b) For every m ≥ 2, the near-boundary pair x = [m − 1, m − 1], y = [m − 1, m] satisfies
PSm
(
[m − 1, m] ≺ [m − 1, m − 1]
)
= e(Sm−1) + e(Sm−2) e(Sm) m→∞−−−−−→ 7 −
√
17
8 ≈ 0.3596118, (8)
implying lim inf m→∞ δ(Sm) ≥ (7 −
√
17)/8 unconditionally (and exact equality δ(Sm) =
(e(Sm−1) + e(Sm−2))/e(Sm) is certified computationally for all 2 ≤ m ≤ 8).
Proof. The maximal elements of Sm (m ≥ 2) are solely [m, m] and [m − 1, m], so e(Sm) =
tm + e(Sm \ {[m − 1, m]}), where tm := e(Sm \ {[m, m]}). In Sm \ {[m − 1, m]}, [m, m] is a global
maximum above Sm−1, so e(Sm \ {[m − 1, m]}) = e(Sm−1). For m ≥ 3, the maximal elements of
Tm := Sm \ {[m, m]} are [m − 1, m], [m − 1, m − 1], and [m − 2, m − 1] (the latter was below only
[m, m]):
• [m − 1, m] and [m − 1, m − 1] are exact twins in Tm, and deleting either leaves Sm−1
(contributing 2e(Sm−1) extensions).
10
```

---

## Page 11

```text
• Deleting [m − 2, m − 1] from Tm leaves the linear sum Sm−2 ⊕ {[m − 1, m − 1], [m − 1, m]},
which has exactly 2e(Sm−2) linear extensions.
Thus tm = 2e(Sm−1) + 2e(Sm−2) for all m ≥ 3 (and t2 = 2 = 2e(S1) + 2e(S0) directly), giving
e(Sm) = tm + e(Sm−1) = 3e(Sm−1) + 2e(Sm−2).
For (b), whenever [m − 1, m] is placed last in a linear extension of Sm, necessarily [m −
1, m − 1] ≺π [m − 1, m]; whenever [m, m] is placed last (count tm), the remaining prefix is a
uniformly random linear extension of Tm, in which [m − 1, m] and [m − 1, m − 1] are exact twins,
so exactly 1 2 tm = e(Sm−1) + e(Sm−2) extensions satisfy [m − 1, m] ≺π [m − 1, m − 1]. The
characteristic polynomial r2 − 3r − 2 = 0 has dominant root r+ = (3 + √ 17)/2 and alternating
root r− = (3 −
√
17)/2 ∈ (−1, 0), so the ratio converges (with damped oscillation explaining the
minimum 14/39 at m = 4) to (r+ + 1)/r2 + = (r+ + 1)/(3r+ + 2) = (7 − √ 17)/8.
5 Formal Lean 4.36.0 Verification and Zero-Float Certification
All theoretical results are backed by two self-contained, dependency-free verification artifacts:
1. Compact Standalone Lean 4.36.0 Core (src/lean/IntervalOrderBalanceCore.lean).
Compiles cleanly via lake build under warningAsError = true in 4.2 s with 38 decla-
rations (28 public theorems and 10 definitions), 677 lines, 31,613 bytes (SHA-256
ccbe635a7087c6b1c1597c3f72bca7cd1d51af7f4d60e3cef68166613281b497), 0 sorry, 0 grind, and
strictly constructive Lean axioms (propext and Quot.sound only across all 28 public
theorems; not even Classical.choice, verified exhaustively via #print axioms). Table 1
aligns each formal theorem with the manuscript.
2. Zero-Float Exact Integer Verifier (src/python/verify_interval_order_balance.py).
Uses exclusively exact Python int and fractions.Fraction arithmetic across its entire
verification core (lazy matplotlib import under --figures only), completing in under 8 s
with zero failures and writing all outputs to data/verification_summary.json:
• Pillar 1 (Magnitude m ≤ 5): All 3,476 twin-free non-chain interval orders (3,208
irreducible, 3,148 with strict interval nesting l(x) < l(y) ≤ r(y) < r(x)) certified for
δ(P ) ≥ 1/3, strict gap δ(P ) ≥ 14/39 for m ∈ {3, 4, 5}, and unique staircase minimizer
Sm (0 failures).
• Pillar 2 (Single-pivot height-3 residuals m ∈ {6, 7}): All 200 canonical skeletons (80 at
m = 6, 120 at m = 7: 100 connected without [1, m] and 100 disconnected with isolated
[1, m]; 2 boundary skeletons escaping consecutive single-separator) certified with worst
balance 94,732/214,457 ≈ 0.44173 (0 failures).
• Pillar 3 (All 1,307 unlabeled Fishburn interval orders, n ≤ 7): Exact Fishburn counts
(1, 2, 5, 15, 53, 217, 1014) verified; all 10,494 incomparable pairs (1,354 Type-I domi-
nance, 9,140 Type-II nested) audited for N1 = N−1, N2 ≤ N1 + N3, tail/double
monotonicity, a1S ≤ P 2, P (P + a1) ≤ 2a1S, nested balance ≥ 2/7 on all 6,206 pairs
with δ ≤ 1, nested balance ≥ 1/3 on all 4,730 pairs with δ ≤ 2/3, and the k-separator
law on all 1,942 qualifying pairs (1,343 with k = 1; 0 failures).
• Pillar 4 (Staircase series S2 . . . S8 and height-3 sample): Exact balances 1/3, 4/11,
14/39, 50/139, 178/495, 634/1763, 2258/6279 verified alongside 200 distinct random
height-3 interval orders (m ∈ {6, . . . , 11}, 0 failures).
Scope of formalization and open problems. The Lean 4.36.0 core formally verifies the
interval-order pair dichotomy, down-/up-set swap safety predicates, universal gap inclusion-
exclusion, the inductive proof of the log-concave second-moment inequality f (0)SN (f ) ≤ PN (f )2
over arbitrary finite prefixes, the exact linear left-packing tangent and zero-loss quadratic bound
11
```

---

## Page 12

```text
Table 1: Alignment between manuscript theorems and standalone Mathlib-free Lean 4.36.0 dec-
larations in IntervalOrderBalanceCore.lean (lake build, warningAsError = true, exit 0).
Paper Result Lean 4.36.0 Theorem(s) Certified Core Property
Theorem 2.1(a)–(d) interval_pair_dichotomy, left/right_swap_safe, gap2_not_both, gap_inclusion_exclusion Fishburn dichotomy, swap safety, N2 ≤ N1 + N3
Theorem 2.2(a) outer_dom_of_lc, log_concave_second_moment Inductive proof of a1SN ≤ P 2 N for all N
Theorem 2.2(b) left_packing_tangent, left_packing_uv_identity, left_packing_quadratic Tangent & zero-loss quadratic P (P + a1) ≤ 2a1S
Theorem 2.2(c) nested_balance_one_third, nested_balance_two_sevenths Exact 1/3 (δ ≤ 2/3) and 2/7 (δ ≤ 1) laws
Theorem 3.1 k_separator_balance, single_separator_one_third Exact k-separator bounds [ 1 k+2 , 1 2 ]
Theorem 3.3 pigeonhole_consecutive, height3_helly_split_threshold, single_pivot_sharp_threshold Inductive pigeonhole & m ≥ 4s + 4, m ≥ 8 splits
Theorem 4.1(a) twin_balance_half, linear_sum_preserves_balance Twin 1/2 symmetry & linear-sum invariance
P (P + a1) ≤ 2a1S, both sharp nested-pair balance laws (1/3 at δ ≤ 2/3 and 2/7 at δ ≤ 1), the
k-separator balance inequalities, the inductive pigeonhole consecutive-endpoint lemma, the Helly
height-3 split thresholds (m ≥ 4s + 4 and m ≥ 8), and the twin/linear-sum reduction lemmas.
Topological/combinatorial bridges (Fishburn’s representation theorem, Stanley’s Aleksandrov–
Fenchel log-concavity theorem for linear extensions, the concrete permutation-swap bijections on
L(P ), and the staircase transfer recurrence) are proved in self-contained prose and cross-checked
exhaustively by the zero-float integer verifier. Extending the 1/3–2/3 resolution unconditionally
to dense-middle height-3 interval orders (m < 4|L2| + 4) and to arbitrary interval orders of
unbounded magnitude m ≥ 6 remains an inviting open problem.
References
[1] Mireille Bousquet-Mélou, Anders Claesson, Mark Dukes, and Sergey Kitaev. (2 + 2)-free
posets, ascent sequences and pattern avoiding permutations. Journal of Combinatorial The-
ory, Series A, 117(7):884–909, 2010. arXiv:0806.0666.
[2] Graham R. Brightwell. Semiorders and the 1/3–2/3 conjecture. Order, 5(4):369–380, 1989.
[3] Graham R. Brightwell. Balanced pairs in partial orders. Discrete Mathematics, 201(1–3):25–
52, 1999.
[4] Graham R. Brightwell, Stefan Felsner, and William T. Trotter. Balancing pairs and the
cross-product conjecture. Order, 12(4):327–349, 1995.
[5] Peter C. Fishburn. Intransitive indifference with unequal indifference intervals. Journal of
Mathematical Psychology, 7(1):144–149, 1970.
[6] Jeff Kahn and Michael Saks. Balancing poset extensions. Order, 1(2):113–126, 1984.
[7] S. S. Kislitsyn. A finite partially ordered set and its corresponding set of permutations.
Mathematical Notes of the Academy of Sciences of the USSR, 4(5):798–801, 1968. Translated
from Matematicheskie Zametki 4(5), 511–518 (1968).
[8] Nathan Linial. The information-theoretic bound is good for merging. SIAM Journal on
Computing, 13(4):795–807, 1984.
[9] Emily J. Olson and Bruce E. Sagan. On the 1/3–2/3 conjecture. Order, 35(3):581–596, 2018.
arXiv:1706.04985.
[10] Richard P. Stanley. Two combinatorial applications of the Aleksandrov–Fenchel inequalities.
Journal of Combinatorial Theory, Series A, 31(1):56–65, 1981.
[11] William T. Trotter, William G. Gehrlein, and Peter C. Fishburn. Balance theorems for
height-2 posets. Order, 9(1):43–53, 1992.
[12] Imed Zaguia. The 1/3–2/3 conjecture for N -free ordered sets. The Electronic Journal of
Combinatorics, 19(2):#P29, 2012.
12
```
