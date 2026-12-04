# Certified Full-Q_4 Flag-Algebra Bounds and Parity Constructions for Generalized Turan Densities in the Hypercube: delta(Q_n, C_6, C_4), delta(Q_n, C_4, Q_3), and delta(Q_n, C_6, Q_3)

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-0R6CSZ2QV88WT8SV v1 [Combinatorics] 3 Dec 2026


                                                                          Certified Full-Q4 Flag-Algebra Bounds and Parity
                                                                         Constructions for Generalized Turán Densities in the
                                                                         Hypercube: δ(Qn, C6, C4), δ(Qn, C4, Q3), and δ(Qn, C6, Q3)

                                                                                                                     Lluis Eriksson
                                                                                                      Independent Researcher, Östersund, Sweden
                                                                                                               editor@airr.science

                                                                                                                     December 2026


                                                                                                                         Abstract
                                                                                  For fixed graphs T and H, the generalized hypercube Turán density δ(Qn , T, H) :=
                                                                              ex(Qn , T, H)/N (Qn , T ) measures the maximum fraction of copies of T contained in an H-
                                                                              free subgraph of the n-dimensional hypercube Qn . Axenovich, Benz, Offner, and Tompkins
                                                                              (Discrete Math., 2023) initiated the systematic study of δ(Qn , T, H) for cycles and subcubes,
                                                                              establishing 1/32 ≤ δ(Qn , C6 , C4 ) ≤ 0.1625 (later improved to 0.06875 by Balogh and
                                                                              Lidický via Q3 -level flag algebras), 1/3 ≤ δ(Qn , C4 , Q3 ) ≤ 2/3, and 1/24 ≤ δ(Qn , C6 , Q3 ) ≤
                                                                              1 − α log(3)/24 (with elementary single-edge deletion in Q3 yielding ≤ 1/2 and mod-3
                                                                              edge-layer deletion yielding ≥ 1/6).
                                                                                  We establish two complementary advances. First, we prove that the Alon–Krech–Szabó
                                                                              prefix-suffix parity coloring of Qn is Q3 -free and preserves asymptotically 256  50
                                                                                                                                                                     = 128
                                                                                                                                                                         25
                                                                                                                                                                              =
                                                                              0.1953125 of all copies of C6 , raising the lower bound on δ(Qn , C6 , Q3 ) by a factor of
                                                                              4.6875 over 1/24 and strictly surpassing the 1/6 mod-3 layer baseline (formally verified in
                                                                              Lean 4.31.0). Second, by lifting hypercube edge flag algebras to completely colored 32-edge
                                                                              Q4 -subcubes via a Two-Tier Opposite-Face Pigeonhole and (0, 2)-Envelope Reduction, we
                                                                              construct three compact exact integer Gram certificates (113.0 KB combined, D = 108 ,
                                                                              L3 = 96, L4 = 768) certifying the rational upper bounds
                                                                                                                  97,111,099                       607       1
                                                                                     lim sup δ(Qn , C6 , C4 ) ≤                = 0.060694436875 <         <    ,
                                                                                      n→∞                       1,600,000,000                     10000     16
                                                                                                                 737,762,249                      4612      1
                                                                                     lim sup δ(Qn , C4 , Q3 ) ≤                = 0.461101405625 <         < ,
                                                                                       n→∞                      1,600,000,000                     10000     2
                                                                                                                 8,530,839                   3413     7
                                                                                     lim sup δ(Qn , C6 , Q3 ) ≤              = 0.34123356 <       <     ,
                                                                                       n→∞                      25,000,000                  10000    20

                                                                              together with explicit finite-n inequalities valid for every n ≥ 4 (beating Balogh–Lidický for
                                                                              all n ≥ 74, breaking 1/2 for δ(Qn , C4 , Q3 ) for all n ≥ 63, and breaking 1/2 and 7/20 for
                                                                              δ(Qn , C6 , Q3 ) for all n ≥ 17 and n ≥ 251, respectively). Verification is transparently parti-
                                                                              tioned: all exhaustive integer checks across the 1.58–1.79×106 Case-1 Q4 orbit representatives
                                                                              and 5,791–7,376 pairwise envelopes per certificate are executed by two AST-audited, zero-float
                                                                              pure-stdlib Python scripts, while 23 abstract algebraic, pigeonhole, parity-construction, tail,
                                                                              and finite-n threshold theorems are formally proved in Lean 4.31.0 (zero sorry, standard
                                                                              axioms only).


                                                                         1   Introduction and Main Results
                                                                         Following Alon and Shikhelman [2], for graphs G, T, H let N (G, T ) denote the number of
                                                                         subgraphs of G isomorphic to T , let ex(G, T, H) denote the maximum of N (G′ , T ) over all


                                                                                                                             1
```

---

## Page 2

```text
H-free subgraphs G′ ⊆ G, and let

                                                     ex(G, T, H)
                                   δ(G, T, H) :=
                                                      N (G, T )

