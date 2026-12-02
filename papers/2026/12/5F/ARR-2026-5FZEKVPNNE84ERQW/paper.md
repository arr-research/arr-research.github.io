# Exact Distance Spectrum, 3-Column Closed-Form Inverse, Pell-Lucas Lifting Invariance, and Smith Normal Form Laws of Twisted Torus Double-Loop Circulants T(q, m)

- **AIRR ID:** `ARR-2026-5FZEKVPNNE84ERQW` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We establish a self-contained spectral, inverse-matrix, and integral-lattice theory for the twisted torus (double-loop circulant) graphs T(q, m) := Cay(Z_{qm}, {+-1, +-m}) for all integers q >= 2 and m >= 2, unifying classical Mobius ladders (q = 2) with arbitrary cyclic twist strides q >= 3. First, via an exact two-dimensional twisted-seam distance formula and sparse discrete Laplacian identities Delta_1 D, we obtain unconditional closed-form expressions for every distance eigenvalue across all four parity regimes of (q, m), yielding the complete nullity classification: dim ker D(T(q, m)) = 0 for odd q, m; gcd(q, m - 2) - 1 for odd q and even m (proved via an exact 2-adic valuation obstruction ruling out all odd-mode zeros); and (q/2 - 1)m for every even q = 2p and all m >= 2. Second, for all odd q = 2p + 1 >= 3 and odd m = 2r + 1 >= 3, we discover an explicit Graham-Lovasz-type closed-form inverse matrix D(T(q, m))^{-1} = ((q^2 + qm - 1)/(q^2 lambda_0(q, m))) J_{qm} + (1/q^2) B_{q, m}, where the integer circulant B_{q, m} = B^{(0)} + qC is supported on only three columns b in {0, r, r+1} with linear step-4 weights. Combining three exact integer operator identities with the unconditional coprimality gcd(q^2 + qm - 1, q^2 lambda_0) = 1, we prove |det D(T(q, m))| = q^{2(m-1)} lambda_0(q, m) (breaking (q, m)-symmetry despite the symmetric Perron eigenvalue lambda_0(q, m) = (q + m)(qm - 1)/4) and the exception-free Smith Normal Form SNF(D(T(q, m))) = diag(1^{(q-1)m+1}, (q^2)^{m-2}, q^2 lambda_0(q, m)). Third, for every even q = 2p >= 2 and all m >= 2, we prove a Mobius-Ladder Lifting Theorem: on the S^{pm} = +I eigenspace E_even subset Z[1/2]^{2pm}, D(T(2p, m))|_{E_even} = J_p (x) (D(M_{2m})|_{E_even(M_{2m})} + (p-1)J_m), yielding SNF(D(T(2p, m))) = diag(1^2, 2^{(p+1)m-3}, 2 tilde_lambda_0, 0^{(p-1)m}) for odd m >= 3 and coker_Z(D(T(2p, 2r))) ~= Z^{2(p-1)r} (+) (Z/H_r Z)^2 (+) (Z/tilde_lambda_0 Z) for even m = 2r >= 2 (tilde_lambda_0 = lambda_0(2p, m)/p), showing that the half Pell-Lucas torsion (Z/H_r Z)^2 of M_{4r} is completely invariant across all cyclic lifting orders p >= 1. Fourth, we prove exact closed-form inertia triples for odd-odd and all even-q twisted tori. The infinite coprimality, 2-adic zero-mode obstruction, lifting-parity cores, and finite witnesses are formally verified in standalone Mathlib-free Lean 4.36.0 (zero Classical.choice, zero sorryAx), and all theorems are independently certified by an AST-enforced zero-float exact-Q Python suite across 169 distance profiles, 36 exact 3-column inverses (up to N = 169), 29 full exact SNFs, 3 high-gcd 3-adic SNF audits (up to T(3, 51)), and 23 exact-Q odd-even nullities.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Distance Spectrum, 3-Column Closed-Form
Inverse, Pell–Lucas Lifting Invariance, and Smith
Normal Form Laws of Twisted Torus Double-Loop
Circulants T (q, m)
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We establish a self-contained spectral, inverse-matrix, and integral-lattice theory for the
twisted torus (double-loop circulant) graphs T (q,m) := Cay(Zqm, {±1, ±m}) for all integers
q ≥ 2 and m ≥ 2, unifying classical Möbius ladders (q = 2) with arbitrary cyclic twist strides
q ≥ 3. First, via an exact two-dimensional twisted-seam distance formula and sparse discrete
Laplacian identities ∆1D, we obtain unconditional closed-form expressions for every distance
eigenvalue across all four parity regimes of (q,m), yielding the complete nullity classification:
dim ker D(T (q,m)) = 0 for odd q,m; gcd(q,m − 2) − 1 for odd q and even m (proved via an
exact 2-adic valuation obstruction ruling out all odd-mode zeros); and (q/2 − 1)m for every
even q = 2p and all m ≥ 2. Second, for all odd q = 2p + 1 ≥ 3 and odd m = 2r + 1 ≥ 3, we
discover an explicit Graham–Lovász-type closed-form inverse matrix
D
(
T (q,m)
)−1
= q2 + qm − 1 q2 λ0(q,m) Jqm + 1 q2 Bq,m,
where the integer circulant Bq,m = B(0) +qC is supported on only three columns b ∈ {0,r,r+
1} with linear step-4 weights. Combining three exact integer operator identities (DC = qI −
Π0, DB(0) = qΠ0 −(q2 +qm −1)J, and DX = (M −I) + 4Cm(Sr −Sr+1)Π0) with the uncon-
ditional coprimality gcd(q2 +qm−1,q2λ0) = 1, we prove | det D(T (q,m))| = q2(m−1)λ0(q,m)
(breaking (q,m)-symmetry despite the symmetric Perron eigenvalue λ0(q,m) = 1 4 (q+m)(qm−
1)) and the exception-free Smith Normal Form SNF(D(T (q,m))) = diag
(
1(q−1)m+1, (q2)m−2,
q2λ0(q,m) ) . Third, for every even q = 2p ≥ 2 and all m ≥ 2, we prove a Möbius-Ladder
Lifting Theorem: on the Spm = +I eigenspace Eeven ⊂ Z[ 1 2 ]2pm, D(T (2p,m))|Eeven =
Jp ⊗
(
D(M2m)|Eeven(M2m ) + (p − 1)Jm
)
, yielding SNF(D(T (2p,m))) = diag
(
12, 2(p+1)m−3,
2˜λ0, 0(p−1)m) for odd m ≥ 3 and cokerZ(D(T (2p, 2r))) ∼= Z2(p−1)r ⊕ (Z/Hr Z)2 ⊕ (Z/˜λ0Z)
for even m = 2r ≥ 2 (˜λ0 = λ0(2p,m)/p), showing that the half Pell–Lucas torsion (Z/Hr Z)2
of M4r is completely invariant across all cyclic lifting orders p ≥ 1. Fourth, we prove exact
closed-form inertia triples for odd-odd and all even-q twisted tori. The infinite coprimality,
2-adic zero-mode obstruction, lifting-parity cores, and finite witnesses are formally verified
in standalone Mathlib-free Lean 4.36.0 (zero Classical.choice, zero sorryAx), and all
theorems are independently certified by an AST-enforced zero-float exact-Q Python suite
across 169 distance profiles, 36 exact 3-column inverses (up to N = 169), 29 full exact SNFs,
3 high-gcd 3-adic SNF audits (up to T (3, 51)), and 23 exact-Q odd-even nullities.
Keywords: double-loop circulant; twisted torus; distance matrix; closed-form inverse; Smith
normal form; Pell–Lucas torsion; formal verification (Lean 4).
MSC 2020: 05C50, 05C12, 15B36, 15A21, 11B39.
1
AIRR.SCIENCE  ·  ARR-2026-5FZEKVPNNE84ERQW v1  [Mathematics]  2 Dec 2026

1 Introduction
Double-loop circulant networks Cay(ZN, {±1, ±s}) were introduced by Wong and Copper-
smith [11] for multimodule memory organizations and have been studied extensively in dis-
tributed network design [3]. Among all double-loop graphs, the twisted torus family
T (q,m) := Cay
(
Zqm, {±1, ±m}
)
, q ≥ 2, m ≥ 2, (1)
of order N := qm plays a distinguished structural role. Geometrically, identifying u ∈ Zqm with
(a,b) ∈ Zq ×{0, 1,...,m−1} via u = am+b realizes T (q,m) as a q×m toroidal grid with a single
unit twist across the seam (a,m) ≡ (a + 1, 0). When q = 2, T (2,m) = Cay(Z2m, {±1,m}) is
precisely the classical Möbius ladder M2m of Guy and Harary [8], whereas untwisted Cartesian
tori Cq□Cm suffer massive distance degeneracy because D(Cq□Cm) = D(Cq)⊗Jm +Jq ⊗D(Cm)
has rank at most q + m − 1.
The spectral and integral-lattice theory of graph distance matrices D(G)—originating in
Graham and Pollak’s tree determinant theorem [6], Graovac, Jashari, and Strunje’s cycle spec-
trum [7], Hou and Woo’s distance unimodular equivalence [9], and Bapat and Sivasubramanian’s
four-point SNF theorems [2] (surveyed in [1])—has recently been resolved for all classical and
k-power Möbius ladders M (k) 2n [5]. In particular, [5] uncovered a sharp parity bifurcation in M2m
between 2-adic rank-2 collapse for odd m and odd half Pell–Lucas cokernel (Z/HrZ)2 ⊕ (Z/λ0Z)
for even m = 2r.
Here we generalize from q = 2 to arbitrary twist stride q ≥ 2 and discover that the unit twist
in T (q,m) generates three striking algebraic phenomena that have no counterpart in untwisted
tori Cq□Cm:
1. Complete Four-Regime Spectrum and Nullity Dichotomy (Theorem 2.2). Using
the exact two-dimensional distance law d(am + b) = min(b + dCq (a), (m − b) + dCq ((a +
1) mod q)) and the sparse discrete Laplacian ∆1D = (S−1 − 2I + S)D, we derive closed-
form eigenvalues in all four parity regimes of (q,m). This yields the complete nullity
law:
dim ker D
(
T (q,m)
)
=



