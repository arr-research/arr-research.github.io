# Constructive Unimodular Reduction and Exact Integral Smith Normal Forms of Distance Matrices on Arbitrary Cycle Tori and Unified Tree-Cycle-Hamming Products

- **AIRR ID:** `ARR-2026-1QX6JK9YYX952ACV` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We determine the complete integral Smith Normal Form (SNF) of shortest-path distance matrices for arbitrary multi-dimensional cycle tori C_{n_1} box ... box C_{n_d} (n_k >= 3) and their Cartesian hybrids with arbitrary non-trivial trees and complete graphs (|V(T_i)| >= 2, q_l >= 2). Whereas even and odd cycle factors behave antithetically inside Cartesian products - even cycles collapse half their ambient dimension into exact zero nullity while odd cycles preserve full factor rank minus zero - we prove the multi-factor arrow-core collapse and construct explicit, border-preserving unimodular factorizations inside the Cartesian arrow core for both parities. First, for every even cycle C_{2k} (k >= 2), an explicit antipodal-reflection shear U_even(k) in SL_{2k}(Z) annihilates k - 1 rows and columns identically and establishes D(C_{2k_1} box ... box C_{2k_r}) ~_Z D(K_{1, S_E}) (+) 0_{N - 1 - S_E}, where S_E = sum k_i, yielding universal invariant factors (1^2, 2^{S_E - 2}, 2 S_E, 0^{N - 1 - S_E}). Second, for every odd cycle C_{2m+1} (m >= 1), an explicit edge-difference, bidiagonal-Schur (T_m^{-1}), and Hessenberg-Toeplitz (T_m^T) reduction isolates I_{2m-1} with exact gluing invariants (U_odd)_{:,0} = e_{2m-1} and (V_odd)_{0,:} = e_{2m-1}^T and collapses the core entry cleanly to the coprime pair (m(m+1), 2m+1) satisfying (2m+1)^2 - 4m(m+1) = 1, solving all pure odd tori via exact determinantal minor GCDs D_r = gcd_{|S|=r-2} prod_{j in S} n_j. Third, synthesizing arbitrary trees, even cycles, cliques, and odd cycles into a single coprime bordered system yields a closed-form master SNF law whenever D >= 2. Verified on 1,660 zero-float Python assertions.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Constructive Unimodular Reduction and Exact
Integral Smith Normal Forms of Distance Matrices on
Arbitrary Cycle Tori and Unified
Tree–Cycle–Hamming Products
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We determine the complete integral Smith Normal Form (SNF) of shortest-path distance
matrices for arbitrary multi-dimensional cycle tori Cn1 □ ··· □ Cnd (nk ≥ 3) and their Cartesian
hybrids with arbitrary non-trivial trees and complete graphs (|V (Ti)|≥ 2, qℓ ≥ 2). Whereas even
and odd cycle factors behave antithetically inside Cartesian products—even cycles collapse half
their ambient dimension into exact zero nullity while odd cycles preserve full factor rank minus
zero—we prove the multi-factor arrow-core collapse and construct explicit, border-preserving
unimodular factorizations inside the Cartesian arrow core for both parities. First, for every even
cycle C2k (k ≥ 2), an explicit antipodal-reflection shear Ueven(k) ∈ SL2k(Z) annihilates k−1 rows
and columns identically and establishes D(C2k1 □ ··· □ C2kr ) ∼Z D(K1,SE ) ⊕ 0N −1−SE , where
SE = ∑r i=1 ki, yielding universal invariant factors (12, 2SE −2, 2SE , 0N −1−SE ). Second, for every
odd cycle C2m+1 (m ≥ 1), an explicit edge-difference, bidiagonal-Schur (T −1 m ), and Hessenberg–
Toeplitz (T ⊤ m ) reduction isolates I2m−1 with exact gluing invariants (Uodd):,0 = e2m−1 and
(Vodd)0,: = e⊤ 2m−1 and collapses the core entry cleanly to the coprime pair (µm, 2m+1) = (m(m+
1), 2m + 1) satisfying (2m + 1)2 − 4m(m + 1) = 1, solving all pure odd tori C2m1 +1 □ ··· □ C2ms +1
via exact determinantal minor GCDs Dr = gcd|S|=r−2
∏
j∈S nj . Third, synthesizing arbitrary
trees (ST edges), even cycles (SE half-circumferences), cliques (Kqℓ , qℓ ≥ 2), and odd cycles
(C2mr +1, mr ≥ 1) into a single coprime bordered system yields a closed-form master SNF law
whenever D ≥ 2. All analytic formulas are corroborated by 1,660 zero-float Python assertions,
while 16 Lean 4.36.0 kernel-checked theorems establish auxiliary integer arithmetic and single-
case algebraic identities under -DwarningAsError=true.
1 Introduction
Shortest-path distance matrices of cycle graphs Cn exhibit a dramatic parity bifurcation at deter-
minant level [4]: Hou and Woo [4] solved single cycles and single trees individually, showing that
even cycles C2k (k ≥ 2) are singular (rank D(C2k) = k + 1), whereas odd cycles C2m+1 (m ≥ 1) are
nonsingular with signed determinant det D(C2m+1) = m(m + 1). Under d-fold Cartesian products
G = G1 □ ··· □ Gd of connected graphs Gk on nk ≥ 2 vertices (N = ∏d k=1 nk), distances add com-
ponentwise: D(G)[u, w] = ∑d k=1 Dk[uk, wk], where Dk = D(Gk) (cf. [3, 1, 2]). Fixing a basepoint
0 ∈ V (Gk) in each factor defines the shifted border vector dk = (Dk[0, i])nk −1 i=1 , shifted factor block
1
AIRR.SCIENCE  ·  ARR-2026-1QX6JK9YYX952ACV v1  [Mathematics]  4 Dec 2026

