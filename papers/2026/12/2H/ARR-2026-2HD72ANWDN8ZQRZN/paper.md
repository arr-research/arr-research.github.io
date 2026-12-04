# Six-Crown Certified Full-Q5 Flag-Algebra Bounds and Hamming-Code Blowup Lower Bounds for All Six Remaining Open d in {3, 4} Hypercube Statistics Constants

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-2HD72ANWDN8ZQRZN v1 [Combinatorics] 4 Dec 2026


                                                                          Six-Crown Certified Full-Q5 Flag-Algebra Bounds and
                                                                            Hamming-Code Blowup Lower Bounds for All Six
                                                                             Remaining Open d ∈ {3, 4} Hypercube Statistics
                                                                                               Constants
                                                                                                                          Lluis Eriksson
                                                                                                           Independent Researcher, Östersund, Sweden
                                                                                                                    editor@airr.science

                                                                                                                          December 2026


                                                                                                                              Abstract
                                                                                   For integers d ≥ 1 and 0 ≤ s ≤ 2d , the hypercube statistics constant λ(d, s) of Alon,
                                                                              Axenovich, and Goldwasser (arXiv:2410.20498, 2024) is the limiting maximum fraction of
                                                                              d-dimensional subcubes of Qn = {0, 1}n containing exactly s vertices of a subset S ⊆ V (Qn )
                                                                              as n → ∞. By complement symmetry λ(d, s) = λ(d, 2d − s) and the exact characterization
                                                                              λ(d, s) = 1 ⇐⇒ s ∈ {0, 2d−1 , 2d }, the nontrivial cases for d ≤ 4 are s ∈ [1, 2d−1 − 1].
                                                                              Bodnár and Pikhurko (arXiv:2503.03408v3, 2025) resolved λ(3, 2) = 8/9, λ(4, 4) = 26/27, and
                                                                              λ(4, 2) = 264/343 via Q4 -level flag algebras, leaving eight open cases for d ≤ 4: (2, 1), (3, 1),
                                                                              (3, 3), (4, 1), (4, 3), (4, 5), (4, 6), and (4, 7). Having established certified full-Q5 upper bounds for
                                                                              (2, 1) and (3, 1) in companion work (ARR-2026-3GVWFBGJHR8XS93W), we here complete a certified
                                                                              full-Q5 sweep across all six remaining open d ∈ {3, 4} constants, combining compact exact
                                                                              integer Gram certificates with two new explicit Hamming-code blowup lower bounds:
                                                                              1. Six new certified full-Q5 upper bounds (improving every Q4 numerical bound in Table 1
                                                                                  of [4]): λ(3, 3) ≤ 12,500,000
                                                                                                         8,422,139
                                                                                                                     = 0.67377112 < 27 40 (closing 59.56% of the gap from 0.6842325
                                                                                  to 2/3); λ(4, 1) ≤ 50,000,000 = 0.59954606 < 35 (from 0.6025329); λ(4, 3) ≤ 100,000,000
                                                                                                           29,977,303                                                        63,133,623
                                                                                                                                                                                          =
                                                                                  0.63133623 < 25 (improving 0.6812635 by +0.04993); λ(4, 5) ≤ 10,000,000 = 0.68930130 < 100
                                                                                                    16                                                     6,893,013                     69

                                                                                  (closing 47.33% of the gap from 0.7096421 to 2/3); λ(4, 6) ≤ 100,000,000
                                                                                                                                                        85,089,103
                                                                                                                                                                     = 0.85089103 < 1000851

                                                                                  (from 0.8540599); and λ(4, 7) ≤ 25,000,000 = 0.71246092 < 200 (improving 0.7270395 by
                                                                                                                            17,811,523                   143

                                                                                  +0.01458).
                                                                              2. Two new explicit Hamming-code blowup lower bounds: A 3-coset (7, 4)-Hamming-code
                                                                                  blowup gives λ(4, 6) ≥ 264    343 ≈ 0.76967930 (beating the general Alon–Axenovich–Goldwasser
                                                                                  c(4, 1) = 315512  ≈  0.61523438     bound by +0.15444), and a full-rank (15, 11)-Hamming-code
                                                                                  blowup gives λ(4, s) ≥ 1,125    448
                                                                                                                       = 0.39822222 . . . for every s ∈ {1, 3, 5, 7} (beating c(4, 0) =
                                                                                    315
                                                                                   1,024 ≈  0.30761719    by  +0.09060   and improving the best Z3 × Z3 lower bound 7/18 for λ(4, 3)).
                                                                              Every upper bound carries an explicit finite-n error envelope U + E(n) valid for every n ≥ 5, with
                                                                              envelope-sharp crossover thresholds (n ≥ 285 for (4, 3), n ≥ 1,140 for (4, 5), n ≥ 1,728 for (4, 7),
                                                                              n ≥ 2,518 for (3, 3), n ≥ 3,013 for (4, 1), and n ≥ 12,983 for (4, 6)). All six exact integer Gram
                                                                              certificates (246.3 KiB combined) are exhaustively verified by a strict-import-whitelisted, zero-
                                                                              float pure-stdlib Python verifier (23.63 s) and independently cross-checked by a separate zero-float
                                                                              pure-stdlib auditor on Burnside counts, lower-bound constructions, exact Q6 identities, Aut(Q5 )
                                                                              invariance, and Case-2 bounds (13.31 s), alongside a 46-theorem Lean 4.31.0 formalization with
                                                                              zero sorry, zero native_decide, and standard axioms only.


                                                                         1    Introduction and Main Results
                                                                         The hypercube statistics problem, introduced by Alon, Axenovich, and Goldwasser [1] as a hypercube
                                                                         counterpart to graph edge-statistics [2, 6] and hypercube inducibility [7], studies the maximum


                                                                                                                                   1
