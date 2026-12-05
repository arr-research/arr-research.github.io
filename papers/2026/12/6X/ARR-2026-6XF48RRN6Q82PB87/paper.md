# Strict Edge-Turan Separation for Punctured 3-Cubes: Exact Rational Q_4-Dichotomy Bounds on pi_e(Q_3 \ v) < 7/10 < 3/4 <= pi_e(Q_3) and pi_e(Q_3 \ e) < 77/100

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Abstract

Let ex(Q_n, G) denote the maximum number of edges in a subgraph of the n-dimensional hypercube Q_n containing no copy of G, and let pi_e(G) := lim_{n->infty} ex(Q_n, G)/|E(Q_n)| be its asymptotic edge Turan density. By Alon-Krech-Szabo (2007) and Offner (2008), polychromatic 4-edge-colorings of Q_n yield pi_e(Q_3) >= 3/4 (equivalently c_e(Q_3) := 1 - pi_e(Q_3) <= 1/4). For the two punctured 3-cubes Q_3 \ v (9 edges) and Q_3 \ e (11 edges), Goldwasser-Lidicky-Martin-Offner-Talbot-Young (2018) proved that the polychromatic number drops strictly to p(Q_3 \ v) = p(Q_3 \ e) = 3 < 4 = p(Q_3), yielding pi_e(Q_3 \ v) >= 2/3 and pi_e(Q_3 \ e) >= 2/3, while showing that subgraph and isometric embeddings coincide for all punctured d-cubes (d >= 3). We establish exact combinatorial 2-matching duality on Q_3, give an elementary all-n proof of pi_e(Q_3 \ v) >= 2/3 via the explicit 3-coloring chi(e) = (l(e) - r(e)) mod 3, and lift the Q_3 edge flag algebra (baselines 0.707236 and 0.788128) to a Q_4 three-way all-irrep active-support dichotomy with Cauchy-Schwarz PSD diagonal domination. Certified by two compact exact integer Cholesky certificates (7,393 and 5,256 bytes, S = 4000), we prove 2/3 <= pi_e(Q_3 \ v) <= 17,913,117/25,600,000 = 0.6997311328125 < 7/10 < 3/4 <= pi_e(Q_3) and 2/3 <= pi_e(Q_3 \ e) <= 4,909,159/6,400,000 = 0.76705609375 < 77/100 < 5/6, equivalently c_e(Q_3 \ v) >= 7,686,883/25,600,000 > 3/10 > 1/4 >= c_e(Q_3) and c_e^(2)(Q_3) >= 1,490,841/6,400,000 > 23/100. This provides the first unconditional strict edge-Turan separation between Q_3 \ v and Q_3, closing 80.16% of the gap from Q_3-averaging (5/6) to 2/3 for Q_3 \ v and 39.77% for Q_3 \ e. We further derive explicit all-n finite-dimension envelopes B_v(n) and B_e(n) proving ex(Q_n, Q_3 \ v)/|E(Q_n)| < 3/4 for all n >= 45 (< 7/10 for n >= 7993) and ex(Q_n, Q_3 \ e)/|E(Q_n)| < 5/6 for all n >= 42 (< 77/100 for n >= 884), all sharp. The proofs are audited by dual AST-audited zero-float pure-stdlib Python verifiers (including verbatim exact Fraction global-to-local SOS identity checks on Q_4 and Q_5) and a zero-dependency Lean 4.31.0 formalization.

---

