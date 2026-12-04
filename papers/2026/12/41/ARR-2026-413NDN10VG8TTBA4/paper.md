# Integral Smith Normal Forms of Simple Signed Graphs: Signed Incidence Parity, Signature-Invariant F_2-Coranks, Unicyclic Dichotomies, and Mixed-Parity Frustrated Cactus Flowers

- **AIRR ID:** `ARR-2026-413NDN10VG8TTBA4` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish an exact integral Smith normal form (SNF) theory over Z for finite simple signed graphs (G, sigma) (sigma : E(G) -> {+1, -1}) through their signed vertex-edge incidence matrices B^sigma(G) and signed Laplacians L(G, sigma) = B^sigma(G) B^sigma(G)^T, unifying ordinary Laplacians (sigma == +1) and signless Laplacians (sigma == -1) while resolving mixed odd/even frustrated cactus families. First, for any simple signed graph with c_b balanced components and c_u unbalanced components, switching-tree classification proves SNF(B^sigma(G)) = (1^{n - c_b - c_u}, 2^{c_u}, 0^{min(n,m) - (n - c_b)}) and Cauchy-Binet 4^{c_u} | prod_{s_i > 0} s_i(L(G, sigma)), while L(G, sigma) == L(G) (mod 2) proves signature-invariant F_2-corank rigidity: the count of even (or zero) invariant factors of L(G, sigma) equals n - rank_{F_2}(L(G)) identically for all sigma. Second, signed pendant congruence P L(G + uv, sigma) P^T = L(G, sigma) (+) I_1 (det P = 1) gives arbitrary rooted-forest invariance and the complete 4-regime unicyclic classification: (1^{n-2}, k, 0) for balanced cycles, (1^{n-1}, 4) for frustrated odd cycles, and (1^{n-2}, 2, 2) for frustrated even cycles. Third, for any mixed-sign arbitrary-parity cactus flower coalescing a signed rooted forest onto hub 0, explicit unimodular matrices U, V yield literal collapse U L(W * F, sigma) V = I_{n-b-1} (+) diag({l_i^+}) (+) M_arrow({l_j^-}), paired with universal 3-way parity laws for bicyclic bridges across path length d >= 0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Simple Signed
Graphs: Signed Incidence Parity, Signature-Invariant
F2-Coranks, Unicyclic Dichotomies, and Mixed-Parity
Frustrated Cactus Flowers
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish an exact integral Smith normal form (SNF) theory over Z for finite simple
signed graphs (G, σ) (σ : E(G) → {+1, −1}) through their signed vertex-edge incidence matri-
ces Bσ (G) and signed Laplacians L(G, σ) = Bσ (G)Bσ (G)T , unifying ordinary Laplacians (σ ≡
+1) and signless Laplacians (σ ≡ −1) while resolving mixed odd/even frustrated cactus fami-
lies. First, for any simple signed graph with cb balanced components and cu unbalanced com-
ponents, switching-tree classification proves SNF(Bσ (G)) = (1n−cb −cu , 2cu , 0min(n,m)−(n−cb ))
and Cauchy–Binet 4cu | ∏ si >0 si(L(G, σ)), while L(G, σ) ≡ L(G) (mod 2) proves signature- invariant F2-corank rigidity: the count of even (or zero) invariant factors of L(G, σ) equals
n − rankF2 (L(G)) identically for all σ (Theorem 2.1). Second, signed pendant congruence
P L(G + uv, σ)P T = L(G, σ) ⊕ I1 (det P = 1) gives arbitrary rooted-forest invariance and
the complete 4-regime unicyclic classification: (1n−2, k, 0) for balanced cycles, (1n−1, 4) for
frustrated odd cycles, and (1n−2, 2, 2) for frustrated even cycles (Theorem 3.1). Third, for any
mixed-sign arbitrary-parity cactus flower W (C ε1 ℓ1 , . . . , C εb ℓb )∗F (coalescing a signed rooted forest F onto hub 0 and allowing even and odd petals simultaneously), explicit unimodular matrices
U, V ∈ GLn(Z) yield literal collapse U L(W ∗ F, σ)V = In−b−1 ⊕ diag({ℓ+ i }) ⊕ Marrow({ℓ− j }),
paired with universal 3-way parity laws for frustrated-frustrated and balanced-frustrated bi-
cyclic bridges C ε1 a –Pd–C ε2 b ∗ F across bridge path length d ≥ 0 edges (Theorem 4.1). Certified
via pure-integer SNF checks in Python (ast_floats=0, ast_divs=0) and 16 auxiliary scalar
lemmas in Lean 4.36.0 (-DwarningAsError=true).
1 Introduction
Signed graphs (G, σ) with edge signs σ : E(G) → {+1, −1}, developed by Zaslavsky [5], interpolate
between classical combinatorial Laplacians L(G) (σ ≡ +1) [4, 1] and signless Laplacians Q(G) (σ ≡
−1) [2]. Switching equivalence (σU (uv) = χU (u)σ(uv)χU (v) for χU : V → {±1}) preserves cycle
sign products ∏ e∈C σ(e) and conjugates L(G, σ) over GLn(Z) via diagonal sign matrices DU =
diag(χU ). Whereas ordinary unoriented incidence SNF [3] relies strictly on graph bipartiteness (the
all-−1 parity equals cycle-length parity), general signed graphs allow even frustrated cycles (even
length, cycle sign −1) and odd balanced cycles (odd length, cycle sign +1), breaking the parity-
versus-bipartiteness correspondence of Q(G) while creating clean new 2-adic invariants governed
by F2 rank.
Honest Verification Scope. Analytical proofs of Theorems 2.1–4.1 cover arbitrary finite
simple signed graphs (G, σ) (n ≥ 1, m ≥ 0), all unicyclic cycles k ≥ 3, all mixed-sign
cactus flowers (ℓi ≥ 3), and all signed bicyclic bridges (a, b ≥ 3, d ≥ 0). The zero-float
1
AIRR.SCIENCE  ·  ARR-2026-413NDN10VG8TTBA4 v1  [math.CO]  4 Dec 2026

