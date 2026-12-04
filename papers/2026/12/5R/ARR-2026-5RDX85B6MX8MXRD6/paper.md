# Integral Smith Normal Forms of Halved Hypercubes 1/2 Q_d and Folded Hypercubes FQ_d: Exponential Nullity Collapse vs. Closed-Form Walsh-Hadamard Nonsingularity

- **AIRR ID:** `ARR-2026-5RDX85B6MX8MXRD6` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We determine exact integral Smith Normal Forms (SNF) and metric arithmetic structure across all dimensions d >= 3 for two classical 2^{d-1}-vertex hypercube relatives: halved cubes 1/2 Q_d and folded cubes FQ_d. First, for halved cubes 1/2 Q_d, using an explicit half-weight-conserving Z-basis on V(1/2 Q_d) and unimodular border reduction of D[B_d, B_d], we prove for all d >= 3 that SNF(D(1/2 Q_d)) = (1^d, d, 0^{2^{d-1} - d - 1}), collapsing exponentially many dimensions into linear rank d + 1 with single universal torsion d. Second, for folded cubes FQ_d, discrete second-difference summation by parts and a Laurent derivative residue yield an exact closed-form all-d >= 3 evaluation of every even-frequency Walsh-Hadamard distance eigenvalue lambda_{2r}(D(FQ_d)) = (-1)^r C(2r-2, r-1) C(2(M-r+1), M-r+1) / (eps_d C(M, r-1)), proving (-1)^r lambda_{2r} > 0, det D(FQ_d) != 0, and Perron divisibility lambda_0 | s_top(D(FQ_d)) for all d >= 3. Third, FQ_d is bipartite iff d is even (forcing L(FQ_d) ~= Q(FQ_d)), whereas odd d splits L and Q in both rank and odd-adic torsion (e.g. Clebsch graph FQ_5: 2-power singular L vs. 3,5-adic nonsingular Q). Verified on 106/106 exact-integer Python assertions up to d = 12 for Walsh spectra and d = 7 (N = 64) for full SNFs.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Halved Hypercubes
1
2 Qd and Folded Hypercubes F Qd: Exponential Nullity
Collapse vs. Closed-Form Walsh–Hadamard
Nonsingularity
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We determine the structural integral Smith Normal Form (SNF) dichotomy separating two
classical 2d−1-vertex hypercube quotients and parity restrictions: halved cubes 1 2 Qd (d ≥ 3)
and folded cubes F Qd (d ≥ 3). First, for every halved cube 1 2 Qd (even-weight vertices
in Fd 2 joined at Hamming distance 2), expressing shortest-path distance as D( 1 2 Qd)[u, v] = 1
2 |u| + 1 2 |v|− u⊤v collapses all 2d−1 − d − 1 non-basis rows and columns identically over Z via
an explicit (d + 1)-element aﬀine basis {0, e1 + ed, . . . , ed−1 + ed, e1 + e2} conserving half-
weight (1 + 1 − 1 = 1), followed by an exact −2R0/−2C0 border pivot and −(Id−1 + Jd−1)
elimination proving SNF(D( 1 2 Qd)) = (1d, d, 02d−1 −d−1) for all d ≥ 3 (with exact coinci-
dence 1 2 Q4 ∼= CP (4) across A, L, Q, D). Second, by stark contrast, we prove analytically for
every d ≥ 3 that folded cubes F Qd maintain full metric rank 2d−1 (det D(F Qd) ̸= 0) and
obey Perron divisibility λ0 | stop(D(F Qd)): summing discrete second differences and a Laurent
derivative residue derives the closed-form even-frequency Walsh–Hadamard distance spectrum
λ2r (D(F Qd)) = (−1)r (2r−2 r−1 )(2(M −r+1) M −r+1 ) / ( εd ( M r−1 )) (M = ⌊(d − 1)/2⌋, εd = 1 for even d, εd = 2
for odd d), guaranteeing strict sign alternation (−1)r λ2r > 0 for all d ≥ 3 and 1 ≤ r ≤⌊d/2⌋.
Third, F Qd is bipartite iff d is even (forcing L(F Qd) ∼=Z Q(F Qd)), whereas odd d splits L and Q
in both rank and odd-adic torsion (e.g. Clebsch graph F Q5: 2-power singular L vs. 3, 5-adic non-
singular Q). Verified on 106/106 exact-integer Python assertions up to d = 12 for closed-form
Walsh spectra and d = 7 (N = 64) for full SNFs (ast_floats = 0, ast_divs = 0), supported
by 16 Lean 4.36.0 auxiliary identities under -DwarningAsError=true.
1 Introduction
Two canonical 2d−1-vertex relatives of the d-dimensional hypercube Qd sit on opposite sides of
distance-regular quotient symmetry [2, 3]: the halved cube 1 2 Qd, induced on even-weight vectors in
Fd 2, and the folded cube F Qd, obtained by identifying antipodal pairs {x, x ⊕ 1} in Fd 2 (equivalently
joining antipodal vertices in Qd−1). While their classical adjacency/distance spectra and real
distance rank d+1 for 1 2 Qd were established over R [2, 1], integral Smith Normal Forms (SNF) [5, 4]
expose a sharp arithmetic contrast: D( 1 2 Qd) collapses exponentially over Z into linear rank d + 1
with a universal single torsion factor d, whereas D(F Qd) remains nonsingular across all d ≥ 3 with
closed-form alternating central-binomial Walsh eigenvalues.
1
AIRR.SCIENCE  ·  ARR-2026-5RDX85B6MX8MXRD6 v1  [Mathematics]  1 Dec 2026

