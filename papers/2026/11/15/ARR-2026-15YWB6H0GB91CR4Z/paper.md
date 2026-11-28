# Exact Hierarchical Karp-Arrhenius Spectrum, Cut-Balanced Dual Selection, and the Degeneracy-Acceleration Dichotomy for Entropic Optimal Transport

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-15YWB6H0GB91CR4Z v1 [Mathematics] 28 Nov 2026
Exact Hierarchical Karp–Arrhenius Spectrum,
Cut-Balanced Dual Selection, and the
Degeneracy–Acceleration Dichotomy for Entropic
Optimal Transport
Lluis Eriksson∗
28 November 2026
Abstract
How fast does the Sinkhorn–Knopp algorithm converge in the small-regularization limit
ε → 0+ of ﬁnite discrete entropic optimal transport, which canonical Kantorovich dual poten-
tial does entropic regularization select from a high-dimensional dual optimal face, and why
can classical Birkhoﬀ–Hilbert contraction bounds underestimate the true local convergence
rate by hundreds of orders of magnitude? We establish a complete spectral and tropical
theory resolving these questions across four main theorems:
1. Degeneracy–Acceleration Dichotomy and Exact Metastable Multiplicity (The-
orem 2.1): For any discrete transport problem (C, a, b) with entropic coupling Pε → P0
and Sinkhorn Jacobian Jε = D−1 a PεD−1 b P T ε , an exact bipartite Dirichlet-form identity
proves dim ker(I − J0) = c(G∗), the number of connected components of the maximum-
entropy optimal support graph G∗(C, a, b). Hence Jε has exactly c(G∗) − 1 metastable
eigenvalues converging to 1, and Sinkhorn achieves ε-independent geometric convergence
(ρloc(ε) → λ2(J0) < 1) if and only if G∗ is connected—which holds automatically for all
generic marginals (spanning-tree supports) and for connected degenerate optimal assign-
ments on the Birkhoﬀ polytope, whereas every unique optimal assignment on uniform
marginals (c = n) undergoes exponential Arrhenius slowing down.
2. Unique Cut-Balanced Tropical Potential and Canonical Dual Selection (The-
orem 3.1): For any n × n cost matrix C with unique optimal permutation π∗ and
shifted cost ˆCij = Ci,π∗ (j) − Ci,π∗ (i), we prove global uniqueness and O(n4) constructive
existence of the cut-balanced tropical potential f ∗ solving
min
i∈S, j /∈S
(ˆCij − f ∗ i + f ∗ j ) = min i /∈S, j∈S (ˆCij − f ∗ i + f ∗ j ) = Φ∗(S)
across all 2n −2 nontrivial cuts ∅̸= S ⊊ [n], via Hierarchical Karp Minimum-Cycle-Mean
Contraction yielding strictly increasing levels 0 < µ1 < ··· < µK and an ultrametric cut
spectrum Φ∗(S) = µℓ(S). Exact ﬂow conservation and the Laplace principle then prove
canonical selection fε → f ∗ as ε → 0+.
3. Exact Full Hierarchical Karp–Arrhenius Spectrum (Theorem 4.1): Using
Courant–Fischer min–max and spanning-tree Poincaré inequalities, we prove that all
n − 1 nontrivial gaps γr (ε) = 1 − λr (Jε) (2 ≤ r ≤ n) satisfy limε→0+ (−ε ln γr (ε)) = νr ,
the exact hierarchical Karp spectrum µK ≥···≥ µ1 with multiplicities cℓ−1 −cℓ, pinning
the Sinkhorn Arrhenius activation energy to E∗(C) = µK ( ˆC) = maxS Φ∗(S).
∗Independent researcher, AIRR.SCIENCE. Correspondence: editor@airr.science. Authored with AI assis-
tance (Google Antigravity) for proof exploration, Lean 4.36.0 formalization, exact rational and 420-digit Decimal
veriﬁcation, and manuscript drafting; evaluated by two distinct isolated frontier models under AIRR-FOUNDER-1.0.
1
```

---

## Page 2

```text
4. Exact Closed-Form Benchmarks and Spanning-Tree Rescue (Theorem 5.1):
On 1D quadratic transport Cij = (i − j)2, 1 − ρloc(ε) = 4(1 − cos(π/n))e−1/ε + O(e−2/ε),
giving an exponential-in-n2 separation over Franklin–Lorenz’s Birkhoﬀ–Hilbert bound
sech2((n − 1)2/(2ε)); on asymmetric L-cycles, 1 − ρloc(ε) = 4 sin2(π/L) p(1 − p) +
O(e−Meﬀ /ε) is controlled by the exact cycle mean ¯w; and shifting uniform marginals
by δ ∈ (0, 1/n) along a Monge spanning tree replaces e−1/ε Arrhenius freezing with a
uniform ε-independent spectral gap sandwich Θ(δ/n).
The algebraic and arbitrary-n uniqueness core (26 declarations: 18 public theorems, 4 public
deﬁnitions, 4 private helpers) is machine-checked in standalone Lean 4.36.0 (0 sorry, 0
grind, 0 custom axioms).
1 Introduction
Entropic optimal transport [3, 9, 8] regularizes the discrete Kantorovich linear program between
strictly positive probability vectors a ∈ ∆◦ m and b ∈ ∆◦ n with cost matrix C ∈ Rm×n via
Pε := arg min P ∈U (a,b)


⟨C, P ⟩ + ε
m∑
i=1
n∑
j=1
Pij
(
ln Pij − 1
)


 , ε > 0, (1)