Python verifier verify_f130_signed_incidence_frustrated_snf.py (alongside plotting mod-
ule generate_figures.py) checks all theorem suites (ast_floats=0, ast_divs=0) and records
showcases in data/f130_exact_verification.json. Standalone Mathlib-free Lean 4.36.0 mod-
ule SignedFrustratedSNFCore.lean proves 16 scalar dimension, 4cu exponent, mod-2 parity,
flower border, and bridge determinant identities under -DwarningAsError=true with axioms
strictly in [propext, Quot.sound]; it does not formalize matrices or general Z-module SNFs.
2 Signed Incidence SNF, 4cu Law, and F2-Corank Rigidity
Given a fixed arbitrary reference orientation e = (u → v) for each edge of G, define the signed
incidence matrix Bσ(G) ∈ {−1, 0, +1}n×m by setting column e equal to eu − σ(e)ev. Then
(Bσ(G)Bσ(G)T )xy = deg(x)δxy − ∑ e=xy σ(e) = L(G, σ)xy, generalizing both ∂1(G) (σ ≡ +1)
and B(G) (σ ≡ −1). Recall that a connected component is balanced if every cycle has positive
sign product (equivalently, σ switches to all +1 on that component) and unbalanced otherwise [5].
Theorem 2.1 (Signed Incidence SNF, 4cu Divisibility, and F2-Corank Invariance). Let (G, σ) be
any finite simple signed graph on n ≥ 1 vertices and m ≥ 0 edges with cb balanced connected
components and cu unbalanced connected components. Then:
1. Signed incidence SNF: rank(Bσ(G)) = n − cb (m ≥ n − cb), and over Z,
SNF
(
Bσ(G) ) = ( 1n−cb−cu , 2cu , 0min(n,m)−(n−cb) ) . (1)
2. Signed Laplacian rank and 4cu law: rank(L(G, σ)) = n − cb and 4cu |∏
si(L(G,σ))>0 si(L(G, σ)).
3. Signature-invariant F2-corank rigidity: For every edge signature σ on G, the count of even
invariant factors of L(G, σ) (counting zero invariant factors) depends solely on the underlying
graph G: ⏐⏐{i ∈ {1, . . . , n} : 2 | si(L(G, σ))} ⏐⏐ = n − rankF2 (L(G)). (2)
Proof. (1) Decompose Bσ(G) = ⨁c j=1 Bσ(Hj ) over connected components Hj of order Nj . On
each component Hj , choose a spanning tree Tj and diagonal switching matrix Dj = diag(±1) so
that Dj Bσ(Hj ) has σ′ = +1 along every edge of Tj :
• If Hj is balanced, every chord edge e /∈ Tj necessarily also has switched sign +1 [5]. Scaling
edges by the diagonal switching column-sign matrix Λj = diag(χU (tail(e))) ∈ GLMj (Z)
yields Dj Bσ(Hj )Λj = ∂1(Hj ), which contains an (Nj − 1) × (Nj − 1) tree minor ±1 and
satisfies 1T Nj ∂1(Hj ) = 0T [3], contributing Nj − 1 ones and rank Nj − 1.
• If Hj is unbalanced, there exists at least one chord edge e0 = uv with switched sign −1 [5].
After the same tree-edge sign orientation Λj , the tree columns of Dj Bσ(Hj )Λj yield ∂1(Tj )
(spanning ker(1T Nj ) ∩ ZNj ) while column e0 equals ±(eu + ev) with 1T Nj (eu + ev) = 2. Thus
| det(Dj Bσ(Tj + e0))| = 2 and 1T Nj (Dj Bσ(Hj )Λj ) ∈ 2ZMj , giving nonzero invariant factors
(1Nj −1, 2) and rank Nj .
Because every nonzero factor across components belongs to {1, 2} (a valid chain 1 | 2), direct-sum
SNF concatenates nonzero invariant factors across the cb balanced and cu unbalanced components,
leaving n − cb − cu ones, cu twos, rank n − cb, and min(n, m) − (n − cb) zeros, proving (1).
(2) Since L(G, σ) = Bσ(G)Bσ(G)T = ⨁c j=1 L(Hj , σ) decomposes orthogonally over compo-
nents, rank(L(G, σ)) = rank(Bσ(G)) = n−cb, and the top determinantal divisor dn−cb (L(G, σ)) =∏
si>0 si(L(G, σ)) factors multiplicatively across the c nonzero component blocks. For each un-
balanced component Hj , L(Hj , σ) = Bσ(Hj )Bσ(Hj )T is nonsingular with Cauchy–Binet sum
2

