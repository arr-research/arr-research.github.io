# Complete Four-Operator Integral Smith Normal Forms of Windmill and Friendship Graphs W(t,m) = K_1 v (t K_m)

- **AIRR ID:** `ARR-2026-4H01PRNPJE89KT44` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-05

## Abstract

Let W(t,m) = K_1 v (t K_m) denote the windmill graph on N = 1 + tm vertices obtained by joining one universal hub vertex to t >= 2 vertex-disjoint cliques K_m (m >= 2), specializing at m=2 to the classical Erdos-Renyi-Sos friendship graph F_t = W(t,2). We establish complete, unconditional, all-parameter closed-form integral Smith Normal Forms (SNF) over Z simultaneously across all four graph operators—adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q), and shortest-path distance (D): SNF(A(W(t,m))) = (1^{tm-t+2}, (m-1)^{t-2}, tm(m-1)), SNF(L(W(t,m))) = (1^t, (m+1)^{t(m-1)}, 0), SNF(Q(W(t,m))) = (1^t, (m-1)^{t(m-2)+2}, ((m-1)(2m-1))^{t-2}, 2tm(m-1)(2m-1)), and SNF(D(W(t,m))) = (1^{tm-t+2}, (m+1)^{t-2}, tm(m+1)). Proved over Z by hub-deletion coprime (N-1)x(N-1) minors for primes l | m and clique-average localization for l nmid m, these formulas reveal an exact symmetry between A and D under (m-1) <-> (m+1) and a sharp torsion multiplicity flip t(m-1) <-> t-2 between L and D. Pure-integer Python verification passes 165/165 assertions (ast_floats=0, ast_divs=0), alongside 16 Lean 4.36.0 scalar arithmetic lemmas under -DwarningAsError=true.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Complete Four-Operator Integral Smith Normal Forms
of Windmill and Friendship Graphs W (t, m) = K1 ∨ (tKm)
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 4, 2026
AIRR Record ID: ARR-2026-4H01PRNPJE89KT44 | Version: v1 | Revision: R4
Abstract
Let W (t, m) = K1 ∨(tKm) denote the windmill graph on N = 1+tm vertices obtained by joining
one universal hub vertex to t ≥ 2 vertex-disjoint cliques Km (m ≥ 2), specializing at m = 2 to the
classical Erdős–Rényi–Sós friendship graph Ft = W (t, 2). We establish complete, unconditional,
all-parameter closed-form integral Smith Normal Forms (SNF) over Z simultaneously across all four
graph operators—adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q), and shortest-
path distance (D):
SNF
(
A(W (t, m))
)
=
(
1tm−t+2, (m − 1)t−2, tm(m − 1) ) ,
SNF
(
L(W (t, m))
)
=
(
1t, (m + 1)t(m−1), 0 ) ,
SNF
(
Q(W (t, m))
)
=
(
1t, (m − 1)t(m−2)+2, ( (m − 1)(2m − 1) )t−2 , 2tm(m − 1)(2m − 1) ) ,
SNF
(
D(W (t, m))
)
=
(
1tm−t+2, (m + 1)t−2, tm(m + 1) ) .
Proved over Z by hub-deletion coprime (N − 1) × (N − 1) minors for primes ℓ | m and clique-average
localization ZN (ℓ) = (⊕t i=1(1⊥ Ci )Z(ℓ) ) ⊕ Z(ℓ)-span{v0, 1C1 , . . . , 1Ct } for ℓ ∤ m, these formulas reveal
an exact symmetry between A and D under (m − 1) ↔ (m + 1) and a sharp torsion multiplicity
flip t(m − 1) ↔ t − 2 between critical groups L and distance matrices D. Pure-integer Python
verification passes 165/165 assertions (ast_floats = 0, ast_divs = 0), alongside 16 Lean 4.36.0
scalar arithmetic lemmas under -DwarningAsError=true.
1 Introduction and Main Results
Friendship graphs Ft = K1 ∨ (tK2) [3] and multi-clique windmill graphs W (t, m) = K1 ∨ (tKm) form a
fundamental family of diameter-2 non-regular graphs with closed-form integral spectral polynomials [1,
2]. While critical groups (SNF(L)) [5], signless Laplacian forms (SNF(Q)) [2], and distance invariants
(SNF(D)) [4] often split across prime divisors, Windmill symmetry decouples every prime divisor ℓ | m
from ℓ ∤ m simultaneously across (A, L, Q, D) [6].
Theorem 1.1 (All-(t, m) Integral SNF of Adjacency and Distance Matrices). For every t ≥ 2 and
m ≥ 2 (N = 1 + tm), both A(W (t, m)) and D(W (t, m)) are unconditionally nonsingular over Z with
exact integral Smith Normal Forms:
SNF
(
A(W (t, m))
)
=
(
1tm−t+2, (m − 1)t−2, tm(m − 1) ) ,
SNF
(
D(W (t, m))
)
=
(
1tm−t+2, (m + 1)t−2, tm(m + 1) ) .
In particular, for friendship graphs Ft = W (t, 2): SNF(A(Ft)) = (12t, 2t) and
SNF(D(Ft)) = (1t+2, 3t−2, 6t).
1
AIRR.SCIENCE  ·  ARR-2026-4H01PRNPJE89KT44 v1  [Mathematics]  4 Dec 2026

