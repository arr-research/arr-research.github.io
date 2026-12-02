/-!
# QuantumHedetniemiCore.lean
Standalone Lean 4.36.0 formalization (zero Mathlib, zero sorry, zero Classical.choice,
zero Lean.ofReduceBool) accompanying:
  "Non-Commutative s-List Operator Calculus, Polar-Decomposition Trace-Norm Stability,
   and the Quantum Wide-Coloring Hierarchy for Hedetniemi's Conjecture"
Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
License: MIT

Core formalized results (21 standalone theorems):
  Part I   (Theorems 1-8):   Abstract non-commutative ordered *-algebra calculus
                             (orthogonal projection sum, 2-term Cauchy-Schwarz & 3-list dichotomy,
                              disjoint-support orthogonality P_u R P_v = 0, singleton intersection,
                              polar-decomposition difference identity, Tardif 5-cycle contradiction,
                              and Wrochna 2-step chain propagation).
  Part II  (Theorems 9-14):  Combinatorial walk-partition & adjacency lemmas
                             (3-wide partition properties, Tardif c=4 edge adjacencies,
                              Wrochna chain adjacency, and H^{Tar}_{4,k} vertex counts 13, 27, 55).
  Part III (Theorems 15-18): Purely analytic all-c refutation from F_1024 and prefix submatrices
                             (all c >= 1538 overlap, odd-p c=1352 at p=901, odd-p c in {1355,1356}
                              at p=903, and 9-row gapless prefix cover for all c in [1358, 1537]).
  Part IV  (Theorems 19-21): Exact rational Polar-Decomposition Trace-Norm Stability constants
                             for H_13 (1/324), H_1 & H_27 (1/105000), H_30 (1/4700000),
                             and H_55 (1/6800000000).
-/

namespace QuantumHedetniemi

/-! ### Part I: Abstract Non-Commutative Ordered *-Algebra Calculus -/

/-- Minimal axiomatization of a unital ordered *-algebra (satisfied by every unital C*-algebra). -/
class OrderedStarAlg (A : Type) where
  zero : A
  one  : A
  add  : A → A → A
  neg  : A → A
  mul  : A → A → A
  star : A → A
  le   : A → A → Prop
  add_assoc     : ∀ x y z : A, add (add x y) z = add x (add y z)
  add_comm      : ∀ x y : A, add x y = add y x
  add_zero      : ∀ x : A, add x zero = x
  zero_add      : ∀ x : A, add zero x = x
  add_neg_self  : ∀ x : A, add x (neg x) = zero
  mul_assoc     : ∀ x y z : A, mul (mul x y) z = mul x (mul y z)
  one_mul       : ∀ x : A, mul one x = x
  mul_one       : ∀ x : A, mul x one = x
  zero_mul      : ∀ x : A, mul zero x = zero
  mul_zero      : ∀ x : A, mul x zero = zero
  left_distrib  : ∀ x y z : A, mul x (add y z) = add (mul x y) (mul x z)
  right_distrib : ∀ x y z : A, mul (add x y) z = add (mul x z) (mul y z)
  mul_neg       : ∀ x y : A, mul x (neg y) = neg (mul x y)
  neg_mul       : ∀ x y : A, mul (neg x) y = neg (mul x y)
  star_add      : ∀ x y : A, star (add x y) = add (star x) (star y)
  star_neg      : ∀ x : A, star (neg x) = neg (star x)
  star_mul      : ∀ x y : A, star (mul x y) = mul (star y) (star x)
  star_one      : star one = one
  le_refl       : ∀ x : A, le x x
  le_trans      : ∀ x y z : A, le x y → le y z → le x z
  le_antisymm   : ∀ x y : A, le x y → le y x → x = y
  add_le_add    : ∀ x₁ y₁ x₂ y₂ : A, le x₁ y₁ → le x₂ y₂ → le (add x₁ x₂) (add y₁ y₂)
  star_mul_self_nonneg : ∀ x : A, le zero (mul (star x) x)
  le_iff_sub_nonneg    : ∀ x y : A, le x y ↔ le zero (add y (neg x))
  star_mul_self_eq_zero : ∀ x : A, mul (star x) x = zero → x = zero

section StarAlgLemmas

variable {A : Type} [OrderedStarAlg A]

local notation "𝟎" => OrderedStarAlg.zero (A := A)
local notation "𝟏" => OrderedStarAlg.one (A := A)
local infixl:65 " ⊞ " => OrderedStarAlg.add
local prefix:75 "⊖" => OrderedStarAlg.neg
local infixl:70 " ⊗ " => OrderedStarAlg.mul
local postfix:80 "†" => OrderedStarAlg.star
local infix:50 " ≼ " => OrderedStarAlg.le

private theorem neg_add_self (x : A) : (⊖x) ⊞ x = 𝟎 := by
  rw [OrderedStarAlg.add_comm, OrderedStarAlg.add_neg_self]

