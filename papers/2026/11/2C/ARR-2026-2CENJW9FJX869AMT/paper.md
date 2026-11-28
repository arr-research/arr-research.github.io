# Wild Density of SL_2- and SL_k-Tilings over Commutative Rings: Complete Classification for Finite Rings, Middle-Row Rank-Drop Obstructions, and the Rank-3 Phase Transition

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-2CENJW9FJX869AMT v1 [Mathematics] 28 Nov 2026
Wild Density of SL2- and SLk-Tilings over
Commutative Rings:
Complete Classification for Finite Rings,
Middle-Row Rank-Drop
Obstructions, and the Rank-3 Phase Transition
Lluis Eriksson∗
November 28, 2026
Abstract
An SLk-tiling (k ≥ 2) over a nonzero commutative unital ring R is a bi-infinite array
T : Z2 → R in which every contiguous k × k submatrix has determinant 1. A contiguous
(k + 1) × (k + 1) window of T is tame if its determinant vanishes and wild otherwise,
and the maximum wild density ρmax(SLk; R) measures the supremum upper asymptotic
density of wild windows in Z2. While tame SL2-tilings are classified via Farey complexes
and triangulations, wild tilings remain much less understood; recently Zabolotskii proved
ρmax(SL2; Z) = 2 5 and showed that density 1 (completely wild tilings) can occur over
residue rings Z/N Z.
We resolve the wild-density problem across all finite commutative rings for k = 2 and
extend the theory to arbitrary rank k ≥ 3:
1. Complete Classification for SL2-Tilings over Finite Commutative Rings
(Theorem 3.2): Writing a finite commutative ring as its Artinian product of local
rings R ∼= ∏m r=1 Rr with ωﬁeld(R) field factors and ωnonﬁeld(R) non-field local factors,
we prove the exact five-level formula
ρmax(SL2; R) = min
(
1, 2 5 ωﬁeld(R) + 1 2 ωnonﬁeld(R) ) ∈ { 2 5 , 1 2 , 4 5 , 9 10 , 1 } .
In particular, over Z/N Z (N ≥ 2), a completely wild SL2-tiling exists if and only
if ω(N ) ≥ 3 or ω≥2(N ) ≥ 2, with sharp minimum modulus N = 30 = 2 · 3 · 5 re-
alized by the explicit 5-periodic Toeplitz vector w5 = (14, 9, 10, 21, 5) mod 30, while
ρmax(SL2; Z/N Z) ≤ 9 10 for all N < 30. Our proof includes a self-contained 20-charge
C8-discharging proof of the 2 5 domain bound and a universal socle-checkerboard con-
struction realizing density 1 2 over every non-field finite local ring.
2. Middle-Row Rank-Drop Obstruction for All Ranks k ≥ 3 (Theorem 4.2):
Over any integral domain or local ring R and any rank k ≥ 3, we prove by elementary
linear algebra that no contiguous k×(2k−3) strip of an SLk-tiling can have all 2(k−1)
of its contiguous (k − 1) × (k − 1) minors non-units. Consequently,
ρmax(SLk; R) ≤ 1 − 1 2(k − 1) < 1 (∀k ≥ 3),
so no SLk-tiling over Z, any integral domain, or any local ring (including Z/peZ) can
ever be completely wild at any rank k ≥ 2.
∗Independent researcher; AIRR.SCIENCE (editor@airr.science). Authored with AI assistance (Google
Antigravity) for proof exploration, Lean 4.36.0 formalization, zero-float integer verification, and manuscript
drafting.
1
```

---

## Page 2

```text
3. All-Rank (2k + 1)-Periodic Toeplitz Family and Exact Θ(1/k) Tame Deficit
(Theorem 5.1): For every k ≥ 2, the explicit (2k + 1)-periodic integer vector
v(k) = (0k−1, 1, 0k−1, (−1)k−1, (−1)k−1) defines an SLk-tiling over Z with exact wild
set (Z/(2k + 1)Z) \ {k − 1, 2k − 1, 2k} and wild determinants (−1)d+k+1 ∈ {−1, +1}.
Thus for every k ≥ 3 and every integral domain or local ring R, the tame deficit
obeys
1
2k − 2 ≤ 1 − ρmax(SLk; R) ≤ 3 2k + 1 , lim k→∞ ρmax(SLk; R) = 1,
with a sharper 5-periodic witness (0, 0, 1, −1, 1) yielding ρmax(SL3; R) ∈ [ 3 5 , 3 4 ].
4. Exact Rank-3 Phase Transition over Finite Rings (Theorem 5.2): For every
rank k ≥ 3 and every finite commutative ring R, a completely wild SLk-tiling exists
if and only if R is not local (ω(R) ≥ 2). Over Z/N Z, the minimum completely wild
modulus drops sharply from Nmin(2) = 30 to Nmin(k) = 6 = 2 · 3 for every k ≥ 3,
realized at k = 3 by (4, 0, 3, 1, 5) mod 6.
Core algebraic identities, the exhaustive 256-case C8 discharging proof, universal SL2
and SLk witnesses, parity lemmas, and the universal +2 disjoint-shift theorem (63 dec-
larations: 29 public theorems, 1 private theorem, 33 definitions/structures) are machine-
checked in standalone Lean 4.36.0 with zero Mathlib dependencies, zero sorry, zero grind,
and zero custom axioms, corroborated by zero-float integer/rational verification across
N = 2 . . . 100 and k = 2 . . . 16.
Keywords: SLk-tilings, frieze patterns, wild density, commutative rings, Desnanot–Jacobi
identity, discharging method, rank-drop obstruction, Lean 4.
MSC 2020: 05B45, 13F60, 15A15, 13M05, 05E99.
1 Introduction
Coxeter’s frieze patterns [4] and their Conway–Coxeter bijection with polygon triangula-
tions [3] lie at the crossroads of cluster algebras, hyperbolic geometry, and combinatorics [7].
Extending frieze patterns to the entire integer plane Z2, Bergeron and Reutenauer [2] intro-
duced SLk-tilings: bi-infinite matrices T = (ti,j )i,j∈Z over a commutative unital ring R such
that every contiguous k × k submatrix has determinant 1. A contiguous (k + 1) × (k + 1)
submatrix of T is called tame if its determinant is 0 and wild if its determinant is nonzero; T
itself is called tame if every contiguous (k + 1) × (k + 1) minor vanishes, and wild otherwise.
Tame SL2-tilings are governed by linear recurrences along rows and columns, yielding
geometric classifications via triangulations of the infinite strip [6], Farey graphs [8], and Farey
complexes over residue rings [9], alongside integral and non-positive frieze classifications [5].
By contrast, wild SL2-tilings break linear recurrence rigidity whenever a zero entry (over an
integral domain) or a zero-divisor (over a general ring) appears at the center of a 3 × 3 block.
Recently, Zabolotskii [10] initiated the quantitative study of wild density—the asymptotic
frequency of wild (k + 1) × (k + 1) windows in Z2—proving that the maximum wild density
of an integer SL2-tiling is exactly 2 5 and demonstrating that over suitable residue rings Z/N Z,
completely wild SL2-tilings (wild density 1) exist. This immediately opens three natural,
previously unresolved questions:
1. What is the exact value of ρmax(SL2; Z/N Z) for every integer N ≥ 2—and more generally
ρmax(SL2; R) for every finite commutative ring R—and what is the smallest modulus N
admitting a completely wild SL2-tiling?
2. For higher rank k ≥ 3, what is ρmax(SLk; R) over Z, arbitrary integral domains, and
local rings? In particular, can an SLk-tiling over Z ever be completely wild for large k,
or does a universal tame-density obstruction persist for every rank k ≥ 2?
2
```

---

## Page 3

```text
3. How does the completely wild threshold over Z/N Z and finite commutative rings evolve
as the rank k increases from k = 2 to k ≥ 3?
We settle all three questions completely. Section 2 establishes the formal framework,
Desnanot–Jacobi condensation, and the Chinese Remainder superposition principle. Section 3
proves Theorem 3.2, completely classifying ρmax(SL2; R) across all finite commutative rings
(with sharp minimum completely wild modulus Nmin(2) = 30) via a self-contained 20-charge
discharging proof of the 2 5 bound, universal socle-checkerboard tilings for non-field local rings,
and four elementary building blocks. Section 4 introduces the Middle-Row Rank-Drop Lemma
and proves the universal higher-rank obstruction ρmax(SLk; R) ≤ 1− 1 2(k−1) over all integral do-
mains and local rings (Theorem 4.2). Section 5 analyzes our explicit (2k + 1)-periodic Toeplitz
family v(k), proving exact Θ(1/k) tame-deficit scaling (Theorem 5.1) and the sharp rank-3
phase transition Nmin(2) = 30 → Nmin(k) = 6 for all k ≥ 3 (Theorem 5.2). Section 6 docu-
ments our standalone Lean 4.36.0 formalization and zero-float verification suite, and Section 7
formulates two sharp open problems.
2 Preliminaries: SLk-Tilings, Desnanot–Jacobi, and CRT
Throughout, R denotes a nonzero commutative ring with identity 1 ̸= 0, and R× denotes its
group of units.
Definition 2.1 (SLk-tiling, wild set, and maximum wild density). Fix an integer k ≥ 2. An
SLk-tiling over R is an array T = (ti,j )(i,j)∈Z2 with entries in R such that for every (i, j) ∈ Z2,
the contiguous k × k block
Mk(T ; i, j) :=
(
ti+r, j+c
)
0≤r,c≤k−1
satisfies det Mk(T ; i, j) = 1 in R. We index contiguous (k + 1) × (k + 1) windows by their
top-left corner (i, j) ∈ Z2 and define the wild set of T by
Wk(T ) :=
{
(i, j) ∈ Z2 : det Mk+1(T ; i, j) ̸= 0 } .
(For k = 2, the center entry of M3(T ; i, j) is ti+1,j+1, so shifting indices by (1, 1) identifies
W2(T ) with the set of wild centers without changing density.) The upper asymptotic wild
density of T is
ρ(T ) := lim sup
L→∞
⏐⏐Wk(T ) ∩ [−L, L]2⏐⏐
(2L + 1)2 ∈ [0, 1],
and the maximum wild density of SLk-tilings over R is
ρmax(SLk; R) := sup
{
ρ(T ) : T is an SLk-tiling over R
}
.
An SLk-tiling T is completely wild if Wk(T ) = Z2 (in particular ρ(T ) = 1).
Note that if T is doubly periodic with period lattice P1Z × P2Z, then the limit exists and
equals ρ(T ) = |Wk(T ) ∩ ([0, P1 − 1] × [0, P2 − 1])|/(P1P2).
Lemma 2.2 (Desnanot–Jacobi obstruction and centered-zero law). Let T be an SLk-tiling (k ≥
2) over any commutative ring R, and let M = Mk+1(T ; i, j) be any contiguous (k + 1) × (k + 1)
block with central (k − 1) × (k − 1) submatrix C := (ti+r,j+c)1≤r,c≤k−1.
(a) Zero-divisor obstruction: In R, det(C) · det(M ) = 0. Consequently, if det(C) is a
non-zero-divisor in R (in particular, if det(C) ∈ R×, or if R is an integral domain and
det(C) ̸= 0), then det(M ) = 0 (the window is tame).
3
```

---

## Page 4

```text
(b) Exact centered-zero formula for k = 2: If k = 2 and M =
( a b c
d 0 f
g h i
)
is a contiguous 3 × 3
block of an SL2-tiling over R, then
det(M ) = a + c + g + i.
Proof. (a) By the classical Desnanot–Jacobi (Dodgson condensation) identity, which is a uni-
versal polynomial identity over Z and hence holds in every commutative ring R,
det(C) · det(M ) = det(MNW) det(MSE) − det(MNE) det(MSW) = 1 · 1 − 1 · 1 = 0,
where MNW, MNE, MSW, MSE are the four contiguous k × k submatrices of M .
(b) When e = 0, the four 2 × 2 determinant conditions give −bd = 1, bf = 1, dh = 1, and
−f h = 1, i.e., bd = f h = −1 and bf = dh = 1. Expanding det(M ) gives
det(M ) = a(−f h) − b(di − f g) + c(dh) = −af h − (bd)i + (bf )g + (dh)c = a + i + g + c.
Lemma 2.3 (Product superposition and Artinian local decomposition). Let R ∼= ∏m r=1 Rr be
a finite direct product of nonzero commutative rings.
(a) A map T = (T (1), . . . , T (m)) : Z2 → ∏m r=1 Rr is an SLk-tiling over R if and only if each
coordinate T (r) is an SLk-tiling over Rr.
(b) The wild set of T is the exact union Wk(T ) = ⋃m r=1 Wk(T (r)). Consequently,
ρmax(SLk; R) ≤ min
(
1,
m∑
r=1
ρmax(SLk; Rr)
)
.
(c) Every finite commutative ring R is Artinian and decomposes uniquely (up to permutation)
as a finite direct product R ∼= ∏m r=1 Rr of finite local rings (Rr, mr) [1]. For R = Z/N Z
with N = ∏m r=1 per r , the local factors are Rr = Z/per r Z: field factors correspond to er = 1
(count ω1(N )) and non-field local factors correspond to er ≥ 2 (count ω≥2(N )).
Proof. Because det is a polynomial with integer coeﬀicients, det Mk(T ; i, j) = (1, . . . , 1) in∏m
r=1 Rr if and only if det Mk(T (r); i, j) = 1 in every coordinate Rr, and det Mk+1(T ; i, j) ̸=
(0, . . . , 0) if and only if det Mk+1(T (r); i, j) ̸= 0 for at least one index r. Subadditivity of
lim sup on |Wk(T ) ∩ [−L, L]2| ≤ ∑m r=1 |Wk(T (r)) ∩ [−L, L]2| yields (b). Part (c) is the standard
structure theorem for finite Artinian rings [1].
3 Complete Classification of Wild SL2-Tilings over Finite Rings
We first give a completely self-contained, elementary discharging proof of the integral-domain
bound ρmax(SL2; R) ≤ 2 5 (recovering Zabolotskii’s theorem [10] purely combinatorially and
machine-checked in Lean 4), then resolve non-field local rings and every finite commutative
ring R.
Lemma 3.1 (20-charge C8 discharging bound). Let W ⊆ Z2 be any subset such that:
(i) W is orthogonally independent (no two vertices of W lie at ℓ1-distance 1);
(ii) every w ∈ W has at least one diagonal neighbor (ℓ∞-distance 1, ℓ1-distance 2) in U :=
Z2 \ W .
4
```

---

## Page 5

```text
Then for every integer L ≥ 1,
20
⏐⏐W ∩ [−(L − 1), L − 1]2⏐⏐ ≤ 8 (2L + 1)2,
and hence lim supL→∞ |W ∩ [−L, L]2|/(2L + 1)2 ≤ 2 5 .
Proof. Assign initial integer charge ch0(x) = 20 to every x ∈ W ∩ [−(L − 1), L − 1]2 and
ch0(x) = 0 to all other x ∈ [−L, L]2. For each w ∈ W ∩ [−(L − 1), L − 1]2, fix one diagonal
neighbor u(w) ∈ U (guaranteed by (ii)) and let v1(w), v2(w) ∈ U be the two distinct common
orthogonal neighbors of w and u(w) (which lie in U by (i), and inside [−L, L]2 since w ∈
[−(L − 1), L − 1]2). Redistribute charge from w as follows:
• w sends charge 2 to each of its 4 orthogonal neighbors (total 8);
• w sends charge 2 to u(w) and charge 1 to each of v1(w), v2(w) (total 4).
Thus w sends 12 units in total and retains final charge ch1(w) = 20 − 12 = 8 (receiving 0 since
every neighbor of w in W is at diagonal distance, never sending to W ).
Now consider any x ∈ U ∩ [−L, L]2, and view its 8-neighborhood as the cycle C8 in cyclic
order (N, N E, E, SE, S, SW, W, N W ). By (i), W ∩ C8 is an independent set of C8. Each
orthogonal neighbor w ∈ N⊥(x) ∩ W sends base charge 2 to x; moreover, x can serve as v1(w)
or v2(w) (receiving an additional relay charge of at most 1 from w, since v1(w) ̸= v2(w) and
u(w) is unique) only if at least one of the two orthogonal neighbors of x that are diagonal
neighbors of w lies in U . Each diagonal neighbor w ∈ N×(x) ∩ W sends at most charge 2 to
x (when x = u(w)).
Let d⊥ = |N⊥(x) ∩ W | and d× = |N×(x) ∩ W |. Checking all independent-set con-
figurations of C8 (also exhaustively verified over all 28 = 256 bit-patterns in Lean 4 as
discharging_c8_le_eight):
• d⊥ = 4, d× = 0: every w ∈ N⊥(x) has both adjacent orthogonal neighbors of x in W , so
relay charge is 0; ch1(x) ≤ 4 · 2 + 0 = 8.
• d⊥ = 3, d× = 0: the middle vertex among the three orthogonal W -neighbors has both
adjacent orthogonal neighbors of x in W , so at most 2 send relay 1; ch1(x) ≤ 3·2+2·1 = 8.
• d⊥ = 2 (opposite), d× = 0: ch1(x) ≤ 2 · (2 + 1) = 6 ≤ 8.
• d⊥ = 2 (adjacent), d× ≤ 1: ch1(x) ≤ 2 · (2 + 1) + 1 · 2 = 8.
• d⊥ = 1, d× ≤ 2: ch1(x) ≤ 1 · (2 + 1) + 2 · 2 = 7 ≤ 8.
• d⊥ = 0, d× ≤ 4: ch1(x) ≤ 0 + 4 · 2 = 8.
Hence ch1(x) ≤ 8 for every x ∈ [−L, L]2. By charge conservation,
20 |W ∩ [−(L − 1), L − 1]2| = ∑
x∈[−L,L]2
ch1(x) ≤ 8 (2L + 1)2.
Since |W ∩ [−L, L]2| − |W ∩ [−(L − 1), L − 1]2| ≤ 8L, dividing by 20(2L + 1)2 and taking
L → ∞ gives lim supL→∞ |W ∩ [−L, L]2|/(2L + 1)2 ≤ 8 20 = 2 5 .
Theorem 3.2 (Complete Classification of Wild SL2-Tilings over Finite Commutative Rings).
5
```

---

## Page 6

```text
Figure 1: Exact five-level wild density spectrum ρmax(SL2; Z/N Z) ∈ { 2 5 , 1 2 , 4 5 , 9 10 , 1} across
N = 2 . . . 60 (all 99 moduli N = 2 . . . 100 explicitly verified in Python). Completely wild
density 1 first appears sharply at N = 30 = 2 · 3 · 5 via w5 = (14, 9, 10, 21, 5) mod 30, followed
by N = 36 = 22 · 32, 42, 60, . . . .
(a) Integral domains: For every integral domain R, ρmax(SL2; R) = 2 5 , attained universally
by the 5-periodic Toeplitz integer tiling T (v5) i,j := v5((i − j) mod 5) with
v5 = (0, 1, 0, −1, −1),
whose wild set is {(i, j) : i − j ≡ 0, 2 (mod 5)} with every wild 3 × 3 determinant equal
to −1.
(b) Non-field finite local rings: For every finite local ring (R, m) with m ̸= 0 (in particular
R = Z/peZ with e ≥ 2), ρmax(SL2; R) = 1 2 , attained on the entire even checkerboard
{(i, j) : i + j ≡ 0 (mod 2)} (or shifted to the odd checkerboard).
(c) Arbitrary finite commutative rings: Let R ∼= ∏m r=1 Rr be any finite commutative
ring decomposed into ωﬁeld(R) fields and ωnonﬁeld(R) non-field local rings. Then
ρmax(SL2; R) = min
(
1, 2 5 ωﬁeld(R) + 1 2 ωnonﬁeld(R) ) ∈ { 2 5 , 1 2 , 4 5 , 9 10 , 1 } .
(d) Exact threshold for Z/N Z: For N ≥ 2, a completely wild SL2-tiling over Z/N Z exists
if and only if ω(N ) ≥ 3 or ω≥2(N ) ≥ 2. The sharp minimum modulus is N = 30 = 2·3·5,
realized by the 5-periodic Toeplitz vector
w5 = (14, 9, 10, 21, 5) (mod 30),
while ρmax(SL2; Z/N Z) ≤ 9 10 for every 2 ≤ N ≤ 29.
Proof. (a) Let T be an SL2-tiling over an integral domain R, and let W be the set of centers
(i, j) of wild 3 × 3 blocks. By Lemma 2.2(a), every w ∈ W has tw = 0. If two orthogonally
6
```

---

## Page 7

```text
adjacent entries were both 0, any contiguous 2 × 2 block containing them would have determi-
nant 0 ̸= 1; thus W satisfies condition (i) of Lemma 3.1. By Lemma 2.2(b), a center w ∈ W
has det M3 = a + c + g + i ̸= 0, so at least one of its four diagonal neighbors is nonzero and
hence lies outside W ; thus W satisfies condition (ii). Lemma 3.1 gives ρ(T ) ≤ 2 5 . Conversely,
for T (v5) i,j = v5((i − j) mod 5), the five contiguous 2 × 2 minors v5(d)2 − v5(d − 1)v5(d + 1) equal
1 for all d ∈ Z/5Z, and the five 3 × 3 minors (indexed by center residue d ∈ {0, 1, 2, 3, 4})
equal (−1, 0, −1, 0, 0) (verified in Lean 4 as v5_sl2_valid_and_wild). Since −1 ̸= 0 in every
nonzero ring R, the image of T (v5) in R achieves wild density 2 5 .
(b) Let (R, m) be a finite local ring with m ̸= 0. Every element of R \ m is a unit. By
Lemma 2.2(a), every wild center w ∈ W must satisfy tw ∈ m. Passing to the residue field
R/m, no two orthogonally adjacent entries can both lie in m (else the 2 × 2 block containing
them would have determinant in m, never 1). Thus W is an orthogonally independent set of
Z2. Partitioning [−L, L]2 into horizontal dominoes (with at most 2L + 1 boundary singletons)
shows |W ∩ [−L, L]2| ≤ 1 2 (2L + 1)2 + O(L), whence ρmax(SL2; R) ≤ 1 2 .
For exact attainability, because R is finite local with m ̸= 0, its maximal ideal is nilpotent
(ms = 0, ms−1 ̸= 0 for some s ≥ 2). Choose any nonzero socle element ε ∈ ms−1 ⊆ Soc(R), so
ε ̸= 0 and ε · m = 0 (in particular ε2 = 0). Define T : Z2 → R on the odd checkerboard (i + j
odd) by
ti,j := (−1)(i−j−1)/2 ∈ {−1, +1},
and on the even checkerboard (i+j even) by ti,j := ε·αi,j for a choice of αi,j ∈ {0, 1} depending
on whether 2 ∈ m:
• Every contiguous 2 × 2 block has one even diagonal (product in ε2R = 0) and one odd
diagonal: if the top-left corner is even, the odd anti-diagonal consists of (i, j + 1) and
(i + 1, j) whose index (i − j − 1)/2 differs by 1, giving product −1 and determinant
0 − (−1) = 1; if the top-left corner is odd, the odd main diagonal consists of (i, j) and
(i + 1, j + 1) with identical (i − j − 1)/2, giving product +1 and determinant 1 − 0 = 1.
Hence T is an SL2-tiling for any choice of αi,j ∈ {0, 1}.
• At any even center (i, j) with four diagonal neighbors (i±1, j±1) carrying εα1, εα2, εα3, εα4
and orthogonal unit neighbors (b, d, f, h) = (s, −s, s, −s) (s = ±1), direct expansion us-
ing ε2 = 0 yields
det M3 = ε (α1 + α2 + α3 + α4).
• Case 1: 2 /∈ m (2 ∈ R×). Set αi,j ≡ 1 identically on all even sites. Then det M3 = 4ε ̸= 0
(since 4 = 22 ∈ R× and ε ̸= 0) at every even site.
• Case 2: 2 ∈ m. Because ε ∈ Soc(R), we have 2ε = 0. Set αi,j := a(((i + j)/2) mod 4)
where a = (0, 0, 1, 1). For u = (i + j)/2, the four diagonal neighbors have half-sums
u + 1, u − 1, u, u, so
det M3 = ε
(
a(u + 1) + a(u − 1) + 2a(u)
)
= ε
(
a(u + 1) + a(u − 1)
)
= ε ̸= 0
at every even site (since a(u + 1) + a(u − 1) = 1 for all u ∈ Z/4Z).
In both cases, W2(T ) is the entire even checkerboard, giving ρ(T ) = 1 2 .
(c) Write w1 := ωﬁeld(R) and w2 := ωnonﬁeld(R). Lemma 2.3(b) together with parts (a)–(b)
gives ρmax(SL2; R) ≤ min(1, 2 5 w1 + 1 2 w2). To prove equality across all seven regimes of (w1, w2),
we combine four universal building blocks (all valid over Z, hence mapping to every factor Rr,
with all wild 3 × 3 determinants equal to ±1 ∈ R× r ):
1. T (v5) from (a), wild on i − j ≡ 0, 2 (mod 5) (density 2 5 , det3 = −1).
7
```

---

## Page 8

```text
2. The 20-periodic pure-even integer tiling T (v20) i,j := v20((i + 3j) mod 20), where
v20 = (0, 1, 0, −1, 0, 1, 0, −1, 1, 1, 0, −1, 0, 1, 0, −1, 0, 1, −1, −1),
wild on i+3j ≡ 0, 2, 4, 6 (mod 10) (density 2 5 , strictly inside the even checkerboard i+j ≡
0 (mod 2), det3 ∈ {−1, +1}; verified in Lean 4 as v20_pure_even_sl2_valid_and_wild).
3. The 4 × 4-periodic integer tiling T (gq ) defined by the fundamental block
gq =


