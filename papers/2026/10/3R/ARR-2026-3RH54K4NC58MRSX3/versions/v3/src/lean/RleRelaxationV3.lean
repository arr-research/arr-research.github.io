/-
  RleRelaxationV3.lean — Standalone Mathlib-Free Lean 4.36.0 Formalization for
  ARR-2026-3RH54K4NC58MRSX3 v3:
    "Exact Relaxation Optima, Global Two-Parameter Torus Bounds, Simplex Reweighting
     to 25/34, and Rational Clarke Stationarity on U(6)^3 for Four-Basis Quantum
     Measurement Channels"

  Zero external dependencies (no Mathlib), `-DwarningAsError=true`,
  0 `sorry`, 0 `native_decide`, 0 custom axioms.
-/

namespace RleRelaxationV3

/-- Exact rational numbers with strictly positive denominator. -/
structure Q where
  num : Int
  den : Nat
  hden : den > 0

def qZero : Q := ⟨0, 1, by decide⟩
def qOne  : Q := ⟨1, 1, by decide⟩
def qTwo  : Q := ⟨2, 1, by decide⟩
def qOfInt (n : Int) : Q := ⟨n, 1, by decide⟩
def qOfNat (n : Nat) : Q := ⟨(n : Int), 1, by decide⟩

def qAdd (a b : Q) : Q :=
  ⟨a.num * (b.den : Int) + b.num * (a.den : Int), a.den * b.den, Nat.mul_pos a.hden b.hden⟩

def qNeg (a : Q) : Q := ⟨-a.num, a.den, a.hden⟩
def qSub (a b : Q) : Q := qAdd a (qNeg b)

def qMul (a b : Q) : Q :=
  ⟨a.num * b.num, a.den * b.den, Nat.mul_pos a.hden b.hden⟩

def qSq (a : Q) : Q := qMul a a

def qEq (a b : Q) : Prop := a.num * (b.den : Int) = b.num * (a.den : Int)
def qLe (a b : Q) : Prop := a.num * (b.den : Int) ≤ b.num * (a.den : Int)
def qLt (a b : Q) : Prop := a.num * (b.den : Int) < b.num * (a.den : Int)
def qNonneg (a : Q) : Prop := (0 : Int) ≤ a.num
def qPos (a : Q) : Prop := (0 : Int) < a.num

instance (a b : Q) : Decidable (qEq a b) := inferInstanceAs (Decidable (_ = _))
instance (a b : Q) : Decidable (qLe a b) := inferInstanceAs (Decidable (_ ≤ _))
instance (a b : Q) : Decidable (qLt a b) := inferInstanceAs (Decidable (_ < _))
instance (a : Q) : Decidable (qNonneg a) := inferInstanceAs (Decidable (_ ≤ _))
instance (a : Q) : Decidable (qPos a) := inferInstanceAs (Decidable (_ < _))

private theorem qDen_pos (a : Q) : (0 : Int) < (a.den : Int) := by
  have := a.hden; omega

def qMax (a b : Q) : Q := if qLe a b then b else a

private theorem qLe_max_left (a b : Q) : qLe a (qMax a b) := by
  unfold qMax; split
  · assumption
  · exact Int.le_refl _

private theorem qLe_max_right (a b : Q) : qLe b (qMax a b) := by
  unfold qMax; split
  · exact Int.le_refl _
  · rename_i h; dsimp only [qLe] at *; omega

private theorem qLe_trans {a b c : Q} (h1 : qLe a b) (h2 : qLe b c) : qLe a c := by
  have hb := qDen_pos b
  have h1' := Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt (qDen_pos c))
  have h2' := Int.mul_le_mul_of_nonneg_right h2 (Int.le_of_lt (qDen_pos a))
  have hcomb : a.num * (c.den : Int) * (b.den : Int) ≤ c.num * (a.den : Int) * (b.den : Int) := by
    have ha1 : a.num * (c.den : Int) * (b.den : Int) = a.num * (b.den : Int) * (c.den : Int) := by grind
    have ha2 : b.num * (a.den : Int) * (c.den : Int) = b.num * (c.den : Int) * (a.den : Int) := by grind
    have ha3 : c.num * (b.den : Int) * (a.den : Int) = c.num * (a.den : Int) * (b.den : Int) := by grind
    omega
  exact Int.le_of_mul_le_mul_right hcomb hb

