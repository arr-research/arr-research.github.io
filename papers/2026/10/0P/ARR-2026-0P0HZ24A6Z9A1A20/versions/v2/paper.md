# Small-Difference Diameter Compression, Complete Pure-RUP LRAT Certification of m(N,3) (N <= 15) and m(N,4) (N <= 11) in Z, and Standalone Lean 4 Verification for Green's Problem 37

Small-Diﬀerence Diameter Compression, Complete
Pure-RUP LRAT Certiﬁcation of m(N, 3) (N ≤15) and
m(N, 4) (N ≤11) in Z, and Standalone Lean 4
Veriﬁcation for Green’s Problem 37
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
For positive integers N and k ≥2, let m(N, k) denote the minimum cardinality of a ﬁnite set
A ⊂Z containing, for every common diﬀerence d ∈{1, . . . , N}, a k-term arithmetic progression
{a, a + d, . . . , a + (k −1)d} ⊆A (Green’s Problem 37, equivalent via Green–Ruzsa to the
arithmetic Kakeya conjecture). Version 1 (ARR-2026-0P0HZ24A6Z9A1A20 v1) backed m(N, 3)
with unveriﬁed Go DRUP runs only for N ≤10, relied on uncertiﬁed OR-Tools CP-SAT runs
for k = 3, N ≥11 and all k = 4, and checked witnesses via compiler-trusted native_decide
with no formal link to the mathematical deﬁnition.
In this major version 2 upgrade focused exclusively on Green’s Problem 37, we establish:
1. Pair-Counting Lower Bound and Sharpened Upper Bound (Lean 4):
2(k −
1)N ≤|A|(|A| −1) for every (N, k)-covering list A ⊂Z (k ≥2), giving m(N, k) ≥
⌈(1 +
√
1 + 8(k −1)N)/2⌉, alongside m(N, k) ≤(k −1)N + 1 (sharpening kN + 1 in
formal-conjectures).
2. Small-Diﬀerence Diameter Compression (Lean 4): Every gap-compressed (N, k)-
covering set B of size s ≥k satisﬁes diam(B) ≤Dk(N, s), where Dk(N, k) = k −1 and
Dk(N, t+1) = Dk(N, t)+min(N, ⌊Dk(N, t)/(k−1)⌋+1). This cuts v1’s Z-reduction window
N(s−1) by ≥2× (e.g., 130 →65) and yields zero-SAT exact lower bounds for k = 3, N ≤4
and k = 4, N ≤3, plus non-tight arithmetic bounds m(4, 4) ≥8 and m(5, 4) ≥9.
3. Complete Pure-RUP LRAT Certiﬁcation in Z (3,636,326 Steps, 0 Timeouts):
Using compressed windows W = Dk(N, s) and gap-preserving reﬂection symmetry breaking,
we generate and independently verify 12 native CaDiCaL 1.9.5 pure-RUP LRAT refutations
certifying all exact m(N, 3) (N ≤15, including the non-window optimum m(15, 3) = 12 of
diameter 35 > 30) and all exact m(N, 4) (N ≤11) across all ﬁnite subsets of Z (0 timeouts,
0 RAT steps).
4. Standalone Lean 4.36.0 Kernel (73 Theorems, Zero native_decide) and Extended
Witnesses (N ≤30): Our Mathlib-free formalization (Green37V2.lean, 2,097 lines,
-DwarningAsError=true, zero sorry, zero custom axioms) proves all structural theorems,
pure-RUP LRAT checker soundness (verifyLrat_sound), all four CNF clause families,
and pure-kernel decide witnesses for k = 3 (N = 1 . . . 30; new records m(28, 3) ≤18,
m(29, 3), m(30, 3) ≤19) and k = 4 (N = 1 . . . 20).
Green37V2.verifyLrat executes directly on six Z-proofs (5,370 steps); an AST-clean zero-
ﬂoat Python veriﬁer audits all 12 CNFs, veriﬁes all 3,636,326 LRAT steps, and rejects 24/24
red-team attacks. Asymptotic growth of m(N, k) and exact values for k = 3, N ≥16 and
k = 4, N ≥12 remain open.
Keywords: Green’s Problem 37; arithmetic Kakeya; arithmetic progressions; diameter compres-
sion; LRAT proof certiﬁcates; Lean 4 formal veriﬁcation.
Subject: Combinatorics
Code & Artifacts: https://github.com/lluiseriksson/green-problem-37-certified-v2
1
AIRR.SCIENCE  ·  ARR-2026-0P0HZ24A6Z9A1A20 v2  [Combinatorics]  4 Dec 2026


