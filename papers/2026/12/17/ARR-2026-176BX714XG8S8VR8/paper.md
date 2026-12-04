# Zero-Seed Infinite-Volume Gibbs Uniqueness and Exponential Decay for Four-Dimensional D_4 O(a^4) Planar-Hexagon Symanzik Actions and Complete Seven-Action V_24 Ranking

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-176BX714XG8S8VR8 v1  
**Date:** 2026-12-04

## Abstract

We establish the first zero-seed, outward-rounded computer-assisted proofs of infinite-volume Gibbs uniqueness and exponential decay of correlations for the four-dimensional D_4 tree-level O(a^4) planar-hexagon Symanzik gauge actions D4_Sym_Oa4_Z2L and D4_Sym_Oa4_LowLam across both SU(2) and SU(3), together with a complete seven-action D_4 Symanzik V_24 vertex-star ranking. Using exact periodic D_4 torus audits (L=4 and L=8) of the 6-link planar-hexagon orbit, exact rational weight conservation, Barta-Darboux / 3-block Casimir Schur spectral gaps, and 24-link vertex-star V_24 Dobrushin-Shlosman block contraction, we certify beta_V24 = 0.05624 (SU(2), 2.990x BE) and 0.08401 (SU(3), 1.985x BE) on D4_Sym_Oa4_Z2L, and beta_V24 = 0.04204 (SU(2), 2.979x BE) and 0.06484 (SU(3), 2.042x BE) on D4_Sym_Oa4_LowLam. We state explicitly that negative higher-loop weights preclude lattice Osterwalder-Schrader reflection positivity, so our theorems prove Gibbs uniqueness and Dobrushin-Shlosman exponential decay rather than an OS Hilbert-space mass gap. All 24 rows are certified in standalone zero-float Fraction/mpmath.iv arithmetic (4/4 pytest) and verified by five zero-axiom Lean 4.36.0 theorems.

---

ZERO-SEED INFINITE-VOLUME GIBBS UNIQUENESS AND EXPONENTIAL
DECAY FOR FOUR-DIMENSIONAL D4 O(a4) PLANAR-HEXAGON
SYMANZIK GAUGE ACTIONS AND COMPLETE SEVEN-ACTION V24
RANKING
LLUÍS ERIKSSON
Abstract. We establish the first zero-seed, outward-rounded infinite-volume Gibbs uniqueness and
exponential correlation-decay theorems for the four-orbit O(a4)-improved planar-hexagon gauge
actions D4_Sym_Oa4_Z2L (λ∗=
703109
1000000) and D4_Sym_Oa4_LowLam (λ = 4) on the four-
dimensional D4 root lattice, and assemble a complete, independently re-certified seven-action D4
Symanzik V24 vertex-star Dobrushin–Shlosman ranking alongside the unimproved D4 Wilson base-
line. First, programmatic geometric audits on both L = 4 and L = 8 D4 tori prove that every
one of the 96 Planar_Hexagon_6 loops (16/site, 8/link) intersecting a 24-link vertex star V24 splits
exclusively as (2, 4) with its two internal links strictly adjacent at interior angle 120◦(r1 ·r2 = −1),
yielding uniform per-link incidence (nin, nout) = (8, 32) across all 24 links. Second, exact ratio-
nal symbolic Taylor expansion in fractions.Fraction proves identically (0/1 error) that c0 = 1,
c2 = 0, and c4 = 0 along axis, 2-diagonal, and 3-diagonal directions across the entire 1-parameter
planar 60◦family S(λ) (including exact weight wTri(4) = 211
60 for D4_Sym_Oa4_LowLam). Third,
combining the exact SU(2) Barta spectral gap λ1 ≥3
2 and normalized Bessel magnetization m1(r)
with the SU(3) 3-block {L = 1, L = 2, L ≥3} Schur-complement spectral gap inside a self-
contained V24 Dobrushin–Shlosman contraction proof certifies βcert = 0.05624 (2.9904× Bakry–
Émery, αV24 ≤0.999682 < 1) for SU(2) and βcert = 0.08401 (1.9853× BE, αV24 ≤0.999599 < 1)
for SU(3) on D4_Sym_Oa4_Z2L, and βcert = 0.04204 (2.9792× BE) / 0.06484 (2.0422× BE)
on D4_Sym_Oa4_LowLam.
Because negative higher-loop weights violate lattice Osterwalder–
Schrader reflection positivity, all theorems establish infinite-volume Gibbs uniqueness and expo-
nential decay of correlations (ξ < ∞) rather than lattice OS reflection positivity. All 24 rows across
Tables 1–3 are certified by a standalone zero-float Fraction/mpmath.iv script (4/4 pytest), while
five zero-axiom Lean 4.36.0 theorems formally verify the exact rational weights, finite L = 4, 8
combinatorics, and rational ranking inequalities.
1. Introduction, Action Family, and Epistemic Scope
On the four-dimensional D4 root lattice ΛL = {x ∈(Z/LZ)4 : P3
µ=0 xµ ≡0 (mod 2)} (with
nV = L4/2 vertices, nE = 12nV links along the 12 positive roots of D4, and coordination number
24) [2], O(a2) and O(a4) Symanzik improvement [6, 5] can be realized within four planar 60◦-
plane W(F4) loop orbits: elementary triangles Tri (32/site, 8/link), 60◦/120◦planar rhombuses
Rh (48/site, 16/link), 2 × 2 scaled planar triangles 2×2-Tri (32/site, 16/link), and planar regular
hexagons Hex (16/site, 8/link). Parameterizing the 1-parameter tree-level O(a4)-improved planar-
hexagon family by λ ≥0, the gauge action is
S(λ; U) := β
h44
15 + 7λ
48
 X
