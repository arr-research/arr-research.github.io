# Integral Smith Normal Forms of Finite-Field Matrix-Forms Graphs: Coprime Bilinear Distance Laws and Hermitian, Alternating, and Symmetric Spectra

- **AIRR ID:** `ARR-2026-6TBM5GV6589SD89A` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We determine exact integral Smith Normal Forms (SNF) over Z across (A, L, Q, D) for four finite-field association-scheme graph families (N <= 81): bilinear forms Bil_q(2,e), Hermitian 2 x 2 forms Her_r(2), alternating forms Alt_2(4), and symmetric forms Sym_2(3) / Sym_3(2). First, for every Bil_q(2,e) (N = q^{2e}, diameter 2, e >= 2), D = 2J - 2I - A has integer eigenvalues (q^e-1)(2q^e-q+1), -(q^e-q+1) (mult k), and q-1 (mult m_s), proving nonsingularity and exact primary coprimality gcd(q-1, q^e-q+1) = 1. For all binary covers q=2 (e >= 2), oddness of |det D| establishes p=2 unimodularity and local-global Bezout splitting proves SNF(D(Bil_2(2,e))) = (1^{(2^e-1)(2^e-2)}, (2^e-1)^{3(2^e-1)}, (2^e-1)(2^{e+1}-1)) for all e >= 2 (verified alongside SRG(64,21,8,6) mates L_3(C_8), L_3(D_4), L_3(Q_8) tying on A, D and splitting on L: 1^{14} vs 1^{16}/1^{18}). Ternary Bil_3(2,2) and diameter-3 Sym_2(3) (s_top(D)=3080) are fully verified. Backed by 64/64 pure-integer Python assertions and 16 Lean 4.36.0 core theorems.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Finite-Field
Matrix-Forms Graphs: Coprime Bilinear Distance Laws
and Hermitian, Alternating, and Symmetric Spectra
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 4, 2026
AIRR Record ID: ARR-2026-6TBM5GV6589SD89A | Version: v1 | Revision: R3
Abstract
We determine exact integral Smith Normal Forms (SNF) over Z across adjacency (A), com-
binatorial Laplacian (L), signless Laplacian (Q), and shortest-path distance (D) matrices for
four finite-field association-scheme graph families (N ≤ 81): bilinear forms Bilq (2, e), Hermitian
2 × 2 forms Herr (2), alternating forms Alt2(4), and symmetric forms Sym2(3) / Sym3(2). First,
for every 2 × e bilinear forms graph Bilq (2, e) (N = q2e, diameter 2, e ≥ 2), the eigenvalues of
D = 2J − 2I − A take exact integer values (qe − 1)(2qe − q + 1), −(qe − q + 1) (multiplicity
k = (q + 1)(qe − 1)), and q − 1 (multiplicity ms = q2e − 1 − k), proving unconditional non-
singularity over Z together with exact primary coprimality gcd(q − 1, qe − q + 1) = 1. For all
binary covers q = 2 (e ≥ 2), ms = (2e − 1)(2e − 2), oddness of | det D| ensures unimodular-
ity at p = 2, and local-global Bézout splitting unconditionally determines SNF(D(Bil2(2, e))) =(
1(2e −1)(2e −2), (2e − 1)3(2e −1), (2e − 1)(2e+1 − 1) ) for all e ≥ 2 (including verified SRG(64, 21, 8, 6)
distance/adjacency ties vs. Latin squares L3(C8), L3(D4), L3(Q8) with L-splitting 114 vs. 116/118).
Second, for ternary Bil3(2, 2) (N = 81), coprime splitting separates 217 from 7-torsion (1431, 896).
Third, we verify full (A, L, Q, D) spectra of Her2(2) (Clebsch N = 16), Her3(2) (Brouwer–Haemers
N = 81), Alt2(4) (N = 64), Sym3(2) (N = 27), and diameter-3 Sym2(3) (N = 64, D-peaks up
to 3080). Pure-integer Python checks pass 64/64 assertions (ast_floats = 0, ast_divs = 0),
supported by 16 Lean 4.36.0 core theorems under -DwarningAsError=true.
1 Introduction and Main Results
Finite-field matrix-forms graphs [2–4] provide canonical vertex-transitive distance-regular and strongly
regular geometries whose p-ranks [1] and integral Smith Normal Forms (SNF) [5–7] reflect the under-
lying linear-algebraic bilinear symmetries. Here SNF(M ) lists the nonzero diagonal invariant factors
s1 | · · · | srk followed by zeros.
Theorem 1.1 (Bilinear Forms Distance Coprimality and Exact Binary Law). For every prime power
q ≥ 2 and integer e ≥ 2, Bilq(2, e) (N = q2e vertices of F2×e q joined at rk(M − M ′) = 1) is a strongly
regular diameter-2 graph with degree k = (q + 1)(qe − 1), eigenvalues {k1, (qe − q − 1)k, (−(q + 1))ms }
(ms = N −1−k), and nonsingular distance matrix D = 2JN −2IN −A having exact integer eigenvalues
λ0 = (qe − 1)(2qe − q + 1), λr = −(qe − q + 1) (mult k), λs = q − 1 (mult ms).
Identically, gcd(q − 1, qe − q + 1) = 1. Moreover, for q = 2 and every e ≥ 2 (ms = (2e − 1)(2e − 2)),
the invariant factors of D(Bil2(2, e)) satisfy the exact global closed form
SNF
(
D(Bil2(2, e))
)
=
(
1ms , (2e − 1)k, (2e − 1)(2e+1 − 1) ) .
1
AIRR.SCIENCE  ·  ARR-2026-6TBM5GV6589SD89A v1  [Mathematics]  4 Dec 2026

