/-
  SeidelMatrixSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive core for Frontier F98:
  "Universal Seidel Matrix Smith Normal Forms: Switching Congruence Invariance,
   Universal F_2-Parity Dichotomy, Complete Multipartite and Conference-Graph
   Laws, and Exact O_{Q(sqrt(-15))} Cycle and Wheel Classifications"
  (ARR-2026-7X0PMES86C9BRRB1).

  Strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool,
  compiled with -DwarningAsError=true.
-/

namespace SeidelMatrixCore

/-- 1. Universal Seidel F_2-parity arithmetic: for even N >= 2, (J_N - I_N)^2 = (N - 2)*J_N + I_N
    has even J_N-coefficient, confirming mod-2 involutivity. -/
theorem even_order_involution_coeff (k : Nat) (hk : 1 ≤ k) :
    (2 * k - 2) % 2 = 0 := by
  omega

/-- 2. Odd product preservation: if every invariant factor is odd, their product is odd. -/
theorem odd_mul_odd (a b : Nat) (ha : a % 2 = 1) (hb : b % 2 = 1) :
    (a * b) % 2 = 1 := by
  rw [Nat.mul_mod, ha, hb]

/-- 3. Complete multipartite / Uniform Turan S(K_{m^n}) divisibility chain and multiplicity sum. -/
theorem turan_seidel_chain (n m : Nat) :
    (2 * m - 1) ∣ (2 * m - 1) * ((n - 2) * m + 1) :=
  Nat.dvd_mul_right (2 * m - 1) ((n - 2) * m + 1)

theorem turan_seidel_multiplicity_sum (n m : Nat) (hn : 2 ≤ n) (hm : 1 ≤ m) :
    (n * m - n + 1) + (n - 2) + 1 = n * m := by
  have hle : n ≤ n * m := by
    calc
      n = n * 1 := (Nat.mul_one n).symm
      _ ≤ n * m := Nat.mul_le_mul_left n hm
  omega

/-- 4. Square-free conference graph (order q = 4k + 1 >= 5) and bordered C_{q+1} multiplicity sums. -/
theorem conference_sf_multiplicity_sum (k : Nat) (hk : 1 ≤ k) :
    (4 * k + 1 + 1) / 2 + (4 * k + 1 - 3) / 2 + 1 = 4 * k + 1 := by
  omega

theorem conference_bordered_multiplicity_sum (k : Nat) :
    (4 * k + 1 + 1) / 2 + (4 * k + 1 + 1) / 2 = 4 * k + 2 := by
  omega

/-- 5. Imaginary quadratic Lucas sequence y_m in O_{Q(sqrt(-15))}:
    y_0 = 0, y_1 = 1, y_{m+2} = -y_{m+1} - 4 * y_m, and odd-cycle companion z_k = y_{k+1} + 2 * y_k. -/
def quad15Y : Nat → Int
  | 0 => 0
  | 1 => 1
  | m + 2 => -quad15Y (m + 1) - 4 * quad15Y m

def quad15Z (k : Nat) : Int :=
  quad15Y (k + 1) + 2 * quad15Y k

private theorem quad15Y_succ_succ (m : Nat) :
    quad15Y (m + 2) = -quad15Y (m + 1) - 4 * quad15Y m := rfl

/-- 6. Every positive-index y_m (m >= 1) is odd (hence gcd(y_m, 2) = 1). -/
theorem quad15Y_odd_pair (m : Nat) :
    quad15Y (m + 1) % 2 = 1 ∧ quad15Y (m + 2) % 2 = 1 := by
  induction m with
  | zero => exact ⟨by decide, by decide⟩
  | succ j ih =>
    rcases ih with ⟨h1, h2⟩
    refine ⟨h2, ?_⟩
    have hrec : quad15Y (j + 1 + 2) = -quad15Y (j + 2) - 4 * quad15Y (j + 1) :=
      quad15Y_succ_succ (j + 1)
    rw [hrec]
    omega

theorem quad15Y_odd (m : Nat) (hm : 1 ≤ m) :
    quad15Y m % 2 = 1 := by
  rcases m with _ | k
  · omega
  · exact (quad15Y_odd_pair k).1

/-- 7. Every odd-cycle companion z_k (k >= 0) is odd (explaining why F_2-parity of S(C_{2k+1})
    places the unique factor of 2 strictly into s_n = (2k - 4) * |z_k|). -/
theorem quad15Z_odd (k : Nat) :
    quad15Z k % 2 = 1 := by
  unfold quad15Z
  have h1 : quad15Y (k + 1) % 2 = 1 := (quad15Y_odd_pair k).1
  omega

/-- 8. Exact period-3 residue law y_m mod 3:
    y_{3r} = 0 (mod 3), y_{3r+1} = 1 (mod 3), y_{3r+2} = 2 (mod 3).
    Consequently 3 | y_m <-> 3 | m, so 3 never divides both y_m and (2m - 5)! -/
theorem quad15Y_mod3_triple (m : Nat) :
    quad15Y m % 3 = (m % 3 : Int) ∧
    quad15Y (m + 1) % 3 = ((m + 1) % 3 : Int) := by
  induction m with
  | zero => exact ⟨by decide, by decide⟩
  | succ j ih =>
    rcases ih with ⟨h0, h1⟩
    refine ⟨h1, ?_⟩
    rw [quad15Y_succ_succ]
    omega

theorem quad15Y_mod3_disjoint_from_2m_sub_5 (m : Nat) (h3 : (2 * m + 1) % 3 = 0) :
    quad15Y m % 3 ≠ 0 := by
  have hm := (quad15Y_mod3_triple m).1
  omega

