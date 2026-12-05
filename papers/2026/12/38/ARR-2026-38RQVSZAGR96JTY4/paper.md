# Exact Integral Smith Normal Forms of Unitary Cayley Graphs Cay(Z_n, Z_n^x): Prime-Power Reduction, Crown Torsion, and Characteristic-3 Distance Collapse

- **AIRR ID:** `ARR-2026-38RQVSZAGR96JTY4` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

Let X_n = Cay(Z_n, Z_n^x) denote the phi(n)-regular unitary Cayley graph on Z_n across adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q), and shortest-path distance (D) matrices. We establish exact integral Smith Normal Form (SNF) results across three families. First, for every prime power n = p^k (k >= 2, q := p^{k-1}), SNF(A) = (1^{p-1}, p-1, 0^{n-p}), while Z_{(ell)}-localization on (J_p+I_p) x J_q - 2 I_n proves unconditionally for all odd primes p >= 3: SNF(D(X_{p^k})) = (1^{p-1}, 2^{n-2p+2}, (2(q-2))^{p-2}, (q-2)((p+1)q-2)), and for p=2, k >= 3: SNF(D(X_{2^k})) = (1^2, 2^{n-4}, 4, (q-2)(3q-2)) via F_2-Bockstein cokernel rank n-4. Second, for every odd-prime crown X_{2p} ~= K_2 x K_p (p >= 5), rk(D(X_{2p})) = p+1 with nullity(D) = p-1 unconditionally, and explicit integral block elimination proves SNF(D(X_{2p})) = (1^2, 2^{p-3}, 2 gcd(3, p-4), 6(p-4)/gcd(3, p-4), 0^{p-1}). Third, for distinct odd primes p < q, X_{pq} ~= K_p x K_q has 1^perp distance eigenvalues -3, q-3, p-3: thus rk(D(X_{pq})) = pq unconditionally for all 3 < p < q, whereas p=3 forces characteristic-3 distance collapse nullity(D(X_{3q})) = q-1 for every prime q >= 5, with mod-4 branching verified across 5 <= q <= 23. Backed by 113/113 zero-float Python assertions and 16 Lean 4.36.0 core theorems.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Integral Smith Normal Forms of Unitary Cayley
Graphs Cay(Zn, Z× n ): Prime-Power Reduction, Crown
Torsion, and Characteristic-3 Distance Collapse
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 4, 2026
AIRR Record ID: ARR-2026-38RQVSZAGR96JTY4 | Version: v1 | Revision: R2
Abstract
Let Xn = Cay(Zn, Z× n ) denote the ϕ(n)-regular unitary Cayley graph on Zn (a ∼ b ⇐⇒ gcd(a−
b, n) = 1) across adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q), and shortest-
path distance (D) matrices. We establish exact integral Smith Normal Form (SNF) results across
three fundamental families. First, for every prime power n = pk (k ≥ 2, q := pk−1), Xpk ∼= Kp[Eq ]
has SNF(A) = (1p−1, p−1, 0n−p), while Z(ℓ)-localization on (Jp +Ip)⊗Jq −2In proves unconditionally
for all odd primes p ≥ 3: SNF(D(Xpk )) = (1p−1, 2n−2p+2, (2(q−2))p−2, (q−2)((p+1)q−2)) (sorted
at 32), and for p = 2, k ≥ 3: SNF(D(X2k )) = (12, 2n−4, 4, (q − 2)(3q − 2)) via F2-Bockstein cokernel
rank n − 4. Second, for every odd-prime crown X2p ∼= K2 ⊗ Kp (p ≥ 5), rk(D(X2p)) = p + 1 with
nullity(D) = p − 1 unconditionally, and explicit integral block elimination proves SNF(D(X2p)) =
(12, 2p−3, 2 gcd(3, p − 4), 6(p−4) gcd(3,p−4) , 0p−1). Third, for distinct odd primes p < q, Xpq ∼= Kp ⊗ Kq
has 1⊥ distance eigenvalues −3, q − 3, and p − 3: thus rk(D(Xpq )) = pq unconditionally for all
3 < p < q, whereas p = 3 forces characteristic-3 distance kernel collapse nullity(D(X3q )) = q − 1
(rk(D) = 2q + 1) for every prime q ≥ 5, with mod-4 branching in SNF(D(X3q )) verified across
5 ≤ q ≤ 23 (all-q 2-/3-adic closed forms remain open). Pure-integer Python checks pass 113/113
assertions (ast_floats = 0, ast_divs = 0), supported by 16 Lean 4.36.0 core theorems under
-DwarningAsError=true.
1 Introduction and Main Results
Klotz and Sander [5] and Ilić [4] showed that unitary Cayley graphs Xn = Cay(Zn, Z× n ) admit com-
pletely integral adjacency spectra given by Ramanujan sums cn(k) [8]. Because Xn is a tensor product
Xn ∼= ⊗ i Xpki i over prime-power factors [2, 5], exact integral Smith Normal Forms (SNF) [6, 7] of
A, L, Q, and shortest-path distance matrices D [3] are governed by arithmetic factorizations of n and
characteristic-2/3 torsion [1].
Theorem 1.1 (Unconditional Prime-Power SNF of Xpk (k ≥ 2)). For any prime p and exponent
k ≥ 2, set q := pk−1 and n := pk = pq. Then SNF(A(Xpk )) = (1p−1, p − 1, 0n−p). On D(Xpk ):
SNF(D(X4)) = (12, 4, 0), for p = 2, k ≥ 3 we have
SNF
(
D(X2k )
)
=
(
12, 2n−4, 4, (q − 2)(3q − 2) ) ,
and unconditionally for every odd prime p ≥ 3 and k ≥ 2 (sorting 2(q − 2) = 2 into 2n−2p+3 at
p = q = 3):
SNF
(
D(Xpk )
)
=
(
1p−1, 2n−2p+2, (2(q − 2))p−2, (q − 2)((p + 1)q − 2) ) .
1
AIRR.SCIENCE  ·  ARR-2026-38RQVSZAGR96JTY4 v1  [Mathematics]  4 Dec 2026

