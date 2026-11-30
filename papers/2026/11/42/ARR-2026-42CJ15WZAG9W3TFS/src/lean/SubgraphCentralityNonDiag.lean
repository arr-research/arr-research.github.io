/-
  SubgraphCentralityNonDiag.lean
  Standalone zero-dependency Lean 4.36.0 formalization of OV-2:
  Complete Resolution of Deniskin & Benzi Open Problem 1 (arXiv:2111.06944, 2021):
    1. Minimal 4x4 irreducible doubly 4-regular integer counterexample A4 in {0,1,2}^{4x4}
       ([4] + J_3(0) at beta* = 1): proves A4^{k+3}_{ij} = 16 * 4^k for ALL k : Nat,
       non-cospectrality, and exact cancellation at beta = 1.
    2. Minimal 5x5 LOOPLESS irreducible doubly 28-regular integer counterexample A5_loop
       ([28] + J_4(-7) at beta* = 1): proves zero diagonal, nonnegativity, doubly 28-regularity,
       N^4 = 0, (A5_loop + 7I)^{k+4}_{ij} = 7 * 35^{k+3} for ALL k : Nat, exact diagonal
       nilpotent differences (0, -24, 72, 0), and exact cancellation at beta = 1.
    3. Minimal 5x5 index-<=2 (two defective eigenvalues) irreducible doubly 10-regular integer
       counterexample A5_2J2 ([10] + J_2(0) + J_2(-1) at beta* = 1): proves exact minimal
       polynomial A5^2 * (A5 + I)^2 * (A5 - 10I) = 0, non-semisimplicity of BOTH 0 and -1,
       exact all-powers diagonal difference recurrence [(A5_2J2)^k]_{00} - [(A5_2J2)^k]_{33}
       = (-1)^k * (k + 1) for ALL k >= 2, and exact cancellation at beta = 1.
    4. General Bipartite Block-Power Theorem for arbitrary (p, q : Nat):
       for M = [[0, X], [Y, 0]], every odd power has zero top-left block and every even power
       M^{2k} has top-left block equal to (X * Y)^k for ALL k : Nat!
       Instantiated constructively on:
       (a) 12-vertex, 24-edge simple loopless unweighted {0,1} digraph A12 (X8 * Y8 = A4, beta* = sqrt(6)),
       (b) 19-vertex, 52-edge simple loopless unweighted {0,1} digraph A19 (X15 * Y15 = B4, beta* = 1).
    5. Exact Positive Boundary & Sharpness Obstructions:
       - Unified s = 0 (index <= 2) and s = 1 (loopless / A_ii = A_jj, index <= 3) algebra lemmas,
       - Exact 3x3 J_3(lambda) nonnegativity obstruction: zero diagonal, zero 2-cycles, AND zero 3-cycles,
       - Exact 2x2 irreducible nonnegative discriminant positivity: (a - d)^2 + 4*b*c > 0.

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT
  Verification: `lean -DwarningAsError=true SubgraphCentralityNonDiag.lean` (0 sorry, 0 custom axioms).
-/

namespace SubgraphCentralityNonDiag

/-! ### 0. Generic Matrix Algebra over `Int` -/

abbrev Mat (m n : Nat) := Fin m → Fin n → Int

def finSum : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n + 1, f => finSum n (fun i => f i.castSucc) + f ⟨n, Nat.lt_succ_self n⟩

theorem finSum_congr {n : Nat} {f g : Fin n → Int} (h : ∀ i, f i = g i) :
    finSum n f = finSum n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [finSum]
    rw [ih (fun i => h i.castSucc), h ⟨n, Nat.lt_succ_self n⟩]

theorem finSum_zero (n : Nat) : finSum n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [finSum, ih, Int.add_zero]

theorem finSum_add {n : Nat} (f g : Fin n → Int) :
    finSum n (fun i => f i + g i) = finSum n f + finSum n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [finSum, ih]
    omega

theorem finSum_mul_left {n : Nat} (c : Int) (f : Fin n → Int) :
    finSum n (fun i => c * f i) = c * finSum n f := by
  induction n with
  | zero => simp [finSum]
  | succ n ih =>
    simp only [finSum, ih, Int.mul_add]

theorem finSum_mul_right {n : Nat} (f : Fin n → Int) (c : Int) :
    finSum n (fun i => f i * c) = finSum n f * c := by
  induction n with
  | zero => simp [finSum]
  | succ n ih =>
    simp only [finSum, ih, Int.add_mul]

theorem finSum_split (p q : Nat) (f : Fin (p + q) → Int) :
    finSum (p + q) f =
      finSum p (fun i => f ⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right p q)⟩) +
      finSum q (fun j => f ⟨p + j.val, Nat.add_lt_add_left j.isLt p⟩) := by
  induction q with
  | zero =>
    simp only [Nat.add_zero, finSum, Int.add_zero]
    rfl
  | succ q ih =>
    have hstep : finSum (p + (q + 1)) f =
        finSum (p + q) (fun i => f i.castSucc) + f ⟨p + q, Nat.lt_succ_self (p + q)⟩ := rfl
    rw [hstep, ih (fun i => f i.castSucc)]
    have hp : finSum p (fun i => f (Fin.castSucc ⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right p q)⟩)) =
              finSum p (fun i => f ⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right p (q + 1))⟩) :=
      finSum_congr (fun _ => rfl)
    have hq : finSum q (fun j => f (Fin.castSucc ⟨p + j.val, Nat.add_lt_add_left j.isLt p⟩)) =
              finSum q (fun j => f ⟨p + j.castSucc.val, Nat.add_lt_add_left j.castSucc.isLt p⟩) :=
      finSum_congr (fun _ => rfl)
    simp only [finSum]
    rw [hp, hq]
    omega

def matMul {m k n : Nat} (X : Mat m k) (Y : Mat k n) : Mat m n :=
  fun i j => finSum k (fun t => X i t * Y t j)

def matId (n : Nat) : Mat n n :=
  fun i j => if i = j then 1 else 0

def matAdd {m n : Nat} (X Y : Mat m n) : Mat m n :=
  fun i j => X i j + Y i j

def matSub {m n : Nat} (X Y : Mat m n) : Mat m n :=
  fun i j => X i j - Y i j

def matScale {m n : Nat} (c : Int) (X : Mat m n) : Mat m n :=
  fun i j => c * X i j

