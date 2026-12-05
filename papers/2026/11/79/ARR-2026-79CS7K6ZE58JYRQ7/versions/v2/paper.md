# Type-Safe Monadic-Continuation Alpha-Beta Pruning: Exact CPS Equivalence, Knuth-Moore Fail-Soft Soundness, Ply-by-Ply Subgame Optimality, and Critical-Tree Complexity in Standalone Lean 4

Canonical source of truth: `paper.pdf` (`ARR-2026-79CS7K6ZE58JYRQ7` v2).

--- Page 1 ---
Type-Safe Monadic-Continuation Alpha-Beta
Pruning: Exact CPS Equivalence, Knuth–Moore
Fail-Soft Soundness, Ply-by-Ply Subgame Optimality,
and Critical-Tree Complexity in Standalone Lean 4
Major Revision (v2) of ARR-2026-79CS7K6ZE58JYRQ7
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
formaliza-
tion
(AlphaBetaContV2.lean,
1,628
lines,
zero
Mathlib
imports,
compiled
with
-DwarningAsError=true, zero sorry, zero native_decide, zero partial, and zero cus-
tom axioms) of monadic-continuation alpha-beta pruning, optimal-play extraction, and
exact leaf-evaluation complexity.
This major revision (v2) resolves every structural and
technical defect of the 3-page v1 summary across five mechanized pillars (20 audited pri-
mary theorems: 14 strictly constructive in ⊆{propext, Quot.sound} and 6 adding only
standard Classical.choice): (1) a type-safe non-empty inductive game tree (GameTree)
making empty internal nodes unrepresentable by construction, with exact minimax bounds,
negamax duality, and child-swap invariance; (2) full Knuth–Moore (1975) three-case fail-
soft soundness, fail-hard clamping identity, full-window exactness, and aspiration-window
re-search soundness; (3) genuine higher-order ReaderCont and callCC monadic continua-
tions with exact parametric CPS-to-direct equivalence (abCPS t (α, β) k = k(abVal α β t)
for every answer type r and continuation k : Z →r); (4) genuine ply-by-ply Definition-2
subgame optimality (IsOptimalPlay) verified along child-index paths, principal-variation
extraction (abPlay), and a formal counterexample on max(min(5, 1), 5) refuting v1’s weak
leaf-value criterion; and (5) leaf-count instrumentation (abCount), a kernel-certified 36-leaf
Wikipedia tree certificate (value 6, exact 18 pruned leaves, CPS value 6, and IsOptimalPlay
path [1,0,0,0]), the exact Knuth–Moore best-case critical-tree complexity (k + 1)⌈d/2⌉+
(k + 1)⌊d/2⌋−1 versus adversarial worst-case (k + 1)d, and strict quadratic separation
2bm −1 < b2m. The Lean development is corroborated by a 5,759-node AST-audited pure-
integer Python certifier (verifying 25 critical/worst (b, d) regimes up to 15,625 →249 leaves,
200 stress trees, and unambiguous early-win-terminating Tic-Tac-Toe from 255,168 →7,330
terminal games) and a 6/6 passing adversarial red-team harness.
Subjects: Computer and information sciences; Programming languages; Artificial intelligence.
Companion repository (MIT, tagged v1.0.0):
https://github.com/lluiseriksson/alphabeta-monadic-continuations-certificate
s-v2
1
Introduction, Resolution of v1 Defects, and Epistemic Scope
Alpha-beta pruning, analyzed mathematically by Knuth and Moore [1] and recently recast in
higher-order monadic continuation-passing style (CPS) by Escardó and Oliva [3], eliminates
1
AIRR.SCIENCE  ·  ARR-2026-79CS7K6ZE58JYRQ7 v2  [Computer and inform...]  4 Dec 2026


