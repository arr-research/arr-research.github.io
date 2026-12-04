# End-to-End Additive Fair Division, Ordered-Instance MMS Reduction, Constructive 1/2-MMS Bag-Filling, Discrete Abel/Slot/Markov Potential Laws, and General Non-Tight Exact-MMS Certification in Lean 4

Canonical source of truth: `paper.pdf` (`ARR-2026-41TR9NBJVV9QKVP1` v2).

--- Page 1 ---
End-to-End Additive Fair Division, Ordered-Instance
MMS Reduction, Constructive 1
2-MMS Bag-Filling,
Discrete Abel/Slot/Markov Potential Laws, and
General Non-Tight Exact-MMS Certiﬁcation in
Lean 4
Major Revision (v2) of ARR-2026-41TR9NBJVV9QKVP1
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2026
Abstract
We present a self-contained, standalone, zero-dependency Lean 4.36.0 formalization (24 top-
level theorems across 1,349 lines, zero Mathlib imports, -DwarningAsError=true, zero sorry,
zero native_decide) and an AST-audited zero-ﬂoat veriﬁcation and branch-and-bound proof-
tree certiﬁcation suite for additive maximin-share (MMS) fair division of indivisible goods
and chores. Addressing every structural criticism of version 1, we formalize actual additive
valuations, exact n-partitions, partial disjoint allocations, and executable allocation algorithms
over arbitrary agent counts n ≥1 and arbitrary item multisets:
1. Exact partition theory, MMS bounds, tight-witness optimality, and non-
tightness (Section 2): We prove the universal goods upper bound n · minb∈P v(b) ≤
v(M), the universal chores average and max-item lower bounds c(M) ≤n · maxb∈P c(b)
and maxe∈M c(e) ≤maxb∈P c(b), exact global optimality of tight witnesses attaining
these bounds, and a formally proved strictly sub-proportional counterexample (n = 2,
v = [2, 2, 2], ⌊v(M)/2⌋= 3 while every exact 2-partition has minb∈P v(b) ≤2) proving
that tight-witness certiﬁcation alone is strictly incomplete.
2. Valid
reduction,
Barman–Krishnamurthy
/
Bouveret–Lemaître
ordered-
instance reduction, and end-to-end 1
2-MMS bag-ﬁlling (Section 3): We formalize
and prove the universal single-item valid reduction lemma for goods, the full ordered-
instance lifting theorem (ordered_reduction_lift) proving that greedy best-available
picking along any turn sequence yields every agent at least their ordered-instance value,
and a total well-founded executable greedy bag-ﬁlling allocator (bagFillGoods) proved
end-to-end (bagFillGoods_half_mms_sound) to return a disjoint n-allocation satisfying
2vi(Bi) ≥Ti for every agent i whenever nTi ≤vi(M) and 2vi(e) ≤Ti.
3. Arbitrary-length discrete Abel summation, deadline-slot preﬁx reserve, dual-
price double-summation, and Markov tail bounds over lists (Section 4): We
prove general and zero-oﬀset discrete summation by parts on arbitrary equal-length lists
in Z, strict monotonicity and exact cleared-integer preﬁx reserve (d −r)j ≤d(j −c) of
deadline slots ⌈kd/r⌉(with explicit positivity preconditions), dual-price double-summation
P
j≥0(j + 1)αj = P
k≥0
P
j≥k αj on arbitrary lists, and the discrete Markov tail bound
τ · |{i ∈N : c(i) ≥τ}| ≤P
i∈N c(i) over arbitrary ﬁnite agent lists.
4. General non-tight exact-MMS branch-and-bound certiﬁcate soundness (Sec-
tion 5): We formally prove soundness of average-bound and single-bin-deﬁcit pruning
rules for goods and overﬂow/average pruning rules for chores over arbitrary partial ex-
tensions, enabling machine-checkable exact-MMS certiﬁcation on strictly non-tight goods
and chores instances.
1
AIRR.SCIENCE  ·  ARR-2026-41TR9NBJVV9QKVP1 v2  [Computer and inform...]  4 Dec 2026


