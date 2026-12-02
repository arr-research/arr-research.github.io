# Cartesian Ratio-Matching Closure, Kernel-Projection Obstructions, and E_r-Equitable Complex Seidel-Switching Families for Distance Spectrum {rho, 0, -c}

- **AIRR ID:** `ARR-2026-50GYXTNMTH87HTDY` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

Motivated by the classification problem of Koolen, Hayat, and Iqbal (2016) and the recent preprint of Suil O (arXiv:2611.00126, 2026) on connected graphs whose distance matrix has exactly three distinct eigenvalues {rho, 0, -c} (denoted D_3^0), we establish three structural results governing Cartesian products and E_r-equitable Seidel switchings. First, we prove the exact Cartesian ratio-matching semigroup law: a Cartesian product G_1 sq ... sq G_k of transmission-regular graphs in D_{<=3}^0 lies in D_3^0 if and only if all factors share a single rational distance-scaling ratio gamma = c_i / n_i, generating infinite families of non-distance-regular D_3^0 graphs of arbitrary diameter and four-generator distance-cospectral non-isomorphic pairs at gamma = 1/4. Second, we prove an unconditional kernel-projection no-go obstruction: whenever P_{ker(D(G_2))} 1_{n_2} != 0, every Cartesian product G_1 sq G_2 (n_1, n_2 >= 2) has at least two strictly positive distance eigenvalues and never lies in D_3^0; we compute exact projections 1/81 and 1/99 for Suil O's G_36^Sw and G_55^Sw and prove Diophantine tuning rigidity even when P_ker 1_{n_2} = 0. Third, for Hermitian complex-unitary Seidel deformations D(G, sigma_theta) = (3/2)(J_n - I_n) + (1/2) sigma_theta S(G) sigma_theta^* on E_r(A)-equitable subsets of diameter-2 strongly regular graphs with s = -2, we prove a universal phase master theorem and completely classify all E_r(A)-equitable switchings realizing the shifted spectrum on K_t sq K_t (p parallel lines) and T(m) (maximal cliques K_{m-1}), proving cos(theta*)(t,p) = 1 - 4t(t-1)/(3(t-2)p(t-p)) and cos(theta*)(m) = -(m+7)/(3(m-5)), showing (4,2), (6,1)/(6,5), and m=11 are the unique real shifted solutions while complex families hit Eisenstein points at (18,1) and m=29 with shared tetrahedral limit -1/3 (and an unshifted isospectral circle at m=5). All cleared scalar identities, inequalities, kernel projections, and a 10x10 Petersen cubic are verified in constructive Lean 4.36.0 and zero-float exact-rational/quadratic-field Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Cartesian Ratio-Matching Closure, Kernel-Projection
Obstructions, and Er-Equitable Complex
Seidel-Switching Families for Distance Spectrum
{ρ, 0, −c}
Lluis Eriksson∗
December 2, 2026
Abstract
Motivated by the classiﬁcation problem of Koolen, Hayat, and Iqbal (2016) and the re-
cent breakthrough of Suil O (arXiv:2611.00126, 2026) on connected graphs whose distance
matrix has exactly three distinct eigenvalues {ρ, 0, −c} (denoted D0 3 ), we establish three struc-
tural results governing Cartesian products and Er -equitable Seidel switchings. First, we
prove the exact Cartesian ratio-matching semigroup law (Theorem 2.1): a Cartesian prod-
uct G1 □ · · · □ Gk of transmission-regular graphs in D0 ≤3 lies in D0 3 if and only if all factors
share a single rational distance-scaling ratio γ = ci/ni. This generates inﬁnite families of
non-distance-regular D0 3 graphs of arbitrary diameter—including K □a k □ Kk[2]□b (γ = 1/k),
P □a □ P □b (γ = 3/10), and four-generator distance-cospectral families at γ = 1/4 built
from {K4, K4[2], Clebsch, Shrikhande}. Second, we prove a kernel-projection no-go obstruc-
tion (Theorem 2.3): whenever a connected graph G2 (n2 ≥ 2) has nonzero all-ones projection
onto ker(D(G2)), every Cartesian product G1 □ G2 with any connected G1 (n1 ≥ 2) has
at least two strictly positive distance eigenvalues and therefore never lies in D0 3 . We com-
pute the exact closed-form kernel projections ∥Pker ˆ136∥2 = 1/81 and ∥Pker ˆ155∥2 = 1/99 for
Suil O’s two non-transmission-regular switched graphs GSw 36 and GSw 55 , proving that neither
can ever serve as a Cartesian factor in D0 3 , and we establish a complementary Diophantine
tuning rigidity obstruction even when Pker1n2 = 0. Third, extending real Seidel switching
to Hermitian complex-unitary deformations D(G, σθ ) = 3 2 (Jn − In) + 1 2 σθ S(G)σ∗ θ on Er (A)-
equitable subsets of diameter-2 strongly regular graphs with least adjacency eigenvalue −2,
we prove a universal phase master theorem (Theorem 3.1) for the shifted three-eigenvalue
spectrum {(2n − 4 − k − r)(1), 0(n−mr ), (−(r + 2))(mr −1)} (β ̸= 0) and completely classify all
Er (A)-equitable switchings realizing this shifted spectrum on the lattice family Kt □ Kt (p
parallel lines, 1 ≤ p ≤ t − 1) and the triangular family T (m) (maximal cliques Km−1 and their
complements):
cos θ∗(t, p) = 1 − 4t(t − 1) 3(t − 2)p(t − p) , cos θ∗(m) = − m + 7 3(m − 5) .
Within the Er (A)-equitable class on Kt □Kt and T (m), this unconditionally proves that for the
shifted (non-isospectral) spectrum, Suil O’s (K6 □K6, U1) and (T (11), K10) (together with the
transmission-regular pair (K4 □ K4, U2) ∼= Clebsch) are exhaustively the unique real solutions
(cos θ = −1), whereas in the complex unitary regime they unfold into two inﬁnite families
of shifted Hermitian D0 3 -type matrices for all t ≥ 6 (plus (5, 2)) and all m ≥ 11, with exact
Eisenstein cube-root switchings (cos θ∗ = −1/2) at (t, p) = (18, 1) and m = 29, and a shared
tetrahedral asymptotic phase limit lim cos θ∗ = −1/3; at the degenerate β = 0 parameter
m = 5, switching T (5) = P on K4 instead yields an unshifted θ-independent isospectral
circle {12(1), 0(5), (−3)(4)} for all θ ∈ [0, 2π). We also note how Theorem 3.1 applies to other
∗Independent Researcher, Östersund, Sweden. Correspondence: editor@airr.science. AIRR Record:
ARR-2026-50GYXTNMTH87HTDY (v1, 2026-12-02).
1
AIRR.SCIENCE  ·  ARR-2026-50GYXTNMTH87HTDY v1  [Mathematics]  2 Dec 2026

