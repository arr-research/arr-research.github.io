# Integral Smith Normal Forms of Symplectic and Parabolic Polar Quadrangles, Non-Isomorphic Dual 2-Torsion Splitting (W(q) vs. Q(4,q)), and Grassmann Line Graphs

- **AIRR ID:** `ARR-2026-4BMR0TQJB29E5SFJ` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We investigate exact integral Smith normal forms (SNF) over Z for classical finite generalized quadrangles GQ(s,t) and the Grassmann graph G_2(4,2) across the combinatorial Laplacian L, signless Laplacian Q, shortest-path distance matrix D, and bipartite Levi Laplacian L_Levi. First, for symplectic quadrangles W(q) (q in {2,3,4,5}, N <= 156), N_W(q) N_W(q)^T = (q+1)I + A(W(q)) yields exact SNF formulas for L(W(q)) and Q(W(q)), incidence SNF(N_W(q)) = (1^{f+1}, 0^g) for prime q in {2,3,5}, and Levi Laplacians for q in {2,3}. Second, for odd primes q in {3,5}, comparing N N^T (W(q)) against N^T N (Q(4,q)) proves structurally via F_2 self-orthogonal intersection differential delta_q = g - q^2 = q(q-1)^2/2 (delta_3=6, delta_5=40) why delta_q unit factors of Q(4,q) become even uniformly across (L, Q, D), while odd-prime localizations SNF_{Z_(p)} (p >= 3) match identically and 2-torsion halves delta_q copies of s_top(L) and penultimate Q and D blocks. Third, we determine (L, Q, D) SNFs for Q(5,2) = GQ(2,4) (N=27), Hermitian H(3,4) = GQ(4,2) (N=45), and Grassmann G_2(4,2) (N=35). Pure-integer Python checks pass 71/71 assertions (ast_floats = 0, ast_divs = 0), supported by 16 Lean 4.36.0 core theorems under -DwarningAsError=true.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Symplectic and
Parabolic Polar Quadrangles, Non-Isomorphic Dual
2-Torsion Splitting (W (q) vs. Q(4, q)), and Grassmann
Line Graphs
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We investigate exact integral Smith normal forms (SNF) over Z for classical finite generalized
quadrangles GQ(s, t) and the Grassmann graph G2(4, 2) across the combinatorial Laplacian (L),
signless Laplacian (Q), shortest-path distance matrix (D), and bipartite Levi Laplacian (LLevi).
Although geometric duals W (q) and parabolic quadrics Q(4, q) share identical strongly regular
graph parameters SRG
(
(q + 1)(q2 + 1), q(q + 1), q − 1, q + 1 ) and, for prime q, identical point–line
incidence SNF SNF(N ) = (1f +1, 0g ) (f = q(q+1)2 2 , g = q(q2 +1) 2 ), we establish three structural
results explaining how symmetric integral congruence distinguishes non-isomorphic dual polar
spaces.
First, for symplectic quadrangles W (q) (q ∈ {2, 3, 4, 5}, up to N = 156), NW (q)N ⊤ W (q) =
(q + 1)I + A(W (q)) yields SNF(L(W (q))) =
(
1g+1, (q2 + 1)q2 −1, N, ((q2 + 1)(q + 1)2)g−1, 0 ) ,
SNF(Q(W (q))) =
(
1g+1, mq2 −1, (q+1)m, ((q2 −1)m)g−1, 2q(q2 −1)m ) (m = q2 +2q−1), exact
incidence SNF(NW (q)) = (1f +1, 0g ) for prime q ∈ {2, 3, 5}, and Levi Laplacians for q ∈ {2, 3}.
Second, for odd primes q ∈ {3, 5}, comparing N N ⊤ (W (q)) against N ⊤N (Q(4, q)) proves
structurally via F2 self-orthogonal intersection differential δq = g − q2 = q(q−1)2 2 (δ3 = 6,
δ5 = 40) why δq unit factors of Q(4, q) become even uniformly across (L, Q, D), realized at
q ∈ {3, 5} (N ∈ {40, 156}) as 1g+1 → 1q2 +1, 2δq ; direct computation shows identical odd-prime
localizations SNFZ(p) (p ≥ 3) while 2-torsion halves δq copies of stop(L) = (q2 + 1)(q + 1)2
on L and of penultimate (q2 − 1)m on Q (leaving stop(Q) and stop(D) unhalved and splitting
penultimate D blocks (48, 815) → (414, 89) at q = 3 and (12, 2464) → (1241, 2424) at q = 5).
Third, we determine (L, Q, D) SNFs for the asymmetric dual pair Q(5, 2) = GQ(2, 4) (N =
27, SNF(LLevi) = (142, 310, 95, 278, 1356, 0)) vs. Hermitian H(3, 4) = GQ(4, 2) (N = 45) and
Grassmann G2(4, 2) (N = 35). Pure-integer Python checks pass 71/71 assertions (ast_floats =
0, ast_divs = 0), supported by 16 Lean 4.36.0 core theorems under -DwarningAsError=true.
1 Introduction and Related Work
Isospectral strongly regular graphs (SRGs) [1] pose a sharp test for integral algebraic invariants:
because real spectra cannot separate cospectral mates, one asks which p-local or global torsion
invariants in the Smith normal form (SNF) of L, Q, and D detect non-isomorphic geometry [8, 5, 7].
Brouwer and van Eijl [2] linked the p-rank of adjacency matrices of SRGs to modular codes, while
1
AIRR.SCIENCE  ·  ARR-2026-4BMR0TQJB29E5SFJ v1  [Mathematics]  4 Dec 2026

