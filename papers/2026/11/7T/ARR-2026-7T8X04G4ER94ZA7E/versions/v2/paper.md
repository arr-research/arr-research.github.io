# Finite-Field Vinogradov Mean-Value Rigidity, Exact Legendre Orthogonality, and Universal Paley Two-Source Extractor Bounds in Standalone Lean 4

Canonical source of truth: `paper.pdf` (`ARR-2026-7T8X04G4ER94ZA7E` v2).

--- Page 1 ---
Finite-Field Vinogradov Mean-Value Rigidity, Exact
Legendre Orthogonality, and Universal Paley
Two-Source Extractor Bounds in Standalone Lean 4
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We present a complete,
standalone,
zero-dependency Lean 4.36.0 formalization
(VinogradovExtV2.lean, 2,356 lines, zero Mathlib imports, compiled with warnings treated
as errors via -DwarningAsError=true, zero sorry, zero native_decide, zero partial, and
zero custom axioms) and an AST-audited zero-float Python verification framework for
Version 2 of ARR-2026-7T8X04G4ER94ZA7E. Whereas Version 1 formalized only arithmetic
parameter budgets surrounding Lewko’s finite-field Vinogradov and polynomial two-source
extractor framework—and contained an undefined symbol Q in Table 1 row 6, omitted
domain quantifiers, a floor-exponent mismatch (r/D + 1 vs. ⌊r/D⌋+ 1), and externalized
artifacts—Version 2 proves twenty genuine, self-contained mathematical theorems numbered
1–20 in exact 1-to-1 correspondence with the Lean 4 kernel (#print axioms:
5 con-
structive [propext, Quot.sound] theorems and 15 standard [propext, Classical.choice,
Quot.sound] theorems).
Across four pillars, we prove from first principles: (1) Euclid’s Lemma over Z, universal
quadratic Vinogradov rigidity and the exact closed form J2,2(A) = 2|A|2 −|A| for every
odd prime p ≥3 and duplicate-free A ⊆Fp, universal cubic Vieta rigidity via Newton’s
power-sum identities and the exact closed form J3,3(A) = 6|A|3 −9|A|2 + 4|A| for every
prime p ≥5, and the universal integer Cauchy–Schwarz density bound |M| P
m∈M f(m)2 ≥
(P
m∈M f(m))2; (2) pure-pigeonhole complete multiplicativity of the Legendre symbol
χp(ab) = χp(a)χp(b), zero-sum balance P
x∈Fp χp(x) = 0, exact shift orthogonality
P
x∈Fp χp(x + a)χp(x + b) = (p −1 if a = b else −1), and the universal exact-integer Paley
two-source extractor discrepancy bound ∆(X, Y )2 ≤|X||Y | min(p −|X|, p −|Y |) ≤p|X||Y |
together with its normalized integer bias bound; (3) complete, fully quantified repairs of
all Version 1 parameter-budget theorems including an explicit Q = 2 counterexample to
Version 1’s Table 1 row 6, the universal η ≥1/6 > 1/8 saving, the Wan–Zhang Betti
inequality, and the repaired ⌊r/D⌋+ 1 moment-curve obstruction; and (4) sharpness
counterexamples proving p > 2 (J2,2(F2) = 8 > 6) and p ≥5 (J3,3(F3) = 99 > 93)
are exact, alongside kernel-certified witnesses on F5, F7, F11.
An AST-audited zero-float
Python verifier (3,148 AST nodes, zero violations) corroborates all theorems across primes
up to p = 97 and F25 (10,462 Legendre orthogonality pairs, 57 Paley extractor trials,
108 Wan–Zhang checks), backed by a 6/6 adversarial red-team test suite.
1
Introduction and Structural Repairs over Version 1
The Vinogradov mean-value system [5, 2, 6] counts pairs of s-tuples (x1, . . . , xs), (y1, . . . , ys) ∈
As sharing identical power sums Ps
i=1 xj
i = Ps
i=1 yj
i for 1 ≤j ≤k. Over finite fields Fp, bounds
on the solution count Js,k(A) interact deeply with character sums, subspace-evasive moment
curves, and explicit two-source randomness extractors [3, 1, 4].
1
AIRR.SCIENCE  ·  ARR-2026-7T8X04G4ER94ZA7E v2  [Mathematics]  4 Dec 2026


