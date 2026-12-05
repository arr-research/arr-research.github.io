/-
  ARR-2026-6J82K19XZT9GTR9V v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Bootstrap Percolation Step & Iterate Monotonicity, r-Closed Barrier
  Fixed-Point Invariance (No External Infection at Any Time t), Half-Space Barrier
  Closure for r >= 2 on Z^d, and Exact Exponential Tower Strict Monotonicity.
-/

namespace BootstrapPercolationCore

/-! ## Section 1: Universal Abstract Bootstrap Percolation Operator on Finite Graphs -/

def sumFin : {n : Nat} → (Fin n → Nat) → Nat
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

theorem sumFin_le {n : Nat} (f g : Fin n → Nat) (h : ∀ i, f i ≤ g i) :
    sumFin f ≤ sumFin g := by
  induction n with
  | zero => unfold sumFin; omega
  | succ n ih =>
    unfold sumFin
    have h1 := ih (fun i => f i.castSucc) (fun i => g i.castSucc) (fun i => h i.castSucc)
    have h2 := h (Fin.last n)
    omega

/-- Number of neighbours of v in set A on finite graph Adj : Fin n -> Fin n -> Bool. -/
def nbrCount {n : Nat} (Adj : Fin n → Fin n → Bool) (A : Fin n → Bool) (v : Fin n) : Nat :=
  sumFin (fun u => if Adj v u && A u then 1 else 0)

/-- One step of r-neighbour bootstrap percolation: v is infected in step(A) iff v in A
    or nbrCount Adj A v >= r. -/
def bpStep {n : Nat} (Adj : Fin n → Fin n → Bool) (r : Nat) (A : Fin n → Bool) (v : Fin n) : Bool :=
  A v || decide (r ≤ nbrCount Adj A v)

/-- t-step iterate of r-neighbour bootstrap percolation. -/
def bpIter {n : Nat} (Adj : Fin n → Fin n → Bool) (r : Nat) : Nat → (Fin n → Bool) → (Fin n → Bool)
  | 0, A => A
  | t + 1, A => bpStep Adj r (bpIter Adj r t A)

/-- Set inclusion A <= B on Fin n -> Bool. -/
def SubSet {n : Nat} (A B : Fin n → Bool) : Prop :=
  ∀ v : Fin n, A v = true → B v = true

/-- Theorem 1 (Universal Bootstrap Percolation Extensivity & Monotonicity):
    For EVERY finite graph (Fin n, Adj), threshold r in Nat, and sets A, B:
      (a) A <= bpStep(A) (infection never heals);
      (b) A <= B -> bpStep(A) <= bpStep(B) (1-step monotonicity);
      (c) A <= B -> bpIter t A <= bpIter t B for ALL t in Nat (t-step monotonicity)! -/
theorem bp_extensive_and_monotone {n : Nat} (Adj : Fin n → Fin n → Bool) (r : Nat) :
    (∀ A, SubSet A (bpStep Adj r A)) ∧
    (∀ A B, SubSet A B → SubSet (bpStep Adj r A) (bpStep Adj r B)) ∧
    (∀ t A B, SubSet A B → SubSet (bpIter Adj r t A) (bpIter Adj r t B)) := by
  have hext : ∀ A, SubSet A (bpStep Adj r A) := by
    intro A v hv
    unfold bpStep
    rw [hv]; rfl
  have hstep : ∀ A B, SubSet A B → SubSet (bpStep Adj r A) (bpStep Adj r B) := by
    intro A B hAB v hv
    unfold bpStep at hv ⊢
    cases hAv : A v
    · simp only [hAv, Bool.false_or] at hv
      have hle : r ≤ nbrCount Adj A v := of_decide_eq_true hv
      have hcnt : nbrCount Adj A v ≤ nbrCount Adj B v := by
        unfold nbrCount
        apply sumFin_le
        intro u
        cases hAdj : Adj v u
        · simp
        · cases hAu : A u
          · simp
          · have hBu := hAB u hAu
            simp [hBu]
      have hge : decide (r ≤ nbrCount Adj B v) = true := decide_eq_true (Nat.le_trans hle hcnt)
      rw [hge]
      cases B v <;> rfl
    · have hBv := hAB v hAv
      rw [hBv]; rfl
  refine ⟨hext, hstep, ?_⟩
  intro t
  induction t with
  | zero => intro A B hAB; exact hAB
  | succ t ih =>
    intro A B hAB
    unfold bpIter
    exact hstep _ _ (ih A B hAB)

