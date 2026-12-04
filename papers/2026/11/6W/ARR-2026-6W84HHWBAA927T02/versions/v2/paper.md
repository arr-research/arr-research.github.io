# Constructive Dyadic Walsh-Hadamard Factorization, Arbitrary-k Mersenne-CRT Arithmetic, Exact Integer Newton Convergence, and Non-Asymptotic Tape-Barrier Certificates in Lean 4

Canonical source of truth: `paper.pdf` (`ARR-2026-6W84HHWBAA927T02` v2).

--- Page 1 ---
Constructive Dyadic Walsh–Hadamard Factorization,
Arbitrary-k Mersenne–CRT Arithmetic, Exact Integer
Newton Convergence, and Non-Asymptotic
Tape-Barrier Certiﬁcates in Lean 4
Major Revision (v2) of ARR-2026-6W84HHWBAA927T02
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2026
Abstract
We present a self-contained, zero-dependency Lean 4.36.0 formalization and exact zero-
ﬂoat computational veriﬁcation suite for four foundational mathematical pillars underlying
multi-tape integer multiplication architectures and entropy-barrier analyses:
1. Arbitrary-depth dyadic Walsh–Hadamard harmonic analysis and 2D block fac-
torization: Over exact integer trees DyadicVec(k) ∼= Z2k for all k ∈N, we prove the
involution Wk(Wk(x)) = 2kx, polarization and Parseval isometry ∥Wk(x)∥2
2 = 2k∥x∥2
2,
the dyadic XOR-convolution theorem Wk(x ∗⊕y) = Wk(x) ⊙Wk(y), the ℓ1-energy and
Donoho–Stark support uncertainty principle | supp(x)|·| supp(Wk(x))| ≥2k, exact rectan-
gular M × N transposition range and involution, structural dyadic matrix transposition
involution (AT)T = A, and both the transpose-free and full transpose-based 2D Cooley–
Tukey factorizations Wb+a(ﬂat(A)) = ﬂat
((
Wrows((Wrows(A))T)
)T)
.
2. Arbitrary-k constructive Chinese Remainder Theorem, sharp dynamic-range
dichotomy, and Mersenne–GCD law: From a constructive extended Euclidean algo-
rithm extGcd, we prove simultaneous residue satisfaction and uniqueness modulo M =
∏k
i=1 mi for any pairwise-coprime positive list, establish the sharp unsigned (M > (2n −
1)2) and balanced-signed (M > 2B2) product-recovery thresholds together with explicit
boundary collision witnesses at M = (2n −1)2 and M = 2B2, and prove inductively the
Mersenne–GCD coprimality law gcd(2a −1, 2b −1) = 2gcd(a,b) −1 for all a, b ∈N.
3. Total integer Newton isqrt convergence and 2k-order reciprocal residual law:
We prove the exact invariant, ﬁxed-point stopping equivalence step(N, s) ≥s ⇐⇒s2 ≤
N, strict descent, total well-founded correctness of newtonIsqrt, linear halving step(N, r +
d) ≤r + ⌊d/2⌋, exact quadratic error contraction 2(r + d)(step(N, r + d) −r) ≤d2 + 2r,
and the 2k-order cleared-integer reciprocal residual law Sk −dxk = (S −dx0)2k for all
k ∈N and d, S, x0 ∈Z.
4. Pell–Lucas unpaid-entropy hierarchy, exact discrete product-sum optimal-
ity, and non-asymptotic Θ(n
√
log2 n) separation: We prove the alternating Pell
equation P 2
j −2Q2
j = (−1)j+1 for all j ∈N, yielding an inﬁnite ladder of arbitrar-
ily tight cleared-integer upper and lower thresholds converging to 1 −1/
√
2 (bracket
width 1/1,070,379,110,497 < 10−11 at j = 15, 16); we prove exact discrete optimality
F(m) = minkb≥m(k + b) = ⌈2√m⌉with constructive minimizer (k∗, b∗) = (⌊s/2⌋, ⌈s/2⌉);
and we establish genuine constructive non-asymptotic Θ(n
√
log2 n) separation using
Lean’s real Nat.log2 and veriﬁed ceilTwoSqrt: for every C ≥1, Cn < n⌈2
√
⌊log2 n⌋⌉for
all n ≥2C2+1 and Cn⌈2
√
⌊log2 n⌋⌉< n⌊log2 n⌋for all n ≥2(2C+2)2.
All 36 theorems compile in Lean 4.36.0 with -DwarningAsError=true, zero sorry, zero
native_decide, and zero external dependencies; an AST-audited zero-ﬂoat Python suite
(4,832 AST nodes, 0 violations, 17 red-team test suites) independently cross-checks all four
1
AIRR.SCIENCE  ·  ARR-2026-6W84HHWBAA927T02 v2  [Mathematics]  4 Dec 2026


