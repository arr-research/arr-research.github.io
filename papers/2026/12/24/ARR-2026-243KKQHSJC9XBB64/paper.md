# Quantum Persistence and Connected Linear Separation of Spectral Inertia Bounds Across Real, Complex, and Quaternionic Connections

- **AIRR ID:** `ARR-2026-243KKQHSJC9XBB64` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

Spectral inertia bounds - Cvetkovic's independence bound alpha(G) <= min(n+ + n0, n- + n0) and Elphick and Wocjan's chromatic bound chi(G) >= 1 + max(n+/n-, n-/n+) - play a central role in extremal graph theory and were recently analyzed on graph powers by Abiad, van de Berg, and Mattheus (arXiv:2611.24865, November 2026). We determine their exact behavior across unit-modulus real (R = {+-1}), complex (C), and quaternionic (H) Hermitian adjacency matrices A(G, omega). First, using the complex symplectic representation chi_C(H) supported on the 2-blowup graph G[2K_1], we prove that Cvetkovic, Elphick-Wocjan, symmetric Hoffman, and Ando-Lin bounds all persist universally over non-commutative H. Second, we prove a strict three-tier separation on the Triangular Prism K_3 x K_2 (alpha = 2, chi = 3): unsigned gives (Cv, EW) = (4, 2), all 16 real switching classes satisfy (Cv^R, EW^R) = (3, 5/2), while an explicit mu_4 = {+-1, +-i} matrix A_pr attains exact inertia (4, 0, 2) and saturates (Cv^{mu_4}, EW^{mu_4}) = (2, 3) = (alpha, chi). Third, discovering the exact two-entry Schur vector A_pr(e_2 - e_5) = u in mu_4^6 with u* A_pr^{-1} u = -2 < 0, Haynsworth's inertia formula lifts this to the connected infinite family G_{m,t} = K_t join m*(K_3 x K_2) with exact inertia (4m + t, 0, 2m) over mu_4. For G_m = G_{m,1} (n = 6m + 1, alpha = 2m, chi = 4), this proves a connected linear three-tier Cvetkovic gap Cv^u >= 4m - 1 > Cv^R >= 3m - 1 > Cv^{mu_4} = 2m = alpha alongside a 4-chromaticity threshold separation: ceil(EW^R(G_m)) <= 3 < 4 = ceil(EW^{mu_4}(G_m)) = chi for all m >= 3. Finally, we certify exact signed inertia jumps on the Moser Spindle (2 negative edges attaining (5, 0, 2)) and Octahedron K_{2,2,2}. Extracted algebraic identities and finite matrix certificates are formalized in standalone constructive Lean 4.36.0 (7 theorems, zero Classical.choice, zero sorry) and an AST-audited zero-float Python verification suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Quantum Persistence and Connected Linear
Separation of Spectral Inertia Bounds Across Real,
Complex, and Quaternionic Connections
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-243KKQHSJC9XBB64 (v1)
MSC 2020: 05C50, 05C22, 05C15, 05C69, 15A42
Abstract
Spectral inertia bounds—Cvetković’s independence bound α(G) ≤ min(n+ +n0, n− +n0)
and Elphick and Wocjan’s chromatic bound χ(G) ≥ 1 + max(n+/n−, n−/n+)—play a cen-
tral role in extremal graph theory and were recently analyzed on graph powers by Abiad,
van de Berg, and Mattheus (arXiv:2611.24865, November 2026). We determine the exact
behavior of these inertia bounds across unit-modulus real (R = {±1}), complex (C), and
quaternionic (H) Hermitian adjacency matrices A(G, ω). First, although complex pinching
operators fail directly over non-commutative quaternions (ζj ⁄= jζ), we prove via the com-
plex symplectic representation χC(H) ∈ C2n×2n supported on the 2-blowup graph G[2K1]
that Cvetković’s inertia bound, Elphick–Wocjan’s chromatic inertia bound, symmetric Hoff-
man’s bound, and Ando–Lin’s square-energy bound all persist universally over H. Second,
restricting to unit-modulus connections ω : ⃗E(G) → S(F), we establish a sharp three-tier
division-algebra separation on the Triangular Prism K3□K2 (α = 2, χ = 3): unsigned gives
(Cvu, EWu) = (4, 2), all 16 real switching classes satisfy (CvR, EWR) = (3, 5 2 ) (missing both
α and χ), whereas an explicit µ4 = {±1, ±i} matrix Apr ∈ Z[i]6×6 achieves exact inertia
(4, 0, 2) and saturates both (Cvµ4 , EWµ4 ) = (2, 3) = (α, χ) simultaneously. Third, discov-
ering the exact two-entry Schur vector Apr(e2 − e5) = u ∈ µ6 4 with u∗A−1 pr u = −2 < 0,
we apply Haynsworth’s inertia additivity formula to the connected infinite family Gm,t :=
Kt ∨(m·(K3□K2)) (m, t ≥ 1), obtaining exact inertia (4m+t, 0, 2m) over µ4. Together with
an explicit real (3, 0, 3) witness Asym (wT A−1 symw = +2) and exact Cauchy interlacing mono-
tonicity, this yields on Gm := Gm,1 (n = 6m + 1, α = 2m, χ = 4) the exact connected three-
tier Cvetković hierarchy Cvu(Gm) = 4m > CvR(Gm) = 3m > Cvµ4 (Gm) = 2m = α(Gm)
AND a 4-chromaticity threshold separation ⌈EWR(Gm)⌉ ≤ 3 < 4 = ⌈EWµ4 (Gm)⌉ = χ(Gm)
for every m ≥ 1. Finally, we certify exact signed inertia jumps on the Moser Spindle (2
negative edges attaining (5, 0, 2), proving both α = 2 and χ = 4) and the Octahedron
K2,2,2. Extracted scalar inequalities, polynomial factorizations, and finite matrix annihila-
tion/Schur certificates are formalized in standalone constructive Lean 4.36.0 (7 theorems,
zero Classical.choice, zero sorry) alongside an AST-audited zero-float Python suite.
1 Introduction and Main Results
Let G = (V, E) be a simple undirected graph on n = |V | ≥ 2 vertices with oriented arc set
⃗E(G) := {(u, v) : uv ∈ E}, independence number α(G), and chromatic number χ(G). For a
real associative normed division algebra F ∈ {R, C, H}, a unit-modulus connection is a map ω :
⃗E(G) → S(F) := {z ∈ F : |z| = 1} obeying ω(v, u) = ω(u, v) [5, 8, 9]. Its Hermitian adjacency
matrix A(G, ω) ∈ Fn×n has entries A(G, ω)uv = ω(u, v) for uv ∈ E and 0 otherwise. By [9,
1
AIRR.SCIENCE  ·  ARR-2026-243KKQHSJC9XBB64 v1  [math.CO]  1 Dec 2026

--- PAGE ---

Corollary 6.2], every Hermitian matrix H ∈ Hn×n is unitarily diagonalizable over H with n real
right-eigenvalues λ1(H) ≥ · · · ≥ λn(H), defining its inertia In(H) := (n+(H), n0(H), n−(H))
counting positive, zero, and negative eigenvalues with multiplicity.
Classical spectral graph theory bounds α(G) and χ(G) via Cvetković’s inertia bound [3] and
Elphick and Wocjan’s chromatic inertia bound [4] (whose limitations on unsigned graph powers
were recently investigated by Abiad, van de Berg, and Mattheus [1]). Optimizing over unit-
modulus connections ω : ⃗E(G) → S(F) defines the quantum Cvetković and quantum Elphick–
Wocjan invariants:
CvF(G) := min
ω: ⃗E(G)→S(F)
min
(
n+(A(G, ω)) + n0(A(G, ω)), n−(A(G, ω)) + n0(A(G, ω)) ) , (1)
EWF(G) := sup
ω: ⃗E(G)→S(F)
n±(A(G,ω))>0
(
1 + max
( n+(A(G, ω))
n−(A(G, ω)) , n−(A(G, ω)) n+(A(G, ω)) )) , (2)
with Cvu(G) and EWu(G) denoting the unsigned adjacency values (ω ≡ +1).
Our first theorem proves that all four major spectral independence and chromatic bounds per-
sist universally across arbitrary non-commutative quaternionic Hermitian matrices supported
on G.
Theorem 1.1 (Universal Quaternionic Persistence of Inertia and Spectral Chromatic Bounds).
Let G = (V, E) be a simple graph on n ≥ 2 vertices and let H ∈ Hn×n be any nonzero Hermitian
matrix supported on G (meaning Huv = 0 whenever u = v or uv /∈ E). Let λ1 ≥ · · · ≥ λn be its
real right-eigenvalues, In(H) = (n+, n0, n−), s+ := ∑ λi>0 λ2 i , and s− := ∑ λi<0 λ2 i . Then:
(a) (Quaternionic Cvetković inertia bound.) α(G) ≤ min(n+ + n0, n− + n0).
(b) (Quaternionic Elphick–Wocjan chromatic inertia bound.) n+, n− ≥ 1 and χ(G) ≥ 1 +
max
( n+
n− , n− n+ ) .
(c) (Quaternionic symmetric Hoffman and Ando–Lin bounds.) χ(G) ≥ 1 + max
( λ1
−λn , −λn λ1 )
and χ(G) ≥ 1 + max
( s+
s− , s− s+ ) .
In particular, for every simple graph G with at least one edge,
α(G) ≤ CvH(G) ≤ CvC(G) ≤ CvR(G) ≤ Cvu(G),
EWu(G) ≤ EWR(G) ≤ EWC(G) ≤ EWH(G) ≤ χ(G).
Our second main theorem establishes a strict three-tier separation unsigned ⁄= R ⁄= C = H
on the Triangular Prism K3□K2, and lifts it via Haynsworth’s Schur-complement formula [6]
to an infinite connected family with linearly growing real-vs-complex Cvetković gap and an
unconditional 4-chromaticity threshold separation.
Theorem 1.2 (Three-Tier Separation on K3□K2 and Connected Infinite Family Gm,t). (a)
(Strict three-tier separation on the Triangular Prism K3□K2, α = 2, χ = 3.)
Across all 16 real {±1} switching classes of K3□K2, the exact inertia multiset is
{(2, 2, 2)(2), (3, 0, 3)(8), (3, 1, 2)(3), (2, 1, 3)(3)}; in particular every real signing obeys
2 ≤ n+, n− ≤ 3 and misses both α and χ. Over µ4 = {±1, ±i}, the explicit matrix
Apr ∈ Z[i]6×6 (spanning tree +1, chords (1, 2) = i, (3, 4) = −i, (4, 5) = 1, (3, 5) = i) has
characteristic polynomial (x2 + 2x − 1)(x4 − 2x3 − 4x2 + 8x − 2) (computed by exact Z[i]
Faddeev–LeVerrier, with degree-6 annihilation, trace, IVT, and Z[x] factorization checks
in Lean Theorems 3–4 and 6) and exact inertia (4, 0, 2), proving simultaneously:
Cvu(K3□K2) = 4 > CvR(K3□K2) = 3 > Cvµ4 (K3□K2) = CvC/H(K3□K2) = 2 = α,
EWu(K3□K2) = 2 < EWR(K3□K2) = 5 2 < EWµ4 (K3□K2) = EWC/H(K3□K2) = 3 = χ.
(3)
2

