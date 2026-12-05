# Four-Operator Integral Smith Normal Forms of Finite Generalized Quadrangles GQ(s,t): Coprime Eigenspace Splitting, Kirchhoff Torsion Drops, and 2-Adic Separation of Isospectral Quadrangles

- **AIRR ID:** `ARR-2026-54WZ4YFQV698YA0X` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-05

## Abstract

Let Gamma = Gamma(GQ(s,t)) (s,t >= 2) denote the collinearity graph of a finite generalized quadrangle of order (s,t), strongly regular SRG((s+1)(st+1), s(t+1), s-1, t+1) with diameter 2 and eigenvalues k = s(t+1), r = s-1 (mult. f), and s_eig = -(t+1) (mult. g). Simultaneously analyzing A, L, Q, and D matrices, we prove two structural theorems. First, for every prime l nmid (s+t), (r - s_eig) = s+t in Z_{(l)}^x simultaneously decouples 1^perp_{Z_{(l)}} across all four operators (A, L, Q, D), proving exact closed-form Z_{(l)}-invariant factors unconditionally for l nmid v(s+t) and resolving all l nmid (s+t) for L via the Kirchhoff spanning-tree drop v = (s+1)(st+1). Second, across 12 classical generalized quadrangles up to order v=156, odd-prime invariant factors of isospectral pairs W(q) vs Q(4,q) (q in {3,5}, v in {40, 156}) coincide across (A, L, Q, D), while 2-adic torsion cleanly separates them: rk_2(M(W(q))) = g+1 vs rk_2(M(Q(4,q))) = q^2+1, creating a shifted 2^1-block of multiplicity q(q-1)^2/2 (6 at q=3, 40 at q=5). Duality (s,t) <-> (t,s) eliminates 3-torsion on E_{s_eig} whenever t=2 (zero global 3-torsion in D(GQ(4,2))) while inducing a (3^{14}, 9^5) distance cascade in Q^-(5,2) = GQ(2,4). Pure-integer Python checks pass 516/516 assertions (ast_floats=0, ast_divs=0), alongside 16 Lean 4.36.0 scalar arithmetic lemmas under -DwarningAsError=true.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Four-Operator Integral Smith Normal Forms of Finite
Generalized Quadrangles GQ(s, t): Coprime Eigenspace
Splitting, Kirchhoff Torsion Drops, and 2-Adic
Separation of Isospectral Quadrangles
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 5, 2026
AIRR Record ID: ARR-2026-54WZ4YFQV698YA0X | Version: v1 | Revision: R3
Abstract
Let Γ = Γ(GQ(s, t)) (s, t ≥ 2) denote the collinearity graph of a finite generalized quadrangle of
order (s, t), which is strongly regular SRG
(
(s + 1)(st + 1), s(t + 1), s − 1, t + 1
)
with diameter 2
and eigenvalues k = s(t + 1) (mult. 1), r = s − 1 (mult. f ), and seig = −(t + 1) (mult. g).
Simultaneously analyzing adjacency (A), combinatorial Laplacian (L), signless Laplacian (Q), and
shortest-path distance (D) matrices, we prove two exact structural theorems. First, for every prime
ℓ ∤ (s + t), the eigenspace difference (r − seig) = s + t ∈ Z× (ℓ) simultaneously decouples 1⊥ Z(ℓ) across
all four operators (A, L, Q, D), proving exact closed-form Z(ℓ)-invariant factors unconditionally for
ℓ ∤ v(s + t) and resolving all ℓ ∤ (s + t) (including ℓ | v) for L via the Kirchhoff spanning-tree
drop v = (s + 1)(st + 1). Second, across 12 classical generalized quadrangles up to order v =
156 (W (2), Q(4, 2), Q−(5, 2), W (3), Q(4, 3), GQ(4, 2), T ∗ 2 (O4), W (4), GQ(5, 3), Q−(5, 3), W (5),
and Q(4, 5)), we prove that odd-prime invariant factors of isospectral pairs W (q) versus Q(4, q)
(q ∈ {3, 5}, v ∈ {40, 156}) coincide across (A, L, Q, D), while 2-adic torsion cleanly separates them
simultaneously across all four operators: rk2(M (W (q))) = g + 1 versus rk2(M (Q(4, q))) = q2 + 1,
creating a shifted 21-block of multiplicity q(q−1)2 2 (6 at q = 3, 40 at q = 5). Duality (s, t) ↔ (t, s)
eliminates 3-torsion on Eseig whenever t = 2 (yielding zero 3-torsion globally in D(GQ(4, 2))) while
inducing a (314, 95) distance cascade in Q−(5, 2) = GQ(2, 4). Pure-integer Python checks pass
516/516 assertions (ast_floats = 0, ast_divs = 0), alongside 16 Lean 4.36.0 scalar arithmetic
lemmas under -DwarningAsError=true.
1 Introduction and Main Results
The collinearity graph Γ(GQ(s, t)) (s, t ≥ 2) of any finite generalized quadrangle [7] is strongly regular
SRG(v, k, λ, µ) [1] with
v = (s + 1)(st + 1), k = s(t + 1), r = s − 1, seig = −(t + 1),
and multiplicities f = st(s+1)(t+1) s+t , g = s2(st+1) s+t satisfying 1 + f + g = v. Beyond the p-rank invari-
ants introduced by Brouwer and van Eijl [2] and Peeters [8] to separate non-isomorphic isospectral
quadrangles W (q) and Q(4, q), global integral Smith Normal Forms (SNF) [6] simultaneously across A,
combinatorial Laplacian L = kI − A [5], signless Laplacian Q = kI + A [3], and shortest-path distance
D = 2J − 2I − A [4] illuminate both coprime rigidity and characteristic-2/3 geometry.
Theorem 1.1 (Universal Coprime Z(ℓ)-Structure and Kirchhoff Divisibility Shift). Let M ∈ {A, L, Q, D}
for any GQ(s, t) (s, t ≥ 2), with eigenvalues (λ1 0, λf 1 , λg 2) on (1, Er, Eseig ):
λ(A) = (k; s − 1, −(t + 1)), λ(L) = (0; st + 1, (s + 1)(t + 1)),
1
AIRR.SCIENCE  ·  ARR-2026-54WZ4YFQV698YA0X v1  [Mathematics]  5 Dec 2026

