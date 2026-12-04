# Universal Hadamard Graph Invariant-Factor Halving, Sylvester Binomial Laws, and Order-16 Cospectral Switching Separation

- **AIRR ID:** `ARR-2026-6HKYF8VKHX9RN8YB` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

Let Gamma(H_n) denote the n-regular bipartite diameter-4 Hadamard graph on N = 4n vertices associated with an n x n Hadamard matrix H_n (n == 0 mod 4 or n=2), with A = [0, B_n; B_n^T, 0], L = nI - A, Q = nI + A, and shortest-path distance matrix D. First, for every even-order H_n with SNF(H_n) = (1, h_2, ..., h_n), we prove constructively that 2 | h_i (i >= 2), SNF(B_n) = (1^2, h_2/2, ..., h_n/2, 0^{n-1}), and SNF(A(Gamma(H_n))) = SNF(B_n (+) B_n), pinning rank 2n+2 universally. Second, for Sylvester matrices H_{2^k}, SNF(A) satisfies (1^6, 0^2) at k=1 and the exact shifted binomial 2-power law (1^{2k+4}, ((2^{j-1})^{2 C(k,j)})_{j=2}^k, 0^{2^{k+1}-2}) for all k >= 2 (verified through k=5, N=128). Third, twisting by circulant R_tw strictly separates cospectral order-64 DRGs Gamma(H_16^Syl) and Gamma(H_16^tw) across A and L, Paley P_12 and P_20 inject odd-prime divisors with rk_q(L) = rk_q(A) <= n+2 (equality iff q || n), and Bose-Mesner eigenvalues prove rk(D)=5 at Q_4 versus rk(D)=2n+1 for all even n != 4. Backed by 53/53 pure-integer Python assertions through N=128 and 16 Lean 4.36.0 core theorems.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Hadamard Graph Invariant-Factor Halving,
Sylvester Binomial Laws, and Order-16 Cospectral
Switching Separation
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 4, 2026
AIRR Record ID: ARR-2026-6HKYF8VKHX9RN8YB | Version: v1
Abstract
Let Γ(Hn) denote the n-regular bipartite diameter-4 Hadamard graph on N = 4n vertices
associated with an n × n Hadamard matrix Hn ∈{±1}n×n (n ≡ 0 (mod 4) or n = 2), with
adjacency matrix A =
( 0 Bn
B⊤ n 0
)
, combinatorial Laplacian L = nIN − A, signless Laplacian
Q = nIN + A, and shortest-path distance matrix D. We establish three integral Smith Normal
Form (SNF) results over Z. First, for every even-order Hadamard matrix Hn with SNF(Hn) =
(1, h2, . . . , hn), we prove constructively via unimodular block elimination that 2 | hi for all i ≥ 2
and
SNF(Bn) =
(
12, h2/2, . . . , hn/2, 0n−1) , SNF(A(Γ(Hn))) = SNF(Bn ⊕ Bn),
pinning rk(A(Γ(Hn))) = 2n + 2 universally (doubling each nonzero invariant-factor multiplic-
ity). Second, for Sylvester matrices H2k (SNF(H2k ) = ((2j )(k j ))k j=0), adjacency SNF(A) satisfies
(16, 02) at k = 1 and the exact shifted binomial 2-power law (12k+4, ((2j−1)2(k j ))k j=2, 02k+1 −2) for
all k ≥ 2 (verified up to k = 5, N = 128). Third, across order-16 non-isomorphic Hadamard
matrices of identical intersection array {16, 15, 8, 1; 1, 8, 15, 16} and real spectra, 4 × 4 conference
twisting by Rtw strictly separates Γ(H Syl 16 ) (SNF(A) = (112, 212, 48, 82, 030)) from Γ(H tw 16 ) ((114,
28, 410, 82, 030)) across both A and L, whereas bipartite parity switching yields SNF(L) = SNF(Q)
universally, Paley Type-I matrices P12 and P20 (N ≤ 80) inject odd-prime divisors 3 and 5 via
L ≡−A (mod n) (rkq (L) = rkq (A) ≤ n + 2, with equality for q ∥ n), and the exact Bose–Mesner
distance spectrum {8n1, (2√n − 4)n, (−2√n − 4)n, 02n−1} proves rk(D) = 5 at Q4 = Γ(H4)
and rk(D) = 2n + 1 for every even n ̸= 4 (including n = 2 and n ∈ {8, 12, 16, 20}). Pure-
integer Python checks pass 53/53 assertions through N = 80 plus (H32, B32, A(Γ(H32))) at
N = 128 (ast_floats = 0, ast_divs = 0), supported by 16 Lean 4.36.0 core theorems under
-DwarningAsError=true.
1 Introduction and Main Results
Hadamard graphs Γ(Hn) on N = 4n vertices [1] provide canonical n-regular bipartite distance-
regular antipodal covers of diameter 4 with intersection array {n, n − 1, n/2, 1; 1, n/2, n − 1, n},
subsuming the hypercube Q4 = Γ(H4) at n = 4 and families constructed from Sylvester Kronecker
powers [8], Paley quadratic-residue constructions [7], and Hall’s five non-equivalent classes at or-
der 16 [2]. Because every order-n Hadamard graph shares identical real spectra {±n1, ±√n n, 02n−2}
regardless of equivalence class, integral Smith Normal Forms (SNF) [3–6] furnish natural arithmetic
discriminators over Z. Here SNF(M ) denotes the diagonal invariant factors s1 | s2 |···| srk followed
by zeros.
1
AIRR.SCIENCE  ·  ARR-2026-6HKYF8VKHX9RN8YB v1  [Mathematics]  4 Dec 2026