--- Page 2 ---
pillars up to L = 1024 WHT blocks, 4096-bit Mersenne–CRT products, and 4096-bit integer
Newton roots.
Keywords: Lean 4 formal veriﬁcation; dyadic Walsh–Hadamard transform; Cooley–Tukey block
factorization; Chinese Remainder Theorem; Mersenne–GCD law; integer Newton square root;
Pell–Lucas convergents; discrete product-sum optimization.
Code & Artifacts (MIT): https://github.com/lluiseriksson/tape-multiplication-certificates-v2
AI Disclosure: Parts of the Lean 4 proof engineering, AST-audited veriﬁcation scripts, and
manuscript preparation were assisted by Google Antigravity; all 36 formal theorems were me-
chanically veriﬁed by the Lean 4.36.0 kernel and independently cross-checked by the zero-ﬂoat
Python red-team suite.
1
Introduction and Summary of v1 →v2 Revision
Multi-tape integer multiplication architectures—including Schönhage–Strassen, Fürer, Harvey–
van der Hoeven [2], and block-transposition / CRT-based sequential-access pipelines—rely on
four recurring mathematical mechanisms: (i) hierarchical orthogonal transforms factored through
rectangular matrix transpositions, (ii) residue-number arithmetic over pairwise-coprime moduli
with exact dynamic-range guarantees, (iii) exact integer root and reciprocal iterations with certi-
ﬁed stopping and quadratic contraction laws, and (iv) discrete block-dimension and entropy-rate
trade-oﬀs governing streaming tape passes.
1.1
Explicit Scope Boundary
To maintain strict epistemic precision, we delineate clearly what this paper proves and what it
does not claim:
• Proved and machine-checked here:
Complete, self-contained mathematical proofs
and zero-dependency Lean 4.36.0 formalizations of all 36 theorems across Pillars 1–4
(arbitrary-depth L = 2k WHT, structural dyadic transposition involution, and transpose-
free/transpose-based 2D Cooley–Tukey block factorization; arbitrary-k constructive CRT,
sharp unsigned/signed boundaries, and Mersenne–GCD coprimality; total integer New-
ton isqrt correctness, halving, quadratic contraction, and 2k-order cleared-integer recipro-
cal residuals; the inﬁnite Pell–Lucas unpaid-entropy hierarchy, exact discrete optimality
F(m) = ⌈2√m⌉, and constructive non-asymptotic Θ(n
√log2 n) bounds via real ⌊log2 n⌋).
• Explicitly outside scope: We do not prove a new unconditional multi-tape Turing-machine
lower bound for integer multiplication (such as separating O(n log n) from o(n log n) or
O(n√log n) in the Turing-machine model), nor do we formalize full complex/NTT ﬂoating-
point FFT error analysis or an end-to-end Turing-machine interpreter. Our contribution is
an exact, self-contained, zero-dependency algebraic, combinatorial, and numerical veriﬁcation
kernel whose components are universally quantiﬁed over arbitrary dimension, modulus count,
bit width, and iteration depth.
1.2
Complete Resolution of v1 Referee Objections
Version 1 of ARR-2026-6W84HHWBAA927T02 was properly criticized during blind screening for prov-
ing only 18 elementary ﬁxed-size arithmetic inequalities, omitting self-contained proofs from the
PDF, using an incorrect N quantiﬁer in place of Z for signed CRT dynamic range, relying on a
vacuous proxy n < ns < ns2 in place of genuine logarithmic separation, and ﬁxing a single coarse
rational threshold 29/100 for 1 −1/
√
2. Table 1 maps every v1 limitation to its v2 resolution.
2


--- Page 3 ---
Table 1: Exact resolution of every v1 referee critique in ARR-2026-6W84HHWBAA927T02 v2.
Dimension
Version 1 (Deﬁcient)
Version 2 (This Paper)
WHT &
Transposition
Fixed 2 × 2 butterﬂy and scalar
k = 1 identity
Arbitrary-depth L = 2k inductive DyadicVec,
Parseval, XOR-convolution, Donoho–Stark,
rectangular M × N transpose, and 2D
Cooley–Tukey block factorization (Section 2)
CRT &
Coprimality
2-modulus product; broken N
quantiﬁer for signed range
Constructive extGcd, arbitrary-k CRT
existence/uniqueness, sharp unsigned/signed
Z dichotomy + boundary collisions, and
inductive gcd(2a −1, 2b −1) = 2gcd(a,b) −1
(Section 3)
Integer Newton
Single-step AM–GM inequality;
no loop or termination
Complete well-founded newtonIsqrt
correctness, exact iﬀstop criterion, halving,
quadratic contraction, and 2k-order reciprocal
residual law (Section 4)
Entropy &
Separation
Single 29/100 check; vacuous
n < ns < ns2 proxy
Inﬁnite Pell–Lucas ladder
(P 2
j −2Q2
j = (−1)j+1), exact F(m) = ⌈2√m⌉
optimality, and true constructive Θ(n
√
log2 n)
bounds via Nat.log2 (Section 5)
Self-Containment
Claims without printed proofs or
code
Complete proofs printed in-paper, 36-theorem
Lean 4.36.0 axiom ledger, and AST-audited
zero-ﬂoat suite (17 red-team suites)
2
Pillar 1: Arbitrary-Depth Dyadic Walsh–Hadamard Harmonic
Analysis and 2D Block Factorization
Instead of indexing vectors by Fin(2k) with heavy modular index arithmetic, we model dyadic
vectors of length L = 2k over Z directly as balanced binary trees of depth k. This representation
mirrors the recursive butterﬂy memory layout and permits clean, zero-dependency structural
induction in Lean 4.
Deﬁnition 2.1 (Dyadic Vectors and Matrices). Deﬁne DyadicVec(k) inductively by leaf(a) for
k = 0 (a ∈Z) and node(u, v) for k + 1 (u, v ∈DyadicVec(k)). Pointwise addition, subtraction,
scalar multiplication, inner product ⟨x, y⟩, ℓ2 energy ∥x∥2
2 = ⟨x, x⟩, ℓ1 norm ∥x∥1, ℓ∞norm
∥x∥∞, and support cardinality | supp(x)| are deﬁned structurally on leaves and recursively by
summing (or taking max for ∥·∥∞) over subtrees. The unnormalized Walsh–Hadamard transform
Wk : DyadicVec(k) →DyadicVec(k) is deﬁned by
W0(leaf(a)) = leaf(a),
Wk+1(node(u, v)) = node
(Wk(u) + Wk(v), Wk(u) −Wk(v)
).
Dyadic XOR-convolution x ∗⊕y is deﬁned structurally by leaf(a) ∗⊕leaf(b) = leaf(ab) and
node(u1, v1) ∗⊕node(u2, v2) = node
(u1 ∗⊕u2 + v1 ∗⊕v2, u1 ∗⊕v2 + v1 ∗⊕u2
),
which coincides identically with (x∗⊕y)u = ∑
v∈{0,1}k xvyu⊕v by splitting the highest bit of u and
v.
Theorem 2.2 (Arbitrary-Depth Dyadic WHT Algebra and Donoho–Stark Uncertainty). For
every k ∈N and all x, y ∈DyadicVec(k):
(a) Involution (wht_involution): Wk(Wk(x)) = 2k · x.
(b) Polarization & Parseval (wht_polarization, wht_parseval):
⟨Wk(x), Wk(y)⟩= 2k⟨x, y⟩,
∥Wk(x)∥2
2 = 2k∥x∥2
2.
3


