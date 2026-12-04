/-
  TapeMultiplicationV2.lean
  Standalone zero-dependency Lean 4.36.0 kernel (0 sorry, 0 native_decide, 0 custom axioms, 0 warnings)
  for ARR-2026-6W84HHWBAA927T02 v2.
-/

namespace TapeMulV2

/-! Auxiliary arithmetic helpers (zero Mathlib) -/

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n =>
      exact Int.natCast_nonneg (n * n)
  | negSucc n =>
      show 0 ≤ Int.negSucc n * Int.negSucc n
      rw [Int.negSucc_mul_negSucc]
      exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem nat_amgm_sq (a b : Nat) : 4 * (a * b) ≤ (a + b) * (a + b) := by
  have h : (0 : Int) ≤ ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) :=
    int_sq_nonneg ((a : Int) - (b : Int))
  have hexp1 : ((a : Int) + (b : Int)) * ((a : Int) + (b : Int)) =
      (a : Int) * (a : Int) + 2 * ((a : Int) * (b : Int)) + (b : Int) * (b : Int) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (b : Int) (a : Int)]
    omega
  have hexp2 : ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) =
      (a : Int) * (a : Int) - 2 * ((a : Int) * (b : Int)) + (b : Int) * (b : Int) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (b : Int) (a : Int)]
    omega
  have hint : (4 : Int) * ((a : Int) * (b : Int)) ≤ ((a : Int) + (b : Int)) * ((a : Int) + (b : Int)) := by
    omega
  have hcast : ((4 * (a * b) : Nat) : Int) ≤ (((a + b) * (a + b) : Nat) : Int) := by
    simpa [Int.natCast_mul, Int.natCast_add] using hint
  exact Int.ofNat_le.mp hcast

theorem nat_sq_add_ge_two_mul (a b : Nat) : 2 * (a * b) ≤ a * a + b * b := by
  have h := int_sq_nonneg ((a : Int) - (b : Int))
  have hexp : ((a : Int) - (b : Int)) * ((a : Int) - (b : Int)) =
      (a : Int) * (a : Int) - 2 * ((a : Int) * (b : Int)) + (b : Int) * (b : Int) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (b : Int) (a : Int)]
    omega
  have hint : (2 : Int) * ((a : Int) * (b : Int)) ≤ (a : Int) * (a : Int) + (b : Int) * (b : Int) := by
    omega
  have hcast : ((2 * (a * b) : Nat) : Int) ≤ ((a * a + b * b : Nat) : Int) := by
    simpa [Int.natCast_mul, Int.natCast_add] using hint
  exact Int.ofNat_le.mp hcast

theorem int_pow_two_eq (x : Int) : x ^ 2 = x * x := by
  show x ^ (1 + 1) = x * x
  rw [Int.pow_succ, Int.pow_one]

theorem nat_mul_max_left (c a b : Nat) : c * max a b = max (c * a) (c * b) := by
  match Nat.le_total a b with
  | Or.inl hab =>
      rw [Nat.max_eq_right hab, Nat.max_eq_right (Nat.mul_le_mul_left c hab)]
  | Or.inr hba =>
      rw [Nat.max_eq_left hba, Nat.max_eq_left (Nat.mul_le_mul_left c hba)]

theorem nat_max_le_add {a b c d : Nat} (h1 : a ≤ c) (h2 : b ≤ d) :
    max a b ≤ max c d := by
  exact Nat.max_le.mpr ⟨Nat.le_trans h1 (Nat.le_max_left c d), Nat.le_trans h2 (Nat.le_max_right c d)⟩

theorem nat_pow_two_int (k : Nat) :
    ((2 ^ (k + 1) : Nat) : Int) = 2 * ((2 ^ k : Nat) : Int) := by
  rw [Nat.pow_succ, Nat.mul_comm, Int.natCast_mul]
  rfl

/-! ============================================================================
    PILLAR 1: ARBITRARY-DEPTH DYADIC WALSH-HADAMARD THEORY & TRANSPOSITION
    ============================================================================ -/

inductive DyadicVec : Nat → Type
  | leaf : Int → DyadicVec 0
  | node : {k : Nat} → DyadicVec k → DyadicVec k → DyadicVec (k + 1)
  deriving Repr, DecidableEq

namespace DyadicVec

def add : {k : Nat} → DyadicVec k → DyadicVec k → DyadicVec k
  | 0, leaf x, leaf y => leaf (x + y)
  | _ + 1, node u₁ u₂, node v₁ v₂ => node (add u₁ v₁) (add u₂ v₂)

def sub : {k : Nat} → DyadicVec k → DyadicVec k → DyadicVec k
  | 0, leaf x, leaf y => leaf (x - y)
  | _ + 1, node u₁ u₂, node v₁ v₂ => node (sub u₁ v₁) (sub u₂ v₂)

def scale (c : Int) : {k : Nat} → DyadicVec k → DyadicVec k
  | 0, leaf x => leaf (c * x)
  | _ + 1, node u₁ u₂ => node (scale c u₁) (scale c u₂)

def hadamardMul : {k : Nat} → DyadicVec k → DyadicVec k → DyadicVec k
  | 0, leaf x, leaf y => leaf (x * y)
  | _ + 1, node u₁ u₂, node v₁ v₂ => node (hadamardMul u₁ v₁) (hadamardMul u₂ v₂)

def innerProd : {k : Nat} → DyadicVec k → DyadicVec k → Int
  | 0, leaf x, leaf y => x * y
  | _ + 1, node u₁ u₂, node v₁ v₂ => innerProd u₁ v₁ + innerProd u₂ v₂

def energy {k : Nat} (v : DyadicVec k) : Int :=
  innerProd v v

def l1Norm : {k : Nat} → DyadicVec k → Nat
  | 0, leaf x => x.natAbs
  | _ + 1, node u₁ u₂ => l1Norm u₁ + l1Norm u₂

def lInfNorm : {k : Nat} → DyadicVec k → Nat
  | 0, leaf x => x.natAbs
  | _ + 1, node u₁ u₂ => max (lInfNorm u₁) (lInfNorm u₂)

def support : {k : Nat} → DyadicVec k → Nat
  | 0, leaf x => if x = 0 then 0 else 1
  | _ + 1, node u₁ u₂ => support u₁ + support u₂

/-- Recursive butterfly Walsh-Hadamard transform H_k on Z^(2^k). -/
def wht : {k : Nat} → DyadicVec k → DyadicVec k
  | 0, leaf x => leaf x
  | _ + 1, node u₁ u₂ =>
      let w₁ := wht u₁
      let w₂ := wht u₂
      node (add w₁ w₂) (sub w₁ w₂)

/-- Recursive dyadic XOR-convolution (u *_\oplus v)_t = sum_s u_s v_{s xor t}. -/
def xorConv : {k : Nat} → DyadicVec k → DyadicVec k → DyadicVec k
  | 0, leaf x, leaf y => leaf (x * y)
  | _ + 1, node u₁ u₂, node v₁ v₂ =>
      node (add (xorConv u₁ v₁) (xorConv u₂ v₂))
           (add (xorConv u₁ v₂) (xorConv u₂ v₁))

theorem add_sub_cancel_pair {k : Nat} (u v : DyadicVec k) :
    add (add u v) (sub u v) = scale 2 u := by
  induction u with
  | leaf x => cases v; simp [add, sub, scale]; omega
  | node u₁ u₂ ih₁ ih₂ => cases v; simp [add, sub, scale, ih₁, ih₂]

theorem sub_add_sub_pair {k : Nat} (u v : DyadicVec k) :
    sub (add u v) (sub u v) = scale 2 v := by
  induction u with
  | leaf x => cases v; simp [add, sub, scale]; omega
  | node u₁ u₂ ih₁ ih₂ => cases v; simp [add, sub, scale, ih₁, ih₂]

theorem scale_scale {k : Nat} (a b : Int) (v : DyadicVec k) :
    scale a (scale b v) = scale (a * b) v := by
  induction v with
  | leaf x => simp [scale, Int.mul_assoc]
  | node v₁ v₂ ih₁ ih₂ => simp [scale, ih₁, ih₂]

theorem wht_add {k : Nat} (u v : DyadicVec k) :
    wht (add u v) = add (wht u) (wht v) := by
  induction u with
  | leaf x => cases v; simp [wht, add]
  | node u₁ u₂ ih₁ ih₂ =>
      cases v with | node v₁ v₂ =>
      simp only [add, wht, ih₁, ih₂]
      have h1 : ∀ {m : Nat} (a b c d : DyadicVec m),
          add (add a b) (add c d) = add (add a c) (add b d) := by
        intro m a; induction a with
        | leaf x => intro b c d; cases b; cases c; cases d; simp [add]; omega
        | node a₁ a₂ h₁ h₂ => intro b c d; cases b; cases c; cases d; simp [add, h₁, h₂]
      have h2 : ∀ {m : Nat} (a b c d : DyadicVec m),
          sub (add a b) (add c d) = add (sub a c) (sub b d) := by
        intro m a; induction a with
        | leaf x => intro b c d; cases b; cases c; cases d; simp [add, sub]; omega
        | node a₁ a₂ h₁ h₂ => intro b c d; cases b; cases c; cases d; simp [add, sub, h₁, h₂]
      rw [h1, h2]

theorem wht_sub {k : Nat} (u v : DyadicVec k) :
    wht (sub u v) = sub (wht u) (wht v) := by
  induction u with
  | leaf x => cases v; simp [wht, sub]
  | node u₁ u₂ ih₁ ih₂ =>
      cases v with | node v₁ v₂ =>
      simp only [sub, wht, ih₁, ih₂]
      have h1 : ∀ {m : Nat} (a b c d : DyadicVec m),
          add (sub a b) (sub c d) = sub (add a c) (add b d) := by
        intro m a; induction a with
        | leaf x => intro b c d; cases b; cases c; cases d; simp [add, sub]; omega
        | node a₁ a₂ h₁ h₂ => intro b c d; cases b; cases c; cases d; simp [add, sub, h₁, h₂]
      have h2 : ∀ {m : Nat} (a b c d : DyadicVec m),
          sub (sub a b) (sub c d) = sub (sub a c) (sub b d) := by
        intro m a; induction a with
        | leaf x => intro b c d; cases b; cases c; cases d; simp [sub]; omega
        | node a₁ a₂ h₁ h₂ => intro b c d; cases b; cases c; cases d; simp [sub, h₁, h₂]
      rw [h1, h2]

theorem wht_scale {k : Nat} (c : Int) (v : DyadicVec k) :
    wht (scale c v) = scale c (wht v) := by
  induction v with
  | leaf x => simp [wht, scale]
  | node v₁ v₂ ih₁ ih₂ =>
      simp only [scale, wht, ih₁, ih₂]
      have hadd : ∀ {m : Nat} (a b : DyadicVec m),
          add (scale c a) (scale c b) = scale c (add a b) := by
        intro m a; induction a with
        | leaf x => intro b; cases b; simp [add, scale, Int.mul_add]
        | node a₁ a₂ h₁ h₂ => intro b; cases b; simp [add, scale, h₁, h₂]
      have hsub : ∀ {m : Nat} (a b : DyadicVec m),
          sub (scale c a) (scale c b) = scale c (sub a b) := by
        intro m a; induction a with
        | leaf x => intro b; cases b; simp [sub, scale, Int.mul_sub]
        | node a₁ a₂ h₁ h₂ => intro b; cases b; simp [sub, scale, h₁, h₂]
      rw [hadd, hsub]

/-- Theorem 1.1: Exact arbitrary-depth Walsh-Hadamard involution H_k(H_k(v)) = 2^k v. -/
theorem wht_involution {k : Nat} (v : DyadicVec k) :
    wht (wht v) = scale ((2 ^ k : Nat) : Int) v := by
  induction v with
  | leaf x => simp [wht, scale]
  | @node m v₁ v₂ ih₁ ih₂ =>
      simp only [wht, wht_add, wht_sub, ih₁, ih₂]
      rw [add_sub_cancel_pair, sub_add_sub_pair, scale_scale, scale_scale]
      rw [← nat_pow_two_int m]
      rfl

theorem innerProd_butterfly {k : Nat} (a b c d : DyadicVec k) :
    innerProd (add a b) (add c d) + innerProd (sub a b) (sub c d) =
    2 * (innerProd a c + innerProd b d) := by
  induction a with
  | leaf x =>
      cases b; cases c; cases d
      simp only [add, sub, innerProd]
      have h : ∀ p q r s : Int, (p + q) * (r + s) + (p - q) * (r - s) = 2 * (p * r + q * s) := by
        intro p q r s
        have h1 : (p + q) * (r + s) = p * r + p * s + q * r + q * s := by
          rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
        have h2 : (p - q) * (r - s) = p * r - p * s - q * r + q * s := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
        rw [h1, h2]; omega
      exact h _ _ _ _
  | node a₁ a₂ ih₁ ih₂ =>
      cases b with | node b₁ b₂ =>
      cases c with | node c₁ c₂ =>
      cases d with | node d₁ d₂ =>
      simp only [add, sub, innerProd]
      have e1 := ih₁ b₁ c₁ d₁
      have e2 := ih₂ b₂ c₂ d₂
      omega

