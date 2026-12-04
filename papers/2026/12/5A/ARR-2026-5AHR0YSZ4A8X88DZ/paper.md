# Integral Smith Normal Forms of Crown Graphs Across Adjacency, Laplacian, Signless Laplacian, and Distance Operators and of Mobius Ladders via Mod-6, Chebyshev, and Pell-Lucas Collapse

- **AIRR ID:** `ARR-2026-5AHR0YSZ4A8X88DZ` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We determine integral Smith Normal Forms (SNFs) over Z for crown graphs S_n^0 = K_{n,n} - n K_2 (n >= 3) across (A, L, Q, D) and Mobius ladders M_{2n} (n >= 3) across (A, L, D). First, for S_n^0, difference-basis reductions recover SNF(A) = (1^{2n-2}, n-1, n-1) and Q ~= L (SNF = (1^n, n-2, (n(n-2))^{n-3}, n(n-1)(n-2), 0)), while newly solving D(S_n^0) completely: n-1 antipodal pairs collapse and a 2x2 terminal block of determinant -3(n-4) yields the unique rank-4 singularity at n = 4 and SNF(D(S_n^0)) = (1^2, 2^{n-3}, 2 g_3, 6(n-4)/g_3, 0^{n-1}) for n >= 5 (g_3 = gcd(3, n-4)). Second, for M_{2n}, rung-pair block elimination establishes the mod-6 adjacency law constructively and isolates a 4x4 Chebyshev Laplacian transfer system (T_m(2), V_m(2)), including the g' = gcd(m, T_m(2)) cyclic summand for even n = 2m (verified at n = 28, M_{56} where g' = 7). Third, circulant second-difference reduction exposes an extreme parity bifurcation in D(M_{2n}): odd n forces s_1 = s_2 = 1, 2 | s_{i>=3}, and (1^2, 2^{2n-3}, (n+1)^2 - 2) verified for n in {3,5,...,19}, whereas for all even n = 2m >= 4 CRT splitting and Pell-Lucas modulus congruence prove SNF(D(M_{4m})) = (1^{4m-3}, g_m, H_m, H_m P_m / g_m) with P_m = 2m^2+2m-1 and g_m = gcd(H_m, P_m). Backed by 122/122 zero-float Python assertions through n = 196 and 16 Lean 4.36.0 core theorems under -DwarningAsError=true.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Crown Graphs Across
Adjacency, Laplacian, Signless Laplacian, and Distance
Operators and of Möbius Ladders via Mod-6,
Chebyshev, and Pell–Lucas Collapse
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We study integral Smith Normal Forms (SNF) over Z for two canonical symmetric graph fam-
ilies across structural and shortest-path metric operators: crown graphs S0 n = Kn,n−nK2 (n ≥ 3)
across adjacency A, combinatorial Laplacian L, signless Laplacian Q, and shortest-path distance
D, and Möbius ladders M2n (n ≥ 3) across A, L, and D. While earlier work obtained SNF(A)
via group abelianization and SNF(L) via covering/circulant methods, we unify (A, L, Q, D) via
elementary unimodular matrix reductions and establish exact closed-form distance SNFs. First,
for crown graphs S0 n, difference-basis reductions reproduce SNF(A(S0 n)) = (12n−2, n − 1, n − 1)
and Q(S0 n) ∼=Z L(S0 n) (SNF = (1n, n − 2, (n(n − 2))n−3, n(n − 1)(n − 2), 0)), and newly solve
the distance matrix D(S0 n) completely: n − 1 antipodal pairs collapse to zero and a 2 × 2
terminal block of determinant −3(n − 4) yields the unique rank-4 singularity at n = 4 and
SNF(D(S0 n)) = (12, 2n−3, 2g3, 6(n − 4)/g3, 0n−1) for n ≥ 5 (g3 = gcd(3, n − 4)). Second, for
Möbius ladders M2n, rung-pair block elimination collapses 2n − 4 layers unimodularly via
Uk+1 = −J Uk − Uk−1 (Uk+3 = J Uk, Uk+6 = Uk), proving the mod-6 adjacency law con-
structively alongside the ((B ⊕ B) plus coordinate permutation (1, 3, 2, 4)) block-triangularized
Chebyshev Laplacian transfer system (Tm(2), Vm(2)), including the missing g′ = gcd(m, Tm(2))
cyclic summand for even n = 2m (first nontrivial at n = 28, M56 where g′ = 7). Third,
circulant second-difference reduction (x − 2 + x−1)fn(x) exposes an extreme parity bifurca-
tion for D(M2n): odd n forces s1 = s2 = 1, 2 | s3, . . . , s2n, and Perron row sum (n+1)2 −2 2
(with full formula (12, 22n−3, (n + 1)2 − 2) verified for n ∈ {3, 5, . . . , 19}), whereas for all
even n = 2m ≥ 4 we prove unconditionally via odd-prime CRT splitting and the Pell–
Lucas modulus identity xm + 1 ≡ (−1)m−1Hm(Pellmx + Pellm−2) (mod x2 + 6x + 1) that
SNF(D(M4m)) = (14m−3, gm, Hm, HmPm/gm) (Pm = 2m2 + 2m − 1, gm = gcd(Hm, Pm), jump-
ing to g10 = 3 at M40). Zero-float Python checks pass 122/122 assertions through full n = 28
(M56) and 4 × 4 boundary checks through n = 196 (ast_floats = 0, ast_divs = 0), sup-
ported by 16 public Lean 4.36.0 theorems under -DwarningAsError=true.
1 Introduction and Related Work
Understanding how different integer graph matrices—the adjacency matrix A, combinatorial Lapla-
cian L = ∆ − A, signless Laplacian Q = ∆ + A, and shortest-path distance matrix D—extract com-
plementary arithmetic torsion from a shared combinatorial topology is a central theme in algebraic
graph theory [5, 2, 3]. In prior literature, Williams [7] determined SNF(A(S0 n)) and SNF(A(M2n))
1
AIRR.SCIENCE  ·  ARR-2026-5AHR0YSZ4A8X88DZ v1  [Frontier Mathematic...]  4 Dec 2026

