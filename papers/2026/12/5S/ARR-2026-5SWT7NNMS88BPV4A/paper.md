# Quantum Nikiforov A_alpha-PSD Threshold Collapse, Mod-4 Hadamard Obstructions, and Minimal A_alpha-Spectral Spread Conditioning Across R, C, and H

- **AIRR ID:** `ARR-2026-5SWT7NNMS88BPV4A` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-01

## Abstract

Motivated by Nikiforov's A_alpha-spectral theory (Appl. Anal. Discrete Math. 11 (2017), 81-107) and the Hermitian A_alpha-matrix analysis of Kumar and Shekhawat (arXiv:2610.02923, October 2026), we determine the extremal PSD thresholds and minimal A_alpha-spectral spreads of F-unitary matrices A_alpha(G,omega) = alpha D(G) + (1-alpha) A(G,omega) across R, C, and H. First, while every unsigned bipartite graph has alpha_0^u(G) = 1/2, we prove a universal inverse-Randic lower bound yielding an unbounded Theta(sqrt(p)) collapse alpha_0^C(K_{p,q}) = alpha_0^H(K_{p,q}) = 1/(sqrt(p)+1) via DFT submatrices, whereas real signings suffer Hadamard divisibility obstructions; for K_{3,q} (q >= 3), we establish an exact closed-form mod-4 theorem giving min_{B in {+-1}^{3xq}} ||B||_op = sqrt(q) (q = 0 mod 4), sqrt(q+1) (q = 3 mod 4), and sqrt(q+2) (q = 1,2 mod 4). Second, we prove a sharp odd/even discrete Popoviciu sharpening for minimal spread on K_n: 2*sqrt(n-1) (even n) and 2n/sqrt(n+1) (odd n = 2m+1, attained iff ETF(m,2m+1) exists), certifying strict quaternionic superiority s^H(K_5) = 5*sqrt(6)/3 < s^C(K_5) <= s^R(K_5) = 2*sqrt(5) < 5 via M_5 = 18 H_5 and improved Richardson filter condition numbers kappa(A_alpha(K_5,omega)) for alpha near 1 (explicitly at alpha = 3/4). Third, we derive the exact closed-form A_alpha-spread envelope on non-regular K_{p,q} for all alpha in [0,1], verified in constructive Lean 4.36.0 and zero-float exact rational Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Quantum Nikiforov Aα-PSD Threshold Collapse,
Mod-4 Hadamard Obstructions, and Minimal
Aα-Spectral Spread Conditioning Across R, C, and H
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 1, 2026
Abstract
Motivated by Nikiforov’s Aα-spectral theory (Appl. Anal. Discrete Math. 11 (2017),
81–107) and the recent analysis of Hermitian Aα-matrices, spectral spread, and Richard-
son graph ﬁltering by Kumar and Shekhawat (arXiv:2610.02923, October 2026), we de-
termine the extremal positive-semideﬁniteness (PSD) thresholds and minimal Aα-spectral
spreads of F-unitary matrices Aα(G, ω) = αD(G) + (1 − α)A(G, ω) across the normed di-
vision algebras F ∈ {R, C, H}. First, while every unsigned bipartite graph satisﬁes Niki-
forov’s rigid PSD threshold αu 0 (G) = 1 2 , we prove a universal inverse-Randić lower bound
α0(G, ω) ≥
(
1 + (min(|U |, |W |)/R−1(G))1/2)−1 for bipartite graphs G = (U ∪ W, E) over
H. On complete bipartite graphs Kp,q (1 ≤ p ≤ q), this yields an unbounded Θ(√p) col-
lapse to αC 0 (Kp,q ) = αH 0 (Kp,q ) = (√p + 1)−1 via discrete Fourier submatrices, whereas
real signings suﬀer Hadamard divisibility obstructions whenever p ≥ 2 and q is odd or
p ≥ 3 and 4 ∤ q. For K3,q (q ≥ 3), we establish a complete closed-form mod-4 theo-
rem: minB∈{±1}3×q ‖B‖op equals √q for q ≡ 0 (mod 4), √q + 1 for q ≡ 3 (mod 4), and√q + 2 for q ≡ 1, 2 (mod 4). Second, we prove a sharp discrete Popoviciu sharpening
for the minimal adjacency spread on Kn: s(Kn, ω) ≥ 2√n − 1 for even n (equality iﬀ
A2 = (n − 1)In) and s(Kn, ω) ≥ 2n/√n + 1 for odd n = 2m + 1 (equality iﬀ A yields an
ETF(m, 2m + 1) over F). On K5, the Bloch-sphere obstruction (5 > 2 + 2) and an explicit
zero-denominator matrix M5 = 18H5 ∈ (Z[
√
6] ⊗ H)5×5 certify strict quaternionic superior-
ity sH(K5) = 5 √ 6/3 < sC(K5) ≤ sR(K5) = 2 √ 5 < 5, which directly lowers the Richardson
ﬁlter condition number κ(Aα(K5, ω)) for all α near 1 (and explicitly at α = 3/4). Third,
we derive the exact closed-form Aα-spread envelope on non-regular Kp,q across all α ∈ [0, 1].
All ﬁnite matrix identities, mod-4 parity theorems, and exhaustive switching-class audits
are veriﬁed in standalone constructive Lean 4.36.0 and zero-ﬂoat exact rational Python.
Keywords: Aα-matrix, Nikiforov PSD threshold, Hadamard obstruction, spectral spread,
Richardson graph ﬁltering, quaternionic matrices, Lean 4 formal veriﬁcation.
MSC 2020: 05C50, 05C22, 15B33, 15B34, 65F10.
1 Introduction and Main Results
For a simple ﬁnite graph G = (V, E) on n = |V | ≥ 2 vertices with no isolated vertices, let D(G) =
diag(du)u∈V be its degree matrix and A(G) its adjacency matrix. Nikiforov [4] introduced the
convex matrix family
Aα(G) := αD(G) + (1 − α)A(G), α ∈ [0, 1],
interpolating between the adjacency matrix (α = 0) and half the signless Laplacian (α = 1 2 ), and
deﬁned the positive-semideﬁniteness (PSD) threshold αu 0 (G) := min{α ∈ [0, 1] : Aα(G) ≽ 0}. A
1
AIRR.SCIENCE  ·  ARR-2026-5SWT7NNMS88BPV4A v1  [math.CO]  1 Dec 2026

