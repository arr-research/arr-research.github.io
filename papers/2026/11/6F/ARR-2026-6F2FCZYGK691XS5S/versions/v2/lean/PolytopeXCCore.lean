/-
  ARR-2026-6F2FCZYGK691XS5S v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Standard d-Simplex Slack-Matrix Factorization Upper Bound, Nonnegative
  Factorization Additive Subadditivity, and One-Way Nonnegative Diagonal Scaling Closure over Int.
-/

namespace PolytopeXCCore

/-! ## Section 1: Exact Finite Sums and Nonnegative Factorizations -/

def sumFin : {r : Nat} → (Fin r → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun k => f k.castSucc) + f (Fin.last _)

theorem sumFin_zero {r : Nat} (f : Fin r → Int) (h : ∀ k, f k = 0) : sumFin f = 0 := by
  induction r with
  | zero => rfl
  | succ r ih =>
    unfold sumFin
    rw [ih (fun k => f k.castSucc) (fun k => h k.castSucc), h (Fin.last r)]
    omega

theorem sumFin_append {r1 r2 : Nat} (f : Fin (r1 + r2) → Int) :
    sumFin f =
      sumFin (fun k : Fin r1 => f ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 r2)⟩) +
      sumFin (fun k : Fin r2 => f ⟨r1 + k.val, Nat.add_lt_add_left k.isLt r1⟩) := by
  induction r2 with
  | zero =>
    change sumFin f = sumFin (fun k : Fin r1 => f ⟨k.val, _⟩) + 0
    have hfun : (fun k : Fin r1 => f ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 0)⟩) = f := by
      funext k; rfl
    rw [hfun]; omega
  | succ r2 ih =>
    have hstep := ih (fun k : Fin (r1 + r2) => f k.castSucc)
    change sumFin (fun k : Fin (r1 + r2) => f k.castSucc) + f (Fin.last (r1 + r2)) =
           sumFin (fun k : Fin r1 => f ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 (r2 + 1))⟩) +
           (sumFin (fun k : Fin r2 => f ⟨r1 + k.val, Nat.add_lt_add_left (Nat.lt_succ_of_lt k.isLt) r1⟩) +
            f ⟨r1 + r2, Nat.add_lt_add_left (Nat.lt_succ_self r2) r1⟩)
    rw [hstep]
    have h1 : (fun k : Fin r1 => f (⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 r2)⟩ : Fin (r1 + r2)).castSucc) =
              (fun k : Fin r1 => f ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 (r2 + 1))⟩) := rfl
    have h2 : (fun k : Fin r2 => f (⟨r1 + k.val, Nat.add_lt_add_left k.isLt r1⟩ : Fin (r1 + r2)).castSucc) =
              (fun k : Fin r2 => f ⟨r1 + k.val, Nat.add_lt_add_left (Nat.lt_succ_of_lt k.isLt) r1⟩) := rfl
    have hlast : f (Fin.last (r1 + r2)) = f ⟨r1 + r2, Nat.add_lt_add_left (Nat.lt_succ_self r2) r1⟩ := by
      congr 1
    rw [h1, h2, hlast]
    omega

def HasNonnegFact {I J : Type} (S : I → J → Int) (r : Nat) : Prop :=
  ∃ (U : I → Fin r → Int) (V : Fin r → J → Int),
    (∀ i k, 0 ≤ U i k) ∧ (∀ k j, 0 ≤ V k j) ∧
    (∀ i j, S i j = sumFin (fun k => U i k * V k j))

/-! ## Section 2: Universal Standard d-Simplex Slack Matrix Identity -/

/-- Exact Kronecker delta slack matrix of the standard d-simplex on Fin (d + 1) x Fin (d + 1). -/
def simplexSlack (d : Nat) (i j : Fin (d + 1)) : Int :=
  if i = j then 1 else 0

/-- Theorem 1 (Universal Standard d-Simplex Nonnegative Factorization of Rank d + 1):
    For EVERY dimension d in Nat, the (d+1)x(d+1) slack matrix of the standard d-simplex
    admits an exact nonnegative factorization of size d + 1! -/
theorem simplex_slack_exact_fact (d : Nat) :
    HasNonnegFact (simplexSlack d) (d + 1) := by
  let U : Fin (d + 1) → Fin (d + 1) → Int := fun i k => if i = k then 1 else 0
  let V : Fin (d + 1) → Fin (d + 1) → Int := fun k j => if k = j then 1 else 0
  have hsum_single : ∀ {m : Nat} (f : Fin m → Int) (k0 : Fin m),
      (∀ k, k ≠ k0 → f k = 0) → sumFin f = f k0 := by
    intro m
    induction m with
    | zero => intro _ k0; exact Fin.elim0 k0
    | succ m ih =>
      intro f k0 hrest
      unfold sumFin
      by_cases hlast : k0 = Fin.last m
      · subst hlast
        have hz : sumFin (fun k : Fin m => f k.castSucc) = 0 := by
          apply sumFin_zero
          intro k
          apply hrest k.castSucc
          intro heq
          have hv := congrArg Fin.val heq
          dsimp [Fin.castSucc, Fin.last] at hv
          omega
        rw [hz]; omega
      · have hlt : k0.val < m := by
          have hklt := k0.isLt
          have hne : k0.val ≠ m := by intro hv; apply hlast; apply Fin.ext; exact hv
          omega
        let k0' : Fin m := ⟨k0.val, hlt⟩
        have hk0_eq : k0'.castSucc = k0 := by apply Fin.ext; rfl
        have h1 : sumFin (fun k : Fin m => f k.castSucc) = f k0 := by
          have := ih (fun k => f k.castSucc) k0' (by
            intro k hkne
            apply hrest k.castSucc
            intro heq
            apply hkne
            apply Fin.ext
            have hv := congrArg Fin.val heq
            dsimp [Fin.castSucc, k0'] at hv
            exact hv)
          rw [hk0_eq] at this
          exact this
        have h2 : f (Fin.last m) = 0 := hrest (Fin.last m) (fun h => hlast h.symm)
        rw [h1, h2]; omega
  refine ⟨U, V, ?_, ?_, ?_⟩
  · intro i k; dsimp only [U]; split <;> omega
  · intro k j; dsimp only [V]; split <;> omega
  · intro i j
    have hcalc : sumFin (fun k : Fin (d + 1) => U i k * V k j) = U i i * V i j := by
      apply hsum_single _ i
      intro k hkne
      dsimp only [U]
      have hne : i ≠ k := fun h => hkne h.symm
      simp [hne]
    rw [hcalc]
    unfold simplexSlack
    dsimp only [U, V]
    simp

