# Arbitrary-Prime Characteristic-p Cartier Operator, Laurent Pole-Order Contraction, and d x d Residue-Pin Eigenvector Invariance in Standalone Lean 4

Canonical source of truth: `paper.pdf` (`ARR-2026-1NH5K9B7DW9YV96Q` v2).

--- Page 1 ---
Arbitrary-Prime Characteristic-p Cartier Operator,
Laurent Pole-Order Contraction, and d × d
Residue-Pin Eigenvector Invariance in Standalone
Lean 4
Major Revision (v2) of ARR-2026-1NH5K9B7DW9YV96Q
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 4, 2026
Abstract
We
present
a
complete,
standalone,
zero-dependency
Lean
4.36.0
mechaniza-
tion
(CartierLaurentV2.lean,
2,115
lines,
zero
Mathlib
imports,
compiled
with
-DwarningAsError=true, zero sorry, zero native_decide, and zero custom axioms) of the
characteristic-p Cartier operator on formal Laurent diﬀerentials Fp[t, t−1] dt, exact pole-order
contraction and simple-pole stabilization, and arbitrary-dimension d × d matrix residue-pin
eigenvector invariance over every prime ﬁeld Fp.
This major revision (v2) completely re-
places v1’s elementary p ∈{2, 3, 5} and 2 × 2 scalar identities with 26 audited primary
theorems across ﬁve pillars: (1) arbitrary prime ﬁelds Fp (IsPrime p), prime binomial di-
visibility p |
(p
k
)
, Freshman’s Dream, Fermat’s Little Theorem, and exact modular inverses
a · ap−2 ≡1 (mod p); (2) the formal Laurent polynomial ring Fp[t, t−1] with Cauchy convo-
lution ring laws, universal Frobenius identity (f(t))p ≡∑
k fktpk, Leibniz formal derivative
D, exact kernel ker(D) = Fp[tp], and residue annihilation Res0(D(f) dt) = 0; (3) the Cartier
operator Cp(f)(m) = f(pm + p −1), its fundamental projection Cp(f pg) ≡fCp(g), the
complete exact sequence 0 →Fp[tp] →Fp[t, t−1]
D
−→Fp[t, t−1]
Cp
−−→Fp[t, t−1] →0 with
constructive antiderivative, exact residue invariance Res0(Cr
p(f)) = Res0(f), one-step pole
contraction ⌈N/p⌉, ﬁnite-step simple-pole stabilization for N ≤pr, and simple-pole rigidity of
Cartier ﬁxed points; (4) arbitrary-dimension d×d matrices over Fp, Frobenius-twisted matrix
projection Cp(A(tp)v(t)) ≡A(t)Cp(v(t)), exact residue-pin eigenvector invariance whenever
Av(t) −λv(t) ∈ker(Cp) = im(D), and general leading-pole cancellation v−M ∈ker(A−L);
and (5) the repaired super-polynomial crossover 2u5 > (2u4)k with explicit tight hypothe-
sis u ≥k + 1 and counterexample u = k = 1. AuditAxioms.lean veriﬁes all 26 theorems
(17 strictly in {propext, Quot.sound}; 9 adding only Classical.choice), paired with an
AST-audited zero-ﬂoat Python certiﬁer (4,327 AST nodes, 0 violations, veriﬁed up to 8 × 8
matrices over F17 and pole order N = 100) and a 6/6 passing adversarial red-team suite.
Subjects: Computer and information sciences; Mathematics.
Companion repository (MIT, tagged v1.0.0):
https://github.com/lluiseriksson/cartier-laurent-residue-certificates-v2
1
Introduction, Resolution of v1 Defects, and Epistemic Scope
The characteristic-p Cartier operator [1, 2] on diﬀerential forms ω = f(t) dt ∈Fp[t, t−1] dt is
a central algebraic tool in positive-characteristic algebraic geometry, p-curvature computations,
and residue-pin boundary extraction arguments in algebraic complexity.
When analyzing a
1
AIRR.SCIENCE  ·  ARR-2026-1NH5K9B7DW9YV96Q v2  [Computer and inform...]  4 Dec 2026


