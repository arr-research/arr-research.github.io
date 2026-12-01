# Quaternionic Doubly Nonnegative Lifting, Weighted Vector-Chromatic Square-Energy Laws, and Real-vs-Complex Frustration Separation

- **AIRR ID:** `ARR-2026-79FFJPHXJX8QER27` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

Following the mid-2026 doubly nonnegative (DNN) resolutions of the Elphick-Farber-Goldberg-Wocjan square-energy conjecture and positive square-energy Turan theorem by Liu, Tang, and Zhang and the signed-graph extension by Hu and Han, we overcome the non-Hermiticity of raw quaternionic Hadamard products to unify square-energy theory across R, C, and non-commutative H. First, we prove the Quaternionic Modulus-Squared DNN Lifting Theorem: for any zero-diagonal Hermitian A = A_+ - A_- in H^{n x n}, cyclic real-part invariance Re(pq) = Re(qp) realizes B^+_{uv} = |(A_+)_{uv}|^2 and B^-_{uv} = |(A_-)_{uv}|^2 as real Euclidean Gram matrices in DNN_n with C_{uv} = Re(conj((A_+)_{uv})(A_-)_{uv}) >= 0, C*1 = 0, and B^+ + B^- - 2C = |A|^{o 2}. Second, we prove a self-contained Weighted Quaternionic Vector-Chromatic Square-Energy Law max(s^+, s^-) <= ||A||_F^2 (1 - 1/chi_v(G)) (generalizing Wocjan-Elphick-Anekstein and Coutinho-Spier-Zhang to arbitrary positive edge weights, quaternionic phases, and Schrijver's chi_v(G) = theta'(bar{G})), lift both 2026 DNN theorems to C and H (conditional on the cited real DNN_n inequalities), prove exact K_n equality rigidity over H, and refute naive max-spanning-tree weighting on a (10,10,1) triangle. Third, we prove a sharp Real-vs-Complex Frustration Dichotomy: over C and H every graph achieves zero square-energy imbalance Delta_s = 0 via purely imaginary orientations A = iS, whereas over R every odd cycle C_{2m+1} obeys s^+(C_{2m+1}) - s^-(C_{2m+1}) = (-1)^(m-1) (2 sec(pi/(2m+1)) - 2) != 0, and every frustrated real signed K_n^pm (n >= 4) obeys the unconditional discrete stability gap min(s^+, s^-) > (n - 1) + 4(n - 2)/(n + 2) (while K_n^(1-) achieves n + 6 - 24/n + O(n^-2) and complex phase deformation collapses continuously to n - 1). Core algebraic and polynomial gap proofs are formalized in standalone constructive Lean 4.36.0 (8 theorems, zero Classical.choice, zero sorry) alongside an AST-audited zero-float Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Quaternionic Doubly Nonnegative Lifting, Weighted
Vector-Chromatic Square-Energy Laws, and
Real-vs-Complex Frustration Separation
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-79FFJPHXJX8QER27 (v1)
MSC 2020: 05C50, 05C22, 05C15, 15B48, 15A42
Abstract
In mid-2026, Liu, Tang, and Zhang resolved both the Elphick–Farber–Goldberg–Wocjan
square-energy conjecture min{s+(G), s−(G)} ≥ n − 1 (arXiv:2607.18031) and the pos-
itive square-energy Turán bound
√
s+(G) ≤ (1 − 1/ω(G))n (arXiv:2607.18044) by re-
laxing Hadamard squares of positive semidefinite matrices to the real doubly nonnegative
cone DNNn, and Hu and Han extended the square-energy bound to real signed graphs
(arXiv:2608.18492). Over the non-commutative quaternions H, however, raw entrywise
Hadamard products break the doubly nonnegative framework: for distinct Hermitian PSD
matrices X ̸= Y , X ◦ Y fails even to be Hermitian, while even X ◦ X fails both entrywise
nonnegativity and positive semidefiniteness (e.g., (vv∗)◦2 = 2I3 − J3 for v = (1, i, j)T has
eigenvalue −1).
Here we resolve this obstruction and establish four main results across all three
real associative normed division algebras F ∈ {R, C, H}. First, we prove the Quater-
nionic Modulus-Squared DNN Lifting Theorem: for every zero-diagonal Hermitian
matrix A = A+ − A− ∈ Hn×n (A+, A− ⪰ 0, A+A− = 0), the cyclic real-part iden-
tity Re(pq) = Re(qp) realizes B± uv := |(A±)uv |2 as real Euclidean Gram matrices in
Hr×r ∼= R4r2 , proving B+, B− ∈ DNNn, C ⪰ 0 (where Cuv := Re((A+)uv (A−)uv ))
with C1 = 0, B+ + B− − 2C = |A|◦2, and (s±(A))2 ≤ ∥A∥2 F ⟨A(G), B±⟩. Second,
extending the unweighted vector-chromatic inequalities of Wocjan–Elphick–Anekstein,
Coutinho–Spier, and Coutinho–Spier–Zhang to arbitrary positive edge weights and non-
commutative quaternionic phases, we prove a self-contained Weighted Quaternionic
Vector-Chromatic Square-Energy Law max{s+(A), s−(A)} ≤ ∥A∥2 F (1 − 1/χv (G)), equiva-
lently χ(G) ≥ χsv(G) = ϑ(G) ≥ χv (G) = ϑ′(G) ≥ 1 + max{s+/s−, s−/s+} for Schrijver’s
ϑ′(G) = χv (G); we lift both 2026 DNN theorems unconditionally (conditional on the real
DNNn cone inequalities of [5–7]) to complex magnetic and quaternionic unit-modulus
graphs; we prove exact Kn equality rigidity over H (s−(Kn, ω) = n − 1 ⇐⇒ ω ∼ +1);
and we show via a (10, 10, 1)-weighted triangle that naive max-spanning-tree weighting
fails (s− < 200). Third, we establish a sharp Real-vs-Complex Frustration Dichotomy:
over C and H, every graph admits zero square-energy imbalance ∆s = |s+ − s−| = 0 via
purely imaginary orientations A = iS, whereas over R every odd cycle C2m+1 satisfies the
exact sign-alternating law s+(C2m+1) − s−(C2m+1) = (−1)m−1(2 sec(π/(2m + 1)) − 2) ̸= 0;
moreover, on Kn (n ≥ 4), every frustrated real signing obeys the unconditional discrete
stability gap min{s+, s−} > (n − 1) + 4(n−2) n+2 (with K (1−) n attaining n + 6 − 24/n + O(n−2)
and certified unique over all switching classes for n = 4, 5, 6), whereas complex single-edge
phase deformation collapses continuously to n − 1 + O(θ2). Core algebraic identities and
polynomial gap certificates are formalized in standalone constructive Lean 4.36.0 (8 the-
orems, zero Classical.choice, zero sorry) alongside an AST-audited zero-float Python
suite.
1
AIRR.SCIENCE  ·  ARR-2026-79FFJPHXJX8QER27 v1  [math.CO]  1 Dec 2026

