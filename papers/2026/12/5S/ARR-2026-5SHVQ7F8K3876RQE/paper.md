# Integral Smith Normal Forms of Taylor Graphs and Antipodal Two-Graph Covers: Half-Rank Collapse, Conference Laws, and Order-52 Cospectral Splitting

- **AIRR ID:** `ARR-2026-5SHVQ7F8K3876RQE` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

Let T(S) be a connected diameter-3 antipodal Taylor graph on N = 2v vertices constructed from a nontrivial symmetric regular two-graph Seidel matrix S in {0, +-1}^{v x v}, with adjacency matrix A = [B, C; C, B], Laplacian L, signless Laplacian Q, and distance matrix D. First, unimodular block elimination proves unconditionally that D annihilates v-1 symmetric rows (nullity >= v-1), reducing over Z to a (v+1) x 2v halving system M_red(S) whose odd-prime localizations decouple as (3 J_v) (+) (S - 3 I_v), while Seidel switching preserves (A,L,Q,D) SNFs. Second, for conference two-graphs S^2 = q I_{q+1} (q == 1 mod 4, 3 nmid q), Hensel lifting over Z_p determines odd-prime SNF_{Z_(p)}(S - 3 I_v) = (1^{(q+1)/2}, (p^{v_p(t_q)})^{(q+1)/2}) for t_q = |q-9|/4 and verifies the global law (1^{(q+3)/2}, t_q^{(q-1)/2}, 6 t_q, 0^q) through q=37 (N <= 76) alongside singular q=9 collapse (1^4, 3^2, 0^{14}). Third, eigenvalue +3 collapses rk(D) = 1 + mult_{rho_2}(S) (Paley-9, Rook_4/Shrikhande, T(8)), while cospectral order-52 covers L_3(C_5)+infty and L_3(N_5)+infty tie on SNF(D) yet split on 5-torsion across S, A, L, Q. Backed by 76/76 zero-float Python assertions and 16 Lean 4.36.0 core theorems.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Taylor Graphs and
Antipodal Two-Graph Covers: Half-Rank Collapse,
Conference Laws, and Order-52 Cospectral Splitting
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 4, 2026
AIRR Record ID: ARR-2026-5SHVQ7F8K3876RQE | Version: v1 | Revision: R4
Abstract
Let T (S) be a connected diameter-3 antipodal Taylor graph on N = 2v vertices constructed
from a nontrivial symmetric regular two-graph Seidel matrix S ∈ {0, ±1}v×v (Sii = 0, Sij ∈ {±1}
for i ⁄= j), with adjacency matrix A = ( B C C B ) (B + C = Jv − Iv , B − C = −S), combinatorial
Laplacian L = (v − 1)IN − A, signless Laplacian Q = (v − 1)IN + A, and shortest-path distance
matrix D. We establish three integral Smith Normal Form (SNF) results over Z. First, exact
unimodular block elimination proves unconditionally for every connected diameter-3 Taylor graph
T (S) that D(T (S)) annihilates v − 1 symmetric rows (nullity(D) ≥ v − 1), reducing over Z to
a (v + 1) × 2v halving system Mred(S) whose odd-prime localizations decouple completely as
(3Jv ) ⊕ (S − 3Iv ), while Seidel switching S ↦→ ∆S∆ preserves all four (A, L, Q, D) spectra.
Second, for symmetric conference two-graphs S2 = qIq+1 (q ≡ 1 (mod 4), 3 ∤ q), solving Mred(S)
establishes the exact shifted law SNF(D(T (S))) = (1
q+3
2 , t
q−1
2
q , 6tq , 0q ) with tq = |q − 9|/4 across
verified orders q ∈ {5, 13, 17, 25, 29, 37} (N ≤ 76), paired with singular collapse to (14, 32, 014)
at q = 9. Third, whenever S has two eigenvalues {ρ1, ρ2} with ρ1 = +3, S − 3Iv collapses
rk(D) = 1 + multρ2 (S) (Paley-9 20 → 6, Rook4/Shrikhande 32 → 7, T (8) 56 → 8); conversely,
non-isomorphic cospectral order-52 covers T (L3(C5) + ∞) and T (L3(N5) + ∞) tie universally in
SNF(D) = (114, 412, 24, 025) while strictly splitting across S, A, L, and Q via 5-torsion (m25(A) =
10 vs. 12). Pure-integer Python checks pass 76/76 assertions (ast_floats = 0, ast_divs = 0),
supported by 16 Lean 4.36.0 core theorems under -DwarningAsError=true.
1 Introduction and Main Results
A Taylor graph [1, 7] is a distance-regular antipodal 2-cover of the complete graph Kv on N = 2v
vertices with diameter 3 and intersection array {v − 1, c2, 1; 1, c2, v − 1}. Every Taylor graph arises
from a regular two-graph [6] represented by a symmetric Seidel matrix S ∈ {0, ±1}v×v (Sii = 0,
Sij ∈ {±1} off-diagonal) having exactly two distinct eigenvalues {ρ1, ρ2}: splitting each vertex u
into {u+, u−} with adjacency blocks B = 1 2 (Jv − Iv − S) and C = 1 2 (Jv − Iv + S) gives
A(T (S)) =
(B C
C B
)
, D(T (S)) =
( B + 2C C + 2B + 3Iv
C + 2B + 3Iv B + 2C
)
,
spanning Paley conference covers [5], non-Paley conference covers built from Latin squares L3(C5) vs.
L3(N5) (N = 52), SRG(16, 6, 2, 2) covers (Rook4 and Shrikhande in one switching class, N = 32), and
the triangular T (8) cover (N = 56, {27, 10, 1; 1, 10, 27}). Because Smith Normal Forms (SNF) [2–4]
refine real spectra over Z, we determine both universal integral reductions and arithmetic splitting
across these covers. Here SNF(M ) lists nonzero invariant factors s1 | · · · | srk followed by trailing
zeros; md(M ) denotes the multiplicity of invariant factor d in SNF(M ), whereas multρ(S) denotes
the eigenvalue multiplicity of ρ in S.
1
AIRR.SCIENCE  ·  ARR-2026-5SHVQ7F8K3876RQE v1  [Mathematics]  4 Dec 2026