Table 1: Exact integer (A, L, Q, D) Smith Normal Form profiles of finite-field matrix-forms graphs
(N ≤ 81).
Graph (N, k, d) SNF(A) SNF(L) SNF(Q) SNF(D)
Bil2(2, 2) (16, 9, 2) (19, 36, 9) (16, 83, 242, 964, 0) (16, 2, 102, 30, 605, 180) (16, 39, 21)
Bil2(2, 3) (64, 21, 2) (121, 322, 1520, 105) (114, 26, 8, 2421, 483, 1926, 38412, 0) (114, 27, 6, 1821, 2347, 46813, 3276) (142, 721, 105)
Bil3(2, 2) (81, 32, 2) (132, 417, 2031, 160) (119, 38, 95, 3616, 1087, 3248, 97217, 0) (132, 4, 2816, 103631, 16576) (132, 217, 1431, 896)
Her2(2) (16, 5, 2) (111, 34, 15) (16, 44, 8, 324, 0) (16, 64, 125, 60) (16, 39, 75)
Her3(2) (81, 20, 2) (120, 241, 1419, 140) (119, 3, 6, 1839, 54, 1622, 48617, 0) (120, 2, 2240, 28619, 5720) (120, 440, 2020, 140)
Alt2(4) (64, 35, 2) (129, 36, 1528, 105) (18, 214, 46, 327, 1602, 3206, 64014, 12806, 0) (18, 221, 386, 190, 57020, 11407, 7980) (129, 57, 1527, 1365)
Sym3(2) (27, 8, 2) (18, 212, 46, 8) (18, 26, 63, 182, 54, 1083, 3243, 0) (18, 27, 104, 70, 1406, 560) (18, 26, 412, 44)
Sym2(3) (64, 7, 3) (143, 314, 156, 105) (128, 2, 88, 166, 3213, 96, 1926, 0) (128, 2, 68, 126, 6020, 840) (128, 29, 46, 2020, 3080)
Proposition 1.2 (Verified Hermitian, Alternating, Symmetric, and Latin-Square Mate Spectra).
Defining Herr(2) on Hermitian 2 × 2 matrices over Fr2 , Alt2(4) on alternating (zero-diagonal skew-
symmetric) 4 × 4 matrices over F2 (joined at rank 2), and Symq(n) on symmetric n × n matrices over
Fq—with all three families joined at rk(M − M ′) = 1 (respectively 2 for Alt2(4))—all verified graphs
Bil3(2, 2) (N = 81), Her2(2) (N = 16, Clebsch), Her3(2) (N = 81, Brouwer–Haemers), Alt2(4)
(N = 64), Sym3(2) (N = 27), and Sym2(3) (N = 64, diameter 3) achieve nonsingular SNF(D) and
sharp (L, Q) arithmetic divergence. Furthermore, inside SRG(64, 21, 8, 6), direct SNF checks confirm
that Bil2(2, 3) matches the Cayley-table Latin-square graphs L3(C8), L3(D4), and L3(Q8) on both
SNF(A) = (121, 322, 1520, 105) and SNF(D) = (142, 721, 105) while separating cleanly on SNF(L) (114
vs. 118 for L3(C8) and 116 for L3(D4), L3(Q8)).
2 Proof of Theorem 1.1 and Local-Global Coprimality
Proof of Theorem 1.1. By Delsarte’s bilinear forms association scheme [2, 3], every matrix difference
M − M ′ ∈ F2×e q has rank 0, 1, or 2, so Bilq(2, e) has diameter 2 with D = 2JN − 2IN − A, degree
k = (q2 − 1) qe−1 q−1 = (q + 1)(qe − 1), and adjacency spectrum {k1, (qe − q − 1)k, (−(q + 1))N −1−k}.
On the Perron vector 1N , D1N = (2q2e − 2 − (q + 1)(qe − 1))1N = (qe − 1)(2qe − q + 1)1N . On the
k-dimensional (qe − q − 1)-eigenspace (⊥ 1N ), D acts as −2 − (qe − q − 1) = −(qe − q + 1); on the
ms-dimensional (−(q + 1))-eigenspace, D acts as −2 − (−(q + 1)) = q − 1. All three eigenvalues are
nonzero integers for q ≥ 2, e ≥ 2, proving nonsingularity of D.
Over Z, Euclidean division yields (qe − q + 1) = (q − 1) (∑e−1 j=1 qj ) + 1, giving the universal Bézout
relation gcd(q−1, qe−q+1) = 1. Now set q = 2, so λs = 1, λr = −(2e−1), and λ0 = (2e−1)(2e+1−1),
with | det D| = (2e − 1)k+1(2e+1 − 1). First, | det D| is odd for all e ≥ 2, so D is unimodular over
Z(2) (s1 = · · · = sN = 1 at p = 2), and likewise D is unimodular over Z(p) for every prime p ∤ 2(2e −
1)(2e+1 −1). Second, observe gcd(2e −1, 2e+1 −1) = gcd(2e −1, 1) = 1 since (2e+1 −1)−2(2e −1) = 1,
and gcd(N, (2e −1)(2e+1 −1)) = gcd(22e, (2e −1)(2e+1 −1)) = 1. Hence for every odd prime p dividing
(2e − 1) or (2e+1 − 1), the lattice splits as a D-invariant direct sum ZN (p) = (1⊥)Z(p) ⊕ Z(p)1N (since
1N ∈ 1⊥ is impossible modulo p ∤ N ), with D1N = (2e − 1)(2e+1 − 1)1N . On (1⊥)Z(p) for odd
p | (2e − 1), (D + (2e − 1)IN )(D − IN )x = 0 and (D + (2e − 1)IN ) − (D − IN ) = 2eIN ∈ Z× (p)IN ;
Bézout splitting separates (1⊥)Z(p) into the ms-dimensional (+1)-eigenspace (unimodular for D)
and the k-dimensional (−(2e − 1))-eigenspace (divisible by 2e − 1), while Z(p)1N adds one factor
(2e − 1)(2e+1 − 1) of equal p-adic valuation to 2e − 1, pinning SNFZ(p) (D) = (1ms , ((2e − 1)p)k+1)
(p-part). Similarly, for p | (2e+1 − 1), on (1⊥)Z(p) the eigenvalues of D are 1 and −(2e − 1), both
units modulo p since gcd(2e − 1, 2e+1 − 1) = 1 (so det(D|(1⊥)Z(p) ) = (−(2e − 1))k ∈ Z× (p)), making D
itself unimodular on (1⊥)Z(p) and giving SNFZ(p) (D) = (1N −1, (2e+1 − 1)p). Gluing across all primes
p ≥ 2 yields
(
1ms , (2e − 1)k, (2e − 1)(2e+1 − 1) ) unconditionally for every e ≥ 2.
2