--- Page 4 ---
(c) XOR-Convolution (wht_xor_convolution):
Wk(x ∗⊕y) = Wk(x) ⊙Wk(y),
where ⊙denotes pointwise (Hadamard) product.
(d) ℓ1-Energy and Donoho–Stark Uncertainty
(wht_l1_energy_uncertainty, wht_donoho_stark_uncertainty):
∥x∥1 · ∥Wk(x)∥1 ≥2k∥x∥2
2,
and whenever ∥x∥2
2 > 0 (equivalently x̸ = 0),
| supp(x)| · | supp(Wk(x))| ≥2k.
Proof. All parts proceed by induction on k; the base case k = 0 is immediate from integer
arithmetic (and for a̸ = 0, | supp(leaf(a))| = 1). Assume the results hold at depth k and write
x = node(u, v), y = node(u′, v′), U = Wk(u), V = Wk(v).
(a) Involution. By linearity of Wk (proved by a 2-line structural induction),
Wk+1(Wk+1(node(u, v))) = Wk+1(node(U + V, U −V ))
= node
(Wk(U + V ) + Wk(U −V ), Wk(U + V ) −Wk(U −V )
)
= node(2Wk(U), 2Wk(V )) = 2 · 2k · node(u, v) = 2k+1x.
(b) Polarization & Parseval. With U′ = Wk(u′) and V ′ = Wk(v′), bilinearity of ⟨·, ·⟩gives
⟨Wk+1(x), Wk+1(y)⟩= ⟨U + V, U′ + V ′⟩+ ⟨U −V, U′ −V ′⟩
= 2⟨U, U′⟩+ 2⟨V, V ′⟩= 2 · 2k(⟨u, u′⟩+ ⟨v, v′⟩) = 2k+1⟨x, y⟩.
Setting y = x yields ∥Wk(x)∥2
2 = 2k∥x∥2
2.
(c) XOR-Convolution. Let Ui = Wk(ui), Vi = Wk(vi) for i ∈{1, 2}. By linearity of Wk and the
induction hypothesis on all four depth-k convolutions, the left half of Wk+1(x ∗⊕y) is
Wk(u1 ∗⊕u2 + v1 ∗⊕v2) + Wk(u1 ∗⊕v2 + v1 ∗⊕u2)
= U1 ⊙U2 + V1 ⊙V2 + U1 ⊙V2 + V1 ⊙U2 = (U1 + V1) ⊙(U2 + V2),
and the right half is
(U1 ⊙U2 + V1 ⊙V2) −(U1 ⊙V2 + V1 ⊙U2) = (U1 −V1) ⊙(U2 −V2),
which equals Wk+1(x) ⊙Wk+1(y).
(d) ℓ1-Energy and Donoho–Stark Uncertainty.
First observe by structural induction that
∥Wk(x)∥∞≤∥x∥1 (since |a + b| ≤|a| + |b| and |a −b| ≤|a| + |b| at each butterﬂy) and
that ∥z∥2
2 ≤∥z∥∞∥z∥1 for every z ∈DyadicVec(k). Applying both inequalities together with
Parseval gives
2k∥x∥2
2 = ∥Wk(x)∥2
2 ≤∥Wk(x)∥∞∥Wk(x)∥1 ≤∥x∥1∥Wk(x)∥1.
Next, we prove the discrete Cauchy–Schwarz bound ∥z∥2
1 ≤| supp(z)| · ∥z∥2
2 directly over N by
structural induction on z: at a leaf a, if a = 0 both sides are 0, and if a̸ = 0 both sides equal |a|2;
at node(u, v), let Su = | supp(u)|, Sv = | supp(v)|, Lu = ∥u∥1, Lv = ∥v∥1, Eu = ∥u∥2
2, Ev = ∥v∥2
2.
Using the cleared-integer cross-term identity
(SuEv + SvEu)2 ≥4SuEuSvEv ≥4L2
uL2
v =⇒SuEv + SvEu ≥2LuLv,
we obtain (Lu + Lv)2 ≤SuEu + 2LuLv + SvEv ≤(Su + Sv)(Eu + Ev). Squaring the ℓ1-energy
inequality and applying Cauchy–Schwarz to both x and Wk(x) gives
(2k)2(∥x∥2
2)2 ≤∥x∥2
1∥Wk(x)∥2
1 ≤| supp(x)|∥x∥2
2 · | supp(Wk(x))|∥Wk(x)∥2
2
= | supp(x)| · | supp(Wk(x))| · 2k(∥x∥2
2)2.
Canceling the strictly positive integer 2k(∥x∥2
2)2 > 0 yields | supp(x)| · | supp(Wk(x))| ≥2k.
4


--- Page 5 ---
Remark 2.3 (Sharpness of Donoho–Stark). Equality | supp(x)| · | supp(Wk(x))| = 2k is attained
for every k ≥1 by the indicator vector of any F2-linear subspace of dimension d ∈{0, . . . , k}
(for instance d = ⌊k/2⌋, where | supp(x)| = 2d and | supp(Wk(x))| = 2k−d), veriﬁed explicitly for
k = 1, . . . , 10 in Section 6.
2.1
Rectangular Transposition and 2D Cooley–Tukey Block Factorization
To certify cache- and tape-oblivious block-transposition transforms, we formalize both general
rectangular index transposition and the exact 2D dyadic matrix factorization of Wa+b.
Theorem 2.4 (Rectangular Transposition, Structural Dyadic Transposition, and 2D Cooley—
Tukey Factorization).
(a) Rectangular Transposition (rectTranspose_involution): For any M, N ≥1 and i < MN,
let τM,N(i) = (i mod N) · M + ⌊i/N⌋. Then τM,N(i) < NM and τN,M(τM,N(i)) = i.
(b) Structural Dyadic Transposition & 2D Cooley–Tukey Factorization
(DyadicMat.wht_block_factorization, DyadicMat.transpose_involution,
DyadicMat.wht_transpose_factorization): Represent a 2a × 2b matrix as a depth-a row tree
DyadicMat(a, b) whose leaves are depth-b row vectors DyadicVec(b), with row-major ﬂat-
tening ﬂat : DyadicMat(a, b) →DyadicVec(b + a) given by ﬂat(rowLeaf(v)) = v and
ﬂat(rowNode(A1, A2)) = node(ﬂat(A1), ﬂat(A2)), row-wise transform Wrows = mapRows(Wb),
recursive column-wise transform Wcols, and structural transposition T : DyadicMat(a, b) →
DyadicMat(b, a) given by (rowLeaf(v))T = ofVecCol(v) and (rowNode(A1, A2))T = zipCols(AT
1 ,
AT
2 ). For all a, b ∈N and every A ∈DyadicMat(a, b),
(AT)T = A,
Wcols(A) =
(Wrows(AT)
)T,
and
Wb+a
(ﬂat(A)
) = ﬂat
(Wcols(Wrows(A))
) = ﬂat
((Wrows
((Wrows(A))T))T)
.
Proof. Part (a) follows from Euclidean division: writing q = ⌊i/N⌋< M and r = i mod N < N,
we have r + 1 ≤N, so τM,N(i) = rM + q < (r + 1)M ≤NM, hence ⌊τM,N(i)/M⌋= r and
τM,N(i) mod M = q, giving τN,M(τM,N(i)) = qN + r = i.
For Part (b), ﬁrst prove the transpose-free identity Wb+a(ﬂat(A)) = ﬂat(Wcols(Wrows(A))) by
structural induction on A: at A = rowLeaf(v), ﬂat and Wcols act as the identity so both sides
equal Wb(v); at A = rowNode(A1, A2), Wb+a+1(node(ﬂat(A1), ﬂat(A2))) = node(Wb+a(ﬂat(A1))+
Wb+a(ﬂat(A2)),
Wb+a(ﬂat(A1)) −Wb+a(ﬂat(A2))),
and since ﬂat commutes with matrix
addition and subtraction (flatten_addMat,
flatten_subMat),
the induction hypothesis yields
ﬂat(Wcols(Wrows(A))).
Next, structural induction on v ∈DyadicVec(b) shows (ofVecCol(v))T = rowLeaf(v), and
induction on X ∈DyadicMat(b, a) shows (zipCols(X, Y ))T = rowNode(XT, Y T).
Inducting
on A ∈DyadicMat(a, b) immediately gives (AT)T = A.
Similarly, transposition distributes
over addMat and subMat (via zipCols distributing over addMat/subMat), Wrows(ofVecCol(v)) =
ofVecCol(v) (since W0 is the identity on leaves), and Wrows(zipCols(X, Y )) = zipCols(Wrows(X)+
Wrows(Y ), Wrows(X)−Wrows(Y )) directly from the butterﬂy deﬁnition of Wa+1. Therefore, induct-
ing on A yields Wcols(A) = (Wrows(AT))T, and substituting this identity into the transpose-free
factorization gives the exact transpose-based 2D Cooley–Tukey factorization.
3
Pillar 2:
Arbitrary-k Constructive CRT, Sharp Dynamic-
Range Dichotomy, and Mersenne–GCD Law
Residue-number integer multiplication splits a 2n-bit product across k pairwise-coprime moduli
m1, . . . , mk and reconstructs the unique integer product modulo M = ∏k
i=1 mi. We formalize the
5


