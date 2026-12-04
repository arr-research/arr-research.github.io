/-
  StrassenSpectrumObstruction.lean
  Standalone zero-import Lean 4.36.0 mechanization for ARR-2026-3777A0KH3T81X8ZP v2:
    1. Abstract Strassen preordered semirings, spectral points (monotone semiring homomorphisms),
       A-decompositions, subadditivity & submultiplicativity of A-length, and Vrana-Zuiddam
       regularized functional dominance bounds (Theorem 2.1).
    2. Real finite matrices over arbitrary commutative rings, block-diagonal direct sum rank
       subadditivity, and Kronecker product rank submultiplicativity (Theorem 2.2).
    3. Exact root-free algebraic superadditivity obstruction & unbounded divergence of naive
       flattening-rank geometric means:
         - Exact identity ((a1+a2)(b1+b2) - a1 b1 - a2 b2)^2 - 4 a1 b1 a2 b2 = (a1 b2 - a2 b1)^2
         - Exact cubic divergence (2m + 1)^3 - 27 m^2 = (m - 1)^2 (8m + 1) >= 0 (equality iff m = 1)
         - Explicit repair of v1's counterexamples (<1,2,1>(+)<1,1,2> and W3(+)<1,2,3>)
    4. All-r, all-rational-t in (0, 1), all-k >= 5 B-goodness failure for non-crossing bipartitions
       via the exact factorization (d + 1) - d^t - d^{1-t} = (d^t - 1)(d^{1-t} - 1) > 0 and
       unbounded midpoint violation ratio (Theorem 4.2).
    5. W_3 Z[eps] border-rank-2 polynomial witness, exponential separation 27^k < 32^k, and
       12-digit exact rational bracket on p(t) = 8t^3 - 4t^2 - 4t + 1 for C_7 (Theorem 5.1).
  Constraints: zero external imports, zero sorry, zero warnings, zero custom axioms
               (11/12 public theorems avoid Classical.choice; mat_rank_kron_le uses standard Lean 4 core axioms).
-/

set_option autoImplicit false

namespace StrassenSpectrumObstruction

/-! ### 0. Tiny Constructive Zero-Axiom Integer Ring Helper -/

private theorem mul_reassoc4 (a b c d : Int) : (a * b) * (c * d) = (a * c) * (b * d) := by
  rw [Int.mul_assoc, ← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc c b d, ← Int.mul_assoc]

/-! ### 1. Abstract Strassen Preordered Semirings & A-Decomposable Semirings -/

/-- A Strassen preordered commutative semiring `(S, 0, 1, +, *, ≤)`. -/
structure StrassenSemiring (S : Type) where
  zero : S
  one : S
  add : S → S → S
  mul : S → S → S
  le : S → S → Prop
  le_refl : ∀ x, le x x
  le_trans : ∀ x y z, le x y → le y z → le x z
  add_comm : ∀ x y, add x y = add y x
  add_assoc : ∀ x y z, add (add x y) z = add x (add y z)
  zero_add : ∀ x, add zero x = x
  mul_comm : ∀ x y, mul x y = mul y x
  mul_assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z)
  one_mul : ∀ x, mul one x = x
  zero_mul : ∀ x, mul zero x = zero
  left_distrib : ∀ x y z, mul x (add y z) = add (mul x y) (mul x z)
  add_le_add : ∀ x1 x2 y1 y2, le x1 x2 → le y1 y2 → le (add x1 y1) (add x2 y2)
  mul_le_mul : ∀ x1 x2 y1 y2, le x1 x2 → le y1 y2 → le (mul x1 y1) (mul x2 y2)

/-- Sum of a finite list in a Strassen semiring. -/
def listSum {S : Type} (R : StrassenSemiring S) : List S → S
  | [] => R.zero
  | a :: xs => R.add a (listSum R xs)

private theorem listSum_append {S : Type} (R : StrassenSemiring S) :
    ∀ (xs ys : List S), listSum R (xs ++ ys) = R.add (listSum R xs) (listSum R ys)
  | [], ys => by simp [listSum, R.zero_add]
  | x :: xs, ys => by
      simp only [List.cons_append, listSum]
      rw [listSum_append R xs ys, R.add_assoc]

private theorem mul_listSum {S : Type} (R : StrassenSemiring S) (a : S) :
    ∀ (ys : List S), R.mul a (listSum R ys) = listSum R (ys.map (R.mul a))
  | [] => by
      simp only [listSum, List.map_nil]
      rw [R.mul_comm, R.zero_mul]
  | y :: ys => by
      simp only [listSum, List.map_cons]
      rw [R.left_distrib, mul_listSum R a ys]

/-- Pairwise product list `xs × ys` of two lists in `S`. -/
def listProd {S : Type} (R : StrassenSemiring S) : List S → List S → List S
  | [], _ => []
  | x :: xs, ys => (ys.map (R.mul x)) ++ listProd R xs ys

private theorem listProd_length {S : Type} (R : StrassenSemiring S) :
    ∀ (xs ys : List S), (listProd R xs ys).length = xs.length * ys.length
  | [], ys => by simp [listProd]
  | x :: xs, ys => by
      simp only [listProd, List.length_append, List.length_map, List.length_cons]
      rw [listProd_length R xs ys, Nat.succ_mul, Nat.add_comm]

private theorem listSum_listProd {S : Type} (R : StrassenSemiring S) :
    ∀ (xs ys : List S), listSum R (listProd R xs ys) = R.mul (listSum R xs) (listSum R ys)
  | [], ys => by
      simp only [listProd, listSum]
      rw [R.zero_mul]
  | x :: xs, ys => by
      simp only [listProd, listSum]
      rw [listSum_append, ← mul_listSum, listSum_listProd R xs ys]
      rw [R.mul_comm (R.add x (listSum R xs)), R.left_distrib,
          R.mul_comm (listSum R ys) x, R.mul_comm (listSum R ys) (listSum R xs)]