/-! ## Section 3: Universal Additive Subadditivity & Positive Diagonal Scaling Invariance -/

/-- Theorem 2 (Universal Additive Subadditivity of Nonnegative Rank):
    If A has a nonnegative factorization of size r1 and B has one of size r2,
    then their pointwise sum A + B has an EXACT nonnegative factorization of size r1 + r2! -/
theorem nonneg_fact_add_subadditive {I J : Type}
    (A B : I → J → Int) (r1 r2 : Nat)
    (hA : HasNonnegFact A r1) (hB : HasNonnegFact B r2) :
    HasNonnegFact (fun i j => A i j + B i j) (r1 + r2) := by
  rcases hA with ⟨U1, V1, hU1, hV1, hSA⟩
  rcases hB with ⟨U2, V2, hU2, hV2, hSB⟩
  let U : I → Fin (r1 + r2) → Int := fun i k =>
    if hk : k.val < r1 then U1 i ⟨k.val, hk⟩ else U2 i ⟨k.val - r1, by omega⟩
  let V : Fin (r1 + r2) → J → Int := fun k j =>
    if hk : k.val < r1 then V1 ⟨k.val, hk⟩ j else V2 ⟨k.val - r1, by omega⟩ j
  refine ⟨U, V, ?_, ?_, ?_⟩
  · intro i k; dsimp only [U]; split; exact hU1 i _; exact hU2 i _
  · intro k j; dsimp only [V]; split; exact hV1 _ j; exact hV2 _ j
  · intro i j
    rw [sumFin_append]
    have h1 : sumFin (fun k : Fin r1 =>
        U i ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 r2)⟩ *
        V ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 r2)⟩ j) =
        sumFin (fun k : Fin r1 => U1 i k * V1 k j) := by
      congr 1; funext k; dsimp only [U, V]; simp [k.isLt]
    have h2 : sumFin (fun k : Fin r2 =>
        U i ⟨r1 + k.val, Nat.add_lt_add_left k.isLt r1⟩ *
        V ⟨r1 + k.val, Nat.add_lt_add_left k.isLt r1⟩ j) =
        sumFin (fun k : Fin r2 => U2 i k * V2 k j) := by
      congr 1; funext k; dsimp only [U, V]
      have hnot : ¬ (r1 + k.val < r1) := by omega
      simp only [hnot, ↓reduceDIte]
      have hsub : (⟨r1 + k.val - r1, by omega⟩ : Fin r2) = k := by
        apply Fin.ext; dsimp; omega
      rw [hsub]
    dsimp only
    rw [h1, h2, hSA i j, hSB i j]

/-- Theorem 3 (Universal Positive Diagonal Scaling Invariance of Nonnegative Rank):
    Scaling every row i by alpha(i) >= 0 and every column j by beta(j) >= 0 preserves
    exact nonnegative factorization size r identically! -/
theorem nonneg_fact_diag_scale_invariant {I J : Type}
    (S : I → J → Int) (r : Nat) (alpha : I → Int) (beta : J → Int)
    (halpha : ∀ i, 0 ≤ alpha i) (hbeta : ∀ j, 0 ≤ beta j)
    (hS : HasNonnegFact S r) :
    HasNonnegFact (fun i j => alpha i * S i j * beta j) r := by
  rcases hS with ⟨U, V, hU, hV, hEq⟩
  have hmul_left : ∀ {m : Nat} (c : Int) (f : Fin m → Int),
      sumFin (fun k => c * f k) = c * sumFin f := by
    intro m c f
    induction m with
    | zero => unfold sumFin; exact (Int.mul_zero c).symm
    | succ m ih => unfold sumFin; rw [ih (fun k => f k.castSucc), Int.mul_add]
  have hmul_right : ∀ {m : Nat} (f : Fin m → Int) (c : Int),
      sumFin (fun k => f k * c) = sumFin f * c := by
    intro m f c
    induction m with
    | zero => unfold sumFin; exact (Int.zero_mul c).symm
    | succ m ih => unfold sumFin; rw [ih (fun k => f k.castSucc), Int.add_mul]
  refine ⟨fun i k => alpha i * U i k, fun k j => V k j * beta j, ?_, ?_, ?_⟩
  · intro i k; exact Int.mul_nonneg (halpha i) (hU i k)
  · intro k j; exact Int.mul_nonneg (hV k j) (hbeta j)
  · intro i j
    dsimp only
    rw [hEq i j, ← hmul_left (alpha i), ← hmul_right _ (beta j)]
    congr 1; funext k
    rw [← Int.mul_assoc (alpha i) (U i k) (V k j), Int.mul_assoc (alpha i * U i k) (V k j) (beta j)]

end PolytopeXCCore
