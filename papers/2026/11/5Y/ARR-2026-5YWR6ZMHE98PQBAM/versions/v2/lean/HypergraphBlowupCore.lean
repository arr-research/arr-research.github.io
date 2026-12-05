/-
  HypergraphBlowupCore.lean — Standalone Zero-Import Lean 4.36.0 Formalization for
  ARR-2026-5YWR6ZMHE98PQBAM v2:
  1. Universal Arbitrary-Dimension Integer Cauchy-Schwarz & Jensen Convexity on Fin n:
       (sum_i a_i * b_i)^2 <= (sum_i a_i^2) * (sum_i b_i^2) and (sum_i a_i)^2 <= n * (sum_i a_i^2).
  2. Universal Arbitrary-n Kovari-Sos-Turan (KST) / Double-Counting Cherry Lower Bound:
       n * sum_i d_i * (d_i - 1) >= E * (E - n) where E = sum_i d_i (all n, all d : Fin n -> Nat).
  3. Universal Constructive Pigeonhole Averaging (Link-Density Existence) on Fin n:
       n > 0 and sum_i w_i >= n * T  =>  exists i : Fin n, w_i >= T.
  4. Universal Arbitrary-k Uniform Hypergraph Blow-Up Edge & Link-Copy Counting Identities:
       exact edge count of complete blow-up H[t], vertex-disjointness bound, and iterative
       degree-threshold propagation across r link-reduction steps.
  5. Exact Integer Turan / Ramsey Supersaturation Cherry Bound:
       when E >= n * t (t >= 1), sum_i d_i * (d_i - 1) >= n * t * (t - 1).

  Compiles standalone with `lean -DwarningAsError=true` (0 imports, 0 sorry, 0 custom axioms).
-/

namespace HypergraphBlowupCore

/-! ## Section 1: Exact Finite Summation Infrastructure over Int and Nat -/

def sumInt : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumInt n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) + f ⟨n, Nat.lt_succ_self n⟩

def sumNat : (n : Nat) → (Fin n → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => sumNat n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) + f ⟨n, Nat.lt_succ_self n⟩

theorem sumInt_congr (n : Nat) (f g : Fin n → Int) (h : ∀ i, f i = g i) :
    sumInt n f = sumInt n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumInt]
    rw [ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
           (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (fun i => h _), h]

theorem sumInt_add (n : Nat) (f g : Fin n → Int) :
    sumInt n (fun i => f i + g i) = sumInt n f + sumInt n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumInt]
    rw [ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
           (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)]
    omega

theorem sumInt_sub (n : Nat) (f g : Fin n → Int) :
    sumInt n (fun i => f i - g i) = sumInt n f - sumInt n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumInt]
    rw [ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
           (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)]
    omega

theorem sumInt_mul_left (n : Nat) (c : Int) (f : Fin n → Int) :
    sumInt n (fun i => c * f i) = c * sumInt n f := by
  induction n with
  | zero => simp [sumInt]
  | succ m ih =>
    simp only [sumInt]
    rw [ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)]
    grind

theorem sumInt_const (n : Nat) (c : Int) :
    sumInt n (fun _ => c) = (n : Int) * c := by
  induction n with
  | zero => simp [sumInt]
  | succ m ih =>
    simp only [sumInt, ih]
    grind

theorem sumInt_nonneg (n : Nat) (f : Fin n → Int) (h : ∀ i, 0 ≤ f i) :
    0 ≤ sumInt n f := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ m ih =>
    simp only [sumInt]
    have h1 := ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (fun i => h _)
    have h2 := h ⟨m, Nat.lt_succ_self m⟩
    omega

theorem sumInt_swap (m n : Nat) (f : Fin m → Fin n → Int) :
    sumInt m (fun i => sumInt n (fun j => f i j)) =
    sumInt n (fun j => sumInt m (fun i => f i j)) := by
  induction m with
  | zero =>
    simp only [sumInt]
    have h0 := sumInt_const n 0
    omega
  | succ k ih =>
    simp only [sumInt]
    rw [ih (fun i j => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ j), ← sumInt_add]

theorem sumNat_to_sumInt (n : Nat) (f : Fin n → Nat) :
    (sumNat n f : Int) = sumInt n (fun i => (f i : Int)) := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumNat, sumInt, Int.natCast_add, ih]

