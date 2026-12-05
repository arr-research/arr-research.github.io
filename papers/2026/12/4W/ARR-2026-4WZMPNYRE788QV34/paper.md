# Breaking the 4/5 Barrier for Punctured 4-Cubes: Exact Rational Flag-Algebra Bounds on pi_v(Q_4 \ v) and the 2-Hitting Constant gamma_4^(2)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Abstract

For an induced subgraph H of the n-dimensional hypercube Q_n, let ex_v(Q_n, H) denote the maximum cardinality of a vertex subset S of V(Q_n) whose induced subgraph contains no copy of H, and let pi_v(H) = lim_{n->infty} ex_v(Q_n, H)/2^n be its vertex Turan density. In dimension 3, Baber (2012) established the strict separation pi_v(Q_3 \ v) = 2/3 < 3/4 <= pi_v(Q_3) using flag algebras. In dimension 4, the mod-5 layer construction of Kostochka (1976) gives pi_v(Q_4) >= 4/5, whereas deleting a single mod-4 Hamming-weight layer yields pi_v(Q_4 \ v) >= 3/4, equivalently upper bounding the 2-hitting constant gamma_4^(2) := 1 - pi_v(Q_4 \ v) <= 1/4. Remarkably, the 400-orbit Q_4-level vertex flag-algebra semidefinite program (with Q_0 -> Q_2 and Q_2 -> Q_3 blocks) numerically plateaus at the Q_4 barrier 4/5 = 0.800000, leaving open whether pi_v(Q_4 \ v) is strictly separated from pi_v(Q_4). We resolve this separation unconditionally by lifting 16 active Q_4 orbits (1,188 labeled subsets across 8 active Q_3 roots) to a Q_5 three-way all-irrep flag-algebra dichotomy certified by a compact 13,283-byte exact integer Cholesky certificate (S = 4000). We prove 3/4 <= pi_v(Q_4 \ v) <= 1,010,040,779/1,280,000,000 = 0.78909435859375 < 79/100 < 4/5 <= pi_v(Q_4), equivalently gamma_4 <= 1/5 < 21/100 < 269,959,221/1,280,000,000 <= gamma_4^(2) <= 1/4, closing 21.81% of the gap between 4/5 and 3/4. In addition, we derive an explicit all-n finite-dimension envelope B_4^-(n) proving ex_v(Q_n, Q_4 \ v)/2^n < 7/8 for all n >= 78, strictly below 4/5 for all n >= 592, and strictly below 79/100 for all n >= 7086 (all sharp). The proof is audited by two independent pure-stdlib zero-float Python verifiers (including a verbatim exact Fraction global-to-local sum-of-squares identity check on Q_5 and Q_6) and a zero-dependency Lean 4.31.0 formalization of the combinatorics, rational reductions, and all-n finite-dimension crossovers.

---