/-- Theorem 1.2: Exact arbitrary-depth Walsh-Hadamard polarization <H_k u, H_k v> = 2^k <u, v>. -/
theorem wht_polarization {k : Nat} (u v : DyadicVec k) :
    innerProd (wht u) (wht v) = ((2 ^ k : Nat) : Int) * innerProd u v := by
  induction u with
  | leaf x => cases v; simp [wht, innerProd]
  | @node m u₁ u₂ ih₁ ih₂ =>
      cases v with | node v₁ v₂ =>
      simp only [wht, innerProd]
      rw [innerProd_butterfly, ih₁, ih₂, nat_pow_two_int m]
      rw [← Int.mul_add, ← Int.mul_assoc]

/-- Theorem 1.3: Exact arbitrary-depth Parseval energy isometry ||H_k v||_2^2 = 2^k ||v||_2^2. -/
theorem wht_parseval {k : Nat} (v : DyadicVec k) :
    energy (wht v) = ((2 ^ k : Nat) : Int) * energy v :=
  wht_polarization v v

/-- Theorem 1.4: Exact arbitrary-depth dyadic XOR-convolution theorem H_k(u *_\oplus v) = H_k u \odot H_k v. -/
theorem wht_xor_convolution {k : Nat} (u v : DyadicVec k) :
    wht (xorConv u v) = hadamardMul (wht u) (wht v) := by
  induction u with
  | leaf x => cases v; simp [xorConv, wht, hadamardMul]
  | node u₁ u₂ ih₁ ih₂ =>
      cases v with | node v₁ v₂ =>
      simp only [xorConv, wht, hadamardMul, wht_add, ih₁, ih₂]
      have hplus : ∀ {m : Nat} (a b c d : DyadicVec m),
          add (add (hadamardMul a c) (hadamardMul b d))
              (add (hadamardMul a d) (hadamardMul b c)) =
          hadamardMul (add a b) (add c d) := by
        intro m a; induction a with
        | leaf x =>
            intro b c d; cases b; cases c; cases d
            simp only [add, hadamardMul]
            congr 1
            rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
        | node a₁ a₂ h₁ h₂ =>
            intro b c d; cases b; cases c; cases d
            simp [add, hadamardMul, h₁, h₂]
      have hminus : ∀ {m : Nat} (a b c d : DyadicVec m),
          sub (add (hadamardMul a c) (hadamardMul b d))
              (add (hadamardMul a d) (hadamardMul b c)) =
          hadamardMul (sub a b) (sub c d) := by
        intro m a; induction a with
        | leaf x =>
            intro b c d; cases b; cases c; cases d
            simp only [add, sub, hadamardMul]
            congr 1
            rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
        | node a₁ a₂ h₁ h₂ =>
            intro b c d; cases b; cases c; cases d
            simp [add, sub, hadamardMul, h₁, h₂]
      rw [hplus, hminus]

/-! Uncertainty inequalities for arbitrary depth k -/

theorem lInfNorm_add_le {k : Nat} (u v : DyadicVec k) :
    lInfNorm (add u v) ≤ lInfNorm u + lInfNorm v := by
  induction u with
  | leaf x => cases v; simp [add, lInfNorm]; omega
  | node u₁ u₂ ih₁ ih₂ =>
      cases v with | node v₁ v₂ =>
      simp only [add, lInfNorm]
      exact Nat.max_le.mpr
        ⟨Nat.le_trans (ih₁ v₁) (Nat.add_le_add (Nat.le_max_left _ _) (Nat.le_max_left _ _)),
         Nat.le_trans (ih₂ v₂) (Nat.add_le_add (Nat.le_max_right _ _) (Nat.le_max_right _ _))⟩

theorem lInfNorm_sub_le {k : Nat} (u v : DyadicVec k) :
    lInfNorm (sub u v) ≤ lInfNorm u + lInfNorm v := by
  induction u with
  | leaf x => cases v; simp [sub, lInfNorm]; omega
  | node u₁ u₂ ih₁ ih₂ =>
      cases v with | node v₁ v₂ =>
      simp only [sub, lInfNorm]
      exact Nat.max_le.mpr
        ⟨Nat.le_trans (ih₁ v₁) (Nat.add_le_add (Nat.le_max_left _ _) (Nat.le_max_left _ _)),
         Nat.le_trans (ih₂ v₂) (Nat.add_le_add (Nat.le_max_right _ _) (Nat.le_max_right _ _))⟩

theorem lInfNorm_scale {k : Nat} (c : Nat) (v : DyadicVec k) :
    lInfNorm (scale (c : Int) v) = c * lInfNorm v := by
  induction v with
  | leaf x => simp [scale, lInfNorm, Int.natAbs_mul]
  | node v₁ v₂ ih₁ ih₂ =>
      simp only [scale, lInfNorm, ih₁, ih₂]
      exact (nat_mul_max_left c (lInfNorm v₁) (lInfNorm v₂)).symm

/-- Hausdorff-Young l_inf(H_k v) <= l_1(v) for all k. -/
theorem wht_lInf_le_l1 {k : Nat} (v : DyadicVec k) :
    lInfNorm (wht v) ≤ l1Norm v := by
  induction v with
  | leaf x => simp [wht, lInfNorm, l1Norm]
  | node v₁ v₂ ih₁ ih₂ =>
      simp only [wht, lInfNorm, l1Norm]
      have hsum : lInfNorm (wht v₁) + lInfNorm (wht v₂) ≤ l1Norm v₁ + l1Norm v₂ :=
        Nat.add_le_add ih₁ ih₂
      exact Nat.max_le.mpr
        ⟨Nat.le_trans (lInfNorm_add_le (wht v₁) (wht v₂)) hsum,
         Nat.le_trans (lInfNorm_sub_le (wht v₁) (wht v₂)) hsum⟩

theorem l1_le_support_mul_lInf {k : Nat} (v : DyadicVec k) :
    l1Norm v ≤ support v * lInfNorm v := by
  induction v with
  | leaf x =>
      by_cases hx : x = 0
      · subst hx; simp [l1Norm, support, lInfNorm]
      · simp [l1Norm, support, lInfNorm, hx]
  | node v₁ v₂ ih₁ ih₂ =>
      simp only [l1Norm, support, lInfNorm]
      have h1 : l1Norm v₁ ≤ support v₁ * max (lInfNorm v₁) (lInfNorm v₂) :=
        Nat.le_trans ih₁ (Nat.mul_le_mul_left _ (Nat.le_max_left _ _))
      have h2 : l1Norm v₂ ≤ support v₂ * max (lInfNorm v₁) (lInfNorm v₂) :=
        Nat.le_trans ih₂ (Nat.mul_le_mul_left _ (Nat.le_max_right _ _))
      rw [Nat.add_mul]
      exact Nat.add_le_add h1 h2

theorem energy_nonneg {k : Nat} (v : DyadicVec k) : 0 ≤ energy v := by
  induction v with
  | leaf x => exact int_sq_nonneg x
  | node v₁ v₂ ih₁ ih₂ =>
      simp only [energy, innerProd] at *
      omega

theorem energy_le_l1_mul_lInf {k : Nat} (v : DyadicVec k) :
    energy v ≤ ((l1Norm v * lInfNorm v : Nat) : Int) := by
  induction v with
  | leaf x =>
      simp only [energy, innerProd, l1Norm, lInfNorm]
      have h : x * x = ((x.natAbs * x.natAbs : Nat) : Int) := by
        cases x with
        | ofNat n => simp
        | negSucc n =>
            show Int.negSucc n * Int.negSucc n = (((n + 1) * (n + 1) : Nat) : Int)
            rw [Int.negSucc_mul_negSucc]
            rfl
      omega
  | node v₁ v₂ ih₁ ih₂ =>
      simp only [energy, innerProd, l1Norm, lInfNorm] at *
      have h1 : l1Norm v₁ * lInfNorm v₁ ≤ l1Norm v₁ * max (lInfNorm v₁) (lInfNorm v₂) :=
        Nat.mul_le_mul_left _ (Nat.le_max_left _ _)
      have h2 : l1Norm v₂ * lInfNorm v₂ ≤ l1Norm v₂ * max (lInfNorm v₁) (lInfNorm v₂) :=
        Nat.mul_le_mul_left _ (Nat.le_max_right _ _)
      have hsum : (l1Norm v₁ + l1Norm v₂) * max (lInfNorm v₁) (lInfNorm v₂) =
          l1Norm v₁ * max (lInfNorm v₁) (lInfNorm v₂) +
          l1Norm v₂ * max (lInfNorm v₁) (lInfNorm v₂) := Nat.add_mul _ _ _
      omega

/-- Theorem 1.5 (Exact l1-Energy Uncertainty Principle for all k):
    ||v||_1 * ||H_k v||_1 >= 2^k * ||v||_2^2. -/
theorem wht_l1_energy_uncertainty {k : Nat} (v : DyadicVec k) :
    ((2 ^ k : Nat) : Int) * energy v ≤ ((l1Norm v * l1Norm (wht v) : Nat) : Int) := by
  rw [← wht_parseval v]
  have h1 := energy_le_l1_mul_lInf (wht v)
  have h2 := wht_lInf_le_l1 v
  have h3 : l1Norm (wht v) * lInfNorm (wht v) ≤ l1Norm (wht v) * l1Norm v :=
    Nat.mul_le_mul_left _ h2
  rw [Nat.mul_comm (l1Norm (wht v)) (l1Norm v)] at h3
  omega

theorem lInfNorm_pos_of_wht_pos {k : Nat} (v : DyadicVec k) (hv : 0 < lInfNorm v) :
    0 < lInfNorm (wht v) := by
  have h1 : lInfNorm (wht (wht v)) = 2 ^ k * lInfNorm v := by
    rw [wht_involution v]; exact lInfNorm_scale (2 ^ k) v
  have h2 : lInfNorm (wht (wht v)) ≤ l1Norm (wht v) := wht_lInf_le_l1 (wht v)
  have h3 : l1Norm (wht v) ≤ support (wht v) * lInfNorm (wht v) := l1_le_support_mul_lInf (wht v)
  have hpos : 0 < 2 ^ k * lInfNorm v := Nat.mul_pos (Nat.pow_pos (by decide)) hv
  have hprod : 0 < support (wht v) * lInfNorm (wht v) := by omega
  exact Nat.pos_of_mul_pos_left hprod

/-- Theorem 1.6 (Exact Donoho-Stark Uncertainty Principle for all k):
    For any nonzero v in Z^(2^k), ||v||_0 * ||H_k v||_0 >= 2^k. -/
theorem wht_donoho_stark_uncertainty {k : Nat} (v : DyadicVec k) (hv : 0 < lInfNorm v) :
    2 ^ k ≤ support v * support (wht v) := by
  have hw : 0 < lInfNorm (wht v) := lInfNorm_pos_of_wht_pos v hv
  have hA : lInfNorm (wht v) ≤ support v * lInfNorm v :=
    Nat.le_trans (wht_lInf_le_l1 v) (l1_le_support_mul_lInf v)
  have hB : 2 ^ k * lInfNorm v ≤ support (wht v) * lInfNorm (wht v) := by
    have hinv : lInfNorm (wht (wht v)) = 2 ^ k * lInfNorm v := by
      rw [wht_involution v]; exact lInfNorm_scale (2 ^ k) v
    rw [← hinv]
    exact Nat.le_trans (wht_lInf_le_l1 (wht v)) (l1_le_support_mul_lInf (wht v))
  have hmul : (2 ^ k * lInfNorm v) * lInfNorm (wht v) ≤
      (support (wht v) * lInfNorm (wht v)) * (support v * lInfNorm v) :=
    Nat.mul_le_mul hB hA
  have hre1 : (2 ^ k * lInfNorm v) * lInfNorm (wht v) =
      2 ^ k * (lInfNorm v * lInfNorm (wht v)) := by rw [Nat.mul_assoc]
  have hre2 : (support (wht v) * lInfNorm (wht v)) * (support v * lInfNorm v) =
      (support v * support (wht v)) * (lInfNorm v * lInfNorm (wht v)) := by
    calc (support (wht v) * lInfNorm (wht v)) * (support v * lInfNorm v)
        = support (wht v) * (lInfNorm (wht v) * (support v * lInfNorm v)) := by rw [Nat.mul_assoc]
      _ = support (wht v) * (support v * (lInfNorm v * lInfNorm (wht v))) := by
            congr 1
            rw [Nat.mul_comm (lInfNorm (wht v)), Nat.mul_assoc, Nat.mul_comm (lInfNorm v)]
      _ = (support v * support (wht v)) * (lInfNorm v * lInfNorm (wht v)) := by
            rw [← Nat.mul_assoc, Nat.mul_comm (support (wht v))]
  rw [hre1, hre2] at hmul
  exact Nat.le_of_mul_le_mul_right hmul (Nat.mul_pos hv hw)

end DyadicVec

/-! Exact Rectangular M x N Transposition Involution & 2D Dyadic Block Factorization -/

def rectTranspose (M N idx : Nat) : Nat :=
  (idx % N) * M + idx / N