```

---

## Page 2

```text
fraction of d-dimensional subcubes of the n-dimensional hypercube Qn = {0, 1}n that contain a
prescribed number s of vertices from a subset S ⊆ V (Qn ). Formally, let

                        {C ⊆ Qn : C ∼
                                    = Qd , |C ∩ S| = s}
     Λ(n, d, s, S) :=               n n−d              ,         Λ(n, d, s) :=     max Λ(n, d, s, S).
                                    d 2                                           S⊆V (Qn )

By double counting over (n − 1)-subcubes, Λ(n, d, s) is monotone non-increasing in n ≥ d, so the
limit λ(d, s) := limn→∞ Λ(n, d, s) exists. Replacing S by V (Qn ) \ S yields λ(d, s) = λ(d, 2d − s),
and Alon, Axenovich, and Goldwasser [1] proved that λ(d, s) = 1 if and only if s ∈ {0, 2d−1 , 2d },
leaving 1 ≤ s ≤ 2d−1 − 1 as the nontrivial range. For d ≤ 4, there are exactly 11 nontrivial pairs:
(2, 1), (3, 1), (3, 2), (3, 3), and (4, 1), (4, 2), . . . , (4, 7).
     Using Baber’s hypercube flag-algebra framework [3, 8] at level Q4 , Bodnár and Pikhurko [4]
determined three exact values—λ(3, 2) = 8/9, λ(4, 4) = 26/27, and λ(4, 2) = 264/343 (whose
extremal constructions are blowups of the (3, 1)- and (7, 4)-Hamming codes)—and reported numerical
Q4 flag-algebra upper bounds for the seven remaining open pairs with d ∈ {3, 4} in Table 1 of [4]
(alongside Baber’s Q4 bound λ(2, 1) ≤ 24/35). In our companion paper [5], we lifted hypercube flag
algebras to full Q5 via a vertex-count-coupled two-tier opposite-pair Case-2 reduction and certified
             8,463,581
λ(2, 1) ≤ 12,500,000    = 0.67708648 < 21                           29,233,361
                                            31 and λ(3, 1) ≤ 50,000,000 = 0.58466722 < 5 .
                                                                                       3

     In this paper, we complete the full-Q5 certified sweep across all six remaining open d ∈ {3, 4}
hypercube statistics constants—(3, 3), (4, 1), (4, 3), (4, 5), (4, 6), and (4, 7)—and establish two
new explicit Hamming-code blowup lower bounds on the lower side. For any nonnegative constants
(K02 , K12 , K23 , K34 ) and any integer n ≥ 5, define the explicit finite-n diagonal error envelope

                                                    4n − 6           K12   K23   K34
              E(K02 , K12 , K23 , K34 ; n) :=                  K02 +     +     +     .                   (1)
                                                (n − 2)(n − 3)       n−2 n−3 n−4

Theorem 1.1 (Six-Crown Certified Full-Q5 Upper Bounds and Finite-n Envelopes). For every
integer n ≥ 5, the six remaining open d ∈ {3, 4} hypercube statistics functions satisfy the following
exact finite-n and asymptotic upper bounds (where each crossover threshold n0 is sharp for the
displayed certificate envelope U + E(n), meaning U + E(n0 )< τ ≤ U + E(n0 − 1)):
                        8,422,139
1. (3, 3): Λ(n, 3, 3) ≤ 12,500,000    2500 , 10000 , 1250 , 5000 ; n , hence λ(3, 3) ≤ 12,500,000 = 0.67377112 <
                                   +E 2237     1     27467 3751                        8,422,139


   40 < 0.6842325 (closing 59.56% of the gap to 2/3). In particular, Λ(n, 3, 3) < 0.6842325 for all
   27

   n ≥ 2,518 and < 27/40 for all n ≥ 21,408 (envelope-sharp      at n0 − 1).
2. (4, 1): Λ(n, 4, 1) ≤ 29,977,303
                        50,000,000 +E 11991
                                            , 1
                                                 , 8759 3437
                                                       ,
                                      10000 10000 2500 5000  ; n  , hence λ(4, 1) ≤ 29,977,303
                                                                                    50,000,000 = 0.59954606 <

   5 < 0.6025329. In particular, Λ(n, 4, 1) < 0.6025329 for all n ≥ 3,013 and < 3/5 for all
   3

   n ≥ 19,803 (envelope-sharp).                                     
                        63,133,623
