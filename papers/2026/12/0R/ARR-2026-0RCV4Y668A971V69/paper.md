# Cubelike Graph Duality, Exact Small-Complement Bounds, and Subspace Codimension for Ben Green's Open Problem 52

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-0RCV4Y668A971V69 v1 [Combinatorics] 2 Dec 2026


                                                                          Cubelike Graph Duality, Exact Small-Complement
                                                                         Bounds, and Subspace Codimension for Ben Green’s
                                                                                         Open Problem 52
                                                                                                                     Lluis Eriksson
                                                                                                      Independent Researcher, Östersund, Sweden
                                                                                                               editor@airr.science

                                                                                                                   December 2, 2026


                                                                                                                         Abstract
                                                                                  Ben Green’s Open Problem 52 asks whether every subset A ⊆ Fn2 admitting an additive
                                                                              complement S of size K (A + S = Fn2 ) must contain an affine subspace of codimension
                                                                              OK (1) in its sumset 2A = A + A. Following
                                                                                                                       √      the 2025 observation of Hosseini and   √ Alweiss
                                                                              that Hamming balls of radius n/2 − n with |S| = O(n) force codimension Ω( K), the
                                                                              true quantitative dependence on K and even the K = 4 case remain open. We develop a
                                                                              unified cross-domain framework linking Problem 52 to chromatic theory of cubelike graphs,
                                                                              combinatorial discrepancy, finite symplectic radical duality, and cographic snarks, and
                                                                              formally verify all six main theorems in Lean 4.31.0 + Mathlib (0 sorry, 0 native_decide,
                                                                              standard axioms only).
                                                                                  Specifically, we prove: (1) a structural duality between additive complements of size K
                                                                              and K-colorable cubelike graphs Cay(Fn2 , (A + A)c ) (exact for linear subspaces in 2A), with
                                                                              a converse transversal lift for K = 2r ; (2) an elementary sharp resolution of Problem 52 for
                                                                              K ≤ 3 (and Problem 53 for K = 2) yielding a linear subspace of codimension at most 1 in 2A;
                                                                                                                                                        p in all dimensions
                                                                              (3) a resolution of Problem 52 for all translated permutation-invariant sets
                                                                              n and all K ≥ 1 with linear subspace√     codimension  at most  min(K,   ⌊   2K ln(2K)⌋) + 1—
                                                                              matching Hosseini–Alweiss up to log K—together with the sharp K = 4 covering radius
                                                                              bound ρ(S) ≥ n/2 − 1; (4) linear 4-colorability (χlin ≤ 4) of all quadratic 4-colorings
                                                                                        2 → F2 in all dimensions m via exact radical duality; (5) cographic 4-colorability
                                                                              (g, h) : Fm      2

                                                                              rigidity showing that a bridgeless cubic graph G is 3-edge-colorable if and only if its cographic
                                                                              cubelike graph Cay(FE  2 / Cut(G), B(G)) is 4-colorable (and equivalently linearly 4-colorable);
                                                                              and (6) an exact spectral and fractional-chromatic barrier showing that Cay(F92 , {wt ≥ 7})
                                                                              satisfies every second-order Fourier/Delsarte relaxation of a 4-coloring with strict margin
                                                                              (χf ≤ 256/65 < 4), yet blocks every codimension-2 subspace (χlin ≥ 8). Independent exact
                                                                              rational and CaDiCaL SAT certificates confirm linear 4-colorability for all 231 cubelike graphs
                                                                              on F52 and codimension-2 linear subspaces in 2A for Problem 52 at K = 4, n ≤ 6.


                                                                         1    Introduction and Main Results
                                                                         Let Fn2 denote the n-dimensional vector space over the two-element field F2 . In his collection 100
                                                                         Open Problems [3], Ben Green posed the following two structural questions on sumsets in Fn2 :

                                                                          • Problem 52. Suppose A ⊆ Fn2 admits an additive complement S ⊆ Fn2 of size |S| = K,
                                                                            meaning A + S = Fn2 . Does 2A = A + A contain a coset (affine subspace) of codimension
                                                                            OK (1)?

                                                                          • Problem 53. Suppose Fn2 = A1 ⊔ · · · ⊔ AK is a K-partition. Does some 2Ai contain a coset
                                                                            of codimension OK (1)?


                                                                                                                             1
```

---

## Page 2

```text
For arbitrary subsets A ⊆ Fn2 of density α = 1/K without the covering hypothesis A+S = Fn2 ,
Sanders’ Bogolyubov–Ruzsa theorem [6] guarantees a subspace of codimension O(log4 K) in
                                                                   √
4A, whereas 2A need not contain any coset of codimension o( n): a Hamming ball A =
             √                                     √
B(0, n/2 − c n) of density α has 2A = B(0, n − 2c n), which misses every coset of codimension
     √
< 2c n. In Green’s 2025 update [3], Kaave Hosseini and Ryan Alweiss independently observed
                             √
that taking A = B(0, n/2 − n) with a random complement S of size K = O(n) refutes the
                             Problem 52, demonstrating that any universal codimension bound
stronger O(log K) variant of √
c(K) must satisfy c(K) = Ω( K). However, the OK (1) question remains completely open, even
for K = 4.
Cross-domain synthesis. The core observation driving this paper is that Problem 52 is tightly
coupled (and, for linear subspaces in 2A, directly reduced) to bounding the linear chromatic
number χlin (Γ) = 2dmin (the minimum 2d for which a cubelike graph admits an independent linear
subspace of codimension d) in terms of the ordinary chromatic number χ(Γ) of a cubelike graph
Γ = Cay(Fn2 , B). Through this lens, Payan’s landmark theorem [5] that no cubelike graph has
χ(Γ) = 3 immediately explains why K = 3 collapses to codimension 1, while Tutte’s theory of
nowhere-zero 4-flows [9, 7] and Brouwer’s examples of 6-chromatic cubelike graphs [1] illuminate
the exact algebraic frontier at K = 4.