(Bk)i,j = Dk[i, j] − Dk[i, 0] − Dk[0, j] (1 ≤ i, j ≤ nk − 1), and multi-factor arrow-core matrix
A(D(G1), . . . , D(Gd)) =


0 d⊤ 1 ··· d⊤ d
d1 B1 0
... . . .
dd 0 Bd

 ∈ Z(1+∑d k=1(nk −1))×(1+∑d k=1(nk −1)).
Proposition 1.1 (Universal Cartesian Arrow-Core Collapse). Let G1, . . . , Gd (d ≥ 1) be finite
connected graphs with nk = |V (Gk)|≥ 2 and N = ∏d k=1 nk. Then
D(G1 □ ··· □ Gd) ∼Z A(D(G1), . . . , D(Gd)) ⊕ 0N −1−∑d k=1(nk −1). (1)
Proof. Index V (G) by tuples v = (v1, . . . , vd) with wt(v) = |{k : vk ⁄= 0}|. Define the lower-
unitriangular change of basis P ∈ SLN (Z) mapping e(0,...,0) ↦→ e(0,...,0), first-order tuples (wt(v) = 1,
vk = i ⁄= 0) to rk,i = e(0,...,i,...,0) − e(0,...,0), and higher-weight tuples (wt(v) ≥ 2) to
rv = ev −
∑
k:vk ̸=0
e(0,...,vk ,...,0) + (wt(v) − 1) e(0,...,0).
Ordering vertices by nondecreasing Hamming weight makes P unit lower-triangular (det P = 1).
Computing P D(G) P ⊤ via D(G)[u, w] = ∑d ℓ=1 Dℓ[uℓ, wℓ] and Dℓ[0, 0] = 0: for any v with wt(v) ≥ 2
and any ℓ ∈{1, . . . , d}, if vℓ = 0 then every basis term in rv has ℓ-coordinate 0 and scalar weights
summing to 1 − wt(v) + (wt(v) − 1) = 0; if vℓ ⁄= 0 then ev and −e(0,...,vℓ,...,0) carry +1 and
−1 at ℓ-coordinate vℓ, while all remaining terms carry ℓ-coordinate 0 with weights summing to
−(wt(v) − 1) + (wt(v) − 1) = 0. Thus r⊤ v D(G) = 0 (and symmetrically D(G) rw = 0) whenever
wt(v) ≥ 2. On e0 and {rk,i}, e⊤ 0 D(G)e0 = 0, e⊤ 0 D(G)rk,i = Dk[0, i], r⊤ k,iD(G)rk,j = (Bk)i,j , and for
k ⁄= ℓ, r⊤ k,iD(G)rℓ,j = (Dk[i, 0] + Dℓ[0, j]) − Dk[i, 0] − Dℓ[0, j] + 0 = 0, proving (1).
Because (1) decouples factors across distinct diagonal blocks (Bk) joined only along
row/column 0, any unimodular pair (Uk, Vk) on block {0}∪{1, . . . , nk − 1} satisfying (Uk):,0 = ep0
and (Vk)0,: = e⊤ p0 isolates its unit diagonal pivots inside A without interfering with any other factor.
This paper executes that program constructively for both even and odd cycles and solves every
mixed Cartesian torus, tree, and Hamming hybrid in closed form.
2 Antipodal Collapse of Even Cycles and Even Tori
Fix n = 2k (k ≥ 2) and label V (C2k) = {0, 1, . . . , 2k − 1} cyclically so d(x, y) = min(|x − y|, 2k −
|x − y|). Every antipodal pair {i, i + k} satisfies the metric involution
d(x, i) + d(x, i + k) = k for all x ∈ V (C2k). (2)
Theorem 2.1 (Constructive Even-Cycle & Even-Torus Star Isomorphism). For every k ≥ 2,
define the lower-triangular/unit-shear matrix Ueven(k) ∈ SL2k(Z) acting on {0, 1, . . . , 2k − 1} by row
0 ↦→ e0, path-difference rows i ∈{2, . . . , k}↦→ ei − ei−1 (1 ↦→ e1), and antipodal annihilation rows
k + i ↦→ ei + ei+k − ek (1 ≤ i ≤ k − 1). Then:
(i) Ueven(k) A(D(C2k)) Ueven(k)⊤ =
( 0 1⊤ k
1k −2Ik
)
⊕ 0k−1 = A(D(K1,k)) ⊕ 0k−1.
2

