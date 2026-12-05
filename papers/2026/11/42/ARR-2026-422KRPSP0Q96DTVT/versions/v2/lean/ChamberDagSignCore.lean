/-
  ARR-2026-422KRPSP0Q96DTVT v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Sign-Vector Flag-Target Counting (2^r - 1), Strict-Potential Acyclic
  Chamber DAGs, Half-Space Convexity, and Sign-Flip Strict Objective Ascent.
-/

namespace ChamberDagSignCore

/-! ## Section 1: Universal Objective-Monotone DAG Acyclicity -/

/-- A directed walk of length k in a digraph (V, E) from u to v. -/
inductive DirWalk {V : Type} (E : V → V → Prop) : Nat → V → V → Prop
  | nil (u : V) : DirWalk E 0 u u
  | cons {k : Nat} {u w v : V} (h : E u w) (rest : DirWalk E k w v) : DirWalk E (k + 1) u v

/-- Helper: along any directed walk of length k under a strict integer potential Phi,
    Phi(v) >= Phi(u) + k. -/
theorem walk_potential_gain {V : Type} (E : V → V → Prop) (Phi : V → Int)
    (hmono : ∀ u v : V, E u v → Phi u < Phi v) :
    ∀ (k : Nat) (u v : V), DirWalk E k u v → Phi u + (k : Int) ≤ Phi v := by
  intro k
  induction k with
  | zero =>
    intro u v hw
    cases hw
    omega
  | succ k ih =>
    intro u v hw
    cases hw with
    | cons hstep hrest =>
      have h1 := hmono _ _ hstep
      have h2 := ih _ _ hrest
      omega

/-- Theorem 1 (Universal Strict-Potential DAG Acyclicity):
    For ANY vertex type V, ANY edge relation E, and ANY objective potential Phi : V -> Int
    strictly increasing along every directed edge (E u v -> Phi u < Phi v),
    NO directed cycle of ANY positive length k >= 1 exists from any vertex u to u! -/
theorem strict_potential_acyclic {V : Type} (E : V → V → Prop) (Phi : V → Int)
    (hmono : ∀ u v : V, E u v → Phi u < Phi v)
    (k : Nat) (hk : 1 ≤ k) (u : V) : ¬ DirWalk E k u u := by
  intro hcyc
  have hgain := walk_potential_gain E Phi hmono k u u hcyc
  omega

/-! ## Section 2: Exact Non-Empty Sign-Flip Target Count (2^r - 1) -/

/-- Count of all Boolean masks of length r (encoded recursively). -/
def maskCount : Nat → Nat
  | 0 => 1
  | r + 1 => 2 * maskCount r

/-- Recurrence check: non-empty masks count maskCount r - 1 equals 2^r - 1. -/
theorem nonempty_flag_targets_count (r : Nat) :
    maskCount r = 2 ^ r ∧ (1 ≤ maskCount r ∧ maskCount r - 1 = 2 ^ r - 1) := by
  have hpow : maskCount r = 2 ^ r := by
    induction r with
    | zero => rfl
    | succ r ih =>
      unfold maskCount
      rw [ih, Nat.pow_succ, Nat.mul_comm]
  have hpos : 1 ≤ 2 ^ r := Nat.one_le_pow r 2 (by decide)
  refine ⟨hpow, ?_, ?_⟩
  · rw [hpow]; exact hpos
  · rw [hpow]

/-- Sign flip of a sign vector s : Fin m -> Int on mask M : Fin m -> Bool. -/
def flipSigns {m : Nat} (s : Fin m → Int) (M : Fin m → Bool) (i : Fin m) : Int :=
  if M i then -s i else s i

/-- Theorem 2 (Universal Sign-Flip Involution & Distinctness for Non-Empty Masks):
    For ANY dimension m, ANY nonzero sign vector s (s i != 0 for all i), and ANY mask M:
      (a) flipping twice by M restores s identically (flipSigns (flipSigns s M) M = s);
      (b) if M is non-empty (exists i, M i = true), then flipSigns s M != s;
      (c) distinct masks M1 != M2 produce distinct target sign vectors flipSigns s M1 != flipSigns s M2! -/
