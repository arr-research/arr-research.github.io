# Universal Odd-k Terminal SNF Pyramids, Even-k Composite-h Interior Sub-Pyramids, and the Complete 2-Adic Negacyclic Dichotomy for All k-Path Distance Matrices D(P_n^k)

- **AIRR ID:** `ARR-2026-792TMPAHVB8D4T6V` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We establish three universal, self-contained, closed-form integral Smith Normal Form (SNF) theorems governing the full n x n distance matrix D(P_n^k) of the k-th power of a path P_n^k, exploiting the k x k unimodular-equivalent kernel M_full^{uni}(n - 1, k) = diag(I_h, 0) + sum_{s=0}^{n-2} u_s v_s^T (h = k - 1), proved self-containedly in Appendix A. First (Theorem 2.1), for every odd k >= 3 (L_k = 2kh) and every t >= 0, we prove directly by CRT cancellation that the terminal apex matrix has exact rank 1, M_full^{uni}(t L_k + L_k - h, k) = -(t + 1)h e_h e_h^T, that its positive wing 0 <= delta <= h is literally diagonal, and that a four-operation GL_k(Z) diagonalization of its negative wing yields a symmetric terminal SNF pyramid of width 2k - 1: SNF_{!=1}(D(P_{t L_k + L_k - h + 1 + delta}^k)) = [(k - 1)(t + 1), 0^{(k - 1) - |delta|}] for all |delta| <= k - 1. Second (Theorem 3.3), we completely resolve Open Problem 1 of ARR-2026-31PJ1W2WBT8FSV8D: for every even k >= 2, every q >= 0, and g = gcd(q + 1, k - 1), an explicit inversion-free orbit-telescoping reduction collapses M_full^{uni}(qk + 1 + delta, k) to an exact (g + 1) x (g + 1) template for all |delta| <= g - 1, yielding a symmetric interior SNF sub-pyramid of width 2g - 1: [(q + 1)/g, q + 1, 0^{(g - 1) - |delta|}] (omitting 1s). Third (Theorem 4.1), two universal row operations transform M_full^{uni}(qk + 1, k) for all k >= 2 into the unified negacyclic block-triangular form [[N_q^{(h)}, b_q], [0, -(q + 1)]] with N_q^{(h)} = sum_{c=0}^q (-S_h)^c (S_h^h = -I_h) and 2 b_q = N_q^{(h)} 1_h - (q + 1) 1_h, forcing a sharp 2-adic dichotomy for odd k >= 3: whenever v_2(q + 1) > v_2(h), width-(2g + 1) singular interior sub-pyramids [(q + 1)/2, 0^{g - |delta|}] hold for all |delta| <= g; whenever v_2(q + 1) <= v_2(h), exact 2-elementary torsion [2^{g - 2}, 2(q + 1)] (g >= 2) or [q + 1] (g = 1, omitting 1 at q = 0) holds at delta = 0. Core universal arithmetic identities are formalized constructively in standalone Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and certified across 1,208 exact integer checks in an AST-audited zero-float Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Odd-k Terminal SNF Pyramids, Even-k
Composite-h Interior Sub-Pyramids, and the
Complete 2-Adic Negacyclic Dichotomy for All
k-Path Distance Matrices D(P k n )
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We establish three universal, self-contained, closed-form integral Smith Normal Form
(SNF) theorems governing the full n × n distance matrix D(P k n ) of the k-th power of a
path P k n , exploiting the k × k unimodular-equivalent kernel M uni full (n − 1, k) = diag(Ih, 0) +∑n−2
s=0 usvT s (h := k − 1) introduced in [6] and proved self-containedly in Appendix A. First
(Theorem 2.1), for every odd k ≥ 3 (Lk := 2kh) and every t ≥ 0, we prove directly by
CRT cancellation that the terminal apex matrix has exact rank 1, M uni full (tLk + Lk − h, k) =
−(t + 1)h eheT h , that its positive wing 0 ≤ δ ≤ h is literally diagonal diag(0h−δ , 1δ , −(t + 1)h),
and that a four-operation GLk(Z) diagonalization of the negative wing yields a symmetric
terminal SNF pyramid of width 2k − 1:
SNF̸=1
(
D(P k tLk +Lk −h+1+δ ) ) = [ (k − 1)(t + 1), 0(k−1)−|δ|] (|δ|≤ k − 1).
Second (Theorem 3.3), we completely resolve Open Problem 1 of [6]: for every even k ≥ 2,
every q ≥ 0, and g := gcd(q + 1, k − 1), an explicit inversion-free orbit-telescoping reduction
collapses M uni full (qk + 1 + δ, k) to an exact (g + 1) × (g + 1) template for all |δ|≤ g − 1, yielding
a symmetric interior SNF sub-pyramid of width 2g − 1:
SNF̸=1
(
D(P k qk+2+δ ) ) = [ q + 1 g , q + 1, 0(g−1)−|δ| ] (|δ|≤ g − 1, omitting 1s).
Third (Theorem 4.1), we show that two universal row operations transform M uni full (qk +
1, k) for all k ≥ 2 (both even and odd) into the unified negacyclic block-triangular form( N (h) q bq
0 −(q+1)
)
with N (h) q = ∑q c=0(−Sh)c (Sh h = −Ih) and 2bq = N (h) q 1h − (q + 1)1h. Along
each of the g orbits of length d0 = h/g, the coupling column telescopes identically to
1−(−1)mk
2 (m := (q + 1)/g), forcing a sharp 2-adic dichotomy for odd k ≥ 3: (i) whenever
v2(q + 1) > v2(h) (m even, so 4 | (q + 1)), every orbit closes with zero residue and exact
weight cr = 1, generating a width-(2g + 1) interior SNF sub-pyramid SNF̸=1(D(P k qk+2+δ )) =
[(q + 1)/2, 0g−|δ|] for all |δ|≤ g; (ii) whenever v2(q + 1) ≤ v2(h) (m odd), every orbit closes
with factor 2eT r +eT h , yielding exact 2-elementary torsion SNF̸=1(D(P k qk+2)) = [2g−2, 2(q+1)]
for g ≥ 2 and [q + 1] for g = 1 (omitting 1 at q = 0). The core universal arithmetic iden-
tities underlying all three theorems are formalized constructively in standalone Lean 4.36.0
(zero Classical.choice, zero sorryAx, -DwarningAsError=true), and all matrix congru-
ences, orbit collapses, and direct full-matrix SNF cross-checks are certified across 1,208 exact
integer cases in a zero-float Python verification suite.
1
AIRR.SCIENCE  ·  ARR-2026-792TMPAHVB8D4T6V v1  [Mathematics]  2 Dec 2026

1 Introduction
The distance matrix D(G) = (distG(i, j))0≤i,j<n of a connected graph G is a central object in
algebraic graph theory, beginning with the Graham–Pollak tree determinant formula [9], the
Graham–Lovász distance polynomial theory [8], distance unimodular equivalence [10], and broad
spectral surveys [2, 1]. For the k-th power of a path P k n (k ≥ 2, n ≥ 2), whose distance entries
are D(P k n )i,j = ⌈|i − j|/k⌉, computing the full integral Smith Normal Form SNF(D(P k n )) over Z
resisted classical centrosymmetric decompositions [3] because splitting D(P k n ) into symmetric
and skew sectors divides determinants by powers of 2 and obstructs 2-primary elementary-divisor
gluing [5, 4, 7].
In Frontier F82 [6], that 2-primary obstruction was bypassed completely via an entrywise
SLn(Z) congruence −P (k) n D(P k n )(P (k) n )T = B(k) n−1 and an exact bordered banded-Toeplitz col-
lapse showing that for every k ≥ 2 and every n ≥ 2, the non-unit invariant factors of the n × n
matrix D(P k n ) coincide identically with those of an explicit k × k integer kernel M uni full (n − 1, k):
SNF̸=1
(
D(P k n ) ) = SNF̸=1 ( M uni full (n − 1, k) ) , (1)
where SNF̸=1(A) denotes the multiset (written in divisibility order, with trailing zeros) of in-
variant factors of A different from 1. To make the present manuscript completely self-contained
and unconditional, Appendix A includes a concise, complete proof of (1) following [6]. Fron-
tier F82 used (1) to prove a universal even-k terminal SNF pyramid of width 2k − 3, an even-k
direct-sum GCD-circulant formula at n = qk + 2, and the complete 12-residue SNF of D(P 4 n ),
while leaving open two natural structural questions:
1. (F82 Open Problem 1) When k is even and h := k − 1 is composite, each nontrivial divisor
g = gcd(q + 1, h) > 1 creates an interior nullity peak of height g − 1 at n = qk + 2. Does
every such peak sit atop a complete, closed-form symmetric interior SNF sub-pyramid?
2. (Odd-k full-matrix SNF architecture) For odd k ≥ 3 (h = k − 1 even), what are the exact
terminal SNF pyramids, and what governs the interior slices n = qk + 2 + δ where the
circulant sign-conjugation of even k breaks down?
The present paper resolves both questions completely in a single unified framework built
directly on the rank-1 outer-product representation of M uni full (N, k):
• Section 2 (Theorem 2.1): For every odd k ≥ 3 (h = k − 1 even, Lk = 2kh) and every
t ≥ 0, we give a direct CRT proof of the rank-1 period shift, show that the terminal apex
N0 = tLk + Lk − h collapses to −(t + 1)h eheT h , show that its positive wing 0 ≤ δ ≤ h
is literally diagonal, and diagonalize its negative wing in four GLk(Z) steps to obtain the
full width-(2k − 1) terminal SNF pyramid [(k − 1)(t + 1), 0(k−1)−|δ|] for all |δ|≤ k − 1.
• Section 3 (Theorem 3.3): Introducing an inversion-free direct orbit-telescoping reduc-
tion over the g = gcd(q + 1, h) cycles of step −(q + 1) mod h together with an exact
orbit-sign identity τt = (−1)jt−j0 (proving cr = 1 and universal perturbation sign cancel-
lation), we collapse M uni full (qk + 1 + δ, k) to an explicit (g + 1) × (g + 1) matrix Sq(k, δ)
for every even k ≥ 2, every q ≥ 0, and every |δ|≤ g − 1, proving the universal width-
(2g − 1) interior sub-pyramid law [(q + 1)/g, q + 1, 0(g−1)−|δ|] and completely settling Open
Problem 1 of [6].
• Section 4 (Theorem 4.1): Using the same unified negacyclic block-triangular form( N (h) q bq
0 −(q+1)
)
, an exact pairing identity on row 0, and an alternating orbit-sum proof of
the literal coupling value (Sq(k, 0))0,g = −(q + 1)/2, we establish the sharp odd-k 2-adic
dichotomy between width-(2g + 1) singular sub-pyramids [(q + 1)/2, 0g−|δ|] (v2(q + 1) >
v2(h), |δ|≤ g) and nonsingular 2-elementary torsion [2g−2, 2(q + 1)] (g ≥ 2) or [q + 1]
(g = 1) when v2(q + 1) ≤ v2(h).
2