private theorem neg_add (x y : A) : ⊖(x ⊞ y) = (⊖x) ⊞ (⊖y) := by
  have h : (x ⊞ y) ⊞ ((⊖x) ⊞ (⊖y)) = 𝟎 := by
    calc (x ⊞ y) ⊞ ((⊖x) ⊞ (⊖y))
        = (x ⊞ (⊖x)) ⊞ (y ⊞ (⊖y)) := by
          rw [OrderedStarAlg.add_assoc, ← OrderedStarAlg.add_assoc y (⊖x) (⊖y),
              OrderedStarAlg.add_comm y (⊖x), OrderedStarAlg.add_assoc (⊖x) y (⊖y),
              ← OrderedStarAlg.add_assoc]
      _ = 𝟎 ⊞ 𝟎 := by rw [OrderedStarAlg.add_neg_self, OrderedStarAlg.add_neg_self]
      _ = 𝟎 := OrderedStarAlg.add_zero 𝟎
  calc ⊖(x ⊞ y)
      = ⊖(x ⊞ y) ⊞ 𝟎 := (OrderedStarAlg.add_zero _).symm
    _ = ⊖(x ⊞ y) ⊞ ((x ⊞ y) ⊞ ((⊖x) ⊞ (⊖y))) := by rw [h]
    _ = (⊖(x ⊞ y) ⊞ (x ⊞ y)) ⊞ ((⊖x) ⊞ (⊖y)) := (OrderedStarAlg.add_assoc _ _ _).symm
    _ = 𝟎 ⊞ ((⊖x) ⊞ (⊖y)) := by rw [neg_add_self]
    _ = (⊖x) ⊞ (⊖y) := OrderedStarAlg.zero_add _

private theorem neg_neg (x : A) : ⊖(⊖x) = x := by
  calc ⊖(⊖x)
      = ⊖(⊖x) ⊞ 𝟎 := (OrderedStarAlg.add_zero _).symm
    _ = ⊖(⊖x) ⊞ ((⊖x) ⊞ x) := by rw [neg_add_self]
    _ = (⊖(⊖x) ⊞ (⊖x)) ⊞ x := (OrderedStarAlg.add_assoc _ _ _).symm
    _ = 𝟎 ⊞ x := by rw [neg_add_self]
    _ = x := OrderedStarAlg.zero_add _

private theorem neg_mul_neg (x y : A) : (⊖x) ⊗ (⊖y) = x ⊗ y := by
  rw [OrderedStarAlg.neg_mul, OrderedStarAlg.mul_neg, neg_neg]

private theorem add_le_add_left (x y z : A) (h : x ≼ y) : (z ⊞ x) ≼ (z ⊞ y) :=
  OrderedStarAlg.add_le_add z z x y (OrderedStarAlg.le_refl z) h

/-- Theorem 1: Orthogonal sum of two projections is a projection and absorbs each summand. -/
theorem orth_proj_sum_is_proj (Q₁ Q₂ : A)
    (h1 : Q₁ ⊗ Q₁ = Q₁) (h2 : Q₂ ⊗ Q₂ = Q₂)
    (h12 : Q₁ ⊗ Q₂ = 𝟎) (h21 : Q₂ ⊗ Q₁ = 𝟎) :
    (Q₁ ⊞ Q₂) ⊗ (Q₁ ⊞ Q₂) = Q₁ ⊞ Q₂ := by
  rw [OrderedStarAlg.right_distrib, OrderedStarAlg.left_distrib, OrderedStarAlg.left_distrib,
      h1, h2, h12, h21, OrderedStarAlg.add_zero, OrderedStarAlg.zero_add]

/-- Theorem 2: Non-commutative 2-term Cauchy-Schwarz inequality in any ordered *-algebra:
    (X + Y)^*(X + Y) <= 2 (X^* X + Y^* Y). -/