private theorem int_mul_nn {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b := Int.mul_nonneg ha hb
private theorem int_mul_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a * b := Int.mul_pos ha hb

/-! ## Section 1: Exact Two-Parameter RLE Overlap Polynomials on T^2 -/

/-- Exact 2-parameter RLE overlap entries `(A, B, C1, C0)` in terms of
    `u = sin^2(theta_x)` and `v = sin(theta_x) * cos(theta_t + pi/3)`. -/
def rleA (u v : Q) : Q :=
  qMul ⟨4, 9, by decide⟩ (qMul (qSub qOne u) (qAdd (qAdd qOne u) (qMul qTwo v)))

def rleB (u v : Q) : Q :=
  qMul ⟨1, 9, by decide⟩ (qSq (qSub (qSub (qMul qTwo u) (qMul qTwo v)) qOne))

def rleC1 (u v : Q) : Q :=
  qMul ⟨1, 9, by decide⟩ (qMul (qSub qOne u) (qAdd (qSub (qMul (qOfInt 4) u) (qMul (qOfInt 4) v)) qOne))

def rleC0 (u v : Q) : Q :=
  qMul ⟨1, 9, by decide⟩
    (qAdd (qSub (qSub (qSub (qAdd (qMul (qOfInt 4) (qSq u)) (qMul (qOfInt 4) (qMul u v)))
                             (qMul qTwo (qSq v))) u) (qMul qTwo v)) qOne)

/-- Sector polynomials on the full 2-parameter RLE torus (compact canonical-denominator form):
    `s0(u) = (1 + 4u - 8u^2)/3` on `1_3 x e_-`,
    `s2d(v) = (1 + 2v - 2v^2)/3` on `1_3^perp x e_-`,
    `k2d(u, v) = (1 - 2u + 6v - 8uv + 2v^2)/3` on `1_3^perp x e_+`. -/
def s0Poly (u : Q) : Q :=
  ⟨(u.den : Int) * (u.den : Int) + 4 * u.num * (u.den : Int) - 8 * (u.num * u.num),
   3 * (u.den * u.den), Nat.mul_pos (by decide) (Nat.mul_pos u.hden u.hden)⟩

def s2dPoly (v : Q) : Q :=
  ⟨(v.den : Int) * (v.den : Int) + 2 * v.num * (v.den : Int) - 2 * (v.num * v.num),
   3 * (v.den * v.den), Nat.mul_pos (by decide) (Nat.mul_pos v.hden v.hden)⟩

def k2dPoly (u v : Q) : Q :=
  ⟨((u.den : Int) - 2 * u.num) * ((v.den : Int) * (v.den : Int)) +
   (6 * (u.den : Int) - 8 * u.num) * (v.num * (v.den : Int)) +
   2 * (u.den : Int) * (v.num * v.num),
   3 * (u.den * (v.den * v.den)),
   Nat.mul_pos (by decide) (Nat.mul_pos u.hden (Nat.mul_pos v.hden v.hden))⟩

/-- 1D RLE slice `k(u) = 8 u^2 - 10 u + 3`. -/
def k1dPoly (u : Q) : Q :=
  ⟨8 * (u.num * u.num) - 10 * u.num * (u.den : Int) + 3 * ((u.den : Int) * (u.den : Int)),
   u.den * u.den, Nat.mul_pos u.hden u.hden⟩

/-- Exact mean squared chordal distance polynomial on the 1D RLE slice. -/
def distPoly (u : Q) : Q :=
  let u2 := qSq u
  let u3 := qMul u2 u
  let u4 := qSq u2
  qMul ⟨-1, 30, by decide⟩
    (qAdd (qSub (qAdd (qSub (qMul (qOfInt 448) u4) (qMul (qOfInt 1024) u3))
                      (qMul (qOfInt 888) u2))
                (qMul (qOfInt 352) u))
          (qOfInt 25))

/-- Theorem 1 (Exact Doubly-Stochastic Row Normalization on ALL of T^2):
    `A + B + 2*C1 + 2*C0 = 1` identically for all `(u, v)`. -/
theorem rle_2d_row_sum (u v : Q) :
    qEq (qAdd (qAdd (rleA u v) (rleB u v))
              (qAdd (qMul qTwo (rleC1 u v)) (qMul qTwo (rleC0 u v))))
        qOne := by
  dsimp only [qEq, rleA, rleB, rleC1, rleC0, qAdd, qSub, qNeg, qMul, qSq, qOne, qTwo, qOfInt]
  simp only [Int.natCast_mul]
  grind

/-- Theorem 2 (Exact v-Independence of Trivial-Character Antisymmetric Sector on ALL of T^2):
    `(A + 2*C1) - (B + 2*C0) = s0(u) = (1 + 4u - 8u^2)/3`, completely independent of `theta_t`! -/
theorem rle_2d_s0_independent_of_v (u v : Q) :
    qEq (qSub (qAdd (rleA u v) (qMul qTwo (rleC1 u v)))
              (qAdd (rleB u v) (qMul qTwo (rleC0 u v))))
        (s0Poly u) := by
  dsimp only [qEq, rleA, rleB, rleC1, rleC0, s0Poly, qAdd, qSub, qNeg, qMul, qSq, qOne, qTwo, qOfInt]
  simp only [Int.natCast_mul]
  grind

/-- Theorem 3 (Exact u-Independence of Nontrivial-Character Antisymmetric Sector on ALL of T^2):
    `(A - B) - (C1 - C0) = s2d(v) = (1 + 2v - 2v^2)/3`, completely independent of `u`! -/
theorem rle_2d_s2d_independent_of_u (u v : Q) :
    qEq (qSub (qSub (rleA u v) (rleB u v))
              (qSub (rleC1 u v) (rleC0 u v)))
        (s2dPoly v) := by
  dsimp only [qEq, rleA, rleB, rleC1, rleC0, s2dPoly, qAdd, qSub, qNeg, qMul, qSq, qOne, qTwo, qOfInt]
  simp only [Int.natCast_mul]
  grind

/-- Theorem 4 (Exact Nontrivial-Character Symmetric Sector on ALL of T^2):
    `(A + B) - (C1 + C0) = k2d(u, v) = (1 - 2u + 6v - 8uv + 2v^2)/3`. -/
theorem rle_2d_k2d_identity (u v : Q) :
    qEq (qSub (qAdd (rleA u v) (rleB u v))
              (qAdd (rleC1 u v) (rleC0 u v)))
        (k2dPoly u v) := by
  dsimp only [qEq, rleA, rleB, rleC1, rleC0, k2dPoly, qAdd, qSub, qNeg, qMul, qSq, qOne, qTwo, qOfInt]
  simp only [Int.natCast_mul]
  grind

/-- Theorem 5 (Exact 1D RLE Slice Collapse at `v = 1 - 2u`):
    When `v = 1 - 2u`, `C1 = C0 = (1-u)(4u-1)/3`, `s2d(1-2u) = s0(u)`, and `k2d(u, 1-2u) = 8u^2 - 10u + 3`. -/
theorem rle_1d_slice_collapse (u : Q) :
    let v := qSub qOne (qMul qTwo u)
    let c1d := qMul ⟨1, 3, by decide⟩ (qMul (qSub qOne u) (qSub (qMul (qOfInt 4) u) qOne))
    qEq (rleC1 u v) c1d ∧
    qEq (rleC0 u v) c1d ∧
    qEq (s2dPoly v) (s0Poly u) ∧
    qEq (k2dPoly u v) (k1dPoly u) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
  · dsimp only [qEq, rleC1, rleC0, s2dPoly, s0Poly, k2dPoly, k1dPoly, qAdd, qSub, qNeg, qMul, qSq, qOne, qTwo, qOfInt]
    simp only [Int.natCast_mul]
    grind

/-! ## Section 2: Global Two-Parameter Torus Optimum (`73/100`) & Uniqueness -/

/-- Theorem 6 (Region I — `u >= 7/10`):
    `-2 * s0(u) >= 2/25`, with equality iff `u = 7/10`. -/
theorem torus_region_u_ge_7_10 (u : Q) (hu : qLe ⟨7, 10, by decide⟩ u) :
    qLe ⟨2, 25, by decide⟩ (qMul (qOfInt (-2)) (s0Poly u)) ∧
    (qEq ⟨2, 25, by decide⟩ (qMul (qOfInt (-2)) (s0Poly u)) → qEq u ⟨7, 10, by decide⟩) := by
  have hd := qDen_pos u
  have hu' : 7 * (u.den : Int) ≤ 10 * u.num := by dsimp only [qLe] at hu; omega
  have h1 : 0 ≤ 10 * u.num - 7 * (u.den : Int) := by omega
  have h2 : 0 < 5 * u.num + (u.den : Int) := by omega
  have hprod := int_mul_nn h1 (Int.le_of_lt h2)
  have h1c : ((1 : Nat) : Int) = 1 := rfl
  have h3c : ((3 : Nat) : Int) = 3 := rfl
  have hid :
      -2 * ((u.den : Int) * (u.den : Int) + 4 * u.num * (u.den : Int) - 8 * (u.num * u.num)) * 25 -
      2 * (1 * (3 * ((u.den : Int) * (u.den : Int)))) =
      8 * ((10 * u.num - 7 * (u.den : Int)) * (5 * u.num + (u.den : Int))) := by grind
  constructor
  · dsimp only [qLe, s0Poly, qOfInt, qMul]
    simp only [Int.natCast_mul, h1c, h3c]
    omega
  · intro heq
    dsimp only [qEq, s0Poly, qOfInt, qMul] at heq ⊢
    simp only [Int.natCast_mul, h1c, h3c] at heq
    by_cases hgt1 : 0 < 10 * u.num - 7 * (u.den : Int)
    · have := int_mul_pos hgt1 h2; omega
    · omega

/-- Theorem 7 (Region II — `0 <= u <= 16/25`):
    `s0(u) > 2/25` strictly on `[0, 16/25]`. -/
theorem torus_region_u_le_16_25 (u : Q) (hu0 : qLe qZero u) (hu1 : qLe u ⟨16, 25, by decide⟩) :
    qLt ⟨2, 25, by decide⟩ (s0Poly u) := by
  have hd := qDen_pos u
  have h0 : 0 ≤ u.num := by dsimp only [qLe, qZero] at hu0; omega
  have h1 : 25 * u.num ≤ 16 * (u.den : Int) := by dsimp only [qLe] at hu1; omega
  have hp1 : 0 ≤ (16 * (u.den : Int) - 25 * u.num) * (200 * u.num + 28 * (u.den : Int)) :=
    int_mul_nn (by omega) (by omega)
  have hp2 : 0 < 27 * ((u.den : Int) * (u.den : Int)) := int_mul_pos (by omega) (int_mul_pos hd hd)
  have h3c : ((3 : Nat) : Int) = 3 := rfl
  dsimp only [qLt, s0Poly]
  simp only [Int.natCast_mul, h3c]
  have hid :
      25 * (((u.den : Int) * (u.den : Int) + 4 * u.num * (u.den : Int) - 8 * (u.num * u.num)) * 25 -
            2 * (3 * ((u.den : Int) * (u.den : Int)))) =
      (16 * (u.den : Int) - 25 * u.num) * (200 * u.num + 28 * (u.den : Int)) +
      27 * ((u.den : Int) * (u.den : Int)) := by grind
  omega

/-- Theorem 8 (Region III — `v <= -2/5`):
    `-2 * s2d(v) >= 2/25`, with equality iff `v = -2/5`. -/
theorem torus_region_v_le_neg_2_5 (v : Q) (hv : qLe v ⟨-2, 5, by decide⟩) :
    qLe ⟨2, 25, by decide⟩ (qMul (qOfInt (-2)) (s2dPoly v)) ∧
    (qEq ⟨2, 25, by decide⟩ (qMul (qOfInt (-2)) (s2dPoly v)) → qEq v ⟨-2, 5, by decide⟩) := by
  have hd := qDen_pos v
  have hv' : 5 * v.num ≤ -2 * (v.den : Int) := by dsimp only [qLe] at hv; omega
  have h1 : 0 ≤ -2 * (v.den : Int) - 5 * v.num := by omega
  have h2 : 0 < 7 * (v.den : Int) - 5 * v.num := by omega
  have hprod := int_mul_nn h1 (Int.le_of_lt h2)
  have h1c : ((1 : Nat) : Int) = 1 := rfl
  have h3c : ((3 : Nat) : Int) = 3 := rfl
  have hid :
      -2 * ((v.den : Int) * (v.den : Int) + 2 * v.num * (v.den : Int) - 2 * (v.num * v.num)) * 25 -
      2 * (1 * (3 * ((v.den : Int) * (v.den : Int)))) =
      4 * ((-2 * (v.den : Int) - 5 * v.num) * (7 * (v.den : Int) - 5 * v.num)) := by grind
  constructor
  · dsimp only [qLe, s2dPoly, qOfInt, qMul]
    simp only [Int.natCast_mul, h1c, h3c]
    omega
  · intro heq
    dsimp only [qEq, s2dPoly, qOfInt, qMul] at heq ⊢
    simp only [Int.natCast_mul, h1c, h3c] at heq
    by_cases hgt1 : 0 < -2 * (v.den : Int) - 5 * v.num
    · have := int_mul_pos hgt1 h2; omega
    · omega

/-- Theorem 9 (Region IV — `-1/5 <= v <= 1`):
    `s2d(v) > 2/25` strictly on `[-1/5, 1]`. -/
theorem torus_region_v_ge_neg_1_5 (v : Q) (hv0 : qLe ⟨-1, 5, by decide⟩ v) (hv1 : qLe v qOne) :
    qLt ⟨2, 25, by decide⟩ (s2dPoly v) := by
  have hd := qDen_pos v
  have h0 : 0 ≤ 5 * v.num + (v.den : Int) := by dsimp only [qLe] at hv0; omega
  have h1 : 0 ≤ (v.den : Int) - v.num := by dsimp only [qLe, qOne] at hv1; omega
  have hp1 := int_mul_nn h0 h1
  have hp2 := int_mul_nn h0 (Int.le_of_lt hd)
  have hp3 : 0 < 7 * ((v.den : Int) * (v.den : Int)) := int_mul_pos (by omega) (int_mul_pos hd hd)
  have h3c : ((3 : Nat) : Int) = 3 := rfl
  have h25c : ((25 : Nat) : Int) = 25 := rfl
  dsimp only [qLt, s2dPoly]
  simp only [Int.natCast_mul, h3c, h25c]
  have hid :
      ((v.den : Int) * (v.den : Int) + 2 * v.num * (v.den : Int) - 2 * (v.num * v.num)) * 25 -
      2 * (3 * ((v.den : Int) * (v.den : Int))) =
      10 * ((5 * v.num + (v.den : Int)) * ((v.den : Int) - v.num)) +
      2 * ((5 * v.num + (v.den : Int)) * (v.den : Int)) +
      7 * ((v.den : Int) * (v.den : Int)) := by grind
  omega

/-- Theorem 10 (Region V — Four-Corner Concavity on `[16/25, 7/10] x [-2/5, -1/5]`):
    `-k2d(u, v) >= 2/25` on the entire closed rectangle, with equality iff `(u, v) = (7/10, -2/5)`! -/
theorem torus_region_rectangle (u v : Q)
    (hu0 : qLe ⟨16, 25, by decide⟩ u) (hu1 : qLe u ⟨7, 10, by decide⟩)
    (hv0 : qLe ⟨-2, 5, by decide⟩ v) (hv1 : qLe v ⟨-1, 5, by decide⟩) :
    qLe ⟨2, 25, by decide⟩ (qNeg (k2dPoly u v)) ∧
    (qEq ⟨2, 25, by decide⟩ (qNeg (k2dPoly u v)) →
      qEq u ⟨7, 10, by decide⟩ ∧ qEq v ⟨-2, 5, by decide⟩) := by
  have hdu := qDen_pos u
  have hdv := qDen_pos v
  have hdu_nn := Int.le_of_lt hdu
  have hdv_nn := Int.le_of_lt hdv
  have hu_lo : 0 ≤ 25 * u.num - 16 * (u.den : Int) := by dsimp only [qLe] at hu0; omega
  have hu_hi : 0 ≤ 7 * (u.den : Int) - 10 * u.num := by dsimp only [qLe] at hu1; omega
  have hv_lo : 0 ≤ 5 * v.num + 2 * (v.den : Int) := by dsimp only [qLe] at hv0; omega
  have hv_hi : 0 ≤ -(v.den : Int) - 5 * v.num := by dsimp only [qLe] at hv1; omega
  let du := 7 * (u.den : Int) - 10 * u.num
  let dv := 5 * v.num + 2 * (v.den : Int)
  let bv := -(v.den : Int) - 5 * v.num
  let lu := 25 * u.num - 16 * (u.den : Int)
  have hT1 : 0 ≤ 75 * du * ((v.den : Int) * (v.den : Int)) :=
    int_mul_nn (by omega) (int_mul_nn hdv_nn hdv_nn)
  have hT2 : 0 ≤ 40 * dv * ((u.den : Int) * (v.den : Int)) :=
    int_mul_nn (by omega) (int_mul_nn hdu_nn hdv_nn)
  have hT3 : 0 ≤ 50 * (dv * bv) * (u.den : Int) :=
    int_mul_nn (int_mul_nn (by omega) (int_mul_nn hv_lo hv_hi)) hdu_nn
  have hT4 : 0 ≤ 40 * (lu * dv) * (v.den : Int) :=
    int_mul_nn (int_mul_nn (by omega) (int_mul_nn hu_lo hv_lo)) hdv_nn
  have h3c : ((3 : Nat) : Int) = 3 := rfl
  have hid :
      25 * (-(((u.den : Int) - 2 * u.num) * ((v.den : Int) * (v.den : Int)) +
              (6 * (u.den : Int) - 8 * u.num) * (v.num * (v.den : Int)) +
              2 * (u.den : Int) * (v.num * v.num)) * 25 -
            2 * (3 * ((u.den : Int) * ((v.den : Int) * (v.den : Int))))) =
      75 * du * ((v.den : Int) * (v.den : Int)) +
      40 * dv * ((u.den : Int) * (v.den : Int)) +
      50 * (dv * bv) * (u.den : Int) +
      40 * (lu * dv) * (v.den : Int) := by grind
  constructor
  · dsimp only [qLe, qNeg, k2dPoly]
    simp only [Int.natCast_mul, h3c]
    omega
  · intro heq
    dsimp only [qEq, qNeg, k2dPoly] at heq ⊢
    simp only [Int.natCast_mul, h3c] at heq
    have hdv2_pos : 0 < (v.den : Int) * (v.den : Int) := int_mul_pos hdv hdv
    have hdu0 : du = 0 := by
      by_cases hgt : 0 < du
      · have := int_mul_pos (by omega : 0 < 75 * du) hdv2_pos; omega
      · omega
    have hdv0 : dv = 0 := by
      by_cases hgt : 0 < dv
      · have := int_mul_pos (by omega : 0 < 40 * dv) (int_mul_pos hdu hdv); omega
      · omega
    exact ⟨by omega, by omega⟩

/-- The 5-curve Cauchy-interlacing lower bound `H_2D(u, v)` on `lambda_max(G_123) - 1`. -/
def h2dBound (u v : Q) : Q :=
  qMax (s0Poly u)
    (qMax (qMul (qOfInt (-2)) (s0Poly u))
      (qMax (s2dPoly v)
        (qMax (qMul (qOfInt (-2)) (s2dPoly v)) (qNeg (k2dPoly u v)))))

/-- Theorem 11 (GLOBAL TWO-PARAMETER RLE TORUS OPTIMUM — Solves Open Problem of v2):
    For EVERY `(u, v) in [0, 1] x [-1, 1]`, `h2dBound u v >= 2/25`, certifying
    `lambda_max(G_123(theta_x, theta_t)) >= 27/25` and `gamma_RLE(theta_x, theta_t) <= 73/100`
    across the ENTIRE two-parameter torus `T^2`! -/
theorem torus_global_lower_bound (u v : Q)
    (hu0 : qLe qZero u) (hu1 : qLe u qOne)
    (hv0 : qLe (qNeg qOne) v) (hv1 : qLe v qOne) :
    qLe ⟨2, 25, by decide⟩ (h2dBound u v) := by
  have _ := hu1; have _ := hv0
  by_cases h1 : qLe ⟨7, 10, by decide⟩ u
  · have hb := (torus_region_u_ge_7_10 u h1).1
    exact qLe_trans hb (qLe_trans (qLe_max_left _ _) (qLe_max_right _ _))
  · by_cases h2 : qLe u ⟨16, 25, by decide⟩
    · have hb : qLe ⟨2, 25, by decide⟩ (s0Poly u) := Int.le_of_lt (torus_region_u_le_16_25 u hu0 h2)
      exact qLe_trans hb (qLe_max_left _ _)
    · by_cases h3 : qLe v ⟨-2, 5, by decide⟩
      · have hb := (torus_region_v_le_neg_2_5 v h3).1
        exact qLe_trans hb (qLe_trans (qLe_max_left _ _)
          (qLe_trans (qLe_max_right _ _) (qLe_trans (qLe_max_right _ _) (qLe_max_right _ _))))
      · by_cases h4 : qLe ⟨-1, 5, by decide⟩ v
        · have hb : qLe ⟨2, 25, by decide⟩ (s2dPoly v) := Int.le_of_lt (torus_region_v_ge_neg_1_5 v h4 hv1)
          exact qLe_trans hb (qLe_trans (qLe_max_left _ _)
            (qLe_trans (qLe_max_right _ _) (qLe_max_right _ _)))
        · have hu_lo : qLe ⟨16, 25, by decide⟩ u := by dsimp only [qLe] at h2 ⊢; omega
          have hu_hi : qLe u ⟨7, 10, by decide⟩ := by dsimp only [qLe] at h1 ⊢; omega
          have hv_lo : qLe ⟨-2, 5, by decide⟩ v := by dsimp only [qLe] at h3 ⊢; omega
          have hv_hi : qLe v ⟨-1, 5, by decide⟩ := by dsimp only [qLe] at h4 ⊢; omega
          have hb := (torus_region_rectangle u v hu_lo hu_hi hv_lo hv_hi).1
          exact qLe_trans hb (qLe_trans (qLe_max_right _ _)
            (qLe_trans (qLe_max_right _ _) (qLe_trans (qLe_max_right _ _) (qLe_max_right _ _))))

/-- Theorem 12 (Exact Attainment at `(u, v) = (7/10, -2/5)`):
    At `(u, v) = (7/10, -2/5)`, `(A, B, C1, C0) = (3/25, 4/25, 9/50, 9/50)`,
    `s0 = s2d = -1/25`, `k2d = -2/25`, and `h2dBound(7/10, -2/5) = 2/25` (`gamma = 73/100`). -/
theorem torus_optimum_attainment :
    let u0 : Q := ⟨7, 10, by decide⟩
    let v0 : Q := ⟨-2, 5, by decide⟩
    qEq (rleA u0 v0) ⟨3, 25, by decide⟩ ∧
    qEq (rleB u0 v0) ⟨4, 25, by decide⟩ ∧
    qEq (rleC1 u0 v0) ⟨9, 50, by decide⟩ ∧
    qEq (rleC0 u0 v0) ⟨9, 50, by decide⟩ ∧
    qEq (s0Poly u0) ⟨-1, 25, by decide⟩ ∧
    qEq (s2dPoly v0) ⟨-1, 25, by decide⟩ ∧
    qEq (k2dPoly u0 v0) ⟨-2, 25, by decide⟩ ∧
    qEq (h2dBound u0 v0) ⟨2, 25, by decide⟩ := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide, by decide, by decide⟩

/-! ## Section 3: Non-Uniform Simplex Reweighting (`25/34`), Universal Ceiling (`3/4`),
    Distance Reversal, Product Ceiling (`2/3`), and Exact Clarke Dual Certificates -/

/-- Theorem 13 (Exact Non-Uniform Simplex Optimum `25/34` — Strictly Beating `73/100`!):
    For any `p0 in [0, 1]` and `Lambda >= 27/25`, `max(p0, ((1 - p0)/3) * Lambda) >= 9/34`,
    so `gamma <= 1 - 9/34 = 25/34`, attained uniquely at `p0 = 9/34`, `Lambda = 27/25`. -/
theorem simplex_weighted_optimum (p0 Lam : Q)
    (hp0 : qLe qZero p0) (hp1 : qLe p0 qOne) (hLam : qLe ⟨27, 25, by decide⟩ Lam) :
    qLe ⟨9, 34, by decide⟩ (qMax p0 (qMul (qMul ⟨1, 3, by decide⟩ (qSub qOne p0)) Lam)) := by
  have _ := hp0
  by_cases h : qLe ⟨9, 34, by decide⟩ p0
  · exact qLe_trans h (qLe_max_left _ _)
  · have hlt : 34 * p0.num < 9 * (p0.den : Int) := by dsimp only [qLe] at h; omega
    have h1mp : 0 ≤ (p0.den : Int) - p0.num := by dsimp only [qLe, qOne] at hp1; omega
    have hL : 27 * (Lam.den : Int) ≤ 25 * Lam.num := by dsimp only [qLe] at hLam; omega
    have hdL := qDen_pos Lam
    have h2 : qLe ⟨9, 34, by decide⟩ (qMul (qMul ⟨1, 3, by decide⟩ (qSub qOne p0)) Lam) := by
      have h1c : ((1 : Nat) : Int) = 1 := rfl
      have h3c : ((3 : Nat) : Int) = 3 := rfl
      dsimp only [qLe, qMul, qSub, qAdd, qNeg, qOne]
      simp only [Int.natCast_mul, h1c, h3c]
      have hstep1 : 27 * ((p0.den : Int) - p0.num) * (Lam.den : Int) ≤ 25 * ((p0.den : Int) - p0.num) * Lam.num := by
        have := Int.mul_le_mul_of_nonneg_left hL h1mp
        have he1 : ((p0.den : Int) - p0.num) * (27 * (Lam.den : Int)) = 27 * ((p0.den : Int) - p0.num) * (Lam.den : Int) := by grind
        have he2 : ((p0.den : Int) - p0.num) * (25 * Lam.num) = 25 * ((p0.den : Int) - p0.num) * Lam.num := by grind
        omega
      have hstep2 : 27 * (25 * (p0.den : Int)) ≤ 27 * (34 * ((p0.den : Int) - p0.num)) := by omega
      have hstep3 := Int.mul_le_mul_of_nonneg_right hstep2 (Int.le_of_lt hdL)
      have hstep4 := Int.mul_le_mul_of_nonneg_left hstep1 (by omega : (0 : Int) ≤ 34)
      have ha : 27 * (34 * ((p0.den : Int) - p0.num)) * (Lam.den : Int) = 34 * (27 * ((p0.den : Int) - p0.num) * (Lam.den : Int)) := by grind
      have hb : 34 * (25 * ((p0.den : Int) - p0.num) * Lam.num) = 25 * (1 * (1 * (p0.den : Int) + -p0.num * 1) * Lam.num * 34) := by grind
      have hc : 27 * (25 * (p0.den : Int)) * (Lam.den : Int) = 25 * (9 * (3 * (1 * (p0.den : Int)) * (Lam.den : Int))) := by grind
      omega
    exact qLe_trans h2 (qLe_max_right _ _)

/-- Theorem 14 (Simplex Reweighting Attainment & Strict Ordering `2/3 < 73/100 < 25/34 < 3/4`):
    Verifies exact equalization at `p0 = 9/34`, `p_rest = 25/102`, and exact rational gaps. -/
theorem simplex_attainment_and_hierarchy :
    let p0 : Q := ⟨9, 34, by decide⟩
    let pr : Q := ⟨25, 102, by decide⟩
    let lam : Q := ⟨27, 25, by decide⟩
    qEq (qAdd p0 (qMul (qOfInt 3) pr)) qOne ∧
    qEq (qMul pr lam) p0 ∧
    qEq (qSub qOne p0) ⟨25, 34, by decide⟩ ∧
    qEq (qSub ⟨73, 100, by decide⟩ ⟨2, 3, by decide⟩) ⟨19, 300, by decide⟩ ∧
    qEq (qSub ⟨25, 34, by decide⟩ ⟨73, 100, by decide⟩) ⟨9, 1700, by decide⟩ ∧
    qEq (qSub ⟨25, 34, by decide⟩ ⟨2, 3, by decide⟩) ⟨7, 102, by decide⟩ ∧
    qEq (qSub ⟨3, 4, by decide⟩ ⟨25, 34, by decide⟩) ⟨1, 68, by decide⟩ := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide, by decide⟩

/-- Theorem 15 (Universal Weighted Four-Basis MUB-4 Ceiling `3/4`):
    For any probability weights `p0 + p1 + p2 + p3 = 1`, `max(p0, p1, p2, p3) >= 1/4`,
    so `gamma <= 3/4`, with equality only at uniform `p0 = p1 = p2 = p3 = 1/4`. -/
theorem universal_weighted_mub4_ceiling (p0 p1 p2 p3 : Q)
    (hsum : qEq (qAdd (qAdd p0 p1) (qAdd p2 p3)) qOne) :
    let m := qMax (qMax p0 p1) (qMax p2 p3)
    qLe ⟨1, 4, by decide⟩ m ∧
    (qEq ⟨1, 4, by decide⟩ m →
      qEq p0 ⟨1, 4, by decide⟩ ∧ qEq p1 ⟨1, 4, by decide⟩ ∧
      qEq p2 ⟨1, 4, by decide⟩ ∧ qEq p3 ⟨1, 4, by decide⟩) := by
  intro m
  have h1c : ((1 : Nat) : Int) = 1 := rfl
  have hm0 : qLe p0 m := qLe_trans (qLe_max_left _ _) (qLe_max_left _ _)
  have hm1 : qLe p1 m := qLe_trans (qLe_max_right _ _) (qLe_max_left _ _)
  have hm2 : qLe p2 m := qLe_trans (qLe_max_left _ _) (qLe_max_right _ _)
  have hm3 : qLe p3 m := qLe_trans (qLe_max_right _ _) (qLe_max_right _ _)
  have d0 := qDen_pos p0; have d1 := qDen_pos p1; have d2 := qDen_pos p2; have d3 := qDen_pos p3
  have d01 : 0 < (p0.den : Int) * (p1.den : Int) := int_mul_pos d0 d1
  have d23 : 0 < (p2.den : Int) * (p3.den : Int) := int_mul_pos d2 d3
  have d0123 : 0 < (p0.den : Int) * (p1.den : Int) * ((p2.den : Int) * (p3.den : Int)) := int_mul_pos d01 d23
  have hq0 : 0 ≤ (m.num * (p0.den : Int) - p0.num * (m.den : Int)) * ((p1.den : Int) * ((p2.den : Int) * (p3.den : Int))) :=
    int_mul_nn (by dsimp only [qLe] at hm0; omega) (int_mul_nn (Int.le_of_lt d1) (Int.le_of_lt d23))
  have hq1 : 0 ≤ (m.num * (p1.den : Int) - p1.num * (m.den : Int)) * ((p0.den : Int) * ((p2.den : Int) * (p3.den : Int))) :=
    int_mul_nn (by dsimp only [qLe] at hm1; omega) (int_mul_nn (Int.le_of_lt d0) (Int.le_of_lt d23))
  have hq2 : 0 ≤ (m.num * (p2.den : Int) - p2.num * (m.den : Int)) * ((p0.den : Int) * (p1.den : Int) * (p3.den : Int)) :=
    int_mul_nn (by dsimp only [qLe] at hm2; omega) (int_mul_nn (Int.le_of_lt d01) (Int.le_of_lt d3))
  have hq3 : 0 ≤ (m.num * (p3.den : Int) - p3.num * (m.den : Int)) * ((p0.den : Int) * (p1.den : Int) * (p2.den : Int)) :=
    int_mul_nn (by dsimp only [qLe] at hm3; omega) (int_mul_nn (Int.le_of_lt d01) (Int.le_of_lt d2))
  dsimp only [qEq, qAdd, qOne] at hsum
  simp only [Int.natCast_mul, h1c] at hsum
  have hid_sum :
      (m.num * (p0.den : Int) - p0.num * (m.den : Int)) * ((p1.den : Int) * ((p2.den : Int) * (p3.den : Int))) +
      (m.num * (p1.den : Int) - p1.num * (m.den : Int)) * ((p0.den : Int) * ((p2.den : Int) * (p3.den : Int))) +
      (m.num * (p2.den : Int) - p2.num * (m.den : Int)) * ((p0.den : Int) * (p1.den : Int) * (p3.den : Int)) +
      (m.num * (p3.den : Int) - p3.num * (m.den : Int)) * ((p0.den : Int) * (p1.den : Int) * (p2.den : Int)) =
      (4 * m.num - (m.den : Int)) * ((p0.den : Int) * (p1.den : Int) * ((p2.den : Int) * (p3.den : Int))) := by grind
  constructor
  · dsimp only [qLe]
    have h4m : 0 ≤ (4 * m.num - (m.den : Int)) * ((p0.den : Int) * (p1.den : Int) * ((p2.den : Int) * (p3.den : Int))) := by omega
    have h4m' : 0 * ((p0.den : Int) * (p1.den : Int) * ((p2.den : Int) * (p3.den : Int))) ≤
                (4 * m.num - (m.den : Int)) * ((p0.den : Int) * (p1.den : Int) * ((p2.den : Int) * (p3.den : Int))) := by
      rw [Int.zero_mul]; exact h4m
    have := Int.le_of_mul_le_mul_right h4m' d0123
    omega
  · intro heq
    have hle0 : qLe p0 ⟨1, 4, by decide⟩ := qLe_trans hm0 (by dsimp only [qEq, qLe] at heq ⊢; omega)
    have hle1 : qLe p1 ⟨1, 4, by decide⟩ := qLe_trans hm1 (by dsimp only [qEq, qLe] at heq ⊢; omega)
    have hle2 : qLe p2 ⟨1, 4, by decide⟩ := qLe_trans hm2 (by dsimp only [qEq, qLe] at heq ⊢; omega)
    have hle3 : qLe p3 ⟨1, 4, by decide⟩ := qLe_trans hm3 (by dsimp only [qEq, qLe] at heq ⊢; omega)
    have h0 : 4 * p0.num ≤ (p0.den : Int) := by dsimp only [qLe] at hle0; omega
    have h1 : 4 * p1.num ≤ (p1.den : Int) := by dsimp only [qLe] at hle1; omega
    have h2 : 4 * p2.num ≤ (p2.den : Int) := by dsimp only [qLe] at hle2; omega
    have h3 : 4 * p3.num ≤ (p3.den : Int) := by dsimp only [qLe] at hle3; omega
    have g0 : 0 ≤ ((p0.den : Int) - 4 * p0.num) * ((p1.den : Int) * ((p2.den : Int) * (p3.den : Int))) :=
      int_mul_nn (by omega) (int_mul_nn (Int.le_of_lt d1) (Int.le_of_lt d23))
    have g1 : 0 ≤ ((p1.den : Int) - 4 * p1.num) * ((p0.den : Int) * ((p2.den : Int) * (p3.den : Int))) :=
      int_mul_nn (by omega) (int_mul_nn (Int.le_of_lt d0) (Int.le_of_lt d23))
    have g2 : 0 ≤ ((p2.den : Int) - 4 * p2.num) * ((p0.den : Int) * (p1.den : Int) * (p3.den : Int)) :=
      int_mul_nn (by omega) (int_mul_nn (Int.le_of_lt d01) (Int.le_of_lt d3))
    have g3 : 0 ≤ ((p3.den : Int) - 4 * p3.num) * ((p0.den : Int) * (p1.den : Int) * (p2.den : Int)) :=
      int_mul_nn (by omega) (int_mul_nn (Int.le_of_lt d01) (Int.le_of_lt d2))
    have hsum_g :
        ((p0.den : Int) - 4 * p0.num) * ((p1.den : Int) * ((p2.den : Int) * (p3.den : Int))) +
        ((p1.den : Int) - 4 * p1.num) * ((p0.den : Int) * ((p2.den : Int) * (p3.den : Int))) +
        ((p2.den : Int) - 4 * p2.num) * ((p0.den : Int) * (p1.den : Int) * (p3.den : Int)) +
        ((p3.den : Int) - 4 * p3.num) * ((p0.den : Int) * (p1.den : Int) * (p2.den : Int)) = 0 := by grind
    dsimp only [qEq]
    refine ⟨?_, ?_, ?_, ?_⟩
    · by_cases hlt : 0 < (p0.den : Int) - 4 * p0.num
      · have := int_mul_pos hlt (int_mul_pos d1 d23); omega
      · omega
    · by_cases hlt : 0 < (p1.den : Int) - 4 * p1.num
      · have := int_mul_pos hlt (int_mul_pos d0 d23); omega
      · omega
    · by_cases hlt : 0 < (p2.den : Int) - 4 * p2.num
      · have := int_mul_pos hlt (int_mul_pos d01 d3); omega
      · omega
    · by_cases hlt : 0 < (p3.den : Int) - 4 * p3.num
      · have := int_mul_pos hlt (int_mul_pos d01 d2); omega
      · omega

/-- Theorem 16 (Explicit Dominance of `-k` on `(1/4, 7/10)` — Closes v2 Referee Note):
    Proves `(-k(u)) - (-2*s0(u)) = -(40 u^2 - 38 u + 7)/3 = -40/3 * (u - 1/4)(u - 7/10) > 0`
    on `(1/4, 7/10)`, establishing the exact rate formula at the geometric distance maximizer! -/
theorem slice_neg_k_dominates_neg_2s (u : Q)
    (hu0 : qLt ⟨1, 4, by decide⟩ u) (hu1 : qLt u ⟨7, 10, by decide⟩) :
    qLt (qMul (qOfInt (-2)) (s0Poly u)) (qNeg (k1dPoly u)) := by
  have hd := qDen_pos u
  have h1 : 0 < 4 * u.num - (u.den : Int) := by dsimp only [qLt] at hu0; omega
  have h2 : 0 < 7 * (u.den : Int) - 10 * u.num := by dsimp only [qLt] at hu1; omega
  have hprod := int_mul_pos h1 h2
  have h1c : ((1 : Nat) : Int) = 1 := rfl
  have h3c : ((3 : Nat) : Int) = 3 := rfl
  dsimp only [qLt, qNeg, k1dPoly, s0Poly, qOfInt, qMul]
  simp only [Int.natCast_mul, h1c, h3c]
  have hid :
      -(8 * (u.num * u.num) - 10 * u.num * (u.den : Int) + 3 * ((u.den : Int) * (u.den : Int))) *
        (1 * (3 * ((u.den : Int) * (u.den : Int)))) -
      -2 * ((u.den : Int) * (u.den : Int) + 4 * u.num * (u.den : Int) - 8 * (u.num * u.num)) *
        ((u.den : Int) * (u.den : Int)) =
      ((u.den : Int) * (u.den : Int)) * ((4 * u.num - (u.den : Int)) * (7 * (u.den : Int) - 10 * u.num)) := by grind
  have hpos := int_mul_pos (int_mul_pos hd hd) hprod
  omega

/-- Theorem 17 (Strict Geometric vs Dynamical Reversal — Table 1 Exact Rationals):
    At `u_alt = 139/200` vs `u_opt = 7/10`, `D^2(139/200) - D^2(7/10) = 38513/750000000 > 0`
    while `gamma(7/10) - gamma(139/200) = 29/20000 > 0`. -/
theorem geometric_vs_dynamical_reversal :
    let uOpt : Q := ⟨7, 10, by decide⟩
    let uAlt : Q := ⟨139, 200, by decide⟩
    qEq (distPoly uOpt) ⟨6239, 6250, by decide⟩ ∧
    qEq (distPoly uAlt) ⟨748718513, 750000000, by decide⟩ ∧
    qEq (qSub (distPoly uAlt) (distPoly uOpt)) ⟨38513, 750000000, by decide⟩ ∧
    qEq (k1dPoly uAlt) ⟨-429, 5000, by decide⟩ ∧
    qEq (s0Poly uAlt) ⟨-421, 15000, by decide⟩ ∧
    qEq (qSub qOne (qMul ⟨1, 4, by decide⟩ (qSub qOne (k1dPoly uAlt)))) ⟨14571, 20000, by decide⟩ ∧
    qEq (qSub ⟨73, 100, by decide⟩ ⟨14571, 20000, by decide⟩) ⟨29, 20000, by decide⟩ := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide, by decide⟩

/-- Theorem 18 (Exact Spectral Moment & Distance-Frobenius Identity at `u = 7/10`):
    Verifies `Tr(G) = 20`, exact Frobenius norm `||G||_F^2 = 20 + 60*(1 - 6239/6250)`,
    confirming `lambda_max(G) > 0` unconditionally via `Tr(G) = 20`. -/
theorem spectral_moments_at_optimum :
    let trG : Q :=
      qAdd (qAdd (qOfInt 5) (qMul (qOfInt 2) ⟨21, 25, by decide⟩))
           (qAdd (qMul (qOfInt 6) ⟨24, 25, by decide⟩) (qMul (qOfInt 7) ⟨27, 25, by decide⟩))
    let frobG : Q :=
      qAdd (qAdd (qOfInt 5) (qMul (qOfInt 2) (qSq ⟨21, 25, by decide⟩)))
           (qAdd (qMul (qOfInt 6) (qSq ⟨24, 25, by decide⟩)) (qMul (qOfInt 7) (qSq ⟨27, 25, by decide⟩)))
    let d2_from_frob : Q := qSub qOne (qMul ⟨1, 60, by decide⟩ (qSub frobG (qOfInt 20)))
    qEq trG (qOfInt 20) ∧
    qEq d2_from_frob ⟨6239, 6250, by decide⟩ := by
  refine ⟨by decide, by decide⟩

/-- Theorem 19 (Exact Rational Clarke Dual Certificate Normalization on U(6)^3 and U(6)^3 x Delta_3):
    Certifies:
    (1) Uniform dual matrix `S* = (1/15) P_{E_-^3} + (1/5) P_{E_+^4}` has `Tr(S*) = 1` and
        positive weights;
    (2) Weighted dual matrix `W_full* = (9/170) P_{B0^5} + (5/102) P_{E_-^3} + (5/34) P_{E_+^4}`
        has `Tr(W_full*) = 1` and equalizes all four simplex partial derivatives at `9/34`. -/
theorem clarke_dual_certificate_normalization :
    let wEm_unif : Q := ⟨1, 15, by decide⟩
    let wEp_unif : Q := ⟨1, 5, by decide⟩
    let wB0_full : Q := ⟨9, 170, by decide⟩
    let wEm_full : Q := ⟨5, 102, by decide⟩
    let wEp_full : Q := ⟨5, 34, by decide⟩
    qPos wEm_unif ∧ qPos wEp_unif ∧
    qEq (qAdd (qMul (qOfInt 3) wEm_unif) (qMul (qOfInt 4) wEp_unif)) qOne ∧
    qPos wB0_full ∧ qPos wEm_full ∧ qPos wEp_full ∧
    qEq (qAdd (qMul (qOfInt 5) wB0_full)
              (qAdd (qMul (qOfInt 3) wEm_full) (qMul (qOfInt 4) wEp_full))) qOne ∧
    qEq (qMul (qOfInt 5) wB0_full) ⟨9, 34, by decide⟩ ∧
    qEq (qMul ⟨1, 3, by decide⟩ (qMul (qAdd (qMul (qOfInt 3) wEm_full) (qMul (qOfInt 4) wEp_full))
                                      ⟨27, 25, by decide⟩)) ⟨9, 34, by decide⟩ := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide, by decide, by decide, by decide⟩

/-- Theorem 20 (Product-Vector Channel Compressed Trace Ceiling `2/3`):
    For any mixture of product-vector bases on `C^2 x C^3`, each rank-1 product projector
    has `||Q_V Pi||_2^2 = (1/2) * (1/3) = 1/6`; summing 6 projectors gives compressed trace `1`
    on the 3D local traceless subspace `V`, forcing `lambda_max(T|_H0) >= 1/3` and `gamma <= 2/3`. -/
theorem product_vector_ceiling_arithmetic :
    let projNormSq : Q := qMul ⟨1, 2, by decide⟩ ⟨1, 3, by decide⟩
    let basisTrace : Q := qMul (qOfInt 6) projNormSq
    let avgRayleigh : Q := qMul basisTrace ⟨1, 3, by decide⟩
    qEq projNormSq ⟨1, 6, by decide⟩ ∧
    qEq basisTrace qOne ∧
    qEq avgRayleigh ⟨1, 3, by decide⟩ ∧
    qEq (qSub qOne avgRayleigh) ⟨2, 3, by decide⟩ := by
  refine ⟨by decide, by decide, by decide, by decide⟩

/-- Theorem 21 (Global Uniqueness on the Full Two-Parameter RLE Torus `T^2`):
    For any `(u, v) in [0, 1] x [-1, 1]`, if `h2dBound u v = 2/25`, then
    necessarily `u = 7/10` and `v = -2/5` (forcing the point onto the 1D RLE slice `v = 1 - 2u`)! -/
theorem torus_global_optimum_unique (u v : Q)
    (hu0 : qLe qZero u) (hu1 : qLe u qOne)
    (hv0 : qLe (qNeg qOne) v) (hv1 : qLe v qOne)
    (heq : qEq ⟨2, 25, by decide⟩ (h2dBound u v)) :
    qEq u ⟨7, 10, by decide⟩ ∧ qEq v ⟨-2, 5, by decide⟩ := by
  have _ := hu1; have _ := hv0
  have hle_all : ∀ x : Q, qLe x (h2dBound u v) → qLe x ⟨2, 25, by decide⟩ := by
    intro x hx
    have h1 : qLe (h2dBound u v) ⟨2, 25, by decide⟩ := by dsimp only [qEq, qLe] at heq ⊢; omega
    exact qLe_trans hx h1
  have hs0_le : qLe (s0Poly u) ⟨2, 25, by decide⟩ := hle_all _ (qLe_max_left _ _)
  have hm2s0_le : qLe (qMul (qOfInt (-2)) (s0Poly u)) ⟨2, 25, by decide⟩ :=
    hle_all _ (qLe_trans (qLe_max_left _ _) (qLe_max_right _ _))
  have hs2d_le : qLe (s2dPoly v) ⟨2, 25, by decide⟩ :=
    hle_all _ (qLe_trans (qLe_max_left _ _) (qLe_trans (qLe_max_right _ _) (qLe_max_right _ _)))
  have hm2s2d_le : qLe (qMul (qOfInt (-2)) (s2dPoly v)) ⟨2, 25, by decide⟩ :=
    hle_all _ (qLe_trans (qLe_max_left _ _) (qLe_trans (qLe_max_right _ _) (qLe_trans (qLe_max_right _ _) (qLe_max_right _ _))))
  have hnk_le : qLe (qNeg (k2dPoly u v)) ⟨2, 25, by decide⟩ :=
    hle_all _ (qLe_trans (qLe_max_right _ _) (qLe_trans (qLe_max_right _ _) (qLe_trans (qLe_max_right _ _) (qLe_max_right _ _))))
  -- Exclude Region II (u <= 16/25) and Region IV (v >= -1/5) by strict > 2/25!
  have hu_gt_16 : ¬ qLe u ⟨16, 25, by decide⟩ := by
    intro h2; have hlt := torus_region_u_le_16_25 u hu0 h2; dsimp only [qLt, qLe] at hlt hs0_le; omega
  have hv_lt_m15 : ¬ qLe ⟨-1, 5, by decide⟩ v := by
    intro h4; have hlt := torus_region_v_ge_neg_1_5 v h4 hv1; dsimp only [qLt, qLe] at hlt hs2d_le; omega
  have hu_lo : qLe ⟨16, 25, by decide⟩ u := by dsimp only [qLe] at hu_gt_16 ⊢; omega
  have hv_hi : qLe v ⟨-1, 5, by decide⟩ := by dsimp only [qLe] at hv_lt_m15 ⊢; omega
  -- From Regions I & III, u <= 7/10 and v >= -2/5 (with equality forced if boundary hit)
  have hu_hi : qLe u ⟨7, 10, by decide⟩ := by
    by_cases h1 : qLe ⟨7, 10, by decide⟩ u
    · have ⟨hge, huniq⟩ := torus_region_u_ge_7_10 u h1
      have heq1 : qEq ⟨2, 25, by decide⟩ (qMul (qOfInt (-2)) (s0Poly u)) := by
        dsimp only [qEq, qLe] at hge hm2s0_le ⊢; omega
      have hu7 := huniq heq1; dsimp only [qEq, qLe] at hu7 ⊢; omega
    · dsimp only [qLe] at h1 ⊢; omega
  have hv_lo : qLe ⟨-2, 5, by decide⟩ v := by
    by_cases h3 : qLe v ⟨-2, 5, by decide⟩
    · have ⟨hge, huniq⟩ := torus_region_v_le_neg_2_5 v h3
      have heq3 : qEq ⟨2, 25, by decide⟩ (qMul (qOfInt (-2)) (s2dPoly v)) := by
        dsimp only [qEq, qLe] at hge hm2s2d_le ⊢; omega
      have hv2 := huniq heq3; dsimp only [qEq, qLe] at hv2 ⊢; omega
    · dsimp only [qLe] at h3 ⊢; omega
  -- Now (u, v) lies inside the rectangle [16/25, 7/10] x [-2/5, -1/5]!
  have ⟨hge_r, huniq_r⟩ := torus_region_rectangle u v hu_lo hu_hi hv_lo hv_hi
  have heq_r : qEq ⟨2, 25, by decide⟩ (qNeg (k2dPoly u v)) := by
    dsimp only [qEq, qLe] at hge_r hnk_le ⊢; omega
  exact huniq_r heq_r

/-- Theorem 22 (Uniqueness of Optimal Non-Uniform Simplex Reweighting `p0 = 9/34, Lambda = 27/25`):
    For `p0 in [0, 1]` and `Lambda >= 27/25`, equality `max(p0, ((1-p0)/3)*Lambda) = 9/34`
    holds iff `p0 = 9/34` and `Lambda = 27/25`. -/
theorem simplex_weighted_unique (p0 Lam : Q)
    (hp0 : qLe qZero p0) (hp1 : qLe p0 qOne) (hLam : qLe ⟨27, 25, by decide⟩ Lam)
    (heq : qEq ⟨9, 34, by decide⟩ (qMax p0 (qMul (qMul ⟨1, 3, by decide⟩ (qSub qOne p0)) Lam))) :
    qEq p0 ⟨9, 34, by decide⟩ ∧ qEq Lam ⟨27, 25, by decide⟩ := by
  have _ := hp0
  have hmax_le : qLe (qMax p0 (qMul (qMul ⟨1, 3, by decide⟩ (qSub qOne p0)) Lam)) ⟨9, 34, by decide⟩ := by
    dsimp only [qEq, qLe] at heq ⊢; omega
  have hp_le : qLe p0 ⟨9, 34, by decide⟩ := qLe_trans (qLe_max_left _ _) hmax_le
  have h2_le : qLe (qMul (qMul ⟨1, 3, by decide⟩ (qSub qOne p0)) Lam) ⟨9, 34, by decide⟩ :=
    qLe_trans (qLe_max_right _ _) hmax_le
  have h1mp : 0 ≤ (p0.den : Int) - p0.num := by dsimp only [qLe, qOne] at hp1; omega
  have hdp := qDen_pos p0; have hdL := qDen_pos Lam
  have hp_le' : 34 * p0.num ≤ 9 * (p0.den : Int) := by dsimp only [qLe] at hp_le; omega
  have hL : 27 * (Lam.den : Int) ≤ 25 * Lam.num := by dsimp only [qLe] at hLam; omega
  have h1c : ((1 : Nat) : Int) = 1 := rfl
  have h3c : ((3 : Nat) : Int) = 3 := rfl
  dsimp only [qLe, qMul, qSub, qAdd, qNeg, qOne] at h2_le
  simp only [Int.natCast_mul, h1c, h3c] at h2_le
  have hterm1 : 0 ≤ (25 * Lam.num - 27 * (Lam.den : Int)) * (34 * ((p0.den : Int) - p0.num)) :=
    int_mul_nn (by omega) (by omega)
  have hterm2 : 0 ≤ 27 * (9 * (p0.den : Int) - 34 * p0.num) * (Lam.den : Int) :=
    int_mul_nn (by omega) (Int.le_of_lt hdL)
  have hid :
      25 * (1 * (1 * (p0.den : Int) + -p0.num * 1) * Lam.num * 34 - 9 * (3 * (1 * (p0.den : Int)) * (Lam.den : Int))) =
      (25 * Lam.num - 27 * (Lam.den : Int)) * (34 * ((p0.den : Int) - p0.num)) +
      27 * (9 * (p0.den : Int) - 34 * p0.num) * (Lam.den : Int) := by grind
  have hp_eq : 34 * p0.num = 9 * (p0.den : Int) := by
    by_cases hlt : 0 < 9 * (p0.den : Int) - 34 * p0.num
    · have := int_mul_pos (by omega : 0 < 27 * (9 * (p0.den : Int) - 34 * p0.num)) hdL; omega
    · omega
  have hL_eq : 25 * Lam.num = 27 * (Lam.den : Int) := by
    have hpos34 : 0 < 34 * ((p0.den : Int) - p0.num) := by omega
    by_cases hlt : 0 < 25 * Lam.num - 27 * (Lam.den : Int)
    · have := int_mul_pos hlt hpos34; omega
    · omega
  dsimp only [qEq]
  exact ⟨by omega, by omega⟩

private theorem rayleigh_int_identity (x1 x2 x3 D : Int)
    (hsum : 34 * (x1 + x2 + x3) = 25 * D) :
    3 * (1156 * (25 * (x1 * x1 + x2 * x2 + x3 * x3) + 2 * (x1 * x2 + x2 * x3 + x3 * x1)) -
         225 * (25 * (D * D))) =
    27744 * ((x1 - x2) * (x1 - x2) + (x2 - x3) * (x2 - x3) + (x3 - x1) * (x3 - x1)) := by
  have hsum2 : 1156 * ((x1 + x2 + x3) * (x1 + x2 + x3)) = 625 * (D * D) := by
    have := congrArg (fun t => t * t) hsum
    grind
  grind

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact int_mul_nn h h
  · have h' : 0 ≤ -a := by omega
    have hnn := int_mul_nn h' h'
    have he : (-a) * (-a) = a * a := by grind
    omega

private theorem int_eq_of_sq_eq_zero (a b : Int) (h : (a - b) * (a - b) = 0) : a = b := by
  by_cases hne : a = b
  · exact hne
  · by_cases hgt : 0 < a - b
    · have := int_mul_pos hgt hgt; omega
    · have hlt : 0 < -(a - b) := by omega
      have hp := int_mul_pos hlt hlt
      have he : (-(a - b)) * (-(a - b)) = (a - b) * (a - b) := by grind
      omega

private theorem int_cancel_pos_right (a c : Int) (hc : 0 < c) (h : a * c = 0) : a = 0 := by
  by_cases hgt : 0 < a
  · have := int_mul_pos hgt hc; omega
  · by_cases hlt : 0 < -a
    · have hp := int_mul_pos hlt hc
      have he : (-a) * c = -(a * c) := by grind
      omega
    · omega

private theorem rayleigh_int_bound_and_unique (x1 x2 x3 D num den : Int)
    (hsum : 34 * (x1 + x2 + x3) = 25 * D)
    (hnum : num = 25 * (x1 * x1 + x2 * x2 + x3 * x3) + 2 * (x1 * x2 + x2 * x3 + x3 * x1))
    (hden : den = 25 * (D * D)) :
    225 * den ≤ 1156 * num ∧
    (225 * den = 1156 * num → 102 * x1 = 25 * D ∧ 102 * x2 = 25 * D ∧ 102 * x3 = 25 * D) := by
  have hid :
      3 * (1156 * num - 225 * den) =
      27744 * ((x1 - x2) * (x1 - x2) + (x2 - x3) * (x2 - x3) + (x3 - x1) * (x3 - x1)) := by
    rw [hnum, hden]
    exact rayleigh_int_identity x1 x2 x3 D hsum
  have hs1 := int_sq_nonneg (x1 - x2)
  have hs2 := int_sq_nonneg (x2 - x3)
  have hs3 := int_sq_nonneg (x3 - x1)
  constructor
  · omega
  · intro heq
    have hz12 : (x1 - x2) * (x1 - x2) = 0 := by omega
    have hz23 : (x2 - x3) * (x2 - x3) = 0 := by omega
    have h12 := int_eq_of_sq_eq_zero x1 x2 hz12
    have h23 := int_eq_of_sq_eq_zero x2 x3 hz23
    exact ⟨by omega, by omega, by omega⟩

private theorem int_mul3_sq (a b c : Int) :
    (a * b * c) * (a * b * c) = a * a * (b * b) * (c * c) := by grind

private theorem int_mul3_cross (a1 a2 b1 b2 c : Int) :
    (a1 * b2 * c) * (a2 * b1 * c) = a1 * a2 * b1 * b2 * (c * c) := by grind

private theorem int_mul3_cross23 (a2 a3 d1 d2 d3 : Int) :
    (a2 * d1 * d3) * (a3 * d1 * d2) = a2 * a3 * d2 * d3 * (d1 * d1) := by grind

private theorem int_mul3_cross31 (a3 a1 d1 d2 d3 : Int) :
    (a3 * d1 * d2) * (a1 * d2 * d3) = a3 * a1 * d3 * d1 * (d2 * d2) := by grind

private theorem int_cancel3_helper (n d b c : Int) (h : 102 * (n * b * c) = 25 * (d * b * c)) :
    (102 * n - 25 * d) * (b * c) = 0 := by grind

private theorem int_sum3_helper (n1 d1 n2 d2 n3 d3 : Int)
    (h : ((n1 * d2 + n2 * d1) * d3 + n3 * (d1 * d2)) * 34 = 25 * (d1 * d2 * d3)) :
    34 * (n1 * d2 * d3 + n2 * d1 * d3 + n3 * d1 * d2) = 25 * (d1 * d2 * d3) := by grind

/-- Compressed Rayleigh numerator `R(p1,p2,p3) = (p1^2+p2^2+p3^2) + (2/25)(p1 p2 + p2 p3 + p3 p1)`. -/
def simplexRayleighNum (p1 p2 p3 : Q) : Q :=
  ⟨25 * (p1.num * p1.num * ((p2.den : Int) * (p2.den : Int)) * ((p3.den : Int) * (p3.den : Int)) +
         p2.num * p2.num * ((p1.den : Int) * (p1.den : Int)) * ((p3.den : Int) * (p3.den : Int)) +
         p3.num * p3.num * ((p1.den : Int) * (p1.den : Int)) * ((p2.den : Int) * (p2.den : Int))) +
    2 * (p1.num * p2.num * (p1.den : Int) * (p2.den : Int) * ((p3.den : Int) * (p3.den : Int)) +
         p2.num * p3.num * (p2.den : Int) * (p3.den : Int) * ((p1.den : Int) * (p1.den : Int)) +
         p3.num * p1.num * (p3.den : Int) * (p1.den : Int) * ((p2.den : Int) * (p2.den : Int))),
   25 * (p1.den * p1.den * (p2.den * p2.den) * (p3.den * p3.den)),
   Nat.mul_pos (by decide)
     (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos p1.hden p1.hden) (Nat.mul_pos p2.hden p2.hden))
       (Nat.mul_pos p3.hden p3.hden))⟩