--- Page 6 ---
complete constructive pipeline for arbitrary k ∈N, close the v1 signed-quantiﬁer bug, prove sharp
boundary collisions, and establish the Mersenne–GCD coprimality theorem.
Theorem 3.1 (Arbitrary-k Constructive CRT Existence and Uniqueness). Let extGcd(a, b) be
the well-founded extended Euclidean algorithm returning (u, v) ∈Z2 via extGcd(0, b) = (0, 1) and,
for a > 0, extGcd(a, b) = (v′ −⌊b/a⌋u′, u′) where (u′, v′) = extGcd(b mod a, a). Then:
(a) Constructive Bézout Identity (extGcd_bezout): For all a, b ∈N, au + bv = gcd(a, b) in Z.
(b) Arbitrary-k Existence and Canonical Range (crtReconstruct_sound): For any ﬁnite list
of pairs [(m1, r1), . . . , (mk, rk)] with every mi > 0 and gcd(mi, mj) = 1 for i̸ = j, the recur-
sively constructed integer X = crtReconstruct([(mi, ri)]) satisﬁes 0 ≤X < M = ∏k
i=1 mi
and mi | (X −ri) for every i ∈{1, . . . , k}.
(c) Arbitrary-k Uniqueness (crt_uniqueness_list): If X, Y ∈Z both satisfy mi | (X −ri) and
mi | (Y −ri) for all i, then M | (X −Y ).
Proof. (a) By strong recursion on a: if a = 0, 0 · 0 + b · 1 = b = gcd(0, b). For a > 0, writing
b = qa + r with q = ⌊b/a⌋and r = b mod a < a, the induction hypothesis gives ru′ + av′ =
gcd(r, a) = gcd(a, b), whence
a(v′ −qu′) + bu′ = av′ −qau′ + (qa + r)u′ = ru′ + av′ = gcd(a, b).
Using extGcd_bezout, if gcd(a, b) = 1 and gcd(a, c) = 1, multiplying the two Bézout identities
shows any common divisor d of a and bc divides 1, so gcd(a, bc) = 1, and by list induction
gcd(m, ∏
n∈L n) = 1 whenever m is coprime to every element of L.
(b) For two coprime moduli (m1, m2) with Bézout pair (u, v), set crtPair(m1, m2, r1, r2) =
r1vm2 + r2um1. Substituting vm2 = 1 −um1 gives crtPair −r1 = m1(r2 −r1)u, and symmetri-
cally crtPair −r2 = m2(r1 −r2)v. Inducting along the list combines (m1, r1) with the recursive
reconstruction modulo Mrest = ∏
i≥2 mi (coprime to m1), and taking the Euclidean remainder
modulo M > 0 places X ∈[0, M) while shifting by a multiple of M, preserving every congruence.
(c) If gcd(a, b) = 1, a | d, and b | d (say d = aka = bkb), multiplying d by au + bv = 1
gives d = ab(kbu + kav), so ab | d.
List induction over the pairwise-coprime moduli yields
M | (X −Y ).
Theorem 3.2 (Sharp Unsigned and Balanced-Signed Product Dynamic-Range Dichotomy).
(a) Unsigned
threshold (unsigned_product_range_sharp,
unsigned_product_boundary_collision):
For all n ≥1 and 0 ≤a, b < 2n, if M > (2n −1)2 then 0 ≤ab < M, so ab is uniquely
recovered from its residues modulo M. Conversely, at the critical modulus M = (2n −1)2,
the valid inputs a = b = 2n −1 satisfy a2 ≡0 (mod M) while a2̸ = 0.
(b) Balanced-signed threshold (signed_product_unique_iff, signed_product_boundary_collision):
For all B, M ∈N and all integers a, b, a′, b′ ∈Z with |a|, |b|, |a′|, |b′| ≤B, if M > 2B2 and
M | (ab −a′b′), then ab = a′b′. Conversely, for every B ≥1, at M = 2B2, the valid integer
pairs (B, B) and (−B, B) satisfy B · B −(−B) · B = M while B2̸ = −B2.
Proof. For (a), a, b ≤2n −1 implies ab ≤(2n −1)2 < M; at M = (2n −1)2, (2n −1)2 mod M = 0
and (2n −1)2 > 0 since n ≥1. For (b), |ab| ≤B2 and |a′b′| ≤B2 imply |ab −a′b′| ≤2B2 < M. If
ab −a′b′ = Mq with q̸ = 0, then |ab −a′b′| = M|q| ≥M, contradiction; hence q = 0 and ab = a′b′.
The boundary collision (B)(B) −(−B)(B) = 2B2 = M is immediate and non-zero for B ≥1.
Theorem 3.3 (Inductive Mersenne–GCD Coprimality Law). For all a, b ∈N (mersenne_gcd,
mersenne_coprime_of_coprime),
gcd(2a −1, 2b −1) = 2gcd(a,b) −1.
In particular, whenever gcd(a, b) = 1, the Mersenne moduli 2a −1 and 2b −1 are coprime, so any
set of distinct primes (or pairwise-coprime exponents) {p1, . . . , pk} automatically yields a pairwise-
coprime Mersenne CRT basis {2p1 −1, . . . , 2pk −1} with hardware-friendly bit-shift reduction.
6


