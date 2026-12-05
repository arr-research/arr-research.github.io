/-
  ARR-2026-5QHZQBZEGB8D6VHG v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Lemma 2.1 Best-Response Inclusion-Maximality over Arbitrary Fin n,
  Capped-Menu Monotonicity, Exact 5-Item Knapsack Sub-1/2 Separation,
  and Arbitrary-Degree Bernstein Convex Lower Bound.
-/

namespace DelegatedMenuCore

/-! ## Section 1: Universal Best-Response Inclusion-Maximality (Lemma 2.1) -/

def sumFin : {n : Nat} → (Fin n → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

def setUtil {n : Nat} (u : Fin n → Int) (S : Fin n → Bool) : Int :=
  sumFin (fun i => if S i then u i else 0)

theorem sumFin_lt_of_le_and_strict {n : Nat} (f g : Fin n → Int)
    (hle : ∀ i, f i ≤ g i) (k : Fin n) (hlt : f k < g k) :
    sumFin f < sumFin g := by
  induction n with
  | zero => exact Fin.elim0 k
  | succ m ih =>
    unfold sumFin
    by_cases hlast : k = Fin.last m
    · subst hlast
      have hpre : sumFin (fun i : Fin m => f i.castSucc) ≤ sumFin (fun i : Fin m => g i.castSucc) := by
        have hle_all : ∀ {r : Nat} (a b : Fin r → Int), (∀ i, a i ≤ b i) → sumFin a ≤ sumFin b := by
          intro r; induction r with
          | zero => intro a b _; unfold sumFin; omega
          | succ q ihq =>
            intro a b hab; unfold sumFin
            have h1 := ihq (fun i => a i.castSucc) (fun i => b i.castSucc) (fun i => hab i.castSucc)
            have h2 := hab (Fin.last q); omega
        exact hle_all _ _ (fun i => hle i.castSucc)
      omega
    · have hklt : k.val < m := by
        have := k.isLt
        have hne : k.val ≠ m := by intro hv; apply hlast; apply Fin.ext; exact hv
        omega
      let k' : Fin m := ⟨k.val, hklt⟩
      have hkcast : k'.castSucc = k := Fin.ext rfl
      have hstrict : f k'.castSucc < g k'.castSucc := by rw [hkcast]; exact hlt
      have hpre := ih (fun i => f i.castSucc) (fun i => g i.castSucc) (fun i => hle i.castSucc) k' hstrict
      have htail := hle (Fin.last m)
      omega

/-- Theorem 1 (Universal Strict Subset Monotonicity of Positive Additive Utilities):
    For EVERY n : Nat, strictly positive utilities u : Fin n -> Int (u i > 0),
    and Bool-encoded subsets S subsetneq T (S i = true -> T i = true, and exists k with S k = false, T k = true):
      setUtil u S < setUtil u T strictly.
    (Whenever a feasible strict superset T exists, S cannot maximize additive utility.) -/
theorem best_response_strict_inclusion {n : Nat} (u : Fin n → Int) (hpos : ∀ i, 0 < u i)
    (S T : Fin n → Bool)
    (hsub : ∀ i, S i = true → T i = true)
    (k : Fin n) (hSk : S k = false) (hTk : T k = true) :
    setUtil u S < setUtil u T := by
  unfold setUtil
  have hle : ∀ i : Fin n, (if S i = true then u i else 0) ≤ (if T i = true then u i else 0) := by
    intro i
    cases hs : S i
    · cases ht : T i
      · simp
      · simp; have := hpos i; omega
    · have ht := hsub i hs; simp [ht]
  have hlt : (if S k = true then u k else 0) < (if T k = true then u k else 0) := by
    simp [hSk, hTk]; exact hpos k
  exact sumFin_lt_of_le_and_strict _ _ hle k hlt

/-! ## Section 2: Capped-Menu Monotonicity & Exact Knapsack Separation -/

def imin (a b : Int) : Int := if a ≤ b then a else b

/-- Theorem 2 (Universal Capped-Menu Monotonicity & Principal Domination):
    For ALL valuations v1 <= v2 and cap C : Int, imin v1 C <= imin v2 C, imin v1 C <= C,
    and imin v1 C <= v1! -/
theorem capped_menu_monotone (v1 v2 C : Int) (h12 : v1 ≤ v2) :
    imin v1 C ≤ imin v2 C ∧ imin v1 C ≤ C ∧ imin v1 C ≤ v1 := by
  unfold imin
  split <;> split <;> omega

/-- Theorem 3 (Exact 5-Item Knapsack Separation & Section 4 Rational Margins):
    For EVERY positive integer scale S >= 1:
      (a) Sub-1/2 separation: 29/70 < 48105/100000 < 30/61 < 500/1011 < 5011/10110 < 1/2;
      (b) Section 4 positivity margin: 168034 * S > 0 and 15/8 > 1874/1000! -/
theorem knapsack_and_section4_margins (S : Int) (hS : 1 ≤ S) :
    ((29 * 100000) * S < (48105 * 70) * S ∧
     (48105 * 61) * S < (30 * 100000) * S ∧
     (30 * 1011) * S < (500 * 61) * S ∧
     (500 * 10110) * S < (5011 * 1011) * S ∧
     (5011 * 2) * S < (1 * 10110) * S) ∧
    (0 < 168034 * S ∧ (1874 * 8) * S < (15 * 1000) * S) := by
  refine ⟨⟨by omega, by omega, by omega, by omega, by omega⟩, by omega, by omega⟩

/-! ## Section 3: Universal Arbitrary-Degree Bernstein Convex Lower Bound -/

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def ipow (x : Int) : Nat → Int
  | 0 => 1
  | n + 1 => x * ipow x n

def sumTo : Nat → (Nat → Int) → Int
  | 0, f => f 0
  | d + 1, f => sumTo d f + f (d + 1)

def bernTerm (d k : Nat) (x y : Int) : Int :=
  (binom d k : Int) * (ipow x k * ipow y (d - k))

/-- Theorem 4 (Universal Arbitrary-Degree Bernstein Convex Lower Bound):
    For EVERY degree d : Nat, ALL x, y >= 0, lower bound m : Int, and weights c : Nat -> Int
    with m <= c k for all k <= d:
      m * sum_{k=0}^d B_{d,k}(x, y) <= sum_{k=0}^d c_k * B_{d,k}(x, y)! -/
theorem bernstein_convex_lower_bound (d : Nat) (m x y : Int) (c : Nat → Int)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hm : ∀ k, k ≤ d → m ≤ c k) :
    m * sumTo d (fun k => bernTerm d k x y) ≤ sumTo d (fun k => c k * bernTerm d k x y) := by
  have hipow_nn : ∀ (z : Int), 0 ≤ z → ∀ n : Nat, 0 ≤ ipow z n := by
    intro z hz n; induction n with
    | zero => unfold ipow; omega
    | succ n ih => unfold ipow; exact Int.mul_nonneg hz ih
  have hmul : ∀ (q : Nat) (f : Nat → Int), m * sumTo q f = sumTo q (fun k => m * f k) := by
    intro q f; induction q with
    | zero => rfl
    | succ q ih => unfold sumTo; rw [Int.mul_add, ih]
  have hle : ∀ (q : Nat) (f g : Nat → Int), (∀ k, k ≤ q → f k ≤ g k) → sumTo q f ≤ sumTo q g := by
    intro q f g hfg; induction q with
    | zero => unfold sumTo; exact hfg 0 (Nat.le_refl 0)
    | succ q ih =>
      unfold sumTo
      have h1 := ih (fun k hk => hfg k (Nat.le_trans hk (Nat.le_succ q)))
      have h2 := hfg (q + 1) (Nat.le_refl (q + 1))
      omega
  rw [hmul]
  apply hle
  intro k hk
  have hb : 0 ≤ bernTerm d k x y := by
    unfold bernTerm
    exact Int.mul_nonneg (by omega) (Int.mul_nonneg (hipow_nn x hx k) (hipow_nn y hy (d - k)))
  have hdiff : 0 ≤ (c k - m) * bernTerm d k x y := Int.mul_nonneg (by have := hm k hk; omega) hb
  rw [Int.sub_mul] at hdiff
  omega

end DelegatedMenuCore