0, q odd, m odd,
gcd(q,m − 2) − 1, q odd, m even,
(q/2 − 1)m, q even, ∀m ≥ 2.
2. Exact 3-Column Closed-Form Inverse and Complete q2-Torsion SNF for Odd
q,m (Theorem 3.2). For all odd q = 2p + 1 ≥ 3 and odd m = 2r + 1 ≥ 3, D(T (q,m))
is always nonsingular and admits the explicit Graham–Lovász-type sparse inverse
D
(
T (q,m)
)−1 = q2 + qm − 1 q2 λ0(q,m) Jqm + 1 q2 ( B(0) + qC ) ,
supported solely on the three columns b ∈ {0,r,r + 1}. Even though the Perron eigen-
value λ0(q,m) = 1 4 (q + m)(qm − 1) is completely symmetric in (q,m), the determinant
| det D(T (q,m))| = q2(m−1)λ0(q,m) breaks (q,m)-symmetry dramatically (e.g., | det D(T (3, 7))| =
312 · 50 versus | det D(T (7, 3))| = 74 · 50). Moreover, three exact integer operator identities
prove unconditionally—even when arbitrarily high powers of primes dividing q also divide
λ0(q,m)—that
SNF
(
D(T (q,m))
)
= diag
(
1(q−1)m+1, (q2)m−2, q2λ0(q,m) ) .
3. Universal Möbius-Ladder Lifting and Pell–Lucas Torsion Invariance for Even
q = 2p (Theorem 4.2). For every even q = 2p ≥ 2 and every m ≥ 2, on the Spm =
2

+I subspace Eeven ⊂ Z[ 1 2 ]2pm the matrix D(T (2p,m)) lifts the classical Möbius ladder
M2m via D|Eeven = Jp ⊗ (D(M2m)|Eeven(M2m) + (p − 1)Jm). Setting ˜λ0 := λ0(2p,m)/p =
λ0(M2m) + (p − 1)m ∈ Z, we obtain the complete SNF for all p ≥ 1:
• Odd m ≥ 3: SNF(D(T (2p,m))) = diag(12, 2(p+1)m−3, 2˜λ0, 0(p−1)m).
• Even m = 2r ≥ 2: cokerZ(D(T (2p, 2r))) ∼= Z2(p−1)r ⊕ (Z/HrZ)2 ⊕ (Z/˜λ0Z), where
Hr = 1 2 ((1 + √ 2)r + (1 − √ 2)r) is the r-th half Pell–Lucas number. In particular, the
Pell–Lucas torsion block (Z/HrZ)2 of M4r is completely invariant across all lifting
orders p ≥ 1.
4. Exact Positive Inertia Phase Laws (Theorem 5.1). We establish exact closed
formulas for (n+,n0,n−) across all odd-odd and even-q twisted tori: n+(D(T (q,m))) =
1
2 (q −1)(m−1)+1 for odd q,m; p(m−1)/2+1 for even q = 2p and odd m; and 2p⌊m/4⌋+1
for even q = 2p and even m.
The paper is self-contained: Section 2 derives the exact distance law, Perron eigenvalues,
closed-form spectrum, and complete nullity dichotomy; Section 3 proves the 3-column closed-
form inverse and complete q2-torsion SNF for odd q,m; Section 4 proves the Möbius-ladder
lifting theorem and Pell–Lucas torsion invariance for even q = 2p; Section 5 establishes the
exact inertia formulas; and Section 6 reports our standalone Lean 4.36.0 formalization and
zero-float exact-Q computational audit.
2 Exact Twisted-Seam Distance Law, Spectrum, and Nullity
Since T (q,m) = Cay(Zqm, {±1, ±m}) is a circulant graph of order N = qm, its distance matrix
D(T (q,m)) = (d(v−u) mod N )u,v∈ZN is a symmetric circulant matrix [4]. Let S ∈ MN (Z) be the
cyclic shift matrix (Sv)u = v(u−1) mod N (representing multiplication by x in Z[x]/(xN − 1)), set
M := Sm (so Mq = I), and define the discrete unit-step Laplacian ∆1 := S−1 − 2I + S. Write
dCq (a) := min(a,q − a) for the cycle distance on Zq (0 ≤ a ≤ q − 1).
Lemma 2.1 (Exact Two-Dimensional Twisted-Seam Distance and Perron Law). For all integers
q ≥ 2 and m ≥ 2, write each u ∈ {0, 1,...,qm − 1} uniquely as u = am + b with 0 ≤ a ≤ q − 1
and 0 ≤ b ≤ m − 1. Then:
(i) The shortest-path distance from 0 to u = am + b in T (q,m) is
d(am + b) = min
(
b + dCq (a), (m − b) + dCq
(
(a + 1) mod q
))
. (2)
(ii) The Perron eigenvalue (row sum) λ0(q,m) = ∑qm−1 u=0 d(u) equals
λ0(q,m) =



1
4 (q + m)(qm − 1), q odd, m odd,
1
4
(
qm(q + m) − (2q + m − 2)
)
, q odd, m even,
q
2
(m2 + 2m − 1
2 +
(q
2 − 1
)
m
)
, q even, m odd,
q
2
(m2 + 2m − 2
2 +
(q
2 − 1
)
m
)
, q even, m even.
(3)
Proof. (i) Every walk from 0 to u = am + b in Zqm is given by a net integer displacement x ∈ Z
of ±1 steps and a net integer displacement y ∈ Z of ±m steps such that x + ym ≡ am + b
(mod qm), with total length |x| + |y|. Writing x = km + b (k ∈ Z), we have y ≡ a − k (mod q),
3

so the minimum length for a fixed k is |km + b| + dCq ((a − k) mod q). Observe that replacing k
by k − 1 when k ≥ 1 reduces |km + b| = km + b by m ≥ 2 while changing dCq ((a − k) mod q) by
at most 1, strictly decreasing the length. Similarly, replacing k by k + 1 when k ≤ −2 reduces
|km + b| = (−k)m − b by m ≥ 2 while changing dCq by at most 1. Hence the global minimum
is attained exclusively at k ∈ {0, −1}, yielding min(b + dCq (a), (m − b) + dCq ((a + 1) mod q)).
(ii) Notice that dCq ((a + 1) mod q) − dCq (a) ∈ {−1, 0, +1}. Explicitly:
• Even q = 2p: For 0 ≤ a ≤ p − 1, dCq (a) = a and dCq (a + 1) = a + 1, so d(am + b) =
a + min(b,m + 1 − b) = a + dM2m (b), where dM2m is the classical Möbius ladder profile [5].
For 0 ≤ a ≤ p − 1, dCq (a + p) = p − a and dCq ((a + p + 1) mod 2p) = p − a − 1, so
d((a + p)m + b) = (p − 1 − a) + min(b + 1,m − b) = (p − 1 − a) + dM2m (m + b). Summing
over b ∈ {0,...,m − 1} and a ∈ {0,...,p − 1} gives λ0(2p,m) = pλ0(M2m) + 2m∑p−1 a=0 a =
p(λ0(M2m) + (p − 1)m), where λ0(M2m) = 1 2 (m2 + 2m − 1) for odd m and 1 2 (m2 + 2m − 2)
for even m.
• Odd q = 2p + 1: For 0 ≤ a ≤ p − 1, d(am + b) = a + min(b,m + 1 − b); for a = p (the flat
plateau where dCq (p) = dCq (p + 1) = p), d(pm + b) = p + min(b,m − b) = p + dCm (b); for
p + 1 ≤ a ≤ 2p, d(am + b) = (2p − a) + min(b + 1,m − b). Summing over all b and a yields
λ0(2p + 1,m) = pλ0(M2m) + λ0(Cm) + p2m, where λ0(Cm) = 1 4 (m2 − 1) for odd m and 1
4 m2 for even m. Substituting p = (q − 1)/2 simplifies directly to (3).
Set ω := e2πi/(qm), ϕj := πj qm , and ψj := πj q = mϕj for 0 ≤ j ≤ qm − 1, so the eigenvalues of
D(T (q,m)) are λj = ∑qm−1 u=0 d(u)ωju.
Theorem 2.2 (Complete Four-Regime Distance Spectrum and Nullity Dichotomy). Let q ≥ 2
and m ≥ 2, and set N = qm. For 1 ≤ j ≤ N − 1, the non-Perron distance eigenvalues λj of
T (q,m) are given unconditionally by:
(A) Odd q = 2p + 1, odd m = 2r + 1:
λj =



− q 4 cos2(πt/(2m)) , j = qt, t even,
− q 4 sin2(πt/(2m)) , j = qt, t odd,
− tan(ψj/2) 2 sin(ϕj) , q ∤ j, j even,
− cot(ψj/2) 2 sin(ϕj) , q ∤ j, j odd.
(4)
In particular, dim ker D(T (q,m)) = 0.
(B) Odd q = 2p + 1, even m = 2r:
λj =



−p, j = qt, t even,
− 3p + 2 + p cos(2πt/m) 1 − cos(2πt/m) , j = qt, t odd,
(−1)j cos(ψj − ϕj) − cos(ϕj)
2 sin(ϕj) sin(ψj) , q ∤ j.
(5)
In particular, dim ker D(T (q,m)) = gcd(q,m − 2) − 1, attained precisely at j = s(qm/g)
for 1 ≤ s ≤ g − 1 where g := gcd(q,m − 2).
4