theorem sign_flip_involution_and_injective {m : Nat} (s : Fin m → Int)
    (hnz : ∀ i : Fin m, s i ≠ 0) :
    (∀ M i, flipSigns (flipSigns s M) M i = s i) ∧
    (∀ M, (∃ i, M i = true) → flipSigns s M ≠ s) ∧
    (∀ M1 M2, flipSigns s M1 = flipSigns s M2 → M1 = M2) := by
  refine ⟨?_, ?_, ?_⟩
  · intro M i
    unfold flipSigns
    cases M i <;> simp
  · intro M ⟨i, hi⟩ heq
    have hval := congrArg (fun f => f i) heq
    unfold flipSigns at hval
    rw [hi] at hval
    simp at hval
    have := hnz i
    omega
  · intro M1 M2 heq
    funext i
    have hval := congrArg (fun f => f i) heq
    unfold flipSigns at hval
    have hni := hnz i
    cases h1 : M1 i <;> cases h2 : M2 i <;> simp [h1, h2] at hval ⊢
    · omega
    · omega

/-! ## Section 3: Universal Half-Space Convexity & Strict Sign-Flip Objective Ascent -/

/-- Exact integer inner product over Fin d. -/
def dotFin : {d : Nat} → (Fin d → Int) → (Fin d → Int) → Int
  | 0, _, _ => 0
  | _ + 1, a, b => dotFin (fun i => a i.castSucc) (fun i => b i.castSucc) + a (Fin.last _) * b (Fin.last _)

theorem dotFin_linear {d : Nat} (a x y : Fin d → Int) (l1 l2 : Int) :
    dotFin a (fun i => l1 * x i + l2 * y i) = l1 * dotFin a x + l2 * dotFin a y := by
  induction d with
  | zero =>
    unfold dotFin
    simp
  | succ d ih =>
    unfold dotFin
    rw [ih (fun i => a i.castSucc) (fun i => x i.castSucc) (fun i => y i.castSucc)]
    have hlast : a (Fin.last d) * (l1 * x (Fin.last d) + l2 * y (Fin.last d)) =
        l1 * (a (Fin.last d) * x (Fin.last d)) + l2 * (a (Fin.last d) * y (Fin.last d)) := by
      rw [Int.mul_add]
      have t1 : a (Fin.last d) * (l1 * x (Fin.last d)) = l1 * (a (Fin.last d) * x (Fin.last d)) := by
        rw [← Int.mul_assoc, Int.mul_comm (a (Fin.last d)) l1, Int.mul_assoc]
      have t2 : a (Fin.last d) * (l2 * y (Fin.last d)) = l2 * (a (Fin.last d) * y (Fin.last d)) := by
        rw [← Int.mul_assoc, Int.mul_comm (a (Fin.last d)) l2, Int.mul_assoc]
      rw [t1, t2]
    rw [hlast, Int.mul_add, Int.mul_add]
    omega

/-- Theorem 3 (Universal Affine Half-Space Convexity over Arbitrary Dimension d):
    If a.x >= b and a.y >= b, then for any nonnegative integer weights l1, l2 >= 0,
    a.(l1*x + l2*y) >= (l1 + l2)*b. -/
theorem halfspace_convex {d : Nat} (a x y : Fin d → Int) (b l1 l2 : Int)
    (hl1 : 0 ≤ l1) (hl2 : 0 ≤ l2) (hx : b ≤ dotFin a x) (hy : b ≤ dotFin a y) :
    (l1 + l2) * b ≤ dotFin a (fun i => l1 * x i + l2 * y i) := by
  rw [dotFin_linear, Int.add_mul]
  have h1 : l1 * b ≤ l1 * dotFin a x := Int.mul_le_mul_of_nonneg_left hx hl1
  have h2 : l2 * b ≤ l2 * dotFin a y := Int.mul_le_mul_of_nonneg_left hy hl2
  omega