1
Introduction and Summary of Upgrade from v1
Problem 37 in Ben Green’s list of 100 open problems [1] asks for the asymptotic growth of the
minimum cardinality m(N, k) of a ﬁnite set A ⊂Z (equivalently A ⊂N by translation) containing,
for every d ∈{1, . . . , N}, a k-term arithmetic progression a, a + d, . . . , a + (k −1)d ∈A. Green
and Ruzsa [2] showed that the conjectural bound m(N, k) ≫k N1−ck with ck →0 is equivalent to
the arithmetic Kakeya conjecture of Katz and Tao. In Google DeepMind’s formal-conjectures
repository (GreensOpenProblems/37.lean), only the elementary upper bound m(N, k) ≤kN + 1
is recorded alongside the open conjecture.
Version 1 of this record (ARR-2026-0P0HZ24A6Z9A1A20 v1, October 2026) [6] initiated a com-
putational tabulation of m(N, 3) and m(N, 4), but carried ﬁve major methodological limitations:
1. Its ﬁnite-window reduction diam(A) ≤N(|A| −1) produced prohibitively wide windows (W =
99 for N = 11, s = 10; W = 130 for N = 13, s = 11), so Glucose 4 / Go DRUP runs failed or
timed out for all k = 3, N ≥11 in Z and were never even attempted for k = 4.
2. Consequently, all exact claims for k = 3, N = 11 . . . 17 and k = 4, N = 1 . . . 11 rested solely on
uncertiﬁed OR-Tools CP-SAT solver status.
3. Its Lean 4 ﬁle relied on compiler-trusted native_decide and contained no formal theorem
connecting the Boolean witness checker to the mathematical deﬁnition of m(N, k), nor any
Lean formalization of gap compression, monotonicity, CNF soundness, or proof checking.
4. Version 1 mixed Problem 37 with a non-novel reproduction of published Problem 27 tables;
version 2 focuses 100% on Green’s Problem 37 to form a cohesive, self-contained monograph.
5. Certiﬁed upper-bound witnesses for k = 3 stopped at N = 27.
Table 1 summarizes the complete quantitative upgrade achieved in version 2.
Table 1: Quantitative comparison between v1 and v2 of ARR-2026-0P0HZ24A6Z9A1A20.
Metric
Version 1 (Oct 2026)
Version 2 (This Work)
Exact Z-reduction diameter bound
N(s −1) (informal)
Dk(N, s) (≥2× tighter, Lean 4 Thm 8)
Exact certiﬁed m(N, 3) in Z
N ≤10 (unveriﬁed Go DRUP)
N ≤15 (pure-RUP LRAT + Lean 4, incl. N=15)
Exact certiﬁed m(N, 4) in Z
None (CP-SAT only)
N ≤11 (pure-RUP LRAT + Lean 4, all NEW)
Proof format & timeouts
Unhinted DRUP, Go checker, timeouts
Native pure-RUP LRAT (3,636,326 steps, 0 timeouts)
Lean 4 theoretical theorems
0 (unlinked native_decide only)
26 structural/soundness + 47 kernel decide (73 total)
Lean-executed LRAT proofs
0
6 complete Z-proofs (5,370 steps via CheckLrat)
Certiﬁed k = 3 witnesses
N ≤27 (native_decide)
N ≤30 (pure-kernel decide, new N=28 . . . 30)
Adversarial red-team suite
4 ad-hoc checks on N = 8
24/24 live attacks rejected, ZERO_FLOAT_AST_CLEAN
2
Structural Theorems and Small-Diﬀerence Diameter Compres-
sion
Every mathematical theorem in this section is formally proved from ﬁrst principles in our stan-
dalone Mathlib-free Lean 4.36.0 module lean/Green37V2.lean (2,097 lines, Section 5).
Deﬁnition 2.1 ((N, k)-AP-Covering Set). For N, k
∈
N, a ﬁnite list A
⊂
Z satisﬁes
IsAPCovering(N, k, A) if for every 1 ≤d ≤N there exists a ∈Z such that a + jd ∈A for
all 0 ≤j < k. Deﬁne
m(N, k) := min
{|A| : A ⊂Z strictly sorted, IsAPCovering(N, k, A)
}.
Proposition 2.2 (Symmetries, Monotonicity, and Elementary Bounds; Lean Theorems 1–5). For
all N, N1, N2 ≥1 and k ≥2:
1. Monotonicity: N1 ≤N2 =⇒m(N1, k) ≤m(N2, k) (ap _c ov er in g_ mo no ).
2. Aﬃne invariance:
Both translation x
7→
x + c and reﬂection x
7→
M −x preserve
IsAPCovering(N, k, ·) and cardinality (ap _t ra ns la te , ap _r ef le ct ).
2