(C) Even q = 2p, arbitrary m ≥ 2:
λj =



pλ2t(M2m), j = 2pt (1 ≤ t ≤ m − 1),
0, j even, q ∤ j,
− 1 sin(ϕj) sin(ψj) , j odd, m odd,
− cot(ϕj) sin(ψj) , j odd, m even,
(6)
where λ2t(M2m) are the even-mode eigenvalues of the classical Möbius ladder M2m (ex-
plicitly, for odd m: − 1 2 cos2(πt/(2m)) if t even and − 1 2 sin2(πt/(2m)) if t odd; for even m: −1
if t even and − 3+cos(2πt/m) 1−cos(2πt/m) if t odd). In particular, dim ker D(T (2p,m)) = (p − 1)m.
Proof. We compute the discrete second difference (∆1d)(u) = d(u−1)−2d(u) +d(u+ 1) directly
from Lemma 2.1(i). Because d(am + b) is piecewise linear of slope +1 on the rising segment and
−1 on the falling segment across each row a ∈ Zq, ∆1d vanishes at every interior linear point
and is supported exclusively at b = 0 (where every row has a valley of curvature +2) and at
the unique ridge of each row. Evaluating the ridge location in each parity regime yields exact
sparse operator identities in Z[S]/(SN − 1) (with M = Sm and Π0 := ∑q−1 a=0 Ma):
Regime (A): Odd q = 2p + 1, odd m = 2r + 1. The ridge occurs at b = r + 1 (curvature −2)
for 0 ≤ a ≤ p − 1, splits across b ∈ {r,r + 1} (curvatures −1, −1) on the flat plateau a = p, and
occurs at b = r (curvature −2) for p + 1 ≤ a ≤ 2p:
∆1D = 2Π0 − Sr+1
(
2
p−1∑
a=0
Ma + Mp
)
− Sr

Mp + 2
2p∑
a=p+1
Ma

. (7)
Evaluate (7) at S = e2iϕj , M = e2iψj , ∆1 = S−1(S − 1)2 = −4 sin2(ϕj):
• If q | j (j = qt, 1 ≤ t ≤ m − 1): M = 1, Π0 = q, and Sr+1 = S−r (as Sm = 1), so
∆1λqt = q(2 − Sr − S−r) = 2q(1 − (−1)t cos(πt/m)), yielding the first two lines of (4).
• If q ∤ j: M ⁄= 1, so Π0 = 0 and Mp + 2 ∑2p a=p+1 Ma = −(2 ∑p−1 a=0 Ma + Mp). Thus
∆1λj = −Sr(S − 1)(2 ∑p−1 a=0 Ma + Mp), and dividing by ∆1 = S−1(S − 1)2 cancels one
factor of (S − 1):
λj = − Sr+1 S − 1 ( 2 p−1∑ a=0 Ma + Mp ) . (8)
Using Mp( 1 + 2 ∑p c=1 M −c) = Mp · cos(ψj )−(−1)j i sin(ψj ) , S − 1 = 2i sin(ϕj)eiϕj , and Sr+1Mp =
ei(2r+2+2pm)ϕj = ei(qm+1)ϕj = (−1)jeiϕj , all phase exponentials cancel:
λj = − (−1)j(cos(ψj) − (−1)j) −2 sin(ϕj) sin(ψj) = (−1)j cos(ψj) − 1 2 sin(ϕj) sin(ψj) ,
which simplifies to − tan(ψj/2)/(2 sin ϕj) for even j and − cot(ψj/2)/(2 sin ϕj) for odd
j. Since q is odd and q ∤ j, ψj/2 /∈ π 2 Z, so every eigenvalue is strictly nonzero and
dim ker D = 0.
Regime (B): Odd q = 2p + 1, even m = 2r. Here the ridge splits across (r,r + 1) for
0 ≤ a ≤ p − 1, sits at r (curvature −2) for a = p, and splits across (r − 1,r) for p + 1 ≤ a ≤ 2p:
∆1D = 2Π0 − (Sr + Sr+1)
p−1∑
a=0
Ma − 2SrMp − (Sr−1 + Sr)
2p∑
a=p+1
Ma.
5

• If q | j (j = qt, 1 ≤ t ≤ m−1): M = 1, Sr = (−1)t, and Sr+1 +Sr−1 = 2(−1)t cos(2πt/m),
so ∆1λqt = 2q −2(p+1)(−1)t −2p(−1)t cos(2πt/m). Dividing by ∆1 = −2(1−cos(2πt/m))
yields −p for even t and −(3p+ 2 + p cos(2πt/m))/(1 − cos(2πt/m)) for odd t (both strictly
negative).
• If q ∤ j: ∑2p a=p+1 Ma = −Mp − ∑p−1 a=0 Ma, so ∆1λj = −Sr−1(S − 1) [ (S + 1) M p−1 M −1 +
Mp] . Dividing by ∆1 = S−1(S − 1)2 gives λj = − Sr (SM p−S+M p+1−1) (S−1)(M −1) . Because m = 2r,
Sr = eimϕj = eiψj , while Mp+1/2 = eiqψj = (−1)j gives Mp = (−1)je−iψj and Mp+1 =
(−1)jeiψj . Hence SMp − S + Mp+1 − 1 = 2eiϕj [(−1)j cos(ψj − ϕj) − cos(ϕj)], and dividing
by (S − 1)(M − 1) = −4 sin(ϕj) sin(ψj)ei(ϕj +ψj ) cancels all phases to give (5).
To determine dim ker D, factor the numerator of (5) by sum-to-product:
• For even j: cos(ψj − ϕj) − cos(ϕj) = −2 sin( πj 2q ) sin( πj(m−2) 2qm ). Since q ∤ j, sin( πj 2q ) ⁄= 0, so
λj = 0 ⇐⇒ 2qm | j(m − 2) ⇐⇒ qm | (j/2)(m − 2). Since m is even and q is odd,
gcd(m,m − 2) = 2, so m/2 | j/2, i.e., j = tm (1 ≤ t ≤ q − 1, automatically even because
m is even), and 2q | t(m − 2) ⇐⇒ q | t(m − 2) ⇐⇒ (q/g) | t where g = gcd(q,m − 2).
This yields exactly g − 1 zero modes j = s(qm/g) (1 ≤ s ≤ g − 1).
• For odd j: − cos(ψj − ϕj) − cos(ϕj) = −2 cos( πj 2q ) cos( πj(m−2) 2qm ). Since q is odd and q ∤ j,
cos( πj 2q ) ⁄= 0. Vanishing of the second cosine would require j(m − 2) = (2k + 1)qm for some
k ∈ Z. Writing m = 2r (r ≥ 1) and dividing by 2 gives j(r − 1) = (2k + 1)qr; reducing
modulo 2 yields r − 1 ≡ r (mod 2), a contradiction (formally verified in Lean 4.36.0
as thm2_odd_even_2adic_no_odd_zeros). Thus zero odd modes ever vanish, proving
dim ker D = g − 1.
Regime (C): Even q = 2p, arbitrary m ≥ 2. By Lemma 2.1(i), for 0 ≤ a ≤ p − 1:
d(am + b) + d((a + p)m + b) = dM2m (b) + dM2m (m + b) + (p − 1), (9)
which is independent of a. For even j, ωjpm = 1, so λj = (∑p−1 a=0 ωjam)∑m−1 b=0 (dM2m (b) +
dM2m (m + b) + (p − 1))ωjb. If q ∤ j, ωjm ⁄= 1 forces ∑p−1 a=0 ωjam = 0, giving λj = 0 on all (p − 1)m
even modes with q ∤ j. If j = 2pt (1 ≤ t ≤ m−1), ∑p−1 a=0 ωjam = p and ∑ b(p−1)ω2ptb = 0, giving
λ2pt = pλ2t(M2m) (all strictly negative). For odd j, Mp = −1 gives ∑p−1 a=0 Ma = −2/(M − 1)
and ∑2p−1 a=p Ma = − ∑p−1 a=0 Ma; applying ∆1D gives:
• For odd m = 2r + 1: ∆1D = 2Π0 − 2Sr+1 ∑p−1 a=0 Ma − 2Sr∑2p−1 a=p Ma, so on odd j,
λj = 4Sr+1/((S − 1)(M − 1)) = −1/(sin ϕj sin ψj) because Sr+1 = ei(m+1)ϕj = ei(ϕj +ψj ).
• For even m = 2r: ∆1D = 2Π0 − (Sr + Sr+1) ∑p−1 a=0 Ma − (Sr−1 + Sr) ∑2p−1 a=p Ma, so on
odd j, λj = 2Sr(S + 1)/((S − 1)(M − 1)) = − cot(ϕj)/ sin(ψj) because Sr(S + 1) =
2 cos(ϕj)ei(ϕj +ψj ).
Since no odd mode or q | j mode vanishes, dim ker D(T (2p,m)) = (p − 1)m.
3 Exact 3-Column Closed-Form Inverse and Complete q2-Torsion
SNF for Odd q, m
Throughout this section let q = 2p + 1 ≥ 3 and m = 2r + 1 ≥ 3 be odd integers, N = qm, and
λ0 = λ0(q,m) = 1 4 (q + m)(qm − 1). Define the linear step-4 weight sequence (ca)q−1 a=0 by
ca :=



4a − (2p − 1), 0 ≤ a ≤ p − 1,
0, a = p,
−
(
4(2p − a) − (2p − 1)
)
, p + 1 ≤ a ≤ 2p.
(10)
6