C3 C4 C5 C6 C7 C8
0
1
2
3
4
5
6
7
8Largest Finite Invariant Factor
3
4 4
2,2
5
4
6
2,2
7
4
8
2,2
(a) Universal 4-Regime Signed Unicyclic Law (k = 3. . 8)
Balanced (ε = +1): (1n − 2, k, 0)
Frustrated (ε = −1): 4 (odd) / 2, 2 (even)
K1 + K4 C4 + C5 K3, 3 K5 Petersen
0
1
2
3
4
5
6Count (Including Zero Factors)
4
3
1 1
5
(b) F2-Corank Signature Invariance (n − rankF2L)
n − rankF2(L(G)) (base graph)
Even-factor count in SNF(L(G, σ))
Figure 1: (a) Complete 4-regime signed unicyclic dichotomy over balanced vs. frustrated
odd/even cycles (Theorem 3.1). (b) Verified signature-invariance of even-factor counts match-
ing n − rankF2 (L(G)) across random signatures on 5 graph families (Theorem 2.1).
det L(Hj , σ) = ∑ |S|=Nj (det Bσ(Hj )S )2; since 2 | det Bσ(Hj )S by part (1), 4 | det L(Hj , σ). Multi-
plying over all cu unbalanced components gives 4cu | ∏ si>0 si(L(G, σ)).
(3) Over F2, −1 ≡ +1 (mod 2), so L(G, σ) ≡ L(G) (mod 2) entrywise regardless of σ. Writing
U L(G, σ)V = diag(s1, . . . , sn) with U, V ∈ GLn(Z) and reducing modulo 2 preserves rank over
F2 (since U , V ∈ GLn(F2)). Hence rankF2 (L(G)) = |{i : si ≡ 1 (mod 2)}|, so |{i : 2 | si}| =
n − rankF2 (L(G)).
3 Signed Pendant Congruence and Complete Unicyclic Di-
chotomy
Theorem 3.1 (Signed Forest Invariance and 4-Regime Unicyclic Law). 1. Signed pendant in-
variance: For any signed graph (G, σ) (n ≥ 1) and pendant edge e = uv of sign
σ(e) ∈ {+1, −1}, letting P ∈ GLn+1(Z) (det P = 1) be the elementary matrix adding
σ(e) · rowv to rowu,
P L(G + uv, σ) P T = L(G, σ) ⊕ I1. (3)
Thus attaching any signed rooted forest F with t ≥ 0 added vertices yields L(G ∗ F, σ) ∼=Z
L(G, σ) ⊕ It.
2. Complete 4-regime unicyclic SNF: Every connected signed unicyclic graph (G, σ) on n ≥ 3
vertices with unique cycle Ck of sign product ε = ∏ e∈Ck σ(e) ∈ {+1, −1} satisfies
SNF
(
L(G, σ)
)
=