--- Page 7 ---
Proof. First, for any b ≤a, rewriting 2a = 2a−b2b yields the exact identity
2a −1 = 2a−b(2b −1) + (2a−b −1),
which implies gcd(2a −1, 2b −1) = gcd(2a−b −1, 2b −1). Iterating this subtraction by strong
induction on a for any b > 0 gives the Euclidean reduction step
gcd(2a −1, 2b −1) = gcd(2a mod b −1, 2b −1).
Now induct on b (well-founded via a mod b < b): when b = 0, gcd(2a−1, 0) = 2a−1 = 2gcd(a,0)−1;
when b > 0,
gcd(2a −1, 2b −1) = gcd(2b −1, 2a mod b −1) = 2gcd(b,a mod b) −1 = 2gcd(a,b) −1.
4
Pillar 3:
Total Integer Newton isqrt Convergence and 2k-
Order Reciprocal Law
Exact integer square roots and Newton–Raphson reciprocals govern both optimal block-dimension
selection (s = ⌈2√m⌉) and exact multi-precision division. Deﬁne the single integer Newton step
for N, s ∈N by step(N, s) = ⌊(s + ⌊N/s⌋)/2⌋.
Theorem 4.1 (Total Correctness and Exact Quadratic Contraction of Integer Newton isqrt).
Let N ≥1 and let r ∈N denote the exact integer square root (r2 ≤N < (r + 1)2).
(a) Lower invariant (newtonStep_ge_isqrt): For every s ≥1, step(N, s) ≥r.
(b) Exact stopping equivalence and strict descent
(newtonStep_ge_self_iff, newtonStep_lt_self): For every s ≥1, step(N, s) ≥s ⇐⇒s2 ≤N;
in particular, N < s2 =⇒step(N, s) < s.
(c) Total well-founded correctness (newtonIsqrt_correct): Deﬁne newtonIsqrtAux(N, s) recur-
sively by returning s if step(N, s) ≥s and recursing on step(N, s) otherwise (terminating by
strict decrease of s), and set newtonIsqrt(0) = 0, newtonIsqrt(N) = newtonIsqrtAux(N, N) for
N ≥1. For every N ∈N, r∗= newtonIsqrt(N) satisﬁes (r∗)2 ≤N < (r∗+ 1)2.
(d) Guaranteed linear halving (newtonStep_halving): For every d ≥1,
step(N, r + d) ≤r + ⌊d/2⌋.
(e) Exact quadratic error contraction (newtonStep_quadratic_error): For every d ≥1,
2(r + d)
(step(N, r + d) −r
) ≤d2 + 2r.
Proof. (a) Since r2 ≤N and 2rs ≤r2 + s2, we have 2rs ≤s2 + N. If s + ⌊N/s⌋< 2r, then
s+⌊N/s⌋+1 ≤2r, so multiplying by s > 0 gives s2 +(⌊N/s⌋+1)s ≤2rs ≤s2 +N, contradicting
N < (⌊N/s⌋+ 1)s. Thus 2r ≤s + ⌊N/s⌋, hence r ≤step(N, s).
(b) Observe step(N, s) ≥s ⇐⇒s + ⌊N/s⌋≥2s ⇐⇒⌊N/s⌋≥s ⇐⇒s2 ≤N (since s > 0).
(c) Any s ≥1 satisfying the invariant (∀t, t2 ≤N =⇒t ≤s) passes that exact invariant to
s′ = step(N, s) by (a), while s′ ≥1 because 12 ≤N. When the recursion halts at s′ ≥s, part (b)
gives s2 ≤N; meanwhile N < (s + 1)2, for otherwise (s + 1)2 ≤N would force s + 1 ≤s by the
invariant. For s0 = N ≥1, t2 ≤N implies t ≤t2 ≤N for t ≥1, establishing the initial invariant.
(d) Because d ≥1, N < (r + 1)2 ≤(r + d)(r + 1), so ⌊N/(r + d)⌋≤r. Hence
step(N, r + d) =
⌊(r + d) + ⌊N/(r + d)⌋
2
⌋
≤
⌊2r + d
2
⌋
= r + ⌊d/2⌋.
(e) By (a), step(N, r + d) ≥r. Moreover 2(step(N, r + d) −r) ≤(r + d) + ⌊N/(r + d)⌋−2r.
Multiplying by r + d and using (r + d)⌊N/(r + d)⌋≤N ≤r2 + 2r (from N < (r + 1)2) yields
2(r + d)
(step(N, r + d) −r
) ≤(r + d)2 + (r + d)⌊N/(r + d)⌋−2r(r + d)
≤(r2 + 2rd + d2) + (r2 + 2r) −(2r2 + 2rd) = d2 + 2r.
7


