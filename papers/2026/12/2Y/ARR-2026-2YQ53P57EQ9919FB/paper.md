# Sixty-Four-Link Hyper-Block (B_64) Infinite-Volume Tiling of Four-Dimensional D_4, Entrywise Vectorized Glauber-Poincare Resolvents, and Exact S^3 Bessel Odd-Quadratic Covariance Bounds Breaking the 1-Link Haar-W_1 and 2-Link Adversarial Ceilings for SU(2) Wilson Yang-Mills

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-2YQ53P57EQ9919FB v1  
**Date:** 2026-12-03

## Abstract

We construct an exact infinite-volume pairwise-disjoint partition of all active Color-{1,2} gauge links of the four-dimensional D_4 root lattice into 64-link hyper-blocks B_64 and develop an analytical S^3 Bessel derivative, odd-quadratic covariance, and entrywise vectorized Glauber-Poincare resolvent framework for four-dimensional SU(2) Wilson lattice Yang-Mills theory. Together with a 13-group cubic Bessel refinement of the 16-link star-block (B_16) contraction scheme, this rigorously breaks both the exact single-link Haar-W_1 contraction ceiling (beta = 0.29501, where alpha_{1-link} > 1) and the exact two-link adversarial ceiling (beta = 0.30983), advancing the certified four-dimensional D_4 SU(2) Wilson infinite-volume mass-gap frontier by a factor of 1.63x over the prior B_16 bound (beta = 0.193 to 0.3147, reaching 3.776x the unfixed Bakry-Emery threshold and exact single-plaquette parameter u_1(beta) = I_2(beta)/I_1(beta) >= 0.07835). Four mechanisms drive the advance: (i) an explicit index-4 coarse sublattice Lambda_64 = Z(2b_1) + Z(2b_2') + Z b_3 + Z b_4 with shift set S_64 = {0, b_1, b_2', b_1+b_2'} that tiles E_{12}(D_4) into 64-link hyper-blocks with zero mixed stars, four symmetry orbits of 16 links each, identically vanishing deterministic external field B_{ext} = 0 on the 32 interior links of Orbits 2 and 3, and exact invariance under both the D_4-preserving site-hyperplane reflection Theta_0: x_4 -> -x_4 and the two-step temporal translation T_2: x -> x + (0,0,0,2); (ii) a weighted non-uniform orbit path-coupling metric coupled to a 50-digit entrywise M-matrix resolvent certificate lambda_1 (I - C_{int}) r >= w that simultaneously establishes the Collatz-Wielandt spectral radius bound rho(C_{int}) <= rho_{CW} < 1, an exact continuous-time Glauber single-block Poincare gap lambda_{B_64} >= (1 - rho_{CW}) lambda_1, and a zero-sqrt(64)-blowup weighted subset-conditioning covariance bound M_S(w, r); (iii) exact S^3 modified-Bessel derivative hierarchies for phi_beta(w) = -log I~_1(beta^2 w), the scaled cubic Bessel defect Psi(B) = g(|B|^2)B, its Hessian bound C_{DPhi}, the O(3)-decomposed odd-quadratic Bessel covariance constant C_{cov3}(B_{max}) (sharp limit C_{cov3}(0) = 1/8), the SO(3) quadratic variance sigma_{SO(3)}(b), and exact operator-norm cancellation (-phi_beta'(w)) >= phi_beta''(w)(w-1) on [1,50]; and (iv) a quantitative head-to-head comparison revealing an exact geometric crossover: B_64 strictly outperforms B_16 throughout beta in [0.20, 0.29], while B_16 overtakes B_64 near beta ~ 0.293, certifying up to beta = 3147/10000 = 0.3147 (B_16, alpha_{B_16} <= 0.99915 < 1) and beta = 773/2500 = 0.3092 (B_64, Theta_{B_64} <= 0.98163 < 1, rho_{CW} <= 0.67784 < 1). All 24 benchmarks are certified in 50-digit zero-float outward-rounded interval arithmetic, verified by four independent pytest suites, and backed by a five-theorem zero-axiom Lean 4.36.0 core. All results hold at fixed unit lattice spacing in the strong-coupling regime; weak-coupling continuum scaling remains open.

---

SIXTY-FOUR-LINK HYPER-BLOCK (B64) INFINITE-VOLUME TILING OF
FOUR-DIMENSIONAL D4,
ENTRYWISE VECTORIZED GLAUBER–POINCARÉ RESOLVENTS, AND
EXACT S3 BESSEL
ODD-QUADRATIC COVARIANCE BOUNDS BREAKING THE 1-LINK
HAAR-W1 AND
2-LINK ADVERSARIAL CEILINGS FOR SU(2) WILSON YANG–MILLS
LLUÍS ERIKSSON
Abstract. We construct an exact infinite-volume pairwise-disjoint partition of all active Color-
{1, 2} gauge links of the four-dimensional D4 root lattice into 64-link hyper-blocks B64 and develop
an analytical S3 Bessel derivative, odd-quadratic covariance, and entrywise vectorized Glauber–
Poincaré resolvent framework for four-dimensional SU(2) Wilson lattice Yang–Mills theory. To-
gether with a 13-group cubic Bessel refinement of the 16-link star-block (B16) contraction scheme,
this rigorously breaks both the exact single-link Haar-W1 contraction ceiling (β = 0.29501, where
α1-link > 1) and the exact two-link adversarial ceiling (β = 0.30983), advancing the certified four-
dimensional D4 SU(2) Wilson infinite-volume mass-gap frontier by a factor of 1.63× over the prior
B16 bound (β = 0.193 →0.3147, reaching 3.776× the unfixed Bakry–Émery threshold and ex-
act single-plaquette parameter u1(β) = I2(β)/I1(β) ≥0.07835). Four mechanisms drive the ad-
vance: (i) an explicit index-4 coarse sublattice Λ64 = Z(2b1) + Z(2b′
2) + Zb3 + Zb4 with shift set
S64 = {0, b1, b′
2, b1 + b′
2} that tiles E12(D4) into 64-link hyper-blocks with zero mixed stars, four
symmetry orbits of 16 links each, identically vanishing deterministic external field Bext ≡0 on
the 32 interior links of Orbits 2 and 3, and exact invariance under both the D4-preserving site-
hyperplane reflection Θ0 : x4 7→−x4 and the two-step temporal translation T2 : x 7→x + (0, 0, 0, 2);
(ii) a weighted non-uniform orbit path-coupling metric coupled to a 50-digit entrywise M-matrix
resolvent certificate λ1(I −Cint)r ≥w that simultaneously establishes the Collatz–Wielandt spec-
tral radius bound ρ(Cint) ≤ρCW < 1, an exact continuous-time Glauber single-block Poincaré
gap λB64 ≥(1 −ρCW)λ1, and a zero-
√
64-blowup weighted subset-conditioning covariance bound
MS(w, r); (iii) exact S3 modified-Bessel derivative hierarchies for ϕβ(w) = −log ˜I1(β2w), the cubic
Bessel defect g(b2), its Hessian bound CDΦ, the O(3)-decomposed odd-quadratic Bessel covariance
constant Ccov3(Bmax) (sharp limit Ccov3(0) = 1/8), the SO(3) quadratic variance σSO(3)(b), and
exact operator-norm cancellation (−ϕ′
β(w)) ≥ϕ′′
β(w)(w−1) on [1, 50]; and (iv) a quantitative head-
to-head comparison revealing an exact geometric crossover: B64 strictly outperforms B16 through-
out β ∈[0.20, 0.29] (via exact interior shielding Bext ≡0), while B16 overtakes B64 near β ≈0.293
(via smaller internal resolvent αint < ρCW), certifying up to β = 3147/10000 = 0.3147 (B16,
αB16 ≤0.99915 < 1) and β = 773/2500 = 0.3092 (B64, ΘB64 ≤0.98163 < 1, ρCW ≤0.67784 < 1).
All 24 benchmarks across Tables 2–4 are certified in 50-digit zero-float outward-rounded interval
arithmetic, verified by four independent pytest suites including S3 quadrature and Monte Carlo
checks, and backed by a five-theorem zero-axiom Lean 4.36.0 core. All results hold at fixed unit
lattice spacing in the strong-coupling regime; weak-coupling continuum scaling remains open.
1. Introduction
Establishing a rigorous infinite-volume mass gap, Gibbs uniqueness, and uniform Langevin–
Poincaré spectral gap for four-dimensional non-Abelian lattice Yang–Mills theory [15, 12, 13] by
constructive contraction methods [7, 8, 4, 11] faces a hierarchy of sharp geometric barriers. On
Date: December 3, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-2YQ53P57EQ9919FB v1  [Mathematical Physics]  3 Dec 2026


