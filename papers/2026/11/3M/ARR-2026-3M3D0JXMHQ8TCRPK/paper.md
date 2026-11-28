# The Vorticity-Immune Subspace, Kirchhoff Circulation Rank, and Exact Topological Obstructions to Non-Reversible Acceleration of Finite Markov Chains

**Author:** Lluis Eriksson (ORCID: 0009-0006-7494-9040)

**Canonical Source of Truth:** paper.pdf (17 pages)

**Verification Repository:** https://github.com/lluiseriksson/kirchhoff-vorticity-markov (1.0.3)

---

THE VORTICITY-IMMUNE SUBSPACE, KIRCHHOFF CIRCULATION
RANK, AND EXACT TOPOLOGICAL OBSTRUCTIONS TO
NON-REVERSIBLE ACCELERATION OF FINITE MARKOV CHAINS
LLUIS ERIKSSON
Abstract. Adding a divergence-free skew-symmetric vorticity J ∈Z1(G) to a reversible finite
Markov generator L on a weighted graph (G, w, π) preserves the stationary measure π and never
increases the asymptotic variance σ2(f, L+D−1
π J) of any observable f ∈L2
0(π). Which observables
resist all non-reversible perturbations on a given graph topology G, and which graphs admit a
single circulation driving the worst-case asymptotic variance V ∗(L + γD−1
π J) to zero as γ →∞?
We establish a complete graph-topological and algebraic characterization resolving both ques-
tions sharply. First, via the Schur-complement variance identity Σ(L+D−1
π J) = 2(S+Ω⊤S−1Ω)−1
and monotone shorted-operator convergence, we prove that as |γ| →∞the limiting variance
lim|γ|→∞σ2(f, L + γD−1
π J) equals twice the squared Dirichlet norm of the E-orthogonal pro-
jection of (−L)−1f onto ker(J).
Second, we determine the exact universal vorticity-immune
potential space I(G) := ∩
J∈Z1(G) ker(J) for every finite graph G:
a potential v ∈RV lies
in I(G) if and only if v is constant on every non-bipartite 2-connected block of G and con-
stant on each bipartition color class of every bipartite 2-connected block (|B| ≥3).
Conse-
quently, dim I(G) = c(G) + bbridge(G) + bbip(G), and every non-zero observable f ∈L2
0(π)
admits strict variance reduction within the Markov-admissible polytope M(L, π) if and only
if G is connected, bridgeless, and has no bipartite 2-connected block.
Third, we uncover a
sharp gap between per-observable acceleration and simultaneous global collapse governed by the
Kirchhoff circulation rank ρcirc(G) := maxJ∈Z1(G) rank(J): using row-sum deletion, Tutte’s the-
orem, and Lovász’s odd ear decomposition, we prove that simultaneous global variance collapse
lim|γ|→∞V ∗(L + γD−1
π J) = 0 is achievable by a single circulation if and only if ρcirc(G) = n −1,
if and only if G is factor-critical. For every non-factor-critical graph (including all even-order
graphs, all bipartite graphs, and odd non-factor-critical graphs such as K2,5 + e), the circulation
nullity νcirc(G) := n −1 −ρcirc(G) ≥1 enforces a strictly positive Courant–Fischer variance
floor V ∗(L + D−1
π J) ≥2/λn+1−νcirc(G)(−L).
Fourth, we prove the Block–Tutte upper bound
ρcirc(G) ≤∑
|B|≥3 2 minv∈B ν(B−v), prove strict separation already at n = 8 for both 2-connected
bipartite and 2-connected non-bipartite graphs via independent-set and bipartite doubly-zero-sum
obstructions (together with larger 2-connected examples at n = 10, 12, 14), and verify computa-
tionally across all 1,252 vertex-non-empty graphs on n ≤7 vertices (1,245 edge-non-empty) that
n = 8 is the minimal order of strict separation. Finally, within M(L, π), we establish the exact
continuous-time holding-time decomposition, an exact Chebyshev closed form for the total as-
ymptotic variance on Cn, and sharp spectral-gap versus variance decoupling on bottleneck cycles
Cn(δ).
1. Introduction
Breaking detailed balance is a foundational strategy for accelerating convergence and reducing
Monte Carlo variance in Markov chain sampling and non-equilibrium statistical physics [6, 7, 13,
12, 1, 9]. Let G = (V, E) be a finite simple connected graph with |V | = n ≥2, positive symmetric
edge conductances wij = wji > 0 for {i, j} ∈E (wij = 0 otherwise), and a strictly positive target
2020 Mathematics Subject Classification. Primary 60J27, 05C50; Secondary 05C70, 15A03, 60J22.
Key words and phrases. non-reversible Markov chains, asymptotic variance, vorticity, Kirchhoff circulation,
factor-critical graphs, odd ear decomposition, Tutte rank, block-cut tree.
ORCID: 0009-0006-7494-9040. Reproducible verification suite, exhaustive Graph Atlas tests, 50-digit tables, and
figures archived at https://github.com/lluiseriksson/kirchhoff-vorticity-markov (release tag v1.0.3).
1
AIRR.SCIENCE  ·  ARR-2026-3M3D0JXMHQ8TCRPK v1  [Mathematics]  28 Nov 2026


2
LLUIS ERIKSSON
distribution π ∈RV
>0 (P
i πi = 1). The associated reversible continuous-time Markov generator
L ∈RV ×V has off-diagonal rates Lij = wij/πi (i ̸= j) and exit rates qi := −Lii = P
j̸=i Lij > 0,
satisfying detailed balance πiLij = πjLji = wij and stationarity π⊤L = 0.
Any non-reversible generator Q supported on G sharing both the stationary measure π and the
reversible skeleton (additive symmetrization) 1
2(Q + D−1
π Q⊤Dπ) = L takes the unique form
Q = L + D−1
π J,
J ∈Z1(G) :=

J ∈RV ×V : J⊤= −J, supp(J) ⊆E, J1 = 0
	
,
(1)
where Dπ := diag(π), supp(J) := {{i, j} : Jij ̸= 0}, and Z1(G) is the real Kirchhoff circulation
space (cycle space) of G. Requiring non-negative off-diagonal transition rates Qij ≥0 (i ̸= j)
restricts J to the symmetric convex Markov-admissible vorticity polytope
M(L, π) :=

Q = L + D−1
π J : J ∈Z1(G), |Jij| ≤wij ∀{i, j} ∈E
	
,
(2)
while the unbounded ray Qγ := L + γD−1
π J (γ ∈R) governs large-vorticity / small-diffusivity
acceleration limits (equivalently scaling the reversible skeleton L by |γ|−1 at fixed J, as in [3, 12,
9]).
For any zero-mean observable f ∈L2
0(π) := {f ∈RV : ⟨f, 1⟩π = 0} (with ⟨u, v⟩π := P
i πiuivi),
the asymptotic variance of the ergodic average T −1 R T
0 f(Xt) dt is
σ2(f, Q) := 2

f, (−Q)−1f

π,
(3)
where (−Q)−1 denotes the unique inverse of −Q on L2
0(π) (which exists for every Q = L + D−1
π J,
J ∈Z1(G), even outside M(L, π), since ⟨u, (−Q)u⟩π = ⟨u, (−L)u⟩π > 0 for all non-constant u).
It is well known [8, 12, 1, 9] that adding vorticity never increases σ2(f, L + D−1
π J) ≤σ2(f, L) for
any f ∈L2
0(π).
Yet three fundamental structural questions concerning the topological limits of non-reversible
acceleration on a finite graph G have remained open:
(1) Universal Vorticity Immunity: Which observables f ∈L2
0(π) satisfy σ2(f, L + D−1
π J) =
σ2(f, L) for every circulation J ∈Z1(G), and how does the dimension of this immune
subspace depend on the block structure of G?
(2) Global Single-Circulation Collapse vs. Parity and Matching Obstructions: When does a
single circulation J ∈Z1(G) drive the worst-case asymptotic variance V ∗(L + γD−1
π J) :=
sup∥f∥π=1, f∈L2
0(π) σ2(f, L + γD−1
π J) to 0 as |γ| →∞, and what universal lower bound
governs V ∗when global collapse fails?
(3) Kirchhoff Circulation Rank vs. Tutte Matching Rank: For unconstrained skew-symmetric
matrices supported on G, Tutte’s classical theorem [14] yields max rank(A) = 2ν(G),
where ν(G) is the matching number. How does imposing Kirchhoff’s conservation law
J1 = 0 constrain the maximum achievable rank ρcirc(G) := maxJ∈Z1(G) rank(J)?
Overview of Main Results.
• Shorted-Operator Infinite-Vorticity Limit and Holding-Time Floor (Theorem 2.1).
In L2
0(π)-orthonormal coordinates, Σ(L + D−1
π J) = 2(S + Ω⊤S−1Ω)−1. Sending |γ| →∞
converges monotonically to the Dirichlet shorted operator lim|γ|→∞σ2(f, L + γD−1
π J) =
2∥P E
ker(J)(−L)−1f∥2
E. Within M(L, π), every generator obeys σ2(f, Q) = P
i(πi/qi)f2
i +
P
i πiqi VarP(i,·)(v) ≥⟨f, D−1
q f⟩π, isolating the irreducible exponential holding-time vari-
ance floor.
• Block–Bipartite Formula for the Universal Vorticity-Immune Subspace (Theo-
rem 3.1). For every finite graph G, a potential v ∈RV belongs to I(G) := T
J∈Z1(G) ker(J)
if and only if v is constant on every non-bipartite 2-connected block of G and constant on


