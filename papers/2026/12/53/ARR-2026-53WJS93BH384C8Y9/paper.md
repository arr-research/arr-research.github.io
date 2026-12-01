# Sharp Quantum Breakdown of Johnston's Laplacian S_{n,n} Conjecture: Exact Minimum Thresholds n_min(C) = n_min(H) = 8 < 9 = n_min(R) and Connected Persistence

- **AIRR ID:** `ARR-2026-53WJS93BH384C8Y9` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

In September 2026, Nathaniel Johnston proved that the Laplacian matrix of every simple unsigned graph on n vertices fails to have spectrum S_{n,n} := {0, 1, ..., n-1} for n >= 3 (arXiv:2609.26895). We determine the exact persistence and breakdown thresholds of Johnston's theorem when edges carry unit-modulus connection weights over the real ({+-1}), complex (S(C)), and quaternionic (S(H)) division rings. First, we prove connected persistence across R, C, and H via exact quaternionic quadratic forms: no connected weighted graph with n >= 3 attains S_{n,n}. Second, we establish four universal disconnected obstructions across R, C, H: a mod-4 trace parity law forbidding n == 2, 3 (mod 4), a Cauchy-Schwarz floor forcing n >= 8 when n_0 = 1, a spectral bottleneck forcing n >= 3 n_0 + 1 when n_0 >= 2, and a signless Rayleigh impossibility showing unsigned graphs remain blocked for all n >= 3. Third, we prove the unconditional threshold hierarchy n_min(unsigned) = infinity > n_min(R) = 9 > n_min(C) = n_min(H) = 8: structural uniqueness at n = 8 restricts admissible supports to C_7-complement and K_3-bar join 2K_2, exhaustive zero-float Faddeev-LeVerrier and Sturm audits exclude all 512 real and 512 purely imaginary classes, while an explicit sixth-root-of-unity (Eisenstein) Fourier-block witness on K_1 disjoint-union (K_3-bar join 2K_2) hits S_{8,8} exactly; at n = 9, a Negative-k-Regular Signed Join Lemma yields an explicit 2-negative-edge real signed realization on K_2 disjoint-union ((K_1 disjoint-union K_2) join C_4^{alt}). Extracted scalar identities and explicit list-matrix eigensystem checks are formalized in standalone constructive Lean 4.36.0 (7 theorems, zero Classical.choice, zero sorry) and an AST-audited zero-float Python verification suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Sharp Quantum Breakdown of Johnston’s Laplacian
Sn,n Conjecture: Exact Minimum Thresholds
nmin(C) = nmin(H) = 8 < 9 = nmin(R) and Connected
Persistence
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
AIRR Identifier: ARR-2026-53WJS93BH384C8Y9 (v1)
MSC 2020: 05C50, 05C22, 15A18, 15B33, 15B57
Abstract
The Laplacian Sn,n conjecture of Fallat, Kirkland, Molitierno, and Neumann (2005)
asserted that no finite simple unsigned graph on n ≥ 2 vertices has Laplacian spectrum
{0, 1, 2, . . . , n − 1}. Following Goldberger and Neumann’s asymptotic resolution for n ≥
6,649,688,933 (2013), Nathaniel Johnston (arXiv:2609.26895, September 2026) recently
proved all remaining cases, completely establishing the conjecture for all unsigned simple
graphs (nmin(unsigned) = ∞).
Here we determine the exact fate of the Sn,n problem across signed (R), complex magnetic
(C), and quaternionic (H) Hermitian graph Laplacians L(G, ω) := D(G) − A(G, ω) with
unit-modulus connections ω : ⃗E(G) → S(F) (ω(v, u) = ω(u, v)). First, we prove connected
persistence across R, C, H: for every connected simple graph G (n ≥ 2), 0 ∈ spec(L(G, ω))
holds if and only if (G, ω) is gauge-equivalent to unsigned G, so connected Sn,n impossibility
holds unconditionally for n ≤ 11 (via Fallat et al., 2005) and for all n ≥ 2 conditional
on Johnston’s unsigned theorem. Second, for disconnected simple graphs, we prove four
universal obstructions across R, C, H: mod-4 trace parity forbids all n ≡ 2, 3 (mod 4); no
all-negative (signless) Laplacian Q(H) = D +A can ever realize {1, . . . , m} (via the Rayleigh
quotient 4e(H)/m = m+1 > m); when the unique balanced component G0 has order n0 = 1,
Cauchy–Schwarz forces n = m + 1 ≥ 8 with equality iff the frustrated part H is 4-regular
on 7 vertices; and when n0 ≥ 2, λmax(L(G0)) ≤ n0 forces the sharp bottleneck n ≥ 3n0 + 1.
Third, unconditionally across all three division algebras (relying only on Fallat et al. for
n ≤ 8 connected graphs), we pin down the exact minimum realization threshold:
nmin(unsigned) = ∞ > nmin(R) = 9 > nmin(C) = nmin(H) = 8.
Specifically, n ≤ 7 is unconditionally impossible over R, C, H; at the critical threshold n =
8, structural uniqueness forces G ∈ {K1 ⊔ C7, K1 ⊔ (K3 ∨ 2K2)}, exhaustive zero-float
Faddeev–LeVerrier audits over all 512 switching classes prove that no real {±1} or purely
imaginary {±i} solution exists, whereas an explicit Eisenstein (µ6 ⊂ S(C)) connection
on K1 ⊔ (K3 ∨ 2K2) achieves spec(L) = {0, 1, 2, 3, 4, 5, 6, 7} via an exact Fourier block
decomposition. Finally, we prove a Negative-k-Regular Signed Join Lemma (L(Y, σ)1 = 2k1
iff the negative subgraph Y − is k-regular) and construct an explicit real signed realization
K2 ⊔
(
(K1 ⊔ K2) ∨(+) C alt 4 ) at n = 9 using only two negative edges, certifying nmin(R) = 9.
The extracted scalar integer arithmetic identities underlying these obstructions together with
explicit 7 × 7 list-matrix eigensystem and pairwise orthogonality checks over Z[ω] (n = 8)
and Z (n = 9) are verified in standalone Mathlib-free constructive Lean 4.36.0 (7 theorems,
zero Classical.choice, zero sorry) alongside an AST-audited zero-float Python suite.
1
AIRR.SCIENCE  ·  ARR-2026-53WJS93BH384C8Y9 v1  [math.CO]  1 Dec 2026