--- Page 2 ---
provably irrelevant subtrees of alternating two-player game trees while preserving both exact
minimax payoffs and optimal strategies. Mechanizing alpha-beta pruning cleanly in a proof
assistant such as Lean 4 [4] requires careful alignment of four ingredients: (i) structural non-
emptiness of internal nodes, (ii) a genuine semantic equivalence linking higher-order escape
continuations (callCC) to first-order window cutoffs, (iii) ply-by-ply subgame optimality of
extracted move paths (not merely leaf-value equality), and (iv) kernel-verified leaf-evaluation
complexity bounds.
1.1
Complete Resolution of v1 Screening Objections
Version 1 of ARR-2026-79CS7K6ZE58JYRQ7 was a 3-page summary that failed calibrated dual-
model review due to six specific technical and presentation defects. Table 1 records each v1
defect and its exact v2 resolution.
Table 1: Resolution ledger for every v1 defect in ARR-2026-79CS7K6ZE58JYRQ7.
v1 Defect
Failure Mode Identified in Screening
Exact v2 Resolution (Lean 4 + Verifier)
1. Empty internal nodes
maxNode [] / minNode [] allowed; fall-
back outcomes broke leaf validity.
Type-safe GameTree with mandatory head
child (maxNode c cs, minNode c cs); empty
internal nodes unrepresentable.
2.
Decoupled Reader/Cont
monad
Monad laws verified in isolation; no Lean
theorem linked CPS to first-order outAB.
Genuine
ReaderCont + callCC
evalu-
ator
abCPS
with
parametric
theorem
abCPS_eq_abVal (∀r, k).
3. Weak Corollary 2 optimal-
ity
Leaf
membership
+
value
equality
accepted
suboptimal
path
[0,0]
on
max(min(5, 1), 5).
Recursive ply-by-ply IsOptimalPlay over
child indices + abPlay_sound_and_optimal
+ formal Thm. 5.2 refuting v1’s criterion.
4. Uncertified leaf counts
Lean did not certify 18 leaves on the 36-
leaf Wikipedia tree or asymptotic prun-
ing bounds.
Instrumented
abCount
+
kernel-certified
wikiTree (36 →18 leaves) + exact Knuth–
Moore Thms. 6.3–6.5.
5. Tic-Tac-Toe early-win am-
biguity
Exhaustive (9 −ply)! counts conflicted
with
early-win
termination
on
ply-5
[0,4,1,2,6].
Unambiguous early-win termination speci-
fied and verified: 255,168 →7,330 at ply 0;
21 →7 at ply 5 [0,4,1,2,6].
6.
Non-self-contained 3-page
PDF
Omitted definitions, theorem signatures,
proofs,
and
executable
code
trans-
parency.
Full self-contained 8-page manuscript with
all formal definitions, theorem statements,
proofs, figure, and axiom ledger.
1.2
Epistemic Scope Boundary
To maintain strict epistemic transparency, we separate what is machine-checked in Lean 4 from
what is externally corroborated or outside scope:
1. Machine-checked in Lean 4.36.0 (AlphaBetaContV2.lean, 20 audited theorems:
14 constructive / 6 classical): non-empty GameTree minimax bounds, negamax du-
ality, child-swap invariance, full Knuth–Moore 3-case fail-soft and fail-hard soundness,
aspiration-window re-search soundness, Cont/ReaderCont monad and callCC abort laws,
exact parametric CPS-to-direct equivalence abCPS_eq_abVal, ply-by-ply IsOptimalPlay
extraction abPlay_sound_and_optimal, formal refutation of v1’s weak Corollary 2 on
max(min(5, 1), 5), universal leaf-count bounds 1 ≤abCount ≤leafCount, the complete 36-
leaf Wikipedia tree kernel certificate (36 →18 leaves, value 6, optimal path [1,0,0,0]),
Knuth–Moore’s exact best-case critical-tree formula (k + 1)⌈d/2⌉+ (k + 1)⌊d/2⌋−1 and
adversarial worst-case formula (k + 1)d for all k, d ∈N, and strict quadratic separation
2bm −1 < b2m.
2. Corroborated by AST-audited pure-integer Python (verify_alphabeta_v2.py,
5,759 AST nodes): concrete replay of the Wikipedia tree across 17 windows, 25 uniform
(b, d) critical/worst trees up to 56 = 15,625 leaves, 200 deterministic stress trees, and full
early-win-terminating Tic-Tac-Toe (ply 0 through ply 5). Tic-Tac-Toe itself is verified in
2


