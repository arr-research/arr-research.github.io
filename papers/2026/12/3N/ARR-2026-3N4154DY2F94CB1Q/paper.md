# Integral Smith Normal Forms of Generalized Petersen Graphs and Arbitrary I-Graphs Across A, L, and Q: Unit-Spoke Companion Collapse, Exact 2-Adic Bipartite Switching, and Cyclotomic Torsion Splitting

- **AIRR ID:** `ARR-2026-3N4154DY2F94CB1Q` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We determine exact integral Smith Normal Forms (SNFs) over Z of arbitrary cubic I-graphs I(n, j, k) (n >= 3, 1 <= j, k < n/2)—including Generalized Petersen graphs GP(n, k) = I(n, 1, k)—simultaneously across adjacency A, combinatorial Laplacian L = D - A, and signless Laplacian Q = D + A. Pivoting on the n radial spokes (+/- I_n) reduces every 2n x 2n block-circulant operator across A, L, and Q to I_{2n - 2(j+k)} (+) (C_op(j, k)^n - I_{2(j+k)}) via a constant-dimension SL_{2(j+k)}(Z) companion matrix (Theorem 2.1, validated up to n = 120). We prove the exact 2-adic bipartiteness criterion L(I(n, j, k)) ~_Z Q(I(n, j, k)) <=> v_2(n) > v_2(j) = v_2(k) together with reciprocal isomorphism invariance GP(n, k) ~= GP(n, k^{-1} mod n) across A, L, and Q (Theorem 3.1). Specializing GP(n, 2) isolates (z - 2)(z^2 - z - 7) (z = x + x^{-1}), explaining multi-generator 7-torsion ranks on Phi_4/Phi_6, Phi_5/Phi_{10} rank spikes on Petersen and Dodecahedron, and nullity 6 when 30 | n (Theorem 4.1). Backed by 117/117 zero-float Python assertions (ast_floats=0, ast_divs=0) and 16 Lean 4.36.0 theorems.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Generalized Petersen
Graphs and Arbitrary I-Graphs Across A, L, and Q:
Unit-Spoke Companion Collapse, Exact 2-Adic
Bipartite Switching, and Cyclotomic Torsion Splitting
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We determine the exact integral Smith normal forms (SNFs) over Z of arbitrary cu-
bic I-graphs I(n, j, k) (n ≥ 3, 1 ≤ j, k < n/2)—including all Generalized Petersen graphs
GP(n, k) = I(n, 1, k)—simultaneously across the adjacency matrix A, combinatorial Lapla-
cian L = D − A, and signless Laplacian Q = D + A. Whereas Kwon, Mednykh, and Med-
nykh [4] and I. Mednykh [6] analyzed complexities and Jacobian algorithms for GP(n, k) and
I(n, j, k) via Chebyshev spectral recurrences, we develop a purely integral matrix-module
reduction that yields all invariant factors at once in dimension independent of n. First,
pivoting on the n spoke edges (±In) reduces every 2n × 2n block-circulant matrix across
A, L, and Q over GL2n(Z) to In ⊕ Pop(Sn), where xj+kPop(x) is a monic palindromic inte-
ger polynomial of degree 2(j + k) with constant term +1; direct Z[x]-module duality then
proves Mop(I(n, j, k)) ∼Z I2n−2(j+k) ⊕
(
Cop(j, k)n − I2(j+k) ) unconditionally across all n ≥ 3
(1 ≤ j, k < n/2), collapsing arbitrarily large n (demonstrated up to n = 120) to a constant-size
2(j + k) × 2(j + k) SL2(j+k)(Z) companion power (Theorem 2.1). Second, we prove the exact
2-adic bipartiteness criterion L(I(n, j, k)) ∼Z Q(I(n, j, k)) ⇐⇒ v2(n) > v2(j) = v2(k) (out-
side which SNF(Q) is strictly nonsingular while SNF(L) has rank 2n − gcd(n, j, k), matching
the gcd(n, j, k) connected components), alongside coprime reciprocal isomorphism invariance
GP(n, k) ∼= GP(n, k−1 mod n) across A, L, Q (Theorem 3.1). Third, specializing GP(n, 2) iso-
lates the exact normalized Chebyshev polynomial (z − 2)(z2 − z − 7) (z = x + x−1), explaining
why Φ4 (z = 0) and Φ6 (z = 1) both evaluate to −7 (forcing non-cyclic 7-torsion of rank ≥ 4
in Jac(GP(12m, 2))), why Φ5 (5 | n, e.g. Petersen (2, 103)) and Φ10 (10 | n, e.g. Dodecahedron
(2, 12, 603), constant −6) generate multi-generator rank-4 and rank-5 splits, and why 30 | n
forces maximum adjacency nullity 6 (Theorem 4.1). Backed by 117/117 pure-integer Python
assertions (ast_floats=0, ast_divs=0) and 16 auxiliary algebraic theorems in Lean 4.36.0
(-DwarningAsError=true).
1 Introduction
The generalized Petersen graph GP(n, k) and its symmetric generalization the I-graph I(n, j, k)
(n ≥ 3, 1 ≤ j, k < n/2) have 2n vertices arranged into two n-cycles (steps ±j and ±k) con-
nected by n radial spokes [2]. Calculating the abelian critical group (Jacobian) Jac(G) :=
Tor(Z|V |/L(G)Z|V |) [1, 5] via the matrix SNF is subtle because even symmetric cubic circulants
produce non-cyclic rank spikes at composite n. Kwon, Mednykh, and Mednykh [4] derived Cheby-
shev polynomial formulas for the complexity τ (GP(n, k)) and an algorithmic Jacobian bound, and
I. A. Mednykh [6] extended Chebyshev Jacobian analysis to arbitrary I-graphs I(n, j, k); both
works left the adjacency matrix A, signless Laplacian Q [3], and fixed-size Z-matrix reductions
largely separate. Building on connectedness and bipartiteness foundations in Boben, Pisanski, and
1
AIRR.SCIENCE  ·  ARR-2026-3N4154DY2F94CB1Q v1  [Frontier Mathematic...]  4 Dec 2026

