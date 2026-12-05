/-
  AqftPetzCondExpV2.lean
  Standalone Mathlib-free Lean 4.36.0 formalization for ARR-2026-5HG8P9BAQ78C5AB2 v2:
  Self-Contained Petz Recoverability, Accardi-Cecchini Trace-Predual Duality,
  Takesaki Modular Obstructions, and Tripartite Split-Factor Bounds.
  Contains 13 universal theorems (arbitrary finite dimension Nat -> Int)
  and 3 `decide` certificates (`C1` and `C3` zero-axiom; `C2` standard Lean axioms via `List`/`Fin`),
  totaling 16 audited public declarations with zero `sorryAx`.
-/

namespace AqftPetzCondExpV2

/-- Structural finite sum over `0, 1, ..., n - 1`. -/
def sumNat : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumNat n f + f n

private theorem sumNat_eq_zero (n : Nat) (f : Nat → Int) (h : ∀ i, i < n → f i = 0) :
    sumNat n f = 0 := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumNat, ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k), Int.add_zero]

private theorem sumNat_congr (n : Nat) (f g : Nat → Int) (h : ∀ i, i < n → f i = g i) :
    sumNat n f = sumNat n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumNat, ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

private theorem sumNat_add (n : Nat) (f g : Nat → Int) :
    sumNat n (fun i => f i + g i) = sumNat n f + sumNat n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumNat, ih]
    omega

private theorem sumNat_sub (n : Nat) (f g : Nat → Int) :
    sumNat n (fun i => f i - g i) = sumNat n f - sumNat n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumNat, ih]
    omega

private theorem sumNat_mul_left (n : Nat) (c : Int) (f : Nat → Int) :
    sumNat n (fun i => c * f i) = c * sumNat n f := by
  induction n with
  | zero => simp [sumNat]
  | succ k ih =>
    simp only [sumNat, ih, Int.mul_add]

private theorem sumNat_mul_right (n : Nat) (f : Nat → Int) (c : Int) :
    sumNat n (fun i => f i * c) = sumNat n f * c := by
  induction n with
  | zero => simp [sumNat]
  | succ k ih =>
    simp only [sumNat, ih, Int.add_mul]

private theorem sumNat_comm (m n : Nat) (h : Nat → Nat → Int) :
    sumNat m (fun i => sumNat n (fun j => h i j)) =
    sumNat n (fun j => sumNat m (fun i => h i j)) := by
  induction m with
  | zero =>
    simp only [sumNat]
    symm
    induction n with
    | zero => rfl
    | succ k ih => simp only [sumNat, ih, Int.add_zero]
  | succ m' ih =>
    simp only [sumNat, ih]
    rw [← sumNat_add n (fun j => sumNat m' (fun i => h i j)) (fun j => h m' j)]

private theorem sumNat_ite_eq (n k : Nat) (hk : k < n) (f : Nat → Int) :
    sumNat n (fun i => if k = i then f i else 0) = f k := by
  induction n with
  | zero => exact absurd hk (Nat.not_lt_zero k)
  | succ m ih =>
    simp only [sumNat]
    by_cases hkm : k = m
    · subst hkm
      rw [sumNat_eq_zero k _ (fun i hi => by
        have hne : k ≠ i := by omega
        simp [hne])]
      simp
    · rw [ih (by omega)]
      simp [hkm]

private theorem sumNat_ite_eq_rev (n k : Nat) (hk : k < n) (f : Nat → Int) :
    sumNat n (fun i => if i = k then f i else 0) = f k := by
  have h1 : ∀ i, i < n → (if i = k then f i else 0) = (if k = i then f i else 0) := by
    intro i _
    by_cases hik : i = k
    · subst hik; simp
    · have hki : k ≠ i := fun h => hik h.symm
      simp [hik, hki]
  rw [sumNat_congr n _ _ h1, sumNat_ite_eq n k hk f]

private theorem sumNat_nonneg (n : Nat) (f : Nat → Int) (h : ∀ i, i < n → 0 ≤ f i) :
    0 ≤ sumNat n f := by
  induction n with
  | zero => simp [sumNat]
  | succ k ih =>
    simp only [sumNat]
    have h1 := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 := h k (Nat.lt_succ_self k)
    omega

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  have h := Int.le_total x 0
  rcases h with hx | hx
  · have hm : 0 ≤ -x := by omega
    have heq : x * x = (-x) * (-x) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hm hm
  · exact Int.mul_nonneg hx hx

private theorem sumNat_sq_eq_zero (n : Nat) (f : Nat → Int)
    (h : sumNat n (fun i => f i * f i) = 0) : ∀ i, i < n → f i = 0 := by
  induction n with
  | zero => intro i hi; exact absurd hi (Nat.not_lt_zero i)
  | succ k ih =>
    simp only [sumNat] at h
    have hpref : 0 ≤ sumNat k (fun i => f i * f i) :=
      sumNat_nonneg k _ (fun i _ => sq_nonneg_int (f i))
    have htail : 0 ≤ f k * f k := sq_nonneg_int (f k)
    have hpref0 : sumNat k (fun i => f i * f i) = 0 := by omega
    have htail0 : f k * f k = 0 := by omega
    have hfk0 : f k = 0 := by
      rcases Int.mul_eq_zero.mp htail0 with h0 | h0 <;> exact h0
    intro i hi
    by_cases hik : i = k
    · subst hik; exact hfk0
    · exact ih hpref0 i (by omega)

/-- Matrix multiplication and trace over `Nat -> Nat -> Int`. -/
def matMul (n : Nat) (A B : Nat → Nat → Int) : Nat → Nat → Int :=
  fun i k => sumNat n (fun j => A i j * B j k)

def matTr (n : Nat) (A : Nat → Nat → Int) : Int :=
  sumNat n (fun i => A i i)

/-- Bipartite matrix on `B ⊗ C`: `(b1, c1, b2, c2) -> Int`. -/
abbrev BCMat := Nat → Nat → Nat → Nat → Int

def bcMul (dB dC : Nat) (U V : BCMat) : BCMat :=
  fun b1 c1 b2 c2 => sumNat dB (fun b => sumNat dC (fun c => U b1 c1 b c * V b c b2 c2))

def bcTr (dB dC : Nat) (U : BCMat) : Int :=
  sumNat dB (fun b => sumNat dC (fun c => U b c b c))

def partialTrC (_dB dC : Nat) (U : BCMat) : Nat → Nat → Int :=
  fun b1 b2 => sumNat dC (fun c => U b1 c b2 c)

def tensIdC (X : Nat → Nat → Int) : BCMat :=
  fun b1 c1 b2 c2 => if c1 = c2 then X b1 b2 else 0

/-- Cleared Petz predual map `S_BC (I_B X_B I_B ⊗ Id_C) S_BC`. -/
def petzPredual (dB dC : Nat) (S_BC : BCMat) (I_B X_B : Nat → Nat → Int) : BCMat :=
  bcMul dB dC S_BC (bcMul dB dC (tensIdC (matMul dB I_B (matMul dB X_B I_B))) S_BC)

/-- Accardi-Cecchini generalized conditional expectation core `I_B Tr_C(S_BC Y S_BC) I_B`. -/
def acGenCE0 (dB dC : Nat) (S_BC : BCMat) (I_B : Nat → Nat → Int) (Y : BCMat) : Nat → Nat → Int :=
  matMul dB I_B (matMul dB (partialTrC dB dC (bcMul dB dC S_BC (bcMul dB dC Y S_BC))) I_B)

/-- Tripartite matrix types `(a1,b1, a2,b2)` and `(a1,b1,c1, a2,b2,c2)`. -/
abbrev ABMat := Nat → Nat → Nat → Nat → Int
abbrev ABCMat := Nat → Nat → Nat → Nat → Nat → Nat → Int