--- Page 3 ---
pure-integer Python rather than compiled as a 255,168-leaf Lean kernel term, and there
is no machine-checked extraction compiler from Lean to Python.
3. Outside scope: probabilistic average-case branching-factor analyses on random game
trees (Pearl [2]), transfinite/coinductive game trees, and practical heuristic enhancements
such as transposition tables, killer moves, or null-move pruning.
2
Pillar 1: Type-Safe Non-Empty Game Trees and Minimax
Duality
Definition 2.1 (Type-Safe Non-Empty Game Tree). Let GameTree be the inductive type gen-
erated by:
leaf(v : Z),
maxNode(c : GameTree, cs : List GameTree),
minNode(c : GameTree, cs : List GameTree).
Every internal node stores a mandatory first child c alongside tail siblings cs, ruling out empty
internal nodes at the type level.
Exact evaluation minimax : GameTree →Z, total leaf count leafCount : GameTree →N,
extremal leaf payoffs minLeaf, maxLeaf : GameTree →Z, and the negamax dual dualTree :
GameTree →GameTree (negating every leaf and exchanging maxNode ↔minNode) are defined
by mutually structural recursion over GameTree and List GameTree.
Theorem 2.1 (Leaf Positivity, Extremal Bounds, Negamax Duality, and Child-Swap Invari-
ance). Lean 4: leafCount_pos, minimax_bounds, minimax_neg_duality, minimax_swap_first_two.
For every t : GameTree and children c1, c2 : GameTree, cs : List GameTree:
1. 1 ≤leafCount(t);
2. minLeaf(t) ≤minimax(t) ≤maxLeaf(t);
3. minimax(dualTree(t)) = −minimax(t);
4. minimax(maxNode c1 (c2 :: cs)) = minimax(maxNode c2 (c1 :: cs)) and identically for
minNode.
Proof sketch. Item (1) follows by structural case analysis on t (leaves contribute 1, internal nodes
inherit 1 ≤leafCount(c)). Item (2) is established by mutual structural induction on GameTree
and List GameTree, preserving lo ≤a ≤hi across both max and min tail accumulators. Item (3)
uses the identities −max(a, b) = min(−a, −b) and −min(a, b) = max(−a, −b) inside mutual
induction. Item (4) follows immediately from commutativity of max and min on the first two
children.
3
Pillar 2: Knuth–Moore Fail-Soft, Fail-Hard, and Aspiration
Soundness
Define fail-soft alpha-beta abVal(α, β, t) by mutual recursion:
abVal(α, β, leaf v) = v; at
maxNode c cs, evaluate v0 = abVal(α, β, c) and iterate abMaxList(α, β, v0, cs) which imme-
diately returns best on β ≤best (β-cutoff) and otherwise evaluates the next child under nar-
rowed window (max(α, best), β) and updates best ←max(best, v). At minNode c cs, abMinList
symmetrically performs an immediate α-cutoff on best ≤α and narrows the upper bound to
min(β, best).
3


--- Page 4 ---
Definition 3.1 (Knuth–Moore Fail-Soft Relation). For α, β, v, m ∈Z, define
FailSoftRel(α, β, v, m) ≡(v ≤α ⇒m ≤v) ∧(α < v < β ⇒v = m) ∧(β ≤v ⇒v ≤m).
Theorem 3.1 (Knuth–Moore (1975) Fail-Soft Soundness and Fail-Hard Clamping). Lean 4:
knuth_moore_fail_soft_soundness, knuth_moore_fail_hard_clamp, abVal_full_window_exact.
For every t : GameTree and window α < β:
1. FailSoftRel(α, β, abVal(α, β, t), minimax(t));
2. clamp(α, β, abVal(α, β, t))
=
clamp(α, β, minimax(t)),
where
clamp(α, β, x)
=
max(α, min(β, x));
3. whenever α < minLeaf(t) and maxLeaf(t) < β, abVal(α, β, t) = minimax(t).
Proof sketch. We prove (1) by mutual structural induction on t and sibling tails cs, main-
taining FailSoftRel(α, β, best, M) where M is the exact prefix minimax.
At a MAX sib-
ling step c :: cs:
if β
≤best, the loop terminates immediately and best ≤M
≤
minimaxMaxList(max(M, minimax c), cs), validating the fail-high clause without touching c ::
cs.
If best < β, then α′ = max(α, best) < β, so the induction hypothesis applies to c on
(α′, β) yielding v = abVal(α′, β, c) with FailSoftRel(α′, β, v, m). Case analysis on max(best, v)
vs. α, β preserves all three fail-soft clauses for (max(best, v), max(M, m)): if max(best, v) ≤α,
both M ≤best and m ≤v; if α < max(best, v) < β, either v ≤best (so M = best and
v ≤α′ ⇒m ≤v ≤M) or best < v (so α′ < v < β ⇒v = m and M ≤best < m); if
β ≤max(best, v), then β ≤v ≤m ≤max(M, m). MIN nodes are exact order-duals. Items (2)
and (3) follow directly by case-splitting on abVal(α, β, t) relative to α and β together with
Theorem 2.1(2).
Theorem 3.2 (Aspiration-Window Re-Search Soundness). Lean 4: aspiration_search_exact.
Given enclosing bounds lo < minLeaf(t), maxLeaf(t) < hi, any guess g ∈Z, and radius ∆> 0,
let v = abVal(g −∆, g + ∆, t). Setting
aspirationSearch(t, lo, hi, g, ∆) =