--- Page 2 ---
Our AST-audited zero-ﬂoat Python suite (scripts/verify_mms_v2.py, 4,749 AST nodes, 0
ﬂoat/division violations; 8 red-team test suites) generates and independently veriﬁes branch-
and-bound proof trees across 6 goods instances (5 strictly non-tight, up to 46,790 veriﬁed proof
nodes) and 4 chores instances (3 strictly non-tight), rejects all forged proof-tree attacks, and
stress-tests end-to-end 1
2-MMS bag-ﬁlling and ordered-instance lifting up to n = 100 agents
and m = 1,000 items.
Keywords: Lean 4 formal veriﬁcation; additive fair division; maximin share (MMS); ordered-
instance reduction; greedy bag-ﬁlling; Abel summation; branch-and-bound proof certiﬁcates.
Code (MIT): https://github.com/lluiseriksson/asymptotic-mms-allocation-certificates-v2
AI Disclosure: Parts of the Lean 4 proof engineering, zero-ﬂoat veriﬁer and branch-and-bound
certiﬁer implementation, and manuscript drafting were assisted by Google Antigravity; all 24 Lean
theorems were mechanically veriﬁed by Lean 4.36.0 (-DwarningAsError=true) and independently
audited by the zero-ﬂoat red-team suite.
1
Introduction, Scope Boundary, and v1 →v2 Revision Sum-
mary
The maximin share (MMS) fairness criterion of Budish [1] asks whether an indivisible item
set M can be partitioned among n agents with additive valuations v1, . . . , vn (or additive
chore costs c1, . . . , cn) so that every agent receives at least their maximin share MMSi =
maxP∈Πn(M) minB∈P vi(B) (or at most MMSchore
i
= minP∈Πn(M) maxB∈P ci(B)).
While exact
1-MMS allocations do not always exist [3], foundational deterministic machinery—valid item
reductions, the Bouveret–Lemaître / Barman–Krishnamurthy ordered-instance reduction [2, 4],
greedy bag-ﬁlling, discrete Abel summation, deadline-slot preﬁx reserves, dual-price potential
conservation, and Markov tail bounds—underpins both classical constant-factor guarantees and
recent asymptotic (1 ∓ε)-MMS analyses [5].
1.1
Explicit Epistemic Scope Boundary
• Proved and machine-checked here: Complete in-paper proofs and standalone Lean 4.36.0
formalizations of all 24 theorems across Sections 2 to 5: exact partition and MMS upper/lower
bounds, tight-witness optimality, formal non-tightness, universal single-item valid reduction,
the end-to-end ordered-instance reduction lifting theorem, an executable 1
2-MMS greedy bag-
ﬁlling allocator proved sound for arbitrary n, list-level Abel summation, deadline-slot mono-
tonicity/preﬁx reserve, dual-price double-summation, list-level Markov tail bounds, and sound-
ness of general non-tight branch-and-bound pruning rules for exact goods and chores MMS.
• Explicitly outside scope: We do not formalize the randomized exponential-size linear-
program ellipsoid solver, concentration inequalities (Chernoﬀ/Hoeﬀding), or the full asymp-
totic (1∓ε)-MMS existence theorem for n ≥n0(ε) of [5]; nor do we prove a new constant-factor
MMS approximation record beyond the classical 1
2-MMS bag-ﬁlling baseline formalized end-
to-end here.
1.2
Complete Resolution of v1 Referee Objections
Version 1 of ARR-2026-41TR9NBJVV9QKVP1 was rejected during calibrated blind screening for three
concrete defects: (i) formalizing only 18 uncomposed scalar inequalities and concrete numeral
orderings without deﬁning valuations, partitions, or allocation algorithms; (ii) omitting Lean
signatures, proofs, and positivity preconditions from the PDF; and (iii) claiming general exact-
MMS certiﬁcation via a tight-witness check that fails whenever MMSi < ⌊vi(M)/n⌋. Table 1
documents the complete v1 →v2 resolution.
2


