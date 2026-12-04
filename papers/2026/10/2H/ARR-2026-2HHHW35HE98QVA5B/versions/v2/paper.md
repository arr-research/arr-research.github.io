# Formally Normalized Exact Values F(5)=10, F(6)=14, F(7)=17, Complete Pure-RUP LRAT Certificates, and Certified F(8) >= 21 for the Gowers-Long Function

Formally Normalized Exact Values F(5) = 10,
F(6) = 14, F(7) = 17,
Complete Pure-RUP LRAT Certiﬁcates, and
Certiﬁed F(8) ≥21
for the Gowers–Long Function
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
For triples a = (a1, a2, a3) and b = (b1, b2, b3) in Z3, write a <2 b if ar < br holds in at
least two coordinates r ∈{1, 2, 3}. Let F(n) denote the maximum length m of a 2-increasing
sequence a(1), . . . , a(m) ∈{1, . . . , n}3 satisfying a(i) <2 a(j) for all 1 ≤i < j ≤m. Gowers
and Long (2021) conjectured that F(n) ≤n3/2 for all n ≥1 and tabulated exact values for
n ≤5. In version 1 of this record (ARR-2026-2HHHW35HE98QVA5B v1), a cube-and-conquer
SAT search gave evidence for F(6) = 14 and F(7) = 17, but relied on 471 unformalized
cubes, roughly 70 million DRUP lemmas, and left 18 of 425 subproofs unchecked due to
veriﬁer timeouts.
In this major version 2 upgrade, we replace the entire unformalized cube-and-conquer
pipeline with a formally certiﬁed mathematical and proof-checking architecture:
1. Double-Endpoint Canonical Normalization (Lean 4): Using S3 coordinate sym-
metry and coordinatewise monotonicity of <2, we prove that every 2-increasing sequence
of length m ≥4 in {1, . . . , n}3 (n ≥2) normalizes without loss of generality to start with
(1, 1, 1), (1, 2, 2), end with (n, n, n), and have penultimate element either (n, n −1, n −1)
(Case A) or (n −1, n −1, n) (Case B). This collapses the 471 cubes of v1 into strictly two
canonical CNF instances per (n, m) pair.
2. Complete Pure-RUP LRAT Upper Bounds (0 Timeouts): Combining (x, y)-ﬁber
projection grouping with Sinz sequential-counter cardinality encoding, we generate and
100% independently verify native CaDiCaL 1.9.5 pure-RUP LRAT refutations for F(5) ≤
10 (1,915 trimmed steps), F(6) ≤14 (56,902 trimmed steps, zero cyclic-triple clauses
required), and F(7) ≤17 (4,784,188 trimmed steps across Cases A and B combined,
14.6× fewer steps than v1, zero unchecked subcases, zero RAT steps).
3. Standalone Lean 4.36.0 Kernel (28 Theorems): We provide a Mathlib-free Lean 4
formalization (GowersLongV2.lean, zero sorry, zero native_decide, zero custom ax-
ioms) proving all symmetries, Double-Endpoint Normalization, inﬁnite algebraic fam-
ilies (superadditivity F(n1 + n2) ≥F(n1) + F(n2), supermultiplicativity F(n1n2) ≥
F(n1)F(n2), rectangular block bound F(n) ≥pqr, square-grid bound F(k2) ≥k3),
soundness of all four CNF clause families, formal soundness of our pure-RUP LRAT
checker (verifyLrat_sound), and pure-kernel decide proofs of explicit witnesses for
F(1) . . . F(8).
4. New Certiﬁed Record Lower Bound F(8) ≥21: We exhibit and kernel-certify an
explicit 21-element 2-increasing sequence in {1, . . . , 8}3, establishing 21 ≤F(8) (within 1
of ⌊83/2⌋= 22).
The exact Lean-proved checker GowersLongV2.verifyLrat directly executes on both F(5) ≤
10 LRAT ﬁles; an AST-audited zero-ﬂoat Python veriﬁer implementing the identical speciﬁ-
cation audits every clause of all six CNFs, checks all 4,843,005 pure-RUP LRAT steps, and
1
AIRR.SCIENCE  ·  ARR-2026-2HHHW35HE98QVA5B v2  [Combinatorics]  4 Dec 2026