3. Sharpened elementary upper bound: m(N, k) ≤(k −1)N + 1 (ap _t ri vi al _u b ), realized by
{0, 1, . . . , (k −1)N} (strictly sharpening the kN + 1 bound in Gr ee ns Op en Pr ob le ms /37.
le an ; tight at N = 1 and strict for N ≥2).
4. Universal pair-counting lower bound (ap_pair_counting_lb): For every ﬁnite list A ⊂Z
satisfying IsAPCovering(N, k, A),
2(k −1)N ≤|A|(|A| −1),
hence
m(N, k) ≥
⌈
1 +
√
1 + 8(k −1)N
2
⌉
.
Proof. For (4), each d ∈{1, . . . , N} supplies a k-AP ad, ad +d, . . . , ad +(k −1)d ∈A, yielding k −1
ordered index pairs (p, q) with A[q]−A[p] = +d and k−1 reversed pairs (q, p) with A[p]−A[q] = −d.
Because the signed diﬀerence uniquely recovers both d and the orientation, and the ﬁrst element
value uniquely recovers the step index j ∈{0, . . . , k −2} within the chosen progression for d, all
2(k −1)N ordered pairs are pairwise distinct oﬀ-diagonal elements of {0, . . . , |A| −1}2, which has
size |A|(|A| −1).
2.1
Exact Gap Compression and the Small-Diﬀerence Diameter Bound
Lemma 2.3 (Exact Gap Compression in Z; Lean Theorems 6–7). For every N ≥1, k ≥1,
and non-empty strictly sorted list A ⊂Z satisfying IsAPCovering(N, k, A), there exists a strictly
sorted list B ⊂Z with |B| = |A|, min B = 0, IsAPCovering(N, k, B), and every consecutive gap
bi+1 −bi ≤N.
Proof. Whenever two consecutive elements satisfy bi+1 −bi > N, no k-AP of common diﬀerence
d ≤N can straddle the gap (bi, bi+1), so every required progression lies wholly in L = B ∩(−∞, bi]
or wholly in R = B ∩[bi+1, ∞). Translating R down by δ = bi+1 −bi −1 ≥N > 0 preserves strict
order, cardinality, and IsAPCovering(N, k, ·) while strictly decreasing diam(B) by δ (gap_comp
ression_step). Strong induction on diameter followed by translating min B to 0 completes the
proof (gap_compression).
Lemma 2.3 alone only gives diam(B) ≤N(|B| −1). We now prove a sharp reﬁnement that
exploits the small common diﬀerences d = 1, 2, . . . , N simultaneously.
Theorem 2.4 (Small-Diﬀerence Diameter Compression; Lean Theorem 8). For N ≥1 and k ≥2,
deﬁne the recursive diameter bound Dk(N, s) by Dk(N, s) = s −1 for s ≤k, and for s ≥k:
Dk(N, s + 1) := Dk(N, s) + min
(
N,
⌊Dk(N, s)
k −1
⌋
+ 1
)
.
Then every strictly sorted, gap-compressed (N, k)-covering set B ⊂Z of cardinality s = |B| ≥k
satisﬁes
diam(B) = max B −min B ≤Dk(N, s).
Proof. Let g1, . . . , gs−1 ∈{1, . . . , N} be the consecutive gaps of B, and let g(1) ≤g(2) ≤· · · ≤
g(s−1) ≤N be their non-decreasing rearrangement, so diam(B) = ∑s−1
i=1 g(i).
Key observation: For any d ∈{1, . . . , N}, let a, a + d, . . . , a + (k −1)d ∈B be a k-AP of
diﬀerence d. Every consecutive gap of B falling inside [a, a + (k −1)d] must lie within one sub-
interval [a + jd, a + (j + 1)d] of length d, so every such gap satisﬁes gi ≤d; moreover, their total
sum is exactly (k −1)d. Consequently,
∑
i:g(i)≤d
g(i) ≥(k −1)d
for every 1 ≤d ≤N.
(1)
Now suppose that for some 0 ≤t < s−1 and 1 ≤d ≤N, the preﬁx sum satisﬁes St := ∑t
i=1 g(i) <
(k−1)d. We claim that g(t+1) ≤d. Indeed, if g(t+1) > d, then by monotonicity of g(i) every gap ≤d
lies strictly among the ﬁrst t sorted gaps, giving ∑
i:g(i)≤d g(i) ≤St < (k −1)d, contradicting (1).
Applying this claim iteratively:
3


