# Infinite-Volume Four-Dimensional D_4 Lattice Yang-Mills Theory: Exact O(k^4) Rotational Isotropy, 12 x 12 Feynman-Gauge Optical-Mode Spectra, and the Exact 11/(64N) Abelian Softening Theorem

INFINITE-VOLUME FOUR-DIMENSIONAL D4 LATTICE YANG–MILLS
THEORY: EXACT O(k4) ROTATIONAL ISOTROPY, 12 × 12
FEYNMAN-GAUGE OPTICAL-MODE SPECTRA, AND THE EXACT
11
64N
ABELIAN SOFTENING THEOREM
LLUIS ERIKSSON
Abstract. We establish three exact, infinite-volume analytical theorems for four-dimensional
SU(N) lattice Yang–Mills theory formulated on the body-centered hypercubic (D4) root lattice
(12 positive root links and 32 triangular plaquettes per site, covolume 2). First, we prove that
the continuum-normalized 4D D4 lattice Laplacian ˆp2
D4(k) =
1
6
∑
r∈Φ+(D4) 4 sin2( k·r
2 ) =
2
3
(
6 −
∑
1≤i<j≤4 cos ki cos kj
)
exhibits exact SO(4) rotational isotropy through O(k4) (ˆp2
D4(k) = |k|2 −
1
12|k|4 +
1
72|k|2 ∑
i k4
i −
1
90
∑
i k6
i + O(k8), with zero |k|6 term in {|k|6, |k|2 ∑k4
i , ∑k6
i }), derive
its exact 1D Hubbard–Stratonovich heat-kernel reduction, and prove the exact large-t heat-kernel
diagonal (return-density) asymptotics PD4(t) =
1
16π2t2
(
1 + 1
2t +
1
3t2 +
83
288t3 + O(t−4)
)
(contrasted
with 1 +
1
4t +
3
32t2 +
13
256t3 on Z4). Second, analyzing the 12 × 12 infinite-volume Feynman-gauge
gluon kinetic operator M D4
Feyn(k) := 3HD4
YM(k) + 1
6d0(k)d0(k)†, we prove three exact spectral laws
across the 4D Brillouin zone:
(i) M D4
Feyn(0) ≡18I12 −3RR⊤splits the 12 links into 4 mass-
less acoustic continuum gluons and an 8-fold degenerate optical multiplet at exact mass-squared
18; (ii) the longitudinal gauge vector d0(k) is an exact eigenvector with eigenvalue ˆp2
D4(k) and
Tr M D4
Feyn(k) ≡144 + ˆp2
D4(k) for all k ∈BZ(D4); and (iii) exact rational/algebraic spectra at the
high-symmetry zone boundary points X = (π, 0, 0, 0), M = (π, π, 0, 0), and S = (π, π
2 , π
2 , 0) (where
the lowest optical eigenvalue drops to exact 9). Third, via the exact pointwise Brillouin-zone rank
identity ∑32
t=1 Tr(HD4
YM(k)+Ht(k)) = 11 (k̸ = 0), W(F4) symmetry ( 11
32 per triangle), and exact
triangle area-squared sum ∑32
t=1 Σ12(t)2 = 4, we prove via U(N) \ U(1) trace-mode subtraction
the exact infinite-volume 4D Abelian softening theorem ∆D4
cos = −11
128 and cD4
Ab(N) =
11
64N (vs.
Dashen–Gross cZ4
Ab(N) =
1
8N , exact geometric ratio 11
8 for all N ≥2). All 24 rows across Tables 1–3
are verified by a zero-float 140-digit certifier, 4/4 pytest suites, and four standalone zero-axiom
Lean 4.36.0 kernel certificates.
1. Introduction
The four-dimensional body-centered hypercubic (D4) root lattice [1, 2]
D4 :=
{
x = (x1, x2, x3, x4) ∈Z4 : x1 + x2 + x3 + x4 ≡0
(mod 2)
}
(covolume covol(D4) = 2, 24 nearest-neighbor root vectors Φ(D4) = {±ei ± ej : 1 ≤i < j ≤4}, 12
positive root links and 32 unoriented triangular plaquettes per site) is the unique four-dimensional
Bravais lattice whose point group W(F4) (|W(F4)| = 1152) eliminates fourth-order hypercubic
rotational symmetry breaking [1, 2] in lattice Yang–Mills theory [6, 5]. Despite its superior isotropy,
exact infinite-volume perturbative spectral identities on D4—comparable to the Dashen–Gross [3]
and Lüscher–Weisz [4] results on Z4—remain sparse because the 12 links per site introduce 8 non-
continuum optical branches alongside the 4 acoustic gluon polarizations.
This paper proves three exact infinite-volume four-dimensional theorems for D4 lattice Yang–
Mills theory:
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-30S89CZ9HK93N800 v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
(1) Exact 4D D4 Laplacian isotropy, Hubbard–Stratonovich reduction, and heat-kernel asymp-
totics (Theorem 2.1);
(2) Exact 12 × 12 Feynman-gauge optical-mode decoupling at k = 0 and exact high-symmetry
Brillouin-zone spectra (Theorem 3.1);
(3) Exact infinite-volume 4D D4 Abelian softening theorem cD4
Ab(N) =
11
64N vs. Z4’s
1
8N (Theo-
rem 4.1).
Sections 2–4 prove Theorems 2.1–4.1. Section 5 summarizes the zero-float 140-digit, pytest,
and zero-axiom Lean 4.36.0 certification (Tables 1–3 and Figure 1), and Section 6 states the honest
physical scope.
2. Exact 4D D4 Laplacian Isotropy and Heat-Kernel Asymptotics
Let Φ+(D4) := {ei ± ej : 1 ≤i < j ≤4} (|Φ+| = 12) be the set of positive roots of D4. Because
the dual lattice is D∗
4 = Z4 ∪(Z + 1
2)4 with Vol(BZ(D4)) = (2π)4
2
(reflecting covol(D4) = 2), the
cube [0, 2π)4 contains exactly two copies of BZ(D4) and two massless poles at k = (0, 0, 0, 0) and
k = (π, π, π, π). Define the continuum-normalized 4D D4 lattice Laplacian and infinite-volume
heat-kernel diagonal (return density per unit Euclidean 4-volume, so PD4(0) = covol(D4)−1 = 1
2
while the site return probability normalized to 1 at t = 0 is 2PD4(t)):
ˆp2
D4(k) := 1
6
∑
r∈Φ+(D4)
4 sin2
(k · r
2
)
,
(1)
PD4(t) :=
∫
BZ(D4)
d4k
(2π)4 e−tˆp2
D4(k) = 1
2
∫
[0,2π)4
d4k
(2π)4 e−tˆp2
D4(k).
Theorem 2.1 (Exact O(k4) isotropy, Hubbard–Stratonovich reduction, and large-t asymptotics
on D4). (Table 1):
(1) (Closed-form dispersion and O(k4) SO(4) isotropy.) For every k = (k1, k2, k3, k4) ∈R4,
ˆp2
D4(k) = 2
3

