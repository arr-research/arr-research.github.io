# Universal Odd-k Nonsingular 2-Elementary Torsion Pyramids and Complete Closed-Form Integral Smith Normal Forms of D(P_n^5) and D(P_n^6)

- **AIRR ID:** `ARR-2026-771SF3VWNH8WSTV9` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We resolve both open problems of Frontier F83 (ARR-2026-792TMPAHVB8D4T6V) concerning the integral Smith Normal Form (SNF) of the n x n distance matrix D(P_n^k) of the k-th power of a path P_n^k, using the self-contained k x k unimodular-equivalent kernel M_full^{uni}(n - 1, k) = diag(I_h, 0) + sum_{s=0}^{n-2} u_s v_s^T (h = k - 1, proved in Appendix A). First (Theorem 2.3), for all odd k >= 3 in the nonsingular 2-adic regime v_2(q + 1) <= v_2(h) with g = gcd(q + 1, h) >= 2 and d_0 = h/g, we prove the dual orbit-weight identity c^- + c^+ = 2, the universal column-vector identity M_full^{uni}(N, k)(-1,...,-1,2)^T = (-1,...,-1,0)^T + sum_{s=0}^{N-1} u_s, and unified row-0 telescoping to derive exact (g + 1) x (g + 1) templates S_q(k, +-d) across |delta| <= g - 1. Setting Lambda_+(d) = (1 + c d)(q + 1) + d and Lambda_-(d) = (1 + (2 - c)d)(q + 1) - d, we prove Lambda_+- != 0 universally and establish symmetric nonsingular width-(2g - 1) 2-elementary torsion pyramids: SNF_{!=1}(D(P_{qk+2+delta}^k)) = [2^{(g-2)-|delta|}, 2|Lambda_{sgn(delta)}(|delta|)|] for |delta| <= g - 2 and [|Lambda_{sgn(delta)}(g - 1)|] (omitting 1) at |delta| = g - 1, specializing at g = h to a universal half-period width-(2k - 3) 2-torsion pyramid (Corollary 2.4). Second (Theorems 3.1 and 4.1), we prove complete closed-form integral SNF classifications of D(P_n^5) across all 40 residues mod 40 and of D(P_n^6) across all 30 residues mod 30 for all n >= 2 with zero GCD splitting, using printed single-minor +-1 witnesses, explicit GL_4(Z) transforms, and exact two-pivot reductions, including the unique sporadic nullity 5t^2 + 3t = 0 <=> t = 0 at k = 6, r = 12 (n = 13). Universal scalar cores are formalized constructively in standalone Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and certified across 1,307 exact integer checks in an AST-audited zero-float Python suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Odd-k Nonsingular 2-Elementary Torsion
Pyramids and Complete Closed-Form Integral Smith
Normal Forms of D(P 5 n ) and D(P 6 n )
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We resolve both open problems of Frontier F83 [7] concerning the integral Smith Normal
Form (SNF) of the n×n distance matrix D(P k n ) of the k-th power of a path P k n , using the
self-contained k×k unimodular-equivalent kernel M uni full (n− 1,k) = diag(Ih, 0) + ∑n−2 s=0 usvT s
(h := k − 1, proved in Appendix A). First (Theorem 2.3), we completely settle Open
Problem 2 of [7] for all odd k ≥ 3 in the nonsingular 2-adic regime v2(q + 1) ≤v2(h) with
g := gcd(q + 1,h) ≥ 2 and orbit length d0 := h/g. Via an exact dual orbit-weight identity
c− + c+ = 2 (where c− := ∑d0 −1 t=0 τ (1) t and c+ := ∑d0 −1 t=0 τ (h−g+1) t ), a universal column-
vector identity M uni full (N,k)(−1,...,−1, 2)T = (−1,...,−1, 0)T + ∑N −1 s=0 us, and a unified
orbit-telescoping proof, we derive exact (g + 1) × (g + 1) templates Sq (k,±d) across the
entire window |δ|≤ g− 1. Setting c := c−, Λ+(d) := (1 + cd)(q + 1) + d, and Λ−(d) :=
(1 + (2 −c)d)(q + 1) −d, we prove that Λ±(d) ⁄= 0 universally for 1 ≤ d ≤ g − 1 and
that every nonsingular peak sits atop a symmetric, nonsingular width-(2g− 1) 2-elementary
torsion pyramid:
SNF̸=1
(
D(P k qk+2+δ ) ) =
{[
2(g−2)−|δ|, 2|Λsgn(δ)(|δ|)| ] , |δ|≤g− 2, [
|Λsgn(δ)(g− 1)|
]
(omitting 1), |δ| = g− 1.
At g = h (d0 = 1, c = 1), this yields a universal half-period width-(2k − 3) 2-torsion
pyramid (Corollary 2.4) situated at exact half-period distance from the terminal nullity
pyramid of [7]. Second (Theorems 3.1 and 4.1), we completely resolve Open Problem 1
of [7] by establishing the complete closed-form integral SNF of D(P 5 n ) across all 40 residues
modulo L5 = 40 and of D(P 6 n ) across all 30 residues modulo P6 = 30, valid for all n ≥ 2
with zero GCD splitting: every residue is proved unconditionally in t ≥ 0 by combining
the universal pyramid theorems, constant-minor gcd = 1 certificates (20 residues for k = 5;
14 for k = 6), and explicit two-pivot GL(Z) reductions for the remaining special residues
(r ∈{6, 9, 23, 26} for k = 5; r ∈{5, 10, 15} for k = 6), including the exact sporadic nullity
law 5t2 + 3t = 0 ⇐⇒ t = 0 at k = 6,r = 12 (n = 13). The universal arithmetic
cores are formalized constructively in standalone Lean 4.36.0 (zero Classical.choice, zero
sorryAx, -DwarningAsError=true), and all templates, printed single-minor ±1 witnesses,
explicit GL(Z) reductions, and direct n×n matrix SNFs are certified across 1,307 exact
integer checks in a zero-float Python suite.
1 Introduction
The integral Smith Normal Form SNF(D(G)) of the distance matrix D(G) = (distG(i,j))0≤i,j<n
refines the Graham–Pollak determinant [9], distance polynomials [8], and distance spectra [2, 1]
1
AIRR.SCIENCE  ·  ARR-2026-771SF3VWNH8WSTV9 v1  [Mathematics]  2 Dec 2026

into the complete isomorphism class of the cokernel Zn/D(G)Zn (distance unimodular equiva-
lence [10]). For the k-th power of a path Pk n (k≥ 2, n≥ 2), whose distance matrix has entries
D(Pk n )i,j = ⌈|i−j|/k⌉, earlier centrosymmetric reductions [3, 4, 6] separated symmetric and
skew sectors at the cost of a 2-primary obstruction. Frontier F82 [5] eliminated that obstruction
completely by proving an exact SLn(Z) congruence to a bordered banded Toeplitz matrix and
collapsing the full n×n matrix to an explicit k×k integer kernel M uni full (n− 1,k):
SNF̸=1
(
D(Pk n ) ) = SNF̸=1 ( M uni full (n− 1,k) ) (k≥ 2, n≥ 2), (1)
where SNF̸=1(A) lists the non-unit invariant factors of A in divisibility order, retaining trailing
zeros. To keep the present paper entirely self-contained, Appendix A includes a complete proof
of (1).
Using (1), Frontier F82 [5] classified D(P 4 n ) across all 12 residues modulo 12 and proved the
universal even-k terminal SNF pyramid, while Frontier F83 [7] established the universal odd-k
terminal SNF pyramid of width 2k− 1, the universal even-k composite-h interior sub-pyramids
of width 2g− 1, and the sharp odd-k 2-adic dichotomy at n = qk + 2: for odd k≥ 3 (h := k− 1
even) and g := gcd(q + 1,h), when v2(q + 1) > v2(h) the matrix D(Pk qk+2+δ) forms a singular
width-(2g + 1) sub-pyramid [(q + 1)/2, 0g−|δ|] (|δ|≤ g), whereas when v2(q + 1) ≤ v2(h) the
center n = qk + 2 is nonsingular with 2-elementary torsion [2g−2, 2(q + 1)] (g ≥ 2) or [q + 1]
(g = 1). Frontier F83 left open two concrete problems:
1. (F83 Open Problem 2) For odd k ≥ 3 in the nonsingular 2-adic regime v2(q + 1) ≤
v2(h) with g ≥ 2, determine the exact SNF and F2-rank behavior of the off-center slices
D(Pk qk+2+δ) for 1 ≤|δ|≤g− 1.
2. (F83 Open Problem 1) Establish complete, closed-form, finite-residue integral SNF classi-
fications of D(P 5 n ) (modulo L5 = 40) and D(P 6 n ) (modulo P6 = 30) for all n≥ 2.
We solve both problems completely:
• Section 2 (Theorem 2.3 & Corollary 2.4): We prove that every odd-k nonsingular
2-adic peak (g≥ 2) sits atop an exact, symmetric width-(2g− 1) nonsingular 2-elementary
torsion pyramid whose 2-multiplicity decays linearly as (g− 2) −|δ| for |δ|≤g− 2, whose
factor of 2 drops off cleanly at the boundary |δ| = g− 1, and whose last invariant factor
is governed by the dual orbit weights c− + c+ = 2. At g = h, this produces a universal
half-period width-(2k− 3) 2-torsion pyramid for every odd k≥ 3.
• Section 3 (Theorem 3.1): We derive the complete 40-residue closed-form SNF of D(P 5 n )
for all n ≥ 2, proving that every residue is strictly aﬀine-linear in t = ⌊(n− 2)/40⌋ with
zero GCD splitting.
• Section 4 (Theorem 4.1): We derive the complete 30-residue closed-form SNF of D(P 6 n )
for all n ≥ 2 with zero GCD splitting, combining F82’s terminal pyramid and direct-
sum families, 14 constant 5 × 5 minor gcd = 1 quadratic cyclic residues (including the
sporadic nullity 5t2 + 3t at r = 12,t = 0), and explicit two-pivot GL6(Z) reductions for
r∈{5, 10, 15}.
• Section 5 & Appendices A–B: We document our standalone constructive Lean 4.36.0
core, our 1,307-check zero-float Python verification suite, the self-contained proof of (1)
(Appendix A), and all printed ±1 minor witnesses and explicit U4,V4 ∈ GL4(Z) transforms
(Appendix B).
2

Notation and the Universal z-Vector Identity
Fix k ≥ 2 and set h := k− 1. All k×k matrices are indexed 0-based by {0, 1,...,h}, with
standard basis vectors e0,...,eh ∈ Zk. For each s≥ 0, define us,vs ∈ Zk by
us :=
{∑h−1
i=0 ei −eh, k|s,
−eh−(s mod k), k ∤ s, vs := (−1)⌊s/h⌋eh−1−(s mod h) + 12|⌊s/h⌋eh, (2)
and define the k×k kernel
M uni full (N,k) := diag(Ih, 0) +
N−1∑
s=0
usvT s (N ≥ 1). (3)
A key structural tool throughout Section 2 is an elementary universal column-vector identity
satisfied by M uni full (N,k) for all N and k.
Lemma 1.1 (Universal z-Vector Identity). Let z := (−1,−1,...,−1, 2)T ∈ Zk. Then vT s z = 1
for every s≥ 0, and hence for every k≥ 2 and every N ≥ 1,
M uni full (N,k) z = (−1,...,−1, 0)T +
N−1∑
s=0
us. (4)
Proof. From (2), if ⌊s/h⌋ is even then vs = ej + eh for some 0 ≤j <h, giving vT s z = −1 + 2 = 1;
if ⌊s/h⌋ is odd then vs = −ej, giving vT s z = (−1)(−1) = 1. Multiplying (3) on the right by z
yields (4).
2 Universal Odd-k Nonsingular 2-Elementary Torsion Pyramids
Throughout this section, fix an odd integer k ≥ 3 (so h := k− 1 is even) and an integer q ≥ 0
in the nonsingular 2-adic regime
v2(q +1) ≤ v2(h), g := gcd(q +1,h) ≥ 2, d0 := h g, m := q + 1 g ≡ 1 (mod 2).
Write q + 1 = a0h + r0 with 0 ≤r0 <h (note g|r0), and also write q = Qh + R with 0 ≤R<h
(so Q = a0 and R = r0 − 1 when r0 ≥ 1, while Q = a0 − 1 and R = h− 1 when r0 = 0).
2.1 Pre-Collapsed Structure, Dual Orbit Weights, and Universal Oddness
For any integer offset δ∈{−(g−1),...,g−1}, let Aδ := TM uni full (qk +1+δ,k), where T ∈ SLk(Z)
is the fixed three-step row transform of [7]: (i) add row h to rows 0,...,h− 1; (ii) add row h− 1
to row h; (iii) for i = h− 1 down to 1, add row i− 1 to row i. Under T , each generator vector
transforms as
Tus =



−eh, s≡ 0 (mod k),
−(e0 + e1), s≡k− 1 (mod k),
−(eh−r + eh−r+1), 1 ≤r := s mod k≤h− 1,
(5)
where for r = 1 we interpret eh−1 + eh. Applying Lemma 1.1 at δ = 0 gives M uni full (qk + 1,k)z =
(0,..., 0,−(q + 1))T (since ∑qk s=0 us = (1,..., 1,−(q + 1))T ), and applying T yields
A0z =
(
−(q + 1), −2(q + 1), −2(q + 1), ..., −2(q + 1)
)T. (6)
Define wi := a0 if i ≥ r0 and wi := a0 + 1 if i < r0, together with the sign σi := (−1)q+1−wi
for all 0 ≤i≤h− 1. For each i∈{1,...,h− 1}, we derive row i of A0 directly from (2)–(5):
3

by (5), row i receives −vT s for all s ∈{0,...,qk} with s mod k ∈{h−i, h−i + 1} (i.e. pairs
sm = mk + h−i and s′ m = mk + h−i + 1 for m = 0,...,q− 1). For m = 0,...,q− 1, s′ m = sm + 1
and sm+1 = sm + k = sm + h + 1, so sm+1 = s′ m + h shifts ⌊s/h⌋ by +1 while keeping the
remainder modulo h identical; thus every inner pair vs′m + vsm+1 cancels identically in columns
0,...,h− 1 for 0 ≤ m ≤ q− 2, leaving only the two boundary terms −vT h−i −vT (q−1)k+h−i+1
on top of eT i + eT i−1 from T diag(Ih, 0). Since vh−i = ei−1 + eh cancels eT i−1 identically, and
(q− 1)k + h−i + 1 = qk−i = (q + a0)h + (r0 − 1 −i) satisfies ⌊(qk−i)/h⌋ = q + a0 = q + wi− 1
if i<r0 and q + a0 − 1 = q + wi − 1 if i≥r0 (with parity (−1)q+wi−1 = (−1)q+1−wi = σi, and
column index h− 1 − ((q−i) mod h) = (i− (q + 1)) mod h), every row i∈{1,...,h− 1} of A0
takes the exact two-term cyclic-shift form
(A0)i = eT i −σieT (i−(q+1)) mod h + ( −(q + 1) + 1 −σi 2 ) eT h (1 ≤i≤h− 1), (7)
while the bottom row is (A0)h = −(q + 1)eT h (since Tumk = −eh and Tumk+1 = −(eh−1 + eh)
telescope in columns 0,...,h − 1 with eT h−1 from T diag(Ih, 0) and sum to −(q + 1)eT h via
(A0)hz = −2(q + 1)). (The column-h entry of (7) likewise follows immediately from (A0)iz =
−1 + σi + 2(A0)i,h = −2(q + 1).) Note that (7) applies to 1 ≤ i ≤ h− 1, whereas σ0 is
used solely as the formal t = 0 factor in τ (0) t below; orbit elimination on orbit 0 uses only the
non-representative rows v(0) t with 1 ≤t≤d0 − 1.
Along each of the g orbits Cr :=
{
v(r) t := (r−t(q + 1)) mod h : 0 ≤t≤d0 − 1 } (0 ≤r<g),
define the cumulative sign product
τ (r) 0 := 1, τ (r) t :=
t−1∏
u=0
σv(r) u (1 ≤t≤d0).
As u runs over 0,...,d0 − 1, the number of indices v(r) u < r0 is exactly r0/g, so the full-orbit
product is
τ (r) d0 = (−1)d0(q+1)−d0a0−r0/g = (−1)d0(q+1)−(q+1)/g = (−1)m(h−1) = −1
because h is even and m = (q + 1)/g is odd. Now define the two fundamental dual orbit weights
(for the low-representative orbit starting at v0 = 1 and the high-representative orbit starting at
v0 = h−g + 1):
c− :=
d0−1∑
t=0
τ (1) t , c+ :=
d0−1∑
t=0
τ (h−g+1) t , (8)
together with the coupling entries
w− := 1−c−(q+1), w+ := 1−c+(q+1), u+ := −1−c−(q+1), u− := 1−c+(q+1). (9)
Lemma 2.1 (Dual Orbit-Weight Identity and Universal Oddness). Under v2(q + 1) ≤ v2(h)
and g = gcd(q + 1,h) ≥ 2:
(a) τ (r) t = τ (1) t for all 0 ≤r≤g− 1, and τ (h−g+r) t = τ (h−g+1) t for all 1 ≤r≤g− 1.
(b) ( Dual Orbit-Weight Identity) c− + c+ = 2.
(c) ( Universal Oddness) Both w− and w+ are odd integers.
Proof. (a) Since g|h and g|r0, every orbit element v(r) u (0 ≤r≤g− 1) satisfies v(r) u = v(0) u + r
with g | v(0) u and 0 ≤ r < g. Hence v(r) u < r0 ⇐⇒ v(0) u < r0, making σv(r) u independent
of r ∈ {0,...,g − 1}. The identical argument applies to h−g + r (1 ≤ r ≤ g − 1) since
v(h−g+r) u = v(h−g) u + r.
4

(b) If d0 = 1 then c− = c+ = 1 and c− + c+ = 2. Assume d0 ≥ 2 (so g ≤ r0 ≤ h−g). By
part (a), orbit h− 1 has the same τ -sequence as orbit h−g + 1, so it suﬀices to compare orbit 1
with orbit h− 1 under the reflection x↦→h−x on {1,...,h− 1}. For every 1 ≤t≤d0 − 1,
v(h−1) t = ( −1 −t(q + 1) ) mod h = h−v(1) d0−t.
Since r0 is a multiple of g and v(1) d0−t ≡ 1 (mod g), we have for all 1 ≤t≤d0 − 1:
v(h−1) t <r0 ⇐⇒ h−v(1) d0−t ≤r0 − 1 ⇐⇒ v(1) d0−t ≥h−r0 + 1 ⇐⇒ v(1) d0−t−1 <r0,
because v(1) d0−t = (v(1) d0−t−1 −r0) mod h wraps into [h−r0 + 1,h− 1] if and only if v(1) d0−t−1 <r0.
At t = 0, v(h−1) 0 = h− 1 ≥ r0 and v(1) d0−1 = 1 + r0 ≥ r0 (as r0 ≤ h−g implies 1 + r0 < h),
so σv(h−1) 0 = σv(1) d0−1 as well. Hence σv(h−1) t = σv(1) d0−1−t for all 0 ≤ t ≤ d0 − 1. Multiplying over
0 ≤u<t and using τ (1) d0 = ∏d0−1 j=0 σv(1) j = −1 yields, for every 1 ≤t≤d0 − 1,
τ (h−1) t =
t−1∏
u=0
σv(1) d0−1−u =
τ (1) d0
τ (1) d0−t = −τ (1) d0−t.
Summing over t = 0, 1,...,d0 − 1 (with τ (h−1) 0 = τ (1) 0 = 1) gives
c+ = 1 +
d0−1∑
t=1
τ (h−1) t = 1 −
d0−1∑
s=1
τ (1) s = 1 − (c−− 1) = 2 −c−.
(c) If q + 1 is even, then c±(q + 1) is even and w± = 1 −c±(q + 1) is odd. If q + 1 is odd,
then g = gcd(q + 1,h) is odd while h is even, so d0 = h/g is even; hence c± is a sum of an even
number of ±1’s, therefore even, and again w± is odd.
2.2 Exact Row-0 Telescoping Lemma
Before proving the full width-(2g−1) template theorem, we establish the exact collapsed row 0 of
Sq(k, 0) (where the kept representatives are reps− := (0, 1,...,g− 1) and keep− := reps−∪{h}).
Eliminating each non-representative column v(r) t (1 ≤t≤d0 − 1) from any kept row using row
v(r) t of A0 (which has +1 at v(r) t and −σv(r) t at v(r) t+1) replaces a unit entry eT v(r) t by:
eT v(r) t ≡
(d0−1∏
u=t
σv(r) u
)
eT r = −τ (r) t eT r (mod rows {v(r) t ,...,v(r) d0−1} and col h), (10)
with sum of row-elimination multipliers ∑d0−1 u=t ∏u−1 j=t σv(r) j = τ (r) t ∑d0−1 u=t τ (r) u (since τ (r) j ∈{±1}).
Lemma 2.2 (Exact Collapsed Row 0 of Sq(k, 0)). Let Sq(k, 0) be the (g + 1) × (g + 1) orbit-
collapsed matrix of A0 on keep− = (0, 1,...,g− 1,h), and let zkeep := (−1,...,−1, 2)T ∈ Zg+1.
Then
Sq(k, 0)0 =
(
1, +1, −1, +1, ..., (−1)g−2, α0 ) , (11)
where α0 ∈ Z is uniquely determined by
Sq(k, 0)0 ·zkeep =
(
(c+ − 1) −c−((g− 1) mod 2) ) (q + 1), (12)
or equivalently 2α0 −w−((g− 1) mod 2) = (c+ − 1)(q + 1) + 1.
5

Proof. By (2) and Step (i) of T , row 0 of A0 receives contributions only from s≡k− 1 (mod k),
i.e. sm = mk− 1 = mh + (m− 1) for m = 1,...,q:
(A0)0 = eT 0 −
q∑
m=1
vT mh+(m−1).
Since h is even, sm+h = sm + h(h + 1) shifts ⌊sm/h⌋ by the odd integer h + 1, so consecutive full
blocks of h terms cancel identically in columns 0,...,h− 1. Writing q = Qh + R (0 ≤R<h),
we obtain
(A0)0,j = δj,0 + 1j∈J (−1)j−1 (0 ≤j <h),
where J = {h−R,...,h− 1} if Q is even and J = {0,...,h−R− 1} if Q is odd (noting
(−1)h−j−1 = (−1)j−1 because h is even).
If d0 = 1 (so g = h, c− = c+ = 1, Q is even since m = (q+1)/h = Q+1 is odd, and R = h−1),
no orbit elimination occurs: Sq(k, 0)0 = (A0)0 directly has entries (1, +1,−1,..., +1,α0) with
(Sq(k, 0)0 ·zkeep) = −(q + 1) = (0 − 1 · 1)(q + 1), verifying (11)–(12).
Assume now d0 ≥ 2 (so r0 ≥ g ≥ 2, Q = a0, R = r0 − 1). Let τt := τ (0) t = τ (1) t (by
Lemma 2.1(a)) and set c(r) t := (A0)0,v(r) t . Since v(r) t = v(0) t + r and g | (h−r0), for every
1 ≤ r ≤ g− 1 and 1 ≤ t ≤ d0 − 1 we have v(r) t ∈ J ⇐⇒ v(1) t ∈ J with alternating sign
c(r) t = (−1)r−1c(1) t . Hence by (10), the collapsed column-r entry and total elimination multiplier
mr := ∑d0−1 t=1 c(r) t τt ∑d0−1 u=t τu satisfy
Sq(k, 0)0,r = (−1)r−1Sq(k, 0)0,1, mr = (−1)r−1m1 (1 ≤r≤g− 1), (13)
so ∑g−1 r=1 mr = ((g− 1) mod 2)m1. Moreover, v(0) t ∈J and v(1) t ∈J agree for all t≥ 2 with exact
opposite signs c(1) t = −c(0) t , and differ only at t = 1 (where v(0) 1 = h−r0 and v(1) 1 = h−r0 + 1).
Set ψt := (−1)tgτt (0 ≤ t ≤ d0 − 1). We claim that in all parity cases (g even or odd, Q
even or odd),
2c(0) t τt = ψt−1 −ψt (2 ≤t≤d0 − 1). (14)
Indeed, v(0) t ≡−tr0 (mod h) has parity (−1)tg (even when g is even; (−1)t when g is odd, since
g odd implies q + 1 and r0 are odd), so c(0) t = −(−1)tg1v(0) t ∈J and c(0) t τt = −ψt1v(0) t ∈J . On the
other hand, for t ≥ 2: if Q is even then v(0) t ∈ J ⇐⇒ v(0) t−1 < r0 ⇐⇒ σv(0) t−1 = −(−1)g ⇐⇒
ψt = −ψt−1, while v(0) t /∈ J ⇐⇒ ψt = +ψt−1; if Q is odd then v(0) t ∈ J ⇐⇒ v(0) t−1 ≥
r0 ⇐⇒ σv(0) t−1 = −(−1)g ⇐⇒ ψt = −ψt−1, while v(0) t /∈ J ⇐⇒ ψt = +ψt−1. In both cases
ψt−1 −ψt = −2ψt1v(0) t ∈J = 2c(0) t τt, proving (14).
Summing (14) from t = 2 to u immediately gives both (11) and (12):
• At t = d0 − 1, v(0) d0−1 = r0 ≥ r0, so τd0−1 = −σr0 = −(−1)q+1−Q. Evaluating the
telescoping sum P (d0 − 1) := ∑d0−1 t=1 c(0) t τt = c(0) 1 τ1 + ψ1−ψd0−1 2 gives P (d0 − 1) = 0
if Q is even (where c(0) 0 = 1, c(0) 1 = 0, c(1) 1 = (−1)h−r0 = (−1)g, τ1 = −(−1)g, and
ψ1 = ψd0−1) and P (d0 − 1) = −1 if Q is odd (where c(0) 0 = 0, c(0) 1 = −(−1)g, τ1 = (−1)g,
c(1) 0 = 1, c(1) 1 = 0, and ψ1 = ψd0−1). Hence Sq(k, 0)0,0 = c(0) 0 −P (d0 − 1) = 1 and
Sq(k, 0)0,1 = c(1) 0 −c(1) 1 τ1 + ψ1−ψd0−1 2 = +1 in all cases, proving (11) via (13).
• For the multiplier sum Mtot := ∑g−1 r=0 mr = m0 + ((g− 1) mod 2)m1: if g is even, then
m0 + m1 cancels completely for all t ≥ 2 (since c(1) t = −c(0) t ), leaving only the t = 1
6

term: m0 + m1 = −(c−− 1) = 1 −c− (whether Q is even or odd); if g is odd, then
Mtot = m0 = ∑d0−1 u=1 τuP (u) with P (u) = −1−ψu 2 in both parities of Q, so
2m0 = −
d0−1∑
u=1
τu −
d0−1∑
u=1
(−1)u = −(c−− 1) − (−1) = 2 −c− = c+
(because d0 = h/g is even when g is odd). In both parities of g, 2Mtot − 1 = (c+ − 1) −
c−((g− 1) mod 2). Since every non-representative row v satisfies (A0)vz = −2(q + 1) and
(A0)0z = −(q + 1) by (6), subtracting the orbit-elimination rows from (A0)0 yields
Sq(k, 0)0 ·zkeep = −(q + 1) + 2(q + 1)Mtot = (2Mtot − 1)(q + 1),
establishing (12). Finally, Sq(k, 0)0 ·zkeep = 2α0 −1−((g−1) mod 2) and w− = 1−c−(q+1)
immediately rearrange (12) to 2α0 −w−((g− 1) mod 2) = (c+ − 1)(q + 1) + 1.
2.3 The Universal Width-(2g − 1) 2-Torsion Pyramid Theorem
Define the positive- and negative-wing aﬀine invariants (for c := c−, so 2 −c = c+):
Λ+(d) := (1 + cd)(q + 1) + d, Λ−(d) := (1 + (2 −c)d)(q + 1) −d (0 ≤d≤g− 1). (15)
Theorem 2.3 (Universal Odd-k Nonsingular Width-(2g− 1) 2-Elementary Torsion Pyramids).
Let k≥ 3 be odd (h := k− 1 even), let q≥ 0 satisfy v2(q + 1) ≤v2(h) with g := gcd(q + 1,h) ≥ 2,
and let c := c− be the orbit weight (8). Then:
(a) ( Strict Nonsingularity) For every 1 ≤ d ≤ g− 1, both Λ+(d) ⁄= 0 and Λ−(d) ⁄= 0; hence
D(Pk qk+2+δ) is strictly nonsingular across the entire window |δ|≤g− 1.
(b) ( Exact Width-(2g− 1) 2-Torsion Pyramid) For every |δ|≤g− 1,
SNF̸=1
(
D(Pk qk+2+δ) ) =
{[
2(g−2)−|δ|, 2|Λsgn(δ)(|δ|)| ] , |δ|≤g− 2, [
|Λsgn(δ)(g− 1)|
]
(omitting 1 if |Λ| = 1), |δ| = g− 1,
(16)
where Λsgn(0)(0) := Λ+(0) = q + 1. In particular, corankF2 (D(Pk qk+2+δ)) = (g− 1) −|δ|
for all |δ|≤g− 2, and the factor of 2 drops off cleanly at the wing tips |δ| = g− 1 (giving
a purely cyclic cokernel).
Proof. Part (a). Since 1 ≤ d ≤ g − 1 < g ≤ q + 1, reducing (15) modulo q + 1 gives
Λ±(d) ≡±d⁄≡ 0 (mod q + 1), so Λ±(d) ⁄= 0 unconditionally.
Part (b). For the center δ = 0, collapsing A0 on keep− = (0, 1,...,g− 1,h) yields row 0
with leading entry 1 (Lemma 2.2), rows 1 ≤r ≤g− 1 equal to 2eT r + w−eT g (since eliminating
−σreT v(r) 1 adds +τ (r) t (A0)v(r) t for 1 ≤ t ≤ d0 − 1, giving diagonal entry 1 −τ (r) d0 = 2 and zkeep-
product −2(q + 1)−2(q + 1)(c−−1) = −2c−(q + 1) =⇒ (Sq(k, 0))r,g = 1−c−(q + 1) = w−), and
row g equal to −(q + 1)eT g . Because column 0 is e0, row 0 and column 0 decouple immediately
via unit pivot +1, leaving
( 2Ig−1 w−1g−1
0 −(q+1)
)
. Since g − 1 ≥ 1 and w− is odd (Lemma 2.1(c)),
clearing w− against 2 in the first row gives gcd(2,w−) = 1 and reduces the block over Z to
diag(1, 2g−2, 2(q + 1)), proving (16) at δ = 0. Fix now 1 ≤d≤g− 1.
Case 1: Positive wing δ = +d. Choose the high-representative index set reps+ := (0,h−
g + 1,...,h− 1) and keep+ := reps+ ∪{h} (indexed 0, 1,...,g). Advancing from N = qk + 1
to qk + 1 + d adds s = qk + 1,...,qk + d. By (5), each added term Tuqk+j = −(eh−j + eh−j+1)
(1 ≤ j ≤ d) modifies only rows h−d,...,h− 1,h — all of which lie in keep+. Thus every
7

non-representative row v /∈ keep+ of A+d is completely untouched and equals (A0)v, so the
exact orbit-elimination step along the g chains starting at reps+ applies verbatim and produces
the (g + 1) × (g + 1) matrix Sq(k, +d) unimodularly equivalent to A+d (up to unit factors).
We read off every row of Sq(k, +d) directly:
• Row 0 and Column 0: Row 0 is untouched by s = qk + 1,...,qk + d, and its col-0 entry
is 1 (by the same 0-orbit collapse as Lemma 2.2). Each added vector vqk+j (1 ≤j ≤d) is
supported at column h− 1 − ((q + j) mod h) = (h−j− (q + 1)) mod h = v(h−j) 1 , which
lies on orbit h−j ∈{h−d,...,h− 1} and never enters orbit 0. Consequently, column 0
of Sq(k, +d) is literally e0, eliminating row 0 and column 0 immediately.
• Rows 1 ≤ r ≤ g−d− 1: Untouched by the added terms; orbit collapse of (A0)h−g+r
along orbit h−g + r (whose τ -sum is c+ by Lemma 2.1(a)) adds +τ + t (A0)v(h−g+r) t for
1 ≤t≤d0 − 1, giving diagonal entry 1 −τ + d0 = 2 and zkeep-product
Sq(k, +d)r ·zkeep = −2(q + 1) − 2(q + 1)(c+ − 1) = −2c+(q + 1),
whence 2(Sq(k, +d))r,g−2 = −2c+(q +1) and (Sq(k, +d))r,g = 1−c+(q +1) = w+, yielding
2eT r + w+eT g .
• Row r = g−d (index h−d): Receives a single term −vT qk+d. Because r0 ≤h−g <h−d,
we have wh−d = a0 and σh−d = (−1)q+1−a0 . Meanwhile qk + d = qh + (q + d) satisfies
q + d = a0h + (r0 + d− 1) with 0 ≤r0 + d− 1 <h (both when r0 ≥g and when r0 = 0),
so ⌊(qk + d)/h⌋ = q + a0 and the leading sign of vqk+d is (−1)q+a0 = −σh−d. Hence
−vT qk+d has leading entry +σh−d at v(h−d) 1 , cancelling −σh−deT v(h−d) 1 in (A0)h−d identically
(for both d0 ≥ 2 and d0 = 1) and leaving row g−d already collapsed as eT g−d − (q + 1)eT g
(verified by (A+d)h−dz = −2(q + 1) − 1 = −1 + 2(−(q + 1))).
• Rows g−d + 1 ≤ r ≤ g− 1 (index h−j, 1 ≤ j ≤ d− 1): Receive −vT qk+j −vT qk+j+1.
By the identical calculation, −vT qk+j cancels (A0)h−j’s own non-representative entry, while
−vT qk+j+1 has leading entry +σh−j−1 = +τ + 1 at v(h−j−1) 1 (on orbit h−j− 1, representative
r − 1). When d0 ≥ 2, (10) reduces +τ + 1 eT v(h−j−1) 1 to (+τ + 1 )(−τ + 1 )eT r−1 = −eT r−1 with
elimination multiplier sum τ + 1 ·τ + 1 (c+ − 1) = c+ − 1; checking via zkeep gives (A+d)h−jz =
−2(q + 1) − 2, hence
Sq(k, +d)r ·zkeep = −2(q + 1) − 2 + 2(q + 1)(c+ − 1)
= 2(c+ − 2)(q + 1) − 2 = −2c−(q + 1) − 2 = 2u+,
and since (−eT r−1 + eT r ) ·zkeep = 0, the column-g entry is u+ = −1 −c−(q + 1). When
d0 = 1, v(h−j−1) 1 = h−j− 1 directly with c+ = c− = 1 and σh−j−1 = −1, yielding the
same row −eT r−1 + eT r + u+eT g .
• Row g (index h): Receives −vT qk+1 on top of (A0)h = −(q + 1)eT h . By the exact same
computation on orbit h− 1 (representative g− 1), this collapses to −eT g−1 + u+eT g .
Now drop row 0 and column 0 (pivot +1), leaving a g ×g block on rows/columns 1,...,g.
Adding row j to row j + 1 sequentially for j = g−d,g−d + 1,...,g− 1 clears every subdiagonal
−1 and accumulates the column-g entry in row g to
−(q + 1) + du+ = −(q + 1) + d(−1 −c−(q + 1)) = − ( (1 + cd)(q + 1) + d ) = −Λ+(d),
8

leaving Id in rows/columns g−d,...,g− 1 (decoupled from rows 1,...,g−d− 1 and row g)
and the remaining (g−d) × (g−d) block
(2Ig−1−d w+1g−1−d
0 −Λ+(d)
)
.
If d = g− 1, this is the 1 × 1 matrix [−Λ+(g− 1)], whose non-unit SNF is [|Λ+(g− 1)|] (omitting
1 if |Λ+(g− 1)| = 1). If 1 ≤ d ≤ g− 2, then g− 1 −d ≥ 1 and w+ is odd by Lemma 2.1(c):
clearing w+ against 2 in the first row produces gcd(2,w+) = 1, reducing the (g−d) × (g−d)
block over Z to diag(1, 2g−2−d, 2|Λ+(d)|). This proves (16) on the positive wing.
Case 2: Negative wing δ = −d. Choose the low-representative set reps− = (0, 1,...,g− 1)
and keep− = reps−∪{h}. Retreating from N = qk + 1 to qk + 1 −d removes s = qk (with
Tuqk = −eh) and, for d≥ 2, removes s = qk− 1,...,qk− (d− 1) (with Tuqk−j = −(ej−1 + ej)
for 1 ≤j ≤d− 1). Thus every modified row lies in {0, 1,...,d− 1,h}⊂ keep−, leaving all non-
representative rows v /∈ keep− untouched. Reading off every row of the collapsed (g + 1)×(g + 1)
matrix Sq(k,−d) via the same zkeep-verified orbit collapse:
• Row g (index h): Receives +vT qk on top of (A0)h = −(q + 1)eT h . When d0 ≥ 2, q =
a0h + r0 − 1 gives ⌊qk/h⌋ = q + a0 and σ0 = (−1)q+1−(a0+1) = (−1)q+a0 = τ− 1 , so +vT qk has
+τ− 1 at v(0) 1 ; eliminating along orbit 0 maps it to (+τ− 1 )(−τ− 1 )eT 0 = −eT 0 with multiplier sum
c−−1, and (A−d)hz = −2(q+1)+1 yields Sq(k,−d)gzkeep = 1−2(q+1)+2(q+1)(c−−1) =
1 − 2c+(q + 1), so Sq(k,−d)g = −eT 0 −c+(q + 1)eT g . When d0 = 1 (r0 = 0, a0 odd, q odd),
⌊qk/h⌋ = q + a0 − 1 is odd so +vT qk = −eT 0 directly with c+ = 1, giving the same
−eT 0 − (q + 1)eT g .
• Rows d≤r≤g− 1: Untouched, hence 2eT r + w−eT g .
• Row r = d− 1 (when d ≥ 2): Receives +vT qk−(d−1), which cancels −σd−1eT v(d−1) 1 in
(A0)d−1 identically (for d0 ≥ 2, since r0 − 1 − (d− 1) ≥ 0 gives leading sign σd−1; for
d0 = 1, +vT qk−(d−1) = −eT d−1 reduces 2eT d−1 to eT d−1), yielding eT d−1 + (1 − (q + 1))eT g
(verified by (A−d)d−1z = −2(q + 1) + 1 = −1 + 2(1 − (q + 1))).
• Rows 1 ≤r ≤d− 2 (when d≥ 3): Receive +vT qk−r + vT qk−r−1; the first cancels (A0)r’s
own non-representative term, and the second eliminates along orbit r + 1 to −eT r+1 with
multiplier sum c−− 1, yielding eT r −eT r+1 + u−eT g (since (A−d)rz = −2(q + 1) + 2 gives
Sq(k,−d)rzkeep = 2 − 2(q + 1) + 2(q + 1)(c−− 1) = 2(1 −c+(q + 1)) = 2u−).
• Row 0: For d = 1, row 0 is untouched, so Sq(k,−1)0 = Sq(k, 0)0 from Lemma 2.2. For
d ≥ 2, row 0 receives only +vT qk−1, whose elimination along orbit 1 adds −eT 1 and shifts
Sq(k,−d)0zkeep by +1 + 2(c−− 1)(q + 1) = 1 + 2(1 −c+)(q + 1); since −eT 1 ·zkeep = +1,
column g shifts by ∆α = (1 −c+)(q + 1). Thus for d≥ 2:
Sq(k,−d)0 =
(
1, 0, −1, +1, ..., (−1)g−2, α0 + (1 −c+)(q + 1) ) .
Now perform exact elimination on row 0 of Sq(k,−d): first add row g (−eT 0 −c+(q+1)eT g ) to row 0
to clear column 0 (decoupling row g and column 0 via unit pivot −1); next, for r = 1,...,d− 1
sequentially, clear column r of row 0 using row r (decoupling rows/columns 1,...,d− 1 via unit
pivots +1). Let m := g−d ≥ 1. Because rows g, 1,...,d− 1 vanish on columns d,...,g− 1,
the remaining (m + 1) × (m + 1) block on rows {0,d,...,g− 1} and columns {d,...,g− 1,g} is
Rd :=
(sd sd+1 ··· sg−1 βd
2Im w−1m
)
, sr = (−1)r−1 (d≤r≤g− 1).
We evaluate the exact scalar ∆d := 2βd −w−∑g−1 r=dsr directly:
9

• For d = 1: only row g was added, so β1 = α0 −c+(q + 1) and ∑g−1 r=1 sr = (g− 1) mod 2.
Using Lemma 2.2 (2α0 −w−((g− 1) mod 2) = (c+ − 1)(q + 1) + 1),
∆1 = 2α0 − 2c+(q + 1) −w−((g− 1) mod 2) = −(1 + c+)(q + 1) + 1 = −Λ−(1).
• For d≥ 2: after adding row g, row 0 has entry 0 in column 1, entry (−1)r−1 in columns
2 ≤ r ≤ g− 1, and entry α0 + (1 − 2c+)(q + 1) in column g. When d = 2, column 1 is
already 0, so no further elimination occurs: β2 = α0 + (1 − 2c+)(q + 1) and ∑g−1 r=2 sr =
((g− 1) mod 2) − 1, whence c− + c+ = 2 gives
∆2 = 2α0 + 2(1 − 2c+)(q + 1) −w−((g− 1) mod 2) + w−
= (1 − 3c+ + 1 −c−)(q + 1) + 2 = − ( (1 + 2c+)(q + 1) − 2 ) = −Λ−(2).
For d≥ 3, eliminating columns 2, 3,...,d− 1 sequentially using eT r −eT r+1 + u−eT g (2 ≤r≤
d− 2) and eT d−1 + (1 − (q + 1))eT g produces cumulative pivots a2 = −1, a3 = +1 − 1 = 0,
a4 = −1, a5 = 0, …, i.e. ar = −1 for even r and ar = 0 for odd r:
– For even d = 2ℓ (ℓ ≥ 2), only the even rows r = 2, 4,..., 2ℓ− 2 are added (adding
(ℓ−1)u− to β2), while ∑g−1 r=2ℓsr = ∑g−1 r=2 sr is unchanged because pairs s2j +s2j+1 = 0
cancel; hence
∆2ℓ = ∆2 + 2(ℓ− 1)(1 −c+(q + 1)) = − ( (1 + 2ℓc+)(q + 1) − 2ℓ ) = −Λ−(2ℓ).
– For odd d = 2ℓ + 1 (ℓ≥ 1), the additional even row r = 2ℓ = d− 1 adds 1 − (q + 1) to
β2ℓ while dropping s2ℓ = −1 increases ∑g−1 r=dsr by +1 (subtracting w− = 1−c−(q +1)
from ∆); hence
∆2ℓ+1 = ∆2ℓ +2(1−(q +1))−(1−c−(q +1)) = ∆2ℓ−c+(q +1)+1 = −Λ−(2ℓ+1).
Finally, we compute SNF̸=1(Rd): if m = 1 (d = g − 1), then Rg−1 =
(sg−1 βg−1
2 w−
)
has unit
pivot sg−1 = ±1 and determinant sg−1w−− 2βg−1 = −∆g−1 = Λ−(g− 1), so SNF̸=1(Rg−1) =
[|Λ−(g− 1)|] (omitting 1). If m≥ 2 (1 ≤d≤g− 2), then the top-left entry sd = ±1 is a unit
pivot; eliminating row 0 and column 0 of Rd leaves an m×m matrix whose rows 1,...,m− 1
are 2eT j + w−eT m (1 ≤j ≤m− 1) and whose bottom row is −2sd ∑m−1 j=1 sd+jeT j + (w−− 2sdβd)eT m.
Adding sdsd+j times row j (1 ≤j ≤m− 1) to the bottom row clears all columns 1,...,m− 1
and sets the (m,m) entry to
w−− 2sdβd + sdw−
m−1∑
j=1
sd+j = −sd
(
2βd −w−
g−1∑
r=d
sr
)
= sdΛ−(d),
leaving
( 2Im−1 w−1m−1
0 sdΛ−(d)
)
. Since m− 1 = g− 1 −d ≥ 1 and w− is odd (Lemma 2.1(c)), this
reduces over Z to diag(1, 2g−2−d, 2|Λ−(d)|), completing the proof of Theorem 2.3.
Corollary 2.4 (Universal Half-Period Width-(2k− 3) 2-Torsion Pyramid). For every odd k≥ 3
(h := k− 1, Lk := 2kh) and every t≥ 0, set q + 1 := (2t + 1)h (so g = h, d0 = 1, c− = c+ = 1,
centered at n0(t) := qk + 2 = tLk + Lk/2 −h + 1, exact half-period distance Lk/2 from the
terminal nullity apex of [7]). Then for every |δ|≤h− 1 = k− 2,
SNF̸=1
(
D(Pk n0(t)+δ) ) =
{[
2(h−2)−|δ|, 2 ( (|δ| + 1)(2t + 1)h + δ )] , |δ|≤h− 2,
[
h(2t + 1)h + δ
]
, |δ| = h− 1.
Proof. At g = h, d0 = 1 forces c− = c+ = 1, so Λ±(|δ|) = (|δ| + 1)(2t + 1)h±|δ| = (|δ| + 1)(2t +
1)h + δ > 1 for all t≥ 0 and |δ|≤h− 1. Substituting into Theorem 2.3(b) yields the formula
immediately.
10

−10 −5 0 5 10
Offset δ = n − (qk + 2)
0
2
4
6
8
10
Multiplicity of factor 2 in SNF ≠ 1
(a) Universal 2-Elementary Torsion Pyramids (Thm. 2.3)
k = 5, q + 1 = 4 (g = 4, width 7, peak 2-mult = 2)
k = 9, q + 1 = 8 (g = 8, width 15, peak 2-mult = 6)
k = 13, q + 1 = 12 (g = 12, width 23, peak 2-mult = 10)
−6 −4 −2 0 2 4 6
Offset δ = n − (qk + 2)
0
20
40
60
80
100
120
Largest invariant factor dmax (D(Pk qk + 2 + δ))
(b) Wing Slopes & Factor-2 Drop at |δ| = g − 1 (Thm. 2.3)
k = 9, q + 1 = 8, g = 8 (c − = c + = 1)
k = 13, q + 1 = 6, g = 6 (c − = 0, c + = 2)
k = 13, q + 1 = 4, g = 4 (c − = −1, c + = 3)
Figure 1: Theorem 2.3 and Corollary 2.4: (a) symmetric width-(2g− 1) 2-elementary torsion
multiplicity (g− 2) −|δ| for k = 5, 9, 13; (b) dual-weight wing slopes 2|Λ±(|δ|)| and the exact
factor-2 drop at the wing tips |δ| = g− 1.
3 Complete 40-Residue Closed-Form SNF of D(P 5 n )
For k = 5 (h = 4, L5 = 2kh = 40), every integer n ≥ 2 writes uniquely as n = 40t + r + 1
(N = n− 1 = 40t + r) with t ≥ 0 and r ∈{1, 2,..., 40}. Because us has period 5, vs has
period 2h = 8, and gcd(5, 8) = 1, summing (3) over one period s = r,...,r + 39 gives by CRT
factorization
∆(5) full := M uni full (r + 40, 5) −M uni full (r, 5) =
( 4∑
a=0
ua
)( 7∑
b=0
vT b
)
= (−e4)(4eT 4 ) = −4e4eT 4 , (17)
so M uni full (40t + r, 5) = M uni full (r, 5) − 4te4eT 4 for all t ≥ 0 and 1 ≤ r ≤ 40. In particular, every
4 × 4 minor of M uni full (40t + r, 5) that avoids the (4, 4) entry is strictly independent of t, and
det M uni full (40t + r, 5) is aﬀine-linear in t.
Theorem 3.1 (Complete Closed-Form Integral SNF of D(P 5 n ) for All n ≥ 2). Write n =
40t + r + 1 with t ≥ 0 and r ∈ {1,..., 40}. For every residue r, SNF̸=1(D(P 5 n )) is given
unconditionally for all t≥ 0 by Table 1 (omitting the entry 1 when r = 1,t = 0, i.e. n = 2). In
particular, every single residue modulo 40 is strictly aﬀine-linear in t with zero GCD splitting
across t≥ 0.
Proof. We partition the 40 residues into four disjoint classes, proving each unconditionally for
all t≥ 0 directly from (17) without external unproved lemmas:
1. Terminal Pyramid (9 residues, r = 32,..., 40): Write r = 36 + δ (|δ|≤ 4). Diag-
onalizing the t-independent leading 4 × 4 block of M uni full (r, 5) via U4,V4 ∈ GL4(Z) and
conjugating by U4 ⊕ [1], V4 ⊕ [1] leaves −4te4eT 4 invariant and yields leading diagonal
diag(1|δ|, 04−|δ|) with zeros in entries (i, 4) and (4,j) for all |δ|≤ i,j ≤ 3 (certified en-
trywise in Suite 2 of Section 5). Eliminating the |δ| unit pivots leaves the exact (4, 4)
Schur complement Br(0)4,4 −∑|δ|−1 i=0 Br(0)4,iBr(0)i,4 − 4t = −4 − 4t = −4(t + 1), proving
SNF̸=1(D(P 5 n )) = [4(t + 1), 04−|δ|] for all t≥ 0 (consistent with [7, Theorem 2.1]).
2. Half-Period 2-Torsion Pyramid (7 residues, r = 13,..., 19): Here N = 40t + 16 + δ
(q = 8t + 3, q + 1 = 4(2t + 1), |δ|≤ 3). Corollary 2.4 directly gives [2, 2, 16t + 8] at δ = 0
(r = 16), [2, 32t + 16 + 2δ] at δ = ±1 (r = 15, 17), [48t + 24 + 2δ] at δ = ±2 (r = 14, 18),
and [32t + 16 + δ] at δ = ±3 (r = 13, 19).
11

Table 1: Complete 40-residue closed-form integral SNF of D(P 5 40t+r+1) for all t≥ 0 (Theorem 3.1;
omit 1 at r = 1,t = 0). Proof regimes: C = constant 4 × 4 minor gcd = 1 (20 residues); S =
explicit two-pivot GL5(Z) reduction (4 residues); 2T = Corollary 2.4 (7 residues); TP = F83
terminal pyramid (9 residues).
r SNF̸=1(D(P 5 40t+r+1)) Regime r SNF̸=1(D(P 5 40t+r+1)) Regime
1 [8t + 1] C 21 [8t + 5] C
2 [12t + 2] C 22 [4t + 2] C
3 [16t + 3] C 23 [4t + 2, 0] S
4 [20t + 4] C 24 [4t + 2] C
5 [24t + 5] C 25 [8t + 5] C
6 [16t + 4] S 26 [16t + 12] S
7 [8t + 3] C 27 [24t + 19] C
8 [4t + 2] C 28 [20t + 16] C
9 [4t + 2, 0] S 29 [16t + 13] C
10 [4t + 2] C 30 [12t + 10] C
11 [8t + 3] C 31 [8t + 7] C
12 [20t + 8] C 32 [4t + 4] TP
13 [32t + 13] 2T 33 [4t + 4, 0] TP
14 [48t + 20] 2T 34 [4t + 4, 02] TP
15 [2, 32t + 14] 2T 35 [4t + 4, 03] TP
16 [2, 2, 16t + 8] 2T 36 [4t + 4, 04] TP
17 [2, 32t + 18] 2T 37 [4t + 4, 03] TP
18 [48t + 28] 2T 38 [4t + 4, 02] TP
19 [32t + 19] 2T 39 [4t + 4, 0] TP
20 [20t + 12] C 40 [4t + 4] TP
3. Generic Cyclic Residues (20 residues): For r∈{1..5, 7, 8, 10..12}∪{20..22, 24, 25, 27..31},
because ∆(5) full = −4e4eT 4 , every 4 × 4 minor of M uni full (40t + r, 5) avoiding (4, 4) is in-
dependent of t. For each of these 20 residues, Table 4 (Appendix B) exhibits an ex-
plicit t-independent 4 × 4 submatrix of M uni full (r, 5) whose determinant equals ±1 (cer-
tified in Suite 2). Consequently, the fourth determinantal divisor is D4(t) = 1 for
all t ≥ 0. Since det M uni full (40t + r, 5) is aﬀine-linear in t and equals ±(brt + ar) with
br > 0 and ar > 0 (verified from t = 0, 1), we have brt + ar > 0 for all t ≥ 0, forcing
SNF̸=1(M uni full (40t + r, 5)) = [brt + ar] (omitting 1 at r = 1,t = 0).
4. Four Special Residues (r ∈{6, 9, 23, 26}): For each r, applying the explicit matrices
U4,V4 ∈ GL4(Z) printed in Appendix B via U5 := U4 ⊕ [1], V5 := V4 ⊕ [1] leaves −4te4eT 4
invariant and transforms M uni full (40t + r, 5) into Br(t) := U5M uni full (40t + r, 5)V5:
• r = 9: B9(t) has rows (1, 0, 0, 0, 1), (0, 1, 0, 0, 0), (0, 0, 1, 0, 1), (0, 0, 0, 0, 0), (0, 0, 1, 0,−1−
4t). Subtracting row 2 from row 4 leaves (0, 0, 0, 0,−(4t + 2)), giving SNF̸=1 =
[4t + 2, 0] for all t≥ 0.
• r = 23: B23(t) has rows (1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (0, 0, 1, 0,−1), (0, 0, 0, 0, 0), (1, 1, 0, 0,−2−
4t). Subtracting rows 0 and 1 from row 4 gives SNF̸=1 = [4t + 2, 0] for all t≥ 0.
• r = 6: Rows 0, 1 of B6(t) are (1, 0, 0, 0, 1) and (0, 1, 0, 0, 1) with zeros in rows 2..4,
cols 0..1, isolating the 3 × 3 block
K6(t) =


2 0 −1
0 2 1
1 1 −1 − 4t

.
Pivoting on (0, 2) = −1 (adding row 0 to row 1 and subtracting (1 + 4t) times row 0
from row 2) reduces the remaining 2 × 2 block to
( 2 2
−1−8t 1
)
, which has unit pivot +1
and determinant 16t + 4; hence SNF̸=1 = [16t + 4] for all t≥ 0.
12

5 10 15 20 25 30 35 40
Residue r ∈ {1, … , 40} (n = 40t + r + 1)
0
10
20
30
40
50
Linear slope br in dmax = brt + ar
(a) Exact Affine Slopes Across All 40 Residues of D(P5 n )
5 10 15 20 25 30 35 40
Residue r ∈ {1, … , 40} (n = 40t + r + 1)
0
1
2
3
4
Nullity / 2-torsion multiplicity
(b) Nullity & Half-Period 2-Torsion Architecture of D(P5 n )
Nullity ν(D(P5 n )) (terminal & r = 9, 23)
2-torsion mult. (half-period r = 15, 16, 17)
Figure 2: Complete 40-residue SNF landscape of D(P 5 n ) (Theorem 3.1): (a) exact aﬀine slopes
br in dmax = brt + ar across all 40 residues; (b) exact nullity peaks (terminal pyramid r = 32..40
and special residues r = 9, 23) alongside the half-period 2-torsion pyramid (r = 15, 16, 17).
• r = 26: Clearing columns 0, 1 from row 4 using rows 0, 1 ((1, 0, 0, 0, 0) and (0, 1, 0, 0, 0))
isolates
K26(t) =


2 0 1
0 2 1
1 −1 −3 − 4t

.
Pivoting on (0, 2) = 1 yields
( −2 2
7+8t −1
)
, which has unit pivot −1 and determinant
−(16t + 12); hence SNF̸=1 = [16t + 12] for all t≥ 0.
4 Complete 30-Residue Closed-Form SNF of D(P 6 n )
For k = 6 (h = 5, P6 = kh = 30), write n = 30t + r + 1 (N = n− 1 = 30t + r) with t ≥ 0
and r∈{1,..., 30}. Because us has period 6, vs has period 2h = 10, and lcm(6, 10) = 30 with
gcd(6, 10) = 2, splitting s ∈{0,..., 29} into even and odd indices shows that the period shift
∆(6) full := M uni full (r+30, 6)−M uni full (r, 6) is independent of r and has exact rank 2, so M uni full (30t+r, 6) =
M uni full (r, 6) + t∆(6) full. Explicitly, the fixed unimodular matrices U∆,V∆ ∈ GL6(Z) given by
U∆ =


−1 0 1 0 0 0
0 0 0 1 0 0
−1 0 0 0 1 0
0 1 0 0 0 0
1 0 0 0 0 0
−3 0 0 0 0 −1

 , V∆ =


0 0 0 1 0 0
1 −1 1 1 0 1
1 0 0 0 0 0
0 1 0 0 0 0
0 0 1 0 0 0
0 0 0 0 1 2

 (18)
satisfy | det U∆| = | det V∆| = 1 and align the period shift identically to
U∆∆(6) fullV∆ = diag(0, 0, 0, 0, 1, 5). (19)
Thus every 5 × 5 minor of B(6) r (t) := U∆M uni full (30t + r, 6)V∆ that avoids both (4, 4) and (5, 5) is
strictly independent of t, and det B(6) r (t) is at most quadratic in t.
Theorem 4.1 (Complete Closed-Form Integral SNF of D(P 6 n ) for All n ≥ 2). Write n =
30t + r + 1 with t ≥ 0 and r ∈ {1,..., 30}. For every residue r, SNF̸=1(D(P 6 n )) is given
13

Table 2: Complete 30-residue closed-form integral SNF of D(P 6 30t+r+1) for all t≥ 0 (Theorem 4.1;
omit 1’s at t = 0; retain 0 at r = 12,t = 0). Regimes: C = constant 5 × 5 minor gcd = 1 (14
residues); S = explicit two-pivot GL6(Z) reduction (3 residues); DS = F82 direct-sum GCD-
circulant (4 residues); TP = F82 even-k terminal pyramid (9 residues).
r SNF̸=1(D(P 6 30t+r+1)) Regime r SNF̸=1(D(P 6 30t+r+1)) Regime
1 [5t + 1, 5t + 1] DS 16 [45t2 + 63t + 22] C
2 [35t2 + 17t + 2] C 17 [40t2 + 58t + 21] C
3 [40t2 + 22t + 3] C 18 [35t2 + 53t + 20] C
4 [45t2 + 27t + 4] C 19 [5t + 4, 5t + 4] DS
5 [3t + 1, 15t + 5] S 20 [15t2 + 27t + 12] C
6 [45t2 + 33t + 6] C 21 [t + 1, 5(t + 1)] TP
7 [5t + 2, 5t + 2] DS 22 [t + 1, 5(t + 1), 0] TP
8 [5t2 + 7t + 2] C 23 [t + 1, 5(t + 1), 02] TP
9 [2t + 1] C 24 [t + 1, 5(t + 1), 03] TP
10 [2t + 1, 0] S 25 [t + 1, 5(t + 1), 04] TP
11 [2t + 1] C 26 [t + 1, 5(t + 1), 03] TP
12 [5t2 + 3t] C 27 [t + 1, 5(t + 1), 02] TP
13 [5t + 3, 5t + 3] DS 28 [t + 1, 5(t + 1), 0] TP
14 [45t2 + 57t + 18] C 29 [t + 1, 5(t + 1)] TP
15 [3t + 2, 15t + 10] S 30 [15t2 + 33t + 18] C
unconditionally for all t ≥ 0 by Table 2 (omitting any entry equal to 1, which occurs at t = 0
for r ∈{1, 5, 9, 10, 11, 21..29}, and retaining the sporadic 0 at r = 12,t = 0, i.e. n = 13). In
particular, every single residue modulo 30 has zero GCD splitting across all t≥ 0.
Proof. We partition the 30 residues into four disjoint classes, proving each unconditionally for
all t≥ 0 directly from (18)–(19) without external unproved lemmas:
1. Terminal Pyramid (9 residues, r = 21,..., 29): Write r = 25 + δ (|δ|≤ 4). Diago-
nalizing the t-independent leading 4 × 4 block of B(6) r (0) via U4,V4 ∈ GL4(Z) and conju-
gating by U4 ⊕I2, V4 ⊕I2 leaves diag(0, 0, 0, 0,t, 5t) invariant and produces leading diag-
onal diag(1|δ|, 04−|δ|) with zero coupling on rows/columns |δ|,..., 3 against columns/rows
4, 5 (certified in Suite 3). Eliminating the |δ| unit pivots yields the exact lower-right
2 × 2 Schur complement diag(t + 1, 5(t + 1)) in all 9 cases, proving SNF̸=1(D(P 6 n )) =
[t + 1, 5(t + 1), 04−|δ|] (omitting 1 at t = 0) for all t≥ 0 (consistent with [5, Theorem 4.1]).
2. Direct-Sum GCD-Circulant Family (4 residues, r ∈{1, 7, 13, 19}): For r = 6j− 5
(j ∈{1, 2, 3, 4}), conjugating B(6) r (t) by U4 ⊕I2, V4 ⊕I2 diagonalizes the leading 4 × 4
block to diag(1, 1, 1, 5). Eliminating the three unit pivots 0, 1, 2 isolates an exact 3 × 3
Schur block Sj(t) (certified entrywise in Suite 3):
S1(t) =


5 2 5
2 t + 1 2
−5 −2 5t− 4

, S2(t) =


5 2 5
−1 t −1
5 2 5t + 7

,
S3(t) =


5 2 5
1 t + 1 1
−5 −2 5t− 2

, S4(t) =


5 2 5
−2 t −2
5 2 5t + 9

.
Applying R2 ←R2 + (−1)j−1R0 and C2 ←C2 −C0 decouples each Sj(t) immediately into( 5 2
aj t+bj
)
⊕ [5t + j] with (aj,bj) ∈{(2, 1), (−1, 0), (1, 1), (−2, 0)}. Since gcd(5, 2) = 1 and
det
( 5 2
aj t+bj
)
= 5t + j in all four cases, each block reduces over Z to diag(1, 5t + j, 5t + j)
for all t≥ 0 (consistent with [5, Theorem 4.2]).
14

3. Generic Quadratic/Linear Cyclic Residues (14 residues): For r∈{2..4, 6, 8, 9, 11, 12}∪
{14, 16..18, 20, 30}, by (19), every 5 × 5 minor of B(6) r (t) avoiding (4, 4) and (5, 5) is in-
dependent of t. For each of these 14 residues, Table 4 (Appendix B) exhibits an explicit
t-independent 5×5 submatrix of B(6) r (0) whose determinant equals ±1 (certified in Suite 3).
Hence the fifth determinantal divisor is D5(t) = 1 for all t≥ 0. Because det B(6) r (t) is at
most quadratic in t and equals ±(c2t2 + c1t + c0) with c2 ≥ 0, c1 > 0, c0 ≥ 0 (determined
uniquely from t = 0, 1, 2), we have c2t2 + c1t + c0 ≥ 0 for all t≥ 0 (vanishing exclusively
at r = 12,t = 0, where 5t2 + 3t = 0 produces the unique sporadic nullity n = 13), forcing
SNF̸=1(B(6) r (t)) = [c2t2 + c1t + c0] (omitting 1).
4. Three Special Residues (r ∈ {5, 10, 15}): Applying the explicit matrices U4,V4 ∈
GL4(Z) printed in Appendix B via U4 ⊕I2, V4 ⊕I2 leaves diag(0, 0, 0, 0,t, 5t) invariant
and yields Cr(t):
• r = 10: C10(t) has rows (1, 0, 0, 0,−1,−3), (0, 1, 0, 0,−2,−5), (0, 0, 0, 0,−1,−2),
(0, 0, 0, 0, 0, 0), (−1, 0, 0, 0,t + 1, 2), (2, 0,−1,−1,−2, 5t− 4). Adding row 0 to row 4
gives (0, 0, 0, 0,t,−1), and subtracting 2 times row 0 from row 5 gives (0, 0,−1,−1, 0, 5t+
2), which decouples via the unique column-2 pivot −1 (leaving column 3 identically
zero). What remains on rows {2, 4} and columns {4, 5} is
(−1 −2
t −1
)
⊕ [0], which has
unit pivot −1 and determinant 2t + 1; hence SNF̸=1 = [2t + 1, 0] (omitting 1 at t = 0)
for all t≥ 0.
• r = 5: Rows 0, 1 of C5(t) decouple immediately, leaving the lower-right 4 × 4 block
Q5(t) =


3 0 2 5
0 3 0 1
1 1 t + 1 2
−3 −2 −2 5t− 4

.
Pivoting on (1, 3) = 1 (clearing column 3 from rows 0, 2, 3) yields the 3 × 3 block


3 −15 2
1 −5 t + 1
−3 10 − 15t −2

.
Pivoting next on (1, 0) = 1 (subtracting 3 times row 1 from row 0, and adding 3
times row 1 to row 2) reduces the remaining 2 × 2 block directly to
( 0 −(3t + 1)
−(15t + 5) 3t + 1
)
∼GL2(Z) diag(3t + 1, 15t + 5),
proving SNF̸=1 = [3t + 1, 15t + 5] (omitting 1 at t = 0) for all t≥ 0.
• r = 15: Clearing columns 0, 1 from rows 4, 5 of C15(t) using rows 0, 1 ((1, 0, 0, 0, 0, 1)
and (0, 1, 0, 0, 0,−1)) isolates the 4 × 4 block
Q15(t) =


3 0 1 4
0 3 1 3
0 1 t + 1 1
−1 −2 −1 5t

.
Pivoting on (3, 0) = −1 (adding 3 times row 3 to row 0) leaves
(−6 −2 15t+4
3 1 3
1 t+1 1
)
.
Pivoting next on (2, 0) = 1 (adding 6 times row 2 to row 0, and subtracting 3 times
15

5 10 15 20 25 30
Residue r ∈ {1, … , 30} (n = 30t + r + 1)
0
10
20
30
40
50
Leading t2 coeff. of |det| (nonsing. t ≥ 1)
(a) Exact Quadratic & 2-Factor Linear Regimes of D(P6 n )
Cyclic quadratic c2t2 + c1t + c0
2-factor linear (d1d2 lead coeff., nonsing.)
5 10 15 20 25 30
Residue r ∈ {1, … , 30} (n = 30t + r + 1)
0
1
2
3
4
Nullity ν(D(P6 n ))
(b) Terminal Pyramid, Interior Peak (r = 10) & Sporadic r = 12
Persistent nullity ν(D(P6 30t + r + 1)) (t ≥ 1)
Sporadic nullity at r = 12, t = 0 (n = 13)
Figure 3: Complete 30-residue SNF landscape of D(P 6 n ) (Theorem 4.1): (a) leading t2 coeﬀicient
of | det D(P 6 30t+r+1)| across nonsingular (t≥ 1) cyclic quadratic residues (c2, teal) and 2-factor
linear families (d1d2 lead coeﬀicient: 25 for r∈{1, 7, 13, 19}, 45 for r∈{5, 15}, 5 for r∈{21, 29},
amber); (b) terminal nullity pyramid (r = 21..29), persistent interior nullity (r = 10), and the
unique sporadic nullity at r = 12,t = 0 (n = 13).
row 2 from row 1) yields
( 6t + 4 15t + 10
−(3t + 2) 0
)
R0←R0+2R1
−−−−−−−−−→
( 0 15t + 10
−(3t + 2) 0
)
∼GL2(Z) diag(3t + 2, 15t + 10),
proving SNF̸=1 = [3t + 2, 15t + 10] for all t≥ 0.
5 Constructive Lean 4.36.0 Formalization and Zero-Float Veri-
fication
5.1 Standalone Constructive Lean 4.36.0 Core
The module src/lean/TwoTorsionPyramidsAndP5P6Core.lean compiles cleanly under Lean 4.36.0
with -DwarningAsError=true, zero Mathlib dependencies, zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool (exhaustive #print axioms audit):
• thm1_odd_2torsion_wing_and_nonsingularity_universal ([propext, Quot.sound]): proves
the dual-weight sum c + (2 −c) = 2, universal oddness of w− and w+ whenever 2 | (q + 1)
or 2 |c, strict non-vanishing Λ+(q,c,d) ⁄= 0 and Λ−(q,c,d) ⁄= 0 for all 1 ≤d<g | (q + 1)
via constructive Euclidean case analysis, and the half-period specialization c = 1 (Corol-
lary 2.4).
• thm2_k5_halfperiod_and_special_universal ([propext, Quot.sound]): proves the univer-
sal t ∈ N half-period pyramid formulas (r = 13..19) and exact 3 × 3 Schur determinants
−(16t + 4) (r = 6) and −(16t + 12) (r = 26) for D(P 5 n ).
• thm3_k6_special_and_sporadic_universal ([propext, Quot.sound]): proves the universal
t ∈ N identities for D(P 6 n ): det (−1 −2 t −1 ) = 2t + 1 (r = 10), (3t + 1) | (15t + 5) (r = 5),
(3t + 2) | (15t + 10) (r = 15), and the sporadic nullity equivalence 5t2 + 3t = 0 ⇐⇒ t = 0
(r = 12).
16

Table 3: Summary of standalone Lean 4.36.0 axiom audit and zero-float Python exact verifica-
tion (data/f84_exact_verification.json).
Component / Suite Scope Certified Checks Status
Lean 4.36.0 thm1–thm3 Scalar arithmetic core (Thms. 2.3, 3.1, 4.1) 3 univ. [propext, Quot.sound]
Lean 4.36.0 thm4 Concrete finite arithmetic certificates 1 decide 0 axioms
Python Suite 1 Lem. 2.2, Thm. 2.3, Cor. 2.4: dual wts (52), templ. (340), SNFs (340) 732 100% passed
Python Suite 2 Thm. 3.1 (k = 5): ±1 minors (20), GL5 (4), TP (9), SNFs (240) 273 100% passed
Python Suite 3 Thm. 4.1 (k = 6): ±1 minors (14), GL6 (3), TP/DS (13), SNFs (180) 210 100% passed
Python Suite 4 Direct full n×n D(P k n ) SNFs (k = 5, 6, 7, 9) 92 100% passed
Total Python AST audit: floats=0, true_divs=0 1,307 ALL PASSED
• thm4_finite_exact_certificates (zero axioms, decide): verifies concrete wing-invariant
and boundary certificates for k = 9 and k = 13.
Honest scope statement: The Lean module formally certifies these scalar universal arithmetic,
parity, non-vanishing, divisibility, and polynomial-determinant identities; the GLk(Z) orbit-
collapse matrix reductions, single-minor ±1 certificates, and full SNF diagonalizations of Theo-
rems 2.3, 3.1, and 4.1 and Appendices A–B are proved analytically in this paper and indepen-
dently certified across 1,307 exact integer matrix checks in Python below.
5.2 Zero-Float Exact Integer Verification Suite
The script src/python/verify_2torsion_pyramids_p5_p6.py audits its own abstract syntax tree
(float_literals = 0, true_divisions = 0) and certifies 1,307 exact integer assertions recorded
in data/f84_exact_verification.json (Table 3):
• Suite 1 (Lemma 2.2, Theorem 2.3 & Corollary 2.4): 52 dual orbit-weight identities
c− + c+ = 2 and oddness checks, 340 entrywise (g + 1) × (g + 1) template verifications
of Sq(k, 0) and Sq(k,±d) (including full entrywise checks of row 0 via α0 and ∆α =
(1 −c+)(q + 1)), and 340 exact SNF verifications across odd k ∈{5, 7, 9, 11, 13, 15} and
1 ≤q≤ 20 with v2(q + 1) ≤v2(h), g≥ 2.
• Suite 2 (Theorem 3.1): 20 hard-coded printed ±1 minor witnesses (Table 4), 4 hard-
coded printed U4,V4 ∈ GL4(Z) and exact entrywise Br(0) checks (r ∈{6, 9, 23, 26}), 9
direct TP Schur checks (r = 32..40), and 240 residue SNF checks (r = 1..40, t = 0..5).
• Suite 3 (Theorem 4.1): hard-coded printed (18)–(19) check, 14 hard-coded printed ±1
minor witnesses (Table 4), 3 hard-coded printed U4,V4 ∈ GL4(Z) and exact entrywise
Cr(0) checks (r ∈{5, 10, 15}), 13 direct TP and DS Schur checks (r = 21..29 and r ∈
{1, 7, 13, 19}), and 180 residue SNF checks (r = 1..30, t = 0..5).
• Suite 4 (Direct Full n×n D(Pk n ) Ground Truth): 45 direct full-matrix integer
SNFs of D(P 5 n ) (n = 2..46, full period 40 plus overlap), 35 direct full-matrix SNFs of
D(P 6 n ) (n = 2..36, full period 30 plus overlap, explicitly confirming the sporadic nullity at
n = 13), and 12 direct full-matrix cross-checks of Theorem 2.3 for k = 7 (q = 2, n = 14..18)
and k = 9 (q = 3, n = 26..32).
6 Conclusion and Open Problems
Theorems 2.3, 3.1, and 4.1 completely resolve both open problems of Frontier F83 [7], closing the
exact integral SNF architecture of D(Pk n ) across all odd-k 2-adic pyramids and providing com-
plete closed-form classifications for D(P 5 n ) and D(P 6 n ) (alongside D(P 4 n ) in [5]). Two compelling
directions remain open:
17

1. Universal Even-k Sporadic Nullity and Complete D(P 7 n ), D(P 8 n ) Classifications:
Does the sporadic t = 0 nullity observed at k = 6,r = 12 (n = 13, where 5t2 + 3t = 0 ⇐⇒
t = 0) belong to a universal infinite family of sporadic t = 0 roots across all even k ≥ 6?
And does every residue of D(P 7 n ) (modulo L7 = 84) exhibit zero GCD splitting, or does
genuine t-dependent GCD splitting first appear at k = 7 or k = 8?
2. Exact Inertia and Secular Collapse of D(Pk n ): Since −P (k) n D(Pk n )(P (k) n )T = B(k) n−1 is
a congruence over Z (Sylvester’s Law of Inertia), determine the exact eigenvalue signature
(n+,n0,n−) of D(Pk n ) for all k≥ 2 and n≥ 2 — in particular, characterizing when D(Pk n )
has strictly one positive eigenvalue (1,n0,n− 1 −n0) (generalizing the Graham–Pollak
inertia theorem for trees [9]) versus higher positive inertia.
A Self-Contained Proof of the k × k Full-Matrix SNF Collapse
For completeness, we reproduce in condensed self-contained form the proof of (1) and (3)
from [5], ensuring that Theorems 2.3, 3.1, and 4.1 require no external unproved lemmas.
Proposition A.1 (Self-Contained k×k Full-Matrix SNF Collapse [5]). For all integers k≥ 2
and n≥ 2 (N := n− 1, h := k− 1),
SNF̸=1
(
D(Pk n ) ) = SNF̸=1 ( M uni full (N,k) ) ,
where M uni full (N,k) = diag(Ih, 0) + ∑N−1 s=0 usvT s as in (2)–(3).
Proof. Step 1 (Bordered Toeplitz Congruence). Define the N ×N banded Toeplitz ma-
trix (T (k) N )i,j := 2δi,j + 10<|i−j|≤h, the bordered matrix B(k) N := ( T (k) N −1N −1T N 0 ) , and the upper-
unitriangular matrix P (k) n ∈ SLn(Z) by (P (k) n )i,j := δi,j − 1i<N δj, min(i+k,N ) (0 ≤ i,j < n).
Setting f (x) := ⌈|x|/k⌉ (x ∈ Z) gives f (x) −f (x−k) = 1 (x ≥ k), 0 (0 < x < k), and −1
(x ≤ 0). Let E := P (k) n D(Pk n )(P (k) n )T and α(i) := min(i + k,N ). Then EN,N = f (0) = 0
and Ei,N = EN,i = f (N − i) − f (N − α(i)) = 1 (0 ≤ i < N ). For 0 ≤ i ≤ j < N ,
Ei,j = f (j−i) −f (α(i) −j) −f (α(j) −i) + f (α(j) −α(i)) evaluates to −(2δi,j + 10<j−i≤h) in
all three cases (j <N −k; i<N −k≤j; N −k≤i≤j). Hence −P (k) n D(Pk n )(P (k) n )T = B(k) N ,
so SNF̸=1(D(Pk n )) = SNF̸=1(B(k) N ).
Step 2 (k×k Banded-Toeplitz Unimodular Collapse). Factor T (k) N = UNLN with
(UN )i,r := δr,i + δr,i+h and (LN )r,j := 10≤r−j≤h (0 ≤ i,j < N , 0 ≤ r < N + h), and partition
UN = [U1 U2] (U1 ∈ ZN×N , U2 ∈ ZN×h) and LN = (L1 L2 ) (L1 ∈ ZN×N , L2 ∈ Zh×N ). Then
U1,L1 ∈ SLN (Z) with inverses (U−1 1 )c,i = (−1)(i−c)/h1i≥c,h|(i−c) and (L−1 1 )j,c = 1j≥c,k|(j−c) −
1j≥c+1,k|(j−c−1). Setting A := U−1 1 U2, B := L2L−1 1 , u := U−1 1 1N , and vT := 1T NL−1 1 gives
(U−1 1 0
0 1
)
B(k) N
(L−1 1 0
0 1
)
=
(IN + AB −u
−vT 0
)
.
Block-unitriangular elimination on
( IN −A −u
B Ih 0
−vT 0 0
)
yields the SLN +h+1(Z) equivalence
(IN + AB −u
−vT 0
)
⊕Ih ∼SL(Z) IN ⊕
(Ih + BA Bu
−vTA −vTu
)
.
At index c = N − 1 −s (0 ≤s<N ), telescoping (L−1 1 )j,c over L2 and 1T N yields ( B·,c −(vT )c ) = us,
while row c of [A u] is vT s from (2). Summing over s = 0,...,N − 1 gives (Ih+BA Bu −vT A −vT u ) =
diag(Ih, 0) + ∑N−1 s=0 usvT s = M uni full (N,k).
18

B Explicit Minor Witnesses and Unimodular Transforms for
Theorems 3.1 and 4.1
Table 4 lists a single t-independent ±1 minor witness for every generic cyclic residue of Theo-
rem 3.1 (4 × 4 submatrices of M uni full (r, 5) avoiding (4, 4)) and Theorem 4.1 (5 × 5 submatrices of
B(6) r (0) avoiding (4, 4) and (5, 5)).
Table 4: Explicit single-minor ±1 witnesses (0-based row/column index sets) for all 20 generic
k = 5 residues and all 14 generic k = 6 residues (certified in Suites 2–3).
k = 5 (4 × 4 minors of M uni full (r, 5)) k = 6 (5 × 5 minors of B(6) r (0))
r Rows Cols det r Rows Cols det
1–5 (0, 1, 2, 3) (0, 1, 2, 4) +1 2 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
7 (0, 1, 2, 3) (1, 2, 3, 4) −1 3 (0, 1, 2, 3, 5) (0, 1, 2, 3, 4) +1
8 (0, 1, 2, 3) (0, 1, 2, 3) +1 4 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
10 (0, 1, 2, 3) (0, 1, 2, 3) −1 6 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
11 (0, 1, 2, 3) (0, 1, 2, 4) +1 8 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
12 (0, 1, 2, 3) (0, 1, 2, 4) +1 9 (0, 1, 2, 3, 5) (0, 1, 2, 3, 4) +1
20 (0, 1, 2, 3) (0, 1, 2, 4) +1 11 (0, 1, 2, 3, 5) (0, 1, 2, 3, 4) −1
21 (0, 1, 2, 3) (0, 1, 2, 4) +1 12 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
22 (0, 1, 2, 3) (0, 1, 2, 3) −1 14 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
24 (0, 1, 2, 3) (0, 1, 2, 3) +1 16 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
25 (0, 1, 2, 3) (0, 1, 2, 4) +1 17 (0, 1, 2, 3, 5) (0, 1, 2, 3, 4) −1
27 (0, 1, 3, 4) (0, 1, 2, 3) +1 18 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
28–31 (0, 1, 2, 3) (0, 1, 2, 4) +1 20 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
30 (0, 1, 2, 3, 4) (0, 1, 2, 3, 5) −1
For the four special residues of D(P 5 n ) (r∈{6, 9, 23, 26}), the exact matrices U4,V4 ∈ GL4(Z)
yielding Br(t) = (U4 ⊕ [1])M uni full (40t + r, 5)(V4 ⊕ [1]) in Theorem 3.1 are:
r = 6 : U4 =


1 0 0 0
1 1 0 0
−1 −1 −1 0
1 1 1 −1

, V4 =


1 0 1 0
0 1 2 1
0 0 1 2
0 0 0 1

,
r = 9 : U4 =


1 0 0 0
1 1 0 0
0 −1 −1 0
−1 −1 0 1

, V4 =


1 0 1 −1
0 1 2 0
0 0 1 1
0 0 0 1

,
r = 23 : U4 =


−1 0 0 0
0 0 1 0
−2 1 3 0
0 −1 −1 1

, V4 =


1 2 0 −1
0 1 1 −1
0 0 1 0
0 0 0 1

,
r = 26 : U4 =


−1 0 0 0
1 −1 0 0
−1 1 1 0
−1 −1 1 1

, V4 =


1 2 3 −2
0 1 2 −1
0 0 1 0
0 0 0 1

.
For the three special residues of D(P 6 n ) (r ∈{5, 10, 15}), the exact matrices U4,V4 ∈ GL4(Z)
19

yielding Cr(t) = (U4 ⊕I2)B(6) r (t)(V4 ⊕I2) in Theorem 4.1 are:
r = 5 : U4 =


1 0 0 0
1 −1 0 0
−1 0 −1 0
0 1 0 1

, V4 =


0 1 2 2
1 0 2 1
0 0 0 1
0 0 1 0

,
r = 10 : U4 =


1 0 0 0
1 0 1 0
1 1 0 0
1 0 −1 1

, V4 =


0 1 2 2
1 0 2 1
0 0 1 0
0 0 0 1

,
r = 15 : U4 =


−1 0 0 0
0 −1 0 0
2 3 −1 0
2 1 −1 1

, V4 =


0 0 0 1
0 1 2 −1
0 0 1 −1
1 2 2 0

.
Acknowledgments and AI Disclosure
This work was produced in collaboration with Google Antigravity, an agentic AI research as-
sistant, which assisted with algebraic exploration, Lean 4.36.0 formalization, zero-float Python
verification, figure generation, and manuscript drafting. All mathematical statements, formal
proofs, and exact computational certificates were verified and are owned by the author.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Antonio Cantoni and Paul Butler. Eigenvalues and eigenvectors of symmetric centrosym-
metric matrices. Linear Algebra and its Applications, 13(3):275–288, 1976.
[4] Lluis Eriksson. Universal even-k quadratic distance determinant laws, exact secu-
lar factorization, and complete Schur-complement classifications for k-path graphs Pk n .
AIRR.SCIENCE Record ARR-2026-16T6MY70D68G3A3S (v1), 2026.
[5] Lluis Eriksson. Universal full-matrix k ×k Smith Normal Form collapse, exact even-k
terminal SNF pyramids, direct-sum GCD-circulant families, and complete closed-form SNF
of D(P 4 n ). AIRR.SCIENCE Record ARR-2026-31PJ1W2WBT8FSV8D (v1), 2026.
[6] Lluis Eriksson. Universal half-dimensional Smith Normal Form collapse, symmetric-sector
bordered Toeplitz congruence, and unified half-period linear–quadratic laws for all k-path
distance matrices D(Pk n ). AIRR.SCIENCE Record ARR-2026-2SQKCMA3XW8KRBX4 (v1),
2026.
[7] Lluis Eriksson. Universal odd-k terminal SNF pyramids, even-k composite-h interior sub-
pyramids, and the complete 2-adic negacyclic dichotomy for all k-path distance matrices
D(Pk n ). AIRR.SCIENCE Record ARR-2026-792TMPAHVB8D4T6V (v1), 2026.
[8] Ronald L. Graham and László Lovász. Distance matrix polynomials of trees. Advances in
Mathematics, 29(1):60–88, 1978.
[9] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching.
Bell System Technical Journal, 50(8):2495–2519, 1971.
20

[10] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
21