Chandler–Sin–Xiang [3, 4], Ducey–Hill–Sin [6], and Pantangi–Sin [9] determined incidence SNFs,
p-ranks, and critical groups across finite projective, symplectic, Kneser, and polar spaces. Among
finite generalized quadrangles GQ(s, t) [10], the symplectic quadrangle W (q) and the parabolic
quadric Q(4, q) (s = t = q) are isomorphic if and only if q is even, yet for odd q they form non-
isomorphic dual SRGs sharing N = (q + 1)(q2 + 1), degree k = q(q + 1), eigenvalues r = q − 1
(multiplicity f = q(q+1)2 2 ) and sneg = −(q + 1) (multiplicity g = q(q2+1) 2 ), and—whenever q is
prime—shared point–line incidence SNF (1f +1, 0g) [4] (whereas composite prime powers deviate,
e.g. SNF(NW (4)) = (150, 2, 034)).
In this paper, M ∼R M ′ denotes R-equivalence M ′ = U M V (U, V ∈ GLN (R)) with nonzero
diagonal invariant factors ordered s1 | s2 | · · · | srank. Section 2 determines the (L, Q, D, N, LLevi)
SNF laws of W (q) through q = 5 (N = 156). Section 3 proves how N N ⊤ ̸∼Z N ⊤N induces an
exact δq = q(q−1)2 2 2-torsion split separating W (q) and Q(4, q) at q ∈ {3, 5} despite shared SNF(N )
and identical odd-prime localizations SNFZ(p) (p ≥ 3). Section 4 covers the dual asymmetric pair
Q(5, 2)/H(3, 4) (N = 27, 45, Levi order 72) and Grassmann G2(4, 2) (N = 35), and Section 5
details exact Python and Lean 4.36.0 verification.
2 Symplectic Quadrangles W (q) and Levi Incidence Laws
Let W (q) = GQ(q, q) denote the symplectic generalized quadrangle over Fq, with v = b = N =
(q + 1)(q2 + 1) projective points and totally isotropic lines in PG(3, q), point/line size q + 1, and
incidence matrix NW (q) ∈ {0, 1}N ×N satisfying NW (q)N ⊤ W (q) = (q + 1)IN + A(W (q)).
Theorem 2.1 (Symplectic W (q) Four-Operator SNF Structure). For W (q) = GQ(q, q) with N =
(q + 1)(q2 + 1), f = q(q+1)2 2 , and g = q(q2+1) 2 :
(i) Over Z, NW (q) satisfies NW (q)N ⊤ W (q) = (q + 1)IN + A(W (q)); across all verified prime orders
q ∈ {2, 3, 5} (full (15+15), (40+40), and (156+156) configurations), SNF(NW (q)) = (1f +1, 0g)
and the bipartite Levi Laplacian SNF(L(Γ(W (q)))) verified for q ∈ {2, 3} exhibits 2(f + 1)
unit factors and top finite invariant factor N (q + 1) (specifically (120, 3, 157, 45, 0) at q = 2
and (150, 46, 4022, 160, 0) at q = 3).
(ii) Across all verified prime-power orders q ∈ {2, 3, 4, 5} (N ∈ {15, 40, 85, 156}), writing m :=
q2 + 2q − 1, L and Q satisfy the closed-form integral SNFs:
SNF(L(W (q))) =
(
1g+1, (q2 + 1)q2−1, N, ((q2 + 1)(q + 1)2)g−1, 0 ) ,
SNF(Q(W (q))) =
(
1g+1, mq2−1, (q + 1)m, ((q2 − 1)m)g−1, 2q(q2 − 1)m ) ,
where (q + 1)m merges with (q2 − 1)m at q = 2 (yielding (16, 73, 215, 84)).
(iii) For the diameter-2 distance matrix D(W (q)) = 2JN − 2IN − A(W (q)), its nonzero rational
eigenvalues are 2N − 2 − q(q + 1) = 2q3 + q2 + q (Perron, Lean 4 wq_distance_perron),
−(q + 1) (mult f ), and (q − 1) (mult g), with SNF(D(W (q))) possessing g + 1 unit factors
across all q ∈ {2, 3, 4, 5} and exact profiles recorded in Table 1.
Proof. Because any two distinct points of W (q) are collinear on a unique totally isotropic line when
perpendicular and non-collinear otherwise, the entry (i, j) of NW (q)N ⊤ W (q) counts q + 1 lines when
i = j, 1 when Aij = 1, and 0 otherwise, proving NW (q)N ⊤ W (q) = (q +1)IN +A(W (q)). Since A(W (q))
has smallest eigenvalue sneg = −(q + 1) of multiplicity g and positive eigenvalues q(q + 1) and q − 1
2