--- PAGE ---

(b) (Exact Schur-complement lifting to connected joins Gm,t := Kt ∨ (m · (K3□K2)).) Let
u := (1, i, −1, −i, −1, 1)T ∈ µ6 4. Then Apr(e2 − e5) = u and u∗A−1 pr u = −2 < 0 identically
(Lean Theorem 4). For every integers m ≥ 1 and t ≥ 1, equipping Kt with all −1 edges,
each of the m copies of K3□K2 with Apr, and every cross block from Kt to each copy with
1T t ⊗ u yields a µ4-connection on the connected graph Gm,t (order n = 6m + t, α = 2m,
χ = t + 3) with strictly positive definite t × t Schur complement St = It + (2m − 1)Jt ≻ 0
and exact inertia
In
(
A(Gm,t, ωµ4 )
)
= (4m + t, 0, 2m),
Cvµ4 (Gm,t) = CvC(Gm,t) = CvH(Gm,t) = 2m = α(Gm,t). (4)
(c) (Exact connected linear + 1 6 (n−1) Cvetković gaps and 4-chromaticity threshold separation
on Gm := Gm,1 for all m ≥ 1.) For every integer m ≥ 1, on the connected graph
Gm = K1 ∨ (m · (K3□K2)) (n = 6m + 1, α = 2m, χ = 4):
Cvu(Gm) = 4m > CvR(Gm) = 3m > Cvµ4 (Gm) = CvC/H(Gm) = 2m = α(Gm), (5) ⌈
EWR(Gm) ⌉ ≤ 3 < 4 = ⌈ EWµ4 (Gm) ⌉ = ⌈ EWC/H(Gm) ⌉ = χ(Gm), (6)
since every real signing of Gm satisfies EWR(Gm) ≤ 1 + 3m+1 2m = 5 2 + 1 2m ≤ 3 for all
m ≥ 1 (strictly < 3 for m ≥ 2, Lean Theorem 2), whereas the µ4 witness (4) certifies
EWµ4 (Gm) ≥ 1 + 4m+1 2m = 3 + 1 2m > 3 for all m ≥ 1.
Our third theorem certifies exact signed inertia jumps on two classical geometric graphs
where unsigned adjacency matrices fail to recover α and/or χ.
Theorem 1.3 (Exact Signed Inertia Tightness on the Moser Spindle and Octahedron). (a)
(Moser Spindle, n = 7, α = 2, χ = 4.) Unsigned A(Moser) has inertia (3, 0, 4), yielding
Cvu = 3 > α and EWu = 7 3 =⇒ χ ≥ 3. Flipping only the two central diamond chords
(1, 2) and (4, 5) to −1 gives characteristic polynomial (x − 1)2(x2 + 2x − 1)(x3 − 7x + 4)
(Python Suite 3; degree-6 annihilation, +1 eigenvectors, IVT, and Z[x] factorization
in Lean Theorems 3 and 5–6) and exact inertia (5, 0, 2), simultaneously certifying both
CvR(Moser) = 2 = α and ⌈EWR(Moser)⌉ = ⌈ 7 2 ⌉ = 4 = χ.
(b) (Octahedron K2,2,2, n = 6, α = 2, χ = 3.) Unsigned A(K2,2,2) has inertia (1, 3, 2), giving
Cvu = 4 ≫ α = 2. Exhaustive zero-float auditing over all 128 real switching classes
certifies CvR(K2,2,2) = 2 = α and EWR(K2,2,2) = 3 = χ, attained with inertia (2, 0, 4).
Theorem 1.4 (Constructive Lean 4.36.0 Core and Zero-Float Certification). The extracted
scalar scaling, connected-gap, and Schur-positivity inequalities (Theorems 1–2), exact integer
IVT sign evaluations for the Prism and Moser factors (Theorem 3), exact Z[x] polynomial fac-
torizations (Theorem 6), and explicit list-matrix rfl checks of the µ4 Prism matrix Apr (degree-6
annihilation, trace checks, and exact Schur identity Apr(e2 −e5) = u, u∗A−1 pr u = −2; Theorem 4),
the real (3, 0, 3) Prism witness Asym (A4 sym−7A2 sym+10I6 = 0, Asym(e0+e3) = w, wT A−1 symw = 2),
and the 2-negative-edge signed Moser Spindle matrix (two orthogonal +1 eigenvectors and degree-
6 annihilation; Theorem 5) are formalized in the standalone Mathlib-free Lean 4.36.0 module
src/lean/QuantumInertiaCore.lean (7 public theorems, -DwarningAsError=true, zero
Classical.choice, zero sorryAx, zero Lean.ofReduceBool). Independently, the AST-audited
zero-float Python suite src/python/verify_quantum_inertia_bounds.py (AST_FLOATS=0,
AST_DIVS=0, --no-write supported) runs exact Faddeev–LeVerrier plus zero-tolerance rational
Sturm inertia counts across all 16 real Prism classes, all 128 real Octahedron classes, signed
Moser, direct Z[i] joins K1 ∨ Prism, K2 ∨ Prism, K1 ∨ 2 Prism, and direct real/unsigned joins
G1, G2.
3