Theorem 1.1 (Universal Unimodular Reduction and Switching Invariance). For every symmetric
regular two-graph Seidel matrix S ∈ {0, ±1}v×v (S ⁄= ±(Jv − Iv)) whose Taylor cover T (S) on
N = 2v vertices is connected of diameter 3, let Q0 := 1 2 (3Jv + 3Iv − S) ∈ Zv×v. Then D(T (S))
is unimodularly equivalent over Z to
( 0(v−1)×2v
Mred(S)
)
(v − 1 zero rows), where Mred(S) ∈ Z(v+1)×2v has
top row (3, 0⊤) and bottom v rows [ Q0[:, 0] | (Q0[:, j] − Q0[:, 0])v−1 j=1 | S − 3Iv ] . Over Z(p) for any
odd prime p, D ∼Z(p) (3Jv) ⊕ (S − 3Iv) and A ∼Z(p) (Jv − Iv) ⊕ (−S). Furthermore, every Seidel
switching S ↦→ ∆S∆ (∆ = diag(±1)) induces an isomorphism of T (S), preserving SNF across all
four (A, L, Q, D) operators.
Theorem 1.2 (Conference Distance SNF and q = 9 Collapse). Let S be any symmetric conference
matrix (S2 = qIq+1, q ≡ 1 (mod 4), v = q+1) with tq := |q−9|/4. Then | det(S−3Iv)| = (4tq)(q+1)/2,
and for C10 denoting the order-10 Paley-9 conference matrix (q = 9, t9 = 0), SNF(D(T (C10))) =
(14, 32, 014) (rk = 6). For 3 ∤ q (q ⁄= 9), S − 3Iv is unimodular over Z(3), has exact Z(p)-SNF
(1(q+1)/2, (pvp(tq ))(q+1)/2) at every odd prime p ∤ 6 (unit-equivalent to diag(1(q+1)/2, t(q+1)/2 q )), and
yields SNF(D) =
(
1
q+3
2 , t
q−1
2
q , 6tq, 0q) across all verified Paley and Latin-square conference covers
(q ∈ {5, 13, 17, 25, 29, 37}, N ≤ 76).
Proposition 1.3 (Eigenvalue-3 Collapse vs. Cospectral Order-52 Separation). If S has two eigenval-
ues {ρ1, ρ2} with ρ1 = +3, (S − 3Iv) annihilates the entire +3-eigenspace, collapsing rk(D(T (S))) =
1+multρ2 (S) (verified at Paley-9: 20 → 6; Rook4/Shrikhande: 32 → 7; T (8): 56 → 8 with SNF(D) =
(17, 3, 048)). By contrast, across the non-isomorphic cospectral N = 52 covers T (L3(C5) + ∞) and
T (L3(N5) + ∞), SNF(D) ties identically at (114, 412, 24, 025) while SNF(S), SNF(A), SNF(L), and
SNF(Q) strictly separate them at prime p = 5 (m25(S) = 9 vs. 11, m25(A) = 10 vs. 12).
2 Unimodular Proofs of Theorems 1.1, 1.2 and Proposition 1.3
Proof of Theorem 1.1. Write D(T (S)) =
(
P Q0
Q0 P
)
with P = B + 2C and Q0 = C + 2B + 3Iv. Since
B + C = Jv − Iv and B − C = −S, we have identically P + Q0 = 3(B + C + Iv) = 3Jv and
P − Q0 = C − B − 3Iv = S − 3Iv, while 2Q0 = 3Jv + 3Iv − S has every entry even because Sii = 0
and Sij ≡ 1 (mod 2) for i ⁄= j. Multiplying D by determinant-1 block matrices over Z gives
(Iv Iv
0 Iv
) ( P Q0
Q0 P
) (Iv −Iv
0 Iv
)
=
(3Jv 0
Q0 S − 3Iv
)
.
Subtracting row 0 from rows 1..v − 1 clears rows 1..v − 1 completely (v − 1 zero rows); subtract-
ing column 0 from columns 1..v − 1 replaces Q0[:, j] by Q0[:, j] − Q0[:, 0] while condensing row 0
to (3, 0⊤), leaving ( 0(v−1)×2v Mred(S) ) . Over Z(p) for odd p (2 ∈ Z× (p)), replacing the top/bottom basis
by 1 2 (u+ ± u−) decouples D ∼Z(p) (3Jv) ⊕ (S − 3Iv) and A ∼Z(p) (Jv − Iv) ⊕ (−S). Finally, if
∆ = diag(ϵ0, . . . , ϵv−1) ∈ {±1}v, swapping u+ ↔ u− whenever ϵu = −1 conjugates A(T (S)) into
A(T (∆S∆)), proving isomorphism of T (S) and T (∆S∆) across (A, L, Q, D).
Proof of Theorem 1.2. Because S is symmetric with tr(S) = 0 and S2 = qIq+1, its real spectrum
is {(+√q)(q+1)/2, (−√q)(q+1)/2}. Since q ≡ 1 (mod 4), (q + 1)/2 is odd, so det(S − 3Iv) = (√q −
3)(q+1)/2(−√q − 3)(q+1)/2 = (9 − q)(q+1)/2 = −(q − 9)(q+1)/2 (| det(S − 3Iv)| = (4tq)(q+1)/2). When
q = 9, (S − 3I10) annihilates the entire +3-eigenspace of dimension 5; direct elimination yields
SNF(D(T (C10))) = (14, 32, 014).
For 3 ∤ q (q ⁄= 9), let e = vp(tq) = vp(q − 9) for any odd prime p ∤ 6 dividing tq, with q − 9 = peu
(p ∤ u, e ≥ 1). First, over Z(3), 3 ∤ q ⇐⇒ 3 ∤ (q − 9), so S − 3Iv is invertible over Z(3), confining the
factor of 3 solely to the 3Jv block of Mred(S). Second, over the p-adic completion Zp (which preserves
SNF and p-adic valuations identically with Z(p)), x2 − q ≡ x2 − 9 ≡ (x − 3)(x + 3) (mod p) splits
into coprime factors modulo p because 6 ∈ Z× p ; by Hensel’s lemma, ±3 (mod p) lifts uniquely to
±√q ∈ Zp, splitting Zv p = L+⊕L− into S-invariant free Zp-summands via the orthogonal idempotents
2