abVal(lo, v + 1, t)
if v ≤g −∆,
abVal(v −1, hi, t)
if g + ∆≤v,
v
otherwise,
satisfies aspirationSearch(t, lo, hi, g, ∆) = minimax(t).
Proof sketch. By Theorem 3.1(1), fail-low (v ≤g −∆) implies minimax(t) ≤v < v + 1, so
(lo, v + 1) strictly encloses minimax(t); fail-high (g + ∆≤v) implies v −1 < v ≤minimax(t),
so (v −1, hi) strictly encloses minimax(t); otherwise g −∆< v < g + ∆already gives v =
minimax(t).
4
Pillar 3:
Genuine ReaderCont + callCC Monadic Continua-
tions
To resolve v1’s decoupling between monad laws and first-order pruning, we define the continua-
tion monad Cont r α := (α →r) →r and reader-over-continuation monad ReaderCont ρ r α :=
ρ →Cont r α with standard pure, bind, ask, localEnv, and escape continuation combinator
ReaderCont.callCC(f) := λenv k. f (λa _ _. k a) env k.
We then implement abCPS : GameTree →ReaderCont (Z × Z) r Z directly in this monad:
each maxNode/minNode enters ReaderCont.callCC, evaluates the head child, and folds over
tail siblings via abMaxCPS/abMinCPS, invoking the escape continuation exit best immediately
whenever β ≤best (or best ≤α) and narrowing the environment via ReaderCont.localEnv
otherwise.
4