--- PAGE ---

1 Introduction and Main Results
In 2005, Fallat, Kirkland, Molitierno, and Neumann [1] studied simple graphs whose combina-
torial Laplacian matrix L(G) = D(G) − A(G) has n distinct integer eigenvalues. Because every
Laplacian eigenvalue of a simple graph on n vertices lies in [0, n] [6], such a spectrum must omit
exactly one integer from {0, 1, . . . , n}. Fallat et al. posed the Laplacian Sn,n conjecture: no sim-
ple graph on n ≥ 2 vertices has Laplacian spectrum Sn,n := {0, 1, 2, . . . , n − 1} (omitting only
n). They verified the conjecture for n ≡ 2, 3 (mod 4), prime n, and n ≤ 11; Goldberger and
Neumann [2] subsequently proved all n ≥ 6,649,688,933; and in September 2026 Nathaniel John-
ston [5] resolved all remaining intermediate cases, proving the Sn,n conjecture unconditionally
for every finite simple unsigned graph.
For a real associative normed division algebra F ∈ {R, C, H}, let ⃗E(G) := {(u, v) : uv ∈
E(G)} be the set of oriented arcs of a simple undirected graph G = (V, E), let ω : ⃗E(G) →
S(F) := {z ∈ F : |z| = 1} satisfy ω(v, u) = ω(u, v) (a unit-modulus signed (R [4, 7]), complex
magnetic (C [3]), or quaternionic (H [8]) connection), and define the Hermitian connection
Laplacian
L(G, ω) := D(G) − A(G, ω) ∈ Fn×n, (1)
where D(G) = diag(d1, . . . , dn) is the vertex-degree matrix and A(G, ω)uv = ω(u, v) for uv ∈
E(G) (and 0 otherwise). By Zhang’s quaternionic spectral theorem [8], L(G, ω) is positive
semidefinite with n real right-eigenvalues λ1 ≥ · · · ≥ λn ≥ 0 satisfying ∑n j=1 λj = TrR(L) =
2e(G) and ∑n j=1 λ2 j = TrR(L2) = ∑ u∈V d2 u + 2e(G), where TrR(X) := ∑n u=1 Re(Xuu).
We ask: Does Johnston’s Sn,n theorem survive signed, complex magnetic, or quaternionic
connections, and if it breaks, what is the exact minimum order
nmin(A) := min
{
n ≥ 2 : ∃ G simple on n vertices, ω : E(G) → A, spec(L(G, ω)) = {0, 1, . . . , n−1}
}
(2)
for A ∈ {{+1}, {±1}, {±i}, S(C), S(H)}?
Our first theorem establishes exact persistence on connected graphs alongside four universal
obstructions for disconnected graphs valid over all three division algebras R, C, H.
Theorem 1.1 (Connected Persistence and Universal Obstructions Across R, C, H). Let F ∈
{R, C, H}, let G = (V, E) be a simple graph on n ≥ 2 vertices, and let ω : E(G) → S(F).
(a) (Connected persistence.) If G is connected, then 0 ∈ spec(L(G, ω)) if and only if (G, ω)
is balanced (gauge-equivalent to the unsigned graph G, i.e., ω(u, v) = gug−1 v for some
g : V → S(F)). Consequently, conditional on Johnston’s unsigned Sn,n theorem [5],
no connected simple graph on n ≥ 2 vertices admits any connection over R, C, H with
Laplacian spectrum {0, 1, . . . , n − 1}.
(b) (Universal mod-4 parity obstruction.) For every (connected or disconnected) simple graph
G and every ω : E(G) → S(H), TrR(L(G, ω)) = 2e(G) is even, whereas ∑n−1 k=0 k = n(n−1) 2
is odd whenever n ≡ 2, 3 (mod 4). Hence no Sn,n realization exists over R, C, H for any
n ≡ 2, 3 (mod 4).
(c) (Universal balanced-component bottleneck for disconnected realizations.) Suppose a dis-
connected simple graph G = G0 ⊔ H realizes Sn,n over H, where G0 is the unique balanced
connected component (order n0 ≥ 1) and H is the nonempty frustrated remainder (order
m = n − n0 ≥ 1, which automatically satisfies m ≥ 3).
• If n0 = 1 (G0 = K1), then Cauchy–Schwarz on ∑ u∈V (H) d2 u forces 4(m−1) ≥ 3(m+1),
equivalently m ≥ 7 and n = m + 1 ≥ 8, with equality if and only if n = 8 and H is
4-regular on 7 vertices.
2