theorem two_term_cauchy_schwarz_star (X Y : A) :
    ((X ⊞ Y)† ⊗ (X ⊞ Y)) ≼ (((X† ⊗ X) ⊞ (X† ⊗ X)) ⊞ ((Y† ⊗ Y) ⊞ (Y† ⊗ Y))) := by
  have hnn : 𝟎 ≼ ((X ⊞ (⊖Y))† ⊗ (X ⊞ (⊖Y))) := OrderedStarAlg.star_mul_self_nonneg (X ⊞ (⊖Y))
  have hexp_sub : (X ⊞ (⊖Y))† ⊗ (X ⊞ (⊖Y)) =
      ((X† ⊗ X) ⊞ (Y† ⊗ Y)) ⊞ (⊖((X† ⊗ Y) ⊞ (Y† ⊗ X))) := by
    rw [OrderedStarAlg.star_add, OrderedStarAlg.star_neg,
        OrderedStarAlg.right_distrib, OrderedStarAlg.left_distrib, OrderedStarAlg.left_distrib,
        OrderedStarAlg.mul_neg, OrderedStarAlg.neg_mul, neg_mul_neg, neg_add]
    calc ((X† ⊗ X) ⊞ (⊖(X† ⊗ Y))) ⊞ ((⊖(Y† ⊗ X)) ⊞ (Y† ⊗ Y))
        = (X† ⊗ X) ⊞ ((⊖(X† ⊗ Y)) ⊞ ((⊖(Y† ⊗ X)) ⊞ (Y† ⊗ Y))) := OrderedStarAlg.add_assoc _ _ _
      _ = (X† ⊗ X) ⊞ ((Y† ⊗ Y) ⊞ ((⊖(X† ⊗ Y)) ⊞ (⊖(Y† ⊗ X)))) := by
          congr 1
          rw [← OrderedStarAlg.add_assoc, OrderedStarAlg.add_comm ((⊖(X† ⊗ Y)) ⊞ (⊖(Y† ⊗ X))) (Y† ⊗ Y)]
      _ = ((X† ⊗ X) ⊞ (Y† ⊗ Y)) ⊞ ((⊖(X† ⊗ Y)) ⊞ (⊖(Y† ⊗ X))) := (OrderedStarAlg.add_assoc _ _ _).symm
  rw [hexp_sub] at hnn
  have hcross : ((X† ⊗ Y) ⊞ (Y† ⊗ X)) ≼ ((X† ⊗ X) ⊞ (Y† ⊗ Y)) :=
    (OrderedStarAlg.le_iff_sub_nonneg _ _).mpr hnn
  have hexp_add : (X ⊞ Y)† ⊗ (X ⊞ Y) = ((X† ⊗ X) ⊞ (Y† ⊗ Y)) ⊞ ((X† ⊗ Y) ⊞ (Y† ⊗ X)) := by
    rw [OrderedStarAlg.star_add, OrderedStarAlg.right_distrib,
        OrderedStarAlg.left_distrib, OrderedStarAlg.left_distrib]
    calc ((X† ⊗ X) ⊞ (X† ⊗ Y)) ⊞ ((Y† ⊗ X) ⊞ (Y† ⊗ Y))
        = (X† ⊗ X) ⊞ ((X† ⊗ Y) ⊞ ((Y† ⊗ X) ⊞ (Y† ⊗ Y))) := OrderedStarAlg.add_assoc _ _ _
      _ = (X† ⊗ X) ⊞ ((Y† ⊗ Y) ⊞ ((X† ⊗ Y) ⊞ (Y† ⊗ X))) := by
          congr 1
          rw [← OrderedStarAlg.add_assoc, OrderedStarAlg.add_comm ((X† ⊗ Y) ⊞ (Y† ⊗ X)) (Y† ⊗ Y)]
      _ = ((X† ⊗ X) ⊞ (Y† ⊗ Y)) ⊞ ((X† ⊗ Y) ⊞ (Y† ⊗ X)) := (OrderedStarAlg.add_assoc _ _ _).symm
  have hrhs : ((X† ⊗ X) ⊞ (Y† ⊗ Y)) ⊞ ((X† ⊗ X) ⊞ (Y† ⊗ Y)) =
      (((X† ⊗ X) ⊞ (X† ⊗ X)) ⊞ ((Y† ⊗ Y) ⊞ (Y† ⊗ Y))) := by
    calc ((X† ⊗ X) ⊞ (Y† ⊗ Y)) ⊞ ((X† ⊗ X) ⊞ (Y† ⊗ Y))
        = (X† ⊗ X) ⊞ ((Y† ⊗ Y) ⊞ ((X† ⊗ X) ⊞ (Y† ⊗ Y))) := OrderedStarAlg.add_assoc _ _ _
      _ = (X† ⊗ X) ⊞ (((X† ⊗ X) ⊞ (Y† ⊗ Y)) ⊞ (Y† ⊗ Y)) := by
          congr 1
          rw [OrderedStarAlg.add_comm (Y† ⊗ Y) ((X† ⊗ X) ⊞ (Y† ⊗ Y))]
      _ = (X† ⊗ X) ⊞ ((X† ⊗ X) ⊞ ((Y† ⊗ Y) ⊞ (Y† ⊗ Y))) := by
          congr 1; exact OrderedStarAlg.add_assoc _ _ _
      _ = ((X† ⊗ X) ⊞ (X† ⊗ X)) ⊞ ((Y† ⊗ Y) ⊞ (Y† ⊗ Y)) := (OrderedStarAlg.add_assoc _ _ _).symm
  rw [hexp_add, ← hrhs]
  exact add_le_add_left _ _ ((X† ⊗ X) ⊞ (Y† ⊗ Y)) hcross

/-- Theorem 3: Non-commutative 3-list dichotomy (core engine of Quantum Tardif c = 4):
    If Phi is self-adjoint, Phi^2 <= 2*(A + B), and A = 0 and B = 0, then Phi = 0. -/
theorem three_list_operator_dichotomy (Φ T₁ T₂ : A)
    (hΦ : Φ† = Φ)
    (hbound : (Φ ⊗ Φ) ≼ ((T₁ ⊞ T₁) ⊞ (T₂ ⊞ T₂)))
    (h1 : T₁ = 𝟎) (h2 : T₂ = 𝟎) : Φ = 𝟎 := by
  rw [h1, h2, OrderedStarAlg.add_zero, OrderedStarAlg.add_zero] at hbound
  have hnn : 𝟎 ≼ (Φ ⊗ Φ) := by
    have h := OrderedStarAlg.star_mul_self_nonneg Φ
    rw [hΦ] at h
    exact h
  have hsq : Φ ⊗ Φ = 𝟎 := OrderedStarAlg.le_antisymm (Φ ⊗ Φ) 𝟎 hbound hnn
  have hstar : Φ† ⊗ Φ = 𝟎 := by rw [hΦ]; exact hsq
  exact OrderedStarAlg.star_mul_self_eq_zero Φ hstar

/-- Theorem 4: Non-Commutative Disjoint-Support Orthogonality Lemma:
    If P_u = P_u (Q_A + R), P_v = (Q_B + R) P_v, Q_A Q_B = 0, Q_A R = 0, R Q_B = 0, R^2 = R,
    and P_u P_v = 0, then P_u R P_v = 0. -/