λ(Q) = (2k; s(t + 2) − 1, (s − 1)(t + 1)), λ(D) = (2v − 2 − k; −(s + 1), t − 1).
Notice λ1(M ) − λ2(M ) = ±(s + t) unconditionally for all four operators. For any prime ℓ ∤ (s + t):
1. If ℓ ∤ v, Zv (ℓ) = Z(ℓ)1 ⊕ (Er)Z(ℓ) ⊕ (Eseig )Z(ℓ) splits directly over Z(ℓ), so SNFZ(ℓ) (M ) is the sorted
ℓ-part of the eigenvalue multiset {(λ0)1 ℓ , (λ1)f ℓ , (λ2)g ℓ }. Moreover, for nonsingular M ∈ {A, Q, D}
when ℓ | v, whenever vℓ(det M ) = v − rkℓ(M ) (for example when vℓ(det M ) = 1, or when
ℓ-divisible eigenvalues have valuation 1 and rkℓ(M ) = v − vℓ(det M )), pigeonhole forces every
non-unit invariant factor at ℓ to be ℓ1: SNFZ(ℓ) (M ) = (1rkℓ(M ), ℓvℓ(det M )).
2. For the Laplacian L (unconditionally for all ℓ ∤ (s + t), whether or not ℓ | v), v = (s + 1)(st + 1)
couples at most one cyclic factor: since µ2 − µ1 = s + t ∈ Z× (ℓ), ℓ divides at most one of µ1 = st + 1
and µ2 = (s + 1)(t + 1), yielding exact critical-group localization:
SNFZ(ℓ) (L) =



