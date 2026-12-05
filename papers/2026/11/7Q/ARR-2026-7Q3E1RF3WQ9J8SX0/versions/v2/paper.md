# Normal and Misere Graph NoGo in Standalone Lean 4: Liberty Mechanics, Infinite-Family Mirror-Pairing, Repaired Checkerboard Reserve Bounds, Linear Coins-are-Lava Margin, and Exact Small-Graph Certificates

Canonical source of truth: `paper.pdf` (`ARR-2026-7Q3E1RF3WQ9J8SX0` v2).

--- Page 1 ---
Normal and Misère Graph NoGo in Standalone
Lean 4: Liberty Mechanics, Infinite-Family
Mirror-Pairing, Repaired Checkerboard Reserve
Bounds, Linear Coins-are-Lava Margin, and Exact
Small-Graph Certificates
Major Revision (v2) of ARR-2026-7Q3E1RF3WQ9J8SX0
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We
present
a
complete,
standalone,
zero-dependency
Lean
4.36.0
formal-
ization
(GridNoGoV2.lean,
1,273
lines,
zero
Mathlib
imports,
compiled
with
-DwarningAsError=true, zero sorry, zero native_decide, zero partial, and zero
custom axioms) of Normal-Play and Misère-Play Graph NoGo, together with repaired
checkerboard reserve bounds and Coins-are-Lava margin theorems.
This major revi-
sion (v2) directly resolves every mathematical and structural defect of v1 across four
mechanized pillars (20 audited primary theorems:
1 axiom-free definitional theorem
and 19 in standard {propext, Classical.choice, Quot.sound}):
(1) authentic fi-
nite simple graphs (SimpleGraph n), board colorings, bounded same-color reachability
with full graph-walk cycle removal, liberty-based legality enforcing both no-suicide and
no-capture, strict empty-count termination, non-existence of legal full boards, exact
Black/White color symmetry, graph-isomorphism equivariance, and exact disjoint-union
legality factorization; (2) unified fuel-invariant Normal-Play and Misère-Play game-tree
outcome semantics, exact terminal duality, outcome color symmetry, an infinite-family
Tweedledum–Tweedledee
Mirror-Pairing
Theorem
proving
that
Second
Player
wins
Normal-Play Graph NoGo on G ⊔G for every finite graph G of arbitrary order n, and
exact Normal-vs-Misère separation on P2; (3) the repaired Checkerboard White Reserve
waiting-move cap under the explicit NoExteriorLiberties hypothesis paired with a
constructive P5 counterexample proving necessity of that hypothesis, the exact linear
Coins-are-Lava safety margin N 2 −(2tN + 1) = 3N −1 = 6t + 8 ≥8 (∆1 = 6, ∆2 = 0,
explicitly correcting v1’s erroneous “quadratic margin” claim), and exact B2CL AND/OR
inflow characterizations; and (4) kernel-certified Normal and Misère outcomes realizing
all four (Normal, Mis`ere) ∈{Black, White}2 polarities on P3, K3, P4, C4.
The formal
development is corroborated by a 3,286-node AST-audited pure-integer Python solver
covering 15 canonical graphs up to Grid(2, 4) (L8), 4 mirror-pairing unions, and a 6/6
passing adversarial red-team suite.
Subjects: Computer and information sciences.
Companion repository (MIT, tagged v1.0.0):
https://github.com/lluiseriksson/grid-nogo-combinatorial-certificates-v2
1
AIRR.SCIENCE  ·  ARR-2026-7Q3E1RF3WQ9J8SX0 v2  [Computer and inform...]  4 Dec 2026


--- Page 2 ---
1
Introduction, Resolution of v1 Defects, and Epistemic Scope
NoGo (also known as Anti-Atari Go) is a partizan combinatorial game played on a finite graph
G = (V, E) in which Black and White alternate placing stones on empty vertices such that
neither the newly placed stone’s group nor any opponent group loses its last liberty (simulta-
neously forbidding suicide and capture). Burke and Hearn [1] initiated the complexity study
of Graph NoGo, and Burke, Davies, and Tennenhouse [2] established PSPACE-completeness of
normal and misère grid NoGo via Coins-are-Lava and Bounded Two-Player Constraint Logic
(B2CL) [3].
1.1
Complete Resolution of v1 Screening Objections
Version 1 of ARR-2026-7Q3E1RF3WQ9J8SX0 failed calibrated dual-model review due to five con-
crete mathematical and presentation defects. Table 1 records every v1 defect alongside its exact
v2 fix.
Table 1: Resolution ledger for every v1 defect in ARR-2026-7Q3E1RF3WQ9J8SX0.
v1 Defect
Failure Mode Identified in Screening
Exact v2 Resolution (Lean 4 + Verifier)
1.
False “quadratic margin”
claim
Called N2 −(2tN + 1) = 3N −1 a
“quadratic safety margin” despite strict
linearity in N and t.
Formally proved N2 −(2tN +1) = 3N −1 =
6t+8 with ∆1 = 6, ∆2 = 0 (Thms. 4.3, 4.4),
explicitly correcting v1.
2. Missing reserve hypothesis
Claimed h = x + 1 −a holes yield x −
a waiting moves without requiring zero
exterior liberties.
Explicit NoExteriorLiberties hypothesis in
Thm. 4.1 + formal P5 necessity counterex-
ample (Thm. 4.2).
3.
Omitted Misère rules in
Mode 4
Reported
misère
outcomes
in
ta-
bles/figures while Mode 4 specified only
Normal Play.
Unified Normal and Misère semantics in
both
Lean
4
(normalWins,
misereWins,
Thm. 3.1) and Python.
4.
Overstated PSPACE ti-
tle/scope
Title implied PSPACE-completeness cer-
tificates while only small finite gadgets
were checked.
Honest title and explicit Section 1.2 scope
boundary separating proved Lean theorems
from external PSPACE reductions [2].
5.
Omitted
Lean
defini-
tions/proofs
PDF printed only identifier names with-
out
definitions,
quantifiers,
or
proof
structures.
Complete
self-contained
manuscript
with
all formal definitions, theorem statements,
proofs, figure, and axiom ledger.
1.2
Epistemic Scope Boundary
We draw an unmistakable boundary between what is proved in Lean 4, what is corroborated
in pure-integer Python, and what lies outside formal scope:
1. Machine-checked in Lean 4.36.0 (GridNoGoV2.lean, 20 audited primary theo-
rems): real SimpleGraph n liberty mechanics and NoGo legality, full-board impossibil-
ity, move termination, color symmetry, graph-isomorphism equivariance, disjoint-union
legality factorization (via cycle-removal reachability convergence at k = n), fuel-invariant
Normal and Misère outcome semantics, terminal duality, the infinite-family Mirror-Pairing
Theorem on G ⊔G for all finite graphs G, the repaired Checkerboard White Reserve cap
plus P5 necessity counterexample, strict linearity of the Coins-are-Lava margin 6t + 8, ex-
act B2CL AND/OR activation characterizations, and kernel-certified Normal and Misère
outcomes realizing all four (Normal, Mis`ere) polarities on P2, P3, K3, P4, C4.
2. Corroborated by AST-audited pure-integer Python (verify_nogo_v2.py, 3,286
AST nodes): exact memoized Normal and Misère game-tree solves across 15 canonical
graphs up to Grid(2, 4) (L8, 8 vertices) and 4 mirror-pairing unions up to C4⊔C4, checker-
board reserves for h = 1, . . . , 6, and Coins-are-Lava linearity for t = 0, . . . , 100. Larger
graphs (n ≥5) are verified in pure-integer Python rather than compiled as Lean kernel
terms, and no machine-checked Lean-to-Python extractor is claimed.
2


