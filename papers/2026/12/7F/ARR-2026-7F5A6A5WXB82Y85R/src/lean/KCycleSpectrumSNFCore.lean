/-
  KCycleSpectrumSNFCore.lean
  Frontier F87 (ARR-2026-7F5A6A5WXB82Y85R) — Standalone Constructive Lean 4.36.0 Core
  Zero Mathlib dependencies; strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool.
  Compiles cleanly under `lean -DwarningAsError=true`.

  Scope (honest scalar, divisibility, coprimality, and interval-inequality core):
  - thm1_pseudodet_exponent_balance_core: proves the exact layer-cake transmission identity,
    direct divisibility D | layerSum n k D, and the exact exponent conservation identity
    underlying Theorem 4.2 (Universal Cyclotomic Pseudodeterminant Law).
  - thm2_coprime_singularity_divisibility_core: proves constructively that for all n, k, D:
    gcd(k, (D - 1)*k + 1) = 1, g_k | g_A, gcd(g_k, g_B) = 1, q := g_A / g_k divides D,
    g_B divides (n - B) (for B <= n), and gcd(g_A, g_B) = 1 implies g_A * g_B | n
    (underlying Theorem 5.2, Universal Coprime-Singularity Smith Normal Form).
  - thm3_graham_pollak_witness_interval_core: proves the exact cleared-denominator witness
    interval inequalities underlying Theorem 3.1 (Complete Graham-Pollak Classification).
  - thm4_finite_exact_certificates: zero-axiom `decide` verification of concrete pseudodeterminants,
    coprime-singularity SNF parameters (including mixed (14,36), (14,40) and nontrivial D/q (6,44), (6,63)),
    and Graham-Pollak nullity certificates.
-/

namespace KCycleSpectrumSNFCore

/-! ### Helpers: Exact Layer-Cake Transmission Sum & Coprimality -/

def layerSum (n k : Nat) : Nat → Nat
  | 0 => 0
  | d + 1 => layerSum n k d + (n - 1 - 2 * d * k)

theorem coprime_k_succ_mul (k q : Nat) : Nat.gcd k (q * k + 1) = 1 := by
  apply Nat.eq_one_of_dvd_one
  have hd1 : Nat.gcd k (q * k + 1) ∣ k := Nat.gcd_dvd_left k (q * k + 1)
  have hd2 : Nat.gcd k (q * k + 1) ∣ q * k + 1 := Nat.gcd_dvd_right k (q * k + 1)
  have hd3 : Nat.gcd k (q * k + 1) ∣ q * k := Nat.dvd_trans hd1 (Nat.dvd_mul_left k q)
  have hsub : Nat.gcd k (q * k + 1) ∣ (q * k + 1) - q * k := Nat.dvd_sub hd2 hd3
  have heq : (q * k + 1) - q * k = 1 := Nat.add_sub_cancel_left (q * k) 1
  rw [heq] at hsub
  exact hsub

/-! ### Theorem 1: Layer-Cake Transmission Divisibility & Pseudodeterminant Exponent Core -/