--- Page 3 ---
Table 1: Exact resolution of every v1 blind-referee objection in ARR-2026-41TR9NBJVV9QKVP1 v2.
Critique Area
Version 1 (Rejected)
Version 2 (This Paper)
Fair-Division
Models
No valuations, partitions, or
allocations in Lean
Explicit bundleVal, ValidPartition,
ValidSubAllocation, minBundleVal,
maxBundleVal, and GoodsAgent (Sections 2
and 3)
Algorithmic
Proofs
Isolated scalar lemmas and ﬁxed
fraction orderings
Universal valid reduction (Theorem 3.1),
Barman–Krishnamurthy ordered-instance lift
(Theorem 3.2), and executable 1
2-MMS
bagFillGoods (Theorem 3.3)
Non-Tight Exact
MMS
Mode 4 worked only on tight
instances (MMS = ⌊V/n⌋)
Formally proves non-tightness (Theorem 2.4),
proves BnB pruning soundness (Section 5),
and certiﬁes 8 strictly non-tight goods/chores
instances via replayable BnB proof trees
Discrete Potential
Scalar fragments; missing
positivity preconditions
Arbitrary-length list Abel summation,
deadline slots with explicit d > 0, r > 0,
dual-price double-sum, and list-level Markov
tail (Section 4)
Self-Containment
& Scale
No proofs in PDF; only
n ≤6, m = 18
Complete proofs printed verbatim,
24-theorem Lean 4.36.0 axiom ledger,
AST-clean veriﬁer (4,749 nodes), and scale
runs up to n = 100, m = 1,000
2
Pillar 1: Additive Fair Division, Exact Partition Bounds, Tight
Optimality, and Non-Tightness
Deﬁnition 2.1 (Additive Valuations, Exact Partitions, and Bundle Extrema). An additive val-
uation (or chore cost) is a function v : N →N evaluated on a ﬁnite item multiset (repre-
sented as a list b : List N) by v(b) = P
e∈b v(e) (bundleVal).
Let count(e, xs) denote the mul-
tiplicity of e in xs, and let ﬂat(P) denote the concatenation of a bundle list P : List(List N).
A bundle list P is an exact n-partition of an item list M, written ValidPartition(n, M, P), if
|P| = n and count(e, ﬂat(P)) = count(e, M) for every e ∈N. Deﬁne minVal(v, P) = minb∈P v(b),
maxVal(c, P) = maxb∈P c(b), and maxItem(c, M) = maxe∈M c(e).
By structural induction on xs and exact item removal (bundleVal_eq_of_count_eq), any two lists
with identical item multiplicities have identical additive value, hence every exact n-partition P
satisﬁes P
b∈P v(b) = v(ﬂat(P)) = v(M) (validPartition_sum_eq).
Theorem 2.2 (Universal Goods Upper Bound and Chores Lower Bounds). Let P be any exact
n-partition of an item list M.
(a) Goods average upper bound
(goods_partition_min_le_avg, goods_partition_min_le_div): For every additive v : N →N,
n · minVal(v, P) ≤v(M),
and when n > 0, minVal(v, P) ≤⌊v(M)/n⌋.
(b) Chores average and max-item lower bounds
(chores_partition_max_ge_avg, chores_partition_max_ge_maxItem): For every additive chore cost
c : N →N,
c(M) ≤n · maxVal(c, P)
and
maxItem(c, M) ≤maxVal(c, P).
Proof. For (a), induction on any list L : List N gives |L|·min(L) ≤P
x∈L x (mul_listMin_le_listSum);
applying this to L = map(v, P) with |L| = n and P L = v(M) yields n · minVal(v, P) ≤v(M),
3


--- Page 4 ---
and dividing by n > 0 gives minVal(v, P) ≤⌊v(M)/n⌋. For (b), dual induction gives P
x∈L x ≤
|L| · max(L), yielding c(M) ≤n · maxVal(c, P). Moreover, every e ∈M has positive multiplicity
in M, hence positive multiplicity in ﬂat(P), so e ∈b for some b ∈P; since c ≥0, c(e) ≤c(b) ≤
maxVal(c, P).
Theorem 2.3 (Exact Optimality of Tight Witnesses). Let n > 0 and let M be any item list.
(a) Goods (goods_tight_witness_optimal): If a partition W satisﬁes minVal(v, W) = ⌊v(M)/n⌋,
then minVal(v, P) ≤minVal(v, W) for every exact n-partition P of M.
(b) Chores (chores_tight_witness_optimal): If a partition W satisﬁes
maxVal(c, W) ≤max
 ⌈c(M)/n⌉, maxItem(c, M)
