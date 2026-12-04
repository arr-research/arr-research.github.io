# From the Gibbs Weight to the Spectral Gap (v4): Exact Transfer-Matrix Reconstruction, Multi-Time OS GNS Quotients, Arbitrary-q Potts Chains, and 2-Leg Coupled Ising Ladders

From the Gibbs Weight to the Spectral Gap (v4):
Exact Transfer-Matrix Reconstruction, Multi-Time
OS GNS Quotients,
Arbitrary-q Potts Chains, and 2-Leg Coupled Ising
Ladders
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
·
AIRR Record ARR-2026-7PRDH0DHH280HRKH (v4)
Abstract
We present a self-contained, machine-checked mathematical-physics framework connecting
microscopic Boltzmann–Gibbs path sums to transfer-matrix spectra, Osterwalder–Seiler (OS)
reflection-positivity GNS Hilbert spaces, and exact spectral mass gaps across four finite-width
lattice spin families, substantially extending version 3 of ARR-2026-7PRDH0DHH280HRKH be-
yond the zero-field one-dimensional Z2 Ising chain. First, for the arbitrary-field (h̸ = 0) open
and periodic Z2 Ising chain over arbitrary positive rational weights (w, u) = (eβ, eh) ∈Q2
>0, we
prove genuinely non-circular 2n+1-history Cartesian-product Boltzmann path-sum identifica-
tions for both open boundary conditions and periodic rings, strict Perron–Frobenius simplicity
(∆> 0 universally), the exact Cayley–Hamilton trace recurrence, and the complete three-way
positivity dichotomy (det T > 0 for β > 0, rank-1 obstruction at β = 0, and indefinite sig-
nature (+, −) for β < 0). Second, for multi-time positive-time observable algebras A(T )
+
of
dimension 2T +1 over T + 1 Euclidean slices, we prove exact Markov-boundary factorization
⟨F, ΘG⟩OS = ΦT (F)(0)ΦT (G)(0) + ΦT (F)(1)ΦT (G)(1) ≥0, establish an exact if-and-only-
if GNS nullspace characterization, and construct an explicit linearly independent basis of all
2T +1−2 OS null vectors alongside rank-2 boundary surjectivity, establishing dim(A(T )
+ /NT ) =
2 for every T ≥0. Third, for the arbitrary-rank q-state Potts chain (q ≥2), we prove non-
circular qn+1-path-sum identification, exact eigen-decomposition, coupled closed-form n-th
power matrix entries and periodic traces, and a universal antiferromagnetic mass-gap floor:
for every q ≥3 and every β < 0, |λ1/λ0| < 1/(q −1) ≤1/2, forcing mq(β) > ln(q −1) ≥ln 2
even as β →−∞, in sharp contrast to q = 2 where m2(β) →0.
Fourth, advancing to
genuine spatial width L = 2 via the 4 × 4 transfer matrix of the coupled 2-leg Ising ladder,
we prove exact Z2 ×Z2 orthogonal block-diagonalization, non-circular 4n+1-path-sum identifi-
cation, a rung-independent even-sector determinant det(Tphys,even) = 4 sinh2(2K∥), universal
strict even–odd interlacing 0 < λeven,−< min(µodd,1, µodd,2) ≤max(µodd,1, µodd,2) < λeven,+
with zero even–odd level crossings for all (K∥, K⊥) ∈R>0 × R (the two odd levels cross-
ing and swapping at K⊥= 0), the exact universal mass-gap sandwich −ln tanh(2K∥) <
mladder(K∥, K⊥) ≤−ln tanh(K∥) (equality iff K⊥= 0), exact rung sign-inversion invari-
ance mladder(K∥, −K⊥) = mladder(K∥, K⊥), strict monotonic decrease of mladder in |K⊥|,
and non-vacuous rank-1 / (+, +, −, −) boundary signatures. All 20 Lean 4.36.0 declarations
(17 universal algebraic/structural theorems and 3 finite zero-axiom benchmark certificates)
are machine-checked without Mathlib (-DwarningAsError=true, zero sorry, zero native_
decide, zero custom axioms), paired with an AST-audited zero-float exact rational Python
verifier (ZERO_FLOAT_AST_CLEAN, 24/24 live red-team rejections, 4/4 automated tests, deter-
ministic SHA-256 manifest).
Keywords: transfer matrix; Osterwalder–Seiler reflection positivity; GNS Hilbert space; q-state
Potts chain; 2-leg Ising ladder; spectral mass gap; Lean 4 formal verification.
1
AIRR.SCIENCE  ·  ARR-2026-7PRDH0DHH280HRKH v4  [Mathematical Physics]  4 Dec 2026