Breaking the4/5 Barrier for Punctured4-Cubes:
Exact Rational Flag-Algebra Bounds onπv(Q4 \v)
and the2-Hitting Constantγ(2)
4
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2026
Abstract
For an induced subgraphH of then-dimensional hypercubeQn, letexv(Qn,H) denote
the maximum cardinality of a vertex subsetS ⊆V(Qn) whose induced subgraph contains
no copy of H, and let πv(H) = lim n→∞exv(Qn,H)/2n be its vertex Turán density. In
dimension3, Baber (2012) established the strict separationπv(Q3 \v) = 2/3 <3/4 ≤πv(Q3)
using flag algebras. In dimension4, the mod-5 layer construction of Kostochka (1976) gives
πv(Q4) ≥4/5, whereas deleting a single mod-4 Hamming-weight layer yieldsπv(Q4 \v) ≥
3/4, equivalently upper bounding the 2-hitting constant γ(2)
4 := 1 −πv(Q4 \v) ≤ 1/4.
Remarkably, the400-orbit Q4-level vertex flag-algebra semidefinite program (withQ0 →Q2
and Q2 →Q3 blocks) numerically plateaus at theQ4 barrier 4/5 = 0.800000, leaving open
whether πv(Q4 \v) is strictly separated fromπv(Q4).
We resolve this separation unconditionally by lifting16 active Q4 orbits (1,188 labeled
subsets across8 active Q3 roots) to aQ5 three-way all-irrep flag-algebra dichotomy certified
by a compact13,283-byte exact integer Cholesky certificate (S = 4000). We prove
3
4 ≤ πv(Q4 \v) ≤ 1,010,040,779
1,280,000,000 = 0.78909435859375 < 79
100 < 4
5 ≤ πv(Q4),
equivalently γ4 ≤1/5 < 21/100 < 269,959,221/1,280,000,000 ≤γ(2)
4 ≤1/4, closing21.81%
ofthegapbetween 4/5 and3/4. Inaddition, wederiveanexplicitall- nfinite-dimensionenve-
lope B−
4 (n) provingexv(Qn,Q4\v)/2n <7/8 forall n≥78, strictlybelow4/5 forall n≥592,
and strictly below79/100 for alln≥7086 (all sharp). The proof is audited by two indepen-
dent pure-stdlib zero-float Python verifiers (including a verbatim exactFraction global-
to-local sum-of-squares identity check onQ5 and Q6) and a zero-dependency Lean 4.31.0
formalization of the combinatorics, rational reductions, and all-nfinite-dimension crossovers.
1 Introduction
Let Qn denote then-dimensional hypercube graph with vertex setV(Qn) = {0,1}n, where two
vertices are adjacent if and only if they differ in exactly one coordinate. A central problem in
extremal combinatorics, originating with Kostochka [7], Erdős [3], and Johnson–Entringer [6]
and systematically developed by Alon–Krech–Szabó [1], Johnson–Talbot [5], Baber [2], and
Goldwasser–Lidický–Martin–Offner–Talbot–Young [4], is to determine the vertex Turán density
of subcubesQd and their punctured variants.
Definition(Vertex Turán density andk-hitting constant). For a finite subgraphHofQd, define
exv(Qn,H) to be the maximum size of a subsetS ⊆V(Qn) such that the induced subgraph
Qn[S] contains no copy ofH. ForH = Qd\v(the d-dimensional hypercube with a single vertex
deleted), a subsetS ⊆V(Qn) is (Qd \v)-free if and only if everyQd-subcube of Qn intersects
1
AIRR.SCIENCE  ·  ARR-2026-4WZMPNYRE788QV34 v1  [Combinatorics]  5 Dec 2026

S in at most2d −2 vertices—equivalently, its complementT = V(Qn) \S is a2-hitting setfor
all Qd-subcubes, i.e., |T ∩V(C)|≥ 2 for every d-dimensional subcube C ⊆Qn. By subcube
averaging, exv(Qn,H)/2n is non-increasing inn, so the asymptotic limits
πv(H) := limn→∞
exv(Qn,H)
2n , γ (2)
d := 1 −πv(Qd \v)
exist. By comparison,γd := 1 −πv(Qd) is the classical1-hitting constant ofQd-subcubes.
In dimension d = 2 , the punctured 2-cube Q2 \v ∼= P3 has πv(Q2 \v) = 1 /2 (every Q2
contains at most2 vertices of S, attained by taking a single parity class), strictly below the
Johnson–Entringer theorem πv(Q2) = 2 /3 [6]. In dimension d = 3, Kostochka’s mod-4 layer
construction gives πv(Q3) ≥ 3/4 [7], while deleting a mod-3 layer gives πv(Q3 \v) ≥ 2/3.
Baber [2] (Theorem 2.1(i)) proved the exact identityπv(Q3 \v) = 2 /3 using Razborov’s flag-
algebra calculus [8], thereby establishing the strict separationπv(Q3 \v) = 2/3 <3/4 ≤πv(Q3)
(see also Johnson–Talbot [5] for the conjectured sharpnessπv(Q3) = 3/4).
In dimension d = 4, the analogous separation question has remained open. On the lower-
bound side, the mod-5 Hamming-weight layer construction [7, 1] hits everyQ4 subcube in at
least 1 vertex (since the binomial weight multiplicities(1,4,6,4,1) are all at least1), yielding
πv(Q4) ≥4/5 (γ4 ≤1/5). Deleting a single mod-4 Hamming-weight layer hits everyQ4 subcube
in min(1 + 1,4,6,4) = 2 vertices, which by four-way pigeonhole yields
exv(Qn,Q4 \v)
2n ≥ 3
4 (∀n≥4), hence πv(Q4 \v) ≥3
4 and γ(2)
4 ≤1
4.
On the upper-bound side, elementaryQ4-averaging gives onlyπv(Q4\v) ≤14/16 = 7/8 = 0.875.
More surprisingly, numerically solving the Q4-level vertex flag-algebra semidefinite program
over all400 symmetry orbits of(Q4 \v)-free Q4-subsets (withQ0 →Q2 and Q2 →Q3 positive
semidefinite blocks) plateaus at4/5 = 0.800000, motivating a lift toQ5 to separateπv(Q4 \v)
strictly from Kostochka’s lower boundπv(Q4) ≥4/5.
1.1 Main Results
Byliftingasparsesubsetof 16 activeQ4 orbitstoa Q5 three-wayall-irrepflag-algebradichotomy
andcertifyingtheresultingdualmatricesinexactintegerCholeskyarithmetic, webreakthrough
the 4/5 barrier unconditionally.
Theorem 1.1 (Unconditional strict 4/5 separation for Q4 \v). The vertex Turán density of
the punctured4-cube Q4 \v and the2-hitting constantγ(2)
4 satisfy
3
4 ≤ πv(Q4 \v) ≤ 1,010,040,779
1,280,000,000 = 0.78909435859375 < 79
100 < 4
5 ≤ πv(Q4),
γ4 ≤ 1
5 < 21
100 < 269,959,221
1,280,000,000 = 0.21090564140625 ≤ γ(2)
4 ≤ 1
4.
In particular, πv(Q4 \v) < πv(Q4) and γ4 < γ(2)
4 hold unconditionally, closing a fraction
13,959,221/64,000,000 (≈21.81%) of the gap between4/5 and 3/4.
Theorem 1.2(Explicit all-nfinite-dimension envelope and sharp crossovers). For every integer
n≥5,
exv(Qn,Q4 \v)
2n ≤ B−
4 (n) := 1,010,040,779
1,280,000,000 + 11,156,141
2,000,000 (n−3)
+ 106,944,341
128,000,000 (n−4) + 10,362,843
8,000,000 (n−2)(n−3).
Moreover, B−
4 (n) is strictly decreasing forn ≥5 and satisfies the following sharp dimension
thresholds:
2

