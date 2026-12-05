/-
  ARR-2026-4N0CFMW6CT8G2ARP v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Sp(2, Z) Symplectic Covariance Determinant Invariance, Single-Mode Pythagorean
  Quadrature Defect, Cleared-Denominator PPT Entanglement-Energy Floor, Arbitrary-Collar
  Gaussian Markov Schur-Complement Decoupling, and Strict Geometric Contraction Decay.
-/

namespace GaussianSymplecticCore

/-! ## Section 1: Exact 2x2 Matrix & Symplectic Group Sp(2, Z) Algebra -/

/-- Exact integer 2x2 matrix [[a, b], [c, d]]. -/
structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int

def matMul (X Y : Mat2) : Mat2 :=
  ⟨X.a * Y.a + X.b * Y.c, X.a * Y.b + X.b * Y.d,
   X.c * Y.a + X.d * Y.c, X.c * Y.b + X.d * Y.d⟩

def matTrans (X : Mat2) : Mat2 :=
  ⟨X.a, X.c, X.b, X.d⟩

def matDet (X : Mat2) : Int :=
  X.a * X.d - X.b * X.c

/-- Canonical 1-mode symplectic form J = [[0, 1], [-1, 0]]. -/
def J2 : Mat2 := ⟨0, 1, -1, 0⟩

/-- Symplectic preservation condition S^T J S = J. -/
def IsSymp2 (S : Mat2) : Prop :=
  matMul (matMul (matTrans S) J2) S = J2

theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have h2 : 0 ≤ -z := by omega
    have h3 := Int.mul_nonneg h2 h2
    rw [Int.neg_mul_neg] at h3
    exact h3

/-- Determinant multiplicativity det(X * Y) = det(X) * det(Y) for all 2x2 integer matrices. -/
theorem matDet_mul (X Y : Mat2) : matDet (matMul X Y) = matDet X * matDet Y := by
  unfold matDet matMul
  have h1 : (X.a * Y.a + X.b * Y.c) * (X.c * Y.b + X.d * Y.d) =
      X.a * Y.a * (X.c * Y.b) + X.a * Y.a * (X.d * Y.d) +
      X.b * Y.c * (X.c * Y.b) + X.b * Y.c * (X.d * Y.d) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  have h2 : (X.a * Y.b + X.b * Y.d) * (X.c * Y.a + X.d * Y.c) =
      X.a * Y.b * (X.c * Y.a) + X.a * Y.b * (X.d * Y.c) +
      X.b * Y.d * (X.c * Y.a) + X.b * Y.d * (X.d * Y.c) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  have h3 : (X.a * X.d - X.b * X.c) * (Y.a * Y.d - Y.b * Y.c) =
      X.a * X.d * (Y.a * Y.d) - X.a * X.d * (Y.b * Y.c) -
      X.b * X.c * (Y.a * Y.d) + X.b * X.c * (Y.b * Y.c) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  have c1 : X.a * Y.a * (X.c * Y.b) = X.a * Y.b * (X.c * Y.a) := by
    simp only [Int.mul_assoc]; rw [Int.mul_left_comm Y.a X.c Y.b, Int.mul_comm Y.a Y.b, Int.mul_left_comm X.c Y.b Y.a]
  have c2 : X.b * Y.c * (X.d * Y.d) = X.b * Y.d * (X.d * Y.c) := by
    simp only [Int.mul_assoc]; rw [Int.mul_left_comm Y.c X.d Y.d, Int.mul_comm Y.c Y.d, Int.mul_left_comm X.d Y.d Y.c]
  have c3 : X.a * Y.a * (X.d * Y.d) = X.a * X.d * (Y.a * Y.d) := by
    simp only [Int.mul_assoc, Int.mul_left_comm]
  have c4 : X.b * Y.c * (X.c * Y.b) = X.b * X.c * (Y.b * Y.c) := by
    simp only [Int.mul_assoc]; rw [Int.mul_left_comm Y.c X.c Y.b, Int.mul_comm Y.c Y.b]
  have c5 : X.a * Y.b * (X.d * Y.c) = X.a * X.d * (Y.b * Y.c) := by
    simp only [Int.mul_assoc, Int.mul_left_comm]
  have c6 : X.b * Y.d * (X.c * Y.a) = X.b * X.c * (Y.a * Y.d) := by
    simp only [Int.mul_assoc]; rw [Int.mul_left_comm Y.d X.c Y.a, Int.mul_comm Y.d Y.a]
  rw [h1, h2, h3, c1, c2, c3, c4, c5, c6]
  omega

