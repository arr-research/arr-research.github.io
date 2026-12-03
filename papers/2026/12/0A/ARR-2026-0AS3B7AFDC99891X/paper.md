# A Certified Full-Q_5 Flag-Algebra Bound for the Q_4 Vertex-Turan and Binary Covering Array Density: pi_v(Q_4) < 1701/2000 (gamma_4 > 299/2000) via Two-Tier Opposite-Face Pigeonhole Reduction

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-0AS3B7AFDC99891X v1 [Combinatorics] 3 Dec 2026


                                                                             A Certified Full-Q5 Flag-Algebra Bound for the Q4
                                                                             Vertex-Turán and Binary Covering Array Density:
                                                                               πv (Q4) < 1701/2000 (γ4 > 299/2000) via Two-Tier
                                                                                    Opposite-Face Pigeonhole Reduction
                                                                                                                     Lluis Eriksson
                                                                                                      Independent Researcher, Östersund, Sweden
                                                                                                               editor@airr.science

                                                                                                                     December 2026


                                                                                                                         Abstract
                                                                                  For n ≥ 4, let exv (Qn , Q4 ) denote the maximum cardinality of a vertex subset A ⊆ {0, 1}n
                                                                              containing no 4-dimensional subcube Q4 , and let g(n, 4) = 2n − exv (Qn , Q4 ) be the minimum
                                                                              cardinality of a Q4 -vertex transversal. Equivalently, g(n, 4) = CAN(n − 4, n, 2) is the
                                                                              binary covering array number of strength n − 4 on n factors. Following the disproof of the
                                                                              folklore conjecture γd = 1/(d + 1) for all d ≥ 6 by Ellis, Ivan, and Leader (2024–2025), the
                                                                              dimensions d ∈ {3, 4, 5} remain the only unresolved cases. For d = 4, the Alon–Krech–Szabó
                                                                              analytic lower bound gives γ4 ≥ log2 (6)/64 ≈ 0.040390, while finite covering array tables
                                                                              (CAN(6, 10, 2) ≥ 112) imply γ4 ≥ 7/64 = 0.109375 via subcube averaging; level-Q4 flag
                                                                              algebras alone reach γ4 ≥ 0.137532.
                                                                                  We lift hypercube vertex flag algebras to the full Q5 level without enumerating all Aut(Q5 )-
                                                                              orbits of {0, 1}32 via a Two-Tier Opposite-Face Pigeonhole Reduction across the 401 Q4 -free
                                                                              vertex isomorphism classes, 11 Aut(Q4 )-invariant Q4 -level PSD blocks, 12 Aut(Q5 )-invariant
                                                                              Q3 → Q4 PSD blocks, 21,759 exact integer pairwise envelope inequalities, 21 Case-2 tail
                                                                              inequalities, and 97,181 Case-1 Q5 orbit representatives. Rounding the SDP solution into an
                                                                              exact integer Gram certificate (144,747 bytes) yields the certified rational bounds
                                                                                                           163,283,143                     1701   6
                                                                                              πv (Q4 ) ≤               = 0.8504330364583 <      < ,
                                                                                                           192,000,000                     2000   7

                                                                                               CAN(n − 4, n, 2)    28,716,857                      299   1
                                                                                  γ4 = lim                      ≥             = 0.1495669635416 >      > ,
                                                                                         n→∞        2 n           192,000,000                     2000   7
                                                                              improving on 7/64 by +0.040192 and on the Q4 flag-algebra baseline by +0.012035. We also
                                                                              derive an explicit finite-n lower bound valid for every n ≥ 5, strictly exceeding 7/64 for all
                                                                              n ≥ 122, 1/8 for all n ≥ 196, and 1/7 for all n ≥ 709. Verification is explicitly partitioned
                                                                              into two layers: all exhaustive integer certificate checks (97,181 Case-1 representatives, 21,759
                                                                              envelopes, class maxima, and Aut(Q4 )/ Aut(Q5 ) cross-checks) are executed in exact integer
                                                                              arithmetic by two AST-audited, zero-float pure-stdlib Python scripts (12.6 s and 2.6 s, passing
                                                                              public CI), while 19 abstract algebraic, combinatorial, and exact-rational lemmas (Gram
                                                                              PSD, entry bounds, covering-array equivalence, the γ4 ≤ 1/5 layer construction, opposite-face
                                                                              pigeonhole, pairwise envelope reduction, and arithmetic checks on the 21 tail and finite-n
                                                                              inequalities) are formally proved in Lean 4.31.0 (zero sorry, standard axioms only).


                                                                         1    Introduction and Main Results
                                                                         Let Qn denote the n-dimensional hypercube with vertex set V (Qn ) = {0, 1}n . A d-dimensional
                                                                         subcube (Qd -subcube) of Qn is a set of 2d vertices obtained by fixing n − d coordinates to


                                                                                                                             1
```

---

## Page 2

```text
prescribed bits and allowing the remaining d coordinates to range freely over {0, 1}d . For
fixed d ≥ 1 and n ≥ d, the vertex-Turán number exv (Qn , Qd ) is the maximum size of a subset
A ⊆ {0, 1}n containing no Qd -subcube, and the complementary subcube transversal number is

                                     g(n, d) := 2n − exv (Qn , Qd ),

the minimum cardinality of a set S ⊆ {0, 1}n intersecting every Qd -subcube of Qn . Averaging over
the 2n facets of Qn shows that exv (Qn , Qd )/2n is non-increasing in n (equivalently, g(n, d)/2n is
non-decreasing in n), so the asymptotic limits

                             exv (Qn , Qd )                                    g(n, d)
             πv (Qd ) := lim                ,       γd := 1 − πv (Qd ) = lim
                         n→∞      2n                                       n→∞   2n
