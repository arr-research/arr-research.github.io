/-
  AuditAxioms.lean — Exhaustive Axiom Audit for LocalizedWeilV2.lean (28 Public Theorems)
  Verifies zero `sorryAx`, zero `Lean.ofReduceBool`, zero `Lean.trustCompiler`,
  and zero custom axioms across every single public theorem.
-/

import LocalizedWeilV2

open LocalizedWeilV2

#print axioms LocalizedWeilV2.q_sq_nonneg
#print axioms LocalizedWeilV2.cauchy_schwarz_majorant_scalar
#print axioms LocalizedWeilV2.cauchy_schwarz_majorant_vec
#print axioms LocalizedWeilV2.multiband_schur_term
#print axioms LocalizedWeilV2.multiband_schur_sum
#print axioms LocalizedWeilV2.band_count_geometric
#print axioms LocalizedWeilV2.block_coercivity_transport
#print axioms LocalizedWeilV2.global_smooth_shift_sound
#print axioms LocalizedWeilV2.congruence_transport_sound
#print axioms LocalizedWeilV2.weyl_gershgorin_entry_sound
#print axioms LocalizedWeilV2.ldl_psd_sound
#print axioms LocalizedWeilV2.ldl_strict_pos_sound
#print axioms LocalizedWeilV2.telescoping_V2_diag_identity
#print axioms LocalizedWeilV2.telescoping_V2_offdiag_identity
#print axioms LocalizedWeilV2.telescoping_shift_partial_sum
#print axioms LocalizedWeilV2.bonnet_shift_algebraic_identity
#print axioms LocalizedWeilV2.gauss_stieltjes_endpoint_m1_to_m4
#print axioms LocalizedWeilV2.gauss_stieltjes_schur_increment
#print axioms LocalizedWeilV2.schur_test_symmetric_kernel
#print axioms LocalizedWeilV2.prime_channel_single_hit
#print axioms LocalizedWeilV2.third_window_13_partition
#print axioms LocalizedWeilV2.hs_tail_and_smooth_poly_integral
#print axioms LocalizedWeilV2.archimedean_tail_pos_integrand
#print axioms LocalizedWeilV2.block_coercivity_monotone
#print axioms LocalizedWeilV2.cert_a072_transport
#print axioms LocalizedWeilV2.cert_a080_transport
#print axioms LocalizedWeilV2.cert_a085_transport
#print axioms LocalizedWeilV2.cert_a090_transport