theorem matDet_trans (X : Mat2) : matDet (matTrans X) = matDet X := by
  unfold matDet matTrans
  rw [Int.mul_comm X.c X.b]

/-- Theorem 1a (Sp(2, Z) = SL(2, Z) Characterization):
    A 2x2 integer matrix S preserves the canonical symplectic form (S^T J S = J)
    if and only if det(S) = 1. -/
theorem symp2_iff_det_one (S : Mat2) : IsSymp2 S ↔ matDet S = 1 := by
  unfold IsSymp2 matMul matTrans J2 matDet
  constructor
  · intro h
    have h12 : (S.a * 0 + S.c * -1) * S.b + (S.a * 1 + S.c * 0) * S.d = 1 :=
      congrArg Mat2.b h
    simp only [Int.mul_zero, Int.add_zero, Int.zero_add, Int.mul_one] at h12
    have hm : S.c * -1 * S.b = -(S.b * S.c) := by
      have : S.c * -1 = -S.c := by omega
      rw [this, Int.neg_mul, Int.mul_comm S.c S.b]
    rw [hm] at h12
    omega
  · intro hdet
    have h00 : (S.a * 0 + S.c * -1) * S.a + (S.a * 1 + S.c * 0) * S.c = 0 := by
      simp only [Int.mul_zero, Int.add_zero, Int.zero_add, Int.mul_one]
      have : S.c * -1 * S.a = -(S.a * S.c) := by
        have h1 : S.c * -1 = -S.c := by omega
        rw [h1, Int.neg_mul, Int.mul_comm S.c S.a]
      rw [this]; omega
    have h01 : (S.a * 0 + S.c * -1) * S.b + (S.a * 1 + S.c * 0) * S.d = 1 := by
      simp only [Int.mul_zero, Int.add_zero, Int.zero_add, Int.mul_one]
      have : S.c * -1 * S.b = -(S.b * S.c) := by
        have h1 : S.c * -1 = -S.c := by omega
        rw [h1, Int.neg_mul, Int.mul_comm S.c S.b]
      rw [this]; omega
    have h10 : (S.b * 0 + S.d * -1) * S.a + (S.b * 1 + S.d * 0) * S.c = -1 := by
      simp only [Int.mul_zero, Int.add_zero, Int.zero_add, Int.mul_one]
      have : S.d * -1 * S.a = -(S.a * S.d) := by
        have h1 : S.d * -1 = -S.d := by omega
        rw [h1, Int.neg_mul, Int.mul_comm S.d S.a]
      rw [this]; omega
    have h11 : (S.b * 0 + S.d * -1) * S.b + (S.b * 1 + S.d * 0) * S.d = 0 := by
      simp only [Int.mul_zero, Int.add_zero, Int.zero_add, Int.mul_one]
      have : S.d * -1 * S.b = -(S.b * S.d) := by
        have h1 : S.d * -1 = -S.d := by omega
        rw [h1, Int.neg_mul, Int.mul_comm S.d S.b]
      rw [this]; omega
    rw [h00, h01, h10, h11]

/-- Theorem 1b (Symplectic Group Closure & Williamson Covariance Determinant Invariance):
    Sp(2, Z) is closed under multiplication, and every symplectic congruence V -> S V S^T
    preserves det(V) identically! -/
