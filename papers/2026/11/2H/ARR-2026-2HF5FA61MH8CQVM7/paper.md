# A Sharp Improvement and First Public Lean 4 Formalization for Erdős Problem #170: 25|A|² ≤ 73N

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Identifier:** `ARR-2026-2HF5FA61MH8CQVM7` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (Lean 4 verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/erdos-170-sparse-rulers (`v1.0.0`)  
**Canonical PDF SHA-256:** `4b4e45c569f74d1f0aec30cba0a6728f58f0ab9c2dc50bf187294e48916d7cfc` (7 pages)

## Abstract

A complete restricted sparse ruler (or restricted difference basis) of span N is a subset A of {0, 1, ..., N} such that every integer d in {1, ..., N} admits a representation d = x - y with x, y in A. Let F(N) denote the minimum cardinality of such a set and set c := liminf F(N)/sqrt(N) (Erdos Problem #170). For sixty-three years the best upper bound was Wichmann's c^2 <= 3 (1963), until an anonymous preprint (ARR-2026-0M01J8552W9GAR5R, November 2026, DOI 10.5281/zenodo.24646267) broke the c^2 = 3 barrier via parabolic baselines, finite-field simultaneous hyperplane covers, and Ruzsa-Erdos-Gal carry-free coordinate folding, proving 125|A|^2 <= 374N (374/125 = 2.992, asymptotically 2.991322...) without releasing public Lean 4 source code. In this work we optimize the continuous baseline/partner geometry to the sharp aspect ratio (R, a) = (7/2, 5/4) -- lying on the exact threshold R - 2a = 1 for complete even-parity coverage by the parabolic baseline alone -- and construct an explicit M = 120 (420-bin) exact integer linear-programming certificate improving the margin below 3 by a factor of ten: 25|A|^2 <= 73N (73/25 = 2.920 < 3) for infinitely many N, with exact asymptotic constant c^2 <= 3269916340681/1120000000000 = 2.91956816... (and 2.91816333... from an unformalized M = 240 refinement). Furthermore, we provide the first public, independently compilable, end-to-end Lean 4 (v4.31.0) + Mathlib formalization of the complete theorem (0 sorry, 0 admit, 0 native_decide, 0 warnings, standard axioms [propext, Classical.choice, Quot.sound] only) at https://github.com/lluiseriksson/erdos-170-sparse-rulers (tag v1.0.0).

## Full Extracted Text

--- Page 1 ---
A Sharp Improvement and First Public Lean 4 Formalization for
Erdős Problem #170: 25|A|2 ≤73N
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
November 30, 2026
Abstract
A complete restricted sparse ruler (or restricted difference basis) of span N ∈N is a
subset A ⊆{0, 1, . . . , N} such that every integer d ∈{1, . . . , N} admits a representation
d = x−y with x, y ∈A. Let F(N) denote the minimum cardinality of such a set and set c :=
lim infN→∞F(N)/
√
N (Erdős Problem #170). For sixty-three years the best upper bound
was Wichmann’s c2 ≤3 (1963), until an anonymous preprint (ARR-2026-0M01J8552W9GAR5R,
November 2026, DOI 10.5281/zenodo.24646267) broke the c2 = 3 barrier via parabolic
baselines, finite-field simultaneous hyperplane covers, and Ruzsa–Erdős–Gál carry-free
coordinate folding, proving 125|A|2 ≤374N (374/125 = 2.992, asymptotically 2.991322 . . . )
without releasing public Lean 4 source code.
In this work we optimize the continuous baseline/partner geometry to the sharp aspect
ratio (R, a) = (7/2, 5/4)—lying on the exact threshold R −2a = 1 for complete even-parity
coverage by the parabolic baseline alone—and construct an explicit M = 120 (420-bin) exact
integer linear-programming certificate improving the margin below 3 by a factor of ten:
25 |A|2 ≤73 N
73
25 = 2.920 < 3

for infinitely many N, with exact asymptotic constant c2 ≤3269916340681/1120000000000 =
2.91956816 . . . (and 2.91816333 . . . from an unformalized M = 240 refinement). Furthermore,
we provide the first public, independently compilable, end-to-end Lean 4 (v4.31.0) +
Mathlib formalization of the complete theorem (0 sorry, 0 admit, 0 native_decide, 0
warnings, standard axioms [propext, Classical.choice, Quot.sound] only) at https:
//github.com/lluiseriksson/erdos-170-sparse-rulers (tag v1.0.0).
1
Introduction and Main Result
Definition 1 (Complete Restricted Sparse Ruler). For N ∈N, a finite set A ⊆{0, 1, . . . , N} is
a complete restricted sparse ruler of span N if for every integer d with 1 ≤d ≤N there exist
x, y ∈A such that y + d = x. Let
F(N) := min
|A| : A ⊆{0, 1, . . . , N} is a complete restricted sparse ruler
	,
c := lim inf
N→∞
F(N)
√
N
.
Erdős Problem #170 asks for the exact asymptotic constant c, or equivalently c2 =
lim infN→∞F(N)2/N.
Classical lower bounds due to Rédei–Rényi [5] and Leech [4] give
c2 ≥2.434 . . . , while on the upper-bound side Wichmann’s explicit block construction [6] stood
at c2 ≤3 for sixty-three years (see also Golay [3] and Erdős–Gál [2]).
In November 2026, an anonymous preprint deposited on AIRR.SCIENCE [1] introduced a
four-stage probabilistic-algebraic construction that broke Wichmann’s c2 = 3 barrier:
1
AIRR.SCIENCE  ·  ARR-2026-2HF5FA61MH8CQVM7 v1  [Mathematics]  30 Nov 2026

--- Page 2 ---
1. a lifted Erdős–Turán parabolic baseline B ⊆[n] × Z/pZ together with an LP-weighted
partner distribution;
2. finite-space probabilistic sampling yielding (q + 1)-matchings of witnesses for almost all
interior targets;
3. a finite-field simultaneous hyperplane cover over F2h
q
separating baseline and partner
marks by parity (Z/2Z); and
4. iterated Ruzsa carry-free cyclic coordinate folding followed by Erdős–Gál exceptional-band
patching.
The construction in [1] fixed the aspect ratio (R, a) = (3, 1) and used M = 4 coarse bins per unit
interval (12 bins total), proving 125|A|2 ≤374N (374/125 = 2.992, asymptotically 2.991322 . . . ).
However, (R, a) = (3, 1) incurs both a geometric aspect-ratio penalty and substantial M = 4
discretization loss, and the accompanying repository did not release Lean 4 source code.
In this note we make two contributions:
• Tenfold improvement in the margin below 3: Optimizing over the sharp baseline-
coverage locus R −2a = 1 locates (R, a) = (7/2, 5/4), where an exact M = 120 (420-bin)
integer LP certificate improves the proven bound from 374/125 = 2.992 to 73/25 = 2.920
(margin 0.080 instead of 0.008 below 3).
• First public,
independently compilable Lean 4 formalization:
All nine
modules—including the 840 LP constraints checked inside the Lean kernel without
native_decide, the finite-field Galois-extension hyperplane cover, a self-contained
finite-sum concentration module avoiding MeasureTheory, the Ruzsa cyclic basis and
iterated coordinate folding, and Erdős–Gál patching—compile cleanly on GitHub Actions
(ubuntu-latest, Lean v4.31.0 + Mathlib) with zero sorry, zero warnings, and standard
axioms only.
Theorem 2 (Main Theorem — Formalized as SparseRulers.restricted_rulers_73_25). For
every L ∈N there exist an integer N > L and a complete restricted sparse ruler A ⊆{0, 1, . . . , N}
such that
25 |A|2 ≤73 N.
Consequently,
lim inf
N→∞
F(N)2
N
≤73
25 = 2.920 < 3.
Moreover, the underlying M = 120 exact integer LP certificate achieves the asymptotic ratio
c2 ≤
54248732
7 · 12000002 = 3269916340681
1120000000000 = 2.919568161322 . . . ,
and an unformalized M = 240 refinement of the same (R, a) = (7/2, 5/4) linear program lowers
this further to 2.91816333 . . . .
Reference
Asymptotic c2
Fixed-margin bound
Public Lean 4
Wichmann (1963) [6]
3.000000 . . .
—
—
Anonymous (Nov 2026) [1]
2.991322 . . .
125|A|2 ≤374N (2.992)
Not released
Eriksson (2026, M = 120)
2.919568 . . .
25|A|2 ≤73N (2.920)
Complete (0 sorry)
Refined LP (M = 240, unformalized)
2.918163 . . .
—
—
Table 1: Progression of upper bounds on Erdős Problem #170.
2

--- Page 3 ---
2
Optimal Parabolic Geometry (R, a) = (7/2, 5/4) and Exact LP
Certificate
Fix discretization parameters M = 120, Nbins = 420 (R = Nbins/M = 7/2), iA = 150
(a = iA/M = 5/4), and scale = 10,000. Given primes q ≥1040 and p ≥1040q2, define:
s := 1 +

p
M · scale

,
m := scale · s,
n := Nbins m = 420 m,
ℓ:= q2.
Note that p ≤Mm ≤p + M · scale = p + 1,200,000, so m = p/120 + O(1).
Define the baseline mark set B ⊆[n] × Z/pZ as the union of the full zero-height fiber and a
lifted Erdős–Turán parabolic arc:
B :=
 {0} × Z/pZ
 ∪
(j, j2 mod p) : iAm ≤j < n
	,
whose cardinality satisfies |B| ≤p + (Nbins −iA)m = p + 270 m. Call a target D = (d, α) ∈
[n] × Z/pZ interior if d + ℓ≤n and p ∤d.
Proposition 3 (Complete Even-Parity Baseline Coverage on R −2a = 1). For every prime
p ≥3 and every interior target D = (d, α), there exist b1, b2 ∈B with b1 ̸= b2, b2.1 + d = b1.1,
and b1.2 −b2.2 = α in Z/pZ.
Proof. Since p ∤d, we have d ≥1, so b1 ̸= b2 follows automatically from b2.1 + d = b1.1. If
d ≥iAm, take b1 = (d, d2 mod p) ∈B and b2 = (0, (d2 −α) mod p) ∈B. If d < iAm, since p
is odd and p ∤d, the element 2d is invertible in Z/pZ; set j0 := (α −d2)(2d)−1 ∈Z/pZ and
let j ∈[iAm, iAm + p) be the unique integer with j ≡j0 (mod p). Because Nbins = 2iA + M
(reflecting the exact identity R −2a = 1) and p ≤Mm, we have
j + d < iAm + p + iAm ≤(2iA + M)m = Nbins m = n.
Thus both b2 = (j, j2 mod p) and b1 = (j + d, (j + d)2 mod p) lie in B, and (j + d)2 −j2 =
2jd + d2 ≡α (mod p).
To handle odd-parity targets, we assign each height j ∈{0, . . . , n −1} an integer ticket
multiplicity
tj := ℓw⌊j/m⌋+ (Mc0) m 1j<ℓ,
where c0 = 5,451 and w0, . . . , w419 ∈N are the 420 nonnegative integer weights stored in
SparseRulers/Weights.lean (structured in 21 chunks of 20 entries with precomputed prefix
sums Pr = P
j<r wj). Let
ktot := Mc0 +
419
X
j=0
wj = 120 · 5451 + 870753 = 1,524,873,
wmax :=
max
0≤j<420 wj = 4,552.
Then the total number of tickets across all positions y ∈[n] × Z/pZ is exact:
T :=
X
y∈[n]×Z/pZ
ty.1 = ktot m p ℓ,
and every position receives at most Rmax := wmaxℓ+ (Mc0)m ≤6000 p tickets.
Proposition 4 (Exact M = 120 Integer LP Certificate and Witness Lower Bound). For each
offset e ∈{0, 1} and bin index i ∈{0, . . . , 419}, define the discrete LP witness sum
LHS(e, i) := M
 wi + c0 1150≤i<420
 +
419
X
j=0
wj
 1150≤j+i+e<420 + 1150≤j−i−e<420
.
3

--- Page 4 ---
Then the integer vector (c0, w0, . . . , w419) in SparseRulers/Weights.lean satisfies
min
e∈{0,1}, 0≤i<420 LHS(e, i) = 1,200,296 ≥M · scale = 1,200,000.
Consequently, for every interior target D = (d, α), the total ticket mass HD := P
y∈E(D) ty.1 on
the set E(D) ⊆[n] × Z/pZ of positions y admitting a baseline witness b ∈B with b −y = D or
y −b = D obeys
M (HD + 8 Rmax) ≥1,200,296 p ℓ.
Proof outline (formalized in Weights.lean and ParabolaSampling.lean). Using prefix sums
Pr =
P
j<r wj, each LHS(e, i) evaluates in O(1) arithmetic operations; Weights.lean
proves equivalence between the prefix-sum evaluator Sfast and the full finite sum S over
Finset.range 420, and verifies all 840 inequalities LHS(e, i) ≥1,200,296 directly inside the
Lean 4 kernel by decide. For an interior target D = (d, α) with i = ⌊d/m⌋, E(D) contains three
families of eligible positions: the zero-fiber witnesses E0(d) (heights d and [0, ℓ) when d ≥iAm),
the upward parabola witnesses Eup(d, α) (heights j −d for j ∈[iAm, n) with j2 −(j −d)2 uncon-
strained via y.2 = j2 −α), and the downward parabola witnesses Edn(d, α) (heights j + d < n).
Inclusion–exclusion over pairwise intersections shows |E0 ∩Eup| + |E0 ∩Edn| + |Eup ∩Edn| ≤8:
any y in Eup ∩Edn satisfies (y.1 + d)2 −α ≡(y.1 −d)2 + α (mod p), forcing 4dy.1 ≡2α
(mod p), which fixes y.1 mod p uniquely and hence yields at most ⌈n/p⌉≤5 heights in [0, n).
Comparing bin counts against p ≤Mm and noting that each y ∈Eup shifts the bin index by at
most e ∈{0, 1} yields M(HD + 8Rmax) ≥LHS(e, i) p ℓ≥1,200,296 p ℓ.
3
Finite-Space Sampling, Hyperplane Cover, Folding, and
Patching
Set k := ktot s q and consider the finite uniform sample space Ω:= (Fin k →Fin T) of size
T k, together with a ticket-to-position map posOf : Fin T →[n] × Z/pZ whose fiber over each
position y has exact cardinality ty.1 (SamplingMain.exists_ticket_map). Note that
k
T =
ktot s q
ktot (scale · s) p ℓ=
q
scale · p ℓ.
Proposition 5 (Deterministic Good Sample via Pure Finite-Sum Concentration). Let q ≥1040
and p ≥1040q2 be primes. There exists a deterministic draw ω ∈Ωsuch that the set Dgood
of interior targets D whose sampled positions {posOf(ωt) : t ∈Fin k} hit strictly more than q
distinct witnessing baseline marks b ∈B omits at most a 10−20 fraction of all targets:
([n] × Z/pZ) \ Dgood
 ≤n p
1020 .
Proof outline (formalized in FiniteProb.lean and SamplingMain.lean). For each interior D,
partition its ticket set A(D) = F
b∈B Ab(D) by choosing one witnessing baseline mark b ∈B
for each y ∈E(D). For fixed b, at most two positions y = b ± D can witness b, so |Ab(D)| ≤
2Rmax ≤12,000 p. By Proposition 4, the expected total hits µD := k|A(D)|/T satisfy
µD =
q HD
10000 p ℓ≥
q
10000 p ℓ
1200296
120
pℓ−48000 p

≥5001
5000 q.
Write Z(ω) := P
t 1ωt∈A(D) and C(ω) := P
b∈B Zb(ω)(Zb(ω) −1), where Zb(ω) counts hits in
Ab(D). Since n ≤1n≥1 +n(n−1) for all n ∈N, the number of distinct witnessed baseline marks
satisfies #Bhit(D, ω) ≥Z(ω) −C(ω). Setting ξ := µD/105, any failure (#Bhit ≤q) forces either
C(ω) ≥ξ or |Z(ω)−µD| ≥ξ, giving the pointwise bound 1bad(D,ω) ≤(Z(ω)−µD)2/ξ2+C(ω)/ξ.
4

--- Page 5 ---
Evaluating exact finite sums over Ω= Fin k →Fin T (FiniteProb.sum_sq_sub_mean_le and
sum_collisions_eq) yields
1
T k
X
ω∈Ω
(Z(ω) −µD)2 ≤µD,
1
T k
X
ω∈Ω
C(ω) =
X
b∈B
k(k −1)
|Ab(D)|
T
2
≤4µD
q
,
because k|Ab(D)|/T ≤(q/(104pq2))(12000p) = 1.2/q ≤4/q. Summing over Ωshows the failure
fraction per interior target is at most 1010/µD + 4 · 105/q ≤10000400000/q. Averaging over all
interior targets selects ω ∈Ωfailing on at most (10000400000/q)|Dint| ≤np/(2 · 1020) interior
targets; adding at most (ℓ+ 5)p ≤np/(2 · 1020) non-interior targets gives the 10−20 bound.
Proposition 6 (Hyperplane Labeling, Iterated Carry-Free Folding, and Patching). From the
deterministic sample ω of Proposition 5, we obtain:
1. Labeled set on G = Z/pZ × Z/2Z × F2h
q : Each D ∈Dgood admits a (q + 1)-matching
MD ⊆B × Fin k, and the matchings {MD}D∈Dgood are pairwise edge-disjoint because
b and posOf(ωy) uniquely recover D = ±(b −posOf(ωy)) when d ≥1.
Applying
HyperplaneCover.simultaneous_hyperplane_cover over a degree-r Galois extension
E = GaloisField q r yields a 2h-dimensional Fq-space V (h ≥1) and subspaces Pb (dim h)
and Ry (dim h −1) with Pb + Pb′ = V (b ̸= b′) and S
(b,y)∈MD(Pb + Ry) = V . Placing
(b.1, (b.2, 0, v)) (v ∈Pb) and (posOf(ωy).1, (posOf(ωy).2, 1, v)) (v ∈Ry) gives a labeled
mark set S ⊆[n]×G covering all (d, g) with (d, gp) ∈Dgood, exceptional fraction δ ≤10−20,
and normalized cardinality
σ =
|S|
p
n|G| ≤(p + 270m + ktots) qh
√2np qh
≤170875
100000 = 1.70875
(since (1 + 9/4 + 1524873/1200000)2/7 = 3269916340681/1120000000000 ≈2.91956816 <
1.708752 = 2.9198265625).
2. Iterated cyclic coordinate folding: Removing a cyclic factor Z/rZ via Ruzsa’s cyclic
basis on Z/(u(u −1))Z and base-b carry-free translates (Patching.fold_cyclic_coord)
multiplies σ by (1 + η), increases the span to n′ ≥2n, and adds at most η + 1/n to
δ. Folding the 2h + 2 cyclic coordinates (F2h
q , Z/2Z, Z/pZ) with η = 1/(1020(2h + 10))
incurs total multiplicative factor (1 + η)2h+2 ≤1 + 2 · 10−20 and geometric span error
P2h−1
j=0 n−1
j
≤(2 −21−2h)/n0 < 2/n0, independently of h. This produces a 1-dimensional
integer set S′ ⊆[n3] (n3 ≥1030) with |S′|/√n3 ≤1.70876 and omitted-distance fraction
δ′ ≤10−18.
3. Erdős–Gál patching: Applying Patching.patch_exceptional_distances with γ =
10−6 yields N > L (N + 1 ≥n3 ≥1030) and a complete restricted sparse ruler A ⊆
{0, . . . , N} with
|A|
√
N + 1 ≤(1 + 10−6) · 1.70876 + 6
q
2δ′ + n−1
3
≤1.70877.
Squaring gives 25|A|2 ≤25 · 1.708772(N + 1) ≤(73 −10−3)(N + 1) ≤73N for N ≥1029,
proving Theorem 2.
4
End-to-End Lean 4 + Mathlib Formalization
The entire proof of Theorem 2 is formally verified in Lean 4 (v4.31.0) + Mathlib across
nine modules in the public MIT-licensed repository:
5

--- Page 6 ---
https://github.com/lluiseriksson/erdos-170-sparse-rulers
(tag v1.0.0)
The repository builds cleanly from scratch via lake exe cache get && lake build in 2m42s
on GitHub Actions (ubuntu-latest, verified green CI run #46303601254), with zero sorry,
zero admit, zero native_decide, zero warnings, and zero custom axioms. Running lake env
lean CheckAxioms.lean outputs literally:
’SparseRulers.restricted_rulers_73_25’ depends on axioms:
[propext, Classical.choice, Quot.sound]
Module (SparseRulers/)
Role in Proof
CI Time
FiniteProb.lean
Finite-sum variance & pair-collision bounds on
Fin k →Fin T
2.5 s
Weights.lean
420-bin integer LP certificate (M = 120), 840
inequalities by decide
4.9 s
CarryFolding.lean
Ruzsa cyclic basis on Z/(u(u −1))Z and carry-free
translates
5.7 s
HyperplaneCover.lean
Simultaneous hyperplane covers over F2h
q
via
GaloisField
20 s
FoldingAndPatching.lean
Base-b word carry-basis construction
(lemma3_carry_basis)
19 s
Patching.lean
fold_cyclic_coord and Erdős–Gál
patch_exceptional_distances
14 s
ParabolaSampling.lean
Parabolic baseline geometry and discrete LP bound
H_D_lower_bound
8.3 s
SamplingMain.lean
Sample extraction, disjoint (q + 1)-matchings,
parabola_labeled_set
18 s
Main.lean
Iterated folding of F2h
q × Z/2Z × Z/pZ and
restricted_rulers_73_25
14 s
Table 2: Module architecture and verified GitHub Actions (ubuntu-latest) build times (zero
warnings).
Remark 7 (Kernel WHNF Engineering Note). During formalization in Lean 4.31, defining
s(p) := ⌊p/(M ·scale)⌋+1 caused Nat.add (which recurses on its second argument) to reduce to
Nat.succ in weak head normal form, triggering unary expansion of n(p) = 4,200,000 s(p) during
definitional-equality checks. Rewriting the definition as sParam p := 1 + p / (M * scale)
keeps Nat.add blocked on the variable p, reducing compilation of ParabolaSampling.lean
from a 45-minute timeout to 8.3 s.
5
Attribution, Scope, and AI Disclosure
Attribution.
The four-stage hyperplane-cover + parabolic-baseline + carry-free folding
architecture breaking Wichmann’s c2 = 3 barrier is due to Anonymous (November 2026) [1].
The contribution of the present work is: (i) optimizing the geometric aspect ratio on the exact
R −2a = 1 threshold to (R, a) = (7/2, 5/4) with an exact M = 120 integer LP certificate
improving the proven bound from 374/125 = 2.992 to 73/25 = 2.920 (10× larger margin below
3); and (ii) supplying the first public, independently compilable, end-to-end Lean 4 + Mathlib
formalization (v1.0.0).
Scope.
The formally verified constant is 73/25 = 2.920 (backed by the exact M = 120
certificate at 2.919568 . . . ). The further M = 240 LP refinement (2.918163 . . . ) is reported as an
unformalized numerical observation; determining the exact infimum c of Erdős Problem #170
(between Leech’s lower bound 2.434 . . . and 2.920) remains open.
6

--- Page 7 ---
AI Disclosure and Licenses.
This manuscript and its Lean 4 formalization were developed by
Lluis Eriksson with assistance from Google Antigravity for linear-program optimization, Lean 4
proof engineering, and CI automation. All theorem statements and proofs are mechanically
verified by the Lean 4 kernel. The manuscript is released under CC-BY-4.0 and the Lean 4
verification repository under the MIT License.
References
[1] Anonymous,
A strict upper bound for restricted sparse rulers,
AIRR.SCIENCE
ARR-2026-0M01J8552W9GAR5R (November 2026), DOI 10.5281/zenodo.24646267.
[2] P. Erdős and I. S. Gál, On the representation of 1, 2, . . . , N by differences, Indag. Math. 10
(1948), 379–382.
[3] M. J. E. Golay, Notes on the representation of 1, 2, . . . , n by differences, J. London Math.
Soc. (2) 4 (1972), 729–734.
[4] J. Leech, On the representation of 1, 2, . . . , n by differences, J. London Math. Soc. 31 (1956),
160–169.
[5] L. Rédei and A. Rényi, On the representation of the numbers 1, 2, . . . , N by means of
differences, Mat. Sb. (N.S.) 24(66) (1949), 385–389.
[6] B. Wichmann, A note on restricted difference bases, J. London Math. Soc. 38 (1963),
465–466.
7