3. (4, 3): Λ(n, 4, 3) ≤ 100,000,000 + E 4657 ,  1
                                                   , 16871 18821
                                                          ,
                                         5000 10000 2000 10000   ; n                     63,133,623
                                                                       , hence λ(4, 3) ≤ 100,000,000 =
   0.63133623 < 16  25 < 0.6812635 (an absolute reduction of +0.04993, closing 17.64% of the gap to
   448/1125). In particular, Λ(n, 4, 3) < 0.6812635 for all n ≥ 285 and < 16/25 for all n ≥ 1,625
   (envelope-sharp).                                           
                         6,893,013
4. (4, 5): Λ(n, 4, 5) ≤ 10,000,000 +E 386 ,  1
                                                , 2497 3383
                                                      ,
                                       625 10000 125 5000   ; n                     6,893,013
                                                                  , hence λ(4, 5) ≤ 10,000,000 = 0.68930130 <
   100 < 10 < 0.7096421 (closing 47.33% of the gap to 2/3). In particular, Λ(n, 4, 5) < 0.7096421
   69    7

                                        2,165, and < 69/100 for all n ≥ 33,098 (all envelope-sharp).
   for all n ≥ 1,140, < 7/10 for all n ≥
                         85,089,103
                                         10000 , 10000 , 5000 , 10000 ; n , hence λ(4, 6) ≤ 100,000,000 =
5. (4, 6): Λ(n, 4, 6) ≤ 100,000,000 + E 33863      1    133623 8587                         85,089,103

   0.85089103 < 1000851
                        < 0.8540599. In particular, Λ(n, 4, 6) < 0.8540599 for all n ≥ 12,983 and
   < 851/1000 for all n ≥ 377,434(envelope-sharp). 
6. (4, 7): Λ(n, 4, 7) ≤ 17,811,523                                                17,811,523
                        25,000,000 +E 625 , 0, 10000 , 5000 ; n , hence λ(4, 7) ≤ 25,000,000 = 0.71246092 <
                                      336      226573 1641


   200 < 25 < 0.7270395 (an absolute reduction of +0.01458). In particular, Λ(n, 4, 7) < 0.7270395
   143   18

   for all n ≥ 1,728, < 18/25 for all n ≥ 3,338, and < 143/200 for all n ≥ 9,903 (all envelope-sharp).

Theorem 1.2 (Explicit Hamming-Code Blowup Lower Bounds). 1. Three-coset (7, 4)-Hamming-
  code blowup for (4, 6): Partitioning [n] into 7 balanced parts indexed by F32 \ {0} and selecting

                                                      2
```

---

## Page 3

```text
all vertices whose syndrome lies in any 3-element subset T ⊆ F32 yields

                                           74 − 7 − 7(34 − 3)   1,848   264
                               λ(4, 6) ≥                      =       =     ≈ 0.76967930,
                                                   7 4          2,401   343

   strictly improving the Alon–Axenovich–Goldwasser general bound c(4, 1) = 1516 · 16 · 16 = 512 ≈
                                                                                   14 12     315

   0.61523438 by more than 0.15444.
2. Full-rank (15, 11)-Hamming-code blowup for all odd s ∈ {1, 3, 5, 7}: Partitioning [n] into
   15 balanced parts indexed by F42 \ {0} and selecting all vertices whose syndrome lies in any
   s-element subset T ⊆ F42 yields
                             15 · 14 · 12 · 8   20,160    448
               λ(4, s) ≥                      =        =       = 0.39822222 . . .                        (s ∈ {1, 3, 5, 7}),
                                   154          50,625   1,125

    strictly improving the general bound c(4, 0) = 1,024
                                                    315
                                                         ≈ 0.30761719 by more than 0.09060, and
    improving the optimal Z3 × Z3 product lower bound 7/18 ≈ 0.38888889 for λ(4, 3).


Table 1: Complete status of all eight open d ≤ 4 hypercube statistics constants after [1, 4, 5] and
the present paper (rows 3–8 certified here).
(d, s)    Best Lower Bound        Prior Q4 Bound             Certified Full-Q5 Bound                 Abs. Gain Gap Closed Sharp n0
(2, 1)† 2/3 (Z3 / (3, 1)-Ham.) 24/35 ≈ 0.685714           8,463,581/12,500,000 = 0.67708648          +0.00863      45.30%         1,990
(3, 1)† 1/2 (Z4 layer)            0.61004261              29,233,361/50,000,000 = 0.58466722         +0.02538      23.06%          984
(3, 3)    2/3 (Z3 layer)             0.6842325       8,422,139/12,500,000 = 0.67377112  +0.01046                   59.56%         2,518
(4, 1)    2/5 (Z5 layer)             0.6025329       29,977,303/50,000,000 = 0.59954606 +0.00299                    1.47%         3,013
(4, 3)    448/1125 (Thm. 1.2)        0.6812635      63,133,623/100,000,000 = 0.63133623 +0.04993                   17.64%           285
(4, 5)    2/3 (Z3 layer)             0.7096421       6,893,013/10,000,000 = 0.68930130  +0.02034                   47.33%         1,140
(4, 6)    264/343 (Thm. 1.2)         0.8540599      85,089,103/100,000,000 = 0.85089103 +0.00317                    3.76%         12,983
(4, 7)    2/5 (Z5 layer)             0.7270395       17,811,523/25,000,000 = 0.71246092 +0.01458                    4.46%          1,728
† Certified in companion paper [5]; rows (3, 3) through (4, 7) are the six new certificates established in this work.




             Hamming lower-bound gain (Thm. 1.2)                Open interval             Full-Q5 upper-bound gain (Thm. 1.1)


 (3, 3)                                                                         [0.6667, 0.6738] (prior 0.6842; 59.6% closed)

 (4, 1)                                                          [0.4000, 0.5995] (< 3/5; prior 0.6025)

 (4, 3)                                                                         [0.3982, 0.6313] (prior 0.6813; +0.0499 cut!)

 (4, 5)                                                                                [0.6667, 0.6893] (prior 0.7096; 47.3% closed)

 (4, 6)                  [0.7697, 0.8509] (new LB +0.1544)

 (4, 7)                                                                                  [0.4000, 0.7125] (prior 0.7270; +0.0146 cut)
                                                                                                                        λ(d, s)
                0.35    0.40      0.45     0.50    0.55       0.60       0.65   0.70      0.75    0.80     0.85