--- PAGE ---

1 Introduction and Main Results
Let G = (V, E) be a simple undirected graph on n = |V | ≥ 2 vertices with e(G) = |E| edges,
c(G) connected components, clique number ω(G), and chromatic number χ(G). For a real
associative normed division algebra F ∈ {R, C, H}, let A ∈ Fn×n be a zero-diagonal Hermitian
matrix (A∗ = A, Auu = 0) supported on E(G) with positive edge moduli wuv := |Auv| > 0 for
uv ∈ E(G) and Auv = 0 for uv /∈ E(G). When wuv = 1 for all uv ∈ E(G), we write A = A(G, ω)
for the adjacency operator of a signed (F = R [11]), complex magnetic (F = C), or quaternionic
(F = H) graph with unit-modulus connection ω : E(G) → S(F) := {z ∈ F : |z| = 1} satisfying
ω(v, u) = ω(u, v).
By the quaternionic spectral theorem [12], A admits a unitary diagonalization A = U ΛU ∗
with n real right-eigenvalues λ1(A) ≥ λ2(A) ≥ · · · ≥ λn(A) (each appearing with doubled
multiplicity in the complex symplectic embedding χ(A) ∈ C2n×2n). The positive and negative
square energies of A are defined by
s+(A) := ∑
λi(A)>0
λi(A)2 = TrR(A2 +), s−(A) := ∑
λi(A)<0
λi(A)2 = TrR(A2 −), (1)
where TrR(M ) := Re(Tr(M )) and A = A+ − A− is the spectral Jordan decomposition into
Hermitian positive semidefinite matrices A+, A− ⪰ 0 over F with A+A− = 0, so that s+(A) +
s−(A) = TrR(A2) = ∥A∥2 F = 2 ∑ uv∈E w2 uv (which equals 2e(G) in the unit-modulus case).
For unsigned graphs (ω ≡ +1), Wocjan and Elphick [9] conjectured and Ando and Lin [1]
proved the chromatic square-energy inequality χ(G) ≥ 1 + max{s+(G)/s−(G), s−(G)/s+(G)};
Wocjan, Elphick, and Anekstein [10] conjectured its sharpening to the vector chromatic number
χv(G) = ϑ′(G), which was subsequently proved and investigated via conic programming and
Hermitian/vertex-weighted extensions by Coutinho and Spier [2] and Coutinho, Spier, and
Zhang [3]. Elphick, Farber, Goldberg, and Wocjan [4] also conjectured min{s+(G), s−(G)} ≥
n − 1 for every connected graph G. In July 2026, Liu, Tang, and Zhang [6, 7] resolved both
the square-energy conjecture (including its disconnected form min{s+(G), s−(G)} ≥ n − c(G))
and the positive square-energy Turán strengthening
√
s+(G) ≤ (1 − 1/ω(G))n by relaxing the
entrywise Hadamard squares A± ◦ A± into the real doubly nonnegative cone DNNn := {M ∈
Rn×n : M T = M, M ⪰ 0, Muv ≥ 0}. Shortly thereafter, Hu and Han [5] extended the
square-energy inequality to real signed graphs (s+(G, σ) ≤ 2e(G) − n + 1 for connected G).
Extending the doubly nonnegative framework to non-commutative quaternionic operators
A ∈ Hn×n faces two immediate algebraic obstacles: for distinct quaternionic Hermitian PSD
matrices X, Y ∈ Hn×n, the raw entrywise Hadamard product (X ◦ Y )uv = XuvYuv need not
even be Hermitian (for X =
( 1 i
−i 1
)
and Y =
(
1 j
−j 1
)
, (X ◦ Y )12 = ij = k while (X ◦ Y )21 =
(−i)(−j) = k ̸= −k = (X ◦ Y )12), and even for X = Y the Hadamard square X ◦ X fails both
entrywise nonnegativity and positive semidefiniteness (for v = (1, i, j)T ∈ H3, (vv∗)◦2 = 2I3 −J3
has eigenvalue −1 < 0). Our first theorem overcomes both obstacles cleanly by replacing raw
Hadamard products with real entrywise squared moduli.
Theorem 1.1 (Quaternionic Modulus-Squared Doubly Nonnegative Lifting). Let F ∈
{R, C, H}, let G = (V, E) be a simple graph on n vertices, and let A ∈ Fn×n be any
zero-diagonal Hermitian matrix supported on E(G) with edge moduli wuv = |Auv| > 0 on E(G)
and spectral decomposition A = A+ − A− (A+, A− ⪰ 0, A+A− = 0). Define the three real
symmetric n × n matrices
B+ uv := |(A+)uv|2, B− uv := |(A−)uv|2, Cuv := Re ( (A+)uv(A−)uv ) . (2)
Then, even over non-commutative H:
(a) B+, B− ∈ DNNn (real symmetric, positive semidefinite, and entrywise nonnegative), re-
alized explicitly as real Euclidean Gram matrices in Hr×r ∼= R4r2 via Re(pq) = Re(qp).
2

--- PAGE ---