--- Page 5 ---
Theorem 4.1 (Monad Laws, callCC Abort Law, and Exact Parametric CPS Equiv-
alence). Lean
4:
cont_and_readerCont_monad_laws,
callCC_abort_law,
abCPS_eq_abVal,
abCPS_soundness_and_full_window.
1. Both Cont and ReaderCont satisfy left identity, right identity, and associativity defini-
tionally (rfl).
2. For
every
x
:
α
and
continuation
f
:
β
→
ReaderCont
ρ
r
α,
ReaderCont.callCC(λexit. bind (exit x) f) = ReaderCont.pure x.
3. For every answer type r : Type, game tree t : GameTree, window (α, β) ∈Z2, and
continuation k : Z →r:
abCPS t (α, β) k = k(abVal α β t).
4. Consequently, for α < β, FailSoftRel(α, β, abCPS t (α, β) id, minimax(t)), and on every
strictly enclosing window abCPS t (α, β) id = minimax(t).
Proof sketch. Items
(1)–(2)
hold
by
definitional
β-reduction.
Item
(3)
proceeds
by
mutual
structural
induction
on
t
and
sibling
lists
cs,
proving
simultaneously
that
abMaxCPS(λa _ _. k a) best cs (α, β) k = k(abMaxList α β best cs) and its MIN dual:
when a cutoff triggers, exit best evaluates directly to k(best), matching the early return of
abMaxList/abMinList; otherwise the inductive hypothesis on the narrowed environment com-
poses with the inductive hypothesis on the remaining tail. Item (4) substitutes Theorem 4.1(3)
with k = id into Theorem 3.1.
5
Pillar 4: Ply-by-Ply Subgame Optimality and v1 Counterex-
ample
Let childAt(c, cs, 0) = some c and childAt(c, cs, i + 1) = cs[i]?, and let followPath(t, p) traverse
child indices p ∈List N to return the reached leaf payoff (or none if out of bounds or wrong
depth).
Definition 5.1 (Ply-by-Ply Subgame Optimality). Define IsOptimalPlay : GameTree →
List N →Prop recursively by:
• IsOptimalPlay(leaf v, p) ≡(p = []);
• IsOptimalPlay(maxNode c cs, []) ≡False (and identically for minNode);
• IsOptimalPlay(maxNode
c
cs, i
::
rest)
≡
(∃ch,
childAt(c, cs, i)
=
some
ch ∧
minimax(ch) = minimax(maxNode c cs) ∧IsOptimalPlay(ch, rest)), and identically for
minNode.
We augment alpha-beta to abPlay(α, β, t) ∈Z× List N, tracking the move index i and prin-
cipal variation p of the strictly improving child (replacing bestPath only on strict improvement
best < v at MAX or v < best at MIN, ensuring that ties never overwrite a valid optimal witness
with a fail-bound).
Theorem
5.1
(Soundness
of
Ply-by-Ply
Optimal-Play
Extraction).
Lean
4:
isOptimalPlay_implies_followPath, abPlay_sound_and_optimal.
1. For every t and p, IsOptimalPlay(t, p) ⇒followPath(t, p) = some(minimax(t)).
5


--- Page 6 ---
2. For every t and α < β, (abPlay(α, β, t)).1 = abVal(α, β, t); moreover, whenever α <
abVal(α, β, t) < β (in particular on any strictly enclosing window), the extracted path p =
(abPlay(α, β, t)).2 satisfies IsOptimalPlay(t, p) and followPath(t, p) = some(minimax(t)).
Proof sketch. Item (1) is an induction on p generalizing t. For (2), first-projection agreement
(abPlay(α, β, t)).1 = abVal(α, β, t) is proved by mutual induction. Optimality of the extracted
path is then established by mutual induction on t and sibling tails cs with an offset index
invariant ValidChildWitness(c0, cs0, val, p): whenever α < best < β at the end of a sibling
loop, either no later child strictly improved best (so the existing witness still achieves best =
minimax) or some child c at index idx strictly improved best < v < β; in the latter case
max(α, best) < v < β, so the inductive hypothesis on c yields both v = minimax(c) and
IsOptimalPlay(c, pc), refreshing the witness to idx :: pc.
Theorem
5.2
(Formal
Refutation
of
v1’s
Weak
Corollary
2
Criterion). Lean
4:
v1_weak_cor2_counterexample.
On Tcex := maxNode (minNode (leaf 5) [leaf 1]) [leaf 5]:
minimax(Tcex) = 5,
followPath(Tcex, [0, 0]) = some(5),
¬ IsOptimalPlay(Tcex, [0, 0]),
whereas abPlay(−10, 10, Tcex) = (5, [1]) satisfies IsOptimalPlay(Tcex, [1]).
Proof. Child 0 has minimax(minNode (leaf 5) [leaf 1]) = 1̸ = 5, so [0, 0] fails the root
optimality clause of IsOptimalPlay despite reaching a leaf with payoff 5; child 1 is leaf 5 with
minimax = 5, which abPlay selects and verifies directly.
6
Pillar 5: Leaf-Count Instrumentation, Wikipedia Kernel Cer-
tificate, and Knuth–Moore Critical-Tree Complexity
Define abCount(α, β, t) ∈Z×N by instrumenting abVal to count 1 at each visited leaf and sum
counts across unpruned children only.
Theorem
6.1
(Instrumentation
Faithfulness
and
Universal
Leaf
Bound). Lean
4:
abCount_val_and_bounds.
For every t : GameTree and (α, β) ∈Z2:
(abCount(α, β, t)).1 = abVal(α, β, t)
and
1 ≤(abCount(α, β, t)).2 ≤leafCount(t).
Theorem
6.2
(Kernel-Certified
36-Leaf
Wikipedia
Tree
Certificate).
Lean
4:
wikipedia_36_leaf_kernel_certificate.
For the canonical 36-leaf Wikipedia alpha-beta game tree wikiTree [3]:
leafCount(wikiTree) = 36,
minimax(wikiTree) = 6,
abCount(−1000, 1000, wikiTree) = (6, 18),
abCPS(wikiTree, (−1000, 1000), id) = 6,
abPlay(−1000, 1000, wikiTree) = (6, [1, 0, 0, 0]),
IsOptimalPlay(wikiTree, [1, 0, 0, 0]).
Next, for arbitrary branching factor b = k + 1 ≥1 (k ∈N) and depth d ∈N, define
the mutually recursive Knuth–Moore critical game tree family pvTree k d (Type-1 PV node
with first child PV and k CUT siblings), cutTree k d (Type-2 CUT node whose first child is
ALL and immediately triggers cutoff), and allTree k d (Type-3 ALL node whose k + 1 CUT
children all fail to improve the bound), as well as the adversarially ordered disjoint-interval tree
worstTree k d isMax lo whose child subtrees occupy strictly ascending blocks at MAX nodes
and strictly descending blocks at MIN nodes inside [lo, lo + (k + 1)d).
6


