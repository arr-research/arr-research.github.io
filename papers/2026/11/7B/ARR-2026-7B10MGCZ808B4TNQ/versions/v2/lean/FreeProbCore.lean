/-
  ARR-2026-7B10MGCZ808B4TNQ v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Inductive Catalan Semicircle Positivity, Arbitrary-Qubit Binary Symplectic
  Pauli Commutation Algebra, Exact Order-4/6 Non-Crossing Moment-Cumulant Inversion,
  and Exponential Precision Separation (2^b)^2 < 2^n.
-/

namespace FreeProbCore

/-! ## Section 1: Universal Inductive Catalan Positivity & Semicircle Moments -/

def sumFinNat : {n : Nat} → (Fin n → Nat) → Nat
  | 0, _ => 0
  | _ + 1, f => sumFinNat (fun i => f i.castSucc) + f (Fin.last _)

def catalanVec : (n : Nat) → (Fin (n + 1) → Nat)
  | 0 => fun _ => 1
  | n + 1 =>
      let prev := catalanVec n
      fun i =>
        if h : i.val < n + 1 then prev ⟨i.val, h⟩
        else sumFinNat (fun j : Fin (n + 1) => prev j * prev ⟨n - j.val, by omega⟩)

def catalan (n : Nat) : Nat := catalanVec n (Fin.last n)

/-- Theorem 1 (Universal Inductive Catalan Positivity & Exact Early Semicircle Moments):
    For EVERY n : Nat, catalan n >= 1, and (C_0, C_1, C_2, C_3, C_4) = (1, 1, 2, 5, 14)! -/
theorem catalan_pos_and_table (n : Nat) :
    1 ≤ catalan n ∧
    (catalan 0 = 1 ∧ catalan 1 = 1 ∧ catalan 2 = 2 ∧ catalan 3 = 5 ∧ catalan 4 = 14) := by
  have hvec_pos : ∀ (m : Nat) (i : Fin (m + 1)), 1 ≤ catalanVec m i := by
    intro m
    induction m with
    | zero => intro i; exact Nat.le_refl 1
    | succ k ih =>
      intro i
      change 1 ≤ if h : i.val < k + 1 then catalanVec k ⟨i.val, h⟩
                 else sumFinNat (fun j : Fin (k + 1) => catalanVec k j * catalanVec k ⟨k - j.val, by omega⟩)
      split
      · exact ih _
      · have hge_last : ∀ {r : Nat} (f : Fin (r + 1) → Nat), f (Fin.last r) ≤ sumFinNat f := by
          intro r f; unfold sumFinNat; omega
        have hl := hge_last (fun j : Fin (k + 1) => catalanVec k j * catalanVec k ⟨k - j.val, by omega⟩)
        have ha := ih (Fin.last k)
        have hb := ih ⟨k - (Fin.last k).val, by omega⟩
        have hmul : 1 ≤ catalanVec k (Fin.last k) * catalanVec k ⟨k - (Fin.last k).val, by omega⟩ :=
          Nat.mul_le_mul ha hb
        omega
  exact ⟨hvec_pos n (Fin.last n), rfl, rfl, rfl, rfl, rfl⟩

/-! ## Section 2: Arbitrary-Qubit Binary Symplectic Pauli Commutation Algebra -/

def b2n (b : Bool) : Nat := if b then 1 else 0

/-- Binary symplectic inner product omega((x,z), (x',z')) mod 2 on n qubits. -/
def sympForm {n : Nat} (x z x' z' : Fin n → Bool) : Nat :=
  (sumFinNat (fun i => b2n (x i) * b2n (z' i) + b2n (z i) * b2n (x' i))) % 2

/-- Theorem 2 (Universal Arbitrary-Qubit Pauli Symplectic Alternating & Symmetry Laws):
    For EVERY qubit count n : Nat and ALL binary Pauli strings (x, z), (x', z') : Fin n -> Bool:
      (a) Self-commutation (alternating): sympForm x z x z = 0;
      (b) Symmetry: sympForm x z x' z' = sympForm x' z' x z! -/