(b) C ⪰ 0 over R with C1 = 0, Cuu = B+ uu = B− uu for all u ∈ V , B+ + B− − 2C = |A|◦2
(where (|A|◦2)uv = w2 uv on E(G) and 0 otherwise), and B+ uv = B− uv = Cuv ≥ 0 for every
non-edge uv /∈ E(G).
(c) 1T B+1 = s+(A), 1T B−1 = s−(A), and
s±(A) ≤ ∑
u∼v
wuv
√
B±uv, ( s±(A) )2 ≤ ∥A∥2 F · ⟨A(G), B±⟩, (3)
where A(G) is the unsigned 0–1 adjacency matrix of G and ⟨X, Y ⟩ := ∑ u,v XuvYuv.
Recall Schrijver’s refined Lovász theta number [8], written in complementary (chromatic)
form as the vector chromatic number χv(G) := ϑ′(G), defined for any graph G with e(G) ≥ 1
as the infimum of t > 1 for which there exists a real positive semidefinite matrix P ⪰ 0 with
Puu = 1 (∀u ∈ V ), Puv ≤ − 1 t−1 for all edges uv ∈ E(G), and Puv ≤ 1 for all non-edges
uv /∈ E(G) (equivalently P is the Gram matrix of unit vectors with inner product ≤ − 1 t−1 on
edges, since Cauchy–Schwarz automatically gives Puv ≤ 1 on non-edges). Requiring equality
Puv = − 1 t−1 on edges defines the strict vector chromatic number χsv(G) := ϑ(G), yielding the
standard sandwich hierarchy
ω(G) ≤ χv(G) = ϑ′(G) ≤ χsv(G) = ϑ(G) ≤ χ(G).
Theorem 1.2 (Weighted Vector-Chromatic Law, Quaternionic 2026 Lifting, and Exact Kn
Rigidity). Let F ∈ {R, C, H} and let G = (V, E) be a simple graph on n ≥ 2 vertices with
e(G) ≥ 1, c(G) connected components, and clique number ω(G).
(a) (Self-contained weighted quaternionic vector-chromatic law.) Extending [1–3, 10] to ar-
bitrary positive edge weights wuv = |Auv| > 0 and non-commutative quaternionic phases,
every zero-diagonal Hermitian A ∈ Fn×n supported on E(G) satisfies
max
{
s+(A), s−(A) } ≤ ∥A∥2 F
(
1 − 1 χv(G) ) ≤ ∥A∥2 F ( 1 − 1 χ(G) ) , (4)
equivalently
χ(G) ≥ χsv(G) = ϑ(G) ≥ χv(G) = ϑ′(G) ≥ 1 + max
{ s+(A)
s−(A) , s−(A) s+(A) } . (5)
(b) (Quaternionic lifting of the 2026 square-energy and Turán theorems and exact Kn rigidity.)
For every unit-modulus connection ω : E(G) → S(F), Theorem 1.1 lifts the real doubly
nonnegative inequalities of [5–7] directly to C and H:
min
{
s+(G, ω), s−(G, ω) } ≥ n−c(G), max {√ s+(G, ω), √ s−(G, ω) } ≤ ( 1 − 1 ω(G) ) n.
(6)
Moreover, on Kn (n ≥ 2), s−(Kn, ω) = n − 1 holds if and only if ω is gauge-equivalent to
+1 over H (i.e., ω(u, v) = gug−1 v for some g : V → S(H)), and s+(Kn, ω) = n − 1 if and
only if ω is gauge-equivalent to −1 over H.
(c) (Failure of naive max-spanning-tree weighting.) For non-unit edge weights wuv > 0,
the natural generalization min{s+(A), s−(A)} ≥ maxT ∑ e∈E(T ) w2 e fails already on the
unsigned (10, 10, 1)-weighted triangle K3, whose characteristic polynomial λ3−201λ−200 =
(λ + 1)(λ2 − λ − 200) yields s−(A) = 403−
√
801
2 ≈ 187.349 < 200 = 102 + 102 (while (4)
holds strictly: s+(A) ≈ 214.651 < 268 = 402(1 − 1 3 )).
3

--- PAGE ---

While Theorem 1.2 proves that the universal lower and upper square-energy laws are
completely invariant across R, C, H, our third main theorem uncovers a stark structural
dichotomy separating real signed graphs (R) from complex magnetic and quaternionic
graphs (C, H). Define the square-energy imbalance ∆s(G, ω) := |s+(G, ω) − s−(G, ω)| =
2e(G) − 2 min{s+(G, ω), s−(G, ω)}.
Theorem 1.3 (Real-vs-Complex Frustration Dichotomy: Odd-Cycle Law and Discrete Real Stability Gap). (a)
(Universal complex zero-imbalance vs. exact odd-cycle law over R.) Over C (and H),
every simple graph G admits a unit-modulus connection ω with exact zero imbalance
∆s(G, ω) = 0 (so s+ = s− = e(G)), realized explicitly by any purely imaginary orientation
A = iS (ST = −S ∈ {0, ±1}n×n). By contrast, over R, every odd cycle C2m+1 (m ≥ 1)
satisfies the exact sign-alternating identity
s+(C2m+1) − s−(C2m+1) = (−1)m−1
(
2 sec
( π
2m + 1
)
− 2
)
, (7)
and because C2m+1 has only two real switching classes (negatives of each other), every real
signing σ : E(C2m+1) → {±1} obeys the strict separation
∆s(C2m+1, σ) = 2 sec
( π
2m + 1
)
− 2 = π2
(2m + 1)2 + O(m−4) > 0 = min ω ∆s(C2m+1, ω).
(b) (Unconditional discrete real frustration gap on K± n vs. continuous complex collapse.) For
every n ≥ 4 and every frustrated (neither balanced nor anti-balanced) real signing σ :
E(Kn) → {±1},
λ1(Kn, σ) ≤ λ1
(
K(1−) n ) < (n − 1) − 4 n + 2 , min{s+, s−} > (n − 1) + 4(n − 2) n + 2 . (8)
Thus every frustrated real signed K± n sits above the floor n − 1 by an unconditional dis-
crete gap approaching +4 as n → ∞ (at least +4/3 for n = 4, +2 for n = 6, and
+8/3 for n = 10). The single-negative-edge complete graph K(1−) n has exact spectrum {
+1(1), (−1)(n−3), (n−4)±
√
(n+6)(n−2)
2
}
and exact negative square energy
s−( K(1−) n ) = (n − 3) +
(√
(n + 6)(n − 2) − (n − 4)
2
)2
= n + 6 − 24 n + O(n−2), (9)
and exhaustive zero-float Sturm audits certify that K(1−) n is the unique frustrated mini-
mizer (up to switching and negation) over all 8, 64, and 1024 labeled switching classes of
K± 4 , K ± 5 , K ± 6 . By stark contrast, over C (and H), perturbing a single edge of K(+) n to eiθ
(θ ∈ (0, 2π)) produces frustrated connections with s−(Kn, ωθ) = n − 1 + O(θ2) → n − 1
continuously, so the frustrated infimum gap vanishes identically over C and H.
Theorem 1.4 (Constructive Lean 4.36.0 Core and AST-Audited Zero-Float Certification).
The core integer and polynomial algebraic mechanisms underlying Theorems 1.1–1.3—
including the quaternionic cyclic real-part and Gram lifting identities over Z[i, j, k], the
2 × 2 raw Hadamard counterexample, the weighted Ando–Lin algebraic equivalence, the Kn
rigidity shell, the weighted K3 factorization, the K(1−) n discriminant and rational ceiling
Lhi, the three exact positivity remainders 4(n − 2)2, 8(n − 2), and (n − 4)n2 + n + 10
proving (8) for all n ≥ 4, and finite separation inequalities—are formalized in the
standalone Mathlib-free Lean 4.36.0 module src/lean/MagneticSquareEnergyCore.lean
(343 lines, 8 public theorems, -DwarningAsError=true, zero Classical.choice, zero
sorryAx, zero Lean.ofReduceBool). Independently, the AST-audited zero-float Python suite
4

