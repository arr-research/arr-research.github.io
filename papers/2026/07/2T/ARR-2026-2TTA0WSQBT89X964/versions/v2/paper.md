# Exact Boundary-Dressed Transfer Bridges, Parity-Dependent Denominator Obstructions, and Constructive Schur-Harnack Contraction for the Spatial Z2 Lattice Slice

Exact Boundary-Dressed Transfer Bridges,
Parity-Dependent Denominator Obstructions, and
Constructive Schur–Harnack Contraction for the
Spatial Z2 Lattice Slice
Lluis Eriksson∗
December 5, 2026
Abstract
We resolve the formal and analytic gaps of finite-volume transfer-matrix bridges on the spatial
Z2 lattice cylinder {0, . . . , N}×{1, . . . , L}. Working completely self-containedly from the explicit
Ising transfer kernel Kβ(σ, τ) = QL
j=1 kβ(σj, τj) (kβ(σ, τ) ∈{a, b} with a = eβ > b = e−β > 0)
and spatial slice weight wγ(σ) = g
2PL−1
j=1 σjσj+1 (g = eγ > 0), we prove exact open-boundary,
arbitrary interior bulk (0 ≤t1 ≤t2 ≤N), and periodic temporal torus (Z/NZ) operator
bridges for symmetric positive kernels with square-root dressing s = √wγ > 0, resolving which
identities require matrix symmetry and separating unnormalized path sums from normalized
Gibbs expectations. Rescaling by the Perron eigenvalue λ0 > 0 via ˜T := λ−1
0
˜K with unit
eigenvector Ω( ˜TΩ= Ω), we prove fluctuation-sector invariance on Ω⊥and close three issues
concerning normalized decay: (i) for every even horizon N = 2m ≥2, the normalized partition
denominator is unconditionally bounded below by Zopen
2m /λ2m
0
= c2
0 + ∥˜T mϕ⊥∥2
2 ≥c2
0 > 0;
(ii) an exact six-term quadratic expansion holds for the connected covariance numerator of
distinct observables A, B without assuming EN[A] = 0, yielding explicit O(rN) geometric decay
whenever c2
0 −rN∥ϕ⊥∥2
2 > 0; and (iii) an explicit two-state parametric witness establishes
that at odd N, denominator cancellation can amplify normalized fluctuation ratios by (4δ)−1
(250.375× at δ = 10−3) above naive c−2
0 rN bounds, proving the finite-N threshold hypothesis
sharp. Finally, we discharge the contraction hypothesis constructively at every fixed L ≥1 via
Harnack–Perron–Doeblin–Schur minoration rSchur(L) = 1−(mmin/Mmax)2 < 1 and closed-form
Z2 parity diagonalization at L = 2 (rexact ≤rDoeblin ≤rSchur < 1), while preserving explicit
non-uniformity in L →∞and making no claim toward continuum limits, reflection positivity, or
non-Abelian gauge theory. All 16 Lean 4.36.0 declarations (13 universal Mathlib-free theorems
and 3 zero-axiom decide certificates) and 22 + 5 + 3 + 128 + 64 + 24 zero-float interval checks
compile deterministically in an open repository, covering both explicit open-boundary covariance
identities and interior bulk-slice transfer formulas under a consistent parity-block convention.
1
Introduction and Revision Summary
Finite-extent transfer-matrix reductions on a spatial Z2 strip {0, . . . , N} × {1, . . . , L} symmetrize
non-constant spatial weights wγ(σ) > 0 [1, 2] into the symmetric positive kernel
˜K := diag(s)Kβ diag(s),
s := √wγ.
A prior version of this note (ARR-2026-2TTA0WSQBT89X964 v1) left four essential mathematical
and reproducibility defects: (1) definitions and symmetry/positivity hypotheses of Kβ and wγ were
outsourced to unrefereed companion notes rather than stated explicitly; (2) rescaling by the Perron
eigenvalue λ0 was misphrased as normalizing the vacuum vector rather than defining ˜T := λ−1
0
˜K,
∗Independent Researcher, Östersund, Sweden. Correspondence: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-2TTA0WSQBT89X964 v2  [Mathematical Physics]  5 Dec 2026