Figure 1: Two-sided tightening of the open intervals for all six remaining d ∈ {3, 4} hypercube
statistics constants. Orange bars show the new lower-bound gains from Theorem 1.2 over Alon–
Axenovich–Goldwasser’s c(4, 0) and c(4, 1) bounds; green bars show the certified full-Q5 upper-bound
gains from Theorem 1.1 over Table 1 of Bodnár–Pikhurko [4].



2         Proof of Theorem 1.2: Hamming-Code Blowup Lower Bounds
For an integer r ≥ 2, let Nr := Fr2 \{0} denote the 2r −1 nonzero vectors of Fr2 , which form the parity-
check matrix columns of the binary (2r − 1, 2r − 1 − r)-Hamming code. Partition [n] = u∈Nr Au
                                                                                              F



                                                                     3
```

---

## Page 4

```text
as evenly as possible so that |Au | = (1/(2r − 1) + o(1))n for every u ∈ Nr , and define the linear
syndrome map Φ : Fn2 → Fr2 by
                                                                      

                                  Φ(v) :=                     vj mod 2 u ∈ Fr2 .
                                            X          X
                                                   
                                            u∈Nr       j∈Au

For any target syndrome subset T ⊆ Fr2 , define ST := {v ∈ {0, 1}n : Φ(v) ∈ T }.

Proof of Theorem 1.2. Pick a uniform random 4-subcube C ⊆ Qn with base vertex v 0 ∈ {0, 1}n
and four distinct flip coordinates i1 , i2 , i3 , i4 ∈ [n]; let uk ∈ Nr be the unique bucket containing
ik (k ∈ {1, 2, 3, 4}). As n → ∞, (u1 , u2 , u3 , u4 ) is asymptotically uniform on Nr4 , and the affine
subspace Φ(C) = Φ(v 0 ) + spanF2 {u1 , u2 , u3 , u4 } hits every vector in Φ(C) with uniform multiplicity
24−ρ , where ρ := dimF2 spanF2 {u1 , u2 , u3 , u4 }.

Part 1: (4, 6) via r = 3 (|N3 | = 7). Choose any 3-element subset T ⊆ F32 (e.g. T = {000, 001, 010}).
Whenever ρ = 3, Φ(C) = F32 covers every syndrome in F32 with multiplicity 24−3 = 2, so |C ∩ ST | =
2|T | = 6 deterministically, independently of Φ(v 0 ). Counting 4-tuples in N34 (|N34 | = 74 = 2,401) by
rank:
• ρ = 1: all four uk coincide, giving 7 tuples.
• ρ = 2: the span is one of the 7 two-dimensional subspaces W ⊂ F32 , each containing 3 nonzero
   vectors; excluding the 3 rank-1 tuples in W leaves 34 − 3 = 78 tuples per subspace, hence
   7 × 78 = 546 tuples.
• ρ = 3: the remaining 2,401 − 7 − 546 = 1,848 tuples span F32 .
Thus limn→∞ Λ(n, 4, 6, ST ) = 1,848
                                 2,401 = 343 (note that ρ ∈ {1, 2} forces |C ∩ ST | to be divisible by 4,
                                         264

never 6). In Lean 4, hamming74_three_coset_eq and hamming74_three_coset_beats_aag certify
343 − 512 > 10,000 .
264    315    1,544



Part 2: Odd s ∈ {1, 3, 5, 7} via r = 4 (|N4 | = 15). Choose any s-element subset T ⊆ F42 .
Whenever ρ = 4, (u1 , u2 , u3 , u4 ) is a basis of F42 , so Φ|C : C → F42 is a bijection and |C ∩ST | = |T | = s
deterministically. The number of ordered bases of F42 drawn from N4 is 15 · 14 · 12 · 8 = 20,160
out of 154 = 50,625, giving limn→∞ Λ(n, 4, s, ST ) = 20,160   50,625 = 1,125 (note ρ ≤ 3 forces |C ∩ ST | to be
                                                                        448

even, never odd). In Lean 4, hamming1511_rank4_eq and hamming1511_rank4_beats_aag certify
1,125 − 1,024 > 10,000 and 1,125 > 18 .
 448     315     906         448        7


