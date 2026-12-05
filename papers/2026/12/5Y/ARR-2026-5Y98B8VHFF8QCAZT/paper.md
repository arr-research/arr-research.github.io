# Four-Operator Integral Smith Normal Forms of Symmetric (v,k,lambda) Design Levi Graphs: Universal Characteristic-2 Distance Collapse, Projective-Plane Critical Groups, and Biplane Separation

- **AIRR ID:** `ARR-2026-5Y98B8VHFF8QCAZT` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-05

## Abstract

Let Gamma(D) denote the bipartite point-block incidence (Levi) graph of a symmetric (v,k,lambda)-design of order n_ord = k - lambda >= 2 on 2v vertices (diameter 3), with binary incidence matrix N satisfying N N^T = n_ord I_v + lambda J_v. Simultaneously analyzing A, L, Q, and D matrices across projective planes PG(2,q), Paley Hadamard designs Pal(p), PG(3,2), and non-isomorphic (16,6,2) biplanes up to 2v = 62, we prove two universal structural theorems and a biplane-splitting dichotomy. First, every symmetric-design distance matrix reduces modulo 2 to rank 2 unconditionally (rk_2(D) = 2, forcing (1^2, ...) with at least 2v-2 even invariant factors), while Schur reduction on U = 1_P^perp (+) 1_B^perp yields det(D|_U) = +- 2^{2v-2}(n_ord-1)^{v-1} with Schur factor 2(n_ord-1). Second, for every finite projective plane Pi_q (v = q^2+q+1, k = q+1, n_ord = q), gcd(k,v) = 1 and k^2-q = v prove unconditionally that SNF(L) = SNF(Q) = (1^{v+1}, v^{v-3}, kv, 0), even for composite prime powers such as q=4 where SNF(A) fragments via Hamada's p-rank. Conversely, non-isomorphic (16,6,2) biplanes from Z_2^4 (rk_2(N)=6) and Q_8 x Z_2 (rk_2(N)=8) tie identically in SNF(D) = (1^2, 2^{13}, 6^{15}, 12, 132) while separating sharply in SNF(A) and SNF(L). Pure-integer Python checks pass 61/61 assertions (ast_floats=0, ast_divs=0), alongside 16 Lean 4.36.0 lemmas under -DwarningAsError=true.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Four-Operator Integral Smith Normal Forms of
Symmetric (v, k, λ) Design Levi Graphs: Universal
Characteristic-2 Distance Collapse, Projective-Plane
Critical Groups, and Biplane Separation
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 5, 2026
AIRR Record ID: ARR-2026-5Y98B8VHFF8QCAZT | Version: v1 | Revision: R3
Abstract
Let Γ(D) denote the bipartite point–block incidence (Levi) graph of a symmetric (v, k, λ)-design
D of order nord = k − λ ≥ 2 on 2v vertices (diameter 3), with binary incidence matrix N satisfying
N N ⊤ = nordIv +λJv . Simultaneously analyzing adjacency (A), combinatorial Laplacian (L), signless
Laplacian (Q), and shortest-path distance (D) matrices across projective planes PG(2, q), Paley
Hadamard designs Pal(p), PG(3, 2), and non-isomorphic (16, 6, 2) biplanes up to 2v = 62, we prove
two universal structural theorems and a biplane-splitting dichotomy. First, every symmetric-design
distance matrix reduces modulo 2 to rank 2 unconditionally (rk2(D(Γ(D))) = 2, forcing (12, . . . )
with at least 2v − 2 even invariant factors), while Schur reduction on U = 1⊥ P ⊕ 1⊥ B yields exact
det(D|U ) = ±22v−2(nord − 1)v−1 with Schur factor 2(nord − 1) (localizing cleanly over Z(ℓ) for odd
ℓ ∤ v away from corner eigenvalues 5v − 2k − 2 and −(v + 2 − 2k)). Second, for every finite projective
plane Πq (v = q2 + q + 1, k = q + 1, nord = q), gcd(k, v) = 1 and k2 − q = v prove unconditionally
that SNF(L(Γ(Πq ))) = SNF(Q(Γ(Πq ))) = (1v+1, vv−3, kv, 0)—even when q = pr is a composite
prime power such as q = 4 where SNF(A) fragments via Hamada’s p-rank
(p+1
2
)r
+ 1. Conversely,
non-isomorphic (16, 6, 2) biplanes from Z4 2 (rk2(N ) = 6) and Q8 × Z2 (rk2(N ) = 8) tie identically
in SNF(D) = (12, 213, 615, 12, 132) while separating sharply in SNF(A) and SNF(L). Pure-integer
Python checks pass 61/61 assertions (ast_floats = 0, ast_divs = 0), alongside 16 Lean 4.36.0
lemmas under -DwarningAsError=true.
1 Introduction and Main Results
The point–block Levi graph Γ(D) of a symmetric (v, k, λ)-design D [6] is a connected k-regular bipartite
graph of order 2v and diameter 3 whose adjacency matrix A =
( 0 N
N ⊤ 0
)
satisfies N N ⊤ = N ⊤N =
nordIv + λJv (nord = k − λ ≥ 2) and N Jv = JvN = kJv. While the p-ranks of N are famous
invariants via Hamada’s theorem [1, 3] and critical groups of incidence graphs relate to combinatorial
Laplacians [2, 4, 7, 8], comparing all four operators (A, L, Q, D) reveals an unexpected decoupling
between geometry-sensitive A, universal projective-plane L, and distance matrix D.
Theorem 1.1 (Universal Mod-2 Distance Collapse and 1⊥ Schur Factorization). For any symmetric
(v, k, λ)-design D of order nord = k − λ ≥ 2, the shortest-path distance matrix of Γ(D) is
D
(
Γ(D)
)
=
( 2(Jv − Iv) 3Jv − 2N
3Jv − 2N ⊤ 2(Jv − Iv)
)
.
1. Characteristic-2 rank collapse: Over F2, D ≡
( 0 Jv
Jv 0
)
(mod 2), so rk2(D(Γ(D))) = 2 uncon-
ditionally: every symmetric-design distance SNF begins with (12, . . . ) followed by at least 2v − 2
even factors.
1
AIRR.SCIENCE  ·  ARR-2026-5Y98B8VHFF8QCAZT v1  [Mathematics]  5 Dec 2026

