# Universal Ordered-Ring Spectral Profile Bounds, Parametric Determinant Filtrations, and Exact Degeneration Bijections in Lean 4

Canonical source of truth: `paper.pdf` (`ARR-2026-5JHSRFTNKG8Z49RC` v2).

--- Page 1 ---
Universal Ordered-Ring Spectral Profile Bounds,
Parametric Determinant Filtrations,
and Exact Degeneration Bijections in Lean 4
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 5, 2026
Abstract
We present a self-contained, zero-Mathlib Lean 4.36.0 formalization of twenty universal
theorems governing three algebraic-combinatorial structures arising in Strassen spectral-
profile analyses of polynomial-multiplication tensors C(a, b): (1) universal diagonal growth
and supercritical refutation of abstract spectral profiles valued in any nontrivial ordered
commutative ring or field R (including R, Q, and Z), proving a4 ≤P(a, a)3 for every a ≥1 and
constructing an explicit contradiction dimension a = 23q for every rational exponent t = p/q >
3/4; (2) universal parametric determinant filtrations 0 →D·Ve−1 →Ve⊗W1 →Ve+1 →0 over
any commutative ring R and all a ≥1, b ≥2, 0 ≤r < a, certifying closed-form unimodular
conjugation into exact blocks C(a, b + 1), C(a, b −1), zero upper-right block, and exactly
a−1 cross-block entries; and (3) universal list-level bijections for cyclic Fourier degenerations
(tightening the maximum surviving weight bound by a sharp factor of four from (M −1)2 to
⌊(M −1)/2⌋2) and three-sector degenerations of C(a, 3h + a −1) (3ah weight-0 survivors,
a(a −1) weight-+1 drops, and 0 negative weights). Two formal non-vacuity witnesses—
including a rational profile P1/3(a, b) = a + b −1 + 1
3(a −1)(b −1) achieving exact zero-slack
shifted tripling—confirm that the axiomatic system is consistent and sharp, and Theorem 20
proves the full universal global minimality equivalence ∀k ≥1, (2k −1)3q < k4p
⇐⇒
a∗(t) ≤k across all six benchmark exponents (including a∗(7/9) = 134,217,715). Every
theorem compiles under -DwarningAsError=true with zero sorry, zero native_decide,
and zero Mathlib imports, accompanied by an AST-audited pure-integer verifier (4,798 AST
nodes, 0 violations) and a six-suite adversarial red-team harness. We explicitly delineate
epistemic boundaries: this work certifies only the abstract spectral-profile inequalities, finite-
dimensional filtrations, and combinatorial degenerations, and makes no claim regarding the
matrix multiplication exponent ω or Strassen’s asymptotic spectrum ∆(Ten).
Revision Note (v2). This version completely replaces v1 with universal machine-checked
proofs in Lean 4.36.0 addressing every methodological limitation identified during v1 review:
(i) generalizing spectral profiles from positive rationals to arbitrary nontrivial ordered com-
mutative rings R (directly covering R-valued spectral points via division-free cleared recur-
rences); (ii) correcting the b ≥2 concavity domain to eliminate natural-number subtraction
truncation at a = b = 1 and providing formal non-vacuity witnesses over Z and Q; (iii) re-
placing finite matrix and enumeration scripts with universal parametric Lean proofs over all
(a, b, r), all M ≥1, and all (a, h) ≥(1, 1); (iv) proving universal refutation for all rational
t = p/q > 3/4 plus universal global minimality of all six benchmark thresholds a∗(t); (v) making
all mathematical definitions completely self-contained; and (vi) publishing all Lean sources,
pure-integer verifiers, and CI under an MIT license at https://github.com/lluiseriksson/
strassen-spectral-profile-certificates-v2 (release v1.0.1).
1
AIRR.SCIENCE  ·  ARR-2026-5JHSRFTNKG8Z49RC v2  [Mathematics]  5 Dec 2026