--- Page 8 ---
Theorem 4.2 (Exact 2k-Order Cleared-Integer Newton Reciprocal Residual Law). For ﬁxed
d ∈Z, deﬁne (Sk, xk) = newtonRecipIter(d, k, S, x0) by (S0, x0) = (S, x0) and
(Sk+1, xk+1) =
(S2
k, xk(2Sk −dxk)
).
Then for every k ∈N and all d, S, x0 ∈Z (newtonRecipIter_exact),
Sk = S2k
and
Sk −dxk = (S −dx0)2k.
Proof. By induction on k: at k = 0, 20 = 1 gives S0 = S1 and S0 −dx0 = (S −dx0)1. At k + 1,
Sk+1 = S2
k = (S2k)2 = S2k+1 and
Sk+1 −dxk+1 = S2
k −dxk(2Sk −dxk) = (Sk −dxk)2 =
((S −dx0)2k)2 = (S −dx0)2k+1.
5
Pillar 4: Pell–Lucas Unpaid-Entropy Hierarchy, Exact F(m) =
⌈2√m⌉, and Constructive Θ(n√log2 n) Separation
5.1
Inﬁnite Pell–Lucas Unpaid-Entropy Threshold Hierarchy
In sequential-tape entropy analyses, the cleared-integer unpaid-entropy barrier takes the quadratic
form 2(q −p)2 > q2 (for rational fraction p/q ∈[0, 1)), equivalently p/q < 1 −1/
√
2 ≈
0.2928932188 . . . . Rather than hard-coding a single coarse rational margin like 29/100, we for-
malize the complete alternating Pell–Lucas sequence that brackets 1 −1/
√
2 to arbitrary rational
precision.
Theorem 5.1 (Alternating Pell–Lucas Hierarchy for the Unpaid-Entropy Barrier). Deﬁne
(Pj, Qj) ∈N2 inductively by (P0, Q0) = (1, 1) and (Pj+1, Qj+1) = (Pj + 2Qj, Pj + Qj). Then for
all j, k, p, q ∈N:
(a) Exact alternating Pell identity (pellPair_identity):
P 2
j −2Q2
j = (−1)j+1
in Z.
(b) Arbitrarily tight necessary upper thresholds (unpaid_entropy_pell_upper): For every odd
index 2k + 1, if p < q and 2(q −p)2 > q2, then
P2k+1 p < (P2k+1 −Q2k+1) q.
(c) Arbitrarily tight suﬃcient lower thresholds (unpaid_entropy_pell_lower): For every even
index 2k, if q ≥1 and P2k p ≤(P2k −Q2k) q, then p < q and 2(q −p)2 > q2.
Proof. (a) At j = 0, 12 −2 · 12 = −1 = (−1)1. For the step j →j + 1,
P 2
j+1 −2Q2
j+1 = (Pj + 2Qj)2 −2(Pj + Qj)2 = −(P 2
j −2Q2
j) = −(−1)j+1 = (−1)j+2.
(b) At j = 2k + 1, part (a) gives P 2 = 2Q2 + 1 with 1 ≤Q ≤P. Suppose for contradiction
that P(q −p) ≤Qq. Squaring gives (2Q2 + 1)(q −p)2 ≤Q2q2, whence Q2 · 2(q −p)2 ≤Q2q2,
contradicting 2(q −p)2 > q2 since Q2 > 0. Thus Qq < P(q −p) = Pq −Pp, rearranging to
Pp < (P −Q)q.
(c) At j = 2k, part (a) gives P 2 + 1 = 2Q2 with 1 ≤Q ≤P. Since Pp ≤(P −Q)q < Pq (as
Q, q ≥1), we obtain p < q and Qq ≤P(q −p). Squaring and multiplying by 2 yields
P 2q2 < (P 2 + 1)q2 = 2Q2q2 ≤2P 2(q −p)2 = P 2 · 2(q −p)2.
Canceling P 2 > 0 gives 2(q −p)2 > q2.
Already at j = 4, 5, (P4 −Q4)/P4 = 12/41 ≈0.292683 and (P5 −Q5)/P5 = 29/99 ≈0.292929
strictly dominate v1’s (29/100, 3/10); at j = 15, 16, the exact rational gap is
P15 −Q15
P15
−P16 −Q16
P16
=
1
1,070,379,110,497 < 10−11.
8