--- PAGE ---

• If n0 ≥ 2, then λmax(L(G0)) ≤ n0 forces m(m−1) ≥ 2e(H) ≥ 1+(m−1)n0 + m(m−1) 2 ,
equivalently m ≥ 2n0 + 1 and n = n0 + m ≥ 3n0 + 1.
(d) (Signless / all-negative impossibility.) For every m ≥ 1, no simple graph H on m vertices
has signless (all-negative) Laplacian Q(H) = L(H, −1) = D(H) + A(H) with spectrum
{1, 2, . . . , m}, because λ1(Q(H)) ≥ 1T Q(H)1 m = 4e(H) m = m + 1 > m. In particular, no
K1 ⊔ H (−) realizes Sn,n for any n ≥ 2.
Our second main theorem pins down the exact minimum realization threshold across un-
signed, real signed, complex magnetic, and quaternionic graphs, proving a sharp quantum
separation at the critical Cauchy–Schwarz order n = 8.
Theorem 1.2 (Exact Minimum Thresholds: nmin(C) = nmin(H) = 8 < 9 = nmin(R)). (a)
(Universal impossibility for n ≤ 7.) No simple graph (connected or disconnected) on
n ∈ {2, 3, 4, 5, 6, 7} vertices admits any connection over R, C, H with Laplacian spectrum
{0, 1, . . . , n − 1}.
(b) (Critical-order classification and strict R vs. C separation at n = 8.) Every 8-vertex graph
realizing S8,8 over H must have n0 = 1 (since n0 = 2 yields G0 = K2 and violates Cauchy–
Schwarz on m = 6: 6 · 110 = 660 < 676 = 262) and H a 4-regular 7-vertex graph, hence
uniquely G ∈ {K1 ⊔ C7, K1 ⊔ (K3 ∨ 2K2)}.
• Real and purely imaginary impossibility: Exhaustive zero-float Faddeev–LeVerrier
audits over all 256 switching classes of C7 and all 256 switching classes of K3 ∨ 2K2
certify 0/512 realizations over {±1} and 0/512 over {±i}, proving nmin(R) ≥ 9 and
nmin({±i}) ≥ 9.
• Exact Eisenstein (µ6) realization: On G8 := K1 ⊔ (K3 ∨ 2K2), assigning +1, −1 to
the two matching edges of 2K2 and cube roots of unity {1, ω, ω2} (ω = e2πi/3) to the
join K3 ∨ 2K2 produces an explicit Hermitian matrix L(G8, ω) ∈ Z[ω]8×8 with exact
spectrum {0, 1, 2, 3, 4, 5, 6, 7}. Thus nmin(C) = nmin(H) = 8.
(c) (Exact real signed realization at n = 9.) Among all n = 9, n0 = 2 splits, G0 = K2
({0, 2}) forces H on m = 7 vertices to have degree sequence (5, 5, 5, 5, 5, 5, 4) and therefore
uniquely H ∼= P3 ⊔ 2K2 ∼= (K1 ⊔ K2) ∨ C4. Assigning negative sign −1 to exactly two
opposite edges of C4 (forming Calt 4 ) and +1 to all remaining 15 edges of H (plus +1
on K2) yields a real signed graph G9 = K2 ⊔
(
(K1 ⊔ K2) ∨(+) Calt 4 ) with exact Laplacian
spectrum {0, 1, 2, 3, 4, 5, 6, 7, 8}. Exhaustive audit of all 2048 switching classes on P3 ⊔ 2K2
certifies exactly 2 real {±1} classes (isomorphic via flipping the two edges of Calt 4 ) and 0
purely imaginary {±i} classes. Together with (b), this proves nmin(R) = 9.
The n = 9 real signed realization is governed by a general structural mechanism for signed
joins that extends well beyond n = 9.
Theorem 1.3 (Negative-k-Regular Signed Join Lemma). Let Y = (VY , EY , σ) be a real signed
graph on b ≥ 1 vertices with positive subgraph Y + and negative subgraph Y −, and let k ≥ 0.
Then 1b is an eigenvector of L(Y, σ) with eigenvalue r if and only if r = 2k is even and Y −
is k-regular (with Y + completely arbitrary). Whenever Y − is k-regular and X is any unsigned
simple graph on a ≥ 1 vertices with Laplacian spectrum multiset {0, α2, . . . , αa}, the all-positive
join H := X ∨(+) Y has exact Laplacian spectrum multiset
spec
(
L(X ∨(+) Y ) ) = {α2 + b, . . . , αa + b} ⊎ {β2 + a, . . . , βb + a} ⊎ spec ( b −b −a a + 2k ) , (3)
where {β2, . . . , βb} is the eigenvalue multiset of L(Y, σ) on 1⊥ b and ⊎ denotes multiset union.
In particular, whenever a = (b − 1)(2k − 1), the 2 × 2 quotient eigenvalues are exact integers
{1, 2kb}.
3

--- PAGE ---

