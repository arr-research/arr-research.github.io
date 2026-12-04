-- Executable Lean 4.36.0 axiom audit for all 16 theorems in NonAbelianHypercubeRicci.lean.
-- Note: in Lean 4, `--` begins a comment, whereas `#print axioms <decl>` is an
-- executable Lean 4 kernel command that prints the exact axiom dependencies of `<decl>`.
-- Reproduce from the repository root (or AIRR paper directory) via:
--   lean -DwarningAsError=true -o lean/NonAbelianHypercubeRicci.olean lean/NonAbelianHypercubeRicci.lean
--   LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean

import NonAbelianHypercubeRicci

#print axioms NonAbelianHypercubeRicci.mat2_unitary_w_identities
#print axioms NonAbelianHypercubeRicci.mat2_unitary_preserves_normSq
#print axioms NonAbelianHypercubeRicci.nonab_pair_sos_identity_2x2
#print axioms NonAbelianHypercubeRicci.nonab_q3_sos_floor_exact
#print axioms NonAbelianHypercubeRicci.nonab_cocycle_rigidity_iff
#print axioms NonAbelianHypercubeRicci.z2_complete_bipartite_uniqueness
#print axioms NonAbelianHypercubeRicci.clifford_q3_pauli_relations
#print axioms NonAbelianHypercubeRicci.clifford_q3_exact_floor_eigenspace
#print axioms NonAbelianHypercubeRicci.global_su2_cube_all_six_faces_half_flux
#print axioms NonAbelianHypercubeRicci.clifford_all_d_block_collapse
#print axioms NonAbelianHypercubeRicci.abelian_half_flux_convex_square_identity
#print axioms NonAbelianHypercubeRicci.abelian_half_flux_bound_strict
#print axioms NonAbelianHypercubeRicci.macroscopic_nonabelian_half_flux_gap
#print axioms NonAbelianHypercubeRicci.su2_yang_mills_isotropic_casimir_cancellation
#print axioms NonAbelianHypercubeRicci.su2_yang_mills_commutator_linear_slope
#print axioms NonAbelianHypercubeRicci.global_su2_cube_vertex_ordering
