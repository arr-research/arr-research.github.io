# Arbitrary-Dimension Z^m Behrend Sphere Rigidity and Shell Pigeonhole, Abbott-Hanson Sunflower-Free Supermultiplicativity over Real Set Families, and F_2^b XOR Two-Head Cancellation in Lean 4

Canonical source of truth: `paper.pdf` (`ARR-2026-4D35ZWFDEB96WSSE` v2).

--- Page 1 ---
Arbitrary-Dimension Zm Behrend Sphere Rigidity and
Shell Pigeonhole, Abbott–Hanson Sunﬂower-Free
Supermultiplicativity over Real Set Families, and Fb
2
XOR Two-Head Cancellation in Lean 4
Major Revision (v2) of ARR-2026-4D35ZWFDEB96WSSE
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2026
Abstract
We present a self-contained, standalone, zero-dependency Lean 4.36.0 formalization (20
audited primary theorems across 1,146 lines, zero Mathlib imports, -DwarningAsError=true,
zero sorry, zero native_decide) and an AST-audited zero-ﬂoat computational veriﬁcation
suite for four discrete combinatorial and geometric mechanisms arising in sunﬂower-free set
systems and Behrend-sphere constructions:
1. Arbitrary-dimension Zm Euclidean geometry and Behrend sphere rigidity (Sec-
tion 2): Over inductive integer vectors IntVec(m) ∼= Zm for all dimensions m ∈N, we
prove non-negativity and positive deﬁniteness of squared norm ∥x∥2
2, the m-dimensional
parallelogram law, m-dimensional Cauchy–Schwarz ⟨x, y⟩2 ≤∥x∥2
2∥y∥2
2, the exact 3-AP-
free sphere theorem (∥x∥2
2 = ∥y∥2
2 = ∥z∥2
2 = R ∧x + z = 2y =⇒x = y = z), general
a-element average sphere rigidity (behrend_average_sphere_rigidity) with the explicitly
repaired center-on-sphere hypothesis ∥u∥2
2 = R, and a formally proved 2-dimensional coun-
terexample (u = (1, 1), g1 = (2, 0), g2 = (0, 2)) establishing that omitting ∥u∥2
2 = R (as in
v1) renders the claim false.
2. Real
ﬁnite
set
systems
and
Abbott–Hanson
supermultiplicativity
(Sec-
tion 3): Over duplicate-free ﬁnite sets and explicit r-sunﬂower predicates (IsSunflower,
SunflowerFree), we prove that for any r-sunﬂower-free k-uniform family F on [0, U) and
any r-sunﬂower-free family G, the disjoint-union product F ⊠U G has exact cardinality
|F| · |G|, preserves uniformity and pairwise distinctness, and remains r-sunﬂower-free
(abbott_hanson_supermultiplicativity), yielding Mr(k + l) ≥Mr(k) · Mr(l) uncondition-
ally. Iterating on the formally certiﬁed triangle witness F△= {{0, 1}, {1, 2}, {0, 2}} yields
an explicit 3-sunﬂower-free (2t)-uniform family of exact size 3t for every t ∈N.
3. Arbitrary-width Fb
2 XOR equality ﬁlters and two-head inclusion–exclusion can-
cellation (Section 4): Over inductive bit-vectors BitVecF2(b) ∼= Fb
2, we prove u ⊕v =
0
⇐⇒
u = v, right cancellation (u ⊕v) ⊕v = u, and exact (1 + b′)-bit head–tail
split equivalence; over arbitrary ﬁnite candidate lists I0, I1 with decidable true-tie pred-
icates, we prove exact cancellation of all |F0| · |F1| false-tie pairs: |I0||I1| −|F0||F1| =
|T0||I1| + |F0||T1| = |T0||I1| + |I0||T1| −|T0||T1|.
4. Behrend sphere-shell pigeonhole and planar semiperimeter surplus (Section 5):
We prove over arbitrary ﬁnite sets mapped to shells {0, . . . , K} that some radius R ≤K
achieves (K + 1)|SR| ≥|S|, alongside exact non-degenerate Heron-form positivity and
planar subdivision semiperimeter surplus.
Our AST-audited zero-ﬂoat Python suite (scripts/verify_sunflower_v2.py, 2,359 AST
nodes, 0 violations; 6 red-team test suites) independently veriﬁes 6 exact Behrend 3-AP-free
shells in both Zm and Z, exhaustively checks F ⊠t
△(t ≤3) and K⊠2
4
(36 sets, 58,905 4-tuples) for
sunﬂower-freeness, and replays exact two-head cancellations (including 384 and 44,928 false-tie
cancellations).
1
AIRR.SCIENCE  ·  ARR-2026-4D35ZWFDEB96WSSE v2  [Mathematics]  4 Dec 2026