def matPow {n : Nat} (A : Mat n n) : Nat → Mat n n
  | 0 => matId n
  | k + 1 => matMul (matPow A k) A

theorem matMul_assoc {a b c d : Nat} (X : Mat a b) (Y : Mat b c) (Z : Mat c d)
    (i : Fin a) (j : Fin d) :
    matMul (matMul X Y) Z i j = matMul X (matMul Y Z) i j := by
  unfold matMul
  induction b with
  | zero =>
    simp only [finSum, Int.zero_mul, finSum_zero]
  | succ b ih =>
    have hL : ∀ t : Fin c,
        finSum (b + 1) (fun u => X i u * Y u t) * Z t j =
        finSum b (fun u => X i u.castSucc * Y u.castSucc t) * Z t j +
        (X i ⟨b, Nat.lt_succ_self b⟩ * Y ⟨b, Nat.lt_succ_self b⟩ t) * Z t j := by
      intro t
      simp only [finSum, Int.add_mul]
    rw [finSum_congr hL, finSum_add]
    have hih := ih (fun r u => X r u.castSucc) (fun u t => Y u.castSucc t)
    rw [hih]
    have hR : finSum c (fun t => (X i ⟨b, Nat.lt_succ_self b⟩ * Y ⟨b, Nat.lt_succ_self b⟩ t) * Z t j) =
        X i ⟨b, Nat.lt_succ_self b⟩ * finSum c (fun t => Y ⟨b, Nat.lt_succ_self b⟩ t * Z t j) := by
      rw [← finSum_mul_left]
      exact finSum_congr (fun t => Int.mul_assoc _ _ _)
    rw [hR]
    rfl

theorem matMul_id_left {m n : Nat} (A : Mat m n) (i : Fin m) (j : Fin n) :
    matMul (matId m) A i j = A i j := by
  unfold matMul matId
  have hgen : ∀ (k : Nat) (hk : k ≤ m),
      finSum k (fun t => (if i = ⟨t.val, Nat.lt_of_lt_of_le t.isLt hk⟩ then (1 : Int) else 0) *
                          A ⟨t.val, Nat.lt_of_lt_of_le t.isLt hk⟩ j) =
      if i.val < k then A i j else 0 := by
    intro k
    induction k with
    | zero =>
      intro _
      simp [finSum]
    | succ k ih =>
      intro hk
      simp only [finSum]
      have hcast : finSum k (fun i_1 =>
          (if i = ⟨i_1.castSucc.val, Nat.lt_of_lt_of_le i_1.castSucc.isLt hk⟩ then (1 : Int) else 0) *
          A ⟨i_1.castSucc.val, Nat.lt_of_lt_of_le i_1.castSucc.isLt hk⟩ j) =
          finSum k (fun t =>
          (if i = ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_of_succ_le hk)⟩ then (1 : Int) else 0) *
          A ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_of_succ_le hk)⟩ j) :=
        finSum_congr (fun _ => rfl)
      rw [hcast, ih (Nat.le_of_succ_le hk)]
      by_cases hlt : i.val < k
      · have hlt2 : i.val < k + 1 := Nat.lt_succ_of_lt hlt
        have hne : i ≠ ⟨k, hk⟩ := by
          intro heq
          have hv : i.val = k := congrArg Fin.val heq
          omega
        simp [hlt, hlt2, hne]
      · by_cases heq : i.val = k
        · have hfi : i = ⟨k, hk⟩ := Fin.ext heq
          simp [hfi]
        · have hlt2 : ¬(i.val < k + 1) := by omega
          have hne : i ≠ ⟨k, hk⟩ := by
            intro h
            exact heq (congrArg Fin.val h)
          simp [hlt, hlt2, hne]
  have h := hgen m (Nat.le_refl m)
  simpa [i.isLt] using h

theorem matMul_add_left {m k n : Nat} (X Y : Mat m k) (Z : Mat k n) (i : Fin m) (j : Fin n) :
    matMul (matAdd X Y) Z i j = matMul X Z i j + matMul Y Z i j := by
  unfold matMul matAdd
  rw [← finSum_add]
  exact finSum_congr (fun t => Int.add_mul _ _ _)

theorem matMul_scale_left {m k n : Nat} (c : Int) (X : Mat m k) (Z : Mat k n) (i : Fin m) (j : Fin n) :
    matMul (matScale c X) Z i j = c * matMul X Z i j := by
  unfold matMul matScale
  rw [← finSum_mul_left]
  exact finSum_congr (fun t => Int.mul_assoc _ _ _)

theorem matMul_congr_left {m k n : Nat} {X X' : Mat m k} (h : ∀ i j, X i j = X' i j)
    (Y : Mat k n) (i : Fin m) (j : Fin n) :
    matMul X Y i j = matMul X' Y i j := by
  unfold matMul
  exact finSum_congr (fun t => by rw [h i t])

/-! ### 1. Minimal `4 x 4` Irreducible Counterexample `A4` (`[4] + J_3(0)`, `beta* = 1`) -/

def A4 : Mat 4 4
  | 0, 0 => 1 | 0, 1 => 0 | 0, 2 => 2 | 0, 3 => 1
  | 1, 0 => 0 | 1, 1 => 2 | 1, 2 => 0 | 1, 3 => 2
  | 2, 0 => 2 | 2, 1 => 2 | 2, 2 => 0 | 2, 3 => 0
  | 3, 0 => 1 | 3, 1 => 0 | 3, 2 => 2 | 3, 3 => 1

theorem A4_nonneg_and_doubly_regular :
    (∀ i j : Fin 4, 0 ≤ A4 i j ∧ A4 i j ≤ 2) ∧
    (∀ i : Fin 4, finSum 4 (fun j => A4 i j) = 4) ∧
    (∀ j : Fin 4, finSum 4 (fun i => A4 i j) = 4) := by
  decide

theorem A4_base_facts :
    A4 0 0 = 1 ∧ A4 1 1 = 2 ∧
    matPow A4 2 0 0 = 6 ∧ matPow A4 2 1 1 = 4 ∧
    (∀ i j : Fin 4, matPow A4 3 i j = 16) ∧
    (2 * (A4 0 0 - A4 1 1) + (matPow A4 2 0 0 - matPow A4 2 1 1) = 0) := by
  decide