--- PAGE ---

Table 1: Summary of universal invariance vs. real-complex frustration separation for square
energies over R, C, H.
Property / Quantity Real Signed R Complex Magnetic C Quaternionic H
Min square energy (unit weights) ≥ n − c(G) [5] ≥ n − c(G) (Thm 1.2b) ≥ n − c(G) (Thm 1.2b)
Turán ceiling
√
s± (unit) ≤ (1 − 1/ω)n ≤ (1 − 1/ω)n (Thm 1.2b) ≤ (1 − 1/ω)n (Thm 1.2b)
Weighted χv bound (wuv > 0) ≤ ∥A∥2 F (1 − 1/χv ) ≤ ∥A∥2 F (1 − 1/χv ) ≤ ∥A∥2 F (1 − 1/χv ) (Thm 1.2a)
Min imbalance ∆s(C2m+1, ω) 2 sec( π 2m+1 ) − 2 > 0 0 (A = iS, Thm 1.3a) 0 (A = iS)
Frustrated Kn gap above n − 1 > 4(n−2) n+2 → +4 (Thm 1.3b) 0 (θ → 0 collapse) 0 (θ → 0 collapse)
Figure 1: (a) Quaternionic Modulus-Squared DNN Lifting pipeline (Theorem 1.1): cyclic real-
part invariance bypasses the failure of raw quaternionic Hadamard products and maps A =
A+ −A− ∈ Hn×n into real doubly nonnegative Gram matrices B+, B− ∈ DNNn. (b) Normalized
square energy versus the vector-chromatic bound 1 − 1/χv(G) and chromatic bound 1 − 1/χ(G).
src/python/verify_magnetic_square_energy.py (AST_FLOATS=0, AST_DIVS=0, --no-write
supported) verifies via exact Sylvester leading principal minors the lifted matrices B+, B−, C
on KH 5 and a non-commuting {1, i, j, k}-weighted KH 4 , verifies weighted K3, purely imaginary
A = iS spectral symmetry on C3, C5, C7, K4, K5, exact K(1−) n characteristic polynomials for
n = 4, . . . , 12, and exhaustive Faddeev–LeVerrier plus rational Sturm audits over all 729 signed
graphs on n = 4 and all switching classes of K± 4 , K ± 5 , K ± 6 .
2 Proof of Theorem 1.1: Quaternionic Modulus-Squared DNN
Lifting
Figure 1 summarizes the lifting architecture and the strict vector-chromatic improvement over
χ(G).
Proof of Theorem 1.1. Write the quaternionic spectral decomposition A = U ΛU ∗ [12] as A =
A+ − A−, where
A+ =
r+∑
j=1
λj vj v∗ j , A− =
r−∑
ℓ=1
µℓwℓw∗ ℓ
with λj > 0, µℓ > 0, and orthonormal right-eigenvectors v1, . . . , vr+ , w1, . . . , wr− ∈ Fn (A+A− =
0).
5

--- PAGE ---

Part (a) (Gram realization of B+, B− ∈ DNNn). For any u, v ∈ V , (A+)uv =∑r+
j=1 λj vj,uvj,v and (A+)uv = ∑r+ j=1 λj vj,vvj,u. Therefore
B+ uv = |(A+)uv|2 = Re ( (A+)uv(A+)uv ) = r+∑
j,m=1
λj λm Re
(
vj,vvj,u vm,uvm,v
)
.
Although H is non-commutative, the real part of a quaternion product is cyclically invariant:
Re(pq) = Re(qp) for all p, q ∈ H (formalized in Lean Theorem 1). Moving vj,v to the right yields
Re
(
vj,vvj,u vm,uvm,v
)
= Re
(
(vj,uvm,u)(vm,vvj,v)
)
= Re
(
(vj,uvm,u) (vj,vvm,v)
)
(using ab = ¯b¯a and ¯a = a; Lean Theorem 1). Identify Hr+×r+ with R4r2 + under the standard
Euclidean inner product ⟨X, Y ⟩R := ∑ j,m Re(XjmYjm), and define for each u ∈ V the vector
Φ+(u) ∈ Hr+×r+ with coordinates Φ+(u)jm := √ λj λm vj,uvm,u. Then
B+ uv = ⟨Φ+(u), Φ+(v)⟩ R4r2 + (∀ u, v ∈ V ).
Hence B+ is a real Gram matrix, so B+ ⪰ 0 over R; since B+ uv = |(A+)uv|2 ≥ 0 entrywise,
B+ ∈ DNNn. The identical argument with wℓ, µℓ proves B− ∈ DNNn.
Part (b) (Properties of C and modulus-squared decomposition). By the same
cyclic real-part identity,
Cuv = Re
(
(A+)uv(A−)uv
)
=
r+∑
j=1
r−∑
ℓ=1
λj µℓ Re
(
(vj,uwℓ,u) (vj,vwℓ,v)
)
= ⟨Ψ(u), Ψ(v)⟩R4r+r− ,
where Ψ(u)jℓ :=
√
λj µℓ vj,uwℓ,u ∈ H. Thus C ⪰ 0 over R. Moreover,
1T C1 = ∑
u,v∈V
Re
(
(A+)uv(A−)uv
)
=
∑
u,v∈V
Re
(
(A+)vu(A−)uv
)
= TrR(A+A−) = 0,
so ∥ ∑ u∈V Ψ(u)∥2 = 0 =⇒ ∑ u∈V Ψ(u) = 0 =⇒ C1 = 0. Since Auu = 0, (A+)uu = (A−)uu ≥
0 is real, giving Cuu = B+ uu = B− uu. For every pair (u, v), Auv = (A+)uv − (A−)uv yields
|Auv|2 = |(A+)uv −(A−)uv|2 = |(A+)uv|2 +|(A−)uv|2 −2 Re ( (A+)uv(A−)uv ) = B+ uv +B− uv −2Cuv,
so B+ + B− − 2C = |A|◦2. On any non-edge uv /∈ E(G), (A+)uv = (A−)uv, hence B+ uv = B− uv =
Cuv ≥ 0.
Part (c) (Trace identities and Cauchy–Schwarz bridge). We have 1T B+1 =∑
u,v |(A+)uv|2 = TrR(A∗ +A+) = TrR(A2 +) = s+(A), and similarly 1T B−1 = s−(A). From
A+A− = 0 we obtain AA+ = A2 +, so
s+(A) = TrR(AA+) = ∑
u∼v
Re
(
Auv(A+)vu
)
=
∑
u∼v
Re
(
Auv(A+)uv
)
≤
∑
u∼v
|Auv| |(A+)uv| =
∑
u∼v
wuv
√
B+uv.
Applying Cauchy–Schwarz over all 2e(G) ordered adjacent pairs (u, v) yields
(
s+(A) )2 ≤
(∑
u∼v
w2 uv
)(∑
u∼v
B+ uv
)
= ∥A∥2 F · ⟨A(G), B+⟩.
Replacing A by −A swaps A+ and A− and gives the identical inequalities for s−(A).
6