--- Page 2 ---
Keywords: Lean 4 formal veriﬁcation; Erdős–Rado sunﬂower conjecture; Abbott–Hanson super-
multiplicativity; Behrend sphere rigidity; 3-AP-free sets; Fb
2 XOR ﬁlter; inclusion–exclusion.
Code (MIT): https://github.com/lluiseriksson/sunflower-behrend-certificates-v2
AI Disclosure: Parts of the Lean 4 formalization, AST-audited Python veriﬁer, and manuscript
preparation were assisted by Google Antigravity; all 20 primary Lean theorems compile under
Lean 4.36.0 (-DwarningAsError=true) and are audited by the zero-ﬂoat red-team suite.
1
Introduction, Scope Boundary, and v1 →v2 Revision Sum-
mary
The Erdős–Rado sunﬂower problem [1] asks for the maximum size Mr(k) of a k-uniform family of
distinct sets containing no r-sunﬂower (a collection of r distinct sets whose pairwise intersections
all coincide with a common core C). Classical lower bounds rely on Abbott–Hanson supermul-
tiplicativity Mr(k + l) ≥Mr(k) · Mr(l) [2], while modern additive-combinatorial and sunﬂower
constructions combine m-dimensional Behrend sphere rigidity [3], Fb
2 XOR equality ﬁlters, and
two-head inclusion–exclusion cancellation [4].
1.1
Explicit Epistemic Scope Boundary
• Proved and machine-checked here:
Complete in-paper proofs and standalone zero-
dependency Lean 4.36.0 formalizations of all 20 primary theorems across Sections 2 to 5:
arbitrary-dimension Zm parallelogram law, Cauchy–Schwarz, Behrend 3-AP-free sphere theo-
rem, general a-element average sphere rigidity (with the repaired ∥u∥2
2 = R hypothesis) and
formal 2D necessity counterexample; real ﬁnite-set-system Abbott–Hanson supermultiplicativ-
ity Mr(k+l) ≥Mr(k)Mr(l) and iterated exponential 3t sunﬂower-free families; arbitrary-width
Fb
2 XOR ﬁlters and list-level two-head inclusion–exclusion false-tie cancellation; and exact
Behrend shell pigeonhole plus planar semiperimeter surplus.
• Explicitly outside scope: We do not prove or certify an exponential upper bound Mr(k) ≤
Bk
r for the Erdős–Rado sunﬂower conjecture (which requires analytic, probabilistic spread-
ness, or Euclidean spectral-pricing arguments outside this discrete formalization), nor do we
formalize the full multi-level recursion of any external preprint.
1.2
Complete Resolution of v1 Referee Objections
Version 1 of ARR-2026-4D35ZWFDEB96WSSE was rejected during calibrated blind screening for three
fatal defects: (i) claiming m-dimensional Behrend sphere rigidity and Abbott–Hanson supermul-
tiplicativity while proving only 1D scalar integer arithmetic and trivial inequalities (9 < 10 < 16,
0 < 2e −e); (ii) omitting the necessary hypothesis ∥u∥2
2 = R in Behrend average sphere rigidity,
refuted by a concrete 2D counterexample; and (iii) leaving two-head IE quantities (I0, I1, T0, T1)
and head–tail XOR masking undeﬁned without printed proofs or code. Table 1 maps every v1
objection to its v2 resolution.
2
Pillar 1:
Arbitrary-Dimension Zm Euclidean Geometry and
Behrend Sphere Rigidity
Deﬁnition 2.1 (Inductive Zm Vectors). Deﬁne IntVec(m) inductively by nil : IntVec(0) and
cons(a, x) : IntVec(m + 1) for a ∈Z, x ∈IntVec(m). Vector addition vadd, subtraction vsub,
scalar multiplication vscale(c, x), inner product ⟨x, y⟩= dot(x, y), squared Euclidean norm ∥x∥2
2 =
sqNorm(x) = ⟨x, x⟩, and ﬁnite vector sum vsumm(gs) are deﬁned structurally.
Theorem 2.2 (m-Dimensional Squared-Norm Positive Deﬁniteness, Parallelogram Law, and
Cauchy–Schwarz). For every m ∈N and all x, y ∈IntVec(m):
2