1
Introduction and Supersession Scope
Transfer matrices [1, 5] and Euclidean reflection positivity [3, 4, 7] form the canonical bridge
between microscopic Gibbs weights and quantum-mechanical spectral gaps in lattice statistical
mechanics [6]. Version 3 of AIRR record ARR-2026-7PRDH0DHH280HRKH formalized a pedagogi-
cal transfer-matrix and spectral-gap chain restricted to the zero-field (h = 0) one-dimensional
Z2 Ising spin chain, where the transfer matrix is a 2 × 2 circulant matrix diagonalized by the
fixed Hadamard basis and the reflection form acts only on a single time slice (T = 0). While
clean, that scope suffered from four structural limitations that bounded its mathematical-physics
depth: (i) zero external field (h = 0) avoided non-trivial eigenvector rotation and left the an-
tiferromagnetic indefinite regime unaddressed; (ii) single-slice positivity bypassed the genuine
multi-time Osterwalder–Seiler (OS) GNS quotient construction A(T)
+ /NT with its exponentially
growing nullspace; (iii) restricting to q = 2 missed the qualitative q ≥3 Potts [2] antiferromag-
netic phase-space frustration that protects a universal positive mass-gap floor as β →−∞; and
(iv) spatial width L = 1 had no transverse coupling, no multi-sector symmetry resolution, and
no non-trivial eigenvalue interlacing.
Version 4 supersedes v3 by resolving all four limitations inside a single unified, machine-
checked exact-algebra architecture:
1. Arbitrary-Field (h̸ = 0) Z2 Ising Chain (Section 2, Theorem 1): Truly non-circular
2n+1-history Cartesian-product Boltzmann path-sum identification for both open boundary
conditions and periodic rings, universal strict Perron–Frobenius simplicity ∆> 0, exact
Cayley–Hamilton trace recurrence, and the complete three-way positivity dichotomy across
β > 0, β = 0, and β < 0 over all positive rationals (eβ, eh) ∈Q2
>0.
2. Multi-Time OS Reflection Positivity and Exact GNS Quotient (Section 3, Theo-
rem 2): Exact Markov-boundary factorization of the two-sided 2·4T -history reflection pairing
on the 2T+1-dimensional positive-time algebra A(T)
+ , exact if-and-only-if nullspace characteri-
zation, explicit linearly independent basis of all 2T+1−2 OS null vectors, and rank-2 boundary
surjectivity establishing dim(A(T)
+ /NT ) = 2 for every T ≥0.
3. Arbitrary-Rank q-State Potts Chain and Universal Antiferromagnetic Mass-Gap
Floor (Section 4, Theorem 3): Non-circular qn+1-history Boltzmann identification, exact
spectrum λ0 = a + (q −1)b (multiplicity 1) and λ1 = a −b (multiplicity q −1, distinct when
b̸ = 0), coupled closed-form n-th power matrix entries and periodic traces, and the universal
strict bound |λ1/λ0| < 1/(q −1) ≤1/2 (mq(β) > ln(q −1) ≥ln 2) for all q ≥3 and all β < 0,
contrasted sharply with q = 2 collapse m2(β) →0.
4. Symmetry-Resolved 2-Leg Coupled Ising Ladder, Width L = 2 (Section 5,
Theorem 4):
Exact Z2 × Z2 orthogonal block-diagonalization of the 4 × 4 transfer
matrix, non-circular 4n+1-history path-sum identification, rung-independent even-sector
determinant det(Tphys,even) = 4 sinh2(2K∥), universal strict even–odd four-eigenvalue in-
terlacing 0 < λeven,−< min(µodd,1, µodd,2) ≤max(µodd,1, µodd,2) < λeven,+ with zero
even–odd level crossings for all (K∥, K⊥) ∈R>0 × R, the exact universal mass-gap sandwich
−ln tanh(2K∥) < mladder(K∥, K⊥) ≤−ln tanh(K∥), exact rung sign-inversion invariance
K⊥↔−K⊥, strict monotonic decrease of mladder in |K⊥|, and non-vacuous rank-1 outer-
product and antiferromagnetic (+, +, −, −) boundary signatures.
All 20 Lean 4.36.0 declarations (17 universal theorems and 3 finite benchmark certifi-
cates) are verified without Mathlib in lean/IsingPottsLadderV4.lean, audited via lean/
AuditAxioms.lean, and independently cross-checked against exhaustive Boltzmann path enu-
merations, exact rational Gaussian-elimination ranks, certified pure-rational interval enclosures
for √· and ln(·), and a 24-attack live red-team suite in scripts/verify_ising_v4.py. Com-
panion repository: https://github.com/lluiseriksson/ising-potts-ladder-os-gap-v4
(MIT license, release v1.0.0).
2


2
Theorem 1: Arbitrary-Field Z2 Ising Transfer Matrix and Pos-
itivity Dichotomy
Let σ = (σ0, . . . , σn) ∈{0, 1}n+1 denote a finite spin history with general 2 × 2 bond weight
kernel K : {0, 1}2 →R and boundary observables f, g : {0, 1} →R. In our Lean 4 formalization,
the microscopic Boltzmann path sums are defined without invoking transfer-matrix multiplica-
tion: allHistories explicitly enumerates the Cartesian product of all |S|n spin tail histories
τ = (σ1, . . . , σn), and edgeWeightProd multiplies Qn−1
k=0 K(σk, σk+1) along each history τ. The
universal bridge lemma microscopic_tail_sum_eq_transferPow then proves by induction over
explicit history lists that summing g(σn) Qn−1
k=0 K(σk, σk+1) over all |S|n histories equals (T n
Kg)(σ0)
for every finite state list S.
For the one-dimensional Ising chain [1, 6] with nearest-neighbor coupling β ∈R and external
magnetic field h ∈R, writing w = eβ > 0 and u = eh > 0, the symmetrically split bond transfer
matrix is
T(w, u) =
 wu
w−1
w−1
wu−1

.
(1)
To eliminate all denominators and prove exact integer-ring theorems over every positive rational
point (w, u) = (wn/wd, un/ud) ∈Q2
>0 (wn, wd, un, ud ∈Z>0), we multiply T(w, u) by the positive
scalar wnwdunud > 0 to obtain the cleared-denominator symmetric integer matrix
Trat(wn, wd, un, ud) =
 w2
nu2
n
w2
dunud
w2
dunud
w2
nu2
d

.
(2)
Theorem 1 (Arbitrary-Field Z2 Identification, Simplicity, and Positivity Dichotomy). Let K :
{0, 1}2 →Z be any bond weight kernel with matrix TK, and let wn, wd, un, ud ∈Z>0.
1. Non-circular open and periodic path-sum identification (z2_arbitrary_field_path_
identification): For every n ∈N and every f, g : {0, 1} →Z, the explicit 2n+1-term
microscopic Boltzmann path sums for open boundary conditions and periodic rings satisfy
X
σ0,...,σn∈{0,1}
f(σ0) g(σn)
n−1
Y
k=0
K(σk, σk+1) = ⟨f, T n
K g⟩,
(3)
X
σ0,...,σn∈{0,1}
 n−1