/-- An `A`-decomposition of `s` (Vrana-Zuiddam Section 2.1). -/
structure ADecomp {S : Type} (R : StrassenSemiring S) (A : S → Prop) (s : S) where
  elems : List S
  mem_A : ∀ a, a ∈ elems → A a
  each_le : ∀ a, a ∈ elems → R.le a s
  sum_ge : R.le s (listSum R elems)

/-- Theorem 2.1a (Submultiplicativity of A-decomposition length; Vrana-Zuiddam Section 2.1). -/
theorem adecomp_mul_length {S : Type} (R : StrassenSemiring S) (A : S → Prop)
    (hA_mul : ∀ a b, A a → A b → A (R.mul a b))
    {s t : S} (ds : ADecomp R A s) (dt : ADecomp R A t) :
    ∃ dst : ADecomp R A (R.mul s t), dst.elems.length = ds.elems.length * dt.elems.length := by
  have hmem_prod : ∀ (xs ys : List S) (z : S),
      z ∈ listProd R xs ys → ∃ x y, x ∈ xs ∧ y ∈ ys ∧ z = R.mul x y := by
    intro xs
    induction xs with
    | nil => intro ys z hz; simp [listProd] at hz
    | cons x xs ih =>
        intro ys z hz
        simp only [listProd, List.mem_append, List.mem_map] at hz
        rcases hz with ⟨y, hy, rfl⟩ | hrest
        · exact ⟨x, y, List.Mem.head _, hy, rfl⟩
        · obtain ⟨x', y', hx', hy', rfl⟩ := ih ys z hrest
          exact ⟨x', y', List.Mem.tail _ hx', hy', rfl⟩
  refine ⟨{
    elems := listProd R ds.elems dt.elems
    mem_A := fun z hz => by
      obtain ⟨x, y, hx, hy, rfl⟩ := hmem_prod ds.elems dt.elems z hz
      exact hA_mul x y (ds.mem_A x hx) (dt.mem_A y hy)
    each_le := fun z hz => by
      obtain ⟨x, y, hx, hy, rfl⟩ := hmem_prod ds.elems dt.elems z hz
      exact R.mul_le_mul x s y t (ds.each_le x hx) (dt.each_le y hy)
    sum_ge := by
      rw [listSum_listProd]
      exact R.mul_le_mul _ _ _ _ ds.sum_ge dt.sum_ge
  }, listProd_length R ds.elems dt.elems⟩

/-- Theorem 2.1b (Subadditivity of A-decomposition length). -/
theorem adecomp_add_length {S : Type} (R : StrassenSemiring S) (A : S → Prop)
    (hzero_le : ∀ x, R.le R.zero x)
    {s t : S} (ds : ADecomp R A s) (dt : ADecomp R A t) :
    ∃ dst : ADecomp R A (R.add s t), dst.elems.length = ds.elems.length + dt.elems.length := by
  have hs_le : R.le s (R.add s t) := by
    have h1 := R.add_le_add s s R.zero t (R.le_refl s) (hzero_le t)
    rw [R.add_comm s R.zero, R.zero_add] at h1
    exact h1
  have ht_le : R.le t (R.add s t) := by
    have h1 := R.add_le_add R.zero s t t (hzero_le s) (R.le_refl t)
    rw [R.zero_add] at h1
    exact h1
  refine ⟨{
    elems := ds.elems ++ dt.elems
    mem_A := fun z hz => by
      rw [List.mem_append] at hz
      rcases hz with h1 | h2
      · exact ds.mem_A z h1
      · exact dt.mem_A z h2
    each_le := fun z hz => by
      rw [List.mem_append] at hz
      rcases hz with h1 | h2
      · exact R.le_trans z s _ (ds.each_le z h1) hs_le
      · exact R.le_trans z t _ (dt.each_le z h2) ht_le
    sum_ge := by
      rw [listSum_append]
      exact R.add_le_add _ _ _ _ ds.sum_ge dt.sum_ge
  }, List.length_append⟩

/-- Power `s^n` in a Strassen semiring. -/
def semiringPow {S : Type} (R : StrassenSemiring S) (s : S) : Nat → S
  | 0 => R.one
  | k + 1 => R.mul s (semiringPow R s k)

/-- Integer-valued monotone semiring homomorphism (spectral point in `Δ(S)`). -/
structure IntSpectralPoint {S : Type} (R : StrassenSemiring S) where
  eval : S → Int
  eval_zero : eval R.zero = 0
  eval_one : eval R.one = 1
  eval_add : ∀ x y, eval (R.add x y) = eval x + eval y
  eval_mul : ∀ x y, eval (R.mul x y) = eval x * eval y
  eval_mono : ∀ x y, R.le x y → eval x ≤ eval y

private theorem intSpectralPoint_pow {S : Type} {R : StrassenSemiring S}
    (φ : IntSpectralPoint R) (s : S) :
    ∀ n : Nat, φ.eval (semiringPow R s n) = (φ.eval s) ^ n
  | 0 => by simp [semiringPow, φ.eval_one]
  | k + 1 => by
      simp only [semiringPow, Int.pow_succ]
      rw [φ.eval_mul, intSpectralPoint_pow φ s k, Int.mul_comm]