• For d = 1, induction on t = 0, . . . , k −2 yields g(1) = · · · = g(k−1) = 1, hence Sk−1 ≤k −1 =
Dk(N, k).
• Given St ≤At for t ≥k −1, set d := ⌊At/(k −1)⌋+ 1. Then (k −1)d = (k −1)⌊At/(k −1)⌋+
(k −1) > At ≥St. If d ≤N, the claim forces g(t+1) ≤d; in all cases g(t+1) ≤N by Lemma 2.3.
Hence g(t+1) ≤min(N, d) and St+1 ≤At + min(N, ⌊At/(k −1)⌋+ 1).
After s −k steps, diam(B) = Ss−1 ≤Dk(N, s).
Corollary 2.5 (Zero-SAT Pure-Arithmetic Obstructions for All Sizes ≤s; Lean Theorems 9–18).
If N ≥1, k ≥2, and Dk(N, s) < (k −1)N, then (by monotonicity of Dk(N, ·) in s, proved
in di am Bo un d_ mo no , and |A| ≥k) no strictly sorted (N, k)-covering set of size |A| ≤s exists
anywhere in Z. Pure arithmetic in Lean 4 (without invoking any SAT solver) immediately certiﬁes:
• Exact zero-SAT lower bounds (k = 3, N ≤4 and k = 4, N ≤3): m(1, 3) ≥3, m(2, 3) ≥4
(pair counting); m(3, 3) ≥5 (D3(3, 4) = 4 < 6); m(4, 3) ≥6 (D3(4, 5) = 7 < 8); m(1, 4) ≥4;
m(2, 4) ≥6 (D4(2, 5) = 5 < 6); m(3, 4) ≥7 (D4(3, 6) = 7 < 9).
• Non-tight zero-SAT arithmetic lower bounds (sharpened to exact values via LRAT): m(4, 4) ≥8
(D4(4, 7) = 10 < 12, exact 9) and m(5, 4) ≥9 (D4(5, 8) = 14 < 15, exact 10).
Finally, combining Lemma 2.3, Theorem 2.4, and monotonicity of Dk(N, ·) with gap-preserving
reﬂection across max B followed by list reversal (reflection_symmetry_break, Lean Theorem 19)
shows that any strictly sorted (N, k)-covering set of size ≤s in Z normalizes to a strictly sorted
subset C ⊆{0, . . . , W} with W = Dk(N, s), min C = 0, all consecutive gaps ≤N (SmallGaps N
C), and its d = N progression starting at some a satisfying 2a + (k −1)N ≤W.
3
Exact Z-Reduction CNF Encoding and Pure-RUP LRAT Cer-
tiﬁcation
To decide whether there exists an (N, k)-covering set A ⊂Z of size |A| ≤s, Theorem 2.4 (with
monotonicity of Dk(N, ·)) and Lean Theorem 19 (reflection_symmetry_break) reduce the entire
inﬁnite problem over Z to a compact ﬁnite DIMACS CNF Φ(N, k, s) over positions {0, . . . , W}
where W = Dk(N, s).
3.1
Four Formally Certiﬁed CNF Clause Families
Let Boolean variables x0, x1, . . . , xW (DIMACS variables 1, . . . , W + 1) encode membership in
C ⊆{0, . . . , W}:
1. Unit-expanded anchor x0 = 1 (Lean Theorem 22, unit_expand_sound): We introduce
one fresh auxiliary variable u and emit the two binary clauses (x0 ∨u) and (x0 ∨¬u) (and iden-
tically for any single-start d = N progression). Expanding unit clauses to binary pairs prevents
CaDiCaL 1.9.5 from interleaving online derived unit IDs during clause loading, guaranteeing
contiguous original clause IDs 1, . . . , M while remaining trivially sound for any truth value of
u.
2. AP-coverage clauses (Lean Thms. 19 & 23, ap_coverage_clauses_sound): For each
d ∈{1, . . . , N} and valid start 0 ≤a ≤amax(d)—where amax(d) = W −(k −1)d for d < N
and amax(N) = ⌊(W −(k −1)N)/2⌋—we introduce an indicator variable yd,a with clauses
(¬yd,a ∨xa+jd) (0 ≤j < k) and the disjunction ∨amax(d)
a=0
yd,a (both indicator implications and
positive disjunction are formally proved sound in Lean Theorem 23).
3. Gap-compression clauses (Lean Thms. 7, 19 & 24, gap_clauses_sound): Whenever
W > N, we deﬁne suﬃx-existence variables ti ↔(xi ∨ti+1) (tW ↔xW ) and emit (¬xa ∨
¬ta+N+1 ∨∨a+N
j=a+1 xj) for 0 ≤a < W −N (all three clause types—interior Tseitin, boundary
tW ↔xW , and gap-jump clauses—are formally proved sound in Lean Theorem 24).
4. Sinz cardinality counter (Lean Thm. 25, sinz_atmost_sound): Since x0 = 1, |C| ≤s is
equivalent to AtMost(x1, . . . , xW ; s −1), encoded via Sinz’s sequential counter [3].
4