,
then maxVal(c, W) ≤maxVal(c, P) for every exact n-partition P of M.
Proof. Part (a) is immediate from Theorem 2.2(a). For Part (b), from c(M) ≤n · maxVal(c, P)
we have c(M) + n −1 < (maxVal(c, P) + 1)n, so ⌈c(M)/n⌉= ⌊(c(M) + n −1)/n⌋≤maxVal(c, P);
combining with maxItem(c, M) ≤maxVal(c, P) completes the proof.
Theorem 2.4 (Incompleteness of Tight Witnesses — Formal Non-Tight Instance). On n =
2 with M = [0, 1, 2] and constant valuation v(e) = 2 (goods_strictly_sub_proportional_exists),
the proportional average bound is ⌊v(M)/2⌋= 3, yet every exact 2-partition P of M satisﬁes
minVal(v, P) ≤2 < 3.
Proof. Any exact 2-partition P = [b1, b2] of [0, 1, 2] satisﬁes v(b1) + v(b2) = 6 with v(bk) = 2|bk|,
so |b1|+|b2| = 3. Hence min(|b1|, |b2|) ≤1, which implies minVal(v, P) = min(2|b1|, 2|b2|) ≤2.
3
Pillar 2: Valid Reduction, Ordered-Instance Lifting, and End-
to-End 1
2-MMS Bag-Filling
Theorem 3.1 (Universal Single-Item Valid Reduction Lemma for Goods). For every n ≥1,
every item e ∈M, every additive valuation v : N →N, and every exact (n + 1)-partition P of M
(goods_valid_reduction_single_item), there exists an exact n-partition P ′ of M \ {e} (removing one
occurrence of e via removeFirst) such that
minVal(v, P) ≤minVal(v, P ′).
Proof. Since e ∈M and count(e, ﬂat(P)) = count(e, M) > 0, some bundle b∗∈P contains e.
Removing b∗from P leaves n ≥1 bundles r0, r1, . . . , rn−1 (extractBundleWith_spec) and leftover
items E = b∗\ {e}. Forming P ′ = [E ++ r0, r1, . . . , rn−1] preserves exact item multiplicities for
M \{e}, has length n, and satisﬁes v(E ++r0) = v(E)+v(r0) ≥v(r0) ≥minVal(v, P) while every
other rj is unchanged.
Theorem 3.2 (Barman–Krishnamurthy / Bouveret–Lemaître Ordered-Instance Reduction Lift).
Let N be a ﬁnite set of agents with arbitrary additive valuations {vi}i∈N, and suppose target
agent i∗has a non-increasing item ordering R = [r0, r1, . . . , rm−1] (IsSortedDesc, vi∗(r0) ≥· · · ≥
vi∗(rm−1)). Let τ = [a0, a1, . . . , aL−1] be any picking-turn sequence with k + L ≤m, and let A be
any available sub-multiset of R with |A| + k ≥m (at most k items previously removed). Deﬁne:
• orderedTurnVal(i∗, vi∗, R, k, τ) = P
t:at=i∗vi∗(rk+t), the value received by i∗in the ordered
instance;
• liftOrderedVal(i∗, vi∗, {vi}, τ, A), the value received by i∗when at each step t, agent at greedily
picks and removes pickBest(vat, At) ∈arg maxx∈At vat(x) from the current available set At.
4


