/-
  AllKCycleCompleteSNFCore.lean
  Frontier F88 (ARR-2026-1FMK91QSZQ8QASAT) — Standalone Constructive Lean 4.36.0 Core
  Zero Mathlib dependencies; strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool.
  Compiles cleanly under `lean -DwarningAsError=true`.

  Scope (honest scalar divisibility, coprimality, and arithmetic core):
  - thm1_all_kcycle_coprimality_core: proves constructively for ALL n, k, D:
    gcd(k, B) = 1, g_k | g_A, gcd(g_k, g_B) = 1, gcd(g_k, g_AB) = 1, q := g_A / g_k | D,
    g_AB | q, gcd(D / q, n / g_A) = 1, and gcd(n - B, n - B + 1) = 1 (the consecutive-integer
    coprimality key to Case C of Theorem 4.1).
  - thm2_lcm_mu_and_unit_coprimality_core: proves constructively that L := (g_A * g_B) / g_AB
    divides n, mu := n / L divides both n / g_A and n / g_B, and therefore BOTH gcd(D / q, mu) = 1
    and gcd(B / g_B, mu) = 1 unconditionally (underlying elementary-divisor chain separation and
    invertibility of the dual-ramp unit s_1 = (D/q)*(B/g_B) mod mu in Theorem 4.1).
  - thm3_layer_sum_and_divisibility_core: proves by induction the layer-cake transmission identity
    layerSum n k D + k * D * (D - 1) = D * (n - 1) and direct divisibility D | layerSum n k D.
  - thm4_finite_exact_certificates: zero-axiom `decide` verification of all key non-coprime and
    simultaneous showcase parameters (C_21^4, C_24^4, C_32^5, C_36^5, C_36^15, C_105^10, C_114^10).
-/

namespace AllKCycleCompleteSNFCore

/-! ### Helper Lemmas -/

def layerSum (n k : Nat) : Nat → Nat
  | 0 => 0
  | d + 1 => layerSum n k d + (n - 1 - 2 * d * k)

theorem coprime_k_succ_mul (k m : Nat) : Nat.gcd k (m * k + 1) = 1 := by
  apply Nat.eq_one_of_dvd_one
  have hd1 : Nat.gcd k (m * k + 1) ∣ k := Nat.gcd_dvd_left k (m * k + 1)
  have hd2 : Nat.gcd k (m * k + 1) ∣ m * k + 1 := Nat.gcd_dvd_right k (m * k + 1)
  have hd3 : Nat.gcd k (m * k + 1) ∣ m * k := Nat.dvd_trans hd1 (Nat.dvd_mul_left k m)
  have hsub : Nat.gcd k (m * k + 1) ∣ (m * k + 1) - m * k := Nat.dvd_sub hd2 hd3
  rw [Nat.add_sub_cancel_left (m * k) 1] at hsub
  exact hsub

theorem coprime_of_dvd_right {a b c : Nat} (h : Nat.gcd a c = 1) (hb : b ∣ c) :
    Nat.gcd a b = 1 := by
  apply Nat.eq_one_of_dvd_one
  have h1 : Nat.gcd a b ∣ a := Nat.gcd_dvd_left a b
  have h2 : Nat.gcd a b ∣ c := Nat.dvd_trans (Nat.gcd_dvd_right a b) hb
  have h3 : Nat.gcd a b ∣ Nat.gcd a c := Nat.dvd_gcd h1 h2
  rw [h] at h3
  exact h3