theorem thm1_pseudodet_exponent_balance_core (n k D : Nat)
    (hbound : 2 * D * k ≤ n + 2 * k - 1) (hn : n ≥ 1) :
    (layerSum n k D + k * D * (D - 1) = D * (n - 1)) ∧
    (D ∣ layerSum n k D) ∧
    (k * (D - 1) ≤ n → D * n - D * (D - 1) * k = D * (n - k * (D - 1))) ∧
    (∀ gA gB gk gAB : Nat, gk ≤ gA → gAB ≥ 1 → gAB ≤ gB →
      gA + gB + gAB = (gA - gk) + (gB - 1) + gk + 1 + gAB) := by
  have hsum : layerSum n k D + k * D * (D - 1) = D * (n - 1) := by
    induction D with
    | zero => simp [layerSum]
    | succ d ih =>
      have hb_prev : 2 * d * k ≤ n + 2 * k - 1 := by
        have hstep : 2 * d * k ≤ 2 * (d + 1) * k :=
          Nat.mul_le_mul_right k (by omega)
        exact Nat.le_trans hstep hbound
      have ih' := ih hb_prev
      simp only [layerSum]
      have hterm : 2 * d * k ≤ n - 1 := by
        have h2d : 2 * (d + 1) * k = 2 * d * k + 2 * k := by
          calc 2 * (d + 1) * k = (2 * d + 2) * k := by
                have : 2 * (d + 1) = 2 * d + 2 := by omega
                rw [this]
            _ = 2 * d * k + 2 * k := Nat.add_mul (2 * d) 2 k
        omega
      have hdiff : k * (d + 1) * d = k * d * (d - 1) + 2 * d * k := by
        cases d with
        | zero => simp
        | succ m =>
          have h1 : m + 1 - 1 = m := Nat.add_sub_cancel m 1
          rw [h1]
          have hL : k * (m + 1 + 1) * (m + 1) = k * (m + 1) * (m + 1) + k * (m + 1) := by
            have hk1 : k * (m + 1 + 1) = k * (m + 1) + k := by
              rw [Nat.mul_add k (m + 1) 1, Nat.mul_one]
            rw [hk1, Nat.add_mul]
          have hR : k * (m + 1) * (m + 1) = k * (m + 1) * m + k * (m + 1) := by
            rw [Nat.mul_add, Nat.mul_one]
          have h2 : 2 * (m + 1) * k = k * (m + 1) + k * (m + 1) := by
            calc 2 * (m + 1) * k = ((m + 1) + (m + 1)) * k := by
                  have : 2 * (m + 1) = (m + 1) + (m + 1) := by omega
                  rw [this]
              _ = (m + 1) * k + (m + 1) * k := Nat.add_mul _ _ _
              _ = k * (m + 1) + k * (m + 1) := by rw [Nat.mul_comm (m + 1) k]
          rw [hL, hR, h2]
          omega
      have hsub_d : d + 1 - 1 = d := Nat.add_sub_cancel d 1
      rw [hsub_d, hdiff]
      have hRHS : (d + 1) * (n - 1) = d * (n - 1) + (n - 1) := by
        rw [Nat.add_mul, Nat.one_mul]
      rw [hRHS]
      omega
  refine ⟨hsum, ?_, ?_, ?_⟩
  · have hls : layerSum n k D = D * (n - 1) - k * D * (D - 1) := by omega
    rw [hls]
    have hd1 : D ∣ D * (n - 1) := Nat.dvd_mul_right D (n - 1)
    have hcomm : k * D * (D - 1) = D * (k * (D - 1)) := by
      calc k * D * (D - 1) = (D * k) * (D - 1) := by rw [Nat.mul_comm k D]
        _ = D * (k * (D - 1)) := Nat.mul_assoc D k (D - 1)
    have hd2 : D ∣ k * D * (D - 1) := by
      rw [hcomm]
      exact Nat.dvd_mul_right D (k * (D - 1))
    exact Nat.dvd_sub hd1 hd2
  · intro _
    have hcomm : D * (D - 1) * k = D * (k * (D - 1)) := by
      calc D * (D - 1) * k = D * ((D - 1) * k) := Nat.mul_assoc D (D - 1) k
        _ = D * (k * (D - 1)) := by rw [Nat.mul_comm (D - 1) k]
    rw [hcomm, ← Nat.mul_sub_left_distrib]
  · intro gA gB gk gAB h1 h2 h3
    omega

/-! ### Theorem 2: Coprime-Singularity Divisibility Core (Theorem 5.2) -/

theorem coprime_mul_dvd_of_dvd {a b n : Nat} (hcop : Nat.gcd a b = 1) (ha : a ∣ n) (hb : b ∣ n) :
    a * b ∣ n := by
  have h1 : a * b ∣ n * b := Nat.mul_dvd_mul_right ha b
  have h2 : a * b ∣ a * n := Nat.mul_dvd_mul_left a hb
  have h2' : a * b ∣ n * a := by rw [Nat.mul_comm n a]; exact h2
  have hg : a * b ∣ Nat.gcd (n * a) (n * b) := Nat.dvd_gcd h2' h1
  rw [Nat.gcd_mul_left n a b, hcop, Nat.mul_one] at hg
  exact hg

