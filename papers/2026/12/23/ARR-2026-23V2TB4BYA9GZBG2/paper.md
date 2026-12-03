# Breaking the Clebsch Barrier on Erdős Problem #128: Unconditional Certified Sparse Halves in Triangle-Free Graphs via Non-Edge Bipartition Inequalities

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-23V2TB4BYA9GZBG2 v1 [Combinatorics] 3 Dec 2026


                                                                         Breaking the Clebsch Barrier on Erdős Problem
                                                                         #128: Unconditional Certified Sparse Halves in
                                                                         Triangle-Free Graphs via Non-Edge Bipartition
                                                                                          Inequalities
                                                                                                               Lluis Eriksson
                                                                                                 Independent Researcher, Östersund, Sweden
                                                                                                          editor@airr.science

                                                                                                             December 3, 2026


                                                                                                                   Abstract
                                                                             Erdős’s 1975 Sparse-Half Conjecture (Erdős Problem #128) asks whether every triangle-
                                                                         free graph G on n vertices contains an induced subgraph on ⌊n/2⌋ vertices with at most
                                                                         n2 /50 = 0.02 n2 edges. Writing βint (G) for the minimum of |E(G[S])|/n2 over subsets
                                                                         S ⊆ V (G) of size ⌊n/2⌋ and β(G) for its fractional relaxation, successive general upper bounds
                                                                         established β(G) ≤ 1/16 (uniform random half), β(G) ≤ 1/30 (Erdős–Faudree–Rousseau–
                                                                         Schelp, 1994), β(G) ≤ 1/36 (Krivelevich, 1995), and β(G) ≤ 27/1024 = 0.0263671875
                                                                         (Razborov, 2022, Sbornik: Mathematics 213(1):109–128, via order-8 flag algebras). As
                                                                         Razborov observed, 27/1024 is an exact structural barrier for edge-seeded halves combined
                                                                         with C4 -density bounds, attained by the 16-vertex Clebsch graph.
                                                                             We break the Clebsch barrier by deriving a Case-Free Bipartition Inequality that merges
                                                                         the u ≤ 1/2 and u ≥ 1/2 regimes of any vertex bipartition V = U ⊔D via a κ-weighted convex
                                                                         combination (κ ∈ [0, 1/2]), and converts the neighborhood union U = N (x1 ) ∪ N (x2 ) of any
                                                                         non-edge (x1 , x2 ) ∈ E2 into a degree-6 polynomial flag-algebra constraint family via AM–GM
                                                                         in the nontrivial density regime ρ ≥ 8β. On the Clebsch graph, this non-edge constraint
                                                                         drops the upper bound from 27/1024 = 0.0263671875 to 3/128 = 0.0234375. Combining this
                                                                         family with a complementary Non-Edge Disjoint-Neighborhood Vise, sharpened K2 and K1
                                                                         bounds, constructive V ⊤ V rational rounding in original flag coordinates, balanced blow-up
                                                                         invariance, and exact pipage rounding, we prove unconditionally for every finite triangle-free
                                                                         graph G on n ≥ 1 vertices (with no asymptotic n0 threshold):
                                                                          1. At flag-algebra order N = 7 (107 graphs), G has an induced subgraph on ⌊n/2⌋ vertices
                                                                             with at most 10000
                                                                                            259
                                                                                                 n2 = 0.0259 n2 edges, already improving Razborov’s order-8 record.
                                                                          2. At flag-algebra order N = 8 (410 graphs), G has an induced subgraph on ⌊n/2⌋ vertices
                                                                             with at most
                                                                                                              251 2
                                                                                                                   n = 0.0251 n2
                                                                                                             10000
                                                                              edges, improving 27/1024 by 640000
                                                                                                             811
                                                                                                                  = 0.0012671875 and closing 19.90% ( 4075
                                                                                                                                                      811
                                                                                                                                                           ) of the
                                                                              remaining gap to Erdős’s conjectured 1/50.
                                                                         Every analytical bridge—uniform half base case (ρ ≤ 8β), balanced blow-up invariance, exact
                                                                         pipage rounding for even and odd n ≥ 1, the Partition Two-Bounds Lemma, the vertex
                                                                         K1 bound, the Case-Free Bipartition Inequality (exact and AM–GM forms), the Disjoint
                                                                         Independent-Set Seeded Bounds, and all rational record comparisons—is formalized in Lean
                                                                         4.31.0 + Mathlib (16 theorems, zero sorry, zero native_decide, standard axioms only). We
                                                                         prove rigorously on paper that the explicit flag-algebra functional Lβ0 (WG ) is nonnegative on
                                                                         the step graphon WG of every finite triangle-free graph G with ρ(G) ≥ 8β0 and β(G) ≥ β0 > 0
                                                                         (including diagonal clone pairs), and release both exact rational certificates together with
                                                                         two distinct author-authored zero-float Python verification scripts for third-party execution.


                                                                                                                       1
```

---

## Page 2

```text
1      Introduction and Frontier Calibration
Among Paul Erdős’s classical questions quantifying how close a triangle-free graph must be
to bipartite [2, 3, 4], the Sparse-Half Conjecture—cataloged as Erdős Problem #128 [1]—asks
whether every triangle-free graph on n vertices contains an induced subgraph on half its vertices
with at most n2 /50 edges.

Definition 1.1 (Sparse-Half Constant and Fractional Relaxation). Let G = (V, E) be a finite
simple graph on n = |V | ≥ 1 vertices. Define the integral sparse-half constant

                                                                |E(G[S])|
                                      βint (G) :=     min                 ,
                                                       S⊆V         n2
                                                    |S|=⌊n/2⌋

and its fractional relaxation over H(V ) := {µ : V → [0, 1] :              v∈V µ(v) = n/2}:
                                                                       P

                                   1 X                            1 X X
                β(G) :=     min               µ(u)µ(v) =  min                Auv µ(u)µ(v),
                           µ∈H(V ) n2                    µ∈H(V ) 2n2
                                      uv∈E(G)                        u∈V v∈V


where A is the adjacency matrix of G. We write ρ(G) := 2|E(G)|
                                                         n2
                                                               for the normalized (blow-up
invariant) edge density of G.

     Erdős’s conjecture asserts that βint (G) ≤ 50
                                                 1
                                                    = 0.02 for every finite triangle-free graph G,
with conjectured extremal families given by balanced blow-ups of the 5-cycle C5 and the Petersen
graph (both achieving β = 1/50). The conjecture has been proved for several restricted classes—
including dense triangle-free graphs (ρ ≥ 2/5 − ε) by Keevash–Sudakov [6] and Norin–Yepremyan
[8], and graphs of girth ≥ 5, graphs with independence number ≥ 2n/5, graphs without induced
matchings of size 2, and strongly regular graphs by Razborov [10]. In full generality for arbitrary
triangle-free graphs, progress over the past half-century is summarized in Table 1.

Table 1: History of unconditional general upper bounds on βint (G) for all triangle-free graphs G.
    Reference                         Method                                  Exact    Decimal Gap to 1/50
    Folklore (Mantel + random half)   µ ≡ 1/2, ρ ≤ 1/2                         1/16   0.0625000   0.0425000
    EFRS (1994) [5]                   Local degree / neighborhood              1/30   0.0333333   0.0133333
    Krivelevich (1995) [7]            Max-cut / neighborhood                   1/36   0.0277778   0.0077778
    Razborov (2022) [10]              N = 8 flag alg. (K2 , C4 )            27/1024   0.0263672   0.0063672
    This paper (Thm. 1.2, N = 7) Non-edge bipartition (107 gr.) 259/10000 0.0259000 0.0059000
    This paper (Thm. 1.2, N = 8) Non-edge bipartition (410 gr.) 251/10000 0.0251000 0.0051000
    Erdős Conjecture [2]              Conjectured (C5 , Petersen)              1/50   0.0200000 0



The Clebsch obstruction at 27/1024. In [10], Razborov established β(G) ≤ 27/1024 by
combining 1-edge-seeded halves with flag-algebra bounds on C4 -densities, observing that “The
number 27/1024 here is not arbitrary, it reflects what can be achieved with a certain class of
methods, and the Clebsch graph is an extremal example for the resulting extremal problem.”
Specifically, for any edge x1 x2 ∈ E(G) in a triangle-free graph, A1 = N (x1 ) and A2 = N (x2 ) are
disjoint independent sets, yielding 2β ≤ 14 (ρ − eA1 ,A2 ) where eA1 ,A2 is the normalized density of
edges between A1 and A2 . On the 16-vertex 5-regular Clebsch graph (folded 5-cube on Z42 , where
vertices are adjacent iff their Hamming distance is 1 or 4), ρ = 5/16 and eA1 ,A2 = 13/128 on every
edge, so 18 (ρ − eA1 ,A2 ) = 1024
                              27
                                  . By contrast, β(Clebsch) = βint (Clebsch) = 1/64 = 0.015625: the
explicit 8-vertex subset S = {0, 1, 6, 7, 10, 11, 12, 13} ⊂ Z42 spans exactly 4 edges (4/256 = 1/64),
and conversely any µ = 12 1 + y ∈ H(Z42 ) has y ⊥ 1 and ∥y∥22 ≤ 4, so the smallest eigenvalue
λmin = −3 yields µ⊤ Aµ ≥ 14 (80) − 3∥y∥22 ≥ 8, i.e., β(Clebsch) ≥ 8/(2 · 162 ) = 1/64.

                                                       2
```

---

## Page 3

```text
Main results and explicit verification boundary.            Our main theorem improves 27/1024
unconditionally for every finite graph size n ≥ 1:
Theorem 1.2 (Unconditional Certified Sparse Halves). Every finite triangle-free graph G on
n ≥ 1 vertices satisfies
                                                    251
                            βint (G) ≤ β(G) ≤              = 0.0251,
                                                   10000
                                                                         251
i.e., G contains an induced subgraph on ⌊n/2⌋ vertices with at most 10000      n2 edges. Already at
flag-algebra order N = 7 (107 graphs), every finite triangle-free graph satisfies βint (G) ≤ β(G) ≤
 10000 = 0.0259.
  259


Remark 1.3 (Scope of Formal vs. Computer-Assisted Verification). We separate what is checked
inside the Lean 4 kernel from what is proved on paper or checked by exact-rational Python
scripts:
 • Lean 4.31.0 Kernel (16 theorems, zero sorry, standard axioms only): All elementary
   finite-graph and algebraic bridges of Sections 2 and 3—uniform half bound (ρ ≤ 8β),
   balanced blow-up invariance, exact pipage rounding for even and odd n ≥ 1, the Partition
   Two-Bounds Lemma, the vertex K1 bound, the Case-Free Bipartition Inequality (exact and
   AM–GM forms), the Disjoint Independent-Set Seeded Bounds, a quartic |x| envelope, and
   all rational record comparisons.
 • Paper Proof (Theorem 4.1 and Appendix A): Exact equivalence between the per-
   graph integer evaluation Lβ0 (H) and the step-graphon average Lβ0 (WG ), together with
   pointwise nonnegativity of every term of Lβ0 (WG ) whenever ρ(G) ≥ 8β0 and β(G) ≥ β0 > 0
   (including coinciding roots / diagonal clone pairs).
 • Author-Authored Zero-Float Exact Rational Verifiers: Enumeration of all 107
   (N = 7) and 410 (N = 8) unlabeled triangle-free graphs, constructive Gram assembly
   Q = V ⊤ V in exact original flag coordinates, nonnegativity of all linear multipliers, and strict
   negativity Lβ0 (H) ≤ −ε < 0 on every H ∈ FN , cross-checked by a second author-authored
   script against Read and Wilson’s Graph Atlas [11], NetworkX VF2 non-isomorphism,
   componentwise sign checks on C5 , Petersen, and Clebsch, and bit-for-bit exact Fraction
   unlabeling identity checks exercising 100% of all 18 (N = 7) and all 48 (N = 8) SOS types
   across 56 test graphs. Independent third-party execution is invited.
All Lean 4 sources, exact rational certificates, and both verification scripts are released under
the MIT License at https://github.com/lluiseriksson/erdos-128-sparse-halves (release
v1.0.2, commit d13f1f2).