(1n−2, k, 0) if ε = +1 (balanced, any k ≥ 3),
(1n−1, 4) if ε = −1 and k is odd,
(1n−2, 2, 2) if ε = −1 and k is even.
(4)
Proof. (1) Block-partitioning L(G + uv, σ) =
(L(G, σ) + eueT u −σ(e)eu
−σ(e)eT u 1
)
, adding σ(e)rowv to
rowu and σ(e)colv to colu replaces the top-left corner by L(G, σ) + (1 − σ(e)2)eueT u = L(G, σ) and
zeroes (u, v) and (v, u), leaving 1 in (v, v). Inducting leaf-by-leaf handles arbitrary attached signed
forests F .
(2) By part (1), peeling all n−k non-cycle vertices yields L(G, σ) ∼=Z L(Ck, σ)⊕In−k. If ε = +1,
switching makes all cycle edges +1, giving L(Ck) with SNF (1k−2, k, 0). If ε = −1, switching
3

concentrates sign −1 on one edge e0 = (vk−1, 0) and +1 on the remaining k − 1 edges. Deleting
hub 0 leaves 2Ik−1 − A(Pk−1) of determinant k, while the full square signed incidence matrix
Bσ(Ck) ∈ Zk×k has | det Bσ(Ck)| = 2 by Theorem 2.1(1), giving det L(Ck, σ) = (det Bσ(Ck))2 = 4
directly. Because rankF2 (L(Ck)) = k − 1 when k is odd versus k − 2 when k is even (since 1k and
alternating (+1, 0, +1, 0, . . . ) span the F2 kernel of even cycles), Theorem 2.1(3) shows L(Ck, σ)
has 1 even factor (forcing (1k−1, 4)) for odd k, and 2 even factors (forcing (1k−2, 2, 2) since their
product is 4) for even k.
4 Mixed-Sign Arbitrary-Parity Cactus Flowers and Bicyclic
Bridges
Let W (Cε1 ℓ1 , . . . , C εb ℓb ) denote the signed cactus flower consisting of b ≥ 1 cycles of arbitrary lengths ℓi ≥ 3 (even or odd) and cycle signs εi ∈ {+1, −1} sharing a single hub vertex 0, and write G ∗ F
for coalescing a signed rooted forest F with t ≥ 0 added vertices onto vertices of G. For a, b ≥ 3
and d ≥ 0, write Cε1 a –Pd–Cε2 b for two cycles with hubs u0 ∈ Ca and ud ∈ Cb joined by a path
Pd of d edges (d + 1 vertices, with u0 = ud when d = 0). Partition petals of W into balanced
B+ = {i : εi = +1} (b+ = |B+|) and frustrated B− = {j : εj = −1} (b− = |B−|).
Theorem 4.1 (Mixed-Sign Flower Arrow Collapse and Bicyclic Bridge Laws). 1. Literal
mixed-sign flower collapse: For every mixed-sign arbitrary-parity flower W ∗ F (b = b+ + b−,
total order n = |V (W )| + t with t ≥ 0 forest vertices), explicit unimodular matrices
U, V ∈ GLn(Z) (| det U | = | det V | = 1) satisfy
U L(W ∗ F, σ) V = In−b−1 ⊕ diag({ℓ+ i }i∈B+ ) ⊕ Marrow({ℓ− j }j∈B− ), (5)
where Marrow(ℓ− 1 , . . . , ℓ− b− ) is the (b− + 1) × (b− + 1) matrix with (1, 1) entry 0, row/col 1
entries 2, and diagonal (−ℓ− 1 , . . . , −ℓ− b− ) (and equals 01 if B− = ∅). Consequently, when
b− ≥ 1,
| det L(W ∗ F, σ)| = 4
( ∏
i∈B+
ℓi
) ∑
j∈B−
∏
r∈B−\{j}
ℓr.
2. Both-frustrated bicyclic bridges (C− a –Pd–C− b ∗ F , d ≥ 0): Putting s := a + b + 4d, we have
det L = 4s for all a, b ≥ 3 and
SNF
(
L(C− a –Pd–C− b ∗ F ) ) =