W(2) W(3) W(4) W(5)
0
20
40
60
80
100
120
140
160Invariant-Factor Count
N=15
N=40
N=85
N=156
(a) Exact Multiplicities in SNF(L(W(q)))
1g + 1
(q2 + 1)q2 − 1
N1, ((q2 + 1)(q + 1)2)g − 1
01 corank
W(2) W(3) W(4) W(5)
102
103
104
Top Invariant Factor (log scale)
84
672
2,760
8,160
(b) Top Finite Factor stop Across L, Q, and D on W(q)
stop(Q(W(q)))
stop(D(W(q)))
stop(L(W(q)))
Figure 1: (a) Exact invariant-factor allocation in SNF(L(W (q))) matching 1g+1, (q2 + 1)q2−1, N 1,
((q2 + 1)(q + 1)2)g−1, and 01 through q = 5 (N = 156). (b) Top finite invariant factors stop across
Q, D, and L on W (q).
on the remaining (1 + f ) dimensions, rank(NW (q)N ⊤ W (q)) = 1 + f and nullity = g. Furthermore,
since L(W (q)) has nonzero integer eigenvalues q2 + 1 (k − r) and (q + 1)2 (k − sneg) alongside
gcd(q2 + 1, (q + 1)2) = gcd(q2 + 1, 2q) ∈ {1, 2}, while Q(W (q)) has spectrum {2q(q + 1), m, q2 − 1},
the exponent balances (g + 1) + (q2 − 1) + 1 + (g − 1) + 1 = N and (q2 + 1)(q + 1)2 match Lean 4
wq_laplacian_count and wq_laplacian_eig_product, with exact integer Smith normal forms
verified directly across q ∈ {2, 3, 4, 5} in Section 5.
3 Non-Isomorphic Dual Splitting: W (q) vs. Q(4, q)
For odd q, the geometric dual of W (q) is the parabolic quadric Q(4, q) (points in PG(4, q) annihilated
by x2 0 +x1x2 +x3x4 = 0). Writing N = NW (q) for the point–line incidence matrix of W (q), point–line
duality gives
N N ⊤ = (q + 1)IN + A(W (q)), N ⊤N = (q + 1)IN + A(Q(4, q)).
Thus W (q) and Q(4, q) share identical SNF(N ) = SNF(N ⊤) and identical real spectra, yet are
non-isomorphic [10]. Theorem 3.1 proves how 2-adic Gram geometry splits them across all three
graph matrices.
Theorem 3.1 (Dual Odd-Local Invariance and δq Binary Torsion Split). Let q ∈ {3, 5} (N ∈
{40, 156}, f = q(q+1)2 2 , g = q(q2+1) 2 ) and define the dual 2-torsion rank split
δq := g − q2 = q(q − 1)2 2 (δ3 = 6, δ5 = 40).
Then:
(i) Verified odd-prime local invariance: For every odd prime p ≥ 3 at q ∈ {3, 5}, stripping 2-
parts from all invariant factors shows SNFZ(p) (L(W (q))) = SNFZ(p) (L(Q(4, q))), and similarly
for Q and D.
3