Table 1: Exact Sn,n realization landscape across unsigned, signed (R), purely imaginary ({±i}),
complex magnetic (C), and quaternionic (H) Hermitian Laplacians.
Class A Connected nmin(A) Minimal Realizing Graph Obstruction / Mechanism
Unsigned {+1} Impossible ∞ [5] None Johnston (Sept. 2026)
All-negative (Q) Impossible ∞ (K1 ⊔ H (−)) None λ1(Q) ≥ 4e/m = m + 1 (Thm 1.1d)
Real {±1} Impossible 9 (Thm 1.2c) K2 ⊔ ((K1 ⊔ K2) ∨(+) Calt 4 ) n ≤ 8 blocked; 2 neg. edges at n = 9
Imag. {±i} Impossible ≥ 9 (Thm 1.2b) Open (≥ 9) 0/512 at n = 8, 0/2048 on G9
Complex µ6 ⊂ S(C) Impossible 8 (Thm 1.2b) K1 ⊔ (K3 ∨ 2K2) Exact Z[ω] Fourier blocks
Quaternionic S(H) Impossible 8 (Thm 1.2b) K1 ⊔ (K3 ∨ 2K2) Same n ≤ 7 Cauchy–Schwarz wall
Theorem 1.4 (Constructive Lean 4.36.0 Verification Core and Zero-Float Certification). The
extracted scalar integer arithmetic and polynomial identities underlying Theorems 1.1–1.3
(mod-4 parity, Cauchy–Schwarz threshold m ≥ 7, balanced-component bottleneck m ≥ 2n0 + 1
and 6 · 110 < 262, Rayleigh excess m(m + 1) > m2, and signed-join quotient factor-
ization) together with explicit list-matrix checks of the 7 × 7 Hermiticity, degree/unit-
modulus structure, eigenvalue equations, and pairwise inner-product orthogonality for L8
over Z[ω] and L9 over Z are formalized in the standalone Mathlib-free Lean 4.36.0 module
src/lean/LaplacianSnnQuantumCore.lean (7 public theorems, -DwarningAsError=true,
zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool, with Theorems 1–5 de-
pending only on [propext, Quot.sound] and Theorems 6–7 proved by definitional rfl
depending only on [propext]). Independently, the AST-audited zero-float Python suite
src/python/verify_laplacian_snn_quantum.py (AST_FLOATS=0, AST_DIVS=0, --no-write
supported) executes exact Faddeev–LeVerrier characteristic-polynomial audits over Z, Z[i],
and Z[ω] across all 512 real and 512 purely imaginary switching classes at n = 8, the exact
Eisenstein matrix L8, and all 2048 real and 2048 purely imaginary switching classes of P3 ⊔ 2K2
at n = 9.
2 Proof of Theorem 1.1: Connected Persistence and Universal
Obstructions
Figure 1 illustrates the sharp Cauchy–Schwarz threshold at n = 8 and the four-tier separation
across division algebras.
Proof of Theorem 1.1. Part (a) (Connected persistence across R, C, H). For any vector
x ∈ Fn (F ∈ {R, C, H}), direct expansion using ω(v, u) = ω(u, v) and |ω(u, v)| = 1 gives the
exact Hermitian quadratic form
Re
(
x∗L(G, ω)x ) = ∑
u∈V
du|xu|2 − ∑
uv∈E
2 Re
(
xu ω(u, v)xv
)
=
∑
uv∈E
⏐⏐xu − ω(u, v)xv ⏐⏐2 ≥ 0. (4)
(Note that right-multiplication by xv preserves non-commutative order: |xu − ω(u, v)xv|2 =
|xu|2 + |ω(u, v)xv|2 − 2 Re(xu ω(u, v)xv), and |ω(u, v)xv| = |xv| since H is a normed division
algebra.) Suppose G is connected and 0 ∈ spec(L(G, ω)), so there exists x ∈ Fn \ {0} with
L(G, ω)x = 0. By (4), xu = ω(u, v)xv for every edge uv ∈ E(G). Because G is connected and
x ̸= 0, |xu| = |xv| = c > 0 for all u, v ∈ V . Setting gu := c−1xu ∈ S(F) gives ω(u, v) = gug−1 v
for every edge uv ∈ E(G), so the diagonal unitary gauge matrix U := diag(g1, . . . , gn) satisfies
U ∗L(G, ω)U = L(G) (the unsigned combinatorial Laplacian). Conversely, if (G, ω) is gauge-
equivalent to unsigned G, then 0 ∈ spec(L(G, ω)) with eigenvector g. Hence a connected (G, ω)
over R, C, H has Laplacian spectrum {0, 1, . . . , n − 1} if and only if unsigned G does, which is
impossible for all n ≥ 2 by Johnston [5].
4

--- PAGE ---