rejects 24/24 live adversarial attacks. This work certiﬁes exact small values and structural
reductions; Gowers–Long Conjecture 1.8 for general n remains open.
Keywords: Gowers–Long function; 2-increasing sequences; extremal combinatorics; LRAT
proof certiﬁcates; SAT veriﬁcation; Lean 4 formalization.
Subject: Combinatorics
·
Code & Artifacts: https://github.com/lluiseriksson/g
owers-long-certified-v2
1
Introduction and Summary of Upgrade from v1
In their study of partial orders and high-dimensional generalizations of the Erdős–Szekeres
theorem, Gowers and Long [1] introduced the 2-increasing relation on integer triples: for a =
(a1, a2, a3) and b = (b1, b2, b3) in Z3, write a <2 b if at least two of the strict inequalities
a1 < b1, a2 < b2, a3 < b3 hold.
A sequence a(1), . . . , a(m) ∈{1, . . . , n}3 is 2-increasing if
a(i) <2 a(j) for all 1 ≤i < j ≤m. Because <2 is asymmetric but not transitive—for instance
(1, 2, 3) <2 (2, 3, 1) <2 (3, 1, 2) <2 (1, 2, 3) forms a directed 3-cycle—a 2-increasing sequence
corresponds to a transitive tournament embedded in the directed graph ({1, . . . , n}3, <2).
Let F(n) denote the maximum length of a 2-increasing sequence in {1, . . . , n}3. Gowers and
Long observed that a three-dimensional block construction yields F(k2) ≥k3 for all k ≥1 (so
F(n) = Ω(n3/2)), proved a nontrivial upper bound strictly below the trivial projection bound
n2, and formulated the following conjecture [1, Conjecture 1.8]:
Conjecture (Gowers–Long, Conjecture 1.8).
For every positive integer n,
F(n) ≤n3/2.
Gowers and Long determined the initial exact values F(1) = 1, F(2) = 2, F(3) = 4, F(4) =
8, and F(5) = 10. Determining exact values for n ≥6 is computationally delicate because
{1, . . . , n}3 contains n3 vertices and the non-transitivity of <2 admits rich cyclic tournaments
that must be excluded without losing soundness.
1.1
Why Version 2 Was Necessary
Version 1 of this manuscript (ARR-2026-2HHHW35HE98QVA5B v1, October 2026) used an ad-hoc
cube-and-conquer SAT decomposition to obtain F(6) = 14 and F(7) = 17. However, v1 suﬀered
from ﬁve critical veriﬁcation gaps:
1. The symmetry reduction and 471-cube case split for F(7) ≤17 were unformalized.
2. Of the 425 SAT-solved cubes (totaling roughly 70 million DRUP lemmas and 2.7 GB), 18
DRUP proofs timed out and were never checked by the custom Go checker, leaving
the upper bound F(7) ≤17 incomplete.
3. The custom DRUP checker ignored deletion lines, was unveriﬁed, and did not produce stan-
dard LRAT hint certiﬁcates.
4. Lean 4 was used only to check ﬁnite lower-bound witness arrays, not the mathematical
reduction, algebraic bounds, CNF encoding, or proof checker.
5. No certiﬁed lower bound for n = 8 was established.
Version 2 closes every one of these gaps completely. Table 1 summarizes the quantitative
transformation.
2
Structural Theorems and Double-Endpoint Canonical Nor-
malization
Every mathematical theorem in this section is formally proved from ﬁrst principles in our
standalone Lean 4.36.0 module GowersLongV2.lean (Section 5).
2