ℓ∈Tri
(1 −Pℓ) −
2
5 + 7λ
120
 X
ℓ∈Rh
(1 −Pℓ)
+ 7(1 + λ)
240
X
ℓ∈2×2-Tri
(1 −Pℓ) −7λ
480
X
ℓ∈Hex
(1 −Pℓ)
i
,
(1)
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-176BX714XG8S8VR8 v1  [Mathematical Physics]  4 Dec 2026


2
LLUÍS ERIKSSON
where Pℓ:=
1
N Re Tr(Uℓ) and bare coupling g2
0 = N/β. The endpoint λ = 0 recovers the min-
imal three-orbit O(a4) action D4_Sym_Oa4 [4]. Turning on λ > 0 introduces the fourth orbit
Planar_Hexagon_6 (128 loops/site total), producing two distinguished members:
• D4_Sym_Oa4_Z2L at λ∗= 703109
1000000, chosen to cancel the two-loop one-plaquette curvature
coeﬀicient along the 1-parameter O(a4) manifold S(λ) (Appendix A);
• D4_Sym_Oa4_LowLam at λ = 4, a low-Λ-ratio benchmark with exact rational weights
wTri = 44
15 + 7 · 4
48 = 211
60 ,
wRh = −19
30,
w2×2 = 7
48,
wHex = −7
120.
All five additional comparison actions ranked in Table 3 are defined explicitly in Appendix A.
Remark 1.1 (Explicit Epistemic Caveat: OS-RP Obstruction and Fixed-Spacing Scope). Every
member of (1) (as well as all four O(a2) Symanzik actions in Table 3) carries strictly negative
higher-loop weights (wRh < 0, and wHex < 0 for λ > 0). By the standard lattice Osterwalder–
Schrader reflection-positivity (OS-RP) obstruction for Symanzik actions with negative loop weights,
these actions do not satisfy lattice OS reflection positivity. Consequently, every theorem proved in
this paper rigorously establishes infinite-volume Gibbs uniqueness and exponential decay of truncated
correlations (finite correlation length ξ < ∞in the Dobrushin / Dobrushin–Shlosman sense [3]) at
fixed unit lattice spacing a = 1 in the strong-coupling regime, without claiming lattice OS reflection
positivity, a continuum limit (a →0), or any claim on the Clay Millennium Yang–Mills Problem.
2. Planar-Hexagon V24 Geometry, Exact Rational O(a4) Dispersion, and V24
Contraction
2.1. Planar-Hexagon V24 Incidence and Exact Rational Symbolic Dispersion. Let V24 :=
{e ∈E(ΛL) : 0 ∈e} denote the 24-link vertex star around the origin (2-covering of E(ΛL)). Every
simple closed loop ℓpassing through the origin enters via one link of V24 and exits via a second link
of V24; the key geometric requirement for the V24 Dobrushin–Shlosman block is that every loop in
each active orbit intersecting V24 splits strictly as (2, mO −2) with its two internal links strictly
adjacent along the loop (no re-entry into V24).
Theorem 2.1 (V24 (2, mO −2)-Split Geometry and Exact Rational O(a4) Cancellation). On the
4D D4 lattice ΛL (L ∈{4, 8} and infinite volume):
(1) (Exact V24 incidence across all four 60◦-plane orbits.)
Every Planar_Hexagon_6 loop
(16/site, 8/link) has ordered steps (r1, r2, r3, −r1, −r2, −r3) with r1 ·r2 = 1 and r3 = r2 −r1.
Exactly 96 hexagons intersect V24, and every intersecting hexagon splits strictly as (2, 4) (2
links inside V24, 4 external links outside V24, zero (3, 3) or (4, 2) splits), with its two V24
links strictly adjacent along the 6-cycle at interior angle 120◦(v1 · v2 = −1 for all 96/96
hexagons). Every link e ∈V24 sees (nin, nout) = (8, 32) hexagon partner slots (384 external
boundary slots total, collapsing to 288 distinct external links on Λ4 due to wrap-around
collisions and separating into all 384 distinct links on Λ8; Table 1, Rows 1–2). Likewise,
the three companion orbits Tri, Rh, and 2×2-Tri each visit 0 at most once and therefore
split strictly as (2, 1), (2, 2), and (2, 4) across V24 with two adjacent internal links.
(2) (Exact rational symbolic O(a4) dispersion cancellation.) Fix an integer momentum direc-
tion d ∈{(1, 0, 0, 0), (1, 0, 1, 0), (1, 0, 1, 1)} with d2 := ∥d∥2 ∈{1, 2, 3} and a unit transverse
polarization ϵpol ⊥d, and define rj,pol := ϵpol · rj.
Expanding the Abelian plane-wave
flux amplitude Aℓ(t) = P
j rj,pol sinc( t(d·rj)
2
)eit(d·(pj+rj/2)) = P8
m=0 αm,ℓtm + O(t9) in ex-
act fractions.Fraction arithmetic yields the normalized per-orbit dispersion expansion
RO(td) :=
1
4mO
P
ℓ∈O0 |Aℓ(t)|2/(d2t2) = c0 + c2(d2t2) + c4(d2t2)2 + c6(d2t2)3 + O(t8) (equiv-
alently
1
12mO summed over an orthonormal triad of transverse polarizations ϵpol ⊥d, nor-
malized so c0(Tri) = 1) of Table 1, Rows 3–6. For every λ ∈Q, the 4-orbit action S(λ)


