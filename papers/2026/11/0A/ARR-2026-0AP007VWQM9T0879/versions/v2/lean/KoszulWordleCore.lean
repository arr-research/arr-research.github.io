/-
  ARR-2026-0AP007VWQM9T0879 v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Koszul Complex d^2 = 0 (Grades 2 & 3), Universal Exact-Chain Euler Telescoping
  for Arbitrary Length L, Universal Eulerian-Number Row Sum = n!, and Farkas Dual Obstruction.
-/

namespace KoszulWordleCore

/-! ## Section 1: Universal Grade-2 and Grade-3 Koszul Differential d^2 = 0 -/

/-- Theorem 1 (Universal Koszul Complex Differential d^2 = 0 in Grades 2 and 3):
    For ALL commutative ring scalars (here arbitrary a, b, c, x, y, z, w : Int):
      (a) Grade-2 Koszul identity: d_1 (d_2 w) = a * (-b * w) + b * (a * w) = 0;
      (b) Grade-3 Koszul identity 1: d_1 (d_2 (x, y, z)) = 0 identically;
      (c) Grade-3 Koszul identity 2: d_2 (d_3 w) = (0, 0, 0) identically! -/
theorem koszul_d2_zero_grades23 (a b c x y z w : Int) :
    (a * (-b * w) + b * (a * w) = 0) ∧
    (a * (-b * x - c * y) + b * (a * x - c * z) + c * (a * y + b * z) = 0) ∧
    (-b * (c * w) - c * (-b * w) = 0 ∧
      a * (c * w) - c * (a * w) = 0 ∧
      a * (-b * w) + b * (a * w) = 0) := by
  have hab : ∀ p q r : Int, p * (q * r) = q * (p * r) := by
    intro p q r
    calc p * (q * r) = (p * q) * r := (Int.mul_assoc _ _ _).symm
      _ = (q * p) * r := by rw [Int.mul_comm p q]
      _ = q * (p * r) := Int.mul_assoc _ _ _
  have h1 : a * (-b * w) + b * (a * w) = 0 := by
    rw [Int.neg_mul, Int.mul_neg, hab a b w]; omega
  refine ⟨h1, ?_, ?_, ?_, h1⟩
  · rw [Int.mul_sub, Int.mul_sub, Int.mul_add, Int.neg_mul, Int.mul_neg]
    rw [hab a b x, hab a c y, hab b c z]
    omega
  · rw [Int.neg_mul, Int.neg_mul, Int.mul_neg, hab c b w]; omega
  · rw [hab a c w]; omega

/-! ## Section 2: Universal Arbitrary-Length Exact-Chain Euler-Characteristic Telescoping -/

def altSign (k : Nat) : Int := if k % 2 = 0 then 1 else -1

def altSumTo : Nat → (Nat → Int) → Int
  | 0, f => f 0
  | n + 1, f => altSumTo n f + altSign (n + 1) * f (n + 1)

/-- Theorem 2 (Universal Inductive Euler-Characteristic Telescoping on Arbitrary Exact Chains):
    For EVERY chain length L : Nat and ANY rank sequence r : Nat -> Int, the alternating sum
    of consecutive rank sums (dim_k := r k + r (k + 1)) telescopes identically to
      r 0 + (-1)^L * r (L + 1)!
    In particular, whenever r 0 = 0 and r (L + 1) = 0 (exact complex),
      sum_{k = 0}^L (-1)^k * dim_k = 0 universally! -/
theorem exact_chain_euler_telescoping (L : Nat) (r : Nat → Int) :
    altSumTo L (fun k => r k + r (k + 1)) = r 0 + altSign L * r (L + 1) := by
  induction L with
  | zero =>
    unfold altSumTo altSign
    simp
  | succ L ih =>
    unfold altSumTo
    rw [ih]
    have hflip : altSign (L + 1) = -altSign L := by
      unfold altSign
      by_cases h : L % 2 = 0
      · have h1 : (L + 1) % 2 = 1 := by omega
        simp [h, h1]
      · have h0 : L % 2 = 1 := by omega
        have h1 : (L + 1) % 2 = 0 := by omega
        simp [h0, h1]
    rw [hflip, Int.neg_mul, Int.mul_add]
    have h1 : altSign L * r (L + 1) + -(altSign L * r (L + 1) + altSign L * r (L + 1 + 1)) =
        -(altSign L * r (L + 1 + 1)) := by omega
    have h2 : (-altSign L) * r (L + 1 + 1) = -(altSign L * r (L + 1 + 1)) := Int.neg_mul _ _
    rw [h2]; omega