Table 1: Quantitative comparison between v1 and v2 of ARR-2026-2HHHW35HE98QVA5B.
Metric
Version 1 (Oct 2026)
Version 2 (This Work)
F(7) ≤17 subproblems
471 ad-hoc cubes
2 canonical cases (Case A & B)
Symmetry / reduction proof
Informal text
Lean 4.36.0 (double_endpoint_normalization)
Proof format
Unhinted DRUP (∼70M lemmas)
Native pure-RUP LRAT (4,784,188 steps)
Unchecked F(7) subcases
18/425 timed out
0/2 (100.0% veriﬁed)
CNF encoding soundness
Unformalized
All 4 clause families proved in Lean 4
LRAT checker soundness
Unveriﬁed Go script
Proved in Lean 4 (verifyLrat_sound)
Lean 4 kernel theorems
Witness check only
28 standalone Mathlib-free theorems
Certiﬁed n = 8 lower bound
None
F(8) ≥21 (kernel decide, 0 Choice)
Adversarial red-team suite
None
24/24 rejected, ZERO_FLOAT_AST_CLEAN
Deﬁnition 2.1 (2-Increasing Sequence). For integers n, m ≥1, a map s : {0, . . . , m −1} →
{1, . . . , n}3 satisﬁes Is2Inc(n, m, s) if s(i) ∈{1, . . . , n}3 for every i and s(i) <2 s(j) whenever
0 ≤i < j < m. We deﬁne F(n) = max{m ≥1 : ∃s, Is2Inc(n, m, s)}.
Proposition 2.2 (Tournament and Projection Properties; Lean Theorems 1–5). Let s satisfy
Is2Inc(n, m, s). Then:
1. Irreﬂexivity and asymmetry: ¬(a <2 a), and a <2 b =⇒¬(b <2 a).
2. No directed 3-cycles: For all i, j, k ∈{0, . . . , m −1}, it is impossible that s(i) <2 s(j) <2
s(k) <2 s(i).
3. Three pair-projection injectivities: The maps i 7→(s(i)1, s(i)2), i 7→(s(i)1, s(i)3), and i 7→
(s(i)2, s(i)3) are all strictly injective.
4. Universal upper bound: m ≤n2, hence F(n) ≤n2 for all n ≥1.
Proof. Items (1) and (3) follow directly because a <2 b requires at least two coordinates to
strictly increase, so no pair of coordinates can be simultaneously equal and b <2 a cannot
hold simultaneously. For (2), the indices i, j, k are linearly ordered; if i < j < k then s(i) <2
s(k) contradicts s(k) <2 s(i) by asymmetry, and the remaining index orderings contradict
asymmetry identically. Item (4) follows from (3) via the pigeonhole principle on {0, . . . , m−1} →
{0, . . . , n2 −1}.
2.1
Symmetry Group and Double-Endpoint Normalization
The symmetry group S3 × Z/2Z acts on 2-increasing sequences in {1, . . . , n}3: every coordinate
permutation π ∈S3 preserves <2 (Lean Theorem 6, perm_preserves_inc2), and simultaneous
coordinate reﬂection a 7→(n+1−a1, n+1−a2, n+1−a3) combined with sequence reversal i 7→
m−1−i also preserves Is2Inc(n, m, ·) (Lean Theorem 7, rev_preserves_inc2). Crucially, <2 is
also monotone under decreasing the left operand or increasing the right operand componentwise
(Lean Theorem 8, lt2_mono_left_right): if a′ ≤a and b ≤b′ componentwise and a <2 b, then
a′ <2 b′.
Combining S3 symmetry with componentwise monotonicity yields our central structural
reduction, which eliminates v1’s 471-cube search completely.
Theorem 2.3 (Double-Endpoint Canonical Normalization; Lean Theorem 10). Let n ≥2 and
m ≥4. If there exists a 2-increasing sequence of length m in {1, . . . , n}3, then there exists a
2-increasing sequence s of length m in {1, . . . , n}3 satisfying:
1. s(0) = (1, 1, 1), s(1) = (1, 2, 2), and s(m −1) = (n, n, n);
2. either s(m −2) = (n, n −1, n −1) (Case A) or s(m −2) = (n −1, n −1, n) (Case B);
3. every interior element s(i) (2 ≤i ≤m −3) lies in the open <2-interval
Cn(e) :=
{t ∈{1, . . . , n}3 : (1, 2, 2) <2 t <2 e
},
where e = (n, n −1, n −1) in Case A and e = (n −1, n −1, n) in Case B.
3