/-- Theorem 1.7: Exact M x N row-major transposition range bound and involution T_{N,M} o T_{M,N} = id. -/
theorem rectTranspose_involution (M N idx : Nat) (hM : 0 < M) (hN : 0 < N)
    (hidx : idx < M * N) :
    rectTranspose M N idx < N * M ∧
    rectTranspose N M (rectTranspose M N idx) = idx := by
  unfold rectTranspose
  have hq : idx / N < M := Nat.div_lt_of_lt_mul (by rwa [Nat.mul_comm])
  have hr : idx % N < N := Nat.mod_lt idx hN
  have hbound : (idx % N) * M + idx / N < N * M := by
    have hle : idx % N + 1 ≤ N := hr
    have hmul : (idx % N + 1) * M ≤ N * M := Nat.mul_le_mul_right M hle
    rw [Nat.add_mul, Nat.one_mul] at hmul
    omega
  have hmod : ((idx % N) * M + idx / N) % M = idx / N := by
    rw [Nat.mul_comm (idx % N) M, Nat.mul_add_mod, Nat.mod_eq_of_lt hq]
  have hdiv : ((idx % N) * M + idx / N) / M = idx % N := by
    rw [Nat.mul_comm (idx % N) M, Nat.mul_add_div hM, Nat.div_eq_of_lt hq, Nat.add_zero]
  refine ⟨hbound, ?_⟩
  rw [hmod, hdiv, Nat.mul_comm (idx / N) N]
  exact Nat.div_add_mod idx N

/-- Nested dyadic 2D matrix of shape 2^a x 2^b with definitional flattening into DyadicVec (b + a). -/
inductive DyadicMat : Nat → Nat → Type
  | rowLeaf {b : Nat} : DyadicVec b → DyadicMat 0 b
  | rowNode {a b : Nat} : DyadicMat a b → DyadicMat a b → DyadicMat (a + 1) b

namespace DyadicMat

def flatten : {a b : Nat} → DyadicMat a b → DyadicVec (b + a)
  | 0, _, rowLeaf v => v
  | _ + 1, _, rowNode m₁ m₂ => DyadicVec.node (flatten m₁) (flatten m₂)

def mapRows {a b : Nat} (f : DyadicVec b → DyadicVec b) : DyadicMat a b → DyadicMat a b
  | rowLeaf v => rowLeaf (f v)
  | rowNode m₁ m₂ => rowNode (mapRows f m₁) (mapRows f m₂)

def addMat : {a b : Nat} → DyadicMat a b → DyadicMat a b → DyadicMat a b
  | 0, _, rowLeaf u, rowLeaf v => rowLeaf (DyadicVec.add u v)
  | _ + 1, _, rowNode m₁ m₂, rowNode n₁ n₂ => rowNode (addMat m₁ n₁) (addMat m₂ n₂)

def subMat : {a b : Nat} → DyadicMat a b → DyadicMat a b → DyadicMat a b
  | 0, _, rowLeaf u, rowLeaf v => rowLeaf (DyadicVec.sub u v)
  | _ + 1, _, rowNode m₁ m₂, rowNode n₁ n₂ => rowNode (subMat m₁ n₁) (subMat m₂ n₂)

def whtCols : {a b : Nat} → DyadicMat a b → DyadicMat a b
  | 0, _, rowLeaf v => rowLeaf v
  | _ + 1, _, rowNode m₁ m₂ =>
      let w₁ := whtCols m₁
      let w₂ := whtCols m₂
      rowNode (addMat w₁ w₂) (subMat w₁ w₂)

theorem flatten_addMat {a b : Nat} (m n : DyadicMat a b) :
    flatten (addMat m n) = DyadicVec.add (flatten m) (flatten n) := by
  induction m with
  | rowLeaf u => cases n; rfl
  | rowNode m₁ m₂ ih₁ ih₂ =>
      cases n with | rowNode n₁ n₂ =>
      simp only [flatten, addMat, DyadicVec.add, ih₁, ih₂]

theorem flatten_subMat {a b : Nat} (m n : DyadicMat a b) :
    flatten (subMat m n) = DyadicVec.sub (flatten m) (flatten n) := by
  induction m with
  | rowLeaf u => cases n; rfl
  | rowNode m₁ m₂ ih₁ ih₂ =>
      cases n with | rowNode n₁ n₂ =>
      simp only [flatten, subMat, DyadicVec.sub, ih₁, ih₂]

/-- Theorem 1.8(a) (Transpose-Free 2D Cooley-Tukey WHT Factorization):
    H_{b+a}(flatten M) = flatten (whtCols (mapRows H_b M)) for all a, b in N. -/
theorem wht_block_factorization {a b : Nat} (m : DyadicMat a b) :
    DyadicVec.wht (flatten m) = flatten (whtCols (mapRows DyadicVec.wht m)) := by
  induction m with
  | rowLeaf v => rfl
  | rowNode m₁ m₂ ih₁ ih₂ =>
      simp only [flatten, mapRows, whtCols, DyadicVec.wht, ih₁, ih₂]
      rw [← flatten_addMat, ← flatten_subMat]

/-- Convert a length-2^b vector into a 2^b x 1 dyadic column matrix. -/
def ofVecCol : {b : Nat} → DyadicVec b → DyadicMat b 0
  | 0, DyadicVec.leaf x => rowLeaf (DyadicVec.leaf x)
  | _ + 1, DyadicVec.node u v => rowNode (ofVecCol u) (ofVecCol v)

/-- Zip two 2^b x 2^a dyadic matrices column-wise into a 2^b x 2^(a+1) matrix. -/
def zipCols : {b a : Nat} → DyadicMat b a → DyadicMat b a → DyadicMat b (a + 1)
  | 0, _, rowLeaf u, rowLeaf v => rowLeaf (DyadicVec.node u v)
  | _ + 1, _, rowNode m₁ m₂, rowNode n₁ n₂ => rowNode (zipCols m₁ n₁) (zipCols m₂ n₂)

/-- Structural dyadic matrix transposition T : DyadicMat a b -> DyadicMat b a. -/
def transpose : {a b : Nat} → DyadicMat a b → DyadicMat b a
  | 0, _, rowLeaf v => ofVecCol v
  | _ + 1, _, rowNode m₁ m₂ => zipCols (transpose m₁) (transpose m₂)

theorem transpose_ofVecCol {b : Nat} (v : DyadicVec b) :
    transpose (ofVecCol v) = rowLeaf v := by
  induction v with
  | leaf x => rfl
  | node u w ihu ihw =>
      simp only [ofVecCol, transpose, ihu, ihw, zipCols]

theorem transpose_zipCols {b a : Nat} (x y : DyadicMat b a) :
    transpose (zipCols x y) = rowNode (transpose x) (transpose y) := by
  induction x with
  | rowLeaf u =>
      cases y with | rowLeaf v => rfl
  | rowNode x₁ x₂ ih₁ ih₂ =>
      cases y with | rowNode y₁ y₂ =>
      simp only [zipCols, transpose, ih₁, ih₂]

/-- Theorem 1.8(b) (Structural Dyadic Matrix Transposition Involution):
    transpose (transpose m) = m for all a, b in N and all m : DyadicMat a b. -/
theorem transpose_involution {a b : Nat} (m : DyadicMat a b) :
    transpose (transpose m) = m := by
  induction m with
  | rowLeaf v => exact transpose_ofVecCol v
  | rowNode m₁ m₂ ih₁ ih₂ =>
      simp only [transpose, transpose_zipCols, ih₁, ih₂]

theorem zipCols_addMat {b a : Nat} (a₁ b₁ a₂ b₂ : DyadicMat b a) :
    zipCols (addMat a₁ b₁) (addMat a₂ b₂) = addMat (zipCols a₁ a₂) (zipCols b₁ b₂) := by
  induction a₁ with
  | rowLeaf p => cases b₁; cases a₂; cases b₂; rfl
  | rowNode p₁ p₂ ih₁ ih₂ =>
      cases b₁; cases a₂; cases b₂
      simp only [zipCols, addMat, ih₁, ih₂]

theorem zipCols_subMat {b a : Nat} (a₁ b₁ a₂ b₂ : DyadicMat b a) :
    zipCols (subMat a₁ b₁) (subMat a₂ b₂) = subMat (zipCols a₁ a₂) (zipCols b₁ b₂) := by
  induction a₁ with
  | rowLeaf p => cases b₁; cases a₂; cases b₂; rfl
  | rowNode p₁ p₂ ih₁ ih₂ =>
      cases b₁; cases a₂; cases b₂
      simp only [zipCols, subMat, ih₁, ih₂]

theorem transpose_addMat {a b : Nat} (x y : DyadicMat a b) :
    transpose (addMat x y) = addMat (transpose x) (transpose y) := by
  induction x with
  | rowLeaf u =>
      cases y with | rowLeaf v =>
      simp only [addMat, transpose]
      induction u with
      | leaf p => cases v; rfl
      | node u₁ u₂ ih₁ ih₂ =>
          cases v with | node v₁ v₂ =>
          simp only [DyadicVec.add, ofVecCol, addMat, ih₁, ih₂]
  | rowNode x₁ x₂ ih₁ ih₂ =>
      cases y with | rowNode y₁ y₂ =>
      simp only [addMat, transpose, ih₁, ih₂, zipCols_addMat]

theorem transpose_subMat {a b : Nat} (x y : DyadicMat a b) :
    transpose (subMat x y) = subMat (transpose x) (transpose y) := by
  induction x with
  | rowLeaf u =>
      cases y with | rowLeaf v =>
      simp only [subMat, transpose]
      induction u with
      | leaf p => cases v; rfl
      | node u₁ u₂ ih₁ ih₂ =>
          cases v with | node v₁ v₂ =>
          simp only [DyadicVec.sub, ofVecCol, subMat, ih₁, ih₂]
  | rowNode x₁ x₂ ih₁ ih₂ =>
      cases y with | rowNode y₁ y₂ =>
      simp only [subMat, transpose, ih₁, ih₂, zipCols_subMat]

theorem mapRows_wht_ofVecCol {b : Nat} (v : DyadicVec b) :
    mapRows DyadicVec.wht (ofVecCol v) = ofVecCol v := by
  induction v with
  | leaf x => rfl
  | node u w ihu ihw =>
      simp only [ofVecCol, mapRows, ihu, ihw]

theorem mapRows_wht_zipCols {b a : Nat} (x y : DyadicMat b a) :
    mapRows DyadicVec.wht (zipCols x y) =
      zipCols (addMat (mapRows DyadicVec.wht x) (mapRows DyadicVec.wht y))
              (subMat (mapRows DyadicVec.wht x) (mapRows DyadicVec.wht y)) := by
  induction x with
  | rowLeaf u =>
      cases y with | rowLeaf v => rfl
  | rowNode x₁ x₂ ih₁ ih₂ =>
      cases y with | rowNode y₁ y₂ =>
      simp only [zipCols, mapRows, addMat, subMat, ih₁, ih₂]

theorem whtCols_eq_transpose_mapRows {a b : Nat} (m : DyadicMat a b) :
    whtCols m = transpose (mapRows DyadicVec.wht (transpose m)) := by
  induction m with
  | rowLeaf v =>
      simp only [whtCols, transpose, mapRows_wht_ofVecCol, transpose_ofVecCol]
  | rowNode m₁ m₂ ih₁ ih₂ =>
      simp only [whtCols, transpose, mapRows_wht_zipCols, transpose_zipCols,
                 transpose_addMat, transpose_subMat, ih₁, ih₂]

/-- Theorem 1.8(c) (Full Transpose-Based 2D Cooley-Tukey WHT Factorization):
    H_{b+a}(flatten m) = flatten (transpose (mapRows H_a (transpose (mapRows H_b m))))
    for all a, b in N and all m : DyadicMat a b. -/
theorem wht_transpose_factorization {a b : Nat} (m : DyadicMat a b) :
    DyadicVec.wht (flatten m) =
      flatten (transpose (mapRows DyadicVec.wht (transpose (mapRows DyadicVec.wht m)))) := by
  rw [wht_block_factorization, whtCols_eq_transpose_mapRows]

end DyadicMat

/-! ============================================================================
    PILLAR 2: ARBITRARY-k PAIRWISE-COPRIME CRT, DYNAMIC RANGE & MERSENNE GCD
    ============================================================================ -/