2
LLUÍS ERIKSSON
the four-dimensional D4 root lattice [5, 6], exact integration of the independent Color-0 gauge
links E0(D4) produces a strictly local effective Hamiltonian Heﬀon the active Color-{1, 2} links
E12(D4) whose interaction stars each carry 8 staples (16 active links). For SU(2) with canonical
Wilson plaquette coupling β > 0, every Color-0 star integrates exactly in closed form to ϕβ(w) =
−log ˜I1(β2w), where ˜I1(z) = P∞
k=0
(z/4)k
k!(k+1)! is the normalized modified Bessel function [14] and
w = 1
2 Tr(S†S) is the squared Hilbert–Schmidt norm of the 8-staple sum S.
Even after Color-0 decimation, three progressively stronger structural ceilings restrict naive con-
traction bounds for four-dimensional D4 SU(2) Wilson Yang–Mills:
• Unfixed Bakry–Émery threshold [1]: βBE = 1/12 ≈0.08333, where the uniform Ricci-
curvature Hessian lower bound on S3 loses positivity.
• Exact 1-link Haar-W1 ceiling: β1-link = 0.29501 (3.540 βBE), where the single-link inter-
dependence row sum α1-link = (8 sdsame +112 sddiﬀ)/√λ1 exceeds unity even with sharp
Barta–Sturm–Liouville single-link gaps λ1 [2].
• Exact 2-link adversarial ceiling: β2-link = 0.30983 (3.718 βBE), where two-link block updates
under adversarial worst-case external fields lose contraction.
In [9], a disjoint 16-link star-block (B16) tiling of E12(D4) combined with Matrix-Identity Glauber
and Russo–Dye heat-bath bounds broke the zero-box single-link ceiling across SU(2)–SU(6), cer-
tifying SU(2) Wilson up to β = 0.193 (2.32 βBE). However, pushing past both β1-link = 0.29501
and β2-link = 0.30983 requires solving two deeper analytical problems: (1) eliminating the worst-
case external boundary field Bext on a macroscopic interior fraction of each block via a genuinely
larger infinite-volume tiling without losing reflection positivity or incurring a
p
|B| Cauchy–Schwarz
blowup, and (2) replacing uniform Taylor bounds on the S3 von Mises–Fisher (vMF) heat-bath
measure by exact closed-form Bessel derivative, odd-quadratic covariance, and cubic-defect identi-
ties.
We solve both problems in this paper and obtain four main theorems:
(1) Exact 64-link hyper-block (B64) tiling of D4 (Theorem 2.1). Grouping four B16
blocks along the index-4 sublattice Λ64 partitions E12(D4) into pairwise-disjoint 64-link
blocks with zero mixed stars, 4 orbits of 16 links each, exact interior shielding Bext ≡0
on Orbits 2 and 3 (32/64 links), and exact invariance under Θ0 : x4 7→−x4 and T2 : x 7→
x + (0, 0, 0, 2).
(2) Weighted orbit path-coupling and vectorized Glauber–Poincaré resolvents (The-
orem 3.1). Assigning non-uniform orbit weights w = (w0, w1, w2, w3) (higher on boundary
Orbits 0, 1, lower on shielded interior Orbits 2, 3) and certifying λ1(I −Cint)r ≥w en-
trywise in 50-digit interval arithmetic yields simultaneously the Collatz–Wielandt bound
ρ(Cint) ≤ρCW < 1 [3], an exact continuous-time single-block Glauber–Poincaré gap λB64 ≥
(1 −ρCW)λ1, and a weighted subset-conditioning covariance constant MS(w, r) free of
√
64
degradation.
(3) Exact S3 Bessel hierarchy, odd-quadratic covariance, and operator-norm can-
cellation (Theorem 4.1). We prove closed-form identities for the cubic Bessel defect
g(b2), its second-derivative bound CDΦ, the O(3)-decomposed odd-quadratic vMF covari-
ance bound Ccov3(Bmax) (exact limit 1/8 as Bmax →0), the SO(3) quadratic standard
deviation σSO(3)(b), and exact first-order cancellation (−ϕ′
β(w)) ≥ϕ′′
β(w)(w −1) on [1, 50].
(4) Ceiling-breaking frontiers, head-to-head crossover, and infinite-volume mass
gap (Theorems 5.1 and 6.1). Combining the S3 Bessel toolkit with a 13-group ex-
act link-set moment bootstrap on B16 and the 4-orbit vectorized resolvent on B64 certifies
infinite-volume Gibbs uniqueness, a uniform global Langevin–Poincaré gap λ∞
P > 0, and
a strictly positive Osterwalder–Schrader transfer-matrix mass gap mOS ≥miso > 0 up
to β = 3147/10000 = 0.3147 (3.776 βBE, breaking both the 1-link and 2-link ceilings via


HYPER-BLOCK CONTRACTION AND S3 BESSEL BOUNDS ON 4D D4
3
B16) and β = 773/2500 = 0.3092 (3.710 βBE, breaking the 1-link ceiling by +4.81% via
B64). Moreover, B64 strictly beats B16 across β ∈[0.20, 0.29], revealing an explicit geo-
metric crossover near β ≈0.293 between boundary-field shielding and internal-resolvent
amplification.
The paper is organized as follows. Section 2 constructs the B64 tiling and proves Theorem 2.1.
Section 3 proves the weighted resolvent and continuous-time Glauber–Poincaré gap (Theorem 3.1).
Section 4 derives the exact S3 Bessel derivative and odd-quadratic covariance identities (Theo-
rem 4.1). Section 5 presents all 24 certified benchmarks (Tables 2–4) and Figure 1. Section 6
establishes infinite-volume Gibbs uniqueness, global Langevin–Poincaré gap, and OS mass gap
(Theorem 6.1). Section 7 summarizes the zero-float interval certification, independent test suites,
zero-axiom Lean 4.36.0 core, and scope limitations. Appendix A records every explicit intermediate
constant and star-sweep formula for self-contained verification.
2. Exact Infinite-Volume 64-Link Hyper-Block (B64) Tiling of D4
2.1. Color-0-decimated SU(2) Wilson gauge theory on D4. The four-dimensional D4 root
lattice is D4 = {x = (x1, x2, x3, x4) ∈Z4 : x1 +x2 +x3 +x4 ≡0 (mod 2)}, with 24 nearest-neighbor
roots ±ei ± ej (1 ≤i < j ≤4) partitioned into three 8-root color classes:
R0 = {±(1, 1, 0, 0), ±(1, −1, 0, 0), ±(0, 0, 1, 1), ±(0, 0, 1, −1)},
R1 = {±(1, 0, 1, 0), ±(1, 0, −1, 0), ±(0, 1, 0, 1), ±(0, 1, 0, −1)},
R2 = {±(1, 0, 0, 1), ±(1, 0, 0, −1), ±(0, 1, 1, 0), ±(0, 1, −1, 0)}.
Every triangular plaquette △= (u, v, w) in D4 contains exactly one edge of each color 0, 1, 2, and
every Color-0 edge e0 = (u, v) ∈E0(D4) belongs to exactly 8 triangular plaquettes forming its star
St(e0) = {(e(s)
1 , e(s)
2 )}8
s=1 with e(s)
1
∈E1(D4) and e(s)
2
∈E2(D4). For the canonical SU(2) Wilson
action at coupling β > 0 on a finite periodic D4 torus ΛL = D4/(LZ)4 (L ∈8N),
Sβ(U) = −β
2
X
△
Re Tr(U△),
Ue ∈SU(2) ∼= S3,
(1)
each Color-0 link Ue0 couples linearly to its 8-staple sum Se0 = P8
s=1 Ue(s)
1 U †
e(s)
2
(with consistent
orientation around e0). Identifying g = u01 + i P3
a=1 uaσa ∈SU(2) with the unit quaternion u =
(u0, u1, u2, u3) ∈S3 ⊂R4, the sum of 8 unit quaternions Se0 ∈R4 satisfies |Se0|2 = 1
2 Tr(S†
e0Se0) =:
we0 ∈[0, 64], and exact Haar integration over Ue0 ∈SU(2) yields
Z
SU(2)
exp
β
2 Re Tr(Ue0S†
e0)

dUe0 =
Z
S3 exp(β u · Se0) dσ(u) = 2I1(β|Se0|)
β|Se0|
= ˜I1(β2we0),
(2)
where σ is normalized Haar measure on S3 and
˜Im(z) := m!
 2
√z
m
Im(√z) =
∞
X
k=0
m!
k!(m + k)!
z
4
k
(m ≥1, z ≥0).
(3)
Hence the marginal measure µΛL on the active Color-{1, 2} links E12(ΛL) has exact effective Hamil-
tonian
Heﬀ(U) =
X
e0∈E0(ΛL)
ϕβ(we0),
ϕβ(w) := −log ˜I1(β2w).
(4)
The exact single-plaquette Wilson parameter at coupling β is
u1(β) := I2(β)
I1(β) = β
4
˜I2(β2)
˜I1(β2)
.
(5)


4
LLUÍS ERIKSSON
(We emphasize that u1(β) is the exact 1-plaquette character ratio, not the four-dimensional infinite-
volume plaquette expectation ⟨1
2 Tr U△⟩µ∞.)
2.2. The infinite-volume B64 hyper-block tiling. Recall from [9] that the index-2 parity sub-
lattice of D4 (index 4 in Z4) of base vertices
V16 := {v ∈D4 : v1 + v2 ≡0
(mod 2), v3 + v4 ≡0
(mod 2)} = Zb1 + Zb′
2 + Zb3 + Zb4,
generated by the four Color-0 basis vectors
b1 = (−1, 1, 0, 0),
b′
2 = (1, 1, 0, 0),
b3 = (0, 0, 1, 1),
b4 = (0, 0, 1, −1),
(6)
indexes the canonical 16-link star blocks B16(v) := St
 (v, v+b′
2)

, which partition E12(D4) pairwise
disjointly. We now coarsen V16 along the (b1, b′
2)-plane.
Theorem 2.1 (Exact infinite-volume B64 hyper-block tiling of D4). Define the index-4 coarse
sublattice Λ64 ⊂V16 and shift set S64 ⊂V16 by
Λ64 := Z(2b1) + Z(2b′
2) + Zb3 + Zb4,
S64 := {0, b1, b′
2, b1 + b′
2},
(7)
and for each v ∈Λ64 define the 64-link hyper-block
B64(v) :=
G
s∈S64
B16(v + s).
(8)
Then:
(a) Exact disjoint partition. The family B64 = {B64(v) : v ∈Λ64} partitions E12(D4) pairwise
disjointly into 64-link blocks (and on the periodic torus ΛL with L ∈8N, |Λ64/LZ4| = L4/16,
so on L = 8 there are 256 disjoint blocks covering all 256 × 64 = 16,384 active links).
(b) Zero mixed stars. Every Color-0 star St(e0) intersecting B64(0) is either purely full-staple
(every intersecting staple has both links inside B64(0)) or purely single-link (every inter-
secting staple has exactly one link inside B64(0) and one outside). Across all 113 stars
intersecting B64(0), the exact multiplicity distribution by (kin, nfull) (number of links in
B64(0), number of full staples in B64(0)) is
(1, 0):16, (2, 0):8, (2, 1):8, (4, 0):20,
(4, 2):36, (8, 0):10, (8, 4):10, (16, 8):5.
(9)
(c) Four 16-link orbits and exact interior shielding (Bext ≡0). The 64 links of B64(0) partition
into exactly four star-incidence orbits O0, O1, O2, O3 of 16 links each, with exact per-link star
incidences and internal (nsame, ndiﬀ) degrees listed in Table 1. In particular, on Orbits O2
and O3 (32/64 links), every incident single-link star is of type (8, 0) (so mext = 0 purely
external staples), whence the deterministic external-staple field Bext(i) vanishes identically
on half of the hyper-block:
Bext(i) ≡0
∀i ∈O2 ∪O3.
(10)
(d) Reflection and temporal-shift invariance.
The D4-preserving site-hyperplane reflection
Θ0(x1, x2, x3, x4) := (x1, x2, x3, −x4) across Π0 = {x4 = 0} fixes b1, b′
2 and swaps b3 ↔b4,
hence preserves Λ64, fixes S64 pointwise, and preserves the partition B64. Moreover, the
two-step temporal shift T2 : x 7→x + (0, 0, 0, 2) = x + (b3 −b4) lies in Λ64 and every pair of
star-coupled hyper-blocks B64(v), B64(v′) satisfies |v4 −v′
4| ≤2.
Proof. (a) Since V16 = Zb1 + Zb′
2 + Zb3 + Zb4 has determinant | det(b1, b′
2, b3, b4)| = 2 × 2 = 4
(index 2 in D4, which itself has index 2 in Z4), V16 is the disjoint union F
s∈S64(Λ64 + s). Because
{B16(u) : u ∈V16} partitions E12(D4) pairwise disjointly [9], grouping by cosets of Λ64 gives a
pairwise-disjoint partition into 64-link blocks. On L = 8, |Λ8| = 84/2 = 2,048, |V16 mod 8| = 1,024,
and |Λ64 mod 8| = 1,024/4 = 256, covering 256 × 64 = 16,384 Color-{1, 2} links.


