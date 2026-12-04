/-
  CoronaSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive algebraic & arithmetic core
  for Frontier F117 (ARR-2026-4V57SHE54W8H68FT):
  "Universal Integral Smith Normal Forms of Corona, Neighborhood-Corona, and
   Edge-Corona Graph Products: Exact Inhomogeneous Laplacian Congruence,
   Rank-1 Satellite Collapse, and Parity-Controlled Torsion Laws"

  HONEST VERIFICATION SCOPE:
  This file formally proves 16 strictly constructive scalar, polynomial,
  inductive, Bezout-elimination, and incidence-parity identities supporting
  Theorems 2.1, 3.1, 4.1, and 5.1. Matrix-level block unimodular equivalences,
  exact congruences, and Euclidean Smith normal forms are proved analytically
  in Sections 2-5 and verified computationally (including explicit P*M*Q == R
  and |det P| = |det Q| = 1 certificates) in src/python/verify_f117_corona_snf.py
  (ast_floats=0, ast_divs=0). Zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool.
-/

namespace CoronaSNFCore

/-! ### 1. Iterated Corona Tower Multiplicity & Satellite Laws (Theorem 2.1, Corollary 2.2) -/

/-- Exact cumulative satellite-copy count per base vertex after r iterations
    of the homogeneous k-vertex corona: S(k, 0) = 0, S(k, r + 1) = (k + 1) * S(k, r) + 1. -/
def iterSatCount (k : Nat) : Nat -> Nat
  | 0 => 0
  | r + 1 => (k + 1) * iterSatCount k r + 1

/-- Closed-form geometric-series identity for iterated corona towers:
    k * iterSatCount k r + 1 = (k + 1)^r for all k, r : Nat. -/
theorem iter_corona_geom_sum (k : Nat) : ∀ r : Nat,
    k * iterSatCount k r + 1 = (k + 1) ^ r
  | 0 => by simp [iterSatCount]
  | r + 1 => by
    have ih := iter_corona_geom_sum k r
    change k * ((k + 1) * iterSatCount k r + 1) + 1 = (k + 1) ^ (r + 1)
    rw [Nat.pow_succ, ← ih]
    have hL : k * ((k + 1) * iterSatCount k r + 1) + 1
        = (k + 1) * (k * iterSatCount k r) + k + 1 := by
      rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm k (k + 1), Nat.mul_assoc]
    have hR : (k * iterSatCount k r + 1) * (k + 1)
        = (k + 1) * (k * iterSatCount k r) + k + 1 := by
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm (k * iterSatCount k r) (k + 1)]
      omega
    rw [hL, hR]

/-- Total vertex count of an r-iterated homogeneous k-corona on n base vertices:
    n + n * k * iterSatCount k r = n * (k + 1)^r. -/
theorem iter_corona_vertex_count (n k r : Nat) :
    n + n * (k * iterSatCount k r) = n * (k + 1) ^ r := by
  have h := iter_corona_geom_sum k r
  calc n + n * (k * iterSatCount k r)
      = n * (1 + k * iterSatCount k r) := by rw [Nat.mul_add, Nat.mul_one]
    _ = n * (k * iterSatCount k r + 1) := by rw [Nat.add_comm 1 _]
    _ = n * (k + 1) ^ r := by rw [h]

/-- Exact determinant/eigenvalue identity for star satellite L(S_k) + I_k (k >= 3):
    2^(k - 3) * (2 * (k + 1)) = 2^(k - 2) * (k + 1). -/
theorem star_sat_det_identity (k : Nat) (hk : 3 <= k) :
    2 ^ (k - 3) * (2 * (k + 1)) = 2 ^ (k - 2) * (k + 1) := by
  have hpow : k - 2 = (k - 3) + 1 := by omega
  rw [hpow, Nat.pow_succ, Nat.mul_assoc]

/-- Exact divisibility chain for L(S_k) + I_k invariant factors: 2 divides 2 * (k + 1). -/
theorem star_sat_div_chain (k : Nat) : 2 ∣ 2 * (k + 1) :=
  ⟨k + 1, rfl⟩

/-! ### 2. Master Rank-1-Perturbed Satellite Collapse U(M_G, alpha, beta, k, s) (Theorem 3.1) -/

/-- Exact 2x2 block-determinant identity for the reduced 2n x 2n block of Theorem 3.1:
    (1 - (alpha + beta)*m) * (k * alpha) - ((k - 1)*alpha*m) * (-alpha)
    = alpha * (k - (alpha + k*beta)*m). -/