--- Page 2 ---
formal Laurent family v(t) ∈Fp[t, t−1]d with arbitrarily high-order poles as t →0, applying Cp
kills all exact diﬀerentials D(w(t)), strictly contracts every pole of order N ≥2 down to ⌈N/p⌉,
preserves the residue Res0(v) = [t−1]v identically across all iterates, and projects Frobenius-
twisted matrix actions A(tp)v(t) cleanly onto A(t)Cp(v(t)).
1.1
Complete Resolution of v1 Structural Defects
Version 1 of ARR-2026-1NH5K9B7DW9YV96Q received a low calibrated rating because its Lean
kernel consisted solely of 18 elementary integer identities specialized to p ∈{2, 3, 5} and 2 × 2
matrices without formalizing general prime ﬁelds Fp, Laurent polynomials Fp[t, t−1], the Cartier
operator Cp, or d ≥3 linear algebra, while omitting the necessary hypothesis u ≥k + 1 on 2u5 >
(2u4)k in the Abstract and Section 1, referencing undeﬁned external labels, and mismatching
variable names across tables. Table 1 documents the complete defect-by-defect resolution in v2.
Table 1: Exact defect-by-defect resolution from v1 to v2 of ARR-2026-1NH5K9B7DW9YV96Q.
v1 Defect
Root Cause in v1
Complete Resolution in v2
Restricted to p ∈{2, 3, 5}
scalar identities
No general prime predicate,
binomial theorem, or ﬁeld
inverses
Arbitrary prime IsPrime p, full binomial
theorem, p | (p
k
)
, Freshman’s Dream, Fermat,
and a · ap−2 ≡1 (Thms. 2.1–2.2)
No formal Fp[t, t−1], D,
or Cartier operator Cp
Only Python checks; Lean had 0
polynomials or operators
Full Laurent p, Cauchy convolution ring laws,
f p ≡f (p), Leibniz D, exact sequence
im(D) = ker(Cp), projection
Cp(f pg) ≡fCp(g), and pole contraction
(Thms. 2.3–3.4)
Only 2 × 2 toy matrices
in Lean
No general d × d linear algebra
over Fp
Arbitrary-dimension FpMat p d, LaurentMat
p d, Cp(A(tp)v) ≡ACp(v), residue-pin
eigenvector invariance, and leading-pole pin
v−M ∈ker(A−L) (Thms. 4.1–4.3)
Omitted u ≥k + 1
hypothesis in
Abstract/Sec. 1
False at u = k = 1 (21 = 21);
unlinked to exp((ln n)5/4)
Explicit hypothesis u ≥k + 1, formally proved
tightness equality at u = k = 1, and exact
log-exponent link (Thm. 5.1)
Undeﬁned external labels
/ missing source in PDF
Referenced external lemmas
without proofs or audit ledger
Complete self-contained proofs of all 26 Lean
theorems, 26-row AuditAxioms.lean ledger
(17/9 split), 4,327-node AST audit, and 6/6
red-team suite
1.2
Explicit Epistemic Scope Boundary
We draw an unmistakable boundary between what is formally proved here and what lies outside
the scope of this work:
1. 100% machine-checked in Lean 4.36.0 (CartierLaurentV2.lean, 2,115 lines, 26 au-
dited theorems, zero sorry, zero custom axioms): Every prime-ﬁeld theorem over
arbitrary IsPrime p, the entire Laurent ring Fp[t, t−1] with Cauchy convolution, Frobenius,
Leibniz derivative, exact sequence 0 →Fp[tp] →Fp[t, t−1]
D
−→Fp[t, t−1]
Cp
−→Fp[t, t−1] →0,
Cartier projection, pole-order contraction ⌈N/p⌉, ﬁnite-step simple-pole stabilization, ﬁxed-
point simple-pole rigidity, arbitrary-dimension d × d matrix projection, residue-pin eigenvec-
tor invariance, leading-pole cancellation v−M ∈ker(A−L), and the tight super-polynomial
crossover inequality.
2. Explicitly outside formal scope: This paper does not formalize algebraic circuit classes
(VP, VNP, border complexity VP), curve-slicing geometry over algebraic varieties, or new
circuit lower-bound separations; rather, it provides a completely veriﬁed, self-contained alge-
braic kernel for the characteristic-p Cartier, Laurent pole-contraction, and d × d residue-pin
mechanisms that underlie such analyses.
2