Strict Edge-Turán Separation for Punctured3-Cubes:
Exact RationalQ4-Dichotomy Bounds on
πe(Q3 \v) <7/10 <3/4 ≤πe(Q3) and πe(Q3 \e) <77/100
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2026
Abstract
Let ex(Qn,G) denote the maximum number of edges in a subgraph of then-dimensional
hypercube Qn containing no copy ofG, and letπe(G) := limn→∞ ex(Qn,G)/|E(Qn)|be its
asymptotic edge Turán density. By Alon–Krech–Szabó (2007) and Offner (2008), polychro-
matic 4-edge-colorings ofQn yield πe(Q3) ≥3/4 (equivalentlyce(Q3) := 1−πe(Q3) ≤1/4).
For the two punctured3-cubes Q3 \v (9 edges) andQ3 \e(11 edges), Goldwasser–Lidický–
Martin–Offner–Talbot–Young (2018) proved that the polychromatic number drops strictly
to p(Q3 \v) =p(Q3 \e) = 3<4 =p(Q3), yieldingπe(Q3 \v) ≥2/3 and πe(Q3 \e) ≥2/3,
while showing that subgraph and isometric embeddings coincide for all puncturedd-cubes
(d ≥3). Whether the edge Turán density ofQ3 \v separates strictly fromπe(Q3) ≥3/4,
and how tightly both punctured3-cubes can be upper bounded above2/3, has remained
open.
We establish exact combinatorial2-matching duality on Q3, give an elementary all-n
proof of πe(Q3 \v) ≥2/3 via the explicit 3-coloring χ(e) = (l(e) −r(e)) mod 3, and lift
the Q3 edge flag algebra (baselines 0.707236 and 0.788128) to a Q4 three-way all-irrep
active-support dichotomy with Cauchy–Schwarz PSD diagonal domination. Certified by
two compact exact integer Cholesky certificates (7,393 and 5,256 bytes, S = 4000), we prove
2
3 ≤ πe(Q3 \v) ≤ 17,913,117
25,600,000 = 0.6997311328125 < 7
10 < 3
4 ≤ πe(Q3),
2
3 ≤ πe(Q3 \e) ≤ 4,909,159
6,400,000 = 0.76705609375 < 77
100 < 5
6,
equivalently ce(Q3 \v) ≥7,686,883/25,600,000 > 3/10 > 1/4 ≥ce(Q3) and c(2)
e (Q3) ≥
1,490,841/6,400,000 >23/100. This provides the first unconditional strict edge-Turán sepa-
ration betweenQ3 \v and Q3, closing80.16% of the gap fromQ3-averaging (5/6) to2/3 for
Q3 \vand39.77% forQ3 \e. We further derive explicit all-nfinite-dimension envelopesBv(n)
and Be(n) proving ex(Qn,Q3 \v)/|E(Qn)|<3/4 for alln≥45 (<7/10 for n≥7993) and
ex(Qn,Q3 \e)/|E(Qn)|<5/6 for alln≥42 (<77/100 for n≥884), all sharp. The proofs
are audited by dual AST-audited zero-float pure-stdlib Python verifiers (including verbatim
exact Fraction global-to-local SOS identity checks onQ4 and Q5) and a zero-dependency
Lean 4.31.0 formalization.
1 Introduction
Let Qn be the n-dimensional hypercube graph with vertex set{0,1}n and |E(Qn)|= n2n−1
edges. For any finite subgraphGof Qd, letex(Qn,G) denote the maximum number of edges in
a G-free subgraph ofQn. By subcube averaging, the extremal edge densityex(Qn,G)/|E(Qn)|
1
AIRR.SCIENCE  ·  ARR-2026-6XF48RRN6Q82PB87 v1  [Combinatorics]  5 Dec 2026

