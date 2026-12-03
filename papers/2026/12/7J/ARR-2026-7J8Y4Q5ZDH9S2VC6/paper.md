# Universal Line-Graph Adjacency Smith Normal Forms: Odd-Prime Sylvester Duality with Q(G) - 2 I_N, Exact F2-Rank Parity Law, Triangular and Rook Graph Classifications, and Period-3 Cyclotomic Wheel Line-Graph Laws

- **AIRR ID:** `ARR-2026-7J8Y4Q5ZDH9S2VC6` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-03

## Abstract

For any finite connected simple graph G = (V, E) on N >= 2 vertices and M = |E| edges with unoriented vertex-edge incidence matrix B(G) in {0, 1}^{N x M}, the adjacency matrix of its line graph L(G) is given by A(L(G)) = B(G)^T B(G) - 2 I_M, dual to the shifted signless Laplacian Q(G) - 2 I_N = B(G) B(G)^T - 2 I_N. We establish a unified constructive integral-lattice and Smith normal form (SNF_Z) theory for A(L(G)) across arbitrary connected graphs and three classical line-graph families. First, we prove Odd-Prime Sylvester Duality: over Z[1/2], I_N (+) (-A(L(G))) ~_{Z[1/2]} I_M (+) (Q(G) - 2 I_N), yielding |det A(L(G))| = 2^{M - N} |det(Q(G) - 2 I_N)| for M >= N (and 2 |det A(L(T))| = |det(Q(T) - 2 I_N)| for trees M = N - 1). Complementing this at p = 2, we prove the Exact F2-Rank Parity Law: rank_{F_2}(A(L(G))) = 2 floor((N - 1)/2) for every connected simple graph G on N >= 2 vertices (N - 1 if N is odd, N - 2 if N is even), forcing 2^{M-N+1} | det A(L(G)) (odd N) and 2^{M-N+2} | det A(L(G)) (even N) whenever M >= N. Moreover, whenever M >= N and det(Q(G) - 2 I_N) != 0, the incidence map y -> B(G)^T y induces a canonical four-term exact sequence 0 -> Z/2Z -> Z^N/(Q(G) - 2 I_N)Z^N -> Z^M/A(L(G))Z^M -> (Z/2Z)^{M-N+1} -> 0. Second, combining this exact sequence with an explicit integral exponent polynomial identity, we give a unified, self-contained derivation of SNF_Z(A(T(n))) for all triangular graphs T(n) = L(K_n) (n >= 4)—recovering classical Brouwer-van Eijl, Brouwer-Haemers, and Johnson-scheme invariants. Third, the same exact-sequence method yields a unified reproof of the Ducey-Gerhard-Watson (2016) / Rushanan (1986) symmetric Rook classification for K_m [] K_m (m >= 3) and a new one-line classification SNF_Z(A(K_2 [] K_b)) = diag(1^b, b - 2, 0^{b-1}) for all ladder Rook graphs K_2 [] K_b = L(K_{2,b}) (b >= 2). Fourth, via an exact unimodular congruence, we prove a new complete period-6 cyclotomic classification of all wheel line graphs L(W_{n+1}) (n >= 3), exhibiting nullity-2 resonance whenever 3 | n (nullity 3 at W_4). Eighteen core lemmas are formally proved in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four theorems are verified across 82 finite benchmark instances by an AST-audited pure-Python zero-float suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Line-Graph Adjacency Smith Normal
Forms: Odd-Prime Sylvester Duality with Q(G) − 2IN ,
Exact F2-Rank Parity Law, Triangular and Rook
Graph Classifications, and Period-3 Cyclotomic
Wheel Line-Graph Laws
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 3, 2026
Abstract
For any finite connected simple graph G = (V, E) on N ≥ 2 vertices and M = |E|
edges with unoriented vertex–edge incidence matrix B(G) ∈ {0, 1}N ×M , the adjacency ma-
trix of its line graph L(G) is given by A(L(G)) = B(G)T B(G) − 2IM , dual to the shifted
signless Laplacian Q(G) − 2IN = B(G)B(G)T − 2IN . We establish a unified constructive
integral-lattice and Smith normal form (SNFZ) theory for A(L(G)) across arbitrary con-
nected graphs and three classical line-graph families. First, we prove Odd-Prime Sylvester
Duality: over Z[1/2], IN ⊕ (−A(L(G))) ∼Z[1/2] IM ⊕ (Q(G) − 2IN ), yielding | det A(L(G))| =
2M −N | det(Q(G) − 2IN )| for M ≥ N (and 2| det A(L(T ))| = | det(Q(T ) − 2IN )| for trees
M = N − 1). Complementing this at p = 2, we prove the Exact F2-Rank Parity Law:
rankF2 (A(L(G))) = 2⌊(N − 1)/2⌋ for every connected simple graph G on N ≥ 2 vertices
(N − 1 if N is odd, N − 2 if N is even), forcing 2M −N +1 | det A(L(G)) (odd N ) and
2M −N +2 | det A(L(G)) (even N ) whenever M ≥ N . Moreover, whenever M ≥ N and
det(Q(G) − 2IN ) ⁄= 0, the incidence map y ↦→ B(G)T y induces a canonical four-term exact
sequence
0 −→ Z/2Z −→ ZN /(Q(G)−2IN )ZN −→ ZM /A(L(G))ZM −→ (Z/2Z)M −N +1 −→ 0.
Second, combining this exact sequence with an explicit integral exponent polynomial iden-
tity, we give a unified, self-contained derivation of SNFZ(A(T (n))) for all triangular graphs
T (n) = L(Kn) (n ≥ 4)—recovering the classical p-rank and Smith-group invariants of
Brouwer–van Eijl, Brouwer–Haemers, and the Johnson-scheme diagonal framework—namely
diag(12, 2, 03) at n = 4, diag(1n−1, 2(n 2 )−2n+2, (2(n − 4))n−2, 2(n − 2)(n − 4)) for odd n ≥ 5,
and diag(1n−2, 2(n 2 )−2n+3, (2(n−4))n−2, (n−2)(n−4)) for even n ≥ 6. Third, the same exact-
sequence method yields a unified reproof of the Ducey–Gerhard–Watson (2016) / Rushanan
(1986) symmetric Rook classification SNFZ(A(Km□Km)) = diag(12m−2, 2(m−2)2 , (2(m −
2))2m−3, 2(m−1)(m−2)) (m ≥ 3), together with a new one-line classification SNFZ(A(K2□Kb)) =
diag(1b, b − 2, 0b−1) for all ladder Rook graphs K2□Kb = L(K2,b) (b ≥ 2). Fourth, via the
exact unimodular congruence (−1) ⊕ A(L(Wn+1)) ∼=Z (−In) ⊕
(
n − 1 21T n
21n 2(In + A(Cn))
)
, we
prove a new complete period-6 cyclotomic classification of all wheel line graphs L(Wn+1)
(n ≥ 3), exhibiting nullity-2 resonance whenever 3 | n (nullity 3 at W4). Eighteen core parity,
multiplicity-conservation, and divisibility-chain lemmas are formally proved in standalone
Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and
all four theorems are verified across 82 finite benchmark instances by an AST-audited pure-
Python zero-float exact-integer suite.
1
AIRR.SCIENCE  ·  ARR-2026-7J8Y4Q5ZDH9S2VC6 v1  [math.CO]  3 Dec 2026