(1n−1, 4s) if a, b are both odd,
(1n−2, 2, 2s) if a + b is odd,
(1n−3, 2, 2, s) if a, b are both even.
(6)
3. Balanced-frustrated bicyclic bridges (C+ a –Pd–C− b ∗ F , d ≥ 0): Independent of bridge length
d ≥ 0, the matrix is integrally equivalent to In−3 ⊕ (a) ⊕ Marrow(b) where Marrow(b) =
( 0 2
2 −b
)
is the single-frustrated-petal block from part (1), giving det L = 4a and
SNF
(
L(C+ a –Pd–C− b ∗ F ) ) =



(1n−1, 4a) if b is odd and gcd(a, 4) = 1,
(1n−2, gcd(a, 4), lcm(a, 4)) if b is odd and gcd(a, 4) > 1,
(1n−2, 2, 2a) if b is even and 2 ∤ a,
(1n−3, 2, 2, a) if b is even and 2 | a.
(7)
Proof. (1) Peel the t forest vertices using Theorem 3.1(1), isolating It on F and leaving L(W, σ).
Switch vertex signs on each petal i so that edges (0, vi,1), (vi,1, vi,2), . . . , (vi,mi−1, vi,mi ) (mi =
ℓi − 1 ≥ 2) all carry sign +1 and only the closing edge (vi,mi , 0) carries sign εi. Then the non-hub
petal subblock is 2Imi − A(Pmi ), coupled to hub 0 via −e1 − εiemi . On each petal i, perform
4