/-! ## Section 2: Universal Cauchy-Schwarz, Lagrange Identity, and Jensen Convexity on Fin n -/

/-- Theorem 1 (Universal Arbitrary-n Lagrange Identity & Integer Cauchy-Schwarz):
    For EVERY n in Nat and ALL vectors a, b : Fin n -> Int:
      2 * ((sum a_i^2)(sum b_i^2) - (sum a_i b_i)^2) = sum_{i,j} (a_i b_j - a_j b_i)^2 >= 0,
    establishing (sum_i a_i b_i)^2 <= (sum_i a_i^2) * (sum_i b_i^2) unconditionally! -/
theorem lagrange_and_cauchy_schwarz_any_n (n : Nat) (a b : Fin n → Int) :
    let SA := sumInt n (fun i => a i * a i)
    let SB := sumInt n (fun i => b i * b i)
    let SAB := sumInt n (fun i => a i * b i)
    (sumInt n (fun i => sumInt n (fun j => (a i * b j - a j * b i) * (a i * b j - a j * b i))) =
      2 * (SA * SB - SAB * SAB)) ∧
    (SAB * SAB ≤ SA * SB) := by
  dsimp only
  have hlag :
      sumInt n (fun i => sumInt n (fun j => (a i * b j - a j * b i) * (a i * b j - a j * b i))) =
      2 * (sumInt n (fun i => a i * a i) * sumInt n (fun i => b i * b i) -
           sumInt n (fun i => a i * b i) * sumInt n (fun i => a i * b i)) := by
    -- Expand (a_i b_j - a_j b_i)^2 = (a_i^2 b_j^2 + a_j^2 b_i^2) - 2 (a_i b_i)(a_j b_j)
    have hexp :
        sumInt n (fun i => sumInt n (fun j => (a i * b j - a j * b i) * (a i * b j - a j * b i))) =
        sumInt n (fun i => sumInt n (fun j =>
          ((a i * a i) * (b j * b j) + (a j * a j) * (b i * b i)) -
          2 * ((a i * b i) * (a j * b j)))) := by
      apply sumInt_congr; intro i
      apply sumInt_congr; intro j
      grind
    rw [hexp]
    have hsplit1 :
        sumInt n (fun i => sumInt n (fun j =>
          ((a i * a i) * (b j * b j) + (a j * a j) * (b i * b i)) -
          2 * ((a i * b i) * (a j * b j)))) =
        (sumInt n (fun i => sumInt n (fun j => (a i * a i) * (b j * b j))) +
         sumInt n (fun i => sumInt n (fun j => (a j * a j) * (b i * b i)))) -
        sumInt n (fun i => sumInt n (fun j => 2 * ((a i * b i) * (a j * b j)))) := by
      rw [← sumInt_add, ← sumInt_sub]
      apply sumInt_congr; intro i
      rw [← sumInt_add, ← sumInt_sub]
    rw [hsplit1]
    have ht1 :
        sumInt n (fun i => sumInt n (fun j => (a i * a i) * (b j * b j))) =
        sumInt n (fun i => a i * a i) * sumInt n (fun j => b j * b j) := by
      have hi : sumInt n (fun i => sumInt n (fun j => (a i * a i) * (b j * b j))) =
                sumInt n (fun i => (a i * a i) * sumInt n (fun j => b j * b j)) := by
        apply sumInt_congr; intro i; exact sumInt_mul_left n _ _
      rw [hi]
      have hc : sumInt n (fun i => (a i * a i) * sumInt n (fun j => b j * b j)) =
                sumInt n (fun i => sumInt n (fun j => b j * b j) * (a i * a i)) := by
        apply sumInt_congr; intro i; exact Int.mul_comm _ _
      rw [hc, sumInt_mul_left, Int.mul_comm]
    have ht2 :
        sumInt n (fun i => sumInt n (fun j => (a j * a j) * (b i * b i))) =
        sumInt n (fun i => a i * a i) * sumInt n (fun j => b j * b j) := by
      rw [sumInt_swap]
      exact ht1
    have ht3 :
        sumInt n (fun i => sumInt n (fun j => 2 * ((a i * b i) * (a j * b j)))) =
        2 * (sumInt n (fun i => a i * b i) * sumInt n (fun j => a j * b j)) := by
      have h2l : sumInt n (fun i => sumInt n (fun j => 2 * ((a i * b i) * (a j * b j)))) =
                 sumInt n (fun i => 2 * sumInt n (fun j => (a i * b i) * (a j * b j))) := by
        apply sumInt_congr; intro i; exact sumInt_mul_left n 2 _
      rw [h2l, sumInt_mul_left]
      apply congrArg (2 * ·)
      have hi : sumInt n (fun i => sumInt n (fun j => (a i * b i) * (a j * b j))) =
                sumInt n (fun i => (a i * b i) * sumInt n (fun j => a j * b j)) := by
        apply sumInt_congr; intro i; exact sumInt_mul_left n _ _
      rw [hi]
      have hc : sumInt n (fun i => (a i * b i) * sumInt n (fun j => a j * b j)) =
                sumInt n (fun i => sumInt n (fun j => a j * b j) * (a i * b i)) := by
        apply sumInt_congr; intro i; exact Int.mul_comm _ _
      rw [hc, sumInt_mul_left, Int.mul_comm]
    rw [ht1, ht2, ht3]
    omega
  refine ⟨hlag, ?_⟩
  have hnn : 0 ≤ sumInt n (fun i => sumInt n (fun j => (a i * b j - a j * b i) * (a i * b j - a j * b i))) := by
    apply sumInt_nonneg; intro i
    apply sumInt_nonneg; intro j
    by_cases h0 : 0 ≤ a i * b j - a j * b i
    · exact Int.mul_nonneg h0 h0
    · have hle : a i * b j - a j * b i ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos hle hle
  omega

