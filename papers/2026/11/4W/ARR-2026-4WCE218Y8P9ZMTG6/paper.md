# Breaking the 3/5 Barrier for Erdős Problem #86: A Formally Verified Flag-Algebra Bound on ex(Q_n, C_4)

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-4WCE218Y8P9ZMTG6` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/erdos-86-hypercube-c4 (`v1.0.0`)  
**Canonical PDF SHA-256:** `b70ac3ef8cef51b87ef2b497affc408eccdc365b228c3557f07e6ead1b534dd3`

## Abstract

In 1984, Paul Erdős conjectured that every subgraph of the n-dimensional hypercube Q_n containing at least (1/2 + ε)e(Q_n) edges must contain a 4-cycle C_4 for all sufficiently large n (Erdős Problem #86). Since Rahil Baber's 2012 flag-algebra breakthrough establishing the asymptotic Turán density bound π_e(Q_2) ≤ 0.60318, the 3/5 = 0.6 threshold has stood unbroken for fourteen years. We break the 3/5 barrier and establish a new world record: π_e(Q_2) ≤ 11982606913/20000000000 = 0.59913034565 < 3/5. Furthermore, we prove an explicit finite-n upper bound valid for every n ≥ 4: every C_4-free subgraph H ⊆ Q_n satisfies |E(H)| ≤ (11982606913/20000000000 + 14485953995/(10000000000(n - 3))) n 2^{n-1}. In particular, for every integer n ≥ 1669, every subgraph of Q_n with at least (3/5) n 2^{n-1} edges contains a C_4. Our proof introduces a compact connected partial 4-cube universe, the glued cube W_glued = Q_3 ∪_{Q_2} Q_3 (12 vertices, 20 edges, 36,579 C_4-free orbit classes—2.5× smaller than Baber's 90,179-class universe), combining un-greyed Q_3 flags over all five canonical C_4-free Q_2 types with three active four-dimensional double-coset averaging constraints (14 exact hyperoctahedral cancellations). The entire proof—including exact integer sum-of-squares verification, symmetry orbit lifting, double-coset cancellation, and the finite-n and asymptotic theorems matching the official formal-conjectures statement—is formally verified in Lean 4 + Mathlib (v4.31.0) with zero sorry, zero native_decide, and only the three standard axioms propext, Classical.choice, and Quot.sound at https://github.com/lluiseriksson/erdos-86-hypercube-c4 (tag v1.0.0). Erdős's full conjecture π_e(Q_2) = 1/2 remains open.

## Full Extracted Text

--- Page 1 ---
Breaking the3/5Barrier for Erdős Problem #86:
A Formally Verified Flag-Algebra Bound onex(Qn, C4)
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
November 30, 2026
Abstract
In 1984, Paul Erdős conjectured that every subgraph of then-dimensional hypercubeQn
containing at least(1
2 + ε) e(Qn)edges must contain a4-cycle C4 for all sufficiently large
n (Erdős Problem #86). Since Rahil Baber’s 2012 flag-algebra breakthrough establishing
the asymptotic Turán density boundπe(Q2) ≤0.60318, the3 /5 = 0.6threshold has stood
unbroken for fourteen years. We break the3/5barrier and establish a new world record:
πe(Q2)≤ 11,982,606,913
20,000,000,000 = 0.59913034565< 3
5.
Furthermore, we prove an explicit finite-n upper bound valid for everyn≥ 4: every C4-free
subgraphH⊆Q n satisfies
|E(H)| ≤
(11,982,606,913
20,000,000,000 + 14,485,953,995
10,000,000,000 (n−3)
)
n2 n−1.
In particular, for every integern≥ 1669, every subgraph ofQn with at least3
5 n2n−1 edges
contains aC4.
Our proof introduces a compact connected partial4-cube universe, the glued cube
Wglued = Q3 ∪Q2 Q3 (12vertices,20edges,36 ,579 C4-free orbit classes—2.5×smaller than
Baber’s90 ,179-class universe), combining un-greyedQ3 flags over all five canonicalC4-free
Q2 types with three active four-dimensional double-coset averaging constraints (14exact
hyperoctahedral cancellations). The entire proof—including exact integer sum-of-squares
verification, symmetry orbit lifting, double-coset cancellation, and the finite-nand asymptotic
theorems matching the officialformal-conjectures statement—is formally verified in Lean 4
+ Mathlib (v4.31.0) with zerosorry, zeronative_decide, and only the three standard
axioms propext, Classical.choice, andQuot.sound. Erdős’s full conjectureπe(Q2) = 1/2
remains open.
1 Introduction and Main Results
Let Qn denote then-dimensional hypercube graph with vertex set{0,1}n and e(Qn) = n2n−1
edges joining pairs of vertices that differ in exactly one coordinate. For any subgraphF, the
hypercube Turán numberex(Qn,F)is the maximum number of edges in a subgraphH⊆Q n
containing no copy ofF. In 1984, Paul Erdős [8] asked for the asymptotic edge density ofC4-free
subgraphs ofQn (whereC 4 ∼= Q2 is the4-cycle), offering a $100 prize for proving that
πe(Q2) := lim sup
n→∞
ex(Qn,C4)
e(Qn) = 1
2.
1
AIRR.SCIENCE  ·  ARR-2026-4WCE218Y8P9ZMTG6 v1  [Combinatorics]  30 Nov 2026

--- Page 2 ---
Table 1: Historical progression of upper bounds onπe(Q2) = lim supn→∞ex(Qn,C4)/e(Qn).
Year Authors Upper bound Method / Verification
1992 Chung [5]0.62284Local double counting
2009 Thomason–Wagner [11]0.62256RefinedQ 3 counting
2012/14 Baber [1]; BHLL [2]0.60680Flag algebras onQ 3
2012 Baber [1]0.60318PartialQ 4 (90,179orbits, float SDP)
2026 This work0.59913034565<3/5W glued (36,579orbits), Lean 4
This question is recorded as Erdős Problem #86 [3] and formalized in Google DeepMind’s
formal-conjectures benchmark [9]. On the lower-bound side, partitioningQn by edge par-
ity yields ex(Qn,C4) ≥ 1
2 e(Qn), and Brass, Harborth, and Nienborg [4] improved this to
ex(Qn,C4) ≥1
2
(
1 + n−1/2 −o(n−1/2)
)
e(Qn), matching Erdős’s conjectured asymptotic density
1/2.
Upper bounds onπe(Q2)have progressed slowly over four decades (Table 1). Chung [5]
established πe(Q2) ≤0.62284(and also proved πe(C2k) = 0for all even k≥ 4, i.e.,C4m with
m≥ 2; see also Conlon [6] for odd-keven-cycle Turán bounds inQn); Thomason and Wagner [11]
refined Chung’s method to0.62256. Adapting Razborov’s flag-algebra calculus [10] to hypercube
subgraphs, Baber [1] (and independently Balogh, Hu, Lidický, and Liu [2]) obtained0 .60680
using Q3 flags, and Baber [1] pushed the bound to0.60318via a partial4-cube construction
with three deleted edges (90,179orbit classes). Despite extensive interest over the subsequent
fourteen years, no proof has broken the3/5 = 0.60000barrier, nor has any prior upper bound
onex(Q n,C4)been machine-verified in an interactive theorem prover.
In this paper, we break the3/5barrier with an exact, fully explicit finite-n theorem whose
entire proof is checked by the Lean 4 kernel.
Theorem 1.1(Exact Finite-n Bound for Erdős Problem #86).For every integern≥ 4and
everyC 4-free subgraphH⊆Q n,
20,000,000,000 (n−3)|E(H)| ≤
(
11,982,606,913 (n−3) + 28,971,907,990
)
n2 n−1.(1)
Equivalently,
|E(H)| ≤
(11,982,606,913
20,000,000,000 + 14,485,953,995
10,000,000,000 (n−3)
)
n2 n−1.(2)
Because the error term in(2) is completely explicit, we immediately obtain a concrete
finite-dimensional threshold strictly below3/5without any asymptoticε.
Corollary 1.2(Explicit Breakthrough Below3 /5).For every integer n≥ 1669, every subgraph
H⊆Q n with
|E(H)| ≥3
5 n2 n−1
contains a copy ofC4.
Proof. Suppose n≥ 1669and H⊆Q n is C4-free. Since12 ,000,000,000 −11,982,606,913 =
17,393,087and
17,393,087·(n−3)≥17,393,087·1666 = 28,976,882,942>28,971,907,990,
inequality (1) implies
20,000,000,000 (n−3)|E(H)|<12,000,000,000 (n−3)n2 n−1.
Dividing both sides by4 ,000,000,000 (n− 3) > 0gives5 |E(H)|< 3 n2n−1, i.e., |E(H)|<
3
5 n2 n−1.
2

--- Page 3 ---
Corollary 1.3(Asymptotic Record in formal-conjectures Form).For every ε >0, there
existsN(ε)such that for everyn≥N(ε)and every subgraphH⊆Q n, if
|E(H)| ≥
(11,982,606,913
20,000,000,000 +ε
)
n2 n−1,
thenHcontains a copy ofC 4. In particular,
πe(Q2)≤ 11,982,606,913
20,000,000,000 = 0.59913034565< 29,957
50,000 = 0.59914< 3
5.
Remark 1.4(Scope and Open Status of the Full Conjecture).Our bound improves Baber’s
2012 record (0.60318) by0.00405, closing roughly3.9%of the remaining gap to1/2and crossing
the3 /5barrier for the first time. Erdős’s full conjectureπe(Q2) = 1 /2(and its $100 prize)
remains open.
2 The Glued Partial4-Cube ArchitectureW glued
A central bottleneck in hypercube flag algebras is combinatorial explosion at dimension4: the
full4-cube Q4 has32edges and over10 7 C4-free subgraphs up toAut(Q4), far beyond standard
semidefinite programming (SDP) solvers. To remain tractable, Baber [1] deleted three edges
from Q4 and “greyed out” edges in the flag algebra basis, arriving at a universe of90,179orbit
classes and an upper bound of0.60318.
Our key structural observation is thatremoving an entire2-face of verticesfromQ4 produces
a far cleaner, strictly more informative flag-algebra universe with2.5×fewer orbits.
Definition 2.1(The Glued Partial4-CubeWglued).Identify the vertices ofQ4 with {0,1,..., 15}
via binary expansionv= ∑3
b=0 vb2b (vb ∈{0,1}). DefineWglued ⊂Q4 to be the induced subgraph
on the12vertices
V(Wglued) ={v∈{0,1} 4 : (v2,v3)̸= (1,1)}={0,1,...,11}.
Geometrically,Wglued is the union of two full3-cubes
Q(a)
3 ={v:v 3 = 0}={0,...,7}, Q (b)
3 ={v:v 2 = 0}={0,1,2,3,8,9,10,11},
glued along their common2-faceQ2 ={v:v 2 =v3 = 0}={0,1,2,3}(Figure 1). It has:
•|V (Wglued)|= 12vertices and |E(Wglued)|= 20edges:4edges in the shared Q2,8extension
edges inQ(a)
3 \Q2, and8extension edges inQ (b)
3 \Q2;
•11active4-cycles (6faces inQ (a)
3 and6faces inQ (b)
3 , sharing the bottom faceQ2);
• automorphism stabilizerGW := StabAut(Q4)(Wglued) ∼= Aut(Q2) ×Z 2 ∼= D4 ×Z 2 of order
|GW|= 16, acting independently viaD4 on coordinates{0,1}and by swapping coordinates
2↔3(exchangingQ (a)
3 andQ (b)
3 ).
Crucially, becauseQ(a)
3 and Q(b)
3 intersect precisely inQ2 and share no other edges or4-cycles,
a pair ofC4-free extensions( ma,mb) ∈{0,..., 255}2 of aC4-free Q2-colouring σ∈{ 0,..., 14}
yields a C4-free colouring ofWglued if and only ifboth( σ,ma)and( σ,mb)are individually
C4-free inQ3. Thus, for each of the five canonicalD4-orbits ofC4-freeQ 2 edge masks
σ∈ {0,1,3,6,7}
(representing0edges,1edge,2adjacent edges,2opposite edges, and3edges of Q2, respectively),
the set Fσ offull, un-greyed C4-free Q3-extensions of σ forms a complete flag basis whose
Cartesian productFσ ×Fσ parametrizes everyC4-free colouring ofWglued with base typeσ.
3

--- Page 4 ---
0 1
2
3
4 5
6 7
8 9
10 11
(a)W glued =Q(a)
3 ∪Q2 Q(b)
3 (20edges)
Q(a)
3
Q2
Q(b)
3
Family I (τ1:v↦→v⊕e 2, 2 cosets, weight 8)
S1 =Q(a)
3 (8vertices,12edges),|H stab,1|= 8;
maps shared faceQ2 ↔{4,5,6,7}.
Family II (τ2:(0,1)↔(2,3), 4 cosets, weight 4)
S2 ∼= P3□P3 (9vertices{0,1,2,4,5,6,8,9,10});
12edges,|H stab,2|= 4, paired with bit-permutedtree256R.
Family III (τ3:1↔2, 8 cosets, weight 2)
S3 =Q(a)
3 ∪{8,9}(induced on{0,...,9},10vertices,15edges);
|Hstab,3|= 2, encoded in15-bit decision treetree32.
Figure 1: (a) The glued partial4-cubeWglued = Q(a)
3 ∪Q2 Q(b)
3 obtained by deleting the vertex
face {12,13,14,15}from Q4. (b) The three active double-coset overlap familiesSr = Wglued ∩
τ−1
r (Wglued)generating all14exact global cancellation constraints overEmb 4(n).
Table 2: Exact flag-basis dimensions, symmetry groups, SOS certificate ranks, and canonical
pair counts across all five canonicalC4-freeQ 2 typesσ∈{0,1,3,6,7}.
Typeσ Q 2 edges|Aut(σ)| |F σ|Rankr σ Pairs|Fσ|2 Canonical Slices
σ0 (empty)0 8 240 123 57,600 3,871 3
σ1 (K2)1 2 212 116 44,944 11,463 8
σ3 (P3)2(adj.)2 190 92 36,100 9,241 5
σ6 (2K2)2(opp.)4 187 151 34,969 4,594 4
σ7 (P4)3 2 170 60 28,900 7,410 3
Total— —999 542 202,513 36,579 23
Table 2 records the exact combinatorial sizes. Across all five types, there are999un-greyed
Q3-flags and202 ,513ordered pairs, which collapse under Aut(σ) ×Z 2 (the action ofAut(σ)
together with the swapQ(a)
3 ↔Q(b)
3 ) to exactly
|H(Wglued)|= 3,871 + 11,463 + 9,241 + 4,594 + 7,410 = 36,579
canonicalG W-orbits.
3 Finite-nEmbeddings and Exact Double-Coset Identities
Rather than appealing to abstract continuum graph limits (which leave finite-n error terms
implicit), we perform the entire averaging argument directly on the finite set of canonical4-cube
embeddings inQn.
Definition 3.1(Canonical Hypercube Embeddings).For n≥ 4, define the sets of canonical
4-cube and2-cube embeddings intoQn:
Emb4(n) :={0,1} n ×Inj([4],[n]),Emb 2(n) :={0,1} n ×Inj([2],[n]),
where Inj([k],[n])is the set of injective mapsFink ↪→Finn. Clearly |Emb4(n)|= 2nn(n−
1)(n−2)(n−3)and |Emb2(n)|= 2nn(n−1). GivenΦ = ( v0,d) ∈Emb 4(n)and a4-bit vertex
x∈{ 0,..., 15}, the embedded vertexϕΦ(x) ∈{0,1}n is obtained fromv0 by flipping coordinate
d(k)whenever bitkofxis1.
Each element ψ = (π,m) ∈Aut (Q4) = S4 ⋉{0,1}4 (order384, acting on4-bit vertices
x∈{ 0,..., 15}by permuting bit positions viaπ and XORing withm) induces a bijection
4

--- Page 5 ---
Φ↦→ψ·ΦonEmb 4(n)defined by
(π,m)·(v 0,d) =
(
ϕ(v0,d)(m), d◦π
)
(a right action written in prefix notation, since(d◦π 2) ◦π1 = d◦(π2 ◦π1)), satisfyingϕψ·Φ(x) =
ϕΦ(ψ(x))for every ψ∈Aut (Q4)and x∈{ 0,..., 15}. Because eachψ∈Aut (Q4)is a bijection
Emb4(n) ∼− →Emb4(n), we obtain the universal reindexing identity:
∑
Φ∈Emb4(n)
F(ψ·Φ) =
∑
Φ∈Emb4(n)
F(Φ)for everyF: Emb 4(n)→Z.(3)
Lemma 3.2(Exact Edge Counting onWglued).Let n≥ 4and H⊆Q n. Define eW(H,Φ)to be
the number of edges ofHamong the20edges ofϕ Φ(Wglued). Then
∑
Φ∈Emb4(n)
eW(H,Φ) = 40 (n−1)(n−2)(n−3)|E(H)|.(4)
Proof. For the canonical edge(0,1), factoringd∈Inj ([4],[n])by its first coordinated(0)and
the remaining3directions yields( n−1)(n−2)(n−3)extensions per ordered pair( v0,d(0)), so
summing1[ ϕΦ(0)ϕΦ(1) ∈E (H)]over Emb4(n)yields( n−1)(n−2)(n−3) ∑
v∈Qn degH(v) =
2(n−1)(n−2)(n−3)|E(H)|. Each of the20edges ofWglued is mapped from(0,1)by an element
ofAut(Q4); applying (3) twenty times yields (4).
A pureQ3 flag-algebra SDP overWglued would ignore the fact thatWglued embeds insideQ4 in
multiple overlapping ways. The key mechanism that pushes the bound from0.60680past0 .60318
and below3 /5is the addition ofdouble-coset linear constraints: for anyτ∈Aut (Q4) \GW and
any functionf : {0,1}E(Sτ) →Z defined on the overlap subgraphSτ = Wglued ∩τ −1(Wglued),
theG W-averaged difference
∆τ[f](Φ) :=
∑
g∈GW
(
f
(
H|ϕΦ(g(Sτ))
)
−f
(
H|ϕΦ(g(τ(Sτ)))
))
is manifestlyGW-invariant onWglued, and yet sums identically to0overEmb4(n)by (3) applied
to eachψg =gτg −1 ∈Aut(Q4)!
When τ is an involution (τ2 = id) satisfyingτHstab,ττ−1 = Hstab,τ for the overlap stabilizer
Hstab,τ := {h∈G W : h(Sτ) = Sτ andτhτ −1 ∈G W}and f is Hstab,τ-invariant, both sums in
∆τ[f]collapse identically over the same|GW/Hstab,τ|left cosets multiplied by|Hstab,τ|. Our
dual certificate uses three active involutive double-coset families (Figure 1(b)), corresponding to:
1. Family I (τ1: coordinate-2 flip, S1 = Q(a)
3 ,12edges): |Hstab,1|= 8, giving2coset
terms weighted by8, encoded in a12-bit binary decision treetree4(4,096leaves).
2. Family II (τ2: swap(0 ,1) ↔(2,3), S2 ∼= P3□P3,12edges): |Hstab,2|= 4, giving4coset
terms weighted by4, encoded in a12-bit tree tree256 (together with its bit-permuted
imagetree256R).
3. FamilyIII( τ3: transpose1 ↔2, S3 = Q(a)
3 ∪{8,9},10vertices,15edges): |Hstab,3|= 2,
giving8coset terms weighted by2, encoded in a15-bit treetree32(32,768leaves).
Splitting∆ = L(Φ) −R(Φ)into nonnegative shifted integer sumsL(Φ),R(Φ) ∈N across all
2 + 4 + 8 = 14cosets yields the exact identity (formalized assum_emb4_lin_eq):
∑
Φ∈Emb4(n)
L(H,Φ) =
∑
Φ∈Emb4(n)
R(H,Φ).(5)
5

--- Page 6 ---
4 Exact Integer SOS Certificate and Proof of Theorem 1.1
Solving the flag-algebra SDP on the36,579 C4-free orbits ofWglued with all five un-greyedQ3 flag
blocks and the three double-coset families yields a floating-point upper bound of0.5991279971.
To obtain a 100% exact rational proof with zero floating-point trust, we construct an exact
integer certificate with scaling parametersSV = 105,S µ =S 2
V = 1010, and shiftM= 10 5:
• For each canonical typeσ∈{ 0,1,3,6,7}, we compute a symmetric positive semidefinite
Cholesky/eigendecomposition of theAut(σ)-invariant dual blockXσ ≈U ⊤
σ Uσ, round the
entries ofSVUσ to integers while preserving exactAut(σ)-invariance via orthogonal row
actions, and store each column as a nonnegativeNat vector vσ,i ∈N rσ shifted by+ M =
100,000. Concretely, for every generatorg∈Aut (σ), the checkercheckVecAction verifies
coordinate-by-coordinate that vσ,g(i) is obtained fromvσ,i by three exact shifted-integer
orthogonal tags: tag0( yc = xc, i.e. yc −M = xc −M ), tag1( xc + yc = 2 M, i.e.
yc −M = −(xc −M )), and tag2( xc = yc+1 and xc+1 + yc = 2M, a90 ◦ rotation on the
2-dimensional irreducible representation ofD4 for σ= 0). Each block preserves⟨u,w⟩signed
identically (proved inSymmetry.lean).
•Define the exact signed inner product
⟨u,w⟩signed :=
r∑
c=1
(uc −10 5)(wc −10 5) =
r∑
c=1
ucwc +r·10 10 −10 5
( r∑
c=1
uc +
r∑
c=1
wc
)
.
In the pointwise inequality(6), the negative cross term80·105(∑ uc + ∑ wc
)
is moved
algebraically to the right-hand side so thatcheckPairPacked evaluates strictly in unsigned
Natarithmetic (dotSimple) with zeroNat.subtruncation and zero integer sign overhead.
• We round the dual multipliersµ for Families I–III (representing theHstab,r-invariant dual
functions fr : {0,1}E(Sr) →R from the SDP) to integers scaled bySµ = 1010, shift each
table by a constant so all entries oftree4, tree256, tree32 are nonnegativeNats (shifts
cancel identically betweenLand R), and compute the exact worst-case integer upper bound
Bnum = 479,304,276,520, C diag = max
σ,i
⟨vσ,i,vσ,i⟩signed = 14,485,953,995.
Proposition 4.1(PointwiseCertificate Inequality).For everyn≥ 4, everyC4-free subgraphH⊆
Qn, and every canonical embeddingΦ∈Emb 4(n)with underlying Q2-embeddingθ, remaining
directions( da,db), and canonicalized SOS vectorsV(H,θ,d a),V (H,θ,d b)(canonicalized using
the deterministic D4-automorphism k(mQ2(H,θ))depending solely on θ and independent of
da,db):
40,000,000,000eW(H,Φ) + 80⟨V(H,θ,d a),V(H,θ,d b)⟩signed + 5R(H,Φ)≤B num + 5L(H,Φ).
(6)
Proof. Because H is C4-free, theQ2-mask mQ2(H,θ)lies in {0,..., 14}, so an explicit canonical
automorphism k∈D 4 maps mQ2 to σ∈{ 0,1,3,6,7}while preservingC4-freeness, edge counts,
and bothL and R (verified vialinLHS_masks_q2Aut and linRHS_masks_q2Aut). Within type
σ, the two mapped extension masks correspond to indices(i,j) ∈{0,...,|F σ|−1}2. Minimizing
the lexicographic keya·|Fσ|+ b over the finite(Aut(σ) ×Z2)-orbit of( i,j)yields a canonical
representative( i′,j′)with i′≤j ′ that passes the exact kernel-verified inequality inCheckAll
(covering all36 ,579canonical pairs). Because L, R, edge count, and⟨·,·⟩signed are all proven
invariant under every generator ofAut(σ)and under swapping i↔j , the inequality transfers
identically from(i′,j′)back to(i,j)and hence toΦ.
6

--- Page 7 ---
Proposition 4.2(Global Gram-Matrix PSD Lower Bound).For everyn≥ 4and every C4-free
subgraphH⊆Q n,
∑
Φ∈Emb4(n)
⟨V(H,θ(Φ),d a(Φ)), V(H,θ(Φ),db(Φ))⟩signed ≥ −Cdiag ·2 nn(n−1)(n−2).(7)
Proof.FactorEmb 4(n)via the canonical bijection
Emb4(n)≃
⨆
θ∈Emb2(n)
{
(da,db)∈D θ ×Dθ :da ̸=db
}
,
where Dθ = {j∈Finn : j̸= θd(0) andj̸ = θd(1)}has cardinality|Dθ|= n−2. For each fixed
θ∈Emb 2(n), all vectorsV(H,θ,d )( d∈D θ) share the same rankr= rσ(θ), so the full double
sum is a sum of squares:
∑
da,db∈Dθ
⟨V(H,θ,d a),V(H,θ,d b)⟩signed =
r∑
c=1

∑
d∈Dθ
(
V(H,θ,d) c −10 5)


2
≥0.
Subtracting then−2diagonal terms da = db, each bounded above byCdiag = 14,485,953,995
(verified across all999flags bycheckDiagSafe), gives
∑
da,db∈Dθ
da̸=db
⟨V(H,θ,d a),V(H,θ,d b)⟩signed ≥ −(n−2)Cdiag.
Summing over all|Emb2(n)|= 2 nn(n−1)choices ofθyields (7).
Proof of Theorem 1.1.Summing (6) over allΦ ∈Emb 4(n)and substituting Lemma 3.2, the
exact double-coset cancellation(5), Proposition 4.2, and|Emb4(n)|= 2nn(n−1)(n−2)(n−3),
the terms5 ∑ Land5 ∑ Rcancel identically, yielding
1,600,000,000,000 (n−1)(n−2)(n−3)|E(H)|
≤
(
Bnum(n−3) + 80C diag
)
2nn(n−1)(n−2).
Substituting2 n = 2 ·2n−1, Bnum/40 = 11 ,982,606,913, and2 Cdiag = 28 ,971,907,990, and
dividing both sides by80( n− 1)(n− 2) > 0(for n≥ 4) yields (1). Dividing further by
20,000,000,000 (n−3)>0gives (2).
5 Lean 4 Kernel Verification Architecture
The complete proof is formalized in Lean 4 [7] + Mathlib (v4.31.0) and publicly archived at
https://github.com/lluiseriksson/erdos-86-hypercube-c4 (release tagv1.0.0). Table 3
summarizes the module architecture.
Checking36 ,579high-rank SOS inequalities together with15-bit lookup tables purely inside
Lean 4’s trusted kernel (strictly forbiddingnative_decide, which would invoke the unverified
compiler viaLean.ofReduceBool) requires five specific proof-engineering techniques:
1. Shifted unsigned Nat inner products (zero Nat.sub):In checkPairPacked, the
negative cross term80 ·105(sum(u) + sum(w))from80 ⟨u,w⟩signed is moved to the right-
hand side:
40·109eW + 80(dotSimpleuw0 +r·10 10) + 5R≤B num + 8·106(sum(u) + sum(w)) + 5L.
This avoids both signedInt arithmetic andNat.sub truncation in the kernel, achieving
∼12,700multiply-accumulate operations per second in kernel WHNF.
7

--- Page 8 ---
Table 3: Module layout of the Lean 4 formalization (HypercubeC4, Leanv4.31.0).
Module Lines Role in formal proof
Hypercube.lean476SimpleGraph.hypercube,Emb4,AutQ4, edge counts,C 4 bridge
DoubleCosetsData.lean293ExactBTreetables (tree4,tree256,tree32),T8/T32
FlagDataBase.lean101PackedFlag,dotSimple,checkPairPacked,checkRangePacked
DataSig{0,1,3,6,7}.lean1,228Exact shifted-NatSOS vectors, curried tables, metadata
CertInvariants.lean372BTree.swapAtstabilizers,checkVecOrth, completeness,Aut(σ)
Check/Sig*.lean+CheckAll295Kernel verification of all36,579canonical pairs (23slices)
Symmetry.lean1,050D 4-invariance,14-coset cancellationsum_emb4_lin_eq
Averaging.lean1,850Orbit lifting,checkDiagSafe, PSD bound,finite_exact_int
Main.lean157finite_exact,below_three_fifths,record,below_0_59914
2. Flat T8/T32 curried memoization and plain-literal storage:Each DataSig file
stores onePackedFlag record (including its plain integer list literalvec) per source line,
while DoubleCosetsData.lean stores tree4, tree256, andtree32 as plain nestedBTree
literals with zero runtime compression or decoding. Each flagf∈F σ precomputes its
partial evaluation of the12-bit and15-bit double-coset trees into flat8-way and32-way
structures (T8, T32), proven definitionally equal tomkCurriedA and mkCurriedB by rfl in
each DataSig module, reducing every canonical pair check toO(1)tree-projection lookups.
3. Structural BTree.swapAt invariance:Rather than enumerating2 15 = 32,768bit combi-
nations to verify stabilizer invariance oftree4, tree256, andtree32, we verify structural
equivalence of binary trees under adjacent-level transpositions (BTree.applySwaps), check-
ing all stabilizer generators andtree256Rin one single pass inCertInvariants.lean.
4. Abstract-function rewriting:Rewriting or calling ring directly on terms containing
the32 ,768-leaf constanttree32 causes kernel memory blowup. Instead, allD4-invariance
and14-coset cancellation theorems in Symmetry.lean are proved over abstract function
variables( f4,f256,f256R,f32)and instantiated to the concrete trees in a single final line,
reducing compile time to∼11seconds.
5. Left-constant ordering inNat.mul/Nat.add:Because Lean’s Nat.mul and Nat.add
recurse structurally on theirsecondargument, placing a large numeral (such as10 10)
on the right of a symbolic variable triggers unary unfolding in kernel WHNF. Defining
checkDiagSafe with large constants strictly on the left eliminates kernel recursion overhead
entirely.
Verbatim Formal Definitions, Headline Theorems, and CI Audit
For complete statement-fidelity verification directly from this manuscript, we reproduce ver-
batim the Lean 4 definition ofQn in Hypercube.lean (matching ErdosProblems/86.lean
in formal-conjectures) and the headline theorem signatures inAveraging.lean and Main.
lean (where cycleGraph 4 and the subgraph copy relation⊑come directly from Mathlib’s
SimpleGraph.CirculantandSimpleGraph.Copy):
def SimpleGraph.hypercube (n : Nat) : SimpleGraph (Fin n -> Bool) where
Adj u v := #{i | u i != v i} = 1
theorem erdos_86_finite_exact_int {n : Nat} (hn : 4 <= n)
(H : SimpleGraph (Fin n -> Bool)) [DecidableRel H.Adj]
(hsub : H <= hypercube n) (hC4 : !(cycleGraph 4 <=c H)) :
20000000000 * (n - 3) * H.edgeFinset.card <=
(11982606913 * (n - 3) + 28971907990) * n * 2 ˆ (n - 1)
theorem erdos_86_finite_exact {n : Nat} (hn : 4 <= n)
{H : SimpleGraph (Fin n -> Bool)} (hsub : H <= hypercube n)
(hC4 : !(cycleGraph 4 <=c H)) :
8

--- Page 9 ---
(H.edgeSet.ncard : Real) <=
((11982606913 : Real) / 20000000000 +
(14485953995 : Real) / (10000000000 * ((n : Real) - 3)))
* (n : Real) * 2 ˆ (n - 1 : Nat)
theorem erdos_86_below_three_fifths {n : Nat} (hn : 1669 <= n)
{H : SimpleGraph (Fin n -> Bool)} (hsub : H <= hypercube n)
(hedges : (3 / 5 : Real) * (n : Real) * 2 ˆ (n - 1 : Nat)
<= (H.edgeSet.ncard : Real)) : cycleGraph 4 <=c H
theorem erdos_86_record :
forall eps : Real, 0 < eps ->
forall_eventually n : Nat in Filter.atTop,
forall H <= hypercube n,
((11982606913 : Real) / 20000000000 + eps)
* (n : Real) * 2 ˆ (n - 1 : Nat) <= (H.edgeSet.ncard : Real) ->
cycleGraph 4 <=c H
(ASCII shorthands<=c and forall_eventually above correspond to Mathlib’s Unicode⊑and
∀f in the source files;erdos_86_below_0_59914 is an immediate corollary oferdos_86_record
with29,957/50,000 = 0.59914.)
Runninglake env lean CheckAxioms.lean confirms that all five headline theorems depend
exclusively on Lean’s three standard mathematical axiomspropext, Classical.choice, and
Quot.sound. An independent clean build from scratch on GitHub Actions (ubuntu-latest,4
vCPU,16GB RAM, workflow .github/workflows/lean.yml) completes all1,325build jobs
and passes the zero-sorry/zero-native_decide/axiom audit in9m34s (public runhttps://
github.com/lluiseriksson/erdos-86-hypercube-c4/actions/runs/46396346957 , commit
f7ad624, release tagv1.0.0).
6 Discussion and Outlook
Our result shows that choosing a geometrically aligned partial4-cube (Wglued = Q3 ∪Q2 Q3)
with un-greyed flags and exact4-dimensional double-coset constraints yields both a substantially
stronger Turán density bound (0.59913034565 < 3/5) and a2 .5×smaller orbit space than
earlier greyed partial-Q4 formulations. Notably, pure un-greyedQ3 flag blocks onWglued without
double-coset constraints recover only the classicalQ3 bound0 .60680, whereas adding the three
active4-dimensional double-coset families drops the bound to0.5991280 <3/5—demonstrating
that enforcing exact4-dimensional overlap consistency across full un-greyedQ3 blocks captures
strictly stronger local correlations than greying edges out of a largerQ4-minus-three-edges
universe.
Because the underlying floating-point SDP optimum for thisQ2-rooted Wglued relaxation with
the three active double-coset families is0.5991280, our exact rational bound0.59913034565lies
within2 .35 ×10−6 of the numerical SDP optimum for this constraint set. Pushing significantly
closer to Erdős’s conjectured1/2will likely require either enlarging the base universe (for example,
toQ 4 minus a single vertex or edge with symmetry-reduced double-coset blocks) or combining
flag-algebra stability with structural hypercube decomposition arguments. We hope that the
open-source Lean 4 infrastructure, exact integer certification pipeline, and kernel-engineering
techniques introduced here will facilitate both stronger bounds on Erdős Problem #86 and
machine-verified flag-algebra proofs for other extremal hypercube problems.
Acknowledgments and AI Disclosure
The author thanks the Lean 4 and Mathlib communities and Thomas Bloom for maintaining
the Erdős Problems database. This work was developed with Google Antigravity AI assistance
for SDP dual rounding, Lean 4 proof engineering, and manuscript drafting. All mathematical
9

--- Page 10 ---
claims and bounds are independently and exhaustively certified by the Lean 4 kernel with zero
trusted external computation.
References
[1] R. Baber, Turán densities of hypercubes,arXiv:1201.3587(2012).
[2] J. Balogh, P. Hu, B. Lidický, and H. Liu, Upper bounds on the size of4- and6-cycle-free
subgraphs of the hypercube,European Journal of Combinatorics35(2014), 75–85.
[3] T. F. Bloom, Erdős Problem #86,https://www.erdosproblems.com/86 (accessed Novem-
ber 2026).
[4] P. Brass, H. Harborth, and H. Nienborg, On the maximum number of edges in aC4-free
subgraph ofQn,Journal of Graph Theory19(1995), 17–23.
[5] F. R. K. Chung, Subgraphs of a hypercube containing no small even cycles,Journal of
Graph Theory16(1992), 273–286.
[6] D. Conlon, An extremal theorem in the hypercube,Electronic Journal of Combinatorics
17(2010), R111.
[7] L. de Moura and S. Ullrich, The Lean 4 theorem prover and programming language, in
Automated Deduction – CADE 28, LNCS12699, Springer (2021), 625–635.
[8] P. Erdős, On some problems in graph theory, combinatorial analysis and combinatorial
number theory, inGraph Theory and Combinatorics (Cambridge, 1983), Academic Press
(1984), 1–17.
[9] Google DeepMind,Formal Conjectures( FormalConjectures/ErdosProblems/86.lean),
https://github.com/google-deepmind/formal-conjectures(2025).
[10] A. A. Razborov, Flag algebras,Journal of Symbolic Logic72(2007), 1239–1282.
[11] A. Thomason and P. Wagner, Bounding the size of square-free subgraphs of the hypercube,
Discrete Mathematics309(2009), 1730–1735.
10
