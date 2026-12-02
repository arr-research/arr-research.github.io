# Explicit Sparse Ternary Inversion, Exact Three-Eigenvalue Gram Spectrum, and Rational Lowdin Orthonormalization of Optimal-Eigenfunction Bases in Square-Order Paley Graphs

- **AIRR ID:** `ARR-2026-2CJ7TX3JG69BDSTV` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

De Bruyn, Goryainov, Xie, Yan, and Zullo (arXiv:2611.25727, November 2026) recently proved via multiplicative Fourier analysis that multiplicative translates of the shifted optimal (q+1)-support eigenfunction h(x) = f_1(x + 1) of the square-order Paley graph P(q^2) form a basis of C[F_{q^2}^*] whose square- and nonsquare-indexed halves span the two nonprincipal eigenspaces. Using an elementary affine-line inversion identity y = x^{-1} mapping supp(h_alpha)\{0} onto the affine F_q-line Tr(alpha y) = -1, we give a self-contained Fourier-free proof of their theorem together with an explicit sparse ternary inverse: letting T_{alpha,x} = 1_{Tr(alpha x^{-1})=0} denote the disjoint trace-zero line indicator, the basis matrix H_nz on F_{q^2}^* obeys (H_nz^T - T) H_nz = q I_{q^2-1} identically for every odd prime power q = p^r, yielding H_nz^{-1} = (1/q)(H_nz^T - T) in {-1/q, 0, +1/q} with exactly 2q - 1 nonzeros per row and proving invertibility over any field K if and only if char(K) != p. Second, we derive the exact three-term Bose-Mesner Gram matrices G_nz = q I - B_tilde + s s^T and G_sq = G_nsq = q I_m - B + 2 J_m (m = (q^2-1)/2), determining exact three-eigenvalue spectra {1, q, q^2}, exact determinants |det(H_nz)| = q^{q(q-1)/2} and det(G_sq) = q^{(q^2-q+2)/2}, exact Riesz condition number kappa_2 = q, and exact multiplicative Fourier magnitudes |h_hat(psi)| in {1, sqrt(q), q} for every character psi. Third, we obtain explicit closed-form formulas for the 3-valued biorthogonal dual basis D_sq = H_sq G_sq^{-1} and canonical Lowdin orthonormalization Q_sq = H_sq G_sq^{-1/2}, proving that Q_sq is purely rational over Q for every odd square q = r^2. Universal algebraic identities and finite-field certificates are machine-checked in standalone constructive Lean 4.36.0 (zero sorryAx, zero Classical.choice) and zero-float rational Python.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Explicit Sparse Ternary Inversion, Exact
Three-Eigenvalue Gram Spectrum, and Rational
Löwdin Orthonormalization of
Optimal-Eigenfunction Bases in Square-Order Paley
Graphs
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
De Bruyn, Goryainov, Xie, Yan, and Zullo (arXiv:2611.25727, November 2026) proved
via multiplicative Fourier analysis that multiplicative translates of the shifted optimal (q+1)-
support eigenfunction h(x) = f1(x + 1) of the square-order Paley graph P (q2) (q = pr an
odd prime power) form a basis of C
F× q2 whose square- and nonsquare-indexed halves form
bases of the two nonprincipal eigenspaces. Using an elementary aﬀine-line inversion identity
y = x−1 that maps supp(hα)\{0} onto the aﬀine Fq -line TrFq2 /Fq (αy) = −1, we obtain three
sharp structural theorems that both simplify and substantially strengthen their framework.
First, letting Tα,x := 1{Tr(αx−1 )=0} be the disjoint trace-zero line indicator, we prove that
the basis matrix Hnz on F× q2 obeys the exact sparse ternary inversion identity
(H T nz − T ) Hnz = qIq2 −1
for every odd prime power q = pr , yielding an explicit Fourier-free proof of linear inde-
pendence, an explicit ternary inverse H −1 nz = 1 q (H T nz − T ) ∈ {−1/q, 0, +1/q}(q2 −1)×(q2 −1)
with exactly 2q − 1 nonzeros per row, and an exact modular invertibility criterion: the
translates form a basis over an arbitrary field K if and only if char(K) ⁄= p. Second, we
determine the exact Bose–Mesner Gram matrices Gnz = qIq2 −1 − ~B + ssT on F× q2 and
Gsq = Gnsq = qIm − B + 2Jm (m = (q2 − 1)/2) on P (q2), yielding exact three-eigenvalue
spectra {1,q,q2}, exact determinants | det(Hnz)| = q(q 2) and det(Gsq) = q(q2 −q+2)/2, exact
ℓ2-condition number κ2 = q, and exact multiplicative Fourier magnitudes |ˆh(ψ)| ∈ {1, √q,q}
for every character ψ ∈ ˆF× q2 . Third, we derive closed-form Bose–Mesner formulas for the
3-valued biorthogonal dual basis Dsq = HsqG−1 sq (entries in {1/q2, −(q − 1)/q2, (q + 1)/q2})
and for the canonical Löwdin orthonormalization Qsq = HsqG−1/2 sq , proving that Qsq is
purely rational over Q whenever q = r2 is an odd square. All universal Bose–Mesner iden-
tities, rational Löwdin factorizations, and concrete finite-field certificates (P (9) through
P (169) including F81) are verified in standalone constructive Lean 4.36.0 (zero sorryAx,
zero Classical.choice) and zero-float exact rational Python.
1 Introduction
Let q = pr be an odd prime power (p an odd prime, r ≥ 1), and let Fq2 be the finite field of
order q2 [4]. The Paley graph of square order P (q2) has vertex set Fq2 , with distinct vertices
x,y ∈ Fq2 adjacent if and only if x − y is a nonzero square in F× q2 . It is a self-complementary
1
AIRR.SCIENCE  ·  ARR-2026-2CJ7TX3JG69BDSTV v1  [Mathematics]  2 Dec 2026

