# The Exact Krein-Dirichlet-to-Neumann Law for Critical Braess Transitions in Quantum Graphs, Cubic Tangent Scaling, and Universal Multiplicity-2 Collapse

**Author:** Lluis Eriksson (ORCID: 0009-0006-7494-9040)

**Canonical Source of Truth:** `paper.pdf` (17 pages)

**Verification Repository:** https://github.com/lluiseriksson/quantum-graph-braess (`v1.0.2`)

---

THE EXACT KREIN–DIRICHLET-TO-NEUMANN LAW FOR CRITICAL
BRAESS TRANSITIONS IN QUANTUM GRAPHS, CUBIC TANGENT
SCALING, AND UNIVERSAL MULTIPLICITY-2 COLLAPSE
LLUIS ERIKSSON
Abstract. Attaching a new edge eℓof length ℓ> 0 between two points u, v of a compact
connected metric graph Γ equipped with the Neumann–Kirchhoff Laplacian −∆Γ creates a fun-
damental competition between additional connectivity (which tends to raise the spectral gap λ1)
and additional mass/length (which tends to lower λ1). When does adding eℓstrictly lower the
first non-zero eigenvalue—the spectral Braess paradox λ1(Γ ∪u,v eℓ) < λ1(Γ)—and what is the
exact critical length ℓ∗(u, v) separating spectral-gap improvement from Braess degradation?
We establish a complete, closed-form analytical theory resolving both questions across ar-
bitrary compact metric graphs.
First, via a mean-zero k-harmonic extension and a comple-
mentary high-length cosine trial function, we prove an exact universal Rayleigh deficit formula
Qk(ℓ) = k
2
[
D2 cot( kℓ
2 ) −S2
kL tan(kℓ/2)
kL+2 tan(kℓ/2)
]
(k =
√
λ1(Γ), D = ψ1(u) −ψ1(v), S = ψ1(u) + ψ1(v)),
yielding a universal upper bound ℓ∗(u, v) ≤ℓvar(u, v) ≤π/k, proving universal strict collapse
for all ℓ> π/k whenever (ψ1(u), ψ1(v)) ̸= (0, 0), and establishing the zero-length equipoten-
tial/loop Braess paradox: whenever ψ1(u) = ψ1(v) ̸= 0 (including any self-loop off the nodal
set), λ1(Γ ∪eℓ) < λ1(Γ) for every ℓ> 0. Second, whenever λ1(Γ) = k2 is simple and u ̸= v is
a non-nodal pair (i.e., (ψ1(u), ψ1(v)) ̸= (0, 0)), we combine Krein–Birman–Schwinger resolvent
reduction, edge-lengthening monotonicity, and the Hadamard derivative to prove that the ex-
act critical length ℓ∗(u, v) ∈[0, π/k] is determined uniquely by the universal quadratic law in
t = tan(kℓ∗/2):
S2
2 t2+kQM t−D2
2
= 0,
QM := (p⊥)⊤MΓ(k2)p⊥= −D2
k2L+
∑
j≥2
(ψj(u)ψ1(v) −ψj(v)ψ1(u))2
λj −k2
,
where MΓ(k2) = (G′
Γ(x, y; k2))x,y∈{u,v} is the reduced Green’s matrix at λ1. This proves that
ℓvar(u, v) is literally the zero-mode truncation of the exact Krein law, that higher-mode relax-
ation universally lowers ℓ∗(u, v) ≤ℓvar(u, v), and that anti-equipotential pairs (S = 0, D ̸= 0)
undergo a sharp sign transition in QM: ℓ∗= π/k when QM ≤0, whereas QM > 0 (realized
on asymmetric 3-stars) triggers a finite Braess transition strictly below π/k. Third, we prove
the Universal Multiplicity-≥2 Collapse Theorem: whenever dim Eλ1(Γ) ≥2 (circles, equilat-
eral stars, pumpkins, equilateral complete graphs), λ1(Γ ∪u,v eℓ) ≤λ1(Γ) for every u, v ∈Γ
and every ℓ> 0.
Fourth, on the interval [0, L] we evaluate MΓ(k2) in closed form, obtain-
ing kQM =
2
L sin( π(v−u)
L
) cos( πu
L ) cos( πv
L ), the exact cubic tangent law tan( πℓ∗(0,a)
2L
) = tan3( πa
2L)
(with duality ℓ∗(0, a) + ℓ∗(0, L −a) = L), the midpoint law ℓ∗(u, L −u) = L, and the short-chord
limit ℓ∗(u, u + h)/h →
1
2(
√
1 + 4 tan2(πu/L) −1), revealing a magic tetrahedral detour angle
ucrit/L = 1
π arctan(
√
2) =
1
2π arccos(−1/3) ≈0.304087 beyond which even detour chords strictly
longer than the geodesic distance improve the spectral gap.
1. Introduction
On a finite combinatorial graph, adding an edge can never decrease the algebraic connectivity
(Fiedler value) of the combinatorial Laplacian L = D −A: the quadratic form P
{i,j}∈E(fi −fj)2
2020 Mathematics Subject Classification. Primary 34B45, 81Q35; Secondary 35P15, 47A10, 05C50.
Key words and phrases. quantum graphs, metric graphs, spectral gap, Braess paradox, Krein resolvent formula,
Dirichlet-to-Neumann map, reduced Green’s function, eigenvalue multiplicity.
ORCID: 0009-0006-7494-9040. Reproducible verification suite, 50-digit mpmath checks, pytest suite, and vector
figure scripts archived at https://github.com/lluiseriksson/quantum-graph-braess (release tag v1.0.2).
1
AIRR.SCIENCE  ·  ARR-2026-7D5YR05Q258F7R6D v1  [Mathematics]  28 Nov 2026


2
LLUIS ERIKSSON
increases monotonically while the vertex mass ∥f∥2
2 remains unchanged. On a metric (quantum)
graph Γ equipped with the standard Neumann–Kirchhoff Laplacian −∆Γ [3, 7], the physics is
fundamentally richer. Every edge e carries one-dimensional Lebesgue measure of length ℓe > 0;
attaching a new edge eℓof length ℓbetween two points u, v ∈Γ simultaneously adds kinetic energy
R
eℓ|f′|2 and adds L2-mass
R
eℓ|f|2. As a result, adding an edge can counterintuitively lower the
first non-zero eigenvalue (spectral gap) λ1(Γ)—a spectral manifestation of the Braess paradox in
quantum networks, diffusive transport, and elastic frames [6, 1, 8, 2].
Despite intensive study of spectral surgery and isoperimetric bounds on quantum graphs [4,
6, 2, 7], three fundamental quantitative questions concerning edge-attachment Braess transitions
have remained open:
(1) Exact Critical Length Formula: For an arbitrary compact connected metric graph Γ and
arbitrary attachment points u, v ∈Γ, is there a closed-form algebraic law determining the
exact critical edge length ℓ∗(u, v) separating spectral-gap improvement (λ1(Γ ∪u,v eℓ) >
λ1(Γ)) from Braess degradation (λ1(Γ ∪u,v eℓ) < λ1(Γ))?
(2) Role of Higher Eigenmodes and Anti-Equipotential Pairs: If ψ1(u) = −ψ1(v) ̸= 0 (max-
imally opposite first eigenfunction values), classical intuition suggests the added edge
should help up to the half-wavelength ℓ= π/k1. Can higher-mode relaxation break this
threshold and induce a Braess paradox strictly below π/k1?
(3) Multiplicity Obstruction and Exact Interval Geometry: What happens universally when
λ1(Γ) is degenerate (dim Eλ1(Γ) ≥2), and what is the exact closed-form phase boundary
ℓ∗(u, v) on the fundamental benchmark Γ = [0, L]?
Setup and Notation. Let Γ = (V, E, {ℓe}e∈E) be a compact connected finite metric graph of
total length L := |Γ| = P
e∈E ℓe > 0. Throughout the paper, all function spaces L2(Γ) = L2(Γ; R)
and H1(Γ) = H1(Γ; R) are real-valued:
H1(Γ) consists of continuous real-valued functions
f ∈C(Γ; R) whose restriction to each edge e ∼= [0, ℓe] lies in H1(0, ℓe; R). The Neumann–Kirchhoff
Laplacian −∆Γ is the self-adjoint operator on L2(Γ) associated with the closed symmetric qua-
dratic form
EΓ(f) :=
Z
Γ
|f′(x)|2 dx,
dom(EΓ) = H1(Γ).
Its domain consists of f ∈H1(Γ) that are edgewise H2 and satisfy the Kirchhoff current-
conservation condition P
e∼w ∂ef(w) = 0 at every vertex w ∈V (where ∂ef(w) denotes the
derivative directed into e from w). Its discrete spectrum is
0 = λ0(Γ) < λ1(Γ) ≤λ2(Γ) ≤· · · →∞,
with a real-valued L2(Γ)-orthonormal eigenbasis {ψj}∞
j=0 (ψ0 ≡L−1/2). We write k :=
p
λ1(Γ) >
0 and Eλ1(Γ) := ker(−∆Γ −λ1(Γ)). Given any two points u, v ∈Γ (which may be interior points
of edges; inserting dummy degree-2 vertices at u and v leaves H1(Γ) and −∆Γ unchanged) and
any ℓ> 0, we denote by Γℓ:= Γ∪u,v eℓthe compact connected metric graph obtained by attaching
a new edge eℓ∼= [0, ℓ] with endpoint 0 identified to u and endpoint ℓidentified to v (forming a
self-loop if u = v).
Overview of Main Results.
• Universal Variational Formula, Equipotential Paradox, and High-Length Col-
lapse (Theorem 2.1).
For any eigenfunction ψ1 ∈Eλ1(Γ) (∥ψ1∥L2(Γ) = 1), setting
D := ψ1(u) −ψ1(v) and S := ψ1(u) + ψ1(v), the mean-zero k-harmonic extension on Γℓ
(ℓ∈(0, π/k)) yields the exact Rayleigh deficit
Qk(ℓ) = k
2