and the requirement of kernel symmetry for Ω⊥-invariance was misattributed; (3) the connected
covariance bound was never stated or proved for general distinct observables (A, B), conflated
Ω-orthogonality ⟨Ω, s · A⟩= 0 with finite-N Gibbs centering EN[A] = 0, restricted observables to
boundary slices (0, N), and overlooked odd-N denominator shrinkage in Zopen
N
/λN
0 ; and (4) the
contraction assumption ∥˜T|Ω⊥∥≤r < 1 was carried undischarged without a standalone repository
or verification artifact.
The present revision remedies every point completely and self-containedly:
1. Self-contained model and arbitrary-slice/periodic bridges (Definition 1, Theo-
rem 2): We define Kβ, wγ, s = √wγ, ˜K, and ˜T = λ−1
0
˜K explicitly, prove open-boundary,
general interior bulk (0 ≤t1 ≤t2 ≤N), and periodic temporal torus (Z/NZ) bridges with
explicit symmetry and positivity hypotheses, and inventory exact symmetry dependencies
(Remark 6).
2. Even-time safety, finite-N connected covariance, and odd-N counterexample
(Theorems 3–4): We prove Zopen
2m /λ2m
0
≥c2
0 unconditionally for every even horizon N = 2m,
derive the exact six-term expansion for the connected covariance numerator of arbitrary
distinct observables A, B with non-circular denominator control for c2
0 > rN∥ϕ⊥∥2
2, and
formalize an exact parametric odd-N family violating naive c−2
0 rN decay by ∼(4δ)−1.
3. Constructive spectral gap discharge and deterministic reproducibility (The-
orem 5): We prove a parameter-free Schur–Harnack contraction rate rSchur(L) = 1 −
(mmin/Mmax)2 < 1 valid for every finite spatial width L ≥1, together with exact L = 2
Z2-parity block diagonalization showing rexact ≤rDoeblin ≤rSchur < 1 and g = 1 ⇒rexact =
tanh β, accompanied by a standalone Mathlib-free Lean 4.36.0 development and an AST-
audited zero-float interval verifier.
2
Self-Contained Model Setup and Exact Transfer Bridges
For integers L ≥1 and N ≥1, set [d] := {0, . . . , d −1} with d = 2L, identifying configurations
σ ∈{+1, −1}L with indices in [d]. We write ⟨u, v⟩:= Pd−1
i=0 uivi and ∥u∥2 :=
p
⟨u, u⟩on Rd,
(u · v)i := uivi for entrywise products, and MA := diag(A0, . . . , Ad−1) for A ∈Rd.
Definition 1 (Coupled Spatial Z2 Cylinder, Dressed Kernel, and Normalized Transfer Operator).
Fix parameters β > 0 and γ ∈R, and set a := eβ, b := e−β (a > b > 0), and g := eγ > 0.
1. Symmetric time-bond kernel: Define kβ(σj, τj) := a if σj = τj and b if σj̸ = τj, and
Kβ(σ, τ) :=
L
Y
j=1
kβ(σj, τj) > 0,
Kβ(σ, τ) = Kβ(τ, σ).
2. Spatial weight and square-root dressing: Define wγ(σ) := g2PL−1
j=1 σjσj+1 > 0 and its
strictly positive square root s(σ) :=
q
wγ(σ) = g
PL−1
j=1 σjσj+1 > 0 (with empty sum 0 when
L = 1, so s(σ) = 1). More generally, for any kernel K ∈Rd×d and dressing vector s ∈Rd,
define the dressed kernel
˜K(i, j) := siK(i, j)sj.
3. Open and periodic Gibbs path weights: Set wi := s2
i . For a path X : [0, N] →[d] on
open boundaries, define
W open
N
(X) :=
 N
Y
t=0
wXt
! N−1
Y
t=0
K(Xt, Xt+1)
!
,
Zopen
N
:=
X
X:[0,N]→[d]
W open
N
(X).
2


On the temporal torus TN := Z/NZ (with XN ≡X0), define
W per
N (X) :=
N−1
Y
t=0
wXt K(Xt, Xt+1 mod N),
Zper
N
:=
X
X:TN→[d]
W per
N (X).
Whenever Kij > 0 and si > 0 for all i, j ∈[d] (in particular for (Kβ, wγ)), both Zopen
N
> 0
and Zper
N
> 0, defining genuine probability expectations EN[·] and Eper
N [·].
4. Perron normalization (operator rescaling): When ˜K is symmetric and strictly positive,
Perron–Frobenius theory [3] yields a simple leading eigenvalue λ0 > 0 and a unique unit
eigenvector Ω∈Rd with Ωi > 0, ∥Ω∥2 = 1, and ˜KΩ= λ0Ω. We define the rescaled transfer
operator
˜T := λ−1
0
˜K,
so that
˜T = ˜T ⊤
and
˜TΩ= Ω.
Algebraic path induction handles arbitrary finite-state kernels and separates what requires
matrix symmetry from what does not.
Theorem 2 (Exact Boundary-Dressed Transfer Bridges). Let d ≥1, N ≥1, K ∈Rd×d, and
s, A, B ∈Rd. Let TK and T ˜
K denote the matrix operators of K and ˜K(i, j) = siK(i, j)sj.
(a) Pointwise dressing identity (no symmetry needed; Lean 2.1): For every path
X : [0, N] →[d],
W open
N
(X) = sX0sXN
N−1
Y
t=0
˜K(Xt, Xt+1).
(b) Generic symmetric path sum (Lean 2.2): For any matrix K ∈Rd×d and u, v ∈Rd,
the path sum equals
D
u, T N
K v
E
; assuming K(i, j) = K(j, i) for all i, j ∈[d] additionally gives
self-adjoint equivalence with left action,
X
X:[0,N]→[d]
uX0vXN
N−1
Y
t=0
K(Xt, Xt+1) =
D
u, T N
K v
E
=
D
T N
K u, v
E
.
(c) Boundary spatial expectation bridge (Lean 2.3): If K is symmetric, then
X
X:[0,N]→[d]
AX0BXN W open
N
(X) =
D
s · A, T N
˜
K (s · B)
E
.
(d) Interior bulk two-time bridge (Lean 2.4): If K is symmetric and 0 ≤t1 ≤t2 ≤N, then
X
X:[0,N]→[d]
AXt1BXt2W open
N
(X) =
D
s, T t1
˜
K MA T t2−t1
˜
K
MB T N−t2
˜
K
s
E
,
and setting A = B ≡1 gives Zopen
N
=
D
s, T N
˜
K s
E
. Whenever Zopen
N
> 0 (guaranteed when
Kij > 0 and si > 0),
EN[A(Xt1)B(Xt2)] =
D
s, ˜T t1 MA ˜T t2−t1 MB ˜T N−t2s
E
D
s, ˜T Ns
E
.
(e) Periodic temporal torus trace bridge (Lean 2.5): If K is symmetric and 0 ≤∆t ≤N,
the site weights wXt = s2
Xt around the closed cycle TN factor symmetrically into ˜K without
boundary terms, yielding
X
X:TN→[d]
AX0BX∆t mod N W per
N (X) = Tr

