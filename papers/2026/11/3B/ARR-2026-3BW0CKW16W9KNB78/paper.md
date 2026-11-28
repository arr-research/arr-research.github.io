# Exact Four-Phase Soliton Dynamics, Cubic Preperiod Explosion, and Shadow-Invariance Laws for Three-Element Subtraction Games

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-3BW0CKW16W9KNB78 v1 [Mathematics] 28 Nov 2026
Exact Four-Phase Soliton Dynamics,
Cubic Preperiod Explosion, and Shadow-Invariance
Laws
for Three-Element Subtraction Games
Lluis Eriksson∗
28 November 2026
Abstract
For finite three-element impartial subtraction games S = {a, b, c} (0 < a < b < c),
closed-form characterizations of the exact Sprague–Grundy period pG, outcome (P-position)
period pP , and preperiods qG, qP have remained notoriously subtle outside narrow additive
or small-parameter regimes. We completely solve the infinite two-parameter non-additive
family
S(k, m) = {1, 2k, m(2k − 1) − 1} (k ≥ 3, m ≥ 2),
writing b := 2k, d := 2k − 1, P2 := 2k + 1, and m = q(2k + 1) + r (q ≥ 0, 0 ≤ r ≤ 2k), across
four main theorems:
1. Universal Shadow-Invariance, Redundant-c Collapse, and Period Rigidity
(Theorem 2.1): We prove that adjoining a third option w ⁄= mex{a, b} never alters mex,
yielding exact +1- and +b-shadow criteria for pure (c+1)- and (b+c)-periodicity, an exact
redundant-move collapse theorem whenever c ≡ 1 or 2k (mod 2k + 1) (g{1,2k,c} ≡ g{1,2k}
identically), and universal P-vs-G period rigidity pP = pG throughout S(k, m).
2. Complete Four-Phase Classification Modulo 2k + 1 (Theorem 3.1): Every game
S(k, m) belongs to one of four exact phases determined by r = m mod (2k + 1): Phase I
(2 ≤ r ≤ k, Soliton Annihilation) with exact preperiods qP = (r − 1)q(4k2 − 1) + (r2 −
2)(2k − 1) + 2(r − 2), qG = qP + 1, and period pP = pG = 2k − 1 (q = 0) or c + 1 (q ≥ 1);
Phase II (k + 1 ≤ r ≤ 2k − 1, Pure Barrier-Reset) with qP = qG = 0, pP = pG = b + c;
Phase III (r ∈ {0, 2k}, Redundant-c Collapse) with qP = qG = 0, pP = pG = 2k + 1; and
Phase IV (r = 1, q ≥ 1, Pure +1-Shadow) with qP = qG = 0, pP = pG = c + 1.
3. Cylinder-Automaton Soliton Annihilation Proof (Theorem 4.1): Folding S(k, m)
onto the cylinder Z≥0 × Zd yields an exact finite-state cellular automaton. Phase I gen-
erates r − 1 shockwave rows We at se = e(m + 1) − 1 whose (23)-soliton width shrinks by
exactly 2 per epoch and annihilates with zero residual at column 2r −5, whereas Phase II
terminates in one exact reset barrier Wreset(k, s) = (01)s(23)k−1−s2 (s = r − k − 1).
4. Superlinear Θ(c3/2) Preperiod Explosion and Catastrophic Transition (Theo-
rem 5.1): Along the critical diagonal q = 0, r = k (c = 2k2 −k−1), qP = 2k3 −k2 −2k−2
strictly obeys 2q2 P > c3 for all k ≥ 5 with qP /pP = Θ(c), before collapsing discon-
tinuously from Θ(c3/2) to 0 across m = k → k + 1; along fixed-k rays q → ∞,
qP − (k − 1)c = (k − 2)(2k − 1) + 3k − 5 achieves arbitrary linear slope qP /c → k − 1.
The core algebraic, redundant-move, shadow-invariance, and kernel-witness theorems (38
declarations: 14 public theorems, 8 public definitions, 16 private helpers) are machine-
checked in standalone Lean 4.36.0 (-DwarningAsError=true, zero sorry, zero grind, zero
custom axioms), complemented by exhaustive exact verification across 432 games (3 ≤ k ≤
10, 0 ≤ q ≤ 3) and diagonal benchmarks through k = 18 (c = 629, qP = 11,302).
∗Independent researcher, owner and administrator of AIRR.SCIENCE (editor@airr.science). Prepared
with AI assistance (Google Antigravity) for proof exploration, standalone Lean 4.36.0 formalization, exhaustive
Sprague–Grundy verification, and manuscript drafting under AIRR-FOUNDER-1.0 governance.
1
```

---

## Page 2

```text
1 Introduction
An impartial subtraction game with finite subtraction set S = {s1, . . . , sℓ} ⊂ Z>0 is played on
a single heap of n ∈ Z≥0 tokens; on each turn, a player removes s ∈ S tokens (provided s ≤ n),
and the first player unable to move loses [3, 5, 10]. By the Sprague–Grundy theorem [11, 8],
the game is completely governed by its nim-sequence (Sprague–Grundy function)
gS (n) = mex
{
gS (n − s) : s ∈ S, s ≤ n
}
, gS (0) = 0,
where mex(A) := min(Z≥0 \ A). A position n is a previous-player win (P-position) if and
only if gS (n) = 0, encoded by the binary outcome sequence PS (n) := 1[gS (n) = 0]. Because
gS (n) ∈ {0, 1, . . . , |S|} depends only on the preceding max(S) values, the pigeonhole principle
forces both gS and PS to be ultimately periodic: there exist minimal preperiods qG, qP ∈ Z≥0
and minimal periods pG, pP ∈ Z>0 such that
gS (n + pG) = gS (n) (∀n ≥ qG), PS (n + pP ) = PS (n) (∀n ≥ qP ),
always obeying pP | pG and qP ≤ qG.
For |S| = 2, say S = {a, b} with gcd(a, b) = 1, gS is purely periodic (qG = qP = 0) of period
a+b when a+b is odd, and of period 2b (with pP = a+b or 2b depending on parity) in general [3,
6]. Already at |S| = 3, however, the landscape becomes dramatically wilder. Classic studies by
Austin [2], Ferguson [6], Althöfer and Bültermann [1], and Flammenkamp [7] uncovered sporadic
families with remarkably long periods, non-zero preperiods, and discrepancies between pP and
pG. More recently, Siegel [10], Cairns and Ho [4], and Ho [9] emphasized how rare complete
two-parameter closed-form classifications remain, especially for families exhibiting superlinear
preperiod growth qP = ω(c) combined with sharp phase boundaries.
Main Discovery. We identify and completely solve the infinite two-parameter family
S(k, m) := {1, 2k, m(2k − 1) − 1}, k ≥ 3, m ≥ 2.
Here b := 2k is even, d := 2k − 1 = b − 1 is the natural cylinder width, P2 := 2k + 1 = b + 1 is the
exact period of the base two-element game {1, 2k}, and c := md − 1 sits at residue −1 (mod d).
Writing m = q(2k + 1) + r with q ≥ 0 and 0 ≤ r ≤ 2k, we prove that the entire two-parameter
space (k, m) partitions with zero exceptions into four exact phases periodic in m mod (2k + 1):
• Phase I (2 ≤ r ≤ k, Soliton Annihilation): A localized (23)-defect (“soliton”) of initial
width 2(r − 1) propagates across r − 1 shockwave epochs on the cylinder Z≥0 × Zd, shedding
exactly 2 columns per epoch until annihilating with zero residual at column 2r − 5. This
produces an exact cubic-in-k / quadratic-in-r preperiod qP with qG = qP + 1 and short
period p = 2k − 1 (q = 0) or p = c + 1 (q ≥ 1).
• Phase II (k + 1 ≤ r ≤ 2k − 1, Pure Barrier-Reset): The third move −c triggers a
single terminal reset barrier Wreset(k, s) = (01)s(23)k−1−s2 (s = r − k − 1) that snaps the
next row identically back to R0 = (01)k−10, locking pure periodicity qP = qG = 0 with
pP = pG = b + c.
• Phase III (r ∈ {0, 2k}, Redundant-c Collapse): The move −c is globally redundant for
every n ≥ 0, collapsing gS(k,m) ≡ g{1,2k} with qP = qG = 0 and pP = pG = 2k + 1.
• Phase IV (r = 1, q ≥ 1, Pure +1-Shadow): A single entry flip at n = c freezes row
m − 1 into R2k = (01)k−12 and resets row m identically to R0, locking pure periodicity
qP = qG = 0 with pP = pG = c + 1.
2
```

---

## Page 3

```text
Along the critical boundary q = 0, r = k (c = 2k2 − k − 1), the preperiod explodes superlinearly
as
qP (k, 0, k) = 2k3 − k2 − 2k − 2 = 1√ 2 c3/2 + 1 4 c + O(c1/2),
strictly beating (1/
√
2)c3/2 (i.e. 2q2 P > c3) for every k ≥ 5, while the preperiod-to-period ratio
qP /pP = k2 − 2 + 2(k−2) 2k−1 = Θ(c) diverges linearly in c. Stepping m by a single unit from k to
k + 1 induces a catastrophic first-order transition: qP plunges discontinuously from Θ(c3/2) to
0, while the period leaps from 2k − 1 to (k + 2)(2k − 1) = b + c.
2 Universal Shadow-Invariance, Redundant-c Collapse, and Pe-
riod Rigidity
We begin by establishing three structural tools that hold independently of the cylinder dynamics
and serve as the engine behind all four phases.
Definition 2.1 (Base Two-Element Game {1, 2k}). For k ≥ 1, define g{1,2k} : Z≥0 → {0, 1, 2}
by
g{1,2k}(n) :=
{
2 if n ≡ 2k (mod 2k + 1),
(n mod (2k + 1)) mod 2 otherwise.
Theorem 2.1 (Universal Shadow-Invariance, Redundant-c Collapse, and Period Rigidity). Let
0 < 1 < b < c be integers, and denote g(n) := g{1,b,c}(n).
(a) Universal mex Shadow-Invariance: For all a, b, w ∈ Z≥0, if w ⁄= mex{a, b}, then
mex{a, b, w} = mex{a, b}. In particular, if w ∈ {a, b}, then mex{a, b, w} = mex{a, b}.
(b) +1-Shadow Pure Periodicity Criterion: Suppose g(n) = g(n − (c + 1)) holds across
the b-position wrap-around window c + 1 ≤ n ≤ c + b. Then g is purely periodic with period
dividing c + 1:
g(n + c + 1) = g(n) ∀n ≥ 0.
(c) +b-Shadow Pure Periodicity Criterion: Suppose g(n) = g(n − (b + c)) holds across
the b-position wrap-around window b + c ≤ n ≤ 2b + c − 1. Then g is purely periodic with
period dividing b + c:
g(n + b + c) = g(n) ∀n ≥ 0.
(d) Exact Redundant-c Collapse: Let b = 2k (k ≥ 1) and c > 2k. If c ≡ 1 (mod 2k + 1) or
c ≡ 2k (mod 2k + 1), then
g{1,2k,c}(n) = g{1,2k}(n) ∀n ≥ 0,
so qP = qG = 0 and pP = pG = 2k + 1.
Proof. Part (a). Set v := mex{a, b} ∈ {0, 1, 2}. By definition, every integer u ∈ {0, . . . , v − 1}
lies in {a, b} ⊆ {a, b, w}, whereas v /∈ {a, b}. Since w ⁄= v, we also have v /∈ {a, b, w}, so
mex{a, b, w} = v. If w ∈ {a, b}, then w ⁄= v automatically holds since v /∈ {a, b}. (Machine-
checked as mex3_shadow_invariant and mex3_redundant_option in Lean 4.)
Part (b). We prove g(n) = g(n − (c + 1)) for all n ≥ c + 1 by strong induction on n. The
base cases c + 1 ≤ n ≤ c + b hold by hypothesis. For n ≥ c + b + 1, write n = t(c + 1) + j with
t ≥ 1 and 0 ≤ j ≤ c. Because n − 1, n − b, n − c all lie in [0, n − 1]:
• If j = c, then n − 1 = t(c + 1) + c − 1, n − b = t(c + 1) + c − b, and n − c = t(c + 1) + 0.
By the induction hypothesis, (g(n − 1), g(n − b), g(n − c)) = (g(c − 1), g(c − b), g(0)), so
g(n) = mex{g(c − 1), g(c − b), g(0)} = g(c).
3
```

---

## Page 4

```text
• If b ≤ j ≤ c − 1, then n − 1 ≡ j − 1, n − b ≡ j − b, and n − c = (t − 1)(c + 1) + (j + 1), so by
the induction hypothesis g(n − 1) = g(j − 1), g(n − b) = g(j − b), and g(n − c) = g(j + 1).
Since j < c, the base value satisfies g(j) = mex{g(j − 1), g(j − b)}. Moreover, because 1 ∈ S,
position j + 1 has a move to j, forcing g(j + 1) ⁄= g(j). By Part (a) with w = g(j + 1),
g(n) = mex{g(j − 1), g(j − b), g(j + 1)} = mex{g(j − 1), g(j − b)} = g(j).
• If 0 ≤ j < b, then n ≥ c + b + 1 forces t ≥ 2, and all three predecessors satisfy n − c =
(t − 1)(c + 1) + j + 1 ≥ c + 2, n − b ≥ 2(c + 1) − b > c + 1, and n − 1 ≥ c + b. Thus every
predecessor lies in [c + 1, n − 1] at a shift of exactly c + 1 above the corresponding predecessor
of n − (c + 1) ≥ c + 1. By the induction hypothesis, all three option values match those of
n − (c + 1), so g(n) = g(n − (c + 1)).
Part (c). Again proceed by strong induction on n ≥ b + c, with b + c ≤ n ≤ 2b + c − 1 given
by hypothesis. For n ≥ 2b + c, write n = t(b + c) + j with t ≥ 1 and 0 ≤ j < b + c.
• If c ≤ j < b + c, then j ≥ c > b, so all three moves −1, −b, −c are legal at j itself:
g(j) = mex{g(j − 1), g(j − b), g(j − c)}. At n = t(b + c) + j, the induction hypothesis gives
g(n − 1) = g(j − 1), g(n − b) = g(j − b), and g(n − c) = g(j − c), whence g(n) = g(j).
• If b ≤ j < c, then j < c implies g(j) = mex{g(j − 1), g(j − b)}. At n = t(b + c) + j, we have
n − c = (t − 1)(b + c) + (j + b), so by the induction hypothesis g(n − 1) = g(j − 1), g(n − b) =
g(j −b), and g(n−c) = g(j +b). Since b ∈ S, position j +b has a legal move to j, guaranteeing
g(j +b) ⁄= g(j). By Part (a) with w = g(j +b), g(n) = mex{g(j −1), g(j −b), g(j +b)} = g(j).
• If 0 ≤ j < b, then n ≥ 2b + c forces t ≥ 2, and all three predecessors of n are shifts by
b + c of the predecessors of n − (b + c) ≥ b + c; hence g(n) = g(n − (b + c)) by the induction
hypothesis.
Part (d). First check directly that g{1,2k} satisfies the two-element recurrence g{1,2k}(n) =
mex{g{1,2k}(n − 1), g{1,2k}(n − 2k)} (omitting n − 2k when n < 2k) and is periodic of period
2k + 1. Now prove g{1,2k,c}(n) = g{1,2k}(n) by strong induction on n. For n < c, the move −c is
illegal and the claim is immediate. For n ≥ c, write c = u(2k + 1) + ρ with ρ ∈ {1, 2k}. Then
n − c ≡ n − ρ (mod 2k + 1), so by the induction hypothesis and (2k + 1)-periodicity of g{1,2k},
g{1,2k,c}(n − c) = g{1,2k}(n − c) = g{1,2k}(n − ρ) ∈
{
g{1,2k}(n − 1), g{1,2k}(n − 2k)
}
.
By Part (a) (redundant option), adjoining g{1,2k,c}(n − c) leaves mex unchanged, so that
g{1,2k,c}(n) = g{1,2k}(n). In one (2k + 1)-period (0, 1, 0, 1, . . . , 0, 1, 2), the binary P-indicator
has a unique adjacent pair of non-P entries at residues (2k − 1, 2k), so its minimal period is
pP = 2k + 1 = pG. (Machine-checked for all k ≥ 1, c > 2k, n ∈ N as phase3_redundant_c_collapse
in Lean 4.)
Remark 2.1. Part (c) of Theorem 2.1 is completely general: any subtraction game {1, b, c}
whose nim-sequence repeats its initial b values at [b+c, 2b+c−1] is automatically purely periodic
of period dividing b + c, without inspecting any position beyond 2b + c − 1. In Phase II below,
we verify this b-window analytically in closed form for all k ≥ 3 and m ≥ 2.
3 Complete Four-Phase Classification of S(k, m)
Fix integers k ≥ 3 and m ≥ 2, and set
b := 2k, d := 2k − 1, P2 := 2k + 1, c := md − 1 = m(2k − 1) − 1.
Divide m by P2: write m = q(2k + 1) + r with q ∈ Z≥0 and r ∈ {0, 1, . . . , 2k}. Note that when
q = 0, the constraint m ≥ 2 restricts r ≥ 2, whereas for q ≥ 1 all 2k + 1 residues 0 ≤ r ≤ 2k
occur.
4
```

---

## Page 5

```text
Figure 1: Exact periodic four-phase diagram of S(k, m) (Theorem 3.1). (a) Exact
preperiod qP (5, m) (crimson circles) and period pP = pG (blue squares) across three full cycles
modulo 2k + 1 = 11 (m = 2 . . . 34). Shaded bands mark Phase I soliton annihilation, ending at
each r = k = 5 peak in a discontinuous first-order collapse to qP = 0. (b) Complete 2D phase
partition over (k, r) for 3 ≤ k ≤ 12, 0 ≤ r ≤ 2k, showing the critical line r = k separating
Phase I (red) from Phase II (blue) and the Phase III/IV collapse boundaries r ∈ {0, 1, 2k}.
Theorem 3.1 (Complete Four-Phase Classification Modulo 2k + 1). For every k ≥ 3 and every
m = q(2k + 1) + r ≥ 2 (q ≥ 0, 0 ≤ r ≤ 2k), the exact preperiods (qP , qG) and periods (pP , pG)
of S(k, m) = {1, 2k, m(2k − 1) − 1} obey universal P-vs-G period rigidity pP = pG and fall into
four exhaustive, mutually disjoint phases:
Phase I: Soliton Annihilation (2 ≤ r ≤ k).
qP = (r − 1)q(4k2 − 1) + (r2 − 2)(2k − 1) + 2(r − 2), qG = qP + 1,
pP = pG =
{
2k − 1 = d if q = 0,
m(2k − 1) = c + 1 if q ≥ 1.
Phase II: Pure Barrier-Reset (k + 1 ≤ r ≤ 2k − 1).
qP = qG = 0, pP = pG = (m + 1)(2k − 1) = b + c.
Phase III: Redundant-c Collapse (r ∈ {0, 2k}).
qP = qG = 0, pP = pG = 2k + 1 = b + 1.
Phase IV: Pure +1-Shadow (r = 1, q ≥ 1).
qP = qG = 0, pP = pG = m(2k − 1) = c + 1.
Figure 1 displays both the sawtooth preperiod spikes across three full modulo-(2k + 1)
cycles for k = 5 and the complete 2D phase diagram over (k, r). Phase III follows imme-
diately from Theorem 2.1(d) once we check the modular congruences (machine-checked as
phase3_residue_congruences in Lean 4):
• If r = 0 (q ≥ 1), then c = q(2k + 1)(2k − 1) − 1 ≡ −1 ≡ 2k (mod 2k + 1).
• If r = 2k, then 2k(2k − 1) = (2k − 2)(2k + 1) + 2, so c = (q(2k + 1) + 2k)(2k − 1) − 1 ≡ 1
(mod 2k + 1).
Phases I, II, and IV are proved completely in Section 4 via exact cylinder-automaton evolution.
5
```

---

## Page 6

```text
4 Exact Cylinder-Automaton Soliton Annihilation and Barrier-
Reset Proof
To expose the hidden geometry of S(k, m), fold the non-negative integers onto the discrete
space-time cylinder Z≥0 × Zd of circumference d = 2k − 1:
n = td + j, t = ⌊n/d⌋ ∈ Z≥0, j = n mod d ∈ {0, 1, . . . , d − 1}.
Write Gt ∈ {0, 1, 2, 3}d for row t of the nim-sequence, Gt(j) := gS(k,m)(td + j). Because b = d + 1
and c = md − 1, the three subtraction moves act as ultra-local cylinder shifts:
n − 1 ↦−→
{
(t, j − 1) (j ≥ 1),
(t − 1, d − 1) (j = 0),
n − b ↦−→
{
(t − 1, j − 1) (j ≥ 1),
(t − 2, d − 1) (j = 0),
n − c ↦−→
{
(t − m, j + 1) (0 ≤ j ≤ d − 2),
(t − m + 1, 0) (j = d − 1).
(1)
Observe the key geometric asymmetry: −1 and −b pull from the left (j − 1), whereas −c pulls
from m rows earlier shifted one step to the right (j + 1), turning on for the first time at the
bottom-right corner n = c = (m − 1, d − 1) where n − c = (0, 0).
4.1 The Base {1, 2k} Cylinder Orbit R0, R1, . . . , R2k
Before n = c, the game evolves identically to {1, 2k}. On the width-d cylinder, td + j ≡ −2t + j
(mod 2k + 1), so the unique residue 2k (mod 2k + 1) carrying nim-value 2 walks rightward by
+2 columns per row across P2 = 2k + 1 distinct rows R0, R1, . . . , R2k:
Rτ =



(01)k−10 if τ = 0,
(10)τ −1 1 2 (01)k−1−τ 0 if 1 ≤ τ ≤ k − 1,
(10)k−11 if τ = k,
(01)s 2 (01)k−1−s if τ = k + 1 + s, 0 ≤ s ≤ k − 1.
(2)
In particular, R2k = (01)k−12, and for 0 ≤ t ≤ m − 2 (plus columns 0 ≤ j ≤ d − 2 of row
t = m − 1), we have Gt = Rt mod (2k+1).
Theorem 4.1 (Exact Cylinder-Automaton Soliton Annihilation and Barrier-Reset). Let k ≥ 3
and m = q(2k + 1) + r ≥ 2 (0 ≤ r ≤ 2k).
(a) Phase I Shockwave Cascade (2 ≤ r ≤ k): For each epoch e ∈ {1, 2, . . . , r − 1}, define
the shockwave row index se := e(m + 1) − 1. Then:
(i) Row s1 = m equals the exact shockwave word
W1 =
{
(23)k−10 if r = k,
(32)r−1(01)k−r0 if 2 ≤ r ≤ k − 1,
and for every subsequent epoch 2 ≤ e ≤ r − 1, row se equals the shrunk soliton word
We = (10)e−2 1 (23)r−e 2 (01)k−r0,
whose {2, 3}-soliton width 2(r − e) + 1 decreases by exactly 2 at every epoch.
6
```

---

## Page 7

```text
(ii) For every epoch 1 ≤ e ≤ r − 2 and every q ≥ 0, the m quiet rows Gse+u (1 ≤ u ≤ m)
between We and We+1 obey the exact unified orbit law
Gse+u =
{
R(e+u−1) mod (2k+1) if 1 ≤ u ≤ m − e,
Rr−1 if m − e + 1 ≤ u ≤ m,
with the single harmless entry modification Gs1+1(1) = 3 (replacing 2 in R1) when
e = 1, r = k, u = 1; thus each quiet block traverses m − e = q(2k + 1) + (r − e)
consecutive base-orbit rows starting at Re and then stalls on Rr−1 for e additional rows
(yielding e + 1 consecutive copies of Rr−1 ending at row se+1 − 1).
(iii) Zero-Residual Annihilation and Exact Periodic Attractor: At the final shock-
wave e = r − 1, one has Wr−1 = (10)r−31 2 3 2 (01)k−r0 for r ≥ 3 (and W1 = 32(01)k−20
for r = 2, where row m − 1 already ends in 2 ⁄= 0). For every 2 ≤ r ≤ k, starting at row
sr−1 + 1 the nim-sequence locks permanently onto an exact periodic attractor:
• if q = 0, Gsr−1+u = Rr−1 for all u ≥ 1 (period d = 2k − 1);
• if q ≥ 1, writing u0 := ((u − 1) mod m) + 1 ∈ {1, . . . , m},
Gsr−1+u =
{
R(r−1+u0−1) mod (2k+1) if 1 ≤ u0 ≤ q(2k + 1),
Rr−1 if q(2k + 1) + 1 ≤ u0 ≤ m,
an exact m-row cycle (period md = c + 1) comprising q(2k + 1) − 1 rotating base rows
and a unique contiguous stalled block of r + 1 consecutive copies of Rr−1 (wrapping
from u0 = q(2k + 1) + 1, . . . , m into u0 = 1).
Its final mismatch with the shifted attractor occurs at column 2r − 5 for PS (interpreted
modulo d as (s1 − 1, d − 1) when r = 2) and at column 2r − 4 for gS , yielding
qP = sr−1d + 2(r − 2), qG = qP + 1.
(b) Phase II Exact Reset Barrier (k+1 ≤ r ≤ 2k−1): Writing s := r−k−1 ∈ {0, . . . , k−2},
row m − 1 equals Rk+s with zero modification at n = c; row m equals the exact barrier word
Wreset(k, s) := (01)s(23)k−1−s2;
and rows m + 1, m + 2 reset identically to R0, R1. By Theorem 2.1(c), gS(k,m) is purely
periodic of minimal period pP = pG = (m + 1)d = b + c.
(c) Phase IV Single-Row Freeze (r = 1, q ≥ 1): Row m − 2 equals R2k = (01)k−12;
row m − 1 freezes at n = c = (m − 1, d − 1) from R0 = (01)k−10 into a second copy of
R2k = (01)k−12; and rows m, m + 1 reset identically to R0, R1. By Theorem 2.1(b), gS(k,m)
is purely periodic of minimal period pP = pG = md = c + 1.
Proof. We verify each phase by direct, column-by-column evaluation of the cylinder recur-
rence (1).
Proof of Part (c) (Phase IV, r = 1, q ≥ 1). Since m = q(2k + 1) + 1, before n = c we have
Gm−2 = R2k = (01)k−12 and Gm−1(j) = R0(j) for 0 ≤ j ≤ d − 2 (ending in Gm−1(d − 2) = 1,
with Gm−2(d − 2) = 1). At n = c = (m − 1, d − 1), the three options via (1) are Gm−1(d − 2) = 1,
Gm−2(d − 2) = 1, and G0(0) = 0, so Gm−1(d − 1) = mex{1, 1, 0} = 2. Thus row m − 1
equals R2k = (01)k−12. Now compute row m (which is indices [c + 1, c + d]) from left to right,
remembering G0(j + 1) = (1, 0, 1, 0, . . . , 1, 0) for 0 ≤ j ≤ d − 2 and G1(0) = 1 for j = d − 1:
• At (m, 0): options are Gm−1(d − 1) = 2, Gm−2(d − 1) = 2, and G0(1) = 1, giving
mex{2, 2, 1} = 0 = R0(0).
7
```

---

## Page 8

```text
Figure 2: Exact 2D cylinder space-time automaton for k = 5 (b = 10, d = 9; Theo-
rem 4.1). (a) Phase I critical game S(5, 5) = {1, 10, 44} (q = 0, r = 5): four shockwaves
W1, W2, W3, W4 occur at rows se = 6e − 1 ∈ {5, 11, 17, 23} (dashed lines), shrinking the or-
ange/red {2, 3}-soliton width by 2 per epoch until zero-residual annihilation at row 23, columns
5, 6 (yellow circles: n = 212 gives last P-mismatch 2 vs. 0 =⇒ qP = 213; n = 213 gives last G-
mismatch 3 vs. 1 =⇒ qG = 214), locking thereafter into the period-9 attractor R4 = 101010120.
(b) Phase II supercritical game S(5, 6) = {1, 10, 53} (q = 0, r = 6, s = 0): row 6 forms the exact
reset barrier Wreset(5, 0) = (23)42 (solid lines), snapping row 7 back to R0 = (01)40 for pure
periodicity qP = qG = 0, p = 7 × 9 = 63 = b + c.
• For j = 1, . . . , d−2: by induction on j, Gm(j −1) = R0(j −1) = (j −1) mod 2, Gm−1(j −1) =
R2k(j − 1) = (j − 1) mod 2, and G0(j + 1) = (j + 1) mod 2 = (j − 1) mod 2. Consequently,
when j is odd all three options equal 0 (giving mex{0} = 1 = R0(j)), and when j is even all
three options equal 1 (giving mex{1} = 0 = R0(j)).
• At (m, d − 1) (even): Gm(d − 2) = 1, Gm−1(d − 2) = 1, and G1(0) = 1, giving mex{1} = 0 =
R0(d − 1).
Hence Gm = R0 = G0 identically! Next, compute (m + 1, 0) (which is n = c + d + 1 = c + b,
completing the entire b-position wrap-around window [c + 1, c + b]): options are Gm(d − 1) = 0,
Gm−1(d − 1) = 2, and G1(1) = 2, giving mex{0, 2, 2} = 1 = R1(0) = G1(0). By Theorem 2.1(b),
gS(k,m) is purely periodic with period dividing c + 1 = md. To prove exact 1D minimality
pP = md = c + 1 (ruling out every proper divisor of md, whether divisible by d or not), track
the indices of consecutive non-P pairs (PS (n), PS (n + 1)) = (0, 0) in the 1D binary string PS :
throughout the base {1, 2k} orbit on [0, (m − 1)d − 1], consecutive (0, 0)-pairs occur at exact 1D
spacing P2 = 2k + 1 (at residues (2k − 1, 2k) mod (2k + 1)). Freezing row m − 1 into a second
copy of R2k = (01)k−12 places the (0, 0)-pair of row m − 2 at ((m − 2)d + d − 2, (m − 2)d + d − 1)
and the next (0, 0)-pair at ((m − 1)d + d − 2, (m − 1)d + d − 1)—an exact 1D separation of
d = 2k − 1 < 2k + 1, followed again by spacing 2k + 1 into the next cycle. Because this unique
d-spaced (0, 0)-pair signature occurs exactly once per md positions in the 1D sequence PS , no
proper divisor of md can be a period of PS ; hence pP = pG = md = c + 1.
Proof of Part (b) (Phase II, k + 1 ≤ r ≤ 2k − 1, s := r − k − 1 ∈ {0, . . . , k − 2}). Before
n = c, row m − 1 has residue r − 1 = k + s ∈ {k, . . . , 2k − 2}, so by (2), Gm−1 ends in (0, 1) at
columns (d − 2, d − 1), and Gm−2 = Rk+s−1 has Gm−2(d − 2) = 0 (if s ≥ 1) or 2 (if s = 0, where
Rk−1(d − 2) = 2). In both cases, at n = c = (m − 1, d − 1) the options are Gm−1(d − 2) = 0,
Gm−2(d − 2) ∈ {0, 2}, and G0(0) = 0, whose mex is 1 = Rk+s(d − 1). Thus row m − 1 is
8
```

---

## Page 9

```text
completely unmodified!
Now evaluate row m from left to right against G0(j + 1) = (1, 0, 1, . . . , 1, 0) (0 ≤ j ≤ d − 2)
and G1(0) = 1 (j = d − 1):
• Prefix 0 ≤ j ≤ 2s − 1 (empty if s = 0): Here Gm−1 = (01)s−12(01)k−s (for s ≥ 1) has
Gm−1(d−1) = 1, Gm−2(d−1) = 1, and G0(1) = 1, so Gm(0) = mex{1, 1, 1} = 0. Inductively
for 1 ≤ j ≤ 2s − 1, Gm−1(j − 1) = (j − 1) mod 2 (for j ≤ 2s − 2) or 2 (at j = 2s − 1),
Gm(j − 1) = (j − 1) mod 2, and G0(j + 1) = (j − 1) mod 2; thus Gm(j) = j mod 2, yielding
(01)s.
• Barrier onset at j = 2s: If s = 0, options are Gm−1(d − 1) = 1, Gm−2(d − 1) = 0 (Rk−1(d −
1) = 0), and G0(1) = 1, giving mex{1, 0, 1} = 2. If s ≥ 1, options are Gm(2s − 1) = 1,
Gm−1(2s − 1) = 0, and G0(2s + 1) = 1 (since 2s + 1 ≤ 2k − 3), giving mex{1, 0, 1} = 2.
• Barrier propagation 2s < j ≤ d − 1: From (2), row Gm−1 = Rk+s satisfies Gm−1(2s + 2i) = 1
and Gm−1(2s + 2i + 1) = 0 for all 0 ≤ i ≤ k − 2 − s (for s = 0, Rk = (10)k−11; for s ≥ 1,
Rk+s = (01)s−12(01)k−s has 2 at column 2s − 2, 0 at column 2s − 1, and (10) beginning at
column 2s). Inductively, at j = 2s + 2i + 1, the options are Gm(j − 1) = 2, Gm−1(j − 1) = 1,
and G0(j +1) = 0, yielding mex{2, 1, 0} = 3; at j = 2s+2i+2, the options are Gm(j −1) = 3,
Gm−1(j − 1) = 0, and G0(j + 1) = 1 (or G1(0) = 1 when j = d − 1), yielding mex{3, 0, 1} = 2.
Therefore row m equals Wreset(k, s) = (01)s(23)k−1−s2 identically!
Now verify the b-position wrap-around window [b + c, 2b + c − 1] (which is row m + 1 plus
(m + 2, 0)):
• At (m+1, 0): options are Gm(d−1) = 2, Gm−1(d−1) = 1, and G1(1) = 2 (R1 = 12(01)k−20),
giving mex{2, 1, 2} = 0 = R0(0).
• For 1 ≤ j ≤ d − 2: Gm(j − 1) ∈ {0, 2} (if j − 1 is even) or {1, 3} (if j − 1 is odd),
Gm+1(j − 1) = (j − 1) mod 2, and G1(j + 1) = (j − 1) mod 2 (note R1(2) = 0, R1(3) =
1, . . . , R1(d − 1) = 0, matching (j − 1) mod 2 for every 1 ≤ j ≤ d − 2!). Thus for odd j,
all three options lie in {0, 2} =⇒ mex = 1 = R0(j); for even j, all three options lie in
{1, 3} =⇒ mex = 0 = R0(j).
• At (m + 1, d − 1) (even): options are Gm+1(d − 2) = 1, Gm(d − 2) = 3, and G2(0) = 1, giving
mex{1, 3, 1} = 0 = R0(d − 1).
• Finally at (m + 2, 0) (index 2b + c − 1): options are Gm+1(d − 1) = 0, Gm(d − 1) = 2, and
G2(1) = 0 (R2 = 1012 . . . ), giving mex{0, 2, 0} = 1 = R1(0).
By Theorem 2.1(c), gS(k,m) is purely periodic of period dividing (m + 1)d = b + c. Moreover,
Wreset(k, s) contains a contiguous run of 2(k − 1 − s) + 1 ≥ 3 consecutive non-P entries (all
≥ 2), whereas every base row Rτ contains at most two consecutive non-P entries; hence this
run appears once every m + 1 rows, forcing minimal P-period pP = pG = (m + 1)d = b + c.
Proof of Part (a) (Phase I, 2 ≤ r ≤ k). We trace the exact induction over epochs e =
1, 2, . . . , r − 1.
Epoch e = 1 (row s1 = m). Row m − 1 has residue r − 1 ∈ {1, . . . , k − 1}, so before n = c it
equals Rr−1 = (10)r−212(01)k−r0. At n = c = (m − 1, d − 1), G0(0) = 0:
• If r = k, then Gm−1(d − 2) = 2 and Gm−2(d − 2) = 1, so Gm−1(d − 1) = mex{2, 1, 0} = 3.
Then at (m, 0), options are Gm−1(d − 1) = 3, Gm−2(d − 1) = 0, and G0(1) = 1, giving
Gm(0) = 2. Scanning rightward against Gm−1 = (10)k−2123 and G0(j + 1) = (10)k−11: at
odd j ≤ 2k − 3, options are (2, 1, 0) ↦→ 3; at even j ≤ 2k − 4, options are (3, 0, 1) ↦→ 2; at
j = 2k − 2 = d − 1, options are Gm(d − 2) = 3, Gm−1(d − 2) = 2, G1(0) = 1 ↦→ 0. Thus
Gm = (23)k−10 = W1.
9
```

---

## Page 10

```text
• If 2 ≤ r ≤ k−1, then Gm−1(d−2) = 1 and Gm−2(d−2) = 1, so Gm−1(d−1) = mex{1, 1, 0} =
2. At (m, 0), options are Gm−1(d−1) = 2, Gm−2(d−1) = 0, and G0(1) = 1, giving Gm(0) = 3.
Scanning rightward: for 0 ≤ j ≤ 2r−3, the alternating (3, 2) wave propagates until j = 2r−2,
where Gm(2r − 3) = 2, Gm−1(2r − 3) = 2 (the ‘2’ of Rr−1!), and G0(2r − 1) = 1, giving
mex{2, 2, 1} = 0. The tail 2r − 1 ≤ j ≤ d − 1 then matches (01)k−r0 verbatim. Thus
Gm = (32)r−1(01)k−r0 = W1.
In row m + 1: at col 0, options are Gm(d − 1) = 0, Gm−1(d − 1) ∈ {2, 3}, and G1(1) = 2, giving
1 = R1(0); at col 1, options are 1, Gm(0) ∈ {2, 3}, and G1(2) = 0, giving 3 (if r = k) or 2 (if
r < k); for j ≥ 2, the row matches (01)k−20. Thus row m + 1 equals R1 (with the harmless
‘2’→‘3’ at col 1 when r = k, which vanishes by row m + 2 = R2!).
Unified Column-by-Column Induction for Quiet Blocks (1 ≤ e ≤ r − 2, All q ≥ 0) and
Soliton Width Reduction by −2. Define s0 := −1, so that row s0 + u = u − 1 for 1 ≤ u ≤ m
runs over the base block G0, . . . , Gm−1 (with Gm−1 modified only at column d − 1). Note the
fundamental row-shift identity: for every epoch e ≥ 1 and every u ≥ 1,
(se + u) − m = e(m + 1) − 1 + u − m = (e − 1)(m + 1) − 1 + (u + 1) = se−1 + (u + 1).
Thus row t = se+u always draws its −c options from row se−1+u+1—precisely one step ahead in
the preceding epoch! We establish the quiet-block formula and shockwave We+1 simultaneously
by induction on e ∈ {1, . . . , r − 2}:
1. Rotating base segment (1 ≤ u ≤ m − e): At u = 1, Gse = We ends in 0, Gse−1 = Rr−1 ends
in 0 (or 2, 3 when e = 1), and Gse−1+2 equals Re (since for e ≥ 2, u + 1 = 2 ≤ m − (e − 1) by
m ≥ r ≥ e + 2; for e = 1, G1 = R1). Evaluating row se + 1 against We and Gse−1+2 = Re
yields Gse+1 = Re identically (with the single harmless perturbation Gs1+1(1) = 3 when
e = 1, r = k, which leaves row s1 + 2 = R2 untouched because 3 ⁄= 0 = R2(2), and
leaves row s2 + 1 = R2 untouched because at column 0 it supplies 3 ⁄= 1 = R2(0)). For
each 2 ≤ u ≤ m − e, set τ := (e + u − 1) mod (2k + 1). By the induction hypotheses
on epoch e − 1 and on u − 1, we have Gt−1 = R(τ −1) mod P2 , Gt−2 = R(τ −2) mod P2 (so
the two-element {1, 2k} recurrence produces Rτ at every column 0 ≤ j ≤ d − 1), while
Gt−m = Gse−1+u+1 = Rτ itself (note u + 1 ≤ m − (e − 1))! Because −c reads Rτ (j + 1)
for 0 ≤ j ≤ d − 2 and R(τ +1) mod P2 (0) for j = d − 1, and because 1 ∈ S ensures every
adjacent pair in the {1, 2k} nim-sequence is distinct, the −c option differs from Rτ (j) at
every column 0 ≤ j ≤ d − 1. By Theorem 2.1(a), Gse+u = Rτ verbatim! Notice that at
u = m − e, τ = (e + q(2k + 1) + r − e − 1) mod (2k + 1) = r − 1, so row se + m − e equals
Rr−1.
2. The Rr−1 Pinning Switch (m−e+1 ≤ u ≤ m): Suppose Gt−1 = Rr−1 = (10)r−21 2 (01)k−r0,
Gt−2 ∈ {Rr−2, Rr−1} (both end in 0), and H := Gt−m satisfies H(j + 1) ⁄= Rr−1(j) for
0 ≤ j ≤ 2r − 4 and 2r − 1 ≤ j ≤ d − 1, with Gt−m+1(0) = 1. Evaluating Gt column by
column:
• Columns 0 . . . 2r − 4 match (10)r−21 identically by Theorem 2.1(a).
• At column j = 2r − 3, the left and upper-left options are Gt(2r − 4) = 1 and Gt−1(2r −
4) = 1, while −c reads H(2r − 2). Whenever H(2r − 2) = 0, we obtain Gt(2r − 3) =
mex{1, 1, 0} = 2, followed at column 2r − 2 by Gt(2r − 2) = mex{2, 2, H(2r − 1)} = 0
(since H(2r − 1) = 1 for r < k, or Gt−m+1(0) = 1 for r = k), and the remaining tail
2r − 1 ≤ j ≤ d − 1 matches (01)k−r0 by Theorem 2.1(a); thus Gt = Rr−1 is pinned
identically!
• Conversely, whenever H(2r − 2) = 1 (which holds for H = Rr, since Rr = (10)r−11 2 . . .
for r < k and Rk = (10)k−11 for r = k both have entry 1 at column 2r − 2), we obtain
Gt(2r − 3) = mex{1, 1, 1} = 0, unpinning the ‘2’ so that Gt = Rr resumes the base orbit!
10
```

---

## Page 11

```text
For m − e + 1 ≤ u ≤ m − 1, row t − m = se−1 + u + 1 lies in the stalled Rr−1 tail of epoch
e − 1, so H = Rr−1 satisfies H(2r − 2) = 0; at u = m, t − m = se−1 + m + 1 = se, so H = We
also satisfies We(2r − 2) = 0 (since We ends in (01)k−r0 starting at column 2r − 2, or 0 at
d − 1 = 2k − 2 when r = k), its shifted entries We(j + 1) are disjoint from Rr−1(j) for all
j ⁄= 2r − 3, and Gse+1(0) = Re(0) = 1. Hence all e rows u = m − e + 1, . . . , m are pinned
identically to Gse+u = Rr−1!
3. Shockwave ignition We+1 at t = se+1 = se + m + 1: Here Gt−1 = Gt−2 = Rr−1 (or
Gt−2 = Rr−2 when e = 1, m = r = 2), while t − m = se + 1 carries H = Gse+1 = Re =
(10)e−11 2 (01)k−1−e0 (with H(1) = 3 if e = 1, r = k, which still satisfies H(1) ⁄= 1). Observe
that the ‘2’ of Re sits at column 2e − 1, immediately followed by Re(2e) = 0 and (10)r−1−e
through column 2r − 2. Evaluating Gse+1 column by column against H(j + 1):
• Columns 0 . . . 2e − 3: H(j + 1) = (01)e−1 is entrywise disjoint from Rr−1(0 . . . 2e − 3) =
(10)e−1, so Gse+1 (0 . . . 2e − 3) = (10)e−1 by Theorem 2.1(a).
• Column j = 2e − 2: H(2e − 1) ∈ {2, 3} ⁄= 1 = Rr−1(2e − 2), so Gse+1 (2e − 2) = 1.
• Ignition at column j = 2e − 1: Gse+1 (2e − 2) = 1, Gse+1−1(2e − 2) = 1, and H(2e) = 0,
giving Gse+1 (2e − 1) = mex{1, 1, 0} = 2.
• Propagation 2e ≤ j ≤ 2r − 3: Inductively, at even j = 2e + 2i (0 ≤ i ≤ r − e − 2), options
are (2, 0, 1) ↦→ 3; at odd j = 2e + 2i + 1, options are (3, 1, 0) ↦→ 2, terminating with 2 at
column 2r − 3.
• Termination at column j = 2r − 2 and tail: Gse+1 (2r − 3) = 2, Gse+1−1(2r − 3) = 2 (the
‘2’ of Rr−1), and H(2r − 1) = 1 (or Gse+2(0) = 1 when r = k), giving mex{2, 2, 1} = 0,
after which the remaining tail 2r − 1 ≤ j ≤ d − 1 matches (01)k−r0 by Theorem 2.1(a).
Therefore Gse+1 = (10)e−1 1 (23)r−(e+1) 2 (01)k−r0 = We+1, completing the epoch induction
and proving that the {2, 3}-soliton width shrinks by exactly 2 per epoch.
Zero-Residual Annihilation and Periodic Attractor Locking (t ≥ sr−1 + 1, All q ≥ 0). At the
final shockwave sr−1 = (r − 1)(m + 1) − 1, for r ≥ 3 the soliton word has shrunk to
Wr−1 = (10)r−3 1 2 3 2 (01)k−r0,
where column 2r − 3 already agrees with Rr−1 = (10)r−2 1 2 (01)k−r0 (both equal 2), so Wr−1
differs from Rr−1 solely at columns j = 2r − 5 (value 2 vs. 0) and j = 2r − 4 (value 3 vs. 1).
Computing the next m rows t = sr−1 + u (1 ≤ u ≤ m) by the exact same rotating-plus-pinning
induction above:
• For q = 0 (m = r), m−(r −1) = 1, so u = 1 gives Gsr−1+1 = Rr−1, and u = 2, . . . , m−1 stay
pinned at Rr−1 against Rr−1. At u = m (t = sr−1+m, so t−m = sr−1 = Wr−1), Wr−1 shifted
left by 1 injects 2 into column 2r−6 (where Rr−1 has 1) and 3 into column 2r−5 (where Rr−1
has 0). Since 2 ⁄= 1 and 3 ⁄= 0, Theorem 2.1(a) (soliton_annihilation_zero_residual in
Lean 4) gives
mex{a, b, 2} = 1 (when mex{a, b} = 1), mex{a, b, 3} = 0 (when mex{a, b} = 0),
while Wr−1(2r − 2) = 0 pins column 2r − 3 to 2; thus Gsr−1+m = Rr−1 with zero residual!
Thereafter at t = sr−1 + m + 1, t − m = sr−1 + 1 now carries H = Rr−1 (no longer Re
with e ≤ r − 2!), which satisfies H(2r − 2) = 0 and pins Gsr−1+m+1 = Rr−1. By induction,
Gt = Rr−1 for every t ≥ sr−1 + 1, locking exact period d = 2k − 1.
• For q ≥ 1, the first q(2k + 1) = m − r steps u = 1, . . . , q(2k + 1) traverse q full base orbits
Rr−1, Rr, . . . , R2k, R0, . . . , Rr−2 by Step 1 (the rotating segment), followed by r pinned rows
u = q(2k + 1) + 1, . . . , m all equal to Rr−1 (with u = m passing through H = Wr−1
11
```

---

## Page 12

```text
with zero residual via soliton_annihilation_zero_residual, just as for q = 0). Then
at t = sr−1 + m + 1 (u = m + 1), H = Gsr−1+1 = Rr−1 has H(2r − 2) = 0, pinning
Gsr−1+m+1 = Rr−1 = Gsr−1+1; and at t = sr−1 + m + 2 (u = m + 2), H = Gsr−1+2 = Rr
has H(2r − 2) = 1, unpinning Gsr−1+m+2 = Rr = Gsr−1+2! Because every subsequent
row t = sr−1 + u (u > m) reads H = Gt−m from the exact same periodic m-row template
(rotating rows read themselves shifted by +1, pinned rows read H = Rr−1, and the unpinning
transition reads H = Rr), induction locks Gt+m = Gt for all t ≥ sr−1 +1, giving exact period
md = c + 1.
Reading off the exact last mismatches at row sr−1:
• For r ≥ 3, column 2r − 5 has Wr−1(2r − 5) = 2 ⁄= 0 = Rr−1(2r − 5) (a P-mismatch!) while
column 2r − 4 has Wr−1(2r − 4) = 3 ⁄= 1 = Rr−1(2r − 4) (a G-mismatch, both non-P!), and
all indices n > sr−1d + (2r − 4) agree with the periodic attractor (since for both q = 0 and
q ≥ 1, row sr−1 + m equals Rr−1!). Thus
qP = sr−1d + (2r − 5) + 1 = sr−1d + 2(r − 2), qG = sr−1d + (2r − 4) + 1 = qP + 1.
• For r = 2, s1 = m: row m − 1 has (m − 1, d − 1) = 2 ⁄= 0 (last P-mismatch against
row 2m − 1 = R1 at n = md − 1 = s1d − 1), and row m has (m, 0) = 3 ⁄= 1 (last G-
mismatch against row 2m = R1 at n = md = s1d), giving qP = md = s1d + 2(2 − 2) and
qG = qP + 1—the exact same formula!
Expanding sr−1d+2(r −2) with sr−1 = (r −1)(q(2k +1)+r +1)−1 and (2k +1)(2k −1) = 4k2 −1
yields
qP = (r − 1)q(4k2 − 1) + (r2 − 2)(2k − 1) + 2(r − 2),
machine-checked identically as phase1_preperiod_epoch_identity in Lean 4. Finally, to ver-
ify 1D P-period minimality (pP = pG): in the q = 0 attractor Rr−1, the unique non-P pair
(1, 2) at columns (2r − 4, 2r − 3) forces minimal P-period pP = d = pG; for q ≥ 1, in the m-row
periodic cycle, the unique contiguous stalled block of r + 1 ≥ 3 consecutive copies of Rr−1
creates a unique run of r + 1 consecutive (0, 0)-pairs in PS separated by 1D distance d = 2k − 1
(whereas every rotating transition Rτ → Rτ +1 separates consecutive (0, 0)-pairs by 2k + 1),
which appears once per md positions and therefore rules out every proper divisor of md, forcing
pP = md = c + 1 = pG.
5 Superlinear Θ(c3/2) Preperiod Explosion, Catastrophic Transi-
tion, and Arbitrary Linear Slopes
Theorem 3.1 yields sharp extremal consequences for the preperiod-versus-move-size problem in
subtraction games [1, 7].
Theorem 5.1 (Superlinear Θ(c3/2) Explosion, Catastrophic First-Order Transition, and Arbi-
trary-Slope Scaling). Let k ≥ 3 and S(k, m) = {1, 2k, m(2k − 1) − 1}.
(a) Critical Diagonal Cubic Explosion (q = 0, r = k): Along m = k, where c = 2k2 −k −1,
qP = 2k3 − k2 − 2k − 2, qG = 2k3 − k2 − 2k − 1, pP = pG = 2k − 1.
As k → ∞,
qP = 1√ 2 c3/2 + 1 4 c + O(c1/2), qP pP = k2 − 2 + 2(k − 2) 2k − 1 = 1 2 c + O(c1/2).
12
```

---

## Page 13

```text
Figure 3: Superlinear Θ(c3/2) preperiod explosion and arbitrary-slope linear scaling
(Theorem 5.1). (a) Log-log scaling along the critical diagonal q = 0, r = k (k = 3 . . . 18, up to
c = 629, qP = 11,302): exact qP (crimson circles) sits strictly above (1/
√
2) c3/2 (dashed grey)
for all k ≥ 5, while qP /pP (orange triangles) grows as Θ(c) and pP = 2k −1 (blue squares) grows
only as Θ(c1/2). (b) Fixed-k arbitrary-slope rays m = q(2k + 1) + k (k ∈ {3, 4, 5, 6}, q = 0 . . . 6)
converging monotonically from above to exact integer slopes qP /c → k − 1.
Moreover, for EVERY integer k ≥ 5, the strict superlinear lower barrier
2q2 P > c3 ⇐⇒ qP > 1√ 2 c3/2
holds unconditionally.
(b) Catastrophic First-Order Phase Transition (m = k → k + 1): Increasing m by 1
across the critical boundary r = k → k + 1 increases c by 2k − 1 = Θ(c1/2), yet drops the
preperiod discontinuously from qP = 2k3 −k2 −2k −2 = Θ(c3/2) to qP = 0, while multiplying
the period by k + 2 = Θ(c1/2) from p = 2k − 1 to p = (k + 2)(2k − 1) = b + c.
(c) Exact Arbitrary-Slope Linear Scaling (k fixed, r = k, q → ∞): Along the ray
m = q(2k + 1) + k (q ≥ 0), qP exceeds (k − 1)c by a q-independent constant:
qP − (k − 1)c = (k − 2)(2k − 1) + 3k − 5 (∀q ≥ 0),
yielding limq→∞ qP /c = k − 1 for every integer k ≥ 3.
Proof. Part (a). Substituting q = 0, r = k into Theorem 3.1 gives qP = (k2 − 2)(2k − 1) + 2(k −
2) = 2k3−k2−2k−2 and c = k(2k−1)−1 = 2k2−k−1 (Lean: phase1_diagonal_cubic_identity).
To prove 2q2 P > c3 for all k ≥ 5, write k = t + 5 with t ≥ 0. Direct polynomial expansion
yields the exact positive-coeﬀicient Horner identity (Lean: superlinear_poly_diff_horner and
phase1_superlinear_c32_bound):
2q2 P − c3 = 5554 + t ( 7224 + t ( 3528 + t ( 821 + t(92 + 4t) ))) > 0 (∀t ≥ 0).
Since c = 2(k − 1 4 )2 − 9 8 , solving for k = √ c/2 + 1 4 + O(c−1/2) yields qP = 1√ 2 c3/2 + 1 4 c + O(c1/2)
and qP /pP = k2 − 2 + 2(k−2) 2k−1 = 1 2 c + O(c1/2).
Part (b). Immediate from Theorem 3.1: m = k is Phase I (q = 0, r = k), whereas m = k + 1
is Phase II (q = 0, r = k + 1) with b + c = 2k + (k + 1)(2k − 1) − 1 = (k + 2)(2k − 1) (Lean:
phase1_to_phase2_catastrophic_jump).
13
```

---

## Page 14

```text
Table 1: Complete two-cycle four-phase verification for k = 5 (b = 10, d = 9, P2 = 11, m =
2 . . . 23, S(5, m) = {1, 10, 9m − 1}). Every value matches both Theorem 3.1 and direct exact
mex recurrence.
m q r c Ph. qP qG p m q r c Ph. qP qG p
2 0 2 17 I 18 19 9 13 1 2 116 I 117 118 117
3 0 3 26 I 65 66 9 14 1 3 125 I 263 264 126
4 0 4 35 I 130 131 9 15 1 4 134 I 427 428 135
5 0 5 44 I 213 214 9 16 1 5 143 I 609 610 144
6 0 6 53 II 0 0 63 17 1 6 152 II 0 0 162
7 0 7 62 II 0 0 72 18 1 7 161 II 0 0 171
8 0 8 71 II 0 0 81 19 1 8 170 II 0 0 180
9 0 9 80 II 0 0 90 20 1 9 179 II 0 0 189
10 0 10 89 III 0 0 11 21 1 10 188 III 0 0 11
11 1 0 98 III 0 0 11 22 2 0 197 III 0 0 11
12 1 1 107 IV 0 0 108 23 2 1 206 IV 0 0 207
Part (c). At r = k, c = q(4k2 − 1) + k(2k − 1) − 1, while qP = (k − 1)q(4k2 − 1) + (k2 −
2)(2k − 1) + 2(k − 2). Subtracting (k − 1)c cancels the q-linear term identically, leaving
qP − (k − 1)c = (k2 − 2 − (k2 − k))(2k − 1) + 2(k − 2) + (k − 1) = (k − 2)(2k − 1) + 3k − 5,
machine-checked as phase1_arbitrary_slope_exact in Lean 4. Dividing by c = Θ(q) gives
limq→∞ qP /c = k − 1.
6 Exhaustive Computational Verification and Lean 4.36.0 Cer-
tification
6.1 Exhaustive Exact Verification Across 432 Games and Automaton Words
The standalone script src/python/verify_subtraction_soliton.py directly evaluates gS(k,m)(n)
and PS(k,m)(n) from the raw mex recurrence with pure integer arithmetic (zero floating-point
approximations in any predicate) and extracts exact minimal preperiods and periods via hash-
indexed c-window detection followed by backward trimming and proper-divisor minimality
checks. Every check passed with zero mismatches:
1. Exhaustive 4-Phase Grid (3 ≤ k ≤ 10, 0 ≤ q ≤ 3, all 0 ≤ r ≤ 2k with m ≥ 2): 432
games verified (Phase I: 176, Phase II: 176, Phase III: 56, Phase IV: 24; up to c = 1,576,
qP = 12,651), confirming Theorem 3.1 and pP = pG with 0 mismatches.
2. Character-by-Character Automaton Words and Unified Quiet/Attractor Orbits
(3 ≤ k ≤ 9, q ∈ {0, 1, 2}): 238 Phase I shockwave rows We, 70 Phase II reset
barriers Wreset(k, s) (plus exact reset Gm+1 = R0), and 249 complete Phase I quiet
and post-annihilation periodic-attractor blocks matched Theorem 4.1 verbatim with
0 mismatches.
3. Critical Diagonal Explosion and Catastrophic Drop (3 ≤ k ≤ 18): Verified exact
recurrence on both sides of the critical transition m = k → k + 1 through k = 18 (c = 629,
qP = 11,302, p = 35, dropping to qP = 0, p = 700 at c = 664).
6.2 Standalone Lean 4.36.0 Formalization and Artifact Integrity
The standalone module src/lean/SubtractionSolitonCore.lean compiles cleanly under Lean 4.36.0
with -DwarningAsError=true and zero external dependencies (zero Mathlib, zero sorry, zero grind,
14
```

---

## Page 15

```text
Table 2: Critical diagonal cubic explosion (m = k: ccrit = 2k2 − k − 1, qP = 2k3 − k2 − 2k − 2,
pcrit = 2k −1) and catastrophic first-order transition to Phase II (m = k +1: csup = ccrit +2k −1,
qP = 0, psup = (k + 2)(2k − 1)) verified directly from the exact mex recurrence. Note qP /c3/2 crit >
1/
√
2 ≈ 0.70711 for every k ≥ 5 (and even k = 4, while strictly proved algebraically for all
k ≥ 5).
k b ccrit qcrit P qcrit G pcrit qP /c3/2 crit qP /pcrit csup psup (qP = 0)
3 6 14 37 38 5 0.70633 7.40 19 25
4 8 27 102 103 7 0.72703 14.57 34 42
5 10 44 213 214 9 0.72979 23.67 53 63
6 12 65 382 383 11 0.72894 34.73 76 88
8 16 119 942 943 15 0.72566 62.80 134 150
10 20 189 1,878 1,879 19 0.72277 98.84 208 228
12 24 275 3,286 3,287 23 0.72056 142.87 298 322
14 28 377 5,262 5,263 27 0.71885 194.89 404 432
16 32 495 7,902 7,903 31 0.71751 254.90 526 558
18 36 629 11,302 11,303 35 0.71644 322.91 664 700
zero custom axioms). It contains 38 declarations (14 public theorems, 8 public defini-
tions, 16 private helpers):
• Universal mex and Shadow-Invariance Core: mex3_shadow_invariant, mex3_redundant_option,
soliton_annihilation_zero_residual, shadow_period_congruences.
• Complete Phase III Collapse (All k ≥ 1, c > 2k, n ∈ N): sg2Even_periodic,
phase3_redundant_c_collapse, phase3_residue_congruences.
• Exact Phase I Preperiod, Cubic Explosion, and Catastrophic Jump:
phase1_preperiod_epoch_identity, phase1_diagonal_cubic_identity, phase1_superlinear_c32_bound
(2q2 P > c3 for all k ≥ 5 via certified polynomial arithmetic evalPoly/polyMul),
phase1_to_phase2_catastrophic_jump, phase1_arbitrary_slope_exact.
• Soundness and Kernel-Certified Four-Phase Witnesses (k = 3): validSg3Prefix_sound (prov-
ing finite recurrence certificates agree identically with the mathematical function sg3) and
executable_four_phase_witnesses_k3 (kernel-certifying concrete Phase I, II, III, and IV wit-
nesses for S(3, m)).
Honest Scope Note: The general symbolic cylinder-automaton induction across arbitrary
(k, q, r) in Phases I, II, and IV (Theorem 4.1) is proved in full detail in Section 4 and exhaustively
checked on 432 games plus 308 exact automaton rows; the Lean 4.36.0 artifact formally certifies
the complete universal Phase III theorem for all (k, c, n), all shadow-invariance and annihilation
lemmas, all exact algebraic and superlinear Θ(c3/2) inequalities, and soundness-backed concrete
kernel witnesses across all four phases.
Artifact Integrity Manifest. All verification artifacts are archived alongside this canonical
PDF at
https://github.com/arr-research/arr-research.github.io (MIT license for code/data,
CC-BY-4.0 for manuscript):
• src/lean/SubtractionSolitonCore.lean (33,048 bytes):
SHA-256: a71dfff1017ecf8ad9ff01ca855dbea1ab4470172193dd28fa073f6be43bc83e
• src/python/verify_subtraction_soliton.py (21,001 bytes):
SHA-256: fc6f6852936cc2850f4bec64ad379eb8df652d5d3e751b2ad9253ab420557162
15
```

---

## Page 16

```text
• data/verification_summary.json (13,217 bytes):
SHA-256: 9168d31a2253ad924dffe689853465c210e4fa460d7b296bd2e9abb14176a466
7 Discussion and Open Problems
The exact cylinder-automaton solution of S(k, m) = {1, 2k, m(2k − 1) − 1} raises several sharp
questions for general three-element subtraction games:
1. Higher-Residue Cylinder Families: What is the full phase portrait for S(k, m, δ) =
{1, 2k, m(2k − 1) − δ} with δ ∈ {2, . . . , 2k − 2}? Preliminary checks suggest multiple inter-
acting soliton families when δ > 1.
2. Optimal Preperiod Exponent for |S| = 3: Along our diagonal S(k, k), qP = Θ(c3/2)
while pP = Θ(c1/2). Can a three-element family with 1 ∈ S achieve qP = Ω(c2) via nested
soliton cascades on a two-scale cylinder, or is c3/2 the sharp threshold for single-defect
annihilation?
3. Formalizing Full Symbolic Cylinder Automaton Induction: Extending the stan-
dalone module SubtractionSolitonCore.lean to formalize the symbolic row-word induction
of Theorem 4.1 for arbitrary (k, q, r) is an attractive benchmark for automated verification
of cellular automata in Lean 4.
References
[1] Ingo Althöfer and Jörg Bültermann. Superlinear period lengths in some subtraction games.
Theoretical Computer Science, 148(1):111–119, 1995.
[2] Richard B. Austin. Impartial and partisan games. Master’s thesis, University of Calgary,
1976.
[3] Elwyn R. Berlekamp, John H. Conway, and Richard K. Guy. Winning Ways for Your
Mathematical Plays, Vol. 1. A K Peters, 2nd edition, 2001.
[4] Grant Cairns and Nhan Bao Ho. Min, a combinatorial game having a connection with
prime numbers. INTEGERS, 10:G1, 2010.
[5] John H. Conway. On Numbers and Games. A K Peters, 2nd edition, 2001.
[6] Thomas S. Ferguson. On sums of graph games with last player losing. International Journal
of Game Theory, 3(3):159–167, 1974.
[7] Achim Flammenkamp. Lange Perioden in Subtraktions-Spielen. PhD thesis, Universität
Bielefeld, 1997.
[8] Patrick M. Grundy. Mathematics and games. Eureka, 2:6–8, 1939.
[9] Nhan Bao Ho. Two variants of Wythoff’s game preserving its P-positions. Journal of
Combinatorial Theory, Series A, 119(6):1302–1314, 2012.
[10] Aaron N. Siegel. Combinatorial Game Theory, volume 146 of Graduate Studies in Mathe-
matics. American Mathematical Society, 2013.
[11] Roland P. Sprague. Über mathematische Kampfspiele. Tôhoku Mathematical Journal,
41:438–444, 1935.
16
```