6 −
∑
1≤i<j≤4
cos ki cos kj

= |k|2 −1
12|k|4 + 1
72|k|2
4
∑
i=1
k4
i −1
90
4
∑
i=1
k6
i + O(|k|8), (2)
with zero O(|k|4) Lorentz-breaking anisotropy and zero |k|6 coeﬀicient in the symmetric
polynomial basis {|k|6, |k|2 ∑k4
i , ∑k6
i }.
(2) (Exact 1D Hubbard–Stratonovich heat-kernel reduction.) Putting s := 2
3t > 0,
PD4(t) = 1
2e−6s
∫∞
−∞
dz
√
2π e−z2/2[
f(s, z)
]4,
f(s, z) := 1
π
∫π
0
exp
(
z√s cos k −s
2 cos2 k
)
dk. (3)
(3) (Exact large-t heat-kernel asymptotics vs. Z4.) As t →∞,
PD4(t) =
1
16π2t2
(
1 + 1
2t + 1
3t2 +
83
288t3 + O(t−4)
)
,
(4)
PZ4(t) =
1
16π2t2
(
1 + 1
4t +
3
32t2 +
13
256t3 + O(t−4)
)
.
Proof. (1) Since 4 sin2( ki+kj
2
)+4 sin2( ki−kj
2
) = 2(2−cos(ki+kj)−cos(ki−kj)) = 4(1−cos ki cos kj),
summing over all 6 pairs i < j and dividing by 6 yields the trigonometric identity in (2). Expanding
1−cos ki cos kj = 1
2(k2
i +k2
j )−1
24(k4
i +6k2
i k2
j +k4
j )+ 1
720(k6
i +15k4
i k2
j +15k2
i k4
j +k6
j )+O(k8) and summing
over i < j gives 2
3
( 3
2|k|2−1
8|k|4+ 3
720
∑k6
i + 15
720
∑
i̸=j k4
i k2
j
)
; rewriting ∑
i̸=j k4
i k2
j = |k|2 ∑k4
i −∑k6
i
gives coeﬀicients
1
72 and
1
360 −1
72 = −1
90, proving (2).