D2 cot
kℓ
2

−S2
kL tan(kℓ/2)
kL + 2 tan(kℓ/2)

,


EXACT KREIN–DTN LAW FOR CRITICAL BRAESS TRANSITIONS IN QUANTUM GRAPHS
3
implying whenever (ψ1(u), ψ1(v)) ̸= (0, 0) that λ1(Γℓ) < λ1(Γ) for every ℓ∈(ℓvar(u, v), π/k),
where ℓvar(u, v) =
2
k arctan
  |D|(|D|+√
D2+(kL)2S2)
kL S2

for D ̸= 0, S ̸= 0 (with ℓvar = 0 if
D = 0, S ̸= 0 and ℓvar = π/k if S = 0, D ̸= 0). In particular, whenever ψ1(u) = ψ1(v) ̸= 0
(equipotential pair or non-nodal self-loop), λ1(Γℓ) < λ1(Γ) for every ℓ> 0. A complemen-
tary cosine trial function proves λ1(Γℓ) < λ1(Γ) universally for every ℓ> π/k whenever
(ψ1(u), ψ1(v)) ̸= (0, 0).
• Exact Krein–Dirichlet-to-Neumann Law (Theorem 3.2). Whenever λ1(Γ) = k2 is
simple and u ̸= v with (ψ1(u), ψ1(v)) ̸= (0, 0), combining edge-lengthening monotonicity,
Cauchy interlacing, and Krein resolvent reduction shows that ℓ7→λ1(Γℓ) crosses λ1(Γ)
at a unique sharp threshold ℓ∗(u, v) ∈[0, π/k] governed by the universal quadratic in
t = tan(kℓ∗/2):
S2
2 t2 + kQM t −D2
2
= 0,
QM := (p⊥)⊤MΓ(k2)p⊥,
where p⊥= (ψ1(v), −ψ1(u))⊤and MΓ(k2) is the 2 × 2 reduced Green’s matrix at k2. The
spectral expansion QM = −D2
k2L + P
j≥2
(ψj(u)ψ1(v)−ψj(v)ψ1(u))2
λj−k2
proves ℓ∗(u, v) ≤ℓvar(u, v)
universally and uncovers a sharp sign transition for anti-equipotential pairs (S = 0, D ̸= 0):
ℓ∗= π/k when QM ≤0, whereas QM > 0 yields ℓ∗=
2
k arctan(
D2
2kQM ) < π
k (realized
explicitly on the asymmetric 3-star (1.0, 0.7, 0.35)).
• Universal Multiplicity-≥2 Collapse (Theorem 4.1). Whenever dim Eλ1(Γ) ≥2,
λ1(Γℓ) ≤λ1(Γ) holds for every u, v ∈Γ and every ℓ> 0, with strict inequality for all ℓ> 0
whenever ∃ψ ∈Eλ1(Γ) with ψ(u) = ψ(v) ̸= 0.
• Exact Interval Laws and Magic Tetrahedral Detour Angle (Theorem 5.1). On
Γ = [0, L], we prove kQM(u, v) =
2
L sin( π(v−u)
L
) cos( πu
L ) cos( πv
L ), giving the exact cubic
tangent law tan( πℓ∗(0,a)
2L
) = tan3( πa
2L) (with duality ℓ∗(0, a) + ℓ∗(0, L −a) = L and cubic
small-a scaling
π2
4L2 a3), the midpoint law ℓ∗(u, L −u) = L, and the short-chord limit
ℓ∗(u, u + h)/h →1
2(
p
1 + 4 tan2(πu/L) −1) (u ∈(0, L/2)), which crosses 1 at the magic
tetrahedral angle ucrit/L = 1
π arctan(
√
2) =
1
2π arccos(−1/3) ≈0.304087.
2. Universal Variational Formula, Equipotential Paradox, and High-Length
Collapse
We first construct two explicit mean-zero trial functions in H1(Γℓ) requiring no knowledge of
higher eigenmodes ψj (j ≥2): a k-harmonic extension valid on (0, π/k) and a cosine interpolation
valid on (0, ∞).
Theorem 2.1 (Universal variational Braess bound, equipotential paradox, and high-length col-
lapse). Let Γ be a compact connected metric graph of total length L > 0 with first non-zero
eigenvalue λ1(Γ) = k2 > 0, let ψ1 ∈Eλ1(Γ) satisfy ∥ψ1∥L2(Γ) = 1, and let u, v ∈Γ (possibly
u = v). Set D := ψ1(u) −ψ1(v) and S := ψ1(u) + ψ1(v).
(a) Mean-zero k-harmonic Rayleigh deficit. For every ℓ∈(0, π/k), there exists a non-zero
mean-zero function fℓ∈H1(Γℓ) (
R
Γℓfℓ= 0) satisfying
Qk(ℓ) :=
Z
Γℓ
|f′
ℓ|2 dx −k2
Z
Γℓ
|fℓ|2 dx = k
2

D2 cot
kℓ
2

−S2
kL tan(kℓ/2)
kL + 2 tan(kℓ/2)

.
(1)


4
LLUIS ERIKSSON
Consequently, whenever (ψ1(u), ψ1(v)) ̸= (0, 0), we have λ1(Γℓ) < λ1(Γ) for every ℓ∈
(ℓvar(u, v), π/k), where
ℓvar(u, v) :=











0,
D = 0, S ̸= 0,
2
k arctan
 
|D|
 |D| +
p
D2 + (kL)2S2
kL S2
!
,
D ̸= 0, S ̸= 0,
π
k ,
S = 0, D ̸= 0.
(2)
(b) High-length cosine deficit and universal collapse for ℓ> π/k. For every ℓ> 0, there exists
a non-zero mean-zero function fhi
ℓ∈H1(Γℓ) satisfying
Qhi
k (ℓ) :=
Z
Γℓ
|(fhi
ℓ)′|2 dx −k2
Z
Γℓ
|fhi
ℓ|2 dx = D2
8ℓ
 π2 −k2ℓ2
−
k2Lℓ
4(L + ℓ) S2.
(3)
In particular, whenever (ψ1(u), ψ1(v)) ̸= (0, 0):
• λ1(Γℓ) < λ1(Γ) strictly for every ℓ> π/k;
• if S ̸= 0, then λ1(Γℓ) < λ1(Γ) strictly for every ℓ≥π/k;
• (Zero-length equipotential and loop Braess paradox) if ψ1(u) = ψ1(v) ̸= 0 (including
any self-loop u = v with ψ1(u) ̸= 0), then λ1(Γℓ) < λ1(Γ) strictly for every ℓ> 0.
Proof. Proof of (a). Fix ℓ∈(0, π/k), so cos(kℓ/2) > 0 and sin(kℓ/2) > 0, and let c ∈R be
a constant to be chosen shortly. Define fℓ∈H1(Γℓ) by fℓ(x) := ψ1(x) −c for x ∈Γ, and on
eℓ∼= [0, ℓ] by the unique solution of −g′′ = k2g matching the boundary values g(0) = ψ1(u) −c
and g(ℓ) = ψ1(v) −c:
g(s) := S −2c
2
cos
 k(s −ℓ/2)

cos(kℓ/2)
−D
2
sin
 k(s −ℓ/2)

sin(kℓ/2)
,
s ∈[0, ℓ].
(4)
Indeed, at s = 0 we obtain g(0) = S−2c
2
+ D
2 = ψ1(u)−c, and at s = ℓwe obtain g(ℓ) = S−2c
2
−D
2 =
ψ1(v) −c, so fℓ∈H1(Γℓ) (including when u = v, where D = 0 and g(0) = g(ℓ) = ψ1(u) −c).
Because
R
Γ ψ1 = 0 and the sin term in (4) is odd about s = ℓ/2, the total integral of fℓis
Z
Γℓ
fℓdx = −cL +
Z ℓ
0
g(s) ds = −cL + S −2c
k
tan
kℓ
2

.
Choosing
c :=
S tan(kℓ/2)
kL + 2 tan(kℓ/2)
(whose denominator is strictly positive since tan(kℓ/2) > 0) enforces
R
Γℓfℓ= 0 and yields S−2c =
kLS
kL+2 tan(kℓ/2). Moreover, ∥fℓ∥2
L2(Γℓ) ≥∥ψ1 −c∥2
L2(Γ) = 1 + c2L ≥1 > 0, so fℓ̸≡0.
On Γ, since
R
Γ |ψ′
1|2 = k2 R
Γ ψ2
1 = k2 and
R
Γ ψ1 = 0, we have
R
Γ(|f′
ℓ|2 −k2f2
ℓ) = −k2c2L. On eℓ,
since −g′′ = k2g, integration by parts gives
Z ℓ
0
 |g′|2 −k2g2
ds = g(ℓ)g′(ℓ) −g(0)g′(0).
Differentiating (4) gives g′(ℓ) = −k(S−2c)
2
tan( kℓ
2 ) −kD
2 cot( kℓ
2 ) and g′(0) = + k(S−2c)
2
tan( kℓ
2 ) −
kD
2 cot( kℓ
2 ), whence
g(ℓ)g′(ℓ) −g(0)g′(0) = k
2

D2 cot
kℓ
2

−(S −2c)2 tan
kℓ
2

.


EXACT KREIN–DTN LAW FOR CRITICAL BRAESS TRANSITIONS IN QUANTUM GRAPHS
5
Summing the contributions from Γ and eℓwith t := tan(kℓ/2) > 0:
Qk(ℓ) = k
2D2 cot
kℓ
2

−k
2(S −2c)2t −k2Lc2
= k
2D2 cot
kℓ
2