--- Page 3 ---
3. Outside formal scope: the full polynomial-time PSPACE-completeness reductions for
arbitrary n × n Grid NoGo, Coins-are-Lava, and Subcubic Bipartite Graph NoGo [2]
(which require full grid-gadget layout and QBF/B2CL hardness machinery beyond our
standalone combinatorial game kernel).
2
Pillar 1: Graph NoGo Liberty Mechanics, Symmetries, and
Disjoint-Union Factorization
Definition 2.1 (Simple Graphs, Same-Color Reachability, Liberties, and NoGo Legality).
A finite simple graph G : SimpleGraph n consists of a symmetric, loopless adjacency pred-
icate adj : Fin n →Fin n →Bool.
A board b : Fin n →{empty, black, white} has
empty count emptyCount(b) = |{u : b(u) = empty}|.
Bounded same-color reachability
sameColorReach(G, b, c, k, u, v) holds iff v is reachable from u in at most k steps through color-c
vertices. Vertex u has a liberty (hasLiberty(G, b, u)) iff either b(u) = empty or some w with
sameColorReach(G, b, b(u), n, u, w) = true is adjacent to an empty vertex e. A board is legal
(isLegalBoard(G, b)) iff every vertex has a liberty; a move (c, v) is legal (isLegalMove(G, b, c, v))
iff c̸ = empty, b(v) = empty, and isLegalBoard(G, place(b, v, c)) = true.
Theorem 2.1 (Foundational Liberty, Termination, Symmetry, and Isomorphism Laws).
Lean
4:
emptyBoard_isLegal,
fullBoard_never_legal,
legalMove_decreases_emptyCount,
legalMove_color_symmetry, legalMove_iso_equivariance.
For every finite simple graph G : SimpleGraph n, board b, color c, vertex v, and graph isomor-
phism π : GraphIso G H:
1. isLegalBoard(G, emptyBoard n) = true;
2. if n ≥1 and ∀u, b(u)̸ = empty, then isLegalBoard(G, b) = false (every legal board keeps
≥1 empty vertex);
3. isLegalMove(G, b, c, v) = true ⇒emptyCount(place(b, v, c)) + 1 = emptyCount(b);
4. swapping Black and White (flipBoard, flipColor) preserves isLegalBoard, isLegalMove,
and emptyCount;
5. transporting b along π preserves isLegalBoard and maps isLegalMove(G, b, c, v) identically
to isLegalMove(H, π∗b, c, π(v)).
Theorem
2.2
(Exact
Disjoint-Union
Legality
Factorization).
Lean
4:
disjointUnion_legality_factorization.
For all G1 : SimpleGraph n1, G2 : SimpleGraph n2, and b : Board (n1 + n2):
isLegalBoard(G1 ⊔G2, b) = isLegalBoard(G1, b|G1) ∧isLegalBoard(G2, b|G2).
Proof sketch. Because G1 ⊔G2 has no edges crossing between inl(Fin n1) and inr(Fin n2), any
same-color walk starting in G1 remains inside G1. To match the horizon n1 + n2 of G1 ⊔G2 to
the horizon n1 of G1, we prove a general cycle-removal lemma (walk_to_nodup + pigeonhole
nodup_length_le_subset): every same-color walk in a graph on n1 vertices shortens to a
duplicate-free walk of length ≤n1, so sameColorReach(G1, b|G1, c, n1 + n2, u, w) = true ⇒
sameColorReach(G1, b|G1, c, n1, u, w) = true. The right component is symmetric.
3
Pillar 2: Unified Normal & Misère Semantics and Infinite-
Family Mirror-Pairing
Define bounded game-tree evaluators normalWinsAux(G, f, b, c) (where f = 0 returns false
and
f + 1
checks
∃v,
isLegalMove(G, b, c, v) ∧¬ normalWinsAux(G, f, place(b, v, c), c))
3