theorem thm2_coprime_singularity_divisibility_core (n k D : Nat) :
    let g_k := Nat.gcd n k
    let g_A := Nat.gcd n (D * k)
    let B := (D - 1) * k + 1
    let g_B := Nat.gcd n B
    (Nat.gcd k B = 1) ∧
    (g_k ∣ g_A) ∧
    (Nat.gcd g_k g_B = 1) ∧
    (g_k > 0 → (g_A / g_k) ∣ D) ∧
    (B ≤ n → g_B ∣ (n - B)) ∧
    (Nat.gcd g_A g_B = 1 → g_A * g_B ∣ n) := by
  intro g_k g_A B g_B
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact coprime_k_succ_mul k (D - 1)
  · apply Nat.dvd_gcd
    · exact Nat.gcd_dvd_left n k
    · exact Nat.dvd_trans (Nat.gcd_dvd_right n k) (Nat.dvd_mul_left k D)
  · have hd1 : Nat.gcd g_k g_B ∣ k := Nat.dvd_trans (Nat.gcd_dvd_left g_k g_B) (Nat.gcd_dvd_right n k)
    have hd2 : Nat.gcd g_k g_B ∣ B := Nat.dvd_trans (Nat.gcd_dvd_right g_k g_B) (Nat.gcd_dvd_right n B)
    have hd3 : Nat.gcd g_k g_B ∣ Nat.gcd k B := Nat.dvd_gcd hd1 hd2
    rw [coprime_k_succ_mul k (D - 1)] at hd3
    exact Nat.eq_one_of_dvd_one hd3
  · intro hgk_pos
    -- Prove q := g_A / g_k divides D constructively via gcd_mul_left!
    have hgk_dvd_gA : g_k ∣ g_A :=
      Nat.dvd_gcd (Nat.gcd_dvd_left n k) (Nat.dvd_trans (Nat.gcd_dvd_right n k) (Nat.dvd_mul_left k D))
    have hq_mul : g_k * (g_A / g_k) = g_A := Nat.mul_div_cancel' hgk_dvd_gA
    have hq_dvd_n_div : g_A / g_k ∣ n / g_k := by
      have h1 : g_k * (g_A / g_k) ∣ g_k * (n / g_k) := by
        rw [hq_mul, Nat.mul_div_cancel' (Nat.gcd_dvd_left n k)]
        exact Nat.gcd_dvd_left n (D * k)
      exact (Nat.mul_dvd_mul_iff_left hgk_pos).mp h1
    have hq_dvd_Dk_div : g_A / g_k ∣ D * (k / g_k) := by
      have h1 : g_k * (g_A / g_k) ∣ g_k * (D * (k / g_k)) := by
        rw [hq_mul]
        have heq : g_k * (D * (k / g_k)) = D * k := by
          calc g_k * (D * (k / g_k)) = D * (g_k * (k / g_k)) := Nat.mul_left_comm g_k D (k / g_k)
            _ = D * k := by rw [Nat.mul_div_cancel' (Nat.gcd_dvd_right n k)]
        rw [heq]
        exact Nat.gcd_dvd_right n (D * k)
      exact (Nat.mul_dvd_mul_iff_left hgk_pos).mp h1
    have hcop_nk : Nat.gcd (n / g_k) (k / g_k) = 1 := by
      have hmul : g_k * Nat.gcd (n / g_k) (k / g_k) = g_k * 1 := by
        rw [← Nat.gcd_mul_left, Nat.mul_div_cancel' (Nat.gcd_dvd_left n k),
            Nat.mul_div_cancel' (Nat.gcd_dvd_right n k), Nat.mul_one]
      exact Nat.eq_of_mul_eq_mul_left hgk_pos hmul
    have h1 : g_A / g_k ∣ D * (n / g_k) := Nat.dvd_trans hq_dvd_n_div (Nat.dvd_mul_left (n / g_k) D)
    have hg : g_A / g_k ∣ Nat.gcd (D * (n / g_k)) (D * (k / g_k)) := Nat.dvd_gcd h1 hq_dvd_Dk_div
    rw [Nat.gcd_mul_left D (n / g_k) (k / g_k), hcop_nk, Nat.mul_one] at hg
    exact hg
  · intro _
    exact Nat.dvd_sub (Nat.gcd_dvd_left n B) (Nat.gcd_dvd_right n B)
  · intro hcop
    exact coprime_mul_dvd_of_dvd hcop (Nat.gcd_dvd_left n (D * k)) (Nat.gcd_dvd_left n B)

/-! ### Theorem 3: Graham-Pollak Witness Interval Inequalities (Theorem 3.1 Core) -/

theorem thm3_graham_pollak_witness_interval_core (k m : Nat) :
    (k ≥ 5 → 2 * 2 * k < 3 * (2 * (k - 1)) ∧ 3 * k < 2 * 2 * k ∧
             2 * 2 * k + 2 < 3 * (2 * (k - 1)) ∧ 3 * k < 2 * 2 * k + 2) ∧
    (k ≥ 5 → 2 * 3 * k < 5 * (2 * (k - 1)) ∧ 5 * k < 2 * 3 * k ∧
             2 * 3 * k + 2 < 5 * (2 * (k - 1)) ∧ 5 * k < 2 * 3 * k + 2) ∧
    (k ≥ 5 → m ≥ 4 → 4 * (k - 1) < m * (k - 2) * 2) ∧
    (k ≥ 3 → 2 * 2 * k + 1 < 3 * (2 * k - 1) ∧ 3 * k < 2 * 2 * k + 1) ∧
    (k ≥ 3 → m ≥ 3 → 2 * m * k + 1 + 2 * (2 * k - 1) < 2 * m * (2 * k - 1)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro hk; exact ⟨by omega, by omega, by omega, by omega⟩
  · intro hk; exact ⟨by omega, by omega, by omega, by omega⟩
  · intro hk hm
    have h2 : 4 * (k - 2) ≤ m * (k - 2) := Nat.mul_le_mul_right (k - 2) hm
    have h3 : 2 * (4 * (k - 2)) ≤ m * (k - 2) * 2 := by
      rw [Nat.mul_comm (m * (k - 2)) 2]
      exact Nat.mul_le_mul_left 2 h2
    omega
  · intro hk; exact ⟨by omega, by omega⟩
  · intro hk hm
    have hA : 2 * m * (2 * k - 1) + 2 * m = 4 * m * k := by
      have h1 : 2 * k - 1 + 1 = 2 * k := by omega
      calc 2 * m * (2 * k - 1) + 2 * m
          = 2 * m * (2 * k - 1) + 2 * m * 1 := by rw [Nat.mul_one]
        _ = 2 * m * (2 * k - 1 + 1) := (Nat.mul_add (2 * m) (2 * k - 1) 1).symm
        _ = 2 * m * (2 * k) := by rw [h1]
        _ = (2 * m * 2) * k := (Nat.mul_assoc (2 * m) 2 k).symm
        _ = (2 * 2 * m) * k := by rw [Nat.mul_right_comm 2 m 2]
        _ = 4 * m * k := rfl
    have hB : 6 * (k - 1) ≤ 2 * m * (k - 1) :=
      Nat.mul_le_mul_right (k - 1) (by omega)
    have hC : 2 * m * (k - 1) + 2 * m = 2 * m * k := by
      have h1 : k - 1 + 1 = k := by omega
      calc 2 * m * (k - 1) + 2 * m
          = 2 * m * (k - 1) + 2 * m * 1 := by rw [Nat.mul_one]
        _ = 2 * m * (k - 1 + 1) := (Nat.mul_add (2 * m) (k - 1) 1).symm
        _ = 2 * m * k := by rw [h1]
    have hE : 4 * m * k = 2 * m * k + 2 * m * k := by
      calc 4 * m * k = (2 + 2) * m * k := rfl
        _ = (2 * m + 2 * m) * k := by rw [Nat.add_mul]
        _ = 2 * m * k + 2 * m * k := Nat.add_mul _ _ _
    omega

/-! ### Theorem 4: Zero-Axiom Concrete Scalar Certificates (`decide`) -/

theorem thm4_finite_exact_certificates :
    -- Graham-Pollak nullity certificates (including k=2 even n=6, 8 and sporadic (2,9), (3,20))
    (Nat.gcd 6 4 + Nat.gcd 6 3 - Nat.gcd 6 2 - Nat.gcd (Nat.gcd 6 4) (Nat.gcd 6 3) = 2) ∧
    (Nat.gcd 8 4 + Nat.gcd 8 3 - Nat.gcd 8 2 - Nat.gcd (Nat.gcd 8 4) (Nat.gcd 8 3) = 2) ∧
    (Nat.gcd 9 4 + Nat.gcd 9 3 - Nat.gcd 9 2 - Nat.gcd (Nat.gcd 9 4) (Nat.gcd 9 3) = 2) ∧
    (Nat.gcd 20 12 + Nat.gcd 20 10 - Nat.gcd 20 3 - Nat.gcd (Nat.gcd 20 12) (Nat.gcd 20 10) = 11) ∧
    -- Mixed coprime-singularity SNF parameters: (k, n) = (14, 36) and (14, 40)
    (Nat.gcd 36 14 = 2 ∧ Nat.gcd 36 28 = 4 ∧ Nat.gcd 36 15 = 3 ∧ Nat.gcd 4 3 = 1 ∧
     layerSum 36 14 2 = 42 ∧ 42 / (2 * 3) = 7) ∧
    (Nat.gcd 40 14 = 2 ∧ Nat.gcd 40 28 = 4 ∧ Nat.gcd 40 15 = 5 ∧ Nat.gcd 4 5 = 1 ∧
     layerSum 40 14 2 = 50 ∧ 50 / (2 * 5) = 5) ∧
    -- Nontrivial (D/q) > 1 coprime-singularity SNF parameters: (k, n) = (6, 44) and (6, 63)
    (Nat.gcd 44 6 = 2 ∧ Nat.gcd 44 24 = 4 ∧ Nat.gcd 44 19 = 1 ∧ 4 / 2 = 2 ∧
     layerSum 44 6 4 = 100 ∧ 100 / 2 = 50) ∧
    (Nat.gcd 63 6 = 3 ∧ Nat.gcd 63 36 = 9 ∧ Nat.gcd 63 31 = 1 ∧ 6 / 3 = 2 ∧
     layerSum 63 6 6 = 192 ∧ 192 / 3 = 64) := by
  decide

#print axioms thm1_pseudodet_exponent_balance_core
#print axioms thm2_coprime_singularity_divisibility_core
#print axioms thm3_graham_pollak_witness_interval_core
#print axioms thm4_finite_exact_certificates

end KCycleSpectrumSNFCore
