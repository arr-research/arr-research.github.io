/-
  ARR-2026-2R3DSVVJ2S9H5B1H v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Checkerboard Parity Balance for 1x2 Lattice Dominoes, Simultaneous
  Arithmetic-Progression Box Tiling, and Laurent/Polynomial Divisibility Boosting
  ((x^a - 1) | (x^(a*b) - 1)).
-/

namespace DominoTilingCore

/-! ## Section 1: Universal Checkerboard Parity Invariant for 1x2 Lattice Dominoes -/

/-- Checkerboard parity of lattice point (x, y) in Z^2: (x + y) mod 2 in {0, 1}. -/
def cellParity (x y : Int) : Int := (x + y) % 2

/-- Theorem 1 (Universal 1x2 Domino Checkerboard Parity Balance):
    For EVERY lattice base point (x, y) in Z^2:
      (a) Horizontal domino {(x, y), (x + 1, y)} covers one parity-0 cell and one parity-1 cell:
            cellParity x y + cellParity (x + 1) y = 1;
      (b) Vertical domino {(x, y), (x, y + 1)} covers one parity-0 cell and one parity-1 cell:
            cellParity x y + cellParity x (y + 1) = 1! -/
theorem domino_parity_balanced (x y : Int) :
    cellParity x y + cellParity (x + 1) y = 1 ∧
    cellParity x y + cellParity x (y + 1) = 1 := by
  unfold cellParity
  have h1 : (x + 1) + y = (x + y) + 1 := by omega
  have h2 : x + (y + 1) = (x + y) + 1 := by omega
  rw [h1, h2]
  constructor <;> omega

/-! ## Section 2: Universal Simultaneous Tiling & Disjoint-Tile Cardinality Divisibility -/

/-- Helper: total cells covered by m disjoint tiles each of size d equals m * d. -/
def sumConst : Nat → Nat → Nat
  | 0, _ => 0
  | m + 1, d => sumConst m d + d

theorem tiling_card_eq_mul (m d : Nat) : sumConst m d = m * d := by
  induction m with
  | zero => simp [sumConst]
  | succ m ih =>
    unfold sumConst
    rw [ih, Nat.succ_mul]

/-- Theorem 2 (Universal Simultaneous Common-Box Tiling by Arbitrary Lengths d1, d2):
    For ANY two positive tile lengths d1, d2 >= 1, the common figure [0, d1 * d2) is
    simultaneously partitioned into d2 disjoint copies of [0, d1) AND into d1 disjoint
    copies of [0, d2), with exact bijective index decompositions q * d + r! -/
theorem simultaneous_box_tiling (d1 d2 : Nat) (hd1 : 1 ≤ d1) (hd2 : 1 ≤ d2) :
    (∀ t : Nat, t < d1 * d2 → (t / d1) < d2 ∧ (t % d1) < d1 ∧ (t / d1) * d1 + (t % d1) = t) ∧
    (∀ t : Nat, t < d1 * d2 → (t / d2) < d1 ∧ (t % d2) < d2 ∧ (t / d2) * d2 + (t % d2) = t) := by
  constructor
  · intro t ht
    have hq : t / d1 < d2 := by
      have hcomm : d1 * d2 = d2 * d1 := Nat.mul_comm d1 d2
      rw [hcomm] at ht
      exact Nat.div_lt_of_lt_mul (by rw [Nat.mul_comm]; exact ht)
    have hr : t % d1 < d1 := Nat.mod_lt t (by omega)
    have hdiv : d1 * (t / d1) + t % d1 = t := Nat.div_add_mod t d1
    rw [Nat.mul_comm] at hdiv
    exact ⟨hq, hr, hdiv⟩
  · intro t ht
    have hq : t / d2 < d1 := Nat.div_lt_of_lt_mul (by rw [Nat.mul_comm]; exact ht)
    have hr : t % d2 < d2 := Nat.mod_lt t (by omega)
    have hdiv : d2 * (t / d2) + t % d2 = t := Nat.div_add_mod t d2
    rw [Nat.mul_comm] at hdiv
    exact ⟨hq, hr, hdiv⟩

/-! ## Section 3: Universal Laurent / Cyclotomic Divisibility Boosting -/

def ipow : Int → Nat → Int
  | _, 0 => 1
  | x, k + 1 => x * ipow x k

theorem ipow_mul (x : Int) (a b : Nat) : ipow x (a * b) = ipow (ipow x a) b := by
  have hadd : ∀ m n : Nat, ipow x (m + n) = ipow x m * ipow x n := by
    intro m n
    induction n with
    | zero =>
      change ipow x m = ipow x m * 1
      exact (Int.mul_one _).symm
    | succ n ih =>
      change x * ipow x (m + n) = ipow x m * (x * ipow x n)
      rw [ih, ← Int.mul_assoc, Int.mul_comm x (ipow x m), Int.mul_assoc]
  induction b with
  | zero => rfl
  | succ b ih =>
    have hmul : a * (b + 1) = a * b + a := Nat.mul_succ a b
    rw [hmul, hadd, ih]
    change ipow (ipow x a) b * ipow x a = ipow x a * ipow (ipow x a) b
    exact Int.mul_comm _ _

/-- Geometric sum 1 + z + z^2 + ... + z^(b-1). -/
def geomSum (z : Int) : Nat → Int
  | 0 => 0
  | b + 1 => geomSum z b + ipow z b

/-- Helper: exact geometric-series telescoping (z - 1) * geomSum z b = z^b - 1. -/
theorem geomSum_identity (z : Int) (b : Nat) :
    (z - 1) * geomSum z b = ipow z b - 1 := by
  induction b with
  | zero =>
    unfold geomSum ipow
    exact Int.mul_zero _
  | succ b ih =>
    unfold geomSum
    rw [Int.mul_add, ih]
    have hterm : (z - 1) * ipow z b = ipow z (b + 1) - ipow z b := by
      change (z - 1) * ipow z b = z * ipow z b - ipow z b
      rw [Int.sub_mul, Int.one_mul]
    rw [hterm]
    omega

/-- Theorem 3 (Universal Polynomial Divisibility Boosting for Lattice Tilings):
    For ALL x : Int and ALL a, b : Nat:
      (a) (x - 1) | (x^b - 1); and
      (b) (x^a - 1) | (x^(a*b) - 1) via the explicit geometric-series quotient geomSum (x^a) b! -/
theorem laurent_divisibility_boost (x : Int) (a b : Nat) :
    (x - 1) * geomSum x b = ipow x b - 1 ∧
    (ipow x a - 1) * geomSum (ipow x a) b = ipow x (a * b) - 1 := by
  constructor
  · exact geomSum_identity x b
  · rw [ipow_mul]
    exact geomSum_identity (ipow x a) b

end DominoTilingCore