0 1 2 3 4 5 6 7
Collapsed basis index
0
1
2
3
4
5
6
7 Collapsed basis index
03 × 3
(a) Even Cycle Collapse Ueven (C8) U ⊤ even
C4□C4 C4□C6 C6□C6 C6□C8 C4□C4□C6 C6□C6□C6
101
102
Dimension (log scale)
(b) Even Torus Collapse to D(K1, SE) ⊕ 0
Ambient N = ∏(2ki)
Star rank SE + 1
−2
−1
0
1
2
Entry value
Figure 1: (a) Antipodal annihilation Ueven(4) A(D(C8)) Ueven(4)⊤ = A(D(K1,4)) ⊕ 03. (b) Ambient
even-torus dimension N = ∏(2ki) compared against the collapsed star rank SE + 1.
(ii) For any even cycles C2k1 , . . . , C2kr (r ≥ 1, ki ≥ 2) with SE = ∑r i=1 ki, N = ∏r i=1(2ki),
D(C2k1 □ ··· □ C2kr ) ∼Z D(K1,SE ) ⊕ 0N −1−SE ,
and hence SNF(D(C2k1 □ ··· □ C2kr )) = (12, 2SE −2, 2SE , 0N −1−SE ).
Proof. At the antipodal vertex k, (2) with i = 0 gives d(k, j) = k − d(0, j) for all j, so d2k[k] = k
and (B2k)k,j = d(k, j) − k − d(0, j) = −2d(0, j). For any 1 ≤ i ≤ k − 1, the shifted border satisfies
(d2k)i + (d2k)i+k − (d2k)k = i + (k − i) − k = 0, while for every 1 ≤ j ≤ 2k − 1,
(B2k)i,j + (B2k)i+k,j − (B2k)k,j =
(
d(i, j) + d(i + k, j) − k
)
−
(
d(i, 0) + d(i + k, 0) − k
)
= 0
by (2). Thus rows and columns k + 1, . . . , 2k − 1 vanish identically after Ueven(k) congruence. On
the surviving shortest-path arc {0, 1, . . . , k}, d2k[i] = i and d(i, j) = |i − j| = i + j − 2 min(i, j),
matching the path Pk+1 whose difference basis ei − ei−1 produces
(
1k, −2Ik
)
, proving (i). For (ii),
Proposition 1.1 gives D(C2k1 □ ··· □ C2kr ) ∼Z A(D(C2k1 ), . . . , D(C2kr )) ⊕ 0N −1−∑r i=1(2ki−1). Since
(Ueven(ki))0,: = e⊤ 0 and (Ueven(ki)):,0 = e0, the (2ki − 1) × (2ki − 1) block ~Ui = Ueven(ki)[1:, 1:] lies in
SL2ki−1(Z) and satisfies diag(1, ~U1, . . . , ~Ur) ∈ SL1+∑(2ki−1)(Z), acting independently on each factor
block (d2ki , B2ki ) to produce A(D(K1,SE ))⊕0N −1−SE (where A(D(K1,SE )) is the (SE +1)×(SE +1)
matrix with row/col 0 equal to (0, 1⊤ SE ) and bottom-right block −2ISE ). If SE ≥ 2, subtracting row 1
from rows 2, . . . , SE and col 1 from cols 2, . . . , SE isolates border pivots (0, 1) = (1, 0) = 1, clearing
row/col 1 into
(0 1
1 0
)
⊕ (−2)(ISE −1 + JSE −1). Inside ISE −1 + JSE −1, adding cols 2, . . . , SE − 1
to col 1 sets col 1 to SE 1, and subtracting row 1 from rows 2, . . . , SE − 1 leaves col 1 equal to
SE e1 above ISE −2, yielding SNF(−2(ISE −1 + JSE −1)) = (2SE −2, 2SE ) and hence SNF(D(K1,SE )) =
(12, 2SE −2, 2SE ) (consistent also for r = 1, k1 ≥ 2 since SE ≥ 2).
3