denote the generalized Turán density of H in G with respect to T . When G = Qn is the n-
dimensional hypercube (vertex set {0, 1}n , edges between Hamming-distance-1 pairs), Axenovich,
Benz, Offner, and Tompkins [3] initiated the systematic investigation of δ(Qn , T, H) for cycles
and smaller hypercubes.
   Three central open pairs from [3] lie at the intersection of classical hypercube Turán prob-
lems (Chung [6], Alon–Krech–Szabó [1], Offner [9], Conlon [7]) and hypercube flag algebras
(Razborov [10], Baber [4], Balogh–Hu–Lidický–Liu [5]):

 1. Copies of C6 in C4 -free subgraphs (δ(Qn , C6 , C4 )): Theorem 6 of [3] proves 1/32 =
    0.03125 ≤ lim inf δ(Qn , C6 , C4 ) ≤ lim sup δ(Qn , C6 , C4 ) ≤ 0.1625, and notes that Balogh
    and Lidický improved the asymptotic upper bound to 0.06875 = 11/160 via Q3 -level flag
    algebras.
 2. Copies of C4 in Q3 -free subgraphs (δ(Qn , C4 , Q3 )): Theorem 1 of [3] (for ℓ = 2, k = 3)
    proves 1/3 ≤ lim inf δ(Qn , C4 , Q3 ) ≤ lim sup δ(Qn , C4 , Q3 ) ≤ 2/3.
 3. Copies of C6 in Q3 -free subgraphs (δ(Qn , C6 , Q3 )): Theorem 5 of [3] (specialized
    to ℓ = k = 3 with z3,3 = N (Q3 , C6 ) = 16) yields the general asymptotic lower bound
    max{(1 − 1/3) 2·162!
                          , 1 − 3/3} = 24
                                        1
                                           = 0.04166 and the general upper bound 1 − α log  3
                                                                                          24 (where
    α > 0 is the absolute constant in the Alon–Krech–Szabó [1] lower bound on c(Qk ), arising
    from δ(Qn , C6 , Q3 ) ≤ 1 − c(Q3 ) and yielding ≤ 0.883525 via Offner [9]). We also note two
    sharper elementary baselines for the diagonal case ℓ = k = 3: deleting every third edge layer
    (mod 3) is Q3 -free and preserves 4 of the 16 copies of C6 in two of every three weight classes
    (giving lim inf δ(Qn , C6 , Q3 ) ≥ 48
                                        8
                                          = 16 = 0.16666), while every edge of Q3 lies in 8 of its 16
    copies of C6 , so any Q3 -free subgraph misses at least one edge per Q3 -subcube and hence
    satisfies δ(Qn , C6 , Q3 ) ≤ 16
                                  8
                                    = 12 for all n ≥ 3.

1.1   Main Results
We sharpen all three problems, improving δ(Qn , C6 , Q3 ) on both sides and lifting the upper
bounds on all three densities to the full Q4 level.

Proposition 1.1 (Improved Lower Bound on δ(Qn , C6 , Q3 )). For every n ≥ 5, the Q3 -free
Alon–Krech–Szabó prefix-suffix parity subgraph GAKS (n) ⊆ Qn satisfies
                                                              n−4
                                N (GAKS (n), C6 )   25                   25     1
                                                                                 
             δ(Qn , C6 , Q3 ) ≥                   ≥     ·      3
                                                                     =       −O   .
                                   N (Qn , C6 )     128        n
                                                               3         128    n

In particular, lim inf n→∞ δ(Qn , C6 , Q3 ) ≥ 128
                                              25
                                                  = 0.1953125, improving the 1/24 lower bound
of [3, Theorem 5] by a factor of 75/16 = 4.6875 and exceeding the mod-3 edge-layer baseline 1/6
by 11/384 (+17.19%).

Theorem 1.2 (Certified Full-Q4 Upper Bounds). Subject to the three finite exact integer Gram
certificates in certs/ (Section 2.2 and Section 3), for every integer n ≥ 4,

                                           K12      4n − 6           K23
                   δ(Qn , T, H) ≤ λ0 +         +               K02 +     ,                        (1)
                                          n − 2 (n − 2)(n − 3)       n−3

with exact rational constants (and K01 = 0 in all three certificates):



                                                 2
```

---

## Page 3

```text
Table 1: Summary of generalized hypercube Turán bounds (asymptotic as n → ∞).
    Density            Prior Bounds           New Certified Bounds           Gain / Improvement
    δ(Qn , C6 , C4 )   [1/32, 0.06875] [3]    [1/32, 0.060694436875]         −0.008056 (−11.72% vs. BL)
    δ(Qn , C4 , Q3 )   [1/3, 2/3] [3]         [1/3, 0.461101405625]          −0.205565 (−30.83%, breaks 1/2)
    δ(Qn , C6 , Q3 )   [1/24, 1/2]† [3]       [25/128, 0.34123356]           LB 4.69× (> 1/6); UB −31.75% vs. 1/2
    † Theorem 5 of [3] gives [1/24, 1 − α log(3)/24]; elementary baselines for ℓ = k = 3 are 1/6 (mod-3 layers) and 1/2

                                                   (single-edge deletion).


