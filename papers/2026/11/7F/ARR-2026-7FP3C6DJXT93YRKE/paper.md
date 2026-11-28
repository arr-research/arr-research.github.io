# Exact Harmonic Potentials, Palindromic Invariance, and Bias Phase Transitions for Stochastic Synchronization of Cyclic Defect-1 and Ratchet Automata

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-7FP3C6DJXT93YRKE v1 [Mathematics] 28 Nov 2026
Exact Harmonic Potentials, Palindromic Invariance,
and Bias
Phase Transitions for Stochastic Synchronization of
Cyclic Defect-1 and Ratchet Automata
Lluis Eriksson∗
28 November 2026
Abstract
Let A = (Q, {a,b}) be a binary synchronizing deterministic ﬁnite automaton on n states
driven by an i.i.d. random input stream with P(a) = p ∈ (0, 1) and P(b) = 1 − p, and let
τsync(A; p) := inf{t ≥ 0 : |wt(Q)| = 1} be its random synchronization time. While worst-
case deterministic reset thresholds rt(A) have been studied intensively since Černý’s 1964
conjecture, the exact stochastic synchronization laws of canonical extremal automata over
biased streams remain largely unexplored. We establish a complete, exact theory across two
complementary families:
1. Exact Single-Arc Harmonic Potential and Universal Master Formula (The-
orem 2.1): Every synchronizing cyclic n-cycle plus idempotent rank-(n − 1) defect
automaton is isomorphic to Cn,d (a(i) = i + 1 mod n, b(n − 1) = d, b(i) = i for i<n − 1)
with gcd(d + 1,n) = 1. Conjugating by σ(x) = (d + 1)−1(x − d) mod n preserves cyclic
order and decomposes the (2n − n − 1)-state subset Markov chain into an exact single-
arc Poisson system. Cycle telescoping, a four-term polynomial adjacent-swap invariance
identity, and palindromic residue symmetry (ts + (m − t)s ≡ n − 1 (mod n)) yield the
closed-form universal law (m := n − 1 − d):
E[τsync(Cn,d; p)] =
(m+1
3
)
+ m(m−1)+d(m2 +1) 2 p + m(d2 +2d+2)−d 2 p2 + (d+2 3 ) p3
p2(1 − p) ,
independent of (d + 1)−1 mod n. For Černý’s automaton Cn = Cn,0, this specializes to
the three-term binomial law
[(n
3
)
+
(n−1
2
)
p + (n − 1)p2] /(p2(1 − p)) (an exact integer
2
3 (n − 1)(n + 1)(2n − 3) at p = 1/2), accompanied by an explicit closed-form harmonic
potential ΦCn (S; p) valid on all 2n − 1 nonempty subsets S ⊆ Zn.
2. Deterministic Reset Spectrum, Černý Extremality, Rare-Defect Collapse,
and Dimensional Drop (Theorem 3.1): Across all coprime (n,d), the deterministic
reset threshold is exactly rt(Cn,d) = (n−1)2 −d(n−2). Stochastically, E[τsync(Cn,d; p)]−
E[τsync(Cn,d+1; p)] cancels the (1 − p) pole identically and is strictly positive on (0, 1),
proving that Černý’s Cn uniquely maximizes and reverse-jump Cn,n−2 uniquely min-
imizes expected synchronization time for every bias p ∈ (0, 1). As p → 1−, every
Cn,d collapses to the universal conjugacy-invariant residue
(n+1
3
)
/(1 − p). At the re-
verse boundary d = n − 2, the 1/p2 pole collapses to 1/p, shifting the optimal bias to
p∗(n) ∼ √ 6/n and dropping the optimal stochastic synchronization time by a full power
of n from 9 8 n3 (d = 0) to ( 1 2 + √ 2 3 )n2 + O(n).
∗Independent researcher, AIRR.SCIENCE. Correspondence: editor@airr.science. Authored with AI as-
sistance (Google Antigravity) for proof exploration, Lean 4.36.0 formalization, computational veriﬁcation, and
manuscript drafting; evaluated by two distinct isolated frontier models under AIRR-FOUNDER-1.0.
1
```

---

## Page 2

```text
3. Exact Pairwise Renewal and Universal Non-Concentration on Cn (Theo-
rem 4.1): Reducing pairwise coalescence Zk := τpair({0,k}; p) to an exact (n − 1)-state
negative-binomial renewal whose two-epoch chain stopped at {0,n − 1} is a symmet-
ric simple random walk with eigenfunction sin(πk/(n − 1)) proves the dimension- and
bias-independent non-concentration barrier
lim inf
n→∞
Var(τsync(Cn; p))
E[τsync(Cn; p)]2 ≥ 72 π4 e−π2 /6 ≈ 0.142675 > 0 (∀ p ∈ (0, 1)),
backed by exact variance computations for n ≤ 9 pointing to the S1 coalescing Brownian
motion limit 2/5 (Conjecture 4.2).
4. Deterministic-vs-Stochastic Inversion and Sharp pc = 1/2 Phase Transition
(Theorem 5.2): The n-state Biased Ratchet Automaton Rn achieves the minimal
linear deterministic reset threshold rt(Rn) = n − 1, yet its exact closed-form mean and
compound-geometric variance undergo a sharp phase transition at pc = 1/2: linear Θ(n)
with CV → 0 (p> 1/2), exact quadratic n(n − 1) with Var = 1 3 n(n − 1)(2n2 − 2n − 1)
and CV →
√
2/3 (p = 1/2), and exponential Θ(((1 − p)/p)n) with memoryless CV → 1
(p< 1/2).
The entire cleared-denominator algebraic core (26 declarations: 17 public theorems, 6 public
deﬁnitions, 3 private helpers) is machine-checked in standalone Lean 4.36.0 (0 sorry, 0
grind, 0 custom axioms).
1 Introduction
Let A = (Q, Σ) be a complete deterministic ﬁnite automaton (DFA) with ﬁnite state set Q
(|Q| = n ≥ 2) and input alphabet Σ, where each letter σ ∈ Σ acts as a transformation Q → Q.
A word w ∈ Σ∗ is a synchronizing (or reset) word if its image w(Q) has cardinality 1. The reset
threshold rt(A) is the minimum length of a synchronizing word. In 1964, Černý [9] exhibited
for every n ≥ 2 the binary automaton Cn = (Zn, {a,b}) with cyclic shift a(i) = i + 1 mod n
and single-collision defect b(n − 1) = 0, b(i) = i (0 ≤ i ≤ n − 2), proved rt(Cn) = (n − 1)2,
and conjectured that every n-state synchronizing DFA satisﬁes rt(A) ≤ (n − 1)2. Despite six
decades of work—including exact proofs for circular automata [4], Eulerian automata [5], and
cubic worst-case improvements down to ≈ 0.1654 n3 [7, 10, 8]—the Černý conjecture remains
open, while random automata synchronize with high probability in Θ(√n log n) [2, 6, 3].
In this work we investigate the dual stochastic question: given a ﬁxed synchronizing binary
DFA A = (Q, {a,b}) driven by an i.i.d. random stream (Xt)t≥1 with P(Xt = a) = p ∈ (0, 1) and
P(Xt = b) = q := 1 − p, what are the exact laws governing the random synchronization time
τsync(A; p) := inf
{
t ≥ 0 : |Xt · · · X1(Q)| = 1
}
? (1)
On the power set 2Q \ {∅}, the subset trajectory St := Xt · · · X1(Q) is a non-reversible absorbing
Markov chain with up to 2n −n−1 transient states. Remarkably, for the entire canonical class of
synchronizing cyclic defect-1 automata—generated by an n-cycle and an idempotent rank-(n−1)
map—this exponentially large Markov chain is completely integrable in closed form.
1.1 Classiﬁcation of cyclic defect-1 automata
Consider any binary DFA A = (Q, {a,b}) on n ≥ 2 states such that a is a single n-cycle and
b is an idempotent rank-(n − 1) transformation (i.e., b(u) = v for one ordered pair u ⁄= v, and
b(x) = x for all x ⁄= u). Relabeling Q along the a-orbit so that a(i) = i + 1 mod n and u = n − 1
puts v = d ∈ {0, 1,...,n − 2}; we denote the resulting automaton by Cn,d.
Proposition 1.1 (Synchronizability Criterion). The automaton Cn,d (n ≥ 2, 0 ≤ d ≤ n − 2) is
synchronizing if and only if gcd(d + 1,n) = 1.
2
```

---

## Page 3

```text
Proof. Let g := gcd(d + 1,n). If g > 1, then a permutes the g residue classes modulo g
cyclically, while b maps n − 1 ≡ −1 (mod g) to d ≡ −1 (mod g) and ﬁxes all other elements,
preserving every residue class modulo g. Hence every word maps Zn onto all g residue classes, so
|w(Zn)| ≥ g ≥ 2 and Cn,d is not synchronizing. Conversely, if gcd(d + 1,n) = 1, Theorem 3.1(a)
below constructs an explicit synchronizing word of length (n − 1)2 − d(n − 2).
Throughout, when gcd(d + 1,n) = 1, we set m := n − 1 − d ∈ {1,...,n − 1} and s :=
(d + 1)−1 mod n ∈ {1,...,n − 1}. Note that ms ≡ −(d + 1)s ≡ −1 (mod n). The classical
Černý automaton is Cn = Cn,0 (m = n−1, s = 1), while the opposite extreme is the reverse-jump
automaton Cn,n−2 (m = 1, s = n − 1), where b pushes n − 1 one step backward to n − 2 against
the clockwise shift a.
2 Exact Single-Arc Harmonic Potentials and the Universal Mas-
ter Formula
Our ﬁrst main theorem solves the (2n − n − 1)-state subset Markov chain of every Cn,d (gcd(d +
1,n) = 1) in exact closed form.
Theorem 2.1 (Universal Master Formula and Exact Černý Harmonic Potential). Let n ≥ 2,
d ∈ {0,...,n − 2} with gcd(d + 1,n) = 1, m := n − 1 − d, and p ∈ (0, 1).
(a) Universal Master Formula: The expected synchronization time of Cn,d depends only on
(n,d,p) (and not on s = (d + 1)−1 mod n) via the exact rational identity
E[τsync(Cn,d; p)] = Pn,d(p) p2(1 − p) , (2)
where Pn,d(p) is the cubic polynomial
Pn,d(p) :=
(
m + 1
3
)
+ m(m − 1) + d(m2 + 1) 2 p+ m(d2 + 2d + 2) − d 2 p2 + ( d + 2 3 ) p3. (3)
(b) Classical Černý Three-Term Binomial Law and Explicit Subset Potential: At
d = 0 (Cn = Cn,0), (2) collapses to
E[τsync(Cn; p)] =
(n
3
)
+
(n−1
2
)
p + (n − 1) p2
p2(1 − p) , E[τsync(Cn; 1/2)] = 2 3 (n − 1)(n + 1)(2n − 3).
(4)
Moreover, for every nonempty subset S = {s0 < s1 < · · · < sk−1} ⊆ Zn (k ≥ 2) with
internal gaps gi := si − si−1 (1 ≤ i ≤ k − 1), boundary oﬀsets rL := s0, rR := n − 1 − sk−1,
and wrap-around gap g0 := rL + rR + 1,
ES [τsync(Cn; p)] = 1 p2(1 − p)
[(
n
3
)
+
(
n − 1
2
)
p + (n − 1)p2
−
k−1∑
i=1
(
gi + 1
3
)
− ψ(rL,rR; p)
]
,
(5)
where ψ(rL,rR; p) :=
(g0
3
)
+
((g0
2
)
− rR
)
p + rRp2.
(c) Reverse-Jump Pole Collapse (d = n − 2): For every n ≥ 2, at d = n − 2 (m = 1) the
constant term
(2
3
)
= 0 vanishes identically and (2) drops from a p−2 pole to a simple p−1
pole:
E[τsync(Cn,n−2; p)] = (n − 2) +
((n−1
2
)
+ 1
)
p +
(n
3
)
p2
p(1 − p) . (6)
3
```

---

## Page 4

```text
Proof. We ﬁrst verify Part (b)’s explicit subset potential (5) directly, then establish Part (a) for
all coprime (n,d) via conjugated single-arc additivity, cycle telescoping, adjacent-swap invari-
ance, and palindromic symmetry.
Proof of (5). Denote the right-hand side of (5) by Φ(S; p) for |S| ≥ 2, and set Φ({x}; p) := 0
for every singleton {x}. Note ﬁrst that at the singleton S = {0} (where rL = 0, rR = n − 1,
g0 = n, and there are no internal gaps), ψ(0,n − 1; p) =
(n
3
)
+
((n
2
)
− (n − 1)
)
p + (n − 1)p2 =(n
3
)
+
(n−1
2
)
p + (n − 1)p2, so the bracket in (5) vanishes identically at S = {0} (machine-checked
in Lean 4.36.0 as cerny_singleton_boundary_zero). For any non-singleton S ⊆ Zn, we verify
the discrete Poisson equation Φ(S) = 1 + pΦ(a(S)) + qΦ(b(S)) (q := 1 − p) in three exhaustive
cases:
• Case 1 (n − 1 /∈ S, so rR ≥ 1): Here b(S) = S, while a(S) preserves all internal gaps and g0
and maps (rL,rR) ↦→ (rL + 1,rR − 1). Hence p2q(Φ(S) − Φ(a(S))) = ψ(rL + 1,rR − 1; p) −
ψ(rL,rR; p) = p − p2 = pq, giving p(Φ(S) − Φ(a(S))) + q(Φ(S) − Φ(b(S))) = p · 1 p + 0 = 1
(Lean: cerny_potential_case1_poisson).
• Case 2 (n − 1 ∈ S, 0 /∈ S, so rR = 0 and g0 = rL + 1 ≥ 2): Let gℓ := (n − 1) − sk−2 ≥ 1
be the last internal gap. Under a, the old wrap gap g0 becomes an internal gap of length
g0, while gℓ becomes the new wrap gap with (r′ L,r′ R) = (0,gℓ − 1). Under b, n − 1 ↦→ 0
turns the old wrap gap into an internal gap of length g0 − 1, while gℓ becomes a wrap
gap of length gℓ + 1 with (r′ L,r′ R) = (0,gℓ). Using Pascal’s identities (g+1 3 ) − (g 3 ) = (g 2 )
and
(g+1
2
)
− g =
(g
2
)
, the weighted drop p ∆a + q ∆b cancels all cubic and quadratic gap
terms identically and leaves p2q, giving p(Φ(S) − Φ(a(S))) + q(Φ(S) − Φ(b(S))) = 1 (Lean:
cerny_potential_case2_poisson).
• Case 3 (n − 1 ∈ S, 0 ∈ S, so rL = rR = 0 and g0 = 1): Here b merges n − 1 into 0; whether
|S| ≥ 3 or |S| = 2 (where b({0,n − 1}) = {0} and Φ({0}) = 0 matches the gℓ = n − 1
evaluation by the boundary identity above), the exact same identity with g0 = 1 holds
(Lean: cerny_potential_case3_poisson).
Because the subset Markov chain of Cn is ﬁnite and absorbing at singletons, uniqueness of
the Poisson solution implies ES [τsync(Cn; p)] = Φ(S; p) for every S. Setting S = Zn (gi = 1,
rL = rR = 0) yields (4), whose p = 1/2 evaluation factors as 2 3 (n − 1)(n + 1)(2n − 3) (Lean:
cerny_uniform_cubic_factorization).
Proof of Part (a) for arbitrary coprime (n,d). For n = 2 (d = 0, m = 1), τsync ∼ Geom(1−p)
has mean (1 − p)−1, matching (2) directly. Assume n ≥ 3 and conjugate Cn,d by the aﬃne
bijection σ(x) := s(x − d) mod n on Zn (where s = (d + 1)−1 mod n). Since σ(d) = 0 and
σ(n − 1) = s(n − 1 − d) = sm ≡ −1 ≡ n − 1 (mod n), in the conjugated coordinates:
˜a(r) = (r + s) mod n, ˜b(n − 1) = 0, ˜b(r) = r (r ⁄= n − 1).
Crucially, both ˜a (a rigid rotation by +s) and ˜b (a nearest-neighbor merge n − 1 → 0) preserve
the cyclic order on Zn. Every nonempty subset S ⊆ Zn therefore partitions Zn into k = |S|
disjoint cyclic half-open arcs [u1,u1 + g1),..., [uk,uk + gk) (∑k i=1 gi = n, gi ≥ 1). Under ˜a, every
arc shifts independently by +s mod n. Under ˜b, if n − 1 /∈ S no arc changes; if n − 1 ∈ S, the
single arc ending at n − 1 grows by +1 to (u,g + 1), the single arc starting at n − 1 shrinks by
−1 to (0,g − 1), and all other arcs are unchanged.
Consider the single-arc linear system for h : Zn ×{0, 1,...,n} → R with boundary conditions
h(u, 0) = 0 and h(u,n) = C (constant in u), deﬁned for 1 ≤ g ≤ n − 1 and u ∈ Zn by
h(u,g) = ph(u + s,g) + qh
(˜barc(u,g) ) − 1n−1∈[u,u+g), (7)
where ˜barc(n − 1,g) = (0,g − 1), ˜barc(n − 1 − g,g) = (n − 1 − g,g + 1), and ˜barc(u,g) = (u,g)
otherwise. For any solution (h,C) of (7), deﬁne Ψ(S) := C − ∑k i=1 h(ui,gi). At any singleton
4
```

---

## Page 5

```text
S = {x} (one arc of length n), Ψ({x}) = C − C = 0. For any non-singleton S (k ≥ 2), the arcs
[ui,ui + gi) partition Zn, so ∑k i=1 1n−1∈[ui,ui+gi) = 1, and summing (7) over i = 1,...,k yields
Ψ(S) = 1 + pΨ(˜a(S)) + qΨ(˜b(S)) identically! Thus E[τsync(Cn,d; p)] = Ψ(Zn) = C − ∑n−1 u=0 h(u, 1).
We construct a solution (h,C) of (7) normalized by h(n − 1, 1) = 0 (whose existence is
established explicitly below). Reindex Zn along the ˜a-orbit via ut := (n − 1 − ts) mod n
(t = 0, 1,...,n − 1), so ˜a(ut) = ut−1, u0 = n − 1, um = 0 (since ms ≡ −1 (mod n)), and
the right-boundary site n − 1 − g occurs at t∗(g) := g(d + 1) mod n ∈ {1,...,n − 1} (with
t∗(n − 1) = m). Moreover, n − 1 ∈ [ut,ut + g) holds iﬀ rt := (ts mod n) < g. Deﬁne the two
boundary ﬂuxes
Jdown(g) := q
(
h(n − 1,g) − h(0,g − 1)
)
, Jup(g) := q
(
h(n − 1 − g,g + 1) − h(n − 1 − g,g)
)
.
For each ﬁxed g ∈ {1,...,n − 1}, rewriting (7) along t = 0,...,n − 1 gives
p
(
h(ut,g) − h(ut−1,g)
)
= −1rt<g − Jdown(g) 1t=0 + Jup(g) 1t=t∗(g). (8)
Summing (8) over t = 0,...,n − 1 telescopes the left-hand side to 0, leaving the exact ﬂux
balance
Jup(g) − Jdown(g) = g (1 ≤ g ≤ n − 1). (9)
At g = 1, our gauge h(n − 1, 1) = 0 gives Jdown(1) = 0, hence Jup(1) = 1, and summing (8)
gives h(ut, 1) = 1 p 1t≥t∗(1), where t∗(1) = d + 1, so ∑n−1 u=0 h(u, 1) = n−(d+1) p = m p .
Next, deﬁne the residue set Am := {rt : 1 ≤ t ≤ m} ⊆ {1,...,n − 1} (which has |Am| = m
and contains rm = n − 1) and its cumulative count M (g) := |{r ∈ Am : r < g}|. For any
g ∈ {1,...,n − 2}, write
p
(
Jup(g) − Jdown(g + 1)
)
= q
[
p
(
h(ut∗(g),g + 1) − h(u0,g + 1)
)
− p
(
h(ut∗(g),g) − h(um,g)
)]
.
Summing (8) from t = 1 to t∗(g) (at level g + 1, noting t∗(g + 1) = (t∗(g) + d + 1) mod n lies
in (0,t∗(g)] iﬀ t∗(g) ≥ m, i.e., g /∈ Am) and between t = m and t∗(g) (at level g), and using
that t ↦→ rt is a bijection with rt∗(g) = g (so 1rt<g+1 = 1rt<g for every t ⁄= t∗(g)), both cases
t∗(g) < m and t∗(g) ≥ m yield the identical indicator count −1 − M (g), collapsing via (9) to
the exact ﬁrst-order recurrence for ∆g := Jup(g + 1) − Jup(g):
∆g = p(g + 1) + q(1 + M (g)) pag , ag := 1g∈Am ∈ {0, 1} (1 ≤ g ≤ n − 2). (10)
Conversely, reversing this derivation explicitly constructs a solution (h,C) of (7) with constant
top boundary h(u,n) = C: initialize h(n − 1, 1) = 0 and Jup(1) = 1, generate Jup(g) for
2 ≤ g ≤ n − 1 via (10), set Jdown(g) := Jup(g) − g, step h(ut,g) around the ˜a-orbit via (8) from
h(n − 1,g) = h(0,g − 1) + Jdown(g)/q (closing consistently at t = 0 by (9) and matching Jup(g)
by (10)), and set C := h(0,n − 1) + Jup(n − 1)/q. Finally, telescoping C = h(n − 1,n) from
h(n−1, 1) = 0 via h(n−1,g +1)−h(n−1,g) = [h(n−1,g +1)−h(0,g)]+[h(0,g)−h(n−1,g)] =
Jup(g+1)−(g+1)
q + Jup(g)ag −M (g) p (with C − h(n − 1,n − 1) = Jup(n−1) q + Jup(n−1)−M (n−1) p since
t∗(n − 1) = m) and subtracting ∑ u h(u, 1) = m p yields
E[τsync(Cn,d; p)] = 1 q n−1∑ g=2 ( Jup(g) − g ) + Jup(n − 1) q + 1 p n−1∑ g=1 ( Jup(g) ag − M (g) ) − m p.
Substituting Jup(g) = 1 + ∑g−1 r=1 ∆r and interchanging summations gives
E[τsync(Cn,d; p)] = − n(n − 3) 2q − 1 p n−1∑ g=1 M (g) + 1 p2qSsum(Am), (11)
5
```

---

## Page 6

```text
where Ssum(Am) := ∑n−2 r=1 T (r,ar,M (r)) with
T (r,a,M ) :=
{[
p(n − r) + q(m − 1 − M )
][
p(r + 1) + q(1 + M )
]
(a = 1),
p
[
p(n − r) + q(m − M )
][
p(r + 1) + q(1 + M )
]
(a = 0).
Now observe two exact algebraic miracles:
(i) Exact Adjacent-Swap Invariance of Ssum: Swapping any adjacent pair (ax = 1,ax+1 = 0)
to (ax = 0,ax+1 = 1) changes only the two terms r ∈ {x,x + 1} (with M (x) = k, M (x + 1)
shifting k + 1 → k). Setting U := p(n − x) + q(m − 1 − k) and V := p(x + 1) + q(1 + k), the
diﬀerence is
p(U + q)V + (U − p)(V + p) − UV − p(U − p)(V + 1) = V
(
p(1 − p) − p + p2) = 0
identically for all U,V,p (machine-checked in Lean 4.36.0; see Section 6). Hence Ssum(Am)
is completely independent of which (m−1)-element subset S0 = Am \{n−1} ⊆ {1,...,n−2}
is chosen, and equals its value on the contiguous block S∗ 0 = {1,...,m − 1}.
(ii) Palindromic Residue Symmetry: Because ms ≡ −1 (mod n), for every t ∈ {1,...,m − 1}
we have ts + (m − t)s = ms ≡ n − 1 (mod n), so r ∈ S0 ⇐⇒ n − 1 − r ∈ S0. Pairing r
with n − 1 − r immediately evaluates
n−1∑
g=1
M (g) =
n−2∑
r=1
(n − 1 − r) ar = n − 1 2 n−2∑ r=1 ar = (m − 1)(n − 1) 2 .
Evaluating Ssum(S∗ 0 ∪ {n − 1}) splits into two elementary quadratic sums: for 1 ≤ r ≤ m − 1
(ar = 1, M (r) = r − 1), T = (p(n − r) + q(m − r))(r + p); for m ≤ r ≤ n − 2 (ar = 0,
M (r) = m−1), T = p(p(n−r)+q)(p(r+1)+qm). Expanding via ∑L r=1 r = L(L+1) 2 and ∑L r=1 r2 =
L(L+1)(2L+1)
6 and substituting into (11) produces (2)–(3). Specializing to d = 0 (m = n − 1)
and d = n − 2 (m = 1) gives Parts (b) and (c) (Lean: master_formula_cerny_specialization,
master_formula_reverse_pole_collapse).
3 Deterministic Reset Spectrum, Extremality, and Dimensional
Drop
Theorem 2.1 immediately unlocks the complete deterministic and stochastic geometry of the
cyclic defect-1 class Cn,d.
Theorem 3.1 (Reset Spectrum, Černý Extremality, Rare-Defect Collapse, and Dimensional
Drop). Let n ≥ 2 and d ∈ {0,...,n − 2} with gcd(d + 1,n) = 1, and write m := n − 1 − d.
(a) Exact Deterministic Reset Threshold Spectrum:
rt(Cn,d) = (n − 1)2 − d(n − 2), (12)
attained by the explicit synchronizing word wn,d := b(amb)n−2, spanning quadratically from
Černý’s (n − 1)2 (d = 0) down to linear 2n − 3 (d = n − 2).
(b) Strict Monotonicity and Černý Stochastic Extremality: For every n ≥ 3, every
0 ≤ d ≤ n − 3, and every p ∈ (0, 1), the (1 − p) denominator cancels identically in the step
diﬀerence:
Pn,d(p) − Pn,d+1(p)
p2(1 − p) =
(m
2
)
+
(
m(d + 2) − n+3 2 ) p + (d+2 2 ) p2
p2 > 0. (13)
Consequently, across all synchronizing Cn,d, Černý’s automaton Cn = Cn,0 uniquely max-
imizes E[τsync(Cn,d; p)] and the reverse-jump automaton Cn,n−2 uniquely minimizes it for
every bias p ∈ (0, 1).
6
```

---

## Page 7

```text
(c) Universal Rare-Defect Conjugacy Collapse (p → 1−): For every coprime (n,d),
lim
p→1−
(1 − p) E[τsync(Cn,d; p)] =
(
n + 1
3
)
= n(n2 − 1) 6 , (14)
independent of d, whereas at uniform bias p = 1/2, the expected-time ratio between Cn and
Cn,n−2 converges to 8 as n → ∞.
(d) Optimal-Bias Dimensional Drop Θ(n3) → Θ(n2): For Černý’s automaton Cn, the
unique optimal bias p∗(n, 0) → 2/3 yields
inf
p∈(0,1)
E[τsync(Cn; p)] = 9 8 n3 + O(n2). (15)
In contrast, for the reverse-jump automaton Cn,n−2, the optimal bias collapses to p∗(n,n −
2) =
√
6
n + O(n−2) → 0+, dropping the optimal stochastic synchronization time by a full
power of n:
inf
p∈(0,1)
E[τsync(Cn,n−2; p)] =
(
1
2 +
√
2
3
)
n2 + O(n) ≈ 1.316497 n2. (16)
Proof. Part (a). Work in the conjugated coordinates ˜a(r) = r + s mod n, ˜b(n − 1) = 0. Since
ms ≡ −1 (mod n), ˜am shifts every state by −1 mod n. Applying ˜b to Zn leaves the empty arc
{n−1}; each subsequent block ˜am˜b shifts the empty arc {n−k,...,n−1} to {n−1−k,...,n−2}
and empties n−1 again, growing the empty arc by +1. After n−2 blocks, {1,...,n−1} is empty
and only {0} remains, so wn,d = b(amb)n−2 synchronizes Cn,d in length 1 + (n − 2)(m + 1) =
(n − 1)2 − d(n − 2) (Lean: deterministic_reset_threshold_identity).
For the lower bound, let w = w1 · · · wL be any synchronizing word mapping Zn to {x},
and trace the backward preimages Ut := (wL−t+1 · · · wL)−1({x}) for t = 0,...,L (U0 = {x},
UL = Zn). Under ˜a−1(r) = r − s mod n, every contiguous cyclic arc shifts rigidly; under ˜b−1, a
contiguous arc U adds n − 1 (growing by +1 with new left endpoint n − 1) iﬀ its left endpoint
is 0 (and n − 1 /∈ U ), drops n − 1 (shrinking by −1) iﬀ its right endpoint is n − 1 (and 0 /∈ U ),
and is unchanged otherwise. Hence every Ut is a contiguous arc of size ℓt ∈ {1,...,n}. For each
j ∈ {1,...,n −2}, let tj ∈ {0,...,L −1} be the last time where ℓtj = j and ℓtj +1 = j + 1, and let
sj ∈ {tj + 2,...,L} be the post-growth time of the ﬁrst (j + 1) → (j + 2) transition after tj (so
ℓsj −1 = j + 1 and ℓsj = j + 2). By maximality of tj+1, we have sj − 1 ≤ tj+1, i.e., sj ≤ tj+1 + 1,
so 1 ≤ t1 + 1 < s1 ≤ t2 + 1 < s2 ≤ · · · ≤ tn−2 + 1 < sn−2 ≤ L and the intervals (tj + 1,sj ]
(j = 1,...,n − 2) are pairwise disjoint subsets of (t1 + 1,L]. At time tj + 1, Utj +1 has size j + 1
and left endpoint n − 1. Throughout (tj + 1,sj ], ℓ never drops below j + 1 (by maximality of tj ),
and any ˜b−1 step leaving ℓ = j + 1 ﬁxes U and its left endpoint. Therefore advancing the left
endpoint from n − 1 to 0 and executing the growth step at sj requires at least m applications
of ˜a−1 (the unique smallest positive k solving (n − 1) − ks ≡ 0 (mod n)) plus one ˜b−1 step, i.e.,
sj − (tj + 1) ≥ m + 1. Summing over j = 1,...,n − 2 together with the initial step t1 + 1 ≥ 1
yields L ≥ (t1 + 1) + ∑n−2 j=1 (sj − (tj + 1)) ≥ 1 + (n − 2)(m + 1) = (n − 1)2 − d(n − 2).
Part (b). Expanding Pn,d(p) − Pn,d+1(p) directly factors out (1 − p) and yields (13) iden-
tically (Lean: master_formula_monotone_quotient_identity). For m ≥ 2 and d ≥ 0, all
three coeﬃcients are strictly positive:
(m
2
)
≥ 1,
(d+2
2
)
≥ 1, and 2m(d + 2) − (m + d + 4) =
(m − 2)(2d + 3) + 3d + 2 ≥ 2 > 0 (Lean: master_formula_monotone_quotient_pos).
Part (c). Setting p = 1 in (3) gives Pn,d(1) =
(m+d+2
3
)
=
(n+1
3
)
for all m,d (Lean:
master_formula_universal_residue_at_1), establishing (14). Conceptually, as p → 1− the
cyclic shift a mixes uniformly between rare b-steps, rendering all Cn,d (gcd(d + 1,n) = 1) iso-
morphic as coalescing chains under σ. At p = 1/2, (4) gives 4 3 n3 + O(n2) while (6) gives
4 · 1 4 (n 3 ) + O(n2) = 1 6 n3 + O(n2), an exact asymptotic ratio of 8.
7
```

---

## Page 8

```text
Figure 1: Universal master formula, strict monotonicity in d, and rare-defect col-
lapse (n = 13). (a) Expected synchronization time E[τsync(C13,d; p)] versus shift bias p across
d ∈ {0, 2, 5, 8, 11}: Černý’s C13 (d = 0) uniquely maximizes and reverse-jump C13,11 (d = 11)
uniquely minimizes synchronization time for every p ∈ (0, 1), with optimal bias dots shifting
from 0.65 down to 0.15. (b) Normalized (1−p)E[τsync]/
(n+1
3
)
collapses universally to 1 as p → 1−
independent of d (Theorem 3.1(c)).
Part (d). For d = 0, T (Cn; p) = n3 6p2(1−p) + O ( n2 p2(1−p) ) ; since p2(1 − p) attains its unique
maximum 4/27 on (0, 1) at p = 2/3, we obtain p∗(n, 0) → 2/3 and inf p T (Cn; p) = 27 4 · n3 6 +
O(n2) = 9 8 n3 + O(n2). For d = n − 2 (n ≥ 3), (6) rewrites via 1 1−p = 1 + p 1−p ≥ 1 as
E[τsync(Cn,n−2; p)] = n − 2 p(1 − p) +
(n−1
2
)
+ 1
1 − p +
(n
3
)
p
1 − p ≥ n − 2 p +
(
n − 1
2
)
+ 1 +
(
n
3
)
p.
By AM–GM, n−2 p + (n 3 ) p ≥ 2 √ (n − 2) (n 3 ) = √ 2 3 n2 + O(n), giving the lower bound ( 1 2 + √ 2 3 )n2 +
O(n); evaluating (6) at p =
√
6/n matches this bound up to O(n), proving (16). Moreover,
diﬀerentiating (6) directly gives the unique stationarity equation
((n
3
)
+
(n−1
2
)
+1
)
p2 +2(n−2)p−
(n − 2) = 0, whose unique positive root is p∗(n,n − 2) = −(n−2)+
√
(n−2)2+(n−2)((n 3)+(n−1 2 )+1)
(n 3)+(n−1 2 )+1 = √
6
n + O(n−2).
4 Exact Pairwise Renewal and Universal Non-Concentration on
Cn
Does the random synchronization time τsync(Cn; p) concentrate around its mean E[τsync(Cn; p)] ∼
n3
6p2(1−p) as n → ∞? We prove that the answer is emphatically no for every p ∈ (0, 1), by
reducing pairwise coalescence to an exact (n−1)-state negative-binomial renewal with an explicit
sinusoidal eigenfunction.
Theorem 4.1 (Exact Pairwise Renewal and Universal Non-Concentration Barrier). Let n ≥ 3,
p ∈ (0, 1), and q := 1 − p. For k ∈ {1,...,n − 1}, let Zk := τsync(Cn; p) started from the
two-element subset {0,k} ⊆ Zn (with Z0 := 0).
(a) Exact Negative-Binomial Pairwise Renewal: The family (Zk)n−1 k=1 satisﬁes the exact
distributional recursion
Zk d= Wk + 1 + Ik Zn−k + (1 − Ik) Zn−1−k, (17)
8
```

---

## Page 9

```text
where Wk ∼ NB(n − 1 − k, p) (sum of n − 1 − k i.i.d. Geom(p) waiting times), Ik ∼
Bernoulli(p), and Wk,Ik, (Zj ) are mutually independent. In particular, stopping the two-
epoch embedded gap chain (Ym)m≥0 upon hitting the boundary {0,n − 1} yields an exact
symmetric random walk on {0, 1,...,n − 1} with interior transitions (1 ≤ k ≤ n − 2)
P(Ym+1 = k ± 1 | Ym = k) = pq, P(Ym+1 = k | Ym = k) = p2 + q2, (18)
exact eigenfunction ϕ(k) = sin
( πk
n−1
)
vanishing on {0,n − 1}, and eigenvalue λn−1(p) =
1 − 2pq
(
1 − cos( π n−1 ) ) .
(b) Universal Non-Concentration Barrier for Full Černý Synchronization: For ev-
ery bias p ∈ (0, 1), τsync(Cn; p)/E[τsync(Cn; p)] fails to concentrate as n → ∞, obeying the
universal lower bound
lim infn→∞
Var(τsync(Cn; p))
E[τsync(Cn; p)]2 ≥ 72 π4 e−π2/6 ≈ 0.142675 > 0. (19)
Proof. Part (a). Starting from {0,k} (1 ≤ k ≤ n − 1), no particle occupies n − 1 until a
has ﬁred exactly n − 1 − k times; during this phase b ﬁxes the subset, so the arrival time at
{n − 1 − k,n − 1} is Wk ∼ NB(n − 1 − k,p) (with mean n−1−k p and variance (n−1−k)q p2 ). On the
next step from {n − 1 − k,n − 1}: with probability p, letter a shifts to {n − k, 0} = {0,n − k};
with probability q, letter b maps n − 1 ↦→ 0, landing at {0,n − 1 − k} (absorbing {0} if k = n − 1).
This yields (17). For every interior state k ∈ {1,...,n − 2}, both ﬁrst-half-epoch targets n − k
and n−1−k lie strictly inside {1,...,n−1} (never absorbing at 0). Iterating (17) a second time
therefore yields the exact two-epoch transitions k → n − k → k (prob p2), k → n − k → k − 1
(prob pq, hitting 0 when k = 1), k → n − 1 − k → k + 1 (prob qp, hitting n − 1 when
k = n − 2), and k → n − 1 − k → k (prob q2), establishing (18) for the chain stopped at
{0,n − 1}. By trigonometric addition, sin π(k+1) n−1 + sin π(k−1) n−1 = 2 cos( π n−1 ) sin πk n−1 , conﬁrming
E[ϕ(Ym+1) | Ym = k] = λn−1(p)ϕ(k) for all 1 ≤ k ≤ n − 2.
Part (b). Fix p ∈ (0, 1), let µn := E[τsync(Cn; p)] = n3 6p2q (1 + O(n−1)), and set k0 :=
⌊(n − 1)/2⌋ ∈ {1,...,n − 2}. Because {0,k0} ⊆ Zn, coupling on the same random input stream
gives τsync(Cn; p) ≥ Zk0 almost surely. Let Nep := inf{m ≥ 1 : Ym ∈ {0,n − 1}} be the boundary
hitting time of the stopped two-epoch walk (Ym) started at Y0 = k0. Because 0 ≤ ϕ(k) ≤ 1
on {1,...,n − 2} and ϕ(0) = ϕ(n − 1) = 0, the exact eigenfunction martingale gives for every
integer M ≥ 1:
Pk0 (Nep >M ) ≥ Ek0
[
ϕ(YM ) 1Nep>M
]
= λn−1(p)M sin
( πk0
n − 1
)
. (20)
Crucially, the waiting times Wk within each epoch are conditionally independent of the entire
embedded path (Ym)m≥0. On the event {Nep > M }, every epoch state k = Ym (0 ≤ m < M )
lies strictly in {1,...,n − 2}, so its half-epoch successor k′ ∈ {n − k,n − 1 − k} lies strictly in
{1,...,n − 1}; thus the true pairwise process never absorbs during the ﬁrst M two-epoch cycles,
and each cycle accumulates Wk + 1 + Wk′ + 1 ∼ 2 + NB((n − 1 − k) + (n − 1 − k′), p) steps.
Since (n − 1 − k) + (n − 1 − k′) ∈ {n − 2,n − 1} ≥ n − 2 for every k, the total elapsed time
Zk0 on {Nep > M } stochastically dominates SM := 2M + NB(M (n − 2), p), independently of
{Nep >M }.
Fix any α > 1 and δ ∈ (0, 1), and set Mn :=
⌊ αn2
6pq
⌋
. Then E[SMn ] = Mn
( n−2
p + 2
)
=
αµn(1 + O(n−1)), while Var(SMn ) = Mn(n − 2) q p2 = O(n3) = o(µ2 n). By Chebyshev’s inequality,
P(SMn > (1 − δ)αµn) = 1 − O(n−3). Meanwhile, 1 − cos(π/(n − 1)) = π2 2(n−1)2 + O(n−4) =
π2
2n2 + O(n−3), so
λn−1(p)Mn =
(
1 − π2pq n2 + O(n−3) )⌊αn2/(6pq)⌋ −→ e−π2α/6 (n → ∞),
9
```

---

## Page 10

```text
Figure 2: Optimal-bias dimensional drop and universal non-concentration on Cn.
(a) Log-log scaling of expected synchronization time and deterministic reset thresholds up to
n = 1024: optimizing the bias p∗(n) ∼ √ 6/n on the reverse-jump automaton Cn,n−2 drops
expected synchronization time from Θ(n3) down to ( 1 2 + √ 2 3 )n2 (nearly parallel to rt(Cn) =
(n − 1)2). (b) Squared coeﬃcient of variation Var(τ )/E[τ ]2 for antipodal pairs {0, ⌊n/2⌋} (exact
renewal converging to 2/3), full Cn at p = 1/2 and p = 2/3 (exact matrix solve n ≤ 9 converging
to 2/5), and our rigorous Theorem 4.1 lower barrier 72 π4 e−π2/6 ≈ 0.143.
and sin(πk0/(n − 1)) → 1. Combining with (20) yields lim inf n→∞ P(τsync(Cn; p) > (1 −
δ)αµn) ≥ e−π2α/6 for every α > 1 and δ ∈ (0, 1). Applying this inequality at ˜α := α/(1 −
δ) > 1 gives lim inf n→∞ P(τsync(Cn; p) > αµn) ≥ e−π2α/(6(1−δ)), and letting δ → 0+ yields
lim inf n→∞ P(τsync(Cn; p) >αµn) ≥ e−π2α/6. Finally, applying the layer-cake identity to (τsync −
µn)2 + and Fatou’s lemma yields
lim infn→∞
Var(τsync(Cn; p))
µ2n ≥ lim infn→∞
∫ ∞
1
2(α − 1) P(τsync >αµn) dα
≥
∫ ∞
1
2(α − 1) e−π2α/6 dα = 72 π4 e−π2/6.
Exact rational solutions of the full second-moment Poisson system for n = 2,..., 9 reveal
an even sharper scaling law: at p = 1/2, Var(τsync(Cn; 1/2)) matches the exact degree-6 integer
polynomial
Var(τsync(Cn; 1/2)) = 32 45 n6 − 32 15 n5 + 16 9 n4 + 4 3 n3 − 202 45 n2 + 4 5 n + 2 (2 ≤ n ≤ 9),
whose leading ratio 32/45 (4/3)2 = 2 5 coincides identically with the variance-to-mean-squared ratio
1/90
(1/6)2 = 2 5 of the total coalescence time of coalescing Brownian motions on the circle S1 [1] (and
similarly for p = 1/4, 2/3, 3/4; Figure 2(b) and Table 2).
Conjecture 4.2 (Coalescing Brownian Variance Limit on Cn). For every n ≥ 2 and p ∈ (0, 1),
p4(1 − p)2 Var(τsync(Cn; p)) is a polynomial of degree 5 in p and degree 6 in n with leading term
1
90 n6. Consequently, for every p ∈ (0, 1),
limn→∞
Var(τsync(Cn; p))
E[τsync(Cn; p)]2 = 2 5
(
limn→∞ CV(Cn; p) =
√
2
5
)
.
10
```

---

## Page 11

```text
5 Deterministic-vs-Stochastic Inversion and the Ratchet Phase
Transition
The cyclic defect-1 class Cn,d achieves the largest known deterministic reset threshold (n − 1)2,
yet remains universally polynomial O(n3) for every bias p ∈ (0, 1). We now show that the exact
opposite phenomenon occurs for a minimal linear-threshold automaton.
Deﬁnition 5.1 (Biased Ratchet Automaton Rn). For n ≥ 3, deﬁne Rn := ({0, 1,...,n −
1}, {a,b}) by
a(i) := max(0,i − 1) (0 ≤ i ≤ n − 1), b(i) :=
{
i + 1 (0 ≤ i ≤ n − 2),
n − 2 (i = n − 1).
Notice that an−1 maps every state to 0, whereas b acts as a reﬂecting transposition on
{n − 2,n − 1} while pushing 0,...,n − 3 upward.
Theorem 5.2 (Exact Mean, Compound-Geometric Variance, and Sharp Phase Transition at
pc = 1/2). For every n ≥ 3, the Biased Ratchet Automaton Rn has exact linear deterministic
reset threshold rt(Rn) = n − 1, while under i.i.d. bias P(a) = p ∈ (0, 1) (q := 1 − p, ρ := q/p):
(a) Exact Mean and Sharp Phase Transition at pc = 1/2:
E[τsync(Rn; p)] =



n(n − 1) if p = 1 2 ,
n − 1
2p − 1 − 1 − p (2p − 1)2 ( 1 − ρn−1) if p ⁄= 1 2 . (21)
Thus E[τsync(Rn; p)] scales linearly as n 2p−1 + O(1) for p > 1/2, quadratically as n(n − 1)
at pc = 1/2, and exponentially as 1−p (1−2p)2 ρn−1 + O(n) with Lyapunov exponent λ(p) =
log 1−p p > 0 for p< 1/2.
(b) Exact Compound-Geometric Variance and Three-Regime Fluctuation Collapse:
Writing τsync(Rn; p) = ∑n−1 k=1 Xk as a sum of independent downward step times Xk (k →
k − 1), their exact means Ek and variances Vk obey En−1 = 1 p , Vn−1 = q p2 , and
Ek = 1 + qEk+1 p , Vk = ρVk+1 + q p2 (1 + Ek+1)2 (1 ≤ k ≤ n − 2), (22)
with Var(τsync(Rn; p)) = ∑n−1 k=1 Vk. At the critical point pc = 1/2, this evaluates in closed
form to
Var(τsync(Rn; 1/2)) = n(n − 1)(2n2 − 2n − 1) 3 . (23)
Consequently, as n → ∞, the coeﬃcient of variation CV(Rn; p) :=
√
Var/E undergoes a
sharp three-regime collapse at pc = 1/2:
limn→∞ CV(Rn; p) =



0 if p> 1 2 (sharp LLN concentration), √
2
3 if p = 1 2 (diﬀusive non-concentration),
1 if p< 1 2 (asymptotic exponential memorylessness).
(24)
Proof. We ﬁrst prove by induction on t that every reachable non-singleton subset St of Rn
is a contiguous integer interval [Lt,Rt] (0 ≤ Lt < Rt ≤ n − 1). Initially S0 = [0,n − 1].
Given S = [L,R] with L < R: under a, a([L,R]) = [max(0,L − 1),R − 1], which is the
singleton {0} iﬀ R = 1 (since L = 0), and otherwise is a contiguous interval of size ≥ 2 with
11
```

---

## Page 12

```text
maximum R − 1. Under b, if R ≤ n − 2 then b([L,R]) = [L + 1,R + 1] (maximum R + 1); if
R = n − 1, then L ≤ n − 2 implies n − 2,n − 1 ∈ S, so b(n − 2) = n − 1, b(n − 1) = n − 2,
and b([L,n − 1]) = [min(L + 1,n − 2), n − 1], which remains a contiguous interval of size ≥ 2
with maximum n − 1. Hence Mt := max(St) is an exact nearest-neighbor Markov chain on
{0, 1,...,n − 1} absorbed at 0 and reﬂected at n − 1 (k ↦→ k − 1 w.p. p, k ↦→ min(k + 1,n − 1)
w.p. q), and τsync(Rn; p) = inf{t ≥ 0 : Mt = 0}. In particular, reaching Mt = 0 from M0 = n − 1
requires at least n − 1 steps (and an−1 achieves Mn−1 = 0), proving rt(Rn) = n − 1.
Part (a). The expected absorption times Tk := Ek[τ ] satisfy T0 = 0, Tk = 1 + pTk−1 + qTk+1
(1 ≤ k ≤ n − 2), and Tn−1 = 1 + pTn−2 + qTn−1. At p = 1/2, direct substitution veriﬁes
Tk = k(2n − 1 − k) and Tn−1 = n(n − 1) (Lean: ratchet_critical_mean_poisson). For p ⁄= 1/2,
direct substitution veriﬁes Tk = k 2p−1 − q (2p−1)2 ρn−1−k(1 − ρk) on both interior and reﬂecting
equations (Lean: ratchet_noncritical_poisson_identity), and setting k = n − 1 yields (21).
Part (b). By the strong Markov property of the skip-free downward walk Mt, τ = ∑n−1 k=1 Xk
where Xk is the hitting time of k − 1 from k, and X1,...,Xn−1 are mutually independent.
From n − 1, Mt stays at n − 1 w.p. q and steps to n − 2 w.p. p, so Xn−1 ∼ Geom(p) with
En−1 = 1/p and Vn−1 = q/p2. For 1 ≤ k ≤ n − 2, letting G ∼ Geom0(p) count the number of
upward excursions to k + 1 before stepping down to k − 1, we have the compound-geometric
representation Xk d= 1 + ∑G j=1(1 + X (j) k+1) with X (j) k+1 i.i.d. copies of Xk+1 independent of G.
Since E[G] = q/p = ρ and Var(G) = q/p2, the laws of total expectation and total variance yield
(22).
At p = 1/2 (ρ = 1), Ek = 2(n − k), so Vk − Vk+1 = 2(1 + 2(n − 1 − k))2 = 2(2(n −
k) − 1)2. Setting r := n − k gives Vn−r = 2r(4r2−1) 3 and ∑n−1 r=1 Vn−r = n(n−1)(2n2−2n−1) 3 (Lean:
ratchet_critical_variance_identity), yielding (23) and CV(Rn; 1/2) →
√
2/3. For p > 1/2
(ρ< 1), Ek = 1−ρn−k 2p−1 ≤ 1 2p−1 and 1 + Ek+1 → 2p 2p−1 , so solving the contracting linear recurrence
(22) gives Vk → 4pq (2p−1)3 uniformly as n − k → ∞, whence Var(τ ) = 4pq (2p−1)3 n + O(1) and
CV = O(n−1/2) → 0. For p< 1/2 (ρ> 1), Ek = ρn−k −1 1−2p , so (1 + Ek+1)2 = ρ2(n−k−1) (1−2p)2 + O(ρn−k);
iterating (22) and using q p2(1−ρ−1) = q2 p2(q−p) = ρ2 1−2p yields
Vk = q p2(1 − 2p)2 n−k−2∑ j=0 ρj ρ2(n−k−1−j) + O(nρn−k) = ρ2(n−k) (1 − 2p)3 + O(nρn−k).
Since ρ2 − 1 = q2−p2 p2 = 1−2p p2 and p2ρ2n = q2ρ2n−2, summing over k = 1,...,n − 1 gives
n−1∑
k=1
Vk = 1 (1 − 2p)3 · ρ2n − ρ2 ρ2 − 1 + O(nρn) = q2 (1 − 2p)4 ρ2n−2 + O(nρn) = E[τ ]2( 1 + O(nρ−n) ) ,
proving limn→∞ CV(Rn; p) = 1.
6 Computational Veriﬁcation and Lean 4.36.0 Artifact Manifest
Tables 1 and 2 report exact veriﬁcation benchmarks from data/verification_summary.json pro-
duced by src/python/verify_cerny_markov.py. Across all 1,398 non-singleton subsets of Cn
(2 ≤ n ≤ 8, p ∈ {1/3, 1/2, 3/5}), exact rational Fraction arithmetic conﬁrms the Poisson
equation for (5) with zero discrepancy. Across all coprime pairs (n,d) for 2 ≤ n ≤ 10 and
p ∈ {0.23, 0.5, 0.77}, the universal master formula (2) matches exact layer-by-layer matrix solves
to maximum relative error 8.373 × 10−14; across all 41 coprime pairs for 2 ≤ n ≤ 11, BFS veri-
ﬁes rt(Cn,d) = (n − 1)2 − d(n − 2) with zero exceptions; and across Rn (n ∈ {4, 6, 8, 10}), exact
matrix solves match (21)–(22) to 4.336 × 10−13.
12
```

---

## Page 13

```text
Figure 3: Deterministic-vs-stochastic inversion and sharp pc = 1/2 phase transition
on Rn. (a) Expected synchronization time of Rn (n ∈ {6, 10, 14, 18}, linear rt = n − 1) versus
Černý’s C14 (quadratic rt = 169, dashed black): for p < 1/2, R14 explodes exponentially and
overtakes C14 by orders of magnitude despite having 13× smaller deterministic reset threshold.
(b) Coeﬃcient of variation CV(Rn; p) sharpening to the three-regime step function (1 for p <
1/2, ﬁxed point
√
2/3 at pc = 1/2, 0 for p> 1/2).
6.1 Formal Lean 4.36.0 certiﬁcation and reproducibility
All cleared-denominator polynomial and algebraic identities underlying Theorems 2.1, 3.1, 4.1,
and 5.2 are formally veriﬁed in standalone Lean 4.36.0 (26 total declarations: 17 public theorems,
6 public deﬁnitions, 3 private helpers; zero Mathlib, zero sorry, zero grind, zero custom axioms,
compiled with -DwarningAsError=true and lake build). The 17 certiﬁed public theorems
cover:
• Černý harmonic potential & cubic law:
cerny_potential_case1_poisson, cerny_potential_case2_poisson, cerny_potential_case3_poisson,
cerny_singleton_boundary_zero, cerny_uniform_cubic_factorization;
• Adjacent-swap invariance & universal master formula:
adjacent_swap_invariance_identity, palindromic_flux_swap_invariance,
master_formula_cerny_specialization, master_formula_reverse_pole_collapse,
master_formula_universal_residue_at_1, master_formula_monotone_quotient_identity,
master_formula_monotone_quotient_pos;
• Reset spectrum, pairwise time, & ratchet phase transition:
deterministic_reset_threshold_identity, pairwise_adjacent_cerny_half,
ratchet_critical_mean_poisson, ratchet_critical_variance_identity,
ratchet_noncritical_poisson_identity.
All archived artifacts are publicly available in the AIRR repository (https://github.com/
arr-research/arr-research.github.io) under CC-BY-4.0 (manuscript) and MIT (code and
data):
• src/lean/CernyMarkovCore.lean (46,519 bytes)
SHA-256: 9a1821ff8a909327d9dc23e8acf42b9402fe3ecdf33e8665a67a6193d6db5e3e
• src/python/verify_cerny_markov.py (28,929 bytes)
SHA-256: a39f1fb7abaaf46875297c170073d128bf21f40e3d65cbd3732139d79d81a931
• data/verification_summary.json (11,484 bytes)
SHA-256: c4ee29fa53b02b81ef95714a83ba7ca06d6f11443b3c12c9aa67378222c28200
13
```

---

## Page 14

```text
Table 1: Exact deterministic reset threshold rt(Cn,d), uniform-bias expected time
E[τsync(Cn,d; 1/2)], optimal bias p∗(n,d), optimal expected time Topt, and universal p → 1−
residue
(n+1
3
)
(from data/verification_summary.json).
n d rt(Cn,d) E[τ (1/2)] p∗(n, d) Topt Residue (n+1 3 )
4 0 9 50 0.589233 47.7454 10
4 2 5 20 0.309017 16.9443 10
5 0 16 112 0.609695 104.3860 20
5 1 13 79 0.536974 78.4140 20
5 2 10 54 0.432575 52.7732 20
5 3 7 36 0.279175 28.4919 20
7 0 36 352 0.629205 318.8986 56
7 2 26 214 0.529260 213.0123 56
7 5 11 87 0.230063 59.4664 56
10 0 81 1122 0.641847 995.0306 165
10 2 65 804 0.581854 774.2761 165
10 8 17 226 0.180457 125.6636 165
Table 2: Exact variance and non-concentration benchmarks on Černý’s Cn (p = 1/2, 2/3)
alongside the reverse-jump optimal-bias scaling np∗(Cn,n−2) and normalized optimal time
Topt(Cn,n−2)/n2 up to n = 1024.
n E[τ (Cn; 1 2 )] Var(Cn; 1 2 ) Var /E2 ( 1 2 ) Var /E2 ( 2 3 ) n p∗(Cn,n−2) Topt(Cn,n−2)/n2
4 50 1202 0.480800 0.471534 1.236068 1.059017
6 210 19026 0.431429 0.430108 1.515902 1.185120
8 546 124194 0.416596 0.416521 1.687174 1.232811
9 800 264224 0.412850 0.412954 1.750839 1.246488
32 — — — — 2.209061 1.303855
128 — — — — 2.385066 1.313852
1024 — — — — 2.441264 1.316185
∞ ∼ 4 3 n3 ∼ 32 45 n6 0.400000† 0.400000† √ 6 ≈ 2.4495 1 2 + √ 2 3 ≈ 1.3165
†Conjecture 4.2 (coalescing Brownian limit on S1); Theorem 4.1 proves lim inf Var /E2 ≥ 72 π4 e−π2 /6 ≈ 0.142675
for all p ∈ (0, 1).
References
[1] Richard Arratia. Limiting point processes for rescalings of coalescing and annihilating
random walks on Zd. The Annals of Probability, 9(6):909–936, 1981.
[2] Mikhail V. Berlinkov. On the probability of being synchronizable. Algorithms and Discrete
Applied Mathematics (CALDAM 2016), LNCS, 9602:73–84, 2016.
[3] Guillaume Chapuy and Guillem Perarnau. Short synchronizing words for random automata.
In Proceedings of the 2023 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA),
pages 3780–3792, 2023.
[4] Louis Dubuc. Sur les automates circulaires et la conjecture de Černý. RAIRO – Theoretical
Informatics and Applications, 32(1–3):21–34, 1998.
[5] Jarkko Kari. Synchronizing ﬁnite automata on Eulerian digraphs. Theoretical Computer
Science, 295(1–3):223–232, 2003.
[6] Cyril Nicaud. The Černý conjecture holds with high probability. Journal of Automata,
Languages and Combinatorics, 24(2–4):343–365, 2019.
[7] Jean-Éric Pin. On two combinatorial problems arising from automata theory. Annals of
Discrete Mathematics, 17:535–548, 1983.
14
```

---

## Page 15

```text
[8] Yaroslav Shitov. An improvement to a recent upper bound for synchronizing words of ﬁnite
automata. Journal of Automata, Languages and Combinatorics, 24(2–4):367–373, 2019.
[9] Ján Černý. Poznámka k homogénnym experimentom s konečnými automatmi.
Matematicko-fyzikálny časopis Slovenskej Akadémie Vied, 14(3):208–216, 1964.
[10] Mikhail V. Volkov. Synchronizing automata and the Černý conjecture. In Language and
Automata Theory and Applications (LATA 2008), volume 5196 of Lecture Notes in Com-
puter Science, pages 11–27. Springer, 2008.
15
```