--- PAGE ---

3 Proof of Theorem 1.2: Vector-Chromatic Sharpness, 2026
Lifting, and Rigidity
Proof of Theorem 1.2. Part (a) (Weighted vector-chromatic square-energy law). Let
t > 1 be any feasible value in the definition of Schrijver’s vector chromatic number χv(G) =
ϑ′(G) [8], so there exists P ∈ Rn×n with P ⪰ 0, Puu = 1, Puv ≤ − 1 t−1 for all edges uv ∈ E(G),
and Puv ≤ 1 for all non-edges uv /∈ E(G). Set N := Jn − t t−1 A(G) − P . Checking every entry
of N :
• on the diagonal (u = v): Nuu = 1 − 0 − 1 = 0;
• on edges (uv ∈ E(G)): Nuv = 1 − t t−1 − Puv = − 1 t−1 − Puv ≥ 0;
• on non-edges (u ̸= v, uv /∈ E(G)): Nuv = 1 − 0 − Puv ≥ 0.
Hence Jn − t t−1 A(G) = P + N with P ⪰ 0 and N ≥ 0 entrywise. Taking the Frobenius inner
product with B+ ∈ DNNn (from Theorem 1.1(a)), both ⟨P, B+⟩ ≥ 0 (since P, B+ ⪰ 0) and
⟨N, B+⟩ ≥ 0 (since N, B+ ≥ 0), yielding
⟨A(G), B+⟩ ≤
(
1 − 1 t ) 1T B+1 = ( 1 − 1 t ) s+(A).
Substituting this into (3) gives (s+(A))2 ≤ ∥A∥2 F (1 − 1 t )s+(A). Dividing by s+(A) > 0 (since
e(G) ≥ 1 and TrR(A) = 0 force s+(A), s−(A) > 0) and taking the infimum over feasible t ↓ χv(G)
proves s+(A) ≤ ∥A∥2 F (1− 1 χv (G) ). Replacing A by −A gives the same bound for s−(A), establish-
ing (4). Since ∥A∥2 F = s+(A)+s−(A), rearranging s+(A) ≤ (s+(A)+s−(A))(1−1/χv(G)) yields
χv(G) ≥ 1 + s+(A)/s−(A) (Lean Theorem 3), and symmetrically for s−(A)/s+(A), proving (5).
Part (b) (Quaternionic lifting of 2026 DNN theorems and exact Kn rigidity).
When wuv = 1 for all uv ∈ E(G), Theorem 1.1(a),(c) guarantees that B+, B− ∈ DNNn satisfy
1T B±1 = s±(G, ω) ≤ ∑
u∼v
√
B±uv, s+(G, ω) + s−(G, ω) = 2e(G).
In [6] and [5], the authors prove directly over the real doubly nonnegative cone DNNn that every
B ∈ DNNn satisfies
(∑
u∼v
√Buv )2 ≤ (2e(G) − n + c(G)) 1T B1; inserting B = B+ and B = B−
immediately yields s±(G, ω) ≤ 2e(G)−n+c(G), hence min{s+(G, ω), s−(G, ω)} ≥ n−c(G) over
all F ∈ {R, C, H}. Likewise, [7] proves over DNNn that every B ∈ DNNn satisfies ∑ u∼v √Buv ≤
(1 − 1 ω(G) )n √ 1T B1, which applied to B+ and B− yields max{ √ s+(G, ω), √ s−(G, ω)} ≤ (1 −
1
ω(G) )n over all F ∈ {R, C, H}.
To prove exact Kn rigidity over H, suppose A = A(Kn, ω) ∈ Hn×n satisfies s−(A) = n − 1
(n ≥ 2). Then s+(A) = n(n − 1) − (n − 1) = (n − 1)2 (Lean Theorem 4). Because TrR(A) = 0
and A ̸= 0, the number n− of negative eigenvalues satisfies n− ≤ n − 1. By Cauchy–Schwarz,
∑
λi>0
λi =
∑
λi<0
|λi| ≤
√
n−s−(A) ≤ √ (n − 1)(n − 1) = n − 1.
On the other hand, (n − 1)2 = s+(A) = ∑ λi>0 λ2 i ≤ (∑ λi>0 λi )2 ≤ (n − 1)2. Equality must hold
throughout, which forces a single positive eigenvalue λ1(A) = n − 1 (and λ2 = · · · = λn = −1).
Let x ∈ Hn be a unit right-eigenvector for λ1(A) = n − 1. Then
n − 1 = x∗Ax = ∑
u̸=v
Re
(
xuω(u, v)xv
)
≤
∑
u̸=v
|xu| |xv| =
( n∑
u=1
|xu|
)2
− 1 ≤ n − 1.
7

--- PAGE ---

