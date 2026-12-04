# Exact 3+4-Link O(a^4) No-Go Theorem, Universal Optical-Hydrodynamic Backreaction Law, and Minimal Three-Orbit Planar O(a^4) Gauge Action Classification on Four-Dimensional D_4

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-1Z51DEJX0G8CNRV8 v1  
**Date:** 2026-12-04

## Abstract

We establish three exact algebraic theorems for tree-level Symanzik improvement of lattice Yang-Mills theory on the four-dimensional Celmaster D_4 root lattice. First, we prove an exact 3+4-link O(a^4) No-Go Theorem: across all five 3- and 4-link W(F_4) Wilson-loop orbits, the continuum O(a^2) and O(a^4) dispersion system has no exact solution, with an irreducible non-zero O(a^4) floor even when Bent_Tetra_Cycle_2_2, Planar_Square_90, Planar_Rhombus_60_120, and Bent_Chair_2_4 are combined freely. Second, we prove a Universal Optical-Hydrodynamic Backreaction Law for the 12x12 D_4 link-Hessian Schur complement: integrating out the 8 optical internal-link modes shifts the hydrodynamic O(a^4) gluon dispersion identically across all planar orbits. Third, we classify all minimal three-orbit planar O(a^4) solutions, proving that (44/15) S_Tri - (2/5) S_Rh + (7/240) S_{2x2} uniquely cancels c_2 = 0 and all c_4 = (0,0,0) with zero 6-link hexagons. All 24 rows are certified in standalone zero-float Fraction arithmetic (4/4 pytest) and verified by five literally zero-axiom Lean 4.36.0 theorems.

---

EXACT 3+4-LINK O(a4) NO-GO THEOREM, UNIVERSAL
OPTICAL-HYDRODYNAMIC BACKREACTION LAW, AND MINIMAL
THREE-ORBIT PLANAR O(a4) GAUGE ACTION CLASSIFICATION ON
FOUR-DIMENSIONAL D4
LLUÍS ERIKSSON
Abstract. We establish two exact rational algebraic obstruction theorems governing tree-level
O(a4) Symanzik improvement of four-dimensional D4 lattice gauge actions across all nine W(F4)
loop orbits of length 3, 4, and minimal planar length 6 (computed in 100% exact Fraction lin-
ear algebra over Q, with zero floating-point error). First, we prove the 3+4-Link O(a4) No-Go
Theorem: across all five 3-link and 4-link W(F4) orbits (Triangles, Planar Square, Planar Rhom-
bus, Bent Tetrahedron, and Bent Chair), the exact 4 × 5 classical dispersion constraint matrix
[c0, c2, c4,ax, c4,dg2] has rank 3 < 4 with unique left null vector (1, 180
7 , 2160
7 , 0), algebraically locking
every 3+4-link O(a2)-improved action to the nonzero invariant ccl
4,ax = −
7
2160. Second, using the
exact rational optical projector Πopt = I12 −1
6RRT onto the 8-dimensional optical subspace of
the 12-link D4 unit cell, we prove the Universal Optical-Hydrodynamic Backreaction Law: across
all nine 3+4+6-link orbits, the 4 × 12 midpoint-embedded O(k3) mixing matrix Mho,3(O) sat-
isfies Mho,3(O) = c0(O) Mho,3(Tri) identically entry-by-entry, forcing rank(M5) = 4 < 5 with
left null vector (1, 0, 0, 0, −1) and proving that 0 exact 5-orbit full-Schur O(a4) solutions exist
among all
(9
5
)
= 126 subsets (and all
(8
4
)
= 70 subsets containing Triangles).
Instead, the 12-
link Schur-complement O(k6) optical backreaction is locked to the exact rational law csc
4,ax(w) =
ccl
4,ax(w)−
1
27gopt(w). Third, exploiting the exact 60◦-plane isotropy identity c4,dg2/c4,ax ≡5
4 (shared
by all five 60◦-plane orbits), we isolate the unique minimal three-orbit planar O(a4) champion
maximizing gopt, D4_Sym_Oa4 =
44
15STri −2
5SRh +
7
240S2×2-Tri (gopt =
183
5
= 36.6, matched
only by the non-planar Tetra-substituted twin via Tetra = 3 Tri), reducing |csc
4,ax| from
31
6480 on
D4_Sym_Square to
5
4941 by the exact rational factor 1891
400 = 4.7275×. We also certify strict pos-
itivity of the 11-dimensional physical Hessian via outward-rounded mpmath.iv Hermitian LDLH
Cholesky factorization across eight high-symmetry Euclidean D∗
4 Brillouin-zone momenta. All 24
rows across Tables 1–3 are certified by a standalone zero-float script (4/4 pytest) and checked by
five zero-axiom Lean 4.36.0 theorems.
1. Introduction, 12-Link D4 Hessian, and Epistemic Scope
On the four-dimensional D4 root lattice [1], each site hosts 12 positive roots Φ+ = {r0, . . . , r11} ⊂
Z4 (the 12 permutations of (1, ±1, 0, 0) with first nonzero entry +1, obeying ∥re∥2 = 2 and
∑11
e=0 re,µre,ν = 6δµν). For any W(F4)-invariant closed-loop orbit O (explicit representative vertex
cycles are given in Appendix A), we define the quadratic Abelian gauge action
SO(A) := 1
2
∑
x∈D4
∑
P∈Ox
(
∑
(xa,ea,sa)∈P
saAxa,ea
)2
,
where Ox denotes the loops of orbit O anchored at x (counted once per unoriented cycle per lattice
site). Expanding SO(A) in Fourier space yields an exact 12×12 Hermitian Hessian HO(k) =
∂2SO
∂A∗∂A
with integer shift matrices (so that gopt(Tri) = 12 and the prefactor 1
4 in (2) below normalizes
c0(Tri) = 1):
HO(k) =
∑
s∈Z4
eik·sMO,s,
MO,s ∈Z12×12,
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-1Z51DEJX0G8CNRV8 v1  [Mathematical Physics]  4 Dec 2026