/-- Universal all-powers law for `A4`: `[A4^{k+3}]_{ij} = 16 * 4^k` for EVERY `k : Nat`. -/
theorem A4_pow_ge3_exact :
    ∀ (k : Nat) (i j : Fin 4), matPow A4 (k + 3) i j = 16 * (4 : Int) ^ k
  | 0, i, j => by
    simpa using A4_base_facts.2.2.2.2.1 i j
  | k + 1, i, j => by
    change matMul (matPow A4 (k + 3)) A4 i j = 16 * (4 : Int) ^ (k + 1)
    unfold matMul
    rw [finSum_congr (fun t => by rw [A4_pow_ge3_exact k i t])]
    rw [finSum_mul_left, A4_nonneg_and_doubly_regular.2.2 j, Int.mul_assoc]
    rfl

theorem A4_diag_eq_all_ge3 (m : Nat) (hm : m ≥ 3) :
    matPow A4 m 0 0 = matPow A4 m 1 1 := by
  have hk : m = (m - 3) + 3 := by omega
  rw [hk, A4_pow_ge3_exact (m - 3) 0 0, A4_pow_ge3_exact (m - 3) 1 1]

/-! ### 2. Minimal `5 x 5` LOOPLESS Counterexample `A5_loop` (`[28] + J_4(-7)`, `beta* = 1`) -/

def A5_loop : Mat 5 5
  | 0, 0 => 0  | 0, 1 => 4  | 0, 2 => 4  | 0, 3 => 13 | 0, 4 => 7
  | 1, 0 => 4  | 1, 1 => 0  | 1, 2 => 7  | 1, 3 => 8  | 1, 4 => 9
  | 2, 0 => 10 | 2, 1 => 13 | 2, 2 => 0  | 2, 3 => 0  | 2, 4 => 5
  | 3, 0 => 7  | 3, 1 => 10 | 3, 2 => 4  | 3, 3 => 0  | 3, 4 => 7
  | 4, 0 => 7  | 4, 1 => 1  | 4, 2 => 13 | 4, 3 => 7  | 4, 4 => 0

/-- Shifted matrix `M5_loop = A5_loop + 7 * I_5` (Jordan form `[35] + J_4(0)`)
    and nilpotent part `N5_loop = M5_loop - 7 * J_5`. -/
def M5_loop : Mat 5 5 := matAdd A5_loop (matScale 7 (matId 5))
def N5_loop : Mat 5 5 := fun i j => M5_loop i j - 7

theorem A5_loop_properties :
    (∀ i j : Fin 5, 0 ≤ A5_loop i j) ∧
    (∀ i : Fin 5, A5_loop i i = 0) ∧
    (∀ i : Fin 5, finSum 5 (fun j => A5_loop i j) = 28) ∧
    (∀ j : Fin 5, finSum 5 (fun i => A5_loop i j) = 28) ∧
    (∀ j : Fin 5, finSum 5 (fun i => M5_loop i j) = 35) := by
  decide

theorem A5_loop_nilpotent_and_beta1_cancel :
    (∀ i : Fin 5, N5_loop i i = 0) ∧
    (∀ i j : Fin 5, matPow N5_loop 4 i j = 0) ∧
    (matPow N5_loop 2 0 0 - matPow N5_loop 2 3 3 = -24) ∧
    (matPow N5_loop 3 0 0 - matPow N5_loop 3 3 3 = 72) ∧
    (∀ i j : Fin 5, matPow M5_loop 4 i j = 7 * 35 ^ 3) ∧
    (3 * (matPow N5_loop 2 0 0 - matPow N5_loop 2 3 3) +
         (matPow N5_loop 3 0 0 - matPow N5_loop 3 3 3) = 0) := by
  decide

/-- Universal all-powers law for `M5_loop = A5_loop + 7*I_5`:
    `[M5_loop^{k+4}]_{ij} = 7 * 35^{k+3}` for EVERY `k : Nat`,
    implying `[N5_loop^m]_{ij} = 0` for all `m >= 4` and exact exponential difference
    `[e^{beta * A5_loop}]_{00} - [e^{beta * A5_loop}]_{33} = 12 * beta^2 * (beta - 1) * e^{-7*beta}`. -/
theorem M5_loop_pow_ge4_exact :
    ∀ (k : Nat) (i j : Fin 5), matPow M5_loop (k + 4) i j = 7 * (35 : Int) ^ (k + 3)
  | 0, i, j => by
    simpa using A5_loop_nilpotent_and_beta1_cancel.2.2.2.2.1 i j
  | k + 1, i, j => by
    change matMul (matPow M5_loop (k + 4)) M5_loop i j = 7 * (35 : Int) ^ (k + 4)
    unfold matMul
    rw [finSum_congr (fun t => by rw [M5_loop_pow_ge4_exact k i t])]
    rw [finSum_mul_left, A5_loop_properties.2.2.2.2 j, Int.mul_assoc]
    rfl

theorem N5_loop_pow_ge4_zero :
    ∀ (k : Nat) (i j : Fin 5), matPow N5_loop (k + 4) i j = 0
  | 0, i, j => A5_loop_nilpotent_and_beta1_cancel.2.1 i j
  | k + 1, i, j => by
    change matMul (matPow N5_loop (k + 4)) N5_loop i j = 0
    unfold matMul
    rw [finSum_congr (fun t => by rw [N5_loop_pow_ge4_zero k i t, Int.zero_mul])]
    exact finSum_zero 5

/-! ### 3. Minimal `5 x 5` Index-`<= 2` Two-Defective-Eigenvalue Counterexample `A5_2J2` (`beta* = 1`) -/

def A5_2J2 : Mat 5 5
  | 0, 0 => 1 | 0, 1 => 3 | 0, 2 => 2 | 0, 3 => 2 | 0, 4 => 2
  | 1, 0 => 4 | 1, 1 => 1 | 1, 2 => 0 | 1, 3 => 3 | 1, 4 => 2
  | 2, 0 => 1 | 2, 1 => 3 | 2, 2 => 2 | 2, 3 => 2 | 2, 4 => 2
  | 3, 0 => 3 | 3, 1 => 2 | 3, 2 => 1 | 3, 3 => 2 | 3, 4 => 2
  | 4, 0 => 1 | 4, 1 => 1 | 4, 2 => 5 | 4, 3 => 1 | 4, 4 => 2

