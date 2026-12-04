# Certified Full-Q5 Flag-Algebra Bound for the Final Open Ellis-Ivan-Leader Dimension (d = 5): pi_v(Q_5) < 23/25 and gamma_5 > 2/25 via Hamming-Ball, Vertex-Count Coupled, and Zero-Covering Reductions

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-7Y9HQNEXRR8KT907 v1 [Combinatorics] 3 Dec 2026


                                                                          Certified Full-Q5 Flag-Algebra Bound for the Final
                                                                              Open Ellis–Ivan–Leader Dimension (d = 5):
                                                                            πv (Q5) < 23/25 and γ5 > 2/25 via Hamming-Ball,
                                                                         Vertex-Count Coupled, and Zero-Covering Reductions
                                                                                                                     Lluis Eriksson
                                                                                                    Independent Researcher, Östersund, Sweden
                                                                                                             editor@airr.science

                                                                                                                     December 2026


                                                                                                                       Abstract
                                                                                For n ≥ 5, let exv (Qn , Q5 ) be the maximum size of a Q5 -free vertex subset of the n-
                                                                            dimensional hypercube Qn = {0, 1}n , let πv (Qn , Q5 ) := exv (Qn , Q5 )/2n , and let g(n, 5) :=
                                                                            2n −exv (Qn , Q5 ) = CAN(n−5, n, 2) be the minimum Q5 -vertex transversal size (equivalently,
                                                                            the binary covering array number of strength n − 5 on n factors), with asymptotic density
                                                                            γ5 := limn→∞ g(n, 5)/2n = 1 − limn→∞ πv (Qn , Q5 ). Following the disproof of the folklore
                                                                            conjecture γd = 1/(d + 1) for all d ≥ 6 by Ellis, Ivan, and Leader (2024–2025), dimensions
                                                                            d ∈ {3, 4, 5} remain the only open cases. Prior asymptotic lower bounds on γ5 stood
                                                                            at log2 (7)/128 ≈ 0.021932 (Alon–Krech–Szabó, 2007), the trivial single-vertex-deletion
                                                                            bound 1/32 = 0.03125, and the monotonicity lower bound 3/64 = 0.046875 from exact
                                                                            CAN(2, 7, 2) = 6 (Kleitman–Spencer / Katona, 1973), while constructive upper bounds on
                                                                            finite covering arrays cap any monotonicity bound from n ≤ 12 at CAN(6, 11, 2)/211 ≤
                                                                            7/128 = 0.0546875 and CAN(7, 12, 2)/212 ≤ 33/512 = 0.064453125.
                                                                                Completing our certified full-flag-algebra trilogy across all three open dimensions (d ∈
                                                                            {3, 4, 5}), we overcome the structural obstacle unique to d = 5—where the full 16-vertex
                                                                            facet 0xFFFF is allowed inside Q5 -free colorings—by introducing three exact combinatorial
                                                                            reductions on Q5 : (i) a sharp Hamming-Ball Case-2 Vertex-Count Cap proving that every
                                                                            Case-2 coloring satisfies |G5 | = V ≤ 22; (ii) an Exact Vertex-Count Coupled Opposite-Pair
                                                                            Decomposition enforcing |Fa0 | + |Fa1 | = V across all five opposite Q4 -facet pairs; and (iii) a
                                                                            Pure-Sflag Zero-Covering Inequality pruning all Case-2 configurations to 172 finite multiset
                                                                            inequalities. Together with a single compact exact integer Gram certificate (38,803 bytes,
                                                                            D = 108 , L4 = 768, L5 = 7,680) across 402 Q4 -classes, 22 Q3 -orbits, 11 strictly Aut(Q4 )-
                                                                            invariant Q4 blocks, 5 strictly Aut(Q5 )-invariant Q3 → Q4 blocks, 5,209 integer pairwise
                                                                            envelopes, and 498,762 Case-1 Q5 orbit representatives, we certify
                                                                                                                  183,907,429                 23
                                                                                               lim πv (Qn , Q5 ) ≤            = 0.919537145 <    ,
                                                                                              n→∞                 200,000,000                 25
                                                                                                                   16,092,571                  2
                                                                                                             γ5 ≥             = 0.080462855 >    ,
                                                                                                                  200,000,000                 25

                                                                            along with an explicit finite-n lower bound valid for every n ≥ 5, strictly exceeding 1/32 for
                                                                            n ≥ 470, 7/128 for n ≥ 894, 33/512 for n ≥ 1,437, 1/14 for n ≥ 2,544, 1/13 for n ≥ 6,487,
                                                                            and 2/25 for n ≥ 49,586. All exhaustive integer checks are verified in 16.0 s (12 s on GitHub
                                                                            Actions Ubuntu CI) by two AST-audited zero-float pure-stdlib Python scripts, while 22
                                                                            theorems—including the Hamming-ball cap, Zero-Covering inequality, all 172 Case-2 multiset
                                                                            inequalities, and all six finite-n thresholds—are formally proved in Lean 4.31.0 (zero sorry,
                                                                            standard axioms only).




                                                                                                                           1
```

---

## Page 2

```text
1    Introduction and Main Results
Let Qn = {0, 1}n be the n-dimensional hypercube. For a fixed integer d ≥ 1 and n ≥ d, a subset
A ⊆ Qn is Qd -free if it contains no d-dimensional subcube Qd ⊆ Qn ; equivalently, its complement
T = Qn \ A is a Qd -vertex transversal hitting every Qd -subcube of Qn (Johnson–Talbot [7]).
Viewing the vertices of T as rows of a |T | × n binary matrix, T hits every Qd -subcube if and only
if every (n − d)-tuple of columns contains all 2n−d binary patterns—precisely a binary covering
array of strength t = n − d on n factors (Colbourn [3, 4]). Thus
                       g(n, d) := 2n − exv (Qn , Qd ) = CAN(n − d, n, 2).
By standard subcube averaging, g(n, d)/2n is monotonically non-decreasing in n ≥ d and con-
verges to the asymptotic transversal density γd := limn→∞ g(n, d)/2n = 1 − limn→∞ πv (Qn , Qd ),
where πv (Qn , Qd ) := exv (Qn , Qd )/2n .
    For decades, a folklore conjecture asserted γd = d+1  1
                                                              (achieved by deleting every (d + 1)-
st Hamming layer, and known to hold for d ∈ {1, 2}). In a landmark breakthrough, Ellis,
Ivan, and Leader [5, 6] disproved this conjecture for all d ≥ 6 via daisy hypergraphs, leaving
d ∈ {3, 4, 5} as the only three open dimensions. On the lower-bound side for d = 5, Alon,
Krech, and Szabó [1] proved γ5 ≥ log         27
                                           128 ≈ 0.021932; deleting at least one vertex per Q5