--- Page 3 ---
2
Pillars 1–2: Arbitrary Prime Fields Fp and the Laurent Ring
Fp[t, t−1]
We formalize primality via Euclid’s characterization: IsPrime p := (2 ≤p) ∧(∀a, b ∈N, p |
ab =⇒p | a ∨p | b).
Theorem 2.1 (Divisor Equivalence and Prime Binomial Divisibility). Lean 4: isPrime_divisors,
isPrime_of_dvd_all, prime_dvd_binom.
1. IsPrime p holds if and only if p ≥2 and every divisor d | p satisﬁes d = 1 or d = p.
2. For every prime p and every k with 0 < k < p, p |
(p
k
).
Proof. For (1), if IsPrime p and p = dq with d, q ≥1, then p | dq forces p | d (so d = p) or p | q
(so q = p and d = 1). Conversely, if p has only trivial divisors and p | ab, then g = gcd(p, a) | p
gives g = p (hence p | a) or g = 1 (hence gcd(p, a) = 1, so p | b by coprime divisibility). For (2),
induction on n establishes the absorption identity (k + 1)
(n+1
k+1
) = (n + 1)
(n
k
), so k
(p
k
) = p
(p−1
k−1
).
Hence p | k
(p
k
); since 0 < k < p precludes p | k, Euclid’s lemma yields p |
(p
k
).
Theorem 2.2 (Freshman’s Dream, Fermat’s Little Theorem, and Field Inverses). Lean 4:
fp_freshman_dream, fp_fermat_little, fp_mul_inv_eq_one.
For every prime p and all a, b ∈N:
1. (a + b)p ≡ap + bp (mod p);
2. ap ≡a (mod p);
3. If p ∤a, then setting fpInv p a := ap−2 mod p satisﬁes (a · fpInv p a) mod p = 1.
Proof. By the binomial theorem (a + b)p = bp + ∑p−1
k=1
(p
k
)akbp−k + ap, every middle summand
is divisible by p via Theorem 2.1(2), yielding (1).
Part (2) follows by induction on a using
(a + 1)p ≡ap + 1p ≡a + 1 (mod p). For (3), if p ∤a then a > 0 and a · (ap−1 −1) = ap −a ≡0
(mod p) by (2); by Euclid’s lemma p | (ap−1 −1), so a · ap−2 = ap−1 ≡1 (mod p).
Deﬁnition 2.1 (Formal Laurent Polynomials Laurent p). A formal Laurent polynomial f ∈
Fp[t, t−1] is a structure Laurent p consisting of a coeﬃcient function f.coeﬀ: Z →N satisfying
f.coeﬀ(k) < p for all k ∈Z, together with a ﬁnite support window [lo, lo + span) outside which
f.coeﬀ(k) = 0. Two Laurent polynomials are equivalent (f ≡g, Laurent.Equiv) if they agree
at every k ∈Z. Cauchy multiplication is deﬁned by
(f · g)k =


f.lo+f.span−1
∑
i=f.lo
fi gk−i

mod p,
the formal derivative by (Df)m :=
(((m + 1) mod p) · fm+1
) mod p, the Frobenius image by
(f(p))k := fk/p if p | k and 0 otherwise, and the formal residue by Res0(f) := f−1.
Theorem 2.3 (Laurent Ring Laws and Universal Frobenius Power Identity). Lean 4: lMul_comm,
lMul_add, lMul_assoc, lPow_prime_eq_lFrob.
For every prime p and all f, g, h ∈Fp[t, t−1]:
1. Cauchy multiplication is commutative (f · g ≡g · f), distributive (f · (g + h) ≡f · g + f · h),
and associative ((f · g) · h ≡f · (g · h)).
2. (f(t))p ≡f(p)(t) = ∑
k∈Z fk tpk.
3