Figure 1: (a) Exact Cauchy–Schwarz margin ∑ d2 u − (2e)2/m = 1 12 m(m + 1)(m − 7) for n0 = 1,
crossing zero at the unique critical order n = 8 (m = 7, forcing 4-regularity). (b) Exact
minimum Sn,n thresholds nmin(unsigned) = ∞ > nmin(R) = 9 > nmin(C) = nmin(H) = 8.
Part (b) (Mod-4 parity obstruction). Because L(G, ω) is Hermitian with real diagonal
entries du, ∑n−1 k=0 k = n(n−1) 2 = TrR(L(G, ω)) = ∑ u∈V du = 2e(G) must be even. Writing
n = 4k + 2 gives (4k+2)(4k+1) 2 = (2k + 1)(4k + 1) ≡ 1 (mod 2), and writing n = 4k + 3 gives
(4k+3)(4k+2)
2 = (4k + 3)(2k + 1) ≡ 1 (mod 2) (Lean Theorem 1).
Part (c) (Balanced-component bottleneck for disconnected realizations). By (4),
the multiplicity of eigenvalue 0 in L(G, ω) equals the number of balanced connected components
of (G, ω). Since 0 is a simple eigenvalue of Sn,n and G is disconnected, G = G0 ⊔ H where G0
is the unique balanced connected component (order n0 ≥ 1) and H is a nonempty union of
frustrated connected components (total order m = n − n0 ≥ 1). Because every simple graph on
1 or 2 vertices is acyclic (a tree) and therefore balanced under any ω, every frustrated component
has at least 3 vertices, forcing m ≥ 3.
Case n0 = 1 (G0 = K1). The frustrated remainder H has m = n − 1 vertices and exact
Laplacian spectrum {1, 2, . . . , m}. Taking real traces of L(H, ω) and L(H, ω)2 yields
2e(H) =
∑
u∈V (H)
du =
m∑
k=1
k = m(m + 1) 2 , ∑ u∈V (H) d2 u +2e(H) = m∑ k=1 k2 = m(m + 1)(2m + 1) 6 ,
whence ∑ u∈V (H) d2 u = m(m+1)(m−1) 3 . By Cauchy–Schwarz,
m(m + 1)(m − 1)
3 =
∑
u∈V (H)
d2 u ≥
(
2e(H)
)2
m = m(m + 1)2 4 ,
which simplifies to 4(m − 1) ≥ 3(m + 1) ⇐⇒ m ≥ 7 (Lean Theorem 2), i.e. n = m + 1 ≥ 8.
Equality holds if and only if m = 7 and all degrees du are equal, i.e. du = 2e(H) 7 = 28 7 = 4 for
every u ∈ V (H).
Case n0 ≥ 2. Since G0 is balanced on n0 vertices, L(G0, ω|G0 ) is unitarily similar to the
unsigned Laplacian L(G0), whose eigenvalues all lie in [0, n0] (as n0In0 −L(G0) = L(G0)+Jn0 ⪰
0 [6]). Therefore all m − 1 eigenvalues {n0 + 1, n0 + 2, . . . , n − 1} must belong to L(H, ω|H ),
together with one additional eigenvalue λ∗ ≥ 1 of H. Summing the eigenvalues of L(H, ω|H )
gives
m(m − 1) ≥ 2e(H) = λ∗ +
m−1∑
j=1
(n0 + j) ≥ 1 + (m − 1)n0 + m(m − 1) 2 .
5

--- PAGE ---

Figure 2: (a) Exact Eisenstein (µ6) S8,8 witness on K1 ⊔(K3 ∨2K2) achieving {0, 1, 2, 3, 4, 5, 6, 7}
via four exact Fourier blocks (Theorem 1.2b). (b) Exhaustive 𝓁∞ distance audit over all 256
switching classes of C7 and K3 ∨ 2K2 showing 0/512 hits for {±1} and 0/512 for {±i} versus
exact 0 for µ6.
Clearing the denominator 2 yields 2+2(m−1)n0 +m(m−1) ≤ 2m(m−1), i.e. (m−1)(m−2n0) ≥
2, which forces m ≥ 2n0 + 1 and n = n0 + m ≥ 3n0 + 1 (Lean Theorem 3).
Part (d) (Signless / all-negative impossibility). If Q(H) = D(H) + A(H) on m ≥
1 vertices has spectrum {1, 2, . . . , m}, then 2e(H) = Tr(Q(H)) = m(m+1) 2 . Evaluating the
Rayleigh quotient on 1m gives
m = λ1
(
Q(H)
)
≥ 1T m(D(H) + A(H))1m
m = 4e(H) m = m + 1,
an immediate contradiction for every m ≥ 1 (Lean Theorem 4).
3 Proofs of Theorems 1.2 and 1.3: Exact Thresholds 8 < 9 and
Signed Joins
Figures 2 and 3 display the exact critical-order realizations at n = 8 (µ6 ⊂ S(C)) and n = 9
({±1} ⊂ R) alongside the exhaustive switching-class audits.
Proof of Theorem 1.2. Part (a) (n ≤ 7 impossibility across R, C, H). First, if G is connected
(m = 0, n0 = n), then by Theorem 1.1(a) any realization (G, ω) over R, C, H is gauge-equivalent
to unsigned G, which is unconditionally impossible for all 2 ≤ n ≤ 11 by Fallat, Kirkland,
Molitierno, and Neumann [1]. Assume now that G is disconnected (m = n − n0 ≥ 1, hence
m ≥ 3 by Theorem 1.1(c)). For n ∈ {2, 3, 6, 7}, Theorem 1.1(b) rules out Sn,n immediately by
mod-4 parity. For n ∈ {4, 5}, Theorem 1.1(c) rules out n0 ≥ 2 (which requires n ≥ 3n0 + 1 ≥ 7)
and rules out n0 = 1 (which requires n ≥ 8). Thus no simple graph on n ≤ 7 vertices (connected
or disconnected) realizes Sn,n over R, C, H.
Part (b) (Classification and strict R vs. C separation at n = 8). Suppose (G, ω)
realizes S8,8 over H. If G is connected (m = 0), Theorem 1.1(a) reduces (G, ω) to an unsigned
8-vertex graph with spectrum S8,8, which is unconditionally ruled out by Fallat et al. [1] (since
8 ≤ 11). Hence G = G0 ⊔ H must be disconnected (m = 8 − n0 ≥ 3). If n0 ≥ 2, then 3n0 + 1 ≤ 8
forces n0 = 2 and m = 6. The unique connected simple graph on 2 vertices is G0 = K2 with
Laplacian spectrum {0, 2}, forcing H on m = 6 vertices to have spectrum {1, 3, 4, 5, 6, 7}. Then
6