s = −2 strongly regular graphs (such as switching the Petersen graph P on a 5-cycle to
obtain P = T (5) at cos θ∗ = −1) and contrast E−2(A)-equitable subsets on K4 □ K4 and T (4)
(Remark 3.2). All cleared scalar algebraic identities, real-vs.-complex parameter inequalities,
kernel-projection equalities, and a ﬁnite 10×10 Petersen cubic certiﬁcate are formally proved in
strictly constructive Lean 4.36.0 (0 Classical.choice, 0 sorryAx), and every ﬁnite matrix
family (including full-matrix exact cubic minimal polynomials over Q(i
√
1 − cos2 θ∗) up to
n = 66, exact m = 4, 5 edge cases, E−2-equitable remarks, and exact 324 × 324 and 406 × 406
Eisenstein kernel checks) is independently veriﬁed by a zero-ﬂoat exact-rational Python suite.
1 Introduction and Main Results
Let G = (V, E) be a ﬁnite simple connected graph on n = |V | ≥ 2 vertices, and let D(G) ∈ Zn×n
denote its distance matrix with entries D(G)uv = distG(u, v). The problem of classifying all
connected graphs whose distance matrix has exactly three distinct eigenvalues, one of which is zero,
was posed by Koolen, Hayat, and Iqbal [4] in connection with distance-spectral determination of
Hamming graphs. Following Suil O [5], we denote this class by D0 3 and write D0 ≤3 for the union
of D0 3 with complete graphs Kn (n ≥ 2), whose distance spectrum is {(n − 1)(1), (−1)(n−1)}.
In a recent landmark preprint, Suil O [5] proved that every G ∈ D0 3 has distance spectrum of
the form
spec(D(G)) =
{
ρ(1), 0(m0), (−c)(m−)} , (1)
where c ≥ 2 is an integer dividing ρ (since tr(D(G)) = 0 forces ρ = c m−), completely classiﬁed
c = 2 (cocktail party graphs Kk[2]) and c = 3 (K3 □ K3, the Petersen graph P , and its com-
plement P = T (5)), and—most strikingly—refuted the natural conjecture that every G ∈ D0 3
must be transmission-regular by constructing two non-transmission-regular graphs via real Seidel
switching [6]: a 36-vertex graph GSw 36 obtained by switching K6 □ K6 on a single 6-vertex line,
and a 55-vertex graph GSw 55 obtained by switching the triangular graph T (11) on a maximal clique
K10.
These discoveries immediately raise three sharp structural questions:
Q1. Cartesian closure for transmission-regular graphs: Which Cartesian products G1 □ · · · □ Gk
of graphs in D0 ≤3 remain in D0 3 , and do they yield inﬁnite non-distance-regular families of
unbounded diameter and non-isomorphic distance-cospectral pairs?
Q2. Cartesian obstruction for non-transmission-regular graphs: Can Suil O’s non-transmission-
regular switched graphs GSw 36 and GSw 55 (or any non-transmission-regular G2 ∈ D0 3 ) be lifted
to higher diameter via Cartesian products G1 □ G2?
Q3. Why are t = 6 and m = 11 isolated in real switching, and what happens under Hermitian
complex-unitary Seidel switching? Following Hermitian graph matrices in the sense of Guo
and Mohar [3] and classical λmin = −2 root-system classiﬁcation [2, 1], is the real unique-
ness of GSw 36 and GSw 55 an isolated boundary phenomenon of a continuous complex unitary
switching family?
In this paper, we resolve Q1–Q3 completely and constructively.
Deﬁnition 1.1 (Normalized Matrices and Complex Seidel Switching). For a connected graph G
on n vertices with adjacency matrix A(G), all-ones matrix Jn = 1n1T n , identity matrix In, and
Seidel matrix S(G) := Jn − In − 2A(G), let ˆ1n := n−1/21n. If diam(G) = 2, then
D(G) = 2(Jn − In) − A(G) = 3 2 (Jn − In) + 1 2 S(G). (2)
For any nonempty proper subset U ⊊ V (G) with complement U := V (G) \ U and any phase
θ ∈ [0, 2π), let σθ := diag(1U + eiθ1U ) ∈ U (n). We deﬁne the Hermitian Seidel-switched distance
matrix of (G, U, θ) by
D(G, σθ) := 3 2 (Jn − In) + 1 2 σθS(G)σ∗ θ ∈ Cn×n. (3)
2

When diam(G) ≤ 2 and θ = 0, D(G, σ0) = D(G) by (2). When θ = π, σπ = diag(1U − 1U )
is real orthogonal, and σπS(G)σ∗ π = S(GSw U ) is the Seidel matrix of the ordinary Seidel-switched
graph GSw U obtained by complementing all edges between U and U ; hence D(G, σπ) = D(GSw U )
whenever diam(GSw U ) = 2. For θ ∈ (0, π) ∪ (π, 2π) (noting conjugate symmetry D(G, σ2π−θ) =
D(G, σθ), which is isospectral), D(G, σθ) is a zero-diagonal complex Hermitian matrix (an alge-
braic deformation rather than a combinatorial graph distance matrix) whose oﬀ-diagonal entries
have real part in [1, 2] and satisfy |D(G, σθ)uv − 3 2 | = 1 2 ; we say D(G, σθ) is of Hermitian D0 3 -type
if spec(D(G, σθ)) = {ρ(1), 0(m0), (−c)(m−)} with ρ, c > 0 and m0, m− ≥ 1.
Our main results are summarized as follows:
• Theorem 2.1 (Cartesian Ratio-Matching Semigroup Law): A Cartesian product G1 □
· · · □ Gk of transmission-regular graphs Gi ∈ D0 ≤3 (ni ≥ 2) belongs to D0 3 if and only if all
factors share a single rational distance-scaling ratio γ = c1/n1 = · · · = ck/nk. This produces
inﬁnite non-distance-regular D0 3 families of arbitrarily large diameter (including K□a k □Kk[2]□b,
P □a □ P □b , and four-generator γ = 1/4 non-isomorphic distance-cospectral families).
• Theorem 2.3 (Kernel-Projection No-Go Obstruction & Rigidity): If G2 is any con-
nected graph whose all-ones vector has nonzero orthogonal projection onto ker(D(G2)), then
for every connected graph G1 (n1 ≥ 2), D(G1 □G2) has at least two strictly positive eigenvalues
and hence G1 □ G2 /∈ D0 3 . Both GSw 36 (∥Pker ˆ136∥2 = 1/81) and GSw 55 (∥Pker ˆ155∥2 = 1/99) satisfy
this hypothesis unconditionally. Even for a hypothetical non-transmission-regular G2 ∈ D0 3
with Pker1n2 = 0, G1 □ G2 ∈ D0 3 (with transmission-regular G1) imposes a unique Diophantine
ratio on t1/n1, obstructing closure under products with Cartesian powers K□a k .
• Theorems 3.1, 3.3, and 3.4 (Universal Er-Equitable Complex Switching Law &
Shifted-Spectrum Classiﬁcation on Kt □ Kt and T (m)): For any diameter-2 strongly
regular graph G = srg(n, k, λ, µ) with least adjacency eigenvalue s = −2 and any Er(A)-
equitable subset U with β ̸= 0, D(G, σθ) achieves the shifted Hermitian D0 3 -type spectrum
{(2n − 4 − k − r)(1), 0(n−mr ), (−(r + 2))(mr −1)} if and only if cos θ = cos θ∗(G, U ) ∈ [−1, 1] in
(12). Specializing to all Er(A)-equitable subsets of Kt□Kt (p parallel lines) and T (m) (maximal
cliques Km−1 and their complements) proves exhaustively within the Er(A)-equitable shifted-
spectrum class that (4, 2), (6, 1), and m = 11 are the only real switchings, while strictly
complex shifted Hermitian D0 3 -type matrices exist for all (t, p) with 3(t − 2)p(t − p) > 2t(t − 1)
and all m ≥ 12, hitting exact Eisenstein ω3-switchings at (18, 1) and m = 29 and a shared
tetrahedral limit lim cos θ∗ = −1/3. At the degenerate β = 0 case (T (5), K4), D(T (5), σθ)
instead retains the unshifted spectrum {12(1), 0(5), (−3)(4)} for all θ ∈ [0, 2π). Remark 3.2
contrasts this with E−2(A)-equitable subsets on K4 □ K4 and T (4).
2 Cartesian Ratio-Matching Closure and Kernel-Projection Ob-
structions
For any connected graphs G1, G2 of orders n1, n2 ≥ 2, the distance matrix of the Cartesian
product G1 □ G2 satisﬁes the exact Kronecker identity
D(G1 □ G2) = D(G1) ⊗ Jn2 + Jn1 ⊗ D(G2). (4)
Theorem 2.1 (Cartesian Ratio-Matching Semigroup Law for D0 3 ). Let G1, . . . , Gk (k ≥ 2) be
transmission-regular connected graphs of orders ni ≥ 2 with Gi ∈ D0 ≤3, so that spec(D(Gi)) =
{ρ(1) i , 0(m0,i), (−ci)(m−,i)} with ci ≥ 1 (allowing m0,i = 0 when Gi = Kni , where ci = 1, ρi =
ni − 1, m−,i = ni − 1). Put N := ∏k i=1 ni. Then G1 □ · · · □ Gk ∈ D0 3 if and only if there exists a
common rational constant γ > 0 such that
c1
n1
= c2
n2
= · · · = ck
nk
= γ. (5)
3