INFINITE-VOLUME 4D D4 LAPLACIAN, OPTICAL GAP, AND ABELIAN SOFTENING
3
(2) Writing ∑
i<j cos ki cos kj = 1
2(∑
i cos ki)2 −1
2
∑
i cos2 ki and applying the Gaussian iden-
tity e
s
2 X2 =
∫∞
−∞
dz
√
2πe−z2/2+z√sX with X = ∑4
i=1 cos ki factorizes the 4-dimensional integral over
[0, 2π)4 into [f(s, z)]4, proving (3).
(3) Setting k = u/
√
t around the unique pole k = 0 in BZ(D4) (contributions from |k| ≥δ > 0 are
exponentially suppressed as O(e−cδt)) gives PD4(t) =
1
16π2t2 ⟨exp( 1
12t|u|4−1
t2 p6(u)−1
t3 p8(u)+. . . )⟩R4,
where p6(u) :=
1
72|u|2 ∑4
i=1 u4
i −1
90
∑4
i=1 u6
i , p8(u) := −1
3·8!
∑
i<j[(ui + uj)8 + (ui −uj)8 −2(u8
i +
u8
j)] −2
8!
∑
i u8
i , and ⟨·⟩R4 denotes expectation under π−2e−|u|2 d4u (moments ⟨u2m
i
⟩R4 =
(2m)!
4mm!,
giving ⟨p6⟩R4 =
1
12 and ⟨p8⟩R4 = −1
96). Expanding through t−3 in exact rational arithmetic gives
⟨1
12|u|4⟩R4 =
6
12 =
1
2, ⟨1
288|u|8 −p6(u)⟩R4 =
1
3, and ⟨
1
10368|u|12 −
1
12|u|4p6(u) −p8(u)⟩R4 =
83
288;
the identical procedure on Z4 (ˆp2
Z4 = ∑4 sin2(ki/2)) matches [e−2tI0(2t)]4 identically through t−3
(1, 1
4, 3
32, 13
256).
□
3. Exact 12 × 12 Feynman-Gauge Optical-Mode Spectra on 4D D4
On the infinite 4D D4 lattice, label the 12 link variables at site x ∈D4 by r ∈Φ+(D4)
(R ∈{−1, 0, 1}12×4 having rows r), and let T (|T | = 32) denote the set of unoriented triangu-
lar plaquettes per site. Expanding the continuum-normalized triangular Wilson action SD4
W [U] =
1
g2
0
∑
∆Re Tr(IN−U∆) to quadratic order in Bloch momentum k ∈BZ(D4) yields the 12×12 Hermit-
ian Yang–Mills matrix HD4
YM(k) = 1
2
∑
∆∈T c∆(k)c∆(k)†, where the 3-entry signed Bloch boundary
vector of triangle ∆= (v0, v1, v2) has entries (c∆(k))ra = sae−ik·δa (sa ∈{+1, −1} and δa ∈D4 the
base vertex of oriented edge a relative to v0), and the lattice gradient d0(k) ∈C12 has components
(d0(k))r = eik·r −1. Because c∆(k)†d0(k) ≡0, HD4
YM(k)d0(k) ≡0, d0(k)†d0(k) = 6ˆp2
D4(k), and
the acoustic transverse eigenvalues scale as 1
3|k|2, the continuum-normalized exact Feynman-gauge
gluon operator is
MD4
Feyn(k) := 3HD4
YM(k) + 1
6d0(k)d0(k)†.
(5)
Theorem 3.1 (Exact k = 0 optical decoupling, longitudinal eigenmode, and BZ high-symmetry
spectra). For the infinite-volume 4D D4 operator (5) (Table 2):
(1) (Exact k = 0 algebraic decoupling.) At k = 0, MD4
Feyn(0) ≡18I12 −3RR⊤= 18(I12 −Pac)
where Pac := 1
6RR⊤is the orthogonal projector onto the 4-dimensional continuum acoustic
subspace, giving exact spectrum {0(×4), 18(×8)}.
(2) (Exact longitudinal eigenmode and trace law for all k ∈BZ(D4).) For every k ∈BZ(D4),
MD4
Feyn(k)d0(k) = ˆp2
D4(k) d0(k) (with d0(k)̸ = 0 for k ∈BZ(D4) \ {0}) and Tr MD4
Feyn(k) ≡
144 + ˆp2
D4(k).
(3) (Exact high-symmetry BZ boundary spectra.) Writing eigenvalues in nondecreasing order:
• X = (π, 0, 0, 0) (and W(F4)-equivalent points K = ( π
2 , π
2 , π
2 , π
2 ), P = (π, π, π, 0) modulo
2πD∗
4): {4(×1), 6(×3), 12(×3), 18(×5)} (λ5 = 12);
• M = (π, π, 0, 0): { 16
3
(×1), 12(×10), 24(×1)} (λ5 = 12);
• S = (π, π
2 , π
2 , 0): { 14
3
(×1),
27−3
√
17
2
(×1), 9(×3), 12(×2), 15(×3),
27+3
√
17
2
(×1), 21(×1)}
(optical gap λ5(S) = 9).
Proof. (1) At k = 0, d0(0) = 0 and each triangle (r1, r2, r3) obeys r1 + r2 + r3 = 0, so c∆(0)⊤R = 0
and HD4
YM(0)R = 0. Every link r ∈Φ+(D4) (∥r∥2 = 2) belongs to 8 triangles, giving diagonal
entries (HD4
YM(0))rr = 1
2 · 8 = 4 = 6 −r · r. Two distinct positive roots r, r′ share a triangle iff
r · r′ = ±1 (sharing exactly 2 triangles, each contributing −1
2(r · r′)), giving (HD4
YM(0))rr′ = −r · r′.


