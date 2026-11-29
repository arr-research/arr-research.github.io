# Unconditional Real-Rootedness of Ehrhart h*-Polynomials for Higher Hypersimplices Delta_{3,n}, Delta_{4,n}, Delta_{5,n} and Rank-k Sparse Paving Matroids

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-74QH2Q65AJ8JKS0W v1 [Mathematics] 29 Nov 2026
Unconditional Real-Rootedness of Ehrhart
h∗-Polynomials for Higher Hypersimplices
∆3,n, ∆4,n, ∆5,n and Rank-k Sparse Paving Matroids
Lluis Eriksson∗
November 29, 2026
Abstract
We resolve the real-rootedness, strict ultra-log-concavity, and unimodality of the Ehrhart
h∗-polynomials for the third, fourth, and fifth hypersimplices ∆3,n, ∆4,n, ∆5,n and for all
sparse paving matroids of ranks k ∈ {3, 4, 5} (and by matroid duality all coranks 3, 4, 5)
on arbitrary ground-set sizes n ≥ k, extending the rank-2 theorem of Ferroni, Jochemko,
and Schröter (2022) and settling the De Loera–Haws–Köppe unimodality conjecture for these
infinite families. Our proof introduces an elementary root-of-unity multisection represen-
tation of h∗(M (k,n,λ); −uk) together with closed-form Law-of-Sines sample points um =
sin(mπ/n)/ sin(mπ/n + π/k) (1 ≤ m ≤ d(k,n) := n − ⌈n/k⌉) at which the dominant conju-
gate pair oscillates as (2/k)Mk(um)n(−1)m. We prove a universal strict modulus dominance
lemma Mk(u) > Mk−1(u) > · · · > M2(u) =
√
1 + uk > M1(u) = 1 for all k ≥ 3 and u > 0,
combine exact cyclotomic factorizations with eight machine-checked Bernstein-positive poly-
nomial inequalities and discrete monotonicity in n to establish explicit effective thresholds
N0(3) = 39, N0(4) = 59, and N0(5) = 412, and close every finite base case (n<N0(k)) across
all λ ≤ ⌊
( n
k−1
)
/k⌋ via aﬀine linearity in λ and zero-float integer sign-alternation certificates
(69,144 exact integer evaluations covering over 1.93 × 1010 parameter pairs (n,λ)). Moreover,
we show that the pure triangle-inequality asymptotic margin ∆asym(k) > 0 persists precisely
for k ∈ {3, 4, 5, 6, 7, 8}, yielding effective asymptotic real-rootedness for all rank-k sparse
paving matroids with k ≤ 8 and n ≥ N0(k). Combining these results with exact Ehrhart co-
eﬀicient computation yields the first infinite explicit families of non-Ehrhart-positive matroid
polytopes (starting at (k,n) = (4, 96) and (5, 38) with c3 < 0) whose h∗-polynomials are prov-
ably strictly real-rooted. Finally, we prove a universal ultra-log-concavity transfer lemma for
arbitrary rank k. All algebraic, cyclotomic, aﬀine sign-preservation, Bernstein-positivity, expo-
nential I3 step-ratio, and ultra-log-concavity transfer cores are formally verified in standalone
Mathlib-free Lean 4.36.0 (74 declarations, 0 sorry, 0 custom axioms).
1 Introduction
Let M be a matroid of rank k on ground set [n] := {1,...,n} with set of bases B(M ). Its matroid
base polytope is the (0, 1)-polytope
P (M ) := conv{eB : B ∈ B(M )} ⊂ Rn,
where eB = ∑ i∈B ei denotes the indicator vector of B. When M = Uk,n is the uniform matroid
of rank k on n elements, P (Uk,n) = ∆k,n = {x ∈ [0, 1]n : ∑n i=1 xi = k} is the (k,n)-hypersimplex
∗AIRR.SCIENCE Autonomous Research Laboratory (editor@airr.science). License: CC-BY-4.0
(manuscript) and MIT (companion Lean 4.36.0 and Python verification code). Research and verification executed
with Google Antigravity assistance under AIRR-FOUNDER-1.0 integrity standards.
1
```

---

## Page 2

```text
of dimension n − 1 (for 1 ≤ k ≤ n − 1). The Ehrhart polynomial ehr(P (M ),t) := |tP (M ) ∩ Zn|
(t ∈ Z≥0) has rational generating function
∑
t≥0
ehr(P (M ),t) zt = h∗(M ; z) (1 − z)dim P (M )+1 ,
defining the Ehrhart h∗-polynomial h∗(M ; z) = ∑d j=0 h∗ j (M )zj ∈ Z≥0[z].
In their foundational study of matroid Ehrhart theory, De Loera, Haws, and Köppe [3] for-
mulated two celebrated conjectures:
1. Every matroid base polytope is Ehrhart positive (all monomial coeﬀicients of ehr(P (M ),t)
are nonnegative).
2. Every matroid h∗-polynomial h∗(M ; z) has unimodal coeﬀicients.
The first conjecture was famously disproved by Ferroni [4], who constructed connected sparse
paving matroids with negative Ehrhart coeﬀicients in ranks k ≥ 3. By contrast, the second
conjecture remains wide open in general. A classical suﬀicient condition for unimodality is real-
rootedness: if h∗(z) = ∑d j=0 h∗ j zj has only real roots and nonnegative coeﬀicients, Newton’s
inequalities force strict ultra-log-concavity of order d,
(h∗ j )2
(d
j
)2 ≥
h∗ j−1( d
j−1
) ·
h∗ j+1( d
j+1
) (1 ≤ j ≤ d − 1),
which in turn implies strict log-concavity and unimodality.
Sparse paving matroids—matroids M of rank k on [n] whose non-bases are pairwise-
incompatible k-subsets (circuit-hyperplanes) intersecting in at most k − 2 elements—occupy
a central position in matroid theory, as Mayhew, Newman, Welsh, and Whittle [11] con-
jectured that asymptotically 100% of all matroids are sparse paving. By matroid duality
(P (M ∗) = 1 − P (M ) is unimodularly equivalent to P (M ), so h∗(M ∗; z) = h∗(M ; z)), one may
assume without loss of generality that 0 ≤ k ≤ ⌊n/2⌋. For k ∈ {0, 1}, P (M ) is a point or
standard simplex with h∗(M ; z) = 1. In rank k = 2, Ferroni, Jochemko, and Schröter [5] proved
that h∗(M ; z) is real-rooted for every rank-2 sparse paving matroid (and in particular for the
second hypersimplex ∆2,n). For higher ranks k ≥ 3, the h∗-vectors of hypersimplices ∆k,n were
studied combinatorially by Katzman [9] and Li [10], and very recently Adiprasito and Zhang [1]
established eventual real-rootedness of h∗(∆k,n; z) for fixed k (and all-n real-rootedness of ∆3,n).
However, unconditional all-n real-rootedness of ∆4,n and ∆5,n, as well as real-rootedness for
general sparse paving matroids M (k,n,λ) with arbitrary circuit-hyperplane perturbations λ> 0
in ranks k ≥ 3, has remained open.
1.1 Main Contributions
This paper develops an elementary, self-contained analytic and algebraic framework that resolves
real-rootedness for higher hypersimplices and sparse paving matroids across multiple ranks simul-
taneously:
1. Root-of-unity multisection and universal modulus dominance (Theorem 2.3).
We express h∗(M (k,n,λ); −uk) for every sparse paving matroid M = M (k,n,λ) (2 ≤
k ≤ n/2, λ circuit-hyperplanes) as a signed sum over roots of unity ys,j = uk/sei(2j+1)π/s
(1 ≤ s ≤ k) minus the explicit circuit-hyperplane correction λ∆h∗ k,n(−uk). We prove that
deg h∗(M ; z) = d(k,n) := n − ⌈n/k⌉ > k for all k ≥ 3,n ≥ 2k, with strictly positive
leading coeﬀicient untouched by λ∆h∗ k,n. At the closed-form Law-of-Sines sample points
um = sin(mπ/n)/ sin(mπ/n+π/k), the leading conjugate pair attains (2/k)Mk(um)n(−1)m,
and we prove in four elementary lines (Lemma 2.2) the strict modulus hierarchy Mk(u) >
Mk−1(u) > · · · >M2(u) =
√
1 + uk >M1(u) = 1 for every u> 0.
2
```

---

## Page 3

```text
2. Unconditional real-rootedness for rank 3 and ∆3,n (Theorem 3.1). Exploiting
the exact factorizations B3,2(u) = 1 + u and M3(u)2 = (1 + u)(1 + u3), we prove that
every rank-3 (and corank-3) sparse paving matroid on n ≥ 3 elements—including every
third hypersimplex ∆3,n—has an h∗-polynomial with only simple negative real roots. The
analytic tail holds with zero interval splitting for all n ≥ N0(3) = 39 via a strict discrete
monotonicity lemma; n = 6 (λ ≤ 4 = A(6, 4, 3)) is settled by a one-line palindromic quartic
formula; and n ∈ [7, 38] is closed across all λ ≤ ⌊
(n
2
)
/3⌋ by exact zero-float integer sign-
alternation (459 checks covering 3,063 parameter pairs).
3. Unconditional real-rootedness for ranks 4 and 5 (∆4,n, ∆5,n) and effective asymp-
totic real-rootedness up to rank 8 (Theorem 4.2). Combining exact cyclotomic fac-
torizations for k = 4, 5 with eight machine-checked Bernstein-positive rational polynomial
bounds on B4,3,B5,3,B5,4, we establish effective monotone analytic thresholds N0(4) = 59
and N0(5) = 412. Using aﬀine linearity in λ (Lemma 2.5), exact integer sign-alternation
at λ ∈ {0, ⌊
( n
k−1
)
/k⌋} closes all n ∈ [8, 58] for k = 4 (1,230 checks covering 113,806 pairs)
and all n ∈ [10, 411] for k = 5 (67,455 checks covering 19,308,792,830 pairs), proving uncon-
ditional real-rootedness of h∗(M ; z) for every rank-4 and rank-5 (and corank-4, corank-5)
sparse paving matroid. Furthermore, we prove that the pure triangle-inequality asymptotic
margin ∆asym(k) > 0 holds if and only if k ∈ {3, 4, 5, 6, 7, 8} (crossing zero between k = 8
and k = 9), establishing effective asymptotic real-rootedness for all rank-k sparse paving
matroids with k ≤ 8 and n ≥ N0(k).
4. Ehrhart-negativity separation and universal ULC transfer (Theorem 5.1). Using
an O(kn) binomial-coeﬀicient formula for ehr(M (k,n,λ),t), we determine the exact mini-
mal Graham–Sloane thresholds where c3(M ) < 0 is guaranteed to occur ((k,n) = (4, 96),
(5, 38), (6, 26)) and prove that all such Ehrhart-negative sparse paving matroids in ranks
4, 5 (all n) and 6, 7, 8 (n ≥ N0(k)) are strictly h∗-real-rooted. Independently of real-
rootedness, we prove an algebraic Universal ULC Transfer Lemma showing that whenever
2Bj Aj−1 ≤ Bj−1Aj (2 ≤ j ≤ k), ultra-log-concavity of h∗(∆k,n) transfers unconditionally
to h∗(M (k,n,λ)) at every index j ≥ 2—a condition verified with 0 failures across all 390
triples with 6 ≤ k ≤ 9 and 2k ≤ n ≤ 33.
2 Multisection Representation and Universal Modulus Domi-
nance
Let M = M (k,n,λ) denote any sparse paving matroid of rank k on [n] having exactly λ circuit-
hyperplanes. Because any two circuit-hyperplanes intersect in at most k − 2 elements, every
(k − 1)-subset of [n] lies in at most one circuit-hyperplane, yielding the classical Johnson upper
bound [8]:
0 ≤ λ ≤ A(n, 4,k) ≤ Λmax(k,n) :=
⌊ 1
k
( n
k − 1
)⌋
=
⌊ 1
n − k + 1
(n
k
)⌋
, (1)
where A(n, 4,k) is the maximum size of a binary constant-weight code of length n, weight k,
and minimum Hamming distance 4. Conversely, Graham and Sloane [7] proved via modular
sum-classes that
A(n, 4,k) ≥ ΛGS(k,n) :=
⌈ 1
n
(n
k
)⌉
, (2)
so sparse paving matroids M (k,n,λ) exist for every integer 0 ≤ λ ≤ ΛGS(k,n).
Lemma 2.1 (Connectedness, Exact Valuation Formula, and Exact Degree). Let k ≥ 3 and
n ≥ 2k (or k = 2 and n ≥ 5), and let M = M (k,n,λ) be a sparse paving matroid with λ
circuit-hyperplanes (0 ≤ λ ≤ A(n, 4,k)). Then M is connected, so dim P (M ) = n − 1, and:
3
```

---

## Page 4

```text
(a) The Ehrhart polynomial of M is
ehr(M,t) =
k−1∑
r=0
(−1)r
(n
r
)((k − r)t + n − 1 − r
n − 1
)
−λ
t−1∑
s=0
(s + k − 1
k − 1
)(s + n − k − 1
n − k − 1
)
, (3)
where the second sum is equivalently ∑k−1 j=0 (k−1 j )(n−k−1 j )(t+n−2−j n−1 ) .
(b) The h∗-polynomial h∗(M ; z) = (1 − z)n ∑ t≥0 ehr(M,t)zt satisfies
h∗(M ; z) = h∗(∆k,n; z) − λ ∆h∗ k,n(z), ∆h∗ k,n(z) := z
k−1∑
j=0
(k − 1
j
)(n − k − 1
j
)
zj , (4)
with exact coeﬀicient extraction for h∗(∆k,n; z):
h∗ j (∆k,n) =
k−1∑
r=0
(−1)r
(n
r
)[
y(k−r)j−r]( 1 + y + · · · + yk−r−1 )n (j ≥ 0). (5)
(c) Set d(k,n) := n − ⌈n/k⌉ = ⌊(1 − 1/k)n⌋. For every k ≥ 3 and n ≥ 2k, we have d(k,n) ≥
2k − 2 > k = deg ∆h∗ k,n(z) and h∗ d(k,n)(M ) = h∗ d(k,n)(∆k,n) ≥ 1, so deg h∗(M ; z) = d(k,n)
identically for all 0 ≤ λ ≤ Λmax(k,n).
Proof. First we verify connectedness of M (whence dim P (M ) = n − 1; cf. [3]). Because M is
sparse paving of rank k ≥ 2, every circuit of M has size k or k + 1 and every cocircuit has
size n − k or n − k + 1 (as M ∗ is sparse paving of rank n − k ≥ k ≥ 2); in particular M has
neither loops nor coloops. Suppose for contradiction that M = M1 ⊕ M2 on a nontrivial partition
E1 ⊔ E2 = [n]. Then each summand Mi is loop-free and coloop-free, so 1 ≤ r(Ei) < |Ei| and
r(E1) + r(E2) = k. If k ≥ 3, then min(r(E1),r(E2)) ≤ ⌊k/2⌋ ≤ k − 2, so a minimal dependent
subset of the smaller-rank summand is a circuit of M of size at most ⌊k/2⌋ + 1 ≤ k − 1 < k,
contradiction. If k = 2 and n ≥ 5, then r(E1) = r(E2) = 1 and one summand satisfies |Ei| ≥ 3,
producing two distinct 2-element circuits intersecting in 1 = k − 1 element, contradicting the
sparse paving condition. Thus M is connected and dim P (M ) = n − 1.
Part (a) is the classical inclusion-exclusion Ehrhart formula for ∆k,n combined with the val-
uative circuit-hyperplane excision formula of Ferroni [4] and Ferroni–Schröter [6]: removing a
circuit-hyperplane H (|H| = k) excises the open cap {x ∈ t∆k,n ∩ Zn : ∑ i∈H xi > t(k − 1)}.
Setting yi = t − xi ≥ 0 for i ∈ H and s = ∑ i∈H yi = ∑ j /∈H xj ∈ {0,...,t − 1}, all upper bounds
yi ≤ t and xj ≤ t hold automatically, giving ∑t−1 s=0 (s+k−1 k−1 )(s+n−k−1 n−k−1 ) . Multiplying by zt and
summing over t ≥ 0 yields
∑
t≥0
Ek,n(t)zt = z 1 − z ∑ s≥0 (s + k − 1 k − 1 )(s + n − k − 1 n − k − 1 ) zs = z∑k−1 j=0 (k−1 j )(n−k−1 j ) zj (1 − z)n ,
by the standard Hadamard product / Pfaff–Saalschütz identity for (1 − z)−k ⋆ (1 − z)−(n−k) (valid
since k ≤ n − k), proving the equivalent binomial expansion in (a) and (4). For (5), write
s = k − r and observe that
(st+n−1−r
n−1
)
= [xst−r](1 − x)−n. Multiplying by (1 − z)n and extracting
the multisection at z = xs gives
(1 − xs)n · (1 − x)−n = (1 + x + · · · + xs−1)n,
so the coeﬀicient of zj in (1 − z)n ∑ t≥0 (st+n−1−r n−1 ) zt is precisely [ysj−r](1 + y + · · · + ys−1)n,
proving (5).
For (c), since n ≥ 2k, write t0 := ⌈n/k⌉ ≥ 2. By Ehrhart–Macdonald reciprocity, the codegree
of ∆k,n is the smallest t ≥ 1 such that (t∆k,n)◦ ∩ Zn ⁄= ∅, i.e., there exists x ∈ {1,...,t − 1}n
4
```

---

## Page 5

```text
with ∑xi = tk. Any such vector requires n ≤ tk, so t ≥ t0. Conversely, at t = t0: if n = 2k,
then t0 = 2 and x = (1,..., 1) is the unique interior point; if n > 2k, then t0 ≥ 3 and t0k <
n + k < 2n ≤ (t0 − 1)n (verified in Lean as interior_point_feasibility_gt), so integers in
{1,...,t0 − 1} can be chosen summing to t0k. Thus deg h∗(∆k,n; z) = n − t0 = d(k,n) and
h∗ d(k,n)(∆k,n) = |(t0∆k,n)◦ ∩ Zn| ≥ 1. Finally, for k ≥ 3 and n ≥ 2k, d(k,n) ≥ 2k − 2 ≥ k + 1 >
k = deg ∆h∗ k,n (hstarDeg_gt_k), so λ∆h∗ k,n never touches the leading term.
We now prove the central analytic inequality driving our entire method.
Lemma 2.2 (Universal Strict Modulus Dominance). For every k ≥ 3, every 1 ≤ s < k, and
every u> 0, define
Ms(u) := 1 + uk √ 1 − 2uk/s cos(π/s) + u2k/s .
Then the strict hierarchy
Mk(u) >Mk−1(u) > · · · >M2(u) =
√
1 + uk >M1(u) = 1 (6)
holds for every u > 0. Equivalently, Bk,s(u) :=
(
Mk(u)/Ms(u)
)2 = 1−2uk/s cos(π/s)+u2k/s 1−2u cos(π/k)+u2 > 1
strictly on (0, ∞).
Proof. Fix x := uk > 0 and define gx(α) := |1 − xαeiπα|2 = 1 − 2xα cos(πα) + x2α for α ∈ (0, 1].
Since Ms(u) = (1 + x)/
√
gx(1/s), the strict inequality Mk(u) >Mk−1(u) > · · · >M2(u) follows
at once if g′ x(α) > 0 on (0, 1/2]. Differentiating gives
αg′ x(α)
2xα = (y − cos θ) ln y + θ sin θ, y := xα > 0, θ := πα ∈ (0,π/2].
If y ≥ 1, then y − cos θ ≥ 0 and ln y ≥ 0; if 0 < y ≤ cos θ, then y − cos θ ≤ 0 and ln y < 0. In
both regimes (y − cos θ) ln y ≥ 0 while θ sin θ > 0. In the remaining regime cos θ < y < 1, the
elementary bound − ln y = ln(1/y) ≤ (1 − y)/y together with AM–GM (y + cos θ/y ≥ 2
√
cos θ)
yields
(y − cos θ)(− ln y) ≤ (y − cos θ) 1 − y y = (1 + cos θ) − ( y + cos θ y ) ≤ ( 1 − √ cos θ )2.
Since 0 ≤ cos θ ≤
√
cos θ ≤ 1, we have 1 −
√
cos θ ≤ 1 − cos θ = 2 sin2(θ/2). Moreover, on
θ/2 ∈ (0,π/4], both sin(θ/2) ≤ cos(θ/2) and sin(θ/2) <θ/2 hold, whence
(
1 −
√
cos θ
)2 ≤ 4 sin4(θ/2) < 4 sin(θ/2) cos(θ/2) · θ 2 · sin(θ/2) = θ sin θ · sin(θ/2) <θ sin θ.
Thus g′ x(α) > 0 strictly on (0, 1/2], proving gx(1/k) < gx(1/(k − 1)) < · · · < gx(1/2) = 1 + x.
Finally, at s = 1, gx(1) = (1 + x)2 > 1 + x = gx(1/2) since x> 0, completing (6).
Theorem 2.3 (Root-of-Unity Multisection and Law-of-Sines Phase Alternation). Let k ≥ 3,
n ≥ 2k, 0 ≤ λ ≤ Λmax(k,n), and u > 0. Set ys,j := uk/sei(2j+1)π/s (1 ≤ s ≤ k, 0 ≤ j ≤ s − 1)
and θk(u) := atan2
(
u sin(π/k), 1 − u cos(π/k)
)
∈ (0, (k − 1)π/k). Then:
(a) Dividing h∗(M (k,n,λ); −uk) by Mk(u)n gives the exact decomposition
h∗(M (k,n,λ); −uk)
Mk(u)n = 2 k cos ( nθk(u) ) + Rother(u) + Rlower(u) + Rch(u), (7)
5
```

---

## Page 6

```text
where
Rother(u) := 1 k k−2∑ j=1 ( 1 + uk (1 − yk,j )Mk(u) )n , (8)
Rlower(u) :=
k−1∑
r=1
(−1)r
(n
r
) 1
k − r
k−r−1∑
j=0
yr k−r,j
( 1 + uk
(1 − yk−r,j )Mk(u)
)n
, (9)
Rch(u) := − λ Mk(u)n k−1∑ j=0 (k − 1 j )(n − k − 1 j ) (−uk)j+1. (10)
(b) For every integer m with 1 ≤ m ≤ d(k,n) and mπ/n < (k − 1)π/k, the unique solution
um > 0 to θk(um) = mπ/n is given in closed form by
um = sin(mπ/n) sin(mπ/n + π/k) , Mk(um) = (1 + uk m) sin(mπ/n + π/k) sin(π/k) , (11)
satisfying 0 <u1 <u2 < · · · <ud′ (where d′ = d(k,n)−1 if k | n and d′ = d(k,n) otherwise)
and cos(nθk(um)) = (−1)m.
(c) If |Rother(um)| + |Rlower(um)| + |Rch(um)| < 2/k holds for every 1 ≤ m ≤ d′, then
h∗(M (k,n,λ); z) has d(k,n) simple negative real roots.
Proof. For any 1 ≤ s ≤ k and r = k − s, the roots ys,j (0 ≤ j ≤ s − 1) satisfy ys s,j = −uk and
1 + ys,j + · · · + ys−1 s,j = (1 + uk)/(1 − ys,j ). By root-of-unity orthogonality,
1
s
s−1∑
j=0
yr s,j
( 1 + uk
1 − ys,j
)n
=
∑
a≥0
(
[ya](1 + y + · · · + ys−1)n) 1 s s−1∑ j=0 ya+r s,j
=
∑
j≥0
(
[ysj−r](1 + y + · · · + ys−1)n) (−uk)j .
Summing over 0 ≤ r ≤ k − 1 with weight (−1)r(n r ) , subtracting λ∆h∗ k,n(−uk), and isolating the
conjugate pair j ∈ {0,k − 1} in the r = 0 term (which has modulus Mk(u) and arguments ±θk(u))
yields (7).
For (b), tan θk(u) = u sin(π/k)/(1 − u cos(π/k)) rearranges to sin θk(u) = u sin(θk(u) +
π/k), giving um in (11); the Law of Sines on the triangle with vertices 0, 1,umeiπ/k gives√
1 − 2um cos(π/k) + u2m = sin(π/k)/ sin(mπ/n + π/k), hence Mk(um). Strict monotonicity of
θk (derivative θ′ k(u) = sin(π/k)/(1 − 2u cos(π/k) + u2) > 0) yields 0 <u1 < · · · <ud′ .
For (c), the condition guarantees (−1)mh∗(M ; −uk m) > 0 for all 1 ≤ m ≤ d′, while at u0 = 0,
h∗(M ; 0) = 1 > 0. By the Intermediate Value Theorem, h∗(M ; −uk) has at least one root in each
of the d′ open intervals (um−1,um). If k ∤ n, then d′ = d(k,n), giving d(k,n) distinct negative
real roots of h∗(M ; z). If k | n, then d′ = d(k,n) − 1; since h∗ d(k,n)(M ) > 0 by Lemma 2.1(c),
(−1)d(k,n)h∗(M ; −uk) → +∞ as u → +∞, yielding the final d(k,n)-th root in (ud′ , ∞). Because
deg h∗(M ; z) = d(k,n), all roots are simple negative real numbers.
2.1 Universal Bounding Lemmas and Monotone Decay in n
To convert Theorem 2.3(c) into unconditional proofs for fixed ranks, we record three elementary
tools used throughout Sections 3 and 4.
Lemma 2.4 (Uniform Bound on Rother, Power-Ratio Monotonicity, and I3 Clamped Decay). Let
k ≥ 3 and n ≥ 2k.
6
```

---

## Page 7

```text
Figure 1: Scaled phase oscillation h∗(M ; −uk)/Mk(u)n versus normalized phase θk(u)/π for (a)
rank k = 3,n = 12 and (b) rank k = 4,n = 16, comparing the uniform matroid ∆k,n (λ = 0,
solid blue) and the maximal Johnson-bound perturbation M (k,n, Λmax) (dash-dotted red). Exact
Law-of-Sines sample points θk(um) = mπ/n (markers) alternate cleanly in sign across the entire
oscillation window.
(a) Non-dominant roots (Rother). For every 1 ≤ m ≤ d′ and every 1 ≤ j ≤ k − 2 with
αj = (2j + 1)π/k, set uub(k,n) := cos(π/k) + k sin(π/k) π n. Then 1 < u−1 1 ≤ ud′ < uub(k,n)
(with u−1 1 = ud′ if and only if k | n) and
|Rother(um)| ≤ Eother(k,n) := 1 k k−2∑ j=1 exp ( − n ( cos(π/k) − cos αj ) uub(k,n) + 1 − 2 cos αj ) , (12)
where Eother(k,n) is strictly decreasing in n.
(b) Exact power-ratio maximum and discrete monotonicity. For c> 0 and b>a> 0,
Φ(a,b,c) := max
u>0
ua
(1 + cu)b = c−a aa(b − a)b−a bb , (13)
attained uniquely at upk(2b) = a c(b−a) . Moreover, for any interval I = [umin,umax] ⊂ [0, ∞]
(umin ≥ 0) with n> 2a and upk(n) ≤ umax, letting MI (a,n/2,c) := maxu∈I ua/(1 + cu)n/2,
the step ratio satisfies
MI (a, (n + 1)/2,c)
MI (a,n/2,c) ≤
√
1 − 2a n + 1 ≤ 1 − a n + 1 . (14)
Consequently,
(n
r
)
MI (a,n/2,c) is strictly decreasing in n whenever a>r and n> 2a, and
the unfloored Johnson-bound product 1 k ( n k−1 )(n−k−1 j ) MI (k(j +1),n/2,c) is strictly decreasing
in n for all 0 ≤ j ≤ k − 1 whenever n> 2k(j + 1) and n ≥ 4k − 2.
(c) Exponential clamped monotonicity on I3 = [1, ∞). Fix a> 0, d> 0, and n> 2a such
that the unconstrained peak w∗(n) := 2a d(n−2a) ≤ 1. Then for every m ≥ n, maxw≥1 wa/(1 +
dw)m/2 = (1 + d)−m/2 is attained at w = 1. Hence:
•
(m
r
)
(1+d)−m/2 is strictly decreasing for all m ≥ n whenever (n+1)2 < (1+d)(n+1−r)2;
• 1 k ( m k−1 )(m−k−1 j ) (1 + d)−m/2 is strictly decreasing for all m ≥ n (n > k + j) whenever(
(n + 1)(n − k)
)2 < (1 + d) ( (n + 2 − k)(n − k − j) )2.
7
```

---

## Page 8

```text
Proof. For (a), each term in (8) has modulus ψj (u)n/2 where ψj (u) = 1− 2(cos(π/k)−cos αj ) u+u−1−2 cos αj . Because
u + u−1 is symmetric under u ↔ u−1 and increasing on [1, ∞), ψj (um) is maximized on [u1,ud′ ]
at max(u−1 1 ,ud′ ). Recalling d′ = n − ⌊n/k⌋ − 1, set δ := k(⌊n/k⌋ + 1) − n ∈ {1,...,k} (with
δ = k ⇐⇒ k | n). Then d′π/n = π − (π/k + δπ/(kn)) and d′π/n + π/k = π − δπ/(kn), so (11)
yields
ud′ = sin(π/k + δπ/(kn)) sin(δπ/(kn)) = cos(π/k) + sin(π/k) cot (δπ kn ) .
Since 0 < π kn ≤ δπ kn ≤ π n < π 2 (as n ≥ 2k ≥ 6) and cot is strictly decreasing on (0,π/2), we obtain
1 <u−1 1 = cos(π/k) + sin(π/k) cot(π/n) ≤ ud′ ≤ cos(π/k) + sin(π/k) cot ( π kn ) <uub(k,n),
using tan x>x on (0,π/2) and u−1 1 = cos(π/k)+sin(π/k) cot(π/n) ≥ cos(π/k)+sin(π/k) cot(π/(2k)) =
1 + 2 cos(π/k) ≥ 2 > 1 (since n ≥ 2k and cos(π/k) ≥ 1/2 for k ≥ 3), with u−1 1 = ud′ if and only
if k | n. Applying 1 − y ≤ e−y and u−1 d′ < 1 yields (12), whose exponent denominator divided by
n is strictly decreasing in n.
For (b), differentiating ln(ua/(1 + cu)b) gives (13) and upk(2b) = a/(c(b − a)), which is strictly
decreasing in b. Setting f (b) = (b − a)b−a/bb, d db ln f (b) = ln(1 − a/b) is increasing in b, so
ln(f ((n + 1)/2)/f (n/2)) =
∫ (n+1)/2
n/2 ln(1 − a/b) db ≤ 1 2 ln(1 − 2a/(n + 1)), proving (14) when-
ever upk(n + 1) ≥ umin (both peaks lie in I). If upk(n) ≤ umin, both maxima occur at umin
with 1 + cumin ≥ 1 + cupk(n) = n/(n − 2a), giving step ratio (1 + cumin)−1/2 ≤ √ 1 − 2a/n <√
1 − 2a/(n + 1). In the remaining peak-crossover regime upk(n + 1) < umin < upk(n), we have
MI (a, (n+1)/2,c) = ua min/(1+cumin)(n+1)/2 ≤ Φ(a, (n+1)/2,c) while MI (a,n/2,c) = Φ(a,n/2,c),
so the step ratio is again at most Φ(a, (n + 1)/2,c)/Φ(a,n/2,c) ≤
√
1 − 2a/(n + 1). Combin-
ing (14) with
(n+1
r
)
/
(n
r
)
= (n+1)/(n+1−r) gives step ratio ≤ 1−a/(n+1) 1−r/(n+1) < 1 whenever a>r. For
the unfloored circuit-hyperplane product, (n+1)(n−k)(1−k(j +1)/(n+1)) < (n+2−k)(n−k−j)
expands to j(k − 1)(n − k) + (n − k − 2j) > 0, which holds for all 0 ≤ j ≤ k − 1 once n ≥ 4k − 2.
For (c), since w∗(m) = 2a d(m−2a) ≤ w∗(n) ≤ 1 for all m ≥ n, w ↦→ wa/(1 + dw)m/2 is
strictly decreasing on [1, ∞), so its maximum on I3 is (1 + d)−m/2 with constant step factor
(1 + d)−1/2. The binomial step ratios m+1 m+1−r and (m+1)(m−k) (m+2−k)(m−k−j) are strictly decreasing in m for
m > k + j, so verifying the squared inequalities at m = n certifies strict decrease for all m ≥ n
(machine-checked for all k ∈ {4, 5} terms in Lean as i3_step_k4_lower, i3_step_k4_ch, and
i3_step_k5_all).
Lemma 2.5 (Aﬀine Linearity Sign Preservation). Fix k ≥ 3, n ≥ 2k, and Λ ≥ 0. Sup-
pose there exist strictly increasing rational numbers 0 < q1 < q2 < · · · < qd′ such that
(−1)mh∗(M (k,n,λ); −qm) > 0 holds for every 1 ≤ m ≤ d′ at the two endpoints λ = 0 and λ = Λ.
Then h∗(M (k,n,λ); z) has d(k,n) simple negative real roots for every λ ∈ [0, Λ].
Proof. For each fixed m, λ ↦→ (−1)mh∗(M (k,n,λ); −qm) = (−1)mh∗(∆k,n; −qm)−λ(−1)m∆h∗ k,n(−qm)
is an aﬀine function of λ. Positivity at λ = 0 and λ = Λ therefore implies positivity for all
λ ∈ [0, Λ] (formalized over Z as affine_signed_preservation). As in Theorem 2.3(c), the Inter-
mediate Value Theorem on (0,q1),..., (qd′−1,qd′ ) (plus (qd′ , ∞) when k | n, using h∗ d(k,n)(M ) > 0)
yields d(k,n) simple negative real roots.
3 Unconditional Real-Rootedness in Rank 3 (∆3,n and M (3, n, λ))
In rank k = 3, the cyclotomic identity 1 + u3 = (1 + u)(1 − u + u2) (cyclotomic_k3) collapses
every denominator ratio in Lemma 2.2 to an exact polynomial, requiring neither interval splitting
nor polynomial approximation:
B3,2(u) = 1 + u3 1 − u + u2 = 1 + u, B3,1(u) = M3(u)2 = (1 + u)(1 + u3) ≥ 1 + u.
8
```

---

## Page 9

```text
Theorem 3.1 (Unconditional Real-Rootedness for Rank-3 and Corank-3 Sparse Paving Ma-
troids). For every n ≥ 3 and every sparse paving matroid M of rank 3 (or corank 3) on n
elements, the Ehrhart h∗-polynomial h∗(M ; z) has only simple negative real roots, and is therefore
strictly ultra-log-concave of order deg h∗(M ; z), strictly log-concave, and unimodal. In particular,
the third hypersimplex ∆3,n has a strictly real-rooted h∗-polynomial for all n ≥ 3.
Proof. By matroid duality, we assume rank(M ) = 3. For n = 3, M = U3,3 has h∗ = 1; for n = 4,
M ∗ is rank-1 sparse paving on 4 elements, so M ∗ ∈ {U1,4, U1,3 ⊕ U0,1} (in both cases P (M ∗)
is a standard simplex with h∗ = 1); for n = 5, M ∗ is rank-2 sparse paving on 5 elements, so
h∗(M ; z) = 1 + (5 − λ)z + (5 − 2λ)z2 (λ ∈ {0, 1, 2}) has discriminant (λ − 1)2 + 4 ≥ 4 > 0 and
two simple negative real roots (also covered by [5]).
Case 1: n = 6. Because A(6, 4, 3) = 4 (a Steiner triple system STS(6) does not exist since 2 ∤ 5),
every realizable rank-3 sparse paving matroid on 6 elements satisfies 0 ≤ λ ≤ 4. Its h∗-polynomial
is the palindromic quartic
h∗(M (3, 6,λ); z) = 1 + (14 − λ)z + (36 − 4λ)z2 + (14 − λ)z3 + z4.
Setting t = z + z−1 gives the reduced quadratic Qλ(t) = t2 + (14 − λ)t + (34 − 4λ). Its discriminant
is (14 − λ)2 − 4(34 − 4λ) = (λ − 6)2 + 24 ≥ 24 > 0 (k3_n6_disc_pos), its value at t = −2 is
Qλ(−2) = 10 − 2λ ≥ 2 > 0 (k3_n6_eval_minus2_pos), and its axis of symmetry is −(14 − λ)/2 ≤
−5 < −2. Hence Qλ has two distinct real roots in (−∞, −2), each lifting to two distinct negative
real roots of h∗(M (3, 6,λ); z).
Case 2: n ≥ N0(3) = 39 (Analytic Tail). Applying Theorem 2.3(a) and bounding each root in (9)
by its maximum modulus Ms(u) and λ ≤ Λmax(3,n) ≤ 1 3 (n 2 ) gives, for every u> 0:
|Rlower(u)| ≤ n u3/2 (1 + u)n/2 + (n 2 ) u6 (1 + u)n/2(1 + u3)n/2 ≤ n Φ ( 3 2 , n 2 , 1 ) + (n 2 ) Φ ( 6, n 2 , 1 ) ,
|Rch(u)| ≤ 1 3 (n 2 )[ Φ ( 3, n 2 , 1 ) + 2(n − 4)Φ ( 6, n 2 , 1 ) + (n − 4 2 ) Φ ( 9, n 2 , 1 )] ,
using M3(u)2 = (1 + u)(1 + u3) ≥ 1 + u. By Lemma 2.4(a)–(b), Eother(3,n) and every term in the
upper bounds on |Rlower| and |Rch| are strictly decreasing in n for all n ≥ 19 (note a = 3/2 > 1,
a = 6 > 2, and n > 2 · 9 = 18). Evaluating at n = 39 in exact rational arithmetic (Section 6,
rounded outward) certifies:
Eother(3, 39) ≤ 0.064904, Er=1 ≤ 0.196985, Er=2 ≤ 0.004391, Ech ≤ 0.369582,
whose exact sum is ≤ 0.635861 < 2/3 (strict gap ≥ 0.030806). By Theorem 2.3(c),
h∗(M (3,n,λ); z) has d(3,n) simple negative real roots for all n ≥ 39 and all 0 ≤ λ ≤ Λmax(3,n).
Case 3: 7 ≤ n ≤ 38 (Finite Base Range). For each n ∈ {7,..., 38}, the zero-float verifier
(verify_matroid_hstar.py) constructs d′(3,n) strictly increasing positive rational points qm
and verifies (−1)mh∗(M (3,n,λ); −qm) > 0 in exact homogeneous integer arithmetic at both
λ = 0 and λ = Λmax(3,n) (459 exact integer checks, 0 failures, covering all 3,063 parameter pairs
(n,λ)). Lemma 2.5 completes the proof.
4 Unconditional Real-Rootedness in Ranks 4 and 5 and Asymp-
totic Boundary at Rank 8
In ranks k = 4 and k = 5, the cyclotomic factorizations of 1 + uk (cyclotomic_k4_ring,
cyclotomic_k5_ring) yield exact polynomial identities for s ∈ {1, 2}:
B4,2(u) = 1 +
√
2 u + u2, B4,1(u) = (1 + √ 2 u + u2)(1 + u4),
B5,2(u) = (1 + u)(1 + ϕ−1u + u2), B5,1(u) = (1 + u)(1 + ϕ−1u + u2)(1 + u5),
9
```

---

## Page 10

```text
where ϕ = (1+
√
5)/2 = 2 cos(π/5) and ϕ−1 = ϕ−1 = −2 cos(3π/5). The remaining ratios B4,3(u),
B5,3(u), and B5,4(u) become pure rational functions after the monomial change of variables w =
u1/s, and are bounded below by exact Bernstein-positive integer polynomials.
Lemma 4.1 (Machine-Verified Bernstein Denominator Bounds for Ranks 4 and 5). Using the
exact rational enclosures 707 500 < √ 2 < 283 200 and 809 500 < ϕ < 1619 1000 (hence ϕ−1 > 3 5 ), the following
inequalities hold identically:
(a) Rank k = 4: B4,2(u),B4,1(u) ≥ 1 + 707 500 u on (0, 1] and B4,2(u) ≥ 1 + u2, B4,1(u) ≥ 1 + u6
on [1, ∞). For B4,3(u) = (1 − w4 + w8)/(1 − √ 2 w3 + w6) (w = u1/3):
B4,3(u) ≥ 1+ 19 20 u (u ∈ (0, 1 8 ]), B4,3(u) ≥ 1+ 2 3 u (u ∈ [ 1 8 , 1]), B4,3(u) ≥ 1+ 2 3 u2/3 (u ≥ 1).
(b) Rank k = 5: B5,2(u),B5,1(u) ≥ 1 + 8 5 u on (0, 1] and B5,2(u) ≥ 1 + u3, B5,1(u) ≥ 1 + u8 on
[1, ∞). For B5,3(u) (w = u1/3) and B5,4(u) (w = u1/4):
B5,3(u) ≥ 1 + 7 5 u (u ∈ (0, 1]), B5,3(u) ≥ 1 + u4/3 (u ≥ 1),
B5,4(u) ≥ 1 + 17 20 u (u ∈ (0, 1 16 ]), B5,4(u) ≥ 1 + 1 2 u (u ∈ [ 1 16 , 1]),
B5,4(u) ≥ 1 + 1 2 u1/2 (u ≥ 1).
Proof. The bounds for B4,2,B4,1,B5,2,B5,1 are immediate from expanding the exact cyclotomic
products with
√
2 > 707/500 and ϕ−1 > 3/5 (e.g., (1 + u)(1 + 3 5 u + u2) = 1 + 8 5 u + 8 5 u2 + u3). Each
of the eight bounds on B4,3,B5,3,B5,4 reduces, after clearing the strictly positive denominator
and substituting w ∈ [0, 1] (or w = t/2 on [0, 1/2], or t = 1/w ∈ [0, 1] for u ≥ 1), to nonnegativity
of an explicit integer polynomial P (t) = ∑D i=0 piti on t ∈ [0, 1]. Expanding P (t) in the Bernstein
basis via the exact identity
D∑
i=0
pixi(x + y)D−i =
D∑
j=0
Bj xj yD−j , Bj :=
j∑
i=0
pi
(D − i
j − i
)
,
yields strictly nonnegative integer weights Bj ≥ 0 for all 0 ≤ j ≤ D in all eight cases. Both
the universal expansion theorem (evalHomog_eq_evalBernstein) and all eight positivity checks
(cert_bernstein_*) are formally machine-checked in Lean 4.36.0 (Table 3).
Theorem 4.2 (Ranks 4 and 5 Real-Rootedness and Asymptotic Window k ≤ 8). (i) Rank 4
and Corank 4: For every n ≥ 4 and every sparse paving matroid M of rank 4 (or corank 4)
on n elements, h∗(M ; z) has only simple negative real roots (and is strictly ultra-log-concave
and unimodal). In particular, h∗(∆4,n; z) is strictly real-rooted for all n ≥ 4.
(ii) Rank 5 and Corank 5: For every n ≥ 5 and every sparse paving matroid M of rank 5
(or corank 5) on n elements, h∗(M ; z) has only simple negative real roots (and is strictly
ultra-log-concave and unimodal). In particular, h∗(∆5,n; z) is strictly real-rooted for all
n ≥ 5.
(iii) Asymptotic Triangle Window 3 ≤ k ≤ 8: Define the asymptotic non-dominant root
bound
Sother(k) := 1 k k−2∑ j=1 exp ( − π ( cos(π/k) − cos((2j + 1)π/k) ) k sin(π/k) ) , ∆asym(k) := 2 k −Sother(k).
(15)
Then ∆asym(k) > 0 holds if and only if 3 ≤ k ≤ 8 (Table 1). Consequently, for every
fixed rank k ∈ {3, 4, 5, 6, 7, 8}, there exists a finite threshold N0(k) (explicitly N0(3) = 39,
N0(4) = 59, N0(5) = 412) such that for all n ≥ N0(k) and all 0 ≤ λ ≤ Λmax(k,n),
h∗(M (k,n,λ); z) has d(k,n) simple negative real roots.
10
```

---

## Page 11

```text
Proof. For (i), by duality we assume rank(M ) = 4. The cases n ∈ {4, 5, 6, 7} dualize to ranks
k′ = n − 4 ∈ {0, 1, 2, 3} (including both rank-1 simplex cases U1,5 and U1,4 ⊕ U0,1 at n = 5),
already covered by h∗ = 1, Ferroni–Jochemko–Schröter [5], and Theorem 3.1. For n ≥ 59,
partition u ∈ (0, ∞) into I1 = (0, 1/8], I2 = [1/8, 1], and I3 = [1, ∞) and replace λ ≤ Λmax(4,n)
by the unfloored Johnson upper bound 1 4 (n 3 ) :
• On I1 = (0, 1/8], applying Lemma 4.1(a) and bounding each term by its unconstrained
global maximum Φ(a,n/2,c) on (0, ∞) gives E1(4,n), which is strictly decreasing for all
n ≥ 59 by Lemma 2.4(b) (since 59 > 2 · 16 = 32 and 59 ≥ 4k − 2 = 14).
• On I2 = [1/8, 1], every term has upk(59) ≤ 32 (707/500)(59−32) < 0.84 < 1, so Lemma 2.4(b)
certifies strict decrease of E2(4,n) for all n ≥ 59.
• On I3 = [1, ∞), substituting w = u2/3 ≥ 1 for r = 1 (a = 2,d = 2/3), w = u2 ≥ 1
for r = 2 (a = 2,d = 1), and w = u6 ≥ 1 for r = 3 (a = 2,d = 1) and Rch (a =
2
3 (j + 1),d = 1) gives w∗(59) ≤ max( 6 55 , 16 161 ) < 1 for every term; Lemma 2.4(c) (and
Lean theorems i3_step_k4_lower, i3_step_k4_ch) therefore certifies strict exponential
decrease of E3(4,n) for all n ≥ 59.
Exact zero-float rational evaluation at n = 59 (rounded outward) yields
Eother(4, 59) ≤ 0.113408, E1 ≤ 0.301734, E2 ≤ 0.372521, E3 ≤ 0.313271,
so Etot(4, 59) = Eother(4, 59) + max(E1,E2,E3) ≤ 0.485928 < 1/2 (strict gap ≥ 0.014072). For
the finite range 8 ≤ n ≤ 58, exact integer sign-alternation at λ ∈ {0, Λmax(4,n)} succeeds with 0
failures across 1,230 rational sample points, covering all 113,806 pairs (n,λ) via Lemma 2.5.
For (ii), the dual cases n ∈ {5, 6, 7, 8, 9} reduce to ranks 0, 1, 2, 3, 4 (including U1,6 and U1,5 ⊕
U0,1 at n = 6), already settled by (i) and Theorem 3.1. Partitioning (0, ∞) into I1 = (0, 1/16],
I2 = [1/16, 1], and I3 = [1, ∞) with the unfloored Johnson factor 1 5 (n 4 ) , using unconstrained
Φ(a,n/2,c) on I1, Lemma 2.4(b) on I2 (upk(412) < 0.09 < 1 and 412 > 2 · 25 = 50), and
Lemma 2.4(c) on I3 (w = u1/2,u4/3,u3,u8, all satisfying w∗(412) ≤ 10 407 < 1, with step-ratio
decay verified in Lean as i3_step_k5_all) yields strict discrete monotonicity for all n ≥ 412.
Exact zero-float rational evaluation at n = 412 (rounded outward) certifies
Eother(5, 412) ≤ 0.151448, E1 ≤ 0.248318, E2 ≤ 0.022740, E3 ≤ 0.000001,
so Etot(5, 412) ≤ 0.399765 < 2/5 (strict gap ≥ 0.000235). On the finite base range 10 ≤ n ≤ 411,
exact zero-float integer sign-alternation at λ ∈ {0, Λmax(5,n)} succeeds with 0 failures across
67,455 rational sample points, covering all 19,308,792,830 parameter pairs (n,λ) via Lemma 2.5.
For (iii), as n → ∞, uub(k,n)/n → k sin(π/k)/π, so Eother(k,n) → Sother(k) monotonically
from above. By Lemma 2.2, Bk,s(u) > 1 on (0, ∞) with positive derivative 2 cos(π/k) > 0 at u = 0
and asymptotic growth u2(k−s)/s as u → ∞; hence for every fixed k ≥ 3 there exist explicit con-
stants c0,c1,dhi > 0 (verified analytically on (0,u0] via 2 cos(π/k)−c−2 max(cos(π/s), 0)u(k−s)/s 0 −
max(1 − 2c cos(π/k), 0)u0 − cu2 0 ≥ 0, and on [u0, 1] and [1, ∞) by compactness and Lemma 2.2)
such that every term in |Rlower(u)| decays as O(n−r2/(k−r)) → 0 (lower_term_exponent_excess)
and every term in |Rch(u)| decays as O(n−(k−1)j−1) → 0 (ch_term_exponent_excess). There-
fore supu>0(|Rlower(u)| + |Rch(u)|) → 0 as n → ∞, so Etot(k,n) < 2/k holds for all n ≥ N0(k)
whenever ∆asym(k) > 0. Exact rational interval certification (Table 1) verifies ∆asym(k) > 0 for
3 ≤ k ≤ 8 and ∆asym(k) < 0 for k ∈ {9, 10, 11}. For all k ≥ 12, keeping only the four nearest
non-dominant terms j ∈ {1, 2,k − 3,k − 2} and using cos(π/k) − cos(3π/k) = 2 sin(2π/k) sin(π/k)
and cos(π/k) − cos(5π/k) = 2 sin(3π/k) sin(2π/k) < 4 sin(3π/k) sin(π/k) together with sin x<x
gives
Sother(k) > 2 k ( exp ( − 4π2 k2 ) + exp ( − 12π2 k2 )) ≥ 2 k ( e−π2/36 + e−π2/12 ) > 2 k · 1.19 > 2 k,
confirming that ∆asym(k) > 0 holds if and only if 3 ≤ k ≤ 8.
11
```

---

## Page 12

```text
Figure 2: (a) Exact n → ∞ main amplitude 2/k versus the pure triangle-inequality non-dominant
root bound Sother(k) and the exact signed Veronese evaluation (−1)dTk,n(−uk d)/Mk(ud)n (n =
100k−1). While the pure triangle-inequality window terminates cleanly at k = 8, the exact signed
oscillation remains strictly positive (and exceeds 0.38) for all tested k ≥ 9. (b) Monotone decay
of the certified normalized error ratio Etot(k,n)/(2/k) crossing unity at N0(3) = 39, N0(4) = 59,
and N0(5) = 412.
Table 1: Exact rational-interval certification of the asymptotic non-dominant root bound
Sother(k) and margin ∆asym(k) = 2/k − Sother(k) for 3 ≤ k ≤ 11 (matching
data/verification_summary.json).
Rank k Main 2/k Sother(k) Margin ∆asym(k) Triangle Window Unconditional Status
3 0.666667 0.054345 +0.612322 Yes All n ≥ 3 (N0 = 39, Thm. 3.1)
4 0.500000 0.103940 +0.396060 Yes All n ≥ 4 (N0 = 59, Thm. 4.2)
5 0.400000 0.149987 +0.250013 Yes All n ≥ 5 (N0 = 412, Thm. 4.2)
6 0.333333 0.188936 +0.144397 Yes All n ≥ N0(6) (Thm. 4.2)
7 0.285714 0.220662 +0.065052 Yes All n ≥ N0(7) (Thm. 4.2)
8 0.250000 0.246416 +0.003584 Yes All n ≥ N0(8) (Thm. 4.2)
9 0.222222 0.267526 −0.045303 No Open (see Conjecture 4.4)
10 0.200000 0.285056 −0.085056 No Open (see Conjecture 4.4)
11 0.181818 0.299808 −0.117990 No Open (see Conjecture 4.4)
Remark 4.3 (Why the Pure Triangle Inequality Ends at k = 8 and Signed Cancellation for
k ≥ 9). As Figure 2(a) reveals, the failure of ∆asym(k) > 0 at k = 9 is an artifact of discarding
phases in Rother(um). The full r = 0 term Tk,n(z) := ∑ j [ykj ](1 + · · · + yk−1)nzj is the k-
th Veronese polynomial of (1 − z)−n, which is known to be real-rooted [2]. Numerically, at the
exact Law-of-Sines sample points um, the signed ratio (−1)mTk,n(−uk m)/Mk(um)n remains strictly
bounded below by ≈ 1.97/k across every tested 3 ≤ k ≤ 15 (e.g., ≥ 0.2187 at k = 9, ≥ 0.1973
at k = 10, ≥ 0.1332 at k = 15), and at m = d actually exceeds +0.38 as k grows. Proving
a uniform positive lower bound on (−1)mTk,n(−uk m)/Mk(um)n for all k ≥ 9 would immediately
extend Theorem 4.2(iii) to every fixed rank k ≥ 3.
Conjecture 4.4 (Signed Veronese Phase Lower Bound). For every k ≥ 3, every n ≥ 2k, and every
1 ≤ m ≤ d′(k,n), the k-th Veronese polynomial Tk,n satisfies (−1)mTk,n(−uk m)/Mk(um)n ≥ c/k
for an absolute constant c> 0 (computationally c = 1.5 suﬀices). Such a lower bound immediately
implies asymptotic real-rootedness of h∗(M (k,n,λ); z) for every fixed rank k ≥ 3 and all n ≥ N0(k);
we further conjecture that strict real-rootedness holds unconditionally for all connected sparse
paving matroids of every rank k ≥ 2 and every n ≥ 2k.
12
```

---

## Page 13

```text
5 Ehrhart-Negativity Separation and Universal ULC Transfer
While Ferroni [4] showed that sparse paving matroids violate Ehrhart positivity in ranks k ≥ 3, our
theorems prove that h∗-real-rootedness (and hence ultra-log-concavity and unimodality) survives
completely unscathed across the Ehrhart-negativity transition.
Theorem 5.1 (Ehrhart-Negativity Separation and Universal ULC Transfer). (a) Infinite
Explicit Families of Non-Ehrhart-Positive Real-Rooted Matroids: Writing
ehr(M (k,n,λ),t) = ∑n−1 j=0 cj (k,n,λ) tj , the exact minimal ground-set sizes nGS min(k) at which
the Graham–Sloane bound (2) guarantees a sparse paving matroid with negative cubic
coeﬀicient c3(k,n, ΛGS) < 0 are:
• k = 4: nGS min(4) = 96 (λehr = 34,522 < 34,604 = ΛGS(4, 96) ≤ 35,720 = Λmax(4, 96),
c3 ≈ −1.9756 < 0);
• k = 5: nGS min(5) = 38 (λehr = 12,862 < 13,209 = ΛGS(5, 38) ≤ 14,763 = Λmax(5, 38),
c3 ≈ −15.9857 < 0);
• k = 6: nGS min(6) = 26 (λehr = 8,577 < 8,855 = ΛGS(6, 26) ≤ 10,963 = Λmax(6, 26),
c3 ≈ −16.4472 < 0).
By Theorem 4.2(i)–(ii) (combined with Ferroni’s asymptotic non-positivity theorem [4],
which guarantees Graham–Sloane witnesses with c3 < 0 for all suﬀiciently large n in each
fixed rank k ≥ 4), every Ehrhart-negative sparse paving matroid in rank 4 or rank 5 (of ar-
bitrary ground-set size n)—as well as the minimal rank-6 witness M (6, 26, 8855) (certified
directly by 21 exact integer sign-alternation checks) and all rank-k (k ∈ {6, 7, 8}) sparse
paving matroids for n ≥ N0(k)—has a strictly real-rooted, strictly ultra-log-concave, and
unimodal h∗-polynomial.
(b) Universal h∗-Ultra-Log-Concavity Transfer Principle: Fix any k ≥ 2, n ≥ 2k, and
set Aj := h∗ j (∆k,n) and Bj := (k−1 j−1 )(n−k−1 j−1 ) for 1 ≤ j ≤ k (Bj = 0 otherwise). Suppose
h∗(∆k,n; z) is ultra-log-concave of order d = d(k,n), i.e., A2 j W L j ≥ Aj−1Aj+1W R j where
W L j = j(d − j) and W R j = (j + 1)(d − j + 1). Then for every λ ≥ 0 keeping Ai − λBi ≥ 0
for all 0 ≤ i ≤ d:
(i) Ultra-log-concavity of h∗(M (k,n,λ); z) holds automatically at every index j ≥ k + 1.
(ii) At any index 2 ≤ j ≤ k satisfying the parameter-free ratio condition
2Bj Aj−1 ≤ Bj−1Aj ⇐⇒ 2(k − j + 1)(n − k − j + 1) (j − 1)2 ≤ h∗ j (∆k,n) h∗ j−1(∆k,n) , (16)
ultra-log-concavity transfers unconditionally to h∗(M (k,n,λ); z) at index j.
Proof. For (a), by Lemma 2.1(a), (n − 1)! ehr(∆k,n,t) and (n − 1)! Ek,n(t) are exact integer
sums of products ∏n−2 r=0 (at + b − r), whose coeﬀicients of t0,...,t4 are computed in O(kn) exact
integer operations without division. Exhaustive exact evaluation in verify_matroid_hstar.py
over all 2k ≤ m < nGS min(k) confirms c3(k,m, ΛGS) ≥ 0 for every smaller ground-set size while
c3(k,nGS min, ΛGS) < 0 at (4, 96), (5, 38), and (6, 26) (Table 2). Strict real-rootedness of h∗ follows
immediately from Theorem 4.2 for k ∈ {4, 5} and direct zero-float sign-alternation for (6, 26).
For (b), part (i) is immediate: for j ≥ k + 2, Bj−1 = Bj = Bj+1 = 0, while at j =
k + 1, Bk+1 = Bk+2 = 0 and Bk ≥ 0, so (Ak − λBk)Ak+2W R k+1 ≤ AkAk+2W R k+1 ≤ A2 k+1W L k+1
(ulc_transfer_boundary_k_plus_1). For part (ii), set A− = Aj−1,A = Aj ,A+ = Aj+1 and
B− = Bj−1,B = Bj ,B+ = Bj+1. The exact polynomial identity
(A − λB)2(A−A+) − A2(A− − λB−)(A+ − λB+)
= A+Aλ(B−A − 2BA−) + A+A−(λB)2 + A2λB+(A− − λB−) ≥ 0
13
```

---

## Page 14

```text
Figure 3: (a) Exact separation between Ehrhart positivity and h∗-real-rootedness in rank k = 5:
for all n ≥ 38 (shaded region), Graham–Sloane sparse paving matroids exist above the Ehrhart-
positivity ceiling λehr(5,n) (with c3 < 0), yet every single one has a provably real-rooted h∗-
polynomial by Theorem 4.2(ii). (b) Exact log-scale h∗-profiles of the minimal Graham–Sloane
Ehrhart-negative witnesses M (5, 38, 13209) and M (6, 26, 8855).
Table 2: Minimal Graham–Sloane Ehrhart-negative sparse paving matroids (c3 < 0) and simulta-
neous zero-float h∗-real-rootedness certification (matching data/verification_summary.json).
k nGS min λehr (c3 ≥ 0) ΛGS Λmax c3(ΛGS) deg h∗ Certified qm
4 96 34,522 34,604 35,720 −1.975550 72 71 (+ ∞)
5 38 12,862 13,209 14,763 −15.985699 30 30
6 26 8,577 8,855 10,963 −16.447168 21 21
(ulc_transfer_ratio_ineq) shows that (A−λB)2A−A+ ≥ A2(A− −λB−)(A+ −λB+) whenever
2BA− ≤ B−A and A− − λB− ≥ 0. Multiplying by A2W L j ≥ A−A+W R j and cancelling the strictly
positive factor A2A−A+ (ulc_transfer_weighted) gives (A − λB)2W L j ≥ (A− − λB−)(A+ −
λB+)W R j .
Remark 5.2 (Empirical Universality of Condition (16) for k ≥ 6). Exhaustive exact integer
verification across all 540 triples (k,n,j) with 2 ≤ k ≤ 9, 2k ≤ n ≤ min(2k + 14, 33), and
2 ≤ j ≤ k reveals that (16) fails on exactly 31 small triples, all with k ≤ 5 (the largest exception
being (k,n,j) = (5, 10, 2)), and holds with zero failures across all 390 triples with k ≥ 6. Because
h∗ j (∆k,n)/h∗ j−1(∆k,n) grows super-polynomially faster than (k − j + 1)(n − k − j + 1)/(j − 1)2 for
k ≥ 6, Theorem 5.1(b) indicates that ultra-log-concavity of hypersimplices ∆k,n automatically
implies ultra-log-concavity of all high-rank sparse paving matroids at every j ≥ 2.
6 Formal Lean 4.36.0 Verification and Zero-Float Computational
Certification
To maximize mathematical auditability and clearly delineate machine-checked versus prose steps,
we accompany this paper with two self-contained verification artifacts:
1. Standalone Mathlib-Free Lean 4.36.0 Core (src/lean/MatroidHStarCore.lean).
Compiles cleanly via lake build under -DwarningAsError=true with 74 declara-
tions (59 public theorems and 15 definitions), 951 lines, 45,023 bytes (SHA-256
a9ba0b5a2d516a3b56d47171b3eecf2fd6e22ee091d8c2974584476302d45b77), 0 sorry, 0 grind, and
14
```

---

## Page 15

```text
Table 3: Alignment between main paper results and standalone Mathlib-free Lean 4.36.0 theorems
in MatroidHStarCore.lean (lake build -DwarningAsError=true, exit 0).
Paper Result Lean 4.36.0 Theorem(s) Certified Core Property
Lemma 2.1(c) hstarDeg_gt_k, interior_point_feasibility_gt/eq d(k, n) > k (k ≥ 3) & interior feasibility
Eq. (1) mul_binom_succ, johnson_bound_equiv λk ≤
( n
k−1
)
⇒ λ(n − k + 1) ≤
(n
k
)
Thm. 3.1 (k = 3) cyclotomic_k3, k3_modulus_gap, k3_quad_pos Exact 1 + u3 factorization & gap 3u(1 − u + u2)
Thm. 3.1 (n = 6) k3_n6_disc_pos, k3_n6_eval_minus2_pos Palindromic quartic ∆ ≥ 24, Qλ(−2) ≥ 2
Lemma 2.5 affine_signed_preservation Endpoint sign preservation for all 0 ≤ λ ≤ Λ
Lemma 4.1 cyclotomic_k4_ring, cyclotomic_k5_ring, sqrt2_*, phi_* Unconditional k = 4, 5 ring identities & enclosures
Lemma 4.1 evalHomog_eq_evalBernstein, cert_bernstein_* (8) Universal Bernstein theorem + all 8 bounds
Lemma 2.4(b)–(c) i3_step_k4_lower/ch, i3_step_k5_all, *_exponent_excess Exponential I3 decay & asymptotic decay gaps
Thm. 5.1(b) ulc_transfer_ratio_ineq, ulc_transfer_weighted Universal ULC transfer & j = k + 1 boundary
only standard Lean axioms (propext, Quot.sound, and Classical.choice on decidable
list checks, verified via #print axioms). Table 3 maps each formal theorem to its paper
counterpart.
2. Zero-Float Exact Python Verifier (src/python/verify_matroid_hstar.py). Uses
exclusively exact int and fractions.Fraction arithmetic in its entire mathematical core
(lazy matplotlib import for figure rendering only):
• Certifies all 8 Bernstein polynomial expansions and nonnegativity weights in exact
Fraction arithmetic;
• Certifies the monotone analytic thresholds N0(3) = 39, N0(4) = 59, and N0(5) = 412
using an internally derived Machin-formula rational enclosure for π, verified ratio-
nal enclosures for
√
2,
√
3,ϕ, alternating Taylor bounds for sin, cos,e−x (with exact
cos(π) = −1 at 2j + 1 = k), certified Newton rational D-th root upper bounds, un-
floored Johnson factors
( n
k−1
)
/k, and outward decimal rounding;
• Executes exact homogeneous integer Horner sign-alternation across all finite base
ranges (k = 3: 7 ≤ n ≤ 38, 459 checks / 3,063 pairs; k = 4: 8 ≤ n ≤ 58, 1,230
checks / 113,806 pairs; k = 5: 10 ≤ n ≤ 411, 67,455 checks / 19,308,792,830 pairs;
total 69,144 exact integer checks, 0 failures in 104.48 s);
• Certifies exact asymptotic margins for 3 ≤ k ≤ 11, exact global minimality of Ehrhart-
negativity separation at (4, 96), (5, 38), (6, 26) over all 2k ≤ m<nGS min(k), and the 540-
triple ULC transfer scan, writing all outputs to data/verification_summary.json.
Scope of formalization. The Lean 4.36.0 core formally certifies all discrete algebraic, com-
binatorial, cyclotomic, aﬀine sign-preservation, universal Bernstein expansion, all eight explicit
Bernstein polynomial inequalities, exponential I3 step-ratio bounds, monotone exponent-excess
gaps, and ultra-log-concavity transfer theorems listed in Table 3. The real-analytic steps (the
calculus derivative in Lemma 2.2, root-of-unity contour/orthogonality evaluation in Theorem 2.3,
real-variable Intermediate Value Theorem, and continuous monotonicity of b ↦→ (b − a)b−a/bb
in Lemma 2.4) are proved in self-contained prose, while the finite-range integer evaluations and
rational threshold evaluations at N0(3),N0(4),N0(5) are independently executed by the zero-float
Python verifier.
References
[1] Karim Adiprasito and Mingzhi Zhang. Eventual unimodality of the hypersimplex.
HAL preprint hal-05747878, September 2026. Available at https://hal.science/
hal-05747878.
[2] Francesco Brenti and Volkmar Welker. The Veronese construction for formal power series
and graded algebras. Advances in Applied Mathematics, 42(4):545–556, 2009.
15
```

---

## Page 16

```text
[3] Jesús A. De Loera, David C. Haws, and Matthias Köppe. Ehrhart polynomials of matroid
polytopes and polymatroids. Discrete & Computational Geometry, 42(4):670–702, 2009.
[4] Luis Ferroni. Matroids are not Ehrhart positive. Advances in Mathematics, 402:108337,
2022.
[5] Luis Ferroni, Katharina Jochemko, and Benjamin Schröter. Ehrhart polynomials of rank
two matroids. Advances in Applied Mathematics, 141:102410, 2022.
[6] Luis Ferroni and Benjamin Schröter. Valuative invariants for large classes of matroids. Jour-
nal of the London Mathematical Society, 110(3):e12984, 2024.
[7] Ronald L. Graham and Neil J. A. Sloane. Lower bounds for constant weight codes. IEEE
Transactions on Information Theory, 26(1):37–43, 1980.
[8] Selmer M. Johnson. A new upper bound for error-correcting codes. IRE Transactions on
Information Theory, 8(3):203–207, 1962.
[9] Mordechai Katzman. The Hilbert series of algebras of the Veronese type. Communications
in Algebra, 33(4):1141–1146, 2005.
[10] Nan Li. Ehrhart h∗-vectors of hypersimplices. Discrete & Computational Geometry,
48(4):847–878, 2012.
[11] Dillon Mayhew, Mike Newman, Dominic Welsh, and Geoff Whittle. On the asymptotic
proportion of connected matroids. European Journal of Combinatorics, 32(6):882–890, 2011.
16
```