is non-increasing inn, so the asymptotic edge Turán density and complementary edge-hitting
density
πe(G) := limn→∞
ex(Qn,G)
|E(Qn)| , c e(G) := 1−πe(G)
exist. This classical family of hypercube problems, initiated by Kostochka [9], Chung [4],
Graham et al. [7], Alon, Krech, and Szabó [1], Offner [10, 11], Balogh et al. [3], and Goldwasser
et al. [6], closely mirrors vertex Turán theory [8, 2] yet presents a much larger state space at
fixed dimension (|E(Q4)|= 32edges versus|V(Q4)|= 16vertices).
In dimension3, Alon–Krech–Szabó [1] and Offner [10] showed that the polychromatic num-
berof Q3 isp(Q3) = 4, givingπe(Q3) ≥3/4 (conjecturedtight), whilearecent Q4 active-support
dichotomy [5] improved Offner’s 2009 upper bound [11] toπe(Q3) ≤214,987,249/256,000,000 <
21/25. For punctured 3-cubes—obtained by deleting a single vertex (Q3 \v, 9 edges) or a
single edge (Q3 \e, 11 edges)—Goldwasser et al. [6] (Theorem 10 and Section 5) proved two
foundational facts:
(1) Every subgraph copy ofQ3 \v or Q3 \e inside Qn is automatically isometric and lies in a
unique Q3-subcube (in fact, this holds for all puncturedd-cubes d≥3; see [6], p. 646).
(2) Their polychromatic number drops strictly top(Q3 \v) = p(Q3 \e) = 3 < 4 = p(Q3),
yielding πe(Q3 \v) ≥2/3 and πe(Q3 \e) ≥2/3.
On the upper-bound side, elementaryQ3-averaging yields onlyπe(Q3\v) ≤πe(Q3\e) ≤10/12 =
5/6, because destroying every copy ofQ3 \v(or Q3 \e) in aQ3 requires deleting at least2 edges
per Q3. Even solving the fullQ3-level edge flag algebra (using Razborov’s framework [12]) yields
baselines τQ3 (Q3 \v) ≈0.707236 (above 7/10) andτQ3 (Q3 \e) ≈0.788128 (above 77/100).
1.1 Main Results
By lifting both problems to an exact three-wayQ4 active-support dichotomy with full all-irrep
StabB2 (σ)-symmetrized (2,3) blocks and Cauchy–Schwarz PSD diagonal domination on the
(0,2) block, we establish the first unconditional strict edge-Turán separation betweenQ3 \v
and Q3, and sharpen both punctured3-cube bounds dramatically.
Theorem 1.1 (Strict edge-Turán separation forQ3 \v). The asymptotic edge Turán density
πe(Q3 \v) and complementary2-matching edge-hitting densityce(Q3 \v) := 1−πe(Q3 \v) satisfy
2
3 ≤ πe(Q3 \v) ≤ 17,913,117
25,600,000 = 0.6997311328125 < 7
10 < 3
4 ≤ πe(Q3),
ce(Q3) ≤ 1
4 < 3
10 < 7,686,883
25,600,000 = 0.3002688671875 ≤ ce(Q3 \v) ≤ 1
3.
In particular,πe(Q3 \v) <πe(Q3) holds unconditionally, closing80.16% of the gap from trivial
Q3-averaging (5/6) to2/3.
Theorem 1.2(Sharp upper bound forQ3 \eand 2-edge-hitting densityc(2)
e (Q3)). The asymp-
totic edge Turán densityπe(Q3 \e) and 2-edge-hitting densityc(2)
e (Q3) := 1−πe(Q3 \e) satisfy
2
3 ≤ πe(Q3 \e) ≤ 4,909,159
6,400,000 = 0.76705609375 < 77
100 < 5
6,
23
100 < 1,490,841
6,400,000 = 0.23294390625 ≤ c(2)
e (Q3) ≤ 1
3,
closing 39.77% of the gap from5/6 to 2/3 and improving theQ3 flag-algebra baseline (0.788128)
by 0.0211.
2