• Section 5 & Appendix A: We document our standalone constructive Lean 4.36.0 core,
our 1,208-case zero-float exact integer verification suite, and the self-contained proof of (1).
Notation and Rank-1 Outer-Product Representation of M uni full (N, k)
Throughout this paper, fix an integer k ≥ 2 and set h := k − 1. All matrices of size k × k
are indexed 0-based by {0, 1, . . . , h}, with standard basis vectors e0, . . . , eh ∈ Zk and 1h :=
(1, . . . , 1)T ∈ Zh. For each integer s ≥ 0, define the column vectors us, vs ∈ Zk by
us :=



(
1h
−1
)
, s ≡ 0 (mod k),
−eh−r, s ≡ r (mod k), 1 ≤ r ≤ h,
vs := (−1)⌊s/h⌋ eh−1−(s mod h) +1⌊s/h⌋ even eh,
(2)
where s mod h ∈{0, 1, . . . , h − 1}. As established in Appendix A (following [6]), the universal
k × k unimodular kernel M uni full (N, k) (N := n − 1 ≥ 1) has the exact cumulative rank-1 outer-
product representation
M uni full (N, k) = diag(Ih, 0) +
N −1∑
s=0
usvT s . (3)
In particular, advancing N ↦→ N +1 adds the single sparse rank-1 term uN vT N , and decrementing
N ↦→ N − 1 (for N ≥ 2) subtracts uN −1vT N −1.
2 Universal Odd-k Terminal SNF Pyramids of Width 2k − 1
For odd k ≥ 3, h = k − 1 is even, and the full period of the summands usvT s is Lk := 2kh =
lcm(k, 2h) (since gcd(k, 2h) = gcd(h + 1, 2h) = 1 for even h). We first verify directly the exact
rank-1 period shift law:
Lk −1∑
s=0
usvT s = −h eheT h , hence M uni full (N + tLk, k) = M uni full (N, k) − th eheT h (4)
for all N ≥ 1 and t ≥ 0. Indeed, since gcd(k, 2h) = 1, by the Chinese Remainder Theorem as s
runs over {0, . . . , 2kh − 1}, the pair (s mod k, s mod 2h) hits every element of (Z/kZ) × (Z/2hZ)
exactly once, so the sum factors as
(∑k−1
r=0 ur
)(∑2h−1
p=0 vT p ) . Here ∑k−1 r=0 ur = (1h ⊕ (−1)) −∑h
r=1 eh−r = −eh; meanwhile, in ∑2h−1 p=0 vT p , the first h terms (⌊p/h⌋ = 0) and last h terms
(⌊p/h⌋ = 1) cancel in coordinates 0, . . . , h − 1 while contributing h to coordinate h, yielding∑2h−1
p=0 vT p = h eT h . Multiplying gives (−eh)(heT h ) = −h eheT h , proving (4).
Theorem 2.1 (Universal Odd-k Terminal SNF Pyramid). Let k ≥ 3 be odd, h := k − 1 (even),
Lk := 2kh, and let t ≥ 0 be an integer. Set the terminal apex index N0 := tLk + Lk − h. Then:
(a) Exact Rank-1 Apex Identity:
M uni full (N0, k) = −(t + 1)h eheT h .
(b) Literal Diagonal Positive Wing (0 ≤ δ ≤ h):
M uni full (N0 + δ, k) = diag ( 0, . . . , 0| {z }
h−δ
, 1, . . . , 1| {z }
δ
, −(t + 1)h
)
.
(c) Full Width-(2k − 1) Terminal SNF Pyramid (|δ|≤ k − 1): For every integer δ with
|δ|≤ k − 1 and n = N0 + 1 + δ,
SNF̸=1
(
D(P k n ) ) = [ (k − 1)(t + 1), 0(k−1)−|δ|] .
3

Proof. We first establish the positive-wing tail identity for w ∈{0, 1, . . . , h − 1}. Since Lk = 2kh
and k = h + 1, direct integer arithmetic (formalized in Section 5 as thm1) gives
N0 + w = (2th + 2h − 1)k + (w + 1) = (2tk + 2k − 1)h + w.
Because 1 ≤ w + 1 ≤ h < k, we have (N0 + w) mod k = w + 1, so (2) gives uN0+w = −eh−1−w.
Simultaneously, since 0 ≤ w < h and the quotient 2tk+2k−1 is odd, (2) gives vN0+w = −eh−1−w
(with zero eh-component). Therefore, for every w ∈{0, 1, . . . , h − 1},
uN0+wvT N0+w = (−eh−1−w)(−eh−1−w)T = +eh−1−weT h−1−w. (5)
Summing (5) over all w = 0, . . . , h − 1 gives ∑h−1 w=0 uN0+wvT N0+w = diag(Ih, 0). On the other
hand, N0 + h = (t + 1)Lk, so (3) and (4) give
M uni full ((t + 1)Lk, k) = diag(Ih, 0) − (t + 1)h eheT h .
Subtracting ∑h−1 w=0 uN0+wvT N0+w = diag(Ih, 0) yields part (a): M uni full (N0, k) = −(t + 1)h eheT h .
Adding back the first δ terms (0 ≤ δ ≤ h) of (5) immediately yields the literally diagonal matrix
of part (b), whose non-unit invariant factors are [(k − 1)(t + 1), 0h−δ ].
It remains to establish part (c) on the negative wing δ = −d for 1 ≤ d ≤ h. By (3)
and part (a), M uni full (N0 − d, k) = −(t + 1)h eheT h −∑d w=1 uN0−wvT N0−w. For w = 1, we have
N0 − 1 = (2th + 2h − 1)k = (2tk + 2k − 2)h + (h − 1) with even quotient 2tk + 2k − 2, so (2)
gives
uN0−1 =
( 1h
−1
)
, vN0−1 = e0 + eh.
For 2 ≤ w ≤ d, we have N0 − w = (2th + 2h − 2)k + (k + 1 − w) = (2tk + 2k − 2)h + (h − w)
with the same even quotient 2tk + 2k − 2 and 1 ≤ k + 1 − w = h + 2 − w ≤ h, so (2) gives
uN0−w = −eh−(h+2−w) = −ew−2, vN0−w = ew−1 + eh.
Consequently,
M uni full (N0 − d, k) = −(t + 1)h eheT h −
( 1h
−1
)
(e0 + eh)T +
d∑
w=2
ew−2(ew−1 + eh)T .
We diagonalize this matrix over Z in four elementary GLk(Z) steps:
1. Subtract column j from column h for each j = 1, . . . , d − 1. Since column j equals +ej−1,
this cancels the +ew−2eT h terms completely, leaving −(t + 1)h eheT h − (1h ⊕ (−1))(e0 +
eh)T + ∑d−1 j=1 ej−1eT j .
2. Subtract column 0 from column h. Since column 0 is −(1h ⊕ (−1)), this cancels −(1h ⊕
(−1))eT h , leaving column h equal to pure −(t + 1)h eh.
3. Notice that row d − 1 (valid since d − 1 ≤ h − 1) now equals −eT 0 identically, because the
sum ∑d−1 j=1 ej−1eT j only touches rows 0, . . . , d − 2. Add row d − 1 to row h and subtract
row d − 1 from every row i ∈{0, . . . , h − 1}\{d − 1}.
4. The resulting matrix has −eT 0 in row d − 1, eT j in row j − 1 for 1 ≤ j ≤ d − 1, −(t + 1)h eT h
in row h, and zeros everywhere else.
Permuting rows/columns and flipping signs yields diag(1d, (k − 1)(t + 1), 0h−d). Combining this
with (1) proves part (c) for all |δ|≤ k − 1.
Remark 2.2 (Parity contrast with Frontier F82). Compare Theorem 2.1 with the even-k
terminal pyramid of [6, Theorem 4.1], which has width 2k − 3 and SNF [t + 1, (k − 1)(t +
1), 0(k−2)−|δ|] (Figure 1). For odd k, the period shift (4) has rank 1 instead of rank 2, expanding
the terminal pyramid width by +2 (from 2k − 3 to 2k − 1) and collapsing the two nonzero
invariant factors into a single factor (k − 1)(t + 1) alongside k − 1 zeros at the apex.
4

−8 −6 −4 −2 0 2 4 6 8
Offset δ = n − (tLk + Lk − h + 1)
0
2
4
6
8
Nullity ν(D(Pk n)) = (k − 1) − |δ|
(a) Odd-k Terminal Nullity Pyramids (Thm. 2.1)
Odd k = 3 (width 2k − 1 = 5, apex h = 2)
Odd k = 5 (width 2k − 1 = 9, apex h = 4)
Odd k = 7 (width 2k − 1 = 13, apex h = 6)
Odd k = 9 (width 2k − 1 = 17, apex h = 8)
2 3 4 5 6 7 8 9 10 11
Power parameter k
0
5
10
15
20Terminal pyramid width
(b) Odd-k vs. Even-k Terminal Pyramid Widths
Odd k: width 2k − 1, apex SNF = [(k − 1)(t + 1), 0k − 1]
Even k (F82): width 2k − 3, apex [t + 1, (k − 1)(t + 1), 0k − 2]
Figure 1: Theorem 2.1: (a) Universal odd-k terminal nullity pyramids of width 2k − 1 and
apex nullity k − 1 across k ∈{3, 5, 7, 9}; (b) Parity contrast against the even-k width-(2k − 3)
terminal pyramids of Frontier F82 [6].
3 Unified Negacyclic Reduction and Even-k Composite-h Inte-
rior Sub-Pyramids (Resolution of F82 Open Problem 1)
We now develop a single, inversion-free orbit-telescoping machine valid for every k ≥ 2 (both
even and odd) and every q ≥ 0, which simultaneously resolves Open Problem 1 of Frontier F82
(Theorem 3.3) and establishes the complete odd-k 2-adic dichotomy (Theorem 4.1).
3.1 Unified Negacyclic Block-Triangular Form for All k ≥ 2
Define the h × h negacyclic shift matrix Sh (h = k − 1) by
Shej = ej+1 (0 ≤ j ≤ h − 2), Sheh−1 = −e0,
so that Sh h = −Ih. For every integer q ≥ 0, set
N (h) q :=
q∑
c=0
(−Sh)c ∈ Zh×h. (6)
Notice that for any h × h matrix A, row 0 of (−Sh)A equals row h − 1 of A, whereas row i of
(−Sh)A equals −(row i − 1 of A) for every 1 ≤ i ≤ h − 1. In particular, under left multiplication
by (−Sh), each non-wrap step i − 1 ↦→ i multiplies by −1 while each wrap step h − 1 ↦→ 0
multiplies by +1; thus after c′ ≥ 0 steps with w ≥ 0 wraps, the sign equals (−1)c′−w.
Lemma 3.1 (Unified Negacyclic Block-Triangular Form and Rank-d Perturbations). Let k ≥ 2
(even or odd), h := k − 1, q ≥ 0, and N0 := qk + 1. Let Op12 ∈ SLk(Z) denote the composition
of two row operations:
(1) add row h to row a for every a ∈{0, 1, . . . , h − 1};
(2) add (the updated) row h − 1 to row h.
Then:
(a) At δ = 0 (for all q ≥ 0),
A0 := Op12 M uni full (N0, k) =
(
N (h) q bq
0 −(q + 1)
)
, where 2bq = N (h) q 1h−(q+1)1h.
(7)
5

