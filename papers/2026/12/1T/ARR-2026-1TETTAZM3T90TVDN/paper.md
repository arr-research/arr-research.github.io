# Complete Four-Operator Integral Smith Normal Forms of Wheel Graphs W_n = K_1 v C_n and Fan Graphs F_n = K_1 v P_n: Fibonacci-Lucas Alternation, Unitary Critical Groups, and Diameter-2 Parity Laws

- **AIRR ID:** `ARR-2026-1TETTAZM3T90TVDN` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-05

## Abstract

Let W_n = K_1 v C_n denote the (n+1)-vertex wheel graph and F_n = K_1 v P_n the (n+1)-vertex fan graph (n >= 4), two canonical diameter-2 universal-hub cones analyzed simultaneously across adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q), and shortest-path distance (D) matrices. Using hub-bordered Chebyshev reduction and prime-power localization n = p^a m_0 (p nmid m_0), we prove closed-form integral Smith Normal Forms (SNF) across (A, L, D) for both families plus Q(W_n). First, fan critical groups are unconditionally cyclic of order F_{2n}, SNF(L(F_n)) = (1^{n-1}, F_{2n}, 0), while wheels alternate Fibonacci and Lucas invariant pairs: SNF(L(W_n)) = (1^{n-2}, F_n, 5 F_n, 0) (even n) vs. (1^{n-2}, L_n, L_n, 0) (odd n), and SNF(Q(W_n)) = (1^{n-2}, gcd(4n, F_n), F_n, 4n F_n / gcd(4n, F_n)) unconditionally for all n >= 4. Second, subtracting hub row/column multiples annihilates 2 J_n in diameter-2 distance matrices, giving exact parity dichotomies: SNF(D(W_n)) = (1^n, n) (odd n) vs. (1^{n-2}, (n/2)^2, 0) (even n), whereas fans remain unconditionally nonsingular with pronic-vs-square splitting SNF(D(F_{2m})) = (1^{2m}, m(m+1)) vs. SNF(D(F_{2m-1})) = (1^{2m-2}, m^2). Third, SNF(A(W_n)) separates 4 | n ((1^{n-2}, n/2, 0^2)), n = 2 (mod 4) ((1^n, 2n)), and odd n ((1^n, n)), while SNF(A(F_n)) is unimodular (1^{n+1}) iff n = 1 (mod 4). Verified across 4 <= n <= 30 (271/271 zero-float Python assertions, ast_floats = 0, ast_divs = 0) alongside 16 scalar Lean 4.36.0 lemmas under -DwarningAsError=true.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Complete Four-Operator Integral Smith Normal Forms of
Wheel Graphs Wn = K1 ∨ Cn and Fan Graphs Fn = K1 ∨ Pn:
Fibonacci–Lucas Alternation, Unitary Critical Groups,
and Diameter-2 Parity Laws
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 5, 2026
AIRR Record ID: ARR-2026-1TETTAZM3T90TVDN | Version: v1
Abstract
Let Wn = K1 ∨ Cn denote the (n + 1)-vertex wheel graph and Fn = K1 ∨ Pn the (n + 1)-vertex fan graph (n ≥
4), two canonical diameter-2 universal-hub cones analyzed simultaneously across adjacency (A), combinatorial
Laplacian (L), signless Laplacian (Q), and shortest-path distance (D) matrices. Using hub-bordered Chebyshev
reduction and prime-power localization n = pam0 (p ∤ m0), we prove closed-form integral Smith Normal Forms
(SNF) across (A, L, D) for both families plus Q(Wn). First, fan critical groups are unconditionally cyclic of order
F2n, SNF(L(Fn)) = (1n−1, F2n, 0), while wheels alternate Fibonacci and Lucas invariant pairs: SNF(L(Wn)) =
(1n−2, Fn, 5Fn, 0) (even n) vs. (1n−2, Ln, Ln, 0) (odd n), and SNF(Q(Wn)) = (1n−2, gcd(4n, Fn), Fn, 4nFn gcd(4n,Fn ) )
unconditionally for all n ≥ 4. Second, subtracting hub row/column multiples annihilates 2Jn in diameter-
2 distance matrices, giving exact parity dichotomies: SNF(D(Wn)) = (1n, n) (odd n) vs. (1n−2, (n/2)2, 0)
(even n), whereas fans remain unconditionally nonsingular with pronic-vs.-square splitting SNF(D(F2m)) =
(12m, m(m + 1)) vs. SNF(D(F2m−1)) = (12m−2, m2). Third, SNF(A(Wn)) separates 4 | n ((1n−2, n/2, 02)),
n ≡ 2 (mod 4) ((1n, 2n)), and odd n ((1n, n)), while SNF(A(Fn)) is unimodular (1n+1) iff n ≡ 1 (mod 4).
Verified across 4 ≤ n ≤ 30 (271/271 zero-float Python assertions, ast_floats = 0, ast_divs = 0) alongside
16 scalar Lean 4.36.0 lemmas under -DwarningAsError=true.
1 Introduction and Main Results
Wheel graphs Wn = K1 ∨ Cn and fan graphs Fn = K1 ∨ Pn (n ≥ 4, v = n + 1 vertices) differ by a single rim
edge closing the path Pn into Cn, forming prototypical planar diameter-2 benchmarks [2, 6]. Let (Fn) and (Ln)
denote the Fibonacci and Lucas numbers (F0 = 0, F1 = 1; L0 = 2, L1 = 1; un = un−1 + un−2). Combining classical
spanning-tree and critical-group results for fans and wheels (τ (Wn) = L2n − 2, τ (Fn) = F2n [1, 5, 6]) and the
odd/even wheel distance law SNF(D(Wn)) of Hou and Woo [4] with new closed-form derivations across Q(Wn) [3],
D(Fn), A(Wn), and A(Fn) yields a unified four-operator Z-invariant theory driven by hub elimination [7].
Theorem 1.1 (Fibonacci–Lucas Critical Groups and Exact Q(Wn) Law). For every integer n ≥ 4, let gn :=
gcd(4n, Fn). Over Z:
1. Unitary fan critical groups and wheel alternation:
SNF
(
L(Fn)
)
=
(
1n−1, F2n, 0 ) , SNF ( L(Wn) ) =
{(
1n−2, Fn, 5Fn, 0 ) if n is even,(
1n−2, Ln, Ln, 0 ) if n is odd.
2. Wheel signless Laplacian SNF: Unconditionally for all n ≥ 4,
SNF
(
Q(Wn)
)
=
(
1n−2, gn, Fn, 4nFn gn ) .
Theorem 1.2 (Diameter-2 Distance Parity and Adjacency Classifications). For every integer n ≥ 4:
1. Distance parity dichotomy: Every fan distance matrix is invertible over Q, whereas even wheels drop
rank 1:
SNF
(
D(Wn)
)
=
{
(1n, n) odd n,(
1n−2, ( n 2 )2, 0 ) even n, SNF ( D(Fn) ) =
{(
1n, m(m + 1) ) n = 2m even,(
1n−1, ( n+1 2 )2) n odd.
1
AIRR.SCIENCE  ·  ARR-2026-1TETTAZM3T90TVDN v1  [Mathematics]  5 Dec 2026

2. Adjacency mod-4 laws: Over Z,
SNF
(
A(Wn)
)
=



(1n−2, n 2 , 02) 4 | n,
(1n, 2n) n ≡ 2 (mod 4),
(1n, n) odd n,
SNF
(
A(Fn)
)
=



(1n+1) n ≡ 1 (mod 4),
(1n−1, n+1 2 , 0) n ≡ 3 (mod 4),(
1n, 2⌊ n+2 4 ⌋ ) even n.
2 Hub-Border Elimination and Complete Proofs
Proof of Theorem 1.1. Let ehub denote the hub coordinate (0) and S the cyclic rim shift (Sn = In). For Fn, L(Fn) =(
n −1⊤ n
−1n L(Pn )+In
)
has cofactor MF := L(Pn) + In tridiagonal with diagonal (2, 3, . . . , 3, 2) and off-diagonal −1; induction gives
det(MF ) = F2n = τ (Fn) [1, 6], while deleting row 1 and column n of MF leaves an (n−1)×(n−1) upper-triangular minor with
diagonal −1 (det = ±1), proving dn−1(L(Fn)) = 1 and SNF(L(Fn)) = (1n−1, F2n, 0). For Wn, L(Wn) = ( n −1⊤ n −1n L(Cn )+In )
has cofactor MW = 3In − S − S−1, whose superdiagonal −1 gives an (n − 2) × (n − 2) unit triangular minor (dn−2(MW ) = 1).
Write n = pam0 (p ∤ m0, a ≥ 0) and split Zn (p) = V0 ⊕ V1 via e0 = 1 m0 ∑m0 −1 j=0 Sjpa ∈ Z(p)[S]. On V0 (dim pa), 3 − ω − ω−1 ≡ 1
(mod p), making MW |V0 a Z(p)-unit. On V1 over odd p (2 ∈ Z× (p)), reflection R (vi ↦→ v−i) pairs symmetric and antisymmetric
blocks on 1⊥ n if n is odd (equal determinants Ln, giving (1n−2, Ln, Ln, 0)) vs. separating ω = −1 (eigenvalue 5) for even n
(L2n − 2 = 5F 2 n , giving (1n−2, Fn, 5Fn, 0)). At p = 2: for any n = 2am0 (a ≥ 0, 2 ∤ m0), MW |V0 is a 2-unit (covering ω = −1
when a ≥ 1), while 3 − ω − ω−1 ≡ ω−1Φ3(ω) (mod 2) on V1; if 3 ∤ m0, MW is a 2-unit (matching odd Fn, Ln), whereas
if 3 | m0, separability of xm0 − 1 mod 2 lets Hensel lifting detach W3 := Z(2)[S]/(Φ3(S2a )), a free module of rank 2a over
the unramified DVR R3 := Z(2)[S2a ]/(Φ3(S2a )) ∼= Z(2)[ω3] (uniformizer 2, [R3 : Z(2)] = 2), forcing every 2-power factor to
double as R3/(2k R3) ∼= (Z/2k Z)2 and agreeing with (1n−2, Fn, 5Fn, 0) vs. (1n−2, Ln, Ln, 0) by dn−2(MW ) = 1.
For Q(Wn) =
(
n 1⊤ n
1n T
)
(T := 3In + S + S−1), T has unit superdiagonal 1 (dn−2(Q(Wn)) = 1) and det(T |1⊥n ) = F 2 n
(T 1n = 51n), while the (ehub, 1n) invariant block ( n n 1 5 ) yields det(Q(Wn)) = 4nF 2 n . Since ehub couples only to 1n ∈ V0,
e0 ∈ Z(p)[S] splits Zn+1 (p) = (V0 ⊕ Z(p)ehub) ⊕ V1:
• On V1: T |V1 has equal ((Fn)p, (Fn)p) factors for odd p ⁄= 5 (R-pairing) and for p = 2 (via the exact same free rank-2a
R3-DVR argument for 3 | m0, since 3 + ω + ω−1 ≡ ω−1Φ3(ω) (mod 2)), and is a 5-unit at p = 5 (x2 + 3x + 1 ≡ (x − 1)2
(mod 5)).
• On V0 ⊕Z(p)ehub (dim pa +1): for p ⁄= 5, since the Pisano rank of p divides p±1 (coprime to p), p ∤ Fpa unconditionally,
so T |V0 = 3Ipa + A(Cpa ) has determinant 5F 2 pa ∈ Z× (p); Schur-complementing T |V0 ∈ GLpa (Z(p)) using T −11pa = 1 5 1pa
gives n − m0 · pa 5 = 4n 5 , leaving (1pa , (4n)p). For p = 5 (5 | n =⇒ a ≥ 1), 2 ∈ Z× (5) splits V0 = E+ ⊕ E−
(k := 5a −1 2 ): on E−, MT− := T |E− is tridiagonal of determinant F5a with superdiagonal +1 (SNF5 = (1k−1, 5a)). On
E+, in the symmetrized basis {w0, w1 + w−1, . . . , wk + w−k } (where w0 = e0, 1 = (1, . . . , 1)⊤, and 1⊤ R := (1, 2, . . . , 2)
satisfies 1⊤ R 1 = 5a and 1⊤ R MT+ = 51⊤ R ), Q(Wn)|E+ ⊕Z(5) ehub acts as M+ := ( n m0 1⊤ R 1 MT+ ) , with dk (M+) = dk (MT+ ) = 1
(SNF5(MT+ ) = (1k , 5a+1) since det MT+ = 5F5a ). Deleting row/col 0 of MT+ gives a tridiagonal (3, 1)-minor with
bottom-right entry 3 + 1 = 4, whose determinant is 4F2k − F2k−2 = L5a . Since L5 = 11 ≡ 1 (mod 5) and L5m =
Lm(L4 m + 5L2 m + 5) ≡ L5 m ≡ Lm (mod 5) for odd m, while F5m/(5Fm) = 5F 4 m − 5F 2 m + 1 ≡ 1 (mod 5), induction gives
5a+1(M −1 T+ )0,0 = L5a /(F5a /5a) ≡ 1 (mod 5); because M −1 T+ − c 5a+1 11⊤ R maps ker 1⊤ R (where SNF5 = (1k , 5a+1) and MT+
is 5a-bounded orthogonal to 1) into 5−aZk+1 (5) with rank-1 mod-5 residue (0, 0)-value c ≡ 1 (mod 5), block-inverting
M+ with Schur complement S = 4n 5 yields M −1 T+ + 1 4·5a+1 11⊤ R = ( M −1 T+ − 1 5a+1 11⊤ R ) + 1 4·5a 11⊤ R ∈ 5−aMk+2(Z(5)),
capping 5aM −1 + ∈ Mk+2(Z(5)) and forcing SNF5(M+) = (1k , 5a, 5a).
Sorting {(4n)p, (Fn)p, (Fn)p} yields ((gn)p, (Fn)p, (4nFn/gn)p) at every prime; CRT concludes.
Proof of Theorem 1.2. (1) Distance parity laws: Since diam(Wn) = diam(Fn) = 2, D =
(
0 1⊤ n
1n 2Jn −2In −A0
)
. Subtracting
1 × row 0 from rows 1 . . . n and 1 × col 0 from cols 1 . . . n eliminates 2Jn identically over Z, yielding ˜D =
(
0 1⊤ n
1n −(2In +A0 )
)
. For
odd Wn, 2In +A(Cn) = Q(Cn) has Res((x+1)2, xn −1 x−1 ) = 1 on 1⊥ n against quotient ( 0 n 1 −4 ) (det = −n), while | det(−Q(Cn))| =
4 gives dn | gcd(n, 4) = 1 and SNF = (1n, n) [4]. For even n = 2m on W2m: ualt = (1, −1, 1, −1, . . . , −1)⊤ ∈ 1⊥ n ∩ker Q(C2m),
so adding ualt into the n-th row and col detaches (0) and leaves
(
0 1⊤ n−1
1n−1 −(2In−1 +A(Pn−1 ))
)
= ˜D(F2m−1)! Applying the diagonal
sign flip Salt = diag(1, (−1)i−1) sends ˜D(Fn) identically to ˆDn := ( 0 u⊤ u −Mn ) where ui = (−1)i−1 and Mn := 2In − A(Pn)
has det(Mn) = n + 1.
• Even F2m (n = 2m, m ≥ 1): Define z ∈ Z2m by z2j−1 = m + 1 − j and z2j = −j (1 ≤ j ≤ m). Checking consecutive
differences gives M2mz = (2m+1)u with u⊤z = m(m+1), so | det D(F2m)| = m(m+1). Since the (0, 0)-cofactor −M2m
has determinant ±(2m+1) and gcd(2m+1, m(m+1)) = 1, d2m(D(F2m)) = 1, proving SNF(D(F2m)) = (12m, m(m+1))
for all m ≥ 1.
• Odd F2m−1 (n = 2m − 1) and even W2m: Set x = (1, 0, 1, 0, . . . , 1)⊤ ∈ Z2m−1. Direct evaluation yields M2m−1x = 2u
with u⊤x = m, so | det ˆD2m−1| = (2m) · m 2 = m2. Unimodularly replacing row 1 by (∑m j=1 row (2j − 1)) + 2 · row 0 (and
col 1 symmetrically) turns row 1 and col 1 into [m, 2m, 0, . . . , 0], while the (1, 1)-minor is det ˆD2m−2 = ±m(m − 1)
(whose d2m−2 = 1 gives d2m−2( ˆD2m−1) = 1) and the (0, 1)-minor is ±m det(M2m−2) = ±m(2m − 1). Every (2m −
1) × (2m − 1) minor except the (1, 1)-minor retains row 1 or col 1 (all entries divisible by m), so m | d2m−1( ˆD2m−1),
2

and gcd(m(m − 1), m(2m − 1)) = m forces d2m−1 = m. Thus SNF(D(F2m−1)) = (12m−2, m2) and SNF(D(W2m)) =
(12m−2, m2, 0) for all m ≥ 2.
(2) Adjacency mod-4 laws: For A(Wn) =
(
0 1⊤ n
1n A(Cn )
)
: If n is odd, A(Cn) = S−1(S2 +I) has Res(x2 +1, xn −1 x−1 ) = 1 against
( 0 n 1 2 ), giving | det A(Wn)| = n, while deleting hub row/col 0 leaves A(Cn) with | det A(Cn)| = Res(x2 +1, xn −1) = |in −1|2 =
2; hence dn(A(Wn)) | gcd(n, 2) = 1 gives (1n, n). For A(Fn) = ( 0 1⊤ n 1n A(Pn ) ) : when n = 4r (w = (0, 1, 1, 0, . . . )⊤), n = 4r + 2
(w = (1, 1, 0, 0, . . . )⊤), or n = 4r + 3 (w = (1, 1, 0, 0, . . . , 1, 1, 0)⊤), A(Pn)w = 1n over Z with 1⊤ n w equal to n/2, (n + 2)/2,
and (n + 1)/2, respectively, detaching (−1⊤ n w) ⊕ A(Pn) over Z; pairing adjacent vertices gives det(A(P2k )) = ±1 (leaving
(1n, n/2) and (1n, (n + 2)/2)) and SNF(A(P4r+3)) = (14r+2, 0) (unit superdiagonal, leaving (1n−1, (n + 1)/2, 0)). When
n = 4r + 1, adding ∑2r−1 j=0 (−1)j col (2j + 1) to col n (and rows identically) uses A(P4r+1)uker = 0 (uker = (1, 0, −1, . . . , 1)⊤,
1⊤ n uker = 1) to pivot (0, n) = (n, 0) = 1 onto I2 ⊕ A(P4r ), giving unimodular (1n+1). Returning to A(Wn): when n ≡ 2
(mod 4), (x − 1)(x + 1) gives quotient det = 2n and Res(x2 + 1, xn −1 x2 −1 ) = 1, while deleting rim row/col 1 leaves A(Fn−1)
(n − 1 ≡ 1 (mod 4) =⇒ | det | = 1), giving (1n, 2n). When 4 | n, w = (1, 1, 0, 0, . . . )⊤ satisfies A(C4r )w = 14r with
1⊤ 4r w = n/2, detaching (−n/2) ⊕ A(C4r ); since C4r is bipartite, A(C4r ) = ( 0 B B⊤ 0 ) with B = I2r + S2r (SNF = (12r−1, 0)),
proving SNF(A(W4r )) = (1n−2, n/2, 02).
Table 1: Exact Integral Smith Normal Forms Verified Across Wheels Wn = K1 ∨ Cn and Fans Fn = K1 ∨ Pn
(4 ≤ n ≤ 14).
n SNF(A(Wn )) SNF(L(Wn )) SNF(Q(Wn )) SNF(D(Wn )) SNF(A(Fn )) SNF(L(Fn )) SNF(D(Fn ))
4 (12 , 2, 02 ) (12 , 3, 15, 0) (13 , 3, 48) (12 , 22 , 0) (14 , 2) (13 , 21, 0) (14 , 6)
5 (15 , 5) (13 , 112 , 0) (13 , 52 , 20) (15 , 5) (16 ) (14 , 55, 0) (14 , 32 )
6 (16 , 12) (14 , 8, 40, 0) (14 , 82 , 24) (14 , 32 , 0) (16 , 4) (15 , 144, 0) (16 , 12)
7 (17 , 7) (15 , 292 , 0) (16 , 13, 364) (17 , 7) (16 , 4, 0) (16 , 377, 0) (16 , 42 )
8 (16 , 4, 02 ) (16 , 21, 105, 0) (17 , 21, 672) (16 , 42 , 0) (18 , 4) (17 , 987, 0) (18 , 20)
9 (19 , 9) (17 , 762 , 0) (17 , 2, 34, 612) (19 , 9) (110 ) (18 , 2584, 0) (18 , 52 )
10 (110 , 20) (18 , 55, 275, 0) (18 , 5, 55, 440) (18 , 52 , 0) (110 , 6) (19 , 6765, 0) (110 , 30)
11 (111 , 11) (19 , 1992 , 0) (110 , 89, 3916) (111 , 11) (110 , 6, 0) (110 , 17711, 0) (110 , 62 )
12 (110 , 6, 02 ) (110 , 144, 720, 0) (110 , 48, 1442 ) (110 , 62 , 0) (112 , 6) (111 , 46368, 0) (112 , 42)
13 (113 , 13) (111 , 5212 , 0) (112 , 233, 12116) (113 , 13) (114 ) (112 , 121393, 0) (112 , 72 )
14 (114 , 28) (112 , 377, 1885, 0) (113 , 377, 21112) (112 , 72 , 0) (114 , 8) (113 , 317811, 0) (114 , 56)
4 6 8 10 12 14 16 18 20
Rim order n (v = n + 1)
101
102
103
104
105
106
107
108
Top Laplacian factor (log scale)
(a) Critical Groups: Cyclic F2n vs. 5Fn/Ln
Fan Fn: cyclic F2n
Even Wheel W2m: 5F2m
Odd Wheel W2m + 1: L2m + 1
4 6 8 10 12 14 16 18 20
Rim order n
101
102
103
104
Signless Laplacian Fn (log)
n=5: g=5
n=6: g=8
n=10: g=5
n=12: g=48
n=15: g=10
n=18: g=8
(b) Q(Wn) Fibonacci Kernel & gcd(4n, Fn) Splits
Q(Wn) Fibonacci factor Fn
Figure 1: (a) Laplacian top factors across Fans (F2n) vs. Wheels (5Fn/Ln). (b) Q(Wn) Fibonacci kernel with
gcd(4n, Fn) splits.
3 Computational Verification and Honest Boundary
The pure-integer Python script src/python/verify_f156_wheel_fan_chebyshev_snf.py checks 271/271 asser-
tions (ast_floats = 0, ast_divs = 0) saved to data/f156_verification_results.json, confirming all closed-
form laws across 4 ≤ n ≤ 30 (Table 1). Lean 4.36.0 (WheelFanChebyshevSNFCore.lean, -DwarningAsError=true,
zero sorry, axioms in [propext, Quot.sound]) verifies 16 scalar Fibonacci, Lucas, and rank-balance lemmas with-
out formalizing matrices or Euclidean SNF inside Lean. Deriving an explicit closed-form formula for the non-cyclic
signless Laplacian SNF(Q(Fn)) and multi-hub cones Kr ∨ Cn remains open.
References
[1] Monica Bianchi, Alessandra Cornaro, José Luis Palacios, and Anna Torriero. Bounds for the Kirchhoff index via ma-
jorization techniques. Journal of Mathematical Chemistry, 51:569–587, 2013.
3

5 10 15 20 25 30
Path rim order n
0
50
100
150
200
250Top distance factor stop(D(Fn))
(a) Fan Distance Parity: Pronic m(m + 1) vs. Square
Even Fan F2m: stop(D) = m(m + 1)
Odd Fan F2m + 1: double (m + 1)2 (stop = m + 1)
4 6 8 10 12 14 16 18 20 22 24
Cycle rim order n
5
10
15
20Top distance factor stop(D(Wn))
(b) Wheel Distance: Full Rank n vs. (m2, 0) Collapse
Even Wheel W2m: (m2, 0) (null(D) = 1)
Odd Wheel Wn: (1n, n) (full rank)
Figure 2: (a) Fan distance parity: pronic m(m + 1) (n = 2m) vs. repeated m + 1 (n = 2m + 1, multiplicity 2).
(b) Wheel distance full rank n vs. even (m2, 0) collapse.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, 2012.
[3] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs. Linear Algebra and its
Applications, 423(1):155–171, 2007.
[4] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and Multilinear Algebra, 56(6):
611–626, 2008.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B, 98(6):1271–1300, 2008.
[6] Basil R. Myers. Number of spanning trees in a wheel. IEEE Transactions on Circuit Theory, 18(2):280–282, 1971.
[7] Morris Newman. Integral Matrices. Academic Press, 1972.
4