ZERO-SEED V24 GIBBS UNIQUENESS FOR 4D D4 O(a4) PLANAR-HEXAGON ACTIONS
3
satisfies
c0
 S(λ)

= 1,
c2
 S(λ)

= 0,
c4
 S(λ)

= 0
(2)
identically across all three directions (Table 1, Rows 7–8).
Proof. (1) A regular hexagon in a 60◦root plane starting at 0 with ordered steps (r1, r2, r2 −
r1, −r1, −r2, r1 −r2) (r1 · r2 = 1, ∥r1∥2 = ∥r2∥2 = 2) visits the six distinct vertices x0 = 0, x1 = r1,
x2 = r1 + r2, x3 = 2r2, x4 = 2r2 −r1, and x5 = r2 −r1, whose squared Euclidean norms from 0
in R4 are 0, 2, 6, 8, 6, 2. Because each root r1, r2 is a permutation of (±1, ±1, 0, 0) with r1 · r2 = 1,
after W(F4) symmetry we may take r1 = (1, 1, 0, 0) and r2 = (1, 0, 1, 0), giving x2 = (2, 1, 1, 0),
x3 = (2, 0, 2, 0), and x4 = (1, −1, 2, 0). Modulo 4 on Λ4, none of x2, x3, x4 vanishes or lies in ±Φ+
(since each has at least one coordinate ≡2 (mod 4), whereas 0 has all coordinates 0 and every root
has coordinates in {0, ±1}), so no intermediate vertex wraps onto 0 even on Λ4; however, antipodal
external edges at distance 2 can coincide modulo 4, accounting for ‘1lk=36/40‘ and ‘ext=288/384‘
at L = 4 versus ‘40/40‘ and ‘384/384‘ at L = 8. Thus on Λ4, Λ8, and Z4 ∩D4, any hexagon visiting
0 intersects V24 in exactly the two adjacent links x1 = r1 and x5 = r2 −r1 with x1 ·x5 = 1−2 = −1
(120◦). Since 16 · 6 = 96 translates pass through 0, each of the 24 links in V24 sees 96 · 2/24 = 8
hexagons, i.e. (nin, nout) = (8, 32). For the three companion orbits anchored at 0: Tri has vertices
(0, r1, r2) (squared norms 0, 2, 2, split (2, 1)); Rh has vertices (0, r1, r1 + r2, r2) (squared norms
0, 2, 6, 2, split (2, 2)); and 2×2-Tri has corner-anchored vertices (0, r1, 2r1, r1 + r2, 2r2, r2) (squared
norms 0, 2, 8, 6, 8, 2) and edge-midpoint-anchored vertices (0, r1, r2, 2r2 −r1, r2 −r1, −r1) (squared
norms 0, 2, 2, 6, 2, 2, still visiting 0 only once via the two adjacent collinear links r1 and −r1, split
(2, 4)), all with two adjacent internal links in V24 and no wrap-around to 0 on Λ4 or Λ8.
(2) For each step rj starting at integer position pj, setting aj := d · pj ∈Z, bj := d · (pj + rj) ∈Z,
the elementary identity
sinc
t(bj −aj)
2

eit(aj+bj)/2 = eitbj −eitaj
it(bj −aj) =
∞
X
m=0
imtm
(m + 1)!
bm+1
j
−am+1
j
bj −aj
(with limit P∞
m=0
imtm
m! am
j when bj = aj) expresses every Taylor coeﬀicient of Aℓ(t) and |Aℓ(t)|2 as
an exact rational number. Summing over all loops touching 0 with weight
1
4mO for a single unit
transverse polarization (equivalently
1
12mO summed over three orthonormal transverse polarizations,
so c0(Tri) = 1) yields Table 1, Rows 3–6:
(c0, c2, c4,ax, c4,dg2)Tri =
 1, −1
18,
1
720,
1
576

,
(· · · )Rh =
 6, −2
3, 13
360, 13
288

,
(· · · )2×2-Tri =
 16, −32
9 , 16
45, 4
9

,
(· · · )Hex =
 18, −5, 209
360, 209
288