MA T ∆t
˜
K MB T N−∆t
˜
K

,
Zper
N
= Tr(T N
˜
K ).
3


Proof. For (a), pairing each interior factor wXt = s2
Xt across t = 1, . . . , N −1 with s2
X0 at t = 0 and
s2
XN at t = N regroups QN
t=0 s2
Xt
QN−1
t=0 K(Xt, Xt+1) = sX0sXN
QN−1
t=0 sXtK(Xt, Xt+1)sXt+1. For
(b), induction on N sums over XN into (TKv)XN−1 for general K, yielding
D
u, T N
K v
E
; assuming
K(i, j) = K(j, i) ensures TK = T ⊤
K so
D
u, T N
K v
E
=
D
T N
K u, v
E
, matching the left-acting matVec
convention formalized in Lean 2.2–2.5 (see RT-03). Combining (a) and (b) applied to ˜K with
u = s · A, v = s · B yields (c). For (d), splitting paths at t1 and t2 inserts diagonal multipliers
MA and MB between induction steps over [0, t1], [t1, t2], and [t2, N], and cancelling λN
0 between
numerator and denominator converts T ˜
K into ˜T. For (e), writing wXt = sXtsXt around the closed
ring shifts one s backward to each bond (t−1, t) modulo N, yielding P
i,j Ai(T ∆t
˜
K )ijBj(T N−∆t
˜
K
)ji =
Tr(MAT ∆t
˜
K MBT N−∆t
˜
K
).
3
Fluctuation-Sector Invariance, Even-Time Safety, and Odd-N
Obstruction
Theorem 3 (Orthogonal Invariance, Unconditional Even-N Denominator Floor, and Finite-N
Covariance Decay). Let ˜T ∈Rd×d be symmetric ( ˜Tij = ˜Tji) with unit fixed vector Ω∈Rd (∥Ω∥2 = 1,
˜TΩ= Ω). Let s, A, B ∈Rd, and orthogonalize in Rd:
s = c0Ω+ ϕ⊥,
s · A = αAΩ+ u⊥
A,
s · B = βBΩ+ u⊥
B,
where c0 := ⟨Ω, s⟩, αA := ⟨Ω, s · A⟩, βB := ⟨Ω, s · B⟩, and ϕ⊥, u⊥
A, u⊥
B ∈Ω⊥.
(a) Fluctuation-sector invariance (Lean 3.1): For every u ∈Ω⊥,
D
Ω, ˜Tu
E
=
D ˜TΩ, u
E
=
⟨Ω, u⟩= 0, so ˜T(Ω⊥) ⊆Ω⊥, and the same holds for all powers ˜T N.
(b) Unconditional even-time denominator floor (Lean 3.2): For every integer m ≥1,
symmetry of ˜T m yields
˜Z2m :=
D
s, ˜T 2ms
E
= c2
0 + ∥˜T mϕ⊥∥2
2 ≥c2
0.
In particular, whenever c0̸ = 0 (guaranteed if Ωi > 0, si > 0), ˜Z2m ≥c2
0 > 0 holds with no
small-gap or large-m threshold.
(c) Exact covariance numerator expansion and finite-N geometric decay (Lean 3.3):
In the setup of Definition 1 and Theorem 2(c)–(d), let ˜ZN :=
D
s, ˜T Ns
E
= Zopen
N
/λN
0 and
suppose ˜ZN > 0. Define the boundary connected covariance
CovN(A(X0), B(XN)) := EN[A(X0)B(XN)] −EN[A(X0)]EN[B(XN)],
and set Ncov(N) := ˜Z2
N CovN(A(X0), B(XN)). Then the scaled boundary numerator expands
as the exact six-term identity
Ncov(N) = c2
0
D
u⊥
A, ˜T Nu⊥
B
E
−c0αA
D
ϕ⊥, ˜T Nu⊥
B
E
−c0βB
D
u⊥
A, ˜T Nϕ⊥
E
+ αAβB
D
ϕ⊥, ˜T Nϕ⊥
E
+
D
ϕ⊥, ˜T Nϕ⊥
E D
u⊥
A, ˜T Nu⊥
B
E
−
D
u⊥
A, ˜T Nϕ⊥
E D
ϕ⊥, ˜T Nu⊥
B
E
.
Moreover, if ∥˜Tv∥2 ≤r∥v∥2 for all v ∈Ω⊥with r ∈[0, 1) and c2
0 −rN∥ϕ⊥∥2
2 > 0, then
˜ZN ≥c2
0 −rN∥ϕ⊥∥2
2 > 0 (and ˜Z2m ≥c2
0 when N = 2m) and
CovN(A(X0), B(XN))
 ≤rNK(A, B, s) + 2r2N∥ϕ⊥∥2
