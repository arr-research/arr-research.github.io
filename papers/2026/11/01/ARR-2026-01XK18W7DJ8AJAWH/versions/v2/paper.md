# End-to-End Lean 4 Mechanization of Optimal CNOT Circuit Synthesis Hardness: From Graph Clique Dominance and Boyar-Matthews-Peralta Gate Elimination to Free-SWAP and Clean-Ancilla Lower Bounds

Canonical source of truth: `paper.pdf` (`ARR-2026-01XK18W7DJ8AJAWH` v2).

--- Page 1 ---
End-to-End Lean 4 Mechanization of Optimal CNOT
Circuit Synthesis Hardness: From Graph Clique
Dominance and Boyar–Matthews–Peralta Gate
Elimination to Free-SWAP and Clean-Ancilla Lower
Bounds
Major Revision (v2) of ARR-2026-01XK18W7DJ8AJAWH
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
mechaniza-
tion
(CnotHardnessV2.lean,
5,095
lines,
zero
Mathlib
imports,
compiled
with
-DwarningAsError=true, zero sorry, zero native_decide, and zero custom axioms) of the
full mathematical reduction establishing the NP-hardness of optimal linear-reversible CNOT
circuit synthesis over F2 (Pavlogiannis, 2026, building on Boyar, Matthews, and Peralta,
2013), simultaneously for pure CNOT circuits and for extended circuits equipped with arbi-
trarily many zero-cost SWAP gates and clean |0⟩ancilla qubits. This major revision (v2) com-
pletely replaces the elementary scalar fragments of v1 with genuine mathematical objects and
complete proofs across ﬁve pillars: (1) ﬁnite simple graphs SimpleGraph n, exact clique dom-
inance τ(G(H)) = 2τ(H)+2n (always even), and an explicit alternating Hamiltonian path of
length 2|CH|+2n inside every lifted cover; (2) Fd
2 reversible CNOT semantics, universal invo-
lutivity B2
G = In+1+m, zero-cost SWAP elimination via wire relabeling, and constructive free-
SWAP plus clean-ancilla translation into straight-line XOR circuits (DXOR ≤DSWAP,anc
CNOT
);
(3) sound single-gate deletion, descending multi-gate deletion, input substitution, and the
universal BG →FG XOR lift (DXOR(BG) ≥m + DXOR(FG)); (4) the full Case-(a) vertex-
deletion and Case-(b) vertex-merging Boyar–Matthews–Peralta gate-elimination induction
plus matching constructive upper bound establishing DXOR(FG) = |E(G)|+τ(G); and (5) an
executable Hamiltonian-path CNOT synthesizer synthBG proved wire-by-wire equal to BG
in exactly 2m + |P| + 1 gates, the matching lower bound DSWAP,anc
CNOT
(BG) ≥2m + τ(G),
and the end-to-end parity-rounding decision equivalence.
Twenty audited primary theo-
rems are veriﬁed by AuditAxioms.lean (6 strictly in {propext, Quot.sound}; 14 adding
only Classical.choice), paired with an AST-audited zero-ﬂoat Python certiﬁer (6,460 AST
nodes, 0 violations) veriﬁed up to GL(176, 2) (327 exact CNOT gates on G(C5)) and a 6/6
passing adversarial red-team suite.
Subjects: Computer and information sciences; Mathematics.
Companion repository (MIT, tagged v1.0.0):
https://github.com/lluiseriksson/optimal-cnot-hardness-certificates-v2
1
Introduction, Resolution of v1 Defects, and Epistemic Scope
Optimal synthesis of linear-reversible circuits over F2—ﬁnding a minimum-size sequence of
CNOT gates realizing a given invertible matrix A ∈GL(d, 2)—is a foundational problem
1
AIRR.SCIENCE  ·  ARR-2026-01XK18W7DJ8AJAWH v2  [Computer and inform...]  4 Dec 2026


--- Page 2 ---
in quantum circuit compilation, fault-tolerant Cliﬀord optimization, and reversible comput-
ing.
For irreversible straight-line XOR circuits realizing a linear map F : Fk
2 →Fm
2 , Boyar,
Matthews, and Peralta [1] proved that minimizing the number of 2-input XOR gates, denoted
DXOR(F), is NP-hard by linking the edge-form linear map FG(z, x0, . . . , xn−1)e = z ⊕xu ⊕xv
(e = {u, v} ∈E(G)) of a simple graph G to its minimum vertex cover number τ(G) via the exact
identity DXOR(FG) = |E(G)| + τ(G). Recently, Pavlogiannis [2] resolved the reversible CNOT
complexity problem by embedding FG into the involutive reversible oracle BG ∈GL(n+1+m, 2),
constructing a clique-join reduction H 7→G(H) whose minimum vertex cover has guaranteed
even cardinality τ(G(H)) = 2τ(H) + 2n and induces a Hamiltonian path, synthesizing BG in
2m + τ(G) + 1 pure CNOT gates, proving the universal lower bound 2m + τ(G) even under
arbitrary free SWAP gates and clean |0⟩ancillas, and closing the 1-gate gap between 2m + τ(G)
and 2m + τ(G) + 1 via parity rounding K′ = 2⌊K/2⌋.
1.1
Complete Resolution of v1 Structural Defects
The previous version (v1) of ARR-2026-01XK18W7DJ8AJAWH was rightly rejected by independent
screening because its Lean artifact contained only 18 elementary 1-bit Bool/Nat identities with
no formal graphs, vertex covers, Fd
2 linear maps, circuits, gate elimination, or reduction theorems,
alongside internal notation bugs (an undeﬁned symbol t in Lemma 2, unbound variables in a
summary table, and conﬂation of DXOR(BG) with DCNOT(BG)). Table 1 documents how every
v1 criticism is completely resolved in v2.
Table 1: Exact defect-by-defect resolution from v1 to v2 of ARR-2026-01XK18W7DJ8AJAWH.
v1 Defect
Root Cause in v1
Complete Resolution in v2
Toy scalar Lean
theorems
Only 18 Bool/Nat scalar lemmas;
0 graphs, 0 matrices, 0 circuits
5,095-line standalone Lean 4.36.0 kernel
(CnotHardnessV2.lean), 20 audited
end-to-end theorems
Undeﬁned t in Lemma 2
Hamiltonian path
Prose referenced t without
binding t = 2|CH|
Explicit constructive hamPathLemma2
interleaving s1 ∥s2 (t = 2|CH|) with K2n
(Thm. 2.2)
No Fd
2 circuits or
zero-cost SWAP
elimination
Only 1-bit Bool parity toggles
Full State d, CNOTGate d, ExtGate d,
WirePerm d, elimSwaps, and clean-ancilla
XOR translation (Thms. 3.1–3.2)
Missing BG →FG lift
and Lemma 3 gate
elimination
Unformalized claims; no
Case-(a)/(b) graph induction
Complete multi-gate deletion, BG →FG lift,
and full Case-(a)/(b)
Boyar–Matthews–Peralta induction
(Thms. 4.1–4.3)
Conﬂation of DXOR(BG)
and DCNOT(BG)
Mislabeled 2m + τ(G) vs.
[2m + τ(G), 2m + τ(G) + 1]
Exact separation: DXOR(FG) = m + τ(G),
DSWAP,anc
CNOT
(BG) ≥2m + τ(G),
DCNOT(BG) ≤2m + τ(G) + 1 (Thms. 5.1–5.3)
Unbound variables /
missing audit trail
Unchecked prose formulas
20-theorem AuditAxioms.lean ledger,
6,460-node zero-ﬂoat AST audit, GL(176, 2)
veriﬁer, 6/6 red-team tests
1.2
Explicit Epistemic Scope Boundary
To prevent any overstatement of scope, we state explicitly what is and is not mechanized inside
Lean 4:
1. 100% machine-checked in Lean 4.36.0 (CnotHardnessV2.lean, zero sorry, zero
custom axioms): Every ﬁnite graph deﬁnition, vertex-cover and minimum-vertex-cover
predicate, Lemma 2 graph G(H) and clique-dominance theorem τ(G(H)) = 2τ(H) + 2n,
explicit Hamiltonian path in G(H), exact Fd
2 semantics of CNOT, SWAP, clean-ancilla,
and straight-line XOR circuits, B2
G = I, zero-cost SWAP elimination, free-SWAP + clean-
ancilla to XOR translation, gate deletion and input substitution, universal BG →FG lift,
2