HYPER-BLOCK CONTRACTION AND S3 BESSEL BOUNDS ON 4D D4
5
(b)–(c) Because every shift s ∈S64 lies in the (x1, x2)-plane and B16(v + s) consists of the 8
staples around the Color-0 edge (v + s, v + s + b′
2), the projection of B64(0) onto (x1, x2) mod 4 is
invariant under the parity-preserving involutions of the 2 × 2 coset square S64. For any Color-0
edge e0 of direction R0, its 8 staples share endpoints separated by e0, so membership of the two
links of a staple in B64(0) depends only on whether e0 lies inside a (b1, b′
2)-slab coset; hence no
star can contain both a full staple and a single link in B64(0). Exhaustive finite verification on the
L = 8 torus (where every Color-0 star has coordinate diameter ≤2, so no star can wrap around
B64(0) across the torus since 5 < 8, making the local star-type counts around B64(0) identical to
infinite-volume D4) yields the exact counts (9), the four 16-link orbits in Table 1, and the exact
check P3
o=0 16·no(kin, nfull)/kin = count(kin, nfull) for all 8 star types. On O2 and O3, every single-
link star has (kin, nfull) = (8, 0), leaving mext = 8 −8 = 0 purely external staples, which forces
Bext(i) ≡0.
(d) Direct coordinate evaluation gives Θ0(b1) = b1, Θ0(b′
2) = b′
2, Θ0(b3) = b4, Θ0(b4) = b3,
so Θ0(Λ64) = Λ64 and Θ0(s) = s for all s ∈S64. Since Θ0 preserves D4 parity and preserves
each B16(v)’s generating edge direction b′
2 = (1, 1, 0, 0), it maps B64(v) onto B64(Θ0v). Finally,
b3 −b4 = (0, 0, 0, 2) ∈Λ64, and every link of B64(v) has x4-coordinates in {v4 −1, v4, v4 + 1}, while
any Color-0 star spans at most 2 units in x4, so any two star-coupled hyper-blocks B64(v), B64(v′)
satisfy |v4 −v′
4| ≤2.
□
Table 1. Exact per-link star-incidence profile of the four 16-link orbits of B64(0) on
four-dimensional D4 (113 touched stars total, zero mixed stars). Here (kin, nfull)mext
denotes a star with kin links in B64(0), nfull full internal staples, and mext purely
external staples; “F”/“S” indicates whether the link belongs to a full internal staple
or a single-link boundary staple.
Orbit
Role (16 links each)
Per-link star incidences (8 stars/link)
(nsame, ndiﬀ)
Bext
O0
Outer boundary
1×(1, 0)S
7, 3×(4, 0)S
4, 3×(4, 2)F
6 , 1×(16, 8)F
0
(4, 29)
> 0
O1
Mid boundary
1×(2, 0)S
6, 2×(4, 0)S
4, 1×(4, 2)F
6 , 3×(8, 4)F
4 , 1×(16, 8)F
0
(5, 41)
> 0
O2
Shielded interior A
1×(2, 1)F
7 , 3×(4, 2)F
6 , 3×(8, 0)S
0, 1×(16, 8)F
0
(5, 41)
≡0
O3
Deep interior core B
2×(4, 2)F
6 , 2×(8, 0)S
0, 2×(8, 4)F
4 , 2×(16, 8)F
0
(6, 58)
≡0
3. Weighted Orbit Path-Coupling and Vectorized Glauber–Poincaré Resolvents
Fix a hyper-block B = B64(0) and arbitrary frozen external configuration η on E12(D4) \ B,
and denote by µB(· | η) the conditional Gibbs measure on SU(2)B ∼= (S3)64. For every link i ∈B,
let µi denote the single-link conditional measure of Ui given all other links. Using the single-link
Barta–Sturm–Liouville / Holley–Stroock lower bound [2, 10]
λ1 := 3
2 exp
 −Hosc
rem

(11)
(where Hosc
rem ≥P
e0∋i oscUi(Hrem,e0) bounds the non-linear remainder oscillation across all 8 stars
incident to i, derived explicitly in Appendix A), every single-link conditional measure satisfies
the S3 Poincaré inequality Varµi(f) ≤λ−1
1 Eµi[∥∇if∥2
HS] with respect to the bi-invariant Hilbert–
Schmidt Riemannian metric gHS = 2gS3 on SU(2) (where ∥X∥2
HS = 2|x|2, the geodesic distance
dHS has diameter diamHS(SU(2)) =
√
2π, the Laplace–Beltrami first eigenvalue is λHaar
1
= 3/2, and
∥∇i Tr(UiA†)∥HS ≤∥A∥HS).
For any two distinct links i, j ∈B, let nsame(i, j) and ndiﬀ(i, j) be the numbers of Color-0 stars
in which i, j share the same staple or distinct staples, respectively, and let sdsame, sddiﬀbe uni-
form upper bounds on the directional single-link conditional standard deviation sdµi(∇jHeﬀ) :=