by abelianizing cyclically presented groups, Reiner and Tseng [6] obtained SNF(L(S0 n)) within
covering/signed-graph critical-group theory, Chen, Hou, and Woo [1] computed SNF(L(M2n)) via
Chebyshev recurrences, and Hou and Woo [4] analyzed distance unimodular equivalences on ba-
sic graph classes. Our contribution places (A, L, Q) in a uniform unimodular block-elimination
framework—extending (L, Q) on S0 n via diag(In, −In) congruence and casting A(M2n) and L(M2n)
into an explicit 4 × 4 integer boundary system—while establishing the genuinely new closed-form
shortest-path distance SNF classifications for both D(S0 n) (all n ≥ 3) and D(M2n) (complete for
all even n = 2m ≥ 4, plus odd-n universal 2-torsion).
We write M ∼=Z M ′ for unimodular congruence (M ′ = U M U ⊤, U ∈ GLN (Z)) and M ∼Z M ′ for
unimodular equivalence (M ′ = U M V , U, V ∈ GLN (Z)), ordered so s1 | s2 |···| sr precede zeros in
SNF(M ). Section 2 establishes complete closed-form SNFs of S0 n across A, L, Q, D. Section 3 derives
the rung-pair transfer reduction of M2n across A, L, and the circulant second-difference parity
dichotomy for D(M2n). Section 4 reports our zero-float Python certificates and Lean 4.36.0 auxiliary
verification kernel, stating explicitly what is formalized analytically versus computationally.
2 Complete Four-Operator SNF Theory of Crown Graphs
Let n ≥ 3 and label the bipartition of the crown graph S0 n = Kn,n − nK2 as U = {u0, . . . , un−1}
and V = {v0, . . . , vn−1}, with edges {ui, vj } for all i ⁄= j. Then S0 n is connected, (n − 1)-regular,
bipartite, and has diameter 3.
Theorem 2.1 (Crown Graph Multi-Operator SNFs). For every integer n ≥ 3, the crown graph S0 n
on 2n vertices satisfies:
(i) Adjacency [7]: SNF(A(S0 n)) = (12n−2, n − 1, n − 1).
(ii) Laplacian & Signless Laplacian [6]: Q(S0 n) ∼=Z L(S0 n), and both satisfy
SNF(L(S0 n)) = SNF(Q(S0 n)) = ( 1n, n − 2, (n(n − 2))n−3, n(n − 1)(n − 2), 0 ) .
(iii) Distance Matrix: Putting g3 = gcd(3, n − 4), D(S0 n) has nullity n − 1 for n ⁄= 4 vs. nullity
4 at n = 4, with exact invariant factors
SNF(D(S0 n)) =



(12, 2, 6, 02), n = 3,
(12, 2, 6, 04), n = 4,(
12, 2n−3, 2g3, 6(n−4) g3 , 0n−1) , n ≥ 5.
Proof. In (U, V ) block order, A(S0 n) =
( 0 Jn − In
Jn − In 0
)
. In B = Jn − In, adding columns
2, . . . , n to column 1 turns column 1 into (n − 1)1n; subtracting row 1 from rows 2, . . . , n leaves
column 1 equal to (n − 1)e1 and rows/columns {2, . . . , n} equal to −In−1, clearing row 1 to yield
B ∼Z In−1 ⊕ (n − 1) and proving (i).
For (ii), bipartite diagonal conjugation D± = diag(In, −In) ∈ GL2n(Z) gives D±Q(S0 n)D± =
L(S0 n) =
((n − 1)In In − Jn
In − Jn (n − 1)In
)
. Define Pn ∈ SLn(Z) by (Pn)0,: = e⊤ 0 and (Pn)i,: = e⊤ i − e⊤ 0
(1 ≤ i ≤ n−1), whose inverse P −1 n has column 0 = 1n and columns j ≥ 1 = ej . Since PnInP −1 n = In
and PnJnP −1 n = e0(n, 1, . . . , 1), unimodular similarity diag(Pn, Pn)L(S0 n) diag(P −1 n , P −1 n ) zeroes
columns u0, v0 in all rows uj , vj (j ≥ 1), leaving on each (uj , vj ) pair a decoupled
(n − 1 1
1 n − 1
)
2

