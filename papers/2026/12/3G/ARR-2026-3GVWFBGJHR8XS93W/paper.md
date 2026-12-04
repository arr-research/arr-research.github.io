# Exact Resolution of lambda(W_5, 3) = 1/3, Exponential Extremal Non-Uniqueness, and Certified Full-Q5 Bounds for All Four Remaining Open Q2/Q3 Hypercube Inducibility and Statistics Problems

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-3GVWFBGJHR8XS93W v1 [Combinatorics] 4 Dec 2026


                                                                         Exact Resolution of λ(W5, 3) = 31 , Exponential Extremal
                                                                         Non-Uniqueness, and Certified Full-Q5 Bounds for All
                                                                          Four Remaining Open Q2/Q3 Hypercube Inducibility
                                                                                        and Statistics Problems
                                                                                                                        Lluis Eriksson
                                                                                                         Independent Researcher, Östersund, Sweden
                                                                                                                  editor@airr.science

                                                                                                                       December 2026


                                                                                                                            Abstract
                                                                                  For a subset S ⊆ V (Qn ) of the n-dimensional hypercube and a vertex configuration H ⊆
                                                                              V (Qd ), let Λ(n, H, S) be the fraction of d-subcubes C ⊆ Qn for which (C, C ∩ S) =         ∼ (Qd , H),
                                                                              and let λ(H, d) := limn→∞ maxS Λ(n, H, S) denote the hypercube inducibility constant. Up to
                                                                              Aut(Qd ) and complementation, there are 4 equivalence classes in Q2 and 14 in Q3 (including
                                                                              the empty/full class). Following Goldwasser–Hansen (J. Graph Theory 105, 2024) and Bodnár–
                                                                              Pikhurko (arXiv:2503.03408, 2025), 14 of these 18 constants were determined exactly using Q4 -
                                                                              level flag algebras, leaving exactly four open problems: the 3-vertex path W5 = {000, 001, 010} ⊆
                                                                              Q3 , the single vertex Z2 = {(0, 0)} ⊆ Q2 (equivalently the d = 2 hypercube statistics constant
                                                                              λ(2, 1) of Alon–Axenovich–Goldwasser), the single vertex W3 = {000} ⊆ Q3 (= λ(3, 1)), and the
                                                                              single edge W4 = {000, 001} ⊆ Q3 .
                                                                                  We establish a certified full-Q5 flag-algebra framework using a vertex-count-coupled two-tier
                                                                              opposite-pair Case-2 reduction that resolves W5 exactly with zero epsilon and substantially
                                                                              improves the certified upper bounds on all three remaining open cases:
                                                                              1. Exact zero-epsilon resolution of W5 : λ(W5 , 3) = 13 , closing 100% of the gap from the
                                                                                                                                                             2
                                                                                 prior Q4 bound 0.33339832. We discover that W5 admits a 2Θ(n ) super-twisted family
                                                                                 of non-isomorphic asymptotically extremal subsets obtained by independently choosing a
                                                                                 bitmask mk ∈ {0, 1}|A| and shift ck ∈ Z3 on each active Hamming strip |vB | ∈ {3k, 3k + 1} of
                                                                                 a balanced bipartition [n] = A ∪ B. Projecting onto the exact rational nullspace of this family
                                                                                 yields 27/27 strictly positive definite reduced blocks (certified via exact rational LDL⊤ ), exact
                                                                                 equality Ψ(G5 ) = 13 on all 66 super-twisted Case-1 Q5 -orbits, and strict stability margins
                                                                                 ≥ 0.00333 on all 40,681 remaining Case-1 orbits and all Case-2 configurations—implying an
                                                                                 asymptotic local support characterization for every extremal sequence.
                                                                              2. Three new certified full-Q5 records: λ(Z2 , 2) = λ(2, 1) ≤ 12,500,000 8,463,581
                                                                                                                                                                  = 0.67708648 < 3121

                                                                                 (closing 45.30% of the gap from 24/35 to 2/3); λ(W3 , 3) = λ(3, 1) ≤ 50,000,000 = 0.58466722 <
                                                                                                                                                           29,233,361


                                                                                  5 (closing 23.06% of the gap from 0.61004261 to 1/2); and λ(W4 , 3) ≤ 20,000,000 = 0.30283835
                                                                                  3                                                                            6,056,767

                                                                                 (closing 22.72% of the gap from 32/105 to 8/27).
                                                                              Every theorem is accompanied by an explicit finite-n upper bound valid for all n ≥ 5, compact
                                                                              exact certificates (226.1 KB total), two AST-audited zero-float pure-stdlib Python verifiers
                                                                              (≈ 15.1 s total), and a 34-theorem Lean 4.31.0 formalization with zero sorry, zero native_decide,
                                                                              and standard axioms only.


                                                                         1    Introduction and Main Results
                                                                         The hypercube inducibility problem, introduced by Goldwasser and Hansen [6] as a hypercube analogue
                                                                         of the classical graph inducibility problem of Pippenger and Golumbic    [7], asks how frequently a
                                                                                                                                       n n−d
                                                                         fixed vertex configuration H ⊆ V (Qd ) can appear across the d 2     d-dimensional subcubes of the
                                                                         n-dimensional hypercube Qn = {0, 1}n . Closely related is the hypercube statistics problem of Alon,

                                                                                                                                1
```

---

## Page 2

```text
Axenovich, and Goldwasser [1] (the hypercube counterpart of graph edge-statistics [2, 5]), which
maximizes the fraction Λ(n, d, s, S) of d-subcubes C ⊆ Qn satisfying |C ∩ S| = s, with asymptotic
limit λ(d, s) := limn→∞ maxS⊆V (Qn ) Λ(n, d, s, S).
     By averaging over subcubes, maxS⊆V (Qn ) Λ(n, H, S) is non-increasing in n ≥ d, so the limit
λ(H, d) := limn→∞ Λ(n, H) exists for every H ⊆ V (Qd ). Because replacing S by V (Qn ) \ S replaces
H by V (Qd ) \ H without changing the inducibility constant, the distinct problems in Q2 and Q3
correspond to complementation classes of Aut(Qd )-orbits: 4 classes in Q2 (from 6 Aut(Q2 )-orbits)
and 14 classes in Q3 (from 22 Aut(Q3 )-orbits).
     Goldwasser and Hansen [6] resolved 3 of the 4 classes in Q2 and 6 of the 14 classes in Q3 , and
