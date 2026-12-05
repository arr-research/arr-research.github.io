import ConnSwitchV2

open ConnSwitchV2

-- Pillar 1: Switch-Indexed Multigraphs & Partition Matroid M2 (5 theorems)
#print axioms partitionMatroid_empty_and_hereditary
#print axioms partitionMatroid_exchange_axiom
#print axioms partitionMatroid_rank_bound
#print axioms parallel_edges_distinct_switches_well_defined
#print axioms validConfig_isPartitionIndep

-- Pillar 2: Acyclic Forests, Graphic Matroid M1, Euler Identity & Edmonds Weak Duality (5 theorems)
#print axioms empty_compCount_eq_n
#print axioms add_edge_compCount_change
#print axioms forest_euler_component_identity
#print axioms graphicMatroid_rank_bound
#print axioms edmonds_matroid_intersection_weak_duality

-- Pillar 3: Exact Shifted-Weight Global-Con Switching Equivalence (5 theorems)
#print axioms shifted_weight_subset_lower_bound
#print axioms repaired_eq2_budget_bound
#print axioms optimal_spanning_tree_completion
#print axioms global_con_switching_exact_min_equivalence
#print axioms connectivity_switching_infeasibility_certificate

-- Pillar 4: Complete-Multipartite Dichotomy, Eq. (2) Cex & Kernel Witnesses (5 theorems)
#print axioms completeMultipartite_iff_nonadj_equiv
#print axioms complete_multipartite_dichotomy_witnesses
#print axioms repaired_eq2_omitted_budget_counterexample
#print axioms kernel_certified_matroid_intersection_feasible_instance
#print axioms kernel_certified_edmonds_infeasibility_witness