1.1   Summary of Main Theorems
All six theorems below are proved with complete, self-contained arguments in Sections 2–6 and
mechanically verified without sorry, admit, or native_decide in our accompanying Lean 4.31.0
+ Mathlib repository [2].

Theorem 1.1 (Cubelike Chromatic Duality and Transversal Lift). Let n, K ≥ 1 and A, S ⊆ Fn2
with |S| = K and A + S = Fn2 . Set B := Fn2 \ (A + A) and ΓA := Cay(Fn2 , B). Then:

 (a) χ(ΓA ) ≤ K, and A + A contains a linear subspace of codimension ≤ d if and only if ΓA
     admits an independent linear subspace of codimension ≤ d (equivalently, χlin (ΓA ) ≤ 2d ).

  (b) Conversely, for any r, m ≥ 1 and any 2r -colorable cubelike graph Cay(Fm 2 , B) with proper
      coloring f : Fm
                    2 → Fr , the transversal A := {(f (w), w) : w ∈ Fm } ⊆ Fr × Fm has additive
                         2                    f                      2       2     2
      complement S = Fr2 ×{0} of size 2r and satisfies (Af +Af )∩({0}×Fm2 ) ⊆ {0}×(F2 \B), with
                                                                                      m

      equality whenever B equals the maximal connection set B(f ) := {z ∈ F2 : ∀w, f (w + z) ̸=
                                                                             m

      f (w)}.

Theorem 1.2 (Sharp Resolution for K ≤ 3 and Problem 53 for K = 2). For every n ≥ 1:

 (a) Every subset A ⊆ Fn2 with 2|A| ≥ 2n contains a linear subspace V ≤ Fn2 of codimension at
     most 1 in A + A.

  (b) If A, S ⊆ Fn2 satisfy |S| ≤ 3 and A + S = Fn2 , then 2|A| ≥ 2n , and hence A + A contains a
      linear subspace of codimension at most 1.

  (c) For every 2-covering Fn2 = A1 ∪ A2 , at least one of A1 + A1 or A2 + A2 contains a linear
      subspace of codimension at most 1.

Theorem 1.3 (Sublinear Resolution for Symmetric Sets and Sharp K = 4 Covering Radius).
Let n ≥ 1 and K ≥ 1. Suppose A ⊆ Fn2 is a translate t0 + A0 of a permutation-invariant
(Hamming-weight-defined) subset A0 ⊆ Fn2 , and suppose A + S = Fn2 for some S ⊆ Fn2 with
|S| = K. Then:

 (a) (Deterministic linear-algebraic bound.) A + A contains a linear subspace of codimension
     at most K + 1.


                                                2
```

---

## Page 3

```text
(b) (Sublinear Hoeffding bound.) A + A contains a linear√subspace of codimension
                                                                                √ at most
     ⌊ 2K ln(2K)⌋ + 1, matching the Hosseini–Alweiss Ω( K) lower bound up to log K.
      p


 (c) (Sharp K = 4 covering radius bound.) For every n ≥ 1 and every four centers s0 , s1 , s2 , s3 ∈
     Fn2 , there exists x0 ∈ Fn2 such that n ≤ 2 d(x0 , si ) + 2 for all i ∈ {0, 1, 2, 3}. In particular,
     every Hamming ball B(0, r) admitting a 4-element additive complement satisfies 2r ≥ n − 2
     and contains a coordinate subspace of codimension at most 2 in 2B(0, r).

Theorem 1.4 (Linear 4-Colorability of All Quadratic Cubelike Colorings). For every m ≥ 1
and every pair of quadratic forms g, h : Fm2 → F2 (with g(0) = h(0) = 0 and alternating bilinear
polar forms Bg , Bh ), the induced 4-colorable cubelike connection set

                               2 : ∀x ∈ F2 , (g(x + z), h(x + z)) ̸= (g(x), h(x))}
              B(g, h) := {z ∈ Fm         m


                                                                           2 , B(g, h))) ≤ 4).