3 Constructive Schur–Hessenberg Collapse of Odd Cycles and
Odd Tori
For an odd cycle C2m+1 (m ≥ 1, n = 2m + 1), distances increase around {1, . . . , m} and decrease
around {m + 1, . . . , 2m}. Passing to the consecutive edge-difference congruence Ln ∈ SLn(Z)
defined by (Ln)0,0 = 1, (Ln)0,j = (Ln)i,0 = 0 (1 ≤ i, j ≤ 2m), and (Ln)i,j = δi,j − δi−1,j [i ≥ 2]
(1 ≤ i, j ≤ 2m) transforms dn[j] − dn[j − 1] to +1 on 1 ≤ j ≤ m, 0 at j = m + 1 (since
dn[m + 1] = dn[m] = m), and −1 on m + 2 ≤ j ≤ 2m, while the second difference (d(i, j) − d(i −
1, j)) − (d(i, j − 1) − d(i − 1, j − 1)) vanishes off the diagonal except on the two antipodal cut
diagonals j − i ∈{m, m + 1} (1 ≤ i ≤ m, m + 1 ≤ j ≤ 2m). This exposes an exact symmetric block
decomposition of ~Bn = Ln[1:, 1:] Bn Ln[1:, 1:]⊤:
LnA(D(Cn))L⊤ n =


0 1⊤ m −f ⊤ m
1m −2Im Tm
−fm T ⊤ m −2Im

 , (3)
where fm = (0, 1, . . . , 1)⊤ ∈ Zm and Tm ∈ SLm(Z) is the unit upper-bidiagonal matrix (Tm)i,j =
δi,j + δi+1,j , whose exact integer inverse is (T −1 m )i,j = (−1)j−i[j ≥ i].
Lemma 3.1 (Odd-Cycle Core Factorization). For every m ≥ 1 and n = 2m + 1, there exist
explicit unimodular matrices Uodd(m), Vodd(m) ∈ GLn(Z) (| det Uodd| = | det Vodd| = 1) satisfying
the border-gluing invariants (Uodd(m)):,0 = e2m−1 and (Vodd(m))0,: = e⊤ 2m−1 such that
Uodd(m) A(D(C2m+1)) Vodd(m) = I2m−1 ⊕
( 0 1
m(m + 1) −(2m + 1)
)
.
Proof. Starting from (3) (whose congruence Ln ∈ SLn(Z) preserves det A(D(C2m+1)) =
det D(C2m+1) = +m(m + 1) [4]), multiply row-block 1 (indices {1, . . . , m}) on the left by
T −1 m and add 2T −1 m times col-block 2 ({m + 1, . . . , 2m}) on the right into col-block 1. Since
(f ⊤ mT −1 m )j = ∑j i=2(−1)j−i = 1[j even], row 0 on col-block 1 becomes a⊤ m := 1⊤ m − 2f ⊤ mT −1 m =
(1, −1, 1, . . . , (−1)m−1), while the top-right m × m pivot becomes T −1 m Tm = Im. Clearing border
row 0 on col-block 2 via R0 ← R0 + f ⊤ mR1, col 0 on row-block 1 via C0 ← C0 − C2(T −1 m 1m), and
row-block 2 on col-block 2 via R2 ← R2 + 2R1 (all determinant-1 elementary shears) and swapping
col-block 1 with col-block 2 (contributing factor (−1)m2 = (−1)m to the matrix determinant) iso-
lates Im and places on ({0}∪{m + 1, . . . , 2m}) × ({0}∪{m + 1, . . . , 2m}) the (m + 1) × (m + 1)
Schur matrix
Km =
( cm a⊤ m
bm T ⊤ m − 4T −1 m
)
, cm = f ⊤ mT −1 m 1m =
m∑
j=1
1[j even] =
⌊ m
2
⌋
,
where bm = −fm + 2T −1 m 1m. Notice T ⊤ m − 4T −1 m = T −1 m (TmT ⊤ m − 4Im) = −T −1 m Mm, where
Mm := 4Im − TmT ⊤ m = tridiag(−1; 2, . . . , 2, 3; −1) satisfies det M1 = 3, det M2 = 5, and
det Mm = 2 det Mm−1 − det Mm−2 (m ≥ 3) by cofactor expansion, so det Mm = 2m + 1 and
hence
det(T ⊤ m − 4T −1 m ) = (−1)m det(T −1 m ) det Mm = (−1)m(2m + 1) (det Tm = 1).
Write T ⊤ m = Im + S (Si,j = δi,j+1). For every 1 ≤ j ≤ m − 1, consecutive columns of T −1 m
satisfy (T −1 m ):,j + (T −1 m ):,j+1 = ej+1, so (T −1 m T ⊤ m ):,j = S:,j while column m equals (T −1 m ):,m. Right-
multiplying columns {1, . . . , m} of Km by T ⊤ m ∈ SLm(Z) turns a⊤ mT ⊤ m = (0, . . . , 0, (−1)m−1) and
4