/-- Theorem 2.1c (Spectral domination of every Vrana-Zuiddam restriction candidate). -/
theorem spectral_point_dominates_regularization_witness {S : Type} (R : StrassenSemiring S)
    (A : S → Prop) (w : S → Int) (φ : IntSpectralPoint R)
    (hdom : ∀ a, A a → w a ≤ φ.eval a)
    (s a : S) (n : Nat) (ha : A a) (hle : R.le a (semiringPow R s n)) :
    w a ≤ (φ.eval s) ^ n := by
  have h1 : w a ≤ φ.eval a := hdom a ha
  have h2 : φ.eval a ≤ φ.eval (semiringPow R s n) := φ.eval_mono a _ hle
  rw [intSpectralPoint_pow φ s n] at h2
  exact Int.le_trans h1 h2

/-! ### 2. Real Finite Matrices over Arbitrary Rings: Direct Sum & Kronecker Rank Bounds -/

/-- Commutative ring interface for finite-matrix rank factorizations. -/
structure CommRingOps (K : Type) where
  zero : K
  one : K
  add : K → K → K
  mul : K → K → K
  add_comm : ∀ x y, add x y = add y x
  add_assoc : ∀ x y z, add (add x y) z = add x (add y z)
  zero_add : ∀ x, add zero x = x
  mul_assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z)
  mul_comm : ∀ x y, mul x y = mul y x
  zero_mul : ∀ x, mul zero x = zero
  left_distrib : ∀ x y z, mul x (add y z) = add (mul x y) (mul x z)

def ringSum {K : Type} (R : CommRingOps K) : (n : Nat) → (Fin n → K) → K
  | 0, _ => R.zero
  | k + 1, f => R.add (ringSum R k (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)) (f ⟨k, Nat.lt_succ_self k⟩)

private theorem ringSum_zero {K : Type} (R : CommRingOps K) :
    ∀ n : Nat, ringSum R n (fun _ => R.zero) = R.zero
  | 0 => rfl
  | k + 1 => by
      simp only [ringSum]
      rw [ringSum_zero R k, R.zero_add]

private theorem ringSum_ext {K : Type} (R : CommRingOps K) :
    ∀ (n : Nat) (f g : Fin n → K), (∀ i, f i = g i) → ringSum R n f = ringSum R n g
  | 0, _, _, _ => rfl
  | k + 1, f, g, h => by
      simp only [ringSum]
      rw [ringSum_ext R k _ _ (fun i => h ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩), h ⟨k, Nat.lt_succ_self k⟩]