--- PAGE ---

Table 1: Summary of division-algebra Cvetković (CvF) and Elphick–Wocjan (EWF) inertia
bounds across unsigned, real (R), complex (C), and quaternionic (H) connections.
Graph / Family (α, χ) Unsigned (Cvu, EWu) Real Signed (CvR, EWR) Complex / Quat. (CvC/H, EWC/H) Separation Type
Triangular Prism K3□K2 (2, 3) (4, 2) (3, 5 2 ) (exact) (2, 3) (µ4 exact) Strict 3-tier on both Cv & EW
Gm = K1 ∨ m(K3□K2) (m ≥ 1) (2m, 4) (4m, ≤ 3) (3m, ≤ 5 2 + 1 2m ≤ 3) (2m, ≥ 3 + 1 2m ) (µ4) Exact 4m > 3m > 2m + χ = 4 jump
Gm,t = Kt ∨ m(K3□K2) (2m, t + 3) (≥ 4m, −) (≥ 3m, −) (2m, ≥ 3 + t 2m ) (µ4) Exact Cvµ4 = α, Schur St ≻ 0
Moser Spindle (n = 7) (2, 4) (3, 7 3 ) (2, 7 2 ) (2 neg. edges) (2, ≥ 7 2 ) Real jump certifies α = 2 & χ = 4
Octahedron K2,2,2 (n = 6) (2, 3) (4, 3) (2, 3) (exact) (2, 3) Real jump certifies α = 2
Figure 1: (a) Hand-verifiable integer IVT sign evaluations of the µ4 Prism factor P (x) =
x4 −2x3 −4x2 +8x−2 at x ∈ {0, 1, 2} (Theorem 1.2a, Lean Theorem 3). (b) Symplectic 2-blowup
architecture mapping any quaternionic Hermitian matrix H on G to a complex Hermitian matrix
χC(H) on G[2K1] (Theorem 1.1).
2 Proof of Theorem 1.1: Quaternionic Persistence via Symplec-
tic 2-Blowup
Figure 1 depicts both the symplectic 2-blowup mechanism proving Theorem 1.1 and the integer
Intermediate Value Theorem roots of the µ4 Prism quartic factor P (x).
Proof of Theorem 1.1. Write any Hermitian quaternionic matrix H ∈ Hn×n supported on G
uniquely as H = A + Bj with A, B ∈ Cn×n, where H ∗ = H forces A∗ = A and BT = −B [9].
Since Huv = 0 whenever u = v or uv /∈ E, both A and B vanish on the diagonal and on all
non-edges of G. Consider the complex symplectic representation [9, Section 4]:
χC(H) :=
( A B
−B A
)
∈ C2n×2n.
Because A∗ = A and (−B)∗ = −BT = B, the matrix χC(H) is complex Hermitian. By [9,
Theorem 5.4 and Corollary 6.2], the real eigenvalues of χC(H) are precisely the real right-
eigenvalues λ1, . . . , λn of H, each with doubled multiplicity:
In
(
χC(H)
)
= (2n+, 2n0, 2n−), s±( χC(H) ) = 2s±(H),
λ1
(
χC(H)
)
= λ1(H), λ2n
(
χC(H)
)
= λn(H).
Now form the 2-blowup graph G[2K1] on vertex set V ×{1, 2}, where (u, a) ∼ (v, b) iff uv ∈ E(G).
Because Auv = Buv = 0 whenever u = v or uv /∈ E(G), the complex Hermitian matrix χC(H)
is supported on G[2K1] (zero on the diagonal and on all non-edges of G[2K1]). Furthermore:
• Every independent set I ⊆ V (G) lifts to the independent set I × {1, 2} in G[2K1], so
α(G[2K1]) = 2α(G).
4