2 3 4 5 6 7 8 9 10 11 12
Ring length m (order N = qm)
2
3
4
5
6
7
8
9
10
11
Twist stride count q
0 0 0 0 0 0 0 0 0 0 0
2 0 0 0 0 0 2 0 0 0 0
2 3 4 5 6 7 8 9 10 11 12
4 0 0 0 0 0 0 0 0 0 4
4 6 8 10 12 14 16 18 20 22 24
6 0 0 0 0 0 0 0 0 0 0
6 9 12 15 18 21 24 27 30 33 36
8 0 0 0 0 0 2 0 0 0 0
8 12 16 20 24 28 32 36 40 44 48
10 0 0 0 0 0 0 0 0 0 0
(a) Complete Nullity Atlas of T(q, m)
4 6 8 10 12 14 16
Odd ring length m = 2r + 1
10
20
30
40
50
Positive distance inertia n + (D(T(q, m)))
(b) Exact Positive Inertia Scaling
Odd q = 3: n + = 1(m − 1) + 1
Odd q = 5: n + = 2(m − 1) + 1
Odd q = 7: n + = 3(m − 1) + 1
Even q = 4 (p = 2): n + = 2(m − 1)/2 + 1
Even q = 6 (p = 3): n + = 3(m − 1)/2 + 1
0
5
10
15
20
25
30
35
Nullity dim ker D(T(q, m))
Figure 1: (a) Complete nullity phase atlas dim ker D(T (q,m)) across 2 ≤ q ≤ 11 and 2 ≤
m ≤ 12 (Theorem 2.2), contrasting unconditional nonsingularity for odd-odd (q,m), periodic
gcd(q,m − 2) − 1 singular points for odd q and even m, and linear (q/2 − 1)m nullity bands for
even q. (b) Exact positive-inertia scaling n+(D(T (q,m))) for odd m (Theorem 5.1).
Define three sparse integer circulant matrices B(0),C,X ∈ MN (Z) by their first-row polynomials
in Z[S]/(SN − 1) (recall M = Sm, Π0 = ∑q−1 a=0 Ma):
B(0) := (−2I − Sr − Sr+1) Π0, (11)
C := (Sr − Sr+1)
q−1∑
a=0
caMa, (12)
X := (Sr − Sr+1)(2I + Mp + Mp+1), (13)
and put Bq,m := B(0) + qC (whose first row is supported exclusively on the three columns
b ∈ {0,r,r + 1}; see Figure 2(a)).
Lemma 3.1 (Three Exact Integer Operator Identities). Let q = 2p+1 ≥ 3, m = 2r+1 ≥ 3, and
D := D(T (q,m)). Define the circulant cycle-distance operator Cm := ∑m−1 b=0 dCm (b)Sb ∈ MN (Z).
Then the following three identities hold identically in MN (Z):
DX = (M − I) + 4 Cm(Sr − Sr+1) Π0, (14)
DC = qIN − Π0, (15)
DB(0) = q Π0 − (q2 + qm − 1) JN. (16)
Proof. All four matrices D,X,C,B(0) are circulants in Z[S]/(SN − 1), so it suﬀices to check
each identity on all N Fourier characters (S,M ) = (e2iϕj ,e2iψj ) (0 ≤ j ≤ N − 1).
Step 1: Proof of (14). First check the column sums along Zq: from Lemma 2.1(i), for every
0 ≤ b ≤ m − 1, pairing a with 2p − a (0 ≤ a ≤ p − 1) combines a + min(b,m + 1 − b) with
a + min(b + 1,m − b), whose sum equals 2a + 2dCm (b) + 1 (including at b = 0 where 0 + 1 = 1),
while the plateau a = p contributes p + dCm (b). Summing over 0 ≤ a ≤ p − 1 gives
q−1∑
a=0
d(am + b) = p(p + 1) + qdCm (b) (0 ≤ b ≤ m − 1). (17)
On every mode with q | j (M = 1, Π0 = q): ˆX = 4(Sr − Sr+1) (since 2 + 1 + 1 = 4). For j = 0,
Sr − Sr+1 = 0, so both sides of (14) vanish. For j = qt (1 ≤ t ≤ m − 1), λqt = ∑m−1 b=0 (p(p +
7

1) + qdCm (b))Sb = q ˆD(Cm)(t), so ˆDˆX = 4q ˆD(Cm)(t)(Sr − Sr+1) = 4 ˆD(Cm)(t)(Sr − Sr+1)Π0,
matching the RHS since M − 1 = 0. On every mode with q ∤ j (M ⁄= 1, Π0 = 0): by (8),
λj = − Sr+1 S−1 (2 ∑p−1 a=0 Ma + Mp). Multiplying by ˆX = −Sr(S − 1)(2 + Mp + Mp+1) cancels
(S − 1) and uses S2r+1 = Sm = M :
ˆDˆX = M (2 + Mp + Mp+1)
(
2
p−1∑
a=0
Ma + Mp
)
.
Using ∑p−1 a=0 Ma = (Mp − 1)/(M − 1) and M 2p+1 = 1, expand the numerator of (M − 1) · ( ˆDˆX):
M (2 + Mp + Mp+1) ( 2(Mp − 1) + Mp(M − 1) ) = M (2 + Mp + Mp+1)(Mp+1 + Mp − 2)
= M
(
(Mp+1 + Mp)2 − 4 )
= M
(
M 2p+2 + 2M 2p+1 + M 2p − 4 )
= M (M + 2 + M −1 − 4) = (M − 1)2.
Dividing by M − 1 ⁄= 0 gives ˆDˆX = M − 1, proving (14).
Step 2: Proof of (15). Compute (M − I) ∑q−1 a=0 caMa = ∑q−1 a=0(c(a−1) mod q − ca)Ma directly
from (10): for a = 0, c2p − c0 = (2p − 1) − (−(2p − 1)) = 4p − 2 = 2q − 4; for a ∈ {p,p + 1},
cp−1 − cp = cp − cp+1 = 2p − 3 = q − 4; for all other a, ca−1 − ca = −4. Hence (M − I)C =
−4(Sr − Sr+1)Π0 + qX. On q | j (M = 1, Π0 = q): ∑q−1 a=0 ca = 0 by antisymmetry c2p−a = −ca,
so ˆC = 0 and ˆDˆC = 0 = q − q. On q ∤ j (M ⁄= 1, Π0 = 0): (M − 1) ˆC = qˆX, so multiplying by
λj and using (14) gives (M − 1) ˆDˆC = qˆDˆX = q(M − 1), whence ˆDˆC = q, proving (15).
Step 3: Proof of (16). On q ∤ j, Π0 = 0 and JN = 0, so both sides vanish. On j = qt
(1 ≤ t ≤ m − 1, M = 1, Π0 = q, JN = 0): Sr+1 = S−r and λqt = q(2 − Sr − S−r)/(S−1 − 2 + S),
while ˆB(0) = −q(2 + Sr + S−r). Therefore
ˆDˆB(0) = q2 (Sr + S−r)2 − 4 S−1 − 2 + S = q2 S2r − 2 + S−2r S−1 − 2 + S = q2 = qΠ0,
since S2r = Sm−1 = S−1. Finally, at j = 0, ˆB(0)(0) = −4q, so ˆD(0) ˆB(0)(0) = −4qλ0. Meanwhile
4λ0 = (q + m)(qm − 1) = m(q2 + qm − 1) − q, so −4qλ0 = q2 − qm(q2 + qm − 1) = qˆΠ0(0) −
(q2 + qm − 1) ˆJN (0), establishing (16).
Theorem 3.2 (3-Column Closed-Form Inverse, Asymmetric Determinant, and Complete q2-Torsion
SNF). Let q = 2p + 1 ≥ 3 and m = 2r + 1 ≥ 3 be odd integers, N = qm, and λ0 =
1
4 (q + m)(qm − 1). Then:
(i) Exact 3-Column Closed-Form Inverse:
D
(
T (q,m)
)−1 = q2 + qm − 1 q2 λ0 JN + 1 q2 ( B(0) + qC ) . (18)
(ii) Exact Asymmetric Determinant:
⏐⏐det D ( T (q,m) )⏐⏐ = q2(m−1) λ0(q,m). (19)
(iii) Complete Exception-Free Smith Normal Form:
SNF
(
D(T (q,m))
)
= diag
(
1(q−1)m+1, (q2)m−2, q2λ0(q,m) ) . (20)
8

Proof. (i) Multiplying (15) by q and adding (16) yields D(B(0) + qC) = q2IN − (q2 + qm − 1)JN .
Since DJN = λ0JN , dividing by q2 gives D (q2+qm−1 q2λ0 JN + 1 q2 (B(0) + qC) ) = IN .
(ii) Using the standard sine identity ∏s−1 u=1 2 sin(πu/s) = s and its odd-index specialization∏
1≤j≤2s−1,j odd sin(πj/(2s)) = 2−(s−1), we evaluate the product of the eigenvalues in Theo-
rem 2.2(A):
• Over q | j (j = qt, 1 ≤ t ≤ m − 1): pairing t ↔ m − t swaps even and odd t and maps
cos(πt/(2m)) ↦→ sin(π(m − t)/(2m)), so
m−1∏
t=1
|λqt| = qm−1 4m−1

 ∏
1≤j≤2m−1
j odd
sin
(πj
2m
)