--- Page 4 ---
Proof. Part
(1)
is
proved
by
expanding
summation
windows
beyond
ﬁnite
supports
(sumInt_expand), reﬂecting index i 7→k −i for commutativity, splitting summands modulo
p for distributivity, and exchanging nested ﬁnite sums (sumInt_swap) with shift j = u −i for
associativity. For (2), the binomial theorem in Fp[t, t−1] together with Theorem 2.1(2) yields
(f + g)p ≡fp + gp. Decomposing f as a ﬁnite sum of monomials f ≡∑span−1
i=0
flo+itlo+i reduces
the claim to single monomials: (ctd)p = cptpd ≡ctpd = (ctd)(p) by Fermat’s Little Theorem
(Theorem 2.2(2)).
Theorem 2.4 (Leibniz Rule, Exact Derivative Kernel, and Residue Annihilation). Lean 4:
lDeriv_leibniz, lDeriv_ker_iff_frob, lRes_deriv_eq_zero.
For every prime p and all f, g ∈Fp[t, t−1]:
1. D(f · g) ≡D(f) · g + f · D(g);
2. D(f) ≡0 ⇐⇒∃h ∈Fp[t, t−1], f ≡hp;
3. Res0(D(f) dt) = 0.
Proof. For (1), at degree m split (m + 1) ≡i + (m + 1 −i) (mod p) inside the Cauchy sum for
D(f ·g) and reindex the ﬁrst half by j = i−1 to obtain (D(f)·g+f ·D(g))m. For (2), if D(f) ≡0,
then (k mod p)fk ≡0 (mod p) for all k ∈Z; whenever p ∤k, Euclid’s lemma forces fk = 0 (since
fk < p). Deﬁning hm := fpm gives f ≡h(p) ≡hp by Theorem 2.3(2). Conversely, if f ≡hp ≡h(p),
every nonzero term of f has degree m + 1 divisible by p, so ((m + 1) mod p)fm+1 ≡0 (mod p).
For (3), (Df)−1 = (((−1) + 1) mod p) · f0 mod p = 0.
3
Pillar 3:
The Characteristic-p Cartier Operator, Exact Se-
quence, and Pole Contraction
Deﬁnition 3.1 (Characteristic-p Cartier Operator lCartier). For prime p and f ∈Fp[t, t−1]
representing the diﬀerential ω = f(t) dt, deﬁne
(Cpf)m := fpm+p−1
(m ∈Z),
with ﬁnite support bounded within [f.lo/p −2, (f.lo + f.span)/p + 2]. Let Cr
p (lCartierIter)
denote its r-fold iterate.
Theorem
3.1
(Linearity
and
Fundamental
Cartier
Projection
Formula).
Lean
4:
lCartier_linear, lCartier_projection.
For every prime p, c ∈N, and f, g ∈Fp[t, t−1]:
1. Cp(f + g) ≡Cp(f) + Cp(g) and Cp(c · f) ≡c · Cp(f);
2. Cp(fp · g) ≡f · Cp(g).
Proof. Part (1) is immediate from the coordinatewise deﬁnition. For (2), by Theorem 2.3(2) we
replace fp by f(p). Evaluating (f(p) · g)pm+p−1 sums f(p)
i
gpm+p−1−i over i ∈[p · f.lo, p · (f.lo +
f.span)). Partitioning this interval into f.span consecutive blocks of length p, only the initial
index i = pj in each block satisﬁes p | i, where f(p)
pj = fj and pm+p−1−pj = p(m−j)+(p−1).
Thus (Cp(fpg))m =
(∑
j fj(Cpg)m−j
) mod p = (f · Cp(g))m.
Theorem
3.2
(Complete
Characteristic-p
Cartier
Exact
Sequence).
Lean
4:
lCartier_deriv_eq_zero, lCartier_ker_iff_im_deriv, lCartier_surjective.
For every prime p, the sequence
0 −→Fp[tp] ,→Fp[t, t−1]
D
−−→Fp[t, t−1]
Cp
−−→Fp[t, t−1] −→0
is exact:
4