(b) Letting A±d := Op12 M uni full (N0 ± d, k), we have for all q ≥ 0 and 1 ≤ d ≤ h,
A+d = A0 −
d−1∑
w=0
eh−1−wvT N0+w − ehvT N0 , (8)
and for all q ≥ 1 and 1 ≤ d ≤ h (so N0 − d ≥ 2),
A−d = A0 + ehvT N0−1 +
d∑
w=2
ew−2vT N0−w. (9)
Proof. Observe how step (1) acts on us: if s ≡ 0 (mod k), step (1) transforms us = (1h, −1)T
into −eh; if s ≡ r (mod k) (1 ≤ r ≤ h), us = −eh−r is unchanged by step (1). Grouping∑qk
s=0 usvT s into blocks s = ck + r (0 ≤ c ≤ q for r = 0, and 0 ≤ c ≤ q − 1 for 1 ≤ r ≤ h):
• In row h after step (1), only s = ck (0 ≤ c ≤ q) contributes, yielding −∑q c=0 vT ck.
• In row a ∈{0, . . . , h − 1} after step (1), the initial diag(Ih, 0) contributes eT a (the c′ = 0
term), and s = ck + (h − a) (0 ≤ c ≤ q − 1) contributes −vT ck+h−a. Writing c′ := c + 1 ∈
{1, . . . , q} and ck+h−a = c′h+(c′ −1−a), let c′ −1−a = αh+β with α ∈ Z and 0 ≤ β < h.
Then ⌊(ck + h − a)/h⌋ = c′ + α and (ck + h − a) mod h = β, so the (a, j) entry of −vT ck+h−a
(0 ≤ j < h) is −(−1)c′+α1j=h−1−β . Setting j := h − 1 − β, we have j + c′ − a = (1 + α)h,
so moving forward c′ steps under (−Sh) from column j to row a performs w := 1 + α ≥ 0
wraps across 0 and therefore carries sign (−1)c′−w = (−1)c′−(1+α) = −(−1)c′+α. Summing
c′ = 0, . . . , q gives the top-left h × h block N (h) q = ∑q c′=0(−Sh)c′ .
• For a = h − 1, notice that ck + 1 = c(h + 1) + 1 = (c + 1)k − h for every 0 ≤ c ≤ q − 1.
Hence (ck + 1) mod h = (c + 1)k mod h while ⌊(ck + 1)/h⌋ = ⌊(c + 1)k/h⌋− 1 has opposite
parity to ⌊(c + 1)k/h⌋. By (2), this yields simultaneously
−vck+1,j = +v(c+1)k,j (0 ≤ j < h) and vck+1,h + v(c+1)k,h = 1
for every 0 ≤ c ≤ q − 1. Since eh−1,j = v0,j (0 ≤ j < h) and v0,h = 1, adding row
h − 1 (eT h−1 −∑q−1 c=0 vT ck+1) to row h (−∑q c=0 vT ck) in step (2) cancels all h left entries
term-by-term and sets the (h, h) entry to
(A0)h,h = −v0,h −
q−1∑
c=0
(
v(c+1)k,h + vck+1,h
)
= −1 − q = −(q + 1).
• For the last column bq in rows a ∈{0, . . . , h − 1}, every vector vs satisfies 2vs,h = 1 +
(−1)⌊s/h⌋ = 1 + ∑h−1 j=0 vs,j . Summing −vck+h−a,h over c = 0, . . . , q − 1 (noting that Ih
contributes +1 to the left row sum of row a and 0 to column h) gives
2(bq)a = −
q−1∑
c=0
(
1 +
h−1∑
j=0
vck+h−a,j
)
= −q +
(h−1∑
j=0
(N (h) q )a,j − 1 ) = (N (h) q 1h)a − (q + 1).
This proves (a).
For part (b), apply Op12 to the incremental rank-1 sums in (3):
• For +d (q ≥ 0, 1 ≤ d ≤ h): for each w ∈{0, . . . , d − 1}, N0 + w = qk + (w + 1) has
uN0+w = −eh−1−w. Step (1) fixes every −eh−1−w; step (2) adds row h − 1 (carrying −vT N0
from w = 0) to row h, giving (8).
• For −d (q ≥ 1, 1 ≤ d ≤ h): every index N0−w = qk+1−w ≥ k+1−h = 2 > 0. Subtracting
uN0−1vT N0−1 (N0−1 = qk ≡ 0 (mod k)) adds −(1h⊕(−1))vT N0−1, which step (1) transforms
to +ehvT N0−1 and step (2) leaves unchanged; for 2 ≤ w ≤ d, N0 − w = (q − 1)k + (k + 1 − w)
has uN0−w = −ew−2 (with 0 ≤ w − 2 ≤ h − 2 < h − 1), so subtracting it adds +ew−2vT N0−w,
unchanged by both steps (1) and (2). This gives (9).
6

3.2 Telescoping Along the g Orbits of Ih − (−Sh)q+1 and Exact Orbit-Weight
Identity
Let Lh ∈ SLh(Z) be the lower-bidiagonal row operation keeping row 0 fixed and setting rowi ←
rowi + rowi−1 for i = h − 1, h − 2, . . . , 1 (in descending order). Because row i of (−Sh)A equals
−(row i − 1 of A) for all 1 ≤ i ≤ h − 1, applying Lh to rows 0, . . . , h − 1 of A0 produces, in
every row i ∈{1, . . . , h − 1}, precisely row i of the telescoping product
(Ih + Sh)N (h) q = (Ih + Sh)
q∑
c=0
(−Sh)c = Ih − (−Sh)q+1. (10)
Explicitly, for each i ∈ {0, . . . , h − 1}, writing q + 1 = a0h + r0 (0 ≤ r0 < h), row i of
(−Sh)q+1 has its unique nonzero entry at column ji := (i − (q + 1)) mod h with wrap count
wi := (ji + (q + 1) − i)/h ∈{a0, a0 + 1} (wi = a0 if i ≥ r0, wi = a0 + 1 if i < r0) and sign
σi = (−1)(q+1)−wi ∈ {+1, −1}. (11)
Applying Lh to the coupling identity 2bq = N (h) q 1h −(q +1)1h yields, for every i ∈{1, . . . , h−1},
2(Lhbq)i = (1 − σi) − 2(q + 1), so (Lhbq)i = 1 − σi 2 − (q + 1).
Hence every row i ∈{1, . . . , h − 1} of diag(Lh, 1) A0 has the universal three-term form
rowi
(
diag(Lh, 1) A0
)
= eT i − σi eT (i−(q+1)) mod h + ( 1 − σi 2 − (q + 1) ) eT h . (12)
Now set g := gcd(q + 1, h), m := (q + 1)/g, and d0 := h/g. The map i ↦→ (i − (q + 1)) mod h
partitions {0, 1, . . . , h − 1} into g disjoint orbits C0, C1, . . . , Cg−1 of length d0, where Cr =
{r + jg : 0 ≤ j < d0}.
Lemma 3.2 (Universal Orbit-Closing Telescoping and Exact Weight Identity). Along any orbit
Cr = (v0, v1, . . . , vd0−1) with vt+1 = (vt − (q + 1)) mod h and orbit coordinates vt = r + jtg
(0 ≤ jt < d0), define partial sign products τ0 := 1 and τt := ∏t−1 s=0 σvs ∈{+1, −1}. Then:
(a) The closed-orbit sign product equals τd0 = (−1)mk, independent of r.
(b) The coupling-column entries telescope identically:
d0−1∑
t=0
τt · 1 − σvt
2 = 1 2
d0−1∑
t=0
(τt − τt+1) = 1 − (−1)mk 2 . (13)
(c) Whenever mk is even (that is, either k is even, or k is odd with v2(q + 1) > v2(h)), the
orbit length d0 = h/g is odd, and for every 0 ≤ t < d0,
σvt = (−1)jt+1−jt , whence τt = (−1)jt−j0 . (14)
In particular, whenever j0 is even (which holds both for v0 = r, where j0 = 0, and for
v0 = h − g + r, where j0 = d0 − 1 is even), the orbit-weight sum evaluates identically to
cr :=
d0−1∑
t=0
τt = (−1)j0
d0−1∑
j=0
(−1)j = 1. (15)
(d) Consequently, for every r ⁄= 0, eliminating v1, . . . , vd0−1 from row v0 via (12) replaces row
v0 by
(
1 − (−1)mk) eT v0 + ( 1 − (−1)mk 2 − cr(q + 1) ) eT h , (16)
which equals [0, . . . , 0 |−(q + 1)] identically whenever mk is even and j0 is even.
7