strongly regular graph with parameters (q2, (q2 − 1)/2, (q2 − 5)/4, (q2 − 1)/4) and adjacency
eigenvalues k = (q2 − 1)/2 (multiplicity 1), r+ = (q − 1)/2, and r− = −(q + 1)/2 (each of
multiplicity m := (q2 − 1)/2) [1].
Goryainov, Kabanov, Shalaginov, and Valyuzhenich [3] established that the minimum pos-
sible support size of any nonzero nonprincipal eigenfunction of P (q2) is q + 1, achieved by an
explicit optimal eigenfunction f1 : Fq2 → {−1, 0, 1} supported on the norm-one subgroup
N1 :=
{
u ∈ F× q2 : Nm(u) = uq+1 = 1 }
and taking alternating values +1 and −1 on the two cosets of the index-2 subgroup of N1:
fixing a generator g of F× q2 , N1 = {gk(q−1) : 0 ≤ k ≤ q}, and ηN1 (gk(q−1)) := (−1)k defines the
unique quadratic character of N1 (independent of the choice of g). Very recently, De Bruyn,
Goryainov, Xie, Yan, and Zullo [2] shifted f1 additively to h(x) := f1(x + 1) and considered
the q2 − 1 multiplicative translates hα(x) := h(α−1x) (α ∈ F× q2 ). Using multiplicative Fourier
analysis over C, they proved that {hα|F× q2 : α ∈ F× q2 } forms a basis of C F× q2 , and that the square-
and nonsquare-indexed translates {hα : α ∈ S} and {hα : α ∈ F× q2 \ S} form bases of the two
nonprincipal eigenspaces of P (q2).
Despite establishing basisness, multiplicative Fourier analysis leaves open several fundamen-
tal algebraic and spectral questions: What is the explicit inverse of the basis matrix? Over
which fields K of positive characteristic does basisness persist? What are the exact Gram ma-
trix, determinant, Riesz bounds, and ℓ2-condition number of these optimal-eigenfunction bases?
Can an arbitrary Paley eigenfunction be expanded or orthonormalized in closed algebraic form
without dense matrix inversion? In this paper we resolve all of these questions completely via
a short aﬀine-line incidence argument.
Definition 1.1 (Shifted Optimal Eigenfunctions, Basis Matrices, and Trace-Zero Indicator).
Let q = pr be an odd prime power, m := (q2 − 1)/2, and let χ : F× q2 → {±1} denote the quadratic
character of F× q2 , with S := {x ∈ F× q2 : χ(x) = +1} the subgroup of squares and N := F× q2 \ S the
coset of nonsquares. Write Tr(z) := z + zq ∈ Fq and Nm(z) := zq+1 ∈ Fq for the relative trace
and norm of Fq2 /Fq. Define f1(u) := ηN1 (u) for u ∈ N1 and 0 otherwise, h(x) := f1(x + 1),
and hα(x) := h(α−1x) for α ∈ F× q2 . We define:
(i) the (q2 − 1) × (q2 − 1) basis matrix Hnz on F× q2 with (Hnz)x,α := hα(x);
(ii) the q2 × m eigenspace basis matrices Hsq and Hnsq on Fq2 with columns {hα : α ∈ S} and
{hα : α ∈ N };
(iii) the (q2 − 1) × (q2 − 1) trace-zero line indicator T with Tα,x := 1 if Tr(αx−1) = 0 and 0
otherwise;
(iv) the F× q -coset block-ones matrices ~Bα,β := 1{αβ−1∈F× q } on F× q2 (isomorphic to Iq+1 ⊗ Jq−1)
and Bα,β := 1{αβ−1∈F× q } on S (isomorphic to I(q+1)/2 ⊗ Jq−1), together with the quadratic-
character vector s ∈ {±1}
F× q2 defined by sα := χ(α).
1.1 Main Results
Theorem 1.1 (Explicit Sparse Ternary Inversion and Exact Modular Criterion). For every odd
prime power q = pr:
(a) Disjoint-Support Sparse Ternary Inverse: The matrices H T nz and T have completely
disjoint supports, every entry of H T nz − T lies in {−1, 0, +1} with exactly 2q − 1 nonzeros
per row ( q−1 2 entries +1 and 3q−1 2 entries −1), and
(
H T nz − T ) Hnz = Hnz ( H T nz − T ) = qIq2−1. (1)
2