Figure 2: (a) Exact sign-alternating odd-cycle imbalance s+(Cn) − s−(Cn) =
(−1)(n−3)/2(2 sec(π/n) − 2) over R versus exact zero imbalance ∆s = 0 over C (Theorem 1.3(a)).
(b) Universal discrete real frustration gap 4(n−2) n+2 → 4 on K± n alongside the exact K(1−) n excess
7 − 24/n + O(n−2) and complex continuous collapse to 0 (Theorem 1.3(b)).
Equality forces |xu| = 1/√n for every u ∈ V and xuω(u, v)xv = 1/n for every u ̸= v. Setting
gu := √n xu ∈ S(H) gives ω(u, v) = gug−1 v for all u ̸= v, so ω is gauge-equivalent to +1 over H.
The converse is immediate since gauge equivalence preserves spectrum, and replacing A by −A
yields the s+(Kn, ω) = n − 1 characterization.
Part (c) (Weighted K3 counterexample). Let A be the unsigned adjacency matrix of
K3 with edge weights w12 = w23 = 10 and w13 = 1. Its maximum spanning tree has weight-
squared sum 102 + 102 = 200, and ∥A∥2 F = 2(100 + 100 + 1) = 402. Direct expansion gives
det(λI3 − A) = λ3 − 201λ − 200 = (λ + 1)(λ2 − λ − 200) (Lean Theorem 5 and Suite 2), with
eigenvalues 1+
√
801
2 > 0, −1 < 0, and 1−
√
801
2 < 0. Hence
s−(A) = 1 +
( √
801 − 1
2
)2
= 403 −
√
801
2 < 200
since
√
801 > 3 (801 > 9; Lean Theorem 5), whereas s+(A) = 401+
√
801
2 ≈ 214.651 < 268 =
402(1 − 1 3 ) in agreement with (4).
4 Proof of Theorem 1.3: Odd-Cycle Law and Discrete Real Frus-
tration Gap
Figures 2 and 3 illustrate the exact odd-cycle imbalance law, the unconditional discrete real
stability gap on K± n , the exhaustive K± 6 switching-class distribution, and continuous complex
phase collapse.
Proof of Theorem 1.3. Part (a) (Universal complex zero-imbalance and exact odd-
cycle law). For any simple graph G = (V, E), choose an arbitrary orientation of E and
define S ∈ {0, ±1}n×n by Suv = +1 if u → v, Suv = −1 if v → u, and 0 otherwise. Then
A := iS ∈ Cn×n is a unit-modulus complex Hermitian adjacency matrix of G. Since S is real
skew-symmetric, A = −A, so λ is an eigenvalue of A with eigenvector v if and only if −λ is
an eigenvalue of A with eigenvector ¯v. Thus the spectrum of A is symmetric about 0, giving
s+(G, iS) = s−(G, iS) = e(G) and ∆s(G, iS) = 0.
8

--- PAGE ---

Now consider an odd cycle Cn with n = 2m + 1 (m ≥ 1) over R. Every signing σ : E(Cn) →
{±1} is determined up to gauge switching by the product ∏ e∈E(Cn) σ(e) ∈ {±1}: if +1, A(Cn, σ)
is switching-equivalent to +A(Cn); if −1, A(Cn, σ) is switching-equivalent to −A(Cn) (since n
is odd, negating all edges flips the cycle product and negates the spectrum, swapping s+ and
s− while preserving ∆s). Thus ∆s(Cn, σ) = |s+(Cn) − s−(Cn)| for every real signing σ.
The eigenvalues of unsigned Cn are λj = 2 cos( 2πj n ) for j = 0, . . . , n − 1, which are strictly
positive precisely when |j mod n| ≤ L := ⌊n/4⌋ (with j taken in {−⌊n/2⌋, . . . , ⌊n/2⌋}; no
eigenvalue is 0 since n is odd). Using 4 cos2 θ = 2 + 2 cos(2θ) and ∑n−1 j=0 cos( 4πj n ) = 0, we
compute
s+(Cn) − s−(Cn) = ∑
|j|≤L
(
2 + 2 cos 4πj n ) − ∑ L<|j|≤m ( 2 + 2 cos 4πj n )
= 2(4L + 2 − n) + 4
L∑
j=−L
cos 4πj n .
By the Dirichlet kernel identity ∑L j=−L cos(jϕ) = sin((L+1/2)ϕ) sin(ϕ/2) at ϕ = 4π n ,
L∑
j=−L
cos 4πj n = sin
(
2π(2L+1)
n
)
sin
( 2π
n
) .
Two residue cases complete (7):
• If n = 4k + 3 (m = 2k + 1 odd, L = k), then 4L + 2 − n = −1 and 2π(2L+1) n = π − π n , so
sin(π − π n ) = + sin( π n ) and
s+(Cn) − s−(Cn) = −2 + 4 sin(π/n) 2 sin(π/n) cos(π/n) = 2 sec ( π n ) − 2 > 0.
• If n = 4k + 1 (m = 2k even, L = k), then 4L + 2 − n = +1 and 2π(2L+1) n = π + π n , so
sin(π + π n ) = − sin( π n ) and
s+(Cn) − s−(Cn) = 2 − 4 sin(π/n) 2 sin(π/n) cos(π/n) = − ( 2 sec ( π n ) − 2 ) < 0.
In both cases ∆s(Cn, σ) = 2 sec(π/n) − 2 > 0 for every m ≥ 1 and every real signing σ.
Part (b) (Unconditional discrete real frustration gap on K± n vs. complex collapse).
First compute the exact spectrum of A(K(1−) n ) = Jn −In −2(e1eT 2 +e2eT 1 ) (n ≥ 4). On {3, . . . , n},
the (n − 3)-dimensional subspace {v : v1 = v2 = 0, ∑n j=3 vj = 0} is an eigenspace for −1. The
vector e1 − e2 is an eigenvector for +1. On the remaining 2-dimensional invariant subspace
span{e1 + e2, e3 + · · · + en}, the action of A(K(1−) n ) has matrix ( −1 n−2 2 n−3 ) with characteristic
polynomial λ2 − (n − 4)λ − (3n − 7) = 0 and discriminant (n − 4)2 + 4(3n − 7) = (n + 6)(n − 2)
(Lean Theorem 6). Thus the two remaining eigenvalues are
Ln := (n − 4) +
√
(n + 6)(n − 2)
2 > 0, λ− := (n − 4) −
√
(n + 6)(n − 2)
2 < 0,
yielding (9) directly since s−(K(1−) n ) = (n − 3)(−1)2 + λ2 −. Clearing denominators by (n +
2)2, Lean Theorem 6 verifies ((n + 2)2 − 8)2 − (n + 2)2(n + 6)(n − 2) = 64 > 0, whence√
(n + 6)(n − 2) < n + 2 − 8 n+2 and therefore
Ln < Lhi := (n − 1) − 4 n + 2 (∀ n ≥ 4).
9