Proof. For (a), since d0(q + 1) = (h/g)(mg) = mh and Sh h = −Ih,
(
(−Sh)q+1)d0 = (−Sh)mh = (−1)mh(Sh h )m = (−1)m(h+1)Ih = (−1)mkIh,
whose (v0, v0) entry is ∏d0−1 s=0 σvs = τd0 . For (b), since τtσvt = τt+1, (13) telescopes directly to
τ0−τd0
2 = 1−(−1)mk 2 .
For (c), suppose mk is even. If k is even then h = k − 1 is odd, so d0 | h is odd. If k is odd
then m is even, which means v2(q + 1) > v2(h); hence v2(g) = min(v2(q + 1), v2(h)) = v2(h) and
v2(d0) = v2(h)−v2(g) = 0, so d0 is again odd! Dividing the step relation vt+1 −vt = wvt h−(q+1)
by g gives jt+1 − jt = wvt d0 − m ≡ wvt − m (mod 2) (since d0 is odd). Furthermore, q + 1 =
mg ≡ m (mod 2) in both cases (for even k, g | h is odd; for odd k with m even, both q + 1 and
m are even). Thus (q + 1) − wvt ≡ m − wvt ≡ jt+1 − jt (mod 2), so (11) gives σvt = (−1)jt+1−jt
and telescoping the product gives τt = (−1)jt−j0 . As t runs over {0, . . . , d0 − 1}, jt permutes
{0, . . . , d0 − 1}, so (15) follows immediately since d0 is odd and j0 is even. Finally, summing τt
times (12) over t = 0, . . . , d0 − 1 yields (16), proving (d).
3.3 Direct Inversion-Free Orbit Collapse and Unified Perturbation Sign Can-
cellation
Consider now the perturbed matrix diag(Lh, 1) A±d from Lemma 3.1(b) in the mk-even regime
(both even k ≥ 2 and odd k ≥ 3 with v2(q + 1) > v2(h)). Write q + 1 = a0h + r0 (0 ≤ r0 < h)
and set b0 := r0/g ∈{0, . . . , d0 − 1} (valid since g | r0), so m = a0d0 + b0. As formalized in
Section 5 (thm3), g | r0 ensures r0 + w < h for all 0 ≤ w < g (zero carry on the positive wing),
and either r0 ≥ g (zero borrow on the negative wing for 1 ≤ w ≤ g) or r0 = 0 (uniform single
borrow for all 1 ≤ w ≤ g). Thus across the entire window:
• On the positive wing (0 ≤ w < g), Q+ := ⌊(N0 + w)/h⌋ = q + a0 is constant, with sign
ϵ+ := (−1)q+a0 and coupling bit β+ := 1+ϵ+ 2 , and vN0+w = ϵ+eh−1−r0−w + β+eh.
• On the negative wing (q ≥ 1, 1 ≤ w ≤ g), Q− := ⌊(N0 − w)/h⌋ equals q + a0 (if r0 > 0)
or q + a0 − 1 (if r0 = 0), with sign ϵ− := (−1)Q− and coupling bit β− := 1+ϵ− 2 , and
vN0−w = ϵ−e(h−1−r0+w) mod h + β−eh.
Moreover, inspect which rows of diag(Lh, 1) A±d differ from diag(Lh, 1) A0:
• For δ = −d (0 ≤ d ≤ g, with q ≥ 1 when d ≥ 1), choosing orbit representatives R− :=
{0, 1, . . . , g −1} (each having j0 = 0, even), every single one of the h−g non-representative
rows v ∈{g, . . . , h − 1} is 100% unperturbed.
• For δ = +d (1 ≤ d ≤ g), choosing orbit representatives R+ := {0}∪{h − g + 1, . . . , h − 1}
(each having j0 = 0 or j0 = d0 − 1, both even), for every 1 ≤ d ≤ g − 1 every single one
of the h − g non-representative rows v ∈{1, . . . , h − g} is 100% unperturbed. (At d = g in
Theorem 4.1(a), g = h is diagonalized directly from A+h without Lh, while for g < h row
h − g simplifies literally to eT h−g − (q + 1)eT h , preserving unit diagonal and zero off-diagonal
entries.)
Hence eliminating the h − g non-representative columns from rows R± ∪{h} using the h − g
unit-diagonal non-representative rows reduces diag(Lh, 1) A±d over SLk(Z) to Ih−g ⊕ Sq(k, ±d)
for an explicit (g + 1) × (g + 1) matrix Sq(k, ±d) indexed 0, 1, . . . , g.
Unified Perturbation Sign and Literal Coupling Cancellation (Both Even k and
Odd k Singular): Since d0 is odd and m = a0d0 + b0 ≡ a0 + b0 (mod 2), while q + 1 ≡ m
(mod 2) (as proved in Lemma 3.2(c)), we have q + a0 ≡ b0 − 1 (mod 2) identically. Introduce
the linear functional Φ(row) := 2(col h) −∑ j<h(col j), which satisfies Φ(vT s ) = 2β± − ϵ± = 1
8

for every s ≥ 0 and Φ(row v) = −2(q + 1) for every unperturbed row v ∈ {1, . . . , h − 1}
in (12). Crucially, on both wings, the perturbed column v∗ coincides identically with the first
step v1 = (v0 − (q + 1)) mod h of the orbit chain starting from its representative v0:
• On the positive wing (δ = +d, 0 ≤ w ≤ d − 1), v0 = h − 1 − w (j0 = d0 − 1, even) and
v∗ = h−1−r0−w = (v0−(q+1)) mod h = v1, with j∗ = d0−1−b0. Eliminating eT v1 in favor
of eT v0 via rows v1, . . . , vd0−1 (empty if d0 = 1) multiplies by τd0 /τ1 = (−1)j0−j∗ = (−1)b0 ,
while −ϵ+ = −(−1)q+a0 = +(−1)b0 , yielding the exact unit coeﬀicient
(−ϵ+) (−1)j0−j∗ = (−1)b0 · (−1)b0 = +1.
Moreover, the total multiple of −(q + 1) contributed to column h by rows v1, . . . , vd0−1 is
proportional to ∑d0−1 t=1 (τt/τ1) = (−1)j1 (∑d0−1 j=0 (−1)j − (−1)j0 ) = (−1)j1 (1 − 1) = 0 identi-
cally! Hence Φ is strictly preserved during elimination: writing the reduced perturbation
as eT v0 + γ+eT h , we have 2γ+ − 1 = Φ(−vT N0+w) = −1, forcing γ+ = 0 literally.
• On the negative wing (δ = −d, 1 ≤ w ≤ d), v0 = w − 1 ∈R− (j0 = 0, even) and
v∗ = (h − 1 − r0 + w) mod h = (v0 − (q + 1)) mod h = v1. If r0 > 0, then j∗ = d0 − b0,
giving (−1)j∗−j0 = −(−1)b0 and +ϵ− = (−1)q+a0 = −(−1)b0 ; if r0 = 0 (b0 = 0), then
j∗ = d0 − 1 (even), giving +1 and +ϵ− = (−1)q+a0−1 = +1. In both cases,
(+ϵ−) (−1)j∗−j0 = +1,
and the same zero-weight sum ∑d0−1 t=1 (τt/τ1) = (−1)j1 (1 − 1) = 0 strictly preserves Φ:
writing the reduced perturbation as eT v0 + γ−eT h , we have 2γ− − 1 = Φ(+vT N0−w) = +1,
forcing γ− = +1 literally.
Theorem 3.3 (Universal Even-k Composite-h Interior Sub-Pyramids — Resolution of F82
Open Problem 1). Let k ≥ 2 be even, h := k − 1 (odd), q ≥ 0, g := gcd(q + 1, h) (odd), and
m := (q + 1)/g. Then for every integer δ with |δ|≤ g − 1 (a symmetric window of width 2g − 1)
and n = qk + 2 + δ:
SNF̸=1
(
D(P k n ) ) = [ q + 1 g , q + 1, 0(g−1)−|δ| ] (omitting any factor equal to 1).
Proof. At q = 0, g = gcd(1, h) = 1, so |δ|≤ 0 forces δ = 0 and n = 2, where D(P k 2 ) = ( 0 1 1 0 )
has SNF̸=1 = ∅, matching the formula (both (q + 1)/g = 1 and q + 1 = 1 are omitted). Assume
henceforth q ≥ 1 (or δ = 0, q ≥ 0).
Since k is even, mk is always even, so Lemma 3.2(c)–(d) gives 1 − (−1)mk = 0, cr = 1, and
every complete orbit row r ∈{1, . . . , g − 1} at δ = 0 equals [0, . . . , 0 |−(q + 1)]. For odd h,
the alternating sign matrix Dalt = diag(1, −1, 1, . . . , 1) conjugates (−Sh) to the ordinary cyclic
shift Ch (Ch h = +Ih), so DaltN (h) q Dalt = ∑q c=0 Cc h; along each orbit Cr, the m terms hitting Cr
add constructively with sign (−1)r after Dalt, so row 0 of Sq(k, 0) equals [m, −m, m, . . . , m | c0]
on columns 0, . . . , g − 1, g. To verify m | c0 for both even and odd m, apply the linear functional
Φ(row) := 2(col h) −∑ j<h(col j): before elimination, Φ(row 0) = 2(bq)0 − (N (h) q 1h)0 = −(q + 1)
by (7), while every eliminated row v ∈{1, . . . , h − 1} has Φ(row v) = −2(q + 1) by (12). Writing
T ∈ Z for the sum of all elimination multipliers subtracted from row 0 and noting that the left
entries [m, −m, . . . , m] of row 0 (g odd) sum to +m, linearity of Φ yields
2c0 − m = −(q + 1) + 2(q + 1) T = m g(2T − 1) =⇒ 2c0 = m
(
1 + g(2T − 1)
)
.
Because g and 2T −1 are both odd, 1+g(2T −1) is always even, whence c0 = m· 1+g(2T −1) 2 ∈ mZ.
We now evaluate Sq(k, δ) on both wings (using the unified sign cancellation above):
Case 1: Positive wing δ = +d (0 ≤ d ≤ g − 1). Since d ≤ g − 1, orbit C0 and row 0 are
completely unperturbed. Each perturbed row h − 1 − w (0 ≤ w ≤ d − 1) adds −vT N0+w to rows
h − 1 − w and h − w under Lh (with w = 0 also adding −vT N0 to row h). By the unified sign
cancellation, Sq(k, +d) has:
9