--- Page 3 ---
Table 1: Complete resolution of every v1 blind-referee objection in ARR-2026-4D35ZWFDEB96WSSE
v2.
Critique Area
Version 1 (Rejected)
Version 2 (This Paper)
Behrend Sphere
Rigidity
Restricted to 1D Z; omitted
∥u∥2
2 = R (false in 2D!)
Arbitrary-dimension IntVec(m) ∼= Zm
parallelogram, Cauchy–Schwarz,
3-AP-freeness, general a-element rigidity
with ∥u∥2
2 = R, and formal 2D
counterexample (Section 2)
Abbott–Hanson
Disconnected scalar arithmetic;
omitted MkMl ≤Mk+l
Full set-system formalization of IsSunflower,
SunflowerFree, familyProduct,
abbott_hanson_supermultiplicativity, and 3t
exponential lift (Section 3)
XOR & Two-Head
IE
Undeﬁned (I0, I1, T0, T1),
missing head–tail mask
Inductive BitVecF2(b) XOR ﬁlter, (1 + b′)-bit
head–tail split, and exact list-level
|I0||I1| −|F0||F1| cancellation (Section 4)
Pigeonhole &
Geometry
9 < 10 < 16 and 0 < 2e −e
fragments
Full Behrend sphere-shell pigeonhole
(Theorem 5.1) and non-degenerate
Heron-form / subdivision surplus
(Theorem 5.2)
Self-Containment
No printed proofs or Lean
deﬁnitions in PDF
Complete proofs printed verbatim,
20-theorem Lean 4.36.0 axiom ledger, and
AST-clean zero-ﬂoat veriﬁer (2,359 nodes, 6
red-team suites)
(a) Positive deﬁniteness (sqNorm_nonneg, sqNorm_eq_zero_iff): ∥x∥2
2 ≥0, and ∥x∥2
2 = 0 ⇐⇒
x = 0m. Consequently ∥x −y∥2
2 = 0 ⇐⇒x = y.
(b) Parallelogram law (parallelogram_law): ∥x + y∥2
2 + ∥x −y∥2
2 = 2(∥x∥2
2 + ∥y∥2
2).
(c) Cauchy–Schwarz inequality (cauchy_schwarz): ⟨x, y⟩2 ≤∥x∥2
2 · ∥y∥2
2.
Proof. Part (a) inducts on x: since a2 ≥0 in Z and a2 = 0 ⇐⇒a = 0, a sum of non-negative
squares vanishes iﬀevery coordinate vanishes. Part (b) inducts on x, y via the coordinate identity
(a + b)2 + (a −b)2 = 2(a2 + b2). For Part (c), at the inductive step x = cons(a, u), y = cons(b, v),
expanding 0 ≤∥av −bu∥2
2 = a2∥v∥2
2 −2ab⟨u, v⟩+b2∥u∥2
2 gives 2ab⟨u, v⟩≤a2∥v∥2
2 +b2∥u∥2
2; adding
a2b2 and the induction hypothesis ⟨u, v⟩2 ≤∥u∥2
2∥v∥2
2 yields (ab + ⟨u, v⟩)2 ≤(a2 + ∥u∥2
2)(b2 +
∥v∥2
2).
Theorem 2.3 (m-Dimensional Behrend Sphere 3-AP-Free Theorem and General a-Element Av-
erage Rigidity). Let m ∈N and R ∈Z.
(a) 3-AP-freeness of every sphere in Zm (behrend_sphere_3ap_free):
For all x, y, z ∈
IntVec(m) with ∥x∥2
2 = ∥y∥2
2 = ∥z∥2
2 = R, if x + z = 2y, then x = y and y = z.
(b) General a-element average sphere rigidity (behrend_average_sphere_rigidity): For any
ﬁnite list G = [g1, . . . , ga] in IntVec(m) with ∥gi∥2
2 = R for all i, and any center u ∈IntVec(m)
also on the sphere ∥u∥2
2 = R, if ∑a
i=1 gi = au, then gi = u for every i ∈{1, . . . , a}.
(c) Necessity of ∥u∥2
2 = R — formal 2D counterexample
(v1_omitted_sphere_hypothesis_counterexample): In Z2, u = (1, 1), g1 = (2, 0), g2 = (0, 2) satisfy
∥g1∥2
2 = ∥g2∥2
2 = 4 and g1 + g2 = 2u, yet g1̸ = u because ∥u∥2
2 = 2̸ = 4.
Proof. For (a), applying Theorem 2.2(b) to x, z with x + z = 2y gives 4R + ∥x −z∥2
2 = ∥2y∥2
2 +
∥x −z∥2
2 = 2(R + R) = 4R, hence ∥x −z∥2
2 = 0, so x = z by Theorem 2.2(a). Thus 2x = 2y, and
coordinate-wise cancellation of 2 gives x = y.
3