2∥u⊥
A∥2∥u⊥
B∥2
 c2
0 −rN∥ϕ⊥∥2
2
2
,
(1)
where K(A, B, s) := c2
0∥u⊥
A∥2∥u⊥
B∥2+|c0|
 |αA|∥ϕ⊥∥2∥u⊥
B∥2+|βB|∥u⊥
A∥2∥ϕ⊥∥2
+|αAβB|∥ϕ⊥∥2
2,
and at even horizons N = 2m the denominator may unconditionally be replaced by c4
0.
4


Proof. Part (a) is immediate from ˜T = ˜T ⊤and ˜TΩ= Ω. By (a),
D
Ω, ˜T Nv
E
= 0 whenever v ∈Ω⊥,
so expanding ˜ZN =
D
c0Ω+ ϕ⊥, c0Ω+ ˜T Nϕ⊥
E
gives ˜ZN = c2
0 +
D
ϕ⊥, ˜T Nϕ⊥
E
. Setting N = 2m and
using symmetry
D
ϕ⊥, ˜T 2mϕ⊥
E
= ∥˜T mϕ⊥∥2
2 ≥0 yields (b). Similarly, Theorem 2(c) normalized by
λN
0 gives
D
s · A, ˜T N(s · B)
E
= αAβB +
D
u⊥
A, ˜T Nu⊥
B
E
,
D
s · A, ˜T Ns
E
= αAc0 +
D
u⊥
A, ˜T Nϕ⊥
E
,
D
s, ˜T N(s · B)
E
= c0βB +
D
ϕ⊥, ˜T Nu⊥
B
E
.
Forming ˜ZN
D
s · A, ˜T N(s · B)
E
−
D
s · A, ˜T Ns
E D
s, ˜T N(s · B)
E
cancels the leading constant c2
0αAβB
identically, leaving the six displayed terms. Under ∥˜T|Ω⊥∥≤r, applying Cauchy–Schwarz iteratively
gives ∥˜T Nv∥2 ≤rN∥v∥2 and |
D
w, ˜T Nv
E
| ≤rN∥w∥2∥v∥2 for v, w ∈Ω⊥.
Hence ˜ZN ≥c2
0 −
|
D
ϕ⊥, ˜T Nϕ⊥
E
| ≥c2
0 −rN∥ϕ⊥∥2
2 > 0, while applying the triangle inequality to all six terms of
Ncov(N) yields (1).
Crucially, Theorem 3(c) makes no circular assumption that EN[A] = 0 (which depends on N
whenever s̸ ∥Ω), directly resolving the finite-N centering objection of v1. Conversely, the threshold
c2
0 > rN∥ϕ⊥∥2
2 cannot be omitted at odd horizons N: when ˜T|Ω⊥has a negative eigenvalue,
D
ϕ⊥, ˜T 2m+1ϕ⊥
E
can partially cancel c2
0.
Theorem 4 (Sharp Odd-N Denominator Amplification Counterexample; Lean 3.4 and C2). Fix
ε ∈(0, 1/2) and δ > 0. Consider the two-state symmetric stochastic kernel, boundary vector, and
observable
Kε :=
 
ε
1 −ε
1 −ε
ε
!
,
s :=
 
δ
1
!
,
A :=
 
1
−δ
!
.
Then Ω=
1
√
2(1, 1)⊤satisfies KεΩ= Ω(λ0 = 1), r := 1 −2ε ∈(0, 1) is the exact spectral gap
contraction on Ω⊥(since KεΩ−= −rΩ−for Ω−=
1
√
2(1, −1)⊤), and u := s · A = (δ, −δ)⊤∈Ω⊥
satisfies ∥u∥2
2 = 2δ2 and c2
0 = ⟨Ω, s⟩2 = (1+δ)2
2
. For every horizon N ≥1,
ZN = (1 + δ)2 + (−1)N(1 −δ)2(1 −2ε)N
2
,
EN[A(X0)A(XN)] = (−1)N2δ2(1 −2ε)N
ZN
.
In particular, along the rational family ε = δ2 (0 < δ < 1/
√
2), at N = 1 the denominator shrinks
to Z1 = 2δ+δ2(1−δ)2, so |E1[A(X0)A(X1)]| exceeds the naive Perron-denominator bound r∥u∥2
2/c2
0
by a factor scaling as (4δ)−1 (250.375× at δ = 10−3), whereas at every even horizon N = 2m one
has Z2m ≥c2
0 and |E2m[A(X0)A(X2m)]| ≤r2m∥u∥2
2/c2
0.
Proof. Decomposing s =
1+δ
√
2 Ω+ δ−1
√
2 Ω−and u =
√
2δ Ω−gives KN
ε Ω= Ωand KN
ε Ω−=
(−r)NΩ−, producing both closed forms immediately. At N = 1 with ε = δ2, r = 1 −2δ2, Z1 =
(1+δ)2−(1−δ)2(1−2δ2)
2
= 2δ + δ2(1 −δ)2, and the amplification ratio is
|E1|
r∥u∥2
2/c2
0 = c2
0
Z1 =
(1+δ)2
4δ+2δ2(1−δ)2 ∼
1
4δ as δ ↓0. For N = 2m, (−1)2m = +1, so Z2m = (1+δ)2+(1−δ)2r2m
2
≥(1+δ)2
2
= c2
0.
4
Constructive Schur–Harnack Contraction and Exact L = 2
Parity Spectrum
We now discharge Theorem 3(c)’s contraction hypothesis ∥˜T|Ω⊥∥≤r < 1 purely constructively
from positive entries of ˜K, without assuming an external spectral gap oracle.
5