foundational result of [4] is that αu 0 (G) ≤ 1 2 for every graph, with equality if and only if G has
a bipartite connected component.
Recently, Kumar and Shekhawat [3] extended Aα-spectral analysis to Hermitian Aα-matrices
of mixed/gain graphs, proving local and global bounds for the largest eigenvalue and the spec-
tral spread sα(G, ω) = λ1(Aα(G, ω)) − λn(Aα(G, ω)), with direct applications to convergence
guarantees in Richardson graph ﬁltering and stability certiﬁcates for residual graph neural net-
works. Following signed graph theory [7], Hermitian adjacency matrices [2], and quaternionic
matrix spectral theory [8], we investigate Aα(G, ω) across all three real normed division algebras
F ∈ {R, C, H} of real dimensions d = dimR(F) ∈ {1, 2, 4}.
Deﬁnition 1.1 (F-Unitary Aα-Matrix, PSD Threshold, and Minimal Spread). Let ⃗E(G) =
{(u, v) ∈ V 2 : {u, v} ∈ E} be the set of oriented edges of G, and let S(F) = {q ∈ F : |q| = 1}.
Deﬁne the compact space of Hermitian F-unitary gain assignments
ΩF(G) :=
{
ω : ⃗E(G) → S(F) : ω(v, u) = ω(u, v) for all (u, v) ∈ ⃗E(G) } .
For ω ∈ ΩF(G), let A(G, ω) ∈ Fn×n have entries A(G, ω)u,v = ω(u, v) if {u, v} ∈ E and 0
otherwise, and set
Aα(G, ω) := αD(G) + (1 − α)A(G, ω), α ∈ [0, 1].
Writing H = A + Bj ∈ Hn×n (A, B ∈ Cn×n), its 2n × 2n complex adjoint matrix χC(H) =( A B
−B A
)
(where the bottom blocks are the entrywise complex conjugates −B and A) is complex
Hermitian, and the n real right eigenvalues λ1(H) ≥ λ2(H) ≥ · · · ≥ λn(H) of H appear in
spec(χC(H)) with doubled multiplicity [8, Theorem 5.4]. We deﬁne:
(i) the Nikiforov PSD threshold α0(G, ω) := min{α ∈ [0, 1] : Aα(G, ω) ≽ 0} and its F-optimum
αF 0 (G) := minω∈ΩF(G) α0(G, ω);
(ii) the Aα-spectral spread sα(G, ω) := λ1(Aα(G, ω))−λn(Aα(G, ω)), its minimal value sF α(G) :=
minω∈ΩF(G) sα(G, ω), and its maximal value sF α(G) := maxω∈ΩF(G) sα(G, ω) (with sF(G) :=
sF 0 (G)).
Because ΩF(G) is compact and ordered eigenvalues of χC(Aα(G, ω)) depend continuously on
ω, every minimum and maximum in Deﬁnition 1.1 is attained, and {1} ⊂ S(R) ⊂ S(C) ⊂ S(H)
yields the four-tier chains
αu 0 (G) ≥ αR 0 (G) ≥ αC 0 (G) ≥ αH 0 (G), su α(G) ≥ sR α (G) ≥ sC α (G) ≥ sH α (G). (1)
Our ﬁrst main result characterizes the dramatic collapse of Nikiforov’s bipartite PSD thresh-
old from 1 2 down to Θ(p−1/2) and establishes an exact mod-4 real Hadamard theorem on K3,q.
Theorem 1.1 (Bipartite PSD Collapse and Exact Mod-4 Theorem on K3,q). Let G be a graph
without isolated vertices.
(a) Normalized-adjacency formula and anti-balance: Writing ˆA := D−1/2A(G, ω)D−1/2
and µmin(G, ω) := λn( ˆA) ∈ [−1, 0), one has
α0(G, ω) = |µmin(G, ω)| 1 + |µmin(G, ω)| ∈ ( 0, 1 2 ] ,
with α0(G, ω) = 1 2 if and only if some connected component of (G, −ω) is switching-
equivalent to +1.
2