--- Page 4 ---
For (b), deﬁne D = ∑a
i=1 ∥gi −u∥2
2 ≥0. Expanding ∥gi −u∥2
2 = ∥gi∥2
2 −2⟨gi, u⟩+ ∥u∥2
2 =
2R −2⟨gi, u⟩and summing over i = 1, . . . , a yields
D = 2aR −2
⟨a
∑
i=1
gi, u
⟩
= 2aR −2⟨au, u⟩= 2aR −2a∥u∥2
2 = 2aR −2aR = 0.
Since each summand ∥gi−u∥2
2 ≥0, every summand vanishes, so gi = u for all i by Theorem 2.2(a).
Part (c) holds by direct computation in Z2.
3
Pillar 2: Real Finite Set Systems and Abbott–Hanson Super-
multiplicativity
Deﬁnition 3.1 (Uniform Set Families, r-Sunﬂowers, and Disjoint-Union Product). A ﬁnite set is
represented by a duplicate-free list S : List N (NoDup) with extensional equality setEq(A, B) ⇐⇒
(∀x, x ∈A ↔x ∈B). A list P = [S0, . . . , Sr−1] is an r-sunﬂower (IsSunflower) if |P| = r, all
Si are pairwise distinct under setEq, and there exists a core predicate C : N →Prop such that
for all i̸ = j and all x ∈N, (x ∈Si ∧x ∈Sj)
⇐⇒
C(x). A family F is r-sunﬂower-free
(SunflowerFree) if no r-tuple from F forms an r-sunﬂower. Given F supported on [0, U) and G,
deﬁne shiftSetU(B) = {y + U : y ∈B} and the disjoint-union Cartesian product
F ⊠U G :=
[ A ++ shiftSetU(B) : A ∈F, B ∈G
].
Theorem 3.2 (Uniformity, Distinctness, and Abbott–Hanson Supermultiplicativity). Let F be a
k-uniform family of pairwise distinct sets all supported on [0, U), and let G be an l-uniform family
of pairwise distinct sets.
(a) Cardinality, uniformity, and distinctness (familyProduct_uniform_and_distinct): |F ⊠U
G| = |F|·|G|, every member is duplicate-free of cardinality k+l, and all members are pairwise
distinct.
(b) Abbott–Hanson supermultiplicativity (abbott_hanson_supermultiplicativity): If F and G
are both r-sunﬂower-free, then F ⊠U G is also r-sunﬂower-free. Thus Mr(k + l) ≥Mr(k) ·
Mr(l).
Proof. Part (a) follows because every element of A ∈F is < U while every element of shiftSetU(B)
is ≥U, so the two halves are disjoint and uniquely recoverable by projection projLeftU and
projRightU.
For Part (b), suppose for contradiction that P = [S0, . . . , Sr−1] with Si = Ai++shiftSetU(Bi) ∈
F ⊠U G is an r-sunﬂower with core C. Consider the projected r-tuples PA = [A0, . . . , Ar−1] in F
and PB = [B0, . . . , Br−1] in G.
• Case 1: All A0, . . . , Ar−1 are pairwise distinct. Because [0, U) is disjoint from [U, ∞), for
every i̸ = j we have x ∈Ai ∩Aj ⇐⇒(x ∈Si ∩Sj ∧x < U) ⇐⇒(C(x) ∧x < U), so PA is
an r-sunﬂower in F, contradicting that F is r-sunﬂower-free.
• Case 2: Some i0̸ = j0 satisfy setEq(Ai0, Aj0). Then every x ∈Ai0 belongs to Ai0 ∩Aj0, hence
satisﬁes C(x) and x < U. Therefore, for every index t ∈{0, . . . , r −1} (with t̸ = i0), C(x)
implies x ∈St∩Si0, so x ∈At. Thus Ai0 ⊆At. Since both Ai0 and At are duplicate-free of the
same cardinality k, the pigeonhole lemma (nodup_same_length_subset_eq) forces setEq(At, Ai0)
for all t. Consequently, all At coincide extensionally, so pairwise distinctness of Si forces all
B0, . . . , Br−1 to be pairwise distinct, with pairwise intersection core C′(y) := C(y+U). Hence
PB is an r-sunﬂower in G, contradiction.
Theorem 3.3 (Iterated Exponential Sunﬂower-Free Lift and Certiﬁed 3t Family).
4