,
with c4,dg3 = c4,ax identically. Both the λ = 0 base vector ( 44
15, −2
5,
7
240, 0) (giving (1, 0, 0, 0)) and the
λ-slope vector
7
480(10, −4, 2, −1) (giving (0, 0, 0, 0)) check out identically in Fraction, proving (2)
for every λ ∈Q.
□
2.2. Worst-Case Dobrushin Weights, SU(2)/SU(3) Single-Link Gaps, and Self-Contained
V24 Contraction. Equip su(N) with the bi-invariant Hilbert–Schmidt inner product ⟨X, Y ⟩:=
Tr(X†Y ) (giving Ricci curvature RicSU(N) = N
2 , Casimir Laplacian first eigenvalue 3
2 on SU(2),
and Peter–Weyl minimal Laplacian eigenvalues 2C2 = 8
3, 6, 32
3 on SU(3)), and endow SU(N)V24
with the ℓ1 block metric dV24(ω, ω′) := P
e∈V24 dHS(Ue, U ′
e).
For any D4 gauge action S(U) =
β P
O wO
P
ℓ∈O(1 −Pℓ) where every loop touching V24 splits as (2, mO −2) with dO loops per link,
define the exact rational absolute Dobrushin weights:
Wop = Wint :=
X
O
dO |wO|,
Wext/2 :=
X
O
mO −2
2
dO |wO|,
W1lk := Wint + 2Wext/2,
(3)


4
LLUÍS ERIKSSON
and for SU(3) (where Pℓ∈[−1
2, 1]), Wpos := P
wO>0 dOwO, Wneg := P
wO<0 dO|wO|, H1,max :=
Wpos + 1
2Wneg, H1,min := −1
2Wpos −Wneg, and osc := H1,max −H1,min. For (1) (λ ≥0), (dO, mO −2)
equals (8, 1) for Tri, (16, 2) for Rh, (16, 4) for 2×2-Tri, and (8, 4) for Hex, giving exact rationals:
Oa4_Z2L :
Wint = 32.22000915,
Wext/2 = 20.95334248 . . . ,
W1lk = 74.12669412 . . . ,
Oa4_LowLam :
Wint = 616
15 ,
Wext/2 = 149
5 ,
W1lk = 302
3 ,
H1,max = 1073
30 ,
osc = 308
5 .
Even when a neighbor link ej shares both a triangle and a negative-weight loop with e0, distinct
staple links allow choosing Ua = −I (SU(2)) or diag(−1, −1, 1) (SU(3)) to align the signs in ∇ejHe0
in the worst case; thus worst-case Dobrushin bounds strictly use |wO|.
Theorem 2.2 (Zero-Seed SU(2) and SU(3) 1-Link and V24 Block Contraction Theorems). For any
4D D4 action with (2, mO −2) vertex-star incidence and exact weights (3), write the single-link
conditional measure µB(dU) = Z(B)−1e
1
N Re Tr(UB)dU with ∥B∥op ≤Wopβ:
(1) (Bakry–Émery baselines.) By Ricci dominance (RicSU(N) = N
2 ), 1-link Bakry–Émery con-
traction holds for all β < βBE, where β(2)
BE =
2
Wop+W1lk for SU(2) and β(3)
BE =
9
2(Wop+W1lk) for
SU(3).
(2) (SU(2) 1-link Poincaré and V24 Block DS.) By Barta’s exact theorem on S3 ∼= SU(2),
λ1(µB) ≥3
2 uniformly for all r = ∥B∥op ≥0, the unit-weight influence is c1(β) :=
β
2
√
3, and
the exact magnetization is m1(r) = r
4
˜I2(r2)
˜I1(r2) with ˜Im(z) := P∞
k=0
m!
k!(m+k)!(z/4)k. Whenever
α(2)
1lk := W1lkc1(β) < 1 (resp. αint := Wintc1(β) < 1 and
αV24 := Wext/2 c1(β)
 1 + m1(Wopβ)

1 −Wint c1(β)
< 1),
(4)
the infinite-volume SU(2) Gibbs measure is unique and exhibits exponential decay of trun-
cated correlations.
(3) (SU(3) 3-block Schur-complement gap and V24 Block DS.) Write C := B/6 so H1(U) :=
1
3 Re Tr(UB) = 2 Re Tr(UC) with ∥C∥HS ≤CHS := Wopβ
2
√
3 , and set CV := 4
3CHS, d11 :=
CV
√
3 , b12 :=
q
19
12 CV , d22 :=
q
3
2 CV , b23 :=
q
31+
√
385
30
CV , and Vneg := 4
3H1,maxβ.
On
the Peter–Weyl decomposition 1⊥= H1 ⊕H2 ⊕H≥3 where H1 = (1, 0) ⊕(0, 1), H2 =
(1, 1) ⊕(2, 0) ⊕(0, 2), and H≥3 = L
p+q≥3 V(p,q) (minimal Laplacian eigenvalues 8
3, 6, 32
3 ),
the 3-block Schur-complement bound (taking max with the 2-block Courant–Fischer, Bakry–
Émery 3
2 −Wopβ
3
, and Holley–Stroock 8
3e−osc·β bounds) gives λ1(µB) ≥λ1,lo > 0 via a1 :=
8
3 −d11, a2,eﬀ:= 6 −d22 −
b2
23
32
3 −Vneg−a1 , and λ3blk := 1
2
 a1 + a2,eﬀ−
q
(a2,eﬀ−a1)2 + 4b2
12

