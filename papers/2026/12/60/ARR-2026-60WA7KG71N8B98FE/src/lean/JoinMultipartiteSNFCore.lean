/-
  JoinMultipartiteSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive Nat-arithmetic core for
  Frontier F110 (ARR-2026-60WA7KG71N8B98FE): Universal Integral Smith Normal
  Forms of Graph Joins, Complete Multipartite Graphs, Generalized Wheels, and
  Lexicographic Products via Augmented Unimodular Congruence.

  Honest scope: certifies 20 scalar natural-number dimension, multiplicity,
  divisibility, resonance-classification, and determinant-product invariants
  entering Theorems 2.1, 3.1, 4.1, and 5.1. Full matrix congruences and local
  Z_(p) SNF reductions are proved analytically in paper.tex and checked in
  zero-float exact Python (verify_f110_join_multipartite.py).
-/

namespace JoinMultipartiteSNFCore

/-- 1. Theorem 2.1(ii): 2-cone order matches 2 unit pivots plus m base factors. -/
theorem two_cone_dim (m : Nat) : 2 + m = m + 2 := by
  omega

/-- 2. Theorem 3.1(i): Augmented dimension balance k + (N - 2*t - r1) + (t + 1) = N + 1. -/
theorem multipartite_aug_dim (N k r1 t : Nat) (hk : k = r1 + t) (hN : N ≥ r1 + 2 * t) :
    k + (N - 2 * t - r1) + (t + 1) = N + 1 := by
  omega

/-- 3. Theorem 3.1(ii), Case A (r2 >= 1, odd kappa): factor count equals N. -/
theorem multipartite_caseA_odd_count (N k r1 r2 s : Nat)
    (hk : k = r1 + r2 + s) (hr2 : r2 ≥ 1) (hN : N ≥ r1 + 2 * (r2 + s)) :
    k + (N - 2 * (r2 + s) - r1) + (s + 1) + (r2 - 1) = N := by
  omega

/-- 4. Theorem 3.1(ii), Case A (r2 >= 1, even kappa): factor count equals N. -/
theorem multipartite_caseA_even_count (N k r1 r2 s : Nat)
    (hk : k = r1 + r2 + s) (hr2 : r2 ≥ 1) (hN : N ≥ r1 + 2 * (r2 + s)) :
    (k - 1) + (N - 2 * (r2 + s) - r1 + 2) + s + (r2 - 1) = N := by
  omega

/-- 5. Theorem 3.1(ii), Case B (r2 = 0, odd kappa): factor count equals N for s >= 1. -/
theorem multipartite_caseB_odd_count (N k r1 s : Nat)
    (hk : k = r1 + s) (hs : s ≥ 1) (hN : N ≥ r1 + 2 * s) :
    k + (N - 2 * s - r1) + (s - 1) + 1 = N := by
  omega

/-- 6. Theorem 3.1(ii), Case B (r2 = 0, even kappa, s >= 2): factor count equals N. -/
theorem multipartite_caseB_even_count (N k r1 s : Nat)
    (hk : k = r1 + s) (hs : s ≥ 2) (hN : N ≥ r1 + 2 * s) :
    (k - 1) + (N - 2 * s - r1 + 2) + (s - 2) + 1 = N := by
  omega

/-- 7. Theorem 3.1(ii), Case B (r2 = 0, even kappa, s = 1): factor count equals N. -/
theorem multipartite_caseB_even_s1_count (N k r1 : Nat)
    (hk : k = r1 + 1) (hN : N ≥ r1 + 2) :
    (k - 1) + (N - 2 - r1 + 1) + 1 = N := by
  omega

/-- 8. Theorem 3.1(ii): Even-kappa determinant term W is even when kappa = 2*q. -/
theorem even_kappa_W_even (q P Q : Nat) :
    2 ∣ (2 * q * P + 2 * Q) := by
  exact ⟨q * P + Q, by rw [Nat.mul_add, Nat.mul_assoc]⟩

/-- 9. Theorem 3.1(ii): Uniform multipartite K_{m,...,m} (k parts, m >= 3) factor-count check. -/
theorem uniform_multipartite_count (k m : Nat) (hm : m ≥ 3) :
    k * m = k + k * (m - 2) + k := by
  cases m with
  | zero => omega
  | succ m1 =>
    cases m1 with
    | zero => omega
    | succ m2 =>
      have hsub : m2 + 1 + 1 - 2 = m2 := by omega
      rw [hsub, Nat.mul_succ, Nat.mul_succ]
      omega