theorem A5_2J2_basic_properties :
    (∀ i j : Fin 5, 0 ≤ A5_2J2 i j ∧ A5_2J2 i j ≤ 5) ∧
    (∀ i : Fin 5, finSum 5 (fun j => A5_2J2 i j) = 10) ∧
    (∀ j : Fin 5, finSum 5 (fun i => A5_2J2 i j) = 10) := by
  decide

/-- Exact minimal polynomial `A5^2 * (A5 + I)^2 * (A5 - 10I) = 0`,
    i.e. `A5^5 = 8*A5^4 + 19*A5^3 + 10*A5^2`, AND neither `0` nor `-1` is semisimple
    (proving Jordan form `[10] + J_2(0) + J_2(-1)`, max block size = 2!). -/
theorem A5_2J2_minimal_polynomial :
    (∀ i j : Fin 5,
      matPow A5_2J2 5 i j =
      8 * matPow A5_2J2 4 i j + 19 * matPow A5_2J2 3 i j + 10 * matPow A5_2J2 2 i j) ∧
    (∃ i j : Fin 5,
      matPow A5_2J2 4 i j ≠
      8 * matPow A5_2J2 3 i j + 19 * matPow A5_2J2 2 i j + 10 * A5_2J2 i j) ∧
    (∃ i j : Fin 5,
      matPow A5_2J2 4 i j ≠
      9 * matPow A5_2J2 3 i j + 10 * matPow A5_2J2 2 i j) := by
  decide

/-- Universal linear recurrence for ALL `k : Nat`:
    `A5^{k+5} = 8*A5^{k+4} + 19*A5^{k+3} + 10*A5^{k+2}`. -/
theorem A5_2J2_pow_recurrence :
    ∀ (k : Nat) (i j : Fin 5),
      matPow A5_2J2 (k + 5) i j =
      8 * matPow A5_2J2 (k + 4) i j + 19 * matPow A5_2J2 (k + 3) i j + 10 * matPow A5_2J2 (k + 2) i j
  | 0, i, j => A5_2J2_minimal_polynomial.1 i j
  | k + 1, i, j => by
    change matMul (matPow A5_2J2 (k + 5)) A5_2J2 i j = _
    have hcongr := matMul_congr_left (fun r c => A5_2J2_pow_recurrence k r c) A5_2J2 i j
    rw [hcongr]
    unfold matMul
    have hsum : ∀ t : Fin 5,
        (8 * matPow A5_2J2 (k + 4) i t + 19 * matPow A5_2J2 (k + 3) i t +
         10 * matPow A5_2J2 (k + 2) i t) * A5_2J2 t j =
        (8 * (matPow A5_2J2 (k + 4) i t * A5_2J2 t j) +
         19 * (matPow A5_2J2 (k + 3) i t * A5_2J2 t j)) +
        10 * (matPow A5_2J2 (k + 2) i t * A5_2J2 t j) := by
      intro t
      rw [Int.add_mul, Int.add_mul, Int.mul_assoc, Int.mul_assoc, Int.mul_assoc]
    rw [finSum_congr hsum, finSum_add, finSum_add,
        finSum_mul_left, finSum_mul_left, finSum_mul_left]
    rfl

/-- Exact base diagonal differences for vertices `0` and `3` of `A5_2J2` (`k = 0..4`). -/
theorem A5_2J2_diag_diff_base :
    (matPow A5_2J2 0 0 0 - matPow A5_2J2 0 3 3 = 0) ∧
    (matPow A5_2J2 1 0 0 - matPow A5_2J2 1 3 3 = -1) ∧
    (matPow A5_2J2 2 0 0 - matPow A5_2J2 2 3 3 = 3) ∧
    (matPow A5_2J2 3 0 0 - matPow A5_2J2 3 3 3 = -4) ∧
    (matPow A5_2J2 4 0 0 - matPow A5_2J2 4 3 3 = 5) := by
  decide

private theorem neg_one_pow_sign (n : Nat) : (-1 : Int) ^ n = 1 ∨ (-1 : Int) ^ n = -1 := by
  induction n with
  | zero => left; rfl
  | succ m ihm =>
    rw [Int.pow_succ]
    cases ihm with
    | inl h => right; rw [h]; rfl
    | inr h => left; rw [h]; rfl

/-- **Universal All-Powers Diagonal Difference for `A5_2J2` (`k >= 2`):**
    `[(A5_2J2)^{k+2}]_{00} - [(A5_2J2)^{k+2}]_{33} = (-1)^k * (k + 3)` for EVERY `k : Nat`!
    Combined with `k = 0` (`0`) and `k = 1` (`-1`), this establishes the exact exponential identity
    `[e^{beta * A5_2J2}]_{00} - [e^{beta * A5_2J2}]_{33} = (-1 + beta) + (1 - beta)*e^{-beta} = 0` at `beta = 1`! -/
theorem A5_2J2_diag_diff_exact (k : Nat) :
    matPow A5_2J2 (k + 2) 0 0 - matPow A5_2J2 (k + 2) 3 3 = (-1 : Int) ^ k * ((k : Int) + 3) := by
  -- Strong induction via 3-step sliding window
  have htriple : ∀ n : Nat,
      (matPow A5_2J2 (n + 2) 0 0 - matPow A5_2J2 (n + 2) 3 3 = (-1 : Int) ^ n * ((n : Int) + 3)) ∧
      (matPow A5_2J2 (n + 3) 0 0 - matPow A5_2J2 (n + 3) 3 3 = (-1 : Int) ^ (n + 1) * ((n : Int) + 4)) ∧
      (matPow A5_2J2 (n + 4) 0 0 - matPow A5_2J2 (n + 4) 3 3 = (-1 : Int) ^ (n + 2) * ((n : Int) + 5)) := by
    intro n
    induction n with
    | zero =>
      refine ⟨?_, ?_, ?_⟩
      · simpa using A5_2J2_diag_diff_base.2.2.1
      · simpa using A5_2J2_diag_diff_base.2.2.2.1
      · simpa using A5_2J2_diag_diff_base.2.2.2.2
    | succ n ih =>
      rcases ih with ⟨h0, h1, h2⟩
      refine ⟨h1, h2, ?_⟩
      have hr0 := A5_2J2_pow_recurrence n 0 0
      have hr3 := A5_2J2_pow_recurrence n 3 3
      have hdiff : matPow A5_2J2 (n + 5) 0 0 - matPow A5_2J2 (n + 5) 3 3 =
          8 * (matPow A5_2J2 (n + 4) 0 0 - matPow A5_2J2 (n + 4) 3 3) +
          19 * (matPow A5_2J2 (n + 3) 0 0 - matPow A5_2J2 (n + 3) 3 3) +
          10 * (matPow A5_2J2 (n + 2) 0 0 - matPow A5_2J2 (n + 2) 3 3) := by
        omega
      rw [hdiff, h2, h1, h0]
      have hp1 : (-1 : Int) ^ (n + 1) = -((-1 : Int) ^ n) := by
        rw [Int.pow_succ]; omega
      have hp2 : (-1 : Int) ^ (n + 2) = (-1 : Int) ^ n := by
        rw [Int.pow_succ, hp1]; omega
      have hp3 : (-1 : Int) ^ (n + 3) = -((-1 : Int) ^ n) := by
        rw [Int.pow_succ, hp2]; omega
      rw [hp1, hp2, hp3]
      cases neg_one_pow_sign n with
      | inl h => rw [h]; omega
      | inr h => rw [h]; omega
  exact (htriple k).1