converts the first m − 1 columns of (T ⊤ m − 4T −1 m )T ⊤ m into Im + 2S + S2 − 4S = Im − 2S + S2,
a unit-diagonal lower-triangular Toeplitz band with subdiagonals −2 and +1 (leaving column m
equal to em −4(T −1 m ):,m). Eliminating from top to bottom along unit diagonal entries {1, . . . , m−1}
(det = +1) isolates Im−1 without modifying border row 0 (already zero on columns 1, . . . , m − 1).
Since all unit-diagonal shears preserve det((T ⊤ m −4T −1 m )T ⊤ m ) = (−1)m(2m+1), symmetrically placing
the 2m − 1 isolated unit pivots before {0, 2m} preserves determinant sign (+1) and yields a 2 × 2
block (⌊m/2⌋ (−1)m−1
˜bm (−1)m(2m + 1)
)
.
Subtracting (−1)m−1⌊m/2⌋ times column 2m from column 0 clears (0, 0) ↦→ 0 (det = +1), and
multiplying column 2m alone by (−1)m−1 sets (0, 1) = +1 and (1, 1) = (−1)2m−1(2m + 1) =
−(2m+1). Neither row 0 nor column 0 is ever added into the I2m−1 pivot rows/columns, preserving
(Uodd(m)):,0 = e2m−1 and (Vodd(m))0,: = e⊤ 2m−1. Finally, the net determinant product of all trans-
formations is det Uodd(m) det Vodd(m) = (−1)m(−1)m−1 = −1, so −˜b′ m = det
( 0 1
˜b′ m −(2m + 1)
)
=
− det D(C2m+1) = −m(m + 1), forcing ˜b′ m = m(m + 1).
Theorem 3.2 (Exact SNF of Arbitrary Odd Tori). Let s ≥ 2 and let Cn1 , . . . , Cns be arbitrary odd
cycles with nj = 2mj + 1 ≥ 3 and µj = mj (mj + 1). For every j, (2mj + 1)2 − 4mj (mj + 1) = 1,
so gcd(µj , nj ) = 1. Inside A(D(Cn1 ), . . . , D(Cns )), Lemma 3.1 applies block-by-block, producing
unimodular equivalence
D(Cn1 □ ··· □ Cns ) ∼Z I∑s j=1(nj −2) ⊕ M odd s+1 (µ, n) ⊕ 0N −1−∑s j=1(nj −1),
where M odd s+1 (µ, n) has row 0 = [0, 1, . . . , 1], col 0 = [0, µ1, . . . , µs]⊤, and diagonal − diag(n1, . . . , ns).
Consequently, s1 = s2 = 1 in M odd s+1 , Dr = gcd|S|=r−2 ∏ j∈S nj for 3 ≤ r ≤ s, and ss+1 = ∆odd/Ds
where ∆odd = ∑s j=1 µj ∏ ℓ̸=j nℓ.
Proof. By Proposition 1.1, D(Cn1 □···□Cns ) ∼Z A(D(Cn1 ), . . . , D(Cns ))⊕0N −1−∑s j=1(nj −1). Since
(Uodd(mj )):,0 = e2mj −1 and (Vodd(mj ))0,: = e⊤ 2mj −1 in Lemma 3.1, the blockwise unimodular pairs
acting on {0}∪ Bj preserve border alignment across distinct blocks j ⁄= ℓ and zero out the (0, 0)-
shifts independently via each factor’s (0, 1)-unit column, collapsing A(D(Cn1 ), . . . , D(Cns )) directly
to I∑s
j=1(2mj −1) ⊕ M odd s+1 (µ, n).
Entry (0, 1) = 1 gives D1 = 1, and because s ≥ 2, the 2 × 2 minors on {0, 1}×{1, 2} and
{0, 1}×{0, 2} equal det( 1 1 −n1 0 ) = n1 and det( 0 1 µ1 0 ) = −µ1, so gcd(µ1, n1) = 1 forces D2 = 1
and s1 = s2 = 1. For 3 ≤ r ≤ s, put gr−2 = gcd|S|=r−2
∏
j∈S nj . Every r × r minor of M odd s+1
expands along row 0 and column 0 as 0, ± ∏ j∈S′ nj (|S′|≥ r − 1), ±µa ∏ j∈S nj (|S| = r − 2), or
(−1)r−1 ∑ t∈R′ µt ∏ u∈R′\{t} nu (|R′| = r − 1), every summand containing a product of at least r − 2
diagonal moduli nj , so gr−2 | Dr. Conversely, for any S ⊆{1, . . . , s} with |S| = r − 2 ≤ s − 2,
choosing two distinct indices a, b /∈ S yields the r × r minors on ({0, a}∪ S) × ({b, a}∪ S) equal
to ±na
∏
j∈S nj and on ({0, a}∪ S) × ({0, b}∪ S) equal to ±µa
∏
j∈S nj . Since gcd(µa, na) = 1,
Dr | ∏ j∈S nj for all |S| = r − 2, forcing Dr = gr−2. Expanding | det M odd s+1 | along row 0 and col 0
yields ∆odd and hence ss+1 = ∆odd/Ds.
4 Unified Tree–Cycle–Hamming Master Law
Synthesizing Theorem 2.1, Lemma 3.1, rooted tree congruence, and complete-graph collapse solves
the entire multi-family product class inside Proposition 1.1’s arrow core.
5