Theorem 1.1 (Universal Hadamard Half-Trace Equivalence). For any even-order Hadamard matrix
Hn ∈{±1}n×n (HnH ⊤ n = nIn) normalized with row 0 and column 0 equal to +1n, let SNF(Hn) =
(1, h2, . . . , hn). Then 2 | hi for all i ≥ 2, the biadjacency block Bn =
(
P+ P−
P− P+
)
(P+ − P− = Hn,
P+ + P− = Jn) has rk(Bn) = n + 1 and exact Smith Normal Form
SNF(Bn) =
(
12, h2/2, . . . , hn/2, 0n−1) ,
and consequently SNF(A(Γ(Hn))) = SNF(Bn ⊕ Bn) = (14, (h2/2)2, . . . , (hn/2)2, 02n−2) of universal
rank rk(A) = 2n + 2 (nullity(A) = 2n − 2).
Theorem 1.2 (Sylvester Binomial Law vs. Order-16 Switching Split). For Sylvester matrices H2k =( 1 1
1 −1
)⊗k, SNF(H2k ) has (2j )(k j ) (0 ≤ j ≤ k), so Theorem 1.1 gives SNF(A(Γ(H2))) = (16, 02) at
k = 1 and SNF(A(Γ(H2k ))) =
(
12k+4, ((2j−1)2(k j ))k j=2, 02k+1−2) for all k ≥ 2 (verified directly for
k ∈{1..5}, N ≤ 128). Conversely, replacing the fourth block row (1, −1, −1, 1) ⊗ H4 of H Syl 16 by
(1, −1, −1, 1) ⊗ Rtw with circulant ±1 Hadamard block
Rtw :=
( 1 −1 1 1
1 1 −1 1
1 1 1 −1
−1 1 1 1
)
(normalized by negating row 15) defines Hall-class twisted H tw 16 and shifts SNF(H16) from (1, 24, 46, 84, 16)
to (1, 25, 44, 85, 16), separating the cospectral order-64 graphs Γ(H Syl 16 ) and Γ(H tw 16 ) across both A and
L.
Theorem 1.3 (Universal L–Q Equivalence, Paley Torsion Transfer, and All-n Distance Rank). For
every even-order Hadamard graph Γ(Hn): (i) bipartite parity conjugation gives SNF(L) = SNF(Q)
unconditionally; (ii) for any odd prime q | n, L ≡−A (mod q) forces q-torsion from A directly into
L (realized at P12, q = 3 and P20, q = 5 [5]); and (iii) the distance matrix D(Γ(Hn)) has exact
eigenvalues {8n1, (2√n − 4)n, (−2√n − 4)n, 02n−1}, yielding rk(D) = 5 uniquely at n = 4 (Q4) and
rk(D) = 2n + 1 for every even n ̸= 4 (verified across n ∈{2, 4, 8, 12, 16, 20}).
2 Unimodular Proofs of Theorems 1.1–1.3
Proof of Theorem 1.1. Ordering vertices of Γ(Hn) into its two 2n-vertex bipartition parts gives
A(Γ(Hn)) =
( 0 Bn
B⊤ n 0
)
=
(
0 I2n
I2n 0
)(
B⊤ n 0
0 Bn
)
. Since the swap matrix has determinant ±1 and Bn
is integer-equivalent to B⊤ n , SNF(A) = SNF(Bn ⊕ Bn), doubling the multiplicity of each nonzero
factor and appending 2n − 2 zeros.
For Bn =
(
P+ P−
P− P+
)
, notice P+ + P− = Jn and P+ − P− = Hn (2P− = Jn − Hn). Subtract the
left n columns from the right n columns (Cn+j ← Cn+j − Cj ), turning Bn into
(
P+ −Hn
P− Hn
)
. Next
add the bottom n rows to the top n rows (Ri ← Ri + Rn+i), yielding
Bn ∼Z
( Jn 0
P− Hn
)
.
Since Hn is normalized in hypothesis with row 0 and column 0 equal to +1n (achievable prior to
forming Bn via row/column sign flips on Hn), P− = 1 2 (Jn − Hn) ∈{0, 1}n×n vanishes identically on
row 0 and column 0. Subtract row 0 of the top block from rows 1, . . . , n − 1 (clearing those n − 1
rows to zero, yielding 0n−1 in SNF(Bn)), and subtract column 0 from columns 1, . . . , n − 1 (turning
row 0 into (1, 0, . . . , 0 | 0) without changing P−, since column 0 of P− is 0). Deleting the isolated
pivot row 0/col 0 (1) leaves the (n) × (2n − 1) active submatrix
(
~P− 1n ~Hcols
)
of rows n..2n − 1,
where ~P− denotes columns 1..n − 1 of P− (n − 1 columns), 1n is column n (Hn[:, 0]), and ~Hcols is
columns 1..n − 1 of Hn (n − 1 columns). Because row n of ~P− is 0 and row n of 1n is 1, for each
2