/-! ## Section 3: Universal Eulerian-Number Row Sum = n! for ALL n : Nat -/

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Eulerian number A(n, k) counting permutations of {1..n} with k ascents (for n >= 1, 0 <= k < n;
    extended with A(0, 0) = 1, A(0, k+1) = 0 and A(n, k) = 0 for k >= n). -/
def eulerian : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | _ + 1, 0 => 1
  | n + 1, k + 1 =>
      if k + 1 ≤ n then
        (k + 2) * eulerian n (k + 1) + (n - k) * eulerian n k
      else 0

def sumNatTo : Nat → (Nat → Nat) → Nat
  | 0, f => f 0
  | m + 1, f => sumNatTo m f + f (m + 1)

theorem eulerian_gt_zero (n k : Nat) (h : n ≤ k) (hn : 1 ≤ n) : eulerian n k = 0 := by
  cases n with
  | zero => omega
  | succ m =>
    cases k with
    | zero => omega
    | succ j =>
      unfold eulerian
      have hnot : ¬ (j + 1 ≤ m) := by omega
      simp [hnot]

theorem eulerian_succ_succ (n k : Nat) (h : k + 1 ≤ n) :
    eulerian (n + 1) (k + 1) = (k + 2) * eulerian n (k + 1) + (n - k) * eulerian n k := by
  have heq : eulerian (n + 1) (k + 1) =
      if k + 1 ≤ n then (k + 2) * eulerian n (k + 1) + (n - k) * eulerian n k else 0 := rfl
  rw [heq]; simp [h]

/-- Theorem 3 (Universal Eulerian Row-Sum Factorial Identity):
    For EVERY n : Nat (n >= 1), the sum of the n-th row of the Eulerian triangle
    equals n! identically:
      sum_{k = 0}^{n - 1} A(n, k) = n! -/