Theorem 1.2 (All-(t, m) Integral SNF of Laplacian and Signless Laplacian Matrices). For every
t ≥ 2 and m ≥ 2 (N = 1 + tm), the combinatorial critical group and signless Laplacian SNF are
unconditionally given by:
SNF
(
L(W (t, m))
)
=
(
1t, (m + 1)t(m−1), 0 ) ,
SNF
(
Q(W (t, m))
)
=
(
1t, (m − 1)t(m−2)+2, ( (m − 1)(2m − 1) )t−2, 2tm(m − 1)(2m − 1) ) ,
so Ft = W (t, 2) satisfies SNF(L(Ft)) = (1t, 3t, 0) (spanning trees τ (Ft) = 3t) and SNF(Q(Ft)) =
(1t+2, 3t−2, 12t).
2 Unified Unimodular and Z(ℓ)-Local Proofs
Proof of Theorems 1.1 and 1.2. Let v0 be the hub and partition the tm leaves into cliques C1, . . . , Ct
of size m. For any prime ℓ, let M ∈ {A, L, Q, D} and denote by M0 the (tm) × (tm) principal minor
obtained by deleting hub row/col v0. Because M0 decouples across C1, . . . , Ct for (A, L, Q) and is
2Jtm − It ⊗ (Jm + Im) for D, direct evaluation on clique vectors 1⊥ Ci and clique sums 1Ci gives:
| det A0| = (m − 1)t, | det L0| = (m + 1)t(m−1) · 1t, | det Q0| = (m − 1)t(m−1)(2m − 1)t,
| det D0| = (m + 1)t−1( (2t − 1)m − 1 ) .
Meanwhile, over Q, decomposing QN = (⊕t i=1 1⊥ Ci )⊕Qt+1 (with basis v0, 1C1 , . . . , 1Ct , where M (1Ci ) =∑
j 1Cj (Mquot)ji in column convention) preserves invariant factors locally whenever ℓ ∤ m and yields
exact compressed (t + 1) × (t + 1) quotient operators acting on {v0, 1C1 , . . . , 1Ct } (using diameter 2,
i.e., D0,i = 1, DCi,Ci = Jm − Im, DCi,Cj = 2Jm for i ̸= j):
A|Q =
(
0 m1⊤ t
1t (m−1)It
)
, L|Q =
(
tm −m1⊤ t
−1t It
)
,
Q|Q =
(
tm m1⊤ t
1t (2m−1)It
)
, D|Q =
(
0 m1⊤ t
1t 2mJt−(m+1)It
)
.
On the orthogonal sum ⊕t i=1 1⊥ Ci (dimension t(m − 1)), (A, L, Q, D) act as −I, (m + 1)I, (m − 1)I,
and −I, respectively. Because ℓ ∤ m makes m ∈ Z× (ℓ), the direct sum ZN (ℓ) = (⊕t i=1(1⊥ Ci )Z(ℓ) ) ⊕
Z(ℓ)-span{v0, 1C1 , . . . , 1Ct } decouples over Z(ℓ) (each Zm (ℓ) = (1⊥ Ci )Z(ℓ) ⊕ Z(ℓ)1Ci modulo m ∈ Z× (ℓ)).
Thus:
• For ℓ | m: Notice m ≡ 0 (mod ℓ) forces (m − 1), (m + 1), (2m − 1), ((2t − 1)m − 1) ≡ ±1 ̸≡ 0
(mod ℓ), so the principal (tm) × (tm) minor det M0 is an ℓ-adic unit (ℓ ∤ det M0)! Thus
SNFZ(ℓ) (M ) has at least N − 1 units (1tm). Combining with full determinants (| det A| =
tm(m − 1)t−1, L rank tm, | det Q| = 2tm(m − 1)t(m−1)+1(2m − 1)t−1, | det D| = tm(m + 1)t−1)
forces (1N −1, (tm)ℓ) for A and D, (1N −1, 0) for L, and (1N −1, (2tm)ℓ) for Q.
• For ℓ ∤ m: Direct unimodular Z-elimination reduces each (t + 1) × (t + 1) quotient matrix M |Q
cleanly without inverting t:
1. For A|Q: subtracting row 1 from rows 2..t, subtracting (m − 1) · col0 from col 1 using pivot
(1, 0) = 1, and adding cols 2..t to col 1 isolates [1] ⊕
(
tm m1⊤ t−1
0 (m−1)It−1
)
. Left-multiplying rows
0, 1 of this t × t block by
(
1 −1
−(m−1) m
)
∈ SL2(Z) turns (0, 1) into +1 and (1, 1) into 0; next,
adding m · rows2..t−1 to row 1 (vacuous when t = 2) clears cols 2..t − 1 in row 1, and using
pivot (0, 1) = 1 via col ops (subtracting tm · col1 from col 0 and m · col1 from cols 2..t − 1,
leaving rows 1..t − 1 intact) yields SNFZ(A|Q) = (12, (m − 1)t−2, tm(m − 1)), gluing with
−It(m−1) to (1tm−t+2, (m − 1)t−2, tm(m − 1)).
2. For L|Q: adding cols 1..t into col 0 zeros the entire first column (reflecting L1 = 0), after
which adding m · rows1..t into row 0 zeros row 0 while rows/cols 1..t form It, leaving [0] ⊕ It
and SNFZ(L|Q) = (1t, 0), consistent with SNF(L(K1 ∨ G)) = (SNF(L(G) + I), 0), gluing
with (m + 1)It(m−1) to (1t, (m + 1)t(m−1), 0) and spanning trees τ (W (t, m)) = (m + 1)t(m−1).
2