--- Page 5 ---
1. Cp(D(f)) ≡0 for all f ∈Fp[t, t−1];
2. Cp(g) ≡0 ⇐⇒∃f ∈Fp[t, t−1], D(f) ≡g, witnessed constructively by (lAntideriv p g)k :=
(k−1 mod p) · gk−1 mod p when p ∤k and 0 when p | k;
3. Cp(hp · tp−1) ≡h for every h ∈Fp[t, t−1], so Cp is surjective.
Proof. For (1), (Cp(Df))m = (Df)pm+p−1 = ((p(m + 1) mod p) · fp(m+1)) mod p = 0. For (2),
if Cp(g) ≡0, set f = lAntideriv p g.
At degree m: if p | (m + 1), write m + 1 = pq,
so m = p(q −1) + (p −1) and hence gm = (Cpg)q−1 = 0 = (Df)m; if p ∤(m + 1), then
(Df)m = ((m + 1) · fpInv p (m + 1) · gm) mod p = gm by Theorem 2.2(3). For (3), Cp(tp−1) ≡1,
so Theorem 3.1(2) gives Cp(hp · tp−1) ≡h · Cp(tp−1) ≡h.
We say f ∈Fp[t, t−1] has pole order at most N (HasPoleOrderLe f N) if fk = 0 for all
k < −N.
Theorem
3.3
(Residue
Invariance
and
One-Step
Pole-Order
Contraction). Lean
4:
lCartierIter_res_invariant, lCartier_pole_contraction.
For every prime p, f ∈Fp[t, t−1], and r, N ∈N:
1. Res0(Cr
p(f)) = Res0(f);
2. If HasPoleOrderLe f N, then HasPoleOrderLe (Cpf) Q where Q := ⌊(N +p−1)/p⌋= ⌈N/p⌉.
In particular, Q < N strictly whenever N ≥2, while Q = N for N ≤1.
Proof. For (1), p(−1) + (p −1) = −1 gives (Cpf)−1 = f−1; induction on r yields Res0(Cr
p(f)) =
Res0(f). For (2), writing N + p −1 = pQ + s with 0 ≤s ≤p −1 gives pQ ≥N. For any
m < −Q (so m ≤−Q −1), we have pm + (p −1) ≤−pQ −1 ≤−N −1 < −N, whence
(Cpf)m = fpm+p−1 = 0.
Theorem 3.4 (Finite-Step Simple-Pole Stabilization and Fixed-Point Rigidity). Lean 4:
lCartierIter_simple_pole_stabilization, lCartier_fixed_point_simple_pole.
For every prime p and f ∈Fp[t, t−1]:
1. If HasPoleOrderLe f N and N ≤pr, then Cr
p(f) has at most a simple pole (HasPoleOrderLe
(Cr
pf) 1) and (Cr
pf)−1 = Res0(f).
2. Every Cartier ﬁxed point Cp(f) ≡f satisﬁes HasPoleOrderLe f 1 (all poles of order ≥2
vanish identically).
Proof. For (1), induct on r. At r = 0, N ≤p0 = 1 gives HasPoleOrderLe f 1 directly. For
r + 1, if N ≤pr+1 = pr · p, then N + p −1 < (pr + 1)p, so Q = ⌊(N + p −1)/p⌋≤pr. Apply-
ing Theorem 3.3(2) and the inductive hypothesis to Cp(f) yields HasPoleOrderLe (Cr+1
p
f) 1
and (Cr+1
p
f)−1 = Res0(Cpf) = Res0(f).
For (2), any f has some ﬁnite pole order N =
max(0, −f.lo) ≤2N ≤pN; since CN
p (f) ≡f, Part (1) at r = N forces HasPoleOrderLe f
1.
4
Pillar 4: Arbitrary-Dimension d×d Matrices and Residue-Pin
Eigenvector Invariance
Let FpVec p d and FpMat p d denote Fd
p and Matd(Fp) with entries < p, and let LaurentVec
p d and LaurentMat p d denote Fp[t, t−1]d and Matd(Fp[t, t−1]).
A vector w ∈Fd
p satisﬁes
IsEigenvector p A λ w if (Aw)i ≡λwi (mod p) for all i ∈Fin d. The Cartier operator and
residue extraction act coordinatewise on Laurent vectors: (Cpv)i := Cp(vi), Res0(v)i := Res0(vi),
and [tk]v ∈Fd
p extracts the degree-k coeﬃcient vector.
5


--- Page 6 ---
Theorem
4.1
(d
×
d
Frobenius-Twisted
Cartier
Matrix
Projection).
Lean
4:
lCartier_matVec_projection.
For every prime p, dimension d ∈N, Laurent matrix A(t) ∈Matd(Fp[t, t−1]), and Laurent vector
v(t) ∈Fp[t, t−1]d, let A(p)(t)ij := (Aij(t))p. Then for every coordinate i ∈Fin d,
Cp
(A(p)(t) v(t)
)
i ≡
(A(t) Cp(v(t))
)
i.
Proof. By Fp-linearity of Cp over ﬁnite sums (lCartier_lSum) and Theorem 3.1(2) applied to
each entry,
Cp


d−1
∑
j=0
Aij(t)pvj(t)