--- PAGE ---

Figure 2: (a) Exact connected three-tier Cvetković separation on Gm = K1 ∨ (m · (K3□K2))
(n = 6m + 1, α = 2m), giving Cvu(Gm) = 4m > CvR(Gm) = 3m > Cvµ4 (Gm) = 2m for all
m ≥ 1. (b) Elphick–Wocjan 4-chromaticity threshold separation on Gm for all m ≥ 1: every real
signing obeys EWR(Gm) ≤ 5 2 + 1 2m ≤ 3 while the µ4 witness achieves EWµ4 (Gm) ≥ 3 + 1 2m > 3
(Theorem 1.2c).
• Every proper χ-coloring c : V (G) → {1, . . . , χ} lifts to the proper χ-coloring (u, a) ↦→ c(u)
of G[2K1], so χ(G[2K1]) = χ(G).
Applying the complex Hermitian versions of Cvetković’s inertia bound [3], Elphick and Wocjan’s
chromatic inertia bound [4], Wocjan and Elphick’s symmetric Hoffman bound [7], and Ando and
Lin’s square-energy bound [2] to M := χC(H) on G[2K1] (each of which holds verbatim for any
zero-diagonal complex Hermitian matrix supported on a graph: Cvetković follows immediately
by Cauchy interlacing on the zero principal submatrix indexed by I × {1, 2}, while a proper
χ-coloring partitions M into χ zero diagonal blocks so the complex unitary pinching identity∑χ−1
r=1 U ∗ r M Ur = −M with Ur := ⊕χ c=1 ζ rc χ I|Vc|, ζχ = e2πi/χ, directly yields Wocjan–Elphick’s
symmetric Hoffman, Elphick–Wocjan’s inertial, and Ando–Lin’s s+/s− inequalities for both M
and −M ) yields:
2α(G) = α(G[2K1]) ≤ min(2n+ + 2n0, 2n− + 2n0) =⇒ α(G) ≤ min(n+ + n0, n− + n0),
χ(G) = χ(G[2K1]) ≥ 1 + max
( 2n+
2n− , 2n− 2n+ ) = 1 + max ( n+ n− , n− n+ ) ,
with the factor of 2 cancelling identically (Lean Theorem 1), and likewise for symmetric Hoffman
and Ando–Lin. Since Tr(χC(H)) = 0 and χC(H) ⁄= 0, both n+, n− ≥ 1.
3 Proof of Theorem 1.2: Three-Tier Separation on K3□K2 and
Connected Family Gm,t
Figure 2 displays both the linearly growing connected Cvetković gap CvR(Gm) − Cvµ4 (Gm) ≥
m − 1 and the 4-chromaticity threshold separation on Gm.
Proof of Theorem 1.2. Part (a) (Triangular Prism K3□K2). Label the two trian-
gles {0, 1, 2} and {3, 4, 5} with spokes {0, 3}, {1, 4}, {2, 5}, so α(K3□K2) = 2 and
χ(K3□K2) = 3. Fixing the spanning tree {(0, 1), (0, 2), (0, 3), (1, 4), (2, 5)} to +1 leaves
4 chords {(1, 2), (3, 4), (4, 5), (3, 5)}, yielding 24 = 16 real switching classes. Suite 1 of
verify_quantum_inertia_bounds.py computes exact integer Faddeev–LeVerrier characteris-
tic polynomials and zero-tolerance square-free rational Sturm inertia counts over all 16 classes,
5