/-- Constructive extended Euclidean algorithm returning (u, v) with a*u + b*v = gcd(a, b). -/
def extGcd : Nat → Nat → Int × Int
  | 0, _ => (0, 1)
  | a + 1, b =>
      let (u', v') := extGcd (b % (a + 1)) (a + 1)
      (v' - ((b / (a + 1) : Nat) : Int) * u', u')
termination_by a _ => a
decreasing_by exact Nat.mod_lt b (Nat.succ_pos a)

theorem extGcd_bezout (a b : Nat) :
    (a : Int) * (extGcd a b).1 + (b : Int) * (extGcd a b).2 = (Nat.gcd a b : Int) := by
  match a with
  | 0 => simp [extGcd]
  | k + 1 =>
      have hlt : b % (k + 1) < k + 1 := Nat.mod_lt b (Nat.succ_pos k)
      have hrec := extGcd_bezout (b % (k + 1)) (k + 1)
      simp only [extGcd]
      have hgcd : Nat.gcd (k + 1) b = Nat.gcd (b % (k + 1)) (k + 1) := by
        rw [Nat.gcd_rec]
      rw [hgcd, ← hrec]
      have hdiv : (b : Int) =
          ((b / (k + 1) : Nat) : Int) * ((k + 1 : Nat) : Int) + ((b % (k + 1) : Nat) : Int) := by
        have := Nat.div_add_mod b (k + 1)
        have h1 : (b : Int) = (((k + 1) * (b / (k + 1)) + b % (k + 1) : Nat) : Int) := by
          rw [this]
        rw [Int.natCast_add, Int.natCast_mul, Int.mul_comm] at h1
        exact h1
      generalize extGcd (b % (k + 1)) (k + 1) = p at *
      rcases p with ⟨u', v'⟩
      simp only
      rw [Int.mul_sub]
      have hm : (b : Int) * u' =
          ((b / (k + 1) : Nat) : Int) * ((k + 1 : Nat) : Int) * u' + ((b % (k + 1) : Nat) : Int) * u' := by
        calc (b : Int) * u'
            = (((b / (k + 1) : Nat) : Int) * ((k + 1 : Nat) : Int) + ((b % (k + 1) : Nat) : Int)) * u' := by
                rw [hdiv]
          _ = ((b / (k + 1) : Nat) : Int) * ((k + 1 : Nat) : Int) * u' + ((b % (k + 1) : Nat) : Int) * u' :=
                Int.add_mul _ _ _
      rw [hm]
      have hassoc : ((k + 1 : Nat) : Int) * (((b / (k + 1) : Nat) : Int) * u') =
          ((b / (k + 1) : Nat) : Int) * ((k + 1 : Nat) : Int) * u' := by
        rw [← Int.mul_assoc, Int.mul_comm ((k + 1 : Nat) : Int)]
      rw [hassoc]
      omega
termination_by a
decreasing_by exact Nat.mod_lt b (Nat.succ_pos k)

def listProd : List Nat → Nat
  | [] => 1
  | m :: ms => m * listProd ms

def AllPos : List Nat → Prop
  | [] => True
  | m :: ms => 0 < m ∧ AllPos ms

def CoprimeToAll (m : Nat) : List Nat → Prop
  | [] => True
  | n :: ns => Nat.gcd m n = 1 ∧ CoprimeToAll m ns

def PairwiseCoprime : List Nat → Prop
  | [] => True
  | m :: ms => CoprimeToAll m ms ∧ PairwiseCoprime ms

theorem listProd_pos {ms : List Nat} (h : AllPos ms) : 0 < listProd ms := by
  induction ms with
  | nil => simp [listProd]
  | cons m ms ih => exact Nat.mul_pos h.1 (ih h.2)

theorem gcd_mul_right_eq_one {a b c : Nat} (hb : Nat.gcd a b = 1) (hc : Nat.gcd a c = 1) :
    Nat.gcd a (b * c) = 1 := by
  have h1 : (a : Int) * (extGcd a b).1 + (b : Int) * (extGcd a b).2 = 1 := by
    simpa [hb] using extGcd_bezout a b
  have h2 : (a : Int) * (extGcd a c).1 + (c : Int) * (extGcd a c).2 = 1 := by
    simpa [hc] using extGcd_bezout a c
  have hda : Nat.gcd a (b * c) ∣ a := Nat.gcd_dvd_left a (b * c)
  have hdbc : Nat.gcd a (b * c) ∣ b * c := Nat.gcd_dvd_right a (b * c)
  generalize hd_eq : Nat.gcd a (b * c) = d at hda hdbc
  rcases hda with ⟨ka, hka⟩
  rcases hdbc with ⟨kbc, hkbc⟩
  have hprod : ((a : Int) * (extGcd a b).1 + (b : Int) * (extGcd a b).2) *
      ((a : Int) * (extGcd a c).1 + (c : Int) * (extGcd a c).2) = 1 := by
    rw [h1, h2]; rfl
  have ha' : (a : Int) = (d : Int) * (ka : Int) := by
    rw [← Int.natCast_mul, ← hka]
  have hbc' : (b : Int) * (c : Int) = (d : Int) * (kbc : Int) := by
    rw [← Int.natCast_mul, ← Int.natCast_mul, ← hkbc]
  have hd_int : (d : Int) ∣ 1 := by
    let U₁ := (extGcd a b).1
    let V₁ := (extGcd a b).2
    let U₂ := (extGcd a c).1
    let V₂ := (extGcd a c).2
    refine ⟨(ka : Int) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂) +
            (b : Int) * V₁ * ((ka : Int) * U₂) +
            (kbc : Int) * V₁ * V₂, ?_⟩
    have t1 : (a : Int) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂) =
        (d : Int) * ((ka : Int) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂)) := by
      calc (a : Int) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂)
          = ((d : Int) * (ka : Int)) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂) := by rw [ha']
        _ = (d : Int) * ((ka : Int) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂)) := by
              simp only [Int.mul_assoc]
    have t2 : (b : Int) * V₁ * ((a : Int) * U₂) =
        (d : Int) * ((b : Int) * V₁ * ((ka : Int) * U₂)) := by
      calc (b : Int) * V₁ * ((a : Int) * U₂)
          = (b : Int) * V₁ * (((d : Int) * (ka : Int)) * U₂) := by rw [ha']
        _ = (d : Int) * ((b : Int) * V₁ * ((ka : Int) * U₂)) := by
              rw [← Int.mul_assoc, ← Int.mul_assoc, Int.mul_comm ((b : Int) * V₁) (d : Int),
                  Int.mul_assoc, Int.mul_assoc]
    have t3 : (b : Int) * V₁ * ((c : Int) * V₂) =
        (d : Int) * ((kbc : Int) * V₁ * V₂) := by
      calc (b : Int) * V₁ * ((c : Int) * V₂)
          = ((b : Int) * (c : Int)) * V₁ * V₂ := by
              rw [← Int.mul_assoc, Int.mul_assoc (b : Int), Int.mul_comm V₁ (c : Int), ← Int.mul_assoc]
        _ = ((d : Int) * (kbc : Int)) * V₁ * V₂ := by rw [hbc']
        _ = (d : Int) * ((kbc : Int) * V₁ * V₂) := by simp only [Int.mul_assoc]
    calc (1 : Int)
        = ((a : Int) * U₁ + (b : Int) * V₁) * ((a : Int) * U₂ + (c : Int) * V₂) := hprod.symm
      _ = (a : Int) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂) +
          (b : Int) * V₁ * ((a : Int) * U₂ + (c : Int) * V₂) := Int.add_mul _ _ _
      _ = (a : Int) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂) +
          ((b : Int) * V₁ * ((a : Int) * U₂) + (b : Int) * V₁ * ((c : Int) * V₂)) := by
            congr 1; exact Int.mul_add _ _ _
      _ = (d : Int) * ((ka : Int) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂)) +
          ((d : Int) * ((b : Int) * V₁ * ((ka : Int) * U₂)) +
           (d : Int) * ((kbc : Int) * V₁ * V₂)) := by rw [t1, t2, t3]
      _ = (d : Int) * ((ka : Int) * U₁ * ((a : Int) * U₂ + (c : Int) * V₂) +
            (b : Int) * V₁ * ((ka : Int) * U₂) +
            (kbc : Int) * V₁ * V₂) := by
            rw [← Int.mul_add, ← Int.mul_add, Int.add_assoc]
  rcases hd_int with ⟨q, hq⟩
  have hd_nat : d ∣ 1 := by
    refine ⟨q.natAbs, ?_⟩
    have habs := congrArg Int.natAbs hq
    simpa [Int.natAbs_mul] using habs
  exact Nat.eq_one_of_dvd_one hd_nat

theorem gcd_listProd_eq_one {m : Nat} {ms : List Nat} (h : CoprimeToAll m ms) :
    Nat.gcd m (listProd ms) = 1 := by
  induction ms with
  | nil => simp [listProd]
  | cons n ns ih => exact gcd_mul_right_eq_one h.1 (ih h.2)

/-- Two-modulus constructive CRT combiner over Z using extGcd. -/
def crtPair (m₁ m₂ : Nat) (r₁ r₂ : Int) : Int :=
  let (u, v) := extGcd m₁ m₂
  r₁ * v * (m₂ : Int) + r₂ * u * (m₁ : Int)

theorem crtPair_mod_left {m₁ m₂ : Nat} (hcop : Nat.gcd m₁ m₂ = 1) (r₁ r₂ : Int) :
    (m₁ : Int) ∣ (crtPair m₁ m₂ r₁ r₂ - r₁) := by
  unfold crtPair
  have hbez : (m₁ : Int) * (extGcd m₁ m₂).1 + (m₂ : Int) * (extGcd m₁ m₂).2 = 1 := by
    simpa [hcop] using extGcd_bezout m₁ m₂
  refine ⟨(r₂ - r₁) * (extGcd m₁ m₂).1, ?_⟩
  generalize extGcd m₁ m₂ = p at *
  rcases p with ⟨u, v⟩
  simp only at *
  have hv : (m₂ : Int) * v = 1 - (m₁ : Int) * u := by omega
  have h1 : r₁ * v * (m₂ : Int) = r₁ * ((m₂ : Int) * v) := by
    rw [Int.mul_assoc, Int.mul_comm v (m₂ : Int)]
  rw [h1, hv, Int.mul_sub, Int.mul_one, Int.sub_mul]
  have h2 : r₂ * u * (m₁ : Int) = (m₁ : Int) * (r₂ * u) := by rw [Int.mul_comm]
  have h3 : r₁ * ((m₁ : Int) * u) = (m₁ : Int) * (r₁ * u) := by
    rw [← Int.mul_assoc, Int.mul_comm r₁ (m₁ : Int), Int.mul_assoc]
  rw [h2, h3, Int.mul_sub]
  omega

theorem crtPair_mod_right {m₁ m₂ : Nat} (hcop : Nat.gcd m₁ m₂ = 1) (r₁ r₂ : Int) :
    (m₂ : Int) ∣ (crtPair m₁ m₂ r₁ r₂ - r₂) := by
  unfold crtPair
  have hbez : (m₁ : Int) * (extGcd m₁ m₂).1 + (m₂ : Int) * (extGcd m₁ m₂).2 = 1 := by
    simpa [hcop] using extGcd_bezout m₁ m₂
  refine ⟨(r₁ - r₂) * (extGcd m₁ m₂).2, ?_⟩
  generalize extGcd m₁ m₂ = p at *
  rcases p with ⟨u, v⟩
  simp only at *
  have hu : (m₁ : Int) * u = 1 - (m₂ : Int) * v := by omega
  have h1 : r₂ * u * (m₁ : Int) = r₂ * ((m₁ : Int) * u) := by
    rw [Int.mul_assoc, Int.mul_comm u (m₁ : Int)]
  rw [h1, hu, Int.mul_sub, Int.mul_one, Int.sub_mul]
  have h2 : r₁ * v * (m₂ : Int) = (m₂ : Int) * (r₁ * v) := by rw [Int.mul_comm]
  have h3 : r₂ * ((m₂ : Int) * v) = (m₂ : Int) * (r₂ * v) := by
    rw [← Int.mul_assoc, Int.mul_comm r₂ (m₂ : Int), Int.mul_assoc]
  rw [h2, h3, Int.mul_sub]
  omega

def crtReconstructRaw : List (Nat × Int) → Int
  | [] => 0
  | (m, r) :: rest =>
      let xRest := crtReconstructRaw rest
      let mRest := listProd (rest.map Prod.fst)
      crtPair m mRest r xRest

def crtReconstruct (pairs : List (Nat × Int)) : Int :=
  crtReconstructRaw pairs % (listProd (pairs.map Prod.fst) : Int)

def SatisfiesResidues (X : Int) : List (Nat × Int) → Prop
  | [] => True
  | (m, r) :: rest => (m : Int) ∣ (X - r) ∧ SatisfiesResidues X rest

theorem satisfiesResidues_of_dvd_sub {X Y : Int} {pairs : List (Nat × Int)}
    (hdvd : (listProd (pairs.map Prod.fst) : Int) ∣ (Y - X))
    (hX : SatisfiesResidues X pairs) : SatisfiesResidues Y pairs := by
  induction pairs with
  | nil => trivial
  | cons p rest ih =>
      rcases p with ⟨m, r⟩
      simp only [List.map, listProd, Int.natCast_mul] at hdvd
      have hm_div : (m : Int) ∣ (Y - X) :=
        Int.dvd_trans (Int.dvd_mul_right _ _) hdvd
      have hrest_div : (listProd (rest.map Prod.fst) : Int) ∣ (Y - X) :=
        Int.dvd_trans (Int.dvd_mul_left _ _) hdvd
      constructor
      · rcases hm_div with ⟨k1, hk1⟩
        rcases hX.1 with ⟨k2, hk2⟩
        refine ⟨k1 + k2, ?_⟩
        rw [Int.mul_add]; omega
      · exact ih hrest_div hX.2

theorem crtReconstructRaw_satisfies (pairs : List (Nat × Int))
    (hcop : PairwiseCoprime (pairs.map Prod.fst)) :
    SatisfiesResidues (crtReconstructRaw pairs) pairs := by
  induction pairs with
  | nil => trivial
  | cons p rest ih =>
      rcases p with ⟨m, r⟩
      simp only [List.map, PairwiseCoprime] at hcop
      have hgm : Nat.gcd m (listProd (rest.map Prod.fst)) = 1 :=
        gcd_listProd_eq_one hcop.1
      have hrest := ih hcop.2
      simp only [crtReconstructRaw, SatisfiesResidues]
      constructor
      · exact crtPair_mod_left hgm r (crtReconstructRaw rest)
      · exact satisfiesResidues_of_dvd_sub (crtPair_mod_right hgm r (crtReconstructRaw rest)) hrest

/-- Theorem 2.1 (Arbitrary-k Constructive CRT Existence & Canonical Range):
    For any k pairwise-coprime positive moduli, crtReconstruct returns X in [0, M)
    satisfying every residue congruence simultaneously. -/
