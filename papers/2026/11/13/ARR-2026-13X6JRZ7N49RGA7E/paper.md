# Abelian Power-Anti-Power Ramsey Thresholds: Exact Christoffel Rigidity for 1-Balanced Words, Mirror-Christoffel Words, Multi-Letter Linear Collapse, and Prime Cubic Separation

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-13X6JRZ7N49RGA7E v1 [Mathematics] 28 Nov 2026
Abelian Power–Anti-Power Ramsey Thresholds:
Exact Christoffel Rigidity for 1-Balanced Words,
Mirror-Christoffel Words, Multi-Letter Linear
Collapse, and Prime Cubic Separation
Lluis Eriksson∗
November 28, 2026
Abstract
In combinatorics on words, an abelian r-power is a concatenation of r consecutive
blocks of equal length sharing the same Parikh vector, while an abelian k-anti-power is a
concatenation of k consecutive blocks of equal length whose Parikh vectors are pairwise
distinct. While Fici, Restivo, Silva, and Zamboni (2018) and Fleischer, Riasat, and Shal-
lit (2020) established the ordinary power–anti-power Ramsey function Nq (r, k) and proved
the linear binary law N2(r, 3) = 2r for r ≥ 9 (and computationally for r ≥ 6), the abelian
counterpart N ab q (r, k)—the least length forcing either an abelian r-power or an abelian
k-anti-power over a q-letter alphabet—has not previously been analyzed quantitatively.
We establish four main theorems revealing a sharp polynomial growth hierarchy, an
exact number-theoretic extremal classification, a non-balanced periodic obstruction family,
and a striking multi-letter alphabet collapse:
1. Exact 1-Balanced Ramsey Law and Complete rφ(r) Christoffel Rigidity
(Theorem 3.3): Let N bal 2 (r) be the least length forcing an abelian r-power in
every 1-balanced binary word. For every integer r ≥ 2, we prove by purely discrete
arguments (Pigeonhole modulo r, a Z/rZ Shift-Bijection Lemma, and a {u0u, u1u}
Balance Obstruction Lemma) that
N bal 2 (r) = r2,
and that the extremal 1-balanced binary words of length r2 − 1 avoiding abelian r-
powers are precisely the rφ(r) factors of length r2 −1 of the periodic Christoffel words
of rational slope p/r (1 ≤ p < r, gcd(p, r) = 1). Since every 1-balanced binary word
avoids abelian 3-anti-powers, N ab 2 (r, 3) ≥ r2, establishing a sharp linear-to-quadratic
separation against ordinary N2(r, 3) = 2r. Exhaustive search confirms N ab 2 (r, 3) = r2
with the exact same rφ(r) extremal words for all 2 ≤ r ≤ 7.
2. Mirror-Christoffel Non-1-Balanced Abelian-3-Anti-Power-Free Family
(Theorem 4.2): Whereas every infinite word avoiding ordinary 3-anti-powers is
ultimately periodic (Fici–Restivo–Silva–Zamboni 2018), the abelian-3-anti-power-
free binary language strictly extends beyond both periodic and 1-balanced (Stur-
mian/Christoffel) words. For every h ≥ 2 and every coprime 1 ≤ p < h, let 0πp,h1
be the lower Christoffel word of slope p/h with central palindrome πp,h. Via the
single-point prefix-sum perturbation identity SV (t) = ⌊tp/h⌋ − 1t≡h (mod 2h), we
prove that the period-2h Mirror-Christoffel word V ∞ p,h = (0πp,h0 · 1πp,h1)∞ is strictly
non-1-balanced (balance defect 2 at every odd multiple of h), avoids all abelian
∗Independent researcher; AIRR.SCIENCE (editor@airr.science). Authored with AI assistance (Google
Antigravity) for proof exploration, standalone Lean 4.36.0 formalization, zero-float integer verification, and
manuscript drafting.
1
```

---

## Page 2

```text
3-anti-powers at every block length m ≥ 1, and is 1-balanced at every length h ∤ m.
For odd r ≥ 5, truncating V ∞ (r−1)/2,r achieves length r2 − 2, one symbol short of the
Christoffel maximum.
3. Multi-Letter Linear Collapse and Unique Sporadic Ternary Exception
(Theorem 5.1): Let Lab ≥3(r, 3) be the maximum length of a word over an arbitrary
finite alphabet that uses at least 3 distinct symbols and avoids both abelian r-powers
and abelian 3-anti-powers. We prove Lab ≥3(2, 3) = 0, Lab ≥3(3, 3) = 9 (uniquely attained
up to symbol bijection by 011212110, exceeding the binary maximum 32 − 1 = 8),
Lab ≥3(4, 3) = 11, and for every r ≥ 5,
2r + 1 ≤ Lab ≥3(r, 3) ≤ 2r + 2,
with exact equality Lab ≥3(r, 3) = 2r +2 whenever r ⁄≡ 2 (mod 6) (and exact exhaustive
value Lab ≥3(8, 3) = 17). Consequently, for every alphabet size q ≥ 3 and every r ≥ 4,
adding extra letters cannot improve upon binary words: N ab q (r, 3) = N ab 2 (r, 3) ≥ r2,
whereas N ab q (3, 3) = 10 > 9 = N ab 2 (3, 3) is the unique sporadic alphabet jump.
4. Prime Cubic Separation for 2-Balanced and Abelian-4-Anti-Power-
Free Words (Theorem 6.3): For every prime p ≥ 5, set r = p − 1 and
Ur = (0r−11)r−10r−311 (period P = r2 − 1 = (r − 1)p, weight p). Using a periodic
sawtooth deviation δ(t) = (r − 1)S(t) − t ∈ [−(2r − 3), 0] and a five-line modular-
inverse obstruction modulo p, we prove that U ∞ r is 2-balanced (hence avoids all
abelian 4-anti-powers) and its length-(r3 − r − 1) prefix Wr avoids all abelian
r-powers. Hence N ab 2 (r, 4) ≥ N bal 2,2 (r) ≥ r3 − r for all primes p = r + 1 ≥ 5, and by
monotonicity and Bertrand’s postulate N ab 2 (r, 4) ≥ N bal 2,2 (r) = Ω(r3) for every r ≥ 4.
We also prove the exact parity obstruction at odd r ≥ 5, where U ∞ r contains an
abelian r-power of block length m = r − 2.
All four algebraic and combinatorial cores (61 declarations: 41 public theorems and
20 definitions; 0 sorry, 0 grind, 0 custom axioms under -DwarningAsError=true) are
machine-checked in standalone Mathlib-free Lean 4.36.0 (src/lean/AbelianRamseyCore
.lean), backed by exact zero-float integer verification (src/python/verify_abelian_ra
msey.py) up to r = 30 (length 26,969) and all primes p ≤ 97.
Keywords: abelian powers, abelian anti-powers, Ramsey theory on words, balanced words,
Sturmian and Christoffel words, Parikh vectors, Lean 4 formalization.
MSC 2020: 68R15, 05D10, 11B85.
1 Introduction
A central theme in combinatorics on words is the tension between order (repetitive patterns)
and disorder (anti-repetitive patterns). A k-power is a concatenation uk = uu · · · u of k consec-
utive identical nonempty blocks, whereas an anti-power of order k (k-anti-power), introduced
by Fici, Restivo, Silva, and Zamboni [3], is a concatenation u1u2 · · · uk of k consecutive pair-
wise distinct blocks of equal length. Fici et al. proved a Ramsey-type dichotomy: every infinite
word over a finite alphabet contains either powers of every order or anti-powers of every order,
so for every alphabet size q ≥ 2 and integers r, k ≥ 2 there exists a finite threshold Nq(r, k)—
the minimum length forcing every q-ary word to contain either an r-power or a k-anti-power.
Subsequently, Fleischer, Riasat, and Shallit [4] established sharp bounds on Nq(r, k), proving
in particular that for binary words and 3-anti-powers, N2(r, 3) = 2r for all r ≥ 9 (and in fact
for all r ≥ 6, with sporadic values N2(2, 3) = 4, N2(3, 3) = 9, N2(4, 3) = N2(5, 3) = 12).
In the abelian setting, equality of words is relaxed to equality of Parikh vectors (letter-
count tuples). Abelian powers date back to Erdős’s 1961 problem on avoiding abelian squares,
resolved over 4 letters by Keränen [5], while Dekking [1] showed that abelian cubes are avoid-
able over 3 letters and abelian 4-powers are avoidable over 2 letters. Richomme, Saari, and
2
```

---

## Page 3

```text
Zamboni [8] proved that every minimal subshift with bounded abelian complexity—in partic-
ular, every C-balanced infinite word—contains abelian r-powers for every r ≥ 1. Fici, Postic,
and Silva [2] introduced abelian k-anti-powers (concatenations of k consecutive equal-length
blocks with pairwise distinct Parikh vectors), proving that bounded abelian complexity forbids
arbitrarily large abelian anti-powers, that the Sierpiński word avoids abelian 11-anti-powers
despite unbounded abelian complexity, and that paperfolding words contain both abelian
powers and abelian anti-powers of every order.
Yet the quantitative Ramsey threshold for the simultaneous avoidance of abelian powers
and abelian anti-powers has remained unexplored.
Definition 1.1 (Abelian Power–Anti-Power and C-Balanced Ramsey Thresholds). For inte-
gers q, r, k ≥ 2, let N ab q (r, k) ∈ N ∪ {∞} denote the least integer N such that every word
w ∈ {0, 1, . . . , q − 1}N contains either an abelian r-power or an abelian k-anti-power (with
N ab q (r, k) = ∞ if arbitrarily long avoiding words exist). For integers C ≥ 1 and r ≥ 2,
let N bal 2,C (r) (abbreviated N bal 2 (r) when C = 1) denote the least integer N such that every
C-balanced binary word of length N contains an abelian r-power.
Since every C-balanced binary word has at most C + 1 distinct block weights at every
length m ≥ 1, it automatically avoids abelian (C + 2)-anti-powers. Hence for all C ≥ 1 and
r ≥ 2,
N ab 2 (r, C + 2) ≥ N bal 2,C (r), (1)
and by Richomme–Saari–Zamboni [8] (together with Kőnig’s lemma), N bal 2,C (r) is guaranteed
to be finite for every C ≥ 1 and r ≥ 2.
1.1 Overview of Main Results
This paper determines the exact quantitative behavior of N bal 2 (r), establishes the multi-letter
collapse of N ab q (r, 3), constructs an infinite family of non-1-balanced abelian-3-anti-power-free
periodic words, and proves a sharp polynomial jump from quadratic (k = 3) to cubic (k = 4):
• Linear-to-Quadratic Separation and Complete rφ(r) Christoffel Rigidity (Sec-
tion 3, Theorem 3.3): For every r ≥ 2, N bal 2 (r) = r2, and the extremal 1-balanced
binary words of length r2 − 1 avoiding abelian r-powers are precisely the rφ(r) length-
(r2 − 1) factors of the periodic Christoffel words of slope p/r with 1 ≤ p < r and
gcd(p, r) = 1. By (1), N ab 2 (r, 3) ≥ r2, squaring the ordinary linear law N2(r, 3) = 2r of [4].
Our proof is 100% discrete: Pigeonhole modulo r on S(0), S(r), . . . , S(r2) proves the up-
per bound in five lines, while a Z/rZ Shift-Bijection Lemma and a four-line {u0u, u1u}
Balance Obstruction Lemma force exact period-r Christoffel rigidity without invoking
real slopes or continuous Sturmian theory. Exhaustive search confirms N ab 2 (r, 3) = r2
with the identical rφ(r) extremal words for all 2 ≤ r ≤ 7.
• Mirror-Christoffel Non-1-Balanced Obstruction Family (Section 4, Theo-
rem 4.2): To clarify why unrestricted abelian-3-anti-power-free words are strictly richer
than both periodic words [3] and 1-balanced words [7, 6], we construct for every h ≥ 2
and coprime 1 ≤ p < h the period-2h Mirror-Christoffel word V ∞ p,h = (0πp,h0 · 1πp,h1)∞.
We prove that V ∞ p,h is strictly non-1-balanced (defect 2 at odd multiples of h), yet avoids
all abelian 3-anti-powers and remains 1-balanced at every length h ∤ m. For odd r ≥ 5,
its length-(r2 − 2) shift achieves non-1-balanced avoidance just one letter below the
Christoffel maximum r2 − 1.
• Multi-Letter Linear Collapse and Unique Sporadic Ternary Exception (Sec-
tion 5, Theorem 5.1): Over alphabets of size q ≥ 3, words that actually use ≥ 3
3
```

---

## Page 4

```text
Figure 1: Growth hierarchy of power–anti-power Ramsey thresholds. (a) In the k = 3
regime, ordinary N2(r, 3) = 2r (r ≥ 6) and multi-letter Lab ≥3(r, 3) + 1 ≤ 2r + 3 grow linearly,
whereas 1-balanced binary avoidance obeys the exact quadratic law N bal 2 (r) = r2; the unique
sporadic ternary exception 011212110 produces N ab q (3, 3) = 10 > 9. (b) Semilog comparison
up to r = 30 showing the jump from linear (N2(r, 3)) to quadratic (N bal 2 (r) = r2) to cubic
(N ab 2 (r, 4) ≥ N bal 2,2 (r) = Ω(r3), witnessed at every prime p = r + 1 ≥ 5 by Wp−1 of length
r3 − r − 1).
distinct letters cannot sustain quadratic length. We prove Lab ≥3(2, 3) = 0, Lab ≥3(3, 3) = 9
(uniquely attained up to symbol bijection by 011212110), Lab ≥3(4, 3) = 11, and 2r + 1 ≤
Lab ≥3(r, 3) ≤ 2r + 2 for every r ≥ 5 (with exact equality 2r + 2 for r ⁄≡ 2 (mod 6)). The
proof pairs a backward linear difference equation P (3m−1)−2P (2m−1)+P (m−1) = 0
preceding the first occurrence of a third symbol with a machine-checked base-14 rigidity
certificate, a three-line 1a0 killshot, and a four-case local (1100)∗ obstruction. As an
immediate corollary, N ab q (r, 3) = N ab 2 (r, 3) ≥ r2 for all q ≥ 3 and r ≥ 4, isolating r = 3
(N ab q (3, 3) = 10 > 9 = N ab 2 (3, 3)) as the unique sporadic alphabet jump.
• Prime Cubic Separation for k = 4 (Section 6, Theorem 6.3): Passing from 1-
balanced (k = 3) to 2-balanced (k = 4) breaks the quadratic barrier. For every prime
p ≥ 5 and r = p − 1, the period-(r2 − 1) word Ur = (0r−11)r−10r−311 is 2-balanced and
its length-(r3 − r − 1) prefix Wr avoids all abelian r-powers. The proof reduces abelian
r-powers to (r + 1)-term arithmetic progressions in the periodic sawtooth deviation
δ(t) = (r − 1)S(t) − t ∈ [−(2r − 3), 0], forcing step |∆| ∈ {0, 1}; ∆ = 0 dies on residue
classes modulo r − 1, while |∆| = 1 reduces via complementary pair sums modulo p to
a five-line modular-inverse contradiction. Monotonicity and Bertrand’s postulate yield
N ab 2 (r, 4) ≥ N bal 2,2 (r) = Ω(r3) for every r ≥ 4, while for odd r ≥ 5 we exhibit an explicit
abelian r-power of block length m = r − 2 explaining the exact parity threshold.
Figure 1 summarizes the resulting linear–quadratic–cubic growth hierarchy across ordinary,
multi-letter, 1-balanced, and 2-balanced regimes.
2 Preliminaries and Notation
Let Σq = {0, 1, . . . , q − 1} (q ≥ 2). A finite word w = w0w1 · · · wn−1 ∈ Σn q has length |w| = n.
For 0 ≤ i ≤ j ≤ n, w[i..j − 1] = wi · · · wj−1 denotes the factor of length j − i starting at index i.
4
```

---

## Page 5

```text
The Parikh vector of a factor u ∈ Σ∗ q is Ψ(u) = (|u|0, |u|1, . . . , |u|q−1) ∈ Nq, where |u|a counts
occurrences of letter a in u. Two words u, v are abelian equivalent (u ∼ab v) iff Ψ(u) = Ψ(v).
For a binary word w ∈ {0, 1}n, Parikh equivalence reduces to the scalar weight wt(u) = |u|1.
Defining the cumulative prefix sum
S(t) =
t−1∑
j=0
wj (0 ≤ t ≤ n),
we have S(0) = 0, S(t + 1) − S(t) ∈ {0, 1}, and the weight of the length-m block starting at i
is d(i, m) := S(i + m) − S(i). In these terms:
• w is C-balanced (C ≥ 1) if for every 1 ≤ m ≤ n and all 0 ≤ i, j ≤ n − m, |d(i, m) −
d(j, m)| ≤ C.
• w contains an abelian r-power if there exist m ≥ 1 and 0 ≤ i ≤ n − rm such that
d(i, m) = d(i + m, m) = · · · = d(i + (r − 1)m, m).
• w contains an abelian k-anti-power if there exist m ≥ 1 and 0 ≤ i ≤ n − km such that
the k weights d(i + jm, m) (0 ≤ j < k) are pairwise distinct.
Over a general alphabet Σq, the prefix Parikh vector P (t) = Ψ(w[0..t − 1]) ∈ Nq plays the
exact same role with block Parikh vectors P (i + (j + 1)m) − P (i + jm).
For coprime integers 1 ≤ p < r, the lower Christoffel word cp,r ∈ {0, 1}r of slope p/r is
defined by wt = ⌊(t + 1)p/r⌋ − ⌊tp/r⌋ (0 ≤ t < r), with prefix sum SC (t) = ⌊tp/r⌋. It is
classical [7, 6] that cp,r = 0πp,r1 for a unique central palindrome πp,r ∈ {0, 1}r−2, and that
every cyclic shift of c∞ p,r has prefix sum Sr,p,c(t) = ⌊(tp + c)/r⌋ − ⌊c/r⌋ for a unique residue
c ∈ {0, 1, . . . , r − 1}.
3 Exact 1-Balanced Abelian Power Ramsey Law and Christof-
fel Rigidity
In this section we prove our first main theorem completely from discrete first principles. We
begin with two elementary structural lemmas.
Lemma 3.1 (Z/rZ Shift-Bijection Lemma). Let r ≥ 2 and let ε : Z/rZ → {0, 1}. If the map
f : Z/rZ → Z/rZ given by f (x) = x + ε(x) (mod r) is injective, then ε is constant on Z/rZ.
Proof. Suppose ε(x) = 1 for some x ∈ Z/rZ and ε(y) = 0 for some y ∈ Z/rZ. Walking
clockwise along x, x + 1, x + 2, . . . , y (mod r), there must exist a first index z ∈ Z/rZ with
ε(z) = 1 and ε(z + 1) = 0. Then
f (z) = z + 1 ≡ (z + 1) + 0 = f (z + 1) (mod r),
contradicting injectivity of f since z ⁄≡ z + 1 (mod r). Hence ε is constant.
Lemma 3.2 ({u0u, u1u} Balance Obstruction Lemma). Let u ∈ {0, 1}L (L ≥ 2) contain at
least one 0 and at least one 1. Then the pair of words {u0u, u1u} is not jointly 1-balanced:
there exist equal-length factors x of u0u and y of u1u with | wt(y) − wt(x)| ≥ 2.
Proof. Write a = u0 and b = uL−1 for the first and last letters of u.
• Case 1: a ⁄= b. By 0 ↔ 1 symmetry, assume a = 0 and b = 1. Across the central junction,
u0u contains b0a = 100 (hence the length-2 factor x = 00 of weight 0), whereas u1u
contains b1a = 110 (hence the length-2 factor y = 11 of weight 2). Thus wt(y) − wt(x) =
2.
5
```

---

## Page 6

```text
• Case 2: a = b. By 0 ↔ 1 symmetry, assume a = b = 0. Since u contains at least one 1,
let t ≥ 1 be the number of leading 0’s of u (so u = 0t1 · · · ) and let s ≥ 1 be the number
of trailing 0’s of u (so u = · · · 10s). Across the junction of u0u sits 0s · 0 · 0t = 0s+t+1;
since t ≥ 1, we have s + t + 1 ≥ s + 2, so x = 0s+2 (length s + 2, weight 0) is a factor of
u0u. Meanwhile, ending at the central 1 of u1u sits y = 10s1 (length s + 2, weight 2).
Thus wt(y) − wt(x) = 2.
Theorem 3.3 (Exact 1-Balanced Ramsey Law and Complete Christoffel Uniqueness). For
every integer r ≥ 2:
1. (Exact Threshold) Every 1-balanced binary word of length r2 contains an abelian r-power,
and this is sharp: N bal 2 (r) = r2.
2. (Complete Extremal Classification) A 1-balanced binary word w ∈ {0, 1}r2−1 avoids
abelian r-powers if and only if w is a factor of length r2 − 1 of the periodic Christoffel
word c∞ p,r for some integer 1 ≤ p < r with gcd(p, r) = 1. In particular, there are exactly
rφ(r) extremal 1-balanced binary words of length r2 − 1.
3. (Quadratic Lower Bound for N ab 2 (r, 3)) Consequently, N ab 2 (r, 3) ≥ r2 for every r ≥ 2, es-
tablishing a sharp linear-to-quadratic separation against the ordinary threshold N2(r, 3) =
2r (r ≥ 6).
Proof. Step 1 (Upper bound N bal 2 (r) ≤ r2). Let w ∈ {0, 1}r2 be 1-balanced with prefix
sum S(0), S(1), . . . , S(r2). Consider the r + 1 integers
S(0), S(r), S(2r), . . . , S(r2) (mod r).
By the Pigeonhole Principle, there exist 0 ≤ a < b ≤ r with S(br) ≡ S(ar) (mod r). Set
m := b − a ∈ {1, 2, . . . , r} and i := ar. The factor w[ar..br − 1] has length rm and weight
S(br) − S(ar) = rd for some integer d ≥ 0. Partition w[ar..br − 1] into r consecutive m-blocks
with weights d0, d1, . . . , dr−1 satisfying ∑r−1 j=0 dj = rd. By 1-balancedness, all dj lie in {u, u+1}
for u = minj dj . Writing c = |{j : dj = u + 1}| ∈ {0, 1, . . . , r}, we have ru + c = rd, so r | c,
forcing c ∈ {0, r}; in either case d0 = d1 = · · · = dr−1 = d, giving an abelian r-power of block
length m.
Step 2 (Christoffel suﬀiciency at length r2 − 1). Fix 1 ≤ p < r with gcd(p, r) = 1 and
phase c ∈ {0, . . . , r −1}, and let w ∈ {0, 1}r2−1 have prefix sum S(t) = ⌊(tp+c)/r⌋−⌊c/r⌋. For
every m ≥ 1 and i ≥ 0, writing (i+m)p+c = (ip+c)+mp gives d(i, m) ∈ {⌊mp/r⌋, ⌊mp/r⌋+1},
so w is 1-balanced (and hence avoids all abelian 3-anti-powers). Suppose for contradiction
that w contains an abelian r-power of block length m ≥ 1 and common weight d. Since
rm ≤ |w| = r2 − 1, we have 1 ≤ m ≤ r − 1. On the other hand, the union of the r blocks has
length rm, so by period-r arithmetic its exact weight is
S(i + rm) − S(i) =
⌊ (i + rm)p + c
r
⌋
−
⌊ ip + c
r
⌋
= mp.
Hence rd = mp, so r | mp. Because gcd(p, r) = 1, this forces r | m, contradicting 1 ≤ m ≤ r−1.
Step 3 (Exact rφ(r) uniqueness at length r2 − 1). Let w ∈ {0, 1}r2−1 be 1-balanced and
avoid abelian r-powers. By the exact argument of Step 1, for every offset j ∈ {0, 1, . . . , r − 1},
the r prefix sums
Aj :=
(
S(j + kr) mod r
)r−1
k=0
must be pairwise distinct modulo r (otherwise a collision S(j + br) ≡ S(j + ar) (mod r)
produces an abelian r-power of block length b − a ∈ {1, . . . , r − 1}). Thus each Aj is a
bijection {0, . . . , r − 1} → Z/rZ.
6
```

---

## Page 7

```text
Now fix any j ∈ {0, 1, . . . , r−2}. For every k ∈ {0, . . . , r−1}, j +1+kr ≤ (r−1)+(r−1)r =
r2 − 1, so both Aj and Aj+1 are defined and satisfy
S(j + 1 + kr) = S(j + kr) + wj+kr (mod r), wj+kr ∈ {0, 1}.
Since k ↦→ S(j +kr) mod r is a bijection onto Z/rZ, defining ε(x) := wj+kr where x ≡ S(j +kr)
(mod r) produces an injective map x ↦→ x + ε(x) (mod r) on Z/rZ. By Lemma 3.1, ε is
constant: wj = wj+r = · · · = wj+(r−1)r for every 0 ≤ j ≤ r − 2.
Consequently, w decomposes as
w = u x1 u x2 · · · u xr−1 u
for a fixed word u ∈ {0, 1}r−1 and bits x1, . . . , xr−1 ∈ {0, 1}.
• If u = 0r−1, avoiding the abelian r-power 0r forces x1 = · · · = xr−1 = 1.
• If u = 1r−1, avoiding 1r forces x1 = · · · = xr−1 = 0.
• If u contains both 0 and 1, then by Lemma 3.2, w cannot contain both u0u and u1u, so
x1 = · · · = xr−1 = x is constant.
In all cases, w is the length-(r2 − 1) prefix of v∞ for the period-r word v = ux of weight
p := wt(v). Then S(kr) = kp for 0 ≤ k ≤ r − 1, so bijectivity of A0 onto Z/rZ holds if and
only if gcd(p, r) = 1 (in particular 1 ≤ p ≤ r − 1).
Finally, let v ∈ {0, 1}r have weight p with gcd(p, r) = 1, and assume v∞ is 1-balanced
(which is equivalent to w = (v∞)[0..r2 − 2] being 1-balanced, as every cyclic factor of v∞ of
length ≤ r occurs in v2 and r2 − 1 ≥ 2r for r ≥ 3, while r = 2 gives v ∈ {01, 10} directly).
Consider the periodic discrepancy D(t) := rS(t) − pt. Since gcd(p, r) = 1, the values D(t) ≡
−pt (mod r) are pairwise distinct across t ∈ {0, . . . , r − 1}, so D attains a unique minimum at
some t0 ∈ {0, . . . , r−1}. Shifting the origin to t0, we have r(S(t0 +s)−S(t0)) ≥ ps for all s ≥ 0,
so S(t0 + s) − S(t0) ≥ ⌈ps/r⌉. On the other hand, by 1-balancedness, S(t0 + s) − S(t0) cannot
exceed ⌊ps/r⌋ + 1 (indeed, if S(t0 + s) − S(t0) ≥ ⌊ps/r⌋ + 2 while the average weight of cyclic
s-factors is ps/r, some cyclic s-factor has weight ≤ ⌊ps/r⌋, violating 1-balancedness). For r ∤ s,
⌈ps/r⌉ = ⌊ps/r⌋+1, forcing S(t0 +s)−S(t0) = ⌈ps/r⌉, while for r | s period-r weight p directly
gives S(t0 + s) − S(t0) = ps/r = ⌈ps/r⌉. Hence S(t0 + s) − S(t0) = ⌈ps/r⌉ = ⌊(ps + r − 1)/r⌋
uniquely for every s ≥ 0, which identifies the shift of v∞ starting at t0 as the upper Christoffel
word 1πp,r0 (phase c = r − 1 of c∞ p,r)—equivalently, v is uniquely determined as a cyclic shift of
the lower Christoffel word cp,r = 0πp,r1, whose copy of cp,r begins at position (t0 + p−1) mod r
(where p−1 is the inverse of p modulo r, solving pk + r − 1 ≡ 0 (mod r)). Since v has primitive
period r (as gcd(p, r) = 1), all r cyclic shifts are distinct and distinct coprime weights p yield
disjoint orbits, giving exact count ∑ 1≤p<r,gcd(p,r)=1 r = rφ(r).
Table 1 displays our exhaustive DFS verification showing that for every 2 ≤ r ≤ 7, un-
restricted N ab 2 (r, 3) coincides identically with N bal 2 (r) = r2, and every single unrestricted
extremal binary word of length r2 − 1 is one of the rφ(r) primitive Christoffel factors (zero
non-Christoffel exceptions across all 2 ≤ r ≤ 7).
4 Mirror-Christoffel Words: Non-1-Balanced Avoidance of
Abelian 3-Anti-Powers
In the ordinary setting, Fici, Restivo, Silva, and Zamboni [3] proved that every infinite word
avoiding 3-anti-powers is ultimately periodic. In the abelian setting, every Sturmian word
avoids abelian 3-anti-powers (showing that aperiodic avoidance is abundant). One might
7
```

---

## Page 8

```text
Table 1: Exhaustive exact comparison of ordinary N2(r, 3) [4], unrestricted binary abelian
N ab 2 (r, 3), exact 1-balanced N bal 2 (r) = r2 (Theorem 3.3), extremal count rφ(r), and multi-letter
Lab ≥3(r, 3) (Theorem 5.1). All values for 2 ≤ r ≤ 7 are verified by complete DFS exhaustion.
r N2(r, 3) N ab 2 (r, 3) N bal 2 (r) Count rφ(r) Lab ≥3(r, 3) Sample binary extremal word
2 4 4 4 2 = 2·1 0 010
3 9 9 9 6 = 3·2 9 00100100
4 12 16 16 8 = 4·2 11 000100010001000
5 12 25 25 20 = 5·4 12 (00001)40000
6 12 36 36 12 = 6·2 14 (000001)500000
7 14 49 49 42 = 7·6 16 (0000001)6000000
8 16 ≥ 64 64 32 = 8·4 17 (00000001)70000000
naturally conjecture that every binary word avoiding abelian 3-anti-powers must be 1-balanced
(or close to Sturmian). In fact, this fails systematically: we discover an infinite two-parameter
family of non-1-balanced periodic binary words that avoid abelian 3-anti-powers at every block
length and approach the r2 − 1 Ramsey barrier within a single letter.
Definition 4.1 (Mirror-Christoffel Word). For any integer h ≥ 2 and coprime 1 ≤ p < h, let
cp,h = 0πp,h1 be the lower Christoffel word of slope p/h (with central palindrome πp,h of length
h − 2). The Mirror-Christoffel word Vp,h ∈ {0, 1}2h is obtained from c2 p,h = (0πp,h1)(0πp,h1)
by swapping the single central adjacent pair 10 ↦→ 01:
Vp,h := (0 πp,h 0) · (1 πp,h 1).
For example, h = 2, p = 1 yields V1,2 = 0011; h = 5, p = 2 yields V2,5 = 0010010101; and
h = 7, p = 3 yields V3,7 = 00101001010101.
Theorem 4.2 (Mirror-Christoffel Non-1-Balanced Family). For every h ≥ 2 and every 1 ≤
p < h with gcd(p, h) = 1, let SV (t) denote the prefix sum of the infinite periodic word V ∞ p,h.
Then:
1. (Single-Point Perturbation Identity) For every t ≥ 0,
SV (t) =
⌊ tp
h
⌋
− 1t≡h (mod 2h). (2)
2. (Strictly Non-1-Balanced) At block length h, V ∞ p,h attains block weights p − 1 (on 0πp,h0,
starting at t = 0) and p + 1 (on 1πp,h1, starting at t = h), so V ∞ p,h has balance defect 2
at every odd multiple of h.
3. (Complete Abelian-3-Anti-Power Avoidance) V ∞ p,h is 1-balanced at every length m ≥ 1
with h ∤ m, and avoids all abelian 3-anti-powers at every block length m ≥ 1.
4. (Near-Extremal Truncation) For every odd r ≥ 5 and p = (r − 1)/2, the length-(r2 − 2)
factor V ∞ p,r [1..r2 − 2] is strictly non-1-balanced (defect 2 at m = r) yet avoids both abelian
3-anti-powers and abelian r-powers.
Proof. (1) The periodic Christoffel word c∞ p,h has prefix sum SC (t) = ⌊tp/h⌋, with cp,h[h−1] = 1
and cp,h[h] = 0. Swapping the adjacent pair (1, 0) ↦→ (0, 1) at positions (2kh + h − 1, 2kh + h)
reduces the cumulative sum by 1 at t = 2kh + h and leaves every other index t ⁄≡ h (mod 2h)
unchanged, establishing (2).
8
```

---

## Page 9

```text
(2) Directly from (2), for any odd multiple m = (2q + 1)h (q ≥ 0), SV (i + m) − SV (i) =
(2q + 1)p + 1i≡h (mod 2h) − 1i+h≡h (mod 2h) ∈ {(2q + 1)p − 1, (2q + 1)p, (2q + 1)p + 1}, attaining
(2q + 1)p − 1 at i = 0 (on 0πp,h0 when q = 0) and (2q + 1)p + 1 at i = h (on 1πp,h1 when
q = 0), giving exact balance defect 2 at every odd multiple of h.
(3) Fix any starting index i ≥ 0 and block length m ≥ 1, and set a := ⌊mp/h⌋.
• Case 1: h ∤ m. Since gcd(p, h) = 1, h ∤ mp, so mp/h /∈ Z and ⌈mp/h⌉ = a + 1. Moreover,
i and i + m cannot both be ≡ h (mod 2h) (otherwise h | m). If neither is ≡ h (mod 2h),
then dV (i, m) = dC (i, m) ∈ {a, a + 1}. If i ≡ h (mod 2h), then h | i, so SC (i) = ip/h
is exact and dC (i, m) = ⌊(i + m)p/h⌋ − ip/h = ⌊mp/h⌋ = a; hence reducing SC (i) by
1 raises dV (i, m) from a to a + 1 ∈ {a, a + 1}. Symmetrically, if i + m ≡ h (mod 2h),
then h | (i + m) and h ∤ mp, so dC (i, m) = (i + m)p/h − ⌊ip/h⌋ = ⌈mp/h⌉ = a + 1;
hence reducing SC (i + m) by 1 lowers dV (i, m) from a + 1 to a ∈ {a, a + 1}. Thus every
m-block weight of V ∞ p,h lies in {a, a + 1}, proving both 1-balancedness at length m and
absence of abelian 3-anti-powers of block length m.
• Case 2: h | m. Write m = qh. Then 2m = 2qh is a multiple of the period 2h, so by (2),
SV (t + 2m) = SV (t) + 2qp for every t ≥ 0. Consequently, the first and third of any three
consecutive m-blocks have identical weight:
dV (i + 2m, m) = SV (i + 3m) − SV (i + 2m) = SV (i + m) − SV (i) = dV (i, m).
Hence no three consecutive m-blocks can have pairwise distinct weights.
(4) Let r = 2p + 1 ≥ 5 be odd. Since V ∞ p,r avoids all abelian 3-anti-powers, so does its factor
W := V ∞ p,r [1..r2 − 2] of length r2 − 2. At block length m = r, W contains V ∞ p,r [r..2r − 1] = 1πp,r1
(weight p + 1) and V ∞ p,r [2r..3r − 1] = 0πp,r0 (weight p − 1, since 3r − 1 ≤ r2 − 2 for all r ≥ 4),
so W has balance defect 2. Finally, suppose W contains an abelian r-power of block length
m ≥ 1 starting at some index i ∈ [1, r2 − 1 − rm] (in V ∞ p,r -coordinates). Since rm ≤ r2 − 2,
we have 1 ≤ m ≤ r − 1, hence r ∤ m. By (2) and the fact that r is odd, the total weight of r
consecutive m-blocks starting at i is
SV (i + rm) − SV (i) = mp − 1i+rm≡r (mod 2r) + 1i≡r (mod 2r).
Let ϵ := 1i≡r (mod 2r) − 1i+rm≡r (mod 2r) ∈ {−1, 0, +1}. If r consecutive m-blocks have equal
weight d, then rd = mp + ϵ. Because r = 2p + 1 and 1 ≤ m ≤ r − 1:
• If ϵ = 0: r | mp, impossible since gcd(p, r) = 1 and 1 ≤ m ≤ r − 1.
• If ϵ = ±1: then mp ≡ ∓1 (mod r). Since 2p ≡ −1 (mod r), we have p−1 ≡ −2 (mod r),
forcing m ≡ ±2 (mod r). For ϵ = +1 this gives m = 2 with i ≡ r (mod 2r); however,
then i + 2r ≡ r (mod 2r) as well, forcing ϵ = 1 − 1 = 0, contradiction. For ϵ = −1 this
gives m = r − 2 with i + r(r − 2) ≡ r (mod 2r); since r(r − 2) = r2 − 2r ≡ r (mod 2r) (as
r is odd), we obtain i ≡ 0 (mod 2r). Because W begins at index 1, i = 0 is excluded, so
i ≥ 2r and the r-power would end at i + r(r − 2) ≥ 2r + r2 − 2r = r2 > r2 − 1, exceeding
the length of W .
Therefore W avoids all abelian r-powers as well.
Figure 2 illustrates both the totient landscape rφ(r) of Theorem 3.3 and the single-point
perturbation mechanism (2) of Theorem 4.2. Our exact enumeration of primitive periodic
binary words of periods 1 ≤ P ≤ 16 reveals that every odd-period abelian-3-anti-power-
free periodic word is 1-balanced, and for every even period P = 2h (h ≥ 4, 2h ≤ 16), the
non-1-balanced primitive periodic words avoiding abelian 3-anti-powers are precisely the φ(h)
Mirror-Christoffel words Vp,h (with only the period-6 inflated pair 000011, 001111 occurring
additionally at h = 3).
9
```

---

## Page 10

```text
Figure 2: Christoffel extremal multiplicity and Mirror-Christoffel perturbation.
(a) Exact extremal 1-balanced word count rφ(r) for 2 ≤ r ≤ 20 (prime orders in green attain
the upper envelope r(r − 1)). (b) Cumulative 1-count SC (t) = ⌊3t/7⌋ vs. Mirror-Christoffel
SV (t) for h = 7, p = 3: a single-point drop at t = 7 creates balance defect 2 at m = 7 while
preserving 1-balancedness at every 7 ∤ m and complete abelian-3-anti-power avoidance.
5 Multi-Letter Linear Collapse and the Unique Sporadic
Ternary Exception
We now pass from binary words to arbitrary finite alphabets Σq (q ≥ 3). Let Lab ≥3(r, 3) denote
the maximum length of a word over an arbitrary finite alphabet that contains at least 3 distinct
symbols and avoids both abelian r-powers and abelian 3-anti-powers.
Theorem 5.1 (Multi-Letter Linear Collapse and Complete q-ary Alphabet Collapse). For
every integer r ≥ 2:
1. Lab ≥3(2, 3) = 0;
2. Lab ≥3(3, 3) = 9, uniquely attained up to symbol bijection by the palindrome 011212110;
3. Lab ≥3(4, 3) = 11 (attained by 01110101002 and 01121212221);
4. For every integer r ≥ 5,
2r + 1 ≤ Lab ≥3(r, 3) ≤ 2r + 2,
with exact equality Lab ≥3(r, 3) = 2r + 2 whenever r ⁄≡ 2 (mod 6) (realized by 0 ·
((1122)∞[0..2r − 1]) · 0), and Lab ≥3(8, 3) = 17 = 2 · 8 + 1 by exhaustive verification.
Consequently, for every alphabet size q ≥ 3 and every r ≥ 2,
N ab q (2, 3) = N ab 2 (2, 3) = 4, N ab q (3, 3) = 10 > 9 = N ab 2 (3, 3),
N ab q (r, 3) = N ab 2 (r, 3) ≥ r2 (∀ r ≥ 4).
Proof. Part A (Finite small-r values and lower bounds for r ≥ 5). For r = 2, 3, 4,
complete DFS exhaustion over canonical words on an unbounded alphabet (introducing new
symbols in increasing order, always testing a fresh symbol and pruning immediately whenever
an abelian r-power or abelian 3-anti-power appears; verified in verify_abelian_ramsey.py,
where at most 4 distinct symbols are ever realized) yields Lab ≥3(2, 3) = 0 (9 nodes), Lab ≥3(3, 3) = 9
10
```

---

## Page 11

```text
with unique canonical witness 011212110 (168 nodes; also machine-checked in Lean 4 as
sporadic_ternary_r3_cert), and Lab ≥3(4, 3) = 11 (931 nodes).
For r ≥ 5, let Mr := (1122)∞[0..2r − 1] be the length-2r prefix of (1122)∞. Note that
Mr avoids abelian r-powers (its 2-blocks starting at odd indices alternate 12, 21 of length
2r − 2 < 2r; starting at even indices they alternate 11, 22; and for any m ≥ 3, rm > 2r + 2 for
r ≥ 5). Moreover, adjoining one or two flanking 0’s cannot create an abelian r-power (since
r ≥ 5 > 2, any r consecutive blocks touching a flanking 0 would include a block with |B|0 ≥ 1
alongside at least r −2 ≥ 3 blocks with |B|0 = 0). Prepending 0 yields 0Mr of length 2r +1. In
0Mr, any three consecutive m-blocks B1, B2, B3 either lie entirely in Mr (which is V ∞ 1,2-periodic
and hence abelian-3-anti-power-free by Theorem 4.2) or have B1 starting at 0. In the latter
case B2, B3 lie inside Mr; since Mr is 1-indexed from position 1 as (1122)∞, for every m ≥ 1
the blocks Mr[m − 1..2m − 2] and Mr[2m − 1..3m − 2] have identical Parikh vectors! Indeed,
letting Q(k) = |Mr[0..k − 1]|1, one checks directly on period 4 (Q(4q + s) = 2q + min(s, 2))
that
Q(3m − 1) − 2Q(2m − 1) + Q(m − 1) = 0 (∀m ≥ 1),
so Ψ(B2) = Ψ(B3), preventing any abelian 3-anti-power! Thus 0Mr (length 2r + 1) is valid
for every r ≥ 5.
When r ⁄≡ 2 (mod 6), appending a second 0 yields 0Mr0 of length 2r + 2: the only new
triples of consecutive m-blocks have B3 ending at the right 0. If B1 does not start at the left 0,
reversal symmetry gives Ψ(B1) = Ψ(B2) (since Mr is a palindrome when r is odd, or satisfies
the 1 ↔ 2 reversed identity when r is even). If B1 starts at the left 0 AND B3 ends at the
right 0, then 3m = 2r + 2, forcing r ≡ 2 (mod 3). When r ≡ 5 (mod 6), m = (2r + 2)/3 ≡ 0
(mod 4), so both B1 = 0 · Mr[0..m − 2] and B3 = Mr[2m − 1..3m − 3] · 0 contain the exact same
counts of 0, 1, 2 (specifically (1, m 2 , m 2 − 1)), giving Ψ(B1) = Ψ(B3)! Thus 0Mr0 is valid for all
r ≥ 5 with r ⁄≡ 2 (mod 6), proving Lab ≥3(r, 3) ≥ 2r + 2 for r ⁄≡ 2 (mod 6) and Lab ≥3(r, 3) ≥ 2r + 1
for all r ≥ 5.
Part B (Backward Rigidity Equation and Upper Bound Lab ≥3(r, 3) ≤ 2r + 2). Let w
be any word over an arbitrary alphabet using ≥ 3 distinct symbols that avoids both abelian
r-powers and abelian 3-anti-powers (r ≥ 5).
Step 1 (Short binary factors). Exhaustive DFS over all canonical words on an unbounded
alphabet avoiding abelian 3-anti-powers and containing no factor of length 15 on ≤ 2 symbols
terminates completely in 4,616 nodes (verify_abelian_ramsey.py, observing at most 4
distinct symbols) with maximum length 16 ≤ 2r + 2 (for all r ≥ 7; and for r = 5, 6 we already
have exact unbounded-alphabet exhaustive values Lab ≥3(5, 3) = 12, Lab ≥3(6, 3) = 14). Thus for
r ≥ 7, if |w| > 16, then w contains a factor of length 15 over ≤ 2 symbols. Extending any
unary factor to its maximal run and adjoining one adjacent distinct symbol (which must exist
since w uses ≥ 3 symbols), we obtain a maximal factor B = w[a..b] of length t = |B| ≥ 15
over some 2-letter subalphabet, say {0, 1}, that contains both 0 and 1.
Step 2 (Backward functional equation). Since w uses ≥ 3 symbols, at least one neighbor of
B exists and lies outside {0, 1}; by reversal symmetry, assume b < |w| − 1 and wb+1 = 2. Read
B backwards from 2: uk := wb+1−k ∈ {0, 1} for 1 ≤ k ≤ t, with u1 = 1 w.l.o.g., and cumulative
sum P (k) = ∑k j=1 uj . For every 1 ≤ m ≤ ⌊(t + 1)/3⌋, consider the three consecutive m-blocks
ending at b + 1: B3 contains 2 (|B3|2 = 1), whereas B1, B2 ⊆ B have |B1|2 = |B2|2 = 0.
Avoiding abelian 3-anti-powers forces Ψ(B1) = Ψ(B2), i.e.,
P (3m − 1) − 2P (2m − 1) + P (m − 1) = 0
(
∀ 1 ≤ m ≤ ⌊(t + 1)/3⌋
)
. (3)
Exhaustive machine-checked search in Lean 4.36.0 (backward_eq_base14_cert) proves that
among all binary prefixes u1 · · · u14 (u1 = 1) avoiding abelian 3-anti-powers and obeying (3),
only two prefixes survive to length 14:
u[1..14] = 114 or u[1..14] = (1100)311.
11
```

---

## Page 12

```text
Step 3 (Case u[1..14] = 114: Three-Line 1a0 Killshot). Let a ≥ 14 be the run length of
1’s preceding 2; since w avoids 1r, we have a ≤ r − 1. Because B contains both 0 and 1, we
have t > a and ua+1 = 0, so w contains the factor 01a2. Set m := ⌊(a + 4)/3⌋ (verified for all
a ≥ 3 in Lean 4 as killshot_run_1a0). Then 2m − 1 ≤ a and 2m ≤ a + 1 ≤ 3m − 1 ≤ a + 3.
Hence if t ≥ 3m − 1, block B2 = u[m..2m − 1] lies completely inside 1a (wt(B2) = m), whereas
B1 = u[2m..3m − 1] contains ua+1 = 0 (wt(B1) ≤ m − 1 < m), contradicting (3)! Therefore
t ≤ 3m − 2 ≤ a + 2 ≤ r + 1, so at most one symbol x ∈ {0, 1} can sit to the left of 0 inside
B. Moreover, no symbol z /∈ {0, 1} can immediately precede 0 (else z|0|1 is a length-1 3-anti-
power), and if one symbol x ∈ {0, 1} precedes 0, no external symbol z /∈ {0, 1} can precede
x either: for x = 1, z|1|0 is a length-1 3-anti-power, while for x = 0, z0|01|11 is a length-2
abelian 3-anti-power (|z0|z = 1 while |01|z = |11|z = 0 and |01|0 = 1 ⁄= 0 = |11|0). Thus at
most one symbol total can precede 0 in w. Applying the exact same argument in the forward
direction across 01a2 (swapping 0 ↔ 2, ruling out 1|2|x′, 2|1|y′, and 11|12|2y′ outside {1, 2}
and applying the forward 1a2 killshot inside {1, 2}) shows at most one symbol total can follow
2 in w. Hence |w| ≤ (a + 2) + 2 = a + 4 ≤ r + 3 ≤ 2r + 2 for all r ≥ 5.
Step 4 (Case u[1..14] = (1100)311: Local Deviation Wall and Boundary Walls). Suppose
u[1..k − 1] agrees with (1100)∞ for k ≥ 15 and uk deviates from (1100)∞. As machine-checked
in Lean 4 (local_deviation_1100_kills):
• If k ≡ 0 (mod 4), u[k − 5..k] = 001101 has m = 2 weights (0, 2, 1) (immediate 3-anti-
power);
• If k ≡ 2 (mod 4), u[k − 5..k] = 110010 has m = 2 weights (2, 0, 1) (immediate 3-anti-
power);
• If k ≡ 1 (mod 4), u[k − 8..k] = 110011000, and appending either 0 or 1 creates an
m ∈ {2, 3} abelian 3-anti-power (11|00|01 or 100|110|000);
• If k ≡ 3 (mod 4), symmetrically u[k − 8..k] = 001100111 dies on both extensions 0 and
1.
Thus u matches (1100)∞ up to at most one final deviation bit ut! If t ≥ 2r +2, then u[2..2r +1]
is pure (1100)∞ shifted by 1, forming r consecutive length-2 blocks 10|01|10|01|... all of
weight 1—an abelian r-power! Hence t ≤ 2r + 1. Moreover, to the right of 2, the suﬀix of B
ends in 00112 (reversing u1u2u3u4 = 1100), and for every symbol x (Lean 4: ext_22110_ap3,
under the 0 ↔ 2 label swap), the three length-2 blocks 00 | 11 | 2x have pairwise distinct
Parikh vectors! Thus zero symbols can follow 2 on the right. On the left of B: if u has a
final deviation bit ut at t ≡ 1 or 3 (mod 4) (so B begins with 00011 or 11100), prepending
any external symbol z /∈ {0, 1} creates an immediate m = 2 abelian 3-anti-power (z0|00|11
or z1|11|00), allowing zero symbols left of B. If u has no deviation bit, then avoiding the
length-2 abelian r-power inside B forces t ≤ 2r: when t is even, B begins with 0011 or 1100,
so the reversed right-boundary wall (xz|00|11 or xz|11|00) allows at most one symbol left of
B; when t is odd, B begins with 10 or 01, so prepending even one external symbol z /∈ {0, 1}
creates an immediate length-1 3-anti-power (z|1|0 or z|0|1), allowing zero symbols left of B.
Combining both cases gives |w| ≤ max((2r + 1) + 1, 1 + 2r + 1) = 2r + 2.
Finally, since 2r + 2 < r2 − 1 for every r ≥ 4 (check r = 4: Lab ≥3(4, 3) = 11 < 15 = 42 − 1;
for r ≥ 5: 2r + 2 ≤ r2 − 1 ⇐⇒ (r − 1)2 ≥ 4, always true!), no word using ≥ 3 letters can
attain or exceed the binary lower bound r2 − 1. Therefore N ab q (r, 3) = N ab 2 (r, 3) for all q ≥ 3
and r ≥ 4, while at r = 3, N ab q (3, 3) = max(9, 9 + 1) = 10 > 9 = N ab 2 (3, 3).
12
```

---

## Page 13

```text
6 Prime Cubic Separation for 2-Balanced and Abelian-4-Anti-
Power-Free Words
We now show that relaxing 1-balancedness (k = 3) to 2-balancedness (k = 4) triggers a sharp
polynomial jump from quadratic (r2) to cubic (Ω(r3)).
Definition 6.1 (The 2-Balanced Prime Cubic Family Ur and Wr). For every integer r ≥ 4,
define the binary word
Ur :=
(
0r−11 )r−1 0r−3 1 1
of period P := |Ur| = r(r − 1) + (r − 1) = r2 − 1 = (r − 1)(r + 1) and weight W := wt(Ur) =
(r − 1) + 2 = r + 1, and let Wr := U ∞ r [0..rP − 2] be its prefix of length rP − 1 = r3 − r − 1.
Note that the asymptotic density of 1’s in U ∞ r is W/P = (r +1)/((r −1)(r +1)) = 1/(r −1).
We first establish our key number-theoretic lemma.
Lemma 6.2 (Five-Line Prime Modular Obstruction). Let p ≥ 5 be a prime and let d′ ∈
{1, 2, . . . , p − 1}. Then there exists t ∈ {1, 2, . . . , (p − 1)/2} such that
(td′ mod p) < t + 2.
Proof. Suppose for contradiction that (td′ mod p) ≥ t + 2 for every t ∈ {1, . . . , m}, where
m := (p − 1)/2 ≥ 2. Since (td′ mod p) ≤ p − 1, subtracting t does not wrap modulo p:
2 ≤
(
(d′ − 1)t mod p ) = (td′ mod p) − t ≤ p − 1 − t ≤ p − 2 (∀ 1 ≤ t ≤ m).
Set c := (d′ − 1) mod p. Taking t = 1 gives c ≥ 2, so 1 ≤ c ≤ p − 1. Since p is prime, c has a
multiplicative inverse u ∈ {1, . . . , p − 1} with cu ≡ 1 (mod p).
• If u ≤ m, then (cu mod p) = 1 < 2, contradiction.
• If u ≥ m + 1, then s := p − u ∈ {1, . . . , m} satisfies (cs mod p) = (−1 mod p) = p − 1 >
p − 2, contradiction.
Theorem 6.3 (Prime Cubic Separation and Exact Parity Obstruction). For every integer
r ≥ 4:
1. (2-Balancedness for All r ≥ 4) The infinite periodic word U ∞ r is 2-balanced (with exact
balance defect 2), and hence Wr avoids all abelian 4-anti-powers.
2. (Prime Cubic Avoidance) Whenever p := r + 1 ≥ 5 is prime, the length-(r3 − r − 1) word
Wr avoids all abelian r-powers. Consequently,
N ab 2 (r, 4) ≥ N bal 2,2 (r) ≥ r3 − r (∀ prime p = r + 1 ≥ 5),
and by monotonicity in r and Bertrand’s postulate,
N ab 2 (r, 4) ≥ N bal 2,2 (r) ≥ 1 8 r3 − O(r2) = Ω(r3) (∀ r ≥ 4).
3. (Exact Odd-r Parity Obstruction) For every odd integer r = 2a + 1 ≥ 5, the periodic
word U ∞ r contains an abelian r-power of block length m = r − 2 and common weight
d = 1 starting at i = (r − 1)(r + 2)/2 = a(2a + 3) (lying inside Wr).
13
```

---

## Page 14

```text
Proof. Part (1): U ∞ r is 2-balanced. Within one period Ur of length P = r2 − 1, the r + 1
positions of the 1’s are r − 1, 2r − 1, . . . , (r − 1)r − 1, r2 − 3, r2 − 2, so the cyclic gaps between
consecutive 1’s are
r, r, . . . , r| {z }
r−1 times
, r − 2, 1.
For any 1 ≤ t ≤ r, the maximum sum of t consecutive cyclic gaps is max -sum(t) = tr (for
1 ≤ t ≤ r − 1) and P − 1 (for t = r), while the minimum sum of t consecutive cyclic gaps is
min -sum(1) = 1 and min -sum(t) = 1 + (r − 2) + (t − 2)r = (t − 1)r − 1 for 2 ≤ t ≤ r.
Suppose for contradiction that some length 1 ≤ m < P admits a factor of weight ≤ k and
another factor of weight ≥ k + 3 (k ≥ 0). A factor of length m containing k + 3 ones must span
k+2 ≥ 2 consecutive gaps between its first and last 1, so m−1 ≥ min -sum(k+2) = (k+1)r−1,
giving m ≥ (k + 1)r. On the other hand, a factor of length m containing ≤ k ones lies strictly
between two 1’s separated by at most k + 1 gaps, so m ≤ max -sum(k + 1) − 1. If k + 1 ≤ r − 1,
then max -sum(k + 1) − 1 = (k + 1)r − 1 < (k + 1)r ≤ m, contradiction. If k + 1 ≥ r, then
k + 3 ≥ r + 2 > W = r + 1, impossible for m < P . Thus U ∞ r is 2-balanced (and defect 2 is
realized by 00 vs. 11 at m = 2).
Part (2): Zero abelian r-powers in Wr when p = r + 1 ≥ 5 is prime. Assume
p = r + 1 ≥ 5 is prime (hence r is even), and suppose for contradiction that Wr contains an
abelian r-power of block length m ≥ 1 and common weight d ≥ 0 starting at i ≥ 0. Since
|Wr| = rP − 1, we have 1 ≤ m ≤ P − 1. Define the periodic linear-deviation function
δ(t) := (r − 1)S(t) − t (t ≥ 0),
where S(t) is the prefix sum of U ∞ r . Since S(t + P ) = S(t) + p and P = (r − 1)p, δ is strictly
periodic with period P . Explicitly, on [0, P ):
• For t = kr+s with 0 ≤ k ≤ r−2 and 0 ≤ s ≤ r−1: S(t) = k, so δ(t) = (r−1)k−(kr+s) =
−(k + s) ∈ [−(2r − 3), 0].
• For t = (r − 1)r + s with 0 ≤ s ≤ r − 3: S(t) = r − 1, so δ(t) = (r − 1)2 − (r(r − 1) + s) =
−(r − 1) − s ∈ [−(2r − 4), −(r − 1)].
• For t = P − 1: S(P − 1) = r, so δ(P − 1) = r(r − 1) − (r2 − 2) = −(r − 2).
In particular, δ(t) ∈ [−(2r−3), 0] for all t ≥ 0 (total span 2r−3). Writing ∆ := (r−1)d−m ∈ Z,
the abelian r-power equations S(i + jm) − S(i + (j − 1)m) = d (1 ≤ j ≤ r) transform into an
(r + 1)-term arithmetic progression:
δ(i + jm) = δ(i) + j∆ (j = 0, 1, . . . , r). (4)
Since all r + 1 terms lie inside [−(2r − 3), 0], we have r|∆| ≤ 2r − 3 < 2r, forcing |∆| ∈ {0, 1}.
Case A: ∆ = 0, i.e., m = (r − 1)d. Since 1 ≤ m < P = (r − 1)p, we have 1 ≤ d ≤ p − 1.
Because p is prime, gcd(d, p) = 1, so the p = r + 1 indices tj := (i + j(r − 1)d) mod P
(j = 0, . . . , r) exhaust the entire residue class {t ∈ [0, P ) : t ≡ c (mod r − 1)}, where c :=
i mod (r − 1) ∈ {0, . . . , r − 2}. By (4), δ must be constant on this residue class. Yet for
c = 0, δ(0) = 0 ⁄= −(r − 1) = δ(r − 1), while for 1 ≤ c ≤ r − 2, setting t′ := cr + (r − 1) =
(c + 1)(r − 1) + c < (r − 1)r < P gives t′ ≡ c (mod r − 1) and δ(t′) = −c − (r − 1) ⁄= −c = δ(c)
(verified in Lean 4 as Ur_delta_caseA_nonconst). Contradiction!
Case B: |∆| = 1. By reversing the progression j ↦→ r − j and replacing (m, d) by (P −
m, p − d) if necessary, we may assume ∆ = +1, so m = (r − 1)d − 1. Here d = 0 is impossible
(m = −1), and d = p yields m = P − 1, where S(i + P − 1) − S(i) = p − wi−1 equals p only
when wi−1 = 0; hence r consecutive (P − 1)-blocks of weight p would force r consecutive 0’s
14
```

---

## Page 15

```text
in U ∞ r (wrapping backwards in steps of −1), contradicting that the maximum 0-run in U ∞ r is
r − 1. Thus 1 ≤ d ≤ p − 1 = r.
Write every position t ∈ [0, P ) uniquely in residue coordinates t = q(r − 1) + c with q ∈
{0, 1, . . . , r} (viewed in Z/pZ) and c ∈ {0, 1, . . . , r − 2}. From the explicit formula for δ above
(observing that kr+s = k(r−1)+(k+s)), on every residue class c, δ(q(r−1)+c) takes only two
values: the HIGH value −c ∈ [−(r −2), 0] or the LOW value −c−(r −1) ∈ [−(2r −3), −(r −1)].
Specifically:
• For 0 ≤ c ≤ r − 3: δ is HIGH iff q ∈ [0, c], and LOW iff q ∈ [c + 1, r].
• For c = r − 2: δ is LOW iff q = r − 1, and HIGH for all q ∈ Z/pZ \ {r − 1}.
Now examine the (r + 1)-term progression δ(tj ) = v + j (0 ≤ j ≤ r) where tj = qj (r − 1) + cj ≡
i + jm (mod P ). Since −(2r − 3) ≤ v and v + r ≤ 0, we can write v = −(r − 1) − a with
1 ≤ a ≤ r − 2. Then:
• For j = 0, 1, . . . , a: δ(tj ) = −(r − 1) − (a − j) is LOW with cj = a − j;
• For j = a + 1, . . . , r: δ(tj ) = −(r − 2) + (j − a − 1) is HIGH with cj = r − 1 + a − j.
At each step tj+1 ≡ tj + (r − 1)d − 1 (mod P ): when cj ≥ 1 (j ⁄= a), we have cj+1 = cj − 1
and qj+1 ≡ qj + d (mod p); at the unique wrap j = a (ca = 0 → ca+1 = r − 2), we have
qa+1 ≡ qa + d − 1 (mod p). Define xj := (q0 + jd) mod p for 0 ≤ j ≤ r. Since p is prime and
1 ≤ d ≤ p − 1, (x0, . . . , xr) is a permutation of {0, 1, . . . , r}. Moreover:
• For 0 ≤ j ≤ a, qj = xj ∈ [a − j + 1, r] (in particular xj ≥ 1);
• For a + 2 ≤ j ≤ r, qj = (xj − 1) mod p ∈ [0, r − 1 + a − j], which is equivalent to
xj ∈ [1, r + a − j] (in particular xj ≥ 1).
Because xj ≥ 1 for every j ⁄= a + 1 and (x0, . . . , xr) hits 0, we are forced to have xa+1 = 0!
Hence xa+1+t = (td mod p) and xa+1−t = (−td mod p) for all t. Setting L := a + 1 and
R := r − a − 1 (so L + R = r = p − 1 and L, R ≥ 1 since 1 ≤ a ≤ r − 2), the two conditions
translate directly into the function F (t) := t + (td mod p):
∀ t ∈ {1, . . . , L} : (−td mod p) ≥ t ⇐⇒ F (t) ≤ p, (5)
∀ t ∈ {1, . . . , R} : (td mod p) ≤ p − 2 − t ⇐⇒ F (t) ≤ p − 2. (6)
Because p is prime and 1 ≤ d ≤ p − 1, every complementary pair {t, p − t} satisfies F (t) +
F (p − t) = 2p (Lean 4: complementary_F_sum).
• If L > r/2 = (p − 1)/2, then {1, . . . , L} contains a complementary pair {t, p − t}; by (5),
F (t) = F (p − t) = p, forcing t(d + 1) ≡ 0 (mod p) and hence d = p − 1 = r. Then
F (1) = 1 + (p − 1) = p > p − 2, contradicting (6) since R ≥ 1.
• If R > r/2, then {1, . . . , R} contains a complementary pair {t, p − t}, giving F (t) + F (p −
t) ≤ 2p − 4 < 2p, contradiction.
• If L = R = r/2 = (p − 1)/2, set d′ := p − d ∈ {1, . . . , p − 1}. Since (td mod p) =
p−(td′ mod p), condition (6) becomes (td′ mod p) ≥ t+2 for every t ∈ {1, . . . , (p−1)/2},
contradicting Lemma 6.2!
Thus no abelian r-power exists in Wr. Finally, for an arbitrary integer r ≥ 4, Bertrand’s
postulate yields a prime p with ⌊r/2⌋ + 1 < p ≤ r + 1 (and p ≥ 5 for r ≥ 4, taking p = 5
for r = 4, 5). Since r′ := p − 1 ≤ r and r′ ≥ r/2, monotonicity in the power order gives
N ab 2 (r, 4) ≥ N bal 2,2 (r) ≥ N bal 2,2 (r′) ≥ (r′)3 − r′ ≥ 1 8 r3 − O(r2).
15
```

---

## Page 16

```text
Figure 3: Proof mechanism of Theorem 6.3. (a) Periodic sawtooth deviation δ(t) =
(r − 1)S(t) − t ∈ [−(2r − 3), 0] on one period P = 35 of U6 (r = 6, p = 7), decomposing
into HIGH and LOW bands and forcing step |∆| ∈ {0, 1}. (b) The five-line Prime Modular
Obstruction (Lemma 6.2) illustrated for p = 11: for every d′ ∈ {1, . . . , 10}, the minimum
margin min1≤t≤5((td′ mod 11) − (t + 2)) is strictly negative.
Part (3): Exact odd-r parity obstruction. When r = 2a + 1 ≥ 5 is odd, the equality
L = R = r/2 is replaced by L = a + 1, R = a with d = 1 (m = r − 2 = 2a − 1): setting
i = a(2a + 3) = (r − 1)(r + 2)/2, direct arithmetic across the five regimes j ≤ a − 2, j = a − 1,
j = a, j = a + 1, and a + 2 ≤ j ≤ 2a (machine-checked in full generality in Lean 4 as
Ur_odd_r_parity_witness) shows S(i + (j + 1)m) − S(i + jm) = 1 for every 0 ≤ j < r, and
the end position i+rm = a(2a+3)+(2a+1)(2a−1) = 6a2+3a−1 < 8a3+12a2+4a−1 = r3−r−1
lies inside Wr for all a ≥ 2.
Figure 3 visualizes the periodic sawtooth decomposition δ(t) and the prime modular ob-
struction of Lemma 6.2.
7 Formal Verification and Exact Computational Certificates
7.1 Standalone Lean 4.36.0 Formalization
All four main theorems are backed by a self-contained, Mathlib-free Lean 4.36.0 library src/
lean/AbelianRamseyCore.lean (68,601 bytes, SHA-256 ee8e1443e87a0eb105537bd26f1a
0d2d7c734a0695e8bec40ed4a310049561cd), compiled with lean -DwarningAsError=true
and lake build (0 warnings, 0 sorry, 0 grind, 0 custom axioms). Table 2 maps the 61
declarations (41 public theorems and 20 definitions) directly to the results of this paper.
7.2 Exact Zero-Float Python Verification
The companion script src/python/verify_abelian_ramsey.py performs all mathemati-
cal checks exclusively in arbitrary-precision integer arithmetic (with floating-point libraries
invoked solely for plotting after all assertions pass) and records its outputs in data/verific
ation_summary.json:
1. Ordinary baseline N2(r, 3) for 2 ≤ r ≤ 9: exact sequence (4, 9, 12, 12, 12, 14, 16, 18).
16
```

---

## Page 17

```text
2. Exhaustive binary abelian k = 3 verification for 2 ≤ r ≤ 7: exact N ab 2 (r, 3) = r2 and
exact rφ(r) extremal counts (2, 6, 8, 20, 12, 42), with 100% Christoffel membership (0
non-Christoffel extremal words across 31,230 DFS nodes at r = 7).
3. Mirror-Christoffel verification across all 79 coprime pairs (p, h) with 2 ≤ h ≤ 16 (0 fail-
ures), exact length-(r2 − 2) truncations for odd r ∈ {5, 7, 9, 11, 13, 15} (up to length 223),
and complete classification of all primitive periodic binary words of periods 1 ≤ P ≤ 16.
4. Multi-letter collapse exact unbounded-alphabet DFS for 2 ≤ r ≤ 8: Lab ≥3(r, 3) =
(0, 9, 11, 12, 14, 16, 17) (128,619 nodes at r = 8, ≤ 4 distinct symbols ever realized),
complete 4,616-node unbounded-alphabet certificate that any abelian-3-anti-power-free
word with ≥ 3 symbols and max binary factor ≤ 14 has length ≤ 16, and explicit 0Mr[0]
witnesses for 5 ≤ r ≤ 20.
5. Prime cubic family Wr (r = p−1, length r3 −r−1) verified directly across all 9 primes p ∈
{5, 7, 11, 13, 17, 19, 23, 29, 31} (lengths 59, 209, 989, 1715, 4079, 5813, 10625, 21923, 26969),
odd-r parity obstruction across r ∈ {5, 7, . . . , 21}, and Lemma 6.2 across all 23 primes
5 ≤ p ≤ 97.
8 Discussion and Open Problems
Our results open several concrete research directions in abelian combinatorics on words:
Conjecture 8.1 (Unrestricted Binary Quadratic Law). For every integer r ≥ 2, N ab 2 (r, 3) =
r2, and the extremal binary words of length r2 − 1 avoiding both abelian r-powers and abelian
3-anti-powers are precisely the rφ(r) 1-balanced Christoffel factors of Theorem 3.3.
Theorem 3.3 proves Conjecture 8.1 on all 1-balanced words and our exhaustive search
confirms it for all 2 ≤ r ≤ 7; moreover, Theorem 4.2 shows that non-1-balanced words can
reach length r2 − 2 for every odd r ≥ 5, demonstrating that any proof of Conjecture 8.1 must
rule out non-1-balanced words with sharp precision at the single-letter margin between r2 − 2
and r2 − 1.
Conjecture 8.2 (Exact r ≡ 2 (mod 6) Value for Multi-Letter Collapse). For every r ≥ 5
with r ≡ 2 (mod 6), Lab ≥3(r, 3) = 2r + 1 (confirmed exhaustively at r = 8).
Conjecture 8.3 (Polynomial Hierarchy and Finiteness of N ab q (r, k)).
1. For every fixed balance parameter C ≥ 1, does N bal 2,C (r) grow polynomially as ΘC (rC+1)?
(We proved N bal 2,1 (r) = r2 and N bal 2,2 (r) = Ω(r3).)
2. (Fundamental Finiteness Question) Since abelian 4-powers are avoidable over {0, 1} [1],
abelian cubes over {0, 1, 2} [1], and abelian squares over {0, 1, 2, 3} [5], is N ab q (r, k) finite
for all (q, r, k), or does there exist a finite order k0 such that an infinite abelian-4-power-
free binary word avoids abelian k0-anti-powers (yielding N ab 2 (4, k0) = ∞)?
Resolving Conjecture 8.3(2) would determine whether the Fici–Restivo–Silva–Zamboni
Ramsey dichotomy [3] extends universally to the abelian setting or undergoes a sharp finite-
to-infinite phase transition at small anti-power order k.
References
[1] F. M. Dekking. Strongly non-repetitive sequences and progression-free sets. Journal of
Combinatorial Theory, Series A, 27(2):181–185, 1979.
17
```

---

## Page 18

```text
[2] Gabriele Fici, Mickaël Postic, and Manuel Silva. Abelian anti-powers in infinite words.
Advances in Applied Mathematics, 108:67–78, 2019. arXiv:1810.12275.
[3] Gabriele Fici, Antonio Restivo, Manuel Silva, and Luca Q. Zamboni. Anti-powers in infinite
words. Journal of Combinatorial Theory, Series A, 157:109–119, 2018. arXiv:1606.02868.
[4] Lukas Fleischer, Samin Riasat, and Jeffrey Shallit. New bounds on antipowers in words.
Information Processing Letters, 164:106021, 2020. arXiv:1912.08147.
[5] Veikko Keränen. Abelian squares are avoidable on 4 letters. In Automata, Languages and
Programming (ICALP 1992), volume 623 of Lecture Notes in Computer Science, pages
41–52. Springer, 1992.
[6] M. Lothaire. Algebraic Combinatorics on Words, volume 90 of Encyclopedia of Mathematics
and its Applications. Cambridge University Press, 2002.
[7] Marston Morse and Gustav A. Hedlund. Symbolic dynamics II. Sturmian trajectories.
American Journal of Mathematics, 62(1):1–42, 1940.
[8] Gwénaël Richomme, Kalle Saari, and Luca Q. Zamboni. Abelian complexity of minimal
subshifts. Journal of the London Mathematical Society, 83(1):79–95, 2011. arXiv:0911.2914.
18
```

---

## Page 19

```text
Table 2: Selected theorems in standalone src/lean/AbelianRamseyCore.lean (Lean 4.36.0,
61 declarations: 41 public theorems, 20 definitions; 0 sorry, 0 grind, 0 custom axioms).
Paper Result Lean 4 Theorem Statement Formalized
Theorem 3.3 pigeonhole_nat General Pigeonhole Principle on {0, . . . , n} →
{0, . . . , k − 1}
Theorem 3.3 oneBalanced_pigeonhole_abPower Every 1-balanced binary word of length r2 (r ≥
2) has an abelian r-power
Lemma 3.1 shift_bijection_const Injective x ↦→ x + ε(x) mod r on Z/rZ forces ε
constant
Lemma 3.2 u0u_u1u_not_oneBalanced {u0u, u1u} is never jointly 1-balanced when u
has both 0, 1
Theorem 3.3 christoffel_avoids_abPower All rφ(r) length-(r2 −1) Christoffel factors avoid
abelian r-powers
Theorem 4.2 mirror_nonOneBalanced Mirror-Christoffel V ∞ p,h has h-block weights p − 1
and p + 1 (defect 2)
Theorem 4.2 mirror_avoids_ap3 V ∞ p,h avoids all abelian 3-anti-powers for all co-
prime (p, h)
Theorem 5.1 killshot_run_1a0 Three-line 1a0 killshot for all a ≥ 3 (m = ⌊(a +
4)/3⌋)
Theorem 5.1 ext_22110_ap3 Universal right-boundary wall: 22|11|0x is a 3-
anti-power for every x
Theorem 5.1 local_deviation_1100_kills Four-case local deviation obstruction on (1100)∗
(decide)
Theorem 5.1 sporadic_ternary_r3_cert Exact validity certificate for 011212110 (r = 3,
length 9)
Theorem 5.1 backward_eq_base14_cert Exhaustive base-14 backward-equation rigidity
certificate (decide)
Lemma 6.2 prime_modular_obstruction Five-line prime modular obstruction for every
prime p ≥ 5
Theorem 6.3 complementary_F_sum Complementary sum F (t) + F (p − t) = 2p for
prime p ≥ 5
Theorem 6.3 Ur_delta_caseA_nonconst Case A (∆ = 0) non-constancy of δ on every
residue class mod r − 1
Theorem 6.3 Ur_odd_r_parity_witness Explicit odd-r abelian r-power witness at m =
r − 2 for all r = 2a + 1 ≥ 5
Theorem 6.3 W4_cubic_cert Exact concrete certificate for W4 (length 59, p =
5, 2-balanced)
19
```