block with entries −1 only in (u0, vj ) and (v0, uj ). For 1 ≤ j ≤ n − 1, executing Ruj ← Ruj − (n −
1)Rvj , Rv0 ← Rv0 + Rvj , and Cvj ← Cvj − (n − 1)Cuj isolates In−1 at pivots (vj , uj ) = 1, leaving
on the (n + 1) × (n + 1) index pair (u0, v0, u1, . . . , un−1) × (u0, v0, v1, . . . , vn−1) the bordered matrix
with row u0 = (n − 1, −(n − 1), −1⊤ n−1), row v0 = (−(n − 1), n − 1, (n − 1)1⊤ n−1), and diagonal block
−n(n − 2)In−1 on (u1, . . . , un−1) × (v1, . . . , vn−1). Adding Rv0 ← Rv0 + Ru0 and Cv0 ← Cv0 + Cu0
makes column v0 identically zero (⊕ 01), leaving (n+1)×n on cols (u0, v1, . . . , vn−1). Subtracting Cv1
from Cv2 , . . . , Cvn−1 turns row u0 to (n−1, −1, 0, . . . , 0) and row v0 to (0, n−2, 0, . . . , 0); pivoting on
(u0, v1) = −1 via Rv0 ← Rv0 + (n − 2)Ru0 , Ru1 ← Ru1 − n(n − 2)Ru0 , and Cu0 ← Cu0 + (n − 1)Cv1
isolates I1 (total In), leaving n × (n − 1) on rows (v0, u1, u2, . . . , un−1) × (u0, v2, . . . , vn−1) with
Rv0 = ((n − 1)(n − 2), 0, . . . , 0), Ru1 = (−n(n − 1)(n − 2), n(n − 2)1⊤ n−2), and −n(n − 2)In−2
on {u2, . . . , un−1}×{v2, . . . , vn−1} (n − 2 ≥ 1 for all n ≥ 3). Finally, Ru1 ← Ru1 + ∑n−1 k=2 Ruk
clears row u1 in cols v2, . . . , vn−1, and Ru1 ← Ru1 + nRv0 annihilates row u1 completely, leaving
diag
(
(n − 1)(n − 2), n(n − 2)In−2
)
⊕ 01. Since gcd((n − 1)(n − 2), n(n − 2)) = n − 2 and lcm((n −
1)(n − 2), n(n − 2)) = n(n − 1)(n − 2), pairing (n − 1)(n − 2) with one of the n − 2 copies of n(n − 2)
leaves n − 3 copies of n(n − 2) alongside (n − 2) and n(n − 1)(n − 2), establishing (ii) for all n ≥ 3.
For (iii), shortest-path distances in S0 n are d(ui, uj ) = d(vi, vj ) = 2(1 − δi,j ) and d(ui, vj ) =
1 + 2δi,j (n ≥ 3). Under symmetric difference congruence diag(Pn, Pn)D(S0 n) diag(P ⊤ n , P ⊤ n ), every
vector eui +evi −eu0 −ev0 (1 ≤ i ≤ n−1) has constant 3 distance difference sum 0, so Rui ← Rui +Rvi
and Cui ← Cui + Cvi (1 ≤ i ≤ n − 1) annihilate n − 1 rows and columns identically (⊕ 0n−1). The
remaining (n+ 1)×(n+ 1) core on {u0, v0, v1, . . . , vn−1} has (u0, v0)-block
(0 3
3 0
)
, borders ∓21n−1,
and bottom-right block −2(In−1 + Jn−1). Adding row v1 into row v0 and column v1 into column v0
creates (u0, v′ 0) = (v′ 0, u0) = 3 − 2 = 1 (since 3 − 2 = 1!). Clearing row u0 and column u0
via Rvj ← Rvj + 2Rv′ 0 and Cvj ← Cvj + 2Cv′ 0 (1 ≤ j ≤ n − 1) alongside Rv1 ← Rv1 + 2Ru0
and Cv1 ← Cv1 + 2Cu0 (which annihilate the residual (v′ 0, v1) = (v1, v′ 0) = −2 couplings) isolates(0 1
1 0
)
∼Z I2 and leaves (−2) times
Kcrown(n) =
( 6 31⊤ n−2
31n−2 In−2 + Jn−2
)
.
Adding columns 3, . . . , n−1 into column 2 and subtracting row 2 from rows 3, . . . , n−1 isolates In−3
and compresses (1, 2) into the 2×2 matrix
(6 3(n − 2)
3 n − 1
)
, whose entry GCD is gcd(6, 3(n−2), 3, n−
1) = gcd(3, n − 4) = g3 and whose determinant is 6(n − 1) − 9(n − 2) = −3(n − 4). Multiplying
by −2 gives (2, 6) for n = 3, (6, 0) (creating one extra nullity!) for n = 4, and (2g3, 6(n − 4)/g3)
alongside 2n−3 for all n ≥ 5.
3 Möbius Ladders Across A, L, and D
Let n ≥ 3 and let M2n be the 3-regular Möbius ladder on vertex set {0, 1, . . . , 2n − 1} formed by
the 2n-cycle i ∼ i + 1 (mod 2n) together with diametral rungs i ∼ i + n (0 ≤ i ≤ n − 1).
Theorem 3.1 (Adjacency Mod-6 Periodicity of Möbius Ladders [7, cf.]). For every n ≥ 3,
SNF(A(M2n)) =



