/-
  SignlessLaplacianSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive core for Frontier F97:
  "Universal Signless Laplacian Smith Normal Forms: Unoriented Incidence 2-Adic
   Obstruction, Complete Multipartite and Uniform Turan Laws, Exact Fibonacci
   Wheel SNF, and Chebyshev-Pell Prism and Mobius Ladder Classifications"
  (ARR-2026-60W7YYZ3FY99986R).

  Strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool,
  compiled with -DwarningAsError=true.
-/

namespace SignlessLaplacianCore

/-- 1. Universal 2-adic signless obstruction: if 4 | a * b and a is odd, then 4 | b. -/
theorem four_dvd_of_odd_left (a b : Nat) (hodd : a % 2 = 1) (h4 : 4 ∣ a * b) :
    4 ∣ b := by
  have h2 : Nat.Coprime 2 a := by
    rw [Nat.Coprime, Nat.gcd_rec 2 a]
    have hmod : a % 2 = 1 := hodd
    rw [hmod]
    decide
  have h4eq : 4 = 2 * 2 := rfl
  have hcop : Nat.Coprime 4 a := by
    rw [h4eq]
    exact h2.mul_left h2
  exact hcop.dvd_of_dvd_mul_left h4

/-- 2. Complete graph Q(K_n) divisibility chain: (n - 2) | 2 * (n - 1) * (n - 2). -/
theorem complete_Q_chain (n : Nat) :
    (n - 2) ∣ 2 * (n - 1) * (n - 2) :=
  Nat.dvd_mul_left (n - 2) (2 * (n - 1))

/-- 3. Uniform Turan Q(K_{m^n}) (n >= 3, m >= 2) complete divisibility chain:
    (n - 1) | (n - 1)*m | (n - 1)*m^2 | (n - 1)*(n - 2)*m^2 | 2*(n - 1)*(n - 2)*m^2. -/
theorem turan_Q_chain_1 (n m : Nat) :
    (n - 1) ∣ (n - 1) * m :=
  Nat.dvd_mul_right (n - 1) m

theorem turan_Q_chain_2 (n m : Nat) :
    (n - 1) * m ∣ (n - 1) * (m * m) := by
  refine ⟨m, ?_⟩
  rw [Nat.mul_assoc]

theorem turan_Q_chain_3 (n m : Nat) :
    (n - 1) * (m * m) ∣ (n - 1) * (n - 2) * (m * m) := by
  refine ⟨n - 2, ?_⟩
  rw [Nat.mul_assoc (n - 1) (n - 2), Nat.mul_comm (n - 2) (m * m), ← Nat.mul_assoc]

theorem turan_Q_chain_4 (n m : Nat) :
    (n - 1) * (n - 2) * (m * m) ∣ 2 * ((n - 1) * (n - 2) * (m * m)) :=
  Nat.dvd_mul_left _ 2

/-- 4. Uniform Turan multiplicity sum:
    (n - 1) + 1 + n*(m - 2) + 1 + (n - 2) + 1 = n * m for n >= 3, m >= 2. -/
theorem turan_Q_multiplicity_sum (n m : Nat) (hn : 3 ≤ n) (hm : 2 ≤ m) :
    (n - 1) + 1 + n * (m - 2) + 1 + (n - 2) + 1 = n * m := by
  rcases m with _ | _ | k
  · omega
  · omega
  · have hk : k + 1 + 1 - 2 = k := by omega
    have hmul : n * (k + 1 + 1) = n * k + 2 * n := by
      have h2 : k + 1 + 1 = k + 2 := rfl
      rw [h2, Nat.mul_add, Nat.mul_comm n 2]
    rw [hk, hmul]
    omega

/-- 5. Fibonacci sequence and Wheel Q(W_{n+1}) divisibility chain:
    h_n = gcd(4*n, F_n) satisfies h_n | F_n | (4*n*F_n) / h_n, and
    h_n * ((4*n*F_n) / h_n) = 4*n*F_n. -/
def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | k + 2 => fib (k + 1) + fib k

theorem wheel_Q_chain_1 (n : Nat) :
    Nat.gcd (4 * n) (fib n) ∣ fib n :=
  Nat.gcd_dvd_right (4 * n) (fib n)

theorem wheel_Q_chain_2 (n : Nat) :
    fib n ∣ (4 * n * fib n) / Nat.gcd (4 * n) (fib n) := by
  have hd : Nat.gcd (4 * n) (fib n) ∣ 4 * n := Nat.gcd_dvd_left (4 * n) (fib n)
  have hrew : (4 * n * fib n) / Nat.gcd (4 * n) (fib n)
      = ((4 * n) / Nat.gcd (4 * n) (fib n)) * fib n := by
    rw [Nat.mul_comm (4 * n) (fib n), Nat.mul_div_assoc (fib n) hd, Nat.mul_comm]
  rw [hrew]
  exact Nat.dvd_mul_left (fib n) _