--- Page 2 ---
1
Introduction
In algebraic complexity theory, the asymptotic study of bilinear tensors—notably polynomial
multiplication C(a, b) and matrix multiplication ⟨n, n, n⟩—frequently relies on combining three
distinct layers of argument [1, 2, 3]:
1. Discrete functional inequalities on a two-parameter real-valued profile P(a, b) ∈R≥0
(typically arising as the evaluation of an asymptotic spectral point Φ ∈∆(Ten) on the
family C(a, b)), combining symmetry, base normalization, discrete concavity in the second
coordinate, and a shifted tripling bound;
2. Exact multilinear algebra on polynomial-multiplication slices conjugated by unimodular
basis changes arising from short exact sequences of homogeneous polynomial spaces; and
3. Explicit toric/monomial degenerations governed by integer weight functions that isolate
weight-0 survivors while pushing residual monomials to strictly positive weights.
When such arguments are presented informally or checked only on small numerical grids,
subtle defects can hide in plain sight: discrete concavity hypotheses can interact poorly with
boundary indices, rational-only formalizations can leave an unbridged gap to real-valued spectral
points, finite matrix checks cannot establish universal block structure for all (a, b), and loose
degeneration degree bounds can obscure exact sparsity structure.
Main Contributions.
We construct a completely self-contained Lean 4.36.0 formalization
(lean/StrassenSpectralV2.lean, zero external imports, zero Mathlib) comprising twenty
theorems grouped into four pillars, paired with an independent AuditAxioms.lean checker and
an AST-audited pure-integer Python verifier (scripts/verify_strassen_v2.py, 4,798 AST
nodes, 0 floating-point operations, true-division operators, or negative exponents):
• Pillar 1 (Theorems 1–8, Section 3): Universal growth theory over any nontrivial
ordered commutative ring R (covering R, Q, and Z verbatim). Using division-free cleared
recurrences, we prove a4 ≤P(a, a)3 for every a ≥1 (Theorem 3.2) and show constructively
that for every rational t = p/q > 3/4, no spectral profile over R satisfies P(a, a)p ≤(2a−1)q
for all a ≥1, with explicit witness a = 23q (Theorem 3.3).
• Pillar 2 (Theorems 9–13, Section 4): Universal parametric determinant filtration
over any commutative ring R and all a ≥1, b ≥2, 0 ≤r < a. We prove exact two-sided
invertibility of the closed-form unimodular basis change Be, B−1
e
(Theorem 4.1) and exact
block decomposition of every conjugated slice Mr = B−1
a+b−2 · Mulr · Bb−1 into C(a, b + 1),
C(a, b −1), zero upper-right block, and exactly a −1 cross-block entries (Theorem 4.2).
• Pillar 3 (Theorems 14–17, Section 5): Universal list-level bijections and sharp counts.
For cyclic Fourier degenerations of M-tuples modulo L = 5M, we prove exact no-wrap,
non-negativity, exact M2 weight-0 cardinality, and a sharp 4× tighter maximum surviving
weight max(g −h)2 = ⌊(M −1)/2⌋2 with an explicit attainability witness for every M ≥1
(Theorem 5.1). For three-sector degenerations of C(a, 3h + a −1), we construct an explicit
two-sided bijection between Fin 3 × [a] × [h] and weight-0 monomials and prove exact
counts 3ah, a(a −1), and 0 across the full a(3h + a −1) grid for all a, h ≥1 (Theorem 5.2).
• Pillar 4 (Theorems 18–20, Section 6): Two formal non-vacuity witnesses—Pprod(a, b) =
ab over Z and P1/3(a, b) = a + b −1 + 1
3(a −1)(b −1) over a quotient field QField achieving
exact zero-slack shifted tripling P1/3(2, 3h + 1) = 3P1/3(2, h)—plus a universal Lean proof
of exact global minimality of all six benchmark refutation thresholds a∗(t) (including
a∗(7/9) = 134,217,715) and the rational chain 2 < 9/4 < 2.371177 < 5/2 < log2 7 < 3
(Theorem 6.2).
2


--- Page 3 ---
2
Self-Contained Mathematical Definitions
To ensure the manuscript is completely self-contained and independent of external preprints, we
state all algebraic structures explicitly.
Definition 2.1 (Polynomial Multiplication Tensor C(a, b)). For positive integers a, b ≥1 and
any commutative ring R, the bilinear polynomial-multiplication map C(a, b) : Ra × Rb →Ra+b−1
is given in the monomial basis by
C(a, b)(x, y)k =
X
0≤r<a, 0≤j<b
r+j=k
xr yj,
0 ≤k ≤a + b −2.
Equivalently, its r-th slice (0 ≤r < a) is the linear map PolyMula,b
r
: Rb →Ra+b−1 sending
y ∈Rb to the shifted vector whose k-th entry is yk−r if r ≤k < r + b and 0 otherwise.
Definition 2.2 (Binary Tensor BX(2) and the Determinant Filtration on Ve ⊗W1). Let W1 =
R·s⊕R·w be a free rank-2 R-module, and for each integer e ≥0 let Ve = Le
i=0 R·ue−ivi ∼= Re+1
be the module of binary homogeneous forms of degree e. The bilinear tensor BX(2) corresponds to
the standard multiplication V0 ⊗W1 →W1 extended across the polynomial-multiplication tensor
C(a, b) ⊗BX(2), whose r-th slice acts on Vb−1 ⊗W1 →Va+b−2 ⊗W1 by
Mulr
 ub−1−jvjs
 = ua+b−2−(r+j)vr+js,
Mulr
 ub−1−jvjw
 = ua+b−2−(r+j)vr+jw.