(12n−4, 04), n ≡ 3 (mod 6),
(12n−2, 02), n ≡ 0 (mod 6),
(12n−2, 3, 3), n ≡ 1, 5 (mod 6),
(12n−1, 3), n ≡ 2, 4 (mod 6).
3

4 6 8 10 12
Crown half-size n (S0 n = Kn, n − nK2, 2n vertices)
101
102
103
Invariant factor magnitude (log scale)
(a) Top Invariant Factors Across A, L, Q, D
s2n − 1(L) = s2n − 1(Q) = n(n − 1)(n − 2)
stop(D(S0 n )) (drop at n ≡ 1 (mod 3))
s2n(A) = n − 1
4 6 8 10 12
Crown half-size n
5
10
15
20
25Matrix rank / nullity count
(b) Crown Distance Rank Singularity (n = 4)
Ambient N = 2n
rank(D(S0 n )) (4 at n = 4, else n + 1)
Nullity 2n − rank(D)
Figure 1: (a) Top invariant factors of S0 n (n = 3 . . . 13) across A, L/Q, D, showing divisibility drops
at n ≡ 1 (mod 3). (b) Exact rank discontinuity rank D(S0 4 ) = 4 predicted by det = −3(n − 4).
Proof. Group vertices into n diametral rung pairs yi = (xi, xi+n)⊤ ∈ Z2 (0 ≤ i ≤ n − 1), and let
J =
(0 1
1 0
)
(J 2 = I2). On 1 ≤ i ≤ n−2, A(M2n)x = b reads yi−1+J yi+yi+1 = bi, while the twisted
wrap-around xn ∼ xn−1 and x0 ∼ x2n−1 gives J y0 +y1 +J yn−1 = b0 and J y0 +yn−2 +J yn−1 = bn−1.
Solving unimodularly for yi+1 from i = 1 to n − 2 pivots on the n − 2 superdiagonal I2 blocks,
isolating I2(n−2) and reducing yk to Uky1 − Uk−1y0 + (pivot shift) where U0 = 0, U1 = I2, and
Uk+1 = −J Uk − Uk−1. Direct evaluation gives
U0 = 0, U1 = I2, U2 = −J, U3 = J 2 − I2 = 0, U4 = J, U5 = −I2, U6 = 0,
so Uk+3 = J Uk and Uk+6 = J 2Uk = Uk identically for all k ≥ 0. Consequently, the surviving
4 × 4 boundary matrix CA(n) =
( J − J Un−2 I2 + J Un−1
J − Un−3 − J Un−2 Un−2 + J Un−1
)
depends solely on n mod
6. Direct evaluation across the six residues gives: at n ≡ 3 (mod 6) (U0 = 0, U1 = I2, U2 =
−J), every block cancels to CA ≡ 04×4; at n ≡ 0 (mod 6) (U3 = 0, U4 = J, U5 = −I2), CA =(J − I2 I2 − J
J − I2 0
)
∼Z (J − I2) ⊕ (J − I2) ∼Z I2 ⊕ 02; at n ≡ 1 (mod 6) (U4 = J, U5 = −I2, U6 = 0),
CA =
(2J I2
J −I2
)
∼Z 3J ⊕ (−I2) ∼Z I2 ⊕ 3I2; at n ≡ 5 (mod 6) (U2 = −J, U3 = 0, U4 = J),
CA =
( J 2I2
2J I2
)
∼Z (−3J) ⊕ I2 ∼Z I2 ⊕ 3I2; at n ≡ 2 (mod 6) (U5 = −I2, U6 = 0, U1 = I2),
CA =
( J I2 + J
I2 + J J
)
= J4 − I4 ∼Z I3 ⊕ (3); and at n ≡ 4 (mod 6) (U1 = I2, U2 = −J, U3 = 0),
CA =
(J + I2 I2
J −J
)
∼Z I2 ⊕ (I2 + 2J) ∼Z I3 ⊕ (3).
Theorem 3.2 (Laplacian Chebyshev Transfer Law [1, cf.]). Define Chebyshev sequences uk+1 =
4uk − uk−1 with u0 = 1, u1 = 2 (Tk(2)) and vk+1 = 4vk − vk−1 with v0 = 1, v1 = 3 (third-kind
Chebyshev Vk(2)). For every n ≥ 3:
(i) If n = 2m + 1 is odd (m ≥ 1) and g = gcd(n, vm), then SNF(L(M2n)) =(
12n−4, g, vm, 3nvm g , 0 ) .
4