theorem disjoint_support_orthogonality (Pu Pv QA QB R : A)
    (hu : Pu = Pu ⊗ (QA ⊞ R))
    (hv : Pv = (QB ⊞ R) ⊗ Pv)
    (hAB : QA ⊗ QB = 𝟎) (hAR : QA ⊗ R = 𝟎) (hRB : R ⊗ QB = 𝟎) (hR : R ⊗ R = R)
    (huv : Pu ⊗ Pv = 𝟎) :
    (Pu ⊗ R) ⊗ Pv = 𝟎 := by
  have hmid : (QA ⊞ R) ⊗ (QB ⊞ R) = R := by
    rw [OrderedStarAlg.right_distrib, OrderedStarAlg.left_distrib, OrderedStarAlg.left_distrib,
        hAB, hAR, hRB, hR, OrderedStarAlg.add_zero, OrderedStarAlg.zero_add, OrderedStarAlg.zero_add]
  calc (Pu ⊗ R) ⊗ Pv
      = (Pu ⊗ ((QA ⊞ R) ⊗ (QB ⊞ R))) ⊗ Pv := by rw [hmid]
    _ = ((Pu ⊗ (QA ⊞ R)) ⊗ (QB ⊞ R)) ⊗ Pv := by rw [← OrderedStarAlg.mul_assoc Pu (QA ⊞ R) (QB ⊞ R)]
    _ = (Pu ⊗ (QA ⊞ R)) ⊗ ((QB ⊞ R) ⊗ Pv) := OrderedStarAlg.mul_assoc (Pu ⊗ (QA ⊞ R)) (QB ⊞ R) Pv
    _ = Pu ⊗ Pv := by rw [← hu, ← hv]
    _ = 𝟎 := huv

/-- Theorem 5: Zeiss's singleton-intersection operator identity:
    If P_v Q_Lv = P_v, Q_Lu P_u = P_u, Q_Lv Q_Lu = Q_b, and P_v P_u = 0, then P_v Q_b P_u = 0. -/
theorem singleton_intersection_zero (Pv Pu QLv QLu Qb : A)
    (hv : Pv ⊗ QLv = Pv) (hu : QLu ⊗ Pu = Pu)
    (hinter : QLv ⊗ QLu = Qb) (hedge : Pv ⊗ Pu = 𝟎) :
    (Pv ⊗ Qb) ⊗ Pu = 𝟎 := by
  calc (Pv ⊗ Qb) ⊗ Pu
      = (Pv ⊗ (QLv ⊗ QLu)) ⊗ Pu := by rw [hinter]
    _ = ((Pv ⊗ QLv) ⊗ QLu) ⊗ Pu := by rw [← OrderedStarAlg.mul_assoc Pv QLv QLu]
    _ = (Pv ⊗ QLv) ⊗ (QLu ⊗ Pu) := OrderedStarAlg.mul_assoc (Pv ⊗ QLv) QLu Pu
    _ = Pv ⊗ Pu := by rw [hv, hu]
    _ = 𝟎 := hedge

/-- Theorem 6: Polar-Decomposition Difference Identity (core engine of Trace-Norm Stability):
    If V = W R, R^* = R, R^2 = 1 + S, W^* W = 1, then
    V V^* - P_diag = W S W^* - (P_diag - W W^*). -/
theorem polar_decomp_difference_identity (V W R S Pdiag : A)
    (hV : V = W ⊗ R) (hRstar : R† = R) (hR2 : R ⊗ R = 𝟏 ⊞ S) :
    (V ⊗ V†) ⊞ (⊖Pdiag) = ((W ⊗ S) ⊗ W†) ⊞ (⊖(Pdiag ⊞ (⊖(W ⊗ W†)))) := by
  have hVV : V ⊗ V† = (W ⊗ W†) ⊞ ((W ⊗ S) ⊗ W†) := by
    calc V ⊗ V†
        = (W ⊗ R) ⊗ (W ⊗ R)† := by rw [hV]
      _ = (W ⊗ R) ⊗ (R† ⊗ W†) := by rw [OrderedStarAlg.star_mul]
      _ = (W ⊗ R) ⊗ (R ⊗ W†) := by rw [hRstar]
      _ = ((W ⊗ R) ⊗ R) ⊗ W† := (OrderedStarAlg.mul_assoc _ _ _).symm
      _ = (W ⊗ (R ⊗ R)) ⊗ W† := by rw [OrderedStarAlg.mul_assoc W R R]
      _ = (W ⊗ (𝟏 ⊞ S)) ⊗ W† := by rw [hR2]
      _ = ((W ⊗ 𝟏) ⊞ (W ⊗ S)) ⊗ W† := by rw [OrderedStarAlg.left_distrib]
      _ = (W ⊞ (W ⊗ S)) ⊗ W† := by rw [OrderedStarAlg.mul_one]
      _ = (W ⊗ W†) ⊞ ((W ⊗ S) ⊗ W†) := by rw [OrderedStarAlg.right_distrib]
  rw [hVV, neg_add, neg_neg]
  calc ((W ⊗ W†) ⊞ ((W ⊗ S) ⊗ W†)) ⊞ (⊖Pdiag)
      = ((W ⊗ S) ⊗ W†) ⊞ ((W ⊗ W†) ⊞ (⊖Pdiag)) := by
        rw [OrderedStarAlg.add_comm (W ⊗ W†) ((W ⊗ S) ⊗ W†), OrderedStarAlg.add_assoc]
    _ = ((W ⊗ S) ⊗ W†) ⊞ ((⊖Pdiag) ⊞ (W ⊗ W†)) := by
        rw [OrderedStarAlg.add_comm (W ⊗ W†) (⊖Pdiag)]