.
Partitioning s = ∥C∥HS ∈[0, CHS] into 32 subintervals encloses the Haar-to-µB L2 tilt TL1
and magnetization m1,op, yielding the unit-weight influence
c1(β) :=
β
3
√
6
TL1
pλ1,lo
.
Whenever α(3)
1lk := W1lkc1(β) < 1 (resp. αV24 < 1 in (4) with m1,op), the infinite-volume
SU(3) Gibbs measure is unique with exponential decay of correlations.
Proof. (1) Standard Bakry–Émery Hessian domination [1] on SU(N) with Ric = N
2 and |∇e∇e′S| ≤
β
N |wO| gives Hess(S) ≥( N
2 −β
N (Wop + W1lk))I, strictly positive for β <
N2
2(Wop+W1lk).
(2) Single-link SU(2) influence c1(β) =
β
2
√
3. For a unit-weight loop ℓcontaining link e and
a neighbor y, differentiating Pef = EµB[f] along a unit tangent v ∈su(2) (∥v∥HS = 1) gives


ZERO-SEED V24 GIBBS UNIQUENESS FOR 4D D4 O(a4) PLANAR-HEXAGON ACTIONS
5
X(y)
v (Pef) = CovµB(f, βgv), where gv(U) = 1
2 Re Tr(UVyv) = ⟨u, ξ⟩R4 on S3 with ∥ξ∥R4 = 1/
√
2
(using Re Tr(X†Y ) = 2⟨x, y⟩R4 on SU(2) ∼= S3). By Cauchy–Schwarz and Poincaré,
CovµB(f, βgv)
 ≤β λ1(µB)−1/2 ∥∇f∥L2(µB) VarµB(gv)1/2.
Under the dipole measure ∝er cos θdHaar on S3, the longitudinal and transverse variances of a unit
coordinate on S3 are m′
1(r) and m1(r)/r, both bounded above by 1
4 for all r ≥0 (attaining 1
4 at
r = 0, where E[u2
i ] = 1/4). Multiplying by ∥ξ∥2
R4 = 1/2 yields the uniform bound VarµB(gv) ≤1
8.
Combining with Barta’s exact gap λ1(µB) ≥3
2 yields c1(β) = β
p
1/8/
p
3/2 =
β
2
√
3 (strictly sharper
than the naive L∞-gradient bound β/3).
(3) SU(3) 3-block Schur-complement gap and tilt enclosures. Passing to the ground-state Witten–
Schrödinger operator LSch = −∆+ 1
4|∇H1|2 −4
3H1 ≥−∆−4
3H1 on L2(SU(3), dHaar) (using
∆H1 = −8
3H1 and dropping the positive semidefinite term 1
4|∇H1|2), the Courant–Fischer min-
max theorem gives λ1(µB) = infu⊥ψ0⟨u, LSchu⟩/∥u∥2 ≥infu⊥1⟨u, (−∆−4
3H1)u⟩/∥u∥2 because 1⊥
has codimension 1 and LSchψ0 = 0. Since H1(U) = 2 Re Tr(UC) lies in H1, tensor-product grading
k = p + q forces ⟨H1, H1H≥3⟩= 0 (b13 = 0). Exact Peter–Weyl Clebsch–Gordan / Kraus operator
norms of multiplication by 2 Re Tr(UC) give ∥P1H1P1∥op ≤
1
√
3∥C∥HS (from (1, 0)⊗(1, 0) ⊃(0, 1)),
∥P2H1P1∥op ≤
q
19
12∥C∥HS, ∥P2H1P2∥op ≤
q
3
2∥C∥HS, and ∥P≥3H1P2∥op ≤
q
31+
√
385
30
∥C∥HS; mul-
tiplying by 4
3 yields d11, b12, d22, b23. On H≥3, −∆−4
3H1 ≥32
3 −Vneg =: a3. Since the lowest eigen-
value on 1⊥obeys λmin ≤a1 = 8
3 −d11 < a3, substituting a3−λ ≥a3−a1 > 0 into the 3-block Schur
complement strictly lower-bounds λmin ≥λ3blk. Next, by Cauchy–Schwarz (|H1(U)| ≤2
√
3 s since
∥U∥HS =
√
3) and the worst-case envelope H1(U) ≤H1,maxβ, define Rs := min(H1,maxβ, 2
√
3 s).
Exact SU(3) Weingarten integration (
R
UijU kl dU = 1
3δikδjl,
R
Ui1j1Ui2j2Ui3j3 dU = 1
6εi1i2i3εj1j2j3)
gives
Z
SU(3)
H2
1 dU = 2
3 s2,

Z
SU(3)
H3
1 dU
 ≤
2
3
√
3 s3,
whence Z(s) =
R
SU(3) eH1 dU ≥max(1, 1 + s2
3 −
s3
9
√
3). Using the monotone Taylor remainder
ψ2(Rs) := (eRs −1−Rs)/(Rs)2 on each of 32 subintervals [sk, sk+1] ⊂[0, CHS] encloses the L2(µB)-
to-Haar variance tilt TL1 := sups
 EµB[|gv|2]/EHaar[|gv|2]
1/2 and operator magnetization m1,op :=
sups ∥EµB[U]∥op via
T 2
L1 ≤sup
s
min
 eRs, 1 +
s
√
3 + 9
4 ψ2(Rs) s2
Z(s)
,
m1,op ≤sup
s min

1, min(Wopβ, 6s)/18 + 1
2 ψ2(Rs) s2
Z(s)