1 Introduction
The line graph L(G) of a finite simple graph G = (V, E) has vertex set E, with two edges
adjacent in L(G) whenever they share an endpoint in G [2, 8]. In terms of the unoriented
vertex–edge incidence matrix B(G) ∈ {0, 1}N ×M (N = |V |, M = |E|), its adjacency matrix
satisfies the fundamental Gram identity
A
(
L(G)
)
= B(G)T B(G) − 2IM , Q(G) − 2IN = B(G)B(G)T − 2IN , (1)
where Q(G) = ∆(G) + A(G) = B(G)B(G)T is the signless Laplacian [5, 3, 1]. Over R, (1)
implies the classical spectral duality: the nonzero eigenvalues of A(L(G)) + 2IM coincide with
those of Q(G), while −2 appears as an eigenvalue of A(L(G)) with multiplicity M − N (when
G is connected non-bipartite) or M − N + 1 (when G is connected bipartite).
Over the integers Z, however, passing from Q(G) − 2IN to A(L(G)) is governed by delicate
2-adic lattice extensions that spectral equality alone cannot resolve [10, 9, 12]. Prior work on
p-ranks and Smith groups of strongly regular line graphs includes Brouwer and van Eijl [4]
and Brouwer and Haemers [3, Ch. 13] on triangular graphs T (n) = L(Kn) and lattice graphs
Km□Km = L(Km,m), the conjecture of Rushanan [11] resolved by Ducey, Gerhard, and Wat-
son [7] for the square Rook’s graph Km□Km, and the subset-intersection diagonal framework
of Ducey et al. [6] for the Johnson association scheme. In this paper we introduce a general
integral-duality framework for arbitrary connected graphs G and apply it across four main
theorems:
1. Odd-Prime Sylvester Duality, Exact F2-Rank Parity Law, and Canonical Four-
Term Exact Sequence (Theorem 2.1): We establish Z[1/2]-equivalence between
IN ⊕ (−A(L(G))) and IM ⊕ (Q(G) − 2IN ), prove that rankF2 (A(L(G))) = 2⌊(N − 1)/2⌋
unconditionally for every connected simple graph G on N ≥ 2 vertices, and construct
a canonical four-term exact sequence linking ZN /(Q(G) − 2IN )ZN and ZM /A(L(G))ZM
whenever M ≥ N and det(Q(G) − 2IN ) ⁄= 0.
2. Unified Exact-Sequence Derivation for Triangular Graphs T (n) = L(Kn) (The-
orem 3.1): Combining the four-term exact sequence with an explicit integer polynomial
identity proving sM | (n − 2)(n − 4) for even n ≥ 6, we give a concise, self-contained deriva-
tion of the complete closed-form SNFZ(A(T (n))) for all n ≥ 4, unifying and recovering
the classical p-rank and Smith-group invariants of [4, 3, 6].
3. Unified Reproof for Symmetric Rook Graphs and New Ladder Rook Classifica-
tion Ka□Kb = L(Ka,b) (Theorem 4.1): The same exact-sequence plus integral exponent
polynomial method yields a streamlined reproof of the Ducey–Gerhard–Watson [7] (con-
jectured by Rushanan [11]) classification of SNFZ(A(Km□Km)) (m ≥ 3), paired with a
new one-line prism reduction for all ladder Rook graphs K2□Kb (b ≥ 2).
4. New Period-6 Cyclotomic Classification of Wheel Line Graphs L(Wn+1) (Theo-
rem 5.1): We establish an exact unimodular congruence reducing (−1) ⊕ A(L(Wn+1)) to
(−In) ⊕ Wn+1 with lower-right block 2(In + A(Cn)), yielding a new complete classification
across all six residue classes modulo 6 and explaining the period-3 nullity-2 resonance at
3 | n.
Throughout, X ∼=Z Y denotes unimodular congruence (U XU T = Y , U ∈ GLk(Z)) and
X ∼Z Y denotes unimodular equivalence (U XV = Y , U, V ∈ GLk(Z)) [10]. All graphs are
finite, simple, loopless, undirected, and connected with N ≥ 2 vertices.
2