--- Page 5 ---
(a) Arbitrary t-fold power (abbott_hanson_exponential_power):
For every r
≥2, any r-
sunﬂower-free k0-uniform family F0 of pairwise distinct sets on [0, U) lifts for every t ∈N
to an r-sunﬂower-free (tk0)-uniform family of pairwise distinct sets of exact size |F0|t.
(b) Concrete 3-sunﬂower-free exponential family (triangle_base_3sunflower_free,
exponential_3sunflower_free_family):
The triangle family F△= [{0, 1}, {1, 2}, {0, 2}] is 2-
uniform, pairwise distinct, and 3-sunﬂower-free on [0, 3); consequently, for every t ∈N there
exists a 3-sunﬂower-free (2t)-uniform family of exact size 3t.
Proof. Part (a) inducts on t: at t = 0, [[]] is 0-uniform of size 1 and r-sunﬂower-free for r ≥2
since no two distinct sets exist in a singleton family; the inductive step applies Theorem 3.2. For
Part (b), any 3 pairwise distinct members of F△must be a permutation of {0, 1}, {1, 2}, {0, 2},
whose three pairwise intersections are {1}, {0}, {2}, which are not all equal; applying Part (a)
yields exact size 3t at uniformity 2t.
4
Pillar 3: Arbitrary-Width Fb
2 XOR Matching and Two-Head
Inclusion–Exclusion Cancellation
Theorem 4.1 (Fb
2 XOR Equality Filter and (1+b′)-Bit Head–Tail Split). Represent Fb
2 inductively
as BitVecF2(b) with bitwise XOR ⊕(bxor) and zero vector 0b (zero). For all b, b′ ∈N, u, v ∈
BitVecF2(b), h1, h2 ∈{false, true}, and t1, t2 ∈BitVecF2(b′):
(a) bxor_eq_zero_iff: u ⊕v = 0b ⇐⇒u = v.
(b) bxor_cancel_right: (u ⊕v) ⊕v = u.
(c) head_tail_xor_split: cons(h1, t1) ⊕cons(h2, t2) = 0b′+1 ⇐⇒(h1 = h2 ∧t1 = t2).
Proof. Parts (a) and (b) follow by structural induction on u using Boolean XOR truth tables;
Part (c) follows immediately from Part (a) and constructor injectivity.
Theorem 4.2 (Exact Two-Head Inclusion–Exclusion False-Tie Cancellation on Lists). Let I0 :
List α and I1 : List β be arbitrary ﬁnite candidate lists with decidable true-tie predicates p0 :
α →Bool and p1 : β →Bool. Deﬁne the exact true-tie and false-tie sublists Tj = ﬁlter(pj, Ij)
and Fj = ﬁlter(¬pj, Ij) for j ∈{0, 1}, with cardinalities nj = |Ij|, tj = |Tj|, fj = |Fj|. Then
(two_head_ie_false_tie_cancellation):
t0 + f0 = n0,
t1 + f1 = n1,
and every false-tie pair in F0 × F1 cancels identically:
n0n1 −f0f1 = t0n1 + f0t1,
(n0n1 −f0f1) + t0t1 = t0n1 + n0t1.
Proof. List induction gives tj + fj = nj (filter_partition_length). Substituting n0 = t0 + f0 and
n1 = t1 +f1 yields n0n1 = t0n1 +f0(t1 +f1) = f0f1 +t0n1 +f0t1, giving n0n1 −f0f1 = t0n1 +f0t1;
adding t0t1 gives t0n1 + (t0 + f0)t1 = t0n1 + n0t1.
5
Pillar 4: Behrend Shell Pigeonhole and Planar Surplus
Theorem 5.1 (Exact Behrend Sphere-Shell Pigeonhole Principle). For any ﬁnite list S : List α,
any shell map shell : α →N, and any upper bound K ∈N such that shell(x) ≤K for all x ∈S, let
shellCount(S, R) = |{x ∈S : shell(x) = R}|. Then (behrend_shell_pigeonhole) there exists R ≤K
such that
|S| ≤(K + 1) · shellCount(S, R).
In particular, taking S = {0, . . . , d −1}m ⊂Zm with shell(x) = ∥x∥2
2 ≤K = m(d −1)2 yields
a radius R∗whose sphere shell SR∗has size ≥⌈dm/(m(d −1)2 + 1)⌉and is 3-AP-free by Theo-
rem 2.3(a).
5