2. Exact 1⊥ P ⊕ 1⊥ B Schur factorization: On the 2(v − 1)-dimensional subspace U = 1⊥ P ⊕ 1⊥ B ,
D|U = −2
( Iv−1 N |U
N ⊤|U Iv−1
)
has determinant det(D|U ) = ±22v−2(nord − 1)v−1 (with Schur factor
2(nord − 1)) while on (1P , 1B ),
(
2(v−1) 3v−2k
3v−2k 2(v−1)
)
has eigenvalues 5v − 2k − 2 and −(v + 2 − 2k).
Theorem 1.2 (Projective-Plane Critical Groups and Biplane Separation). 1. Universal projective-
plane Laplacian: For any finite projective plane Πq of order q ≥ 2 (v = q2 + q + 1, k = q + 1,
λ = 1), one has gcd(k, v) = 1, odd v, and k2 − q = v. Over Z,
SNF
(
L(Γ(Πq))
)
= SNF
(
Q(Γ(Πq))
)
=
(
1v+1, vv−3, kv, 0 ) ,
independently of any p-rank splitting of A(Γ(Πq)) (e.g. Hamada 2-rank
(3
2
)2
+ 1 = 10 at PG(2, 4)
yielding SNF(A) = (120, 24, 416, 202) vs. SNF(L) = (122, 2118, 105, 0)).
2. Biplane (16, 6, 2) distance tie vs. (A, L) separation: The non-isomorphic (16, 6, 2) biplanes
generated by Z4 2 difference set (rk2(N ) = 6) and Q8 × Z2 difference set (rk2(N ) = 8) [5] share
identical distance invariant factors SNF(D) = (12, 213, 615, 12, 132), while SNF(A) and SNF(L)
separate them completely.
2 Algebraic Proofs and Verified Symmetric-Design Dataset
Proof of Theorem 1.1. Points (resp. blocks) share a common neighbor whenever λ ≥ 1 and never
directly touch, so intra-part distances equal 2 (2(Jv − Iv)); point–block distances equal 1 on incidence
(N ) and 3 on non-incidence (Jv − N ), giving 3Jv − 2N . Reducing mod 2 annihilates every diagonal
2-multiple and every 2N entry, leaving D ≡
( 0 Jv
Jv 0
)
(mod 2), which has rank 2 over F2 (pivoting
on any incident point–block pair (p1, b1)). Since nord = k − λ ≥ 2 forces k ≥ 3, block b1 meets
two distinct points p1 ̸= p2, whose 2 × 2 submatrix on rows (p1, b1) and columns (b1, p2) is ( 1 2 0 1 ) of
determinant 1; hence the two odd invariant factors equal (12) unconditionally, followed by 2v − 2 even
factors. On U = 1⊥ P ⊕ 1⊥ B , Jv|U = 0 so D|U = −2 ( I N |U N ⊤|U I ) . Eliminating the top-left identity
gives Iv−1 − N ⊤N |U = −(nord − 1)Iv−1, yielding det(D|U ) = (−2)2v−2(1 − nord)v−1 and Schur factor
2(nord − 1). The 2 × 2 quotient on (1P , 1B ) gives trace 4(v − 1) and eigenvalues 2v − 2 ± (3v − 2k).
Proof of Theorem 1.2. Because Γ(Πq) is bipartite, alternating block signs ±Iv conjugate L to Q, so
SNF(Q) = SNF(L). Check k = q + 1 and v = q2 + q + 1 = q(q + 1) + 1: clearly gcd(k, v) = 1,
v ≡ 1 (mod 2), and k2 − q = v. Thus τ (Γ(Πq)) = 2k·(k2−q)v−1 2v = kvv−2. For any prime ℓ ∤ kv,
τ (Γ(Πq)) ∈ Z× (ℓ) gives SNFZ(ℓ) (L) = (12v−1, 0). For any prime ℓ | k, ℓ ∤ v, so [Z2v : UZ ⊕ WZ] = v2 ∈ Z× (ℓ)
splits Z2v (ℓ) = UZ(ℓ) ⊕ WZ(ℓ) (where WZ = Z1P ⊕ Z1B carries L|W = ( k −k −k k ) with SNF = (k, 0)) while
det(L|U ) = vv−1 ∈ Z× (ℓ) renders L|U unimodular, yielding SNFZ(ℓ) (L) = (12v−2, kℓ, 0). For any prime
ℓ | v (automatically odd and coprime to k), k ∈ Z× (ℓ); eliminating the top-left kIv block over Z(ℓ) yields
the unimodular reduction
L =
( kIv −N
−N ⊤ kIv
)
∼Z(ℓ) kIv ⊕
(
kIv − k−1(qIv + Jv) ) = kIv ⊕ k−1(vIv − Jv).
Since vIv − Jv = L(Kv) has canonical Z-SNF (1, vv−2, 0), we get SNFZ(ℓ) (L) = (1v+1, vv−2 ℓ , 0). Gluing
by CRT across gcd(k, v) = 1 yields (1v+1, vv−3, kv, 0) unconditionally. Part (2) is established directly
in Table 1.
3 Computational Verification and Honest Boundary
The pure-integer Python script src/python/verify_f154_symmetric_design_levi_snf.py checks
61/61 assertions (ast_floats = 0, ast_divs = 0) saved to data/f154_verification_results.json,
confirming all 10 symmetric designs in Table 1, projective-plane Kirchhoff SNFs through PG(2, 5),
2