theorem symp2_group_and_cov_invariance (S1 S2 V : Mat2)
    (h1 : IsSymp2 S1) (h2 : IsSymp2 S2) :
    IsSymp2 (matMul S1 S2) ∧
    matDet (matMul (matMul S1 V) (matTrans S1)) = matDet V := by
  have hd1 : matDet S1 = 1 := (symp2_iff_det_one S1).mp h1
  have hd2 : matDet S2 = 1 := (symp2_iff_det_one S2).mp h2
  constructor
  · apply (symp2_iff_det_one (matMul S1 S2)).mpr
    rw [matDet_mul, hd1, hd2]; rfl
  · rw [matDet_mul, matDet_mul, matDet_trans, hd1]
    simp only [Int.one_mul, Int.mul_one]

/-! ## Section 2: Single-Mode Pythagorean Quadrature Defect & PPT Entanglement Floor -/

/-- Theorem 2 (Universal Single-Mode Pythagorean Quadrature Defect Identity):
    For any symmetric 1-mode covariance matrix V = [[a, c], [c, b]]:
      (Tr V)^2 = 4 * det(V) + (a - b)^2 + 4 * c^2 >= 4 * det(V),
    with strict excess whenever a != b (quadrature squeezing) OR c != 0 (correlation). -/
theorem pythagorean_quadrature_defect (a b c : Int) :
    let V : Mat2 := ⟨a, c, c, b⟩
    ((a + b) * (a + b) = 4 * matDet V + (a - b) * (a - b) + 4 * (c * c)) ∧
    (4 * matDet V ≤ (a + b) * (a + b)) ∧
    ((a ≠ b ∨ c ≠ 0) → 4 * matDet V < (a + b) * (a + b)) := by
  dsimp only [matDet]
  have hid : (a + b) * (a + b) = 4 * (a * b - c * c) + (a - b) * (a - b) + 4 * (c * c) := by
    have h1 : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]; omega
    have h2 : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]; omega
    rw [h1, h2, Int.mul_sub]; omega
  have hab_nn := sq_nonneg (a - b)
  have hc_nn := sq_nonneg c
  refine ⟨hid, by omega, ?_⟩
  intro hne
  have hpos_sq : ∀ z : Int, z ≠ 0 → 0 < z * z := by
    intro z hz
    by_cases hp : 0 < z
    · exact Int.mul_pos hp hp
    · have hn : 0 < -z := by omega
      have h := Int.mul_pos hn hn
      rw [Int.neg_mul_neg] at h; exact h
  cases hne with
  | inl hab =>
    have h1 := hpos_sq (a - b) (by omega)
    omega
  | inr hc =>
    have h1 := hpos_sq c hc
    omega

/-- Theorem 3 (Universal Positive-Domain Cleared-Denominator PPT Entanglement-Energy Floor):
    For ALL strictly positive integers p > 0, q > 0 representing a positive rational symplectic
    partial-transpose eigenvalue nu_PT = p / q > 0:
      8 * p * q > 0 (positive denominator of (1 - 2*nu_PT)^2 / (8*nu_PT)),
      (q - 2*p)^2 = q^2 - 4*p*q + 4*p^2 >= 0,
      and (q - 2*p)^2 = 0 <-> q = 2*p (the classical PPT boundary nu_PT = 1/2). -/