exist.

1.1      Exact Equivalence to Binary Covering Arrays
A binary covering array CA(N ; t, k, 2) is an N × k matrix over {0, 1} such that in every
N × t subarray, all 2t binary t-tuples appear at least once as rows; the covering array number
CAN(t, k, 2) is the minimum such N . Viewing the rows of a binary array as a subset S ⊆ {0, 1}n
(with k = n and t = n − d), every choice of n − d columns and a target vector y ∈ {0, 1}n−d
defines a unique Qd -subcube {x ∈ {0, 1}n : x|I = y}. Consequently, S hits every Qd -subcube if
and only if S is a binary covering array of strength n − d:

                       g(n, d) = CAN(n − d, n, 2)           for all n ≥ d ≥ 1.                   (1)

Thus lower bounds on γd and finite-n lower bounds on g(n, d)/2n translate directly into lower
bounds on high-strength binary covering array numbers CAN(n − d, n, 2).

1.2      Background and Prior Bounds for d = 4
Deleting every (d + 1)-th Hamming layer {x ∈ {0, 1}n : i xi ≡ r (mod d + 1)} hits every
                                                                P

Qd -subcube (since the Hamming weights within any Qd span d + 1 consecutive integers), yielding
       1
γd ≤ d+1  for all d ≥ 1. For d = 1 (trivial) and d = 2 (Kostochka [10] and Johnson–Entringer [8]),
equality holds: γ1 = 1/2 and γ2 = 1/3. For decades, it was a folklore conjecture that γd = d+1 1

for every d ≥ 1 (see also Johnson–Talbot [9] and Özkahya–Stanton [11]).
    In a major breakthrough, Ellis, Ivan, and Leader [5] disproved this conjecture for all d ≥ 8,
showing that γd decays exponentially in d, and subsequently extended the strict inequality
       1
γd < d+1   down to d ∈ {6, 7} [6]. This leaves d ∈ {3, 4, 5} as the three remaining unresolved
                                 ?
dimensions for the question γd = d+1  1
                                         .
    Flag algebras were introduced by Razborov [12] and adapted to hypercube Turán problems
by Baber [2] and Balogh–Hu–Lidický–Liu [3]. For d = 3, Baber [2] obtained πv (Q3 ) ≤ 0.76900
(γ3 ≥ 0.23100) at level Q4 , later tightened at level Q5 to πv (Q3 ) ≤ 0.76391978 (γ3 ≥ 0.23608022)
in [7]. For d = 4, Baber [2] did not report a flag-algebra bound, and prior published lower
bounds stood substantially below 1/5:
                                         (d+2)
• Alon–Krech–Szabó (2007) [1]: γd ≥ log22d+2   for all d, giving γ4 ≥ log642 6 = 0.04039003 . . .
• Finite covering array tables [4]: CAN(6, 10, 2) ≥ 112 (while CAN(7, 11, 2) ≤ 242 gives
  g(11, 4)/211 ≤ 121/1024 = 0.1181640625). By monotonicity of g(n, 4)/2n , this implies
  g(n, 4)/2n ≥ 112
               210
                   = 64
                     7
                        = 0.109375 for every n ≥ 10, and hence γ4 ≥ 7/64.
• Level-Q4 flag algebras (baseline computed here): Using all 11 Aut(Q4 )-invariant
  Q4 -level PSD blocks over the 401 Q4 -free isomorphism classes gives πv (Q4 ) ≤ 0.86246802
  (γ4 ≥ 0.13753198).

                                                   2
```

---

## Page 3

```text
Table 1: Comparison of asymptotic lower bounds on γ4 = 1 − πv (Q4 ) = limn→∞ CAN(n −
4, n, 2)/2n .
  Method / Reference              Exact Expression                γ4 Lower Bound      πv (Q4 ) Upper Bound
  Alon–Krech–Szabó (2007) [1]     log2 (6)/64                     0.04039003 . . .    0.95960996 . . .
  CAN(6, 10, 2) ≥ 112 [4]         7/64                            0.10937500          0.89062500
  Q4 flag algebras (baseline)     (floating SDP)                  0.13753198          0.86246802
  Full-Q5 Two-Tier (Thm. 1.1)     28,716,857/192,000,000          0.1495669635416     0.8504330364583
  Modular layer bound (Lean 4)    1/5                             ≤ 0.20000000        ≥ 0.80000000



1.3    Main Results
We state the analytical reduction and the computational certificate evaluation cleanly so that
the exact trust boundary is completely transparent.

Theorem 1.1 (Certified Full-Q5 Bound on πv (Q4 ) and γ4 ). Let
           163,283,143                                              28,716,857
  λ0 :=                = 0.8504330364583,                1 − λ0 =               = 0.1495669635416,
           192,000,000                                              192,000,000
and let
               63,896,115             19,486,990                 141,804,324               56,237,001
      K02 =               ,   K12 =              ,       K23 =               ,     K34 =              .
                   108                    108                        108                       108
Subject to the finite exact integer certificate cert_q4_vertex_q5.json (Section 2.2 and Sec-
tion 4), for every integer n ≥ 5 and every Q4 -free vertex subset A ⊆ {0, 1}n (equivalently, every
binary covering array S = {0, 1}n \ A of strength n − 4),

                       |A|            4n − 6           K12   K23   K34
                           ≤ λ0 +                K02 +     +     +     ,                                  (2)
                        2n        (n − 2)(n − 3)       n−2 n−3 n−4

and equivalently

  CAN(n − 4, n, 2)   g(n, 4)                   4n − 6           K12   K23   K34
                   =         ≥ (1 − λ0 ) −                K02 −     −     −     . (3)
       2 n             2 n                 (n − 2)(n − 3)       n−2 n−3 n−4