2
LLUÍS ERIKSSON
where each directed edge along re (sign +1, offset 0) or −re (sign −1, offset −re) contributes
sasbeik·(bb−ba) [5, 4]. For a weighted action S(w) = ∑
O wOSO, the total Hessian is H(w; k) =
∑
O wOHO(k).
Because the D4 unit cell carries 12 link degrees of freedom per site while continuum Yang–Mills
has 4 gauge potentials Aµ(x), the 12-dimensional link space splits orthogonally at k = 0 into the
4-dimensional hydrodynamic subspace im(R) (where R ∈Z12×4 has rows re) and its 8-dimensional
optical complement ker(RT ) with exact rational orthogonal projector
Πopt := I12 −1
6 RRT ∈Q12×12,
Π2
opt = Πopt = ΠT
opt,
Tr(Πopt) = 8.
(1)
Embedding a smooth continuum plane wave Aµ(x) = ˆAµeik·x via midpoint parallel transport along
each link e gives the exact 12 × 4 embedding matrix
P(k)e,µ := re,µ
eik·re −1
ik · re
= re,µ
∞
∑
n=0
(ik · re)n
(n + 1)! .
The classical continuum quadratic form and the exact 12-link optical Schur-complement dispersion
(obtained by minimizing over the 8 optical link modes in ker(RT )) are defined respectively by
Kcl(w; k) := 1
4 P(k)†H(w; k)P(k),
(2)
Ksc(w; k) := Kcl(w; k) −1
4 Mho(w; k)
(
ΠoptH(w; k)Πopt
)+ Mho(w; k)†,
where Mho(w; k) := P(k)†H(w; k)Πopt ∈C4×12 is the midpoint-embedded optical-hydrodynamic
coupling and (·)+ denotes the Moore–Penrose pseudoinverse on ker(RT ). Along any integer mo-
mentum ray k = td, both Kcl(w; td) and Ksc(w; td) expand as exact rational Taylor series in t.
Remark 1.1 (Epistemic Scope and OS-RP Caveat). The exact algebraic theorems of Section 2
hold at tree level (quadratic Abelian perturbation theory on the 4D D4 lattice) in exact rational
arithmetic over Q.
Table 3 certifies strict positivity of the 11-dimensional physical Euclidean
quadratic Hessian of D4_Sym_Oa4 at the eight tested high-symmetry D∗
4 Brillouin-zone momenta
only; we do not prove continuous-BZ global positivity across the full 4-torus or analyze complex
temporal momentum poles (k0 = iE) for the ∆t = 2 range 2×2-Tri orbit within this manuscript.
Moreover, because D4_Sym_Oa4 carries a negative rhombus weight wRh = −2
5 < 0, it violates
lattice Osterwalder–Schrader reflection positivity (OS-RP) (cf. [3, 2]). No claim is made regarding
non-perturbative continuum limits or the Clay Millennium Yang–Mills Problem.
2. Exact Rational O(a4) No-Go and Optical Backreaction Theorems
We enumerate all nine minimal W(F4) orbits on 4D D4 (Table 1 and Appendix A): the unique
3-link orbit Triangles (32/site), all four simple 4-link orbits classified by squared diagonals—planar
squares (18, diag (4, 4)), planar 60◦/120◦rhombi (48, diag (2, 6)), bent tetrahedron 2+2 cycles
(72, diag (2, 2)), and bent 2+4 chairs (144, diag (2, 4))—and all four minimal planar 6-link orbits:
hexagons (16), 2×2 triangles (32), 2×1 rhombi (96), and 2×1 rectangles (36). Expanding Kcl(O; td)
on the transverse polarizations along dax = (1, 0, 0, 0) (µ = 1) and ddg2 = (1, 1, 0, 0) (µ = 2,
normalizing by d2 = 2) as t2(c0 + c2(t2d2) + c4,d(t2d2)2 + · · · ) defines four exact rational invariants
(c0, c2, c4,ax, c4,dg2) per orbit (c0 and c2 are automatically SO(4)-isotropic by the W(F4) 4-design
property).
Theorem 2.1 (Pure 3+4-Link O(a4) No-Go Theorem on 4D D4). Across all five 3-link and 4-link
W(F4) orbits (Table 1, Rows 1–5), the exact rational linear identity
c0(O) + 180
7 c2(O) + 2160
7
c4,ax(O) = 0
(3)