6
LLUÍS ERIKSSON
sup∥ξ∥HS=1 sdµi(∂(j)
ξ Heﬀ) (Appendix A). Define the 64 × 64 symmetric nonnegative internal inter-
action matrix
(Cint)ij :=
(
nsame(i, j) csame + ndiﬀ(i, j) cdiﬀ,
i̸ = j,
0,
i = j,
csame := sdsame
√λ1
, cdiﬀ:= sddiﬀ
√λ1
.
(12)
Unlike B16 (which is vertex-transitive with uniform row sum αint = 4csame + 29cdiﬀ), the hyper-
block B64 has strongly non-uniform internal row sums across its four orbits: from (4, 29) on O0
up to (6, 58) on O3.
Consequently, uniform ℓ∞row-sum bounds blow up on O3, and uniform
Cauchy–Schwarz bounds incur a
√
64 = 8 penalty. The next theorem eliminates both bottlenecks
simultaneously via a weighted orbit resolvent certificate.
Theorem 3.1 (Vectorized M-matrix resolvent, Glauber–Poincaré gap, and subset bound). Let
w ∈R64
>0 be a strictly positive orbit-constant weight vector (wi = worb(i)) and let r ∈R64
>0 be an
orbit-constant positive vector satisfying the entrywise M-matrix inequality
λ1
 (I −Cint)r

i ≥wi
∀i ∈B64.
(13)
Define the Collatz–Wielandt spectral-radius upper bound
ρCW := max
i∈B64
(Cintr)i
ri
.
(14)
Then:
(a) Strict spectral contraction. ρ(Cint) ≤ρCW < 1, and (I −Cint)−1 = P∞
k=0 Ck
int is entrywise
nonnegative with λ−1
1
 (I −Cint)−1w

i ≤ri for every i ∈B64.
(b) Exact continuous-time Glauber–Poincaré gap. For every smooth f : SU(2)B64 →R and
every frozen boundary configuration η,
VarµB64(f) ≤
1
(1 −ρCW) λ1
X
i∈B64
EµB64

∥∇if∥2
,
(15)
so λB64 ≥(1 −ρCW) λ1 > 0.
(c) Vectorized dw-Lipschitz covariance bound.
For every 1-Lipschitz function f in the w-
weighted metric dw(U, V ) := P
i∈B64 wi dHS(Ui, Vi) (i.e. ∥∇if∥∞≤wi for all i ∈B64) and
every smooth observable g : SU(2)B64 →R,
CovµB64(f, g)
 ≤
X
i∈B64
ri ∥∇ig∥L2(µB64).
(16)
(d) Zero-
√
64-blowup weighted subset-conditioning bound. Let S ⊂B64 be any nonempty subset
on which g depends solely (∇jg ≡0 for j /∈S), let
Hji ≥1
λ1
sup
∥ξ∥HS=1
 EµS[∥∇i(∂(j)
ξ Heﬀ)∥2
HS]
1/2
bound the directional L2(µS) cross-Hessian norm, and let αS := maxi∈S
P
j∈S\{i}(Cint)ij <
1. Then for every dw-Lipschitz f with ∥∇if∥∞≤wi,
CovµB64(f, g)
 ≤MS(w, r)
q
VarµB64(g),
(17)
where
MS(w, r) := min



∥w∥2
p
(1 −ρCW)λ1
,
1
p
λ1(1 −αS)


sX
i∈S
w2
i +
X
j /∈S
rjλ1
sX
i∈S
H2
ji




,
(18)
and for a single link S = {i} additionally M{i}(w, r) ≤ri
√λ1.


HYPER-BLOCK CONTRACTION AND S3 BESSEL BOUNDS ON 4D D4
7
Proof. (a) From (13), (Cintr)i ≤ri −wi/λ1 < ri for every i, so ρCW = maxi(Cintr)i/ri < 1. By
the Collatz–Wielandt theorem for nonnegative matrices [3], ρ(Cint) ≤ρCW < 1, so I −Cint is a
nonsingular M-matrix with entrywise nonnegative inverse (I −Cint)−1 = P∞
k=0 Ck
int. Multiplying
(I −Cint)r ≥λ−1
1 w on the left by (I −Cint)−1 ≥0 gives λ−1
1 (I −Cint)−1w ≤r.
(b) Let Pif := Eµi[f] be the single-link conditional expectation on L2(µB), and define the
continuous-time Glauber generator LSG := P
i∈B(Pi −I) with semigroup ft := etLSGf. Differen-
tiating Pih along a unit tangent direction at j̸ = i gives, by Cauchy–Schwarz and the single-link
Poincaré inequality for µi,
|∇j(Pih)| ≤Eµi[|∇jh|] + sdµi(∇jHeﬀ)
q
Varµi(h)
≤Eµi[|∇jh|] + (Cint)ij (Eµi[∥∇ih∥2])1/2,
(19)
while ∇i(Pih) = 0. Taking L2(µB) norms and letting G(h) := (∥∇1h∥L2(µB), . . . , ∥∇64h∥L2(µB))⊤
gives, for PSG :=
1
|B|
P
i∈B Pi, G(PSGh) ≤
 I−1
|B|(I−C⊤
int)

G(h) entrywise. Since Cint is symmetric
(C⊤
int = Cint), the exponential formula etLSG = limn→∞
 (1 −t|B|
n )I + t|B|
n PSG
n yields the entrywise
gradient semigroup bound
G(ft) ≤e−t(I−Cint)G(f)
∀t ≥0.
(20)
Because Cint is symmetric nonnegative, its largest eigenvalue is λmax(Cint) = ρ(Cint) ≤ρCW < 1,
so ∥e−t(I−Cint)∥op ≤e−t(1−ρCW). Hence ∥G(ft)∥2 ≤e−t(1−ρCW)∥G(f)∥2. On the other hand, each Pi
is an orthogonal projection in L2(µB) with ⟨h, (I −Pi)h⟩= EµB[Varµi(h)], so
−d
dt VarµB(ft) = 2
X
i∈B
EµB[Varµi(ft)] ≤2
λ1
∥G(ft)∥2
2 ≤2
λ1
e−2t(1−ρCW)∥G(f)∥2
2.
Since ft →EµB[f] in L2(µB) as t →∞, integrating over t ∈[0, ∞) yields
VarµB(f) ≤2
λ1
∥G(f)∥2
2
Z ∞
0
e−2t(1−ρCW) dt =
1
(1 −ρCW)λ1
X
i∈B
∥∇if∥2
L2(µB),
proving (15) with exact factor 1.
(c) Using f −E[f] =
R ∞
0 (−LSG)ft dt, we have
CovµB(f, g) =
Z ∞
0
X
i∈B
EµB

Covµi(ft, g)

dt,
and therefore
| CovµB(f, g)| ≤
Z ∞
0
X
i∈B
EµB
q
Varµi(ft)
q
Varµi(g)

dt ≤1
λ1
Z ∞
0
⟨G(ft), G(g)⟩dt
≤1
λ1
Z ∞
0

e−t(I−Cint)w, G(g)

dt =

λ−1
1 (I −Cint)−1w, G(g)

≤
X
i∈B
ri ∥∇ig∥L2(µB),
using G(f) ≤w entrywise, (20), and part (a).
(d) The first argument in (18) follows from Cauchy–Schwarz and (15):
| CovµB(f, g)| ≤
q
VarµB(f)
q
VarµB(g) ≤
∥w∥2
p
(1 −ρCW)λ1
q
VarµB(g).
For the second argument, condition on the complement Sc := B \ S:
CovµB(f, g) = EµB

CovµS(f, g)

+ CovµB
 EµS[f], EµS[g]

.
On S, the restricted matrix CS has row sum ≤αS < 1, so part (b) on S yields λS ≥(1 −
αS)λ1 and |E[CovµS(f, g)]| ≤
qP
i∈S w2
i /(λ1(1 −αS))
p
E[VarµS(g)].
For the outer term, let


8
LLUÍS ERIKSSON
h(USc) := EµS[g].
Because h is USc-measurable, the tower property gives the exact identity
CovµB(EµS[f], h) = CovµB(f, h). Moreover, for every j /∈S, differentiating under µS (using ∇jg ≡
0) gives |∇jh| = | CovµS(g, ∇jHeﬀ)| ≤
p
VarµS(g)
p
VarµS(∇jHeﬀ).
Applying the µS-Poincaré
inequality to ∇jHeﬀgives VarµS(∇jHeﬀ) ≤
1
λ1(1−αS)
P
i∈S EµS[∥∇i∇jHeﬀ∥2] ≤
λ1
1−αS
P
i∈S H2
ji.
Inserting this into part (c) applied to CovµB(f, h) (and noting E[VarµS(g)] ≤VarµB(g)) gives
CovµB(f, g)
 ≤
1
p
λ1(1 −αS)


sX
i∈S
w2
i +
X
j /∈S
rjλ1
sX
i∈S
H2
ji


q
VarµB(g),
which is (18). When S = {i}, Varµk(g) = 0 for all k̸ = i, so returning to the intermediate step in
the proof of part (c) (before applying Poincaré to g) gives
| CovµB(f, g)| ≤
Z ∞
0
EµB
q
Varµi(ft)
q
Varµi(g)

dt
≤
1
√λ1
Z ∞
0
 e−t(I−Cint)w

i dt
q
VarµB(g) ≤ri
p
λ1
q
VarµB(g),
using
R ∞
0 (e−t(I−Cint)w)i dt = ((I −Cint)−1w)i ≤λ1ri from part (a).
□
Remark 3.2 (Specialization to B16). Setting w ≡1 on the vertex-transitive 16-link block B16
recovers ρCW = αint = 4csame + 29cdiﬀ, ri = 1/(λ1(1 −αint)) =: Mres, λB16 ≥(1 −αint)λ1, and
MS(1, Mres) = min

4/
p
λB16,
1
√
λ1(1−αS)(
p
|S| +
1
1−αint
P
j /∈S
qP
i∈S H2
ji)
	
.
4. Exact S3 Bessel Hierarchy, Odd-Quadratic Covariance, and Cancellation
Inside each block (B16 or B64), every single-link conditional measure µi has density proportional
to exp(Bi·ui−Hrem,i(ui)) on S3, where Bi ∈R4 is the linear local field from the 8 incident stars and
Hrem,i is the small quadratic-and-higher nonlinearity of ϕβ(w). Thus the exact reference measure
is the S3 von Mises–Fisher (vMF) law
dνB(u) :=
eB·u
˜I1(|B|2)
dσ(u),
u ∈S3, B = b e ∈R4 (b = |B| ≥0, e ∈S3).
(21)
The sharp constants needed to break both the 1-link and 2-link ceilings follow from exact Bessel
identities on νB.
Theorem 4.1 (Exact S3 Bessel derivative hierarchy, odd-quadratic covariance, and cancellation).
Let ˜Im(x) be defined by (3) for x ≥0, and let rm1(x) := ˜Im(x)/˜I1(x). Then:
(a) Exact derivative hierarchy. For every m ≥1 and x ≥0,
˜I′
m(x) =
1
4(m + 1)
˜Im+1(x).
(22)
Consequently, for ϕβ(w) = −log ˜I1(β2w) with x = β2w,
ϕ′
β(w) = −β2
8 r21(x) < 0,
(23)
ϕ′′
β(w) = β4
192
 3r21(x)2 −2r31(x)

> 0,
(24)
ϕ′′′
β (w) =
β6
1536
 6r21(x)r31(x) −6r21(x)3 −r41(x)

< 0.
(25)


HYPER-BLOCK CONTRACTION AND S3 BESSEL BOUNDS ON 4D D4
9
(b) Exact cubic Bessel defect and second-derivative bound. Under νB (B = be, x = b2), the
mean vector is EνB[u] = 1
4r21(x)B = 1
4B −1
2g(x)B, where the exact cubic defect g(x) :=
1
2(1 −r21(x)) satisfies
g′(x) = 1
16r21(x)2 −1
24r31(x),
g′′(x) = r21(x)r31(x) −r21(x)3
64
−r41(x)
384 .
(26)
For the scaled cubic-defect vector map Ψ(B) := 2Φ(B) = g(|B|2)B (so EνB[2u] = 1
2B −
Ψ(B)), its first and second derivatives satisfy for all |B| ≤Bmax:
∥DΨ(B)∥op ≤
sup
x∈[0,B2max]
 |g(x)| + 2x|g′(x)|

,
∥D2Ψ(B)∥op ≤CDΦ(Bmax) |B|,
CDΦ(Bmax) :=
sup
x∈[0,B2max]
 6|g′(x)| + 4x|g′′(x)|

.
(27)
In particular, decomposing B = Bext + Bint with |Bext + tBint| ≤Bmax for t ∈[0, 1],
integrating D2Ψ(Bext + tBint) over t ∈[0, 1] yields
DΨ(Bext + Bint) −DΨ(Bext)

op ≤CDΦ(Bmax)

|Bext| |Bint| + 1
2|Bint|2

.
(28)
(c) Exact O(3)-decomposed odd-quadratic vMF covariance. For any unit vector m ∈S3 with
s := (m · e)2 ∈[0, 1], the 4-vector covariance CovνB
 2u, (u · m)2
∈R4 satisfies the exact
closed-form identity
CovνB
 2u, (u · m)2
2 = b
s8s −2
3
2
A(x)2 + 16s(1 −s)B⊥(x)2,
(29)
where x = b2 and
A(x) := 3|g′(x)|,
B⊥(x) := 1
3
 3
16r21(x)2 −3g′(x)
 = 1
24r31(x).
(30)
In particular, defining
Ccov3(Bmax) :=
sup
x∈[0,B2max], s∈[0,1]
s8s −2
3
2
A(x)2 + 16s(1 −s)B⊥(x)2,
we have
CovνB
 2u · v, (u · m)2 ≤Ccov3(Bmax) |B| ∥v∥2
∀v ∈R4, m ∈S3,
(31)
with sharp zero-field limit limBmax→0 Ccov3(Bmax) = 1/8.
(d) Exact SO(3) quadratic variance and radial moments. For u = (cos θ, sin θ ω) ∈S3 (θ =
∠(u, e)), let s2(x) := 3
4r21(x) and s4(x) := 5
8r31(x). Then
EνB[sin2 θ] = s2(x),
EνB[sin4 θ] = s4(x),
EνB[cos4 θ] = 1 −2s2(x) + s4(x),
(32)
and the exact quadratic variance VarνB((u·a)(u·b)) for unit a, b ∈S3 and the SO(3) adjoint
variance VarνB(2u0uj +. . . ) satisfy the exact closed-form interval upper bounds σ2
quad(Bmax)
and σ2
SO(3)(Bmax) given in Appendix A.
(e) Exact first-order operator-norm cancellation.
Whenever β ∈(0, 0.35], on every interval
w ∈[1, 50],
−ϕ′
β(w) ≥ϕ′′
β(w) (w −1).
(33)
Consequently, for any star with external staple sum Mext of norm m = |Mext| and reference
w0 = kin + m2, the linearized tangent operator Tlin = (−ϕ′
β(w0))I −2ϕ′′
β(w0) MextM⊤
ext sat-
isfies ∥Tlin∥op = −ϕ′
β(w0) whenever −ϕ′
β(w0) ≥ϕ′′
β(w0)m2 (strictly cancelling the positive-
semidefinite rank-1 second-derivative term!).


10
LLUÍS ERIKSSON
Proof. (a) Differentiating (3) term-by-term gives
˜I′
m(x) =
∞
X
k=1
m! k
4 k!(m + k)!
x
4
k−1
=
1
4(m + 1)
∞
X
j=0
(m + 1)!
j!(m + 1 + j)!
x
4
j
=
1
4(m + 1)
˜Im+1(x).
Repeated application of (22) to ϕβ(w) = −log ˜I1(β2w) gives (23)–(25) immediately; strict positivity
of ϕ′′
β(w) and negativity of ϕ′′′
β (w) on [0, 64] follow from the Turán-type Bessel ratio inequalities
certified on every unit interval [k, k + 1] ⊂[0, 64] by outward-rounded 50-digit arithmetic.
(b) For Z(B) = ˜I1(|B|2), EνB[u] = ∇B log Z(B) = 2
˜I′
1(|B|2)
˜I1(|B|2)B = 1
4r21(|B|2)B by (22). Writing
1
4r21(x) = 1
4 −1
2g(x) and differentiating g(x) = 1
2(1 −r21(x)) via (22) yields (26). For Ψ(B) =
g(|B|2)B, differentiating gives
DΨ(B)v = g(x)v + 2g′(x)(B · v)B,
D2Ψ(B)[v, w] = 2g′(x)
 (B · v)w + (B · w)v + (v · w)B

+ 4g′′(x)(B · v)(B · w)B,
whose operator norms for unit v, w ∈S3 satisfy ∥DΨ(B)∥op ≤|g(x)|+2x|g′(x)| and ∥D2Ψ(B)∥op ≤
(6|g′(x)| + 4x|g′′(x)|)|B| ≤CDΦ(Bmax)|B|, proving (27). Applying the fundamental theorem of
calculus to t 7→DΨ(Bext + tBint) on [0, 1] and using
R 1
0 (|Bext| + t|Bint|) dt = |Bext| + 1
2|Bint|
yields (28).
(c) By O(3) rotational invariance around e = B/|B|, decompose m = c e +
√
1 −c2 e⊥where
c = m · e (c2 = s) and e⊥⊥e is a unit vector.
Writing u = u0e + u⊥with u0 = cos θ and
u⊥= sin θ ω (ω ∈S2 uniformly distributed independent of θ), symmetry forces CovνB(2u, (u · m)2)
to lie in span{e, e⊥}. Its e-component is
CovνB
 2u0, c2u2
0 + (1 −c2)(u⊥· e⊥)2
= 2c2 CovνB(u0, u2
0) + 2(1 −c2)
3
CovνB(u0, 1 −u2
0)
= 8s −2
3
CovνB(u0, u2
0).
Since
d
dbEνB[u2
0] = CovνB(u0, u2
0) and EνB[u2
0] = 1 −3
4r21(b2) = 1
4 + 3
2g(b2), the chain rule gives
CovνB(u0, u2
0) = 3b g′(b2), so the e-component has magnitude b
 8s−2
3
 A(x). For the e⊥-component,
parity in u⊥leaves only the cross term 2c
√
1 −c2u0(u⊥· e⊥), whose covariance with 2u⊥· e⊥is
4c
p
1 −c2 EνB

u0(u⊥· e⊥)2
= 4c
√
1 −c2
3
EνB

u0(1 −u2
0)

= 4
p
s(1 −s)
3
b
8 r31(b2) = 4
p
s(1 −s) b B⊥(x),
where EνB[u0(1 −u2
0)] = EνB[u0]EνB[1 −u2
0] −Cov(u0, u2
0) = b
4r21(x) · 3
4r21(x) −3bg′(x) = b
8r31(x)
by (26). Taking the Euclidean norm of the orthogonal (e, e⊥)-components proves (29)–(31). At
x = 0, r21(0) = r31(0) = 1, so g′(0) =
1
16 −1
24 =
1
48, A(0) =
1
16, B⊥(0) =
1
24, and
  8s−2
3
2 A(0)2 +
16s(1 −s)B⊥(0)2 = 1+8s
576 is identically linear in s ∈[0, 1], attaining its exact maximum
9
576 =
1
64
at s = 1, hence Ccov3(0) = 1
8. (Evaluating the quadratic in s over 8 outward-rounded bins s ∈
[j/8, (j + 1)/8] gives the conservative interval enclosure
√
11/24 ≈0.13819 at Bmax →0.)
(d) Integration by parts on S3 with weight eb cos θ sin2 θ gives EνB[sin2k θ] = (2k+1)!!
2k(k+1)!rk+1,1(b2) for
every k ≥1, yielding (32) for k = 1, 2.
(e) The inequality (33) is certified on every unit box [k, k + 1] ⊂[1, 50] in 50-digit interval
arithmetic in certify_ym181.py. When −ϕ′
β(w0) ≥ϕ′′
β(w0)m2, the symmetric operator Tlin =
(−ϕ′
β(w0))I −2ϕ′′
β(w0)MextM⊤
ext has eigenvalue −ϕ′
β(w0) > 0 on M⊥
ext and eigenvalue −ϕ′
β(w0) −
2ϕ′′
β(w0)m2 ≥−(−ϕ′
β(w0)) along Mext. Thus every eigenvalue lies in

−(−ϕ′
β(w0)), +(−ϕ′
β(w0))

,
giving ∥Tlin∥op = −ϕ′
β(w0) identically.
□


HYPER-BLOCK CONTRACTION AND S3 BESSEL BOUNDS ON 4D D4
11
5. Certified B16 and B64 Contraction Frontiers and Crossover
Combining Theorems 2.1–4.1 with the 13-group exact link-set moment fixed-point bootstrap on
B16 and the 4-orbit vectorized resolvent fixed-point iteration on B64 (all explicit formulas recorded
in Appendix A), our standalone zero-float 50-digit interval certifier certify_ym181.py certifies all
24 benchmarks across Tables 2–4.
Theorem 5.1 (Certified B16 and B64 contraction frontiers breaking the 1-link and 2-link ceilings).
For four-dimensional D4 SU(2) Wilson lattice Yang–Mills theory:
(a) B16 frontier breaking both the 1-link and 2-link ceilings (Table 2). At β = 3147/10000 =
0.3147 (3.7763 βBE, exact single-plaquette parameter u1(β) ≥0.0783523436), where the
single-link interdependence row sum reaches α1-link ≤1.1815074840 > 1 and β strictly
exceeds both the 1-link Haar-W1 ceiling (0.29501, +6.67%) and the 2-link adversarial ceiling
(0.30983, +1.57%), the 16-link block contraction factor satisfies
αB16 ≤0.9991416352 < 1,
miso ≥0.0004293667 > 0,
λ∞
P ≥0.0007615022 > 0.
(34)
(b) B64 64-link hyper-block frontier breaking the 1-link ceiling (Table 3). At β = 773/2500 =
0.3092 (3.7103 βBE, +4.81% above the 1-link Haar-W1 ceiling, u1(β) ≥0.0769939016), with
optimized orbit weights w = (1.377703, 1.190682, 0.781953, 0.649664) and certified resolvent
r = (1.483569, 1.566370, 1.213024, 1.378674), the 64 × 64 internal matrix and weighted
block-Glauber contraction factor satisfy
ρ(Cint) ≤ρCW ≤0.6778386324 < 1,
ΘB64 ≤0.9816243015 < 1,
λ∞
P ≥0.0086590654 > 0, (35)
with balanced orbit ratios (0.981625, 0.980944, 0.979498, 0.980458) and exact zero external
field Bext = (0.410056, 0.304720, 0, 0).
(c) Head-to-head B64 vs. B16 geometric crossover (Table 4). At β = 0.20, 0.225, 0.25, 0.275,
and 0.29, the 64-link hyper-block yields strictly tighter contraction than B16 (e.g. 0.230123
vs. 0.258348 at β = 0.20 and 0.427412 vs. 0.461091 at β = 0.25) because exact interior
shielding (Bext ≡0 on 32/64 links) reduces the average boundary field. Near β ≈0.293,
growth of the internal resolvent factor (1 −ρCW)−1 on B64 (ρCW ≈0.640 vs. αint ≈0.345
on B16) allows B16 to overtake B64 and reach β = 0.3147.
(Throughout, β = 0.29501
and β = 0.30983 are benchmark reference ceilings for exact 1-link Haar-W1 and 2-link
adversarial updates; note that our uniform Barta–SL single-link bound α1-link in Table 4
already exceeds 1 slightly below β = 0.29.)
Table 2. Certified B16 13-group cubic Bessel frontier on 4D D4 SU(2) Wilson (50-
digit outward-rounded arithmetic; upper bounds rounded up, lower bounds rounded
down). Rows T1-R1–T1-R7 have α1-link > 1; rows T1-R1–T1-R4 reach or strictly
exceed the 2-link adversarial ceiling β = 0.30983.
Row
β
β/βBE
u1(β) ≥
α1-link ≤
αint ≤
αB16 ≤
M1 ≤
miso ≥
λ∞
P ≥
T1-R1 3147/10000
3.7763 0.078352 1.181508 0.392719 0.999142 1.53790 0.000429 0.000761
T1-R2 313/1000
3.7559 0.077932 1.168604 0.388494 0.977446 1.52488 0.011406 0.020158
T1-R3 311/1000
3.7319 0.077438 1.153524 0.383556 0.952671 1.51005 0.024243 0.042665
T1-R4 30983/100000 3.7179 0.077149 1.144752 0.380683 0.938550 1.50161 0.031710 0.055670
T1-R5 30533/100000 3.6639 0.076037 1.111362 0.369742 0.886670 1.47059 0.060141 0.104606
T1-R6 3/10
3.5999 0.074720 1.072520 0.357005 0.829727 1.43682 0.093329 0.160560
T1-R7 29501/100000 3.5401 0.073486 1.036843 0.345298 0.780244 1.40781 0.124074 0.211252
T1-R8 1/4
3.0000 0.062337 0.744170 0.248904 0.461091 1.22633 0.387080 0.599842


12
LLUÍS ERIKSSON
Table 3. Certified B64 64-link 4-orbit hyper-block frontier on 4D D4 SU(2) Wilson.
Across all rows, interior Orbits 2, 3 satisfy Bext ≡0 identically; B(0,1)
ext
reports the
upper bounds on boundary Orbits 0 and 1, and ΘB64 is the maximum weighted orbit
ratio. Rows T2-R1–T2-R6 reach or break the exact 1-link Haar-W1 ceiling (β =
0.29501).
Row
β
β/βBE
u1(β) ≥
ρCW ≤
ΘB64 ≤
(B(0)
ext, B(1)
ext) ≤
(w0, w3)
λ∞
P ≥
T2-R1 773/2500
3.7103 0.076993 0.677839 0.981625 (0.4101, 0.3048) (1.378, 0.650) 0.008659
T2-R2 307/1000
3.6839 0.076450 0.671870 0.947077 (0.4048, 0.3008) (1.387, 0.643) 0.025415
T2-R3 61/200
3.6599 0.075956 0.666461 0.917183 (0.4000, 0.2972) (1.395, 0.638) 0.040448
T2-R4 151/500
3.6239 0.075214 0.658380 0.874836 (0.3929, 0.2919) (1.407, 0.629) 0.062661
T2-R5 3/10
3.5999 0.074720 0.653007 0.848116 (0.3881, 0.2883) (1.415, 0.624) 0.077273
T2-R6 29501/100000 3.5401 0.073486 0.639664 0.786319 (0.3764, 0.2796) (1.436, 0.610) 0.113035
T2-R7 7/25
3.3599 0.069772 0.600146 0.633487 (0.3419, 0.2538) (1.495, 0.571) 0.215894
T2-R8 1/4
3.0000 0.062337 0.521775 0.427412 (0.2770, 0.2054) (1.603, 0.502) 0.405757
Table 4. Head-to-head B16 vs. B64 comparison and certified S3 Bessel constant
anatomy (Ccov3, CDΦ, and fixed-point moments µ1, µ2). Notice the exact crossover
near β ≈0.293: B64 strictly beats B16 on T3-R1–T3-R5, while B16 overtakes B64
on T3-R6–T3-R8.
Row
β
u1(β) ≥
Ccov3 ≤
CDΦ ≤
µ1 ≤
µ2 ≤
α1-link ≤
αB16 ≤
ΘB64 ≤
T3-R1 1/5
0.049916 0.139923 0.126776 0.067060 0.253563 0.477579
0.258348
0.230123
T3-R2 9/40
0.056131 0.140869 0.127753 0.087641 0.255855 0.603384
0.346539
0.313697
T3-R3 1/4
0.062337 0.142120 0.129056 0.112270 0.259249 0.744170
0.461091
0.427412
T3-R4 11/40
0.068534 0.143716 0.130732 0.141709 0.264216 0.900357
0.614560
0.591460
T3-R5 29/100
0.072247 0.144854 0.131937 0.162087 0.268233 1.001688
0.734164
0.730402
T3-R6 29501/100000 0.073486 0.145266 0.132375 0.169404 0.269791 1.036843 0.780244
0.786319
T3-R7 3/10
0.074720 0.145692 0.132830 0.176965 0.271467 1.072520 0.829727
0.848116
T3-R8 309/1000
0.076944 0.146503 0.133697 0.191326 0.274832 1.138552 0.928689
0.978410
6. Infinite-Volume Gibbs Uniqueness, Langevin–Poincaré Gap, and OS Mass Gap
Theorem 6.1 (Infinite-volume Gibbs uniqueness, global Poincaré gap, and OS mass gap). Suppose
a coupling β > 0 satisfies either the certified B16 bound αblk := αB16 < 1 (with ρblk := αint < 1
and w ≡1) or the certified B64 bound αblk := ΘB64 < 1 (with ρblk := ρCW < 1 and positive orbit
weights wo > 0). Then on the infinite four-dimensional D4 lattice:
(a) Unique infinite-volume Gibbs state and exponential decay of correlations. There exists a
unique infinite-volume Color-0-decimated Gibbs measure µ∞on SU(2)E12(D4) (equivalently,
a unique infinite-volume SU(2) Wilson Gibbs state on SU(2)E(D4)). Moreover, for every
m < miso := 1
2 ln(α−1
blk) and any two local Lipschitz observables F, G with supports separated
by temporal distance ∆x4 ≥0,
Covµ∞(F, G)
 ≤C(F, G, m) e−m ∆x4.
(36)
(b) Uniform global Langevin–Poincaré spectral gap. For every periodic torus ΛL (L ∈8N) and
in the infinite-volume limit µ∞, every local smooth f : SU(2)E12(D4) →R satisfies
Varµ∞(f) ≤
1
λ∞
P
X
e∈E12(D4)
Eµ∞

∥∇ef∥2
,
λ∞
P := (1 −αblk)(1 −ρblk) λ1 > 0.
(37)
(c) Osterwalder–Schrader reflection positivity and transfer-matrix mass gap. The unique state
µ∞is reflection positive with respect to the D4-preserving site-hyperplane reflection Θ0 :


HYPER-BLOCK CONTRACTION AND S3 BESSEL BOUNDS ON 4D D4
13
β
Contraction
0.20
0.225
0.25
0.275
0.30
0.32
0.25
0.50
0.75
1.00
1.20
Threshold = 1
1-link (0.2950)
2-link (0.3098)
α1-link
αB16 (β ≤0.3147)
ΘB64 (β ≤0.3092)
(a) Contraction factors & ceilings
Orbit
Value at β = 0.3092
0.0
0.4
0.8
1.2
1.6
Θ < 1
O0
O1
0
O2
0
O3
B(o)
ext (= 0 on O2,3)
Orbit weight wo
Orbit ratio ≤0.9817
(b) B64 orbit profile (β = 0.3092)
Figure 1. Certified 4D D4 SU(2) Wilson contraction frontiers and B64 orbit
structure. (a) Comparison of α1-link, αB16, and ΘB64 against the 1-link Haar-W1
(β = 0.29501) and 2-link adversarial (β = 0.30983) ceilings, showing the geometric
crossover near β ≈0.293 where B64 dominates for β ≤0.29 and B16 pushes past
both ceilings to β = 0.3147. (b) Exact B64 four-orbit profile at β = 0.3092: de-
terministic external field B(o)
ext vanishes identically on the 32 interior links (O2, O3),
while non-uniform orbit weights wo equalize all four weighted outgoing ratios to
≈0.980 < 1.
x4 7→−x4 across Π0 = {x4 = 0}. On the resulting OS physical Hilbert space HOS, the
two-step temporal shift T2 : x 7→x + (0, 0, 0, 2) induces a positive self-adjoint contraction
whose restriction to the vacuum orthogonal complement H⊥
0 satisfies spec(T2|H⊥
0 ) ⊂[0, αblk],
yielding the strictly positive OS mass gap (per unit lattice spacing)
mOS := inf spec
 HOS|H⊥
0

≥miso = 1
2 ln
 α−1
blk

> 0,
HOS := −1
2 ln T2.
(38)
Proof. (a) Let B denote the infinite-volume partition (B16 or B64). By Kantorovich–Rubinstein du-
ality applied to the weighted covariance bound of Theorem 3.1(c)–(d) and the star-by-star outgoing
sensitivity sum certified in certify_ym181.py, for any two configurations η, η′ differing at a single
external link y ∈By (at intra-block orbit o = orb(y)), the optimal W1,dw-couplings of the block
conditionals µB(· | η) and µB(· | η′) satisfy
X
B∈B\{By}
W1,dw
 µB(· | η), µB(· | η′)

≤αblk worb(y) dHS(ηy, η′
y).
(39)
Let µ1, µ2 be any two infinite-volume Gibbs measures, and let π be a stationary joint coupling
of (µ1, µ2) invariant under coupled block-Glauber updates (obtained as a weak limit point of
Cesàro averages of the coupled block-Glauber chain on compact SU(2)E12(D4)).
Define δy :=
Eπ[dHS(Xy, Yy)] ≤diamHS(SU(2)) =
√
2π.
By stationarity of π under updating each block B
via the optimal W1,dw coupling, and using (39) with a spatial decay weight e−εdB(B,B0) (ε > 0
small), summing worb(x)δxe−εdB(Bx,B0) over all x ∈E12(D4) gives
X
x
worb(x)δxe−εdB(Bx,B0) ≤αblkeεRmax X
y
worb(y)δye−εdB(By,B0).
Choosing ε > 0 so small that αblkeεRmax < 1 forces δx = 0 for all x, hence µ1 = µ2. For exponential
decay of correlations (36), fix any periodic torus ΛL and local dw-Lipschitz observables F, G whose
supports lie in disjoint block unions SF , SG separated by temporal distance ∆x4 ≥0. Let D be
the finite-torus block-link Dobrushin matrix weighted by worb (P
x Dxy ≤αblk) and set (Dm)xy :=


14
LLUÍS ERIKSSON
em(|x4−y4|)Dxy. Because every pair of star-coupled blocks satisfies |∆x4| ≤2 (Theorem 2.1(d)),
∥Dm∥1 ≤αblke2m < 1 for every m < miso = 1
2 ln(α−1
blk), so the Neumann series (I −Dm)−1 =
P∞
k=0 Dk
m converges uniformly in L with ∥(I −Dm)−1∥1 ≤(1 −αblke2m)−1. Conditioning on the
links in SG and coupling µΛL(· | USG) vs. µΛL(· | U ′
SG) via (39) therefore gives | CovµΛL(F, G)| ≤
C(F, G) (1 −αblke2m)−1e−m∆x4 uniformly in L; taking L →∞yields (36).
(b) Fix a finite periodic torus ΛL (L ∈8N) partitioned into M = |BL| disjoint blocks, and consider
the discrete-time random-block Glauber operator PBG :=
1
M
P
B∈BL PB on L2(µΛL), where PBf :=
EµB[f]. Since each PB is an orthogonal projection, PBG is self-adjoint with spec(PBG) ⊂[0, 1].
By (39) and Bubley–Dyer path coupling [4], for any two configurations η, η′ on ΛL differing at one
link y, one coupled step (X′, Y ′) of PBG satisfies
E

dw(X′, Y ′)

≤dw(η, η′) −1
M wydHS(ηy, η′
y) + 1
M αblkwydHS(ηy, η′
y) =

1 −1 −αblk
M

dw(η, η′).
By the triangle inequality along link-by-link geodesics, this contraction extends to all pairs (η, η′).
Hence for every dw-Lipschitz function f on SU(2)E12(ΛL) with EµΛL[f] = 0 and every k ≥1,
∥P k
BGf∥L2(µΛL) ≤∥P k
BGf∥∞≤diamdw(ΩΛL)

1 −1 −αblk
M
k
∥f∥Lip(dw).
Let νf be the spectral measure of PBG at f. Since
R 1
0 θ2k dνf(θ) = ∥P k
BGf∥2
2, taking 2k-th roots as
k →∞forces supp(νf) ⊂

0, 1 −1−αblk
M

. Because dw-Lipschitz functions are dense in L2
0(µΛL) =
{f ∈L2(µΛL) : E[f] = 0}, the entire spectrum of PBG|L2
0 lies in

0, 1 −1−αblk
M

, which yields the
exact block-Glauber variance tensorization inequality (with zero weight-ratio loss):
1 −αblk
M
VarµΛL(f) ≤⟨f, (I −PBG)f⟩= 1
M
X
B∈BL
EµΛL

VarµB(f)

,
VarµΛL(f) ≤
1
1 −αblk
X
B∈BL
EµΛL

VarµB(f)

.
Substituting the uniform single-block Poincaré inequality VarµB(f) ≤
1
(1−ρblk)λ1
P
e∈B EµB[∥∇ef∥2]
from Theorem 3.1(b) into every block B ∈BL yields (37) uniformly in L, and weak convergence
µΛL ⇒µ∞(guaranteed by uniqueness in part (a)) passes (37) directly to µ∞for every local smooth
f.
(c) The un-decimated SU(2) Wilson measure (1) on ΛL is reflection positive across the site
hyperplane Π0 = {x4 = 0} under Θ0(x1, x2, x3, x4) = (x1, x2, x3, −x4) because every triangular
plaquette △either lies completely in {x4 ≥0}, lies completely in {x4 ≤0}, or is mapped onto
itself by Θ0 (no plaquette crosses Π0 strictly since every D4 root has |∆x4| ≤1, so every edge
has endpoints on the same side of Π0 or touching Π0, matching [12, 13]).
Integrating out the
independent Color-0 links commutes with Θ0, and weak convergence µΛL ⇒µ∞preserves reflection
positivity. Because T2 : x 7→x + (0, 0, 0, 2) preserves D4, maps {x4 ≥0} into itself, and satisfies
Θ0T2 = T −1
2 Θ0, T2 induces a self-adjoint contraction on HOS [13]. Moreover, although (0, 0, 0, 1) /∈
D4, the lattice translation Tb3 : x 7→x+(0, 0, 1, 1) lies in D4, so the shifted site-hyperplane reflection
Θ1 := Tb3Θ0T −1
b3
across {x4 = 1} preserves D4, preserves µ∞, satisfies reflection positivity on
{x4 ≥1}, and obeys Θ1T2 = Θ0. Hence for every local observable F supported in {x4 ≥0} (so
T2F is supported in {x4 ≥2} ⊂{x4 ≥1}),
⟨F, T2F⟩OS = Eµ∞

Θ0F (T2F)

= Eµ∞

Θ1(T2F) (T2F)

≥0,
establishing positivity T2 ≥0 on HOS. For any local smooth observable F supported in {x4 ≥0}
with Eµ∞[F] = 0, the OS inner product ⟨F, T k
2 F⟩OS = Covµ∞(Θ0F, T k
2 F) has temporal separation


HYPER-BLOCK CONTRACTION AND S3 BESSEL BOUNDS ON 4D D4
15
≥2k, so (36) gives lim supk→∞⟨F, T k
2 F⟩1/k
OS ≤e−2m for every m < miso. By the spectral theorem
on H⊥
0 , spec(T2|H⊥
0 ) ⊂[0, e−2miso] = [0, αblk], proving (38).
□
7. Zero-Float Interval Certification, Independent Tests, and Zero-Axiom Lean 4
Core
All quantitative results in Tables 2–4 are backed by three independent verification artifacts
packaged with this record:
(1) Standalone zero-float 50-digit outward-rounded certifier (code/certify_ym181.py):
passes an automated AST audit confirming zero float literals and zero float() calls, using
exact fractions.Fraction inputs and 50-digit mpmath.iv outward-rounded arithmetic at
mp.dps=60 (zero numpy, zero external seeds). It builds the exact L = 4 (B16) and L = 8
(B64) D4 graphs from scratch and certifies all 24/24 rows into code/certified_ym181.json
(SHA-256 prefix c93f029a8b0ddad3).
(2) Four independent pytest suites (code/test_ym181.py, 4/4 passing in 6.32 s): (i) zero-
float AST audit and full 24-row schema, positivity, and ceiling-breaking assertions; (ii) in-
dependent L = 8 B64 tiling, zero-mixed-star, 4-orbit, Bext ≡0 on O2,3, and Θ0 invariance
checks; (iii) high-precision checks of ˜I′
m =
1
4(m+1) ˜Im+1, Ccov3(0) = 1/8 enclosure, and 2D
quadrature on S3 confirming | Covνb(2u · e, (u · m)2)| ≤Ccov3(b) b at b = 0.05, 0.5, 1.5 and
five angles ∠(m, e) ∈[0, π/2]; and (iv) 20,000-sample deterministic S3 vMF Monte Carlo
checks of the linear, quadratic, and odd-quadratic covariance bounds.
(3) Zero-axiom Lean 4.36.0 core (lean/Core.lean, compiled with -DwarningAsError=true,
exit code 0): proves five standalone zero-import theorems with literally zero axioms (#print
axioms confirms does not depend on any axioms for all five):
• b64_lattice_tiling_laws (B64 combinatorics, 256 × 64 = 16,384, 113 stars);
• bessel_weak_field_odd_quad_bound (exact rational algebra for Ccov3(0) = 1/8);
• m_matrix_resolvent_positivity (strict contraction from entrywise M-matrix certifica-
tion);
• weighted_orbit_contraction_margin (positive spectral-gap margin);
• frontier_ceiling_breaking_arithmetic (exact integer ceiling-breaking and Bakry–Émery
inequalities).
Scope and limitations. All theorems in this paper hold at fixed unit lattice spacing a = 1
in the strong-coupling regime β ≤0.3147 for SU(2) on four-dimensional D4. Establishing uniform
weak-coupling continuum scaling (β →∞, a →0) and solving the Millennium Yang–Mills existence
and mass gap problem in the continuum limit remain open.
Appendix A. Certified Intermediate Constants and Star-Sweep Formulas
We record the explicit analytical formulas for the intermediate constants, monotone bootstrap
maps, and star-sweep bounds evaluated in code/certify_ym181.py (the bundled 50-digit zero-float
certifier producing Tables 2–4).
A.1. Single-link remainder oscillation, Barta–SL gap, and cross-Hessians. For any Color-
0 star St(e0) incident to link i with partner link p, let M ∈R4 be the sum of the 7 other staples in
St(e0) (m = |M| ∈[0, 7]), so
w = |uiUp + M|2 = 1 + m2 + 2ui · (MU †
p).
Expanding ϕβ(w) around w0 = 1 + m2 via Taylor’s theorem with exact convexity ϕ′′
β > 0 yields the
linear field Bstar = 2(−ϕ′
β(w0))MU †
p and non-linear remainder Hrem,star(ui) = ϕβ(w) −ϕβ(w0) −
ϕ′
β(w0)(w−w0) ≥0. Partitioning m ∈[0, 7] into Mboxes (32 for B16, 24 for B64) subintervals [ml, mh]


16
LLUÍS ERIKSSON
with wmin = max(0, (ml−1)2) for ml ≥1 (0 otherwise), each star’s remainder oscillation is bounded
by the minimum of the quadratic Taylor bound 2m2ϕ′′
β(wmin) and the 2-subinterval integral bound
R 2m
0
(2m −t)ϕ′′
β(1 + m2 −t) dt. Multiplying the worst-case box oscillation by 8 stars gives Hosc
rem,
THS := exp(Hosc
rem/2), and λ1 := 3
2 exp(−Hosc
rem). With Bmax,1 := 16 maxm(m(−ϕ′
β(1 + m2))), the
single-link conditional variance bounds σquad and rms⊥on νB follow from (32) via
E0 = 1 −s2,
E1 = 1
3s2,
C4 = 1 −2s2 + s4,
C22 = 1
3(s2 −s4),
D22 = 1
15s4,
Vgen(b) = max

C4 −E2
0, C22 + 2|E0E1 −C22|, D22 + max(0, 2D22 −E2
1)
	
,
M2,⊥(b) = max

C4 −4C22 + 2D22, C22, D22
	
,
and σ2
SO(3)(b) = 4 max
 4
3C′
22 +
4
15s4, C4 −2
3C′
22 +
7
15s4 −( 4E0−1
3
)2	
where C′
22 := s2 −s4 (with
the prefactor 4 matching the 2u SU(2) adjoint convention). Holley–Stroock tilting by THS gives
σquad = min( 1
2, THS
p
Vgen), rms⊥= min( 1
2, THS
pM2,⊥), and uniform second moment µ2,h :=
min
 1, T 2
HS(1 −3
4r21(B2
max,1))

. On each m-box, letting clead := min
 1, THS
q
1 −1
4r21(B2
max,1)

(which bounds
p
Eµi[1 −(ui · ˆv)2] uniformly for all |Bi| ≤Bmax,1 since r21 is strictly decreasing
and 1 −(ui · ˆv)2 ≤1 pointwise), the directional single-link cross-sensitivities and raw L2(µS) cross-
Hessian bounds are
sdsame ≤THS
(−ϕ′
β(w0))m
√
2
+ 2
√
2 m2ϕ′′
β(wmin) rms⊥,
sddiﬀ≤THS
vlin
√
2 + 2
√
2 m ϕ′′
β(w0) σquad + 2
√
2 m2(min(m, 6) + 1)|ϕ′′′
β (wmin)|,
Hraw
same ≤clead m(−ϕ′
β(w0)) + 4m2ϕ′′
β(wmin)√µ2,h,
Hraw
diﬀ≤clead vlin + 2m
 ϕ′′
β(wmin) + ϕ′′
β(w0)
√µ2,h + 4m2(min(m, 6) + 1)|ϕ′′′
β (wmin)|√µ2,h,
where vlin = −ϕ′
β(w0) whenever −ϕ′
β(w0) ≥ϕ′′
β(w0)m2 (exact cancellation of Theorem 4.1(e)) and
vlin = −ϕ′
β(w0) + 2ϕ′′
β(w0)m min(m, 6) otherwise. These yield Hij = (nsameHraw
same + ndiﬀHraw
diﬀ)/λ1
in (18).
A.2. Moment bootstrap and Stein fixed points on B16 and B64. Define mp1(mmax, s) :=
maxm∈[0,mmax] m(−ϕ′
β(s + m2)) (evaluated on 32 interval bins) and p1(k) := −ϕ′
β(k). On B16, the
8 incident stars give Bmax := 16 mp1(7, 1) and Bext,max := 2(mp1(7, 1) + 3 mp1(4, 4)), while the
internal staple contributions partition into 13 disjoint link-set groups (3 of strength A1, 3 of A2, 3
of A3, 4 of A4):
a42p = 2 mp1(6, 2),
a42i = 2p1(2),
a40i = 2p1(1),
a16 = 2p1(8),
A1 = a42p + 2a40i,
A2 = a40i,
A3 = a42i + a16,
A4 = a16,
with power sums Sq := 3Aq
1 + 3Aq
2 + 3Aq
3 + 4Aq
4 (q ∈{1, 2, 4}) and Amax = A1. On B64, each
orbit o ∈{0, 1, 2, 3} aggregates its incident stars (Table 1) analogously into B(o)
ext (identically 0
on O2, O3), S(o)
1 , S(o)
2 , S(o)
4 , and A(o)
max. With B(o)
int,L2 :=
q
S(o)
2
+ µ11((S(o)
1 )2 −S(o)
2 ) + ∆B(o)
tot and
B(o)2
0,L2 := (B(o)
ext)2+2B(o)
ext(S(o)
1 µ1+∆B(o)
tot)+(B(o)
int,L2)2 (where ∆B(o)
tot sums the L2 nonlinear field-shift
bounds over the incident stars), the monotone moment-bootstrap map (µ1, µ11, µ2) 7→(µ′
1, µ′
11, µ′
2)


HYPER-BLOCK CONTRACTION AND S3 BESSEL BOUNDS ON 4D D4
17
takes the maximum over orbits of
µ′(o)
1
= min
 µ1, 1
4B(o)
rms + 1
2
√µ2,unif Hosc
rem

,
µ′(o)
2
= min
 µ2, eHosc
rem( 1
4 + 3
2g′
maxB(o)2
0,L2)

,
µ′(o)
11 = min

µ′(o)
1
, 1
4B(o)
extµ′(o)
1
+ 1
4A(o)
max + 1
4(S(o)
1
−A(o)
max)µ11
+ 1
4∆B(o)
tot + 1
2gmaxB(o)
rms + 1
2
√µ2,unif Hosc
rem

.
After 15 iterations, inflating by 1 + 10−10 and certifying strict self-mapping in 50-digit interval
arithmetic yields rigorous uniform moment bounds (µ1, µ11, µ2) on µB.
The Stein covariance constants (M1, M2, M42, M3, M4) (bounding | CovµB(f, k-link observable)|
for 1-Lipschitz f in dw, indexed by orbit pairs on B64) satisfy a closed monotone system derived
from the exact vMF identity for Ψ(B) = g(|B|2)B:
Eµi[2ui] = 1
2Bi −Ψ(Bi) + ∆Hrem,i,
∥∆Hrem,i∥L2(µB) ≤min
n
THS∥Hrem∥L2, 1
2THSHosc
rem,
16m2ϕ′′
βCcov3Brms + 32
3 m3|ϕ′′′
β |√µ4 + 1
4(1 + µ1,unif)(Hosc
rem)2o
,
where ∆Hrem,i := Eµi[2ui] −EνBi[2ui] satisfies the first two bounds via sdνBi(2ui · v) ≤1 and
sd(Hrem) ≤min(∥Hrem∥L2, 1
2Hosc
rem), while the third bound follows from the exact second-order in-
terpolation f(1) −f(0) = f′(0) +
R 1
0 (1 −t)f′′(t) dt along dµ(t) ∝e−tHremdνBi using Theorem 4.1(c)
(Ccov3) and Popoviciu’s bound 1
2 · 2(1 + µ1,unif) · 1
4(Hosc
rem)2 =
1
4(1 + µ1,unif)(Hosc
rem)2.
The cubic
defect CovµB(f, Ψ(Bi)) is bounded by the minimum of its L2 norm, gradient bound (27), and
subtracted-external-field second-derivative bound (28) (with CDΦ).
Linearizing the Bint contri-
bution produces the nonnegative orbit-coupling matrix A(o,o′)
1
and triple coeﬀicient c(o)
3
mapping
(M1, M2, M42, M3, M4) to itself; after 25 iterations, inflating by 1 + 10−9 and certifying strict self-
mapping in 50-digit interval arithmetic yields verified upper bounds on all five constants.
A.3. Outgoing star-by-star sweeps. For each star type intersecting B16 ((1, 0), (4, 2), (4, 0)) or
B64 (all 8 star types in (9), grouped by (mext, is_full, orbit tuple)), partitioning the external staple
norm m = |Mext| ∈[0, mext] into nsw (32 for B16, 24 for B64) subintervals [ml, mh] bounds each
external link’s sensitivity as
sensstar(y) ≤
max
1≤j≤nsw

leadstar(j) + min
 δgres(j), δgsplit(j)

,
where leadstar pairs vlin (or −ϕ′
β) with the certified Stein constants (M1, M2, M42) (and heat-bath
T1 refinement on single-link partner stars), while δgres and δgsplit bound the second-order divided-
difference remainder via the resolvent vector r and the weighted subset-conditioning constants
MS(w, r) of Theorem 3.1(d). Summing over all incident stars gives αB16 = star10 + star42 + star40
(Table 2) and ΘB64 = maxj∈B64 outw[j]/wj (Table 3).
References
1. Dominique Bakry and Michel Émery, Diffusions hypercontractives, Séminaire de Probabilités XIX 1123 (1985),
177–206.
2. József Barta, Sur la vibration fondamentale d’une membrane, Comptes Rendus de l’Académie des Sciences 204
(1937), 472–474.
3. Abraham Berman and Robert J. Plemmons, Nonnegative matrices in the mathematical sciences, SIAM, Philadel-
phia, 1994.
4. Russ Bubley and Martin Dyer, Path coupling: a technique for proving rapid mixing in Markov chains, Proceedings
of the 38th Annual Symposium on Foundations of Computer Science (FOCS) (1997), 223–231.


18
LLUÍS ERIKSSON
5. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2958.
6. John H. Conway and Neil J. A. Sloane, Sphere packings, lattices and groups, 3rd ed., Springer-Verlag, New York,
1999.
7. Roland L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of
its regularity, Theory of Probability and Its Applications 13 (1968), no. 2, 197–224.
8. Roland L. Dobrushin and Senya B. Shlosman, Constructive criterion for the uniqueness of Gibbs field, Statistical
Physics and Dynamical Systems (1985), 347–370.
9. Lluís Eriksson, Disjoint 16-link star-block (b16) heat-bath Stein contraction, exact low-rank Witten–Laplacian
gaps, and anisotropic infinite-volume mass gap beyond the single-link ceiling on four-dimensional d4, AI Research
Repository (AIRR), ARR-2026-4W6R86Q70Y8NZT8C, 2026.
10. Richard Holley and Daniel W. Stroock, Logarithmic Sobolev inequalities and stochastic Ising models, Journal of
Statistical Physics 46 (1987), no. 5–6, 1159–1194.
11. Yann Ollivier, Ricci curvature of Markov chains on metric spaces, Journal of Functional Analysis 256 (2009),
no. 3, 810–864.
12. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
13. Erhard Seiler, Gauge theories as a problem of constructive quantum field theory and statistical mechanics, Lecture
Notes in Physics, vol. 159, Springer-Verlag, Berlin, 1982.
14. George N. Watson, A treatise on the theory of bessel functions, 2nd ed., Cambridge University Press, 1944.
15. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