--- Page 4 ---
and
misereWinsAux(G, f, b, c)
(which
returns
true
immediately
whenever
hasAnyLegalMove(G, b, c)
=
false, and otherwise searches for a move leaving the op-
ponent losing).
Set normalWins(G, b, c)
:=
normalWinsAux(G, emptyCount(b), b, c) and
misereWins(G, b, c) := misereWinsAux(G, emptyCount(b), b, c).
Theorem
3.1
(Fuel-Invariance,
Terminal
Duality,
and
Outcome
Color
Symme-
try). Lean 4:
outcome_fuel_invariance, normal_terminal_loses_and_misere_terminal_wins,
outcome_color_symmetry.
For every G : SimpleGraph n, board b, color c, and fuel f ≥emptyCount(b):
1. normalWinsAux(G, f, b, c)
=
normalWins(G, b, c) and misereWinsAux(G, f, b, c)
=
misereWins(G, b, c);
2. if
hasAnyLegalMove(G, b, c)
=
false,
then
normalWins(G, b, c)
=
false
and
misereWins(G, b, c) = true;
3. normalWins(G, b, c)
=
normalWins(G, b, c)
and
misereWins(G, b, c)
=
misereWins(G, b, c).
Theorem 3.2 (Infinite-Family Tweedledum–Tweedledee Mirror-Pairing Theorem). Lean 4:
mirror_pairing_second_player_wins_normal.
Call b : Board (n + n) mirror-antisymmetric (IsMirrorAntiSymm) if ∀u : Fin n, b(inr u) =
b(inl u). For EVERY finite simple graph G : SimpleGraph n of arbitrary order n:
1. for every mirror-antisymmetric board b and color c, normalWins(G ⊔G, b, c) = false;
2. in particular, from the empty board, Second Player (White) always wins Normal-Play
Graph NoGo on G ⊔G: normalWins(G ⊔G, emptyBoard (n + n), black) = false.
Proof sketch. By induction on fuel f
≥
emptyCount(b).
Let σ
:
Fin
(n + n)
→
Fin (n + n) swap inl u ↔inr u (σ(x)̸ = x).
Suppose player c makes any legal move
v in G ⊔G from mirror-antisymmetric b, reaching b′ = place(b, v, c).
By antisymmetry,
b(σ(v)) = b(v) = empty, and since σ(v)̸ = v, b′(σ(v)) = empty.
Let the opponent re-
ply with c at σ(v), forming b′′ = place(b′, σ(v), c). This restores exact mirror-antisymmetry
(mirror_place_restores_antisymm): one copy of b′′ equals the legal modified copy of b′ while
the opposite copy is its exact color-flip. By Theorem 2.2 and Theorem 2.1(4), b′′ is legal, so
σ(v) is a legal reply reducing emptyCount by 2. By the induction hypothesis, player c loses
from b′′, hence v cannot win.
Theorem 3.3 (Normal vs. Misère Separation on P2 and Mirror Corollary on P2 ⊔P2). Lean 4:
normal_vs_misere_exact_separation_p2.
normalWins(P2, empty, black)
=
true,
misereWins(P2, empty, black)
=
false,
and
normalWins(P2 ⊔P2, empty, black) = false.
4
Pillar 3:
Repaired Checkerboard Reserve Bounds, Linear
Coins-are-Lava Margin, and B2CL Gates
Definition 4.1 (Zero Exterior Liberties). Given G : SimpleGraph n, board b′, White stone
r, and hole list H ⊆Fin n, define NoExteriorLiberties(G, b′, r, H) to mean b′(r) = white and
every empty vertex e adjacent to any vertex w in r’s White component satisfies e ∈H.
Theorem
4.1
(Repaired
Checkerboard
White
Reserve
Waiting-Move
Cap). Lean
4:
checkerboard_reserve_no_exterior_liberty_cap.
Whenever NoExteriorLiberties(G, b′, r, H) and ∀e ∈H, b′(e)̸ = empty (AllFilled), we have
4