admits an independent linear subspace of codimension at most 2 (χlin (Cay(Fm

Theorem 1.5 (Cographic 4-Colorability Rigidity for Cubic Graphs).

 (a) (Forward rigidity, formalized in Lean 4.) Let R be a cubic cographic representation in Fm       2 :
     a collection of edge vectors {be : e ∈ E} ⊆ F2 and cubic vertices V each incident to three
                                                       m

                                                                                      2 , {be : e ∈ E})
     edges (e1 , e2 , e3 ) satisfying the 3-cut relation be1 + be2 + be3 = 0. If Cay(Fm
     is 4-colorable, then R admits a proper 3-edge-coloring (Tait coloring).

 (b) (Equivalence for bridgeless cubic graphs.) In particular, for any bridgeless cubic graph
     G = (V, E) with cographic cubelike graph Γ∗ (G) := Cay(FE      2 / Cut(G), {be : e ∈ E}) (where
     be := [1e ] ̸= 0), the following are equivalent: (i) G is 3-edge-colorable; (ii) χlin (Γ∗ (G)) ≤ 4;
     and (iii) χ(Γ∗ (G)) ≤ 4.

Theorem 1.6 (Universal Subspace-Weight Blocking and Second-Order Spectral Barrier). For
all n, d ≥ 0:

 (a) Every linear subspace V ≤ Fn2 of codimension ≤ d contains a vector v ∈ V of Hamming
     weight wt(v) ≥ n − d. Hence Bn,d := {z ∈ Fn2 : wt(z) ≥ n − d} admits no independent
     linear subspace of codimension ≤ d (χlin ≥ 2d+1 ).

 (b) For every r with 2r < n − d, the Hamming ball A = B(0, r) ⊆ Fn2 induces an exact
     nonnegative probability distribution wA (γ) = | x∈A (−1)γ·x |2 /(2n |A|) on Fn2 with wA (0) =
                                                    P

     |A|/2n , whose Fourier transform FA (z) = γ wA (γ)(−1)γ·z satisfies FA (z) ≥ 0 everywhere
                                                P

     and FA (z) = 0 for all z ∈ Bn,d .

 (c) At n = 9, d = 2, r = 3, we have |A| = 130, wA (0) = 65/256 > 1/4 (giving fractional
     chromatic number χf (Cay(F92 , B9,2 )) ≤ 256/65 < 4), B9,2 blocks every codimension-2
     subspace (χlin ≥ 8), and by Theorem 1.3(c) no 4 translates of A cover F92 .

    Theorem 1.6(c) establishes a rigorous methodological barrier: any proof attempt relying solely
on χf (Γ) ≤ 4 or any weaker second-order Fourier, Hoffman, Delsarte-LP, or Lovász-ϑ relaxation
cannot force χlin (Γ) ≤ 4, since Cay(F92 , {wt ≥ 7}) satisfies all such L2 spectral relaxations with
strict margin (χf ≤ 256/65 < 4) while having χlin ≥ 8 (even though its ordinary chromatic
number χ is not determined here and no four translates of B(0, 3) cover F92 ). Thus resolving
Problem 52 at K = 4 requires genuinely higher-order or structural combinatorial methods
beyond L2 spectral positivity.




                                                   3
```

---

## Page 4

```text
2    Cubelike Chromatic Duality
Proof of Theorem 1.1. For (a), enumerate S = {s1 , . . . , sK }. Since A + S = Fn2 , each x ∈ Fn2
admits an index c(x) ∈ {1, . . . , K} such that x + sc(x) ∈ A. If c(x) = c(y) = i, then x + si ∈ A
and y + si ∈ A, so
                               x + y = (x + si ) + (y + si ) ∈ A + A,
whence x + y ∈     / B = (A + A)c . Thus c : Fn2 → {1, . . . , K} is a proper K-coloring of ΓA =
Cay(F2 , B). Moreover, a linear subspace V ≤ Fn2 satisfies V ⊆ A + A if and only if V ∩ B = ∅,
        n

establishing the exact equivalence of subspace codimension and χlin (ΓA ) ≤ 2d .
     For (b), let Af = {(f (w), w) : w ∈ Fm    2 } and S = F2 × {0}. Any (u, w) ∈ F2 × F2 decomposes
                                                            r                          r    m

as (f (w), w) + (u + f (w), 0) ∈ Af + S, so Af + S = F2 × F2 . If (0, z) ∈ Af + Af , then
                                                                  r     m

                                                                                            / B because f
(f (w1 ), w1 ) + (f (w2 ), w2 ) = (0, z) gives w1 + w2 = z and f (w1 ) = f (w2 ), forcing z ∈
is a proper coloring of Cay(F2 , B); this yields the inclusion (Af +Af )∩({0}×F2 ) ⊆ {0}×(Fm
                                  m                                                    m
                                                                                                   2 \B).
When B = B(f ) is the maximal connection set of f , every z ∈             / B(f ) admits w ∈ Fm   2 with
f (w + z) = f (w), so (0, z) = (f (w), w) + (f (w + z), w + z) ∈ Af + Af , giving equality.

Remark 2.1. By Theorem 1.1(a), any cubelike graph theorem of the form “χ(Γ) ≤ K =⇒
χlin (Γ) ≤ 2d(K) ” immediately yields a linear subspace (and hence an affine subspace) of codi-
mension ≤ d(K) in 2A for Problem 52. Conversely, in Theorem 1.1(b), any linear subspace
U ≤ Fr2 × Fm  2 contained in Af + Af intersects {0} × F2 in an independent linear subspace
                                                          m

of Cay(Fm 2 , B) of codimension at most codim(U ) in F2 (whereas an arbitrary affine coset
                                                         m

x + U ⊆ Af + Af need not meet {0} × F2 ). In particular, Payan’s theorem [5] (χ(Γ) ̸= 3)
                                             m

directly forces χ(ΓA ) ≤ 2 (hence χlin (ΓA ) ≤ 2, codimension 1) whenever |S| = 3. In the next
section we give a completely elementary proof of the K ≤ 3 case that bypasses Payan’s theorem
and explicitly characterizes the missing sumset elements via the stabilizer Stab(A).


3    Elementary Sharp Resolution for K ≤ 3
Proof of Theorem 1.2. For (a), observe that for any x ∈   / A + A, the sets A and A + x are disjoint
and have equal cardinality |A|. If 2|A| > 2n , no such x can exist, so A + A = Fn2 (codimension 0).
Suppose 2|A| = 2n and A + A =                       / A + A. For every x ∈
                                 ̸ Fn2 , and fix x0 ∈                       / A + A, disjointness and
|A| + |A + x| = 2 force A + x = Ac = A + x0 , so x + x0 ∈ Stab(A) := {h ∈ Fn2 : A + h = A}.
                   n

Notice that Stab(A) is a linear subspace of Fn2 , and x0 ∈  / Stab(A) (otherwise picking any a ∈ A
gives a + x0 ∈ A and hence x0 = a + (a + x0 ) ∈ A + A). Passing to the quotient Fn2 / Stab(A)
and taking a linear complement C of span{[x0 ]}, its preimage H ≤ Fn2 is a codimension-1
subspace containing Stab(A) and avoiding x0 . Every x ∈ H must lie in A + A: otherwise
x + x0 ∈ Stab(A) ≤ H, which would imply x0 = x + (x + x0 ) ∈ H, a contradiction.
    For (b), since A + S = Fn2 with |S| ≤ 3, pick s0 , s1 , s2 ∈ S (repeating elements if |S| < 3)
such that S ⊆ {s0 , s1 , s2 }, and set s3 := s0 + s1 + s2 . For any x ∈ Fn2 , applying the covering
hypothesis x′ ∈ A + S to the four points x, x + s1 + s2 , x + s0 + s2 , and x + s0 + s1 shows that
each of the four 3-element subsets of {x + s0 , x + s1 , x + s2 , x + s3 } intersects A. Therefore at
least 2 of these 4 elements belong to A:

                     1A (x + s0 ) + 1A (x + s1 ) + 1A (x + s2 ) + 1A (x + s3 ) ≥ 2.

Summing over all x ∈ Fn2 gives 4|A| ≥ 2 · 2n , i.e., 2|A| ≥ 2n . Applying (a) yields a codimension-1
linear subspace in A + A.
    For (c), Fn2 = A1 ∪ A2 gives |A1 | + |A2 | ≥ 2n , so max(|A1 |, |A2 |) ≥ 2n−1 , and (a) applies
immediately.




                                                   4
```

---

## Page 5

```text
4    Symmetric Sets via Discrepancy and Sphere Sumsets
Let wt(x) := |{j ∈ [n] : xj ̸= 0}| denote Hamming weight and d(x, y) := wt(x + y) Hamming
distance. Write σ(a) := (−1)a ∈ {−1, +1} for a ∈ F2 , so that for any s, x ∈ Fn2 ,
                                    n
                                           σ(sj ) σ(xj ) = n − 2 d(x, s).                             (1)
                                    X

                                    j=1

Lemma 4.1 (Basic Feasible Solution Reduction). For any K, n ≥ 0 and any matrix M ∈ RK×n ,
there exists u ∈ [−1, 1]n satisfying M u = 0 such that the fractional support F (u) := {j ∈ [n] :
|uj | < 1} has cardinality |F (u)| ≤ K.
Proof. Start with u = 0 ∈ [−1, 1]n , which satisfies M u = 0. Suppose |F (u)| > K. The restricted
linear map T : RF (u) → RK , (T w)i = j∈F (u) Mi,j wj , has dim RF (u) > K, so there exists a
                                         P

nonzero w ∈ ker T . Extending w by zero outside F (u) to v ∈ Rn , we have M v = 0 and the set
J := {j ∈ F (u) : vj ̸= 0} is nonempty. For each j ∈ J, let

                                                (1 − uj )/vj             if vj > 0,
                                              (
                                   tj :=
                                                (−1 − uj )/vj            if vj < 0.
Because |uj | < 1, we have tj > 0 for all j ∈ J. Setting t∗ := minj∈J tj > 0 (attained at
j ∗ ∈ J) and u′ := u + t∗ v, we preserve u′ ∈ [−1, 1]n and M u′ = 0, while |u′j ∗ | = 1 gives
F (u′ ) ⊆ F (u) \ {j ∗ }. Strong induction on |F (u)| completes the proof.

Lemma 4.2 (Discrete Hoeffding Discrepancy Bound). Let K ≥ 1 and s1 , . . . , sK ∈ Fn2 . Then:
 (a) There exists x0 ∈ Fn2 such that |n − 2 d(x0 , si )| ≤ K for all i ∈ {1, . . . , K}.
 (b) There exists x0 ∈ Fn2 such that |n − 2 d(x0 , si )| ≤ ⌊ 2K ln(2K)⌋ for all i ∈ {1, . . . , K}.
                                                                           p

Proof. Apply Lemma 4.1 to Mi,j := σ((si )j ) ∈ {−1, +1} to obtain u ∈ [−1, 1]n with M u = 0
                                                                                       / F,
and |F | ≤ K, where F = F (u). For any rounding x ∈ Fn2 matching σ(xj ) = uj for all j ∈
equation (1) and M u = 0 give
                                 n − 2 d(x, si ) =             Mi,j σ(xj ) − uj .
                                                         X                               

                                                         j∈F

For (a), rounding each j ∈ F to the nearest sign (σ(xj ) = +1 if uj ≥ 0, else −1) yields
|σ(xj ) − uj | ≤ 1, hence |n − 2 d(x, si )| ≤ |F | ≤ K.
                                                                                     1+vj uj
   For (b), endow {−1, +1}F with the finite product probability measure P (v) := j∈F         .
                                                                                Q
                                                                                       2
By Hoeffding’s one-variable inequality [4], for every µ ∈ [−1, 1] and τ ∈ R,
                              1 + µ τ (1−µ) 1 − µ τ (−1−µ)     2
                                   e       +     e         ≤ eτ /2 ,
                                2             2
proved by differentiating g(s) = ln(pes + 1 − p) − ps − s2 /8 (with p = (1 + µ)/2, s = 2τ ):
g(0) = g ′ (0) = 0 and g ′′ (s) = p(1 − p)es /(pes + 1 − p)2 − 1/4 ≤ 0 by AM–GM. For any λ > 0
and each i ∈ [K], independence over j ∈ F yields
                                                P
                                           ±λ           Mi,j (vj −uj )               2         2
                                 P (v) e
                        X                                                    Y
                                                  j∈F                    ≤         eλ /2 ≤ eKλ /2 .
                    v∈{−1,+1}F                                               j∈F

Set t := ⌊ 2K ln(2K)⌋ + 1 > 2K ln(2K) and λ := t/K > 0.  If every v ∈ {−1, +1}F had
           p                       p

|n − 2 d(xv , si )| ≥ t for some i, averaging K    λDi (v) + e−λDi (v) ≥ eλt against P would give
                                             P
                                              i=1 e

                                          2               t2        Kλ2
                        eλt ≤ 2K eKλ /2 ⇐⇒                   = λt −     ≤ ln(2K),
                                                         2K          2
contradicting t2 > 2K ln(2K). Hence some v satisfies            |n − 2 d(xv , si )| < t for all i. Since
n − 2 d(xv , si ) ∈ Z, this forces |n − 2 d(xv , si )| ≤ ⌊ 2K ln(2K)⌋.
                                                          p


                                                           5
```

---

## Page 6

```text
Lemma 4.3 (Hamming Sphere Sumset Lemma). Let 0 ≤ w ≤ n and Sw := {x ∈ Fn2 : wt(x) =
w}. Then Sw + Sw contains every z ∈ Fn2 of even Hamming weight with wt(z) ≤ 2 min(w, n − w).

Proof. Write wt(z) = 2r with r ≤ min(w, n − w). Partition supp(z) into two disjoint subsets
P1 , P2 of size r. Since w − r ≤ n − 2r = | supp(z)c |, select Q ⊆ supp(z)c with |Q| = w − r.
Setting x := 1P1 ∪Q and y := 1P2 ∪Q yields wt(x) = wt(y) = w and x + y = 1P1 △P2 = z.

Proof of Theorem 1.3. For (a) and (b), let B ∈ {K, ⌊ 2K ln(2K)⌋}. Applying Lemma 4.2 to
                                                               p

the shifted complement {s + t0 : s ∈ S} gives x0 ∈ Fn2 with |n − 2 d(x0 , s + t0 )| ≤ B for all s ∈ S.
Since A + S = Fn2 , write x0 = a + s with a ∈ A, s ∈ S, and set a0 := a + t0 = x0 + (s + t0 ) ∈ A0 .
Its weight w0 := wt(a0 ) = d(x0 , s + t0 ) satisfies

                            2 min(w0 , n − w0 ) = n − |n − 2w0 | ≥ n − B.

By permutation-invariance of A0 , the entire Hamming sphere Sw0 lies in A0 , so Sw0 + Sw0 ⊆
A0 + A0 = A + A. Consider the linear subspace
                             n                                               n           o
                    Un,B := z ∈ Fn2 : z1 = · · · = zmin(n,B) = 0 and               zj = 0 .
                                                                             X

                                                                             j=1

Clearly codim(Un,B ) ≤ B +1, and every z ∈ Un,B has even weight wt(z) ≤ n−B ≤ 2 min(w0 , n−
w0 ). By Lemma 4.3, Un,B ⊆ Sw0 + Sw0 ⊆ A + A.
     For (c), translate by s0 so that c0 = 0 and ci = si + s0 (i = 1, 2, 3). Partition the coordinates
[n] into the 8 atoms Iv := {j ∈ [n] : (c1 (j), c2 (j), c3 (j)) = v} for v ∈ F32 . Within each atom Iv ,
choosing ⌊|Iv |/2⌋ ones contributes identically to all four distances, reducing the discrepancy to
the 8-bit parity vector pv = |Iv | mod 2 ∈ {0, 1}. An explicit 16 × 16 lookup table over all 256
parity patterns p ∈ {0, 1}8 (verified in the pure Lean kernel via decide, with rounding bitmask
≤ 32) chooses uv ∈ {0, pv } achieving v pv ≤ 2di (u) + 2 for all four centers i ∈ {0, 1, 2, 3}, which
                                             P

lifts to n ≤ 2 d(x0 , si ) + 2 for all i. This bound is sharp in every dimension n = 2k ≡ 2 (mod 4):
                                               2 , every x ∈ F2 with block weights w1 , w2 ∈ {0, . . . , k}
taking S = {0k 0k , 1k 0k , 0k 1k , 1k 1k } ⊆ F2k             2k

satisfies mins∈S d(x, s) = min(w1 , k −w1 )+min(w2 , k −w2 ) ≤ (k −1)/2+(k −1)/2 = n/2−1.

Remark 4.4. The same proof extends immediately to r-block-symmetric sets A ⊆ Fn2 (invariant
under Sn1 × · · · × Snr on a fixed coordinate partition [n] = I1 ⊔ · · · ⊔ Ir ): applying Lemma 4.2
independently on eachp block Ib produces a product subspace U1 ×· · ·×Ur ⊆ A+A of codimension
at most r(min(K, ⌊ 2K ln(2K)⌋) + 1).


5    Quadratic 4-Colorings and Cographic Rigidity
Proof of Theorem 1.4. For any quadratic form q : Fm    2 → F2 with q(0) = 0 and polar bilinear
form Bq (x, z) = q(x + z) + q(x) + q(z), its radical Rad(q) := {z ∈ Fm2 : ∀x, Bq (x, z) = 0} is a
linear subspace on which q|Rad(q) is a linear functional.
    Suppose z ∈ B(g, h), so (g(x + z) + g(x), h(x + z) + h(x)) ̸= (0, 0) for all x ∈ Fm 2 . Since
g(x + z) + g(x) = Bg (x, z) + g(z), the linear map Lz : F2 → F2 , Lz (x) = (Bg (x, z), Bh (x, z)),
                                                           m     2

misses (g(z), h(z)). Therefore im(Lz ) is a proper subspace of F22 , so some nonzero linear
functional (α, β) ∈ F22 \ {(0, 0)} vanishes on im(Lz ) and takes value 1 at (g(z), h(z)). Setting
qα,β = αg + βh ∈ {g, h, g + h}, we obtain z ∈ Rad(qα,β ) and qα,β (z) = 1.
    Now set R1 := Rad(g), R2 := Rad(h), R3 := Rad(g + h), and let α1 = g|R1 , α2 = h|R2 ,
α3 = (g + h)|R3 . Consider the linear maps

              P : R1 × R2 × R3 → Fm    m
                                  2 × F2 ,               P (v1 , v2 , v3 ) = (v1 + v3 , v2 + v3 ),

              Λ : R1 × R2 × R3 → F2 ,          Λ(v1 , v2 , v3 ) = α1 (v1 ) + α2 (v2 ) + α3 (v3 ).


                                                     6
```

---

## Page 7

```text
2 , so v3 ∈ R1 ∩ R2 ∩ R3 , where Λ(v3 , v3 , v3 ) =
If (v1 , v2 , v3 ) ∈ ker P , then v1 = v3 and v2 = v3 in Fm
g(v3 ) + h(v3 ) + (g(v3 ) + h(v3 )) = 0. Hence ker P ≤ ker Λ, so Λ factors through im(P ) ≤ Fm     2 × F2 .
                                                                                                            m

Extending this functional via a subspace complement of im(P ) to a global linear functional
Θ : Fm2 × F2 → F2 and setting ℓ1 (x) := Θ(x, 0), ℓ2 (x) := Θ(0, x) yields
                m


                          ℓ1 |R1 = α1 ,     ℓ2 |R2 = α2 ,      (ℓ1 + ℓ2 )|R3 = α3 .

Consequently, for V := ker(ℓ1 ) ∩ ker(ℓ2 ) (codimension ≤ 2), every z ∈ V satisfies g(z) = 0 if
z ∈ R1 , h(z) = 0 if z ∈ R2 , and (g + h)(z) = 0 if z ∈ R3 , so V ∩ B(g, h) = ∅.

Proof of Theorem 1.5. For (a), let f : Fm       2 → {0, 1, 2, 3} be a proper 4-coloring of Cay(F2 , {be :
                                                                                                       m

e ∈ E}). By shifting colors, assume f (0) = 0. For every edge e ∈ E, we have 0 + be = be , so
f (be ) ∈ {1, 2, 3}. Define the 3-edge-coloring c(e) := f (be ) ∈ {1, 2, 3}. At any vertex v ∈ V with
incident edges (e1 , e2 , e3 ), the relation be1 + be2 + be3 = 0 gives be1 + be2 = be3 , be1 + be3 = be2 , and
be2 + be3 = be1 , so {0, be1 , be2 , be3 } induces a K4 . Hence c(e1 ), c(e2 ), c(e3 ) are pairwise distinct.
    For (b), let G = (V, E) be a bridgeless cubic graph and let be := [1e ] ∈ FE         2 / Cut(G) (nonzero
because G is bridgeless). At every vertex v ∈ V with incident edges (e1 , e2 , e3 ), the elementary
cut δ(v) = 1e1 + 1e2 + 1e3 lies in Cut(G), so be1 + be2 + be3 = 0. Thus (iii) =⇒ (i) follows directly
from (a), while (ii) =⇒ (iii) is immediate since χ ≤ χlin . For (i) =⇒ (ii), identify the three edge
colors with F22 \ {0}; any proper 3-edge-coloring c : E → F22 \ {0} satisfies c(e1 ) + c(e2 ) + c(e3 ) = 0
at every vertex v ∈ V . Hence the linear map φ̃ : FE       2 → F2 , φ̃(x) :=
                                                                  2
                                                                                  e∈E xe c(e), vanishes on all
                                                                               P

elementary cuts δ(v) and therefore on all of Cut(G). Descending to the quotient gives a linear
map φ : FE  2 / Cut(G) → F2 with φ(be ) = c(e) ̸= 0 for all e ∈ E; thus ker φ is an independent
                                2

linear subspace of codimension at most 2 in Γ∗ (G), proving χlin (Γ∗ (G)) ≤ 4.

Remark 5.1 (Snarks and the χ < χlin Separation). For any bridgeless cubic graph G, representing
             ∼ m
FE2 / Cut(G) = F2 (m = |E| − |V | + 1 for connected G) via the columns of a generator matrix of
its binary cycle space Cyc(G) = Cut(G)⊥ recovers Γ∗ (G) explicitly. For the Petersen snark P10
(m = 6, |E| = 15), our independent SAT verification in Section 7 confirms that B(P10 ) blocks
all 651 codimension-2 subspaces of F62 (χlin = 8), is neither 4-colorable (also immediate from
Theorem 1.5) nor 5-colorable, and is 6-colorable (χ = 6)—recovering the classic 6-chromatic
cubelike graph on 64 vertices [1].


6    Universal Subspace-Weight Blocking and Spectral Barrier
Proof of Theorem 1.6. For (a), let V ≤ Fn2 have codim(V ) ≤ d, and let q : Fn2 → Q := Fn2 /V be
the quotient map, with dim Q = n − dim V ≤ d. Write 1 = (1, . . . , 1) ∈ Fn2 and let e1 , . . . , en be
the standard basis. Since q(1) = nj=1 q(ej ), choose a subset S ⊆ [n] of minimum cardinality
                                   P

such that q(1) = j∈S q(ej ). By minimality, {q(ej ) : j ∈ S} is linearly independent over
                    P

F2 (any nontrivial linear dependence j∈T q(ej ) = 0 with ∅ =     ̸ T ⊆ S would give a strictly
                                        P

smaller representation S \ T ). Hence |S| ≤ dim Q ≤ d. Setting v := 1 + j∈S ej , we have
                                                                               P

q(v) = q(1) + q(1) = 0, so v ∈ V , and wt(v) = n − |S| ≥ n − d.
    For (b), for any nonempty A ⊆ Fn2 , orthogonality of characters γ∈Fn2 (−1)γ·u = 2n 1u=0 gives
                                                                   P

the exact autoconvolution identity
                                                     |{(x, y) ∈ A × A : x + y = z}|
                 FA (z) =          wA (γ)(−1)γ·z =                                  ≥ 0.
                            X

                            γ∈Fn
                                                                   |A|
                               2


Setting z = 0 yields γ wA (γ) = FA (0) = |A|/|A| = 1, while wA (0) = |A|2 /(2n |A|) = |A|/2n .
                        P

When A = B(0, r) with 2r < n−d, the triangle inequality wt(x+y) ≤ wt(x)+wt(y) ≤ 2r < n−d
implies FA (z) = 0 for all z ∈ Bn,d .
   For (c), at n = 9, d = 2, r = 3, |B(0, 3)| = 90 + 91 + 92 + 93 = 130, so wA (0) =
                                                                       

130/512 = 65/256 > 1/4 (giving χf (Cay(F92 , B9,2 )) ≤ 256/65 < 4). Part (a) gives χlin ≥ 8, while

                                                      7
```

---

## Page 8

```text
Theorem 1.3(c) implies that for any four centers s0 , . . . , s3 ∈ F92 , some x0 satisfies 2 d(x0 , si ) ≥ 7,
i.e., d(x0 , si ) ≥ 4 > 3, so no four translates of B(0, 3) cover F92 .


7     Formal Verification and Exhaustive SAT Certificates
7.1     Lean 4.31.0 + Mathlib Formalization
All six main theorems in Sections 2–6 (with the standard quotient-flow converse Theorem 1.5(b)
proved directly in Section 5, and the equality clause of Theorem 1.1(b) immediate from the defini-
tion of B(f )) are formalized in Lean 4.31.0 + Mathlib [2]. Table 1 maps each theorem to its exact
verified module and declaration name. All five theorem modules (together with Green52.lean
and Green52/CheckAxioms.lean) compile with zero errors and zero warnings, contain zero occur-
rences of sorry, admit, native_decide, or custom axioms, and Green52/CheckAxioms.lean
confirms that all 21 exported theorems depend exclusively on the three standard axioms
[propext, Classical.choice, Quot.sound].

Table 1: Exact correspondence between paper theorems and Lean 4.31.0 formal declarations (all
under Green52/).
    Result           Lean Module                  Verified Declaration(s)
    Theorem 1.1      CubelikeDuality.lean         cubelikeColorable_of_additiveComplement,
                                                  sumset_contains_subspace_iff_hasIndepSubspace,
                                                  cubelike_transversal_lift
    Theorem 1.2      SmallComplement.lean         half_density_sumset_hyperplane,
                                                  card_ge_half_of_complement_le_three,
                                                  green52_of_card_le_three, green53_of_two_parts
    Theorem 1.3      SymmetricDiscrepancy.lean    exists_bfs_zero_sum, exists_balanced_point_hoeffding,
                                                  hamming_sphere_sumset, green52_symmetric_deterministic,
                                                  green52_symmetric_sublinear,
                                                  covering_radius_four_centers
    Theorem 1.4      QuadraticAndCographic.lean   quadratic_four_coloring_hasIndepSubspaceCodim2
    Theorem 1.5(a)   QuadraticAndCographic.lean   tait_coloring_of_cographic_four_colorable
    Theorem 1.6      SpectralBarrier.lean         subspace_contains_high_weight_vector,
                                                  hamming_ball_spectral_certificate,
                                                  spectral_barrier_n9_d2




7.2     Independent Exact Rational and SAT Verification
To probe the open K = 4 frontier beyond the universal Lean theorems above, we ran an inde-
pendent Python + CaDiCaL 1.9.5 verification script (scripts/verify_green52_results.py
in [2]), whose finite results are strictly separated from our universal Lean proofs and summarized
in Table 2.
    For the exhaustive cubelike check on Fm                                                     2m −1
                                                2 (m ∈ {4, 5}), rather than enumerating all 2
connection sets B ⊆ Fm   2 \ {0} individually, we encode the existential negation jointly in a single
CNF formula: Boolean variables bz (z ∈ Fm        2 \ {0}) encode z ∈ B and variables xv,c (v ∈ F2 ,
                                                                                                   m

c ∈ {0, 1, 2, 3}) encode a proper 4-coloring (with symmetry breaking x0,0 = true and exact
one-hot constraints per vertex), together with coloring clauses bz =⇒ ¬(xv,c ∧ xv+z,c ) and
one subspace-blocking clause z∈U \{0} bz for every codimension-2 linear subspace U ≤ Fm        2 (35
                                  W

subspaces for m = 4; 155 for m = 5). A single UNSAT certificate from CaDiCaL 1.9.5 thus
                                 m
simultaneously refutes all 22 −1 cubelike graphs on Fm      2 . By Theorem 1.1(a), these cubelike
certificates already subsume all choices of 4-element complements S for n ∈ {4, 5}; the direct
Problem 52 SAT encoding (using variables for v ∈ A and z ∈            / A + A, with simultaneous
translation (A, S) 7→ (A + s, S + s) for s ∈ A ∩ S fixing 0 ∈ A and 0 ∈ S without changing A + A
or the GL(n, F2 )-orbit of S) extends exhaustive verification to n = 6 across both affine orbits of
4-element complements (S = F22 and S = {0, e1 , e2 , e3 }).

                                                      8
```

---

## Page 9

```text
Table 2: Independent exact rational and exhaustive CaDiCaL SAT verification summary.
    Finite Verification Task        Scope / Instance                   Outcome                         Time
    Exact rational WHT (Fraction)   F92 , B9,2 , A = B(0, 3)           w(0) = 65/256, F |B9,2 = 0    < 0.05 s
    K = 4 parity-atom exhaustion    All 256 patterns in {0, 1}8        Sharp: 1-sided 2, 2-sided 3   < 0.05 s
    Petersen cographic Γ∗ (P10 )    F62 , |B| = 15, 651 subspaces      Blocks all codim-2; χ = 6       0.03 s
    4-col. cubelike =⇒ χlin ≤ 4     All 215 graphs on F42              UNSAT (0 exceptions)            0.01 s
    4-col. cubelike =⇒ χlin ≤ 4     All 231 graphs on F52              UNSAT (0 exceptions)            9.10 s
    Green #52 (K = 4, S = F22 )     F42 , F52 , F62 , codim-2 subsp.   UNSAT (0 exceptions)            0.81 s
    Green #52 (K = 4, S indep.)     F52 , F62 , codim-2 subsp.         UNSAT (0 exceptions)            0.31 s



8     Open Problems
Our theorems and SAT certificates sharpen the frontier around Ben Green’s Problem 52 into
three concrete open questions:

Open Problem 8.1 (Strong Payan Conjecture for χ ≤ 4). Does every 4-colorable cubelike
           2 , B) admit an independent linear subspace of codimension at most 2 (equivalently,
graph Cay(Fm
χ(Γ) ≤ 4 =⇒ χlin (Γ) ≤ 4)? By Theorem 1.1, an affirmative answer (or even a constant
codimension bound χlin (Γ) ≤ 2c ) would completely resolve Ben Green’s Problem 52 for K = 4.

Open Problem 8.2 (Cubic 4-Coloring Frontier). While Theorem 1.4 settles all quadratic pairs
          2 → F2 , pairs of degree-3 Boolean functions have quadratic derivatives (Dz g, Dz h) that
(g, h) : Fm     2

can avoid (0, 0) without any nontrivial linear combination being constant (e.g., q1 (x) = x1 x2 + 1
and q2 (x) = (x1 + 1)x3 + 1 have disjoint zero sets). Does χlin (Cay(Fm2 , B(g, h))) ≤ 4 still hold
for all cubic pairs (g, h)?
                                    √
Open Problem 8.3 (Removing            log K for Symmetric Sets via Discrepancy). Theorem 1.3(b)
proves codimension ≤ ⌊ 2K ln(2K)⌋ + 1 for all permutation-invariant sets in Problem 52 using
                          p

Lemma 4.1 and Hoeffding rounding. Can Spencer’s Six Standard Deviations theorem [8] be
applied to the K × |F | submatrix MF (with |F | ≤ K) produced by Lemma √      4.1—and formalized
constructively—to sharpen the symmetric-set codimension bound to O( K), matching the
Hosseini–Alweiss lower bound up to an absolute constant?


AI Assistance Disclosure
Mathematical synthesis, Lean 4 formalization, and verification engineering were assisted by
Google Antigravity AI. All six main theorems are mechanically verified by the Lean 4.31.0
kernel without sorry or unverified axioms, and all finite computational claims are independently
verified by exact rational and CaDiCaL SAT scripts in [2].


References
[1] A. E. Brouwer, Chromatic number of cubelike graphs, online notes, Eindhoven University of
    Technology, https://www.win.tue.nl/~aeb/graphs/cubelike.html.

[2] L. Eriksson, green52-cubelike-subspaces: Lean 4.31.0 formalization and SAT certificates for
    Ben Green’s Open Problem 52, version 1.0.0, MIT License (2026), https://github.com/
    lluiseriksson/green52-cubelike-subspaces.

[3] B. Green, 100 Open Problems, University of Oxford, 2024 (with 2025 update on Problem 52
    citing K. Hosseini and R. Alweiss), https://people.maths.ox.ac.uk/greenbj/papers/
    open-problems.pdf.


                                                     9
```

---

## Page 10

```text
[4] W. Hoeffding, Probability inequalities for sums of bounded random variables, Journal of the
    American Statistical Association 58 (1963), no. 301, 13–30.

[5] C. Payan, On the chromatic number of cube-like graphs, Discrete Mathematics 103 (1992),
    no. 3, 271–277.

[6] T. Sanders, On the Bogolyubov–Ruzsa lemma, Analysis & PDE 5 (2012), no. 3, 627–655.

[7] P. D. Seymour, Nowhere-zero 6-flows, Journal of Combinatorial Theory, Series B 30 (1981),
    no. 2, 130–135.

[8] J. Spencer, Six standard deviations suffice, Transactions of the American Mathematical
    Society 289 (1985), no. 2, 679–706.

[9] W. T. Tutte, On the algebraic theory of graph colorings, Journal of Combinatorial Theory 1
    (1966), no. 1, 15–50.




                                              10
```