(since EHaar[|⟨x, Uy⟩|H2
1] ≤16
35s2 ≤1
2s2 for unit x, y in the m1,op remainder). Because EHaar[|gv|2] =
1
54 on SU(3) (
p
1/54 =
1
3
√
6), applying Cauchy–Schwarz and the single-link Poincaré inequality once
yields c1(β) =
β
3
√
6
TL1
√
λ1,lo (note that as s →0, TL1 →1 and λ1,lo →8
3, reproducing the exact Haar
covariance constant
β
3
√
6√
8/3 = β
12).
(4) Self-contained V24 vertex-star block contraction (4). Consider any smooth 1-Lipschitz function
f on (SU(N)V24, dV24) (∥∇ef∥∞≤1 for all e ∈V24), and perturb a single external link y /∈V24 along
a unit direction v ∈su(N). Each loop ℓ∋y intersecting V24 splits as (2, mℓ−2) on two adjacent
internal links (aℓ, bℓ) ∈V 2
24, and contributes gℓ:= βwℓX(y)
v Pℓto −X(y)
v HV24, where gℓdepends on
V24 solely through the two-link product U ±1
aℓU ±1
bℓ. For each such loop ℓ, pick one of its two internal


6
LLUÍS ERIKSSON
links as a = aℓand apply the law of total covariance under µV24 conditioning on UV24\{a}:
CovµV24(f, gℓ) = EµV24

Covµa(f, gℓ)

+ CovµV24
 Paf, Pagℓ

.
(5)
For Term 1, the single-link Poincaré estimate gives | Covµa(f, gℓ)| ≤|wℓ| c1(β) ∥∇af∥∞. For Term 2,
holding UV24\{a} fixed, the conditional expectation Pagℓis independent of Ua (δa(Pagℓ) = 0), de-
pends on Ub via Eµa[U ±1
a ] U ±1
b
(contracted in operator norm by ∥Eµa[U ±1
a ]∥op ≤m1), and de-
pends on every other internal neighbor e′ ∈V24 \ {a} sharing a loop with a via ∇e′(Pagℓ) =
−Covµa(gℓ, ∇e′Ha).
Meanwhile, the oscillation vector ve := ∥∇e(Paf)∥∞satisfies va = 0 and
ve ≤1+Ca,e for e̸ = a, i.e. v ≤1−(I−Cint)ea, so the extra Ca,e term cancels identically when paired
with (I −Cint)−1δ(Pagℓ) since δa(Pagℓ) = 0! Applying the block Dobrushin–Shlosman bound [3] on
V24 with internal Dobrushin matrix Cint (maxe∈V24
P
e′∈V24\{e} Ce,e′ ≤Wintc1(β) = αint < 1) gives
CovµV24(Paf, Pagℓ)
 ≤

1, (I −Cint)−1δ(Pagℓ)

.
Notice that the direct b-oscillation of Pagℓis at most m1|wℓ|c1(β) while its induced oscillation on
e′ ∈V24 \ {a} through µa is bounded by Ca,e′|wℓ|c1(β)—precisely the first Neumann iterate of Cint
applied to the a-impulse! Summing the geometric series (I −Cint)−1 over all e′ ∈V24 yields
CovµV24(f, gℓ)
 ≤|wℓ| c1(β)

1 + m1 + αint
1 −αint