2    Balanced Blow-Up Invariance and Exact Pipage Rounding
Unlike extremal theorems requiring n ≥ n0 , Erdős Problem #128 is blow-up invariant, eliminating
any asymptotic n0 threshold. All results in this section are formalized in Erdos128/Basic.lean
and Erdos128/BlowupAndPipage.lean.
Lemma 2.1 (Uniform Half Base Case; Lean: uniform_half_bound). For every finite graph G
on n ≥ 1 vertices, the constant weighting µ ≡ 1/2 lies in H(V ) and satisfies n12 uv∈E µ(u)µ(v) =
                                                                                 P

ρ(G)/8. Consequently, if ρ(G) ≤ 8β0 , then β(G) ≤ β0 .
Theorem 2.2 (Balanced Blow-Up Invariance; Lean: blowup_hasSparseHalfBound_iff). Let
G = (V, E) be a finite simple graph and let G[m] denote its balanced m-blow-up on V × [m]
(m ≥ 1), where (u, i) ∼ (v, j) iff u ∼ v in G. Then:
 1. If G is triangle-free, then G[m] is triangle-free (blowup_triangle_free); the converse also
    holds since G embeds as an induced subgraph of G[m].

                                                3
```

---

## Page 4

```text
2. ρ(G[m]) = ρ(G) (blowup_edgeDensity_eq).
 3. β(G[m]) = β(G).
                                                                                                   (m)
Proof. Statements (1) and (2) follow directly from the product adjacency definition A(u,i),(v,j) =
Auv . For (3), pulling back µ ∈ H(V ) via µ̃(u, i) := µ(u) gives µ̃ ∈ H(V × [m]) with the same
normalized edge weight, so β(G[m]) ≤ β(G). Conversely, given any µ̃ ∈ H(V × [m]), define the
fiber average µ(u) := m 1 Pm
                            i=1 µ̃(u, i) ∈ [0, 1]. Then  u∈V µ(u) = m
                                                                      1 P
                                                                         u,i µ̃(u, i) = |V |/2, and
                                                        P
           (m)
because A(u,i),(v,j) = Auv depends only on (u, v), the quadratic form factors directly into fiber
sums:
                                                                m             m
              1                              1                X           X           
                                       =
                    X                               X
                         A uv µ(u)µ(v)                   A uv      µ̃(u, i)      µ̃(v, j)
            2|V |2 u,v∈V                 2(|V |m)2 u,v∈V       i=1           j=1
                                                      1
                                           =
                                                            X
                                                              A(m) µ̃(p)µ̃(q).
                                                  2(|V |m) p,q pq
                                                          2


Hence β(G) ≤ β(G[m]).

Theorem 2.3 (Exact Pipage Rounding for All n ≥ 1, Even and Odd). For every finite graph
G = (V, E) on n ≥ 1 vertices and every µ ∈ H(V ), there exists an integral vertex subset S ⊆ V
of exact cardinality |S| = ⌊n/2⌋ such that
                                                          X
                                      |E(G[S])| ≤                 µ(u)µ(v).
                                                        uv∈E(G)

In particular, βint (G) ≤ β(G) for every finite graph G on n ≥ 1 vertices, with zero rounding
error even when n is odd (Lean: pipage_rounding_exists_half_subset).

Proof. Let F (µ) := {v ∈ V : 0 < µ(v) < 1}. Whenever |F (µ)| ≥ 2, choose distinct a, b ∈ F (µ)
and consider µt (a) = µ(a) + t, µt (b) = µ(b) − t, and µt (v) = µ(v) for v ∈  / {a, b}, valid
on [tlo , thi ] where tlo = max(−µ(a), µ(b) − 1) < 0 < min(1 − µ(a), µ(b)) = thi . Expanding
Q(µ) := uv∈E µ(u)µ(v) yields
           P


                 Q(µt ) − Q(µ) = t(La − Lb ) − 1ab∈E t2 ,                Lx :=
                                                                                  X
                                                                                          µ(v).
                                                                                 v:xv∈E

Since −1ab∈E t2 ≤ 0, setting t = tlo when La − Lb ≥ 0 and t = thi when La − Lb < 0 gives
Q(µt ) ≤ Q(µ) while forcing at least one of a, b into {0, 1}, strictly reducing |F (µ)|.
     By induction we reach µ′ ∈ H(V ) with Q(µ′ ) ≤ Q(µ) and |F (µ′ )| ≤ 1. Set S := {v ∈
V : µ′ (v) = 1}. If |F (µ′ )| = 0, then |S| = v µ′ (v) = n/2, so n is even, |S| = ⌊n/2⌋, and
                                                 P

|E(G[S])| = Q(µ′ ) ≤ Q(µ). If |F (µ′ )| = 1 with unique fractional vertex v0 , then |S|+µ′ (v0 ) = n/2
with 0 < µ′ (v0 ) < 1, forcing 2|S| < n < 2|S| + 2, i.e., n = 2|S| + 1 and |S| = ⌊n/2⌋ (with
µ′ (v0 ) = 1/2). Dropping µ′ (v0 ) to 0 only decreases or preserves Q, giving |E(G[S])| = Q(1S ) ≤
Q(µ′ ) ≤ Q(µ).