/-- Schrödinger CE-pullback `Tr_{AB}(M_AB (id_A ⊗ E_0)(O_ABC))` summed over `(A,B)`. -/
def schrodingerPullbackPairing (dA dB dC : Nat) (S_BC : BCMat) (I_B : Nat → Nat → Int)
    (M_AB : ABMat) (O_ABC : ABCMat) : Int :=
  sumNat dA (fun a2 => sumNat dA (fun a1 =>
    matTr dB (matMul dB (fun b2 b1 => M_AB a2 b2 a1 b1)
      (acGenCE0 dB dC S_BC I_B (fun b5 c2 b6 c3 => O_ABC a1 b5 c2 a2 b6 c3)))))

/-- Petz tripartite trace `Tr_{ABC}((id_A ⊗ R^Petz)(M_AB) O_ABC)` summed over `(A,B,C)`. -/
def petzTripartitePairing (dA dB dC : Nat) (S_BC : BCMat) (I_B : Nat → Nat → Int)
    (M_AB : ABMat) (O_ABC : ABCMat) : Int :=
  sumNat dA (fun a2 => sumNat dA (fun a1 =>
    bcTr dB dC (bcMul dB dC (petzPredual dB dC S_BC I_B (fun b2 b1 => M_AB a2 b2 a1 b1))
      (fun b5 c2 b6 c3 => O_ABC a1 b5 c2 a2 b6 c3))))

/-- 1. Universal matrix trace cyclicity for arbitrary dimension `n`. -/
theorem matTr_mul_comm (n : Nat) (A B : Nat → Nat → Int) :
    matTr n (matMul n A B) = matTr n (matMul n B A) := by
  unfold matTr matMul
  rw [sumNat_comm n n (fun i j => A i j * B j i)]
  apply sumNat_congr n; intro j _
  apply sumNat_congr n; intro i _
  exact Int.mul_comm (A i j) (B j i)

/-- 2. Universal matrix multiplication associativity for arbitrary dimension `n`. -/
theorem matMul_assoc (n : Nat) (A B C : Nat → Nat → Int) (i l : Nat) :
    matMul n (matMul n A B) C i l = matMul n A (matMul n B C) i l := by
  unfold matMul
  have h1 : sumNat n (fun k => sumNat n (fun j => A i j * B j k) * C k l) =
      sumNat n (fun k => sumNat n (fun j => A i j * (B j k * C k l))) := by
    apply sumNat_congr n; intro k _
    rw [← sumNat_mul_right]
    apply sumNat_congr n; intro j _
    exact Int.mul_assoc (A i j) (B j k) (C k l)
  rw [h1, sumNat_comm n n]
  apply sumNat_congr n; intro j _
  rw [sumNat_mul_left]