Table 2: All 12 exact Z-reduction native pure-RUP LRAT certiﬁcates for Green’s Problem 37.
Combined with monotonicity (Lean Thm 1) and zero-SAT obstructions (Cor. 2.5), these 12 proofs
certify m(N, 3) for all N ≤15 and m(N, 4) for all N ≤11 across all ﬁnite subsets of Z.
k
N
s (UNSAT)
Proves
W=Dk
v1 N(s−1)
Clauses
Trimmed LRAT
Empty ID
Solve
Verify
3
5
6
m(5, 3) ≥7
11
25
197
20
218
0.00 s
0.00 s∗
3
6
7
m(6..8, 3) ≥8
17
36
398
417
917
0.01 s
0.01 s∗
3
9
8
m(9, 3) ≥9
26
63
833
1,765
2,825
0.03 s
0.05 s∗
3
10
9
m(10, 3) ≥10
36
80
1,372
25,922
31,170
0.58 s
0.92 s
3
11
10
m(11..12, 3) ≥11
48
99
2,110
202,648
246,790
7.57 s
10.20 s
3
13
11
m(13..15, 3) ≥12
65
130
3,377
1,467,404
1,892,494
120.37 s
133.34 s
4
4
8
m(4, 4) ≥9
14
28
274
126
426
0.02 s
0.07 s∗
4
5
9
m(5, 4) ≥10
19
40
471
453
954
0.01 s
0.01 s∗
4
6
10
m(6..7, 4) ≥11
25
54
755
2,589
3,904
0.05 s
0.06 s∗
4
8
12
m(8, 4) ≥13
42
88
1,782
83,907
97,482
2.97 s
4.11 s
4
9
13
m(9, 4) ≥14
53
108
2,581
388,037
474,764
23.68 s
30.73 s
4
10
14
m(10..11, 4) ≥15
65
130
3,563
1,463,038
1,874,181
113.82 s
122.89 s
∗All six starred proofs (5,370 steps total) are also executed directly by Lean-proved Green37V2.verifyLrat (CheckLrat.lean).
5
10
15
20
25
30
Maximum common difference N
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0
Minimum covering size m(N, 3)
(a) Exact m(N, 3) (N ≤15) and certified UBs (N ≤30)
Pair-counting LB 1 + √1 + 16N
2
 (Lean Thm 5)
Exact certified m(N, 3) in ℤ (N = 1…15)
N = 15: non-window optimum (diam = 35 > 30)
Kernel-certified UBs (N = 16…30, new N = 28…30)
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0
Maximum common difference N
5
10
15
20
25
Minimum covering size m(N, 4)
(b) Exact m(N, 4) (N ≤11) and certified UBs (N ≤20)
Pair-counting LB 1 + √1 + 24N
2
 (Lean Thm 5)
Exact certified m(N, 4) in ℤ (N = 1…11, all NEW)
Kernel-certified UBs (N = 12…20)
Figure 1: Exact certiﬁed values in Z and kernel-checked upper bounds for Green’s
Problem 37. (a) k = 3: exact certiﬁed m(N, 3) for N = 1 . . . 15 (highlighting the non-window
optimum m(15, 3) = 12 of diameter 35 > 30), kernel-certiﬁed upper bounds for N = 16 . . . 30
(extending v1 with new records N = 28 . . . 30), and the Lean-proved pair-counting lower bound.
(b) k = 4: all 11 exact values m(N, 4) (N = 1 . . . 11, all newly LRAT-certiﬁed in Z) and kernel-
certiﬁed upper bounds through N = 20.
3.2
Complete Native Pure-RUP LRAT Certiﬁcation Across All Step-Up
Points
Because m(N, k) is monotone non-decreasing in N (Proposition 2.2(1)), certifying all exact values
of m(N, 3) for N ≤15 and m(N, 4) for N ≤11 in Z requires LRAT unsatisﬁability certiﬁcates
only at the step-up points where m(N, k) > m(N −1, k) and Dk(N, s) ≥(k −1)N (6 instances for
k = 3 and 6 instances for k = 4).
Using CaDiCaL 1.9.5 [5] in native text LRAT mode (lrat=1, binary=0), we generated,
backward-trimmed from the empty clause ⊥, and 100% independently veriﬁed pure-RUP LRAT
refutations [4] for all 12 instances. Table 2 details every instance: total veriﬁed volume is 3,636,326
trimmed pure-RUP steps with zero timeouts and zero RAT steps.
5