(ii) If n = 2m is even (m ≥ 2) and g′ = gcd(m, um), then
SNF(L(M2n)) =



(
12n−4, g′, 2um, 2mum g′ , 0 ) if m is odd,
(
12n−4, g′, um, 4mum g′ , 0 ) if m is even.
(Notice g′ = 1 for all 2 ≤ m ≤ 13, recovering (12n−3, . . . ); the first nontrivial g′ > 1
drop occurs at n = 28, M56, where g′ = gcd(14, u14) = 7 gives SNF(L(M56)) =
(152, 7, 50,843,527, 406,748,216, 0).)
Proof. In the same rung coordinates yi = (xi, xi+n)⊤ with X = 3I2 − J, the Laplacian equations on
1 ≤ i ≤ n − 2 read Xyi − yi−1 − yi+1 = bi. Pivoting on the n − 2 superdiagonal −I2 blocks isolates
I2(n−2) and expresses yk = Sk−1(X)y1 − Sk−2(X)y0 (k ≥ 1), where S−1 = 0, S0 = I2, Sk+1(X) =
XSk(X) − Sk−1(X). Substituting into rows 0 and n − 1 yields the exact 4 × 4 integer boundary
system CL(n) =
(X + J Sn−3(X) −I2 − J Sn−2(X)
−J − Sn−2(X) Sn−1(X)
)
. Since Sk(4) ≡ k + 1 (mod 2) for all k ≥−1,
induction shows Sk(X) = k+1+Sk (4) 2 I2 + k+1−Sk (4) 2 J ∈ Z2×2. Conjugating by B ⊕ B where B =(1 1
0 1
)
∈ SL2(Z) maps each 2 × 2 block aI2 + bJ to
(a − b 0
b a + b
)
; subsequently applying the
coordinate permutation P = (1, 3, 2, 4) grouping the (1, −1) difference coordinates before the (1, 1)
sum coordinates transforms CL(n) into genuine 2 × 2 block lower-triangular form over Z:
P −1(B−1⊕B−1)CL(n)(B⊕B)P =


T−(n) 02×2
W (n) n
( 1 −1
−1 1
)

 , T−(n) =
( 4 − Sn−3(4) Sn−2(4) − 1
−(Sn−2(4) − 1) Sn−1(4)
)
.
Adding column 3 to column 4 and row 3 to row 4 over Z isolates the single scalar n in entry (3, 3)
and makes column 4 identically zero, leaving rows (1, 2, 4) supported on columns (1, 2) as the 3 × 2
block
[
T−(n); w4(n)
]
coupled to row 3 (w3(n), n) with w3(n) =
( n−4+Sn−3(4)
2 , − n−1+Sn−2(4) 2 ) and
w4(n) =
( Sn−3(4)+Sn−2(4)−5
2 , 1−Sn−2(4)−Sn−1(4) 2 ) .
Case (i), odd n = 2m + 1: Writing wk := Sk(4) + Sk−1(4) (w−1 = −1, w0 = 1, w1 = 5), Chebyshev
doubling yields T−(2m + 1) = vm
(−wm−2 wm−1
−wm−1 wm
)
(primitive with det = 6v2 m, so Sn−3(4) ≡ 4
(mod vm) and Sn−2(4) ≡ 1 (mod vm)) and w4(2m+1) = 3vm(Sm−2(4), −Sm−1(4)) ≡ 0 (mod 3vm),
so SNF([T−(2m + 1); w4]) = (vm, 3vm). Meanwhile w3(2m + 1) = 1 2 (n + vmwm−2, −(n + vmwm−1))
shows w3,1 + w3,2 ≡ 0 (mod vm) and 2w3,1 ≡ n (mod vm), so gcd(w3, vm) = gcd(n, vm) = g (odd).
Furthermore, expanding vm = 2−m ∑m j=0 ( n 2j ) 3m−j shows every j < m term satisfies v3( ( n 2j ) 3m−j ) ≥
v3(n) − v3(2m − 2j + 1) + (m − j) ≥ v3(n) (and j = m gives n), whence v3(vm) ≥ v3(n) and
gcd(3vm, n) = gcd(vm, n) = g. Thus adjoining (w3, n) to diag(vm, 3vm) gives determinant divisors
∆1 = gcd(w3, n, vm) = g, ∆2 = gcd(vmn, 3v2 m, vmw3) = vm gcd(n, 3vm, g) = gvm, and ∆3 = 3nv2 m,
yielding (g, vm, 3nvm/g, 0) [1].
Case (ii), even n = 2m: Chebyshev addition and Cassini identities give T−(2m) = 2umUm with
Um =
(−Sm−3(4) Sm−2(4)
−Sm−2(4) Sm−1(4)
)
∈ SL2(Z) (det Um = S2 m−2 − Sm−1Sm−3 = 1). Multiplying on the
right by U −1 m ⊕ (1) maps T−(2m) ↦→ 2umI2, w4(2m) = um(Sm−3 + Sm−2, −(Sm−2 + Sm−1)) ↦→
(−um, −um), and w3(2m) ↦→ (mvm−1 − um, −mvm−2) (using vk−1 = Sk−1(4) − Sk−2(4)). Sub-
tracting column 1 from column 2 sends w4(2m) ↦→ (−um, 0), T−(2m) ↦→
(2um −2um
0 2um
)
, and
5