Theorem 5 (Constructive Harnack–Doeblin–Schur Gap and Exact L = 2 Parity Spectrum).
Suppose ˜K ∈Rd×d is symmetric with strictly positive entries 0 < mmin ≤˜K(i, j) ≤Mmax for
all i, j ∈[d] (d ≥2), Perron eigenvalue λ0 > 0, unit eigenvector Ω∈Rd (Ωi > 0, ∥Ω∥2 = 1,
˜KΩ= λ0Ω), and ˜T = λ−1
0
˜K.
(a) Harnack–Doeblin minoration (Lean 4.1–4.3): Define αHarnack := (mmin/Mmax)2 ∈
(0, 1] and αopt := mini,j ˜T(i, j)/(ΩiΩj). Every entry (i, j) satisfies the rank-one minorization
˜T(i, j) ≥αopt ΩiΩj ≥αHarnack ΩiΩj.
(b) Constructive Schur contraction on Ω⊥: For any α ∈(0, αopt], setting Pij := ˜T(i, j) −
αΩiΩj ≥0 gives PΩ= (1 −α)Ωand, for every u ∈Ω⊥,
|
D
u, ˜Tu
E
| = | ⟨u, Pu⟩| ≤(1 −α)∥u∥2
2,
so that
∥˜Tu∥2 ≤(1 −α)∥u∥2.
In particular, defining rDoeblin := 1−αopt and rSchur(L) := 1−αHarnack = 1−(mmin/Mmax)2 <
1, the non-Perron spectral radius rexact := ∥˜T|Ω⊥∥2 obeys
rexact ≤rDoeblin ≤rSchur(L) < 1
for every fixed finite spatial extent L ≥1 and arbitrary β > 0, γ ∈R.
(c) Exact Z2-parity diagonalization at L = 2 (Lean 4.4): Specializing Definition 1 to
(Kβ, wγ) at L = 2 (a > b > 0, g > 0, hence a2 −b2 > 0) with the four ordered spin
states {(+1, +1), (+1, −1), (−1, +1), (−1, −1)} and dressing sγ = (g, g−1, g−1, g)⊤, the
orthonormal parity basis
e(1)
+ =
1
√
2(1, 0, 0, 1)⊤, e(2)
+ =
1
√
2(0, 1, 1, 0)⊤, e(1)
−=
1
√
2(1, 0, 0, −1)⊤, e(2)
−=
1
√
2(0, 1, −1, 0)⊤
block-diagonalizes ˜K into a 2 × 2 even sector and diagonal odd sector:
B+ =
 
(a2 + b2)g2
2ab
2ab
(a2 + b2)g−2
!
,
B−= diag
 λo,1, λo,2
,
where λo,1 := (a2 −b2)g2 and λo,2 := (a2 −b2)g−2, with det(B+) = (a2 −b2)2 > 0,
strictly positive quadratic eigenvalues λ0 > λe,−> 0 on B+ and λo,1, λo,2 > 0, exact
parity gap rexact(a, b, g) = max(λe,−, λo,1, λo,2)/λ0, and decoupled specialization g = 1 =⇒
rexact(a, b, 1) = a−b
a+b = tanh β.
Proof. For (a), since Ωk > 0 and ∥Ω∥2 = 1, λ0 =
D
Ω, ˜KΩ
E
= P
p,q Ωp ˜K(p, q)Ωq ≥mmin(P
p Ωp)2.
Meanwhile λ0Ωi = P
k ˜K(i, k)Ωk ≤Mmax
P
k Ωk for each i, and likewise for j.
Multiplying
these two bounds yields λ2
0ΩiΩj ≤M2
max(P
k Ωk)2 ≤M2
max
mmin λ0, hence dividing by λ0 > 0 gives
λ0ΩiΩj ≤M2
max
mmin
=⇒αHarnackΩiΩj ≤mmin
λ0
≤˜T(i, j), proving αHarnack ≤αopt. For (b), for any
u ∈Rd with u ⊥Ω,
D
u, ˜Tu
E
= ⟨u, Pu⟩because ⟨u, Ω⟩= 0. Since Pij = Pji ≥0 and Ωi > 0,
weighted AM–GM (|ui||uj| ≤1
2(u2
i Ωj/Ωi + u2
jΩi/Ωj)) yields
| ⟨u, Pu⟩| ≤
X
i,j
Pij|ui||uj| ≤
X
i
u2
i
Ωi
X
j
PijΩj =
X
i
u2
i
Ωi
(1 −α)Ωi = (1 −α)∥u∥2
2.
Since P is real symmetric [4], every eigenvalue µ of ˜T|Ω⊥is an eigenvalue of P (if ˜Tv = µv with
v ⊥Ω, then Pv = ˜Tv = µv), hence |µ| ≤1 −α and therefore ∥˜T|Ω⊥∥2 = max |µ| ≤1 −α. For
(c), direct evaluation of ˜K = diag(g, g−1, g−1, g)Kβ diag(g, g−1, g−1, g) on e(1)
± , e(2)
± kills cross terms
between even and odd subspaces, and det(B+) = (a2 + b2)2 −4a2b2 = (a2 −b2)2. Setting g = 1
gives eigenvalues (a + b)2, (a −b)2 on B+ and (a2 −b2) (multiplicity 2) on B−, and since a > b > 0,
(a −b)2 < (a + b)(a −b) < (a + b)2, leaving a−b
a+b = tanh β.
6


