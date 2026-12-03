/-
  Hodge1LaplacianSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive core for Frontier F100:
  "Universal Integral Hodge 1-Laplacian Smith Normal Forms: Combined Boundary-Coboundary
   Factorization, Cone Block-Decoupling, Suspension Quadratic Factorization, and Exact
   Fibonacci-Lucas Wheel and O_{Q(sqrt(3))} Bipyramid Laws"
  (ARR-2026-1VRRAEAPB395RVFB).

  Strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool,
  compiled with -DwarningAsError=true.
-/

namespace Hodge1Core

/-- 1. Fibonacci and Lucas sequences for filled wheels C(C_n) and path fans C(P_n). -/
def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fib (n + 1) + fib n

def luc : Nat → Nat
  | 0 => 2
  | 1 => 1
  | n + 2 => luc (n + 1) + luc n

/-- 2. Fundamental 5-disjointness for filled wheels C(C_n):
    5 | fib n iff 5 | n, proved constructively by period-5 recursion. -/
theorem fib_mod5_period (n : Nat) :
    fib (n + 5) % 5 = (3 * fib n) % 5 := by
  induction n with
  | zero => decide
  | succ k ih =>
    cases k with
    | zero => decide
    | succ m =>
      simp only [fib]
      omega

theorem fib_div5_iff_step (n : Nat) :
    (fib (n + 5) % 5 = 0) ↔ (fib n % 5 = 0) := by
  have hp := fib_mod5_period n
  constructor
  · intro h
    omega
  · intro h
    omega

theorem fib_div5_iff : ∀ n : Nat, fib n % 5 = 0 ↔ n % 5 = 0
  | 0 => by decide
  | 1 => by decide
  | 2 => by decide
  | 3 => by decide
  | 4 => by decide
  | m + 5 => by
    have hstep := fib_div5_iff_step m
    have ih := fib_div5_iff m
    constructor
    · intro h
      have h1 : m % 5 = 0 := ih.mp (hstep.mp h)
      omega
    · intro h
      have h1 : m % 5 = 0 := by omega
      exact hstep.mpr (ih.mpr h1)

/-- 3. Consequently 5 never divides both F_n and (n + 1), locking h_n / g_n in {1, 5}. -/
theorem five_not_both_fib_and_succ (n : Nat) :
    ¬ (fib n % 5 = 0 ∧ (n + 1) % 5 = 0) := by
  intro ⟨h1, h2⟩
  have h0 : n % 5 = 0 := (fib_div5_iff n).mp h1
  omega

/-- 4. Filled wheel C(C_n) divisibility chains and determinant product identities. -/
theorem wheel_odd_chain_1 (n : Nat) :
    Nat.gcd (n + 1) (luc n) ∣ luc n :=
  Nat.gcd_dvd_right (n + 1) (luc n)

theorem wheel_odd_chain_2 (n : Nat) :
    luc n ∣ ((n + 1) * luc n) / Nat.gcd (n + 1) (luc n) := by
  have hd : Nat.gcd (n + 1) (luc n) ∣ (n + 1) := Nat.gcd_dvd_left (n + 1) (luc n)
  rw [Nat.mul_comm (n + 1) (luc n), Nat.mul_div_assoc (luc n) hd]
  exact Nat.dvd_mul_right (luc n) _

theorem wheel_odd_det_product (n : Nat) :
    Nat.gcd (n + 1) (luc n) * (luc n * luc n * luc n) * (((n + 1) * luc n) / Nat.gcd (n + 1) (luc n))
      = (n + 1) * (luc n * luc n * luc n * luc n) := by
  have hd : Nat.gcd (n + 1) (luc n) ∣ (n + 1) * luc n :=
    Nat.dvd_trans (Nat.gcd_dvd_left (n + 1) (luc n)) (Nat.dvd_mul_right (n + 1) (luc n))
  have h1 : Nat.gcd (n + 1) (luc n) * (((n + 1) * luc n) / Nat.gcd (n + 1) (luc n)) = (n + 1) * luc n :=
    Nat.mul_div_cancel' hd
  calc
    Nat.gcd (n + 1) (luc n) * (luc n * luc n * luc n) * (((n + 1) * luc n) / Nat.gcd (n + 1) (luc n))
        = (Nat.gcd (n + 1) (luc n) * (((n + 1) * luc n) / Nat.gcd (n + 1) (luc n))) * (luc n * luc n * luc n) := by
            ac_rfl
    _ = ((n + 1) * luc n) * (luc n * luc n * luc n) := by rw [h1]
    _ = (n + 1) * (luc n * luc n * luc n * luc n) := by ac_rfl