(a) For (T, H) = (C6 , C4 ):
                                         97,111,099                      607   1
                             λ0 =                    = 0.060694436875 <       < ,
                                       1,600,000,000                    10000  16
      with K12 = 41,634,725/108 , K02 = 8,194/108 , K23 = 15,444,655/108 .
 (b) For (T, H) = (C4 , Q3 ):
                                        737,762,249                     4612   1
                                λ0 =                 = 0.461101405625 <       < ,
                                       1,600,000,000                    10000  2
      with K12 = 142,198,245/108 , K02 = 3,485,705/108 , K23 = 76,183,094/108 .
 (c) For (T, H) = (C6 , Q3 ):
                                          8,530,839                 3413   7
                                  λ0 =               = 0.34123356 <       < ,
                                          25,000,000                10000  20
      with K12 = 150,027,730/108 , K02 = 354,557/108 , K23 = 65,716,674/108 .
Corollary 1.3 (Explicit Finite-n Thresholds (Lean 4 Verified)). The explicit bound (1) yields:
 (i) δ(Qn , C6 , C4 ) < 0.1625 for all n ≥ 8, < 0.06875 (Balogh–Lidický) for all n ≥ 74, and
     < 1/16 = 0.0625 for all n ≥ 319;
(ii) δ(Qn , C4 , Q3 ) < 2/3 (ABOT Theorem 1) for all n ≥ 14 and < 1/2 for all n ≥ 63;
(iii) δ(Qn , C6 , Q3 ) < 1/2 for all n ≥ 17 and < 7/20 = 0.35 for all n ≥ 251.


2     Lower-Bound Construction and Full-Q4 Flag-Algebra Archi-
      tecture
2.1     Proof of Proposition 1.1: Exact 25/128 Lower Bound for δ(Qn , C6 , Q3 )
Recall the Alon–Krech–Szabó [1] prefix-suffix edge-deletion rule on Qn : orient each edge along
coordinate b ∈ {0, . . . , n − 1} by its lower endpoint u ∈ {0, 1}n (with ub = 0), and delete edge
(u, u ⊕ eb ) if and only if both its prefix Hamming weight r<b ur and its suffix Hamming weight
                                                            P

  r>b ur are even. Let GAKS (n) ⊆ Qn be the remaining subgraph.
P

Proof of Proposition 1.1. Every copy of C6 in Qn flips at least 3 distinct coordinates (a Q2 has
only 4 vertices) and flips each used coordinate an even number of times (≥ 2), so every C6 spans
a unique Q3 -subcube, and every Q3 contains exactly z3,3 = 16 copies of C6 . Fix a Q3 -subcube
C ⊆ Qn on coordinates 0 ≤ i < j < k ≤ n − 1 and external bit vector z ∈ {0, 1}n−3 . The
induced subgraph GAKS (n)[C] depends solely on the four external segment parities
      p0 =          zr mod 2,    p1 =            zr mod 2,       p2 =           zr mod 2,    p3 =         zr mod 2.
              X                           X                              X                          X

              r<i                        i<r<j                          j<r<k                       r>k

Specifically, for an edge of C along local direction d ∈ {0, 1, 2} with local fixed bits (a, b) ∈ {0, 1}2 ,
the edge is kept iff:

                                                             3
```

---

## Page 4

```text
• d = 0: ¬(p0 = 0 ∧ p1 ⊕ a ⊕ p2 ⊕ b ⊕ p3 = 0);
• d = 1: ¬(p0 ⊕ a ⊕ p1 = 0 ∧ p2 ⊕ b ⊕ p3 = 0);
• d = 2: ¬(p0 ⊕ a ⊕ p1 ⊕ b ⊕ p2 = 0 ∧ p3 = 0).

Exhaustive checking over all 16 parity vectors (p0 , p1 , p2 , p3 ) ∈ {0, 1}4 (formally verified in Lean 4
by aks_all_16_sectors_q3_free) confirms that every sector deletes at least one edge of C,
so GAKS (n) is Q3 -free. Moreover, counting how many of the 16 copies of C6 in C have all 6
edges kept across the 16 sectors yields an exact total of 50 surviving copies out of 16 × 16 = 256
(formally verified in Lean 4 by q3C6Masks_all_valid_and_distinct and aks_preserves_50_
of_256_c6s).
      Now observe that whenever the coordinate triple (i, j, k) is interior—meaning i ≥ 1, j − i ≥ 2,
k − j ≥ 2, and k ≤ n − 2—all four external index intervals {r < i}, {i < r < j}, {j < r < k},
{r > k} are non-empty. Consequently, as z ranges uniformly over {0, 1}n−3 , the parity quadruple
(p0 , p1 , p2 , p3 ) is exactly uniform on {0, 1}4 , so the 2n−3 copies of Q3 on (i, j, k) preserve exactly
 256 = 128 of their C6 ’s. Mapping        (i, j, k) 7→ (i − 1, j − 2, k − 3) bijects interior triples onto
 50        25
  {0,...,n−5}                      n−4
                , giving exactly 3 interior triples out of n3 total triples. Since non-interior triples
                                                                  
        3