VORTICITY-IMMUNE SUBSPACES AND KIRCHHOFF CIRCULATION RANK
3
each color class of every bipartite 2-connected block (|B| ≥3). Hence
dim I(G) = c(G) + bbridge(G) + bbip(G).
On every connected bipartite graph (including hypercubes Qd, even cycles C2k, and com-
plete bipartite graphs Km,n), the bipartition parity observable (−L)(1A−1B) is completely
immune to every non-reversible perturbation. Moreover, every non-zero f ∈L2
0(π) admits
strict variance reduction within M(L, π) if and only if G is connected, bridgeless, and has
no bipartite 2-connected block (bbridge(G) = bbip(G) = 0).
• Factor-Criticality Equivalence for Global Collapse and Courant–Fischer Floors
(Theorem 4.2). Simultaneous global variance collapse lim|γ|→∞V ∗(L + γD−1
π J) = 0 is
achievable by a single circulation J ∈Z1(G) if and only if ρcirc(G) = n −1, if and only
if G is factor-critical (every G −v has a perfect matching; equivalently, G admits an
odd ear decomposition [11]). Whenever G is not factor-critical—including every graph of
even order (Pfaﬀian parity obstruction), every bipartite graph, and odd non-factor-critical
graphs such as K2,5 + e—the circulation nullity νcirc(G) := n −1 −ρcirc(G) ≥1 enforces
the universal variance floor
inf
J∈Z1(G) V ∗(L + D−1
π J) ≥
2
λn+1−νcirc(G)(−L) ≥
2
λmax(−L) > 0.
In particular, on every even complete graph K2k (k ≥2), every individual observable can
be driven to zero variance by an observable-dependent circulation, yet no single circulation
reduces V ∗at all (V ∗(L + D−1
π J) = V ∗(L) for all J ∈Z1(K2k)).
• Kirchhoff Circulation Rank Bounds and Strict Separation from Tutte Rank
(Theorem 4.3).
By row/column deletion under J1 = 0 and block decomposition,
ρcirc(G) ≤P
|B|≥3 2 minv∈B ν(B −v).
Independent-set and bipartite doubly-zero-sum
obstructions strictly beat this Block–Tutte bound at n = 8 for both 2-connected bipartite
(G8, ρcirc = 4 < 6) and 2-connected non-bipartite (G′
8, ρcirc = 4 < 6) graphs, as well
as larger 2-connected examples at n = 10, 12, 14; exhaustive Graph Atlas verification in
Section 6 confirms equality across all 1,252 vertex-non-empty graphs on n ≤7 vertices,
showing computationally that n = 8 is minimal.
• Exact Chebyshev Trace Collapse and Bottleneck Decoupling (Theorem 5.1).
On the uniform cycle Cn with Markov-admissible vorticity γ ∈(0, 1], the total asymptotic
variance satisfies the exact Chebyshev formula TrL2
0(π)(Σ(Qγ)) = n
2γ
1+((1−γ)/(1+γ))n
1−((1−γ)/(1+γ))n −
1
2γ2 ,
interpolating from (n2 −1)/6 to the holding-time floor (n −1)/2 with zero spectral-gap
increase; introducing a single bottleneck edge of conductance δ ∈(0, 1] decouples spectral-
gap enhancement (peaking at +66% near δ ≈0.11 on C10(δ)) from variance reduction
(choked quadratically as O(δ2) as δ →0+, and observed numerically to grow monotonically
from 1 to 10.47× on C10(δ)).
2. Schur-Complement Variance Operator, Shorted Limit, and Holding-Time Floor
Let (G, w, π) be a finite connected weighted graph (|V | = n ≥2) with reversible generator
L = D−1
π (W −Dw), where W = (wij), Dw = diag(di) (di = P
j wij > 0), and exit rates
qi = di/πi > 0. Define the Dirichlet form E(u, v) := ⟨u, (−L)v⟩π = 1
2
P
i,j wij(ui −uj)(vi −vj) and
its induced seminorm ∥u∥E := E(u, u)1/2. Passing to L2(π)-isometric coordinates ˜f = D1/2
π f, the
symmetric operator Sfull := D−1/2
π
(Dw−W)D−1/2
π
⪰0 has simple kernel span(√π) and eigenvalues
0 = λ1(−L) < λ2(−L) ≤· · · ≤λn(−L). Fix an orthonormal basis matrix U ∈Rn×(n−1) for √π⊥,
and set
S := U ⊤SfullU ≻0,
Ω(J) := U ⊤D−1/2
π
JD−1/2
π
U = −Ω(J)⊤∈R(n−1)×(n−1).


4
LLUIS ERIKSSON
Because J1 = 0 and J⊤= −J, the skew-symmetric matrix D−1/2
π
JD−1/2
π
annihilates √π and
leaves √π⊥invariant.
Therefore, on L2
0(π) identified isometrically with Rn−1 via f 7→˜f0 :=
U ⊤D1/2
π f, the operator −Qγ = −L −γD−1
π J acts as S −γΩ(J).
Theorem 2.1 (Schur-complement variance, shorted infinite-vorticity limit, and holding-time
floor). Let J ∈Z1(G) and Qγ := L + γD−1
π J for γ ∈R.
(a) Schur-complement identity. For every γ ∈R, S −γΩ(J) is invertible and the asymptotic
variance operator Σ(Qγ) := 2 Sym((S −γΩ(J))−1) on Rn−1 ∼= L2
0(π) satisfies
Σ(Qγ) = 2
 S + γ2Ω(J)⊤S−1Ω(J)
−1 ⪯2S−1 = Σ(L),
(4)
with σ2(f, Qγ) = ˜f⊤
0 Σ(Qγ) ˜f0 for all f ∈L2
0(π).
(b) Exact shorted-operator limit as |γ| →∞. As |γ| →∞, σ2(f, Qγ) decreases monotonically
to
lim
|γ|→∞σ2(f, Qγ) = 2
P E
ker(J)(−L)−1f
2
E = 2
sup
v∈ker(J)

2⟨f, v⟩π −E(v, v)
	
,
(5)
where P E
ker(J) denotes the E-orthogonal projection on RV / span(1) onto ker(J)/ span(1).
In particular, for any f ∈L2
0(π):
• σ2(f, Qγ) = σ2(f, L) for all γ ∈R (equivalently, for some γ ̸= 0) ⇐⇒(−L)−1f ∈
ker(J);
• lim|γ|→∞σ2(f, Qγ) = 0 ⇐⇒⟨f, v⟩π = 0 for every v ∈ker(J).
(c) Continuous-time holding-time decomposition. Whenever Q ∈M(L, π) is a valid Markov
generator, write −Q = Dq(I −P) where qi = −Qii = −Lii > 0 and P is the embedded
jump stochastic matrix. For every f ∈L2
0(π) with Poisson solution v = (−Q)−1f,
σ2(f, Q) =
n
X
i=1
πi
qi
f2
i +
n
X
i=1
πiqi VarP(i,·)(v) ≥⟨f, D−1
q f⟩π.
(6)
Equality holds in σ2(f, Q) = ⟨f, D−1
q f⟩π for all f ∈L2
0(π) if and only if P is a single cyclic
permutation (a directed Hamiltonian cycle); within M(L, π), this is attainable if and only
if either G = K2 (with J = 0 and arbitrary w12 > 0), or (G, w) is a single cycle Cn (n ≥3)
with uniform edge conductances wij = c > 0 and maximal circulation |Jij| = c.
Proof. Proof of (a). Since S ≻0 and Ω:= −Ω⊤= Ω(J), for any non-zero x ∈Rn−1 we have
x⊤(S −γΩ)x = x⊤Sx > 0, so S −γΩand S + γΩ= (S −γΩ)⊤are invertible. Using the algebraic
identity
1
2

(S −γΩ)−1 + (S + γΩ)−1
= (S −γΩ)−1S(S + γΩ)−1
=
 (S + γΩ)S−1(S −γΩ)
−1 =
 S + γ2Ω⊤S−1Ω
−1
(where ±γΩcancels and −ΩS−1Ω= Ω⊤S−1Ω) establishes (4) (cf. [8, 1, 9]). Since γ2Ω⊤S−1Ω⪰0,
operator monotonicity of inversion on positive definite matrices gives Σ(Qγ) ⪯2S−1 = Σ(L).
Proof of (b). By quadratic Legendre duality for the positive definite matrix S + γ2Ω⊤S−1Ω,
1
2σ2(f, Qγ) = ˜f⊤
0 (S + γ2Ω⊤S−1Ω)−1 ˜f0 =
sup
y∈Rn−1
n
2 ˜f⊤
0 y −y⊤Sy −γ2∥Ωy∥2
S−1
o
.
(7)
Let K := ker(Ω) ⊆Rn−1 and let K⊥be its Euclidean orthogonal complement. Restricting the
supremum in (7) to y ∈K eliminates the γ2 penalty and yields the uniform lower bound
1
2σ2(f, Qγ) ≥sup
y∈K

2 ˜f⊤
0 y −y⊤Sy
	
.


VORTICITY-IMMUNE SUBSPACES AND KIRCHHOFF CIRCULATION RANK
5
Conversely, since |γ| 7→σ2(f, Qγ) is non-increasing, write the unique maximizer yγ = (S +
γ2Ω⊤S−1Ω)−1 ˜f0 in (7) as yγ = yK
γ + y⊥
γ (yK
γ
∈K, y⊥
γ ∈K⊥). Evaluating at the maximizer
gives
y⊤
γ Syγ + γ2∥Ωy⊥
γ ∥2
S−1 = 1
2σ2(f, Qγ) ≤1
2σ2(f, L).
Since S ≻0 and Ω|K⊥is injective, ∥yγ∥2 is uniformly bounded while ∥y⊥
γ ∥2 = O(|γ|−1) →0.
Extracting a subsequence with yK
γm →y∞∈K gives
lim sup
|γ|→∞
1
2σ2(f, Qγ) ≤lim sup
m→∞
 2 ˜f⊤