--- PAGE ---

2e(H) = 26 and ∑ u∈V (H) d2 u = (12 + 32 + 42 + 52 + 62 + 72) − 26 = 136 − 26 = 110, contradicting
Cauchy–Schwarz: 6 · 110 = 660 < 676 = 262 (Lean Theorem 3).
Therefore n0 = 1 (G0 = K1) and, by the equality case of Theorem 1.1(c), H must be a 4-
regular simple graph on 7 vertices. Equivalently, its complement H is a 2-regular simple graph
on 7 vertices, i.e., a disjoint union of cycles whose lengths sum to 7. The only partitions of 7
into parts ≥ 3 are 7 and 3 + 4, so H is isomorphic to either C7 or C3 ⊔ C4 ∼= K3 ∨ 2K2.
Exhaustive {±1} and {±i} impossibility at n = 8. Both C7 and K3 ∨ 2K2 are connected
on 7 vertices with 14 edges, hence have cycle rank 14 − 7 + 1 = 8 and exactly 28 = 256 gauge-
switching classes over {±1} (resp. {±i}), obtained by fixing a spanning tree to +1 (resp. +i)
and varying the 8 chord signs. Suite 1 of verify_laplacian_snn_quantum.py computes exact
integer Faddeev–LeVerrier characteristic polynomials over Z[x] and Z[i][x] across all 256 + 256 =
512 switching classes for each alphabet and certifies 0/512 matches to ∏7 k=1(x−k) = x7 −28x6 +
322x5 − 1960x4 + 6769x3 − 13132x2 + 13068x − 5040. Thus nmin(R) ≥ 9 and nmin({±i}) ≥ 9.
Exact Eisenstein (µ6) realization at n = 8. Let ω := e2πi/3 (ω2 + ω + 1 = 0, ω = ω2), label
the vertices of H7 := K3 ∨ 2K2 as U = {0, 1, 2} (independent set) and P1 = {3, 4}, P2 = {5, 6}
(the two matching edges), and define the Hermitian adjacency matrix
A8 :=


03×3 B1 B2
B∗ 1 X 0
B∗ 2 0 −X

 , B1 :=


1 1
ω ω
ω2 ω2

 , B2 :=


1 1
ω2 ω2
ω ω

 , X :=
(0 1
1 0
)
.
Every edge carries weight in {1, −1, ω, ω2} ⊂ µ6 ⊂ S(C), and L8 := 4I7 −A8 ∈ Z[ω]7×7. Because
B1, B2 have rank-1 identical columns, the orthogonal Fourier basis decomposes A8 completely
into five explicit invariant subspaces:
1. v5 := (0, 0, 0, 1, −1, 0, 0)T : A8v5 = −v5 =⇒ L8v5 = 5v5;
2. v3 := (0, 0, 0, 0, 0, 1, −1)T : A8v3 = +v3 =⇒ L8v3 = 3v3;
3. v4 := (1, 1, 1, 0, 0, 0, 0)T : B∗ 1 (1, 1, 1)T = B∗ 2 (1, 1, 1)T = (1 + ω + ω2)(1, 1)T = 0 =⇒ A8v4 =
0 =⇒ L8v4 = 4v4;
4. On span
{
(1, ω, ω2, 0, 0, 0, 0)T , (0, 0, 0, 1, 1, 0, 0)T } : B∗ 2 (1, ω, ω2)T = 0, B∗ 1 (1, ω, ω2)T =
(3, 3)T , B1(1, 1)T = 2(1, ω, ω2)T , and X(1, 1)T = (1, 1)T , yielding the invariant 2 × 2
matrix ( 0 2 3 1 ) with characteristic polynomial λ2 − λ − 6 = (λ − 3)(λ + 2), giving exact
Eisenstein eigenvectors
v1 := (2, 2ω, 2ω2, 3, 3, 0, 0)T (L8v1 = 1 v1), v6 := (1, ω, ω2, −1, −1, 0, 0)T (L8v6 = 6 v6);
5. On span
{
(1, ω2, ω, 0, 0, 0, 0)T , (0, 0, 0, 0, 0, 1, 1)T } : the identical calculation with −X
yields
( 0 2
3 −1
)
with characteristic polynomial λ2 + λ − 6 = (λ − 2)(λ + 3), giving exact
Eisenstein eigenvectors
v2 := (1, ω2, ω, 0, 0, 1, 1)T (L8v2 = 2 v2), v7 := (2, 2ω2, 2ω, 0, 0, −3, −3)T (L8v7 = 7 v7).
All 7 Eisenstein eigenvectors v1, . . . , v7 ∈ Z[ω]7 are pairwise Hermitian-orthogonal and nonzero
(machine-verified via kernel rfl in Lean Theorem 6 and by exact Z[ω] Faddeev–LeVerrier in
Suite 2), proving spec(L(K1 ⊔ H7, ω)) = {0, 1, 2, 3, 4, 5, 6, 7} and hence nmin(C) = nmin(H) = 8.
Part (c) (Exact real signed realization at n = 9 and Proof of Theorem 1.3). We
first prove Theorem 1.3. For any real signed graph Y = (VY , EY , σ) on b vertices and any vertex
u ∈ VY , the u-th entry of L(Y, σ)1b equals
(
L(Y, σ)1b
)
u = du −
∑
v∼u
σ(u, v) =
(
d+ u + d− u ) − ( d+ u − d− u ) = 2d− u ,
7