Consequently H −1 nz = 1 q (H T nz − T ) ∈ {− 1 q , 0, + 1 q }(q2−1)×(q2−1).
(b) Exact Sign Identification of Eigenspaces: Every column of Hsq is an eigenfunction
of P (q2) for eigenvalue θsq = q−1 2 if q ≡ 3 (mod 4) and θsq = − q+1 2 if q ≡ 1 (mod 4), while
every column of Hnsq is an eigenfunction for θnsq = −1 − θsq. Moreover, H T sqHnsq = 0.
(c) Exact Modular Invertibility Criterion: Over any field K, the translates {hα|F× q2 : α ∈
F× q2 } form a basis of K F× q2 if and only if char(K) ⁄= p.
Theorem 1.2 (Exact Bose–Mesner Gram Matrix, Spectrum, Determinant, and Fourier Mag-
nitudes). For every odd prime power q with m = (q2 − 1)/2:
(a) Exact Gram Matrices: The Gram matrices on F× q2 and on both eigenspaces of P (q2)
lie in 3-dimensional Bose–Mesner algebras:
Gnz := H T nzHnz = qIq2−1 − ~B + ssT , Gsq := H T sqHsq = Gnsq = qIm − B + 2Jm.
(b) Exact Three-Eigenvalue Spectra, Determinants, and Condition Numbers:
spec(Gnz) =
{
1(q), q(q2−q−2), q2 (1)} , | det(Hnz)| = q(q 2),
spec(Gsq) = spec(Gnsq) =
{
1((q−1)/2), q((q2−q−2)/2), q2 (1)} , det(Gsq) = q(q2−q+2)/2,
with exact ℓ2-condition numbers κ2(Hnz) = κ2(Hsq) = κ2(Hnsq) = q.
(c) Exact Multiplicative Fourier Magnitudes: For every multiplicative character ψ ∈
ˆF× q2 , the multiplicative Fourier transform ˆh(ψ) := ∑ x∈F× q2 h(x)ψ(x) satisfies
|ˆh(ψ)| =



q if ψ = χ (explicitly ˆh(χ) = (−1)(q+1)/2q),
1 if ψ ⁄= χ and ψ|F× q ≡ 1 (q characters), √q if ψ|F× q ⁄≡ 1 (q2 − q − 2 characters).
Theorem 1.3 (Closed-Form Dual Basis, Rational Löwdin Orthonormalization, and Weight
Conditioning). For every odd prime power q with m = (q2 − 1)/2:
(a) Closed-Form Biorthogonal Dual Basis: The exact Gram inverses are
G−1 nz = 1 qIq2−1 + 1 q ~B − 1 q2 ssT , G−1 sq = 1 qIm + 1 qB − 2 q2 Jm.
Consequently, every eigenfunction f ∈ Eθsq has the exact O(1)-formula expansion f =∑
α∈S cαhα with
cα = 1 q ⟨hα,f ⟩ + 1 q ∑
β∈αF× q
⟨hβ ,f ⟩ − 2 q2 ∑ β∈S ⟨hβ ,f ⟩,
and the dual biorthogonal basis Dsq := HsqG−1 sq is strictly 3-valued with entries in
{1/q2, −(q − 1)/q2, (q + 1)/q2}.
(b) Closed-Form Canonical Löwdin Orthonormalization and Odd-Square Rational-
ity: The canonical symmetric Löwdin orthonormalization [5] Qsq := HsqG−1/2 sq is given
explicitly without matrix diagonalization by
G−1/2 sq = 1√qIm + 1 − 1/√q q − 1 B − 2 q(q + 1) Jm.
3