Y
k=0
K(σk, σk+1)
!
K(σn, σ0) = Tr(T n+1
K
).
(4)
2. Universal strict simplicity and positivity dichotomy (z2_field_discriminant_and_
positivity_dichotomy): For Trat at any positive rationals (wn/wd, un/ud):
∆(Trat) = (T00 −T11)2 + 4T01T10 > 0,
Tr(Trat) > 0,
(5)
det(Trat) = u2
nu2
d(w4
n −w4
d).
(6)
Consequently, the Perron–Frobenius eigenvalue λ+ > |λ−| is strictly simple for every (β, h),
and det T(w, u) = w2 −w−2 = 2 sinh(2β) obeys the exact three-way positivity dichotomy:
• wn > wd (β > 0, ferromagnetic): det T > 0, so T is strictly positive definite (λ+ > λ−> 0)
and admits a unique self-adjoint Hamiltonian H = −ln T;
• wn = wd (β = 0, decoupled): det T = 0, giving a rank-1 obstruction (λ−= 0) where no
finite self-adjoint H satisfies T = e−H;
• 0 < wn < wd (β < 0, antiferromagnetic): det T < 0, giving indefinite signature (+, −)
(λ−< 0 < λ+), where T itself is not positive but T 2 is strictly positive definite.
3


3. Exact Cayley–Hamilton trace recurrence (mat2_trace_recurrence): For every 2 × 2
matrix A and every n ∈N, Tr(An+2) = Tr(A) Tr(An+1) −det(A) Tr(An).
Exact verification summary. In verify_ising_v4.py, exhaustive enumeration of 4,088 spin his-
tories across four regimes ((w, u) ∈{(3/2, 5/4), (1, 5/4), (2/3, 5/4), (2, 1)}, n = 0, . . . , 8) matches
⟨f, T ng⟩and periodic Tr(T n) with exact rational residual 0 and satisfies the Cayley–Hamilton
recurrence identically.
At (w, u) = (3/2, 5/4), Tr(T) = 123/40, det(T) = 65/36 > 0, λ+ ≈
2.28472868, λ−≈0.79027132; at (1, 5/4), det(T) = 0, λ+ = 2.05, λ−= 0; at (2/3, 5/4),
det(T) = −65/36 < 0, λ+ ≈2.19081468, λ−≈−0.82414801.
3
Theorem 2: Multi-Time Osterwalder–Seiler Reflection Positiv-
ity and Exact GNS Quotient
A major conceptual gap in single-slice (T = 0) transfer-matrix expositions is that Osterwalder–
Seiler (OS) reflection positivity [3, 4, 7] is only nontrivial on multi-time positive-time observable
algebras A(T)
+
= {F : {0, 1} × {0, . . . , M −1} →R} of dimension 2M = 2T+1 (where M = 2T
indexes all future spin histories (σ1, . . . , σT ) conditioned on the reflection-hyperplane spin s0 ∈
{0, 1}). Because nearest-neighbor interactions couple negative times t < 0 and positive times t > 0
exclusively through the t = 0 hyperplane spin s0, the two-sided Boltzmann weight of a reflected
history (s0, τ−, τ+) factors conditionally as W+(s0, τ−)W+(s0, τ+), where W+(s0, i) > 0 is the
positive-time half-chain Boltzmann weight (with T(w, u) already splitting single-site magnetic
weights symmetrically across each bond endpoint). Thus the unnormalized OS bilinear pairing
over all 2M2 reflected two-sided histories takes the form
⟨F, ΘG⟩OS :=
X
s0∈{0,1}
M−1
X
i=0
M−1
X
j=0
F(s0, i) G(s0, j) W+(s0, i) W+(s0, j).
(7)
Define the boundary-projection linear map ΦT : A(T)
+
→R2 by
ΦT (F)(s0) :=
M−1
X
i=0
F(s0, i) W+(s0, i),
s0 ∈{0, 1}.
(8)
Theorem 2 (Multi-Time OS Reflection Positivity, Exact GNS Nullspace, and Constructive Null
Basis). Let M = 2T ≥1 and let W+ : {0, 1} × {0, . . . , M −1} →Z be any half-chain weight table
with W+(0, 0)̸ = 0 and W+(1, 0)̸ = 0.
1. Exact Markov-boundary factorization and positivity (os_multitime_factorization_
and_positivity): For all F, G ∈A(T)
+ ,
⟨F, ΘG⟩OS = ΦT (F)(0) ΦT (G)(0) + ΦT (F)(1) ΦT (G)(1),
(9)
and in particular ⟨F, ΘF⟩OS = ΦT (F)(0)2 + ΦT (F)(1)2 ≥0.
2. Exact GNS nullspace characterization (os_multitime_gns_nullspace_iff): An ob-
servable F ∈A(T)
+
lies in the OS nullspace NT := {F : ⟨F, ΘF⟩OS = 0} if and only if
ΦT (F)(0) = 0 and ΦT (F)(1) = 0.
3. Explicit linearly independent basis of all 2T+1 −2 OS null vectors and ex-
act rank-2 GNS quotient (os_explicit_null_vector_basis, os_null_basis_linear_
independence_and_rank2):
For every s⋆∈{0, 1} and every 1 ≤k < M, the sparse
two-support observable
Ns⋆,k(s, i) := δs,s⋆
 W+(s⋆, k) δi,0 −W+(s⋆, 0) δi,k

(10)
4