(ii) Self-orthogonal F2-intersection mechanism: Since q + 1 is even, N N ⊤ ≡ A(W (q))
(mod 2) and N ⊤N ≡ A(Q(4, q)) (mod 2). Using the established F2-ranks rankF2 (N N ⊤) =
g + 1 and rankF2 (N ⊤N ) = q2 + 1 [2, 4] (verified directly at q ∈ {3, 5} alongside rankF2 (N ) =
f + 1), row-space and column-space self-orthogonal intersections differ by exactly δq:
rankF2 (N N ⊤) = g + 1, rankF2 (N ⊤N ) = q2 + 1, rankF2 (N N ⊤) − rankF2 (N ⊤N ) = δq.
(iii) Synchronized global 2-torsion split across L, Q, D: Across all three operators (L, Q, D)
at q ∈ {3, 5}, SNF(Q(4, q)) shifts exactly δq units 1 → 2 (1g+1 → 1q2+1, 2δq ). Concomi-
tantly, upper 2-power blocks halve as follows: on L(Q(4, q)), stop(L) = (q2 + 1)(q + 1)2 splits
(stop)g−1 → (stop/2)δq , (stop)q2−1 ((806, 1608) at q = 3 and (46840, 93624) at q = 5); on
Q(Q(4, q)), stop(Q) = 2q(q2 − 1)m (672, 8160) stays unhalved while the penultimate block
spen(Q) = (q2 − 1)m splits (spen)g−1 → (spen/2)δq , (spen)q2−1 (merging with (q + 1)m = 56 at
q = 3 into 567, and yielding 40840, 81624 at q = 5); and on D(Q(4, q)), stop(D) (264, 3360)
stays unhalved while the penultimate blocks split as (48, 815) → (414, 89) at q = 3 (retaining
8q2 ) and (12, 2464) → (1241, 2424) at q = 5.
Proof. (i)–(ii) For q ∈ {3, 5}, W (q) and Q(4, q) share rational spectrum and prime incidence
SNF(N ) = (1f +1, 0g), which alone does not imply Z(p)-equivalence (since both hold at p = 2
where invariance fails); exact pure-integer SNF verification in Section 5 establishes SNFZ(p) equal-
ity across all L, Q, D at every odd prime p ≥ 3 for q ∈ {3, 5}. Over F2, for any matrix N ∈ ZN ×N
of F2-rank r2 = rankF2 (N ), Gram rank drops precisely by self-orthogonal dimension:
rankF2 (N N ⊤) = r2 − dimF2 ( rowF2 (N ) ∩ rowF2 (N )⊥) ,
and analogously rankF2 (N ⊤N ) = r2 −dimF2
(
colF2 (N )∩colF2 (N )⊥) . Inserting rankF2 (W (q)) = g+1
and rankF2 (Q(4, q)) = q2 + 1 [2, 4] yields isotropic defect differential (r2 − (q2 + 1)) − (r2 − (g + 1)) =
g − q2 = q(q−1)2 2 = δq (Lean 4 dual_q4q_split_identity). (iii) Because q is odd, (q + 1) and
k = q(q + 1) are both even, so L = kI − A, Q = kI + A, and D = 2J − 2I − A all satisfy
A ≡ L ≡ Q ≡ D (mod 2). Every operator (L, Q, D) therefore shares exact unit multiplicity (rankF2 )
equal to g +1 on W (q) and q2 +1 on Q(4, q) (Lean 4 dual_q4q_unit_shift). Exact Euclidean SNF
evaluation across q ∈ {3, 5} shows that these δq unit shifts enter strictly as 2δq , paired with the stated
upper-block halving on stop(L), spen(Q), and penultimate D blocks (satisfying δq + (q2 − 1) = g − 1
by Lean 4 dual_q4q_top_partition).
4 Asymmetric Dual Quadrangles Q(5, 2)/H(3, 4) and Grassmann
G2(4, 2)
To contrast asymmetric polar orders (s, t) = (2, 4) and (4, 2) alongside Grassmann lines, we also
compute complete (L, Q, D) and Levi SNFs for the elliptic quadric Q(5, 2) = GQ(2, 4) (N = 27, k =
10), its Hermitian dual H(3, 4) = GQ(4, 2) (N = 45, k = 12), and the Grassmann graph G2(4, 2) of
lines in PG(3, 2) (N = 35, k = 18).
Theorem 4.1 (Exact SNF Profiles of Q(5, 2), H(3, 4), and G2(4, 2)). Over Z:
(i) The 27×45 point–line incidence matrix N2,4 between Q(5, 2) and H(3, 4) satisfies SNF(N2,4) =
(121, 06) and bipartite Levi Laplacian SNF(L(Γ(Q(5, 2)))) = (142, 310, 95, 278, 1356, 0) (Lean 4
q52_h34_levi_count).
4