0 6 12 18 23
Shift index j (γ = gj)
0
6
12
18
23 Field element i (x = gi)
(a) Basis Matrix Hnz on × 25 (q = 5 nonzeros/col)
0 6 12 18 23
Field element i (x = gi)
0
6
12
18
23 Shift index j (α = gj)
(b) Exact Ternary Inverse 5H−1 nz = HT nz − T (2q − 1 = 9/row)
−1
0
1
Matrix entry value in {−1, 0, + 1}
Disjoint-Support Sparse Ternary Inversion (HT nz − T) Hnz = qIq2 − 1 on P(25)
Figure 1: Visual verification of Theorem 1.1(a) on P (25) (q = 5, order 24). (a) The multiplica-
tive circulant basis matrix Hnz on F× 25 (q = 5 nonzeros per column). (b) Its exact scaled sparse
ternary inverse 5H −1 nz = H T nz − T ∈ {−1, 0, +1}24×24 (2q − 1 = 9 nonzeros per row: 2 entries +1
and 7 entries −1, disjointly combining H T nz with −T ).
In particular, whenever q = r2 is an odd square (r = ps, e.g. q = 9, 25, 49,... ), √q = r ∈ Z
simplifies 1−1/r r2−1 = 1 r(r+1) , so Qsq ∈ Qq2×m is a purely rational orthonormal eigenbasis of
P (r4)!
(c) Origin-Weight Conditioning: Weighting the origin x = 0 by w0 ≥ 0 yields the weighted
Gram matrix Gsq(w0) = qIm − B + (1 + w2 0)Jm, whose eigenvalues are 1 (multiplicity
(q−1)/2), q (multiplicity (q2 −q−2)/2), and 1+(1+w2 0)m (multiplicity 1), giving condition
number κ2(w0) =
√
1 + (1 + w2 0)(q2 − 1)/2. Because the F× q -coset eigenvalue λ = 1 is
independent of w0, κ2(w0) is uniquely minimized at w0 = 0 (κ2(0) =
√
(q2 + 1)/2 ≈
q/
√
2).
2 Aﬀine-Line Inversion and Proofs of Theorems 1.1 and 1.2
Everything flows from two elementary identities in F× q2 under multiplicative inversion y = x−1.
Lemma 2.1 (Aﬀine-Line Support and Quadratic-Character Sign Identity). Let α,x ∈ F× q2 .
Then:
(i) x ∈ supp(hα) \ {0} if and only if Tr(αx−1) = −1.
(ii) Whenever Tr(αx−1) = −1, we have α−1x + 1 = −αq−1x1−q ∈ N1 and
hα(x) = ηN1 (α−1x + 1) = (−1)(q+1)/2 χ(α−1x). (2)
Proof. By definition, x ∈ supp(hα) \ {0} iff α−1x + 1 ∈ N1 \ {1}, i.e., (α−1x + 1)(α−qxq + 1) = 1.
Expanding and cancelling 1 gives α−(q+1)xq+1 + α−1x + α−qxq = 0. Since x ⁄= 0, multiplying
by αq+1x−(q+1) gives 1 + αqx−q + αx−1 = 0, i.e., Tr(αx−1) = −1. This proves (i).
For (ii), write αx−1 + αqx−q = −1 and multiply by α−1x: we obtain 1 + αq−1x1−q = −α−1x,
hence α−1x + 1 = −αq−1x1−q. Notice that for any z = gk ∈ F× q2 , zq−1 = gk(q−1) ∈ N1
4