contribute ≥ 0 copies of C6 , we obtain N (GAKS (n), C6 )/N (Qn , C6 ) ≥ 128      25 n−4
                                                                                       3 / 3 .
                                                                                          n


2.2    Bit-Level Specification, Invariance, and Exact Arithmetic
We encode an edge subgraph of Qd (d ∈ {2, 3, 4}) by indexing edges e = (v, v⊕2b ) (0 ≤ v < 2d , 0 ≤
b < d, (v ≫ b)&1 = 0) in lexicographical order of (v, b) (4, 12, 32 edges for d = 2, 3, 4). A subgraph
H ⊆ Qd is stored as the |E(Qd )|-bit integer mask c = e∈E(H) 2idx(e) . An automorphism
                                                                      P

σ = (mask, π) ∈ Aut(Qd ) acts on vertices by σ(v) = mask ⊕ d−1             i=0 ((v ≫ π(i)) & 1) 2 , inducing
                                                                                                     i
                                                                        P

a permutation of edge indices.
    For d = 3, the Q3 -free masks (4,095 masks, excluding 4,095) partition into 143 orbits under
Aut(Q3 ) (order 48, verified by Burnside: 6,864/48 = 143), while the C4 -free masks (2,902 masks
avoiding all 6 C4 -masks) partition into 99 orbits (Burnside: 4,752/48 = 99). Each orbit is
canonically represented by its minimum integer mask crep , indexed 0, . . . , NC − 1 in increasing
order, defining cid on valid Q3 -masks. For d = 2, the 16 edge masks form 6 Aut(Q2 )-orbits with
representatives τ0 , . . . , τ5 = 0, 1, 3, 6, 7, 15 and stabilizers Stab(τt ) of orders 8, 2, 2, 4, 2, 8 (τ5 = 15
is forbidden for C4 -free).
    Every copy of C4 in Qn lies in n − 2 copies of Q3 (uniformly), and every copy of C6 in Qn
lies in a unique copy of Q3 . Hence for any subgraph G ⊆ Qn , letting F be a uniformly random
Q3 -subcube of Qn ,

                N (G, C4 )        N (F, C4 )               N (G, C6 )        N (F, C6 )
                                                                                           
                             = EF            ,                          = EF            .
                N (Qn , C4 )          6                    N (Qn , C6 )         16

Strictly Aut(Q3 )-Invariant Q3 -Level Blocks. On a valid Q3 -coloring H, the architecture
allows the (0, 1) edge-pair block (dimension 2; vacuous with Q01 = 0, K01 = 0 in all three
certificates) and the two (1, 2) edge-rooted Q2 -pair blocks for t ∈ {0, 1} (dimension 8). For
                                                                       ̸ cB ; for (1, 2, t), we sum over all
(0, 1), we sum over all 8 · 3 · 2 = 48 triples (v0 , cA , cB ) with cA =
8 · 3 · 2 = 48 quadruples (v0 , cS , cA , cB ) with cS , cA , cB distinct and edge (v0 , v0 ⊕ ecS ) having
color t, reading the 3 extra edges of the Q2 along cA (resp. cB ) in fixed bit order (v0 , v0 ⊕ ecA ),
(v0 ⊕ ecS , v0 ⊕ ecS ⊕ ecA ), (v0 ⊕ ecA , v0 ⊕ ecS ⊕ ecA ). Every PSD matrix is stored as an exact
integer Gram factor Rb ∈ Zrb ×nf at scale S = 104 (D = S 2 = 108 , Qb = D−1 Rb⊤ Rb ⪰ 0).
Symmetrizing 12 (Q[a, b] + Q[b, a]) gives common denominator L3 = 2 · 48 = 96 (divisible by both
6 and 16). Because Aut(Q3 ) acts bijectively on the 48-element summation sets, the resulting




                                                       4
```

---

## Page 5

```text
Q3 -level potential
                         N (H, T )     1
         B3 (H) :=                  +                                  b [fA , fB ] + Qb [fB , fA ]
                                                    X              X
                                                                      Qint             int          
                         N (Q3 , T ) 96 D b∈{(0,1),(1,2,0),(1,2,1)} ω

is strictly Aut(Q3 )-invariant with exact numerator B3num (cid(H)) ∈ Z over L3 D = 9.6 × 109 .