theorem crtReconstruct_sound (pairs : List (Nat × Int))
    (hpos : AllPos (pairs.map Prod.fst))
    (hcop : PairwiseCoprime (pairs.map Prod.fst)) :
    0 ≤ crtReconstruct pairs ∧
    crtReconstruct pairs < (listProd (pairs.map Prod.fst) : Int) ∧
    SatisfiesResidues (crtReconstruct pairs) pairs := by
  have hMposNat : 0 < listProd (pairs.map Prod.fst) := listProd_pos hpos
  have hMpos : (0 : Int) < (listProd (pairs.map Prod.fst) : Int) := Int.ofNat_lt.mpr hMposNat
  have hmod_nonneg : 0 ≤ crtReconstruct pairs :=
    Int.emod_nonneg _ (Int.ne_of_gt hMpos)
  have hmod_lt : crtReconstruct pairs < (listProd (pairs.map Prod.fst) : Int) :=
    Int.emod_lt_of_pos _ hMpos
  have hdvd : (listProd (pairs.map Prod.fst) : Int) ∣
      (crtReconstruct pairs - crtReconstructRaw pairs) := by
    refine ⟨-(crtReconstructRaw pairs / (listProd (pairs.map Prod.fst) : Int)), ?_⟩
    have hdm := Int.mul_ediv_add_emod (crtReconstructRaw pairs) (listProd (pairs.map Prod.fst) : Int)
    rw [Int.mul_neg]
    unfold crtReconstruct
    omega
  exact ⟨hmod_nonneg, hmod_lt,
    satisfiesResidues_of_dvd_sub hdvd (crtReconstructRaw_satisfies pairs hcop)⟩

theorem int_dvd_mul_of_coprime {a b : Nat} {d : Int} (hcop : Nat.gcd a b = 1)
    (ha : (a : Int) ∣ d) (hb : (b : Int) ∣ d) : ((a * b : Nat) : Int) ∣ d := by
  have hbez : (a : Int) * (extGcd a b).1 + (b : Int) * (extGcd a b).2 = 1 := by
    simpa [hcop] using extGcd_bezout a b
  rcases ha with ⟨ka, hka⟩
  rcases hb with ⟨kb, hkb⟩
  refine ⟨kb * (extGcd a b).1 + ka * (extGcd a b).2, ?_⟩
  have t1 : d * ((a : Int) * (extGcd a b).1) = (a : Int) * (b : Int) * (kb * (extGcd a b).1) := by
    calc d * ((a : Int) * (extGcd a b).1)
        = ((b : Int) * kb) * ((a : Int) * (extGcd a b).1) := by rw [hkb]
      _ = (b : Int) * (kb * ((a : Int) * (extGcd a b).1)) := Int.mul_assoc _ _ _
      _ = (b : Int) * ((kb * (a : Int)) * (extGcd a b).1) := by rw [← Int.mul_assoc kb]
      _ = (b : Int) * (((a : Int) * kb) * (extGcd a b).1) := by rw [Int.mul_comm kb (a : Int)]
      _ = (b : Int) * ((a : Int) * (kb * (extGcd a b).1)) := by rw [Int.mul_assoc (a : Int)]
      _ = ((b : Int) * (a : Int)) * (kb * (extGcd a b).1) := (Int.mul_assoc _ _ _).symm
      _ = (a : Int) * (b : Int) * (kb * (extGcd a b).1) := by rw [Int.mul_comm (b : Int) (a : Int)]
  have t2 : d * ((b : Int) * (extGcd a b).2) = (a : Int) * (b : Int) * (ka * (extGcd a b).2) := by
    calc d * ((b : Int) * (extGcd a b).2)
        = ((a : Int) * ka) * ((b : Int) * (extGcd a b).2) := by rw [hka]
      _ = (a : Int) * (ka * ((b : Int) * (extGcd a b).2)) := Int.mul_assoc _ _ _
      _ = (a : Int) * ((ka * (b : Int)) * (extGcd a b).2) := by rw [← Int.mul_assoc ka]
      _ = (a : Int) * (((b : Int) * ka) * (extGcd a b).2) := by rw [Int.mul_comm ka (b : Int)]
      _ = (a : Int) * ((b : Int) * (ka * (extGcd a b).2)) := by rw [Int.mul_assoc (b : Int)]
      _ = (a : Int) * (b : Int) * (ka * (extGcd a b).2) := (Int.mul_assoc _ _ _).symm
  calc d = d * 1 := (Int.mul_one d).symm
    _ = d * ((a : Int) * (extGcd a b).1 + (b : Int) * (extGcd a b).2) := by rw [hbez]
    _ = d * ((a : Int) * (extGcd a b).1) + d * ((b : Int) * (extGcd a b).2) := Int.mul_add _ _ _
    _ = (a : Int) * (b : Int) * (kb * (extGcd a b).1) + (a : Int) * (b : Int) * (ka * (extGcd a b).2) := by
          rw [t1, t2]
    _ = ((a * b : Nat) : Int) * (kb * (extGcd a b).1 + ka * (extGcd a b).2) := by
          rw [Int.natCast_mul, ← Int.mul_add]

/-- Theorem 2.2 (Arbitrary-k Pairwise-Coprime CRT Uniqueness):
    If X and Y agree modulo every m_i in a pairwise-coprime list, then M | (X - Y). -/
theorem crt_uniqueness_list {X Y : Int} (pairs : List (Nat × Int))
    (hcop : PairwiseCoprime (pairs.map Prod.fst))
    (hX : SatisfiesResidues X pairs) (hY : SatisfiesResidues Y pairs) :
    (listProd (pairs.map Prod.fst) : Int) ∣ (X - Y) := by
  induction pairs with
  | nil => simp [listProd]
  | cons p rest ih =>
      rcases p with ⟨m, r⟩
      simp only [List.map, PairwiseCoprime, listProd] at *
      have hm : (m : Int) ∣ (X - Y) := by
        rcases hX.1 with ⟨k1, hk1⟩
        rcases hY.1 with ⟨k2, hk2⟩
        refine ⟨k1 - k2, ?_⟩
        rw [Int.mul_sub]; omega
      have hrest : (listProd (rest.map Prod.fst) : Int) ∣ (X - Y) :=
        ih hcop.2 hX.2 hY.2
      exact int_dvd_mul_of_coprime (gcd_listProd_eq_one hcop.1) hm hrest

/-- Theorem 2.3 (Sharp Unsigned & Balanced-Signed Product Dynamic-Range Dichotomy). -/
theorem unsigned_product_range_sharp (n a b M : Nat)
    (ha : a < 2 ^ n) (hb : b < 2 ^ n) (hM : (2 ^ n - 1) ^ 2 < M) :
    a * b < M := by
  have ha' : a ≤ 2 ^ n - 1 := Nat.le_sub_one_of_lt ha
  have hb' : b ≤ 2 ^ n - 1 := Nat.le_sub_one_of_lt hb
  have hmul : a * b ≤ (2 ^ n - 1) * (2 ^ n - 1) := Nat.mul_le_mul ha' hb'
  have hsq : (2 ^ n - 1) ^ 2 = (2 ^ n - 1) * (2 ^ n - 1) := Nat.pow_two _
  omega

theorem unsigned_product_boundary_collision (n : Nat) (hn : 1 ≤ n) :
    let M := (2 ^ n - 1) ^ 2
    let a := 2 ^ n - 1
    a < 2 ^ n ∧ 0 < M ∧ (a * a) % M = 0 % M ∧ a * a ≠ 0 := by
  have hpow : 2 ≤ 2 ^ n := by
    calc 2 = 2 ^ 1 := by decide
      _ ≤ 2 ^ n := Nat.pow_le_pow_right (by decide) hn
  have ha_pos : 0 < 2 ^ n - 1 := by omega
  have hM_pos : 0 < (2 ^ n - 1) ^ 2 := by
    rw [Nat.pow_two]; exact Nat.mul_pos ha_pos ha_pos
  have hsq : (2 ^ n - 1) * (2 ^ n - 1) = (2 ^ n - 1) ^ 2 := (Nat.pow_two _).symm
  refine ⟨by omega, hM_pos, ?_, ?_⟩
  · rw [hsq, Nat.mod_self]; rfl
  · rw [hsq]; omega

theorem signed_product_unique_iff (B M : Nat) (a b a' b' : Int)
    (ha : a.natAbs ≤ B) (hb : b.natAbs ≤ B)
    (ha' : a'.natAbs ≤ B) (hb' : b'.natAbs ≤ B)
    (hM : 2 * B ^ 2 < M) (hcong : (M : Int) ∣ (a * b - a' * b')) :
    a * b = a' * b' := by
  have hab : (a * b).natAbs ≤ B * B := by
    rw [Int.natAbs_mul]; exact Nat.mul_le_mul ha hb
  have hab' : (a' * b').natAbs ≤ B * B := by
    rw [Int.natAbs_mul]; exact Nat.mul_le_mul ha' hb'
  have hB2 : B ^ 2 = B * B := Nat.pow_two B
  have hdiff : (a * b - a' * b').natAbs < M := by omega
  rcases hcong with ⟨q, hq⟩
  by_cases hq0 : q = 0
  · subst hq0; omega
  · have hq1 : 1 ≤ q.natAbs := by omega
    have hge : M ≤ (a * b - a' * b').natAbs := by
      have habs := congrArg Int.natAbs hq
      rw [Int.natAbs_mul] at habs
      have hMabs : (M : Int).natAbs = M := Int.natAbs_natCast M
      rw [hMabs] at habs
      calc M = M * 1 := (Nat.mul_one M).symm
        _ ≤ M * q.natAbs := Nat.mul_le_mul_left M hq1
        _ = (a * b - a' * b').natAbs := habs.symm
    omega

theorem signed_product_boundary_collision (B : Nat) (hB : 1 ≤ B) :
    let M : Int := (2 * B ^ 2 : Nat)
    ((B : Int) * (B : Int) - (-(B : Int)) * (B : Int)) = M ∧
    (B : Int) * (B : Int) ≠ (-(B : Int)) * (B : Int) := by
  have hB2 : B ^ 2 = B * B := Nat.pow_two B
  have hpos : 0 < B * B := Nat.mul_pos hB hB
  constructor
  · simp [hB2, Int.neg_mul, Int.natCast_mul]; omega
  · simp [Int.neg_mul]; omega

/-! Theorem 2.4: Inductive Mersenne-GCD Coprimality Law gcd(2^a - 1, 2^b - 1) = 2^(gcd a b) - 1 -/

theorem pow2_sub_one_mod_step (a b : Nat) (h : b ≤ a) :
    (2 ^ a - 1) = (2 ^ (a - b)) * (2 ^ b - 1) + (2 ^ (a - b) - 1) := by
  have hpow : 2 ^ a = 2 ^ (a - b) * 2 ^ b := by
    rw [← Nat.pow_add, Nat.sub_add_cancel h]
  have h1 : 1 ≤ 2 ^ (a - b) := Nat.pow_pos (by decide)
  have h2 : 1 ≤ 2 ^ b := Nat.pow_pos (by decide)
  have hmul : 2 ^ (a - b) * (2 ^ b - 1) + 2 ^ (a - b) = 2 ^ (a - b) * 2 ^ b := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel h2]
  omega

theorem gcd_pow2_sub_one_sub (a b : Nat) (h : b ≤ a) :
    Nat.gcd (2 ^ a - 1) (2 ^ b - 1) = Nat.gcd (2 ^ (a - b) - 1) (2 ^ b - 1) := by
  have heq := pow2_sub_one_mod_step a b h
  rw [heq]
  have hcomm : 2 ^ (a - b) * (2 ^ b - 1) + (2 ^ (a - b) - 1) =
      (2 ^ (a - b) - 1) + 2 ^ (a - b) * (2 ^ b - 1) := Nat.add_comm _ _
  rw [hcomm, Nat.gcd_comm, Nat.gcd_add_mul_right_right, Nat.gcd_comm]

theorem gcd_pow2_sub_one_mod (a b : Nat) (hb : 0 < b) :
    Nat.gcd (2 ^ a - 1) (2 ^ b - 1) = Nat.gcd (2 ^ (a % b) - 1) (2 ^ b - 1) := by
  by_cases hlt : a < b
  · rw [Nat.mod_eq_of_lt hlt]
  · have hle : b ≤ a := Nat.le_of_not_lt hlt
    have hsub : a - b < a := Nat.sub_lt (Nat.lt_of_lt_of_le hb hle) hb
    rw [gcd_pow2_sub_one_sub a b hle, gcd_pow2_sub_one_mod (a - b) b hb]
    have hmod : a % b = (a - b) % b := Nat.mod_eq_sub_mod hle
    rw [hmod]
termination_by a

/-- Theorem 2.4 (Inductive Mersenne-GCD Coprimality Law):
    For ALL a, b in N, gcd(2^a - 1, 2^b - 1) = 2^(gcd a b) - 1. -/
theorem mersenne_gcd (a b : Nat) :
    Nat.gcd (2 ^ a - 1) (2 ^ b - 1) = 2 ^ (Nat.gcd a b) - 1 := by
  match b with
  | 0 => simp
  | k + 1 =>
      have hpos : 0 < k + 1 := Nat.succ_pos k
      have hgcd : Nat.gcd a (k + 1) = Nat.gcd (k + 1) (a % (k + 1)) := by
        rw [Nat.gcd_comm a (k + 1), Nat.gcd_rec, Nat.gcd_comm]
      rw [gcd_pow2_sub_one_mod a (k + 1) hpos, Nat.gcd_comm (2 ^ (a % (k + 1)) - 1), hgcd]
      exact mersenne_gcd (k + 1) (a % (k + 1))
termination_by b
decreasing_by exact Nat.mod_lt a (Nat.succ_pos k)