--- Page 3 ---
complete Case-(a)/(b) Boyar–Matthews–Peralta lower bound and constructive upper bound
DXOR(FG) = m + τ(G), executable Hamiltonian-path CNOT synthesis synthBG with exact
wire-by-wire correctness and gate count 2m + |P| + 1, universal free-SWAP/ancilla lower
bound 2m + τ(G), and the end-to-end decision equivalence (Theorem 5.3).
2. External classical complexity-theoretic premise (not formalized as a Turing-
machine model in Lean): The fact that Vertex Cover is NP-complete (Karp, 1972)
and that the explicit combinatorial maps H 7→G(H) (4n vertices, O(n2) edges) and
G 7→BG ∈GL(n + 1 + m, 2) are computable in deterministic polynomial time on a Tur-
ing machine are standard classical facts not encoded as a formal Turing-machine complexity
class inside Lean 4. Combining that classical premise with Theorem 5.3 yields NP-hardness
of optimal CNOT synthesis with or without free SWAPs and clean ancillas.
2
Pillar 1: Finite Simple Graphs, Vertex Covers, and Lemma 2
Clique Dominance
We model a ﬁnite undirected simple graph on vertex set V = Fin n = {0, . . . , n −1} as a
structure SimpleGraph n consisting of a Boolean adjacency predicate adj: Fin n →Fin n →Bool
that is symmetric (adj u v = adj v u) and loopless (adj u u = false). A subset S : Fin n →Bool
has cardinality |S| = cardFin S := P
u∈Fin n 1S(u)=true. It is a vertex cover (IsVertexCover)
if adj u v = true
=⇒
S(u) = true ∨S(v) = true, and a minimum vertex cover of size τ
(IsMinVertexCover H S τ) if S is a vertex cover with |S| = τ and every vertex cover T of
H satisﬁes τ ≤|T|. The edge list graphEdgeList G enumerates all ordered pairs (u, v) with
u < v and adj u v = true in lexicographic order without duplicates, with length |E(G)| =
graphEdgeCount G.
Deﬁnition 2.1 (Lemma 2 Graph Construction lemma2Graph). Given H = (Fin n, EH), deﬁne
G(H) on Fin(4n) partitioned into three blocks:
H1 = {0, . . . , n −1},
H2 = {n, . . . , 2n −1},
K2n = {2n, . . . , 4n −1}.
Two distinct vertices u, v ∈Fin(4n) are adjacent in G(H) if and only if:
1. u, v ∈H1 and adjH(u, v) = true;
2. u, v ∈H2 and adjH(u −n, v −n) = true;
3. u, v ∈K2n with u̸ = v (so K2n is a clique of size 2n); or
4. exactly one of u, v lies in H1 ∪H2 and the other lies in K2n (complete bipartite join between
H1 ∪H2 and K2n).
For any C : Fin n →Bool, its lifted cover bC = liftCover C : Fin(4n) →Bool takes value C(u)
on u ∈H1, C(u −n) on u ∈H2, and true on all u ∈K2n.
Theorem
2.1
(Universal
Cover
Bound
and
Lifted
Cover
Parity).
Lean
4:
min_vertex_cover_le_pred, lemma2_cover_lift_valid_and_even.
Let H be a SimpleGraph n.
1. If n ≥1, then S0(u) := (u̸ = 0) is a vertex cover of H with |S0| = n −1; consequently
τ(H) ≤n −1.
2. If C is any vertex cover of H, then bC = liftCover C is a vertex cover of G(H) of exact
even cardinality | bC| = 2|C| + 2n.
3