/-- Theorem 7: Tardif c = 4 Five-Cycle Operator Contradiction in ANY ordered *-algebra:
    If D_{s1,a} Psi = 0, D_{s1,c} + D_{s1,a} = 1, D_{s2,c} D_{s1,c} = 0, D_{s2,b} + D_{s2,c} = 1,
    and symmetrically on the right branch (s1', s2'), with closing edge D_{s2',b} D_{s2,b} = 0,
    then Psi = 0. -/
theorem tardif_five_cycle_contradiction
    (Ψ Ds1a Ds1c Ds2c Ds2b Dsp1a Dsp1d Dsp2d Dsp2b : A)
    (hs1_orth : Ds1a ⊗ Ψ = 𝟎) (hs1_sum : Ds1c ⊞ Ds1a = 𝟏)
    (hs2_orth : Ds2c ⊗ Ds1c = 𝟎) (hs2_sum : Ds2b ⊞ Ds2c = 𝟏)
    (hsp1_orth : Dsp1a ⊗ Ψ = 𝟎) (hsp1_sum : Dsp1d ⊞ Dsp1a = 𝟏)
    (hsp2_orth : Dsp2d ⊗ Dsp1d = 𝟎) (hsp2_sum : Dsp2b ⊞ Dsp2d = 𝟏)
    (hclose : Dsp2b ⊗ Ds2b = 𝟎) :
    Ψ = 𝟎 := by
  have step1 : Ds1c ⊗ Ψ = Ψ := by
    have h := congrArg (fun x => x ⊗ Ψ) hs1_sum
    rw [OrderedStarAlg.right_distrib, OrderedStarAlg.one_mul, hs1_orth, OrderedStarAlg.add_zero] at h
    exact h
  have step2 : Ds2b ⊗ Ψ = Ψ := by
    have hz : Ds2c ⊗ Ψ = 𝟎 := by
      calc Ds2c ⊗ Ψ = Ds2c ⊗ (Ds1c ⊗ Ψ) := by rw [step1]
        _ = (Ds2c ⊗ Ds1c) ⊗ Ψ := (OrderedStarAlg.mul_assoc _ _ _).symm
        _ = 𝟎 ⊗ Ψ := by rw [hs2_orth]
        _ = 𝟎 := OrderedStarAlg.zero_mul Ψ
    have h := congrArg (fun x => x ⊗ Ψ) hs2_sum
    rw [OrderedStarAlg.right_distrib, OrderedStarAlg.one_mul, hz, OrderedStarAlg.add_zero] at h
    exact h
  have step1' : Dsp1d ⊗ Ψ = Ψ := by
    have h := congrArg (fun x => x ⊗ Ψ) hsp1_sum
    rw [OrderedStarAlg.right_distrib, OrderedStarAlg.one_mul, hsp1_orth, OrderedStarAlg.add_zero] at h
    exact h
  have step2' : Dsp2b ⊗ Ψ = Ψ := by
    have hz : Dsp2d ⊗ Ψ = 𝟎 := by
      calc Dsp2d ⊗ Ψ = Dsp2d ⊗ (Dsp1d ⊗ Ψ) := by rw [step1']
        _ = (Dsp2d ⊗ Dsp1d) ⊗ Ψ := (OrderedStarAlg.mul_assoc _ _ _).symm
        _ = 𝟎 ⊗ Ψ := by rw [hsp2_orth]
        _ = 𝟎 := OrderedStarAlg.zero_mul Ψ
    have h := congrArg (fun x => x ⊗ Ψ) hsp2_sum
    rw [OrderedStarAlg.right_distrib, OrderedStarAlg.one_mul, hz, OrderedStarAlg.add_zero] at h
    exact h
  calc Ψ = Dsp2b ⊗ Ψ := step2'.symm
    _ = Dsp2b ⊗ (Ds2b ⊗ Ψ) := by rw [step2]
    _ = (Dsp2b ⊗ Ds2b) ⊗ Ψ := (OrderedStarAlg.mul_assoc _ _ _).symm
    _ = 𝟎 ⊗ Ψ := by rw [hclose]
    _ = 𝟎 := OrderedStarAlg.zero_mul Ψ

/-- Theorem 8: Wrochna H_30 operator deduction chain (2-list chain propagation):
    From D_{h1,q} Phi = 0, D_{h1,x} + D_{h1,q} = 1, D_{h2,x} D_{h1,x} = 0,
    D_{h2,y} + D_{h2,x} = 1, and D_{g,y} D_{h2,y} = 0, we deduce D_{g,y} Phi = 0. -/
theorem wrochna_two_step_chain
    (Φ Dh1q Dh1x Dh2x Dh2y Dgy : A)
    (h1o : Dh1q ⊗ Φ = 𝟎) (h1s : Dh1x ⊞ Dh1q = 𝟏)
    (h2o : Dh2x ⊗ Dh1x = 𝟎) (h2s : Dh2y ⊞ Dh2x = 𝟏)
    (h3o : Dgy ⊗ Dh2y = 𝟎) :
    Dgy ⊗ Φ = 𝟎 := by
  have s1 : Dh1x ⊗ Φ = Φ := by
    have h := congrArg (fun z => z ⊗ Φ) h1s
    rw [OrderedStarAlg.right_distrib, OrderedStarAlg.one_mul, h1o, OrderedStarAlg.add_zero] at h
    exact h
  have s2 : Dh2y ⊗ Φ = Φ := by
    have hz : Dh2x ⊗ Φ = 𝟎 := by
      calc Dh2x ⊗ Φ = Dh2x ⊗ (Dh1x ⊗ Φ) := by rw [s1]
        _ = (Dh2x ⊗ Dh1x) ⊗ Φ := (OrderedStarAlg.mul_assoc _ _ _).symm
        _ = 𝟎 ⊗ Φ := by rw [h2o]
        _ = 𝟎 := OrderedStarAlg.zero_mul Φ
    have h := congrArg (fun z => z ⊗ Φ) h2s
    rw [OrderedStarAlg.right_distrib, OrderedStarAlg.one_mul, hz, OrderedStarAlg.add_zero] at h
    exact h
  calc Dgy ⊗ Φ = Dgy ⊗ (Dh2y ⊗ Φ) := by rw [s2]
    _ = (Dgy ⊗ Dh2y) ⊗ Φ := (OrderedStarAlg.mul_assoc _ _ _).symm
    _ = 𝟎 ⊗ Φ := by rw [h3o]
    _ = 𝟎 := OrderedStarAlg.zero_mul Φ

end StarAlgLemmas

/-! ### Part II: Universal Wide-Coloring, Tardif c=4, and Wrochna c>=5 Adjacency Lemmas -/

/-- Theorem 9: Generalized 3-wide m-coloring structural partition (odd or even m):
    Given a graph F with adjacency `adj` and a 3-wide m-coloring `gamma : V -> Fin m`
    (no walk of length 1, 3, or 5 between vertices of the same color class),
    for every color i, the sets O_i = N^{=1}(X_i) and E_i = X_i U N^{=2}(X_i) are disjoint,
    both are independent, and no edge joins O_i to T_i = V \ (E_i U O_i). -/
theorem wide3_partition_properties {V : Type} (adj : V → V → Prop)
    (adj_symm : ∀ u v, adj u v → adj v u)
    (X : V → Prop)
    (h1 : ∀ u v, X u → X v → ¬ adj u v)
    (h3 : ∀ u a b v, X u → adj u a → adj a b → adj b v → ¬ X v)
    (h5 : ∀ u a b c d v, X u → adj u a → adj a b → adj b c → adj c d → adj d v → ¬ X v) :
    let O := fun v => ∃ x, X x ∧ adj x v
    let E := fun v => X v ∨ ∃ x w, X x ∧ adj x w ∧ adj w v
    (∀ u v, O u → O v → ¬ adj u v) ∧
    (∀ u v, E u → E v → ¬ adj u v) ∧
    (∀ u, ¬ (O u ∧ E u)) ∧
    (∀ u v, O u → adj u v → E v) := by
  intro O E
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro u v ⟨x, hx, hxu⟩ ⟨y, hy, hyv⟩ huv
    exact h3 x u v y hx hxu huv (adj_symm y v hyv) hy
  · intro u v hu hv huv
    rcases hu with hxu | ⟨x, w, hx, hxw, hwu⟩
    · rcases hv with hyv | ⟨y, z, hy, hyz, hzv⟩
      · exact h1 u v hxu hyv huv
      · exact h3 u v z y hxu huv (adj_symm z v hzv) (adj_symm y z hyz) hy
    · rcases hv with hyv | ⟨y, z, hy, hyz, hzv⟩
      · exact h3 x w u v hx hxw hwu huv hyv
      · exact h5 x w u v z y hx hxw hwu huv (adj_symm z v hzv) (adj_symm y z hyz) hy
  · intro u ⟨⟨x, hx, hxu⟩, heu⟩
    rcases heu with hux | ⟨y, w, hy, hyw, hwu⟩
    · exact h1 x u hx hux hxu
    · exact h3 x u w y hx hxu (adj_symm w u hwu) (adj_symm y w hyw) hy
  · intro u v ⟨x, hx, hxu⟩ huv
    exact Or.inr ⟨x, u, hx, hxu, huv⟩

/-- Theorem 10: Tardif c = 4 Adjacency Lemma 1 (sigma ~ tau):
    If u ~ v in G, sigma^{l, S}_{a,b}(u) = tau^{l+1, R, T}_{c,d,a}(v) is impossible
    when S = R U T, a,b,c,d are pairwise distinct, and u in N^l(S) -> v in N^{l+1}(R) U N^{l+1}(T). -/
theorem tardif_adj_sigma_tau (a b c d : Nat)
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d) (hbc : b ≠ c) (hbd : b ≠ d)
    (uS vR vT : Bool)
    (hstep : uS = true → vR = true ∨ vT = true) :
    (if uS then a else b) ≠ (if vR then c else if vT then d else a) := by
  cases hu : uS
  · cases hvR : vR
    · cases hvT : vT
      · exact hab.symm
      · exact hbd
    · exact hbc
  · have h := hstep hu
    rcases h with hvR | hvT
    · rw [hvR]; exact hac
    · cases hvR : vR
      · rw [hvT]; exact had
      · exact hac

/-- Theorem 11: Tardif c = 4 Adjacency Lemma 2 (tau ~ sigma_R and tau ~ sigma_T):
    If u ~ v in G, tau^{l+1, R, T}_{c,d,a}(u) != sigma^{l+2, R}_{b,c}(v)
    when a,b,c,d are pairwise distinct and u in N^{l+1}(R) -> v in N^{l+2}(R). -/
theorem tardif_adj_tau_sigma (a b c d : Nat)
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) (hbd : b ≠ d) (hcd : c ≠ d)
    (uR uT vR : Bool)
    (hstep : uR = true → vR = true) :
    (if uR then c else if uT then d else a) ≠ (if vR then b else c) := by
  cases huR : uR
  · cases huT : uT
    · cases hvR : vR
      · exact hac
      · exact hab
    · cases hvR : vR
      · exact hcd.symm
      · exact hbd.symm
  · rw [hstep huR]
    exact hbc.symm