Proof. Start with any s0 satisfying Is2Inc(n, m, s0). Step 1: Since (1, 1, 1) ≤s0(0) and s0(m −
1) ≤(n, n, n) componentwise, replacing s0(0) by (1, 1, 1) and s0(m −1) by (n, n, n) preserves
Is2Inc by componentwise monotonicity (Lean Theorem 9, normalize_endpoints). Call the
result s1. Step 2: Apply a coordinate permutation π ∈S3 sorting the three coordinates of
s1(1) into non-decreasing order c1 ≤c2 ≤c3, obtaining s2 = π ◦s1. Both (1, 1, 1) and (n, n, n)
are ﬁxed by π. Since (1, 1, 1) <2 s2(1) = (c1, c2, c3), at least two coordinates are ≥2; because
c1 ≤c2 ≤c3, necessarily c1 ≥1, c2 ≥2, and c3 ≥2. Hence (1, 2, 2) ≤s2(1) componentwise.
Step 3: Replace s2(1) by (1, 2, 2) to obtain s3. Since (1, 1, 1) <2 (1, 2, 2) and (1, 2, 2) ≤s2(1),
all relations s3(i) <2 s3(j) hold by monotonicity. Step 4: Since s3(m −2) <2 (n, n, n), at least
two coordinates of s3(m −2) are ≤n −1. Three subcases arise:
• If coordinates 2 and 3 are ≤n−1, then s3(m−2) ≤(n, n−1, n−1) componentwise; replacing
s3(m −2) by (n, n −1, n −1) yields Case A directly.
• If coordinates 1 and 2 are ≤n−1, then s3(m−2) ≤(n−1, n−1, n) componentwise; replacing
s3(m −2) by (n −1, n −1, n) yields Case B directly.
• If coordinates 1 and 3 are ≤n −1, replace s3(m −2) by (n −1, n, n −1) and apply the
transposition τ23 ∈S3 swapping coordinates 2 and 3. Crucially, τ23 ﬁxes (1, 1, 1), (1, 2, 2),
and (n, n, n), while mapping (n −1, n, n −1) to (n −1, n −1, n), yielding Case B!
Finally, for every interior index 2 ≤i ≤m −3, the 2-increasing property immediately gives
s(1) = (1, 2, 2) <2 s(i) <2 s(m −2).
The pruning eﬀect of Theorem 2.3 is dramatic: for n = 7, |{1, . . . , 7}3| = 343 drops imme-
diately to |C7(e)| = 247 interior candidates (a 28% vertex reduction before any branching), and
the target interior length drops from 18 to 14. For n = 6, |{1, . . . , 6}3| = 216 drops to 136
interior candidates with target interior length 11; for n = 5, |{1, . . . , 5}3| = 125 drops to 61
interior candidates with target interior length 7.
2.2
Inﬁnite Algebraic Lower-Bound Families
In addition to exact small values, we formally verify four general structural lower-bound theo-
rems in Lean 4 (Lean Theorems 11–14 of GowersLongV2.lean):
Theorem 2.4 (Algebraic Lower-Bound Families; Lean Theorems 11–14). For all positive inte-
gers n, n1, n2, p, q, r, k ≥1:
1. Superadditivity: F(n1 + n2) ≥F(n1) + F(n2) (gowers_long_superadd).
2. Supermultiplicativity: F(n1n2) ≥F(n1)F(n2) (gowers_long_supermult).
3. Rectangular block bound: If max(pq, qr, pr) ≤n, then F(n) ≥pqr (gowers_long_rect_lb),
realized explicitly by (xq +y +1, yr +z +1, xr +z +1) ordered lexicographically on (x, y, z) ∈
{0, . . . , p −1} × {0, . . . , q −1} × {0, . . . , r −1}.
4. Exact square-grid bound: F(k2) ≥k3 (gowers_long_square_lb).
3
Fiber-Grouped CNF Encoding and Complete Pure-RUP
LRAT Proofs
Fix n ≥5, a target length m ≥4, and a canonical penultimate triple e ∈{(n, n −1, n −1), (n −
1, n −1, n)} from Theorem 2.3. Let C = Cn(e) = {t1, . . . , tM} be the ordered interior candidate
set, with Boolean variable xu (1 ≤u ≤M) indicating whether tu is selected among the m −4
interior triples.
3.1
The Four Formally Certiﬁed CNF Clause Families
Our static DIMACS CNF Φ(n, m, e) consists of four clause families, each formally proved sound
in GowersLongV2.lean:
4