Table 1: Exact integer SNF profiles across Hadamard matrices Hn and graphs Γ(Hn) (N = 4n ≤ 80).
Matrix (N ) SNF(H) SNF(A) SNF(L=Q) SNF(D)
S2 (8) (1, 2) (16, 02) (16, 8, 0) (12, 22, 8, 03)
S4 (16) (1, 22, 4) (18, 22, 06) (18, 22, 8, 243, 96, 0) (12, 22, 8, 011)
S8 (32) (1, 23, 43, 8) (110, 26, 42, 014) (110, 26, 42, 165, 1127, 896, 0) (12, 212, 42, 8, 015)
P12 (48) (1, 25, 65, 12) (114, 310, 62, 022) (114, 310, 62, 249, 26411, 3168, 0) (12, 210, 410, 83, 023)
S16 (64) (1, 24, 46, 84, 16) (112, 212, 48, 82, 030) (112, 212, 48, 82, 3213, 48015, 7680, 0) (12, 215, 613, 122, 24, 031)
H tw 16 (64) (1, 25, 44, 85, 16) (114, 28, 410, 82, 030) (114, 28, 410, 82, 3213, 48015, 7680, 0) (12, 215, 613, 122, 24, 031)
P20 (80) (1, 29, 109, 20) (122, 518, 102, 038) (122, 518, 102, 4017, 76019, 15200, 0) (12, 218, 819, 162, 039)
j ∈{1, . . . , n − 1}, replacing right column n + j by Cn+j + 2Cj adds 2 ~P− + ~Hcols = Jn,n−1, turning
columns n + 1 . . . 2n − 1 identically into 1n. Subtracting column n (1n) clears those trailing n − 1
columns to zero, and then subtracting row n from rows n + 1 . . . 2n − 1 clears column n below row n
without altering ˆP− (since row n of ~P− is zero). Isolating row n/col n (a second unit pivot 1) reduces
Bn unimodularly over Z to
Bn ∼Z 1 ⊕ 1 ⊕ ˆP− ⊕ 0n−1,
where ˆP− ∈ {0, 1}(n−1)×(n−1) is the (n − 1) × (n − 1) lower-right block of P−. Meanwhile, in
Hn =
( 1 1⊤ n−1
1n−1 ˆH
)
, subtracting row 0 from rows 1..n − 1 and column 0 from columns 1..n − 1 yields
Hn ∼Z 1 ⊕ ( ˆH − Jn−1) = 1 ⊕ (−2 ˆP−). Since ˆP− has full rank n − 1 (as | det Hn| = nn/2 ̸= 0), scaling
by −2 proves 2 | hi for 2 ≤ i ≤ n and SNF( ˆP−) = (h2/2, . . . , hn/2) identically!
Proof of Theorem 1.2. Since H2 =
( 1 1
1 −1
)
∼Z diag(1, 2), the tensor identity SNF(M ⊗ N ) =
SNF(M ) ⊗ SNF(N ) [6] yields SNF(H2k ) = diag(1, 2)⊗k = ((2j )(k j ))k j=0 inductively. Applying Theo-
rem 1.1 adds two copies of 1 to (h2/2, . . . , h2k /2) (splitting 2(k 1) → 1(k 1)), giving 2 + k unit factors
in B2k and 2k + 4 unit factors in A(Γ(H2k )) (for k ≥ 2, leaving factors (2j−1)2(k j ) for 2 ≤ j ≤ k; at
k = 1, only 16 and 02 occur). Normalized H tw 16 uses Rtw above and is verified directly in Table 1.
Proof of Theorem 1.3. For (i), setting J± = diag(I2n, −I2n) ∈ GLN (Z) conjugates J±AJ± = −A,
hence J±LJ± = nIN + A = Q, establishing SNF(L) = SNF(Q) for all even n. For (ii), when
odd prime q | n, HnH ⊤ n = nIn ≡ 0 (mod q) forces every column of Hn to be self-orthogonal
over Fq, so rkq(Hn) ≤ n/2 and Theorem 1.1 gives rkq(Bn) = 1 + 1 + (rkq(Hn) − 1) ≤ n/2 + 1,
whence rkq(A) ≤ n + 2 (with equality rkq(A) = n + 2 whenever q ∥ n, since | det Hn| = nn/2 =⇒
vq(det Hn) = n/2 =⇒ rkq(Hn) = n/2). Reducing L = nIN − A ≡−A (mod q) yields rkq(L) =
rkq(A) ≤ n + 2, transferring exact q-divisibility multiplicity (factors divisible by q) from A directly
into L (realized with equality at P12, q = 3 and P20, q = 5 [5], whereas q2 | n allows strict
inequality rkq < n + 2). For (iii), let A0, A1, A2, A3, A4 denote the Bose–Mesner distance matrices
of Γ(Hn) [1] with D = A1 + 2A2 + 3A3 + 4A4. First, D1N = (n + 2(2n − 2) + 3n + 4)1N = 8n1N .
Second, the (2n − 2)-dimensional 0-eigenspace of A1 together with the alternating vector 1L − 1R
(A1v = −nv, A2v = (2n − 2)v, A3v = −nv, A4v = v) spans a (2n − 1)-dimensional subspace on
which A4 = +I and A0 + A2 + A4 = Jpart = 0 on ker(A1) ⊥ 1L,R, so A2v = −2v, A3v = −A1v = 0,
and Dv = (0 − 4 + 0 + 4)v = 0. Third, on the two n-dimensional ±√n eigenspaces of A1 (⊥ 1L,R),
antipodal involution satisfies A4 = −I (whence A2 = −(I + A4) = 0 and A3 = A4A1 = −A1), giving
Dv = (A1 − 3A1 − 4I)v = (−2A1 − 4I)v = (∓2√n − 4)v. The eigenvalue 2√n − 4 vanishes if and
only if n = 4 (Q4, yielding nullity 7 + 4 = 11 and rk(D) = 5), whereas for every even n ̸= 4 all 2n + 1
non-zero eigenvalues survive, forcing rk(D) = 2n + 1 unconditionally.
3 Computational Verification and Honest Boundary
• Pure-integer verification: Python verifier
src/python/verify_f144_hadamard_sylvester_paley_snf.py
passes 53/53 exact assertions (ast_floats = 0, ast_divs = 0) and saves
3

