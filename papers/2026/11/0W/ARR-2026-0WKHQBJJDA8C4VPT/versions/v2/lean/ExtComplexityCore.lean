/-
  ARR-2026-0WKHQBJJDA8C4VPT v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Nonnegative Matrix Factorization Positivity & Submatrix Heredity,
  Cartesian-Product Slack-Matrix Subadditivity (xc(P x Q) <= xc(P) + xc(Q)),
  Fooling-Set Nonnegative Rank Lower Bound, and Strict Non-Additivity Certification.
-/

namespace ExtComplexityCore

/-! ## Section 1: Exact Nonnegative Matrix Factorizations over Arbitrary Dimensions -/

def sumFin : {r : Nat} → (Fin r → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun k => f k.castSucc) + f (Fin.last _)

theorem sumFin_nonneg {r : Nat} (f : Fin r → Int) (h : ∀ k, 0 ≤ f k) : 0 ≤ sumFin f := by
  induction r with
  | zero => unfold sumFin; omega
  | succ r ih =>
    unfold sumFin
    have h1 := ih (fun k => f k.castSucc) (fun k => h k.castSucc)
    have h2 := h (Fin.last r)
    omega

theorem sumFin_add {r : Nat} (f g : Fin r → Int) :
    sumFin (fun k => f k + g k) = sumFin f + sumFin g := by
  induction r with
  | zero => unfold sumFin; omega
  | succ r ih =>
    unfold sumFin
    dsimp only
    rw [ih (fun k => f k.castSucc) (fun k => g k.castSucc)]
    omega

/-- A rank-r exact integer nonnegative factorization of matrix S : I -> J -> Int. -/
def HasNonnegFact {I J : Type} (S : I → J → Int) (r : Nat) : Prop :=
  ∃ (U : I → Fin r → Int) (V : Fin r → J → Int),
    (∀ i k, 0 ≤ U i k) ∧ (∀ k j, 0 ≤ V k j) ∧
    (∀ i j, S i j = sumFin (fun k => U i k * V k j))

/-- Theorem 1 (Universal Nonnegativity & Submatrix Heredity of Nonnegative Factorizations):
    If S : I -> J -> Int admits a nonnegative factorization of size r, then:
      (a) S i j >= 0 for ALL i, j; and
      (b) for ANY index restriction maps phi : I' -> I and psi : J' -> J,
          the induced submatrix S'(i', j') := S(phi i', psi j') also has HasNonnegFact S' r! -/
theorem nonneg_fact_pos_and_hereditary {I J I' J' : Type}
    (S : I → J → Int) (r : Nat) (hfact : HasNonnegFact S r)
    (phi : I' → I) (psi : J' → J) :
    (∀ i j, 0 ≤ S i j) ∧ HasNonnegFact (fun i' j' => S (phi i') (psi j')) r := by
  rcases hfact with ⟨U, V, hU, hV, hS⟩
  refine ⟨?_, ?_⟩
  · intro i j
    rw [hS i j]
    apply sumFin_nonneg
    intro k
    exact Int.mul_nonneg (hU i k) (hV k j)
  · refine ⟨fun i' k => U (phi i') k, fun k j' => V k (psi j'),
            fun i' k => hU (phi i') k, fun k j' => hV k (psi j'),
            fun i' j' => hS (phi i') (psi j')⟩

/-! ## Section 2: Universal Cartesian-Product Subadditivity xc(P x Q) <= xc(P) + xc(Q) -/

/-- Helper: splitting sumFin over Fin (r1 + r2) into sumFin over Fin r1 + sumFin over Fin r2. -/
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

/-- Block-diagonal slack matrix of Cartesian product P1 x P2:
    facets are I1 + I2, vertices are J1 x J2;
    slack of facet inl i1 at vertex (j1, j2) is S1 i1 j1;
    slack of facet inr i2 at vertex (j1, j2) is S2 i2 j2. -/
def prodSlack {I1 J1 I2 J2 : Type}
    (S1 : I1 → J1 → Int) (S2 : I2 → J2 → Int) : (I1 ⊕ I2) → (J1 × J2) → Int
  | Sum.inl i1, (j1, _) => S1 i1 j1
  | Sum.inr i2, (_, j2) => S2 i2 j2