interleaved steps r = 1, . . . , mi − 1: directly before step r, row vi,r holds (−r, r + 1) at cols (0, vi,1),
0 in cols vi,2..r, and −1 at col vi,r+1; meanwhile for r < mi − 1, row vi,r+1 holds (r − 1, −r)
at (0, vi,1) (starting at (0, −1) for r = 1) and +2 at col vi,r+1, while hub 0 and remaining rows
vi,k (k ≥ r + 2) vanish at col vi,r+1 except row vi,mi when r = mi − 2. Adding (−r)colvi,r+1
to col0 and (r + 1)colvi,r+1 to colvi,1 turns row vi,r into −eT vi,r+1 , updating row vi,r+1 in (0, vi,1)
to
(
(r − 1) − 2r, −r + 2(r + 1)
)
=
(
− (r + 1), r + 2
)
. Next, adding appropriate multiples of
row vi,r clears col vi,r+1 from hub 0 and later rows, and negating row vi,r turns −eT vi,r+1 into
+eT vi,r+1 , cleanly isolating Imi−1 regardless of parity! At completion of step r = mi − 1, entry
(vi,mi , vi,1) equals +ℓi, while each petal initially contributes +2 to (0, 0). For balanced petals
(εi = +1, pre-step (0, vi,mi ) = −1), step r = mi − 1 shifts (0, 0) by +(ℓi − 2) (to contribution
ℓi) and sets border entries (0, vi,1) and (vi,mi , 0) to −ℓi; adding rowvi,mi to row0 and colvi,1 to
col0 decouples (ℓi) and zeroes (0, 0) via ℓi − ℓi = 0. For frustrated petals (εj = −1, pre-step
(0, vj,mj ) = +1), step r = mj − 1 subtracts (ℓj − 2) from (0, 0) giving contribution 4 − ℓj and
borders (0, vj,1) = +(ℓj − 2) and (vj,mj , 0) = −(ℓj − 2). Negating row vj,mj sets (vj,mj , vj,1) = −ℓj
and (vj,mj , 0) = +(ℓj − 2); adding rowvj,mj to row0 and colvj,1 to col0 turns both borders (0, vj,1)
and (vj,mj , 0) to −2, and finally simultaneously negating row vj,mj and col vj,1 flips both off-
diagonal borders to +2 while contributing 4 − ℓj + 2(ℓj − 2) − ℓj = 0 to (0, 0). Reordering indices
gives (5) literally, and expanding det Marrow along row 1 yields | det L|.
(2)–(3) Peel forest vertices by Theorem 3.1(1), leaving n0 = a+b+d−1 cycle-and-bridge vertices
(d = 0 shares one hub u0 = ud). Switching concentrates ε1, ε2 on single cycle chords of Ca, Cb with
+1 along all d bridge edges. By Cauchy–Binet on L = Bσ(Bσ)T (n0 vertices, n0 +1 edges), deleting
an edge of Ca (a ways) or Cb (b ways) leaves a connected signed unicyclic spanning subgraph, while
deleting a bridge edge (d ways) splits G into two signed unicyclic components; every remaining
tree/disconnected-tree deletion leaves at least one balanced or acyclic rank-deficient component
(det = 0): - When ε1 = ε2 = −1: every single-cycle or split two-cycle subgraph has unbalanced
components, so | det Bσ S |2 = 4 (a + b ways) or 16 (d ways), giving det L = 4a + 4b + 16d = 4s.
Over F2, a vector x ∈ Fn0 2 lies in kerF2 (L) iff x sums to 0 (mod 2) over neighbors at every vertex:
along an even cycle Ca, alternating indicator (1, 0, 1, 0, . . . ) supported only on Ca contributes two
neighbors (0 + 0 or 1 + 1 ≡ 0 (mod 2)) at u0 (which has degree 2 inside Ca plus bridge degree 1
outside Ca, unaffected since the bridge carries 0!), so even cycles Ca, Cb span linearly independent
F2-kernel vectors alongside 1n0 , giving dim kerF2 (L) = 1 (a, b odd), 2 (a + b odd), and 3 (a, b even).
For the invariant-factor divisibility, applying the petal elimination of part (1) at u0 ∈ C− a and
ud ∈ C− b isolates Ia+b−4 and leaves a (d + 3) × (d + 3) core indexed by [wa, u0, . . . , ud, wb] whose
bridge block on {u0, . . . , ud} is L(Pd) coupled to wa, wb solely via +2 at (wa, u0), (u0, wa) and
(wb, ud), (ud, wb) with diagonals −a, −b. Deleting row wa and column wb exposes a (d + 2) × (d + 2)
submatrix whose Laplacian rows u0, . . . , ud sum to +2eT wa , leaving a 1 × (d + 1) path cofactor
of determinant ±1 times 2 · 2 = ±4, so dn0−1 | 4 for all a, b ≥ 3 and d ≥ 0. Because 4s has
F2-corank 1 (a, b odd) =⇒ (1n−1, 4s), F2-corank 2 (a + b odd, where s = a + b + 4d is odd so
4 ∤ s and dn0−1 | 4 forces sn0−1 = 2) =⇒ (1n−2, 2, 2s), and F2-corank 3 with dn0−1 | 4 and
dn0−2 even (a, b even) forces sn0−2 = 2, sn0−1 = 2 =⇒ (1n−3, 2, 2, s), establishing (6). - When
ε1 = +1, ε2 = −1: deleting a bridge edge leaves one balanced unicyclic component (det = 0), and
deleting an edge of C− b leaves balanced C+ a (det = 0), so only the a deletions inside C+ a survive
(det L = 4a). Moreover, switching all edges of C+ a and Pd to +1 leaves L(C+ a ) coupled only through
u0; applying the balanced-petal collapse of part (1) on C+ a turns the C+ a subblock into Ia−2 ⊕ (a)
decoupled from u0 (leaving u0 with zero entry on the cycle side, hence a pendant leaf of Pd!), after
which peeling Pd down to C− b yields In−3 ⊕ (a) ⊕ Marrow(b). Because SNF(Marrow(b)) equals (1, 4)
for odd b and (2, 2) for even b, merging with (a) via (a) ⊕ (x) ∼Z (gcd(a, x), lcm(a, x)) yields (7)
across all four cases.
5