Q3 ∖v
(exact, Baber)
Q3
(UB, Baber)
Q4 ∖v
(LB, mod-4)
Q4 ∖v
(UB, Q4 SDP)
Q4 ∖v
(UB, ours)
Q4
(LB, mod-5)
0.625
0.650
0.675
0.700
0.725
0.750
0.775
0.800
0.825Vertex Turán density πv(H)
0.6667
0.7690
0.7500
0.8000
0.7891
0.8000
(a) Strict 4/5 Separation of πv(Q4 ∖v)
4/5 barrier (πv(Q4) ≥4/5)
3/4 lower bound (mod-4)
102 103 104
Hypercube dimension n (log scale)
0.78
0.80
0.82
0.84
0.86
0.88
0.90Upper bound on exv(Qn, Q4 ∖v)/2n
n = 78
n = 592
n = 7086
(b) Explicit All-n Finite-Dimension Envelope B −
4 (n)
Certified envelope B −
4 (n)
Asymptotic limit 0.789094…
7/8 (Q4 trivial, n ≥78)
4/5 separation (n ≥592)
79/100 threshold (n ≥7086)
Figure 1: Summary of Theorems 1.1 and 1.2. (a) Comparison of vertex Turán densities in
dimensions 3 and 4: while the full400-orbit Q4-level SDP plateaus at4/5 = 0 .8000, our Q5-
lifted three-way dichotomy certifiesπv(Q4 \v) ≤0.789094 ... < 79/100 < 4/5 ≤πv(Q4). (b)
The explicit all-n finite-dimension envelopeB−
4 (n) crosses 7/8 at n= 78, 4/5 at n= 592, and
79/100 at n= 7086.
(i) B−
4 (n) <7/8 for all n≥78 (while B−
4 (77) ≥7/8), improving trivialQ4-averaging;
(ii) B−
4 (n) < 4/5 for all n ≥592 (while B−
4 (591) ≥4/5), establishing strict separation below
Kostochka’s4/5 barrier in every finite dimensionn≥592;
(iii) B−
4 (n) <79/100 for all n≥7086 (while B−
4 (7085) ≥79/100).
2 Combinatorial Duality and Mod-4 vs. Mod-5 Layer Bounds
We first record the elementary combinatorial characterization of(Q4 \v)-freeness and the exact
contrast between mod-4 and mod-5 Hamming-weight layers.
Lemma 2.1(Vertex deletion duality andB4-orbit count). A vertex subsetS ⊆V(Qn) induces
no copy ofQ4 \v if and only if|S∩V(C)|≤ 14 for every Q4-subcube C ⊆Qn (equivalently,
|(V(Qn) \S) ∩V(C)|≥ 2). Inside a singleQ4, the number of admissible subsets is216 −
(16
16
)
−(16
15
)
= 65,519, which partition under the hyperoctahedral groupB4 (|B4|= 24 ·4! = 384 ) into
exactly 400 symmetry orbits (out of402 total B4-orbits of vertex subsets ofQ4).
Proof. SinceQ4 isvertex-transitive, deletinganysinglevertexfrom Q4 yieldsagraphisomorphic
to Q4 \v. We verify that every copy ofQ4 \v in Qn (whether as an arbitrary subgraph or an
induced subgraph) spans a uniqueQ4-subcube of Qn. Fix a copyH ∼= Q4 \v in Qn, and let
¯v∈V(H) be the unique vertex antipodal to the deleted vertexv in Q4. In H, the vertex¯v has
degree 4, so its four incident edges inQn flip four distinct coordinatesI = {i1,i2,i3,i4}⊂ [n];
without loss of generality translateQn so that ¯v = 0n and I = {1,2,3,4}. Thus the layer-1
neighbors ua (1 ≤a≤4) of¯v in H are precisely the four weight-1 vectors ea ∈{0,1}4 ×{0}n−4.
For each pair1 ≤a < b≤4, the vertexuab of layer2 in H is a common neighbor ofea and
eb distinct from 0n; since two vertices at Hamming distance2 in Qn have only two common
neighbors (0n and ea + eb), we are forced to haveuab = ea + eb. By the same unique-common-
neighbor property applied to pairs in layer2, each of the four layer-3 vertices uabc (1 ≤a <
b < c≤4) is forced to equalea + eb + ec. Therefore V(H) consists of all15 vertices of the
Q4-subcube C = {0,1}4 ×{0}n−4 except e1 + e2 + e3 + e4. Because every Q4-subcube is an
induced subgraph ofQn and Q4 \v is an induced subgraph ofQ4, Qn[S] contains Q4 \v if and
3