--- Page 5 ---
Then (exists_ge_kth_in_avail, ordered_reduction_lift):
orderedTurnVal(i∗, vi∗, R, k, τ) ≤liftOrderedVal(i∗, vi∗, {vi}, τ, A).
Proof. We ﬁrst prove the pigeonhole lemma (exists_ge_kth_in_avail): if R is sorted non-increasing
for v, A is a sub-multiset of R, k < |R|, and |R| ≤|A| + k, then there exists x ∈A with
v(rk) ≤v(x). By induction on R = a :: R′: if a ∈A, then a itself dominates rk since R is
sorted; if a /∈A, then A is a sub-multiset of R′, so |A| ≤|R′| < |R|, forcing k = k′ + 1 ≥1 and
|R′| ≤|A| + k′, completing the induction.
Now induct on τ = a :: τ ′ generalizing k and A. Because |A| + k ≥m > k, A is non-empty, so
c = pickBest(va, A) ∈A exists and removing c yields A′ = A\{c} with |A′|+(k+1) = |A|+k ≥m.
The induction hypothesis gives orderedTurnVal(. . . , k + 1, τ ′) ≤liftOrderedVal(. . . , τ ′, A′).
If
a̸ = i∗, both sides add 0. If a = i∗, the pigeonhole lemma provides x ∈A with vi∗(rk) ≤vi∗(x),
and greedy optimality (pickBest_ge_all) gives vi∗(x) ≤vi∗(c), so vi∗(rk) ≤vi∗(c). Summing yields
the claim.
Theorem 3.3 (End-to-End Constructive 1
2-MMS Greedy Bag-Filling Soundness). Represent each
agent as a pair (va, Ta) (GoodsAgent) with additive valuation va : N →N and positive threshold
Ta > 0. Deﬁne the executable greedy bag-ﬁlling routine bagFillGoods that repeatedly accumulates
items into a bag B (fillOneBag) until some remaining agent a satisﬁes 2va(B) ≥Ta, assigns B to
a, and recurses on the remaining agents and items (terminating by strict decrease of the remaining
agent count). For every ﬁnite agent list N (arbitrary n = |N|) and every item list M, if every
a ∈N satisﬁes
n · Ta ≤va(M)
and
∀e ∈M, 2va(e) ≤Ta,
then A = bagFillGoods(N, M) satisﬁes (fillOneBag_spec, bagFillGoods_half_mms_sound):
(1) |A| = n (every agent receives a bundle);
(2) every returned pair (a, B) ∈A satisﬁes 2va(B) ≥Ta (in particular, taking Ta = MMSa gives
va(B) ≥1
2MMSa);
(3) count(x, ﬂat(map(snd, A))) ≤count(x, M) for every x ∈N (no item is double-allocated).
Proof. By strong recursion on n = |N|. The base case N = [] is trivial. For N = a0 :: N′, since
va([]) = 0 < Ta/2 for every a ∈N and 2va0(M) ≥2nTa0 ≥Ta0, fillOneBag must halt at the
ﬁrst item e where B = e :: Bprev satisﬁes 2va∗(B) ≥Ta∗for some a∗∈N, leaving Nrem of size
n −1 and remaining items Mrem with B ++ Mrem a permutation of M. Crucially, right before e
was added, no agent in N was satisﬁed, so every a ∈Nrem had 2va(Bprev) < Ta; combining with
2va(e) ≤Ta gives 2va(B) = 2va(Bprev)+2va(e) < 2Ta, hence va(B) ≤Ta. Subtracting va(B) ≤Ta
from nTa ≤va(M) = va(B) + va(Mrem) preserves the exact invariant (n −1)Ta ≤va(Mrem) for
every a ∈Nrem, while every item in Mrem still belongs to M and obeys 2va(e) ≤Ta. Applying
the induction hypothesis to (Nrem, Mrem) completes the proof.
Remark 3.4 (Combining Valid Reduction and Bag-Filling for General Instances). For any general
instance with arbitrary item values, repeatedly applying Theorem 3.1 removes any agent–item
pair with 2va(e) ≥MMSa while preserving MMSa′ ≤va′(M′)/n′ for all remaining agents; once
no such large item remains, every item satisﬁes 2va(e) < MMSa, triggering Theorem 3.3 directly.
4
Pillar 3:
Arbitrary-Length Abel Summation, Deadline-Slot
Preﬁx Reserve, Dual-Price Conservation, and Markov Tail
Bounds
All four deterministic potential-function laws from the LP-rounding and dual-price framework are
formalized over arbitrary-length lists with every positivity and nonzero precondition explicitly
typed.
5


--- Page 6 ---
Theorem 4.1 (Arbitrary-Length Discrete Abel Summation on List Z). For equal-length integer
lists A = [a0, . . . , am−1], B = [b0, . . . , bm−1], any initial preﬁx oﬀset s0 ∈Z, and any boundary
value bm ∈Z, let Sj = s0 + Pj
i=0 ai (partialSumsAux) and ∆j = bj −bj+1 (diffWithTail). Then
(abel_summation_general, abel_summation_list):
m−1
X
j=0
ajbj + s0b0 =
m−1
X
j=0
Sj(bj −bj+1) +

s0 +
m−1
X
j=0
aj

bm,
where b0 := bm when m = 0.
In particular, setting s0 = 0 and bm = 0 gives Pm−1
j=0 ajbj =
Pm−1
j=0
 P
i≤j ai
(bj −bj+1).
Proof. By induction on A generalizing s0 and B. For m = 0, both sides equal s0bm. For A = a ::
A′, B = b :: B′, if B′ = [] then A′ = [] and ab+s0b = (s0 +a)(b−bm)+(s0 +a)bm. If B′ = b2 :: B′′,
the induction hypothesis at oﬀset s0 + a gives P
A′,B′ +(s0 + a)b2 = P
tail +(s0 + a + P A′)bm;
adding ab + s0b −(s0 + a)b2 = (s0 + a)(b −b2) to both sides yields the identity.
Theorem 4.2 (Deadline-Slot Strict Monotonicity, Preﬁx Reserve, Dual-Price Conservation, and
Markov Tail Bound).
(a) Deadline-slot monotonicity and preﬁx reserve
(deadlineSlot_strict_mono, deadlineSlot_prefix_reserve): For 0 < r ≤d and k ∈N, deﬁne
slotr,d(k) = ⌊(kd + r −1)/r⌋. Then slotr,d(k) < slotr,d(k + 1) for all k ∈N. Moreover, for
any d > 0, r ≤d, and c, j ∈N with cd ≤jr, we have c ≤j and (d −r)j ≤d(j −c).
(b) Dual-price double summation (dual_price_double_sum_list): For every weight list α =
[α0, . . . , αm−1] : List N,
m−1
X
j=0
(j + 1)αj =
m−1
X
k=0
m−1
X
j=k
αj.
(c) List-level Markov tail bound (markov_tail_bound_list): For any ﬁnite agent list N : List α,
any cost function c : α →N, and any threshold τ ∈N,
τ ·
{i ∈N : τ ≤c(i)}
 ≤