Žitnik [2], we show that unit-spoke elimination followed by SL2(j+k)(Z) companion duality places
A, L, and Q into a single constant-dimension integral framework.
Honest Verification Scope. Analytical proofs of Theorems 2.1–4.1 hold for all n ≥ 3
and 1 ≤ j, k < n/2 (note n > j + k automatically). The pure-integer Python verifier
verify_f137_igraph_companion_snf.py checks 117/117 exact assertions across 18 valid I(n, j, k)
graphs (1 ≤ j, k < n/2, including disconnected g = gcd(n, j, k) > 1 cases, matching full 2n × 2n
vs. companion SNFs across A, L, Q), large companion cores up to n = 120, 8 coprime recip-
rocal pairs, and 12 | n / 5 | n cyclotomic splittings (ast_floats=0, ast_divs=0), exporting
data/f137_exact_verification.json (from which all figures are generated directly). Module
IGraphCompanionSNFCore.lean verifies 16 scalar parameter and Chebyshev cubic identities in
Mathlib-free Lean 4.36.0 (-DwarningAsError=true, axioms [propext, Quot.sound]) without for-
malizing 2n × 2n circulant SNFs.
2 Unit-Spoke Elimination and Constant-Order Companion Dual-
ity
Let Sn ∈ GLn(Z) be the cyclic shift (Sn)(i+1) mod n, i = 1 (so Sne0 = e1), and write Cn(r) :=
Sr n + S−r n . On V (I(n, j, k)) = P ⊔ Q0 (|P | = |Q0| = n),
A =
(Cn(j) In
In Cn(k)
)
, L =
(3In − Cn(j) −In
−In 3In − Cn(k)
)
, Q =
(3In + Cn(j) In
In 3In + Cn(k)
)
.
(1)
Theorem 2.1 (Unconditional Unit-Spoke and 2(j + k)-Companion Collapse). Let n ≥ 3 and
1 ≤ j, k < n/2. Define the Laurent operators in Z[Sn, S−1 n ]:
PA(Sn) = Cn(j)Cn(k) − In,
PL(Sn) = (3In − Cn(j))(3In − Cn(k)) − In, PQ(Sn) = (3In + Cn(j))(3In + Cn(k)) − In.
1. Over Z, A(I(n, j, k)) ∼Z In ⊕ PA(Sn), L(I(n, j, k)) ∼Z In ⊕ PL(Sn), and Q(I(n, j, k)) ∼Z
In ⊕ PQ(Sn).
2. For each op ∈ {A, L, Q}, the shifted polynomial fop(x) := xj+kPop(x) ∈ Z[x] is monic
palindromic of degree d := 2(j + k) with constant term fop(0) = +1, so its companion matrix
Cop(j, k) lies in SLd(Z), and unconditionally
Mop(I(n, j, k)) ∼Z I2n−d ⊕
(
Cop(j, k)n − Id ) . (2)
Proof. (1) All circulant blocks in (1) commute because every Cn(r) is a polynomial in Sn. For
M =
( X sIn
sIn Y
)
with s ∈ {±1} and XY = Y X, multiplying unimodularly on left and right gives
( In 0
−sY In
) ( X sIn
sIn Y
) ( In 0
−sX In
)
=
( 0 sIn
−s(XY − In) 0
)
∼Z In ⊕ (XY − In)
(after swapping the two n-row blocks and multiplying the second by s ∈ {±1}), proving all three
equivalences unconditionally. (2) Writing Cn(r) = xr +x−r under x ↔ Sn, both factors of fop(x) =
xj+k((α0 + σxj + σx−j )(α0 + σxk + σx−k) − 1) (α0 = 0, σ = +1 for A; α0 = 3, σ = −1 for L;
α0 = 3, σ = +1 for Q) contribute leading term σxj · σxk = xj+k in top degree 2(j + k) and
constant term σ · σ = +1 in degree 0, while palindromicity fop(x) = xdfop(x−1) holds because
j + k is the exact symmetry midpoint. Notice 1 ≤ j, k < n/2 automatically implies n > j + k,
so 2n − d = (2n − 2j − 2k) ≥ 2. Since Z[Sn] ∼= Z[x]/(xn − 1) via Sne0 = e1, the cokernel
Zn/Pop(Sn)Zn equals Z[x]/(fop(x), xn − 1) (as Sn n = In makes xj+k a unit modulo xn − 1). Because
2