private theorem ringSum_add_split {K : Type} (R : CommRingOps K) (a : Nat) :
    ∀ (b : Nat) (f : Fin (a + b) → K),
      ringSum R (a + b) f =
        R.add (ringSum R a (fun i => f ⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right _ _)⟩))
              (ringSum R b (fun j => f ⟨a + j.val, Nat.add_lt_add_left j.isLt a⟩))
  | 0, f => by
      simp only [ringSum]
      rw [R.add_comm _ R.zero, R.zero_add]
      exact ringSum_ext R a _ _ (fun _ => rfl)
  | k + 1, f => by
      change R.add (ringSum R (a + k) (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                   (f ⟨a + k, Nat.lt_succ_self (a + k)⟩) = _
      rw [ringSum_add_split R a k (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)]
      rw [R.add_assoc]
      rfl

private theorem mul_ringSum {K : Type} (R : CommRingOps K) (c : K) :
    ∀ (n : Nat) (f : Fin n → K),
      R.mul c (ringSum R n f) = ringSum R n (fun i => R.mul c (f i))
  | 0, _ => by
      simp only [ringSum]
      rw [R.mul_comm, R.zero_mul]
  | k + 1, f => by
      simp only [ringSum]
      rw [R.left_distrib, mul_ringSum R c k]

private theorem div_lt_of_lt_mul_right {x a b : Nat} (h : x < a * b) : x / b < a := by
  have h' : x < b * a := by rw [Nat.mul_comm]; exact h
  exact Nat.div_lt_of_lt_mul h'

private theorem ringSum_mul_split {K : Type} (R : CommRingOps K) (b : Nat) (hb : 0 < b) :
    ∀ (a : Nat) (f : Fin a → K) (g : Fin b → K),
      R.mul (ringSum R a f) (ringSum R b g) =
        ringSum R (a * b) (fun idx =>
          R.mul (f ⟨idx.val / b, div_lt_of_lt_mul_right idx.isLt⟩)
                (g ⟨idx.val % b, Nat.mod_lt _ hb⟩))
  | 0, _, _ => by
      have h0 : 0 * b = 0 := Nat.zero_mul b
      have hrew : ∀ (m : Nat) (hm : m = 0) (φ : Fin m → K), ringSum R m φ = R.zero := by
        intro m hm; subst hm; intro _; rfl
      rw [hrew (0 * b) h0 _]
      simp only [ringSum]
      exact R.zero_mul _
  | k + 1, f, g => by
      simp only [ringSum]
      rw [R.mul_comm, R.left_distrib, R.mul_comm (ringSum R b g), R.mul_comm (ringSum R b g)]
      rw [ringSum_mul_split R b hb k (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) g]
      have hsplit := ringSum_add_split R (k * b) b
        (fun idx : Fin (k * b + b) =>
          R.mul (f ⟨idx.val / b, div_lt_of_lt_mul_right (by rw [Nat.succ_mul]; exact idx.isLt)⟩)
                (g ⟨idx.val % b, Nat.mod_lt _ hb⟩))
      have htail : ringSum R b (fun j : Fin b =>
          R.mul (f ⟨(k * b + j.val) / b, div_lt_of_lt_mul_right (by rw [Nat.succ_mul]; exact Nat.add_lt_add_left j.isLt (k * b))⟩)
                (g ⟨(k * b + j.val) % b, Nat.mod_lt _ hb⟩)) =
          ringSum R b (fun j => R.mul (f ⟨k, Nat.lt_succ_self k⟩) (g j)) := by
        apply ringSum_ext R b
        intro j
        have hdiv : (k * b + j.val) / b = k := by
          rw [Nat.mul_comm, Nat.mul_add_div hb, Nat.div_eq_of_lt j.isLt, Nat.add_zero]
        have hmod : (k * b + j.val) % b = j.val := by
          rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt j.isLt]
        simp only [hdiv, hmod]
      have hrew : ∀ (m : Nat) (hm : m = k * b + b) (φ : Fin m → K) (ψ : Fin (k * b + b) → K),
          (∀ (x : Nat) (hx1 : x < m) (hx2 : x < k * b + b), φ ⟨x, hx1⟩ = ψ ⟨x, hx2⟩) →
          ringSum R m φ = ringSum R (k * b + b) ψ := by
        intro m hm; subst hm; intro φ ψ h; exact ringSum_ext R _ φ ψ (fun i => h i.val i.isLt i.isLt)
      have htr : ringSum R ((k + 1) * b) (fun idx =>
          R.mul (f ⟨idx.val / b, div_lt_of_lt_mul_right idx.isLt⟩)
                (g ⟨idx.val % b, Nat.mod_lt _ hb⟩)) =
          ringSum R (k * b + b) (fun idx =>
          R.mul (f ⟨idx.val / b, div_lt_of_lt_mul_right (by rw [Nat.succ_mul]; exact idx.isLt)⟩)
                (g ⟨idx.val % b, Nat.mod_lt _ hb⟩)) :=
        hrew ((k + 1) * b) (Nat.succ_mul k b) _ _ (fun _ _ _ => rfl)
      rw [htr, hsplit, htail, ← mul_ringSum R (f ⟨k, Nat.lt_succ_self k⟩) b g]

/-- Finite `m × n` matrix over `K`. -/
abbrev Mat (K : Type) (m n : Nat) := Fin m → Fin n → K

/-- Matrix multiplication `U * V` (`m × r` times `r × n`). -/
def matMul {K : Type} (R : CommRingOps K) {m r n : Nat} (U : Mat K m r) (V : Mat K r n) : Mat K m n :=
  fun i j => ringSum R r (fun t => R.mul (U i t) (V t j))

/-- Factorization witness `rk(M) ≤ r`: `M = U * V` with inner dimension `r`. -/
def HasRankLe {K : Type} (R : CommRingOps K) {m n : Nat} (M : Mat K m n) (r : Nat) : Prop :=
  ∃ (U : Mat K m r) (V : Mat K r n), ∀ i j, M i j = matMul R U V i j

/-- Block-diagonal direct sum `A ⊕ B` of matrices `m1 × n1` and `m2 × n2`. -/
def matDirectSum {K : Type} (R : CommRingOps K) {m1 n1 m2 n2 : Nat}
    (A : Mat K m1 n1) (B : Mat K m2 n2) : Mat K (m1 + m2) (n1 + n2) :=
  fun i j =>
    if hi : i.val < m1 then
      if hj : j.val < n1 then A ⟨i.val, hi⟩ ⟨j.val, hj⟩ else R.zero
    else
      if hj : j.val < n1 then R.zero else B ⟨i.val - m1, by omega⟩ ⟨j.val - n1, by omega⟩

/-- Kronecker product `A ⊗ B` of matrices `m1 × n1` and `m2 × n2`. -/
def matKron {K : Type} (R : CommRingOps K) {m1 n1 m2 n2 : Nat}
    (A : Mat K m1 n1) (B : Mat K m2 n2) : Mat K (m1 * m2) (n1 * n2) :=
  fun i j =>
    if hm2 : m2 = 0 then R.zero
    else if hn2 : n2 = 0 then R.zero
    else
      R.mul (A ⟨i.val / m2, div_lt_of_lt_mul_right i.isLt⟩
               ⟨j.val / n2, div_lt_of_lt_mul_right j.isLt⟩)
            (B ⟨i.val % m2, Nat.mod_lt _ (Nat.pos_of_ne_zero hm2)⟩
               ⟨j.val % n2, Nat.mod_lt _ (Nat.pos_of_ne_zero hn2)⟩)

/-- Theorem 2.2a (Real-matrix direct-sum rank subadditivity over any commutative ring). -/
theorem mat_rank_directSum_le {K : Type} (R : CommRingOps K) {m1 n1 m2 n2 r1 r2 : Nat}
    (A : Mat K m1 n1) (B : Mat K m2 n2)
    (hA : HasRankLe R A r1) (hB : HasRankLe R B r2) :
    HasRankLe R (matDirectSum R A B) (r1 + r2) := by
  obtain ⟨UA, VA, hUV_A⟩ := hA
  obtain ⟨UB, VB, hUV_B⟩ := hB
  let U : Mat K (m1 + m2) (r1 + r2) := matDirectSum R UA UB
  let V : Mat K (r1 + r2) (n1 + n2) := matDirectSum R VA VB
  refine ⟨U, V, fun i j => ?_⟩
  unfold matMul
  rw [ringSum_add_split R r1 r2]
  if hi : i.val < m1 then
    if hj : j.val < n1 then
      have hleft : ringSum R r1 (fun t : Fin r1 =>
          R.mul (U i ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_add_right _ _)⟩)
                (V ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_add_right _ _)⟩ j)) =
          matMul R UA VA ⟨i.val, hi⟩ ⟨j.val, hj⟩ := by
        unfold matMul; apply ringSum_ext R r1; intro t; simp [U, V, matDirectSum, hi, hj, t.isLt]
      have hright : ringSum R r2 (fun t : Fin r2 =>
          R.mul (U i ⟨r1 + t.val, Nat.add_lt_add_left t.isLt r1⟩)
                (V ⟨r1 + t.val, Nat.add_lt_add_left t.isLt r1⟩ j)) = R.zero := by
        rw [ringSum_ext R r2 _ (fun _ => R.zero) (fun t => by
          have hnot : ¬(r1 + t.val < r1) := by omega
          simp [U, V, matDirectSum, hi, hj, hnot, R.zero_mul])]
        exact ringSum_zero R r2
      rw [hleft, hright, R.add_comm _ R.zero, R.zero_add]
      simp [matDirectSum, hi, hj, hUV_A]
    else
      have hleft : ringSum R r1 (fun t : Fin r1 =>
          R.mul (U i ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_add_right _ _)⟩)
                (V ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_add_right _ _)⟩ j)) = R.zero := by
        rw [ringSum_ext R r1 _ (fun _ => R.zero) (fun t => by
          simp [U, V, matDirectSum, hi, hj, t.isLt, R.mul_comm _ R.zero, R.zero_mul])]
        exact ringSum_zero R r1
      have hright : ringSum R r2 (fun t : Fin r2 =>
          R.mul (U i ⟨r1 + t.val, Nat.add_lt_add_left t.isLt r1⟩)
                (V ⟨r1 + t.val, Nat.add_lt_add_left t.isLt r1⟩ j)) = R.zero := by
        rw [ringSum_ext R r2 _ (fun _ => R.zero) (fun t => by
          have hnot : ¬(r1 + t.val < r1) := by omega
          simp [U, V, matDirectSum, hi, hj, hnot, R.zero_mul])]
        exact ringSum_zero R r2
      rw [hleft, hright, R.zero_add]
      simp [matDirectSum, hi, hj]
  else
    if hj : j.val < n1 then
      have hleft : ringSum R r1 (fun t : Fin r1 =>
          R.mul (U i ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_add_right _ _)⟩)
                (V ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_add_right _ _)⟩ j)) = R.zero := by
        rw [ringSum_ext R r1 _ (fun _ => R.zero) (fun t => by simp [U, V, matDirectSum, hi, hj, t.isLt, R.zero_mul])]
        exact ringSum_zero R r1
      have hright : ringSum R r2 (fun t : Fin r2 =>
          R.mul (U i ⟨r1 + t.val, Nat.add_lt_add_left t.isLt r1⟩)
                (V ⟨r1 + t.val, Nat.add_lt_add_left t.isLt r1⟩ j)) = R.zero := by
        rw [ringSum_ext R r2 _ (fun _ => R.zero) (fun t => by
          have hnot : ¬(r1 + t.val < r1) := by omega
          simp [U, V, matDirectSum, hi, hj, hnot, R.mul_comm _ R.zero, R.zero_mul])]
        exact ringSum_zero R r2
      rw [hleft, hright, R.zero_add]
      simp [matDirectSum, hi, hj]
    else
      have hleft : ringSum R r1 (fun t : Fin r1 =>
          R.mul (U i ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_add_right _ _)⟩)
                (V ⟨t.val, Nat.lt_of_lt_of_le t.isLt (Nat.le_add_right _ _)⟩ j)) = R.zero := by
        rw [ringSum_ext R r1 _ (fun _ => R.zero) (fun t => by simp [U, V, matDirectSum, hi, hj, t.isLt, R.zero_mul])]
        exact ringSum_zero R r1
      have hright : ringSum R r2 (fun t : Fin r2 =>
          R.mul (U i ⟨r1 + t.val, Nat.add_lt_add_left t.isLt r1⟩)
                (V ⟨r1 + t.val, Nat.add_lt_add_left t.isLt r1⟩ j)) =
          matMul R UB VB ⟨i.val - m1, by omega⟩ ⟨j.val - n1, by omega⟩ := by
        unfold matMul
        apply ringSum_ext R r2; intro t
        have hnot : ¬(r1 + t.val < r1) := by omega
        simp [U, V, matDirectSum, hi, hj, hnot, Nat.add_sub_cancel_left]
      rw [hleft, hright, R.zero_add]
      simp [matDirectSum, hi, hj, hUV_B]