Q3 ∖ v
(9 edges)
Q3 ∖ e
(11 edges)
Q3
(12 edges)
0.60
0.65
0.70
0.75
0.80
0.85
0.90Edge Turán density πe(G)
0.6997
0.7671
0.8398
Strict separation:
πe(Q3 ∖ v) < 7/10 < 3/4 ≤ πe(Q3)
(a) Punctured Q3 Hierarchy & Strict Separation
Certified Q4 upper bound
Q3 flag-algebra baseline
Polychromatic lower bound (2/3, 3/4)
102 103 104
Hypercube dimension n (log scale)
0.65
0.70
0.75
0.80
0.85
0.90Upper bound on ex(Qn, G)/|E(Qn)|
(b) Explicit All-n Envelopes Bv(n) and Be(n)
Be(n) for Q3 ∖ e
Bv(n) for Q3 ∖ v
Q3-averaging (5/6)
77/100 (Be asymp. target)
πe(Q3) lower bound (3/4)
7/10 (Bv asymp. target)
Polychromatic LB (2/3)
Figure1: SummaryofTheorems1.1, 1.2, and1.3. (a)EdgeTurándensityhierarchyacross Q3\v,
Q3 \e, andQ3 [5], highlighting the unconditional strict separationπe(Q3 \v) <7/10 <3/4 ≤
πe(Q3). (b) Explicit all-nfinite-dimension envelopesBv(n) and Be(n) with sharp crossovers at
n∈{45,7993}and n∈{42,884}.
Theorem1.3 (Explicitall-nfinite-dimensionenvelopesandsharpcrossovers) . For every integer
n≥4,
ex(Qn,Q3 \v)
|E(Qn)| ≤ Bv(n) := 17,913,117
25,600,000 + 28,009,653
16,000,000 (n−2)
+ 6,362,501
16,000,000 (n−3) + 37,617
4,000,000 (n−2)(n−3),
ex(Qn,Q3 \e)
|E(Qn)| ≤ Be(n) := 4,909,159
6,400,000 + 81
16,000,000 (n−1) + 31,620,321
16,000,000 (n−2)
+ 1,234,889
2,000,000 (n−3) + 214,323
8,000,000 (n−2)(n−3).
Both envelopes are strictly decreasing forn ≥ 4 and satisfy the following sharp dimension
thresholds:
(i) Bv(n) <3/4 for all n≥45 (Bv(44) ≥3/4), giving strict finite-dimension separation below
πe(Q3) ≥3/4 for everyn≥45;
(ii) Bv(n) <7/10 for all n≥7993 (Bv(7992) ≥7/10);
(iii) Be(n) <5/6 for all n≥42 (Be(41) ≥5/6), beating trivialQ3-averaging;
(iv) Be(n) <77/100 for all n≥884 (Be(883) ≥77/100).
2 Exact 2-Matching Duality and All-n Simple 3-Coloring
Because every subgraph embedding ofQ3 \v or Q3 \e in Qn lies in a uniqueQ3-subcube [6],
admissibility is completely local toQ3-subcubes and admits a remarkably clean graph-theoretic
duality.
Lemma 2.1 (Exact 2-matching duality and B3-orbit counts). Let G ⊆ Qn be a spanning
subgraph with deleted edge setD= E(Qn) \E(G).
3