1. Pairwise non-comparability clauses (encoding_clauses_sound): For every pair 1 ≤
u < v ≤M such that neither tu <2 tv nor tv <2 tu holds, we include (¬xu ∨¬xv).
2. (x, y)-Fiber indicator clauses (inc2_proj_injective and fiber_indicator_sound):
Partition C into ﬁbers Ga,b = {u : (tu)1 = a, (tu)2 = b} sorted by (a, b). By Proposition 2.2(3),
at most one triple from each ﬁber Ga,b can appear in any 2-increasing sequence. For each
multi-element ﬁber Ga,b (|Ga,b| ≥2), we introduce a single ﬁber indicator variable fa,b
with clauses (¬xu ∨fa,b) for all u ∈Ga,b and (¬fa,b ∨∨
u∈Ga,b xu); singleton ﬁbers reuse
their unique xu. Grouping by (x, y)-ﬁbers collapses the cardinality constraint width from
M = 247 variables down to at most Nﬁb ≤45 ﬁber variables for n = 7—an order-of-
magnitude reduction in sequential-counter size!
3. Sinz sequential-counter cardinality constraint (sinz_atmost_sound): Selecting at
least m −4 interior triples is equivalent to having at least m −4 active ﬁbers, i.e., at most
K = Nﬁb −(m −4) inactive ﬁbers (¬fi). We encode AtMost({¬fi}, K) via Sinz’s sequential
counter [2]. Lean Theorem 19 (sinz_atmost_sound) formally proves that every Sinz clause
is satisﬁed by the canonical preﬁx-sum register assignment whenever at most K inputs are
true.
4. Sound directed 3-cycle elimination clauses (inc2_no_cyclic_triple and enco
ding_clauses_sound): Whenever a preliminary pass discovers a satisfying tournament
containing a directed 3-cycle tu <2 tv <2 tw <2 tu, we append the globally sound clause
(¬xu ∨¬xv ∨¬xw) to the static CNF. Crucially, the ﬁnal Phase 2 refutation is generated
from scratch on the complete static CNF Φ(n, m, e), and our independent veriﬁer audits
every cyclic clause directly on its triple coordinates.
Remark 3.1 (Zero Cyclic Clauses Needed for F(6) ≤14). Remarkably, for F(6) ≤14, both
Case A and Case B are already unsatisﬁable using zero directed 3-cycle clauses! That is, no
normalized subset of 15 pairwise <2-comparable triples exists in {1, . . . , 6}3 even if directed
cycles are allowed. By contrast, F(5) ≤10 requires 2 (Case A) and 6 (Case B) cyclic-triple
clauses, and F(7) ≤17 requires 471 (Case A) and 415 (Case B) cyclic-triple clauses.
3.2
Complete Native CaDiCaL 1.9.5 Pure-RUP LRAT Certiﬁcation
Rather than emitting unhinted DRUP proofs that require expensive backward search during
checking, we conﬁgure CaDiCaL 1.9.5 [4] directly in native text LRAT mode (lrat=1, binary=0)
to emit explicit clause-ID unit-propagation hints [3] for every derived clause. We then perform a
backward reachability trim from the empty clause ⊥(discarding unused lemmas while preserving
original clause IDs and exact hint chains) and verify 100% of active steps with a strict pure-RUP
checker (rejecting all negative RAT hints, all duplicate IDs, and all missing or non-unit hints).
Table 2 reports the complete certiﬁed statistics across all six canonical instances. Every
single instance terminates in the empty clause ⊥with 100.0% veriﬁed pure-RUP steps and zero
timeouts.
4
Exact Values F(1) . . . F(7) and New Certiﬁed Record F(8) ≥21
Combining our pure-kernel explicit witnesses with our complete pure-RUP LRAT refutations
establishes the exact table of values in Table 3.
Theorem 4.1 (New Certiﬁed Lower Bound F(8) ≥21; Lean Theorem 28). The following 21-
triple sequence in {1, . . . , 8}3 is strictly 2-increasing (every one of its
(21
2
) = 210 pairs satisﬁes
a(i) <2 a(j) for i < j):
(1, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 1), (4, 3, 2), (5, 4, 2), (7, 1, 3),
(8, 2, 3), (1, 5, 4), (1, 6, 5), (2, 7, 4), (2, 8, 5), (3, 5, 6), (4, 7, 6),
(5, 8, 6), (6, 3, 7), (7, 4, 7), (6, 5, 8), (7, 6, 8), (8, 7, 7), (8, 8, 8).
5