obeys ηN1 (zq−1) = (−1)k = χ(z); in particular, −1 = g q+1 2 (q−1) obeys ηN1 (−1) = (−1)(q+1)/2.
Applying the homomorphism ηN1 to α−1x + 1 = (−1) · (αx−1)q−1 yields
hα(x) = ηN1 (−1) ηN1
(
(αx−1)q−1) = (−1)(q+1)/2 χ(αx−1) = (−1)(q+1)/2 χ(α−1x),
since χ(z−1) = χ(z).
Lemma 2.2 (Pairwise Intersection of Aﬀine and Homogeneous Fq-Lines). For every pair α,β ∈
F× q2 :
(H T nzHnz)α,β = qδα,β + 1{αβ−1 /∈F× q } χ(αβ), (3)
(THnz)α,β = 1{αβ−1 /∈F× q } χ(αβ). (4)
Proof. Identify Fq2 with the 2-dimensional Fq-vector space F2 q . For each γ ∈ F× q2 , the linear
functional y ↦→ Tr(γy) is nonzero, so Lγ := {y ∈ Fq2 : Tr(γy) = −1} is an aﬀine Fq-line of
cardinality q (not passing through 0, hence Lγ ⊂ F× q2 ), and L0 γ := {y ∈ F× q2 : Tr(γy) = 0} is the
punctured homogeneous line of cardinality q − 1 strictly parallel to Lγ .
For (3): if α = β, (H T nzHnz)α,α = |Lα| = q. If α ⁄= β and αβ−1 ∈ F× q , then Tr(βy) =
(βα−1) Tr(αy) so Lα and Lβ are distinct parallel aﬀine lines with Lα ∩ Lβ = ∅, giving inner
product 0. If αβ−1 /∈ F× q , then α and β are Fq-linearly independent, so Lα ∩ Lβ = {y0} is a
singleton (x0 := y−1 0 ∈ F× q2 ). By Lemma 2.1(ii),
hα(x0) hβ (x0) =
(
(−1)(q+1)/2)2 χ(α−1x0) χ(β−1x0) = χ(α−1β−1x2 0) = χ(αβ).
This proves (3).
For (4): (THnz)α,β = ∑ y∈L0α∩Lβ hβ (y−1). If αβ−1 ∈ F× q , then L0 α and Lβ are parallel and
disjoint, giving 0. If αβ−1 /∈ F× q , then L0 α ∩ Lβ = {y0} is a singleton (x0 := y−1 0 ∈ F× q2 ). Since
Tr(αy0) = 0, we have αx−1 0 +αqx−q 0 = 0, whence x1−q 0 = −α1−q. Substituting into Lemma 2.1(ii)
gives
β−1x0 + 1 = −βq−1x1−q 0 = −βq−1(−α1−q) = (βα−1)q−1.
Applying ηN1 directly (with no factor of −1!) yields
hβ (x0) = ηN1
(
(βα−1)q−1) = χ(βα−1) = χ(αβ),
establishing (4).
Proof of Theorem 1.1. (a) Because Lα and L0 α are disjoint for every α ∈ F× q2 , H T nz and T have
disjoint supports; thus every entry of H T nz − T lies in {−1, 0, +1}. In each row α, T contributes
q − 1 entries equal to −1, while H T nz contributes q entries from N1 \ {1} (since ηN1 takes +1 on
(q + 1)/2 elements of N1 including 1, N1 \ {1} has (q − 1)/2 entries +1 and (q + 1)/2 entries
−1). In total, row α of H T nz − T has q−1 2 entries +1, q+1 2 + (q − 1) = 3q−1 2 entries −1, and 2q − 1
nonzeros. Subtracting (4) from (3) gives (H T nz − T )Hnz = qIq2−1 immediately, and since both
factors are square over Q, left and right inverses coincide: Hnz(H T nz − T ) = qIq2−1.
(b) Since hα(0) = f1(1) = +1 for all α ∈ F× q2 , adding the x = 0 coordinate adds +1 to
every entry of (3). Because every element of F× q is a square in F× q2 (F× q ⊂ S), any α ∈ S and
β ∈ N automatically satisfy αβ−1 /∈ F× q and χ(αβ) = −1, so ⟨hα,hβ ⟩ = 1 + (−1) = 0; hence
H T sqHnsq = 0. To identify the eigenvalue of f1 (and hence of every translate hα, α ∈ S, since
x ↦→ αx − α is an automorphism of P (q2)), evaluate (Af1)(1): by Lemma 2.1(ii) with α = 1,
u − 1 ∈ S iff χ(u − 1) = +1, in which case f1(u) = h(u − 1) = (−1)(q+1)/2. When q ≡ 3
(mod 4), (−1)(q+1)/2 = +1, so the (q − 1)/2 elements of N1 \ {1} with f1(u) = +1 are precisely
the neighbors of 1 in N1, giving θsq = (q − 1)/2. When q ≡ 1 (mod 4), (−1)(q+1)/2 = −1, so the
5