When (5) holds, G := G1 □ · · · □ Gk is transmission-regular with diameter ∑k i=1 diam(Gi) and
exact distance spectrum
spec(D(G)) =



(
N
k∑
i=1
ρi
ni
)(1)
, 0(N −1−∑k i=1 m−,i), (−γN )( ∑k i=1 m−,i)


 . (6)
Proof. Since each Gi is transmission-regular, D(Gi) commutes with Jni and shares an orthonormal
eigenbasis {ei,0 = ˆ1ni , ei,1, . . . , ei,ni−1} with Jni ˆ1ni = ni ˆ1ni and Jni ei,j = 0 for j ≥ 1. Applying
the iterated form of (4) to the tensor basis e1,j1 ⊗ · · · ⊗ ek,jk yields:
(i) For (j1, . . . , jk) = (0, . . . , 0): eigenvalue ∑k i=1(N/ni)ρi = N ∑k i=1 ρi/ni > 0 with multiplic-
ity 1.
(ii) For exactly one index r having jr ≥ 1 and all other js = 0: eigenvalue (N/nr)µr,jr , where
µr,jr ∈ {0, −cr}. Thus the nonzero eigenvalues in this sector are {−(cr/nr)N } with multi-
plicity m−,r for each r = 1, . . . , k.
(iii) For two or more indices having jr ≥ 1: every summand in (4) contains at least one factor
Jns es,js = 0, giving eigenvalue 0. Since k ≥ 2 and ni ≥ 2, this sector has dimension at least∏k
i=1(ni − 1) ≥ 1, so 0 is always an eigenvalue of D(G).
Hence D(G) has a unique positive eigenvalue, eigenvalue 0 with positive multiplicity, and negative
eigenvalues {−(cr/nr)N : 1 ≤ r ≤ k}. Therefore G ∈ D0 3 if and only if all cr/nr coincide with
a single value γ, in which case the multiplicity of −γN is ∑k i=1 m−,i and the multiplicity of 0 is
N − 1 − ∑k i=1 m−,i.
Corollary 2.2 (Inﬁnite Non-Distance-Regular D0 3 Families and Cospectral Pairs). For every
rational γ realized by at least two non-isomorphic primitive factors in D0 ≤3, Theorem 2.1 generates
an inﬁnite commutative semigroup (a monoid upon adjoining K1) of transmission-regular graphs
in D0 3 of arbitrarily large diameter:
(a) Ratio γ = 1/k (k ≥ 2): Mixing Kk (n = k, c = 1, diam = 1) and the cocktail party graph
Kk[2] (n = 2k, c = 2, diam = 2) yields K□a k □ Kk[2]□b ∈ D0 3 for all a, b ≥ 1, with N = 2bka+b,
diameter a + 2b, ρ = N (a(1 − 1/k) + b), c = N/k, and m− = a(k − 1) + bk. For k ≥ 3 and
a, b ≥ 1, these graphs are non-distance-regular (vertices have two distinct distance-2 neighbor
proﬁles: mixed-coordinate pairs vs. antipodal pairs inside a Kk[2] ﬁber).
(b) Ratio γ = 3/10: Mixing the Petersen graph P (n = 10, c = 3, ρ = 15, m− = 5) and its
complement P = T (5) (n = 10, c = 3, ρ = 12, m− = 4) yields P □a □ P □b ∈ D0 3 for all
a + b ≥ 2, with N = 10a+b, diameter 2(a + b), c = 3 · 10a+b−1, and m− = 5a + 4b. For
a, b ≥ 1, these are non-distance-regular of arbitrarily large even diameter (edges along a
P -ﬁber have 0 common neighbors, whereas edges along a P -ﬁber have 3 common neighbors).
(c) Four-generator γ = 1/4 monoid and distance-cospectral pairs: The four primitive
factors K4 (n = 4, c = 1), K4[2] (n = 8, c = 2), Clebsch = srg(16, 10, 6, 6) (n = 16, c =
4, ρ = 20), and the Shrikhande graph srg(16, 6, 2, 2) (n = 16, c = 4, ρ = 24) all share γ = 1/4.
In particular, for any H in this γ = 1/4 monoid, Shrikhande □ H and K4 □ K4 □ H share the
same distance spectrum (both Shrikhande and K4 □ K4 have n = 16, ρ = 24, c = 4, m− = 6),
yet are non-isomorphic for every H: because every K4 subgraph of a Cartesian product
G□H lies entirely inside a single G-ﬁber or H-ﬁber, the total count of K4 subgraphs satisﬁes
k4(G □ H) = |V (H)| k4(G) + |V (G)| k4(H), so k4(K4 □ K4 □ H) − k4(Shrikhande □ H) =
|V (H)| · (8 − 0) = 8|V (H)| > 0 (since Shrikhande is K4-free while K4 □ K4 contains 8 copies
of K4; at H = K4, n = 64, spectrum {144(1), 0(54), (−16)(9)}, each vertex lies in 1 copy of
K4 in Shrikhande □ K4 versus 3 copies in K□3 4 ).
4

In sharp contrast to Theorem 2.1, non-transmission-regular graphs in D0 3 face a severe spectral
obstruction under Cartesian products.
Theorem 2.3 (Kernel-Projection No-Go Obstruction and Spectral Rigidity). Let G1, G2 be
connected graphs of orders n1, n2 ≥ 2, and let Pker(D(G2)) denote the orthogonal projector onto
ker(D(G2)).
(a) Unconditional kernel-projection obstruction: If Pker(D(G2))1n2 ̸= 0, then D(G1 □ G2)
has at least two strictly positive eigenvalues. Consequently, G1□G2 /∈ D0 3 for every connected
graph G1 (whether transmission-regular or not).
(b) Exact application to Suil O’s switched graphs: For Suil O’s graphs GSw 36 and GSw 55 [5],
the all-ones vector has nonzero exact kernel projection:
∥Pker(D(GSw 36 )) ˆ136∥2 = 1 81 > 0, ∥Pker(D(GSw 55 )) ˆ155∥2 = 1 99 > 0. (7)
Hence neither GSw 36 nor GSw 55 can ever appear as a factor in a Cartesian product belonging to
D0 3 .
(c) Diophantine tuning rigidity when Pker(D(G2))1n2 = 0: Suppose G2 ∈ D0 3 is non-
transmission-regular with spectrum {ρ(1) 2 , 0(m0,2), (−c2)(m−,2)} and Pker(D(G2))1n2 = 0. Write
1n2 = αu2 + β ˆw2 with unit Perron eigenvector u2 > 0 (α > 0) and unit ˆw2 ∈ E−c2 (D(G2))
(β > 0, α2 + β2 = n2). Then for any transmission-regular G1 with transmission t1,
G1 □ G2 ∈ D0 3 holds only if G1 ∈ D0 ≤3 with c1/n1 = c2/n2 and the exact ratio t1/n1 satisﬁes
t1
n1
(ρ2β2 − c2α2) = ρ2c2. (8)
In particular, t1/n1 is uniquely pinned by G2, so no non-transmission-regular G2 ∈ D0 3 can
remain in D0 3 under products G2 □ K□a k with Cartesian powers of Kk as a ≥ 1 varies.
Proof. (a) Let ¯t1 := ˆ1T n1 D(G1)ˆ1n1 > 0 be the average transmission of G1. Let u2 > 0
be the unit Perron eigenvector of D(G2) with top eigenvalue ρ2 > 0, and let ˆz2 :=
Pker(D(G2))1n2 /∥Pker(D(G2))1n2 ∥ be the unit normalized kernel projection, with α := uT 2 1n2 > 0
and γ := ˆzT 2 1n2 = ∥Pker(D(G2))1n2 ∥ > 0. Since u2 ⊥ ˆz2, the vectors v1 := ˆ1n1 ⊗ u2 and
v2 := ˆ1n1 ⊗ ˆz2 are orthonormal in Rn1n2 . Compressing (4) to span(v1, v2) yields the 2 × 2 real
symmetric matrix
B2 =
(n1ρ2 + ¯t1α2 ¯t1αγ
¯t1αγ ¯t1γ2
)
, (9)
which has strictly positive trace n1ρ2 + ¯t1(α2 + γ2) > 0 and strictly positive determinant
det(B2) = (n1ρ2)(¯t1γ2) > 0.
Thus B2 is strictly positive deﬁnite, so both eigenvalues of B2 are strictly positive. By Cauchy’s
interlacing theorem, the two largest eigenvalues of D(G1 □ G2) are both strictly positive. Since
any graph in D0 3 has a unique positive distance eigenvalue [5], G1 □ G2 /∈ D0 3 .
(b) For GSw 36 (switching K6 □ K6 on a line U of size 6, |U | = 30), the equitable partition
(U, U ) has exact rank-1 distance quotient Q36 = ( 5 35 7 49 ). Thus vtop = 51U + 71U satisﬁes Dvtop =
54vtop and vker = −71U + 1U satisﬁes Dvker = 0, with vtop ⊥ vker and 136 ∈ span(vtop, vker).
Consequently,
∥Pker ˆ136∥2 = (vT ker136)2 36∥vker∥2 = (−42 + 30)2 36(49 · 6 + 30) = 144 36 · 324 = 1 81 .
5