k=3
N=6
k=3
N=9
k=3
N=10
k=3
N=11
k=3
N=13
k=4
N=6
k=4
N=8
k=4
N=9
k=4
N=10
0
20
40
60
80
100
120
140
160
Exact ℤ-reduction window width W
36
63
80
99
130
54
88
108
130
17
26
36
48
65
25
42
53
65
(a) Exact ℤ-window compression ( ≥2 × reduction)
v1 Gap-Compression N(s −1)
v2 Small-Diff. Compression Dk(N, s) (Lean Thm 8)
10
20
30
40
50
60
70
Certified ℤ-reduction window width W = Dk(N, s)
101
102
103
104
105
106
107
Trimmed pure-RUP LRAT steps (log scale)
N=5
N=6
N=9
N=10
N=11
k=3,N=13
1.47M
N=4
N=6
N=8
N=9
k=4,N=10
1.46M
(b) Pure-RUP LRAT proof complexity (3.64M steps, 0 timeouts)
k = 3 step-up LRAT proofs (N = 5, 6, 9, 10, 11, 13)
k = 4 step-up LRAT proofs (N = 4, 5, 6, 8, 9, 10)
Figure 2: Small-Diﬀerence Diameter Compression and LRAT proof scaling. (a) Compar-
ison between v1’s gap-compression window N(s−1) and v2’s Lean-proved Dk(N, s) (Theorem 2.4),
achieving a ≥2× reduction across every non-trivial step-up point. (b) Trimmed pure-RUP LRAT
proof step counts vs. W = Dk(N, s) across all 12 step-up certiﬁcates (3,636,326 steps total, zero
timeouts).
Table 3: Certiﬁed exact values m(N, 3) in Z (N = 1 . . . 15) and pure-kernel decide upper bounds
(N = 16 . . . 30). Monotonicity from m(15, 3) = 12 also forces m(N, 3) ≥12 for all N ≥16.
N
m(N, 3)
Diam.
LB Cert.
N
m(N, 3)
Diam.
LB Cert.
N
Bound
Diam.
Status
1
3
2
Lean (Pair)
11
11
22
LRAT (Z)
21
12–15
42
Kernel UB
2
4
4
Lean (Pair)
12
11
24
Mono (N=11)
22
12–16
44
Kernel UB
3
5
6
Lean (D3)
13
12
26
LRAT (Z)
23
12–16
46
Kernel UB
4
6
8
Lean (D3)
14
12
28
Mono (N=13)
24
12–17
48
Kernel UB
5
7
10
Lean+LRAT
15
12
35
Mono (N=13)
25
12–17
50
Kernel UB
6
8
12
Lean+LRAT
16
12–13
32
Kernel UB
26
12–17
52
Kernel UB
7
8
14
Mono (N=6)
17
12–13
34
Kernel UB
27
12–18
54
Kernel UB
8
8
16
Mono (N=6)
18
12–14
36
Kernel UB
28
12–18
56
NEW Kernel UB
9
9
18
Lean+LRAT
19
12–14
38
Kernel UB
29
12–19
60
NEW (via N=30)
10
10
20
LRAT (Z)
20
12–15
40
Kernel UB
30
12–19
60
NEW Kernel UB
4
Certiﬁed Exact Tables and New Extended Witnesses (N ≤30)
Combining our pure-kernel decide witnesses (connected directly to IsAPCovering via Lean The-
orem 26, checkCovers_sound) with Corollary 2.5, Table 2, and monotonicity establishes the
complete certiﬁed tables in Table 3 (k = 3) and Table 4 (k = 4).
Theorem 4.1 (New Extended k = 3 Upper-Bound Witnesses for N = 28, 29, 30; Lean Theorems
54–55). The following explicit integer sets are certiﬁed inside the Lean 4.36.0 kernel via pure
decide (zero native_decide) to satisfy IsAPCovering(N, 3, ·):
W28 = {0, 2, 3, 6, 7, 8, 12, 14, 16, 25, 26, 28, 29, 44, 46, 50, 52, 56},
|W28| = 18 =⇒m(28, 3) ≤18,
W30 = {0, 2, 10, 14, 18, 26, 27, 29, 30, 31, 34, 36, 37, 44, 48, 52, 54, 58, 60},
|W30| = 19 =⇒m(29, 3) ≤m(30, 3) ≤19.
In addition, the non-window optimum W15 = {0, 5, 10, 12, 13, 14, 17, 20, 24, 26, 28, 35} (|W15| = 12,
diameter 35 > 2 · 15) together with our LRAT refutation of (k = 3, N = 13, s = 11) in Z and
monotonicity (Lean Theorem 1) rigorously certiﬁes m(15, 3) = 12 in all of Z.
6


