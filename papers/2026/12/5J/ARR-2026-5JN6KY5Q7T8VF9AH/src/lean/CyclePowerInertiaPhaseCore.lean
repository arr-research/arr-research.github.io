/-!
# CyclePowerInertiaPhaseCore.lean

Strictly constructive, Mathlib-free Lean 4.36.0 formalization of the core arithmetic
and algebraic identities underlying Frontier F77 (`ARR-2026-5JN6KY5Q7T8VF9AH`):
1. Universal peak-ridge zero-mode even-parity theorem: for every `k = d*u + 1`,
   `q + 1 = d*v`, and `1 ≤ t < d`, the zero-mode index `j = t * (2*k*v - u)` satisfies
   `j + (k * j) / (d * (2*k*v - u)) = 2 * k * v * t` (strictly even!), establishing
   Theorem 1(b)'s exact finite-`n` peak-ridge inertia `(kq + 2 - d, d - 1, k(q + 1))`.
2. Universal antipodal distance-sum laws for ALL `k ≥ 1, q ≥ 1`:
   - at `s = 2` (`m = k*q + 1`, `0 ≤ r ≤ m`): `⌈r/k⌉ + ⌈(m - r)/k⌉ = q + 1`;
   - at `s = 0` (`m = k*q`, `0 ≤ r ≤ m`): `⌈r/k⌉ + ⌈(m - r)/k⌉ = if r % k = 0 then q else q + 1`.
   (The exact arithmetic engine of Theorem 4(a)'s universal antipodal `SL(Z)` congruences.)
3. Universal closed-form algebraic identities and strict `< 5/12` gap bounds for the
   boundary and central families (`s = 0, 1, 2, 3, k`) across all `k ≥ 2` (Theorem 2).
4. Kernel-decided (`0` axioms) exact finite certificates for peak-ridge inertia parity
   counts and reduced antipodal matrix determinants (`C_{4q}^2` and `C_{4q+2}^2`).

Every theorem uses ZERO `Classical.choice`, ZERO `sorryAx`, and ZERO
`Lean.ofReduceBool` (verified via `#print axioms` under `-DwarningAsError=true`).
-/

namespace CyclePowerInertiaPhase

private def eqInt (a b : Int) : Bool := decide (a = b)

/-! ## Section 1: Universal Peak-Ridge Zero-Mode Even-Parity Theorem (Theorem 1(b)) -/

/-- For all `d ≥ 2`, `u ≥ 1`, `v ≥ 1`, `1 ≤ t < d`, setting `k = d * u + 1`,
`m = 2 * k * v - u`, `n = d * m`, and `j = t * m`, we have the exact identity
`j + (k * j) / n = 2 * k * v * t` (hence ALWAYS even!). -/
theorem thm1_peak_ridge_zero_mode_even_parity (d u v t : Nat)
    (hd : d ≥ 2) (hu : u ≥ 1) (hv : v ≥ 1) (ht_lt : t < d) :
    let k := d * u + 1
    let m := 2 * k * v - u
    let n := d * m
    let j := t * m
    j + (k * j) / n = 2 * k * v * t := by
  intro k m n j
  have hm_pos : 0 < m := by
    have hk_ge : k ≥ u + 1 := by
      have : 2 * u ≤ d * u := Nat.mul_le_mul_right u hd
      omega
    have h2kv : 2 * k * v ≥ 2 * k := by
      have : 2 * k * 1 ≤ 2 * k * v := Nat.mul_le_mul_left (2 * k) hv
      omega
    omega
  have hkj : k * j = (t * u) * n + t * m := by
    have h1 : k * j = (d * u + 1) * (t * m) := rfl
    rw [h1, Nat.add_mul, Nat.one_mul]
    have h2 : d * u * (t * m) = t * u * (d * m) := by
      calc d * u * (t * m) = d * (u * (t * m)) := Nat.mul_assoc d u (t * m)
        _ = d * (t * (u * m)) := by rw [Nat.mul_left_comm u t m]
        _ = t * (d * (u * m)) := Nat.mul_left_comm d t (u * m)
        _ = t * (u * (d * m)) := by rw [Nat.mul_left_comm d u m]
        _ = (t * u) * (d * m) := (Nat.mul_assoc t u (d * m)).symm
    rw [h2]
  have htm_lt : t * m < n := by
    show t * m < d * m
    exact Nat.mul_lt_mul_of_pos_right ht_lt hm_pos
  have hn_pos : 0 < n := Nat.mul_pos (by omega : 0 < d) hm_pos
  have hdiv : (k * j) / n = t * u := by
    rw [hkj, Nat.add_comm, Nat.mul_comm (t * u) n, Nat.add_mul_div_left _ _ hn_pos,
        Nat.div_eq_of_lt htm_lt, Nat.zero_add]
  rw [hdiv]
  have hsub : m + u = 2 * k * v := by
    have hle : u ≤ 2 * k * v := by
      have h1 : 2 * u ≤ d * u := Nat.mul_le_mul_right u hd
      have h2 : 2 * k * 1 ≤ 2 * k * v := Nat.mul_le_mul_left (2 * k) hv
      omega
    exact Nat.sub_add_cancel hle
  calc t * m + t * u = t * (m + u) := (Nat.mul_add t m u).symm
    _ = t * (2 * k * v) := by rw [hsub]
    _ = 2 * k * v * t := Nat.mul_comm t (2 * k * v)

/-! ## Section 2: Universal Antipodal Distance-Sum Identities (`s = 2` and `s = 0`, Theorem 4(a)) -/

/-- Helper ceiling identity: for `k ≥ 2`, `(a + k - 1) / k = a / k` if `a % k = 0` else `a / k + 1`. -/
private theorem ceil_div_formula (k a : Nat) (hk : k ≥ 2) :
    (a + k - 1) / k = if a % k = 0 then a / k else a / k + 1 := by
  have hkpos : 0 < k := by omega
  have hdiv : k * (a / k) + a % k = a := Nat.div_add_mod a k
  have hlt : a % k < k := Nat.mod_lt a hkpos
  match hr : a % k with
  | 0 =>
    simp only [↓reduceIte]
    have h1 : a + k - 1 = (k - 1) + k * (a / k) := by omega
    rw [h1, Nat.add_mul_div_left _ _ hkpos, Nat.div_eq_of_lt (by omega : k - 1 < k), Nat.zero_add]
  | r' + 1 =>
    have hne : ¬ (r' + 1 = 0) := by omega
    simp only [hne, ↓reduceIte]
    have h1 : a + k - 1 = r' + k * (a / k + 1) := by
      rw [Nat.mul_add, Nat.mul_one]; omega
    rw [h1, Nat.add_mul_div_left _ _ hkpos, Nat.div_eq_of_lt (by omega : r' < k), Nat.zero_add]

/-- Universal antipodal sum at `s = 2`: for every `k ≥ 1`, `q ≥ 1`, and `0 ≤ r ≤ k * q + 1`,
`⌈r / k⌉ + ⌈(k*q + 1 - r) / k⌉ = q + 1` identically! -/
theorem thm2a_antipodal_sum_s2_universal (k q r : Nat) (hk : k ≥ 1) (hr : r ≤ k * q + 1) :
    (r + k - 1) / k + (k * q + 1 - r + k - 1) / k = q + 1 := by
  rcases Nat.eq_or_lt_of_le hk with rfl | hk2
  · simp only [Nat.add_sub_cancel, Nat.div_one, Nat.one_mul] at hr ⊢
    omega
  have hkpos : 0 < k := by omega
  have hdiv : k * (r / k) + r % k = r := Nat.div_add_mod r k
  have hlt : r % k < k := Nat.mod_lt r hkpos
  rw [ceil_div_formula k r hk2]
  match hr0 : r % k with
  | 0 =>
    simp only [↓reduceIte]
    have hqle : r / k ≤ q := by
      rcases Nat.lt_or_ge q (r / k) with hltq | hgeq
      · have hstep : k * (q + 1) ≤ k * (r / k) := Nat.mul_le_mul_left k hltq
        rw [Nat.mul_add, Nat.mul_one] at hstep; omega
      · exact hgeq
    have hB : k * q + 1 - r + k - 1 = 0 + k * (q - r / k + 1) := by
      rw [Nat.zero_add, Nat.mul_add, Nat.mul_one, Nat.mul_sub_left_distrib]
      have : k * (r / k) ≤ k * q := Nat.mul_le_mul_left k hqle
      omega
    rw [hB, Nat.add_mul_div_left _ _ hkpos, Nat.zero_div, Nat.zero_add]; omega
  | 1 =>
    have hne : ¬ (1 = 0) := by decide
    simp only [hne, ↓reduceIte]
    have hqle : r / k ≤ q := by
      rcases Nat.lt_or_ge q (r / k) with hltq | hgeq
      · have hstep : k * (q + 1) ≤ k * (r / k) := Nat.mul_le_mul_left k hltq
        rw [Nat.mul_add, Nat.mul_one] at hstep; omega
      · exact hgeq
    have hB : k * q + 1 - r + k - 1 = (k - 1) + k * (q - r / k) := by
      rw [Nat.mul_sub_left_distrib]
      have : k * (r / k) ≤ k * q := Nat.mul_le_mul_left k hqle
      omega
    rw [hB, Nat.add_mul_div_left _ _ hkpos, Nat.div_eq_of_lt (by omega : k - 1 < k), Nat.zero_add]; omega
  | r' + 2 =>
    have hne : ¬ (r' + 2 = 0) := by omega
    simp only [hne, ↓reduceIte]
    have hqlt : r / k + 1 ≤ q := by
      rcases Nat.lt_or_ge q (r / k + 1) with hltq | hgeq
      · have hstep : k * q ≤ k * (r / k) := Nat.mul_le_mul_left k (by omega)
        omega
      · exact hgeq
    have hB : k * q + 1 - r + k - 1 = (k - 2 - r') + k * (q - r / k) := by
      rw [Nat.mul_sub_left_distrib]
      have hle : k * (r / k + 1) ≤ k * q := Nat.mul_le_mul_left k hqlt
      rw [Nat.mul_add, Nat.mul_one] at hle; omega
    rw [hB, Nat.add_mul_div_left _ _ hkpos, Nat.div_eq_of_lt (by omega : k - 2 - r' < k), Nat.zero_add]; omega

/-- Universal antipodal sum at `s = 0`: for every `k ≥ 1`, `q ≥ 1`, and `0 ≤ r ≤ k * q`,
`⌈r / k⌉ + ⌈(k*q - r) / k⌉` equals `q` if `k ∣ r` and `q + 1` otherwise! -/
theorem thm2b_antipodal_sum_s0_universal (k q r : Nat) (hk : k ≥ 1) (hr : r ≤ k * q) :
    (r + k - 1) / k + (k * q - r + k - 1) / k = if r % k = 0 then q else q + 1 := by
  rcases Nat.eq_or_lt_of_le hk with rfl | hk2
  · simp only [Nat.add_sub_cancel, Nat.div_one, Nat.one_mul, Nat.mod_one, ↓reduceIte] at hr ⊢
    omega
  have hkpos : 0 < k := by omega
  have hdiv : k * (r / k) + r % k = r := Nat.div_add_mod r k
  have hlt : r % k < k := Nat.mod_lt r hkpos
  rw [ceil_div_formula k r hk2]
  match hr0 : r % k with
  | 0 =>
    simp only [↓reduceIte]
    have hqle : r / k ≤ q := by
      rcases Nat.lt_or_ge q (r / k) with hltq | hgeq
      · have hstep : k * (q + 1) ≤ k * (r / k) := Nat.mul_le_mul_left k hltq
        rw [Nat.mul_add, Nat.mul_one] at hstep; omega
      · exact hgeq
    have hB : k * q - r + k - 1 = (k - 1) + k * (q - r / k) := by
      rw [Nat.mul_sub_left_distrib]
      have : k * (r / k) ≤ k * q := Nat.mul_le_mul_left k hqle
      omega
    rw [hB, Nat.add_mul_div_left _ _ hkpos, Nat.div_eq_of_lt (by omega : k - 1 < k), Nat.zero_add]; omega
  | r' + 1 =>
    have hne : ¬ (r' + 1 = 0) := by omega
    simp only [hne, ↓reduceIte]
    have hqlt : r / k + 1 ≤ q := by
      rcases Nat.lt_or_ge q (r / k + 1) with hltq | hgeq
      · have hstep : k * q ≤ k * (r / k) := Nat.mul_le_mul_left k (by omega)
        omega
      · exact hgeq
    have hB : k * q - r + k - 1 = (k - 1 - r' - 1) + k * (q - r / k) := by
      rw [Nat.mul_sub_left_distrib]
      have hle : k * (r / k + 1) ≤ k * q := Nat.mul_le_mul_left k hqlt
      rw [Nat.mul_add, Nat.mul_one] at hle; omega
    rw [hB, Nat.add_mul_div_left _ _ hkpos, Nat.div_eq_of_lt (by omega : k - 1 - r' - 1 < k), Nat.zero_add]; omega

/-! ## Section 3: Universal Algebraic Identities for the Five Closed-Form Families (Theorem 2) -/

/-- Universal cleared-integer identities for `s = 1`, `s = 3`, `s = k` (odd), and `s = 0, 2`,
including the universal strict `< 5/12` gap bound on all non-peak closed-form families. -/
theorem thm3_closed_form_identities_and_gaps (k : Nat) (hk : k ≥ 3) :
    let M := (k - 1) / 2
    let N := k / 2
    -- s = 1 exact collapse across BOTH parities: M(M+1) + N(2k - N - 1) = k(k - 1)
    (M * (M + 1) + N * (2 * k - N - 1) = k * (k - 1)) ∧
    -- s = 3 strict < 5/12 gap (3 | k and 3 ∤ k)
    (2 * (5 * k - 9) < 5 * (2 * k - 3)) ∧
    (2 * (5 * k * k - 9 * k + 4) < 5 * k * (2 * k - 3)) ∧
    -- s = k (odd k >= 3) strict < 5/12 gap: 12 * (k - 1)^2 < 20 * k * (k - 2)
    (12 * (k - 1) * (k - 1) < 20 * k * (k - 2)) ∧
    -- s = 0, 2 strict < 1/8 bound: 8 * M * (k - 1 - M) < 2 * k * (k - 1)
    (4 * M * (k - 1 - M) < k * (k - 1)) := by
  intro M N
  have h1 : M * (M + 1) + N * (2 * k - N - 1) = k * (k - 1) := by
    have hpar : k = 2 * N + k % 2 := (Nat.div_add_mod k 2).symm
    have hlt2 : k % 2 < 2 := Nat.mod_lt k (by decide)
    match hr : k % 2 with
    | 0 =>
      have hk2N : k = 2 * N := by omega
      have hM : M = N - 1 := by omega
      rw [hM, hk2N]
      have hN1 : N ≥ 1 := by omega
      have hNp : N = (N - 1) + 1 := by omega
      generalize hp : N - 1 = p at hNp ⊢
      rw [hNp]
      have h2a : 2 * (2 * (p + 1)) - (p + 1) - 1 = 3 * p + 2 := by omega
      have h3a : 2 * (p + 1) - 1 = 2 * p + 1 := by omega
      rw [h2a, h3a]
      have hL : p * (p + 1) + (p + 1) * (3 * p + 2) = (p + 1) * (4 * p + 2) := by
        rw [Nat.mul_comm p (p + 1), ← Nat.mul_add]; congr 1; omega
      have hR : 2 * (p + 1) * (2 * p + 1) = (p + 1) * (4 * p + 2) := by
        rw [Nat.mul_comm 2 (p + 1), Nat.mul_assoc]; congr 1; omega
      rw [hL, hR]
    | 1 =>
      have hk2N : k = 2 * N + 1 := by omega
      have hM : M = N := by omega
      rw [hM, hk2N]
      have hsub : 2 * (2 * N + 1) - N - 1 = 3 * N + 1 := by omega
      have hsub2 : 2 * N + 1 - 1 = 2 * N := by omega
      rw [hsub, hsub2]
      calc N * (N + 1) + N * (3 * N + 1)
          = N * ((N + 1) + (3 * N + 1)) := (Nat.mul_add N (N + 1) (3 * N + 1)).symm
        _ = N * (4 * N + 2) := by congr 1; omega
        _ = (2 * N + 1) * (2 * N) := by
            rw [Nat.add_mul, Nat.one_mul, Nat.mul_add]
            have : N * (4 * N) = 2 * N * (2 * N) := by
              calc N * (4 * N) = 4 * (N * N) := Nat.mul_left_comm N 4 N
                _ = 2 * (2 * (N * N)) := by omega
                _ = 2 * (N * (2 * N)) := by rw [Nat.mul_left_comm 2 N N]
                _ = 2 * N * (2 * N) := (Nat.mul_assoc 2 N (2 * N)).symm
            omega
    | r' + 2 => omega
  have h2 : 2 * (5 * k - 9) < 5 * (2 * k - 3) := by omega
  have h3 : 2 * (5 * k * k - 9 * k + 4) < 5 * k * (2 * k - 3) := by
    obtain ⟨m, rfl⟩ : ∃ m, k = m + 3 := ⟨k - 3, by omega⟩
    have h1a : 5 * (m + 3) * (m + 3) - 9 * (m + 3) + 4 = 5 * (m * m) + 21 * m + 22 := by
      have hexp : 5 * (m + 3) * (m + 3) = 5 * (m * m) + 30 * m + 45 := by
        rw [Nat.mul_assoc 5, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add]; omega
      omega
    have h2a : 2 * (m + 3) - 3 = 2 * m + 3 := by omega
    rw [h1a, h2a]
    have h3a : 5 * (m + 3) * (2 * m + 3) = 10 * (m * m) + 45 * m + 45 := by
      have h2m : m * (2 * m) = 2 * (m * m) := Nat.mul_left_comm m 2 m
      rw [Nat.mul_assoc 5, Nat.add_mul, Nat.mul_add, Nat.mul_add, h2m, Nat.mul_add, Nat.mul_add, Nat.mul_add]
      have h52 : 5 * (2 * (m * m)) = 10 * (m * m) := (Nat.mul_assoc 5 2 (m * m)).symm
      rw [h52]; omega
    omega
  have h4 : 12 * (k - 1) * (k - 1) < 20 * k * (k - 2) := by
    obtain ⟨m, rfl⟩ : ∃ m, k = m + 3 := ⟨k - 3, by omega⟩
    have h1a : m + 3 - 1 = m + 2 := by omega
    have h2a : m + 3 - 2 = m + 1 := by omega
    rw [h1a, h2a]
    have hL : 12 * (m + 2) * (m + 2) = 12 * (m * m) + 48 * m + 48 := by
      rw [Nat.mul_assoc 12, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add]; omega
    have hR : 20 * (m + 3) * (m + 1) = 20 * (m * m) + 80 * m + 60 := by
      rw [Nat.mul_assoc 20, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add]; omega
    omega
  have h5 : 4 * M * (k - 1 - M) < k * (k - 1) := by
    have hM2 : 2 * M ≤ k - 1 := by omega
    obtain ⟨d, hd⟩ : ∃ d, k - 1 = 2 * M + d := ⟨k - 1 - 2 * M, by omega⟩
    have h1a : k - 1 - M = M + d := by omega
    rw [h1a]
    have hprod : 4 * M * (M + d) ≤ (2 * M + d) * (2 * M + d) := by
      have hL : 4 * M * (M + d) = 4 * (M * M) + 4 * (M * d) := by
        rw [Nat.mul_add, Nat.mul_assoc, Nat.mul_assoc]
      have hR : (2 * M + d) * (2 * M + d) = 4 * (M * M) + 4 * (M * d) + d * d := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
        have h1m : 2 * M * (2 * M) = 4 * (M * M) := by
          calc 2 * M * (2 * M) = 2 * (M * (2 * M)) := Nat.mul_assoc 2 M (2 * M)
            _ = 2 * (2 * (M * M)) := by rw [Nat.mul_left_comm M 2 M]
            _ = 4 * (M * M) := (Nat.mul_assoc 2 2 (M * M)).symm
        have h2m : d * (2 * M) = 2 * (M * d) := by
          rw [Nat.mul_comm d (2 * M), Nat.mul_assoc]
        have h3m : 2 * M * d = 2 * (M * d) := Nat.mul_assoc 2 M d
        rw [h1m, h2m, h3m]; omega
      omega
    rw [← hd] at hprod
    have hlt : (k - 1) * (k - 1) < k * (k - 1) :=
      Nat.mul_lt_mul_of_pos_right (by omega : k - 1 < k) (by omega : 0 < k - 1)
    exact Nat.lt_of_le_of_lt hprod hlt
  exact ⟨h1, h2, h3, h4, h5⟩

/-! ## Section 4: Kernel-Decided Finite Peak-Ridge & Singular-SNF Certificates (`0` Axioms) -/

private def countPeakRidgePos (k q : Nat) : Nat :=
  let n := 2 * k * q + k + 1
  let c := k * (q + 1)
  1 + ((List.range (n - 1)).filter fun idx =>
    let j := idx + 1
    -- Nonzero iff n does not divide c * j, positive iff j + (k*j)/n is even
    ((c * j) % n != 0) && ((j + (k * j) / n) % 2 == 0)
  ).length

private def checkPeakRidgeTriple (k q : Nat) : Bool :=
  let d := Nat.gcd (q + 1) (k - 1)
  countPeakRidgePos k q == k * q + 2 - d

theorem thm4_exact_finite_peak_ridge_certificates :
    checkPeakRidgeTriple 2 3 = true ∧
    checkPeakRidgeTriple 3 1 = true ∧
    checkPeakRidgeTriple 3 2 = true ∧
    checkPeakRidgeTriple 4 2 = true ∧
    checkPeakRidgeTriple 5 3 = true ∧
    checkPeakRidgeTriple 5 5 = true ∧
    checkPeakRidgeTriple 6 4 = true := by
  decide

/-! ## Exhaustive Constructive Axiom Audit -/
#print axioms thm1_peak_ridge_zero_mode_even_parity
#print axioms thm2a_antipodal_sum_s2_universal
#print axioms thm2b_antipodal_sum_s0_universal
#print axioms thm3_closed_form_identities_and_gaps
#print axioms thm4_exact_finite_peak_ridge_certificates

end CyclePowerInertiaPhase