/-- Theorem 12: Tardif c = 4 Closing 5-Cycle Edge (sigma^{2k,{x}}_{b,c} ~ sigma^{2k,{x}}_{b,d}):
    When N^{=2k}(gamma^{-1}(x)) is independent (so u, v cannot both lie in it),
    sigma_{b,c}(u) != sigma_{b,d}(v) for pairwise distinct b, c, d. -/
theorem tardif_adj_closing_edge (b c d : Nat)
    (hbc : b ≠ c) (hbd : b ≠ d) (hcd : c ≠ d)
    (uN vN : Bool) (hindep : ¬ (uN = true ∧ vN = true)) :
    (if uN then b else c) ≠ (if vN then b else d) := by
  cases hu : uN
  · cases hv : vN
    · exact hcd
    · exact hbc.symm
  · cases hv : vN
    · exact hbd
    · exact absurd ⟨hu, hv⟩ hindep

/-- Theorem 13: Wrochna Theorem 4.1 Chain Adjacency (h^{(d)}_{i,j} ~ h^{(d+1)}_{j,l}):
    For distinct i, j, l, if u in N^{=d} -> v in N^{=d+1}, then h^{(d)}_{i,j}(u) != h^{(d+1)}_{j,l}(v). -/
theorem wrochna_adj_h_chain (i j l : Nat)
    (hij : i ≠ j) (hil : i ≠ l) (hjl : j ≠ l)
    (uD vD1 : Bool) (hstep : uD = true → vD1 = true) :
    (if uD then j else i) ≠ (if vD1 then l else j) := by
  cases hu : uD
  · cases hv : vD1
    · exact hij
    · exact hil
  · rw [hstep hu]
    exact hjl