Remark 2.1 (Layer Lower Bounds for (3, 3), (4, 5), (4, 1), (4, 7)). For completeness, the cyclic layer
constructions S = {v ∈ {0, 1}n : |v| mod m ∈ R} achieve λ(3, 3) ≥ 2/3 and λ(4, 5) ≥ 2/3 via
(m, R) = (3, {0}) (since the binomial layer sizes (1, 3, 3, 1) and (1, 4, 6, 4, 1) modulo 3 yield sums
(2, 3, 3) and (5, 5, 6), respectively), and λ(4, 1) ≥ 2/5 and λ(4, 7) ≥ 2/5 via (m, R) = (5, {0}) and
(5, {0, 2}), respectively (all verified exactly in verify_cross_and_invariance.py).


3    Full-Q5 Flag-Algebra Architecture and Finite-n Error Bounds
We identify V (Qd ) = {0, . . . , 2d − 1} with {0, 1}d via binary expansion and encode H ⊆ V (Qd )
as the 2d -bit integer mask(H) = v∈H 2v . Under Aut(Qd ) ∼                 = (Z2 )d ⋊ Sd , Burnside’s lemma
                                       P

yields |O2 | = 6, |O3 | = 22, and |O4 | = 402 (independently verified in exact integer arithmetic by
verify_cross_and_invariance.py).
    Fix a target (d, s) ∈ {(3, 3), (4, 1), (4, 3), (4, 5), (4, 6), (4, 7)}. For each canonical Q4 -orbit c ∈
{0, . . . , 401} with representative Hc ⊆ V (Q4 ), let fd,s (c) ∈ Q be the fraction of d-subcubes of Q4
having intersection size s with Hc (so f3,3 (c) ∈ {0, 1/8, . . . , 1} and f4,s (c) = 1[|Hc | = s]).




                                                          4
```

---

## Page 5

```text
Level-1 (Q4 blocks, 11 blocks). Using all 11 standard Q4 -level root types (sb , mb , t)—two in
family (0, 2) (nf = 8), three in family (1, 2) (nf = 4), and six in family (2, 3) (nf = 16)—each
represented by an exact integer Gram matrix Qb = Rb⊤ Rb /Dg ⪰ 0 (Dg = 108 ), we define
                                                        11
                                                    1 X
                        B4 (c) := fd,s (c) +               ⟨Qb , Ab (c)⟩            (c ∈ {0, . . . , 401}),           (2)
                                                   384 b=1
                     n ×nf
where Ab (c) ∈ Z≥0
                 f
                             counts the 384 = 16 · P (4, 2mb − sb ) ordered flag frames in Hc .

Level-2 (Q3 → Q4 blocks on Q5 ). Partition {0, . . . , 401} into Sflag ⊆ Senum (|Sflag | ∈ {42, 48},
|Senum | ∈ {80, 90}), Smid := Senum \ Sflag , and Out := {0, . . . , 401} \ Senum . For each active Q3 -
orbit τt (t ∈ {0, . . . , 21}) with representative rt ⊆ Q3 and Sflag -supported wing set Wt := {w ∈
{0, . . . , 255} : canonQ4 (rt | (w ≪ 8)) ∈ Sflag } (|Wt | ≥ 2), attach an exact integer Gram matrix
  (3)         (3)    (3)
Qt = (Rt )⊤ Rt /Dg ⪰ 0 and its stabilizer average
                                      (3)             1                      (3)
                                            :=                           Π⊤
                                                                          σ Qt Πσ ⪰ 0.                                (3)
                                                                 X
                                    Q̄t
                                                 | Stab(τt )| σ∈Stab(τ )
                                                                        t


               (3)
Extending Q̄t        by zero outside Wt × Wt , we define the Aut(Q5 )-invariant test functional on
G5 ⊆ V (Q5 ):
                      1                                 1            (3)
        Ψ(G5 ) :=                  B4 (canonQ4 (F )) +                                                                (4)
                            X                               X                                   
                                                                   Q̄t(C) ω(C, A(C)), ω(C, B(C)) ,
                      10 F ∈F (G )                     40 C∈T (G )
                                5                                           3   5


where F(G5 ) are the 10 Q4 -facets and T3 (G5 ) are the 40 Q3 -subcubes of Q5 .
Lemma 3.1 (Exact Finite-n Flag-Algebra Identity and Diagonal Error Bound). Let n ≥ 5, let S ⊆
V (Qn ), and for each family (sb , mb ) ∈ {(0, 2), (1, 2), (2, 3), (3, 4)} define µsb ,mb := maxt in family maxf Qt [f, f ]
         (3)
(using Q̄t for (3, 4)). If Ksb ,mb ≥ µsb ,mb for all four families and Ψ(G5 ) ≤ U for every G5 ⊆ V (Q5 ),
then

        Λ(n, d, s, S) = EG5 ⊆Qn [Ψ(G5 )] −                       Esb ,mb (n, S) ≤ U + E(K02 , K12 , K23 , K34 ; n).
                                                       X

                                                     (sb ,mb )