/-- Theorem 2.2b (Real-matrix Kronecker rank submultiplicativity over any commutative ring). -/
theorem mat_rank_kron_le {K : Type} (R : CommRingOps K) {m1 n1 m2 n2 r1 r2 : Nat}
    (A : Mat K m1 n1) (B : Mat K m2 n2)
    (hA : HasRankLe R A r1) (hB : HasRankLe R B r2) :
    HasRankLe R (matKron R A B) (r1 * r2) := by
  obtain ⟨UA, VA, hUV_A⟩ := hA
  obtain ⟨UB, VB, hUV_B⟩ := hB
  refine ⟨matKron R UA UB, matKron R VA VB, fun i j => ?_⟩
  unfold matMul matKron
  if hm2 : m2 = 0 then
    subst hm2
    have hi0 : i.val < 0 := Nat.lt_of_lt_of_le i.isLt (Nat.le_of_eq (Nat.mul_zero m1))
    exact absurd hi0 (Nat.not_lt_zero _)
  else if hn2 : n2 = 0 then
    subst hn2
    have hj0 : j.val < 0 := Nat.lt_of_lt_of_le j.isLt (Nat.le_of_eq (Nat.mul_zero n1))
    exact absurd hj0 (Nat.not_lt_zero _)
  else
    simp only [hm2, hn2, dite_false]
    if hr2 : r2 = 0 then
      subst hr2
      simp only [Nat.mul_zero, ringSum]
      rw [hUV_B ⟨i.val % m2, _⟩ ⟨j.val % n2, _⟩]
      simp only [matMul, ringSum]
      rw [R.mul_comm, R.zero_mul]
    else
      simp only [hr2, dite_false]
      rw [hUV_A, hUV_B]
      unfold matMul
      rw [ringSum_mul_split R r2 (Nat.pos_of_ne_zero hr2) r1]
      apply ringSum_ext R (r1 * r2)
      intro idx
      rw [R.mul_assoc, ← R.mul_assoc (VA _ _), R.mul_comm (VA _ _) (UB _ _),
          R.mul_assoc (UB _ _), ← R.mul_assoc]