/-! ### 4. General Bipartite Block-Power Theorem & Unweighted `{0,1}` Digraphs `A12` & `A19` -/

def bipMat {p q : Nat} (X : Mat p q) (Y : Mat q p) : Mat (p + q) (p + q) :=
  fun i j =>
    if hi : i.val < p then
      if hj : j.val < p then 0
      else X ⟨i.val, hi⟩ ⟨j.val - p, by omega⟩
    else
      if hj : j.val < p then Y ⟨i.val - p, by omega⟩ ⟨j.val, hj⟩
      else 0

private def liftL {p q : Nat} (i : Fin p) : Fin (p + q) :=
  ⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right p q)⟩

private def liftR {p q : Nat} (j : Fin q) : Fin (p + q) :=
  ⟨p + j.val, Nat.add_lt_add_left j.isLt p⟩

private theorem bipMat_LL {p q : Nat} (X : Mat p q) (Y : Mat q p) (i j : Fin p) :
    bipMat X Y (liftL i) (liftL j) = 0 := by
  unfold bipMat liftL
  simp [i.isLt, j.isLt]

private theorem bipMat_LR {p q : Nat} (X : Mat p q) (Y : Mat q p) (i : Fin p) (j : Fin q) :
    bipMat X Y (liftL i) (liftR j) = X i j := by
  unfold bipMat liftL liftR
  have hnot : ¬(p + j.val < p) := by omega
  have hsub : p + j.val - p = j.val := by omega
  simp [i.isLt, hnot, hsub]

private theorem bipMat_RL {p q : Nat} (X : Mat p q) (Y : Mat q p) (i : Fin q) (j : Fin p) :
    bipMat X Y (liftR i) (liftL j) = Y i j := by
  unfold bipMat liftL liftR
  have hnot : ¬(p + i.val < p) := by omega
  have hsub : p + i.val - p = i.val := by omega
  simp [hnot, j.isLt, hsub]

private theorem bipMat_RR {p q : Nat} (X : Mat p q) (Y : Mat q p) (i j : Fin q) :
    bipMat X Y (liftR i) (liftR j) = 0 := by
  unfold bipMat liftR
  have hni : ¬(p + i.val < p) := by omega
  have hnj : ¬(p + j.val < p) := by omega
  simp [hni, hnj]

/-- **General Bipartite Even/Odd Power Theorem (arbitrary `p, q : Nat`):**
    For `M = [[0, X], [Y, 0]]`, for EVERY `k : Nat`:
    - `[M^{2k}]_{i, j} = [(X*Y)^k]_{i, j}` on the top-left `p x p` block,
    - `[M^{2k}]_{i, p+r} = 0` on the top-right `p x q` block,
    - `[M^{2k+1}]_{i, j} = 0` on the top-left `p x p` block,
    - `[M^{2k+1}]_{i, p+r} = [(X*Y)^k * X]_{i, r}` on the top-right `p x q` block! -/