1 0 −1 0
1 1 0 −1
−1 0 1 0
0 −1 0 1

 ,
wild on the sublattice (2Z) × (2Z + 1) (density 1 4 , strictly inside the odd checkerboard,
det3 = +1; verified in Lean 4 as gq_sublattice_sl2_valid_and_wild).
4. The socle-checkerboard tiling T (soc) from (b), wild on the entire even (or shifted odd)
checkerboard (density 1 2 ).
Each regime of (w1, w2) is now realized explicitly via Lemma 2.3(a)–(b):
• (1, 0): T (v5) gives 2 5 .
• (0, 1): T (soc) gives 1 2 .
• (2, 0): T (v5) at shifts 0 and +1 gives wild set {0, 2} ∪ {1, 3} = {0, 1, 2, 3} mod 5, density
4
5 .
• (1, 1): T (soc) on the even checkerboard plus T (v20) shifted by (1, 0) (wild on odd residues
{1, 3, 5, 7} mod 10) gives disjoint union density 1 2 + 2 5 = 9 10 .
• (w1, w2) with w2 ≥ 2: two non-field factors with T (soc) on even and odd checkerboards
cover Z2 (density 1).
• (w1, w2) with w2 = 1, w1 ≥ 2: the non-field factor covers the even checkerboard via
T (soc), while two field factors cover (2Z) × (2Z + 1) and (2Z + 1) × (2Z) via T (gq ) and its
(1, 1)-shift, covering all of Z2 (density 1).
• (w1, w2) with w2 = 0, w1 ≥ 3: three field factors carry T (v5) shifted by 0, +1, +2, whose
wild sets {0, 2} ∪ {1, 3} ∪ {2, 4} = Z/5Z cover Z2 (density 1).
(d) For R = Z/N Z, 2 5 ω1(N )+ 1 2 ω≥2(N ) ≥ 1 ⇐⇒ 4ω1(N )+5ω≥2(N ) ≥ 10 ⇐⇒ ω(N ) ≥ 3
or ω≥2(N ) ≥ 2. The smallest integer with ω(N ) ≥ 3 is 2 · 3 · 5 = 30, and the smallest
with ω≥2(N ) ≥ 2 is 22 · 32 = 36; hence every 2 ≤ N ≤ 29 has ρmax(SL2; Z/N Z) ≤ 9 10 .
At N = 30, CRT-combining v5(d) mod 2, v5(d − 1) mod 3, and v5(d − 2) mod 5 yields w5 =
(14, 9, 10, 21, 5) mod 30, whose five 2×2 minors equal 1 mod 30 and whose five 3×3 minors are
(15, 20, 9, 20, 24) mod 30 (all nonzero; verified in Lean 4 as w5_mod30_completely_wild).
4 Middle-Row Rank-Drop Obstruction for Higher-Rank SLk-
Tilings
At rank k = 2, no two wild entries can be orthogonally adjacent in an integral domain because
1 × 1 vanishing forces zero entries. At higher rank k ≥ 3, a wild (k + 1) × (k + 1) window
only requires its central (k − 1) × (k − 1) minor to vanish (Lemma 2.2(a)), which allows many
8
```

---

## Page 9

```text
adjacent wild windows. Indeed, at k = 4, exhaustive enumeration over F2 reveals 576 invertible
4 × 4 matrices whose four contiguous 3 × 3 minors all vanish (e.g., the block anti-diagonal
permutation matrix
( 0 I2
I2 0
)
). Nevertheless, we prove that completely wild SLk-tilings remain
impossible over every integral domain and every local ring at every rank k ≥ 3.
Lemma 4.1 (Middle-Row Rank-Drop Lemma). Let k ≥ 3 and let M ∈ F k×(k−1) be a matrix
of full rank k − 1 over a field F . If both the top (k − 1) × (k − 1) minor (rows 1 . . . k − 1) and
the bottom (k − 1) × (k − 1) minor (rows 2 . . . k) of M vanish, then the middle (k − 2) × (k − 1)
submatrix Mmid (rows 2 . . . k − 1) has exact rank k − 3. In particular, its left nullspace
ker(M T mid) ⊂ F k−2 is 1-dimensional.
Proof. Let r1, . . . , rk ∈ F k−1 be the rows of M . Deleting 2 rows from a rank-(k − 1) ma-
trix lowers its rank by at most 2, so rank(Mmid) ≥ k − 3. Suppose for contradiction that
rank(Mmid) = k − 2, so r2, . . . , rk−1 are linearly independent. Because the top minor van-
ishes, {r1, r2, . . . , rk−1} is linearly dependent, forcing r1 ∈ span(r2, . . . , rk−1). Symmetrically,
vanishing of the bottom minor forces rk ∈ span(r2, . . . , rk−1). Hence span(r1, . . . , rk) =
span(r2, . . . , rk−1) has dimension k − 2 < k − 1, contradicting rank(M ) = k − 1. Thus
rank(Mmid) = k − 3, and by rank–nullity dim ker(M T mid) = (k − 2) − (k − 3) = 1.
Theorem 4.2 (Universal Higher-Rank Tame-Deficit Obstruction). Let k ≥ 3 and let R be
any integral domain or any local ring (R, m).
(a) Impossible k × (2k − 3) all-singular strip: In any SLk-tiling T over R, every con-
tiguous k × (2k − 3) strip contains at least one contiguous (k − 1) × (k − 1) minor (among
its 2(k − 1) such minors) that is a non-zero-divisor in R (in fact, a unit if R is local, or
nonzero if R is a domain).
(b) Universal wild-density ceiling: Every SLk-tiling T over R satisfies
ρmax(SLk; R) ≤ 1 − 1 2(k − 1) < 1.
In particular, no SLk-tiling over Z, any integral domain, or any local ring (such as
Z/peZ, e ≥ 1) can ever be completely wild at any rank k ≥ 2.
Proof. (a) Map R into a field F via a ring homomorphism π : R → F : take F = Frac(R)
(inclusion) when R is an integral domain, or F = R/m (quotient) when (R, m) is local. Notice
that a ∈ R satisfies π(a) = 0 iff a = 0 (domain case) or a ∈ m (non-unit in local case);
conversely, π(a) ̸= 0 implies a is a non-zero-divisor in R (a nonzero element in a domain, or a
unit in a local ring).
Suppose for contradiction that some contiguous k × (2k − 3) strip B of T has all 2(k − 1) of
its contiguous (k − 1) × (k − 1) minors mapped to 0 under π. Work in ¯B := π(B) ∈ F k×(2k−3).
Every contiguous k × k submatrix Lj of ¯B (columns j, . . . , j + k − 1, for 1 ≤ j ≤ k − 2) has
det(Lj ) = π(1) = 1, hence is invertible of rank k.
For each j ∈ {1, . . . , k − 1}, let Mj ∈ F k×(k−1) be the contiguous (k − 1)-column block of
¯B on columns j, . . . , j + k − 2. Since Mj consists of k − 1 columns of an invertible k × k matrix
(Lj for j ≤ k − 2, or Lk−2 for j = k − 1), we have rank(Mj ) = k − 1. Both its top and bottom
(k − 1) × (k − 1) minors vanish by assumption. By Lemma 4.1, the middle (k − 2) × (k − 1)
submatrix Hj of Mj (rows 2, . . . , k − 1, columns j, . . . , j + k − 2) has a nonzero left null-vector
cj ∈ F k−2 \ {0} satisfying cT j Hj = 0.
We claim that the k − 1 vectors c1, c2, . . . , ck−1 ∈ F k−2 are linearly independent. Suppose
to the contrary that they are linearly dependent, and choose a minimal-length consecutive
9
```

---

## Page 10

```text
dependent tuple ca, ca+1, . . . , cb (1 ≤ a < b ≤ k − 1). By minimality, there exists a linear
relation
b∑
j=a
αj cj = 0 with αa ̸= 0 and αb ̸= 0.
Consider column t := a + k − 1 of ¯B (specifically its middle (k − 2)-entry column vector ht ∈
F k−2, which is the final column of the middle rows of La). For every index j ∈ {a + 1, . . . , b},
we have:
• j ≤ b ≤ k − 1 ≤ a + k − 1 = t (since a ≥ 1), and
• j + k − 2 ≥ (a + 1) + k − 2 = a + k − 1 = t.
Therefore column t lies inside the column range [j, j + k − 2] of Hj for every j ∈ {a + 1, . . . , b},
whence cT j ht = 0 for all j = a + 1, . . . , b. Applying the dependence relation to ht gives
αa cT a ht = −
b∑
j=a+1
αj (cT j ht) = 0 =⇒ cT a ht = 0.
Since cT a already annihilates columns a, . . . , a + k − 2 (all of Ha) and now also annihilates
column a + k − 1, the nonzero vector ca ∈ F k−2 lies in the left nullspace of rows 2, . . . , k − 1
of the k × k block La. Hence rows 2, . . . , k − 1 of La are linearly dependent, contradicting
det(La) = 1.
Thus c1, . . . , ck−1 are k − 1 linearly independent vectors inside the (k − 2)-dimensional
vector space F k−2, a contradiction.
(b) By part (a) and Lemma 2.2(a), in every contiguous 2×(k−1) rectangle of (k+1)×(k+1)
windows (whose central (k−1)×(k−1) blocks are precisely the 2(k−1) contiguous (k−1)×(k−1)
submatrices of a k × (2k − 3) strip), at least one window is tame. Tiling [−L, L]2 by disjoint
2 × (k − 1) rectangles (plus O(L) boundary windows) bounds the wild count by
⏐⏐Wk(T ) ∩ [−L, L]2⏐⏐ ≤ 2k − 3 2k − 2 (2L + 1)2 + Ok(L),
yielding ρ(T ) ≤ 1 − 1 2(k−1) .
5 All-Rank Toeplitz SLk-Tilings and the Rank-3 Phase Transi-
tion
We now construct an explicit, uniform family of integer SLk-tilings matching Theorem 4.2’s
Θ(1/k) tame deficit at every rank k ≥ 2 and triggering a sharp phase transition over finite
rings at k = 3.
Theorem 5.1 (All-Rank (2k + 1)-Periodic Toeplitz SLk-Tilings and Exact Θ(1/k) Tame
Deficit). For every integer k ≥ 2, set Pk := 2k + 1 and sk := (−1)k−1, and define the
Pk-periodic vector v(k) : Z/PkZ → {−1, 0, 1} by
v(k) := ( 0, . . . , 0| {z }
k−1
, 1, 0, . . . , 0| {z }
k−1
, sk, sk
)
,
so its only nonzero entries lie at u1 := k − 1 (value +1), u2 := 2k − 1 (value sk), and u3 := 2k
(value sk). Define the Toeplitz array T (k) i,j := v(k)((i − j) mod Pk).
(a) Validity over Z (and every nonzero ring R): For every d ∈ Z/PkZ, the contiguous
k×k Toeplitz block Mk(d) := (v(k)((d+r−c) mod Pk))0≤r,c≤k−1 satisfies det Mk(d) = +1.
10
```

---

## Page 11

```text
Figure 2: Left: Certified band for ρmax(SLk; R) over any integral domain or local ring R
across ranks k = 2 . . . 16, bounded above by the Middle-Row Rank-Drop ceiling 1 − 1 2(k−1)
(Theorem 4.2) and below by the (2k + 1)-periodic Toeplitz family v(k) (Theorem 5.1), with
the sharper k = 3 witness 3 5 . Right: Log–log plot of the tame deficit 1 − ρmax(SLk; R) ∈
[ 1 2k−2 , 3 2k+1 ] = Θ(1/k).
(b) Exact wild set and unit determinants: For every d ∈ Z/PkZ,
det Mk+1(d) =
{
0 if d ∈ Tk := {k − 1, 2k − 1, 2k},
(−1)d+k+1 if d /∈ Tk.
Hence T (k) has exact wild density 2k−2 2k+1 = 1 − 3 2k+1 over Z and over every nonzero
commutative ring R.
(c) Exact Θ(1/k) tame deficit: For every k ≥ 3 and every integral domain or local ring
R,
1
2k − 2 ≤ 1 − ρmax(SLk; R) ≤ 3 2k + 1 , lim k→∞ ρmax(SLk; R) = 1.
Moreover, at k = 3, the 5-periodic Toeplitz vector (0, 0, 1, −1, 1) is an SL3-tiling over Z
with tame set {2, 4} mod 5 and unit wild determinants ±1, sharpening ρmax(SL3; R) ∈
[ 3 5 , 3 4 ].
Proof. (a) In Mk(d), the diagonal offset t = r − c ranges over [−(k − 1), k − 1], and entry
(r, c) is nonzero iff d + t ≡ u1, u2, or u3 (mod 2k + 1). We analyze three exhaustive cases for
d ∈ {0, . . . , 2k}:
• Case 1: 0 ≤ d ≤ k − 1. Set q := k − 1 − d ∈ {0, . . . , k − 1}. Modulo 2k + 1, the
three nonzero offsets are u1 − d = q ∈ [0, k − 1] (value +1), u3 − d ≡ q − k ∈ [−k, −1]
(value sk), and u2 − d ≡ q − k − 1 ∈ [−(k + 1), −2] (value sk, strictly to the right of q − k).
Cyclically shifting the rows of Mk(d) upward by q positions (which multiplies det by
(−1)q(k−q) = (−1)q(k−1)) places rows q, . . . , k − 1 first (contributing diagonal entries +1
and zeros elsewhere in columns 0 . . . k − 1 − q) followed by rows 0, . . . , q − 1 (contributing
sk on the main diagonal and sk on the first super-diagonal, with all entries below the
diagonal equal to 0). Thus the shifted matrix is upper triangular, giving
det Mk(d) = (−1)q(k−1) · 1k−q · sq k = (−1)2q(k−1) = +1.
11
```

---

## Page 12

```text
• Case 2: k ≤ d ≤ 2k − 1. Set q := 2k − 1 − d ∈ {0, . . . , k − 1}. The nonzero offsets
are u2 − d = q ∈ [0, k − 1] (value sk), u3 − d = q + 1 ∈ [1, k] (value sk, strictly below
q), and u1 − d ≡ q − k ∈ [−k, −1] (value +1). Cyclically shifting the rows upward by q
positions produces a lower-triangular matrix with k − q diagonal entries equal to sk and
q diagonal entries equal to +1, giving
det Mk(d) = (−1)q(k−1) · sk−q k · 1q = (−1)k(k−1) = +1,
since k(k − 1) is always even.
• Case 3: d = 2k. The offsets are u3 − 2k = 0 (main diagonal sk), u2 − 2k = −1 (first
super-diagonal sk), while u1 − 2k = −k − 1 /∈ [−(k − 1), k − 1]. Thus Mk(2k) is upper
bidiagonal with determinant sk k = (−1)k(k−1) = +1.
(b) First suppose d ∈ Tk = {k − 1, 2k − 1, 2k}. Consider the central (k − 1) × (k − 1)
submatrix Mk−1(d) of Mk+1(d) (diagonal offsets t ∈ [−(k − 2), k − 2]):
• At d = k − 1, u1 − d = 0 while u2 − d = k and u3 − d ≡ −k lie outside [−(k − 2), k − 2],
so Mk−1(k − 1) = Ik−1 has det = 1.
• At d = 2k − 1, Mk−1(2k − 1) is lower bidiagonal with diagonal sk, so det = sk−1 k ̸= 0.
• At d = 2k, Mk−1(2k) is upper bidiagonal with diagonal sk, so det = sk−1 k ̸= 0.
By Lemma 2.2(a) over Z, det Mk+1(d) = 0 for all d ∈ Tk.
Now suppose d /∈ Tk. We evaluate det Mk+1(d) explicitly in both wild ranges:
• Range 1: 0 ≤ d ≤ k − 2. Set q := k − 1 − d ∈ {1, . . . , k − 1}. In the last row (r = k)
of Mk+1(d), the column index c ∈ {0, . . . , k} satisfies d + k − c ≡ u1 ⇐⇒ c = d + 1 ∈
{1, . . . , k−1}, whereas d+k−c ≡ u2, u3 yields c ≡ 2k+1−q > k and c ≡ 2k−q ≥ k+1 > k.
Hence row k has exactly one nonzero entry, +1 at column c = d + 1. Cofactor expansion
along row k yields det Mk+1(d) = (−1)k+d+1 det(N ), where N is the k × k submatrix
obtained by deleting row k and column d + 1.
In N , columns 0, . . . , d have all entries in rows 0, . . . , q − 1 equal to 0 (since for r < q
and c ≤ d, d + r − c ∈ [0, k − 2] avoids {u1, u2, u3}), while in rows q, . . . , k − 1 they satisfy
d + (q + j) − c = k − 1 + (j − c), forming the exact identity matrix Id+1. Thus N is block
triangular:
N =
(0q×(d+1) Uq×q
Id+1 ∗
)
.
In the q × q block U (rows r ∈ {0, . . . , q − 1}, original columns c = d + 2 + j for
j ∈ {0, . . . , q − 1}), the residue is d + r − c ≡ 2k − 1 + (r − j) (mod 2k + 1), which equals
u2 when r = j, u3 when r = j + 1, and 0 whenever r < j (since 2k − 1 + (r − j) ∈
[2k − q, 2k − 2] ⊂ [k + 1, 2k − 2]). Thus U is lower bidiagonal with diagonal entries sk,
giving det(U ) = sq k and
det(N ) = (−1)q(d+1) det(Id+1) det(U ) = (−1)q(d+1)+q(k−1) = (−1)(k−1−d)(k+d) = +1,
since (k − 1 − d)(k + d) = k(k − 1) − d(d + 1) is always even (certified in Lean 4 as
cyclic_shift_parity_identities). Therefore det Mk+1(d) = (−1)d+k+1.
• Range 2: k ≤ d ≤ 2k − 2. Set p := d − k ∈ {0, . . . , k − 2} and q := 2k − 1 − d =
k − 1 − p ∈ {1, . . . , k − 1}. In the first row (r = 0) of Mk+1(d), d − c ≡ u1 ⇐⇒
c = p + 1 ∈ {1, . . . , k − 1} (value +1), while d − c ≡ u2, u3 gives c ≡ k + 2 + p > k
and c ≡ k + 1 + p > k. Hence row 0 has exactly one nonzero entry, +1 at column
12
```

---

## Page 13

```text
c = p + 1. Cofactor expansion along row 0 gives det Mk+1(d) = (−1)p+1 det(N ′), where
N ′ is obtained by deleting row 0 and column p + 1, retaining original rows 1, . . . , k
and original columns {0, . . . , p} ∪ {p + 2, . . . , k} (partitioned into p + 1 left columns and
q = k − 1 − p right columns):
– For original rows r = 1 + a (0 ≤ a ≤ q − 1) and right columns c = p + 2 + j
(0 ≤ j ≤ q − 1), we have d + r − c = (k + p) + (1 + a) − (p + 2 + j) = k − 1 + (a − j),
which equals u1 = k − 1 iff a = j and vanishes for all a ̸= j (since a − j ∈
[−(q − 1), q − 1] ⊂ [−(k − 2), k − 2]). Thus the upper-right q × q block of N ′ is Iq.
– For original rows r ∈ {q +1, . . . , k} (p+1 rows) and right columns c ∈ {p+2, . . . , k},
we have d+r −c ∈ [k, 2k −2], avoiding {u1, u2, u3} completely; hence the lower-right
(p + 1) × q block is 0(p+1)×q.
– For original rows r = q + 1 + a (0 ≤ a ≤ p) and left columns c = j (0 ≤ j ≤ p), we
have d + r − c = (k + p) + (k − p + a) − j = 2k + (a − j), which equals u3 = 2k on
the diagonal a = j, u2 = 2k − 1 on the first super-diagonal a = j − 1, and 0 below
the diagonal (a > j, where 2k + (a − j) ≡ a − j − 1 ∈ [0, p − 1] ⊂ [0, k − 3]). Thus
the lower-left (p + 1) × (p + 1) block L is upper bidiagonal with diagonal sk and
det(L) = sp+1 k .
Hence N ′ = ( ∗ Iq L 0 ) is block triangular, yielding
det(N ′) = (−1)q(p+1) det(Iq) det(L) = (−1)(k−1−p)(p+1)+(p+1)(k−1) = (−1)p(p+1) = +1,
and det Mk+1(d) = (−1)p+1 = (−1)d−k+1 = (−1)d+k+1 (since 2k is even).
(c) Combining Theorem 4.2(b) and part (b) gives 1 2k−2 ≤ 1 − ρmax(SLk; R) ≤ 3 2k+1 for all
k ≥ 3. For k = 3, direct verification of the five contiguous 3 × 3 and 4 × 4 Toeplitz blocks of
(0, 0, 1, −1, 1) (machine-checked in Lean 4 as sl3_p5_witness_valid) confirms det3 = 1 for
all d ∈ Z/5Z and det4 = (−1, 1, 0, −1, 0), giving wild density 3 5 .
Theorem 5.2 (Exact Rank-3 Phase Transition over Finite Commutative Rings). Fix any
rank k ≥ 3.
(a) Complete characterization: A finite commutative ring R admits a completely wild
(density-1) SLk-tiling if and only if R is not a local ring (i.e., R has at least two local
factors in its Artinian decomposition, ω(R) ≥ 2).
(b) Sharp Z/N Z threshold: A completely wild SLk-tiling over Z/N Z (N ≥ 2) exists if and
only if N is not a prime power. Consequently, the minimum completely wild modulus
undergoes a sharp phase transition at rank k = 3:
Nmin(2) = 30 −→ Nmin(k) = 6 = 2 · 3 (∀k ≥ 3).
At k = 3, CRT-combining (0, 0, 1, −1, 1) mod 2 with its +1-shift mod 3 yields the explicit
5-periodic completely wild SL3-tiling w(3) 5 = (4, 0, 3, 1, 5) mod 6.
Proof. If R is local, Theorem 4.2(b) proves ρmax(SLk; R) ≤ 1 − 1 2(k−1) < 1, so no completely
wild SLk-tiling exists. Conversely, if R ∼= ∏m r=1 Rr with m ≥ 2, assign to R1 the image of
T (k) from Theorem 5.1 (tame set Tk = {k − 1, 2k − 1, 2k} mod (2k + 1)) and to R2 (and any
remaining Rr) the +2-shifted copy T (k) i−2,j (tame set Tk + 2 = {k + 1, 0, 1} mod (2k + 1)). For
every k ≥ 3, k − 1 ≥ 2 and k + 1 ≤ 2k − 2 < 2k − 1, so Tk ∩ (Tk + 2) = ∅ (certified in Lean 4 as
tame_set_shift2_disjoint_all_k). By Lemma 2.3(a)–(b), the resulting SLk-tiling over R
has wild set Z2 (completely wild). Part (b) specializes to R = Z/N Z (local iff N = pe), with
w(3) 5 = (4, 0, 3, 1, 5) mod 6 certified in Lean 4 as sl3_mod6_completely_wild.
13
```

---

## Page 14

```text
Figure 3: Explicit periodic completely wild CRT tilings illustrating the sharp rank-3 phase
transition. (a) Minimum completely wild SL2-tiling over Z/30Z via w5 = (14, 9, 10, 21, 5) (blue:
wild mod 2; green: mod 3; orange: mod 5; purple: wild mod both 2 and 5). (b) Square-factor
SL2-tiling over Z/36Z splitting even sites (blue, wild mod 4) and odd sites (red, wild mod 9).
(c) Minimum completely wild SL3-tiling over Z/6Z via w(3) 5 = (4, 0, 3, 1, 5) (blue: wild mod 2;
green: mod 3; purple: wild mod both 2 and 3).
6 Standalone Lean 4.36.0 Formalization and Zero-Float Verifi-
cation
Core algebraic identities, the exhaustive 256-case C8 discharging proof, all four universal SL2
building blocks, the N < 30 arithmetic exclusion, the k = 3 rank-drop identity, the cyclic-shift
parity laws, the universal +2 disjoint-shift theorem for all k ≥ 3, and finite-rank SL3, SL4 wit-
nesses are machine-checked in standalone Lean 4.36.0 (SLkWildCore.lean under src/lean/,
zero Mathlib, zero sorry, zero grind, zero custom axioms, compiled cleanly via lake build
with -DwarningAsError=true). The module contains 63 declarations (29 public theorems,
1 private theorem, 33 definitions/structures); Table 1 maps the 29 public theorems to the
manuscript.
While the general-ring Artinian decomposition, general-k linear-algebraic rank-drop induc-
tion (Theorem 4.2), and general-k determinant evaluations (Theorem 5.1(a)–(b)) rest on our
analytical proofs in Sections 2–5, our zero-float Python verification suite (verify_slk_wild.py
under src/python/, using exact Bareiss integer determinants and fractions.Fraction) cor-
roborates every theorem across extensive finite scopes with zero violations; Tables 2 and 3
record the certified outcomes and immutable SHA-256 digests.
7 Open Problems and Future Directions
Our results completely determine ρmax(SL2; R) for all finite commutative rings, prove that
limk→∞ ρmax(SLk; R) = 1 with exact Θ(1/k) tame deficit over all integral domains and local
rings, and establish the sharp rank-3 phase transition Nmin(2) = 30 → Nmin(k) = 6. Two
sharp open problems emerge:
Conjecture 7.1 (Exact wild density of SL3-tilings over Z). Determine the exact value of
ρmax(SL3; Z) ∈ [ 3 5 , 3 4 ] (and more generally whether ρmax(SL3; R) coincides across all integral
domains R, or differs between Z, F2, and non-field local rings Z/peZ).
14
```

---

## Page 15

```text
Table 1: Mapping of all 29 public Lean 4.36.0 kernel-checked theorems in SLkWildCore.lean
(63 total declarations; 0 sorry, 0 grind, 0 custom axioms, -DwarningAsError=true).
Result Lean 4.36.0 Public Theorem(s) Certified Statement
Lem. 2.2 desnanot_jacobi_3x3,
sl2_desnanot_zero_obstruction,
sl2_nonzero_center_tame, sl2_centered_zero_det3,
sl2_desnanot_mod_obstruction
Exact 3 × 3 Desnanot–Jacobi identity,
integral/modular zero-divisor obstructions,
and centered-zero law det3 = a + c + g + i.
Lem. 3.1 discharging_c8_le_eight,
discharging_global_two_fifths
Exhaustive 256-case C8 discharging bound
(ch1 ≤ 8) and conservation
20|W | ≤ 8(|W | + |U |) =⇒ 5|W | ≤ 2|V |.
Thm. 3.2(a)–(b) sl2_orthog_nonunit_row, sl2_orthog_nonunit_col,
v5_sl2_valid_and_wild,
v20_pure_even_sl2_valid_and_wild,
gq_sublattice_sl2_valid_and_wild,
socle_odd_p2_2x2_even_tl,
socle_odd_p2_2x2_odd_tl, socle_odd_p2_det3_wild,
z4_socle_checkerboard_half_wild
Non-unit orthogonal independence, all
universal integer building blocks
(v5, v20, gq ), symbolic odd-p2
socle-checkerboard density 1 2 , and Z/4Z
density 1 2 witness.
Thm. 3.2(c)–(d) v5_three_shifts_cover_Z5,
w5_mod30_completely_wild,
sl2_below_30_strictly_sub_one,
sl2_at_30_reaches_ten, sl2_at_36_reaches_ten
Three-shift cover of Z/5Z, explicit
w5 = (14, 9, 10, 21, 5) mod 30 completely
wild witness, and 4ω1(N ) + 5ω≥2(N ) ≤ 9
for all 2 ≤ N ≤ 29.
Thm. 4.2 middle_row_rank_drop_k3 Exact k = 3 rank-drop obstruction:
vanishing of all four 2 × 2 contiguous
minors forces det3 = 0.
Thm. 5.1 cyclic_shift_parity_identities,
slk_tame_deficit_band, sl3_p5_witness_valid,
sl3_v3_p7_witness_valid, sl4_v4_p9_witness_valid
Cyclic-shift sign parities, deficit
inequalities 1 2k−2 ≤ 3 2k+1 and 2k−2 2k+1 > 1 2 ,
plus kernel-checked SL3 (3/5, 4/7) and
SL4 (2/3) witnesses.
Thm. 5.2 tame_set_shift2_disjoint_all_k,
sl3_mod6_completely_wild
Universal +2 disjointness Tk ∩ (Tk + 2) = ∅
(∀k ≥ 3) and w(3) 5 = (4, 0, 3, 1, 5) mod 6
completely wild SL3 witness.
Conjecture 7.2 (Exact asymptotic tame-deficit constant as k → ∞). Determine the exact
limit constant
c⋆ := lim
k→∞
k
(
1 − ρmax(SLk; Z)
)
∈
[ 1
2 , 3 2 ] .
In particular, can a 2-dimensional (non-Toeplitz) construction achieve 1 − ρmax(SLk; Z) ≤ 1 k ,
or can a 2-dimensional rank-drop argument over k × k / (k + 1) × (k + 1) patches tighten
Theorem 4.2’s lower bound above 1 2k−2 ?
Archival Availability and Governance. The canonical PDF, standalone Lean 4.36.0 core,
zero-float verification script, and JSON summary are permanently archived at https://airr
.science/papers/ARR-2026-2CENJW9FJX869AMT/ and https://github.com/arr-resea
rch/arr-research.github.io/tree/main/papers/2026/11/2C/ARR-2026-2CENJW9FJX8
69AMT. Manuscript licensed CC-BY-4.0; companion code and data licensed MIT. Authored
by Lluis Eriksson (owner and administrator of AIRR) with Google Antigravity assistance,
evaluated under AIRR-FOUNDER-1.0 by two isolated frontier models (Google/hydrogen and
Google/carbon).
References
[1] M. F. Atiyah and I. G. Macdonald. Introduction to Commutative Algebra. Addison–
Wesley, Reading, MA, 1969.
[2] François Bergeron and Christophe Reutenauer. SLk-tilings of the plane. Illinois Journal
of Mathematics, 54(1):263–300, 2010.
15
```

---

## Page 16

```text
Table 2: Summary of exact zero-float computational verifications (verify_slk_wild.py and
verification_summary.json; 0 violations across all checks).
Verification Domain Scope Viol. Exact Certified Outcome
C8 discharging & SL2 blocks 256 cfgs, 8 pe 0 47 indep. cfgs, max charge 8/20 (10 tight); v5, v20, gq , socle
pe exact.
All SL2 moduli Z/N Z N = 2 . . . 100 0 Exact CRT match on all 99 moduli; Nmin(2) = 30; first
ten: 30, 36, 42, 60, . . . .
Rank-drop exhaustive checks 85,731 mats 0 k = 3 (F2: 512; F3: 19,683): 0 viol.; k = 4 (F2:
65,536 → 576 single 4 × 4s → 0 4 × 5 strips).
All-rank Toeplitz family v(k) k = 2 . . . 16 0 detk = 1, exact tame set {k − 1, 2k − 1, 2k}, exact wild sign
(−1)d+k+1 everywhere.
Completely wild SLk over Z/6Z k = 3 . . . 10 0 Explicit +2-shift CRT vectors verified 100% wild over
Z/6Z; SL3 period-5 (4, 0, 3, 1, 5).
Table 3: Immutable SHA-256 digests and sizes of the archived companion verification artifacts
(AIRR record ARR-2026-2CENJW9FJX869AMT).
Archived Artifact Path Bytes SHA-256 Digest
src/lean/SLkWildCore.lean 24,640 0bed51c91ce8574976a97efae36388e5ecee37842952771a67d36b209c81f218
src/python/verify_slk_wild.py 26,488 854779c70861962798738256e96b2185638e5107aad7021aeb9aae4727ec1d71
data/verification_summary.json 7,974 61d0339471098a1427ac243b6c62f704941acfbf737048ee413fb4fb055e373c
[3] J. H. Conway and H. S. M. Coxeter. Triangulated polygons and frieze patterns. The
Mathematical Gazette, 57(400–401):87–94, 175–183, 1973.
[4] H. S. M. Coxeter. Frieze patterns. Acta Arithmetica, 18(1):297–310, 1971.
[5] Michael Cuntz and Thorsten Holm. Frieze patterns over integers and other sub-
sets of the complex numbers. Journal of Combinatorial Algebra, 3(2):153–188, 2019.
arXiv:1711.03724.
[6] Thorsten Holm and Peter Jørgensen. SL2-tilings and triangulations of the strip. Journal
of Combinatorial Theory, Series A, 120(7):1817–1834, 2013.
[7] Sophie Morier-Genoud. Coxeter’s frieze patterns at the crossroads of algebra, geometry
and combinatorics. Bulletin of the London Mathematical Society, 47(6):895–938, 2015.
[8] Ian Short. Classifying SL2-tilings. Transactions of the American Mathematical Society,
376(1):1–38, 2023.
[9] Ian Short, Matty van Son, and Andrei Zabolotskii. Frieze patterns and Farey complexes.
Advances in Mathematics, 472:110278, 2025. arXiv:2312.12953.
[10] Andrei Zabolotskii. Wildest SL2-tilings. Examples and Counterexamples, 2025.
arXiv:2508.09773.
16
```