Strictly Aut(Q4 )-Invariant (0, 2) Vertex-Rooted Q2 -Pair Block and Per-Facet Envelope.
On a Q4 -coloring H, let Ω0,2 be the set of all 16 · 12 · 2 = 384 triples (v0 , cA , cB ) where
v0 ∈ {0, . . . , 15}, cA = (a0 , a1 ) is an ordered pair of distinct coordinates in {0, 1, 2, 3}, and
cB = (b0 , b1 ) is an ordered pair of the remaining two coordinates. Each oriented pair (v0 , c0 , c1 )
reads the 4-bit square index f ∈ {0, . . . , n02 − 1} (n02 = 15 for C4 -free; 16 for Q3 -free) on edges
(v0 , v1 ), (v0 , v2 ), (v1 , v3 ), (v2 , v3 ) where v1 = v0 ⊕ ec0 , v2 = v0 ⊕ ec1 , v3 = v1 ⊕ ec1 . With Gram
matrix Q02 = D−1 R02         ⊤R
                                  02 ⪰ 0, the (0, 2) contribution 768 D
                                                                       1 P
                                                                            Ω0,2 (Q02 [fA , fB ] + Q02 [fB , fA ]) is
                                                                                    int             int

strictly Aut(Q4 )-invariant (since Aut(Q4 ) acts bijectively on Ω0,2 ) with denominator L4 D =
768D = 7.68 × 1010 .
      For Case-2 colorings, the certificate supplies an unrestricted integer vector w02                 int ∈ Zn02

satisfying 2Q02 [a, b] ≤ w02 [a] + w02 [b] for all a ≤ b. Because each of the 192 oriented squares
                   int              int         int

(v0 , cA ) in Q4 lies in exactly 2 of the 8 Q3 -facets (and each Q3 -facet contains 48 oriented squares),
we obtain the exact per-facet bound
                1                               1 X                    1
                              Q02 [fA , fB ] ≤             w02 [fA ] =                W02 (F ),                  (2)
                       X                                                     X
               384 (v ,c ,c )                  192 (v ,c )             8 F facet of H
                     0   A   B                           0   A


where W02 (F ) := 48  1
                          (v0 ,cA )⊂F w02 [fA ] has numerator W02 (cid(F )) ∈ Z over L3 D = 96D.
                                                                num
                             P

Setting B3env (F ) := B3 (F ) + W02 (F ) absorbs the entire (0, 2) block into the facet potentials on
Case-2 colorings.

Strictly Aut(Q4 )-Invariant Q2 → Q3 Blocks on Q4 . Extending the Q4 Two-Tier Opposite-
Face Pigeonhole architecture of [8], partition the NC Q3 -classes into three disjoint tiers Sflag ⊔
Smid ⊔ Out and define the enumerated tier Senum := Sflag ⊔ Smid (with |Sflag | = 30, |Smid | = 10,
|Senum | = 40 for (C6 , C4 ); and |Sflag | = 34, |Smid | = 6, |Senum | = 40 for (C4 , Q3 ) and (C6 , Q3 )).
For each Q2 -type τt , let Wt be the set of 8-bit wing masks extending τt to a valid Q3 -mask in
Sflag , where bits 0–3 encode the 4 edges of the parallel Q2 in the same edge order as τt and bits
                                                                           (2)
4–7 encode the 4 rung edges (v, v ⊕ e2 ) for v = 0, 1, 2, 3; we set Qt := 0 whenever |Wt | ≤ 1.
In Q4 , each of the 24 subcubes C ∼       = Q2 lies in a unique unordered pair {C ∪ A, C ∪ B} of
intersecting Q3 -facets (with mC , mA , mB read in matching Q2 vertex order transported along
the two complementary directions ecA , ecB ). Choosing any ϕ ∈ Aut(Q2 ) mapping mC 7→ τt (so
t = t(C) is the unique Aut(Q2 )-orbit of mC ) and averaging the symmetrized Gram matrix over
Stab(τt ) defines
         (2)                           1           X  (2)                        (2)
                                                                                                    
       Qt [wA , wB ] :=                                    Qt [σ(wA ), σ(wB )] + Qt [σ(wB ), σ(wA )] .
                                 2 | Stab(τt )| σ∈Stab(τ )
                                                     t


Because any two choices ϕ, ϕ′ ∈ Aut(Q2 ) with ϕ(mC ) = ϕ′ (mC ) = τt differ by ϕ′ ϕ−1 ∈ Stab(τt )
      (2)                                            (2)
and Qt is symmetric in (wA , wB ), the value Qt(C) [ϕ(mA ), ϕ(mB )] is independent of both the
choice of ϕ and the ordering of {A, B}. Since Aut(Q4 ) permutes the 24 copies of Q2 bijectively
and 24 · 2 | Stab(τt )| | 384 | 768 = L4 , the complete Q4 -level functional
            1                         1 X                   1                               (2)
Ψ(H) :=                    B3 (F ) +       Q02 [fA , fB ] +              1{wA ,wB ∈Wt(C) } Qt(C) [wA , wB ]
                  X                                               X
            8 F facet of H           384 Ω                  24 C⊂H, C ∼
                                                                      =Q
                                             0,2                               2
                                                                                                                 (3)
is strictly Aut(Q4 )-invariant with exact common denominator L4 D = 76,800,000,000.

                                                         5