--- Page 7 ---
Theorem 6.3 (Knuth–Moore (1975) Exact Best-Case Critical-Tree Complexity). Lean 4:
knuth_moore_critical_tree_exact_complexity.
For every k, d ∈N (branching factor b = k + 1) and every window α < 0 < β:
leafCount(pvTree k d true) = (k + 1)d,
minimax(pvTree k d true) = 0,
abCount(α, β, pvTree k d true) =
(
0, (k + 1)⌊(d+1)/2⌋+ (k + 1)⌊d/2⌋−1
)
.
Proof sketch. By simultaneous induction on d ∈N, we prove that under the exact active-bound
invariants (α < 0 < β for PV; α < 0 ≤β ≤1 for MAX-CUT/MIN-ALL; −1 ≤α ≤0 < β for
MIN-CUT/MAX-ALL), the evaluated leaf counts satisfy ALL(d) = b⌊(d+1)/2⌋, CUT(d) = b⌊d/2⌋,
and PV(d) = b⌊(d+1)/2⌋+b⌊d/2⌋−1. At depth d+1: a CUT node evaluates only its first ALL child
before hitting β ≤1 or −1 ≤α, giving CUT(d+1) = ALL(d); an ALL node evaluates all b CUT
children without improving the bound, giving ALL(d + 1) = b · CUT(d) = b⌊d/2⌋+1 = b⌊(d+2)/2⌋;
and a PV node evaluates its first PV child to value 0 (tightening α ←0 or β ←0) followed by
k = b −1 CUT siblings, yielding PV(d) + (b −1)CUT(d) = b⌊(d+1)/2⌋+ b⌊(d+2)/2⌋−1.
Theorem
6.4
(Adversarial
Worst-Case
Optimality
Witness).
Lean
4:
worst_case_adversarial_tree_exact_complexity.
For every k, d ∈N, isMax ∈Bool, and enclosing window α < lo and lo + (k + 1)d ≤β:
leafCount(worstTree k d isMax lo) = (k + 1)d,
(abCount(α, β, worstTree k d isMax lo)).2 = (k + 1)d.
Theorem 6.5 (Strict Quadratic Best-vs-Worst Separation at Even Depth 2m). Lean 4:
quadratic_best_vs_worst_separation.
For every k ≥1 (b = k + 1 ≥2) and m ≥1:
(abCount(−10, 10, pvTree k (2m) true)).2 = 2bm −1 < b2m
= (abCount(−10, b2m+10, worstTree k (2m) true 0)).2.
Proof. Immediate from Theorems 6.3 and 6.4 using bm ≥2 ⇒2bm−1 < 2bm ≤(bm)2 = b2m.
7
Formal Axiom Ledger, Zero-Float Verification, and Tic-Tac-
Toe Benchmarks
AlphaBetaContV2.lean (1,628 lines) compiles under Lean 4.36.0 with -DwarningAsError=true
with zero errors, zero warnings, zero sorry, zero native_decide, zero partial, and zero Math-
lib imports. Running AuditAxioms.lean confirms that 14 of the 20 primary theorems are
strictly constructive (⊆{propext, Quot.sound}, including 2 axiom-free definitional theorems
and 2 depending solely on propext), while 6 theorems add only standard Classical.choice
(propagating from well-founded mutual recursion in minimax_bounds and abPlay_opt_tree),
with zero custom axioms. Table 2 records the exact audited footprint.
Zero-Float Pure-Integer Verification and Unambiguous Early-Win Tic-Tac-Toe.
The companion certifier scripts/verify_alphabeta_v2.py passes its own strict AST zero-
float audit (5,759 AST nodes, 0 violations, SHA-256 22aa2fdb9d453603...), banning all
float/complex constants, true division /, float casts, and float modules. It independently cor-
roborates: (a) wikiTree across 17 windows and 33 aspiration-search configurations plus Tcex;
(b) 25 uniform (b, d) critical and worst-case trees up to b = 5, d = 6 (15,625 →249 leaves,
62.75× exact pruning reduction, integer quotient 62 rem 187); (c) 200 deterministic LCG stress
trees (8,167 →4,726 leaves) verifying all theorems simultaneously; and (d) unambiguous
7