theorem eulerian_row_sum_eq_fact (n : Nat) :
    sumNatTo n (fun k => eulerian (n + 1) k) = fact (n + 1) := by
  induction n with
  | zero => rfl
  | succ m ih =>
    have hinv : ∀ d : Nat, d ≤ m →
        sumNatTo (d + 1) (fun k => eulerian (m + 2) k) =
          (m + 2) * sumNatTo d (fun k => eulerian (m + 1) k) +
          (d + 2) * eulerian (m + 1) (d + 1) := by
      intro d hd
      induction d with
      | zero =>
        change eulerian (m + 2) 0 + eulerian (m + 2) 1 =
          (m + 2) * eulerian (m + 1) 0 + 2 * eulerian (m + 1) 1
        have h0 : eulerian (m + 2) 0 = 1 := rfl
        have h1 : eulerian (m + 1) 0 = 1 := rfl
        have hstep : eulerian (m + 2) 1 = 2 * eulerian (m + 1) 1 + (m + 1) * eulerian (m + 1) 0 := by
          simpa using eulerian_succ_succ (m + 1) 0 (by omega)
        rw [h0, hstep, h1]
        omega
      | succ d' ihd =>
        have hprev := ihd (by omega)
        change sumNatTo (d' + 1) (fun k => eulerian (m + 2) k) + eulerian (m + 2) (d' + 2) =
          (m + 2) * (sumNatTo d' (fun k => eulerian (m + 1) k) + eulerian (m + 1) (d' + 1)) +
          (d' + 3) * eulerian (m + 1) (d' + 2)
        have hstep : eulerian (m + 2) (d' + 2) =
            (d' + 3) * eulerian (m + 1) (d' + 2) + (m - d') * eulerian (m + 1) (d' + 1) := by
          have hraw := eulerian_succ_succ (m + 1) (d' + 1) (by omega)
          have hsub : m + 1 - (d' + 1) = m - d' := by omega
          have h2 : d' + 1 + 1 = d' + 2 := by omega
          have h3 : d' + 1 + 2 = d' + 3 := by omega
          rw [hsub, h2, h3] at hraw
          exact hraw
        rw [hprev, hstep, Nat.mul_add]
        have hcoef : (d' + 2) * eulerian (m + 1) (d' + 1) + (m - d') * eulerian (m + 1) (d' + 1) =
            (m + 2) * eulerian (m + 1) (d' + 1) := by
          rw [← Nat.add_mul]
          have hsum : d' + 2 + (m - d') = m + 2 := by omega
          rw [hsum]
        omega
    have hfull := hinv m (Nat.le_refl m)
    have hzero : eulerian (m + 1) (m + 1) = 0 := eulerian_gt_zero (m + 1) (m + 1) (Nat.le_refl _) (by omega)
    have hf : fact (m + 2) = (m + 2) * fact (m + 1) := rfl
    rw [hfull, hzero, ih, hf]
    omega

/-! ## Section 4: Universal Exact-Z Farkas Dual Obstruction to Linear Image Membership -/

def sumFinInt : {m : Nat} → (Fin m → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFinInt (fun i => f i.castSucc) + f (Fin.last _)

theorem sumFinInt_mul_left {m : Nat} (c : Int) (f : Fin m → Int) :
    sumFinInt (fun i => c * f i) = c * sumFinInt f := by
  induction m with
  | zero => unfold sumFinInt; exact (Int.mul_zero c).symm
  | succ m ih => unfold sumFinInt; rw [ih (fun i => f i.castSucc), Int.mul_add]

theorem sumFinInt_add {m : Nat} (f g : Fin m → Int) :
    sumFinInt (fun i => f i + g i) = sumFinInt f + sumFinInt g := by
  induction m with
  | zero => unfold sumFinInt; omega
  | succ m ih => unfold sumFinInt; dsimp only; rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]; omega

theorem sumFinInt_zero {m : Nat} (f : Fin m → Int) (h : ∀ i, f i = 0) : sumFinInt f = 0 := by
  induction m with
  | zero => rfl
  | succ m ih => unfold sumFinInt; rw [ih (fun i => f i.castSucc) (fun i => h i.castSucc), h (Fin.last m)]; omega

theorem sumFinInt_comm {m k : Nat} (M : Fin m → Fin k → Int) :
    sumFinInt (fun i => sumFinInt (fun j => M i j)) =
      sumFinInt (fun j => sumFinInt (fun i => M i j)) := by
  induction m with
  | zero =>
    change (0 : Int) = sumFinInt (fun _ : Fin k => (0 : Int))
    exact (sumFinInt_zero (fun _ => (0 : Int)) (fun _ => rfl)).symm
  | succ m ih =>
    change sumFinInt (fun i : Fin m => sumFinInt (fun j => M i.castSucc j)) +
           sumFinInt (fun j => M (Fin.last m) j) =
           sumFinInt (fun j => sumFinInt (fun i : Fin m => M i.castSucc j) + M (Fin.last m) j)
    rw [ih (fun i j => M i.castSucc j)]
    exact (sumFinInt_add _ _).symm

/-- Theorem 4 (Universal Farkas Dual Linear-Image Obstruction):
    For ANY dimensions m, k : Nat, matrix A : Fin m -> Fin k -> Int, target z : Fin m -> Int,
    and dual witness w : Fin m -> Int:
    if w^T A = 0 (for every column j) and w^T z != 0, then NO vector x : Fin k -> Int
    satisfies A * x = z! -/
theorem farkas_dual_obstruction {m k : Nat}
    (A : Fin m → Fin k → Int) (z w : Fin m → Int)
    (hker : ∀ j : Fin k, sumFinInt (fun i : Fin m => w i * A i j) = 0)
    (hsep : sumFinInt (fun i : Fin m => w i * z i) ≠ 0) :
    ¬ ∃ x : Fin k → Int, ∀ i : Fin m, sumFinInt (fun j : Fin k => A i j * x j) = z i := by
  rintro ⟨x, hx⟩
  apply hsep
  have h1 : sumFinInt (fun i : Fin m => w i * z i) =
      sumFinInt (fun i : Fin m => sumFinInt (fun j : Fin k => w i * (A i j * x j))) := by
    congr 1; funext i
    rw [← hx i, ← sumFinInt_mul_left]
  rw [h1, sumFinInt_comm]
  apply sumFinInt_zero
  intro j
  have hcol : sumFinInt (fun i : Fin m => w i * (A i j * x j)) =
      x j * sumFinInt (fun i : Fin m => w i * A i j) := by
    rw [← sumFinInt_mul_left]
    congr 1; funext i
    calc w i * (A i j * x j)
        = (w i * A i j) * x j := (Int.mul_assoc _ _ _).symm
      _ = x j * (w i * A i j) := Int.mul_comm _ _
  rw [hcol, hker j, Int.mul_zero]

end KoszulWordleCore