theorem mersenne_coprime_of_coprime {a b : Nat} (h : Nat.gcd a b = 1) :
    Nat.gcd (2 ^ a - 1) (2 ^ b - 1) = 1 := by
  simp [mersenne_gcd, h]

/-! ============================================================================
    PILLAR 3: COMPLETE INTEGER NEWTON ISQRT CONVERGENCE & 2^k RECIPROCAL LAW
    ============================================================================ -/

def newtonStep (N s : Nat) : Nat :=
  (s + N / s) / 2

/-- Theorem 3.1(a): Integer Newton step never undershoots floor(sqrt(N)) for s >= 1. -/
theorem newtonStep_ge_isqrt (N s r : Nat) (hs : 0 < s) (hr : r * r ≤ N) :
    r ≤ newtonStep N s := by
  unfold newtonStep
  have h1 : 2 * r * s ≤ s * s + N := by
    have hsq := nat_sq_add_ge_two_mul r s
    have : 2 * r * s = 2 * (r * s) := Nat.mul_assoc 2 r s
    omega
  have hdiv : 2 * r ≤ s + N / s := by
    match Nat.lt_or_ge (s + N / s) (2 * r) with
    | Or.inr hle => exact hle
    | Or.inl hgt =>
        have hle : s + N / s + 1 ≤ 2 * r := hgt
        have hmul : (s + N / s + 1) * s ≤ 2 * r * s := Nat.mul_le_mul_right s hle
        have hrem : N < (N / s + 1) * s := by
          have hdm := Nat.div_add_mod N s
          have hmlt := Nat.mod_lt N hs
          rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm (N / s) s]
          omega
        rw [Nat.add_mul, Nat.add_mul, Nat.one_mul] at hmul
        rw [Nat.add_mul, Nat.one_mul] at hrem
        omega
  omega

/-- Theorem 3.1(b): Exact fixed-point / stopping equivalence:
    newtonStep N s >= s  <->  s^2 <= N  (for all s >= 1). -/
theorem newtonStep_ge_self_iff (N s : Nat) (hs : 0 < s) :
    s ≤ newtonStep N s ↔ s * s ≤ N := by
  unfold newtonStep
  constructor
  · intro h
    have hle : s ≤ N / s := by omega
    have hmul : s * s ≤ (N / s) * s := Nat.mul_le_mul_right s hle
    have hdm : (N / s) * s ≤ N := by
      rw [Nat.mul_comm]; exact Nat.mul_div_le N s
    exact Nat.le_trans hmul hdm
  · intro h
    have hle : s ≤ N / s := (Nat.le_div_iff_mul_le hs).mpr h
    omega

/-- Theorem 3.1(c): Strict descent whenever s > floor(sqrt(N)). -/
theorem newtonStep_lt_self (N s : Nat) (hs : 0 < s) (hgt : N < s * s) :
    newtonStep N s < s := by
  match Nat.lt_or_ge (newtonStep N s) s with
  | Or.inl hlt => exact hlt
  | Or.inr hge =>
      have := (newtonStep_ge_self_iff N s hs).mp hge
      omega

/-- Total well-founded integer Newton square-root algorithm (for N >= 1, s >= 1). -/
def newtonIsqrtAux (N s : Nat) : Nat :=
  if _ : 0 < s then
    let s' := newtonStep N s
    if _ : s' < s then
      newtonIsqrtAux N s'
    else
      s
  else
    0
termination_by s

/-- Theorem 3.2 (Total Correctness of Integer Newton isqrt):
    For EVERY N >= 1 and EVERY initial guess s0 >= 1 with N < (s0 + 1)^2,
    newtonIsqrtAux N s0 returns the EXACT integer square root r with r^2 <= N < (r+1)^2. -/
theorem newtonIsqrtAux_correct (N s : Nat) (hN : 1 ≤ N) (hs : 0 < s)
    (hupper : ∀ r : Nat, r * r ≤ N → r ≤ s) :
    let r := newtonIsqrtAux N s
    r * r ≤ N ∧ N < (r + 1) * (r + 1) := by
  unfold newtonIsqrtAux
  simp only [hs, dite_true]
  by_cases hlt : newtonStep N s < s
  · simp only [hlt, dite_true]
    have h1 : 1 * 1 ≤ N := by omega
    have hs'_pos : 0 < newtonStep N s :=
      Nat.lt_of_lt_of_le (by decide) (newtonStep_ge_isqrt N s 1 hs h1)
    exact newtonIsqrtAux_correct N (newtonStep N s) hN hs'_pos
      (fun r hr => newtonStep_ge_isqrt N s r hs hr)
  · simp only [hlt, dite_false]
    have hle : s ≤ newtonStep N s := Nat.le_of_not_lt hlt
    have hsq : s * s ≤ N := (newtonStep_ge_self_iff N s hs).mp hle
    have hnext : N < (s + 1) * (s + 1) := by
      match Nat.lt_or_ge N ((s + 1) * (s + 1)) with
      | Or.inl h => exact h
      | Or.inr hge =>
          have h2 := hupper (s + 1) hge
          omega
    exact ⟨hsq, hnext⟩
termination_by s

/-- Clean total wrapper handling N = 0 as well as all N >= 1. -/
def newtonIsqrt (N : Nat) : Nat :=
  if N = 0 then 0 else newtonIsqrtAux N N

theorem newtonIsqrt_correct (N : Nat) :
    let r := newtonIsqrt N
    r * r ≤ N ∧ N < (r + 1) * (r + 1) := by
  unfold newtonIsqrt
  by_cases h0 : N = 0
  · subst h0; simp
  · simp only [h0, ite_false]
    have hpos : 0 < N := Nat.pos_of_ne_zero h0
    have hupper : ∀ r : Nat, r * r ≤ N → r ≤ N := by
      intro r hr
      by_cases hr0 : r = 0
      · omega
      · have h1 : 1 ≤ r := Nat.pos_of_ne_zero hr0
        calc r = r * 1 := (Nat.mul_one r).symm
          _ ≤ r * r := Nat.mul_le_mul_left r h1
          _ ≤ N := hr
    exact newtonIsqrtAux_correct N N hpos hpos hupper

/-- Theorem 3.3(a): Guaranteed linear halving: newtonStep N (r + d) <= r + d/2. -/
theorem newtonStep_halving (N r d : Nat) (hup : N < (r + 1) * (r + 1)) (hd : 1 ≤ d) :
    newtonStep N (r + d) ≤ r + d / 2 := by
  unfold newtonStep
  have hmul : (r + 1) * (r + 1) ≤ (r + d) * (r + 1) :=
    Nat.mul_le_mul_right (r + 1) (Nat.add_le_add_left hd r)
  have hlt : N < (r + d) * (r + 1) := Nat.lt_of_lt_of_le hup hmul
  have hdiv : N / (r + d) ≤ r := by
    have hlt' : N / (r + d) < r + 1 := Nat.div_lt_of_lt_mul hlt
    omega
  omega

/-- Theorem 3.3(b): Exact quadratic error contraction:
    2 * (r + d) * (newtonStep N (r + d) - r) <= d^2 + 2*r. -/
theorem newtonStep_quadratic_error (N r d : Nat) (hr : r * r ≤ N)
    (hup : N < (r + 1) * (r + 1)) (hd : 1 ≤ d) :
    2 * (r + d) * (newtonStep N (r + d) - r) ≤ d * d + 2 * r := by
  have hpos : 0 < r + d := by omega
  have hge : r ≤ newtonStep N (r + d) := newtonStep_ge_isqrt N (r + d) r hpos hr
  have h2step : 2 * newtonStep N (r + d) ≤ (r + d) + N / (r + d) := by
    unfold newtonStep; omega
  have hsub : 2 * (newtonStep N (r + d) - r) ≤ (r + d) + N / (r + d) - 2 * r := by omega
  have hmul : 2 * (r + d) * (newtonStep N (r + d) - r) =
      (r + d) * (2 * (newtonStep N (r + d) - r)) := by
    rw [Nat.mul_comm 2 (r + d), Nat.mul_assoc]
  have hmul2 : (r + d) * (2 * (newtonStep N (r + d) - r)) ≤
      (r + d) * ((r + d) + N / (r + d) - 2 * r) := Nat.mul_le_mul_left _ hsub
  have hdm : (r + d) * (N / (r + d)) ≤ N := Nat.mul_div_le N (r + d)
  have hNle : N ≤ r * r + 2 * r := by
    have hexp : (r + 1) * (r + 1) = r * r + 2 * r + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    omega
  have halg : (r + d) * ((r + d) + N / (r + d) - 2 * r) + (r + d) * (2 * r) =
      (r + d) * (r + d) + (r + d) * (N / (r + d)) := by
    have hge2r : 2 * r ≤ (r + d) + N / (r + d) := by
      have : 2 * r ≤ 2 * newtonStep N (r + d) := Nat.mul_le_mul_left 2 hge
      omega
    rw [← Nat.mul_add, Nat.sub_add_cancel hge2r, Nat.mul_add]
  have hsq : (r + d) * (r + d) = r * r + 2 * r * d + d * d := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have hcomm : d * r = r * d := Nat.mul_comm d r
    have h2rd : 2 * r * d = r * d + r * d := by rw [Nat.mul_assoc, Nat.two_mul]
    omega
  have h2r : (r + d) * (2 * r) = 2 * r * r + 2 * r * d := by
    rw [Nat.add_mul]
    have h1 : r * (2 * r) = 2 * r * r := by rw [Nat.mul_comm r (2 * r), Nat.mul_assoc]
    have h2 : d * (2 * r) = 2 * r * d := by
      rw [Nat.mul_comm d (2 * r), Nat.mul_assoc]
    omega
  have h2rr : 2 * r * r = r * r + r * r := by rw [Nat.mul_assoc, Nat.two_mul]
  omega

/-- Iterative cleared-integer Newton reciprocal step (S, x) |-> (S^2, x*(2*S - d*x)). -/
def newtonRecipIter (d : Int) : Nat → Int → Int → Int × Int
  | 0, S, x => (S, x)
  | k + 1, S, x =>
      let (Sk, xk) := newtonRecipIter d k S x
      (Sk * Sk, xk * (2 * Sk - d * xk))

/-- Theorem 3.4 (Exact 2^k-Order Cleared-Integer Newton Reciprocal Residual Law):
    For ALL k in N and all S, d, x0 in Z:
    S_k = S^(2^k)  and  S^(2^k) - d * x_k = (S - d * x0)^(2^k). -/
theorem newtonRecipIter_exact (d S x0 : Int) (k : Nat) :
    (newtonRecipIter d k S x0).1 = S ^ (2 ^ k) ∧
    (newtonRecipIter d k S x0).1 - d * (newtonRecipIter d k S x0).2 = (S - d * x0) ^ (2 ^ k) := by
  induction k with
  | zero => simp [newtonRecipIter, Int.pow_one]
  | succ k ih =>
      simp only [newtonRecipIter]
      rcases ih with ⟨hS, hR⟩
      generalize newtonRecipIter d k S x0 = p at *
      rcases p with ⟨Sk, xk⟩
      simp only at *
      have hpowS : Sk * Sk = S ^ (2 ^ (k + 1)) := by
        rw [hS, Nat.pow_succ, Nat.mul_two, Int.pow_add]
      have hstep : Sk * Sk - d * (xk * (2 * Sk - d * xk)) = (Sk - d * xk) * (Sk - d * xk) := by
        have h1 : d * (xk * (2 * Sk - d * xk)) = (d * xk) * (2 * Sk - d * xk) := by
          rw [← Int.mul_assoc]
        rw [h1, Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]
        have hc : (d * xk) * (2 * Sk) = Sk * (d * xk) + (d * xk) * Sk := by
          have ha : (d * xk) * (2 * Sk) = 2 * ((d * xk) * Sk) := by
            rw [← Int.mul_assoc, Int.mul_comm (d * xk) 2, Int.mul_assoc]
          have hb : Sk * (d * xk) = (d * xk) * Sk := Int.mul_comm Sk (d * xk)
          omega
        rw [hc]; omega
      have hpowR : (Sk - d * xk) * (Sk - d * xk) = (S - d * x0) ^ (2 ^ (k + 1)) := by
        rw [hR, Nat.pow_succ, Nat.mul_two, Int.pow_add]
      exact ⟨hpowS, by rw [hstep, hpowR]⟩

/-! ============================================================================
    PILLAR 4: PELL UNPAID-ENTROPY HIERARCHY, EXACT F(m)=ceil(2*sqrt(m)) &
              CONSTRUCTIVE NON-ASYMPTOTIC Theta(n sqrt(log2 n)) SEPARATION
    ============================================================================ -/

/-- Pell-Lucas convergent sequence (P_j, Q_j) for sqrt(2):
    P_0 = 1, Q_0 = 1;  P_{j+1} = P_j + 2*Q_j, Q_{j+1} = P_j + Q_j. -/
def pellPair : Nat → Nat × Nat
  | 0 => (1, 1)
  | j + 1 =>
      let (p, q) := pellPair j
      (p + 2 * q, p + q)