X
i∈N
c(i).
(d) Strict goods/chores complement and ratio composition
(goods_chores_complement_strict, approx_ratio_compose): For 0 < εn < εd, (εd −εn)(εd + εn) <
ε2
d; and for any aN, aD, bN, bD, v, µ, T ∈N, aNµ ≤aDv ∧bNT ≤bDµ
=⇒
(aNbN)T ≤
(aDbD)v.
Proof. (a) ((k + 1)d + r −1) = (kd + r −1) + d ≥(kd + r −1) + r, so integer division by r > 0
increases by at least 1. From cd ≤jr ≤jd with d > 0 we get c ≤j, and (d −r)j = dj −rj ≤
dj −cd = d(j −c). (b) Induct on α: shifting weights (k + 1)αj = kαj + αj (weightedPriceSum_shift)
gives Pm
j=0(j + 1)αj = α0 + (P
j≥1 αj + P
j≥1 jαj) = Pm
j=0 αj + P
k≥1
P
j≥k αj. (c) Induct on
N: if τ ≤c(a), both sides increase by at least τ; otherwise the left side adds 0 and the right
adds c(a) ≥0. (d) Immediate from (εd −εn)(εd + εn) + ε2
n = ε2
d with ε2
n > 0, and multiplying
aNµ ≤aDv by bD and bNT ≤bDµ by aN.
5
Pillar 4: General Non-Tight Exact-MMS Branch-and-Bound
Certiﬁcate Soundness
Because Theorem 2.4 proves that tight witnesses do not exist on general instances, certifying
exact MMSi = µ in general requires BOTH (i) a feasible n-partition witness achieving µ AND
(ii) a machine-checkable proof that no n-partition achieves µ + 1 (for goods) or µ −1 (for chores).
We formalize the exact pruning rules of symmetry-broken branch-and-bound proof trees.
6


--- Page 7 ---
Deﬁnition 5.1 (Partial Partition Extension). Given a partial n-bin assignment P0 = [p0, . . . , pn−1]
and a full n-partition P = [q0, . . . , qn−1] of ﬂat(P0)++R (remaining items R), we say P extends P0
under valuation v (ExtendsPartial) if |P0| = |P| and v(pk) ≤v(qk) for every bin k ∈{0, . . . , n −1}.
Theorem 5.2 (Soundness of Branch-and-Bound Pruning for General Goods MMS). Let P be
any exact n-partition of ﬂat(P0) ++ R.
(a) Average-bound pruning (bnb_goods_avg_prune_sound): If P
b∈P0 v(b)+v(R) < n·target, then
minVal(v, P) < target.
(b) Single-bin deﬁcit pruning (bnb_goods_single_bin_prune_sound):
If P extends P0 under v and there exists b0 ∈P0 with v(b0) + v(R) < target, then
minVal(v, P) < target.
Proof. Part (a) follows from Theorem 2.2(a) since n · minVal(v, P) ≤v(ﬂat(P0) ++ R) =
P
b∈P0 v(b) + v(R) < n · target. For Part (b), because v(pj) ≤v(qj) for all j and P
j v(qj) =
P
j v(pj) + v(R), the increment v(qk) −v(pk) on the bin k corresponding to b0 is bounded above
by the total remaining budget v(R) (extendsPartial_exists_le_add_rem).
Hence minVal(v, P) ≤
v(qk) ≤v(b0) + v(R) < target.
Theorem 5.3 (Soundness of Branch-and-Bound Pruning for General Chores MMS). Let P be
any exact n-partition of ﬂat(P0) ++ R extending P0 under chore cost c.
(a) Bin-overﬂow pruning (bnb_chores_bin_overflow_prune_sound):
If any b0 ∈P0 already satisﬁes target < c(b0), then target < maxVal(c, P).
(b) Average-overﬂow pruning (bnb_chores_avg_prune_sound): If n · target < P
b∈P0 c(b) + c(R),
then target < maxVal(c, P).
Proof. Part (a) follows immediately from c(b0) ≤c(qk) ≤maxVal(c, P) by induction on
ExtendsPartial; Part (b) follows from Theorem 2.2(b) since n · target < c(ﬂat(P0) ++ R) ≤
n · maxVal(c, P).
6
Lean 4.36.0 Axiom Ledger and Zero-Float Computational Ver-
iﬁcation
All 24 theorems live in a single standalone, zero-dependency Lean 4.36.0 ﬁle lean/FairDivisionMMSV2.lean
(1,349 lines, zero Mathlib imports) compiled under lean -DwarningAsError=true with 0 errors and
0 warnings, and audited via lean/AuditAxioms.lean (Table 3). Across all 24 theorems, zero use
sorryAx, zero use Lean.ofReduceBool (native_decide), and zero use Lean.trustCompiler or custom
axioms: 16 depend strictly on {propext, Quot.sound} and 8 depend on standard Lean core axioms
{propext, Classical.choice, Quot.sound}.
Table
3:
Complete
24-theorem
Lean
4.36.0
machine-
checked ledger (lean/FairDivisionMMSV2.lean, 1,349 lines,
-DwarningAsError=true,
0
sorry,
0
native_decide).
Axiom
key:
PQ
=
{propext, Quot.sound},
C
=
{propext, Classical.choice, Quot.sound}.
#
Lean Theorem
(FairDivisionMMSV2.*)
Mathematical Statement
Axioms
1
goods_partition_min_le_avg
n · minVal(v, P) ≤v(M)
PQ
2
goods_partition_min_le_div
n > 0 ⇒minVal(v, P) ≤⌊v(M)/n⌋
PQ
3
chores_partition_max_ge_avg
c(M) ≤n · maxVal(c, P)
PQ
4
chores_partition_max_ge_maxItem
maxItem(c, M) ≤maxVal(c, P)
PQ
7


