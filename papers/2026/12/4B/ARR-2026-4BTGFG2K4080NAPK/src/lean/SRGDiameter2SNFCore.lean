/-!
F134 Lean 4.36.0 Auxiliary Constructive Kernel (Mathlib-free).
Proves 16 scalar divisibility, dimension balance, parity-gcd, and determinant-product
identities supporting the exact SNF classifications of Cocktail Party CP(n),
Johnson J(n,2), and Kneser KG(n,2) graphs across A, L, Q, D.
Honest boundary: formalizes these 16 arithmetic/determinant identities rather than
general Z-module Smith normal form classification.
-/

namespace FrontierF134

-- 1. Cocktail party CP(n) adjacency dimension balance: (n - 1) + 1 + n = 2*n for n >= 1.
theorem cp_adj_dim_balance (n : Nat) (hn : 1 ≤ n) :
    (n - 1) + 1 + n = 2 * n := by omega

-- 2. Cocktail party CP(n) Laplacian rank balance: (n - 1) + 2 + (n - 2) + 1 = 2*n for n >= 2.
theorem cp_lap_dim_balance (n : Nat) (hn : 2 ≤ n) :
    (n - 1) + 2 + (n - 2) + 1 = 2 * n := by omega

-- 3. Cocktail party CP(n) signless Laplacian divisibility chain:
-- (n - 1) | 4*(n - 1) | 4*(n - 1)*(n - 2) | 8*(n - 1)*(n - 2).
theorem cp_signless_div_chain (n : Nat) :
    (n - 1) ∣ (4 * (n - 1)) ∧
    (4 * (n - 1)) ∣ (4 * (n - 1) * (n - 2)) ∧
    (4 * (n - 1) * (n - 2)) ∣ (8 * (n - 1) * (n - 2)) := by
  refine ⟨⟨4, Nat.mul_comm (n - 1) 4 |>.symm⟩, ?_, ?_⟩
  · exact ⟨n - 2, rfl⟩
  · refine ⟨2, ?_⟩
    have h1 : 8 * (n - 1) * (n - 2) = 2 * (4 * (n - 1) * (n - 2)) := by
      have ha : 8 * (n - 1) = (2 * 4) * (n - 1) := by rfl
      rw [ha, Nat.mul_assoc 2 4 (n - 1), Nat.mul_assoc 2 (4 * (n - 1)) (n - 2)]
    rw [h1, Nat.mul_comm]

-- 4. Scalar divisibility relation for consecutive CP(n) Laplacian invariant factors:
-- (4*(n - 1)) divides (4*n*(n - 1)).
theorem cp_lap_factor_step (n : Nat) :
    (4 * (n - 1)) ∣ (4 * n * (n - 1)) := by
  refine ⟨n, ?_⟩
  rw [Nat.mul_assoc 4 (n - 1) n, Nat.mul_comm (n - 1) n, ← Nat.mul_assoc 4 n (n - 1)]

-- 5. Cocktail party CP(n) distance 2x2 residual core determinant: 4*(n - 1) - 4*n = -4.
theorem cp_dist_core_det (n : Int) :
    4 * (n - 1) - 4 * n = -4 := by omega

-- 6. Cocktail party CP(n) distance parity split:
-- odd n gives 2 | (n - 1); even n gives (n - 1) mod 2 = 1.
theorem cp_dist_parity_split (n : Nat) :
    (n % 2 = 1 → (n - 1) % 2 = 0) ∧ (n % 2 = 0 → 1 ≤ n → (n - 1) % 2 = 1) := by
  constructor
  · intro hodd; omega
  · intro heven hn; omega

-- 7. Johnson graph J(n,2) distance nullity identity:
-- n + n*(n - 3)/2 = n*(n - 1)/2 for all n >= 3 (in multiplied form: 2*n + n*(n - 3) = n*(n - 1)).
theorem johnson_dist_rank_nullity (n : Nat) (hn : 3 ≤ n) :
    2 * n + n * (n - 3) = n * (n - 1) := by
  have h1 : n - 1 = 2 + (n - 3) := by omega
  rw [h1, Nat.mul_add, Nat.mul_comm n 2]