/-- 10. Theorem 4.1(i): Generalized wheel K_a v C_m (odd m) order balance. -/
theorem gen_wheel_odd_count (a m : Nat) (ha : a ≥ 1) (hm : m ≥ 3) :
    (a + m - 1) + 1 = a + m := by
  omega

/-- 11. Theorem 4.1(ii): Generalized wheel K_a v C_{2s} (even m = 2s) order balance. -/
theorem gen_wheel_even_count (a s : Nat) (ha : a ≥ 1) (hs : s ≥ 2) :
    (a + 2 * s - 3) + 1 + 1 + 1 = a + 2 * s := by
  omega

/-- 12. Theorem 4.1(ii): Divisibility g = gcd(s, a-1) divides (a-2)*s for a >= 2. -/
theorem gen_wheel_gcd_dvd_term1 (a s : Nat) :
    Nat.gcd s (a - 1) ∣ (a - 2) * s := by
  exact Nat.dvd_trans (Nat.gcd_dvd_left s (a - 1)) (Nat.dvd_mul_left s (a - 2))

/-- 13. Theorem 4.1(ii): Divisibility g = gcd(s, a-1) divides 2*(a-1). -/
theorem gen_wheel_gcd_dvd_term2 (a s : Nat) :
    Nat.gcd s (a - 1) ∣ 2 * (a - 1) := by
  exact Nat.dvd_trans (Nat.gcd_dvd_right s (a - 1)) (Nat.dvd_mul_left (a - 1) 2)

/-- 14. Theorem 4.1(ii): Complete Diophantine classification of nullity-2 even wheels:
    (a - 2) * s = 2 * (a - 1) with a >= 1, s >= 2 holds iff (a, s) = (3, 4) or (4, 3). -/
theorem gen_wheel_even_nullity2_iff (a s : Nat) (ha : a ≥ 1) (hs : s ≥ 2) :
    (a ≥ 2 ∧ (a - 2) * s = 2 * (a - 1)) ↔ ((a = 3 ∧ s = 4) ∨ (a = 4 ∧ s = 3)) := by
  constructor
  · rintro ⟨ha2, heq⟩
    have hfac : (a - 2) * (s - 2) = 2 := by
      have hs2 : s = (s - 2) + 2 := by omega
      rw [hs2, Nat.mul_add] at heq
      omega
    have ha_le : a - 2 ≤ 2 := by
      cases hs_eq : s - 2 with
      | zero => rw [hs_eq, Nat.mul_zero] at hfac; omega
      | succ t =>
        have : a - 2 ≤ (a - 2) * (t + 1) := Nat.le_mul_of_pos_right (a - 2) (by omega)
        rw [← hs_eq, hfac] at this
        exact this
    have ha_pos : a - 2 ≥ 1 := by
      cases ha_eq : a - 2 with
      | zero => rw [ha_eq, Nat.zero_mul] at hfac; omega
      | succ _ => omega
    have hcases : a = 3 ∨ a = 4 := by omega
    rcases hcases with rfl | rfl
    · left; exact ⟨rfl, by omega⟩
    · right; exact ⟨rfl, by omega⟩
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · exact ⟨by omega, by decide⟩
    · exact ⟨by omega, by decide⟩

/-- 15. Theorem 4.1(i): Complete Diophantine classification of singular odd wheels:
    (a - 2) * (2*r + 1) = 4 * (a - 1) for a >= 2, r >= 1 holds iff (a, r) = (6, 2) (i.e. K_6 v C_5). -/