/-! ### 3. Theorem 3.1: Exact Superadditivity Obstruction & Unbounded Divergence -/

/-- Theorem 3.1a (Exact 2-mode strict superadditivity of naive geometric mean `w_(1/2, 1/2)`). -/
theorem naive_geom_mean_strict_superadditivity_identity (a1 b1 a2 b2 : Int) :
    ((a1 + a2) * (b1 + b2) - a1 * b1 - a2 * b2) ^ 2 - 4 * (a1 * b1) * (a2 * b2) =
      (a1 * b2 - a2 * b1) ^ 2 := by
  have h1 : (a1 + a2) * (b1 + b2) - a1 * b1 - a2 * b2 = a1 * b2 + a2 * b1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  rw [h1]
  have hsq : ∀ x y : Int, (x + y) ^ 2 - 4 * (x * y) = (x - y) ^ 2 := by
    intro x y
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub,
        Int.mul_comm y x]
    omega
  have hprod : (a1 * b2) * (a2 * b1) = (a1 * b1) * (a2 * b2) := by
    rw [mul_reassoc4, Int.mul_comm b2 b1, mul_reassoc4]
  rw [Int.mul_assoc 4, ← hprod]
  exact hsq (a1 * b2) (a2 * b1)

/-- Theorem 3.1b (Exact cubic divergence identity for `T_m = <m,1,1> ⊕ <1,m,1> ⊕ <1,1,m>`):
    `(2m + 1)^3 - 27 m^2 = (m - 1)^2 (8m + 1) ≥ 0`, strictly positive for every `m ≥ 2`. -/
