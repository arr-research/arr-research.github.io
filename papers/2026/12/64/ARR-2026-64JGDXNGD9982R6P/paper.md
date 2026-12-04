# Abelianization Torsion, Universal All-n Distance Smith Normal Forms, and Laplacian Separation Across Latin Square and k-Net Graphs

- **AIRR ID:** `ARR-2026-64JGDXNGD9982R6P` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

Let L_3(T) be the strongly regular Latin square graph of a finite group G or Latin square T of order n >= 3 (N = n^2 vertices, parameters SRG(n^2, 3(n-1), n, 6)), with adjacency matrix A, Laplacian L = kI - A, signless Laplacian Q = kI + A, distance matrix D = 2J - 2I - A, and net incidence matrix M_T. First, for every finite group G of order n >= 2, the integral torsion subgroup of coker(M_G^T) is canonically isomorphic to the abelianization G^ab = G/[G,G], whereas non-associative loops such as N_5 achieve trivial torsion (1^13, 0^2). Second, pairing D(L_3(G)) M_G = (n-1)(2J - M_G) with Lagrange's theorem (gcd(|G^ab|, n-1) = 1) and orthogonal Z_(p)-splitting along 1 (gcd(n^2, 2n-1) = 1) proves unconditionally for all n >= 3 that SNF(D(L_3(G))) = (1^{(n-1)(n-2)}, (n-1)^{3(n-1)}, (n-1)(2n-1)). Third, while all verified mates tie on SNF(D), SNF(L) strictly separates C_4 vs V_4 (n=4), C_5 vs N_5 (n=5), C_6 vs S_3 (n=6), and C_8 vs D_4/Q_8 (n=8, N=64), while D_4 and Q_8 exhibit abelianization blindness across all five (M,A,L,Q,D) spectra. Backed by 91/91 zero-float Python assertions and 16 Lean 4.36.0 core theorems.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Abelianization Torsion, Universal All-n Distance Smith
Normal Forms, and Laplacian Separation Across Latin
Square and k-Net Graphs
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 4, 2026
AIRR Record ID: ARR-2026-64JGDXNGD9982R6P | Version: v1
Abstract
Let L3(T ) be the strongly regular Latin square graph of a finite group G or Latin square T
of order n ≥ 3 (N = n2 vertices, parameters SRG(n2, 3(n − 1), n, 6)), with adjacency matrix
A, combinatorial Laplacian L = kI − A, signless Laplacian Q = kI + A, shortest-path distance
matrix D = 2J − 2I − A, and n2 × 3n net incidence matrix MT . We establish three exact
integral results over Z. First, for every finite group G of order n ≥ 2, the integral torsion
subgroup of coker(M ⊤ G ) is canonically isomorphic to the abelianization Gab = G/[G, G], yielding
SNF(MG) = (13n−2−r , d1, . . . , dr , 02) where Gab ∼= ⊕r i=1 Z/diZ, whereas non-associative loops
such as N5 achieve trivial torsion (113, 02). Second, pairing the matrix identity D(L3(G))MG =
(n − 1)(2J − MG) with Lagrange’s theorem (gcd(|Gab|, n − 1) = 1) and orthogonal Z(p)-splitting
along 1 (gcd(n2, 2n − 1) = 1) proves unconditionally for every finite group G of order n ≥ 3 that
SNF
(
D(L3(G))
)
=
(
1(n−1)(n−2), (n − 1)3(n−1), (n − 1)(2n − 1) ) .
Third, while all verified cospectral SRG(n2, 3(n − 1), n, 6) mates and all finite-group graphs
L3(G) (n ≥ 3) share identical SNF(D), SNF(L) strictly separates C4 vs. V4 (n = 4), C5 vs. N5
(n = 5), C6 vs. S3 (n = 6), and C8 vs. D4/Q8 (n = 8, N = 64), yet exhibits exact abelianization
blindness across all five (M, A, L, Q, D) spectra between non-isomorphic D4 and Q8. Pure-
integer Python checks pass 91/91 assertions (ast_floats = 0, ast_divs = 0), supported by
16 Lean 4.36.0 core theorems under -DwarningAsError=true.
1 Introduction and Main Results
Isospectral strongly regular graphs (SRGs) derived from Latin squares (3-nets) and k-nets [1–3]
share identical parameters SRG(n2, 3(n − 1), n, 6) and identical real distance eigenvalues across
non-isomorphic isotopy classes. Because eigenvalues cannot distinguish cospectral mates, integral
Smith Normal Forms (SNF) of graph Laplacians [5], signless Laplacians, incidence matrices, and
distance matrices [4, 6] offer fine arithmetic invariants over Z. Here M ∼Z M ′ denotes U M V = M ′
(U, V ∈ GL(Z)) with invariant factors s1 | s2 | · · · | srk.
Theorem 1.1 (Group Net-Incidence Abelianization). For every finite group G of order n ≥ 2,
the net incidence matrix MG ∈ {0, 1}n2×3n (rows indexed by (g, h) ∈ G × G, columns by n rows,
n columns, and n symbols gh) satisfies rk(MG) = 3n − 2 and Tor(coker(M ⊤ G )) ∼= Gab := G/[G, G]
(with coker(M ⊤ G ) ∼= Z2 ⊕ Gab). Hence if Gab ∼= ⊕r i=1 Z/diZ (d1 | · · · | dr, di > 1), then for all
n ≥ 3 (when n2 ≥ 3n),
SNF(MG) =
(
1 3n−2−r, d1, . . . , dr, 02) ,
while at n = 2 (MC2 ∈ {0, 1}4×6), the min(4, 6) = 4 diagonal invariant factors are (13, 2) with two
trailing zero columns.
1
AIRR.SCIENCE  ·  ARR-2026-64JGDXNGD9982R6P v1  [Mathematics]  4 Dec 2026