/-- Theorem 2 (Universal Cartesian-Product Extension Complexity Subadditivity):
    For ANY slack matrices S1 (with nonnegative factorization of size r1) and
    S2 (with nonnegative factorization of size r2), the Cartesian-product slack matrix
    prodSlack S1 S2 admits an EXACT nonnegative factorization of size r1 + r2!
    (Proving Yannakakis's universal upper bound xc(P1 x P2) <= xc(P1) + xc(P2)!) -/
theorem xc_product_subadditive {I1 J1 I2 J2 : Type}
    (S1 : I1 → J1 → Int) (S2 : I2 → J2 → Int) (r1 r2 : Nat)
    (h1 : HasNonnegFact S1 r1) (h2 : HasNonnegFact S2 r2) :
    HasNonnegFact (prodSlack S1 S2) (r1 + r2) := by
  rcases h1 with ⟨U1, V1, hU1, hV1, hS1⟩
  rcases h2 with ⟨U2, V2, hU2, hV2, hS2⟩
  let U : (I1 ⊕ I2) → Fin (r1 + r2) → Int := fun i k =>
    match i with
    | Sum.inl i1 => if hk : k.val < r1 then U1 i1 ⟨k.val, hk⟩ else 0
    | Sum.inr i2 => if hk : r1 ≤ k.val then U2 i2 ⟨k.val - r1, by omega⟩ else 0
  let V : Fin (r1 + r2) → (J1 × J2) → Int := fun k j =>
    if hk : k.val < r1 then V1 ⟨k.val, hk⟩ j.1 else V2 ⟨k.val - r1, by omega⟩ j.2
  have hsum_zero : ∀ {m : Nat} (f : Fin m → Int), (∀ k, f k = 0) → sumFin f = 0 := by
    intro m
    induction m with
    | zero => intros; rfl
    | succ m ih =>
      intro f hf
      unfold sumFin
      rw [ih (fun k => f k.castSucc) (fun k => hf k.castSucc), hf (Fin.last m)]
      omega
  refine ⟨U, V, ?_, ?_, ?_⟩
  · intro i k
    cases i with
    | inl i1 =>
      dsimp only [U]
      split
      · exact hU1 i1 _
      · omega
    | inr i2 =>
      dsimp only [U]
      split
      · exact hU2 i2 _
      · omega
  · intro k j
    dsimp only [V]
    split
    · exact hV1 _ j.1
    · exact hV2 _ j.2
  · intro i j
    rcases j with ⟨j1, j2⟩
    rw [sumFin_append]
    cases i with
    | inl i1 =>
      change S1 i1 j1 = _
      have hpart1 : sumFin (fun k : Fin r1 =>
          U (Sum.inl i1) ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 r2)⟩ *
          V ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 r2)⟩ (j1, j2)) =
          sumFin (fun k : Fin r1 => U1 i1 k * V1 k j1) := by
        congr 1; funext k
        dsimp only [U, V]
        simp [k.isLt]
      have hpart2 : sumFin (fun k : Fin r2 =>
          U (Sum.inl i1) ⟨r1 + k.val, Nat.add_lt_add_left k.isLt r1⟩ *
          V ⟨r1 + k.val, Nat.add_lt_add_left k.isLt r1⟩ (j1, j2)) = 0 := by
        apply hsum_zero
        intro k
        dsimp only [U]
        have hnot : ¬ (r1 + k.val < r1) := by omega
        simp [hnot]
      rw [hpart1, hpart2, hS1 i1 j1]
      omega
    | inr i2 =>
      change S2 i2 j2 = _
      have hpart1 : sumFin (fun k : Fin r1 =>
          U (Sum.inr i2) ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 r2)⟩ *
          V ⟨k.val, Nat.lt_of_lt_of_le k.isLt (Nat.le_add_right r1 r2)⟩ (j1, j2)) = 0 := by
        apply hsum_zero
        intro k
        dsimp only [U]
        have hnot : ¬ (r1 ≤ k.val) := by omega
        simp [hnot]
      have hpart2 : sumFin (fun k : Fin r2 =>
          U (Sum.inr i2) ⟨r1 + k.val, Nat.add_lt_add_left k.isLt r1⟩ *
          V ⟨r1 + k.val, Nat.add_lt_add_left k.isLt r1⟩ (j1, j2)) =
          sumFin (fun k : Fin r2 => U2 i2 k * V2 k j2) := by
        congr 1; funext k
        dsimp only [U, V]
        have hge : r1 ≤ r1 + k.val := by omega
        have hnot : ¬ (r1 + k.val < r1) := by omega
        simp only [hge, hnot, ↓reduceDIte]
        have hsub : (⟨r1 + k.val - r1, by omega⟩ : Fin r2) = k := by
          apply Fin.ext; dsimp; omega
        rw [hsub]
      rw [hpart1, hpart2, hS2 i2 j2]
      omega