theorem gen_wheel_odd_singular_iff (a r : Nat) (ha : a ≥ 2) (hr : r ≥ 1) :
    (a - 2) * (2 * r + 1) = 4 * (a - 1) ↔ (a = 6 ∧ r = 2) := by
  constructor
  · intro heq
    have hr2 : r ≥ 2 := by
      cases r with
      | zero => omega
      | succ r1 =>
        cases r1 with
        | zero => simp at heq; omega
        | succ _ => omega
    have hfac : (a - 2) * (2 * r - 3) = 4 := by
      have hsplit : 2 * r + 1 = (2 * r - 3) + 4 := by omega
      rw [hsplit, Nat.mul_add] at heq
      omega
    have hle : 2 * r - 3 ≤ 4 := by
      cases ha_eq : a - 2 with
      | zero => rw [ha_eq, Nat.zero_mul] at hfac; omega
      | succ k =>
        have : 2 * r - 3 ≤ (k + 1) * (2 * r - 3) := Nat.le_mul_of_pos_left (2 * r - 3) (by omega)
        rw [← ha_eq, hfac] at this
        exact this
    have hval : 2 * r - 3 = 1 ∨ 2 * r - 3 = 3 := by omega
    rcases hval with h1 | h3
    · rw [h1, Nat.mul_one] at hfac
      exact ⟨by omega, by omega⟩
    · rw [h3] at hfac
      omega
  · rintro ⟨rfl, rfl⟩
    decide

/-- 16. Theorem 5.1(i): Lexicographic clique blow-up G[K_m] dimension split. -/
theorem lex_clique_dim (n m : Nat) (hm : m ≥ 1) :
    n * (m - 1) + n = n * m := by
  cases m with
  | zero => omega
  | succ k =>
    simp only [Nat.add_sub_cancel]
    rw [Nat.mul_succ]

/-- 17. Theorem 5.1(ii): Lexicographic independent blow-up G[bar{K_m}] dimension split. -/
theorem lex_indep_dim (n m : Nat) (hm : m ≥ 2) :
    n * (m - 2) + 2 * n = n * m := by
  cases m with
  | zero => omega
  | succ m1 =>
    cases m1 with
    | zero => omega
    | succ k =>
      have hsub : k + 1 + 1 - 2 = k := by omega
      rw [hsub, Nat.mul_succ, Nat.mul_succ]
      omega

/-- 18. Theorem 4.1(i): Unimodularity of K_3 v C_7 and K_3 v C_9: |(3-2)*m - 4*(3-1)| = 1. -/
theorem gen_wheel_unimodular_a3 :
    (3 - 2) * 9 - 4 * (3 - 1) = 1 ∧ 4 * (3 - 1) - (3 - 2) * 7 = 1 := by
  decide

/-- 19. Theorem 4.1(ii): Classical wheel K_1 v C_{2s} recovers SNF = diag(1^{2s-2}, s, s, 0). -/
theorem classical_even_wheel_gcd (s : Nat) :
    Nat.gcd s (1 - 1) = s := by
  simp [Nat.gcd_zero_right]

/-- 20. Theorem 4.1(i): Exact 2-cone wheel K_2 v C_m gives constant top factor 4 for all odd m. -/
theorem two_cone_odd_wheel_const (m : Nat) :
    4 * (2 - 1) - (2 - 2) * m = 4 := by
  simp

end JoinMultipartiteSNFCore

#print axioms JoinMultipartiteSNFCore.two_cone_dim
#print axioms JoinMultipartiteSNFCore.multipartite_aug_dim
#print axioms JoinMultipartiteSNFCore.multipartite_caseA_odd_count
#print axioms JoinMultipartiteSNFCore.multipartite_caseA_even_count
#print axioms JoinMultipartiteSNFCore.multipartite_caseB_odd_count
#print axioms JoinMultipartiteSNFCore.multipartite_caseB_even_count
#print axioms JoinMultipartiteSNFCore.multipartite_caseB_even_s1_count
#print axioms JoinMultipartiteSNFCore.even_kappa_W_even
#print axioms JoinMultipartiteSNFCore.uniform_multipartite_count
#print axioms JoinMultipartiteSNFCore.gen_wheel_odd_count
#print axioms JoinMultipartiteSNFCore.gen_wheel_even_count
#print axioms JoinMultipartiteSNFCore.gen_wheel_gcd_dvd_term1
#print axioms JoinMultipartiteSNFCore.gen_wheel_gcd_dvd_term2
#print axioms JoinMultipartiteSNFCore.gen_wheel_even_nullity2_iff
#print axioms JoinMultipartiteSNFCore.gen_wheel_odd_singular_iff
#print axioms JoinMultipartiteSNFCore.lex_clique_dim
#print axioms JoinMultipartiteSNFCore.lex_indep_dim
#print axioms JoinMultipartiteSNFCore.gen_wheel_unimodular_a3
#print axioms JoinMultipartiteSNFCore.classical_even_wheel_gcd
#print axioms JoinMultipartiteSNFCore.two_cone_odd_wheel_const