Theorem 1.2 (Universal All-n Finite-Group Distance SNF). For every finite group G of order
n ≥ 3 (abelian or non-abelian), D(L3(G)) has full rank and closed-form SNF:
SNF
(
D(L3(G))
)
=
(
1(n−1)(n−2), (n − 1)3(n−1), (n − 1)(2n − 1) ) .
Proposition 1.3 (Laplacian Separation, Non-Isomorphic D4/Q8 Tie, and Aﬀine k-Nets). Across
verified orders n ∈ {3..8} (N ≤ 64), SNF(L(L3(T ))) strictly separates C4 from V4, C5 from non-
associative loop N5, C6 from S3, and C8 from D4 and Q8, whereas D4 and Q8 tie identically across
(M, A, L, Q, D) despite non-isomorphism (L3(D4) ̸∼= L3(Q8), separated by vertex-0 K4 clique counts
110 vs. 106 and µ-graph edge counts). Across aﬀine k-nets Lk(Fq) (q ∈ {3, 4, 5}, 2 ≤ k ≤ q + 1),
SNF(L) rises and drops sharply as k approaches q + 1, terminating at Lq+1(Fq) ∼= Kq2 with
SNF(L) = (1, (q2)q2−2, 0) and SNF(D) = (1q2−1, q2 − 1) (while distance unit count m1(D) evolves
non-monotonically before jumping to q2 − 1).
2 Proofs of Theorems 1.1 and 1.2
Proof of Theorem 1.1. Order the 3n free Z-module generators of coker(M ⊤ G ) as row labels {rg}g∈G,
column labels {ch}h∈G, and symbol labels {sx}x∈G. Each matrix row (g, h) imposes the relation
rg + ch + sgh = 0. Perform the unimodular change of basis on Z3n:
r′ g = rg − re (g ̸= e), c′ h = ch − ce (h ̸= e), s′ x = sx + re + ce (x ∈ G),
keeping (re, ce) as the remaining two basis elements. Substituting into rg + ch + sgh = 0 cancels re
and ce from every relation:
r′ g + c′ h + s′ gh = 0 ∀g, h ∈ G (where r′ e := 0, c′ e := 0).
Thus (re, ce) detach cleanly as two zero columns (02 in SNF(MG)). On the remaining 3n − 2
generators {r′ g}g̸=e, {c′ h}h̸=e, {s′ x}x∈G:
1. For (g, h) = (e, e): s′ e = 0.
2. For (g, e) (g ̸= e): r′ g + s′ g = 0 =⇒ r′ g = −s′ g (unimodularly eliminates r′ g for all g ̸= e).
3. For (e, h) (h ̸= e): c′ h + s′ h = 0 =⇒ c′ h = −s′ h (unimodularly eliminates c′ h for all h ̸= e).
4. For arbitrary (g, h) ∈ G × G: substituting r′ g = −s′ g and c′ h = −s′ h leaves s′ gh = s′ g + s′ h for all
g, h ∈ G.
That presentation defines the universal abelian quotient Gab = G/[G, G] (equivalently Ext1 Z(Gab, Z)
as a finitely presented abelian torsion group): every relation s′ gh = s′ g + s′ h forces maps out of the
remaining generators into any abelian group to be group homomorphisms out of G, which factor
uniquely through Gab. Because Gab is finite of invariant-factor decomposition ⊕r i=1 Z/diZ while
2(n − 1) + 1 = 2n − 1 eliminated generators plus n − 1 − r remaining free unit relations yield
3n − 2 − r unit invariant factors alongside the two detached free generators (re, ce) (corresponding
to 02 in SNF(MG) for n ≥ 3 and two trailing zero columns at n = 2), coker(M ⊤ G ) ∼= Z2 ⊕ Gab holds
for every n ≥ 2.
Proof of Theorem 1.2. Because L3(G) is SRG(n2, 3(n−1), n, 6) with adjacency eigenvalues 3(n−1)
(1), n − 3 (3n − 3), and −3 ((n − 1)(n − 2)), and D = D(L3(G)) = 2Jn2 − 2In2 − A, D has integer
eigenvalues (n − 1)(2n − 1) (mult 1), −(n − 1) (mult 3n − 3), and +1 (mult (n − 1)(n − 2)). Taking
their product gives
| det D| = (n − 1)3n−2(2n − 1). (1)
We pin the exact primary decomposition of SNF(D) = (s1 | · · · | sn2 ) across all primes:
2

