/-
  AuditAxioms.lean
  Verify that every theorem in TransitiveTournamentPGST.lean depends ONLY on
  standard Lean 4 core axioms (propext, Quot.sound, Classical.choice) and zero sorry.
-/
import TransitiveTournamentPGST

open TransitiveTournamentPGST

#print axioms sTT_skew
#print axioms sTT_shift_interior
#print axioms sTT_shift_boundary_row
#print axioms sTT_shift_boundary_col
#print axioms sTT_corner_zero
#print axioms tt3_switching_equivalence_neg_c3
#print axioms cMinus3_commutes_sTT3
#print axioms sTT3_cubed_eq_neg3_sTT3
#print axioms euler_pivot_no_collision
#print axioms euler_nonpivot_count
#print axioms euler_phase_sum_exact_int
#print axioms euler_odd_shift_term_even
#print axioms oddLiftHalf_double_even
#print axioms oddLiftHalf_double_odd
#print axioms odd_to_even_preserves_euler_divisibility
#print axioms pgstOrder_pow2
#print axioms pgstOrder_pow2_mul_prime_all_pairs
#print axioms pgstOrder_pow2_mul_prime_only_if
#print axioms pgstOrder_landmarks
#print axioms universal_gap_lt_two_over_n
#print axioms tt6_ceiling_strictly_below_one
#print axioms drt_peak_eq_one_at_3
#print axioms drt_peak_strictly_less_than_one