--- Page 8 ---
#
Lean Theorem
(FairDivisionMMSV2.*)
Mathematical Statement
Axioms
5
goods_tight_witness_optimal
Tight goods witness globally
MMS-optimal
PQ
6
chores_tight_witness_optimal
Tight chores witness globally
MMS-optimal
C
7
goods_strictly_sub_proportional_exists
n = 2, v = [2, 2, 2]:
MMS ≤2 < 3 = ⌊V/2⌋
PQ
8
goods_valid_reduction_single_item
Universal single-item valid reduction
(n + 1 →n)
C
9
exists_ge_kth_in_avail
Pigeonhole lemma for sorted item
rankings
C
10
ordered_reduction_lift
End-to-end ordered-instance
reduction lift
C
11
fillOneBag_spec
Single bag-ﬁll invariant (va(B) ≤Ta
for rest)
C
12
bagFillGoods_half_mms_sound
Executable bagFillGoods 1
2-MMS
soundness
C
13
abel_summation_general
General oﬀset/boundary discrete
Abel identity
C
14
abel_summation_list
Zero-oﬀset Abel summation on List Z
C
15
deadlineSlot_strict_mono
0 < r ≤d ⇒slot(k) < slot(k + 1)
PQ
16
deadlineSlot_prefix_reserve
d > 0 ∧r ≤d ∧cd ≤jr ⇒(d −r)j ≤
d(j −c)
PQ
17
dual_price_double_sum_list
P(j + 1)αj = P
k
P
j≥k αj on List N
PQ
18
markov_tail_bound_list
τ · |{i ∈N : τ ≤c(i)}| ≤P
i∈N c(i)
PQ
19
goods_chores_complement_strict
0 < εn < εd ⇒(εd −εn)(εd + εn) < ε2
d
PQ
20
approx_ratio_compose
Multiplicative approximation-ratio
composition
PQ
21
bnb_goods_avg_prune_sound
BnB goods average-bound pruning
soundness
PQ
22
bnb_goods_single_bin_prune_sound
BnB goods single-bin deﬁcit pruning
soundness
PQ
23
bnb_chores_bin_overflow_prune_sound
BnB chores bin-overﬂow pruning
soundness
PQ
24
bnb_chores_avg_prune_sound
BnB chores average-overﬂow pruning
soundness
PQ
7
Reproducibility and Conclusion
All Lean proofs, branch-and-bound proof trees, asymptotic scale benchmarks (n ≤100, m ≤
1,000), and adversarial forgery tests reproduce from scratch with zero external mathematical
libraries:
cd lean
lean -DwarningAsError=true -o FairDivisionMMSV2.olean FairDivisionMMSV2.lean
LEAN_PATH=. lean AuditAxioms.lean
cd ..
python3 scripts/verify_mms_v2.py
python3 tests/test_redteam.py
By formalizing actual additive valuations, exact partitions, valid reductions, the ordered-
instance lifting theorem, an executable 1
2-MMS bag-ﬁlling allocator, list-level discrete potential
laws, and branch-and-bound proof-tree soundness for non-tight exact-MMS certiﬁcation, this
8