3 4 5 6 7 8 9 10 11 12 13 14
Half-order n of Möbius ladder M2n
0
1
2
3
4
5
Adjacency nullity nullity(A(M2n)) 4
2
4
2
(a) Exact Mod-6 Periodicity of nullity(A(M2n))
3 4 5 6 7 8 9 10 11 12 13 14
Half-order n of Möbius ladder M2n
101
102
103
Chebyshev torsion modulus (log scale)
(b) Exponential Chebyshev Torsion in SNF(L(M2n))
Odd n: Vm(2) (m = (n − 1)/2)
Even n: Tm(2) (m = n/2)
Figure 2: (a) Exact mod-6 nullity pattern of A(M2n) from Uk+6 = Uk. (b) Exponential Chebyshev
torsion moduli Vm(2) and Tm(2) governing SNF(L(M2n)).
w3(2m) ↦→ (mvm−1 − um, um − 2mum−1) (using vm−2 + vm−1 = 2um−1). Adding 2w4 to row 1,
adding row 1 to row 2 to cancel it, and reordering {w4, row 1, w3} reduces the nonzero 3 × 3 core
by integer (Z) elimination to


um 0 0
0 2um 0
d1 d2 2m

 , d1 = mvm−1 − um, d2 = um − 2mum−1.
Since 2um = vm + vm−1, vmvm−2 − v2 m−1 = −2, and all vk are odd, gcd(um, vm−1) = 1. Therefore
the 1 × 1 minor gcd is ∆1 = gcd(um, mvm−1, 2mum−1, 2m) = gcd(m, um) = g′. The 2 × 2 minors
are 2u2 m, 2mum, 4mum, umd2, 2umd1, whose gcd factors as ∆2 = um gcd(2um, 2m, 2mvm−1, um −
2mum−1) = um gcd(2g′, um − 2mum−1). Because uk ≡ k + 1 (mod 2): for odd m, um is even and
g′ is odd, so 2g′ | (um − 2mum−1) gives ∆2 = 2g′um; for even m, um is odd, so um − 2mum−1 is
odd and ∆2 = g′um. Dividing ∆3 = 4mu2 m by ∆2 yields 2mum g′ (odd m) and 4mum g′ (even m).
Now consider the shortest-path distance matrix D(M2n). Because M2n is vertex-transitive
under cyclic shift i ↦→ i + 1 (mod 2n), D(M2n) is a circulant matrix generated by fn(x) =∑2n−1
j=0 d(0, j)xj ∈ Z[x]/(x2n − 1).
Theorem 3.3 (Metric Parity Bifurcation & Pell–Lucas Law for D(M2n)). Define half Pell–Lucas
numbers by H1 = 1, H2 = 3, Hk+1 = 2Hk + Hk−1 (k ≥ 2), Pm = 2m2 + 2m − 1, and gm =
gcd(Hm, Pm).
(i) Odd n = 2m + 1 (m ≥ 1): Proved for all odd n ≥ 3 that s1 = s2 = 1, 2 | s3 |···| s2n,
and the Perron row sum equals (n+1)2−2 2 ; exact computation over n ∈{3, 5, . . . , 19} matches
SNF(D(M2n)) =
(
12, 22n−3, (n + 1)2 − 2 ) .
(ii) Even n = 2m (m ≥ 2): For all m ≥ 2, | det D(M4m)| = H 2 mPm is odd, and the xm = −1
congruence xm + 1 ≡ (−1)m−1Hm(Pellmx + Pellm−2) (mod x2 + 6x + 1) unconditionally
establishes the global integral SNF (verified explicitly through n = 20, capturing g10 = 3 at
M40):
SNF(D(M4m)) =
(
14m−3, gm, Hm, HmPm gm
)
.
6