--- PAGE ---

Now let A = A(Kn, σ) ∈ {0, ±1}n×n (n ≥ 4) be any frustrated real signed complete graph.
Replacing A by −A if necessary (which preserves frustration and swaps s+ and s−), assume
s−(A) ≤ s+(A). Let x ∈ Rn be a unit eigenvector for λ1(A). Conjugating A by the diagonal
sign matrix D with Duu = +1 if xu ≥ 0 and −1 if xu < 0 (which preserves both spectrum and
frustration), we may assume xu ≥ 0 for all u ∈ V . Since (Kn, σ) is frustrated, the switched
matrix A is not equal to Jn − In, so it contains at least one negative edge ab. Therefore
A ≤ A(K(1−) n ) entrywise (relabeling a, b as 1, 2), and since x ≥ 0 entrywise,
λ1(A) = xT Ax ≤ xT A ( K(1−) n ) x ≤ λ1 ( K(1−) n ) = Ln < Lhi. (10)
Set s0 := (n − 1) + 4(n−2) n+2 = (n+3)(n+2)−16 n+2 and Mhi := (n + 1) − 8 n+2 , so Mhi − Lhi = 2n n+2 .
Suppose for contradiction that s := s−(A) ≤ s0. Write R := ∑ i≥2, λi>0 λi ≥ 0 and M :=√
(n − 1)s. Because n− ≤ n − 1, Cauchy–Schwarz yields λ1(A) + R = ∑ λi>0 λi = ∑ λi<0 |λi| ≤
M , while Lean Theorem 7 proves M 2 hi − (n − 1)s0 = 4(n−2)2 (n+2)2 > 0, hence M ≤ √ (n − 1)s0 < Mhi.
We split into two exhaustive cases:
• Case 1 (λ1(A) ≥ M/2). Since ∑ i≥2,λi>0 λ2 i ≤ R2, we have s+(A) ≤ λ1(A)2 +(M −λ1(A))2.
The quadratic f (t) = t2 + (M − t)2 is strictly increasing for t ≥ M/2; combined with
M/2 ≤ λ1(A) < Lhi, this yields s+(A) < L2 hi + (M − Lhi)2 if M ≥ Lhi (and s+(A) ≤
(λ1 + R)2 ≤ M 2 < L2 hi if M < Lhi). In either subcase, since M < Mhi and Lhi < Mhi,
n(n − 1) − s0 ≤ n(n − 1) − s = s+(A) < L2 hi + (Mhi − Lhi)2.
However, Lean Theorem 7 proves the exact identity
(
n(n − 1) − s0
)
−
(
L2 hi + (Mhi − Lhi)2) = 8(n − 2) (n + 2)2 > 0 (∀ n ≥ 4),
a contradiction.
• Case 2 (λ1(A) < M/2). Using ∑ i≥2,λi>0 λ2 i ≤ λ1(A)R, we obtain s+(A) ≤ λ1(A)(λ1(A) +
R) < 1 2 M 2 = n−1 2 s, so n(n − 1) = s+(A) + s < n+1 2 s, forcing s > 2n(n−1) n+1 . Yet Lean
Theorem 7 proves
2n(n − 1)
n + 1 − s0 = (n − 4)n2 + n + 10 (n + 1)(n + 2) > 0 (∀ n ≥ 4),
contradicting s ≤ s0.
Hence min{s+(Kn, σ), s−(Kn, σ)} > s0 = (n − 1) + 4(n−2) n+2 unconditionally for all n ≥ 4.
For n = 4, 5, 6, Suite 2 of verify_magnetic_square_energy.py exhaustively audits all
8, 64, and 1024 labeled switching classes of K± 4 , K ± 5 , K ± 6 , confirming that after excluding the
2 balanced/anti-balanced classes at n − 1, the exact minimum is attained exclusively by the
6, 20, 30 switching classes cospectral with ±K(1−) n (6, 21− √ 33 2 ≈ 7.628, and 16 − 4 √ 3 ≈ 9.072).
Finally, over C, let Aθ be obtained from A(Kn) = Jn − In by replacing the (1, 2) entry with
eiθ and (2, 1) with e−iθ (θ ∈ (0, 2π)). Then Aθ has nontrivial holonomy eiθ ̸= 1 on triangle
(1, 2, 3) (so it is frustrated), and Aθ = A−θ has the same spectrum as Aθ, so s−(Aθ) is an even
function of θ. Since λ1(A0) = n − 1 > 0 is isolated from λ2(A0) = · · · = λn(A0) = −1 < 0, the
negative spectral projector and hence s−(Aθ) = Tr(A2 θ) − λ1(Aθ)2 are real-analytic in θ near 0;
evenness forces the O(θ) derivative to vanish identically, giving s−(Aθ) = n − 1 + O(θ2) → n − 1
as θ → 0 (Figure 3(b)).
10

--- PAGE ---