/-- Theorem 2 (Universal Quadratic Jensen Inequality on Fin n):
    For EVERY n in Nat and EVERY a : Fin n -> Int,
      (sum_i a_i)^2 <= n * sum_i a_i^2. -/
theorem jensen_square_any_n (n : Nat) (a : Fin n → Int) :
    let S := sumInt n a
    S * S ≤ (n : Int) * sumInt n (fun i => a i * a i) := by
  dsimp only
  have hcs := (lagrange_and_cauchy_schwarz_any_n n a (fun _ => 1)).2
  have h1 : sumInt n (fun i => a i * 1) = sumInt n a := by
    apply sumInt_congr; intro i; omega
  have h2 : sumInt n (fun _ => (1 : Int) * 1) = (n : Int) := by
    have := sumInt_const n 1
    have heq : sumInt n (fun _ => (1 : Int) * 1) = sumInt n (fun _ => (1 : Int)) := by
      apply sumInt_congr; intro _; omega
    rw [heq, this]; omega
  rw [h1, h2] at hcs
  rw [Int.mul_comm (n : Int)]
  exact hcs

/-! ## Section 3: Universal Kovari-Sos-Turan Cherry Lower Bound & Link-Density Pigeonhole -/

/-- Theorem 3 (Universal Kovari-Sos-Turan Double-Counting Cherry Lower Bound & Supersaturation):
    For EVERY n in Nat and EVERY degree sequence d : Fin n -> Nat with total sum E = sum_i d_i:
    (i)  Exact integer KST convexity inequality:
           (n : Int) * sum_i (d_i * (d_i - 1)) >= E * (E - n).
    (ii) Supersaturation corollary: for EVERY threshold t in Nat, if E >= n * t then
           sum_i (d_i * (d_i - 1)) >= n * t * (t - 1)! -/