```

---

## Page 6

```text
Any H-free Q4 -subcube G4 ∈ {0, 1}32
                                            8 Q3 -facets in 4 oppo-
                                           site pairs + (0, 2) block



   Case 1: ∃ opposite pair in Senum                                      Case 2: No opposite pair in Senum
        Stab(c0 )-orbit cover:                                           Pigeonhole: mf + me ≤ 4, k ≥ 4
        1.58–1.79 × 106 reps                                                   W02 + Q2 → Q3 en-
     Exact integer Ψ(G4 ) ≤ λ0                                               velopes ⇒ 15 linear tails



                               Certified Asymptotic Bounds (n → ∞,
                                plus explicit finite-n bounds ∀n ≥ 4):
                                                   607      1
                     lim sup δ(Qn , C6 , C4 ) < 10000   < 16  , lim sup δ(Qn , C4 , Q3 ) <
                              4612        1     25                            3413
                             10000
                                     <    2
                                            ,  128
                                                      ≤  δ(Q n , C6 , Q3 ) < 10000


Figure 1: Full-Q4 Two-Tier Opposite-Face Pigeonhole + (0, 2)-Envelope certification pipeline for
all three generalized hypercube Turán densities.

2.3     Proof of Theorem 1.2
Each certificate supplies an exact rational envelope vector u : Sflag → Q≥0 (stored as integers
over L3 D) such that for every Q2 -type τt and every pair of wing extensions wA , wB ∈ Wt with
                                           (2)
assembled Q3 -classes cA , cB ∈ Sflag , 2 Qt [wA , wB ] ≤ u(cA ) + u(cB ). For any H-free Q4 -coloring
G4 , let mf , me , k ≥ 0 (mf + me + k = 8) denote the number of Q3 -facets of G4 in Sflag , Smid ,
and Out, respectively. Define

             Mout := max B3env (c),             Mmid := max B3env (c),
                          c∈Out                            c∈Smid
                                       mf − 1      
        Mflag (mf ) := max B3env (c) +          u(c)     (mf ∈ {1, 2, 3, 4}),
                        c∈Sflag            6
                        (8 − mf − me ) Mout + mf Mflag (mf ) + me Mmid
      Tail(mf , me ) :=                                                     (mf + me ≤ 4),
                                              8
with 0 · Mflag (0) = 0.

Proof of Theorem 1.2. Let n ≥ 4 and let G ⊆ Qn be an H-free subgraph (H ∈ {C4 , Q3 }).
Averaging Ψ(G4 ) over a uniformly random Q4 -subcube G4 ⊆ Qn proceeds in two parts:
Part (A): Finite-n Flag-Algebra Positivity. The target-density term averages to
p(G, T )/N (Qn , T ). Every PSD Gram matrix Q = D R R ⪰ 0 satisfies |Q[i, j]| ≤
N                                                                 −1 ⊤

  Q[i, i] Q[j, j] ≤ maxr Q[r, r] (and in particular Q[i, j] ≤ maxr Q[r, r], verified in Lean 4
by gram_entry_le_diag_max). For the (0, 1), (1, 2), and (2, 3) one-step families (s ∈ {0, 1, 2}),
expanding ( a fa )⊤ Q( b fb ) ≥ 0 over the n − s external directions (offdiag_one_st
               P         P

ep_lower) and using mutual exclusivity of types at each fixed root yields expectation
     K01
≥ − n−1     K12
          − n−2    K23
                 − n−3 (with K01 = 0, hence Q01 = 0, in all three certificates). For the (0, 2) block
at a fixed vertex v0 ∈ {0, 1}n , expanding ( (i,j)∈[n]2 f(i,j) )⊤ Q02 ( (k,ℓ)∈[n]2 f(k,ℓ) ) ≥ 0 separates
                                             P                         P

n(n − 1)(n − 2)(n − 3) disjoint ordered pairs from n(n − 1)(4n − 6) overlapping ordered pairs, each
bounded above in magnitude by K02 := maxr (Q02 )rr , yielding expectation ≥ − (n−2)(n−3)      4n−6
                                                                                                     K02 .
Hence
                                  N (G, T )     K12          4n − 6                K23
                 EG4 [Ψ(G4 )] ≥             −       −                    K02 −           .
                                 N (Qn , T ) n − 2 (n − 2)(n − 3)                n−3

Part (B): Pointwise Bound Ψ(G4 ) ≤ λ0 . Every H-free Q4 -coloring G4 falls into one of two
exhaustive cases:

                                                       6
```

---

## Page 7

```text
Table 2: Exact certificate parameters (D = 108 , L3 = 96, L4 = 768, L4 D = 7.68 × 1010 ).
Parameter                                              (C6 , C4 )                (C4 , Q3 )                (C6 , Q3 )
Q3 classes (|Sflag |, |Senum |)                     99 (30, 40)               143 (34, 40)              143 (34, 40)
Q2 → Q3 blocks / (0, 2) + Q2 →Q3 env.          5 / 120 + 5,833            6 / 136 + 7,376           6 / 136 + 5,791
Case-1 Q4 reps (valid pairs)             1,792,845 (3,158,544)      1,721,925 (4,132,682)     1,575,193 (4,018,252)
Mout (over 96 · 108 )                              158,320,544              2,468,175,784             1,455,029,132
max Case-2 tail at (mf , me ) = (4, 0)        0.0606905054 . . .         0.4610973279 . . .        0.3412265823 . . .
max Case-1 = λ0                             97,111,099/1.6·109       737,762,249/1.6·109          8,530,839/2.5·107
JSON size (bytes)                                       34,471                     42,630                    35,882