3 5 7 9 11 13 17 19 23 25
Odd prime power q
0.0
0.2
0.4
0.6
0.8
1.0
Fraction of eigenspace dimension m = (q2 − 1)/2
(a) Exact Three-Eigenvalue Spectrum of Gsq = qIm − B + 2Jm
Bulk λ = q (mult. (q2 − q − 2)/2)
Coset λ = 1 (mult. (q − 1)/2)
Principal λ = q2 (mult. 1)
5 10 15 20 25
Odd prime power q
0
5
10
15
20
25
ℓ2-condition number κ2
(b) Exact ℓ2-Conditioning and Rational Lowdin Tightening
Full Paley basis κ2(Hsq) = q (w0 = 1)
Origin-dropped κ2(Hsq|× q2 ) = √ (q2 + 1)/2  (w0 = 0)
Closed-form Lowdin Qsq = HsqG−1/2 sq  (κ2 = 1)
Purely rational Lowdin (q = r2 ∈ {9, 25, … })
Figure 2: (a) Exact three-eigenvalue multiplicity distribution of Gsq = qIm −B +2Jm across odd
prime powers q ∈ [3, 25] (Theorem 1.2(b)). (b) Exact ℓ2-condition numbers κ2(Hsq) = q (w0 =
1), κ2(0) =
√
(q2 + 1)/2 (w0 = 0), and κ2(Qsq) = 1 via closed-form Löwdin orthonormalization,
highlighting the purely rational odd-square instances q = r2 ∈ {9, 25,... } (Theorem 1.3(b)–
(c)).
(q + 1)/2 elements of N1 \ {1} with f1(u) = −1 are precisely the neighbors of 1 in N1, giving
θsq = −(q + 1)/2. Multiplying by α ∈ N swaps P (q2) with its complement, sending θsq to
θnsq = −1 − θsq.
(c) If char(K) ⁄= p, then q = pr is invertible in K, so (1) exhibits an explicit inverse
q−1(H T nz − T ) over K. Conversely, by Theorem 1.2(b) below, | det(Hnz)| = q(q 2) = pr(q 2) in Z;
hence det(Hnz) ≡ 0 (mod p), so Hnz is singular over every field of characteristic p.
Proof of Theorem 1.2. (a) Because F× q ⊂ S, the vector sα = χ(α) is constant on every coset
of F× q , so sαsβ = +1 whenever αβ−1 ∈ F× q . Thus 1{αβ−1 /∈F× q }χ(αβ) = sαsβ − ~Bα,β , turning (3)
into Gnz = qIq2−1 − ~B + ssT . Restricting to α,β ∈ S (where sαsβ = +1) and adding +1
from x = 0 yields Gsq = qIm − B + 2Jm, and identically Gnsq = qIm − B + 2Jm on N (where
sαsβ = (−1)(−1) = +1).
(b) In Rq2−1, the commuting symmetric matrices Iq2−1, ~B ∼= Iq+1 ⊗ Jq−1, and ssT share
three orthogonal eigenspaces:
• span(s) (dim 1): ~Bs = (q −1)s and (ssT )s = (q2 −1)s, giving λ = q −(q −1)+(q2 −1) = q2;
• {v constant on F× q -cosets, sT v = 0} (dim (q + 1) − 1 = q): ~Bv = (q − 1)v and (ssT )v = 0,
giving λ = q − (q − 1) = 1;
• {v zero-sum on each F× q -coset} (dim (q + 1)(q − 2) = q2 − q − 2): ~Bv = (ssT )v = 0, giving
λ = q.
Hence det(Gnz) = 1q · qq2−q−2 · q2 = qq(q−1), so | det(Hnz)| = √ det(Gnz) = q(q 2) and κ2(Hnz) =√
q2/1 = q. Identically, on Rm with B ∼= I(q+1)/2 ⊗ Jq−1 and Jm: span(1m) (dim 1) has
λ = q − (q − 1) + 2m = q2; coset-constant vectors orthogonal to 1m (dim (q + 1)/2 − 1 =
(q − 1)/2) have λ = 1; and coset-zero-sum vectors (dim q+1 2 (q − 2) = q2−q−2 2 ) have λ = q. Thus
det(Gsq) = q(q2−q−2)/2 · q2 = q(q2−q+2)/2 and κ2(Hsq) = √ q2/1 = q.
(c) Since Hnz is a multiplicative group-circulant on F× q2 , Gnz = H T nzHnz is diagonalized by the
multiplicative characters ψ ∈ ˆF× q2 , with eigenvalue |ˆh(ψ)|2 on eigenvector ψ. Matching ψ against
6