Table 2: Complete native CaDiCaL 1.9.5 pure-RUP LRAT certiﬁcation across all six canonical
upper-bound instances. Every single CNF clause and every single trimmed LRAT step is 100%
independently veriﬁed (zero timeouts, zero RAT steps).
Bound
Case
e = s(m−2)
|C|
Fibers
Clauses
Cyc.
Trimmed LRAT
Empty ID
Verify
F(5) ≤10
A
(5, 4, 4)
61
21
1,025
2
1,029
2,283
0.02 s∗
F(5) ≤10
B
(4, 4, 5)
61
19
1,025
6
886
2,100
0.01 s∗
F(6) ≤14
A
(6, 5, 5)
136
32
3,502
0
17,595
28,249
0.48 s
F(6) ≤14
B
(5, 5, 6)
136
30
3,474
0
39,307
51,547
1.05 s
F(7) ≤17
A
(7, 6, 6)
247
45
9,320
471
1,846,116
2,171,407
83.6 s
F(7) ≤17
B
(6, 6, 7)
247
43
9,224
415
2,938,072
3,835,589
175.3 s
∗Both F(5) ≤10 proofs are also executed directly by the Lean-proved function GowersLongV2.verifyLrat (CheckLrat.lean).
1
2
3
4
5
6
7
8
9
Grid size n
0
5
10
15
20
25
30
Maximum length F(n)
1
2
4
8
10
14
17
≥21
≥27
(a) Exact values F(1)…F(7) and F(8) ≥21 vs. n3/2
Conjecture 1.8 bound n3/2
⌊n3/2⌋
Exact certified F(n) (n = 1…7)
New Lean-certified LB F(8) ≥21
Square-grid LB F(k2) ≥k3 (k = 3)
1
2
3
4
5
6
7
8
9
Grid size n
0.65
0.70
0.75
0.80
0.85
0.90
0.95
1.00
1.05
Normalized ratio F(n)/n3/2
1.000
0.707
0.770
1.000
0.894
0.953
0.918
0.928+
(b) Proximity to the n3/2 conjecture
Conjecture 1.8 ceiling (1.000)
Exact F(n)/n3/2
Certified LB 21/83/2 ≈0.928
Square grid F(9)/93/2 ≥1.000
Figure 1: Exact Gowers–Long values and certiﬁed F(8) ≥21 vs. Conjecture 1.8. (a) Ex-
act certiﬁed values F(1) . . . F(7), our newly kernel-certiﬁed lower bound F(8) ≥21, and the
Lean-proved square-grid lower bound F(k2) ≥k3 plotted against n3/2 and ⌊n3/2⌋. (b) Normal-
ized ratio F(n)/n3/2, showing exact saturation at n = 1, 4, strict dips below ⌊n3/2⌋at n = 5
(10 < 11) and n = 7 (17 < 18), and F(8)/83/2 ≥0.928.
Consequently, F(8) ≥21, which lies within 1 of ⌊83/2⌋= 22 and strictly surpasses the superad-
ditive bounds F(4) + F(4) = 16 and F(1) + F(7) = 18, as well as the rectangular block bound
2 · 2 · 4 = 16.
All eight explicit witnesses (witness1 through witness8) are embedded directly in
GowersLongV2.lean and veriﬁed inside Lean’s trusted kernel via by decide, using zero
native_decide and zero Classical.choice.
Notably, during development of v2, our
pure-kernel decide check caught and eliminated a non-comparable pair in an initial draft
transcription of witness5, replacing it with the certiﬁed 10-element sequence
(2, 1, 1), (3, 2, 1), (1, 3, 2), (2, 4, 2), (4, 1, 3), (5, 2, 3), (1, 5, 4), (3, 3, 5), (4, 4, 5), (5, 5, 5).
5
Formal Veriﬁcation Architecture, Epistemic Boundary, and
Reproducibility
5.1
Standalone Lean 4.36.0 Kernel (28 Public Theorems)
The ﬁle lean/GowersLongV2.lean (1,224 lines) compiles cleanly under Lean 4.36.0 with
-DwarningAsError=true, zero external dependencies (Mathlib-free), zero sorry, zero native
6