theorem entanglement_energy_floor (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    (0 < 8 * (p * q)) ∧
    ((q - 2 * p) * (q - 2 * p) = q * q - 4 * (p * q) + 4 * (p * p)) ∧
    (0 ≤ (q - 2 * p) * (q - 2 * p)) ∧
    ((q - 2 * p) * (q - 2 * p) = 0 ↔ q = 2 * p) := by
  have hpq_pos : 0 < p * q := Int.mul_pos hp hq
  have hexp : (q - 2 * p) * (q - 2 * p) = q * q - 4 * (p * q) + 4 * (p * p) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (2 * p) q]
    have h1 : q * (2 * p) = 2 * (p * q) := by
      calc q * (2 * p) = (2 * p) * q := Int.mul_comm q (2 * p)
        _ = 2 * (p * q) := Int.mul_assoc 2 p q
    have h2 : (2 * p) * (2 * p) = 4 * (p * p) := by
      calc (2 * p) * (2 * p) = 2 * (p * (2 * p)) := Int.mul_assoc _ _ _
        _ = 2 * (2 * (p * p)) := by rw [← Int.mul_assoc p 2 p, Int.mul_comm p 2, Int.mul_assoc]
        _ = 4 * (p * p) := by rw [← Int.mul_assoc]; rfl
    rw [h1, h2]; omega
  refine ⟨by omega, hexp, sq_nonneg _, ?_⟩
  constructor
  · intro hz
    by_cases h0 : q - 2 * p = 0
    · omega
    · by_cases hpos : 0 < q - 2 * p
      · have := Int.mul_pos hpos hpos; omega
      · have hneg : 0 < -(q - 2 * p) := by omega
        have h := Int.mul_pos hneg hneg
        rw [Int.neg_mul_neg] at h; omega
  · intro hqeq
    have : q - 2 * p = 0 := by omega
    rw [this]; rfl

/-! ## Section 3: Arbitrary-Collar Gaussian Markov Schur-Complement Decoupling -/

/-- Theorem 4 (Universal Arbitrary-Collar Gaussian Markov Schur-Complement Decoupling):
    For ALL precision parameters A, B, C, D, E : Int with zero A-C precision coupling (K_AC = 0)
    and ANY variables u, v, w : Int (for ARBITRARY separating collar value v, NOT just v = 0!):
      (A * E) * (A u^2 + 2 B u v + C v^2 + 2 D v w + E w^2)
        = E * (A u + B v)^2 + A * (E w + D v)^2 + (A * E * C - E * B^2 - A * D^2) * v^2.
    Thus conditioned on ANY collar value v, the joint Gaussian exponent splits strictly into
    an (u | v) conditional quadratic, a (w | v) conditional quadratic, and a pure v-marginal
    Schur complement, with ZERO u-w cross coupling (conditional independence u _|_ w | v)! -/