Proof. Averaging (4) uniformly over all n5 2n−5 5-subcubes G5 ⊆ Qn decomposes into the target
                                                        

density Λ(n, d, s, S) plus the four disjoint-pair flag expectations Esb ,mb (n, S). For the three one-step
families (mb − sb = 1), each rooted Qsb in Qn has m = n − sb ≥ 2 extensions, and applying PSDness
(offdiag_psd_one_step_lower in Lean 4) to the sum of off-diagonal pairs yields Esb ,mb (n, S) ≥
−µsb ,mb /(n − sb − 1). For family (0, 2), each base vertex v0 ∈ Qn has n(n − 1) ordered 2-subcube
extensions, of which n(n − 1)(n − 2)(n − 3) pairs are coordinate-disjoint and n(n − 1)(4n − 6)
pairs overlap; since the full quadratic form over all n(n − 1) extensions is nonnegative and every
entry satisfies |Qt [fA , fB ]| ≤ µ0,2 by Cauchy–Schwarz (gram_abs_entry_le_diag_max), dividing
by n(n − 1)(n − 2)(n − 3) gives E0,2 (n, S) ≥ − (n−2)(n−3)
                                                         4n−6
                                                                µ0,2 . Combining all four bounds with
E[Ψ(G5 )] ≤ U completes the proof.


4     Vertex-Count-Coupled Two-Tier Case-2 Reduction on Q5
Because Q5 has 232 ≈ 4.29 × 109 subsets and 1,228,158 Aut(Q5 )-orbits, we partition all G5 ⊆ V (Q5 )
into two exhaustive regimes (following [5]):
• Case 1: At least one of the 5 opposite pairs of Q4 -facets {Fa0 , Fa1 } satisfies both canonQ4 (Fa0 ) ∈
   Senum and canonQ4 (Fa1 ) ∈ Senum . By Aut(Q5 )-invariance, every Case-1 configuration is iso-
   morphic to a pair (c0 , c1 ) with c0 canonical, canonQ4 (c1 ) ≥ canonQ4 (c0 ), and c1 taken modulo
   Stab(c0 ). This reduces Case 1 to 66,110–135,783 exact representatives per target (584,382
   combined across all six targets).

                                                                   5
```

---

## Page 6

```text
• Case 2: Every opposite facet pair {Fa0 , Fa1 } (a ∈ {0, 1, 2, 3, 4}) contains at least one facet in Out.
                                                   |S  |
  Attach a nonnegative envelope vector uF ∈ Q≥0flag satisfying the pairwise envelope condition

                               (3)
                         2 Q̄t [i, j] ≤ uF (cid(rt , wi )) + uF (cid(rt , wj ))              ∀ t, ∀ i, j ∈ Wt .                   (5)

Theorem 4.1 (Exact Vertex-Count-Coupled Two-Tier Case-2 Bound). Suppose (5) holds. For every
Case-2 subset G5 ⊆ V (Q5 ) with total vertex count V = |G5 | ∈ {0, . . . , 32}, let mf (0 ≤ mf ≤ 5) be
the number of opposite pairs having one facet in Sflag and one in Out, me be the number having
one in Smid and one in Out, and mo = 5 − mf − me be the number having both facets in Out. Let
Pout := {|c| : c ∈ Out}, Pmid := {|c| : c ∈ Smid }, and Pflag := {|c| : c ∈ Sflag } be the supported
vertex-count sets of the three tiers. Defining

     Mout (p) := max B4 (c)                (p ∈ Pout ),                                         Mmid (p) := max B4 (c)          (p ∈ Pmid ),
                     c∈Out                                                                                       c∈Smid
                      |c|=p                                                                                       |c|=p
                               mf − 1
                                                               
Mflag (mf , p) := max B4 (c) +        uF (c)                         (mf ∈ {1, . . . , 5}, p ∈ Pflag ),
                  c∈Sflag        8
                      |c|=p

and taking maxima only over feasible cardinality pairs (p1 , p2 ) with p1 + p2 = V ,

    Poo (V ) :=      max             Mout (p1 ) + Mout (p2 ) ,           Pmid (V ) :=         max             Mmid (p1 ) + Mout (p2 ) ,
                                                                                                                                    
                  p1 ,p2 ∈Pout                                                          p1 ∈Pmid , p2 ∈Pout
                   p1 +p2 =V                                                                p1 +p2 =V

Pfl (V, mf ) :=           max             Mflag (mf , p1 ) + Mout (p2 )           (mf ∈ {1, . . . , 5})
                                                                            
                  p1 ∈Pflag , p2 ∈Pout
                      p1 +p2 =V

(with any summand whose multiplicity mo , me , or mf is zero omitted, and noting that whenever
mo > 0, me > 0, or mf > 0 for an actual Case-2 configuration G5 , the corresponding feasible pair
set is nonempty because G5 itself witnesses a valid pair (p1 , p2 )), we have
                                              1
                               Ψ(G5 ) ≤         (mo Poo (V ) + me Pmid (V ) + mf Pfl (V, mf )) .                                  (6)
                                             10
Proof. In Case 2, no opposite pair has two facets in Sflag , so the mf facets in Sflag are pairwise
                                                                                      1 (3)
