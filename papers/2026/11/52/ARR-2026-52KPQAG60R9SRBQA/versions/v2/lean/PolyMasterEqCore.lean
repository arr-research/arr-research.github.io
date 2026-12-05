/-
  ARR-2026-52KPQAG60R9SRBQA v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Shift-Polynomial Algebra & Cauchy-Convolution Composition Homomorphism
  (P*Q)(S)E = P(S)(Q(S)E), Critical Double-Root Secular Mode Annihilation (S-r)^2 (n*r^n) = 0,
  Characteristic-Root Exponential Annihilation, and Arbitrary-n Trace-Preserving
  Discrete Matrix-Generator Conservation sum_i (G^k rho)_i = sum_j rho_j.
-/

namespace PolyMasterEqCore

/-! ## Section 1: Shift-Polynomial Operator Algebra & Cauchy-Convolution Homomorphism -/

def applyPoly : List Int → (Nat → Int) → Nat → Int
  | [], _, _ => 0
  | c :: ps, E, t => c * E t + applyPoly ps E (t + 1)

def polyAdd : List Int → List Int → List Int
  | [], q => q
  | p, [] => p
  | a :: ps, b :: qs => (a + b) :: polyAdd ps qs

def polyScale (c : Int) : List Int → List Int
  | [] => []
  | a :: ps => (c * a) :: polyScale c ps

def polyMul : List Int → List Int → List Int
  | [], _ => []
  | c :: ps, q => polyAdd (polyScale c q) (0 :: polyMul ps q)

theorem applyPoly_add (p q : List Int) (E : Nat → Int) (t : Nat) :
    applyPoly (polyAdd p q) E t = applyPoly p E t + applyPoly q E t := by
  induction p generalizing q t with
  | nil => unfold polyAdd applyPoly; omega
  | cons a ps ih =>
    cases q with
    | nil => unfold polyAdd applyPoly; omega
    | cons b qs =>
      unfold polyAdd applyPoly
      rw [ih qs (t + 1), Int.add_mul]
      omega

theorem applyPoly_scale (c : Int) (p : List Int) (E : Nat → Int) (t : Nat) :
    applyPoly (polyScale c p) E t = c * applyPoly p E t := by
  induction p generalizing t with
  | nil => unfold polyScale applyPoly; exact (Int.mul_zero c).symm
  | cons a ps ih =>
    unfold polyScale applyPoly
    rw [ih (t + 1), Int.mul_add, Int.mul_assoc]

theorem applyPoly_linear (p : List Int) (a b : Int) (E1 E2 : Nat → Int) (t : Nat) :
    applyPoly p (fun n => a * E1 n + b * E2 n) t =
      a * applyPoly p E1 t + b * applyPoly p E2 t := by
  induction p generalizing t with
  | nil => unfold applyPoly; simp
  | cons c ps ih =>
    unfold applyPoly
    rw [ih (t + 1), Int.mul_add, Int.mul_add, Int.mul_add]
    have h1 : c * (a * E1 t) = a * (c * E1 t) := by
      calc c * (a * E1 t) = (c * a) * E1 t := (Int.mul_assoc _ _ _).symm
        _ = (a * c) * E1 t := by rw [Int.mul_comm c a]
        _ = a * (c * E1 t) := Int.mul_assoc _ _ _
    have h2 : c * (b * E2 t) = b * (c * E2 t) := by
      calc c * (b * E2 t) = (c * b) * E2 t := (Int.mul_assoc _ _ _).symm
        _ = (b * c) * E2 t := by rw [Int.mul_comm c b]
        _ = b * (c * E2 t) := Int.mul_assoc _ _ _
    rw [h1, h2]; omega

/-- Theorem 1 (Universal Shift-Polynomial Cauchy-Convolution Composition Homomorphism):
    For ALL coefficient lists P, Q : List Int, ALL sequences E : Nat -> Int, and ALL t : Nat:
      (P * Q)(S) E (t) = P(S) (Q(S) E) (t)!
    In particular, whenever Q(S) E = 0 everywhere, the factorized higher-degree operator
    (P * Q)(S) E vanishes identically! -/
theorem polyOp_conv_eq_comp (p q : List Int) (E : Nat → Int) (t : Nat) :
    applyPoly (polyMul p q) E t = applyPoly p (applyPoly q E) t := by
  induction p generalizing t with
  | nil => rfl
  | cons c ps ih =>
    unfold polyMul
    rw [applyPoly_add, applyPoly_scale]
    change c * applyPoly q E t + (0 * E t + applyPoly (polyMul ps q) E (t + 1)) =
      c * applyPoly q E t + applyPoly ps (applyPoly q E) (t + 1)
    rw [Int.zero_mul, Int.zero_add, ih (t + 1)]