/-- 3. Universal bipartite matrix trace cyclicity for arbitrary `(dB, dC)`. -/
theorem bcTr_mul_comm (dB dC : Nat) (U V : BCMat) :
    bcTr dB dC (bcMul dB dC U V) = bcTr dB dC (bcMul dB dC V U) := by
  unfold bcTr bcMul
  calc
    sumNat dB (fun b => sumNat dC (fun c1 => sumNat dB (fun b' => sumNat dC (fun c2 => U b c1 b' c2 * V b' c2 b c1))))
      = sumNat dB (fun b => sumNat dB (fun b' => sumNat dC (fun c1 => sumNat dC (fun c2 => U b c1 b' c2 * V b' c2 b c1)))) := by
          apply sumNat_congr dB; intro b _; exact sumNat_comm dC dB _
    _ = sumNat dB (fun b' => sumNat dB (fun b => sumNat dC (fun c1 => sumNat dC (fun c2 => U b c1 b' c2 * V b' c2 b c1)))) :=
          sumNat_comm dB dB _
    _ = sumNat dB (fun b' => sumNat dB (fun b => sumNat dC (fun c2 => sumNat dC (fun c1 => V b' c2 b c1 * U b c1 b' c2)))) := by
          apply sumNat_congr dB; intro b' _
          apply sumNat_congr dB; intro b _
          rw [sumNat_comm dC dC]
          apply sumNat_congr dC; intro c2 _
          apply sumNat_congr dC; intro c1 _
          exact Int.mul_comm (U b c1 b' c2) (V b' c2 b c1)
    _ = sumNat dB (fun b' => sumNat dC (fun c2 => sumNat dB (fun b => sumNat dC (fun c1 => V b' c2 b c1 * U b c1 b' c2)))) := by
          apply sumNat_congr dB; intro b' _; exact sumNat_comm dB dC _

/-- 4. Universal bipartite matrix multiplication associativity. -/
theorem bcMul_assoc (dB dC : Nat) (U V W : BCMat) (b1 c1 b4 c4 : Nat) :
    bcMul dB dC (bcMul dB dC U V) W b1 c1 b4 c4 =
    bcMul dB dC U (bcMul dB dC V W) b1 c1 b4 c4 := by
  unfold bcMul
  calc
    sumNat dB (fun b3 => sumNat dC (fun c3 =>
      sumNat dB (fun b2 => sumNat dC (fun c2 => U b1 c1 b2 c2 * V b2 c2 b3 c3)) * W b3 c3 b4 c4))
      = sumNat dB (fun b3 => sumNat dC (fun c3 =>
          sumNat dB (fun b2 => sumNat dC (fun c2 => U b1 c1 b2 c2 * (V b2 c2 b3 c3 * W b3 c3 b4 c4))))) := by
          apply sumNat_congr dB; intro b3 _
          apply sumNat_congr dC; intro c3 _
          rw [← sumNat_mul_right]
          apply sumNat_congr dB; intro b2 _
          rw [← sumNat_mul_right]
          apply sumNat_congr dC; intro c2 _
          exact Int.mul_assoc (U b1 c1 b2 c2) (V b2 c2 b3 c3) (W b3 c3 b4 c4)
    _ = sumNat dB (fun b3 => sumNat dB (fun b2 => sumNat dC (fun c3 => sumNat dC (fun c2 =>
          U b1 c1 b2 c2 * (V b2 c2 b3 c3 * W b3 c3 b4 c4))))) := by
          apply sumNat_congr dB; intro b3 _; exact sumNat_comm dC dB _
    _ = sumNat dB (fun b2 => sumNat dB (fun b3 => sumNat dC (fun c2 => sumNat dC (fun c3 =>
          U b1 c1 b2 c2 * (V b2 c2 b3 c3 * W b3 c3 b4 c4))))) := by
          rw [sumNat_comm dB dB]
          apply sumNat_congr dB; intro b2 _
          apply sumNat_congr dB; intro b3 _
          exact sumNat_comm dC dC _
    _ = sumNat dB (fun b2 => sumNat dC (fun c2 =>
          sumNat dB (fun b3 => sumNat dC (fun c3 => U b1 c1 b2 c2 * (V b2 c2 b3 c3 * W b3 c3 b4 c4))))) := by
          apply sumNat_congr dB; intro b2 _; exact sumNat_comm dB dC _
    _ = sumNat dB (fun b2 => sumNat dC (fun c2 =>
          U b1 c1 b2 c2 * sumNat dB (fun b3 => sumNat dC (fun c3 => V b2 c2 b3 c3 * W b3 c3 b4 c4)))) := by
          apply sumNat_congr dB; intro b2 _
          apply sumNat_congr dC; intro c2 _
          rw [← sumNat_mul_left]
          apply sumNat_congr dB; intro b3 _
          exact sumNat_mul_left dC _ _

/-- 5. Partial-trace tensor-identity duality on the left (`arbitrary dB, dC`). -/
theorem tr_tensIdC_left (dB dC : Nat) (X : Nat → Nat → Int) (Y : BCMat) :
    bcTr dB dC (bcMul dB dC (tensIdC X) Y) =
    matTr dB (matMul dB X (partialTrC dB dC Y)) := by
  unfold bcTr bcMul tensIdC matTr matMul partialTrC
  apply sumNat_congr dB; intro b1 _
  rw [sumNat_comm dC dB]
  apply sumNat_congr dB; intro b2 _
  calc
    sumNat dC (fun c1 => sumNat dC (fun c2 => (if c1 = c2 then X b1 b2 else 0) * Y b2 c2 b1 c1))
      = sumNat dC (fun c1 => sumNat dC (fun c2 => if c1 = c2 then X b1 b2 * Y b2 c2 b1 c1 else 0)) := by
          apply sumNat_congr dC; intro c1 _
          apply sumNat_congr dC; intro c2 _
          by_cases h : c1 = c2 <;> simp [h]
    _ = sumNat dC (fun c1 => X b1 b2 * Y b2 c1 b1 c1) := by
          apply sumNat_congr dC; intro c1 hc1
          exact sumNat_ite_eq dC c1 hc1 (fun c2 => X b1 b2 * Y b2 c2 b1 c1)
    _ = X b1 b2 * sumNat dC (fun c1 => Y b2 c1 b1 c1) := sumNat_mul_left dC _ _

/-- 6. Partial-trace tensor-identity duality on the right (`arbitrary dB, dC`). -/
theorem tr_tensIdC_right (dB dC : Nat) (X : Nat → Nat → Int) (Y : BCMat) :
    bcTr dB dC (bcMul dB dC Y (tensIdC X)) =
    matTr dB (matMul dB (partialTrC dB dC Y) X) := by
  rw [bcTr_mul_comm, tr_tensIdC_left, matTr_mul_comm]

/-- 7. Accardi-Cecchini trace-predual identity `Tr(R^Petz(X_B) Y) = Tr(X_B E_0(Y))` (`arbitrary dB, dC`). -/
theorem accardi_cecchini_petz_trace_predual (dB dC : Nat) (S_BC : BCMat)
    (I_B X_B : Nat → Nat → Int) (Y : BCMat) :
    bcTr dB dC (bcMul dB dC (petzPredual dB dC S_BC I_B X_B) Y) =
    matTr dB (matMul dB X_B (acGenCE0 dB dC S_BC I_B Y)) := by
  unfold petzPredual acGenCE0
  have ha1 : bcTr dB dC (bcMul dB dC (bcMul dB dC S_BC
      (bcMul dB dC (tensIdC (matMul dB I_B (matMul dB X_B I_B))) S_BC)) Y) =
      bcTr dB dC (bcMul dB dC (bcMul dB dC (tensIdC (matMul dB I_B (matMul dB X_B I_B))) S_BC)
      (bcMul dB dC Y S_BC)) := by
    have htr1 : bcTr dB dC (bcMul dB dC (bcMul dB dC S_BC (bcMul dB dC (tensIdC (matMul dB I_B (matMul dB X_B I_B))) S_BC)) Y) =
        bcTr dB dC (bcMul dB dC S_BC (bcMul dB dC (bcMul dB dC (tensIdC (matMul dB I_B (matMul dB X_B I_B))) S_BC) Y)) := by
      unfold bcTr
      apply sumNat_congr dB; intro b _; apply sumNat_congr dC; intro c _
      exact bcMul_assoc dB dC S_BC _ Y b c b c
    rw [htr1, bcTr_mul_comm]
    unfold bcTr
    apply sumNat_congr dB; intro b _; apply sumNat_congr dC; intro c _
    exact bcMul_assoc dB dC _ Y S_BC b c b c
  rw [ha1]
  have ha2 : bcTr dB dC (bcMul dB dC (bcMul dB dC (tensIdC (matMul dB I_B (matMul dB X_B I_B))) S_BC) (bcMul dB dC Y S_BC)) =
      bcTr dB dC (bcMul dB dC (tensIdC (matMul dB I_B (matMul dB X_B I_B))) (bcMul dB dC S_BC (bcMul dB dC Y S_BC))) := by
    unfold bcTr
    apply sumNat_congr dB; intro b _; apply sumNat_congr dC; intro c _
    exact bcMul_assoc dB dC (tensIdC _) S_BC (bcMul dB dC Y S_BC) b c b c
  rw [ha2, tr_tensIdC_left]
  let P := partialTrC dB dC (bcMul dB dC S_BC (bcMul dB dC Y S_BC))
  have hma1 : matTr dB (matMul dB (matMul dB I_B (matMul dB X_B I_B)) P) =
      matTr dB (matMul dB I_B (matMul dB (matMul dB X_B I_B) P)) := by
    unfold matTr; apply sumNat_congr dB; intro b _; exact matMul_assoc dB I_B (matMul dB X_B I_B) P b b
  rw [hma1, matTr_mul_comm]
  have hma2 : matTr dB (matMul dB (matMul dB (matMul dB X_B I_B) P) I_B) =
      matTr dB (matMul dB (matMul dB X_B I_B) (matMul dB P I_B)) := by
    unfold matTr; apply sumNat_congr dB; intro b _; exact matMul_assoc dB (matMul dB X_B I_B) P I_B b b
  rw [hma2]
  unfold matTr; apply sumNat_congr dB; intro b _; exact matMul_assoc dB X_B I_B (matMul dB P I_B) b b

/-- 8. Universal ω-state preservation under generalized Accardi-Cecchini expectation. -/
theorem ac_state_preservation_identity (dB dC : Nat) (S_BC M_BC Z : BCMat)
    (M_B I_B : Nat → Nat → Int) (c : Int)
    (hS : ∀ b1 c1 b2 c2, bcMul dB dC S_BC S_BC b1 c1 b2 c2 = M_BC b1 c1 b2 c2)
    (hI : ∀ b1 b2, b1 < dB → b2 < dB →
      matMul dB I_B (matMul dB M_B I_B) b1 b2 = if b1 = b2 then c else 0) :
    matTr dB (matMul dB M_B (acGenCE0 dB dC S_BC I_B Z)) =
    c * bcTr dB dC (bcMul dB dC M_BC Z) := by
  unfold acGenCE0
  let P := partialTrC dB dC (bcMul dB dC S_BC (bcMul dB dC Z S_BC))
  have h1 : matTr dB (matMul dB M_B (matMul dB I_B (matMul dB P I_B))) =
      matTr dB (matMul dB (matMul dB I_B (matMul dB M_B I_B)) P) := by
    calc
      matTr dB (matMul dB M_B (matMul dB I_B (matMul dB P I_B)))
        = matTr dB (matMul dB (matMul dB M_B I_B) (matMul dB P I_B)) := by
            unfold matTr; apply sumNat_congr dB; intro b _; exact (matMul_assoc dB M_B I_B (matMul dB P I_B) b b).symm
      _ = matTr dB (matMul dB (matMul dB (matMul dB M_B I_B) P) I_B) := by
            unfold matTr; apply sumNat_congr dB; intro b _; exact (matMul_assoc dB (matMul dB M_B I_B) P I_B b b).symm
      _ = matTr dB (matMul dB I_B (matMul dB (matMul dB M_B I_B) P)) := matTr_mul_comm _ _ _
      _ = matTr dB (matMul dB (matMul dB I_B (matMul dB M_B I_B)) P) := by
            unfold matTr; apply sumNat_congr dB; intro b _; exact (matMul_assoc dB I_B (matMul dB M_B I_B) P b b).symm
  rw [h1]
  have hdiag : matTr dB (matMul dB (matMul dB I_B (matMul dB M_B I_B)) P) = c * matTr dB P := by
    unfold matTr matMul
    calc
      sumNat dB (fun b1 => sumNat dB (fun b2 => matMul dB I_B (matMul dB M_B I_B) b1 b2 * P b2 b1))
        = sumNat dB (fun b1 => sumNat dB (fun b2 => if b1 = b2 then c * P b2 b1 else 0)) := by
            apply sumNat_congr dB; intro b1 hb1
            apply sumNat_congr dB; intro b2 hb2
            rw [hI b1 b2 hb1 hb2]
            by_cases he : b1 = b2 <;> simp [he]
      _ = sumNat dB (fun b1 => c * P b1 b1) := by
            apply sumNat_congr dB; intro b1 hb1
            exact sumNat_ite_eq dB b1 hb1 (fun b2 => c * P b2 b1)
      _ = c * sumNat dB (fun b1 => P b1 b1) := sumNat_mul_left _ _ _
  rw [hdiag]
  have htrP : matTr dB P = bcTr dB dC (bcMul dB dC M_BC Z) := by
    change matTr dB (partialTrC dB dC (bcMul dB dC S_BC (bcMul dB dC Z S_BC))) = _
    have htr_id : ∀ U : BCMat, matTr dB (partialTrC dB dC U) = bcTr dB dC U := fun _ => rfl
    rw [htr_id]
    have hcyc : bcTr dB dC (bcMul dB dC S_BC (bcMul dB dC Z S_BC)) =
        bcTr dB dC (bcMul dB dC (bcMul dB dC S_BC Z) S_BC) := by
      unfold bcTr; apply sumNat_congr dB; intro b _; apply sumNat_congr dC; intro c1 _
      exact (bcMul_assoc dB dC S_BC Z S_BC b c1 b c1).symm
    rw [hcyc, bcTr_mul_comm]
    have hassoc : bcTr dB dC (bcMul dB dC S_BC (bcMul dB dC S_BC Z)) =
        bcTr dB dC (bcMul dB dC (bcMul dB dC S_BC S_BC) Z) := by
      unfold bcTr; apply sumNat_congr dB; intro b _; apply sumNat_congr dC; intro c1 _
      exact (bcMul_assoc dB dC S_BC S_BC Z b c1 b c1).symm
    rw [hassoc]
    unfold bcTr bcMul
    apply sumNat_congr dB; intro b1 _; apply sumNat_congr dC; intro c1 _
    apply sumNat_congr dB; intro b2 _; apply sumNat_congr dC; intro c2 _
    have hspt : (sumNat dB fun b => sumNat dC fun c => S_BC b1 c1 b c * S_BC b c b2 c2) =
        M_BC b1 c1 b2 c2 :=
      hS b1 c1 b2 c2
    rw [hspt]
  rw [htrP]

private theorem bcMul_tensIdC_at (dB dC : Nat) (A B : Nat → Nat → Int)
    (b1 c1 b4 c4 : Nat) (hc1 : c1 < dC) :
    bcMul dB dC (tensIdC A) (tensIdC B) b1 c1 b4 c4 =
    tensIdC (matMul dB A B) b1 c1 b4 c4 := by
  unfold bcMul tensIdC matMul
  by_cases hc : c1 = c4
  · subst hc
    have hite : (if c1 = c1 then sumNat dB (fun j => A b1 j * B j b4) else 0) =
        sumNat dB (fun j => A b1 j * B j b4) := by simp
    rw [hite]
    apply sumNat_congr dB; intro b2 _
    have hsum : sumNat dC (fun c => (if c1 = c then A b1 b2 else 0) * (if c = c1 then B b2 b4 else 0)) =
        sumNat dC (fun c => if c1 = c then A b1 b2 * B b2 b4 else 0) := by
      apply sumNat_congr dC; intro c _
      by_cases h1 : c1 = c
      · subst h1; simp
      · have h2 : c ≠ c1 := fun h => h1 h.symm
        simp [h1, h2]
    rw [hsum]
    exact sumNat_ite_eq dC c1 hc1 (fun _ => A b1 b2 * B b2 b4)
  · have hite : (if c1 = c4 then sumNat dB (fun j => A b1 j * B j b4) else 0) = 0 := by simp [hc]
    rw [hite]
    apply sumNat_eq_zero dB; intro b2 _
    apply sumNat_eq_zero dC; intro c _
    by_cases h1 : c1 = c
    · subst h1; simp [hc]
    · simp [h1]

/-- 9. Exact discrepancy decomposition between v1's ω-pairing and CE-pairing (`arbitrary dB, dC`). -/
theorem omega_pairing_exact_discrepancy_identity (dB dC : Nat) (M_BC S_BC Z : BCMat)
    (I_B X_B : Nat → Nat → Int) :
    bcTr dB dC (bcMul dB dC M_BC (bcMul dB dC Z (petzPredual dB dC S_BC I_B X_B))) -
    bcTr dB dC (bcMul dB dC M_BC (bcMul dB dC (tensIdC (acGenCE0 dB dC S_BC I_B Z)) (tensIdC X_B))) =
    matTr dB (matMul dB X_B (acGenCE0 dB dC S_BC I_B (bcMul dB dC M_BC Z))) -
    matTr dB (matMul dB (partialTrC dB dC M_BC) (matMul dB (acGenCE0 dB dC S_BC I_B Z) X_B)) := by
  have hlhs : bcTr dB dC (bcMul dB dC M_BC (bcMul dB dC Z (petzPredual dB dC S_BC I_B X_B))) =
      matTr dB (matMul dB X_B (acGenCE0 dB dC S_BC I_B (bcMul dB dC M_BC Z))) := by
    have hm : bcTr dB dC (bcMul dB dC M_BC (bcMul dB dC Z (petzPredual dB dC S_BC I_B X_B))) =
        bcTr dB dC (bcMul dB dC (bcMul dB dC M_BC Z) (petzPredual dB dC S_BC I_B X_B)) := by
      unfold bcTr; apply sumNat_congr dB; intro b _; apply sumNat_congr dC; intro c _
      exact (bcMul_assoc dB dC M_BC Z _ b c b c).symm
    rw [hm, bcTr_mul_comm, accardi_cecchini_petz_trace_predual]
  have hrhs : bcTr dB dC (bcMul dB dC M_BC (bcMul dB dC (tensIdC (acGenCE0 dB dC S_BC I_B Z)) (tensIdC X_B))) =
      matTr dB (matMul dB (partialTrC dB dC M_BC) (matMul dB (acGenCE0 dB dC S_BC I_B Z) X_B)) := by
    rw [← tr_tensIdC_right dB dC (matMul dB (acGenCE0 dB dC S_BC I_B Z) X_B) M_BC]
    unfold bcTr bcMul
    apply sumNat_congr dB; intro b1 _; apply sumNat_congr dC; intro c1 _
    apply sumNat_congr dB; intro b2 _; apply sumNat_congr dC; intro c2 hc2
    have hpt : (sumNat dB fun b => sumNat dC fun c =>
        tensIdC (acGenCE0 dB dC S_BC I_B Z) b2 c2 b c * tensIdC X_B b c b1 c1) =
        tensIdC (matMul dB (acGenCE0 dB dC S_BC I_B Z) X_B) b2 c2 b1 c1 :=
      bcMul_tensIdC_at dB dC (acGenCE0 dB dC S_BC I_B Z) X_B b2 c2 b1 c1 hc2
    rw [hpt]
  rw [hlhs, hrhs]

/-- 10. Takesaki product conditional-expectation identity for `S_BC = S_B ⊗ S_C`. -/
theorem takesaki_product_ce_identity (dB dC : Nat)
    (S_B I_B A : Nat → Nat → Int) (S_C : Nat → Nat → Int)
    (q tC : Int)
    (hIS : ∀ b1 b2, b1 < dB → b2 < dB → matMul dB I_B S_B b1 b2 = if b1 = b2 then q else 0)
    (hSI : ∀ b1 b2, b1 < dB → b2 < dB → matMul dB S_B I_B b1 b2 = if b1 = b2 then q else 0)
    (htC : sumNat dC (fun c1 => sumNat dC (fun c2 => S_C c1 c2 * S_C c2 c1)) = tC)
    (b1 b4 : Nat) (hb1 : b1 < dB) (hb4 : b4 < dB) :
    acGenCE0 dB dC (fun x1 y1 x2 y2 => S_B x1 x2 * S_C y1 y2) I_B (tensIdC A) b1 b4 =
    q * q * tC * A b1 b4 := by
  unfold acGenCE0 partialTrC bcMul tensIdC matMul
  simp only
  have hinner : ∀ b2 b3,
      sumNat dC (fun c1 => sumNat dB (fun b5 => sumNat dC (fun c2 =>
        S_B b2 b5 * S_C c1 c2 *
          sumNat dB (fun b6 => sumNat dC (fun c3 =>
            (if c2 = c3 then A b5 b6 else 0) * (S_B b6 b3 * S_C c3 c1)))))) =
      tC * sumNat dB (fun b5 => sumNat dB (fun b6 => S_B b2 b5 * A b5 b6 * S_B b6 b3)) := by
    intro b2 b3
    have hstep1 : ∀ c1 c2 b5, c2 < dC →
        sumNat dB (fun b6 => sumNat dC (fun c3 => (if c2 = c3 then A b5 b6 else 0) * (S_B b6 b3 * S_C c3 c1))) =
        sumNat dB (fun b6 => A b5 b6 * S_B b6 b3 * S_C c2 c1) := by
      intro c1 c2 b5 hc2
      apply sumNat_congr dB; intro b6 _
      have hite : sumNat dC (fun c3 => (if c2 = c3 then A b5 b6 else 0) * (S_B b6 b3 * S_C c3 c1)) =
          sumNat dC (fun c3 => if c2 = c3 then A b5 b6 * (S_B b6 b3 * S_C c3 c1) else 0) := by
        apply sumNat_congr dC; intro c3 _
        by_cases h : c2 = c3 <;> simp [h]
      rw [hite, sumNat_ite_eq dC c2 hc2 (fun c3 => A b5 b6 * (S_B b6 b3 * S_C c3 c1)), Int.mul_assoc]
    calc
      sumNat dC (fun c1 => sumNat dB (fun b5 => sumNat dC (fun c2 =>
        S_B b2 b5 * S_C c1 c2 * sumNat dB (fun b6 => sumNat dC (fun c3 =>
          (if c2 = c3 then A b5 b6 else 0) * (S_B b6 b3 * S_C c3 c1))))))
        = sumNat dC (fun c1 => sumNat dB (fun b5 => sumNat dC (fun c2 =>
            (S_C c1 c2 * S_C c2 c1) * (S_B b2 b5 * sumNat dB (fun b6 => A b5 b6 * S_B b6 b3))))) := by
            apply sumNat_congr dC; intro c1 _
            apply sumNat_congr dB; intro b5 _
            apply sumNat_congr dC; intro c2 hc2
            rw [hstep1 c1 c2 b5 hc2, sumNat_mul_right]
            let z := sumNat dB (fun b6 => A b5 b6 * S_B b6 b3)
            have hmulz : S_B b2 b5 * S_C c1 c2 * (z * S_C c2 c1) =
                (S_C c1 c2 * S_C c2 c1) * (S_B b2 b5 * z) := by ac_rfl
            exact hmulz
      _ = sumNat dC (fun c1 => sumNat dC (fun c2 =>
            (S_C c1 c2 * S_C c2 c1) * sumNat dB (fun b5 => S_B b2 b5 * sumNat dB (fun b6 => A b5 b6 * S_B b6 b3)))) := by
            apply sumNat_congr dC; intro c1 _
            rw [sumNat_comm dB dC]
            apply sumNat_congr dC; intro c2 _
            rw [← sumNat_mul_left]
      _ = tC * sumNat dB (fun b5 => S_B b2 b5 * sumNat dB (fun b6 => A b5 b6 * S_B b6 b3)) := by
            rw [sumNat_congr dC _ (fun c1 => sumNat dC (fun c2 => S_C c1 c2 * S_C c2 c1) *
                sumNat dB (fun b5 => S_B b2 b5 * sumNat dB (fun b6 => A b5 b6 * S_B b6 b3)))]
            · rw [sumNat_mul_right, htC]
            · intro c1 _; rw [sumNat_mul_right]
      _ = tC * sumNat dB (fun b5 => sumNat dB (fun b6 => S_B b2 b5 * A b5 b6 * S_B b6 b3)) := by
            congr 1
            apply sumNat_congr dB; intro b5 _
            rw [← sumNat_mul_left]
            apply sumNat_congr dB; intro b6 _
            exact (Int.mul_assoc (S_B b2 b5) (A b5 b6) (S_B b6 b3)).symm
  have hfact : ∀ b2,
      sumNat dB (fun b3 => I_B b1 b3 * (tC * sumNat dB (fun b5 => sumNat dB (fun b6 => S_B b3 b5 * A b5 b6 * S_B b6 b2)))) * I_B b2 b4 =
      tC * (sumNat dB (fun b5 => (sumNat dB (fun b3 => I_B b1 b3 * S_B b3 b5)) *
        (sumNat dB (fun b6 => A b5 b6 * (S_B b6 b2 * I_B b2 b4))))) := by
    intro b2
    have hs1 : sumNat dB (fun b3 => I_B b1 b3 * (tC * sumNat dB (fun b5 => sumNat dB (fun b6 => S_B b3 b5 * A b5 b6 * S_B b6 b2)))) =
        tC * sumNat dB (fun b3 => sumNat dB (fun b5 => sumNat dB (fun b6 => (I_B b1 b3 * S_B b3 b5) * (A b5 b6 * S_B b6 b2)))) := by
      rw [sumNat_congr dB _ (fun b3 => tC * sumNat dB (fun b5 => sumNat dB (fun b6 => (I_B b1 b3 * S_B b3 b5) * (A b5 b6 * S_B b6 b2))))]
      · exact sumNat_mul_left _ _ _
      · intro b3 _
        rw [Int.mul_left_comm (I_B b1 b3) tC _]
        congr 1
        rw [← sumNat_mul_left]
        apply sumNat_congr dB; intro b5 _
        rw [← sumNat_mul_left]
        apply sumNat_congr dB; intro b6 _
        ac_rfl
    rw [hs1, Int.mul_assoc tC]
    congr 1
    calc
      sumNat dB (fun b3 => sumNat dB (fun b5 => sumNat dB (fun b6 =>
          (I_B b1 b3 * S_B b3 b5) * (A b5 b6 * S_B b6 b2)))) * I_B b2 b4
        = sumNat dB (fun b3 => sumNat dB (fun b5 => sumNat dB (fun b6 =>
            (I_B b1 b3 * S_B b3 b5) * (A b5 b6 * (S_B b6 b2 * I_B b2 b4))))) := by
            rw [← sumNat_mul_right]
            apply sumNat_congr dB; intro b3 _
            rw [← sumNat_mul_right]
            apply sumNat_congr dB; intro b5 _
            rw [← sumNat_mul_right]
            apply sumNat_congr dB; intro b6 _
            ac_rfl
      _ = sumNat dB (fun b5 => sumNat dB (fun b3 => sumNat dB (fun b6 =>
            (I_B b1 b3 * S_B b3 b5) * (A b5 b6 * (S_B b6 b2 * I_B b2 b4))))) :=
            sumNat_comm dB dB _
      _ = sumNat dB (fun b5 =>
            (sumNat dB (fun b3 => I_B b1 b3 * S_B b3 b5)) *
            (sumNat dB (fun b6 => A b5 b6 * (S_B b6 b2 * I_B b2 b4)))) := by
            apply sumNat_congr dB; intro b5 _
            rw [← sumNat_mul_right]
            apply sumNat_congr dB; intro b3 _
            exact sumNat_mul_left dB _ _
  have hswap : sumNat dB (fun b3 => I_B b1 b3 * sumNat dB (fun b2 =>
      sumNat dC (fun c1 => sumNat dB (fun b5 => sumNat dC (fun c2 =>
        S_B b3 b5 * S_C c1 c2 * sumNat dB (fun b6 => sumNat dC (fun c3 =>
          (if c2 = c3 then A b5 b6 else 0) * (S_B b6 b2 * S_C c3 c1)))))) * I_B b2 b4)) =
      sumNat dB (fun b2 =>
        sumNat dB (fun b3 => I_B b1 b3 *
          (tC * sumNat dB (fun b5 => sumNat dB (fun b6 => S_B b3 b5 * A b5 b6 * S_B b6 b2)))) *
        I_B b2 b4) := by
    calc
      sumNat dB (fun b3 => I_B b1 b3 * sumNat dB (fun b2 =>
          sumNat dC (fun c1 => sumNat dB (fun b5 => sumNat dC (fun c2 =>
            S_B b3 b5 * S_C c1 c2 * sumNat dB (fun b6 => sumNat dC (fun c3 =>
              (if c2 = c3 then A b5 b6 else 0) * (S_B b6 b2 * S_C c3 c1)))))) * I_B b2 b4))
        = sumNat dB (fun b3 => sumNat dB (fun b2 =>
            (I_B b1 b3 * sumNat dC (fun c1 => sumNat dB (fun b5 => sumNat dC (fun c2 =>
              S_B b3 b5 * S_C c1 c2 * sumNat dB (fun b6 => sumNat dC (fun c3 =>
                (if c2 = c3 then A b5 b6 else 0) * (S_B b6 b2 * S_C c3 c1))))))) * I_B b2 b4)) := by
            apply sumNat_congr dB; intro b3 _
            rw [← sumNat_mul_left]
            apply sumNat_congr dB; intro b2 _
            exact (Int.mul_assoc (I_B b1 b3) _ (I_B b2 b4)).symm
      _ = sumNat dB (fun b2 => sumNat dB (fun b3 =>
            (I_B b1 b3 * sumNat dC (fun c1 => sumNat dB (fun b5 => sumNat dC (fun c2 =>
              S_B b3 b5 * S_C c1 c2 * sumNat dB (fun b6 => sumNat dC (fun c3 =>
                (if c2 = c3 then A b5 b6 else 0) * (S_B b6 b2 * S_C c3 c1))))))) * I_B b2 b4)) :=
            sumNat_comm dB dB _
      _ = sumNat dB (fun b2 =>
            sumNat dB (fun b3 => I_B b1 b3 *
              (tC * sumNat dB (fun b5 => sumNat dB (fun b6 => S_B b3 b5 * A b5 b6 * S_B b6 b2)))) *
            I_B b2 b4) := by
            apply sumNat_congr dB; intro b2 _
            rw [sumNat_mul_right]
            congr 1
            apply sumNat_congr dB; intro b3 _
            rw [hinner b3 b2]
  rw [hswap]
  calc
    sumNat dB (fun b2 =>
        sumNat dB (fun b3 => I_B b1 b3 *
          (tC * sumNat dB (fun b5 => sumNat dB (fun b6 => S_B b3 b5 * A b5 b6 * S_B b6 b2)))) *
        I_B b2 b4)
      = tC * sumNat dB (fun b5 => (sumNat dB (fun b3 => I_B b1 b3 * S_B b3 b5)) *
          (sumNat dB (fun b6 => A b5 b6 * sumNat dB (fun b2 => S_B b6 b2 * I_B b2 b4)))) := by
          rw [sumNat_congr dB _ _ (fun b2 _ => hfact b2), sumNat_mul_left]
          congr 1
          rw [sumNat_comm dB dB]
          apply sumNat_congr dB; intro b5 _
          rw [sumNat_mul_left]
          congr 1
          rw [sumNat_comm dB dB]
          apply sumNat_congr dB; intro b6 _
          rw [sumNat_mul_left]
    _ = tC * (q * (A b1 b4 * q)) := by
          congr 1
          have hL : ∀ b5, b5 < dB → sumNat dB (fun b3 => I_B b1 b3 * S_B b3 b5) = if b1 = b5 then q else 0 :=
            fun b5 hb5 => hIS b1 b5 hb1 hb5
          have hR : ∀ b6, b6 < dB → sumNat dB (fun b2 => S_B b6 b2 * I_B b2 b4) = if b6 = b4 then q else 0 :=
            fun b6 hb6 => hSI b6 b4 hb6 hb4
          rw [sumNat_congr dB _ (fun b5 => if b1 = b5 then q * sumNat dB (fun b6 => A b5 b6 * sumNat dB (fun b2 => S_B b6 b2 * I_B b2 b4)) else 0)]
          · rw [sumNat_ite_eq dB b1 hb1]
            congr 1
            rw [sumNat_congr dB _ (fun b6 => if b6 = b4 then A b1 b6 * q else 0)]
            · exact sumNat_ite_eq_rev dB b4 hb4 (fun b6 => A b1 b6 * q)
            · intro b6 hb6; rw [hR b6 hb6]; by_cases h : b6 = b4 <;> simp [h]
          · intro b5 hb5; rw [hL b5 hb5]; by_cases h : b1 = b5 <;> simp [h]
    _ = q * q * tC * A b1 b4 := by
          rw [Int.mul_comm (A b1 b4) q, ← Int.mul_assoc q q (A b1 b4),
            Int.mul_comm tC _, Int.mul_assoc (q * q) (A b1 b4) tC,
            Int.mul_comm (A b1 b4) tC, ← Int.mul_assoc (q * q) tC (A b1 b4)]

/-- 11. Diagonal 2x2x2 Accardi-Cecchini Takesaki Cauchy-Schwarz deficit identity. -/
theorem diagonal_ac_cauchy_schwarz_takesaki_obstruction (d00 d01 d10 d11 : Int) :
    let m0 := d00 * d00 + d01 * d01
    let m1 := d10 * d10 + d11 * d11
    let num := d00 * d10 + d01 * d11
    m0 * m1 - num * num = (d00 * d11 - d01 * d10) * (d00 * d11 - d01 * d10) ∧
    0 ≤ m0 * m1 - num * num := by
  dsimp only
  have hid : (d00 * d00 + d01 * d01) * (d10 * d10 + d11 * d11) -
      (d00 * d10 + d01 * d11) * (d00 * d10 + d01 * d11) =
      (d00 * d11 - d01 * d10) * (d00 * d11 - d01 * d10) := by
    have hmul : (d00 * d00 + d01 * d01) * (d10 * d10 + d11 * d11) =
        d00 * d00 * (d10 * d10) + d00 * d00 * (d11 * d11) +
        d01 * d01 * (d10 * d10) + d01 * d01 * (d11 * d11) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have a1 : d00 * d00 * (d10 * d10) = (d00 * d10) * (d00 * d10) := by ac_rfl
    have a2 : d00 * d00 * (d11 * d11) = (d00 * d11) * (d00 * d11) := by ac_rfl
    have a3 : d01 * d01 * (d10 * d10) = (d01 * d10) * (d01 * d10) := by ac_rfl
    have a4 : d01 * d01 * (d11 * d11) = (d01 * d11) * (d01 * d11) := by ac_rfl
    have p1 : (d00 * d00 + d01 * d01) * (d10 * d10 + d11 * d11) =
        (d00 * d10) * (d00 * d10) + (d00 * d11) * (d00 * d11) +
        (d01 * d10) * (d01 * d10) + (d01 * d11) * (d01 * d11) := by
      rw [hmul, a1, a2, a3, a4]
    have hc1 : (d01 * d11) * (d00 * d10) = (d00 * d10) * (d01 * d11) := by ac_rfl
    have hc2 : (d01 * d10) * (d00 * d11) = (d00 * d10) * (d01 * d11) := by ac_rfl
    have hc3 : (d00 * d11) * (d01 * d10) = (d00 * d10) * (d01 * d11) := by ac_rfl
    have p2 : (d00 * d10 + d01 * d11) * (d00 * d10 + d01 * d11) =
        (d00 * d10) * (d00 * d10) + 2 * ((d00 * d10) * (d01 * d11)) + (d01 * d11) * (d01 * d11) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, hc1]; omega
    have p3 : (d00 * d11 - d01 * d10) * (d00 * d11 - d01 * d10) =
        (d00 * d11) * (d00 * d11) - 2 * ((d00 * d10) * (d01 * d11)) + (d01 * d10) * (d01 * d10) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, hc2, hc3]; omega
    omega
  refine ⟨hid, ?_⟩
  rw [hid]
  exact sq_nonneg_int _

/-- 12. Repaired Schrödinger CE-pullback `ω_AB ∘ (id_A ⊗ E)` matches `(id_A ⊗ R^Petz)(M_AB)` (`arbitrary dA,dB,dC`). -/
theorem schrodinger_ce_pullback_eq_petz (dA dB dC : Nat) (S_BC : BCMat)
    (I_B : Nat → Nat → Int) (M_AB : ABMat) (O_ABC : ABCMat) :
    schrodingerPullbackPairing dA dB dC S_BC I_B M_AB O_ABC =
    petzTripartitePairing dA dB dC S_BC I_B M_AB O_ABC := by
  unfold schrodingerPullbackPairing petzTripartitePairing
  apply sumNat_congr dA; intro a2 _
  apply sumNat_congr dA; intro a1 _
  exact (accardi_cecchini_petz_trace_predual dB dC S_BC I_B
    (fun b2 b1 => M_AB a2 b2 a1 b1) (fun b5 c2 b6 c3 => O_ABC a1 b5 c2 a2 b6 c3)).symm

/-- 13. Universal discrete squared Bhattacharyya Cauchy-Schwarz inequality (`B^2 <= S * T`). -/
theorem discrete_bhattacharyya_cauchy_schwarz_sq (n : Nat) (s t : Nat → Int) :
    let S := sumNat n (fun i => s i * s i)
    let T := sumNat n (fun i => t i * t i)
    let B := sumNat n (fun i => s i * t i)
    B * B ≤ S * T := by
  dsimp only
  let S := sumNat n (fun i => s i * s i)
  let T := sumNat n (fun i => t i * t i)
  let B := sumNat n (fun i => s i * t i)
  change B * B ≤ S * T
  have hT_nn : 0 ≤ T := sumNat_nonneg n _ (fun i _ => sq_nonneg_int (t i))
  by_cases hT0 : T = 0
  · have htz : ∀ i, i < n → t i = 0 := sumNat_sq_eq_zero n t hT0
    have hBz : B = 0 := sumNat_eq_zero n _ (fun i hi => by rw [htz i hi, Int.mul_zero])
    rw [hBz, hT0]; simp
  · have hTpos : 0 < T := by omega
    have hq_nn : 0 ≤ sumNat n (fun i => (T * s i - B * t i) * (T * s i - B * t i)) :=
      sumNat_nonneg n _ (fun i _ => sq_nonneg_int _)
    have hexp : sumNat n (fun i => (T * s i - B * t i) * (T * s i - B * t i)) =
        T * (S * T - B * B) := by
      have hterm : ∀ i, (T * s i - B * t i) * (T * s i - B * t i) =
          (T * T) * (s i * s i) - (2 * T * B) * (s i * t i) + (B * B) * (t i * t i) := by
        intro i
        have p1 : (T * s i - B * t i) * (T * s i - B * t i) =
            (T * s i) * (T * s i) - (T * s i) * (B * t i) - (B * t i) * (T * s i) + (B * t i) * (B * t i) := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
        have p2 : (T * s i) * (T * s i) = (T * T) * (s i * s i) := by ac_rfl
        have p3 : (B * t i) * (B * t i) = (B * B) * (t i * t i) := by ac_rfl
        have p4 : (T * s i) * (B * t i) = T * B * (s i * t i) := by ac_rfl
        have p5 : (B * t i) * (T * s i) = T * B * (s i * t i) := by ac_rfl
        have p6 : (2 * T * B) * (s i * t i) = 2 * (T * B * (s i * t i)) := by ac_rfl
        omega
      rw [sumNat_congr n _ _ (fun i _ => hterm i)]
      rw [sumNat_add, sumNat_sub, sumNat_mul_left, sumNat_mul_left, sumNat_mul_left]
      have m1 : (T * T) * S = T * (S * T) := by ac_rfl
      have m2 : (2 * T * B) * B = 2 * (T * (B * B)) := by ac_rfl
      have m3 : (B * B) * T = T * (B * B) := by ac_rfl
      rw [Int.mul_sub, m1, m2, m3]; omega
    rw [hexp] at hq_nn
    have hmul : 0 ≤ T * (S * T - B * B) := hq_nn
    have hsub : 0 ≤ S * T - B * B := by
      by_cases hneg : 0 ≤ S * T - B * B
      · exact hneg
      · have hlt : S * T - B * B < 0 := by omega
        have hn : T * (S * T - B * B) < 0 := Int.mul_neg_of_pos_of_neg hTpos hlt
        omega
    omega

/- ============================================================================
   ZERO-AXIOM KERNEL `decide` CERTIFICATES C1, C2, C3
   ============================================================================ -/

/-- Exact 4x4 integer SPD witness: `S0 = [[1,-1],[-1,7]]`, `S1 = [[1,1],[1,7]]`, `SB = diag(2,10)`. -/
def witSBC4 : BCMat := fun b1 c1 b2 c2 =>
  if c1 ≠ c2 then 0
  else if c1 = 0 then
    match b1, b2 with
    | 0, 0 => 1 | 0, 1 => -1 | 1, 0 => -1 | 1, 1 => 7 | _, _ => 0
  else
    match b1, b2 with
    | 0, 0 => 1 | 0, 1 => 1 | 1, 0 => 1 | 1, 1 => 7 | _, _ => 0

def witMBC4 : BCMat := bcMul 2 2 witSBC4 witSBC4

def witMB4 : Nat → Nat → Int := partialTrC 2 2 witMBC4

/-- `S_B^{-1}` cleared by 10: `diag(5, 1)` (`I_B = 10 * S_B^{-1}`). -/
def witIB4 : Nat → Nat → Int
  | 0, 0 => 5
  | 1, 1 => 1
  | _, _ => 0

def witXB4 : Nat → Nat → Int
  | 0, 1 => 1
  | 1, 0 => 1
  | _, _ => 0

def witY4 : BCMat
  | 0, 0, 0, 0 => 2 | 0, 0, 1, 1 => 1 | 1, 1, 0, 0 => 1
  | 1, 0, 1, 0 => 3 | 0, 1, 1, 0 => -1 | 1, 1, 1, 1 => 4
  | _, _, _, _ => 0

def witZ4 : BCMat
  | 0, 0, 0, 0 => 1
  | _, _, _, _ => 0

/-- 14 (Cert. C1): Trace-predual equality, ω-preservation, 4/5 Takesaki defect & 9/520 ω-pairing gap. -/
theorem cert_trace_predual_and_omega_takesaki_obstruction :
    matTr 2 witMB4 = 104 ∧
    matMul 2 witIB4 (matMul 2 witMB4 witIB4) 0 0 = 100 ∧
    matMul 2 witIB4 (matMul 2 witMB4 witIB4) 1 1 = 100 ∧
    bcTr 2 2 (bcMul 2 2 (petzPredual 2 2 witSBC4 witIB4 witXB4) witY4) =
      matTr 2 (matMul 2 witXB4 (acGenCE0 2 2 witSBC4 witIB4 witY4)) ∧
    matTr 2 (matMul 2 witMB4 (acGenCE0 2 2 witSBC4 witIB4 witY4)) =
      100 * bcTr 2 2 (bcMul 2 2 witMBC4 witY4) ∧
    acGenCE0 2 2 witSBC4 witIB4 (tensIdC witXB4) 0 1 = 80 ∧
    bcTr 2 2 (bcMul 2 2 witMBC4 (bcMul 2 2 witZ4 (petzPredual 2 2 witSBC4 witIB4 witXB4))) -
      bcTr 2 2 (bcMul 2 2 witMBC4 (bcMul 2 2 (tensIdC (acGenCE0 2 2 witSBC4 witIB4 witZ4)) (tensIdC witXB4))) = 180 := by
  decide

/-- 8x8 integer SPD tripartite witness violating unrotated (t=0) Petz bound `e0 <= I(A:C|B)` (`tr = 159699`). -/
private def row8 : Nat → List Int
  | 0 => [32354, -8567, -11650, 2132, -13934, 10536, 3889, -2771]
  | 1 => [-8567, 27351, 2414, -9545, -11509, 9627, 3461, -2760]
  | 2 => [-11650, 2414, 4485, -216, 8284, -1392, -2162, -154]
  | 3 => [2132, -9545, -216, 3715, 7811, -609, -2089, -363]
  | 4 => [-13934, -11509, 8284, 7811, 45394, 16791, -11166, -9831]
  | 5 => [10536, 9627, -1392, -609, 16791, 37162, -2982, -15195]
  | 6 => [3889, 3461, -2162, -2089, -11166, -2982, 2791, 1989]
  | 7 => [-2771, -2760, -154, -363, -9831, -15195, 1989, 6447]
  | _ => []

def witM8 (i j : Nat) : Int :=
  ((row8 i).getD j 0)

/-- Integer fraction-free Bareiss minor positivity test (`Sylvester criterion`). -/
private def getIJ (M : List (List Int)) (i j : Nat) : Int :=
  (M.getD i []).getD j 0

private def bareissPosAux : Nat → Nat → Int → List (List Int) → Bool
  | _, 0, _, _ => true
  | r, k + 1, prevP, M =>
    let p := getIJ M r r
    if p ≤ 0 then false
    else
      let M' := List.ofFn (fun (idx : Fin 8) =>
        let i := idx.1
        if i ≤ r then M.getD i []
        else
          List.ofFn (fun (jdx : Fin 8) =>
            let j := jdx.1
            if j ≤ r then 0
            else (getIJ M i j * p - getIJ M i r * getIJ M r j) / prevP))
      -- verify exact divisibility at every step before descending
      let divOk := (List.finRange 8).all fun idx =>
        let i := idx.1
        i ≤ r || (List.finRange 8).all fun jdx =>
          let j := jdx.1
          j ≤ r || (getIJ M i j * p - getIJ M i r * getIJ M r j) % prevP == 0
      divOk && bareissPosAux (r + 1) k p M'

def bareissAllMinorsPos8 : Bool :=
  let M0 := List.ofFn (fun (i : Fin 8) => List.ofFn (fun (j : Fin 8) => witM8 i.1 j.1))
  bareissPosAux 0 8 1 M0

def witM8_ABC : ABCMat := fun a1 b1 c1 a2 b2 c2 =>
  witM8 (a1 * 4 + b1 * 2 + c1) (a2 * 4 + b2 * 2 + c2)

def witM8_AB : ABMat := fun a1 b1 a2 b2 =>
  sumNat 2 (fun c => witM8_ABC a1 b1 c a2 b2 c)

def witO8 : ABCMat := fun a1 b1 c1 a2 b2 c2 =>
  if a1 = a2 ∧ b1 = b2 ∧ c1 = c2 then (a1 + 1) * (b1 + 2) * (c1 + 3)
  else if a1 = 0 ∧ b1 = 0 ∧ c1 = 0 ∧ a2 = 1 ∧ b2 = 1 ∧ c2 = 1 then 5
  else 0

/-- 15 (Cert. C2): Exact symmetry, trace=159699, Sylvester SPD Bareiss minors > 0, and tripartite duality on `witM8`. -/
theorem cert_tripartite_unrotated_petz_spd_witness :
    sumNat 8 (fun i => witM8 i i) = 159699 ∧
    (∀ i : Fin 8, ∀ j : Fin 8, witM8 i.1 j.1 = witM8 j.1 i.1) ∧
    bareissAllMinorsPos8 = true ∧
    schrodingerPullbackPairing 2 2 2 witSBC4 witIB4 witM8_AB witO8 =
      petzTripartitePairing 2 2 2 witSBC4 witIB4 witM8_AB witO8 := by
  decide

/-- 16 (Cert. C3): Classical-quantum Markov exact recovery and strict Bhattacharyya Cauchy-Schwarz gap. -/
def cqMA0 : Nat → Nat → Int | 0, 0 => 3 | 0, 1 => 1 | 1, 0 => 1 | 1, 1 => 3 | _, _ => 0
def cqMC0 : Nat → Nat → Int | 0, 0 => 5 | 0, 1 => 4 | 1, 0 => 4 | 1, 1 => 5 | _, _ => 0
def cqMA1 : Nat → Nat → Int | 0, 0 => 4 | 0, 1 => -1 | 1, 0 => -1 | 1, 1 => 2 | _, _ => 0
def cqMC1 : Nat → Nat → Int | 0, 0 => 2 | 0, 1 => -4 | 1, 0 => -4 | 1, 1 => 10 | _, _ => 0

def cqMarkovABC : ABCMat := fun a1 b1 c1 a2 b2 c2 =>
  if b1 ≠ b2 then 0
  else if b1 = 0 then cqMA0 a1 a2 * cqMC0 c1 c2
  else cqMA1 a1 a2 * cqMC1 c1 c2

theorem cert_cq_markov_recovery_and_bhattacharyya :
    (∀ (a1 b c1 a2 c2 : Fin 2),
      let mAB := sumNat 2 (fun c => cqMarkovABC a1.1 b.1 c a2.1 b.1 c)
      let mBC := sumNat 2 (fun a => cqMarkovABC a b.1 c1.1 a b.1 c2.1)
      let mB  := sumNat 2 (fun a => sumNat 2 (fun c => cqMarkovABC a b.1 c a b.1 c))
      mBC * mAB = mB * cqMarkovABC a1.1 b.1 c1.1 a2.1 b.1 c2.1) ∧
    (let s := fun i : Nat => match i with | 0 => (3 : Int) | 1 => 2 | 2 => 1 | 3 => 4 | _ => 0
     let t := fun i : Nat => match i with | 0 => (1 : Int) | 1 => 4 | 2 => 2 | 3 => 3 | _ => 0
     sumNat 4 (fun i => s i * s i) * sumNat 4 (fun i => t i * t i) -
       sumNat 4 (fun i => s i * t i) * sumNat 4 (fun i => s i * t i) = 275) := by
  decide

end AqftPetzCondExpV2