Taking n → ∞ gives
                       163,283,143   1701   6                       28,716,857    299    1
          πv (Q4 ) ≤               <      < ,               γ4 ≥                >      > .
                       192,000,000   2000   7                       192,000,000   2000   7

Corollary 1.2 (Explicit Finite-n Covering Array Thresholds). For every n ≥ 10, monotonicity
from CAN(6, 10, 2) ≥ 112 already yields CAN(n − 4, n, 2)/2n ≥ 7/64 = 0.109375. The explicit
bound (3) strictly improves upon this monotone baseline and subsequent rational benchmarks as
follows (all three thresholds formally verified in Lean 4):

 (i) CAN(n − 4, n, 2)/2n > 7/64 = 0.109375 for every n ≥ 122;
(ii) CAN(n − 4, n, 2)/2n > 1/8 = 0.125 for every n ≥ 196; and
(iii) CAN(n − 4, n, 2)/2n > 1/7 = 0.142857 . . . for every n ≥ 709.




                                                     3
```

---

## Page 4

```text
2     Two-Tier Opposite-Face Pigeonhole Flag Algebras on Q5
2.1    Bypassing Full Q5 Orbit Enumeration
The space of vertex colorings of Q5 has size 232 = 4,294,967,296; quotiented by | Aut(Q5 )| =
25 · 5! = 3,840, more than 1.1 × 106 isomorphism classes remain, making a direct dense SDP over
all Q5 orbits cumbersome to certify. However, dense Q4 -free colorings occupy the sparse upper
tail of {0, 1}16 : among the 65,535 valid Q4 -free vertex colorings of Q4 (forming 401 orbits under
Aut(Q4 ), order 24 · 4! = 384), only a small elite subset of classes attains high Q4 -level potential
B4 (F ) near 0.85.
     We partition the 401 Q4 -free isomorphism classes C4 = {0, 1, . . . , 400} into three disjoint tiers
via a nested pair Sflag ⊆ Senum ⊆ C4 :

                        Sflag      ⊔ Smid := Senum \ Sflag ⊔ Out := C4 \ Senum .
                        | {z }       |        {z            }   |       {z        }
                      42 classes           38 classes               321 classes

Here Sflag and Senum are chosen as the top 42 and top 80 classes ranked by minimum slack at the
Q4 -level baseline SDP (explicitly listed in Remark 3.1). Every Q4 -free coloring H of Q5 possesses
10 Q4 -facets organized into 5 opposite (vertex-disjoint) pairs {Fd0 , Fd1 } (d ∈ {0, 1, 2, 3, 4}),
inducing an exhaustive dichotomy:

• Case 1 (Opposite Pair in Senum ): At least one opposite pair {Fd0 , Fd1 } satisfies
  cid(Fd0 ), cid(Fd1 ) ∈ Senum . By Lemma 2.1, every such Q4 -free Q5 -coloring is Aut(Q5 )-
  equivalent to a canonicalized representative (c0 , c1 ) with c0 = rep(cid(c0 )), cid(c0 ) ≤
  cid(c1 ) ∈ Senum , no all-ones cross-Q4 facet, and c1 reduced modulo StabAut(Q4 ) (c0 ). Because
  |Senum | = 80 covers 7,975 of the 65,535 valid Q4 masks, the entire Case-1 universe consists of
  308,324 valid ordered pairs (c0 , c1 ) collapsing into exactly 97,181 orbit representatives.
• Case 2 (No Opposite Pair in Senum ): For every d ∈ {0, 1, 2, 3, 4}, at most one of
  Fd0 , Fd1 lies in Senum . Let mf be the number of facets in Sflag , me the number in Smid , and
  k = 10 − mf − me the number in Out. By Lemma 2.2,

                         mf + me ≤ 5           and          k = 10 − mf − me ≥ 5.                     (4)

    Because Q3 → Q4 flag-algebra blocks are supported exclusively on pairs of intersecting
    Q4 -facets both lying in Sflag , and every two distinct Sflag facets in a Case-2 coloring must
    intersect (no two are opposite), there are exactly m2f active Q3 -intersections. Bounding
    every entry of every Q3 → Q4 PSD matrix by a symmetric facet-additive envelope Q3 (a, b) ≤
     2 (u(Fa ) + u(Fb )) collapses all Case-2 colorings to 21 linear inequalities, one per pair
     1

    (mf , me ) with mf + me ≤ 5.


2.2    Bit-Level Specification, Invariance, and Exact Arithmetic
To ensure exact correspondence between the proofs, the certificate file certs/cert_q4_ve
rtex_q5.json, and independent verifiers, we fix every bit encoding, orientation, canonical
representative, and denominator explicitly.

Vertex Bit Encoding and Canonical Classes. Vertices of Qd are indexed by v ∈
{0, 1, . . . , 2d − 1}, where bit i of v (0 ≤ i < d) is coordinate i. A vertex subset A ⊆ V (Qd )
                                                           d
is encoded as the 2d -bit integer c = v∈A 2v ∈ [0, 22 − 1]. An automorphism σ ∈ Aut(Qd )
                                           P

acts via σ(v) = mask ⊕ i=0 ((v ≫ π(i)) & 1) 2i for mask ∈ {0, . . . , 2d − 1} and π ∈ Sd . For
                             Pd−1