• Case 1 (G4 contains an opposite pair of Q3 -facets both in Senum ): Swapping the coordinate
  of that opposite pair to coordinate 3, flipping bit 3 if needed so cid(F30 ) ≤ cid(F31 ), mapping
  F30 to its canonical representative c0 via Aut(Q3 ) applied simultaneously to F30 , F31 , and
  the 8 bridge edges, and reducing (F31 , bridge) modulo StabAut(Q3 ) (c0 ) preserves H-freeness
  and maps every Case-1 coloring to a unique canonical representative in the Stab(c0 )-orbit
  cover (where bridge masks creating a forbidden C4 or Q3 in any of the 6 crossing Q3 -facets
  are excluded). By Aut(Q4 )-invariance of Ψ, exact integer evaluation over all 1,792,845 /
  1,721,925 / 1,575,193 representatives confirms maxCase 1 Ψ(G4 ) = λ0 in all three certificates.
• Case 2 (no opposite pair of Q3 -facets lies in Senum ): Partitioning the 8 Q3 -facets into 4
  opposite pairs, each pair contains at most one facet in Senum , so by opposite-face pigeonhole
  (pigeonhole_q4_opposite_facets) we have mf + me ≤ 4 and k = 8 − mf− me ≥ 4.
  Moreover, no two distinct facets in Sflag can be opposite, so every one of the m2f unordered
  pairs of distinct Sflag facets intersects in a unique Q2 -subcube. Combining the (0, 2) per-facet
                           (2)                                                        u(F )+u(F )       u(F )+u(F )
    envelope (2) with 2 Qt [wA , wB ] ≤ u(cA ) + u(cB ) and summing 241
                                                                         ·    i
                                                                                2
                                                                                    j
                                                                                      =     i
                                                                                              48
                                                                                                   j


    over all m2f pairs (pairwise_envelope_reduction_q4) gives Ψ(G4 ) ≤ Tail(mf , me ). Exact
    verification (both in Python and in Lean 4 across all 15×3 = 45 tails) confirms Tail(mf , me ) ≤
    λ0 (strictly below λ0 in all three certificates, achieving its maximum at (mf , me ) = (4, 0),
    where k = 4).
Combining Parts (A) and (B) proves (1). Corollary 1.3 follows by monotonicity of the right-hand
side of (1) for n ≥ 4 (finiteUB_antitone) and exact rational checks in Lean 4.


3     Certificate Parameters and Dual Verification
All certificates, scripts, and Lean 4 proofs are publicly available under the MIT license at https:
//github.com/lluiseriksson/hypercube-generalized-turan-q4. Table 2 summarizes the
exact integer parameters of all three certificates (D = 108 , L3 = 96, L4 = 768).

Certificate SHA-256 Digests:
• cert_c6_in_c4free.json: 9c36434b002d18eecbfbb3c7fab0a244779dcbb15795aeda8933
  df8969d4b62b
• cert_c4_in_q3free.json: 691dac230fc8e13572095d925bbe132022b8522548514a4ce7d9
  009fdf86ccf4
• cert_c6_in_q3free.json: 29796ab1b48650619b20c93b1de68414c4d77ee7f4741d2734e8
  4d4da75e313d

3.1    Dual AST-Audited Zero-Float Python Verification
Both scripts perform a built-in Python AST audit forbidding any float literal, float()/round()
call, true division /, or non-stdlib import:

                                                      7
```

---

## Page 8

```text
1. Primary verifier (verify/verify_zero_float.py): Reconstructs all Q3 classes, Gram
               b = Rb Rb , diagonal maxima (K01 , K12 , K02 , K23 ), (0, 2) and Q2 → Q3 integer
   matrices Qint      ⊤

   envelopes, all 15 Case-2 tails, and evaluates all 5,089,963 combined Case-1 Q4 representatives
   across the three certificates in exact integer arithmetic.
2. Independent cross-checker (verify/verify_cross_and_invariance.py): Indepen-
   dently verifies Burnside orbit counts (143 and 99), lower-bound constructions on Q5 and Q6 ,
   50/50 random Aut(Q3 ) invariance checks on B3 and W02 , 50/50 random Aut(Q4 ) invariance
   checks on Ψ, 150/150 random dense Case-2 Q4 colorings per certificate, and non-circular
   brute-force orbit completeness confirming zero omitted valid Case-1 pairs across all three
   certificates.