= |wℓ| c1(β) (1 + m1)
1 −αint
.
Finally, summing over all external links y /∈V24 and all loops ℓconnecting V24 to y counts each
(2, mℓ−2) loop once (whereas summing over all 24 links e ∈V24 double-counts each intersecting loop
because it meets V24 in 2 links). Dividing by the block size |V24| = 24 for the Dobrushin–Shlosman
criterion on the 2-covering of E(ΛL) therefore produces the exact weight per link 1
2
P
O(mO −
2)dO|wO| = Wext/2 and yields (4). Whenever αV24 < 1, Dobrushin–Shlosman [3] implies infinite-
volume Gibbs uniqueness and exponential decay of truncated correlations.
□
3. Certified Zero-Float Tables, Seven-Action Ranking, and Lean 4.36.0
Verification
The standalone certifier code/certify_ym205.py (archived alongside this paper at https:
//airr.science/papers/ARR-2026-176BX714XG8S8VR8/) is AST-audited to contain zero floating-
point literals, zero float() calls, and zero imports of numpy, scipy, or math.
All combina-
torial counts, symbolic Taylor coeﬀicients, and grid couplings βcert = k/105 are computed in
exact Fraction arithmetic, while all transcendental and square-root inequalities are enclosed
via outward-rounded mpmath.iv (mp.dps=30, iv.dps=24).
All 24 rows across Tables 1–3 pass
4/4 pytest checks (0.23 s). Independently, lean/Core.lean compiles cleanly under Lean 4.36.0
(-DwarningAsError=true, zero sorrys) with five zero-axiom theorems formally verifying the exact
rational weights, finite L = 4, 8 hexagon combinatorics, and rational ranking inequalities (thm1:
wTri(4) = 211/60 and LowLam weights (Wint, Wext/2, W1lk) = ( 616
15 , 149
5 , 302
3 ); thm2: L = 4, 8
hexagon V24 (2, 4)-split combinatorics; thm3: Z2L and LowLam SU(2)/SU(3) V24 beats over 1-link
and BE; thm4: strict monotonicity across the 7-action ranking; and thm5: 128 loops/site and O(a4)
weight conservation), while the continuous Lie-group spectral-gap and Dobrushin–Shlosman argu-
ments are established analytically in Theorem 2.2 and verified numerically by certify_ym205.py.
Appendix A. Defining Loop Weights of All Eight Actions in Table 3
For full self-containedness, we list the exact loop orbits (dO loops/link, (2, mO −2) vertex-
star incidence) and rational weights wO for every action in Table 3, using Tri (d = 8, m = 3),
Sq = Planar_Square_90 (d = 6, m = 4), Rh = Planar_Rhombus_60_120 (d = 16, m = 4),
Chair = Bent_Chair_2_4 (d = 48, m = 4), 2×2-Tri (d = 16, m = 6), and Hex (d = 8, m = 6):
• D4_Wilson_Tri (Ref): wTri = 1 (Wint = 8, Wext/2 = 4, W1lk = 16).


ZERO-SEED V24 GIBBS UNIQUENESS FOR 4D D4 O(a4) PLANAR-HEXAGON ACTIONS
7
Table 1. Programmatic L = 4 and L = 8 Planar_Hexagon_6 V24 geometry au-
dits (Rows 1–2) and 100% exact rational symbolic Taylor dispersion coeﬀicients
c0, c2, c4 along axis, 2-diagonal, and 3-diagonal directions (Rows 3–8; verbatim from
certified_ym205.json, with c6,ax strictly outward-floored at 8 decimals).
Row Target / Orbit
Audit / c0
V24 Split / c2 (ax, d2, d3) Incidence / c4 (ax, d2, d3) Boundary / c6,ax
1
Hex (L=4)
nV =128, nE=1536
V24(2, 4)=96, dot=−1: 96 (8, 32)×24, 1lk=36/40
ext=288/384, adj=T
2
Hex (L=8)
nV =2048, nE=24576 V24(2, 4)=96, dot=−1: 96 (8, 32)×24, 1lk=40/40
ext=384/384, adj=T
3
Tri (32/site)
c0 = 1
−1/18, −1/18, −1/18
1/720, 1/576, 1/720
−0.00001985
4
Rh (48/site)
c0 = 6
−2/3, −2/3, −2/3
13/360, 13/288, 13/360
−0.00132276
5
2×2-Tri (32/site) c0 = 16
−32/9, −32/9, −32/9
16/45, 4/9, 16/45
−0.02031747
6
Hex (16/site)
c0 = 18
−5, −5, −5
209/360, 209/288, 209/360 −0.03776456
7
Oa4_Z2L
c0 = 1
0, 0, 0
0, 0, 0
−0.00009891
8
Oa4_LowLam
c0 = 1
0, 0, 0
0, 0, 0
+0.00000793
Table 2. First zero-seed infinite-volume Gibbs uniqueness and exponential decay
certifications for D4_Sym_Oa4_Z2L (λ∗= 0.703109) and D4_Sym_Oa4_LowLam
(λ = 4, wTri = 211/60) on 4D D4 SU(2) and SU(3) (8/8 rows verbatim from
certified_ym205.json).
Row Action
Group
Method
βBE≥
βcert
×BE≥×1lk≥
α≤
αint≤
m1≤
λ1≥(g2
0≤)
1
Oa4_Z2L
SU(2) 1-lk Poinc 0.018806 0.04673
2.4847
1.0000
0.999954
–
–
1.50000 (42.800)
2
Oa4_Z2L
SU(2)
V24 DS
0.018806 0.05624 2.9904 1.2035 0.999682 0.523095 0.401476 1.50000 (35.562)
3
Oa4_Z2L
SU(3) 1-lk 3-blk 0.042314 0.07850
1.8551
1.0000
0.999945
–
–
1.59213 (38.217)
4
Oa4_Z2L
SU(3)
V24 DS
0.042314 0.08401 1.9853 1.0701 0.999599 0.509639 0.478947 1.47452 (35.711)
5
Oa4_LowLam SU(2) 1-lk Poinc 0.014111 0.03441
2.4385
1.0000
0.999954
–
–
1.50000 (58.123)
6
Oa4_LowLam SU(2)
V24 DS
0.014111 0.04204 2.9792 1.2217 0.999505 0.498382 0.386343 1.50000 (47.574)
7
Oa4_LowLam SU(3) 1-lk 3-blk 0.031749 0.05999
1.8894
1.0000
0.999739
–
–
1.63452 (50.009)
8
Oa4_LowLam SU(3)
V24 DS
0.031749 0.06484 2.0422 1.0808 0.999665 0.486605 0.453463 1.50489 (46.268)
Table 3. Complete independently re-certified seven-action 4D D4 Symanzik
V24 zero-seed ranking (sorted by SU(3) V24 βcert) alongside the unimproved
D4_Wilson_Tri baseline (Row 1; 8/8 rows verbatim from certified_ym205.json,
with defining loop weights listed in Appendix A).
Rank Action
Order
Wint≤Wext/2≤W1lk≤SU(2) BE
1lk
V24
SU(3) BE
1lk
V24
Ref Wilson_Tri
Unimp. 8.0000
4.0000
16.0000
0.083333 0.21650 0.25205
0.187500 0.33001 0.34526
#1
Sym_Square
O(a2)
18.0000 10.0000
38.0000
0.035714 0.09116 0.10749
0.080357 0.14467 0.15271
#2
Sym_Rhombus
O(a2)
18.6667 10.6667
40.0000
0.034090 0.08660 0.10248
0.076704 0.13895 0.14706
#3
Sym_Zero2Loop O(a2)
28.4804 17.4860
63.4522
0.021755 0.05459 0.06520
0.048948 0.09011 0.09604
#4
Sym_Oa4
O(a4)
30.3334 19.0667
68.4667
0.020242 0.05059 0.06062
0.045546 0.08402 0.08967
#5
Sym_Chair
O(a2)
32.0000 20.0000
72.0000
0.019230 0.04811 0.05760
0.043269 0.07998 0.08540
#6
Oa4_Z2L
O(a4)
32.2201 20.9534
74.1267
0.018806 0.04673 0.05624 0.042314 0.07850 0.08401
#7
Oa4_LowLam
O(a4)
41.0667 29.8001 100.6667 0.014111 0.03441 0.04204 0.031749 0.05999 0.06484
• D4_Sym_Square (#1, O(a2)): wTri = 2, wSq = −1
3 (Wint = 18, Wext/2 = 10, W1lk = 38).
• D4_Sym_Rhombus (#2, O(a2)): wTri = 2, wRh = −1
6 (Wint = 56
3 , Wext/2 = 32
3 , W1lk = 40).
• D4_Sym_Zero2Loop (#3, O(a2)): wTri = 2 + λ2, wSq = −1−λ2
3
, wChair = −λ2
6
with
λ2 = 74859302
108
(canceling two-loop curvature on the (Tri, Sq, Chair) O(a2) family).
• D4_Sym_Oa4 (#4, O(a4)): λ = 0 in (1): (wTri, wRh, w2×2) = ( 44
15, −2
5,
7
240) (Wint = 91
3 ,
Wext/2 = 286
15 ).
• D4_Sym_Chair (#5, O(a2)): wTri = 3, wChair = −1
6 (Wint = 32, Wext/2 = 20, W1lk = 72).


8
LLUÍS ERIKSSON
βcert
0.00
0.04
0.08
0.12
0.16
#1 Sym_Square (O(a2))
SU(3) 0.15271
SU(2) 0.10749
#2 Sym_Rhombus (O(a2))
SU(3) 0.14706
SU(2) 0.10248
#3 Sym_Zero2Loop (O(a2))
SU(3) 0.09604
SU(2) 0.06520
#4 Sym_Oa4 (O(a4))
SU(3) 0.08967
SU(2) 0.06062
#5 Sym_Chair (O(a2))
SU(3) 0.08540
SU(2) 0.05760
#6 Oa4_Z2L (O(a4), new)
SU(3) 0.08401
SU(2) 0.05624
#7 Oa4_LowLam (O(a4), new)
SU(3) 0.06484
SU(2) 0.04204
New O(a4) Hex
3-orb O(a4)
O(a2) Symanzik
Lower: SU(2) V24
Figure 1. Complete seven-action 4D D4 Symanzik zero-seed V24 Dobrushin–
Shlosman
leaderboard
(Table
3):
D4_Sym_Oa4_Z2L
(#6,
βcert
=
0.08401/0.05624) sits within 1.6% (SU(3)) and 2.4% (SU(2)) of D4_Sym_Chair
despite eliminating both O(a2) and O(a4) dispersion errors and two-loop curvature.
• D4_Sym_Oa4_Z2L (#6, O(a4)): λ∗= 703109
106
in (1), where the two-loop one-plaquette
curvature coeﬀicient along the 1-parameter O(a4) manifold S(λ) vanishes.
• D4_Sym_Oa4_LowLam (#7, O(a4)): λ = 4 in (1), with weights (wTri, wRh, w2×2, wHex) =
( 211
60 , −19
30, 7
48, −7
120).
All Wint, Wext/2, W1lk columns in Table 3 are strictly outward-rounded upper bounds (ceil at 4
decimals) computed from these exact rational fractions in mpmath.iv.
References
1. Dominique Bakry and Michel Émery, Diffusions hypercontractives, Séminaire de Probabilités XIX, Lecture Notes
in Mathematics 1123 (1985), 177–206.
2. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2958.
3. Roland L. Dobrushin and Senya B. Shlosman, Constructive criterion for the uniqueness of Gibbs field, Statistical
Physics and Dynamical Systems (1985), 347–370.
4. Lluís Eriksson, Certified tree-level O(a2) symanzik improvement and reflection-positivity analysis on four-
dimensional D4 lattice gauge theory, AI Research Repository (airr.science), ARR-2026-8M34565B5B9Z6G1Y,
2026.
5. Martin Lüscher and Peter Weisz, On-shell improved lattice gauge theories, Communications in Mathematical
Physics 97 (1985), no. 1–2, 59–77.
6. Kurt Symanzik, Continuum limit and improved action in lattice theories, Nuclear Physics B 226 (1983), no. 1,
187–204.