theorem order_reduction_factorization (p q : List Int) (E : Nat → Int)
    (hQ : ∀ t, applyPoly q E t = 0) :
    ∀ t, applyPoly (polyMul p q) E t = 0 := by
  have hzero : ∀ (r : List Int) (F : Nat → Int), (∀ s, F s = 0) → ∀ t, applyPoly r F t = 0 := by
    intro r F hF
    induction r with
    | nil => intro _; rfl
    | cons c rs ih => intro t; unfold applyPoly; rw [hF t, Int.mul_zero, ih (t + 1)]; omega
  intro t
  rw [polyOp_conv_eq_comp]
  exact hzero p (applyPoly q E) hQ t

/-! ## Section 2: Characteristic Exponential Modes & Critical Double-Root Secular Modes -/

def ipow (r : Int) : Nat → Int
  | 0 => 1
  | n + 1 => r * ipow r n

theorem ipow_add (r : Int) (a b : Nat) : ipow r (a + b) = ipow r a * ipow r b := by
  induction a with
  | zero => simp [ipow]
  | succ a ih =>
    have h1 : a + 1 + b = (a + b) + 1 := by omega
    rw [h1]
    change r * ipow r (a + b) = (r * ipow r a) * ipow r b
    rw [ih, Int.mul_assoc]

def evalPoly (p : List Int) (r : Int) : Int :=
  applyPoly p (ipow r) 0

/-- Theorem 2 (Universal Characteristic-Root Exponential Annihilation):
    For ALL coefficient lists P : List Int, ALL integer bases r : Int, and ALL t : Nat:
      P(S) (n |-> r^n) (t) = r^t * P(r)!
    Hence every root P(r) = 0 yields an exact discrete exponential solution r^n! -/
theorem char_root_exp_solution (p : List Int) (r : Int) (t : Nat) :
    applyPoly p (ipow r) t = ipow r t * evalPoly p r := by
  unfold evalPoly
  have hshift : ∀ (q : List Int) (s : Nat), applyPoly q (ipow r) s = ipow r s * applyPoly q (ipow r) 0 := by
    intro q
    induction q with
    | nil => intro s; unfold applyPoly; exact (Int.mul_zero _).symm
    | cons c qs ih =>
      intro s
      unfold applyPoly
      have h1 := ih (s + 1)
      have h2 := ih 1
      have hpow0 : ipow r 0 = 1 := rfl
      have hpow1 : ipow r 1 = r := by change r * 1 = r; exact Int.mul_one r
      have hps : ipow r (s + 1) = ipow r s * r := by
        rw [ipow_add, hpow1]
      rw [h1, h2, hpow0, Int.mul_one, hpow1, hps, Int.mul_add, Int.mul_assoc]
      have hc : c * ipow r s = ipow r s * c := Int.mul_comm c (ipow r s)
      rw [hc]
  exact hshift p t

/-- Theorem 3 (Universal Critical-Point Repeated-Root Secular Mode Annihilation):
    At a critical parameter with repeated characteristic root r (multiplicity >= 2),
    the secular polynomial-exponential mode E_crit(n) := n * r^n is annihilated identically
    by the squared factor (S - r)^2 = [r^2, -2*r, 1] for ALL r : Int and ALL t : Nat! -/
theorem critical_double_root_secular_mode (r : Int) (t : Nat) :
    applyPoly [r * r, -2 * r, 1] (fun n => (n : Int) * ipow r n) t = 0 := by
  change (r * r) * ((t : Int) * ipow r t) +
         ((-2 * r) * (((t + 1 : Nat) : Int) * ipow r (t + 1)) +
          (1 * (((t + 1 + 1 : Nat) : Int) * ipow r (t + 1 + 1)) + 0)) = 0
  have hp1 : ipow r (t + 1) = r * ipow r t := rfl
  have hp2 : ipow r (t + 1 + 1) = r * (r * ipow r t) := rfl
  have ht1 : ((t + 1 : Nat) : Int) = (t : Int) + 1 := by omega
  have ht2 : ((t + 1 + 1 : Nat) : Int) = (t : Int) + 2 := by omega
  rw [hp1, hp2, ht1, ht2]
  have hmain : ∀ T P : Int,
      (r * r) * (T * P) + ((-2 * r) * ((T + 1) * (r * P)) + (1 * ((T + 2) * (r * (r * P))) + 0)) = 0 := by
    intro T P
    have a1 : (r * r) * (T * P) = T * (r * (r * P)) := by
      calc (r * r) * (T * P) = ((r * r) * T) * P := (Int.mul_assoc _ _ _).symm
        _ = (T * (r * r)) * P := by rw [Int.mul_comm (r * r) T]
        _ = T * ((r * r) * P) := Int.mul_assoc T (r * r) P
        _ = T * (r * (r * P)) := by rw [Int.mul_assoc r r P]
    have a2 : (-2 * r) * ((T + 1) * (r * P)) = -(2 * (T * (r * (r * P)))) - 2 * (r * (r * P)) := by
      rw [Int.add_mul, Int.one_mul, Int.mul_add]
      have u1 : (-2 * r) * (T * (r * P)) = -(2 * (T * (r * (r * P)))) := by
        have h : (-2 * r) * (T * (r * P)) = (-2) * (T * (r * (r * P))) := by
          calc (-2 * r) * (T * (r * P)) = (-2) * (r * (T * (r * P))) := Int.mul_assoc (-2) r _
            _ = (-2) * ((r * T) * (r * P)) := by rw [Int.mul_assoc r T (r * P)]
            _ = (-2) * ((T * r) * (r * P)) := by rw [Int.mul_comm r T]
            _ = (-2) * (T * (r * (r * P))) := by rw [Int.mul_assoc T r (r * P)]
        rw [h]; omega
      have u2 : (-2 * r) * (r * P) = -(2 * (r * (r * P))) := by
        have h : (-2 * r) * (r * P) = (-2) * (r * (r * P)) := Int.mul_assoc (-2) r (r * P)
        rw [h]; omega
      rw [u1, u2]; omega
    have a3 : 1 * ((T + 2) * (r * (r * P))) = T * (r * (r * P)) + 2 * (r * (r * P)) := by
      rw [Int.one_mul, Int.add_mul]
    rw [a1, a2, a3]; omega
  exact hmain (t : Int) (ipow r t)