Proof. Let Ldiﬀ ∈ SL2n(Z) be the lower-unitriangular matrix with (Ldiﬀ )0,0 = (Ldiﬀ )1,1 = 1 and
rows k ∈{2, . . . , 2n − 1} given by e⊤ k − 2e⊤ k−1 + e⊤ k−2. Acting on circulant generator fn(x), the
second-difference polynomial gn(x) ≡ (x − 2 + x−1)fn(x) (mod x2n − 1) is sparse:
Odd n = 2m + 1: From d(0, 0..n) = (0, 1, . . . , m + 1, m, . . . , 1) and d(0, n..2n − 1) = (1, . . . , m +
1, m, . . . , 1), we obtain gn(x) = 2(1 − xm+1) + 2xn(1 − xm), so rows 2 . . . 2n − 1 of Ldiﬀ D(M2n)L⊤ diﬀ
and borders {0, 1}×{2, . . . , 2n − 1} have purely even entries. Since d(0, 0) = 0 and d(0, 1) = 1,
pivoting on (0, 1) = (1, 0) = 1 isolates I2 (s1 = s2 = 1) while preserving parity on the remaining
(2n − 2) × (2n − 2) subblock, proving 2 | s3, . . . , s2n. The Perron row sum is ∑2n−1 j=0 d(0, j) =
2(m + 1)2 − 1 = (n+1)2−2 2 .
Even n = 2m: From d(0, 0..n) = (0, 1, . . . , m, m, . . . , 2, 1), gn(x) = 2 + 2xn − (xm + xm+1)(1 + xn−1)
(mod x2n − 1). Evaluating resultants over Q across x4m − 1 = (x2m + 1)(xm − 1)(xm + 1) gives:
(a) on x2m = −1, gn(x) = xm−1(1 − x2) yields | Res(1 − x2, x2m + 1)|/| Res((x − 1)2, x2m + 1)| =
(2 · 2)/22 = 4/4 = 1; (b) on xm = +1, direct summation yields f2m(x) ≡−1 + 2(m + 1) xm−1 x−1
(mod xm − 1), whose circulant matrix −Im + 2(m + 1)Jm has (1, 1)-entry 2m + 1 and (1, 2)-entry
2m + 2 (difference 1) and determinant ±Pm, giving global integral SNF = (1m−1, Pm); and (c)
on xm = −1, gn(x) = 6 + x + x−1 = x−1q(x) where q(x) = x2 + 6x + 1. For every odd prime
p ≥ 3, x4m − 1 splits in Z(p)[x] as three pairwise mod-p coprime factors (x2m + 1), (xm − 1), and
(xm + 1) (since gcdFp (xm + 1, xm − 1) = 1, gcdFp (xm + 1, x2m + 1) = gcdFp (xm + 1, 2) = 1, and
(x2m +1)−(xm −1)(xm +1) = 2 gives gcdFp (x2m +1, xm −1) = 1, irrespective of whether p | m). On
Z(p)[x]/(xm+1), x−2+x−1 evaluates at x = 1 to 0, whereas (xm+1)|x=1 = 2 ∈ Z× (p), so x−2+x−1 is a
unit and multiplication by f2m(x) is Z(p)-equivalent to multiplication by q(x) = x2 +6x+1. Because
dimFp kerFp[x]/(xm+1)(q(x)) = deg gcdFp (q(x), xm + 1) ≤ deg q = 2, q(x) has at least m − 2 unit
invariant factors over Z(p). Moreover, in Z[x]/(q(x)) the roots of q(x) are −u2 and −¯u2 (u = 1 + √ 2,
¯u = 1 −
√
2), so Lagrange interpolation with Pell numbers Pellk = uk −¯uk 2 √ 2 (Pell−1 = 1, Pell0 = 0)
gives the exact identity
xm + 1 ≡ (−1)m−1Hm ( Pellm x + Pellm−2 ) (mod x2 + 6x + 1),
whose cofactor Pellmx + Pellm−2 satisfies | NormQ( √ 2)/Q(Pellmx + Pellm−2)| = | ∏ q(α)=0(αm +
1)|/H 2 m = 4 ∈ Z× (p). In particular, over Q, | Res(q, xm +1)| = 4H 2 m and | Res((x−1)2, xm +1)| = 22 =
4, so the xm = −1 sector contributes | det | = 4H 2 m/4 = H 2 m, giving global rational determinant
| det D(M4m)| = 1 · Pm · H 2 m = H 2 mPm. Meanwhile, over Z(p) (p ≥ 3), Pellmx + Pellm−2 is a unit in
Rq = Z(p)[x]/(x2 + 6x + 1), and the cokernel Z(p)[x]/(xm + 1, q(x)) ∼= Rq/(Hm) ∼= (Z(p)/HmZ(p))2
holds for EVERY odd prime p ≥ 3 and every m ≥ 2 (including p | gcd(m, Hm), e.g. p = 3
at m = 6). Combining (12m), (1m−1, Pm), and (1m−2, Hm, Hm) yields SNFZ(p) (D(M4m)) =
(14m−3, gm, Hm, HmPm/gm) for every odd p ≥ 3. Since both Hm and Pm = 2m2 + 2m − 1 are
odd, | det D(M4m)| = H 2 mPm is odd (v2(det D(M4m)) = 0), forcing all invariant factors to be odd
and establishing the global SNF over Z unconditionally for all m ≥ 2.
4 Computational Verification & Honest Boundary
Script verify_f133_crown_mobius_snf.py verifies 122/122 pure-integer Bareiss determinant and
Euclidean SNF assertions (ast_floats = 0, ast_divs = 0) covering all crown graphs S0 n (n =
3 . . . 13) across A, L, Q, D, all Möbius ladders M2n (n = 3 . . . 20, plus full 56 × 56 M56 at n = 28
where g′ = gcd(14, u14) = 7) across A, L, D, and the exact 4 × 4 Laplacian boundary operator
7