/-- Theorem 4 (Universal Strict Objective Ascent Under Non-Empty Positive Sign Flip):
    For arbitrary dimension d, positive objective-weight vector w (w i > 0 for all i),
    negative-aligned chamber sign vector s (s i < 0 for all i), and any non-empty mask M,
    flipping s by M strictly increases the linear objective dotFin w (flipSigns s M) > dotFin w s! -/
theorem sign_flip_strict_ascent {d : Nat} (w s : Fin d → Int) (M : Fin d → Bool)
    (hw : ∀ i : Fin d, 0 < w i) (hs : ∀ i : Fin d, s i < 0)
    (hne : ∃ i : Fin d, M i = true) :
    dotFin w s < dotFin w (flipSigns s M) := by
  -- Prove general helper: dotFin w (flipSigns s M) >= dotFin w s always, and > if some M i = true
  have hge : ∀ {n : Nat} (w s : Fin n → Int) (M : Fin n → Bool),
      (∀ i, 0 < w i) → (∀ i, s i < 0) → dotFin w s ≤ dotFin w (flipSigns s M) := by
    intro n
    induction n with
    | zero => intros; unfold dotFin; omega
    | succ n ih =>
      intro w s M hw hs
      unfold dotFin
      have hpre := ih (fun i => w i.castSucc) (fun i => s i.castSucc) (fun i => M i.castSucc)
        (fun i => hw i.castSucc) (fun i => hs i.castSucc)
      have hcast : (fun i : Fin n => flipSigns s M i.castSucc) =
          flipSigns (fun i => s i.castSucc) (fun i => M i.castSucc) := rfl
      rw [hcast]
      have hlast : w (Fin.last n) * s (Fin.last n) ≤ w (Fin.last n) * flipSigns s M (Fin.last n) := by
        unfold flipSigns
        cases M (Fin.last n)
        · simp
        · simp
          have hwi := hw (Fin.last n)
          have hsi := hs (Fin.last n)
          have hneg : s (Fin.last n) ≤ -s (Fin.last n) := by omega
          exact Int.mul_le_mul_of_nonneg_left hneg (by omega)
      omega
  induction d with
  | zero =>
    rcases hne with ⟨i, _⟩
    exact Fin.elim0 i
  | succ d ih =>
    unfold dotFin
    have hcast : (fun i : Fin d => flipSigns s M i.castSucc) =
        flipSigns (fun i => s i.castSucc) (fun i => M i.castSucc) := rfl
    rw [hcast]
    by_cases hlastM : M (Fin.last d) = true
    · have hpre := hge (fun i => w i.castSucc) (fun i => s i.castSucc) (fun i => M i.castSucc)
        (fun i => hw i.castSucc) (fun i => hs i.castSucc)
      have hlast : w (Fin.last d) * s (Fin.last d) < w (Fin.last d) * flipSigns s M (Fin.last d) := by
        unfold flipSigns
        rw [hlastM]; simp
        have hwi := hw (Fin.last d)
        have hsi := hs (Fin.last d)
        have hlt : s (Fin.last d) < -s (Fin.last d) := by omega
        exact Int.mul_lt_mul_of_pos_left hlt hwi
      omega
    · have hpre_ne : ∃ i : Fin d, M i.castSucc = true := by
        rcases hne with ⟨j, hj⟩
        by_cases hjeq : j.val < d
        · exact ⟨⟨j.val, hjeq⟩, hj⟩
        · have hjlast : j = Fin.last d := by
            apply Fin.ext; dsimp [Fin.last]; omega
          rw [hjlast] at hj
          exact absurd hj hlastM
      have hpre := ih (fun i => w i.castSucc) (fun i => s i.castSucc) (fun i => M i.castSucc)
        (fun i => hw i.castSucc) (fun i => hs i.castSucc) hpre_ne
      have hlast : w (Fin.last d) * s (Fin.last d) ≤ w (Fin.last d) * flipSigns s M (Fin.last d) := by
        unfold flipSigns
        cases hM : M (Fin.last d)
        · simp
        · exact absurd hM hlastM
      omega

end ChamberDagSignCore