Bil2
(2,2)
Bil2
(2,3)
Bil3
(2,2)
Her2
(2)
Her3
(2)
Alt2
(4)
Sym3
(2)
Sym2
(3)
0
10
20
30
40
50
60Unit invariant-factor count
9
6
21
42
32 32
11
6
20 20
29 29
8 8
43
28
(a) Matrix-Form Graph Unit Counts (A vs. D)
Adjacency units m1(A)
Distance units m1(D)
Bil2
(2,2)
Bil2
(2,3)
Bil3
(2,2)
Her2
(2)
Her3
(2)
Alt2
(4)
Sym3
(2)
Sym2
(3)
101
102
103
104
Top invariant factor (log scale)
21
105
896
75
140
1365
44
3080
(b) Top Distance Invariant Factor Across Forms
Top distance factor stop(D)
Integral Smith Normal Form Profiles Across Finite-Field Matrix-Forms Graphs
Figure 1: (a) Adjacency unit counts m1(A) vs. distance unit counts m1(D) across 8 matrix-forms
families (N ≤ 81). (b) Top distance invariant factors stop(D) showing exact Perron-product scaling
up to 3080 in Sym2(3).
Bil2(2, 3)
(deg 21)
Alt2(4)
(deg 35)
Sym2(3)
(deg 7)
0
10
20
30
40
50
60
Unit factor count (N = 64)
21
14 14
42
29
8 8
29
43
28 28 28
(a) Binary N = 64 Forms: (A, L, Q, D) Unit Ranks
A
L
Q
D
Bil2(2, 2)
(N = 16)
Bil2(2, 3)
(N = 64)
Bil3(2, 2)
(N = 81)
0
10
20
30
40
50
60Eigenspace dimension
6
9
42
21
48
32
(b) Bilinear Bilq(2, e) Coprime Splitting Dimensions
(q − 1)-eigenvalue mult. ms
−(qe − q + 1)-eigenvalue mult. k
Binary Matrix-Form Separations (N = 64) and Exact Bilinear Coprime Laws
Figure 2: (a) Comparison of unit ranks across (A, L, Q, D) for the three binary N = 64 forms families
(Bil2(2, 3), Alt2(4), Sym2(3)). (b) Coprime eigenspace splitting dimensions in Bilq(2, e) (ms vs. k).
3 Computational Verification and Honest Boundary
The verifier src/python/verify_f147_bilinear_symmetric_forms_snf.py checks 64/64 exact pure-
integer assertions (ast_floats = 0, ast_divs = 0) saved to data/f147_verification_results.json,
covering complete (A, L, Q, D) profiles for all 8 matrix-forms graphs up to N = 81, the SRG(64, 21, 8, 6)
Latin-square mates L3(C8), L3(D4), L3(Q8), and Theorem 1.1 at e = 2, 3. Lean 4.36.0 (file Matrix
FormsSNFCore.lean, -DwarningAsError=true, zero sorry, axioms strictly in [propext, Quot.sound])
checks 16 scalar identity lemmas without formalizing matrix schemes or SNF inside Lean. Closed-
form SNF(L) formulas for Herr(2), Altq(n), and Symq(n) across arbitrary rank d ≥ 3 remain open.
References
[1] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[2] Andries E. Brouwer, Arjeh M. Cohen, and Arnold Neumaier. Distance-Regular Graphs. Springer-
Verlag, Berlin, 1989.
[3] Philippe Delsarte. Bilinear forms over a finite field, with applications to coding theory. Journal
of Combinatorial Theory, Series A, 25(3):226–241, 1978.
3

[4] Philippe Delsarte and Jean-Marie Goethals. Alternating bilinear forms over GF(q). Journal of
Combinatorial Theory, Series A, 19(1):26–50, 1975.
[5] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B,
98(6):1271–1300, 2008.
[7] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
4
