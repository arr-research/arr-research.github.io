/-
  ARR-2026-1E5QXZDKD291RAWQ v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal 2x2 Matrix Clifford Algebra Relations, 2x2 & 3x3 Permanent-vs-Determinant
  Characteristic-2 Collapse and Characteristic-0 Separation, and Arbitrary-Dimension
  Boolean XOR Involution & Unit-Hamming Single-Bit Steps.
-/

namespace VpVnpSeparationCore

/-! ## Section 1: Exact 2x2 Matrix Algebra and Clifford Generators X, Z -/

/-- Exact integer 2x2 matrix [[a, b], [c, d]]. -/
structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int

def mat2Mul (A B : Mat2) : Mat2 :=
  ⟨A.a * B.a + A.b * B.c, A.a * B.b + A.b * B.d,
   A.c * B.a + A.d * B.c, A.c * B.b + A.d * B.d⟩

def mat2Add (A B : Mat2) : Mat2 :=
  ⟨A.a + B.a, A.b + B.b, A.c + B.c, A.d + B.d⟩

def mat2Neg (A : Mat2) : Mat2 :=
  ⟨-A.a, -A.b, -A.c, -A.d⟩

def mat2Scale (s : Int) (A : Mat2) : Mat2 :=
  ⟨s * A.a, s * A.b, s * A.c, s * A.d⟩

def I2 : Mat2 := ⟨1, 0, 0, 1⟩
def pauliX : Mat2 := ⟨0, 1, 1, 0⟩
def pauliZ : Mat2 := ⟨1, 0, 0, -1⟩

/-- Theorem 1a (Exact Clifford-Pauli Anticommutation & Involution Relations in Mat2):
    X^2 = I_2, Z^2 = I_2, and X*Z = -(Z*X). -/
theorem clifford_generators_relations :
    mat2Mul pauliX pauliX = I2 ∧
    mat2Mul pauliZ pauliZ = I2 ∧
    mat2Mul pauliX pauliZ = mat2Neg (mat2Mul pauliZ pauliX) := by
  refine ⟨rfl, rfl, rfl⟩

/-- Theorem 1b (Universal 2x2 Clifford Linear-Combination Squaring Law):
    For ALL integers a, b : Int, (a * X + b * Z)^2 = (a^2 + b^2) * I_2 in Mat2! -/
theorem clifford_linear_comb_sq (a b : Int) :
    let L := mat2Add (mat2Scale a pauliX) (mat2Scale b pauliZ)
    mat2Mul L L = mat2Scale (a * a + b * b) I2 := by
  dsimp only [mat2Mul, mat2Add, mat2Scale, pauliX, pauliZ, I2]
  have h11 : (a * 0 + b * 1) * (a * 0 + b * 1) + (a * 1 + b * 0) * (a * 1 + b * 0) =
      (a * a + b * b) * 1 := by simp only [Int.mul_zero, Int.zero_add, Int.add_zero, Int.mul_one]; omega
  have h12 : (a * 0 + b * 1) * (a * 1 + b * 0) + (a * 1 + b * 0) * (a * 0 + b * -1) =
      (a * a + b * b) * 0 := by
    simp only [Int.mul_zero, Int.zero_add, Int.add_zero, Int.mul_one]
    have hm : a * (b * -1) = -(b * a) := by
      have : b * -1 = -b := by omega
      rw [this, Int.mul_neg, Int.mul_comm a b]
    rw [hm]; omega
  have h21 : (a * 1 + b * 0) * (a * 0 + b * 1) + (a * 0 + b * -1) * (a * 1 + b * 0) =
      (a * a + b * b) * 0 := by
    simp only [Int.mul_zero, Int.zero_add, Int.add_zero, Int.mul_one]
    have hm : b * -1 * a = -(a * b) := by
      have : b * -1 = -b := by omega
      rw [this, Int.neg_mul, Int.mul_comm b a]
    rw [hm]; omega
  have h22 : (a * 1 + b * 0) * (a * 1 + b * 0) + (a * 0 + b * -1) * (a * 0 + b * -1) =
      (a * a + b * b) * 1 := by
    simp only [Int.mul_zero, Int.zero_add, Int.add_zero, Int.mul_one]
    have hm : b * -1 * (b * -1) = b * b := by
      have : b * -1 = -b := by omega
      rw [this, Int.neg_mul_neg]
    rw [hm]
  rw [h11, h12, h21, h22]