non-opposite and meet in exactly m2f distinct Q3 -subcubes. Every nonzero term 40       Q̄t(C) (ωA , ωB )
                                      

in (4) requires both Q4 -facets containing C to lie in Sflag . Applying (5) to each of the m2f pairs
                                                                                                 

yields
                                                                                                   mf
           1             (3)                       uF (Fi ) + uF (Fj )   1 X mf − 1
                       Q̄t(C) (ωA , ωB ) ≤                             =            uF (Fi )
                X                             X
           40 C∈T (G )                     1≤i<j≤m
                                                            80           10 i=1
                                                                                8
                     3     5                                     f


(formalized in Lean 4 as pairwise_envelope_reduction_q5). Finally, for every coordinate a ∈
{0, 1, 2, 3, 4}, the two opposite facets partition V (Q5 ) so |Fa0 | + |Fa1 | = |G5 | = V (formalized as
opposite_pair_vertex_sum), giving (6).


5     Exact Integer Gram Certificates, Dual Independent Verification,
      and Lean 4.31.0 Formalization
Each of the six SDP solutions was obtained via a vectorized cutting-plane interior-point solver
(CLARABEL) and converted to exact integer Gram factors Rb ∈ Zrb ×nf (Sint = 104 , Dg = 108 ) and
                                             |S   |
exact integer envelopes uF ∈ Z≥0flag /108 satisfying (5) in exact rational arithmetic. All six compact
JSON certificates (252,166 bytes = 246.3 KiB total) and both pure-stdlib verifiers are archived under
the MIT license at https://github.com/lluiseriksson/hypercube-statistics-q5. Tables 2
and 3 provide self-contained audit digests and exact finite-n constants.

                                                                     6
```

---

## Page 7

```text
Table 2: Exact integer Gram certificate audit metadata for all six open d ∈ {3, 4} targets (Dg =
Du = 108 , 11 Q4 -blocks each).
Target (|Sflag |, |Senum |) Q3 blks Case-1 reps Case-2 tuples       max ΨC1   max ΨC2      Certified Bound      Bytes    SHA-256 (16 hex)
(3, 3)       (48, 90)       18       78,807         495         0.67377111    0.67377025 8422139/12500000       41,664   48841a4756a01c2f
(4, 1)       (48, 90)       20      102,106         540         0.59954605    0.59948524 29977303/50000000      23,649   29454aa31284bc65
(4, 3)       (42, 80)       13      105,221         499         0.63133622    0.63129821 63133623/100000000     59,145   a5ab8362bcc3212b
(4, 5)       (42, 80)       15       96,355         465         0.68930126    0.68930129 6893013/10000000       56,359   f15e385262bab133
(4, 6)       (42, 80)       15       66,110         484         0.85089103    0.85085457 85089103/100000000     34,497   cab9280e70cb5312
(4, 7)       (42, 80)       17      135,783         503         0.71245688    0.71246091 17811523/25000000      36,852   dd89291bf8d2264d
Total          —            98      584,382        2,986              —          —                —            252,166          —



Table 3: Exact finite-n diagonal upper-bound constants Ksb ,mb ≥ µsb ,mb and all 14 envelope-sharp
crossover thresholds (each proved sufficient U + E(n) < τ for n ≥ n0 and tight U + E(n0 − 1) ≥ τ
for the displayed certificate envelope in Lean 4.31.0).
    Target       K02        K12          K23              K34                 Sharp Finite-n Thresholds (n ≥ n0 )
    (3, 3)    2237/2500    1/10000 27467/1250   3751/5000         < 0.6842325: 2,518; < 27/40: 21,408
    (4, 1)   11991/10000   1/10000   8759/2500  3437/5000           < 0.6025329: 3,013; < 3/5: 19,803
    (4, 3)    4657/5000    1/10000 16871/2000 18821/10000           < 0.6812635: 285; < 16/25: 1,625
    (4, 5)     386/625     1/10000    2497/125  3383/5000 < 0.7096421: 1,140; < 7/10: 2,165; < 69/100: 33,098
    (4, 6)   33863/10000   1/10000 133623/5000 8587/10000       < 0.8540599: 12,983; < 851/1000: 377,434
    (4, 7)     336/625        0    226573/10000 1641/5000 < 0.7270395: 1,728; < 18/25: 3,338; < 143/200: 9,903



Dual Completely Independent Zero-Float Verification.
1. verify/verify_zero_float.py (23.63 s): passes a strict import-whitelist AST self-audit (per-
   mitting only 8 Python stdlib modules and banning all float literals, float, true-division /,
   time.time(), and dynamic evaluation); enforces index-range and key-uniqueness checks; re-
   constructs all 66 Q4 Gram blocks and 98 stabilizer-averaged Q3 → Q4 Gram blocks in exact
   integer/Fraction arithmetic; verifies all pairwise envelopes (5), all 24 finite-n diagonal bounds
   µ ≤ K, all 584,382 Case-1 orbit representatives, and all 2,986 Case-2 multiset tuples.