0 10 20 30 40
Multiplicative character index k ∈ {0, … , 47}
0
1
2
3
4
5
6
7
8
Fourier magnitude | ̂ h(ψk)| ψ = χ49: | ̂ h| = 7
(a) Exact Multiplicative Fourier Spectrum on × 49 (q = 7)
Bulk | ̂ h(ψ)| = √ 7  (40 chars)
× 7 -trivial | ̂ h(ψ)| = 1 (7 chars)
2 3 5 7 11
Base field ℓ
0.0
0.2
0.4
0.6
0.8
1.0
Normalized rank rankℓ(Hnz)/(q2 − 1)
(b) Exact Modular Invertibility Criterion (char() ≠ p)
P(9) (p = 3, full dim 8)
P(25) (p = 5, full dim 24)
Figure 3: (a) Exact multiplicative Fourier magnitudes |ˆh(ψk)| ∈ {1, √ 7, 7} across all 48 charac-
ters of F× 49 (q = 7; Theorem 1.2(c)). (b) Exact modular rank of Hnz over Fℓ (ℓ ∈ {2, 3, 5, 7, 11})
on P (9) (p = 3, rank drops 8 → 5 uniquely at F3) and P (25) (p = 5, rank drops 24 → 14
uniquely at F5), confirming Theorem 1.1(c).
the three eigenspaces of Gnz in (b): ψ = χ spans span(s) (eigenvalue q2, and by Lemma 2.1(ii),
ˆh(χ) = ∑ x∈supp(h)\{0}(−1)(q+1)/2χ(x)2 = (−1)(q+1)/2q); the q characters ψ ⁄= χ trivial on F× q
are constant on F× q -cosets and orthogonal to χ (eigenvalue 1); and the remaining q2 − q − 2
characters nontrivial on F× q sum to zero on every F× q -coset (eigenvalue q).
3 Proof of Theorem 1.3: Dual Basis and Rational Löwdin Or-
thonormalization
Proof of Theorem 1.3. (a) Using the Bose–Mesner multiplication rules B2 = (q − 1)B, BJ =
JB = (q − 1)J, and J 2 = mJ (with 2m = q2 − 1), compute directly:
(qIm − B + 2Jm)(qIm + qB − 2Jm) = q2Im + ( q2 − q − q(q − 1) ) B
+
(
−2q + 2q + 2(q − 1) + 2q(q − 1) − 4m
)
Jm
= q2Im + 0 · B + ( 2(q2 − 1) − 2(q2 − 1) ) Jm = q2Im,
and identically (qI − ~B + ssT )(qI + q ~B − ssT ) = q2Iq2−1. For any f = Hsqc ∈ Eθsq , multiplying
on the left by G−1 sq H T sq gives c = G−1 sq H T sqf , yielding the stated O(1) expansion formula. To
establish the exact 3-valued structure of the dual basis Dsq = HsqG−1 sq , fix α ∈ S and define
vα ∈ Rq2 directly by
vα(0) := 1, vα(x) := q
(
hα(x) − Tα,x
)
+ 1 ∈ {−(q − 1), 1, q + 1} (x ∈ F× q2 ).
For every β ∈ F× q2 , note that ∑ x∈F× q2 hβ (x) = ∑ u∈N1\{1} ηN1 (u) = −ηN1 (1) = −1. Combining
this with the sparse ternary inversion identity (1) yields
⟨hβ ,vα⟩ = 1 + q
∑
x∈F× q2
(
hα(x) − Tα,x
)
hβ (x)
| {z }
= q δα,β
+
∑
x∈F× q2
hβ (x)
| {z }
= −1
= q2δα,β .
In particular, ⟨hβ ,vα⟩ = q2δα,β for every β ∈ S and ⟨hβ ,vα⟩ = 0 for every β ∈ N . Moreover, by
Theorem 1.1(a), ∑ x∈Fq2 vα(x) = 1 + q ( q−1 2 − 3q−1 2 ) + (q2 − 1) = q2 − q2 = 0, so vα ⊥ 1q2 and
7

Table 1: Zero-float exact verification across prime and prime-power square-order Paley graphs
P (q2) (q ∈ {3, 5, 7, 9, 11, 13}), including modular ranks and purely rational Löwdin orthonor-
malization on F81 (q = 9).
q n m (θsq, θnsq) nnz spec(Gsq) κ2 logq | det | Extra Certificate
3 9 4 (1, −2) 5 {1(1), 3(2), 9(1)} 3 3 Lean thm4; rankF3 = 5
5 25 12 (−3, 2) 9 {1(2), 5(9), 25(1)} 5 10 Lean thm5; rankF5 = 14
7 49 24 (3, −4) 13 {1(3), 7(20), 49(1)} 7 21 Full 48 × 48 (H T − T )H = 7I
9 81 40 (−5, 4) 17 {1(4), 9(35), 81(1)} 9 36 Rational Löwdin QT sqQsq = I40
11 121 60 (5, −6) 21 {1(5), 11(54), 121(1)} 11 55 Exact 3-valued dual Dsq
13 169 84 (−7, 6) 25 {1(6), 13(77), 169(1)} 13 78 Exact 3-valued dual Dsq
vα ⊥ Eθnsq . Since Rq2 = span(1q2 ) ⊕ Eθsq ⊕ Eθnsq , it follows that vα ∈ Eθsq . By uniqueness of
the biorthogonal dual basis in Eθsq , we conclude q2(Dsq)·,α = vα identically!
(b) In the orthogonal idempotent basis Eq2 = 1 m Jm, E1 = 1 q−1 B − 1 m Jm, Eq = Im − 1 q−1 B
of Gsq = q2Eq2 + 1 · E1 + qEq, the unique positive-definite inverse square root is
G−1/2 sq = 1 qEq2 + 1 · E1 + 1√qEq
= 1√qIm + 1 − 1/√q q − 1 B + ( 1 q − 1 ) 1 mJm = 1√qIm + 1 − 1/√q q − 1 B − 2 q(q + 1) Jm,
using 1−q qm = 2(1−q) q(q2−1) = − 2 q(q+1) . Setting Qsq := HsqG−1/2 sq yields QT sqQsq = G−1/2 sq GsqG−1/2 sq = Im.
When q = r2 (r an odd prime power), √q = r ∈ Z and 1−1/r r2−1 = 1 r(r+1) ∈ Q, so every entry of
G−1/2 r2 and Qsq is rational!
(c) With origin weight w0 ≥ 0, the weighted Gram matrix is Gsq(w0) = qIm −B +(1+w2 0)Jm.
On the same three orthogonal subspaces of Theorem 1.2(b), its eigenvalues are 1 (multiplicity
(q − 1)/2, independent of w0), q (multiplicity (q2 − q − 2)/2), and 1 + (1 + w2 0)m (multiplicity 1).
Hence κ2(w0) =
√
1 + (1 + w2 0)(q2 − 1)/2, which is strictly increasing in w0 ≥ 0 and uniquely
minimized at w0 = 0.
4 Constructive Lean 4.36.0 and Zero-Float Exact-Q Verification
All universal parametric algebraic identities and concrete finite-field certificates are machine-
verified by two independent strictly constructive artifacts:
1. Standalone Constructive Lean 4.36.0 (PaleyFourierBasisInversionCore.lean):
Compiles under lean-DwarningAsError=true with zero Mathlib imports, zero sorryAx,
zero Classical.choice, and zero Lean.ofReduceBool (audited via #print axioms on
all six theorems). Theorems thm1 and thm2 prove the universal parametric Bose–Mesner
inverses and cubic minimal polynomials for Gsq (all odd q = 2t + 1) and Gnz (all q ∈ Z);
thm3 proves the universal zero-denominator rational Löwdin square-root identity Gr2 S2 r =
L2I for ALL odd squares q = r2; thm4 and thm5 verify the exact sparse ternary inverses,
disjoint supports, Gram matrices, orthogonality, and Paley eigenspaces on P (9) (q ≡ 3
(mod 4)) and P (25) (q ≡ 1 (mod 4)); and thm6 proves the universal multiplicity, trace,
and determinant-exponent identities.
2. Zero-Float Exact Rational Python (verify_paley_fourier_basis_inversion.py):
Passes an AST self-audit with AST_FLOATS=0 and AST_DIVS=0. Suite 1 verifies all identi-
ties of Theorems 1.1–1.3 across P (9),P (25),P (49),P (81),P (121),P (169), including exact
F81 = F3[x]/(x4+x+2) arithmetic and exact rational Löwdin orthonormality QT sqQsq = I40
8