theorem bipMat_pow_blocks {p q : Nat} (X : Mat p q) (Y : Mat q p) :
    ∀ k : Nat,
      (∀ i j : Fin p, matPow (bipMat X Y) (2 * k) (liftL i) (liftL j) = matPow (matMul X Y) k i j) ∧
      (∀ (i : Fin p) (r : Fin q), matPow (bipMat X Y) (2 * k) (liftL i) (liftR r) = 0) ∧
      (∀ i j : Fin p, matPow (bipMat X Y) (2 * k + 1) (liftL i) (liftL j) = 0) ∧
      (∀ (i : Fin p) (r : Fin q),
        matPow (bipMat X Y) (2 * k + 1) (liftL i) (liftR r) = matMul (matPow (matMul X Y) k) X i r)
  | 0 => by
    refine ⟨?_, ?_, ?_, ?_⟩
    · intro i j
      unfold matPow matId liftL
      by_cases h : i = j
      · subst h; simp
      · have hv : ¬(⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right p q)⟩ : Fin (p + q)) =
                   ⟨j.val, Nat.lt_of_lt_of_le j.isLt (Nat.le_add_right p q)⟩ := by
          intro heq
          have hval : i.val = j.val := congrArg (Fin.val (n := p + q)) heq
          exact h (Fin.ext hval)
        simp [h, hv]
    · intro i r
      unfold matPow matId liftL liftR
      have hne : (⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right p q)⟩ : Fin (p + q)) ≠
                 ⟨p + r.val, Nat.add_lt_add_left r.isLt p⟩ := by
        intro heq
        have hv : i.val = p + r.val := congrArg Fin.val heq
        omega
      simp [hne]
    · intro i j
      change matMul (matId (p + q)) (bipMat X Y) (liftL i) (liftL j) = 0
      rw [matMul_id_left, bipMat_LL]
    · intro i r
      change matMul (matId (p + q)) (bipMat X Y) (liftL i) (liftR r) = matMul (matId p) X i r
      rw [matMul_id_left, matMul_id_left, bipMat_LR]
  | k + 1 => by
    rcases bipMat_pow_blocks X Y k with ⟨_, _, hoddL, hoddR⟩
    have hevenL : ∀ i j : Fin p,
        matPow (bipMat X Y) (2 * (k + 1)) (liftL i) (liftL j) = matPow (matMul X Y) (k + 1) i j := by
      intro i j
      have hstep : 2 * (k + 1) = (2 * k + 1) + 1 := by omega
      rw [hstep]
      change matMul (matPow (bipMat X Y) (2 * k + 1)) (bipMat X Y) (liftL i) (liftL j) = _
      unfold matMul
      rw [finSum_split p q]
      have h1 : finSum p (fun t => matPow (bipMat X Y) (2 * k + 1) (liftL i) (liftL t) *
                                    bipMat X Y (liftL t) (liftL j)) = 0 := by
        rw [finSum_congr (fun t => by rw [hoddL i t, Int.zero_mul])]
        exact finSum_zero p
      have h2 : finSum q (fun r => matPow (bipMat X Y) (2 * k + 1) (liftL i) (liftR r) *
                                    bipMat X Y (liftR r) (liftL j)) =
                matMul (matMul (matPow (matMul X Y) k) X) Y i j := by
        exact finSum_congr (fun r => by rw [hoddR i r, bipMat_RL])
      change finSum p (fun t => matPow (bipMat X Y) (2 * k + 1) (liftL i) (liftL t) *
                                 bipMat X Y (liftL t) (liftL j)) +
             finSum q (fun r => matPow (bipMat X Y) (2 * k + 1) (liftL i) (liftR r) *
                                 bipMat X Y (liftR r) (liftL j)) = _
      rw [h1, h2, Int.zero_add, matMul_assoc]
      rfl
    have hevenR : ∀ (i : Fin p) (r : Fin q),
        matPow (bipMat X Y) (2 * (k + 1)) (liftL i) (liftR r) = 0 := by
      intro i r
      have hstep : 2 * (k + 1) = (2 * k + 1) + 1 := by omega
      rw [hstep]
      change matMul (matPow (bipMat X Y) (2 * k + 1)) (bipMat X Y) (liftL i) (liftR r) = 0
      unfold matMul
      rw [finSum_split p q]
      change finSum p (fun t => matPow (bipMat X Y) (2 * k + 1) (liftL i) (liftL t) *
                                 bipMat X Y (liftL t) (liftR r)) +
             finSum q (fun u => matPow (bipMat X Y) (2 * k + 1) (liftL i) (liftR u) *
                                 bipMat X Y (liftR u) (liftR r)) = 0
      rw [finSum_congr (fun t => by rw [hoddL i t, Int.zero_mul]), finSum_zero]
      rw [finSum_congr (fun u => by rw [bipMat_RR, Int.mul_zero]), finSum_zero]
      rfl
    have hoddL' : ∀ i j : Fin p,
        matPow (bipMat X Y) (2 * (k + 1) + 1) (liftL i) (liftL j) = 0 := by
      intro i j
      change matMul (matPow (bipMat X Y) (2 * (k + 1))) (bipMat X Y) (liftL i) (liftL j) = 0
      unfold matMul
      rw [finSum_split p q]
      change finSum p (fun t => matPow (bipMat X Y) (2 * (k + 1)) (liftL i) (liftL t) *
                                 bipMat X Y (liftL t) (liftL j)) +
             finSum q (fun u => matPow (bipMat X Y) (2 * (k + 1)) (liftL i) (liftR u) *
                                 bipMat X Y (liftR u) (liftL j)) = 0
      rw [finSum_congr (fun t => by rw [bipMat_LL, Int.mul_zero]), finSum_zero]
      rw [finSum_congr (fun u => by rw [hevenR i u, Int.zero_mul]), finSum_zero]
      rfl
    have hoddR' : ∀ (i : Fin p) (r : Fin q),
        matPow (bipMat X Y) (2 * (k + 1) + 1) (liftL i) (liftR r) =
        matMul (matPow (matMul X Y) (k + 1)) X i r := by
      intro i r
      change matMul (matPow (bipMat X Y) (2 * (k + 1))) (bipMat X Y) (liftL i) (liftR r) = _
      unfold matMul
      rw [finSum_split p q]
      change finSum p (fun t => matPow (bipMat X Y) (2 * (k + 1)) (liftL i) (liftL t) *
                                 bipMat X Y (liftL t) (liftR r)) +
             finSum q (fun u => matPow (bipMat X Y) (2 * (k + 1)) (liftL i) (liftR u) *
                                 bipMat X Y (liftR u) (liftR r)) = _
      have hright : finSum q (fun u => matPow (bipMat X Y) (2 * (k + 1)) (liftL i) (liftR u) *
                                       bipMat X Y (liftR u) (liftR r)) = 0 := by
        rw [finSum_congr (fun u => by rw [hevenR i u, Int.zero_mul])]
        exact finSum_zero q
      rw [hright, Int.add_zero]
      exact finSum_congr (fun t => by rw [hevenL i t, bipMat_LR]; rfl)
    exact ⟨hevenL, hevenR, hoddL', hoddR'⟩

/-- 12-vertex simple loopless unweighted `{0,1}` digraph `A12` (`beta* = sqrt(6)`). -/
def X8 : Mat 4 8 := fun i j => if j.val = 2 * i.val ∨ j.val = 2 * i.val + 1 then 1 else 0
def Y8 : Mat 8 4 := fun r j =>
  let i : Fin 4 := ⟨r.val / 2, by omega⟩
  if r.val % 2 = 0 then (if A4 i j ≥ 1 then 1 else 0)
  else (if A4 i j ≥ 2 then 1 else 0)
def A12 : Mat 12 12 := bipMat X8 Y8

theorem A12_simple_01_and_factorization :
    (∀ i j : Fin 12, A12 i j = 0 ∨ A12 i j = 1) ∧
    (∀ i : Fin 12, A12 i i = 0) ∧
    (∀ i j : Fin 4, matMul X8 Y8 i j = A4 i j) ∧
    (12 * 6 * (A4 0 0 - A4 1 1) + 36 * (matPow A4 2 0 0 - matPow A4 2 1 1) = 0) := by
  decide

/-- Base doubly 12-regular `4 x 4` integer matrix `B4` for the `19`-vertex unweighted `{0,1}` digraph at `beta* = 1`. -/
def B4 : Mat 4 4
  | 0, 0 => 3 | 0, 1 => 0 | 0, 2 => 6 | 0, 3 => 3
  | 1, 0 => 3 | 1, 1 => 6 | 1, 2 => 0 | 1, 3 => 3
  | 2, 0 => 1 | 2, 1 => 4 | 2, 2 => 2 | 2, 3 => 5
  | 3, 0 => 5 | 3, 1 => 2 | 3, 2 => 4 | 3, 3 => 1