−
kS2t
2(kL + 2t)2
h
(kL)2 + 2kLt
i
= k
2

D2 cot
kℓ
2

−S2
kLt
kL + 2t

,
proving (1). By the Rayleigh–Ritz principle on 1⊥∩H1(Γℓ), λ1(Γℓ) −k2 ≤Qk(ℓ)/∥fℓ∥2
L2(Γℓ), so
Qk(ℓ) < 0 implies λ1(Γℓ) < k2 = λ1(Γ). Writing Qk(ℓ) = −
k
t(kL+2t)
  kLS2
2
t2 −D2t −kLD2
2

, we see
that Qk(ℓ) < 0 for t > 0 iff kLS2
2
t2 −D2t −kLD2
2
> 0: when D = 0, S ̸= 0 this holds for all t > 0;
when D ̸= 0, S ̸= 0 it holds for all t > tvar := |D|(|D|+√
D2+(kL)2S2)
kLS2
, i.e., ℓ∈(ℓvar(u, v), π/k).
Proof of (b). For any ℓ> 0, set chi :=
Sℓ
2(L+ℓ) and define fhi
ℓ∈H1(Γℓ) by fhi
ℓ(x) := ψ1(x) −chi
on Γ and
h(s) := D
2 cos
πs
ℓ

+ S
2 −chi,
s ∈[0, ℓ],
on eℓ.
Then h(0) = ψ1(u) −chi, h(ℓ) = ψ1(v) −chi,
R
Γℓfhi
ℓ
= −chiL + ( S
2 −chi)ℓ= 0, and
∥fhi
ℓ∥2
L2(Γℓ) ≥1 + c2
hiL > 0. Since
R ℓ
0 cos(πs/ℓ) ds = 0 and
R ℓ
0 cos2(πs/ℓ) ds =
R ℓ
0 sin2(πs/ℓ) ds =
ℓ/2, we compute directly:
Qhi
k (ℓ) = −k2c2
hiL + D2
4
π2
ℓ2 −k2
 ℓ
2 −k2ℓ
S
2 −chi
2
= D2
8ℓ(π2 −k2ℓ2) −
k2Lℓ
4(L + ℓ) S2,
proving (3). If (ψ1(u), ψ1(v)) ̸= (0, 0), then D2 + S2 = 2(ψ1(u)2 + ψ1(v)2) > 0: for ℓ> π/k, both
terms in (3) are non-positive and at least one is strictly negative, so Qhi
k (ℓ) < 0 and λ1(Γℓ) < λ1(Γ).
For S ̸= 0, Qhi
k (π/k) < 0 as well. Finally, if D = 0 and S ̸= 0, Part (a) gives λ1(Γℓ) < λ1(Γ) on
(0, π/k) while (3) gives Qhi
k (ℓ) < 0 on [π/k, ∞), covering all ℓ> 0.
□
3. Exact Krein–Dirichlet-to-Neumann Law for Simple λ1
To upgrade the variational upper bound ℓvar(u, v) into an exact formula for the critical length
ℓ∗(u, v), we first collect three structural properties of the eigenvalue curve ℓ7→λ1(Γℓ) in a self-
contained lemma.
Lemma 3.1 (Edge-lengthening monotonicity, Cauchy interlacing, and Hadamard derivative). Let
Γ be a compact connected metric graph with λ1(Γ) = k2 > 0, and let Γℓ= Γ ∪u,v eℓfor ℓ> 0.
(a) Monotonicity in ℓ. For every j ≥1, the map ℓ7→λj(Γℓ) is continuous and monotonically
non-increasing on (0, ∞).
(b) Cauchy interlacing on (0, π/k).
If λ1(Γ) = k2 is simple, then λ2(Γℓ) ≥k2 for every
ℓ∈(0, π/k).
(c) Hadamard derivative. If λ(ℓ0) is a simple positive eigenvalue of −∆Γℓ0 with normalized
eigenfunction F = (f, g) (f = F|Γ, g = F|eℓ0), then λ(ℓ) is real-analytic in a neighborhood
of ℓ0 with derivative
λ′(ℓ0) = −1
ℓ0
Z ℓ0
0
 |g′(s)|2 + λ(ℓ0)|g(s)|2
ds = −
 |g′(s)|2 + λ(ℓ0)|g(s)|2
eℓ0
≤0,
(5)
where the energy density |g′(s)|2 +λ(ℓ0)|g(s)|2 is constant along eℓ0, and λ′(ℓ0) < 0 strictly
whenever g ̸≡0.


6
LLUIS ERIKSSON
Proof. Proof of (a). Fix 0 < ℓ< ℓ′. Rescaling eℓ∼= [0, ℓ] linearly onto eℓ′ ∼= [0, ℓ′] via s 7→(ℓ′/ℓ)s
defines a linear pullback isomorphism T : H1(Γℓ) →H1(Γℓ′) mapping F = (f, g) to TF = (f, ˜g)
with ˜g(y) := g((ℓ/ℓ′)y). For every non-zero F ∈H1(Γℓ),
ℓ
ℓ′
Z
Γℓ
|F ′|2 ≤
Z
Γℓ′
|(TF)′|2 =
Z
Γ
|f′|2 + ℓ
ℓ′
Z ℓ
0
|g′|2 ≤
Z
Γℓ
|F ′|2,
and
Z
Γℓ
|F|2 ≤
Z
Γℓ′
|TF|2 =
Z
Γ
|f|2 + ℓ′
ℓ
Z ℓ
0
|g|2 ≤ℓ′
ℓ
Z
Γℓ
|F|2.
Hence the Rayleigh quotient satisfies
 ℓ
ℓ′
2
EΓℓ(F)
∥F∥2
L2(Γℓ)
≤
EΓℓ′(TF)
∥TF∥2
L2(Γℓ′)
≤
EΓℓ(F)
∥F∥2
L2(Γℓ)
for every non-zero F ∈H1(Γℓ). Applying the Courant–Fischer min-max characterization over
(j + 1)-dimensional subspaces of H1(Γℓ) immediately yields
 ℓ
ℓ′
2
λj(Γℓ) ≤λj(Γℓ′) ≤λj(Γℓ)
(0 < ℓ< ℓ′),
which simultaneously proves that ℓ7→λj(Γℓ) is monotonically non-increasing and continuous on
(0, ∞) for every j ≥1.
Proof of (b). Detaching eℓat u and v yields the disconnected graph Γ ⊔eℓwith form domain
H1(Γ)⊕H1(eℓ), whose Neumann spectrum is the multiset union σ(−∆Γ)∪{0, (π/ℓ)2, (2π/ℓ)2, . . . }.
Because ℓ< π/k and λ1(Γ) = k2 is simple, the three lowest eigenvalues of −∆Γ⊔eℓare λ0 = 0,
λ1 = 0, and λ2 = k2. Re-attaching eℓrestricts the form domain to the closed subspace {F ∈
H1(Γ)⊕H1(eℓ) : g(0) = f(u), g(ℓ) = f(v)}, which increases every eigenvalue by Courant–Fischer:
λj(Γℓ) ≥λj(Γ ⊔eℓ) for all j ≥0. Taking j = 2 gives λ2(Γℓ) ≥k2.
Proof of (c). Pull back eℓto [0, 1] via y = s/ℓand work on the fixed Hilbert space H :=
L2(Γ) ⊕L2(0, 1) equipped with its standard ℓ-independent inner product ⟨(f1, G1), (f2, G2)⟩H :=
⟨f1, f2⟩L2(Γ) + ⟨G1, G2⟩L2(0,1). Define the bounded positive self-adjoint multiplication operator
Jℓ(f, G) := (f, ℓG) on H, and let Bℓ≥0 be the self-adjoint operator on H associated with the
closed symmetric quadratic form qℓ(f, G) :=
R
Γ |f′|2 + ℓ−1 R 1
0 |G′|2 on the ℓ-independent domain
D0 := {(f, G) ∈H1(Γ) ⊕H1(0, 1) : G(0) = f(u), G(1) = f(v)}. Under the unitary isomorphism
Uℓ: L2(Γℓ) →H given by Uℓ(f, g) := (f,
√
ℓg(ℓ·)), the resolvent (−∆Γℓ+ I)−1 is unitarily
equivalent to the compact self-adjoint operator
R(ℓ) := J1/2
ℓ
(Bℓ+ Jℓ)−1J1/2
ℓ
on H. Because D0 is independent of ℓand ℓ7→qℓ(h)+⟨h, Jℓh⟩H is analytic and uniformly sectorial
for ℓin a complex neighborhood of ℓ0 > 0, Bℓ+ Jℓis a holomorphic family of type (B) on H
with bounded inverse [5, Chapter VII]; since ℓ7→J1/2
ℓ
is also norm-analytic near ℓ0, R(ℓ) is a
norm-analytic family of compact self-adjoint operators on H. By Kato’s perturbation theory for
simple eigenvalues [5], the simple eigenvalue (λ(ℓ) + 1)−1 of R(ℓ) (hence λ(ℓ)) and a normalized
eigenvector eF(ℓ) of R(ℓ) depend real-analytically on ℓnear ℓ0, and hence F(ℓ) := J−1/2
ℓ
eF(ℓ) =
(f(ℓ), G(ℓ)) ∈D0 satisfies ⟨F(ℓ), JℓF(ℓ)⟩H = 1 and varies analytically in D0 (since F(ℓ) = (Bℓ+
Jℓ)−1J1/2
ℓ
(λ(ℓ) + 1) eF(ℓ)).
Differentiating qℓ(F(ℓ)) = λ(ℓ)⟨F(ℓ), JℓF(ℓ)⟩H at ℓ0 and using the
stationarity identity qℓ0(F ′(ℓ0), F(ℓ0)) = λ(ℓ0)⟨F ′(ℓ0), Jℓ0F(ℓ0)⟩H yields
λ′(ℓ0) = −1
ℓ2
0
Z 1
0
|G′(y)|2 dy −λ(ℓ0)
Z 1
0
|G(y)|2 dy = −1
ℓ0
Z ℓ0
0
 |g′(s)|2 + λ(ℓ0)|g(s)|2