established numerical Q4 -level flag-algebra bounds (via Baber’s hypercube flag-algebra framework [3,
8]) on the remaining cases. Bodnár and Pikhurko [4] recently introduced an automated hypercube flag-
algebra solver at level Q4 and obtained exact zero-epsilon proofs for 5 additional Q3 configurations
(together with the statistics constants λ(3, 2), λ(4, 2), and λ(4, 4)). After [6, 4], exactly four
configurations in Q2 and Q3 remained open:
• W5 = {000, 001, 010} ⊆ Q3 (induced 3-vertex path P3 ; conjectured λ(W5 , 3) = 13 , prior Q4 upper
    bound 0.33339832);
• Z2 = {(0, 0)} ⊆ Q2 (single vertex in Q2 , identical to the statistics constant λ(2, 1); conjectured
    2/3, prior Q4 upper bound 24/35 ≈ 0.68571429 from Baber [3], shown strictly non-sharp in [4]);
• W3 = {000} ⊆ Q3 (single vertex in Q3 , identical to λ(3, 1); conjectured 1/2, prior Q4 upper
    bound 0.61004261);
• W4 = {000, 001} ⊆ Q3 (single edge in Q3 ; lower bound 8/27 ≈ 0.29629630, prior Q4 upper bound
    32/105 ≈ 0.30476190).
     All four open problems stall at Q4 -level flag algebras. Lifting hypercube flag algebras from
Q4 to full Q5 presents a steep combinatorial barrier: Q5 has 232 ≈ 4.29 × 109 vertex colorings
and 1,228,158 Aut(Q5 )-orbits, far beyond naive SDP enumeration. In this paper we overcome this
barrier via a vertex-count-coupled two-tier opposite-pair Case-2 reduction on Q5 , reducing the entire
Q5 constraint system to at most 142,160 Stab(c0 )-orbit representatives in Case 1 plus at most 510
finite vertex-count-coupled multiset tuples in Case 2.
Theorem 1.1 (Four-Crown Full-Q5 Theorem). For every integer n ≥ 5, let
                                                   4n − 6           K12   K23   K34
             E(K02 , K12 , K23 , K34 ; n) :=                  K02 +     +     +     .
                                               (n − 2)(n − 3)       n−2 n−3 n−4
Then the following exact asymptotic and explicit finite-n bounds hold for all n ≥ 5:
  (i) Exact zero-epsilon resolution of W5 :
                           1                    1    182029 171 97073 2513
                                                                                        
                λ(W5 , 3) = ,        Λ(n, W5 ) ≤ + E       ,    ,     ,      ;n .
                           3                    3     5000 10000 10000 10000
      In particular, Λ(n, W5 ) < 0.33339832 for all n ≥ 2,394,324.
  (ii) Single vertex in Q2 (Z2 , equivalently λ(2, 1)):
                                         8,463,581                 21   19   68   24
                 λ(Z2 , 2) = λ(2, 1) ≤              = 0.67708648 <    <    <     < ,
                                         12,500,000                31   28   100  35
                                                                  
                        8,463,581
      with Λ(n, Z2 ) ≤ 12,500,000     10000 , 10000 , 5000 , 5000 ; n for all n ≥ 5. In particular,
                                  + E 18547     1     42931 5677

      Λ(n, Z2 ) < 24/35 for all n ≥ 1,990, < 68/100 for all n ≥ 5,887, and < 21/31 for all
      n ≥ 51,496.
 (iii) Single vertex in Q3 (W3 , equivalently λ(3, 1)):
                                         29,233,361                 59  3
                λ(W3 , 3) = λ(3, 1) ≤               = 0.58466722 <     < < 0.61004261,
                                         50,000,000                100  5
                                                                  
      with Λ(n, W3 ) ≤ 29,233,361
                        50,000,000 + E 10000 , 10000 , 2000 , 2500 ; n for all n ≥ 5. In particular,
                                       17939     1     33153 2789

      Λ(n, W3 ) < 0.61004261 for all n ≥ 984 and < 3/5 for all n ≥ 1,626.

                                                     2
```

---

## Page 3

```text
(iv) Single edge in Q3 (W4 ):
                                                 6,056,767                 303    32
                           λ(W4 , 3) ≤                      = 0.30283835 <      <     ,
                                                 20,000,000                1000   105
                                                                                
                        6,056,767
      with Λ(n, W4 ) ≤ 20,000,000      5000 , 10000 , 10000 , 10000 ; n
                                  + E 4969      1     146069 5337
                                                                                     for all n ≥ 5. In particular,
      Λ(n, W4 ) < 32/105 for all n ≥ 9,941.

    A central surprise emerged during exact rounding of the W5 proof: projecting onto the nullspace
of Goldwasser–Hansen’s single product construction SGH = {v : (|vA | mod 3, |vB | mod 3) ∈ {0, 1}2 }
left 47 additional tight Q5 -orbits and blocked strict interiority. Analyzing the dual primal support
revealed a much larger super-twisted extremal family explaining why W5 exhibits massive non-
uniqueness:

Theorem 1.2 (Exponential Super-Twisted Extremal Family for W5 ). Fix a bipartition [n] = A ∪ B
with |A| = a, |B| = b, and a + b = n. For each integer strip index k ∈ {0, 1, . . . , ⌊b/3⌋}, choose an
arbitrary bitmask mk ∈ {0, 1}a and shift ck ∈ Z3 , and define
                                    ⌊b/3⌋
              Stw ({mk , ck }) :=            vA ∈ {0, 1}a : (|vA ⊕ mk | + ck ) mod 3 ∈ {0, 1}
                                     [       

                                    k=0                                                                        (1)
                                                                                           
                                             × vB ∈ {0, 1}b : |vB | ∈ {3k, 3k + 1}
                                                  
                                                                                               .

Then for any sequence of bipartitions with |A|/n → p ∈ (0, 1) and any choice of strip parameters
{mk , ck },
                                                         4           1
                         lim Λ n, W5 , Stw ({mk , ck }) = p(1 − p) ≤ ,
                                                       
                        n→∞                              3           3
                                                                             2
with equality if and only if p = 12 . In particular, there are 2Θ(n ) pairwise non-isomorphic subsets
of Qn achieving W5 -density 13 − o(1), whose union of local Q4 and Case-1 Q5 supports consists of
exactly 21 Aut(Q4 )-orbits and 66 Stab(c0 )-orbits of Q5 .

    Because our exact W5 certificate attains strict slack on every configuration outside those 66 super-
twisted Case-1 orbits, it yields an immediate local structural characterization of all asymptotically
extremal W5 sequences:

Corollary 1.3 (Asymptotic Local Support Characterization for W5 ). Let E66 denote the set of
Q5 -configurations whose Case-1 representative belongs to the 66 super-twisted extremal orbits of
Theorem 1.2 (exhaustive orbit verification confirms that these 66 Stab(c0 )-orbits form a complete
union of 35 Aut(Q5 )-orbits closed under all 5 coordinate splits and facet swaps, so membership in E66
is independent of the witnessing Case-1 coordinate). For every n ≥ 5 and every subset S ⊆ V (Qn ),
the fraction δbad (S) of 5-subcubes C ⊆ Qn with (C, C ∩ S) ∈  / E66 satisfies
                                                 1        1
                                                                                    
                            δbad (S) ≤                      − Λ(n, W5 , S) + EW5 (n) ,
                                             gW5          3

where gW5 = 13 − max(Ψnon-ext , ΨCase-2 ) > 100,000
                                              333
                                                    = 0.00333 is the certified strict gap. In particular,
every sequence Sn ⊆ V (Qn ) with Λ(n, W5 , Sn ) = 3 − o(1) has δbad (Sn ) = o(1) (and o(1) density of
                                                    1

4-subcubes outside the 21 super-twisted Q4 -classes).


2    Bit-Level Encoding and the Super-Twisted Extremal Family
                                                                                   i=0 vi 2 , and encode
We identify V (Qd ) = {0, 1, . . . , 2d − 1} with {0, 1}d via binary expansion v = d−1     i       P

each subset H ⊆ V (Qd ) as the 2d -bit integer mask(H) = v∈H 2v . The automorphism group
                                                                    P

Aut(Qd ) ∼
         = (Z2 )d ⋊ Sd has order 2d d! and acts on subsets by g(v)i = vπ(i) ⊕ µi . By Burnside’s

                                                               3
```

---

## Page 4

```text
Table 1: Master summary of all four remaining open Q2 /Q3 hypercube inducibility and statistics
problems after Goldwasser–Hansen [6] and Bodnár–Pikhurko [4].
 Target Configuration                 Lower    Prior Q4 record              New Full-Q5 Bound                   Gap    Sharp n0
 W5     P3 = {000, 001, 010} ⊆ Q3      1/3     0.33339832               1/3 (EXACT)              100.00% 2,394,324
 Z2     {(0, 0)} ⊆ Q2 (= λ(2, 1))       2/3 24/35 ≈ 0.685714 8,463,581/12,500,000 = 0.67708648 45.30%      1,990
 W3     {000} ⊆ Q3 (= λ(3, 1))         1/2     0.61004261     29,233,361/50,000,000 = 0.58466722 23.06%     984
 W4     {000, 001} ⊆ Q3                8/27 32/105 ≈ 0.304762 6,056,767/20,000,000 = 0.30283835 22.72%     9,941


      (a) Super-Twisted Family Stw ({mk , ck })                         (b) Fraction of Open Gap Closed by Full-Q5

       Strip k = 2 (|vB | ∈ {6, 7}): independent (m2 , c2 )
                                                                            W5      100.00% (EXACT 1/3)
            Zero buffer layer |vB | = 5: identically 0
                                                                            Z2                    45.30% (≤ 0.67709)
  Strip k = 1 (|vB | ∈ {3, 4}): (|vA ⊕ m1 | + c1 ) mod 3 ∈ {0, 1}
                                                                            W3             23.06% (≤ 0.58467)
   Zero buffer layer |vB | = 2: identically 0 (decouples strips)

                                                                            W4             22.72% (≤ 0.30284)
  Strip k = 0 (|vB | ∈ {0, 1}): (|vA ⊕ m0 | + c0 ) mod 3 ∈ {0, 1}
                                                                                                                        %
                                                                               0      25      50       75       100
 Every W5 -bearing Q3 sees ≤ 1 active strip =⇒ dW5 ≡ 31 ;                    Improvement over prior Q4 records toward
     Q5 straddles two strips =⇒ 66 tight Q5 -orbits.                          known lower bounds (1/3, 2/3, 1/2, 8/27).

                                                   2
Figure 1: (a) Mechanism of the 2Θ(n ) super-twisted extremal family for W5 : zero buffer layers
|vB | ≡ 2 (mod 3) decouple distinct strips k for every W5 -bearing 3-subcube (any Q3 hitting two
strips cannot form P3 ), while 5-subcubes can straddle two strips and reveal all 66 tight Case-1 orbits.
(b) Fraction of the remaining gap between the prior Q4 record and known lower bound closed by
our certified full-Q5 bounds.


lemma (independently verified in exact integer arithmetic by verify_cross_and_invariance.py),
the orbit counts are:
                               48                             1,056                        154,368
                     |O2 | =      = 6,           |O3 | =            = 22,        |O4 | =           = 402.
                               8                                48                           384
Under canonical minimum-mask ordering of O3 , the four target configurations are Z2 (popcount
1 in Q2 ), W3 (tid = 1, mask 0x01), W4 (tid = 2, mask 0x03), and W5 (tid = 4, mask 0x07 =
{000, 001, 010}).

Proof of Theorem 1.2. Let [n] = A ∪ B with |A| = a, |B| = b, a/n → p ∈ (0, 1), and let S =
Stw ({mk , ck }) as in (1). Choose a uniform random 3-subcube C ⊆ Qn by picking a base vertex
v 0 ∈ {0, 1}n and three distinct flip coordinates i1 , i2 , i3 ∈ [n]; let nA = |{i1 , i2 , i3 } ∩ A| and
nB = 3 − nA . As n → ∞, the counts (nA , nB ) take values (3, 0), (2, 1), (1, 2), (0, 3) with probabilities
p3 , 3p2 (1 − p), 3p(1 − p)2 , and (1 − p)3 , respectively. Moreover, for a uniform random v 0 , the
residue b0 := |vB   0 | mod 3 is asymptotically uniform on Z , each flip coordinate j ∈ B shifts |v | by
                                                             3                                      B
σj = 1 − 2vj ∈ {+1, −1} independently with probability 1/2, and on each strip k each flip coordinate
              0

j ∈ A shifts |vA ⊕ mk | by τk,j = 1 − 2(vj0 ⊕ (mk )j ) ∈ {+1, −1} while a0,k := (|vA 0 ⊕ m | + c ) mod 3
                                                                                            k    k
is asymptotically uniform on Z3 .
     We evaluate the conditional probability q(nA , nB ) that (C, C ∩ S) ∼  = (Q3 , W5 ) for each split:
• Case (nA , nB ) = (3, 0): |vB | is constant on C. If |vB | ≡ 2 (mod 3), then C ∩ S = ∅. Otherwise
    C lies inside a single strip k, so C ∩ S depends only on (|vA ⊕ mk | + ck ) mod 3. Along any
    3 flip bits in A, the 8 vertices of C partition into four consecutive Hamming-weight layers of
    sizes (1, 3, 3, 1) (relative to the unique vertex minimizing |vA ⊕ mk | on C). Omitting the residue
    2 mod 3 deletes either one size-3 layer (leaving 5 vertices) or both outer size-1 layers (leaving 6
    vertices). Thus |C ∩ S| ∈ {0, 5, 6}, never 3, and q(3, 0) = 0.


                                                                    4
```

---

## Page 5

```text
• Case (nA , nB ) = (0, 3): Now vA is fixed on C, while the 8 vertices of C partition into four
  consecutive |vB |-layers of sizes (1, 3, 3, 1). Modulo 3, the zero buffer residue |vB | ≡ 2 (mod 3)
  hits either (i) one of the two size-3 layers, leaving active layers of sizes (1, 3) in one strip k and
  size 1 in the adjacent strip (active strip vertex counts (4, 1) or (1, 4)), or (ii) both outer size-1
  layers, leaving active layers of sizes (3, 3) inside a single strip (count 6). On each strip k, the
  slice indicator xk := 1[(|vA ⊕ mk | + ck ) mod 3 ∈ {0, 1}] ∈ {0, 1} is constant across C. Therefore,
  for any assignment (xk , xk+1 ) ∈ {0, 1}2 —regardless of any correlation between strip parameters
  (mk , ck ) and (mk+1 , ck+1 )—the cardinality |C ∩ S| lies in {0, 1, 4, 5, 6} and is never 3. Hence
  q(0, 3) = 0 unconditionally.
• Case (nA , nB ) = (2, 1): The single B-coordinate varies |vB | over two consecutive integers
  {r, r + 1}. With limiting probability 1/3, both lie in the same strip {3k, 3k + 1}, so C ∩ S is
  a prism X × Q1 of even cardinality (never 3). With limiting probability 2/3, one of {r, r + 1}
  is 2 (mod 3) (contributing 0 vertices to C ∩ S) and the other lies in a unique active strip k.
  Within that Q2 -face, C ∩ S is isomorphic to P3 (size 3 in Q2 ) precisely when the three layers
  visited by (a0,k , τk,1 , τk,2 ) hit {0, 1} mod 3 three times, which occurs with limiting probability
  2/3 independent of (mk , ck ). Hence q(2, 1) = 23 · 23 = 49 .
• Case (nA , nB ) = (1, 2): The two B-coordinates span three consecutive values {r − 1, r, r + 1}
  of |vB | with layer sizes (1, 2, 1) on the B-projection Q2 . Whenever r ≡ 2 (mod 3) (limiting
  probability 1/3), the middle two vertices of the B-projection are identically 0 (zero buffer layer
  3k + 2), so all active vertices of C ∩ S lie inside the two opposite edges {3k + 1} × Q1 and
  {3k + 3} × Q1 at Hamming distance 2 from each other; hence every connected component of C ∩ S
  has size at most 2, and C ∩ S never contains P3 , regardless of any correlation between (mk , ck )
  and (mk+1 , ck+1 ). Whenever r ̸≡ 2 (mod 3) (limiting probability 2/3), all active B-vertices
  lie in a unique strip k and form a 3-vertex P3 in Q2 ; then the single A-coordinate produces a
  01-edge in strip k with limiting probability 2/3 independent of (mk , ck ), yielding W5 with limiting
  probability 32 · 23 = 49 . Thus q(1, 2) = 49 unconditionally.
Combining all four splits yields
                                                    4               4 4          1
                 lim Λ(n, W5 , S) = 3p2 (1 − p) ·     + 3p(1 − p)2 · = p(1 − p) ≤ ,
                n→∞                                 9               9 3          3
with equality iff p = 12 (formalized in Lean 4 as supertwisted_w5_density_eq_one_third_iff).
    For the cardinality of non-isomorphic extremal sets at a = ⌊n/2⌋ ≥ 3 and b = ⌈n/2⌉: on each
strip k ∈ {0, . . . , K − 1} (K = ⌊b/3⌋ + 1 = Θ(n)), replacing (mk , ck ) by (mk ⊕ 1a , (4 − a − ck ) mod 3)
preserves the vertex slice identically, because |vA ⊕ (mk ⊕ 1a )| = a − |vA ⊕ mk | maps (w + ck ) mod 3 ∈
{0, 1} onto (1 − (w + ck )) mod 3 ∈ {1, 0}. Conversely, for a ≥ 3 no two other pairs (mk , ck ) produce
the same slice (as the 0-layer (|vA ⊕ mk | + ck ) ≡ 2 (mod 3) uniquely determines the unordered
antipodal axis {mk , mk ⊕ 1a } and the residue class modulo 3), giving exactly 3 · 2a−1 distinct slices
                                   2
per strip and (3 · 2a−1 )K = 2Θ(n ) distinct subsets of Qn in (1). Since | Aut(Qn )| = 2n n! = 2O(n log n) ,
                                                                                                          2
the number of pairwise non-isomorphic extremal subsets is at least (3 · 2a−1 )K /| Aut(Qn )| = 2Θ(n ) .
Exhaustive enumeration over all Q4 and Q5 restrictions of (1) (verified by verify_zero_float.py)
shows that the exact support across all choices of {mk , ck } comprises 21 Aut(Q4 )-orbits and 66
Case-1 Stab(c0 )-orbits of Q5 .

Remark 2.1 (Finite-Q6 Boundary Amplification). In finite dimension Q6 (a = b = 3, 160
3-subcubes), the untwisted construction (mk = 0, ck = 0) and the shift-twisted construction
(c1 = 1) each produce 54/160 = 0.3375 copies of W5 , whereas flipping the bitmask on strip
k = 1 (m1 = 111, c1 = 2) amplifies the finite-Q6 count to 63/160 = 0.39375 (verified in
verify_cross_and_invariance.py).


3    Full-Q5 Flag-Algebra Architecture and Finite-n Error Bounds
Fix a target configuration H ∈ {W5 , Z2 , W3 , W4 } and let dH (c) ∈ Q denote the fraction of d-
subcubes of Q4 (with d = 2 for Z2 and d = 3 for W3 , W4 , W5 ) isomorphic to H in the canonical

                                                     5
```

---

## Page 6

```text
Q4 -class c ∈ {0, . . . , 401}. Our full-Q5 certificate combines two levels of positive semidefinite (PSD)
flag-algebra blocks:

Level-1 (Q4 blocks, 11 blocks). We use all 11 standard Q4 -level flag-algebra root types (s, m, t):
• Family (0, 2) (2 blocks, nf = 8): t ∈ {0x0, 0x1};
• Family (1, 2) (3 blocks, nf = 4): t ∈ {0x0, 0x1, 0x3};
• Family (2, 3) (6 blocks, nf = 16): t ∈ {0x0, 0x1, 0x3, 0x6, 0x7, 0xF}.
                                                                 nf ×nf
For each block b = (s, m, t) and each Q4 -orbit c, let Ab (c) ∈ Z≥0     count ordered tuples (v0 , s, a, b)
in Q4 with pairwise disjoint coordinate lists of lengths s, m − s, m − s whose root mask matches t
and whose two flag extensions match (fA , fB ). Because there are exactly 16 · P (4, 2m − s) = 384
such ordered tuples in Q4 for every (s, m) ∈ {(0, 2), (1, 2), (2, 3)} (note P (4, 3) = P (4, 4) = 24),
given PSD matrices Qb ⪰ 0 we define the Q4 -level potential
                                              11
                                          1 X
                      B4 (c) := dH (c) +         ⟨Qb , Ab (c)⟩                             (c ∈ {0, . . . , 401}).         (2)
                                         384 b=1

Level-2 (Q3 → Q4 blocks on Q5 ). Select two nested subsets of Q4 -orbit classes Sflag ⊆ Senum ⊆
{0, . . . , 401}, and partition the 402 classes into Sflag , Smid := Senum \ Sflag , and Out := {0, . . . , 401} \
Senum . For each Q3 -orbit τt (t ∈ {0, . . . , 21}) with canonical representative rt ⊆ Q3 , let

                           Wt := w ∈ {0, . . . , 255} : canonQ4 (rt | (w ≪ 8)) ∈ Sflag
                                    


                                                                                                                     (3)
be the set of Sflag -supported Q4 -wings over rt . Whenever |Wt | ≥ 2, we attach a PSD matrix Qt                           ⪰0
of dimension |Wt | × |Wt | and form its stabilizer average

                                        (3)             1                     (3)
                                              :=                          Π⊤ Q Πσ ⪰ 0,                                     (3)
                                                                   X
                                    Q̄t
                                                   | Stab(τt )| σ∈Stab(τ ) σ t
                                                                           t


where Πσ is the permutation matrix induced by σ ∈ Stab(τt ) on Wt (note Wt is Stab(τt )-invariant
                                                               (3)
because Sflag is a union of Aut(Q4 )-orbits). Extending Q̄t by zero outside Wt × Wt yields a
symmetric PSD matrix on all 256 wings.
    For any subset G5 ⊆ V (Q5 ), let F(G5 ) denote its 10 Q4 -facets and T3 (G5 ) its 40 Q3 -subcubes
(each C ∈ T3 (G5 ) determines a unique pair of parallel Q3 -wings {A(C), B(C)} inside Q5 ). We define
the full-Q5 test functional
                    1                                 1            (3)
        Ψ(G5 ) :=                B4 (canonQ4 (F )) +                                                                       (4)
                          X                               X                                   
                                                                 Q̄t(C) ω(C, A(C)), ω(C, B(C)) ,
                    10 F ∈F (G )                     40 C∈T (G )
                                5                                              3       5


where ω(C, A(C)) is the canonicalized wing of A(C) under an isomorphism sending C to rt(C) .

Proposition 3.1 (Aut(Q4 ) and Aut(Q5 ) Invariance). For every c ∈ {0, . . . , 401}, B4 (c) is indepen-
dent of the choice of orbit representative; for every G5 ⊆ V (Q5 ), Ψ(G5 ) is well-defined (independent
of the choice of isomorphism C → rt(C) ) and Aut(Q5 )-invariant.

Proof. In (2), dH and the incidence sum over all 384 ordered frames (v0 , s, a, b) are invariant under
Aut(Q4 ). In (3), any two isomorphisms ϕ1 , ϕ2 : C → rt(C) differ by σ = ϕ2 ◦ ϕ−1    1 ∈ Stab(τt(C) ),
                     (3)
which preserves Q̄t(C) by averaging over Stab(τt(C) ). Since Aut(Q5 ) permutes F(G5 ) and T3 (G5 )
                                                              (3)
transitively while preserving the symmetry of Q̄t                   in (A(C), B(C)), Ψ(G5 ) is Aut(Q5 )-invariant.

Lemma 3.2 (Exact Finite-n Flag-Algebra Identity and Diagonal Error Bound). Let n ≥ 5, let
S ⊆ V (Qn ), and for each family (s, m) ∈ {(0, 2), (1, 2), (2, 3), (3, 4)} define the maximum diagonal
entry
                                µs,m :=      max         max Qt [f, f ]
                                                       t in family (s,m)           f


                                                                 6
```

---

## Page 7

```text
(3)
(using Q̄t     for family (3, 4)). Then averaging Ψ uniformly over all            n n−5
                                                                                  5 2    5-subcubes G5 ⊆ Qn
satisfies
                  EG5 ⊆Qn [Ψ(G5 )] = Λ(n, H, S) + E02 (S) + E12 (S) + E23 (S) + E34 (S),                (5)
                                                                             µ
where for m − s = 1 (families (1, 2), (2, 3), (3, 4)), Es,m (S) ≥ − n−s−1
                                                                      s,m
                                                                           , and for (0, 2), E02 (S) ≥
− (n−2)(n−3) µ0,2 . Consequently, if Ψ(G5 ) ≤ λ0 for every G5 ⊆ V (Q5 ), then for every n ≥ 5,
     4n−6


                                   Λ(n, H) ≤ λ0 + E(µ02 , µ12 , µ23 , µ34 ; n).

Proof. By linearity of expectation over uniform 5-subcubes of Qn , the 10-facet average of dH equals
Λ(n, H, S). For each Q4 -family (s, m), each ordered disjoint frame (v0 , s, a, b) in Qn uses 2m − s
distinct coordinates, so averaging over Q4 ⊆ Qn weights all 2n P (n, 2m − s) such frames equally.
Conditioning on a root (v0 , s) whose induced mask matches a unique t (at most one t per root):
• For m − s = 1 (families (1, 2), (2, 3) with k = n − s ≥ 2 available extension coordinates, and
                                                                                  (3)
   family (3, 4) where each Q3 has k = n − 3 ≥ 2 wings and E34 averages Q̄t over all k(k − 1)
                                                         (3)
   ordered distinct wing pairs): by PSDness of Qt (or Q̄t ), ka,b=1 Qt [fa , fb ] ≥ 0, so splitting out
                                                              P

   the k diagonal terms a = b (each ≤ µs,m ) and dividing by k(k − 1) gives
                                 1                             kµs,m       µs,m
                                            Qt [fa , fb ] ≥ −          =−
                                       X
                                                                                ,
                              k(k − 1) a̸=b                   k(k − 1)    n−s−1

  formalized directly for any PSD matrix in Lean 4 as offdiag_psd_one_step_lower (combined
                       (3)
  with avg_psd for Q̄t ).
• For (s, m) = (0, 2): at each vertex v0 ∈ Qn , there are N = n(n−1) ordered 2-coordinate extensions
  a and Ndisj = n(n−1)(n−2)(n−3) disjoint pairs (a, b). By PSDness of Qt ⪰ 0, a,b Qt [fa , fb ] ≥
                                                                                  P

  0, and by Cauchy–Schwarz for any PSD matrix (Lean 4: gram_abs_entry_le_diag_max and
  ldlt_congruence_abs_entry_le_diag_max), |Qt [fa , fb ]| ≤ µ02 on all N 2 −Ndisj = n(n−1)(4n−
  6) overlapping pairs. Dividing by Ndisj gives

                       1                            N 2 − Ndisj             4n − 6
                                  Qt [fa , fb ] ≥ −             µ02 = −
                             X
                                                                                       µ02 .
                      Ndisj a∩b=∅                      Ndisj            (n − 2)(n − 3)

Taking expectations over roots completes (5) and yields the finite-n bound.


4    Vertex-Count-Coupled Two-Tier Case-2 Reduction on Q5
Partition all 232 subsets G5 ⊆ V (Q5 ) into two exhaustive regimes with respect to Senum :
• Case 1: G5 possesses at least one coordinate c ∈ {0, 1, 2, 3, 4} whose opposite Q4 -facets Fc0 , Fc1
  both belong to Senum .
• Case 2: Every opposite pair {Fc0 , Fc1 } (c ∈ {0, . . . , 4}) contains at least one facet in Out =
  {0, . . . , 401} \ Senum .
Lemma 4.1 (Case-1 Orbit Completeness). Every Case-1 configuration G5 ⊆ V (Q5 ) is Aut(Q5 )-
equivalent to a pair (c0 , c1 ) with c0 a canonical representative of i0 ∈ Senum , c1 ⊆ V (Q4 ) having
canonQ4 (c1 ) = i1 ∈ Senum with i0 ≤ i1 , and c1 a representative of its StabAut(Q4 ) (c0 )-orbit.
Proof. Permute the witnessing coordinate c to coordinate 4, swap {F40 , F41 } if needed so i0 :=
canonQ4 (F40 ) ≤ canonQ4 (F41 ), apply an element of Aut(Q4 ) simultaneously to both facets to place
F40 in canonical form c0 , and finally apply an element of StabAut(Q4 ) (c0 ) to both facets (fixing c0 )
to place F41 in its chosen Stab(c0 )-orbit representative.

Theorem 4.2 (Vertex-Count-Coupled Two-Tier Case-2 Upper Bound). Suppose nonnegative scalars
{uF (k) ≥ 0 : k ∈ Sflag } satisfy the pairwise envelope
                        (3)
                    2 Q̄t [i, j] ≤ uF (cls(rt , wi )) + uF (cls(rt , wj ))   ∀ t, ∀ i, j ∈ Wt ,         (6)

                                                          7
```

---

## Page 8

```text
where cls(rt , w) = canonQ4 (rt | (w ≪ 8)) ∈ Sflag . Define, for each popcount p ∈ {0, . . . , 16}
(whenever the corresponding class set is nonempty) and mf ∈ {1, . . . , 5}:
                                                                                                     mf − 1
                                                                                                                
Mout (p) := max B4 (c), Mmid (p) := max B4 (c), Mflag (mf , p) := max B4 (c) +                              uF (c) .
                c∈Out                      c∈Smid                                 c∈Sflag              8
                 |c|=p                      |c|=p                                  |c|=p

For each total vertex count V ∈ {0, . . . , 32}, define the vertex-count-coupled opposite-pair maxima

                                  Poo (V ) :=     max       Mout (p1 ) + Mout (p2 ) ,
                                                                                    
                                                p1 +p2 =V

                              Pmid (V ) :=        max       Mmid (p1 ) + Mout (p2 ) ,
                                                                                    
                                                p1 +p2 =V

                          Pflag (V, mf ) :=       max       Mflag (mf , p1 ) + Mout (p2 ) ,
                                                                                            
                                                p1 +p2 =V

over admissible (p1 , p2 ) ∈ {0, . . . , 16}2 . Then every Case-2 configuration G5 ⊆ V (Q5 ) with |G5 | = V
satisfies
                                     1                                                 
                        Ψ(G5 ) ≤          mo Poo (V ) + me Pmid (V ) + mf Pflag (V, mf ) ,               (7)
                                    10
where mf , me , mo (mf + me + mo = 5) are the numbers of opposite facet pairs of G5 of types
(Sflag , Out), (Smid , Out), and (Out, Out), respectively.
Proof. Let G5 be a Case-2 configuration with |G5 | = V . Every opposite pair {Fc0 , Fc1 } has at least
one facet in Out and satisfies |Fc0 | + |Fc1 | = V (formalized as opposite_pair_vertex_sum), so
each of the 5 opposite pairs falls into exactly one of the three types (Sflag , Out), (Smid , Out), or
(Out, Out), with counts mf + me + mo = 5. In particular, G5 has exactly mf facets in Sflag , and no
two of them are opposite.
    Now consider the Q3 → Q4 sum in (4). A Q3 -subcube C ∈ T3 (G5 ) contributes a nonzero term
 1 (3)
 40 t(C) only if both Q4 -facets containing C (namely C ∪ A(C) and C ∪ B(C)) lie in Sflag . Two
   Q̄
distinct non-opposite  facets of Q5 intersect in a unique Q3 -subcube C ∈ T3 (G5 ). Thus there are
          mf 
exactly 2 potentially active Q3 -subcubes, one for each unordered pair {Fi , Fj } of Sflag -facets.
Applying (6) to each pair gives
                                                                                                mf
  1            (3)                                   uF (Fi ) + uF (Fj )   1 X mf − 1
                                                                         =            uF (Fi ),
      X                                        X
             Q̄t(C) ω(C, A(C)), ω(C, B(C)) ≤
 40 C∈T (G )                                 1≤i<j≤m
                                                              80           10 i=1 8
        3   5                                                      f


where the final algebraic identity is formalized in Lean 4 as pairwise_envelope_reduction_q5.
                                                                     m −1
Grouping the 10 facets of (4) into the 5 opposite pairs and absorbing f8 uF (Fi ) into each Sflag -facet
produces (7).


5     Exact Zero-Epsilon LDL⊤ Proof of λ(W5 , 3) = 13
Unlike the three strict-improvement targets (Z2 , W3 , W4 ), where integer Gram factors Qb =
Rb⊤ Rb /Dg with Dg = 12,0002 suffice cleanly, proving λ(W5 , 3) = 13 with zero rounding slack requires
every PSD matrix Qb to annihilate the exact flag-algebra nullspace of the entire super-twisted
extremal family while remaining strictly positive definite on its orthogonal complement.

Step 1: Exact rational nullspace of the super-twisted family. We evaluate the exact
rational flag distributions of 297 deterministic and split-mask realizations of (1) spanning all relative
strip shifts (c−1 , c1 , c2 ) ∈ Z33 and relative sign-flip patterns (including both pure flips and half-split
mask flips across adjacent strips). Exact rational row-reduction (rref_nullspace_exact) over Q
produces basis matrices Pb for the orthogonal complement of the extremal span in every block:
• Across all 11 Q4 blocks, the reduced dimensions are [4, 6, 0, 2, 3, 6, 10, 13, 14, 14, 15] (10 active
   blocks, total reduced dimension 87; block (1, 2, 0x0) has reduced dimension 0, i.e., Q(1,2,0) ≡ 0).
                            (4)
    Every entry of every Pb       is a tiny rational with denominator ≤ 2 and magnitude ≤ 2.

                                                            8
```

---

## Page 9

```text
• Across all 17 active Q3 → Q4 blocks (for |Sflag | = 45, |Senum | = 75, containing all 21 super-twisted
  Q4 -classes), the reduced dimensions are [26, 14, 5, 9, 4, 6, 13, 4, 4, 8, 3, 12, 8, 11, 19, 20, 28] (17 active
                                                                        (3)
  blocks, total reduced dimension 194). Every entry of every Pb is an integer in {−1, 0, 1}.

Step 2: Strictly interior SDP. Setting Qb = Pb⊤ Q̃b Pb and fixing λ = 13 , we solve a cutting-plane
SDP maximizing a uniform strict interior margin t > 0 subject to Q̃b ⪰ tI for all 27 active blocks,
Ψ(G5 ) ≤ 13 on the 66 super-twisted Case-1 orbits, Ψ(G5 ) ≤ 31 − t on all 40,681 non-extremal Case-1
orbits, and Case-2 bound ≤ 13 − t. In two cutting-plane iterations (Clarabel), the SDP converges to
a strictly interior optimum with
                                           t∗ = +3.429274 × 10−3 ,
leaving zero spurious zero eigenvalues across all 27 blocks and a 0.34% stability gap on every
non-extremal configuration.

Step 3: Complete-pivoting exact rational projection and LDL⊤ certification. Rounding
every symmetric entry of Q̃b to denominator 104 produces an initial rational vector xinit with
residual |Cxinit − r|∞ ≤ 9.17 × 10−5 on the 66 linear equalities Ψ(G5 ) = 13 (G5 ∈ E66 ). Exact
rational Gaussian elimination with complete pivoting over Q reveals that the 66-equation system
has exact rank 27 (with smallest singular value 0.1359, condition number ≈ 21.2) and 0 inconsistent
rows. Solving for the 27 pivot corrections yields an exact rational perturbation ∆x with ∥∆x∥∞ =
2.056 × 10−4 ≪ t∗ = 3.429 × 10−3 . Exact rational LDL⊤ factorization confirms that all 27/27
reduced matrices Q̃b have strictly positive rational pivots (min D4 = 0.003393, min D3 = 0.003344).
By ldlt_congruence_psd, every Qb = Pb⊤ Q̃b Pb is exact symmetric PSD. Finally, exact big-integer
verification over all 40,747 Case-1 representatives and all 454 Case-2 tuples proves:
• Ψ(G5 ) = 13 identically on all 66/66 super-twisted Case-1 orbits;
• Ψ(G5 ) ≤ 0.3299310969 < 13 − 0.00340223 on all 40,681/40,681 non-extremal Case-1 orbits;
• Case-2 upper bound ≤ 0.3300008842 < 13 − 0.00333244 on all 454/454 admissible (V, mf , me , mo )
   tuples.
This completes the proof of Theorem 1.1(i) and Corollary 1.3.


6    Self-Contained Audit Tables, Verification, and Trust Boundary
All four compact certificates (226.1 KB combined), both AST-audited zero-float pure-stdlib Python
verifiers, and the Lean 4.31.0 formalization are archived under the MIT license at https://github.
com/lluiseriksson/hypercube-inducibility-q5. Tables 2 and 3 provide self-contained audit
metadata.

Dual Zero-Float Verification.
1. verify/verify_zero_float.py (11.95 s total): passes a strict AST self-audit confirming zero
   floating-point literals, zero float calls, zero true-division / operators, zero time.time() calls
   (timing uses integer time.monotonic_ns()), and pure Python stdlib imports; enforces explicit
   uniqueness of all Q4 (s, m, t) block keys and all Q3 tid keys; checks exact rational LDL⊤
   strict positive definiteness (Di > 0) on all 27/27 reduced W5 blocks; reconstructs exact integer
   Gram matrices Rb⊤ Rb /Dg for Z2 , W3 , W4 ; verifies all pairwise envelopes (6), all 326,596 combined
   Case-1 Stab(c0 )-orbit representatives, and all 1,963 combined Case-2 multiset tuples in exact
   integer/rational arithmetic.
2. verify/verify_cross_and_invariance.py (3.15 s total): runs the same strict AST audit on
   both verifiers; independently verifies the Burnside orbit counts on Q2 , Q3 , Q4 (6, 22, 402); verifies
   the exact (nA , nB ) densities (0, 4/9, 4/9, 0) of the super-twisted family (1); checks the exact Q6
   identity (5) and all four finite-n diagonal bounds on a nontrivial Q6 subset for every target;
   verifies 20/20 Aut(Q5 )-invariance checks and 200/200 random Case-2 configurations directly
   against the intermediate Case-2 upper bound (7) for each target (800/800 total).

                                                       9
```

---

## Page 10

```text
Table 2: Exact certificate parameters, SHA-256 digests, Case-1/Case-2 exhaustive verification
counts, and exact rational finite-n diagonal constants (K02 , K12 , K23 , K34 ).
     Metric                             W5 (exact 1/3)                   Z2 = λ(2, 1)           W3 = λ(3, 1)                  W4
     Certificate file              cert_w5_exact_1_3.json    cert_z2_q5.json                 cert_w3_q5.json            cert_w4_q5.json
     Size (bytes)                            80,383                84,383                           34,145                     32,626
     SHA-256 (prefix)                 cdf088ab79bfcc29       5bfd1b6a913e1e05                5c8281f96b8aa17b           89f7708ff6bdfa76
     PSD proof type                  Exact rational LDL⊤    Int. Gram (120002 )             Int. Gram (120002 )        Int. Gram (120002 )
     (|Sflag |, |Senum |, |Out|)          (45, 75, 327)         (52, 92, 310)                   (45, 85, 317)              (45, 85, 317)
     Active Q4 /Q3 blocks              10/17 (27 total)       11/15 (26 total)                11/16 (27 total)           11/17 (28 total)
     Case-1 Stab(c0 )-orbits            40,747 (66 ext.)           142,160                          67,397                     76,292
     Case-2 multiset tuples                    454                   510                             510                        489
     Exact Case-1 max               1/3 (non-ext. 0.329931)    0.6770864767                    0.5846672131               0.3028337467
     Exact Case-2 max                    0.3300008842          0.6770711573                    0.5846631341               0.3028383482
     Headline bound λ0                         1/3           8463581/12500000               29233361/50000000           6056767/20000000
     K02                                 182029/5000            18547/10000                     17939/10000                  4969/5000
     K12                                   171/10000              1/10000                          1/10000                    1/10000
     K23                                 97073/10000             42931/5000                      33153/2000               146069/10000
     K34                                  2513/10000             5677/5000                       2789/2500                  5337/10000
     Verifier runtime                        3.33 s                 3.38 s                          2.16 s                     2.22 s



Table 3: Block-by-block dimensions for the exact zero-epsilon W5 = 1/3 certificate
(cert_w5_exact_1_3.json). Every active reduced block passes exact rational LDL⊤ with all
pivots Di > 0.
 Block group           Active            Full wing dimensions nf                        Reduced dimensions db                Min LDL⊤ pivot
 Q4 (11 specs)          10/11        [8, 8, 4, 4, 4, 16, 16, 16, 16, 16, 16]       [4, 6, 0, 2, 3, 6, 10, 13, 14, 14, 15]      0.003393 > 0
 Q3 → Q4 (17 tids)      17/17            [46, 15, 12, 17, 4, 7, 19, 6, 4,              [26, 14, 5, 9, 4, 6, 13, 4, 4,          0.003344 > 0
                                         10, 6, 12, 10, 11, 22, 20, 28]                 8, 3, 12, 8, 11, 19, 20, 28]



Lean 4.31.0 Formalization and Explicit Trust Boundary. Our Lean 4.31.0 package (Basic.lean,
Certificates.lean, and CheckAxioms.lean, where #print axioms is Lean’s built-in axiom-
inspection command executed in CI) formalizes 34 theorems with zero sorry, zero admit, zero
native_decide, and only the standard axioms (propext, Classical.choice, Quot.sound), prov-
ing: (a) PSDness and Cauchy–Schwarz entry bounds for both integer Gram matrices and exact
rational LDL⊤ nullspace congruences P ⊤ (LDL⊤ )P ; (b) PSD preservation under stabilizer averaging;
(c) the exact one-step finite-n off-diagonal lower bound for any PSD matrix; (d) the opposite-pair
vertex partition and pairwise Q3 → Q4 envelope algebra on Q5 ; (e) the exact super-twisted density
polynomial 43 p(1 − p) ≤ 13 and uniqueness of p = 12 ; and (f) monotonicity of E(n), all four headline
rational comparisons, gap-closure percentages, and all seven sharp finite-n crossover thresholds
(both n ≥ n0 sufficiency and n = n0 − 1 sharpness).
    Explicit trust boundary: The heavy finite computations—evaluating the 27 exact rational LDL⊤
factorizations, the 326,596 Case-1 orbit inequalities, the 1,963 Case-2 multiset inequalities, and the
exact Q4 incidence tables—are certified outside the Lean kernel by the two AST-audited zero-float
pure-stdlib Python verifiers (15.1 s total).


7    Open Problems
With λ(W5 , 3) = 13 now resolved, exactly three Q2 /Q3 hypercube inducibility constants remain
open: Z2 = λ(2, 1), W3 = λ(3, 1), and W4 . We leave three concrete problems for future work:

Open Problem 7.1 (Resolving λ(2, 1) = 23 ). Our full-Q5 certificate closes 45.30% of the gap from
24/35 to 2/3, reaching λ(2, 1) ≤ 0.67708648. Does the Q6 -level flag-algebra relaxation reach 2/3
exactly, or does λ(2, 1) require a non-flag stability or entropy argument?

Open Problem 7.2 (Global Edit-Distance Stability for W5 ). Corollary 1.3 proves that every
asymptotically extremal W5 sequence has o(1) density of 5-subcubes outside the 66 super-twisted
Case-1 orbits. Can this local Q5 stability be upgraded to a global structural stability theorem

                                                                         10
```

---

## Page 11

```text
showing that every extremal sequence is o(2n )-close in Hamming edit distance to some member of
the super-twisted family (1)?

Open Problem 7.3 (Full-Q5 Bounds for Open d = 4 Hypercube Statistics). Alon, Axenovich, and
Goldwasser [1] and Bodnár–Pikhurko [4] leave open the d = 4 hypercube statistics constants λ(4, s)
for s ∈ {1, 3, 5, 6, 7}. Extending our vertex-count-coupled two-tier Case-2 reduction to Q4 -objectives
on Q5 directly attacks all five constants.


References
[1] Noga Alon, Maria Axenovich, and John Goldwasser. On hypercube statistics. arXiv:2410.20498
    [math.CO], 2024.

[2] Noga Alon, Dan Hefetz, Michael Krivelevich, and Mykhaylo Tyomkyn. Edge-statistics on large
    graphs. Combinatorics, Probability and Computing, 29(2):163–189, 2020.

[3] Rahil Baber. Turán densities of hypercubes. arXiv:1201.3587 [math.CO], 2012.

[4] Levente Bodnár and Oleg Pikhurko. Some exact values of the inducibility and statistics constants
    for hypercubes. arXiv:2503.03408v3 [math.CO], 2025.

[5] Jacob Fox and Lisa Sauermann. A completion of the proof of the edge-statistics conjecture.
    Advances in Combinatorics, pages Paper No. 4, 52 pp., 2020.

[6] John Goldwasser and Ryan Hansen. Inducibility in the hypercube. Journal of Graph Theory,
    105(4):501–522, 2024. arXiv:2209.04740.

[7] Nicholas Pippenger and Martin Charles Golumbic. The inducibility of graphs. Journal of
    Combinatorial Theory, Series B, 19(3):189–203, 1975.

[8] Alexander A. Razborov. Flag algebras. The Journal of Symbolic Logic, 72(4):1239–1282, 2007.




                                                  11
```