/-! ## Section 2: 2x2 and 3x3 Permanent vs Determinant Separation & Char-2 Collapse -/

def perm2 (M : Mat2) : Int := M.a * M.d + M.b * M.c
def det2 (M : Mat2) : Int := M.a * M.d - M.b * M.c

/-- Exact integer 3x3 matrix. -/
structure Mat3 where
  a11 : Int
  a12 : Int
  a13 : Int
  a21 : Int
  a22 : Int
  a23 : Int
  a31 : Int
  a32 : Int
  a33 : Int

def perm3 (M : Mat3) : Int :=
  M.a11 * (M.a22 * M.a33 + M.a23 * M.a32) +
  M.a12 * (M.a21 * M.a33 + M.a23 * M.a31) +
  M.a13 * (M.a21 * M.a32 + M.a22 * M.a31)

def det3 (M : Mat3) : Int :=
  M.a11 * (M.a22 * M.a33 - M.a23 * M.a32) -
  M.a12 * (M.a21 * M.a33 - M.a23 * M.a31) +
  M.a13 * (M.a21 * M.a32 - M.a22 * M.a31)

/-- Theorem 2 (Universal 2x2 Permanent-vs-Determinant Separation & Char-2 Collapse):
    For ALL M in Mat2:
      perm2 M - det2 M = 2 * (M.b * M.c),
      perm2 M + det2 M = 2 * (M.a * M.d),
      and (perm2 M - det2 M) % 2 = 0 (mod-2 collapse over F_2)! -/
theorem perm2_vs_det2_and_char2 (M : Mat2) :
    (perm2 M - det2 M = 2 * (M.b * M.c)) ∧
    (perm2 M + det2 M = 2 * (M.a * M.d)) ∧
    ((perm2 M - det2 M) % 2 = 0) := by
  unfold perm2 det2
  refine ⟨by omega, by omega, ?_⟩
  have heq : M.a * M.d + M.b * M.c - (M.a * M.d - M.b * M.c) = 2 * (M.b * M.c) := by omega
  rw [heq]
  exact Int.mul_emod_right 2 (M.b * M.c)