(a) G is (Q3 \v)-free if and only if for everyQ3-subcube C ⊆Qn, the deleted setD∩E(C)
contains a2-matching (two vertex-disjoint edges). Inside a singleQ3, exactly4,051 of the
212 = 4,096 edge subsets are(Q3 \v)-free, partitioning into140 B3-orbits (out of144 total
Q3 edge-subset orbits).
(b) G is (Q3 \e)-free if and only if|D∩E(C)|≥ 2 for every Q3-subcube C ⊆Qn. Inside a
single Q3, exactly4,083 edge subsets are(Q3 \e)-free, partitioning into142 B3-orbits.
Proof. For (b),Q3 is edge-transitive, soG∩E(C) contains Q3 \eif and only if|D∩E(C)|≤ 1,
leaving 212 −1 −12 = 4,083 admissible masks (142 B3-orbits, forbidding only the0-deletion
and 1-deletion orbits). For (a),G∩E(C) contains a copy ofQ3 \v if and only if there exists a
vertex w∈V(C) incident toevery edge ofD∩E(C), i.e.,D∩E(C) is a star (possibly empty).
Because Q3 is bipartite and therefore triangle-free, a non-empty edge subsetF ⊆E(Q3) is
pairwise intersecting if and only if all edges ofF share a common vertex (a star): any three
pairwise intersecting edges without a common center would form a triangleK3, impossible in
Q3. HenceD∩E(C) fails to be contained in a star if and only if it contains two vertex-disjoint
edges (a2-matching). The forbidden star subsets ofQ3 have sizes0 (1 subset), 1 (12 subsets),
2 (8 ·
(3
2
)
= 24stars K1,2), and3 (8 ·
(3
3
)
= 8stars K1,3), totaling1 + 12 + 24 + 8 = 45forbidden
masks across 4 B3-orbits, leaving 4,096 −45 = 4,051 admissible masks across144 −4 = 140
B3-orbits.
Proposition 2.2(Elementary all-n 3-coloring lower bound). For anyn≥3 and any edgee∈
E(Qn) parallel to coordinatei∈{1,...,n }whose fixed coordinates sum tol(e) on {1,...,i −1}
and r(e) on {i+ 1,...,n }, define the3-edge-coloring
χ(e) := (l(e) −r(e)) mod 3∈{0,1,2}.
Then for everyQ3-subcubeC ⊆Qn and every colorc∈{0,1,2}, the color classχ−1(c) ∩E(C)
contains a2-matching. Consequently, deleting the smallest color class yields a(Q3 \v)-free (and
(Q3 \e)-free) subgraph of density at least2/3 for every n ≥3, proving πe(Q3 \v) ≥2/3 and
πe(Q3 \e) ≥2/3.
Proof. Fix any Q3-subcube C with active coordinatesi1 < i2 < i3. Let a,b,c 0,d denote the
sums of fixed coordinates strictly beforei1, strictly betweeni1 and i2, strictly betweeni2 and i3,
and strictly afteri3, respectively. For a vertex(x,y,z ) ∈{0,1}3 of C, subtracting the uniform
cyclic shift(a−d) mod 3(which permutes the three color classes) leaves edge colors depending
solely on(bmod 3,c0 mod 3)∈Z2
3:
χi1 (y,z) ≡−b−c0 −y−z (mod 3),
χi2 (x,z) ≡b−c0 + x−z (mod 3),
χi3 (x,y) ≡b+ c0 + x+ y (mod 3).
Checking all 33 = 27 triples (bmod 3, c0 mod 3, col) ∈ Z3
3 (formally proved in Lean 4 as
simple_3coloring_hits_every_q3_in_2matching) shows that every color class inC contains
a 2-matching. By three-way pigeonhole onE(Qn), some color class has size at most|E(Qn)|/3,
so its complement has edge density at least2/3.
Remark 2.3. By contrast, Offner’s canonical 4-polychromatic coloring of Q3 [10] hits a Q3-
subcube with zero intermediate offsets in only a single edge of color(1,1) (formally witnessed in
Lean 4 asoffner_4coloring_min_hit_one_witness), illustrating concretely why4-colorings
fail to hit everyQ3 in a2-matching even though they hit everyQ3 in at least one edge.
4