gives γ5 ≥ 1/32 = 0.03125; and subcube monotonicity from the exact binary covering array
value CAN(2, 7, 2) = 6 (Kleitman–Spencer [9], Katona [8]; equally CAN(3, 8, 2) = 12) yields
γ5 ≥ 6/128 = 3/64 = 0.046875. Moreover, constructive upper bounds in covering array tables [4]
give CAN(5, 10, 2)/210 ≤ 56/1024 = 7/128 = 0.0546875, CAN(6, 11, 2)/211 ≤ 112/2048 = 7/128,
and CAN(7, 12, 2)/212 ≤ 264/4096 = 33/512 = 0.064453125, capping any monotonicity lower
bound obtainable from n ≤ 12 at 33/512.
    Building on hypercube flag algebras (Razborov [12], Baber [2]) and our companion full-Q5
preprints for d = 3 [10] and d = 4 [11], we resolve the new structural barrier at d = 5: whereas for
d ∈ {3, 4} the full 16-vertex facet 0xFFFF is forbidden and an uncoupled two-tier opposite-face
pigeonhole bound suffices, for d = 5 the mask 0xFFFF is permitted as a Q4 -facet of a Q5 -free
coloring, causing uncoupled Case-2 bounds to stall near γ5 ≈ 0.076. Introducing three exact
combinatorial reductions on Q5 breaks cleanly past 2/25 = 0.08.
Theorem 1.1 (Certified Full-Q5 Bound for πv (Q5 ) and γ5 ). Subject to the exact integer Gram
certificate certs/cert_q5_vertex_q5.json (Sections 3–5), for every integer n ≥ 5,
                                          4n − 6           K12   K23   K34
               πv (Qn , Q5 ) ≤ λ0 +                  K02 +     +     +     ,                    (1)
                                      (n − 2)(n − 3)       n−2 n−3 n−4
and equivalently CAN(n − 5, n, 2)/2n = g(n, 5)/2n ≥ 1 − RHS(1), where
         183,907,429                   23                16,092,571                2
   λ0 =              = 0.919537145 < ,         1 − λ0 =             = 0.080462855 > ,
         200,000,000                   25               200,000,000                25
and the exact rational diagonal constants (D = 108 ) are K02 = 211,004,882/D, K12 =
1,684,804/D, K23 = 1,376,579,005/D, and K34 = 72,634,586/D. In particular, taking n → ∞,
                            183,907,429   23            16,092,571     2
        lim πv (Qn , Q5 ) ≤             <    ,  γ5 ≥               >       = 0.08.
       n→∞                  200,000,000   25           200,000,000     25
Corollary 1.2 (Explicit Finite-n Thresholds (Lean 4 Verified)). For every n ≥ 5, the explicit
lower bound g(n, 5)/2n = CAN(n − 5, n, 2)/2n ≥ 1 − RHS(1) is monotonically increasing in n
and strictly exceeds:
 (i) 1/32 = 0.03125 (single-vertex deletion) for all n ≥ 470;
(ii) 7/128 = 0.0546875 (upper bound on CAN(6, 11, 2)/211 ) for all n ≥ 894;
(iii) 33/512 = 0.064453125 (upper bound on CAN(7, 12, 2)/212 ) for all n ≥ 1,437;
(iv) 1/14 for all n ≥ 2,544, 1/13 for all n ≥ 6,487, and 2/25 = 0.08 for all n ≥ 49,586.


                                                 2
```

---

## Page 3

```text
Table 1: Certified full-Q5 flag-algebra bounds across all three open Ellis–Ivan–Leader dimensions
d ∈ {3, 4, 5} (γd ≤ 1/(d + 1)); entries for d ∈ {3, 4} are from our companion AIRR.SCIENCE
preprints [10, 11].
      Dim. d   1/(d + 1)       Prior Best γd LB       Certified Full-Q5 γd LB                  Certified πv (Qd ) UB
      d=3      1/4 = 0.2500    0.23100 [2]            ≥ 0.23608022 [10]                        ≤ 0.76391978
      d=4      1/5 = 0.2000    7/64 = 0.109375 [4]    ≥ 0.14956696 > 1/7 [11]                  ≤ 0.85043304 < 6/7
      d=5      1/6 = 0.1667    3/64 = 0.046875†       ≥ 0.080462855 > 2/25 (Thm. 1.1)          ≤ 0.919537145 < 23/25
 † Exact CAN(2, 7, 2)/27 = 3/64 [9, 8] (Alon–Krech–Szabó [1]: log
                                                                 2 (7)/128 ≈ 0.021932); constructive upper bounds cap
                    finite n ≤ 12 monotonicity ratios at CAN(7, 12, 2)/212 ≤ 33/512 = 0.064453 [4].



2     Exact Combinatorial Reductions on Q5
A naive opposite-face pigeonhole reduction on Q5 for Q5 -free vertex subsets suffers from a severe
slack bottleneck: because the full 16-vertex Q4 (0xFFFF) is permitted as a facet of a Q5 -free
coloring, uncoupled Case-2 tail inequalities pair dense Sflag facets (|F | ∈ {13, 14, 15, 16}) against
worst-case Out facets regardless of total vertex count, stalling γ5 around 0.076. We eliminate
this bottleneck with four exact combinatorial lemmas on Q5 (the first three formally proved in
Lean 4).

Lemma 2.1 (Exact Opposite-Pair Vertex Partition; Lean: opposite_pair_vertex_sum). Let
G5 ⊆ Q5 have cardinality V := |G5 | ∈ {0, . . . , 31}. For every coordinate a ∈ {0, 1, 2, 3, 4}, the
opposite Q4 -facets Fa0 := {v ∈ G5 : va = 0} and Fa1 := {v ∈ G5 : va = 1} partition G5 , so
|Fa0 | + |Fa1 | = V .