Definition 2.4 (Step-Graphon Sampling Distribution on Finite G). For any finite triangle-free
graph G = (V, E) on n ≥ 1 vertices and any integer N ≥ 1, let WG denote the i.i.d. uniform
sampling model ⃗v = (v1 , . . . , vN ) ∼ Unif(V N ) (with replacement). Since G is simple and triangle-
free, every tuple ⃗v ∈ V N (including tuples with repeated vertices, which are non-adjacent in
G) induces a triangle-free graph G[⃗v ] on [N ] with edges {i, j} iff vi ∼ vj in G. Define the exact
probability distribution over unlabeled triangle-free N -vertex graphs FN by

     p(H, WG ) :=         Pr          G[⃗v ] ∼        = lim p(H, G[m]),                   p(H, WG ) = 1.
                                                                                  X
                                             =H
                                                 
                     ⃗v ∼Unif(V N )                     m→∞
                                                                                 H∈FN



                                                         4
```

---

## Page 5

```text
Note that working directly with the finite sampling distribution p(H, WG ) requires no abstract
measurable graphon definition of β(W ): every inequality is applied directly to the finite graph
G itself, and Theorem 2.2 explains the connection to the blow-up limit G[m].

Corollary 2.5 (Zero-n0 Finite-Graph Contradiction Principle). Fix β0 > 0 and a function
Lβ0 : FN → R. Suppose that:

  1. For every finite triangle-free graph G on n ≥ 1 vertices with ρ(G) ≥ 8β0 and β(G) ≥ β0 ,

                                             p(H, WG ) Lβ0 (H) ≥ 0;
                                        X

                                      H∈FN


  2. maxH∈FN Lβ0 (H) ≤ −ε < 0.

Then βint (G) ≤ β(G) ≤ β0 for every finite triangle-free graph G on n ≥ 1 vertices.

Proof. If ρ(G) ≤ 8β0 , Lemma 2.1 gives β(G) ≤ β0 . Otherwise ρ(G) > 8β0 . If β(G) > β0 , then
condition (1) gives H∈FN p(H, WG ) Lβ0 (H) ≥ 0, whereas condition (2) and H∈FN p(H, WG ) =
                   P                                                     P

1 give H∈FN p(H, WG ) Lβ0 (H) ≤ −ε < 0, a contradiction. Thus β(G) ≤ β0 , and Theorem 2.3
       P

gives βint (G) ≤ β(G) ≤ β0 .


3     Non-Edge Bipartition and Disjoint-Neighborhood Inequalities
All inequalities in this section are formally proved in Erdos128/HalfBounds.lean. For subsets
A, B ⊆ V of a finite graph G = (V, E) on n vertices, write r(A, B) := n12 x∈A y∈B Axy ,
                                                                             P     P

rA := r(A, A) = 2|E(G[A])|
                    n2
                           , and eA,B := 2r(A, B) when A ∩ B = ∅ (the normalized ordered-pair
density of edges between A and B, matching ρ = rA + eA,B + rB when V = A ⊔ B).

3.1    The Partition Two-Bounds Lemma and Vertex K1 Bound
Lemma 3.1 (Partition Two-Bounds Lemma; Lean: partition_two_bounds_le_half). Let
G = (V, E) be a finite graph with β(G) ≥ β, and let V = U ⊔ D be any bipartition with
u := |U |/n ≤ 1/2. Then both of the following inequalities hold:

                                   8(1 − u)2 β ≤ rD ,                                               (1)
                                   8(1 − u) β ≤ rU + (1 − 2u)ρ.
                                             2
                                                                                                    (2)

By symmetry (swapping U ↔ D), whenever u ≥ 1/2 both 8u2 β ≤ rU and 8u2 β ≤ rD + (2u − 1)ρ
hold.

Proof. Since u ≤ 1/2, we have 1 − u ≥ 1/2 > 0. Setting µ1 = 0 on U and µ1 = 2(1−u)
                                                                                 1
                                                                                     ∈ [0, 1]
on D defines µ1 ∈ H(V ) with normalized edge weight 8(1−u)2 rD , giving (1). Setting µ2 = 1
                                                         1

on U and µ2 = α := 1/2−u
                       1−u ∈ [0, 1/2] on D defines µ2 ∈ H(V ) with normalized edge weight
2 (rU + 2αr(U, D) + α rD ); multiplying by 8(1 − u) gives
1                    2                             2


              8(1 − u)2 β ≤ 4(1 − u)2 rU + 4(1 − u)(1 − 2u)r(U, D) + (1 − 2u)2 rD .

Taking (1 − θ) · (1) + θ · (above) with θ := 2(1−u)
                                                1
                                                    ∈ [ 12 , 1] yields

                                                        1 − 2u        (1 − 2u)2 
8(1 − u)2 β ≤ 2(1 − u) rU + (1 − 2u) · 2r(U, D) +                  +               rD = rU + (1 − 2u)ρ,
                                                        2(1 − u)        2(1 − u)

since ρ = rU + 2r(U, D) + rD and 2(1 − u) = 1 + (1 − 2u).


                                                   5
```

---

## Page 6

```text
Corollary 3.2 (Vertex K1 Neighborhood Bound; Lean: vertex_neighborhood_bound). If G is
triangle-free and β(G) ≥ β > 0, then every vertex v ∈ V has normalized degree dv := |N (v)|/n <
1/2 (otherwise the independent set N (v) forces β(G) = 0) and satisfies

                                    8(1 − dv )2 β ≤ (1 − 2dv )ρ.

Proof. Apply (2) to U = N (v), which is independent (rU = 0) because G is triangle-free.

3.2    The Case-Free Bipartition Inequality
Piecewise inequalities conditioned on the sign of 1 − 2u cannot be directly averaged over an
E2 -rooted pair (x1 , x2 ) in polynomial flag algebras. The following one-parameter family of
convex combinations merges both regimes u ≤ 1/2 and u ≥ 1/2 into a single case-free inequality.

Proposition 3.3 (Case-Free Bipartition Inequality). Let G = (V, E) satisfy β(G) ≥ β, let
V = U ⊔ D be any bipartition with u = |U |/n ∈ [0, 1], and write s := 1 − 2u ∈ [−1, 1]. For every
κ ∈ [0, 1/2] (Lean: universal_partition_bound_exact):
                                 1                                     ρ     
                2β(1 + s2 ) ≤      (rU + rD ) + κs(rD − rU ) − κs2 ρ +    − 4β |s|.             (3)
                                 2                                      2
Moreover, whenever ρ ≥ 8β, for every λ > 0 and every κ ∈ [0, 1/2] (Lean: universal_
partition_amgm_bound):

                             1                                     ρ       s2   λ
             2β(1 + s2 ) ≤     (rU + rD ) + κs(rD − rU ) − κs2 ρ +    − 4β       +    .         (4)
                             2                                      2         2λ 2
Proof. Suppose u ≤ 1/2, so |s| = s = 1 − 2u ≥ 0. Since κ ∈ [0, 1/2] and s ∈ [0, 1], both weights
w1 := 12 + κs and w2 := 12 − κs are nonnegative and sum to 1. Taking w1 · (1) + w2 · (2) gives
                                        1               1       
                        8(1 − u)2 β ≤         + κs rD +        − κs (rU + sρ).
                                          2                2
Using 8(1 − u)2 = 2(1 + s)2 = 2(1 + s2 ) + 4s and moving 4βs to the right-hand side yields (3).
    If instead u ≥ 1/2, then |s| = −s = 2u − 1 ≥ 0. Applying 12 + κ|s| to 8u2 β ≤ rU and
2 − κ|s| to 8u β ≤ rD + |s|ρ, and using 8u = 2(1 + |s|) = 2(1 + s ) + 4|s| together with
1              2                               2              2         2

κ|s|(rU − rD ) = κs(rD − rU ), yields the identical inequality (3).
                                                                                 s2
    Finally, when ρ ≥ 8β, the factor ρ2 − 4β is nonnegative, so replacing |s| by 2λ + λ2 (λ > 0)
gives (4).

Breaking the Clebsch barrier. Apply Proposition 3.3 to any distinct non-edge (x1 , x2 )
of the 16-vertex Clebsch graph, setting U := N (x1 ) ∪ N (x2 ) and D := V \ U . Since every
non-adjacent pair in the Clebsch graph shares exactly 2 common neighbors, |U | = 5 + 5 − 2 = 8,
so u = 1/2 and s = 1 − 2u = 0. Direct counting gives |E(U )| = 6 and |E(D)| = 6 (each of the
3 vertices in N (x1 ) \ N (x2 ) has 2 neighbors in N (x2 ) \ N (x1 )), so rU = rD = 12/256 = 3/64.
Plugging s = 0 into (3) yields
             1              3                     3                 27
      2β ≤     (rU + rD ) =        =⇒    β ≤         = 0.0234375 <      = 0.0263671875.
             2              64                   128               1024