3 5 7 9 11 13 15
Odd cycle length n = 2m + 1
0
10
20
30
40
50Invariant value
Bezout: (2m + 1)2 − 4m(m + 1) = 1
(a) Coprime Signature Pair (μm, 2m + 1) on C2m + 1
Top factor μm = m(m + 1) = det D(C2m + 1)
Diophantine parameter n = 2m + 1 = |det Bn|
0 100 200 300 400
Top invariant factor stop = Δodd/Ds
C3□C3□C3
C3□C3□C5
C3□C5□C5
C5□C5□C5
C3□C5□C7
(3, 18)
(1, 114)
(1, 230)
(5, 90)
(1, 376)
(b) Exact 3-Torus Factors (ss, stop)
Figure 2: (a) Coprime odd-cycle parameters µm = m(m + 1) and n = 2m + 1 satisfying (2m + 1)2 −
4m(m + 1) = 1. (b) Exact invariant factor pairs (ss, stop) across 3-dimensional odd tori.
Lemma 4.1 (Border-Preserving Tree and Clique Reductions). (i) For any tree T on nT ≥ 2
vertices rooted at 0 in topological order (parent p(u) < u for u ≥ 1), let RT ∈ SLnT (Z) map
e0 ↦→ e0, eu ↦→ eu when p(u) = 0, and eu ↦→ eu − ep(u) when p(u) ≥ 1. Then (RT ):,0 = e0,
(RT )0,: = e⊤ 0 , and RT A(D(T ))R⊤ T = A(D(K2), . . . , D(K2)) (nT − 1 copies of (1, −2)).
(ii) For any complete graph Kq (q ≥ 2), there exist Uq, Vq ∈ GLq(Z) with (Uq):,0 = eq−2 and
(Vq)0,: = e⊤ q−2 such that
UqA(D(Kq))Vq = Iq−2 ⊕
( 0 1
q − 1 −q
)
.
Proof. For (i), since p(u) ≥ 1 for eu − ep(u) while p(u) = 0 leaves eu fixed, (RT ):,0 = e0 and
(RT )0,: = e⊤ 0 hold identically. For any u ≥ 1, the border entry is dT (0, u) = 1 when p(u) = 0 and
dT (0, u) − dT (0, p(u)) = 1 when p(u) ≥ 1, giving 1nT −1. Using dT (x, y) = dT (x, 0) + dT (0, y) −
2 dT (0, lca(x, y)) makes (BT )x,y = −2 dT (0, lca(x, y)) (vanishing if either vertex is 0, as lca(u, 0) = 0),
so replacing eu (p(u) ≥ 1) by eu − ep(u) gives bilinear product −2δu,v for all u, v ≥ 1, yielding
−2InT −1. For (ii), dKq = 1q−1 and BKq = −(Iq−1 + Jq−1). Adding rows 2, . . . , q − 1 into row 1
turns row 1 into (q − 1, −q1⊤ q−1). Subtracting col 1 from cols 2, . . . , q − 1 zeroes cols 2, . . . , q − 1
in rows 0 and 1 and converts the (q − 2) × (q − 2) subblock on {2, . . . , q − 1} to −Iq−2. Pivoting
on −Iq−2 clears cols 0 and 1 on rows 2, . . . , q − 1 via column operations C0 ← C0 + ∑q−1 j=2 Cj and
C1 ← C1 − ∑q−1 j=2 Cj (leaving rows 0 and 1 untouched), and negating/reordering indices isolates
Iq−2 ⊕
( 0 1
q − 1 −q
)
without ever adding row 0 or col 0 into any other row/column.
Given any list of coprime integer pairs P = ((µt, pt))D t=1 with pt ≥ 2 and gcd(µt, pt) = 1, define
the (D + 1) × (D + 1) bordered matrix
MD+1(P) =