/-- Theorem 3 (Universal 3x3 Permanent-vs-Determinant Exact Odd-Permutation Difference & Char-2 Collapse):
    For ALL 3x3 integer matrices M in Mat3:
      perm3 M - det3 M = 2 * (M.a11*(M.a23*M.a32) + M.a12*(M.a21*M.a33) + M.a13*(M.a22*M.a31)),
    hence perm3 M === det3 M (mod 2) universally (Valiant's characteristic-2 collapse to det)! -/
theorem perm3_vs_det3_char2_collapse (M : Mat3) :
    (perm3 M - det3 M =
      2 * (M.a11 * (M.a23 * M.a32) + M.a12 * (M.a21 * M.a33) + M.a13 * (M.a22 * M.a31))) ∧
    ((perm3 M - det3 M) % 2 = 0) := by
  have hdiff : perm3 M - det3 M =
      2 * (M.a11 * (M.a23 * M.a32) + M.a12 * (M.a21 * M.a33) + M.a13 * (M.a22 * M.a31)) := by
    unfold perm3 det3
    simp only [Int.mul_add, Int.mul_sub]
    omega
  refine ⟨hdiff, ?_⟩
  rw [hdiff]
  exact Int.mul_emod_right 2 _

/-- Concrete integer separation witness: perm3(J_3) = 6 != 0 = det3(J_3) over Z (char 0). -/
theorem perm3_ne_det3_over_Z :
    let J3 : Mat3 := ⟨1, 1, 1, 1, 1, 1, 1, 1, 1⟩
    perm3 J3 = 6 ∧ det3 J3 = 0 ∧ perm3 J3 ≠ det3 J3 := by
  refine ⟨rfl, rfl, by decide⟩

/-! ## Section 3: Arbitrary-Dimension Boolean XOR Involution & Unit-Hamming Single-Bit Steps -/

def hamming : {d : Nat} → (Fin d → Bool) → (Fin d → Bool) → Nat
  | 0, _, _ => 0
  | _ + 1, x, y =>
      hamming (fun i => x i.castSucc) (fun i => y i.castSucc) +
      (if x (Fin.last _) = y (Fin.last _) then 0 else 1)

def flipBit {d : Nat} (v : Fin d → Bool) (k : Fin d) : Fin d → Bool :=
  fun i => if i = k then !(v i) else v i

def vecXor {d : Nat} (x y : Fin d → Bool) : Fin d → Bool :=
  fun i => xor (x i) (y i)

private theorem hamming_eq_zero_of_eq {d : Nat} (x : Fin d → Bool) : hamming x x = 0 := by
  induction d with
  | zero => rfl
  | succ d ih =>
    unfold hamming
    simp [ih]

/-- Theorem 4 (Universal Arbitrary-Dimension XOR Involution & Unit-Hamming Single-Bit Step):
    For EVERY dimension d : Nat, vectors x, y : Fin d -> Bool, and bit index k : Fin d:
      (a) (x XOR y) XOR y = x;
      (b) hamming x (flipBit x k) = 1. -/
theorem xor_involution_and_single_bit_step {d : Nat} (x y : Fin d → Bool) (k : Fin d) :
    (∀ i, vecXor (vecXor x y) y i = x i) ∧
    (hamming x (flipBit x k) = 1) := by
  constructor
  · intro i
    unfold vecXor
    cases x i <;> cases y i <;> rfl
  · induction d with
    | zero => exact Fin.elim0 k
    | succ d ih =>
      unfold hamming
      by_cases hlast : k = Fin.last d
      · subst hlast
        have hpre : (fun i : Fin d => flipBit x (Fin.last d) i.castSucc) = (fun i : Fin d => x i.castSucc) := by
          funext i
          unfold flipBit
          have hne : i.castSucc ≠ Fin.last d := by
            intro h
            have hv := congrArg Fin.val h
            have hlt := i.isLt
            simp at hv
            omega
          simp [hne]
        rw [hpre, hamming_eq_zero_of_eq]
        unfold flipBit
        cases hx : x (Fin.last d) <;> simp
      · have hklt : k.val < d := by
          have := k.isLt
          have hne : k.val ≠ d := by intro hv; apply hlast; exact Fin.ext hv
          omega
        let k' : Fin d := ⟨k.val, hklt⟩
        have hpre : (fun i : Fin d => flipBit x k i.castSucc) = flipBit (fun i : Fin d => x i.castSucc) k' := by
          funext i
          unfold flipBit
          by_cases hik : i = k'
          · rw [hik]
            have heq : k'.castSucc = k := Fin.ext rfl
            simp [heq]
          · have hne : i.castSucc ≠ k := by
              intro h; apply hik; apply Fin.ext
              have hv := congrArg Fin.val h
              simpa [k'] using hv
            simp [hne, hik]
        have hlast_eq : flipBit x k (Fin.last d) = x (Fin.last d) := by
          unfold flipBit
          have hne : Fin.last d ≠ k := fun h => hlast h.symm
          simp [hne]
        rw [hpre, hlast_eq, ih (fun i => x i.castSucc) (fun i => y i.castSucc) k']
        simp

end VpVnpSeparationCore