2 Linear Rank-(d + 1) Collapse of Halved Cubes 1 2 Qd
Theorem 2.1 (Universal Halved-Cube Distance SNF). For every integer d ≥ 3 (N = 2d−1),
SNF
(
D( 1 2 Qd) ) = ( 1d, d, 02d−1−d−1) ,
so rank D( 1 2 Qd) = d + 1 and nullity D( 1 2 Qd) = 2d−1 − d − 1. Moreover, 1 2 Q3 ∼= K4 and 1 2 Q4 ∼=
CP (4) = K2,2,2,2 across all four matrices (A, L, Q, D).
Proof. Because every edge of 1 2 Qd joins even-weight binary vectors of Hamming distance 2, any
shortest path from u to v reduces dH (u, v) = |u ⊕ v| = |u| + |v|− 2u⊤v in pairs of two, yielding
exact metric D( 1 2 Qd)[u, v] = 1 2 |u| + 1 2 |v|− u⊤v for all u, v ∈ V ( 1 2 Qd) ⊂{0, 1}d (with 1 2 |u|∈ Z≥0).
Choose basepoint 0 ∈ V ( 1 2 Qd) and order the explicit (d + 1)-vertex basis
Bd =
(
0, w1, . . . , wd−1, wd
)
, wi = ei + ed (1 ≤ i ≤ d − 1), wd = e1 + e2.
Here 2ed = w1 + w2 − wd in Zd, while the half-weights satisfy 1 + 1 − 1 = 1. Hence every non-basis
weight-2 vector ea + eb with 1 ≤ a < b ≤ d − 1 obeys the simultaneous coordinate and half-weight
identity
ea + eb = (ea + ed) + (eb + ed) − (w1 + w2 − wd), 1 = 1 + 1 − 1,
and every higher even-weight vector v = ∑r s=1(eas + ebs ) (r ≥ 2) reduces recursively over Z with
vanishing sum of Z-bilinear forms and zero net half-weight residual (r − ∑r s=1 1 = 0). Applying row
operations subtracting these Z-linear combinations (with zero-vertex offset restoring net row-weight
zero) from every non-basis row v /∈Bd and symmetrically on columns via U ∈ SLN (Z) annihilates all
2d−1 − d − 1 non-basis rows and columns identically in U D( 1 2 Qd)U ⊤, leaving D[Bd, Bd] ⊕ 02d−1−d−1.
Inside Bd: D[0, wk] = 1 (1 ≤ k ≤ d); for 1 ≤ i ̸= j ≤ d − 1, D[wi, wj ] = 1; D[wd, w1] =
D[wd, w2] = 1; and D[wd, wk] = 2 (3 ≤ k ≤ d − 1). Subtracting row 0 and column 0 from
{w1, . . . , wd} produces the bordered matrix Mred on [0, w1, . . . , wd−1, wd] with border R0 = (0 | 1⊤ d ),
top-left (d − 1) × (d − 1) block −(Id−1 + Jd−1), and Rwd = (1 |−1, −1, 0, . . . , 0 |−2). Replacing
Rwd ← Rwd − Rw1 − Rw2 − 2R0 and symmetrically Cwd ← Cwd − Cw1 − Cw2 − 2C0 turns row/col
wd into (−1 | 0, . . . , 0 | 0), so the {0, wd} submatrix becomes
( 0 −1
−1 0
)
∼Z I2 and eliminates all
border entries (0, wk) and (wk, 0) via Rwk ← Rwk + Rwd , Cwk ← Cwk + Cwd without disturbing
−(Id−1 + Jd−1). Finally, in −(Id−1 + Jd−1), subtracting row w1 from w2, . . . , wd−1 and adding
columns w2, . . . , wd−1 to col w1 isolates (wk, wk) = −1 (2 ≤ k ≤ d − 1) with zero column-w1
coupling below row 1; clearing row w1 via Rw1 ← Rw1 − ∑d−1 k=2 Rwk leaves (w1, w1) = −d, yielding
I2 ⊕ Id−2 ⊕ (d) = Id ⊕ (d). For d = 3, even-weight triples form K4; for d = 4, pairing {u, u ⊕ 1}
identifies 1 2 Q4 with K2,2,2,2 = CP (4).
3 Folded Cubes F Qd: All-d Nonsingular Walsh Spectrum & Bipar-
tite Parity
Identify V (F Qd) = Fd 2/{0, 1d} with {u ∈ Fd−1 2 } where edges join u ∼ u ⊕ eb (1 ≤ b ≤ d − 1) and
u ∼ u ⊕ 1d−1. Shortest-path distance is dF Qd (u, v) = min(|w|, d −|w|) where |w| is the Hamming
weight in Fd 2 lifted canonically to (0, u ⊕ v).
Theorem 3.1 (All-d Folded Cube Bipartite Parity & Exact Walsh Distance Spectrum). For every
integer d ≥ 3:
2