3 The Q4 Three-Way All-Irrep Dichotomy and Exact Certifi-
cates
To break the Q3 flag-algebra baselines (0.707236 for Q3 \v and 0.788128 for Q3 \e) while
avoiding direct enumeration of232 edge colorings of Q4, we deploy the exact Q4 edge flag-
algebra architecture [5] adapted to the(Q3 \v)-free (140 orbits) and(Q3 \e)-free (142 orbits)
state spaces.
For any admissible subgraphG ⊆Qn (n ≥4) and integer Cholesky scaleS = 4000, we
assemble four PSD flag-algebra blocks:
(1) Q0 →Q1 block (Q01 ∈Z2×2
⪰0 ): Rooted at a vertexv, pairs of distinct incident edges(ea,eb)
live onQ2-subcubes (lifting cleanly ontoQ3 and Q4), with diagonal residual bounded by
dmax
01 /(S2(n−1)).
(2) Q1 →Q2 block (Q(0)
12 ,Q(1)
12 ∈Z8×8
⪰0 ): Rooted at an oriented edgeewith indicatort∈{0,1},
pairs of parallelQ2-extensions live onQ3-subcubes (lifting ontoQ4), with diagonal residual
bounded bydmax
12 /(S2(n−2)).
(3) Q0 →Q2 block (Q02 ∈Z10×10
⪰0 with Cauchy–Schwarz domination): Rooted at a
vertex v, pairs ofQ2-flags indexed by the10 unordered Q2-edge flag types yield aQ4-local
term when disjoint (|I∩J|= 0), aQ3-overlap residual bounded by4dmax
02 /(S2(n−3)), and a
Q2-diagonal residual bounded by2dmax
02 /(S2(n−2)(n−3)). Crucially, off the active Case-1
support, Cauchy–Schwarz PSD domination givesQ02[i,j] ≤1
2 (Q02[i,i] +Q02[j,j]) ≤dmax
02 ,
uniformly controlling Case 2a and Case 2b without inspecting non-activeQ4-subcubes!
(4) Q2 →Q3 all-irrep block (˜Q(σ)
23 supported on activeQ3-orbits A): Choosing a sparse
active setA of Q3-edge orbits (|A|= 16 with 388 labeled masks andNF = 140 flags for
Q3 \v; |A|= 14 with 258 labeled masks andNF = 93 flags for Q3 \e), for each of the
6 canonical Q2-edge typesσ ∈{0,1,3,5,7,15}we averageL(σ)
23 (L(σ)
23 )⊤ over the stabilizer
StabB2 (σ) and multiply by16/|StabB2 (σ)|. Off-diagonal pairs live onQ4-subcubes (nonzero
only when both adjacentQ3-facets lie inA), while diagonal terms yield a residual bounded
by dmax
23 /(16S2(n−3)).
Lemma 3.1 (Exact global-to-local SOS identity and three-wayQ4 dichotomy). Let D4 :=
384S2 = 6,144,000,000. For every n ≥4 and every admissible subgraphG ⊆Qn, summing
the edge density|E(G)|/|E(Qn)|with the four nonnegative global PSD forms equals the average
over all Q4-subcubes W ∈Q4(Qn) of an exact integer local scoreF4(W)/D4 plus four finite-n
overlap and diagonal residuals bounded by
dmax
01
S2(n−1) + dmax
12
S2(n−2) + dmax
23 /16 + 4dmax
02
S2(n−3) + 2dmax
02
S2(n−2)(n−3).
Moreover, every admissibleQ4-subcube W satisfies F4(W) ≤max(Case 1, Case 2b, Case 2a),
where:
• Case 2a (kA ≤1 facet in A): ˜Q23 ≡0 and Q02 ≤384dmax
02 , bounded bymax(MA +
7M/∈A, 8M/∈A) + 384dmax
02 ;
• Case 2b (kA = 2 opposite A-facets, zero adjacentA-pairs): ˜Q23 ≡0, exhaustively
enumerated over all oppositeA-pairs moduloStabB3 and all 28 = 256crossing-edge assign-
ments (152,156 valid Q4’s forQ3 \v; 69,373 for Q3 \e);
• Case 1 (≥1 adjacent A-pair): Exhaustively enumerated over all canonical adjacentA-
pairs moduloStabB2 (σ) (P = 896 pairs, 3,258,529 valid Q4’s for Q3 \v; P = 550 pairs,
2,107,931 valid Q4’s forQ3 \e) and all212 = 4,096 remaining edge assignments.
5