C3 C4 C5 C6 C7 C8
0
10
20
30
40
50
60
70Invariant count / order
2
6 6
9
12 12
20
15
30
18
42
21
(a) Exact D(L3(G)) Partition Across n = 3. . 8
Vertex count N = n2
Unit factors (n − 1)(n − 2)
Multiplicity 3(n − 1) of (n − 1)
C4 V4 N5 C6 S3 C8 D4 Q8
100
101
102
Largest factor (log scale)
4
21
2
21
1
36
6
55
2
55
8
105
2
105
2
105
(b) Net Torsion Gab vs. Universal D Peak
Max torsion max(Gab) in M
Top factor (n − 1)(2n − 1) in D
Net Incidence Abelianization MG → Gab and Universal D(L3(G)) Form
Figure 1: (a) Invariant partition balance (n − 1)(n − 2) + 3(n − 1) + 1 = n2 across C3–C8. (b) Net
incidence torsion peak max(Gab) (trivial 1 for non-group loop N5) contrasted against universal top
distance factor (n − 1)(2n − 1).
1. Primes p | (n−1): Fix any cell u = (i0, j0) (s0 = i0j0) and any line ℓ (row, column, or symbol
class of n cells). If u ∈ ℓ ((MG)u,ℓ = 1), u is at distance 0 from itself and 1 from the other
n − 1 cells of ℓ, giving sum n − 1. If u /∈ ℓ ((MG)u,ℓ = 0), ℓ meets u’s two other parallel classes
at exactly two distinct cells (distance 1 each) and is disjoint from the remaining n − 2 cells
(distance 2 each), giving sum 1 + 1 + 2(n − 2) = 2(n − 1) (Lean 4 t02_row_sum_congruence).
Equivalently, over Z,
D(L3(G)) MG = (n − 1)
(
2Jn2,3n − MG
)
≡ 0 (mod n − 1). (2)
By Theorem 1.1 and Lagrange’s theorem, every torsion invariant factor di of MG divides
|Gab| | |G| = n. Since gcd(n, n−1) = 1, no prime p | (n−1) divides any di, so SNFZ(p) (MG) =
(13n−2, 02). Over the PID Z(p), its column image W = MG(Z3n (p)) is therefore a free rank-
(3n − 2) direct summand of Zn2 (p) on which D(W ) ⊆ (n − 1)Zn2 (p) by (2). Reducing D modulo
pe (e = vp(n − 1)) places the rank-(3n − 2) free summand W/peW inside ker(D mod pe);
diagonalizing D over Z(p) leaves at most n2 − (3n − 2) = (n − 1)(n − 2) invariant factors
indivisible by pe, forcing (n − 1) | sk over Z(p) for all k ≥ (n − 1)(n − 2) + 1 (Lean 4
t15_srg_complement_dim).
2. Primes p | (2n−1): Because 4n2−(2n−1)(2n+1) = 1 (Lean 4 t13_bezout_squares_coprime),
gcd(n2, 2n − 1) = 1. Thus for every p | (2n − 1), n2 is a unit in Z(p), yielding the exact or-
thogonal direct-sum decomposition Zn2 (p) = (1⊥)Z(p) ⊕ Z(p)1. Since D1 = (n − 1)(2n − 1)1
while on (1⊥)Z(p) the restriction D|1⊥ has determinant ±(n − 1)3n−3 · 1(n−1)(n−2) ∈ Z× (p) (using
gcd(n − 1, 2n − 1) = 1), D|1⊥ is unimodular over Z(p) (SNFZ(p) (D|1⊥ ) = (1n2−1)). Hence
(2n − 1) enters SNFZ(p) (D) strictly in the single top factor sn2 .
3. Gluing: Every prime q ∤ (n−1)(2n−1) does not divide det D, contributing (1n2 ). Combining
(1) and (2) with | det D| = (n−1)3n−2(2n−1) leaves zero surplus factors above (n−1)3n−2(2n−
1): necessarily s1 = · · · = s(n−1)(n−2) = 1, s(n−1)(n−2)+1 = · · · = sn2−1 = n − 1, and
sn2 = (n − 1)(2n − 1).
3 Laplacian Separation, D4/Q8 Tie, and Aﬀine k-Nets
Table 1 reports exact integer SNF(M ), SNF(D), and SNF(L) profiles across n ∈ {3..8} (N ≤ 64).
Notice how SNF(L) sharply breaks every non-isomorphic SRG(n2, 3(n − 1), n, 6) pair (C4 vs. V4,
3

Table 1: Exact integer SNF(M ), SNF(D), and SNF(L) profiles across Latin square graphs L3(T )
(n = 3..8, N ≤ 64). Additional SNF(Q) and SNF(A) profiles appear in the text and JSON archive.
Group/Loop (N ) SNF(M ) SNF(D) SNF(L)
C3 (9) (16, 3, 02) (12, 26, 10) (12, 2, 63, 18, 54, 0)
C4 (16) (19, 4, 02) (16, 39, 21) (16, 2, 82, 482, 964, 0)
V4 (16) (18, 22, 02) (16, 39, 21) (16, 83, 242, 964, 0)
C5 (25) (112, 5, 02) (112, 412, 36) (19, 53, 305, 1507, 0)
N5 (25) (113, 02) (112, 412, 36) (111, 5, 303, 1509, 0)
C6 (36) (115, 6, 02) (120, 515, 55) (112, 3, 62, 186, 362, 722, 21610, 0)
S3 (36) (115, 2, 02) (120, 515, 55) (113, 2, 6, 186, 362, 21612, 0)
C7 (49) (118, 7, 02) (130, 618, 78) (115, 73, 2112, 425, 29413, 0)
C8 (64) (121, 8, 02) (142, 721, 105) (118, 4, 82, 2422, 482, 962, 38416, 0)
D4 (64) (120, 22, 02) (142, 721, 105) (116, 24, 8, 2421, 483, 1924, 38414, 0)
Q8 (64) (120, 22, 02) (142, 721, 105) (116, 24, 8, 2421, 483, 1924, 38414, 0)
Table 2: Aﬀine k-net (k − 2 MOLS) SNF interpolation Lk(Fq) (q ∈ {3, 4, 5}, 2 ≤ k ≤ q + 1; the
three k = 3 Latin-square rows L3(F3) = L3(C3), L3(F4) = L3(V4), and L3(F5) = L3(C5) appear in
Table 1).
k-Net (N ) SNF(L) SNF(Q) SNF(D)
L2(F3) (9) (14, 62, 182, 0) (14, 2, 103, 40) (14, 12, 04)
L4(F3) (9) (1, 97, 0) (1, 77, 112) (18, 8)
L2(F4) (16) (16, 85, 324, 0) (16, 44, 16, 324, 192) (16, 24, 09)
L4(F4) (16) (13, 3, 128, 48, 1922, 0) (13, 3, 128, 48, 962, 192) (14, 28, 43, 36)
L5(F4) (16) (1, 1614, 0) (1, 1414, 420) (115, 15)
L2(F5) (25) (18, 1010, 506, 0) (18, 2, 68, 667, 528) (18, 40, 016)
L4(F5) (25) (18, 158, 602, 3006, 0) (19, 177, 68, 2047, 1632) (19, 37, 68, 96)
L5(F5) (25) (14, 4, 2015, 100, 5003, 0) (14, 4, 2015, 100, 3003, 600) (14, 217, 63, 84)
L6(F5) (25) (1, 2523, 0) (1, 2323, 1104) (124, 24)
C5 vs. non-associative loop N5, C6 vs. non-abelian S3, and C8 vs. D4/Q8). In contrast, dihedral
D4 and quaternion Q8 share identical (M, A, L, Q, D) invariant spectra (matching their shared
abelianization Z2 2), yet define non-isomorphic graphs L3(D4) ̸∼= L3(Q8): at vertex 0, L3(D4) belongs
to 110 K4 cliques and has (36, 6) common-neighbor µ-graphs with (6, 7) internal edges, whereas
L3(Q8) belongs to 106 K4 cliques with (24, 18) µ-graphs. Meanwhile, Table 2 tracks the k-net
(k − 2 MOLS) transition Lk(Fq) from Hamming/Rook L2(Fq) to complete Lq+1(Fq) = Kq2 across
q ∈ {3, 4, 5} (N ≤ 25).
Exact SNF(Q) and SNF(A) profiles recorded in f143_verification_results.json: C3 SNF(Q) =
(12, 2, 63, 182, 36); C4 and V4 tie at SNF(Q) = (16, 2, 102, 30, 605, 180); C5 and N5 tie at SNF(Q) =
(112, 6, 12611, 504); whereas C6 (112, 3, 62, 126, 363, 21611, 1080) and S3 (113, 2, 6, 126, 36, 1082, 21611, 1080)
split alongside L. At n = 8 (N = 64), D4 and Q8 tie identically on SNF(A) = (121, 322, 1520, 105)
and SNF(Q) = (116, 25, 6, 1821, 2345, 46815, 3276).
4 Verification, Lean 4.36.0 Core, and Honest Boundary
Script src/python/verify_f143_latin_square_mols_snf.py checks 91/91 pure-integer asser-
tions (ast_floats = 0, ast_divs = 0) saved to data/f143_verification_results.json, cov-
ering all 11 Latin squares (C3..C8, V4, N5, S3, D4, Q8), direct verification of D(L3)M = (n − 1)(2J −
M ) across all 11 tables, local K4/µ-graph non-isomorphism of L3(D4) vs. L3(Q8), and all 12 aﬀine
k-net matrices Lk(Fq). File src/lean/LatinSquareMOLSSNFCore.lean proves 16 scalar arithmetic
and Bézout identities under Lean 4.36.0 (-DwarningAsError=true, zero sorry, axioms strictly
within [propext, Quot.sound]), without embedding finite-group Cayley tables or Euclidean ma-
trix reduction inside Lean. Extending SNF(L(L3(G))) in closed form for arbitrary non-abelian
2-groups and non-group loops (N5) remains open.
4