−2
= qm−1
4m−1 · 4m−1 = qm−1.
• Over q ∤ j (m(q −1) modes): the denominator product is ∏ q∤j 2 sin(πj/(qm)) = (qm)/m =
q. In the numerator, write j = kq + u (0 ≤ k ≤ m − 1, 1 ≤ u ≤ q − 1). On each fixed
block k, as u runs over {1,...,q − 1}, pairing u ↔ q − u (which swaps parity because q
is odd) maps | tan( π(kq+u) 2q )| (even j) to | cot( π(kq+q−u) 2q )| (odd j), so each of the m blocks
contributes
∏
1≤u≤q−1
u odd
cot2
(πu
2q
)
=
∏
1≤u≤q−1,u odd cos2(πu/(2q)) ∏
1≤u≤q−1,u odd sin2(πu/(2q)) = q/2q−1 1/2q−1 = q.
Hence the numerator product across all m blocks is qm, and ∏ q∤j |λj| = qm/q = qm−1.
Multiplying by λ0 yields | det D(T (q,m))| = qm−1 · qm−1 · λ0 = q2(m−1)λ0.
(iii) Let s1 | s2 | · · · | sN be the invariant factors of D(T (q,m)), and put c := q2 + qm − 1.
1. Exact largest factor sN = q2λ0: Since q2λ0D−1 = cJN + λ0(B(0) + qC) ∈ MN (Z), we
have sN | q2λ0 [10]. Conversely, c = q(q + m) − 1 gives gcd(c,q) = 1, and mc = 4λ0 + q
gives gcd(c,λ0) | gcd(c,q) = 1, so gcd(c,q2λ0) = 1 (formally verified in Lean 4.36.0 as
thm1_inverse_numerator_coprime). If m ≥ 5 (r ≥ 2), the (0, 1) entry of B(0) + qC
vanishes, so (D−1)0,1 = c/(q2λ0) in lowest terms. If m = 3, the (0, 0) entry of B(0) + qC
is −2, so (D−1)0,0 = (c − 2λ0)/(q2λ0); clearly gcd(c − 2λ0,λ0) = gcd(c,λ0) = 1, and
4(c − 2λ0) = 4(q2 + 3q − 1) − 2(q + 3)(3q − 1) = −2q2 − 4q + 2 ≡ 2 (mod ℓ) for every odd
prime ℓ | q, so gcd(c − 2λ0,q) = 1 as well. Hence gcd(c − 2λ0,q2λ0) = 1 for m = 3 as well.
In all cases D−1 has an entry of exact denominator q2λ0, forcing sN = q2λ0.
2. Upper divisibility si | q2 for all 1 ≤ i ≤ N − 1: Consider the corank-1 sublattice L :=
{x ∈ ZN : 1Tx = 0} ⊂ ZN (so ZN/L ∼= Z). For every x ∈ L, we have JNx = 0,
so (18) yields q2D−1x = (B(0) + qC)x ∈ ZN , i.e., q2x = D ( (B(0) + qC)x ) ∈ DZN . Hence
q2L ⊆ DZN . Passing to the cokernel G := ZN/DZN ∼= ⨁N i=1 Z/siZ, the surjective
homomorphism ZN → q2G given by x ↦→ q2x + DZN vanishes on L and therefore factors
through ZN/L ∼= Z. Consequently q2G ∼= ⨁N i=1 Z/ ( si/ gcd(si,q2) ) Z is cyclic, so at most
one summand is nontrivial, forcing s1 | s2 | · · · | sN −1 | q2.
3. Rank bound rkFℓ (D) ≥ (q − 1)m + 1 for every prime ℓ | q: Let ℓ | q be any prime (ℓe ‖ q),
and let v ∈ kerFℓ (D). Because D is symmetric and commutes with C and X, applying (15)
and (14) modulo ℓ gives:
0 = CDv = qv − Π0v ≡ −Π0v (mod ℓ) =⇒ Π0v ≡ 0 (mod ℓ),
0 = XDv = (M − I)v + 4Cm(Sr − Sr+1)Π0v ≡ (M − I)v (mod ℓ).
9

0 1 2 3 4 5 6 7 8
Column index b ∈ {0, … , 8} (nonzero only on b ∈ {0, 4, 5})
0
1
2
3
4
5
6
Row block a ∈ {0, … , 6}
-2 0 0 0 -36 34 0 0 0
-2 0 0 0 -8 6 0 0 0
-2 0 0 0 20 -22 0 0 0
-2 0 0 0 -1 -1 0 0 0
-2 0 0 0 -22 20 0 0 0
-2 0 0 0 6 -8 0 0 0
-2 0 0 0 34 -36 0 0 0
(a) Exact 3-Column Sparse Inverse Kernel B7, 9
(3,5) (3,7) (3,9) (3,11) (5,7) (5,9) (7,9)
Odd pair (q, m) with identical order N = qm and λ0(q, m) = λ0(m, q)
0
2
4
6
8
10
12
14
16
log10 |det D|
(b) Determinant Asymmetry: q2(m − 1)λ0 vs. m2(q − 1)λ0
log10 |det D(T(q, m))| (q < m)
log10 |det D(T(m, q))| (m > q)
−40
−30
−20
−10
0
10
20
30
40
Entry of B7, 9
Figure 2: (a) Exact entries of the 3-column integer inverse kernel B7,9 = B(0) + 7C of T (7, 9)
(N = 63, Theorem 3.2(i)), illustrating its strict 3-column support b ∈ {0, 4, 5} and linear step-4
weights ca. (b) Determinant symmetry breaking: although λ0(q,m) = λ0(m,q) is symmetric,
| det D(T (q,m))| = q2(m−1)λ0 diverges exponentially from | det D(T (m,q))| = m2(q−1)λ0 when-
ever q ⁄= m.
Since Mv = v in FN ℓ , the vector v is constant on every M -orbit: vam+b = yb ∈ Fℓ
for all 0 ≤ a ≤ q − 1 and 0 ≤ b ≤ m − 1. Now substitute vam+b = yb directly into
Dv = 0 in FN ℓ using the exact column-sum identity (17), which reduces modulo ℓ | q to∑q−1
a=0 d(am + b) = p(p + 1) + qdCm (b) ≡ p(p + 1) (mod ℓ) independently of b:
0 ≡ (Dv)0,b =
m−1∑
b′=0
p(p + 1) yb′ = p(p + 1)
m−1∑
b′=0
yb′ (mod ℓ).
Because ℓ | q is odd and 4p(p + 1) = q2 − 1 ≡ −1 ⁄≡ 0 (mod ℓ), we have p(p + 1) ⁄≡ 0
(mod ℓ), forcing the codimension-1 constraint ∑m−1 b′=0 yb′ = 0 in Fℓ. Thus kerFℓ (D) ⊆
{v ∈ FN ℓ : vam+b = yb, ∑m−1 b=0 yb = 0}, which has dimension exactly m − 1. Hence
dim kerFℓ (D) ≤ m − 1, so at most m − 1 invariant factors are divisible by ℓ (i.e., ℓ ∤
s1,...,s(q−1)m+1).
4. Product squeeze: For every prime ℓ ∤ q, step (2) forces ℓ ∤ s1,...,sN −1, while vℓ(sN ) =
vℓ(λ0) = vℓ(| det D|). For every prime ℓ | q with ℓe ‖ q and ℓa ‖ λ0, step (1) gives
vℓ(sN ) = 2e+a, step (2) gives vℓ(si) ≤ 2e for all 1 ≤ i ≤ N −1, and step (3) gives vℓ(si) = 0
for 1 ≤ i ≤ (q − 1)m + 1. The remaining m − 2 invariant factors s(q−1)m+2,...,sN −1
therefore satisfy 0 ≤ vℓ(si) ≤ 2e and
N −1∑
i=(q−1)m+2
vℓ(si) = vℓ(| det D|) − vℓ(sN ) =
(
2e(m − 1) + a
)
− (2e + a) = 2e(m − 2),
forcing vℓ(si) = 2e for every i = (q − 1)m + 2,...,N − 1. Combining all primes yields (20).
4 Möbius-Ladder Lifting and Pell–Lucas Invariance for Even
q = 2p
Now let q = 2p (p ≥ 1) and m ≥ 2, N = 2pm. Recall the Pell sequence P0 = 0,P1 = 1,Pr+2 =
2Pr+1 + Pr (extended by P−1 := 1) and the half Pell–Lucas sequence H0 = 1,H1 = 1,Hr+2 =
10

2Hr+1 + Hr (always odd), with Binet forms Pr = (αr − βr)/(2 √ 2) and Hr = (αr + βr)/2 for
α = 1 +
√
2, β = 1 −
√
2 (αβ = −1). Define the reduced Perron eigenvalue
˜λ0(p,m) := λ0(2p,m) p = λ0(M2m) + (p − 1)m =



