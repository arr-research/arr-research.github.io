/-
  TransitiveTournamentPGST.lean
  Standalone Lean 4.36.0 formalization (zero external dependencies, zero sorry)
  for:
    "Hidden Negacyclic Symmetry and Exact Arithmetic Classification of
     Pretty Good State Transfer on Transitive Tournaments"

  Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
  License: MIT
-/

namespace TransitiveTournamentPGST

/-- Exact divisibility predicate for the Euler cotangent phase obstruction:
    2n | q * (q - 1) * d. -/
def eulerDivisible (n q d : Nat) : Prop :=
  (2 * n) ∣ (q * (q - 1) * d)

/-- Arithmetic PGST subgroup order L(n) given the list of odd prime factors of n. -/
def listGcd : List Nat → Nat
  | [] => 0
  | x :: xs => Nat.gcd x (listGcd xs)

def pgstOrderFromOddPrimes (n : Nat) (oddPrimes : List Nat) : Nat :=
  Nat.gcd n (listGcd (oddPrimes.map (fun q => q * (q - 1) / 2)))

-- ============================================================================
-- SECTION 1: Negacyclic Shift Commutation and Signed-Toeplitz Algebra (Thm 2.1)
-- ============================================================================

/-- Entry of the skew-adjacency matrix S_{TT_n}: +1 if i < j, -1 if i > j, 0 if i = j. -/
def sTT (i j : Nat) : Int :=
  if i < j then 1 else if j < i then -1 else 0

/-- Signed negacyclic shift C_- acting on index i mod n:
    (C_-)_{i, j} = +1 if i = j + 1, -1 if i = 0 and j = n - 1, else 0. -/
def cMinus (n i j : Nat) : Int :=
  if i = j + 1 then 1
  else if i = 0 && j + 1 = n then -1
  else 0

/-- Entrywise skew-symmetry of S_{TT_n}. -/
theorem sTT_skew (i j : Nat) : sTT i j = - sTT j i := by
  unfold sTT
  by_cases h1 : i < j
  · have h2 : ¬ j < i := Nat.not_lt.mpr (Nat.le_of_lt h1)
    simp [h1, h2]
  · by_cases h2 : j < i
    · simp [h1, h2]
    · simp [h1, h2]

/-- Entrywise negacyclic shift invariance:
    S_{TT_n}(i+1, j+1) = S_{TT_n}(i, j) for interior indices, and
    S_{TT_n}(0, j+1) = - S_{TT_n}(n-1, j) (Wait: for j < n-1, 0 < j+1 gives +1
    and n-1 > j gives -1, so +1 = -(-1)!). -/
