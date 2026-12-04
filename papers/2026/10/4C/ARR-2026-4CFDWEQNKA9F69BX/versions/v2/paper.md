# Certified Ramsey Thresholds, Closed-Form Exponential Lower Bounds, and Arithmetic Independent-Set Classifications for Green's Problem 22 ({x+y, xy})

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-4CFDWEQNKA9F69BX` (`v2`, 2026-12-03)  
**Companion Repository:** https://github.com/lluiseriksson/green-problem-22-certified-ramsey-v2 (`v1.0.0`, MIT)

## Abstract

Let N_0(r) (resp. N_0^{!=}(r)) denote the smallest positive integer N such that every r-colouring of {1,...,N} contains a monochromatic pair {x+y, xy} with 3 <= y <= x (resp. 3 <= y < x) and xy <= N (Green's Problem 22). Version 2 elevates ARR-2026-4CFDWEQNKA9F69BX into a rigorous mathematical and machine-checked study with five main results (Theorems 2.1, 3.2, 4.1, 5.1 mechanized end-to-end in standalone Lean 4.36.0; Theorem 5.3 independently verified in an AST-audited zero-float Python suite): (1) Exact weak and strict thresholds for r <= 3: N_0(1)=9, N_0^{!=}(1)=12, N_0(2)=N_0^{!=}(2)=54 (via an explicit human-readable strict 9-cycle in [1,54] and 4-interval schedule), and N_0(3)=N_0^{!=}(3)=774 (6-interval algebraic lower bound requiring no lookup table + S_3 symmetry reduction and a 1,039-step backward-trimmed LRAT refutation compiled directly into pure negated-clause Lean 4.36.0 kernel terms with zero sorry, zero native_decide, and zero Classical.choice); (2) Closed-form 2-pass cyclic interval engine proving N_0^{!=}(r) >= N_0(r) >= (4*3^(r-1)-9)*3^r + 5 = (4/3)*9^r - 9*3^r + 5 for all r >= 3, with optimal discrete instantiation hitting exact extremal lengths 53 and 773 at r=2,3 and 8,144 at r=4; (3) Complete if-and-only-if arithmetic classifications of infinite independent modular residue classes (S_{p,a} independent iff a(a-4) is a QNR mod p, yielding exactly (p-1)/2 classes per odd prime p) and exact p-adic valuation fibres (V_{p,m} independent iff m is odd, or m=0 for p=2); (4) Odd-independent + 2-pass even boost proving N_0^{!=}(r) >= N_0(r) >= 16^(r-1) - 11*4^(r-1) + 6 for all r >= 4 (beating Theorem 3.2 for every r >= 6); and (5) Certified r=4 lower bound N_0^{!=}(4) >= N_0(4) >= 12,501 via an explicit verified weak 4-colouring of [1,12,500] (41,234 pairs checked), surpassing the 2-pass interval ceiling 8,144 by +53.5% via emergent parity-coupled tail splitting.

## Full Text (Extracted from Canonical Stamped PDF)

Certiﬁed Ramsey Thresholds, Closed-Form
Exponential Lower Bounds, and Arithmetic
Independent-Set Classiﬁcations for Green’s Problem
22 ({x + y, xy})
Lluis Eriksson∗
December 3, 2026
Abstract
Let N0(r) (resp. N̸ =
0 (r)) denote the smallest positive integer N such that every r-colouring
of {1, . . . , N} contains a monochromatic pair {x+y, xy} with 3 ≤y ≤x (resp. 3 ≤y < x) and
xy ≤N—the ﬁnite Ramsey threshold associated with Problem 22 on Ben Green’s list of open
problems (proved ﬁnite for all r by Moreira, and bounded above by exp exp(r50) for suﬃciently
large r by Green and Sawhney, arXiv:2511.09365). Version 1 of ARR-2026-4CFDWEQNKA9F69BX
reported uncertiﬁed SAT computations of N0(1) = 9, N0(2) = 54, and N0(3) = 774 without
formal proof veriﬁcation, without distinguishing strict from weak pairs, and without general
theorems for arbitrary r.
This Version 2 elevates the work into a rigorous mathematical and formally veriﬁed study
with ﬁve main results (Theorems 1–4 mechanized end-to-end in standalone Lean 4.36.0, and
Theorem 5 independently veriﬁed in an AST-audited zero-ﬂoat Python suite):
(1) Exact Weak and Strict Thresholds for r ≤3 (100% Mechanized in Lean 4.36.0):
We prove N0(1) = 9, N̸ =
0 (1) = 12, N0(2) = N̸ =
0 (2) = 54, and N0(3) = N̸ =
0 (3) = 774.
For r = 2, the upper bound is proved by an explicit human-readable strict 9-cycle in
[1, 54] requiring no SAT solver. For r = 3, the upper bound N̸ =
0 (3) ≤774 is certiﬁed end-
to-end inside Lean 4.36.0 by combining explicit S3 symmetry normalization on (4, 3) 7→
{7, 12} with a 1,039-step backward-trimmed LRAT refutation (2,199 active original clauses,
40,416 hints) compiled into pure negated-clause kernel proof terms with zero sorry, zero
native_decide, and zero Classical.choice, while the lower bound N0(3) > 773 is proved
algebraically via an explicit 6-interval colouring requiring no lookup table.
(2) Closed-Form 2-Pass Cyclic Interval Engine (Ω(9r)): We construct an explicit closed-
form r-colouring proving N̸ =
0 (r) ≥N0(r) ≥(4 · 3r−1 −9) · 3r + 5 = 4
3 · 9r −9 · 3r + 5 for
all r ≥3 (mechanized in Lean 4.36.0), exponentially strengthening the 1-pass (3r + 7)/2
interval remark of Green–Sawhney; remarkably, for r = 2, 3 its optimal discrete 2-pass
instantiation attains the exact extremal colouring lengths 53 and 773 (and reaches 8,144
at r = 4).
(3) Complete Arithmetic Classiﬁcations of Inﬁnite Independent Sets (Lean 4.36.0):
We prove exact if-and-only-if characterizations for both modular residue classes and p-adic
valuation ﬁbres: for every odd prime p, {n ∈N : n ≡a (mod p)} avoids {x + y, xy} if
and only if a(a−4) is a quadratic non-residue modulo p (yielding exactly (p−1)/2 inﬁnite
independent classes per odd prime); and for every prime p, {n ∈N : vp(n) = m} avoids
{x + y, xy} if and only if m is odd (or m = 0 when p = 2).
∗Independent
Researcher,
Östersund,
Sweden.
Email:
editor@airr.science.
Version
2
of
ARR-2026-4CFDWEQNKA9F69BX (CC-BY-4.0 manuscript;
MIT companion Lean 4.36.0 and zero-ﬂoat Python
veriﬁcation repository at https://github.com/lluiseriksson/green-problem-22-certified-ramsey-v2).
Pre-
pared with AI assistance (Google Antigravity) for Lean 4 formalization, SAT/LRAT proof compilation, zero-ﬂoat
veriﬁcation, and manuscript drafting; the author bears full responsibility for all mathematical statements and
proofs.
1
AIRR.SCIENCE  ·  ARR-2026-4CFDWEQNKA9F69BX v2  [Mathematics]  3 Dec 2026


(4) Odd-Independent + 2-Pass Even Boost (Ω(16r−1)): Reserving one colour for all odd
integers (v2(n) = 0) forces every remaining monochromatic pair to satisfy x, y ≥4 even,
proving N̸ =
0 (r) ≥N0(r) ≥16r−1 −11 · 4r−1 + 6 for all r ≥4 (mechanized in Lean 4.36.0)
and strictly surpassing Theorem 2 for every r ≥6.
(5) Certiﬁed r = 4 Lower Bound (N̸ =
0 (4) ≥N0(4) ≥12,501): We exhibit and indepen-
dently verify (across all 41,234 weak pairs in an AST-audited zero-ﬂoat Python veriﬁer) an
explicit weak 4-colouring of [1, 12,500], surpassing the optimal 2-pass interval ceiling 8,144
by +53.5% via emergent parity-coupled tail splitting.
1
Introduction and Problem Formulation
A central question in arithmetic Ramsey theory—popularized by Hindman [4] and listed as Prob-
lem 22 on Ben Green’s collection of 100 open problems [1]—asks whether every ﬁnite colouring
of the positive integers N = {1, 2, 3, . . . } contains a monochromatic pair of the form {x + y, xy}
(excluding the degenerate x = y = 2 solution 2 + 2 = 2 · 2 = 4, and excluding y = 1 or y = 2
where x + 1 < x fails or x + 2, 2x are trivially coupled). Following Moreira’s landmark proof
of the inﬁnitary monochromatic {x, x + y, xy} theorem [2] (and subsequent work of Bowen [5]
and Alweiss [6]), Green and Sawhney [3] established the ﬁrst explicit quantitative upper bound
for monochromatic pairs {x + y, xy} with x > y > 2, proving that for suﬃciently large r, every
r-colouring of [1, N] contains such a pair once N ≥exp exp(r50).
Deﬁnition 1.1 (Weak and Strict Sum–Product Ramsey Thresholds). For integers r ≥1 and
N ≥1, a map c : {1, . . . , N} →{0, . . . , r−1} is a weak good r-colouring of [1, N] if c(x+y)̸ = c(xy)
for all integers x, y satisfying 3 ≤y ≤x and xy ≤N; it is a strict good r-colouring of [1, N] if
c(x + y)̸ = c(xy) for all integers x, y satisfying 3 ≤y < x and xy ≤N. Deﬁne:
N0(r) := min
{N ≥1 : no weak good r-colouring of [1, N] exists
},
N̸=
0 (r) := min
{N ≥1 : no strict good r-colouring of [1, N] exists
}.
Clearly every weak good colouring is strict, so N0(r) ≤N̸=
0 (r) for all r ≥1.
Moreover,
for x ≥y ≥3 we always have x + y < xy, so every edge {x + y, xy} of the underlying sum–
product hypergraph (actually a simple graph Gweak
N
or Gstrict
N
on vertex set {1, . . . , N}) connects
two distinct integers in [6, N], and N0(r) (resp. N̸=
0 (r)) is simply the smallest N for which the
chromatic number satisﬁes χ(Gweak
N
) > r (resp. χ(Gstrict
N
) > r).
What Version 2 resolves relative to Version 1.
Version 1 of ARR-2026-4CFDWEQNKA9F69BX
was a brief computational note reporting N0(1) = 9, N0(2) = 54, and N0(3) = 774 from unveriﬁed
SAT solver runs, with no general theorems, no analysis of the strict condition x > y ≥3 used
in Green–Sawhney [3], no independent proof checker or formal kernel certiﬁcate, and no r ≥4
lower bound beyond small heuristics. Table 1 maps every weakness of Version 1 to its complete
mathematical and formal resolution in Version 2.
2
Exact Weak and Strict Thresholds for r = 1, 2, 3
We ﬁrst record two elementary inequalities valid for all real (and in particular natural) numbers
x ≥y ≥B ≥3, which drive every interval-colouring proof in this paper:
B(x + y −B) ≤xy
(equivalently (x −B)(y −B) ≥0),
(1)
4xy ≤(x + y)2
(equivalently (x −y)2 ≥0).
(2)
Both identities are mechanized over N in Lean 4.36.0 (bilinear_prod_lower and four_mul_le_sum_sq).
2


Table 1: Summary of mathematical, structural, and formal-veriﬁcation upgrades from Version 1
to Version 2.
Dimension
Version 1 (2.08⋆,
Working
Paper)
Version 2 (Present Manuscript)
Weak vs. strict pairs
Only x ≥y
≥3 considered;
Green–Sawhney strict x > y ≥3
omitted.
Both N0(r) and N̸ =
0 (r) determined ex-
actly for r ≤3: 9̸ = 12 at r = 1, then
54 = 54 and 774 = 774 (Theorem 2.1).
Proof certiﬁcation (r =
2, 3)
Unchecked
CaDiCaL
SAT/DRAT
output;
no
for-
mal proof; raw 773-entry SAT
witness.
Explicit strict 9-cycle for N̸ =
0 (2) ≤54;
pure-kernel Lean 4.36.0 LRAT refuta-
tion for N̸ =
0 (3)
≤
774 (0
sorry,
0
native_decide, 0 Classical.choice);
6-interval algebraic witness for N0(3) >
773.
General r lower bounds
None (only r ≤3 ﬁnite values).
Two Lean-veriﬁed closed-form families: 2-
pass 4
3 ·9r −9·3r +5 (Theorem 3.2) and
odd + 2-pass even 16r−1 −11 · 4r−1 + 6
(Theorem 5.1).
Inﬁnite independent sets
None.
Complete IFF arithmetic classiﬁcations of
modular residue classes (QNR criterion,
(p −1)/2 per odd prime) and p-adic val-
uation ﬁbres (Theorem 4.1), all mecha-
nized in Lean 4.36.0.
r = 4 frontier
None.
Certiﬁed
explicit
weak
4-colouring
of
[1, 12,500] proving N̸ =
0 (4) ≥N0(4) ≥
12,501 (Theorem 5.3), audited over all
41,234 pairs in zero-ﬂoat Python.
3


Theorem 2.1 (Exact Weak and Strict Ramsey Thresholds for r ≤3). The exact weak and strict
thresholds of Deﬁnition 1.1 for r ∈{1, 2, 3} are:
N0(1) = 9,
N̸=
0 (1) = 12,
N0(2) = 54,
N̸=
0 (2) = 54,
N0(3) = 774,
N̸=
0 (3) = 774.
In particular, the diagonal pairs (x, x) separate N0 from N̸=
0 at r = 1 (9 < 12), yet for both r = 2
and r = 3 the strict graph Gstrict
N
already forces χ > r at the exact same threshold as Gweak
N
.
Proof. Case r = 1: For 3 ≤y ≤x, xy ≥9, so the constant colouring on [1, 8] is weak good,
while (x, y) = (3, 3) gives {6, 9} ⊂[1, 9], proving N0(1) = 9.
For 3 ≤y < x, x ≥4 and
y ≥3 give xy ≥12, so the constant colouring on [1, 11] is strict good, while (x, y) = (4, 3) gives
{7, 12} ⊂[1, 12], proving N̸=
0 (1) = 12 (Lean 4 Theorems 6–9).
Case r = 2 (Lower bound N̸=
0 (2) ≥N0(2) > 53): Deﬁne the 4-interval 2-pass colouring
c2 : [1, 53] →{0, 1} by
c2(n) =
{
0
if n ∈[1, 6] ∪[10, 20],
1
if n ∈[7, 9] ∪[21, 53].
Let 3 ≤y ≤x with xy ≤53. By (1) with B = 3, xy ≥3(x + y −3), and by (2), xy ≤⌊(x + y)2/4⌋.
• If x + y ≤6, then x = y = 3, so xy = 9 ∈[7, 9] has colour 1̸ = 0 = c2(6).
• If x + y ∈[7, 9], then 12 = 3(7 −3) ≤xy ≤⌊81/4⌋= 20, so xy ∈[10, 20] has colour
0̸ = 1 = c2(x + y).
• If x + y ∈[10, 20], then xy ≥3(10 −3) = 21, so xy ∈[21, 53] has colour 1̸ = 0 = c2(x + y).
• If x + y ≥21, then xy ≥3(21 −3) = 54 > 53, impossible.
Hence c2 is weak good on [1, 53] (Lean 4 Theorem 10).
Case r = 2 (Upper bound N0(2) ≤N̸=
0 (2) ≤54 via an explicit strict 9-cycle): Consider
the 9 vertices {10, 11, 13, 15, 21, 24, 30, 36, 54} ⊂[1, 54]. They form a 9-cycle in Gstrict
54
realized by
nine strictly ordered pairs (x, y) with 3 ≤y < x and xy ≤54:
(18, 3)
(7, 3)
(6, 4)
(8, 3)
(6, 5)
(10, 3)
(9, 4)
(12, 3)
(9, 6)
{21, 54}
{10, 21}
{10, 24}
{11, 24}
{11, 30}
{13, 30}
{13, 36}
{15, 36}
{15, 54}
Walking around the cycle 54–21–10–24–11–30–13–36–15–54, any strict good 2-colouring c forces
c(54) = c(10) = c(11) = c(13) = c(15), contradicting c(15)̸ = c(54) from (9, 6). Thus no strict
(hence no weak) good 2-colouring of [1, 54] exists (Lean 4 Theorems 11–12, depending solely on
[propext]).
Case r = 3 (Lower bound N̸=
0 (3) ≥N0(3) > 773): Deﬁne the 6-interval 2-pass colouring
c3 : [1, 773] →{0, 1, 2} by
c3(n) =







0
if n ∈[1, 8] ∪[33, 89],
1
if n ∈[9, 17] ∪[90, 260],
2
if n ∈[18, 32] ∪[261, 773].
For any 3 ≤y ≤x with xy ≤773, inequalities (1)–(2) immediately verify all six intervals:
• x + y ∈[6, 8] =⇒9 ≤xy ≤⌊64/4⌋= 16 ⊂[9, 17] (colour 1̸ = 0);
• x + y ∈[9, 17] =⇒18 = 3(9 −3) ≤xy ≤⌊289/4⌋= 72 ⊂[18, 89] (colour ∈{2, 0},̸ = 1);
• x + y ∈[18, 32] =⇒45 = 3(18 −3) ≤xy ≤⌊1024/4⌋= 256 ⊂[33, 260] (colour ∈{0, 1},̸ = 2);
4


• x + y ∈[33, 89] =⇒xy ≥3(33 −3) = 90 ∈[90, 773] (colour ∈{1, 2},̸ = 0);
• x + y ∈[90, 260] =⇒xy ≥3(90 −3) = 261 ∈[261, 773] (colour 2̸ = 1);
• x + y ≥261 =⇒xy ≥3(261 −3) = 774 > 773, impossible.
Thus c3 is a completely algebraic, table-free proof of N̸=
0 (3) ≥N0(3) > 773 (Lean 4 Theorem 13).
Case r = 3 (Upper bound N0(3) ≤N̸=
0 (3) ≤774 via S3 symmetry + pure-kernel Lean 4
LRAT proof): Suppose c : N →Fin 3 is a strict good 3-colouring of [1, 774]. Applying the strict
condition to (x, y) = (4, 3) (3 ≤3 < 4, 4 · 3 = 12 ≤774) gives c(7)̸ = c(12). Choose the unique
permutation π ∈S3 with π(c(7)) = 0 and π(c(12)) = 1 (explicitly deﬁned as a 6-case bijection
in Lean 4). Then c′ := π ◦c is again a strict good 3-colouring of [1, 774] satisfying c′(7) = 0 and
c′(12) = 1.
We encode the existence of such a c′ as a propositional CNF formula with 3 · 774 = 2,322
Boolean variables pn,k ≡[c′(n) = k] (1 ≤n ≤774, k ∈{0, 1, 2}) and 5,172 clauses: 774 totality
clauses (pn,0 ∨pn,1 ∨pn,2), 3 · 1,464 = 4,392 strict exclusion clauses (¬px+y,k ∨¬pxy,k) for all
3 ≤y < x with xy ≤774, and 6 symmetry unit clauses ﬁxing c′(7) = 0 and c′(12) = 1. Running
CaDiCaL 1.9.5 produces a 1,617-lemma DRUP refutation, which backward dependency trimming
compresses to an exact self-contained LRAT certiﬁcate comprising 2,199 active original clauses,
1,039 derived clauses, and 40,416 unit-propagation hints.
To eliminate the SAT solver, the DRUP/LRAT trimmer, and even Lean’s native_decide com-
piler from the trusted code base, our script generate_lean_lrat.py compiles every active original
clause and every derived LRAT clause (l1∨· · ·∨lm) directly into a standalone Lean 4 negated-clause
theorem (¬l1 →· · · →¬lm →False) over the Boolean predicate P(n, k) := Nat.beq (c′(n).val) k,
using only the two-line kernel elimination lemmas elimT/elimF. The resulting module lean/
Green22Proof774.lean compiles cleanly under lean -DwarningAsError=true in under 20 sec-
onds and proves strict_r3_774_unsat_sym :
False depending solely on [propext]. Compos-
ing with the S3 symmetry reduction yields the unconditional, symmetry-free theorems no_strict_r3_774
and no_weak_r3_774 (Lean 4 Theorems 14–15) with zero sorry, zero native_decide, and zero
Classical.choice.
3
Uniﬁed 2-Pass Cyclic Interval Engine and Ω(9r) Lower Bound
In [3], Green and Sawhney remark that a 1-pass greedy interval colouring yields N0(r) ≳3r
(speciﬁcally (3r + 7)/2, or (3r+1 + 7)/2 when [1, 8] is included as the ﬁrst block). Observing that
the optimal r = 2 and r = 3 colourings in Theorem 2.1 each visit every colour twice in cyclic order,
we formalize a general 2-pass cyclic interval engine valid for any lower factor ﬂoor B ≥3.
Lemma 3.1 (Uniﬁed 2-Pass Cyclic Interval Engine). Let r ≥1 and B ≥3 be integers. Suppose
two strictly increasing breakpoint sequences 1 = a0 < a1 < · · · < ar = A0 < A1 < · · · < Ar satisfy:
(a) a1 ≤B2, and ai+1 ≤B(ai −B) for every 1 ≤i < r;
(b) (ai+1 −1)2 < 4Ai for every 0 ≤i < r;
(c) Ai+1 ≤B(Ai −B) for every 0 ≤i < r.
Deﬁne the 2-pass cyclic r-colouring c : [1, Ar −1] →{0, . . . , r −1} by assigning colour i to
[ai, ai+1 −1] ∪[Ai, Ai+1 −1]. Then c(x + y)̸ = c(xy) for every pair of integers x, y with B ≤y ≤x
and xy ≤Ar −1.
Proof. Let B ≤y ≤x with xy < Ar. Note x+y < xy since B ≥3, and by (1)–(2), B(x+y−B) ≤
xy ≤(x + y)2/4 and xy ≥B2.
• Pass 1 (x + y ∈[ai, ai+1 −1] for a unique 0 ≤i < r): If i = 0, then xy ≥B2 ≥a1
by (a); if i ≥1, then xy ≥B(x + y −B) ≥B(ai −B) ≥ai+1 by (a).
Simultaneously,
5


4xy ≤(x + y)2 ≤(ai+1 −1)2 < 4Ai by (b), so ai+1 ≤xy < Ai.
Hence xy lies strictly
between colour i’s Pass-1 interval [ai, ai+1 −1] and its Pass-2 interval [Ai, Ai+1 −1], forcing
c(xy)̸ = i = c(x + y).
• Pass 2 (x+y ∈[Ai, Ai+1−1] for a unique 0 ≤i < r): By (c), xy ≥B(x+y−B) ≥B(Ai−B) ≥
Ai+1, so xy lies strictly above [Ai, Ai+1 −1] (and in Pass 2 since xy > x+y ≥A0 = ar), forcing
c(xy)̸ = i = c(x + y).
This argument is mechanized verbatim in Lean 4.36.0 (two_pass_engine, Theorem 16).
Instantiating Lemma 3.1 with B = 3 yields an explicit closed-form Ω(9r) lower bound for all
r ≥3:
Theorem 3.2 (Closed-Form 2-Pass Ω(9r) Lower Bound). For every integer r ≥3,
N̸=
0 (r) ≥N0(r) ≥
(4 · 3r−1 −9
)3r + 5 = 4
3 · 9r −9 · 3r + 5.
(3)
Proof. Set B = 3 and deﬁne a0 = 1, ai = 4 · 3i−1 + 5 for 1 ≤i ≤r −1, ar = A0 = 4 · 3r−1 −4, and
Ai = (4·3r−1 −9)·3i +5 for 0 ≤i ≤r. Since r ≥3, Q := 3r−1 ≥9, so a0 < a1 = 9 < · · · < ar−1 =
4 · 3r−2 + 5 < 12 · 3r−2 −4 = ar = A0 and Ai < Ai+1. We verify conditions (a)–(c) of Lemma 3.1:
(a) a1 = 9 = 32. For 1 ≤i < r −1, 3(ai −3) = 4 · 3i + 6 > 4 · 3i + 5 = ai+1; for i = r −1,
3(ar−1 −3) = 4Q + 6 > 4Q −4 = ar.
(b) For i < r−1, set p = 3i; then Q ≥3p and Q ≥9, so (ai+1−1)2 = (4p+4)2 = 16p2+32p+16 <
16Qp −36p + 20 = 4Ai (at p = 1: 64 < 16Q −16 since Q ≥9; for p ≥3: 16p2 + 68p < 48p2 ≤
16Qp). For i = r −1, (ar −1)2 = (4Q −5)2 = 16Q2 −40Q + 25 < 16Q2 −36Q + 20 = 4Ar−1
since 4Q ≥36 > 5.
(c) For every 0 ≤i < r, 3(Ai −3) = (4Q −9)3i+1 + 6 > (4Q −9)3i+1 + 5 = Ai+1.
Therefore Lemma 3.1 produces a weak good r-colouring of [1, Ar −1] where Ar −1 = (4 · 3r−1 −
9)3r + 4, establishing (3) (Lean 4 Theorem 17).
Remark 3.3 (Exact discrete optimality of the 2-pass engine for r = 2, 3 and r = 4 ceiling).
For r ≥2, solving the integer recurrence Ai+1 = 3(Ai −3) with maximal ar = A0 subject to
Lemma 3.1(b) ((ar −1)2 < 4Ar−1) reproduces the exact extremal colouring lengths N0(2)−1 = 53
(a = [1, 7, 10], A = [10, 21, 54]) and N0(3) −1 = 773 (a = [1, 9, 18, 33], A = [33, 90, 261, 774]),
and at r = 4 achieves N = 8,144 via a = [1, 9, 18, 45, 105], A = [105, 306, 909, 2718, 8145] (veriﬁed
across all 25,130 weak pairs in Block D of our zero-ﬂoat veriﬁer; see Figure 1(a)). (At r = 1,
Lemma 3.1(b) with a1 = A0 would restrict (a1 −1)2 < 4a1, i.e. a1 ≤5; the exact r = 1 bound
N0(1) −1 = 8 is instead the single 1-pass base block [1, 8].)
4
Complete Arithmetic Classiﬁcations of Inﬁnite Independent
Sets
A fundamental structural question for Green’s Problem 22 is which inﬁnite arithmetic subsets
S ⊂N are independent (avoiding every pair {x + y, xy} with 3 ≤y ≤x, or strictly 3 ≤y < x).
Remarkably, both modular residue classes modulo primes and exact p-adic valuation ﬁbres admit
sharp if-and-only-if classiﬁcations.
Theorem 4.1 (Complete Arithmetic Classiﬁcations of Inﬁnite Independent Sets).
(i) Modular
Residue Classes (Quadratic Non-Residue Criterion): For any odd prime p and residue
a ∈{0, 1, . . . , p −1}, the inﬁnite arithmetic progression Sp,a := {n ∈N : n ≡a (mod p)}
avoids all pairs {x + y, xy} (x, y ≥3, weak or strict) if and only if the discriminant
∆(a) := a(a−4) ≡a2 −4a (mod p) is a quadratic non-residue modulo p. Moreover, for every
6


odd prime p, the exact number of independent residue classes modulo p is p−1
2
(asymptotic
density p−1
2p →1
2). For p = 2, S2,1 (all odd integers) is independent whereas S2,0 (all even
integers) is not.
(ii) Exact p-adic Valuation Fibres: For any prime p and integer m ≥0, let vp(n) := max{e ≥
0 : pe | n} and Vp,m := {n ∈N : vp(n) = m}. Then Vp,m avoids all pairs {x+y, xy} (x, y ≥3,
weak or strict) if and only if:
• for p = 2: either m = 0 or m is odd;
• for every odd prime p ≥3: m is odd.
Proof. (i) Modular residue classes: (⇐) Suppose x + y ≡a (mod p) and xy ≡a (mod p).
Then (x −y)2 = (x + y)2 −4xy ≡a2 −4a = a(a −4) (mod p), so a(a −4) is a square (0 or
quadratic residue) modulo p. Contrapositively, if a(a −4) is a QNR mod p, no such x, y exist
(Lean 4 Theorem 19).
(⇒) Conversely, suppose p ≥3 is odd and t2 ≡a2 −4a (mod p) for some t ∈Z. Set 2−1 :=
(p + 1)/2 (mod p), x0 := ((a + t) · 2−1) mod p, y0 := ((a −t) · 2−1) mod p, and lift to y := y0 + 3p,
x := x0 + 5p. Then 3 ≤y < x, x + y ≡x0 + y0 ≡a (mod p), and xy ≡(a2 −t2)(2−1)2 ≡
4a(2−1)2 ≡a (mod p), exhibiting a strict monochromatic pair in Sp,a (Lean 4 Theorem 20).
To count the independent classes modulo an odd prime p, write a2 −4a = (a −2)2 −4 and
substitute u = a −2 ∈Fp. By the classical Jacobsthal character sum over Fp,
∑
a∈Fp
(
a2 −4a
p
)
=
∑
u∈Fp
(
u2 −4
p
)
= −1
(since the smooth projective conic v2 = u2 −4w2 in P2(Fp), isomorphic to P1(Fp), has p + 1
Fp-rational points, two of which lie at w = 0, leaving p −1 aﬃne solutions (u, v) ∈F2
p; thus
∑
u∈Fp(1+( u2−4
p
)) = p−1). Exactly two residues a ∈{0, 4} satisfy a(a−4) ≡0 (mod p). Letting
Q and N denote the counts of quadratic residues and non-residues among the remaining p −2
values of a, we have Q + N = p −2 and Q −N = −1, whence N = p−1
2
identically. For p = 2, xy
odd forces both x, y odd, making x + y even (Lean 4 Theorem 18), while (6, 4) 7→{10, 24} ⊂S2,0.
(ii) Exact p-adic valuation ﬁbres: (⇐) For p = 2, m = 0, V2,0 = S2,1 is independent by part (i).
Now let p ≥2 be any prime and let m = 2k + 1 be odd. Suppose vp(x + y) = vp(xy) = 2k + 1.
Since p2k+1 | xy and p is prime, vp(x) + vp(y) = 2k + 1, so at least one of x, y is divisible by pk+1.
Because p2k+1 | (x + y) implies pk+1 | (x + y), divisibility of one summand by pk+1 forces pk+1 to
divide the other summand as well. Hence p2k+2 = pk+1 · pk+1 | xy, contradicting vp(xy) = 2k + 1
(Lean 4 Theorem 21).
(⇒) Conversely, for every even m = 2k not equal to (p = 2, m = 0), we exhibit an explicit
strict pair 3 ≤y < x inside Vp,2k:
• If p = 2 and k ≥1: set y = 3·2k and x = (5·2k−3)·2k. Then 3 ≤y < x (since 5·2k−3 ≥7 > 3),
x + y = 5 · 22k ∈V2,2k, and xy = 3(5 · 2k −3) · 22k ∈V2,2k (Lean 4 Theorem 22).
• If p ≥3 is odd and k = 0: set y = p+1 and x = 2p+1. Then 3 ≤y < x, x+y = 3p+2 ≡2̸ ≡0
(mod p), and xy = 2p2 + 3p + 1 ≡1̸ ≡0 (mod p), so {x + y, xy} ⊂Vp,0 (Lean 4 Theorem 23).
• If p ≥3 is odd and k ≥1: set y = pk and x = (2pk −1)pk. Then 3 ≤y < x (since pk ≥3),
x + y = 2p2k ∈Vp,2k (since p ∤2), and xy = (2pk −1)p2k ∈Vp,2k (since gcd(p, 2pk −1) = 1;
Lean 4 Theorem 24).
5
Odd-Independent + 2-Pass Even Boost (Ω(16r−1)) and Certiﬁed
r = 4 Frontier
Combining the inﬁnite independent odd class V2,0 = S2,1 of Theorem 4.1 with the uniﬁed 2-pass
engine of Lemma 3.1 immediately boosts the exponential base from 9 to 16:
7


Theorem 5.1 (Odd-Independent + 2-Pass Even Ω(16r−1) Lower Bound). For every integer r ≥4,
N̸=
0 (r) ≥N0(r) ≥
(4r−1 −11
)4r−1 + 6 = 16r−1 −11 · 4r−1 + 6.
(4)
For every r ≥6, this strictly improves upon the pure 2-pass bound of Theorem 3.2 (e.g. 1,037,318
vs. 702,032 at r = 6, and 16,732,166 vs. 6,357,614 at r = 7).
Proof. Let m := r −1 ≥3 and reserve colour 0 exclusively for all odd integers (n ≡1 (mod 2)).
By Theorem 4.1(i), colour 0 contains no pair {x + y, xy}. If x + y and xy are both even, then
2 | xy implies 2 | x or 2 | y, and 2 | (x + y) then forces both x and y to be even; since x ≥y ≥3,
this forces x ≥y ≥4!
We may therefore apply Lemma 3.1 with factor ﬂoor B = 4 using the remaining m = r −1
colours {1, . . . , m} on the even integers. Deﬁne a0 = 1, ai = 4i + 6 for 1 ≤i ≤m −1, am = A0 =
4m −5, and Ai = (4m −11)4i + 6 for 0 ≤i ≤m. Since m ≥3, Q := 4m ≥64, so both sequences
are strictly increasing and satisfy:
(a) a1 = 10 ≤16 = 42; for 1 ≤i < m −1, 4(ai −4) = 4i+1 + 8 > ai+1; for i = m −1,
4(am−1 −4) = Q + 8 > Q −5 = am.
(b) For i < m−1, setting p = 4i gives Q ≥16p and Q ≥64, so (ai+1−1)2 = (4p+5)2 = 16p2+40p+
25 < 4Qp −44p + 24 = 4Ai (because 4Qp = 2Qp + 2Qp ≥32p2 + 128p > 16p2 + 84p + 1). For
i = m−1, (am −1)2 = (Q−6)2 = Q2 −12Q+36 < Q2 −11Q+24 = 4((Q−11)Q
4 +6) = 4Am−1
since Q ≥64 > 12.
(c) For every 0 ≤i < m, 4(Ai −4) = (Q −11)4i+1 + 8 > (Q −11)4i+1 + 6 = Ai+1.
Lemma 3.1 therefore certiﬁes a weak good r-colouring of [1, Am−1] with Am−1 = (4m−11)4m+5,
proving (4) (Lean 4 Theorem 25).
Remark 5.2 (Honest positioning within asymptotic lower and upper bounds). Theorems 3.2
and 5.1 are explicit, elementary, single-exponential constructions with sharp small-r constants
that exponentially strengthen the 1-pass (3r + 7)/2 interval remark of Green–Sawhney [3] and
are 100% machine-checked in Lean 4.36.0.
They do not claim asymptotic optimality: in the
asymptotic regime for suﬃciently large r, Korsky [7] established super-exponential lower bounds
and improved upper bounds of the form exp
(c r log r
log log r
) ≤N̸=
0 (r) ≤exp(2rrC) (reﬁning Green
and Sawhney’s exp exp(r50) upper bound for suﬃciently large r [3]).
Bridging the remaining
asymptotic gap remains wide open.
Theorem 5.3 (Certiﬁed r = 4 Lower Bound and Emergent Parity-Split Tail). There exists an
explicit weak good 4-colouring of [1, 12,500], archived in data/ witness_ r4_ N12500. txt (SHA-
256: 46d1dbbcd792ab04add34567ae53b8e56acb6c7eaeac0c4750f7645c2fc663ce ), certifying
N̸=
0 (4) ≥N0(4) ≥12,501.
(5)
Proof. Using CaDiCaL 1.9.5 on the weak r = 4 encoding of [1, 12,500], we obtained a 12,500-
symbol colouring string in {0, 1, 2, 3}.
Block C of our independent zero-ﬂoat Python veriﬁer
(scripts/verify_green22_v2.py) exhaustively enumerates all 41,234 integer pairs (x, y) with
3 ≤y ≤x and xy ≤12,500 and veriﬁes c(x + y)̸ = c(xy) with zero violations.
Remarkably, Theorem 5.3 beats the optimal 2-pass interval ceiling for r = 4 (N = 8,144) by
+53.5%. Inspecting the tail [8,000, 12,500] of the witness reveals why: whereas a pure interval
colouring treats even and odd integers identically, the SAT witness spontaneously develops a
sharp parity bias in the tail (colour 0 absorbs 1,218 odd vs. 905 even integers in [8,000, 12,500],
while colour 2 absorbs 1,031 even vs. 548 odd integers; Figure 1(b)), discovering a ﬁnite-range
hybrid of our 2-pass interval engine (Theorem 3.2) and our odd-independent arithmetic strategy
(Theorem 5.1)!
8


0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
4.0
log10 (n)
r = 2
(exact N=53)
r = 3
(exact N=773)
r = 4 2-pass
(N=8,144)
[1,6]
[10,20][21,53]
[1,8]
[9,17]
[33,89] [90,260][261,773]
[1,8]
[9,17][18,44][45,104][105,305][306,908][909,2717]
[2718,8144]
(a) 2-Pass Cyclic Intervals Hit Exact N0(2) −1, N0(3) −1
Colour 0
Colour 1
Colour 2
Colour 3
0
2
4
6
8
10
12
Bin upper endpoint n/103 (bin width 500)
0.0
0.2
0.4
0.6
0.8
1.0
Fraction assigned to colour 0
(b) Emergent Parity-Split Tail in r = 4 Witness (N = 12,500)
Odd integers in tail-dominant colour 0
Even integers in colour 0
2-pass interval ceiling (N = 8,144)
Figure 1: (a) Log-scale interval structure of the 2-pass cyclic engine (Lemma 3.1), which hits the
exact extremal values N0(2) −1 = 53 and N0(3) −1 = 773 and reaches N = 8,144 at r = 4.
(b) Parity breakdown of the certiﬁed r = 4 SAT witness (N = 12,500, Theorem 5.3), showing
spontaneous odd/even colour specialization past the 2-pass interval ceiling 8,144.
2
4
6
8
10
Number of colours r
2
4
6
8
10
log10 (Threshold Lower Bound on N0(r))
Crossover
at r = 6
(a) Constructive Lower-Bound Hierarchy (r = 1 … 10)
1-pass threshold (3r + 9)/2 (Green--Sawhney)
Thm 3.2: 2-pass cyclic 4
3 ⋅9r −9 ⋅3r + 5 (r ≥3)
Thm 5.1: odd + 2-pass even 16r −1 −11 ⋅4r −1 + 6 (r ≥4)
Exact Lean-certified N0(1. . 3) = 9, 54, 774
Certified SAT lower bound N0(4) ≥12,501
0
20
40
60
80
100
Prime modulus p
0.30
0.35
0.40
0.45
0.50
Density of independent residue classes
(b) Infinite Independent Modular Classes (Thm 4.1, p ≤97)
Exact density p −1
2p (Thm 4.1(i): a(a −4) QNR mod p)
Asymptotic limit 1
2 (matched at p = 2 by odd integers)
p = 2: odd integers {n ≡1 (mod 2)} (density 1/2)
Figure 2: (a) Constructive lower-bound hierarchy across r = 1, . . . , 10, comparing the 1-pass
(3r + 7)/2 remark, our Lean-veriﬁed 2-pass Ω(9r) family (Theorem 3.2), our odd + 2-pass even
Ω(16r−1) family (Theorem 5.1, overtaking Theorem 3.2 at r = 6), exact Lean-certiﬁed thresholds
9, 54, 774, and N0(4) ≥12,501. (b) Exact density (p −1)/(2p) of inﬁnite independent residue
classes modulo all 24 odd primes p ≤97 (Theorem 4.1(i)), converging to the p = 2 odd-integer
density 1/2.
Table 2: Exact quantitative comparison of constructive threshold lower bounds on N0(r) and
certiﬁed bounds for r = 1, . . . , 10 (every column reports threshold bounds N = (colouring length)+
1, veriﬁed in exact integer arithmetic by scripts/verify_green22_v2.py).
r
1-Pass (3r+9)/2
Thm 3.2 ( 4
3 ·9r−9·3r+5, r≥3)
Thm 5.1 (16r−1−11·4r−1+6, r≥4)
Certiﬁed N0(r)
Certiﬁed N̸=
0 (r)
1
6
— (1-pass 9)
—
= 9
= 12
2
9
— (opt. 2-pass 54)
—
= 54
= 54
3
18
734 (opt. 774)
—
= 774
= 774
4
45
8,024 (opt. 8,145)
3,398
≥12,501
≥12,501
5
126
76,550
62,726
≥76,550
≥76,550
6
369
702,032
1,037,318
≥1,037,318
≥1,037,318
7
1,098
6,357,614
16,732,166
≥16,732,166
≥16,732,166
8
3,285
57,336,584
268,255,238
≥268,255,238
≥268,255,238
9
9,846
516,383,510
4,294,246,406
≥4,294,246,406
≥4,294,246,406
10
29,529
4,648,514,432
68,716,593,158
≥68,716,593,158
≥68,716,593,158
9


6
Machine-Checked Lean 4.36.0 Veriﬁcation and Zero-Float Au-
dit
All theorems and certiﬁcates are veriﬁed at two independent layers in the public MIT-licensed com-
panion repository https://github.com/lluiseriksson/green-problem-22-certified-ramsey-v2:
1. Layer 1 (Standalone Lean 4.36.0, Mathlib-Free): lean/Green22Proof774.lean (44,755
lines, mechanically compiled from the 1,039-step backward-trimmed LRAT proof) and lean/
Green22Core.lean compile cleanly under lean -DwarningAsError=true with 26/26 public
theorems, zero sorry, zero native_decide, and zero custom axioms. Automated ax-
iom auditing (lean/AuditAxioms.lean) conﬁrms that 3 theorems use no axioms, 3 use only
[propext], 7 use only [propext, Quot.sound] (including every single upper bound N0(1) ≤9,
N̸=
0 (1) ≤12, N̸=
0 (2) ≤54, N̸=
0 (3) ≤774—zero Classical.choice!), and 13 use only standard
core axioms [propext, Classical.choice, Quot.sound] (Table 3).
2. Layer 2 (Pure-Stdlib AST-Audited Zero-Float Veriﬁer): scripts/verify_green22_
v2.py uses strictly Python int (zero float, zero / true-division operators, zero external li-
braries), passes its own AST self-audit (ZERO_FLOAT_AST_CLEAN, 0 violations), independently
veriﬁes all 5 quantitative blocks (including all 41,234 weak pairs for N = 12,500, indepen-
dent LRAT hint replay for N = 774, optimal 2-pass r = 4 up to 8,144, and QNR/p-adic
tables across all 24 odd primes p ≤97), and emits deterministic digest master_sha256:
3b72397d3ba38fbb15fd72fc17b60e616797cd06141eb9527ac278a247a48451.
Honest formalization boundary.
Every ﬁnite exact threshold in Theorem 2.1, the general
2-pass engine (Lemma 3.1), both closed-form exponential families (Theorems 3.2 and 5.1), and
both directions of the modular and p-adic independence characterizations (Theorem 4.1) are for-
malized end-to-end in Lean 4.36.0. Two auxiliary items are proved analytically / computationally
outside the Lean kernel: the Jacobsthal character-sum count (p −1)/2 in Theorem 4.1(i) (proved
analytically above and veriﬁed exhaustively for all 24 odd primes p ≤97 in Python) and the
12,500-integer r = 4 witness of Theorem 5.3 (veriﬁed exhaustively across all 41,234 pairs by the
zero-ﬂoat AST-audited Python veriﬁer).
Reproducibility and Provenance
All Lean 4.36.0 proofs, CNF/DRUP certiﬁcates, the r = 4 witness, the zero-ﬂoat AST-audited ver-
iﬁer, the pytest suite, and ﬁgure scripts are archived under MIT license at https://github.com/
lluiseriksson/green-problem-22-certified-ramsey-v2 (release v1.0.0, GitHub Actions CI
green). Veriﬁcation commands:
python scripts/verify_green22_v2.py
pytest -v tests/test_green22_v2.py
lean -DwarningAsError=true -o lean/Green22Proof774.olean lean/Green22Proof774.lean
LEAN_PATH=lean lean -DwarningAsError=true -o lean/Green22Core.olean lean/Green22Core.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
References
[1] B. Green, 100 Open Problems, manuscript (Problem 22: Monochromatic {x + y, xy}), Univer-
sity of Oxford, updated 2024.
[2] J. Moreira, Monochromatic sums and products in N, Ann. of Math. (2) 185 (2017), no. 3,
1069–1090.
10


Table 3:
Complete axiom-audited ledger of all 26 standalone Lean 4.36.0 theorems in
Green22Proof774.lean and Green22Core.lean (-DwarningAsError=true, zero sorry, zero
native_decide, zero custom axioms). Shorthand: ∅= no axioms; P = propext; Q = Quot.sound;
C = Classical.choice.
#
Lean 4 Theorem Identiﬁer
Ref.
Formalized Mathematical Statement
Ax.
1
weak_implies_strict
Def 1.1
Every weak good colouring is strict good
(N0(r) ≤N̸=
0 (r))
∅
2
weak_mono
Def 1.1
Monotonicity of weak good colourings in N
∅
3
strict_mono
Def 1.1
Monotonicity of strict good colourings in N
∅
4
four_mul_le_sum_sq
Eq. (2)
Exact AM–GM bound 4xy ≤(x + y)2 over N
P, C, Q
5
bilinear_prod_lower
Eq. (1)
Exact bilinear bound B(x + y −B) ≤xy for
B ≤y ≤x
P, C, Q
6
has_weak_r1_8
Thm 2.1
N0(1) > 8 (HasGoodWeak 1 8)
P, Q
7
no_weak_r1_9
Thm 2.1
N0(1) ≤9 via (3, 3) 7→{6, 9}
P, Q
8
has_strict_r1_11
Thm 2.1
N̸=
0 (1) > 11 (HasGoodStrict 1 11)
P, Q
9
no_strict_r1_12
Thm 2.1
N̸=
0 (1) ≤12 via (4, 3) 7→{7, 12}
P, Q
10
has_weak_r2_53
Thm 2.1
N0(2) > 53 via 4-interval 2-pass schedule
P, C, Q
11
no_strict_r2_54
Thm 2.1
N̸=
0 (2) ≤54 via explicit strict 9-cycle
P
12
no_weak_r2_54
Thm 2.1
N0(2) ≤54 (corollary of strict 9-cycle)
P
13
has_weak_r3_773
Thm 2.1
N0(3) > 773 via algebraic 6-interval 2-pass
schedule
P, C, Q
14
no_strict_r3_774
Thm 2.1
Unconditional N̸=
0 (3) ≤774 (S3 reduction +
LRAT kernel)
P, Q
15
no_weak_r3_774
Thm 2.1
Unconditional N0(3) ≤774
P, Q
16
two_pass_engine
Lem 3.1
Uniﬁed 2-pass cyclic interval engine for
arbitrary r ≥1, B ≥3
P, C, Q
17
two_pass_9pow_lower_bound
Thm 3.2
Closed-form N0(r) ≥(4 · 3r−1 −9)3r + 5 for
all r ≥3
P, C, Q
18
odd_integers_independent
Thm 4.1(i)
Odd integers {n ≡1 (mod 2)} form an
inﬁnite independent set
P, Q
19
qnr_residue_class_independent
Thm 4.1(i)
a2 −4a QNR mod p =⇒{n ≡a (mod p)}
independent
P, C, Q
20
qr_residue_class_not_independent
Thm 4.1(i)
a2 −4a square (0 or QR) mod odd
p =⇒∃3 ≤y < x mono.
P, C, Q
21
odd_padic_valuation_independent
Thm 4.1(ii)
Odd m = 2k + 1 =⇒Vp,m independent for
every prime p
P, C, Q
22
even_2adic_not_independent
Thm 4.1(ii)
p = 2, even m = 2k ≥2 =⇒V2,2k not
independent
P, C, Q
23
even_oddprime_val0_not_independent
Thm 4.1(ii)
Odd prime p, m = 0 =⇒Vp,0 not
independent
P, C, Q
24
even_oddprime_pos_not_independent
Thm 4.1(ii)
Odd prime p, m = 2k ≥2 =⇒Vp,2k not
independent
P, C, Q
25
odd_plus_two_pass_16pow_lower_bound
Thm 5.1
Odd + 2-pass even
N0(r) ≥16r−1 −11 · 4r−1 + 6 (∀r ≥4)
P, C, Q
26
Green22Proof774.strict_r3_774_unsat_sym
Thm 2.1
Pure-kernel 1,039-step LRAT refutation of
r = 3, N = 774 (c(7) = 0, c(12) = 1)
P
11


[3] B. Green and M. Sawhney, Bounds for monochromatic solutions to {x + y, xy}, preprint
arXiv:2511.09365, November 2025.
[4] N. Hindman, Partitions and sums and products of integers, Trans. Amer. Math. Soc. 247
(1979), 227–245.
[5] M. Bowen, Monochromatic products and sums in 2-colorings of N, Adv. Math. 462 (2025),
110095 (arXiv:2205.12921).
[6] R. Alweiss, Monochromatic sums and products of polynomials, Discrete Analysis 2024:5
(arXiv:2307.08901).
[7] S. Korsky, Forcing and avoiding monochromatic pairs {x + y, xy}, preprint, November 2026.
12