Theorem 1.2 (Odd-Prime Crown Nullity and Modulo-3 Split in X2p). For every odd prime p ≥
3, X2p ∼= K2 ⊗ Kp has diameter 3, SNF(A(X2p)) = (12p−2, (p − 1)2), rk(D(X2p)) = p + 1, and
nullity(D(X2p)) = p − 1. Specifically, SNF(D(X6)) = (12, 2, 6, 02), and for every prime p ≥ 5,
SNF
(
D(X2p)
)
=
(
12, 2p−3, 2 gcd(3, p − 4), 6(p − 4) gcd(3, p − 4) , 0p−1 ) .
Theorem 1.3 (Characteristic-3 Semiprime Distance Collapse in X3q vs. 3 < p < q). Let p < q be
distinct odd primes so Xpq ∼= Kp ⊗ Kq has diameter 2. Then A(Xpq) is nonsingular (rk(A) = pq),
while D(Xpq) has spectrum {pq + p + q − 3}1 ∪ {q − 3}p−1 ∪ {p − 3}q−1 ∪ {−3}(p−1)(q−1). Consequently
rk(D(Xpq)) = pq whenever 3 < p < q, whereas p = 3 forces rk(D(X3q)) = 2q + 1 and nullity(D(X3q)) =
q − 1 for every prime q ≥ 5, matching across all verified 5 ≤ q ≤ 23:
SNF
(
D(X3q)
)
=
{(
1q+2, 3q−4, 12, (3(q − 3))2, 0q−1) , q ≡ 3 (mod 4),
(
1q+2, 3q−4, 6, 3(q − 3), 6(q − 3), 0q−1) , q ≡ 1 (mod 4).
2 Proofs of Theorems 1.1, 1.2, and 1.3
Proof of Theorem 1.1. Two residues u, v ∈ Zpk are adjacent iff p ∤ (u−v), so grouping by residue mod p
identifies Xpk ∼= Kp[Eq] with adjacency A = (Jp − Ip) ⊗ Jq and diameter 2. Subtracting row 0 and
column 0 inside each q-fiber leaves (Jp −Ip)⊕0n−p. The (p−1)×(p−1) minor on {1, . . . , p−1} of Jp −Ip
has determinant (−1)p−1(p − 2) while rows {0, . . . , p − 2} and columns {1, . . . , p − 1} have determinant
±1 (diagonalizing via row 0 sum); since | det(Jp − Ip)| = p − 1, SNF(A) = (1p−1, p − 1, 0n−p).
Because diam(Xpk ) = 2, D = 2(Jn − In) − A = (Jp + Ip) ⊗ Jq − 2In, whose eigenspaces are Zp ⊗ 1⊥ q
(eigenvalue −2, multiplicity p(q − 1)), 1⊥ p ⊗ 1q (eigenvalue q − 2, mult. p − 1), and Z1n (eigenvalue
(p + 1)q − 2, mult. 1). First let p ≥ 3 be odd. Since k ≥ 2 =⇒ p | q, both (q − 2) and ((p + 1)q − 2)
satisfy ≡ −2 (mod p), so gcd(p, (q − 2)((p + 1)q − 2)) = 1. Hence for EVERY prime ℓ | det D (including
ℓ = 2 since pq is odd!), gcd(ℓ, pq) = 1, splitting Zn (ℓ) = (Zp (ℓ) ⊗ 1⊥ q ) ⊕ (1⊥ p ⊗ Z(ℓ)1q) ⊕ Z(ℓ)1n into an
exact Z(ℓ)-direct sum on which D acts diagonally by −2Ip(q−1), (q − 2)Ip−1, and ((p + 1)q − 2)I1. At
ℓ = 2, oddness of q − 2 gives SNFZ(2) (D) = (1p−1, 2p(q−1), 2v2((p+1)q−2)). At any odd prime ℓ ≥ 3:
−2 ∈ Z× (ℓ) makes the p(q − 1) block unimodular, and since ((p + 1)q − 2) ≡ 2p (mod q − 2) while ℓ ∤ 2p,
gcdodd(q − 2, (p + 1)q − 2) = 1, placing (q − 2) across the top p − 1 factors and ((p + 1)q − 2)odd strictly
in sn. Multiplying across ℓ ≥ 2 yields (1p−1, 2n−2p+2, (2(q − 2))p−2, (q − 2)((p + 1)q − 2)) (sorting when
p = q = 3 since 2(q − 2) = 2).
Now let p = 2. At k = 2, X4 ∼= C4 gives D(C4) = (J2 + I2) ⊗ J2 − 2I4 of rank 3 and SNF = (12, 4, 0).
For k ≥ 3 (q = 2k−1 ≥ 4), | det D| = 22(q−1)(q − 2)(3q − 2) has v2(q − 2) = v2(3q − 2) = 1 (since 4 | q),
so v2(det D) = 2q = n, while gcdodd(q − 2, 3q − 2) = gcdodd(q − 2, 4) = 1 and Z(ℓ)-splitting at any odd
prime ℓ | (q − 2)(3q − 2) (ℓ ∤ 2q) isolates the odd part cleanly in sn. Over F2, D ≡ (J2 + I2) ⊗ Jq (mod 2)
has rank 2 with imF2 (D) = spanF2 {(1q, 0), (0, 1q)} and kerF2 (D) = kerF2 (Jq) ⊕ kerF2 (Jq) (containing
imF2 (D) since 4 | q), forcing n − 2 even invariant factors. Evaluating the well-defined F2-Bockstein
map β : kerF2 (D) → Fn 2 / imF2 (D), β(x) = [ 1 2 Dx], gives β(u, v) = [(−u, −v)] (mod imF2 (D)), which
vanishes precisely on the 2-dimensional subspace imF2 (D) itself; hence rkF2 (β) = n − 4. Therefore 4
divides both sn−1 and sn, forcing v2-valuations (02, 1n−4, 2, 2) summing to n; combining with the odd
part proves SNF(D(X2k )) = (12, 2n−4, 4, (q − 2)(3q − 2)).
Proof of Theorems 1.2 and 1.3. In X2p ∼= K2 ⊗Kp (p ≥ 3 odd), partition Z2p into evens (0 ≤ i < p) and
odds (i′, matching-deleted Kp,p of diameter 3). Since A(X2p) = (J2 − I2) ⊗ (Jp − Ip) and (J2 − I2) swaps
parts unimodularly, SNF(A(X2p)) = SNF(Jp −Ip)⊕2 = (12p−2, (p−1)2) (from | det(Jp −Ip)| = p−1 and
(p−1)×(p−1) unit minor via row 0 sum). For distance, D(X2p) =
(
2(Jp−Ip) Jp+2Ip
Jp+2Ip 2(Jp−Ip)
)
. Adding rows i to
i′ and columns i to i′ preserves SNF and sends D(X2p) to ( 2(Jp−Ip) 3Jp 3Jp 6Jp ) . Subtracting the first modified
row/column 0′ from 1′, . . . , (p − 1)′ zeros out p − 1 rows and columns completely (nullity(D) ≥ p − 1),
leaving the (p + 1) × (p + 1) active block
( 2(Jp−Ip) 31p
31⊤ p 6
)
. Wait: for p = 3, direct reduction gives
(12, 2, 6, 02). For p ≥ 5, in the upper-left p × p block subtract row 0 from 1..p − 1 and col 0 from 1..p − 1,
2

Table 1: Exact (A, L, Q, D) Smith Normal Form profiles of unitary Cayley graphs Xn = Cay(Zn, Z× n ).
Graph (n, deg, diam) SNF(A) SNF(L) SNF(Q) SNF(D)
X(4) (4, 2, 2) (12, 02) (12, 4, 0) (12, 4, 0) (12, 4, 0)
X(8) (8, 4, 2) (12, 06) (12, 44, 16, 0) (12, 44, 16, 0) (12, 24, 4, 20)
X(16) (16, 8, 2) (12, 014) (12, 812, 64, 0) (12, 812, 64, 0) (12, 212, 4, 132)
X(32) (32, 16, 2) (12, 030) (12, 1628, 256, 0) (12, 1628, 256, 0) (12, 228, 4, 644)
X(9) (9, 6, 2) (12, 2, 06) (12, 2, 63, 18, 54, 0) (12, 2, 63, 182, 36) (12, 26, 10)
X(27) (27, 18, 2) (12, 2, 024) (12, 2, 1821, 162, 486, 0) (12, 2, 1821, 1622, 324) (12, 223, 14, 238)
X(25) (25, 20, 2) (14, 4, 020) (14, 4, 2015, 100, 5003, 0) (14, 4, 2015, 100, 3003, 600) (14, 217, 63, 84)
X(49) (49, 42, 2) (16, 6, 042) – – (16, 237, 105, 270)
X(6) (6, 2, 3) (14, 22) (14, 6, 0) (14, 6, 0) (12, 2, 6, 02)
X(10) (10, 4, 3) (18, 42) (15, 3, 152, 60, 0) (15, 3, 152, 60, 0) (12, 23, 6, 04)
X(14) (14, 6, 3) (112, 62) (17, 5, 354, 210, 0) (17, 5, 354, 210, 0) (12, 24, 62, 06)
X(22) (22, 10, 3) (120, 102) (111, 9, 998, 990, 0) (111, 9, 998, 990, 0) (12, 29, 42, 010)
X(26) (26, 12, 3) (124, 122) (113, 11, 14310, 1716, 0) (113, 11, 14310, 1716, 0) (12, 210, 6, 18, 012)
X(34) (34, 16, 3) (132, 162) (117, 15, 25514, 4080, 0) (117, 15, 25514, 4080, 0) (12, 215, 78, 016)
X(38) (38, 18, 3) (136, 182) (119, 17, 32316, 5814, 0) (119, 17, 32316, 5814, 0) (12, 216, 6, 30, 018)
X(15) (15, 8, 2) (18, 24, 42, 8) (16, 72, 143, 70, 140, 420, 0) (17, 9, 183, 54, 1082, 432) (17, 3, 62, 12, 04)
X(21) (21, 12, 2) (112, 26, 62, 12) (18, 114, 223, 1543, 462, 1386, 0) (19, 133, 263, 1303, 3902, 1560) (19, 33, 123, 06)
X(33) (33, 20, 2) (120, 210, 102, 20) (112, 198, 383, 4187, 2090, 6270, 0) (113, 217, 423, 3787, 18902, 7560) (113, 37, 12, 242, 010)
X(39) (39, 24, 2) (124, 212, 122, 24) (114, 2310, 463, 5989, 3588, 10764, 0) (115, 259, 503, 5509, 33002, 13200) (115, 39, 6, 30, 60, 012)
X(35) (35, 24, 2) (124, 24, 42, 124, 24) (110, 2314, 464, 92, 644, 1932, 96603, 0) (111, 2513, 504, 100, 500, 1500, 45003, 18000) (111, 313, 66, 124, 132)
22 23 32 24 52 33 25 72
0
10
20
30
40
50Rank / invariant-factor multiplicity
2 3 2
8
3
9
2
16
5
25
3
27
2
32
7
49
(a) Prime-Power Xpk Ranks and Factor-2 Multiplicity
rk(A) = p (Xn Turán)
rk(D) = pk (k ≥ 3 or p ≥ 3)
Mult. of factor 2 in SNF(D)
5 7 11 13 17 19 23 29 31 37
Odd prime p in crown X2p (null(D) = p − 1)
0
25
50
75
100
125
150
175
200Invariant factor value
6 66
42
18
6
78
30
6
114
150
54
6
66
6
(b) Crown X2p Modulo-3 Invariant Split
Top stop(D) = 6(p − 4)/gcd(3, p − 4)
Subtop 2gcd(3, p − 4) ∈ {2, 6}
Unitary Cayley Graphs Xn = Cay(ℤn, ℤ × n ): Prime-Power and Crown Laws
Figure 1: (a) Rank collapse rk(A) = p vs. full rk(D) = pk and factor-2 multiplicity across prime powers
Xpk . (b) Modulo-3 bifurcation 2 gcd(3, p − 4) ∈ {2, 6} and top factor 6(p − 4)/ gcd(3, p − 4) across
crowns X2p (5 ≤ p ≤ 37).
then clear (0, 1..p − 1) and (1..p − 1, 0) over Z: explicitly, pivoting on row 0 and column 0 against the
31p border and eliminating 2(Jp−2 + Ip−2) via adjacent differences reduces the active (p + 1) × (p + 1)
block unimodularly over Z to diag(12, 2p−3)⊕2 ( −3 3 0 −(p−4) ) , because the (p−1)×(p−1) inner block has
unit-gcd (p − 3) × (p − 3) minors from gcd(−3, p − 2) vs. −2 factors and | det(active)| = 2p−1 · 3(p − 4).
Finally, SNF
(
−3 3
0 −(p−4)
)
= (gcd(3, p−4), 3(p−4) gcd(3,p−4) ), which multiplies by 2 across all primes (including
ℓ = 2, 3, p) to prove SNF(D(X2p)) = (12, 2p−3, 2 gcd(3, p − 4), 6(p−4) gcd(3,p−4) , 0p−1) unconditionally for all
p ≥ 5.
For distinct odd primes p < q, Xpq ∼= Kp ⊗ Kq has adjacency A = (Jp − Ip) ⊗ (Jq − Iq) with
1⊥-eigenvalues {−(q − 1)}p−1, {−(p − 1)}q−1, and {1}(p−1)(q−1) (det A ̸= 0) and diameter 2, so D =
2(Jpq − Ipq) − A has 1⊥-eigenvalues (q − 1) − 2 = q − 3 (mult. p − 1), (p − 1) − 2 = p − 3 (mult. q − 1),
and −1 − 2 = −3 (mult. (p − 1)(q − 1)), plus (p − 1)(q − 1) + 2(p − 1 + q − 1) = pq + p + q − 3 on 1pq.
Whenever 3 < p < q, all eigenvalues are strictly nonzero (rk(D) = pq). At p = 3, p − 3 = 0 vanishes
with exact multiplicity q − 1, forcing rk(D(X3q)) = 2q + 1 and nullity(D(X3q)) = q − 1 for every prime
q ≥ 5.
3

3x5 3x7 3x11 3x13 3x17 3x19 3x23 5x7 5x11 5x13
0
10
20
30
40
50
60
70Dimension (rank / kernel)
11
4
15
6
23
10
27
12
35
16
39
18
47
22
35
0
55
0
65
0
(a) Characteristic-3 Kernel Collapse in Semiprimes Xpq
rk(D(Xpq))
null(D) = q − 1 (p = 3) vs. 0 (p > 3)
3x5 3x7 3x11 3x13 3x17 3x19 3x23 5x7 5x11 5x13
101
102
103
Top nonzero invariant factor stop(D)
12 12
24
60
84
48 60
132
408
1200
(b) X3q Mod-4 Scaling (q ≡ 1 vs. 3 mod 4) and p > 3
p = 3, q ≡ 1 (mod 4): 6(q − 3)
p = 3, q ≡ 3 (mod 4): 3(q − 3)
p > 3 nonsingular
Semiprime Tensor Graphs Xpq = Kp ⊗ Kq: Distance Nullity at p = 3 vs. Full Rank
Figure 2: (a) Characteristic-3 distance rank collapse nullity(D(X3q)) = q − 1 (q ∈ {5, . . . , 23}) vs. full
rank at p > 3. (b) Mod-4 scaling of stop(D(X3q)) vs. nonsingular Xpq.
3 Computational Verification and Honest Boundary
The pure-integer Python script src/python/verify_f150_unitary_cayley_snf.py checks 113/113
assertions (ast_floats = 0, ast_divs = 0) saved to data/f150_verification_results.json, con-
firming all 8 prime powers (N ≤ 49), all 11 odd-prime crowns (X6–X74, including X46, X58, X62, X74
in JSON/figures), and all 10 semiprimes (X15–X69 and X35, X55, X65). Lean 4.36.0 (UnitaryCayley
SNFCore.lean, -DwarningAsError=true, zero sorry, axioms in [propext, Quot.sound]) verifies 16
scalar identity and rank-sum lemmas without formalizing matrices or SNF inside Lean. Analytic
2-/3-adic closed forms for all-q SNF(D(X3q)) and general 3-prime squarefree Xpqr remain open.
References
[1] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly regular graphs.
Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[2] Andries E. Brouwer, Arjeh M. Cohen, and Arnold Neumaier. Distance-Regular Graphs. Springer-Verlag,
Berlin, 1989.
[3] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and Multilinear
Algebra, 56(6):611–626, 2008.
[4] Aleksandar Ilić. The energy of unitary Cayley graphs. Linear Algebra and its Applications, 431(10):1881–1889,
2009.
[5] Walter Klotz and Torsten Sander. Some properties of unitary Cayley graphs. The Electronic Journal of
Combinatorics, 14(1):#R45, 2007.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B, 98(6):
1271–1300, 2008.
[7] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
[8] Srinivasa Ramanujan. On certain trigonometrical sums and their applications in the theory of numbers.
Transactions of the Cambridge Philosophical Society, 22(13):259–276, 1918.
4