--- Page 6 ---
Proof. Inducting on S proves ∑K
r=0 shellCount(S, r) = |S| (sumShellCounts_eq_length). Inducting
on M ∈N proves ∃R ≤M with ∑M
r=0 shellCount(S, r) ≤(M +1)·shellCount(S, R) by comparing
the running maximum against the (M+1)-th shell count. Setting M = K completes the proof.
Theorem 5.2 (Planar Semiperimeter Positivity and Subdivision Surplus).
(a) Non-degenerate
Heron-form
positivity (planar_semiperimeter_strict_pos):
For all
a, b, c ∈N satisfying strict triangle inequalities c < a + b, a < b + c, b < c + a,
(a + b + c)(b + c −a)(c + a −b)(a + b −c) > 0.
(b) Subdivision semiperimeter gain (planar_subdivision_semiperimeter_gain): Replacing edge
c by a broken path e1 + e2 > c strictly increases perimeter by (e1 + e2) −c > 0.
Proof. Each of the four integer factors in (a) is strictly positive by the strict triangle inequalities,
so their product is strictly positive; Part (b) is exact natural-number subtraction.
6
Lean 4.36.0 Axiom Ledger and Zero-Float Computational Ver-
iﬁcation
All 20 primary theorems live in lean/SunflowerBehrendV2.lean (1,146 lines, zero Mathlib imports)
compiled with lean -DwarningAsError=true (0 errors, 0 warnings) and audited via lean/AuditAxioms.lean
(Table 3): 0 theorems use sorryAx, 0 use Lean.ofReduceBool (native_decide), and 0 use custom axioms
(3 depend strictly on {propext}, 10 on {propext, Quot.sound}, and 7 on {propext, Classical.choice,
Quot.sound}).
m=2, d=5
(R*=1)
m=3, d=4
(R*=5)
m=3, d=5
(R*=17)
m=4, d=3
(R*=5)
m=4, d=4
(R*=14)
m=5, d=3
(R*=6)
0
5
10
15
20
25
30
35
3-AP-free subset cardinality
2
6
9
12
24
30
(a) Exact Behrend 3-AP-Free Shells (Thms. 2.3, 5.1)
Verified 3-AP-free shell |S_{R*}|
Pigeonhole LB ceil(d^m/(m(d-1)^2+1))
2
4
6
8
Set uniformity k
101
102
Certified sunflower-free family size (log scale)
3^1=3
3^2=9
3^3=27
3^4=81
K_4^2: 36 sets
(58,905 4-tuples checked)
(b) Abbott-Hanson Supermultiplicativity (Thms. 3.2-3.3)
F_tri^(x t): 3-SF-free (2t)-uniform, size 3^t
K_4 & K_4 x K_4: 4-SF-free, sizes 6 & 36
Figure 1: (a) Veriﬁed 3-AP-free Behrend shells |SR∗| in {0, . . . , d −1}m vs. the pigeonhole lower
bound ⌈dm/(m(d−1)2 +1)⌉(Theorems 2.3 and 5.1); every shell is exhaustively veriﬁed 3-AP-free
in both Zm and its base-(2d −1) integer embedding. (b) Iterated Abbott–Hanson sunﬂower-free
families F ⊠t
△(r = 3, sizes 31..34) and K⊠2
4
(r = 4, size 36, all 58,905 4-tuples veriﬁed 4-sunﬂower-
free) (Theorems 3.2 and 3.3).
6