ds.


EXACT KREIN–DTN LAW FOR CRITICAL BRAESS TRANSITIONS IN QUANTUM GRAPHS
7
Since −g′′ = λ(ℓ0)g on [0, ℓ0],
d
ds(|g′|2 + λ(ℓ0)|g|2) = 2g′(g′′ + λ(ℓ0)g) = 0, so the integrand is
constant along eℓ0 and strictly positive whenever g ̸≡0.
□
We now introduce the reduced Green’s matrix of Γ at the simple eigenvalue λ1(Γ) = k2. For
any x, y ∈Γ, the reduced Green’s function at λ1 = k2 is the absolutely and uniformly convergent
spectral series
G′
Γ(x, y; k2) :=
X
j̸=1
ψj(x)ψj(y)
λj −k2
= −1
k2L +
X
j≥2
ψj(x)ψj(y)
λj −k2
,
(6)
which is continuous on Γ×Γ (by Weyl’s law λj ≍j2 and uniform boundedness of ∥ψj∥∞on compact
metric graphs [3]) and equals the integral kernel of the reduced resolvent (−∆Γ −k2)−1Pψ⊥
1 on
L2(Γ).
For any two points u, v ∈Γ, define the symmetric 2 × 2 reduced Green’s matrix, the
eigenfunction evaluation vector p, its orthogonal complement p⊥, and the Krein spectral-relaxation
invariant QM:
MΓ(k2) :=

G′
Γ(u, u; k2)
G′
Γ(u, v; k2)
G′
Γ(v, u; k2)
G′
Γ(v, v; k2)

,
p :=

ψ1(u)
ψ1(v)

,
p⊥:=

ψ1(v)
−ψ1(u)

,
QM := (p⊥)⊤MΓ(k2)p⊥.
(7)
From (6) and ψ0 ≡L−1/2, QM admits the exact spectral decomposition
QM = −D2
k2L +
X
j≥2
 ψj(u)ψ1(v) −ψj(v)ψ1(u)
2
λj −k2
≥−D2
k2L,
(8)
since λj > k2 for all j ≥2. Let Λk(ℓ) denote the symmetric 2 × 2 Dirichlet-to-Neumann (DtN)
matrix of the single edge eℓat wavenumber k ∈(0, π/ℓ):
Λk(ℓ) := k

cot(kℓ)
−csc(kℓ)
−csc(kℓ)
cot(kℓ)

.
(9)
Theorem 3.2 (Exact Krein–Dirichlet-to-Neumann law for critical Braess transitions). Let Γ be a
compact connected metric graph of total length L > 0 whose first non-zero eigenvalue λ1(Γ) = k2 >
0 is simple with normalized eigenfunction ψ1. Let u, v ∈Γ with u ̸= v, and set D := ψ1(u)−ψ1(v),
S := ψ1(u) + ψ1(v), and QM := (p⊥)⊤MΓ(k2)p⊥.
(a) Non-nodal exact critical length law. Suppose p = (ψ1(u), ψ1(v))⊤̸= (0, 0). Then there
exists a unique critical length ℓ∗(u, v) ∈[0, π/k] separating strict spectral-gap improvement
from strict Braess degradation:
λ1(Γℓ) > λ1(Γ) ∀ℓ∈(0, ℓ∗),
λ1(Γℓ∗) = λ1(Γ) (if ℓ∗> 0),
λ1(Γℓ) < λ1(Γ) ∀ℓ> ℓ∗.
Specifically, setting t∗:= tan(kℓ∗/2) ∈[0, ∞]:
(i) Generic regime (D ̸= 0, S ̸= 0): t∗∈(0, ∞) is the unique positive root of the universal
Krein quadratic
S2
2 t2 + kQM t −D2
2
= 0,
(10)
giving the exact closed form
ℓ∗(u, v) = 2
k arctan
 
−kQM +
p
(kQM)2 + S2D2
S2
!
∈

0, π
k

.
(11)


8
LLUIS ERIKSSON
(ii) Anti-equipotential sign transition (S = 0, D ̸= 0, i.e., ψ1(u) = −ψ1(v) ̸= 0):
ℓ∗(u, v) =







π
k ,
if QM ≤0,
2
k arctan

D2
2kQM

< π
k ,
if QM > 0.
(12)
(iii) Equipotential regime (D = 0, S ̸= 0, i.e., ψ1(u) = ψ1(v) ̸= 0): ℓ∗(u, v) = 0 (and the
same holds for a non-nodal self-loop u = v by Theorem 2.1(b)).
(b) Higher-mode relaxation inequality. In every non-nodal case, ℓ∗(u, v) ≤ℓvar(u, v), with
strict inequality ℓ∗(u, v) < ℓvar(u, v) whenever D ̸= 0, S ̸= 0 (or S = 0, D ̸= 0, QM > 0),
and equality if and only if either D = 0 or (S = 0 and QM ≤0). In particular, the
variational bound (2) is the exact zero-mode (j = 0) truncation of (10).
(c) Nodal plateau (ψ1(u) = ψ1(v) = 0). If both attachment points lie on the nodal set of ψ1,
then λ1(Γℓ) ≤λ1(Γ) for all ℓ> 0, with λ1(Γℓ) = λ1(Γ) on a non-empty nodal plateau
(0, ℓnod] (ℓnod > 0) and λ1(Γℓ) < λ1(Γ) for all ℓ> 2π/k; on (0, π/k), λ1(Γℓ) drops strictly
below k2 at the smallest root (if any) of det(I2 + MΓ(k2)Λk(ℓ)) = 0.
Proof. Step 1: Exact Krein–Birman–Schwinger reduction at λ = k2 for ℓ∈(0, π/k). Fix ℓ∈
(0, π/k) and suppose F = (f, g) ∈dom(−∆Γℓ) \ {0} satisfies −∆ΓℓF = k2F. On eℓ∼= [0, ℓ],
−g′′ = k2g with g(0) = f(u) and g(ℓ) = f(v). Because kℓ∈(0, π), sin(kℓ) ̸= 0, so g is uniquely
determined by fuv := (f(u), f(v))⊤via
g(s) = f(u)sin(k(ℓ−s))
sin(kℓ)
+ f(v)sin(ks)
sin(kℓ).
The derivatives of g directed into eℓfrom 0 and ℓare g′(0) = −k cot(kℓ)f(u) + k csc(kℓ)f(v) and
−g′(ℓ) = k csc(kℓ)f(u)−k cot(kℓ)f(v), so the outward normal derivative vector j := (−g′(0), g′(ℓ))⊤
on eℓ(which by Kirchhoff conservation equals the sum of inward derivatives entering Γ at u and
v) satisfies j = Λk(ℓ)fuv. By integration by parts on Γ, f ∈H1(Γ) satisfies the weak equation
Z
Γ
f′ϕ′ dx −k2
Z
Γ
fϕ dx = −ju ϕ(u) −jv ϕ(v)
∀ϕ ∈H1(Γ).
(13)
Decompose f = αψ1 + w with α = ⟨f, ψ1⟩L2(Γ) and w ⊥L2(Γ) ψ1. Testing (13) with ϕ = ψ1 gives
0 = −p⊤j. Testing (13) with ϕ = ψj (j ̸= 1) gives (λj −k2)⟨w, ψj⟩L2(Γ) = −(ψj(u)ju + ψj(v)jv),
whence by uniform convergence of (6),
w(x) = −G′
Γ(x, u; k2)ju −G′
Γ(x, v; k2)jv
∀x ∈Γ.
Evaluating f = αψ1 + w at u and v yields the exact finite-dimensional system
p⊤j = 0,
fuv = αp −MΓ(k2)j,
j = Λk(ℓ)fuv.
(14)
Conversely, any triple (α, fuv, j) solving (14) reconstructs f := αψ1−G′
Γ(·, u; k2)ju−G′
Γ(·, v; k2)jv ∈
H1(Γ) and g ∈H2(0, ℓ) satisfying (13) and continuity at u, v, hence an eigenfunction F = (f, g) ∈
dom(−∆Γℓ) at eigenvalue k2.
Step 2: Exact equivalence with (10) when p ̸= 0. Observe that Λk(ℓ) in (9) is orthogonally
diagonalized by e+ :=
1
√
2(1, 1)⊤and e−:=
1
√
2(1, −1)⊤: using cot(2θ) −csc(2θ) = −tan θ and
cot(2θ) + csc(2θ) = cot θ with t := tan(kℓ/2) ∈(0, ∞),
Λk(ℓ)e+ = (−kt) e+,
Λk(ℓ)e−=
k
t

e−.
(15)
In particular, both eigenvalues of Λk(ℓ) are non-zero for every ℓ∈(0, π/k), so Λk(ℓ) is invertible.
Assume now p ̸= 0. The condition p⊤j = 0 in R2 holds iff j = c p⊥for some c ∈R. If c = 0,
then j = 0 =⇒fuv = Λk(ℓ)−1j = 0 =⇒αp = 0 =⇒α = 0 =⇒F ≡0. Therefore every


EXACT KREIN–DTN LAW FOR CRITICAL BRAESS TRANSITIONS IN QUANTUM GRAPHS
9
non-trivial eigenfunction at k2 has c ̸= 0 (and hence j ̸= 0, so g ̸≡0). Substituting fuv = Λk(ℓ)−1j
into the second equation of (14) gives
 Λk(ℓ)−1 + MΓ(k2)