0 1 ··· 1
µ1 −p1 0
... . . .
µD 0 −pD

 .
6

S_E=2
(C4)
S_E=3
(C6)
S_E=4
(C8)
S_E=5
(C4□C6)
50
60
70
80
90
100
110
120
Top invariant factor stop
(a) Mixed Even–Odd Torus Linear SE Growth
With C5: stop = 24 + 10SE (2SE − 2)
With C7: stop = 48 + 14SE (2SE − 2)
C4□C6□C5 C4□C6□C7 C4□C5□C5 P4□C6□C5
P4□Cat6□C4□C5□K4□K6
0
200
400
600
800
1000
Top invariant factor stop
74
118
340
84
934
(b) Unified Master Formula Across Hybrids
Figure 3: (a) Exact linear growth stop vs. even-torus total half-circumference SE across mixed
even–odd tori. (b) Unified master formula verified across tree–cycle–Hamming hybrids.
Theorem 4.2 (Unified Tree–Cycle–Hamming SNF Master Law). Let a, b, c, d ≥ 0 and let
G = (T1 □ ··· □ Ta) □ (C2k1 □ ··· □ C2kb ) □ (Kq1 □ ··· □ Kqc ) □ (C2m1+1 □ ··· □ C2md+1),
where |V (Ti)|≥ 2, kj ≥ 2, qℓ ≥ 2, and mr ≥ 1. Put ST = ∑a i=1(|V (Ti)|− 1) and SE = ∑b j=1 kj ,
and form the signature list of D = ST + SE + c + d coprime pairs
P =
(
(1, 2)×(ST +SE ), (qℓ − 1, qℓ)c ℓ=1, (mr(mr + 1), 2mr + 1)d r=1 ) = ( (µt, pt) )D t=1.
Let E1 = ∑c ℓ=1(qℓ − 2) + ∑d r=1(2mr − 1), N = |V (G)|, and ∆P = ∑D t=1 µt ∏ u̸=t pu. Define D2 = 1
and, for 3 ≤ r ≤ D, Dr = gcd|S|=r−2
∏
t∈S pt. Whenever D ≥ 2:
(i) D(G) ∼Z IE1 ⊕ MD+1(P) ⊕ 0N −E1−D−1, so rank D(G) = E1 + D + 1.
(ii) Its positive invariant factors are (1E1+2, s3, . . . , sD, sD+1) where sr = Dr/Dr−1 (3 ≤ r ≤ D)
and sD+1 = ∆P /DD.
Proof. For (i), apply Proposition 1.1 to collapse D(G) onto A(D(G1), . . . , D(Ga+b+c+d)) ⊕
0N −1−∑(nk −1). Since the unimodular factor transformations in Theorem 2.1(i) (Ueven(kj )),
Lemma 3.1 (Uodd(mr), Vodd(mr)), and Lemma 4.1(i)–(ii) (RTi , Uqℓ , Vqℓ ) all preserve row/column 0
alignment across distinct blocks while each (0, 0)-shift from Lemma 3.1 clears via its own (0, 1)-pivot
column, applying them block-by-block collapses the arrow core directly to IE1 ⊕MD+1(P)⊕0∑(kj −1),
giving rank D(G) = E1 + D + 1 since det MD+1(P) = (−1)D∆P ⁄= 0. For (ii), D ≥ 2 im-
plies (0, 1) = 1 so D1 = 1, while the 2 × 2 minors on {0, 1}×{1, 2} and {0, 1}×{0, 2} equal
p1 and −µ1, so gcd(µ1, p1) = 1 forces D2 = 1 and s1 = s2 = 1 in MD+1(P) (which already
completes D = 2 with s3 = ∆P /D2 = ∆P ). Under the Bezout identities 1 · 2 − 1 · 1 = 1,
1 · qℓ − 1 · (qℓ − 1) = 1, and (2mr + 1)2 − 4mr(mr + 1) = 1, the two-sided r × r minor proof of
Theorem 3.2 proves Dr = gcd|S|=r−2
∏
t∈S pt for all 3 ≤ r ≤ D, while column-0/row-0 expansion
gives | det MD+1(P)| = ∆P .
7