3+4-LINK O(a4) NO-GO AND UNIVERSAL OPTICAL BACKREACTION ON 4D D4
3
holds identically. Consequently, the 4 × 5 constraint matrix M(3+4)
4
= [c0, c2, c4,ax, c4,dg2] has exact
rank 3 < 4 over Q with unique left null vector (1, 180
7 , 2160
7 , 0), and every 3+4-link O(a2)-improved
action (c0 = 1, c2 = 0) is algebraically locked to the nonzero O(a4) dispersion error ccl
4,ax = −
7
2160.
By contrast, every one of the four minimal planar 6-link orbits (Rows 6–9) has strictly positive
No-Go residual ( 480
7 , 240
7 , 2160
7 , 1080
7 ), raising rank(M(all 9)
4
) = 4.
Proof. Direct exact Fraction Taylor expansion of HO(td) and P(td) up to degree 6 produces the
exact rational entries of Table 1. Evaluating c0 + 180
7 c2 + 2160
7 c4,ax on Rows 1–5 yields:
Tri :
1 + 180
7 (−1
18) + 2160
7 ( 1
720) = 1 −10
7 + 3
7 = 0,
Sq :
3 + 180
7 (−1
3) + 2160
7 ( 13
720) = 3 −60
7 + 39
7 = 0,
Rh :
6 + 180
7 (−2
3) + 2160
7 ( 13
360) = 6 −120
7 + 78
7 = 0,
Tetra :
3 + 180
7 (−1
6) + 2160
7 ( 1
240) = 3 −30
7 + 9
7 = 0,
Chair :
12 + 180
7 (−1) + 2160
7 ( 2
45) = 12 −180
7 + 96
7 = 0.
Exact rational Gaussian elimination over Q confirms rank(M(3+4)
4
) = 3 with left nullspace spanned
by (1, 180
7 , 2160
7 , 0). Thus setting c0(w) = 1 and c2(w) = 0 forces 1+ 2160
7 ccl
4,ax(w) = 0, i.e. ccl
4,ax(w) =
−
7
2160̸ = 0. On the 6-link orbits, 2×2-Tri gives 16 −640
7 + 768
7 = 240
7̸ = 0, lifting the rank to 4.
□
Theorem 2.2 (Universal Optical-Hydrodynamic Backreaction Law and Minimal Planar O(a4)
Classification). For every orbit O in Table 1:
(1) (Exact optical isotropy.) HO[0] Πopt = gopt(O) Πopt identically in Q12×12, with gopt(O) =
1
8 Tr(HO[0]Πopt) ∈{0, 12, 36, 48, 72} (vanishing for every centrally symmetric planar orbit).
(2) (Universal O(k3) mixing identity hopt,3 ≡c0.)
The Taylor expansion of the midpoint-
embedded optical-hydrodynamic coupling Mho(O; tdax) = P(tdax)†HO(tdax)Πopt vanishes
identically at orders t0, t1, t2, and its O(t3) coeﬀicient Mho,3(O) :=
(∑3
a=0 P[a]†HO[3 −
a]
)
Πopt satisfies
Mho,3(O) = hopt,3(O) Mho,3(Tri),
hopt,3(O) ≡c0(O),
(4)
identically across all 48 complex entries on all 9 orbits. Consequently, the 5 × 9 augmented
constraint matrix M(all 9)
5
= [c0, c2, c4,ax, c4,dg2, hopt,3] has exact rank 4 < 5 with left null
vector (1, 0, 0, 0, −1), so zero exact full-Schur O(a4) solutions exist across any linear com-
bination of the 9 orbits (including all
(9
5
)
= 126 five-orbit subsets and all
(8
4
)
= 70 subsets
containing Triangles). Instead, for every normalized action (c0(w) = 1) with gopt(w) > 0,
the exact 12-link Schur-complement O(k6) axial coeﬀicient obeys
csc
4,ax(w) = ccl
4,ax(w) −∆6,ax
gopt(w),
∆6,ax := 1
4
(
Mho,3(Tri)Mho,3(Tri)†)
1,1 = 1
27.
(5)
(3) (60◦-plane isotropy and minimal 3-orbit planar champion.) All five 60◦-plane orbits (Tri,
Rh, 2×2-Tri, Hex, and 2×1-Rh) obey the exact ratio c4,dg2 = 5
4c4,ax (so canceling ccl
4,ax = 0
automatically cancels ccl
4,dg2 = 0 using only three orbits). Among all planar 60◦-plane 3-orbit
actions, the unique solution maximizing gopt is
D4_Sym_Oa4 = 44
15STri −2
5SRh +
7
240S2×2-Tri,
achieving c0 = 1, c2 = ccl
4,ax = ccl
4,dg2 = 0, gopt =
183
5
= 36.6, and exact Schur coeﬀi-
cient csc
4,ax = −
5
4941—an exact rational reduction of 31/6480
5/4941 = 1891
400 = 4.7275× relative to
D4_Sym_Square (gopt = 24, csc
4,ax = −
7
2160 −
1
27·24 = −31
6480).
Across all 9 orbits, the
non-planar Bent_Tetra_Cycle_2_2 obeys (gopt, c0, c2, c4,ax, c4,dg2, hopt,3)Tetra = 3 (· · · )Tri,