Table 1: Exact (A, L = Q, D) Integral Smith Normal Forms Verified Across 10 Symmetric (v, k, λ)-
Design Levi Graphs (2v ≤ 62).
Design (v, k, λ; 2v) nord SNF(A) SNF(L) = SNF(Q) SNF(D)
PG(2, 2) (7, 3, 1; 14) 2 (18, 24, 62) (18, 74, 21, 0) (12, 210, 6, 54)
Pal(11) (11, 5, 2; 22) 3 (112, 38, 152) (111, 2, 228, 110, 0) (12, 210, 49, 516)
PG(2, 3) (13, 4, 1; 26) 3 (114, 310, 122) (114, 1310, 52, 0) (12, 212, 411, 1540)
PG(3, 2) (15, 7, 3; 30) 4 (110, 212, 46, 282) (115, 3, 4512, 315, 0) (12, 214, 613, 1062)
Bip16-Z4 2 (16, 6, 2; 32) 4 (112, 28, 410, 122) (112, 24, 4, 164, 329, 96, 0) (12, 213, 615, 12, 132)
Bip16-Q8 × Z2 (16, 6, 2; 32) 4 (116, 414, 122) (116, 4, 3213, 96, 0) (12, 213, 615, 12, 132)
Pal(19) (19, 9, 4; 38) 5 (120, 516, 452) (119, 4, 7616, 684, 0) (12, 218, 816, 24, 600)
PG(2, 4) (21, 5, 1; 42) 4 (120, 24, 416, 202) (122, 2118, 105, 0) (12, 219, 620, 2418)
Pal(23) (23, 11, 5; 46) 6 (124, 620, 662) (123, 5, 11520, 1265, 0) (12, 222, 1021, 2730)
PG(2, 5) (31, 6, 1; 62) 5 (132, 528, 302) (132, 3128, 186, 0) (12, 230, 828, 24, 7896)
PG(2,2) Pal(11) PG(2,3) PG(3,2)
Bip16-Z2^4Bip16-Q8xZ2
Pal(19) PG(2,4) Pal(23) PG(2,5)
0
5
10
15
20
25
30
35Unit invariant factor count
(a) Universal rk2(D) = 2 vs. (A, L) Units
Adjacency units u(A)
Laplacian units u(L)
Distance F2-rank rk2(D) = 2
PG(2,2)
v=7
PG(2,3)
v=13
PG(2,4)
v=21
PG(2,5)
v=31
101
102
103
104
Top invariant factor (log scale)
(b) PG(2, q) Top-Factor Scaling (q = 2–5)
stop(A) = q(q + 1)
stop(L) = kv
stop(D)
Figure 1: (a) Universal distance collapse rk2(D) = 2 across all 10 symmetric designs vs. unit counts in
A and L. (b) Projective plane PG(2, q) (q = 2..5) top invariant factor scaling across (A, L, D).
Hamada p-ranks, and biplane (16, 6, 2) separation. Lean 4.36.0 (SymmetricDesignLeviSNFCore.lean,
-DwarningAsError=true, zero sorry, axioms in [propext, Quot.sound]) verifies 16 scalar identity
and design-coprimality lemmas without formalizing matrices or Euclidean SNF inside Lean. Full closed-
form characterization of SNF(D(Γ(D))) at 2-adic / v-coupled boundary primes (such as 12 vs. 24 at
nord = 4, 5) and non-group-difference (16, 6, 2) biplanes remain natural open extensions.
References
[1] Edward F. Assmus and Jennifer D. Key. Designs and Their Codes. Cambridge University Press, 1992.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, 2012.
[3] Noboru Hamada. On the p-rank of the incidence matrices of balanced or partially balanced incomplete block
designs and its applications to error correcting codes. Hiroshima Mathematical Journal, 3(1):153–226, 1973.
[4] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and Multilinear
Algebra, 56(6):611–626, 2008.
[5] Qazi M. Hussain. On the totality of the solutions for the symmetrical incomplete block designs: λ = 2, k = 5
or 6. Sankhyā: The Indian Journal of Statistics, 7(2):204–208, 1945.
[6] Eric S. Lander. Symmetric Designs: An Algebraic Approach. Cambridge University Press, 1983.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B, 98(6):
1271–1300, 2008.
[8] Morris Newman. Integral Matrices. Academic Press, 1972.
3

u(A) u(L) rk2(D) rk2(N)
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0Invariant count
12 12
2
6
16 16
2
8
(a) Biplane (16, 6, 2): D Ties While (A, L) Split
Biplane Z4 2 (rk2(N) = 6)
Biplane Q8 × Z2 (rk2(N) = 8)
PG(2,2) Pal(11) PG(2,3) PG(3,2)
Bip16-Z2^4Bip16-Q8xZ2
Pal(19) PG(2,4) Pal(23) PG(2,5)
0
2
4
6
8
10
12
14Integer parameter / factor
(b) D|U Schur Factor 2(nord − 1) (10 Designs)
Design order nord = k − λ
Distance Schur factor 2(nord − 1)
Figure 2: (a) Non-isomorphic (16, 6, 2) biplanes tie in SNF(D) and rk2(D) = 2 while separating via
u(A) (12 vs. 16) and u(L). (b) Exact D|U Schur factor 2(nord − 1) tracking nord = k − λ across all 10
designs.
4