/-! ## Section 3: Arbitrary-n Trace-Preserving Discrete Matrix-Generator Conservation -/

def sumFin : {n : Nat} → (Fin n → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

theorem sumFin_add {n : Nat} (f g : Fin n → Int) :
    sumFin (fun i => f i + g i) = sumFin f + sumFin g := by
  induction n with
  | zero => unfold sumFin; omega
  | succ n ih => unfold sumFin; dsimp only; rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]; omega

theorem sumFin_mul_left {n : Nat} (c : Int) (f : Fin n → Int) :
    sumFin (fun i => c * f i) = c * sumFin f := by
  induction n with
  | zero => unfold sumFin; exact (Int.mul_zero c).symm
  | succ n ih => unfold sumFin; rw [ih (fun i => f i.castSucc), Int.mul_add]

theorem sumFin_comm {m k : Nat} (M : Fin m → Fin k → Int) :
    sumFin (fun i => sumFin (fun j => M i j)) =
      sumFin (fun j => sumFin (fun i => M i j)) := by
  induction m with
  | zero =>
    have hz : ∀ {q : Nat}, sumFin (fun _ : Fin q => (0 : Int)) = 0 := by
      intro q; induction q with
      | zero => rfl
      | succ q ihq => unfold sumFin; dsimp only; rw [ihq]; omega
    change (0 : Int) = sumFin (fun _ : Fin k => (0 : Int))
    exact hz.symm
  | succ m ih =>
    change sumFin (fun i : Fin m => sumFin (fun j => M i.castSucc j)) +
           sumFin (fun j => M (Fin.last m) j) =
           sumFin (fun j => sumFin (fun i : Fin m => M i.castSucc j) + M (Fin.last m) j)
    rw [ih (fun i j => M i.castSucc j)]
    exact (sumFin_add _ _).symm

def matStep {n : Nat} (G : Fin n → Fin n → Int) (rho : Fin n → Int) : Fin n → Int :=
  fun i => sumFin (fun j => G i j * rho j)

def matIter {n : Nat} (G : Fin n → Fin n → Int) : Nat → (Fin n → Int) → (Fin n → Int)
  | 0, rho => rho
  | k + 1, rho => matStep G (matIter G k rho)

/-- Theorem 4 (Universal Arbitrary-n Trace-Preserving Discrete Generator Conservation):
    For EVERY state dimension n : Nat, ANY discrete evolution operator G : Fin n -> Fin n -> Int
    whose columns sum to 1 (sum_i G i j = 1 for all j), and ANY initial vector rho : Fin n -> Int:
      sum_i (G^k rho)_i = sum_j rho_j  for EVERY step k : Nat! -/
theorem trace_preserving_generator_conservation {n : Nat} (G : Fin n → Fin n → Int)
    (hcol : ∀ j : Fin n, sumFin (fun i : Fin n => G i j) = 1)
    (rho : Fin n → Int) (k : Nat) :
    sumFin (matIter G k rho) = sumFin rho := by
  have h1step : ∀ v : Fin n → Int, sumFin (matStep G v) = sumFin v := by
    intro v
    unfold matStep
    rw [sumFin_comm]
    congr 1; funext j
    have hmul : sumFin (fun i : Fin n => G i j * v j) = v j * sumFin (fun i : Fin n => G i j) := by
      rw [← sumFin_mul_left]
      congr 1; funext i; exact Int.mul_comm (G i j) (v j)
    rw [hmul, hcol j, Int.mul_one]
  induction k with
  | zero => rfl
  | succ k ih => unfold matIter; rw [h1step, ih]

end PolyMasterEqCore