1
2 (m2 + 2pm − 1), m odd,
1
2 (m2 + 2pm − 2), m even. (21)
Observe that for even m = 2r, ˜λ0(p, 2r) = 2r2 + 2pr − 1 is always odd (verified in Lean 4.36.0
as thm3_even_q_mobius_lifting_parity).
To keep this section completely self-contained, we first record the Pell–Lucas SNF reduction
for the anti-cyclic block of D(M4r) (originally established in [5]).
Lemma 4.1 (Self-Contained Pell–Lucas Block Reduction). Let r ≥ 1 and R := Z[ 1 2 ]. On the
r-dimensional anti-cyclic eigenspace Eeven,−(M4r) := {v ∈ R4r : S2rv = v, Srv = −v} of the
classical Möbius ladder M4r (with R-basis wi := ei − ei+r + ei+2r − ei+3r, 0 ≤ i ≤ r − 1), we
have:
(i) ∏ t odd, 1≤t≤2r−1 |λ2t(M4r)| = H 2 r .
(ii) SNFR
(
D(M4r)|Eeven,−
)
= diag(1r−2,Hr,Hr) for r ≥ 2 (and (1) for r = 1).
Proof. (i) For odd t = 2s + 1 (0 ≤ s ≤ r − 1), set xs := cos( π(2s+1) r ). Counting with multiplicity,
x0,...,xr−1 are the r roots of Tr(x) + 1 = 2r−1 ∏r−1 s=0(x − xs), where Tr is the r-th Chebyshev
polynomial of the first kind. Evaluating at x = 1 and x = −3 gives ∏r−1 s=0(1 − xs) = 2/2r−1
and ∏r−1 s=0(3 + xs) = (Tr(3) + (−1)r)/2r−1. Since 3 = (α2 + β2)/2, we have Tr(3) + (−1)r =
1
2 (α2r + β2r + 2(αβ)r) = 2H 2 r , whence ∏r−1 s=0 3+xs 1−xs = 2H 2 r 2 = H 2 r .
(ii) For r = 1, H1 = 1 and | det | = 1. For r ≥ 2, the piecewise-linear profile of M4r satisfies
(S−1 − 2I + S)D(M4r) = 2(I + S2r) − (Sr + S3r) − (Sr+1 + S3r−1), which restricts on Eeven,−
(where S2r = I,Sr = −I) to (S−1 − 2I + S)D(M4r)|Eeven,− = 6I + S + S−1. In the basis
(w0,...,wr−1), Swi = wi+1 (0 ≤ i ≤ r − 2) and Swr−1 = −w0, so S|Eeven,− has matrix (S− r )T
(where (S− r )i,i+1 = 1 for 0 ≤ i ≤ r − 2 and (S− r )r−1,0 = −1 satisfies (S− r )r = −Ir), and the
symmetric operator 6I +S +S−1 is represented precisely by Tr(6) := (S− r )−1 +6Ir +S− r . Because
| det(S−1 − 2I + S)|Eeven,− | = 2r∏r−1 s=0(1 − xs) = 4 ∈ R×, D(M4r)|Eeven,− is R-equivalent to Tr(6).
Put M6 :=
( 0 1
−1 −6
)
. For r = 2, T2(6) = 6I2 and M 2 6 + I2 = ( 0 −6 6 36 ) both have SNFZ = diag(6, 6).
For r ≥ 3, in cokerZ(Tr(6)) on generators e0,...,er−1, the r − 2 interior row relations ei−1 +
6ei + ei+1 = 0 (1 ≤ i ≤ r − 2) eliminate e2,...,er−1 unimodularly via
( ei
ei+1
)
= Mi 6 (e0 e1 ) ; defining
er,er+1 by the same recurrence, row r−1 (er−2 +6er−1 −e0 = 0) is −(er +e0) = 0, and row 0 plus
6 times row r − 1 is er+1 + e1 = 0, giving cokerZ(Tr(6)) ∼= cokerZ((Mr 6 + I2)T ) ∼= cokerZ(Mr 6 + I2)
(as SNFZ(AT ) = SNFZ(A)). Finally, defining U0 = 0,U1 = 1,Uk+2 = −6Uk+1 − Uk gives
Mr 6 = ( −Ur−1 Ur −Ur Ur+1 ) with Ur = (−1)r−1HrPr (since −α2, −β2 are the eigenvalues of M6) and
1 − Ur−1 = (−1)r−1HrPr−2 (from Hk+1Pk+1 − Hk+2Pk = H 2 k − 2P 2 k = (−1)k). Thus Mr 6 + I2 =
(−1)r−1HrQr where Qr := PrM6 + Pr−2I2 satisfies det(Qr) = P 2 r−2 − 6Pr−2Pr + P 2 r = (−1)r · 4 ∈
R×. Hence SNFR(D(M4r)|Eeven,− ) = SNFR(Tr(6)) = diag(1r−2,Hr,Hr).
Theorem 4.2 (Universal Möbius-Ladder Lifting and Pell–Lucas Torsion Invariance). Let q = 2p
(p ≥ 1) and m ≥ 2, and let ˜λ0 = ˜λ0(p,m) be given by (21). Then:
(A) Odd m ≥ 3 (2-Adic Lifting Law):
SNF
(
D(T (2p,m))
)
= diag
(
12, 2(p+1)m−3, 2˜λ0, 0(p−1)m
)
. (22)
(B) Even m = 2r ≥ 2 (Invariant Pell–Lucas Torsion Law):
cokerZ
(
D(T (2p, 2r))
) ∼= Z2(p−1)r ⊕ (Z/HrZ)2 ⊕ (Z/˜λ0Z), (23)
SNF
(
D(T (2p, 2r))
)
= diag
(
1(p+1)m−3, gcd(Hr, ˜λ0), Hr, lcm(Hr, ˜λ0), 0(p−1)m
)
. (24)
11

Proof. We first evaluate the exact product of all nonzero invariant factors ∏ si>0 si via the
symmetric kernel-Gram identity ∏ si>0 si(A) = det∗(A)/ det(GK), where K := kerZ(A) is the
saturated integer kernel and GK is the Gram matrix of any Z-basis of K. (Completing a Z-
basis U of K to Q = [W | U ] ∈ GLN (Z) gives QTAQ = diag(B, 0) with | det B| = ∏ si>0 si(A);
comparing the lowest nonzero x-coeﬀicients of det(xIN +A) = det(xQTQ+QTAQ) immediately
yields det∗(A) = | det B| · det(UTU ) = det(GK) ∏ si>0 si(A).)
Step 1: Saturated integer kernel K and Gram determinant det(GK). By Theorem 2.2(C),
kerQ(D) consists of all vectors w ∈ Q2pm satisfying Spmw = w and ∑p−1 a=0 Samw = 0. Explicitly,
writing w = (wa,b)0≤a<2p, 0≤b<m, w ∈ K = kerZ(D) if and only if wa+p,b = wa,b for all 0 ≤ a ≤
p − 1 and ∑p−1 a=0 wa,b = 0 for each 0 ≤ b ≤ m − 1. The (p − 1)m integer vectors
ka,b := eam+b + e(a+p)m+b − e(p−1)m+b − e(2p−1)m+b (0 ≤ a ≤ p − 2, 0 ≤ b ≤ m − 1)
evidently span K over Z (since wa,b for 0 ≤ a ≤ p − 2 directly reads off the coeﬀicient of
ka,b). Vectors with distinct b have disjoint supports, and for each fixed b, the Gram ma-
trix of {k0,b,...,kp−2,b} is 2(Ip−1 + Jp−1), whose determinant is 2p−1p. Therefore det(GK) =
(2p−1p)m = 2(p−1)mpm.
Step 2: Pseudodeterminant det∗(D) and invariant-factor product. From Theorem 2.2(C):
• The Perron mode is λ0 = p˜λ0.
• The m−1 modes j = 2pt (1 ≤ t ≤ m−1) satisfy ∏m−1 t=1 |λ2pt| = pm−1 ∏m−1 t=1 |λ2t(M2m)|. For
odd m, pairing t ↔ m−t in (6) gives ∏m−1 t=1 |λ2t(M2m)| = 2−(m−1)(∏ 1≤j≤2m−1,j odd sin( πj 2m ) )−2 =
2m−1; for even m = 2r, even t contribute | − 1| = 1 and odd t contribute H 2 r by
Lemma 4.1(i).
• The pm odd modes j ∈ {1, 3,..., 2pm−1} have ∏ j odd | sin(ψj)|−1 = (∏ 1≤u≤2p−1,u odd sin( πu 2p ) )−m =
2(p−1)m. For odd m, ∏ j odd | sin(ϕj)|−1 = 2pm−1, so ∏ j odd |λj| = 2(2p−1)m−1; for even m,∏
j odd | cot(ϕj)| = 1 (pairing j ↔ pm − j on (0,pm), with fixed point cot(π/4) = 1 when
pm is odd), so ∏ j odd |λj| = 2(p−1)m.
Dividing det∗(D) by det(GK) = 2(p−1)mpm cancels pm identically in both parities:
∏
si>0
si
(
D(T (2p,m))
)
=



2(p+1)m−2 ˜λ0, m odd,
H 2 r ˜λ0, m = 2r even. (25)
Step 3: Proof of Part (A) (odd m ≥ 3). For odd m, dM2m (u) ≡ u (mod 2) for all u ∈ Z2m,
and therefore d(am + b) = dM2m (b) + a ≡ b + a ≡ am + b (mod 2) and d((a + p)m + b) =
dM2m (m+b)+(p−1−a) ≡ (m+b)+(p−1−a) ≡ (a+p)m+b (mod 2). Hence D(T (2p,m)) mod 2
is the exact rank-2 checkerboard matrix ((i + j) mod 2)i,j, so rkF2 (D) = 2. Consequently, at
most 2 of the r0 := (p + 1)m nonzero invariant factors s1 | s2 | · · · | sr0 are odd, forcing 2 | si
for all 3 ≤ i ≤ r0.
Next, define v := ∑m−1 b=0 (eb + epm+b) ∈ Z2pm and w := v − ˜λ0(e0 + e1) ∈ Z2pm. For any
(a,b), setting u := (b′ − b) mod m ∈ {0,...,m − 1} and a′ := (a − 1b′<b) mod p, the pair-sum
d(a′m + u) + d((a′ + p)m + u) equals dM2m (u) + dM2m (m + u) + (p − 1) independently of a′
by (9). Summing over b′ ∈ {0,...,m − 1} (equivalently u ∈ {0,...,m − 1}) yields (Dv)am+b =
λ0(M2m)+(p−1)m = ˜λ0, so Dv = ˜λ012pm. Meanwhile, because Di,0 +Di,1 ≡ (i+0)+(i+1) ≡ 1
(mod 2) for every i ∈ Z2pm, the vector 12pm − D(e0 + e1) has all even integer entries, whence
Dw = ˜λ0 ( 12pm − D(e0 + e1) ) ≡ 0 (mod 2˜λ0).
Consider the linear functional φ ∈ Hom(Z2pm, Z) given by φ(x) := ∑p−1 a=0 xam+2 (well-defined
because m ≥ 3). Every k ∈ K = kerZ(D) satisfies ∑p−1 a=0 kam+2 = 0, so φ descends to a
12