--- PAGE ---

certifying the exact multiset {(2, 2, 2)(2), (3, 0, 3)(8), (3, 1, 2)(3), (2, 1, 3)(3)}. For the unsigned
prism (+1 everywhere), In = (2, 2, 2), giving Cvu = 4 and EWu = 2. Across all 16 real classes,
every class satisfies 2 ≤ n+, n− ≤ 3, min(n+ + n0, n− + n0) ≥ 3 (attained with (3, 0, 3)), and
1 + max(n+/n−, n−/n+) ≤ 1 + 3 2 = 5 2 (attained with (3, 1, 2) and (2, 1, 3)).
Over µ4 = {±1, ±i}, assign chords (1, 2) ↦→ +i, (3, 4) ↦→ −i, (4, 5) ↦→ +1, and (3, 5) ↦→ +i
(conjugates on reversed arcs) to form Apr ∈ Z[i]6×6. Suite 2 (via exact Z[i] Faddeev–LeVerrier,
with degree-6 annihilation, trace, and Z[x] factorization verified in Lean Theorems 4 and 6)
certifies that Apr has characteristic polynomial
det(xI6 − Apr) = x6 − 9x4 + 2x3 + 18x2 − 12x + 2 = (x2 + 2x − 1)(x4 − 2x3 − 4x2 + 8x − 2).
Set Q(x) := x2 + 2x − 1 and P (x) := x4 − 2x3 − 4x2 + 8x − 2. By exact integer evaluation (Lean
Theorem 3):
• Q(−3) = 2 > 0, Q(0) = −1 < 0, Q(1) = 2 > 0: Q has 1 root in (−3, 0) and 1 root in
(0, 1).
• P (−3) = 73 > 0, P (0) = −2 < 0, P (1) = 1 > 0, P (2) = −2 < 0, P (3) = 13 > 0: by
the Intermediate Value Theorem, P has 1 root in (−3, 0) and 3 distinct positive roots in
(0, 1), (1, 2), and (2, 3).
Because all 6 roots are accounted for and nonzero, In(Apr) = (4, 0, 2). Together with Theo-
rem 1.1 (CvH ≥ α = 2 and EWH ≤ χ = 3) and Lean Theorem 7, this establishes (3).
Part (b) (Schur-complement lifting to Gm,t). Let u := (1, i, −1, −i, −1, 1)T ∈ µ6 4 and
v := e2 − e5 = (0, 0, 1, 0, 0, −1)T . Direct column subtraction of Apr (verified by rfl in Lean
Theorem 4 and Suite 2) gives Aprv = u and u∗v = (−1) − 1 = −2. Since Apr is nonsingular
(det(Apr) = 2), v = A−1 pr u and hence u∗A−1 pr u = −2.
Now equip Gm,t = Kt ∨ (m · (K3□K2)) with A(Kt, −1) = It − Jt on Kt, B := Im ⊗ Apr on
the m prism copies, and the rank-1 unit-modulus cross block U := 1T t ⊗ (1m ⊗ u) ∈ µ6m×t 4 :
A(Gm,t, ωµ4 ) =
(It − Jt U ∗
U Im ⊗ Apr
)
.
Because B = Im ⊗ Apr is invertible with In(B) = (4m, 0, 2m), its t × t Schur complement is
St := (It − Jt) − U ∗B−1U = (It − Jt) − ( m · u∗A−1 pr u ) Jt = It + (2m − 1)Jt.
The eigenvalues of St are 1 (multiplicity t − 1) and 1 + t(2m − 1) (multiplicity 1), all strictly
positive for m, t ≥ 1 (Lean Theorem 2). By Haynsworth’s inertia additivity formula [6],
In
(
A(Gm,t, ωµ4 )
)
= In(B) + In(St) = (4m, 0, 2m) + (t, 0, 0) = (4m + t, 0, 2m).
Since α(Gm,t) = max(1, 2m) = 2m (any independent set uses either a single vertex of Kt
or at most 2 vertices per prism copy), Theorem 1.1 yields (4). Suite 2 also directly verifies
(4m + t, 0, 2m) via exact Z[i] Faddeev–LeVerrier and Sturm for (t, m) ∈ {(1, 1), (2, 1), (1, 2)}.
Part (c) (Exact connected three-tier Cvetković hierarchy and 4-chromaticity
separation on Gm = Gm,1 for all m ≥ 1). First observe that by Cauchy’s interlacing
theorem, adding a single vertex to a Hermitian matrix B of order N − 1 to form A of order N
satisfies n+(B) ≤ n+(A) ≤ n+(B) + 1 and n−(B) ≤ n−(A) ≤ n−(B) + 1, and consequently also
preserves n+ + n0 = N − n− ≥ (N − 1) − n−(B) = n+(B) + n0(B) and n− + n0 ≥ n−(B) + n0(B)
monotonically (by induction, adding t vertices in Gm,t likewise preserves n+ + n0 and n− + n0,
giving Cvu(Gm,t) ≥ 4m and CvR(Gm,t) ≥ 3m in Table 1).
For any real {±1} signing σ of Gm, deleting the apex vertex v0 yields the block-diagonal
principal submatrix Bσ on m disjoint copies of K3□K2. By Part (a) and additivity across
6