/-- Theorem 4.1(a): Exact alternating Pell equation P_j^2 - 2*Q_j^2 = (-1)^(j+1) for all j in N. -/
theorem pellPair_identity (j : Nat) :
    ((pellPair j).1 : Int) ^ 2 - 2 * ((pellPair j).2 : Int) ^ 2 = (-1 : Int) ^ (j + 1) := by
  induction j with
  | zero => decide
  | succ j ih =>
      simp only [pellPair]
      generalize pellPair j = pq at *
      rcases pq with ⟨P, Q⟩
      simp only at *
      have halg : ((P + 2 * Q : Nat) : Int) ^ 2 - 2 * ((P + Q : Nat) : Int) ^ 2 =
          -(((P : Int) ^ 2) - 2 * ((Q : Int) ^ 2)) := by
        rw [Int.natCast_add, Int.natCast_mul, Int.natCast_add, int_pow_two_eq, int_pow_two_eq,
            int_pow_two_eq, int_pow_two_eq]
        have h1 : ((P : Int) + (2 : Int) * (Q : Int)) * ((P : Int) + (2 : Int) * (Q : Int)) =
            (P : Int) * (P : Int) + 4 * ((P : Int) * (Q : Int)) + 4 * ((Q : Int) * (Q : Int)) := by
          rw [Int.add_mul, Int.mul_add, Int.mul_add]
          have c1 : (P : Int) * (2 * (Q : Int)) = 2 * ((P : Int) * (Q : Int)) := by
            rw [← Int.mul_assoc, Int.mul_comm (P : Int) 2, Int.mul_assoc]
          have c2 : 2 * (Q : Int) * (P : Int) = 2 * ((P : Int) * (Q : Int)) := by
            rw [Int.mul_assoc, Int.mul_comm (Q : Int) (P : Int)]
          have c3 : 2 * (Q : Int) * (2 * (Q : Int)) = 4 * ((Q : Int) * (Q : Int)) := by
            calc 2 * (Q : Int) * (2 * (Q : Int))
                = 2 * ((Q : Int) * (2 * (Q : Int))) := Int.mul_assoc _ _ _
              _ = 2 * (2 * ((Q : Int) * (Q : Int))) := by
                    rw [← Int.mul_assoc (Q : Int), Int.mul_comm (Q : Int) 2, Int.mul_assoc]
              _ = (2 * 2) * ((Q : Int) * (Q : Int)) := (Int.mul_assoc _ _ _).symm
              _ = 4 * ((Q : Int) * (Q : Int)) := rfl
          omega
        have h2 : ((P : Int) + (Q : Int)) * ((P : Int) + (Q : Int)) =
            (P : Int) * (P : Int) + 2 * ((P : Int) * (Q : Int)) + (Q : Int) * (Q : Int) := by
          rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (Q : Int) (P : Int)]
          omega
        change ((P : Int) + (2 : Int) * (Q : Int)) * ((P : Int) + (2 : Int) * (Q : Int)) -
            2 * (((P : Int) + (Q : Int)) * ((P : Int) + (Q : Int))) =
            -((P : Int) * (P : Int) - 2 * ((Q : Int) * (Q : Int)))
        rw [h1, h2]; omega
      rw [halg, ih, Int.pow_succ]
      omega

theorem pellPair_pos (j : Nat) : (pellPair j).2 ≤ (pellPair j).1 ∧ 1 ≤ (pellPair j).2 := by
  induction j with
  | zero => decide
  | succ j ih =>
      simp only [pellPair]
      omega

theorem neg_one_pow_two_mul (k : Nat) : (-1 : Int) ^ (2 * k) = 1 := by
  induction k with
  | zero => decide
  | succ k ih =>
      have h : 2 * (k + 1) = 2 * k + 1 + 1 := by omega
      rw [h, Int.pow_succ, Int.pow_succ, ih]
      decide

/-- Theorem 4.1(b): Arbitrarily sharp cleared-integer UPPER thresholds for unpaid entropy
    (odd j = 2k + 1): 2(q - p)^2 > q^2  ==>  P_{2k+1} * p < (P_{2k+1} - Q_{2k+1}) * q. -/
theorem unpaid_entropy_pell_upper (k p q : Nat) (hpq : p < q)
    (hbar : 2 * (q - p) * (q - p) > q * q) :
    (pellPair (2 * k + 1)).1 * p < ((pellPair (2 * k + 1)).1 - (pellPair (2 * k + 1)).2) * q := by
  have hid := pellPair_identity (2 * k + 1)
  have hpow : (-1 : Int) ^ (2 * k + 1 + 1) = 1 := by
    have hev : 2 * k + 1 + 1 = 2 * (k + 1) := by omega
    rw [hev]; exact neg_one_pow_two_mul (k + 1)
  rw [hpow, int_pow_two_eq, int_pow_two_eq] at hid
  have hPQ : (pellPair (2 * k + 1)).2 ≤ (pellPair (2 * k + 1)).1 ∧ 1 ≤ (pellPair (2 * k + 1)).2 :=
    pellPair_pos (2 * k + 1)
  generalize hP_eq : (pellPair (2 * k + 1)).1 = P at *
  generalize hQ_eq : (pellPair (2 * k + 1)).2 = Q at *
  have hP2_int : ((P * P : Nat) : Int) = ((2 * (Q * Q) + 1 : Nat) : Int) := by
    rw [Int.natCast_mul, Int.natCast_add, Int.natCast_mul, Int.natCast_mul]
    omega
  have hP2_nat : P * P = 2 * (Q * Q) + 1 := Int.ofNat.inj hP2_int
  have hstrict : Q * q < P * (q - p) := by
    match Nat.lt_or_ge (Q * q) (P * (q - p)) with
    | Or.inl hlt => exact hlt
    | Or.inr hle =>
        have hsq : (P * (q - p)) * (P * (q - p)) ≤ (Q * q) * (Q * q) := Nat.mul_le_mul hle hle
        have hlhs : (P * (q - p)) * (P * (q - p)) = (P * P) * ((q - p) * (q - p)) := by
          rw [Nat.mul_assoc, ← Nat.mul_assoc (q - p), Nat.mul_comm (q - p) P, Nat.mul_assoc, ← Nat.mul_assoc]
        have hrhs : (Q * q) * (Q * q) = (Q * Q) * (q * q) := by
          rw [Nat.mul_assoc, ← Nat.mul_assoc q, Nat.mul_comm q Q, Nat.mul_assoc, ← Nat.mul_assoc]
        rw [hlhs, hrhs, hP2_nat] at hsq
        have h2 : (2 * (Q * Q)) * ((q - p) * (q - p)) = (Q * Q) * (2 * (q - p) * (q - p)) := by
          calc (2 * (Q * Q)) * ((q - p) * (q - p))
              = ((Q * Q) * 2) * ((q - p) * (q - p)) := by rw [Nat.mul_comm 2 (Q * Q)]
            _ = (Q * Q) * (2 * ((q - p) * (q - p))) := Nat.mul_assoc _ _ _
            _ = (Q * Q) * (2 * (q - p) * (q - p)) := by rw [Nat.mul_assoc 2]
        have hgt : (Q * Q) * (q * q) < (Q * Q) * (2 * (q - p) * (q - p)) :=
          Nat.mul_lt_mul_of_pos_left hbar (Nat.mul_pos hPQ.2 hPQ.2)
        rw [Nat.add_mul, Nat.one_mul, h2] at hsq
        omega
  have hmul_sub : (P - Q) * q = P * q - Q * q := Nat.sub_mul P Q q
  have hmul_qp : P * (q - p) = P * q - P * p := Nat.mul_sub_left_distrib P q p
  have hPp_le : P * p ≤ P * q := Nat.mul_le_mul_left P (Nat.le_of_lt hpq)
  have hQq_le : Q * q ≤ P * q := Nat.mul_le_mul_right q hPQ.1
  omega

/-- Theorem 4.1(c): Arbitrarily sharp cleared-integer LOWER sufficiency thresholds
    (even j = 2k): P_{2k} * p <= (P_{2k} - Q_{2k}) * q  ==>  2(q - p)^2 > q^2 (for q >= 1). -/
theorem unpaid_entropy_pell_lower (k p q : Nat) (hq : 1 ≤ q)
    (hsuff : (pellPair (2 * k)).1 * p ≤ ((pellPair (2 * k)).1 - (pellPair (2 * k)).2) * q) :
    p < q ∧ 2 * (q - p) * (q - p) > q * q := by
  have hid := pellPair_identity (2 * k)
  have hpow : (-1 : Int) ^ (2 * k + 1) = -1 := by
    rw [Int.pow_succ, neg_one_pow_two_mul k]; decide
  rw [hpow, int_pow_two_eq, int_pow_two_eq] at hid
  have hPQ : (pellPair (2 * k)).2 ≤ (pellPair (2 * k)).1 ∧ 1 ≤ (pellPair (2 * k)).2 :=
    pellPair_pos (2 * k)
  generalize hP_eq : (pellPair (2 * k)).1 = P at *
  generalize hQ_eq : (pellPair (2 * k)).2 = Q at *
  have hP2_int : ((P * P + 1 : Nat) : Int) = ((2 * (Q * Q) : Nat) : Int) := by
    rw [Int.natCast_add, Int.natCast_mul, Int.natCast_mul, Int.natCast_mul]
    omega
  have hP2_nat : P * P + 1 = 2 * (Q * Q) := Int.ofNat.inj hP2_int
  have hP_pos : 1 ≤ P := Nat.le_trans hPQ.2 hPQ.1
  have hpq : p < q := by
    match Nat.lt_or_ge p q with
    | Or.inl hlt => exact hlt
    | Or.inr hqp =>
        have h1 : P * q ≤ P * p := Nat.mul_le_mul_left P hqp
        have h2 : (P - Q) * q < P * q := by
          have : P - Q < P := by omega
          exact Nat.mul_lt_mul_of_pos_right this hq
        omega
  have hQq_le : Q * q ≤ P * (q - p) := by
    have hmul_sub : (P - Q) * q = P * q - Q * q := Nat.sub_mul P Q q
    have hmul_qp : P * (q - p) = P * q - P * p := Nat.mul_sub_left_distrib P q p
    have h1 : P * p ≤ P * q := Nat.mul_le_mul_left P (Nat.le_of_lt hpq)
    have h2 : Q * q ≤ P * q := Nat.mul_le_mul_right q hPQ.1
    omega
  have hsq : (Q * q) * (Q * q) ≤ (P * (q - p)) * (P * (q - p)) := Nat.mul_le_mul hQq_le hQq_le
  have hlhs : (P * (q - p)) * (P * (q - p)) = (P * P) * ((q - p) * (q - p)) := by
    rw [Nat.mul_assoc, ← Nat.mul_assoc (q - p), Nat.mul_comm (q - p) P, Nat.mul_assoc, ← Nat.mul_assoc]
  have hrhs : (Q * q) * (Q * q) = (Q * Q) * (q * q) := by
    rw [Nat.mul_assoc, ← Nat.mul_assoc q, Nat.mul_comm q Q, Nat.mul_assoc, ← Nat.mul_assoc]
  rw [hlhs, hrhs] at hsq
  have h2sq : (2 * (Q * Q)) * (q * q) ≤ (2 * (P * P)) * ((q - p) * (q - p)) := by
    calc (2 * (Q * Q)) * (q * q)
        = 2 * ((Q * Q) * (q * q)) := Nat.mul_assoc _ _ _
      _ ≤ 2 * ((P * P) * ((q - p) * (q - p))) := Nat.mul_le_mul_left 2 hsq
      _ = (2 * (P * P)) * ((q - p) * (q - p)) := (Nat.mul_assoc _ _ _).symm
  have hlt_factor : (P * P) * (q * q) < (2 * (Q * Q)) * (q * q) := by
    have h1 : P * P < 2 * (Q * Q) := by omega
    exact Nat.mul_lt_mul_of_pos_right h1 (Nat.mul_pos hq hq)
  have hstrict : (P * P) * (q * q) < (P * P) * (2 * (q - p) * (q - p)) := by
    have h2 : (2 * (P * P)) * ((q - p) * (q - p)) = (P * P) * (2 * (q - p) * (q - p)) := by
      calc (2 * (P * P)) * ((q - p) * (q - p))
          = ((P * P) * 2) * ((q - p) * (q - p)) := by rw [Nat.mul_comm 2 (P * P)]
        _ = (P * P) * (2 * ((q - p) * (q - p))) := Nat.mul_assoc _ _ _
        _ = (P * P) * (2 * (q - p) * (q - p)) := by rw [Nat.mul_assoc 2]
    omega
  have hbar : q * q < 2 * (q - p) * (q - p) :=
    Nat.lt_of_mul_lt_mul_left hstrict
  exact ⟨hpq, hbar⟩

/-! Theorem 4.2: Exact Discrete Product-Sum Optimality F(m) = ceil(2*sqrt(m)) -/

/-- Exact integer ceiling of 2*sqrt(m) computed via verified newtonIsqrt. -/
def ceilTwoSqrt (m : Nat) : Nat :=
  let r := newtonIsqrt (4 * m)
  if r * r = 4 * m then r else r + 1

theorem ceilTwoSqrt_spec (m : Nat) (hm : 1 ≤ m) :
    (ceilTwoSqrt m - 1) * (ceilTwoSqrt m - 1) < 4 * m ∧
    4 * m ≤ ceilTwoSqrt m * ceilTwoSqrt m := by
  unfold ceilTwoSqrt
  have hcorr := newtonIsqrt_correct (4 * m)
  generalize hr_eq : newtonIsqrt (4 * m) = r at hcorr ⊢
  have hr_pos : 1 ≤ r := by
    match r with
    | 0 => simp at hcorr; omega
    | _ + 1 => omega
  by_cases heq : r * r = 4 * m
  · simp only [heq, ite_true]
    have hlt : (r - 1) * (r - 1) < r * r := by
      match r with
      | 0 => omega
      | k + 1 =>
          simp only [Nat.add_sub_cancel]
          rw [Nat.add_mul, Nat.mul_add]
          omega
    omega
  · simp only [heq, ite_false]
    have hlt : r * r < 4 * m := by omega
    exact ⟨by simpa using hlt, Nat.le_of_lt hcorr.2⟩