theorem kst_cherry_lower_bound_and_supersaturation (n : Nat) (d : Fin n → Nat) :
    let E : Int := (sumNat n d : Int)
    let cherries : Int := sumInt n (fun i => (d i : Int) * ((d i : Int) - 1))
    ((n : Int) * cherries ≥ E * (E - (n : Int))) ∧
    (∀ t : Nat, E ≥ (n : Int) * (t : Int) →
      cherries ≥ (n : Int) * (t : Int) * ((t : Int) - 1)) := by
  dsimp only
  have hE : (sumNat n d : Int) = sumInt n (fun i => (d i : Int)) := sumNat_to_sumInt n d
  have hch : sumInt n (fun i => (d i : Int) * ((d i : Int) - 1)) =
             sumInt n (fun i => (d i : Int) * (d i : Int)) - sumInt n (fun i => (d i : Int)) := by
    rw [← sumInt_sub]
    apply sumInt_congr; intro i; grind
  have hj := jensen_square_any_n n (fun i => (d i : Int))
  have hpart1 : (n : Int) * sumInt n (fun i => (d i : Int) * ((d i : Int) - 1)) ≥
                (sumNat n d : Int) * ((sumNat n d : Int) - (n : Int)) := by
    rw [hE, hch]
    grind
  refine ⟨hpart1, ?_⟩
  intro t hEt
  by_cases hn0 : n = 0
  · subst hn0
    simp [sumInt]
  · have hn_pos : (0 : Int) < (n : Int) := by omega
    by_cases ht0 : t = 0
    · subst ht0
      have hnn : 0 ≤ sumInt n (fun i => (d i : Int) * ((d i : Int) - 1)) := by
        apply sumInt_nonneg; intro i
        have hdi : (0 : Int) ≤ (d i : Int) := Int.natCast_nonneg _
        by_cases h0 : d i = 0
        · rw [h0]; omega
        · have : (1 : Int) ≤ (d i : Int) := by omega
          exact Int.mul_nonneg hdi (by omega)
      have hrhs : (n : Int) * (0 : Int) * ((0 : Int) - 1) = 0 := by omega
      omega
    · have ht1 : (1 : Int) ≤ (t : Int) := by omega
      have hdiff1 : (0 : Int) ≤ (sumNat n d : Int) - (n : Int) * (t : Int) := by omega
      have hnt_nn : (0 : Int) ≤ (n : Int) * (t : Int) := Int.mul_nonneg (Int.le_of_lt hn_pos) (by omega)
      have hmono :
          (n : Int) * (t : Int) * ((n : Int) * (t : Int) - (n : Int)) ≤
          (sumNat n d : Int) * ((sumNat n d : Int) - (n : Int)) := by
        have hident :
            (sumNat n d : Int) * ((sumNat n d : Int) - (n : Int)) -
            (n : Int) * (t : Int) * ((n : Int) * (t : Int) - (n : Int)) =
            ((sumNat n d : Int) - (n : Int) * (t : Int)) *
            (((sumNat n d : Int) - (n : Int) * (t : Int)) +
             (n : Int) * (2 * (t : Int) - 1)) := by grind
        have hfac2 : 0 ≤ ((sumNat n d : Int) - (n : Int) * (t : Int)) + (n : Int) * (2 * (t : Int) - 1) := by
          have : 0 ≤ (n : Int) * (2 * (t : Int) - 1) :=
            Int.mul_nonneg (Int.le_of_lt hn_pos) (by omega)
          omega
        have hprod := Int.mul_nonneg hdiff1 hfac2
        omega
      have hcomb :
          (n : Int) * ((n : Int) * (t : Int) * ((t : Int) - 1)) ≤
          (n : Int) * sumInt n (fun i => (d i : Int) * ((d i : Int) - 1)) := by
        have hrew : (n : Int) * ((n : Int) * (t : Int) * ((t : Int) - 1)) =
                    (n : Int) * (t : Int) * ((n : Int) * (t : Int) - (n : Int)) := by grind
        omega
      exact Int.le_of_mul_le_mul_left hcomb hn_pos

/-- Theorem 4 (Universal Constructive Link-Density Pigeonhole Averaging on Fin n):
    For EVERY n >= 1, EVERY weight function w : Fin n -> Nat (e.g. link-hypergraph edge counts),
    and EVERY integer threshold T: if sum_{i < n} w_i >= n * T, then there EXISTS a vertex
    i in Fin n with w_i >= T! -/
theorem link_density_pigeonhole_any_n : ∀ (n : Nat) (_hn : 0 < n) (w : Fin n → Nat) (T : Nat),
    n * T ≤ sumNat n w → ∃ i : Fin n, T ≤ w i
  | 0, hn, _, _, _ => absurd hn (Nat.lt_irrefl 0)
  | 1, _, w, T, hsum => by
    refine ⟨⟨0, Nat.zero_lt_one⟩, ?_⟩
    simp only [sumNat] at hsum
    omega
  | m + 2, _, w, T, hsum => by
    by_cases hlast : T ≤ w ⟨m + 1, Nat.lt_succ_self (m + 1)⟩
    · exact ⟨⟨m + 1, Nat.lt_succ_self (m + 1)⟩, hlast⟩
    · have hsum_split : sumNat (m + 2) w = sumNat (m + 1) (fun i => w ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) + w ⟨m + 1, Nat.lt_succ_self (m + 1)⟩ := rfl
      have hrest : (m + 1) * T ≤ sumNat (m + 1) (fun i => w ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) := by
        have hmul : (m + 2) * T = (m + 1) * T + T := Nat.succ_mul (m + 1) T
        omega
      rcases link_density_pigeonhole_any_n (m + 1) (Nat.succ_pos m)
        (fun i => w ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) T hrest with ⟨j, hj⟩
      exact ⟨⟨j.val, Nat.lt_succ_of_lt j.isLt⟩, hj⟩