(c p⊥) = αp.
(16)
Taking the inner product of (16) with p⊥eliminates α (since (p⊥)⊤p = 0) and yields the necessary
condition (p⊥)⊤(Λk(ℓ)−1 + MΓ(k2))p⊥= 0. Conversely, whenever this scalar condition holds,
taking c = 1 and α := ∥p∥−2p⊤(Λk(ℓ)−1 + MΓ(k2))p⊥uniquely solves (16) (since {p, p⊥} is an
orthogonal basis of R2). Thus, for ℓ∈(0, π/k) and p ̸= 0:
k2 ∈σ(−∆Γℓ) ⇐⇒(p⊥)⊤ Λk(ℓ)−1 + MΓ(k2)

p⊥= 0,
and whenever this holds, k2 is a simple eigenvalue of −∆Γℓwhose eigenfunction satisfies g ̸≡0.
Now evaluate (p⊥)⊤Λk(ℓ)−1p⊥via (15).
Since e⊤
+p⊥=
ψ1(v)−ψ1(u)
√
2
= −D
√
2 and e⊤
−p⊥=
ψ1(v)+ψ1(u)
√
2
=
S
√
2, we obtain
(p⊥)⊤Λk(ℓ)−1p⊥= D2
2

−1
kt

+ S2
2
 t
k

=
1
kt
S2
2 t2 −D2
2

.
Adding QM = (p⊥)⊤MΓ(k2)p⊥and multiplying by kt > 0 proves that k2 ∈σ(−∆Γℓ) for ℓ∈
(0, π/k) if and only if t = tan(kℓ/2) ∈(0, ∞) satisfies (10):
φ(t) := S2
2 t2 + kQM t −D2
2
= 0.
Step 3: Identifying ℓ∗(u, v) across all three non-nodal regimes. Case (iii) (D = 0, S ̸= 0) is
already established in Theorem 2.1(b) (λ1(Γℓ) < k2 for all ℓ> 0, so ℓ∗= 0). Assume henceforth
D ̸= 0.
First, we show λ1(Γℓ) > k2 for all suﬀiciently small ℓ> 0. Let Γ/{u ∼v} be the metric
graph obtained by identifying u and v, whose form domain is H1
0 := {f ∈H1(Γ) : f(u) = f(v)}.
Because λ1(Γ) = k2 is simple and ψ1(u) −ψ1(v) = D ̸= 0, we have ψ1 /∈H1
0, so by compactness
of the embedding H1(Γ) ,→L2(Γ), λ1(Γ/{u ∼v}) = minf∈H1
0∩1⊥, ∥f∥2=1 EΓ(f) > k2. Suppose for
contradiction there existed a sequence ℓm →0+ with λ1(Γℓm) ≤k2, and let Fm = (fm, gm) be
normalized eigenfunctions (∥Fm∥L2(Γℓm) = 1,
R
Γℓm Fm = 0). Then
R
Γℓm |F ′
m|2 = λ1(Γℓm) ≤k2, so
by Cauchy–Schwarz
|fm(u) −fm(v)| = |gm(0) −gm(ℓm)| ≤
p
ℓm
Z ℓm
0
|g′
m|2
1/2
≤k
p
ℓm →0,
and ∥gm∥2
L2(eℓm) ≤ℓm∥gm∥2
∞= O(ℓm) →0 (since ∥fm∥H1(Γ) is uniformly bounded, H1(Γ) ,→
C(Γ) bounds |fm(u)|, and |gm(s)| ≤|fm(u)| + √ℓm∥g′
m∥L2(0,ℓm) = O(1)). Passing to a weakly
convergent subsequence fm ⇀f∞in H1(Γ) (strongly in C(Γ) and L2(Γ)) yields f∞∈H1
0,
∥f∞∥L2(Γ) = 1,
R
Γ f∞= 0, and EΓ(f∞) ≤lim inf EΓ(fm) ≤k2 < λ1(Γ/{u ∼v}), a contradiction.
Hence λ1(Γℓ) > k2 for all suﬀiciently small ℓ> 0.
Now apply Lemma 3.1(a)–(c):
• Subcase (i) (D ̸= 0, S ̸= 0): Since φ(0) = −D2/2 < 0 and φ(t) →+∞as t →∞,
φ has a unique positive root t∗= −kQM+√
(kQM)2+S2D2
S2
∈(0, ∞), giving a unique ℓ∗=
2
k arctan(t∗) ∈(0, π/k) where k2 ∈σ(−∆Γℓ).
Because λ1(Γℓ) > k2 for small ℓ> 0,
λ1(Γℓ) is continuous and non-increasing (Lemma 3.1(a)), and λ1(Γℓ) < k2 for ℓ≥π/k
(Theorem 2.1(b)), λ1(Γℓ) must cross k2 at ℓ∗. At ℓ∗, Step 2 showed k2 is simple with
g ̸≡0, so Lemma 3.1(c) gives λ′
1(ℓ∗) < 0 strictly. Combining with monotonicity gives
λ1(Γℓ) > k2 for ℓ∈(0, ℓ∗) and λ1(Γℓ) < k2 for all ℓ> ℓ∗.


10
LLUIS ERIKSSON
• Subcase (ii) (S = 0, D ̸= 0): Here φ(t) = kQMt −D2/2.
– If QM ≤0, then φ(t) ≤−D2/2 < 0 for all t > 0, so k2 /∈σ(−∆Γℓ) for any ℓ∈(0, π/k).
Since λ1(Γℓ) > k2 near 0+, continuity forces λ1(Γℓ) > k2 for all ℓ∈(0, π/k). At
ℓ= π/k, defining f = ψ1 on Γ and g(s) = D
2 cos(ks) on eπ/k gives g(0) = ψ1(u),
g(π/k) = ψ1(v) (since S = 0), g′(0) = g′(π/k) = 0, and −g′′ = k2g, so F = (f, g) is
an exact eigenfunction of −∆Γπ/k at k2; by continuity λ1(Γπ/k) = k2. For all ℓ> π/k,
Theorem 2.1(b) gives λ1(Γℓ) < k2. Hence ℓ∗= π/k.
– If QM > 0, then φ(t) = 0 has the unique positive root t∗= D2/(2kQM), giving a
unique ℓ∗= 2
k arctan(D2/(2kQM)) ∈(0, π/k) where k2 ∈σ(−∆Γℓ). Could k2 be
λ2(Γℓ∗) rather than λ1(Γℓ∗)? No: if λ1(Γℓ∗) < k2, then by continuity λ1(Γℓ) would
have crossed k2 at some ℓ1 ∈(0, ℓ∗), contradicting uniqueness of the root ℓ∗of φ on
(0, π/k). Hence λ1(Γℓ∗) = k2 (simple, with g ̸≡0 by Step 2), so Lemma 3.1(c) gives
λ′
1(ℓ∗) < 0 strictly, and monotonicity yields λ1(Γℓ) > k2 on (0, ℓ∗) and λ1(Γℓ) < k2
for all ℓ> ℓ∗.
Proof of (b). By (8), kQM ≥−D2
kL , with equality iff ψj(u)ψ1(v) = ψj(v)ψ1(u) for every j ≥2.
Because u ̸= v and p = (ψ1(u), ψ1(v))⊤̸= 0, this equality can never hold: if it did, then every
ψj (j ≥1) would satisfy ψ1(v)ψj(u) −ψ1(u)ψj(v) = 0, so by density of span{ψj : j ≥1} in
H1(Γ) ∩1⊥(which embeds continuously into C(Γ)), every mean-zero f ∈H1(Γ) would satisfy
ψ1(v)f(u) = ψ1(u)f(v), contradicting the existence of smooth bump functions in H1(Γ) ∩1⊥
separating u and v. Hence kQM > −D2
kL strictly. In (11), q 7→−q+√
q2+S2D2
S2
=
D2
q+√
q2+S2D2 is
strictly decreasing in q ∈R and evaluates at q = −D2
kL to tvar = |D|(|D|+√
D2+(kL)2S2)
kLS2
, proving
ℓ∗(u, v) < ℓvar(u, v) strictly whenever D ̸= 0, S ̸= 0 (while for S = 0, D ̸= 0, ℓvar = π/k, so
ℓ∗< ℓvar iff QM > 0, and for D = 0, ℓ∗= ℓvar = 0).
Proof of (c). When p = (0, 0)⊤, extending ψ1 by g ≡0 on eℓdefines an exact mean-zero
eigenfunction ˜ψ1 = (ψ1, 0) of −∆Γℓat eigenvalue k2 for every ℓ> 0, so k2 ∈σ(−∆Γℓ) and
λ1(Γℓ) ≤k2 for all ℓ> 0. On Γ/{u ∼v}, ψ1 ∈H1
0 remains the simple first non-zero eigenfunction
since λ2(Γ/{u ∼v}) ≥λ2(Γ) > k2 (by form-domain restriction). Suppose for contradiction there
existed a sequence ℓm →0+ along which either λ1(Γℓm) < k2 or dim Ek2(Γℓm) ≥2; in either case
there exists a normalized eigenfunction Fm = (fm, gm) of −∆Γℓm with eigenvalue µm ∈(0, k2] that
is L2(Γℓm)-orthogonal to both 1 and ˜ψ1 = (ψ1, 0) (taking Fm ∈Eλ1(Γℓm) when λ1(Γℓm) < k2, or
Fm ∈Ek2(Γℓm) ∩˜ψ⊥
1 when λ1(Γℓm) = λ2(Γℓm) = k2), which implies ⟨fm, ψ1⟩L2(Γ) = 0. Applying
the exact same compactness argument as in Step 3 yields a limit f∞∈H1
0 with ∥f∞∥L2(Γ) = 1,
R
Γ f∞= 0, ⟨f∞, ψ1⟩L2(Γ) = 0, and EΓ(f∞) ≤k2 < λ2(Γ/{u ∼v}), a contradiction.
Hence
λ1(Γℓ) = k2 < λ2(Γℓ) for all suﬀiciently small ℓ> 0, proving ℓnod > 0.
For ℓ> 2π/k, the function equal to sin(2πs/ℓ) on eℓand 0 on Γ is continuous, non-zero, and
mean-zero with Rayleigh quotient (2π/ℓ)2 < k2, proving λ1(Γℓ) < k2. Finally, for ℓ∈(0, π/k),
p = 0 turns (14) into (I2 + MΓ(k2)Λk(ℓ))fuv = 0 (with α free, corresponding to ˜ψ1); hence
dim Ek2(Γℓ) ≥2 iff det(I2 + MΓ(k2)Λk(ℓ)) = 0. Let ℓ0 ∈(0, π/k) be the smallest such root (if
one exists). On (0, ℓ0), k2 is a simple eigenvalue of −∆Γℓfor every ℓ. We claim λ1(Γℓ) = k2 for
all ℓ∈(0, ℓ0]: otherwise, setting ℓ1 := inf{ℓ∈(0, ℓ0) : λ1(Γℓ) < k2} ∈(0, ℓ0), for every ℓ∈(ℓ1, ℓ0)
we have λ1(Γℓ) < k2 ∈σ(−∆Γℓ) while λ2(Γℓ) ≥k2 (Lemma 3.1(b)), forcing λ2(Γℓ) = k2; letting
ℓ↓ℓ1 by continuity (Lemma 3.1(a)) gives λ1(Γℓ1) = λ2(Γℓ1) = k2, contradicting simplicity of k2 at
ℓ1 ∈(0, ℓ0). Conversely, at ℓ0 itself, choosing α = 0 and a non-zero fuv ∈ker(I2 + MΓ(k2)Λk(ℓ0))
produces an eigenfunction F0 = (f0, g0) of −∆Γℓ0 at eigenvalue k2 with
R
Γℓ0 F0 = 0 and fuv =
(g0(0), g0(ℓ0))⊤̸= 0; since −g′′
0 = k2g0 (k > 0) and g0 ̸≡0, g0 is non-constant, so
R ℓ0
0 |g′
0|2 > 0. For
any ℓ> ℓ0, let T : H1(Γℓ0) →H1(Γℓ) be the rescaling pullback of Lemma 3.1(a) and set Hℓ:=


