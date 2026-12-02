# Certified Lower Bounds on Triangle Degree Sums in Erdős Problem #1033 via Quadratic K3-SOS Flag Algebras and Elementary Finite-n Stability

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-4T0M5SNG8C9DWSBK v1 [Combinatorics] 2 Dec 2026


                                                                         Certified Lower Bounds on Triangle Degree Sums in
                                                                          Erdős Problem #1033 via Quadratic K3-SOS Flag
                                                                             Algebras and Elementary Finite-n Stability
                                                                                                                     Lluis Eriksson
                                                                                                       Independent Researcher, Östersund, Sweden
                                                                                                                editor@airr.science

                                                                                                                   December 2, 2026

                                                                                                                         Abstract
                                                                                  Let h(n) denote the largest integer such that every simple graph G on n vertices with
                                                                              strictly more than n2 /4 edges contains a triangle {u, v, w} whose vertices satisfy d(u) + d(v) +
                                                                              d(w) ≥ h(n) (Bollobás–Erdős, 1982; Erdős Problem #1033). For nearly four decades the
                                                                              strongest published lower bound was Fan’s (1988) theorem h(n) ≥ 21        16 n = 1.3125n, while
                                                                                                                                  √
                                                                              Erdős and Laskar (1985) established h(n) ≤ 2(√3 − 1)n + O(1) ≈ 1.4641016n. Recent
                                                                              community work (June–August 2026) disproved 2( 3 − 1) as a lower bound via an optimized
                                                                              butterfly blow-up giving h(n) ≤ 1.463877226 . . . n (Wouter CvB, following rickyc) and
                                                                              reported an unformalized flag-algebra lower bound of approximately 1.4525n (RealBelgian).
                                                                                  In this paper we establish three progressively stronger, fully effective, zero-float certified
                                                                              lower bounds:
                                                                                1. Elementary Finite-n Stability (Lean 4): A 10-line, Regularity-free proof that if
                                                                                   e(G) > n2 /4 and the ordered triangle count satisfies Tord (G) ≤ 36η 3 n3 , then G contains
                                                                                   a triangle with degree sum at least ( 32 − 9η)n.
                                                                                2. End-to-End Lean 4 Kernel Proof (N = 4): A human-readable 4-square exact
                                                                                   rational proof certified over all 26 = 64 labeled 4-vertex graphs inside Lean 4.31.0 (zero
                                                                                   sorry, zero native_decide, standard axioms only), proving h(n) ≥ 663    500 n = 1.326n for
                                                                                   all n ≥ 42,000,000, strictly improving Fan (1988) directly in the Lean kernel.
                                                                                3. Quadratic K3 -SOS Flag Algebra Certificates (N = 6, 7): Applying constructive
                                                                                   positive-semidefinite K3 -SOS multipliers Jv ⊤ Rσ v · (c − DK3 )Kσ ≥ 0 together with exact
                                                                                   bipartite-nullspace projection onto Kn/2,n/2
                                                                                                                         ⊥
                                                                                                                                 and constructive V ⊤ V integer rounding, we
                                                                                   obtain exact rational certificates establishing h(n) ≥ 29112000 n = 1.4555n at N = 6 (156
                                                                                   graphs; n ≥ 1,751,507,654,661) and
                                                                                                        117
                                                                                                h(n) ≥      n = 1.4625 n       for all n ≥ 13,321,129,315,438
                                                                                                         80
                                                                                   at N = 7 (1,044 graphs), verified independently by two zero-float exact rational Python
                                                                                   implementations (a pure-stdlib recursive generator and a cross-verifier built on Read
                                                                                   and Wilson’s Graph Atlas via networkx.graph_atlas_g()).
                                                                                                   80 = 16 + 20 = 1.4625 closes 99.09% of the gap between Fan’s (1988)
                                                                              The certified bound 117    21    3

                                                                              published lower bound and the 2026 butterfly upper bound 1.463877226 . . ., and improves the
                                                                              strongest prior unformalized forum report (≈ 1.4525) by +0.0100. (As unrounded numerical
                                                                              evidence only, our N = 7 SDP remains feasible up to c = 1.46330, within 5.8 × 10−4 of the
                                                                              butterfly bound.)


                                                                         1    Introduction and Frontier Calibration
                                                                         By Mantel’s theorem (1907), every simple graph G = (V, E) on n vertices with e(G) > n2 /4
                                                                         edges contains at least one triangle. A natural extremal refinement posed by Bollobás and Erdős

                                                                                                                              1
```

---

## Page 2

```text
[3, 4] (cataloged as Erdős Problem #1033 [1]) asks for the largest guaranteed vertex degree sum
of a triangle in such a graph:
Definition 1.1. For n ≥ 3, let h(n) be the largest integer such that every simple graph G on n
vertices with e(G) > n2 /4 contains a triangle {u, v, w} satisfying

                                       d(u) + d(v) + d(w) ≥ h(n).

    In [3], Erdős initially asked whether h(n) ≥ 32 n. Erdős and Laskar [5] disproved 32 n by
taking a complete bipartite graph between parts of sizes k = xn and ℓ = (1 − x)n and placing
⌊n2 /4⌋ + 1 − kℓ triangle-free edges as regularly as possible inside the part of size k; optimizing
over x > 0 yields                                 √
                        min x−1 + 3x − 2 = 2( 3 − 1) ≈ 1.464101615,
                                          
                        x>0
                   √                                                                     √
attained at x = 1/ 3. Bollobás and Erdős subsequently conjectured that h(n) ≥ (2( 3 − 1) −
o(1))n. On the lower-bound side, Fan [6] proved in 1988 that h(n) ≥ 21      16 n = 1.3125n, which
remained the strongest published lower bound for 38 years.
    In June–August 2026, discussion on the Erdős Problems forum [1] shifted both sides of the
problem:
 • rickyc
     √    (June 2026) and Wouter CvB (July 2026) disproved the Bollobás–Erdős conjecture
   2( 3 − 1) using an optimized blow-up of the butterfly graph, yielding an algebraic upper
   bound h(n) ≤ βbut n + O(1) with βbut = 1.463877226 . . . (root of a degree-7 polynomial).
 • RealBelgian (August 2026) reported unformalized flag-algebra lower bounds of ≈ 1.45016n
   and ≈ 1.4525n on the forum, with no accompanying paper, certificate, or formal proof
   published to date.
    Table 1 summarizes the exact state of the art and our contributions.

Table 1: Exact comparison of lower and upper bounds on lim inf h(n)/n (and lim sup h(n)/n)
for Erdős Problem #1033.
  Source                               Constant           Method and verification status
  Fan (1988) [6]                   ≥ 21
                                      16
                                         = 1.312500       Published analytical lower bound
  This work (N = 4)                ≥ 663
                                     500
                                         = 1.326000       4-square, Lean 4 kernel (n ≥ 4.2 × 107 )
  This work (N = 5)                   ≳ 1.434152          Unrounded SDP benchmark (diagnostic)
  RealBelgian (Aug 2026) [1]          ≳ 1.4525            Unformalized forum report (flag algebras)
                                     2911
  This work (N = 6)                ≥ 2000 = 1.455500      Quadratic K3 -SOS, 0-float (156 graphs; n ≥ 1.75 × 1012 )
  This work (N = 7, exact)         ≥ 117
                                      80
                                          = 1.462500      4-block K3 -SOS, 0-float (1,044 graphs; n ≥ 1.33 × 1013 )
  This work (N = 7, unrounded)        ≳ 1.463300          Unrounded Clarabel SDP (ε = 3.6 × 10−7 ; remark)
  Wouter CvB (Jul 2026) [1]          ≤ 1.463877 . . .
                                     √                    Optimized butterfly blow-up (degree-7 root)
  Erdős–Laskar (1985) [5]        ≤ 2( 3 − 1) ≈ 1.464102   Bipartite + triangle-free internal graph




1.1    Statement of Main Results
Throughout, for a simple graph G = (V, E) on n = |V | vertices, we write Eord (G) = v∈V d(v) =
                                                                                                     P

2e(G) for the number of ordered edges and Tord (G) = u∈V v∈N (u) |N (u) ∩ N (v)| = 6T (G)
                                                        P       P

for the number of ordered triangles. Thus e(G) > n2 /4 is equivalent to the integer inequality
n2 < 2Eord (G).
Theorem 1.2 (Elementary Finite-n Degree-Sum Stability). Let G be a simple graph on n ≥ 1
vertices with e(G) > n2 /4, and let η ∈ Q>0 . If Tord (G) ≤ 36η 3 n3 (equivalently T (G) ≤ 6η 3 n3 ),
then G contains a triangle {u, v, w} satisfying
                                                                3         
                                    d(u) + d(v) + d(w) ≥              − 9η n.
                                                                  2

                                                          2
```

---

## Page 3

```text
Crucially, Theorem 1.2 uses neither Szemerédi’s Regularity Lemma nor the Triangle Re-
moval Lemma; its proof is 10 lines of elementary algebra and Mantel’s theorem, producing
polynomial (rather than tower-type) effective thresholds n0 and formalizing cleanly in Lean 4
(Erdos1033.stability_triangle_degree_sum).
Theorem 1.3 (In-Kernel Lean 4 Lower Bound at N = 4). For every simple graph G on
n ≥ 42,000,000 vertices with e(G) > n2 /4, there exists a triangle {u, v, w} in G satisfying
                                                      663
                            d(u) + d(v) + d(w) ≥          n = 1.326 n.
                                                      500
   Theorem 1.3 is proved completely end-to-end inside the Lean 4.31.0 kernel (via erdos_
1033_n4_end_to_end in Erdos1033), relying only on the three standard axioms propext,
Classical.choice, and Quot.sound, with zero sorry and zero native_decide.
Theorem 1.4 (Computer-Assisted Quadratic K3 -SOS Lower Bounds at N = 6 and N = 7).
 1. (N = 6.) For every integer n ≥ 1,751,507,654,661, every simple graph G on n vertices with
                                                                               2000 n = 1.4555n.
    e(G) > n2 /4 contains a triangle {u, v, w} satisfying d(u) + d(v) + d(w) ≥ 2911
 2. (N = 7.) For every integer n ≥ 13,321,129,315,438, every simple graph G on n vertices with
    e(G) > n2 /4 contains a triangle {u, v, w} with
                                                        117
                              d(u) + d(v) + d(w) ≥          n = 1.4625 n.
                                                        80
   Theorem 1.4 combines our Lean-proved stability and transfer theorems (Theorems 1.2
and 3.3), the analytical decoupling bound (Proposition 3.2), and two independent zero-float
exact rational Python verifiers (verify_zero_float.py and verify_atlas_crosscheck.py; see
Appendix A) checking the archived N = 6 (156-graph) and N = 7 (1,044-graph) certificates.

1.2   Conceptual Obstacles and Key Methodological Innovations
Formulating Erdős Problem #1033 in Razborov’s flag algebras [7] presents three subtle obstacles:
 1. The Degenerate Kn/2,n/2 Locus: In the asymptotic limit, the balanced complete bipartite
    graph Kn/2,n/2 satisfies p(K2 ) = 1/2 and p(K3 ) = 0, so every triangle-conditioned inequality
    vanishes identically there. Any valid flag-algebra refutation must therefore produce a
    right-hand side −ε p(K3 ) (vanishing on Kn/2,n/2 ) rather than −ε, and must pair with a
    stability theorem ruling out p(K3 ) = o(1).
 2. Exact Rounding at the Tight Bipartite Boundary: Because the four complete
    bipartite N -vertex graphs (K6,0 , K5,1 , K4,2 , K3,3 at N = 6; K7,0 , K6,1 , K5,2 , K4,3 at N = 7)
    are forced to have zero average slack in Kn/2,n/2 , naive floating-point rounding destroys
    nonnegativity on those four graphs. We resolve this exactly by projecting every SOS block
    onto the exact integer orthogonal complement Bb of the Kn/2,n/2 flag vectors, factoring
    each projected PSD matrix constructively as Vb⊤ Vb , and solving an exact rank-3 rational
    linear system for the three complete-bipartite edge-density multipliers αbip so that all four
    complete bipartite graphs evaluate to exact 0 while all remaining graphs are strictly negative.
 3. Breaking the Linear K3 -Flag Plateau via Quadratic K3 -SOS: Standard linear flag-
    algebra formulations multiply the triangle degree-sum hypothesis c − DK3 ≥ 0 only by
                                         K3
    individual nonnegative flags F ∈ FN   −1 . At N = 6, this linear relaxation plateaus near
    1.4525. Applying the quadratic-module (Positivstellensatz) extension of flag algebras [7] to
    multiply (c − DK3 ) by constructive sums of squares of triangle-rooted flags—one 8 × 8 PSD
    block R on F4K3 at N = 6, and four 16 × 16 PSD blocks Rσ4 on the four 4-vertex types
    containing K3 at N = 7—breaks the plateau and jumps directly to 1.4555 (N = 6) and
    1.4625 (N = 7).

                                                  3
```

---

## Page 4

```text
2    Elementary Finite-n Stability (Proof of Theorem 1.2)
The foundation of our effective bounds is an exact integer variance formulation of the classical
Goodman / Moon–Moser degree-square inequality relating ordered triangles to vertex degree
deviations from n/2.

Lemma 2.1 (Exact Integer Variance Bound). For every finite simple graph G = (V, E) on
n = |V | vertices,
                              2
                     2d(v) − n + n 2Eord (G) − n2 ≤ 2 Tord (G).                    (1)
                   X                              

                            v∈V

Proof. For every ordered edge (u, v) of G, inclusion–exclusion gives |N (u) ∩ N (v)| + |N (u) ∪
N (v)| = d(u) + d(v), and |N (u) ∪ N (v)| ≤ n, hence d(u) + d(v) ≤ |N (u) ∩ N (v)| + n. Summing
over all Eord (G) ordered edges yields

                  2         d(v)2 =                 d(u) + d(v) ≤ Tord (G) + n Eord (G).
                      X               X     X                      

                      v∈V             u∈V v∈N (u)

Multiplying by 2 and using            v∈V d(v) = Eord (G), we expand the left-hand side of (1):
                                  P


          (2d(v) − n)2 + n(2Eord (G) − n2 ) = 4                d(v)2 − 4n Eord (G) + n3 + 2n Eord (G) − n3
    X                                                   X

    v∈V                                                 v∈V

                                                 =4            d(v)2 − 2n Eord (G) ≤ 2 Tord (G).
                                                        X

                                                        v∈V

Corollary 2.2 (Mantel’s Theorem). If 2Eord (G) > n2 , then Tord (G) > 0, so G contains a
triangle.

Proof. If Tord (G) = 0, then n ≥ 1 (since 2Eord (G) > n2 ≥ 0), so the left-hand side of (1) is
strictly positive while the right-hand side is 0, a contradiction.

Proof of Theorem 1.2. Let S = {v ∈ V : d(v) < ( 12 − 3η)n} and s = |S|. For every v ∈ S,
n − 2d(v) > 6ηn > 0, so (2d(v) − n)2 > 36η 2 n2 . Since 2Eord (G) > n2 and n ≥ 1, Lemma 2.1
gives
                    36η 2 n2 s ≤   (2d(v) − n)2 < 2 Tord (G) ≤ 72η 3 n3 ,
                                 X

                                        v∈S

whence s < 2ηn. Now let G′ = G[V \ S] be the induced subgraph on n′ = n − s vertices. Every
ordered edge of G not lying inside G′ has at least one endpoint in S, so at most 2 u∈S d(u)
                                                                                  P

ordered edges are lost:
                                                                                 1        
                   Eord (G′ ) ≥ Eord (G) − 2              d(u) ≥ Eord (G) − 2s         − 3η n.
                                                    X

                                                    u∈S
                                                                                   2

Multiplying by 2 and using 2Eord (G) > n2 and 0 ≤ s < 2ηn, we obtain
                                          1        
               2Eord (G′ ) > n2 − 4s           − 3η n = (n − s)2 + s(12ηn − s) ≥ (n′ )2 .
                                           2
                                                                  / S, each has dG ≥ ( 12 − 3η)n,
By Corollary 2.2, G′ contains a triangle {u, v, w}. Since u, v, w ∈
giving dG (u) + dG (v) + dG (w) ≥ 3( 12 − 3η)n = ( 23 − 9η)n.


3    Finite-n Flag Algebra Transfer with Favorable-Sign Correction
We now make completely explicit how a rational Flag Algebra certificate on N -vertex graphs
lifts to a finite-n lower bound on h(n) with an explicit effective threshold n0 .

                                                           4
```

---

## Page 5

```text
3.1    Favorable-Sign Correction on Triangle Degree Sums
In a graph G on n ≥ 4 vertices, for any ordered triangle ϕ = (x1 , x2 , x3 ) and any fourth vertex
y ∈ V \ {x1 , x2 , x3 }, let dϕ (y) = 1yx1 ∈E + 1yx2 ∈E + 1yx3 ∈E ∈ {0, 1, 2, 3}. Because x1 , x2 , x3 are
pairwise adjacent, each has degree 2 inside {x1 , x2 , x3 }, so
                                                   d(x1 ) + d(x2 ) + d(x3 ) − 6
                       Ey∈V \{x1 ,x2 ,x3 } c − dϕ (y) = c −
                                                      
                                                                                .
                                                              n−3
A useful favorable-sign identity holds whenever c ≤ 2:
Lemma 3.1 (Favorable-Sign Triangle Correction). Let c ≤ 2 and n ≥ 4. If a triangle {x1 , x2 , x3 }
in a graph on n vertices satisfies d(x1 ) + d(x2 ) + d(x3 ) ≤ cn, then
                                                                              6 − 3c
                                  Ey∈V \{x1 ,x2 ,x3 } c − dϕ (y) ≥                   ≥ 0.
                                                                    
                                                                              n−3
Proof. c(n − 3) − (d(x1 ) + d(x2 ) + d(x3 ) − 6) ≥ c(n − 3) − (cn − 6) = 6 − 3c ≥ 0.
    Thus, for every c ≤ 2 (including all bounds in this paper), the finite-n discrepancy between
d(x1 ) + d(x2 ) + d(x3 ) and its (n − 3)-vertex sample average has the favorable sign—introducing
zero negative error!

3.2    Constructive V ⊤ V SOS and Finite-n Decoupling Bounds
For any finite set S and weight function w : S → Q satisfying |w(x)| ≤ B, the elementary
identity
                                                       X            2
                                    w(x)w(y) =                                                                        (2)
                   X         X                                                X
                                                                 w(x)     −         w(x)2 ≥ −|S| B 2
                   x∈S y∈S\{x}                             x∈S                x∈S

(Erdos1033.constructive_sos_finite_n_lower_bound) yields an immediate finite-n lower
bound for every constructive sum of squares Q = V ⊤ V without invoking matrix eigenvalue
theory.
   More generally, consider a finite-n Flag Algebra certificate of order N at rational constant
c < 3/2 consisting of four nonnegative/constructive components evaluated on every unlabeled
graph H ∈ FN :
 1. Edge-density multipliers αH0 ≥ 0 (H0 ∈ FN −2 ) multiplying (p(K2 ) − 21 )p(H0 ).
                                             K3
 2. Linear K3 -flag multipliers yF ≥ 0 (F ∈ FN −1 ) multiplying JF · (c − DK3 )KK3 .

 3. Quadratic K3 -SOS multipliers Rσ = Wσ⊤ Wσ on triangle-containing types σ of size
    tσ = N − 3 (for N = 6, σ = K3 has 8 flags of size 4; for N = 7, the four types σ4 ∈ {K3 + v}
    with dK3 (v) ∈ {0, 1, 2, 3} each have 16 flags of size 5) multiplying (c − DK3 ).
 4. Standard SOS blocks Qτ = Vτ⊤ Vτ for types τ of size t ∈ {N mod 2, . . . , N − 2} with flag
    size ℓ = (N + t)/2 and m = ℓ − t.
Proposition 3.2 (Explicit Finite-n Decoupling Error Budget for N ∈ {6, 7}). Fix N ∈ {6, 7},
and let G be a simple graph on n ≥ 50 vertices with e(G) > n2 /4 such that every triangle in
G has degree sum < cn (with 1 ≤ c < 3/2). Let L(H) denote the exact normalized linear
combination of the four certificate components above evaluated on H ∈ FN , namely
             X X (N )                                                                       (N )
  L(H) =                         =τb vb,k (ϕ, A) vb,k (ϕ, B) +                         αH0 Ee,S (1e∈E − 12 ) 1S ∼
                                                                               X                                     
                        Eϕ,A,B 1ϕ∼                                                                              =H0
              b    k                                                      H0 ∈FN −2
                                  (N ) 
             +                                =K3 (c − dϕ3 (y)) 1F (ϕ3 , Z)
                       X                                                    
                              yF Eϕ3 ,y,Z 1ϕ3 ∼
                        K
                        3
                  F ∈FN −1
                  X X (N )
             +                             =σ (c − dϕ3 (ψ) (y)) wσ,k (ψ, z1 ) wσ,k (ψ, z2 ) ,
                                                                                               
                             Eψ,y,z1 ,z2 1ψ∼
                   σ     k


                                                                 5
```

---

## Page 6

```text
where every expectation E(N ) is uniformly averaged over mutually disjoint tuples summing to N
vertices inside H. Then H∈FN p(H, G) L(H) ≥ −Cerr /n, where
                        P


     Cerr =         3m2b       ∥vb,k ∥2∞ + 10               αH0 + 7              yF + 10                           (3)
              X            X                      X                     X                  XX
                                                                                                    ∥wσ,k ∥2∞ ,
                b          k                    H0 ∈FN −2                 K3               σ    k
                                                                      F ∈FN −1


where each vb,k denotes the k-th row of the reconstructed original-coordinate factor Vb,orig = Vb Bb
(never the projected factor Vb ), so that Qb = Vb,orig
                                                 ⊤ V
                                                       b,orig .

Proof. By the law of total expectation, averaging E(N ) [·] over a uniformly random N -vertex
injection H ,→ G is identical to taking the uniform expectation Edisj [·] over mutually disjoint
sub-tuples inside V (G). For any bounded observable |X| ≤ B defined on a product sample space
Ωind = Ωdisj ⊔ Ωov with overlap fraction pov = |Ωov |/|Ωind | ∈ [0, 1) and nonnegative independent
expectation Eind [X] ≥ 0, we have

         0 ≤ Eind [X] = (1 − pov ) Edisj [X] + pov Eov [X] ≤ (1 − pov ) Edisj [X] + pov B,
                             pov
and therefore Edisj [X] ≥ − 1−p ov
                                   B (formalized in Lean 4 as decoupling_overlap_lower_bound).
We apply this elementary decoupling inequality term by term for n ≥ 50 (each rational budget
below is also formalized in Erdos1033/FlagTransfer.lean as decoupling_budget_*_n50):

  • Standard SOS (mb = (N − tb )/2 ∈ {1, 2, 3}, tb ≤ N − 2 ≤ 5): Conditioning on any
    ordered tb -tuple ϕ inducing τb , let A, B be independent uniform mb -subsets of V \ ϕ. Then
    Eind [vb,k (ϕ, A)vb,k (ϕ, B)] = (EA [vb,k (ϕ, A)])2 ≥ 0 and |vb,k (ϕ, A)vb,k (ϕ, B)| ≤ ∥vb,k ∥2∞ . By
                                                                                           m2            m2
     union bound over m2b vertex pairs, pov = 1 − n−tmb −m   / n−t                        (since
                                                                                 
                                                        b
                                                           b
                                                                mb
                                                                   b
                                                                     ≤ n−tb −m
                                                                             b
                                                                               b +1
                                                                                    ≤ n−6
                                                                                        b

                                                                              pov                      m2         3m2b
     tb + mb ≤ 6 for N ≤ 7). For n ≥ 50 and mb ≤ 3, pov ≤ 44      9
                                                                     , so 1−p    ov
                                                                                    ≤ n−15
                                                                                        b
                                                                                           ≤                       n .
                                                                3m 2 ∥v    ∥2
     Averaging over ϕ (weighted by P(ϕ ∼
                                       = τb ) ≤ 1) gives error ≤ b     b,k  ∞
                                                                               .      n

  • Edge-density multipliers αH0 ≥ 0 (|V (H0 )| = N − 2 ≤ 5): Sampling a 2-set e and an
    (N − 2)-set S independently in V (G) gives Eind = (p(K2 , G) − 12 )p(H0 , G) ≥ 0 (since
                                                                              2(N −2)
                                                               n−2 
    e(G) > n2 /4 =⇒ p(K2 , G) > 12 ), with B = 12 and pov = 1− N       n 
                                                                 −2 / N −2 ≤ n−(N −3) ≤ n−4 .
                                                                                         10
                      pov
    For n ≥ 50, 12 · 1−p ov
                               5
                            ≤ n−14   n.
                                   ≤ 10
  • Linear K3 -flags yF ≥ 0 (|Z| = N − 4 ∈ {2, 3}): Here each S3 -symmetrized flag class
           K3
    F ∈ FN  −1 is evaluated via its orbit indicator 1F (ϕ3 , Z) = 1(ϕ3 ,Z)∈[F ] ∈ {0, 1} (summing
    over F to 1, not 6, since each pair (ϕ3 , Z) belongs to a unique S3 -orbit [F ]; for N = 6 the
    72 unsymmetrized labeled flags are likewise mutually exclusive indicators summing to 1).
    Conditioning on any ordered triangle ϕ3 = (x0 , x1 , x2 ), sampling y ∈ V \ ϕ3 and an (N − 4)-
    set Z ⊂ V \ ϕ3 independently gives Eind = Ey [c − dϕ3 (y)] EZ [1F (ϕ3 , Z)] ≥ 0 by Lemma 3.1,
    with |(c − dϕ3 (y))1F (ϕ3 , Z)| ≤ B = max(c, 3 − c) ≤ 2 and exact pov = N     n−3 ≤ n−3 . For
                                                                                   −4      3
                 pov
    n ≥ 50, 2 · 1−p ov
                          6
                       ≤ n−6 ≤ n7 .

  • Quadratic K3 -SOS Rσ = Wσ⊤ Wσ (tσ = N − 3 ∈ {3, 4}): Conditioning on any ordered
    tσ -tuple ψ inducing σ (with ϕ3 (ψ) = (x0 , x1 , x2 ) a triangle), sampling y ∈ V \ ϕ3 (ψ)
    and z1 , z2 ∈ V \ ψ independently gives Eind = Ey [c − dϕ3 (y)] (Ez [wσ,k (ψ, z)])2 ≥ 0 by
    Lemma 3.1, with B = 2∥wσ,k ∥2∞ . For N = 6 (tσ = 3), (y, z1 , z2 ) ∈ (V \ ψ)3 fails distinctness
    with pov = 1 − (n−4)(n−5)
                      (n−3)2
                                  3
                              ≤ n−3  ; for N = 7 (tσ = 4), (y, z1 , z2 ) ∈ (V \ ϕ3 ) × (V \ ψ)2
                                                (n−5)(n−6)
     fails distinctness in V \ ψ with pov = 1 − (n−3)(n−4) = (n−3)(n−4)
                                                               4n−18       4
                                                                        ≤ n−4 . For n ≥ 50,
          pov
     2 · 1−pov ≤ n−8 ≤ n .
                   8     10


Summing these four bounds yields (3).



                                                        6
```

---

## Page 7

```text
Theorem 3.3 (Master Transfer Theorem; Lean 4 master_flag_stability_transfer). Suppose
c ∈ Q with c < 3/2, ε > 0, Cerr ≥ 0, and set η = ( 32 − c)/9 > 0. Suppose that for a graph G on
n vertices with e(G) > n2 /4, the assumption that every triangle has degree sum < cn implies
ε Tord (G) ≤ Cerr n2 . Then whenever
                                                Cerr
                                        n >             ,
                                               36 η 3 ε
G contains a triangle {u, v, w} with d(u) + d(v) + d(w) ≥ cn.

Proof. If Tord (G) ≤ 36η 3 n3 , Theorem 1.2 produces a triangle with degree sum ≥ ( 32 − 9η)n = cn.
Otherwise Tord (G) > 36η 3 n3 ; if no triangle has degree sum ≥ cn, then 36η 3 εn3 < ε Tord (G) ≤
Cerr n2 , contradicting n > Cerr /(36η 3 ε).

   Notice that when a certificate satisfies L(H) ≤ −ε p(K3 , H) for every H ∈ FN , averaging
over H ∈ FN gives

        Cerr                                            Tord (G)         Tord (G)
                   p(H, G) L(H) ≤ −ε p(K3 , G) = −ε
                X
    −        ≤                                                      ≤ −ε          ,
         n     H∈F
                                                    n(n − 1)(n − 2)         n3
                       N


whence ε Tord (G) ≤ Cerr n2 , directly feeding into Theorem 3.3!


4    A Human-Readable 4-Square Proof of h(n) ≥ 663
                                               500 n (Theo-
     rem 1.3)
Before presenting our N = 6 and N = 7 certificates, we exhibit a remarkably compact N = 4
certificate that already beats Fan’s (1988) 21 16 = 1.3125 and is verified completely end-to-end
inside the Lean 4.31.0 kernel.
    Fix c = 663500 = 1.326. On any ordered pair of distinct vertices (u, v) and a third vertex
w∈ / {u, v}, index the 2-flag pattern of w relative to (u, v) by f (u, v, w) = 1wu∈E + 2 1wv∈E ∈
{0, 1, 2, 3}. Define four integer weight vectors (scaled by D = 1000):

      vNE,1 = (−705, 208, 208, 705),                   vNE,2 = (0, 580, −580, 0)                     (for uv ∈
                                                                                                             / E),
        vE,1 = (0, −10, 10, 0),                         vE,2 = (−1257, 0, 0, 1949)                   (for uv ∈ E),

                                            20000 , αK2 = 5000 , and triangle multiplier y = 1000 .
together with edge-density weights αE2 = 19881             1                                 2372

Multiplying by 106 , define on any ordered injective 4-tuple (u0 , u1 , u2 , u3 ) of G:

     K2(u0 , u1 , u2 , u3 ) = (21u0 u1 ∈E − 1) · 100 1u2 u3 ∈E + 497025 1u2 u3 ∈E
                                                                                               
                                                                               /  ,
     K3(u0 , u1 , u2 , u3 ) = 1△(u0 ,u1 ,u2 ) · 3145272 − 2372000 (1u3 u0 ∈E + 1u3 u1 ∈E + 1u3 u2 ∈E ) ,
                                                                                                                     


                                     r=1 vE,r (f (u0 , u1 , u2 )) vE,r (f (u0 , u1 , u3 ))         if u0 u1 ∈ E,
                                  (P
                                     2
    SOS(u0 , u1 , u2 , u3 ) =
                                     r=1 vNE,r (f (u0 , u1 , u2 )) vNE,r (f (u0 , u1 , u3 ))       if u0 u1 ∈
                                   P2
                                                                                                            / E.

Lemma 4.1 (Lean 4 n4_all_64_graphs_le_zero, verified by decide). For every symmetric
irreflexive adjacency relation on {0, 1, 2, 3} (all 26 = 64 labeled 4-vertex graphs), summing over
all 24 permutations (i, j, k, l) ∈ S4 satisfies the exact integer inequality

              3                  K2 + K3 + SOS (i, j, k, l) + 3233                         1△(i,j,k) ≤ 0,
                     X                                                         X

                  (i,j,k,l)∈S4                                              (i,j,k,l)∈S4

with exact equality (0 = 0) on the three complete bipartite 4-vertex graphs K4,0 , K3,1 , K2,2 and
also on the diamond K4 − e (where the first sum is −12,932 and the ordered triangle count
is 12, attaining the tight extremal ratio −3233/(3 × 106 ) ≈ −0.0010777), while the first sum
   (K2 + K3 + SOS) is strictly negative on all 8 non-complete-bipartite isomorphism classes.
P


                                                            7
```

---

## Page 8

```text
Proof of Theorem 1.3. Summing Lemma 4.1 over all injective 4-tuples (u0 , u1 , u2 , u3 ) of G and
dividing by 24 (since every permutation π ∈ S4 induces a bijection on injective 4-tuples) gives
                       X                              
                      3      K2 +        K3 +       SOS + 3233(n − 3)Tord (G) ≤ 0.
                                     X          X


Suppose every triangle in G has degree sum < 663  500 n. By Lemma 3.1 (since 3145272 = 2372000 ·
 500 ),   K3 ≥ 0 exactly. Applying (2) separately to each of the two squares on each ordered pair
 663 P

(u0 , u1 )—with per-square maxima ∥vE,1 ∥∞ = 10, ∥vE,2 ∥∞ = 1949 (sum of squares 102 + 19492 =
3,798,701) and ∥vNE,1 ∥∞ = 705, ∥vNE,2 ∥∞ = 580 (sum of squares 7052 + 5802 = 833,425 <
3,798,701)—yields SOS ≥ −3,798,701 n3 . Comparing disjoint pairs (u0 , u1 ), (u2 , u3 ) against
                      P

all pairs of distinct ordered pairs (at most 4n3 overlapping pairs, each bounded by 497,025) gives
    K2 ≥ −4 · 497,025 n3 = −1,988,100 n3 . Hence
P


              3233(n − 3)Tord (G) ≤ 3(3,798,701 + 1,988,100) n3 = 17,360,403 n3 .

For n ≥ 42,000,000, we have n−3 ≥ n/2, so 3233 Tord (G) ≤ 34,720,806 n2 . Applying Theorem 3.3
         500 , η = 1500 , ε = 3233, and Cerr = 34,720,806 checks 36η ε · 42,000,000 > 35,319,600 >
with c = 663        29                                              3

34,720,806, completing the proof.


5     Quadratic K3 -SOS Flag Algebras at N = 6 and N = 7 (Theo-
      rem 1.4)
5.1    Hierarchy of Flag Algebra Relaxations
Table 2 documents the rapid convergence of our flag-algebra hierarchy across N = 4, 5, 6, 7.
To validate all tensor constructions independently against a known extremal construction,√    we
evaluated the exact induced subgraph density vector dEL of the Erdős–Laskar graphon (x = 1/ 3,
p(K2 ) = 1/2, p(K3 ) ≈ 0.01517244)
                         √            on every tensor at N = 4, 5, 6, 7: all linear and quadratic
K3 -constraints at c = 2( 3 − 1) vanished to < 3 × 10−18 , and every SOS moment matrix was
positive semidefinite to < 9 × 10−17 .

              Table 2: Flag Algebra relaxation hierarchy for Erdős Problem #1033.
N     |FN |     SOS blocks           K3 -SOS blocks     Unrounded SDP      Exact zero-float bound
 4      11        3 (2, 4, 4)              —                 1.32659      500 = 1.3260 (Lean 4 kernel)
                                                                          663

 5      34         5 (6, 84 )              —                 1.43415             — (diagnostic)
 6     156     14 (4, 202 , 1611 )      1 (8 × 8)            1.45590      2000 = 1.4555 (stdlib 0-float)
                                                                          2911

 7    1,044   39 (20, 724 , 3234 )     4 (16 × 16)           1.46330       80 = 1.4625 (stdlib 0-float)
                                                                           117




5.2    Exact Bipartite-Nullspace Projection and Constructive V ⊤ V Rounding
At N = 7, scaling all flag-product tensors by 7! = 5040 converts every entry of p(K3 ), (p(K2 ) −
                                                                 (ti) (ti)
2 )p(H0 ), JF · 1KK3 , JF · DK3 KK3 , the four K3 -SOS tensors (AR , BR ), and all 39 standard SOS
1

tensors (t = 1: 1 × 20; t = 3: 4 × 72; t = 5: 34 × 32) into exact integers.
    To achieve zero-error rational rounding despite exact tightness at Kn/2,n/2 :

 1. Exact nullspace projection: For each SOS type τ , we enumerate all proper 2-colorings
    χ of τ induced by Kn/2,n/2 and form the exact integer flag-evaluation vectors vbip (τ, χ).
    Using exact rational linear algebra, we compute a full-rank integer matrix Bτ whose rows
    span span{vbip (τ, χ)}⊥ and solve the interior-margin SDP in projected variables Q   e τ ⪰ 0,
    enforcing strict positive margin s > 0 on all 1,040 non-complete-bipartite graphs and on the
    three complete-bipartite edge-density multipliers αK5,0 , αK4,1 , αK3,2 .

                                                       8
```

---

## Page 9

```text
2. Constructive V ⊤ V factorization: We eigendecompose        √ each projected matrix Qτ (and
                                                                                          e
     each K3 -SOS matrix Rti ), round the square-root factors λk uk to integer vectors at scale
     D = 107 , and reconstruct the exact integer Gram matrices Qτ = (Vτ Bτ )⊤ (Vτ Bτ ) in original
     flag coordinates. Positivity is thus guaranteed constructively by (2) without relying on the
     nullspace projection matrix Bτ for PSD soundness during verification.
  3. Exact rank-3 bipartite closure: On the four complete bipartite 7-vertex graphs ordered
     as B7 = (K7,0 , K6,1 , K5,2 , K4,3 ) (with Kn/2,n/2 weights (2, 14, 42, 70)⊤ ), every triangle term
     vanishes identically and the weighted sum of our projected SOS terms is identically zero.
     The 3 × 4 integer incidence matrix of (K5,0 , K4,1 , K3,2 ) against (K7,0 , K6,1 , K5,2 , K4,3 ),
                                           720         0
                                                                     
                                    −2520       −120
                                    0    −1800 1200 −360 ,
                                                         
                                      0     0   −1200 720

      has exact rank 3 and annihilates (2, 14, 42, 70)⊤ on all three rows. Because the projected
      SOS terms satisfy the same linear relation (2, 14, 42, 70) · LSOS |B7 = 0, the 4-equation
      system reduces consistently to a 3 × 3 nonsingular rational linear system that uniquely
      determines rational weights αK5,0 , αK4,1 , αK3,2 —verified strictly positive in exact rational
      arithmetic—forcing all four complete bipartite 7-vertex graphs to evaluate to exact 0.

5.3    Exact Verification Summary and Effective Threshold for c = 117/80
The resulting N = 7 certificate (certificates/erdos1033_n7_117_80.json, 447 KB, SHA-256
a2a787537c2c03947cdd6a5bccb030ed0c086a09a742d80aeb1601acf1631b28) comprises 1,366
constructive SOS squares across 39 types, 64 constructive K3 -SOS squares across 4 triangle-
containing 4-vertex types, 170 active S3 -symmetrized linear K3 -flags, and 28 active edge-density
multipliers.
    Our independent pure-stdlib Python verifier (verify/verify_zero_float.py, AST-audited
for 0 float literals and 0 calls to float) generates all 1,044 unlabeled 7-vertex graphs from
scratch and verifies in 8 seconds:
  • All 4 complete bipartite 7-vertex graphs evaluate to exact 0.
  • All 103 non-complete-bipartite triangle-free 7-vertex graphs (84 non-complete bipartite and
    19 non-bipartite) satisfy L(H) ≤ −1.723966 × 10−7 < 0.
  • All 937 triangle-containing 7-vertex graphs satisfy L(H) ≤ −ε p(K3 , H) with exact rational
                                      2,537,100,327
                           ε =                          ≈ 6.342751 × 10−7 .
                                  4,000,000,000,000,000

  • The exact finite-n error constant (3) evaluates to Cerr ≈ 22.003282 (CSOS ≈ 10.6689,
    CK2 ≈ 0.9964, CK3 -lin ≈ 8.8098, CK3 -SOS ≈ 1.5281).
  • With η = ( 32 − 117
                    80 )/9 = 240 and 36η = 384,000 , Theorem 3.3 gives the explicit effective
                              1             3     1

    threshold
                                     Cerr
                                           
                           n0 =               + 1 = 13,321,129,315,438.
                                    36η 3 ε
Similarly, our N = 6 certificate (certificates/erdos1033_n6_2911_2000.json, 26.1 KB, SHA-
256 prefix 7abfac78956b692e) passes both independent zero-float verifiers across all 156 graphs
                    2,010,341,381
with exact ε = 750,000,000,000,000 ≈ 2.680455 × 10−6 , exact finite-n error constant Cerr ≈ 20.430339
(CSOS ≈ 10.8373, CK2 ≈ 1.9961, CK3 -lin ≈ 6.3170, CK3 -SOS ≈ 1.2797), and η = 18,000  89
                                                                                          , giving the
explicit effective threshold
                                             Cerr
                                                
                        n0 (N = 6) =                + 1 = 1,751,507,654,661,
                                            36η 3 ε

                                                     9
```

---

## Page 10

```text
2000 n = 1.4555n for all n ≥ n0 (N = 6).
proving h(n) ≥ 2911
   Finally, in Erdos1033/UpperBounds.lean we formally verify the exact gap closure:
                                     117  21
                                     80 − 16
                                                    > 0.9909,
                                1.463877227 − 21
                                              16

                80 = 1.4625 closes more than 99.0% of the gap between Fan’s (1988) published
confirming that 117
lower bound (38 years old) and Wouter CvB’s 2026 butterfly upper bound (44 years after
Bollobás and Erdős posed #1033).


6     Machine Verification, Scope, and Open Problems
6.1   Formalization and Verification Artifacts
All code, certificates, and Lean 4.31.0 proofs are archived under the MIT license in the
companion repository github.com/lluiseriksson/erdos-1033-triangle-degree-sum (tag v1.0.2,
commit 4f1aae6; continuous integration green across Lean 4 compilation, axiom audit, and
both independent zero-float certificate verifiers). The formalization comprises four Lean mod-
ules (Stability.lean, FlagTransfer.lean, N4Certified.lean, and UpperBounds.lean) together
with CheckAxioms.lean, exporting 19 verified core theorems with zero sorry, zero admit, zero
native_decide, and only the standard axioms propext, Classical.choice, and Quot.sound
(with n4_all_64_graphs_le_zero depending solely on propext).

6.2   Scope and Limitations
To ensure strict calibration between formal and computational evidence:
 • Theorem 1.2 (stability), Lemma 3.1, (2), Theorem 3.3 (combining stability with an assumed
   ε Tord ≤ Cerr n2 bound), the abstract decoupling inequality and all four n ≥ 50 overlap bud-
   gets of Proposition 3.2 (decoupling_overlap_lower_bound and decoupling_budget_*_n50),
   and Theorem 1.3 (N = 4, 663500 = 1.326) are verified 100% inside the Lean 4.31.0 kernel.

 • Theorem 1.4 (N = 6, 2911  2000 ; and N = 7, 80 = 1.4625) is a computer-assisted theorem
                                                 117

   combining our Lean-verified stability, overlap-budget, and transfer theorems with the
   paper-proved combinatorial sampling step of Proposition 3.2, the exact normalization
   equivalence of Appendix A, and dual-implementation zero-float exact rational verifica-
   tion of the archived 156-graph and 1,044-graph certificates (verify_zero_float.py and
   verify_atlas_crosscheck.py, both executed in continuous integration). Direct Lean-kernel
   reflection of the full sampling bridge and the 1,044-graph N = 7 evaluation remains open for
   future engineering; as with standard computer-assisted flag-algebra proofs [7], independent
   confirmation of Theorem 1.4 requires executing a verifier on the archived certificates.
 • The unrounded N = 7 SDP feasibility at c = 1.46330 is reported strictly as numerical
   diagnostic evidence and is not part of our certified theorem statements. Similarly, compar-
   isons against the 2026 forum results (rickyc, Wouter CvB, RealBelgian) reflect community
   reports on [1] that have not yet appeared in peer-reviewed journals.

6.3   Open Problems
We highlight three concrete open problems left by this work:
Open Problem 6.1 (Closing the Final 0.00138 Gap and Optimality of the Butterfly). Does
limn→∞ h(n)/n equal Wouter CvB’s butterfly constant βbut = 1.463877226 . . .? Can an N = 8
quadratic K3 -SOS flag algebra (or a stability analysis around the butterfly blow-up) push the
certified lower bound past 1.4638 or resolve the exact constant?

                                               10
```

---

## Page 11

```text
Open Problem 6.2 (In-Kernel Lean 4 Reflection of the N = 7 Certificate). Can the 447 KB
exact integer V ⊤ V certificate for c = 117/80 be reflected directly inside Lean 4 (via chunked
sparse integer evaluation without native_decide) to yield a single kernel-checked proof of
h(n) ≥ 117
        80 n?

Open Problem 6.3 (Higher Cliques ∆r (n, m) via Quadratic Kr -SOS Flag Algebras). Extend
the quadratic K3 -SOS framework and elementary variance stability to Erdős’s generalized clique
degree-sum function ∆r (n, m) for r ≥ 4 just above the Turán threshold m > tr−1 (n) [6, 2].


A     Exact Zero-Float Verification Specification
To allow any reader to audit the N = 6 and N = 7 rational verifications without opaque solver
dependencies, we summarize the exact integer arithmetic checked independently by both verifiers
(verify_zero_float.py using pure Python stdlib and verify_atlas_crosscheck.py using Read
and Wilson’s Graph Atlas via networkx.graph_atlas_g()).

 1. Graph Catalog Cross-Check: verify_zero_float.py enumerates all unlabeled graphs
    up to order 7 recursively from scratch (|F1 | = 1, |F2 | = 2, |F3 | = 4, |F4 | = 11, |F5 | =
    34, |F6 | = 156, |F7 | = 1,044). verify_atlas_crosscheck.py loads all 156 order-6 graphs
    and all 1,044 order-7 graphs directly from Read and Wilson’s standard catalog (networkx.
    graph_atlas_g()) with their native vertex labelings unmodified.

 2. Constructive Gram Matrix Assembly and Cerr Normalization: For each SOS block
    b (with integer projection matrix Bb and integer factor rows Vb at scale D = 106 for N = 6
    or D = 107 for N = 7), the verifier multiplies Vb,orig = Vb Bb in exact integer arithmetic,
    forms Qb = Vb,orig
                   ⊤ V
                        b,orig (scaled by D ), and computes every standard-SOS norm ∥vb,k ∥∞
                                             2

    in (3) directly from the rows of Vb,orig /D (never from projected Vb ). Every K3 -SOS block is
    formed directly as Rσ = Wσ⊤ Wσ (scaled by D2 ) with ∥wσ,k ∥∞ computed from Wσ /D. All
    αH0 ∈ Q≥0 and yF ∈ Z≥0 /D are checked for nonnegativity.
 3. Exact Normalization Equivalence at N = 7 (Scale 7! = 5040): For each host graph
    H on 7 vertices, we verify term by term that the verifier’s integer accumulator divided by
    5040 equals L(H) in Proposition 3.2 identically:

     • t = 1 SOS: 7 63 = 140 ordered triples (x0 ; A, B) with |A| = |B| = 3; summing
                          
                                                                                              (7)
        Qt=1 [f (x0 , A), f (x0 , B)] with multiplier 36 gives weight 36/5040 = 1/140 = Ex0 ,A,B .
     • t = 3 SOS: 7·6·5 42 = 1260 ordered triples (ϕ; A, B) with |ϕ| = 3, |A| = |B| = 2; summing
                           
                                                                                            (7)
        Qt=3,τ [f (ϕ, A), f (ϕ, B)] with multiplier 4 gives weight 4/5040 = 1/1260 = Eϕ,A,B .
     • t = 5 SOS: 7 · 6 · 5 · 4 · 3 = 2520 ordered 5-tuples ϕ paired with the unique unordered re-
       maining pair {z1 , z2 }; since Qt=5,τ is symmetric, accumulating 2 Qt=5,τ [f (ϕ, z1 ), f (ϕ, z2 )]
                                                                                (7)
       sums over both orders (z1 , z2 ) and (z2 , z1 ), giving weight 1/5040 = Eϕ,z1 ,z2 .
     • Linear K3 -flags: 7 · 6 · 5 · 4 = 840 ordered tuples (ϕ3 , y) (determining the remaining 3-set
       Z = V (H) \ {ϕ3 , y} and its unique S3 -orbit class F ∈ F6K3 out of 220 orbits, with orbit
       indicator 1(ϕ3 ,Z)∈[F ] ∈ {0, 1} summing to 1); accumulating 6 yF (c − dϕ3 (y)) gives weight
                               (7)
        6/5040 = 1/840 = Eϕ3 ,y,Z .
     • Quadratic K3 -SOS: 7 · 6 · 5 · 4 · 3 = 2520 ordered tuples (ψ, y) (where ψ = (x0 , x1 , x2 , x3 )
       with (x0 , x1 , x2 ) an ordered triangle and x3 matching canonical adjacency pattern
       {000, 100, 110, 111}) paired with the unique unordered remaining pair {z1 , z2 }; since
       Rti is symmetric, accumulating 2 Rti [f1 , f2 ] (c − dϕ3 (y)) counts both orders (z1 , z2 ) and
                                                  (7)
       (z2 , z1 ), giving exact weight 1/5040 = Eψ,y,z1 ,z2 with no factor-of-2 discrepancy.



                                                  11
```

---

## Page 12

```text
• Edge-density multipliers: 72 = 21 unordered pairs {u, v} (determining the remaining
                                        

                                                              / E) gives weight ±120/5040 =
       5-graph H0 ); accumulating ±120 αH0 (for uv ∈ E vs. uv ∈
                   (7)
       ± 2 · 21 = Ee,S [(1e∈E − 2 )1S =H0 ].
         1   1                  1     ∼

 4. Exact Normalization Equivalence at N = 6 (Scale 6! = 720): Identically, on each                     host
    graph H on 6 vertices, the integer multipliers divide 720 to match E : t = 0 SOS ( 3 = 20
                                                                                (6)                  6

    splits, mult. 36); t = 2 SOS (6 · 5 42 = 180 splits, mult. 4); t = 4 SOS (6 · 5 · 4 · 3 · 2 = 720
                                           

    ordered tuples (ϕ, z1 , z2 ), mult. 1); linear K3 -flags (6 · 5 · 4 · 3 = 360 ordered tuples (ϕ3 , y)
    with 72 unsymmetrized labeled 5-flags, mult. 2); quadratic K3 -SOS (360 ordered tuples
    (ϕ3 , y) paired with the unique unordered pair {z1 , z2 }, accumulating        2 R[f1 , f2 ](c − dϕ3 (y))
    for both orders, total 720); and edge-density multipliers ( 2 = 15 unordered pairs, mult.
                                                                         6

                   15 ). Here p(K3 , H) = 36 T (H)/720.
    ±24 = ± 12 · 720
 5. Bit-for-Bit Dual Verifier Agreement: Dividing the exact rational sum by N ! yields
    L(H) ∈ Q. Both independent implementations agree bit-for-bit on all 156 graphs (N = 6)
    and all 1,044 graphs (N = 7): exact 0 on the four complete bipartite graphs, strictly negative
    on all non-complete-bipartite triangle-free graphs, and maxp(K3 ,H)>0 L(H)/p(K3 , H) = −ε
                 2,010,341,381
    with ε = 750,000,000,000,000                     2,537,100,327
                                 (N = 6) and ε = 4,000,000,000,000,000 (N = 7).
 6. Extremal Graphon
                √          Sanity Check: On the exact Erdős–Laskar graphon density vector
    dEL (x = 1/ 3, p(K2 ) =√1/2, p(K3 ) = 0.01517244 . . .) at N = 7, all linear and quadratic
    K3 -constraints at c = 2( 3 − 1) vanish to < 2 × 10−18 , all edge-density multipliers vanish
    to < 7 × 10−18 , and all 39 SOS moment matrices are positive semidefinite to < 9 × 10−17 .


References
[1] T. F. Bloom, Erdős Problem #1033 (problem page and discussion thread, including 2026
    contributions by rickyc, Wouter CvB, and RealBelgian), https://www.erdosproblems.
    com/1033, accessed December 2, 2026.

[2] B. Bollobás and V. Nikiforov, Degree powers in graphs with forbidden subgraphs, Electronic
    Journal of Combinatorics 11 (2004), #R42.

[3] P. Erdős, Some of my favourite problems in various branches of combinatorics, Matematiche
    (Catania) 47 (1992), 231–240; see also Problems and results on graphs and hypergraphs:
    similarities and differences, in Mathematics of Ramsey Theory, 1982, p. 71.

[4] P. Erdős, Some of my favorite solved and unsolved problems in graph theory, Quaestiones
    Mathematicae 16 (1993), 333–350 (p. 344).

[5] P. Erdős and R. Laskar, A note on the size of a chordal subgraph, Congressus Numerantium
    48 (1985), 81–86.

[6] G. Fan, Degree sum for a triangle in a graph, Journal of Graph Theory 12 (1988), 249–263.

[7] A. A. Razborov, Flag algebras, Journal of Symbolic Logic 72 (2007), no. 4, 1239–1282.




                                                    12
```