4
LLUIS ERIKSSON
Thus HD4
YM(0) ≡6I12 −RR⊤. Since R⊤R = 6I4, Pac := 1
6RR⊤is an orthogonal rank-4 projector,
so MD4
Feyn(0) = 3HD4
YM(0) = 18(I12 −Pac) has exact spectrum {0(×4), 18(×8)}.
(2) By discrete Bianchi/gauge invariance c∆(k)†d0(k) = 0 for every triangle ∆, so HD4
YM(k)d0(k) =
0 and MD4
Feyn(k)d0(k) = 1
6∥d0(k)∥2d0(k) = ˆp2
D4(k)d0(k) (for k ∈BZ(D4) \ {0}, k · r /∈2πZ for at
least one r ∈Φ+(D4), so d0(k)̸ = 0). Every diagonal entry of HD4
YM(k) equals 1
2 ·8 = 4 (independent
of k), so Tr MD4
Feyn(k) = 3 · 12 · 4 + 1
6∥d0(k)∥2 = 144 + ˆp2
D4(k).
(3) Because K and P lie in the W(F4)-orbit of X modulo 2πD∗
4, MD4
Feyn(K) and MD4
Feyn(P) are
unitarily conjugate to MD4
Feyn(X). At X, M, S, all phases eik·x lie in {±1, ±i}, making MD4
Feyn(k) ∈
M12(Q[i]) exact. Exact Gaussian elimination over Q[i] verifies the nullities dim ker(MD4
Feyn(k)−λI12),
minimal annihilating polynomials (including irreducible x2 −27x + 144 at S), Tr MD4
Feyn(k), and
Tr(MD4
Feyn(k)2). In particular, 27−3
√
17
2
∈[7.315341, 7.315342] < 9, so λ5(S) = 9.
□
4. Exact Infinite-Volume 4D D4 Abelian Softening Theorem
In the background-field renormalization of 4D SU(N) lattice Yang–Mills theory [3, 4], em-
bed a constant (1, 2)-plane Abelian magnetic field B along the traceless Cartan generator Q :=
1
2 diag(1, −1, 0, . . . , 0) (Tr Q2 = 1
2), threading each oriented plaquette t with magnetic flux Φt =
BΣ12(t), where Σ12(t) := 1
2(r(1)
1 r(2)
2
−r(2)
1 r(1)
2 ) is the signed (1, 2)-area of triangle t = (r1, r2, r3).
Note that the continuum-normalized Wilson action carries prefactor
1
g2
0 on D4 vs.
2
g2
0 on Z4 because
1
covol(D4)
∑32
t=1 Σ12(t)2 = 1
2 · 4 = 2 vs. 1 on Z4, giving classical action density
1
2g2
0 B2 in both cases.
Following Dashen–Gross [3], embed su(N) ⊂u(N) by adjoining the normalized Abelian trace
generator H0 :=
1
√
2N IN (Tr H2
0 = 1
2). Because Q is traceless, the full U(N) one-loop determinant
scales strictly linearly in N (contributing solely to −cNAN in g−2
MS(µ = 1/a)−g−2
0
= cAb(N)−cNAN),
while H0 is adQ-neutral and mixes with su(N) only at O(B2) (shifting ln det only at O(B4)). On
plaquette t with background holonomy U cl
t = eiΦtQ = diag(eiΦt/2, e−iΦt/2, 1, . . . , 1), the trace-mode
quadratic form receives the exact Wilson cosine factor
Re Tr
(
U cl
t · 2H2
0
)
= (N −2) + 2 cos( 1
2Φt)
N
= 1 −2
N
(
1 −cos( 1
2Φt)
)
= 1 −2
N · Φ2
t
8 + O(Φ4
t ).
Defining ∆cos := limB→0
Γcos(B)−Γcos(0)
1
2 B2
as the 1-loop effective-action density shift (per unit Eu-
clidean 4-volume) of a single real neutral gauge mode whose plaquette blocks soften as Ht(k) 7→
cos( 1
2Φt)Ht(k) = (1 −Φ2
t
8 + O(Φ4
t ))Ht(k), subtracting the U(1) trace mode from U(N) yields iden-
tically for every N ≥2 the exact relation cAb(N) = −2
N ∆cos.
Theorem 4.1 (Exact infinite-volume 4D D4 Abelian softening theorem vs. Z4). For every N ≥2
on the infinite 4D D4 lattice (Table 3):
∆D4
cos = −11
128,
cD4
Ab(N) =
11
64N ,
cD4
Ab(N)
cZ4
Ab(N) = 11
8 ,
(6)
where cZ4
Ab(N) =
1
8N is the exact Dashen–Gross [3] hypercubic value (∆Z4
cos = −1
16).
Proof. At every nonzero momentum k ∈BZ(D4) \ {0}, HD4
YM(k) = ∑32
t=1 Ht(k) ∈C12×12 has
1-dimensional gauge kernel C d0(k) and strictly positive transverse eigenvalues (as certified by
MD4
Feyn(k) = 3HD4
YM(k) + 1
6d0d†
0 ≻0 for k̸ = 0), so rank HD4
YM(k) = 12 −1 = 11 pointwise. Because
Ht(k)d0(k) = 0 for every plaquette t, the Feynman gauge-fixing term 1
6d0d†
0 decouples cleanly, giving