• Row 0: [m, −m, m, . . . , m | c0] with m | c0.
• Rows 1, . . . , g: last column equal literally to −(q + 1) (by Lemma 3.2(d), cr = 1, and
the literal coupling cancellation γ+ = 0 proved above); in the left g columns, columns
0, . . . , g − d − 1 are zero, while each active column j ∈{g − d, . . . , g − 1} equals ej + ej+1.
Because d ≤ g − 1, column 0 has pure entry +m in row 0 and zeros in rows 1, . . . , g. Perform
the d row operations rowj+1 ← rowj+1 − rowj for j = g − d, . . . , g − 1 (in ascending order):
this transforms active columns g − d, . . . , g − 1 into pure unit pivots eg−d, . . . , eg−1 in rows
g − d, . . . , g − 1 (whose column-g entries remain multiples of q + 1). Use those d unit pivots to
clear columns g−d, . . . , g−1 from row 0; this shifts c0 only by multiples of q+1 = mg, preserving
m | c′ 0. In row g, since every column-g entry in rows g − d, . . . , g equals −(q + 1) identically
(exact coupling cancellation, verified directly by tracking Φ), the alternating difference of d + 1
copies of −(q + 1) leaves −(q + 1) in (g, g) if d is even, and 0 if d is odd; in the latter case, since
g is odd and d ≤ g − 1 is odd, we have d ≤ g − 2, so row 1 ([0, . . . , 0 |−(q + 1)], by c1 = 1)
was never touched! In both parities of d, after eliminating the d unit pivots, the remaining
(g + 1 − d) × (g + 1 − d) block has row 0 equal to [m, −m, ··· | c′ 0] (m | c′ 0), at least one
pure row [0, . . . , 0 |−(q + 1)], and all other rows zero. Since m | (q + 1), its non-unit SNF is
[m, q + 1, 0(g−1)−d].
Case 2: Negative wing δ = −d (1 ≤ d ≤ g − 1, requiring g ≥ 3 and hence q ≥ 2).
With R− = {0, 1, . . . , g − 1}, all non-representative rows {g, . . . , h − 1} are unperturbed. By
Lemma 3.2(c)–(d) (cr = 1) and the unified negative-wing sign cancellation, Sq(k, −d) has:
• Row g: eT 0 + (1 − (q + 1))eT g .
• Rows 1, . . . , d − 1: row r equals eT r + 1r+1≤d−1eT r+1 + (row sum − (q + 1))eT g (an upper-
bidiagonal unit block on rows/columns 1 . . . d − 1).
• Rows d, . . . , g − 1: [0, . . . , 0 |−(q + 1)] (nonempty since d ≤ g − 1, so row g − 1 always
survives!).
• Row 0: [m, −m, . . . , m] + 1d≥2 eT 1 in columns 0 . . . g − 1, with (0, g) entry equal to c0 + 1d≥2
(m | c0).
Subtract columns 0, 1, . . . , d − 1 from column g: this clears every +1 perturbation from column
g, restoring column g of rows 1, . . . , g to pure −(q + 1) while changing row 0’s column-g entry
only by multiples of m (preserving m | c′ 0). Now use row g (eT 0 − (q + 1)eT g ) to clear column 0 of
row 0, and use the upper-triangular unit block on rows 1, . . . , d − 1 to clear columns 1, . . . , d − 1
of row 0. Every shift of (0, g) is a multiple of q + 1 = mg, so m still divides (0, g), while
column g − 1 (pure +m in row 0, zeros elsewhere) and row g − 1 (pure −(q + 1) in column g)
remain untouched because d ≤ g − 1. Thus Sq(k, −d) reduces to diag(1d, m, −(q + 1), 0(g−1)−d).
Applying (1) completes the proof.
4 Complete Odd-k 2-Adic Negacyclic Dichotomy and Width-
(2g + 1) Interior Sub-Pyramids
When k ≥ 3 is odd, h = k − 1 is even, so Dalt(−Sh)D−1 alt = +Sh still satisfies Sh h = −Ih:
the block N (h) q is genuinely negacyclic rather than circulant. By Lemma 3.2(a)–(b), the orbit-
closing factor 1 − (−1)mk now depends strictly on the parity of m = (q + 1)/g (g = gcd(q + 1, h)).
Writing v2(x) for the 2-adic valuation of a positive integer x, we have
m = q + 1 gcd(q + 1, h) is even ⇐⇒ v2(q + 1) > v2(h), m is odd ⇐⇒ v2(q + 1) ≤ v2(h).
10

20 30 40 50 60 70 80 90
Order n of D(P10 n ) (h = 9 = 32)
0
2
4
6
8
Nullity ν(D(P10 n ))
q = 2
g = 3
q = 5
g = 3
q = 8
g = 9
(a) Composite-h Sub-Pyramids for k = 10 (h = 9, Thm. 3.3)
Interior g = 3 (width 2g − 1 = 5)
Terminal g = 9 (width 2k − 3 = 17)
50 75 100 125 150 175 200 225
Order n of D(P16 n ) (h = 15 = 3 × 5)
0
2
4
6
8
10
12
14
Nullity ν(D(P16 n ))
(b) Three-Scale Sub-Pyramids for k = 16 (h = 15, Thm. 3.3)
g = 3 (width 5)
g = 5 (width 9)
g = 15 (width 29)
Figure 2: Theorem 3.3 (Resolution of F82 Open Problem 1): Exact symmetric interior SNF
sub-pyramids of width 2g − 1 (g = gcd(q + 1, k − 1)) for composite odd h = k − 1: (a) k = 10
(h = 9 = 32) showing interior g = 3 width-5 sub-pyramids alongside the terminal g = 9 width-17
pyramid; (b) k = 16 (h = 15 = 3 × 5) displaying three distinct pyramid scales g ∈{3, 5, 15}.
Notice also that since h ≥ 2 is even, v2(h) ≥ 1; hence in the singular regime v2(q + 1) > v2(h)
we automatically have v2(q + 1) ≥ 2, so 4 | (q + 1), q ≥ 3, and (q + 1)/2 ≥ 2 always.
Theorem 4.1 (Universal Odd-k 2-Adic Negacyclic Dichotomy and Width-(2g + 1) Sub-Pyra-
mids). Let k ≥ 3 be odd, h := k − 1 (even), q ≥ 0, and g := gcd(q + 1, h). Then:
(a) Singular 2-Adic Regime (v2(q + 1) > v2(h)): Here 4 | (q + 1), g is even, (q + 1)/2 ≥ 2,
and for every integer δ with |δ|≤ g (a symmetric window of width 2g+1) and n = qk+2+δ,
SNF̸=1
(
D(P k n ) ) = [ q + 1 2 , 0g−|δ| ] .
(b) Nonsingular 2-Elementary Torsion Regime (v2(q + 1) ≤ v2(h)): At n = qk + 2
(δ = 0), the distance matrix D(P k qk+2) is nonsingular with exact Smith Normal Form
SNF̸=1
(
D(P k qk+2) ) =



[
2, . . . , 2| {z }
g−2
, 2(q + 1)
]
, g ≥ 2,
[q + 1], g = 1 (empty if q = 0).
Proof. We first establish the exact row-0 collapse on orbit C0 for all odd k ≥ 3 and q ≥ 0 (both
regimes simultaneously). In row 0 of N (h) q = ∑q c=0(−Sh)c, the terms whose nonzero column lies
in C0 are precisely c = lg for l ∈{0, 1, . . . , m − 1} (since q + 1 = mg). Because gcd(m, d0) = 1,
for each l ∈{0, . . . , m − 1} there exist unique integers tl ∈{0, . . . , d0 − 1} and ul ∈ Z satisfying
tlm − uld0 = l, equivalently lg = tl(q + 1) − ulh.
Since h is even, (−Sh)h = (−1)hSh h = −Ih, so
eT 0 (−Sh)lg = (−1)ul eT 0 (−Sh)tl(q+1) = (−1)ul τtl eT vtl .
When we eliminate the non-representative columns v1, . . . , vd0−1 of C0 from row 0 using (12),
each eT vtl with tl > 0 projects to (τd0 /τtl )eT 0 , cancelling τtl identically and contributing αl :=
(−1)ul τd0 to (Sq(k, 0))0,0; when tl = 0 (d0 | l), no elimination occurs and the contribution is
αl := (−1)ul . Recall τd0 = (−1)mk = (−1)m (as k is odd):
11

• If m is odd (τd0 = −1): When d0 = 1 (g = h, q + 1 = mh), we have tl = 0 and ul = −l
for all 0 ≤ l < m, so αl = (−1)−l = (−1)l and (Sq(k, 0))0,0 = ∑m−1 l=0 (−1)l = 1. Assume
now d0 ≥ 2. Clearly α0 = +1. For every 1 ≤ l ≤ m − 1, pair l with m − l, noting
(tl + tm−l)m ≡ m (mod d0) forces tl + tm−l ≡ 1 (mod d0) (so at most one of tl, tm−l
can equal 0 since d0 ≥ 2): if tl > 0 and tm−l > 0, then tl + tm−l = d0 + 1, giving
ul + um−l = m (odd), so αl + αm−l = (−1)ul (−1) + (−1)um−l (−1) = 0; if tm−l = 0
(so tl = 1), then ul + um−l = (m − l)/d0 − (m − l)/d0 = 0, giving ul = −um−l and
αl + αm−l = (−1)ul (−1) + (−1)−ul = 0 (and symmetrically if tl = 0). Hence all terms
1 ≤ l ≤ m − 1 cancel in pairs, yielding (Sq(k, 0))0,0 = ∑m−1 l=0 αl = 1.
• If m is even (τd0 = +1 and d0 is odd): From tlm − uld0 = l modulo 2 we get ul ≡ l
(mod 2), so αl = (−1)l for every 0 ≤ l ≤ m − 1, whence (Sq(k, 0))0,0 = ∑m−1 l=0 (−1)l = 0.
On any orbit Cr (1 ≤ r ≤ g − 1), the terms of N (h) q hitting Cr are precisely c = lg + (g − r)
(0 ≤ l < m); since eT 0 (−Sh)g−r = (−1)g−r−1eT h−g+r with h − g + r = (d0 − 1)g + r ∈ Cr and
lg = tl(q + 1) − ulh, each term eT 0 (−Sh)lg+(g−r) = (−1)ul eT 0 (−Sh)g−r(−Sh)tl(q+1) projects
under (12) onto (−1)ul · (−1)g−r−1eT r (because τd0 = +1 and the intermediate orbit sign
factors cancel identically, leaving the fixed sign (−1)g−r−1 independent of l). Since ul ≡ l
(mod 2), summing over 0 ≤ l < m gives (Sq(k, 0))0,r = (−1)g−r−1 ∑m−1 l=0 (−1)l = 0.
Proof of (b) (v2(q + 1) ≤ v2(h), i.e. m odd): At δ = 0, first subtract row h ([0, . . . , 0 |
−(q + 1)]) from every row i ∈{1, . . . , h − 1} so (12) becomes eT i − σieT (i−(q+1)) mod h + 1−σi 2 eT h .
By Lemma 3.2(a)–(b), since mk is odd, 1 − (−1)mk = 2 and 1−(−1)mk 2 = 1, so telescoping each
orbit Cr (r = 1, . . . , g − 1) yields 2eT r + eT h . Combined with (Sq(k, 0))0,0 = 1 just proved, the
reduced (g + 1) × (g + 1) matrix on {0, 1, . . . , g − 1, h} is
Sq(k, 0) =