In − b − 1
Leaves + Non-Hub
Cycle Pivots
diag(ℓ + i )
Balanced εi = +1
Decoupled Petals
Marrow(ℓ − j )
Frustrated εj = −1
(Even OR Odd!)
Marrow(ℓ − 1 , … , ℓ − b − ) = Arrow(0; 2, − ℓ − 1 , … , − ℓ − b − ),
|det L(W ∗ F, σ)| = 4(∏ℓ + i )
b −
∑
j = 1
∏
r ≠ j
ℓ − r
(a) Mixed-Sign Arbitrary-Parity Flower Collapse UL(W ∗ F, σ)V
C − 4 , C − 4 C − 4 , C − 6 C − 3 , C − 4 , C − 5 C + 5 , C − 4 , C − 6 C − 4 , C − 6 , C − 8
0
50
100
150
200
250
300
350
400Exact det L(W, σ)
32 40
188 200
416
(b) Exact Determinant Comparison Across Mixed-Sign Flowers
Figure 2: (a) Exact unimodular decomposition of arbitrary mixed-sign even/odd cactus flowers
into In−b−1, decoupled balanced diagonals ℓ+ i , and frustrated arrow core Marrow(ℓ− j ) (Theorem 4.1).
(b) Verified determinant scaling across 5 mixed-parity flowers.
d = 0 d = 1 d = 2
10
20
30
40
50
60Largest Invariant Factor
(a) Frustrated Bridge Linear Growth det = 4(a + b + 4d)
Odd-Odd (3− , 5− ) top factor 4(a + b + 4d)
Odd-Even (3− , 4− ) top factor 2(a + b + 4d)
Even-Even (4− , 6− ) top factor (a + b + 4d)
Bal.-Frust. (4+ , 6− ) top = a = 4 (flat!)
Odd-Odd
(cyclic)
Odd-Even
(2, 2s)
Even-Even
(2, 2, s)
0
10
20
30
40
50
60Invariant Factor / Quotient
64
1
30
2
18
4
(b) Bicyclic 3-Way Torsion Parity Partition
Largest factor dn at d = 2
2-torsion factor product det/dn
Figure 3: Theorem 4.1(2)–(3): (a) linear bridge-length scaling 4(a + b + 4d) for both-frustrated
bridges versus flat bridge-invariance when one cycle is balanced; (b) 3-way F2-parity split at d = 2.
5 Exact Computational Certificates and Showcase Table
Table 1 compiles verified exact SNFs computed by verify_f130_signed_incidence_frustrated_snf.py
(pure-integer assertions passed across Suites 1–5; ast_floats=0, ast_divs=0, with
signed K3,3 and Petersen instances matching trial 0 of PRNG seed 2026130 in
f130_exact_verification.json). Module SignedFrustratedSNFCore.lean proves all 16
auxiliary scalar identities under -DwarningAsError=true with zero non-core axioms.
References
[1] Roland Bacher, Pierre de la Harpe, and Tatiana Nagnibeda. The lattice of integral flows and
the lattice of integral cuts on a finite graph. Bulletin de la Société Mathématique de France,
125(2):167–198, 1997.
[2] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite
graphs. Linear Algebra and its Applications, 423(1):155–171, 2007.
6

Table 1: Selected exact SNFs from f130_exact_verification.json matching Theorems 2.1–4.1.
Signed Graph Instance Result Exact Verified SNF
Bσ (K3,3) (cb = 0, cu = 1, corankF2 = 1) Thm. 2.1 (15, 2)
L(K3,3, σ) (n = 6, 1 even factor) Thm. 2.1 (14, 3, 48)
L(Petersen, σ) (n = 10, 5 even factors) Thm. 2.1 (15, 22, 42, 80)
C − 4 ∗ F4 (frustrated even, n = 8) Thm. 3.1 (16, 2, 2)
C − 5 ∗ F4 (frustrated odd, n = 9) Thm. 3.1 (18, 4)
W (C − 4 , C − 6 , C − 8 ) (n = 16, all-even) Thm. 4.1 (112, 23, 52)
W (C − 3 , C − 5 , C − 4 ) ∗ F2 (n = 12) Thm. 4.1 (110, 2, 94)
W (C + 5 , C − 4 , C − 6 ) ∗ F2 (n = 15, mixed) Thm. 4.1 (112, 2, 102)
C − 3 –P2–C − 4 ∗ F2 (n = 10) Thm. 4.1 (18, 2, 30)
C − 4 –P1–C − 6 ∗ F2 (n = 12) Thm. 4.1 (19, 22, 14)
C + 4 –P1–C − 3 ∗ F2 (n = 9, gcd(4, 4) = 4) Thm. 4.1 (17, 42)
C + 4 –P2–C − 6 ∗ F2 (n = 13) Thm. 4.1 (110, 22, 4)
[3] Jerrold W. Grossman, Devadatta M. Kulkarni, and Irwin E. Schochetman. On the minors of an
incidence matrix and its Smith normal form. Linear Algebra and its Applications, 218:213–224,
1995.
[4] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[5] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
7