well-defined linear functional ¯φ : Z2pm/K → Z. Evaluating on w yields ¯φ( ¯w) = w2 = 1 (as
2 /∈ {0, 1}), proving that ¯w is a primitive element of the torsion-free quotient lattice Z2pm/K.
Passing to the induced nonsingular map ¯D : Z2pm/K → Z2pm (whose invariant factors are
precisely s1 | · · · | sr0 ), the congruence ¯D ¯w ≡ 0 (mod 2˜λ0) with primitive ¯w forces 2˜λ0 | sr0 .
Combining 2 | s3,...,sr0−1 and 2˜λ0 | sr0 with (25) gives
r0∏
i=1
si ≥ 12 · 2r0−3 · (2˜λ0) = 2(p+1)m−2 ˜λ0 =
r0∏
i=1
si,
forcing equality at every index and establishing (22).
Step 4: Proof of Part (B) (even m = 2r ≥ 2). By (25), ∏ si>0 si = H 2 r ˜λ0 is odd (since both
Hr and ˜λ0 = 2r2 + 2pr − 1 are odd). Therefore no nonzero invariant factor of D(T (2p, 2r))
is divisible by 2, so D(T (2p, 2r)) has the exact same nonzero invariant factors (and the same
nullity 2(p − 1)r) over Z and over the principal ideal domain R := Z[ 1 2 ]. Because 2 ∈ R×, the
orthogonal idempotents 1 2 (I −Spm) and 1 2 (I +Spm) decompose R2pm into two D-invariant direct
summands:
R2pm = Eodd ⊕ Eeven,
each of rank pm, characterized by Spm = −I on Eodd and Spm = +I on Eeven.
1. On Eodd: by Step 2, | det(D|Eodd )| = ∏ j odd |λj| = 2(p−1)m ∈ R×, so SNFR(D|Eodd ) = Ipm.
2. On Eeven: writing vectors in Eeven in the R-basis ua,b := eam+b + e(a+p)m+b (0 ≤ a ≤ p − 1,
0 ≤ b ≤ m − 1), equation (9) shows that D|Eeven is the p × p block matrix whose every
m × m block equals the single symmetric circulant matrix
Ap,m :=
(
dM2m
(
(b′ − b) mod m ) + dM2m ( m + (b′ − b) mod m ) + (p − 1) ) 0≤b,b′<m .
That is, D|Eeven = Jp ⊗ Ap,m. Since SNFZ(Jp) = diag(1, 0p−1), subtracting block-row 0
from block-rows 1,...,p − 1 and block-column 0 from block-columns 1,...,p − 1 yields
the exact equivalence over Z (and hence over R):
D|Eeven = Jp ⊗ Ap,m ∼Z diag
(
Ap,m, 0(p−1)m
)
.
Now split Rm (m = 2r) via 1 2 (I ± Sr) into Rm = Eeven,+ ⊕ Eeven,− (each of rank r):
• On Eeven,+ (Sr = +I, R-basis w+ b := u0,b + u0,b+r, 0 ≤ b ≤ r − 1): Ap,2r1r = ˜λ01r, while on 1⊥ r ∩ Eeven,+ (even t in (6)), (p − 1)Jm vanishes and every eigenvalue
equals λ2t(M4r) = −1. Hence Ap,2r|Eeven,+ + Ir =
˜λ0+1
r Jr = 2(r + p)Jr ∈ Mr(Z)
(since ˜λ0 + 1 = 2r(r + p)), which has rank at most 1 over every field Fℓ. For
every odd prime ℓ | ˜λ0, rkFℓ (Ap,2r|Eeven,+ ) ≥ r − rkFℓ (2(r + p)Jr) ≥ r − 1, so at
most one invariant factor is divisible by ℓ; since | det(Ap,2r|Eeven,+ )| = ˜λ0, this forces
SNFR(Ap,2r|Eeven,+ ) = diag(1r−1, ˜λ0).
• On Eeven,− (Sr = −I): because Jm|Eeven,− = 0, the lifting shift (p − 1)Jm van-
ishes identically and Ap,2r|Eeven,− = D(M4r)|Eeven,− , completely independent of p. By
Lemma 4.1(ii), SNFR(Ap,2r|Eeven,− ) = diag(1r−2,Hr,Hr) (or (1) when r = 1).
Summing the R-cokernels of Eodd, Eeven,+, Eeven,−, and 0(p−1)m and descending back to Z (as
Hr and ˜λ0 are odd) proves (23) and (24).
Example 4.3 (Pell–Lucas / Reduced-Perron Collisions Under Lifting). For M8 = T (2, 4) (p =
1,r = 2), H2 = 3 and ˜λ0(1, 4) = 11 are coprime, giving SNF = diag(16, 3, 33). Lifting once
to T (4, 4) (p = 2,r = 2) shifts ˜λ0(2, 4) = 15, which collides with H2 = 3 (gcd(3, 15) = 3),
yielding SNF(D(T (4, 4))) = diag(19, 3, 3, 15, 04); lifting to T (6, 6) (p = 3,r = 3) gives H3 = 7
and ˜λ0(3, 6) = 35, yielding SNF(D(T (6, 6))) = diag(121, 7, 7, 35, 012) (certified in Table 2).
13

1 2 3 4 5
Cyclic lifting order p (q = 2p, T(2p, 2r))
0.5
1.0
1.5
2.0
2.5
3.0
3.5log10  invariant factor (solid: Hr; dashed: lcm(Hr, ̃λ0))
 (a) Pell-Lucas Torsion Invariance Across All Lifts p
m = 4 (r = 2): H2 = 3 (invariant)
m = 6 (r = 3): H3 = 7 (invariant)
m = 8 (r = 4): H4 = 17 (invariant)
m = 10 (r = 5): H5 = 41 (invariant)
1 2 3 4 5 6
Cyclic lifting order p (q = 2p, T(2p, 5))
0
5
10
15
20
25
30
Multiplicity in SNF(D(T(2p, 5)))
(b) Odd-m 2-Adic Torsion vs. Lifting Nullity
2-torsion multiplicity (p + 1)m − 3 (m = 5)
Kernel nullity (p − 1)m (m = 5)
Constant gap 2m − 3 = 7 (Mobius M10 core)
Figure 3: (a) Exact invariance of the half Pell–Lucas torsion modulus Hr (solid horizontal lines)
in cokerZ(D(T (2p, 2r))) ∼= Z2(p−1)r ⊕ (Z/HrZ)2 ⊕ (Z/˜λ0Z) across lifting orders p = 1,..., 5
for m ∈ {4, 6, 8, 10} (Theorem 4.2(B)), alongside the growing top invariant factor lcm(Hr, ˜λ0)
(dashed). (b) Linear growth of 2-torsion multiplicity (p + 1)m − 3 versus kernel nullity (p − 1)m
at m = 5 (Theorem 4.2(A)), maintaining a constant M10-core gap of 2m − 3 = 7.
5 Exact Positive Inertia Laws
Theorem 5.1 (Exact Positive Distance Inertia of Twisted Tori). Let q ≥ 2 and m ≥ 2. The
exact inertia triple (n+,n0,n−) of D(T (q,m)) is:
(i) Odd q ≥ 3, odd m ≥ 3:
(n+,n0,n−) =
( (q − 1)(m − 1)
2 + 1, 0, qm − 1 − (q − 1)(m − 1) 2 ) .
(ii) Even q = 2p (p ≥ 1), odd m = 2r + 1 (r ≥ 1):
(n+,n0,n−) =
(
pr + 1, (p − 1)(2r + 1), (p + 2)r + p
)
.
(iii) Even q = 2p (p ≥ 1), even m = 2r (r ≥ 1):
(n+,n0,n−) =
(
2p⌊r/2⌋ + 1, 2(p − 1)r, 2(p + 1)r − 1 − 2p⌊r/2⌋
)
.
In particular, among all odd-odd and even-q twisted tori T (q,m) (q,m ≥ 2), the only Graham–
Pollak graph (n+ = 1) is the family T (2p, 2) (r = 1, where T (2, 2) = K4 and T (2p, 2) =
Cay(Z4p, {±1, ±2})).
Proof. In all three regimes, λ0 > 0 contributes 1 to n+ and every non-Perron mode with q | j
is strictly negative by Theorem 2.2.
(i) For odd q,m and q ∤ j, write j = kq + u with 0 ≤ k ≤ m − 1 and 1 ≤ u ≤ q − 1. Since
0 < ϕj < π, sin(ϕj) > 0. In Theorem 2.2(A), ψj/2 = πk 2 + πu 2q with πu 2q ∈ (0, π 2 ). Checking the
four cases of k mod 4 and parity of j ≡ k + u (mod 2):
• If k is even: when k ≡ 0 (mod 4), tan(ψj/2) > 0 and cot(ψj/2) > 0, so both even and
odd j give λj < 0; when k ≡ 2 (mod 4), ψj/2 ∈ (π, 3π 2 ), so again tan(ψj/2) > 0 and
cot(ψj/2) > 0, giving λj < 0 for all u.
• If k is odd: when k ≡ 1 (mod 4), ψj/2 ∈ ( π 2 ,π), so both tan(ψj/2) < 0 and cot(ψj/2) < 0,
giving λj > 0 for all q − 1 values of u; when k ≡ 3 (mod 4), ψj/2 ∈ ( 3π 2 , 2π), so again
both tan and cot are negative, giving λj > 0 for all q − 1 values of u.
14