only if someQ4-subcube C satisfies |S∩V(C)|≥ 15 (equivalently,|(V(Qn) \S) ∩V(C)|≤ 1).
Finally, underB4 (|B4|= 24 ·4! = 384), the216 vertex subsets ofQ4 partition into402 orbits;
removing the two forbidden orbits (the full cube of size1 and single-vertex deletions of size16)
leaves 65,519 admissible subsets in400 orbits.
Proposition 2.2 (All-n mod-4 lower bound vs. mod-5 failure). For every n ≥4 and every
residue r∈{0,1,2,3}, the complementSn,r := {x∈{0,1}n : |x|1 ̸≡r (mod 4)}is (Q4 \v)-free.
By four-way pigeonhole,max0≤r≤3 |Sn,r|≥ 3
4 ·2n, whenceexv(Qn,Q4 \v)/2n ≥3/4 for alln≥4
and πv(Q4 \v) ≥3/4. By contrast, the mod-5 layer L(5)
n,r = {x ∈{0,1}n : |x|1 ≡r (mod 5)}
hits everyQ4 in at least1 vertex (givingπv(Q4) ≥4/5), but hits anyQ4 of base weightw ≡r
(mod 5) in exactly1 vertex, failing(Q4 \v)-freeness.
Proof. Let C ⊆Qn be anyQ4-subcube, determined by fixingn−4 coordinates with combined
Hammingweight w. Asthe 4 freecoordinatesrangeover {0,1}4, theverticesof ChaveHamming
weights w+ k with multiplicity
(4
k
)
∈{1,4,6,4,1}for k= 0,1,2,3,4. Modulo 4, the number of
vertices inC satisfying w+ k≡r (mod 4) depends only on(r−w) mod 4 ∈{0,1,2,3}, taking
the values (
4
0
)
+
(
4
4
)
= 2,
(
4
1
)
= 4,
(
4
2
)
= 6,
(
4
3
)
= 4,
all of which are at least2. Thus |Sn,r ∩V(C)|≤ 14 for everyC, soSn,r is (Q4 \v)-free. Since
the four residue classes partition{0,1}n, the smallest class has cardinality at most2n/4, so its
complement has size at least3
4 ·2n. For modulus5, the five residue counts are(1,4,6,4,1), all
≥1, giving πv(Q4) ≥4/5 by five-way pigeonhole, while(r−w) ≡0 (mod 5) gives exact hit
count 1 <2.
3 The Q5 Three-Way All-Irrep Flag-Algebra Dichotomy
Why does the Q4-level flag-algebra SDP plateau at4/5? For any S ⊆V(Qn) (n ≥5), we
combine three positive semidefinite flag-algebra blocks living at scalesQ4 and Q5:
(1) Q0 →Q2 block (Q(t)
02 , t∈{0,1}, size6 ×6): Rooted at a single vertexv ∈V(Qn) with
indicator t= 1S(v) ∈{0,1}, each unordered pair of directionsI = {a,b}∈
([n]
2
)
induces a
Q2-flag indexed by the6 isomorphism typesf(v,I) = (1S(v⊕ea) +1S(v⊕eb)) + 31S(v⊕
ea⊕eb) ∈{0,..., 5}. For PSD matricesQ(0)
02 ,Q(1)
02 ∈Z6×6
⪰0 (given as integer Gram products
LL⊤),
Σ02(S) := 1
96 N4(n) S2sc
∑
v∈V(Qn)
∑
I,J∈([n]
2 )
Q(1S(v))
02 [f(v,I),f(v,J)] ≥ 0,
where Nk(n) :=
(n
k
)
2n−k is the number ofQk-subcubes inQn and Ssc = 4000 is the integer
Cholesky scale. Splitting (I,J ) by overlap |I ∩J|∈{ 0,1,2}decomposes Σ02(S) into a
Q4-local term (|I ∩J|= 0, 96 ordered pairs perQ4), a Q3-overlap residual (|I ∩J|= 1,
48N3(n)/(96N4(n)) = 4/(n−3)), and aQ2-diagonal residual (I = J, 4N2(n)/(96N4(n)) =
2/((n−2)(n−3))).
(2) Q2 →Q3 block (Q(σ)
23 , σ ∈{0,1,3,6,7,15}, size 16 ×16): Rooted at an orientedQ2-
subcube R with induced 4-bit pattern σ = S|R, each remaining direction c /∈ dirs(R)
extends R to a parallel Q2-face R⊕ec with 4-bit pattern ec ∈{0,..., 15}. For Q(σ)
23 =
L(σ)
23 (L(σ)
23 )⊤∈Z16×16
⪰0 (setting Q(τ)
23 := 0 whenever τ /∈{0,1,3,6,7,15}),
Σ23(S) := 1
384 N4(n) S2sc
∑
R ori. Q2
∑
c1,c2 /∈dirs(R)
Q(S|R)
23 [ec1,ec2] ≥ 0.
4