Lemma 2.2 (Hamming-Ball Case-2 Vertex-Count Cap (V ≤ 22); Lean: hamming_ball_cap_q5).
Let G5 ⊆ Q5 be a vertex subset such that for every coordinate c ∈ {0, 1, 2, 3, 4}, at least one of
the two opposite Q4 -facets Fc0 , Fc1 has cardinality at most 9 (equivalently, contains at least 7
missing vertices from Z := Q5 \ G5 ). Then |Z| ≥ 10, and therefore V = |G5 | = 32 − |Z| ≤ 22.

Proof. For each c ∈ {0, 1, 2, 3, 4}, choose bc ∈ {0, 1} so that |{z ∈ Z : zc = bc }| ≥ 7. Applying
the coordinate-flip involution z 7→ z ⊕ b produces a set Z ′ ⊆ Q5 with |Z ′ | = |Z| such that
|{z ′ ∈ Z ′ : zc′ = 0}| ≥ 7 for all c ∈ {0, . . . , 4}. Double-counting pairs (z ′ , c) ∈ Z ′ × {0, . . . , 4}
with zc′ = 0 yields
                                           4
                        35 = 5 · 7 ≤             |{z ′ ∈ Z ′ : zc′ = 0}| =              5 − |z ′ | ,
                                           X                                    X                

                                           c=0                               z ′ ∈Z ′

where |z ′ | denotes the Hamming weight of z ′ . Since Q5 contains exactly 1 vertex of weight 0
(contributing 5), 5 vertices of weight 1 (contributing 4 each), and every vertex of weight ≥ 2
contributes at most 3, we have for every z ′ ∈ Z ′ that 5 − |z ′ | ≤ 3 + 2 · 1{|z ′ |=0} + 1{|z ′ |=1} , hence

                                     35 ≤ 3|Z ′ | + 2 · 1 + 5 = 3|Z| + 7.

Thus 3|Z| ≥ 28, so |Z| ≥ 10 and V = 32 − |Z| ≤ 22. (This bound is sharp: taking the Hamming
ball {z : |z| ≤ 1} together with 4 weight-2 vertices gives |Z| = 10 and 7 zeros in every xc = 0
facet.)

Lemma 2.3 (Pure-Sflag Zero-Covering Inequality; Lean: zero_covering_q5). Let G5 ⊆ Q5
have V = |G5 | ones (|Z| = 32 − V zeros). Let Fcb11 , . . . , Fcbrr be any r ∈ {1, . . . , 5} pairwise
non-opposite Q4 -facets of Q5 (distinct coordinates c1 , . . . , cr ) with popcounts p1 , . . . , pr . Then
                                       r
                                           (16 − pa ) + 25−r ≥ 32 − V.
                                       X

                                       a=1


                                                           3
```

---

## Page 4

```text
Any Q5 -free vertex subset G5 ∈ {0, 1}32 \ {1}
                              10 Q4 -facets in 5 opposite pairs (|Fa0 | + |Fa1 | = V )



                                                               Case 2: No opposite pair in Senum
               Case 1: ∃ opposite pair in Senum
                                                                    Out ⊆ {|c| ≤ 9} ⇒
                Stab(c0 )-orbit cover (Lem. 2.4):
                                                                    Hamming-Ball V ≤ 22
                    498,762 reps (1,815,486
                                                                   V -Coupled Pairs + Pure-
                     valid pairs, 0 omitted)
                                                                      Sflag Zero-Covering
                  Exact integer Ψ(G5 ) ≤ λ0
                                                               172 multiset configs (Lean 4) < λ0



                              Certified Asymptotic Bounds (n → ∞,
                               plus explicit finite-n bounds ∀n ≥ 5):
                    limn→∞ πv (Qn , Q5 ) ≤ 183,907,429
                                           200,000,000
                                                       < 23
                                                         25
                                                            ,      16,092,571
                                                              γ5 ≥ 200,000,000 >         2
                                                                                         25




Figure 1: Full-Q5 Hamming-Ball, Vertex-Count Coupled, and Zero-Covering certification pipeline
for πv (Q5 ) and γ5 .


Proof. Every zero z ∈ Z either lies in at least one facet Fcbaa (contributing to the union bound
  a=1 |Z ∩ Fca | =         a=1 (16 − pa )), or satisfies zca = 1 − ba for all a = 1, . . . , r. Since the r
Pr           ba         Pr

coordinates c1 , . . . , cr are distinct, the set {u ∈ Q5 : uca = 1 − ba ∀a ∈ {1, . . . , r}} has exact
cardinality 25−r (equivalently, defining b ∈ {0, 1}5 by bca := ba for 1 ≤ a ≤ r and bc := 0
otherwise, the involution z 7→ z ⊕ b maps uncovered zeros into {u ∈ Q5 : uca = 1 ∀a}). Summing
the covered and uncovered counts gives |Z| ≤ ra=1 (16 − pa ) + 25−r .
                                                       P


Lemma 2.4 (Case-1 Stab(c0 )-Orbit Cover Surjectivity). Let Senum ⊆ C4 be any set of Aut(Q4 )-
orbits of Q4 vertex subsets, and let G5 ∈ {0, 1}32 \ {1} be any Q5 -free subset possessing at
least one coordinate a ∈ {0, . . . , 4} such that both opposite Q4 -facets Fa0 , Fa1 have Aut(Q4 )-
class IDs in Senum . Then there exists γ ∈ Aut(Q5 ) mapping G5 to a facet pair (c0 , c′1 ) along
coordinate 4 satisfying: (i) c0 is the canonical minimum-mask representative of some class in
Senum ; (ii) cid(c0 ) ≤ cid(c′1 ) with cid(c′1 ) ∈ Senum ; (iii) c′1 is the minimum integer mask in its
StabAut(Q4 ) (c0 )-orbit; and (iv) (c0 , c′1 ) ̸= (65,535, 65,535).

Proof. First apply the coordinate transposition swapping coordinate a with coordinate 4; the
facets along coordinate 4 are now (Fa0 , Fa1 ), both in Senum . If cid(Fa0 ) > cid(Fa1 ), flip coordinate
4 so that cid(F 0 ) ≤ cid(F 1 ). Next choose σ ∈ Aut(Q4 ) such that σ(F 0 ) = c0 is the canonical
minimum-mask representative of cid(F 0 ), and apply σ identically on coordinates {0, 1, 2, 3}
to both facets (an element of Aut(Q5 ) fixing coordinate 4), obtaining (c0 , c1 ) with c1 = σ(F 1 )
and cid(c1 ) = cid(F 1 ) ≥ cid(c0 ). Finally choose τ ∈ StabAut(Q4 ) (c0 ) minimizing τ (c1 ) as
a 16-bit integer and apply τ identically on coordinates {0, 1, 2, 3} to both facets, yielding
(c0 , c′1 ) = (τ (c0 ), τ (c1 )) with cid(c′1 ) = cid(c1 ) ∈ Senum . Since γ ∈ Aut(Q5 ) preserves |G5 | < 32,
we cannot have c0 = c′1 = 65,535.