1 s1 ··· sg−1 b∗
0 2 0 1
... . . . ...
0 0 2 1
0 0 ··· 0 −(q + 1)

 .
The unique +1 in column 0 eliminates row 0 and column 0 immediately, leaving the g ×g matrix( 2Ig−1 1g−1
0 −(q+1)
)
(indexed 1, . . . , g). If g = 1, this is [−(q + 1)], giving SNF̸=1 = [q + 1] (empty if
q = 0). If g ≥ 2:
1. Subtract row 1 from rows 2, . . . , g −1: this clears column g of rows 2, . . . , g −1 to 0, leaving
−2 in column 1 and +2 on the diagonal of rows 2, . . . , g − 1.
2. Add ∑g−1 r=2(col r) to column 1: this cancels all −2 entries in column 1 of rows 2, . . . , g − 1
while keeping (1, 1) = 2 and (g, 1) = 0 unchanged!
3. Add (q + 1) × row 1 to row g (clearing (g, g) and placing 2(q + 1) at (g, 1)), and subtract
2 × col g from column 1 (clearing (1, 1)).
Permuting columns 1 and g yields diag(1, 2g−2, 2(q + 1)), proving (b).
Proof of (a) (v2(q + 1) > v2(h), i.e. m even): Here 4 | (q + 1), q ≥ 3, g is even, and d0 is odd.
By Lemma 3.2(c)–(d) (cr = 1) and the row-0 vanishing (Sq(k, 0))0,r = 0 (0 ≤ r < g) proved
above, at δ = 0 every row r ∈{1, . . . , g} of Sq(k, 0) equals [0, . . . , 0 |−(q + 1)], while row 0
equals [0, . . . , 0 | (Sq(k, 0))0,g].
Proof of the literal equality (Sq(k, 0))0,g = −(q + 1)/2: Apply the linear functional Φ(row) =
2(col h) −∑ j<h(col j) to row 0 of Sq(k, 0). Since all g left entries of row 0 are 0, linearity of Φ
12

gives
2(Sq(k, 0))0,g = −(q + 1) + 2(q + 1) T, T :=
g−1∑
r=0
Tr,
where Tr := ∑d0−1 t=1 µr,t is the sum of the elimination multipliers subtracted from row 0 along
orbit Cr (working in R− = {0, . . . , g − 1}). We prove T = 0 identically! Because (−Sh)h = −Ih,
consecutive h-blocks of N (h) q = ∑q c=0(−Sh)c cancel in pairs: writing q + 1 = a0h + r0 (r0 = b0g),
if r0 = 0 then a0 = m is even, so N (h) q = 0, every µr,t = 0, and T = 0 trivially. If r0 > 0, then
N (h) q equals ∑r0−1 c=0 (−Sh)c (if a0 is even) or ∑h−1 c=r0 (−Sh)c (if a0 is odd). In row 0, (−Sh)0 0,· = eT 0
and (−Sh)c 0,· = (−1)c−1eT h−c = −(−1)h−ceT h−c for 1 ≤ c ≤ h − 1 (since h is even). Restricting
row 0 to each orbit Cr = {r + jg : 0 ≤ j < d0} (noting g is even, so (−1)r+jg = (−1)r is
independent of j!):
• For every r ∈{1, . . . , g − 1}, the restricted vector on j ∈{0, . . . , d0 − 1} equals (−1)rw(1)
where w(1) is independent of r (specifically, w(1) j = −1j≥d0−b0 if a0 is even, and w(1) j =
−1j<d0−b0 if a0 is odd). Since σvt = (−1)jt+1−jt is also independent of r, we obtain
Tr = (−1)rK for a single integer K across all 1 ≤ r ≤ g − 1.
• For r = 0, on the non-representative positions j ∈{1, . . . , d0 − 1}, the restricted vector
of row 0 differs from +w(1) solely at the single coordinate j = d0 − b0 (by +1 if a0 is
even, −1 if a0 is odd), because c = 0 lies at j = 0 rather than at j = d0 − b0 (where
v = h − r0). Crucially, (0 − (q + 1)) mod h = h − r0 = (d0 − b0)g is precisely the first
non-representative vertex v1 (t = 1) of C0! Adding a unit impulse ±1 at t = 1 propagates
along t = 1, . . . , d0 − 1 with multipliers ∆µt = ±τt/τ1 = ±(−1)jt−j1 , whose sum vanishes
identically:
d0−1∑
t=1
(−1)jt−j1 = (−1)j1
(d0−1∑
j=0
(−1)j − (−1)j0
)
= (−1)j1 (1 − 1) = 0
(since d0 is odd and j0 = 0). Hence T0 = +K = (−1)0K as well!
Since g is even, T = ∑g−1 r=0(−1)rK = 0, proving (Sq(k, 0))0,g = −(q + 1)/2 literally! (On R+, C0
still uses representative v0 = 0, and Tr for r ≥ 1 only flips sign by (−1)j0 = +1 since j0 = d0 − 1
is even, so T = 0 and (Sq(k, 0))0,g = −(q + 1)/2 holds on R+ as well.)
We now complete the perturbation analysis for |δ|≤ g:
• Positive wing δ = +d (1 ≤ d ≤ g): For 1 ≤ d ≤ g − 1, all non-representative rows
are unperturbed, and by Lemma 3.2(c)–(d) (cr = 1) and the unified sign cancellation of
Section 3.3, Sq(k, +d) has left g columns equal to ej + ej+1 for j ∈{g − d, . . . , g − 1}
(zeros elsewhere) and column g equal to [−(q + 1)/2, −(q + 1), . . . , −(q + 1)]T . Performing
rowj+1 ← rowj+1 − rowj (j = g − d, . . . , g − 1) produces d unit pivots while leaving
row 0 untouched as [0, . . . , 0 |−(q + 1)/2] and row g as [0, . . . , 0 | 0] (if d is odd) or
[0, . . . , 0 |−(q + 1)] (if d is even). When d = g − 1 (odd, since g is even), the remaining
two rows are simply row 0 ([0, . . . , 0 |−(q + 1)/2]) and row g ([0, . . . , 0 | 0]), directly giving
SNF̸=1 = [(q + 1)/2, 0]; when d ≤ g − 2, rows 1, . . . , g − d − 1 are [0, . . . , 0 |−(q + 1)],
which are cleared to 0 by subtracting 2 × row 0, giving SNF̸=1 = [(q + 1)/2, 0g−d].
At the endpoint δ = +g, we separate g = h (d0 = 1) and g < h (d0 ≥ 3):
(i) Subcase g = h (d0 = 1, r0 = 0, q + 1 = mh with m even): Here N (h) q = 0 identically
(since (−Sh)h = −Ih and m is even), so 2bq = −(q + 1)1h and A0 = ( 0 − q+1 2 1h 0 −(q+1) ) .
13