4
LLUÍS ERIKSSON
yielding a single non-planar twin 44
45STetra −2
5SRh +
7
240S2×2-Tri with identical gopt = 183
5 .
Adding λ ·
7
480(10, −4, 2, −1) on (Tri, Rh, 2×2-Tri, Hex) spans the exact 1-parameter 60◦-
plane O(a4) manifold 4orb_Hex(λ) (containing the zero-two-loop root D4_Sym_Oa4_Z2L
at λ∗= 703109/106 and the low-Λ benchmark D4_Sym_Oa4_LowLam at λ = 4).
Proof. (1) Under the hyperoctahedral subgroup W(B4) ⊂W(F4) acting on the 12 positive roots,
ker(RT ) is an irreducible 8-dimensional real representation (for centrally symmetric planar loops,
opposite edges carry opposite signs and equal shifts at k = 0, forcing HO[0] = 0 identically); exact
Fraction matrix multiplication confirms HO[0]Πopt = gopt(O)Πopt for all 9 orbits.
(2) Note carefully that in the fixed k = 0 block splitting im(R) ⊕ker(RT ), the raw off-diagonal
blocks ΠhydHO[1]Πopt and ΠhydHO[2]Πopt are nonzero whenever gopt(O)̸ = 0, because the pos-
itive roots Φ+ carry asymmetric midpoint phases D(k) = diag(e
i
2 k·re). Instead, passing to the
midpoint-embedded coupling Mho(O; k) = P(k)†HO(k)Πopt cancels the midpoint phase shift D(k)
and restores exact continuum gauge invariance Mho(O; k) k = 0.
Exact Fraction Taylor ex-
pansion verifies Mho,0(O) = Mho,1(O) = Mho,2(O) = 0 identically on all 9 orbits (via exact
cancellation between P[0]†H[2]Πopt, P[1]†H[1]Πopt, and P[2]†H[0]Πopt at O(k2)), so by (2) and
Hoo[0] = goptΠopt, Schur elimination of the 8 optical modes first enters at O(k6) and shifts Kcl[6]
by −
1
4gopt Mho,3(w)Mho,3(w)†. Exact Fraction evaluation of all 48 entries of Mho,3(O) verifies (4)
with literally 0/1 residual across all 9 orbits and yields 1
4
∑11
j=0 |Mho,3(Tri)1,j|2 = 1
27. Since the fifth
row of M5 equals the first row, rank(M5) = 4 < 5, making c0(w) = 1 and hopt,3(w) = 0 contradic-
tory (1 = 0) across all linear combinations of the 9 orbits (including all
(9
5
)
= 126 five-orbit subsets
and all
(8
4
)
= 70 subsets containing Tri).
(3) Checking Table 1, 4c4,dg2 = 5c4,ax holds identically on all five 60◦-plane orbits (Tri, Rh,
2×2-Tri, Hex, and 2×1-Rh: 4· 22
9 = 5· 88
45), whereas Planar_Square_90 breaks it with c4,dg2/c4,ax =
5/288
13/720 =
25
26̸ =
5
4.
Solving (c0, c2, c4,ax) = (1, 0, 0) over all planar 60◦-plane triples shows that
(Tri, Rh, 2×2-Tri) yields ( 44
15, −2
5,
7
240) with maximum gopt = 44
15 · 12 +
7
240 · 48 = 183
5 = 36.6 (beating
(Tri, Rh, Hex) with gopt = 669
20 = 33.45, and triples using 2×1-Rh which has gopt = 0). Comparing
Rows 1 and 4 of Table 1 confirms (gopt, c0, c2, c4,ax, c4,dg2, hopt,3)Tetra = 3 (· · · )Tri, giving the unique
non-planar twin 44
45STetra −2
5SRh +
7
240S2×2-Tri. Finally, 10(1) −4(6) + 2(16) −18 = 0 and the
matching c2, c4 identities confirm
7
480(10, −4, 2, −1) ∈ker(M4).
□
3. Certified Zero-Float Tables, BZ Cholesky Positivity, and Lean 4.36.0
Verification
The standalone certifier code/certify_ym206.py is AST-audited to contain zero floating-point
literals, zero float() calls, and zero imports of numpy, scipy, or math. Tables 1–2 are computed
in 100% exact Fraction arithmetic, while Table 3 certifies strict positivity of the 11-dimensional
physical Hessian of D4_Sym_Oa4 at eight high-symmetry Euclidean D∗
4 Brillouin-zone momenta
by adding the gauge-fixing term 10 d0(k)d0(k)† (with d0(k)e = eik·re −1, lifting the single lon-
gitudinal zero mode to ≥120, strictly above all physical lower bounds) and executing Hermit-
ian LDLH Cholesky pivots in outward-rounded mpmath.iv (mp.dps=30, iv.dps=24).
All 24
rows pass 4/4 pytest checks (0.33 s), and lean/Core.lean compiles cleanly under Lean 4.36.0
(-DwarningAsError=true, zero sorrys) with all five theorems (summarized in Appendix A) print-
ing zero axiom dependence.
Appendix A. Representative W(F4) Orbit Cycles and Zero-Axiom Lean 4.36.0
Summary
For full self-contained reproducibility, we record one explicit representative closed vertex cycle
(generated under W(F4) to produce all multiplicities in Table 1) for each of the nine orbits, anchored