≡
d−1
∑
j=0
Cp
(Aij(t)pvj(t)
) ≡
d−1
∑
j=0
Aij(t) Cp(vj(t)).
Theorem
4.2
(d
×
d
Residue-Pin
Eigenvector
Invariance).
Lean
4:
residue_pin_eigenvector_invariance.
Let p be prime, d ∈N, A ∈Matd(Fp) a constant matrix, λ ∈N, and v(t) ∈Fp[t, t−1]d. Suppose
the residual vector lies in the Cartier kernel:
∀i ∈Fin d,
Cp
((Av(t) −λv(t))i
) ≡0
(equivalently, by Theorem 3.2(2), Av(t) −λv(t) ≡D(w(t)) is an exact diﬀerential). Then:
1. For every iterate r ≥1 and every Laurent degree k ∈Z, the coeﬃcient vector [tk](Cr
pv) ∈Fd
p
is an exact eigenvector of A with eigenvalue λ: A · [tk](Cr
pv) = λ · [tk](Cr
pv).
2. The residue vector Res0(v) ∈Fd
p is an exact eigenvector of A: A · Res0(v) = λ · Res0(v).
Proof. Because A is constant, (Au)k = A · [tk]u at every degree k, so Cp(Au) ≡ACp(u) directly.
From Cp((Av −λv)i) ≡0, we obtain (ACp(v))i ≡Cp((Av)i) ≡Cp(λvi) ≡λCp(vi) at every
degree k (since two residues a, b ∈{0, . . . , p −1} with a −b ≡0 (mod p) are equal). Applying
Cp inductively propagates exact equality ACr
p(v) ≡λCr
p(v) to every r ≥1 and every degree
k ∈Z, proving (1).
Specializing (1) to r = 1 and k = −1 and using Res0(Cpv) = Res0(v)
(Theorem 3.3(1)) yields A · Res0(v) = λ · Res0(v), proving (2).
Theorem
4.3
(General d × d Laurent Pole-Cancellation Leading-Vector Pin). Lean 4:
laurent_pole_cancellation_leading_pin.
Let p be prime, d, L, M ∈N, A(t) ∈Matd(Fp[t, t−1]) with HasPoleOrderLe (Aij) L for all i, j,
and v(t) ∈Fp[t, t−1]d with HasPoleOrderLe (vj) M for all j. Deﬁne the leading polar coeﬃcient
matrix (A−L)ij := [t−L]Aij and leading vector (v−M)j := [t−M]vj. Then:
∀i ∈Fin d,
[t−(L+M)]
(A(t) v(t)
)
i =
(A−L v−M
)
i.
Consequently, if A(t)v(t) cancels the leading pole t−(L+M), then A−Lv−M = 0, i.e., v−M ∈
ker(A−L).
Proof. In the Cauchy convolution for (Aij · vj)−(L+M) = ∑
k(Aij)k(vj)−(L+M)−k mod p, any
term with k < −L vanishes by HasPoleOrderLe (Aij) L, while any term with k > −L satisﬁes
−(L + M) −k < −M and therefore vanishes by HasPoleOrderLe (vj) M. Only the single index
k = −L survives, giving (A−L)ij(v−M)j; summing over j ∈Fin d modulo p yields (A−Lv−M)i.
5
Pillar 5: Tight Super-Polynomial Crossover Inequality
Theorem
5.1
(Tight
Super-Polynomial
Crossover
and
Counterexample).
Lean
4:
superpoly_crossover_exact.
6