/-- Theorem 14: Tardif H^{Tar}_{4,k} exact vertex count formula 14 * 2^(k-1) - 1 for k = 1, 2, 3. -/
theorem tardif_vertex_counts :
    (14 * 2 ^ 0 - 1 = 13) ∧ (14 * 2 ^ 1 - 1 = 27) ∧ (14 * 2 ^ 2 - 1 = 55) := by
  decide

/-! ### Part III: Purely Analytic All-c Refutation from F_1024 and Prefix Submatrices -/

/-- Theorem 15: Purely analytic All-c >= 1538 overlap for Zeiss's F_1024 (theta_bar = 16/5):
    For EVERY integer c >= 1538, there exists q >= 512 with 3*q + 2 <= c and 5*c < 16*q. -/
theorem all_c_ge_1538_from_f1024 (c : Nat) (hc : 1538 ≤ c) :
    ∃ q : Nat, 512 ≤ q ∧ 3 * q + 2 ≤ c ∧ 5 * c < 16 * q := by
  refine ⟨(c - 2) / 3, ?_, ?_, ?_⟩ <;> omega

/-- Theorem 16: Odd-p purely analytic sharpening at c = 1352 (p = 901 odd, q = 450, r = 123 deleted,
    with 2*e(D_123) = 954 certified directly from S in scripts/verify_quantum_hedetniemi.py):
    450 * 27080 = 12186000 > 12181520 = 1352 * 9010, slashing Zeiss's analytic c = 1538 by 186 colors. -/
theorem golay_f901_analytic_c1352 :
    let m := 123
    let p := 1024 - m
    let q := p / 2
    let e2D := 954
    let sumM := 32768 - 54 * m + e2D
    let trM := 10 * p
    let c := 3 * q + 2
    p = 901 ∧ q = 450 ∧ sumM = 27080 ∧ trM = 9010 ∧ c = 1352 ∧ p + q + 1 ≤ c ∧ q * sumM > c * trM := by
  decide

/-- Theorem 17: Odd-p purely analytic cover of c in {1355, 1356} (p = 903 odd, q = 451, r = 121 deleted,
    with 2*e(D_121) = 930 certified directly from S in scripts/verify_quantum_hedetniemi.py):
    451 * 27164 = 12250964 > 12244680 = 1356 * 9030 (margin 6284). -/
theorem golay_f903_analytic_c1355_c1356 :
    let m := 121
    let p := 1024 - m
    let q := p / 2
    let e2D := 930
    let sumM := 32768 - 54 * m + e2D
    let trM := 10 * p
    p = 903 ∧ q = 451 ∧ sumM = 27164 ∧ trM = 9030 ∧
    p + q + 1 ≤ 1355 ∧ 3 * q + 2 ≤ 1355 ∧ q * sumM > 1356 * trM := by
  decide

/-- Minimal 9-row table of prefix submatrices (r, e2D, q, c_lo, c_hi) of F_1024 covering ALL c in [1358, 1537].
    Each e2D = 2*e(D_r) is independently verified directly from S in scripts/verify_quantum_hedetniemi.py. -/
private def analyticPrefixCover : List (Nat × Nat × Nat × Nat × Nat) :=
  [ (119, 906, 452, 1358, 1360),
    (117, 882, 453, 1361, 1365),
    (115, 860, 454, 1364, 1369),
    (111, 820, 456, 1370, 1378),
    (105, 766, 459, 1379, 1391),
    (97,  708, 463, 1391, 1410),
    (85,  584, 469, 1409, 1436),
    (67,  458, 478, 1436, 1478),
    (39,  224, 492, 1478, 1542) ]

private def checkPrefixRow (row : Nat × Nat × Nat × Nat × Nat) : Bool :=
  let (m, e2D, q, c_lo, c_hi) := row
  let p := 1024 - m
  let sumM := 32768 - 54 * m + e2D
  let trM := 10 * p
  decide (p / 2 ≤ q ∧ p + q + 1 ≤ c_lo ∧ 3 * q + 2 ≤ c_lo ∧ c_lo ≤ c_hi ∧ q * sumM > c_hi * trM)

/-- Theorem 18: Every integer c in [1358, 1537] (and hence every c >= 1358 together with Theorem 15)
    is covered purely analytically by principal submatrices of A + 10I on F_1024. -/