Splitting into c1 ̸= c2 (384 ordered triples per Q4) and c1 = c2 (48N3(n)/(384N4(n)) =
1/(n−3)) decomposesΣ23(S) into aQ4-local term plus an explicitO(1/(n−3)) diagonal
residual.
(3) Q3 →Q4 lifted block (Q(ρ)
34 , ρ ∈R3, supported on A): Let A ⊂{0,..., 399}be a
chosen subset of|A|= 16 active Q4-orbits (1,188 labeled Q4-masks), and letR3 be the set
of 8 canonical B3-representatives of Q3-facets appearing inside A. For each ρ ∈R3, let
E(ρ) be the set of parallelQ3-extensions e∈{0,..., 255}such that(ρ,e) forms aQ4-mask
belonging toA. Given a raw integer Cholesky factorL(ρ)
34 on E(ρ), we symmetrize over the
stabilizer StabB3(ρ) and scale bym(ρ) = 48/|StabB3(ρ)|:
˜Q(ρ)
34 := m(ρ)
∑
π∈StabB3(ρ)
PπL(ρ)
34 (L(ρ)
34 )⊤P⊤
π ⪰ 0,
which is both PSD andStabB3(ρ)-equivariant, and equals the exact sum over all48 orien-
tations of the rootQ3. Summing over all unorientedQ3-subcubes R in Qn and all pairs
c1,c2 /∈dirs(R) gives
Σ34(S) := 1
3840 N5(n) S2sc
∑
R∈Q3(Qn)
∑
c1,c2 /∈dirs(R)
˜Q(canon(S|R))
34 [˜ec1,˜ec2] ≥ 0,
where ˜ec is the canonicalized parallelQ3-extension (contributing0 whenever (R,ec) /∈A).
Off-diagonal terms (c1 ̸= c2) lift cleanly ontoQ5-subcubes (3840 oriented triples perQ5),
while diagonal terms (c1 = c2) yield an explicitO(1/(n−4)) residual supported solely on
Q4-subcubes inA.
Lemma 3.1 (Exact global-to-local SOS identity onQn). Let D4 := 384 S2
sc = 6,144,000,000
and D5 := 3840 S2
sc = 61,440,000,000. For each admissibleQ4-subcubeH, letf4(H) ∈Z denote
its exact integerQ4-score combining vertex density (24S2
sc|S∩V(H)|), theQ02 off-diagonal sum
(factor 4), and theQ23 off-diagonal sum (factor2). For each admissibleQ5-subcubeW, define
its totalQ5-score
F5(W) :=
∑
H∈F4(W)
f4(H) +
∑
R∈Q3(W)
c1̸=c2∈dirs(W)\dirs(R)
˜Q(canon(S|R))
34 [˜ec1,˜ec2] ∈Z,
where F4(W) denotes the 10 Q4-facets of W. Then for every n ≥5 and every (Q4 \v)-free
S ⊆V(Qn),
|S|
2n + Σ02(S) + Σ23(S) + Σ34(S) = 1
N5(n) D5
∑
W∈Q5(Qn)
F5(W)
+ R(1)
02 (S) + R(2)
02 (S) + R23(S) + R34(S),
(1)
where the four nonnegative-bounded finite-n residuals satisfy
R23(S) ≤ C23
n−3, R (1)
02 (S) ≤ C(1)
02
n−3, R 34(S) ≤ C34
n−4, R (2)
02 (S) ≤ C(2)
02
(n−2)(n−3),
with C23,C(1)
02 ,C34,C(2)
02 equal to the exact maxima of the corresponding local diagonal sums over
all 22 Q3-types, 6 Q2-types, and16 active Q4-orbits.
Proof. Each vertex ofQn belongs to the same fraction ofQ4-subcubes, and eachQ4-subcube
belongs to the same fraction ofQ5-subcubes, so averaging|S∩V(H)|/16 overH ∈Q4(Qn) and
averagingf4(H)/D4 overthe 10 facetsof W ∈Q5(Qn) recovers|S|/2n plustheoff-diagonalparts
5