Since r0 = 0, Q+ = q + m is odd (as q is odd and m is even), giving ϵ+ = −1, β+ = 0,
and vN0+w = −eh−1−w for all 0 ≤ w < h. By (8) (without applying Lh),
A+h =
(
Ih − q+1 2 1h
eT h−1 −(q + 1)
)
.
Subtracting row h − 1 from row h replaces row h by [0, . . . , 0 |−(q + 1)/2], yielding
diag(Ih, −(q + 1)/2) after clearing the upper-right column, so SNF̸=1(A+h) = [(q +
1)/2].
(ii) Subcase g < h (d0 ≥ 3 odd, r0 = b0g > 0, with b0 ≡ a0 (mod 2) since m = a0d0 + b0
is even): Comparing diag(Lh, 1) A+g with diag(Lh, 1) A+(g−1), the sole new term
is the w = g − 1 perturbation −eh−gvT N0+g−1, which under Lh adds −vT N0+g−1 =
−ϵ+eT h−g−r0 − 1+ϵ+ 2 eT h to both row h − g (a non-representative row in C0, since
0 < h − g < h) and row h − g + 1 (representative r = 1 in R+). Because r0 ≤ h − g,
row h − g has wrap count wh−g = a0, hence σh−g = (−1)(q+1)−a0 = (−1)a0 while
−ϵ+ = −(−1)q+a0 = +(−1)a0 ; thus −σh−g + (−ϵ+) = 0 and 1−σh−g 2 − 1+ϵ+ 2 = 0,
leaving row h − g equal literally to eT h−g − (q + 1)eT h (differing from its unperturbed
version (12) by −vT N0+g−1).
Let t∗ ∈{1, . . . , d0 − 1} be the unique position of vt∗ = h − g (jt∗ = d0 − 1, even) in
orbit C0, so vt∗+1 = h−g−r0. We claim that right when elimination along C0 reaches
t = t∗ (having used only unperturbed rows v1, . . . , vt∗−1), the accumulated multiplier
in row 0 at column vt∗ equals µ0,t∗ = −1 identically! Indeed, by (14) and jt∗ =
d0 − 1 (even), µ0,t∗ = ∑t∗ t=1 ρjt (−1)jt , where ρj := (N (h) q )0,jg for 1 ≤ j < d0 equals
−1j>d0−b0 if b0 is even (a0 even) and −1j≤d0−b0 if b0 is odd (a0 odd). Now consider
the telescoping sum ∑t∗ t=1 ( (−1)jt − (−1)jt−1 ) = (−1)jt∗ − (−1)j0 = (+1) − (+1) = 0
(since both jt∗ = d0 − 1 and j0 = 0 are even), using jt = (jt−1 − b0) mod d0:
– If b0 is even: t = 1 gives j1 = d0−b0 (odd, ρj1 = 0), contributing (−1)j1 −(−1)j0 =
−2; for 2 ≤ t ≤ t∗, jt > d0 − b0 (ρjt = −1) implies jt = jt−1 + (d0 − b0) has
opposite parity to jt−1, contributing 2(−1)jt = −2ρjt (−1)jt , whereas jt < d0 − b0
(ρjt = 0) implies jt = jt−1 −b0 has the same parity as jt−1, contributing 0. Hence
0 = −2 − 2 ∑t∗ t=1 ρjt (−1)jt , giving µ0,t∗ = −1.
– If b0 is odd: t = 1 gives j1 = d0 − b0 (even, ρj1 = −1), contributing (−1)j1 −
(−1)j0 = 0 and ρj1 (−1)j1 = −1; for 2 ≤ t ≤ t∗, jt < d0 − b0 (ρjt = −1) implies
jt = jt−1 − b0 has opposite parity to jt−1, contributing 2(−1)jt = −2ρjt (−1)jt ,
whereas jt > d0 − b0 (ρjt = 0) implies jt = jt−1 + (d0 − b0) has the same parity as
jt−1, contributing 0. Hence 0 = −2 ∑t∗ t=2 ρjt (−1)jt , giving µ0,t∗ = ρj1 (−1)j1 +0 =
−1.
Because µ0,t∗ = −1 and perturbed row h − g differs from unperturbed row h − g by
−vT N0+g−1, subtracting µ0,t∗ = −1 times perturbed row h − g from row 0 changes
row 0 (relative to δ = +(g − 1)) by −(−1)(−vT N0+g−1) = −vT N0+g−1—the exact
same vector −vT N0+g−1 that Lh added to row h − g + 1! Since all remaining non-
representative rows vt∗+1, . . . , vd0−1 of C0 (empty if t∗ = d0 − 1, where vt∗+1 = 0 and
b0 = d0 − 1 is even) are 100% unperturbed, eliminating them applies the exact same
linear map to −vT N0+g−1 in both row 0 and row h − g + 1: column vt∗+1 projects to
(−ϵ+)(τd0 /τt∗+1)eT 0 = (−ϵ+)(−1)jt∗ −jt∗+1 eT 0 = (−1)b0 (−1)b0 eT 0 = +eT 0 in both rows
(directly +eT 0 with c∗ = 0 when vt∗+1 = 0), while column g shifts by the exact same
integer c∗ ∈ (q + 1)Z in both rows (as Φ(−vT N0+g−1) = −1 = Φ(+eT 0 ) forces 2c∗ ≡ 0
(mod 2(q + 1))). Thus Sq(k, +g) − Sq(k, +(g − 1)) = (e0 + e1)(eT 0 + c∗eT g ), whence
Sq(k, +g)1,g − Sq(k, +g)0,g = Sq(k, +(g − 1))1,g − Sq(k, +(g − 1))0,g = −(q + 1) −
14

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
Quotient step q + 1
k = 3 (v2 = 1)
k = 5 (v2 = 2)
k = 7 (v2 = 1)
k = 9 (v2 = 3)
k = 11 (v2 = 1)
k = 13 (v2 = 2)
k = 15 (v2 = 1)
1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2
1 2 1 4 1 2 1 4 1 2 1 4 1 2 1 4
1 2 3 2 1 6 1 2 3 2 1 6 1 2 3 2
1 2 1 4 1 2 1 8 1 2 1 4 1 2 1 8
1 2 1 2 5 2 1 2 1 10 1 2 1 2 5 2
1 2 3 4 1 6 1 4 3 2 1 12 1 2 3 4
1 2 1 2 1 2 7 2 1 2 1 2 1 14 1 2
(a) Odd-k 2-Adic Dichotomy Grid (cell = g = gcd(q + 1, h))
Singular (v2(q + 1) > v2(h)): width 2g + 1
Nonsing. g ≥ 2: [2g − 2, 2(q + 1)]
Nonsing. g = 1: [q + 1]
−8 −6 −4 −2 0 2 4 6 8
Offset δ = n − (qk + 2)
0
2
4
6
8
Nullity ν(D(Pk qk + 2 + δ)) = g − |δ|
(b) Singular 2-Adic Width-(2g + 1) Sub-Pyramids (Thm. 4.1(a))
k = 7, q + 1 = 4 (g = 2, width 5, SNF = [2, 02 − |δ|])
k = 13, q + 1 = 8 (g = 4, width 9, SNF = [4, 04 − |δ|])
k = 9, q + 1 = 16 (g = 8, width 17, SNF = [8, 08 − |δ|])
Figure 3: Theorem 4.1: (a) Complete odd-k 2-adic dichotomy grid across k ∈{3, 5, . . . , 15}
and q + 1 ∈{1, . . . , 16} (cell labels show g = gcd(q + 1, k − 1)), cleanly separating the singular
width-(2g + 1) regime (v2(q + 1) > v2(h), red) from the nonsingular 2-elementary torsion (g ≥ 2,
gold) and cyclic (g = 1, blue) regimes; (b) Exact singular width-(2g + 1) nullity sub-pyramids
across g ∈{2, 4, 8} (Theorem 4.1(a)).
(−(q + 1)/2) = −(q + 1)/2 identically, and Sq(k, +g)r,g = −(q + 1) for all 2 ≤ r ≤ g.
Performing rowj+1 ← rowj+1 − rowj for j = 0, 1, . . . , g − 1 yields g unit pivots in
rows 0, . . . , g − 1 and places into (g, g) the exact alternating sum
g∑
r=0
(−1)g−rSq(k, +g)r,g = − ( Sq(k, +g)1,g − Sq(k, +g)0,g ) + g∑
r=2
(−1)g−r(−(q + 1))
= + q + 1 2 − (q + 1) = − q + 1 2
(using that g is even, so g − 1 is odd). Hence SNF̸=1(Sq(k, +g)) = [(q + 1)/2].
• Negative wing δ = −d (1 ≤ d ≤ g, valid since q ≥ 3): With R− = {0, 1, . . . , g − 1},
all h − g non-representative rows are unperturbed. By cr = 1, literal (Sq(k, 0))0,g =
−(q + 1)/2, and the negative-wing sign cancellation, subtracting columns 0, . . . , d − 1 from
column g restores column g identically to [−(q + 1)/2, −(q + 1), . . . , −(q + 1)]T . Row g
is eT 0 − (q + 1)eT g (eliminating row g and column 0), while rows 0, 1, . . . , d − 1 carry the
d − 1 bidiagonal columns e0 + e1, . . . , ed−2 + ed−1 in columns 1, . . . , d − 1. Performing
rowj+1 ← rowj+1 − rowj for j = 0, . . . , d − 2 (empty if d = 1) yields d − 1 unit pivots
and preserves the constant value −(q + 1)/2 along the trailing row: starting from row 0
equal to −(q + 1)/2 and rows 1, . . . , d − 1 equal to −(q + 1), each step j ≥ 0 sets row
j + 1’s last entry to −(q + 1) − (−(q + 1)/2) = −(q + 1)/2. Thus for every 1 ≤ d ≤ g,
row d − 1 becomes [0, . . . , 0 |−(q + 1)/2], rows d, . . . , g − 1 remain [0, . . . , 0 |−(q + 1)]
(cleared by 2 × row (d − 1)), and there are d unit pivots (eT 0 in row g plus d − 1 in rows
0, . . . , d−2). Therefore SNF̸=1(Sq(k, −d)) = [(q +1)/2, 0g−d] for all 1 ≤ d ≤ g, completing
the proof!
Remark 4.2 (Terminal Odd-k Pyramid as the Maximal 2-Adic Sub-Pyramid). When q + 1 =
2h(t+1), we have qk+1 = (2h(t+1)−1)k+1 = (t+1)Lk −h = tLk +Lk −h, g = gcd(2h(t+1), h) =
h, v2(q + 1) = v2(h) + 1 + v2(t + 1) > v2(h), and (q + 1)/2 = h(t + 1) = (k − 1)(t + 1).
Thus Theorem 2.1(c) is precisely the maximal g = h specialization of Theorem 4.1(a) (width
2h + 1 = 2k − 1), while Theorem 2.1(a)–(b) provide the sharper direct diagonalization at the
terminal apex without orbit telescoping.
15

Table 1: Summary of standalone Lean 4.36.0 axiom audit and zero-float Python exact verifica-
tion (data/f83_exact_verification.json).
Component / Suite Theorem(s) Certified Exact Checks Status
Lean 4.36.0 thm1–thm3 Universal arithmetic core (Thms. 2.1, 3.3, 4.1) 3 universal [propext, Quot.sound]
Lean 4.36.0 thm4 Concrete finite arithmetic certificates 1 decide 0 axioms
Python Suite 1 Thm. 2.1: odd-k apex, literal diag, pyramid SNF 144 100% passed
Python Suite 2 Thm. 3.3 (F82 OP1): even-k (k ≥ 2) collapse & SNFs 570 100% passed
Python Suite 3 Thm. 4.1: unified N (h) q (k ≥ 2) & 2-adic dichotomy 362 100% passed
Python Suite 4 App. A congruence (84) & direct n × n D(P k n ) SNFs (48) 132 100% passed
Total Python Checks AST audit: floats=0, true_divs=0 1,208 ALL PASSED
5 Constructive Lean 4.36.0 Core and Zero-Float Exact Verifica-
tion
5.1 Strictly Constructive Lean 4.36.0 Formalization
The file src/lean/TwoAdicNegacyclicSubPyramidCore.lean compiles cleanly under standalone
Lean 4.36.0 (zero Mathlib) with -DwarningAsError=true and zero classical axioms (0 Classical.choice,
0 sorryAx, 0 Lean.ofReduceBool). Its four public theorems—and exact scope—are summa-
rized in Table 1:
• thm1_odd_terminal_apex_and_diagonal_arithmetic ([propext, Quot.sound]): proves the
universal odd-k apex and wing Euclidean-division and parity identities for all r, t ∈ N and
w < h (positive wing) and 1 ≤ w ≤ h (negative wing) underlying Theorem 2.1.
• thm2_orbit_sign_and_2adic_dichotomy ([propext, Quot.sound]): proves mg = q +1, dg =
h, mh = (q+1)d, universal even-k vanishing closingFactor(mk) = 0 and couplingResidue(mk) =
0, and the exact odd-k dichotomy closingFactor(mk) = 0 ⇐⇒ m ≡ 0 (mod 2) (with
2((m/2)g) = q + 1) versus closingFactor(mk) = 2 ⇐⇒ m ≡ 1 (mod 2) underlying
Lemma 3.2 and Theorems 3.3–4.1.
• thm3_subpyramid_window_and_carry_free_arithmetic ([propext, Quot.sound]): proves g |
r0, r0 +w < h for all 0 ≤ w < g, and constant floor-quotient identities on both the positive
wing (0 ≤ w < g) and negative wing (1 ≤ w ≤ g, split cleanly by r0 > 0 vs. r0 = 0)
underlying the carry-free perturbation analysis of Section 3.3.
• thm4_finite_exact_certificates (zero axioms, proved by decide): verifies concrete arith-
metic certificates for odd-k terminal apexes, odd-k 2-adic closing factors, and even-k
composite-h sub-pyramid parameters.
Honest scope statement: The Lean module formalizes these universal arithmetic, divisibility,
parity, and carry-free window theorems; the full GLk(Z) matrix reductions and Smith Normal
Form diagonalizations of Theorems 2.1, 3.3, and 4.1 and Appendix A are proved analytically in
this paper and independently certified across 1,208 exact integer matrix cases in Python below.
5.2 Zero-Float Exact Integer Verification Suite
The script src/python/verify_2adic_negacyclic_subpyramids.py self-audits its own abstract
syntax tree (float_literals = 0, true_divisions = 0) and verifies 1,208 exact integer as-
sertions recorded in data/f83_exact_verification.json (Table 1):
• Suite 1 (Theorem 2.1): 8 rank-1 apex identities, 48 literal positive-wing diagonal
identities, and 88 pyramid SNFs across odd k ∈{3, 5, 7, 9}, t ∈{0, 1}, |δ|≤ k − 1.
16