where U (a, b) := {P ∈ Rm×n ≥0 : P 1n = a, P T 1m = b}. The unique minimizer takes the Gibbs–
Sinkhorn form (Pε)ij = exp
(
(fε,i + gε,j − Cij )/ε
)
, computed by alternating row and column
normalizations—the Sinkhorn–Knopp algorithm [10, 11].
Two classical convergence analyses dominate the literature, yet leave a fundamental gap as
ε → 0+:
• Global Birkhoﬀ–Hilbert contraction [5]: In the Hilbert projective metric, each full Sinkhorn
cycle contracts by at most ηB (ε) = tanh2( ∆□(C)/(4ε) ) , where ∆□(C) := maxi,i′,j,j′ (Cij +
Ci′j′ − Cij′ − Ci′j ) is the maximal cross-ratio. Thus 1 − ηB (ε) = sech2(∆□(C)/(4ε)) ∼
4e−∆□(C)/(2ε) always predicts catastrophic exponential slowing down governed by the worst
global cross-ratio.
• Local spectral rate [7]: Near the ﬁxed point (fε, gε), the linearized Sinkhorn map has Jacobian
Jε := D−1 a PεD−1 b P T ε (Da = diag(a), Db = diag(b)), whose subdominant eigenvalue ρloc(ε) :=
λ2(Jε) = σ2(D−1/2 a PεD−1/2 b )2 governs the exact asymptotic linear convergence rate.
Meanwhile, as ε → 0+, Cominetti and San Martín [2] (see also [12, 8]) established that Pε → P0,
the unique maximum-entropy optimal transport plan on the optimal face of U (a, b). Yet two
central questions remained open in exact form:
1. Exact small-ε spectral asymptotics: When does 1 − ρloc(ε) remain uniformly positive as ε →
0+, and when it decays exponentially, what exact combinatorial invariant of C governs the
Arrhenius activation energy E∗(C) := limε→0+ (−ε ln(1−ρloc(ε))) and the higher metastable
spectrum?
2. Canonical dual selection: When the unregularized Kantorovich LP dual has a high-dimensional
face of optimal potentials (e.g., an (n − 1)-dimensional polytope for any unique optimal as-
signment on the Birkhoﬀ polytope a = b = 1 n 1n), which exact canonical dual potential f ∗
does Sinkhorn select as ε → 0+?
We solve both problems completely. Section 2 proves the Degeneracy–Acceleration Di-
chotomy and exact metastable multiplicity c(G∗) − 1 (Theorem 2.1). Section 3 introduces
the cut-balanced tropical potential f ∗, proves its global uniqueness in four lines, constructs it
via Hierarchical Karp Minimum-Cycle-Mean Contraction [6, 1], and proves canonical selection
fε → f ∗ (Theorem 3.1). Section 4 determines the complete Arrhenius exponent spectrum of
2
```

---

## Page 3

```text
all n − 1 nontrivial eigenvalues of Jε via Courant–Fischer and spanning-tree Poincaré bounds
(Theorem 4.1). Section 5 derives three exact closed-form families exhibiting O(n2)-exponent
Birkhoﬀ separation, asymmetric cycle-mean scaling, and Monge spanning-tree acceleration (The-
orem 5.1), and Section 6 reports our exact Q and 420-digit Decimal veriﬁcation suite alongside
the standalone Lean 4.36.0 artifact manifest.
2 Degeneracy–Acceleration Dichotomy and Metastable Multi-
plicity
For any P ∈ U (a, b) (a ∈ ∆◦ m, b ∈ ∆◦ n), deﬁne the normalized coupling S(P ) := D−1/2 a P D−1/2 b
and the row-stochastic Sinkhorn Jacobian
J(P ) := D−1 a P D−1 b P T = D−1/2 a ( S(P )S(P )T ) D1/2 a .
Because S(P )S(P )T is symmetric positive semideﬁnite with top eigenpair (1, √a), J(P ) has
real eigenvalues 1 = λ1(J(P )) ≥ λ2(J(P )) ≥ ··· ≥ λm(J(P )) ≥ 0, and J(P ) is reversible
with respect to a. Write Jε := J(Pε), J0 := J(P0), and ρloc(ε) := λ2(Jε) = σ2(S(Pε))2. Let
G∗(C, a, b) = (U ⊔ V, E∗) denote the bipartite support graph of the maximum-entropy optimal
plan P0 = limε→0+ Pε, where U = [m], V = [n], and (i, j) ∈ E∗ ⇐⇒ (P0)ij > 0, and let c(G∗)
be its number of connected components.
Theorem 2.1 (Degeneracy–Acceleration Dichotomy and Exact Metastable Multiplicity). Let
(C, a, b) be any ﬁnite discrete optimal transport problem with a ∈ ∆◦ m, b ∈ ∆◦ n.
(a) Exact Bipartite Dirichlet Form and Metastable Multiplicity: For every P ∈ U (a, b)
and every x ∈ Rm, setting y := D−1 b P T x ∈ Rn,
xT Da ( I − J(P ) ) x = m∑
i=1
n∑
j=1
Pij (xi − yj )2 = 1 2 n∑ j=1 1 bj m∑ i,i′=1 Pij Pi′j (xi − xi′ )2. (2)
Consequently dim ker(I − J0) = c(G∗), spanned by the U -component indicator vectors
of G∗(C, a, b). As ε → 0+, Jε has exactly c(G∗) − 1 nontrivial metastable eigenvalues
λ2(Jε), . . . , λc(G∗)(Jε) → 1, while λc(G∗)+1(Jε) → λc(G∗)+1(J0) < 1 (whenever c(G∗) < m).
(b) Degeneracy–Acceleration Dichotomy: Sinkhorn achieves ε-independent uniform local
geometric convergence (limε→0+ ρloc(ε) = λ2(J0) < 1) if and only if c(G∗) = 1 (G∗ is
connected). In particular:
(i) For every generic marginal pair (a, b) (no proper nonempty S ⊊ [m], T ⊊ [n] satisfy∑
i∈S ai = ∑ j∈T bj ), c(G∗) = 1 automatically and Sinkhorn converges at a uniform
ε-independent local rate λ2(J0) < 1.
(ii) On the Birkhoﬀ polytope (m = n ≥ 2, a = b = 1 n 1n), every unique optimal assignment
has c(G∗) = n ≥ 2 and suﬀers critical slowing down (ρloc(ε) → 1), whereas any de-
generate optimal face whose optimal-matching union is connected yields c(G∗) = 1 and
uniform convergence ρloc(ε) → λ2(J0) < 1.
(c) Exact 2 × 2 Birkhoﬀ Sharpness vs. Connected Cycle Acceleration: For m = n = 2,
a = b = ( 1 2 , 1 2 ) with cross-ratio ∆ = |C12 +C21 −C11 −C22|, ρloc(ε) = tanh2(∆/(4ε)) = ηB (ε)
identically for all ε > 0. By contrast, for n ≥ 3 with connected 2-regular cycle support
E∗ = {(i, i), (i, i + 1 mod n)} (cost 0 on E∗, cost M > 0 oﬀ E∗), ρloc(ε) → cos2(π/n) < 1
uniformly as ε → 0+, whereas Birkhoﬀ’s bound collapses as 1 − ηB (ε) = sech2(M/(2ε)) ∼
4e−M/ε (for n ≥ 4).
3
```

---

## Page 4

```text
Proof. Part (a). Expanding the middle expression of (2) using ∑ j Pij = ai and ∑ i Pij xi = bj yj
gives
∑
i,j
Pij (xi − yj )2 = ∑
i
aix2 i − 2 ∑
j
bj y2 j + ∑
j
bj y2 j = xT Dax − yT Dby = xT Da ( I − J(P ) ) x.
The rightmost expression follows from the elementary variance identity ∑ i pi(xi−¯x)2 = 1 2bj ∑ i,i′ pipi′ (xi−
xi′ )2 with pi = Pij and ¯x = yj (certiﬁed in cleared-denominator form in Lean 4.36.0; see Sec-
tion 6).
Applying (2) at P = P0, we have x ∈ ker(I − J0) if and only if xT Da(I − J0)x = 0, which
holds if and only if xi = yj for every edge (i, j) ∈ E∗. Hence x must be constant on the
U -part of every connected component of G∗. Because ai > 0 and bj > 0, every vertex in U
and V has degree ≥ 1 in G∗, so every connected component meets both U and V . Conversely,
assigning any constant cr to both Ur and Vr satisﬁes xi = yj = cr on every edge of E∗,
proving dim ker(I − J0) = c(G∗). Since Pε → P0 [2], S(Pε)S(Pε)T → S(P0)S(P0)T entrywise;
continuity of eigenvalues of symmetric matrices yields λr(Jε) → 1 for 1 ≤ r ≤ c(G∗) and
λc+1(Jε) → λc+1(J0) < 1.
Part (b). The equivalence limε→0+ ρloc(ε) < 1 ⇐⇒ c(G∗) = 1 follows immediately from
Part (a). For (i), every extreme point of the transportation polytope U (a, b) has acyclic support;
under the generic subset-sum condition, no proper union of components can balance its a-mass
against its b-mass, so every extreme point has a connected spanning-tree support (m + n − 1
edges). Because P0 lies in the relative interior of the optimal face, supp(P0) contains the
support of at least one optimal extreme point, forcing c(G∗) = 1. For (ii), on Bn a unique
optimal permutation matrix has n disjoint edges (c = n ≥ 2), while any optimal face whose
optimal permutations have connected union has P0 strictly positive on that union (by maximum
entropy), hence c(G∗) = 1.
Part (c). For n = 2, a = b = ( 1 2 , 1 2 ), shifting rows and columns reduces C to
(
0 ∆/2
∆/2 0
)
(up to column swap), whose unique symmetric Sinkhorn solution is Pε = 1 2(1+t)
(
1 t
t 1
)
with
t = e−∆/(2ε). Its normalized coupling S(Pε) = 2Pε has singular values 1 and 1−t 1+t = tanh( ∆ 4ε ),
so ρloc(ε) = tanh2( ∆ 4ε ) = ηB (ε) (Lean: sinkhorn_2x2_birkhoff_sharpness). On the connected
2-regular cycle E∗ = {(i, i), (i, i + 1 mod n)}, symmetry forces P0 = 1 2n (I + S) (where S is
the cyclic shift), so S(P0) = 1 2 (I + S) has singular values | 1 2 (1 + e2πik/n)| = | cos(πk/n)| and
λ2(J0) = cos2(π/n). For n ≥ 4, the entries (0, 2), (2, 0) have cost M while (0, 0), (2, 2) have cost
0, giving ∆□(C) = 2M and 1 − ηB (ε) = 1 − tanh2(M/(2ε)) = sech2(M/(2ε)).
3 Cut-Balanced Tropical Potential and Canonical Dual Selec-
tion
We now resolve the unique-assignment Birkhoﬀ regime (m = n ≥ 2, a = b = 1 n 1n) where
C ∈ Rn×n admits a unique optimal permutation π∗. Permuting columns by π∗ and subtracting
the row constant Ci,π∗(i) from row i leaves Pε and Jε identically invariant and yields the canonical
shifted cost matrix
ˆCij := Ci,π∗(j) − Ci,π∗(i) (1 ≤ i, j ≤ n). (3)
Here ˆCii = 0, and because π∗ is the unique optimal permutation, every nontrivial directed
cycle γ = (i0 → i1 →···→ iL = i0) (L ≥ 2, distinct i0, . . . , iL−1) has strictly positive weight
w(γ) := ∑L−1 r=0 ˆCir ,ir+1 > 0 (replacing π∗ along γ produces a strictly suboptimal permutation).
4
```

---

## Page 5

```text
Figure 1: Degeneracy–Acceleration Dichotomy and Monge spanning-tree rescue
(Theorems 2.1 and 5.1). (a) On n = 6 uniform marginals, a connected 2-regular degen-
erate optimal support (c = 1) converges uniformly at rate 1 − ρloc(ε) → sin2(π/6) = 1/4, while
a unique optimal matching (c = 6) decays exponentially as Θ(e−1/ε) and Birkhoﬀ’s bound col-
lapses as sech2(1/ε). (b) Perturbing uniform marginals on 1D quadratic transport Cij = (i − j)2
by δ ∈{0.02, 0.005, 0.001} creates a spanning-tree optimal support (c = 1), lifting 1 − ρloc(ε)
from e−1/ε Arrhenius freezing to exact uniform plateaus inside the analytic sandwich of Theo-
rem 5.1(c) (shaded bands).
For any potential f ∈ Rn, denote the reduced cost ¯Cij (f ) := ˆCij − fi + fj . Every optimal
Kantorovich dual potential on the unique-assignment face has the form (f, −f ) with ¯Cij (f ) ≥ 0
for all i, j—an (n − 1)-dimensional convex polytope. Which unique point f ∗ inside this dual
polytope does entropic regularization select?
Deﬁnition 3.1 (Hierarchical Karp Contraction). Initialize level ℓ = 0, potential f (0) = 0 ∈ Rn,
and singleton supernodes C0 = {{1}, . . . , {n}} (c0 = n). While |Cℓ| > 1, increment ℓ ← ℓ + 1
and let m = |Cℓ−1|:
1. Form the inter-cluster reduced-cost matrix W (ℓ−1) ∈ Rm×m with diagonal +∞ and oﬀ-
diagonal entries
W (ℓ−1) ab := min u∈Ua, v∈Ub ¯Cuv ( f (ℓ−1)) (a ̸= b, Ua, Ub ∈Cℓ−1).
2. Compute Karp’s minimum cycle mean [6] µℓ := minγ 1 |γ| ∑ (a,b)∈γ W (ℓ−1) ab over all directed
cycles γ in ([m], W (ℓ−1)), and compute a shortest-path potential ∆(ℓ) ∈ Rm on the shifted
graph W (ℓ−1) − µℓ satisfying W (ℓ−1) ab − ∆(ℓ) a + ∆(ℓ) b ≥ µℓ for all a ̸= b.
3. Update f (ℓ) u := f (ℓ−1) u +∆(ℓ) a for each u ∈ Ua, and deﬁne Cℓ by merging the strongly connected
components (SCCs) of the tight subgraph Eℓ := {(a, b) : a ̸= b, W (ℓ−1) ab − ∆(ℓ) a + ∆(ℓ) b = µℓ}.
Let K ≤ n − 1 be the terminating level (cK = |CK | = 1), with cluster counts n = c0 > c1 >
··· > cK = 1 and ﬁnal potential f ∗ := f (K) − f (K) 1 1n.
Theorem 3.1 (Unique Cut-Balanced Tropical Potential and Canonical Dual Selection). Let
ˆC ∈ Rn×n (n ≥ 2) satisfy ˆCii = 0 and w(γ) > 0 for every nontrivial directed cycle γ.
(a) Existence, Global Uniqueness, and Ultrametric Cut Spectrum: There exists a
unique (up to an additive constant R1n) potential f ∗ ∈ Rn satisfying the tropical cut-balance
5
```

---

## Page 6

```text
equations
min
i∈S, j /∈S
(ˆCij − f ∗ i + f ∗ j ) = min i /∈S, j∈S (ˆCij − f ∗ i + f ∗ j ) =: Φ∗(S) > 0 (4)
for every nontrivial cut ∅ ̸= S ⊊ [n]. Moreover, Hierarchical Karp Contraction (Def-
inition 3.1) constructs f ∗ in O(n4) arithmetic operations with strictly increasing levels
0 < µ1 < µ2 < ··· < µK , and every cut S has exact ultrametric barrier Φ∗(S) = µℓ(S),
where ℓ(S) ∈{1, . . . , K} is the unique level at which S is a union of Cℓ−1-supernodes yet
splits at least one Cℓ-supernode.
(b) Canonical Entropic Dual Selection: Let (fε, gε) be the Sinkhorn dual potentials for
( ˆC, 1 n 1n, 1 n 1n) normalized by fε,1 = 0. Then as ε → 0+,
lim
ε→0+
fε = f ∗, lim ε→0+ gε = −f ∗. (5)
Proof. Part (a): Uniqueness. Suppose f, ˜f ∈ Rn both satisfy (4), and set d := f − ˜f . If d is
not constant, let S := arg maxi∈[n] di, so ∅̸= S ⊊ [n]. For every i ∈ S and j /∈ S, di > dj , hence
¯Cij (f ) = ¯Cij ( ˜f ) − (di − dj ) < ¯Cij ( ˜f ), ¯Cji(f ) = ¯Cji( ˜f ) + (di − dj ) > ¯Cji( ˜f ).
Taking minima over the ﬁnite nonempty set S × Sc preserves strict inequality:
min
i∈S, j /∈S
¯Cij (f ) < min i∈S, j /∈S ¯Cij ( ˜f ) = min i /∈S, j∈S ¯Cij ( ˜f ) < min i /∈S, j∈S ¯Cij (f ),
contradicting (4) for f (machine-checked for arbitrary ﬁnite n in Lean 4.36.0; see Section 6).
Thus d is constant.
Part (a): Existence, Strict Monotonicity, and Ultrametric Structure. Since every nontrivial
cycle has w(γ) > 0, µ1 > 0. By standard shortest-path duality on W (ℓ−1) − µℓ (which has no
negative cycles and at least one zero-weight cycle), setting ∆(ℓ) b := − mina D(ℓ) ab (where D(ℓ) is
the all-pairs shortest-path matrix of W (ℓ−1) − µℓ) satisﬁes W (ℓ−1) ab − ∆(ℓ) a + ∆(ℓ) b ≥ µℓ everywhere
with equality on every edge of every minimum-mean cycle. Since every minimum-mean cycle
has length ≥ 2, at least one SCC of Eℓ has size ≥ 2, so cℓ < cℓ−1 strictly and the algorithm
terminates in K ≤ n − 1 steps (each step costing O(n3) via Karp + Floyd–Warshall, total
O(n4)).
We prove by induction on ℓ two invariants: (I1) for every (u, v) connecting two distinct
Cℓ-supernodes, ¯Cuv(f (ℓ)) ≥ µℓ, and if ℓ < K then µℓ+1 > µℓ; (I2) for every (u, v) internal
to a Cℓ-supernode, ¯Cuv(f (t)) = ¯Cuv(f (ℓ)) for all t ≥ ℓ. Invariant (I2) is immediate because
subsequent shifts ∆(t) (t > ℓ) are constant on every Cℓ-supernode. For (I1), at level ℓ every
inter-Cℓ−1 edge (u, v) satisﬁes ¯Cuv(f (ℓ)) ≥ W (ℓ−1) ab − ∆(ℓ) a + ∆(ℓ) b ≥ µℓ. In the next contracted
graph ([cℓ], W (ℓ)), every entry satisﬁes W (ℓ) AB ≥ µℓ; if a nontrivial cycle γ in ([cℓ], W (ℓ)) had mean
equal to µℓ, every edge of γ would have weight µℓ, contradicting that distinct Cℓ-supernodes
are maximal SCCs of Eℓ (Lean: karp_contracted_cycle_strict_increase). Hence µℓ+1 > µℓ,
proving 0 < µ1 < ··· < µK .
Now ﬁx any nontrivial cut ∅̸= S ⊊ [n] and let ℓ = ℓ(S) be the unique level at which S
is a union of Cℓ−1-supernodes yet splits at least one Cℓ-supernode V ∈Cℓ. Every edge (u, v)
crossing S connects distinct Cℓ−1-supernodes; at level ℓ it has reduced cost ≥ µℓ, and at every
subsequent level t > ℓ until u and v lie in the same supernode it has reduced cost ≥ µt > µℓ,
while once merged its reduced cost freezes by (I2). Thus ¯Cuv(f ∗) ≥ µℓ for all edges crossing S
in either direction. Conversely, because V is a strongly connected component of tight µℓ-edges
(frozen by (I2)) and S splits V , there exists at least one tight edge of reduced cost µℓ from V ∩ S
to V ∩ Sc and at least one from V ∩ Sc to V ∩ S (Lean: hierarchical_cut_balance_at_level).
Hence minS→Sc ¯C(f ∗) = µℓ = minSc→S ¯C(f ∗).
6
```

---

## Page 7

```text
Part (b). Because Pε → 1 n I, we have (Pε)ii = 1 n (1 − o(1)), hence fε,i + gε,i = ε ln(Pε)ii =
ε ln(1/n) + o(ε) → 0 and gε,i = −fε,i + o(1) for every i. Moreover, (Pε)ij ≤ 1 n implies
fε,i − fε,j = ˆCij + ε ln (Pε)ij (Pε)jj + o(1) ≤ ˆCij + o(1) (∀ i, j).
With fε,1 = 0, {fε}ε∈(0,1] is uniformly bounded in Rn. Let ˜f = limm→∞ fεm be any subsequential
limit (so limm→∞ gεm = − ˜f ). For every nontrivial cut ∅̸= S ⊊ [n], exact row- and column-sum
conservation of Pε ∈ U ( 1 n 1n, 1 n 1n) yields
∑
i∈S, j /∈S
exp
(
fεm,i + gεm,j − ˆCij
εm
)
=
∑
i /∈S, j∈S
exp
(
fεm,i + gεm,j − ˆCij
εm
)
.
Applying −εm ln(·) to both sides and letting m →∞, the Laplace principle yields
min
i∈S, j /∈S
(ˆCij − ˜fi + ˜fj ) = min i /∈S, j∈S (ˆCij − ˜fi + ˜fj ) (∀∅̸= S ⊊ [n]).
By Part (a) and ˜f1 = 0 = f ∗ 1 , we conclude ˜f = f ∗ for every subsequential limit, proving (5).
4 Exact Full Hierarchical Karp–Arrhenius Spectrum
Let 0 < µ1 < µ2 < ··· < µK be the hierarchical Karp levels of ˆC with cluster counts n =
c0 > c1 > ··· > cK = 1 and level multiplicities mℓ := cℓ−1 − cℓ (∑K ℓ=1 mℓ = n − 1). List the
hierarchical Karp spectrum in non-increasing order with multiplicities as
ν2 ≥ ν3 ≥ ··· ≥ νn > 0, νr := µℓ for cℓ + 1 ≤ r ≤ cℓ−1.
Let 0 = γ1(ε) < γ2(ε) ≤ γ3(ε) ≤···≤ γn(ε) be the eigenvalues of the Sinkhorn gap operator
Lε := I − Jε = I − n2PεP T ε , so γr(ε) = 1 − λr(Jε) and γ2(ε) = 1 − ρloc(ε).
Theorem 4.1 (Exact Full Hierarchical Karp–Arrhenius Spectrum). For every cost matrix C ∈
Rn×n (n ≥ 2) with unique optimal permutation π∗ and uniform marginals a = b = 1 n 1n, every
nontrivial eigenvalue gap γr(ε) = 1 − λr(Jε) (2 ≤ r ≤ n) satisﬁes
lim
ε→0+
(
−ε ln γr(ε)
)
= νr. (6)
In particular, the exact Sinkhorn Arrhenius activation energy equals the top hierarchical Karp
level and maximum tropical cut barrier:
E∗(C) := lim
ε→0+
(
−ε ln
(
1 − ρloc(ε)
))
= µK ( ˆC) = max ∅̸=S⊊[n] Φ∗(S). (7)
Proof. Since Lε = I − n2PεP T ε is a symmetric graph Laplacian with edge weights Wij (ε) :=
n2(PεP T ε )ij = n2 ∑n k=1(Pε)ik(Pε)jk, its quadratic form is
xT Lεx = 1 2 n∑ i,j=1 Wij (ε)(xi − xj )2 (x ∈ Rn).
By Theorem 3.1(b), (Pε)ij = exp
(
−( ¯Cij (f ∗)+o(1))/ε ) uniformly over all i, j ∈ [n], with (Pε)ii =
1
n (1 − o(1)). Fix any level ℓ ∈{1, . . . , K}, and let Vt ⊂ Rn (0 ≤ t ≤ K) be the ct-dimensional
subspace of vectors constant on every Ct-supernode.
Upper bound on γr(ε) for r ≤ cℓ−1. Let x ∈Vℓ−1 with ∥x∥2 = 1. Whenever i, j belong to the
same Cℓ−1-supernode, xi − xj = 0. Whenever i ∈ Ua and j ∈ Ub lie in distinct Cℓ−1-supernodes
7
```

---

## Page 8

```text
(a ̸= b), for every index k ∈ [n] either k /∈ Ua or k /∈ Ub; by invariant (I1) of Theorem 3.1, any
edge leaving a Cℓ−1-supernode has reduced cost ≥ µℓ. Since every entry satisﬁes (Pε)rs ≤ 1 n , each
term (Pε)ik(Pε)jk is bounded by 1 n exp(−(µℓ − o(1))/ε) (Lean: cross_cluster_product_bound),
giving Wij (ε) ≤ n2 exp(−(µℓ − o(1))/ε). Using (xi − xj )2 ≤ 2(x2 i + x2 j ),
xT Lεx ≤ 1 2 n∑ i,j=1 2(x2 i + x2 j ) n2 exp ( − µℓ − o(1) ε ) = 2n3 exp ( − µℓ − o(1) ε ) .
By the Courant–Fischer min–max theorem applied to the cℓ−1-dimensional subspace Vℓ−1,
γcℓ−1 (ε) ≤ maxx∈Vℓ−1, ∥x∥2=1 xT Lεx ≤ 2n3 exp(−(µℓ − o(1))/ε). Taking −ε ln(·) yields
lim inf
ε→0+
(
−ε ln γr(ε)
)
≥ µℓ (∀ r ≤ cℓ−1). (8)
Lower bound on γr(ε) for r ≥ cℓ + 1. Consider the (n − cℓ)-dimensional subspace Wℓ :=
V ⊥ ℓ ⊂ Rn of vectors with zero sum on each Cℓ-supernode V1, . . . , Vcℓ . By Deﬁnition 3.1, each Va
is strongly connected by edges of reduced cost ≤ µℓ, so its underlying undirected graph admits
a spanning tree Ta whose edges {i, j}∈ Ta satisfy min( ¯Cij (f ∗), ¯Cji(f ∗)) ≤ µℓ. For every edge
{i, j}∈ Ta, retaining only k ∈{i, j} in Wij (ε) yields
Wij (ε) ≥ n2( (Pε)ii(Pε)ji + (Pε)ij (Pε)jj ) ≥ exp ( − µℓ + o(1) ε ) .
For every x ∈Wℓ, restricting x to each Va with |Va|≥ 2 gives a zero-mean vector on the tree
Ta; by Fiedler’s path-graph minimum [4], the unweighted tree Laplacian satisﬁes λ2(L(Ta)) ≥
2(1−cos(π/|Va|)) ≥ 4/n2. Summing over all a = 1, . . . , cℓ (with each undirected edge {i, j}∈ Ta
counted twice in 1 2 ∑ i,j ),
xT Lεx ≥
cℓ∑
a=1
∑
{i,j}∈Ta
Wij (ε)(xi − xj )2 ≥ 4 n2 exp ( − µℓ + o(1) ε ) ∥x∥2 2.
By the Courant–Fischer max–min theorem on the (n − cℓ)-dimensional subspace Wℓ, γcℓ+1(ε) ≥ 4
n2 exp(−(µℓ + o(1))/ε), and taking −ε ln(·) gives
lim sup
ε→0+
(
−ε ln γr(ε)
)
≤ µℓ (∀ r ≥ cℓ + 1). (9)
Combining (8) and (9) for every r ∈{cℓ + 1, . . . , cℓ−1} proves (6), and setting r = 2 (ℓ = K)
yields (7).
5 Exact Benchmarks, Birkhoﬀ Separation, and Spanning-Tree
Rescue
We now specialize Theorems 2.1–4.1 to three explicit families admitting exact closed-form spec-
tral laws.
Theorem 5.1 (Exact Benchmarks: 1D Quadratic, L-Cycles, and Spanning-Tree Rescue).
(a) 1D Quadratic Optimal Transport and Exponential-in-n2 Birkhoﬀ Separation:
Let Cij = (i − j)2 on {0, . . . , n − 1} (n ≥ 3) with uniform marginals a = b = 1 n 1n. Then
Hierarchical Karp terminates in K = 1 level with µ1 = 1, f ∗ = 0, and the exact Sinkhorn
gap satisﬁes
1 − ρloc(ε) = 4
(
1 − cos(π/n)
)
e−1/ε + O ( e−2/ε) (ε → 0+), (10)
whereas ∆□(C) = 2(n − 1)2 yields Birkhoﬀ bound 1 − ηB (ε) = sech2( (n−1)2 2ε ) ∼ 4e−(n−1)2/ε,
producing an exponential-in-n2 separation ratio 1−ρloc(ε) 1−ηB (ε) ∼ (1 − cos(π/n)) en(n−2)/ε.
8
```

---

## Page 9

```text
Figure 2: Full Hierarchical Karp–Arrhenius spectrum and canonical dual selection
(Theorems 3.1 and 4.1). (a) On the exact rational 5 × 5 benchmark matrix Cbench with
levels µ1 = 3/2 (mult. 2), µ2 = 5/2 (mult. 1), and µ3 = 4 (mult. 1), all four nontrivial Sinkhorn
exponents −ε ln γr(ε) (solved via 420-digit Decimal Newton down to ε = 0.005) converge to the
exact hierarchical Karp spectrum. (b) Exponential convergence ∥fε − f ∗∥∞ → 0 to the unique
cut-balanced tropical potential across Cbench and three random asymmetric 5 × 5 instances.
(b) Exact Asymmetric L-Cycle Law: Let L ≥ 2 and deﬁne Cii = 0, Ci,(i+1) mod L = wi > 0,
and Cij = M oﬀ {I ∪S} with cycle mean ¯w := 1 L ∑L−1 i=0 wi and unique cut-balanced potential
f ∗ k = k ¯w −∑k−1 r=0 wr. Whenever Meﬀ := minoﬀ-cycle(M − f ∗ i + f ∗ j ) > ¯w, setting p := e− ¯w/ε 1+e− ¯w/ε ,
1 − ρloc(ε) = 4 sin2
( π
L
)
p(1 − p) + O
(
e−Meﬀ /ε) . (11)
(c) Monge Spanning-Tree Marginal-Perturbation Rescue: On Cij = (i − j)2 (n ≥ 2),
perturb the uniform source marginal by δ ∈ (0, 1 n ) via a(δ) := ( 1 n + δ, 1 n , . . . , 1 n , 1 n − δ) with
b = 1 n 1n. Then the unique optimal plan P0(δ) is supported on the connected spanning tree
E∗ = {(i, i)}n−1 i=0 ∪{(i, i + 1)}n−2 i=0 (c(G∗) = 1), and the uniform ε → 0+ Sinkhorn spectral
gap 1 − λ2(J0(δ)) obeys the exact closed-form sandwich
2
(
1 − cos(π/n)
)
nδ(1 − nδ)
1 + nδ ≤ 1 − λ2
(
J0(δ)
)
≤ 2
(
1 − cos(π/n)
)
nδ(1 − nδ)
1 − 8δ2 cos2( π 2n ) , (12)
converting e−1/ε Arrhenius freezing into Θ(δ/n) uniform convergence independent of ε.
Proof. Part (a). Every nearest-neighbor 2-cycle (i → i + 1 → i) has weight 1 + 1 = 2 (mean
1), while every pair |i − j|≥ 2 has Cij ≥ 4 > 1, so K = 1, µ1 = 1, and f ∗ = 0 by symmetry.
From Pε ∈ U ( 1 n 1n, 1 n 1n), (Pε)i,i+1 = (Pε)i+1,i = 1 n (e−1/ε + O(e−2/ε)), (Pε)ii = 1 n (1 − O(e−1/ε)),
and (Pε)ij = O(e−4/ε) for |i − j| ≥ 2. Substituting into Wij (ε) = n2 ∑ k(Pε)ik(Pε)jk gives
Wi,i+1(ε) = 2e−1/ε + O(e−2/ε) and Wij (ε) = O(e−2/ε) for |i − j| ≥ 2. Because Lε1n = 0,
Lε = 2e−1/εL(Pn) + O(e−2/ε) in operator norm, where L(Pn) is the path-graph Laplacian
(λ2(L(Pn)) = 2(1 − cos(π/n)) [4]). Weyl’s perturbation inequality gives (10). Since Cij =
(i − j)2 satisﬁes the exact cross-ratio identity Cij′ + Ci′j − Cij − Ci′j′ = 2(i′ − i)(j′ − j) (Lean:
quadratic_monge_cross_ratio_exact), ∆□(C) = 2(n − 1)2, and the excess exponent is (n − 1)2 −
1 = n(n − 2) > 0 for n ≥ 3 (Lean: birkhoff_quadratic_exponent_separation).
Part (b). Shifting by f ∗ k = k ¯w −∑k−1 r=0 wr makes every cycle edge satisfy ¯Ci,(i+1) mod L(f ∗) =
¯w (Lean: asymmetric_3cycle_exact_balance). For the pure cycle support (M = +∞), symmetry
9
```

---

## Page 10

```text
forces the circulant plan P (0) ε = 1 L ((1 − p)I + pS) with p = e− ¯w/ε 1+e− ¯w/ε . Its normalized singular
values are |1 − p + pe2πik/L|, so
1−σ2 2 = 1− ( (1−p)2+p2+2p(1−p) cos(2π/L) ) = 2p(1−p) ( 1−cos(2π/L) ) = 4 sin2(π/L) p(1−p)
(Lean: circulant_L_cycle_gap_identity). Including oﬀ-cycle entries perturbs Pε and Lε by
O(e−Meﬀ /ε), establishing (11).
Part (c). Deﬁne the dual potentials ˜fi := −i and ˜gj := j; then Cij − ˜fi−˜gj = (i−j)(i−j+1) ≥
0 for all i, j ∈ Z, vanishing precisely on E∗ = {(i, i)}∪{(i, i+1)} and taking value ≥ 2 elsewhere.
Assigning (P0)00 = 1 n , (P0)ii = 1 n − δ (i ≥ 1), and (P0)i,i+1 = δ (0 ≤ i ≤ n − 2) gives the unique
feasible plan in U (a(δ), b) supported on E∗, hence the unique optimal plan by complementary
slackness. Because (P0)i,i+1(P0)i+1,i+1 = δ( 1 n − δ) is constant across all n − 1 path edges (Lean:
monge_spanning_tree_marginal_and_conductance), the Dirichlet form (2) reduces identically to
xT Da(δ) ( I − J0(δ) ) x = δ(1 − nδ) n−2∑
i=0
(xi − xi+1)2 = δ(1 − nδ) xT L(Pn)x.
For the lower bound, any nonzero x ⊥Da(δ) 1n satisﬁes xT Da(δ)x = minc∈R(x − c1n)T Da(δ)(x −
c1n) ≤ ˜xT Da(δ) ˜x ≤ 1+nδ n ∥˜x∥2 2, where ˜x := x − ¯x1n ⊥ 1n has ˜xT L(Pn)˜x = xT L(Pn)x ≥ 2(1 −
cos(π/n))∥˜x∥2 2, yielding the left-hand side of (12). For the upper bound, take the antisymmetric
Fiedler eigenvector vk := cos
( π(2k+1)
2n
)
(0 ≤ k ≤ n − 1) of L(Pn) (∥v∥2 2 = n 2 , vn−1 = −v0 =
− cos( π 2n )) and project x := v − c1n with c = vT a(δ) = 2δ cos( π 2n ). Because v2 0 − v2 n−1 = 0, the
linear δ-term in vT Da(δ)v cancels identically (Lean: fiedler_antisymmetric_cancellation):
xT Da(δ)x = 1 n ∥v∥2 2 + δ(v2 0 − v2 n−1) − c2 = 1 2 − 4δ2 cos2
( π
2n
)
> 0
(since 8δ2 < 8/n2 ≤ 2 and for n = 2, 8δ2 cos2(π/4) = 4δ2 < 1). Dividing xT Da(δ)(I −
J0(δ))x = δ(1 − nδ) n(1 − cos(π/n)) by xT Da(δ)x yields the right-hand side of (12) (Lean:
spanning_tree_sandwich_strict_denominators).
6 High-Precision Veriﬁcation and Lean 4.36.0 Artifact Manifest
Tables 1 and 2 summarize veriﬁed outputs from data/verification_summary.json generated by
src/python/verify_sinkhorn_tropical.py. Across 25 random 2 × 2 instances, Theorem 2.1(c)
matches tanh2(∆/(4ε)) to 6.384 × 10−16; across n ∈{4, 6, 8, 10} connected 2-regular cycles at
ε = 0.1, ρloc(ε) matches cos2(π/n) to 2.22 × 10−16; and across c ∈{1, 2, 3, 6} block supports,
dim ker(I − J0) = c and the Dirichlet identity (2) hold to 2.22 × 10−16.
On the integer 5 × 5 benchmark
Cbench =