theorem master_U_det_identity (m alpha beta k : Int) :
    (1 - (alpha + beta) * m) * (k * alpha) - ((k - 1) * alpha * m) * (-alpha)
      = alpha * (k - (alpha + k * beta) * m) := by
  have h1 : (1 - (alpha + beta) * m) * (k * alpha)
      = k * alpha - (k * alpha) * (alpha * m) - (k * alpha) * (beta * m) := by
    rw [Int.sub_mul, Int.one_mul, Int.add_mul, Int.add_mul, Int.mul_comm ((alpha * m)) (k * alpha),
        Int.mul_comm (beta * m) (k * alpha)]
    omega
  have h2 : ((k - 1) * alpha * m) * (-alpha)
      = -((k * alpha) * (alpha * m)) + alpha * (alpha * m) := by
    rw [Int.sub_mul, Int.one_mul, Int.sub_mul, Int.sub_mul]
    have ha : k * alpha * m * (-alpha) = -((k * alpha) * (alpha * m)) := by
      calc k * alpha * m * (-alpha)
          = -(k * alpha * m * alpha) := Int.mul_neg _ _
        _ = -((k * alpha) * (m * alpha)) := by rw [Int.mul_assoc (k * alpha) m alpha]
        _ = -((k * alpha) * (alpha * m)) := by rw [Int.mul_comm m alpha]
    have hb : alpha * m * (-alpha) = -(alpha * (alpha * m)) := by
      calc alpha * m * (-alpha)
          = -(alpha * m * alpha) := Int.mul_neg _ _
        _ = -(alpha * (alpha * m)) := by rw [Int.mul_comm (alpha * m) alpha]
    rw [ha, hb]
    omega
  have hR : alpha * (k - (alpha + k * beta) * m)
      = k * alpha - alpha * (alpha * m) - (k * alpha) * (beta * m) := by
    rw [Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_comm alpha k]
    have hc : alpha * (k * beta * m) = (k * alpha) * (beta * m) := by
      calc alpha * (k * beta * m)
          = alpha * (k * (beta * m)) := by rw [Int.mul_assoc k beta m]
        _ = (alpha * k) * (beta * m) := by rw [← Int.mul_assoc]
        _ = (k * alpha) * (beta * m) := by rw [Int.mul_comm alpha k]
    rw [hc]
    omega
  rw [h1, h2, hR]
  omega

/-- Adjacency clique-corona specialization (alpha = -1, beta = 1):
    k - ((-1) + k * 1) * m = k - (k - 1) * m. -/
theorem adj_clique_corona_poly (m k : Int) :
    k - ((-1) + k * 1) * m = k - (k - 1) * m := by
  rw [Int.mul_one]
  have : (-1 : Int) + k = k - 1 := by omega
  rw [this]

/-- Signless-Laplacian empty-corona invariance identity (alpha = 1, beta = 0, M_G = q + k):
    k - (1 + k * 0) * (q + k) = -q. -/
theorem signless_empty_corona_invariance (q k : Int) :
    k - (1 + k * 0) * (q + k) = -q := by
  rw [Int.mul_zero, Int.add_zero, Int.one_mul]
  omega

/-- Signless-Laplacian clique-corona top-left reduction modulo (k - 1):
    (1 - k * (q + k)) + (k - 1) * (q + k + 1) = -q. -/
theorem signless_clique_corona_tl_reduce (q k : Int) :
    (1 - k * (q + k)) + (k - 1) * (q + k + 1) = -q := by
  rw [Int.mul_add, Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.mul_one]
  omega

/-- Signless-Laplacian clique-corona top-right expansion:
    (2 * k - 1) * (q + k) - k = (2 * k - 1) * q + 2 * k * (k - 1). -/
theorem signless_clique_corona_tr_expand (q k : Int) :
    (2 * k - 1) * (q + k) - k = (2 * k - 1) * q + 2 * k * (k - 1) := by
  rw [Int.mul_add, Int.sub_mul (2 * k) 1 k, Int.one_mul, Int.mul_sub, Int.mul_one]
  omega

/-! ### 3. Bezout Coprimality Elimination for Universal Block System B (Theorem 4.1) -/

/-- Exact constructive Bezout elimination identity for Theorem 4.1:
    if k * x + c * y = 1, then (1 - k * x) * b = c * (y * b), certifying
    that row 2 of the reduced 3-block system becomes an exact multiple of c. -/
theorem bezout_coprime_row_elim (k c x y b : Int) (hbez : k * x + c * y = 1) :
    (1 - k * x) * b = c * (y * b) := by
  have h1 : 1 - k * x = c * y := by omega
  rw [h1, Int.mul_assoc]

/-- Exact determinant of the Bezout unimodular row-mixing step:
    det [[1, 0], [-x, 1]] = 1 (represented as 1 * 1 - 0 * (-x) = 1). -/