S2 S4 S8 P12 S16 P20
0
20
40
60
80Dimension / exact rank
8 6 5
16
10
5
32
18 17
48
26 25
64
34 33
80
42 41
(a) Exact A and D Rank Laws (N ≤ 80)
Order N = 4n
rk(A) = 2n + 2
rk(D) (5 at Q4, 2n + 1 for even n ≠ 4)
20 21 22 23 24 25
0
2
4
6
8
10
12
Multiplicity in SNF(H2k)
1 1
4
5
6
10
4
10
1
5
1
(b) Exact Binomial 2-Power Law in Sylvester H2k
H16 (k = 4): ( 4 j )
H32 (k = 5): ( 5 j )
Hadamard Graph Bijection SNF(Bn) Halving and Sylvester Binomial Invariants
Figure 1: (a) Universal Hadamard rank rk(A) = 2n + 2 vs. distance rank rk(D) = 5 (Q4) and 2n + 1
(n ∈{2, 8, 12, 16, 20}). (b) Exact binomial invariant multiplicities
(4
j
)
and
(5
j
)
in Sylvester matrices
H16 and H32.
d = 1 d = 2 d = 4 d = 8
0
2
4
6
8
10
12
14
16Multiplicity in SNF(A) and SNF(L)
12
14
12
8 8
10
2 2
(a) Order-16 Cospectral DRG 2-Torsion Split (N = 64)
Sylvester Γ(HSyl 16 )
Twisted Γ(Htw 16)
S2 S4 S8 P12 S16 Htw 16 P20
101
102
103
104
Largest nonzero factor (log scale)
8 8
96
8
896
8
3168
8
7680
24
7680
24
15200
16
(b) Top Laplacian vs. Distance Factor
stop(L = Q)
stop(D)
Non-Isomorphic H16 Class Separation and Bipartite Hadamard Laplacian Scaling
Figure 2: (a) Order-16 cospectral distance-regular splitting Γ(H Syl 16 ) vs. twisted Γ(H tw 16 ) on A and L.
(b) Top finite invariant factors stop(L = Q) and stop(D) across N = 8..80.
data/f144_verification_results.json, confirming HH ⊤ = nIn, Theorem 1.1’s bijection
SNF(Bn) = (12, h2/2, . . . , hn/2, 0n−1), full (A, L, Q, D) profiles through N = 80 (S2..P20), and
direct (H32, B32, A(Γ(H32))) at N = 128.
• Lean 4.36.0 core: File src/lean/HadamardSylvesterPaleySNFCore.lean builds cleanly un-
der -DwarningAsError=true with zero sorry and axioms in [propext, Quot.sound], prov-
ing 16 scalar binomial and partition identities without formalizing Hadamard orthogonality or
matrix SNF in Lean.
• Open scope: Closed-form invariant formulas for general Paley Pp+1 (p ≡ 3 (mod 4)) and all-n
L/D(Γ(Hn)) remain open.
References
[1] Andries E. Brouwer, Arjeh M. Cohen, and Arnold Neumaier. Distance-Regular Graphs. Springer-
Verlag, Berlin, 1989.
[2] Marshall Hall, Jr. Hadamard matrices of order 16. Jet Propulsion Laboratory Research Summary,
36-10, Vol. 1:21–26, 1961.
[3] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
4

