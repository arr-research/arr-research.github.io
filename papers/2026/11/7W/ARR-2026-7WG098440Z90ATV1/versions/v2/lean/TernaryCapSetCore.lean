/-
  ARR-2026-7WG098440Z90ATV1 v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal F_3^d Collinear Completion & Affine Invariance of Ternary Cap Sets,
  Arbitrary-n Perron Nonnegative Matrix Cone Iteration,
  and Exact Power Monotonicity for Integer Growth Brackets.
-/

namespace TernaryCapSetCore

/-! ## Section 1: Universal F_3^d Collinear Completion & Affine Invariance -/

/-- Theorem 1 (Universal F_3^d Unique Third-Point Line Completion):
    For EVERY dimension d : Nat and ALL points x, y : Fin d -> Int, defining
      z i := -(x i + y i)
    yields (x i + y i + z i) % 3 = 0 for every coordinate i, and any w satisfying
    (x i + y i + w i) % 3 = 0 satisfies w i % 3 = z i % 3! -/
theorem f3_line_completion {d : Nat} (x y : Fin d → Int) :
    let z : Fin d → Int := fun i => -(x i + y i)
    (∀ i : Fin d, (x i + y i + z i) % 3 = 0) ∧
    (∀ w : Fin d → Int, (∀ i, (x i + y i + w i) % 3 = 0) → ∀ i, w i % 3 = z i % 3) := by
  dsimp only
  constructor
  · intro i
    have h0 : x i + y i + -(x i + y i) = 0 := by omega
    rw [h0]; rfl
  · intro w hw i
    have hwi := hw i
    omega

/-- Theorem 2 (Universal Affine Invariance of F_3^d Collinear Triples):
    For EVERY d : Nat, scaling c : Int, translation t : Fin d -> Int, and x, y, z : Fin d -> Int:
    if (x i + y i + z i) % 3 = 0 for all i, then
      ((c*x i + t i) + (c*y i + t i) + (c*z i + t i)) % 3 = 0 for all i! -/
theorem f3_collinear_affine_invariant {d : Nat} (c : Int) (t x y z : Fin d → Int)
    (hcol : ∀ i : Fin d, (x i + y i + z i) % 3 = 0) :
    ∀ i : Fin d, ((c * x i + t i) + (c * y i + t i) + (c * z i + t i)) % 3 = 0 := by
  intro i
  have hsum : (c * x i + t i) + (c * y i + t i) + (c * z i + t i) =
      c * (x i + y i + z i) + 3 * t i := by
    rw [Int.mul_add, Int.mul_add]; omega
  rw [hsum]
  have hdiv : ∃ q : Int, x i + y i + z i = 3 * q := by
    refine ⟨(x i + y i + z i) / 3, ?_⟩
    have := Int.mul_ediv_add_emod (x i + y i + z i) 3
    have hi := hcol i
    omega
  rcases hdiv with ⟨q, hq⟩
  rw [hq]
  have h3 : c * (3 * q) + 3 * t i = 3 * (c * q + t i) := by
    rw [Int.mul_add, ← Int.mul_assoc c 3 q, Int.mul_comm c 3, Int.mul_assoc 3 c q]
  rw [h3]
  exact Int.mul_emod_right 3 (c * q + t i)

/-! ## Section 2: Arbitrary-n Perron Nonnegative Cone Iteration & Power Monotonicity -/