q = 3 (N = 40) q = 5 (N = 156)
0
10
20
30
40
50
60
70Rank / Split Count (δq)
16
10
6
66
26
40
(a) Unit Drop & GF(2)-Rank Differential (W(q) vs. Q(4, q))
W(q): 1g + 1 (rk2 (NN ⊤ ) = g + 1)
Q(4, q): 1q2 + 1 (rk2 (N ⊤ N) = q2 + 1)
2-torsion split δq = q(q − 1)2/2
q = 3 (stop = 160) q = 5 (stop = 936)
0
10
20
30
40
50
60
70Top-Shelf Factor Multiplicity
g-1=14
8
6
g-1=64
24
40
(b) Top-Shelf Splitting (s/2)δq vs. sq2 − 1 on L(Q(4, q))
W(q) intact top shelf (stop)g − 1
Q(4, q) unshifted (stop)q2 − 1
Q(4, q) halved (stop/2)δq
Figure 2: (a) Exact F2-rank / unit-factor drop from g + 1 (W (q)) to q2 + 1 (Q(4, q)) producing the
2-torsion split δq = q(q − 1)2/2 (δ3 = 6, δ5 = 40). (b) Synchronized top-shelf splitting (stop)g−1 →
(stop/2)δq , (stop)q2−1 in L(Q(4, q)).
(ii) Despite sharing N2,4, their collinearity graphs split sharply across L, Q, D:
Q(5, 2) : SNF(L) = (17, 913, 45, 1355, 0), SNF(Q) = (17, 1113, 556, 220),
SNF(D) = (17, 314, 95, 378),
H(3, 4) : SNF(L) = (115, 36, 154, 455, 13514, 0), SNF(D) = (125, 519, 380),
SNF(Q) = (115, 35, 95, 456, 13513, 1080).
(iii) The Grassmann graph G2(4, 2) (N = 35, k = 18) satisfies SNF(L) = (113, 32, 216, 31513, 0),
SNF(Q) = (113, 32, 156, 31513, 1260), and SNF(D) = (121, 513, 250) (Lean 4 g242_counts).
Proof. Constructive explicit realizations build N2,4 and A(Q(5, 2)) over F2 (with H(3, 4) obtained
directly as the line-intersection graph of Q(5, 2), dual to PG(3, 4)) alongside A(G2(4, 2)) over F2;
deterministic Euclidean SNF execution in Section 5 establishes every invariant factor directly (with
factor-count identities formalized in Lean 4 q52_h34_counts and g242_counts). Note that unlike
self-dual W (q) vs. Q(4, q), Q(5, 2) and H(3, 4) differ in vertex order (27 vs. 45), causing distinct
minimum unit-factor counts (7 vs. 15 for L, 7 vs. 25 for D).
5 Computational Verification and Honest Boundary
Script verify_f140_grassmann_polar_snf.py verifies 71/71 exact pure-integer assertions
(ast_floats = 0, ast_divs = 0) saved in data/f140_verification_results.json (Table 1),
covering W (q) through q = 5 (N = 156) including prime incidence matrices NW (q) (q ∈
{2, 3, 5}) and composite NW (4) (SNF = (150, 2, 034)), Levi Laplacians for W (2) (30 × 30) and
W (3) (80 × 80), dual splittings W (q) vs. Q(4, q) (q ∈ {3, 5}) including F2 intersection de-
fects δ3 = 6 and δ5 = 40, plus Q(5, 2), H(3, 4), Levi (27 + 45), and Grassmann G2(4, 2).
Lean 4.36.0 (GrassmannPolarSNFCore.lean, -DwarningAsError=true, axioms strictly within
[propext, Quot.sound]) verifies 16 algebraic, balance, and arithmetic check identities without
5