S2
(N = 8)
S4
(N = 16)
S8
(N = 32)
P12
(N = 48)
S16
(N = 64)
P20
(N = 80)
0
10
20
30
40
50Invariant count
5
3
5
11
17
15
25
23
33
31
41
39
(a) Half-Order Split (rk = 2n + 1 for even n ≠ 4)
rk(D(Γ(Hn)))
null(D(Γ(Hn)))
S16 (n = 16) P12 (n = 12) P20 (n = 20)
0
2
4
6
8
10
12
14Invariant factor count in Bn
6
11
7
6
11
10
(b) Half-Trace Torsion: 2-Powers vs. Odd Primes (3, 5)
Unit factors m1(Bn)
Non-unit factors (n + 1 − m1)
Metric Rank Collapse and Odd-Prime Paley Torsion Across Hadamard Covers
Figure 3: (a) Distance rank rk(D) = 2n + 1 vs. nullity 2n − 1 across n ∈{2, 8, 12, 16, 20} (Q4 at
n = 4 drops to rk = 5). (b) Comparison of unit vs. non-unit factors in Bn between Sylvester S16
and odd-prime Paley P12, P20.
[4] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[5] T. S. Michael and Walter D. Wallis. Skew-Hadamard matrices and the Smith normal form.
Designs, Codes and Cryptography, 13(2):173–176, 1998.
[6] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
[7] Raymond E. A. C. Paley. On orthogonal matrices. Journal of Mathematics and Physics, 12
(1–4):311–320, 1933.
[8] James Joseph Sylvester. Thoughts on inverse orthogonal matrices, simultaneous sign-successions,
and tessellated pavements in two or more colours, with applications to Newton’s rule, ornamental
tile-work, and the theory of numbers. Philosophical Magazine, 34(232):461–475, 1867.
5
