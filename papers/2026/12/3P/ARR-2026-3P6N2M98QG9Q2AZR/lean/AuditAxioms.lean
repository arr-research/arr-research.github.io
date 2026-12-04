-- Executable Lean 4.36.0 axiom audit for all 21 declarations in ToroidalElliptopeDOC.lean.
-- Note: in Lean 4, `--` starts a comment, whereas `#print axioms <decl>` is an
-- executable Lean 4 kernel command that prints the exact axiom dependencies of `<decl>`.
-- Reproduce from the repository root (or AIRR paper directory) via:
--   lean -DwarningAsError=true -o lean/ToroidalElliptopeDOC.olean lean/ToroidalElliptopeDOC.lean
--   LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean

import ToroidalElliptopeDOC

#print axioms ToroidalElliptopeDOC.int_sq_nonneg
#print axioms ToroidalElliptopeDOC.GInt.normSq_nonneg
#print axioms ToroidalElliptopeDOC.GInt.mul_conj
#print axioms ToroidalElliptopeDOC.sic_atoms_unit_modulus
#print axioms ToroidalElliptopeDOC.sic_four_atom_toroidal_identity
#print axioms ToroidalElliptopeDOC.two_circle_perfect_square_identity
#print axioms ToroidalElliptopeDOC.two_circle_perfect_square_nonneg
#print axioms ToroidalElliptopeDOC.sic_dft_triangle_sq_identity
#print axioms ToroidalElliptopeDOC.sic_dft_triangle_bound
#print axioms ToroidalElliptopeDOC.sic_dual_witness_completion_identity
#print axioms ToroidalElliptopeDOC.sic_dual_witness_exact_bound
#print axioms ToroidalElliptopeDOC.sic_dual_witness_case_small_z
#print axioms ToroidalElliptopeDOC.sic_dual_witness_case_large_z
#print axioms ToroidalElliptopeDOC.two_point_circle_splitting_exact
#print axioms ToroidalElliptopeDOC.li_tam_rank_stratum_d3
#print axioms ToroidalElliptopeDOC.li_tam_rank_stratum_d8
#print axioms ToroidalElliptopeDOC.hexagonal_bipyramid_exact_eq
#print axioms ToroidalElliptopeDOC.d4_coefficient_beats_four_and_area
#print axioms ToroidalElliptopeDOC.doc_pair_peeling_four_ppt_ineqs
#print axioms ToroidalElliptopeDOC.doc_composition_hermitian
#print axioms ToroidalElliptopeDOC.bistochastic_d4_pair_threshold_exact