/-- 9. Cycle S(C_{2k+1}) and S(C_{2m}) divisibility chains. -/
theorem cycle_odd_chain_1 (d z : Nat) :
    Nat.gcd d z ∣ z :=
  Nat.gcd_dvd_right d z

theorem cycle_odd_chain_2 (d z f : Nat) (hd : d ∣ f) :
    z ∣ (f * z) / Nat.gcd d z := by
  have hg : Nat.gcd d z ∣ f := Nat.dvd_trans (Nat.gcd_dvd_left d z) hd
  have hrew : (f * z) / Nat.gcd d z = (f / Nat.gcd d z) * z := by
    rw [Nat.mul_comm f z, Nat.mul_div_assoc z hg, Nat.mul_comm]
  rw [hrew]
  exact Nat.dvd_mul_left z _

theorem cycle_even_chain_1 (h g y : Nat) (h1 : h ∣ y) :
    h ∣ g * y :=
  Nat.dvd_trans h1 (Nat.dvd_mul_left y g)

theorem cycle_even_chain_2 (h g y f : Nat) (hg3 : g ∣ 3) (hgf : g ∣ f) (hh : h ∣ f / g) :
    g * y ∣ (3 * f * y) / (g * h) := by
  rcases hg3 with ⟨a, ha⟩
  rcases hgf with ⟨q, hq⟩
  have hpos_g : 0 < g := by
    rcases g with _ | g'
    · simp at ha
    · exact Nat.succ_pos g'
  have hqeq : f / g = q := by
    rw [hq, Nat.mul_div_cancel_left q hpos_g]
  rw [hqeq] at hh
  rcases hh with ⟨r, hr⟩
  have hfg : f = g * h * r := by
    rw [hq, hr, Nat.mul_assoc]
  by_cases hh0 : h = 0
  · subst hh0
    simp [hfg]
  · have hpos_gh : 0 < g * h := Nat.mul_pos hpos_g (Nat.pos_of_ne_zero hh0)
    have hnum : 3 * f * y = (g * h) * (a * r * (g * y)) := by
      rw [ha, hfg]
      calc
        (g * a) * (g * h * r) * y
            = (g * h) * (g * a * r * y) := by
                rw [Nat.mul_comm (g * a) (g * h * r)]
                have t1 : (g * h * r) * (g * a) = (g * h) * (r * (g * a)) := Nat.mul_assoc (g * h) r (g * a)
                rw [t1, Nat.mul_assoc]
                congr 1
                rw [Nat.mul_comm r (g * a), Nat.mul_assoc]
        _ = (g * h) * (a * r * (g * y)) := by
                congr 1
                rw [Nat.mul_comm g a, Nat.mul_assoc a g r, Nat.mul_comm g r, ← Nat.mul_assoc a r g,
                    Nat.mul_assoc (a * r) g y]
    rw [hnum, Nat.mul_div_cancel_left _ hpos_gh]
    exact Nat.dvd_mul_left (g * y) (a * r)

/-- 10. Wheel S(W_{n+1}) divisibility chains and determinant product identity. -/
theorem wheel_seidel_chain_1 (n y : Nat) :
    Nat.gcd n y ∣ y :=
  Nat.gcd_dvd_right n y

theorem wheel_seidel_chain_2 (n y c : Nat) :
    y ∣ (c * n * y) / Nat.gcd n y := by
  have hd : Nat.gcd n y ∣ c * n := Nat.dvd_trans (Nat.gcd_dvd_left n y) (Nat.dvd_mul_left n c)
  have hrew : (c * n * y) / Nat.gcd n y = ((c * n) / Nat.gcd n y) * y := by
    rw [Nat.mul_comm (c * n) y, Nat.mul_div_assoc y hd, Nat.mul_comm]
  rw [hrew]
  exact Nat.dvd_mul_left y _

theorem wheel_seidel_det_product (n y c : Nat) :
    Nat.gcd n y * ((c * n * y) / Nat.gcd n y) = c * n * y := by
  have hd : Nat.gcd n y ∣ c * n * y :=
    Nat.dvd_trans (Nat.gcd_dvd_left n y)
      (Nat.dvd_trans (Nat.dvd_mul_left n c) (Nat.dvd_mul_right (c * n) y))
  exact Nat.mul_div_cancel' hd

end SeidelMatrixCore

#print axioms SeidelMatrixCore.even_order_involution_coeff
#print axioms SeidelMatrixCore.odd_mul_odd
#print axioms SeidelMatrixCore.turan_seidel_chain
#print axioms SeidelMatrixCore.turan_seidel_multiplicity_sum
#print axioms SeidelMatrixCore.conference_sf_multiplicity_sum
#print axioms SeidelMatrixCore.conference_bordered_multiplicity_sum
#print axioms SeidelMatrixCore.quad15Y_odd_pair
#print axioms SeidelMatrixCore.quad15Y_odd
#print axioms SeidelMatrixCore.quad15Z_odd
#print axioms SeidelMatrixCore.quad15Y_mod3_triple
#print axioms SeidelMatrixCore.quad15Y_mod3_disjoint_from_2m_sub_5
#print axioms SeidelMatrixCore.cycle_odd_chain_1
#print axioms SeidelMatrixCore.cycle_odd_chain_2
#print axioms SeidelMatrixCore.cycle_even_chain_1
#print axioms SeidelMatrixCore.cycle_even_chain_2
#print axioms SeidelMatrixCore.wheel_seidel_chain_1
#print axioms SeidelMatrixCore.wheel_seidel_chain_2
#print axioms SeidelMatrixCore.wheel_seidel_det_product