theorem markov_collar_schur_decoupling (A B C D E u v w : Int) :
    (A * E) * (A * (u * u) + 2 * B * (u * v) + C * (v * v) + 2 * D * (v * w) + E * (w * w)) =
      E * ((A * u + B * v) * (A * u + B * v)) +
      A * ((E * w + D * v) * (E * w + D * v)) +
      (A * E * C - E * (B * B) - A * (D * D)) * (v * v) := by
  have h1 : (A * u + B * v) * (A * u + B * v) =
      A * A * (u * u) + 2 * (A * B * (u * v)) + B * B * (v * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : A * u * (A * u) = A * A * (u * u) := by simp only [Int.mul_assoc, Int.mul_left_comm]
    have t2 : A * u * (B * v) = A * B * (u * v) := by simp only [Int.mul_assoc, Int.mul_left_comm]
    have t3 : B * v * (A * u) = A * B * (u * v) := by
      simp only [Int.mul_assoc, Int.mul_left_comm]
      rw [Int.mul_comm v u]
    have t4 : B * v * (B * v) = B * B * (v * v) := by simp only [Int.mul_assoc, Int.mul_left_comm]
    rw [t1, t2, t3, t4]; omega
  have h2 : (E * w + D * v) * (E * w + D * v) =
      E * E * (w * w) + 2 * (E * D * (v * w)) + D * D * (v * v) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : E * w * (E * w) = E * E * (w * w) := by simp only [Int.mul_assoc, Int.mul_left_comm]
    have t2 : E * w * (D * v) = E * D * (v * w) := by
      simp only [Int.mul_assoc, Int.mul_left_comm]
      rw [Int.mul_comm w v]
    have t3 : D * v * (E * w) = E * D * (v * w) := by simp only [Int.mul_assoc, Int.mul_left_comm]
    have t4 : D * v * (D * v) = D * D * (v * v) := by simp only [Int.mul_assoc, Int.mul_left_comm]
    rw [t1, t2, t3, t4]; omega
  rw [h1, h2]
  simp only [Int.mul_add, Int.sub_mul]
  have e1 : A * E * (A * (u * u)) = E * (A * A * (u * u)) := by
    simp only [Int.mul_assoc, Int.mul_left_comm]
  have e2 : A * E * (2 * B * (u * v)) = E * (2 * (A * B * (u * v))) := by
    simp only [Int.mul_assoc, Int.mul_left_comm]
  have e3 : A * E * (C * (v * v)) = A * E * C * (v * v) := by
    simp only [Int.mul_assoc]
  have e4 : A * E * (2 * D * (v * w)) = A * (2 * (E * D * (v * w))) := by
    simp only [Int.mul_assoc, Int.mul_left_comm]
  have e5 : A * E * (E * (w * w)) = A * (E * E * (w * w)) := by
    simp only [Int.mul_assoc, Int.mul_left_comm]
  have e6 : E * (B * B * (v * v)) = E * (B * B) * (v * v) := by
    simp only [Int.mul_assoc]
  have e7 : A * (D * D * (v * v)) = A * (D * D) * (v * v) := by
    simp only [Int.mul_assoc]
  rw [e1, e2, e3, e4, e5, e6, e7]
  omega

/-! ## Section 4: Strict Cleared-Denominator Geometric Decay -/

def ipow (x : Int) : Nat → Int
  | 0 => 1
  | n + 1 => x * ipow x n

theorem ipow_pos {x : Int} (hx : 0 < x) (d : Nat) : 0 < ipow x d := by
  induction d with
  | zero => unfold ipow; omega
  | succ d ih => unfold ipow; exact Int.mul_pos hx ih

/-- Theorem 5 (Universal Strict Cleared-Denominator Geometric Decay):
    For ALL strictly positive integers 0 < r < q (exact rational contraction factor r / q < 1)
    and EVERY distance d : Nat:
      (a) r^(d + 1) < q * r^d  (strict single-step geometric ratio contraction);
      (b) r^(d + 1) < q^(d + 1) (strict cumulative contraction after d + 1 steps). -/
theorem strict_geometric_decay (r q : Int) (hr : 0 < r) (hrq : r < q) (d : Nat) :
    ipow r (d + 1) < q * ipow r d ∧ ipow r (d + 1) < ipow q (d + 1) := by
  have hpos_r := ipow_pos hr d
  have hq : 0 < q := by omega
  have hstep : ipow r (d + 1) < q * ipow r d := by
    change r * ipow r d < q * ipow r d
    have hd : 0 < (q - r) * ipow r d := Int.mul_pos (by omega) hpos_r
    rw [Int.sub_mul] at hd; omega
  have hcum : ∀ k : Nat, ipow r (k + 1) < ipow q (k + 1) := by
    intro k
    induction k with
    | zero =>
      change r * 1 < q * 1
      simp only [Int.mul_one]
      exact hrq
    | succ k ih =>
      change r * ipow r (k + 1) < q * ipow q (k + 1)
      have h1 : r * ipow r (k + 1) < r * ipow q (k + 1) :=
        Int.mul_lt_mul_of_pos_left ih hr
      have hpos_q := ipow_pos hq (k + 1)
      have h2 : r * ipow q (k + 1) < q * ipow q (k + 1) := by
        have hd : 0 < (q - r) * ipow q (k + 1) := Int.mul_pos (by omega) hpos_q
        rw [Int.sub_mul] at hd; omega
      omega
  exact ⟨hstep, hcum d⟩

end GaussianSymplecticCore