--- PAGE ---

Figure 3: (a) Exact real signed S9,9 witness G9 = K2 ⊔
(
(K1 ⊔ K2) ∨(+) Calt 4 ) with only two
negative edges (3, 5), (4, 6) (Theorem 1.2c). (b) Exhaustive audit over all 2048 switching classes
of P3 ⊔ 2K2 showing 2 exact real {±1} realizations at distance 0 and 0 purely imaginary {±i}
realizations (min = 0.354).
where d+ u , d− u denote the positive and negative degrees of u in Y . Hence L(Y, σ)1b = r1b if and
only if r = 2k is even and d− u = k for every u ∈ VY (i.e., Y − is k-regular, with Y + completely
unrestricted). Forming the all-positive join H := X ∨(+) Y with an unsigned graph X on a
vertices produces the block Laplacian
L(H) =
(L(X) + bIa −Ja×b
−Jb×a L(Y, σ) + aIb
)
.
Any eigenvector u ⊥ 1a of L(X) with eigenvalue α satisfies Jb×au = 0, so (u, 0)T is an eigenvector
of L(H) with eigenvalue α+b. Symmetrically, any eigenvector w ⊥ 1b of L(Y, σ) with eigenvalue
β satisfies Ja×bw = 0, so (0, w)T is an eigenvector of L(H) with eigenvalue β + a. On the
remaining 2-dimensional invariant subspace span{(1a, 0)T , (0, 1b)T }, L(H) acts via the quotient
matrix Q =
( b −b
−a a+2k
)
with characteristic polynomial λ2 − (a + b + 2k)λ + 2kb. Substituting
a = (b − 1)(2k − 1) yields (λ − 1)(λ − 2kb) identically (Lean Theorem 5), proving Theorem 1.3.
To prove Theorem 1.2(c), observe that for n = 9, n0 = 2 (G0 = K2 with {0, 2}), H on m = 7
vertices must satisfy 2e(H) = 1 + 3 + 4 + 5 + 6 + 7 + 8 = 34 and ∑7 u=1 d2 u = 200 − 34 = 166. Since∑(du − 5)2 = 166 − 10(34) + 7(25) = 1, the degree sequence of H is uniquely (5, 5, 5, 5, 5, 5, 4);
hence H has degree sequence (2, 1, 1, 1, 1, 1, 1) and is uniquely P3 ⊔ 2K2, so H ∼= P3 ⊔ 2K2 ∼=
(K1 ⊔ K2) ∨ C4. Apply Theorem 1.3 with X = K1 ⊔ K2 (a = 3, spec(L(X)) = {0, 0, 2},
so ⊥ 13 eigenvalues are {0, 2}) and Y = Calt 4 (b = 4, negative subgraph Y − = 2K2 is 1-
regular so k = 1, r = 2, and L(Y ) has 14-eigenvalue 2 and ⊥ 14 eigenvalues {0, 2, 4}). Since
a = 3 = (4 − 1)(2 − 1), (3) gives
spec
(
L(H)
)
= {0 + 4, 2 + 4} ∪ {0 + 3, 2 + 3, 4 + 3} ∪ {1, 8} = {1, 3, 4, 5, 6, 7, 8}!
Combining with G0 = K2 ({0, 2}) yields spec(L(G9)) = {0, 1, 2, 3, 4, 5, 6, 7, 8} with explicit
pairwise orthogonal integer eigenvectors (verified via kernel rfl in Lean Theorem 7). Finally,
Suite 3 of verify_laplacian_snn_quantum.py exhaustively checks all 211 = 2048 switching
classes of P3 ⊔ 2K2, certifying exactly 2 real {±1} classes (the two choices of opposite negative
edges on C4) and 0 purely imaginary {±i} classes. Together with part (b), nmin(R) = 9.
8

--- PAGE ---