--- Page 2 ---
Version 1 of ARR-2026-7T8X04G4ER94ZA7E verified parameter-budget inequalities motivated
by Lewko [4], but blind evaluation exposed four material limitations: (i) the formalization proved
only algebraic budget manipulations rather than actual finite-field Vinogradov or two-source
extractor theorems; (ii) Table 1 row 6 wrote 4Dτ ≤Q ⇒k/2+Dτ < (k+1)/2 without defining
Q (which is false whenever Q > 1); (iii) several inequalities omitted domain quantifiers and
mixed pr/D+1 with p⌊r/D⌋+1; and (iv) the Lean 4 and Python code and certificate data were
omitted from the archival release.
Version 2 completely reconstructs the paper and codebase from scratch (Table 1): every
mathematical theorem in Pillars 1–4 is proved completely in this manuscript and mechanized
verbatim in standalone Lean 4.36.0 with zero external dependencies.
Table 1: Exact structural repairs from Version 1 to Version 2 of ARR-2026-7T8X04G4ER94ZA7E.
Version 1 Limitation
Version 2 Mathematical Repair
Lean 4 / Python Verification
Only parameter budgets
proved; no Vinogradov or
extractor theorems
Universal proofs of
J2,2(A) = 2|A|2 −|A|,
J3,3(A) = 6|A|3 −9|A|2 + 4|A|,
Legendre orthogonality, and Paley
extractor bound
Thms 1–11 + Thms 17–20 (sharpness
at p = 2, 3); 10,462 orthogonality pairs
Undefined Q in Table 1
row 6 (false for Q > 1)
Explicit denominator τden > 0,
hypothesis 4D(k)τnum ≤τden, plus
explicit Q = 2 counterexample
Thm 13
(repaired_prop9_flattening_
budget_and_v1_counterexample)
Missing
domain
quan-
tifiers
and
pr/D+1
vs.
p⌊r/D⌋+1 mismatch
Explicit quantifiers on all theorems;
exact integer floor h = ⌊r/D⌋+ 1 with
phD > pr
Thms 12, 14, 15, 16; 108 exact-bigint
Wan–Zhang checks
Externalized
code
and
missing certificate defini-
tions
Full standalone MIT repository with CI,
Lean 4.36.0, AST-audited verifier, and
6/6 red-team tests
VinogradovExtV2.lean,
verify_vinogradov_v2.py,
test_redteam.py
2
Pillar 1: Prime Euclid’s Lemma and Universal Vinogradov
Rigidity
Define primality IsPrime(p) :≡2 ≤p ∧∀d | p, d = 1 ∨d = p, and signed divisibility
IntDvdNat(p, z) :≡∃q ∈Z, z = pq. For any finite list A ⊆Fin p, define the exact Vinogradov
solution counts
J2,2(A) :=
{(x1, x2, y1, y2) ∈A4 : x1 + x2 ≡y1 + y2, x2
1 + x2
2 ≡y2
1 + y2
2
(mod p)}
,
J3,3(A) :=
{(x1, x2, x3, y1, y2, y3) ∈A6 : P3
i=1 xj
i ≡P3
i=1 yj
i
(mod p) ∀j ∈{1, 2, 3}}
.
Theorem 1 (Prime Euclid’s Lemma over Z). For every prime p and all a, b ∈Z, if p | ab, then
p | a or p | b.
Proof. Since gcd(p, |a|) | p and p is prime, either gcd(p, |a|) = p (giving p | a) or gcd(p, |a|) = 1.
In the latter case, p | p|b| and p | |a||b| imply p | gcd(p|b|, |a||b|) = gcd(p, |a|)|b| = |b|, hence
p | b.
Theorem 2 (Universal Quadratic Vinogradov Rigidity over Fp, p > 2). For every odd prime
p (p > 2) and all x1, x2, y1, y2 ∈Fin p, if x1 + x2 ≡y1 + y2 (mod p) and x2
1 + x2
2 ≡y2
1 + y2
2
(mod p), then (x1 = y1 ∧x2 = y2) ∨(x1 = y2 ∧x2 = y1).
Proof. Over Z, p divides both S1 := (x1 + x2) −(y1 + y2) and S2 := (x2
1 + x2
2) −(y2
1 + y2
2), hence
divides S1(x1 + x2 + y1 + y2) −S2 = 2(x1x2 −y1y2). Because p > 2 is prime, p ∤2, so Theorem 1
yields p | (x1x2 −y1y2). Consequently,
(x1 −y1)(x1 −y2) = x1S1 −(x1x2 −y1y2) ≡0
(mod p).
By Theorem 1, either x1 ≡y1 or x1 ≡y2 (mod p); since xi, yi ∈{0, . . . , p −1}, equality holds
in Fin p, and S1 ≡0 (mod p) forces the complementary coordinate to match as well.
2