d = 4, the unique forbidden Q4 -containing mask is c = 216 − 1 = 65,535; the remaining
65,535 valid masks partition into 401 orbits under Aut(Q4 ) (confirmed by Burnside’s lemma:


                                                        4
```

---

## Page 5

```text
Any Q4 -free Q5 -subcube H ∈ {0, 1}32
                                       10 Q4 -facets in 5 opposite pairs



    Case 1: ∃ opposite pair in Senum                                      Case 2: No opposite pair in Senum
   Exact Aut(Q5 ) quotient: 97,181 reps                                   Pigeonhole: mf + me ≤ 5, k ≥ 5
    Exact integer Ψ(H) < 0.850432345                                         21 linear tails + 21,759 en-
                                                                               velopes < 0.850433037


                                                                      163,283,143               1701
                          Certified Bound ∀H: Ψ(H) ≤ λ0 =             192,000,000
                                                                                        <       2000

                      =⇒      γ4 =    limn→∞ CAN(n−4,n,2)
                                                 2n
                                                             ≥   28,716,857
                                                                 192,000,000
                                                                               >    299
                                                                                    2000
                                                                                                >      1
                                                                                                       7




Figure 1: Architecture of the Full-Q5 Two-Tier Opposite-Face Pigeonhole certification pipeline
(decimal inequalities rounded outward).


     σ∈Aut(Q4 ) (2
 1 P              cyc(σ) − 1) = 153,984 = 401). Each orbit is represented by its minimum inte-
384                                  384
ger mask crep , indexed 0, . . . , 400 in increasing order of crep , defining cid : {0, . . . , 65,534} →
{0, . . . , 400}. For d = 3, all 256 masks are valid and form 22 orbits under Aut(Q3 ) (order 48),
with minimum-mask representatives τ0 , . . . , τ21 and stabilizers Stab(τt ) ≤ Aut(Q3 ).

Strictly Aut(Q4 )-Invariant Q4 -Level Blocks. We include all three vertex flag-algebra
families fitting inside Q4 , namely (s, m) ∈ {(0, 2), (1, 2), (2, 3)}, where s is the type dimension
and m is the flag dimension (s+2(m−s) ≤ 4). For each s ∈ {0, 1, 2}, the canonical minimum-mask
orbit representatives t of Qs -colorings under Aut(Qs ) are:

     T0 = {0, 1} (2 types),       T1 = {0, 1, 3} (3 types),            T2 = {0, 1, 3, 6, 7, 15} (6 types),
                                                                                    m       s
yielding 2 + 3 + 6 = 11 blocks total, with flag dimensions nf = 22 −2 ∈ {8, 4, 16}.
    For a Q4 -coloring H ∈ {0, . . . , 65,534}, let Ωs,m be the set of all quadruples (v0 , cS , cA , cB )
where v0 ∈ {0, . . . , 15} is a base vertex, cS is an ordered s-tuple of distinct coordinates in
{0, 1, 2, 3}, cA is an ordered (m − s)-tuple of distinct coordinates in {0, 1, 2, 3} \ cS , and cB is
an ordered (m − s)-tuple of distinct coordinates in {0, 1, 2, 3} \ (cS ∪ cA ). Using ordered tuples
for cS , cA , cB gives the uniform cardinality
                                  4!
          |Ωs,m | = 16 ·                  = 384            for all (s, m) ∈ {(0, 2), (1, 2), (2, 3)}.
                            (4 − 2m + s)!

Each quadruple (v0 , cS , cA , cB ) ∈ Ωs,m defines:

                                             r=0 br ecS,r (0 ≤ b < 2 ), with labeled root bitmask
• the labeled root vertices vS (b) := v0 ⊕ s−1                      s
                                                 L
                P2s −1
  maskS (H) := b=0 ((H ≫ vS (b)) & 1) 2 ;  b

• the ordered Qm -vertices vA (b) := v0 ⊕                 br e(cS ∥cA )r and vB (b) := v0 ⊕
                                                Lm−1                                                       Lm−1
                                                   r=0                                                      r=0   br e(cS ∥cB )r
  (0 ≤ b < 2m ); and
• the two (2m − 2s )-bit flag indices fA , fB ∈ {0, . . . , nf − 1} defined by
                    m −1
                   2X                                                   m −1
                                                                       2X
                                                s                                                                    s
          fA :=            (H ≫ vA (j)) & 1 2j−2 ,           fB :=             (H ≫ vB (j)) & 1 2j−2 .
                                                                                                            

                   j=2s                                                 j=2s


For a block (s, m, t) (t ∈ Ts ), a quadruple contributes precisely when its labeled root bitmask
equals the exact canonical integer maskS (H) = t. Notice that Aut(Q4 ) acts bijectively on Ωs,m

                                                      5
```

---

## Page 6

```text
by pushing forward (v0 , cS , cA , cB ): for any σ ∈ Aut(Q4 ), the induced map on Ωs,m preserves
the exact triple (maskS , fA , fB ) between H and σ(H). Consequently, every individual Q4 -level
block is strictly Aut(Q4 )-invariant for every symmetric matrix Qs,m,t ⪰ 0. Moreover, because
the labeled-root condition maskS = t is applied identically over all ordered embeddings (v0 , cS )
in Qn , every Qs -subcube of isomorphism class [t] is counted with multiplicity | StabAut(Qs ) (t)|
on both sides of the averaging identity in Part (A) below.
    Every PSD matrix is stored as an exact integer Gram factor Rb ∈ Zrb ×nf scaled by S = 104 ,
so Qb = D    Rb Rb ⪰ 0 with D = S 2 = 108 . Symmetrizing 12 (Qb [fA , fB ] + Qb [fB , fA ]) gives
           1 ⊤

common denominator L4 = 2 · 384 = 768, so the Q4 -level potential
                                      11
                        popcount(H) X      1
         B4 (H) :=                 +                                  b [fA , fB ] + Qb [fB , fA ]
                                                          X
                                                                     Qint             int            
                             16      b=1
                                         768 D         ω∈Ωsb ,mb
                                                      maskS (H)=tb