Similarly, for GSw 55 (switching T (11) on a maximal clique K10 of size 10, |U | = 45), the equitable
partition (U, U ) has exact rank-1 distance quotient Q55 = ( 9 54 12 72 ), giving orthogonal eigenvectors
vtop = 31U + 41U (Dvtop = 81vtop) and vker = −61U + 1U (Dvker = 0), whence
∥Pker ˆ155∥2 = (−60 + 45)2 55(36 · 10 + 45) = 225 55 · 405 = 1 99 .
(c) Because G2 ∈ D0 3 is non-complete (diam(G2) ≥ 2), it contains an induced path P3 whose
3 × 3 distance matrix has eigenvalues {1 +
√
3, 1 −
√
3, −2} (two negative eigenvalues); by Cauchy
interlacing, m−,2 ≥ 2. When G1 is transmission-regular with transmission t1, (4) decomposes
orthogonally into 1⊥ n1 ⊗ Rn2 (contributing eigenvalues {n2µ : µ ∈ spec(D1) \ {t1}} and 0) and
span(ˆ1n1 )⊗Rn2 , where D(G1 □G2) acts as M = t1Jn2 +n1D2. On W ⊥ (where W := span(u2, ˆw2)),
M contributes −n1c2 with multiplicity m−,2 − 1 ≥ 1 and 0 with multiplicity m0,2 ≥ 1. On W , M
has 2 × 2 matrix
BW =
(n1ρ2 + t1α2 t1αβ
t1αβ −n1c2 + t1β2
)
.
Since BW + n1c2I2 has trace n1(ρ2 + c2) + t1n2 > 0 and determinant n1(ρ2 + c2)t1β2 > 0, both
eigenvalues λ+ > λ− of BW satisfy λ+ > n1ρ2 > 0 and λ− > −n1c2 strictly. Since 0 and −n1c2
already appear on W ⊥, λ+ > 0 appears on W , and λ+ is the unique simple Perron–Frobenius
eigenvalue of the irreducible nonnegative matrix D(G1 □ G2) (because the strictly positive vector
ˆ1n1 ⊗u2 lies in span(ˆ1n1 )⊗W ), having G1□G2 ∈ D0 3 forces: (i) every eigenvalue µ ∈ spec(D1)\{t1}
must satisfy n2µ ∈ {0, −n1c2} (hence G1 ∈ D0 ≤3 with c1/n1 = c2/n2, as tr(D1) = 0 ensures at least
one negative µ = −c1), and (ii) λ− = 0 (otherwise λ− would introduce a second positive eigenvalue
or a second distinct negative eigenvalue diﬀerent from −n1c2). Condition λ− = 0 is equivalent to
det(BW ) = 0, i.e., n1t1(ρ2β2 − c2α2) = n2 1ρ2c2, giving (8). Since t(K□a k )/ka = a(1 − 1/k) varies
strictly linearly with a, (8) can hold for at most one value of a.
Example 2.4 (Explicit Positive Eigenvalue Split on K6 □ GSw 36 ). For G1 = K6 (n1 = 6, t1 = 5)
and G2 = GSw 36 (n2 = 36, ρ2 = 54, c2 = 6), both factors share the ratio ci/ni = 1/6, yet on
the exact 2-dimensional invariant block span(ˆ16 ⊗ u2, ˆ16 ⊗ ˆz2), (9) yields tr(B2) = 504 and
det(B2) = 720, with exact characteristic polynomial x2 − 504x + 720 = 0 and two strictly pos-
itive eigenvalues 252 ± 6
√
1744 ≈ 502.567 and 1.433 (yielding four distinct distance eigenvalues
{−36(14), 0(200), 1.433(1), 502.567(1)}; see Figure 3(b)).
3 Universal Complex Seidel Switching and Complete Classiﬁca-
tion on Kt □ Kt and T (m)
We now answer Q3 by establishing a universal closed-form master theorem for Hermitian complex-
unitary Seidel switching on any diameter-2 strongly regular graph with least adjacency eigenvalue
−2.
Theorem 3.1 (Universal Master Law for Hermitian Seidel Switching). Let G = srg(n, k, λ, µ) be
a connected non-complete diameter-2 strongly regular graph with adjacency eigenvalues k > r >
s = −2 and multiplicity mr = dim Er(A) ≥ 2. Let U ⊊ V (G) be a nonempty proper subset of size
u = |U | such that its centered indicator lies in Er(A):
1U − u n 1n ∈ Er(A). (10)
Equivalently, (U, U ) is an equitable 2-partition with cross-degree dcross = (k−r)u n from U to U and
internal degree din = r + dcross inside U . Deﬁne
H11 := 2u − 2 − din, H22 := 2(n − u − 1) − k + dcross, β := 1 − 2(k − r) n . (11)
Then for every θ ∈ [0, 2π):
6