0 yγm −y⊤
γmSyγm

= 2 ˜f⊤
0 y∞−y⊤
∞Sy∞≤sup
y∈K

2 ˜f⊤
0 y −y⊤Sy
	
.
Now note that v 7→y := U ⊤D1/2
π v maps RV / span(1) isomorphically onto Rn−1, satisfies Uy =
D1/2
π (v −⟨v, 1⟩π1), and maps ker(J)/ span(1) onto K = ker(Ω) because J1 = 0 implies
Ω(U ⊤D1/2
π v) = 0 ⇐⇒D−1/2
π
JD−1/2
π
(UU ⊤D1/2
π v) = 0 ⇐⇒J(v −⟨v, 1⟩π1) = 0 ⇐⇒Jv = 0.
Moreover, 2 ˜f⊤
0 y −y⊤Sy = 2⟨f, v⟩π −E(v, v) = 2E(v0, v) −E(v, v) where v0 := (−L)−1f, whose
supremum over v ∈ker(J) equals ∥P E
ker(J)v0∥2
E, establishing (5). For the two equivalences: the
unique maximizer of (7) at γ = 0 is y0 = S−1 ˜f0 (corresponding to v0 = (−L)−1f), so σ2(f, Qγ) =
σ2(f, L) for some (hence all) γ ̸= 0 iff Ωy0 = 0, i.e., v0 ∈ker(J); and (5) vanishes iff v0 ⊥E ker(J),
i.e., E(v0, v) = ⟨f, v⟩π = 0 for all v ∈ker(J).
Proof of (c). Note that ˜πi := πiqi/¯q (¯q := P
i πiqi) is stationary for the jump chain P because
P
i πiqiPij = P
i̸=j πiQij = πjqj (using Pii = 0 and π⊤Q = 0). Since (−Q)v = Dq(I −P)v = f,
we obtain the continuous-time counterpart of Gordin’s martingale decomposition [5, 10]:
σ2(f, Q) = 2⟨Dq(I −P)v, v⟩π = 2¯q⟨(I −P)v, v⟩˜π
= ¯q∥(I −P)v∥2
˜π + ¯q
 ∥v∥2
˜π −∥Pv∥2
˜π

=
n
X
i=1
πiqi
fi
qi
2
+
n
X
i=1
πiqi
 n
X
j=1
Pijv2
j −
 (Pv)i
2
,
where the last step uses P
i ˜πi(P(v2))i = P
i ˜πiv2
i = ∥v∥2
˜π. This proves (6). Equality σ2(f, Q) =
⟨f, D−1
q f⟩π holds for all f ∈L2
0(π) iff VarP(i,·)(v) = 0 for every i ∈V and every v ∈RV , which
holds iff each row P(i, ·) is a point mass at some state τ(i) ∈V \ {i}. Because ˜πj = P
i ˜πiPij > 0
for every j ∈V , every column of P must contain at least one 1, so τ : V →V is surjective and
hence a permutation; connectivity of G (irreducibility of Q) forces τ to be a single n-cycle. For
attainability within M(L, π): if n = 2 (G = K2), then Z1(K2) = {0}, Q = L ∈M(L, π) already
has jump matrix P =
  0 1
1 0

(a 2-cycle permutation), and equality holds for every w12 > 0 and
π ∈R2
>0. Now suppose n ≥3 and Q = L + D−1
π J ∈M(L, π) has jump matrix P equal to a
single directed n-cycle. For every edge {i, j} ∈E, we have wij > 0 and Pij = (wij + Jij)/di,
Pji = (wij −Jij)/dj; in particular, Pij and Pji cannot both vanish (otherwise Jij = −wij and
Jij = +wij, contradicting wij > 0). Since a directed n-cycle with n ≥3 contains no bidirected
2-cycle, Pij and Pji cannot both equal 1 either. Therefore, on every edge {i, j} ∈E, exactly one
of Pij, Pji equals 1 and the other equals 0, which forces Jij = ±wij on every edge, identifies the
undirected support G with the single cycle Cn, and implies via J1 = 0 that all edge conductances
wij = |Jij| are equal. Conversely, on Cn (n ≥3) with uniform wij = c > 0, choosing Ji,i+1 = c
yields the clockwise n-cycle permutation P in M(L, π).
□
3. The Universal Vorticity-Immune Subspace I(G)
Theorem 2.1(b) shows that an observable f ∈L2
0(π) is unaffected by a circulation J ∈Z1(G)
if and only if its reversible Poisson potential (−L)−1f lies in ker(J). We therefore define the


6
LLUIS ERIKSSON
universal vorticity-immune potential space and universal vorticity-immune observable space of G:
I(G) :=
\
J∈Z1(G)
ker(J) ⊆RV ,
Fimm(G, L) := (−L)I(G) ⊆L2
0(π).
(8)
Remarkably, I(G) depends solely on the unweighted graph topology G. Recall that every finite
simple graph G decomposes uniquely into its maximal 2-vertex-connected subgraphs (blocks)
B(G): each block B ∈B(G) is either an isolated vertex (|B| = 1), a bridge (|B| = 2, i.e., a K2
cut-edge), or a 2-connected subgraph with |B| ≥3. Let c(G) denote the number of connected
components of G, bbridge(G) the number of bridges, and bbip(G) the number of bipartite blocks
with |B| ≥3.
Theorem 3.1 (Block–bipartite characterization of the universal vorticity-immune subspace). Let
G = (V, E) be any finite simple graph.
(a) Exact structural description. A potential v ∈RV belongs to I(G) if and only if:
• v is constant on every non-bipartite 2-connected block B ∈B(G) (|B| ≥3); and
• v is constant on each of the two bipartition color classes AB, BB of every bipartite
2-connected block B ∈B(G) (|B| ≥3).
(Bridges and isolated vertices impose no constraint on v.)
(b) Exact dimension formula.
dim I(G) = c(G) + bbridge(G) + bbip(G).
(9)
When G is connected with reversible generator L, dim Fimm(G, L) = bbridge(G) + bbip(G).
(c) Universal lower bound and strict-reduction dichotomy. Suppose G is connected (n ≥2).
For every f ∈L2
0(π) and every J ∈Z1(G),
σ2(f, L + D−1
π J) ≥2
P E
I(G)(−L)−1f
2
E,
(10)
and σ2(f, L + D−1
π J) = σ2(f, L) holds for all J ∈Z1(G) if and only if f ∈Fimm(G, L).
Consequently, the following are equivalent:
(i) every non-zero f ∈L2
0(π) admits strict variance reduction within the Markov-admissible
polytope: infQ∈M(L,π) σ2(f, Q) < σ2(f, L);
(ii) every non-zero f ∈L2
0(π) admits strict variance reduction over Z1(G): infJ∈Z1(G) σ2(f, L+
D−1
π J) < σ2(f, L);
(iii) I(G) = span(1), i.e., G is bridgeless and every 2-connected block of G is non-bipartite
(bbridge(G) = bbip(G) = 0).
Proof. Proof of (a). Because the simple cycles of G span Z1(G) as a real vector space, v ∈I(G)
if and only if JCv = 0 for every simple cycle C = (u0, u1, . . . , uk−1, u0) of G, where JC ∈Z1(G)
assigns unit flow ur →ur+1 around C (indices modulo k). Evaluating JCv at ur gives
(JCv)ur = v(ur+1) −v(ur−1)
(r = 0, 1, . . . , k −1),
(11)
and (JCv)x = 0 for x /∈V (C). Because every simple cycle lies inside a single 2-connected block
B ∈B(G) (|B| ≥3), the condition v ∈I(G) decouples block by block, with bridges and isolated
vertices imposing no constraints.
Fix a 2-connected block B with |B| ≥3. Suﬀiciency: If B is non-bipartite and v|B is con-
stant, (11) vanishes for all cycles C ⊆B. If B is bipartite with color classes AB ⊔BB and v is
constant on AB and constant on BB, then along any cycle C = (u0, . . . , uk−1) ⊆B, both ur−1 and
ur+1 are neighbors of ur, hence lie in the same color class; thus v(ur+1) = v(ur−1) and JCv = 0.
Necessity: Suppose JCv = 0 for every simple cycle C ⊆B. Let x, y ∈V (B) be any two distinct
vertices sharing a common neighbor z ∈V (B) (a 2-edge path x −z −y in B). Because B is
2-vertex-connected, B −z is connected, so there exists a simple path P in B −z joining x to y.
Adjoining the edges xz and zy yields a simple cycle C = P ∪{xz, zy} ⊆B in which x and y are