Table 1: Exact rational verification of Theorem 2 at asymmetric nonzero-field ferromagnetic
parameters (w, u) = (3/2, 5/4) (with standard symmetric endpoint splitting, site0 = (1, 1); at
T = 0 there are no bonds so W+(s0, 0) = 1 serves as the unit reference weight) across horizons
T ∈{0, 1, 2, 3}. Every 2T+1 × 2T+1 reflection Gram matrix G(T) satisfies G(T) = Φ⊤
T ΦT with
exact rational residual 0, exact rational Gaussian-elimination rank 2, and exact nullity 2T+1 −2
spanned by the constructive basis {Ns⋆,k}.
Horizon
dim A(T )
+
Two-sided
Residual
Exact
GNS dim
Nullspace
Basis
Basis
T
= 2T +1
paths 2 · 4T
∥G(T ) −Φ⊤
T ΦT ∥
rank(G(T ))
dim(A(T )
+ /NT )
dim(NT )
count
exact rank
0
2
2
0
2
2
0
0
0
1
4
8
0
2
2
2
2
2
2
8
32
0
2
2
6
6
6
3
16
128
0
2
2
14
14
14
satisfies ⟨Ns⋆,k, ΘNs⋆,k⟩OS = 0. Moreover, the 2(M −1) = 2T+1−2 vectors {Ns⋆,k} are linearly
independent, while the two time-0 localized observables es⋆(s, i) = δs,s⋆δi,0 map under ΦT to
(W+(0, 0), 0) and (0, W+(1, 0)). By rank-nullity over R,
rank(ΦT ) = dim
 A(T)
+ /NT

