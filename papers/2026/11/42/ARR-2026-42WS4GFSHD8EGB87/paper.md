# Exact Zero-Sum Ramsey Numbers of Long Cycles, 2-Factors, and Generalized Wheels over Arbitrary Finite Abelian Groups via Iterated Switch-Stabilizer Descent

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE
Exact Zero-Sum Ramsey Numbers of Long Cycles,
2-Factors, and Generalized Wheels over Arbitrary
Finite Abelian Groups via Iterated Switch-Stabilizer
Descent
Lluis Eriksson∗
November 29, 2026
Abstract
For a finite Abelian group Γ of order q ≥ 2 and a graph G whose edge count is divisible
by exp(Γ), the zero-sum Ramsey number R(G, Γ) is the least integer N such that every edge-
coloring w : E(KN ) → Γ contains a copy of G with ∑ e∈E(G) w(e) = 0. Recently, Chi and
He (2026) established that for cyclic groups Zq and large k, R(Cqk, Zq ) = qk + q − 1 for
odd q ≥ 3, while for every even q ≥ 4 their Erdős–Ginzburg–Ziv insertion method left an
additive gap qk + q 2 − 1 ≤ R(Cqk, Zq ) ≤ qk + q − 1 of order q/2, and for generalized wheels
Wpk(s) = Cpk + K s they treated only odd primes p with s + 2 ≡ 0 (mod p).
In this paper, we introduce Iterated Switch-Stabilizer Descent, an elementary, self-contained
structural method that bypasses Turán bounds for even cycles and bounded-degree zero-sum
Ramsey machinery entirely. For any coloring w : E(KN ) → Γ, iteratively extracting maximal
collections of vertex-disjoint 4-vertex switches δ(a, b, c, d) = w(ac) + w(bd) − w(ab) − w(cd)
outside proper subgroups yields a subgroup H ∗ ≤ Γ and a co-bounded clique U ∗ = V (KN ) \ F
(|F | ≤ 32(q−1)+4∆⌊log2 q⌋) on which (whenever |U ∗| ≥ 4) w is an exact constant-shifted vertex
potential modulo H ∗—proved without dividing by 2, hence valid in characteristic 2—while U ∗
retains enough disjoint switches to generate all of H ∗ even after deleting ∆ arbitrary vertices.
Combining this descent with Gao’s theorem on the doubling subgroup 2Γ = {2g : g ∈ Γ}, we
prove the exact formula
R(G, Γ) = m + D(2Γ) − 1
for every finite Abelian group Γ of order q ≥ 2, every m ≥ M0(Γ) = O(q2 log q) divisible by
lcm(exp(Γ), |2Γ|), and every 2-factor G on m vertices containing at least q − 1 vertex-disjoint
4-vertex paths (including Cm and kCℓ for ℓ ≥ 4), where D(2Γ) is the Davenport constant of
2Γ. In particular: (i) for every even q ≥ 4 and k ≥ K0(q) = O(q log q), R(Cqk, Zq ) = qk + q 2 − 1,
resolving Chi and He’s even-q gap at an O(q2 log q) length threshold (alongside contemporaneous
work on zero-sum Ramsey numbers of forests, complete bipartite graphs, and cyclic-group
cycles by Wang and Wang, 2026); (ii) for every elementary 2-group Zr 2 and every even m ≥
M0(Zr 2), R(Cm, Zr 2) = m, forcing a Hamiltonian zero-sum cycle with zero extra vertices; and
(iii) for every finite Abelian group Γ and every s ≥ 1 with exp(Γ) | gcd(m, s + 2) and large m,
R(Wm(s), Γ) = m + s, extending Chi and He’s prime-modulus wheel theorem to all composite
and non-cyclic finite Abelian groups. Finally, we certify that R(C4, Z2 2) = 5 > 4 (re-proving
the d = 2 case of Alvarado, Colucci, Parente, and Souza, 2022, end-to-end inside Lean 4) and
R(C4, Z4) = 6 > 5 (with the K5 lower bound and Z4 even-potential gauge invariance certified in
Lean 4, and the K6 upper bound certified by exact symmetry-broken backtracking in Python),
demonstrating that a finite-length threshold is structurally unavoidable. All algebraic cores,
the R(C4, Z2 2) = 5 proof, and the R(C4, Z4) ≥ 6 lower bound are formalized in standalone
Mathlib-free Lean 4.36.0 (54/54 public theorems strictly constructive, zero Classical.choice,
zero sorry) and complemented by zero-float exact Python verification.
∗AIRR.SCIENCE Independent Research Lab (editor@airr.science).
1
```

---

## Page 2

```text
1 Introduction
Zero-sum Ramsey theory merges classical graph Ramsey theory with zero-sum additive combi-
natorics in finite Abelian groups [7, 11, 12, 2, 3]. Given a finite Abelian group (Γ, +) of order
q = |Γ| ≥ 2 and a finite graph G, the zero-sum Ramsey number R(G, Γ) is the smallest integer
N ≥ |V (G)| such that every edge-labeling w : E(KN ) → Γ admits an isomorphic copy G′ ⊆ KN
of G satisfying
w(G′) := ∑
e∈E(G′)
w(e) = 0 in Γ.
For R(G, Γ) to exist, a constant coloring w(e) ≡ g shows that necessarily |E(G)| · g = 0 for
all g ∈ Γ, i.e., the exponent exp(Γ) must divide |E(G)|; conversely, whenever exp(Γ) | |E(G)|,
classical multicolor Ramsey’s theorem yields a monochromatic (hence zero-sum) copy of G and
thus guarantees finiteness, while Katz, Lian, Malekshahian, and Shapiro [10] recently proved the
linear upper bound R(G, Γ) ≤ C(∆)|V (G)| for bounded-degree graphs under |Γ| | |E(G)|.
Recent work has turned from order-of-magnitude bounds toward exact zero-sum Ramsey num-
bers for structured graph families [4, 6, 5, 14]. In May 2026, Chi and He [5] studied cycles Cqk
and generalized wheels Wm(s) = Cm + Ks (the join of a cycle Cm with an independent set of
s hub vertices). Using an Erdős–Ginzburg–Ziv (EGZ) vertex-insertion reduction starting from
R(C2q, Zq) ≤ min{35q2, D0q}—obtained by taking the sharper of Pikhurko’s Turán bound for
even cycles [13] and the linear bounded-degree theorem of [10] (with uneffective constant D0)—
they proved that for k ≥ min{35q, D0}:
1. If q ≥ 3 is odd, then R(Cqk, Zq) = qk + q − 1.
2. If q ≥ 4 is even, then
qk + q 2 − 1 ≤ R(Cqk, Zq) ≤ qk + q − 1, (1)
leaving an unresolved additive gap of size q/2 for every even modulus q ≥ 4.
3. For generalized wheels Wpk(s) over an odd prime modulus p satisfying s + 2 ≡ 0 (mod p),
R(Wpk(s), Zp) = pk + s for suﬀiciently large k, via a Cauchy–Davenport switch-defect argu-
ment restricted to prime fields Zp.
Independently and contemporaneously, Wang and Wang [14] studied zero-sum Ramsey numbers
of forests, cycles, and complete bipartite graphs over cyclic groups Zq, also closing Chi and He’s
even-q cyclic gap at a cubic cycle-length threshold (O(q3)). Our method below achieves a sharper
O(q2 log q) length threshold while extending uniformly to arbitrary finite Abelian groups (including
non-cyclic and elementary 2-groups), arbitrary 2-factors, and generalized wheels.
The obstruction in (1) is transparent: inserting q vertices one-by-one into a zero-sum cycle via
EGZ over Zq requires 2q − 1 unused vertices (giving q(k − 1) + (2q − 1) = qk + q − 1), whereas
cut colorings on Kqk+q/2−2 force every Cqk to cross the cut an even number of times, producing
weights strictly inside the index-2 doubling subgroup 2Zq ∼= Zq/2. On the other hand, Chi and
He’s wheel method relies on the Cauchy–Davenport theorem in Zp, which breaks down whenever
the group Γ has proper nontrivial subgroups.
1.1 Main Results
We resolve both obstructions simultaneously by developing Iterated Switch-Stabilizer Descent, a
purely elementary algebraic-combinatorial framework that operates in arbitrary finite Abelian
groups Γ (composite, even, and non-cyclic alike) without invoking Cauchy–Davenport, Pikhurko’s
Turán bound, or bounded-degree zero-sum Ramsey theorems.
For a finite Abelian group G, recall that its Davenport constant D(G) is the least integer d ≥ 1
such that every sequence of d elements in G contains a nonempty subsequence summing to 0 [11, 9].
2
```

---

## Page 3

```text
Let 2Γ := {2g : g ∈ Γ} denote the doubling subgroup of Γ, and define the explicit subgroup-chain
defect bound
Fmax(q, ∆) :=
Ω(q)−1∑
j=0
4
(
4(qj − 1) + ∆
)
≤ 32(q − 1) + 4∆⌊log2 q⌋, (2)
where q = q0 > q1 > · · · > qΩ(q) = 1 is the chain obtained by dividing q sequentially by its prime
factors in non-decreasing order (which maximizes ∑ j qj over all maximal divisor chains of q). For
brevity we write Fmax(Γ) := Fmax(|Γ|, D(2Γ) − 1) whenever ∆ = D(2Γ) − 1. Set
M0(Γ) := max
{
(2q + 1)Fmax
(
q, D(2Γ) − 1
)
+ (q − 1)
(
D(2Γ) − 1
)
+ 4q(q − 1),
5
(
Fmax(q, D(2Γ) − 1) + 2q
)
, 4q
}
, (3)
so M0(Γ) = O(q2 log q) universally and M0(Zr 2) = O(q2) without the logarithmic factor.
Theorem 1.1 (Iterated Switch-Stabilizer Descent). Let Γ be a finite Abelian group of order q ≥ 2,
let ∆ ≥ 0 be an integer, and let w : E(KN ) → Γ be any edge-coloring. For any ordered 4-tuple
(a, b, c, d) of pairwise distinct vertices, define its switch
δ(a, b, c, d) := w(ac) + w(bd) − w(ab) − w(cd) ∈ Γ.
Then there exist a subgroup H ∗ ≤ Γ and a partition V (KN ) = U ∗ ⊔ F such that:
(a) Bounded defect: |F | ≤ Fmax(q, ∆) ≤ 32(q − 1) + 4∆⌊log2 q⌋.
(b) Characteristic-2-safe quotient potential: If |U ∗| ≥ 4, there exist α ∈ Q := Γ/H ∗ and f :
U ∗ → Q such that for all distinct x, y ∈ U ∗,
w(xy) + H ∗ = α + f (x) + f (y) in Q.
(c) Robust switch-completeness: For every proper subgroup K < H ∗, U ∗ contains at least
M (H ∗, ∆) := 4(|H ∗| − 1) + ∆ + 1 pairwise vertex-disjoint ordered 4-tuples (a, b, c, d) with
δ(a, b, c, d) ∈ H ∗ \ K.
(d) Delete-resilient subgroup generation: For every subset S ⊆ V (KN ) with |V (KN ) \ S| ≤ ∆,
there exist r ≤ |H ∗|−1 pairwise vertex-disjoint ordered 4-tuples (ai, bi, ci, di) completely inside
S ∩ U ∗ whose switches δi = δ(ai, bi, ci, di) ∈ H ∗ satisfy
{0, δ1} + {0, δ2} + · · · + {0, δr} = H ∗.
Theorem 1.1 immediately reveals why the doubling subgroup 2Γ and its Davenport constant
D(2Γ) govern all long 2-factors over every finite Abelian group.
Theorem 1.2 (Exact Zero-Sum Ramsey Number of Long Cycles and 2-Factors). Let Γ be any finite
Abelian group of order q ≥ 2, let m ≥ 3 be an integer divisible by exp(Γ), and let G = Cℓ1 ⊔ · · · ⊔ Cℓc
be any 2-factor on m = ∑c j=1 ℓj vertices.
(i) Universal lower bound: For every m ≥ 3 with exp(Γ) | m,
R(G, Γ) ≥ m + D(2Γ) − 1.
(ii) Exact asymptotic equality: If in addition lcm(exp(Γ), |2Γ|) | m (in particular, m = qk for
any integer k ≥ 1 with qk ≥ 3), m ≥ M0(Γ), and G contains at least q − 1 vertex-disjoint
4-vertex paths (equivalently, ∑c j=1⌊ℓj /4⌋ ≥ q − 1, which holds automatically for G = Cm and
for G = kCℓ with ℓ ≥ 4 since ⌊ℓ/4⌋ ≥ ℓ/7 and M0(Γ)/7 ≥ q − 1), then
R(G, Γ) = m + D(2Γ) − 1.
3
```

---

## Page 4

```text
Specializing Theorem 1.2 yields four immediate corollaries.
Corollary 1.3 (Resolution of Chi and He’s Even-q Gap at O(q2 log q) Length). For every even
integer q ≥ 4 and every integer k ≥ K0(q) := ⌈M0(Zq)/q⌉ = O(q log q),
R(Cqk, Zq) = qk + q 2 − 1
(at an explicit O(q2 log q) cycle-length threshold; cf. the contemporaneous cyclic-group study [14]).
For every odd q ≥ 3 and every k ≥ K0(q), R(Cqk, Zq) = qk + q − 1, proved without Turán bounds
or [10].
Corollary 1.4 (Hamiltonian Zero-Sum Cycles in Elementary 2-Groups). For every r ≥ 1 and
every even integer m ≥ M0(Zr 2) = O(4r),
R(Cm, Zr 2) = m.
That is, every Zr 2-edge-coloring of Km contains a Hamiltonian zero-sum cycle Cm.
Corollary 1.5 (Closed Forms for Rank-2 Groups and p-Groups via Olson’s Theorem). For m ≥
M0(Γ) divisible by lcm(exp(Γ), |2Γ|):
(a) If Γ = Zn1 ⊕ Zn2 with n1 | n2, let mi = ni/ gcd(ni, 2); then R(Cm, Γ) = m + m1 + m2 − 2.
(b) If Γ = ⨁r i=1 Zpai (ai ≥ 1) is a finite p-group, then R(Cm, Γ) = m + ∑r i=1(pai − 1) for odd p,
and R(Cm, Γ) = m + ∑r i=1(2ai−1 − 1) for p = 2.
Next, applying Theorem 1.1 with a joint-fiber hub placement extends Chi and He’s prime-
modulus wheel theorem to every finite Abelian group.
Theorem 1.6 (Generalized Wheels over Arbitrary Finite Abelian Groups). Let Γ be any finite
Abelian group of order q ≥ 2, and let s ≥ 1 satisfy exp(Γ) | (s + 2). Set FW := Fmax(q, s) and
MW (Γ, s) := max
{
FW − s +
(
s + 4(q − 1) + 2FW
)
qFW , 5(FW + 2q) } .
Then for every integer m ≥ MW (Γ, s) divisible by exp(Γ),
R(Wm(s), Γ) = m + s.
Finally, we prove that the asymptotic length threshold m ≥ M0(Γ) in Theorem 1.2 is not a
proof artifact: for small m, genuinely non-potential edge colorings strictly outperform all potential
colorings.
Theorem 1.7 (Small-k Non-Potential Phase Transition). For m = 4:
R(C4, Z2 2) = 5 > 4 = 4 + D(2Z2 2) − 1, R(C4, Z4) = 6 > 5 = 4 + D(2Z4) − 1.
(The evaluation R(C4, Z2 2) = 5 is the d = 2 case of Alvarado, Colucci, Parente, and Souza [1], who
proved R(C4, Zd 2) = 2d + 1 for all d ≥ 2, and R(C4, Z4) = 6 likewise coincides with the barycentric
Ramsey value BR(C4, Z4) = 6 since 4 | |E(C4)|; we provide an end-to-end kernel-certified Lean 4
proof of R(C4, Z2 2) = 5, alongside an explicit Lean 4-plus-backtracking certification of R(C4, Z4) = 6
via a Lean 4-certified K5 lower bound and exact symmetry-broken Python backtracking on K6.)
4
```

---

## Page 5

```text
Figure 1: Exact resolution of the even-q cycle gap. (a) Additive excess R(Cqk, Zq) − qk
versus cyclic modulus q: Chi and He [5] pinned down q − 1 for odd q (dashed gray) but left the
shaded amber gap [q/2 − 1, q − 1] open for every even q ≥ 4; Theorem 1.2 (solid blue) closes
the entire gap of width q/2 to exact equality q/2 − 1. (b) Explicit cycle threshold K0(Zq) =
⌈M0(Zq)/q⌉ = O(q log q) and maximal defect bound Fmax(Zq) produced purely by Iterated Switch-
Stabilizer Descent, plotted alongside Chi and He’s Pikhurko threshold 35q (which did not close the
even-q gap).
2 Iterated Switch-Stabilizer Descent: Proof of Theorem 1.1
We first isolate the two purely algebraic engines behind Theorem 1.1: the characteristic-2-safe
characterization of zero-switch colorings and the elementary stabilizer-growth lemma. Both are
formally verified in our Lean 4.36.0 core (switch_zero_implies_potential and stabilizer_
strict_growth).
Lemma 2.1 (Characteristic-2-Safe Switch-to-Potential Lemma). Let (Q, +) be any Abelian group
(possibly containing 2-torsion), let U be a set with |U | ≥ 4, and let ¯w :
(U
2
)
→ Q be a symmetric
edge-labeling such that for every ordered 4-tuple (a, b, c, d) of pairwise distinct elements of U ,
¯w(ac) + ¯w(bd) = ¯w(ab) + ¯w(cd). (4)
Fix any three distinct vertices u0, u1, u2 ∈ U , and set c := ¯w(u1u2) − ¯w(u0u2), α := ¯w(u0u1) − c,
and
f (x) :=