2. verify/verify_cross_and_invariance.py (13.31 s): 100% independently implemented with
   zero imports from verify_zero_float.py; runs the same strict whitelist AST audit across
   both scripts; independently verifies Burnside orbit counts on Q2 , Q3 , Q4 (6, 22, 402); exhaustively
   verifies all lower-bound constructions of Theorem 1.2 and the Z3 , Z5 layer constructions; checks the
   exact Q6 flag-algebra identity and all four finite-n lower bounds on a nontrivial Q6 subset for every
   target; verifies 20/20 Aut(Q5 )-invariance checks per target (120/120 total) and 200/200 random
   Case-2 configurations directly against the intermediate Case-2 bound per target (1,200/1,200
   total).

Lean 4.31.0 Formalization and Explicit Trust Boundary. Our Lean 4.31.0 package (Hypercube
StatisticsQ5.lean, Basic.lean, Certificates.lean, CheckAxioms.lean) formalizes 46 theo-
rems with zero sorry, zero admit, zero native_decide, and only the three standard axioms
(propext, Classical.choice, Quot.sound), proving: (a) PSDness and Cauchy–Schwarz entry
bounds for integer Gram matrices; (b) PSD preservation under stabilizer averaging; (c) the exact
one-step finite-n off-diagonal lower bound; (d) the opposite-pair vertex partition and pairwise
Q3 → Q4 envelope algebra on Q5 ; (e) the exact (7, 4)- and (15, 11)-Hamming-code blowup lower-
bound formulas and strict improvements over c(4, 1) and c(4, 0); and (f) monotonicity of E(n), all
six headline rational comparisons and gap-closure inequalities, and all 14 envelope-sharp finite-n
thresholds (proving both U + E(n) < τ for n ≥ n0 and U + E(n0 − 1) ≥ τ for the displayed certificate
envelopes).
    Explicit trust boundary: The heavy finite computations—evaluating the 66 Q4 and 98 Q3 →
Q4 exact integer Gram blocks, the 584,382 Case-1 orbit inequalities, the 2,986 Case-2 multiset
inequalities, and the exact Q4 incidence tables—are certified outside the Lean kernel by the two
independently implemented, strict-whitelist AST-audited zero-float pure-stdlib Python verifiers


                                                                7
```

---

## Page 8

```text
(36.94 s total).


6    Open Problems
Open Problem 6.1 (Exact values of λ(3, 3) and λ(4, 5)). Our full-Q5 certificates close 59.56%
of the gap for λ(3, 3) (to 0.67377112) and 47.33% for λ(4, 5) (to 0.68930130), both approaching
the Z3 -layer lower bound 2/3. Is λ(3, 3) = λ(4, 5) = 2/3 exact, and can a Q6 -level flag-algebra
relaxation certify 2/3 with zero epsilon?

Open Problem 6.2 (Closing the gap on λ(4, 6)). Theorem 1.2 raises the lower bound on λ(4, 6)
to 264/343 ≈ 0.76968, while Theorem 1.1 lowers the upper bound to 0.85089. Does there exist a
binary code or nonlinear blowup achieving λ(4, 6) > 264/343, or is λ(4, 6) = 264/343?

Open Problem 6.3 (Improving odd-s constructions in Q4 ). For (4, 3), (4, 1), and (4, 7), our
certified bounds leave wide intervals [0.39822, 0.63134], [0.40, 0.59955], and [0.40, 0.71246]. Can
non-Hamming blowups or algebraic constructions in Fr2 (r ≥ 5) strictly surpass 448/1125 and 2/5?


References
[1] Noga Alon, Maria Axenovich, and John Goldwasser. On hypercube statistics. arXiv preprint
    arXiv:2410.20498, 2024. https://arxiv.org/abs/2410.20498.

[2] Noga Alon, Dan Hefetz, Michael Krivelevich, and Mykhaylo Tyomkyn. Edge-statistics on large
    graphs. Combinatorics, Probability and Computing, 29(2):163–189, 2020.

[3] Rahil Baber. Turán densities of hypercubes. arXiv preprint arXiv:1201.3587, 2012. https:
    //arxiv.org/abs/1201.3587.

[4] Levente Bodnár and Oleg Pikhurko. Some exact values of the inducibility and statistics
    constants for hypercubes. arXiv preprint arXiv:2503.03408v3, 2025. https://arxiv.org/abs/
    2503.03408.

[5] Lluis Eriksson. Exact resolution of λ(W5 , 3) = 1/3, exponential extremal non-uniqueness,
    and certified full-Q5 bounds for all four remaining open Q2 /Q3 hypercube inducibility and
    statistics problems. AIRR.SCIENCE, 2026. Record ARR-2026-3GVWFBGJHR8XS93W v1,
    https://airr.science/papers/ARR-2026-3GVWFBGJHR8XS93W/.

[6] Jacob Fox and Lisa Sauermann. A completion of the proof of the edge-statistics conjecture.
    Advances in Combinatorics, pages Paper No. 4, 52 pp., 2020.

[7] John Goldwasser and Ryan Hansen. Inducibility in the hypercube. Journal of Graph Theory,
    105(4):501–522, 2024. arXiv:2209.04740.

[8] Alexander A. Razborov. Flag algebras. The Journal of Symbolic Logic, 72(4):1239–1282, 2007.




                                                8
```