C4 V4 C5 N5 C6 S3 C8 D4 Q8
0
5
10
15
20Invariant factor multiplicity
6
4
6
4
9
7
11
9
12
10
13
12
18
16 16
14
16
14
(a) Laplacian Unit vs. Top-Factor Splitting
Laplacian units m1(L)
Top-factor mult. mtop(L)
C4 V4 C5 N5 C6 S3 C8 D4 Q8
0
10
20
30
40
50Critical group generators rk(L) − m1(L)
9 9
15 13
23 22
45 47 47
(b) Critical Group Generator Rank
Kirchhoff Laplacian Separation of Cospectral SRG(n2, 3(n − 1), n, 6) Mates vs. D4/Q8 Tie
Figure 2: Kirchhoff Laplacian separation across cospectral SRG(n2, 3(n − 1), n, 6) mates
(C4/V4, C5/N5, C6/S3, C8/D4) contrasted with identical (M, L, D) spectra for D4 and Q8.
2 3 4 5 6
Parallel classes k (2 =  Rook, q + 1 = Kq2)
101
102
103
Top finite factor stop(L) (log scale)
32
96
192
16
50
150
300
500
25
(a) Laplacian Peak Across Affine k-Nets
Lk(4) (N = 16)
Lk(5) (N = 25)
k = 2 k = 3 k = 4 k = 5 k = 6
0
5
10
15
20
25Invariant count (N = 25)
8
16
12
0
9
0
4
0
24
0
(b) Lk(5) Distance Unimodular Shift
Distance units m1(D)
Distance nullity null(D)
Affine k-Net MOLS Interpolation L2(q) → Lq + 1(q) = Kq2
Figure 3: Aﬀine k-net (k−2 MOLS) transition Lk(Fq) → Kq2 for q ∈ {4, 5}. (a) Top finite Laplacian
factor stop(L). (b) Distance unit count m1(D) vs. nullity across L2(F5) . . . L6(F5), jumping non-
monotonically to m1(D) = N − 1 at K25.
References
[1] Raj Chandra Bose. Strongly regular graphs, partial geometries and partially balanced designs.
Pacific Journal of Mathematics, 13(2):389–419, 1963.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, 2012.
[3] József Dénes and A. Donald Keedwell. Latin Squares and Their Applications. Academic Press,
New York, 1974.
[4] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[6] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
5