Table 1: Isolated Lean 4.36.0 declaration ledger (SpatialZ2GibbsBridgeV2.lean, 16/16 dec-
larations, zero sorryAx, zero Mathlib dependencies).
Universal theorems 2.1–4.4 formalize
cleared-denominator Nat -> Int and MatPowVec identities (2.5 on the dressed torus trace). Ax-
iom codes: P = propext, C = Classical.choice, Q = Quot.sound, None = kernel decide.
Ref.
Lean Declaration Name
Scope / Role
Axioms
Thm. 2(a)
gibbs_weight_dressing_identity
Pointwise dressing, no symm.
req.
P
Thm. 2(b)
generic_pathSum_eq_dot_matPowVec
Arbitrary [d], symm. K,
N ≥0
P, Q
Thm. 2(c)
gibbs_pathSum_eq_dressed_operator
Open boundary A(X0)B(XN)
P, Q
Thm. 2(d)
bulk_pathSum_eq_operator_bridge
Interior bulk 0 ≤t1 ≤t2 ≤N
P, Q
Thm. 2(e)
periodic_trace_shift_identity
Temporal torus Z/NZ trace
P, Q
Thm. 3(a)
symmetric_fluctuation_sector_invariant
Arbitrary d, ˜TΩ= Ω, u ⊥Ω
P, C, Q
Thm. 3(b)
even_time_partition_denominator_ge_c0_sq
Arbitrary d, ˜Z2m ≥c2
0
P, C, Q
Thm. 3(c)
finiteN_covariance_numerator_exact_expansion
Exact 6-term Ncov(N), A̸ = B
P, C, Q
Thm. 4
odd_N_denominator_amplification_witness
Parametric 2 × 2 MatPowVec
ratio
P, Q
Thm. 5
universal_cauchy_schwarz_sq
Arbitrary-d Cauchy–Schwarz
P, C, Q
Thm. 5(b)
universal_dirichlet_contraction_sq
Arbitrary-d Dirichlet Schur
test
P, C, Q
Thm. 5(a)
harnack_perron_minoration_bound
Arbitrary-d
(m/M)2λ0ΩiΩj ≤˜Kij
P, C, Q
Thm. 5(c)
coupled_L2_ising_parity_block_identity
Exact L = 2 B± blocks & det
P, Q
Cert. C1
cert_gibbs_L2_N2_exact_dressing_and_bulk
Rational L = 2, N = 2 open &
bulk
None
Cert. C2
cert_odd_N_counterexample_rational
Odd-N 250.375× (MatPowVec)
None
Cert. C3
cert_coupled_L2_schur_and_parity_benchmark
L = 2 (3, 1, 2) bounds &
(3, 1, 1)
None
5
Machine-Checked Proofs, Zero-Float Interval Verification, and
Scope
All proofs and quantitative experiments live deterministically in the standalone open-source MIT
repository (GitHub Actions CI green on main and release tag v1.0.0):
https://github.com/lluiseriksson/spatial-z2-gibbs-transfer-bridge-v2
Its Mathlib-free Lean 4.36.0 development (lean/SpatialZ2GibbsBridgeV2.lean, zero sorryAx,
compiled with -DwarningAsError=true and audited by lean/AuditAxioms.lean) proves 16 iso-
lated declarations mapped in Table 1.
Complementing the Lean theorems, scripts/verify_spatial_z2_bridge_v2.py executes
exact Fraction arithmetic and outward-rounded math.isqrt intervals (bits=100, exp_iv 28-term
Taylor enclosure with rigorous remainder), self-verified as ZERO_FLOAT_AST_CLEAN (0 floating-point
literals or calls) with 4/4 passing pytest checks and deterministic digest MASTER_SHA256 equal to
315046e54f281a9a98483e1d9afa829e1a1fea4ea84b66f1ee1988ebdf538482,
spanning five test suites:
• Suite A (22 exact identities, 0 discrepancy): Exhaustive brute-force path sums match
Theorem 2 across L ∈{1, 2, 3}, N ∈{2, 3} (4 boundary, 11 bulk interior including arbitrary
non-Ising dressing s = (2, 3/2, 5/4, 7/3), 7 periodic torus checks).
• Suite B (Connected covariance and even-N denominator, Table 2): For coupled
L = 2 (a = 3, b = 1, g = 2) and distinct A = (2, −1, 0, 1)⊤, B = (1, 1, −2, 0)⊤, all 5 even
horizons N ∈{2, 4, 6, 8, 12} satisfy ˜ZN ≥c2
0 ∈[8.4311420062, 8.4311420063], and all 7 tested
horizons obey (1) with rexact ∈[0.7816964386, 0.7816964387] (Fig. 1(a)).
7