EXACT KREIN–DTN LAW FOR CRITICAL BRAESS TRANSITIONS IN QUANTUM GRAPHS
11
T(F0) −cℓ1 ∈H1(Γℓ) with cℓ:= (L + ℓ)−1 R
ΓℓT(F0), so
R
ΓℓHℓ= 0. Because Hℓ= T(F0 −cℓ1),
ℓ0/ℓ< 1 < ℓ/ℓ0, and
R
Γℓ0 F0 = 0, we obtain
Z
Γℓ
|H′
ℓ|2 =
Z
Γ
|f′
0|2 + ℓ0
ℓ
Z ℓ0
0
|g′
0|2 <
Z
Γℓ0
|F ′
0|2 = k2∥F0∥2
L2(Γℓ0),
while
Z
Γℓ
|Hℓ|2 =
Z
Γ
|f0−cℓ|2+ ℓ
ℓ0
Z ℓ0
0
|g0−cℓ|2 ≥∥F0−cℓ1∥2
L2(Γℓ0) = ∥F0∥2
L2(Γℓ0)+c2
ℓ(L+ℓ0) ≥∥F0∥2
L2(Γℓ0).
Hence λ1(Γℓ) ≤EΓℓ(Hℓ)/∥Hℓ∥2
L2(Γℓ) < k2 strictly for every ℓ> ℓ0, so ℓnod = ℓ0.
□
Remark 3.3 (Asymmetric 3-star realization of the S = 0, QM > 0 sign transition). Consider the
asymmetric 3-star Γ with edge lengths (1.0, 0.7, 0.35) joined at a central vertex 0 with leaves
1, 2, 3. Its first non-zero eigenvalue is simple: k1 ≈1.816827 (π/k1 ≈1.729164), with ψ1(1) ≈
−1.150650, ψ1(2) ≈+0.951343, and ψ1(3) ≈+0.348331. Choosing u on edge (0, 1) at distance
xanti = 1 −1
k1 arccos(−ψ1(2)/ψ1(1)) ≈0.671091 from vertex 0 and v = 2 yields an exact anti-
equipotential pair ψ1(u) = −ψ1(v) ≈−0.951343 (S = 0, D ≈−1.902686). Here the variational
bound predicts ℓvar = π/k1 ≈1.729164, yet higher-mode relaxation produces QM ≈+0.028295 >
0, so Theorem 3.2(a)(ii) predicts a strict early Braess transition at
ℓ∗(u, v) =
2
k1
arctan

D2
2k1QM

≈1.697909 < 1.729164 =
π
k1
,
matching direct secular-determinant root finding to 7.64 × 10−13 (Table 1 and Figure 2(a)).
4. Universal Multiplicity-≥2 Quantum Braess Collapse
When λ1(Γ) is degenerate, the linear geometry of the eigenspace Eλ1(Γ) eliminates the spectral-
gap improvement regime (0, ℓ∗) everywhere on Γ × Γ.
Theorem 4.1 (Universal multiplicity-≥2 collapse). Let Γ be a compact connected metric graph
with dim Eλ1(Γ) ≥2. Then for every pair of points u, v ∈Γ and every ℓ> 0:
(a) λ1(Γℓ) ≤λ1(Γ) (no edge attachment of any positive length can ever strictly increase the
spectral gap);
(b) if there exists ψ ∈Eλ1(Γ) such that ψ(u) = ψ(v) ̸= 0, then λ1(Γℓ) < λ1(Γ) strictly for
every ℓ> 0.
In particular, λ1(Γℓ) ≤λ1(Γ) holds universally on every circle CL, equilateral star Sd (d ≥3),
d-edge pumpkin Pd (d ≥3), and equilateral complete graph Kn (n ≥3), with strict inequality for
all ℓ> 0 on all non-antipodal pairs of CL, all pairs of distinct leaves of Sd, and all non-nodal
equipotential pairs of Pd and Kn.
Proof. Fix arbitrary u, v ∈Γ. Consider the linear evaluation-difference functional Φu,v : Eλ1(Γ) →
R defined by Φu,v(ψ) := ψ(u) −ψ(v). Because dim Eλ1(Γ) ≥2 and dim R = 1, rank–nullity yields
dim ker(Φu,v) ≥1, so there exists a normalized eigenfunction ψ ∈Eλ1(Γ) (∥ψ∥L2(Γ) = 1) satisfying
ψ(u) = ψ(v).
• If ψ(u) = ψ(v) ̸= 0, then D = 0 and S = 2ψ(u) ̸= 0, so Theorem 2.1(b) immediately
yields λ1(Γℓ) < λ1(Γ) strictly for every ℓ> 0.
• If ψ(u) = ψ(v) = 0, then extending ψ by 0 on eℓproduces a non-zero mean-zero function
˜ψ ∈H1(Γℓ) with Rayleigh quotient EΓℓ( ˜ψ)/∥˜ψ∥2
L2(Γℓ) = λ1(Γ), proving λ1(Γℓ) ≤λ1(Γ) for
every ℓ> 0.


12
LLUIS ERIKSSON
For the canonical families: on a circle CL (k1 = 2π/L, Eλ1 = span{cos( 2πx
L ), sin( 2πx
L )}), for any
non-antipodal u, v the symmetric cosine centered at the midpoint of u, v satisfies ψ(u) = ψ(v) ̸= 0
(whereas for antipodal u, v every ψ ∈Eλ1 has ψ(u) = −ψ(v), so ψ(u) = ψ(v) forces ψ(u) =
ψ(v) = 0, yielding a nodal plateau on (0, L/2]). On an equilateral d-star Sd (d ≥3, arm length
a, k1 = π/(2a), dim Eλ1 = d −1 ≥2), every ψ ∈Eλ1 vanishes at the center and takes the form
cr sin( πxr
2a ) on arm r with Pd
r=1 cr = 0: for any two distinct leaves r1, r2, choosing cr1 = cr2 = 1
and cr3 = −2 (0 elsewhere) gives ψ(r1) = ψ(r2) = 1 ̸= 0 (strict drop for all ℓ> 0), whereas between
the center 0 and leaf r1, ψ(0) = 0 forces ψ(r1) = 0 (nodal plateau). On a d-edge pumpkin Pd
(d ≥3, parallel edges of length a joining two vertices, k1 = π/a), dim Eλ1 = d ≥3 (spanned by
the d −1 zero-sum Dirichlet sine modes sin(πxr/a) together with the symmetric Neumann mode
cos(πxr/a) on every edge), and on equilateral Kn (n ≥3), dim Eλ1 = n −1 ≥2.
□
5. Exact Interval Chord Law, Cubic Tangent Scaling, and Magic Tetrahedral
Angle
On the fundamental benchmark Γ = [0, L], Theorem 3.2 evaluates in complete elementary
closed form, revealing striking algebraic and geometric laws.
Theorem 5.1 (Exact interval chord law, cubic tangent scaling, and magic tetrahedral angle).
Let Γ = [0, L] (L > 0), so λ1(Γ) = (π/L)2, k = π/L, and ψ1(x) =
p
2/L cos(πx/L). For any
0 ≤u < v ≤L:
(a) Closed-form reduced Green’s invariant.
k QM(u, v) = 2
L sin
π(v −u)
L

cos
πu
L

cos
πv
L

.
(17)
Consequently, the exact critical chord length ℓ∗(u, v) ∈(0, L] is given explicitly by (11)–(12)
with D =
p
2/L(cos(πu/L) −cos(πv/L)), S =
p
2/L(cos(πu/L) + cos(πv/L)), and (17).
(b) Endpoint cubic tangent law and duality. When u = 0 and v = a ∈(0, L),
tan
π ℓ∗(0, a)
2L