--- Page 5 ---
isLegalBoard(G, b′) = false. Consequently, if H contains h = x + 1 −a interior holes with no
exterior liberties, at most h −1 = x −a holes can be legally filled without capturing the White
reserve.
Theorem
4.2
(Necessity
Counterexample
for
NoExteriorLiberties).
Lean
4:
checkerboard_reserve_exterior_liberty_counterexample.
On the 5-vertex path P5 (0−1−2−3−4) with White reserve at vertex 2,
single inte-
rior hole H
=
[1] (h
=
1),
private Black liberty at 0,
and exterior White liberty
at 3,
omitting NoExteriorLiberties permits Black to legally fill all h
=
1 holes
(isLegalMove(P5, b, black, 1) = true), formally refuting v1’s unhypothesized waiting-move
count.
Theorem
4.3
(Exact
Linear
Coins-are-Lava
Safety
Margin).
Lean
4:
coins_lava_exact_linear_margin.
For grid side N = 2t + 3 (t ∈N), the Coins-are-Lava margin coinsLavaMargin(t) :=
N2 −(2tN + 1) satisfies:
coinsLavaMargin(t) = 3N −1 = 6t + 8 ≥8.
Theorem 4.4 (Strict Linearity: Constant First Difference and Zero Second Difference). Lean 4:
coins_lava_strict_linearity.
For every t ∈N, coinsLavaMargin(t + 1) −coinsLavaMargin(t) = 6 and coinsLavaMargin(t +
2) + coinsLavaMargin(t) = 2 · coinsLavaMargin(t + 1), proving that the margin is strictly linear
in t and N (explicitly correcting v1’s “quadratic safety margin” mischaracterization).
Theorem
4.5
(B2CL
AND/OR
Gate
Inflow
Characterization).
Lean
4:
b2cl_and_or_gate_characterization.
For all Boolean input orientations (inA, inB) under minimum legal inflow ≥2 (AND weights
1, 1, 2; OR weights 2, 2, 2): an outward output edge (inOut = false) is legal iff inA ∧inB at an
AND vertex and iff inA ∨inB at an OR vertex; when inOut = true, every input pair is legal.
5
Pillar 4: All Four (Normal, Mis`ere) Polarities, Axiom Ledger,
and Zero-Float Benchmarks
Theorem
5.1
(Kernel-Certified
Realization
of
All
Four
(Normal, Mis`ere)
Out-
come
Polarities).
Lean
4:
p3_normal_and_misere_exact,
k3_normal_and_misere_exact,
p4_normal_and_misere_exact, c4_normal_and_misere_exact.
Evaluated inside the Lean 4.36.0 kernel from empty boards:
P3 : (Black, Black),
K3 : (White, Black),
P4 : (White, White),
C4 = Grid(2, 2) : (Black, White).
Lean 4.36.0 Axiom Audit.
GridNoGoV2.lean (1,273 lines) compiles under Lean 4.36.0
([4]) with -DwarningAsError=true with zero errors,
zero warnings,
zero sorry,
zero
native_decide, zero partial, and zero Mathlib imports.
Table 2 records the exact out-
put of AuditAxioms.lean: 1 axiom-free theorem and 19 theorems using standard {propext,
Classical.choice, Quot.sound}, with zero custom axioms.
AST-Audited Pure-Integer Verification and Red-Team Harness.
The companion cer-
tifier scripts/verify_nogo_v2.py passes its strict AST zero-float audit (3,286 AST nodes, 0
violations, SHA-256 1f5aec11c415044f...). Table 3 and Figure 1 report exact Normal-Play
and Misère-Play winners and memoized state counts across 15 canonical graphs up to Grid(2, 4)
5