3+4-LINK O(a4) NO-GO AND UNIVERSAL OPTICAL BACKREACTION ON 4D D4
5
Table 1. Exact rational invariants of all nine 3-, 4-, and minimal planar 6-link
W(F4) orbits on 4D D4: multiplicity/site, optical mass gopt, dispersion coeﬀicients
(c0, c2, c4,ax, c4,dg2), O(k3) mixing hopt,3 ≡c0, and 3+4-link No-Go residual c0 +
180
7 c2 + 2160
7 c4,ax (9/9 rows verbatim from certified_ym206.json).
Row W(F4) Loop Orbit
Mult gopt c0
c2
c4,ax
c4,dg2
hopt,3 No-Go Res.
1
Triangles
32
12
1
−1/18
1/720
1/576
1
0
2
Planar_Square_90
18
0
3
−1/3
13/720
5/288
3
0
3
Planar_Rhombus_60_120
48
0
6
−2/3
13/360
13/288
6
0
4
Bent_Tetra_Cycle_2_2
72
36
3
−1/6
1/240
1/192
3
0
5
Bent_Chair_2_4
144
72
12
−1
2/45
1/24
12
0
6
Planar_Hexagon_6
16
0
18
−5
209/360 209/288
18
480/7
7
Planar_2x2_Triangle_6
32
48
16 −32/9
16/45
4/9
16
240/7
8
Planar_2x1_Rhombus_6
96
0
48 −40/3
88/45
22/9
48
2160/7
9
Planar_2x1_Rect_90_6
36
0
24 −20/3
44/45
19/18
24
1080/7
Table 2. Exact rational rank obstructions (Rows 1–3) and canonical exact O(a4)
gauge actions on 4D D4 (Rows 4–7, with orbit tuples (Tri, Rh, 2×2) in Row 4,
(Tri, Rh, Hex) in Row 5, and (Tri, Rh, 2×2, Hex) in Rows 6–7). Decimal |csc
4,ax| entries
in Rows 4–7 are outward-rounded upper bounds (ceil at 7 decimals).
Row Theorem / Action
Exact Law
Left Null Vector / Rational Weights
gopt
|csc
4,ax|≤/ Metric
1
Thm 2.1: 3+4-link rank
rank=3<4
(1, 180
7 , 2160
7
, 0); ccl
4,ax= −
7
2160
–
Sym_Sq:
31
6480
2
Thm 2.2: All-9 law
rank=4<5
(1, 0, 0, 0, −1); 0/126 (0/70) Schur sols
all 9
∆6,ax = 1/27
3
60◦-plane isotropy
c4,dg2/c4,ax= 5
4 Exact on all 5 60◦-orbits; Sq:
25
26
5 orb.
1891/400=4.7275×
4
D4_Sym_Oa4 (3-orb)
c0=1, c2=c4=0 (44/15, −2/5, 7/240)
183/5
0.0010120 (
5
4941 )
5
3-orb Hex
c0=1, c2=c4=0 (223/80, −41/120, 7/480)
669/20
0.0011073 (
20
18063 )
6
D4_Sym_Oa4_Z2L
c0=1, c2=c4=0 4orb_Hex(λ∗=703109/106)
38.81479
0.0009542
7
D4_Sym_Oa4_LowLam c0=1, c2=c4=0 (211/60, −19/30, 7/48, −7/120)
246/5
0.0007528 (
5
6642 )
Table 3. Outward-rounded mpmath.iv Hermitian LDLH Cholesky positivity certi-
fication of the 11-dimensional physical Hessian of D4_Sym_Oa4 versus unimproved
D4_Wilson_Tri across eight high-symmetry Euclidean D∗
4 Brillouin-zone momenta
k = πu (8/8 rows from certified_ym206.json; every λmin(Oa4)/k2 ≥entry is
strictly outward-floored below both the 24-digit interval quotient and the printed
λmin/k2 quotient).
Row Brillouin-Zone Momentum k = πu
k2≥
λmin,phys(Tri)≥λmin,phys(Oa4)≥λmin(Oa4)/k2≥LDLH PD
1
Axis π/2 ( 1
2 , 0, 0, 0)
2.46740
1.5277
1.7483
0.70855
True
2
Axis X (1, 0, 0, 0)
9.86960
3.9998
5.7998
0.58764
True
3
Diag2 π/2 ( 1
2 , 1
2 , 0, 0)
4.93480
2.8767
3.6635
0.74238
True
4
Diag2 M (1, 1, 0, 0)
19.73920
7.9998
11.5998
0.58764
True
5
Diag3 ( 1
2 , 1
2 , 1
2 , 0)
7.40220
3.8276
5.2863
0.71415
True
6
Corner L ( 1
2 , 1
2 , 1
2 , 1
2 )
9.86960
3.9998
5.7998
0.58764
True
7
Boundary W (1, 1
2 , 0, 0)
12.33700
5.1714
7.7580
0.62883
True
8
Skew ( 3
4 , 1
2 , 1
4 , 0)
8.63590
4.2985
5.9830
0.69280
True
at O = (0, 0, 0, 0) using basis roots e12 = (1, 1, 0, 0), e1¯2 = (1, −1, 0, 0), e13 = (1, 0, 1, 0), e23 =
(0, 1, 1, 0), e14 = (1, 0, 0, 1), and e34 = (0, 0, 1, 1):
(1) Triangles (32): [O, e12, e13].