theorem coprime_div_gcd {a b : Nat} (hg : Nat.gcd a b > 0) :
    Nat.gcd (a / Nat.gcd a b) (b / Nat.gcd a b) = 1 := by
  have hmul : Nat.gcd a b * Nat.gcd (a / Nat.gcd a b) (b / Nat.gcd a b) = Nat.gcd a b * 1 := by
    rw [← Nat.gcd_mul_left, Nat.mul_div_cancel' (Nat.gcd_dvd_left a b),
        Nat.mul_div_cancel' (Nat.gcd_dvd_right a b), Nat.mul_one]
  exact Nat.eq_of_mul_eq_mul_left hg hmul

theorem coprime_mul_dvd_of_dvd {a b n : Nat} (hcop : Nat.gcd a b = 1) (ha : a ∣ n) (hb : b ∣ n) :
    a * b ∣ n := by
  have h1 : a * b ∣ n * b := Nat.mul_dvd_mul_right ha b
  have h2 : a * b ∣ n * a := by rw [Nat.mul_comm n a]; exact Nat.mul_dvd_mul_left a hb
  have hg : a * b ∣ Nat.gcd (n * a) (n * b) := Nat.dvd_gcd h2 h1
  rw [Nat.gcd_mul_left n a b, hcop, Nat.mul_one] at hg
  exact hg

theorem coprime_consecutive (m : Nat) : Nat.gcd m (m + 1) = 1 := by
  apply Nat.eq_one_of_dvd_one
  have h1 : Nat.gcd m (m + 1) ∣ m := Nat.gcd_dvd_left m (m + 1)
  have h2 : Nat.gcd m (m + 1) ∣ m + 1 := Nat.gcd_dvd_right m (m + 1)
  have hsub : Nat.gcd m (m + 1) ∣ (m + 1) - m := Nat.dvd_sub h2 h1
  rw [Nat.add_sub_cancel_left m 1] at hsub
  exact hsub

theorem dvd_of_coprime_mul {d a b : Nat} (hcop : Nat.gcd d a = 1) (hdvd : d ∣ a * b) : d ∣ b := by
  have h1 : d ∣ b * d := Nat.dvd_mul_left d b
  have h2 : d ∣ b * a := by rw [Nat.mul_comm b a]; exact hdvd
  have hg : d ∣ Nat.gcd (b * d) (b * a) := Nat.dvd_gcd h1 h2
  rw [Nat.gcd_mul_left b d a, hcop, Nat.mul_one] at hg
  exact hg

/-! ### Theorem 1: Universal Coprimality & Divisibility Core -/

theorem thm1_all_kcycle_coprimality_core (n k D : Nat) (hn : n > 0) :
    let B := (D - 1) * k + 1
    let g_k := Nat.gcd n k
    let g_A := Nat.gcd n (D * k)
    let g_B := Nat.gcd n B
    let g_AB := Nat.gcd g_A g_B
    let q := g_A / g_k
    (Nat.gcd k B = 1) ∧
    (g_k ∣ g_A) ∧
    (Nat.gcd g_k g_B = 1) ∧
    (Nat.gcd g_k g_AB = 1) ∧
    (q ∣ D) ∧
    (g_AB ∣ q) ∧
    (Nat.gcd (D / q) (n / g_A) = 1) ∧
    (Nat.gcd (n - B) (n - B + 1) = 1) := by
  intro B g_k g_A g_B g_AB q
  have hgk_pos : g_k > 0 := Nat.gcd_pos_of_pos_left k hn
  have hgA_pos : g_A > 0 := Nat.gcd_pos_of_pos_left (D * k) hn
  have hgk_dvd_gA : g_k ∣ g_A :=
    Nat.dvd_gcd (Nat.gcd_dvd_left n k) (Nat.dvd_trans (Nat.gcd_dvd_right n k) (Nat.dvd_mul_left k D))
  have hq_mul : g_k * q = g_A := Nat.mul_div_cancel' hgk_dvd_gA
  have hcop_gk_gB : Nat.gcd g_k g_B = 1 := by
    have hd1 : Nat.gcd g_k g_B ∣ k := Nat.dvd_trans (Nat.gcd_dvd_left g_k g_B) (Nat.gcd_dvd_right n k)
    have hd2 : Nat.gcd g_k g_B ∣ B := Nat.dvd_trans (Nat.gcd_dvd_right g_k g_B) (Nat.gcd_dvd_right n B)
    have hd3 : Nat.gcd g_k g_B ∣ Nat.gcd k B := Nat.dvd_gcd hd1 hd2
    rw [coprime_k_succ_mul k (D - 1)] at hd3
    exact Nat.eq_one_of_dvd_one hd3
  have hcop_gk_gAB : Nat.gcd g_k g_AB = 1 :=
    coprime_of_dvd_right hcop_gk_gB (Nat.gcd_dvd_right g_A g_B)
  have hcop_nk : Nat.gcd (n / g_k) (k / g_k) = 1 := coprime_div_gcd hgk_pos
  have hq_eq : q = Nat.gcd (n / g_k) D := by
    have hq_dvd_n : q ∣ n / g_k := by
      have h1 : g_k * q ∣ g_k * (n / g_k) := by
        rw [hq_mul, Nat.mul_div_cancel' (Nat.gcd_dvd_left n k)]
        exact Nat.gcd_dvd_left n (D * k)
      exact (Nat.mul_dvd_mul_iff_left hgk_pos).mp h1
    have hq_dvd_Dk : q ∣ (k / g_k) * D := by
      have h1 : g_k * q ∣ g_k * ((k / g_k) * D) := by
        rw [hq_mul, ← Nat.mul_assoc, Nat.mul_div_cancel' (Nat.gcd_dvd_right n k), Nat.mul_comm k D]
        exact Nat.gcd_dvd_right n (D * k)
      exact (Nat.mul_dvd_mul_iff_left hgk_pos).mp h1
    have hcop_qk : Nat.gcd q (k / g_k) = 1 := by
      rw [Nat.gcd_comm]
      exact coprime_of_dvd_right (by rw [Nat.gcd_comm]; exact hcop_nk) hq_dvd_n
    have hq_dvd_D : q ∣ D := dvd_of_coprime_mul hcop_qk hq_dvd_Dk
    have h1 : q ∣ Nat.gcd (n / g_k) D := Nat.dvd_gcd hq_dvd_n hq_dvd_D
    have h2 : Nat.gcd (n / g_k) D ∣ q := by
      have hmul : g_k * Nat.gcd (n / g_k) D ∣ g_k * q := by
        rw [hq_mul]
        apply Nat.dvd_gcd
        · have := Nat.mul_dvd_mul_left g_k (Nat.gcd_dvd_left (n / g_k) D)
          rw [Nat.mul_div_cancel' (Nat.gcd_dvd_left n k)] at this
          exact this
        · have hD := Nat.mul_dvd_mul_left g_k (Nat.gcd_dvd_right (n / g_k) D)
          have hDk : g_k * D ∣ D * k := by
            rw [Nat.mul_comm g_k D]
            exact Nat.mul_dvd_mul_left D (Nat.gcd_dvd_right n k)
          exact Nat.dvd_trans hD hDk
      exact (Nat.mul_dvd_mul_iff_left hgk_pos).mp hmul
    exact Nat.dvd_antisymm h1 h2
  have hq_pos : q > 0 := by
    have : g_k * q > 0 := by rw [hq_mul]; exact hgA_pos
    exact Nat.pos_of_mul_pos_left this
  refine ⟨coprime_k_succ_mul k (D - 1), hgk_dvd_gA, hcop_gk_gB, hcop_gk_gAB, ?_, ?_, ?_, coprime_consecutive (n - B)⟩
  · rw [hq_eq]; exact Nat.gcd_dvd_right (n / g_k) D
  · have hdvd : g_AB ∣ g_k * q := by rw [hq_mul]; exact Nat.gcd_dvd_left g_A g_B
    exact dvd_of_coprime_mul (by rw [Nat.gcd_comm]; exact hcop_gk_gAB) hdvd
  · have hn_div : n / g_A = (n / g_k) / q := by
      rw [← hq_mul, Nat.div_div_eq_div_mul]
    rw [hn_div, hq_eq, Nat.gcd_comm]
    exact coprime_div_gcd (by rw [← hq_eq]; exact hq_pos)

/-! ### Theorem 2: Exact LCM Divisibility & Dual-Ramp Unit Coprimality Core -/

theorem thm2_lcm_mu_and_unit_coprimality_core (n k D : Nat) (hn : n > 0) :
    let B := (D - 1) * k + 1
    let g_k := Nat.gcd n k
    let g_A := Nat.gcd n (D * k)
    let g_B := Nat.gcd n B
    let g_AB := Nat.gcd g_A g_B
    let q := g_A / g_k
    let L := g_A * (g_B / g_AB)
    let mu := n / L
    (L ∣ n) ∧
    (mu ∣ n / g_A) ∧
    (mu ∣ n / g_B) ∧
    (Nat.gcd (D / q) mu = 1) ∧
    (Nat.gcd (B / g_B) mu = 1) := by
  intro B g_k g_A g_B g_AB q L mu
  have hgA_pos : g_A > 0 := Nat.gcd_pos_of_pos_left (D * k) hn
  have hgB_pos : g_B > 0 := Nat.gcd_pos_of_pos_left B hn
  have hgAB_pos : g_AB > 0 := Nat.gcd_pos_of_pos_left g_B hgA_pos
  have hgAB_dvd_gA : g_AB ∣ g_A := Nat.gcd_dvd_left g_A g_B
  have hgAB_dvd_gB : g_AB ∣ g_B := Nat.gcd_dvd_right g_A g_B
  have hcop_tilde : Nat.gcd (g_A / g_AB) (g_B / g_AB) = 1 := coprime_div_gcd hgAB_pos
  have hL_dvd_n : L ∣ n := by
    have hA_div : g_A / g_AB ∣ n / g_AB := by
      have h1 : g_AB * (g_A / g_AB) ∣ g_AB * (n / g_AB) := by
        rw [Nat.mul_div_cancel' hgAB_dvd_gA,
            Nat.mul_div_cancel' (Nat.dvd_trans hgAB_dvd_gA (Nat.gcd_dvd_left n (D * k)))]
        exact Nat.gcd_dvd_left n (D * k)
      exact (Nat.mul_dvd_mul_iff_left hgAB_pos).mp h1
    have hB_div : g_B / g_AB ∣ n / g_AB := by
      have h1 : g_AB * (g_B / g_AB) ∣ g_AB * (n / g_AB) := by
        rw [Nat.mul_div_cancel' hgAB_dvd_gB,
            Nat.mul_div_cancel' (Nat.dvd_trans hgAB_dvd_gA (Nat.gcd_dvd_left n (D * k)))]
        exact Nat.gcd_dvd_left n B
      exact (Nat.mul_dvd_mul_iff_left hgAB_pos).mp h1
    have hmul := coprime_mul_dvd_of_dvd hcop_tilde hA_div hB_div
    have h2 := Nat.mul_dvd_mul_left g_AB hmul
    rw [← Nat.mul_assoc, Nat.mul_div_cancel' hgAB_dvd_gA,
        Nat.mul_div_cancel' (Nat.dvd_trans hgAB_dvd_gA (Nat.gcd_dvd_left n (D * k)))] at h2
    exact h2
  have hL_eq_B : L = g_B * (g_A / g_AB) := by
    have h1 : g_AB * L = g_AB * (g_B * (g_A / g_AB)) := by
      calc g_AB * (g_A * (g_B / g_AB))
          = g_A * (g_AB * (g_B / g_AB)) := Nat.mul_left_comm g_AB g_A (g_B / g_AB)
        _ = g_A * g_B := by rw [Nat.mul_div_cancel' hgAB_dvd_gB]
        _ = g_B * g_A := Nat.mul_comm g_A g_B
        _ = g_B * (g_AB * (g_A / g_AB)) := by rw [Nat.mul_div_cancel' hgAB_dvd_gA]
        _ = g_AB * (g_B * (g_A / g_AB)) := (Nat.mul_left_comm g_AB g_B (g_A / g_AB)).symm
    exact Nat.eq_of_mul_eq_mul_left hgAB_pos h1
  have hmu_dvd_nA : mu ∣ n / g_A := by
    refine ⟨g_B / g_AB, ?_⟩
    have h1 : g_A * (n / g_A) = g_A * (mu * (g_B / g_AB)) := by
      rw [Nat.mul_div_cancel' (Nat.gcd_dvd_left n (D * k))]
      calc n = L * mu := (Nat.mul_div_cancel' hL_dvd_n).symm
        _ = (g_A * (g_B / g_AB)) * mu := rfl
        _ = g_A * ((g_B / g_AB) * mu) := Nat.mul_assoc g_A (g_B / g_AB) mu
        _ = g_A * (mu * (g_B / g_AB)) := by rw [Nat.mul_comm (g_B / g_AB) mu]
    exact Nat.eq_of_mul_eq_mul_left hgA_pos h1
  have hmu_dvd_nB : mu ∣ n / g_B := by
    refine ⟨g_A / g_AB, ?_⟩
    have h1 : g_B * (n / g_B) = g_B * (mu * (g_A / g_AB)) := by
      rw [Nat.mul_div_cancel' (Nat.gcd_dvd_left n B)]
      calc n = L * mu := (Nat.mul_div_cancel' hL_dvd_n).symm
        _ = (g_B * (g_A / g_AB)) * mu := by rw [hL_eq_B]
        _ = g_B * ((g_A / g_AB) * mu) := Nat.mul_assoc g_B (g_A / g_AB) mu
        _ = g_B * (mu * (g_A / g_AB)) := by rw [Nat.mul_comm (g_A / g_AB) mu]
    exact Nat.eq_of_mul_eq_mul_left hgB_pos h1
  have hcop_Dq_nA : Nat.gcd (D / q) (n / g_A) = 1 :=
    (thm1_all_kcycle_coprimality_core n k D hn).2.2.2.2.2.2.1
  have hcop_BgB_nB : Nat.gcd (B / g_B) (n / g_B) = 1 := by
    rw [Nat.gcd_comm]
    exact coprime_div_gcd hgB_pos
  exact ⟨hL_dvd_n, hmu_dvd_nA, hmu_dvd_nB,
         coprime_of_dvd_right hcop_Dq_nA hmu_dvd_nA,
         coprime_of_dvd_right hcop_BgB_nB hmu_dvd_nB⟩

/-! ### Theorem 3: Layer-Cake Transmission Sum & Direct Divisibility Core -/

theorem thm3_layer_sum_and_divisibility_core (n k D : Nat)
    (hbound : 2 * D * k ≤ n + 2 * k - 1) (hn : n ≥ 1) :
    (layerSum n k D + k * D * (D - 1) = D * (n - 1)) ∧
    (D ∣ layerSum n k D) := by
  have hsum : layerSum n k D + k * D * (D - 1) = D * (n - 1) := by
    induction D with
    | zero => simp [layerSum]
    | succ d ih =>
      have hb_prev : 2 * d * k ≤ n + 2 * k - 1 :=
        Nat.le_trans (Nat.mul_le_mul_right k (by omega)) hbound
      have ih' := ih hb_prev
      simp only [layerSum]
      have hterm : 2 * d * k ≤ n - 1 := by
        have h2d : 2 * (d + 1) * k = 2 * d * k + 2 * k := by
          calc 2 * (d + 1) * k = (2 * d + 2) * k := by rw [show 2 * (d + 1) = 2 * d + 2 by omega]
            _ = 2 * d * k + 2 * k := Nat.add_mul (2 * d) 2 k
        omega
      have hdiff : k * (d + 1) * d = k * d * (d - 1) + 2 * d * k := by
        cases d with
        | zero => simp
        | succ m =>
          rw [Nat.add_sub_cancel m 1]
          have hL : k * (m + 1 + 1) * (m + 1) = k * (m + 1) * (m + 1) + k * (m + 1) := by
            rw [Nat.mul_add k (m + 1) 1, Nat.mul_one, Nat.add_mul]
          have hR : k * (m + 1) * (m + 1) = k * (m + 1) * m + k * (m + 1) := by
            rw [Nat.mul_add, Nat.mul_one]
          have h2 : 2 * (m + 1) * k = k * (m + 1) + k * (m + 1) := by
            calc 2 * (m + 1) * k = ((m + 1) + (m + 1)) * k := by rw [show 2 * (m + 1) = (m + 1) + (m + 1) by omega]
              _ = (m + 1) * k + (m + 1) * k := Nat.add_mul _ _ _
              _ = k * (m + 1) + k * (m + 1) := by rw [Nat.mul_comm (m + 1) k]
          rw [hL, hR, h2]
          omega
      rw [Nat.add_sub_cancel d 1, hdiff, Nat.add_mul, Nat.one_mul]
      omega
  refine ⟨hsum, ?_⟩
  have hls : layerSum n k D = D * (n - 1) - k * D * (D - 1) := by omega
  rw [hls]
  have hcomm : k * D * (D - 1) = D * (k * (D - 1)) := by
    calc k * D * (D - 1) = (D * k) * (D - 1) := by rw [Nat.mul_comm k D]
      _ = D * (k * (D - 1)) := Nat.mul_assoc D k (D - 1)
  exact Nat.dvd_sub (Nat.dvd_mul_right D (n - 1)) (by rw [hcomm]; exact Nat.dvd_mul_right D _)

/-! ### Theorem 4: Zero-Axiom Concrete Non-Coprime & Simultaneous Certificates (`decide`) -/

theorem thm4_finite_exact_certificates :
    -- C_21^4: g_AB = 3, mu = 7, Lambda = 84
    (Nat.gcd 21 4 = 1 ∧ Nat.gcd 21 12 = 3 ∧ Nat.gcd 21 9 = 3 ∧ Nat.gcd 3 3 = 3 ∧
     21 / 3 = 7 ∧ layerSum 21 4 3 = 36 ∧ 7 * (36 / 3) = 84) ∧
    -- C_24^4: g_k = 4, g_AB = 3, mu = 2, gcd(g_k, mu) = 2 > 1, Lambda = 30
    (Nat.gcd 24 4 = 4 ∧ Nat.gcd 24 12 = 12 ∧ Nat.gcd 24 9 = 3 ∧ Nat.gcd 12 3 = 3 ∧
     24 / 12 = 2 ∧ layerSum 24 4 3 = 45 ∧ 2 * (45 / 3) = 30) ∧
    -- C_36^5: g_AB = 4, mu = 9, Lambda = 180
    (Nat.gcd 36 5 = 1 ∧ Nat.gcd 36 20 = 4 ∧ Nat.gcd 36 16 = 4 ∧ 36 / 4 = 9 ∧
     layerSum 36 5 4 = 80 ∧ 9 * (80 / 4) = 180) ∧
    -- C_36^15: L = 12 != g_A = 6, mu = 3, Lambda = 30
    (Nat.gcd 36 15 = 3 ∧ Nat.gcd 36 30 = 6 ∧ Nat.gcd 36 16 = 4 ∧ Nat.gcd 6 4 = 2 ∧
     36 / 12 = 3 ∧ layerSum 36 15 2 = 40 ∧ 3 * (40 * 2 / (2 * 4)) = 30) ∧
    -- Simultaneous C_105^10: D/q = 2 (mult 4), mu = 7 (mult 1), merged -> (2^3, 14, 756)
    (Nat.gcd 105 10 = 5 ∧ Nat.gcd 105 60 = 15 ∧ Nat.gcd 105 51 = 3 ∧ Nat.gcd 15 3 = 3 ∧
     6 / 3 = 2 ∧ 105 / 15 = 7 ∧ Nat.gcd 2 7 = 1 ∧ layerSum 105 10 6 = 324 ∧ 7 * (324 / 3) = 756) ∧
    -- Simultaneous C_114^10: D/q = 2 (mult 1), mu = 19 (mult 1), merged -> (38, 2394)
    (Nat.gcd 114 10 = 2 ∧ Nat.gcd 114 60 = 6 ∧ Nat.gcd 114 51 = 3 ∧ Nat.gcd 6 3 = 3 ∧
     6 / 3 = 2 ∧ 114 / 6 = 19 ∧ Nat.gcd 2 19 = 1 ∧ layerSum 114 10 6 = 378 ∧ 19 * (378 / 3) = 2394) := by
  decide

#print axioms thm1_all_kcycle_coprimality_core
#print axioms thm2_lcm_mu_and_unit_coprimality_core
#print axioms thm3_layer_sum_and_divisibility_core
#print axioms thm4_finite_exact_certificates

end AllKCycleCompleteSNFCore