depends only on cid(H) and has exact integer numerator B4num (cid(H)) ∈ Z over L4 D =
76,800,000,000, with popcount(H)/16 = (48 D · popcount(H))/(L4 D).

Strictly Aut(Q5 )-Invariant Q3 → Q4 Blocks on Q5 . For each Q3 -orbit representative τt
(t ∈ {0, . . . , 21}), the active wing set is

      Wt :=       w ∈ {0, . . . , 255} : (τt | (w ≪ 8)) ̸= 65,535 and cid(τt | (w ≪ 8)) ∈ Sflag .
              


Exactly 12 types satisfy |Wt | ≥ 2, namely

                          t ∈ {7, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21},
                         τt ∈ {23, 27, 30, 31, 61, 63, 105, 107, 111, 126, 127, 255},
                      |Wt | ∈ {8, 3, 2, 12, 10, 39, 10, 19, 42, 44, 104, 162}
                                                                                  (3)
(listed in matching order), each carrying an integer Gram factor Rt ∈ Zrt ×|Wt | defining
   (3)       (3)   (3)
Qt = D   1
           (Rt )⊤ Rt ⪰ 0. In Q5 , there are 40 triples (C, A, B) consisting of a Q3 -subcube
C (determined by 3 free coordinates and 2 fixed bits on the remaining coordinates cA < cB )
and its two parallel Q3 -wings A = C ⊕ ecA and B = C ⊕ ecB forming the two intersecting
Q4 -facets C ∪ A and C ∪ B. Mapping mC to τt via any ϕ ∈ Aut(Q3 ) transports mA , mB to
                                             (3)
wings wA = ϕ(mA ), wB = ϕ(mB ). Averaging Qt over Stab(τt ),
                        (3)                    1                  (3)
                      Qt [wA , wB ] :=                           Q [σ(wA ), σ(wB )],
                                                          X
                                          | Stab(τt )| σ∈Stab(τ ) t
                                                              t


makes the evaluation independent of the choice of ϕ ∈ Aut(Q3 ) (since any two choices differ by
an element of Stab(τt )) and symmetric in (A, B), so the full Q5 score
                          1                         1 X                        (3)
           Ψ(H) :=                       B4 (F ) +                                  [wA , wB ]           (5)
                                X
                                                             1                Q
                         10 F facet of H           40 (C,A,B) {wA ,wB ∈Wt(C) } t(C)

is strictly Aut(Q5 )-invariant. Because | Stab(τt )| | 48, we have 40 | Stab(τt )| | 1920 |
7680 = 10L4 =: L5 , so Ψ(H) is an exact rational number with common denominator
L5 D = 768,000,000,000 for every Q4 -free Q5 -coloring H.

2.3    Structural Lemmas and Proof of Theorem 1.1
Lemma 2.1 (Case-1 Orbit Completeness). Let H ∈ {0, 1}32 be a Q4 -free coloring of Q5 having
at least one pair of opposite Q4 -facets {Fd0 , Fd1 } both in Senum . Then H is Aut(Q5 )-equivalent
to a mask c0 | (c1 ≪ 16) such that: (i) c0 is the canonical representative crep of some class

                                                      6
```

---

## Page 7

```text
cid0 ∈ Senum ; (ii) c1 ∈ {0, . . . , 65,534} satisfies cid(c1 ) ∈ Senum and cid(c1 ) ≥ cid0 ; (iii) none of
the 8 crossing Q4 -facets of c0 | (c1 ≪ 16) equals 65,535; and (iv) c1 is the canonical representative
of its StabAut(Q4 ) (c0 )-orbit.

Proof. Swap coordinate d with coordinate 4 in Aut(Q5 ), and flip coordinate 4 if cid(Fd0 ) >
cid(Fd1 ), placing the opposite pair on the x4 = 0 and x4 = 1 facets with cid(F40 ) ≤ cid(F41 ).
Choose α ∈ Aut(Q4 ) sending F40 to c0 = crep (cid0 ), and apply α simultaneously on coordinates
{0, 1, 2, 3} to both facets (an element of Aut(Q5 )). Finally, apply an element β ∈ StabAut(Q4 ) (c0 )
to both facets simultaneously to move the x4 = 1 facet to its Stab(c0 )-orbit representative c1
while fixing c0 . Because H is Q4 -free, all 8 crossing Q4 -facets avoid 65,535.

Lemma 2.2 (Opposite-Face Pigeonhole on Q5 ). Let F = {(d, b) : d ∈ {0, . . . , 4}, b ∈ {0, 1}}
index the 10 Q4 -facets of Q5 . If a subset E ⊆ F contains no opposite pair {(d, 0), (d, 1)}, then
|E| ≤ 5 and |F \ E| ≥ 5.

Proof. Each of the 5 disjoint pairs {(d, 0), (d, 1)} contributes at most 1 element to E; formalized
in Lean 4 as pigeonhole_q5_opposite_facets.

    Before proving Theorem 1.1, we define the class-level envelope quantities determined by the
certificate’s non-negative weights u : Sflag → Q≥0 :

             Mout := max B4 (c),                     Mmid := max B4 (c),
                        c∈Out                                              c∈Smid
                                   mf − 1      
      Mflag (mf ) := max B4 (c) +           u(c)      (mf ∈ {1, 2, 3, 4, 5}),
                      c∈Sflag          8
                      (10 − mf − me ) Mout + mf Mflag (mf ) + me Mmid
    Tail(mf , me ) :=                                                         (mf + me ≤ 5),
                                            10
with the convention 0 · Mflag (0) = 0.

