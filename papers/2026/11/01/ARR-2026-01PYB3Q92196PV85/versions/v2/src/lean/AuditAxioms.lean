import EdgeReconV2

open EdgeReconV2

-- Pillar 1: Finite Simple Graphs, Complements, Edge Deletion, Permutations S_n & Embeddings
#print axioms length_allPairs
#print axioms edgeCount_add_compl
#print axioms edgeCount_delEdge
#print axioms mem_allPerms
#print axioms nodup_allPerms
#print axioms subgraphEmb_eq_edgeCount_implies_iso
#print axioms embCount_pos_self_and_zero_of_more_edges

-- Pillar 2: Edge-Deck Isomorphism & Kelly's Edge-Reconstruction Lemma
#print axioms embCount_iso_invariant
#print axioms kelly_edge_lemma
#print axioms kelly_edge_deck_determines_proper_subgraphs

-- Pillar 3: Lovász's 1972 Edge Reconstruction Theorem (2|E(G)| > C(n,2) -> G ~= H)
#print axioms lovasz_inclusion_exclusion_perm
#print axioms lovasz_inclusion_exclusion_global
#print axioms lovasz_edge_deck_difference_identity
#print axioms lovasz_edge_reconstruction_theorem

-- Pillar 4: Exact Prime Legendre p-adic Valuation, Handshaking/Degree-Excess & Scaled Closure
#print axioms legendre_truncated_upper_bound
#print axioms padicVal_mul
#print axioms legendre_prime_factorial_exact
#print axioms handshaking_and_high_degree_excess
#print axioms scaled_density_contradiction_closure
#print axioms lovasz_threshold_sharp_n4_m3