3     Bit-Level Specification and Proof of Theorem 1.1
A vertex subset H ⊆ Qd (d ∈ {3, 4, 5}) is encoded as the 2d -bit integer mask c = v∈H 2v .
                                                                                                    P

An automorphism σ = (mask, π) ∈ Aut(Qd ) acts on vertices by σ(v) = mask ⊕ d−1          i=0 ((v ≫
                                                                                      P

π(i)) & 1) 2 . Under Aut(Q4 ) (order 384), all 65,536 subsets of Q4 partition into exactly 402
            i

orbits (Burnside check: 154,368/384 = 402, with the full mask 0xFFFF = 65,535 as class 401),
canonically represented by their minimum integer masks indexed 0, . . . , 401 in increasing order.
Under Aut(Q3 ) (order 48), all 256 subsets of Q3 partition into exactly 22 orbits (Burnside check:

                                                         4
```

---

## Page 5

```text
1,056/48 = 22, with popcount breakdown 1 + 1 + 3 + 3 + 6 + 3 + 3 + 1 + 1 = 22), canonically
represented by their minimum integer masks τ0 , . . . , τ21 in increasing order with stabilizers
Stab(τt ) of orders dividing 48.

Canonical Three-Tier Partition of C4 . Define the three disjoint tiers of the 402 Q4 -classes
purely by popcount and orbit size (zero ad-hoc cherry-picking):

           Sflag := {c ∈ C4 : |c| ≥ 13}          (12 classes, 697 masks),
          Senum := {c ∈ C4 : |c| ≥ 10 or | Orb(c)| ≤ 64}              (182 classes, 18,112 masks),
           Smid := Senum \ Sflag          (170 classes),        Out := C4 \ Senum         (220 classes).

Crucially, every class in Out satisfies |c| ∈ {3, . . . , 9} (since every class with |c| ≤ 2 has
| Orb(c)| ≤ 48 ≤ 64 and lies in Smid ), so Lemma 2.2 applies to every Case-2 coloring.

Exact Bit-Level Definition and Algebraic Aut(Q4 )-Invariance of B4 (H). We use all 11
vertex flag-algebra blocks on Q4 , grouped into three families (s, m) ∈ {(0, 2), (1, 2), (2, 3)} with
ns := 2s , nm := 2m , and nf := 2nm −ns :

 • (s, m) = (0, 2) (ns = 1, nm = 4, nf = 8): 2 vertex root masks t ∈ {0, 1};
 • (s, m) = (1, 2) (ns = 2, nm = 4, nf = 4): 3 canonical ordered edge root masks t ∈ {0, 1, 3};
 • (s, m) = (2, 3) (ns = 4, nm = 8, nf = 16): 6 canonical ordered square root masks t ∈
   {0, 1, 3, 6, 7, 15}.

For each family (s, m), define the set Θs,m of all 384 ordered coordinate frames

                                             ω = (v0 , cS , cA , cB ),

where v0 ∈ {0, . . . , 15} and (cS , cA , cB ) are disjoint ordered tuples of lengths (s, m − s, m − s)
in {0, 1, 2, 3} (note |Θs,m | = 16 · 4!/(4 − 2m + s)! = 384 for all three families). Each frame
ω ∈ Θs,m determines ordered vertex tuples vS (ω)b := v0 ⊕ s−1          j=0 bj 2
                                                                                cS,j (0 ≤ b < n ), and
                                                                     L
                                                                                               s
similarly vA (ω)b , vB (ω)b (0 ≤ b < nm ) using the concatenated coordinate lists cS ∥cA and cS ∥cB .
For any H ⊆ Q4 , define its exact ns -bit root mask and (nm − ns )-bit external flag indices:
                            s −1
                           nX
            r(ω; H) :=             1vS (ω)b ∈H 2b ,
                            b=0
                           nXm −1                                              m −1
                                                                              nX
           fA (ω; H) :=             1vA (ω)b ∈H 2b−ns ,        fB (ω; H) :=           1vB (ω)b ∈H 2b−ns .
                           b=ns                                               b=ns

For each block b = (s, m, t), the matching frame set is explicitly

                                    Ωb (H) :=         ω ∈ Θs,m : r(ω; H) = t .
                                                  


Storing each PSD matrix as an exact integer Gram factor Rb ∈ Zrb ×nf at scale S = 104
(D = S 2 = 108 , Qint      b    := Rb⊤ Rb , Qb := D−1 Qint  b    ⪰ 0) and writing the symmetrized pair
 2 (Qb [fA , fB ] + Qb [fB , fA ]) (which equals Qb [fA , fB ] since Qb is symmetric, keeping L4 = 2 · 384 =
 1

768 and L5 = 10L4 = 7,680 uniform with our companion certificates [10, 11]) yields the facet
potential
                        11
           |H|     1 X
 B4 (H) :=     +                                                 b [fB (ω; H), fA (ω; H)] . (2)
                                  Qint [fA (ω; H), fB (ω; H)] + Qint
                             X                                                           
            16   768 D b=1 ω∈Ω (H) b
                                         b




                                                           5
```

---

## Page 6

```text
Proposition 3.1 (Strict Algebraic Aut(Q4 )-Invariance of B4 ). For every individual block
b = (s, m, t), the sum ω∈Ωb (H) Qb [fA (ω; H), fB (ω; H)] is strictly invariant under all 384 auto-
                      P

morphisms σ ∈ Aut(Q4 ); hence B4 (σ(H)) = B4 (H) for all σ ∈ Aut(Q4 ) and H ⊆ Q4 .

Proof. Write σ = (mask, π) ∈ Aut(Q4 ). Define its action on Θs,m by σ · (v0 , cS , cA , cB ) :=
                                                                            −1