Table 4: Certiﬁed exact values m(N, 4) in Z (N = 1 . . . 11, all newly LRAT-certiﬁed) and pure-
kernel decide upper bounds (N = 12 . . . 20).
N
m(N, 4)
Diam.
LB Cert. in Z
N
Certiﬁed Bound
Diam.
Status
1
4
3
Lean (Direct)
11
15 (exact!)
33
NEW Mono (N=10)
2
6
6
Lean (D4)
12
15–16
36
Kernel UB
3
7
9
Lean (D4)
13
15–17
42
Kernel UB (via N=14)
4
9
12
NEW Lean+LRAT
14
15–17
42
Kernel UB
5
10
15
NEW Lean+LRAT
15
15–18
45
Kernel UB
6
11
18
NEW Lean+LRAT
16
15–19
48
Kernel UB
7
11
21
NEW Mono (N=6)
17
15–20
51
Kernel UB
8
13
24
NEW LRAT (Z)
18
15–21
57
Kernel UB (via N=19)
9
14
27
NEW LRAT (Z)
19
15–21
57
Kernel UB
10
15
30
NEW LRAT (Z)
20
15–22
60
Kernel UB
Table 5: Complete inventory of all 73 standalone Mathlib-free Lean 4.36.0 public theorems in
Green37V2.lean.
#
Lean Theorem(s)
Mathematical / Veriﬁcation Statement
Axioms
1–4
ap_covering_mono, ap_translate, ap_reflect, ap_trivial_ub
Monotonicity, aﬃne invariance, m(N, k) ≤(k−1)N+1
∅/ p, Q
5
ap_pair_counting_lb
Universal bound 2(k −1)N ≤|A|(|A| −1)
p, C, Q
6–7
gap_compression_step, gap_compression
Exact gap compression in Z (gi ≤N, min B = 0)
p,(C),Q
8–9
small_diff_diameter_bound, diam_bound_obstruction
diam(B) ≤Dk(N, |B|) & |A| ≤s obstruction
p, C, Q
10–18
m_k3_N1_lb–N4_lb, m_k4_N1_lb–N5_lb_arith
Zero-SAT LBs (exact k=3, N≤4; k=4, N≤3; arith N=4, 5)
p,(C),Q
19
reflection_symmetry_break
Gap-preserving reﬂection (2a + (k −1)N ≤W, SmallGaps)
p, C, Q
20–21
checkRupHints_sound, verifyLrat_sound
End-to-end pure-RUP LRAT checker soundness
p, C, Q
22–25
unit_expand_sound, ap_coverage_clauses_sound,
Complete soundness of all 4 CNF clause families
p / p, Q
gap_clauses_sound, sinz_atmost_sound
(incl. AP disjunction, tW ↔xW , gap-jump, Sinz)
26
checkCovers_sound
Decidable witness veriﬁer =⇒IsAPCovering
p, C, Q
27–55
ub_k3_N1 . . . ub_k3_N28, ub_k3_N30
29 kernel decide witnesses for k = 3 (N ≤30)
p, C, Q
56–73
ub_k4_N1 . . . ub_k4_N20
18 kernel decide witnesses for k = 4 (N ≤20)
p, C, Q
Axiom key: p=propext, C=Classical.choice, Q=Quot.sound. Zero sorry, zero native_decide, zero custom axioms.
5
Formal Veriﬁcation Architecture, Epistemic Boundary, and Re-
producibility
5.1
Standalone Lean 4.36.0 Kernel (73 Public Theorems)
The standalone Mathlib-free ﬁle lean/Green37V2.lean (2,097 lines) compiles cleanly under
Lean 4.36.0 with -DwarningAsError=true, zero sorry, zero native_decide, and zero cus-
tom axioms.
Running lean/AuditAxioms.lean (AUDIT_EXIT=0, auditing all 73 theorems)
conﬁrms that every theorem depends exclusively on Lean’s standard core axioms [propext,
Classical.choice, Quot.sound] (with ap_covering_mono using zero axioms, unit_expand_so
und using [propext] only, and 8 additional structural theorems using [propext, Quot.sound]
only). Table 5 indexes all 73 public theorems.
5.2
Layered Veriﬁcation, Red-Team Battery, and Explicit Epistemic Boundary
Our veriﬁcation architecture layers three independent tiers:
• 100% Lean 4 kernel-proved: All 73 public theorems in Green37V2.lean, including the pair-
counting lower bound, gap compression, Small-Diﬀerence Diameter Compression (diam(B) ≤
Dk(N, s)) with Dk-monotonicity, all nine zero-SAT arithmetic lower bounds for |A| ≤s,
gap-preserving reﬂection symmetry breaking (StrictlySorted and SmallGaps), all four CNF
clause-family soundness theorems (including AP disjunction, tW ↔xW , and gap-jump clauses),
verifyLrat_sound, and all 47 explicit covering witnesses via pure decide.
• Directly executed by Lean-proved verifyLrat (VM/IO): lean/CheckLrat.lean invokes
Green37V2.verifyLrat directly via lean –run on six complete Z-reduction proofs (k = 3:
N = 5, 6, 9; k = 4: N = 4, 5, 6; 5,370 steps total), passing all six with CHECKLRAT_EXIT=0 (skip-
7


ping p cnf header count checks and d deletion lines, which is sound for UNSAT since retaining
clauses preserves satisﬁability; strict header, deletion, and unique-ID checks are enforced by
the Python veriﬁer below).
• 100% veriﬁed by AST-clean zero-ﬂoat Python (scripts/verify_green37_v2.py):
Strictly integer and Boolean arithmetic (ZERO_FLOAT_AST_CLEAN, 0 violations, 24/24 live ad-
versarial red-team attacks rejected). Bridges Lean’s abstract clause-family soundness theorems
to all 12 concrete DIMACS ﬁles (reconstructing preﬁx clauses and Sinz register roles from
scratch) and veriﬁes all 3,636,326 trimmed pure-RUP LRAT steps (0 timeouts, 0 RAT steps).
Ten of the 12 LRAT ﬁles (≤30 MiB) are committed directly in the public MIT repository and
checked in CI via verify_green37_v2.py (with tests/test_green37_v2.py exercising 8 fast
proofs under pytest); the two large proofs (g37_k3_N13_s11.lrat.gz, 139.5 MiB / 146.3 MB;
g37_k4_N10_s14.lrat.gz, 129.1 MiB / 135.4 MB) are provided as v1.0.0 GitHub Release
assets alongside committed CNFs, exact SHA-256 digests, and our deterministic CaDiCaL 1.9.5
regenerator (scripts/generate_lrat_proofs.py, ∼9.6 min end-to-end for all 12 proofs).
• Open problems unchanged: Exact values of m(N, 3) for N ≥16 (note v1’s uncertiﬁed
CP-SAT reported m(16, 3) = m(17, 3) = 13, which we list conservatively as 12–13 until LRAT-
certiﬁed), exact values of m(N, 4) for N ≥12, and Green’s asymptotic conjecture m(N, k) ≫k
N1−ck remain open.
The deterministic veriﬁcation certiﬁcate (results/verification_certificate.json) carries
cryptographic master digest:
master_sha256:
dfc1faccd02ebcb829ae8ea468e6667e84e80b0570963ca952bef60f88d3ebd1
Acknowledgments and AI-Assistance Disclosure
This work is authored by Lluis Eriksson under the AIRR Foundation governance framework
(AIRR-FOUNDER-1.0). Manuscript text is licensed CC-BY-4.0, metadata and data CC0-1.0, and
code/Lean formalizations MIT. Substantial AI assistance (Google Antigravity) was used in proof
engineering, Lean 4 formalization, SAT/LRAT pipeline construction, independent veriﬁcation
tooling, and manuscript drafting; all 73 Lean theorems, 3,636,326 pure-RUP LRAT steps, and 24
red-team checks were machine-veriﬁed.
References
[1] B. Green, 100 Open Problems, manuscript (Problem 37), University of Oxford, 2025. https:
//people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf
[2] B. Green and I. Z. Ruzsa, On the arithmetic Kakeya conjecture of Katz and Tao, Periodica
Mathematica Hungarica, 78(2):135–151, 2019 (arXiv:1712.02108).
[3] C. Sinz, Towards an optimal CNF encoding of Boolean cardinality constraints, in CP 2005,
LNCS 3709, pp. 827–831, Springer, 2005.
[4] L. Cruz-Filipe, M. J. H. Heule, W. A. Hunt, M. Kaufmann, and P. Schneider-Kamp, Eﬃcient
certiﬁed RAT veriﬁcation, in CADE 26, LNCS 10395, pp. 220–236, Springer, 2017.
[5] A. Biere, T. Faller, K. Fazekas, M. Fleury, N. Froleyks, and F. Pollitt, CaDiCaL 2.0 (and 1.9.x
native LRAT proof generation), in CAV 2024, LNCS 14681, pp. 133–152, Springer, 2024.
[6] L.
Eriksson,
Exact
small
values
of
m(N, 3)
for
arithmetic
progressions
with
ev-
ery
common
diﬀerence
(Green’s
Problem
37),
version
1,
AIRR.SCIENCE,
Record
ARR-2026-0P0HZ24A6Z9A1A20 v1, October 2026.
8