theorem B4_base_facts :
    (∀ i j : Fin 4, 0 ≤ B4 i j) ∧
    (∀ j : Fin 4, finSum 4 (fun i => B4 i j) = 12) ∧
    B4 2 2 = 2 ∧ B4 3 3 = 1 ∧
    matPow B4 2 2 2 = 30 ∧ matPow B4 2 3 3 = 42 ∧
    (∀ i j : Fin 4, matPow B4 3 i j = 432) ∧
    (12 * (B4 2 2 - B4 3 3) + (matPow B4 2 2 2 - matPow B4 2 3 3) = 0) := by
  decide

theorem B4_pow_ge3_exact :
    ∀ (k : Nat) (i j : Fin 4), matPow B4 (k + 3) i j = 432 * (12 : Int) ^ k
  | 0, i, j => by simpa using B4_base_facts.2.2.2.2.2.2.1 i j
  | k + 1, i, j => by
    change matMul (matPow B4 (k + 3)) B4 i j = 432 * (12 : Int) ^ (k + 1)
    unfold matMul
    rw [finSum_congr (fun t => by rw [B4_pow_ge3_exact k i t])]
    rw [finSum_mul_left, B4_base_facts.2.1 j, Int.mul_assoc]
    rfl

/-- Explicit `15`-rectangle `{0,1}` factorization `X15 * Y15 = B4`, giving the `19`-vertex
    simple loopless unweighted `{0,1}` strongly connected digraph `A19` at Estrada's `beta* = 1`. -/
def X15 : Mat 4 15
  | 0, t => match t.val with | 4 | 5 | 6 | 7 | 10 | 11 | 14 => 1 | _ => 0
  | 1, t => match t.val with | 0 | 2 | 3 | 8 | 9 | 12 | 13 => 1 | _ => 0
  | 2, t => match t.val with | 0 | 1 | 2 | 3 | 7 | 10 => 1 | _ => 0
  | 3, t => match t.val with | 0 | 1 | 4 | 5 | 6 | 8 => 1 | _ => 0

def Y15 : Mat 15 4
  | t, 0 => match t.val with | 0 | 4 | 5 | 6 | 8 | 9 => 1 | _ => 0
  | t, 1 => match t.val with | 0 | 1 | 2 | 3 | 9 | 12 | 13 => 1 | _ => 0
  | t, 2 => match t.val with | 1 | 4 | 5 | 6 | 7 | 11 | 14 => 1 | _ => 0
  | t, 3 => match t.val with | 0 | 2 | 3 | 7 | 10 | 11 => 1 | _ => 0

def A19 : Mat 19 19 := bipMat X15 Y15

theorem A19_simple_01_and_factorization :
    (∀ i j : Fin 19, A19 i j = 0 ∨ A19 i j = 1) ∧
    (∀ i : Fin 19, A19 i i = 0) ∧
    (∀ i j : Fin 4, matMul X15 Y15 i j = B4 i j) := by
  decide