--- Page 9 ---
5.2
Exact
Discrete
Product-Sum
Optimality
and
True
Non-Asymptotic
Θ(n
√
log2 n) Separation
In two-level block-factorized tape passes covering m = ⌊log2 n⌋stages with block parameters
k, b ≥1 subject to kb ≥m, the pass overhead is proportional to k + b (or weighted βk + αb).
Deﬁne the exact integer ceiling function using our veriﬁed newtonIsqrt:
ceilTwoSqrt(m) :=
{
r
if r2 = 4m,
r + 1
if r2 < 4m,
where r = newtonIsqrt(4m).
Theorem 5.2 (Exact Discrete Product-Sum Optimality and Weighted Trade-Oﬀ). For every
m ≥1, let s = ceilTwoSqrt(m). Then:
(a) Tight bracket (ceilTwoSqrt_spec): (s −1)2 < 4m ≤s2.
(b) Universal lower bound (product_sum_lower_bound): Every k, b ∈N with kb ≥m satisﬁes
k + b ≥s.
(c) Exact constructive attainment (product_sum_exact_attainment): Setting k∗= ⌊s/2⌋and
b∗= s −⌊s/2⌋= ⌈s/2⌉yields k∗≥1, b∗≥1, k∗+ b∗= s, and k∗b∗≥m. Thus minkb≥m(k +
b) = ⌈2√m⌉exactly.
(d) Weighted lower bound and discrete exchange
(weighted_product_sum_lower, discrete_amgm_exchange): For all α, β, k, b ∈N with kb ≥m, (βk +
αb)2 ≥4αβm; moreover, for any a, b ∈N with a + 2 ≤b, balancing strictly increases the
product: ab < (a + 1)(b −1).
Proof. Part (a) follows immediately from Theorem 4.1(c) applied to 4m: r2 ≤4m < (r + 1)2.
For (b), 4m ≤4kb ≤(k + b)2; if k + b ≤s −1, then (k + b)2 ≤(s −1)2 < 4m, contradiction.
For (c), since m ≥1 we have s2 ≥4, hence s ≥2 and k∗, b∗≥1. Checking parities s = 2t and
s = 2t + 1 gives the exact identity 4k∗b∗+ (s mod 2) = s2 ≥4m. Because s mod 2 ∈{0, 1} < 4
and 4k∗b∗, 4m are multiples of 4, it follows that 4k∗b∗≥4m, so k∗b∗≥m. For (d), 4αβm ≤
4(βk)(αb) ≤(βk + αb)2, and when a + 2 ≤b we have (a + 1)(b −1) −ab = b −a −1 ≥1 > 0.
Theorem 5.3 (Constructive Non-Asymptotic Θ(n
√log2 n) Separation). Let ⌊log2 n⌋denote
Lean’s standard binary logarithm Nat.log2 n. For every constant C ≥1 and every n ∈N:
(a) Superlinear separation (theta_sqrt_log_beats_linear): Whenever n ≥2C2+1,
Cn < n · ceilTwoSqrt(⌊log2 n⌋).
(b) Sub-n log n separation (theta_sqrt_log_beats_nlogn): Whenever n ≥2(2C+2)2,
C ·
(n · ceilTwoSqrt(⌊log2 n⌋)
) < n · ⌊log2 n⌋.
Proof. Write m = ⌊log2 n⌋and s = ceilTwoSqrt(m). Since n ≥2E implies m ≥E (by Nat.le_log2):
(a) From m ≥C2 + 1 ≥1, Theorem 5.2(a) gives s2 ≥4m > C2, hence C < s. Multiplying by
n > 0 yields Cn < ns.
(b) From m ≥(2C+2)2 = 4C2+8C+4, we have m > C and 4C2+2C ≤m, so (4C2+2C)m ≤
m2. By Theorem 5.2(a), (s −1)2 < 4m, whence
(C(s −1)
)2 = C2(s −1)2 < 4C2m ≤m2 −2Cm < m2 −2Cm + C2 = (m −C)2.
Hence C(s −1) < m −C, i.e., Cs = C(s −1) + C < m (as s ≥1). Multiplying by n > 0 yields
C(ns) < nm.
9


--- Page 10 ---
0
2
4
6
8
10
12
14
16
Pell convergent index j
10−12
10−10
10−8
10−6
10−4
10−2
100
Absolute error from 1 −1/√2
(a) Pell-Lucas Unpaid-Entropy Hierarchy (Thm. 5.1)
Even j = 2k (lower sufficient (Pj −Qj)/Pj)
Odd j = 2k + 1 (upper necessary (Pj −Qj)/Pj)
v1 fixed margin |29/100 −(1 −1/√2)|
50
100
150
200
250
Bit-length log parameter m = ⌊log2 n⌋
0
10
20
30
40
50
60
Multiplicative factor over n
C = 3: m ≥64 ⇒3F(m) < m
(b) Exact Product-Sum Optimality & Θ(n√log2 n) (Thms. 5.2-5.3)
Exact discrete F(m) = ⌈2√m⌉ (Thm. 5.2)
Continuous 2√m
1
4⌊log2 n⌋ (sub-nlog n comparison)
Figure 1: (a) Exponential convergence of the alternating Pell–Lucas unpaid-entropy bounds (Pj −
Qj)/Pj to 1 −1/
√
2 (Theorem 5.1); already at j = 4, 5 the bounds beat v1’s ﬁxed (29/100, 3/10)
interval, and by j = 15, 16 the rational bracket width is 1/1,070,379,110,497 < 10−11. (b) Exact
discrete optimality F(m) = ⌈2√m⌉(Theorem 5.2) and explicit Θ(n
√log2 n) separation thresholds
(Theorem 5.3).
6
Lean 4.36.0 Formalization Ledger and Zero-Float Computa-
tional Veriﬁcation
The entire formal development lives in a single standalone, zero-dependency Lean 4.36.0 ﬁle
lean/TapeMultiplicationV2.lean (1,660 lines, zero Mathlib imports) compiled under lean
-DwarningAsError=true with 0 errors and 0 warnings, and audited via lean/AuditAxioms.lean
using #print axioms on every one of the 36 top-level theorems (Table 3). Across all 36 theo-
rems, zero theorems use sorryAx, zero use Lean.ofReduceBool (native_decide), and zero use
Lean.trustCompiler or custom axioms: 3 theorems depend strictly on {propext} alone, 24 de-
pend strictly on {propext, Quot.sound}, and 9 theorems depend on standard Lean core axioms
{propext, Classical.choice, Quot.sound}.
0
1
2
3
4
5
6
7
8
9
10
Integer Newton iteration t
0
500
1000
1500
2000
Error bit-length (bits)
(a) Quadratic Integer Newton Convergence (Thm. 4.1)
Observed bit_length(st −r) (4096-bit N = 24095 + 1)
Thm. 4.1(e) bit_length(⌊(d2
t −1 + 2r)/(2(r + dt −1))⌋)
16b
64b
256b
512b
1024b
2048b
Operand bit-width n
0
1000
2000
3000
4000
Bit-length
k=5
k=10
k=18
k=24
k=33
k=45
(b) Verified Prime-Exponent Mersenne-CRT Capacity (Thm. 3.3)
Exact product width 2n (bits)
Certified log2 M (M > 2(2n −1)2)
Figure 2:
(a) Observed error bit-length bit_length(st −r) of integer Newton isqrt on the
worst-case 4096-bit input N = 24095 + 1 starting from s0 = 22048, overlaid with the exact
algebraic quadratic bound of Theorem 4.1(e); convergence terminates in 10 exact iterations.
(b) Veriﬁed prime-exponent Mersenne–CRT capacity M = ∏k
i=1(2pi −1) > 2(2n −1)2 across
n ∈{16, 64, 256, 512, 1024, 2048} bits.
10


--- Page 11 ---
Table 2: Zero-ﬂoat AST-audited veriﬁcation results (scripts/verify_v2.py, 4,832 AST nodes,
0 ﬂoat/division violations; tests/test_redteam.py, 17/17 red-team suites passing).
Pillar / Suite
Veriﬁed Domain
Exact Quantitative Result
Pillar 1 (Dyadic
WHT)
k = 1, . . . , 10 (L = 2, . . . , 1024);
(a, b) with a + b ≤10
All 10 depths pass involution, Parseval,
Donoho–Stark + tight witnesses; k ≤8
cross-checked vs. O(L2) character sums &
XOR-convolution; 56 2D block factorizations
& 6 rectangular transpositions veriﬁed
Pillar 2
(Mersenne–CRT)
1 ≤a ≤b ≤64; operands
n ∈{16, . . . , 2048} bits
2,080 Mersenne–GCD pairs veriﬁed; exact
unsigned & balanced-signed CRT up to
4096-bit products (k = 45 primes up to
p = 199, log2 M = 4225 bits); 32 unsigned &
signed boundary collisions veriﬁed
Pillar 3 (Newton)
Exhaustive N ∈[0, 104];
64–4096-bit inputs; k = 0..8
All 10,001 small roots + 4096-bit worst-case
inputs (4, 6, 7, 8, 9, 10 iters for 64–4096 bits)
satisfy Theorem 4.1(a)–(e) at every step;
order-28 = 256 reciprocal law veriﬁed up to
2561-bit S8
Pillar 4 (Pell /
Tape)
j = 0..16; m = 1..1000;
C ∈{1, 2, 3, 5, 10, 20}
17 Pell convergents veriﬁed (exact j = 15, 16
gap 1/1,070,379,110,497 < 10−11);
F(m) = ⌈2√m⌉matches brute force for all
m ≤1000; 19,700 weighted bounds & all
separation thresholds veriﬁed
Adversarial
Red-Team
17 suites in
tests/test_redteam.py
Rejects all 9 forbidden ﬂoat/import/division
AST tampers, non-power-of-two WHT,
missing transpose, non-coprime Mersenne
CRT, residue/root tampers; exhaustive
Donoho–Stark over all 6,560 nonzero vectors
in {−1, 0, 1}8; live Lean 4.36.0 + 36-theorem
axiom audit
11


--- Page 12 ---
Table
3:
Complete
36-theorem
Lean
4.36.0
machine-
checked
ledger
(lean/TapeMultiplicationV2.lean,
-DwarningAsError=true, 0 sorry, 0 native_decide). Ax-
iom key: P = {propext}, PQ = {propext, Quot.sound},
C = {propext, Classical.choice, Quot.sound}.
#
Lean Theorem Name
(TapeMulV2.*)
Mathematical Statement
Axioms
1
DyadicVec.wht_involution
Wk(Wk(x)) = 2kx (∀k)
PQ
2
DyadicVec.wht_polarization
⟨Wkx, Wky⟩= 2k⟨x, y⟩
PQ
3
DyadicVec.wht_parseval
∥Wkx∥2
2 = 2k∥x∥2
2
PQ
4
DyadicVec.wht_xor_convolution
Wk(x ∗⊕y) = Wk(x) ⊙Wk(y)
PQ
5
DyadicVec.wht_l1_energy_uncertainty
∥x∥1∥Wkx∥1 ≥2k∥x∥2
2
PQ
6
DyadicVec.wht_donoho_stark_uncertainty
| supp(x)| · | supp(Wkx)| ≥2k
PQ
7
rectTranspose_involution
τM,N(i) < NM ∧τN,M(τM,N(i)) = i
C
8
DyadicMat.wht_block_factorization
Transpose-free 2D WHT
factorization
P
9
DyadicMat.transpose_involution
Structural transposition (AT)T = A
P
10
DyadicMat.wht_transpose_factorization
Full transpose-based 2D
Cooley–Tukey WHT
P
11
extGcd_bezout
au + bv = gcd(a, b) via extGcd
PQ
12
crtReconstruct_sound
Arbitrary-k CRT X ∈[0, M)
satisﬁes all mod mi
PQ
13
crt_uniqueness_list
Arbitrary-k pairwise-coprime CRT
uniqueness
PQ
14
unsigned_product_range_sharp
a, b < 2n ∧M > (2n −1)2 ⇒ab < M
PQ
15
unsigned_product_boundary_collision
Collision a2 ≡0 (mod (2n −1)2),
a2̸ = 0
PQ
16
signed_product_unique_iff
|a|, |b|, |a′|, |b′| ≤B ∧M > 2B2 ⇒
ab = a′b′
PQ
17
signed_product_boundary_collision
Signed collision B2 −(−B2) = 2B2
PQ
18
mersenne_gcd
gcd(2a −1, 2b −1) = 2gcd(a,b) −1
(∀a, b)
PQ
19
mersenne_coprime_of_coprime
gcd(a, b) = 1 ⇒gcd(2a−1, 2b−1) = 1
PQ
20
newtonStep_ge_isqrt
r2 ≤N ∧s > 0 ⇒r ≤step(N, s)
PQ
21
newtonStep_ge_self_iff
step(N, s) ≥s ⇐⇒s2 ≤N
PQ
22
newtonStep_lt_self
N < s2 ⇒step(N, s) < s
PQ
23
newtonIsqrt_correct
Total well-founded
r2 ≤N < (r + 1)2
PQ
24
newtonStep_halving
step(N, r + d) ≤r + ⌊d/2⌋
C
25
newtonStep_quadratic_error
2(r + d)(step(N, r + d) −r) ≤d2 + 2r
PQ
26
newtonRecipIter_exact
Sk = S2k ∧Sk −dxk = (S −dx0)2k
PQ
27
pellPair_identity
P 2
j −2Q2
j = (−1)j+1 (∀j ∈N)
PQ
28
unpaid_entropy_pell_upper
Odd j = 2k + 1 necessary entropy
threshold
C
29
unpaid_entropy_pell_lower
Even j = 2k suﬃcient entropy
threshold
C
30
ceilTwoSqrt_spec
(s −1)2 < 4m ≤s2 for
s = ceilTwoSqrt(m)
C
31
product_sum_lower_bound
kb ≥m ⇒k + b ≥ceilTwoSqrt(m)
C
12


--- Page 13 ---
#
Lean Theorem Name
(TapeMulV2.*)
Mathematical Statement
Axioms
32
product_sum_exact_attainment
k∗= ⌊s/2⌋, b∗= ⌈s/2⌉attains
F(m) = s
C
33
weighted_product_sum_lower
kb ≥m ⇒(βk + αb)2 ≥4αβm
PQ
34
discrete_amgm_exchange
a + 2 ≤b ⇒ab < (a + 1)(b −1)
PQ
35
theta_sqrt_log_beats_linear
n ≥2C2+1 ⇒Cn < n⌈2
√
⌊log2 n⌋⌉
C
36
theta_sqrt_log_beats_nlogn
n ≥2(2C+2)2 ⇒Cn⌈2
√
⌊log2 n⌋⌉<
n⌊log2 n⌋
C
7
Reproducibility and Conclusion
Every result in this manuscript is independently reproducible from scratch in under 10 seconds
with zero external mathematical libraries:
cd lean
lean -DwarningAsError=true -o TapeMultiplicationV2.olean TapeMultiplicationV2.lean
LEAN_PATH=. lean AuditAxioms.lean
cd ..
python3 scripts/verify_v2.py
python3 tests/test_redteam.py
By replacing v1’s ﬁxed-size arithmetic inequalities with arbitrary-depth dyadic harmonic anal-
ysis and 2D block factorization, arbitrary-k constructive Mersenne–CRT arithmetic with sharp Z
dynamic-range boundaries, total well-founded integer Newton convergence with exact quadratic
contraction and 2k-order reciprocal residuals, and an inﬁnite Pell–Lucas entropy hierarchy paired
with exact discrete F(m) = ⌈2√m⌉optimality and real Θ(n
√log2 n) separation, this major revi-
sion supplies a rigorous, self-contained, machine-checked veriﬁcation kernel for exact arithmetic
and tape-barrier components.
References
[1] D. L. Donoho and P. B. Stark, Uncertainty principles and signal recovery, SIAM Journal on
Applied Mathematics 49(3) (1989), 906–931.
[2] D. Harvey and J. van der Hoeven, Integer multiplication in time O(n log n), Annals of Math-
ematics 193(2) (2021), 563–617.
[3] D. E. Knuth, The Art of Computer Programming, Volume 2: Seminumerical Algorithms, 3rd
ed., Addison–Wesley, 1997.
[4] R. P. Brent and P. Zimmermann, Modern Computer Arithmetic, Cambridge University Press,
2010.
[5] L. de Moura and S. Ullrich, The Lean 4 Theorem Prover and Programming Language, in
CADE-28, LNAI 12699, Springer, 2021, 625–635.
13