F(7) Subproblems
(Cubes / Cases)
F(7) Proof Steps
(x 10^4 lemmas)
Unchecked Cases
(+1 offset for log)
Lean 4 Theorems
(+1 offset for log)
100
101
102
103
104
105
Count (log scale)
471
~70M
18
0
2
4.78M
0
28
(a) Architectural & verification upgrade (v1 vs. v2)
v1 (Cube-and-Conquer DRUP)
v2 (Normalized Pure-RUP LRAT + Lean 4)
1
4
7
10
13
16
19
21
Sequence position i ∈{1, …, 21}
1
2
3
4
5
6
7
8
Coordinate value in {1, …, 8}
(b) Certified F(8) ≥21 witness coordinate trajectories
xi coordinate
yi coordinate
zi coordinate
Figure 2: Certiﬁcation upgrade and F(8) ≥21 witness geometry. (a) Log-scale architec-
tural comparison between v1 and v2: subproblems drop 235.5× (471 →2), proof steps drop
14.6× (∼70M →4.78M), unchecked cases drop from 18 to 0, and standalone Lean 4 theorems
rise from 0 to 28. (b) Coordinate trajectories (xi, yi, zi) of our certiﬁed 21-element witness for
F(8) ≥21, illustrating interleaved non-monotone single coordinates maintaining strict 2-of-3
increase across all
(21
2
) = 210 pairs.
Table 3: Exact certiﬁed values F(1) . . . F(7) and new kernel-certiﬁed lower bound F(8) ≥21.
n
Certiﬁed F(n)
⌊n3/2⌋
F(n)/n3/2
Lower Bound Proof
Upper Bound Proof
1
1
1
1.000
Lean F1_lb (decide)
Lean gowers_long_proj_ub (12 = 1)
2
2
2
0.707
Lean F2_lb (decide)
Gowers–Long [1]
3
4
5
0.770
Lean F3_lb (decide)
Gowers–Long [1]
4
8
8
1.000
Lean F4_lb (decide)
Gowers–Long [1]
5
10
11
0.894
Lean F5_lb (decide)
Lean + 2 pure-RUP LRAT (1,915 steps)
6
14
14
0.953
Lean F6_lb (decide)
Lean + 2 pure-RUP LRAT (56,902 steps)
7
17
18
0.918
Lean F7_lb (decide)
Lean + 2 pure-RUP LRAT (4,784,188 steps)
8
≥21
22
≥0.928
Lean F8_lb (decide)
Open (F(8) ∈{21, 22, . . . })
_decide, and zero custom axioms. Running lean/AuditAxioms.lean (AUDIT_EXIT=0) conﬁrms
that every one of the 28 public theorems depends exclusively on Lean’s standard core axioms
[propext, Classical.choice, Quot.sound], and 13 of the 28 theorems—lt2_irrefl, lt2_
asymm, fiber_indicator_sound, sinz_atmost_sound, checkList2Inc_sound, and all eight
lower-bound witnesses F1_lb–F8_lb—depend only on [propext, Quot.sound] (constructive,
zero Classical.choice). Table 4 indexes all 28 theorems in exact sequential order.
5.2
Direct Lean Execution, Zero-Float Independent Veriﬁer, and Red-Team
Suite
Our veriﬁcation architecture layers three complementary checks:
1. Direct execution of Lean-proved verifyLrat: lean/CheckLrat.lean invokes Gowers
LongV2.verifyLrat directly on both F(5) ≤10 DIMACS/LRAT pairs (f5_m11_caseA and
f5_m11_caseB, 1,915 steps), exiting with LEAN_VERIFIED_LRAT_PASS and CHECKLRAT_EXIT
=0.
2. AST-audited zero-ﬂoat Python veriﬁer (scripts/verify_gowers_long_v2.py):
Strictly integer and Boolean arithmetic only (ZERO_FLOAT_AST_CLEAN, 0 ﬂoat literals, 0
true-division / operators, 0 ﬂoating-point library imports). It independently: (a) veriﬁes
all 8 witnesses F(1) . . . F(8); (b) reconstructs all pairwise non-comparability and (x, y)-ﬁber
clauses from scratch, maps every Sinz sequential-counter auxiliary variable to its canonical
7


Table 4:
Complete inventory of the 28 standalone Mathlib-free Lean 4.36.0 theorems in
GowersLongV2.lean.
#
Lean Theorem
Mathematical / Veriﬁcation Statement
Axioms
1–2
lt2_irrefl, lt2_asymm
Irreﬂexivity & asymmetry of <2
p, Q
3–5
inc2_no_cyclic_triple, inc2_proj_injective, gowers_long_proj_ub
No 3-cycles; 3 injective proj.; F(n) ≤n2
p, C, Q
6–8
perm_preserves_inc2, rev_preserves_inc2, lt2_mono_left_right
S3 × Z/2Z symmetries & monotonicity
p, C, Q
9–10
normalize_endpoints, double_endpoint_normalization
Endpoint & Double-Endpoint Normalization
p, C, Q
11–14
gowers_long_superadd/supermult/rect_lb/square_lb
F(n1+n2), F(n1n2), pqr, F(k2) ≥k3
p, C, Q
15–16
checkRupHints_sound, verifyLrat_sound
End-to-end pure-RUP LRAT checker soundness
p, C, Q
17–19
encoding_clauses_sound, fiber_indicator_sound, sinz_atmost_sound
Soundness of all 4 CNF clause families
p,(C),Q
20
checkList2Inc_sound
Soundness of decidable witness veriﬁer
p, Q
21–28
F1_lb . . . F8_lb
Kernel decide witnesses F(1) . . . F(8) ≥21
p, Q
Axiom key: p=propext, C=Classical.choice, Q=Quot.sound. Zero sorry, zero native_decide, zero custom axioms.
(i, j) register and checks every cardinality clause against the four Lean-certiﬁed Sinz axioms
(Lean Theorem 19), and audits every cyclic-triple clause directly on coordinates; and (c) exe-
cutes an O(1)-lookup implementation of the exact GowersLongV2.verifyLrat speciﬁcation
across all 4,843,005 pure-RUP LRAT steps for F(5), F(6), and F(7) (0 failures, 0 timeouts).
3. Live adversarial red-team battery (24/24 rejected): The veriﬁer executes 24 live attack
tests—corrupted witnesses, out-of-range coordinates, swapped pairs, 3-cycle witnesses, forged
pair/ﬁber/Sinz/cyclic CNF clauses, missing overﬂow clauses, case-mismatched CNFs, trun-
cated LRAT proofs, RAT negative-hint injection, unknown/deleted hints, non-unit hints, du-
plicate clause-ID overwrites, non-empty terminal clauses, and AST ﬂoat/division smuggling—
and conﬁrms 24/24 rejections.
The deterministic veriﬁcation certiﬁcate (results/verification_certificate.json) car-
ries cryptographic master digest:
master_sha256:
0174b706f634bfc1cc894ae5cc48218f6d68c0c56edebf0d5c6640c3d46e0fb7
5.3
Explicit Epistemic Boundary
To maintain complete methodological transparency, we separate what is formally kernel-checked
from what relies on independent zero-ﬂoat execution:
• 100% Lean 4 kernel-proved: All 28 theorems in GowersLongV2.lean, including the exact
lower bounds F(1) ≥1 through F(8) ≥21, Double-Endpoint Normalization, all four alge-
braic families, all four CNF clause-family soundness theorems, and the soundness theorem
verifyLrat_sound.
• Directly executed by Lean-proved verifyLrat (VM/IO): Both complete F(5) ≤10
pure-RUP LRAT refutations (1,915 steps) are executed directly by GowersLongV2.verif
yLrat via lean –run in CheckLrat.lean (using IO DIMACS/LRAT parsers rather than
kernel decide).
• 100% veriﬁed by AST-clean zero-ﬂoat Python implementing verifyLrat: All
six CNF semantic audits (bridging Lean’s abstract sinz_atmost_sound and clause-family
theorems to the concrete DIMACS ﬁles, rather than a single monolithic Lean kernel proof
of ¬∃s, Is2Inc(7, 18, s)) and all 4,843,005 pure-RUP LRAT steps for F(5) ≤10, F(6) ≤14,
and F(7) ≤17 (0 timeouts, 0 unchecked steps). The F(5) and F(6) LRAT certiﬁcates are
committed directly in the public MIT repository and veriﬁed live on every GitHub Actions CI
run; because the raw F(7) LRAT certiﬁcates are 586 MB (Case A) and 964 MB (Case B), their
committed DIMACS CNFs, exact SHA-256 digests, deterministic CaDiCaL 1.9.5 regenerator
(scripts/generate_lrat_proofs.py: ∼4 min CaDiCaL Phase-2 LRAT solving and
∼10.1 min total end-to-end including Phase 1, trimming, and Python veriﬁcation on a
single CPU core), and compressed v1.0.0 GitHub Release assets are provided for immediate
independent re-checking.
8