3 4 5 6 7
Hypercube dimension d
101
3 × 100
4 × 100
6 × 100
2 × 101
3 × 101
4 × 101
6 × 101
Matrix rank / nullity (log scale)
(a) Exact Collapse of 1 2Qd vs. Full Rank FQd
Ambient N = 2d − 1 (rank D(FQd))
nullity(D(1 2Qd)) = 2d − 1 − d − 1
rank(D(1 2Qd)) = d + 1
3 4 5 6 7
Hypercube dimension d
101
102
103
Top invariant factor (log scale)
(b) Exponential Torsion in D(FQd) vs. Linear d
stop(D(FQd))
stop(D(1 2Qd)) = d
Figure 1: (a) Exponential nullity gap 2d−1 − d − 1 in 1 2 Qd vs. full rank 2d−1 in F Qd. (b) Linear
torsion d in 1 2 Qd vs. exponential top factor growth in F Qd.
(i) Bipartite Parity: F Qd is bipartite if and only if d is even, in which case D±Q(F Qd)D± =
L(F Qd) (D±[u, u] = (−1)|u|) gives Q(F Qd) ∼=Z L(F Qd) identically; for odd d (e.g., Clebsch
graph F Q5), Q and L split in both rank and odd-adic torsion (SNF(L(F Q5)) = (16, 44, 8, 324, 0)
vs. SNF(Q(F Q5)) = (16, 64, 125, 60)).
(ii) Closed-Form All-d Walsh Distance Spectrum: Let M := ⌊(d − 1)/2⌋ and εd = 1 (d
even), εd = 2 (d odd). In the even-frequency Walsh basis χS (u) = (−1)S·u (S ⊆{1, . . . , d},
|S| = 2r, 1 ≤ r ≤⌊d/2⌋),
λ2r
(
D(F Qd)
)
= 1 2 ∑
x∈Fd 2
min(|x|, d −|x|)(−1)S·x = (−1)r
εd
(2r−2
r−1
)(2(M −r+1)
M −r+1
)
( M
r−1
) . (1)
Consequently, (−1)rλ2r(D(F Qd)) > 0 for all d ≥ 3 and all 1 ≤ r ≤ ⌊d/2⌋, forcing
det D(F Qd) ̸= 0 and Perron divisibility λ0 | stop(D(F Qd)) across all d ≥ 3.
Proof. (i) On the d-bit coset quotient {x, x ⊕ 1d}, vertex weight parity |x| mod 2 is well-defined
on cosets iff |x ⊕ 1d| = d −|x|≡|x| (mod 2), i.e. iff d is even; when d is even, every edge flips 1
bit in {x, x ⊕ 1d} and thus inverts parity (−1)|x|, proving D±QD± = L. When d is odd, flipping
coordinates e1, . . . , ed−1 in Fd−1 2 from 0 to 1d−1 and returning via the single antipodal fold edge
1d−1 ∼ 0 forms an explicit odd d-cycle, making F Qd non-bipartite. Since F Qd is connected and d-
regular, rank L(F Qd) = 2d−1 − 1 always, whereas non-bipartiteness makes Q(F Qd) strictly positive
definite (det Q(F Qd) > 0, rank Q(F Qd) = 2d−1 for every odd d ≥ 3); moreover, on Walsh frequency
|S| = 2r (0 ≤ r ≤⌊d/2⌋), L(F Qd) has eigenvalues 4r (0 at r = 0), whereas Q(F Qd) has eigenvalues
2d−4r (including 2d at r = 0), injecting odd prime divisors of d and d−2r (illustrated by the Clebsch
graph F Q5, where 4r ∈{4, 8} forces 2-power torsion in L while 2d − 4r ∈{10, 6, 2} forces 3- and 5-
torsion in Q). (ii) Diagonalizing D(F Qd) via characters χS (|S| even since χS (x⊕1) = (−1)|S|χS (x))
gives λ2r = 1 2 ∑d k=0 fd(k)c(d) k , where fd(k) := min(k, d − k) and c(d) k := [tk](1 − t)2r(1 + t)d−2r.
First relate d = 2M + 2 and d = 2M + 1: since (1 + t) ∑ c(2M +1) k tk = ∑ c(2M +2) k tk, we have
c(2M +2) k = c(2M +1) k + c(2M +1) k−1 , and checking k ≤ M vs. k ≥ M + 1 gives the uniform identity
3