3.2    Lean 4.31.0 Formalization and Explicit Trust Boundary
The Lean 4.31.0 library HypercubeGenTuran (CheckAxioms.lean: 23 theorems, zero sorry, zero
native_decide, strictly standard axioms propext, Classical.choice, Quot.sound) formalizes:

• HypercubeGenTuran/Basic.lean: gram_psd, gram_entry_le_diag_max, avg_le_of_poin
  twise, offdiag_one_step_lower, pigeonhole_q4_opposite_facets, pairwise_envelop
  e_reduction_q4, and the complete finite-sector proof of Proposition 1.1 (aks_all_16_sect
  ors_q3_free, q3C6Masks_all_valid_and_distinct, aks_preserves_50_of_256_c6s, ak
  s_c6_lower_bound_beats_abot_one_24).
• HypercubeGenTuran/Certificates.lean: finiteUB_antitone, all 45 Case-2 tail inequali-
  ties across the three certificates, all headline rational bounds, and all 7 finite-n threshold
  theorems of Corollary 1.3.

Explicit trust boundary: Lean 4 formally verifies Proposition 1.1’s sector count, the abstract
algebraic/pigeonhole lemmas, and the exact rational arithmetic on the certificate summary
constants. The (0, 2) overlapping-pair count, Case-1 orbit reduction, and invariance proofs
are verified on paper, while the exhaustive integer scans over the 5.09 × 106 combined Case-1
representatives, 19,392 total integer envelopes, class maxima, and diagonal constants are certified
outside the Lean kernel by the two AST-audited zero-float pure-stdlib Python scripts.


4     Open Problems
Open Problem 4.1 (Exact Asymptotic Value of δ(Qn , C6 , C4 )). Our bound narrows the
asymptotic density limn→∞ δ(Qn , C6 , C4 ) (if it exists; more generally its lim inf and lim sup)
to [1/32, 0.060695]. Does limn→∞ δ(Qn , C6 , C4 ) = 1/32, or is there a C4 -free subgraph of Qn
preserving strictly more than 1/32 of all C6 ’s (for instance via a non-periodic or higher-dimensional
construction)?

Open Problem 4.2 (Closing the Gap for δ(Qn , C4 , Q3 )). We proved that the asymptotic
density satisfies 1/3 ≤ lim inf δ(Qn , C4 , Q3 ) ≤ lim sup δ(Qn , C4 , Q3 ) ≤ 0.461102, breaking 1/2.
Can a construction surpass the mod-3 edge-layer density 1/3 (for example by combining Alon–
Krech–Szabó parity with layer periodicity), or is limn→∞ δ(Qn , C4 , Q3 ) = 1/3?

Open Problem 4.3 (Exact Asymptotic Value of δ(Qn , C6 , Q3 )). Proposition 1.1 and Theo-
rem 1.2(c) narrow the asymptotic density to the interval [25/128, 0.341234] (that is, 25/128 ≤
lim inf δ(Qn , C6 , Q3 ) and lim sup δ(Qn , C6 , Q3 ) ≤ 0.341234). Can the upper bound be pushed
below 1/3 via larger tiers (|Sflag |, |Senum |) or Q5 -level blocks, and does any Q3 -free coloring beat
25/128?




                                                   8
```

---

## Page 9

```text
References
 [1] N. Alon, A. Krech, and T. Szabó, Turán’s theorem in the hypercube, SIAM J. Discrete Math.
     21 (2007), no. 1, 66–72.

 [2] N. Alon and C. Shikhelman, Many T copies in H-free graphs, J. Combin. Theory Ser. B
     121 (2016), 146–172.

 [3] M. Axenovich, L. Benz, D. Offner, and C. Tompkins, Generalized Turán densities in the
     hypercube, Discrete Math. 346 (2023), no. 2, 113238, arXiv:2201.04598.

 [4] R. Baber, Turán densities of hypercubes, arXiv:1201.3587 (2012).

 [5] J. Balogh, P. Hu, B. Lidický, and H. Liu, Upper bounds on the size of 4- and 6-cycle-free
     subgraphs of the hypercube, European J. Combin. 35 (2014), 75–85.

 [6] F. R. K. Chung, Subgraphs of a hypercube containing no small even cycles, J. Graph Theory
     16 (1992), no. 3, 273–286.

 [7] D. Conlon, An extremal theorem in the hypercube, Electron. J. Combin. 17 (2010), #R111.

 [8] L. Eriksson, Certified Q4 -Level Flag-Algebra Bound for the Alon–Krech–Szabó Conjec-
     ture: c(Q3 ) > 1699/10000 > 1/6 (πe (Q3 ) < 5/6) via Two-Tier Pigeonhole Reduction,
     AIRR.SCIENCE Preprint ARR-2026-2YJS5QEPRK8QBVG8 (2026).

 [9] D. Offner, Some Turán type results on the hypercube, Discrete Math. 309 (2009), no. 9,
     2905–2912.

[10] A. A. Razborov, Flag algebras, J. Symbolic Logic 72 (2007), no. 4, 1239–1282.




                                              9
```