For every e ≥1, the determinant element D = uw −vs ∈V1 ⊗W1 defines a canonical short
exact sequence of free R-modules (of ranks e, 2(e + 1), and e + 2, respectively):
0 −→D · Ve−1
ι−→Ve ⊗W1
π
−→Ve+1 −→0,
(1)
where π(ue−ivis) = ue+1−ivi and π(ue−iviw) = ue−ivi+1. Splitting (1) via the quotient lift qi =
ue−ivis (0 ≤i ≤e), qe+1 = vew, and the kernel basis kj = D·ue−1−jvj = ue−jvjw−ue−1−jvj+1s
(0 ≤j < e) defines an explicit R-linear transformation Be : Ve+1 ⊕Ve−1 →Ve ⊗W1.
Definition 2.3 (Ordered Commutative Ring and Abstract Spectral Profile). A nontrivial
ordered commutative ring (R, 0, 1, +, −, ·, ≤) is a commutative ring equipped with a reflexive,
transitive relation ≤satisfying: (i) 0 ≤1 and ¬(1 ≤0); (ii) x ≤y
=⇒
z + x ≤z + y;
(iii) 0 ≤x ∧0 ≤y =⇒0 ≤xy; and (iv) positive natural-number cancellation: for all k ≥1,
k · x ≤k · y =⇒x ≤y, where k · x denotes multiplication by the canonical ring image ιN(k) ∈R.
Note that Z, Q, R, and every ordered field satisfy these axioms.
An abstract spectral profile over R is a map P : N × N →R satisfying, for all positive
integers a, b, h:
(Non-negativity)
0 ≤P(a, b)
(a ≥1, b ≥1),
(2)
(Symmetry)
P(a, b) = P(b, a)
(a ≥1, b ≥1),
(3)
(Base normalization)
P(1, b) = ιN(b)
(b ≥1),
(4)
(Discrete concavity)
P(a, b + 1) + P(a, b −1) ≤2P(a, b)
(a ≥1, b ≥2),
(5)
(Shifted tripling)
3P(a, h) ≤P(a, 3h + a −1)
(a ≥1, h ≥1).
(6)
Remark 2.4 (Elimination of the v1 Boundary Truncation Bug). In v1, the concavity axiom
was quantified over b ≥1 using Lean’s saturating natural-number subtraction b - 1. At b = 1,
this silently evaluated P(a, 0), coupling the axioms to an undefined 0-index. Requiring b ≥2
in (5) restricts concavity strictly to the positive lattice N2
≥1, where every argument b −1, b, b + 1
is positive. As proved in Pillar 1, the entire growth theory requires only b ≥2.
3


--- Page 4 ---
3
Pillar 1: Universal Ordered-Ring Growth Theory (Theorems
1–8)
Because an arbitrary ordered commutative ring R need not contain multiplicative inverses (e.g.
R = Z), we formulate every intermediate slope inequality in exact cleared (division-free) form.
This simultaneously avoids any Q →R extension gap and ensures every theorem applies verbatim
to R-valued spectral points.
Theorem 3.1 (Increments Antitone, Secant Upper Bound, and Tripling Slope Bound; Thms. 1–3).
Let P be any spectral profile over any nontrivial ordered commutative ring R. Fix a ≥1.
1. (Thm. 1, thm01_increments_antitone): For all h ≥1 and k ∈N,
P(a, h + k + 1) −P(a, h + k) ≤P(a, h + 1) −P(a, h).
2. (Thm. 2, thm02_secant_upper_bound): For all h ≥1 and m ∈N,
P(a, h + m) −P(a, h) ≤m
 P(a, h + 1) −P(a, h)
.
3. (Thm. 3, thm03_tripling_slope_bound): Setting m = 2h + a −1 (so h + m = 3h + a −1)
and combining (6) with Theorem 2 yields, for every a, h ≥1, both the cleared difference
form and the division-free multiplicative form:
2P(a, h) ≤(2h + a −1)
 P(a, h + 1) −P(a, h)
,
(2h + a + 1)P(a, h) ≤(2h + a −1)P(a, h + 1).
Proof outline (formalized in Lean 4.36.0). Theorem 1 follows by induction on k using (5) at
b = h + k + 1 ≥2.
Theorem 2 sums Theorem 1 over the telescoping interval [h, h + m]
by induction on m (never touching index 0). For Theorem 3, applying (6) gives 2P(a, h) ≤
P(a, 3h + a −1) −P(a, h); combining this with Theorem 2 at m = 2h + a −1 yields 2P(a, h) ≤
(2h + a −1)(P(a, h + 1) −P(a, h)), and adding (2h + a −1)P(a, h) to both sides gives the
multiplicative form without division.
Theorem 3.2 (Diagonal Recurrence, Pochhammer Envelope, and a4 ≤P(a, a)3; Thms. 4–7).
Let P be any spectral profile over any nontrivial ordered commutative ring R, and write D(a) =
P(a, a).
1. (Thm. 4, thm04_diagonal_step_recurrence): For all a ≥2, applying Theorem 3 at
(a −1, a −1) and at (a, a), stepping ∆a,a ≤∆a,a−1 via concavity (5), and combining the
two cleared inequalities using symmetry P(a −1, a) = P(a, a −1) yields the exact cleared
diagonal step:
(3a −1)(3a −2) D(a −1) ≤(3a −4)(3a −3) D(a).
(7)
2. (Thm. 5, thm05_exact_lower_envelope): Define the integer Pochhammer factors Nlb(1) =
Qlb(1) = 1, Nlb(a + 1) = (3a + 1)Nlb(a), and Qlb(a + 1) = 3a Qlb(a). Then for every
a ≥1,
(3a −1)Nlb(a) ≤2 Qlb(a) D(a).
Over Q or R, this equals D(a) ≥Dlb(a) := 3a−1
2
Qa−1
k=1
3k+1
3k .
3. (Thm. 6, thm06_normalized_cube_growth): For every a ≥1,
(3a −1)3 · a ≤8 D(a)3.
4