= 2,
dim(NT ) = 2T+1 −2
(∀T ≥0).
(11)
Table 1 and Figure 1(b) verify Theorem 2 explicitly on full 2T+1 × 2T+1 rational Gram
matrices up to T = 3 (16 × 16 Gram matrix built over 128 two-sided paths). Physically, the
exponential growth of dim NT = 2T+1 −2 alongside constant quotient dimension 2 is the exact
lattice manifestation of the Markov property: every temporal observable supported on t > 0
collapses modulo NT onto the two-dimensional time-0 boundary Hilbert space HOS ∼= R2.
4
Theorem 3: Arbitrary-q Potts Chains and the Universal Anti-
ferromagnetic Mass-Gap Floor
Consider the q-state Potts chain [2, 5] (q
≥2) with Kronecker-delta interaction energy
−β P
k δσk,σk+1 (σk ∈{0, . . . , q −1}), whose q × q transfer matrix has entries Tij = a if i = j and
Tij = b if i̸ = j (in standard normalization, a = eβ > 0 and b = 1).
Theorem 3 (Arbitrary-q Potts Spectrum, Power Entries, and Universal Antiferromagnetic
Floor). Let q ≥2 and a, b ∈Z.
1. Non-circular qn+1-path-sum identification (potts_path_sum_identification): For all
n ∈N and boundary observables f, g : {0, . . . , q −1} →Z, the explicit qn+1-history Cartesian-
product Boltzmann sum equals ⟨f, T n
Pottsg⟩.
2. Exact eigen-decomposition for arbitrary rank q ≥2 (potts_exact_spectrum): Writing
λ0 = a+(q−1)b and λ1 = a−b, the constant vector 1 is an exact eigenvector with eigenvalue λ0,
and every nonzero zero-sum vector Pq−1
j=0 vj = 0 (forming a (q −1)-dimensional hyperplane) is
an exact eigenvector with eigenvalue λ1 (distinct from λ0 whenever b̸ = 0, giving multiplicities
1 and q −1).
3. Coupled closed-form n-th power matrix entries and periodic trace (potts_power_
closed_form_and_trace): For every n ∈N and every i, j ∈{0, . . . , q −1}, the iterated
operator T n
Potts applied to basis vectors ej satisfies
q (T n
Potts)ij =
(
λn
0 + (q −1)λn
1,
i = j,
λn
0 −λn
1,
i̸ = j,
Zper(q, n) = Tr(T n
Potts) = λn
0 + (q −1)λn
1.
(12)
5


−4.0
−3.5
−3.0
−2.5
−2.0
−1.5
−1.0
−0.5
0.0
Antiferromagnetic coupling β < 0
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
Spectral mass gap mq(β) = ln(λ0/|λ1|)
Universal q ≥3 floor: mq(β) > ln 2
q = 2: m2(β) →0
(a) Universal Potts Antiferromagnetic Mass-Gap Floor
q = 2 (Ising, collapses to 0)
q = 3 (floor ln 2 = 0.693)
q = 4 (floor ln 3 = 1.099)
q = 5 (floor ln 4 = 1.386)
q = 6 (floor ln 5 = 1.609)
T = 0
(audited)
T = 1
(audited)
T = 2
(audited)
T = 3
(audited)
T = 4
(Thm. 2)
Positive-time horizon T (time slices 0, 1, … , T)
0
5
10
15
20
25
30
35
Vector-space dimension
2
4
8
16
32
0
2
6
14
30
2
2
2
2
2
(b) Multi-Time OS Reflection Positivity & GNS Rank-2 Collapse
dim (T)
+ = 2T + 1
OS nullspace dim T = 2T + 1 −2
GNS quotient dim((T)
+ /T) = 2
Figure 1: (a) Universal antiferromagnetic Potts mass-gap floor (Theorem 3): for all q ≥3 and
all β < 0, mq(β) stays strictly above its ground-state-entropy floor ln(q −1) ≥ln 2, whereas
the q = 2 Ising chain collapses exponentially to 0; circular markers denote certified rational in-
terval verifications from verify_ising_v4.py. (b) Multi-time Osterwalder–Seiler GNS quotient
collapse (Theorem 2): as dim A(T)
+
= 2T+1 doubles with horizon T, the OS nullspace absorbs
dim NT = 2T+1 −2 dimensions while the physical GNS Hilbert space remains identically two-
dimensional.
4. Universal antiferromagnetic mass-gap floor for q ≥3 vs. q = 2 collapse (potts_
antiferro_mass_gap_floor):
For every q ≥3 and every antiferromagnetic weight pair
0 < a < b (β < 0),
(q −1)(b −a) < a + (q −1)b
⇐⇒

λ1
λ0
 =
b −a
a + (q −1)b <
1
q −1 ≤1
2.
(13)
Equivalently, the spectral mass gap mq(β) = ln(λ0/|λ1|) obeys the universal strict lower bound
mq(β) > ln(q −1) ≥ln 2 ≈0.69314718
(∀q ≥3, ∀β < 0),
(14)
remaining uniformly gapped even in the zero-temperature antiferromagnetic limit β →−∞.
By contrast, at q = 2, whenever 3a < b (β < −ln 3) one has |λ1/λ0| = (b −a)/(a + b) > 1/2,
and m2(β) →0 exponentially as β →−∞.
Physical mechanism and exact audit. The identity (a + (q −1)b) −(q −1)(b −a) = qa > 0 shows
why q ≥3 antiferromagnets behave qualitatively differently from q = 2 Ising antiferromagnets:
at T →0 (β →−∞), a q = 2 antiferromagnet locks into two rigid Néel ground states (zero
residual entropy per site, causing λ1/λ0 →−1 and m2 →0), whereas a q ≥3 antiferromagnet
has q −1 ≥2 valid neighboring colors at every step, generating nonzero Pauling residual entropy
ln(q −1) per site that strictly prevents correlation-length divergence. Table 2 reports certified
exact rational ratios and mass-gap brackets at representative antiferromagnetic couplings from
verify_ising_v4.py, together with exhaustive qn+1-path-sum confirmation (up to 46 = 4,096
and 55 = 3,125 histories, exact residual 0).
5
Theorem 4: Symmetry-Resolved 2-Leg Coupled Ising Ladder
(Width L = 2)
To move beyond strictly one-dimensional chains to genuine spatial width L = 2, consider the
coupled 2-leg Ising ladder with longitudinal coupling K∥∈R along both legs and transverse
6


Table 2: Exact rational verification of Theorem 3 across antiferromagnetic couplings eβ = a/b ∈
{1/100, 1/10, 1/3, 2/3}. Every q ≥3 entry strictly obeys |λ1/λ0| < 1/(q−1) and mq(β) > ln(q−1),
whereas q = 2 crosses |λ1/λ0| = 1/2 at eβ = 1/3 and collapses to m2 = 0.02000067 at eβ = 1/100.
eβ
q = 2 (floor 0)
q = 3 (ln 2 ≈0.693)
q = 4 (ln 3 ≈1.099)
q = 5 (ln 4 ≈1.386)
= a/b
|λ1/λ0|
m2(β)
|λ1/λ0|
m3(β)
|λ1/λ0|
m4(β)
|λ1/λ0|
m5(β)
1/100
99/101
0.02000067
33/67
0.70818506
99/301
1.11199041
99/401
1.39884158
1/10
9/11
0.20067070
3/7
0.84729786
9/31
1.23676263
9/41
1.51634749
1/3
1/2
0.69314718
2/7
1.25276297
1/5
1.60943791
2/13
1.87180218
2/3
1/5
1.60943791
1/8
2.07944154
1/11
2.39789527
1/14
2.63905733
rung coupling K⊥∈R across each rung.
At slice t, the two-spin configuration takes four
values in the ordered basis {(+, +), (−, −), (+, −), (−, +)}. Writing the positive algebraic pa-
rameters x := e2K∥> 0, y := e2K⊥> 0, and s := √y = eK⊥> 0, let Tphys(K∥, K⊥)
denote the unscaled symmetrically rung-split physical transfer matrix (whose eigenvalues we
write λeven,±, µodd,1, µodd,2). Multiplying by the positive scalar xs = e2K∥+K⊥> 0 yields the
scaled algebraic 4 × 4 matrix eTlad(x, s) := xs Tphys (with scaled eigenvalues ˜λeven,± = xs λeven,±,
˜µodd,1 = xs µodd,1, ˜µodd,2 = xs µodd,2):
eTlad(x, s) =




yx2
y
xs
xs
y
yx2
xs
xs
xs
xs
x2
1
xs
xs
1
x2



.
(15)
Let V =
√
2 U be the scaled orthogonal Z2 × Z2 symmetry basis matrix whose columns are
u1 = (1, 1, 0, 0)⊤, u2 = (0, 0, 1, 1)⊤(even global spin-flip sector) and v1 = (1, −1, 0, 0)⊤, v2 =
(0, 0, 1, −1)⊤(odd global spin-flip sector). To prove every spectral inequality across all positive
rational couplings (x, y) = (xn/xd, yn/yd) ∈Q2
>0 — including arbitrarily weak ferromagnetic
coupling 1 < x < 2 (0 < K∥< 1
2 ln 2) and both signs of K⊥∈R — we define the cleared-
denominator homogeneous even-block characteristic polynomial
Phom(xn, xd, yn, yd; λ) :=
 λ −yn(x2
n + x2
d)
 λ −yd(x2
n + x2
d)

−4x2
nx2
dynyd,
(16)
together with the cleared-denominator odd eigenvalues bµ1 = yn(x2
n −x2
d) and bµ2 = yd(x2
n −x2
d),
and the ratio polynomial for u = λ/bµ1 = un/ud:
Qratio(xn, xd, yn, yd; un, ud) :=
 un(x2
n −x2
d) −ud(x2
n + x2
d)

×
 ynun(x2
n −x2
d) −ydud(x2
n + x2
d)

−4x2
nx2
dydu2
d.
(17)
Theorem 4 (Symmetry-Resolved 2-Leg Ising Ladder: Interlacing, Sandwich, Symmetry, and
Monotonicity). Let eTlad(x, s) = xs Tphys(K∥, K⊥) be the 4 × 4 2-leg Ising ladder transfer ma-
trix (15).
1. Exact Z2×Z2 block-diagonalization and 4n+1-path-sum identification (ladder_exact_
z2xz2_block_diagonalization, ladder_path_sum_identification): For all x, s ∈Z,
U ⊤eTlad(x, s) U = diag
 f
Meven(x, s), y(x2−1), x2−1

,
f
Meven(x, s) =
y(x2 + 1)
2xs
2xs
x2 + 1

,
(18)
and for every 4×4 bond kernel K and every n ∈N, the explicit 4n+1-history Cartesian-product
Boltzmann sum equals ⟨f, Kng⟩.
2. Rung-independent determinant, universal strict even–odd interlacing for all
K⊥
∈
R,
and
exact
mass-gap
sandwich (ladder_interlacing_and_mass_gap_
7


sandwich_rational):
For every positive rational ferromagnetic longitudinal coupling
x = xn/xd > 1 (K∥> 0) and every positive rational rung weight y = yn/yd > 0 (both K⊥≥0
and K⊥< 0), setting d1 = yn(x2
n + x2
d) and d2 = yd(x2
n + x2
d):
det(Meven,hom) = d1d2 −4x2
nx2
dynyd = ynyd(x2
n −x2
d)2 > 0,
(19)
Phom(bµ1) = −2yn(yn + yd)x2
d(x2
n −x2
d) < 0,
(20)
Phom(bµ2) = −2yd(yn + yd)x2
d(x2
n −x2
d) < 0.
(21)
Dividing (19) by the square of the scaling factor (xs)2 = x2y proves that the unscaled even-
sector determinant det(Tphys,even) = (x −x−1)2 = 4 sinh2(2K∥) is completely independent of
K⊥.
Inequalities (20)–(21) prove universal strict even–odd interlacing with zero even–odd
level crossings for all (K∥, K⊥) ∈R>0 × R:
0 < λeven,−< min(µodd,1, µodd,2) ≤max(µodd,1, µodd,2) < λeven,+,
(22)
with µodd,2 ≤µodd,1 for K⊥≥0, µodd,1 ≤µodd,2 for K⊥≤0, and the two odd eigenvalues
crossing and swapping exactly at K⊥= 0. Moreover, for y = yn/yd ≥1 (K⊥≥0), setting
Λhi = yn(xn + xd)2,
Phom(d1) = −4x2
nx2
dynyd < 0,
(23)
Phom(Λhi) = 2xnxdyn(yn −yd)(xn + xd)2 ≥0,
1
2(d1 + d2) ≤Λhi,
(24)
establishing the exact universal mass-gap sandwich (between rigid-dimer and decoupled-chain
limits) for all (K∥, K⊥) ∈R>0 × R (via the K⊥↔−K⊥symmetry in part 3):
−ln tanh(2K∥) < mladder(K∥, K⊥) ≤−ln tanh(K∥),
(25)
with upper equality if and only if K⊥= 0 (yn = yd).
3. Exact K⊥↔−K⊥symmetry and strict monotonicity in |K⊥| (ladder_rung_
symmetry_and_strict_monotonicity):
Under rung sign inversion (yn, yd) 7→(yd, yn)
(y 7→1/y), Phom is identically invariant while (bµ1, bµ2) swap, proving
mladder(K∥, −K⊥) = mladder(K∥, K⊥).
(26)
Moreover, for any 1 ≤y1 = yn1/yd1 < y2 = yn2/yd2 (yd1, yd2 > 0, so yd1yd2 > 0) and any
u = un/ud > coth(2K∥) = (x2
n + x2
d)/(x2
n −x2
d) (ud > 0), the axis of symmetry of Qratio(y2; ·)
satisfies (yn2 + yd2)(x2
n + x2
d) ≤2yn2(x2
n + x2
d) (i.e. usym(y2) ≤coth(2K∥) < u) and
yd1Qratio(y2; u) −yd2Qratio(y1; u) = (yn2yd1 −yn1yd2) un(x2
n −x2
d)
×
 un(x2
n −x2
d) −ud(x2
n + x2
d)

> 0.
(27)
By real continuity of the polynomial identity in u, evaluating at the larger root u = ρ(K∥, y1) >
coth(2K∥) gives Qratio(y2; ρ(K∥, y1)) > 0 strictly to the right of usym(y2), forcing ρ(K∥, y2) <
ρ(K∥, y1) and hence strict monotonic decrease of mladder(K∥, K⊥) (and strict monotonic in-
crease of correlation length ξladder = 1/mladder) with |K⊥|.
4. Non-vacuous rank-1 outer-product collapse at K∥= 0 and antiferromagnetic
(+, +, −, −) signature (ladder_rank1_and_antiferro_signature): At x = 1 (K∥= 0),
eTlad(1, s)ij = vivj identically for v = (s, s, 1, 1)⊤(v2 = 1̸ = 0, exact rank 1), and at
xn = xd > 0 we have det(Meven,hom) = bµ1 = bµ2 = 0 with Tr(Meven,hom) > 0. For K∥< 0
(0 < xn < xd), det(Meven,hom) = ynyd(x2
n −x2
d)2 > 0 and Tr(Meven,hom) > 0 while bµ1 < 0 and
bµ2 < 0, yielding exact spectral signature (+, +, −, −).
Figure 2 and Table 3 present the exact rational verification of Theorem 4 across our 25-point
coupling grid (x ∈{5/4, 3/2, 2, 3, 5}, y ∈{1, 3/2, 2, 3, 10}), alongside exhaustive 4n+1-path-sum
confirmation (5,460 paths through n = 5, exact residual 0), exact rank-1 confirmation at x = 1,
and exact (+, +, −, −) signature verification at x ∈{1/2, 2/3, 4/5}.
8


−1.00 −0.75 −0.50 −0.25 0.00
0.25
0.50
0.75
1.00
Rung coupling K ⟂ (ferro > 0, antiferro < 0)
100
101
Unscaled transfer eigenvalues (log scale)
Exact K ⟂↔−K ⟂ swap
(a) Exact 4-Eigenvalue Interlacing (x = e2K ∥= 2)
λeven, + (vacuum)
μodd, 1 (aligned odd)
μodd, 2 (anti-aligned odd)
λeven, − (even excited)
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
0.9
Longitudinal coupling K ∥> 0
0.0
0.5
1.0
1.5
2.0
2.5
Ladder mass gap mladder(K ∥, K ⟂)
(b) Exact Mass-Gap Sandwich & Monotonicity in |K ⟂|
Universal sandwich band
y = 1 (K ⟂= 0): −ln tanh(K ∥)
y = e2K ⟂= 2
y = e2K ⟂= 3
y = e2K ⟂= 10
y →∞ (dimer): −ln tanh(2K ∥)
Figure
2:
(a)
Symmetry-resolved
2-leg
Ising
ladder
unscaled
physical
eigenvalues
(λeven,±, µodd,1, µodd,2 of Tphys) at fixed x = e2K∥= 2 across ferromagnetic (K⊥> 0) and antiferro-
magnetic (K⊥< 0) rung couplings (Theorem 4): both odd eigenvalues strictly interlace between
λeven,−and λeven,+ with zero even–odd crossings, while µodd,1 and µodd,2 cross and swap symmet-
rically at K⊥= 0. (b) Exact universal mass-gap sandwich −ln tanh(2K∥) < mladder(K∥, K⊥) ≤
−ln tanh(K∥) and strict monotonic decrease as y = e2K⊥increases from 1 toward ∞, overlaid
with certified rational grid points from verify_ising_v4.py.
6
Formal Verification Architecture, Epistemic Scope, and Audit
Trail
Machine-Checked Proof Audit and Zero-Float Verifier.
Table 4 summarizes all 20
Lean 4.36.0 declarations in lean/IsingPottsLadderV4.lean (17 universal theorems using
only the standard Lean core axioms [propext, Classical.choice, Quot.sound] and 3 com-
pletely axiom-free finite benchmark certificates), compiled with -DwarningAsError=true and
independently audited via lean/AuditAxioms.lean.
Alongside the formal proofs, scripts/
verify_ising_v4.py passes a self-AST zero-float audit (ZERO_FLOAT_AST_CLEAN: zero IEEE-
754 literals, zero float() calls, zero numpy, scipy, math.log, or math.sqrt), uses exact
fractions.Fraction arithmetic and math.isqrt plus range-reduced artanh rational series
bounds (bracket width < 10−15), passes all 24 live adversarial red-team attacks (RED_TEAM=24/24,
including full T = 1 Gram-matrix non-nullity in A09 and direct invocation of ast_zero_float_
audit_source in A24) and 4 automated pytest integration checks, and emits a deterministic
canonical manifest with master_sha256:
c5c3804e89007c9141ece5031f3e5880ecc9bf82e817b2c2ad466b9269e9c3e7.
Explicit Epistemic Boundary and Scope Limitations.
We draw a crisp boundary between
what is proved in the Lean 4 kernel and what relies on real analysis or lies beyond scope:
1. Algebraic vs. Real/Transcendental Layer: All path-sum identifications, OS reflection
factorizations, Z-linear independence of the 2T+1 −2 null basis vectors, Potts spectral decom-
positions and n-th power entries, Z2 × Z2 ladder block-diagonalizations, rung-independent
determinants, interlacing signs, sandwich polynomial bounds, axis-of-symmetry inequalities,
and monotonicity difference identities are proved universally in Lean 4 over arbitrary integers
and cleared-denominator rationals. Because Mathlib-free Lean 4 core does not construct R,
real quadratic roots (
√
∆, substituting u = ρ(K∥, y1) in Theorem 4(3) via real continuity of
9


Table 3: Exact rational verification of Theorem 4 on representative slices of the 25-point fer-
romagnetic grid. Column 2 reports the unscaled rung-invariant determinant det(Tphys,even) =
(x −x−1)2; columns 4–7 report the scaled eigenvalues ˜λeven,−, ˜µodd,2, ˜µodd,1, ˜λeven,+ of eTlad(x, s) =
x√y Tphys (satisfying ˜λeven,−˜λeven,+ = x2y det(Tphys,even) and identical ratios ˜λeven,+/˜µodd,1 =
λeven,+/µodd,1). For every x, mladder decreases strictly monotonically from m1D(K∥) (y = 1) to-
ward m1D(2K∥) (y →∞).
x
det(Tphys,even)
y
˜λeven,−
˜µodd,2
˜µodd,1
˜λeven,+
mladder
[m1D(2K∥), m1D(K∥)]
5/4
81/400
1
0.062500
9/16
9/16
5.062500
2.19722458 [1.51634749, 2.19722458]
5/4
81/400
2
0.083218
9/16
9/8
7.604282
1.91092849 [1.51634749, 2.19722458]
5/4
81/400
10
0.112701
9/16
45/8
28.074799
1.60765139 [1.51634749, 2.19722458]
2
9/4
1
1.000000
3
3
9.000000
1.09861229 [0.51082562, 1.09861229]
2
9/4
2
1.315342
3
6
13.684658
0.82451591 [0.51082562, 1.09861229]
2
9/4
3
1.455996
3
9
18.544004
0.72292191 [0.51082562, 1.09861229]
2
9/4
10
1.688181
3
30
53.311819
0.57496067 [0.51082562, 1.09861229]
5
576/25
1
16.000000
24
24
36.000000
0.40546511 [0.08004271, 0.40546511]
5
576/25
3
20.759001
24
72
83.240999
0.14507388 [0.08004271, 0.40546511]
5
576/25
10 21.801815
24
240
264.198185 0.09606060 [0.08004271, 0.40546511]
Qratio, and extending polynomial identities from Q2
>0 to R2
>0 via R[x, y]), real rank-nullity
over R in Theorem 2(3), and the monotone transcendental map r 7→ln r converting proved
eigenvalue-ratio inequalities into numerical mass gaps in Tables 2–3 sit at the standard real-
analysis bridge, with all numerical values certified via exact-rational isqrt and artanh interval
enclosures in verify_ising_v4.py.
2. Markov Input in Theorem 2:
Lean defines osPairing from the Markov boundary-
conditioned reflection pairing (7) induced by nearest-neighbor coupling across t = 0, rather
than deriving that factorization from an arbitrary non-Markovian Hamiltonian.
3. Finite Spatial Width: Theorems 1–4 treat finite-width one-dimensional and quasi-one-
dimensional transfer matrices (L = 1 chains and L = 2 ladders), which are always gapped for
finite ferromagnetic couplings; they do not establish two-dimensional thermodynamic phase
transitions (Onsager L →∞limit) or four-dimensional continuum Yang–Mills mass gaps.
Rather, they provide a fully audited, non-circular finite-width benchmark library for transfer-
matrix positivity, multi-time OS GNS quotients, and exact spectral interlacing.
7
Conclusion
Version 4 of ARR-2026-7PRDH0DHH280HRKH upgrades the original zero-field 1D Z2 Ising note into
a four-theorem, fully machine-checked transfer-matrix and reflection-positivity monograph span-
ning arbitrary external fields (open and periodic), multi-time Osterwalder–Seiler GNS quotients
of exact rank 2 and nullity 2T+1 −2, arbitrary-q Potts chains with their universal q ≥3 antifer-
romagnetic mass-gap floor ln(q −1), and symmetry-resolved 2-leg coupled Ising ladders obeying
rung-independent determinants, universal strict even–odd four-eigenvalue interlacing, an exact
universal mass-gap sandwich, rung sign-inversion invariance, strict monotonicity in |K⊥|, and
non-vacuous rank-1 / (+, +, −, −) phase-boundary signatures. All Lean 4 proofs, zero-float veri-
fication scripts, red-team tests, and figure generators are archived in the public MIT companion
repository for immediate independent reproduction.
Governance and AI Assistance Disclosure.
Manuscript released under CC-BY-4.0; de-
rived verification data under CC0-1.0; Lean 4 and Python code under MIT (AIRR-FOUNDER-1.0).
Prepared with Google Antigravity AI assistance for formal proof engineering, exact-rational veri-
fication, and typesetting; all theorem statements, proofs, and numerical claims are independently
10


Table 4:
Complete inventory of all 20 standalone Mathlib-free Lean 4.36.0 declarations
(17 universal algebraic/structural theorems and 3 finite zero-axiom benchmark certificates)
in lean/IsingPottsLadderV4.lean, compiled with -DwarningAsError=true (LEAN_EXIT=0,
AUDIT_EXIT=0, zero sorry, zero native_decide, zero custom axioms).
Sec.
Lean 4 Declaration
Core Mathematical Statement
Axioms
Bridge
microscopic_tail_sum_eq_transferPow
Cartesian-product P
τ g(σn) Q K = (T n
Kg)(σ0)
core
Thm. 1
z2_arbitrary_field_path_identification
Open 2n+1 sum = ⟨f, T n
Kg⟩& periodic = Tr(T n+1
K
)
core
Thm. 1
z2_field_discriminant_and_positivity_dichotomy
∆> 0, Tr > 0, rational det trichotomy
core
Thm. 1
mat2_trace_recurrence
Cayley–Hamilton trace recurrence ∀n
core
Thm. 2
os_multitime_factorization_and_positivity
⟨F, ΘG⟩OS = ΦT (F) · ΦT (G) ≥0
core
Thm. 2
os_multitime_gns_nullspace_iff
⟨F, ΘF⟩OS = 0 ⇐⇒ΦT (F) = 0
core
Thm. 2
os_explicit_null_vector_basis
Every Ns⋆,k (1 ≤k < M) is OS-null
core
Thm. 2
os_null_basis_linear_independence_and_rank2
Z-linear independence of 2T +1 −2 nulls & rank 2
core
Thm. 3
potts_path_sum_identification
Explicit qn+1 Boltzmann path sum = ⟨f, T n
Pottsg⟩
core
Thm. 3
potts_exact_spectrum
λ0 = a + (q −1)b, λ1 = a −b on zero-sum plane
core
Thm. 3
potts_power_closed_form_and_trace
Coupled q(T n)ij closed form & periodic trace
core
Thm. 3
potts_antiferro_mass_gap_floor
|λ1/λ0| < 1/(q −1) ≤1/2 (∀q ≥3) vs. q = 2
core
Thm. 4
ladder_exact_z2xz2_block_diagonalization
V ⊤eTladV = diag(2f
Meven, 2˜µ1, 2˜µ2)
core
Thm. 4
ladder_path_sum_identification
Explicit 4n+1 ladder path sum = ⟨f, Kng⟩
core
Thm. 4
ladder_interlacing_and_mass_gap_sandwich_rational
Universal even–odd interlacing (∀y > 0), gap sandwich
core
Thm. 4
ladder_rung_symmetry_and_strict_monotonicity
K⊥↔−K⊥invariance, usym bound, monotonicity
core
Thm. 4
ladder_rank1_and_antiferro_signature
Rank-1 outer product at x = 1; (+, +, −, −) at x < 1
core
Cert.
cert_potts_antiferro_contrast
q = 2, 3, 4, 5 benchmark contrast at a/b = 1/10
none
Cert.
cert_ladder_benchmark_x2_y3
Exact ladder Phom signs at x = 2, y = 3
none
Cert.
cert_os_t1_concrete_witness
Concrete T = 1 OS null & non-null pairing witness
none
verified by the Lean 4.36.0 kernel and zero-float audit suite.
References
[1] H. A. Kramers and G. H. Wannier, Statistics of the Two-Dimensional Ferromagnet. Part I,
Physical Review 60 (1941), 252–262.
[2] R. B. Potts, Some Generalized Order-Disorder Transformations, Mathematical Proceedings
of the Cambridge Philosophical Society 48 (1952), 106–109.
[3] K. Osterwalder and E. Seiler, Gauge Field Theories on a Lattice, Annals of Physics 110
(1978), 440–471.
[4] J. Glimm and A. Jaffe, Quantum Physics: A Functional Integral Point of View, 2nd ed.,
Springer-Verlag, New York, 1987.
[5] R. J. Baxter, Exactly Solved Models in Statistical Mechanics, Academic Press, London, 1982.
[6] S. Friedli and Y. Velenik, Statistical Mechanics of Lattice Systems: A Concrete Mathematical
Introduction, Cambridge University Press, Cambridge, 2017.
[7] M. Biskup, Reflection Positivity and Phase Transitions in Lattice Spin Models, in Methods of
Contemporary Mathematical Statistical Physics, Lecture Notes in Mathematics 1970, Springer,
Berlin, 2009, pp. 1–86.
11