• Open problem status: Nothing in this paper proves or refutes Gowers–Long Conjecture 1.8
(F(n) ≤n3/2) for general n, nor determines whether F(8) = 21 or F(8) ≥22.
Acknowledgments and AI-Assistance Disclosure
This work is authored by Lluis Eriksson under the AIRR Foundation governance framework
(AIRR-FOUNDER-1.0).
Manuscript text is licensed CC-BY-4.0, metadata and data CC0-1.0,
and code/Lean formalizations MIT. Substantial AI assistance (Google Antigravity) was used
in proof engineering, Lean 4 formalization, SAT/LRAT pipeline construction, independent ver-
iﬁcation tooling, and manuscript preparation; all mathematical statements, formal proofs, and
artifacts were machine-veriﬁed by the Lean 4.36.0 kernel, CaDiCaL 1.9.5 LRAT traces, and the
standalone zero-ﬂoat veriﬁer.
References
[1] W. T. Gowers and J. Long, Partial orders and higher-dimensional generalizations of the
Erdős–Szekeres theorem, Discrete Analysis, 2021:20, 44 pp., 2021.
[2] C. Sinz, Towards an optimal CNF encoding of Boolean cardinality constraints, in Principles
and Practice of Constraint Programming (CP 2005), LNCS 3709, pp. 827–831, Springer,
2005.
[3] L. Cruz-Filipe, M. J. H. Heule, W. A. Hunt, M. Kaufmann, and P. Schneider-Kamp, Eﬃcient
certiﬁed RAT veriﬁcation, in Automated Deduction – CADE 26, LNCS 10395, pp. 220–236,
Springer, 2017.
[4] A. Biere, T. Faller, K. Fazekas, M. Fleury, N. Froleyks, and F. Pollitt, CaDiCaL 2.0 (and
1.9.x native LRAT proof generation), in Computer Aided Veriﬁcation (CAV 2024), LNCS
14681, pp. 133–152, Springer, 2024.
[5] L. Eriksson, Exact values F(6) = 14 and F(7) = 17 for a function of Gowers and Long
(version 1), AIRR.SCIENCE, Record ARR-2026-2HHHW35HE98QVA5B v1, October 2026.
9