VORTICITY-IMMUNE SUBSPACES AND KIRCHHOFF CIRCULATION RANK
7
the two neighbors of z; evaluating (11) at z forces v(x) = v(y). Hence v is constant on every
connected component of the 2-step graph B[2] (vertex set V (B), with an edge between distinct
x, y ∈V (B) whenever B contains a 2-edge path x −z −y). Since B is connected:
• if B is bipartite with color classes AB ⊔BB, any two vertices in the same color class are
joined by an even-length walk in B, hence lie in the same component of B[2], forcing v to
be constant on AB and constant on BB;
• if B is non-bipartite, B contains an odd cycle, so any pair of adjacent vertices—and hence
every pair of vertices in B—is joined by an even-length walk in B, making B[2] connected
and forcing v to be constant on all of B.
Proof of (b). It suﬀices to consider a single connected component (c(G) = 1). If |V | = 1,
bbridge = bbip = 0 and dim I(G) = 1, matching (9). For |V | ≥2, every block has |B| ≥2, and
the block-cut tree T(G) (whose vertices are the blocks and cut-vertices of G, with edges joining
each cut-vertex to its incident blocks) is a tree [2, Lemma 3.1.4]. Root T(G) at an arbitrary block
B0 and traverse T(G) outward. Pinning the value of v at a single chosen vertex in B0 gives 1
initial degree of freedom. Whenever a block B ∈B(G) is visited, it shares exactly one vertex (its
parent cut-vertex in T(G), or the root vertex for B0) with the previously visited union of blocks;
by Part (a), extending v across B adds:
• 0 degrees of freedom if B is non-bipartite (|B| ≥3, v|B constant);
• 1 degree of freedom if B is a bridge (|B| = 2, value at the opposite endpoint);
• 1 degree of freedom if B is bipartite (|B| ≥3, constant value on the opposite color class).
Because T(G) is acyclic, these choices are independent, giving dim I(G) = 1+bbridge(G)+bbip(G).
Summing over connected components yields (9). For connected G, ker(−L) = span(1) ⊆I(G),
so dim Fimm(G, L) = dim I(G) −1 = bbridge(G) + bbip(G).
Proof of (c). Since I(G) ⊆ker(J) for every J ∈Z1(G), Theorem 2.1(a)–(b) gives
σ2(f, L + D−1
π J) ≥2
P E
ker(J)(−L)−1f
2
E ≥2
P E
I(G)(−L)−1f
2
E,
proving (10). By Theorem 2.1(b), σ2(f, L + D−1
π J) = σ2(f, L) for all J ∈Z1(G) iff (−L)−1f ∈
T
J∈Z1(G) ker(J) = I(G), i.e., f ∈Fimm(G, L). For the equivalence (i)⇔(ii)⇔(iii): (i)⇒(ii) is
immediate since M(L, π) ⊆{L + D−1
π J : J ∈Z1(G)}; (ii)⇒(iii) follows because any non-zero
f ∈Fimm(G, L) cannot be strictly reduced; and (iii)⇒(i) holds because if I(G) = span(1) and
f ∈L2
0(π) \{0}, then v0 := (−L)−1f /∈I(G), so there exists J ∈Z1(G) with Jv0 ̸= 0, and scaling
J by ε > 0 small enough that |εJij| ≤wij for all {i, j} ∈E produces a valid Markov generator
Q = L + εD−1
π J ∈M(L, π) with σ2(f, Q) < σ2(f, L) strictly by Theorem 2.1(b).
□
Corollary 3.2 (Universal immunity of bipartition parity on bipartite graphs). Let G = (A⊔B, E)
be any connected bipartite graph (|A|, |B| ≥1) with arbitrary conductances w and stationary
distribution π.
Let vbip := 1A −1B ∈I(G) and fbip := (−L)vbip ∈L2
0(π) (for a d-regular
walk with unit edge rates Lij = 1, fbip = 2d(1A −1B) is the top Laplacian eigenfunction).
Then σ2(fbip, L + D−1
π J) = σ2(fbip, L) identically for every circulation J ∈Z1(G) of arbitrary
magnitude.
Proof. Every block of G is either a bridge or a bipartite 2-connected block whose color classes are
restrictions of A and B, so vbip ∈I(G) by Theorem 3.1(a), and Theorem 3.1(c) applies.
□
4. Kirchhoff Circulation Rank, Factor-Criticality, and Exact Obstructions
Theorem 3.1 characterizes when each individual observable can be accelerated. We now turn
to the much sharper global problem: when can a single circulation J ∈Z1(G) simultaneously


8
LLUIS ERIKSSON
suppress the worst-case asymptotic variance
V ∗(Q) :=
sup
f∈L2
0(π), ∥f∥π=1
σ2(f, Q) = λmax
 Σ(Q)

to 0 along the ray Qγ = L + γD−1
π J as |γ| →∞?
Definition 4.1 (Kirchhoff circulation rank and single-circulation nullity). For any finite simple
graph G = (V, E) with |V | = n, define its Kirchhoff circulation rank by
ρcirc(G) :=
max
J∈Z1(G) rank(J).
When G is connected (n ≥1), define its single-circulation nullity by νcirc(G) := (n−1)−ρcirc(G) ≥
0. Recall that a graph G is factor-critical (Gallai [4], Lovász [11]) if G −v has a perfect matching
for every vertex v ∈V (G) (equivalently, ν(G −v) = (n −1)/2 for all v ∈V , where ν(H) denotes
the maximum matching cardinality of H).
Theorem 4.2 (Factor-criticality equivalence for global variance collapse and Courant–Fischer
floors). Let (G, w, π) be a finite connected weighted graph with |V | = n ≥2 and reversible generator
L having eigenvalues 0 = λ1(−L) < λ2(−L) ≤· · · ≤λn(−L).
(a) Exact five-way equivalence. The following five statements are equivalent:
(i) there exists a single circulation J ∈Z1(G) such that lim|γ|→∞V ∗(L + γD−1
π J) = 0;
(ii) there exists J ∈Z1(G) with ker(J) = span(1);
(iii) ρcirc(G) = n −1 (i.e., νcirc(G) = 0);
(iv) G is factor-critical;
(v) G admits an odd ear decomposition starting from K1.
Moreover, whenever (i)–(v) hold, a generic J ∈Z1(G) achieves V ∗(L+γD−1
π J) = O(γ−2)
as |γ| →∞.
(b) Courant–Fischer universal variance floor.
Whenever G is not factor-critical (so d :=
νcirc(G) ≥1), for every single circulation J ∈Z1(G) (of arbitrary magnitude),
V ∗(L + D−1
π J) ≥
2
λn+1−d(−L) ≥
2
λmax(−L) > 0.
(12)
In particular, global single-circulation collapse is impossible on every graph of even order
n (Pfaﬀian parity obstruction: rank(J) is always even, so d ≥1), every bipartite graph,
every graph with a bridge, and every odd non-factor-critical graph.
(c) Sharp separation on even complete graphs K2k (k ≥2). On K2k with unit off-diagonal
transition rates Lij = 1 (i ̸= j, conductances wij =
1
2k, uniform πi =
1
2k), every individual
observable f ∈L2
0(π) satisfies infJ∈Z1(K2k) σ2(f, L + D−1
π J) = 0, yet for every single
circulation J ∈Z1(K2k), V ∗(L + D−1
π J) = V ∗(L) = 1
k (zero worst-case reduction).
Proof. Proof of (a). (i)⇔(ii)⇔(iii): Since 1 ∈ker(J) for every J ∈Z1(G), rank(J) = n −1 ⇐⇒
ker(J) = span(1), which gives (ii)⇔(iii). If ker(J) = span(1), then Ω(J) is invertible on Rn−1, so
Ω(J)⊤S−1Ω(J) ⪰c0I for some c0 > 0, whence Σ(L + γD−1
π J) = 2(S + γ2Ω⊤S−1Ω)−1 ⪯
2
c0γ2 I
and V ∗(L + γD−1
π J) = O(γ−2) →0. Conversely, if dim ker(J) ≥2, pick any v ∈ker(J) \ span(1)
and set f := (−L)v ∈L2
0(π) \ {0}; by Theorem 2.1(b), σ2(f, L + γD−1
π J) = σ2(f, L) > 0 for
all γ ∈R, so V ∗(L + γD−1
π J) ≥σ2(f, L)/∥f∥2
π > 0 cannot tend to 0. Because det(Ω(J)) is a
polynomial in the basis coordinates of J ∈Z1(G), if it does not vanish identically it is non-zero
on a Zariski-open dense subset of Z1(G).
(iii)⇒(iv): Let J ∈Z1(G) have rank(J) = n−1. Fix any vertex v ∈V (G) and let JG−v be the
(n −1) × (n −1) principal submatrix obtained by deleting row v and column v. Because J1 = 0


VORTICITY-IMMUNE SUBSPACES AND KIRCHHOFF CIRCULATION RANK
9
and 1⊤J = 0, row v is minus the sum of the other n −1 rows and column v is minus the sum of
the other n −1 columns. Deleting row v and column v therefore leaves the rank unchanged:
rank(J) = rank(JG−v)
∀v ∈V (G).
(13)
Since JG−v is a skew-symmetric matrix supported on G−v, Tutte’s theorem [14] yields rank(JG−v) ≤
2ν(G −v) (indeed, every non-zero term in the Pfaﬀian of a 2r × 2r principal submatrix corre-
sponds to a r-edge matching in G −v). Thus n −1 = rank(J) ≤2ν(G −v) ≤n −1, forcing
2ν(G −v) = n −1 for every v ∈V (G), i.e., G is factor-critical.
(iv)⇔(v): This is Lovász’s classical ear-decomposition theorem [11]: a graph G is factor-critical
if and only if there exists a sequence of subgraphs K1 = H0 ⊂H1 ⊂· · · ⊂Ht = G where each Hj
is obtained from Hj−1 by adding an odd ear Pj—a path of odd length 2mj + 1 (mj ≥0) whose
two endpoints xj, yj lie in V (Hj−1) (with xj = yj allowed when mj ≥1, forming a closed odd
cycle attached at xj) and whose 2mj internal vertices are disjoint from V (Hj−1).
(v)⇒(iii): We prove by induction on j = 0, 1, . . . , t that every Hj in the odd ear decomposition is
connected and admits Jj ∈Z1(Hj) with rank(Jj) = |V (Hj)|−1. For j = 0, H0 = K1 has |V (H0)|−
1 = 0 and J0 = 0 works trivially. Assume the claim holds for Hj−1 with circulation Jj−1 ∈
Z1(Hj−1) of rank |V (Hj−1)|−1, and let Hj = Hj−1∪Pj where Pj = (xj = u0, u1, . . . , u2m, u2m+1 =
yj) has 2m new internal vertices (m ≥0).
• If m = 0, then Pj is a single chord edge xjyj with no new vertices, so Jj := Jj−1 ∈
Z1(Hj−1) ⊆Z1(Hj) already satisfies rank(Jj) = |V (Hj−1)| −1 = |V (Hj)| −1.
• If m ≥1, since Hj−1 is connected there exists a simple path Qj in Hj−1 from yj to xj
(empty if xj = yj), so Cj := Pj ∪Qj is a simple cycle in Hj.
Let JCj ∈Z1(Hj) be
the unit circulation along Cj oriented u0 →u1 →· · · →u2m+1 →Qj →u0, and define
J(ε) := Jj−1 + εJCj ∈Z1(Hj) for ε > 0. Partitioning V (Hj) = V (Hj−1) ⊔{u1, . . . , u2m}
gives the block form
J(ε) =
Jj−1 + ε(JCj)HH
εB
−εB⊤
εAP2m