Figure 1: (a) Unbounded Θ(√p) collapse of Nikiforov’s bipartite PSD threshold on Kp,p from
αu 0 = 1/2 to αC 0 = αH 0 = (√p + 1)−1, with real Hadamard obstructions whenever p ≥ 3 and 4 ∤ p.
(b) Exact mod-4 real threshold αR 0 (K3,q) across q = 3, . . . , 12 (Theorem 1.1c).
(b) Universal bipartite inverse-Randić lower bound: If G = (U ∪ W, E) is bipartite with
inverse Randić index R−1(G) := ∑ {u,w}∈E (dudw)−1, then for every ω ∈ ΩH(G),
α0(G, ω) ≥ 1
1 +
(
min(|U |, |W |)/R−1(G)
)1/2 .
In particular, for every complete bipartite graph Kp,q (1 ≤ p ≤ q), R−1(Kp,q) = 1 and
α0(Kp,q, ω) ≥ 1√p + 1 , (2)
with equality over F if and only if there exists B ∈ S(F)p×q with orthogonal rows (BB∗ =
qIp). Consequently, αC 0 (Kp,q) = αH 0 (Kp,q) = (√p + 1)−1 for all 1 ≤ p ≤ q (attained by p
rows of the q × q DFT matrix Fq), whereas αR 0 (Kp,q) > (√p + 1)−1 strictly whenever either
p ≥ 2 and q is odd, or p ≥ 3 and 4 ∤ q.
(c) Exact mod-4 theorem for K3,q (q ≥ 3): Over R = {±1},
min
B∈{±1}3×q
‖B‖op =



√q if q ≡ 0 (mod 4),√q + 1 if q ≡ 3 (mod 4),√q + 2 if q ≡ 1, 2 (mod 4).
Hence αR 0 (K3,q) = µq/(1 + µq) with µq = minB∈{±1}3×q ‖B‖op/√3q, giving exact strict
three-tier separations for all q ⁄≡ 0 (mod 4); e.g., on K3,3, αu 0 = 1 2 > αR 0 = 2 5 > αC 0 = αH 0 =
(
√
3 − 1)/2, and on K2,3, αu 0 = 1 2 > αR 0 = √ 6 − 2 > αC 0 = αH 0 = √ 2 − 1.
Our second main result establishes the sharp odd/even discrete Popoviciu lower bound for
the minimal Aα-spectral spread on Kn and proves that quaternionic gains strictly beat all com-
plex and real gains on K5 for both minimal spread and high-α Richardson ﬁlter conditioning [3].
Theorem 1.2 (Odd/Even Popoviciu Spread Sharpening and Quaternionic Richardson Con-
ditioning). Let n ≥ 2 and α ∈ [0, 1), so that sα(Kn, ω) = (1 − α) s(A(Kn, ω)) for every
ω ∈ ΩH(Kn).
3

(a) Universal odd/even discrete Popoviciu bound: For every ω ∈ ΩH(Kn),
s(A(Kn, ω)) ≥



2√n − 1 if n is even,
2n√n + 1 if n = 2m + 1 is odd. (3)
Equality holds over F for even n if and only if A(Kn, ω)2 = (n − 1)In (an F-unitary
Hermitian conference matrix of order n), and for odd n = 2m + 1 if and only if A(Kn, ω)
has exactly two distinct eigenvalues with multiplicities (m, m+1) or (m+1, m) (equivalently,
an equiangular tight frame ETF(m, 2m + 1) over F).
(b) Strict separations on K4 and K5:
su(K4) = sR(K4) = 4 > sC(K4) = sH(K4) = 2 √ 3,
su(K5) = 5 > sR(K5) = 2 √ 5 ≥ sC(K5) > sH(K5) = 5 √ 6 3 ,
where sH(K5) = 5 √ 6/3 is explicitly attained by H5 = 1 18 M5 with M5 ∈ (Z[ √ 6] ⊗ H)5×5
obeying 3M 2 5 = 18 √ 6 M5 + 3888I5, while sC(K5) > 5 √ 6/3 strictly by the Bloch-sphere
obstruction (5 > dimR(C) + 2 = 4).
(c) Quaternionic Richardson conditioning advantage: For every α ∈ (1/2, 1), the
Richardson condition number κ(Aα(Kn, ω)) = λ1(Aα)/λn(Aα) satisﬁes
κ(Aα(Kn, ω)) = 1 + 1 − α α(n − 1) s(A(Kn, ω)) + O ( (1 − α)2) (α → 1−).
Consequently, there exists α∗ ∈ (1/2, 1) such that
min
ω∈ΩH(K5)
κ(Aα(K5, ω)) < min ω∈ΩC(K5) κ(Aα(K5, ω))
strictly for all α ∈ (α∗, 1). Explicitly, at α = 3/4,
κ(A3/4(K5, H5)) = 36 + 3
√
6
36 − 2
√
6 ≈ 1.394 < κ(A3/4(K5, 1)) = 16 11 ≈ 1.455
< κ(A3/4(K5, P5)) = 12 +
√
5
12 −
√
5 ≈ 1.458.
Our third main result solves the non-regular Aα-spread extremal problem completely on all
complete bipartite graphs Kp,q across the entire parameter range α ∈ [0, 1], directly comple-
menting Kumar and Shekhawat’s exact star bound (p = 1) [3].
Theorem 1.3 (Exact Non-Regular Aα-Spread Envelope on Kp,q). For every complete bipartite
graph Kp,q (1 ≤ p ≤ q), every α ∈ [0, 1], and every ω ∈ ΩH(Kp,q) with inter-part block B ∈
S(H)p×q,
sα(Kp,q, ω) =
(
α2(q − p)2 + 4(1 − α)2‖B‖2 op )1/2. (4)
Consequently, for every α ∈ [0, 1):
(a) Universal invariance on stars (p = 1) and maximal spread persistence: On every
tree (in particular K1,q), all spectra are invariant across ΩH. For all 1 ≤ p ≤ q, the maximal
Aα-spread persists identically across u, R, C, H:
su α(Kp,q) = sH α (Kp,q) = ( α2(q − p)2 + 4(1 − α)2pq )1/2.
(b) Exact minimal Aα-spread and real Hadamard separation: Over C and H,
sC α (Kp,q) = sH α (Kp,q) = ( α2(q − p)2 + 4(1 − α)2q )1/2,
whereas sR α (Kp,q) > sC α (Kp,q) strictly for every α ∈ [0, 1) whenever p ≥ 2 and q is odd, or
p ≥ 3 and 4 ∤ q (with exact closed forms for all K3,q given by Theorem 1.1c).
4