--- Page 8 ---
Table 2: Complete 20-theorem Lean 4.36.0 axiom audit (AuditAxioms.lean: 14 constructive,
6 classical, 0 custom axioms).
Pillar
Audited Primary Theorems in AlphaBetaContV2
Count
Axiom Footprint
1
leafCount_pos, minimax_neg_duality, minimax_swap_first_two
3
{propext, Quot.sound}
1
minimax_bounds
1
+Classical.choice
2
knuth_moore_fail_soft_soundness, knuth_moore_fail_hard_clamp
2
{propext, Quot.sound}
2
abVal_full_window_exact, aspiration_search_exact
2
+Classical.choice
3
cont_and_readerCont_monad_laws, callCC_abort_law
2
∅(axiom-free)
3
abCPS_eq_abVal
1
{propext}
3
abCPS_soundness_and_full_window
1
+Classical.choice
4
isOptimalPlay_implies_followPath
1
{propext}
4
v1_weak_cor2_counterexample
1
{propext, Quot.sound}
4
abPlay_sound_and_optimal
1
+Classical.choice
5
abCount_val_and_bounds, quadratic_best_vs_worst_separation,
4
{propext, Quot.sound}
knuth_moore_critical_tree_exact_complexity,
worst_case_adversarial_tree_exact_complexity
5
wikipedia_36_leaf_kernel_certificate
1
+Classical.choice
Total
All 20 primary theorems audited name-by-name in tests/test_redteam.py
20
14 constr. / 6 class.
early-win-terminating Tic-Tac-Toe, where any completed 3-in-a-row line terminates the
game immediately with payoff +1 (X) or −1 (O) and full 9-ply boards without a line score
0. Tables 3–4 and Figure 1 report exact certified counts. Notice in Table 4 that the empty
board expands to the textbook 255,168 terminal games (7,330 leaves under alpha-beta, 34.81×
speedup, draw value 0), and ply-5 [0,4,1,2,6] evaluates 21 →7 leaves (3.00× speedup),
directly resolving v1’s early-win ambiguity.
1
2
3
4
5
6
Uniform tree depth d (certified by exact integer replay & Thms. 6.3–6.5)
101
102
103
104
Evaluated leaves (log scale)
b=5, d=6:
15,625 vs 249
(62.8x pruning)
(a) Knuth–Moore Critical Best vs. Adversarial Worst Case
b = 2: worst bd
b = 2: best b⌈d/2⌉+ b⌊d/2⌋−1
b = 3: worst bd
b = 3: best b⌈d/2⌉+ b⌊d/2⌋−1
b = 5: worst bd
b = 5: best b⌈d/2⌉+ b⌊d/2⌋−1
Wiki 36
(Lean)
TTT p5
[0,4,1,2,6]
TTT p4
TTT p3
TTT p2
TTT p1
TTT p0
(255k)
KM 5,6
(15.6k)
0
10
20
30
40
50
60
70
Leaf-evaluation reduction ratio (Minimax / Alpha-Beta)
2.0x
3.0x
3.6x
14.7x
10.4x
26.6x
34.8x
62.8x
(b) Exact Pruning Speedup: Wiki, Early-Win TTT, & Critical Tree
Figure 1: (a) Exact evaluated leaf counts for Knuth–Moore best-ordered critical trees vs. ad-
versarially ordered worst-case trees across b ∈{2, 3, 5} and d = 1, . . . , 6 (Theorems 6.3–6.5).
(b) Exact leaf-evaluation reduction ratios across the kernel-certified Wikipedia tree (36 →18),
early-win Tic-Tac-Toe (ply 5 through ply 0), and critical tree b = 5, d = 6 (15,625 →249).
Adversarial Red-Team Suite.
All 6 adversarial test suites in tests/test_redteam.py
pass:
(1) AST tamper injection of floats, divisions, and float imports; (2) rejection of
empty internal nodes; (3) rejection of v1’s spurious path [0,0] on Tcex and six forged paths
on wikiTree; (4) rejection of degenerate/inverted windows and forged fail-soft values plus
non-trivial CPS continuation mapping k(x) = 3x + 7; (5) immediate early-win termina-
tion and rejection of suboptimal Tic-Tac-Toe moves; and (6) live Lean 4.36.0 compilation
(-DwarningAsError=true), comment-stripped ban check, exact 20-theorem name-by-name ax-
iom verification (14 constructive / 6 classical, 0 custom axioms), and exact bit-for-bit equality
8