Table 1: Exact integer certificate metrics for Theorems 1.1–1.3 (S = 4000, D4 = 6,144,000,000).
Metric Q3 \v (cert_q3_minus_v.json) Q3 \e (cert_q3_minus_e.json)
Certificate file size 7,393 bytes 5,256 bytes
Admissible Q3 masks / orbits 4,051 / 140 4 ,083 / 142
Active set|A|(labeled /NF ) 16 (388 / 140) 14 (258 / 93)
Case 1 validQ4’s (P pairs) 3,258,529 (P = 896) 2,107,931 (P = 550)
Case 2b validQ4’s 152,156 69 ,373
Case 1 max numerator (/D4) 4,298,764,392 (0.699669) 4,712,792,640 (0.767056)
Case 2b max numerator (/D4) 4,292,359,672 (0.698626) 4,711,656,336 (0.766871)
Case 2a max numerator (/D4) 4,299,148,080 (0.699731) 4,711,338,212 (0.766819)
Exact certifiedπe UB 17,913,117/25,600,000 (0.699731) 4,909,159/6,400,000 (0.767056)
Exact certifiedce LB 7,686,883/25,600,000 (0.300269) 1,490,841/6,400,000 (0.232944)
Raw diagonals(d01,d12,d23,d02) (0 , 28009653, 96985040, 75234) (81 , 31620321, 144349120, 214323)
Sharp crossovers <3/4: n≥45; <7/10: n≥7993 <5/6: n≥42; <77/100: n≥884
4 Dual Zero-Float Verification and Lean 4.31.0 Scope Audit
Both integer Cholesky certificates (Table 1) were obtained via regularized cutting-plane SDP
(CLARABEL) and rounded to exact integers atS = 4000. The solver lies entirely outside the
trusted proof base; independent verification is organized in three transparent layers:
Layer 1. Primary AST-audited zero-float Python verifier.
The script verify/verify_zero_float.py audits its own AST (forbiddingfloat,
complex, /, and non-stdlib imports) and recursively verifies that every numeric value
in both JSON certificates is an exact integer. It exhaustively confirms Lemma 2.1
across all4,096 Q3-subgraphs, verifies Case 2a, Case 2b, and Case 1 for bothQ3 \v
(3,258,529 valid Case-1Q4’s) and Q3 \e (2,107,931 valid Case-1Q4’s), confirms all
four sharp finite-n crossovers, and checks Proposition 2.2 across all27 residue triples
(6/6 checks PASS).
Layer 2. Independent cross-verifier and SOS identity audit.
In verify/, verify_cross_and_invariance.py verifies Burnside’s Lemma (144 Q3-
edge orbits,6 Q2-edge types), checksStabB2 (σ)-equivariance on all˜Q23 blocks for both
certificates, and evaluatesboth sides of the global-to-local SOS identity of Lemma 3.1
in exactFraction arithmetic onQ4, Q5, and asymmetricQ5 witnesses forboth Q3 \v
and Q3 \e, obtainingLHS −RHS = 0identically in every case (5/5 checks PASS in
0.21 s).
Layer 3. Zero-dependency Lean 4.31.0 formalization.
Both TwoMatchingAndColoring.lean and EnvelopesAndBounds.lean compile under
Lean 4.31.0 with zero external dependencies, nosorry or admit, nonative_decide,
and standard axioms only. They formally prove triangle-freeness ofQ3, the pairwise-
intersecting star lemma, the resulting exact inclusion-exclusion count identities (4,051
and 4,083), Proposition 2.2 across all27 cases, Offner’s 4-coloring counterexample,
the PSD lemma dotInt_self_nonneg, exact fraction reductions and strict sepa-
rations for Theorems 1.1–1.2, and universal all-n monotonicity + sharp thresholds
(n≥45,7993,42,884) for Theorem 1.3.
For complete transparency of scope, the exhaustive millions-of-instances Case-1 and Case-2b
integer scans (and full4,096-mask Q3 enumeration) execute in Layer 1 (the primary zero-float
verifier). Layer 2 (the cross-verifier script) independently checks Burnside orbit counts,StabB2 -
equivariance, and the verbatim exactFraction global-to-local SOS identity on Q4 and Q5.
6