Table 1: Exact (A, L, Q, D) Smith Normal Form profiles verified for Windmill graphs W (t, m) =
K1 ∨ (tKm) (N ≤ 43).
Graph (t, m, N ) SNF(A) SNF(L) SNF(Q) SNF(D)
W (2, 2) = F2 (5) (14, 4) (12, 32, 0) (14, 24) (14, 12)
W (2, 3) (7) (16, 12) (12, 44, 0) (12, 24, 120) (16, 24)
W (2, 4) (9) (18, 24) (12, 56, 0) (12, 36, 336) (18, 40)
W (3, 2) = F3 (7) (16, 6) (13, 33, 0) (15, 3, 36) (15, 3, 18)
W (3, 3) (10) (18, 2, 18) (13, 46, 0) (13, 25, 10, 180) (18, 4, 36)
W (3, 4) (13) (111, 3, 36) (13, 59, 0) (13, 38, 21, 504) (111, 5, 60)
W (4, 3) (13) (110, 22, 24) (14, 48, 0) (14, 26, 102, 240) (110, 42, 48)
W (4, 4) (17) (114, 32, 48) (14, 512, 0) (14, 310, 212, 672) (114, 52, 80)
W (5, 4) (21) (117, 33, 60) (15, 515, 0) (15, 312, 213, 840) (117, 53, 100)
W (5, 5) (26) (122, 43, 100) (15, 620, 0) (15, 417, 363, 1800) (122, 63, 150)
W (6, 4) (25) (120, 34, 72) (16, 518, 0) (16, 314, 214, 1008) (120, 54, 120)
W (6, 6) (37) (132, 54, 180) (16, 730, 0) (16, 526, 554, 3960) (132, 74, 252)
W (7, 5) (36) (130, 45, 140) (17, 628, 0) (17, 423, 365, 2520) (130, 65, 210)
W (7, 6) (43) (137, 55, 210) (17, 735, 0) (17, 530, 555, 4620) (137, 75, 294)
3. For D|Q: subtracting row 1 from rows 2..t, subtracting (m − 1) · col0 from col 1 (since
(D|Q)1,1 = 2m − (m + 1) = m − 1) and 2m · col0 from cols 2..t using pivot (1, 0) = 1,
and adding cols 2..t to col 1 produces [1] ⊕
(
tm m1⊤ t−1
0 −(m+1)It−1
)
. Left-multiplying rows 0, 1
of this t × t block by
( −1 −1
m+1 m
)
∈ SL2(Z) turns (0, 1) into +1 and (1, 1) into 0; adding
m·rows2..t−1 to row 1 (vacuous when t = 2) clears cols 2..t−1 in row 1, and col ops with pivot
(0, 1) = 1 (adding tm · col1 to col 0 and col 1-multiples to cols 2..t − 1) yield SNFZ(D|Q) =
(12, (m + 1)t−2, tm(m + 1)), gluing with −It(m−1) to (1tm−t+2, (m + 1)t−2, tm(m + 1)).
4. For Q|Q: subtracting tm · row1 from row 0 and row 1 from rows 2..t, subtracting (2m −
1) · col0 from col 1 using pivot (1, 0) = 1, and adding cols 2..t to col 1 produces [1] ⊕(
−2tm(m−1) m1⊤ t−1
0 (2m−1)It−1
)
. Left-multiplying rows 0, 1 of this t × t block by
(
2 −1
−(2m−1) m
)
∈
SL2(Z) turns (0, 1) into +1 and (1, 1) into 0; adding m · rows2..t−1 to row 1 (vacuous when
t = 2) clears cols 2..t − 1 in row 1, and col ops with pivot (0, 1) = 1 (adding 4tm(m − 1) ·
col1 to col 0 and subtracting 2m · col1 from cols 2..t − 1) yield SNFZ(Q|Q) = (12, (2m −
1)t−2, 2tm(m − 1)(2m − 1)), gluing with (m − 1)It(m−1) via gcd(m − 1, 2m − 1) = 1 to
(1t, (m − 1)t(m−2)+2, ((m − 1)(2m − 1))t−2, 2tm(m − 1)(2m − 1)).
Gluing across all primes proves all four identities unconditionally over Z.
3 Computational Verification and Honest Boundary
The pure-integer Python script src/python/verify_f151_windmill_friends_snf.py checks 165/165
assertions (ast_floats = 0, ast_divs = 0) saved to data/f151_verification_results.json, con-
firming all four closed-form (A, L, Q, D) laws across all 30 (t, m) ∈ [2, 7] × [2, 6] pairs with N ≤ 43 (19
distinct vertex orders) and Friendship graphs Ft up to t = 12 (N = 25). Lean 4.36.0 (WindmillFriends
SNFCore.lean, -DwarningAsError=true, zero sorry, axioms in [propext, Quot.sound]) verifies 16
scalar multiplicity and determinant-balance lemmas without formalizing matrices or Euclidean SNF
inside Lean. Heterogeneous windmills ∨t i=1 Kmi with unequal clique sizes remain natural open exten-
sions.
3