--- Page 9 ---
Table 3: Selected certified Knuth–Moore best-case vs. adversarial worst-case counts (25 total
(b, d) pairs verified).
b
d
Total bd
Best b⌈d/2⌉+ b⌊d/2⌋−1
Worst bd
CPS abCPS
Integer ratio ⌊tot/best⌋
Remainder
2
4
16
7
16
0
2
2
2
6
64
15
64
0
4
4
3
4
81
17
81
0
4
13
3
6
729
53
729
0
13
40
4
4
256
31
256
0
8
8
4
5
1,024
79
1,024
0
12
76
5
4
625
49
625
0
12
37
5
6
15,625
249
15,625
0
62
187
Table 4: Certified unambiguous early-win-terminating Tic-Tac-Toe benchmarks (ply 0–5; ply-
by-ply optimal PV verified).
Position
Ply
Val
Terminal
AB leaves
Speedup
Optimal PV
Empty []
0
0
255,168
7,330
3,481 (34.81×)
[0,4,1,2,6,3,5,7,8]
Center [4]
1
0
25,872
973
2,658 (26.58×)
[0,1,7,3,5,2,6,8]
Corner [0,4]
2
0
3,468
333
1,041 (10.41×)
[1,2,6,3,5,7,8]
[0,4,1]
3
0
457
31
1,474 (14.74×)
[2,6,3,5,7,8]
[0,4,1,2]
4
0
94
26
361 (3.61×)
[6,3,5,7,8]
[0,4,1,2,6] (v1)
5
0
21
7
300 (3.00×)
[3,5,7,8]
with verification_report.json.
AI Assistance Disclosure.
Authored by Lluis Eriksson with AI-assisted Lean 4 proof engi-
neering, pure-integer verification scripting, and manuscript preparation (Google Antigravity).
All theorems are machine-checked independently by the Lean 4.36.0 kernel without external
axioms or Mathlib dependencies.
References
[1] D. E. Knuth and R. W. Moore, An analysis of alpha-beta pruning, Artificial Intelligence
6(4) (1975), 293–326.
[2] J. Pearl, The solution for the branching factor of the alpha-beta pruning algorithm and its
optimality, Communications of the ACM 25(8) (1982), 559–564.
[3] M.
H.
Escardó
and
P.
Oliva,
Alpha-beta
pruning
via
monadic
continuations,
arXiv:2611.32320 (2026).
[4] L. de Moura and S. Ullrich, The Lean 4 theorem prover and programming language, in
CADE-28, LNCS 12699, Springer (2021), 625–635.
9