--- Page 6 ---
Table 2: Complete 20-theorem Lean 4.36.0 axiom audit (AuditAxioms.lean: 1 axiom-free, 19
standard {propext, Classical.choice, Quot.sound}, 0 custom axioms).
Pillar
Audited Primary Theorems in GridNoGoV2
Count
Axiom Set
1
emptyBoard_isLegal, fullBoard_never_legal, legalMove_decreases_emptyCount,
legalMove_color_symmetry,
legalMove_iso_equivariance,
disjointUnion_legality_factorization
6
Standard (3)
2
outcome_fuel_invariance,
outcome_color_symmetry,
normal_terminal_loses_and_misere_terminal_wins, mirror_pairing_second_player_wins_normal,
normal_vs_misere_exact_separation_p2
5
Standard (3)
3
b2cl_and_or_gate_characterization
1
∅(free)
3
checkerboard_reserve_no_exterior_liberty_cap, checkerboard_reserve_exterior_liberty_counterexample,
coins_lava_exact_linear_margin, coins_lava_strict_linearity
4
Standard (3)
4
p3_normal_and_misere_exact,
k3_normal_and_misere_exact,
p4_normal_and_misere_exact, c4_normal_and_misere_exact
4
Standard (3)
Total
All 20 primary theorems audited name-by-name in tests/test_redteam.py
20
1 free / 19 std
(L8) plus 4 mirror-pairing disjoint unions G ⊔G (all 4 confirming White wins Normal Play
per Theorem 3.2). All 6 adversarial red-team suites in tests/test_redteam.py pass: AST
float/division tamper rejection, suicide/capture/full-board rejection, checkerboard reserve cap
vs. P5 exterior-liberty bypass, Coins-are-Lava zero-second-difference check, all four polarities
plus mirror-pairing checks, and live Lean 4.36.0 compilation with exact 20-theorem name-by-
name axiom auditing and bit-for-bit equality with verification_report.json.
P2
P3
K3
P4
C4
K1,3
P5
P6
C6
2x3
K3,3
2x4
Graph family (Dark=Black wins, Light=White wins; left=Normal, right=Misère)
100
101
102
103
Memoized exact game states (log scale)
(a) Exact Normal vs. Misère Graph NoGo Outcomes & States
Normal: Black wins
Normal: White wins
Misère: Black wins
Misère: White wins
0
5
10
15
20
25
Parameter t (grid side N = 2t + 3; verified up to t = 100)
0
500
1000
1500
2000
2500
Cell count / safety margin
Strict linearity (Thms. 4.3, 4.4):
Δ1 = 6, Δ2 = 0
(corrects v1 'quadratic' error)
(b) Coins-are-Lava Exact Linear Safety Margin vs. Quadratic Terms
Total grid cells N2 = (2t + 3)2 (quadratic)
Occupied bound 2tN + 1 (quadratic)
Exact margin N2 −(2tN + 1) = 3N −1 = 6t + 8 (linear)
Figure 1: (a) Exact Normal-Play vs. Misère-Play winners and memoized game-tree state counts
across 12 canonical graphs (dark bars: Black wins; light bars: White wins). (b) Exact Coins-are-
Lava linear safety margin N2−(2tN +1) = 3N −1 = 6t+8 (∆1 = 6, ∆2 = 0; Theorems 4.3–4.4)
plotted against its quadratic summands N2 and 2tN + 1.
AI Assistance Disclosure.
Authored by Lluis Eriksson with AI-assisted Lean 4 proof engi-
neering, pure-integer verification scripting, and manuscript preparation (Google Antigravity).
All 20 primary theorems are independently typechecked by the Lean 4.36.0 kernel without
Mathlib or custom axioms.
References
[1] K. Burke and R. A. Hearn, PSPACE-completeness of NoGo on graphs, Games of No
Chance 5, MSRI Publications 70 (2019).
6