(σ(v0 ), π −1 (cS ), π −1 (cA ), π −1 (cB )). Because σ(v ⊕ 2c ) = σ(v) ⊕ 2π (c) for every v ∈ Q4 and
c ∈ {0, 1, 2, 3}, this action is a bijection on Θs,m satisfying vS (σ · ω)b = σ(vS (ω)b ), vA (σ · ω)b =
σ(vA (ω)b ), and vB (σ · ω)b = σ(vB (ω)b ) for every bit index b. Consequently r(σ · ω; σ(H)) =
r(ω; H), fA (σ · ω; σ(H)) = fA (ω; H), and fB (σ · ω; σ(H)) = fB (ω; H), so ω 7→ σ · ω bijects Ωb (H)
onto Ωb (σ(H)) preserving (fA , fB ) termwise.

Strictly Aut(Q5 )-Invariant Q3 → Q4 Blocks on Q5 . For each of the 22 Q3 -types τt
(t ∈ {0, . . . , 21}), let Wt := {w ∈ {0, . . . , 255} : cid(τt | (w ≪ 8)) ∈ Sflag } be the set of 8-bit
parallel-Q3 wing masks whose assembled Q4 lies in Sflag . Exactly 5 types have |Wt | ≥ 2:
t ∈ {15, 18, 19, 20, 21} (canonical masks 0x3F, 0x6F, 0x7E, 0x7F, 0xFF of popcounts 6, 6, 6, 7, 8,
stabilizers of orders 4, 4, 12, 6, 48, and |Wt | = 9, 9, 9, 37, 93; all other 17 types have |Wt | ≤ 1 and
  (3)
Qt := 0). Because Stab(τt ) ≤ Aut(Q3 ) acts on Wt by permuting the 8 wing vertices while
preserving the Q4 -isomorphism class, choosing any ϕ ∈ Aut(Q3 ) mapping a Q3 -subcube C ⊂ Q5
                           (3)          (3)    (3)
to τt and averaging Qt = D−1 (Rt )⊤ Rt ⪰ 0 over Stab(τt ) gives

                           (3)                     1                  (3)
                     Qt [wA , wB ] :=                                Q [σ(wA ), σ(wB )].
                                                              X
                                              | Stab(τt )| σ∈Stab(τ ) t
                                                                    t


                     (3)                                     ⊤ (3)
In matrix form, Qt         = | Stab(τt )|−1     σ∈Stab(τt ) Pσ Qt Pσ , where Pσ is the permutation matrix
                                              P
                                  (3)
of σ on Wt . Therefore Qt is symmetric, PSD, independent of the choice of isomorphism ϕ (any
other ϕ′ = σ0 ◦ ϕ with σ0 ∈ Stab(τt ) merely permutes the group sum), and satisfies the exact
diagonal bound

          (3)                       1                  (3)                     (3)
        Qt [w, w] =                                   Q [σ(w), σ(w)] ≤ max    Qt [w′ , w′ ] ≤ K34 ,   (3)
                                               X
                               | Stab(τt )| σ∈Stab(τ ) t               w′ ∈Wt
                                                  t


                                 (3)
where K34 := maxt, w Qt [w, w] = 72,634,586/D is computed directly on the unaveraged integer
Gram blocks. Summing over all 40 Q3 -subcubes of Q5 (each contained in two intersecting
Q4 -facets C ∪ A, C ∪ B) has denominator 40 | Stab(τt )| | 1,920 | 7,680 = L5 = 10L4 , giving the
strictly Aut(Q5 )-invariant Q5 -level functional
                1                             1                                  (3)
  Ψ(G5 ) :=                   B4 (G5 ∩ F ) +               1{wA ,wB ∈Wt(G ∩C) } Qt(G5 ∩C) [wA , wB ] (4)
                      X                            X
                10 F ⊂Q facet                40 C⊂Q , C ∼
                                                        =Q
                                                                         5
                           5                             5      3


with exact common denominator L5 D = 768 × 109 .

Proof of Theorem 1.1. Let n ≥ 5 and let A ⊆ Qn be a Q5 -free vertex subset. Let
K02 , K12 , K23 , K34 denote the maximum diagonal entries across the raw Gram blocks of
families (0, 2), (1, 2), (2, 3), (3, 4), respectively.
Part (A): Finite-n Flag-Algebra Positivity. By gram_abs_entry_le_diag_max, every
PSD Gram matrix Q = D−1 R⊤ R satisfies |Q[i, j]| ≤ maxr Q[r, r]. Draw a uniformly random
Q5 -subcube G5 ⊂ Qn . Its 10 Q4 -facets are uniformly distributed among all Q4 -subcubes of Qn ,
and its 40 Q3 -subcubes are uniformly distributed among all Q3 -subcubes of Qn with uniformly
distributed pairs of distinct external directions. Thus EG5 [Ψ(G5 )] = |A|
                                                                       2n + E02 + E12 + E23 + E34 ,
where each Es,m is the average over all ordered root frames (v0 , cS ) in Qn and disjoint external
tuples (cA , cB ):

                                                        6
```

---

## Page 7

```text
• Family (0, 2): Fix a vertex v0 ∈ Qn . Its root bit r(v0 ; A) ∈ {0, 1} selects a unique block
  t ∈ {0, 1}. Let V2 := {(i, j) ∈ {0, . . . , n − 1}2 : i =         ̸ j} (|V2 | = n(n − 1)) and write
  f(i,j) ∈ {0, . . . , 7} for the external flag of (v0 , (i, j)). By PSD-ness of Q02,t ,

                 0 ≤                        Q02,t [f(i,j) , f(k,ℓ) ]
                          X         X

                        (i,j)∈V2 (k,ℓ)∈V2

                    =                   Q02,t [f(i,j) , f(k,ℓ) ] +                      Q02,t [f(i,j) , f(k,ℓ) ].
                             X                                              X

                        {i,j}∩{k,ℓ}=∅                                  {i,j}∩{k,ℓ}̸=∅


   The first sum has n(n−1)(n−2)(n−3) disjoint ordered pairs; by (n−2)(n−3)+(4n−6) = n2 −
   n = n(n−1), the second sum has exactly [n(n−1)]2 −n(n−1)(n−2)(n−3) = n(n−1)(4n−6)
   overlapping pairs, each bounded above by K02 . Dividing by n(n − 1)(n − 2)(n − 3) and
   averaging over v0 ∈ Qn gives E02 ≥ − (n−2)(n−3)
                                           4n−6
                                                   K02 .