• Suite C (Odd-N denominator obstruction, Table 3): Across δ ∈{10−1, 10−2, 10−3}
(ε = δ2), odd N = 1, 3 amplify normalized ratios up to 250.375313× while even N = 2, 4
remain strictly ≤0.62× (Fig. 1(b)).
• Suite D (128 minorization checks and 64 coupled L = 3 entry bounds, Table 4):
Verifies Theorem 5 across 4 rational L = 2 models (g ∈{1, 6/5, 2, 5/2}), decoupled L = 3
(a = 2, b = 1, g = 1; 64 minorization checks and rSchur ∈[0.9843750000, 0.9843750000]),
coupled L = 3 (a = 2, b = 1, g = 4/3; 64 explicit mmin ≤
˜Kij ≤Mmax checks and
rSchur ∈[0.9998433969, 0.9998433970]), and physical exponential parameters β = 1/2, γ = 1/2
at L = 2 (tanh(1/2) ∈[0.4621171572, 0.4621171573] vs. rexact ∈[0.7175531272, 0.7175531273]
and rSchur(2) = 1 −e−8 ∈[0.9996645373, 0.9996645374]; Fig. 2).
• Suite E (24/24 red-team mutations rejected): Targeted fault injections (RT-01–RT-24,
including dropped dressing, asymmetric kernels, unrescaled ˜K, odd-N naive bounds, Schur
sign flips, and floating-point AST probes) fail deterministically as intended.
2
4
6
8
10
12
Time separation horizon N
10−2
10−1
100
Connected covariance magnitude (log scale)
(a) Coupled L = 2 Covariance & Theorem 3 Envelope
Theorem 3 finite-N bound
Exact |CovN(A(X0), B(XN))|
Leading scale rN
exact‖u ⟂
A ‖‖u ⟂
B ‖/c2
0
10−3
10−2
10−1
Boundary weight asymmetry parameter δ (ε = δ2)
100
101
102
103
|N[A(X0)A(XN)]|/(rN‖u‖2
2/c2
0)
(b) Odd-N Denominator Amplification vs. Even-N Safety
Odd N = 1 (|E1|/naive ∼1/(4δ))
Odd N = 3 violation
Even N = 2 (Z2 ≥c2
0 ⇒ratio ≤1)
Even N = 4 compliance
Figure 1: (a) Connected boundary covariance | CovN(A(X0), B(XN))| for distinct observables at
coupled L = 2 (a = 3, b = 1, g = 2) bounded rigorously by Theorem 3(c) across N = 1, . . . , 12. (b)
Ratio |EN[A(X0)A(XN)]|/(rN∥u∥2
2/c2
0) in Theorem 4 (ε = δ2): odd horizons N = 1, 3 amplify by
∼(4δ)−1 whereas even horizons N = 2, 4 remain unconditionally ≤1.
1.00
1.25
1.50
1.75
2.00
2.25
2.50
2.75
3.00
Spatial coupling weight g = eγ (L = 2, a = 3, b = 1)
10−6
10−5
10−4
10−3
10−2
10−1
100
Spectral gap lower bound 1 −r (log scale)
(a) Discharged Constructive Gaps vs. Spatial Coupling
Exact parity spectral gap 1 −rexact
Constructive Doeblin–Schur gap αopt
Parameter-free Harnack gap (mmin/Mmax)2
λ0/λ0 (Even)
λe, −/λ0 (Even)
λo, 1/λ0 (Odd)
λo, 2/λ0 (Odd)
0.0
0.2
0.4
0.6
0.8
1.0
Normalized eigenvalue μk/λ0
(b) ℤ2-Parity Block Spectrum (L = 2, a = 3, b = 1)
Decoupled g = 1 (tanh β = 0.5)
Coupled g = 2 (rexact ≈0.7817)
Figure 2: (a) Discharged spectral gap lower bounds 1 −r vs. spatial coupling g = eγ (L =
2, a = 3, b = 1): exact parity gap 1 −rexact, Doeblin–Schur gap αopt, and parameter-free Harnack
gap (mmin/Mmax)2. (b) Exact normalized Z2-parity spectrum µk/λ0 comparing decoupled g = 1
(rexact = tanh β = 0.5) and coupled g = 2 (rexact ≈0.7817).
8