0 if x = u0,
c if x = u1,
¯w(u0x) − ¯w(u0u1) + c if x ∈ U \ {u0, u1}.
Then ¯w(xy) = α + f (x) + f (y) for all distinct x, y ∈ U .
Proof. First we show that ¯w(u1x) = ¯w(u0x) + c for every x ∈ U \ {u0, u1}. If x = u2, this is
immediate from the definition of c. If x ⁄= u2, applying (4) to the two 4-tuples (u0, u2, u1, x) and
(u0, x, u1, u2) gives
¯w(u0u1) + ¯w(u2x) = ¯w(u0u2) + ¯w(u1x) and ¯w(u0u1) + ¯w(xu2) = ¯w(u0x) + ¯w(u1u2).
By symmetry ¯w(u2x) = ¯w(xu2), the right-hand sides are equal, yielding ¯w(u1x) = ¯w(u0x) +
¯w(u1u2) − ¯w(u0u2) = ¯w(u0x) + c.
Next, observe that α + c = ¯w(u0u1), and for every x /∈ {u0, u1} we have α + f (x) = (α + c) +
¯w(u0x) − ¯w(u0u1) = ¯w(u0x). We verify ¯w(xy) = α + f (x) + f (y) across all cases (by symmetry in
x, y):
5
```

---

## Page 6

```text
• {x, y} = {u0, u1}: α + f (u0) + f (u1) = α + 0 + c = ¯w(u0u1).
• x = u0, y /∈ {u0, u1}: α + f (u0) + f (y) = α + f (y) = ¯w(u0y).
• x = u1, y /∈ {u0, u1}: α + f (u1) + f (y) = c + (α + f (y)) = c + ¯w(u0y) = ¯w(u1y).
• x, y /∈ {u0, u1} distinct: applying (4) to (u0, x, u1, y) yields ¯w(u0u1) + ¯w(xy) = ¯w(u0x) +
¯w(u1y) = ¯w(u0x) + ¯w(u0y) + c. On the other hand,
¯w(u0u1)+α+f (x)+f (y) = ¯w(u0u1)+ ¯w(u0x)+
(
¯w(u0y)− ¯w(u0u1)+c
)
= ¯w(u0x)+ ¯w(u0y)+c.
Canceling ¯w(u0u1) gives ¯w(xy) = α + f (x) + f (y).
Notice that no division by 2 is used anywhere in the argument.
Remark 2.2. When 2 is invertible in Q, one may also obtain f by solving f (u0) + f (u1) + f (u2) =
1
2 (. . . ); however, that approach fails for even cyclic groups Z2t and elementary 2-groups Zr 2.
Lemma 2.1 works uniformly over all Abelian groups.
Lemma 2.3 (Greedy Stabilizer-Growth Lemma). Let H be a finite Abelian group of order h ≥ 1.
For any nonempty subset A ⊆ H, let StabH (A) := {g ∈ H : A + g = A} ≤ H. If A ⊊ H, then
StabH (A) is a proper subgroup of H, and for every δ ∈ H \ StabH (A),
⏐⏐A + {0, δ} ⏐⏐ = ⏐⏐A ∪ (A + δ) ⏐⏐ ≥ |A| + 1.
Proof. Because A ⁄= ∅, pick a0 ∈ A; if StabH (A) = H, then H = a0 + H ⊆ A, contradicting A ⊊ H.
For δ /∈ StabH (A), we have A + δ ⁄= A. Since |A + δ| = |A|, there exists a ∈ A such that a + δ /∈ A,
whence A ∪ {a + δ} ⊆ A ∪ (A + δ) and |A ∪ (A + δ)| ≥ |A| + 1.
Proof of Theorem 1.1. Set U0 := V (KN ) and H0 := Γ. We construct a strictly descending chain
of subgroups H0 > H1 > · · · > Hℓ and nested vertex subsets U0 ⊇ U1 ⊇ · · · ⊇ Uℓ maintaining the
invariant:
δ(a, b, c, d) ∈ Hj for every ordered 4-tuple of distinct vertices (a, b, c, d) in Uj . (5)
At j = 0, (5) holds trivially since H0 = Γ. Given (Uj , Hj ), let Mj := 4(|Hj | − 1) + ∆ + 1.
• If for every proper subgroup K < Hj , Uj contains at least Mj pairwise vertex-disjoint
ordered 4-tuples with δ(a, b, c, d) ∈ Hj \ K, then stop and output (U ∗, H ∗) := (Uj , Hj ) and
F := V (KN ) \ U ∗.
• Otherwise, choose a proper subgroup K < Hj whose maximum number of pairwise vertex-
disjoint ordered 4-tuples in Uj with δ /∈ K is at most Mj − 1. Fix a maximal such collection
Tj (|Tj | ≤ Mj − 1), let Dj ⊆ Uj be the set of vertices appearing in Tj (so |Dj | ≤ 4(Mj − 1) =
16(|Hj | − 1) + 4∆), and define Uj+1 := Uj \ Dj and Hj+1 := K. By maximality of Tj , no
4-tuple in Uj+1 has δ /∈ K, so (5) holds for (Uj+1, Hj+1).
Since |Hj+1| is a proper divisor of |Hj |, each step multiplies the index q/|Hj | by an integer ≥ 2, so
Ω(q/|Hj |) ≥ j and the process terminates in ℓ ≤ Ω(q) ≤ ⌊log2 q⌋ steps. Let p1 ≤ p2 ≤ · · · ≤ pΩ(q)
be the prime factors of q in non-decreasing order and qj = q/ ∏j t=1 pt. Because q/|Hj | divides q
and has at least j prime factors (counted with multiplicity), q/|Hj | ≥ ∏j t=1 pt = q/qj , so |Hj | ≤ qj
for every 0 ≤ j < ℓ, whence
|F | =
ℓ−1∑
j=0
|Dj | ≤
Ω(q)−1∑
j=0
4
(
4(qj − 1) + ∆
)
= Fmax(q, ∆).
Because qj ≤ q/2j , ∑Ω(q)−1 j=0 (qj −1) ≤ 2(q −1), giving |F | ≤ 32(q −1)+4∆⌊log2 q⌋, which proves (a).
6
```

---

## Page 7

```text
By (5) at termination, the projected labeling ¯w(xy) := w(xy) + H ∗ ∈ Q = Γ/H ∗ satisfies (4)
for all distinct a, b, c, d ∈ U ∗. Whenever |U ∗| ≥ 4, Lemma 2.1 yields (b). Property (c) is the exact
stopping criterion.
To prove (d), let S ⊆ V (KN ) satisfy |V (KN ) \ S| ≤ ∆. If |H ∗| = 1, take r = 0 (the empty
sum equals {0} = H ∗). Otherwise, for every proper subgroup K < H ∗, the ∆ vertices outside
S intersect at most ∆ of the M (H ∗, ∆) = 4(|H ∗| − 1) + ∆ + 1 pairwise vertex-disjoint 4-tuples
guaranteed by (c), leaving at least 4(|H ∗| − 1) + 1 pairwise vertex-disjoint 4-tuples entirely inside
S ∩ U ∗ with switch in H ∗ \ K. We now build 4-tuples T1, . . . , Tr in S ∩ U ∗ greedily: start with
A0 = {0}. While At ⊊ H ∗, Lemma 2.3 shows that Kt := StabH ∗ (At) is a proper subgroup of
H ∗. Since t < |At| ≤ |H ∗| − 1 (as |At| ≥ t + 1 inductively), the already-chosen t tuples use
4t ≤ 4(|H ∗| − 2) vertices, so they intersect at most 4t < 4(|H ∗| − 1) + 1 of the vertex-disjoint
4-tuples in S ∩ U ∗ for Kt. Pick one completely disjoint tuple Tt+1 = (at+1, bt+1, ct+1, dt+1) in
S ∩ U ∗ with δt+1 ∈ H ∗ \ Kt, and set At+1 := At + {0, δt+1}. By Lemma 2.3, |At+1| ≥ |At| + 1, so
the process terminates with Ar = H ∗ in r ≤ |H ∗| − 1 steps.
3 Exact Zero-Sum Ramsey Numbers of Long Cycles and 2-Factors
We assemble the zero-sum sequence lemmas needed to bridge Theorem 1.1 to Theorem 1.2.
Lemma 3.1 (Quotient Monotonicity and Multi-Block Gao Selection). Let G be a finite Abelian
group and let π : G ↠ G′ be a surjective homomorphism onto a quotient group G′.
(i) D(G′) ≤ D(G) and |G′| | |G|.
(ii) For every integer m ≥ 1 divisible by |G′|, every sequence of length m + D(G′) − 1 in G′
contains a zero-sum subsequence of length m.
Proof. (i) Any sequence of D(G) elements in G′ lifts elementwise (via surjectivity of π) to a sequence
of D(G) elements in G, which by definition of D(G) admits a nonempty zero-sum subsequence;
projecting back via π yields a nonempty zero-sum subsequence in G′, so D(G′) ≤ D(G). Divisibility
|G′| | |G| is Lagrange’s theorem.
(ii) Write m = b · |G′| with b ≥ 1. By Gao’s theorem [8] (see also [9, Theorem 5.7.4]), every
sequence of length |G′| + D(G′) − 1 in G′ contains a zero-sum subsequence of length |G′|. We
proceed by induction on b: given b|G′| + D(G′) − 1 ≥ |G′| + D(G′) − 1 elements in G′, extract
one zero-sum subsequence of length |G′|; the remaining (b − 1)|G′| + D(G′) − 1 elements yield, by
induction, a disjoint zero-sum subsequence of length (b − 1)|G′|. Their concatenation has length
b|G′| = m and sums to 0.
Lemma 3.2 (Disjoint P4 and P3 Packing in 2-Factors). Let G = Cℓ1 ⊔ · · · ⊔ Cℓc be a 2-factor
on m = ∑c j=1 ℓj vertices and let r ∈ Z≥0 satisfy ∑c j=1⌊ℓj /4⌋ ≥ r. Then G contains r pairwise
vertex-disjoint 4-vertex paths P4 together with at least ⌈m/5⌉−2r additional pairwise vertex-disjoint
3-vertex paths P3, all mutually vertex-disjoint from the r chosen P4’s.
Proof. Choose integers 0 ≤ tj ≤ ⌊ℓj /4⌋ with ∑c j=1 tj = r, and place tj pairwise vertex-disjoint
consecutive 4-vertex paths P4 around Cℓj (using 4tj vertices).
• If tj = 0, the untouched cycle Cℓj (ℓj ≥ 3) packs ⌊ℓj /3⌋ disjoint P3’s. Checking ℓj ∈ {3, 4, 5}
directly (⌊ℓj /3⌋ = 1 ≥ ℓj /5) and ℓj ≥ 6 (⌊ℓj /3⌋ ≥ (ℓj − 2)/3 ≥ ℓj /5), we have ⌊ℓj /3⌋ ≥ ℓj /5.
• If tj ≥ 1, the remaining ℓj − 4tj consecutive vertices of Cℓj pack ⌊(ℓj − 4tj )/3⌋ disjoint P3’s.
Since ℓj ≥ 4tj and tj ≥ 1,
⌊ ℓj − 4tj
3
⌋
−
( ℓj
5 − 2tj
)
≥ ℓj − 4tj − 2 3 − ℓj − 10tj 5 = 2ℓj + 10tj − 10 15 ≥ 18tj − 10 15 > 0.
7
```

---

## Page 8

```text
Summing over j = 1, . . . , c yields at least ∑c j=1(ℓj /5 − 2tj ) = m/5 − 2r mutually vertex-disjoint
P3’s completely disjoint from the r chosen P4’s; because the number of packed P3’s and 2r are
integers, there are in fact at least ⌈m/5 − 2r⌉ = ⌈m/5⌉ − 2r such P3’s.
Lemma 3.3 (Cycle and 4-Cycle Swap Identity). Let w : E(KN ) → Γ be any edge-coloring and let
G ⊆ KN be a 2-factor containing a 4-vertex path a − b − c − d (either as a segment of a cycle of
length ≥ 5 or as a full 4-cycle a − b − c − d − a). Replacing the vertex order (a, b, c, d) by (a, c, b, d)
produces an isomorphic 2-factor G′ on the same vertex set with
w(G′) = w(G) + δ(a, b, c, d).
Moreover, swaps on pairwise vertex-disjoint 4-vertex paths act independently and additively on
w(G).
Proof. Under the transposition b ↔ c, the undirected edges bc and (if ℓ = 4) da as well as all
exterior edges incident to a and d remain unchanged; edges ab, cd are deleted and edges ac, bd are
added. Thus w(G′) − w(G) = w(ac) + w(bd) − w(ab) − w(cd) = δ(a, b, c, d). Because the endpoints
a, d do not move, swaps on pairwise vertex-disjoint 4-vertex paths alter disjoint pairs of edges and
hence add linearly.
Proof of Theorem 1.2. (i) Lower bound. Let d := D(2Γ). If d = 1, then R(G, Γ) ≥ |V (G)| =
m = m+d−1 holds trivially. Assume now that d ≥ 2, and set N := m+d−2 ≥ m. By definition of
D(2Γ), there exists a sequence y1, . . . , yd−1 ∈ 2Γ with no nonempty zero-sum subsequence. Choose
lifts f (vi) ∈ Γ with 2f (vi) = yi for 1 ≤ i ≤ d − 1, and set f (vi) = 0 for d ≤ i ≤ N . Define the
potential coloring w(uv) := f (u) + f (v) on KN . Because every vertex in a 2-factor G has degree
2, any copy G′ of G on an m-subset S ⊆ V (KN ) has weight
w(G′) = ∑
uv∈E(G′)
(
f (u) + f (v)
)
=
∑
v∈S
2f (v) =
∑
vi∈S, i≤d−1
yi.
Since |S| = m and only N − (d − 1) = m − 1 vertices have f = 0, the intersection S ∩ {v1, . . . , vd−1}
is nonempty, so w(G′) ⁄= 0 in 2Γ ⊆ Γ. Thus R(G, Γ) ≥ N + 1 = m + D(2Γ) − 1.
(ii) Upper bound. Let N := m + ∆ where ∆ := D(2Γ) − 1, assume m ≥ M0(Γ) with
lcm(exp(Γ), |2Γ|) | m, and let w : E(KN ) → Γ be arbitrary.
Step 1 (Switch-stabilizer descent). Apply Theorem 1.1 with parameter ∆ to obtain a subgroup
H ∗ ≤ Γ and partition V (KN ) = U ∗ ⊔ F with |F | ≤ Fmax(q, ∆). From (3), |U ∗| = m + ∆ − |F | ≥ 4.
Set Q := Γ/H ∗ and ¯w(xy) := w(xy) + H ∗ ∈ Q. By Theorem 1.1(b), there exist α ∈ Q and
f : U ∗ → Q such that ¯w(xy) = α + f (x) + f (y) for all distinct x, y ∈ U ∗.
Step 2 (Pigeonhole extension of f to F ). For each z ∈ F and u ∈ U ∗, set gz (u) := ¯w(zu) − α −
f (u) ∈ Q. Since |Q| = q/|H ∗| ≤ q, by the pigeonhole principle there exists az ∈ Q such that the
majority fiber
Uz := {u ∈ U ∗ : gz (u) = az }
has cardinality |Uz | ≥ ⌈|U ∗|/|Q|⌉ ≥ (m + ∆ − |F |)/q. Extend f to all of V (KN ) by setting
f (z) := az for every z ∈ F .
Step 3 (Multi-block Gao selection in 2Q). Consider the surjective homomorphism π : 2Γ ↠ 2Q
defined by 2g ↦→ 2(g + H ∗). By Lemma 3.1(i), |2Q| | |2Γ| | m and D(2Q) ≤ D(2Γ). Since
N = m+D(2Γ)−1 ≥ m+D(2Q)−1, applying Lemma 3.1(ii) to any prefix of length m+D(2Q)−1
of the sequence (2f (v))v∈V (KN ) in 2Q extracts an m-subset S ⊆ V (KN ) satisfying
∑
v∈S
2f (v) = 0 in Q. (6)
Step 4 (Extracting disjoint switches and embedding G on S). Since |V (KN ) \ S| = ∆, Theo-
rem 1.1(d) supplies r ≤ |H ∗| − 1 ≤ q − 1 pairwise vertex-disjoint ordered 4-tuples Ti = (ai, bi, ci, di)
8
```

---

## Page 9

```text
Table 1: Exact closure of Chi and He’s even-q gap [5]. For even q ∈ {4, 6, . . . , 18}, Theo-
rem 1.2 collapses the interval [q/2 − 1, q − 1] to exact equality R(Cqk, Zq) − qk = q/2 − 1 for all
k ≥ K0(Zq), with explicit defect bound Fmax(Zq) and cycle threshold M0(Zq) computed directly
by verify_abelian_zerosum_cycles.py.
q Chi–He LB Chi–He UB Gap closed Exact excess Fmax(Zq) M0(Zq) K0(Zq)
4 1 3 2 1 72 699 175
6 2 5 3 2 128 1,794 299
8 3 7 4 3 212 3,849 482
10 4 9 5 4 240 5,436 544
12 5 11 6 5 348 9,283 774
14 6 13 7 6 352 11,014 787
16 7 15 8 7 528 18,489 1,156
18 8 17 9 8 528 20,896 1,161
inside S ∩ U ∗ whose switches δi = δ(Ti) ∈ H ∗ satisfy {0, δ1} + · · · + {0, δr} = H ∗. Let W :=⨆r
i=1{ai, bi, ci, di} ⊆ S ∩ U ∗ (|W | = 4r ≤ 4(q − 1)).
For each z ∈ S ∩ F , the surviving fiber (S ∩ Uz ) \ W satisfies
⏐⏐(S ∩ Uz ) \ W ⏐⏐ ≥ m + ∆ − |F | q − ∆ − 4(q − 1) ≥ 2Fmax(q, ∆) ≥ 2|S ∩ F |,
where the second inequality is precisely the first term of (3). Hence we may greedily assign to
every z ∈ S ∩ F two distinct neighbors uz , vz ∈ (S ∩ Uz ) \ W such that the pairs {uz , vz } (z ∈ S ∩ F )
are pairwise disjoint and disjoint from W .
Now embed G onto S: by Lemma 3.2 (and the second term of (3), m/5 − 2r ≥ Fmax(q, ∆) ≥
|S ∩ F |), G admits r pairwise vertex-disjoint 4-vertex paths P (1) 4 , . . . , P (r) 4 and |S ∩ F | pairwise
vertex-disjoint 3-vertex paths P (z) 3 (z ∈ S ∩ F ), all mutually vertex-disjoint. Map each P (i) 4 onto
(ai, bi, ci, di) in order, map each P (z) 3 onto (uz , z, vz ) with z as its middle vertex, and map the
remaining vertices of G bijectively onto the remaining vertices of S ∩ U ∗.
Step 5 (Quotient cancellation and H ∗-swaps). Let G0 ⊆ KN be the resulting copy of G
on S. Every edge xy ∈ E(G0) either lies completely in U ∗ (so ¯w(xy) = α + f (x) + f (y)) or
is one of the two edges zuz , zvz incident to some z ∈ S ∩ F , in which case uz , vz ∈ Uz gives
¯w(zuz ) = α + az + f (uz ) = α + f (z) + f (uz ) and likewise for zvz . Because every vertex in G0 has
degree 2 and exp(Q) | exp(Γ) | m, summing over all m edges yields
w(G0) + H ∗ = mα + ∑
v∈S
2f (v) = 0 + 0 = 0 in Q,
by (6). Thus w(G0) ∈ H ∗. Since {0, δ1} + · · · + {0, δr} = H ∗, there exists I ⊆ {1, . . . , r} such that∑
i∈I δi = −w(G0) in H ∗. Executing the disjoint swaps bi ↔ ci on P (i) 4 for all i ∈ I produces, by
Lemma 3.3, an isomorphic copy G′ ∼= G on S with w(G′) = w(G0) + ∑ i∈I δi = 0 in Γ.
Proof of Corollaries 1.3, 1.4, and 1.5. For Γ = Zq: if q is odd then 2Zq = Zq and D(Zq) = q; if
q = 2t is even then 2Z2t ∼= Zt and D(Zt) = t = q/2. In both cases lcm(exp(Zq), |2Zq|) = q, yielding
Corollary 1.3. For Γ = Zr 2, 2Zr 2 = {0}, D({0}) = 1, and lcm(exp(Zr 2), 1) = 2, yielding Corollary 1.4.
Corollary 1.5 follows from Theorem 1.2 and Olson’s exact formulas for D(G) on finite p-groups [11]
and rank-2 Abelian groups [12].
4 Generalized Wheels over Arbitrary Finite Abelian Groups
We now prove Theorem 1.6, extending Chi and He’s prime-modulus wheel theorem [5] from odd
primes to arbitrary finite Abelian groups.
9
```

---

## Page 10

```text
Figure 2: Complete finite Abelian classification and small-k phase transition. (a) Exact
asymptotic additive excess D(2Γ) − 1 across all 36 non-isomorphic finite Abelian groups of order
2 ≤ q ≤ 24, highlighting the 2-torsion collapse from q − 1 (odd cyclic) through q/2 − 1 (even cyclic)
down to 0 (Hamiltonian zero-sum cycles in elementary 2-groups Zr 2). (b) Lean- and Python-certified
non-potential edge-coloring of K5 with Z4 in which all 15 copies of C4 have nonzero sum mod 4,
certifying R(C4, Z4) = 6 > 5.
Proof of Theorem 1.6. The lower bound R(Wm(s), Γ) ≥ m + s = |V (Wm(s))| is trivial. For the
upper bound, set N := m + s and let w : E(KN ) → Γ be any edge-coloring.
Step 1 (Descent with hub-deletion resilience ∆ = s). Apply Theorem 1.1 with ∆ = s to
obtain a subgroup H ∗ ≤ Γ and partition V (KN ) = U ∗ ⊔ F with |F | ≤ FW = Fmax(q, s). Since
m ≥ 5(FW + 2q), we have |U ∗| = m + s − |F | ≥ 4, so Theorem 1.1(b) yields a potential on
Q = Γ/H ∗ with ¯w(xy) = α + f (x) + f (y) for all distinct x, y ∈ U ∗.
Step 2 (Joint fiber selection). For each u ∈ U ∗, define the joint defect signature σ(u) :=
(gz (u))z∈F ∈ Q|F |, where gz (u) = ¯w(zu) − α − f (u) ∈ Q. Because |Q||F | ≤ q|F | ≤ qFW , by the
pigeonhole principle there exists a signature a = (az )z∈F ∈ Q|F | whose joint fiber Ucom := {u ∈
U ∗ : σ(u) = a} satisfies
|Ucom| ≥ m + s − |F | q|F | ≥ s + 4(q − 1) + 2FW ,
by the definition of MW (Γ, s). Extend f to F by f (z) := az .
Step 3 (Placing hubs, rim switches, and defect vertices). Choose any s-subset H ⊂ Ucom as
the hub set Ks, and let S := V (KN ) \ H (size m) be the rim vertex set. Because |V (KN ) \
S| = |H| = s = ∆, Theorem 1.1(d) provides r ≤ |H ∗| − 1 ≤ q − 1 pairwise vertex-disjoint
ordered 4-tuples Ti = (ai, bi, ci, di) completely inside S ∩ U ∗ whose switches generate H ∗. Let
W := ⨆r i=1{ai, bi, ci, di} ⊆ S ∩ U ∗ (|W | ≤ 4(q − 1)).
Now |Ucom \ (H ∪ W )| ≥ |Ucom| − s − 4(q − 1) ≥ 2FW ≥ 2|F |. Pick pairwise disjoint pairs
{uz , vz } ⊂ Ucom \ (H ∪ W ) for every z ∈ F (note F ⊆ S since H ⊂ U ∗). Because m ≥ 5(FW + 2q),
Lemma 3.2 embeds the rim cycle Cm onto S so that each Ti appears as a consecutive 4-vertex
path ai − bi − ci − di and each z ∈ F appears as the middle vertex of the consecutive 3-vertex path
uz − z − vz .
Step 4 (Exact hub-and-rim cancellation modulo H ∗, then rim swaps). Let W0 be the resulting
copy of Wm(s) with hubs H and rim Cm. Every edge xy ∈ E(W0) satisfies ¯w(xy) = α + f (x) + f (y)
in Q:
• If x, y ∈ U ∗, this holds by Theorem 1.1(b).
• If z ∈ F and h ∈ H ⊂ Ucom, then gz (h) = az = f (z), so ¯w(zh) = α + f (z) + f (h).
10
```

---

## Page 11

```text
Figure 3: Switch-stabilizer descent bounds and generalized wheel hub cancellation. (a)
Exact geometric-chain defect bound Fmax(Γ) across all 36 finite Abelian groups of order 2 ≤ q ≤ 24,
contrasting the linear envelope 32(q − 1) bounding elementary 2-groups (Fmax(2r, 0) = 32(2r − 1) −
16r < 32(q − 1)) with the universal bound 32(q − 1) + 4(q − 1) log2 q. (b) Minimum admissible
hub count smin(Γ) := min{s ≥ 1 : exp(Γ) | (s + 2)} in Theorem 1.6, which equals exp(Γ) − 2 when
exp(Γ) ≥ 3 and 2 when exp(Γ) = 2: whereas [5] required odd primes p (smin = p − 2), composite
and high-rank groups collapse smin to exp(Γ) − 2 (e.g., smin = 1 for Z2 3, and smin = 2 for every Zr 2).
• If z ∈ F and y ∈ {uz , vz } ⊂ Ucom, likewise ¯w(zy) = α + f (z) + f (y).
In W0, every rim vertex has degree s + 2, every hub has degree m, and there are m(s + 1) edges
total (formally verified by potential_wheel_weight in Lean 4):
w(W0) + H ∗ = m(s + 1)α + (s + 2) ∑
v∈S
f (v) + m
∑
h∈H
f (h) = 0 in Q,
because exp(Q) | exp(Γ) divides both m and s + 2. Hence w(W0) ∈ H ∗. Finally, observe that every
hub h ∈ H is joined to all four vertices {ai, bi, ci, di} of each switch block Ti, so swapping bi ↔ ci
along the rim leaves all ms hub-to-rim edges invariant and changes w(W0) by exactly δi = δ(Ti)
(Lemma 3.3). Selecting I ⊆ {1, . . . , r} with ∑ i∈I δi = −w(W0) yields a zero-sum copy of Wm(s)
in Km+s.
5 Small-k Phase Transition and Computational / Lean 4 Certifi-
cation
Proof of Theorem 1.7. Case Γ = Z2 2. Representing Z2 2 = ({0, 1, 2, 3}, ⊕) via bitwise XOR, define
w4 : E(K4) → Z2 2 by w4(1, 2) = 1, w4(1, 3) = 2, and w4(e) = 0 on the remaining four edges.
The three 4-cycles of K4 have XOR sums 1, 2, 3 ⁄= 0 (verified in Lean 4 by k4_z22_no_zero_c4),
proving R(C4, Z2 2) ≥ 5.
Conversely, let w : E(K5) → Z2 2 be arbitrary. Define the vertex potential f (0) = 0 and
f (i) = w(0, i) for i ∈ {1, 2, 3, 4}, and set ˜w(u, v) := w(u, v) ⊕ f (u) ⊕ f (v). Since 2x = 0
in Z2 2, every 4-cycle satisfies ˜w(C4) = w(C4) (z22_c4_potential_invariant), and ˜w(0, i) = 0
for all i ∈ {1, 2, 3, 4}. The remaining 6 edges of {1, 2, 3, 4} span 46 = 4,096 gauge-fixed color-
ings, every one of which contains a zero-sum C4 (k5_z22_gauge_fixed_has_zero_c4); the entire
reduction from an arbitrary symmetric K5 coloring is composed end-to-end inside Lean 4 by
k5_z22_any_coloring_has_zero_c4. Hence R(C4, Z2 2) = 5 (recovering the d = 2 case of [1]).
Case Γ = Z4. Define w5 : E(K5) → Z4 by the 10 edge weights shown in Figure 2(b):
w5(0, 1) = 0, w5(0, 2) = 2, w5(0, 3) = 3, w5(0, 4) = 3, w5(1, 2) = 1, w5(1, 3) = 0, w5(1, 4) = 1,
11
```

---

## Page 12

```text
Table 2: Representative exact classification from our full 36-group census
(2 ≤ |Γ| ≤ 24). Every invariant is verified by pure-integer exact arithmetic
(verify_abelian_zerosum_cycles.py), with D(2Γ) cross-checked by brute-force zero-sum-free
BFS for all |Γ| ≤ 12.
Group Γ q exp(Γ) 2Γ D(2Γ) − 1 lcm(exp, |2Γ|) M0(Γ) smin
Z2 2 2 {0} 0 2 100 2
Z3 3 3 Z3 2 3 308 1
Z4 4 4 Z2 1 4 699 2
Z2 2 4 2 {0} 0 2 624 2
Z6 6 6 Z3 2 6 1,794 4
Z8 8 8 Z4 3 8 3,849 6
Z2 × Z4 8 4 Z2 1 4 3,427 2
Z3 2 8 2 {0} 0 2 3,216 2
Z2 3 9 3 Z2 3 4 9 3,968 1
Z12 12 12 Z6 5 12 9,283 10
Z2 × Z6 12 6 Z3 2 6 8,350 4
Z16 16 16 Z8 7 16 18,489 14
Z2 4 16 4 Z2 2 2 4 15,774 2
Z4 2 16 2 {0} 0 2 14,688 2
Z2 × Z12 24 12 Z6 5 12 38,387 10
Z2 2 × Z6 24 6 Z3 2 6 35,966 4
w5(2, 3) = 3, w5(2, 4) = 2, w5(3, 4) = 2. Every one of the 15 copies of C4 in K5 has nonzero sum
modulo 4 (kernel-certified in Lean 4 by k5_z4_no_zero_c4), so R(C4, Z4) ≥ 6.
For the upper bound on K6, observe that shifting all edges by −w(0, 1) leaves every C4 sum
invariant modulo 4 (since 4c ≡ 0 (mod 4)) and sets w(0, 1) = 0. Furthermore, adding g(u) +
g(v) with g : V (K6) → {0, 2} ⊂ Z4 leaves every C4 sum invariant modulo 4 (Lean 4 theorem
z4_c4_even_potential_invariant). Choosing g(v) ∈ {0, 2} independently for v ∈ {2, 3, 4, 5}
reduces w(0, v) ∈ {0, 1}, and permuting {2, 3, 4, 5} reduces the star at 0 to 5 canonical patterns
(0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1), (0, 1, 1, 1), (1, 1, 1, 1). Exact symmetry-broken backtracking over
the remaining 10 edges of {1, 2, 3, 4, 5} with immediate C4 pruning terminates in 1,821 search nodes
with 0 avoiding colorings (verify_abelian_zerosum_cycles.py), proving R(C4, Z4) = 6.
5.1 Lean 4.36.0 Formalization and Zero-Float Exact Verification Summary
All core algebraic and finite-combinatorial theorems are formalized in the standalone, Mathlib-
free Lean 4.36.0 module AbelianZeroSumCyclesCore.lean (945 lines, 41,990 bytes, SHA-
256 e4620e109b183bbf719ee99149c7872503b8a7d8d4d672a6c36da63940cb5811), which com-
piles cleanly standalone under lean -DwarningAsError=true with zero external dependencies.
Exhaustive #print axioms auditing certifies that all 54/54 public theorems depend strictly on
core constructive axioms ([propext, Quot.sound] only, with 21/54 depending on zero axioms),
with zero Classical.choice and zero sorry. Key formalized theorems include:
• switch_zero_implies_potential and potential_implies_switch_zero (Lemma 2.1 and
converse, characteristic-2-safe);
• swap_segment_weight_delta, swap_c4_weight_delta, and disjoint_swaps_sum_delta
(algebraic weight-change core of Lemma 3.3);
• potential_cycle_weight_eq_two_sum, potential_wheel_weight, and
12
```

---

## Page 13

```text
wheel_potential_zero_of_exp_div (exact cycle doubling and generalized wheel hub-
and-rim cancellation);
• stabilizer_strict_growth, exists_not_mem_of_not_inStab, and
stabilizer_strict_growth_of_not_inStab (algebraic subset-sum growth core of
Lemma 2.3 with formalized inStab predicate), quotient_zero_sum_lift (homo-
morphic quotient-lifting core of Lemma 3.1(i)), multi_block_zero_sum_append, and
potential_cycle_nonzero_of_two_sum_nonzero (algebraic core of Theorem 1.2(i));
• c4_two_torsion_gauge_invariant, z22_c4_potential_invariant,
z4_c4_even_potential_invariant, k4_z22_no_zero_c4, k5_z4_no_zero_c4,
k5_z22_gauge_fixed_has_zero_c4, and the end-to-end unconditional
k5_z22_any_coloring_has_zero_c4 (Theorem 1.7).
The higher-level combinatorial steps—the subgroup-descent loop (Theorem 1.1), Gao’s theorem
and multi-block selection (Lemma 3.1(ii)), cycle path packing (Lemma 3.2), and the K6 backtrack-
ing search for Z4—are proved in Sections 2–5 and independently cross-checked in Python.
The accompanying pure-standard-library zero-float Python verifier verify_abelian_zerosum_cycles.py
reproduces all data in Tables 1–2 and Figures 1–3 to data/verification_summary.json, com-
pleting: (i) full classification of all 36 non-isomorphic finite Abelian groups of order 2 ≤ q ≤ 24;
(ii) exhaustive small-k certifications of R(C4, Z2 2) = 5 (4,096 gauge-reduced K5 colorings) and
R(C4, Z4) = 6 (1,821 symmetry-broken K6 backtrack nodes); (iii) 210 characteristic-2-safe poten-
tial recovery checks, 390 stabilizer-growth checks, and 79 brute-force quotient Davenport mono-
tonicity checks across all subgroups of all groups with |Γ| ≤ 12; (iv) exhaustive subset certification
of the potential lower bound across 7 finite cases; and (v) 35 constructive zero-sum cycle recoveries
at the exact sharp threshold N = m + D(2Γ) − 1 on random, extremal potential, and defect-
perturbed colorings.
6 Discussion and Open Directions
Iterated Switch-Stabilizer Descent shows that asymptotically, potential colorings are universally
extremal for long 2-factors over every finite Abelian group: any deviation from a quotient potential
supplies vertex-disjoint switches that rapidly generate the full defect subgroup H ∗ via stabilizer
growth. Four natural directions remain open:
1. Tightening the cycle threshold M0(Γ): Our elementary bound M0(Γ) = O(q2 log q)
yields K0(Zq) = O(q log q) (e.g., K0(Z4) = 175). Determining the sharp onset k∗(q) where
R(Cqk, Zq) first settles to qk + D(2Zq) − 1 (given that R(C4, Z4) = 6 > 5 at k = 1) is open
even for q = 4.
2. Intermediate lengths with exp(Γ) | m and |2Γ| ∤ m: Theorem 1.2 assumes |2Γ| | m to
invoke multi-block Gao selection (Lemma 3.1(ii)). For a finite Abelian group G and integer
m ≥ 1, let sm(G) denote the m-th zero-sum constant (the least integer t such that every
length-t sequence in G contains a zero-sum subsequence of length m). For non-cyclic groups
where exp(Γ) < |2Γ| (such as Γ = Z2 3 with exp(Γ) = 3, |2Γ| = 9, and m ≡ 6 (mod 9)),
resolving whether sm(2Γ) = m + D(2Γ) − 1 holds for all large multiples of exp(Γ) would
remove the |2Γ| | m hypothesis immediately.
3. General hub counts in Wm(s) and polynomial wheel thresholds: When exp(Γ) |
m and exp(Γ) ∤ (s + 2), potential colorings yield the lower bound R(Wm(s), Γ) ≥ m +
max{s, D((s+2)Γ)−1}. Resolving whether this bound is exact for all large m, and eliminating
the exponential qFW joint-fiber factor in Theorem 1.6, remain open.
4. Higher-regularity spanning subgraphs: For r-regular graphs G on m vertices (such as
cycle powers Ct m with r = 2t or prisms Cm□K2 with r = 3), potential colorings give the
13
```

---

## Page 14

```text
universal lower bound R(G, Γ) ≥ m + D(rΓ) − 1. Extending switch-stabilizer descent to
r-regular swap gadgets is an appealing next step.
AI Assistance and Reproducibility Disclosure
This research, including proof discovery, Lean 4.36.0 formalization, zero-float Python verification,
and manuscript preparation, was developed using Google Antigravity autonomous research tooling
under the direction of Lluis Eriksson. All mathematical claims are backed by complete human-
readable proofs, standalone Lean 4.36.0 kernel verification, and deterministic pure-standard-library
Python scripts archived with the AIRR record.
References
[1] José D. Alvarado, Lucas Colucci, Roberto F. Parente, and Victor Souza. On the zero-sum
Ramsey problem over Zd 2. In LATIN 2022: Theoretical Informatics (15th Latin American
Symposium), volume 13568 of Lecture Notes in Computer Science, pages 445–459. Springer,
2022. doi:10.1007/978-3-031-20624-5_27.
[2] Arie Bialostocki and Paul Dierker. On the Erdős–Ginzburg–Ziv theorem and the Ramsey
numbers for stars and matchings. Discrete Mathematics, 110(1–3):1–8, 1992. doi:10.1016/0012-
365X(92)90695-C.
[3] Yair Caro. Zero-sum problems—a survey. Discrete Mathematics, 152(1–3):93–113, 1996.
doi:10.1016/0012-365X(95)00196-Z.
[4] Yair Caro and Xandru Mifsud. On zero-sum Ramsey numbers modulo 3. arXiv preprint
arXiv:2502.03864 [math.CO], 2025.
[5] Cheng Chi and Jialin He. On zero-sum Ramsey numbers of cycles and wheels. arXiv preprint
arXiv:2605.14954 [math.CO], 2026.
[6] Cheng Chi, Jialin He, and Fuhong Ma. A note on zero-sum Ramsey numbers of complete
graphs modulo 3. arXiv preprint arXiv:2607.23954 [math.CO], 2026.
[7] Paul Erdős, Abraham Ginzburg, and Abraham Ziv. Theorem in the additive number theory.
Bulletin of the Research Council of Israel, Section F: Mathematics and Physics, 10F:41–43,
1961.
[8] Weidong Gao. A combinatorial problem on finite abelian groups. Journal of Number Theory,
58(1):100–103, 1996. doi:10.1006/jnth.1996.0067.
[9] Alfred Geroldinger and Franz Halter-Koch. Non-Unique Factorizations: Algebraic, Combi-
natorial and Analytic Theory, volume 278 of Pure and Applied Mathematics. Chapman &
Hall/CRC, Boca Raton, FL, 2006. ISBN 978-1584885764.
[10] Jasmin Katz, Xiaopan Lian, Alexandru Malekshahian, and Andrey Shapiro. A linear
upper bound for zero-sum Ramsey numbers of bounded degree graphs. arXiv preprint
arXiv:2512.17790 [math.CO], 2025.
[11] John E. Olson. A combinatorial problem on finite Abelian groups, I. Journal of Number
Theory, 1(1):8–10, 1969. doi:10.1016/0022-314X(69)90021-3.
[12] John E. Olson. A combinatorial problem on finite Abelian groups, II. Journal of Number
Theory, 1(2):195–199, 1969. doi:10.1016/0022-314X(69)90043-3.
14
```

---

## Page 15

```text
[13] Oleg Pikhurko. A note on the Turán function of even cycles. Proceedings of the American
Mathematical Society, 140(11):3687–3692, 2012. doi:10.1090/S0002-9939-2012-11274-2.
[14] Linlin Wang and Guoqing Wang. Zero-sum Ramsey numbers of forests, cycles and complete
bipartite graphs. arXiv preprint arXiv:2611.14160v2 [math.CO], 2026.
15
```