theorem bezout_unimodular_step (x : Int) :
    (1 : Int) * 1 - 0 * (-x) = 1 := by
  rw [Int.zero_mul]
  rfl

/-! ### 4. Edge-Corona Incidence-Parity Dichotomy Identities (Theorem 5.1) -/

/-- Exact even-k Laplacian incidence-parity identity (k = 2*r, B*B^T = Q = 2*D - L):
    L + (2 * r) * D - r * (2 * D - L) = (r + 1) * L. -/
theorem edge_corona_even_lap_id (L D r : Int) :
    L + (2 * r) * D - r * (2 * D - L) = (r + 1) * L := by
  rw [Int.mul_sub, Int.add_mul, Int.one_mul]
  have h2rD : (2 * r) * D = r * (2 * D) := by
    calc (2 * r) * D = 2 * (r * D) := Int.mul_assoc 2 r D
      _ = (r * D) * 2 := Int.mul_comm 2 (r * D)
      _ = r * (D * 2) := Int.mul_assoc r D 2
      _ = r * (2 * D) := by rw [Int.mul_comm D 2]
  rw [h2rD]
  omega

/-- Exact odd-k Laplacian incidence-parity identity (k = 2*r + 1, B*B^T = Q = 2*D - L):
    L + (2 * r + 1) * D - r * (2 * D - L) = (r + 1) * L + D. -/
theorem edge_corona_odd_lap_id (L D r : Int) :
    L + (2 * r + 1) * D - r * (2 * D - L) = (r + 1) * L + D := by
  rw [Int.add_mul, Int.one_mul]
  have hev := edge_corona_even_lap_id L D r
  omega

/-- Exact even-k signless-Laplacian incidence-parity identity (k = 2*r, L = 2*D - Q):
    Q + (2 * r) * D - r * Q = Q + r * (2 * D - Q). -/
theorem edge_corona_even_signless_id (Q D r : Int) :
    Q + (2 * r) * D - r * Q = Q + r * (2 * D - Q) := by
  rw [Int.mul_sub]
  have h2rD : (2 * r) * D = r * (2 * D) := by
    calc (2 * r) * D = 2 * (r * D) := Int.mul_assoc 2 r D
      _ = (r * D) * 2 := Int.mul_comm 2 (r * D)
      _ = r * (D * 2) := Int.mul_assoc r D 2
      _ = r * (2 * D) := by rw [Int.mul_comm D 2]
  rw [h2rD]
  omega

/-- Exact odd-k signless-Laplacian incidence-parity identity (k = 2*r + 1):
    Q + (2 * r + 1) * D - r * Q = Q + r * (2 * D - Q) + D. -/
theorem edge_corona_odd_signless_id (Q D r : Int) :
    Q + (2 * r + 1) * D - r * Q = Q + r * (2 * D - Q) + D := by
  rw [Int.add_mul, Int.one_mul]
  have hev := edge_corona_even_signless_id Q D r
  omega

/-- Dimension balance across all corona, neighborhood-corona, and edge-corona
    reductions for k >= 2: n + m*(k - 2) + 2*m = n + m*k. -/
theorem corona_block_dim_balance (n m k : Nat) (hk : 2 <= k) :
    n + m * (k - 2) + 2 * m = n + m * k := by
  have hk2 : k = (k - 2) + 2 := by omega
  conv => rhs; rw [hk2]
  rw [Nat.mul_add, Nat.mul_comm m 2]
  omega

end CoronaSNFCore

/-! ### Exhaustive Constructive Axiom Audit (0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool) -/
#print axioms CoronaSNFCore.iter_corona_geom_sum
#print axioms CoronaSNFCore.iter_corona_vertex_count
#print axioms CoronaSNFCore.star_sat_det_identity
#print axioms CoronaSNFCore.star_sat_div_chain
#print axioms CoronaSNFCore.master_U_det_identity
#print axioms CoronaSNFCore.adj_clique_corona_poly
#print axioms CoronaSNFCore.signless_empty_corona_invariance
#print axioms CoronaSNFCore.signless_clique_corona_tl_reduce
#print axioms CoronaSNFCore.signless_clique_corona_tr_expand
#print axioms CoronaSNFCore.bezout_coprime_row_elim
#print axioms CoronaSNFCore.bezout_unimodular_step
#print axioms CoronaSNFCore.edge_corona_even_lap_id
#print axioms CoronaSNFCore.edge_corona_odd_lap_id
#print axioms CoronaSNFCore.edge_corona_even_signless_id
#print axioms CoronaSNFCore.edge_corona_odd_signless_id
#print axioms CoronaSNFCore.corona_block_dim_balance