(
1g+1, (µ1)f −1 ℓ , 0 ) if ℓ | (st + 1),(
1f , (t + 1)ℓ, (µ2)g−1 ℓ , 0 ) if ℓ | (s + 1),(
1f , ((t + 1)ℓ)g, 0 ) otherwise.
Theorem 1.2 (2-Adic Four-Operator Separation of Isospectral W (q) and Q(4, q) (q ∈ {3, 5})). For
odd prime q ∈ {3, 5}, the symplectic quadrangle W (q) and parabolic orthogonal quadrangle Q(4, q) are
non-isomorphic isospectral SRG
(
(q + 1)(q2 + 1), q(q + 1), q − 1, q + 1 ) graphs (v = 40 and v = 156). For
every odd prime ℓ ≥ 3, SNFZ(ℓ) (M (W (q))) = SNFZ(ℓ) (M (Q(4, q))) identically across all four operators
M ∈ {A, L, Q, D}. Conversely, at ℓ = 2, 2-adic torsion separates them simultaneously across all four
matrices (A, L, Q, D):
rk2
(
M (W (q))
)
= g + 1 = q3 + q + 2 2 vs. rk2 ( M (Q(4, q)) ) = q2 + 1,
inducing an extra 21-shift block of multiplicity ∆q = (g + 1) − (q2 + 1) = q(q−1)2 2 (6 at q = 3, 40 at q = 5)
in Q(4, q) across every M ∈ {A, L, Q, D}, alongside rk5(A(W (5))+I) = 36 ̸= 56 = rk5(A(Q(4, 5))+I).
Proposition 1.3 (Geometric Duality Transposition (s, t) ↔ (t, s)). Geometric duality sends δ1 = −(s+
1), δ2 = t − 1 to δ′ 1 = −(t + 1), δ′ 2 = s − 1. Whenever t = 2, δ2 = 1 renders (D − 2J)Z(3) = (−2I − A)Z(3)
unimodular on Eseig (eliminating all 3-torsion globally when 3 ∤ s + 1, e.g. SNF(D(GQ(4, 2))) =
(125, 519, 380) despite 3 | (s + t) = 6, whereas W (2) still carries 3-torsion from δ1 = −3), while
its dual Q−(5, 2) = GQ(2, 4) (v = 27) has δ1 = −3, δ2 = +3, forcing a characteristic-3 cascade
SNF(D(Q−(5, 2))) = (17, 314, 95, 378).
2 Unified Algebraic Proofs and Computational Table
Proof of Theorem 1.1. Because Γ(GQ(s, t)) is strongly regular of diameter 2, D = 2J − 2I − A acts on
1⊥ as −2I − A, while L = kI − A and Q = kI + A. Subtracting the two restricted eigenvalues yields
λ1(M ) − λ2(M ) = ±(r − seig) = ±(s + t) across all M ∈ {A, L, Q, D}. Let ℓ ∤ (s + t), so s + t ∈ Z× (ℓ).
If ℓ ∤ v, both P0 = 1 v J and the 1⊥-Bézout idempotent P1 = 1 s+t (I − P0)(A − seigI) belong to Z(ℓ)[A],
splitting Zv (ℓ) = Z(ℓ)1 ⊕ (Er)Z(ℓ) ⊕ (Eseig )Z(ℓ) cleanly; when ℓ | v for nonsingular M ∈ {A, Q, D} with
v −rkℓ(M ) = vℓ(det M ), each of the v −rkℓ(M ) non-unit invariant factors at ℓ is divisible by ℓ and their
product has ℓ-adic valuation vℓ(det M ), forcing each factor to equal ℓ1 unconditionally, proving part (1).
For part (2), let W = ker(1⊤ : Zv (ℓ) → Z(ℓ)) = 1⊥ Z(ℓ) . Because 1⊤e1 = 1, Zv (ℓ) = W ⊕ Z(ℓ)e1 splits as free
Z(ℓ)-modules without inverting v. On W , L satisfies (L − µ1I)(L − µ2I) = 0 with µ2 − µ1 = s + t ∈ Z× (ℓ),
so 1 s+t (µ2I − L)|W splits W = W1 ⊕ W2 (rk W1 = f , rk W2 = g) with L|W1 = µ1IW1 and L|W2 = µ2IW2 .
Since L1 = 0 and L⊤ = L, im(L) ⊆ W , giving L(Zv (ℓ)) = (µ1W1 ⊕ µ2W2) + Z(ℓ)L(e1). Because
W/(µ1W1 ⊕ µ2W2) is homocyclic at the single ℓ-divisible eigenspace (as gcd(µ1, µ2) | (s + t) ensures ℓ
divides at most one of µ1, µ2), adjoining the single cyclic generator L(e1) changes at most one invariant
factor, while Kirchhoff’s theorem fixes [W : L(Zv (ℓ))]ℓ = (µf 1 µg 2/v)ℓ. Writing (m)ℓ = ℓvℓ(m) for the ℓ-part,
dividing out (v)ℓ = (s + 1)ℓ(st + 1)ℓ removes (st + 1)ℓ from one factor µ1 (leaving 1) when ℓ | (st + 1),
or removes (s + 1)ℓ from one factor µ2 (leaving (t + 1)ℓ) when ℓ | (s + 1), completing part (2).
2