(a) The subspace WU := span(1U , 1U ) and its orthogonal complement W ⊥ U are both invariant
under the Hermitian matrix D(G, σθ) of (3).
(b) On W ⊥ U , the spectrum of D(G, σθ) is completely independent of θ and equals
spec
(
D(G, σθ)
⏐⏐
W ⊥ U
)
=
{
0(n−1−mr ), (−(r + 2))(mr −1)} .
(c) On WU , D(G, σθ) has constant trace H11 + H22 = 2n − 4 − k − r = (mr − 1)(r + 2) > 0.
Assuming β ̸= 0, deﬁne the rational target cosine
cos θ∗(G, U ) :=
4H11H22
u(n − u) − 9 − β2
6β . (12)
Then the full matrix D(G, σθ) has the shifted Hermitian D0 3 -type spectrum
spec
(
D(G, σθ)
)
=
{
(2n − 4 − k − r)(1), 0(n−mr ), (−(r + 2))(mr −1)} (13)
if and only if cos θ∗(G, U ) ∈ [−1, 1] and cos θ = cos θ∗(G, U ). (The only other way H2(θ) can
avoid introducing a fourth distinct eigenvalue is for its smaller eigenvalue to equal −(r + 2),
which increases the top eigenvalue to 2n − 2 − k and occurs uniquely at the trivial unswitched
phase cos θ = 1, i.e., θ = 0.)
Proof. Since G is strongly regular with diam(G) = 2 and s = −2, S(G) = Jn − In − 2A(G)
satisﬁes − 3 2 In + 1 2 S(G) = −2In − A(G) on 1⊥ n . Thus on 1⊥ n , the operator − 3 2 In + 1 2 S(G) acts
as −(r + 2)I on Er(A) and as 0 on E−2(A). By (10), WU = span(1n, 1U − u n 1n) spans Ek(A)
together with a 1-dimensional subspace of Er(A). Consequently, W ⊥ U is the orthogonal direct
sum of an (mr − 1)-dimensional subspace of Er(A) and all n − 1 − mr dimensions of E−2(A).
Because σθ = diag(1U + eiθ1U ) is constant on U and on U , multiplication by σθ and σ∗ θ
preserves both WU and W ⊥ U unitarily. Moreover, Jn vanishes on W ⊥ U ⊂ 1⊥ n . Therefore, for every
v ∈ W ⊥ U ,
D(G, σθ)v = σθ
(
− 3 2 In + 1 2 S(G) ) σ∗ θ v,
which proves (a) and (b) immediately since σθ is unitary on W ⊥ U .
On WU , let e1 := u−1/21U and e2 := (n − u)−1/21U . Because (U, U ) is equitable with
din = r + dcross neighbors inside U and dout = (n−u)(k−r) n neighbors in U for each vertex of U , the
diagonal entries of D(G, σθ) on (e1, e2) are independent of θ and equal H11 = din +2(u−1−din) =
2u − 2 − din and H22 = (k − dcross) + 2(n − u − 1 − k + dcross) = 2(n − u − 1) − k + dcross. Their
sum is H11 + H22 = 2n − 4 − k − (din − dcross) = 2n − 4 − k − r, which equals (mr − 1)(r + 2)
because tr(D(G, σθ)) = 0 and the trace on W ⊥ U is −(mr − 1)(r + 2).
For the oﬀ-diagonal entry, the row sum of S(G)U,U is (n − u − dout) − dout = (n − u)β. Hence
the (U, U ) row sum of D(G, σθ) is R12(θ) = 3 2 (n − u) + 1 2 (n − u)βe−iθ, and in the orthonormal
basis (e1, e2),
|H12(θ)|2 = u n − u |R12(θ)|2 = u(n − u) 4 ( 9 + β2 + 6β cos θ ) .
Since 0 and −(r + 2) already appear on W ⊥ U (with positive multiplicities n − 1 − mr ≥ 1 and
mr − 1 ≥ 1, respectively), tr(H2(θ)) = H11 + H22 > 0, and |H12(θ)|2 ≥ u(n−u) 4 (3 − |β|)2 > 0 for all
θ (since |β| = |1 − 2(k−r) n | < 1, so H2(θ) is never a scalar matrix and has two distinct eigenvalues),
the 2 × 2 Hermitian block H2(θ) =
( H11 H12(θ)
H12(θ) H22
)
produces the shifted spectrum (13)—with
eigenvalues {H11 + H22, 0} on WU —if and only if det(H2(θ)) = H11H22 − |H12(θ)|2 = 0. Solving
for cos θ yields (12). Note that the only alternative three-eigenvalue spectrum from WU would set
the smaller eigenvalue of H2(θ) equal to −(r +2) (so det(H2(θ)+(r +2)I2) = 0); because |H12(θ)|2
is strictly aﬃne in cos θ when β ̸= 0 and the unswitched matrix D(G, σ0) = D(G) already attains
λmin(H2(0)) = −(r + 2), that alternative occurs uniquely at cos θ = 1 (θ = 0).
7

Remark 3.2 (Other s = −2 Strongly Regular Graphs and Contrast with E−2(A)-Equitable
Subsets). Theorem 3.1 also applies directly to other diameter-2 strongly regular graphs with
s = −2: for example, on the Petersen graph P = srg(10, 3, 0, 1) (r = 1, mr = 5), switch-
ing on an E1(A)-equitable 5-cycle U = C5 (u = 5, dcross = 1, din = 2, β = 3/5) gives H11 =
H22 = 6 and cos θ∗(P, C5) = −1, shifting spec(D(P )) = {15(1), 0(4), (−3)(5)} to spec(D(P )) =
{12(1), 0(5), (−3)(4)}. Thus the uniqueness statements in Theorems 3.3–3.4 pertain speciﬁcally
to Er(A)-equitable subsets of Kt □ Kt and T (m). Subsets U with 1U − u n 1n ∈ E−2(A) behave
diﬀerently because WU then takes one vector from E−2(A) rather than Er(A), leaving Er(A)
completely intact on W ⊥ U . For instance, as veriﬁed in Suite 4: (i) on K4 □ K4, real switching on
the E−2-equitable diagonal transversal U = {(i, i)}3 i=0 yields the diameter-2 Shrikhande graph
in D0 3 with spectrum {24(1), 0(9), (−4)(6)}; and (ii) on T (4) = K3[2], complex switching on an
E−2-equitable antipodal pair (u = 2) at cos θ = −1/3 yields a Hermitian D0 3 -type matrix with
spectrum {8(1), 0(1), (−2)(4)}. Non-equitable subsets outside Er ∪ E−2 remain open.
We now apply Theorem 3.1 to classify all Er-equitable real and complex Seidel switchings on
the two classical inﬁnite λmin = −2 families of Cameron–Goethals–Seidel–Shult [2]: the lattice
graphs Kt □ Kt and the triangular graphs T (m).
Theorem 3.3 (Complete Real and Complex Classiﬁcation for Lattice Graphs Kt □Kt). Let t ≥ 3
and G = Kt □ Kt = srg(t2, 2(t − 1), t − 2, 2), with r = t − 2 and mr = 2(t − 1).
(a) Exhaustive classiﬁcation of Et−2-equitable subsets: A nonempty proper subset U ⊊
V (Kt □ Kt) satisﬁes 1U − |U | t2 1t2 ∈ Et−2(A) if and only if U is the union of p parallel rows
(or p parallel columns) for some 1 ≤ p ≤ t − 1, giving u = pt.
(b) Exact two-parameter phase law: For Up (p parallel lines, 1 ≤ p ≤ t − 1), H11 =
p(2t − 1) − t, H22 = (t − p)(2t − 1) − t, β = (t − 2)/t, and (12) simpliﬁes identically to
cos θ∗(t, p) = 1 − 4t(t − 1) 3(t − 2) p(t − p) < 1, (14)
with feasibility cos θ∗(t, p) ∈ [−1, 1] equivalent to 3(t − 2)p(t − p) ≥ 2t(t − 1), producing exact
spectrum {(t(2t − 3))(1), 0(t2−2t+2), (−t)(2t−3)}.
(c) Exhaustive Et−2-equitable real uniqueness vs. complex continuum: Among all
Et−2(A)-equitable subsets (t ≥ 3, 1 ≤ p ≤ t − 1), a real switching (cos θ∗(t, p) = −1) occurs
if and only if:
• (t, p) = (4, 2) (cos θ∗ = −1, producing the diameter-2 transmission-regular graph
Clebsch ∈ D0 3 ), or
• (t, p) ∈ {(6, 1), (6, 5)} (cos θ∗ = −1, producing Suil O’s diameter-2 non-transmission-
regular graph GSw 36 ∈ D0 3 ).
Strictly complex Hermitian D0 3 -type matrices (cos θ∗(t, p) ∈ (−1, 1)) arise for (t, p) ∈
{(5, 2), (5, 3)} (cos θ∗ = −13/27) and for every 1 ≤ p ≤ t − 1 when t ≥ 6 (except the
real boundary (6, 1), (6, 5)). For p = 1, cos θ∗(t, 1) = − t+6 3(t−2) hits the exact Eisenstein
cube-root phase cos θ∗(18, 1) = −1/2 and converges monotonically to the tetrahedral limit
limt→∞ cos θ∗(t, 1) = −1/3.
Proof. (a) In Kt □ Kt, E2(t−1) ⊕ Et−2 = (Rt ⊗ 1t) + (1t ⊗ Rt), so a vector x : [t]2 → {0, 1}
lies in span(1, Et−2) if and only if x(i, j) = ai + bj for some ai, bj ∈ R. If both a and b were
nonconstant—say a1 < a2 and b1 < b2—then a1 + b1 < a1 + b2 < a2 + b2 would yield three
distinct values in {0, 1}, a contradiction. Hence either b is constant (U is a union of p rows) or a
is constant (U is a union of p columns).
8