,
where AP2m ∈R2m×2m is the skew-symmetric adjacency matrix of the directed path u1 →
u2 →· · · →u2m (entries (AP2m)r,r+1 = +1, (AP2m)r+1,r = −1, 0 elsewhere). Expanding
det(AP2m) along row 1 gives det(AP2m) = det(AP2m−2) = · · · = det(AP2) = 1 ̸= 0, so
εAP2m is invertible for every ε > 0. By Schur-complement rank additivity,
rank(J(ε)) = rank(εAP2m) + rank

Jj−1 + ε
 (JCj)HH + BA−1
P2mB⊤
.
Because rank(Jj−1) = |V (Hj−1)| −1, some (|V (Hj−1)| −1) × (|V (Hj−1)| −1) minor of
Jj−1 is non-zero; by continuity of the determinant, this minor remains non-zero for all
suﬀiciently small ε > 0. Hence rank(J(ε)) ≥2m + (|V (Hj−1)| −1) = |V (Hj)| −1. Since
J(ε)1Hj = 0, rank(J(ε)) ≤|V (Hj)| −1, proving rank(J(ε)) = |V (Hj)| −1.
At j = t, this yields Jt ∈Z1(G) with rank(Jt) = n −1.
Proof of (b). Let J ∈Z1(G) be arbitrary. Then rank(Ω(J)) = rank(J) ≤ρcirc(G), so W :=
ker(Ω(J)) ⊆Rn−1 has dimension dim(W) ≥(n−1)−ρcirc(G) = d ≥1. Since S ≻0, the subspace
E := SW ⊆Rn−1 also has dim(E) ≥d. For every non-zero ˜f0 = Sy ∈E (y ∈W), Ω(J)y = 0
implies (S + Ω(J)⊤S−1Ω(J))y = Sy = ˜f0, whence (S + Ω(J)⊤S−1Ω(J))−1 ˜f0 = y = S−1 ˜f0 and
˜f⊤
0 Σ(L + D−1
π J) ˜f0
∥˜f0∥2
2
= 2 ˜f⊤
0 S−1 ˜f0
∥˜f0∥2
2
.
Ordering the eigenvalues of S−1 in non-decreasing order as µ1 ≤µ2 ≤· · · ≤µn−1 where µk =
1/λn+1−k(−L), the Courant–Fischer min-max theorem over the subspace E of dimension ≥d


10
LLUIS ERIKSSON
gives
V ∗(L + D−1
π J) ≥
max
˜f0∈E\{0}
2 ˜f⊤
0 S−1 ˜f0
∥˜f0∥2
2
≥2µd =
2
λn+1−d(−L) ≥
2
λmax(−L).
Proof of (c).
On K2k (k ≥2) with unit off-diagonal rates Lij = 1 (i ̸= j, conductances
wij =
1
2k, πi =
1
2k), we have −L = 2kI −11⊤, so every non-zero eigenvalue of −L equals 2k and
V ∗(L) =
2
2k = 1
k. Since 2k is even, νcirc(K2k) ≥1, so (12) yields V ∗(L + D−1
π J) ≥2/λmax(−L) =
1
k = V ∗(L) for every J ∈Z1(K2k) (and V ∗(L + D−1
π J) ≤V ∗(L) by (4), giving exact equality).
On the other hand, because K2k is complete, Z1(K2k) consists of all skew-symmetric matrices
on R2k annihilating 1. Given any f ∈L2
0(π) \ {0}, choose a non-zero vector u ∈1⊥orthogonal
to f (which exists since dim 1⊥= 2k −1 ≥3) and let Jf ∈Z1(K2k) be any skew-symmetric
matrix with ker(Jf) = span(1, u) (which exists since dim(span(1, u)⊥) = 2k −2 is even). Then
⟨f, v⟩π = 0 for all v ∈ker(Jf), so Theorem 2.1(b) gives lim|γ|→∞σ2(f, L + γD−1
π Jf) = 0.
□
We now analyze the Kirchhoff circulation rank ρcirc(G) for general (non-factor-critical) graphs
and establish how Kirchhoff’s conservation law strictly separates ρcirc(G) from Tutte’s uncon-
strained skew-symmetric rank 2ν(G).
Theorem 4.3 (Block–Tutte upper bound and Kirchhoff obstruction separations). Let G = (V, E)
be any finite simple graph.
(a) Block–Tutte upper bound.
ρcirc(G) ≤
X
B∈B(G)
|B|≥3
2 min
v∈V (B) ν(B −v).
(14)
(b) Independent-set Kirchhoff obstruction.
Let I ⊊V be any non-empty independent set
containing no isolated vertices, let S := NG(I), and let c(I, S) denote the number of
connected components of the bipartite edge-induced subgraph G[I, S] consisting of all edges
between I and S. Then
ρcirc(G) ≤2
|V \ I| + |S| −c(I, S) −1
2

.
(15)
(c) Bipartite doubly-zero-sum cover obstruction. If G = (A ⊔B, E) is bipartite and X ⊊A
is a non-empty subset such that A \ X has no isolated vertices, let Y ′ := NG(A \ X) ⊆B
and let c(A \ X, Y ′) be the number of connected components of G[A \ X, Y ′]. Then
ρcirc(G) ≤2
 |X| −1 + |Y ′| −c(A \ X, Y ′)

,
(16)
and symmetrically with A and B interchanged.
(d) Strict separation at n = 8 and larger 2-connected examples. Equality in (14) fails strictly
already at n = 8 for both 2-connected bipartite and 2-connected non-bipartite graphs:
• (n = 8, bipartite G8): on A = {1, 2, 3, 4} and B = {5, 6, 7, 8} with edge set ({1, 2} ×
{5, 6, 7, 8}) ∪({3, 4} × {5, 6}), G8 is 2-connected with 2 minv ν(G8 −v) = 6 yet
ρcirc(G8) = 4;
• (n = 8, non-bipartite G′
8): adjoining edge {1, 2} to G8 yields a 2-connected non-
bipartite graph with 2 minv ν(G′
8 −v) = 6 yet ρcirc(G′
8) = 4.
Strict separation also holds in the larger 2-connected examples ring(2K2,3) (n = 10, bipar-
tite, ρcirc = 4 < 6), ring(3Copp
4
) (n = 12, non-bipartite, ρcirc = 8 < 10), and 3Copp
4
+ 2
(n = 14, bipartite, ρcirc = 8 < 10).
Proof. Proof of (a).
Since every simple cycle of G lies inside a single block B ∈B(G) with
|B| ≥3, we have Z1(G) = L
|B|≥3 Z1(B).
Writing J = P
|B|≥3 JB (JB ∈Z1(B) extended


VORTICITY-IMMUNE SUBSPACES AND KIRCHHOFF CIRCULATION RANK
11
by zeros) yields rank(J) ≤P
|B|≥3 rank(JB). On each block B, (13) and Tutte’s theorem give
rank(JB) = rank((JB)B−v) ≤2ν(B −v) for every v ∈V (B); taking the minimum over v ∈V (B)
proves (14).
Proof of (b). Fix J ∈Z1(G). Because I is an independent set, JII = 0 and every row i ∈I has
support contained in S = NG(I). Partition G[I, S] into its c := c(I, S) connected components
(I1⊔S1), . . . , (Ic⊔Sc). Since I has no isolated vertices and S = NG(I), the sets S1, . . . , Sc partition
S into non-empty disjoint subsets. For each r ∈{1, . . . , c} and each i ∈Ir, the condition (J1)i = 0
reads P
s∈Sr Jis = 0, so row i lies in 1⊥
Sr ⊂RSr (dimension |Sr| −1). Hence
rank(JI,S) ≤
c
X
r=1
(|Sr| −1) = |S| −c(I, S).
By skew-symmetry JS,I = −J⊤
I,S, dim ker(JS,I) = |I| −rank(JI,S) ≥|I| −|S| + c(I, S). Every
vector w ∈ker(JS,I) extends by zeros on V \ I to a vector (0V \I, w) ∈ker(J) (since JII = 0 and
JV \(I∪S),I = 0). Because V \ I ̸= ∅, the all-ones vector 1 ∈ker(J) is linearly independent of
{0V \I} × ker(JS,I), whence
dim ker(J) ≥|I| −|S| + c(I, S) + 1.
Thus rank(J) = |V | −dim ker(J) ≤|V \ I| + |S| −c(I, S) −1, and because rank(J) is even, (15)
follows.
Proof of (c). On a bipartite graph G = (A ⊔B, E), every J ∈Z1(G) has block form J =
 0
F
−F ⊤0