Table 2: Exact interval bounds (Suite B) for normalized denominator ˜ZN = ZN/λN
0
(c2
0 ∈
[8.4311420062, 8.4311420063], rexact ∈[0.7816964386, 0.7816964387]), | CovN |, and Theorem 3(c)
envelope at L = 2, (a, b, g) = (3, 1, 2).
N
˜ZN Interval
| CovN(A, B)| (upper)
Thm. 3(c) Bound
1
[8.4337717331, 8.4337717332]
0.187495969140
0.402144106166
2
[8.4312424370, 8.4312424371]
0.145006798449
0.312804125378
3
[8.4311458417, 8.4311458418]
0.113308356752
0.243574495844
4
[8.4311421526, 8.4311421527]
0.088571917893
0.189826793153
6
[8.4311420064, 8.4311420065]
0.054121819636
0.115506306427
8
[8.4311420062, 8.4311420063]
0.033071101365
0.070398726271
12
[8.4311420062, 8.4311420063]
0.012348129969
0.026219081894
Table 3: Suite C odd-N amplification vs. even-N compliance in Theorem 4 (ε = δ2): 6-decimal
outward-rounded upper bounds on Z1 and ratios, and lower bounds on Z2 confirming Z2 ≥c2
0.
(δ, ε)
c2
0
N = 1 (Z1 up, ratio)
N = 2 (Z2 lo, ratio)
N = 3 ratio
N = 4 ratio
(10−1, 10−2)
0.605
0.208100, 2.907257
0.993962, 0.608676
2.703099
0.618256
(10−2, 10−4)
0.51005
0.020099, 25.378135
0.999903, 0.510099
25.133080
0.510199
(10−3, 10−6)
0.5010005
0.002001, 250.375313
0.999999, 0.501001
250.125813
0.501002
Table 4: Suite D constructive contraction hierarchy rexact ≤rDoeblin ≤rSchur < 1 across coupled
(g > 1), decoupled (g = 1), and L = 3 benchmarks (6 models; 64 entry bounds verified on
(3, 2, 1, 4/3)).
(L, a, b, g)
mmin, Mmax
rexact interval
rDoeblin (up)
rSchur interval
(2, 3, 1, 1)
1, 9
[0.5000000000, 0.5000000000]
0.7500000000
[0.9876543209, 0.9876543210]
(2, 2, 1, 6/5)
25/36, 144/25
[0.4431198302, 0.4431198303]
0.5846178828
[0.9854644975, 0.9854644976]
(2, 3, 1, 2)
1/4, 36
[0.7816964386, 0.7816964387]
0.7998138776
[0.9999517746, 0.9999517747]
(2, 4, 1, 5/2)
4/25, 100
[0.8772789201, 0.8772789202]
0.8823392638
[0.9999974400, 0.9999974400]
(3, 2, 1, 1)
1, 8
[0.3333333333, 0.3333333334]
0.7037037038
[0.9843750000, 0.9843750000]
(3, 2, 1, 4/3)
81/256, 2048/81
—
—
[0.9998433969, 0.9998433970]
9


Remark 6 (Epistemic Scope, Symmetry Inventory, and L →∞Scaling Boundary). To avoid any
overstatement beyond what is proved:
1. Where matrix symmetry is actually required: Pointwise dressing (Theorem 2(a)),
the forward path identity
D
u, T N
K v
E
, and the torus trace formula hold for any matrix
K. By contrast, self-adjoint equivalence
D
T N
K u, v
E
=
D
u, T N
K v
E
(formalized in Lean 2.2–
2.5 and checked by RT-03), Ω⊥-invariance (Theorem 3(a)), the even-time norm identity
˜Z2m = c2
0 + ∥˜T mϕ⊥∥2
2 (Theorem 3(b)), and self-adjoint Dirichlet bounds (Theorem 5)
explicitly require symmetry of K (respectively ˜T). The explicit six-term covariance bound in
Theorem 3(c) addresses boundary observables (X0, XN), while Theorem 2(d) supplies the
interior bulk bridge.
2. Finite-L only (no uniform-in-L gap): While rSchur(L) = 1−(mmin/Mmax)2 < 1 is strictly
contractive at every fixed finite width L ≥1, the ratio mmin/Mmax shrinks exponentially
in L (rSchur ∈[0.9998433969, 0.9998433970] already at L = 3, a = 2, b = 1, g = 4/3). Thus
nothing here proves a uniform-in-L spectral gap as L →∞.
3. Coupled γ̸ = 0 vs. decoupled tanh β: For L = 2 with g = 1, rexact = tanh β = 0.5
at (a, b) = (3, 1), whereas coupling g = 2 raises rexact into [0.7816964386, 0.7816964387];
at physical β = γ = 1/2, tanh(1/2) ∈[0.4621171572, 0.4621171573], whereas rexact ∈
[0.7175531272, 0.7175531273] and rSchur(2) ∈[0.9996645373, 0.9996645374]. Decoupled rates
never extrapolate to γ̸ = 0.
4. Excluded directions: Reflection positivity, Osterwalder–Schrader reconstruction, non-
Abelian SU(N) gauge theory, continuum limits, and the Yang–Mills Millennium Problem [5]
remain outside this finite cylinder analysis.
References
[1] J. Glimm and A. Jaffe, Quantum Physics: A Functional Integral Point of View, 2nd ed.,
Springer, New York, 1987.
[2] B. Simon, The Statistical Mechanics of Lattice Gases, Vol. I, Princeton University Press,
Princeton, NJ, 1993.
[3] E. Seneta, Non-negative Matrices and Markov Chains, rev. ed., Springer, New York, 2006.
[4] R. A. Horn and C. R. Johnson, Matrix Analysis, 2nd ed., Cambridge University Press, Cam-
bridge, 2012.
[5] A. Jaffe and E. Witten, “Quantum Yang–Mills theory,” in The Millennium Prize Problems,
Clay Mathematics Institute / AMS, 2006, pp. 129–152.
10