(b) Substituting n = t2, k = 2(t − 1), r = t − 2, u = pt into (11) gives dcross = p, din = t − 2 + p,
H11 = p(2t − 1) − t, H22 = (t − p)(2t − 1) − t, and β = (t − 2)/t. Letting q := p(t − p), direct
expansion gives H11H22 = q(2t − 1)2 − 2t2(t − 1), whence
4H11H22 − q
(
9t2 + (t − 2)2) = 6t(t − 2)q − 8t2(t − 1).
Dividing by 6t(t−2)q > 0 produces (14), and H11 +H22 = t(2t−3) (formally veriﬁed in Lean 4.36.0
as thm1_lattice_two_param_det_and_trace).
(c) Since 4t(t − 1) > 0, cos θ∗(t, p) < 1 always, so real switchings occur iﬀ cos θ∗(t, p) =
−1 ⇐⇒ 3(t − 2)p(t − p) = 2t(t − 1). By symmetry p ↔ t − p, assume 1 ≤ p ≤ t/2. If p = 1, then
3(t−2)(t−1) = 2t(t−1) ⇐⇒ 3(t−2) = 2t ⇐⇒ t = 6, while 3(t−2)(t−1) ≥ 2t(t−1) ⇐⇒ t ≥ 6.
If p ≥ 2 (hence t ≥ 4), then t = 4 forces p = 2, where 3(2)(4) = 24 = 2(4)(3) (real hit: Clebsch).
For all t ≥ 5 and 2 ≤ p ≤ t/2, we have p(t − p) − 2(t − 2) = (p − 2)(t − p − 2) ≥ 0, so
3(t − 2)p(t − p) ≥ 6(t − 2)2 = 2t(t − 1) + 4(t − 5)2 + 18(t − 5) + 14 > 2t(t − 1)
strictly (formally veriﬁed in Lean 4.36.0 via thm2_lattice_complete_real_and_complex_
classification). Thus no additional real Et−2-equitable solutions exist, while every such pair
satisﬁes cos θ∗(t, p) ∈ (−1, 1). For both real solutions, every pair of non-adjacent vertices has a
common neighbor so diam(GSw U ) = 2 (for (4, 2), GSw U ∼= Clebsch = srg(16, 10, 6, 6) has µ = 6 > 0;
for (6, 1), U ∼= K6, each u ∈ U has 25 neighbors in U , and each v ∈ U has 5 neighbors in U , so
any two vertices in U share at least 4 neighbors in U and any non-adjacent pair (u, v) ∈ U × U
shares all 5 vertices of U \ {u}; veriﬁed in Suite 4). Setting p = 1 gives cos θ∗(t, 1) = − t+6 3(t−2) ,
which equals −1/2 at t = 18 and tends to −1/3 as t → ∞.
Theorem 3.4 (Complete Em−4-Equitable Real and Complex Classiﬁcation for T (m)). Let m ≥ 4
and G = T (m) = srg
((m
2
)
, 2(m − 2), m − 2, 4
)
, with adjacency eigenvalues k = 2(m − 2), r = m − 4
(multiplicity mr = m − 1), and s = −2.
(a) Uniqueness of Em−4-equitable subsets: A nonempty proper subset U ⊊ V (T (m)) satis-
ﬁes 1U − |U | (m 2 ) 1 ∈ Em−4(A) if and only if U (or its complement U ) is a maximal star-clique
Km−1 of all edges of Km incident to a single vertex (u = m − 1).
(b) Exact shifted-spectrum phase law, unique real shifted solution m = 11, and β = 0
isospectral circle at m = 5: For U = Km−1, H11 = m − 2, H22 = (m − 2)(m − 3), and
β = (m − 5)/(m − 1).
• For all m ≥ 6 (β > 0), (12) simpliﬁes identically to
cos θ∗(m) = − m + 7 3(m − 5) < − 1 3 , (15)
producing the shifted Hermitian D0 3 -type spectrum {(m−2)2 (1), 0((m−1 2 )), (−(m−2))(m−2)}
if and only if m ≥ 11. Among all Em−4-equitable subsets of T (m) (m ≥ 4), m = 11
(cos θ∗(11) = −1, Suil O’s diameter-2 graph GSw 55 ∈ D0 3 ) is the unique real solution realizing
the shifted spectrum (13); every m ≥ 12 yields a strictly complex shifted Hermitian D0 3 -
type matrix, hitting the exact Eisenstein cube-root phase cos θ∗(29) = −1/2 and converging
monotonically to the tetrahedral limit limm→∞ cos θ∗(m) = −1/3.
• For m = 4, cos θ∗ = 11/3 > 1 (no shifted solution). For m = 5 (T (5) = P ), β = 0,
so Theorem 3.1(c) does not apply; instead |H12(θ)|2 = 54 is independent of θ, giving
no shifted solution (det H2 = 18 − 54 = −36 ̸= 0) but an unshifted isospectral circle
spec(D(T (5), σθ)) = {12(1), 0(5), (−3)(4)} for every θ ∈ [0, 2π) (at θ = π, T (5)Sw K4 ∼= T (5)).
9