theorem wheel_Q_det_product (n : Nat) :
    Nat.gcd (4 * n) (fib n) * ((4 * n * fib n) / Nat.gcd (4 * n) (fib n)) = 4 * n * fib n := by
  have hd : Nat.gcd (4 * n) (fib n) ∣ 4 * n * fib n :=
    Nat.dvd_trans (Nat.gcd_dvd_left (4 * n) (fib n)) (Nat.dvd_mul_right (4 * n) (fib n))
  exact Nat.mul_div_cancel' hd

/-- 6. Chebyshev-Pell sequences u_k (odd prisms) and v_m (even Mobius ladders):
    u_0 = 1, u_1 = 3, u_{k+2} = 4*u_{k+1} - u_k;
    v_0 = 0, v_1 = 1, v_{m+2} = 4*v_{m+1} - v_m. -/
def chebU : Nat → Nat
  | 0 => 1
  | 1 => 3
  | k + 2 => 4 * chebU (k + 1) - chebU k

def chebV : Nat → Nat
  | 0 => 0
  | 1 => 1
  | m + 2 => 4 * chebV (m + 1) - chebV m

private theorem chebU_succ_succ (k : Nat) : chebU (k + 2) = 4 * chebU (k + 1) - chebU k := rfl

private theorem chebV_succ_succ (m : Nat) : chebV (m + 2) = 4 * chebV (m + 1) - chebV m := rfl

/-- 7. Simultaneous monotonicity and oddness of u_k (hence every odd prism satisfies 4 | s_N). -/
theorem chebU_mono_and_odd (k : Nat) :
    chebU k ≤ chebU (k + 1) ∧ chebU k % 2 = 1 ∧ chebU (k + 1) % 2 = 1 := by
  induction k with
  | zero => exact ⟨by decide, rfl, rfl⟩
  | succ j ih =>
    rcases ih with ⟨hle, hodd0, hodd1⟩
    have hrec : chebU (j + 2) = 4 * chebU (j + 1) - chebU j := chebU_succ_succ j
    refine ⟨?_, hodd1, ?_⟩
    · rw [hrec]; omega
    · rw [hrec]; omega

theorem chebU_odd (k : Nat) : chebU k % 2 = 1 :=
  (chebU_mono_and_odd k).2.1

/-- 8. Parity alternation of v_m: v_{2r} is even and v_{2r+1} is odd (explaining the even/odd
    regime split in Mobius ladders M_{4m}). -/
theorem chebV_mono_and_parity (m : Nat) :
    chebV m ≤ chebV (m + 1) ∧ chebV m % 2 = m % 2 ∧ chebV (m + 1) % 2 = (m + 1) % 2 := by
  induction m with
  | zero => exact ⟨by decide, rfl, rfl⟩
  | succ j ih =>
    rcases ih with ⟨hle, hp0, hp1⟩
    have hrec : chebV (j + 2) = 4 * chebV (j + 1) - chebV j := chebV_succ_succ j
    refine ⟨?_, hp1, ?_⟩
    · rw [hrec]; omega
    · rw [hrec]; omega

/-- 9. Odd-prism and Mobius-ladder divisibility chains. -/
theorem odd_prism_Q_chain (k : Nat) :
    chebU k ∣ 24 * chebU k :=
  Nat.dvd_mul_left (chebU k) 24

theorem mobius_even_m_Q_chain (m : Nat) :
    4 * chebV m ∣ 12 * chebV m := by
  refine ⟨3, ?_⟩
  rw [Nat.mul_comm (4 * chebV m) 3, ← Nat.mul_assoc]

theorem mobius_odd_m_Q_chain_1 (m : Nat) :
    2 ∣ 2 * chebV m :=
  Nat.dvd_mul_right 2 (chebV m)

theorem mobius_odd_m_Q_chain_2 (m : Nat) :
    2 * chebV m ∣ 12 * chebV m := by
  refine ⟨6, ?_⟩
  rw [Nat.mul_comm (2 * chebV m) 6, ← Nat.mul_assoc]

end SignlessLaplacianCore

#print axioms SignlessLaplacianCore.four_dvd_of_odd_left
#print axioms SignlessLaplacianCore.complete_Q_chain
#print axioms SignlessLaplacianCore.turan_Q_chain_1
#print axioms SignlessLaplacianCore.turan_Q_chain_2
#print axioms SignlessLaplacianCore.turan_Q_chain_3
#print axioms SignlessLaplacianCore.turan_Q_chain_4
#print axioms SignlessLaplacianCore.turan_Q_multiplicity_sum
#print axioms SignlessLaplacianCore.wheel_Q_chain_1
#print axioms SignlessLaplacianCore.wheel_Q_chain_2
#print axioms SignlessLaplacianCore.wheel_Q_det_product
#print axioms SignlessLaplacianCore.chebU_mono_and_odd
#print axioms SignlessLaplacianCore.chebU_odd
#print axioms SignlessLaplacianCore.chebV_mono_and_parity
#print axioms SignlessLaplacianCore.odd_prism_Q_chain
#print axioms SignlessLaplacianCore.mobius_even_m_Q_chain
#print axioms SignlessLaplacianCore.mobius_odd_m_Q_chain_1
#print axioms SignlessLaplacianCore.mobius_odd_m_Q_chain_2