--- Page 5 ---
4. (Thm. 7, thm07_main_lemma51_ordered_ring): Since 2a ≤3a−1 for all a ≥1, cancelling
the positive factor 8 via axiom (iv) of Definition 2.3 gives, for every a ≥1,
ιN(a4) ≤P(a, a)3.
(8)
Key inductive step for Theorem 6. At a = 1, D(1) = P(1, 1) = 1 by (4), and 23 · 1 = 8 · 13. For
k →k + 1, cubing (7) at a = k + 1 gives ((3k + 2)(3k + 1))3D(k)3 ≤((3k −1)(3k))3D(k + 1)3.
Combining with the induction hypothesis (3k −1)3k ≤8D(k)3 reduces the step to the pure
natural-number polynomial inequality
(3k)3(k + 1) = 27k4 + 27k3 ≤27k4 + 27k3 + 9k2 + k = (3k + 1)3k,
after which cancelling the positive natural factor ((3k −1)(3k))3 ≥1 completes the induction
over any nontrivial ordered commutative ring R.
Theorem 3.3 (Universal Supercritical Refutation for All t = p/q > 3/4; Thm. 8). Let R be
any nontrivial ordered commutative ring and P any spectral profile over R. For every rational
exponent t = p/q > 3/4 (i.e. p, q ∈N, q ≥1, 4p > 3q), it is impossible that
∀a ≥1,
P(a, a)p ≤ιN
 (2a −1)q.
Proof. Set the explicit contradiction dimension a := 23q ≥1. Raising (8) to the p-th power and
the interpolation upper bound to the 3-rd power yields ιN(a4p) ≤P(a, a)3p ≤ιN((2a −1)3q).
Order-reflection of ιN (proved from 0 ≤1, ¬(1 ≤0), and translation invariance) forces a4p ≤
(2a −1)3q in N. However, because 2a −1 < 2a, 3q ≥3, and 3q + 1 ≤4p, we obtain the strict
contradiction
(2a −1)3q < (2a)3q = 23qa3q = a3q+1 ≤a4p.
4
Pillar 2: Universal Parametric Determinant Filtration (Theo-
rems 9–13)
While v1 verified the matrix conjugation B−1
a+b−2MulrBb−1 only on finite grids of (a, b), Pillar 2
proves the complete block structure universally over every commutative ring R and every (a, b, r)
with a ≥1, b ≥2, 0 ≤r < a.
Theorem 4.1 (Closed-Form Unimodular Filtration Basis Isomorphism; Thm. 9). For every
commutative ring R and every e ≥1, define Be : (Re+2 × Re) →(Re+1 × Re+1) (filtToStd)
and B−1
e
: (Re+1 × Re+1) →(Re+2 × Re) (stdToFilt) by
Be(q, k) =
  (q0, q1 −k0, . . . , qe −ke−1), (k0, . . . , ke−1, qe+1)
,
B−1
e (s, w) =
  (s0, s1 + w0, . . . , se + we−1, we), (w0, . . . , we−1)
.
Then B−1
e (Be(q, k)) = (q, k) and Be(B−1
e (s, w)) = (s, w) identically for all (q, k) and (s, w). In
particular, Be is unimodular over Z and invertible over every commutative ring R.
Theorem 4.2 (Exact Block Conjugation of C(a, b) ⊗BX(2); Thms. 10–13). Let R be any
commutative ring, and fix any a ≥1, b ≥2, and 0 ≤r < a. Define the conjugated r-th slice
Mr := B−1
a+b−2 ◦Mulr ◦Bb−1 acting on (q, k) ∈Rb+1 ×Rb−1 with output (Mr(q, k)Q, Mr(q, k)K) ∈
Ra+b × Ra+b−2. Then:
1. (Thm. 10, thm10_lemma41_upper_right_vanishes): For every kernel vector k ∈Rb−1,
Mr(0, k)Q = 0 identically (the upper-right (a + b) × (b −1) block vanishes identically).
5


--- Page 6 ---
2. (Thm. 11, thm11_lemma41_quotient_block_exact): For every (q, k), the quotient output
Mr(q, k)Q equals PolyMula,b+1
r
(q) identically (the upper-left block is the exact tensor C(a, b+
1)).
3. (Thm. 12, thm12_lemma41_kernel_block_exact): For every k ∈Rb−1, the kernel output
Mr(0, k)K equals PolyMula,b−1
r
(k) identically (the lower-right block is the exact tensor
C(a, b −1)).
4. (Thm. 13, thm13_lemma41_cross_block_exact_count): For every quotient vector q ∈
Rb+1 and 0 ≤j < a + b −2,
 Mr(q, 0)K