/-- Theorem 4.2(a): Universal lower bound: every (k, b) with k*b >= m satisfies k + b >= ceil(2*sqrt(m)). -/
theorem product_sum_lower_bound (m k b : Nat) (hm : 1 ≤ m) (hkb : m ≤ k * b) :
    ceilTwoSqrt m ≤ k + b := by
  have hspec := ceilTwoSqrt_spec m hm
  have hamgm := nat_amgm_sq k b
  have h4m : 4 * m ≤ (k + b) * (k + b) := Nat.le_trans (Nat.mul_le_mul_left 4 hkb) hamgm
  match Nat.lt_or_ge (k + b) (ceilTwoSqrt m) with
  | Or.inr h => exact h
  | Or.inl hlt =>
      have hle : k + b ≤ ceilTwoSqrt m - 1 := by omega
      have hsq : (k + b) * (k + b) ≤ (ceilTwoSqrt m - 1) * (ceilTwoSqrt m - 1) :=
        Nat.mul_le_mul hle hle
      omega

/-- Theorem 4.2(b): Exact constructive attainment: k* = floor(s/2), b* = ceil(s/2)
    with s = ceil(2*sqrt(m)) satisfies k* + b* = s and k* * b* >= m. -/
theorem product_sum_exact_attainment (m : Nat) (hm : 1 ≤ m) :
    let s := ceilTwoSqrt m
    let k := s / 2
    let b := s - s / 2
    1 ≤ k ∧ 1 ≤ b ∧ k + b = s ∧ m ≤ k * b := by
  have hspec := ceilTwoSqrt_spec m hm
  generalize hs_eq : ceilTwoSqrt m = s at hspec ⊢
  have hs2 : 2 ≤ s := by
    match Nat.lt_or_ge s 2 with
    | Or.inr h => exact h
    | Or.inl hlt =>
        have hs1 : s ≤ 1 := by omega
        have hsq : s * s ≤ 1 := by
          calc s * s ≤ 1 * 1 := Nat.mul_le_mul hs1 hs1
            _ = 1 := rfl
        omega
  have hhalf : 4 * ((s / 2) * (s - s / 2)) + (s % 2) = s * s := by
    have hq : s = 2 * (s / 2) + s % 2 := (Nat.div_add_mod s 2).symm
    have hrem : s % 2 = 0 ∨ s % 2 = 1 := by omega
    have h4sq : ∀ t : Nat, (2 * t) * (2 * t) = 4 * (t * t) := fun t => by
      calc (2 * t) * (2 * t)
          = 2 * (t * (2 * t)) := Nat.mul_assoc _ _ _
        _ = 2 * (2 * (t * t)) := by rw [← Nat.mul_assoc t, Nat.mul_comm t 2, Nat.mul_assoc]
        _ = (2 * 2) * (t * t) := (Nat.mul_assoc _ _ _).symm
        _ = 4 * (t * t) := rfl
    rcases hrem with h0 | h1
    · have hs' : s = 2 * (s / 2) := by omega
      have hsub : s - s / 2 = s / 2 := by omega
      calc 4 * ((s / 2) * (s - s / 2)) + s % 2
          = 4 * ((s / 2) * (s / 2)) := by rw [hsub, h0, Nat.add_zero]
        _ = (2 * (s / 2)) * (2 * (s / 2)) := (h4sq (s / 2)).symm
        _ = s * s := by rw [← hs']
    · have hs' : s = 2 * (s / 2) + 1 := by omega
      have hsub : s - s / 2 = s / 2 + 1 := by omega
      have h1_lhs : 4 * ((s / 2) * (s / 2 + 1)) + 1 = 4 * ((s / 2) * (s / 2)) + 4 * (s / 2) + 1 := by
        rw [Nat.mul_add, Nat.mul_one, Nat.mul_add]
      have h1_rhs : (2 * (s / 2) + 1) * (2 * (s / 2) + 1) =
          4 * ((s / 2) * (s / 2)) + 4 * (s / 2) + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.one_mul, h4sq (s / 2)]
        omega
      calc 4 * ((s / 2) * (s - s / 2)) + s % 2
          = 4 * ((s / 2) * (s / 2 + 1)) + 1 := by rw [hsub, h1]
        _ = 4 * ((s / 2) * (s / 2)) + 4 * (s / 2) + 1 := h1_lhs
        _ = (2 * (s / 2) + 1) * (2 * (s / 2) + 1) := h1_rhs.symm
        _ = s * s := by rw [← hs']
  have hrem_lt : s % 2 < 4 := by omega
  have hprod : m ≤ (s / 2) * (s - s / 2) := by omega
  exact ⟨by omega, by omega, by omega, hprod⟩

/-- Theorem 4.2(c): Weighted tape-tradeoff lower bound (beta*k + alpha*b)^2 >= 4*alpha*beta*m. -/
theorem weighted_product_sum_lower (α β m k b : Nat) (hkb : m ≤ k * b) :
    4 * α * β * m ≤ (β * k + α * b) * (β * k + α * b) := by
  have hmul : α * β * m ≤ (β * k) * (α * b) := by
    have h1 : (β * k) * (α * b) = α * β * (k * b) := by
      rw [Nat.mul_assoc, ← Nat.mul_assoc k, Nat.mul_comm k α, Nat.mul_assoc, ← Nat.mul_assoc,
          Nat.mul_comm β α, Nat.mul_assoc]
    rw [h1]
    exact Nat.mul_le_mul_left (α * β) hkb
  have hamgm := nat_amgm_sq (β * k) (α * b)
  calc 4 * α * β * m = (4 * (α * β)) * m := by rw [Nat.mul_assoc 4 α β]
    _ = 4 * (α * β * m) := Nat.mul_assoc 4 (α * β) m
    _ ≤ 4 * ((β * k) * (α * b)) := Nat.mul_le_mul_left 4 hmul
    _ ≤ (β * k + α * b) * (β * k + α * b) := hamgm

/-- Discrete AM-GM exchange lemma: strictly increases product when factors differ by >= 2. -/
theorem discrete_amgm_exchange (a b : Nat) (h : a + 2 ≤ b) :
    a * b < (a + 1) * (b - 1) := by
  have hb1 : 1 ≤ b := by omega
  have heq : (a + 1) * (b - 1) + (a + 1) = (a + 1) * b := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hb1]
  have heq2 : (a + 1) * b = a * b + b := by rw [Nat.add_mul, Nat.one_mul]
  omega

/-! Theorem 4.3: TRUE Constructive Non-Asymptotic Theta(n * sqrt(log2 n)) Separation
    using real Nat.log2 and exact ceilTwoSqrt. -/

theorem log2_ge_of_pow2_le (k n : Nat) (h : 2 ^ k ≤ n) : k ≤ Nat.log2 n := by
  have hn : n ≠ 0 := by
    have : 0 < 2 ^ k := Nat.pow_pos (by decide)
    omega
  exact (Nat.le_log2 hn).mpr h

/-- Theorem 4.3(a): True superlinear separation: for EVERY constant C >= 1 and EVERY
    n >= 2^(C^2 + 1),  C * n < n * ceil(2*sqrt(floor(log2 n))). -/
theorem theta_sqrt_log_beats_linear (C n : Nat) (_hC : 1 ≤ C) (hn : 2 ^ (C * C + 1) ≤ n) :
    C * n < n * ceilTwoSqrt (Nat.log2 n) := by
  have hlog : C * C + 1 ≤ Nat.log2 n := log2_ge_of_pow2_le (C * C + 1) n hn
  have hm_pos : 1 ≤ Nat.log2 n := by omega
  have hspec := ceilTwoSqrt_spec (Nat.log2 n) hm_pos
  have hC_lt : C < ceilTwoSqrt (Nat.log2 n) := by
    match Nat.lt_or_ge C (ceilTwoSqrt (Nat.log2 n)) with
    | Or.inl hlt => exact hlt
    | Or.inr hle =>
        have hsq : ceilTwoSqrt (Nat.log2 n) * ceilTwoSqrt (Nat.log2 n) ≤ C * C :=
          Nat.mul_le_mul hle hle
        omega
  have hn_pos : 0 < n := Nat.lt_of_lt_of_le (Nat.pow_pos (by decide)) hn
  rw [Nat.mul_comm C n]
  exact Nat.mul_lt_mul_of_pos_left hC_lt hn_pos

/-- Theorem 4.3(b): True sub-n-log-n separation: for EVERY constant C >= 1 and EVERY
    n >= 2^((2*C + 2)^2),  C * n * ceil(2*sqrt(floor(log2 n))) < n * floor(log2 n). -/
theorem theta_sqrt_log_beats_nlogn (C n : Nat) (hC : 1 ≤ C)
    (hn : 2 ^ ((2 * C + 2) * (2 * C + 2)) ≤ n) :
    C * (n * ceilTwoSqrt (Nat.log2 n)) < n * Nat.log2 n := by
  have hlog : (2 * C + 2) * (2 * C + 2) ≤ Nat.log2 n :=
    log2_ge_of_pow2_le ((2 * C + 2) * (2 * C + 2)) n hn
  have hn_pos : 0 < n := Nat.lt_of_lt_of_le (Nat.pow_pos (by decide)) hn
  generalize hm_eq : Nat.log2 n = m at hlog ⊢
  have hm_pos : 1 ≤ m := by
    have : 1 ≤ 2 * C + 2 := by omega
    have : 1 * 1 ≤ (2 * C + 2) * (2 * C + 2) := Nat.mul_le_mul this this
    omega
  have hspec := ceilTwoSqrt_spec m hm_pos
  generalize hs_eq : ceilTwoSqrt m = s at hspec ⊢
  have hCs_lt : C * s < m := by
    have h4C2 : 4 * C * C + 8 * C + 4 = (2 * C + 2) * (2 * C + 2) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have ha : 2 * C * (2 * C) = 4 * C * C := by
        calc 2 * C * (2 * C)
            = 2 * (C * (2 * C)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (C * C)) := by rw [← Nat.mul_assoc C, Nat.mul_comm C 2, Nat.mul_assoc]
          _ = (2 * 2) * (C * C) := (Nat.mul_assoc _ _ _).symm
          _ = 4 * (C * C) := rfl
          _ = 4 * C * C := (Nat.mul_assoc 4 C C).symm
      omega
    have hm_ge : 4 * C * C + 8 * C + 4 ≤ m := by omega
    have hCm : C < m := by omega
    have hC_sq : (C * (s - 1)) * (C * (s - 1)) < (m - C) * (m - C) := by
      have h1 : (C * (s - 1)) * (C * (s - 1)) = (C * C) * ((s - 1) * (s - 1)) := by
        rw [Nat.mul_assoc, ← Nat.mul_assoc (s - 1), Nat.mul_comm (s - 1) C, Nat.mul_assoc, ← Nat.mul_assoc]
      have h2 : (C * C) * ((s - 1) * (s - 1)) < (C * C) * (4 * m) :=
        Nat.mul_lt_mul_of_pos_left hspec.1 (Nat.mul_pos hC hC)
      have h3 : (C * C) * (4 * m) = (4 * C * C) * m := by
        calc (C * C) * (4 * m)
            = 4 * m * (C * C) := Nat.mul_comm _ _
          _ = 4 * (m * (C * C)) := Nat.mul_assoc _ _ _
          _ = 4 * ((C * C) * m) := by rw [Nat.mul_comm m (C * C)]
          _ = (4 * (C * C)) * m := (Nat.mul_assoc _ _ _).symm
          _ = (4 * C * C) * m := by rw [← Nat.mul_assoc 4 C C]
      have h4 : (4 * C * C + 2 * C) * m ≤ m * m :=
        Nat.mul_le_mul_right m (by omega)
      have h5 : (m - C) * (m - C) + 2 * C * m = m * m + C * C := by
        have e1 : (m - C) * (m - C) + (m - C) * C = (m - C) * m := by
          rw [← Nat.mul_add, Nat.sub_add_cancel (Nat.le_of_lt hCm)]
        have e2 : (m - C) * m + C * m = m * m := by
          rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hCm)]
        have e3 : (m - C) * C + C * C = m * C := by
          rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hCm)]
        have e4 : m * C = C * m := Nat.mul_comm m C
        have e5 : 2 * C * m = C * m + C * m := by rw [Nat.mul_assoc, Nat.two_mul]
        omega
      have h6 : (4 * C * C + 2 * C) * m = (4 * C * C) * m + 2 * C * m := Nat.add_mul _ _ _
      omega
    have hlt_sub : C * (s - 1) < m - C := by
      match Nat.lt_or_ge (C * (s - 1)) (m - C) with
      | Or.inl h => exact h
      | Or.inr hle =>
          have := Nat.mul_le_mul hle hle
          omega
    have hs_pos : 1 ≤ s := by
      match s with
      | 0 => simp at hspec; omega
      | _ + 1 => omega
    have hdist : C * s = C * (s - 1) + C := by
      rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hs_pos]
    omega
  have hre : C * (n * s) = n * (C * s) := by
    rw [← Nat.mul_assoc, Nat.mul_comm C n, Nat.mul_assoc]
  rw [hre]
  exact Nat.mul_lt_mul_of_pos_left hCs_lt hn_pos

end TapeMulV2