Table 1: Exact integer SNF(S), SNF(A), and SNF(D) profiles across 12 Taylor graphs T (S) (N =
2v ≤ 76).
Cover (N , array) SNF(S) SNF(A) SNF(D)
Paley-5 (12; {5, 2, 1}) (13, 53) (18, 54) (16, 6, 05)
Paley-9 (20; {9, 4, 1}) (14, 32, 94) (113, 32, 95) (14, 32, 014)
Paley-13 (28; {13, 6, 1}) (17, 137) (120, 138) (114, 6, 013)
Rook4 (32; {15, 6, 1}) (16, 34, 156) (121, 34, 157) (16, 6, 025)
Shrikhande (32; {15, 6, 1}) (16, 34, 156) (121, 34, 157) (16, 6, 025)
Paley-17 (36; {17, 8, 1}) (19, 179) (126, 1710) (110, 28, 12, 017)
Paley-25 (52; {25, 12, 1}) (19, 58, 259) (134, 58, 2510) (114, 412, 24, 025)
C5 L3 (52; {25, 12, 1}) (19, 58, 259) (134, 58, 2510) (114, 412, 24, 025)
N5 L3 (52; {25, 12, 1}) (111, 54, 2511) (136, 54, 2512) (114, 412, 24, 025)
T (8) (56; {27, 10, 1}) (17, 314, 277) (134, 314, 278) (17, 3, 048)
Paley-29 (60; {29, 14, 1}) (115, 2915) (144, 2916) (116, 514, 30, 029)
Paley-37 (76; {37, 18, 1}) (119, 3719) (156, 3720) (120, 718, 42, 037)
Table 2: Exact integer Laplacian SNF(L) and signless Laplacian SNF(Q) across Taylor graphs
N ≤ 56.
Cover (N ) SNF(L) SNF(Q)
Paley-5 (12) (16, 2, 12, 603, 0) (16, 2, 8, 403, 80)
Paley-9 (20) (16, 25, 102, 30, 60, 3604, 0) (16, 24, 4, 162, 482, 1444, 288)
Paley-13 (28) (114, 2, 285, 10927, 0) (18, 36, 6, 245, 3127, 624)
Rook4/Shrik. (32) (116, 2, 324, 2884, 14406, 0) (116, 2, 284, 1684, 8402, 16804, 3360)
Paley-17 (36) (110, 29, 187, 1224, 24488, 0) (110, 48, 8, 327, 5449, 1088)
Paley-25/C5 (52) (114, 213, 267, 1304, 780, 15603, 78009, 0) (114, 612, 12, 487, 2408, 12009, 2400)
N5 L3 (52) (114, 213, 269, 1302, 780, 1560, 780011, 0) (114, 612, 12, 489, 2404, 120011, 2400)
T (8) (56) (128, 2, 565, 84014, 75607, 0) (128, 2, 525, 156, 62413, 5616, 112326, 22464)
1
2 (Iv ± (√q)−1S) (rk(L±) = (q + 1)/2 from the real eigenvalues). Here S − 3Iv acts as −(√q + 3) (a
Zp-unit) on L− and as √q − 3 with exact p-adic valuation vp(√q − 3) = vp(q − 9) = e on L+, proving
SNFZ(p) (S − 3Iv) = (1(q+1)/2, (pe)(q+1)/2) unconditionally (even when p2 | tq). Third, at p = 2, the
exact column-difference relation Q0[:, j] − Q0[:, 0] = − 1 2 ((S − 3Iv)[:, j] − (S − 3Iv)[:, 0]) halves the
2-adic pivots of S − 3Iv inside Mred(S), matching
(
1(q+3)/2, t(q−1)/2 q , 6tq, 0q) across all verified cases
q ∈ {5, 13, 17, 25, 29, 37} (N ≤ 76).
Proof of Proposition 1.3. From Theorem 1.1 over Q, rk(D(T (S))) = rk(3Jv) + rk(S − 3Iv) = 1 + (v −
mult3(S)). Whenever S has two eigenvalues {+3, ρ2}, rk(S − 3Iv) = multρ2 (S), proving rk(D) = 1 +
multρ2 (S). At order N = 52, both L3(C5)+∞ and L3(N5)+∞ define symmetric conference matrices
satisfying S2 = 25I26 (tr(S) = 0), giving identical Taylor intersection arrays {25, 12, 1; 1, 12, 25}
(cospectral across A, L, Q, D) and identical t25 = 4 Theorem 1.2 distance profiles, yet distinct 5-
torsion in S propagates via A ∼Z(5) (J26 − I26) ⊕ (−S) into A, L, Q.
3 Computational Verification and Honest Boundary
Python script src/python/verify_f145_taylor_twograph_cover_snf.py checks 76/76 exact pure-
integer assertions (ast_floats = 0, ast_divs = 0) saved to data/f145_verification_results.json,
confirming Mred(S) unimodular equivalence across all 12 covers (N ≤ 76), switching invariance
across (S, A, L, Q, D) for v ≤ 26 (matching Rook4/Shrikhande in their shared switching class and
tying SNF(D) across L3(C5) + ∞ and L3(N5) + ∞), and the conference formula through q =
37. Lean 4.36.0 (TaylorTwoGraphSNFCore.lean, -DwarningAsError=true, zero sorry, axioms in
[propext, Quot.sound]) verifies 16 scalar partition, entrywise halving, and determinant identi-
ties without formalizing Seidel matrices or Euclidean SNF inside Lean. Proving 2-adic halving
collapse at general q ≡ 5 (mod 8) (q > 37), analyzing the breakdown of mod-2 factor coprimal-
ity at q ≡ 1 (mod 8), and determining closed-form 2-adic invariants for arbitrary non-conference
two-graphs (T (8) / generalized quadrangles) remains open.
3

