# Universal Higher-Degree Disproof of the Bilu-Linial Signing Conjecture for All d >= 4, Exact Rational AM-HM Schur-Complement Obstructions, and Universal Pythagorean Hypercube Repair

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-3CYABKMN1P9A18T9 v1 [Mathematics] 29 Nov 2026
Universal Higher-Degree Disproof of the Bilu–Linial
Signing Conjecture for All d ≥ 4, Exact Rational
AM–HM Schur-Complement Obstructions, and
Universal Pythagorean Hypercube Repair
Lluis Eriksson∗
November 29, 2026
Abstract
Bilu and Linial (2006) conjectured that every finite d-regular graph G admits a signing
S ∈ {±1}E(G) whose signed adjacency matrix AS satisfies the two-sided Ramanujan bound
‖AS ‖2 ≤ 2
√
d − 1, i.e., σ∗(G) := minS ‖AS ‖2 2 ≤ 4(d − 1). While Marcus, Spielman, and
Srivastava (2015) resolved the one-sided and bipartite cases via interlacing polynomials,
Zhiqiang Xu (September 2026, arXiv:2609.15591) recently refuted the general conjecture
at degree d = 3 via a cubic graph on 3 · 2126 + 3 vertices, leaving all higher degrees d ≥ 4
open.
In this paper we resolve the higher-degree Bilu–Linial landscape on both the negative
and positive sides. First, we prove unconditionally that for every integer degree d ≥ 4, there
exists a finite, connected, simple d-regular graph Gd,h,L satisfying σ∗(Gd,h,L) > 4(d−1), com-
pleting the disproof of the general Bilu–Linial conjecture for all d ≥ 3. Our proof introduces
a bare triangle seed coupled to (d − 1)-ary trees, uses principal-submatrix leaf deletion to an-
nihilate all leaf-completion couplings cleanly, and evaluates the Galois-conjugate harmonic
average α0(d, m) = 1 2 (u−1 + + u−1 − ) ∈ Q(d, m) as an exact square-root-free rational function.
Its asymptotic margin αtri ∞ (d) − 1 = 2(d − 3)/((d − 1)4 + (d − 1)3 + (d − 1)2 + 4) vanishes iden-
tically at d = 3—explaining algebraically why Xu required an auxiliary buffer vertex o—and
is strictly positive for all d ≥ 4. A five-line constructive AM–HM join-tree induction with
an explicit quantitative δ-perturbation margin yields the closed-form polynomial witness
h(d) = 5(d − 1)3 − 1, L(d) = 5(d − 1)3 for all d ≥ 4 (and optimized exponents m + L = 242
at d = 4 and 345 at d = 5, while recovering Xu’s sharp cubic pair m = 63, L = 61).
Second, we establish a universal Pythagorean Anti-Commuting Cartesian-Product Sign-
ing Theorem: for every graph G1 and every bipartite graph G2, σ∗(G1 □ G2) ≤ σ∗(G1) +
σ∗(G2), derived from the exact matrix identity (AS1 ⊗ Γ2 + I ⊗ AS2 )2 = A2 S1 ⊗ I + I ⊗ A2 S2 .
As an immediate antidote to both Xu’s counterexample and our higher-degree family, hyper-
cube lifting G□Qr unconditionally repairs every d-regular counterexample to strict two-sided
Bilu–Linial validity for all r ≥ ⌈(d − 2)2/3⌉—in particular, a single prism lift F □ K2 repairs
every cubic graph on earth (σ∗(F □ K2) ≤ 10 < 12)—and combining with Huang’s (2026)√
2-approximation yields linear repair depth r = ⌈4(d − 1)/3⌉. We also prove unconditional
two-sided Bilu–Linial bounds for all complete graphs Kn (n ≥ 3) via Sylvester–Hadamard
truncation, exact C4-frustration moment bounds, and zero-float rational LDL⊤ certifica-
tion across all 27 connected cubic graphs on n ≤ 10 vertices and benchmark non-bipartite
families. The entire algebraic core is formalized in standalone, Mathlib-free, strictly con-
structive Lean 4.36.0 (BiluLinialAllDCore.lean, 56/56 public theorems depending solely
on [propext, Quot.sound], zero Classical.choice, zero sorry).
∗AIRR.SCIENCE Founder & Principal Investigator; editor@airr.science. Prepared under protocol
AIRR-FOUNDER-1.0 with computational and formalization assistance from Google Antigravity.
1
```

---

## Page 2

```text
1 Introduction
For a finite simple d-regular graph G = (V, E) and an edge signing S : E → {±1}, let AS ∈
{−1, 0, 1}V ×V denote the symmetric signed adjacency matrix of (G, S) [11]. Define the two-sided
switching spectral radius squared
σ∗(G) := min
S∈{±1}E(G)
‖AS ‖2 2 = min S∈{±1}E(G) max ( λmax(AS )2, λmin(AS )2) . (1)
Because the spectrum of a 2-lift of G associated with S is the disjoint union of the spectrum
of A(G) and the spectrum of AS , Bilu and Linial [1] conjectured that every d-regular graph G
(d ≥ 2) admits a signing S meeting the optimal Ramanujan / universal-cover threshold [6, 8]:
σ∗(G) ≤ 4(d − 1) ⇐⇒ ‖AS ‖2 ≤ 2 √ d − 1. (2)
Using the method of interlacing polynomials, Marcus, Spielman, and Srivastava [7] proved the
landmark one-sided theorem minS λmax(AS ) ≤ 2
√
d − 1 for every d-regular graph G; when G
is bipartite, spectral symmetry (λmin(AS ) = −λmax(AS )) immediately yields the full two-sided
bound (2). Hall, Puder, and Sawin [3] extended interlacing constructions to higher-degree r-lifts,
while Huang [5] recently established a universal
√
2-approximation σ∗(G) ≤ 16(⌈d/2⌉ − 1) ≤
8(d − 1) for all graphs of maximum degree d ≥ 3.
For non-bipartite d-regular graphs, the full two-sided Bilu–Linial conjecture (2) stood open
for two decades until Zhiqiang Xu [10] (September 2026) constructed a finite, connected, simple
3-regular counterexample F on 3·2126 + 3 vertices for which every signing violates ‖AS ‖2 ≤ 2 √ 2.
Xu’s construction relies on a cubic triangle seed augmented by an extra buffer vertex o carrying
a third height-62 binary tree, followed by 61 levels of binary joins into a central vertex. This
left open two fundamental questions:
1. Higher-degree universality: Does the Bilu–Linial signing conjecture fail for every reg-
ularity degree d ≥ 4, or is d = 3 exceptional? What is the exact algebraic mechanism
controlling the tree height h and join depth L as a function of d?
2. Structural repair and positive classification: How fragile are Bilu–Linial counterex-
amples under canonical graph operations such as Cartesian products and hypercube lifts
G □ Qr, and which explicit non-bipartite families unconditionally satisfy σ∗(G) ≤ 4(d − 1)?
1.1 Summary of Main Contributions
We answer both questions completely with constructive algebraic proofs, zero-float rational
verification, and Lean 4.36.0 formalization:
1. Universal Higher-Degree Disproof for All d ≥ 4 (Theorem 2.6). For every integer
d ≥ 4, we construct an explicit finite, connected, simple d-regular graph Gd,h,L such that
σ∗(Gd,h,L) > 4(d − 1). Unlike the d = 3 case, no buffer vertex o is needed: deleting all
bottom leaves Lall reduces M±(δ) := (2
√
d − 1 + δ)I ∓ AS ≻ 0 to a principal submatrix
whose attached trees are completely decoupled. Eliminating each triangle seed produces
Galois-conjugate normalized root responses u±(x, m) ∈ Q(√x) (x = d − 1, m = h + 1),
whose harmonic-mean excess is the exact square-root-free rational function
α0(d, m) − 1 = 1 2 ( 1 u+(x, m) + 1 u−(x, m) ) − 1 = N (x, m) D(x, m) ∈ Q(d, m). (3)
Its asymptotic limit is
αtri ∞ (d) − 1 = 2(d − 3) (d − 1)4 + (d − 1)3 + (d − 1)2 + 4 , (4)
2
```

---

## Page 3

```text
which vanishes identically at d = 3—giving a complete algebraic explanation for Xu’s
auxiliary buffer vertex o—and is strictly positive for every d ≥ 4. Combining (3) with
a five-line AM–HM join-tree induction and an explicit quantitative δ-perturbation margin
lemma (Lemma 2.5) yields the unconditional closed-form witness h(d) = 5(d − 1)3 − 1,
L(d) = 5(d − 1)3 for all d ≥ 4, together with exact optimal exponents (mopt, Lopt) =
(115, 127) at d = 4 and (167, 178) at d = 5, and an exact unified buffered formula recovering
Xu’s sharp cubic pair (m, L) = (63, 61) (Proposition 2.7).
2. Universal Pythagorean Cartesian-Product Signing & Counterexample Repair
(Theorem 3.1 and Corollary 3.2). For every finite graph G1 and every bipartite graph
G2 with bipartition ±1 grading Γ2, the twisted signing A ~S = (AS1 ⊗ Γ2) + (I ⊗ AS2 ) satisfies
the exact matrix identity A2 ~S = (A2 S1 ⊗ I) + (I ⊗ A2 S2 ), yielding
σ∗(G1 □ G2) ≤ σ∗(G1) + σ∗(G2). (5)
Iterating (5) with G2 = K2 gives σ∗(G□Qr) ≤ σ∗(G)+r, whereas the Bilu–Linial threshold
increases by +4r. Consequently, every d-regular counterexample G (including Xu’s cubic
graph F and all Gd,h,L) is unconditionally repaired to strict two-sided Bilu–Linial validity
after r = ⌈(d − 2)2/3⌉ hypercube lifts—in particular, r = 1 (a single prism lift G □ K2)
repairs every cubic graph unconditionally (σ∗(G □ K2) ≤ 10 < 12)—and combining with
Huang’s bound [5] reduces the universal repair depth to linear r = ⌈4(d − 1)/3⌉. We also
prove σ∗(Kn) ≤ 4(n − 2) for all n ≥ 3 via constructive Sylvester–Hadamard truncation
(Proposition 3.3) and resolve all odd prisms Y2k+1 and products G1 □ G2 with d1 ≤ 4 and
G2 bipartite d2-regular (d2 ≥ 2).
3. Exact C4-Frustration Moment Laws and Zero-Float LDL⊤ Certification (Theo-
rem 4.1 and Section 4). For every d-regular graph G on n vertices and every signing
S, we prove the exact trace laws tr(A2 S ) = nd, tr(A3 S ) = 6(c+ 3 (S) − c− 3 (S)), and tr(A4 S ) =
nd(2d−1)+8(c+ 4 (S)−c− 4 (S)), yielding ‖AS ‖2 2 ≥ (2d−1)+ 8 nd (c+ 4 (S)−c− 4 (S)) (tight on the Pe-
tersen graph, Octahedron, and K5). Because ‖AS ‖2 ≤ 2
√
d − 1 ⇐⇒ 4(d − 1)I − A2 S ≽ 0 is
a pure integer PSD condition, we certify (2) with zero floating-point arithmetic via exact ra-
tional LDL⊤ factorizations across all 27 connected cubic graphs on n ∈ {4, 6, 8, 10} vertices,
all K3 . . . K20, odd prisms Y3 . . . Y25, Möbius ladders M4 . . . M24, and famous non-bipartite
benchmarks.
4. Strictly Constructive Lean 4.36.0 Formalization of the Algebraic Core (Sec-
tion 5). All 56 public algebraic, polynomial-reflection, AM–HM, δ-perturbation, Galois-
conjugate, integer tensor-square, hypercube-repair arithmetic, cleared Sylvester–Hadamard
threshold, and finite-list second-moment prerequisites are machine-checked in standalone
Mathlib-free Lean 4.36.0 (BiluLinialAllDCore.lean, 1,214 lines, -DwarningAsError=true)
with exhaustive #print axioms auditing confirming [propext, Quot.sound] only (zero
Classical.choice, zero sorry); graph-theoretic, spectral-norm, and analytic δ ↓ 0 steps
are proved in prose in Sections 2–4.
Remark 1.1 (Scope and the Remaining Ramanujan-Base Conjecture). Just as Xu’s cubic coun-
terexample F [10] is non-Ramanujan (its unsigned adjacency matrix contains large tree-separated
local clusters with λ2(F ) > 2
√
2), our higher-degree counterexamples Gd,h,L (d ≥ 4) are non-
Ramanujan d-regular graphs. Whether σ∗(G) ≤ 4(d − 1) holds for every Ramanujan non-
bipartite d-regular base graph remains an open problem for all d ≥ 3.
3
```

---

## Page 4

```text
2 Universal Disproof of the Bilu–Linial Conjecture for All d ≥ 4
2.1 Explicit Construction of the d-Regular Counterexample Family Gd,h,L
Fix integers d ≥ 4, h ≥ 1, and L ≥ 1. We construct a finite, connected, simple d-regular graph
Gd,h,L as follows:
Definition 2.1 (The Graph Gd,h,L). 1. Central vertex and join trees. Begin with a cen-
tral vertex c, attached by d edges to the roots of d disjoint complete (d − 1)-ary trees
T (1) L , . . . , T (d) L of depth L (so each T (j) L has its root at distance 1 from c, internal vertices at
distances 1, . . . , L from c, and (d − 1)L join leaves at distance L + 1 from c). In total there
are Nseeds = d(d − 1)L join leaves.
2. Bare triangle seeds. Identify each join leaf with the root vertex v0 of a disjoint triangle
{v0, v1, v2}. Attach (d − 2) disjoint complete (d − 1)-ary trees of height h + 1 to v1, (d − 2)
to v2, and (d − 3) to v0 (a total of 3d − 7 ≥ 5 attached trees per seed). In each attached tree,
the root at depth 0 is connected to its host vertex in {v0, v1, v2} and to (d − 1) children at
depth 1; vertices at depths 0, . . . , h each have (d − 1) children; and vertices at depth h + 1
are the bottom leaves.
3. Simple circulant leaf completion. Let Lall be the union of all depth-(h + 1) bottom
leaves across all Nseeds seeds. Its cardinality is
Mleaves = d(3d − 7)(d − 1)L+h+1. (6)
Since d(d − 1) is even for every integer d and Mleaves = d(3d − 7)(d − 1)L+h+1 ≥ d · 5 · 33 =
135d > d for all d ≥ 4, h ≥ 1, L ≥ 1, label Lall ∼= Z/MleavesZ and place on Lall the simple
(d − 1)-regular circulant graph connecting j ∼ j ± r (mod Mleaves) for 1 ≤ r ≤ ⌊(d − 1)/2⌋,
together with the antipodal matching j ∼ j + Mleaves/2 (mod Mleaves) whenever d − 1 is
odd.
Lemma 2.2 (Regularity, Simplicity, and Connectivity). For all integers d ≥ 4, h ≥ 1, and
L ≥ 1, the graph Gd,h,L is finite, connected, simple, and d-regular.
Proof. Every vertex degree equals d: the central vertex c has d children; each internal vertex
of T (j) L has 1 parent and d − 1 children; each seed vertex v0 has 1 parent in T (j) L , 2 triangle
neighbors (v1, v2), and d − 3 attached trees; each v1, v2 has 2 triangle neighbors and d − 2
attached trees; each attached-tree vertex at depth 0 ≤ k ≤ h has 1 parent and d − 1 children;
and each leaf in Lall has 1 parent at depth h plus d − 1 distinct circulant neighbors in Lall (since
Mleaves > d and Mleaves is even whenever d − 1 is odd, all step offsets ±1, . . . , ±⌊(d − 1)/2⌋ and
Mleaves/2 are distinct modulo Mleaves and nonzero). Thus Gd,h,L is simple and d-regular. Every
vertex has a path upward through its tree and join tree to c, so Gd,h,L is connected.
2.2 Leaf-Deletion Reduction and Exact Schur-Complement Elimination
Fix any edge signing S ∈ {±1}E(Gd,h,L) and assume for contradiction that ‖AS (Gd,h,L)‖2 ≤
2
√
d − 1. Equivalently, both symmetric matrices
M+ := 2
√
d − 1 I − AS (Gd,h,L) ≽ 0, M− := 2
√
d − 1 I + AS (Gd,h,L) ≽ 0 (7)
are positive semidefinite. For any perturbation δ > 0, set λδ := 2
√
d − 1 + δ, so M±(δ) :=
λδ I ∓ AS (Gd,h,L) ≻ 0 are strictly positive definite.
Let U := V (Gd,h,L) \ Lall be the set of all non-leaf vertices. By principal-submatrix inclusion
(Sylvester’s criterion [4]), both restricted matrices
H±(δ) := M±(δ)[U, U ] = λδ IU ∓ AS (Gd,h,L[U ]) ≻ 0 (8)
4
```

---

## Page 5

```text
are strictly positive definite. Crucially, deleting Lall completely removes all leaf-completion
edges: inside Gd,h,L[U ], all (3d − 7)Nseeds attached trees are pairwise vertex-disjoint complete
(d − 1)-ary trees of height h whose bottom nodes (depth h) have degree 1 in Gd,h,L[U ].
Because H±(δ) ≻ 0, every principal submatrix and every Schur complement along any
elimination order is strictly positive definite [4]. We eliminate vertices bottom-up toward c:
Lemma 2.3 (Decoupled Tree Response). For every attached height-h (d − 1)-ary tree in
Gd,h,L[U ], its scalar root Schur complement rh(δ) > 0 in both H+(δ) and H−(δ) is indepen-
dent of the tree’s edge signs and satisfies r0(δ) = λδ ,
rk+1(δ) = λδ − d − 1 rk(δ) (0 ≤ k < h). (9)
Setting s :=
√
d − 1 and uk(δ) := rk(δ)/s, we have uk(δ) > (k + 2)/(k + 1) for δ > 0 and
limδ↓0 uh(δ) = h+2 h+1 = m+1 m where m := h + 1.
Proof. At depth h (a leaf of Gd,h,L[U ]), the diagonal entry is λδ > 0. Eliminating (d − 1)
disjoint children of response rk(δ) > 0 attached by edges of signs s1, . . . , sd−1 ∈ {±1} subtracts∑d−1
j=1 (∓sj )2/rk(δ) = (d − 1)/rk(δ) from the parent’s diagonal entry λδ , yielding (9) identically
for both H+ and H− regardless of S. At δ = 0, u0(0) = 2 = 0+2 0+1 , and by induction uk+1(0) =
2 − 1 uk (0) = 2 − k+1 k+2 = k+3 k+2 (formally verified as tree_step_formula in Lean 4). Monotonicity
and continuity of x ↦→ 2 + η − 1/x on x > 0 give uk(δ) ↓ k+2 k+1 as δ ↓ 0.
Next, eliminate all 3d − 7 attached trees into each triangle seed {v0, v1, v2}. The resulting
3 × 3 Schur complement on {v0, v1, v2} in H+(δ) is
T+(δ) =