Proof of Theorem 1.1. Let n ≥ 5 and let A ⊆ {0, 1}n be any Q4 -free vertex subset. Let H
denote the coloring induced by A on a uniformly random Q5 -subcube of Qn . We verify

                         |A|
  (A)   EH [Ψ(H)] ≥          − ε(n),                 (B)      Ψ(H) ≤ λ0                  for every Q4 -free Q5 -coloring H, (6)
                          2n

where ε(n) := (n−2)(n−3)
                 4n−6
                         K02 + n−2
                               K12
                                   + n−3
                                     K23
                                         + n−4
                                           K34
                                               .
Part (A): Finite-n Flag-Algebra Positivity. By linearity of expectation, the average
    1 P popcount(F )
of 10    F    16       over H equals |A|/2n . Every Gram block Q = D                R R ⪰ 0 satisfies
                                                                                   1 ⊤

Q[i, j] ≤ maxr Q[r, r] for all i, j (since 2Q[i, j] ≤ Q[i, i] + Q[j, j], proved in Lean 4 as gram_entr
y_le_diag_max).

• Block family (0, 2) (2 mutually exclusive vertex colors t ∈ T0 = {0, 1}): Fix a base vertex
  v0 ∈ {0, 1}n of color t. Let f(i,j) ∈ {0, 1}8 denote the flag indicator vector for the ordered
  pair of distinct coordinates (i, j) ∈ [n]2 . Since Q02,t ⪰ 0,
                                                    ⊤                                     
                    0 ≤
                                  X                                        X
                                            f(i,j)        Q02,t                     f(k,ℓ)
                               (i,j)∈[n]2                             (k,ℓ)∈[n]2
                                                ⊤                                                    ⊤
                       =                                                     +
                                  X                                                     X
                                               f(i,j) Q02,t f(k,ℓ)                                  f(i,j) Q02,t f(k,ℓ) .
                           {i,j}∩{k,ℓ}=∅                                           {i,j}∩{k,ℓ}̸=∅


   There are n(n−1)(n−2)(n−3) disjoint ordered pairs and n(n−1) n(n−1)−(n−2)(n−3) =
                                                                                                                            

   n(n − 1)(4n − 6) overlapping ordered pairs (including diagonal and single-coordinate overlaps),



                                                                       7
```

---

## Page 8

```text
each bounded above by K02,t := maxr (Q02,t )rr ≤ K02 . Dividing by n(n − 1)(n − 2)(n − 3)
   gives
                                  ⊤                         4n − 6
                   E{i,j}∩{k,ℓ}=∅ f(i,j) Q02,t f(k,ℓ) ≥ −                K02 .
                                                          (n − 2)(n − 3)
   Because every vertex v0 has a unique color t ∈ {0, 1}, averaging over v0 gives total (0, 2)
   contribution ≥ − (n−2)(n−3)
                       4n−6
                               K02 .
• Block families (s, s + 1) for s ∈ {1, 2, 3}: Fix a labeled embedding θ = (v0 , cS ) of Qs into
  Qn whose root bitmask equals a canonical type t. Let fa be the flag indicator vector for
  external direction a ∈ [n] \ cS (set to 0 for (3, 4) when the resulting Q4 does not lie in Sflag ).
                       ⊤ P
  Expanding              Q b fb ≥ 0 (Lean 4 theorem offdiag_one_step_lower) removes
               P                 
                  a fa
  (n − s) diagonal terms ≤ Ks,s+1,t from (n − s)(n − s − 1) ordered off-diagonal pairs, giving
                                                              Ks,s+1,t
                                  Ea̸=b fa⊤ Qs,s+1,t fb ≥ −
                                                    
                                                                       .
                                                              n−s−1
   For (3, 4), averaging over Stab(τt ) preserves the same bound since σ permutes diagonal
   entries into diagonal entries. Because a fixed labeled embedding θ matches at most one
   canonical bitmask t ∈ Ts (and for (3, 4) a Q3 -subcube belongs to a unique Aut(Q3 )-orbit),
   taking Ks,s+1 := maxt maxr (Qs,s+1,t )rr yields total contribution ≥ − n−2
                                                                          K12   K23
                                                                              − n−3   K34
                                                                                    − n−4 .

Summing the four families establishes (6)(A).
Part (B): Pointwise Bound Ψ(H) ≤ λ0 . Let H be any Q4 -free coloring of Q5 .
• Case 1: By Lemma 2.1 and Aut(Q5 )-invariance of Ψ, H is equivalent to one of the 97,181
  Case-1 orbit representatives. Exhaustive exact integer evaluation in verify_zero_float.py
  confirms
                             653,132,040,480   1,360,691,751
           max Ψ(H) =                        =               = 0.850432344375 < λ0 .
         H∈Case 1            768,000,000,000   1,600,000,000

• Case 2: By Lemma 2.2, H has mf facets in Sflag , me in Smid , and k = 10 − mf − me ≥ 5 in
  Out, with mf + me ≤ 5. Every active Q3 -triple (C, A, B) links two intersecting Sflag facets
  Fi , Fj (i ̸= j), and the certificate satisfies the 21,759 exact integer pairwise envelopes
                            (3)
                         2 Qt [a, b] ≤ u(cid(Fa )) + u(cid(Fb ))          (u ≥ 0).
                                                                    (3)
   Since Stab(τt ) preserves cid(Fa ), the stabilizer average Qt satisfies the same envelope.
                  u(Fi )+u(Fj )   u(Fi )+u(Fj )
   Summing 40 1
                                =               over all m2f unordered pairs of distinct Sflag facets
                                                            
                ·       2               80
   gives (Lean 4 theorem pairwise_envelope_reduction)
                          mf                           me                 k
                   1 X               mf − 1          1 X                1 X
                                                         
            Ψ(H) ≤        B4 (Fi ) +        u(Fi ) +        B4 (Ej ) +        B4 (Oℓ )
                   10 i=1              8             10 j=1            10 ℓ=1
                    ≤ Tail(mf , me ).

   Exact integer verification (both in Python and in Lean 4, theorem all_21_case2_tails_le
   _lambda0) confirms Tail(mf , me ) ≤ λ0 for all 21 pairs (mf , me ) with mf + me ≤ 5, attaining
   equality at (mf , me , k) = (5, 0, 5):
                                        653,132,572,000   163,283,143
                       Tail(5, 0) =                     =             = λ0 .
                                        768,000,000,000   192,000,000