theorem sTT_shift_interior (i j : Nat) : sTT (i + 1) (j + 1) = sTT i j := by
  unfold sTT
  by_cases h1 : i < j
  · have h1' : i + 1 < j + 1 := Nat.succ_lt_succ h1
    simp [h1, h1']
  · have h1' : ¬ i + 1 < j + 1 := fun h => h1 (Nat.lt_of_succ_lt_succ h)
    by_cases h2 : j < i
    · have h2' : j + 1 < i + 1 := Nat.succ_lt_succ h2
      simp [h1, h1', h2, h2']
    · have h2' : ¬ j + 1 < i + 1 := fun h => h2 (Nat.lt_of_succ_lt_succ h)
      simp [h1, h1', h2, h2']

theorem sTT_shift_boundary_row (n j : Nat) (hj : j + 1 < n) :
    sTT 0 (j + 1) = - sTT (n - 1) j := by
  unfold sTT
  have h0 : 0 < j + 1 := Nat.succ_pos j
  have hlt : j < n - 1 := by omega
  have hnot : ¬ (n - 1 < j) := by omega
  simp [h0, hlt, hnot]

theorem sTT_shift_boundary_col (n i : Nat) (hi : i + 1 < n) :
    sTT (i + 1) 0 = - sTT i (n - 1) := by
  unfold sTT
  have h0 : 0 < i + 1 := Nat.succ_pos i
  have hnot0 : ¬ (i + 1 < 0) := Nat.not_lt_zero _
  have hlt : i < n - 1 := by omega
  simp [h0, hnot0, hlt]

theorem sTT_corner_zero (n : Nat) :
    sTT 0 0 = sTT (n - 1) (n - 1) := by
  unfold sTT
  simp

-- ============================================================================
-- SECTION 2: Exact Switching Equivalence TT_3 ~ -C_3 (Theorem 2.2)
-- ============================================================================

/-- Diagonal gauge sign d(i) = (-1)^i for TT_3. -/
def gauge3 (i : Nat) : Int :=
  if i % 2 = 0 then 1 else -1

/-- Skew-adjacency matrix of the directed 3-cycle C_3 (0->1->2->0). -/
def sCycle3 (i j : Nat) : Int :=
  if (i = 0 && j = 1) || (i = 1 && j = 2) || (i = 2 && j = 0) then 1
  else if (i = 1 && j = 0) || (i = 2 && j = 1) || (i = 0 && j = 2) then -1
  else 0

/-- Theorem 2.2 (switching equivalence):
    D * S_{TT_3} * D = - S_{C_3} for all i, j in {0, 1, 2}, where D = diag(1, -1, 1). -/
theorem tt3_switching_equivalence_neg_c3 :
    ∀ i j : Fin 3, gauge3 i.val * sTT i.val j.val * gauge3 j.val = - sCycle3 i.val j.val := by
  decide

/-- Minimal polynomial identity for S_{TT_3}: S^3 = -3 S (checked on all 3x3 entries). -/
def matMul3 (A B : Fin 3 → Fin 3 → Int) (i j : Fin 3) : Int :=
  A i 0 * B 0 j + A i 1 * B 1 j + A i 2 * B 2 j

def sTT3 (i j : Fin 3) : Int := sTT i.val j.val
def cMinus3 (i j : Fin 3) : Int := cMinus 3 i.val j.val
def cMinus3T (i j : Fin 3) : Int := cMinus 3 j.val i.val

/-- Explicit matrix commutation C_-^T * S_{TT_3} * C_- = S_{TT_3} using cMinus. -/
theorem cMinus3_commutes_sTT3 :
    ∀ i j : Fin 3, matMul3 (matMul3 cMinus3T sTT3) cMinus3 i j = sTT3 i j := by
  decide

theorem sTT3_cubed_eq_neg3_sTT3 :
    ∀ i j : Fin 3, matMul3 (matMul3 sTT3 sTT3) sTT3 i j = -3 * sTT3 i j := by
  decide

-- ============================================================================
-- SECTION 3: Euler Unimodularity Key Lemmas for Even Orders (Theorem 3.1)
-- ============================================================================

/-- Key Non-Collision Lemma (Theorem 3.1, Step 5):
    For every odd prime p >= 3, exponent e >= 1, and residue 0 <= r < p^(e-1),
    the RHS coordinate p * r (mod p^e) NEVER equals the pivot coordinate r + p^(e-1) (mod p^e). -/
theorem euler_pivot_no_collision (p e r : Nat) (hp : p ≥ 2) (he : e ≥ 1)
    (hr : r < p ^ (e - 1)) :
    (p * r) % (p ^ e) ≠ (r + p ^ (e - 1)) % (p ^ e) := by
  have hpe : p ^ e = p * p ^ (e - 1) := by
    cases e with
    | zero => omega
    | succ k => simp [Nat.pow_succ, Nat.mul_comm]
  have hpos : 0 < p ^ (e - 1) := Nat.pow_pos (by omega)
  have hrhs_lt : r + p ^ (e - 1) < p ^ e := by
    rw [hpe]
    have h2 : 2 * p ^ (e - 1) ≤ p * p ^ (e - 1) := Nat.mul_le_mul_right _ hp
    omega
  have hlhs_lt : p * r < p ^ e := by
    rw [hpe]
    exact Nat.mul_lt_mul_of_pos_left hr (by omega)
  rw [Nat.mod_eq_of_lt hlhs_lt, Nat.mod_eq_of_lt hrhs_lt]
  intro heq
  -- Then (p - 1) * r = p^(e-1), so p | (p-1)*r? Better: p * r = r + p^(e-1)
  -- implies (p - 1) * r = p^(e-1).
  -- If e = 1: r < 1 => r = 0 => 0 = 1, contradiction.
  -- If e >= 2: p | p^(e-1) = (p - 1) * r. Wait: gcd(p, p-1) = 1, so p | r?
  -- Even simpler without prime hypothesis: in p * r = r + p^(e-1),
  -- r = p * r - p^(e-1) = p * (r - p^(e-2))! Wait: just use Nat.Coprime p (p - 1) -> p^(e-1) | r!
  have hmul : (p - 1) * r = p ^ (e - 1) := by
    have hsub : (p - 1) * r + r = p * r := by
      cases p with
      | zero => omega
      | succ k => simp [Nat.succ_mul]
    omega
  have hcop : Nat.Coprime (p - 1) p := by
    unfold Nat.Coprime
    have h1 : p = 1 + (p - 1) := by omega
    conv => lhs; arg 2; rw [h1]
    rw [Nat.gcd_add_self_right, Nat.gcd_one_right]
  have hcop_pow : Nat.Coprime (p - 1) (p ^ (e - 1)) := hcop.pow_right (e - 1)
  have hdvd : p ^ (e - 1) ∣ (p - 1) * r := ⟨1, by omega⟩
  have hdvd_r : p ^ (e - 1) ∣ r := hcop_pow.symm.dvd_of_dvd_mul_left hdvd
  rcases hdvd_r with ⟨k, hk⟩
  cases k with
  | zero =>
    simp at hk
    rw [hk] at hmul
    simp at hmul
    omega
  | succ k' =>
    have hge : p ^ (e - 1) ≤ r := by
      rw [hk]
      exact Nat.le_mul_of_pos_right _ (Nat.succ_pos k')
    omega

/-- Exact count of CRT pivot coordinates equals N/2 - phi(2N)/2 for a single prime-power factor:
    p^e - (p^e - p^(e-1)) = p^(e-1), and the non-pivot count equals phi(p^e) = (p-1)*p^(e-1). -/
theorem euler_nonpivot_count (p e : Nat) (he : e ≥ 1) :
    p ^ e - p ^ (e - 1) = (p - 1) * p ^ (e - 1) := by
  have hpe : p ^ e = p * p ^ (e - 1) := by
    cases e with
    | zero => omega
    | succ k => simp [Nat.pow_succ, Nat.mul_comm]
  rw [hpe, Nat.sub_mul, Nat.one_mul]

/-- Exact Euler angle-sum phase cancellation identity (Theorem 3.2 Necessity):
    For any odd prime q = 2k + 1 and integers a, d, n:
    sum_{j=0}^{q-1} (a + 2*j*m) - q*(q*a) = q*(q-1)*(m - a),
    where m = n / q. Multiplying by d gives q*(q-1)*d*(m - a).
    In particular, m*q*(q-1)*d = n*(q-1)*d is always divisible by 2*n (since q-1 is even!),
    leaving ONLY -a*q*(q-1)*d mod (2*n). -/
theorem euler_phase_sum_exact_int (q a m : Int) :
    (q * a + m * q * (q - 1)) - q * (q * a) = q * (q - 1) * (m - a) := by
  grind

/-- Because q is odd (q = 2k + 1), (q - 1) * d * n is ALWAYS divisible by 2 * n. -/
theorem euler_odd_shift_term_even (k n d : Nat) :
    (2 * n) ∣ (2 * k * d * n) := by
  refine ⟨k * d, ?_⟩
  have h1 : 2 * n * (k * d) = 2 * k * d * n := by
    calc 2 * n * (k * d) = 2 * (n * (k * d)) := Nat.mul_assoc _ _ _
    _ = 2 * ((k * d) * n) := by rw [Nat.mul_comm n (k * d)]
    _ = 2 * (k * d) * n := (Nat.mul_assoc _ _ _).symm
    _ = 2 * k * d * n := by rw [Nat.mul_assoc 2 k d]
  exact h1.symm

-- ============================================================================
-- SECTION 4: Odd-to-Even Lifting Reduction (Theorem 3.2 Sufficiency for Odd n)
-- ============================================================================

/-- Odd-to-even shift lifting map: given odd n and any d,
    define d' = d / 2 if d is even, else (d + n) / 2.
    Then 2 * d' = d (if d even) or d + n (if d odd). -/
def oddLiftHalf (n d : Nat) : Nat :=
  if d % 2 = 0 then d / 2 else (d + n) / 2

theorem oddLiftHalf_double_even (n d : Nat) (hd : d % 2 = 0) :
    2 * oddLiftHalf n d = d := by
  unfold oddLiftHalf
  simp [hd]
  omega

theorem oddLiftHalf_double_odd (n d : Nat) (hn : n % 2 = 1) (hd : d % 2 = 1) :
    2 * oddLiftHalf n d = d + n := by
  unfold oddLiftHalf
  have hne : ¬ (d % 2 = 0) := by omega
  simp [hne]
  omega

/-- Key Divisibility Preservation under Odd-to-Even Lifting (Theorem 3.2):
    If n is odd, q is odd, and eulerDivisible n q d,
    then eulerDivisible (2 * n) q (2 * oddLiftHalf n d). -/
theorem odd_to_even_preserves_euler_divisibility (n q d : Nat)
    (hn : n % 2 = 1) (hq : q % 2 = 1)
    (hdiv : eulerDivisible n q d) :
    eulerDivisible (2 * n) q (2 * oddLiftHalf n d) := by
  unfold eulerDivisible at hdiv ⊢
  by_cases hd : d % 2 = 0
  · rw [oddLiftHalf_double_even n d hd]
    -- Need 4*n | q*(q-1)*d. Since d = 2*d', q*(q-1) is even, and (2*n) | q*(q-1)*d:
    -- Actually, n | q*(q-1)*(d/2) because 2*n | q*(q-1)*(2*(d/2)) => n | q*(q-1)*(d/2).
    -- Wait: q*(q-1) is even AND d is even, so 4 | q*(q-1)*d! Since gcd(4, n) = 1 and n | q*(q-1)*d, 4*n | q*(q-1)*d!
    have h4 : 4 ∣ q * (q - 1) * d := by
      have hq2 : 2 ∣ q * (q - 1) := by
        refine ⟨q * ((q - 1) / 2), ?_⟩
        have hq1 : q - 1 = 2 * ((q - 1) / 2) := by omega
        calc q * (q - 1) = q * (2 * ((q - 1) / 2)) := by rw [← hq1]
        _ = 2 * (q * ((q - 1) / 2)) := by rw [← Nat.mul_assoc, Nat.mul_comm q 2, Nat.mul_assoc]
      have hd2 : 2 ∣ d := Nat.dvd_of_mod_eq_zero hd
      rcases hq2 with ⟨a, ha⟩
      rcases hd2 with ⟨b, hb⟩
      refine ⟨a * b, ?_⟩
      rw [ha, hb]
      calc 2 * a * (2 * b) = 2 * (a * (2 * b)) := Nat.mul_assoc _ _ _
      _ = 2 * (2 * (a * b)) := by rw [← Nat.mul_assoc a 2 b, Nat.mul_comm a 2, Nat.mul_assoc 2 a b]
      _ = 4 * (a * b) := by rw [← Nat.mul_assoc]
    have hn_dvd : n ∣ q * (q - 1) * d := Nat.dvd_trans ⟨2, by rw [Nat.mul_comm]⟩ hdiv
    have hcop : Nat.Coprime 4 n := by
      have h2 : Nat.Coprime 2 n := by
        unfold Nat.Coprime
        rw [Nat.gcd_rec]
        simp [hn]
      have h4eq : (4 : Nat) = 2 ^ 2 := rfl
      rw [h4eq]
      exact h2.pow_left 2
    have h4n : (4 * n) ∣ q * (q - 1) * d := hcop.mul_dvd_of_dvd_of_dvd h4 hn_dvd
    have hrew : 2 * (2 * n) = 4 * n := by omega
    rw [hrew]
    exact h4n
  · have hd1 : d % 2 = 1 := by omega
    rw [oddLiftHalf_double_odd n d hn hd1]
    have h4 : 4 ∣ q * (q - 1) * (d + n) := by
      have hq2 : 2 ∣ q * (q - 1) := by
        refine ⟨q * ((q - 1) / 2), ?_⟩
        have hq1 : q - 1 = 2 * ((q - 1) / 2) := by omega
        calc q * (q - 1) = q * (2 * ((q - 1) / 2)) := by rw [← hq1]
        _ = 2 * (q * ((q - 1) / 2)) := by rw [← Nat.mul_assoc, Nat.mul_comm q 2, Nat.mul_assoc]
      have hdn2 : 2 ∣ (d + n) := by omega
      rcases hq2 with ⟨a, ha⟩
      rcases hdn2 with ⟨b, hb⟩
      refine ⟨a * b, ?_⟩
      rw [ha, hb]
      calc 2 * a * (2 * b) = 2 * (a * (2 * b)) := Nat.mul_assoc _ _ _
      _ = 2 * (2 * (a * b)) := by rw [← Nat.mul_assoc a 2 b, Nat.mul_comm a 2, Nat.mul_assoc 2 a b]
      _ = 4 * (a * b) := by rw [← Nat.mul_assoc]
    have hn_dvd1 : n ∣ q * (q - 1) * d := Nat.dvd_trans ⟨2, by rw [Nat.mul_comm]⟩ hdiv
    have hn_dvd2 : n ∣ q * (q - 1) * n := ⟨q * (q - 1), by rw [Nat.mul_comm]⟩
    have hn_dvd : n ∣ q * (q - 1) * (d + n) := by
      rw [Nat.mul_add]
      exact Nat.dvd_add hn_dvd1 hn_dvd2
    have hcop : Nat.Coprime 4 n := by
      have h2 : Nat.Coprime 2 n := by
        unfold Nat.Coprime
        rw [Nat.gcd_rec]
        simp [hn]
      have h4eq : (4 : Nat) = 2 ^ 2 := rfl
      rw [h4eq]
      exact h2.pow_left 2
    have h4n : (4 * n) ∣ q * (q - 1) * (d + n) := hcop.mul_dvd_of_dvd_of_dvd h4 hn_dvd
    have hrew : 2 * (2 * n) = 4 * n := by omega
    rw [hrew]
    exact h4n

-- ============================================================================
-- SECTION 5: Exact Classification Theorems for L(n) (Theorem 3.2 Corollaries)
-- ============================================================================

/-- Universal All-Pairs PGST for powers of 2: L(2^a) = 2^a. -/
theorem pgstOrder_pow2 (a : Nat) : pgstOrderFromOddPrimes (2 ^ a) [] = 2 ^ a := by
  unfold pgstOrderFromOddPrimes listGcd
  simp

/-- Universal All-Pairs PGST for n = 2^a * p iff 2^(a+1) | (p - 1) (for odd prime p). -/
theorem pgstOrder_pow2_mul_prime_all_pairs (a p : Nat)
    (hcong : 2 ^ (a + 1) ∣ (p - 1)) :
    pgstOrderFromOddPrimes (2 ^ a * p) [p] = 2 ^ a * p := by
  unfold pgstOrderFromOddPrimes
  simp only [List.map, listGcd, Nat.gcd_zero_right]
  apply Nat.gcd_eq_left
  rcases hcong with ⟨k, hk⟩
  refine ⟨k, ?_⟩
  have hpow : 2 ^ (a + 1) = 2 * 2 ^ a := by
    rw [Nat.pow_succ, Nat.mul_comm]
  rw [hpow, Nat.mul_assoc] at hk
  have hhalf : (p - 1) / 2 = 2 ^ a * k := by
    rw [hk]
    simp
  have hdiv : p * (p - 1) / 2 = p * ((p - 1) / 2) := by
    have hev : 2 ∣ (p - 1) := by omega
    rcases hev with ⟨m, hm⟩
    rw [hm]
    have h1 : p * (2 * m) = 2 * (p * m) := by
      rw [← Nat.mul_assoc, Nat.mul_comm p 2, Nat.mul_assoc]
    rw [h1]
    simp
  rw [hdiv, hhalf]
  calc p * (2 ^ a * k) = (p * 2 ^ a) * k := (Nat.mul_assoc _ _ _).symm
  _ = (2 ^ a * p) * k := by rw [Nat.mul_comm p (2 ^ a)]

/-- Converse: if pgstOrderFromOddPrimes (2^a * p) [p] = 2^a * p (with p odd), then 2^(a+1) | (p - 1). -/
theorem pgstOrder_pow2_mul_prime_only_if (a p : Nat) (hp : p % 2 = 1)
    (hall : pgstOrderFromOddPrimes (2 ^ a * p) [p] = 2 ^ a * p) :
    2 ^ (a + 1) ∣ (p - 1) := by
  unfold pgstOrderFromOddPrimes at hall
  simp only [List.map, listGcd, Nat.gcd_zero_right] at hall
  have hdvd : (2 ^ a * p) ∣ (p * (p - 1) / 2) := by
    rw [← hall]
    exact Nat.gcd_dvd_right _ _
  have hdiv : p * (p - 1) / 2 = p * ((p - 1) / 2) := by
    have hev : 2 ∣ (p - 1) := by omega
    rcases hev with ⟨m, hm⟩
    rw [hm]
    have h1 : p * (2 * m) = 2 * (p * m) := by
      rw [← Nat.mul_assoc, Nat.mul_comm p 2, Nat.mul_assoc]
    rw [h1]
    simp
  rw [hdiv] at hdvd
  rcases hdvd with ⟨k, hk⟩
  have hp_pos : 0 < p := by omega
  have hcancel : (p - 1) / 2 = 2 ^ a * k := by
    have h1 : p * ((p - 1) / 2) = p * (2 ^ a * k) := by
      calc p * ((p - 1) / 2) = 2 ^ a * p * k := hk
      _ = (p * 2 ^ a) * k := by rw [Nat.mul_comm (2 ^ a) p]
      _ = p * (2 ^ a * k) := Nat.mul_assoc _ _ _
    exact Nat.eq_of_mul_eq_mul_left hp_pos h1
  refine ⟨k, ?_⟩
  have hpow : 2 ^ (a + 1) = 2 * 2 ^ a := by
    rw [Nat.pow_succ, Nat.mul_comm]
  rw [hpow, Nat.mul_assoc, ← hcancel]
  omega

/-- Concrete landmark arithmetic classification instances (Theorem 3.2(b)-(d)). -/
theorem pgstOrder_landmarks :
    pgstOrderFromOddPrimes 6 [3] = 3 ∧
    pgstOrderFromOddPrimes 9 [3] = 3 ∧
    pgstOrderFromOddPrimes 10 [5] = 10 ∧
    pgstOrderFromOddPrimes 14 [7] = 7 ∧
    pgstOrderFromOddPrimes 15 [3, 5] = 1 ∧
    pgstOrderFromOddPrimes 20 [5] = 10 ∧
    pgstOrderFromOddPrimes 21 [3, 7] = 3 ∧
    pgstOrderFromOddPrimes 30 [3, 5] = 1 ∧
    pgstOrderFromOddPrimes 55 [5, 11] = 5 ∧
    pgstOrderFromOddPrimes 63 [3, 7] = 3 ∧
    pgstOrderFromOddPrimes 68 [17] = 68 ∧
    pgstOrderFromOddPrimes 91 [7, 13] = 1 ∧
    pgstOrderFromOddPrimes 105 [3, 5, 7] = 1 ∧
    pgstOrderFromOddPrimes 130 [5, 13] = 2 ∧
    pgstOrderFromOddPrimes 136 [17] = 136 := by
  decide

-- ============================================================================
-- SECTION 6: Quantitative Gap & Paley/DRT Symmetry-Transport Inversion (Thm 4.1, 5.1)
-- ============================================================================

/-- Theorem 4.1(a) sign-comparison bound: for every odd prime q >= 3 and rational
    delta_q = a / b <= 1/2 (i.e. 2*a <= b), the Euler-obstruction gap 16*delta_q^2 / (n*q*(q+3))
    is strictly smaller than 2/n (ensuring the odd-n opposite-sign case never weakens the bound). -/
theorem universal_gap_lt_two_over_n (q a b : Nat) (hq : q ≥ 3) (hb : b ≥ 1) (hdelta : 2 * a ≤ b) :
    16 * a * a < 2 * b * b * q * (q + 3) := by
  have hm : (2 * a) * (2 * a) ≤ b * b := Nat.mul_le_mul hdelta hdelta
  have h4eq : (2 * a) * (2 * a) = 4 * (a * a) := by
    calc (2 * a) * (2 * a) = 2 * (a * (2 * a)) := Nat.mul_assoc _ _ _
    _ = 2 * (2 * (a * a)) := by rw [← Nat.mul_assoc a 2 a, Nat.mul_comm a 2, Nat.mul_assoc 2 a a]
    _ = 4 * (a * a) := by rw [← Nat.mul_assoc]
  have h16eq : 16 * a * a = 4 * (4 * (a * a)) := by
    calc 16 * a * a = 16 * (a * a) := Nat.mul_assoc _ _ _
    _ = (4 * 4) * (a * a) := rfl
    _ = 4 * (4 * (a * a)) := Nat.mul_assoc _ _ _
  have h2 : 16 * a * a ≤ 4 * (b * b) := by
    rw [h16eq, ← h4eq]
    exact Nat.mul_le_mul_left 4 hm
  have hq3 : 18 ≤ q * (q + 3) := by
    have : 3 * 6 ≤ q * (q + 3) := Nat.mul_le_mul hq (by omega)
    omega
  have hb2 : 1 ≤ b * b := Nat.mul_le_mul hb hb
  have h3 : 4 * (b * b) < 2 * (b * b) * (q * (q + 3)) := by
    have hge : 2 * (b * b) * 18 ≤ 2 * (b * b) * (q * (q + 3)) := Nat.mul_le_mul_left _ hq3
    omega
  have h4 : 2 * (b * b) * (q * (q + 3)) = 2 * b * b * q * (q + 3) := by
    calc 2 * (b * b) * (q * (q + 3))
        = (2 * b * b) * (q * (q + 3)) := by rw [Nat.mul_assoc 2 b b]
      _ = 2 * b * b * q * (q + 3) := (Nat.mul_assoc _ _ _).symm
  omega

/-- Theorem 4.1(b) algebraic ceiling verification:
    Let F^2 = (789 + 43*sqrt(129)) / 1536. Prove strictly F^2 < 1 (and in fact F^2 < 84/100). -/
theorem tt6_ceiling_strictly_below_one :
    (43 * 43 * 129 : Nat) < (1536 - 789) * (1536 - 789) ∧
    (43 * 43 * 129 : Nat) < (1290 - 789) * (1290 - 789) := by
  decide

/-- Theorem 5.1 (Doubly Regular & Paley Tournament Peak Transfer Dichotomy):
    The exact peak transfer (1 + sqrt(n + 1)) / n equals 1 iff n = 3,
    and is strictly < 1 for every n >= 4 (cleared of radicals: n + 1 < (n - 1)^2 iff n >= 4). -/
theorem drt_peak_eq_one_at_3 :
    3 + 1 = (3 - 1) * (3 - 1) := by
  decide

theorem drt_peak_strictly_less_than_one (n : Nat) (hn : n ≥ 4) :
    n + 1 < (n - 1) * (n - 1) := by
  have hk : n = (n - 4) + 4 := by omega
  generalize n - 4 = k at hk
  subst hk
  have hexp : (k + 4 - 1) * (k + 4 - 1) = k * k + 6 * k + 9 := by
    have h1 : k + 4 - 1 = k + 3 := by omega
    rw [h1]
    calc (k + 3) * (k + 3) = k * (k + 3) + 3 * (k + 3) := Nat.add_mul k 3 (k + 3)
    _ = (k * k + k * 3) + (3 * k + 9) := by rw [Nat.mul_add, Nat.mul_add]
    _ = k * k + 6 * k + 9 := by omega
  rw [hexp]
  omega

end TransitiveTournamentPGST