--- Page 7 ---
Table 2: Zero-ﬂoat AST-audited computational veriﬁcation (scripts/verify_sunflower_v2.py,
2,359 AST nodes, 0 ﬂoat/division violations; 6/6 red-team suites passing).
Pillar / Suite
Veriﬁed Domain
Exact Quantitative Result
Behrend Spheres
6 (m, d) boxes up to (5, 3) +
2D counterexample
Exhaustive zero-3-AP veriﬁed in both Zm and
base-(2d −1) integer projection [0, (2d −1)m)
(up to |S6| = 30 in N = 3,125); 2D
counterexample (1, 1) vs. (2, 0), (0, 2) veriﬁed
Abbott–Hanson
Sunﬂowers
F ⊠t
△(t = 1..4); K4 & K⊠2
4
Exact sizes 3, 9, 27, 81 at k = 2, 4, 6, 8
(exhaustive 3-SF-free checked through t = 3,
2,925 triples); K⊠2
4
size 36 at k = 4
exhaustively veriﬁed 4-SF-free across all
58,905 4-tuples
XOR & Two-Head
IE
b ∈{4, 6, 8}; 3 IE regimes up
to 256 × 256
336 exact XOR/head–tail checks; exact
Cartesian enumeration veriﬁes 56, 384, and
44,928 false-tie pair cancellations identically
Adversarial
Red-Team
6 suites in
tests/test_redteam.py
Rejects all 6 AST ﬂoat/div tampers,
overlapping-ground product collapse,
mixed-sphere 3-AP, IE tampers, sunﬂower
positive controls, and live Lean 4.36.0 +
20-theorem axiom audit
Table 3: Complete 20-theorem Lean 4.36.0 machine-checked
ledger
(lean/SunflowerBehrendV2.lean,
1,146
lines,
-DwarningAsError=true, 0 sorry, 0 native_decide). Ax-
iom key: P = {propext}, PQ = {propext, Quot.sound},
C = {propext, Classical.choice, Quot.sound}.
#
Lean Theorem (SunflowerBehrendV2.*)
Mathematical Statement
Axioms
1
IntVec.sqNorm_nonneg
∥x∥2
2 ≥0 in Zm (∀m)
PQ
2
IntVec.sqNorm_eq_zero_iff
∥x∥2
2 = 0 ⇐⇒x = 0m (∀m)
PQ
3
IntVec.parallelogram_law
∥x + y∥2
2 + ∥x −y∥2
2 =
2(∥x∥2
2 + ∥y∥2
2)
PQ
4
IntVec.behrend_sphere_3ap_free
Sphere 3-AP-freeness in Zm
(∀m)
PQ
5
IntVec.behrend_average_sphere_rigidity
General a-element rigidity with
∥u∥2
2 = R
PQ
6
IntVec.v1_omitted_sphere_hypothesis_
counterexample
2D counterexample: ∥u∥2
2 = R
necessary
PQ
7
IntVec.cauchy_schwarz
⟨x, y⟩2 ≤∥x∥2
2∥y∥2
2 (∀m)
PQ
8
nodup_same_length_subset_eq
Equal-size ﬁnite subset implies
extensional eq
C
9
familyProduct_uniform_and_distinct
|F ⊠U G| = |F||G|,
(k + l)-uniform, distinct
C
10
abbott_hanson_supermultiplicativity
F, G r-SF-free ⇒F ⊠U G
r-SF-free
C
11
abbott_hanson_exponential_power
t-fold iterated lift to size |F0|t
C
12
triangle_base_3sunflower_free
F△is 2-uniform, 3-SF-free, size
3
C
13
exponential_3sunflower_free_family
∀t, 3-SF-free (2t)-uniform size 3t
C
14
BitVecF2.bxor_eq_zero_iff
u ⊕v = 0b ⇐⇒u = v in Fb
2
P
15
BitVecF2.bxor_cancel_right
(u ⊕v) ⊕v = u in Fb
2
P
7