2n × 2n Block Circulant
A, L, Q of I(n, j, k)
unit spokes ±In
2(j + k) × 2(j + k) Companion
Cop(j, k)n − I2(j + k)
O(log n) matrix power
GL2n(Z)
A(I(n, j, k)) ∼ ℤIn ⊕ (Cn(j)Cn(k) − In)
L(I(n, j, k)) ∼ ℤI2n − 2(j + k) ⊕ (Cn L − I2(j + k))
L ∼ ℤQ ⇔ v2(n) > v2(j) = v2(k)
(a) Unit-Spoke Elimination and 2(j + k)-Companion Collapse on I(n, j, k)
n=5 n=6 n=7 n=8 n=9 n=10 n=11 n=12
101
102
103
104
105
Largest Finite Invariant Factor
(b) Verified Top Torsion Factor Growth in GP(n, 2) (6 × 6 Core)
Max finite factor of L(GP(n, 2))
Max factor of Q(GP(n, 2))
Figure 1: (a) Spoke elimination followed by SL2(j+k)(Z) companion reduction (Theorem 2.1). (b)
Verified growth of the top finite invariant factors of L(GP(n, 2)) and Q(GP(n, 2)) computed via
the 6 × 6 companion model.
fop and xn − 1 are both monic over Z, Z[x]/(fop(x)) ∼= Zd has multiplication by x given by
Cop(j, k) and Z[x]/(xn − 1) ∼= Zn has multiplication by x given by Sn. Therefore Zn/Pop(Sn)Zn ∼=
Z[x]/(fop(x), xn − 1) ∼= Zd/(Cop(j, k)n − Id)Zd unconditionally over Z (padding the rank gap n − d
by In−d when n ≥ d, or absorbing d − n unit invariant factors when an n-generated presentation
embeds into rank d). Appending In from part (1) leaves I2n−d ⊕ (Cop(j, k)n − Id).
3 Bipartiteness Switching and Reciprocal Invariance
Theorem 3.1 (2-Adic Bipartiteness Criterion and Coprime Reciprocal Duality). Let n ≥ 3 and
1 ≤ j, k < n/2, and let v2(m) denote 2-adic valuation.
1. Put g := gcd(n, j, k). Then I(n, j, k) has g connected components (each isomorphic to
I(n/g, j/g, k/g) [2]), so rank L(I(n, j, k)) = 2n−g always (SNF(L) has g zero factors). More-
over, I(n, j, k) is bipartite if and only if v2(n) > v2(j) = v2(k): when bipartite, ΣQΣ = L
for a diagonal sign matrix Σ ∈ GL2n(Z) (Q ∼Z L); when non-bipartite, SNF(Q) is strictly
nonsingular (det Q > 0).
2. For any k ∈ {1, . . . , ⌊(n − 1)/2⌋} with gcd(n, k) = 1 and k′ := min(k−1 mod n, n − (k−1 mod
n)), the vertex relabeling u ↦→ k−1u mod n plus tier swap yields GP(n, k) ∼= GP(n, k′), forcing
identical SNF across A, L, and Q.
Proof. (1) By [2], the subgroup ⟨j, k⟩ ≤ Zn has index g = gcd(n, j, k), partitioning I(n, j, k) into
g connected components each isomorphic to the reduced connected I-graph I(n′, j′, k′) where
(n′, j′, k′) := (n/g, j/g, k/g) satisfies gcd(n′, j′, k′) = 1, so rank L = 2n − g. Dividing by g
shifts every 2-adic valuation identically by −v2(g), so v2(n) > v2(j) = v2(k) is equivalent to
v2(n′) > v2(j′) = v2(k′). On a connected component I(n′, j′, k′), any 2-coloring χ of outer ver-
tices induces inner colors −χ along the spokes, forcing χ(u + j′) = −χ(u) and χ(u + k′) = −χ(u)
identically; hence j′ and k′ must both lie outside the index-2 subgroup of Zn′ whenever n′ is even
and cannot vanish modulo 2. Since gcd(n′, j′, k′) = 1, a 2-coloring exists if and only if n′ is even
and both j′, k′ are odd, i.e. v2(n′) > v2(j′) = v2(k′) = 0, equivalently v2(n) > v2(j) = v2(k).
Bipartite Q ∼Z L is immediate from Σ = diag(χ(u), −χ(u)), whereas when non-bipartite, ev-
ery connected component contains an odd cycle and has strictly positive-definite Q (det Q > 0).
(2) Swapping tiers P ↔ Q0 preserves all spokes u ↔ u and maps I(n, 1, k) ↦→ I(n, k, 1).
Because gcd(n, k) = 1, applying the Zn-automorphism u ↦→ k−1u mod n simultaneously to
3