Under WClebsch , diagonal pairs (x1 , x1 ) are also non-edges (with U = N (x1 ), u = 5/16, s = 3/8).
While Proposition 3.3 holds validly for diagonal pairs as well, multiplying (4) by nonnegative
E2 -rooted flag densities such as 1z∼x1 ,z̸∼x2 (which vanishes when x1 = x2 ) concentrates weight
onto distinct non-edges where the tighter Clebsch bound 3/128 is realized.



                                                  6
```

---

## Page 7

```text
3.3    Disjoint Independent-Set Seeded Bounds (Unifying K2 and Non-Edge
       Vise)
Proposition 3.4 (Disjoint Independent-Set Seeded Bounds). Let G = (V, E) satisfy β(G) ≥ β >
0, and let A1 , A2 ⊆ V be two disjoint independent sets of normalized sizes a1 = |A1 |/n ≤ 1/2 and
a2 = |A2 |/n ≤ 1/2, with d := 1 − a1 − a2 > 0. Write eA1 ,A2 := 2r(A1 , A2 ) and rgood := ρ − eA1 ,A2 .
Then (Lean: disjoint_indep_seeded_bounds):
                                              1            1       
                                   2d2 β ≤          − a1          − a2 rgood ,                            (5)
                                                2            2
                                              1
                                      2β ≤      rgood .                                                   (6)
                                              4

Proof. Set B := V \ (A1 ∪ A2 ), γ1 := 1/2−a d
                                               1
                                                 ≥ 0, and γ2 := 1/2−ad
                                                                       2
                                                                         ≥ 0, noting γ1 + γ2 = 1 and
hence γ1 , γ2 ∈ [0, 1]. The fractional half µ1 putting weight 1 on A1 , 0 on A2 , and γ1 on B gives
2β ≤ 2γ1 r(A1 , B) + γ12 rB (since rA1 = 0). Symmetrically, µ2 putting 0 on A1 , 1 on A2 , and γ2
on B gives 2β ≤ 2γ2 r(A2 , B) + γ22 rB . Taking γ2 · (first) + γ1 · (second) yields

                 2β ≤ γ1 γ2 2r(A1 , B) + 2r(A2 , B) + (γ1 + γ2 )rB                   = γ1 γ2 rgood ,
                                                                                 


since rA1 = rA2 = 0 implies rgood = ρ − 2r(A1 , A2 ) = 2r(A1 , B) + 2r(A2 , B) + rB . Multiplying
by d2 proves (5), and γ1 γ2 ≤ 41 (γ1 + γ2 )2 = 41 proves (6).

    Proposition 3.4 yields four flag-algebra constraint families in triangle-free graphs:

  1. Edge Bound (K2 -SOS): On an edge (x1 , x2 ) ∈ K2 , A1 = N (x1 ) and A2 = N (x2 ) are
     disjoint independent sets; (6) gives 14 (ρ − eA1 ,A2 ) − 2β ≥ 0 (leaving 4 vertices at N = 8 for
     a 10 × 10 K2 -SOS multiplier).
  2. Sharpened Edge Bound (shE-SOS): On (x1 , x2 ) ∈ K2 , (5) gives ( 12 − a1 )( 12 − a2 )(ρ −
     eA1 ,A2 ) − 2d2 β ≥ 0 (leaving 2 vertices at N = 8 for a 3 × 3 K2 -SOS multiplier).
  3. Non-Edge Disjoint-Neighborhood Vise (V4 -SOS): On any non-edge (x1 , x2 ) ∈ E2
     (including x1 = x2 , where A2 = ∅), set A1 := N (x1 ) and A2 := N (x2 ) \ N (x1 ). Both
     are independent sets (since G is triangle-free), they are disjoint by construction, and
     U := A1 ⊔ A2 = N (x1 ) ∪ N (x2 ) has rU = eA1 ,A2 because rA1 = rA2 = 0. Hence (6) gives
      4 (ρ − rU ) − 2β ≥ 0 (leaving 4 vertices at N = 8 for a 15 × 15 E2 -SOS multiplier).
      1


  4. Sharpened Non-Edge Vise (V6 -lin): On (x1 , x2 ) ∈ E2 with the same A1 , A2 , (5) gives
     ( 12 − e1 )( 12 − b)(ρ − rU ) − 2d2 β ≥ 0 (where e1 = |N (x1 )|/n, b = |N (x2 ) \ N (x1 )|/n, d = 1 − u),
     paired with all 15 size-4 E2 -flag linear multipliers.

Proposition 3.3 pushes rU upward (with positive coefficient 12 − κs), whereas the Non-Edge Vise
pushes rU downward (via ρ − rU ), creating a two-sided constraint on non-edge neighborhood
densities.


4     Exact Step-Graphon Transfer and Certificate Construction
Following Razborov’s flag algebra framework [9], let FN be the set of unlabeled triangle-free
graphs on N vertices (|F7 | = 107, |F8 | = 410). Fix β0 > 0, nonnegative scalar αρ ≥ 0,
                                   ≥0 , yV6 ∈ R≥0 , yK1 ∈ R≥0 , and positive-semidefinite matrices
nonnegative linear vectors yλ,κ ∈ R15          15          12

Qτ ⪰ 0 (for the 48 triangle-free types τ of sizes t ∈ {0, 2, 4, 6}), RK2 ⪰ 0 (10 × 10), RshE ⪰ 0
(3 × 3), Rλ,κ ⪰ 0 (4 × 4), and RV4 ⪰ 0 (15 × 15). Let ∆UP (λ, κ; β0 ) denote the RHS minus LHS




                                                       7
```

---

## Page 8

```text
of (4) at β = β0 . Define the order-8 flag-algebra functional

Lβ0 := αρ (ρ − 8β0 ) +                          ⊤
                              Jvτ⊤ Qτ vτ Kτ + JvK                 (ρ − eA1 ,A2 ) − 2β0 KK2
                          X
                                                                1
                                                                                      
                                                      R v
                                                  2 ,4 K2 K2 ,4 4
                           τ
               ⊤
          + JvK2 ,3 RshE vK2 ,3 ( 12 − a1 )( 12 − a2 )(ρ − eA1 ,A2 ) − 2d2 β0 KK2
                                                                              

                       ⊤              ⊤
          +                vE2 ,4 + vE                   · ∆UP (λ, κ; β0 )KE2
              X                                        
                    J yλ,κ                 R v
                                       2 ,3 λ,κ E2 ,3
            (λ,κ)∈P
              ⊤
          + JvE              1
                               (ρ − rU ) − 2β0 KE2 + JyV⊤6 vE2 ,4 ( 21 − e1 )( 21 − b)(ρ − rU ) − 2d2 β0 KE2
                                                                                                       
                   R v
               2 ,4 V4 E2 ,4 4
              ⊤
          + JyK         (1 − 2dv )ρ − 8(1 − dv )2 β0 KK1 .                                                  (7)
                                                       
                 v
                1 K1 ,4


(The exact combinatorial definitions of all multiplier flag vectors vK2 ,4 , vK2 ,3 , vE2 ,4 , vE2 ,3 , vK1 ,4
and the analogous N = 7 functional are given in Appendix A.)
    We now prove condition (1) of Corollary 2.5 directly for the exact per-graph evaluation
Lβ0 (H) specified in Appendix A and implemented in verify_zero_float.py.

Theorem 4.1 (Step-Graphon Transfer and Pointwise Nonnegativity). Let G = (V, E) be any
finite triangle-free graph on n ≥ 1 vertices satisfying ρ(G) ≥ 8β0 and β(G) ≥ β0 > 0. Let Lβ0 (H)
(H ∈ F8 ) be the exact per-graph unlabeling evaluation of (7) defined in Appendix A (with αρ ≥ 0,
all linear multipliers entrywise ≥ 0, all Gram matrices PSD, and all (λ, κ) ∈ P satisfying λ > 0,
0 ≤ κ ≤ 1/2). Then:
                                  p(H, WG ) Lβ0 (H) = Lβ0 (WG ) ≥ 0.                           (8)
                              X

                               H∈F8

The identical conclusion holds for the N = 7 functional over F7 .