--- Page 8 ---
#
Lean Theorem (SunflowerBehrendV2.*)
Mathematical Statement
Axioms
16
BitVecF2.head_tail_xor_split
(1 + b′)-bit head–tail XOR split
iﬀ
P
17
two_head_ie_false_tie_cancellation
Exact |I0||I1| −|F0||F1|
cancellation on lists
PQ
18
behrend_shell_pigeonhole
∃R ≤K, |S| ≤(K + 1) · |SR|
PQ
19
planar_semiperimeter_strict_pos
Non-degenerate Heron-form
strict positivity
PQ
20
planar_subdivision_semiperimeter_gain
Strict perimeter gain
(e1 + e2) −c > 0
C
7
Reproducibility and Conclusion
All formal proofs and zero-ﬂoat computational checks reproduce from scratch with zero external
libraries:
cd lean
lean -DwarningAsError=true -o SunflowerBehrendV2.olean SunflowerBehrendV2.lean
LEAN_PATH=. lean AuditAxioms.lean
cd ..
python3 scripts/verify_sunflower_v2.py
python3 tests/test_redteam.py
By replacing v1’s 1D integer fragments and omitted sphere hypothesis with arbitrary-
dimension Zm Euclidean geometry and repaired Behrend sphere rigidity (plus its formal 2D
counterexample), full ﬁnite-set-system Abbott–Hanson supermultiplicativity, arbitrary-width Fb
2
XOR and list-level two-head inclusion–exclusion cancellation, and Behrend shell pigeonhole, this
major revision resolves every screening objection of version 1 with complete in-paper proofs and
machine-checked veriﬁcation.
References
[1] P. Erdős and R. Rado, Intersection theorems for systems of sets, Journal of the London
Mathematical Society s1-35(1) (1960), 85–90.
[2] H. L. Abbott and D. Hanson, On ﬁnite ∆-systems, Discrete Mathematics 8(1) (1974), 1–12.
[3] F. A. Behrend, On sets of integers which contain no three terms in arithmetical progression,
Proceedings of the National Academy of Sciences 32(12) (1946), 331–332.
[4] R. Alweiss, S. Lovett, K. Wu, and J. Zhang, Improved bounds for the sunﬂower lemma, Annals
of Mathematics 194(3) (2021), 795–815.
[5] L. de Moura and S. Ullrich, The Lean 4 Theorem Prover and Programming Language, in
CADE-28, LNAI 12699, Springer, 2021, 625–635.
8