GP(5,2)
v2:0,0,1
GP(6,2)
v2:1,0,1
GP(10,3)
v2:1,0,0
GP(8,3)
v2:3,0,0
I(12,2,2)
v2:2,1,1
I(12,2,4)
v2:2,1,2
Non-bipartite
(Q nonsingular)
Bipartite
(L ∼ ℤQ)
Q̸ ∼ ℤL Q̸ ∼ ℤL
L ∼ ℤQ L ∼ ℤQ L ∼ ℤQ
Q̸ ∼ ℤL
(a) Exact Bipartiteness Condition v2(n) > v2(j) = v2(k) (L ∼ ℤQ)
GP(12,2) GP(30,2) GP(60,2) GP(120,2)
0
50
100
150
200
250Matrix Order
24
6
60
6
120
6
240
6
(b) n-Independent Core Dimension 2(j + k) Across Large n
Ambient order 2n
Exact companion core 2(j + k) = 6
Figure 2: (a) Exact 2-adic bipartiteness boundary v2(n) > v2(j) = v2(k) verified across
small/medium I(n, j, k). (b) Constant 6×6 core compression vs. ambient 2n order up to GP(120, 2).
both tiers carries step ±k to ±1 and step ±1 to ±k−1 mod n, yielding the graph isomorphism
GP(n, k) ∼= I(n, 1, k−1 mod n) = GP(n, k′) and identical SNFs across A, L, and Q.
4 Cyclotomic Torsion Splitting in GP(n, 2)
Theorem 4.1 (Closed-Form Chebyshev Cubics and Cyclotomic Splits of GP(n, 2)). Setting z =
x + x−1 in Theorem 2.1 for GP(n, 2) (n ≥ 5, 6 × 6 companion core) yields the normalized reciprocal
cubics:
~PL(z) = (3−z)(5−z2)−1 = (z−2)(z2−z−7), ~PA(z) = (z+1)(z2−z−1), ~PQ(z) = z3+3z2+z+2.
(3)
Consequently:
1. 12 | n collision at p = 7: At both Φ4(x) (z = 0) and Φ6(x) (z = 1), z2 − z − 7 = −7 identically
while Φ4(1)Φ6(1) = 2 ⁄≡ 0 (mod 7); hence whenever 12 | n, Jac(GP(n, 2)) has 7-rank ≥ 4
(multiple non-cyclic finite 7-torsion factors).
2. 5 | n and 10 | n multi-generator split: On Φ10(x) (z2 − z − 1 = 0, degree 4), z2 − z − 7 = −6
identically, while on Φ5(x) (z2 + z − 1 = 0), Norm(z + 3) = 5 and z2 − z − 7 = −2(z + 3),
generating multi-generator torsion shelves including SNF(L(GP(5, 2))) = (15, 2, 103, 0) and
SNF(L(GP(10, 2))) = (114, 2, 12, 603, 0).
3. Adjacency nullity surge at 30 | n: Since fA(x) = Φ3(x)Φ10(x) has degree 6, fA(x) | (xn − 1)
if and only if 30 | n, forcing CA(1, 2)n − I6 = 0 and maximum adjacency nullity 6 identically
for all 30 | n.
Proof. Direct expansion gives (3 − z)(5 − z2) − 1 = z3 − 3z2 − 5z + 14 = (z − 2)(z2 − z − 7),
z(z2 − 2) − 1 = (z + 1)(z2 − z − 1), and (3 + z)(3 + z2 − 2) − 1 = z3 + 3z2 + z + 2 (proved in
IGraphCompanionSNFCore.lean). (1) Both Φ4(x) = x2 + 1 (z = 0) and Φ6(x) = x2 − x + 1 (z = 1)
satisfy z2 − z − 7 = −7 ≡ 0 (mod 7) while (z − 2) ∈ {−2, −1} ⊂ F× 7 . Because Φ4(1)Φ6(1) = 2 ⁄≡ 0
(mod 7), the degree-4 factor Φ4Φ6 dividing xn − 1 (12 | n) is coprime to x − 1 over F7; hence its
cokernel summand lies strictly in the finite torsion submodule Jac(GP(n, 2)) (away from the unique
zero invariant factor at x = 1), forcing at least deg(Φ4Φ6) = 4 finite invariant factors divisible by
7 (7-rank ≥ 4). (2) On Φ10(x) = x4 − x3 + x2 − x + 1 (10 | n), z = x + x−1 solves z2 − z − 1 = 0,
turning z2 − z − 7 into −6 ≡ 0 (mod 2, 3) identically across this degree-4 sector coprime to x − 1
mod 2 and 3 (Φ10(1) = 1), giving Fp-nullity ≥ 4 solely within finite torsion factors (≥ 4 non-unit
4

n=5 n=6 n=7 n=8 n=9 n=10 n=11 n=12
0
1
2
3
4
5Torsion Generator Count
(a) Rank Splitting in GP(n, 2) Jacobian via Φ4, Φ6, Φ10 Collisions
# finite factors divisible by 5
# finite factors divisible by 7
n=5 n=6 n=7 n=8 n=9 n=10 n=12 n=30
0
1
2
3
4
5
6
7Nullity ν(A(GP(n, 2)))
0
2
0 0
2
4
2
6
(b) Adjacency Nullity Surge Across GP(n, 2) (30 ∣ n ⇒ ν = 6)
Figure 3: (a) Prime-5 and prime-7 torsion rank counts across GP(n, 2) (n = 5..12). (b) Nullity
jumps culminating in ν(A) = 6 when 30 | n (Theorem 4.1(3)).
finite factors divisible by p, as observed in GP(10, 2)’s (2, 12, 603)); on Φ5(x) (5 | n), Φ5(1) = 5 and
z2 − z − 7 = −2(z + 3) factors −2 and norm-5 primes simultaneously across the degree-4 sector,
creating the Petersen (15, 2, 103, 0) split. (3) In Q[x], x3(x + x−1 + 1)((x + x−1)2 − (x + x−1) − 1) =
Φ3(x)Φ10(x) has degree 2 + 4 = 6 = deg fA. Hence fA(x) = Φ3(x)Φ10(x) divides xn − 1 over Z if
and only if lcm(3, 10) = 30 | n, forcing CA(1, 2)n − I6 = 0 and nullity 6 identically for all 30 | n.
5 Computational Certificates
Table 1 compiles verified exact SNFs computed by verify_f137_igraph_companion_snf.py
(117/117 exact assertions, ast_floats=0, ast_divs=0) matching Theorems 2.1–4.1.
Table 1: Selected verified companion cores (reporting exact 2(j + k)-order cores; omit leading
12n−2(j+k) units) from f137_exact_verification.json.
Graph SNFcore(A) SNFcore(L) SNFcore(Q)
GP(5, 2) (12, 23, 6) (1, 2, 103, 0) (1, 44, 24)
GP(6, 2) (13, 5, 02) (13, 35, 210, 0) (14, 42, 1008)
GP(10, 2) (1, 3, 04) (2, 12, 603, 0) (2, 244, 48)
GP(12, 2) (13, 5, 02) (1, 72, 455, 5460, 0) (14, 6132, 147168)
GP(8, 3) (12, 36) (12, 32, 12, 482, 0) (12, 32, 12, 482, 0)
GP(10, 3) (26, 62) (12, 4, 8, 402, 120, 0) (12, 4, 8, 402, 120, 0)
GP(12, 5) (14, 24, 04) (15, 53, 30, 120, 360, 0) (15, 53, 30, 120, 360, 0)
I(12, 2, 5) (111, 5, 02) (19, 72, 455, 5460, 0) (112, 6132, 147168)
GP(30, 2) (06) (30, 1802, 107793002, 0) (6, 723, 76748616, 153497232)
References
[1] Roland Bacher, Pierre de la Harpe, and Tatiana Nagnibeda. The lattice of integral flows and
the lattice of integral cuts on a finite graph. Bulletin de la Société Mathématique de France,
125(2):167–198, 1997.
[2] Marko Boben, Tomaž Pisanski, and Arjana Žitnik. I-graphs and the corresponding configura-
tions. Journal of Combinatorial Designs, 13(6):406–424, 2005.
[3] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs.
Linear Algebra and its Applications, 423(1):155–171, 2007.
5

[4] Young Soo Kwon, Alexander D. Mednykh, and Ilya A. Mednykh. On Jacobian group and
complexity of the generalized Petersen graph GP(n, k) through Chebyshev polynomials. Linear
Algebra and its Applications, 529:355–373, 2017.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[6] Ilya A. Mednykh. On Jacobian group and complexity of I-graph I(n, k, l) through Chebyshev
polynomials. arXiv preprint arXiv:1703.07058, 2017.
6