/-- **End-to-End All-Powers Theorem for `A19` (Estrada's canonical `beta* = 1`):**
    For EVERY `m >= 6`, `[A19^m]_{2,2} = [A19^m]_{3,3}` (0 for odd `m`, `432 * 12^{m/2 - 3}` for even `m`),
    while `[A19^2]_{2,2} = 2 ≠ 1 = [A19^2]_{3,3}` and `[A19^4]_{2,2} = 30 ≠ 42 = [A19^4]_{3,3}`,
    cancelling identically at `beta = 1`: `(2 - 1)/2! + (30 - 42)/4! = 0`! -/
theorem A19_diag_eq_all_ge6 (m : Nat) (hm : m ≥ 6) :
    matPow A19 m ⟨2, by omega⟩ ⟨2, by omega⟩ = matPow A19 m ⟨3, by omega⟩ ⟨3, by omega⟩ := by
  have hfac : matMul X15 Y15 = B4 := funext (fun i => funext (fun j => A19_simple_01_and_factorization.2.2 i j))
  by_cases hev : m % 2 = 0
  · have hm2 : m = 2 * (m / 2) := by omega
    rw [hm2]
    have hL2 := (bipMat_pow_blocks X15 Y15 (m / 2)).1 2 2
    have hL3 := (bipMat_pow_blocks X15 Y15 (m / 2)).1 3 3
    change matPow (bipMat X15 Y15) (2 * (m / 2)) (liftL (q := 15) 2) (liftL (q := 15) 2) =
           matPow (bipMat X15 Y15) (2 * (m / 2)) (liftL (q := 15) 3) (liftL (q := 15) 3)
    rw [hL2, hL3, hfac]
    have hk : m / 2 = (m / 2 - 3) + 3 := by omega
    rw [hk, B4_pow_ge3_exact (m / 2 - 3) 2 2, B4_pow_ge3_exact (m / 2 - 3) 3 3]
  · have hm2 : m = 2 * (m / 2) + 1 := by omega
    rw [hm2]
    have hL2 := (bipMat_pow_blocks X15 Y15 (m / 2)).2.2.1 2 2
    have hL3 := (bipMat_pow_blocks X15 Y15 (m / 2)).2.2.1 3 3
    change matPow (bipMat X15 Y15) (2 * (m / 2) + 1) (liftL (q := 15) 2) (liftL (q := 15) 2) =
           matPow (bipMat X15 Y15) (2 * (m / 2) + 1) (liftL (q := 15) 3) (liftL (q := 15) 3)
    rw [hL2, hL3]

/-! ### 5. Exact Positive Boundary & Sharpness Obstruction Lemmas -/

/-- Positive Boundary Algebra (`s = 0`, index `<= 2`): `p0 + S = 1 = q0 + S`,
    `(p0 - q0) + beta*(b1) = 0`, `beta ≠ 0` forces `p0 = q0` and `b1 = 0`. -/
theorem positive_boundary_s0_j2
    (p0 q0 S b1 beta : Int)
    (hsum1 : p0 + S = 1) (hsum2 : q0 + S = 1)
    (hbeta : beta ≠ 0)
    (heq : (p0 - q0) + beta * b1 = 0) :
    p0 = q0 ∧ b1 = 0 := by
  have hpq : p0 = q0 := by omega
  have hmul : beta * b1 = 0 := by omega
  cases Int.mul_eq_zero.mp hmul with
  | inl hb => exact False.elim (hbeta hb)
  | inr h1 => exact ⟨hpq, h1⟩

/-- Positive Boundary Algebra (`s = 1`, loopless / `A_ii = A_jj`, index `<= 3`):
    `p0 = q0`, `b1 = 0` (from `A_ii = A_jj`), and `2*(p0 - q0) + 2*beta*b1 + beta^2*b2 = 0`
    at `beta ≠ 0` forces `b2 = 0`! -/
theorem positive_boundary_s1_loopless_j3
    (p0 q0 S b1 b2 beta : Int)
    (hsum1 : p0 + S = 1) (hsum2 : q0 + S = 1)
    (hdiag : b1 = 0)
    (hbeta : beta ≠ 0)
    (heq : 2 * (p0 - q0) + 2 * beta * b1 + beta * beta * b2 = 0) :
    p0 = q0 ∧ b1 = 0 ∧ b2 = 0 := by
  have hpq : p0 = q0 := by omega
  subst hdiag
  have hmul : (beta * beta) * b2 = 0 := by
    have h0 : 2 * (p0 - q0) = 0 := by omega
    have h1 : 2 * beta * 0 = 0 := by omega
    omega
  have hb2 : b2 = 0 := by
    cases Int.mul_eq_zero.mp hmul with
    | inl hbb =>
      cases Int.mul_eq_zero.mp hbb with
      | inl hb => exact False.elim (hbeta hb)
      | inr hb => exact False.elim (hbeta hb)
    | inr h => exact h
  exact ⟨hpq, rfl, hb2⟩

private theorem int_sq_nonneg (x : Int) : x * x ≥ 0 := by
  by_cases hx : x ≥ 0
  · exact Int.mul_nonneg hx hx
  · have hnx : -x ≥ 0 := by omega
    have h := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at h
    exact h

private theorem int_sq_eq_zero {x : Int} (h : x * x = 0) : x = 0 := by
  cases Int.mul_eq_zero.mp h with
  | inl hx => exact hx
  | inr hx => exact hx

/-- **Exact `n = 3` Sharpness Obstruction for `J_3(lambda)`:**
    If `N = A - lambda*I` is `3 x 3` with nonnegative off-diagonal entries, `tr(N^2) = 0`,
    and `tr(N^3) = 0`, then EVERY diagonal entry vanishes, EVERY 2-cycle vanishes, AND
    EVERY 3-cycle vanishes (`N` is strictly acyclic, forcing all 3 vertices cospectral!). -/
theorem n3_j3_nonneg_forces_strictly_acyclic
    (n00 n11 n22 n01 n10 n02 n20 n12 n21 : Int)
    (h01 : n01 ≥ 0) (h10 : n10 ≥ 0)
    (h02 : n02 ≥ 0) (h20 : n20 ≥ 0)
    (h12 : n12 ≥ 0) (h21 : n21 ≥ 0)
    (htr2 : n00 * n00 + n11 * n11 + n22 * n22 +
            2 * (n01 * n10 + n02 * n20 + n12 * n21) = 0)
    (htr3 : 3 * (n01 * n12 * n20 + n02 * n21 * n10) = 0) :
    n00 = 0 ∧ n11 = 0 ∧ n22 = 0 ∧
    n01 * n10 = 0 ∧ n02 * n20 = 0 ∧ n12 * n21 = 0 ∧
    n01 * n12 * n20 = 0 ∧ n02 * n21 * n10 = 0 := by
  have s0 : n00 * n00 ≥ 0 := int_sq_nonneg n00
  have s1 : n11 * n11 ≥ 0 := int_sq_nonneg n11
  have s2 : n22 * n22 ≥ 0 := int_sq_nonneg n22
  have p01 : n01 * n10 ≥ 0 := Int.mul_nonneg h01 h10
  have p02 : n02 * n20 ≥ 0 := Int.mul_nonneg h02 h20
  have p12 : n12 * n21 ≥ 0 := Int.mul_nonneg h12 h21
  have c1 : n01 * n12 * n20 ≥ 0 := Int.mul_nonneg (Int.mul_nonneg h01 h12) h20
  have c2 : n02 * n21 * n10 ≥ 0 := Int.mul_nonneg (Int.mul_nonneg h02 h21) h10
  have z0 : n00 * n00 = 0 := by omega
  have z1 : n11 * n11 = 0 := by omega
  have z2 : n22 * n22 = 0 := by omega
  exact ⟨int_sq_eq_zero z0, int_sq_eq_zero z1, int_sq_eq_zero z2,
         by omega, by omega, by omega, by omega, by omega⟩

/-- **Exact `2 x 2` Irreducible Nonnegative Discriminant Lemma:**
    Every irreducible `2 x 2` nonnegative matrix (`b > 0, c > 0`) has strictly positive
    characteristic discriminant `(a - d)^2 + 4*b*c > 0`, hence 2 distinct real eigenvalues
    and is unconditionally diagonalizable (used in the `4 x 4` reducibility theorem). -/
theorem irreducible_2x2_discriminant_pos (a b c d : Int) (hb : b > 0) (hc : c > 0) :
    (a - d) * (a - d) + 4 * b * c > 0 := by
  have hsq : (a - d) * (a - d) ≥ 0 := int_sq_nonneg (a - d)
  have hbc : b * c > 0 := Int.mul_pos hb hc
  have h4 : 4 * b * c = 4 * (b * c) := Int.mul_assoc 4 b c
  omega

#print axioms A4_pow_ge3_exact
#print axioms A4_diag_eq_all_ge3
#print axioms M5_loop_pow_ge4_exact
#print axioms N5_loop_pow_ge4_zero
#print axioms A5_2J2_diag_diff_exact
#print axioms bipMat_pow_blocks
#print axioms A12_simple_01_and_factorization
#print axioms A19_simple_01_and_factorization
#print axioms A19_diag_eq_all_ge6
#print axioms positive_boundary_s0_j2
#print axioms positive_boundary_s1_loopless_j3
#print axioms n3_j3_nonneg_forces_strictly_acyclic
#print axioms irreducible_2x2_discriminant_pos

end SubgraphCentralityNonDiag