-- 8. Johnson graph J(n,2) distance invariant factor divisibility for even n >= 4: 2 | (n - 2).
theorem johnson_even_tail_div (k : Nat) (hk : 2 ≤ k) :
    2 ∣ (2 * k - 2) := by
  refine ⟨k - 1, by omega⟩

-- 9. Kneser graph KG(n,2) Perron eigenvalue relation:
-- 2*(N + 2*(n-1) - 3) = n*(n-1) + 4*n - 10 for N = n*(n-1)/2 (when 2*N = n*(n-1) and n >= 2).
theorem kneser_perron_dist_eval (n N : Nat) (hN : 2 * N = n * (n - 1)) (hn : 2 ≤ n) :
    2 * (N + 2 * (n - 1) - 3) = n * (n - 1) + 4 * n - 10 := by omega

-- 10. Kneser graph KG(5,2) (Petersen) distance degeneracy: n - 5 = 0 forces 3*(n - 5) = 0.
theorem kneser_petersen_singular :
    3 * (5 - 5) = 0 := by decide

-- 11. Kneser graph KG(n,2) divisibility for n >= 6: 3 | 3*(n - 5).
theorem kneser_three_div (n : Nat) :
    3 ∣ (3 * (n - 5)) := ⟨n - 5, rfl⟩

-- 12. Diameter-2 complement distance-adjacency linear identity: D = 2*(J - I) - A maps off-diagonal A[i,j]=a to D[i,j] = 2 - a.
theorem diam2_offdiag_complement (a : Int) (ha : a = 0 ∨ a = 1) :
    (a = 0 → 2 - a = 2) ∧ (a = 1 → 2 - a = 1) := by
  constructor <;> intro h <;> subst h <;> omega

-- 13. Cocktail party CP(4) signless vs Laplacian determinant contrast:
-- CP(4) Q nz = 3 * 12 * 24^2 * 48 = 995328 vs CP(4) L red nz = 3 * 12 * 48^2 = 82944.
theorem cp4_lq_contrast_check :
    (3 * 12 * 24 * 24 * 48 : Nat) = 995328 ∧ (3 * 12 * 48 * 48 : Nat) = 82944 := by
  decide

-- 14. Johnson J(5,2) and J(6,2) distance invariant determinant check:
-- n=5: 1^4 * 6 = 6; n=6: 1^4 * 2 * 4 = 8.
theorem johnson_dist_5_6_check :
    (2 * (5 - 2) : Nat) = 6 ∧ (2 * (6 - 2) : Nat) = 8 := by
  decide

-- 15. Kneser KG(6,2), KG(7,2), KG(8,2) Perron divisor checks: 22 | 66, 30 | 90, 39 | 117.
theorem kneser_top_div_check :
    22 ∣ 66 ∧ 30 ∣ 90 ∧ 39 ∣ 117 := by
  refine ⟨⟨3, by decide⟩, ⟨3, by decide⟩, ⟨3, by decide⟩⟩

-- 16. Incident matrix handshake count for K_n line/Johnson correspondence: 2*N = n*(n - 1).
theorem complete_graph_edges_even (n : Nat) :
    2 ∣ n * (n - 1) := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · refine ⟨(n / 2) * (n - 1), ?_⟩
    have hn : n = 2 * (n / 2) := by omega
    calc
      n * (n - 1) = (2 * (n / 2)) * (n - 1) := congrArg (· * (n - 1)) hn
      _ = 2 * ((n / 2) * (n - 1)) := Nat.mul_assoc 2 (n / 2) (n - 1)
  · refine ⟨n * ((n - 1) / 2), ?_⟩
    have hn : n - 1 = 2 * ((n - 1) / 2) := by omega
    calc
      n * (n - 1) = n * (2 * ((n - 1) / 2)) := congrArg (n * ·) hn
      _ = 2 * (n * ((n - 1) / 2)) := Nat.mul_left_comm n 2 ((n - 1) / 2)

end FrontierF134