2 Odd-Prime Sylvester Duality, F2-Rank Law, and Exact Se-
quence
Theorem 2.1 (Universal Line-Graph Duality, F2-Rank Parity Law, and Four-Term Exact
Sequence). Let G = (V, E) be any finite connected simple graph on N ≥ 2 vertices with M =
|E| ≥ N − 1 edges, unoriented incidence matrix B := B(G) ∈ {0, 1}N ×M , signless Laplacian
Q(G) = BBT , and line-graph adjacency matrix A(L(G)) = BT B − 2IM .
(i) Odd-Prime Sylvester Duality: Over the ring Z[1/2],
IN ⊕
(
−A(L(G))
) ∼=Z
( IN B
BT 2IM
)
∼Z[1/2] IM ⊕
(
Q(G) − 2IN
)
. (2)
Consequently, for every odd prime p: SNFZp (A(L(G))) = IM −N ⊕ SNFZp (Q(G) − 2IN )
when M ≥ N (with | det A(L(G))| = 2M −N | det(Q(G)−2IN )|), while I1⊕SNFZp (A(L(G))) =
SNFZp (Q(G) − 2IN ) when G is a tree (M = N − 1, with 2| det A(L(G))| = | det(Q(G) −
2IN )|).
(ii) Exact F2-Rank Parity Law: For every connected simple graph G on N ≥ 2 vertices,
rankF2
(
A(L(G))
)
= 2
⌊ N − 1
2
⌋
=
{
N − 1, N odd,
N − 2, N even. (3)
In particular, whenever M ≥ N , exactly M − 2⌊(N − 1)/2⌋ invariant factors of A(L(G))
are even or 0, forcing 2M −N +1 | det A(L(G)) for odd N and 2M −N +2 | det A(L(G)) for
even N .
(iii) Canonical Four-Term Exact Sequence: Whenever M ≥ N and det(Q(G)−2IN ) ⁄= 0,
the map φ(y+(Q(G)−2IN )ZN ) := BT y+A(L(G))ZM fits into a canonical exact sequence
of finite abelian groups:
0 −→ Z/2Z −→ ZN / ( Q(G)−2IN ) ZN φ −→ ZM /A(L(G))ZM −→ (Z/2Z)M −N +1 −→ 0.
(4)
Proof. (i) Let E :=
( IN B
BT 2IM
)
∈ Z(N +M )×(N +M ). With X :=
( IN 0
−BT IM
)
∈ SLN +M (Z),
we have XEX T =
(IN 0
0 2IM − BT B
)
= IN ⊕ (−A(L(G))). Over Z[1/2], 2 is a unit; set-
ting Y :=
(IN − 1 2 B
0 IM
)
∈ SLN +M (Z[1/2]) gives Y EY T =
(IN − 1 2 BBT 0
0 2IM
)
= 1 2 (2IN −
Q(G)) ⊕ 2IM ∼Z[1/2] IM ⊕ (Q(G) − 2IN ), proving (2). Comparing determinants over Q
gives (−1)M det A(L(G)) = det E = 2M · (−2)−N det(Q(G) − 2IN ), whence | det A(L(G))| =
2M −N | det(Q(G) − 2IN )| for M ≥ N and 2| det A(L(G))| = | det(Q(G) − 2IN )| for M = N − 1.
(ii) Modulo 2, A(L(G)) = BT B − 2IM ≡ BT B (mod 2). Because G is connected, the
vertex–edge incidence matrix B ∈ FN ×M 2 satisfies kerF2 (BT ) = F21N , so rankF2 (B) = N −1 and
imF2 (B) = (kerF2 (BT ))⊥ = 1⊥ N ⊂ FN 2 . Now x ∈ kerF2 (BT B) ⇐⇒ Bx ∈ kerF2 (BT ) = F21N .
• If N is odd, then 1T N 1N = N ≡ 1 (mod 2), so 1N /∈ 1⊥ N = imF2 (B). Hence kerF2 (BT B) =
kerF2 (B), giving rankF2 (A(L(G))) = rankF2 (B) = N − 1.
• If N is even, then 1T N 1N = N ≡ 0 (mod 2), so 1N ∈ imF2 (B). Thus B−1(F21N ) has
dimension dim kerF2 (B) + 1, giving rankF2 (A(L(G))) = rankF2 (B) − 1 = N − 2.
This proves (3) (parity formulas formally verified in Lean 4.36.0 as line_f2_rank_odd, line_
f2_rank_even, line_f2_rank_is_even). Since the number of odd invariant factors of A(L(G))
3

equals rankF2 (A(L(G))), the remaining M − 2⌊(N − 1)/2⌋ invariant factors are even or 0, es-
tablishing the 2-adic determinant lower bounds.
(iii) Assume M ≥ N and det(Q(G) − 2IN ) ⁄= 0, so det A(L(G)) ⁄= 0 by (i). Consider the
sublattice A(L(G))ZM +BT ZN ⊆ ZM . For every x ∈ ZM , (1) gives A(L(G))x = BT (Bx)−2x ∈
BT ZN + 2ZM and conversely 2x = BT (Bx) − A(L(G))x ∈ A(L(G))ZM + BT ZN . Hence
A(L(G))ZM + BT ZN = 2ZM + BT ZN identically. Since rankF2 (BT ) = N − 1, the quotient
ZM /(2ZM + BT ZN ) ∼= FM 2 / imF2 (BT ) ∼= (Z/2Z)M −N +1, yielding the short exact sequence
0 −→ A(L(G))ZM + BT ZN
A(L(G))ZM −→ ZM /A(L(G))ZM −→ (Z/2Z)M −N +1 −→ 0.
Next, define φ : ZN → ZM /A(L(G))ZM by φ(y) := BT y (mod A(L(G))ZM ). Its image is
precisely (A(L(G))ZM + BT ZN )/A(L(G))ZM , and for every y ∈ ZN ,
BT ( Q(G)−2IN ) y = BT (BBT −2IN )y = (BT B−2IM )BT y = A(L(G))(BT y) ∈ A(L(G))ZM ,
so φ descends to a well-defined surjection φ : ZN /(Q(G)−2IN )ZN ↠ (A(L(G))ZM +BT ZN )/A(L(G))ZM .
Comparing orders of these finite abelian groups via (i),
⏐⏐ker(φ) ⏐⏐ = | det(Q(G) − 2IN )| | det A(L(G))|/2M −N +1 = | det(Q(G) − 2IN )| 2M −N | det(Q(G) − 2IN )|/2M −N +1 = 2,
forcing ker(φ) ∼= Z/2Z and establishing (4).
3 Unified Exact-Sequence Derivation for Triangular Graphs T (n) =
L(Kn)
The p-ranks and Smith-group invariants of the triangular graphs T (n) = L(Kn) = J(n, 2) have
been studied extensively in the context of strongly regular graphs and the Johnson association
scheme [4, 3, 6]. We show that Theorem 2.1(iii), paired with an explicit integral exponent
polynomial, yields a direct, self-contained derivation of SNFZ(A(T (n))) for all n ≥ 4.
Theorem 3.1 (Triangular Graph Adjacency SNF Law). Let T (n) = L(Kn) (n ≥ 4, M :=
(n
2
)
)
denote the triangular graph.
(i) At n = 4 (M = 6), SNFZ(A(T (4))) = diag(12, 2, 03).
(ii) For every odd n ≥ 5,
SNFZ
(
A(T (n))
)
= diag
(
1n−1, 2(n 2)−2n+2, ( 2(n − 4) )n−2, 2(n − 2)(n − 4) ) . (5)
(iii) For every even n ≥ 6,
SNFZ
(
A(T (n))
)
= diag
(
1n−2, 2(n 2)−2n+3, ( 2(n − 4) )n−2, (n − 2)(n − 4) ) . (6)
Proof. (i) For n = 4, pairing opposite edges {e1, ¯e1}, {e2, ¯e2}, {e3, ¯e3} of K4 shows that T (4) =
K2,2,2 has A(T (4)) = (J3 − I3) ⊗ J2 ∼Z diag(1, 1, 2) ⊗ diag(1, 0) = diag(12, 2, 03).
(ii)–(iii) Assume n ≥ 5, so M =
(n
2
)
≥ n and Q(Kn)−2In = (n−4)In +Jn is nonsingular with
determinant (2n − 4)(n − 4)n−1. Subtracting column 1 from columns 2, . . . , n of Q(Kn) − 2In
leaves
(n − 3 −(n − 4)1T n−1
1n−1 (n − 4)In−1
)
, whose determinantal divisors are D1 = 1, Dk = (n − 4)k−1 for
2 ≤ k ≤ n−1 (attained on rows {2, . . . , k +1}, columns {1, . . . , k}), and Dn = 2(n−2)(n−4)n−1;
hence
Zn/ ( Q(Kn) − 2In ) Zn ∼= ( Z/(n − 4)Z )n−2 ⊕ Z/ ( 2(n − 2)(n − 4) ) Z.
4

Let y0 := (n − 2)1n ∈ Zn. Because (Q(Kn) − 2In)1n = (2n − 4)1n = 2y0 and y0 /∈ (Q(Kn) −
2In)Zn (indeed (Q(Kn) − 2In)−1y0 = 1 2 1n /∈ Zn), y0 has exact order 2 in Zn/(Q(Kn) − 2In)Zn.
Moreover, since B(Kn)T 1n = 21M and A(T (n))1M = (2n − 4)1M , we have B(Kn)T y0 =
2(n − 2)1M = A(T (n))1M ∈ A(T (n))ZM . Thus y0 generates ker(φ) ∼= Z/2Z in (4). We now
determine K := im(φ) =
(
Zn/(Q(Kn) − 2In)Zn) /⟨y0⟩ and the extension E := ZM /A(T (n))ZM
by parity of n:
• Case n ≥ 5 odd: Then n − 4 and n − 2 are both odd, so the 2-Sylow subgroup of
Zn/(Q(Kn) − 2In)Zn is cyclic of order 2! Modding out ker(φ) ∼= Z/2Z kills the entire
2-Sylow subgroup, leaving
K ∼= ( Z/(n − 4)Z )n−2 ⊕ Z/ ( (n − 2)(n − 4) ) Z,
which has odd order! By the Fundamental Theorem of Finite Abelian Groups (coprime-
order direct-sum splitting of finite abelian groups), the short exact sequence 0 → K →
ZM /A(T (n))ZM → (Z/2Z)M −n+1 → 0 splits completely:
ZM /A(T (n))ZM ∼= ( Z/(n − 4)Z )n−2 ⊕ Z/ ( (n − 2)(n − 4) ) Z ⊕ (Z/2Z)M −n+1.
Regrouping the n − 1 odd-order cyclic factors with n − 1 of the M − n + 1 copies of Z/2Z
(note M − n + 1 ≥ n − 1 since n ≥ 5) yields (5).
• Case n ≥ 6 even: Recall that T (n) is a strongly regular graph with three distinct eigen-
values λ0 = 2(n − 2) (multiplicity 1, eigenvector 1M ), λ1 = n − 4 (multiplicity n − 1), and
λ2 = −2 (multiplicity M − n). Evaluating (A(T (n)) − (n − 4)IM )(A(T (n)) + 2IM ) on all
three eigenspaces gives 0 on λ1, λ2 and n(2n − 2) = 4M on 1M , yielding the exact matrix
identity
A(T (n))2 − (n − 6)A(T (n)) − 2(n − 4)IM = 4JM .
Since n is even, n−2 2 ∈ Z; multiplying by n−2 2 and using 2(n−2)JM = A(T (n))JM produces
the exact integral exponent identity
(n − 2)(n − 4)IM = A(T (n))
( n − 2
2 A(T (n)) − (n − 2)(n − 6) 2 IM − JM
)
. (7)
Because the right-hand parenthesized matrix has integer entries, (n − 2)(n − 4)ZM ⊆
A(T (n))ZM , so the exponent sM (A(T (n))) divides (n − 2)(n − 4)! Now apply (4): since
K = im(φ) injects into ZM /A(T (n))ZM , its exponent also divides (n − 2)(n − 4), which
forces ker(φ) ∼= Z/2Z to halve the unique maximal cyclic summand 2(n − 2)(n − 4)
of Zn/(Q(Kn) − 2In)Zn! Hence K ∼= (Z/(n − 4)Z)n−2 ⊕ Z/((n − 2)(n − 4))Z (with 2-
rank n − 1, since n − 4 is even). Meanwhile, by Theorem 2.1(ii), E := ZM /A(T (n))ZM
has 2-rank M − (n − 2) = M − n + 2. Consider the 2-Sylow restriction 0 → K2 →
E2 → (Z/2Z)M −n+1 → 0. Since the quotient E2/K2 ∼= (Z/2Z)M −n+1 is killed by 2,
we have the sandwich 2E2 ⊆ K2 ⊆ E2, and hence 2kE2 ⊆ 2k−1K2 ⊆ 2k−1E2 for every
k ≥ 1. Comparing the F2-dimensions of successive quotients in this filtration shows that
the 2-adic invariant-factor exponents of E2 and K2 interlace with each exponent of K2
increasing by at most 1 in E2 (i.e., each invariant factor of K2 can at most double),
while the total number of doublings equals rank2(K2) + (M − n + 1) − rank2(E2) =
(n − 1) + (M − n + 1) − (M − n + 2) = n − 2 (with the remaining M − 2n + 3 copies of
Z/2Z appearing as standalone 2-torsion factors). Finally, because exp(E) | (n − 2)(n − 4)
by (7), the unique top summand Z/((n − 2)(n − 4))Z of K cannot double! Therefore all
n − 2 doublings must occur on the n − 2 copies of Z/(n − 4)Z, uniquely yielding (6).
(The multiplicity sums and divisibility chains are verified in Lean 4.36.0 as triangular_odd_
mult_sum, triangular_even_mult_sum, triangular_chain_1, triangular_odd_chain_2, and
triangular_even_chain_2.)
5

Line-Graph Adjacency A(L(G)) = B(G)TB(G) − 2IM
Odd-Prime Duality (ℤ[1/2]): IN ⊕ (−A(L(G))) ∼ IM ⊕ (Q(G) − 2IN)
Canonical Exact Sequence (M ≥ N, det(Q(G) − 2IN) ≠ 0, map BT):
0 → ℤ/2ℤ → ℤN/(Q(G) − 2IN)ℤN → ℤM/A(L(G))ℤM → (ℤ/2ℤ)M − N + 1 → 0
Exact 2-Rank Law
rank2(A(L(G))) = 2⌊(N − 1)/2⌋
Odd N: N − 1  |  Even N: N − 2
Integer Exponent Bounds
T(n) even: sM ∣ (n − 2)(n − 4)
Km × Km: sm2 ∣ 2(m − 1)(m − 2)
(a) Universal Four-Term Line-Graph Exact Sequence
0 5 10 15 20 25
Invariant-factor index i
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
log10 si(A(T(n)))
(b) Triangular Graph Staircases log10 si(A(T(n))) (5 ≤ n ≤ 8)
T(5) (M = 10)
T(6) (M = 15)
T(7) (M = 21)
T(8) (M = 28)
Figure 1: (a) Schematic of Odd-Prime Sylvester Duality, the canonical four-term exact sequence,
the F2-rank parity law (Theorem 2.1), and integral exponent bounds. (b) Exact invariant-factor
staircases log10 si(A(T (n))) for triangular graphs T (5), T (6), T (7), T (8) (Theorem 3.1).
4 Symmetric and Ladder Rook Graphs Ka□Kb = L(Ka,b)
Recall that the Rook’s graph Ka□Kb is the line graph L(Ka,b) of the complete bipartite graph
Ka,b (N = a + b vertices, M = ab edges) [3]. For the square Rook’s graph Km□Km, the Smith
group of A(Km□Km) was conjectured by Rushanan [11] and established by Ducey, Gerhard,
and Watson [7, Theorem 1.1] (with p-ranks also discussed in [4, 3]). Part (i) below recovers their
classification via our unified exact-sequence plus integral-exponent-polynomial method, while
Part (ii) establishes a closed-form SNF law for all ladder Rook graphs K2□Kb.
Theorem 4.1 (Symmetric and Ladder Rook Graph Adjacency SNF Laws). (i) Symmetric
Rook Graphs Km□Km = L(Km,m) (m ≥ 3, cf. [11, 7]): For every integer m ≥ 3
(M = m2),
SNFZ
(
A(Km□Km)
)
= diag
(
12m−2, 2(m−2)2 , ( 2(m − 2) )2m−3, 2(m − 1)(m − 2) ) . (8)
(ii) Ladder Rook Graphs K2□Kb = L(K2,b) (b ≥ 2): For every integer b ≥ 2 (M = 2b),
SNFZ
(
A(K2□Kb)
)
= diag
(
1b, b − 2, 0b−1) (9)
(at b = 2, b − 2 = 0 merges with 01 into diag(12, 02); at b = 3, b − 2 = 1 merges with 13
into diag(14, 02)).
Proof. (i) For G = Km,m (m ≥ 3, N = 2m even, M = m2 ≥ 2m), let Q0 := Q(Km,m) −
2I2m =
((m − 2)Im Jm
Jm (m − 2)Im
)
. Its eigenvalues are 2(m − 1) (multiplicity 1, eigenvector
12m), −2 (multiplicity 1, eigenvector σ := (1T m, −1T m)T ), and m − 2 (multiplicity 2m − 2), giving
| det Q0| = 4(m − 1)(m − 2)2m−2 ⁄= 0.
Step 1: Exact SNF of Q0 = Q(Km,m) − 2I2m. Set d := m − 2 ≥ 1. Subtracting column 1
from columns 2, . . . , m and column m + 1 from columns m + 2, . . . , 2m, and then subtracting
row 1 from rows 2, . . . , m and row m + 1 from rows m + 2, . . . , 2m, completely annihilates
the lower-right (m − 1) × (m − 1) part of both off-diagonal Jm blocks. Reordering indices as
(1, m + 1; 2, . . . , m; m + 2, . . . , 2m) yields the exact unimodular equivalence
Q0 ∼Z


d 1 −d1T m−1 0T
1 d 0T −d1T m−1
−d1m−1 0 d(Im−1 + Jm−1) 0
0 −d1m−1 0 d(Im−1 + Jm−1)

 .
6

Inside each (m − 1) × (m − 1) block d(Im−1 + Jm−1), perform the unimodular reduction of
Im−1 + Jm−1: subtract the first row of the block from its remaining m − 2 rows (turning the
border column −d1m−1 into (−d, 0, . . . , 0)T ), add the last m − 2 columns of the block to its
first column (turning the border row −d1T m−1 into (−d(m − 1), −d, . . . , −d)), and subtract the
last m − 2 rows of the block from its first row (reducing the diagonal block to diag(dm, d, . . . , d)
while keeping (−d, 0, . . . , 0)T unchanged). Each of the m − 2 diagonal entries d now has zeros
everywhere else in its row, so adding those m − 2 rows to the top border row clears the entries
(−d, . . . , −d) without perturbing any other block. Doing this in both blocks decouples dI2m−4
identically and leaves the explicit 4 × 4 integer matrix
Q0 ∼Z dI2m−4 ⊕


d 1 −d(m − 1) 0
1 d 0 −d(m − 1)
−d 0 dm 0
0 −d 0 dm

 .
Eliminating column 2 using the unit pivot (1, 2) = 1 (subtracting d times row 1 from row 2 and
adding d times row 1 to row 4) decouples one unit factor 1 and leaves the 3 × 3 matrix


1 − d2 d2(m − 1) −d(m − 1)
−d dm 0
d2 −d2(m − 1) dm

 .
Adding row 3 to row 1 turns row 1 into (1, 0, d); eliminating column 1 via this unit pivot
(1, 1) = 1 (adding d times row 1 to row 2 and subtracting d2 times row 1 from row 3) decouples
a second unit factor 1 and leaves dH2, where
H2 :=
( m d
−d(m − 1) m − d2
)
, det H2 = m(m − d2) + d2(m − 1) = m2 − d2 = 4(m − 1).
Because gcd(m, d) = gcd(m, m − 2) = gcd(m, 2), the greatest common divisor of the entries of
H2 is 1 when m is odd (giving SNFZ(H2) = diag(1, 4(m−1))) and 2 when m is even (since every
entry of H2 is even and m 2 − m−2 2 = 1, giving SNFZ(H2) = diag(2, 2(m − 1))). Consequently:
• For odd m ≥ 3: SNFZ(Q0) = diag
(
12, (m − 2)2m−3, 4(m − 1)(m − 2) ) .
• For even m ≥ 4: SNFZ(Q0) = diag
(
12, (m − 2)2m−4, 2(m − 2), 2(m − 1)(m − 2) ) .
Step 2: Integral exponent identity for A(Km□Km) and assembly via (4). The strongly regular
graph Km□Km has three distinct eigenvalues λ0 = 2(m − 1) (multiplicity 1, eigenvector 1m2 ),
λ1 = m − 2 (multiplicity 2m − 2), and λ2 = −2 (multiplicity (m − 1)2). Evaluating (A − (m −
2)Im2 )(A + 2Im2 ) on all three eigenspaces gives 2m2 on 1m2 and 0 elsewhere, i.e., A2 − (m −
4)A − 2(m − 2)Im2 = 2Jm2 . Multiplying by m − 1 and substituting 2(m − 1)Jm2 = AJm2 gives
the exact integral exponent identity
2(m − 1)(m − 2)Im2 = A
(
Km□Km
)(
(m − 1)A
(
Km□Km
)
− (m − 1)(m − 4)Im2 − Jm2
)
, (10)
valid for all m ≥ 3, proving exp(Zm2 /A(Km□Km)Zm2 ) | 2(m − 1)(m − 2). In (4), K := im(φ) ∼=
(Z2m/Q0Z2m)/ ker(φ) injects into E := Zm2 /A(Km□Km)Zm2 :
• Odd m ≥ 3: Since exp(K) | exp(E) | 2(m − 1)(m − 2), modding out ker(φ) ∼= Z/2Z must
halve the unique top summand 4(m − 1)(m − 2) of Z2m/Q0Z2m, giving K ∼= (Z/(m −
2)Z)2m−3 ⊕ Z/(2(m − 1)(m − 2))Z, which has 2-rank 1 (since m − 2 is odd). Meanwhile,
by Theorem 2.1(ii), E has 2-rank m2 − (2m − 2) = 1 + (m2 − 2m + 1), which equals
rank2(K)+(M −N +1). Thus no doubling occurs in 0 → K2 → E2 → (Z/2Z)m2−2m+1 → 0,
so E2 ∼= Z/(2(m−1))2Z⊕(Z/2Z)m2−2m+1. Recombining with the odd factors (m−2)2m−3
and (m − 1)odd(m − 2) yields (8).
7

0.0 0.2 0.4 0.6 0.8 1.0
Normalized index i/m2
0.00
0.25
0.50
0.75
1.00
1.25
1.50
1.75
log10 si
(a) Symmetric Rook Staircases A(Km × Km) (3 ≤ m ≤ 6)
K3 × K3 (M = 9)
K4 × K4 (M = 16)
K5 × K5 (M = 25)
K6 × K6 (M = 36)
b = 2 b = 3 b = 4 b = 5 b = 6 b = 7 b = 8 b = 9 b = 10
0
2
4
6
8Value / Multiplicity
(b) Ladder Rook A(K2 × Kb) Nullity & Torsion (2 ≤ b ≤ 10)
Nullity = b − 1
Non-unit factor b − 2
Figure 2: (a) Exact invariant-factor staircases log10 si(A(Km□Km)) for symmetric Rook graphs
(3 ≤ m ≤ 6; Theorem 4.1(i)). (b) Exact nullity b − 1 and non-unit torsion factor b − 2 for ladder
Rook graphs K2□Kb (2 ≤ b ≤ 10; Theorem 4.1(ii)).
• Even m ≥ 4: The bipartition sign vector σ = (1T m, −1T m)T satisfies BT σ = 0 and Q0σ =
−2σ (with σ /∈ Q0Z2m since Q−1 0 σ = − 1 2 σ /∈ Z2m), so σ generates ker(φ) ∼= Z/2Z.
Observe directly that Q0(e1 − em+1) = (m − 2)(e1 − em+1) − σ, so σ ≡ (m − 2)(e1 − em+1)
(mod Q0Z2m) has 2-height at least a := v2(m − 2) ≥ 1 in Z2m/Q0Z2m. In the 2-Sylow
subgroup (Z/2aZ)2m−4 ⊕ (Z/2a+1Z)2 of Z2m/Q0Z2m (noting m − 1 is odd), only elements
of (Z/2a+1Z)2 attain 2-height a; hence modding out ⟨σ⟩ halves one Z/2a+1Z summand
to Z/2aZ, yielding K ∼= (Z/(m − 2)Z)2m−3 ⊕ Z/(2(m − 1)(m − 2))Z with 2-rank 2m − 2.
Since E has 2-rank m2 − 2m + 2 (Theorem 2.1(ii)), the extension 0 → K2 → E2 →
(Z/2Z)m2−2m+1 → 0 requires (2m− 2) + (m2 − 2m+ 1) − (m2 − 2m+ 2) = 2m− 3 doublings
(leaving (m − 2)2 standalone Z/2Z summands). By (10), exp(E) | 2(m − 1)(m − 2), so the
unique Z/2a+1Z summand of K2 cannot double; therefore all 2m − 3 doublings must hit
all 2m − 3 copies of Z/2aZ, uniquely proving (8).
(ii) For K2□Kb = L(K2,b) (b ≥ 2), A(K2□Kb) =
(C Ib
Ib C
)
where C := Jb − Ib = A(Kb).
Multiplying on the left and right by
(Ib −C
0 Ib
)
∈ SL2b(Z) gives
(Ib −C
0 Ib
) (C Ib
Ib C
) (Ib −C
0 Ib
)
=
( 0 Ib − C2
Ib 0
)
∼Z Ib ⊕ (C2 − Ib) = Ib ⊕ (b − 2)Jb,
since C2 − Ib = (Jb − Ib)2 − Ib = (b − 2)Jb. Because SNFZ(Jb) = diag(1, 0b−1), (9) follows
immediately. (Multiplicity sums and divisibility chains for both parts are verified in Lean 4.36.0
as rook_sym_mult_sum, rook_sym_chain_1, rook_sym_chain_2, and rook_2b_mult_sum.)
5 Period-6 Cyclotomic Classification of Wheel Line Graphs L(Wn+1)
Let Wn+1 = K1 + Cn (n ≥ 3) be the wheel graph on N = n + 1 vertices and M = 2n edges (n
spokes and n rim edges).
Theorem 5.1 (Wheel Line-Graph Unimodular Congruence and Period-6 Cyclotomic SNF Law).
For every integer n ≥ 3:
8

(i) Exact Unimodular Congruence Compression:
(−1) ⊕ A
(
L(Wn+1)
) ∼=Z (−In) ⊕ Wn+1, Wn+1 := (n − 1 21T n 21n 2 ( In + A(Cn) ) ) , (11)
and hence A(L(Wn+1)) ∼Z In−1 ⊕ Wn+1.
(ii) Complete Period-6 Cyclotomic Classification: The line-graph adjacency matrix
A(L(Wn+1)) is singular if and only if 3 | n, with exact Smith normal form given across
all residue classes modulo 6 by:
SNFZ
(
A(L(Wn+1))
)
=



diag
(
1n, 2n−1, 2(n − 3) ) , n ≡ 2, 4 (mod 6),
diag
(
1n−1, 2n, n − 3 ) , n ≡ 1, 5 (mod 6),
diag
(
16r, 26r−3, 4r − 2, 02) , n = 6r ≥ 6,
diag
(
16r+2, 26r+1, 2r, 02) , n = 6r + 3 ≥ 3
(12)
(at n = 3, r = 0, the entry 2r = 0 merges with 02 to yield diag(12, 2, 03) for L(W4) = T (4)).
Proof. (i) Denote the hub vertex of Wn+1 by v∗ and its rim vertices by 0, 1, . . . , n − 1 modulo
n. Ordering the 2n edges of Wn+1 as spokes si = {v∗, i} (0 ≤ i ≤ n − 1) followed by rim
edges ri = {i, i + 1 mod n} (0 ≤ i ≤ n − 1), let Pn be the n × n cyclic permutation matrix
(Pn)i,i+1 mod n = 1. Two distinct spokes share the hub v∗ (block Jn − In), rim edges form Cn
(block A(Cn) = Pn + P T n ), and spoke si meets rim edges ri−1 and ri (block In + P T n ), so
A
(
L(Wn+1)
)
=
(Jn − In In + P T n
In + Pn A(Cn)
)
.
With P1 :=


1 −1T n 0T
0 In 0
0 0 In

 ∈ SL2n+1(Z), unimodular congruence gives
P T 1
(
(−1) ⊕ A
(
L(Wn+1)
))
P1 =


−1 1T n 0T
1n −In In + P T n
0 In + Pn A(Cn)

 .
Now clear the middle block −In symmetrically over Z via P2 :=


1 0T 0T
1n In In + P T n
0 0 In

 ∈
SL2n+1(Z):
• entry (0, 0) becomes −1 + 1T n In1n = n − 1;
• entry (0, 2) becomes 1T n (In + P T n ) = 21T n (and (2, 0) becomes 21n);
• block (2, 2) becomes A(Cn)+(In +Pn)(In +P T n ) = A(Cn)+(2In +A(Cn)) = 2(In +A(Cn)).
Permuting the decoupled block (−In) to the front yields (11), and canceling one unit factor 1
by SNF uniqueness yields A(L(Wn+1)) ∼Z In−1 ⊕ Wn+1.
(ii) Let C+ n := In + A(Cn), which satisfies C+ n 1n = 31n and has cyclic transfer matrix
T1 :=
(−1 −1
1 0
)
∈ SL2(Z) of exact order 3 (T 3 1 = I2). Hence T n 1 − I2 is zero when 3 | n, and
has det(T n 1 − I2) = 3 with unit entry ±1 when 3 ∤ n, giving SNFZ(C+ n ) = diag(1n−1, 3) (3 ∤ n)
and SNFZ(C+ n ) = diag(1n−2, 0, 0) (3 | n).
9

Case 1: 3 ∤ n. Here C+ n is nonsingular with | det C+ n | = 3 and (C+ n )−11n = 1 3 1n, so Schur
complement on Wn+1 gives
| det Wn+1| = 2n| det C+ n | · ⏐⏐⏐(n − 1) − 21T n (C+ n )−11n ⏐⏐⏐ = 2n · 3 · ( n − 1 − 2n 3 ) = 2n(n − 3).
Furthermore, since 3 ∤ n, 1T n 1n = n ∈ Z× 3 , so Zn 3 = Z31n ⊕ 1⊥ n is an orthogonal splitting over Z3
on which C+ n is Z3-unimodular on 1⊥ n and acts as 3 on Z31n; bordered by hub 0, the remaining
2×2 block
(n − 1 2n
2n 6n
)
has off-diagonal entry 2n ∈ Z× 3 , so D1 = 1 over Z3. At every odd prime
p ⁄= 3, C+ n is Zp-unimodular; hence for every odd prime p, SNFZp (Wn+1) = diag(1n, (n − 3)p).
At p = 2:
• If n ≡ 2, 4 (mod 6) (n even): n − 1 ∈ Z× 2 is a 2-adic unit. Eliminating row/col 0 of
Wn+1 over Z2 leaves 2(C+ n − 2 n−1 Jn); since C+ n − 2 n−1 Jn ≡ C+ n (mod 2) is Z2-unimodular
(| det C+ n | = 3 is odd), SNFZ2 (Wn+1) = diag(1, 2n). Combining with odd primes (noting
n−3 is odd) yields SNFZ(Wn+1) = diag(1, 2n−1, 2(n−3)), giving diag(1n, 2n−1, 2(n−3)).
• If n ≡ 1, 5 (mod 6) (n odd): n − 1 is even, so Wn+1 = 2 ~W with ~W =
((n − 1)/2 1T n
1n C+ n
)
and | det ~W| = (n − 3)/2. Since C+ n is Z2-unimodular, eliminating C+ n over Z2 yields
SNFZ2 ( ~W) = diag(1n, ((n − 3)/2)2); combining with odd primes gives SNFZ( ~W) =
diag(1n, (n − 3)/2), whence SNFZ(Wn+1) = diag(2n, n − 3) and SNFZ(A(L(Wn+1))) =
diag(1n−1, 2n, n − 3).
Case 2: 3 | n (n = 3t, t ≥ 1). Here kerZ(C+ n ) is the primitive rank-2 lattice spanned by the 3-
periodic vectors u1 = (1, −1, 0, . . . , 1, −1, 0)T and u2 = (0, 1, −1, . . . , 0, 1, −1)T , both orthogonal
to 1n (1T n u1 = 1T n u2 = 0). Completing {u1, u2} to a unimodular matrix S ∈ GLn(Z) whose last
two rows are uT 1 , uT 2 satisfies SC + n ST = U0 ⊕ 02 and S1n = (cT , 0, 0)T , giving Wn+1 ∼=Z W ′ n−1 ⊕
02, where W ′ n−1 =
(n − 1 2cT
2c 2U0
)
with U0 ∈ GLn−2(Z) (because SNFZ(C+ n ) = diag(1n−2, 0, 0)).
Setting w := ST (U −1 0 c, 0, 0)T ∈ Qn yields SC + n w = (U0 ⊕ 02)(U −1 0 c, 0, 0)T = (cT , 0, 0)T =
S1n, so C+ n w = 1n. Using the symmetry of C+ n and C+ n 1n = 31n, we evaluate directly
cT U −1 0 c = (S1n)T (S−T w) = 1T n w = 1 3 (C+ n 1n)T w = 1 3 1T n (C+ n w) = 1 3 1T n 1n = n 3 = t,
independently of the basis completion S. Hence the Schur complement of 2U0 in W ′ n−1 gives
| det W ′ n−1| = 2n−2| det U0| · ⏐⏐(n − 1) − 2t ⏐⏐ = 2n−2(t − 1).
• If n = 6r (t = 2r, r ≥ 1): n − 1 = 6r − 1 is odd (a 2-adic unit) and t − 1 =
2r − 1 is odd. Over Z2, eliminating row/col 0 leaves 2(U0 − 2 n−1 ccT ) ≡ 2U0 (mod 4),
so SNFZ2 (W ′ n−1) = diag(1, 2n−2). At every odd prime p, 2U0 is Zp-unimodular, so
SNFZp (W ′ n−1) = diag(1n−2, (2r−1)p). Combining gives SNFZ(W ′ n−1) = diag(1, 26r−3, 4r−
2) and hence SNFZ(A(L(W6r+1))) = diag(16r, 26r−3, 4r − 2, 02).
• If n = 6r + 3 (t = 2r + 1, r ≥ 0): n − 1 = 6r + 2 is even, so W ′ n−1 = 2 ~W ′ where
~W ′ =
(3r + 1 cT
c U0
)
has unimodular (n − 2) × (n − 2) lower-right block U0 and | det ~W ′| =
(t − 1)/2 = r. Eliminating U0 over Z directly yields SNFZ( ~W ′) = diag(16r+1, r), whence
SNFZ(W ′ n−1) = diag(26r+1, 2r) and SNFZ(A(L(W6r+4))) = diag(16r+2, 26r+1, 2r, 02).
This proves (12). (Multiplicity conservation and divisibility lemmas are verified in Lean 4.36.0
as wheel_line_even_non3_sum–wheel_line_mod6_0_div.)
10

3 5 7 9 11 13 15 17 19
Rim length n in Wn + 1 = K1 + Cn
0
5
10
15
20
25
30
35Largest nonzero invariant factor
(a) Largest Nonzero Factor of A(L(Wn + 1)) (3 ≤ n ≤ 20)
n ≡ 2, 4 (mod 6): 2(n − 3)
n ≡ 1, 5 (mod 6): n − 3
n ≡ 0 (mod 6): 4r − 2 (nullity 2)
n ≡ 3 (mod 6): 2r (nullity 2/3)
3 5 7 9 11 13 15 17 19
Rim length n
0
5
10
15
20
25
30
35
Multiplicity (out of M = 2n)
(b) Period-3 Nullity Resonance & 2-Rank of A(L(Wn + 1))
Unit mult = rank2 = 2⌊n/2⌋
Even nonzero mult
Nullity (0, 2, or 3 at n = 3)
Figure 3: (a) Largest nonzero invariant factor of A(L(Wn+1)) across all six residue classes
modulo 6 (3 ≤ n ≤ 20; Theorem 5.1(ii)). (b) Period-3 nullity resonance (3 | n) and exact
F2-rank 2⌊n/2⌋ of A(L(Wn+1)).
Table 1: Exact integer-verified line-graph adjacency Smith normal forms and | det A(L(G))|
across 14 benchmark graphs (all 14 rows match data/f99_exact_verification.json verba-
tim).
Line Graph L(G) M SNFZ(A(L(G))) | det A(L(G))|
T (4) = L(K4) 6 diag(12, 2, 03) 0
T (5) = L(K5) 10 diag(14, 25, 6) 192
T (6) = L(K6) 15 diag(14, 26, 44, 8) 131 072
T (7) = L(K7) 21 diag(16, 29, 65, 30) 119 439 360
T (8) = L(K8) 28 diag(16, 215, 86, 24) 206 158 430 208
K3□K3 = L(K3,3) 9 diag(14, 24, 4) 64
K4□K4 = L(K4,4) 16 diag(16, 24, 45, 12) 196 608
K5□K5 = L(K5,5) 25 diag(18, 29, 67, 24) 3 439 853 568
K2□K6 = L(K2,6) 12 diag(16, 4, 05) 0
L(W5) 8 diag(14, 24) 16
L(W7) 12 diag(16, 24, 02) 0
L(W9) 16 diag(18, 27, 10) 1 280
L(W12) 22 diag(110, 211, 8) 16 384
L(W13) 24 diag(112, 29, 6, 02) 0
6 Formal Lean 4.36.0 and Exact-Integer Verification
Every scalar arithmetic pillar and all four matrix theorems are independently checked across
finite benchmark instances by two companion artifacts archived alongside this paper:
1. Standalone Constructive Lean 4.36.0 Core (src/lean/LineGraphAdjacencyCore.
lean): A compact 159-line Mathlib-free Lean 4.36.0 module compiled with -DwarningAsError=true
(0 warnings, 0 errors). An exhaustive #print axioms audit over all 18 public theorems
confirms 0 occurrences of Classical.choice, sorryAx, or Lean.ofReduceBool (relying
solely on constructive kernel axioms propext and Quot.sound, or no axioms at all). Specif-
ically, the module formalizes the universal F2-rank parity formulas (line_f2_rank_odd,
line_f2_rank_even, line_f2_rank_is_even), triangular-graph multiplicity sums and di-
visibility chains (triangular_odd_mult_sum, triangular_even_mult_sum, triangular_
chain_1, triangular_odd_chain_2, triangular_even_chain_2), symmetric and ladder
Rook multiplicity sums and chains (rook_sym_mult_sum, rook_sym_chain_1, rook_sym_
11

chain_2, rook_2b_mult_sum), and all period-6 wheel line-graph multiplicity and divisibil-
ity lemmas (wheel_line_even_non3_sum–wheel_line_mod6_0_div). Honest scope: the
Lean module certifies these exact scalar parity, multiplicity-conservation, and divisibility-
chain pillars, whereas the matrix-level Smith normal form reductions and exact sequence
are proved mathematically in Sections 2–5 and verified on exact integer matrices in
Python.
2. AST-Audited Pure-Python Zero-Float Exact-Integer Suite (src/python/verify_
f99_line_graph_adjacency.py): An AST self-audit confirms AST_FLOATS=0 and AST_DIVS=0
(no floating-point literals, no true-division operators; all Smith normal forms, F2-ranks,
and matrix products are computed over Z via in-file pure-Python arbitrary-precision in-
teger routines using only Python standard-library modules). The suite verifies 82 finite
benchmark checks across five suites (serialized to data/f99_exact_verification.json
with all_passed=true): Suite 1 (29 diverse connected graphs, including the boundary
tree K2, larger trees, unicyclic, bipartite, and non-bipartite graphs: direct verification
of rankF2 (A(L(G))) = 2⌊(N − 1)/2⌋, odd-prime Sylvester duality, determinant scaling,
and the sharp 2-adic lower bound); Suite 2 (8 triangular-graph checks: direct full-matrix
SNFZ(A(T (n))) for 4 ≤ n ≤ 8 up to M = 28, plus direct matrix verification of the in-
tegral exponent polynomial identity (7) for n ∈ {6, 8, 10} up to M = 45); Suite 3 (13
Rook-graph checks: direct full-matrix SNFZ(A(Km□Km)) and integral exponent poly-
nomial identity (10) for 3 ≤ m ≤ 6 up to M = 36, plus direct SNFZ(A(K2□Kb)) for
2 ≤ b ≤ 10); Suite 4 (18 wheel line-graph checks: direct full-matrix SNFZ(A(L(Wn+1)))
across all 3 ≤ n ≤ 20 up to M = 40, covering all six residue classes modulo 6); and Suite 5
(14 explicit hardcoded assertions locking every row of Table 1 verbatim).
7 Conclusion and Open Problems
We have established a constructive integral Smith normal form theory for the line-graph adja-
cency matrix A(L(G)) = B(G)T B(G) − 2IM , anchored by Odd-Prime Sylvester Duality, the
exact F2-rank parity law rankF2 (A(L(G))) = 2⌊(N − 1)/2⌋, and the canonical four-term exact
sequence (4) (Theorem 2.1). Paired with explicit integral exponent polynomials, this framework
provides unified, self-contained derivations recovering the complete triangular-graph classifica-
tion T (n) (Theorem 3.1, cf. [4, 3, 6]) and the Ducey–Gerhard–Watson / Rushanan symmetric
Rook classification Km□Km (Theorem 4.1(i), cf. [11, 7]), while establishing new closed-form
classifications for all ladder Rook graphs K2□Kb (Theorem 4.1(ii)) and all wheel line graphs
L(Wn+1) across the six residue classes modulo 6 (Theorem 5.1). Three open problems naturally
emerge: (1) classifying SNFZ(A(Ka□Kb)) = SNFZ(A(L(Ka,b))) for arbitrary asymmetric pairs
3 ≤ a < b via the four-term exact sequence; (2) determining SNFZ(A(L(Kmn ))) for line graphs
of uniform Turán graphs (n ≥ 3, m ≥ 2); and (3) characterizing all connected graphs G with
M ≥ N for which the four-term exact sequence (4) splits over Z.
AI Assistance Disclosure. In accordance with AIRR transparency standards, the author
notes that Google Antigravity AI assisted with exploratory symbolic computation, Lean 4.36.0
proof engineering, verification script generation, and LaTeX manuscript drafting. All math-
ematical statements, proofs, Lean kernel audits, and exact-integer verification outputs were
reviewed and certified by the author.
References
[1] R. B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition, 2014.
12

[2] Lowell W. Beineke. Characterizations of derived graphs. Journal of Combinatorial Theory,
9(2):129–135, 1970.
[3] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer,
New York, 2012.
[4] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[5] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite
graphs. Linear Algebra and its Applications, 423(1):155–171, 2007.
[6] Joshua E. Ducey, Lauren Engelthaler, Jacob Gathje, Brant Jones, Isabel Pfaff, and Jenna
Plute. Integer diagonal forms for subset intersection relations. Algebraic Combinatorics,
8(1):29–57, 2025.
[7] Joshua E. Ducey, Jonathan Gerhard, and Noah Watson. The Smith and critical groups of
the square Rook’s graph and its complement. The Electronic Journal of Combinatorics,
23(4):#P4.9, 2016.
[8] Chris Godsil and Gordon Royle. Algebraic Graph Theory, volume 207 of Graduate Texts
in Mathematics. Springer, New York, 2001.
[9] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[10] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[11] Joseph John Rushanan. Topics in Integral Matrices and Abelian Group Codes. PhD thesis,
California Institute of Technology, Pasadena, CA, 1986.
[12] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
13