with rank(J) = 2 rank(F), F1B = 0, and F ⊤1A = 0. Partition the rows of F into
X and A \ X.
By the same component-wise row-sum bound as in Part (b), rank(FA\X,·) =
rank(FA\X,Y ′) ≤|Y ′| −c(A \ X, Y ′). Moreover, F ⊤1A = 0 gives P
x∈X rx = −P
a∈A\X ra ∈
rowspan(FA\X,·), where ri denotes row i of F. Thus the |X| rows of FX,· contribute at most |X|−1
linearly independent rows beyond rowspan(FA\X,·), proving rank(F) ≤(|X|−1)+|Y ′|−c(A\X, Y ′)
and hence (16).
Proof of (d).
• Minimal bipartite separation G8 (n = 8): G8 is 2-connected because deleting any vertex
leaves a connected graph. For every v ∈V (G8), |V (G8 −v)| = 7 implies ν(G8 −v) ≤3,
and explicit 3-edge matchings across the four automorphism orbits achieve ν(G8 −v) =
3: for v ∈{1, 2} (say v = 1), {(2, 7), (3, 5), (4, 6)}; for v = 3, {(1, 7), (2, 8), (4, 5)}; for
v = 5, {(1, 7), (2, 8), (3, 6)}; for v = 7, {(1, 8), (2, 5), (3, 6)}. Thus 2 minv ν(G8 −v) = 6.
By (16) with X = {1, 2} (A \ X = {3, 4}, Y ′ = {5, 6}, c(A \ X, Y ′) = 1), ρcirc(G8) ≤
2(2 −1 + 2 −1) = 4. Conversely, G8 contains the 6-cycle C = (1, 5, 3, 6, 2, 7), whose
unit circulation JC ∈Z1(G8) has rank(JC) = 6 −2 = 4 (since on an even cycle C2k,
ker(JC2k) = span(1C, vbip) has dimension 2 on V (C)); hence ρcirc(G8) = 4 < 6.
• Minimal non-bipartite separation G′
8 = G8 + {1, 2} (n = 8): G′
8 is 2-connected and non-
bipartite (triangle 1 −2 −5), with 3 = ν(G8 −v) ≤ν(G′
8 −v) ≤3 for every v, so
2 minv ν(G′
8 −v) = 6. Applying (15) to the independent set I = {3, 4, 7, 8} (S = NG′
8(I) =
{1, 2, 5, 6}, where G′
8[I, S] splits into two connected components {3, 4, 5, 6} and {7, 8, 1, 2},
so c(I, S) = 2) yields ρcirc(G′
8) ≤2⌊(4 + 4 −2 −1)/2⌋= 4. Since Z1(G8) ⊆Z1(G′
8),
ρcirc(G′
8) ≥ρcirc(G8) = 4, proving ρcirc(G′
8) = 4 < 6.
• Larger 2-connected examples (n = 10, 12, 14): (i) On ring(2K2,3) (n = 10, two copies
of K2,3 on {0, 1} × {2, 3, 4} and {5, 6} × {7, 8, 9} linked by {0, 5}, {1, 6}, bipartite with
A = {0, 1, 7, 8, 9}, B = {5, 6, 2, 3, 4}), for v = 0 the set {1, 5, 6} is a 3-vertex cover of G−0,
so ν(G −0) ≤3, and matching {(1, 2), (5, 7), (6, 8)} attains ν(G −0) = 3 (while deleting
any v ∈{2, 3, 4, 7, 8, 9}, say v = 2, admits the 4-matching {(0, 3), (1, 4), (5, 7), (6, 8)});
hence 2 minv ν(G−v) = 6. By (16) with X = {0, 1} (A\X = {7, 8, 9}, Y ′ = {5, 6}, c = 1),


12
LLUIS ERIKSSON
ρcirc ≤4, attained by two vertex-disjoint 4-cycles (0, 2, 1, 3) and (5, 7, 6, 8) (2 + 2 = 4).
(ii) On ring(3Copp
4
) (n = 12, three 4-cycles (ak, bk, ck, dk), k = 1, 2, 3, linked by {c1, a2},
{c2, a3}, {c3, a1}), every G −v has 11 vertices (ν ≤5) and admits a 5-matching: for v =
a1, {(b1, c1), (a2, b2), (c2, d2), (a3, b3), (c3, d3)}; for v = b1, {(a1, d1), (c1, a2), (b2, c2), (a3, b3),
(c3, d3)}; and symmetrically for c1, d1. Thus 2 minv ν(G −v) = 10. By (15) with I =
{b1, d1, b2, d2, b3, d3} (S = {a1, c1, a2, c2, a3, c3}, c(I, S) = 3), ρcirc ≤2⌊(6+6−3−1)/2⌋= 8.
Conversely, the single odd 9-cycle (a1, b1, c1, a2, b2, c2, a3, b3, c3) carries a unit circulation
of exact rank 9 −1 = 8, proving ρcirc = 8 < 10. (iii) On 3Copp
4
+ 2 (n = 14, three 4-cycles
(ak, bk, ck, dk), k = 1, 2, 3, attached to two hubs 0, 1 via {0, ak}, {1, ck}, bipartite with
A = {0, 1, b1, d1, b2, d2, b3, d3} and B = {a1, c1, a2, c2, a3, c3}), deleting any b ∈B leaves 5
vertices in B, so ν(G−b) ≤5, while every G−v admits a 5-matching: for v = a1, {(b1, c1),
(a2, b2), (c2, d2), (a3, b3), (c3, d3)}; for v = 0, {(a1, b1), (c1, d1), (a2, b2), (c2, d2), (a3, b3)}; and
for v = b1, {(0, a1), (1, c1), (a2, b2), (c2, d2), (a3, b3)}. Hence 2 minv ν(G −v) = 10. By (16)
with X = {0, 1} (Y ′ = B, |Y ′| = 6, c(A \ X, B) = 3), ρcirc ≤2(1 + 6 −3) = 8. Conversely,
the vertex-disjoint union of the 8-cycle (0, a1, b1, c1, 1, c2, b2, a2) (rank 6) and the 4-cycle
(a3, b3, c3, d3) (rank 2) gives ρcirc = 8 < 10.
□
Remark 4.4 (Computational minimality of n = 8). Exhaustive Graph Atlas verification in Sec-
tion 6 confirms that equality holds in the Block–Tutte bound (14) for all 1,252 vertex-non-empty
simple graphs on 1 ≤|V | ≤7 vertices (comprising 1,245 edge-non-empty graphs and 7 edgeless
graphs).
Together with Theorem 4.3(d), this shows computationally that n = 8 is the exact
minimal order of strict separation for both bipartite and non-bipartite graphs.
5. Markov-Admissible Acceleration on Cycles: Exact Chebyshev Trace and
Bottleneck Decoupling
Within the physical Markov-admissible polytope M(L, π) = {|Jij| ≤wij}, Kirchhoff’s conser-
vation law couples edge capacities globally across cycles. We analyze both the uniform cycle Cn
(which attains the holding-time floor of Theorem 2.1(c)) and the bottleneck cycle Cn(δ), revealing
a stark decoupling between spectral-gap acceleration and asymptotic-variance reduction.
Theorem 5.1 (Exact Chebyshev trace on Cn and spectral-gap vs. variance decoupling). Consider
the uniform continuous-time random walk on Cn (n ≥3) with πi = 1
n, conductances wi,i+1 = 1
n
(so reversible rates are Li,i±1 = 1, exit rate q = 2), and Markov-admissible vorticity Qγ =
L + γD−1
π Jcyc ∈M(L, π) (γ ∈[−1, 1], clockwise rate 1 + γ, counterclockwise rate 1 −γ).
(a) Zero spectral-gap gain with quadratic variance collapse. For every γ ∈[−1, 1], the spectral
gap γspec(Qγ) := minλ∈σ(−Qγ)\{0} Re λ is identically constant:
γspec(Qγ) = 2
 1 −cos 2π
n

= γspec(L).
In contrast, the worst-case asymptotic variance is
V ∗(Qγ) =
1
1 + γ2 −(1 −γ2) cos(2π/n),
(17)
which drops from V ∗(L) =
1
1−cos(2π/n) ∼
n2
2π2 at γ = 0 down to the exact holding-time
Loewner floor V ∗(Q±1) = 1
2 at |γ| = 1 (a speedup of
2
1−cos(2π/n) ∼n2
π2 ).
(b) Exact Chebyshev closed form for the total asymptotic variance. For every n ≥3 and
every γ ∈(0, 1), setting r := 1−γ
1+γ ∈(0, 1),
TrL2
0(π)
 Σ(Qγ)

=
n−1
X
k=1
1
1 + γ2 −(1 −γ2) cos(2πk/n) =
n
2γ
1 + rn
1 −rn −
1
2γ2 ,
(18)


VORTICITY-IMMUNE SUBSPACES AND KIRCHHOFF CIRCULATION RANK
13
which interpolates smoothly between TrL2
0(π)(Σ(L)) = n2−1
6
as γ →0+ and TrL2
0(π)(Σ(Q1)) =
n−1
2
as γ →1−(an asymptotic reduction factor of n+1
3 ).
(c) Kirchhoff bottleneck choking and spectral-gap enhancement on Cn(δ). Let Cn(δ) (n ≥4,
δ ∈(0, 1)) have uniform stationary measure πi = 1
n, conductances w0,n−1 = δ
n on edge
{0, n −1} and wj,j+1 =
1
n on the remaining n −1 edges, and let Jcyc ∈Z1(Cn) be
the clockwise circulation with (Jcyc)j,j+1 = 1
n, (Jcyc)j+1,j = −1
n (indices modulo n), so
eJ0 := D−1
π Jcyc has entries ±1 along Cn. Then Kirchhoff’s law J1 = 0 forces |Jij| ≤δ/n
on every edge simultaneously, so maxQ∈M(L,π)(V ∗(L) −V ∗(Q)) = O(δ2) as δ →0+.
Conversely, for every fixed δ ∈(0, 1) the Fiedler eigenvalue λ2(−L(δ)) is simple with unit
eigenvector v2 ∈1⊥satisfying eJ0v2 ̸= 0, and for all suﬀiciently small |γ| the spectral gap
γspec(L(δ) + γ eJ0) is attained by the perturbed real eigenvalue λ2(γ) with strictly positive
curvature
d2
dγ2