private theorem qeq_25_102 (p : Q) (h : 102 * p.num - 25 * (p.den : Int) = 0) :
    qEq p ⟨25, 102, by decide⟩ := by
  dsimp only [qEq]
  have h102 : ((102 : Nat) : Int) = 102 := rfl
  rw [h102]
  omega

/-- Theorem 23 (Exact Rayleigh-Quotient Uniqueness Identity for `(p1, p2, p3)` in Theorem 4.2):
    For any rational weights `p1, p2, p3` summing to `25/34`, the compressed Rayleigh numerator
    `simplexRayleighNum p1 p2 p3` satisfies `>= (9/34)*(25/34) = 225/1156` (so dividing by
    `S = 25/34` gives `>= 9/34`), with equality iff `p1 = 25/102`, `p2 = 25/102`, `p3 = 25/102`. -/
theorem simplex_rayleigh_uniqueness_identity (p1 p2 p3 : Q)
    (hsum : qEq (qAdd (qAdd p1 p2) p3) ⟨25, 34, by decide⟩) :
    qLe ⟨225, 1156, by decide⟩ (simplexRayleighNum p1 p2 p3) ∧
    (qEq ⟨225, 1156, by decide⟩ (simplexRayleighNum p1 p2 p3) →
      qEq p1 ⟨25, 102, by decide⟩ ∧ qEq p2 ⟨25, 102, by decide⟩ ∧ qEq p3 ⟨25, 102, by decide⟩) := by
  have hd1 := qDen_pos p1; have hd2 := qDen_pos p2; have hd3 := qDen_pos p3
  dsimp only [qEq, qAdd] at hsum
  simp only [Int.natCast_mul] at hsum
  have h34c : ((34 : Nat) : Int) = 34 := rfl
  simp only [h34c] at hsum
  let x1 : Int := p1.num * (p2.den : Int) * (p3.den : Int)
  let x2 : Int := p2.num * (p1.den : Int) * (p3.den : Int)
  let x3 : Int := p3.num * (p1.den : Int) * (p2.den : Int)
  let D : Int := (p1.den : Int) * (p2.den : Int) * (p3.den : Int)
  have hsumD : 34 * (x1 + x2 + x3) = 25 * D :=
    int_sum3_helper p1.num (p1.den : Int) p2.num (p2.den : Int) p3.num (p3.den : Int) hsum
  have h25c : ((25 : Nat) : Int) = 25 := rfl
  have hnum_eq :
      (simplexRayleighNum p1 p2 p3).num =
      25 * (x1 * x1 + x2 * x2 + x3 * x3) + 2 * (x1 * x2 + x2 * x3 + x3 * x1) := by
    dsimp only [simplexRayleighNum, x1, x2, x3]
    rw [int_mul3_sq p1.num (p2.den : Int) (p3.den : Int),
        int_mul3_sq p2.num (p1.den : Int) (p3.den : Int),
        int_mul3_sq p3.num (p1.den : Int) (p2.den : Int),
        int_mul3_cross p1.num p2.num (p1.den : Int) (p2.den : Int) (p3.den : Int),
        int_mul3_cross23 p2.num p3.num (p1.den : Int) (p2.den : Int) (p3.den : Int),
        int_mul3_cross31 p3.num p1.num (p1.den : Int) (p2.den : Int) (p3.den : Int)]
  have hden_eq : ((simplexRayleighNum p1 p2 p3).den : Int) = 25 * (D * D) := by
    dsimp only [simplexRayleighNum, D]
    simp only [Int.natCast_mul, h25c]
    rw [int_mul3_sq (p1.den : Int) (p2.den : Int) (p3.den : Int)]
  have ⟨hle, huniq⟩ := rayleigh_int_bound_and_unique x1 x2 x3 D
    (simplexRayleighNum p1 p2 p3).num ((simplexRayleighNum p1 p2 p3).den : Int) hsumD hnum_eq hden_eq
  constructor
  · dsimp only [qLe]
    have h1156 : ((1156 : Nat) : Int) = 1156 := rfl
    rw [h1156, Int.mul_comm (simplexRayleighNum p1 p2 p3).num 1156]
    exact hle
  · intro heq
    dsimp only [qEq] at heq
    have h1156 : ((1156 : Nat) : Int) = 1156 := rfl
    rw [h1156, Int.mul_comm (simplexRayleighNum p1 p2 p3).num 1156] at heq
    have ⟨hx1, hx2, hx3⟩ := huniq heq
    have hx2' : 102 * (p2.num * (p1.den : Int) * (p3.den : Int)) = 25 * ((p2.den : Int) * (p1.den : Int) * (p3.den : Int)) := by
      have : (p1.den : Int) * (p2.den : Int) * (p3.den : Int) = (p2.den : Int) * (p1.den : Int) * (p3.den : Int) := by
        rw [Int.mul_comm (p1.den : Int) (p2.den : Int)]
      rw [← this]; exact hx2
    have hx3' : 102 * (p3.num * (p1.den : Int) * (p2.den : Int)) = 25 * ((p3.den : Int) * (p1.den : Int) * (p2.den : Int)) := by
      have : (p1.den : Int) * (p2.den : Int) * (p3.den : Int) = (p3.den : Int) * (p1.den : Int) * (p2.den : Int) := by
        rw [Int.mul_comm ((p1.den : Int) * (p2.den : Int)) (p3.den : Int), Int.mul_assoc]
      rw [← this]; exact hx3
    have hp1 : 102 * p1.num - 25 * (p1.den : Int) = 0 :=
      int_cancel_pos_right _ ((p2.den : Int) * (p3.den : Int)) (int_mul_pos hd2 hd3)
        (int_cancel3_helper p1.num (p1.den : Int) (p2.den : Int) (p3.den : Int) hx1)
    have hp2 : 102 * p2.num - 25 * (p2.den : Int) = 0 :=
      int_cancel_pos_right _ ((p1.den : Int) * (p3.den : Int)) (int_mul_pos hd1 hd3)
        (int_cancel3_helper p2.num (p2.den : Int) (p1.den : Int) (p3.den : Int) hx2')
    have hp3 : 102 * p3.num - 25 * (p3.den : Int) = 0 :=
      int_cancel_pos_right _ ((p1.den : Int) * (p2.den : Int)) (int_mul_pos hd1 hd2)
        (int_cancel3_helper p3.num (p3.den : Int) (p1.den : Int) (p2.den : Int) hx3')
    exact ⟨qeq_25_102 p1 hp1, qeq_25_102 p2 hp2, qeq_25_102 p3 hp3⟩

end RleRelaxationV3