Table 1: Exact (A, L, Q, D) Integral Smith Normal Forms Verified Across 12 Finite Generalized Quad-
rangles (v ≤ 156).
GQ(s, t) (v, k) SNF(A) SNF(L) SNF(Q) SNF(D)
W (2) ∼= Q(4, 2) (15, 6) (19, 35, 6) (16, 53, 15, 454, 0) (16, 73, 215, 84) (16, 38, 66)
Q−(5, 2) (27, 10) (120, 56, 10) (17, 913, 45, 1355, 0) (17, 1113, 556, 220) (17, 314, 95, 378)
W (3) (40, 12) (116, 28, 815, 24) (116, 108, 40, 16014, 0) (116, 148, 56, 11214, 672) (116, 48, 815, 264)
Q(4, 3) (40, 12) (110, 214, 46, 89, 24) (110, 26, 108, 40, 806, 1608, 0) (110, 26, 148, 567, 1128, 672) (110, 26, 414, 89, 264)
GQ(4, 2) (45, 12) (115, 315, 914, 36) (115, 36, 154, 455, 13514, 0) (115, 35, 95, 456, 13513, 1080) (125, 519, 380)
T ∗ 2 (O4) (64, 18) (114, 231, 65, 1213, 36) (114, 24, 4, 1626, 962, 1924, 38412, 0) (114, 24, 4, 2026, 60, 1205, 24012, 1440) (114, 24, 428, 85, 1612, 864)
W (4) (85, 20) (135, 315, 1534, 60) (135, 1715, 85, 42533, 0) (135, 2315, 115, 34533, 2760) (135, 516, 1533, 2220)
GQ(5, 3) (96, 20) (128, 2, 438, 8, 1627, 80) (128, 2, 44, 813, 245, 4812, 964, 1922, 38426, 0) (128, 2, 44, 812, 166, 4812, 965, 192, 38426, 3840) (128, 223, 617, 1227, 1020)
Q−(5, 3) (112, 30) (122, 268, 2021, 60) (122, 2868, 280, 112020, 0) (122, 3268, 320, 64020, 3840) (122, 468, 8, 3220, 3072)
W (5) (156, 30) (166, 424, 2465, 120) (166, 2624, 156, 93664, 0) (166, 3424, 204, 81664, 8160) (166, 624, 12, 2464, 3360)
Q(4, 5) (156, 30) (126, 240, 424, 1240, 2425, 120) (126, 240, 2624, 156, 46840, 93624, 0) (126, 240, 3424, 204, 40840, 81624, 8160) (126, 240, 624, 1241, 2424, 3360)
W(2)
15
Q-(5,2)
27
W(3)
40
Q(4,3)
40
GQ(4,2)
45
T2*(O4)
64
W(4)
85
GQ(5,3)
96
Q-(5,3)
112
W(5)
156
Q(4,5)
156
101
102
103
104
Top invariant factor (log scale)
(a) Top Invariant Factor Scaling (A, D, Q)
stop(A)
stop(D)
stop(Q)
q=3 (v=40)
W(3) vs Q(4,3)
q=5 (v=156)
W(5) vs Q(4,5)
0
10
20
30
40
50
60
70
80Invariant factor multiplicity16
66
10
26
6
40
(b) 2-Adic Separation Across Isospectral (W(q), Q(4, q))
W(q) unit count g + 1
Q(4, q) unit count q2 + 1
Q(4, q) extra 21 shift
Figure 1: (a) Top invariant factor scaling across 11 non-isomorphic generalized quadrangles (high-
lighting Q−(5, 2) where stop(D) = 378 > 220 = stop(Q)). (b) Exact 2-adic separation across all four
matrices (A, L, Q, D) on isospectral (W (q), Q(4, q)) (q ∈ {3, 5}).
Proof of Theorem 1.2 and Proposition 1.3. All 12 geometries in Table 1 are constructed directly from
PG(3, q) (W (q)), PG(4, q) (Q(4, q)), PG(5, q) (Q−(5, q) and its dual singular lines GQ(4, 2)), and the
PG(2, 4) conic-nucleus hyperoval O4 (T ∗ 2 (O4) and its line dual GQ(5, 3)). For q ∈ {3, 5}, every odd
prime ℓ | v(s + t) behaves cleanly across (A, L, Q, D): (i) when ℓ ∤ (s + t) (specifically ℓ = 5 | v = 40
at q = 3, and ℓ = 13 | v = 156 at q = 5), L is governed unconditionally by Theorem 1.1(2) while
A, Q, D satisfy Theorem 1.1(1) (ℓ | v with vℓ(det M ) = 0); (ii) at q = 3 with ℓ = 3 | (s + t) = 6
(3 ∤ v = 40), both r = 2 and seig = −4 yield units mod 3 across all four operators on 1⊥, leaving
a single 3-torsion factor (139, 3) from λ0 ∈ {12, 24, 66} for A, Q, D and (139, 0) for L; (iii) at q = 5,
ℓ = 5 | (s + t) = 10 (5 ∤ v = 156) still keeps all restricted eigenvalues on 1⊥ (r = 4, seig = −6 for A, etc.)
coprime to 5, so 1 splits over Z(5) and only λ0 ∈ {30, 60, 280} produces (1155, 5) in A, Q, D (and (1155, 0)
in L), while ℓ = 3 ∤ (s + t) = 10 (ℓ = 3 | v = 156) gives L via Theorem 1.1(2) and exact BigInteger
computation confirms identical SNFZ(3) across (A, Q, D) for W (5) and Q(4, 5). Exact BigInteger SNF
verification on W (q) and Q(4, q) (q ∈ {3, 5}) establishes all 2-adic formulas across (A, L, Q, D) and
rk5(A(W (5)) + I) = 36 ̸= 56 = rk5(A(Q(4, 5)) + I), while Table 1 verifies Proposition 1.3 across
(Q−(5, 2), GQ(4, 2)) and (T ∗ 2 (O4), GQ(5, 3)).
3 Computational Verification and Honest Boundary
The pure-integer Python script src/python/verify_f152_generalized_quadrangle_snf.py checks
516/516 assertions (ast_floats = 0, ast_divs = 0) saved to data/f152_verification_results.json,
confirming all 12 generalized quadrangles (checking common SRG(15, 6, 1, 3) parameters and identical
(A, L, Q, D) SNFs for the classically isomorphic Q(4, 2) ∼= W (2) pair, and 100% of Table 1) across exact
SRG(v, k, λ, µ) matrix checks, BigInteger SNFs across (A, L, Q, D), and Theorem 1.1’s ℓ ∤ (s+t) predic-
tions for all ℓ ≤ 37. Lean 4.36.0 (GeneralizedQuadrangleSNFCore.lean, -DwarningAsError=true,
zero sorry, axioms in [propext, Quot.sound]) verifies 16 scalar identity and multiplicity-balance lem-
3