5 10 15 20 25 30
Lattice parameter t in Kt × Kt (n = t2)
−1.0
−0.5
0.0
0.5
1.0
Exact switching phase cos θ *
Suil O GSw 36  (t = 6, p = 1)
Clebschc (4, 2) Eisenstein ω3 (t = 18)
(a) Lattice Family Kt × Kt (p parallel lines)
p = 1 (single line)
p = 2 (two lines)
p = 3 (three lines)
p = ⌊t/2⌋ (balanced)
Real boundary cos θ = −1
Tetrahedral limit −1/3
10 15 20 25 30 35
Triangular parameter m in T(m) (n = m(m − 1)/2)
Suil O GSw 55  (m = 11)
Eisenstein ω3 (m = 29)
(b) Triangular Family T(m) (maximal clique Km − 1)
T(m) switched on Km − 1
Real boundary cos θ = −1
Tetrahedral limit −1/3
Figure 1: Exact complex switching cosine cos θ∗ across (a) the lattice family Kt □ Kt (p = 1, 2, 3
and balanced p = ⌊t/2⌋) and (b) the triangular family T (m) switched on Km−1. Red circles mark
the exhaustive real switchings (cos θ∗ = −1): Clebsch (4, 2), Suil O’s GSw 36 (6, 1), and Suil O’s GSw 55
(m = 11). Amber diamonds mark the exact Eisenstein cube-root switchings (cos θ∗ = −1/2) at
(18, 1) and m = 29. Both p = 1 and T (m) converge monotonically to the exact tetrahedral limit
−1/3.
Proof. (a) In T (m) = L(Km), the subspace span(1, Em−4) consists precisely of edge functions
x({i, j}) = ci + cj for some c ∈ Rm. For x to be {0, 1}-valued on all (m 2 ) pairs, c can take at most
two distinct values, say a < b on a nontrivial bipartition A⊔B = [m]. If |A| ≥ 2 and |B| ≥ 2, then
x takes the three distinct values 2a < a + b < 2b, impossible in {0, 1}. Thus min(|A|, |B|) = 1,
meaning U or U is the star Km−1 of a single vertex.
(b) For m = 4, T (4) ∼= K3[2] has n = 6, k = 4, r = 0, u = 3, n − u = 3, H11 = 2, H22 =
2, β = −1/3, so (12) gives cos θ∗ = 16/9−9−1/9 −2 = 11 3 > 1 (infeasible for the shifted spectrum).
For m = 5, T (5) ∼= P has n = 10, k = 6, r = 1, u = 4, n − u = 6, H11 = 3, H22 = 6, β = 0, so
|H12(θ)|2 = 4·6 4 · 9 = 54 is independent of θ; hence H2(θ) has θ-independent eigenvalues {12, −3}
(det H2 = 18 − 54 = −36 ̸= 0, ruling out the shifted spectrum (13) while preserving the unshifted
spectrum {12(1), 0(5), (−3)(4)} for all θ ∈ [0, 2π), with T (5)Sw K4 ∼= T (5) at θ = π; both edge cases
veriﬁed in Suite 4). For m ≥ 6, u = m − 1, n − u = (m − 1)(m − 2)/2, dcross = 2, din = m − 2,
H11 = m − 2, H22 = (m − 2)(m − 3), and β = (m − 5)/(m − 1) > 0. Substituting into (12) cancels
(m − 1)2 identically:
9(m − 1)2 + (m − 5)2 − 8(m − 2)(m − 3) = 2(m − 1)(m + 7),
giving (15) and H11 +H22 = (m−2)2. Clearly −(m+7) ≥ −3(m−5) ⇐⇒ 2m ≥ 22 ⇐⇒ m ≥ 11
(with equality iﬀ m = 11), −(m + 7)/(3(m − 5)) = −1/2 ⇐⇒ m = 29, and limm→∞ cos θ∗(m) =
−1/3 (formally veriﬁed in Lean 4.36.0 via thm3_triangular_exact_det_trace_onset and
thm4_eisenstein_kernel_and_ratio_matching). For every m ≥ 5, the real-switched graph
T (m)Sw Km−1 has diameter 2 (since U ∼= Km−1, every vertex of U has m − 3 ≥ 2 neighbors in U , and
any two vertices of U share at least m − 5 neighbors in U or a neighbor inside U ∼= T (m − 1)); in
particular diam(GSw 55 ) = 2 (veriﬁed in Suite 4), so D(T (m), σπ) = D(T (m)Sw Km−1 ) for all m ≥ 5.
4 Formal Lean 4.36.0 Veriﬁcation and Exact Zero-Float Compu-
tational Audit
To eliminate algebraic or ﬂoating-point rounding ambiguity, every key parametric identity and ﬁ-
nite spectral certiﬁcate in Sections 2–3 was independently veriﬁed by two complementary artifacts
10

3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18
Lattice order t (n = t2)
1
3
5
7
9
11
13
15
17
Number of switched parallel lines p (1 ≤ p ≤ t − 1)
Et − 2-Equitable Real and Complex Switching Classification on Kt × Kt
Infeasible (cos θ * < −1)
Unique real points (cos θ * = −1)
Eisenstein ω3 (cos θ * = −1/2)
−1.00
−0.75
−0.50
−0.25
0.00
0.25
0.50
0.75
Exact switching cosine cos θ * (t, p)
Figure 2: Complete two-parameter Et−2-equitable real and complex classiﬁcation on Kt □ Kt
for 3 ≤ t ≤ 18 and 1 ≤ p ≤ t − 1 (Theorem 3.3). Gray crosses mark the infeasible region
3(t − 2)p(t − p) < 2t(t − 1); red circles mark the unique real Et−2-equitable solutions (4, 2), (6, 1),
and (6, 5); amber diamonds mark the Eisenstein points (18, 1) and (18, 17); all remaining shaded
cells realize strictly complex Hermitian D0 3 -type matrices.
shipped in this deposit:
(1) Strictly Constructive Lean 4.36.0 Formalization (src/lean/DistanceThreeEig
SwitchingCore.lean): A standalone, Mathlib-free Lean 4.36.0 module compiled un-
der -DwarningAsError=true with exhaustive #print axioms auditing conﬁrming 0
Classical.choice, 0 sorryAx, and 0 Lean.ofReduceBool across all ﬁve theorems:
• thm1_lattice_two_param_det_and_trace: universal integer-cleared proof for all t, p ∈ Z
that H11 + H22 = t(2t − 3) and det(H2(θ∗)) = 0 at (14);
• thm2_lattice_complete_real_and_complex_classification: universal proof over N
that (4, 2) and (6, 1) are the exact real boundary points, p = 1 is feasible iﬀ t ≥ 6 (real iﬀ
t = 6), and 3(t − 2)p(t − p) > 2t(t − 1) strictly for all t ≥ 5, 2 ≤ p ≤ t/2;
• thm3_triangular_exact_det_trace_onset: universal proof for all m ∈ Z of the T (m)
determinant vanishing, trace (m − 2)2, sharp onset m ≥ 11, unique real hit m = 11, and
strict bound cos θ∗(m) < −1/3;
• thm4_eisenstein_kernel_and_ratio_matching: exact Eisenstein phases cos θ∗(18, 1) =
cos θ∗(29) = −1/2, bound cos θ∗(t, 1) < −1/3 (t ≥ 6), kernel projections (7), and trace
balance;
• thm5_petersen_distance_minimal_polynomial: kernel-decided (0 axioms) check that
D(P )(D(P ) − 15I10)(D(P ) + 3I10) = 0 on all 100 entries.
Scope note: The general spectral-theoretic Kronecker decomposition (Theorem 2.1), Cauchy
interlacing step (Theorem 2.3), and general strongly regular subspace decomposition (The-
orem 3.1) are proved mathematically in Sections 2–3; the Lean module formally certiﬁes
the algebraic determinant, trace, inequality, onset, real-uniqueness, kernel-projection, and
Petersen ﬁnite-matrix core.
(2) Zero-Float Exact-Rational and Quadratic-Field Python Veriﬁer (src/python/
verify_distance_three_eig_switching.py): Self-audited via Python’s ast module to
11