• Suite 2 (Theorem 3.3): 285 direct inversion-free orbit collapses Sq(k, δ) (including exact
cr = 1 and m | c0 assertions) and 285 sub-pyramid SNFs across even k ∈{2, 4, 6, 8, 10, 12, 16},
0 ≤ q ≤ 14, |δ|≤ g − 1.
• Suite 3 (Theorem 4.1): 144 unified negacyclic block-triangular identities across all
2 ≤ k ≤ 13 (both even and odd), 121 odd-k singular width-(2g + 1) sub-pyramid SNFs
across k ∈{3, 5, 7, 9, 11, 13} (including exact cr = 1 and literal (Sq(k, 0))0,g = −(q + 1)/2
checks), and 97 odd-k nonsingular 2-elementary torsion SNFs.
• Suite 4 (Appendix A congruence and full-matrix D(P k n ) ground truth): 84 direct
entrywise checks of −P (k) n D(P k n )(P (k) n )T = B(k) n−1 (2 ≤ k ≤ 7, 2 ≤ n ≤ 15) plus 48 direct
n × n integer SNF computations of D(P k n ) cross-checking k = 2, odd-k terminal pyramids
(k = 3, 5), even-k composite-h sub-pyramids (k = 10), and both odd-k 2-adic regimes
(k = 5, 7).
6 Conclusion and Open Problems
Together with Frontier F82 [6], Theorems 2.1, 3.3, and 4.1 establish the complete universal
architecture of terminal pyramids, composite-h interior sub-pyramids, and 2-adic negacyclic
torsion for all k-path distance matrices D(P k n ). Two natural next directions remain open:
1. Complete Closed-Form SNF of D(P 5 n ) and D(P 6 n ): Applying the rank-1 odd-k shift
(Theorem 2.1) to k = 5 (40 residues modulo L5 = 40) and the rank-2 even-k pencil of [6]
to k = 6 (30 residues modulo P6 = 30) to obtain complete finite-residue closed-form SNF
classifications beyond k = 4.
2. Off-Center Perturbations in the Nonsingular Odd-k 2-Torsion Regime: In The-
orem 4.1(b) (v2(q + 1) ≤ v2(h), g ≥ 2), determine the exact behavior of the 2-elementary
torsion rank rankF2 (D(P k qk+2+δ )) for 1 ≤|δ|≤ g − 1.
A Self-Contained Proof of the k × k Full-Matrix SNF Collapse
For completeness, we reproduce in condensed self-contained form the proof of (1) and (3) intro-
duced in Frontier F82 [6], ensuring that Theorems 2.1, 3.3, and 4.1 require no external unproved
lemmas.
Proposition A.1 (Self-Contained k × k Full-Matrix SNF Collapse [6]). For all integers k ≥ 2
and n ≥ 2 (N := n − 1, h := k − 1),
SNF̸=1
(
D(P k n ) ) = SNF̸=1 ( M uni full (N, k) ) ,
where M uni full (N, k) = diag(Ih, 0) + ∑N −1 s=0 usvT s as defined in (2)–(3).
Proof. Step 1 (Bordered Toeplitz Congruence). Define the N ×N banded Toeplitz matrix
(T (k) N )i,j := 2δi,j +10<|i−j|≤h, the bordered (N +1)×(N +1) matrix B(k) N := ( T (k) N −1N −1T N 0 ) , and the
upper-unitriangular matrix P (k) n ∈ SLn(Z) by (P (k) n )i,j := δi,j − 1i<N δj, min(i+k, N ) (0 ≤ i, j < n).
Set f (x) := ⌈|x|/k⌉ (x ∈ Z), which satisfies f (0) = 0, f (x) = 1 for 1 ≤|x|≤ k, and
f (x) − f (x − k) =



1, x ≥ k,
0, 0 < x < k,
−1, x ≤ 0.
17

Let E := P (k) n D(P k n )(P (k) n )T and α(i) := min(i + k, N ) (0 ≤ i < N ). For border entries,
EN,N = f (0) = 0 and for 0 ≤ i < N , Ei,N = EN,i = f (N − i) − f (N − α(i)) = 1 (whether
i < N − k or N − k ≤ i < N ). For interior entries 0 ≤ i ≤ j < N , Ei,j = f (j − i) − f (α(i) − j) −
f (α(j) − i) + f (α(j) − α(i)): (i) if i ≤ j < N − k, then Ei,j = [f (j − i) − f (j − i − k)] − [f (j − i +
k) − f (j − i)] = [f (j − i) − f (j − i − k)] − 1 = −(2δi,j + 10<j−i≤h); (ii) if i < N − k ≤ j < N , then
Ei,j = [f (j − i) − f (j − i − k)] − [f (N − i) − f (N − i − k)] = −1j−i≤h; (iii) if N − k ≤ i ≤ j < N ,
then Ei,j = (1 − δi,j ) − 1 − 1 + 0 = −1 − δi,j . Hence −P (k) n D(P k n )(P (k) n )T = B(k) N entry-by-entry,
so SNF̸=1(D(P k n )) = SNF̸=1(B(k) N ).
Step 2 (k × k Banded-Toeplitz Unimodular Collapse). Factor T (k) N = UN LN with
(UN )i,r := δr,i + δr,i+h and (LN )r,j := 10≤r−j≤h (0 ≤ i, j < N , 0 ≤ r < N + h). Partition
UN = [U1 U2] (U1 ∈ ZN ×N , U2 ∈ ZN ×h) and LN = (L1 L2 ) (L1 ∈ ZN ×N , L2 ∈ Zh×N ). Then U1 is
upper unitriangular with inverse (U −1 1 )c,i = (−1)(i−c)/h1i≥c, h|(i−c), and L1 is lower unitriangular
with inverse (L−1 1 )j,c = 1j≥c, k|(j−c) − 1j≥c+1, k|(j−c−1). Setting A := U −1 1 U2, B := L2L−1 1 ,
u := U −1 1 1N , and vT := 1T N L−1 1 gives
(U −1 1 0
0 1
)
B(k) N
(L−1 1 0
0 1
)
=
(IN + AB −u
−vT 0
)
.
Applying block-unitriangular eliminations to W :=
( IN −A −u
B Ih 0
−vT 0 0
)
(first clearing A, B from Ih,
then clearing A, B, u, vT from IN ) yields an SLN +h+1(Z) equivalence
(IN + AB −u
−vT 0
)
⊕ Ih ∼SL(Z) IN ⊕
(Ih + BA Bu
−vT A −vT u
)
.
Evaluating column c = N − 1 − s (0 ≤ s < N ): telescoping (L−1 1 )j,N −1−s over the support of
L2 and 1T N yields the column vector ( B·,N −1−s −(vT )N −1−s ) = us, while evaluating row N − 1 − s of [A u]
yields the row vector (AN −1−s,· uN −1−s) = vT s from (2). Summing over s = 0, . . . , N − 1 gives( Ih+BA Bu
−vT A −vT u
)
= diag(Ih, 0) + ∑N −1 s=0 usvT s = M uni full (N, k), completing the proof.
Acknowledgments and AI Disclosure
This work was produced in collaboration with Google Antigravity, an agentic AI research as-
sistant, which assisted with algebraic exploration, Lean 4.36.0 formalization, zero-float Python
verification, figure generation, and manuscript drafting. All mathematical statements, formal
proofs, and exact computational certificates were verified and are owned by the author.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Antonio Cantoni and Paul Butler. Eigenvalues and eigenvectors of symmetric centrosym-
metric matrices. Linear Algebra and its Applications, 13(3):275–288, 1976.
[4] Lluis Eriksson. Exact Toeplitz-skew congruence, half-dimensional Cauchy–Binet kernel
reduction, odd-k path-Laplacian core, and universal half-period sign laws for all k-path
distance matrices D(P k n ). AIRR.SCIENCE Record ARR-2026-6QFB9P2CKV8E8VCA (v1),
2026.
18

[5] Lluis Eriksson. Universal even-k quadratic distance determinant laws, exact secu-
lar factorization, and complete Schur-complement classifications for k-path graphs P k n .
AIRR.SCIENCE Record ARR-2026-16T6MY70D68G3A3S (v1), 2026.
[6] Lluis Eriksson. Universal full-matrix k × k Smith Normal Form collapse, exact even-k
terminal SNF pyramids, direct-sum GCD-circulant families, and complete closed-form SNF
of D(P 4 n ). AIRR.SCIENCE Record ARR-2026-31PJ1W2WBT8FSV8D (v1), 2026.
[7] Lluis Eriksson. Universal half-dimensional Smith Normal Form collapse, symmetric-sector
bordered Toeplitz congruence, and unified half-period linear–quadratic laws for all k-path
distance matrices D(P k n ). AIRR.SCIENCE Record ARR-2026-2SQKCMA3XW8KRBX4 (v1),
2026.
[8] Ronald L. Graham and László Lovász. Distance matrix polynomials of trees. Advances in
Mathematics, 29(1):60–88, 1978.
[9] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching.
Bell System Technical Journal, 50(8):2495–2519, 1971.
[10] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
19