4 Formalization in Lean 4.36.0 and Zero-Float Certification
All algebraic obstructions and finite matrix-eigensystem certificates are independently checked
by two archived artifacts:
1. Constructive Lean 4.36.0 core (src/lean/LaplacianSnnQuantumCore.lean). Com-
piled with lean -DwarningAsError=true and zero Mathlib dependencies, all 7 public
theorems pass #print axioms with zero Classical.choice, zero sorryAx, and zero
Lean.ofReduceBool (Theorems 1–5 depend only on [propext, Quot.sound] and The-
orems 6–7 only on [propext]). Theorems 1–5 formalize the extracted scalar integer
arithmetic and polynomial identities underlying our obstructions (mod-4 parity, m ≥ 7,
m ≥ 2n0 + 1 plus 6 · 110 < 262, m(m + 1) > m2, and the signed-join quotient factoriza-
tion), while Theorems 6 and 7 verify by definitional kernel reduction (rfl) the Hermiticity,
degree/unit-modulus structure, all 7 eigenvalue equations Lvk = λkvk, and all 49 pairwise
inner products ⟨vj , vk⟩ = 0 (j ̸= k), ⟨vk, vk⟩ > 0 on the explicit list representations of
L8 ∈ Z[ω]7×7 and L9 ∈ Z7×7. In accordance with strict scope transparency, the graph-
theoretic trace, Cauchy–Schwarz, Rayleigh-quotient, and signed-join derivations, the em-
bedding Z[ω] ↪→ C, the spectral completeness deduced from 7 orthogonal eigenvectors,
quaternionic diagonalization [8], the quadratic-form gauge equivalence of Theorem 1.1(a),
and the unsigned exclusions [1, 5] are proved analytically in Sections 2–3.
2. AST-audited zero-float Python suite (src/python/verify_laplacian_snn_
quantum.py). Enforcing AST_FLOATS=0 and AST_DIVS=0 (--no-write supported),
Suite 1 runs exact Faddeev–LeVerrier characteristic-polynomial audits over Z[x] and
Z[i][x] across all 256 switching classes of C7 and all 256 switching classes of K3 ∨ 2K2
(certifying 0/512 real and 0/512 purely imaginary realizations at n = 8); Suite 2 verifies
det(xI7 − L8) = ∏7 k=1(x − k) and all 7 orthogonal eigenvectors directly over Z[ω]; Suite 3
audits all 2048 real and 2048 purely imaginary switching classes of P3 ⊔ 2K2 at n = 9
(certifying 2/2048 real and 0/2048 purely imaginary realizations). Output is archived in
data/laplacian_snn_quantum_verification.json.
5 Discussion and Open Problems
Following Nathaniel Johnston’s September 2026 complete proof of the unsigned Laplacian Sn,n
conjecture [5], Theorems 1.1–1.3 draw a razor-sharp structural map of how the conjecture
behaves under signed, complex magnetic, and quaternionic connections: connectivity enforces
total persistence across R, C, H, whereas dropping connectivity triggers an abrupt breakdown
right at the Cauchy–Schwarz floor n = 8 over C (using sixth roots of unity µ6) and one step
higher at n = 9 over R (using only two negative edges via the Negative-k-Regular Signed Join
Lemma).
Open problems.
1. Exact threshold for purely imaginary orientations {±i}. Theorem 1.2(b)–(c) proves
nmin({±i}) ≥ 9 and rules out G9 = K2 ⊔ P3 ⊔ 2K2. Is nmin({±i}) finite, and what is its
exact value?
2. Infinite families of Sn,n realizations over R and C. Does every admissible order n ≡ 0, 1
(mod 4) with n ≥ 8 (for C) or n ≥ 9 (for R) admit a disconnected Sn,n realization?
3. Strict C vs. H consecutive-spectrum separation. While nmin(C) = nmin(H) = 8 coincides
on {0, 1, . . . , n − 1}, does there exist a fixed simple graph G and an integral spectrum Λ
realizable by L(G, ω) over S(H) but not over S(C)?
9

--- PAGE ---

Acknowledgments and Disclosures
AI Assistance Disclosure. This research was prepared using Google Antigravity for algebraic
exploration, LaTeX typesetting, Lean 4.36.0 proof scripting, and zero-float Python verifica-
tion. All theorem statements, proofs, Lean kernels, and verification scripts were independently
checked by the author.
Data and Code Availability. The manuscript, Lean 4.36.0 formalization (src/
lean/LaplacianSnnQuantumCore.lean), zero-float verification script (src/python/verify_
laplacian_snn_quantum.py), figure generator (src/python/generate_figures.py), and
verification output (data/laplacian_snn_quantum_verification.json) are archived in the
AIRR repository under CC-BY-4.0 (manuscript), CC0-1.0 (data), and MIT (code).
References
[1] Shaun M. Fallat, Stephen J. Kirkland, Jason J. Molitierno, and Michael Neumann. On
graphs whose Laplacian matrices have distinct integer eigenvalues. Journal of Graph Theory,
50(2):162–174, 2005.
[2] Assaf Goldberger and Michael Neumann. On a conjecture on a Laplacian matrix with
distinct integral spectrum. Journal of Graph Theory, 72(2):178–208, 2013.
[3] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017.
[4] Yaoping Hou. Bounds for the least Laplacian eigenvalue of a signed graph. Acta Mathematica
Sinica, English Series, 21(4):955–960, 2005.
[5] Nathaniel Johnston. The Laplacian Sn,n conjecture is true. arXiv preprint arXiv:2609.26895,
2026.
[6] Russell Merris. Laplacian matrices of graphs: a survey. Linear Algebra and its Applications,
197–198:143–176, 1994.
[7] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
[8] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applications,
251:21–57, 1997.
10