--- Page 4 ---
Proof. For (1), because H is loopless, any edge {u, v} has u̸ = v, so at most one endpoint equals
0; hence S0(u) ∨S0(v) = true, and |S0| = n −1. For (2), every edge inside H1 or H2 is covered
by the corresponding copy of C, while every edge incident to K2n (both intra-clique edges and
join edges to H1 ∪H2) is covered because bC includes all of K2n. Partitioning Fin(4n) into the
three disjoint blocks gives | bC| = |C| + |C| + 2n = 2|C| + 2n.
Theorem
2.2
(Clique
Dominance
and
Alternating
Hamiltonian
Path).
Lean
4:
lemma2_clique_dominance_exact_tau, lemma2_hamiltonian_path_in_cover.
Let H be a SimpleGraph n with n ≥1, and let C be a minimum vertex cover of H with
|C| = τ(H).
1. Exact clique dominance: bC = liftCover C is a minimum vertex cover of G(H) of exact
even cardinality τ(G(H)) = 2τ(H) + 2n.
2. Constructive Hamiltonian path: For any subset C : Fin n →Bool (not even requiring
C to be a cover), let s1 and s2 list the vertices of C in H1 and H2 respectively (so t :=
|s1 ∥s2| = 2|C| ≤2n), and let k2n = [2n, 2n + 1, . . . , 4n −1]. Then the interleaved sequence
P = hamPathLemma2 C := interleave (s1 ∥s2) k2n has no duplicate vertices, satisﬁes
|P| = 2|C| + 2n, visits precisely the vertices of bC (v ∈P ⇐⇒
bC(v) = true), and is a valid
simple graph path in G(H) (IsGraphPath).
Proof. For (1), by Theorem 2.1(2), bC is a valid cover of size 2τ(H) + 2n. Let T be any vertex
cover of G(H), and let TH1, TH2, TK be its restrictions to H1, H2, K2n.
Case 1 (K2n ⊆T):
Because T covers all intra-H1 and intra-H2 edges, TH1 and TH2 induce vertex covers of H, so
|TH1| ≥τ(H) and |TH2| ≥τ(H), while |TK| = 2n. Hence |T| ≥2τ(H) + 2n. Case 2 (some
w ∈K2n satisﬁes T(w) = false): Because w is adjacent to every other vertex in K2n and to
every vertex in H1 ∪H2, the vertex-cover condition forces T(u) = true for all u̸ = w, giving
|T| = 4n −1. By Theorem 2.1(1), τ(H) ≤n −1, so 2τ(H) + 2n ≤4n −2 < 4n −1 = |T|. Thus
bC is strictly optimal over Case 2 and optimal over Case 1.
For (2), s1∥s2 consists of t = 2|C| ≤2n distinct vertices in H1∪H2, while k2n consists of 2n dis-
tinct vertices in K2n, disjoint from H1 ∪H2. Interleaving a0, b0, a1, b1, . . . , at−1, bt−1, bt, . . . , b2n−1
preserves nodup and exact membership in bC, has length t+2n = 2|C|+2n, and every consecutive
pair is either in (H1 ∪H2)×K2n (or K2n ×(H1 ∪H2)), which is an edge by the complete bipartite
join, or in K2n × K2n with distinct endpoints, which is an edge by the K2n clique.
3
Pillar 2:
Fd
2 Linear-Reversible Circuits, Free SWAPs, and
Clean Ancillas
Let State d := Fin d →Bool denote the vector space Fd
2. A pure CNOT gate CNOTGate d is
a pair (c, t) ∈Fin d × Fin d with c̸ = t, acting on s ∈Fd
2 by updating wire t 7→s(t) ⊕s(c) and
leaving all other wires unchanged. An extended reversible gate ExtGate d is either cnot(c, t)
(c̸ = t, unit cost) or swap(u, v) (zero cost), where swap(u, v) exchanges wire values s(u) and s(v).
The CNOT cost of an extended circuit C is countCNOTs C, the number of cnot gates in C.
Given a graph G on n vertices with m
=
|E(G)| edges e0, . . . , em−1 where ek
=
(ak, bk),
the reversible oracle BG : Fn+1+m
2
→
Fn+1+m
2
(evalBG) acts on wire layout
(z, x0, . . . , xn−1, y0, . . . , ym−1) by preserving z and x0, . . . , xn−1 and mapping each edge wire yk
to
(BG(s))n+1+k = yk ⊕z ⊕xak ⊕xbk = yk ⊕FG(z, x)ek.
Theorem
3.1
(Circuit
Reversibility
and
Universal
Oracle
Involutivity).
Lean
4:
evalCNOTCircuit_reverse_inverse, evalBG_involutive.
1. For every pure CNOT circuit C on d wires and every state s ∈Fd
2, eval(Crev, eval(C, s)) = s.
4


--- Page 5 ---
2. For every n, edge list E of length m, and state s ∈Fn+1+m
2
, BG(BG(s)) = s. In particular,
BG ∈GL(n + 1 + m, 2) with B−1
G = BG.
Proof. For (1), a single CNOT(c, t) with c̸ = t leaves wire c unchanged, so applying it twice
replaces s(t) by (s(t)⊕s(c))⊕s(c) = s(t); structural induction on C yields eval(Crev, eval(C, s)) =
s. For (2), BG ﬁxes z and all xu, so the second application XORs the identical term z ⊕xak ⊕xbk
onto yk a second time, canceling identically.
Next, we formalize straight-line irreversible XOR circuits (XORCircuit d): a list of pairs
(r1, r2) ∈WireRef d × WireRef d, where a wire reference is either constant zero (0 ∈F2), an
input wire inp i (i ∈Fin d), or a previously computed gate gate k (k < j for gate index j;
captured by the well-formedness predicate C.wf). For a reversible circuit C on d + a wires where
the last a wires are clean |0⟩ancillas, let padZero d a s ∈Fd+a
2
equal s(i) for i < d and false for
d ≤i < d + a.
Theorem
3.2
(Zero-Cost SWAP Elimination and Clean-Ancilla Translation). Lean 4:
free_swap_zero_cost_elimination, free_swap_clean_ancilla_to_xor_circuit.
1. Zero-cost SWAP elimination: For every extended circuit C ∈List(ExtGate d), the exe-
cutable pass elimSwaps C produces a wire bijection π ∈Sd (WirePerm d) and a pure CNOT
circuit C′ such that |C′| = countCNOTs C and evalExt(C, s)(i) = evalCNOT(C′, s)(π(i)) for all
s ∈Fd
2 and i ∈Fin d.
2. Free-SWAP and clean-ancilla to XOR translation: For any d, a ∈N and any extended
circuit C ∈List(ExtGate (d+a)), the constructive translator translateExtAncillaToXOR d
a C produces a wire-reference map ω: Fin(d+a) →WireRef d and a well-formed straight-line
XOR circuit Cxor on d primary inputs such that every ω(i) is well-formed for Cxor,
evalXOR(Cxor, s, ω(i)) = evalExt(C, padZero d a s)(i)
(∀s ∈Fd
2, ∀i ∈Fin(d + a)),
and |Cxor| ≤countCNOTs C.
Proof. For (1), maintain a current wire permutation π initialized to idd.
On encountering
swap(u, v), compose π with transposition (u v) and emit no gates. On encountering cnot(c, t)
(c̸ = t), emit CNOT(π(c), π(t)) (distinct because π is bijective) and keep π unchanged. Induc-
tion over C maintains the wire-value invariant evalExt(C, s)(i) = evalCNOT(C′, s)(π(i)) with exact
length countCNOTs C.
For (2), maintain a symbolic wire map ω: Fin(d + a) →WireRef d initialized to ω(i) = inp i
for i < d and ω(i) = zero for d ≤i < d + a, together with an empty XOR circuit Cxor. Each
gate updates (ω, Cxor) as follows:
• swap(u, v): swap ω(u) and ω(v); emit 0 XOR gates.
• cnot(c, t): if ω(c) = zero, leave ω unchanged (0 gates); if ω(t) = zero, set ω(t) := ω(c) (0
gates); otherwise append one XOR gate (ω(t), ω(c)) at index k = |Cxor| and set ω(t) := gate k
(+1 gate).
Because every CNOT adds at most 1 XOR gate (and strictly 0 whenever control or target holds
zero) while every SWAP adds 0 gates, induction over C yields exact semantic preservation on
padZero d a s and |Cxor| ≤countCNOTs C.
4
Pillars 3–4: Circuit Reductions, the BG →FG Lift, and Boyar–
Matthews–Peralta Gate Elimination
To establish tight circuit lower bounds on BG, we ﬁrst formalize structural surgery on straight-
line XOR circuits: deleting redundant gates (individually and in batches) and substituting an
input wire with a constant or another input wire.
5


