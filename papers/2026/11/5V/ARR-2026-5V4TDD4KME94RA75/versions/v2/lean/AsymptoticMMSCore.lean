/-
  ARR-2026-5V4TDD4KME94RA75 v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Abel Summation by Parts, Arbitrary-n Pigeonhole MMS Upper Bound (n * min <= sum),
  Cleared-Denominator (1 - eps)-MMS Monotonicity & Bonus-Item Preservation, and Checkpoint Rounding.
-/

namespace AsymptoticMMSCore

/-! ## Section 1: Exact Finite Sums and Universal Abel Summation by Parts -/

def sumFin : {n : Nat} → (Fin n → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

/-- Prefix sum P(k) = sum_{j < k} a(j) on Fin (n + 1). -/
def prefSum {n : Nat} (a : Fin n → Int) : (k : Nat) → Int
  | 0 => 0
  | k + 1 =>
    if hk : k < n then prefSum a k + a ⟨k, hk⟩ else prefSum a k

theorem prefSum_step {n : Nat} (a : Fin n → Int) (i : Fin n) :
    prefSum a (i.val + 1) - prefSum a i.val = a i := by
  have h1 : prefSum a (i.val + 1) = prefSum a i.val + a i := by
    change (if hk : i.val < n then prefSum a i.val + a ⟨i.val, hk⟩ else prefSum a i.val) = _
    simp only [i.isLt, ↓reduceDIte]
  omega

/-- Theorem 1 (Universal Abel Summation by Parts over Arbitrary Dimension n):
    For EVERY n in Nat and ANY sequences a : Fin n -> Int, b : Fin (n + 1) -> Int:
      sum_{i < n} a_i * b_i + sum_{i < n} P(i+1) * (b_{i+1} - b_i) = P(n) * b_n,
    where P(k) = sum_{j < k} a_j! -/
theorem abel_summation_by_parts :
    ∀ (n : Nat) (a : Fin n → Int) (b : Fin (n + 1) → Int),
      sumFin (fun i : Fin n => a i * b i.castSucc) +
      sumFin (fun i : Fin n => prefSum a (i.val + 1) * (b i.succ - b i.castSucc)) =
      prefSum a n * b (Fin.last n) := by
  intro n
  induction n with
  | zero =>
    intro a b
    unfold sumFin prefSum
    simp
  | succ n ih =>
    intro a b
    let a' : Fin n → Int := fun j => a j.castSucc
    let b' : Fin (n + 1) → Int := fun j => b j.castSucc
    have hpref_eq : ∀ k : Nat, k ≤ n → prefSum a' k = prefSum a k := by
      intro k
      induction k with
      | zero => intros; rfl
      | succ k ihk =>
        intro hkn
        have hlt1 : k < n := by omega
        have hlt2 : k < n + 1 := by omega
        unfold prefSum
        simp only [hlt1, hlt2, ↓reduceDIte]
        rw [ihk (by omega)]
        rfl
    have hih := ih a' b'
    unfold sumFin
    dsimp only
    have h1 : sumFin (fun i : Fin n => a i.castSucc * b i.castSucc.castSucc) =
              sumFin (fun i : Fin n => a' i * b' i.castSucc) := rfl
    have h2 : sumFin (fun i : Fin n => prefSum a (i.castSucc.val + 1) *
                (b i.castSucc.succ - b i.castSucc.castSucc)) =
              sumFin (fun i : Fin n => prefSum a' (i.val + 1) * (b' i.succ - b' i.castSucc)) := by
      congr 1; funext i
      have hpeq := (hpref_eq (i.val + 1) i.isLt).symm
      have hval : i.castSucc.val = i.val := rfl
      have hsucc : i.castSucc.succ = i.succ.castSucc := by apply Fin.ext; rfl
      rw [hval, hsucc, hpeq]
    rw [h1, h2]
    have hlast_p : prefSum a (n + 1) = prefSum a n + a (Fin.last n) := by
      change (if hk : n < n + 1 then prefSum a n + a ⟨n, hk⟩ else prefSum a n) = _
      have hlt : n < n + 1 := Nat.lt_succ_self n
      simp only [hlt, ↓reduceDIte]
      rfl
    have hpn_eq : prefSum a' n = prefSum a n := hpref_eq n (Nat.le_refl n)
    have hlast_b : b' (Fin.last n) = b (Fin.last n).castSucc := rfl
    have hlast_s : (Fin.last n).succ = Fin.last (n + 1) := by apply Fin.ext; rfl
    have hlast_v : (Fin.last n).val + 1 = n + 1 := rfl
    rw [hpn_eq, hlast_b] at hih
    rw [hlast_v, hlast_s]
    have hdist : prefSum a (n + 1) * (b (Fin.last (n + 1)) - b (Fin.last n).castSucc) =
        prefSum a (n + 1) * b (Fin.last (n + 1)) - prefSum a (n + 1) * b (Fin.last n).castSucc :=
      Int.mul_sub _ _ _
    have hdist2 : prefSum a (n + 1) * b (Fin.last n).castSucc =
        prefSum a n * b (Fin.last n).castSucc + a (Fin.last n) * b (Fin.last n).castSucc := by
      rw [hlast_p, Int.add_mul]
    rw [hdist, hdist2]
    omega

/-! ## Section 2: Universal Pigeonhole MMS Upper Bound -/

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
    unfold sumFin; dsimp only; rw [ih]
    have hcast : ((n + 1 : Nat) : Int) = (n : Int) + 1 := by omega
    rw [hcast, Int.add_mul, Int.one_mul]

/-- Theorem 2 (Universal Arbitrary-n Pigeonhole MMS Upper Bound):
    If n bundles have values v : Fin n -> Int with minimum threshold mu (mu <= v i for all i),
    then n * mu <= sum_{i < n} v i (hence MMS_i <= V_i / n universally)! -/
theorem mms_le_average {n : Nat} (v : Fin n → Int) (mu : Int)
    (hmin : ∀ i : Fin n, mu ≤ v i) :
    (n : Int) * mu ≤ sumFin v := by
  rw [← sumFin_const n mu]
  exact sumFin_le_sumFin _ v hmin

/-! ## Section 3: Universal (1 - eps)-MMS Monotonicity & Checkpoint Rounding Bound -/

/-- Theorem 3 (Universal (1 - E/D)-MMS Bonus Preservation & Threshold Monotonicity):
    In cleared-denominator rational arithmetic (eps = E / D with 0 <= E <= D, mu >= 0):
    if an agent's bundle value u satisfies D * u >= (D - E) * mu, then:
      (a) adding any nonnegative bonus item b >= 0 preserves D * (u + b) >= (D - E) * mu;
      (b) relaxing to any larger error E' >= E preserves D * u >= (D - E') * mu! -/
theorem approx_mms_bonus_and_relax (D E E' mu u b : Int)
    (hD : 0 ≤ D) (hmu : 0 ≤ mu) (hb : 0 ≤ b) (hEE : E ≤ E')
    (hmms : (D - E) * mu ≤ D * u) :
    (D - E) * mu ≤ D * (u + b) ∧ (D - E') * mu ≤ D * u := by
  constructor
  · have h1 : 0 ≤ D * b := Int.mul_nonneg hD hb
    rw [Int.mul_add]; omega
  · have h2 : (D - E') * mu ≤ (D - E) * mu := Int.mul_le_mul_of_nonneg_right (by omega) hmu
    omega

/-- Theorem 4 (Universal Checkpoint Rounding Loss Bound):
    If a value v is rounded down to a checkpoint c satisfying v - step <= c <= v
    with step * D <= E * mu (mu >= 0), then v >= mu implies D * c >= (D - E) * mu! -/
theorem checkpoint_rounding_preserves_approx_mms (D E mu v c step : Int)
    (hD : 0 ≤ D) (hv : mu ≤ v) (hround : v - step ≤ c) (hstep : D * step ≤ E * mu) :
    (D - E) * mu ≤ D * c := by
  have h1 : D * (v - step) ≤ D * c := Int.mul_le_mul_of_nonneg_left hround hD
  have h2 : D * mu ≤ D * v := Int.mul_le_mul_of_nonneg_left hv hD
  rw [Int.mul_sub] at h1
  rw [Int.sub_mul]
  omega

end AsymptoticMMSCore