Combining (A) and (B) completes the proof of Theorem 1.1. Corollary 1.2 follows by monotonicity
of ε(n) for n ≥ 5 and exact rational evaluation at n = 122, 196, 709 (formalized in Lean 4).

                                                 8
```

---

## Page 9

```text
Table 2: Exact integer parameters of certs/cert_q4_vertex_q5.json (L4 = 768, L5 = 7680,
D = 108 ).
    Quantity                                 Exact Rational Value          Decimal Expansion
    Mout (321 classes in Out)                53,157,462,176/(768 · 108 )       0.692154455416
    Mmid (38 classes in Smid )               57,695,630,080/(768 · 108 )       0.751245183333
    Mflag (1) (mf = 1)                       70,954,980,768/(768 · 108 )       0.923892978750
    Mflag (5) (mf = 5, worst tail)           77,469,052,224/(768 · 108 )       1.008711617500
    maxH∈Case 1 Ψ(H) (97,181 reps)           1,360,691,751/1,600,000,000       0.850432344375
    max Case-2 tail at (5, 0, 5)             163,283,143/192,000,000          0.8504330364583
    λ0 (certified upper bound on πv (Q4 ))   163,283,143/192,000,000          0.8504330364583
    1 − λ0 (certified lower bound on γ4 )    28,716,857/192,000,000           0.1495669635416


3     Certificate Structure and Exact Numerical Parameters
The exact integer certificate certs/cert_q4_vertex_q5.json (144,747 bytes, SHA-256 0228b4
7408d8494c2d2dd02d4c76ca9478c95ba7c4fbbdb66647a5771e6d91bf) was obtained by solving
the cutting-plane SDP with Clarabel (2 rounds, 2,504 active constraints, 0 violations across
all 97,181 Case-1 representatives) and rounding each PSD block via eigendecomposition to an
integer Gram factor Rb at scale S = 104 (D = 108 ), with 6 minimal integer envelope repairs
across 21,759 inequalities (rounding loss < 1.4 × 10−5 ). Table 2 summarizes the exact certificate
parameters.

Remark 3.1 (Tier Class Lists). In canonical minimum-mask ordering C4 = {0, . . . , 400}, the
42-class flag tier Sflag and the 38-class middle tier Smid = Senum \ Sflag are stored verbatim
in cert_q4_vertex_q5.json together with all 42 integer envelope weights uint  F ≥ 0 and all 23
integer Gram factors Rb .


4     Dual Zero-Float Verification and Lean 4 Formalization
All code, certificates, and Lean 4 proofs are publicly archived under the MIT license at https:
//github.com/lluiseriksson/hypercube-vertex-q4-q5 (CI passing on Ubuntu 24.04 for
both Python and Lean 4 jobs).

4.1    Dual AST-Audited Pure-Stdlib Python Verification
Both verification scripts execute a self-auditing Python AST walk rejecting any floating-point
literal, float()/round() call, true-division operator /, or non-stdlib import (numpy, scipy,
math, etc.):

1. Primary verifier (verify/verify_zero_float.py, 12.6 s): Re-enumerates all 401 Q4 -free
                                                b = Rb Rb on all 11 Q4 blocks and 12 Q3 → Q4
   classes (65,535 valid masks), reconstructs Qint    ⊤

   blocks, checks all 21,759 integer pairwise envelopes, evaluates all 21 Case-2 tail inequalities,
   evaluates all 97,181 Case-1 Q5 orbit representatives in exact integer arithmetic, and checks
   the finite-n thresholds.
2. Independent cross-checker (verify/verify_cross_and_invariance.py, 2.6 s): Inde-
   pendently confirms (i) Burnside’s orbit count (153,984/384 = 401), (ii) exact equivalence
   CAN(n − 4, n, 2) = g(n, 4) on 400/400 random subsets for n ∈ {4, 5}, (iii) exhaustiveness
   of the every-5th-layer transversal on Q5 , Q6 , Q7 , (iv) numerical cross-check of Aut(Q4 )-
   invariance on 50/50 random automorphisms for every individual Q4 block (11/11) and B4 ,


                                                 9
```

---

## Page 10

```text
(v) numerical cross-check of Aut(Q5 )-invariance on 50/50 random automorphisms for Ψ,
    (vi) direct evaluation of 200/200 random dense Case-2 Q5 colorings against λ0 , and (vii)
    non-circular brute-force orbit completeness confirming that the 97,181 Case-1 representatives
    partition all 308,324 valid ordered Case-1 pairs (308,324 = 308,324).

4.2    Lean 4.31.0 Formalization and Explicit Trust Boundary
The Lean 4 library HypercubeVertexQ4 (audited via CheckAxioms.lean with zero sorry,
zero admit, zero native_decide, and strictly standard axioms propext, Classical.choice,
Quot.sound) proves 19 theorems across two modules:

• HypercubeVertexQ4/Basic.lean: gram_psd, gram_entry_le_diag_max, avg_le_of_p
  ointwise, offdiag_one_step_lower, covering_array_equiv_subcube_transversal
  (CAN(n − d, n, 2) = g(n, d)), layer_mod_five_hits_every_q4, and exists_q4_transv
  ersal_at_most_one_fifth (5 · g(n, 4) ≤ 2n , proving γ4 ≤ 1/5).