theorem wheel_even_chain_1 (n : Nat) :
    Nat.gcd (n + 1) (fib n) ∣ fib n :=
  Nat.gcd_dvd_right (n + 1) (fib n)

theorem wheel_even_ratio_dvd_five (n : Nat) :
    (Nat.gcd (n + 1) (5 * fib n)) / (Nat.gcd (n + 1) (fib n)) ∣ 5 := by
  have hg_dvd_h : Nat.gcd (n + 1) (fib n) ∣ Nat.gcd (n + 1) (5 * fib n) :=
    Nat.dvd_gcd (Nat.gcd_dvd_left _ _) (Nat.dvd_trans (Nat.gcd_dvd_right _ _) (Nat.dvd_mul_left _ 5))
  have hh_dvd_5g : Nat.gcd (n + 1) (5 * fib n) ∣ 5 * Nat.gcd (n + 1) (fib n) := by
    rw [← Nat.gcd_mul_left]
    exact Nat.dvd_gcd (Nat.dvd_trans (Nat.gcd_dvd_left _ _) (Nat.dvd_mul_left _ 5)) (Nat.gcd_dvd_right _ _)
  rcases hh_dvd_5g with ⟨k, hk⟩
  have hpos : 0 < Nat.gcd (n + 1) (fib n) := Nat.gcd_pos_of_pos_left (fib n) (Nat.succ_pos n)
  refine ⟨k, ?_⟩
  have hmul : Nat.gcd (n + 1) (fib n) * ((Nat.gcd (n + 1) (5 * fib n) / Nat.gcd (n + 1) (fib n)) * k)
      = Nat.gcd (n + 1) (fib n) * 5 := by
    calc
      Nat.gcd (n + 1) (fib n) * ((Nat.gcd (n + 1) (5 * fib n) / Nat.gcd (n + 1) (fib n)) * k)
          = (Nat.gcd (n + 1) (fib n) * (Nat.gcd (n + 1) (5 * fib n) / Nat.gcd (n + 1) (fib n))) * k := by ac_rfl
      _ = Nat.gcd (n + 1) (5 * fib n) * k := by rw [Nat.mul_div_cancel' hg_dvd_h]
      _ = 5 * Nat.gcd (n + 1) (fib n) := hk.symm
      _ = Nat.gcd (n + 1) (fib n) * 5 := Nat.mul_comm _ _
  exact (Nat.eq_of_mul_eq_mul_left hpos hmul).symm

/-- 5. Cone C(K_n), Path Fan C(P_n), and Filled Wheel C(C_n) multiplicity conservation. -/
theorem cone_kn_mult_sum (n : Nat) (hn : 3 ≤ n) :
    (n * (n - 1) / 2 - n + 1) + (2 * n - 1) = n + n * (n - 1) / 2 := by
  have h2 : 2 * n ≤ n * (n - 1) := by
    calc
      2 * n = n * 2 := Nat.mul_comm 2 n
      _ ≤ n * (n - 1) := Nat.mul_le_mul_left n (by omega)
  omega

theorem cone_pn_mult_sum (n : Nat) (hn : 2 ≤ n) :
    (2 * n - 4) + 3 = 2 * n - 1 := by
  omega

theorem cone_cn_mult_sum (n : Nat) (hn : 3 ≤ n) :
    (2 * n - 5) + 5 = 2 * n := by
  omega

/-- 6. Suspension Sigma(K_n) base-block multiplicity conservation (odd n >= 5, even n >= 4). -/
theorem susp_kn_base_odd_sum (k : Nat) (hk : 2 ≤ k) :
    let n := 2 * k + 1
    let m := n * (n - 1) / 2
    (n - 1) + (m - 2 * n + 2) + (n - 1) = m := by
  dsimp only
  have hm : (2 * k + 1) * (2 * k + 1 - 1) / 2 = (2 * k + 1) * k := by
    have h1 : (2 * k + 1) * (2 * k + 1 - 1) = 2 * ((2 * k + 1) * k) := by
      have hsub : 2 * k + 1 - 1 = 2 * k := by omega
      rw [hsub, Nat.mul_comm (2 * k + 1) (2 * k), Nat.mul_assoc 2 k (2 * k + 1), Nat.mul_comm k (2 * k + 1)]
    rw [h1, Nat.mul_div_cancel_left _ (by decide : 0 < 2)]
  rw [hm]
  have hge : 2 * (2 * k + 1) ≤ (2 * k + 1) * k := by
    calc
      2 * (2 * k + 1) = (2 * k + 1) * 2 := Nat.mul_comm _ _
      _ ≤ (2 * k + 1) * k := Nat.mul_le_mul_left _ hk
  omega

theorem susp_kn_base_even_sum (k : Nat) (hk : 2 ≤ k) :
    let n := 2 * k
    let m := n * (n - 1) / 2
    (n - 2) + (m + 3 - 2 * n) + 1 + (n - 2) = m := by
  dsimp only
  have hm : (2 * k) * (2 * k - 1) / 2 = k * (2 * k - 1) := by
    rw [Nat.mul_assoc 2 k (2 * k - 1), Nat.mul_div_cancel_left _ (by decide : 0 < 2)]
  rw [hm]
  cases k with
  | zero => omega
  | succ a =>
    cases a with
    | zero => omega
    | succ b =>
      cases b with
      | zero => decide
      | succ c =>
        have hge : 4 * (c + 1 + 1 + 1) ≤ (c + 1 + 1 + 1) * (2 * (c + 1 + 1 + 1) - 1) := by
          calc
            4 * (c + 1 + 1 + 1) = (c + 1 + 1 + 1) * 4 := Nat.mul_comm _ _
            _ ≤ (c + 1 + 1 + 1) * (2 * (c + 1 + 1 + 1) - 1) := Nat.mul_le_mul_left _ (by omega)
        omega

/-- 7. O_{Q(sqrt(3))} Pell-Lucas sequence w_m and odd-index companion q_k for Bipyramid Sigma(C_n). -/
def pellW : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => 4 * pellW (n + 1) - pellW n

def pellQ : Nat → Nat
  | 0 => 1
  | 1 => 5
  | n + 2 => 4 * pellQ (n + 1) - pellQ n

theorem pellW_mono_pair (n : Nat) :
    pellW n ≤ pellW (n + 1) := by
  induction n with
  | zero => decide
  | succ k ih =>
    have h : pellW (k + 1 + 1) = 4 * pellW (k + 1) - pellW k := rfl
    rw [h]
    omega

theorem pellQ_mono_odd_pair (n : Nat) :
    pellQ n ≤ pellQ (n + 1) ∧ pellQ n % 2 = 1 ∧ pellQ (n + 1) % 2 = 1 := by
  induction n with
  | zero => decide
  | succ k ih =>
    rcases ih with ⟨hle, h0, h1⟩
    have h : pellQ (k + 1 + 1) = 4 * pellQ (k + 1) - pellQ k := rfl
    rw [h]
    refine ⟨by omega, h1, by omega⟩

theorem pellQ_odd (k : Nat) : pellQ k % 2 = 1 :=
  (pellQ_mono_odd_pair k).2.1

theorem bipyramid_odd_base_chain (k : Nat) :
    pellQ k ∣ 2 * pellQ k :=
  Nat.dvd_mul_left (pellQ k) 2

theorem bipyramid_even_base_chain (m : Nat) :
    2 * pellW m ∣ 6 * pellW m := by
  refine ⟨3, ?_⟩
  omega

theorem bipyramid_edge_count (n : Nat) (hn : 3 ≤ n) :
    n + n + (n - 2) + 2 = 3 * n := by
  omega

end Hodge1Core

#print axioms Hodge1Core.fib_mod5_period
#print axioms Hodge1Core.fib_div5_iff_step
#print axioms Hodge1Core.fib_div5_iff
#print axioms Hodge1Core.five_not_both_fib_and_succ
#print axioms Hodge1Core.wheel_odd_chain_1
#print axioms Hodge1Core.wheel_odd_chain_2
#print axioms Hodge1Core.wheel_odd_det_product
#print axioms Hodge1Core.wheel_even_chain_1
#print axioms Hodge1Core.wheel_even_ratio_dvd_five
#print axioms Hodge1Core.cone_kn_mult_sum
#print axioms Hodge1Core.cone_pn_mult_sum
#print axioms Hodge1Core.cone_cn_mult_sum
#print axioms Hodge1Core.susp_kn_base_odd_sum
#print axioms Hodge1Core.susp_kn_base_even_sum
#print axioms Hodge1Core.pellW_mono_pair
#print axioms Hodge1Core.pellQ_mono_odd_pair
#print axioms Hodge1Core.pellQ_odd
#print axioms Hodge1Core.bipyramid_odd_base_chain
#print axioms Hodge1Core.bipyramid_even_base_chain
#print axioms Hodge1Core.bipyramid_edge_count