Table 1: Exact integer certificate summary for Theorem 1.1 and Theorem 1.2 (Ssc = 4000 ,
D5 = 61,440,000,000, certificate size13,283 bytes).
Quantity Exact Integer / Fraction Decimal Value Domain Audited
Case 2a max (kA ≤1) 48,481,642,608/D5 0.789089235156 400 Q4-orbits
Case 2b max (opp.A-pair) 47,648,766,368/D5 0.775533306771 81 facet profiles
Case 1 max (adj.A-pair) 48,481,957,392/D5 0.789094358594 506 pairs /126,018 reps
Certified πv(Q4 \v) UB 1,010,040,779/1,280,000,000 0 .789094358594 Global (n→∞)
Certified γ(2)
4 LB 269,959,221/1,280,000,000 0 .210905641406 Global (n→∞)
C23 (Q2 →Q3 diag.) 61,701,051/16,000,000 3 .856315687500 22 Q3-types
C(1)
02 (Q0 →Q2 ov-1) 27,548,077/16,000,000 1 .721754812500 22 Q3-types
C34 (Q3 →Q4 diag.) 106,944,341/128,000,000 0 .835502664063 400 Q4-orbits (384 zero)
C(2)
02 (Q0 →Q2 diag.) 10,362,843/8,000,000 1 .295355375000 6 Q2-types
of Σ02(S) and Σ23(S) with exact denominatorsD4 and D5 = 10D4. Similarly, the off-diagonal
part of Σ34(S) equals the Q5-average of the second sum inF5(W) divided byD5. Collecting
the diagonal terms gives (1) identically. BecauseΣ02(S),Σ23(S),Σ34(S) ≥0, dropping them
from the left-hand side immediately yields
|S|
2n ≤ maxW F5(W)
D5
+ C23 + C(1)
02
n−3 + C34
n−4 + C(2)
02
(n−2)(n−3).
3.1 Three-Way Exhaustive Dichotomy Over All AdmissibleQ5-Subcubes
Enumerating all(Q4 \v)-free subsets ofQ5 directly (a subspace of232 masks) is computationally
prohibitive. Because ˜Q34 is nonzeroonly when bothQ4-extensions (R,ec1) and (R,ec2) belong
to the 16-orbit active set A, every admissible Q5-subcube W falls into exactly one of three
mutually exclusive cases depending on how many of its10 Q4-facets lie inA:
• Case 2a (kA ≤1 facet in A): No pair of facets inA exists, so the ˜Q34 sum on W is
identically 0. Hence
F5(W) ≤ max
(
10 M/∈A, MA + 9M/∈A
)
,
where MA := maxo∈Af4(o) and M/∈A := maxo/∈Af4(o).
• Case 2b (kA = 2 opposite facets inA, zero adjacentA-pairs): The 10 facets ofQ5
form 5 opposite pairs; two facets share aQ3 if and only if they are not opposite. Thus if no
twoA-facets are adjacent, there can be at most2 facets inA(forming a single opposite pair),
and ˜Q34 is again identically0 on W. Fixing the first opposite facet up toB4-symmetry
(16 choices) and ranging the second over all1,188 labeled masks inA produces all 8 side
Q4-facets deterministically; requiring all8 side facets to be admissible and lie outsideA
reduces the entire case to81 exact orbit multisets.
• Case 1 (≥1 adjacent pair of facets inA): Up toB5-symmetry, we place an adjacentA-
pair along coordinates3 and 4 sharing the rootQ3 (bits 0 ... 7) in canonical representative
ρ ∈R3 (|R3|= 8). The two adjacentA-facets determine extensionse1,e2 ∈E(ρ), which
we reduce modulo StabB3(ρ) and the swap (e1,e2) ↔(e2,e1) to exactly 506 unordered
pairs. For each pair(ρ,e1,e2), only the single oppositeQ3-corner c∈{0,..., 255}remains
free; testing admissibility of all10 Q4-facets yields exactly126,018 validQ5-representatives
across all506 pairs, on each of whichF5(W) is evaluated in exact arbitrary-precision integer
arithmetic.
6