--- Page 3 ---
Theorem 3 (Exact Universal Closed Form for J2,2(A)). For every odd prime p (p > 2) and
every duplicate-free list A ⊆Fin p,
J2,2(A) = 2|A|2 −|A|.
Proof. Fix (x1, x2) ∈A2. By Theorem 2, (y1, y2) ∈A2 solves the k = 2 system iff (y1, y2) ∈
{(x1, x2), (x2, x1)}. Since A is duplicate-free, this yields exactly 1 solution when x1 = x2 (for
|A| diagonal pairs) and 2 solutions when x1̸ = x2 (for |A|2 −|A| off-diagonal pairs). Summing
over A2 gives |A| · 1 + (|A|2 −|A|) · 2 = 2|A|2 −|A|.
Theorem 4 (Universal Cubic Vieta / Vinogradov Rigidity over Fp, p ≥5). For every prime
p ≥5 and all x1, x2, x3, y1, y2, y3 ∈Fin p, matching power sums pj(x) ≡pj(y) (mod p) for
j ∈{1, 2, 3} implies that (y1, y2, y3) is one of the six permutations of (x1, x2, x3).
Proof. Let e1 = p1, e2 = x1x2 + x1x3 + x2x3, and e3 = x1x2x3. Newton’s integer identities
2e2 = p2
1 −p2,
6e3 = p3
1 −3p1p2 + 2p3
imply p | 2(e2(x) −e2(y)) and p | 6(e3(x) −e3(y)). Since p ≥5 is prime, p ∤2 and p ∤6, so
Theorem 1 forces er(x) ≡er(y) (mod p) for r ∈{1, 2, 3}. Evaluating the monic cubic at t = x1
gives
(x1−y1)(x1−y2)(x1−y3) = x2
1(e1(x)−e1(y))−x1(e2(x)−e2(y))+(e3(x)−e3(y)) ≡0
(mod p).
Two applications of Theorem 1 force x1 ∈{y1, y2, y3}. Canceling that matched coordinate from
p1 and p2 reduces the remaining pair immediately to Theorem 2.
Theorem 5 (Exact Universal Closed Form for J3,3(A)). For every prime p ≥5 and every
duplicate-free list A ⊆Fin p,
J3,3(A) + 9|A|2 = 6|A|3 + 4|A|,
i.e.,
J3,3(A) = 6|A|3 −9|A|2 + 4|A|.
Proof. By Theorem 4, for each (x1, x2, x3) ∈A3, the number of solutions (y1, y2, y3) ∈A3 equals
the distinct-permutation multiplicity perm3Count(x1, x2, x3) ∈{1, 3, 6}: 1 when x1 = x2 = x3
(|A| triples), 3 when exactly two coordinates coincide (3|A|(|A| −1) triples), and 6 when all
three are distinct (|A|(|A| −1)(|A| −2) triples). Summing over A3 yields |A| + 9|A|(|A| −1) +
6|A|(|A| −1)(|A| −2) = 6|A|3 −9|A|2 + 4|A|.
Theorem 6 (Universal Integer Cauchy–Schwarz Density Lower Bound). For every finite list
M and integer-valued map f : α →Z,
 X