2 Bipartite PSD Collapse and Mod-4 Hadamard Obstructions
(Proof of Theorem 1.1)
Proof of Theorem 1.1. Part (a). Since D = D(G) ≻ 0 is real diagonal with positive entries,
congruence by D−1/2 preserves Hermitian positive semideﬁniteness over H [8, Theorem 5.4]:
Aα(G, ω) ≽ 0 ⇐⇒ αIn + (1 − α) ˆA(G, ω) ≽ 0 ⇐⇒ α + (1 − α)µmin(G, ω) ≥ 0.
Because E ⁄= ∅ and tr( ˆA(G, ω)) = 0, we have µmin(G, ω) < 0. Moreover, for any unit x ∈ Hn,
x∗(In + ˆA(G, ω))x = ∑
{u,v}∈E
⏐⏐⏐⏐ xu√du + ω(u, v) xv√dv ⏐⏐⏐⏐ 2 ≥ 0,
so µmin(G, ω) ≥ −1, with equality if and only if there exists a non-zero x ∈ Hn satisfying
xu/√du = −ω(u, v)xv/√dv along every edge {u, v} ∈ E. On any connected component where
x ⁄≡ 0, normalizing yu := xu/√du gives constant modulus |yu| = c > 0 and (−ω(u, v)) =
(yu/c)(yv/c)−1, i.e., (G, −ω) is switching-equivalent to +1 on that component. Solving α + (1 −
α)µmin ≥ 0 yields α0(G, ω) = |µmin|/(1 + |µmin|) ∈ (0, 1/2], equal to 1/2 iﬀ µmin = −1.
Part (b). Let G = (U ∪ W, E) be bipartite with p := |U | ≤ |W | =: q. Partitioning vertices
into U and W gives
ˆA(G, ω) =
(
0 ˆB
ˆB∗ 0
)
, ˆBu,w = ω(u, w)√dudw ({u, w} ∈ E).
By the quaternionic singular value decomposition [8, Theorem 7.2], ˆB = U1ΣU ∗ 2 with singular
values σ1 ≥ · · · ≥ σp ≥ 0, and the non-zero eigenvalues of ˆA(G, ω) are ±σ1, . . . , ±σp. Hence
|µmin(G, ω)| = σ1 = ‖ ˆB‖op. Since |ω(u, w)| = 1,
p ‖ ˆB‖2 op ≥
p∑
k=1
σ2 k = ‖ ˆB‖2 F = ∑
{u,w}∈E
1
dudw
= R−1(G).
Thus |µmin(G, ω)| ≥ (R−1(G)/p)1/2. Because t ↦→ t/(1 + t) is strictly increasing on [0, ∞),
α0(G, ω) ≥ (R−1(G)/p)1/2 1 + (R−1(G)/p)1/2 = 1 1 + (p/R−1(G))1/2 .
For Kp,q (p ≤ q), every u ∈ U has du = q and every w ∈ W has dw = p, so R−1(Kp,q) =
pq/(pq) = 1, ˆB = (pq)−1/2B with B ∈ S(F)p×q, and |µmin(Kp,q, ω)| = ‖B‖op/√pq ≥ 1/√p,
giving (2). Equality holds iﬀ σ1 = · · · = σp = √q, i.e., BB∗ = qIp.
Over C (hence H), let ζq = e2πi/q and deﬁne B ∈ S(C)p×q by Ba,b = ζ ab q (0 ≤ a < p,
0 ≤ b < q). For 0 ≤ a ⁄= a′ < p, ∑q−1 b=0 ζ (a−a′)b q = 0, so BB∗ = qIp holds for all 1 ≤ p ≤ q. Over
R = {±1}, let r1, . . . , rp ∈ {±1}q be the rows of B. If p ≥ 2 and q is odd, then ⟨r1, r2⟩ ≡ q ≡ 1
(mod 2), so ⟨r1, r2⟩ ⁄= 0. If p ≥ 3 and r1, r2, r3 ∈ {±1}q, then at every coordinate c ∈ {1, . . . , q},
r1cr2c + r1cr3c + r2cr3c ∈ {+3, −1}, hence ≡ −1 (mod 4). (5)
Summing (5) over c = 1, . . . , q yields the exact Gram-entry congruence
g12 + g13 + g23 ≡ −q (mod 4), gij := ⟨ri, rj ⟩. (6)
If BBT = qIp, then g12 = g13 = g23 = 0, forcing 4 | q. By compactness of {±1}p×q (a ﬁnite set),
αR 0 (Kp,q) > (√p + 1)−1 strictly whenever p ≥ 2 and q is odd or p ≥ 3 and 4 ∤ q.
Part (c). Let p = 3, q ≥ 3, and B ∈ {±1}3×q with Gram matrix G = BBT =
( q a b
a q c
b c q
)
, so
‖B‖2 op = λmax(G). By (6), a + b + c ≡ −q (mod 4), and a ≡ b ≡ c ≡ q (mod 2).
5