• Families (1, 2) and (2, 3) (s ∈ {1, 2}): Fix an ordered Qs -root frame (v0 , cS ) in Qn . Its
  ordered ns -bit root mask r(v0 , cS ; A) ∈ {0, . . . , 2ns − 1} is uniquely determined, so at
  most one canonical block t ∈ Ts matches it (non-canonical orientations contribute 0).
  Whenever a block t matches, there are mext = n − s ≥ 3 remaining external directions; by
  offdiag_one_step_lower, the off-diagonal average over the (n − s)(n − s − 1) distinct pairs
  of external directions is at least −Ks,s+1 /(n − s − 1). Averaging over all ordered root frames
  (v0 , cS ) (whose matching events are mutually exclusive and have total probability ≤ 1) gives
  E12 ≥ − n−2 K12
                  and E23 ≥ − n−3
                               K23
                                   .
• Family (3, 4): Fix an unoriented Q3 -subcube C ⊂ Qn . Its Aut(Q3 )-orbit t(C) ∈ {0, . . . , 21}
  is uniquely determined (mutually exclusive across the 5 active blocks). When t(C) is active,
                                                                    (3)
  choosing any isomorphism ϕ : C → τt(C) yields PSD symmetric Qt(C) with diagonal entries
  ≤ K34 by (3) (setting zero rows/columns for external directions whose wing w ∈     / Wt(C)
  preserves PSD-ness and diagonal maxima). Applying offdiag_one_step_lower over the
  n − 3 ≥ 2 external directions yields E34 ≥ − n−4
                                               K34
                                                   .

Combining all four terms establishes

                                    |A|       4n − 6           K12   K23   K34
              EG5 [Ψ(G5 )] ≥            −                K02 −     −     −     .
                                     2n   (n − 2)(n − 3)       n−2 n−3 n−4

Part (B): Pointwise Bound Ψ(G5 ) ≤ λ0 on All Q5 -Free Subsets. Every Q5 -free coloring
G5 ∈ {0, 1}32 \ {1} falls into one of two exhaustive cases:

• Case 1 (G5 has an opposite pair of Q4 -facets both in Senum ): By Lemma 2.4 and strict Aut(Q5 )-
  invariance of Ψ, it suffices to evaluate Ψ on all canonical Stab(c0 )-orbit representatives
  (c0 , c′1 ) ̸= (65,535, 65,535) with c0 ∈ Senum and cid(c0 ) ≤ cid(c′1 ) ∈ Senum . Exact integer
  evaluation over all 498,762 representatives (covering all 1,815,486 valid ordered pairs with 0
  omitted) certifies maxCase 1 Ψ(G5 ) = 706,204,527,360/(768 × 109 ) = λ0 .
• Case 2 (no opposite pair of Q4 -facets lies in Senum ): Every one of the 5 opposite pairs
  contains at least one facet in Out ⊆ {|c| ∈ {3, . . . , 9}}, so Lemma 2.2 forces V = |G5 | ≤ 22.
  Let mf , me , mo (mf + me + mo = 5) be the numbers of opposite pairs of types (Sflag , Out),
  (Smid , Out), and (Out, Out), respectively. Because no two Sflag facets are opposite, all m2f
                                                                                                      

  pairs of distinct Sflag facets intersect in a unique Q3 -subcube. The certificate supplies an
                                                                                       |Wt |+1
                   F ∈ Z≥0 (Table 3, at scale D) verifying all
  integer vector uint     12                                                                    = 5,209
                                                                  P
                                                                    t∈{15,18,19,20,21}   2
                           (3)int
   pairwise envelopes 2Qt                F [ca ]+uF [cb ] (and for the remaining 17 inactive Q3 -types
                               [a, b] ≤ uint      int
                                                                    (3)
   with |Wt | ≤ 1, including t ∈ {12, 14, 17} with |Wt | = 1, Qt := 0 and uint    F ≥ 0 satisfy the
                                                      (3)
   envelope trivially), which transfers directly to Qt because Stab(τt ) preserves the Q4 -class IDs

                                                           7
```

---

## Page 8

```text
u (F )+u (F )         u (F )+u (F )
    (ca , cb ). By pairwise_envelope_reduction_q5, summing 40  1
                                                                 · F i 2 F j = F i 80 F j
                                   m −1
    over all m2f pairs adds 10 1
                                 · f8 uF (Fi ) to each Sflag facet. Defining the per-popcount
                    

    maxima

                       Mout (p) :=        max        B4 (c),            Mmid (p) :=       max          B4 (c),
                                      c∈Out, |c|=p                                    c∈Smid , |c|=p
                                                                      mf − 1       
                  Mflag (mf , p) :=       max               B4 (c) +          uF (c) ,
                                      c∈Sflag , |c|=p                    8
                        Poo (V ) :=     max       Mout (p1 ) + Mout (p2 ) ,
                                                                               
                                      p1 +p2 =V

                       Pmid (V ) :=     max       Mmid (p1 ) + Mout (p2 ) ,
                                                                                
                                      p1 +p2 =V

    and letting p1 ≤ · · · ≤ pmf (pa ∈ {13, 14, 15, 16}) be the sorted popcounts of the mf Sflag
    facets, Lemmas 2.1 and 2.3 guarantee that V − pa ∈ {3, . . . , 9} for every a (since every class
    in Out has |c| ∈ {3, . . . , 9}) and that every suffix pmf −r+1 , . . . , pmf (1 ≤ r ≤ mf ) satisfies
    Pmf
      a=mf −r+1 (16 − pa ) + 2
                                 5−r ≥ 32 − V , while whenever m ≥ 1 (resp. m ≥ 1) the index set
                                                                 e                   o
    defining Pmid (V ) (resp. Poo (V )) is nonempty, yielding
                       mf
                    1 X
                                                                                                                 !
           Ψ(G5 ) ≤        Mflag (mf , pa ) + Mout (V − pa ) + me Pmid (V ) + mo Poo (V ) .
                                                            
                    10 a=1

    Exact evaluation across all 172 valid configurations (verified both in Python and inside
    Lean 4 by case2_all_172_configs_verified, and hand-checkable from Table 3) yields a
    strict maximum of
                1                                  5 · (86,712,224,552 + 54,527,610,512)
                   · 5 Mflag (5, 13) + Mout (9) =
                                               
                10                                               768 × 109
                                                   706,199,175,320
                                                 =                   < λ0 ,
                                                       768 × 109
    attained at V = 22, (mf , me , mo ) = (5, 0, 0), (p1 , . . . , p5 ) = (13, 13, 13, 13, 13).