3 4 5 6
Graph diameter diam(G)
1.0
1.5
2.0
2.5
3.0
Order log10 |V(G)|
K3 × K3[2]
K×2 3 × K3[2]
K4 × K4[2]
Clebschc × K4, Shrik. × K4 ∼ K×3 4  (n = 64)
P × P
P×2 × P
(a) Ratio-Matched Non-Distance-Regular 0 3 Monoids
γ = 1/3 (K3, K3[2])
γ = 1/4 (K4, K4[2], Clebschc, Shrik. )
γ = 3/10 (P, P)
K×3 6  (TR) K6 × GSw 36  (non-TR)
0
100
101
102
103
Nonnegative distance eigenvalues (symlog)
540.0
0.0
(in 0 3)
502.57
1.433 > 0
(4 eigs!)
(b) Kernel-Projection Obstruction on K6 × GSw 36
Top eigenvalue λ1
Second eigenvalue λ2
Figure 3: (a) Ratio-matched non-distance-regular D0 3 monoids from Theorem 2.1 across ratios
γ ∈ {1/3, 1/4, 3/10}, including the non-isomorphic distance-cospectral pair Shrikhande □ K4 and
K□3 4 at n = 64. (b) Kernel-projection obstruction (Theorem 2.3) comparing transmission-regular
K□3 6 (λ2 = 0) against K6 □ GSw 36 , whose exact 2 × 2 invariant block x2 − 504x + 720 = 0 splits
into two strictly positive eigenvalues λ1 ≈ 502.57 and λ2 ≈ 1.433 > 0.
contain AST_FLOATS=0 and AST_DIVS=0 (exact fractions.Fraction and quadratic exten-
sion Q(i
√
1 − cos2 θ∗) arithmetic only), outputting data/f72_exact_verification.json
(Table 1):
• Suite 1 (Cartesian ratio matching): Veriﬁes D(D − ρI)(D + cI) = 0, tr(D) = 0, and
tr(D2) = ρ2 + m−c2 exactly on full distance matrices for K3 □ K3[2] (n = 18), K4 □ K4[2]
(n = 32), P □ P (n = 100), Clebsch □ K4 (n = 64), and the non-isomorphic distance-
cospectral pair Shrikhande □ K4 vs. K□3 4 (n = 64, verifying 1 vs. 3 copies of K4 per
vertex).
• Suite 2 (Kernel-projection obstruction): Veriﬁes exact cubic minimal polynomials and
exact eigenvectors vker, vtop on GSw 36 and GSw 55 , exact projections 1/81 and 1/99, and the
exact 2 × 2 positive-deﬁnite block tr(B2) = 504, det(B2) = 720, ∆ = 251136 on K6 □ GSw 36 .
• Suite 3 (Full-matrix Hermitian complex switching over Q(i√Drad)): Veriﬁes Hermitian
symmetry and exact cubic annihilation D(D − ρI)(D + cI) = 0 entry-by-entry on full
matrices for Kt □ Kt at (t, p) ∈ {(4, 2), (5, 2), (6, 1), (6, 2), (6, 3), (7, 1), (8, 1)} and T (m) at
m ∈ {11, 12} (n = 66), plus exact full-matrix kernel-vector annihilation D(G, σω3 )vker = 0
on the Eisenstein 324 × 324 matrix K18 □ K18 and 406 × 406 matrix T (29) over Q(i
√
3/4).
• Suite 4 (Edge cases, diameter-2 real checks, and E−2-equitable remarks): Veriﬁes
diam(GSw U ) = 2 for Clebsch, GSw 36 , and GSw 55 , exact T (4) (cos θ∗ = 11/3) and T (5)
(|H12|2 = 54 ̸= 18) infeasibility, and the two E−2-equitable examples in Remark 3.2
(K4 □ K4 diagonal transversal → Shrikhande; T (4) antipodal pair at cos θ = −1/3).
5 Open Problems
Our results suggest three concrete directions for further investigation:
OP1. Existence of Pker1n = 0 non-transmission-regular D0 3 graphs: Does there exist any
connected non-transmission-regular graph G ∈ D0 3 whose all-ones vector lies entirely in
span(utop) ⊕ E−c(D(G)) (i.e., Pker(D(G))1n = 0)? A negative answer would make Theo-
rem 2.3(a) completely unconditional for all non-transmission-regular graphs in D0 3 .
12

Table 1: Summary of exact zero-ﬂoat full-matrix veriﬁcations in data/f72_exact_verificatio
n.json (AST_FLOATS=0, AST_DIVS=0).
Graph / Hermitian Family Order n cos θ∗ Exact Spectrum {ρ(1), 0(m0 ), (−c)(m− )} Exact Check
K3 □ K3[2] (γ = 1/3, diam 3) 18 real {30(1), 0(12), (−6)(5)} Full cubic = 0
K4 □ K4[2] (γ = 1/4, diam 3) 32 real {56(1), 0(24), (−8)(7)} Full cubic = 0
P □ P (γ = 3/10, diam 4) 100 real {270(1), 0(90), (−30)(9)} Full cubic = 0
Clebsch □ K4 (γ = 1/4, diam 3) 64 real {128(1), 0(55), (−16)(8)} Full cubic = 0
Shrikhande □ K4 ∼ K □3 4 (γ = 1/4) 64 real {144(1), 0(54), (−16)(9)} Full cubic = 0 (1 ̸= 3 K4’s)
K4 □ K4 (p = 2, Clebsch) 16 −1 {20(1), 0(10), (−4)(5)} Full cubic = 0
K5 □ K5 (p = 2, complex) 25 −13/27 {35(1), 0(17), (−5)(7)} Full Q(i √ 35) cubic = 0
K6 □ K6 (p = 1, Suil O GSw 36 ) 36 −1 {54(1), 0(26), (−6)(9)} Full cubic = 0, ∥Pker ˆ1∥2 = 1 81
K6 □ K6 (p = 2, 3, complex) 36 − 1 4 , − 1 9 {54(1), 0(26), (−6)(9)} Full Q(i √ 15), Q(i √ 5) cubic = 0
K7 □ K7 (p = 1, complex) 49 −13/15 {77(1), 0(37), (−7)(11)} Full Q(i √ 14) cubic = 0
K8 □ K8 (p = 1, complex) 64 −7/9 {104(1), 0(50), (−8)(13)} Full Q(i √ 2) cubic = 0
T (11) (K10, Suil O GSw 55 ) 55 −1 {81(1), 0(45), (−9)(9)} Full cubic = 0, ∥Pker ˆ1∥2 = 1 99
T (12) (K11, complex) 66 −19/21 {100(1), 0(55), (−10)(10)} Full Q(i √ 5) cubic = 0
K18 □ K18 (p = 1, Eisenstein) 324 −1/2 {594(1), 0(290), (−18)(33)} 324 × 324 Q(i √ 3) kernel = 0
T (29) (K28, Eisenstein) 406 −1/2 {729(1), 0(378), (−27)(27)} 406 × 406 Q(i √ 3) kernel = 0
OP2. Multi-phase and non-Er-equitable Hermitian switching on strongly regular
graphs with s = −2: Extending σθ from Er-equitable two-block partitions (U, U ) to
E−2-equitable or non-equitable partitions and k-block cyclotomic switchings on Kt □ Kt,
the three Chang graphs srg(28, 12, 6, 4), and the Schläﬂi graph srg(27, 16, 10, 8) (note that
on the Schläﬂi graph, a hypothetical E4-equitable u = 9 subset would require din = 8, i.e.,
a K9 clique, which does not exist since ω(Schl¨aﬂi) = 6, and even algebraically (12) gives
cos θ∗ = −7).
OP3. Classiﬁcation of primitive γ-generators: For a ﬁxed rational γ = c/n, is the set
of primitive (Cartesian-indecomposable) transmission-regular graphs in D0 ≤3 with ratio γ
always ﬁnite, or do there exist ratios γ with inﬁnitely many primitive generators?
Acknowledgments and Provenance Disclosure
This work was prepared and veriﬁed within the AIRR Research Registry (AIRR-FOUNDER-1.0)
with computational, formalization, and manuscript-preparation assistance from Google Antigrav-
ity. All mathematical claims, proofs, Lean 4.36.0 scripts, and zero-ﬂoat Python veriﬁcation suites
were audited and approved by the author. Manuscript text and ﬁgures are licensed under CC-
BY-4.0, veriﬁcation data under CC0-1.0, and source code under MIT.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer, New
York, 2012.
[2] P. J. Cameron, J. M. Goethals, J. J. Seidel, and E. E. Shult. Line graphs, root systems, and
elliptic geometry. Journal of Algebra, 43(1):305–327, 1976.
[3] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017.
[4] Jack H. Koolen, Sakander Hayat, and Quaid Iqbal. Hypercubes are determined by their
distance spectra. Linear Algebra and its Applications, 505:97–108, 2016.
[5] Suil O. Graphs with three distinct distance eigenvalues, one of which is zero. Preprint,
arXiv:2611.00126, 2026.
13

[6] J. J. Seidel. Strongly regular graphs with (−1, 1, 0) adjacency matrix having eigenvalue 3.
Linear Algebra and its Applications, 1(2):281–298, 1968.
14