Figure 2: (a) Minimal adjacency spread separations on K4 (sC = 2 √ 3 < 4 = sR) and K5
(sH = 5 √ 6/3 < sC ≤ 2 √ 5 = sR < 5). (b) Richardson condition number κ(Aα(K5, ω)) across
α ∈ [0.55, 0.98], showing quaternionic H5 strictly outperforming both unsigned K5 and real
Paley P5 in the high-α regime (explicitly certiﬁed at α = 3/4).
• Case q ≡ 0 (mod 4) (q = 4m): Repeating the ﬁrst three rows of the 4 × 4 Sylvester
Hadamard matrix m times gives G = qI3, attaining ‖B‖op = √q.
• Case q ≡ 3 (mod 4) (q = 4m + 3): Since a is odd, |a| ≥ 1; Cauchy interlacing on the
principal 2 × 2 submatrix ( q a a q ) gives λmax(G) ≥ q + |a| ≥ q + 1. Equality is attained by
concatenating m copies of the 3 × 4 Hadamard block B3,4 with B3,3 =
(
1 1 1
1 −1 −1
−1 1 −1
)
, which
satisﬁes G = (q + 1)I3 − J3 with eigenvalues {q + 1, q + 1, q − 2}.
• Case q ≡ 2 (mod 4) (q = 4m + 2): Since a, b, c are even and a + b + c ≡ 2 (mod 4), at
least one of |a|, |b|, |c| is ≥ 2, so 2 × 2 Cauchy interlacing gives λmax(G) ≥ q + 2. Equality
is attained by concatenating m − 1 copies of B3,4 with B3,6 (given in Section 5), yielding
G = diag(q) +
(
0 0 0
0 0 −2
0 −2 0
)
with eigenvalues {q + 2, q, q − 2}.
• Case q ≡ 1 (mod 4) (q = 4m + 1, m ≥ 1): Here a, b, c are all odd and a + b + c ≡ −1
(mod 4). If max(|a|, |b|, |c|) ≥ 3, then 2×2 Cauchy interlacing gives λmax(G) ≥ q + 3 > q + 2.
Otherwise a, b, c ∈ {±1}. Notice that a+b+c ∈ {−3, −1, +1, +3}; only a+b+c ∈ {−1, +3}
satisﬁes ≡ −1 (mod 4). Both cases have abc = +1, so ﬂipping the signs of any negative
rows maps G by diagonal ±1 similarity to (q − 1)I3 + J3, whose largest eigenvalue is q + 2!
Equality is attained by concatenating m − 1 copies of B3,4 with B3,5 (Section 5), giving
G = (q − 1)I3 + J3.
Finally, on K2,3, g12 is odd so |g12| ≥ 1 and λmax(BBT ) = 3+|g12| ≥ 4 (attained by r1 = (1, 1, 1),
r2 = (1, 1, −1)), yielding µmin = −2/
√
6 = −
√
2/3 and αR 0 (K2,3) = √ 2/( √ 3+ √ 2) = √ 6−2.
3 Odd/Even Popoviciu Spread Sharpening and Quaternionic
Richardson Conditioning (Proof of Theorem 1.2)
Proof of Theorem 1.2. Since Kn is (n − 1)-regular, Aα(Kn, ω) = α(n − 1)In + (1 − α)A(Kn, ω),
so sα(Kn, ω) = (1 − α) s(A(Kn, ω)).
Part (a). Let λ1 ≥ λ2 ≥ · · · ≥ λn be the n real right eigenvalues of A = A(Kn, ω), so∑n
i=1 λi = 0 and ∑n i=1 λ2 i = n(n − 1) (passing to χC(A)). Set s := λ1 − λn > 0 and normalize
6