1 2 3 4
Even Walsh frequency index r = |S|/2
−20
−15
−10
−5
0
5
10
15
20
Walsh eigenvalue λ2r(D(FQd))
(a) Alternating-Sign Nonzero Spectrum (−1)rλ2r > 0
d = 4
d = 5
d = 6
d = 7
d = 8
3 4 5 6 7
Folded cube dimension d
0
5
10
15
20
Cofactor multiplier stop/λ0
1
2
3
2
20
(b) Exact Perron Multiplier stop/λ0 Across FQd
Figure 2: (a) Alternating-sign Walsh eigenvalues (−1)rλ2r > 0 of D(F Qd) (4 ≤ d ≤ 8). (b) Perron
cofactor ratio stop(D(F Qd))/λ0.
f2M +2(k) + f2M +2(k + 1) − 2f2M +1(k) = 1. Hence
2M +2∑
k=0
f2M +2(k)c(2M +2) k − 2
2M +1∑
k=0
f2M +1(k)c(2M +1) k =
2M +1∑
k=0
c(2M +1) k = (1 − t)2r(1 + t)2M +1−2r
⏐⏐⏐
t=1
= 0,
proving λ2r(D(F Q2M +1)) = 1 2 λ2r(D(F Q2M +2)) for all 1 ≤ r ≤ M . For even d = 2M + 2, let
a := r − 1 ≥ 0 and b := M − r + 1 ≥ 0 (a + b = M ), and set Qa,b(t) := (1 − t)2a(1 + t)2b =∑2M
k=0 qktk, so (1 − t)2Qa,b(t) = ∑ c(2M +2) k tk. Because the second discrete difference f2M +2(k) −
2f2M +2(k + 1) + f2M +2(k + 2) vanishes everywhere except at k = M where it equals −2 (with
boundary f2M +2(0) = f2M +2(2M +2) = 0), summation by parts yields λ2r(D(F Q2M +2)) = −qM =
−[tM ]Qa,b(t). Moreover, multiplying by 2tM +1 in the Laurent derivative residue [t−1] d dt ( t−M (1 −
t)2a+1(1 + t)2b−1) = 0 and substituting M = a + b gives identically
0 = [tM ] ( (1−t)2a(1+t)2b−2( −(2a+1)(1+t)2−(2b−1)(1−t)2)) = −(2a+1)[tM ]Qa,b−(2b−1)[tM ]Qa+1,b−1.
With base case [tM ]Q0,M (t) = [tM ](1 + t)2M = (2M M ) , induction on a = r − 1 establishes (1). Every
factor in (1) is strictly positive, ensuring (−1)rλ2r > 0, det D(F Qd) ̸= 0, and Perron divisibility
λ0 | stop (as stopD−1 ∈ ZN ×N maps primitive 1 to (stop/λ0)1 ∈ ZN ) for all d ≥ 3.
4 Computational Verification & Honest Scope
Script verify_f135_halved_folded_cubes_snf.py checks 106/106 exact integer assertions
(ast_floats = 0, ast_divs = 0) covering 1 2 Qd (3 ≤ d ≤ 7, up to N = 64), explicit (d + 1) × (d + 1)
witnesses, 1 2 Q4 ∼= CP (4), full SNFs of F Qd (3 ≤ d ≤ 7), all Table 1 profiles stored explicitly
in data/f135_exact_verification.json, and exact formula (1) across 3 ≤ d ≤ 12. Module
HalvedFoldedCubesSNFCore.lean proves 16 auxiliary scalar parity, rank-nullity, and Perron di-
visibility identities under Lean 4.36.0 (-DwarningAsError=true, axioms strictly within [propext,
Quot.sound]), without formalizing matrix SNFs in Lean; closed-form (A, L, Q) classifications for
1
2 Qd (d ≥ 5) remain open.
4