--- Page 7 ---
Table 3: Certified exact Normal-Play and Misère-Play Graph NoGo outcomes (15 canonical
graphs + 4 mirror-pairing unions).
Graph
n
|E|
Normal
St.
Misère
St.
Graph
n
|E|
Normal
St.
Misère
P2 (Lean)
2
1
Black
3
White
3
P6
6
5
Black
63
Black
P3 (Lean)
3
2
Black
6
Black
6
C6
6
6
White
63
White
K3 (Lean)
3
3
White
7
Black
10
Grid(2, 3)
6
7
White
78
White
P4 (Lean)
4
3
White
12
White
13
K3,3
6
9
Black
131
White
C4 (Lean)
4
4
Black
25
White
12
Grid(2, 4)
8
10
White
310
Black
K1,3
4
3
Black
14
White
10
P2 ⊔P2 (Thm. 3.2)
4
2
White
9
Black
K4
4
6
Black
25
White
14
P3 ⊔P3 (Thm. 3.2)
6
4
White
45
Black
P5
5
4
Black
36
White
25
K3 ⊔K3 (Thm. 3.2)
6
6
White
37
Black
C5
5
5
Black
54
Black
57
C4 ⊔C4 (Thm. 3.2)
8
8
White
183
Black
K1,4
5
4
Black
20
Black
31
[2] K. Burke, A. Davies, and C. Tennenhouse, Normal and misère Grid NoGo, Coins-are-Lava,
and Subcubic Bipartite Graph NoGo are PSPACE-complete, arXiv:2611.33127 (2026).
[3] R. A. Hearn and E. D. Demaine, Games, Puzzles, and Computation, A K Peters (2009).
[4] L. de Moura and S. Ullrich, The Lean 4 theorem prover and programming language, in
CADE-28, LNCS 12699, Springer (2021), 625–635.
7