over Q (via Python Fraction). Suite 2 verifies exact modular ranks over Fℓ (ℓ ∈
{2, 3, 5, 7, 11}) on P (9) (rankF3 = 5 < 8) and P (25) (rankF5 = 14 < 24).
5 Discussion and Open Problems
The sparse ternary identity (H T nz − T )Hnz = qIq2−1 reveals that De Bruyn et al.’s optimal-
eigenfunction basis of P (q2) is governed not by mysterious multiplicative Gauss sums, but by
elementary aﬀine-line incidence geometry in F2 q . Two concrete open problems arise naturally:
1. Exact p-rank of Hnz in characteristic p: Our exact modular audit finds rankF3 (Hnz) =
5 on P (9) (nullity 3) and rankF5 (Hnz) = 14 on P (25) (nullity 10), both agreeing with
q2+q−2
2 (nullity
(q
2
)
). Determining whether rankFp (Hnz) = q2+q−2 2 holds for every odd
prime p (and determining the exact p-rank for proper odd prime powers q = pr, r ≥ 2)
remains an intriguing open problem.
2. Extension to generalized Paley and Peisert graphs: Do multiplicative translates
of shifted norm-subgroup eigenfunctions in cubic- or higher-order Paley graphs P (qk)
(k ≥ 3) admit analogous sparse hyperplane-indicator inverses (H T − T )H = cI and low-
dimensional Bose–Mesner Gram algebras?
Declaration and Data Availability
This manuscript was prepared by Lluis Eriksson using Google Antigravity autonomous research
tooling under the AIRR-FOUNDER-1.0 protocol. All proofs, the standalone Lean 4.36.0 file
(PaleyFourierBasisInversionCore.lean), the zero-float verification script (verify_paley_
fourier_basis_inversion.py), and exact JSON results (f70_exact_verification.json) are
deposited publicly in AIRR.SCIENCE record ARR-2026-2CJ7TX3JG69BDSTV under CC-BY-4.0
(manuscript), CC0-1.0 (data), and MIT (code) licenses.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer,
New York, 2012.
[2] Bart De Bruyn, Sergey Goryainov, Yi-Lin Xie, Wei-Hao Yan, and Ferdinando Zullo. Fourier
bases from optimal eigenfunctions of Paley graphs of square order, 2026.
[3] Sergey Goryainov, Vladislav V. Kabanov, Leonid Shalaginov, and Alexandr Valyuzhenich.
On eigenfunctions and maximal cliques of Paley graphs of square order. Finite Fields and
Their Applications, 52:361–369, 2018.
[4] Rudolf Lidl and Harald Niederreiter. Finite Fields, volume 20 of Encyclopedia of Mathemat-
ics and its Applications. Cambridge University Press, 2nd edition, 1997.
[5] Per-Olov Löwdin. On the non-orthogonality problem connected with the use of atomic
wave functions in the theory of molecules and crystals. The Journal of Chemical Physics,
18(3):365–375, 1950.
9