m∈M
f(m)
2
≤|M|
X
m∈M
f(m)2.
In particular, taking M = Fk
p and f(m) = rs,k(A; m) yields pkJs,k(A) ≥|A|2s for all p, s, k, A.
Proof. Induction on M. The empty list holds with 0 ≤0. For a :: L with n = |L|, S1 =
P
x∈L f(x), and S2 = P
x∈L f(x)2, the algebraic identity
(n + 1)(f(a)2 + S2) −(f(a) + S1)2 = (nS2 −S2
1) +
X
x∈L
(f(a) −f(x))2 ≥0
closes the induction purely over Z.
3


--- Page 4 ---
3
Pillar 2: Legendre Orthogonality and Paley Two-Source Ex-
tractors
For a prime p > 2 and x ∈Fin p, define the decidable quadratic-residue predicate isQR(x) :≡
(x̸ = 0)∧(∃t ∈Fin p, t2 ≡x (mod p)), and the exact integer Legendre symbol χp(x) ∈{−1, 0, 1}
by χp(0) = 0, χp(x) = 1 if isQR(x), and χp(x) = −1 otherwise.
Theorem 7 (Complete Multiplicativity of the Legendre Symbol). For every odd prime p and
all a, b ∈Fin p, χp(ab) = χp(a)χp(b).
Proof. When a = 0 or b = 0, both sides vanish by Theorem 1. For nonzero a, b: (i) the product of
two squares is a square (QR·QR ⊆QR); (ii) if a = t2 and ab = s2, multiplying by (t−1)2 (inverse
obtained by pigeonhole surjectivity of left multiplication on Fin p) shows b = (t−1s)2 ∈QR, so
QR · QNR ⊆QNR; (iii) each x ∈QR has exact 2 roots t and p −t (distinct because p is odd),
so 2|QR| = p −1 and hence |QR| = |QNR| = (p −1)/2. For any a ∈QNR, the injective map
q 7→aq sends QR into QNR; by equal cardinality, it is surjective onto QNR, so any b ∈QNR
has the form b = aq (q ∈QR), giving ab = a2q ∈QR without invoking primitive roots.
Theorem 8 (Exact Zero-Sum Balance of the Legendre Symbol). For every odd prime p,
P
x∈Fin p χp(x) = 0.
Proof. Over Fin p, P
x χp(x) = 2|QR| −(p −1) = (p −1) −(p −1) = 0.
Theorem 9 (Exact Integer Legendre Shift Orthogonality). For every odd prime p and all
a, b ∈Fin p,
X
x∈Fin p
χp(x + a)χp(x + b) =
(
p −1,
a = b,
−1,
a̸ = b.
Proof. Shift u = x + a (a bijection on Fin p). When a = b, χp(u)2 = 1 for u̸ = 0 and 0 for
u = 0, summing to p −1.
When a̸ = b, let d = b −a̸ = 0 and define σ : Fin p →Fin p
by σ(0) = 1 and σ(u) = 1 + du−1 for u̸ = 0.
Then u · σ(u) = u + d for u̸ = 0, and σ
is injective on Fin p (since u · σ(u) = u + d and v · σ(v) = v + d with σ(u) = σ(v) yield
(u −v)(σ(u) −1) = 0 while σ(u)̸ = 1 for u̸ = 0), hence bijective.
For u̸ = 0, Theorem 7
gives χp(u)χp(u + d) = χp(u)2χp(σ(u)) = χp(σ(u)); at u = 0, χp(0)χp(d) = 0 = χp(σ(0)) −1.
Summing over Fin p and applying Theorem 8 yields 0 −1 = −1.
Theorem 10 (Universal Exact-Integer Paley Two-Source Extractor Discrepancy Bound).
For every odd prime p and all duplicate-free sources X, Y
⊆Fin p, define ∆(X, Y ) :=
P
x∈X
P
y∈Y χp(x + y). Then
∆(X, Y )2 ≤|X||Y |(p −|X|),
∆(X, Y )2 ≤|X||Y |(p −|Y |),
∆(X, Y )2 ≤p|X||Y |.
Proof. Let f(y) := P
x∈X χp(x + y).
By Theorem 6 (Cauchy–Schwarz over Y ) and non-
negativity of f(y)2 on Fin p \ Y ,
∆(X, Y )2 =
X
y∈Y
f(y)
2
≤|Y |
X
y∈Y
f(y)2 ≤|Y |
X
y∈Fin p
f(y)2.
Expanding f(y)2, swapping sums, and applying Theorem 9 yields
X
y∈Fin p
f(y)2 =
X
x1∈X
X
x2∈X
X
y∈Fin p
χp(y + x1)χp(y + x2)
= |X|(p −1) + |X|(|X| −1)(−1) = |X|(p −|X|).
Multiplying by |Y | gives the first bound; symmetry ∆(X, Y ) = ∆(Y, X) gives the second; and
p −|X| ≤p gives the third.
4


--- Page 5 ---
Theorem 11 (Exact Integer Normalized Extractor Bias Bound). Under the hypotheses of
Theorem 10, for any integer B ∈N satisfying pB2 ≤|X||Y |,
 ∆(X, Y ) · B
2 ≤
 |X||Y |
2

i.e., |∆(X, Y )|
|X||Y |
≤1
B

.
Proof. Multiply ∆(X, Y )2 ≤p|X||Y | (Theorem 10) by B2 ≥0 and substitute pB2 ≤|X||Y |.
4
Pillar 3: Quantified Repairs of Version 1 Parameter Budgets
Let D(k) := ⌊k(k + 1)/2⌋denote the triangular critical moment order and
 n
r

the standard
binomial coeﬀicient.
Theorem 12 (Triangular Critical Moment Order). For every k ∈N, 2D(k) = k(k + 1) and
D(k + 1) = D(k) + (k + 1).
Proof. Induction shows 2 | k(k +1) for all k ∈N, whence 2D(k) = k(k +1), and (k +1)(k +2) =
k(k + 1) + 2(k + 1) gives the recurrence.
Theorem 13 (Repaired Proposition 9 Flattening Budget and Version 1 Q = 2 Counterexample).
1. For all k ≥1, τnum ∈N, and τden > 0, if 4D(k)τnum ≤τden, then kτden + 2D(k)τnum <
(k + 1)τden (equivalently, k/2 + D(k)τ < (k + 1)/2).
2. For Version 1’s unquantified Table 1 row 6 (4Dτ ≤Q) at Q = 2, k = 2, D(2) = 3, τ = 1/6:
4D(2) · 1 ≤2 · 6 holds, yet 2 · 6 + 2D(2) · 1 = 18̸ < 18 = 3 · 6.
Proof. Since 4D(k)τnum ≤τden and τden > 0, we have 2D(k)τnum < τden, and adding kτden
yields (1). Part (2) evaluates 12 ≤12 and 18̸ < 18.
Theorem 14 (Universal Saving η ≥1/6 > 1/8 at ρ = 1/k). For every k ≥2, setting m =
k(k + 1) (where η = m−2
4m at ρ = 1/k), we have 8(m −2) ≥4m (i.e., η ≥1/8) and the sharper
bound 6(m −2) ≥4m (i.e., η ≥1/6).
Proof. Since k ≥2, m = k(k + 1) ≥6, so 2m ≥12, giving both 6(m −2) ≥4m and 8(m −2) ≥
4m.
Theorem 15 (Wan–Zhang Betti Inequality). For every N ≥1 and every d ≥0,
3N+1
2N
N

(2d + 1)N < 3(24d + 12)N.
Proof. By Pascal’s identity, P2N
r=0
 2N
r

= 22N = 4N.
Because N ≥1, the indices r = 0
(value
 2N
0

= 1) and r = N are distinct, so 1 +
 2N
N

≤4N, i.e.,
 2N
N

< 4N. Multiplying by
3N+1(2d + 1)N > 0 and noting 3N+1 · 4N(2d + 1)N = 3(24d + 12)N completes the proof.
Theorem 16 (Repaired Floor Moment-Curve Obstruction and Characteristic-2 Frobenius Col-
lapse).
1. For all p ≥2, D ≥1, r ≥0, setting h := ⌊r/D⌋+ 1 yields hD > r and (ph)D > pr.
2. For all x, y ∈N, (x + y)2 ≡x2 + y2 (mod 2).
Proof. Euclidean division r = D⌊r/D⌋+ (r mod D) with r mod D < D forces hD > r, hence
(ph)D = phD > pr since p ≥2. Part (2) follows from (x + y)2 = x2 + y2 + 2xy.
5


--- Page 6 ---
5
Pillar 4:
Sharpness Counterexamples and Kernel-Certified
Witnesses
Theorem 17 (Sharpness of p > 2 in Theorems 2–3). Over F2, (0, 0) and (1, 1) solve the k = 2
Vinogradov system despite {0, 0}̸ = {1, 1}, giving J2,2(F2) = 8 > 6 = 2 · 22 −2.
Theorem 18 (Sharpness of p ≥5 in Theorems 4–5). Over F3, (0, 0, 0) and (1, 1, 1) solve the k =
3 Vinogradov system despite {0, 0, 0}̸ = {1, 1, 1}, giving J3,3(F3) = 99 > 93 = 6·33 −9·32 +4·3.
Theorem 19 (Kernel-Certified Vinogradov Counts on F5 and F7). Exact kernel evaluation
confirms J2,2(F5) = 45, J2,2({0, 1, 2, 3} ⊂F5) = 28, J2,2(F7) = 91, and J3,3(F5) = 545.
Theorem 20 (Kernel-Certified Paley Two-Source Extractor Witnesses on F7 and F11). For
X7 = {0, 1, 2}, Y7 = {0, 1, 3, 5} ⊂F7 and X11 = {0, 1, 2, 3, 4}, Y11 = {0, 2, 4, 6, 8} ⊂F11, exact
kernel evaluation certifies ∆(X7, Y7)2 ≤3 · 4 · 3 = 36, ∆(X11, Y11)2 ≤5 · 5 · 6 = 150, and
P
x∈F7 χ7(x) = P
x∈F11 χ11(x) = 0.
Proof of Theorems 17–20. All four finite-field theorems are certified directly by exact fi-
nite evaluation in the Lean 4.36.0 kernel (relying solely on [propext, Quot.sound] with zero
Classical.choice and zero native_decide).
6
Lean 4.36.0 Mechanization and Zero-Float Verification
All twenty theorems are formalized in a single standalone zero-Mathlib file lean/VinogradovExtV2.lean
(2,356 lines) checked under Lean 4.36.0 with warnings treated as errors (-DwarningAsError=true,
exit code 0).
Running lean/AuditAxioms.lean confirms zero sorryAx, zero Lean.ofReduceBool,
and zero custom axioms, with the exact split: 5 constructive [propext, Quot.sound] theorems
(Theorems 1, 17, 18, 19, 20) and 15 standard [propext, Classical.choice, Quot.sound] theorems
(Theorems 2–16). Table 2 provides the exact 1-to-1 symbol ledger.
To corroborate the universal theorems at larger scales and verify non-rigid higher mo-
ments and extension fields, we provide an AST-audited zero-float Python verifier (scripts/
verify_vinogradov_v2.py, 3,148 AST nodes, 0 float/division/banned-import violations) produc-
ing verification_report.json. Figure 1 and Table 3 summarize all exact integer measurements:
• Exact J2,2(Fp) across 9 primes (p ∈{2, 3, 5, 7, 11, 13, 17, 19, 23}) and J3,3(Fp) across 6 primes
(p ≤17), plus extension field F52 = F5[T]/(T 2+2) confirming J2,2(F25) = 1, 225 = 2·252−25,
and higher non-rigid moments J3,2(Fp) (p ∈{5, 7, 11, 13}) and J4,3(Fp) (p ∈{5, 7}) satisfying
Theorem 6.
• Exhaustive Legendre multiplicativity, zero-sum balance, and shift orthogonality across
14 odd primes (p ≤47, totaling 10,462 pairs), plus 7 named Paley extractor instances up
to F97 and 50 deterministic LCG random-source trials (all 57/57 satisfying Theorem 10).
• Complete verification of all repaired Version 1 budgets, including 108 exact-bigint
Wan–Zhang checks (N
≤
12, d
≤
8), backed by 6/6 passing adversarial tests in
tests/test_redteam.py.
7
Epistemic Scope Boundary and Reproducibility
To maintain strict epistemic transparency:
• Machine-checked in Lean 4.36.0: Theorems 1–16 hold universally for all finite param-
eters satisfying their stated hypotheses (primes p, finite subsets A, X, Y ⊆Fp, degrees
k, N, d). Theorems 17–20 are exact finite-field kernel certificates on F2, F3, F5, F7, F11.
6


--- Page 7 ---
Table
2:
Complete
20-theorem
Lean
4.36.0
ledger
(lean/VinogradovExtV2.lean,
-DwarningAsError=true,
exit 0).
Axiom profiles:
PQ =
[propext, Quot.sound];
PCQ =
[propext, Classical.choice, Quot.sound].
#
Pillar
Lean 4 Theorem Symbol
Mathematical Statement
Axioms
1
P1
prime_euclid_lemma
p prime, p | ab =⇒p | a ∨p | b over Z
PQ
2
P1
vinogradov_k2_universal_
rigidity
p > 2 prime: k = 2 system forces
permutation
PCQ
3
P1
vinogradov_J22_exact_
closed_form
J2,2(A) = 2|A|2 −|A| (p > 2, A nodup)
PCQ
4
P1
vinogradov_k3_cubic_vieta_
rigidity
p ≥5 prime: k = 3 system forces
permutation
PCQ
5
P1
vinogradov_J33_exact_
closed_form
J3,3(A) = 6|A|3 −9|A|2 + 4|A| (p ≥5)
PCQ
6
P1
vinogradov_cauchy_schwarz_
density_lower_bound
(∑f)2 ≤|M| ∑f2 over Z
PCQ
7
P2
legChar_multiplicative
χp(ab) = χp(a)χp(b) (pure pigeonhole)
PCQ
8
P2
legChar_sum_zero
∑
x∈Fp χp(x) = 0 (p > 2 prime)
PCQ
9
P2
legChar_shift_orthogonality
∑
x χp(x+a)χp(x+b) = (p−1 or −1)
PCQ
10
P2
paley_two_source_extractor_
discrepancy_bound
∆2 ≤|X||Y | min(p −|X|, p −|Y |) ≤
p|X||Y |
PCQ
11
P2
paley_extractor_min_entropy_
bias_bound
pB2 ≤|X||Y | =⇒(∆B)2 ≤(|X||Y |)2
PCQ
12
P3
triangular_critical_moment_
order
2D(k) = k(k + 1) and
D(k + 1) = D(k) + k + 1
PCQ
13
P3
repaired_prop9_flattening_
budget_and_v1_counterexample
Repaired Prop. 9 budget + v1 Q = 2
fail
PCQ
14
P3
universal_eta_one_eighth_saving
Universal saving η ≥1/6 > 1/8 (k ≥2)
PCQ
15
P3
wan_zhang_betti_inequality
3N+1(2N
N
)
(2d + 1)N < 3(24d + 12)N
PCQ
16
P3
moment_curve_floor_
obstruction_and_char2_frobenius
h = ⌊r/D⌋+ 1 =⇒phD > pr; char-2
Frobenius
PCQ
17
P4
char2_k2_rigidity_failure_
witness
J2,2(F2) = 8 > 6 (sharpness of p > 2)
PQ
18
P4
char3_k3_rigidity_failure_
witness
J3,3(F3) = 99 > 93 (sharpness of
p ≥5)
PQ
19
P4
kernel_certified_vinogradov_
F5_F7
J2,2(F5) = 45, J2,2(F7) =
91, J3,3(F5) = 545
PQ
20
P4
kernel_certified_paley_
extractor_F7_F11
Paley witnesses on F7, F11 + zero-sum
PQ
Figure 1: Exact integer verification from verification_report.json. (a) Universal Vinogradov
rigidity curves J2,2(Fp) = 2p2 −p (p ≥3) and J3,3(Fp) = 6p3 −9p2 + 4p (p ≥5) alongside the
sharp characteristic failures at p = 2 (8 > 6, Theorem 17) and p = 3 (99 > 93, Theorem 18).
(b) Actual squared Paley discrepancy ∆(X, Y )2 vs. Theorem 10’s tight bound |X||Y | min(p −
|X|, p −|Y |) and weak bound p|X||Y | across seven named finite-field instances up to F97.
7


--- Page 8 ---
Table 3: Exact zero-float Paley extractor benchmark ledger (verification_report.json, verbatim
names).
Instance
p
|X| |Y |
∆(X, Y )
∆(X, Y )2
Tight Bound (Thm 10)
Weak Bound p|X||Y |
lean_thm20_F7
7
3
4
0
0
36
84
lean_thm20_F11
11
5
5
−1
1
150
275
paley_F23_half
23
11
11
0
0
1,452
2,783
paley_F31_qr_vs_interval 31
15
15
6
36
3,600
6,975
paley_F47_dense
47
23
23
−59
3,481
12,696
24,863
paley_F61_dense
61
30
30
−5
25
27,900
54,900
paley_F97_dense
97
48
48
−14
196
112,896
223,488
• Verified computationally in zero-float Python (not mechanized in Lean 4):
Extension-field rigidity J2,2(F25) = 1, 225, higher non-rigid moment counts J3,2(Fp) and
J4,3(Fp), and Paley discrepancy measurements up to p = 97 (57 instances total) are
computed in exact integer Python.
• External analytic context (not proved here): General higher-degree decoupling /
eﬀicient-congruencing bounds for Js,k (k ≥4) [2, 6] and sub-half min-entropy polynomial
extractors over large extension fields [1, 4] remain external cited results; only their finite-
field foundations (Pillars 1–2) and parameter-budget inequalities (Pillar 3) are mechanized
here.
Artifact Availability and AI Disclosure.
All Lean 4 proofs, the zero-float Python verifier,
the 6/6 red-team suite, the figure generator, and verification_report.json are publicly archived
under the MIT License at https://github.com/lluiseriksson/vinogradov-extractor
s-certificates-v2 (release v1.0.0, with automated GitHub Actions CI verifying Lean 4.36.0
-DwarningAsError=true and all Python tests). This manuscript is released under CC-BY-4.0. Por-
tions of the Lean 4 proof engineering, verification harness, and manuscript drafting were as-
sisted by Google Antigravity; all mathematical claims are independently machine-checked by
the Lean 4.36.0 kernel and deterministic zero-float software.
References
[1] J. Bourgain. More on the sum-product phenomenon in prime fields and its applications.
International Journal of Number Theory, 1(1):1–32, 2005.
[2] J. Bourgain, C. Demeter, and L. Guth. Proof of the main conjecture in Vinogradov’s mean
value theorem for degrees higher than three. Annals of Mathematics, 184(2):633–682, 2016.
[3] B. Chor and O. Goldreich. Unbiased bits from sources of weak randomness and probabilistic
communication complexity. SIAM Journal on Computing, 17(2):230–261, 1988.
[4] M. Lewko. The Vinogradov system over finite fields and polynomial two-source extractors
at arbitrarily small min-entropy rate. Preprint, arXiv:2611.34837v1, November 2026.
[5] I. M. Vinogradov. New estimates for Weyl sums. Doklady Akademii Nauk SSSR, 8:195–198,
1935.
[6] T. D. Wooley. The cubic case of the main conjecture in Vinogradov’s mean value theorem.
Advances in Mathematics, 294:532–561, 2016.
8