theorem pauli_symplectic_alternating_and_sym {n : Nat} (x z x' z' : Fin n → Bool) :
    sympForm x z x z = 0 ∧ sympForm x z x' z' = sympForm x' z' x z := by
  constructor
  · unfold sympForm
    have heven : ∀ {m : Nat} (f : Fin m → Nat), (∀ i, f i % 2 = 0) → sumFinNat f % 2 = 0 := by
      intro m; induction m with
      | zero => intro f _; rfl
      | succ m ih =>
        intro f hf; unfold sumFinNat
        have h1 := ih (fun i => f i.castSucc) (fun i => hf i.castSucc)
        have h2 := hf (Fin.last m)
        omega
    apply heven
    intro i
    cases x i <;> cases z i <;> decide
  · unfold sympForm
    congr 1; congr 1; funext i
    rw [Nat.add_comm, Nat.mul_comm (b2n (x i)) (b2n (z' i)), Nat.mul_comm (b2n (z i)) (b2n (x' i))]

/-! ## Section 3: Exact Order-4/6 Non-Crossing Inversion & Precision Barrier -/

/-- Theorem 3 (Universal Order-4 and Order-6 Non-Crossing Moment-Cumulant Inversion):
    For ALL k2, k4, k6 : Int, setting m2 = k2, m4 = k4 + 2*k2^2, m6 = k6 + 6*k4*k2 + 5*k2^3:
      (a) m4 - 2*m2^2 = k4;
      (b) m6 - 6*m4*m2 + 7*m2^3 = k6 identically! -/
theorem nc_order46_inversion (k2 k4 k6 : Int) :
    let m2 := k2
    let m4 := k4 + 2 * (k2 * k2)
    let m6 := k6 + 6 * (k4 * k2) + 5 * (k2 * k2 * k2)
    (m4 - 2 * (m2 * m2) = k4) ∧
    (m6 - 6 * (m4 * m2) + 7 * (m2 * m2 * m2) = k6) := by
  dsimp only
  refine ⟨by omega, ?_⟩
  have h1 : (k4 + 2 * (k2 * k2)) * k2 = k4 * k2 + 2 * (k2 * k2 * k2) := by
    rw [Int.add_mul, Int.mul_assoc 2 (k2 * k2) k2]
  rw [h1, Int.mul_add]
  omega

def pow2 : Nat → Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

/-- Theorem 4 (Universal Exponential Precision Barrier (2^b)^2 < 2^n):
    For EVERY b, n : Nat with 2 * b < n, pow2 b * pow2 b < pow2 n! -/
theorem precision_barrier_pow2 (b n : Nat) (h : 2 * b < n) :
    pow2 b * pow2 b < pow2 n := by
  have hadd : ∀ u v : Nat, pow2 (u + v) = pow2 u * pow2 v := by
    intro u v; induction u with
    | zero => simp [pow2]
    | succ u ih =>
      have h1 : u + 1 + v = (u + v) + 1 := by omega
      rw [h1]; change 2 * pow2 (u + v) = (2 * pow2 u) * pow2 v; rw [ih, Nat.mul_assoc]
  have hpos : ∀ m : Nat, 1 ≤ pow2 m := by
    intro m; induction m with
    | zero => exact Nat.le_refl 1
    | succ m ih => unfold pow2; omega
  have hmono : ∀ {u v : Nat}, u < v → pow2 u < pow2 v := by
    intro u v huv; induction v with
    | zero => omega
    | succ v ih =>
      change pow2 u < 2 * pow2 v
      by_cases heq : u = v
      · subst heq; have := hpos u; omega
      · have := ih (by omega); have := hpos v; omega
  rw [← hadd b b]
  apply hmono
  omega

end FreeProbCore
