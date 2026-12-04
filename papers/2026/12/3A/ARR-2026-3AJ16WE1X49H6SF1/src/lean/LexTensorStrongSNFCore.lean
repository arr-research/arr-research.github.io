/-
  LexTensorStrongSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive algebraic & arithmetic core
  for Frontier F118 (ARR-2026-3AJ16WE1X49H6SF1):
  "Universal Integral Block-Unimodular Reductions of Lexicographic, Tensor,
   and Strong Graph Products: Non-Commuting Kronecker Rank-1 Collapse,
   Bipartite Double Cover Extensions, and Closed-Form Turan Laws"

  HONEST VERIFICATION SCOPE:
  This file formally proves 16 strictly constructive Nat/Int algebraic,
  determinant, nullvector, multiplicity, and divisibility-chain lemmas
  supporting Theorems 2.1, 3.1, 4.1, and 5.1. Matrix-level non-commuting
  block eliminations, unimodular equivalences, and Euclidean SNFs are proved
  analytically in Sections 2-5 and verified computationally (with explicit
  P*M*Q == R and |det P| = |det Q| = 1 certificates) in
  src/python/verify_f118_lex_tensor_strong.py (ast_floats=0, ast_divs=0).
  Zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool.
-/

namespace LexTensorStrongSNFCore

/-! ### 1. Universal Kronecker Rank-1 Block-Determinant & Specialization Identities (Theorems 2.1, 3.1) -/

/-- Exact 2x2 block-determinant invariance under the final unimodular step of Theorem 2.1:
    (x + y) * (m * x) - (-(m - 1) * x) * (-x) = (x + m * y) * x. -/
theorem kronecker_rank1_det_id (x y m : Int) :
    (x + y) * (m * x) - (-(m - 1) * x) * (-x) = (x + m * y) * x := by
  have h1 : (x + y) * (m * x) = m * (x * x) + m * (y * x) := by
    rw [Int.add_mul]
    have ha : x * (m * x) = m * (x * x) := by
      rw [← Int.mul_assoc, Int.mul_comm x m, Int.mul_assoc]
    have hb : y * (m * x) = m * (y * x) := by
      rw [← Int.mul_assoc, Int.mul_comm y m, Int.mul_assoc]
    rw [ha, hb]
  have h2 : (-(m - 1) * x) * (-x) = m * (x * x) - x * x := by
    have hneg : (-(m - 1) * x) * (-x) = ((m - 1) * x) * x := by
      rw [Int.neg_mul, Int.neg_mul_neg]
    rw [hneg, Int.sub_mul, Int.one_mul, Int.sub_mul, Int.mul_assoc]
  have hR : (x + m * y) * x = x * x + m * (y * x) := by
    rw [Int.add_mul, Int.mul_assoc]
  rw [h1, h2, hR]
  omega

/-- Adjacency clique-composition specialization (X = -1, Y = a + 1):
    (-1) + m * (a + 1) = m * a + (m - 1). -/
theorem lex_clique_adj_poly (a m : Int) :
    (-1) + m * (a + 1) = m * a + (m - 1) := by
  rw [Int.mul_add, Int.mul_one]
  omega

/-- Laplacian empty-composition specialization (X = m*d, Y = -a):
    m * d + m * (-a) = m * (d - a). -/
theorem lex_empty_lap_id (d a m : Int) :
    m * d + m * (-a) = m * (d - a) := by
  rw [Int.mul_neg, Int.mul_sub]
  omega

/-- Laplacian clique-composition specialization (X = m*d + m, Y = -(a + 1)):
    (m * d + m) + m * (-(a + 1)) = m * (d - a). -/
theorem lex_clique_lap_id (d a m : Int) :
    (m * d + m) + m * (-(a + 1)) = m * (d - a) := by
  rw [Int.mul_neg, Int.mul_add, Int.mul_one, Int.mul_sub]
  omega

/-- Signless-Laplacian clique-composition specialization (X = m*d + (m - 2), Y = a + 1):
    (m * d + (m - 2)) + m * (a + 1) = m * (d + a) + 2 * (m - 1). -/
theorem lex_clique_signless_id (d a m : Int) :
    (m * d + (m - 2)) + m * (a + 1) = m * (d + a) + 2 * (m - 1) := by
  rw [Int.mul_add, Int.mul_one, Int.mul_add, Int.mul_sub, Int.mul_one]
  omega

/-- Adjacency star-composition 2x2 determinant identity:
    a * a - (a + 1) * (a + 1) = -(2 * a + 1). -/
theorem lex_star_adj_det (a : Int) :
    a * a - (a + 1) * (a + 1) = -(2 * a + 1) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
  omega

/-! ### 2. Tensor-Clique Product G x K_m & Bipartite Double Cover G x K_2 (Theorem 4.1, Corollary 4.2) -/

/-- Tensor-clique Laplacian top-left collapse (X = (m-1)*d + a, Y = -a):
    ((m - 1) * d + a) + m * (-a) = (m - 1) * (d - a). -/
theorem tensor_clique_lap_id (d a m : Int) :
    ((m - 1) * d + a) + m * (-a) = (m - 1) * (d - a) := by
  rw [Int.mul_neg, Int.mul_sub, Int.sub_mul m 1 a, Int.one_mul]
  omega

/-- Tensor-clique signless-Laplacian top-left collapse (X = (m-1)*d - a, Y = a):
    ((m - 1) * d - a) + m * a = (m - 1) * (d + a). -/
theorem tensor_clique_signless_id (d a m : Int) :
    ((m - 1) * d - a) + m * a = (m - 1) * (d + a) := by
  rw [Int.mul_add, Int.sub_mul m 1 a, Int.one_mul]
  omega