Figure 3: (a) Exhaustive zero-float Sturm distribution of min(s+, s−) across all 1024 labeled
switching classes of K± 6 , showing the 2 balanced/anti-balanced classes at 5, the proved forbidden
gap up to 7, and the 30 unique frustrated minimizers K(1−) 6 at 16−4 √ 3 ≈ 9.072. (b) Continuous
collapse of KC n (eiθ) to n − 1 as θ → 0 versus the discrete real jump at θ = π.
5 Formalization in Lean 4.36.0 and Zero-Float Certification
Every core algebraic identity and finite certificate is independently verified by two archived
artifacts:
1. Constructive Lean 4.36.0 core (src/lean/MagneticSquareEnergyCore.lean,
343 lines). Compiled with lean -DwarningAsError=true with zero Mathlib de-
pendencies, all 8 public theorems (thm1_quaternionic_cyclic_real_part through
thm8_odd_cycle_and_finite_separation_certificates) pass an exhaustive #print
axioms audit showing only [propext, Quot.sound] (zero axioms for thm2 and thm8),
zero Classical.choice, zero sorryAx, and zero Lean.ofReduceBool. In accordance
with strict scope transparency, the Lean module formalizes the exact integer and polyno-
mial algebraic cores (quaternionic cyclic real-part and Gram identities over Z[i, j, k], raw
Hadamard counterexample, Ando–Lin algebraic equivalence, Kn rigidity shell, weighted
K3 factorization, K(1−) n discriminant and ceiling Lhi, and all three exact polynomial
gap identities for n ≥ 4), while spectral diagonalization, Schrijver’s SDP duality, the
2026 DNN cone inequalities cited from [5–7], and Dirichlet-kernel analysis are proved
analytically in Sections 2–4.
2. AST-audited zero-float Python suite (src/python/verify_magnetic_square_
energy.py). Enforcing AST_FLOATS=0 and AST_DIVS=0, Suite 1 verifies the 2 × 2 raw
quaternionic Hadamard counterexample and checks via exact rational Bareiss determi-
nants (Sylvester’s criterion) the leading principal minors and B+ + B− − 2C = A(G)
identities for both KH 5 and a non-commuting {1, i, j, k}-weighted KH 4 (A2 = 3I4). Suite 2
certifies the weighted (10, 10, 1) triangle K3, purely imaginary A = iS spectral symmetry
on C3, C5, C7, K4, K5, exact K(1−) n characteristic polynomials for n = 4, . . . , 12, and ex-
haustive Faddeev–LeVerrier plus rational Sturm isolation across all 729 signed graphs on
n = 4 and all switching classes of K± 4 (8), K± 5 (64), and K± 6 (1024). Results are archived
in data/magnetic_square_energy_verification.json (--no-write supported).
11

--- PAGE ---

6 Discussion and Open Problems
Our Quaternionic Modulus-Squared DNN Lifting Theorem (Theorem 1.1) shows that the real
doubly nonnegative cone DNNn is the exact common shadow of Hermitian spectral decompo-
sitions across all three associative normed division algebras R, C, H, seamlessly lifting the 2026
square-energy and positive-Turán breakthroughs [5–7] as well as extending the vector-chromatic
square-energy bounds [1–3, 10] to arbitrary positive edge weights and non-commutative quater-
nionic phases over Schrijver’s χv(G) = ϑ′(G). Simultaneously, Theorem 1.3 reveals that real
discreteness induces sharp frustration phenomena—exact odd-cycle imbalance 2 sec( π 2m+1 ) − 2
and an unconditional +4 − O(1/n) discrete stability gap on frustrated K± n —that vanish identi-
cally once continuous complex or quaternionic phases are permitted.
Open problems.
1. Sharp asymptotic real frustration gap on K± n . Theorem 1.3(b) proves that every frustrated
real signed K± n (n ≥ 4) satisfies min{s+, s−} − (n − 1) > 4(n−2) n+2 → 4, while K(1−) n achieves
7 − 24 n + O(n−2) and is uniquely optimal for n = 4, 5, 6. Is K(1−) n the unique frustrated
minimizer of min{s+, s−} on K± n for all n ≥ 4?
2. Exact weighted square-energy floor. Theorem 1.2(c) shows that min{s+(A), s−(A)} ≥
maxT
∑
e∈T w2 e fails on the (10, 10, 1) triangle. Does min{s+(A), s−(A)} ≥ minT ∑ e∈T w2 e
(the minimum spanning tree weight-squared sum) hold for every connected weighted Her-
mitian graph over R, C, H?
3. Quaternionic vs. complex separation for higher Schatten-p energies. For p = 2, the uni-
versal ceilings and frustrated infima coincide over C and H. For which p ̸= 2 and fixed
graphs G do the positive/negative p-energies s± p (G, ω) strictly separate C < H?
Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for algebraic
exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python verifica-
tion. All theorem statements, proofs, Lean kernels, and verification scripts were independently
checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/
lean/MagneticSquareEnergyCore.lean), zero-float verification script (src/python/verify_
magnetic_square_energy.py), figure generator (src/python/generate_figures.py), and
verification output (data/magnetic_square_energy_verification.json) are archived in the
AIRR repository under CC-BY-4.0 (manuscript), CC0-1.0 (data), and MIT (code).
References
[1] Tsuyoshi Ando and Minghua Lin. Proof of a conjectured lower bound on the chromatic
number of a graph. Linear Algebra and its Applications, 485:480–484, 2015.
[2] Gabriel Coutinho and Thomás Jung Spier. Sums of squares of eigenvalues and the vector
chromatic number. arXiv preprint arXiv:2308.04475, 2023.
[3] Gabriel Coutinho, Thomás Jung Spier, and Shengtong Zhang. Conic programming to
understand sums of squares of eigenvalues of graphs. arXiv preprint arXiv:2411.08184,
2024.
12

--- PAGE ---

[4] Clive Elphick, Miriam Farber, Felix Goldberg, and Pawel Wocjan. Conjectured bounds
for the sum of squares of positive eigenvalues of a graph. Discrete Mathematics, 339(9):
2215–2223, 2016.
[5] Fu-Tao Hu and Xiao Han. From the square-energy conjecture to signed graphs: sharp
bounds for positive square energy. arXiv preprint arXiv:2608.18492, 2026.
[6] Yinchen Liu, Quanyu Tang, and Shengtong Zhang. The positive and negative square-energy
conjecture. arXiv preprint arXiv:2607.18031, 2026.
[7] Yinchen Liu, Quanyu Tang, and Shengtong Zhang. A positive square-energy strengthening
of Turán’s theorem. arXiv preprint arXiv:2607.18044, 2026.
[8] Alexander Schrijver. A comparison of the Delsarte and Lovász bounds. IEEE Transactions
on Information Theory, 25(4):425–429, 1979.
[9] Pawel Wocjan and Clive Elphick. New spectral bounds on the chromatic number encom-
passing all eigenvalues of the adjacency matrix. Electronic Journal of Combinatorics, 20
(3):P39, 2013.
[10] Pawel Wocjan, Clive Elphick, and David Anekstein. More tales of Hoffman: bounds for
the vector chromatic number of a graph. arXiv preprint arXiv:1812.02613, 2018.
[11] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
[12] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applica-
tions, 251:21–57, 1997.
13