INFINITE-VOLUME 4D D4 LAPLACIAN, OPTICAL GAP, AND ABELIAN SOFTENING
5
Tr
(
MD4
Feyn(k)−1·3Ht(k)
)
= Tr
(
HD4
YM(k)+Ht(k)
)
where HD4
YM(k)+ is the Moore–Penrose pseudoinverse
on (Cd0(k))⊥. Hence pointwise for every k̸ = 0,
32
∑
t=1
Tr
(
HD4
YM(k)+Ht(k)
)
= Tr
(
HD4
YM(k)+HD4
YM(k)
)
= rank HD4
YM(k) = 11.
Because the W(F4) Weyl group acts transitively on the 32 unoriented triangles per site of D4
(with Ht(gk) unitarily conjugate to Hg−1t(k) for g ∈W(F4)), integrating over the W(F4)-invariant
Brillouin zone BZ(D4) gives the exact identical average for every triangle t = 1, . . . , 32:
1
Vol(BZ(D4))
∫
BZ(D4)
Tr
(
HD4
YM(k)+Ht(k)
)
d4k = 11
32.
(7)
Under HB(k) = ∑32
t=1 cos( 1
2BΣ12(t))Ht(k) = HD4
YM(k) −B2
8
∑32
t=1 Σ12(t)2Ht(k) + O(B4), the 1-loop
effective-action density shift for one real mode (factor 1
2 for real log-determinant and
1
covol(D4) = 1
2
per unit Euclidean 4-volume) expands as
ΓD4
cos(B) −ΓD4
cos(0) = 1
2 · 1
2 ·
(
−B2
8
) 32
∑
t=1
Σ12(t)2 · 11
32 + O(B4).
Direct enumeration of the 32 triangles per site of D4 gives Σ12(t) ∈{0, ± 1
2} with exactly 16 triangles
having |Σ12(t)| = 1
2, so ∑32
t=1 Σ12(t)2 = 16· 1
4 = 4. Dividing by 1
2B2 gives ∆D4
cos = 1
4 ·(−1
8)· 11
32 ·4·2 =
−11
128, and hence cD4
Ab(N) = −2
N ∆D4
cos =
11
64N . (The same formula on Z4 has rank HZ4
YM = 4 −1 = 3, 6
squares/site =⇒
3
6 = 1
2, covol(Z4) = 1, and ∑6
p=1 Σ12(p)2 = 1, yielding ∆Z4
cos = 1
2(−1
8)( 1
2)·2 = −1
16
and cZ4
Ab(N) =
1
8N , ratio 11
8 .)
□
5. Zero-Float 140-Digit, pytest, and Zero-Axiom Lean 4 Certification
All 24 rows across Tables 1–3 are verified by companion artifacts archived at AIRR record
ARR-2026-30S89CZ9HK93N800:
• certify_d4_infvol.py: zero-float (ast-audited) exact rational / Q[i] and 140-digit certi-
fier;
• test_d4_infvol.py:
independent 4/4 pytest suite (including generic BZ momentum
checks of HYM(k)d0(k) = 0 and Tr MFeyn(k) = 144 + ˆp2
D4(k));
• D4InfVolCerts.lean: four zero-import, zero-axiom Lean 4.36.0 kernel certificates (com-
piled with -DwarningAsError=true, #print axioms empty) verifying the discrete rational
and integer cores of Theorems 2.1–4.1: (1) O(k6) and large-t heat-kernel inequalities, (2)
exact 12×12 spectral trace sums at Γ, X, M, S and 27−3
√
17
2
< 9, (3) the 11
128 vs. 1
16 softening
derivation, and (4) the SU(2)–SU(5) Abelian softening table.
Table 1. Certified 4D D4 dispersion isotropy coeﬀicients and exact large-t infinite-
volume heat-kernel asymptotics vs. Z4 (Rows 1–8, Theorem 2.1).
Row
Certified Quantity
Exact
10−6 Enclosure
Structural Note
1
D4 isotropic O(k4) coeff. of |k|4
−1/12
[−0.083334, −0.083333]
Zero O(k4) Lorentz breaking
2
D4 O(k6) coeff. of |k|2 ∑k4
i
1/72
[0.013888, 0.013889]
Zero |k|6 term
3
D4 O(k6) coeff. of ∑k6
i
−1/90
[−0.011112, −0.011111]
1
72 −
1
90 =
1
360 on axis
4
D4 heat-kernel c1(D4) (t−1)
1/2
[0.500000, 0.500000]
2× hypercubic c1(Z4) = 1/4
5
D4 heat-kernel c2(D4) (t−2)
1/3
[0.333333, 0.333334]
Exact 4D Gaussian moment
6
D4 heat-kernel c3(D4) (t−3)
83/288
[0.288194, 0.288195]
Exact 4D Gaussian moment
7
Z4 heat-kernel c2(Z4) (t−2)
3/32
[0.093750, 0.093750]
Matches [e−2tI0(2t)]4
8
Z4 heat-kernel c3(Z4) (t−3)
13/256
[0.050781, 0.050782]
Matches [e−2tI0(2t)]4


6
LLUIS ERIKSSON
BZ pt
λj(k)
0
9
18
24
Γ
X
M
S
Optical λ5 ≥9
(at Γ, X, M, S)
Acoustic ˆp2
(a) 4D D4 BZ spectra (Table 2)
N
cAb(N)
0
0.04
0.08
2
3
4
5
D4:
11
64N
Z4:
1
8N
(b) 4D Abelian softening (Table 3)
Figure 1. (a) Exact infinite-volume 4D D4 Feynman-gauge 12 × 12 gluon eigen-
values at high-symmetry Brillouin-zone points Γ, X, M, S (straight segments are
schematic guides between discrete points): the 8 optical branches remain macro-
scopically gapped at Γ, X, M, S (λ5(Γ) = 18, λ5(X) = λ5(M) = 12, λ5(S) = 9)
above the longitudinal acoustic mode ˆp2
D4(k) (Theorem 3.1, Table 2). (b) Exact
infinite-volume 4D Abelian softening cD4
Ab(N) =
11
64N vs. Dashen–Gross cZ4
Ab(N) =
1
8N
(exact ratio 11
8 for all N ≥2, Theorem 4.1, Table 3).
Table 2. Certified infinite-volume 4D D4 12×12 Feynman-gauge gluon eigenvalues
at high-symmetry Brillouin-zone points Γ, X, M, S (Rows 1–8, Theorem 3.1).
Row
Certified Quantity
Exact
10−6 Enclosure
Structural Note
1
Γ = (0, 0, 0, 0) 8-fold optical mass2
18
[18.000000, 18.000000]
Exact 18I12 −3RR⊤
2
Γ trace Tr MFeyn(0)
144
[144.000000, 144.000000]
Tr M(k) ≡144 + ˆp2
D4(k)
3
X = (π, 0, 0, 0) optical gap λ5(X)
12
[12.000000, 12.000000]
Also holds at K, P
4
M = (π, π, 0, 0) longitudinal ˆp2(M)
16/3
[5.333333, 5.333334]
Exact eigenvector d0(M)
5
M = (π, π, 0, 0) top optical λ12(M)
24
[24.000000, 24.000000]
10-fold degeneracy at 12
6
S = (π, π
2 , π
2 , 0) acoustic (27 −3
√
17)/2
(27 −3
√
17)/2
[7.315341, 7.315342]
Strictly below optical gap 9
7
S = (π, π
2 , π
2 , 0) optical gap λ5(S)
9
[9.000000, 9.000000]
3-fold degenerate at 9
8
S = (π, π
2 , π
2 , 0) upper quad. root λ11
(27 + 3
√
17)/2
[19.684658, 19.684659]
Root of x2 −27x + 144 = 0
Table 3. Certified infinite-volume 4D D4 Abelian softening theorem cD4
Ab(N) =
11
64N
vs. Dashen–Gross Z4 cZ4
Ab(N) =
1
8N (Rows 1–8, Theorem 4.1).
Row
Certified Quantity
Exact
10−6 Enclosure
Structural Note
1
Per-site triangle area-sq. ∑32
t=1 Σ12(t)2
4
[4.000000, 4.000000]
16 active triangles (± 1
2 )
2
BZ per-triangle trace ⟨Tr(H+
YMHt)⟩BZ
11/32
[0.343750, 0.343750]
rank HYM = 11, W(F4) symmetry
3
Infinite-vol. softening shift ∆D4
cos
−11/128
[−0.085938, −0.085937]
vs. ∆Z4
cos = −1/16
4
Ratio cD4
Ab(N)/cZ4
Ab(N) (all N ≥2)
11/8
[1.375000, 1.375000]
Exact N-independent ratio
5
SU(2) 4D D4 Abelian softening cD4
Ab(2)
11/128
[0.085937, 0.085938]
Exact 1/N term in g−2
MS −g−2
0
6
SU(3) 4D D4 Abelian softening cD4
Ab(3)
11/192
[0.057291, 0.057292]
11/(64 · 3)
7
SU(4) 4D D4 Abelian softening cD4
Ab(4)
11/256
[0.042968, 0.042969]
11/(64 · 4)
8
SU(5) 4D D4 Abelian softening cD4
Ab(5)
11/320
[0.034375, 0.034375]
11/(64 · 5)
6. Discussion and Honest Physical Scope
Theorems 2.1–4.1 establish exact infinite-volume four-dimensional analytical benchmarks for D4
lattice Yang–Mills theory: (i) exact O(k4) rotational isotropy of ˆp2
D4(k), its exact 1D Hubbard–
Stratonovich heat-kernel reduction, and exact large-t asymptotics through O(t−3); (ii) exact k = 0
decoupling MD4
Feyn(0) = 18(I12 −Pac), exact longitudinal eigenmode ˆp2
D4(k), trace law 144 + ˆp2
D4(k),
and exact rational/algebraic zone-boundary spectra (λ5(S) = 9); and (iii) the exact infinite-volume
4D Abelian softening coeﬀicient cD4
Ab(N) =
11
64N (exact ratio 11
8 over Dashen–Gross Z4).


INFINITE-VOLUME 4D D4 LAPLACIAN, OPTICAL GAP, AND ABELIAN SOFTENING
7
We emphasize honestly that these results are exact perturbative/spectral theorems for the
infinite-volume 4D D4 quadratic and 1-loop Abelian background-field sectors, rather than a non-
perturbative construction of the 4D continuum Yang–Mills measure or proof of the mass gap: the
full non-Abelian O(N) Λ-parameter constant cD4
NA requires the 4D charged-root Hofstadter determi-
nant across the Brillouin zone, and non-perturbative intermediate-coupling confinement lies beyond
1-loop perturbation theory.
References
1. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2963.
2.
, Average plaquette of SU(2) gauge theory on a body-centered hypercubic lattice, Physical Review Letters 52
(1984), no. 6, 403–406.
3. Roger Dashen and David J. Gross, Relationship between lattice and continuum definitions of the gauge-theory
coupling, Physical Review D 23 (1981), no. 10, 2340–2348.
4. Martin Lüscher and Peter Weisz, Background field technique and renormalization in lattice gauge theory, Nuclear
Physics B 452 (1995), no. 1–2, 213–233.
5. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
6. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science