--- Page 7 ---
1. For all u, k ∈N satisfying u ≥k + 1,
(2u4)k < 2u5.
2. The hypothesis u ≥k + 1 is tight: at u = k = 1, (214)1 = 2 = 215.
Proof. For (1), u ≥k+1 ≥1 implies u4 > 0 and k < u, hence u4·k < u4·u = u5; monotonicity of
x 7→2x gives (2u4)k = 2u4k < 2u5. Part (2) holds by direct evaluation (2 = 2). Setting n := 2u4
gives log2 n = u4 and (log2 n)5/4 = u5 = ku4 + (u −k)u4 ≥k log2 n + u4, linking the discrete
inequality directly to the continuous super-polynomial separation 2(log2 n)5/4 > nk for every ﬁxed
degree k ∈N once log2 n ≥(k + 1)4.
6
Mechanization Audit, Zero-Float Veriﬁcation, and Red-Team
Suite
6.1
Complete 26-Theorem Lean 4.36.0 Axiom Ledger
lean/CartierLaurentV2.lean (2,115 lines, zero Mathlib imports) compiles cleanly under
Lean 4.36.0 with -DwarningAsError=true (exit code 0, zero warnings, zero sorry, zero
native_decide,
zero custom axioms).
Table 2 records the exact axiom footprint of
all 26 primary theorems audited by lean/AuditAxioms.lean:
**17** depend strictly on
{propext, Quot.sound} (purely constructive) and **9** add only standard Classical.choice.
Table
2:
Complete
26-theorem
Lean
4.36.0
axiom
audit
(AuditAxioms.lean,
-DwarningAsError=true).
#
Lean Theorem Symbol
Paper Ref.
Veriﬁed Axiom Footprint
1
isPrime_divisors
Thm. 2.1
{propext, Quot.sound}
2
isPrime_of_dvd_all
Thm. 2.1
{propext, Quot.sound}
3
prime_dvd_binom
Thm. 2.1
{propext, Quot.sound}
4
fp_freshman_dream
Thm. 2.2
{propext, Quot.sound}
5
fp_fermat_little
Thm. 2.2
{propext, Quot.sound}
6
fp_mul_inv_eq_one
Thm. 2.2
{propext, Quot.sound}
7
lMul_comm
Thm. 2.3
{propext, Quot.sound}
8
lMul_add
Thm. 2.3
{propext, Quot.sound}
9
lMul_assoc
Thm. 2.3
{propext, Quot.sound}
10
lPow_prime_eq_lFrob
Thm. 2.3
{propext, Classical.choice, Quot.sound}
11
lDeriv_leibniz
Thm. 2.4
{propext, Quot.sound}
12
lDeriv_ker_iff_frob
Thm. 2.4
{propext, Classical.choice, Quot.sound}
13
lRes_deriv_eq_zero
Thm. 2.4
{propext, Quot.sound}
14
lCartier_linear
Thm. 3.1
{propext, Quot.sound}
15
lCartier_projection
Thm. 3.1
{propext, Classical.choice, Quot.sound}
16
lCartier_deriv_eq_zero
Thm. 3.2
{propext, Quot.sound}
17
lCartier_ker_iff_im_deriv
Thm. 3.2
{propext, Quot.sound}
18
lCartier_surjective
Thm. 3.2
{propext, Classical.choice, Quot.sound}
19
lCartierIter_res_invariant
Thm. 3.3
{propext, Quot.sound}
20
lCartier_pole_contraction
Thm. 3.3
{propext, Quot.sound}
21
lCartierIter_simple_pole_stabilization
Thm. 3.4
{propext, Classical.choice, Quot.sound}
22
lCartier_fixed_point_simple_pole
Thm. 3.4
{propext, Classical.choice, Quot.sound}
23
lCartier_matVec_projection
Thm. 4.1
{propext, Classical.choice, Quot.sound}
24
residue_pin_eigenvector_invariance
Thm. 4.2
{propext, Quot.sound}
25
laurent_pole_cancellation_leading_pin
Thm. 4.3
{propext, Classical.choice, Quot.sound}
26
superpoly_crossover_exact
Thm. 5.1
{propext, Classical.choice, Quot.sound}
6.2
Zero-Float Computational Certiﬁcates and Red-Team Veriﬁcation
The companion pure-stdlib certiﬁer scripts/verify_cartier_v2.py self-audits its Python AST
(**4,327 AST nodes, 0 violations**: zero ﬂoats, zero / true-division operators, zero numeric
libraries) and generates verification_report.json:
7