Layer 3 formally proves the combinatorial star-duality lemma,3-coloring lower bound, PSD
non-negativity, rational arithmetic, and all-n envelope algebra in Lean 4.
5 Open Problems
Open Problem 5.1(Exact value ofπe(Q3 \v)). Theorem 1.1 confinesπe(Q3 \v) to the interval
[2/3, 0.6997311328125] of width 0.03306. Does πe(Q3 \v) = 2/3 hold exactly (matching the
polychromatic 3-coloring of Proposition 2.2), analogous to Baber’s vertex theoremπv(Q3 \v) =
2/3 [2]?
OpenProblem 5.2(Strictseparationof πe(Q3\e) below3/4). Theorem1.2proves πe(Q3\e) ≤
0.767056 < 77/100, only 0.01706 above πe(Q3) ≥3/4. Does πe(Q3 \e) < 3/4 hold—or does
πe(Q3 \e) strictly exceedπe(Q3 \v)?
Open Problem 5.3(Higher-dimensional punctured edge separationπe(Qd\v) <πe(Qd)). In
dimension d, deleting a vertex strictly lowers the polychromatic number ford= 3(p(Q3 \v) =
3 <4 =p(Q3) [6]), andsubgraphembeddingscontinuetocoincidewithisometricembeddingsfor
all d≥3. CanQ5-lifted active-support edge flag algebras establish strict separationπe(Q4 \v) <
πe(Q4) in dimension4?
Reproducibility. All source code, both exact integer certificates, both AST-audited zero-
float verifiers, and the zero-dependency Lean 4.31.0 formalization are publicly archived under
the MIT license athttps://github.com/lluiseriksson/hypercube-edge-punctured-q3 .
References
[1] Noga Alon, Anja Krech, and Tibor Szabó. Turán’s theorem in the hypercube. SIAM
Journal on Discrete Mathematics, 21(1):66–72, 2007.
[2] Rahil Baber. Turán densities of hypercubes.arXiv preprint arXiv:1201.3587v2, 2012.
[3] József Balogh, Ping Hu, Bernard Lidický, and Hong Liu. Upper bounds on the size of 4-
and 6-cycle-free subgraphs of the hypercube.European Journal of Combinatorics, 35:75–85,
2014.
[4] Fan R. K. Chung. Subgraphs of a hypercube containing no small even cycles.Journal of
Graph Theory, 16(3):273–286, 1992.
[5] Lluis Eriksson. Breaking Offner’s 17-year barrier for the hypercube edge Turán density
πe(Q3) < 21/25 and 3-cube edge-hitting sets c(Q3) > 4/25 via an exact Q4 dichotomy.
AIRR Preprint ARR-2026-3GKGF2C5WP9DVBHM, 2026.
[6] John Goldwasser, Bernard Lidický, Ryan R. Martin, David Offner, John Talbot, and
Michael Young. Polychromatic colorings on the hypercube. Journal of Combinatorics,
9(4):631–657, 2018.
[7] Niall Graham, Frank Harary, Marilynn Livingston, and Quentin F. Stout. Subcube fault-
tolerance in hypercubes.Information and Computation, 102(2):280–314, 1993.
[8] J. Robert Johnson and John Talbot. Vertex Turán problems in the hypercube.Journal of
Combinatorial Theory, Series A, 117(4):454–465, 2010.
[9] A. V. Kostochka. Piercing the edges of then-dimensional unit cube (in Russian).Diskretnyi
Analiz, 28:55–64, 1976.
7

[10] David Offner. Polychromatic colorings of subcubes of the hypercube.SIAM Journal on
Discrete Mathematics, 22(2):450–454, 2008.
[11] David Offner. Some Turán type results on the hypercube. Discrete Mathematics,
309(9):2905–2912, 2009.
[12] Alexander A. Razborov. Flag algebras.Journal of Symbolic Logic, 72(4):1239–1282, 2007.
8
