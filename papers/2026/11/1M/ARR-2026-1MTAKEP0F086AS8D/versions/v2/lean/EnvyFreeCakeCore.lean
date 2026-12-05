/-
  ARR-2026-1MTAKEP0F086AS8D v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Cut-and-Choose Envy-Freeness, Arbitrary-n Contiguous Cut Telescoping,
  Lipschitz Grid-Snapping eps-Envy-Free Preservation, and Envy-Free Implies Proportionality.
-/

namespace EnvyFreeCakeCore

/-! ## Section 1: Universal 2-Agent Cut-and-Choose Exact Envy-Freeness -/

/-- Theorem 1 (Universal 2-Agent Cut-and-Choose Envy-Freeness):
    For ANY integer valuations v1_A, v1_B (agent 1) and v2_A, v2_B (agent 2)
    on a bipartition (A, B) where agent 1 cuts equally (v1_A = v1_B):
    assigning agent 2 their preferred piece and agent 1 the remaining piece
    yields an EXACT envy-free allocation for BOTH agents! -/
theorem cut_and_choose_envy_free (v1A v1B v2A v2B : Int) (hcut : v1A = v1B) :
    ∃ (a1 a2 b1 b2 : Int),
      ((a1 = v1A ∧ a2 = v2B ∧ b1 = v1B ∧ b2 = v2A) ∨
       (a1 = v1B ∧ a2 = v2A ∧ b1 = v1A ∧ b2 = v2B)) ∧
      b1 ≤ a1 ∧ b2 ≤ a2 := by
  by_cases h : v2A ≤ v2B
  · exact ⟨v1A, v2B, v1B, v2A, Or.inl ⟨rfl, rfl, rfl, rfl⟩, by omega, h⟩
  · exact ⟨v1B, v2A, v1A, v2B, Or.inr ⟨rfl, rfl, rfl, rfl⟩, by omega, by omega⟩

/-! ## Section 2: Universal Arbitrary-n Contiguous Partition Conservation -/

def sumFin : {n : Nat} → (Fin n → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

/-- Theorem 2 (Universal Contiguous Cake-Partition Telescoping Conservation):
    For EVERY agent count n in Nat and ANY cut-point vector c : Fin (n + 1) -> Int
    with c 0 = 0 and c (Fin.last n) = M:
      the sum of all n contiguous piece lengths (c(i+1) - c(i)) equals M identically! -/
theorem contiguous_cuts_telescope :
    ∀ (n : Nat) (c : Fin (n + 1) → Int),
      sumFin (fun i : Fin n => c i.succ - c i.castSucc) = c (Fin.last n) - c ⟨0, Nat.zero_lt_succ n⟩ := by
  intro n
  induction n with
  | zero =>
    intro c
    unfold sumFin
    have h0 : (Fin.last 0 : Fin 1) = ⟨0, Nat.zero_lt_succ 0⟩ := by apply Fin.ext; rfl
    rw [h0]; omega
  | succ n ih =>
    intro c
    unfold sumFin
    have hpre := ih (fun k : Fin (n + 1) => c k.castSucc)
    have hcast : (fun i : Fin n => c i.castSucc.succ - c i.castSucc.castSucc) =
                 (fun i : Fin n => c i.succ.castSucc - c i.castSucc.castSucc) := by
      funext i
      have heq : i.castSucc.succ = i.succ.castSucc := by apply Fin.ext; rfl
      rw [heq]
    dsimp only
    rw [hcast, hpre]
    have hlast : (Fin.last n).castSucc = (Fin.last n).castSucc := rfl
    have hlast2 : (Fin.last n).succ = Fin.last (n + 1) := by apply Fin.ext; rfl
    have hzero : (⟨0, Nat.zero_lt_succ n⟩ : Fin (n + 1)).castSucc = ⟨0, Nat.zero_lt_succ (n + 1)⟩ := by
      apply Fin.ext; rfl
    rw [hlast2, hzero]
    omega

/-! ## Section 3: Universal Lipschitz Grid-Snapping eps-Envy-Free Preservation -/

/-- Theorem 3 (Universal Lipschitz Grid-Snapping eps-Envy-Free Transfer):
    For ANY agent valuation pair (u_own, u_other) on exact cuts and snapped grid values
    (g_own, g_other) satisfying Lipschitz perturbation bounds |g_own - u_own| <= E1 and
    |g_other - u_other| <= E2:
    if exact envy is at most delta (u_other - u_own <= delta) and delta + E1 + E2 <= eps,
    then the snapped grid allocation is universally eps-envy-free (g_other - g_own <= eps)! -/
theorem lipschitz_grid_snap_eps_ef
    (u_own u_other g_own g_other delta E1 E2 eps : Int)
    (hef : u_other - u_own ≤ delta)
    (h1 : u_own - E1 ≤ g_own)
    (h2 : g_other ≤ u_other + E2)
    (hbud : delta + E1 + E2 ≤ eps) :
    g_other - g_own ≤ eps := by
  omega

/-! ## Section 4: Universal Envy-Free Implies Proportionality over Arbitrary n Agents -/

theorem sumFin_le_sumFin {n : Nat} (f g : Fin n → Int) (h : ∀ i, f i ≤ g i) :
    sumFin f ≤ sumFin g := by
  induction n with
  | zero => unfold sumFin; omega
  | succ n ih =>
    unfold sumFin
    have h1 := ih (fun i => f i.castSucc) (fun i => g i.castSucc) (fun i => h i.castSucc)
    have h2 := h (Fin.last n)
    omega

theorem sumFin_const (n : Nat) (c : Int) :
    sumFin (fun _ : Fin n => c) = (n : Int) * c := by
  induction n with
  | zero => unfold sumFin; simp
  | succ n ih =>
    unfold sumFin
    dsimp only
    rw [ih]
    have hcast : ((n + 1 : Nat) : Int) = (n : Int) + 1 := by omega
    rw [hcast, Int.add_mul, Int.one_mul]

/-- Theorem 4 (Universal eps-Envy-Free Implies Approximate Proportionality over Arbitrary n):
    If agent i evaluates all n pieces at v : Fin n -> Int summing to V, and experiences
    at most eps envy toward every piece j (v j <= v i + eps for all j : Fin n), then:
      V <= n * (v i + eps)!
    (In particular, for exact envy-freeness eps = 0, v i >= V / n universally!) -/
theorem eps_envy_free_implies_proportional {n : Nat} (v : Fin n → Int) (i : Fin n) (eps : Int)
    (hef : ∀ j : Fin n, v j ≤ v i + eps) :
    sumFin v ≤ (n : Int) * (v i + eps) := by
  have h1 : sumFin v ≤ sumFin (fun _ : Fin n => v i + eps) := sumFin_le_sumFin v _ hef
  rw [sumFin_const] at h1
  exact h1

end EnvyFreeCakeCore