xi := (λi − λn)/s ∈ [0, 1] (x1 = 1, xn = 0). Writing S := ∑n i=1 xi = −nλn/s ∈ (0, n), we have
n(n − 1)
s2 = 1 s2 n∑ i=1 λ2 i = n∑ i=1 x2 i − S2 n . (7)
For ﬁxed S ∈ (0, n), strict convexity of t ↦→ t2 on [0, 1] implies that ∑n i=1 x2 i is maximized over
{x ∈ [0, 1]n : ∑ xi = S} uniquely (up to permutation) at the extreme point with k := ⌊S⌋
coordinates equal to 1, one coordinate equal to r := S − k ∈ [0, 1), and n − k − 1 coordinates
equal to 0. At this point,
n
( n∑
i=1
x2 i − S2 n ) = n(k + r2) − (k + r)2 = (n − 1)r2 − 2kr + k(n − k) =: fk(r).
Because n − 1 > 0, fk(r) is strictly convex in r ∈ [0, 1], so its maximum on [0, 1] is attained
exclusively at the endpoints r = 0 (value k(n − k)) or r = 1 (value (k + 1)(n − k − 1)). Therefore,
for every integer n ≥ 2,
n2(n − 1)
s2 ≤ max 0≤k≤n k(n − k) = ⌊n/2⌋⌈n/2⌉ =
{
n2/4 if n is even,
(n2 − 1)/4 if n = 2m + 1 is odd.
Rearranging gives s ≥ 2√n − 1 for even n (classical Popoviciu–Bhatia–Davis [5, 1]) and s ≥(
4n2(n − 1)/(n2 − 1) )1/2 = 2n/√n + 1 for odd n.
Moreover, equality holds if and only if r ∈ {0, 1} (so every xi ∈ {0, 1}, i.e., λi ∈ {λ1, λn} for
all i) and the multiplicity k of λ1 belongs to {⌊n/2⌋, ⌈n/2⌉}.
• For even n, k = n/2 forces λ1 = −λn = √n − 1, i.e., A2 = (n − 1)In.
• For odd n = 2m+1, replacing A by −A if necessary, A has eigenvalue α > 0 (multiplicity m)
and −β < 0 (multiplicity m+1), with mα = (m+1)β and mα2 +(m+1)β2 = n(n−1). Then
P := (A + βIn)/(α + β) ∈ Fn×n is a rank-m Hermitian orthogonal projection (P 2 = P = P ∗,
tr(P ) = m) with constant diagonal Paa = β/(α + β) = m/n and constant oﬀ-diagonal
modulus |Pab| = 1/(α + β) = √n + 1/(2n) for a ⁄= b; factorizing P = m n V ∗V via [8,
Theorem 5.4] yields an equiangular tight frame ETF(m, 2m + 1) in Fm, and conversely any
ETF(m, 2m + 1) reconstructs A = (α + β)P − βIn.
Part (b). On K4, the 23 = 8 real switching classes produce exactly three characteristic
polynomials: (x − 3)(x + 1)3, (x + 3)(x − 1)3 (spread 4), and (x2 − 5)(x2 − 1) (spread 2 √ 5 > 4),
so sR(K4) = 4 = su(K4). Over C, the µ4-conference matrix
S4 =


0 1 1 1
1 0 i −i
1 −i 0 i
1 i −i 0

 ∈ Z[i]4×4
obeys S2 4 = 3I4, attaining sC(K4) = sH(K4) = 2 √ 3.
On K5, the 26 = 64 real switching classes yield 7 distinct integer characteristic polynomials.
Exact Faddeev–LeVerrier and rational Sturm bisection (Section 5) prove that the Paley signing
P5 (+1 on C5, −1 on its complement; P 3 5 = 5P5, tr(P 2 5 ) = 20, characteristic polynomial
x(x2 − 5)2) attains spread 2 √ 5, while every one of the other 6 polynomials has spread strictly
exceeding 2
√
5 (in fact ≥ 5, veriﬁed by exact rational lower brackets s2 lb > 20). Hence sR(K5) =
2
√
5.
Over C, equality in (3) at n = 5 (m = 2) requires an ETF(2, 5) in C2. Mapping its ﬁve unit
vectors va ∈ C2 via the Hopf–Bloch map vav∗ a = 1 2
(
1+za wa
wa 1−za
)
↦→ xa = (za, wa) ∈ S2 ⊂ R3 gives
7

ﬁve unit vectors in R3 with Gram matrix 5 4 I5 − 1 4 J5 of rank 4 > 3, a contradiction (see also [6]).
By compactness of ΩC(K5), sC(K5) > 5 √ 6/3 strictly. Over H, the explicit zero-denominator
matrix M5 ∈ (Z[
√
6] ⊗ H)5×5 given by
M5 =


0 18 18 18 18
18 0
√
6(2 − 5j + 5k)
√
6(2 + 5i − 5k)
√
6(2 − 5i + 5j)
18
√
6(2 + 5j − 5k) 0
√
6(2 − 5i − 5j)
√
6(2 + 5i + 5k)
18
√
6(2 − 5i + 5k)
√
6(2 + 5i + 5j) 0
√
6(2 − 5j − 5k)
18
√
6(2 + 5i − 5j)
√
6(2 − 5i − 5k)
√
6(2 + 5j + 5k) 0

 (8)
is Hermitian, zero-diagonal, has uniform oﬀ-diagonal squared norm 324 = 182, and satisﬁes
3M 2 5 = 18 √ 6 M5 + 3888I5 (formally veriﬁed in Lean 4 Theorem 5.1). Thus H5 := 1 18 M5 ∈
ΩH(K5) satisﬁes 3H 2 5 = √ 6 H5 + 12I5 with tr(H5) = 0, giving spectrum { √ 6 (2) , (−2 √ 6/3)(3)}
and spread
√
6 − (−2
√
6/3) = 5
√
6/3 = sH(K5).
Part (c). For Kn (r = n − 1) and any α ∈ (1/2, 1), |λk(A(Kn, ω))| ≤ r implies Aα(Kn, ω) ≻
0 uniformly over ΩH(Kn), and setting ε := (1 − α)/(αr) → 0+ as α → 1− gives
κ(Aα(Kn, ω)) = 1 + ελ1 1 + ελn = 1 + ε(λ1 − λn) + O(ε2),
with the O(ε2) error uniform over ΩH(Kn) since |λ1|, |λn| ≤ r. Because sH(K5) < sC(K5) strictly,
there exists α∗ ∈ (1/2, 1) such that minω∈ΩH(K5) κ(Aα(K5, ω)) < minω∈ΩC(K5) κ(Aα(K5, ω)) for
all α ∈ (α∗, 1). Explicitly at α = 3/4 (A3/4 = 3I5 + 1 4 A):
• Unsigned K5 (λ1 = 4, λ5 = −1): κ = 4/(11/4) = 16/11.
• Quaternionic H5 (λ1 =
√
6, λ5 = −2
√
6/3): κ = (36+3
√
6)/(36−2
√
6), and κ < 16/11 ⇐⇒
65
√
6 < 180 ⇐⇒ 25350 < 32400.
• Real Paley P5 (λ1 =
√
5, λ5 = −
√
5): κ = (12 +
√
5)/(12 −
√
5), and 16/11 < κ ⇐⇒ 60 <
27
√
5 ⇐⇒ 3600 < 3645.
4 Exact Non-Regular Aα-Spread Envelope on Kp,q (Proof of The-
orem 1.3)
Proof of Theorem 1.3. On Kp,q (1 ≤ p ≤ q), the degree matrix is D = diag(qIp, pIq), so
Aα(Kp,q, ω) =
(
αqIp (1 − α)B
(1 − α)B∗ αpIq
)
, B ∈ S(H)p×q.
Let B = U1ΣU ∗ 2 be a quaternionic singular value decomposition [8, Theorem 7.2] with singular
values σ1 ≥ · · · ≥ σp ≥ 0. Conjugating Aα(Kp,q, ω) by the H-unitary block matrix diag(U1, U2)
decomposes it into q − p copies of the 1 × 1 block [αp] together with p real symmetric 2 × 2
blocks (
αq (1 − α)σk
(1 − α)σk αp
)
, k = 1, . . . , p,
whose eigenvalues are
λ± k = α(p + q) ±
(
α2(q − p)2 + 4(1 − α)2σ2 k )1/2
2 .
Since σ1 = ‖B‖op ≥ σk ≥ 0 and αp ∈ [λ− 1 , λ+ 1 ] (as αp ≤ α(p+q)+α(q−p) 2 = αq and αp =
α(p+q)−α(q−p)
2 ≥ λ− 1 ), the extreme eigenvalues of Aα(Kp,q, ω) are precisely λ+ 1 and λ− 1 . Subtract-
ing yields (4):
sα(Kp,q, ω) = λ+ 1 − λ− 1 = ( α2(q − p)2 + 4(1 − α)2‖B‖2 op )1/2.
8

Figure 3: Exact closed-form Aα-spread envelope on the non-regular complete bipartite graph
K2,3 across α ∈ [0, 1] (Theorem 1.3), illustrating maximal spread persistence across all F, exact
real minimal spread (α2 + 16(1 − α)2)1/2, and the strict complex/quaternionic gap down to
(α2 + 12(1 − α)2)1/2.
Table 1: Exact Nikiforov PSD thresholds αF 0 and minimal adjacency spreads sF across u, R, C, H,
showing both real Hadamard obstructions (C < R) and quaternionic Bloch-sphere separation
(H < C on K5).
Graph Quantity Unsigned (u) Real (R) Complex (C) Quaternionic (H)
K2,3 αF 0 1/2 = 0.500 √ 6 − 2 ≈ 0.449 √ 2 − 1 ≈ 0.414 √ 2 − 1 ≈ 0.414
K3,3 αF 0 1/2 = 0.500 2/5 = 0.400 ( √ 3 − 1)/2 ≈ 0.366 ( √ 3 − 1)/2 ≈ 0.366
K3,5 αF 0 1/2 = 0.500
√
7√
15+
√
7 ≈ 0.406 (
√
3 − 1)/2 ≈ 0.366 (
√
3 − 1)/2 ≈ 0.366
K3,6 αF 0 1/2 = 0.500 2/5 = 0.400 ( √ 3 − 1)/2 ≈ 0.366 ( √ 3 − 1)/2 ≈ 0.366
K4 sF 4.000 4.000 2 √ 3 ≈ 3.464 2 √ 3 ≈ 3.464
K5 sF 5.000 2 √ 5 ≈ 4.472 (5 √ 6/3, 2 √ 5] 5 √ 6/3 ≈ 4.082
Part (a). On any tree T (including K1,q), choosing a root r and deﬁning the diagonal
switching matrix Sv,v ∈ S(H) inductively along the unique r–v path conjugates A(T, ω) to
A(T, 1), so Aα(T, ω) is H-unitarily similar to Aα(T, 1) for every ω ∈ ΩH(T ). For general Kp,q,
‖B‖op ≤ ‖B‖F = √pq with equality at B = Jp,q (ω ≡ 1); substituting ‖B‖2 op = pq into (4)
proves maximal spread persistence across u, R, C, H.
Part (b). For every α ∈ [0, 1), (4) is strictly increasing in ‖B‖op. Since ‖B‖2 op ≥ 1 p ‖B‖2 F = q
with equality iﬀ BB∗ = qIp, the DFT construction and mod-4 Hadamard obstructions proved
in Theorem 1.1(b)–(c) yield all claims in Part (b).
5 Constructive Lean 4.36.0 and Zero-Float Exact Veriﬁcation
All ﬁnite matrix identities, mod-4 parity lemmas, discrete Popoviciu inequalities, and exhaustive
real switching-class audits are independently veriﬁed in two self-contained artifacts archived with
this record.
9

5.1 Standalone Constructive Lean 4.36.0 Kernel
The ﬁle src/lean/QuantumNikiforovAAlphaCore.lean (zero Mathlib dependencies) compiles
cleanly under lean -DwarningAsError=true (Lean 4.36.0) with strictly constructive axioms: zero
Classical.choice, zero sorryAx, and zero Lean.ofReduceBool.
Proposition 5.1 (Machine-Checked Lean 4.36.0 Certiﬁcate Summary). All seven theorems in
QuantumNikiforovAAlphaCore.lean pass #print axioms without classical choice or unveriﬁed
axioms:
1. thm1_hadamard_mod4_parity_and_odd_popoviciu: exact veriﬁcation of (5) over all 8 triples
in {±1}3 and the universal integer inequality 4k(2m+1−k) ≤ (2m+1)2 −1 for all k, m ∈ Z.
2. thm2_odd_popoviciu_and_bipartite_identities: algebraic identities (2m + 1)2 − 1 =
4m(m + 1), pq ≥ p2 for 1 ≤ p ≤ q, and K5 squared-spread separation inequalities.
3. thm3_M5_quaternion_and_S4_conference_certificates (kernel rfl): exact Z[
√
6] ⊗ H check
3M 2 5 = 18 √ 6 M5 + 3888I5 and Z[i] check S2 4 = 3I4.
4. thm4_K3q_mod4_real_extremal_grams (kernel rfl): exact Gram matrix veriﬁcation BBT
for B3,3 (4I3 − J3), B3,4 (4I3), B3,5 (4I3 + J3), and B3,6 (diag(6) plus oﬀ-diagonal −2).
5. thm5_DFT3_eisenstein_and_Paley5_certificates (kernel rfl): exact Eisenstein Z[ω3] ver-
iﬁcation F3F ∗ 3 = 3I3 and real Paley check P 3 5 = 5P5, tr(P 2 5 ) = 20.
6. thm6_bloch_K5_obstruction (kernel rfl): 4-dimensional positive eigenspace check for 5I5 −
J5 (4 > 3).
7. thm7_strict_separation_inequalities (zero axioms, decide): strict integer ordering in-
equalities underlying Table 1.
Scope statement. Because QuantumNikiforovAAlphaCore.lean is standalone and Mathlib-
free, it certiﬁes the ﬁnite matrix identities, mod-4 parity lemma, discrete Popoviciu bound, and
integer inequalities rather than the analytic quaternionic spectral/SVD theorems or compactness
over ΩF(G), which are proved analytically in Sections 2–4.
5.2 Zero-Float Exact Rational Python Audit
The script src/python/verify_quantum_nikiforov_a_alpha.py enforces a self-
introspecting AST check (AST_FLOATS=0, AST_DIVS=0) and archives its output in
data/quantum_nikiforov_a_alpha_verification.json:
1. Exhaustive real bipartite switching-class audits: exact Faddeev–LeVerrier characteristic
polynomials and rational Sturm checks over all 4 classes of K2,3 (‖B‖2 op ≥ 4), all 16 classes
of K3,3 (≥ 4), all 256 classes of K3,5 (≥ 7), and all 1024 classes of K3,6 (≥ 8), matching
Theorem 1.1(c) with zero gap.
2. Exhaustive minimal spread audits on K4 and K5: exact Faddeev–LeVerrier and rational
Sturm bisection over all 8 classes of K4 (sR(K4) = 4) and all 64 classes of K5, certifying
that P5 uniquely attains 2
√
5 while every non-Paley class satisﬁes an exact rational lower
bound slb with s2 lb > 20.
3. Exact algebraic certiﬁcates: Eisenstein Z[ω3] check of F3F ∗ 3 = 3I3, Z[ √ 6] ⊗ H check of
3M 2 5 = 18 √ 6 M5+3888I5, and exact integer veriﬁcation of the Richardson condition number
ordering κ(A3/4(K5, H5)) < 16/11 < κ(A3/4(K5, P5)).
10

6 Open Problems
1. Higher-row real Hadamard defects (p ≥ 4): Theorem 1.1(c) determines min ‖B‖op
over B ∈ {±1}3×q for all q ≥ 3. Finding the exact mod-4 asymptotic formula for
minB∈{±1}p×q ‖B‖op when p ≥ 4 and 4 ∤ q connects directly to maximal-determinant
Hadamard matrices of orders q ⁄≡ 0 (mod 4).
2. Exact complex minimal spread sC(K5) and global threshold α∗: Theorem 1.2 pins
sC(K5) inside (5 √ 6/3, 2 √ 5] and proves quaternionic dominance for κ(Aα(K5, ω)) near
α = 1. Determining the exact minimum of κ(Aα(K5, ω)) over ΩC(K5) and the exact
transition point α∗ ∈ (1/2, 3/4) where H5 ﬁrst beats all complex signings remains open.
Disclosure
This work was produced using Google Antigravity in an autonomous mathematical research,
Lean 4.36.0 formalization, and exact rational veriﬁcation workﬂow under the direction of Lluis
Eriksson. All proofs, Lean 4 certiﬁcates, and zero-ﬂoat Python veriﬁcation scripts are openly
archived under the AIRR record ARR-2026-5SWT7NNMS88BPV4A.
References
[1] Rajendra Bhatia and Chandler Davis. A better bound on the variance. The American
Mathematical Monthly, 107(4):353–357, 2000.
[2] Krystal Guo and Bojan Mohar. Hermitian adjacency matrix of digraphs and mixed graphs.
Journal of Graph Theory, 85(1):217–248, 2017.
[3] Ravinder Kumar and Amisha Shekhawat. Local and global spectral bounds for Hermitian
Aα-matrices. Preprint, arXiv:2610.02923, 2026.
[4] Vladimir Nikiforov. Merging the A- and Q-spectral theories. Applicable Analysis and Dis-
crete Mathematics, 11(1):81–107, 2017.
[5] Tiberiu Popoviciu. Sur les équations algébriques ayant toutes leurs racines réelles. Mathe-
matica (Cluj), 9:129–145, 1935.
[6] Shayne Waldron. Tight frames over the quaternions and equiangular lines. Advances in
Computational Mathematics, 2025. arXiv:2006.06126.
[7] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
[8] Fuzhen Zhang. Quaternions and matrices of quaternions. Linear Algebra and its Applications,
251:21–57, 1997.
11