--- PAGE ---

disjoint blocks, 2m ≤ n+(Bσ), n−(Bσ) ≤ 3m and min(n+(Bσ) + n0(Bσ), n−(Bσ) + n0(Bσ)) ≥
3m. Exact interlacing monotonicity immediately yields
2m ≤ n+(A(Gm, σ)), n−(A(Gm, σ)) ≤ 3m + 1, CvR(Gm) ≥ 3m.
To prove the matching upper bound CvR(Gm) ≤ 3m, consider the real signed Prism ma-
trix Asym :=
(
A(K3) I3
I3 −A(K3)
)
(all +1 on triangle {0, 1, 2} and spokes, all −1 on triangle
{3, 4, 5}). Since A2 sym = I2 ⊗ (A(K3)2 + I3) and A(K3) has spectrum {2, −1, −1}, Asym
has exact spectrum {±
√
5, ±
√
2, ±
√
2} and exact inertia (3, 0, 3) (Lean Theorem 5 verifies
A4 sym − 7A2 sym + 10I6 = 0, and Suite 2 verifies det(xI6 − Asym) = (x2 − 5)(x2 − 2)2). Moreover,
for z := e0 + e3 = (1, 0, 0, 1, 0, 0)T , direct multiplication (Lean Theorem 5) gives Asymz = w :=
(1, 1, 1, 1, −1, −1)T ∈ {±1}6 and wT A−1 symw = wT z = +2 > 0. Equipping Gm with Im ⊗ Asym
on the m prism copies and 1m ⊗ w on the apex edges produces a real {±1} signing σR with
1 × 1 Schur complement SR 1 = 0 − m(wT A−1 symw) = −2m < 0. By Haynsworth’s formula [6],
In(A(Gm, σR)) = (3m, 0, 3m) + (0, 0, 1) = (3m, 0, 3m + 1) (directly verified by exact Sturm in
Suite 2 for m = 1, 2), whence CvR(Gm) ≤ Cv(Gm, σR) = 3m, establishing CvR(Gm) = 3m for
every m ≥ 1.
For the unsigned adjacency matrix A(Gm), because A(K3□K2)16 = 316 and In(A(K3□K2)) =
(2, 2, 2), A(Gm) decomposes orthogonally into the (6m − 1)-dimensional subspace orthogonal
to 16m (zero on v0, which removes a single +3 eigenvalue from m prism copies and thus has
inertia (2m − 1, 2m, 2m)) and the 2-dimensional equitable quotient
(
0
√
6m√
6m 3
)
(determinant
−6m < 0, inertia (1, 0, 1)). Hence In(A(Gm)) = (2m, 2m, 2m + 1) (verified by Sturm in Suite 2
for m = 1, 2), proving Cvu(Gm) = min(4m, 4m + 1) = 4m and completing (5) for all m ≥ 1.
Finally, for Elphick–Wocjan’s bound, since every real signing obeys 2m ≤ n+, n− ≤ 3m + 1,
Lean Theorem 2 proves 3m + 1 ≤ 2(2m) for all m ≥ 1 (strict for m ≥ 2), whence EWR(Gm) ≤
1 + 3m+1 2m = 5 2 + 1 2m ≤ 3 and ⌈EWR(Gm)⌉ ≤ 3 < 4 = χ(Gm), whereas (4) yields EWµ4 (Gm) ≥
1 + 4m+1 2m = 3 + 1 2m > 3 and ⌈EWµ4 (Gm)⌉ = 4 = χ(Gm) for every m ≥ 1, proving (6).
4 Proof of Theorem 1.3: Signed Inertia Jumps on Moser Spindle
and Octahedron
Figure 3 summarizes the exact benchmark comparison across the Triangular Prism, Moser
Spindle, and Octahedron together with the Lean 4.36.0 algebraic certificates.
Proof of Theorem 1.3. Part (a) (Moser Spindle). Label the Moser Spindle vertices
{0, 1, . . . , 6} with edges (0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (0, 4), (0, 5), (4, 5), (4, 6), (5, 6), and (3, 6)
(α = 2, χ = 4). Suite 3 certifies that unsigned A(Moser) has exact inertia (3, 0, 4) (Cvu = 3,
EWu = 7 3 ). Flipping only the two edges (1, 2) and (4, 5) to −1 gives the real symmet-
ric matrix AMoser ∈ {0, ±1}7×7 with two orthogonal +1 eigenvectors (0, 1, −1, 0, 0, 0, 0)T and
(0, 0, 0, 0, 1, −1, 0)T , degree-6 annihilating polynomial (x−1)(x2 +2x−1)(x3 −7x+4) (certified by
rfl in Lean Theorems 5–6), and exact characteristic polynomial (x−1)2(x2 +2x−1)(x3 −7x+4)
(verified via exact integer Faddeev–LeVerrier in Suite 3). By exact integer IVT evalu-
ation of R(x) := x3 − 7x + 4 (R(−3) = −2 < 0, R(0) = 4 > 0, R(1) = −2 < 0,
R(3) = 10 > 0; Lean Theorem 3) together with Q(x) = x2 + 2x − 1 (1 positive, 1 nega-
tive) and (x − 1)2 (2 positive), In(AMoser) = (5, 0, 2). Hence CvR(Moser) = min(5, 2) = 2 = α
and EWR(Moser) ≥ 1 + 5 2 = 7 2 > 3 =⇒ ⌈EWR(Moser)⌉ = 4 = χ (Lean Theorem 7).
Part (b) (Octahedron K2,2,2). Suite 3 verifies unsigned inertia (1, 3, 2) (Cvu = 4) and
exhaustively audits all 27 = 128 real switching classes of K2,2,2 via exact integer Faddeev–
LeVerrier and rational Sturm counts, certifying attainment of inertia (2, 0, 4) and therefore
CvR(K2,2,2) = 2 = α and EWR(K2,2,2) = 3 = χ.
7

--- PAGE ---

Figure 3: (a) Exact Cvetković inertia upper bounds CvF(G) versus true α(G) = 2 across
Triangular Prism K3□K2, Moser Spindle, and Octahedron K2,2,2 (Theorems 1.2a and 1.3).
(b) Summary of the exact µ4 Prism, Schur vector, and 2-negative-edge signed Moser Spindle
certificates verified in Lean 4.36.0.
5 Formalization in Lean 4.36.0 and Zero-Float Certification
All extracted scalar algebraic identities, IVT evaluations, and finite matrix certificates are in-
dependently verified by two archived artifacts:
1. Constructive Lean 4.36.0 core (src/lean/QuantumInertiaCore.lean). Com-
piled with lean -DwarningAsError=true and zero Mathlib dependencies, all 7 public
theorems pass #print axioms with zero Classical.choice, zero sorryAx, and zero
Lean.ofReduceBool (Theorems 1–2 depend only on [propext, Quot.sound], Theo-
rems 4–6 only on [propext], and Theorems 3 and 7 on zero axioms). Theorems 1–2
formalize symplectic 2-blowup inertia scaling, connected exact gap and ∀m ≥ 1 threshold
inequalities, and Schur-complement positivity 1 + t(2m − 1) > 0; Theorem 3 checks exact
integer IVT signs of Q, P, R (including P (−3) = 73); Theorems 4–6 verify by definitional
rfl the µ4 Prism matrix Apr (degree-6 annihilation, traces Tr(A2 pr) = 18, Tr(A3 pr) = −6,
and Schur vector Apr(e2 − e5) = u, u∗A−1 pr u = −2), the real (3, 0, 3) Prism witness Asym
(A4 sym − 7A2 sym + 10I6 = 0, Asym(e0 + e3) = w, wT A−1 symw = 2), the signed Moser Spindle
matrix (two orthogonal +1 eigenvectors and degree-6 annihilation), and the exact Z[x]
polynomial factorizations; Theorem 7 proves the three-tier inequalities by decide. Full
characteristic polynomials via exact Faddeev–LeVerrier and Sturm counts are verified in
Python, while the symplectic representation χC(H) [9], Haynsworth’s inertia formula [6],
Cauchy interlacing, and the real Intermediate Value Theorem are proved analytically in
Sections 2–4.
2. AST-audited zero-float Python suite (src/python/verify_quantum_inertia_
bounds.py). Enforcing AST_FLOATS=0 and AST_DIVS=0 (--no-write supported), Suite 1
runs the exhaustive 16-class real Prism Sturm audit; Suite 2 verifies Apr, u∗A−1 pr u = −2,
direct Z[i] Sturm inertia counts on K1 ∨ Prism, K2 ∨ Prism, and K1 ∨ 2 Prism, the real
witness Asym (wT A−1 symw = +2), and direct Z Sturm inertia counts on real and unsigned
G1, G2; Suite 3 executes the Moser Spindle and exhaustive 128-class real Octahedron
audits. Output is archived in data/quantum_inertia_bounds_verification.json.
8

--- PAGE ---

6 Discussion and Open Problems
Theorems 1.1–1.3 show that while Cvetković and Elphick–Wocjan inertia bounds persist uni-
versally over non-commutative quaternions H, restricting to unit-modulus connections induces
sharp, linearly growing connected separations between unsigned, real signed, and complex µ4
adjacency matrices.
Open problems.
1. Strict quaternionic-over-complex inertia separation. Does there exist a finite simple graph
G for which CvH(G) < CvC(G) or EWH(G) > EWC(G) strictly over unit-modulus con-
nections?
2. Exact threshold for real-vs-complex chromatic separation on triangle-free graphs. Our con-
nected family Gm contains triangles; does there exist a triangle-free graph G (e.g. a gen-
eralized Mycielski or Kneser graph) with CvC(G) < CvR(G) or ⌈EWC(G)⌉ > ⌈EWR(G)⌉?
3. Quantum inertia bounds on graph powers. In light of Abiad, van de Berg, and Mattheus [1],
to what extent can unit-modulus complex connections sharpen inertia bounds on graph
powers Gk compared to unsigned and polynomial-weighted adjacency matrices?
Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for algebraic
exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python verifica-
tion. All theorem statements, proofs, Lean kernels, and verification scripts were independently
checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/lean/
QuantumInertiaCore.lean), zero-float verification script (src/python/verify_quantum_
inertia_bounds.py), figure generator (src/python/generate_figures.py), and verification
output (data/quantum_inertia_bounds_verification.json) are archived in the AIRR
repository under CC-BY-4.0 (manuscript), CC0-1.0 (data), and MIT (code).
References
[1] Aida Abiad, Nils van de Berg, and Sam Mattheus. The limits of inertia bounds on graph
powers, November 2026. arXiv:2611.24865 [math.CO].
[2] Tsuyoshi Ando and Minghua Lin. Proof of a conjectured lower bound on the chromatic
number of a graph. Linear Algebra and its Applications, 485:480–484, 2015. doi: 10.1016/j.
laa.2015.08.007.
[3] Dragoš M. Cvetković. Graphs and their spectra. Publikacije Elektrotehničkog fakulteta.
Serija Matematika i fizika, (354–356):1–50, 1971.
[4] Clive Elphick and Pawel Wocjan. An inertial lower bound for the chromatic number of a
graph. The Electronic Journal of Combinatorics, 24(1):#P1.58, 2017. doi: 10.37236/6404.
[5] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017. doi: 10.1002/jgt.22057.
[6] Emilie V. Haynsworth. Determination of the inertia of a partitioned Hermitian matrix.
Linear Algebra and its Applications, 1(1):73–81, 1968. doi: 10.1016/0024-3795(68)90050-5.
9

--- PAGE ---

[7] Pawel Wocjan and Clive Elphick. New spectral bounds on the chromatic number encom-
passing all eigenvalues of the adjacency matrix. The Electronic Journal of Combinatorics,
20(3):#P37, 2013. doi: 10.37236/2735.
[8] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982. doi:
10.1016/0166-218X(82)90033-6.
[9] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applications,
251:21–57, 1997. doi: 10.1016/0024-3795(95)00543-9.
10