= tan3πa
2L

.
(18)
In particular, ℓ∗(0, a) obeys the exact reflection duality ℓ∗(0, a) + ℓ∗(0, L −a) = L (with
fixed point ℓ∗(0, L/2) = L/2) and the cubic small-a scaling
ℓ∗(0, a) =
π2
4L2 a3 + O(a5)
(a →0+),
in sharp contrast to the quadratic variational bound ℓvar(0, a) =
π
2La2 + O(a4).
(c) Midpoint reflection law. For every symmetric pair v = L −u (u ∈[0, L/2)), S = 0 and
kQM(u, L −u) = −2
L sin( 2πu
L ) cos2( πu
L ) ≤0, whence ℓ∗(u, L −u) = L = π/k identically.
(d) Short-chord limit and magic tetrahedral detour angle. For every fixed u ∈(0, L/2), as
h →0+,
lim
h→0+
ℓ∗(u, u + h)
h
=
p
1 + 4 tan2(πu/L) −1
2
.
(19)
This limiting slope equals 1 at the unique magic tetrahedral angle
ucrit
L
= 1
π arctan(
√
2) =
1
2π arccos

−1
3

≈0.304086724.
(20)
For u ∈(ucrit, L/2), the slope strictly exceeds 1: there exists h0(u) > 0 such that for all
h ∈(0, h0(u)), attaching a detour chord of length ℓ∈(h, ℓ∗(u, u + h)) strictly longer than
the geodesic distance h still strictly increases the spectral gap λ1(Γℓ) > λ1(Γ).


EXACT KREIN–DTN LAW FOR CRITICAL BRAESS TRANSITIONS IN QUANTUM GRAPHS
13
Proof. Proof of (a). On [0, L], the Neumann eigenbasis is ψ0 ≡L−1/2 and ψn(x) =
p
2/L cos(nπx/L)
with λn = (nπ/L)2 (n ≥1). We first evaluate the cosine series H(θ) := P∞
n=2
cos(nθ)
n2−1 for θ ∈[0, 2π].
Define the continuous function
h(θ) := 1
2 + 1
4 cos θ −π −θ
2
sin θ,
θ ∈[0, 2π].
Observe that h(2π −θ) = h(θ), so h is even about π and determined on [0, 2π] by its cosine
series on [0, π].
For every integer m ≥1, integration by parts gives
R π
0 (π −θ) sin(mθ) dθ =

−(π −θ) cos(mθ)
m
π
0 −1
m
R π
0 cos(mθ) dθ = π
m. Using sin θ cos(nθ) = 1
2[sin((n + 1)θ) −sin((n −1)θ)],
the cosine coeﬀicients an = 2
π
R π
0 h(θ) cos(nθ) dθ evaluate to:
• a0/2 = 1
2 −1
2π
R π
0 (π −θ) sin θ dθ = 1
2 −1
2 = 0;
• a1 = 1
4 −1
π · 1
2
R π
0 (π −θ) sin(2θ) dθ = 1
4 −1
4 = 0;
• for n ≥2: an = −1
π · 1
2

π
n+1 −
π
n−1

=
1
n2−1.
Hence H(θ) = h(θ) uniformly on [0, 2π].
Now write α :=
πu
L
and β :=
πv
L
(0 ≤α < β ≤π).
By the product-to-sum identity
cos(nα) cos(nβ) = 1
2[cos(n(β −α)) + cos(n(α + β))], the reduced Green’s function (6) on [0, L]
equals
G′
[0,L](x, y; k2) =
L
π2
h
−1 + h
 |θx −θy|

+ h
 θx + θy
i
,
θx := πx
L , θy := πy
L .
Substituting h(0) = 3
4 and h(2θ) = 1
2 + 1
4 cos(2θ) −π−2θ
2
sin(2θ) gives:
π2
L G′(u, u) = 1
4 + 1
4 cos(2α) −π −2α
2
sin(2α) = 1
2 cos2 α −(π −2α) sin α cos α,
π2
L G′(v, v) = 1
2 cos2 β −(π −2β) sin β cos β,
π2
L G′(u, v) = 1
4
 cos(β −α) + cos(α + β)

−π −(β −α)
2
sin(β −α) −π −(α + β)
2
sin(α + β)
= 1
2 cos α cos β −(π −β) sin β cos α + α sin α cos β,
where the last line uses sin(β −α) + sin(α + β) = 2 sin β cos α and sin(β −α) −sin(α + β) =
−2 sin α cos β. Now compute kQM = π
L · 2
L

cos2 β G′(u, u)−2 cos α cos β G′(u, v)+cos2 α G′(v, v)

:
• The 1
2 cos2 α cos2 β terms cancel identically: 1
2 −2 · 1
2 + 1
2 = 0.
• Factoring out cos α cos β from the remaining terms gives
−cos β(π −2α) sin α + 2
 (π −β) sin β cos α −α sin α cos β

−cos α(π −2β) sin β
= −π sin α cos β + π sin β cos α = π sin(β −α).
Multiplying by
2
πL cos α cos β yields
kQM(u, v) = 2
L sin(β −α) cos α cos β = 2
L sin
π(v −u)
L

cos
πu
L

cos
πv
L

,
proving (17).


14
LLUIS ERIKSSON
Proof of (b). Set u = 0 (α = 0) and v = a ∈(0, L) (β = πa/L), and let τ := tan(β/2) ∈(0, ∞).
Then cos β = 1−τ 2
1+τ 2 and sin β =
2τ
1+τ 2 , so
L
2 D2 = (1 −cos β)2 =
4τ 4
(1 + τ 2)2 ,
L
2 S2 = (1 + cos β)2 =
4
(1 + τ 2)2 ,
L
2 kQM = sin β cos β = 2τ(1 −τ 2)
(1 + τ 2)2 .
Multiplying the Krein quadratic (10) by L
2 (1 + τ 2)2 produces
2t2 + 2τ(1 −τ 2) t −2τ 4 = 2(t −τ 3)(t + τ) = 0.
Since t > 0 and τ > 0, the unique positive root is t∗= τ 3, proving (18). Replacing a by L −a
maps τ = tan( πa
2L) to cot( πa
2L) = τ −1, hence t∗= τ 3 7→τ −3 = t−1
∗, so πℓ∗(0,L−a)
2L
= π
2 −πℓ∗(0,a)
2L
,
i.e., ℓ∗(0, a) + ℓ∗(0, L −a) = L.
Expanding ℓ∗(0, a) =
2L
π arctan(tan3( πa
2L)) as a →0+ gives
2L
π ( πa
2L)3 + O(a5) =
π2
4L2 a3 + O(a5), whereas in (2), D ∼
√
2/L
2
( πa
L )2 and S ∼2
p
2/L give tvar ∼
|D|
S ∼π2a2
4L2 , so ℓvar(0, a) =
π
2La2 + O(a4).
Proof of (c).
When v = L −u (u ∈[0, L/2)), β = π −α, so cos β = −cos α (S = 0,
D = 2
p
2/L cos α ̸= 0), and (17) gives kQM(u, L−u) = −2
L sin(2α) cos2 α ≤0. Theorem 3.2(a)(ii)
immediately yields ℓ∗(u, L −u) = π/k = L.
Proof of (d). Fix u ∈(0, L/2) (α = πu/L ∈(0, π/2)) and let δ := πh/L →0+ (β = α + δ).
Then:
D =
r
2
L
 cos α −cos(α + δ)

=
r
2
L (sin α) δ + O(δ2),
S =
r
2
L
 2 cos α + O(δ)

,
kQM = 2
L
 cos2 α

δ + O(δ2).
Substituting into (11) gives
t∗= −2 cos2 α +
p
4 cos4 α + 16 cos2 α sin2 α
8 cos2 α
δ + O(δ2) =
√
1 + 4 tan2 α −1
4
δ + O(δ2).
Since ℓ∗=
2L
π arctan(t∗) =
2L
π t∗+ O(t3
∗) and
2L
π δ = 2h, dividing by h yields (19).
Setting
1
2(
√
1 + 4 tan2 α −1) = 1 gives 1 + 4 tan2 α = 9
⇐⇒
tan α =
√
2 (for α ∈(0, π/2)), i.e.,
cos(2α) = 1−tan2 α
1+tan2 α = −1
3, proving (20). Whenever u ∈(ucrit, L/2), the limiting slope strictly
exceeds 1, so ℓ∗(u, u + h) > h for all suﬀiciently small h > 0, and by Theorem 3.2(a) every chord
of length ℓ∈(h, ℓ∗(u, u + h)) satisfies λ1(Γℓ) > λ1(Γ).
□
6. High-Precision Numerical Verification and Open Problems
All four theorems have been independently verified via our reproducible Python suite (the
verification script verify_quantum_braess.py and pytest suite test_quantum_braess.py in the
archived repository):
• 50-digit mpmath verification of Theorem 5.1: Across multiple interval lengths L ∈
{1.0, 2.5, 3.7, π} and attachment pairs (u, v), the closed form (17) matches the exact
Fourier-series reduced Green’s form to 3.11 × 10−61, the cubic tangent law (18) matches
the Krein quadratic root to 1.49×10−59, the magic tetrahedral angle identities (20) match
to 0.0 (60-digit working precision), and the short-chord ratio ℓ∗(u, u + h)/h at h = 10−12
matches (19) to 6.40 × 10−11.