4 Exact Certificate Verification and Transparent Proof-Scope
Audit
The certificate certs/cert_q4minus_v.json (13,283 bytes) was generated via cutting-plane
semidefinite programming using CLARABEL and rounded to exact integers at scaleSsc =
4000 (Table 1). Crucially, the floating-point solver isentirely outside the trusted proof base:
certification rests exclusively on exact integer/rational verification and formal theorem proving,
with a transparent separation of verification scope:
Layer 1. Primary AST-audited zero-float Python verifier.
Implemented inverify/verify_zero_float.py, this verifier audits its own abstract
syntax tree (forbiddingfloat, complex, division operator/, and non-stdlib imports)
and recursively verifies that every numeric entry ofcert_q4minus_v.json is an exact
integer. From scratch, it enumerates all400 (Q4 \v)-free B4-orbits (65,519 masks),
builds all integer PSD Gram matricesLL⊤, checks Case 2a, all81 Case-2b profiles,
and all126,018 Case-1 representatives, confirms
max(Case 1, Case 2b, Case 2a) = 48,481,957,392 = 1,010,040,779
1,280,000,000 ·D5,
and computes all four sharp finite-n residual constants and crossovers (895 ms run-
time).
Layer 2. Independent cross-verifier and SOS identity audit.
In verify/, the scriptverify_cross_and_invariance.py verifies all Burnside orbit
counts(Q2: 6, Q3: 22, Q4: 402 total/ 400 good), checksthemod-4 layerwitnessacross
Q4,Q5,Q6,Q7, audits exactStabB3(ρ)-equivariance of all8 ˜Q34 blocks and confirms
zero support on all384 non-A Q4-orbits, independently re-verifies Case 2a and all81
Case-2b profiles, and evaluatesboth sides of the global-to-local SOS identity (1) in
exact Fraction arithmetic on four distinct(Q4 \v)-free hypercube graphs (Q5 mod-4,
Q5 asymmetric, Q6 mod-4, Q6 asymmetric), obtainingLHS −RHS = 0 identically on
all four (0.8 s runtime).
Layer 3. Zero-dependency Lean 4.31.0 formalization.
Implemented inlean/PuncturedQ4/DualityAndBounds.lean, this module compiles
with zero external libraries, zerosorry, zeroadmit, zeronative_decide, and stan-
dard axioms only (propext, Classical.choice, Quot.sound). It formally proves
Lemma 2.1’s exact count65,519, Proposition 2.2’s all-n mod-4 hitting counts (≥2)
and four-way pigeonhole lower bound (≥3/4), the mod-5 hitting counts (≥1) and
2-hitting counterexample (1 <2), the PSD lemmadotInt_self_nonneg, exact frac-
tion reduction and the certified upper-bound inequalities3/4 < optNum/optDen <
79/100 <4/5 (establishing 3/4 ≤πv(Q4 \v) <79/100 <4/5), the21.81% gap-closure
bound, and universal all-n monotonicity ofB−
4 (n) proving all three sharp crossovers
of Theorem 1.2 (n≥78, n≥592, n≥7086).
For complete transparency of scope, the exhaustive126,018-representative Case-1 integer
scan is executed in Layer 1 (verify_zero_float.py). Layer 2 (the cross-verifier script) in-
dependently verifies Burnside orbit counts,StabB3-equivariance, zero non-A support, Case 2a,
Case 2b, and the verbatim global-to-localFraction SOS identity onQ5 and Q6. Layer 3 for-
mally proves the combinatorial duality, PSD non-negativity, rational reductions, and universal
all-n finite-dimension envelope algebra in Lean 4.
7