/-- Bipartite double cover primitive right-nullvector check (Corollary 4.2):
    on the 1-vector (where A*1 = d*1, Q*1 = 2*d*1), (-A)*(2*1) + Q*1 = 0. -/
theorem double_cover_nullvec_id (d : Int) :
    (-d) * 2 + (d + d) * 1 = 0 := by
  rw [Int.neg_mul, Int.mul_one]
  omega

/-! ### 3. Closed-Form GCD-Free Turan L(K_a[E_m]) & Q(K_a[E_m]) Laws (Theorem 5.1) -/

/-- Turan L(K_a[E_m]) total invariant-factor multiplicity balance for a >= 2, m >= 2:
    (a - 1) + 1 + a * (m - 2) + 1 + (a - 2) + 1 = a * m. -/
theorem turan_lap_mult_sum (a m : Nat) (ha : 2 <= a) (hm : 2 <= m) :
    (a - 1) + 1 + a * (m - 2) + 1 + (a - 2) + 1 = a * m := by
  have hm2 : m = (m - 2) + 2 := by omega
  conv => rhs; rw [hm2]
  rw [Nat.mul_add]
  omega

/-- Turan Q(K_a[E_m]) total invariant-factor multiplicity balance for a >= 3, m >= 2:
    (a - 1) + 1 + a * (m - 2) + 1 + (a - 2) + 1 = a * m. -/
theorem turan_signless_mult_sum (a m : Nat) (ha : 3 <= a) (hm : 2 <= m) :
    (a - 1) + 1 + a * (m - 2) + 1 + (a - 2) + 1 = a * m :=
  turan_lap_mult_sum a m (by omega) hm

/-- Turan L(K_a[E_m]) exact gcd-free divisibility chain step 1: (a - 1) divides (a - 1) * m. -/
theorem turan_div_step1 (a m : Nat) : (a - 1) ∣ (a - 1) * m :=
  ⟨m, rfl⟩

/-- Turan L(K_a[E_m]) exact gcd-free divisibility chain step 2: (a - 1) * m divides (a - 1) * m * m. -/
theorem turan_div_step2 (a m : Nat) : (a - 1) * m ∣ (a - 1) * m * m :=
  ⟨m, rfl⟩

/-- Turan L(K_a[E_m]) exact gcd-free divisibility chain step 3: (a - 1) * m * m divides a * ((a - 1) * m * m). -/
theorem turan_lap_div_step3 (a m : Nat) : (a - 1) * m * m ∣ a * ((a - 1) * m * m) :=
  ⟨a, Nat.mul_comm a _⟩

/-- Turan Q(K_a[E_m]) exact gcd-free divisibility chain step 3 & 4:
    (a - 1) * m * m divides (a - 2) * ((a - 1) * m * m) and that divides 2 * ((a - 2) * ((a - 1) * m * m)). -/
theorem turan_signless_div_step34 (a m : Nat) :
    ((a - 1) * m * m ∣ (a - 2) * ((a - 1) * m * m)) ∧
    ((a - 2) * ((a - 1) * m * m) ∣ 2 * ((a - 2) * ((a - 1) * m * m))) :=
  ⟨⟨a - 2, Nat.mul_comm (a - 2) _⟩, ⟨2, Nat.mul_comm 2 _⟩⟩

/-- Exact Turan Q(K_a[E_m]) determinant-exponent balance for a >= 3, m >= 2:
    1 + a * (m - 2) + 1 + (a - 2) + 1 = a * m - a + 1 (exponent of (a - 1) in det Q). -/
theorem turan_signless_det_exp (a m : Nat) (ha : 3 <= a) (hm : 2 <= m) :
    1 + a * (m - 2) + 1 + (a - 2) + 1 = a * m - a + 1 := by
  have hm2 : m = (m - 2) + 2 := by omega
  have ham : a <= a * m := by
    have h1 : 1 <= m := by omega
    calc a = a * 1 := (Nat.mul_one a).symm
      _ <= a * m := Nat.mul_le_mul_left a h1
  have hmul : a * m = a * (m - 2) + 2 * a := by
    conv => lhs; rw [hm2]
    rw [Nat.mul_add, Nat.mul_comm a 2]
  omega

end LexTensorStrongSNFCore

/-! ### Exhaustive Constructive Axiom Audit (0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool) -/
#print axioms LexTensorStrongSNFCore.kronecker_rank1_det_id
#print axioms LexTensorStrongSNFCore.lex_clique_adj_poly
#print axioms LexTensorStrongSNFCore.lex_empty_lap_id
#print axioms LexTensorStrongSNFCore.lex_clique_lap_id
#print axioms LexTensorStrongSNFCore.lex_clique_signless_id
#print axioms LexTensorStrongSNFCore.lex_star_adj_det
#print axioms LexTensorStrongSNFCore.tensor_clique_lap_id
#print axioms LexTensorStrongSNFCore.tensor_clique_signless_id
#print axioms LexTensorStrongSNFCore.double_cover_nullvec_id
#print axioms LexTensorStrongSNFCore.turan_lap_mult_sum
#print axioms LexTensorStrongSNFCore.turan_signless_mult_sum
#print axioms LexTensorStrongSNFCore.turan_div_step1
#print axioms LexTensorStrongSNFCore.turan_div_step2
#print axioms LexTensorStrongSNFCore.turan_lap_div_step3
#print axioms LexTensorStrongSNFCore.turan_signless_div_step34
#print axioms LexTensorStrongSNFCore.turan_signless_det_exp