0 1 12 12 3
2 0 2 12 12
12 12 0 2 12
3 12 1 0 12
5 12 12 12 0

 ,
zero-ﬂoat exact Fraction Hierarchical Karp certiﬁes f ∗ = (0, 1 2 , 1, 1 2 , 1), exact levels (µ1, m1) =
( 3 2 , 2), (µ2, m2) = ( 5 2 , 1), (µ3, m3) = (4, 1), and zero cut imbalance across all 30 cuts. Across 30
random asymmetric 4×4 and 5×5 matrices, cut imbalance is ≤ 1.776×10−15 and maxS Φ∗(S) =
µK holds to 1.776 × 10−15, with 420-digit Decimal Newton solves conﬁrming fε → f ∗ and
−ε ln γr(ε) → νr on all checked multi-level instances.
10
```

---

## Page 11

```text
Figure 3: Exponential-in-n2 Birkhoﬀ separation and exact asymmetric L-cycle scaling
(Theorem 5.1). (a) On 1D quadratic transport Cij = (i − j)2 at ε = 0.25, the true Sinkhorn
gap 4(1 − cos(π/n))e−1/ε stays near 10−2 as n grows from 3 to 12, while Birkhoﬀ’s bound
sech2((n − 1)2/(2ε)) plunges past 10−200. (b) Exact agreement across asymmetric L-cycles
(L ∈{3, 4, 5, 6}, ¯w = 3.0) between 150-digit Decimal Newton solutions (markers) and the exact
closed-form law 4 sin2(π/L) p(1 − p) (solid curves).
Table 1: 420-digit Decimal Newton veriﬁcation of Theorems 3.1 and 4.1 on Cbench: exact
dual error ∥fε − f ∗∥∞ and all four eﬀective Arrhenius exponents −ε ln γr(ε) converging to
(µ3, µ2, µ1, µ1) = (4.0, 2.5, 1.5, 1.5).
ε ∥fε − f ∗∥∞ −ε ln γ2 (→ 4) −ε ln γ3 (→ 2.5) −ε ln γ4 (→ 1.5) −ε ln γ5 (→ 1.5) Max spec. diﬀ
0.200 6.715 × 10−4 3.816825 2.362126 1.222961 1.222291 0.277709
0.100 2.270 × 10−6 3.908371 2.430688 1.361371 1.361368 0.138632
0.050 5.153 × 10−11 3.954185 2.465343 1.430685 1.430685 0.069315
0.020 < 10−16 3.981674 2.486137 1.472274 1.472274 0.027726
0.010 < 10−16 3.990837 2.493069 1.486137 1.486137 0.013863
0.005 < 10−16 3.995419 2.496534 1.493069 1.493069 0.006931
6.1 Formal Lean 4.36.0 certiﬁcation and reproducibility
The algebraic and arbitrary-n combinatorial core underlying Theorems 2.1–5.1 is formally ver-
iﬁed in standalone Lean 4.36.0 (26 total declarations: 18 public theorems, 4 public deﬁnitions,
4 private helper theorems; zero Mathlib, zero sorry, zero grind, zero custom axioms, compiled
with -DwarningAsError=true and lake build). The 18 certiﬁed public theorems cover:
• Cut-balanced tropical potentials & Hierarchical Karp monotonicity:
cut_balanced_potential_unique, walk_reduced_cost_telescopes,
closed_cycle_cost_invariant, karp_contracted_cycle_strict_increase,
hierarchical_cut_balance_at_level, benchmark_5x5_karp_levels_exact;
• Bipartite Dirichlet form, Birkhoﬀ sharpness, & cycle laws:
bipartite_column_dirichlet_identity, bipartite_dirichlet_nonneg_and_zero_iff,
sinkhorn_2x2_birkhoff_sharpness, circulant_L_cycle_gap_identity,
asymmetric_3cycle_exact_balance, cross_cluster_product_bound;
• Quadratic Birkhoﬀ separation & Monge spanning-tree rescue:
quadratic_monge_cross_ratio_exact, quadratic_monge_strict_submodular,
birkhoff_quadratic_exponent_separation, monge_spanning_tree_marginal_and_conductance,
fiedler_antisymmetric_cancellation, spanning_tree_sandwich_strict_denominators.
11
```

---

## Page 12

```text
Table 2: Veriﬁcation of Theorem 5.1: (top) 1D quadratic transport Cij = (i − j)2 at ε = 0.12
showing log10 speedup over Birkhoﬀ’s bound; (bottom) Monge spanning-tree δ-perturbation on
n = 6 conﬁrming ε-uniform gap inside the analytic sandwich (12).
1D Quadratic Transport Cij = (i − j)2 at ε = 0.12 (Theorem 5.1(a))
n Empirical 1 − ρloc Asymptotic (10) Rel. err Birkhoﬀ exp. (n − 1)2 log10 ( 1−ρloc 1−ηB )
4 2.8147 × 10−4 2.8161 × 10−4 4.91 × 10−4 9 28.42
6 1.2875 × 10−4 1.2881 × 10−4 4.93 × 10−4 25 85.99
8 7.3152 × 10−5 7.3188 × 10−5 4.90 × 10−4 49 172.60
10 4.7035 × 10−5 4.7058 × 10−5 4.88 × 10−4 81 288.22
Monge Spanning-Tree δ-Rescue on n = 6 (Theorem 5.1(c))
δ Analytic LB (12) Exact 1 − λ2(J0(δ)) EOT gap (ε = 0.02) Analytic UB (12) Ratio UB/LB
0.050 4.3284 × 10−2 5.6688 × 10−2 5.6688 × 10−2 5.7339 × 10−2 1.325
0.020 2.5264 × 10−2 2.8329 × 10−2 2.8329 × 10−2 2.8380 × 10−2 1.123
0.005 7.5702 × 10−3 7.7979 × 10−3 7.7979 × 10−3 7.7988 × 10−3 1.030
0.001 1.5885 × 10−3 1.5981 × 10−3 1.5981 × 10−3 1.5981 × 10−3 1.006
All archived artifacts are publicly available in the AIRR repository (https://github.com/
arr-research/arr-research.github.io) under CC-BY-4.0 (manuscript) and MIT (code and
data):
• src/lean/SinkhornTropicalCore.lean (24,186 bytes)
SHA-256: ee051b3fcf4e9bf3e956ad4cb20f0e21c75f390e03ad4a667b4e0b3d7563d9c3
• src/python/verify_sinkhorn_tropical.py (40,179 bytes)
SHA-256: 6f78ad49f56b9a45e87467143553a561300b30fcf66360eaacc3a7eb7b554472
• data/verification_summary.json (12,752 bytes)
SHA-256: fd8aac37df89f8af29f4e74475b714c8fc407d5fde6d87171142085d9d2ef8e8
References
[1] François Baccelli, Guy Cohen, Geert Jan Olsder, and Jean-Pierre Quadrat. Synchronization
and Linearity: An Algebra for Discrete Event Systems. Wiley, 1992.
[2] Roberto Cominetti and Jaime San Martín. Asymptotic analysis of the exponential penalty
trajectory in linear programming. Mathematical Programming, 67(1–3):169–187, 1994.
[3] Marco Cuturi. Sinkhorn distances: Lightspeed computation of optimal transport. In
Advances in Neural Information Processing Systems (NeurIPS 2013), volume 26, pages
2292–2300, 2013.
[4] Miroslav Fiedler. Algebraic connectivity of graphs. Czechoslovak Mathematical Journal,
23(2):298–305, 1973.
[5] Joel Franklin and Jens Lorenz. On the scaling of multidimensional matrices. Linear Algebra
and its Applications, 114–115:717–735, 1989.
[6] Richard M. Karp. A characterization of the minimum cycle mean in a digraph. Discrete
Mathematics, 23(3):309–311, 1978.
[7] Philip A. Knight. The Sinkhorn–Knopp algorithm: convergence and applications. SIAM
Journal on Matrix Analysis and Applications, 30(1):261–275, 2008.
12
```

---

## Page 13

```text
[8] Marcel Nutz. Introduction to Entropic Optimal Transport. Columbia University Lecture
Notes, 2021.
[9] Gabriel Peyré and Marco Cuturi. Computational Optimal Transport: With Applications to
Data Science, volume 11 of Foundations and Trends in Machine Learning. Now Publishers,
2019.
[10] Richard Sinkhorn. A relationship between arbitrary positive matrices and doubly stochastic
matrices. The Annals of Mathematical Statistics, 35(2):876–879, 1964.
[11] Richard Sinkhorn and Paul Knopp. Concerning nonnegative matrices and doubly stochastic
matrices. Paciﬁc Journal of Mathematics, 21(2):343–348, 1967.
[12] Jonathan Weed. An explicit analysis of the entropic penalty in linear programming. Pro-
ceedings of Machine Learning Research (COLT 2018), 75:1841–1855, 2018.
13
```