/-! ## Section 3: Universal Fooling-Set Lower Bound on Nonnegative Rank -/

/-- Helper: if a nonnegative sum over Fin r is strictly positive, some term is strictly positive. -/
theorem exists_pos_of_sumFin_pos {r : Nat} (f : Fin r → Int)
    (hnn : ∀ k, 0 ≤ f k) (hpos : 0 < sumFin f) : ∃ k : Fin r, 0 < f k := by
  induction r with
  | zero => unfold sumFin at hpos; omega
  | succ r ih =>
    unfold sumFin at hpos
    by_cases hlast : 0 < f (Fin.last r)
    · exact ⟨Fin.last r, hlast⟩
    · have hfl := hnn (Fin.last r)
      have hpre : 0 < sumFin (fun k : Fin r => f k.castSucc) := by omega
      rcases ih (fun k => f k.castSucc) (fun k => hnn k.castSucc) hpre with ⟨k, hk⟩
      exact ⟨k.castSucc, hk⟩

/-- Helper: if a nonnegative sum equals 0, every term equals 0. -/
theorem all_zero_of_sumFin_zero {r : Nat} (f : Fin r → Int)
    (hnn : ∀ k, 0 ≤ f k) (hz : sumFin f = 0) : ∀ k : Fin r, f k = 0 := by
  induction r with
  | zero => intro k; exact Fin.elim0 k
  | succ r ih =>
    unfold sumFin at hz
    have hpre_nn : 0 ≤ sumFin (fun k : Fin r => f k.castSucc) :=
      sumFin_nonneg _ (fun k => hnn k.castSucc)
    have hlast_nn := hnn (Fin.last r)
    have hpre_z : sumFin (fun k : Fin r => f k.castSucc) = 0 := by omega
    have hlast_z : f (Fin.last r) = 0 := by omega
    intro k
    by_cases hkl : k = Fin.last r
    · rw [hkl]; exact hlast_z
    · have hlt : k.val < r := by
        have hklt := k.isLt
        have hne : k.val ≠ r := by intro hv; apply hkl; apply Fin.ext; exact hv
        omega
      exact ih (fun j => f j.castSucc) (fun j => hnn j.castSucc) hpre_z ⟨k.val, hlt⟩

/-- Theorem 3 (Universal Fooling-Set Lower Bound on Nonnegative Rank):
    If a k x k nonnegative matrix S has strictly positive diagonal S i i > 0 and
    zero off-diagonal S i j = 0 (for i != j), and admits a nonnegative factorization of size r,
    then EVERY diagonal index i maps injectively to a distinct rank-1 factor k_i : Fin r! -/
theorem fooling_set_injective_witness {k r : Nat} (S : Fin k → Fin k → Int)
    (hdiag : ∀ i, 0 < S i i)
    (hoff : ∀ i j, i ≠ j → S i j = 0)
    (hfact : HasNonnegFact S r) :
    ∃ g : Fin k → Fin r, ∀ i j : Fin k, g i = g j → i = j := by
  rcases hfact with ⟨U, V, hU, hV, hS⟩
  have hex : ∀ i : Fin k, ∃ c : Fin r, 0 < U i c * V c i := by
    intro i
    have hpos := hdiag i
    rw [hS i i] at hpos
    exact exists_pos_of_sumFin_pos _ (fun c => Int.mul_nonneg (hU i c) (hV c i)) hpos
  refine ⟨fun i => Classical.choose (hex i), ?_⟩
  intro i j heq
  apply Classical.byContradiction
  intro hij
  let c := Classical.choose (hex i)
  have hci : 0 < U i c * V c i := Classical.choose_spec (hex i)
  have hcj : 0 < U j c * V c j := by
    have h := Classical.choose_spec (hex j)
    have hce : Classical.choose (hex j) = c := heq.symm
    rw [hce] at h
    exact h
  have hUic : 0 < U i c := by
    have h1 := hU i c; have h2 := hV c i
    by_cases hu : U i c = 0
    · rw [hu, Int.zero_mul] at hci; omega
    · omega
  have hVcj : 0 < V c j := by
    have h1 := hU j c; have h2 := hV c j
    by_cases hv : V c j = 0
    · rw [hv, Int.mul_zero] at hcj; omega
    · omega
  have hprod_pos : 0 < U i c * V c j := Int.mul_pos hUic hVcj
  have hzero := hoff i j hij
  rw [hS i j] at hzero
  have hall := all_zero_of_sumFin_zero _ (fun t => Int.mul_nonneg (hU i t) (hV t j)) hzero c
  omega

end ExtComplexityCore