Table 1: Verification summary: standalone Lean 4.36.0 theorems (-DwarningAsError=true)
and AST-enforced zero-float exact-Q Python suites (AST_FLOATS=0, AST_DIVS=0).
Artifact / Suite Verified Scope Axioms / Result
thm1_inverse_numerator_coprime ∀p, r: mc = 4λ0 + q, gcd(q2 + qm − 1, q2λ0) = 1 [propext, Quot.sound]
thm2_odd_even_2adic_no_odd_zeros ∀p, u, k, r ≥ 1: (2u + 1)(2r − 2) ̸= (2k + 1)(2p + 1)(2r) [propext, Quot.sound]
thm3_even_q_mobius_lifting_parity ∀p, r: 2 ∤ ˜λ0(p, 2r) and 2 ∤ Hr [propext, Quot.sound]
thm4_finite_exact_certificates T (3, 15), T (9, 9), T (3, 51), T (9, 8), T (6, 6) exact arithmetic checks 0 axioms (decide)
Python Suite 1 (BFS vs. Twisted-Seam) 169 graphs (2 ≤ q, m ≤ 14): exact 2D profile & λ0(q, m) 169/169 passed
Python Suite 2 (Odd-Odd Inv., SNF, p-adic) 36 3-col inverses (N ≤ 169), 9 full SNFs + inertias, 3 3-adic certs 48/48 passed (incl. T (3, 51))
Python Suite 3 (Even-q Lifting SNF) 20 graphs (q ∈ {2, 4, 6, 8}, N ≤ 36): exact SNF & exact-Q inertia 20/20 passed
Python Suite 4 (Odd-Even Nullity) 23 graphs (q ∈ {3, 5, 7, 9}, m even, N ≤ 72): exact-Q rank 23/23 passed (8 singular)
Since m is odd, there are exactly (m − 1)/2 odd indices k ∈ {1, 3,...,m − 2}, each contributing
q − 1 positive eigenvalues, for a total of n+ = 1 2 (q − 1)(m − 1) + 1.
(ii)–(iii) For even q = 2p, the only remaining nonzero modes are the pm odd indices j ∈
{1, 3,..., 2pm−1}, partitioned into m consecutive blocks Bk := {2kp+1, 2kp+3,..., 2(k+1)p−
1} (0 ≤ k ≤ m−1), each of size p. On block Bk, ψj = πj 2p ∈ (kπ, (k +1)π), so sin(ψj) > 0 for even
k and sin(ψj) < 0 for odd k. For odd m = 2r + 1, λj = −1/(sin ϕj sin ψj) > 0 ⇐⇒ k is odd,
yielding r blocks of size p, hence n+ = pr + 1. For even m = 2r, on 1 ≤ j <pm (0 ≤ k ≤ r − 1)
we have cot(ϕj) > 0, so λj = − cot(ϕj)/ sin(ψj) > 0 ⇐⇒ k is odd, yielding ⌊r/2⌋ blocks of size
p; by reflection symmetry λ2pm−j = λj, the odd spectrum contributes 2p⌊r/2⌋ positive modes,
giving n+ = 2p⌊r/2⌋ + 1.
6 Formal Verification in Lean 4.36.0 and Exact-Q Audit
6.1 Standalone Constructive Lean 4.36.0 Core
The file src/lean/TwistedTorusDoubleLoopCore.lean compiles cleanly under Lean 4.36.0
with zero Mathlib imports and -DwarningAsError=true (audited axiom footprint in Table 1):
• thm1_inverse_numerator_coprime: formally proves for all odd q = 2p + 1 and odd
m = 2r + 1 that m(q2 + qm − 1) = 4λ0(q,m) + q and gcd(q2 + qm − 1, q2λ0(q,m)) = 1.
• thm2_odd_even_2adic_no_odd_zeros: formally proves for all p,u,k ∈ N and r ≥ 1 that
(2u + 1)(2r − 2) ⁄= (2k + 1)(2p + 1)(2r), certifying that no odd Fourier mode ever vanishes
in odd-even T (2p + 1, 2r).
• thm3_even_q_mobius_lifting_parity: formally proves unconditional oddness of both
˜λ0(p, 2r) = 2r2 + 2pr − 1 and the half Pell–Lucas sequence Hr for all p,r ∈ N.
• thm4_finite_exact_certificates: zero-axiom kernel-decided (decide) certificates for
high-gcd collisions T (3, 15), T (9, 9), T (3, 51), singular nullity T (9, 8), and lifted Pell–Lucas
collision T (6, 6).
Circulant diagonalization, trigonometric products, Lemma 3.1’s character checks, and PID lo-
calization over Z[ 1 2 ] are proved analytically in Sections 2–5 and independently audited in exact
arithmetic below.
6.2 Zero-Float Exact-Q Computational Audit
The companion verifier src/python/verify_f90_twisted_torus.py enforces at runtime via
Python’s ast module that zero float literals (AST_FLOATS=0) and zero true-division operators
(AST_DIVS=0) occur anywhere in the script (full JSON results saved to data/f90_exact_verification.json).
All Smith Normal Forms use arbitrary-precision Euclidean elimination over Z; all high-order p-
adic audits (T (3, 15), T (9, 9), T (3, 51) up to N = 153) use exact modular elimination modulo 38;
15

Table 2: Selected exact integer witnesses certified by verify_f90_twisted_torus.py.
Graph N = qm λ0 Exact Inertia (n+, n0, n−) Nullity Exact SNF / p-Adic Certificate
T (3, 7) 21 50 (7, 0, 14) 0 SNF = diag(115, 95, 450) (| det | = 312 · 50)
T (7, 3) 21 50 (7, 0, 14) 0 SNF = diag(119, 49, 2450) (| det | = 74 · 50)
T (5, 7) 35 102 (13, 0, 22) 0 SNF = diag(129, 255, 2550)
T (3, 15) 45 198 — 0 3-adic exps: (031, 213, 41) (v3(λ0) = 2)
T (9, 9) 81 360 — 0 3-adic exps: (073, 47, 61) (v3(λ0) = 2)
T (3, 51) 153 2052 — 0 3-adic exps: (0103, 249, 51) (v3(λ0) = 3)
T (4, 4) 16 30 (5, 4, 7) 4 SNF = diag(19, 3, 3, 15, 04) (H2 = 3, ˜λ0 = 15)
T (6, 5) 30 81 (7, 10, 13) 10 SNF = diag(12, 217, 54, 010) (˜λ0 = 27)
T (6, 6) 36 105 (7, 12, 17) 12 SNF = diag(121, 7, 7, 35, 012) (H3 = 7, ˜λ0 = 35)
T (9, 8) 72 300 — 2 dim ker D = gcd(9, 8 − 2) − 1 = 2 (exact-Q rank 70)
all symmetric inertias use exact Bunch–Kaufman congruence reduction over fractions.Fraction;
and all odd-even nullities use exact Gaussian rank over Q. Representative certified witnesses
appear in Table 2.
7 Conclusion
We have established a unified, self-contained spectral, inverse-matrix, and integral-lattice theory
for the twisted torus double-loop circulants T (q,m) = Cay(Zqm, {±1, ±m}) across all q ≥ 2 and
m ≥ 2. Our results resolve the complete four-regime distance spectrum and nullity dichotomy,
establish an explicit 3-column Graham–Lovász-type inverse matrix and exception-free q2-torsion
Smith Normal Form for all odd-odd T (q,m), prove universal Möbius-ladder lifting and half
Pell–Lucas torsion invariance across all even-q lifts T (2p,m), and determine exact positive-
inertia formulas. The primary open problem remaining in the T (q,m) family is determining the
complete closed-form determinant and Smith Normal Form in the fourth regime (odd q, even
m), where our empirical data show quadratic torsion factors such as | det D(T (2p + 1, 4))| =
p(3p + 2)2λ0 interacting with the gcd(q,m − 2) − 1 singular locus.
AI Assistance & Licensing Disclosure. This work was produced by Lluis Eriksson us-
ing Google Antigravity for symbolic exploration, Lean 4.36.0 formalization, zero-float exact-Q
verification, figure generation, and LATEX typesetting; every theorem, proof step, and computa-
tional certificate was independently verified. The manuscript text is released under CC-BY-4.0,
verification data under CC0-1.0, and Lean/Python verification scripts under the MIT License.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Ravindra B. Bapat and Sivaramakrishnan Sivasubramanian. Smith normal form of a dis-
tance matrix inspired by the four-point condition. Linear Algebra and its Applications,
603:301–312, 2020.
[3] Jean-Claude Bermond, Francesc Comellas, and D. Frank Hsu. Distributed loop computer
networks: A survey. Journal of Parallel and Distributed Computing, 24(1):2–10, 1995.
[4] Philip J. Davis. Circulant Matrices. John Wiley & Sons, New York, 1979.
[5] Lluis Eriksson. Exact distance spectrum, universal Graham–Pollak impossibility, Pell–
Lucas Smith normal form, and 2-adic cyclotomic pseudodeterminant laws of generalized
k-power Möbius ladders m(k) 2n . AIRR.SCIENCE Record ARR-2026-3FRAF1JZN79X0TCH
(v1), 2026.
16

[6] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[7] Ante Graovac, Gani Jashari, and Mate Strunje. On the distance spectrum of a cycle.
Aplikace matematiky, 30(4):286–290, 1985.
[8] Richard K. Guy and Frank Harary. On the Möbius ladders. Canadian Mathematical
Bulletin, 10(4):493–496, 1967.
[9] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[10] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York and London, 1972.
[11] C. K. Wong and Don Coppersmith. A combinatorial problem related to multimodule
memory organizations. Journal of the ACM, 21(3):392–402, 1974.
17