Proof. Let ⃗v = (v1 , . . . , v8 ) ∼ Unif(V 8 ) be eight i.i.d. uniform vertices of G. By Definition 2.4 and
permutation symmetry of ⃗v , averaging any role-indicator function F (G[⃗v ]) over all 8! permutations
of [8] and then taking expectation over H = G[⃗v ] ∼ p(·, WG ) equals E⃗v∼Unif(V 8 ) [F (G[⃗v ])]
identically. Because the coordinates of ⃗v are mutually independent on V 8 , conditioning on any
root subtuple ⃗x leaves the remaining vertex blocks mutually conditionally independent and i.i.d.
uniform on V . We verify both the exact expectation identity and pointwise nonnegativity for
each of the nine terms in (7):

  1. Edge density: For (v1 , v2 ) ∼ Unif(V 2 ), E[Av1 v2 ] = 2|E|
                                                              n2
                                                                  = ρ(G), so the first term equals
     αρ (ρ(G) − 8β0 ) ≥ 0.
  2. Standard SOS blocks (t ∈ {0, 2, 4, 6}, ℓ = (8 + t)/2, m = ℓ − t): Partition [8] into roots
     ⃗x (size t) and two disjoint m-blocks A, B. Conditioning on ⃗x inducing τ , A and B are i.i.d.
      uniform in V m , so the rooted flag indices f (⃗x, A) and f (⃗x, B) are conditionally independent
     with identical probability vector pτ (⃗x). Hence
                                                             1 X
                   E 1G[⃗x]=τ Qτ [f (⃗x, A), f (⃗x, B)] =         pτ (⃗x)⊤ Qτ pτ (⃗x) ≥ 0,
                                                      
                                                             nt t⃗x∈V
                                                                   x]=τ
                                                                 G[⃗


     since Qτ = D−2 Vτ⊤ Vτ ⪰ 0.
  3. Degree and remainder positivity on G: Because G is triangle-free and β(G) ≥ β0 > 0:

      • Every vertex v ∈ V has dv < 1/2 (otherwise N (v) is an independent set of size ≥ n/2,
        forcing β(G) = 0).
      • Every edge (x1 , x2 ) ∈ V 2 has x1 ̸= x2 (G is loopless), A1 = N (x1 ) and A2 = N (x2 )
        disjoint independent sets with a1 , a2 < 1/2, and d = 1 − a1 − a2 > 0 (if d = 0, then
        V = A1 ⊔ A2 is bipartite, so max(a1 , a2 ) ≥ 1/2, forcing β(G) = 0).


                                                       8
```

---

## Page 9

```text
• Every non-edge (x1 , x2 ) ∈ V 2 —explicitly including diagonal clone pairs x1 = x2 —has
       A1 = N (x1 ) and A2 = N (x2 ) \ N (x1 ) disjoint independent sets (when x1 = x2 , A2 = ∅,
       b = 0 ≤ 1/2, U = N (x1 ), rU = 0), with e1 = |A1 |/n < 1/2, b = |A2 |/n ≤ |N (x2 )|/n <
       1/2, and d = 1 − e1 − b = 1 − u > 0 (if u = 1, then V = A1 ⊔ A2 is bipartite, forcing
       β(G) = 0).

 4. Rooted K2 terms (K2 -SOS and shE-SOS): Partition [8] into roots (x1 , x2 ) and three
    disjoint pairs (y1 , y2 ), (w1 , w2 ), (z1 , z2 ). Conditioning on an edge x1 ∼ x2 , the three pairs
    are mutually conditionally independent on V 2 :

     • E[1good (y1 , y2 ) | x1 , x2 ] = ρ − eA1 ,A2 , where 1good (y1 , y2 ) := Ay1 y2 1 − 1y1 ∈A1 ,y2 ∈A2 −
       1y1 ∈A2 ,y2 ∈A1 ;
     • E[RK2 [fA , fB ] | x1 , x2 ] = pK2 ,4 (x1 , x2 )⊤ RK2 pK2 ,4 (x1 , x2 ) ≥ 0;
     • E[RshE [pat(w1 ), pat(w2 )] | x1 , x2 ] = pK2 ,3 (x1 , x2 )⊤ RshE pK2 ,3 (x1 , x2 ) ≥ 0;
     • E 41 (1 − 21z1 ∈A1 )(1 − 21z2 ∈A2 ) | x1 , x2 = ( 12 − a1 )( 12 − a2 ) and E[1z1 ,z2 ∈B | x1 , x2 ] = d2 .
                                                      


    By conditional independence and Proposition 3.4 (applied to A1 , A2 with a1 , a2 < 1/2,
    d > 0), both terms equal n12 x1 ∼x2 of a product of two nonnegative numbers, hence are
                                P

    ≥ 0.
 5. Rooted E2 Universal Partition terms (linear 15 and SOS 4 × 4): Conditioning on
    any non-edge x1 ̸∼ x2 (including x1 = x2 ), set U = N (x1 ) ∪ N (x2 ), D = V \ U , ui := 1zi ∈U ,
    si := 1 − 2ui ∈ {−1, +1}, and u′i := 1yi ∈U . By conditional independence of (y1 , y2 ), (w1 , w2 ),
    and (z1 , z2 ):

     • E[s1 s2 | x1 , x2 ] = (1 − 2u)2 = s2 and E[ 12 (s1 + s2 ) | x1 , x2 ] = s;
     • E[Ay1 y2 | x1 , x2 ] = ρ, E[Ay1 y2 1u′1 =u′2 | x1 , x2 ] = rU + rD , and E[Ay1 y2 1u′1 =u′2 (1 − 2u′1 ) |
       x1 , x2 ] = rD − rU (since 1 − 2u′1 = +1 on D and −1 on U );
     • For the nonnegative multiplier weight,
                                                          ⊤
        E yλ,κ [fA ]+Rλ,κ [pat(w1 ), pat(w2 )] x1 , x2 = yλ,κ pE2 ,4 (x1 , x2 )+pE2 ,3 (x1 , x2 )⊤ Rλ,κ pE2 ,3 (x1 , x2 ) ≥ 0.
                                                              


    Multiplying and summing over (λ, κ) ∈ P, each root pair contributes a nonnegative weight
    times ∆UP (λ, κ; β0 ) ≥ 0 (by Proposition 3.3 and ρ(G) ≥ 8β0 ).
 6. Rooted E2 Non-Edge Vise (V4 -SOS and V6 -lin): Conditioning on any non-edge x1 ̸∼ x2
    (including x1 = x2 ), E[Ay1 y2 (1 − 1u′1 =u′2 =1 ) | x1 , x2 ] = ρ − rU , E[ 14 (1 − 21z1 ∈A1 )(1 − 21z2 ∈A2 ) |
    x1 , x2 ] = ( 12 − e1 )( 12 − b), and E[1z1 ,z2 ∈D | x1 , x2 ] = d2 . By step (3) and Proposition 3.4,
    both terms are ≥ 0.
 7. Rooted Vertex K1 linear terms (12 flags): Partition [8] into root v, triple (w0 , w1 , w2 ),
    pair (y1 , y2 ), and pair (z1 , z2 ). Conditioning on v ∈ V , E[ 12 ((1 − 2Avz1 ) + (1 − 2Avz2 ))Ay1 y2 |
    v] = (1 − 2dv )ρ, E[(1 − Avz1 )(1 − Avz2 ) | v] = (1 − dv )2 , and E[yK1 [f (v; w0 , w1 , w2 )] | v] =
     ⊤ p
    yK 1 K1 ,4
               (v) ≥ 0. By Corollary 3.2 (dv < 1/2), every v ∈ V contributes a nonnegative
    product.

Summing all nine nonnegative expectations proves (8). The N = 7 case follows verbatim with
7-vertex partitions.

Symmetry-reduced SDP solving and constructive rational rounding. At N = 8, the
48 triangle-free types across t ∈ {0, 2, 4, 6} include two large blocks of dimensions 177 (t = 4,
E4 ) and 110 (t = 4, K2 ⊔ E2 ). Decomposing each type’s flag space into joint eigenspaces of
commuting involutions in Aut(τ ) splits 177 → [78, 38, 38, 23] and 110 → [45, 20, 28, 17], reducing


                                                           9
```

---

## Page 10

```text
the Clarabel interior-point solve time from > 300 s to ≈ 40 s. No symmetry basis is trusted
during verification: every dual PSD block Qsym  τ ⪰ 0 is lifted back to original flag coordinates
via Qorig = B   Q sym B ⊤ , eigendecomposed into P (√µ u )(√µ u )⊤ (µ > 10−9 ), and rounded
     τ        τ   τ    τ                          k    k k      k k      k
entrywise at integer scale D = 105 to exact integer rows Vτ ∈ Zrτ ×nτ . During verification, every
PSD matrix is formed constructively as Qτ = D−2 Vτ⊤ Vτ ⪰ 0 directly in original flag coordinates.


      Table 2: Summary of the two exact rational constructive V ⊤ V certificates (D = 105 ).
    Certificate                  N    |FN |   Bound β0    Squares (SOS/Root)         Exact Margin ε = − maxH Lβ0 (H)
                                                                                       111141502497043
    erdos128_n7_259_10000.json    7    107 259/10000           353 / 3 (18 blk)      137500000000000000
                                                                                                        ≈ 8.083 × 10−4
                                                                                      191457020617963
    erdos128_n8_251_10000.json    8    410 251/10000         1685 / 88 (48 blk)      315000000000000000
                                                                                                        ≈ 6.078 × 10−4


    The full SHA-256 digests of the two certified JSON artifacts are:

 • erdos128_n7_259_10000.json (38.6 KB):
      7d8805eef6ab694605b6815ac9c2aca3f39d0fad125f5a78fcbe1fa32254bb74

 • erdos128_n8_251_10000.json (415.4 KB):
      1880ac353e88354b6962e310d610b242043573bb8644ad5007bc7021beb14eee

The exact rational (λ, κ) grids archived in the two JSON certificates are:
                             n                                     o     n       o
                  PN =7 =        50 , 20 , 10 , 50 , 10 , 20 , 1
                                 1    1    1    9    3 11
                                                                       × 0, 12       (14 pairs),
                             n                                           o     n       o
                  PN =8 =         1    1    1     9    3 1 21 3
                                 100 , 40 , 20 , 100 , 20 , 4 , 50 , 4       × 0, 12       (16 pairs),

all satisfying λ > 0 and κ ∈ [0, 1/2]. In ablation tests at N = 8, retaining only the K2 and
K1 constraints reproduces Razborov’s barrier at β = 27/1024 = 0.0263672, confirming that
the non-edge bipartition and vise families are essential to cross below 27/1024. (As unrounded
numerical evidence only, the full N = 8 floating-point SDP plateaus near β ≈ 0.02507, below
which this constraint set becomes infeasible; we round conservatively to the clean rational
251/10000 = 0.0251 with strict margin εN 8 > 6 × 10−4 .)


5     Exact Zero-Float Verification, Graphon Diagnostics, and Lean
      4 Audit
To guard against enumeration, sign, normalization, or floating-point bugs, we provide three
distinct author-authored verification layers (all executable via the public MIT repository for
independent third-party reproduction).

5.1     Layer 1: AST-Audited Pure-Stdlib Zero-Float Verifier
The script verify_zero_float.py (under verify/) uses only the Python standard library (ast,
fractions, math.lcm, and arbitrary-precision int). Before running any mathematical check,
it parses its own source tree via ast.parse and asserts zero floating-point literals and zero
references to float. It then:

 1. Recursively generates all unlabeled triangle-free graphs on 1 to 8 vertices from scratch,
    confirming |F7 | = 107 and |F8 | = 410;
 2. Verifies αρ ≥ 0, nonnegativity of every linear multiplier, and λ > 0, 0 ≤ κ ≤ 1/2 for every
    bipartition term;
 3. Assembles every PSD matrix constructively as Q = V ⊤ V in exact integers;


                                                          10
```

---

## Page 11

```text
4. Evaluates Lβ0 (H) in exact integer/rational arithmetic (via LCM-scaled integer accumulators
    at scale 7! = 5040 for N = 7 and 8! = 40320 for N = 8; see Appendix A) on every H ∈ FN ,
    certifying maxH∈F7 L259/10000 (H) = −εN 7 < 0 and maxH∈F8 L251/10000 (H) = −εN 8 < 0 in
    ≈ 25 s.

5.2    Layer 2: Atlas Cross-Check, Graphon Sign Checks, and Unlabeling
       Identities
The second script verify_cross_and_graphons.py (under verify/) executes three diagnostic
layers:

 1. OEIS A006785 and Read–Wilson Graph Atlas: Confirms |F1 |, . . . , |F8 | = 1, 2, 3, 7, 14, 38, 107, 410,
    establishes a 1-to-1 canonical bijection with all 107 triangle-free 7-vertex graphs in Read and
    Wilson’s Graph Atlas [11] (via NetworkX’s graph-atlas generator), and confirms via VF2
    isomorphism testing that all 410 generated 8-vertex graphs are triangle-free and pairwise
    non-isomorphic.
 2. Componentwise Sign Audit on C5 , Petersen, and Clebsch: Directly evaluates every
    non-SOS constraint family of (7) on the exact step graphons WC5 (ρ = 2/5, β = 1/50),
    WPetersen (ρ = 3/10, β = 1/50), and WClebsch (ρ = 5/16, β = 1/64) at their true β = βtrue (G).
    Every component evaluates ≥ 0 in exact Fraction arithmetic (Table 3), verifying sign
    conventions on genuine graphons (while strict negativity Lβ0 (WG ) ≤ −εN 8 < 0 is evaluated
    at β0 = 251/10000).
 3. Full-Type Bit-for-Bit Unlabeling Identities (N = 7 and N = 8): For an m-vertex
    triangle-free graph G, the exact distribution p(H, WG ) over FN is computed via exact
    multinomial compositions of N into m parts, and we verify exact Fraction equality

                               p(H, WG ) Lper-graph (H) = Ldirect-graphon (WG )
                          X
                                          β0               β0
                        H∈FN

      against an independent direct-graphon evaluator (which evaluates every constraint formula
      directly from vertex degrees and neighborhoods on V (G) without using any N ! unlabeling
      multiplicities):

      • Order N = 7 (β0 = 259/10000): Verified bit-for-bit on all 14 unlabeled 5-vertex triangle-
        free graphs plus the non-regular 6-vertex blow-up Asym_C5_6v (15/15 test graphs),
        exercising 18/18 (100%) of all N = 7 SOS types, all 6 non-SOS constraint families, and
        53/107 graphs in F7 .
      • Order N = 8 (β0 = 251/10000): Verified bit-for-bit on C5 , Asym_C5_6v, all 38 unlabeled
        6-vertex triangle-free graphs, and C7 (41/41 test graphs), exercising 48/48 (100%) of all
        N = 8 SOS types—including every single one of the 38 t = 6 types (both twin-free and
        twin-bearing)—all 8 non-SOS constraint families, and 190/410 graphs in F8 .


5.3    Layer 3: Lean 4.31.0 Formalization Audit
The Lean 4.31.0 + Mathlib project (modules Basic, BlowupAndPipage, and HalfBounds un-
der Erdos128/) builds with zero errors, zero warnings, zero sorry, zero admit, and zero
native_decide. Running lake env lean CheckAxioms.lean confirms that all 16 exported
theorems depend exclusively on the standard Lean axioms (propext, Classical.choice,
Quot.sound), with blowup_triangle_free depending on no axioms at all; see Table 4.




                                                11
```

---

## Page 12

```text
Table 3: Componentwise sign diagnostic of the N = 8 certificate evaluated directly on WG
at β = βtrue (G) (exact Fraction ≥ 0, truncated to 10 decimals; checks sign conventions only,
whereas certificate validity uses β0 = 251/10000).
       Constraint Family                    C5 (β = 1/50)     Petersen (β = 1/50)      Clebsch (β = 1/64)
       αρ (ρ − 8β)                         +0.0000000012           +0.0000000007           +0.0000000009
       K2 -SOS (10 × 10)                   +0.0000000000           +0.0163819388           +0.0370434743
       shE-SOS (3 × 3)                     +0.0000000000           +0.0000000068           +0.0000000186
       E2 Bipartition (lin, 15)            +0.2249296648           +0.0225497822           +0.1621219997
       E2 Bipartition (SOS, 4 × 4)         +0.0000244935           +0.0000195548           +0.0000568552
       Non-Edge Vise V4 -SOS (15 × 15)     +0.0000000664           +0.0000000057           +0.0000000037
       Non-Edge Vise V6 -lin (15)          +0.0000000100           +0.0000000168           +0.0000000222
       Vertex K1 -lin (12)                 +0.0000000084           +0.0000000131           +0.0000000183



Table 4: Lean 4.31.0 formalized theorems audited in CheckAxioms.lean (standard axioms only).
    Module            Theorem Identifier                   Formalized Mathematical Statement
    Basic             uniform_half_bound                   ρ(G) ≤ 8β =⇒ HasSparseHalfBound G β
    BlowupAndPipage   blowup_triangle_free                 TriangleFree G =⇒ TriangleFree G[m]
    BlowupAndPipage   blowup_edgeDensity_eq                ρ(G[m]) = ρ(G) for all m ≥ 1
    BlowupAndPipage   blowup_hasSparseHalfBound_iff        β(G[m]) ≤ β ⇐⇒ β(G) ≤ β for all m ≥ 1
    BlowupAndPipage   pipage_rounding_exists_half_subset   ∃S, |S| = ⌊n/2⌋ ∧ e(G[S]) ≤ Q(µ) (even/odd)
    BlowupAndPipage   exists_sparse_half_subset            β(G) ≤ β =⇒ ∃S, |S| = ⌊n/2⌋ ∧ e(G[S]) ≤ βn2
    HalfBounds        partition_two_bounds_le_half         u ≤ 1/2 =⇒ 8(1 − u)2 β ≤ rD ∧ rU + (1 − 2u)ρ
    HalfBounds        vertex_neighborhood_bound            N (v) indep., dv ≤ 1/2 =⇒ 8(1 − dv )2 β ≤ (1 − 2dv )ρ
    HalfBounds        universal_partition_bound_exact      Case-free exact |1 − 2u| bipartition bound (3)
    HalfBounds        universal_partition_amgm_bound       Polynomial AM–GM form (4) under ρ ≥ 8β
    HalfBounds        disjoint_indep_seeded_bounds         Unified sharpened (5) & Razborov/Vise (6)
    HalfBounds        ramanujan_quartic_abs_bound          Hermite-type quartic |x| envelope on [0, 1] (Sec. 6)
    HalfBounds        record_beats_razborov_n7/n8          259/10000 < 27/1024; gap 811/640000
    HalfBounds        clebsch_barrier_broken               3/128 < 27/1024
    HalfBounds        gap_closure_over_19_9_percent        (27/1024 − 251/10000)/(27/1024 − 1/50) = 811/4075



6    Limitations and Open Problems
While Theorem 1.2 closes 19.90% of the gap between Razborov’s 27/1024 and Erdős’s conjectured
1/50, a gap of 0.0051 remains. Furthermore, only the elementary finite-graph and algebraic
bridges are currently verified inside the Lean 4 kernel, while the 107-graph (N = 7) and 410-
graph (N = 8) flag-algebra checks rest on our two author-authored zero-float Python scripts
and Theorem 4.1. Three concrete directions remain open:

Open Problem 6.1 (Higher-Order Push with Quartic Envelopes and 3-Seeded Halves). At
order N ≥ 9, the quadratic AM–GM envelope of |s| in (4) can be replaced by the tighter
                                  t(1+2t)   1+2t+3t2 2
Hermite-type quartic envelope x ≤ 2(1+t)2 + 2t(1+t)2 x − 2t(1+t)2 x for x ∈ [0, 1], t > 0 (whose
                                                             1     4
                             2
factored residual is (x−t) (1−x)(x+1+2t)
                           2t(1+t)2
                                         ≥ 0, formalized in HalfBounds.lean), alongside 3-vertex
neighborhood unions U = N (x1 ) ∪ N (x2 ) ∪ N (x3 ). How far below 0.0250 can these push β(G)?

Open Problem 6.2 (Characterization of the N = 8 Extremal Pseudo-Density). Does the
dual-extremal primal solution near β ≈ 0.02507 at N = 8 correspond to a realizable triangle-free
graphon, or is it a non-realizable pseudo-density eliminated at N = 9?

Open Problem 6.3 (End-to-End Lean 4 Kernel Verification of the N = 7 Certificate). Because
|F7 | = 107 and our N = 7 certificate (erdos128_n7_259_10000.json, 38.6 KB, 353 squares)
already improves 27/1024, can the entire 107-graph check and Theorem 4.1 be compiled end-to-
end inside the Lean 4 kernel without native_decide?




                                                     12
```

---

## Page 13

```text
A      Complete Flag-Space Specification and Integer Normalization
       Identities
A.1     Combinatorial Definition of All Rooted Multiplier Flag Spaces
Every rooted multiplier in (7) ranges over canonical unlabeled triangle-free flags on a fixed
labeled root type τ , ordered by lexicographic adjacency bitmask under the root-preserving
canonicalization canon_flag in verify_zero_float.py:
 • K2 -rooted 1-vertex patterns (vK2 ,3 , dim 3): A single unlabelled vertex w attached to
   root edge (x1 , x2 ) has 3 triangle-free attachment patterns pat(w) = Awx1 + 2Awx2 ∈ {0, 1, 2}
   (pattern 3 is forbidden by triangle-freeness).
 • E2 -rooted 1-vertex patterns (vE2 ,3 , dim 4): A single unlabelled vertex w attached to
   root non-edge (x1 , x2 ) has 4 patterns pat(w) = Awx1 + 2Awx2 ∈ {0, 1, 2, 3}.
 • K2 -rooted 2-vertex flags (vK2 ,4 , dim 10): Unordered pairs {w1 , w2 } with patterns
   (p1 , p2 ) ∈ {0, 1, 2}2 and edge indicator e12 ∈ {0, 1} avoiding triangles (e12 = 1 is forbidden
   when p1 = p2 ∈ {1, 2}): 6 non-edge pairs plus 4 edge pairs ({0, 0}, {0, 1}, {0, 2}, {1, 2}),
   giving 10 flags.
 • E2 -rooted 2-vertex flags (vE2 ,4 , dim 15): Unordered pairs {w1 , w2 } with patterns
   (p1 , p2 ) ∈ {0, 1, 2, 3}2 and e12 ∈ {0, 1} avoiding triangles (e12 = 1 requires (p1 & p2 ) = 0): 10
   non-edge pairs plus 5 edge pairs ({0, 0}, {0, 1}, {0, 2}, {0, 3}, {1, 2}), giving 15 flags.
 • K1 -rooted 3-vertex flags (vK1 ,4 , dim 12): All 12 unlabeled triangle-free 4-vertex graphs
   with 1 distinguished root vertex v (obtained by placing 0, 1, 2, or 3 edges between v and a
   triangle-free 3-vertex graph without creating a triangle).
 • Analogous N = 7 spaces: 34 size-5 K2 -flags (linear), 3 size-3 K2 -patterns (3 × 3 K2 -SOS
   and 3 linear shE multipliers), 3 symmetric E2 -patterns Awx1 + Awx2 ∈ {0, 1, 2} (for the 14
   linear E2 bipartition terms), and 5 size-3 K1 -flags (linear).

A.2     Explicit N = 7 Functional and 7! = 5040 Multiplicity Identities
                                                                              (7)
At order N = 7 (β0 = 259/10000, |F7 | = 107), the functional Lβ0 uses nonnegative αρ ≥ 0,
                                                                ≥0 , yshE ∈ R≥0 , yλ,κ ∈ R≥0
18 PSD SOS blocks Qτ ⪰ 0 (t ∈ {1, 3, 5}), linear vectors yK2 ∈ R34           3            3
                                                                    (7)
((λ, κ) ∈ PN =7 ), yK1 ∈ R5≥0 , and a 3 × 3 PSD block RK2 ⪰ 0:
 (7)                                                                          (7)
Lβ0 := αρ (ρ − 8β0 ) +                                     ⊤
                                        Jvτ⊤ Qτ vτ Kτ + J yK            ⊤
                                                                     + vK                   4 (ρ − eA1 ,A2 ) − 2β0 KK2
                               X                                                           1                       
                                                              v
                                                             2 K2 ,5
                                                                              R v
                                                                          2 ,3 K2 K2 ,3
                          τ :|τ |∈{1,3,5}
               ⊤
          + JyshE vK2 ,3 ( 21 − a1 )( 21 − a2 )(ρ − eA1 ,A2 ) − 2d2 β0 KK2
                                                                       

                          ⊤ sym                                ⊤
          +                   vE2 ,3 ∆UP (λ, κ; β0 )KE2 + JyK            (1 − 2dv )ρ − 8(1 − dv )2 β0 KK1 .
                X                                                                                    
                        Jyλ,κ                                     v
                                                                 1 K1 ,3
            (λ,κ)∈PN =7
                                                                                                              (9)

Its nonnegativity on WG follows by the exact same conditional-independence argument as
Theorem 4.1 applied to ⃗v ∼ Unif(V 7 ) (partitioning [7] into root edge (x1 , x2 ), pair (y1 , y2 ), and
remaining 3 vertices for K2 /E2 ; or root v, pair {w1 , w2 }, pair (y1 , y2 ), and pair {z1 , z2 } for K1 ).
At scale 7! = 5040:
• Edge density: pK2 (H) = 42
                          1
                                            x1 ̸=x2 Ax1 x2 .
                                      P

• SOS blocks (t ∈ {1, 3, 5}, m = (7 − t)/2): Each ordered t-tuple      ⃗x and ordered (m, m)-split
  (A, B) carries multiplicity (m!) (respectively 36, 4, 1; note 7· 3 ·36 = 5040, 210· 2 ·4 = 5040,
                                  2                                6                 4

  2520 · 2 · 1 = 5040).

                                                               13
```

---

## Page 14

```text
• Rooted K2 and E2 (42 ordered pairs (x1 , x2 ) × 20 ordered pairs (y1 , y2 ) = 840; 3! = 6
  permutations of remaining 3 vertices, 840 × 6 = 5040): On x1 ∼ x2 , yK2 [f5 ] contributes
                        (7)
  6( 14 1good −2β0 ), RK2 [pat(w1 ), pat(w2 )] sums over 6 ordered pairs (w1 , w2 ) times ( 14 1good −2β0 ),
  and each choice of w (3 choices, 2 orders of (z1 , z2 )) contributes yshE [pat(w)] 1good · [( 12 −
  1z1 ∈A1 )( 12 − 1z2 ∈A2 ) + (z1 ↔ z2 )] − 4β0 1z1 ,z2 ∈B . On x1 ̸∼ x2 , each of the 3 choices of w (2
  orders of (z1 , z2 )) contributes 2c1 [sp(w)] + 2s1 s2 cs2 [sp(w)] plus the exact edge terms below.
• Vertex K1 (7 roots v × 15 unordered pairs {w1 , w2 } with 2 orders ×12 ordered pairs (y1 , y2 ) × 2
  orders of {z1 , z2 } = 5040): Each (v, {w1 , w2 }, y1 , y2 ) contributes yK1 [f (v; w1 , w2 )] 2[(1 −
  2Avz1 ) + (1 − 2Avz2 )]Ay1 y2 − 32β0 (1 − Avz1 )(1 − Avz2 ) .

A.3     Explicit Pre-Combined E2 -Bipartition Coefficients
Expanding ∆UP (λ, κ; β0 ) from (4) into the six basis observables (1, s2 , rU + rD , ρ, ρs2 , s(rD − rU ))
gives, for every fixed flag index f (or pattern pair (p1 , p2 ) with weight qλ,κ = D−2 Rλ,κ [p1 , p2 ]),
the exact rational pre-combined coefficients:
           X wλ,κ                                                                  X λ
 crU D =                             csr =                                 cρ =
                                             X
                        ,                            κ wλ,κ ,                                  wλ,κ ,
           (λ,κ)
                   2                         (λ,κ)                                 (λ,κ)
                                                                                           4
           X 1                                                                   X                   2β0 
 cρs2 =                              c1 =            (−2β0 − 2β0 λ) wλ,κ , cs2 =
                                             X
                        − κ wλ,κ ,                                                         −2β0 −             wλ,κ ,
           (λ,κ)
                   4λ                        (λ,κ)                                 (λ,κ)
                                                                                                         λ

where wλ,κ denotes yλ,κ [f ] (linear) or D−2 Rλ,κ [p1 , p2 ] (SOS). Multiplying all six arrays by their
exact integer least common multiple Lne executes the entire E2 inner loop in pure arbitrary-
precision int.

A.4     Exact Integer Multiplicity Identities at Order N = 8 (8! = 40320)
For any H ∈ F8 , the exact unlabelled evaluation Lβ0 (H) averages the corresponding vertex-role
indicator over all 8! = 40320 bijections π : [8] → V (H). Every loop in verify_zero_float.py
matches the exact integer permutation multiplicity:

 1. Edge density αρ (ρ − 8β0 ): Over all 8 × 7 = 56 ordered distinct pairs (x1 , x2 ), pK2 (H) =
       x1 ̸=x2 Ax1 x2 .
    1 P
    56

 2. Standard SOS blocks Jvτ⊤ Qτ vτ Kτ (t ∈ {0, 2, 4, 6}, ℓ = (8 + t)/2, m = ℓ − t): Each ordered
    t-tuple ⃗x matching type τ and each ordered partition (A, B) of V (H) \ ⃗x into two m-subsets
    accounts for (m!)2 permutations of [8]:

      • t = 0, m = 4:       4 = 70 ordered splits (A, B) with multiplicity (4!) = 576 (70 × 576 =
                            8                                                 2

        40320).
      • t = 2, m = 3: 56 ordered pairs ×20 ordered splits = 1120, multiplicity (3!)2 = 36
        (1120 × 36 = 40320).
      • t = 4, m = 2: 1680 ordered 4-tuples ×6 ordered splits = 10080, multiplicity (2!)2 = 4
        (10080 × 4 = 40320).
      • t = 6, m = 1: 20160 ordered 6-tuples ×2 orders of {z1 , z2 } = 40320, multiplicity 1 (since
        Qτ is symmetric, summing 2Qτ [f (z1 ), f (z2 )] once per unordered {z1 , z2 } matches both
        orders).

 3. Rooted K2 and E2 terms (56 ordered pairs (x1 , x2 ), 30 ordered pairs (y1 , y2 ), 6
    ordered splits of the remaining 4 vertices into {w1 , w2 } ⊔ {z1 , z2 }): Each iteration
    represents 2! × 2! = 4 permutations (56 × 30 × 6 × 4 = 40320):


                                                          14
```

---

## Page 15

```text
• K2 -SOS (10 × 10, conditioned on 1x1 ∼x2 ) and V4 -SOS (15 × 15, conditioned on 1x1 ̸∼x2 ):
      Letting fA = flag(x1 , x2 ; w1 , w2 ) and fB = flag(x1 , x2 ; z1 , z2 ), each pair carries multiplic-
      ity 4, contributing
                                    4 R[fA , fB ] 14 1good (y1 , y2 ) − 2β0 ,
                                                                           

       where 1good (y1 , y2 ) equals Ay1 y2 1¬cross(A1 ,A2 ) on K2 and Ay1 y2 1¬(y1 ,y2 ∈U ) on E2 (identical
       to excluding edges between A1 and A2 because A1 , A2 are independent in a triangle-free
       graph).
    • shE-SOS (3 × 3, conditioned on 1x1 ∼x2 ): RshE [pat(w1 ), pat(w2 )] is symmetric in (w1 , w2 )
      (2 orders); summing over the 2 orders of (z1 , z2 ) contributes
                                                                                                               
       RshE [pat(w1 ), pat(w2 )] 12 1good (y1 , y2 ) (1−21z1 ∈A1 )(1−21z2 ∈A2 )+(z1 ↔ z2 ) −8β0 1z1 ,z2 ∈B .
                                                                                             


    • V6 -lin (15, conditioned on 1x1 ̸∼x2 ): Identical to shE-SOS with yV6 [fA ] replacing RshE
      and A1 = N (x1 ), A2 = N (x2 ) \ N (x1 ), B = V \ U .
    • E2 Bipartition (linear 15 and SOS 4 × 4, conditioned on 1x1 ̸∼x2 ): Writing si = 1 −
      21zi ∈U ∈ {−1, +1} and u′i = 1yi ∈U , the 4 permutations of (w1 , w2 ) and (z1 , z2 ) contribute
      4c1 + 4s1 s2 cs2 + Ay1 y2 (4cρ + 4s1 s2 cρs2 ) + Ay1 y2 1u′1 =u′2 (4crU D + 2(1 − 2u′1 )(s1 + s2 )csr )
      using the pre-combined arrays above.

 4. Vertex K1 linear terms (8 roots v, 73 = 35 triples {w0 , w1 , w2 } with 3! = 6 orders,
                                                   

    12 ordered pairs (y1 , y2 ), 2 orders of {z1 , z2 }; 8 × 35 × 6 × 12 × 2 = 40320): Each
    (v, {w0 , w1 , w2 }, y1 , y2 ) contributes
                                                                                                       
     yK1 [f (v; w0 , w1 , w2 )] 6 (1 − 2Avz1 ) + (1 − 2Avz2 ) Ay1 y2 − 48β0 · 2(1 − Avz1 )(1 − Avz2 ) .
                                                              



References
[1] T. F. Bloom, Erdős Problems: Problem #128, https://www.erdosproblems.com/128
    (accessed December 2026).

[2] P. Erdős, Problems and results in graph theory and combinatorial analysis, in Proc. Fifth
    British Combinatorial Conference (1975), Congressus Numerantium 15 (1976), 169–192.

[3] P. Erdős, On some problems in graph theory, combinatorial analysis and combinatorial
    number theory, in Graph Theory and Combinatorics (Cambridge, 1983), Academic Press,
    1984, pp. 1–17.

[4] P. Erdős, Some old and new problems in various branches of combinatorics, Discrete
    Mathematics 165/166 (1997), 227–231.

[5] P. Erdős, R. Faudree, C. Rousseau, and R. H. Schelp, A local density condition for triangles,
    Discrete Mathematics 127 (1994), 153–161.

[6] P. Keevash and B. Sudakov, Sparse halves in triangle-free graphs, Journal of Combinatorial
    Theory, Series B 96 (2006), 614–620.

[7] M. Krivelevich, On the edge distribution of triangle-free graphs, Journal of Combinatorial
    Theory, Series B 63 (1995), 245–260.

[8] S. Norin and L. Yepremyan, Sparse halves in dense triangle-free graphs, Journal of Combi-
    natorial Theory, Series B 115 (2015), 1–25.

[9] A. A. Razborov, Flag algebras, Journal of Symbolic Logic 72(4) (2007), 1239–1282.


                                                       15
```

---

## Page 16

```text
[10] A. A. Razborov, More about sparse halves in triangle-free graphs, Sbornik: Mathematics
     213(1) (2022), 109–128 (translated from Mat. Sb. 213(1):119–140; arXiv:2104.09406v2).

[11] R. C. Read and R. J. Wilson, An Atlas of Graphs, Oxford University Press, 1998.




                                            16
```