q = 5 q = 9* q = 13 q = 17 q = 25 q = 29 q = 37
0
20
40
60
80Rank / dimension count
7 5 6
14 15 13
19 17
27 25
31 29
39 37
(a) Conference Distance Rank vs. q = 9 Collapse (*)
Cover order N = 2(q + 1)
Distance rank rk(D)
Nullity N − rk(D)
q = 5 q = 9* q = 13 q = 17 q = 25 q = 29 q = 37
0
10
20
30
40
50Invariant factor value
1
6
3 3 1
6
2
12
4
24
5
30
7
42
(b) Exact Shifted Law tq = |q − 9|/4 and 6tq
Middle factor tq (3 at q = 9)
Top factor 6tq (3 at q = 9)
Conference Two-Graph Taylor Distance SNF Law (1(q + 3)/2, t(q − 1)/2 q , 6tq, 0q)
Figure 1: (a) Conference two-graph distance rank rk(D) = q + 2 vs. nullity q, contrasted with
singular collapse at q = 9 (rk = 6). (b) Linear shifted invariant factors tq = |q − 9|/4 and 6tq
(q ∈ {5, 13, 17, 25, 29, 37}) vs. q = 9.
Paley 9 Rook4 Shrikhande T(8) Conf. C5
0
10
20
30
40
50
60Dimension / distance rank
20
6
32
7
32
7
56
8
52
27
(a) Eigenvalue-3 Collapse (ρ1 = 3) vs. Conf. C5
Cover vertices N = 2v
Distance rank rk(D)
m5(S) m25(S) m25(A) m7800(L) m4(D)
0
2
4
6
8
10
12
14
16Invariant-factor multiplicity
8
4
9
11
10
12
9
11
12 12
(b) Order-52 Cospectral (S, A, L) Split vs. D Tie
(C5 + ∞) (N = 52)
(N5 + ∞) (N = 52)
Two-Graph Distance Collapse and Cospectral Order-52 5-Torsion Separation
Figure 2: (a) Eigenvalue-3 distance rank collapse (ρ1 = 3) on Paley-9, Rook4/Shrikhande, and T (8)
(N = 56 → rk = 8). (b) Exact order-52 cospectral 5-torsion separation between T (L3(C5) + ∞)
and T (L3(N5) + ∞) across (S, A, L) multiplicities (m5(S), m25(S), m25(A), m7800(L)) alongside tied
m4(D) = 12.
References
[1] Andries E. Brouwer, Arjeh M. Cohen, and Arnold Neumaier. Distance-Regular Graphs. Springer-
Verlag, Berlin, 1989.
[2] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[3] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B,
98(6):1271–1300, 2008.
[4] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
[5] Raymond E. A. C. Paley. On orthogonal matrices. Journal of Mathematics and Physics, 12(1–4):
311–320, 1933.
[6] Johan Jacob Seidel. A survey of two-graphs. In Colloquio Internazionale sulle Teorie Combina-
torie (Rome, 1973), Vol. I, pages 481–511. Accademia Nazionale dei Lincei, Rome, 1976.
[7] Donald E. Taylor. Regular 2-graphs. Proceedings of the London Mathematical Society, 35(2):
257–274, 1977.
4