j =
(
qb
if j = r + b −1,
0
otherwise.
Consequently, across all slices 0 ≤r < a, the lower-left cross block has exact non-zero
support {(r, r + b −1, b) : 0 ≤r < a −1}, of exact cardinality a −1 (zero when a = 1).
The pure-integer companion verifier independently constructs explicit dense integer matrices
Be, B−1
e
for 1 ≤e ≤25 and explicitly multiplies B−1
a+b−2MulrBb−1 across all 132 pairs (a, b) ∈
[1, 12] × [2, 12] (858 slices total), confirming zero discrepancy against Theorems 9–13 (Table 3).
5
Pillar 3: Universal Degeneration Bijections and 4× Tightening
(Theorems 14–17)
5.1
Cyclic Fourier Degeneration and Sharp 4× Degree Tightening (Thms. 14–
15)
Consider the cyclic weight-matching condition on quadruples (g, h, u, v) ∈{1, . . . , M}4 with
cyclic modulus L = 5M, phase congruence
u −v + 2(g −h) ≡0
(mod L),
and degeneration weight w(g, h) = (g −h)2.
Theorem 5.1 (Universal No-Wrap, Sharp 4× Tightening, and M2 Count; Thms. 14–15). For
every integer M ≥1 and every (g, h, u, v) ∈{1, . . . , M}4:
1. (Thm. 14, thm14_prop31_fourier_nowrap_and_weight): Because |u −v + 2(g −h)| ≤
3(M −1) < 5M = L, the modular congruence u −v + 2(g −h) ≡0 (mod 5M) holds if and
only if the exact integer identity u −v + 2(g −h) = 0 holds (zero wrap-around). Moreover,
w(g, h) = (g −h)2 ≥0, with w(g, h) = 0 and exact phase match if and only if g = h and
u = v.
2. (Thm. 15, thm15_prop31_exact_max_degree_and_w0_count): Every surviving quadruple
satisfies
(g −h)2 ≤
M −1
2
2
,
(9)
which is strictly four times tighter asymptotically than the naive bound (M −1)2. Fur-
thermore, (9) is exact for every M ≥1: setting k = ⌊(M −1)/2⌋, the witness (g, h, u, v) =
(1 + k, 1, 1, 1 + 2k) ∈{1, . . . , M}4 satisfies u −v + 2(g −h) = 0 and attains (g −h)2 = k2.
Finally, the exact list of weight-0 survivors over {1, . . . , M}4 has cardinality exactly M2.
Why the 4× tightening holds. If u−v+2(g−h) = 0 with 1 ≤u, v ≤M, then 2|g−h| = |v−u| ≤
M −1, forcing |g −h| ≤⌊(M −1)/2⌋and therefore (g −h)2 ≤⌊(M −1)/2⌋2. In particular, for
M = 2 (where (M −1)2 = 1), no positive-weight survivors exist at all (max w = 0), and for
M = 12 the exact maximum weight is 25 versus (M −1)2 = 121 (Table 3).
6


--- Page 7 ---
5.2
Three-Sector Degeneration of C(a, 3h + a −1) (Thms. 16–17)
For integers a, h ≥1, let B = 3h + a −1 and define the integer monomial weights on the grid
[a] × [B] = {0, . . . , a −1} × {0, . . . , B −1} by
wY (y) = 1[h, 2h+a−2](y),
wZ(z) = −1[h+a−1, 2h+a−2](z),
wtot(x, y) = wY (y)+wZ(x+y).
Define the explicit three-sector embedding Φ : {0, 1, 2} × [a] × [h] →[a] × [B] by
Φ(0, u, r) = (u, r),
Φ(1, u, r) = (a −1 −u, h + u + r),
Φ(2, u, r) = (u, 2h + a −1 + r).
Theorem 5.2 (Universal Three-Sector Bijection and Exact Counts; Thms. 16–17). For every
pair of positive integers a, h ≥1:
1. (Thm. 16, thm16_lemma42_three_sector_weights_and_bijection): Every monomial
(x, y) ∈[a] × [B] has wtot(x, y) ∈{0, 1} (in particular, never negative). Moreover, Φ
and its explicit piecewise inverse Ψ = sectorUnmap form a two-sided bijection between
{0, 1, 2} × [a] × [h] and {(x, y) ∈[a] × [B] : wtot(x, y) = 0}. Note that the sum index
x + y equals u + r on sector 0, (h + a −1) + r (independent of u, with first-leg reversal
x = a −1 −u) on sector 1, and (2h + a −1) + (u + r) on sector 2.
2. (Thm. 17, thm17_lemma42_exact_sector_and_drop_counts): Across the full grid of size
a(3h + a −1), there are exactly 3ah weight-0 survivors, exactly a(a −1) weight-+1 dropped
monomials, and exactly 0 negative-weight monomials. On the diagonal h = a, the exact
survival fraction is 3a/(4a −1) →3/4.
6
Pillar 4: Non-Vacuity Witnesses and Exact Minimal Thresh-
olds (Theorems 18–20)
An axiomatic theorem over an abstract structure SpectralProfile R is mathematically mean-
ingful only if the axioms are non-vacuous and non-degenerate. Pillar 4 establishes both formal
non-vacuity and sharpness of the shifted-tripling inequality (6).
Theorem 6.1 (Formal Non-Vacuity over Z and Zero-Slack Rational Witness; Thms. 18–19).
1. (Thm. 18, thm18_nonvacuity_int_product_profile): Z instantiates OrderedCommRing,
and the bilinear product profile Pprod(a, b) = ab satisfies all five axioms (2)–(6) universally
for all a, b, h ≥1.
2. (Thm. 19, thm19_nonvacuity_qrat_tight_zero_slack): The quotient field QField :=
Quot(QRat.eqv) instantiates OrderedCommRing, and the affine-bilinear family
P1/3(a, b) = a + b −1 + 1
3(a −1)(b −1)
satisfies all five axioms (2)–(6) universally. Moreover, at a = 2 it achieves exact zero slack
in the shifted tripling axiom (6) for every h ≥1:
P1/3(2, 3h + 1) = 4h + 2 = 3 · 4h + 2
3
= 3 P1/3(2, h).
In addition, the pure-integer companion verifier (scripts/verify_strassen_v2.py) checks
two strictly concave rational profile families,
Psc,1(a, b) = a + b −1 + 1
2(a −1)(b −1) + (a −1)(b −1)
4(a + b)
,
Psc,2(a, b) = a + b −1 + 2
3(a −1)(b −1) + (a −1)(b −1)
2(a + b + 1) ,
7


--- Page 8 ---
Table 1: Exact globally minimal refutation thresholds a∗(t) (∀k ≥1, (2k −1)3q < k4p
⇐⇒
a∗(t) ≤k) versus monotonicity onset a0 and universal witness 23q (Theorems 8 and 20).
Benchmark (ω = 3t)
t = p/q
ω −9/4
Onset a0
Exact a∗(t)
Witness 23q
Certification
ω = 3 (naive)
1/1
0.7500
2
7
8
Lean Thm. 20 + Py
ω = 27/10
9/10
0.4500
6
30
1,073,741,824
Lean Thm. 20 + Py
ω = 5/2
5/6
0.2500
6
508
262,144
Lean Thm. 20 + Py
ω = 27/11
9/11
≈0.2045
8
2,043
8,589,934,592
Lean Thm. 20 + Py
ω = 12/5
4/5
0.1500
9
32,761
32,768
Lean Thm. 20 + Py
ω = 7/3
7/9
≈0.0833
14
134,217,715
134,217,728
Lean Thm. 20 + Py
across (a, b) ∈[1, 12] × [1, 47] (495 strictly concave interior points each). Because b−1
a+b = 1 −a+1
a+b
has strictly negative discrete second difference in b, both families are genuinely strictly concave
and satisfy all five axioms (2)–(6) alongside D(a) ≥Dlb(a) ≥a4/3.
Theorem 6.2 (Universal Global Minimality of Six Benchmark Thresholds a∗(t) and Expo-
nent Chain; Thm. 20). For each of the six benchmark supercritical exponents t = p/q ∈
{1, 9/10, 5/6, 9/11, 4/5, 7/9} (ω = 3t ∈{3, 27/10, 5/2, 27/11, 12/5, 7/3}), let a∗(t) be the entry
in Table 1. Then Lean 4.36.0 proves the complete universal threshold equivalence across all
positive integers k ≥1:
∀k ∈N,
k ≥1
=⇒

(2k −1)3q < k4p ⇐⇒a∗(t) ≤k

,
certifying both exact global minimality over every 1 ≤k < a∗(t) and persistence for every
k ≥a∗(t) (including a∗(7/9) = 134,217,715), alongside the exact rational comparison chain
2 < 9
4 < 2 371 177
1 000 000 < 5
2 < log2 7 < 3
 via 25 < 72 and 7 < 23.
Pure-N crossing monotonicity (formalized in Lean 4.36.0). Write m = 3q, d = 4p−3q ≥1, and
N(a) = 2a2+a−1 = (a+1)(2a−1), so N(a)+1 = a(2a+1). Using two elementary N-inductions—
Bernoulli’s inequality ad + dad−1 ≤(a + 1)d and the reciprocal bound (N + 1)m(N −m) ≤
Nm+1 for m < N—we prove in supercritical_step_monotone that whenever m < N(a) and
m(a + d) ≤d N(a), any crossing (2a −1)m < am+d implies (2a + 1)m < (a + 1)m+d. Moreover,
if m ≤2da0, the quadratic slack d N(a) −m(a + d) increases monotonically for all a ≥a0
(quad_mono_up). Checking the tiny prefix 1 ≤k < a0 (a0 ≤14) together with the boundary flip
at a∗(t) −1 and a∗(t) therefore proves the full equivalence for every k ≥1 without calculus or
logarithms.
7
Formal Verification, Axiom Audit, and Reproducibility
7.1
Complete 20-Theorem Lean 4.36.0 Inventory and Axiom Split
All twenty theorems reside in a single zero-import file lean/StrassenSpectralV2.lean (2,345
lines) and compile under lean -DwarningAsError=true. Executing lean/AuditAxioms.lean
outputs the exact kernel axiom footprint of every theorem (Table 2):
• Constructive ([propext, Quot.sound]): 12 theorems (thm01–thm07, thm09, thm13,
thm14, thm18, thm19).
• Standard Lean kernel ([propext, Classical.choice, Quot.sound]): 8 theorems
(thm08, thm10–thm12, thm15–thm17, thm20).
• Forbidden axioms (sorryAx, Lean.ofReduceBool, Lean.trustCompiler): 0 / 20.
8


--- Page 9 ---
Figure 1: Quantitative summary of all four pillars from verification_report.json: (a) exact
Pochhammer lower envelope Dlb(a) sandwiched between a4/3 and (2a −1)4/3; (b) log-log scaling
of exact minimal refutation thresholds a∗(t) versus supercritical excess ω −9/4; (c) sharp 4×
tightening of the Prop. 3.1 maximum surviving weight from (M −1)2 to ⌊(M −1)/2⌋2; and
(d) Lemma 4.2 diagonal survival fraction 3a/(4a −1) →3/4 paired with the exact Lemma 4.1
cross-block support count a −1.
7.2
Pure-Integer AST-Audited Companion and Red-Team Harness
Before executing any arithmetic check, scripts/verify_strassen_v2.py parses its own Python
AST and verifies 0 floating-point or complex literals, 0 true-division operators (/), 0 negative
exponents in **, and 0 imports or references to float, complex, math, numpy, scipy, decimal,
or fractions across all 4,798 AST nodes. Table 3 summarizes the exact cross-checks emitted
into the bit-for-bit deterministic certificate verification_report.json. The six-suite test
harness tests/test_redteam.py passes 6/6 checks: (1) AST self-audit plus rejection of 6
synthetic float/division/negative-power/import forgeries; (2) source-level ban on sorry, admit,
native_decide, partial, axiom, unsafe, and import in StrassenSpectralV2.lean; (3) live
Lean 4.36.0 compilation and 20/20 kernel axiom audit (12 PQ, 8 PCQ, 0 forbidden) in an
isolated temporary directory; (4) bit-for-bit byte reproducibility of verification_report.json;
(5) five adversarial mathematical forgery rejections (subcritical t = 3/4, perturbed B−1
e ,
sharp Prop. 3.1 witness, perturbed threshold a∗(t) −1 across all 6 benchmarks, and explicit
discrete-concavity sign-flip check on Psc,1 at (2, 2)); and (6) full consistency cross-check against
verification_report.json.
9


--- Page 10 ---
Table 2: Complete 20-theorem inventory in lean/StrassenSpectralV2.lean (Lean 4.36.0, zero
Mathlib, -DwarningAsError=true). Axiom codes: PQ = [propext, Quot.sound]; PCQ =
[propext, Classical.choice, Quot.sound].
# Exact Lean Theorem Identifier
Universal Quantification Domain
Ax.
1 thm01_increments_antitone
Any OrderedCommRing R, P, a, h ≥1, k ∈N
PQ
2 thm02_secant_upper_bound
Any OrderedCommRing R, P, a, h ≥1, m ∈N
PQ
3 thm03_tripling_slope_bound
Any OrderedCommRing R, P, a, h ≥1 (add + mul)
PQ
4 thm04_diagonal_step_recurrence
Any OrderedCommRing R, P, a ≥2
PQ
5 thm05_exact_lower_envelope
Any OrderedCommRing R, P, a ≥1
PQ
6 thm06_normalized_cube_growth
Any OrderedCommRing R, P, a ≥1
PQ
7 thm07_main_lemma51_ordered_ring
Any OrderedCommRing R, P, a ≥1 (a4 ≤P(a, a)3) PQ
8 thm08_universal_supercritical_refutation
Any OrderedCommRing R, P, q ≥1, 4p > 3q
PCQ
9 thm09_filtration_basis_isomorphism
Any CommRing R, e ≥1, (q, k), (s, w)
PQ
10 thm10_lemma41_upper_right_vanishes
Any CommRing R, a ≥1, b ≥2, r < a, k
PCQ
11 thm11_lemma41_quotient_block_exact
Any CommRing R, a ≥1, b ≥2, r < a, q, k
PCQ
12 thm12_lemma41_kernel_block_exact
Any CommRing R, a ≥1, b ≥2, r < a, k
PCQ
13 thm13_lemma41_cross_block_exact_count
Any CommRing R, a ≥1, b ≥2, r < a (count a −1)
PQ
14 thm14_prop31_fourier_nowrap_and_weight
All M ≥1, (g, h, u, v) ∈{1, . . . , M}4
PQ
15 thm15_prop31_exact_max_degree_and_w0_count
All M ≥1 (max w = ⌊M−1
2
⌋2, #w0 = M2)
PCQ
16 thm16_lemma42_three_sector_weights_and_bijection
All a, h ≥1 (Φ ↔Ψ bijection)
PCQ
17 thm17_lemma42_exact_sector_and_drop_counts
All a, h ≥1 (3ah, a(a −1), 0)
PCQ
18 thm18_nonvacuity_int_product_profile
Pprod(a, b) = ab over Z
PQ
19 thm19_nonvacuity_qrat_tight_zero_slack
P1/3(a, b) over QField, zero slack at a = 2
PQ
20 thm20_minimal_refutation_thresholds_and_exponent_chain ∀k ≥1 iff for 6 a∗(t) + chain
PCQ
Table 3: Selected exact finite-grid cross-checks from verification_report.json (4,798 AST
nodes, 0 float/division/negative-power violations, bit-for-bit reproducible).
Pillar
Exhaustive Exact-Integer Check
Verified Counts / Sample Values
Pillar 1
Pochhammer Dlb(a), 1 ≤a ≤40
Dlb(10) ≈34.5947, Dlb(40) ≈227.2414 (D3
lb/a4 ≈4.5838)
Pillar 1
4 profile families on [1, 12]×[1, 47]
Pprod, P1/3 (24 zero-slack triples), 2 strictly concave (495
pts each)
Pillar 2
Unimodular B−1
e Be = I (1 ≤e ≤
25)
25/25 exact identities over Z
Pillar 2
Slices (a, b) ∈[1, 12] × [2, 12]
132 pairs, 858 slices; e.g. (12, 12): 0 UR, 156 +, 132 −, 11
cross
Pillar 3
Prop. 3.1 scan 1 ≤M ≤12
60,710 quadruples; M = 12: 724 surv., 144 w0, max w = 25
vs 121
Pillar 3
Lem. 4.2 grid (a, h) ∈[1, 15]2
225 pairs, 60,000 monomials; (15, 15): 675 w0, 210 w1, 0
neg.
8
Epistemic Scope Boundaries
Strict separation between machine-checked facts and external context is essential in formal
mathematical reporting:
1. Formally proved in Lean 4.36.0 (unconditional within the Lean kernel): All
twenty theorems in Table 2, holding universally over any nontrivial ordered commutative
ring R (Pillar 1), any commutative ring R and all a ≥1, b ≥2, r < a (Pillar 2), all M ≥1
and a, h ≥1 (Pillar 3), and the formal non-vacuity and minimal-threshold statements
(Pillar 4).
2. Verified computationally on finite ranges (pure-integer, zero-float): The finite-
grid matrix atlas (858 slices), strict-concavity rational profile grids (Psc,1, Psc,2, 495 strictly
concave interior points each), and exhaustive Prop. 3.1 (60,710 quadruples) and Lemma 4.2
(60,000 monomials) checks.
3. Explicitly NOT proved and NOT claimed: We do not formalize Strassen’s asymptotic
spectrum ∆(Ten), tensor asymptotic subrank/rank, or the bridge asserting that any spectral
10


--- Page 11 ---
point Φ ∈∆(Ten) evaluated on C(a, b) satisfies (2)–(6) alongside an interpolation upper
bound P(a, a)t ≤2a −1 for t = ω/3. Consequently, this paper makes zero claim to prove
ω ≤9/4, to improve upon the current best known upper bound on ω [4], or to validate
any external unrefereed preprint. Rather, it certifies the exact deductive core connecting
axioms (2)–(6) to a4 ≤P(a, a)3 and universal supercritical refutation, together with the
universal filtration and degeneration algebra.
9
Conclusion
We have established a zero-Mathlib, twenty-theorem Lean 4.36.0 certification covering uni-
versal ordered-ring spectral profile growth (a4 ≤P(a, a)3 and constructive refutation of every
t = p/q > 3/4 over any nontrivial ordered commutative ring R, including R), universal parametric
determinant filtrations over any commutative ring R, exact universal bijections for cyclic Fourier
and three-sector degenerations (including a sharp 4× tightening of the cyclic max-weight bound to
⌊(M −1)/2⌋2), formal non-vacuity witnesses over Z and Q, and universal global minimality of six
benchmark refutation thresholds (including a∗(7/9) = 134,217,715). All code, Lean proofs, deter-
ministic certificates, and GitHub Actions CI are publicly archived under the MIT license at https:
//github.com/lluiseriksson/strassen-spectral-profile-certificates-v2 (v1.0.1).
References
[1] V. Strassen, The asymptotic spectrum of tensors, Journal für die reine und angewandte
Mathematik (Crelle’s Journal) 384 (1988), 102–152.
[2] M. Bläser, Fast Matrix Multiplication, Theory of Computing Graduate Surveys 5 (2013),
1–60.
[3] A. Wigderson and J. Zuiddam, Asymptotic spectra: theory, applications and extensions, Draft
monograph / survey (2023).
[4] J. Alman, R. Duan, V. Vassilevska Williams, Y. Xu, Z. Xu, and R. Zhou, More Asymmetry
Yields Faster Matrix Multiplication, Proceedings of the 2025 Annual ACM-SIAM Symposium
on Discrete Algorithms (SODA 2025), 2005–2039.
[5] L. de Moura and S. Ullrich, The Lean 4 Theorem Prover and Programming Language,
Proceedings of CADE-28, Lecture Notes in Computer Science 12699 (2021), 625–635.
11