def sumFin : {n : Nat} → (Fin n → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

def matVec {n : Nat} (M : Fin n → Fin n → Int) (v : Fin n → Int) : Fin n → Int :=
  fun i => sumFin (fun j => M i j * v j)

def matPowVec {n : Nat} (M : Fin n → Fin n → Int) : Nat → (Fin n → Int) → (Fin n → Int)
  | 0, v => v
  | k + 1, v => matVec M (matPowVec M k v)

def ipow (x : Int) : Nat → Int
  | 0 => 1
  | k + 1 => x * ipow x k

/-- Theorem 3 (Universal Arbitrary-n Perron Nonnegative Matrix Cone Domination):
    For EVERY dimension n : Nat, nonnegative matrix M (M i j >= 0), nonnegative floor lam >= 0,
    and vector v satisfying (M * v)_i >= lam * v_i for all i:
      for EVERY iteration k : Nat and EVERY coordinate i : Fin n,
        (M^k * v)_i >= lam^k * v_i! -/
theorem perron_cone_iteration {n : Nat} (M : Fin n → Fin n → Int) (lam : Int) (v : Fin n → Int)
    (hM : ∀ i j, 0 ≤ M i j) (hlam : 0 ≤ lam)
    (hstep : ∀ i, lam * v i ≤ matVec M v i) :
    ∀ (k : Nat) (i : Fin n), ipow lam k * v i ≤ matPowVec M k v i := by
  have hmono : ∀ (u w : Fin n → Int), (∀ j, u j ≤ w j) → ∀ i, matVec M u i ≤ matVec M w i := by
    have hle : ∀ {r : Nat} (f g : Fin r → Int), (∀ j, f j ≤ g j) → sumFin f ≤ sumFin g := by
      intro r; induction r with
      | zero => intro f g _; unfold sumFin; omega
      | succ r ih =>
        intro f g hfg; unfold sumFin
        have h1 := ih (fun j => f j.castSucc) (fun j => g j.castSucc) (fun j => hfg j.castSucc)
        have h2 := hfg (Fin.last r); omega
    intro u w huw i
    unfold matVec
    apply hle
    intro j
    have hd : 0 ≤ M i j * (w j - u j) := Int.mul_nonneg (hM i j) (by have := huw j; omega)
    rw [Int.mul_sub] at hd; omega
  have hscale : ∀ (c : Int) (u : Fin n → Int) (i : Fin n),
      matVec M (fun j => c * u j) i = c * matVec M u i := by
    have hmul : ∀ {r : Nat} (c : Int) (f : Fin r → Int), sumFin (fun j => c * f j) = c * sumFin f := by
      intro r; induction r with
      | zero => intro c _; unfold sumFin; exact (Int.mul_zero c).symm
      | succ r ih => intro c f; unfold sumFin; rw [ih c (fun j => f j.castSucc), Int.mul_add]
    intro c u i
    unfold matVec
    rw [← hmul]
    congr 1; funext j
    calc M i j * (c * u j) = (M i j * c) * u j := (Int.mul_assoc _ _ _).symm
      _ = (c * M i j) * u j := by rw [Int.mul_comm (M i j) c]
      _ = c * (M i j * u j) := Int.mul_assoc _ _ _
  have hipow_nn : ∀ k : Nat, 0 ≤ ipow lam k := by
    intro k; induction k with
    | zero => unfold ipow; omega
    | succ k ih => unfold ipow; exact Int.mul_nonneg hlam ih
  intro k
  induction k with
  | zero =>
    intro i; unfold ipow matPowVec; rw [Int.one_mul]; omega
  | succ k ih =>
    intro i
    change (lam * ipow lam k) * v i ≤ matVec M (matPowVec M k v) i
    have h1 : matVec M (fun j => ipow lam k * v j) i ≤ matVec M (matPowVec M k v) i :=
      hmono _ _ ih i
    rw [hscale] at h1
    have h2 : ipow lam k * (lam * v i) ≤ ipow lam k * matVec M v i := by
      have hd : 0 ≤ ipow lam k * (matVec M v i - lam * v i) :=
        Int.mul_nonneg (hipow_nn k) (by have := hstep i; omega)
      rw [Int.mul_sub] at hd; omega
    have h3 : (lam * ipow lam k) * v i = ipow lam k * (lam * v i) := by
      calc (lam * ipow lam k) * v i = (ipow lam k * lam) * v i := by rw [Int.mul_comm lam]
        _ = ipow lam k * (lam * v i) := Int.mul_assoc _ _ _
    omega

/-- Theorem 4 (Universal Strict Power Monotonicity for Integer Growth Brackets):
    For ALL integers 0 <= a < b and EVERY positive exponent k >= 1, a^k < b^k strictly! -/
theorem ipow_strict_mono (a b : Int) (ha : 0 ≤ a) (hab : a < b) (k : Nat) (hk : 1 ≤ k) :
    ipow a k < ipow b k := by
  have hnn : ∀ m : Nat, 0 ≤ ipow a m := by
    intro m; induction m with
    | zero => unfold ipow; omega
    | succ m ih => unfold ipow; exact Int.mul_nonneg ha ih
  cases k with
  | zero => omega
  | succ m =>
    induction m with
    | zero => change a * 1 < b * 1; rw [Int.mul_one, Int.mul_one]; exact hab
    | succ m ih =>
      have hprev := ih (by omega)
      change a * ipow a (m + 1) < b * ipow b (m + 1)
      have hb : 0 < b := by omega
      have h1 : a * ipow a (m + 1) ≤ b * ipow a (m + 1) := by
        have hd : 0 ≤ (b - a) * ipow a (m + 1) := Int.mul_nonneg (by omega) (hnn (m + 1))
        rw [Int.sub_mul] at hd; omega
      have h2 : b * ipow a (m + 1) < b * ipow b (m + 1) := by
        have hd : 0 < b * (ipow b (m + 1) - ipow a (m + 1)) := Int.mul_pos hb (by omega)
        rw [Int.mul_sub] at hd; omega
      omega

end TernaryCapSetCore