Combining Parts (A) and (B) proves (1). Corollary 1.2 follows from monotonicity of the finite-n
lower bound (finiteGamma5LB_monotone) and exact rational arithmetic in Lean 4.


4    Dual Zero-Float Verification and Lean 4.31.0 Formalization
All scripts, Lean 4 proofs, and the 38,803-byte JSON certificate (certs/cert_q5_vertex_
q5.json, SHA-256 ac3e345365df910bf18b94c36e178534e604a2c9c2342a2e87c33bbb55385
966) are publicly archived under the MIT license at https://github.com/lluiseriksson/
hypercube-vertex-q5-q5 (release tag v1.0.0, with automated Ubuntu GitHub Actions CI
verifying both Python scripts and all Lean 4 proofs on every commit).

 1. Primary verifier (verify/verify_zero_float.py, 10.6 s local): Self-AST-audited (0
    float literals, 0 true divisions, 0 non-stdlib imports). Reconstructs all 402 Q4 classes and 22
    Q3 classes, verifies all 11 Q4 Gram blocks and 5 Q3 → Q4 Gram blocks, diagonal maxima
    (K02 , K12 , K23 , K34 ), all 5,209 exact integer pairwise envelopes, the Hamming-ball inequality
    (34 < 35), all 172 Case-2 multiset configs, and all 498,762 Case-1 Q5 orbit representatives in
    pure arbitrary-precision integers.
 2. Independent cross-checker (verify/verify_cross_and_invariance.py, 5.4 s lo-
    cal): Independently AST-audited (0 violations). Verifies Burnside’s lemma on both Q3
    (1,056/48 = 22 classes) and Q4 (154,368/384 = 402 classes), empirically cross-checks 50/50


                                                               8
```

---

## Page 9

```text
Table 2: Complete inventory of all 11 Q4 blocks and 5 active Q3 → Q4 blocks in
certs/cert_q5_vertex_q5.json (D = 108 ). Diagonal maxima confirm        (K02 , K12 , K23 , K34 ) ·
                                                             P nf +1
D = (211,004,882, 1,684,804, 1,376,579,005, 72,634,586), and     2    = 3 · 45 + 703 + 4,371 =
5,209 pairwise envelopes.
         Q4 -Level Blocks (|Θs,m | = 384, L4 = 768)          Active Q3 → Q4 Blocks (L5 = 7,680)
    Fam. Mask t Rank nf           max diag ·D Family K Q3 ID Rep Pop | Stab | Rank nf       max diag ·D
    (0, 2)   0x0   7    8         88,953,694         t = 15 0x3F 6        4            9   9     12,738,227
    (0, 2)   0x1   6    8      211,004,882       K02 t = 18 0x6F 6        4            8   9     52,339,783
    (1, 2)   0x0   4    4         1,684,804      K12 t = 19 0x7E 6        12           9   9     31,966,785
    (1, 2)   0x1   3    4                626         t = 20 0x7F 7        6          35 37 72,634,586
    (1, 2)   0x3   3    4                289         t = 21 0xFF 8        48         88 93       50,151,791
                                                                                             (3)
    (2, 3)   0x0   16   16       110,994,363         K34 · D = 72,634,586 (exact on raw Qt , Eq. (3))
    (2, 3)   0x1   16   16     1,039,621,406         Total active Q3 → Q4 wing pairs: 5,209
    (2, 3)   0x3   16   16   1,376,579,005       K23 Case-1 Stab(c0 ) reps: 498,762 (1,815,486 valid pairs)
    (2, 3)   0x6   14   16       172,508,978         Case-1 max (L5 D): 706,204,527,360 (= λ0 L5 D)
    (2, 3)   0x7   15   16       803,727,317         Case-2 max (L5 D): 706,199,175,320 (172 configs)
    (2, 3)   0xF   14   16        59,493,109         Margin λ0 − maxC2 : 5,352,040/(768 × 109 ) > 0



    random Aut(Q4 ) invariance on every individual Q4 block (11/11) and B4 (complementing
    Proposition 3.1), 50/50 random Aut(Q5 ) invariance on Ψ, non-circular brute-force orbit
    completeness (498,762 reps covering all 1,815,486 valid pairs, 0 omitted), and 200/200
    random dense Case-2 Q5 -free colorings (confirming V ≤ 22, Zero-Covering, and Ψ ≤ λ0 ).
 3. Lean 4.31.0 formalization (HypercubeVertexQ5/, 22 theorems, CI 1m40s): Zero
    sorry, zero admit, zero native_decide, zero compiler warnings, strictly standard axioms
    (propext, Classical.choice, Quot.sound). Basic.lean proves gram_psd, gram_abs_en
    try_le_diag_max, avg_le_of_pointwise, offdiag_one_step_lower, opposite_pair_v
    ertex_sum, hamming_ball_cap_q5, zero_covering_q5, and pairwise_envelope_reduc
    tion_q5; Certificates.lean proves case2_all_172_configs_verified (all 172 Case-2
    multiset inequalities directly inside Lean’s kernel via decide +kernel), headline_asympto
    tic_bounds, finiteGamma5LB_monotone, and all 6 threshold theorems of Corollary 1.2.

Certificate synthesis and exact rounding: The Gram factors Rb and pairwise envelope vector
  F were synthesized by solving an interior-point SDP (Clarabel) minimizing λ0 over the 11
uint
Q4 -blocks, 5 Q3 → Q4 -blocks, and 12 envelope variables uF subject to Case-1 and Zero-Covering
Case-2 linear constraints, followed by eigendecomposition Qb = Rb⊤ Rb , rounding S · Rb to exact
                                                                                     F to exact
integers at S = 104 (preserving PSD-ness identically by construction), and setting uint
integer envelope bounds verified with zero floating-point arithmetic.
Explicit trust boundary: Lean 4 formally verifies all abstract algebraic, Hamming-ball (V ≤ 22),
opposite-pair partition, Zero-Covering, pairwise-envelope, Case-2 (172 multiset configs from
Table 3), monotonicity, and finite-n threshold theorems. Proposition 3.1, Lemma 2.4, and
Part (A) are proved analytically on paper, while the exhaustive integer checks over the
498,762 Case-1 representatives, 5,209 pairwise envelopes, 402 class potentials B4 (c), and diag-
onal constants are certified outside the Lean kernel by the two AST-audited zero-float pure-
stdlib Python scripts (reproducible via python verify/verify_zero_float.py and python
verify/verify_cross_and_invariance.py on any standard Python 3 installation).