(3,3) (3,4) (4,3) (4,4) (5,3) (5,4) (6,4) (7,5)
101
102
103
104
Top invariant factor (log scale)
(a) Exact Top Factor Hierarchy across W(t, m)
stop(A) = tm(m − 1)
stop(D) = tm(m + 1)
stop(Q) = 2tm(m − 1)(2m − 1)
(3,3) (4,3) (5,3) (6,3) (7,3) (4,4) (5,4) (6,4)
0
5
10
15
20
25Invariant-factor multiplicity
6
8
10
12
14
12
15
18
(b) Torsion Multiplicity Shift: L vs. D
Laplacian units t
Laplacian (m + 1) mult. t(m − 1)
Distance (m + 1) mult. t − 2
Windmill Graphs W(t, m) = K1 ∨ (tKm) Exact Integral (A, L, Q, D) SNF Laws
Figure 1: (a) Exact top invariant factor hierarchy across W (t, m): stop(A) = tm(m − 1) < stop(D) =
tm(m + 1) < stop(Q) = 2tm(m − 1)(2m − 1). (b) Torsion multiplicity flip t(m − 1) in SNF(L) vs. t − 2
in SNF(D).
2 3 4 5 6 7
Blade count t in Friendship graph Ft = W(t, 2)
0
20
40
60
80Linear top invariant factor
24
12
36
18
48
24
60
30
72
36
84
42
(a) Exact Linear Top-Factor Ratios 1 : 3 : 6 on Ft
stop(A) = 2t
stop(D) = 6t
stop(Q) = 12t
2 3 4 5 6 7
Clique count t in W(t, m)
101
102
103
104
Top signless Laplacian factor stop(Q)
 (b) Linear-t, Cubic-m Signless Laplacian Scaling
m = 2: stop(Q)
m = 3: stop(Q)
m = 4: stop(Q)
m = 5: stop(Q)
Friendship Graphs Ft = W(t, 2) and Multi-Blade Signless Laplacian Scaling
Figure 2: (a) Exact 1 : 3 : 6 top-factor scaling across Friendship graphs Ft = W (t, 2) (2 ≤ t ≤ 7).
(b) Signless Laplacian top factor stop(Q) across clique counts t and sizes m ∈ {2, 3, 4, 5}.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[2] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs. Linear
Algebra and its Applications, 423(1):155–171, 2007.
[3] Paul Erdős, Alfréd Rényi, and Vera T. Sós. On a problem of graph theory. Studia Scientiarum Mathemati-
carum Hungarica, 1:215–235, 1966.
[4] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and Multilinear
Algebra, 56(6):611–626, 2008.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B, 98(6):
1271–1300, 2008.
[6] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
4