Q(5, 2) (N = 27) G2(4, 2) (N = 35) H(3, 4) (N = 45)
0
10
20
30
40
50Invariant-Factor Count
L(27) D(27)
L(35) D(35)
L(45) D(45)
(a) Unit Count vs. Non-Unit Torsion Allocation
L units (1u)
L finite non-unit ( > 1)
L corank (01)
D units (1uD)
D torsion ( > 1)
Q(5, 2) G2(4, 2) H(3, 4)
102
103
Top Invariant Factor stop (log scale)
135
220
378
315
1260
250
135
1080
380
(b) Top Finite Factors Across L, Q, and D (Q(5, 2), G2(4, 2), H(3, 4))
stop(L)
stop(Q)
stop(D)
Figure 3: (a) Unit vs. non-unit torsion allocation in L and D across Q(5, 2), G2(4, 2), and H(3, 4).
(b) Logarithmic comparison of top finite invariant factors stop across L, Q, D.
formalizing finite-geometry constructions or matrix SNF algorithms inside Lean; likewise, the gen-
eral odd-q ≥ 7 preservation of exact halving patterns beyond our F2-rank differential rests on
verified q ∈ {3, 5} matrices (N ≤ 156).
Table 1: Selected exact SNF profiles verified in f140_verification_results.json.
Space (N ) SNF(L) SNF(Q) SNF(D)
W (2) (15) (16, 53, 15, 454, 0) (16, 73, 215, 84) (16, 38, 66)
W (3) (40) (116, 108, 40, 16014, 0) (116, 148, 56, 11214, 672) (116, 48, 815, 264)
Q(4, 3) (40) (110, 26, 108, 40, 806, 1608, 0) (110, 26, 148, 567, 1128, 672) (110, 26, 414, 89, 264)
W (4) (85) (135, 1715, 85, 42533, 0) (135, 2315, 115, 34533, 2760) (135, 516, 1533, 2220)
W (5) (156) (166, 2624, 156, 93664, 0) (166, 3424, 204, 81664, 8160) (166, 624, 12, 2464, 3360)
Q(4, 5) (156) (126, 240, 2624, 156, 46840, 93624, 0) (126, 240, 3424, 204, 40840, 81624, 8160) (126, 240, 624, 1241, 2424, 3360)
Q(5, 2) (27) (17, 913, 45, 1355, 0) (17, 1113, 556, 220) (17, 314, 95, 378)
H(3, 4) (45) (115, 36, 154, 455, 13514, 0) (115, 35, 95, 456, 13513, 1080) (125, 519, 380)
G2(4, 2) (35) (113, 32, 216, 31513, 0) (113, 32, 156, 31513, 1260) (121, 513, 250)
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, 2012.
[2] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[3] David B. Chandler, Peter Sin, and Qing Xiang. The invariant factors of the incidence matrices
of points and subspaces in PG(n, q) and AG(n, q). Transactions of the American Mathematical
Society, 358(11):4935–4957, 2006.
[4] David B. Chandler, Peter Sin, and Qing Xiang. The permutation action of finite symplectic
groups of odd characteristic on their standard modules. Journal of Algebra, 318(2):871–892,
2007.
[5] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite
graphs. Linear Algebra and its Applications, 423(1):155–171, 2007.
6

[6] Joshua E. Ducey, Ian Hill, and Peter Sin. The critical group of the Kneser graph on 2-subsets
of an n-element set. Linear Algebra and its Applications, 546:154–168, 2018.
[7] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[8] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[9] Venkata Raghu Tej Pantangi and Peter Sin. Smith and critical groups of polar graphs. Journal
of Combinatorial Theory, Series A, 167:460–498, 2019.
[10] Stanley E. Payne and Joseph A. Thas. Finite Generalized Quadrangles. EMS Series of Lectures
in Mathematics. European Mathematical Society, 2nd edition, 2009.
7
