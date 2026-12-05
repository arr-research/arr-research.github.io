# Four-Operator Integral Smith Normal Forms of Cycle Bipyramids 2K_1 v C_n and Double-Hub Cycle Cones K_2 v C_n: Chebyshev R_k/U_{m-1}(2) Critical Groups and Single-Edge Distance Collapse

- **AIRR ID:** `ARR-2026-58NV6BDY159NQBNS` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-05

## Abstract

Let B_n = 2K_1 v C_n (n-cycle bipyramid) and K_n^(2) = K_2 v C_n (double-hub cycle cone) denote two (n+2)-vertex diameter-2 twin-hub extensions of C_n (n >= 4) differing solely by the hub-hub edge e = {h_1, h_2}, analyzed across adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q), and shortest-path distance (D) matrices. Using exact unimodular hub-pair elimination and Chebyshev R_k / U_{m-1}(2) prime-power localization, we establish three structural laws. First, for odd n = 2k+1 (R_k := 4 R_{k-1} - R_{k-2}, R_0 = 1, R_1 = 5), the single edge e shifts the critical group multiplier from n to n+2: setting g_B := gcd(n, R_k) and g_K := gcd(n+2, R_k), SNF(L(B_n)) = (1^{n-2}, g_B, R_k, n R_k / g_B, 0) vs. SNF(L(K_n^(2))) = (1^{n-2}, g_K, R_k, (n+2) R_k / g_K, 0) (e.g., n=15: g_B=5 vs. g_K=1), while even n=2m is governed by U_{m-1}(2) with tau = 6 n U_{m-1}(2)^2 vs. 6(n+2) U_{m-1}(2)^2. Second, adding e collapses diameter-2 distance growth completely: for odd n, SNF(D(B_n)) = (1^{n+1}, 4(n-4)) scales linearly while SNF(D(K_n^(2))) = (1^{n+1}, 4) is unconditionally constant; for even n, SNF(D(K_n^(2))) = (1^n, n, 0) vs. quadratic n(n-4) in B_{4r+2} and (1^{n-2}, 2^2, n(n-4)/4, 0) in B_{4r} (n >= 8; (1^2, 2^2, 0^2) at n=4). Third, twin adjacency elimination eliminates nullity in A(K_n^(2)) at n != 0 (mod 4). Backed by 169/169 pure-integer Python checks (ast_floats = 0, ast_divs = 0) across 4 <= n <= 24 and 16 Lean 4.36.0 lemmas under -DwarningAsError=true.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Four-Operator Integral Smith Normal Forms of Cycle
Bipyramids 2K1 ∨ Cn and Double-Hub Cycle Cones K2 ∨ Cn:
Chebyshev Rk/Um−1(2) Critical Groups and Single-Edge
Distance Collapse
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 5, 2026
AIRR Record ID: ARR-2026-58NV6BDY159NQBNS | Version: v1
Abstract
Let Bn = 2K1 ∨ Cn (n-cycle bipyramid) and K (2) n = K2 ∨ Cn (double-hub cycle cone) denote two (n + 2)-
vertex diameter-2 twin-hub extensions of Cn (n ≥ 4) differing solely by the hub–hub edge e = {h1, h2}, analyzed
across adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q), and shortest-path distance (D)
matrices. Using exact unimodular hub-pair elimination and Chebyshev-Rk /Um−1(2) prime-power localization,
we establish three structural laws. First, for odd n = 2k + 1 (Rk := 4Rk−1 − Rk−2, R0 = 1, R1 = 5), the single
edge e shifts the critical group multiplier from n to n + 2: setting gB := gcd(n, Rk ) and gK := gcd(n + 2, Rk ),
SNF(L(Bn)) = (1n−2, gB , Rk , nRk gB , 0) vs. SNF(L(K (2) n )) = (1n−2, gK , Rk , (n+2)Rk gK , 0) (e.g. n = 15: gB = 5 vs.
gK = 1), while even n = 2m is governed by Um−1(2) with τ = 6nUm−1(2)2 vs. 6(n+2)Um−1(2)2. Second, adding
e collapses diameter-2 distance growth completely: for odd n, SNF(D(Bn)) = (1n+1, 4(n − 4)) scales linearly
while SNF(D(K (2) n )) = (1n+1, 4) is unconditionally constant; for even n, SNF(D(K (2) n )) = (1n, n, 0) vs. quadratic
n(n−4) in B4r+2 and (1n−2, 22, n(n−4) 4 , 0) in B4r (n ≥ 8; (12, 22, 02) at n = 4). Third, twin adjacency elimination
eliminates nullity in A(K (2) n ) at n ̸≡ 0 (mod 4). Backed by 169/169 pure-integer Python checks (ast_floats =
0, ast_divs = 0) across 4 ≤ n ≤ 24 and 16 Lean 4.36.0 lemmas under -DwarningAsError=true.
1 Introduction and Main Results
Double cones Bn = 2K1 ∨ Cn (non-adjacent twin hubs h1, h2, extending wheels Wn = K1 ∨ Cn) and K (2) n = K2 ∨ Cn
(adjacent hubs h1 ∼ h2) sit identically over the n-cycle Cn (n ≥ 4, v = n + 2 vertices, diameter 2) except for one
hub–hub edge e = {h1, h2} [1, 2]. Define Rk = 4Rk−1 − Rk−2 (R0 = 1, R1 = 5) and Um(2) via U0 = 1, U1 =
4, Um = 4Um−1 − Um−2 (Um−1(2) = (2+
√
3)m −(2− √ 3)m
2
√
3 , written Um−1 below). Integral SNF comparison [3–6]
across (A, L, Q, D) reveals that deleting or adding e induces striking arithmetic and distance-rank transitions.
Theorem 1.1 (Chebyshev Critical Groups of Double Cones 2K1 ∨ Cn and K2 ∨ Cn). For every integer n ≥ 4:
1. Odd rim n = 2k + 1: Set gB := gcd(n, Rk) and gK := gcd(n + 2, Rk). Unconditionally over Z:
SNF
(
L(Bn)
)
=
(
1n−2, gB , Rk, nRk gB , 0 ) , SNF ( L(K (2) n ) ) = ( 1n−2, gK , Rk, (n + 2)Rk gK , 0 ) .
2. Even rim n = 2m: Write Vm := 2Um−1(2) if m is even else Um−1(2) (indexing U−1 = 0, U0 = 1, U1 = 4;
so V2 = 8, V3 = 15, V4 = 112) and KB := 3m (m even) vs. 6n (m odd); set gE := gcd(KB , Vm). Then
unconditionally SNF(L(B2m)) = (1n−2, gE , Vm, KB Vm gE , 0) with τ (B2m) = 6n Um−1(2)2, while τ (K (2) 2m) = 6(n +
2) Um−1(2)2 (explicit SNF(L(K (2) 2m)) verified through n = 24).
Theorem 1.2 (Single-Edge Distance Collapse and Twin-Hub Adjacency Laws). For every integer n ≥ 4:
1. Distance SNF dichotomy: Adding e = {h1, h2} eliminates linear/quadratic rim scaling completely:
SNF
(
D(K (2) n ) ) =
{
(1n+1, 4) odd n,
(1n, n, 0) even n,
whereas non-adjacent hubs Bn = 2K1 ∨ Cn yield SNF(D(Bn)) = (1n+1, 4(n − 4)) for odd n ≥ 5, (1n, n(n −
4), 0) for n ≡ 2 (mod 4), (1n−2, 22, n(n−4) 4 , 0) for 4 | n (n ≥ 8), and (12, 22, 02) at B4 = K2,2,2 (Octahedron).
1
AIRR.SCIENCE  ·  ARR-2026-58NV6BDY159NQBNS v1  [Mathematics]  5 Dec 2026

2. Adjacency SNF laws: Because h1, h2 are false twins in Bn, SNF(A(Bn)) yields (1n, n, 0) (odd n), (1n, 2n, 0)
(n ≡ 2 (mod 4)), and (1n−2, n/2, 03) (4 | n), while SNF(A(K (2) n )) gives (1n+1, 2(n − 1)) (odd n), (1n, 2, 2(n −
1)) (n ≡ 2 (mod 4)), and (1n−1, n − 1, 02) (4 | n).
2 Twin-Hub Elimination and Algebraic Proofs
Proof of Theorem 1.1. Index the twin hubs h1, h2 first (0, 1) and the rim Cn last (Sn = In). Since kerZ(L) = Z1n+2, deleting
row 0 and column 0 (h1) reduces L directly to its exact (n + 1) × (n + 1) critical-group cofactor matrix:
Lred(Bn) =
(
n −1⊤ n
−1n MR
)
, Lred(K (2) n ) =
(
n + 1 −1⊤ n
−1n MR
)
, MR := 4In − S − S−1.
Rows 0 . . . n − 3 and cols 1 . . . n − 2 of MR form an (n − 2) × (n − 2) lower-triangular minor with diagonal −1 (dn−2(MR) = 1,
forcing dn−2(Lred) = 1). Factoring 4 − x − x−1 via α = 2 + √ 3 (α + α−1 = 4) gives det(MR) = αn + α−n − 2 = 2Tn(2) − 2,
while MR1n = 21n gives the (h2, 1n) invariant quotient
( n −n
−1 2
)
(det = n) for Bn vs.
( n+1 −n
−1 2
)
(det = n + 2) for K (2) n .
• Odd n = 2k +1: Setting Sk := (αk+1/2 −α−(k+1/2))/(α1/2 −α−1/2) yields S0 = 1, S1 = α+1+α−1 = 5 = R1 and Sk =
4Sk−1 −Sk−2 = Rk ; hence 2R2 k = (α1/2 −α−1/2)2S2 k = 2Tn(2)−2 = det(MR), giving det(MR|1⊥n ) = R2 k (τ (Bn) = nR2 k ,
τ (K (2) n ) = (n+2)R2 k ). At p = 2: since n is odd, e0 = 1 n 1n1⊤ n ∈ Mn(Z(2)) splits Zn+1 (2) = (Z(2)eh2 ⊕Z(2)1n)⊕1⊥ n ; the 2×2
block has odd determinant (n or n + 2), while MR|1⊥n ≡ S−1(S2 + I) (mod 2) has Res(x2 + 1, xn −1 x−1 ) = |in − 1|2/2 = 1,
making Lred 2-unimodular (Rk ≡ 1 (mod 2)). At any odd prime p (n = pam0, p ∤ m0): e0 = 1 m0 ∑m0 −1 j=0 Sjpa ∈ Z(p)[S]
splits Zn+1 (p) = (V0 ⊕ Z(p)eh2 ) ⊕ V1. On V0, every eigenvalue ω satisfies 4 − ω − ω−1 ≡ 2 ∈ Z× (p), so MR|V0 ∈ GLpa (Z(p));
Schur-complementing MR|V0 (using 1n ∈ V0 and M −1 R 1n = 1 2 1n) reduces V0 ⊕ Z(p)eh2 to the 1 × 1 block n − n 2 = n 2
vs. (n + 1) − n 2 = n+2 2 , yielding (1pa , np) vs. (1pa , (n + 2)p). On V1, 2 ∈ Z× (p) gives R-reflection pairing of symmetric
and antisymmetric blocks with equal determinants (Rk )p (dn−2(MR) = 1 =⇒ (1dim V1 −2, (Rk )p, (Rk )p)). Sorting
{np, (Rk )p, (Rk )p} vs. {(n + 2)p, (Rk )p, (Rk )p} gives (1) by CRT.
• Even n = 2m: Over Q, det(MR) = (αm − α−m)2 = 12Um−1(2)2, so dividing by 2 gives det(MR|1⊥n ) = 6Um−1(2)2,
yielding τ (B2m) = 6nUm−1(2)2 and τ (K (2) 2m) = 6(n + 2)Um−1(2)2. Solving MRc = e0 via Uk (2) gives the explicit
(0, j)-cofactor formula (adj MR)0,j = Uj−1(2) + U2m−1−j (2) = 2T|m−j|(2)Um−1(2) (checked by (α2m−j + αj − βj −
β2m−j ) = (αm − βm)(αm−j + βm−j ), and equal to U2m−1(2) = 2Tm(2)Um−1(2) at j = 0). Since T0(2) = 1 occurs
at j = m, d2m−1(MR) = 2Um−1(2) over Z, hence SNF(MR) = (1n−2, 2Um−1(2), 6Um−1(2)). Let r1 | · · · | rn+1
denote SNF(Lred(B2m)); since MR is an n × n submatrix of (n + 1) × (n + 1) Lred(B2m), two-step SNF interlacing
gives ri | si | ri+2 (s1 = · · · = sn−2 = 1, sn−1 = 2Um−1(2), sn = 6Um−1(2)), hence rn−2 = 1, rn−1 | 2Um−1(2),
2Um−1(2) | rn+1, and rn | 6Um−1(2). For every odd prime p (n = pam0, p ∤ m0), e0 = 1 m0 ∑m0 −1 j=0 Sjpa ∈ Z(p)[S] splits
Zn+1 (p) = (V0 ⊕ Z(p)eh2 ) ⊕ V1 since 1n ∈ V0. On V0, MR|V0 ∈ GLpa (Z(p)) (as 4 − ω − ω−1 ≡ 2 ∈ Z× (p)) Schur-complements
via 2m − 1⊤ n M −1 R 1n = m to (1pa , mp). If p ≥ 5, ω ̸≡ ±1 (mod p) on V1 and 2 ∈ Z× (p) makes R-reflection pair MR|V1
symmetrically with equal invariant factors (Um−1(2))p, sorting {mp, (Um−1(2))p, (Um−1(2))p} into (2). At p = 3, MR =
MR|V0 ⊕ MR|V1 over Z(3) with MR|V0 ∈ GL3a (Z(3)) yields SNFZ(3) (MR|V1 ) = (1dim V1 −2, (Um−1(2))3, 3(Um−1(2))3)
(realized explicitly via R-reflection on V1, since e0ualt = 0 puts ualt ∈ V + 1 with eigenvalue 4 − (−2) = 6). Moreover,
U2(2) = 15 ≡ 3 (mod 9) and T3(2) = 26 ≡ −1 (mod 3), so LTE on α = 2 +
√
3 yields v3(Um−1(2)) = v3(m), sorting
{m3, (Um−1(2))3, 3(Um−1(2))3} = {3v3 (m), 3v3 (m), 3v3 (m)+1} into (1n−2, (3m, Vm)3, (Vm)3, (KB Vm/gE )3). At p = 2,
write m = 2bm1 (2 ∤ m1): if m is odd (b = 0), V0 (dim 2, span of veven = (1, 0, 1, 0, . . . ) and vodd = (0, 1, 0, 1, . . . ))
couples with eh2 as
( 2m −m −m
−1 4 −2
−1 −2 4
)
∼Z (1) ⊕ ( 2m −5m 0 6 ) (2-part (1, 1, 4)), while on V1 every ω has ω2 ̸≡ 1 (mod p),
making 4 − ω − ω−1 ≡ ω−1(ω + 1)2 ̸≡ 0 (mod p) and MR|V1 ∈ GLn−2(Z(2)), yielding (1n, 4) (Vm odd). If m is
even (b ≥ 1), LTE on (αm − βm) gives v2(Um−1(2)) = b + 1, so two-step interlacing gives 2b+2 ∥ 2Um−1(2) | rn+1,
while Schur block inversion of Lred(B2m) with scalar complement S = 2m − 1⊤ n M −1 R 1n = m gives Lred(B2m)−1 =(
1/m 1 2m 1⊤ n
1
2m 1n M −1 R + 1 4m Jn
)
∈ 2−(b+2)Mn+1(Z(2)) (since 2b+2M −1 R ∈ Mn(Z(2)) and v2(4m) = b + 2), forcing (rn+1)2 = 2b+2.
Furthermore, Tk (2) ≡ k + 1 ≡ 1 (mod 2) ⇐⇒ 2 | k (T0 = 1, T1 = 2, Tk = 4Tk−1 − Tk−2), so the cofactor formula gives
(2b+2M −1 R )i,j ≡ 1 (mod 2) ⇐⇒ i ≡ j (mod 2), i.e. 2b+2M −1 R ≡ vevenv⊤ even + voddv⊤ odd (mod 2); adding 2b+2 4m Jn ≡ Jn
(mod 2) converts the bottom-right n×n block of 2b+2Lred(B2m)−1 into vevenv⊤ odd +voddv⊤ even (mod 2) of F2-rank 2, while
its first row and column vanish mod 2 (v2(1/m) = b < v2(1/(2m)) = b+1 < b+2). Thus rankF2 (2b+2Lred(B2m)−1) = 2,
forcing (rn)2 = (rn+1)2 = 2b+2 and hence (rn−1)2 = 2b = (3m)2. CRT establishes (2).
Proof of Theorem 1.2. Because both graphs have diameter 2, unimodular hub-rim elimination yields exact Z-congruences:
• Distance D(K (2) n ): Since d(h1, h2) = 1 and d(hi, v) = 1, subtracting row 1 + row 2 from rim rows 3 . . . n + 2 and
col 1 + col 2 from rim cols 3 . . . n + 2 eliminates 1n in both hub rows/cols and cancels 2Jn identically on Cn (since
2Jn − 1n1⊤ n − 1n1⊤ n = 0), yielding D(K (2) n ) ∼Z ( 0 1 1 0 ) ⊕ (−Q(Cn)) ∼Z I2 ⊕ Q(Cn) over Z. Since SNF(Q(Cn)) = (1n−1, 4)
(odd n) vs. (1n−2, n, 0) (even n), this proves (1n+1, 4) and (1n, n, 0) for all n ≥ 4.
• Distance D(Bn): Since d(h1, h2) = 2, subtracting row/col 2 from row/col 1 gives
( −4 2 0
2 0 1⊤ n
0 1n 2Jn −Q(Cn )
)
. Subtracting
row 2 from rim rows and col 2 from rim cols cancels 2Jn, yielding
(
−4 2 −21⊤ n
2 0 1⊤ n
−21n 1n −Q(Cn )
)
. Finally, adding 2·row 2 to row 1
2

and 2 · col 2 to col 1 produces the exact Z-congruence D(Bn) ∼Z N :=
( 4 2 0
2 0 1⊤ n
0 1n −Q(Cn )
)
. Over Q, the (h1 − h2, h2, 1n)
block is
( 4 2 0
2 0 n
0 1 −4
)
of determinant −4n+16 = −4(n−4): when n is odd, Res((x+1)2, xn −1 x−1 ) = 1 gives | det N | = 4(n−4),
while deleting row/col 0 leaves ˜D(Wn) =
(
0 1⊤ n
1n −Q(Cn )
)
of determinant ±n; since gcd(4(n − 4), n) = gcd(16, n) = 1,
dn+1(N ) = 1 and SNF(D(Bn)) = (1n+1, 4(n−4)) unconditionally over Z. When n = 2m is even: adding the alternating
rim sum ∑n i=1(−1)i−1row (i + 1) into row n + 1 (and cols symmetrically) detaches (0) (as ualt ∈ 1⊥ n ∩ ker Q(C2m)) and
applies Salt = diag(1, 1, (−1)i−1) to yield (0) ⊕ N2m where N2m =
( 4 2 0
2 0 u⊤
0 u −M2m−1
)
(ui = (−1)i−1, Mk = 2Ik − A(Pk )
with det Mk = k+1). Note that D(Fk ) ∼Z ˆDk :=
(
0 u⊤
u −Mk
)
has | det ˆD2m−2| = m(m−1) with SNF = (12m−2, m(m−1))
(using M2m−2z = (2m − 1)u for z2j−1 = m − j, z2j = −j). In N2m, x = (1, 0, 1, . . . , 1)⊤ satisfies M2m−1x = 2u (u⊤x =
m); replacing row 2 by ∑m j=1 row (2j)+2·row 1−row 0 (and cols symmetrically, noting index 0 is h1 −h2, index 1 is h2,
and 2·row 1−row 0 = [0, −2, 2u⊤]) transforms N2m unimodularly into
( 4 2 0 0
2 0 m−2 v⊤
0 m−2 2(m−2) 0
0 v 0 −M2m−2
)
(v = (−1, 1, −1, . . . )).
At n = 4 (m = 2), row/col 2 vanishes completely and the surviving 4 × 4 block
(
4 2 0
2 0 v⊤
0 v −M2
)
(v = (−1, 1)⊤, det M2 = 3)
has determinant −4, 3 × 3 gcd 2 (det ˆD2 = −2, while row/col 0 vanishes mod 2, leaving rankF2 = 2), and 2 × 2
minor det(−M2) = 3, giving (12, 22, 02). For m ≥ 3: cofactor expansion computes | det N2m| = 4m(m − 2) = n(n − 4)
with minors minor(2, 2) = 4(m2 − 3m + 1), minor(0, 0) = (m − 2)(3m − 2), minor(0, 2) = 2(m − 2)(2m − 1), and
minor({0, 2}) = ± det ˆD2m−2 = ±m(m − 1) (d2m−2 = 1). Notice gcd(m − 2, m2 − 3m + 1) = 1: when m is odd (n ≡ 2
(mod 4)), gcd(3m − 2, 4m(m − 2)) = 1 makes gcd(det N2m, minor(2, 2), minor(0, 0)) = 1, proving d2m(N2m) = 1 and
(1n, n(n − 4), 0); when m is even (4 | n, m ≥ 4), rankF2 (N2m) = 2m − 2 (rows/cols 0, 2 vanish mod 2 while ˆD2m−2
drops rank 1 mod 2 via 2 | m(m − 1) with d2m−2 = 1), whereas gcd(4m(m − 2), 4(m2 − 3m + 1), (m − 2)(3m − 2)) = 4
forces d2m(N2m) = 4 and d2m−1 = 2, yielding (1n−2, 22, n(n−4) 4 , 0) unconditionally.
• Adjacency A(Bn) and A(K (2) n ): For Bn, row/col 1 − row/col 2 isolates (0) on h1 − h2, giving A(Bn) ∼Z (0) ⊕
A(Wn). For A(Wn): odd n gives | det A(Wn)| = n (Res(x2 + 1, xn −1 x−1 ) = 1) vs. hub cofactor | det A(Cn)| = 2
(gcd(n, 2) = 1 =⇒ (1n, n, 0)); n ≡ 2 (mod 4) gives | det A(Wn)| = 2n (Res(x2 + 1, xn −1 x2 −1 ) = 1) vs. rim cofactor
A(Fn−1) (n − 1 = 4r + 1 =⇒ uker = (1, 0, −1, . . . , 1) gives | det A(F4r+1)| = 1 =⇒ (1n, 2n, 0)); and 4 | n uses
w = (1, 1, 0, 0, . . . )⊤ (A(C4r )w = 14r , 1⊤ 4r w = n/2) to detach (−n/2)⊕A(C4r ), where A(C4r ) = ( 0 B B⊤ 0 ) (B = I2r +S2r
has SNF = (12r−1, 0)) yields (1n−2, n/2, 03). For K (2) n , subtracting row 1 + row 2 and col 1 + col 2 from the rim gives
A(K (2) n ) ∼Z ( 0 1 1 0 ) ⊕ M , where M := A(Cn) − 2Jn acts on 1n as −2(n − 1) and on 1⊥ n as A(Cn). Thus: for odd n,
| det M | = 2(n − 1) while deleting rim row/col 0 leaves M00 = A(Pn−1) − 2Jn−1 of determinant ±(n − 2) (n ≡ 1
(mod 4)) or ±n (n ≡ 3 (mod 4)) via A(Pn−1)w = 1n−1, both coprime to 2(n − 1), giving (1n+1, 2(n − 1)); for n ≡ 2
(mod 4), | det M | = 4(n − 1) and M00 has | det M00| = 2 (via uker = (1, 0, −1, . . . , 1) for n − 1 = 4r + 1) while
M ≡ S−1(S + I)2 (mod 2) has nullityF2 (M ) = 2, forcing dn−2(M ) = 1, dn−1(M ) = 2 and (1n, 2, 2(n − 1)); finally,
for 4 | n (n = 4r), subtracting w = (1, 1, 0, 0, . . . )⊤ from both hubs in A(K (2) n ) directly yields ( −2r 1−2r 1−2r −2r ) ⊕ A(C4r ),
where the 2 × 2 block has SNF = (1, n − 1) (det = n − 1) and SNF(A(C4r )) = (1n−2, 02), giving (1n−1, n − 1, 02).
Table 1: Exact Integral Smith Normal Forms Verified Across Bn = 2K1 ∨ Cn and K (2) n = K2 ∨ Cn (4 ≤ n ≤ 18).
n SNF(A(Bn )) SNF(L(Bn )) SNF(D(Bn )) SNF(A(K(2) n )) SNF(L(K(2) n )) SNF(D(K(2) n ))
4 (12 , 2, 03 ) (12 , 2, 8, 24, 0) (12 , 22 , 02 ) (13 , 3, 02 ) (13 , 242 , 0) (14 , 4, 0)
5 (15 , 5, 0) (14 , 19, 95, 0) (16 , 4) (16 , 8) (14 , 19, 133, 0) (16 , 4)
6 (16 , 12, 0) (14 , 3, 15, 180, 0) (16 , 12, 0) (16 , 2, 10) (15 , 15, 720, 0) (16 , 6, 0)
7 (17 , 7, 0) (16 , 71, 497, 0) (18 , 12) (18 , 12) (16 , 71, 639, 0) (18 , 4)
8 (16 , 4, 03 ) (16 , 4, 112, 336, 0) (16 , 22 , 8, 0) (17 , 7, 02 ) (17 , 112, 1680, 0) (18 , 8, 0)
10 (110 , 20, 0) (19 , 209, 12540, 0) (110 , 60, 0) (110 , 2, 18) (19 , 627, 5016, 0) (110 , 10, 0)
12 (110 , 6, 03 ) (110 , 6, 1560, 4680, 0) (110 , 22 , 24, 0) (111 , 11, 02 ) (111 , 1560, 32760, 0) (112 , 12, 0)
15 (115 , 15, 0) (113 , 5, 13775, 41325, 0) (116 , 44) (116 , 28) (114 , 13775, 234175, 0) (116 , 4)
16 (114 , 8, 03 ) (114 , 8, 21728, 65184, 0) (114 , 22 , 48, 0) (115 , 15, 02 ) (115 , 65184, 195552, 0) (116 , 16, 0)
18 (118 , 36, 0) (116 , 9, 40545, 486540, 0) (118 , 252, 0) (118 , 2, 34) (116 , 5, 40545, 973080, 0) (118 , 18, 0)
3 Computational Verification and Honest Boundary
The pure-integer Python script src/python/verify_f157_bipyramid_doublehub_cones_snf.py checks 169/169
assertions (ast_floats = 0, ast_divs = 0) saved to data/f157_verification_results.json, confirming all
(A, L, D) laws, Q divisibility chains, and Table 1 across 4 ≤ n ≤ 24 (21 rim orders). Lean 4.36.0 (Bipyramid
DoubleHubConesSNFCore.lean, -DwarningAsError=true, zero sorry, axioms in [propext, Quot.sound]) verifies
16 scalar Chebyshev and exponent-balance lemmas without formalizing matrices inside Lean. Closed-form invariant
splitting of SNF(L(K (2) 2m)), SNF(Q), and general r-hub cones Kr ∨ Cn (r ≥ 3) remain open.
3

5 7 9 11 13 15 17 19 21 23
Odd rim order n (v = n + 2)
0
10
20
30
40
50
60
70
80
90Top distance factor stop(D)
(a) Hub Edge Kills Odd Distance Scaling (4 vs. 4(n − 4))
Bipyramid 2K1 ∨ Cn: stop(D) = 4(n − 4)
Double-hub K2 ∨ Cn: stop(D) = 4
4 8 12 16 20 24
Even rim order n
0
50
100
150
200
250
300
350
400Top distance factor stop(D)
(b) Even Distance Rank-1 Drop: n(n − 4) vs. Linear n
2K1 ∨ C4r + 2: n(n − 4)
2K1 ∨ C4r (n ≥ 8): n(n − 4)/4
K2 ∨ C2m: linear stop(D) = n
Figure 1: (a) Hub edge e = {h1, h2} eliminates odd distance scaling (4 vs. 4(n − 4)). (b) Even distance growth
n(n − 4) / n(n − 4)/4 vs. linear n.
5 7 9 11 13 15 17 19 21 23
Odd rim order n
102
103
104
105
106
107
108
Top Laplacian factor (log scale)
(a) Odd Chebyshev Rk Critical Groups (n vs. n + 2)
2K1 ∨ C2k + 1: nRk/gB
K2 ∨ C2k + 1: (n + 2)Rk/gK
4 8 12 16 20 24
Even rim order n = 2m
102
103
104
105
106
107
108
Top Laplacian factor stop(L) (log)
(b) Even Chebyshev Um − 1(2) Critical-Group Growth
Even Bipyramid 2K1 ∨ C2m: stop(L)
Even Double-hub K2 ∨ C2m: stop(L)
Figure 2: (a) Odd Chebyshev Rk critical group top factors (n vs. n + 2). (b) Even Um−1(2) critical-group scaling
across 4 ≤ n ≤ 24.
References
[1] Frank T. Boesch and Zbigniew R. Bogdanowicz. The number of spanning trees in a prism. International Journal of
Computer Mathematics, 21(3-4):229–233, 1987.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, 2012.
[3] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs. Linear Algebra and its
Applications, 423(1):155–171, 2007.
[4] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and Multilinear Algebra, 56(6):
611–626, 2008.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B, 98(6):1271–1300, 2008.
[6] Morris Newman. Integral Matrices. Academic Press, 1972.
4