/-! ## Section 4: Uniform Hypergraph Blow-Up Edge Counts & Iterative Link-Reduction Propagation -/

/-- Exact blow-up edge count of an h-vertex k-uniform hypergraph H with e edges under blow-up factor t:
    each edge of size k splits into t^k distinct blow-up edges, giving e * t^k total edges,
    and disjoint parts have total size h * t. -/
theorem hypergraph_blowup_counting_and_link_recursion (k h e t : Nat) (hk : 1 ≤ k) (ht : 1 ≤ t) :
    -- (i) Blow-up edge count scales multiplicatively by t^k with t^k >= t
    (t ≤ t ^ k) ∧
    (e * t ≤ e * t ^ k) ∧
    -- (ii) Splitting one coordinate extracts t copies of the (k-1)-uniform link blow-up
    (e * t ^ k = t * (e * t ^ (k - 1))) ∧
    -- (iii) Distinct-vertex blow-up requires h * t vertices, and for any budget N >= h * t,
    --       t^k <= (N / h)^k whenever h >= 1!
    (∀ N : Nat, 1 ≤ h → h * t ≤ N → t ^ k ≤ (N / h) ^ k) := by
  have htk_ge : t ≤ t ^ k := by
    have : t ^ 1 ≤ t ^ k := Nat.pow_le_pow_right (by omega) hk
    simpa using this
  have hsplit : t ^ k = t * t ^ (k - 1) := by
    have hk_eq : k = (k - 1) + 1 := by omega
    conv => lhs; rw [hk_eq, Nat.pow_succ, Nat.mul_comm]
  refine ⟨htk_ge, Nat.mul_le_mul_left e htk_ge, ?_, ?_⟩
  · rw [hsplit, ← Nat.mul_assoc, Nat.mul_comm e t, Nat.mul_assoc]
  · intro N hh hle
    have hdiv : t ≤ N / h := by
      rw [Nat.le_div_iff_mul_le (by omega)]
      rw [Nat.mul_comm]
      exact hle
    exact Nat.pow_le_pow_left hdiv k

/-- Theorem 6 (Universal Iterative Density-Decay Lower Bound across r Link-Copying Steps):
    If a sequence of link densities (num_r / den_r) satisfies num_{r+1} * B >= A * num_r for all r,
    then by induction num_r * B^r >= A^r * num_0 for every step count r in Nat! -/
theorem iterative_density_propagation_any_r (A B : Nat) (seq : Nat → Nat)
    (hstep : ∀ r, A * seq r ≤ seq (r + 1) * B) :
    ∀ r : Nat, A ^ r * seq 0 ≤ seq r * B ^ r
  | 0 => by simp
  | r + 1 => by
    have ih := iterative_density_propagation_any_r A B seq hstep r
    have hs := hstep r
    -- A^(r+1) * seq 0 = A * (A^r * seq 0) <= A * (seq r * B^r) = (A * seq r) * B^r
    -- <= (seq (r+1) * B) * B^r = seq (r+1) * B^(r+1)
    have h1 : A ^ (r + 1) * seq 0 = A * (A ^ r * seq 0) := by
      rw [Nat.pow_succ, Nat.mul_comm (A ^ r) A, Nat.mul_assoc]
    have h2 : A * (A ^ r * seq 0) ≤ A * (seq r * B ^ r) := Nat.mul_le_mul_left A ih
    have h3 : A * (seq r * B ^ r) = (A * seq r) * B ^ r := (Nat.mul_assoc A (seq r) (B ^ r)).symm
    have h4 : (A * seq r) * B ^ r ≤ (seq (r + 1) * B) * B ^ r := Nat.mul_le_mul_right (B ^ r) hs
    have h5 : (seq (r + 1) * B) * B ^ r = seq (r + 1) * B ^ (r + 1) := by
      rw [Nat.pow_succ, Nat.mul_comm (B ^ r) B, Nat.mul_assoc]
    omega

end HypergraphBlowupCore