--- Page 9 ---
G1
(3,9)
G2
(2,3)
G3
(3,5)
G4
(3,7)
G5
(4,7)
G6
(4,11)
C1
(3,7)
C2
(2,3)
C3
(3,5)
C4
(4,7)
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
Exact MMS / Trivial Bound (labels = BnB nodes)
1
5
23
174
384
46790
1
5
8
31
Goods (MMS / floor(V/n))
Chores (MMS / LB)
(a) Certified Exact MMS: Tight & Non-Tight (Thms. 2.3, 5.2-5.3)
n=4
m=16
n=10
m=50
n=25
m=150
n=50
m=400
n=100
m=1000
0
20
40
60
80
100
Percentage (%)
(b) End-to-End 1/2-MMS Bag-Filling & Lift (Thms. 3.2-3.3)
Certified 1/2-MMS floor (Thm. 3.3)
Min bag-fill ratio (% of floor(V/n) >= 50%)
Agents strictly improved by ordered lift (%)
Figure 1: (a) Certiﬁed exact MMS divided by the trivial proportional/lower bound across 6 goods
instances (G1–G6; 5 strictly non-tight) and 4 chores instances (C1–C4; 3 strictly non-tight);
bar labels display the exact number of veriﬁed branch-and-bound proof-tree nodes certifying
optimality (Theorems 5.2 and 5.3). (b) End-to-end constructive 1
2-MMS bag-ﬁlling (Theorem 3.3)
and ordered-instance lifting (Theorem 3.2) scaled from (n = 4, m = 16) to (n = 100, m = 1,000).
Table 2: Exact-MMS branch-and-bound certiﬁcation on tight and strictly non-tight goods/chores
instances (scripts/verify_mms_v2.py, 4,749 AST nodes, 0 ﬂoat/division violations; 8/8 red-
team suites passing).
Instance
Type
(n, m)
Total
Bound
Exact MMS
BnB Nodes
tight_n3_m9
Goods
(3, 9)
51
17
17 (tight)
1
nontight_n2_m3_lean_thm14
Goods
(2, 3)
6
3
2 (non-tight)
5
nontight_n3_m5_uniform
Goods
(3, 5)
25
8
5 (non-tight)
23
nontight_n3_m7_gap
Goods
(3, 7)
112
37
35 (non-tight)
174
nontight_n4_m7_pigeonhole
Goods
(4, 7)
95
23
17 (non-tight)
384
nontight_n4_m11_subprop
Goods
(4, 11)
198
49
45 (non-tight)
46,790
chores_tight_n3_m7
Chores
(3, 7)
42
14
14 (tight)
1
chores_nontight_n2_m3
Chores
(2, 3)
15
8
10 (non-tight)
5
chores_nontight_n3_m5
Chores
(3, 5)
31
11
12 (non-tight)
8
chores_nontight_n4_m7
Chores
(4, 7)
97
25
28 (non-tight)
31
9


--- Page 10 ---
major revision resolves every deﬁciency of version 1 and provides a rigorous, self-contained fair-
division veriﬁcation kernel in Lean 4.
References
[1] E. Budish, The combinatorial assignment problem: Approximate competitive equilibrium from
equal incomes, Journal of Political Economy 119(6) (2011), 1061–1103.
[2] S. Bouveret and M. Lemaître, Characterizing conﬂicts in fair division of indivisible goods using
a scale of criteria, Autonomous Agents and Multi-Agent Systems 30(2) (2016), 259–290.
[3] D. Kurokawa, A. D. Procaccia, and J. Wang, Fair enough: Guaranteeing approximate maximin
shares, Journal of the ACM 65(2) (2018), Article 8.
[4] S. Barman and S. K. Krishnamurthy, Approximation algorithms for maximin fair division,
ACM Transactions on Economics and Computation 8(1) (2020), Article 5.
[5] Z. Lin, S. Liu, B. Tao, X. Wu, and Y. Zhang, Asymptotic maximin share allocations for
indivisible goods and chores, arXiv:2611.33052 (2026).
[6] L. de Moura and S. Ullrich, The Lean 4 Theorem Prover and Programming Language, in
CADE-28, LNAI 12699, Springer, 2021, 625–635.
10