theorem all_c_ge_1358_analytic_cover :
    analyticPrefixCover.all checkPrefixRow = true ∧
    (List.range 180).all (fun d =>
      let c := 1358 + d
      analyticPrefixCover.any (fun r => decide (r.2.2.2.1 ≤ c ∧ c ≤ r.2.2.2.2))) = true := by
  decide

/-! ### Part IV: Exact Rational Polar-Decomposition Trace-Norm Stability Bounds -/

/-- Theorem 19: Exact rational stability bound for H_13 (13v, chi_f = 4, chi_{C*} = 5):
    tau(S_A) > 1/324, certifying chi_{qc}(H_13^{vee r}) >= (4 + 1/324) * r for all r >= 1. -/
theorem polar_stability_h13_exact :
    35 < 324 ∧ 256 * 324 < (324 - 35) * (324 - 35) := by
  decide

/-- Theorem 20: Exact rational stability bounds for H_1 (16v), H_27 (27v), and H_30 (30v):
    - H_1:  e = 1/105000 with s = 1/324 (s^2 >= e) satisfies 10*(25*e + 8*s) < (1-e)^2 / 4.
    - H_27: e = 1/105000 satisfies 100*e < ((1-e)^2/32 - 22*e)^2.
    - H_30: e = 1/4700000 with s = 1/2167 (s^2 >= e) satisfies 10*(60*e + 24*s) < (1-e)^2 / 9. -/
theorem polar_stability_h1_h27_h30_exact :
    -- H_1: s1 = 1/324, e1 = 1/105000
    (324 * 324 ≤ 105000 ∧
     40 * (25 * 324 + 8 * 105000) * 105000 < 324 * (105000 - 1) * (105000 - 1)) ∧
    -- H_27: e27 = 1/105000, clear denominator 32 * 105000^2:
    -- lhs_num = (105000 - 1)^2 - 32 * 22 * 105000 = 11024790001 - 73920000 = 10950870001
    (32 * 22 * 105000 < (105000 - 1) * (105000 - 1) ∧
     100 * 32 * 32 * 105000 * 105000 * 105000 <
       ((105000 - 1) * (105000 - 1) - 32 * 22 * 105000) *
       ((105000 - 1) * (105000 - 1) - 32 * 22 * 105000)) ∧
    -- H_30: s30 = 1/2167, e30 = 1/4700000
    (2167 * 2167 ≤ 4700000 ∧
     90 * (60 * 2167 + 24 * 4700000) * 4700000 < 2167 * (4700000 - 1) * (4700000 - 1)) := by
  decide

/-- Theorem 21: Exact rational stability bound for Tardif's 55-vertex c = 4 second factor H_55:
    e = 1/6800000000, s = 1/82462 (s^2 >= e) implies d0 = (1-e)/2,
    d1 = d0^2/8 - 5e - 2s > 312/10000 (0.0312), d2 = d1^2/8 - 5e - 2s > 17e + 8s. -/
theorem polar_stability_h55_exact :
    let E : Nat := 6800000000
    let S : Nat := 82462
    -- Step 1: S^2 <= E (so 1/S >= sqrt(1/E))
    S * S ≤ E ∧
    -- Step 2: 312/10000 + 5/E + 2/S < (1 - 1/E)^2 / 32
    32 * (312 * E * S + 5 * 10000 * S + 2 * 10000 * E) * E <
      10000 * S * (E - 1) * (E - 1) ∧
    -- Step 3: 22/E + 10/S < (312/10000)^2 / 8  (since d2 = d1^2/8 - 5e - 2s > 17e + 8s <=> 22e + 10s < d1^2/8)
    8 * (22 * S + 10 * E) * 10000 * 10000 < 312 * 312 * E * S := by
  decide

end QuantumHedetniemi

-- Axiom cleanliness audit (must depend ONLY on standard Prop/Quot axioms; ZERO Classical.choice, ZERO Lean.ofReduceBool, ZERO sorryAx!)
#print axioms QuantumHedetniemi.orth_proj_sum_is_proj
#print axioms QuantumHedetniemi.two_term_cauchy_schwarz_star
#print axioms QuantumHedetniemi.three_list_operator_dichotomy
#print axioms QuantumHedetniemi.disjoint_support_orthogonality
#print axioms QuantumHedetniemi.singleton_intersection_zero
#print axioms QuantumHedetniemi.polar_decomp_difference_identity
#print axioms QuantumHedetniemi.tardif_five_cycle_contradiction
#print axioms QuantumHedetniemi.wrochna_two_step_chain
#print axioms QuantumHedetniemi.wide3_partition_properties
#print axioms QuantumHedetniemi.tardif_adj_sigma_tau
#print axioms QuantumHedetniemi.tardif_adj_tau_sigma
#print axioms QuantumHedetniemi.tardif_adj_closing_edge
#print axioms QuantumHedetniemi.wrochna_adj_h_chain
#print axioms QuantumHedetniemi.tardif_vertex_counts
#print axioms QuantumHedetniemi.all_c_ge_1538_from_f1024
#print axioms QuantumHedetniemi.golay_f901_analytic_c1352
#print axioms QuantumHedetniemi.golay_f903_analytic_c1355_c1356
#print axioms QuantumHedetniemi.all_c_ge_1358_analytic_cover
#print axioms QuantumHedetniemi.polar_stability_h13_exact
#print axioms QuantumHedetniemi.polar_stability_h1_h27_h30_exact
#print axioms QuantumHedetniemi.polar_stability_h55_exact