5    Certificate Audit Digest and Intermediate Tables
To make the certificate structure and Case-2 verification directly auditable from the manuscript
alone, Tables 2 and 3 list the complete inventory of all 16 PSD Gram blocks, all 12 Sflag classes
with their pairwise envelope weights uintF , and every exact per-popcount maximum used in
case2_all_172_configs_verified.


                                                    9
```

---

## Page 10

```text
Table 3: Exact certified integer tables for Case-2 audit: all 12 Sflag classes with envelope
          F (scale D = 10 ,
weights uint               8 P | Orb | = 697), and exact per-popcount maxima M
                                                                               out (p), Mmid (p),
Mflag (mf , p) (over L4 D = 7.68 × 10 ).
                                     10

            Sflag Classes (|c| ≥ 13, 12 classes)                         Mout (p) & Mmid (p) (over L4 D)
     CID         Rep    Pop     | Orb |          uint
                                                  F           p             Mout (p)                             Mmid (p)
      359    0x1FFF        13        96    33,723,265        0                     —                        39,253,172,736
      377    0x3DFF        13       192    33,978,785        1                     —                        28,913,280,144
      379    0x3FFD        13        64    31,278,569        2                     —                        29,330,574,048
      380    0x3FFF        14        32    35,672,011        3         36,550,776,816                       32,731,917,040
      392    0x6BFF        13        64    32,910,521        4         42,455,804,536                       57,887,721,088
      394    0x6FF7        13        48    29,873,667        5         44,101,107,780                       66,077,682,064
      396    0x6FFB        13        96    52,343,419        6         47,799,410,464                       86,709,197,472
      397    0x6FFF        14        48    51,967,894        7         50,271,297,492                       82,799,384,028
      398    0x7EFF        14        32    72,634,586        8         43,480,639,776                       82,928,945,888
      399    0x7FFE        14         8    26,814,094        9        54,527,610,512                        69,497,978,688
      400    0x7FFF        15        16    46,157,236       10                     —                        80,121,391,392
      401    0xFFFF        16         1    32,583,338    11/12                     —       72,316,259,056 / 79,802,515,392

                      mf          Mflag (mf , 13)   Mflag (mf , 14)      Mflag (mf , 15)    Mflag (mf , 16)
                        1        73,650,662,864     80,863,075,584      68,722,556,832      80,927,486,208
                        2        76,518,534,896     83,437,228,608      73,153,651,488      84,055,486,656
                        3        79,386,406,928     86,011,381,632      77,584,746,144      87,183,487,104
                        4        82,254,278,960     90,785,413,296      82,015,840,800      90,311,487,552
                        5       86,712,224,552      97,758,333,552      86,446,935,456      93,439,488,000



6    Open Problems
Open Problem 6.1 (Breaking 1/10 and Closing the Gap for γ5 ). Theorem 1.1 raises γ5 to
[0.080462855, 1/6]. Can lifting to Q6 (via Q4 → Q5 blocks and higher-dimensional Hamming-ball
/ Zero-Covering reductions) push γ5 past 1/10 = 0.10, or does a daisy-type construction (as
in [5] for d ≥ 6) exist showing γ5 < 1/6?

Open Problem 6.2 (Sharpening Finite-n Covering Array Lower Bounds). Can reducing the
diagonal constant K23 via trace-regularized SDP objectives bring the threshold for beating
the n = 12 covering array upper bound 33/512 on CAN(7, 12, 2)/212 below n = 200, yielding
improved explicit lower bounds for concrete finite binary covering array numbers CAN(n−5, n, 2)?


References
 [1] N. Alon, A. Krech, and T. Szabó, Turán’s theorem in the hypercube, SIAM J. Discrete Math.
     21 (2007), no. 1, 66–72.

 [2] R. Baber, Turán densities of hypercubes, arXiv:1201.3587 (2012).

 [3] C. J. Colbourn, Combinatorial aspects of covering arrays, Le Matematiche 59 (2004),
     no. 1–2, 125–172.

 [4] C. J. Colbourn, G. Kéri, P. P. Rivas Soriano, and J.-C. Schlage-Puchta, Covering and
     radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010),
     no. 11, 1158–1180.

 [5] D. Ellis, M.-R. Ivan, and I. Leader, Turán densities for daisies and hypercubes, Bull. London
     Math. Soc. (2024), arXiv:2401.16289.

 [6] D. Ellis, M.-R. Ivan, and I. Leader, Turán densities for small hypercubes, SIAM J. Discrete
     Math. 39 (2025), no. 2, 1363–1371, arXiv:2411.09445.



                                                              10
```

---

## Page 11

```text
[7] J. R. Johnson and J. Talbot, Vertex Turán problems in the hypercube, J. Combin. Theory
     Ser. A 117 (2010), no. 4, 463–469.

 [8] G. O. H. Katona, Two applications (for search theory and truth functions) of Sperner type
     theorems, Period. Math. Hungar. 3 (1973), 19–26.

 [9] D. J. Kleitman and J. Spencer, Families of k-independent sets, Discrete Math. 6 (1973),
     no. 3, 255–262.

[10] L. Eriksson, Certified Full-Q5 Flag-Algebra Bounds for Hypercube Vertex Turán Densities
     πv (Q3 ) and πv (C6 ) via Two-Tier Opposite-Face Pigeonhole Reduction, AIRR.SCIENCE
     Preprint ARR-2026-6WJNQG797D8KAT3M (2026).

[11] L. Eriksson, A Certified Full-Q5 Flag-Algebra Bound for the Q4 Vertex-Turán and Binary
     Covering Array Density: πv (Q4 ) < 1701/2000 (γ4 > 299/2000) via Two-Tier Opposite-Face
     Pigeonhole Reduction, AIRR.SCIENCE Preprint ARR-2026-0AS3B7AFDC99891X (2026).

[12] A. A. Razborov, Flag algebras, J. Symbolic Logic 72 (2007), no. 4, 1239–1282.




                                             11
```