5 Open Problems
Theorem 1.1 opens three concrete directions for further work on vertex Turán densities and
k-hitting constants in high-dimensional hypercubes:
Open Problem 5.1(Exact value ofπv(Q4 \v)). Does πv(Q4 \v) equal the mod-4 layer lower
bound 3/4 (analogous to Baber’s exact theoremπv(Q3 \v) = 2 /3 [2]), or does there exist a
(Q4 \v)-free construction of asymptotic density strictly exceeding3/4?
Open Problem 5.2(Strict separation ofπv(Qd \v) <πv(Qd) for alld≥5). In dimensiond,
the mod-(d+1) layer givesπv(Qd) ≥d/(d+1) while the mod-dlayer givesπv(Qd\v) ≥(d−1)/d
(since
(d
0
)
+
(d
d
)
= 2 and
(d
k
)
≥d ≥2 for 1 ≤k ≤d−1). Is πv(Qd \v) < d/(d+ 1) for every
d≥5, and canQd+1-lifted sparse active-set certificates resolved= 5 (πv(Q5 \v) <5/6)?
Open Problem 5.3(Higher k-hitting hierarchy γ(k)
4 in Q4). For k ≥3, let γ(k)
4 denote the
minimum asymptotic density of a subsetT ⊆V(Qn) intersecting everyQ4-subcube in at least
k vertices. What is the sharpest separation betweenγ(2)
4 and γ(3)
4 , and what is the minimum
dimension n0 at whichexv(Qn,Q4 \v)/2n <4/5 (Theorem 1.2 provesn0 ≤592)?
Reproducibility. Allsourcecode, the 13,283-byteexactintegercertificate, bothAST-audited
zero-float verifiers, and the zero-dependency Lean 4.31.0 project are publicly archived under the
MIT license athttps://github.com/lluiseriksson/hypercube-vertex-punctured-q4 .
References
[1] Noga Alon, Anja Krech, and Tibor Szabó. Turán’s theorem in the hypercube.SIAM Journal
on Discrete Mathematics, 21(1):66–72, 2007.
[2] Rahil Baber. Turán densities of hypercubes.arXiv preprint arXiv:1201.3587, 2012.
[3] Paul Erdős. On some problems in graph theory, combinatorial analysis and combinatorial
number theory.Graph Theory and Combinatorics (Cambridge, 1983), pages 1–17, 1984.
[4] John Goldwasser, Bernard Lidický, Ryan R. Martin, David Offner, John Talbot, and Michael
Young. Polychromatic colorings on the hypercube.Journal of Combinatorics, 9(4):631–657,
2018.
[5] J. Robert Johnson and John Talbot. Vertex Turán problems in the hypercube.Journal of
Combinatorial Theory, Series A, 117(4):454–465, 2010.
[6] K. A. Johnson and R. Entringer. Largest induced subgraphs of then-cube that contain no
4-cycles. Journal of Combinatorial Theory, Series B, 46(3):346–355, 1989.
[7] E. A. Kostochka. Piercing the edges of the n-dimensional unit cube. Diskretny˘ ı Analiz,
28:55–64, 1976. In Russian.
[8] Alexander A. Razborov. Flag algebras.Journal of Symbolic Logic, 72(4):1239–1282, 2007.
8