5 Exact Computational & Formal Verification
All analytical theorems are verified in pure integer arithmetic (ast_floats = 0, ast_divs =
0) via verify_f132_cycle_torus_distance_snf.py (1,660/1,660 assertions covering explicit
unimodular gluing matrices Ueven, (Uodd, Vodd), rooted tree congruences RT , and clique pairs
(Uq, Vq) with (Uq):,0 = eq−2, (Vq)0,: = e⊤ q−2, full Cartesian tensor SNFs up to N ≤ 36 for
pure even tori, N ≤ 45 for pure odd tori, and N ≤ 40 for mixed tree–cycle–clique hy-
brids, and arrow-core SNFs up to N = 11,520 including Cat6 defined as the 6-vertex cater-
pillar with edges {(0, 1), (1, 2), (1, 3), (2, 4), (4, 5)}). Additionally, 16 Lean 4.36.0 theorems in
CycleTorusDistanceSNFCore.lean compile under -DwarningAsError=true with axioms strictly
confined to [propext, Quot.sound]; as an auxiliary check, the Lean module formalizes scalar in-
teger arithmetic, Bezout coprimality, and small 2 × 2/diagonal determinant identities rather than
general matrix SNF theorems (Table 1).
Table 1: Verified closed-form nonzero SNF benchmarks across even, odd, mixed, and unified prod-
ucts.
Product Graph N Core Rank Exact Nonzero SNF(D)
C6 □ C8 (SE = 7) 48 8 (12, 25, 14)
C5 □ C5 □ C5 125 13 (111, 5, 90)
C4 □ C6 □ C5 (SE = 5) 120 10 (16, 23, 74)
P4 □ C6 □ C5 120 11 (16, 24, 84)
P4 □ Cat6 □ C4 □ C5 □ K4 □ K6 11,520 23 (112, 210, 934)
References
[1] G. Aalipour, A. Abiad, Z. Berikkyzy, J. Cummings, J. De Silva, W. Gao, K. Heysse, L. Hogben,
F. H. J. Kenter, J. C.-H. Lin, and M. Tait, On the distance spectra of graphs, Linear Algebra
and its Applications 497 (2016), 66–87.
[2] R. B. Bapat and S. Sivasubramanian, Smith normal form of a distance matrix inspired by the
four-point condition, Linear Algebra and its Applications 603 (2020), 301–312.
[3] R. L. Graham and H. O. Pollak, On the addressing problem for loop switching, Bell System
Technical Journal 50 (1971), 2495–2519.
[4] Y. Hou and C. Woo, Distance unimodular equivalence of graphs, Linear and Multilinear Algebra
56 (2008), no. 6, 611–626.
8