• HypercubeVertexQ4/PigeonholeQ5.lean: pigeonhole_q5_opposite_facets, pairwise_
  envelope_reduction, all_21_case2_tails_le_lambda0, gamma4_lb_eq_one_sub_lambd
  a0, headline rational inequalities (λ0 < 1701/2000 < 6/7, γ4 > 299/2000 > 1/7 > 7/64),
  and the three explicit finite-n threshold theorems finite_n_beats_colbourn_seven_64
  (n ≥ 122), finite_n_beats_one_eighth (n ≥ 196), and finite_n_beats_one_seventh
  (n ≥ 709).

Explicit trust boundary: Lean 4 verifies the abstract algebraic and combinatorial lem-
mas above and the exact rational arithmetic on the certificate’s summary constants
(Mout , Mmid , Mflag , K02 , K12 , K23 , K34 ). The (0, 2) overlapping-pair count, Case-1 orbit re-
duction (Lemma 2.1), and invariance argument are proved on paper, while the exhaustive
integer checks over the 97,181 Case-1 representatives, 21,759 matrix-entry envelopes, and class
maxima are executed outside the Lean kernel by the two zero-float Python verifiers. Independent
reproduction of the main bound therefore requires only re-running those two pure-stdlib scripts
(or an independent reimplementation against Section 2.2) on cert_q4_vertex_q5.json.


5     Discussion and Open Problems
Theorem 1.1 narrows the feasible interval for γ4 to [0.149566, 0.200000] (rounding the lower
endpoint strictly downward). Inspecting Table 2 reveals why the current certificate stops near
0.14957: the Case-1 maximum (0.85043234) and the (5, 0, 5) Case-2 tail (0.85043304) are tightly
balanced to within 7 × 10−7 , even though Mout = 0.69215 remains well below 4/5 = 0.80. This
indicates that the tier sizes (|Sflag |, |Senum |) = (42, 80) and the facet-additive pairwise envelope
relaxation are the active bottlenecks at level Q5 , rather than any fundamental barrier near 1/7.
We highlight three concrete open problems:

Open Problem 5.1 (Closing the Gap for γ4 ). Does γ4 = 1/5, or does the Ellis–Ivan–Leader
phenomenon (γd < d+1   1
                           for d ≥ 6) already occur at d = 4? Expanding (|Sflag |, |Senum |) or
tightening the Case-2 envelope could push certified Q5 lower bounds past 0.16, while searching
for structured Q4 -free colorings of density > 4/5 could test the opposite direction.

Open Problem 5.2 (Small-n Binary Covering Arrays CAN(n − 4, n, 2)). Our explicit inequal-
ity (3) strictly improves upon 7/64 for all n ≥ 122. Can a tighter finite-n flag-algebra averaging
argument (bounding overlapping (0, 2) flag pairs via a secondary Q3 PSD block rather than
K02 ) push the beat threshold down into n ∈ [12, 30], where exact CAN(n − 4, n, 2) values remain
open?



                                                 10
```

---

## Page 11

```text
Open Problem 5.3 (The Final Unresolved Dimension d = 5). Apply the Two-Tier Opposite-
Face Pigeonhole framework at level Q6 to γ5 = 1 − πv (Q5 ) = limn→∞ CAN(n − 5, n, 2)/2n , which
sits directly adjacent to the Ellis–Ivan–Leader disproof at d = 6.


References
 [1] N. Alon, A. Krech, and T. Szabó, Turán’s theorem in the hypercube, SIAM J. Discrete Math.
     21 (2007), no. 1, 66–72.

 [2] R. Baber, Turán densities of hypercubes, arXiv:1201.3587 (2012).

 [3] J. Balogh, P. Hu, B. Lidický, and H. Liu, Upper bounds on the size of 4- and 6-cycle-free
     subgraphs of the hypercube, European J. Combin. 35 (2014), 75–85.

 [4] C. J. Colbourn, G. Kéri, P. P. Rivas Soriano, and J.-C. Schlage-Puchta, Covering and
     radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010),
     no. 11, 1158–1180.

 [5] D. Ellis, M.-R. Ivan, and I. Leader, Turán densities for daisies and hypercubes, Bull. Lond.
     Math. Soc. 56 (2024), arXiv:2401.16289.

 [6] D. Ellis, M.-R. Ivan, and I. Leader, Turán densities for small hypercubes, SIAM J. Discrete
     Math. 39 (2025), arXiv:2411.09445.

 [7] L. Eriksson, Breaking Baber’s 14-Year Hypercube Vertex-Turán Records for Q3 and C6 via
     Two-Tier Opposite-Face Pigeonhole Flag Algebras and Lean 4, AIRR.SCIENCE Preprint
     ARR-2026-6WJNQG797D8KAT3M (2026).

 [8] K. A. Johnson and R. Entringer, Largest induced subgraphs of the n-cube that contain no
     4-cycles, J. Combin. Theory Ser. B 46 (1989), no. 3, 346–355.

 [9] J. R. Johnson and J. Talbot, Vertex Turán problems in the hypercube, J. Combin. Theory
     Ser. A 117 (2010), no. 4, 454–465.

[10] E. A. Kostochka, Piercing the edges of the n-dimensional unit cube, Diskret. Analiz 28
     (1976), 55–64 (in Russian).

[11] L. Özkahya and B. Stanton, On a covering problem in the hypercube, Graphs Combin. 31
     (2015), 235–242.

[12] A. A. Razborov, Flag algebras, J. Symbolic Logic 72 (2007), no. 4, 1239–1282.




                                               11
```