EXACT KREIN–DTN LAW FOR CRITICAL BRAESS TRANSITIONS IN QUANTUM GRAPHS
15
0.0
0.2
0.4
0.6
0.8
1.0
Attachment coordinate a/L
0.0
0.2
0.4
0.6
0.8
1.0
Critical chord length ℓ* /L
Nodal duality (0.5, 0.5)
(a) Exact Cubic Tangent Law on [0, L] (u = 0)
No Braess (λ1(Γℓ) > λ1(Γ))
Braess paradox (λ1(Γℓ) < λ1(Γ))
Exact ℓ* (0, a) = 2
πarctan(tan3 (πa
2 ))
Variational bound ℓvar(0, a)
Geodesic distance ℓ= a
0.0
0.1
0.2
0.3
0.4
0.5
Chord location u/L
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
Critical ratio ℓ* (u, u + h)/h
ucrit/L = 1
πarctan √2 ≈0.3041
(b) Short-Chord Slope & Magic Tetrahedral Angle
Finite chord h/L = 0.05 (midpoint)
Finite chord h/L = 0.10 (midpoint)
Exact limit 
√1 + 4tan2 (πu/L) −1
2
Detour-improving regime (ℓ* > h)
Figure 1. (a) Exact cubic tangent phase boundary ℓ∗(0, a) = 2L
π arctan(tan3( πa
2L))
on [0, L] (Theorem 5.1(b)) compared against the universal variational upper bound
ℓvar(0, a) (Theorem 2.1(a)) and the geodesic line ℓ= a, separating the spectral-gap
improvement phase (blue) from the Braess paradox phase (red). (b) Exact short-
chord limit limh→0+ ℓ∗(u, u+h)/h = 1
2(
p
1 + 4 tan2(πu/L)−1) and finite-h curves
on [0, L], crossing 1 at the magic tetrahedral angle ucrit/L = 1
π arctan
√
2 ≈0.3041
(Theorem 5.1(d)).
• Multi-graph DtN secular verification of Theorems 2.1 and 3.2: Across 12 bench-
mark configurations spanning intervals [0, 1] (including nodal v = 0.5, midpoint-symmetric
(0.2, 0.8), and detour-improving (0.35, 0.45) where h = 0.10 yet ℓ∗= 0.259660 > 2.59h),
asymmetric 3-stars (1.0, 0.7, 0.35) (including the anti-equipotential S = 0, QM = +0.028295 >
0 early transition), tadpole graphs (loop 1.4 + tail 1.0), and asymmetric dumbbells (loops
of lengths 1.2 and 0.8 joined by a bridge of length 1.0, with attachment pair (1, 3) denoting
the two loop antipodes opposite the bridge vertices), the Krein formula (11)–(12) matches
direct secular-determinant root finding for λ1(Γℓ) = λ1(Γ) to maximum absolute error
1.13 × 10−12 (Table 1).
• Verification of Theorem 4.1 and high-length/loop collapse: Direct secular compu-
tations on the circle C1 (both non-antipodal and antipodal chords), the equilateral 3-star
S3 (leaf-to-leaf and center-to-leaf), and the 3-edge pumpkin P3 confirm λ1(Γℓ) ≤λ1(Γ)
for all tested lengths ℓ> 0, with strict immediate drops for every non-nodal equipotential
pair and flat nodal plateaus for antipodal C1 and center-to-leaf S3 (representative curves
shown in Figure 2(b)).
Open Problems. Two natural directions extend the Krein–DtN framework developed here:
(1) Simultaneous multi-edge attachment and Braess hypersurfaces: When attaching m ≥2
edges eℓ1, . . . , eℓm simultaneously to Γ, the Krein reduction yields an m-parameter deter-
minantal hypersurface detp⊥(Λk(ℓ)−1+MΓ(k2)) = 0 in Rm
>0. Can multiple edges cooperate
to raise λ1 on a multiplicity-2 graph (overcoming Theorem 4.1’s single-edge obstruction),
and what is the minimal number of edges required in terms of dim Eλ1(Γ)?
(2) Higher-eigenvalue and Schrödinger-operator transitions: Extending Theorem 3.2 to higher
simple eigenvalues λr(Γ) (r ≥2) and to quantum graphs with non-zero potential q ∈
L∞(Γ) or δ-type vertex couplings (where Λk(ℓ) is replaced by the Sturm–Liouville Weyl–
Titchmarsh M-function of the added edge).


16
LLUIS ERIKSSON
0.2
0.4
0.6
0.8
1.0
Normalized added edge length ℓ/(π/k1)
0.4
0.6
0.8
1.0
1.2
1.4
1.6
Spectral gap ratio λ1(Γℓ)/λ1(Γ)
(a) Krein Transitions & S = 0 Sign Split
0.92
0.94
0.96
0.98
1.00
1.02
0.98
0.99
1.00
1.01
1.02
Zoom: S = 0 sign split
Interval (0.2, 0.8) [S = 0, QM < 0]
Asym. 3-star [S = 0, QM > 0]
Asym. 3-star leaves (1, 2)
Equipotential self-loop [D = 0]
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
Normalized added edge length ℓ/(π/k1)
0.4
0.5
0.6
0.7
0.8
0.9
1.0
1.1
Spectral gap ratio λ1(Γℓ)/λ1(Γ)
Forbidden by Theorem 4.1 (dim Eλ1 ≥2)
(b) Universal Multiplicity- ≥2 Collapse (Theorem 4.1)
Circle C1, non-antipodal (Δs = 0.3)
Circle C1, antipodal (nodal plateau)
Equilateral 3-star S3 (leaves)
3-edge pumpkin P3 (interior points)
Figure 2. (a) Spectral-gap ratio λ1(Γℓ)/λ1(Γ) vs. normalized edge length ℓ/(π/k1)
across simple-λ1 topologies, with inset zooming near ℓ= π/k1 to highlight the anti-
equipotential (S = 0) sign split: interval (0.2, 0.8) (QM < 0) crosses at exactly
ℓ= π/k1, whereas the asymmetric 3-star (QM = +0.028295 > 0) crosses early
at ℓ∗= 0.98192 (π/k1).
(b) Universal multiplicity-≥2 collapse (Theorem 4.1):
no chord of any positive length can exceed λ1(Γ) on C1, S3, or P3; non-nodal
equipotential pairs drop strictly for all ℓ> 0, while antipodal C1 displays a nodal
plateau on (0, π/k1].
Table 1. Verification of the exact Krein–DtN law (Theorem 3.2) against direct
metric-graph secular root finding across 12 multi-graph benchmarks, together with
the universal variational upper bound ℓvar (Theorem 2.1) and half-wavelength π/k1.
Graph Γ and pair (u, v)
k1
π/k1
QM
ℓvar
ℓ∗(Krein)
ℓ∗(num.)
|∆ℓ∗|
[0, 1], (0, 0.25)
3.14159
1.00000
+0.318310
0.114117
0.045167
0.045167
3.24 × 10−14
[0, 1], (0, 0.50) [nodal v]
3.14159
1.00000
+0.000000
0.598093
0.500000
0.500000
2.50 × 10−14
[0, 1], (0, 0.75)
3.14159
1.00000
−0.318310
0.972454
0.954833
0.954833
1.78 × 10−14
[0, 1], (0.2, 0.8) [S = 0, QM < 0]
3.14159
1.00000
−0.396280
1.000000
1.000000
1.000000
0.00 × 100
[0, 1], (0.35, 0.45) [detour > h]
3.14159
1.00000
+0.013971
0.329296
0.259660
0.259660
7.08 × 10−14
[0, 1], (0.15, 0.65)
3.14159
1.00000
−0.257518
0.913606
0.892292
0.892292
5.02 × 10−14
3-star (1, 0.7, 0.35) [S = 0, QM > 0]
1.81683
1.72916
+0.028295
1.729164
1.697909
1.697909
7.64 × 10−13
3-star (1, 0.7, 0.35), leaves (1, 2)
1.81683
1.72916
+0.380315
1.711277
1.369104
1.369104
1.13 × 10−12
3-star (1, 0.7, 0.35), leaves (1, 3)
1.81683
1.72916
+0.271991
1.377966
0.987343
0.987343
3.22 × 10−14
3-star (1, 0.7, 0.35), leaves (2, 3)
1.81683
1.72916
+0.584370
0.532495
0.166804
0.166804
9.44 × 10−14
Tadpole (1.4; 1.0), (antipode, tip)
1.74929
1.79592
−0.108328
1.619866
1.503311
1.503311
1.07 × 10−12
Dumbbell (1.2, 1.0, 0.8), (1, 3)
1.24179
2.52990
−0.279786
2.507966
2.496561
2.496561
6.38 × 10−13
References
[1] R. Band and G. Lévy, Quantum graphs which optimize the spectral gap, Ann. Henri Poincaré 18 (2017),
3269–3323.
[2] G. Berkolaiko, J. B. Kennedy, P. Kurasov, and D. Mugnolo, Surgery principles for the spectral analysis of
quantum graphs, Trans. Amer. Math. Soc. 372 (2019), 5153–5197.
[3] G. Berkolaiko and P. Kuchment, Introduction to Quantum Graphs, Mathematical Surveys and Monographs,
vol. 186, Amer. Math. Soc., Providence, RI, 2013.
[4] L. Friedlander, Extremal properties of eigenvalues for a metric graph, Ann. Inst. Fourier (Grenoble) 55 (2005),
199–211.
[5] T. Kato, Perturbation Theory for Linear Operators, Classics in Mathematics, Springer, Berlin, 1995.


EXACT KREIN–DTN LAW FOR CRITICAL BRAESS TRANSITIONS IN QUANTUM GRAPHS
17
[6] J. B. Kennedy, P. Kurasov, G. Malenová, and D. Mugnolo, On the spectral gap of a quantum graph, Ann. Henri
Poincaré 17 (2016), 2439–2473.
[7] P. Kurasov, Spectral Geometry of Graphs, Operator Theory: Advances and Applications, vol. 293, Birkhäuser,
Cham, 2024.
[8] J. Rohleder, Eigenvalue estimates for the Laplacian on a metric tree, Proc. Amer. Math. Soc. 145 (2017),
2119–2129.
Independent Researcher
Email address: editor@airr.science