--- Page 6 ---
Theorem 4.1 (Soundness of Gate Deletion and Input Substitution). Lean 4: deleteGate_sound,
deleteManyGates, substCircuit_sound.
Let C ∈XORCircuit d be well-formed.
1. Single-gate deletion:
If k < |C| and r0 is a wire reference with wf(k, r0) satisfying
eval(C, s, gate k) = eval(C, s, r0) for all s ∈Fd
2, then C′ = deleteGate C k r0 is well-
formed, has length |C| −1, and preserves every wire’s Boolean function under the remapping
remapRef k r0.
2. Multi-gate deletion: If K = [k1, . . . , kr] is a duplicate-free list of gate indices < |C| such
that each k ∈K has an earlier semantically equivalent reference rk (wf(k, rk)), then there
exist a well-formed circuit C′ with |C′| + |K| = |C| and a well-formed reference map φ such
that eval(C′, s, φ(r)) = eval(C, s, r) for all s and all well-formed r.
3. Input substitution: For any input index j ∈Fin d and any r0 with wf(0, r0) (i.e., zero
or an input wire), C′ = substCircuit C j r0 is well-formed, has length |C|, and evaluates
every remapped reference on state s identically to evaluating C on the modiﬁed state s[j 7→
eval(C, s, r0)].
Proof. For (1), removing gate k, substituting every reference to gate k with r0, and decrementing
indices > k by 1 preserves topological acyclicity because wf(k, r0) guarantees r0 strictly precedes
k; strong induction on gate index establishes semantic equivalence. For (2), we induct on |K|
by deleting the maximum index kmax = max K ﬁrst. Because every remaining k ∈K \ {kmax}
satisﬁes k < kmax, its index and earlier witness reference rk (having wf(k, rk), hence index
< k < kmax) are completely invariant under deleting kmax, allowing the inductive hypothesis
to apply cleanly. For (3), replacing every occurrence of inp j with r0 leaves gate indices and
lengths unchanged and induces the substitution s[j 7→eval(C, s, r0)] by strong induction on gate
index.
Theorem
4.2
(Universal
BG
→
FG
XOR
Lower-Bound
Lift).
Lean
4:
bg_to_fg_xor_lower_bound.
Let n, m ∈N and let f0, . . . , fm−1 : Fn+1
2
→F2 be any m non-constant Boolean functions (each
fe attains both values on Fn+1
2
). Suppose a well-formed circuit C ∈XORCircuit(n + 1 + m)
computes the m outputs ye ⊕fe(z, x) (e ∈Fin m) at wire references oute. Then there exist a
well-formed circuit Cfg ∈XORCircuit(n + 1) and wire references out′
e computing all m functions
fe(z, x) such that
|Cfg| + m ≤|C|.
In particular, DXOR(BG) ≥m + DXOR(FG).
Proof. We proceed by induction on k ∈{0, . . . , m}, constructing for each k a well-formed circuit
Ck ∈XORCircuit(n+1+m) and output references out(k)
e
such that |Ck|+k ≤|C| and, for every
state s ∈Fn+1+m
2
,
eval(Ck, s, out(k)
e ) =
(
fe(z, x)
if e < k,
ye ⊕fe(z, x)
if e ≥k.
The base case k = 0 holds with (C0, out(0)) = (C, out). For the inductive step k →k + 1 (with
k < m), consider wire yk = inp(n + 1 + k) in Ck. First, out(k)
k
cannot be zero or any input
wire: ﬂipping yk changes yk ⊕fk(z, x) (ruling out zero and all inputs̸ = yk), while because fk is
non-constant, varying (z, x) with yk = 0 changes yk ⊕fk(z, x) (ruling out inp(n +1 + k)). Hence
out(k)
k
= gate g0 is a gate whose Boolean function depends sensitively on yk. By well-ordering
of N, let g∗≤g0 be the minimum gate index in Ck whose Boolean function depends sensitively
on yk. Inspecting the two operands (a, b) of gate g∗, minimality implies that neither a nor b can
be an earlier gate depending on yk; hence at least one operand is literally inp(n + 1 + k).
6


--- Page 7 ---
Apply Theorem 4.1(3) to substitute input wire yk ←zero in Ck. In the substituted circuit
eCk, wire k now evaluates to 0 ⊕fk(z, x) = fk(z, x), while every output e̸ = k is unaﬀected (since
its target speciﬁcation does not depend on yk). Moreover, at least one operand of gate g∗is now
zero, so gate g∗evaluates identically to its other operand (which has index < g∗). Deleting gate
g∗via Theorem 4.1(1) produces a well-formed circuit Ck+1 with |Ck+1| = | eCk| −1 = |Ck| −1,
hence |Ck+1| + (k + 1) ≤|C|, preserving all m output speciﬁcations. At k = m, the outputs of
Cm depend only on (z, x); restricting the input domain from n + 1 + m to n + 1 via padding all
y-wires to zero yields the desired circuit Cfg ∈XORCircuit(n + 1) with |Cfg| + m ≤|C|.
We now turn to the heart of the lower bound: the exact characterization DXOR(FG) =
|E(G)| + τ(G) due to Boyar, Matthews, and Peralta [1] and used as Lemma 3 in [2].
In
CnotHardnessV2.lean, a circuit C ∈XORCircuit(n + 1) satisﬁes ComputesFG G C if C is
well-formed and for every edge u < v of G there is a well-formed wire reference computing
edgeForm n u v (z, x) := z ⊕xu ⊕xv. Deﬁne two graph operations on SimpleGraph n:
• delVertex G u: deletes all edges incident to vertex u (isolating u); its edge count drops by
degG(u).
• mergeVertex G u v (for u̸ = v): deletes the edge {u, v} if present, redirects every remaining
neighbor w /∈{u, v} of u to become adjacent to v (without creating parallel edges), and
isolates u. Its edge count drops by 1{u,v}∈E(G) + |NG(u) ∩NG(v)|.
Theorem
4.3
(Edge-Count
Drops
and
Exact
Boyar–Matthews–Peralta
Com-
plexity).
Lean
4:
graphEdgeCount_delVertex,
graphEdgeCount_mergeVertex,
lemma3_boyar_matthews_peralta_lower_bound,
lemma3_fg_xor_upper_bound,
lemma3_exact_dxor_fg.
Let G be a SimpleGraph n with m = |E(G)| edges and minimum vertex cover number τ(G).
1. Exact edge-count drops: For every u ∈Fin n, |E(G)| = |E(delVertex G u)| + degG(u).
For all u̸ = v ∈Fin n, |E(G)| = |E(mergeVertex G u v)| + 1{u,v}∈E(G) + |NG(u) ∩NG(v)|.
2. Lower
bound
(localized gate
elimination):
For every straight-line circuit C
∈
XORCircuit(n + 1) with ComputesFG G C, there exists a vertex cover S of G such that
|E(G)| + |S| ≤|C|.
3. Constructive
upper
bound:
For every vertex cover S of G,
the explicit circuit
buildFGUpperCircuit G S computes FG in exact length |E(G)| + |S|.
4. Exact characterization: DXOR(FG) = |E(G)|+τ(G), i.e., there exists C with ComputesFG
G C and |C| = m + τ(G), and every C with ComputesFG G C satisﬁes m + τ(G) ≤|C|.
Proof. Part (1) is proved by counting unordered pairs {a, b} (a < b) whose adjacency status
changes from true to false under delVertex (precisely the degG(u) edges incident to u) and
mergeVertex (precisely the edge {u, v} if present, plus one collapsed parallel edge for each
common neighbor w ∈NG(u) ∩NG(v)).
For Part (3), buildFGUpperCircuit G S ﬁrst computes gu = z ⊕xu for every u ∈S (|S|
gates), and then for each edge e = {a, b} ∈E(G) picks an endpoint u ∈S ∩{a, b} and emits one
gate gu ⊕xv (|E(G)| gates), achieving exact length |E(G)| + |S|.
For Part (2), we proceed by strong induction on circuit length L with |C| ≤L. If |E(G)| = 0,
the empty cover S = ∅satisﬁes 0 + 0 ≤|C|. Otherwise G has at least one edge, so |C| ≥1
(since z ⊕xu ⊕xv has weight 3 and cannot be computed by 0 gates or even by gate 0, which has
weight ≤2). Inspect gate 0 of C, which computes a⊕b for inputs a, b ∈{zero, inp 0, . . . , inp n}.
If a = zero, b = zero, or a = b, gate 0 is trivially redundant (b, a, or zero); deleting it
via Theorem 4.1(1) gives |C′| = |C| −1 still computing FG, and induction closes immediately.
Otherwise a, b are two distinct input wires, yielding exactly two non-trivial cases:
7


--- Page 8 ---
• Case (a): Gate 0 computes z ⊕xu for some vertex u ∈Fin n. Substitute input wire
xu ←z (using Theorem 4.1(3)). Gate 0 now evaluates to z ⊕z = 0 (redundant). Moreover,
for every neighbor w ∈NG(u), the edge form z ⊕xu ⊕xw becomes z ⊕z ⊕xw = xw, an
existing input wire, so the gate gw that computed edge {u, w} becomes redundant! Crucially,
because all edge forms z ⊕xu ⊕xw for distinct w ∈NG(u) are pairwise distinct Boolean
functions (and none can equal gate 0, which has weight 2), the gates {0} ∪{gw : w ∈NG(u)}
are 1 + degG(u) pairwise distinct redundant gates in the substituted circuit! Deleting all
1 + degG(u) of them via deleteManyGates (Theorem 4.1(2)) produces a circuit C′ of length
|C′| = |C| −1 −degG(u) that still computes FG′ for G′ = delVertex G u (because no edge
of G′ touches u). By induction, G′ has a vertex cover S′ with |E(G′)| + |S′| ≤|C′|. Setting
S := S′∪{u} gives a valid vertex cover of G (since u covers all deleted edges), and by Part (1):
|E(G)| + |S| ≤
 |E(G′)| + degG(u)
 + (|S′| + 1) ≤|C′| + degG(u) + 1 = |C|.
• Case (b): Gate 0 computes xu ⊕xv for two distinct vertices u̸ = v ∈Fin n. Substitute
input wire xu ←xv (Theorem 4.1(3)). Gate 0 becomes xv ⊕xv = 0 (redundant). If {u, v} ∈
E(G), the gate guv computing z ⊕xu ⊕xv becomes z ⊕xv ⊕xv = z (redundant, and distinct
from gate 0). For every common neighbor w ∈NG(u)∩NG(v), the two distinct gates guw and
gvw computing z⊕xu⊕xw and z⊕xv⊕xw now compute the same Boolean function z⊕xv⊕xw,
so the later gate max(guw, gvw) becomes redundant with the earlier gate min(guw, gvw)! All
such later gates (one per w ∈NG(u) ∩NG(v)), together with gate 0 and (if present) guv, are
pairwise distinct because the original edge functions z ⊕xa ⊕xb are pairwise distinct over
distinct unordered pairs {a, b}. Deleting all 1 + 1{u,v}∈E(G) + |NG(u) ∩NG(v)| redundant
gates via deleteManyGates leaves a circuit C′ of length
|C′| = |C| −1 −1{u,v}∈E(G) −|NG(u) ∩NG(v)|
that computes FG′ for G′ = mergeVertex G u v (any edge {u, w} with w /∈{u, v} turns into
z ⊕xv ⊕xw, which is precisely the redirected edge {v, w} in G′!). By induction, G′ has a
vertex cover S′ with |E(G′)|+|S′| ≤|C′|. Now construct a cover S of G from S′ as follows: if
v ∈S′, set S := S′ ∪{u} (covering {u, v} and every edge {u, w} of G); if v /∈S′, then because
S′ covers all edges of G′ incident to v (which include all neighbors w /∈{u, v} of u and of v in
G), every edge of G except possibly {u, v} is already covered by S′, so setting S := S′ ∪{u}
again yields a valid vertex cover of G with |S| ≤|S′|+1! Combining this with Part (1) yields
|E(G)| + |S| ≤
 |E(G′)| + 1{u,v}∈E(G) + |NG(u) ∩NG(v)|
 + (|S′| + 1) ≤|C|.
Part (4) follows immediately from Parts (2) and (3) applied to a minimum vertex cover of size
τ(G).
5
Pillar 5: Executable Hamiltonian-Path Synthesis and End-to-
End CNOT Hardness
We now combine Pillars 1–4 into the executable upper-bound synthesizer, the matching free-
SWAP/clean-ancilla lower bound, and the full end-to-end decision equivalence.
Theorem
5.1
(Executable
Hamiltonian-Path
CNOT
Synthesis).
Lean
4:
lemma4_ham_path_cnot_synth.
Let G be a SimpleGraph n with m = |E(G)| edges, and let P = [p0, . . . , pk−1] be any nonempty
duplicate-free simple graph path in G (k = |P| ≥1) whose vertex set is a vertex cover of
G.
Then the executable pure-CNOT synthesizer synthBG (graphEdgeList G) P realizes BG
wire-for-wire across all n + 1 + m wires:
∀s ∈Fn+1+m
2
,
evalCNOT(synthBG (graphEdgeList G) P, s) = BG(s),
8


--- Page 9 ---
using exact gate count
|synthBG (graphEdgeList G) P| = 2m + k + 1.
Proof. Partition E(G) into the k −1 consecutive path edges {pi, pi+1} (0 ≤i < k −1) and the
m −(k −1) non-path edges. Because P covers G, every non-path edge e = {a, b} has a unique
owner index i = min{j : pj ∈{a, b}} and opposite endpoint w ∈{a, b} \ {pi}. The synthesizer
maintains the loop invariant SynthInv: all x-wires remain unchanged, wire z holds z0 ⊕xpi at
step i, and every edge wire ye holds y(0)
e
⊕FG(s0)e if e has been processed before step i and y(0)
e
otherwise:
1. Initialize (1 gate): Apply CNOT(xp0, z), setting z ←z0 ⊕xp0.
2. At step i (u = pi): For each non-path edge e = {u, w} owned by step i, apply the 2-gate
nonPathEdgeGadget: CNOT(z, ye) then CNOT(xw, ye). This sets ye ←ye ⊕(z0 ⊕xu)⊕xw =
ye ⊕FG(s0)e while leaving z = z0 ⊕xu intact.
3. Path transition u = pi →v = pi+1 (3 gates): Because P is a simple graph path, e = {u, v}
is a distinct edge of G. Apply the 3-gate pathStepGadget:
CNOT(xv, z),
CNOT(z, ye),
CNOT(xu, z).
After the ﬁrst gate, z holds z0 ⊕xu ⊕xv = FG(s0)e; the second gate XORs this into ye; the
third gate cancels xu, leaving z = z0 ⊕xv for step i + 1.
4. Finalize (1 gate): After processing non-path edges owned by pk−1, apply CNOT(xpk−1, z),
restoring z = z0.
Every edge of G is processed exactly once (each path edge during its unique transition, each
non-path edge at its unique owner step), and all x-wires and z return to their initial values,
proving wire-for-wire equality with BG(s) (even in the degenerate case m = 0, k = 1, where
2 · 0 + 1 + 1 = 2 toggling gates cancel to I = BG). The exact gate count is
1 + 2
 m −(k −1)
 + 3(k −1) + 1 = 2m + k + 1.
Theorem
5.2
(Universal
Free-SWAP
and
Clean-Ancilla
Lower
Bound).
Lean
4:
lemma4_free_swap_ancilla_lower_bound.
Let G be a SimpleGraph n with m = |E(G)| edges and minimum vertex cover number τ(G).
Let a ∈N be arbitrary and let C ∈List(ExtGate (n + 1 + m + a)) be any extended circuit (with
arbitrary free SWAP gates and a clean |0⟩ancillas) that realizes the m edge output wires of BG
on padZero (n + 1 + m) a s:
∀s ∈Fn+1+m
2
, ∀e ∈Fin m,
evalExt(C, padZero (n + 1 + m) a s)n+1+e = BG(s)n+1+e.
Then countCNOTs C ≥2m + τ(G).
Proof. By Theorem 3.2(2), translateExtAncillaToXOR yields a well-formed straight-line XOR
circuit Cxor ∈XORCircuit(n + 1 + m) computing all m outputs ye ⊕FG(z, x)e with |Cxor| ≤
countCNOTs C. Because every edge form FG(z, x)e = z ⊕xa ⊕xb is non-constant (ﬂipping z ﬂips
its value), Theorem 4.2 extracts a well-formed circuit Cfg ∈XORCircuit(n + 1) computing FG
with |Cfg| + m ≤|Cxor|. Finally, Theorem 4.3(4) gives m + τ(G) ≤|Cfg|. Chaining the three
inequalities yields
2m + τ(G) = m +
 m + τ(G)
 ≤m + |Cfg| ≤|Cxor| ≤countCNOTs C.
9


--- Page 10 ---
Theorem
5.3
(End-to-End
CNOT
Synthesis
Hardness
Reduction).
Lean
4:
theorem5_end_to_end_cnot_hardness.
Let H be any SimpleGraph n with n
≥
1 and minimum vertex cover size τ(H), let
G = G(H) = lemma2Graph H with m = |E(G)| and τ(G) = 2τ(H) + 2n (even), and let
K ∈N be any vertex-cover budget. Deﬁne the parity-rounded even budget K′ := 2⌊K/2⌋. Then
the following three conditions are mutually equivalent:
1. τ(G) ≤K
(equivalently, 2τ(H) + 2n ≤K);
2. There exists a pure CNOT circuit C ∈List(CNOTGate (4n+1+m)) realizing BG wire-for-wire
with |C| ≤2m + K′ + 1;
3. There exist an ancilla count a ∈N and an extended circuit C ∈List(ExtGate (4n+1+m+a))
with arbitrary free SWAP gates and a clean |0⟩ancillas realizing the m edge output wires of
BG with countCNOTs C ≤2m + K′ + 1.
Proof. (1)
=⇒
(2):
Since τ(G) = 2τ(H) + 2n is even, τ(G) ≤K implies τ(G) ≤
2⌊K/2⌋= K′.
Because n ≥1, τ(G) ≥2, so the constructive Hamiltonian path P
=
hamPathLemma2 CH from Theorem 2.2(2) is nonempty and has length τ(G). By Theorem 5.1,
C = synthBG (graphEdgeList G) P is a pure CNOT circuit realizing BG wire-for-wire in exact
length 2m + τ(G) + 1 ≤2m + K′ + 1.
(2) =⇒(3): Embed the pure CNOT circuit C into ExtGate with a = 0 clean ancillas and
zero SWAP gates; its CNOT count is unchanged.
(3) =⇒(1): By Theorem 5.2, any extended circuit C realizing the edge wires of BG satisﬁes
2m + τ(G) ≤countCNOTs C ≤2m + K′ + 1, hence τ(G) ≤K′ + 1. Because both τ(G) and K′
are even integers, τ(G) ≤K′ + 1 forces τ(G) ≤K′ = 2⌊K/2⌋≤K.
Remark 5.1 (Resolution of v1’s DXOR vs. DCNOT Conﬂation). Theorem 5.3 shows cleanly why
the 1-gate gap between the lower bound 2m + τ(G) (from DXOR(BG) ≥m + DXOR(FG) = 2m +
τ(G)) and the pure CNOT upper bound 2m+τ(G)+1 never breaks the reduction: because τ(G) is
guaranteed even, any NO instance K < τ(G) has even rounding K′ ≤τ(G)−2, so its gate budget
satisﬁes 2m+K′+1 ≤2m+τ(G)−1 < 2m+τ(G), strictly below the universal lower bound, while
every YES instance K ≥τ(G) has K′ ≥τ(G), so its budget satisﬁes 2m+K′+1 ≥2m+τ(G)+1,
meeting the constructive upper bound.
6
Mechanization Audit, Zero-Float Veriﬁcation, and Red-Team
Suite
6.1
Complete Lean 4.36.0 Kernel and Axiom Ledger
The standalone ﬁle lean/CnotHardnessV2.lean (5,095 lines, zero Mathlib imports) compiles
cleanly under Lean 4.36.0 with -DwarningAsError=true (exit code 0, zero warnings, zero sorry,
zero native_decide, zero custom axioms). Table 2 lists all 20 primary theorems audited by
lean/AuditAxioms.lean; 6 depend strictly on {propext, Quot.sound} (purely constructive) and
14 additionally use only standard Classical.choice.
6.2
Zero-Float Computational Certiﬁcates and Red-Team Veriﬁcation
Alongside the formal proofs, scripts/verify_cnot_v2.py implements an independent pure-
stdlib, exact-integer/bitmask certiﬁer that self-audits its own Python AST (6,460 AST nodes, 0
violations: zero ﬂoating-point literals, zero float/round, zero true division /, and zero numeric
libraries) and emits verification_report.json:
10


--- Page 11 ---
Table
2:
Complete
20-theorem
Lean
4.36.0
axiom
audit
(AuditAxioms.lean,
-DwarningAsError=true).
#
Lean Theorem Symbol
Paper Ref.
Veriﬁed Axiom Footprint
1
min_vertex_cover_le_pred
Thm. 2.1
{propext, Quot.sound}
2
lemma2_cover_lift_valid_and_even
Thm. 2.1
{propext, Quot.sound}
3
lemma2_clique_dominance_exact_tau
Thm. 2.2
{propext, Classical.choice, Quot.sound}
4
lemma2_hamiltonian_path_in_cover
Thm. 2.2
{propext, Classical.choice, Quot.sound}
5
evalCNOTCircuit_reverse_inverse
Thm. 3.1
{propext, Quot.sound}
6
evalBG_involutive
Thm. 3.1
{propext, Quot.sound}
7
free_swap_zero_cost_elimination
Thm. 3.2
{propext, Quot.sound}
8
free_swap_clean_ancilla_to_xor_circuit
Thm. 3.2
{propext, Quot.sound}
9
deleteGate_sound
Thm. 4.1
{propext, Classical.choice, Quot.sound}
10
deleteManyGates
Thm. 4.1
{propext, Classical.choice, Quot.sound}
11
substCircuit_sound
Thm. 4.1
{propext, Classical.choice, Quot.sound}
12
bg_to_fg_xor_lower_bound
Thm. 4.2
{propext, Classical.choice, Quot.sound}
13
graphEdgeCount_delVertex
Thm. 4.3
{propext, Classical.choice, Quot.sound}
14
graphEdgeCount_mergeVertex
Thm. 4.3
{propext, Classical.choice, Quot.sound}
15
lemma3_boyar_matthews_peralta_lower_bound
Thm. 4.3
{propext, Classical.choice, Quot.sound}
16
lemma3_fg_xor_upper_bound
Thm. 4.3
{propext, Classical.choice, Quot.sound}
17
lemma3_exact_dxor_fg
Thm. 4.3
{propext, Classical.choice, Quot.sound}
18
lemma4_ham_path_cnot_synth
Thm. 5.1
{propext, Classical.choice, Quot.sound}
19
lemma4_free_swap_ancilla_lower_bound
Thm. 5.2
{propext, Classical.choice, Quot.sound}
20
theorem5_end_to_end_cnot_hardness
Thm. 5.3
{propext, Classical.choice, Quot.sound}
1. Nine
Lemma
2
graphs
up
to
GL(176, 2)
(Table
3,
Figure
1):
For H
∈
{K2, P3, K3, C4, K1,3, P4, C4+e, K4, C5}, exact branch-and-bound independently computes
τ(G(H)) and conﬁrms τ(G(H)) = 2τ(H) + 2n, explicit bitmask matrix multiplication veri-
ﬁes B2
G = Id, and executing synthBG entry-for-entry reproduces BG ∈GL(d, 2) in exact gate
count 2mG+τ(G)+1 (up to G(C5) in GL(176, 2) with 327 exact CNOT gates) while verifying
the Theorem 5.3 parity-rounding separation between K = τ(G) −1 and K = τ(G).
2. Free-SWAP and clean-ancilla translation (Table 4a): Across 4 extended circuits (up to
33 primary wires, 6 clean ancillas, 40 free SWAPs, and 58 CNOTs on G(K2)), both elimSwaps
and translateExtAncillaToXOR are veriﬁed bit-exact over F2, with strict XOR-gate savings
(−2 gates) from clean-ancilla zero-control and zero-target rules.
3. Executable Lemma 3 Case-(a)/(b) gate-elimination traces (Table 4b):
On
P4, C4+e, C5, K4, both optimal Case-(a) circuits and adversarial Case-(b) (xu ⊕xv ﬁrst-
gate) circuits are recursively reduced step-by-step, extracting valid vertex covers S with
|E(G)| + |S| ≤|C| at every step (Table 4b lists pre-simpliﬁcation raw Case-(b) sizes;
run_lemma3_gate_elimination simpliﬁes duplicate gates on C4+e (10 →9) and K4
(12 →10) before Step 1).
4. Adversarial red-team suite (tests/test_redteam.py, 6/6 passing): Independently
tests AST tamper rejection (injecting float and /), Lemma 2 invalid-cover forgery rejection,
BG involution and corrupted-circuit detection, free-SWAP/clean-ancilla semantics, Case-(a)
and Case-(b) gate elimination with incomplete-circuit rejection for both, and live Lean 4.36.0
recompilation plus parsed 20-theorem axiom-set validation (verifying exact 6 / 14 split within
{propext, Classical.choice, Quot.sound}).
Licensing, Provenance, and AI Assistance Disclosure
The manuscript text and ﬁgures are licensed under CC-BY-4.0; metadata and veriﬁcation JSON
data under CC0-1.0; and all Lean 4 proofs, Python scripts, and tests under the MIT License at
https://github.com/lluiseriksson/optimal-cnot-hardness-certificates-v2 (release
v1.0.0). This work was produced with the assistance of Google Antigravity for Lean 4 proof
engineering, zero-ﬂoat veriﬁcation scripting, and manuscript preparation; all mathematical claims
11