γ=0
γspec
 L(δ) + γ eJ0

= 2
n
X
k=3
 v⊤
k eJ0v2
2
λk(−L(δ)) −λ2(−L(δ)) > 0,
where {v2, . . . , vn} is an orthonormal eigenbasis of −L(δ) on 1⊥.
Proof. Proof of (a). The operators −L and D−1
π Jcyc are circulant matrices simultaneously di-
agonalized by the discrete Fourier modes ek(j) = e2πijk/n (k = 0, 1, . . . , n −1), with eigen-
values µk(γ) = 2(1 −cos θk) −2iγ sin θk for −Qγ = −L −γD−1
π Jcyc (θk = 2πk/n).
Hence
Re µk(γ) = 2(1 −cos θk) is independent of γ, giving γspec(Qγ) = 2(1 −cos 2π
n ). For k ≥1, the
eigenvalue of Σ(Qγ) = 2 Sym((−Qγ)−1) is
2 Re
1
µk(γ) =
4(1 −cos θk)
4(1 −cos θk)2 + 4γ2 sin2 θk
=
1
(1 −cos θk) + γ2(1 + cos θk) =
1
1 + γ2 −(1 −γ2) cos θk
,
whose maximum over k = 1, . . . , n −1 is attained at k = 1 (since 1 −γ2 ≥0), yielding (17).
Proof of (b). Fix γ ∈(0, 1) and r = 1−γ
1+γ ∈(0, 1). Observe that for every θ ∈R,
|eiθ −r|2 = 1 + r2 −2r cos θ =
2
(1 + γ)2

1 + γ2 −(1 −γ2) cos θ

,
while 1 −r2 =
4γ
(1+γ)2 . Therefore,
1
1 + γ2 −(1 −γ2) cos θ =
1
2γ
1 −r2
|eiθ −r|2 =
1
2γ Re
eiθ + r
eiθ −r

.
Logarithmic differentiation of zn −1 = Qn−1
k=0(z −e2πik/n) at z = r ∈(0, 1) gives Pn−1
k=0
r
r−e2πik/n =
nrn
rn−1, whence
n−1
X
k=0
e2πik/n + r
e2πik/n −r =
n−1
X
k=0

1 −
2r
r −e2πik/n

= n −2nrn
rn −1 = n 1 + rn
1 −rn .
Multiplying by
1
2γ and subtracting the k = 0 summand
1
1+γ2−(1−γ2) =
1
2γ2 yields (18). Taking
γ →1−(r →0+) gives n−1
2 ; expanding r = e−2γ−2
3 γ3+O(γ5) as γ →0+ recovers n2−1
6
.
Proof of (c). On Cn(δ) (n ≥4, δ ∈(0, 1)), dim Z1(Cn) = 1, so every J ∈Z1(Cn) has the form
J = γJcyc, and |J0,n−1| ≤w0,n−1 = δ/n forces |γ| ≤δ. Letting Ω0 := U ⊤eJ0U ∈R(n−1)×(n−1)
(since πi = 1
n, D−1/2
π
JcycD−1/2
π
= eJ0), Theorem 2.1(a) gives Σ(Qγ) = 2(S(δ) + γ2Ω⊤
0 S(δ)−1Ω0)−1,


14
LLUIS ERIKSSON
where λ2(S(δ)) ≥λ2(Spath) > 0 uniformly as δ →0+ (removing {0, n −1} leaves the connected
path Pn); hence V ∗(L) −V ∗(Qγ) = O(δ2).
For the spectral gap: by reflection symmetry j 7→n −1 −j of Cn(δ), −L(δ) = Spath + δ(e0 −
en−1)(e0 −en−1)⊤decomposes into even (symmetric) and odd (antisymmetric) subspaces on 1⊥.
On the even subspace, (e0−en−1)⊤v = 0, so every even eigenvalue is independent of δ and coincides
with the even eigenvalues of Pn (smallest non-zero even eigenvalue 2(1−cos 2π
n )). On the odd sub-
space, let λodd(δ) be the lowest eigenvalue and v(δ) a unit odd eigenvector. By oddness, v(δ)n−1 =
−v(δ)0, so (e0 −en−1)⊤v(δ) = 2v(δ)0. If v(δ)0 = 0 for some δ ∈[0, 1], then v(δ)n−1 = 0 as well,
and the row-0 eigenvalue equation (−L(δ)v(δ))0 = (1 + δ)v(δ)0 −v(δ)1 −δv(δ)n−1 = λodd(δ)v(δ)0
forces v(δ)1 = 0; inductively, the row-j equation 2v(δ)j −v(δ)j−1 −v(δ)j+1 = λodd(δ)v(δ)j forces
v(δ)j+1 = 0 for all j, contradicting v(δ) ̸= 0. Thus (e0−en−1)⊤v(δ) ̸= 0 for every δ ∈[0, 1]. By the
variational characterization of the minimum eigenvalue, λodd(δ) is strictly increasing on [0, 1] (for
any 0 ≤δ1 < δ2 ≤1, λodd(δ1) ≤v(δ2)⊤(−L(δ1))v(δ2) = λodd(δ2)−(δ2 −δ1)((e0 −en−1)⊤v(δ2))2 <
λodd(δ2)). Since λodd(1) = 2(1 −cos 2π
n ) (where the lowest odd and even modes meet on the
uniform cycle Cn), we have λodd(δ) < 2(1 −cos 2π
n ) for every δ ∈(0, 1).
Moreover, because
−L(δ) = Spath + δ(e0 −en−1)(e0 −en−1)⊤⪰Spath on the odd subspace and the odd eigenvalues
of the path Laplacian Spath are 2(1 −cos (2m−1)π
n
) (m = 1, . . . , ⌊n/2⌋), Weyl’s monotonicity the-
orem implies that the second odd eigenvalue satisfies λodd,2(δ) ≥2(1 −cos 3π
n ) > 2(1 −cos 2π
n )
for every n ≥4. Combining this with the lowest non-zero even eigenvalue 2(1 −cos 2π
n ) yields
λ2(δ) := λodd(δ) < 2(1 −cos 2π
n ) ≤λ3(δ) for every δ ∈(0, 1)—proving λ2(δ) is simple with unit
eigenvector v2 = v(δ) ∈1⊥. Moreover, λ2(δ) < 2(1 −cos 2π
n ) ≤2 for all n ≥4, whereas for even
n ≥4 the unique direction in ker( eJ0) ∩1⊥is vbip ((vbip)j = (−1)j), whose Rayleigh quotient is
v⊤
bip(−L(δ))vbip
∥vbip∥2
2
= 4(n−1)+4δ
n
> 3 > 2 > λ2(δ) (and for odd n, ker( eJ0) ∩1⊥= {0}). Hence eJ0v2 ̸= 0.
In Rn−1 with ˜vk := U ⊤vk (k = 2, . . . , n), λ2(δ) is a simple real eigenvalue of S(δ) −γΩ0 at γ = 0,
strictly smaller than λ3(δ) ≤· · · ≤λn(δ); by continuity of eigenvalues in γ, for all suﬀiciently
small |γ| the perturbed real analytic eigenvalue λ2(γ) strictly minimizes Re λ over σ(S(δ) −γΩ0)
(so γspec(L(δ)+γ eJ0) = λ2(γ)), and second-order Rayleigh–Schrödinger perturbation theory yields
λ′
2(0) = −˜v⊤
2 Ω0˜v2 = 0 and λ′′
2(0) = 2 Pn
k=3
(˜v⊤
k Ω0˜v2)2
λk−λ2
= 2 Pn
k=3
(v⊤
k e
J0v2)2
λk−λ2
> 0.
□
6. High-Precision Numerical and Exhaustive Verification
All five theorems have been verified via our reproducible Python suite (the verification script
verify_kirchhoff_vorticity.py and pytest suite test_kirchhoff_vorticity.py in the archived
repository):
• Theorem 2.1: Across 25 random connected weighted graphs (n ∈[5, 10]) with random
Dirichlet stationary measures π and random Markov-admissible vorticities J ∈M(L, π),
the Schur-complement formula (4) and holding-time decomposition (6) match direct Pois-
son solutions to maximum relative error 2.78 × 10−15 and 2.95 × 10−15, respectively, and
the shorted limit (5) matches γ = 104 to 1.05 × 10−8.
• Theorems 3.1, 4.2, and 4.3(a) (Remark 4.4): Exhaustive testing over all 1,252 vertex-
non-empty non-isomorphic graphs in the NetworkX Graph Atlas (1 ≤n ≤7, comprising
1,245 edge-non-empty graphs and 7 edgeless graphs, including 994 connected graphs on
3 ≤n ≤7 vertices, of which 431 are factor-critical) plus 213 connected Erdős–Rényi
graphs (5 ≤n ≤13, 75 factor-critical) yields zero mismatches for dim I(G) = c(G) +
bbridge(G) + bbip(G), zero mismatches for the factor-criticality equivalence ρcirc(G) =
n −1
⇐⇒
G factor-critical, and zero mismatches for exactness of the Block–Tutte
bound (14) across all n ≤7.