D0(δ) −s01 −s02
−s01 D(δ) −s12
−s02 −s12 D(δ)

 , (10)
where D0(δ) = λδ − d−3 rh(δ) , D(δ) = λδ − d−2 rh(δ) , and s01, s02, s12 ∈ {±1} are the triangle edge signs.
Let τ := s01s02s12 ∈ {+1, −1} be the frustration sign of the triangle.
Lemma 2.4 (Triangle Switching Symmetry and Galois Conjugation). Conjugating the {v1, v2}-
block of T+(δ) by diag(s01, s02) yields the exact root Schur complement at v0:
r+(v0; δ) = D0(δ) − 2 D(δ) − τ , r−(v0; δ) = D0(δ) − 2 D(δ) + τ , (11)
where D(δ) > 1 and r±(v0; δ) > 0 whenever H±(δ) ≻ 0. Setting x := d − 1, m := h + 1,
and u±(x, m) := limδ↓0 r±(v0; δ)/√x (for τ = ±1), we have u+(x, m) = P (x, m)/Q(x, m) and
u−(x, m) = P (x, m)/Q(x, m) in Q(√x), where
P (x, m) =
[
m2(x2 + x + 2) + m(4x2 + 2x) + 4x2 − 2x ] − [ m2(x + 2) + m(3x + 2) + 2x ]√x,
(12)
Q(x, m) = x(m + 1)
[(
m(x + 1) + 2x
)
− (m + 1)√x ] . (13)
Consequently, for every seed independently of τ ∈ {+1, −1}, the limit harmonic-mean excess is
the exact square-root-free rational function
α0(d, m) − 1 := 1 2 ( 1 u+(x, m) + 1 u−(x, m) ) − 1 = N (x, m) D(x, m) , (14)
where
N (x, m) = 2(x − 2)m4 − x(x3 + x2 + x − 2)m3 − 2x(3x3 + x2 − x − 6)m2
− x2(3x − 4)(4x + 3)m − 2x2(4x2 − 7x + 2), (15)
D(x, m) = (x4 + x3 + x2 + 4)m4 + (8x4 + 6x3 + 4x2)m3 + (24x4 + 7x3 − 4x2 − 12x)m2
+ (32x4 − 12x3 − 16x2)m + (16x4 − 20x3 + 4x2). (16)
5
```

---

## Page 6

```text
Figure 1: (a) Exact asymptotic Galois-conjugate harmonic margin αtri ∞ (d) − 1 = 2(d − 3)/((d −
1)4 +(d−1)3 +(d−1)2 +4) for the bare triangle seed (Theorem 2.6, vanishing identically at d = 3
and peaking at 2/121 at d = 4) contrasted with the buffered o-triangle seed (αbuf ∞ (3)−1 = 1/31).
(b) Exact finite-height crossover α0(d, m)−1 as a function of m = h+1, showing strict positivity
for m ≥ 31 (d = 3 buffered), m ≥ 60 (d = 4), m ≥ 87 (d = 5), and m ≥ 133 (d = 6).
Proof. In T+(δ), conjugating {v1, v2} by diag(s01, s02) transforms the coupling vector to (−1, −1)⊤
and the 2 × 2 block to Bτ =
(
D(δ) −τ
−τ D(δ)
)
. Since T+(δ) ≻ 0, Bτ ≻ 0, so D(δ) > |τ | = 1 and
(1, 1)B−1 τ (1, 1)⊤ = 2/(D(δ)−τ ). In H−(δ) = λδ IU +AS , every edge sign is negated (sij ↦→ −sij ),
which flips the odd-cycle frustration product τ ↦→ (−1)3τ = −τ , proving (11). At δ = 0, sub-
stituting rh(0) = √x m+1 m and d = x + 1 into (11) yields u+(x, m) = P (x, m)/Q(x, m) and
u−(x, m) = P (x, m)/Q(x, m) with (12)–(13). Because 1 2 (Q/P + Q/P ) − 1 = QP +QP −2P P 2P P , all√x terms cancel identically, and bivariate polynomial expansion in Z[x, m] (machine-checked
as QExt.conjugate_harmonic_is_rational and bare_triangle_galois_num_den in Lean 4)
yields P P = D(x, m) and 1 2 (QP + QP ) − P P = N (x, m).
2.3 AM–HM Join-Tree Induction, Quantitative δ-Margin, and Theorem 2.6
Lemma 2.5 (AM–HM Join-Tree Propagation and Quantitative δ-Perturbation Margin). Let
η := δ/
√
d − 1 > 0, and suppose at some level k of the (d − 1)-ary join trees T (j) L every vertex
w satisfies u+ δ (w) > 0, u− δ (w) > 0, and
1
2
( 1
u+ δ (w) + 1 u− δ (w) ) ≥ αk > 1. (17)
Then for every parent w′ at level k + 1 (having d − 1 children w1, . . . , wd−1):
1. u± δ (w′) = (2 + η) − 1 d−1 ∑d−1 i=1 1 u± δ (wi) , whence u+ δ (w′)+u− δ (w′) 2 ≤ 2 + η − αk.
2. If αk ≥ 2 + η, then min(u+ δ (w′), u− δ (w′)) ≤ 0, contradicting H±(δ) ≻ 0.
3. If αk < 2 + η and both u± δ (w′) > 0, then by AM–HM,
1
2
( 1
u+ δ (w′) + 1 u− δ (w′) ) ≥ 2 u+ δ (w′) + u− δ (w′) ≥ 1 2 + η − αk =: αk+1(η). (18)
4. Exact zero-perturbation countdown: At η = 0, writing αk(0) = 1 + 1/tk yields
αk+1(0) = 1 + 1/(tk − 1), so tk = t0 − k. At the degree-d central vertex c, u+ 0 (c)+u− 0 (c) 2 ≤
2 − d d−1 αL(0), which is ≤ 0 whenever αL(0) ≥ 2(d−1) d , i.e., L ≥ t0 − d d−2 .
6
```

---

## Page 7

```text
5. Quantitative η-margin (no continuity gaps): For any α∗ = 1 + ε ∈ (1, 2] and any
0 < η ≤ ε2/4, every α ∈ [α∗, 2] satisfies 1 2+η−α ≥ α + ε2 4 .
Proof. Items (1)–(4) follow directly from the Schur complement r±(w′) = λδ − ∑d−1 i=1 1/r±(wi),
dividing by
√
d − 1, averaging + and −, and applying the elementary inequality 1 2 (1/u + 1/v) ≥
2/(u + v) for u, v > 0 (verified in Lean 4 as am_hm_join_step and am_hm_t_countdown). For
(5), write α = 1 + ∆ with 0 < ε ≤ ∆ ≤ 1; then
(1+∆+ε2/4)(1−∆+η) ≤ (1+∆+ε2/4)(1−∆+ε2/4) = 1−∆2 + ε2
2 + ε4 16 ≤ 1− 7 16 ∆2 < 1,
since ε ≤ ∆ ≤ 1 (verified in cleared integer form as quantitative_eta_margin_int in Lean 4).
Theorem 2.6 (Universal Disproof of the Bilu–Linial Signing Conjecture for All d ≥ 4). For
every integer d ≥ 4, set x := d − 1 ≥ 3, h(d) := 5(d − 1)3 − 1 (so m(d) = 5x3), and L(d) :=
5(d−1)3. Then the finite, connected, simple d-regular graph Gd,h(d),L(d) of Definition 2.1 satisfies
σ∗(Gd,h(d),L(d)) > 4(d − 1). (19)
More sharply, for any integers h, L ≥ 1 with N (d − 1, h + 1) > 0, D(d − 1, h + 1) > 0, and
L > D(d−1,h+1) N (d−1,h+1) − d d−2 , every edge signing S of Gd,h,L satisfies ‖AS ‖2 > 2 √ d − 1.
Proof. First we check the explicit closed-form witness m = 5x3 for all d ≥ 4. Substituting
x = y + 3 (y = d − 4 ≥ 0) and m = 5(y + 3)3 into (15)–(16) expands N (y + 3, 5(y + 3)3),
D(y + 3, 5(y + 3)3), and 5(y + 3)3N (y + 3, 5(y + 3)3) − D(y + 3, 5(y + 3)3) into univariate
integer polynomials in y whose constant terms and all higher coeﬀicients are strictly positive
(minimum coeﬀicients 1,125, 625, and 5,000, respectively; machine-checked for all d ≥ 4 as
bare_triangle_pos_all_d in Lean 4). Hence for every d ≥ 4,
N (x, 5x3) > 0, D(x, 5x3) > 0, t0(d) := D(x, 5x3) N (x, 5x3) < 5x3 = L(d), (20)
so α0(d, 5x3) = 1 + 1/t0(d) > 1 + 1/L(d).
Now assume for contradiction that some signing S of Gd,h,L satisfies ‖AS ‖2 ≤ 2
√
d − 1, so
H±(δ) ≻ 0 for every δ > 0, forcing r±(w; δ) > 0 at every node w ∈ U . For any x = d − 1 ≥ 3
and m = h + 1 ≥ 2, the triangle block diagonal defined above (11) gives
D(0) = 2√x − x − 1 rh(0) = m(x + 1) + 2x√x (m + 1) > 1,
since (m(x+1)+2x)2 −x(m+1)2 = m2(x2 +x+1)+2mx(2x+1)+4x2 −x > 0. Furthermore, from
(13), Q(x, m) = x(m+1)
[
(m(x+1)+2x)−(m+1)√x ] and Q(x, m) = x(m+1) [ (m(x+1)+2x)+
(m+1)√x ] ; since m(x+1)+2x−(m+1)√x = m(x+1−√x)+(2x−√x) > 0 for all x ≥ 3 and m ≥
2, both Q(x, m) > 0 and Q(x, m) > 0. Similarly, in (12), Pa(x, m) = m2(x2 + x + 2) + m(4x2 +
2x) + 4x2 − 2x > 0, and P (x, m)P (x, m) = D(x, m) > 0 together with P (x, m) + P (x, m) =
2Pa(x, m) > 0 implies both P (x, m) > 0 and P (x, m) > 0. Hence as δ ↓ 0, r±(v0; δ)/√x →
u±(x, m) > 0 when τ = +1 and the two branches swap (r±(v0; δ)/√x → u∓(x, m) > 0) when
τ = −1; in both cases the symmetric harmonic average α0(δ) := 1 2 (1/u+ δ (v0) + 1/u− δ (v0)) at
every seed converges to α0(d, m) = 1 + 1/t0 > 1.
Define the exact recurrence αk+1(η) := 1/(2 + η − αk(η)) (starting from α0(η) := α0(δ)
with η = δ/√x), stopping at the first index k ≤ L − 1 where αk(η) ≥ 2 + η (at which point
Lemma 2.5(2) already yields min(u+ δ (w′), u− δ (w′)) ≤ 0 at level k + 1, contradicting H±(δ) ≻ 0).
Suppose instead that αk(η) < 2 + η for all 0 ≤ k ≤ L − 1. Consider two cases for the zero-
perturbation sequence αk(0) = 1 + 1/(t0 − k):
7
```

---

## Page 8

```text
• Case 1 (t0 ≤ L): Let k∗ := ⌈t0⌉−1 ≤ L−1, so t0 −k∗ ∈ (0, 1] and α0(0), . . . , αk∗−1(0) ∈ (1, 2)
lie strictly below the pole at 2, while αk∗ (0) = 1+1/(t0−k∗) ≥ 2. Since α0(0), . . . , αk∗−1(0) <
2, the k∗-fold composition is continuous at η = 0. If t0 − k∗ < 1, then αk∗ (0) > 2, so for suf-
ficiently small δ > 0, αk∗ (η) > 2 + η, contradicting our stopping assumption. If t0 − k∗ = 1
(so αk∗ (0) = 2 and k∗ = t0 − 1 ≤ L − 1), choose ε := 1 2 (α0(0) − 1) > 0 and δ > 0 small
enough that α0(δ) ≥ 1 + ε, η = δ/√x ≤ ε2/16 (hence η ≤ ε2/4), and αk∗ (η) ≥ 2 − ε2/8
(by continuity of the k∗-fold map at η = 0). Since αk∗ (η) ∈ [1 + ε, 2 + η), if αk∗ (η) ≤ 2
then Lemma 2.5(5) gives αk∗+1(η) ≥ αk∗ (η) + ε2/4 ≥ 2 + ε2/8 > 2 + ε2/16 ≥ 2 + η (and
if αk∗ (η) > 2, then 2 + η − αk∗ (η) < η ≤ ε2/16, so αk∗+1(η) > 16/ε2 > 2 + η). Since
k∗ + 1 = t0 ≤ L, either k∗ + 1 ≤ L − 1 (triggering Lemma 2.5(2) at level k∗ + 2) or
k∗ + 1 = L (so αL(η) > 2 + η > 2(d−1) d (1 + η/2), triggering contradiction at the central
vertex c).
• Case 2 (t0 − d d−2 < L < t0): Here t0 − k > 1 for all 0 ≤ k ≤ L − 1, so α0(0), . . . , αL−1(0) ∈
(1, 2) stay strictly bounded away from the pole at 2, and αL(0) = 1 + 1/(t0 − L) > 2(d−1) d
strictly. By continuity of the L-fold composition at η = 0, choosing δ > 0 suﬀiciently
small yields αL(η) > 2(d−1) d ( 1 + η 2 ) , forcing u+ δ (c) + u− δ (c) ≤ 0 at the central vertex c by
Lemma 2.5(1), contradicting H±(δ) ≻ 0.
In all cases we reach a contradiction, completing the proof.
Proposition 2.7 (Unified Buffered Seed and Exact Recovery of Xu’s Cubic Parameters). In-
serting an auxiliary buffer vertex o between the triangle apex v0 and the join tree T (j) L (with o
adjacent to v0, to the join tree T (j) L , and to d − 2 additional copies of Th so that every vertex
retains exact degree d) yields the asymptotic harmonic margin
αbuf ∞ (d) − 1 = 2(d2 − 2d − 1) d6 − 5d5 + 11d4 − 14d3 + 11d2 − d + 1 > 0 (∀ d ≥ 3). (21)
At d = 3, this gives the exact rational finite-height margin
αbuf 0 (3, m) − 1 = m4 − 26m3 − 141m2 − 228m − 118 31m4 + 246m3 + 661m2 + 744m + 302 , (22)
which is strictly positive for all m ≥ 31 (Lean 4: buffered_d3_pos_all_m). At m = 63 (hU =
62), 63 < D3(63)/N3(63) = 552,524,036/8,677,628 < 64 (Lean 4: buffered_d3_xu_sharp_63),
so the central-vertex trigger αL ≥ 4/3 fires at exactly L = 61, recovering Xu’s sharp parameters
(h, L) = (62, 61) [10]. For every d ≥ 4, however, the bare triangle seed of Theorem 2.6 is strictly
superior asymptotically, achieving depth O(d3) instead of O(d4).
Proof. At δ = 0, the Schur complement at the buffer vertex o gives r±(o; 0) = 2√x − (x −
1)/rh(0) − 1/r±(v0; 0), where x = d − 1 ≥ 2 and rh(0) = √x m+1 m . Dividing by √x yields
ubuf ± (x, m) = 2− x−1 x m m+1 − 1 x u±(x,m) . Substituting the m → ∞ limit u±(x, ∞) = x2+x+2∓(x+2)√x x2+x∓x√x
from (12)–(13) gives ubuf ± (x, ∞) = A±(x)/(xP±(x, ∞)) with A±(x) = (x + 1)P±(x, ∞) −
Q±(x, ∞) = (x3 + x2 + 2x + 2) ∓ (x2 + 2x + 2)√x. For every x ≥ 2, both P±(x, ∞) > 0 and
A±(x) > 0 (since (x3 + x2 + 2x + 2)2 − x(x2 + 2x + 2)2 = x6 + x5 + 2x4 + 2x3 + 3x2 + 4x + 4 > 0),
so r±(o; 0) > 0 asymptotically. Taking the Galois-conjugate harmonic average yields identically
1+ 2(x2−2) x6+x5+2x4+2x3+3x2+4x+4 = 1+ 2(d2−2d−1) d6−5d5+11d4−14d3+11d2−d+1 , whose numerator and denominator
are manifestly strictly positive for every integer d = x + 1 ≥ 3 (and independently cross-checked
in Q(
√
d − 1) for d = 3 . . . 20 in verify_bilu_linial_all_d.py). Setting x = 2 (d = 3) at fi-
nite m in ubuf ± (2, m) (where ubuf ± (2, m) > 0 for all m ≥ 1) and rationalizing the Galois conjugate
produces (22).
Table 1 records the exact zero-float optimal parameters (mopt, Lopt) minimizing the tree-join
exponent m+L for d = 4 . . . 10, contrasted with the d = 3 buffered recovery and the closed-form
Lean witness 10(d − 1)3 (see also Figure 2).
8
```

---

## Page 9

```text
Table 1: Exact zero-float optimal parameters (mopt = hU + 1, Lopt central) for the bare triangle
counterexample Gd,h,L (d = 4 . . . 10) and the buffered cubic recovery (d = 3). All entries are
certified in exact rational arithmetic by verify_bilu_linial_all_d.py.
d Seed type Exact α∞ − 1 mmin mopt Lopt central Min m + L Closed-form 10(d − 1)3
3 Buffered (o−K3) 1/31 31 63 61 124 —
4 Bare K3 2/121 60 115 127 242 270
5 Bare K3 1/85 87 167 178 345 640
6 Bare K3 6/779 133 258 268 526 1,250
7 Bare K3 1/194 198 383 401 784 2,160
8 Bare K3 10/2797 284 559 568 1,127 3,430
9 Bare K3 3/1169 394 769 799 1,568 5,120
10 Bare K3 14/7375 531 1,057 1,059 2,116 7,290
Figure 2: (a) Exact optimal tree-join exponent mopt + Lopt versus our closed-form Lean-verified
witness 10(d − 1)3 for d = 4 . . . 10, alongside the d = 3 buffered recovery (m, L) = (63, 61). (b)
Exact (m, L) optimization tradeoff for d = 4 showing the optimal plateau m+L = 242 (attained
by the 14 integer pairs (115, 127), . . . , (128, 114), with smallest seed height at (115, 127)).
3 Universal Pythagorean Cartesian Lifting and Counterexam-
ple Repair
Despite the universal failure of the Bilu–Linial conjecture for non-Ramanujan d-regular graphs
at every degree d ≥ 3, we now prove that every counterexample is surprisingly fragile under
Cartesian products with bipartite graphs—and in particular under hypercube lifting G □ Qr.
Theorem 3.1 (Pythagorean Anti-Commuting Cartesian-Product Signing Theorem). Let G1 be
any finite simple graph (not necessarily regular or bipartite) with signed adjacency matrix AS1 ,
and let G2 be any finite simple bipartite graph with signed adjacency matrix AS2 and bipartition
grading matrix Γ2 = diag(gu)u∈V (G2) (gu ∈ {±1}, gu = −gv for all uv ∈ E(G2)). Define the
twisted Cartesian-product signing ~S on G1 □ G2 by
A ~S := (AS1 ⊗ Γ2) + (I|V (G1)| ⊗ AS2 ). (23)
Then A ~S is a valid {±1}-signing of G1 □ G2 satisfying the exact matrix identity
A2 ~S = (A2 S1 ⊗ I|V (G2)|) + (I|V (G1)| ⊗ A2 S2 ). (24)
Consequently, the eigenvalues of A2 ~S are {λ2 +µ2} (with matching multiplicities) over eigenvalues
λ of AS1 and µ of AS2 , so every eigenvalue of A ~S lies in {±
√
λ2 + µ2} (both signs occur whenever
9
```

---

## Page 10

```text
µ ⁄= 0 or ker(AS2 ) is Γ2-balanced; when µ = 0 and ker(AS2 ) is Γ2-unbalanced, e.g. K3 □ P3, the
eigenvalues on ker(AS2 ) are λγ with signs matching sgn(λ)Γ2|ker(AS2 )), and
σ∗(G1 □ G2) ≤ σ∗(G1) + σ∗(G2). (25)
Proof. Since Γ2 is diagonal with entries ±1, multiplying each G1-layer edge (i, u) ∼ (j, u) by
gu ∈ {±1} preserves {±1}-signing validity, while I ⊗ AS2 signs each G2-fiber edge (i, u) ∼ (i, v)
by S2(u, v). Because G2 is bipartite with grading Γ2, we have Γ2 2 = I and Γ2AS2 + AS2 Γ2 = 0.
Expanding (23) gives
A2 ~S = (A2 S1 ⊗ Γ2 2) + (I ⊗ A2 S2 ) + AS1 ⊗ (Γ2AS2 + AS2 Γ2) = (A2 S1 ⊗ I) + (I ⊗ A2 S2 ),
verified entrywise over Z for arbitrary finite dimensions m, n as pythagorean_tensor_sq in
Lean 4. Since A2 S1 ⊗ I and I ⊗ A2 S2 commute and are symmetric, ‖A ~S ‖2 2 = ‖AS1 ‖2 2 + ‖AS2 ‖2 2;
minimizing over S1, S2 yields (25).
Corollary 3.2 (Universal Hypercube Repair of Bilu–Linial Counterexamples). Let G be any
d-regular graph (d ≥ 2)—including Xu’s cubic counterexample F [10] and our higher-degree
counterexamples Gd,h,L of Theorem 2.6—and let Qr = K□r 2 denote the r-dimensional hypercube.
Then:
1. Hypercube lift law: σ∗(G □ Qr) ≤ σ∗(G) + r for every r ≥ 1.
2. Single-prism repair for all cubic graphs: For every 3-regular graph G (without using
any non-trivial signing of G!), its prism G□K2 is 4-regular and strictly satisfies the two-sided
Bilu–Linial bound:
σ∗(G □ K2) ≤ 32 + 1 = 10 < 12 = 4(4 − 1). (26)
3. Universal elementary repair (d ≥ 3): Using only the trivial bound σ∗(G) ≤ d2, G □ Qr
satisfies the two-sided Bilu–Linial bound σ∗(G□Qr) ≤ 4(d+r −1) for every r ≥ ⌈(d−2)2/3⌉
(Lean 4: hypercube_repair_all_d).
4. Linear repair via Huang’s bound (d ≥ 3): Combining (25) with Huang’s universal
signing bound σ∗(G) ≤ 8(d − 1) (d ≥ 3) [5], G □ Qr satisfies the two-sided Bilu–Linial bound
for every r ≥ ⌈4(d − 1)/3⌉ (Lean 4: huang_linear_repair).
5. Unconditional product families: For every d1-regular graph G1 with d1 ≤ 4 (even non-
Bilu–Linial!) and every bipartite d2-regular graph G2 with d2 ≥ 2, combining (25) with
Marcus–Spielman–Srivastava (σ∗(G2) ≤ 4(d2 − 1)) yields σ∗(G1 □ G2) ≤ d2 1 + 4(d2 − 1) ≤
4(d1 + d2 − 1). In particular, every odd prism Y2k+1 = C2k+1 □ K2 (k ≥ 1) satisfies
σ∗(Y2k+1) ≤ 4 + 1 = 5 < 8.
Proof. Since K2 is bipartite with σ∗(K2) = 1, induction on r via Theorem 3.1 gives σ∗(G□Qr) ≤
σ∗(G) + r. Because G □ Qr is (d + r)-regular, the Bilu–Linial threshold is 4(d + r − 1), while
the upper bound grows by only +1 per lift, gaining +3 in margin at each step. Substituting
σ∗(G) ≤ d2 gives d2 +r ≤ 4(d+r −1) ⇐⇒ (d−2)2 ≤ 3r; substituting Huang’s σ∗(G) ≤ 8(d−1)
gives 8(d − 1) + r ≤ 4(d + r − 1) ⇐⇒ 4(d − 1) ≤ 3r. Item (5) follows from d2 1 ≤ 4d1 for d1 ≤ 4
and σ∗(C2k+1) ≤ 4.
Proposition 3.3 (Constructive Sylvester–Hadamard Resolution for All Complete Graphs Kn).
For every integer n ≥ 3, the explicit Sylvester–Hadamard signing [9] SSH(i, j) := (−1)popcount(i&j)
(0 ≤ i ⁄= j < n) satisfies σ∗(Kn) ≤ ‖ASSH (Kn)‖2 2 ≤ 4(n − 2), proving the two-sided Bilu–Linial
bound unconditionally for all complete graphs Kn.
10
```

---

## Page 11

```text
Proof. For n ≥ 9, let m = 2⌈log2 n⌉ < 2n and let Hm ∈ {±1}m×m be the symmetric Sylvester–
Hadamard matrix with entries (Hm)i,j = (−1)popcount(i&j) (0 ≤ i, j < m). Its diagonal is Dm :=
diag
(
(−1)popcount(i))m−1 i=0 (since i & i = i), which satisfies ‖Dm‖2 = 1, while H 2 m = mIm gives
‖Hm‖2 = √m. By the triangle inequality, ‖Hm −Dm‖2 ≤ ‖Hm‖2 +‖Dm‖2 = √m+1 < √ 2n+1.
Because ASSH (Kn) is the leading n × n principal submatrix of Hm − Dm, Cauchy interlacing [4]
gives
‖ASSH (Kn)‖2 <
√
2n + 1 < 2
√
n − 2,
where the strict inequality
√
2n+1 < 2√n − 2 is equivalent to 2n−7 > 0 and (2n−7)2 > 16(n−
2), i.e., 4n2 − 44n + 81 > 0, which holds for every n ≥ 9 (Lean 4: sylvester_hadamard_all_n).
For 3 ≤ n ≤ 8, 4(n − 2)I − ASSH (Kn)2 ≽ 0 is verified directly by exact rational LDL⊤ factor-
ization (Section 4).
4 Exact C4-Frustration Moment Laws and Zero-Float Certifica-
tion
Theorem 4.1 (Switching-Class Trace and C4-Frustration Moment Laws). Let G be a finite
simple d-regular graph on n vertices and let S ∈ {±1}E(G) be any signing. Denote by c+ 3 (S), c− 3 (S)
(resp. c+ 4 (S), c− 4 (S)) the numbers of positive and negative 3-cycles (resp. 4-cycles) in (G, S), and
set ∆4(S) := c+ 4 (S) − c− 4 (S). Then:
tr(A2 S ) = nd, tr(A3 S ) = 6 ( c+ 3 (S) − c− 3 (S) ) , tr(A4 S ) = nd(2d − 1) + 8∆4(S). (27)
Consequently, the squared spectral radius satisfies the exact frustration-moment lower bound
‖AS ‖2 2 ≥ tr(A4 S ) tr(A2 S ) = (2d − 1) + 8 ∆4(S) nd . (28)
In particular, if G has girth at least 5, then ‖AS ‖2 2 ≥ 2d − 1 for every signing S.
Proof. Every closed walk of length 2 traverses an edge twice (weight s2 e = +1), giving tr(A2 S ) =
nd. Closed walks of length 3 are oriented triangles (6 per K3), giving tr(A3 S ) = 6(c+ 3 − c− 3 ).
Closed walks of length 4 from a vertex v either backtrack along edges (d walks of the form
v−u−v−u−v plus 2d(d − 1) walks of the form v−u−v−w−v or v−u−w−u−v, all with sign
product +1, totaling d(2d − 1) per vertex) or traverse a 4-cycle (8 oriented walks per C4, each
weighted by the cycle’s sign product ±1), proving (27). Setting xi = λi(AS )2 ∈ [0, M ] with
M = ‖AS ‖2 2, we have ∑ x2 i ≤ M ∑ xi (Lean 4: c4_moment_lower_bound), yielding (28).
4.1 Zero-Float Exact Rational LDL⊤ Certification Suite
Observe that the two-sided Bilu–Linial inequality (2) is completely square-root-free:
‖AS ‖2 ≤ 2
√
d − 1 ⇐⇒ M (S) := 4(d − 1)I − A2 S ≽ 0, (29)
where M (S) ∈ Zn×n is an integer symmetric matrix. Positive semidefiniteness of M (S) is certi-
fied with zero floating-point error via exact rational LDL⊤ factorization in Python’s fractions.Fraction
(pure standard library; script verify_bilu_linial_all_d.py):
• Theorem 2.6 algebraic audit: 950/950 exact Z[√x] Galois-conjugate checks (d = 3 . . . 40,
m = 1 . . . 25); closed-form witness m = 5(d − 1)3 verified for all d = 4 . . . 30; optimal
(mopt, Lopt) verified by step-by-step rational AM–HM iteration for d = 4 . . . 10 and buffered
d = 3 (m = 31 . . . 75).
11
```

---

## Page 12

```text
Figure 3: (a) Universal hypercube repair depth r(d) in G □ Qr (Corollary 3.2): elementary
quadratic bound ⌈(d − 2)2/3⌉ versus linear bound ⌈4(d − 1)/3⌉ combined with Huang [5],
highlighting the single-prism repair (r = 1) for every cubic counterexample. (b) Certified
non-bipartite regular benchmarks read directly from data/verification_summary.json, com-
paring each certified signing’s exact C4-moment lower bound (28), its exact rational LDL⊤-
certified upper bound ‖AS ‖2 2 (asterisks mark provably exact optima σ∗(G), including Octahe-
dron A2 S = 4I), and the Bilu–Linial threshold 4(d − 1).
• Theorem 3.1 & Proposition 3.3: Entrywise verification of (24) and exact LDL⊤ cer-
tification on 7 non-bipartite Cartesian lifts (K4 □ K2, Petersen □ K2, C5 □ K2, C7 □ K2,
C9 □ K2, K5 □ C4, Petersen □ C4), all 18 complete graphs K3 . . . K20 (every one certified by
the unshifted Sylvester–Hadamard signing), all 12 odd prisms Y3 . . . Y25, and all 11 Möbius
ladders M4 . . . M24.
• Exhaustive small cubic graphs (n ≤ 10) and non-bipartite benchmarks: All 27
connected simple cubic graphs on n ∈ {4, 6, 8, 10} vertices (1 + 2 + 5 + 19, matching Busse-
maker et al. [2]; 23 non-bipartite and 4 bipartite) are exhaustively enumerated and certified
by exact rational LDL⊤, along with 10 famous non-bipartite regular benchmarks (K4, Y5,
Petersen, Dodecahedron, K5, Octahedron K2,2,2 with exact orthogonal signing A2 S = 4I,
C7(1, 2), C9(1, 2), Truncated Tetrahedron, and Icosahedron) and 37/37 exact C4-trace iden-
tity checks (27).
5 Constructive Lean 4.36.0 Formalization and Axiom Audit
The standalone module BiluLinialAllDCore.lean (1,214 lines, 49,338 bytes, SHA-256 prefix
ee52b98d2dc9) compiles cleanly under Lean 4.36.0 with -DwarningAsError=true and lake
build (zero Mathlib dependencies). Rather than introducing classical real analysis or square
roots, we construct a self-contained positive rational arithmetic (PRat), univariate and bivariate
integer polynomial reflection rings (Poly, BPoly), and the quadratic extension Z[√x] (QExt).
Table 2 summarizes the main kernel-verified theorems; an exhaustive #print axioms audit over
all 56 public theorems confirms strictly constructive dependence on [propext, Quot.sound]
only (zero Classical.choice, zero sorry).
6 Discussion and Open Problems
Our results complete the degree classification of the general Bilu–Linial signing conjecture: the
universal statement (2) fails for every integer degree d ≥ 3 (Theorem 2.6 combined with Xu
12
```

---

## Page 13

```text
Table 2: Selected kernel-verified theorems in BiluLinialAllDCore.lean (Lean 4.36.0,
-DwarningAsError=true). All 56/56 public theorems depend solely on [propext,
Quot.sound] (zero Classical.choice, zero sorry).
Lean Theorem Identifier Mathematical Content Axioms
tree_step_formula Exact (d − 1)-ary tree recurrence 2 − 1/uh = uh+1 propext, Quot.sound
am_hm_join_step, am_hm_t_countdown AM–HM join propagation & t ↦→ t − 1 law propext, Quot.sound
quantitative_eta_margin_int Quantitative δ-perturbation margin η ≤ ε2/4 propext, Quot.sound
QExt.conjugate_harmonic_is_rational Galois cancellation of √x in 1 2 (Q/P + Q/P ) propext, Quot.sound
bare_triangle_galois_num_den Exact Z[x, m] identity for N (x, m) and D(x, m) propext, Quot.sound
asymptotic_margin_formula Leading margin 2(d − 3)/(d4 − 3d3 + 4d2 − 3d + 5) propext, Quot.sound
bare_triangle_pos_all_d ∀d ≥ 4, m = 5(d − 1)3 ⇒ 0 < D < mN propext, Quot.sound
buffered_d3_pos_all_m, ..._xu_sharp_63 d = 3 positivity (m ≥ 31) & Xu recovery (m = 63) propext, Quot.sound
pythagorean_tensor_sq (A ⊗ Γ + I ⊗ B)2 = A2 ⊗ I + I ⊗ B2 propext, Quot.sound
cubic_prism_repair, hypercube_repair_all_d r = 1 cubic repair & r = ⌈(d − 2)2/3⌉ (d ≥ 2) none / propext, Quot.sound
huang_linear_repair Linear repair r = ⌈4(d − 1)/3⌉ via Huang [5] propext, Quot.sound
sylvester_hadamard_all_n Cleared Kn quadratic 16(n − 2) < (2n − 7)2 (n ≥ 9) propext, Quot.sound
c4_moment_lower_bound Finite-list second moment ∑ x2 i ≤ M ∑ xi propext, Quot.sound
[10]), yet every such counterexample is repaired to strict two-sided Bilu–Linial validity by a finite
hypercube lift G □ Qr (with r = 1 for every cubic graph and r = O(d) in general, Corollary 3.2).
Three natural open problems stand out:
1. Ramanujan-base Bilu–Linial conjecture: Does σ∗(G) ≤ 4(d − 1) hold for every con-
nected non-bipartite Ramanujan d-regular graph G (d ≥ 3)?
2. Minimum counterexample order: Our d = 4 bare-triangle construction yields m + L =
242 (vs. m + L = 124 for buffered d = 3). Can multi-clique or high-girth seeds reduce the
counterexample order to o(dΘ(d3)) or to explicit small non-Ramanujan graphs?
3. Sharp universal constant Λ(d) := supG d-reg. σ∗(G)/(4(d − 1)): Theorem 2.6 proves
Λ(d) > 1 for all d ≥ 3, while Huang [5] proves Λ(d) ≤ 2. Determining lim inf d→∞ Λ(d)
remains wide open.
References
[1] Yonatan Bilu and Nathan Linial. Lifts, discrepancy and nearly optimal spectral gap. Com-
binatorica, 26(5):495–519, 2006.
[2] F. C. Bussemaker, S. Čobeljić, D. M. Cvetković, and J. J. Seidel. Cubic graphs on ≤ 14
vertices. Journal of Combinatorial Theory, Series B, 23(2–3):234–235, 1977.
[3] Chris Hall, Doron Puder, and William F. Sawin. Ramanujan coverings of graphs. Advances
in Mathematics, 323:367–410, 2018.
[4] Roger A. Horn and Charles R. Johnson. Matrix Analysis. Cambridge University Press, 2nd
edition, 2013.
[5] Zejun Huang. A
√
2-approximation to the Bilu–Linial conjecture. arXiv preprint
arXiv:2609.17551 [math.CO], 2026.
[6] Alexander Lubotzky, Ralph Phillips, and Peter Sarnak. Ramanujan graphs. Combinatorica,
8(3):261–277, 1988.
[7] Adam W. Marcus, Daniel A. Spielman, and Nikhil Srivastava. Interlacing families I: Bi-
partite Ramanujan graphs of all degrees. Annals of Mathematics, 182(1):307–325, 2015.
[8] A. Nilli. On the second eigenvalue of a graph. Discrete Mathematics, 91(2):207–210, 1991.
13
```

---

## Page 14

```text
[9] J. J. Sylvester. Thoughts on inverse orthogonal matrices, simultaneous sign-successions,
and tessellated pavements in two or more colours, with applications to Newton’s rule,
ornamental tile-work, and the theory of numbers. Philosophical Magazine, 34:461–475,
1867.
[10] Zhiqiang Xu. A 3-regular counterexample to the Bilu–Linial signing conjecture. arXiv
preprint arXiv:2609.15591 [math.CO], 2026.
[11] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
14
```