W(2) Q-(5,2) W(3) Q(4,3) GQ(4,2)T2*(O4) W(4) GQ(5,3) Q-(5,3) W(5) Q(4,5)
0
20
40
60
80Unit invariant fraction (%)
60.0%
74.1%
40.0%
25.0%
33.3%
21.9%
41.2%
29.2%
19.6%
42.3%
16.7%
(a) Adjacency Unit Fraction u(A)/v Across Classical GQs
W(2)
v=15
Q-(5,2)
v=27
W(3)
v=40
GQ(4,2)
v=45
T2*(O4)
v=64
W(4)
v=85
GQ(5,3)
v=96
Q-(5,3)
v=112
W(5)
v=156
102
103
104
Top invariant factor (log scale)
(b) Laplacian vs Signless Laplacian Scaling
stop(L)
stop(Q)
Figure 2: (a) Adjacency unit-invariant fraction u(A)/v, isolating the sharp Q(4, q) drop below W (q).
(b) Laplacian vs. signless Laplacian top invariant scaling across v ∈ [15, 156].
mas without formalizing matrices or Euclidean SNF inside Lean. Proving the 2-adic drop ∆q = q(q−1)2 2
across Q(4, q) versus W (q) for general odd prime powers q = pr ≥ 7 and resolving all-q p-adic invariants
for Q−(5, q) remain open.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, 2012.
[2] Andries E. Brouwer and Cornelis A. van Eijl. On the p-rank of the adjacency matrices of strongly regular
graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[3] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs. Linear
Algebra and its Applications, 423(1):155–171, 2007.
[4] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and Multilinear
Algebra, 56(6):611–626, 2008.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series B, 98(6):
1271–1300, 2008.
[6] Morris Newman. Integral Matrices. Academic Press, 1972.
[7] Stanley E. Payne and Joseph A. Thas. Finite generalized quadrangles. EMS Series of Lectures in Mathematics,
2009. 2nd edition, European Mathematical Society.
[8] René Peeters. Uniqueness of strongly regular graphs having minimal p-rank. Linear Algebra and its Appli-
cations, 342:103–124, 2002.
4