4 6 8 10 12 14 16 18 20
Half-order n of Möbius ladder M2n
101
102
103
104
105
Distance SNF factors in SNF(D(M2n))
(a) Polynomial vs. Pell–Lucas Parity Bifurcation (n = 3 … 20)
Odd n: stop = (n + 1)2 − 2 (poly.)
Even n: stop = HmPm/gm (exp.)
Even n: penultimate Hm (Pell–Lucas)
4 6 8 10 12 14 16 18 20
Half-order n of Möbius ladder M2n
0
10
20
30
40Invariant-factor multiplicity
(b) Unit vs. 2-Torsion Parity Switch (g10 = 3 unit drop at n = 20)
Unit factors (si = 1)
2-torsion factors (si = 2, odd n only)
Figure 3: (a) Polynomial vs. exponential Pell–Lucas growth of top distance SNF factors across M2n
(n = 3 . . . 20). (b) Unit vs. 2-torsion switch showing the g10 = 3 jump at n = 20 (M40).
CL(n) through n = 196 (g′ = 49) (Table 1). Additionally, CrownMobiusSNFCore.lean proves 16
public scalar divisibility, dimension-balance, Cassini/Chebyshev (Tm(2), Vm(2)), and Pell–Lucas
(Hm) theorems under Lean 4.36.0 (-DwarningAsError=true, axioms strictly within [propext,
Quot.sound]), without formalizing matrix SNFs in Lean; Theorem 3.3(ii) is now completely proved
for all even n = 2m ≥ 4, while exact non-Perron quotient 2-power completeness for odd D(M2n)
(n ≥ 21) remains verified through n = 19 rather than derived by explicit all-odd unimodular
construction.
Table 1: Selected exact SNF benchmarks verified by f133_exact_verification.json.
Graph (N ) SNF(A) SNF(L) (SNF(Q) for S0 n) SNF(D)
S0 3 (6) (14, 22) (14, 6, 0) (12, 2, 6, 02)
S0 4 (8) (16, 32) (14, 2, 8, 24, 0) (12, 2, 6, 04)
S0 7 (14) (112, 62) (17, 5, 354, 210, 0) (12, 24, 6, 6, 06)
M6 (6, n = 3) (12, 04) (12, 3, 3, 9, 0) (12, 23, 14)
M10 (10, n = 5) (18, 32) (16, 1, 11, 165, 0) (12, 27, 34)
M12 (12, n = 6) (110, 02) (19, 52, 156, 0) (110, 7, 161)
M40 (40, n = 20) (139, 3) (137, 262,087, 10,483,480, 0) (137, 3, 3,363, 245,499)
References
[1] Pingge Chen, Yaoping Hou, and Chingwah Woo. On the critical group of the Möbius ladder
graph. Australasian Journal of Combinatorics, 36:133–142, 2006.
[2] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs.
Linear Algebra and its Applications, 423(1):155–171, 2007.
[3] Jerrold W. Grossman, Devadatta M. Kulkarni, and Irwin E. Schochetman. On the minors of an
incidence matrix and its Smith normal form. Linear Algebra and its Applications, 218:213–224,
1995.
8

[4] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[6] Victor Reiner and Dennis Tseng. Critical groups of covering, voltage and signed graphs. Discrete
Mathematics, 318:10–40, 2014.
[7] Gerald Williams. Smith forms for adjacency matrices of circulant graphs. Linear Algebra and
its Applications, 443:21–33, 2014.
9