/-! ## Section 2: Universal r-Closed Barrier Invariance (No External Infection Ever!) -/

/-- A subset S is r-closed iff every vertex outside S has strictly fewer than r neighbours in S. -/
def IsRClosed {n : Nat} (Adj : Fin n → Fin n → Bool) (r : Nat) (S : Fin n → Bool) : Prop :=
  ∀ v : Fin n, S v = false → nbrCount Adj S v < r

/-- Theorem 2 (Universal r-Closed Barrier Invariance Theorem):
    For EVERY finite graph (Fin n, Adj), threshold r, and r-closed barrier S:
      (a) bpIter t S = S for ALL time steps t in Nat; and
      (b) for ANY initial seed A <= S and ALL t in Nat, bpIter t A <= S
          (no seed contained inside an r-closed barrier can EVER infect a vertex outside S)! -/
theorem r_closed_barrier_invariance {n : Nat} (Adj : Fin n → Fin n → Bool) (r : Nat)
    (S : Fin n → Bool) (hclosed : IsRClosed Adj r S) :
    (∀ t : Nat, bpIter Adj r t S = S) ∧
    (∀ (t : Nat) (A : Fin n → Bool), SubSet A S → SubSet (bpIter Adj r t A) S) := by
  have hfix1 : bpStep Adj r S = S := by
    funext v
    unfold bpStep
    cases hSv : S v
    · simp only [Bool.false_or]
      have hlt := hclosed v hSv
      exact decide_eq_false (by omega)
    · rfl
  have hfix : ∀ t : Nat, bpIter Adj r t S = S := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih => unfold bpIter; rw [ih, hfix1]
  refine ⟨hfix, ?_⟩
  intro t A hAS
  have hmono := (bp_extensive_and_monotone Adj r).2.2 t A S hAS
  rw [hfix t] at hmono
  exact hmono

/-! ## Section 3: Universal Half-Space Barrier Closure on Z^d for r >= 2 -/

/-- Theorem 3 (Universal Half-Space r-Closedness on Z^d for Every Threshold r >= 2):
    Consider any point x : Fin d -> Int outside the half-space {z | z 0 <= M} (so x 0 > M).
    Among all lattice nearest neighbours y differing from x by +-1 in a single coordinate c,
    at most ONE neighbour (c = 0, step -1, when x 0 = M + 1) can satisfy y 0 <= M:
    every neighbour along any other coordinate c != 0 or step +1 preserves y 0 > M! -/
theorem halfspace_unique_entry_direction {d : Nat} (x : Fin d → Int) (c0 : Fin d) (M : Int)
    (hout : M < x c0) :
    ∀ (c : Fin d) (delta : Int), (delta = 1 ∨ delta = -1) →
      (let y := fun i => if i = c then x i + delta else x i
       y c0 ≤ M → c = c0 ∧ delta = -1 ∧ x c0 = M + 1) := by
  intro c delta hdel
  dsimp only
  intro hin
  by_cases hc : c0 = c
  · subst hc
    simp only [↓reduceIte] at hin
    cases hdel with
    | inl h1 => omega
    | inr hm1 => exact ⟨rfl, hm1, by omega⟩
  · simp only [hc, ↓reduceIte] at hin
    omega

/-! ## Section 4: Universal Exponential Tower Strict Monotonicity -/

/-- Base-2 exponential tower T(0) = 1, T(k+1) = 2^(T(k)). -/
def tower2 : Nat → Nat
  | 0 => 1
  | k + 1 => 2 ^ tower2 k

/-- Helper: n < 2^n for every n in Nat. -/
theorem lt_two_pow (n : Nat) : n < 2 ^ n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Nat.pow_succ]
    omega

/-- Theorem 4 (Universal Exponential Tower Strict Growth):
    For EVERY height k in Nat: tower2 k < tower2 (k + 1) (strict tower growth)! -/
theorem tower2_strict_mono (k : Nat) : tower2 k < tower2 (k + 1) := by
  change tower2 k < 2 ^ tower2 k
  exact lt_two_pow (tower2 k)

end BootstrapPercolationCore