--- Page 12 ---
G(K2)
G(P3)
G(K3)
G(C4)
G(K1, 3)
G(P4)
G(C4+e)
G(K4)
G(C5)
0
50
100
150
200
250
300
350
400
Wires / exact CNOT gates
55
119
125
213
207
209
217
223
327
(a) Exact GL(d, 2) Synthesis on Lemma 2 Oracles (Thms. 2.2, 5.1)
Oracle wire count d = nG + 1 + mG (GL(d, 2))
Synthesized CNOTs 2mG + τ(G) + 1 (Thm. 5.1)
10
11
12
13
14
15
16
17
Vertex-cover budget K on G(K4) (mG = 104, τ(G) = 14 even)
216
218
220
222
224
226
Parity-rounded gate budget 2mG + 2⌊K/2⌋+ 1
Odd K = 13 ⇒K0 = 12
budget = 221 < 222
Even K = 14 ⇒K0 = 14
budget = 223 ≥223
(b) Theorem 5 Parity-Rounding Separation on G(K4) (Thm. 5.3)
Lemma 4 band [2m + τ, 2m + τ + 1] = [222, 223]
NO instances (K < τ(G)): budget < 2m + τ(G)
YES instances (K ≥τ(G)): budget ≥2m + τ(G) + 1
Figure 1: Zero-ﬂoat computational veriﬁcation of Theorems 2.2, 5.1, and 5.3. (a) Exact GL(d, 2)
wire dimensions and synthesized pure-CNOT gate counts 2mG + τ(G) + 1 across all 9 Lemma 2
oracles up to G(C5) in GL(176, 2) (327 exact CNOTs). (b) Theorem 5.3 parity-rounding decision
separation on G(K4) (mG = 104, τ(G) = 14 even): odd NO budget K = 13 rounds to K′ = 12
with gate budget 221 < 222, strictly below the Lemma 4 universal lower bound, while YES
budget K = 14 has gate budget 223, matching synthBG.
Table 3: Certiﬁed Lemma 2 oracles, exact BnB τ(G), synthBG GL(d, 2) synthesis, and Theo-
rem 5.3 separation.
H
nH
mH
τ(H)
nG
mG
τ(G)
t = 2τ(H)
GL(d, 2)
synthBG
NO / YES budgets
K2
2
1
1
8
24
6
2
33
55
53 / 55
P3
3
2
1
12
55
8
2
68
119
117 / 119
K3
3
3
2
12
57
10
4
70
125
123 / 125
C4
4
4
2
16
100
12
4
117
213
211 / 213
K1,3
4
3
1
16
98
10
2
115
207
205 / 207
P4
4
3
2
16
98
12
4
115
209
207 / 209
C4+e
4
5
2
16
102
12
4
119
217
215 / 217
K4
4
6
3
16
104
14
6
121
223
221 / 223
C5
5
5
3
20
155
16
6
176
327
325 / 327
Table 4: (a) Free-SWAP and clean-ancilla translation veriﬁcation; (b) Lemma 3 Case-(a)/(b)
gate-elimination traces.
(a) Free-SWAP & Clean-Ancilla Translation
Instance
d
a
SWAPs
CNOTs
XOR gates
P4
8
3
8
12
10
C4+e
10
4
12
16
14
K4
11
5
14
19
17
G(K2)
33
6
40
58
56
(b) Lemma 3 Gate Elimination (Opt / Case-b)
Graph
m
τ
DXOR(FG)
Opt |C|→|S|
Case-(b) |C|→|S|
P4
3
2
5
5 →2
6 →3
C4+e
5
2
7
7 →2
10 →3
C5
5
3
8
8 →3
10 →4
K4
6
3
9
9 →3
12 →3
12


--- Page 13 ---
are independently machine-checked by Lean 4.36.0 and reproduced by the public continuous-
integration suite.
References
[1] J. Boyar, P. Matthews, and R. Peralta, “Logic minimization techniques with applications to
cryptology,” Journal of Cryptology, vol. 26, no. 2, pp. 280–312, 2013.
[2] A.
Pavlogiannis,
“Optimal
CNOT
circuit
synthesis
is
NP-hard,”
arXiv
preprint
arXiv:2611.34138v1, 2026.
[3] R. M. Karp, “Reducibility among combinatorial problems,” in Complexity of Computer Com-
putations, R. E. Miller and J. W. Thatcher, Eds., Plenum Press, pp. 85–103, 1972.
[4] L. de Moura and S. Ullrich, “The Lean 4 theorem prover and programming language,” in
CADE-28, LNCS vol. 12699, Springer, pp. 625–635, 2021.
13