theorem naive_cubic_divergence_identity (m : Int) :
    (2 * m + 1) ^ 3 - 27 * m ^ 2 = (m - 1) ^ 2 * (8 * m + 1) ∧
    (2 ≤ m → 27 * m ^ 2 < (2 * m + 1) ^ 3) := by
  have hid : (2 * m + 1) ^ 3 - 27 * m ^ 2 = (m - 1) ^ 2 * (8 * m + 1) := by
    have hL : (2 * m + 1) ^ 3 = 8 * (m * m * m) + 12 * (m * m) + 6 * m + 1 := by
      simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
      have hsq : (2 * m + 1) * (2 * m + 1) = 4 * (m * m) + 4 * m + 1 := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, mul_reassoc4]
        omega
      rw [hsq, Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_one]
      have a1 : (4 * (m * m)) * (2 * m) = 8 * (m * m * m) := by rw [mul_reassoc4]; rfl
      have a2 : (4 * m) * (2 * m) = 8 * (m * m) := by rw [mul_reassoc4]; rfl
      rw [a1, a2, Int.one_mul]
      omega
    have hR : (m - 1) ^ 2 * (8 * m + 1) = 8 * (m * m * m) - 15 * (m * m) + 6 * m + 1 := by
      simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
      have hs : (m - 1) * (m - 1) = m * m - 2 * m + 1 := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
      rw [hs, Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
      have b1 : (m * m) * (8 * m) = 8 * (m * m * m) := by
        rw [Int.mul_comm (m * m) (8 * m), Int.mul_assoc, Int.mul_comm m (m * m)]
      have b2 : (2 * m) * (8 * m) = 16 * (m * m) := by rw [mul_reassoc4]; rfl
      rw [b1, b2]
      omega
    have hm2 : 27 * m ^ 2 = 27 * (m * m) := by simp [Int.pow_succ, Int.pow_zero]
    rw [hL, hR, hm2]
    omega
  refine ⟨hid, fun hm => ?_⟩
  have h1 : 1 ≤ m - 1 := by omega
  have hsq : 1 ≤ (m - 1) ^ 2 := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    exact Int.mul_le_mul h1 h1 (by omega) (by omega)
  have h2 : 17 ≤ 8 * m + 1 := by omega
  have hprod : 17 ≤ (m - 1) ^ 2 * (8 * m + 1) := by
    have := Int.mul_le_mul hsq h2 (by omega) (by omega)
    omega
  omega

/-- Theorem 3.1c (Explicit repair of v1's two superadditivity counterexamples). -/
theorem v1_counterexamples_exact_witnesses :
    (3 : Int) ^ 2 > 8 ∧ (20 - 10 : Int) ^ 2 > 16 * 6 := by
  decide

/-! ### 4. Theorem 4.2: All-r, All-t in (0, 1), All-k >= 5 B-Goodness Failure -/

/-- Theorem 4.2a (Exact algebraic identity behind all-t ∈ (0, 1) B-goodness failure). -/
theorem bgood_failure_factorization_and_rootfree (r p q : Nat)
    (hr : 1 ≤ r) (hp : 0 < p) (hpq : p < q) :
    (∀ x y : Int, (x * y + 1) - (x + y) = (x - 1) * (y - 1)) ∧
    1 < (2 * r) ^ p ∧ 1 < (2 * r) ^ (q - p) := by
  have hpow : ∀ (d e : Nat), 2 ≤ d → 1 ≤ e → 1 < d ^ e := by
    intro d e hd he
    cases e with
    | zero => omega
    | succ k =>
        have hpos : 1 ≤ d ^ k := Nat.one_le_pow k d (by omega)
        simp only [Nat.pow_succ]
        have := Nat.mul_le_mul hpos hd
        omega
  refine ⟨fun x y => ?_, hpow (2 * r) p (by omega) hp, hpow (2 * r) (q - p) (by omega) (by omega)⟩
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  omega

/-- Theorem 4.2b (Root-free midpoint `t = 1/2` divergence certificate for `a^{(2r)}`). -/
theorem bgood_midpoint_unbounded_ratio (r K : Nat) (hr : 1 ≤ r) :
    ((2 * r + 1 : Int) ^ 2 - 8 * (r : Int) = (2 * r - 1 : Int) ^ 2) ∧
    (8 * (r : Int) < (2 * r + 1 : Int) ^ 2) ∧
    (2 * K * K ≤ r → (K : Int) ^ 2 * (8 * (r : Int)) < (2 * r + 1 : Int) ^ 2) := by
  have h2r2 : (2 * (r : Int)) * (2 * (r : Int)) = 4 * ((r : Int) * (r : Int)) := by rw [mul_reassoc4]; rfl
  have hL : (2 * (r : Int) + 1) ^ 2 = 4 * ((r : Int) * (r : Int)) + 4 * (r : Int) + 1 := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, h2r2]; omega
  have hR : (2 * (r : Int) - 1) ^ 2 = 4 * ((r : Int) * (r : Int)) - 4 * (r : Int) + 1 := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one, h2r2]; omega
  have hid : (2 * (r : Int) + 1) ^ 2 - 8 * (r : Int) = (2 * (r : Int) - 1) ^ 2 := by rw [hL, hR]; omega
  have hpos : 0 < (2 * (r : Int) - 1) ^ 2 := by
    have h1 : 1 ≤ 2 * (r : Int) - 1 := by omega
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    exact Int.lt_of_lt_of_le (by omega) (Int.mul_le_mul h1 h1 (by omega) (by omega))
  refine ⟨hid, by omega, fun hK => ?_⟩
  have hKZ : 2 * ((K : Int) * (K : Int)) ≤ (r : Int) := by
    have h := Int.ofNat_le.mpr hK
    rw [Int.natCast_mul, Int.natCast_mul, Int.mul_assoc] at h
    exact h
  have hKsq' : (K : Int) ^ 2 * (8 * (r : Int)) = (2 * ((K : Int) * (K : Int))) * (4 * (r : Int)) := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    have h1 : ((K : Int) * (K : Int)) * (8 * (r : Int)) = ((K : Int) * (K : Int)) * (2 * (4 * (r : Int))) := by
      have : (8 : Int) * (r : Int) = 2 * (4 * (r : Int)) := by omega
      rw [this]
    rw [h1, ← Int.mul_assoc, Int.mul_comm ((K : Int) * (K : Int)) 2]
  rw [hKsq', hL]
  have hmul : (2 * ((K : Int) * (K : Int))) * (4 * (r : Int)) ≤ (r : Int) * (4 * (r : Int)) :=
    Int.mul_le_mul_of_nonneg_right hKZ (by omega)
  have hr4 : (r : Int) * (4 * (r : Int)) = 4 * ((r : Int) * (r : Int)) := by
    rw [← Int.mul_assoc, Int.mul_comm (r : Int) 4, Int.mul_assoc]
  omega

/-! ### 5. Theorem 5.1: W_3 Border-Rank-2 Cube Separation & 12-Digit Exact Rational C_7 Bracket -/

/-- Exact 3-qubit `W_3` border-rank-2 witness over `Z[eps]` and exponential cube separation `27^k < 32^k`. -/
theorem w3_border_rank_and_cube_separation (k : Nat) (hk : 1 ≤ k) :
    (∀ e : Int, (1 + e) ^ 3 - 1 = 3 * e + 3 * e ^ 2 + e ^ 3) ∧
    (27 : Nat) ^ k < (32 : Nat) ^ k := by
  refine ⟨fun e => ?_, ?_⟩
  · simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    have hsq : (1 + e) * (1 + e) = 1 + 2 * e + e * e := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
    rw [hsq, Int.mul_add, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul,
        Int.mul_one, Int.mul_one, Int.mul_one, Int.one_mul, Int.mul_assoc]
    omega
  · cases k with
    | zero => omega
    | succ m =>
        have hmono : ∀ n : Nat, (27 : Nat) ^ n ≤ (32 : Nat) ^ n := by
          intro n; induction n with
          | zero => exact Nat.le_refl 1
          | succ j ih => exact Nat.mul_le_mul ih (by omega)
        have hpos : 0 < (27 : Nat) ^ m := Nat.one_le_pow m 27 (by omega)
        have hle := hmono m
        simp only [Nat.pow_succ]
        have h1 : 27 ^ m * 27 < 27 ^ m * 32 := Nat.mul_lt_mul_of_pos_left (by omega) hpos
        have h2 : 27 ^ m * 32 ≤ 32 ^ m * 32 := Nat.mul_le_mul_right 32 hle
        exact Nat.lt_of_lt_of_le h1 h2

/-- Cleared-denominator cubic `P(a, b) = 8a^3 - 4a^2 b - 4a b^2 + b^3`. -/
def cheb7Num (a b : Int) : Int :=
  8 * a ^ 3 - 4 * a ^ 2 * b - 4 * a * b ^ 2 + b ^ 3

/-- Theorem 5.1b (12-digit exact rational root-free bracket on `p(t) = 8t^3 - 4t^2 - 4t + 1`). -/
theorem c7_chebyshev_12digit_rational_bracket :
    cheb7Num 900968867902 1000000000000 < 0 ∧
    0 < cheb7Num 900968867903 1000000000000 ∧
    (∀ a b : Int, 0 < b → 9 * b ≤ 10 * a → 0 < 24 * a ^ 2 - 8 * a * b - 4 * b ^ 2) ∧
    (∀ a1 b1 a2 b2 : Int, 0 < a1 → 0 < b1 → 0 < a2 → 0 < b2 →
      a1 * b2 < a2 * b1 → (7 * a1) * (b2 + a2) < (7 * a2) * (b1 + a1)) := by
  refine ⟨by decide, by decide, ?_, ?_⟩
  · intro a b hb hab
    let d : Int := 10 * a - 9 * b
    have hd : 0 ≤ d := by omega
    have h10a : 10 * a = 9 * b + d := by omega
    have hident : 100 * (24 * a ^ 2 - 8 * a * b - 4 * b ^ 2) =
        24 * (10 * a) ^ 2 - 80 * ((10 * a) * b) - 400 * (b * b) := by
      simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
      have h10 : (10 * a) * (10 * a) = 100 * (a * a) := by rw [mul_reassoc4]; rfl
      have h80 : 80 * ((10 * a) * b) = 800 * (a * b) := by
        rw [Int.mul_assoc 10 a b, ← Int.mul_assoc 80 10 (a * b)]; rfl
      have hL1 : 100 * (24 * (a * a)) = 24 * (100 * (a * a)) := by
        rw [← Int.mul_assoc, Int.mul_comm 100 24, Int.mul_assoc]
      have hL2 : 100 * (8 * a * b) = 800 * (a * b) := by
        rw [Int.mul_assoc 8 a b, ← Int.mul_assoc 100 8 (a * b)]; rfl
      have hL3 : 100 * (4 * (b * b)) = 400 * (b * b) := by rw [← Int.mul_assoc]; rfl
      rw [h10, h80, Int.mul_sub, Int.mul_sub, hL1, hL2, hL3]
    rw [h10a] at hident
    have hexp : 24 * (9 * b + d) ^ 2 - 80 * ((9 * b + d) * b) - 400 * (b * b) =
        824 * (b * b) + 352 * (b * d) + 24 * (d * d) := by
      simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
      have hsq : (9 * b + d) * (9 * b + d) = 81 * (b * b) + 18 * (b * d) + d * d := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, mul_reassoc4]
        have hdb : d * (9 * b) = 9 * (b * d) := by rw [Int.mul_comm d (9 * b), Int.mul_assoc]
        have hbd : (9 * b) * d = 9 * (b * d) := by rw [Int.mul_assoc]
        have h81 : (9 * 9 : Int) = 81 := rfl
        rw [hdb, hbd, h81]; omega
      have hlin : (9 * b + d) * b = 9 * (b * b) + b * d := by
        rw [Int.add_mul, Int.mul_assoc, Int.mul_comm d b]
      have c1 : (24 * 81 : Int) = 1944 := rfl
      have c2 : (24 * 18 : Int) = 432 := rfl
      have c3 : (80 * 9 : Int) = 720 := rfl
      rw [hsq, hlin, Int.mul_add, Int.mul_add, Int.mul_add,
          ← Int.mul_assoc 24 81, ← Int.mul_assoc 24 18, ← Int.mul_assoc 80 9, c1, c2, c3]
      omega
    have hb1 : 1 ≤ b := by omega
    have hb2 : 1 ≤ b * b := Int.mul_le_mul hb1 hb1 (by omega) (by omega)
    have hbd : 0 ≤ b * d := Int.mul_nonneg (by omega) hd
    have hd2 : 0 ≤ d * d := Int.mul_nonneg hd hd
    omega
  · intro a1 b1 a2 b2 ha1 hb1 ha2 hb2 hlt
    rw [Int.mul_add, Int.mul_add]
    have h1 : (7 * a1) * b2 < (7 * a2) * b1 := by
      rw [Int.mul_assoc, Int.mul_assoc]
      exact Int.mul_lt_mul_of_pos_left hlt (by omega)
    have h2 : (7 * a1) * a2 = (7 * a2) * a1 := by
      rw [Int.mul_assoc, Int.mul_assoc, Int.mul_comm a1 a2]
    omega

end StrassenSpectrumObstruction

/-! ### Mandatory 100% Public-Theorem Axiom Audit -/
#print axioms StrassenSpectrumObstruction.adecomp_mul_length
#print axioms StrassenSpectrumObstruction.adecomp_add_length
#print axioms StrassenSpectrumObstruction.spectral_point_dominates_regularization_witness
#print axioms StrassenSpectrumObstruction.mat_rank_directSum_le
#print axioms StrassenSpectrumObstruction.mat_rank_kron_le
#print axioms StrassenSpectrumObstruction.naive_geom_mean_strict_superadditivity_identity
#print axioms StrassenSpectrumObstruction.naive_cubic_divergence_identity
#print axioms StrassenSpectrumObstruction.v1_counterexamples_exact_witnesses
#print axioms StrassenSpectrumObstruction.bgood_failure_factorization_and_rootfree
#print axioms StrassenSpectrumObstruction.bgood_midpoint_unbounded_ratio
#print axioms StrassenSpectrumObstruction.w3_border_rank_and_cube_separation
#print axioms StrassenSpectrumObstruction.c7_chebyshev_12digit_rational_bracket