VORTICITY-IMMUNE SUBSPACES AND KIRCHHOFF CIRCULATION RANK
15
10−2
10−1
100
101
102
103
Vorticity strength γ (normalized ‖Ω‖2 = 1)
10−7
10−6
10−5
10−4
10−3
10−2
10−1
100
Normalized worst-case variance V * (L + γD−1
π J)/V * (L)
(a) Factor-Critical Collapse (O(γ−2)) vs. Floors
C5 (factor-critical, n = 5)
K5 (factor-critical, n = 5)
K4 (even, n = 4, νcirc = 1)
K2, 5 + e (odd non-FC, n = 7, νcirc = 4)
Q3 (bipartite, n = 8, νcirc = 1)
Petersen (even, n = 10, νcirc = 1)
K5
K4
G8
G0
8
K4−K4−K4
ring(2K2, 3)
ring(3C
opp
4
)
3C
opp
4
+ 2
0
2
4
6
8
10
12
14
Maximum skew-symmetric rank
(b) Kirchhoff Rank Hierarchy & Strict Separations
Unconstrained Tutte 2ν(G)
Block–Tutte bound ∑2min
v
ν(B −v)
Exact Kirchhoff rank ρcirc(G)
Figure 1. (a) Normalized worst-case asymptotic variance V ∗(L+γD−1
π J)/V ∗(L)
along a generic circulation J ∈Z1(G) (normalized to ∥Ω∥2 = 1): factor-critical
graphs (C5, K5) collapse as O(γ−2), whereas non-factor-critical graphs (K4, odd
non-FC K2,5+e, bipartite Q3, Petersen) saturate at strictly positive floors governed
by Theorem 4.2(b). (b) Hierarchy comparing unconstrained Tutte rank 2ν(G), the
Block–Tutte bound (14), and exact Kirchhoff circulation rank ρcirc(G), highlighting
the minimal strict separations at n = 8 (G8, G′
8) and larger 2-connected examples
at n = 10, 12, 14 (Theorem 4.3(d)).
0.0
0.2
0.4
0.6
0.8
1.0
Markov-admissible vorticity γ ∈[0, 1]
10−1
100
Normalized total variance Tr(Σ(Qγ))/Tr(Σ(L))
(a) Exact Chebyshev Trace Collapse on Cn
C6 (floor 3/(n + 1) = 0.429)
C12 (floor 3/(n + 1) = 0.231)
C25 (floor 3/(n + 1) = 0.115)
C60 (floor 3/(n + 1) = 0.049)
0.0
0.2
0.4
0.6
0.8
1.0
Bottleneck edge conductance δ ∈(0, 1] on C10(δ)
2
4
6
8
10
Worst-case variance speedup V * (L)/V * (Qδ)
(b) Spectral-Gap vs. Variance Decoupling on C10(δ)
Variance speedup V * (L)/V * (Qδ)
Spectral gap ratio γ(Qδ)/γ(L)
1.0
1.1
1.2
1.3
1.4
1.5
1.6
1.7
Spectral gap ratio γ(Qδ)/γ(L)
Figure 2. (a) Exact Chebyshev trace collapse (18) on uniform cycles Cn across
γ ∈(0, 1], approaching the holding-time floor 3/(n + 1) with zero spectral-gap
gain. (b) Spectral-gap vs. variance decoupling on the bottleneck cycle C10(δ) (The-
orem 5.1(c)): maximal Markov-admissible vorticity |γ| = δ boosts the spectral gap
by up to +66% near δ ≈0.11 while variance speedup grows monotonically from 1
to 10.47× as δ →1.
• Theorem 5.1: The Chebyshev trace formula (18) matches direct summation across
n ∈{6, 10, 20, 50} and γ ∈{0.1, 0.5, 0.9, 1.0} in 50-digit mpmath arithmetic to maximum
absolute error 4.11 × 10−48.


16
LLUIS ERIKSSON
Table 1. Exact invariants and large-vorticity (γ = 104, generic J ∈Z1(G) nor-
malized to ∥Ω(J)∥2 = 1, matching Figure 1(a)) worst-case asymptotic variance
V ∗across canonical topologies (unit conductances wij = 1, uniform πi = 1/n, re-
versible generator L = n(W −Dw)). Here K2,5 +e adds an edge inside the 2-vertex
part of K2,5, K4-K4-K4 is the linear chain of three K4 cliques sharing two distinct
cut-vertices, and G8, G′
8, ring(2K2,3), ring(3Copp
4
), 3Copp
4
+ 2 are defined in Theo-
rem 4.3(d).
Graph G
n
FC
dim I
ρcirc
BT UB
νcirc
V ∗(L)
CF Floor
V ∗(γ = 104)
C5
5
Yes
1
4
4
0
0.289443
0.000000
9.47 × 10−7
K5
5
Yes
1
4
4
0
0.080000
0.000000
4.45 × 10−5
C6
6
No
2
4
4
1
0.333333
0.083333
0.083333
K4
4
No
1
2
2
1
0.125000
0.125000
0.125000
K2,3
5
No
2
2
2
2
0.200000
0.133333
0.200000
K2,5 + e
7
No
1
2
2
4
0.142857
0.142857
0.142857
Q3
8
No
2
6
6
1
0.125000
0.041667
0.041667
G8
8
No
2
4
6
3
0.213388
0.062500
0.158608
G′
8
8
No
1
4
6
3
0.213388
0.062500
0.166032
Petersen
10
No
1
8
8
1
0.100000
0.040000
0.048569
K4-K4-K4
10
No
1
6
6
3
0.373205
0.050000
0.088183
ring(2K2,3)
10
No
2
4
6
5
0.318614
0.100000
0.111702
ring(3Copp
4
)
12
No
1
8
10
3
0.343032
0.041667
0.083341
3Copp
4
+ 2
14
No
2
8
10
5
0.325825
0.047619
0.107373
Table 2. Spectral-gap vs. asymptotic-variance decoupling on the bottleneck cycle
C10(δ) under maximal Markov-admissible vorticity |γ| = δ (rate 1 on 9 edges, rate
δ on edge {0, 9}).
δ
V ∗(L)
V ∗(Qδ)
Speedup V ∗(L)/V ∗(Qδ)
γspec(L)
γspec(Qδ)
Gap gain
0.01
18.939000
18.882866
1.002973
0.105602
0.106023
+0.399%
0.05
14.846865
14.013378
1.059478
0.134709
0.147239
+9.302%
0.10
11.955287
9.997396
1.195840
0.167290
0.271946
+62.559%
0.25
8.233516
4.374473
1.882173
0.242910
0.319848
+31.674%
0.50
6.299353
1.659680
3.795522
0.317493
0.353573
+11.364%
0.75
5.589060
0.839760
6.655547
0.357842
0.370757
+3.609%
1.00
5.236068
0.500000
10.472136
0.381966
0.381966
+0.000%
7. Open Questions
Two natural algebraic-combinatorial questions emerge from our results:
(1) Exact min-max formula for ρcirc(G): Theorem 4.2 characterizes exactly when ρcirc(G) =
n −1, and Theorem 4.3 together with Remark 4.4 shows that the Block–Tutte bound is
tight across all n ≤7 graphs but fails strictly starting at n = 8. Is there a polynomial-time
combinatorial min-max formula (generalizing Tutte–Berge and Edmonds–Lovász matroid
parity) determining ρcirc(G) for every finite graph G?
(2) Per-observable attainability of the universal immune floor: Theorem 3.1(c) proves σ2(f, L+
D−1
π J) ≥2∥P E
I(G)(−L)−1f∥2
E for all f and J, with exact per-observable attainability
proved on factor-critical graphs and even complete graphs K2k (and verified numerically on


VORTICITY-IMMUNE SUBSPACES AND KIRCHHOFF CIRCULATION RANK
17
all tested graphs including ring(2K2,3) and ring(3Copp
4
)). Does S
J∈Z1(G) im(J) = I(G)⊥
hold for every finite graph G?
References
[1] J. Bierkens, Non-reversible Metropolis–Hastings, Stat. Comput. 26 (2016), 1213–1228.
[2] R. Diestel, Graph Theory, 5th ed., Graduate Texts in Mathematics, vol. 173, Springer, Berlin, 2017.
[3] B. Franke, C.-R. Hwang, H.-M. Pai, and S.-J. Sheu, The behavior of the spectral gap under growing drift, Trans.
Amer. Math. Soc. 362 (2010), 1325–1350.
[4] T. Gallai, Neuer Beweis eines Tutte’schen Satzes, Magyar Tud. Akad. Mat. Kutató Int. Közl. 8 (1963), 135–139.
[5] M. I. Gordin, The central limit theorem for stationary processes, Dokl. Akad. Nauk SSSR 188 (1969), 739–741.
[6] C.-R. Hwang, S.-Y. Hwang-Ma, and S.-J. Sheu, Accelerating Gaussian diffusions, Ann. Appl. Probab. 3 (1993),
897–913.
[7] C.-R. Hwang, S.-Y. Hwang-Ma, and S.-J. Sheu, Accelerating diffusions, Ann. Appl. Probab. 15 (2005), 1433–
1444.
[8] C.-R. Hwang, R. Normand, and S.-J. Wu, Variance reduction for diffusions, Stochastic Process. Appl. 125
(2015), 3522–3540.
[9] M. Kaiser, R. L. Jack, and J. Zimmer, Acceleration of convergence to equilibrium in Markov chains by breaking
detailed balance, J. Stat. Phys. 168 (2017), 619–642.
[10] C. Kipnis and S. R. S. Varadhan, Central limit theorem for additive functionals of reversible Markov processes
and applications to simple exclusions, Comm. Math. Phys. 104 (1986), 1–19.
[11] L. Lovász, A note on factor-critical graphs, Studia Sci. Math. Hungar. 7 (1972), 279–280.
[12] L. Rey-Bellet and K. Spiliopoulos, Irreversible Langevin samplers and variance reduction: a large deviations
approach, Nonlinearity 28 (2015), 2081–2103.
[13] Y. Sun, F. Gomez, and J. Schmidhuber, Improving the asymptotic performance of Markov chain Monte-Carlo
by inserting vortices, Adv. Neural Inf. Process. Syst. 23 (2010), 2235–2243.
[14] W. T. Tutte, The factorization of linear graphs, J. London Math. Soc. 22 (1947), 107–111.
Independent Researcher
Email address: editor@airr.science