--- Page 8 ---
1. Prime ﬁelds (p ∈{2, 3, 5, 7, 11, 13, 17, 23}): Exhaustive veriﬁcation of p |
(p
k
), Freshman’s
Dream across all p2 pairs (up to 529 pairs at p = 23), Fermat’s Little Theorem, and a·ap−2 ≡1
(mod p) for all p −1 units.
2. Cartier exact sequence and pole contraction from N = 100 (Table 3, Figure 1a):
Across p ∈{2, 3, 5, 7, 11, 13}, veriﬁes Cauchy ring laws, fp = f(p), Leibniz rule, Cp(fpg) =
fCp(g), constructive antiderivative D(lAntideriv(g)) = g, surjectivity, and full N = 100 →1
contraction trajectories with exact residue invariance.
3. d × d matrix Cartier projection and residue-pin eigenvectors (Table 4): Across
(d, p) ∈{(3, 5), (4, 7), (5, 11), (6, 13), (8, 17)}, constructs border-approximating Laurent vec-
tors v(t) with nonzero non-eigenvector residual at t−2 lying strictly in ker(Cp) = im(D),
veriﬁes ACp(v) = λCp(v), AC2
p(v) = λC2
p(v), and A Res0(v) = λ Res0(v) verbatim, veriﬁes
Cp(A(p)(t)v(t)) = A(t)Cp(v(t)), and veriﬁes multi-pole leading cancellation v−M ∈ker(A−L)
up to (L, M) = (4, 6) in Mat8(F17).
4. Super-polynomial crossover and 6/6 red-team suite (Figure 1b): Veriﬁes u5 −ku4 =
(k + 1)4 > 0 at u = k + 1 across k = 1, . . . , 12 (plus exact arbitrary-precision powers up to
23125 and boundary equality at u = k = 1). tests/test_redteam.py passes 6/6 adversarial
suites: AST tamper rejection, composite modulus p = 6 Fermat/inverse failure, lAntideriv
rejection of t−1, t−6 /∈ker(C5), failure of residue-pin when Av −λv /∈ker(C7), non-canceling
leading-pole and u = k = 1, 2 boundary checks, and live Lean 4.36.0 compilation plus strict
regex-parsed 26-theorem axiom validation (asserting the exact 17 constructive / 9 classical
split).
0
1
2
3
4
5
6
7
Cartier iterations r (Cr
p)
100
101
102
Pole-order bound Nr = ⌈Nr −1/p⌉ (log scale)
Simple-pole floor N = 1 (Res0 invariant across all r)
(a) Iterated Cartier Pole Contraction from N = 100 (Thms. 3.3, 3.4)
p = 2 (r = 7, pr = 128 ≥100)
p = 3 (r = 5, pr = 243 ≥100)
p = 5 (r = 3, pr = 125 ≥100)
p = 7 (r = 3, pr = 343 ≥100)
p = 11 (r = 2, pr = 121 ≥100)
p = 13 (r = 2, pr = 169 ≥100)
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
11
12
Polynomial degree k (evaluated at tight threshold u = k + 1)
101
102
103
104
105
Base-2 log exponent (log scale)
Tight at u = k = 1: 15 = 1 ⋅14
First strict gap (k = 1, u = 2): 32 > 16
(b) Exact Super-Polynomial Crossover 2u5 > (2u4)k (Thm. 5.1)
Super-polynomial exponent u5 = (k + 1)5
Polynomial exponent ku4 = k(k + 1)4
Certified strict margin u5 −ku4 = (k + 1)4 > 0
Figure 1:
Zero-ﬂoat computational veriﬁcation of Theorems 3.3, 3.4, and 5.1.
(a) Exact
iterated Cartier pole-order contraction trajectories Nr = ⌈Nr−1/p⌉from N = 100 across
p ∈{2, 3, 5, 7, 11, 13}, stabilizing at the simple-pole ﬂoor N = 1 once pr ≥100 while pre-
serving Res0(Cr
pf) = Res0(f). (b) Tight super-polynomial crossover 2u5 > (2u4)k evaluated at
u = k + 1 for k = 1, . . . , 12 with strict certiﬁed exponent margin (k + 1)4 and boundary equality
at u = k = 1.
Licensing, Provenance, and AI Assistance Disclosure
The manuscript text and ﬁgures are licensed under CC-BY-4.0; metadata and veriﬁcation JSON
data under CC0-1.0; and all Lean 4 proofs, Python scripts, and tests under the MIT License at
https://github.com/lluiseriksson/cartier-laurent-residue-certificates-v2 (release
v1.0.0). This work was produced with the assistance of Google Antigravity for Lean 4 proof
8


--- Page 9 ---
Table 3: Certiﬁed iterated Cartier pole-order contraction from N = 100 with exact residue
invariance.
p
r
pr
Res0(f)
Pole-order bound trajectory N0 →· · · →Nr
Actual pole trajectory
2
7
128
1
100 →50 →25 →13 →7 →4 →2 →1
100 →1 →· · · →1
3
5
243
2
100 →34 →12 →4 →2 →1
100 →34 →12 →1 →1 →1
5
3
125
4
100 →20 →4 →1
100 →1 →1 →1
7
3
343
6
100 →15 →3 →1
100 →8 →2 →1
11
2
121
10
100 →10 →1
100 →10 →1
13
2
169
12
100 →8 →1
100 →1 →1
Table 4: Veriﬁed d × d matrix Cartier projection, residue-pin eigenvectors, and leading-pole
cancellation.
d
p
λ
L
M
Av −λv ∈ker(Cp) = im(D)
Cp, C2
p, Res0 eigvecs
Cp(A(p)v) = ACp(v) & v−M ∈ker(A−L)
3
5
3
2
3
✓
✓
✓
4
7
3
3
4
✓
✓
✓
5
11
3
3
5
✓
✓
✓
6
13
3
4
5
✓
✓
✓
8
17
3
4
6
✓
✓
✓
engineering, zero-ﬂoat veriﬁcation scripting, and manuscript preparation; all mathematical claims
are independently machine-checked by Lean 4.36.0 and reproduced by the public continuous-
integration suite.
References
[1] P. Cartier, “Une nouvelle opération sur les formes diﬀérentielles,” Comptes Rendus de
l’Académie des Sciences, vol. 244, pp. 426–428, 1957.
[2] N. M. Katz, “Nilpotent connections and the monodromy theorem: applications of a result of
Turrittin,” Publications Mathématiques de l’IHÉS, vol. 39, pp. 175–232, 1970.
[3] L. de Moura and S. Ullrich, “The Lean 4 theorem prover and programming language,” in
CADE-28, LNCS vol. 12699, Springer, pp. 625–635, 2021.
9