FQ4 (A) FQ4 (L = Q) FQ5 (A) FQ5 (L) FQ5 (Q) FQ6 (L = Q)
0
20
40
60
80
100
Largest nonzero invariant factor stop
1
16 15
32
60
96
Even-d Bipartite Rigidity (L ≅ ℤQ) vs. Odd-d Split (FQ5)
Figure 3: Largest nonzero invariant factor across A, L, Q illustrating even-d bipartite locking (L ∼=Z
Q) vs. odd-d splitting at the Clebsch graph F Q5.
Table 1: Exact SNF profiles verified in data/f135_exact_verification.json.
Graph (N ) SNF(L) / SNF(Q) SNF(D)
1
2 Q4 ∼= CP (4) (8) (13, 3, 12, 482, 0) / (13, 3, 12, 242, 48) (14, 4, 03) 1
2 Q5 (16) (15, 3, 124, 24, 964, 0) / (16, 84, 16, 964, 960) (15, 5, 010) 1
2 Q7 (64) — (distance D verified through d = 7) (17, 7, 056)
F Q4 ∼= K4,4 (8) (12, 44, 16, 0) / (12, 44, 16, 0) (12, 24, 4, 20)
F Q5 Clebsch (16) (16, 44, 8, 324, 0) / (16, 64, 125, 60) (16, 39, 75)
F Q7 (64) — (distance D verified through d = 7) (128, 29, 46, 2020, 3080)
References
[1] Ghodratollah Aalipour, Aida Abiad, Zhanar Berikkyzy, Jay Cummings, Jessica De Silva, Wei
Gao, Kristin Heysse, Leslie Hogben, Franklin H. J. Kenter, Jephian C.-H. Lin, and Michael
Tait. On the distance spectra of graphs. Linear Algebra and its Applications, 497:66–87, 2016.
[2] Andries E. Brouwer, Arjeh M. Cohen, and Arnold Neumaier. Distance-Regular Graphs. Springer-
Verlag, Berlin, 1989.
[3] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[4] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
5