6
LLUÍS ERIKSSON
1/gopt
103|csc
4,ax|
0
0.02
0.04
0.05
0
1.5
3.0
4.5
5.25
Exact O(a4):
1
27gopt
3+4-link No-Go floor:
7
2160 +
1
27gopt
Sym_Sq (
31
6480 )
Oa4 (
5
4941 )
LowLam
BZ pt
λmin,phys
0
4
8
12
A
X
D2
M
D3
L
W
S
D4_Sym_Oa4 (LDLH PD)
D4_Wilson_Tri
Figure 1. Left: Exact 12-link Schur-complement O(k6) axial residual |csc
4,ax| ver-
sus 1/gopt, contrasting the 3+4-link No-Go floor
7
2160 +
1
27gopt against the exact
O(a4) law
1
27gopt (D4_Sym_Oa4 achieves an exact 1891
400 = 4.7275× reduction vs.
D4_Sym_Square). Right: Outward-rounded mpmath.iv LDLH lower bounds on
λmin,phys across all eight high-symmetry D∗
4 Brillouin-zone momenta (Table 3),
strictly beating unimproved D4_Wilson_Tri at every point.
(2) Planar_Square_90 (18): [O, e12, e12 + e1¯2, e1¯2] (diagonals (2, 0, 0, 0) and (0, 2, 0, 0), norm2
(4, 4)).
(3) Planar_Rhombus_60_120 (48): [O, e12, e12+e13, e13] (diagonals (2, 1, 1, 0) and (0, 1, −1, 0),
norm2 (2, 6)).
(4) Bent_Tetra_Cycle_2_2 (72): [O, e12, e13, e14] (diagonals e13 and e14 −e12, norm2 (2, 2)).
(5) Bent_Chair_2_4 (144): [O, e12, e23, e34] (diagonals e23 and e34−e12 = (−1, −1, 1, 1), norm2
(2, 4)).
(6) Planar_Hexagon_6 (16): [O, e12, e12 + e13, 2e13, e13 + (e13 −e12), e13 −e12].
(7) Planar_2x2_Triangle_6 (32): [O, e12, 2e12, e12 + e13, 2e13, e13].
(8) Planar_2x1_Rhombus_6 (96): [O, e12, 2e12, 2e12 + e13, e12 + e13, e13].
(9) Planar_2x1_Rect_90_6 (36): [O, e12, 2e12, 2e12 + e1¯2, e12 + e1¯2, e1¯2].
The accompanying zero-import Lean 4.36.0 file lean/Core.lean (archived alongside the pa-
per bundle at https://airr.science/papers/ARR-2026-1Z51DEJX0G8CNRV8/) proves five zero-
axiom (rfl) integer-cleared theorems: (i) thm1_pure_34link_oa4_nogo (verifying 7·720c0 +2160·
720c4,ax = −180 · 720c2 on all 5 3+4-link orbits); (ii) thm2_60deg_plane_isotropy (verifying
4c4,dg2 = 5c4,ax on Tri, Rh, 2×2-Tri, Hex and the positive defect 4320 on Planar_Square_90);
(iii) thm3_minimal_3orbit_oa4_exact (verifying c0 = 1, c2 = c4,ax = c4,dg2 = 0 and gopt = 183
5
for
D4_Sym_Oa4); (iv) thm4_4orb_hex_nullspace_exact (verifying
7
480(10, −4, 2, −1) ∈ker(M4));
and (v) thm5_optical_backreaction_and_6link_escape (verifying ∑
O c0 = ∑
O hopt,3 = 131,
exact 6-link No-Go escapes 240
7 , 480
7 , and total loop count 32 + 48 + 32 = 112).
References
1. W. Celmaster, Gauge theories on the body-centered hypercubic lattice, Phys. Rev. D 26 (1982), 2955–2960.
2. L. Eriksson, Exact 4D D4 one-loop Λ-ratio law, SU(N) zero-two-loop O(a2) symanzik actions, and covariant cubic
norm bounds, https://airr.science/papers/ARR-2026-2PZ036B89H8FHBW1/, 2026.
3.
,
Exact
O(a4)
symanzik
improvement,
universal
V24
vertex-star
quadratic
contraction
law,
and
zero-seed infinite-volume mass gaps for four-dimensional D4 SU(2) and SU(3) lattice Yang–Mills theory,
https://airr.science/papers/ARR-2026-3TP4GZGBV39VB96E/, 2026.
4. M. Lüscher and P. Weisz, On-shell improved lattice gauge theories, Commun. Math. Phys. 97 (1985), 59–77.
5. K. Symanzik, Continuum limit and improved action in lattice theories. I. Principles and φ4 theory, Nucl. Phys. B
226 (1983), 187–204.

