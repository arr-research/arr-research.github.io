/-
  PaleyFourierBasisInversionCore.lean
  Standalone Mathlib-free constructive Lean 4.36.0 formalization for Frontier F70:
  "Explicit Sparse Ternary Inversion, Exact Three-Eigenvalue Gram Spectrum, and Rational
   Lowdin Orthonormalization of Optimal-Eigenfunction Bases in Square-Order Paley Graphs"
  (ARR-2026-2CJ7TX3JG69BDSTV).

  Axiom discipline: zero sorryAx, zero Classical.choice, zero Lean.ofReduceBool.
-/

namespace F70PaleyBasis

private def eqInt (a b : Int) : Bool := decide (a = b)

-- ============================================================================
-- Section 1: Universal Parametric Bose-Mesner Algebra A_q = span{I, B, J}
-- ============================================================================

/-- Element a*I + b*B + c*J in the 3-dimensional commutative Bose-Mesner algebra
    with B^2 = (q-1)*B, B*J = J*B = (q-1)*J, and J^2 = m*J. -/
structure BM where
  a : Int
  b : Int
  c : Int
  deriving DecidableEq, Repr

def bmAdd (x y : BM) : BM := ⟨x.a + y.a, x.b + y.b, x.c + y.c⟩
def bmSub (x y : BM) : BM := ⟨x.a - y.a, x.b - y.b, x.c - y.c⟩
def bmScale (k : Int) (x : BM) : BM := ⟨k * x.a, k * x.b, k * x.c⟩
def bmI (k : Int) : BM := ⟨k, 0, 0⟩

def bmMul (q m : Int) (x y : BM) : BM :=
  ⟨x.a * y.a,
   x.a * y.b + x.b * y.a + (q - 1) * x.b * y.b,
   x.a * y.c + x.c * y.a + (q - 1) * (x.b * y.c + x.c * y.b) + m * x.c * y.c⟩

-- Helper for universal Int polynomial cancellation via elementary Int distributivity
private theorem mul_comm_3 (x y z : Int) : x * y * z = x * z * y := by
  rw [Int.mul_assoc, Int.mul_comm y z, ← Int.mul_assoc]

private theorem bm_inv_core (q m : Int) (h2m : 2 * m = q * q - 1) :
    bmMul q m ⟨q, -1, 2⟩ ⟨q, q, -2⟩ = bmI (q * q) ∧
    bmMul q m (bmMul q m (bmSub ⟨q, -1, 2⟩ (bmI 1)) (bmSub ⟨q, -1, 2⟩ (bmI q)))
              (bmSub ⟨q, -1, 2⟩ (bmI (q * q))) = ⟨0, 0, 0⟩ := by
  have h1 : bmMul q m ⟨q, -1, 2⟩ ⟨q, q, -2⟩ = bmI (q * q) := by
    simp only [bmMul, bmI]
    congr 1
    · simp only [Int.sub_mul, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.mul_one]
      omega
    · have hm4 : m * 2 * (-2) = -(2 * (2 * m)) := by
        calc m * 2 * (-2) = -(2 * (m * 2)) := by rw [Int.mul_neg, Int.mul_comm (m * 2) 2]
          _ = -(2 * (2 * m)) := by rw [Int.mul_comm m 2]
      have hq2 : q * (2 * q) = 2 * (q * q) := by
        rw [← Int.mul_assoc, Int.mul_comm q 2, Int.mul_assoc]
      rw [hm4, h2m]
      simp only [Int.sub_mul, Int.mul_add, Int.mul_sub, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.mul_one]
      rw [hq2]
      omega
  have hstep : bmMul q m (bmSub ⟨q, -1, 2⟩ (bmI 1)) (bmSub ⟨q, -1, 2⟩ (bmI q)) = ⟨0, 0, 2 * q * (q - 1)⟩ := by
    simp only [bmMul, bmSub, bmI, Int.sub_zero, Int.sub_self, Int.mul_zero]
    congr 1
    · simp only [Int.mul_neg, Int.mul_one]; omega
    · have hm4 : m * 2 * 2 = 2 * (2 * m) := by
        calc m * 2 * 2 = 2 * (m * 2) := Int.mul_comm (m * 2) 2
          _ = 2 * (2 * m) := by rw [Int.mul_comm m 2]
      have hq2 : 2 * q * q = 2 * (q * q) := Int.mul_assoc 2 q q
      rw [hm4, h2m]
      simp only [Int.sub_mul, Int.mul_add, Int.mul_sub, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.mul_one]
      rw [hq2]
      omega
  have h2 : bmMul q m (bmMul q m (bmSub ⟨q, -1, 2⟩ (bmI 1)) (bmSub ⟨q, -1, 2⟩ (bmI q)))
            (bmSub ⟨q, -1, 2⟩ (bmI (q * q))) = ⟨0, 0, 0⟩ := by
    rw [hstep]
    simp only [bmMul, bmSub, bmI, Int.sub_zero, Int.zero_mul, Int.mul_zero, Int.zero_add, Int.add_zero]
    congr 1
    have hzero : (q - q * q) + (q - 1) * (-1) + 2 * m = 0 := by rw [h2m]; omega
    let K : Int := 2 * q * (q - 1)
    change K * (q - q * q) + (q - 1) * (K * (-1)) + m * K * 2 = 0
    calc K * (q - q * q) + (q - 1) * (K * (-1)) + m * K * 2
        = K * (q - q * q) + K * ((q - 1) * (-1)) + K * (2 * m) := by
          have ha : (q - 1) * (K * (-1)) = K * ((q - 1) * (-1)) := by
            rw [← Int.mul_assoc, Int.mul_comm (q - 1) K, Int.mul_assoc]
          have hb : m * K * 2 = K * (2 * m) := by
            rw [Int.mul_comm m K, Int.mul_assoc, Int.mul_comm m 2]
          rw [ha, hb]
      _ = K * ((q - q * q) + (q - 1) * (-1) + 2 * m) := by rw [Int.mul_add, Int.mul_add]
      _ = 0 := by rw [hzero, Int.mul_zero]
  exact ⟨h1, h2⟩

theorem thm1_universal_eigenspace_gram_inverse_and_minpoly (t : Int) :
    let q : Int := 2 * t + 1
    let m : Int := 2 * t * (t + 1)
    let G : BM := ⟨q, -1, 2⟩
    let Ginv : BM := ⟨q, q, -2⟩
    bmMul q m G Ginv = bmI (q * q) ∧
    bmMul q m (bmMul q m (bmSub G (bmI 1)) (bmSub G (bmI q))) (bmSub G (bmI (q * q))) = ⟨0, 0, 0⟩ := by
  intro q m G Ginv
  have h2m : 2 * m = q * q - 1 := by
    simp only [m, q, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    have h4 : 2 * (2 * t * t) = 2 * t * (2 * t) := by
      rw [Int.mul_comm (2 * t) t, ← Int.mul_assoc]
    omega
  exact bm_inv_core q m h2m

theorem thm2_universal_full_nz_gram_inverse_and_minpoly (q : Int) :
    let m : Int := q * q - 1
    let G : BM := ⟨q, -1, 1⟩
    let Ginv : BM := ⟨q, q, -1⟩
    bmMul q m G Ginv = bmI (q * q) ∧
    bmMul q m (bmMul q m (bmSub G (bmI 1)) (bmSub G (bmI q))) (bmSub G (bmI (q * q))) = ⟨0, 0, 0⟩ := by
  intro m G Ginv
  have h1 : bmMul q m G Ginv = bmI (q * q) := by
    simp only [bmMul, bmI, G, Ginv, m]
    congr 1
    · simp only [Int.sub_mul, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.mul_one]
      omega
    · simp only [Int.sub_mul, Int.mul_add, Int.mul_neg, Int.one_mul, Int.mul_one]
      omega
  have h2 : bmMul q m (bmMul q m (bmSub G (bmI 1)) (bmSub G (bmI q))) (bmSub G (bmI (q * q))) = ⟨0, 0, 0⟩ := by
    have hstep : bmMul q m (bmSub G (bmI 1)) (bmSub G (bmI q)) = ⟨0, 0, q * (q - 1)⟩ := by
      simp only [bmMul, bmSub, bmI, G, m, Int.sub_zero, Int.sub_self, Int.mul_zero]
      congr 1
      · simp only [Int.mul_neg, Int.mul_one]; omega
      · simp only [Int.mul_add, Int.mul_sub, Int.mul_neg, Int.mul_one]
        omega
    rw [hstep]
    simp only [bmMul, bmSub, bmI, G, m, Int.sub_zero, Int.zero_mul, Int.mul_zero, Int.zero_add, Int.add_zero, Int.mul_one]
    congr 1
    have hzero : (q - q * q) + (q - 1) * (-1) + (q * q - 1) = 0 := by omega
    let K : Int := q * (q - 1)
    change K * (q - q * q) + (q - 1) * (K * (-1)) + (q * q - 1) * K = 0
    calc K * (q - q * q) + (q - 1) * (K * (-1)) + (q * q - 1) * K
        = K * (q - q * q) + K * ((q - 1) * (-1)) + K * (q * q - 1) := by
          have ha : (q - 1) * (K * (-1)) = K * ((q - 1) * (-1)) := by
            rw [← Int.mul_assoc, Int.mul_comm (q - 1) K, Int.mul_assoc]
          have hb : (q * q - 1) * K = K * (q * q - 1) := Int.mul_comm _ _
          rw [ha, hb]
      _ = K * ((q - q * q) + (q - 1) * (-1) + (q * q - 1)) := by rw [Int.mul_add, Int.mul_add]
      _ = 0 := by rw [hzero, Int.mul_zero]
  exact ⟨h1, h2⟩

theorem thm3_universal_rational_lowdin_odd_squares (r : Int) :
    let L : Int := r * r * (r + 1) * (r * r + 1)
    let ev_q : Int := r * (r + 1) * (r * r + 1)
    let ev_1 : Int := r * (r + 1) * (r * r + 1) + r * (r * r + 1) * (r * r - 1)
    let ev_q2 : Int := r * (r + 1) * (r * r + 1) + r * (r * r + 1) * (r * r - 1) - (r + 1) * (r * r * r * r - 1)
    (r * r) * (ev_q * ev_q) = L * L ∧
    1 * (ev_1 * ev_1) = L * L ∧
    (r * r * r * r) * (ev_q2 * ev_q2) = L * L := by
  intro L ev_q ev_1 ev_q2
  have hsqmul : ∀ X Y : Int, (X * X) * (Y * Y) = (X * Y) * (X * Y) := by
    intro X Y
    calc (X * X) * (Y * Y)
        = X * (X * (Y * Y)) := Int.mul_assoc X X (Y * Y)
      _ = X * (X * Y * Y) := by rw [← Int.mul_assoc X Y Y]
      _ = X * (Y * X * Y) := by rw [Int.mul_comm X Y]
      _ = X * (Y * (X * Y)) := by rw [Int.mul_assoc Y X Y]
      _ = (X * Y) * (X * Y) := (Int.mul_assoc X Y (X * Y)).symm
  have hq : (r * r) * (ev_q * ev_q) = L * L := by
    have hL : L = r * ev_q := by
      simp only [L, ev_q, Int.mul_assoc]
    rw [hL]
    exact hsqmul r ev_q
  have h1_eq : ev_1 = L := by
    simp only [ev_1, L]
    have hcomm : r * (r + 1) * (r * r + 1) = r * (r * r + 1) * (r + 1) := mul_comm_3 r (r + 1) (r * r + 1)
    have hf : r * (r + 1) * (r * r + 1) + r * (r * r + 1) * (r * r - 1)
            = r * (r * r + 1) * ((r + 1) + (r * r - 1)) := by
      rw [hcomm, ← Int.mul_add]
    have hsum : (r + 1) + (r * r - 1) = r * (r + 1) := by
      rw [Int.mul_add, Int.mul_one]; omega
    rw [hf, hsum]
    calc r * (r * r + 1) * (r * (r + 1))
        = r * (r * (r + 1)) * (r * r + 1) := mul_comm_3 r (r * r + 1) (r * (r + 1))
      _ = r * r * (r + 1) * (r * r + 1) := by rw [← Int.mul_assoc r r (r + 1)]
  have h1 : 1 * (ev_1 * ev_1) = L * L := by
    rw [Int.one_mul, h1_eq]
  have hq2_eq : ev_q2 = (r + 1) * (r * r + 1) := by
    have hdiff : ev_q2 = ev_1 - (r + 1) * (r * r * r * r - 1) := rfl
    rw [hdiff, h1_eq]
    simp only [L]
    have hfact : r * r * r * r - 1 = (r * r - 1) * (r * r + 1) := by
      simp only [Int.sub_mul, Int.mul_add, Int.mul_one, Int.one_mul, Int.mul_assoc]
      omega
    rw [hfact]
    calc r * r * (r + 1) * (r * r + 1) - (r + 1) * ((r * r - 1) * (r * r + 1))
        = (r * r * (r + 1) - (r + 1) * (r * r - 1)) * (r * r + 1) := by
          rw [← Int.mul_assoc (r + 1) (r * r - 1) (r * r + 1), Int.sub_mul]
      _ = (r + 1) * (r * r + 1) := by
          have hlin : r * r * (r + 1) - (r + 1) * (r * r - 1) = r + 1 := by
            rw [Int.mul_comm (r * r) (r + 1), ← Int.mul_sub]
            have : r * r - (r * r - 1) = 1 := by omega
            rw [this, Int.mul_one]
          rw [hlin]
  have hq2 : (r * r * r * r) * (ev_q2 * ev_q2) = L * L := by
    rw [hq2_eq]
    have hL : L = (r * r) * ((r + 1) * (r * r + 1)) := by
      simp only [L, Int.mul_assoc]
    rw [hL]
    have hX : r * r * r * r = (r * r) * (r * r) := by rw [Int.mul_assoc]
    rw [hX]
    exact hsqmul (r * r) ((r + 1) * (r * r + 1))
  exact ⟨hq, h1, hq2⟩

-- ============================================================================
-- Section 2: Concrete Finite-Field Certificates on P(9) (q=3) and P(25) (q=5)
-- ============================================================================

-- F_9 = F_3[t] / (t^2 + 1), represented as pairs (a, b) with a, b in {0, 1, 2}
-- Generator g = (1, 1) has order 8:
-- g^0=(1,0), g^1=(1,1), g^2=(0,2), g^3=(1,2), g^4=(2,0), g^5=(2,2), g^6=(0,1), g^7=(2,1)
def f9Pow : Nat → Nat × Nat
  | 0 => (1, 0) | 1 => (1, 1) | 2 => (0, 2) | 3 => (1, 2)
  | 4 => (2, 0) | 5 => (2, 2) | 6 => (0, 1) | _ => (2, 1)

def f9Add (x y : Nat × Nat) : Nat × Nat := ((x.1 + y.1) % 3, (x.2 + y.2) % 3)
def f9Sub (x y : Nat × Nat) : Nat × Nat := ((x.1 + 3 - y.1) % 3, (x.2 + 3 - y.2) % 3)

-- N_1 in F_9^* = {g^{2k} : k=0..3} = {(1,0), (0,2), (2,0), (0,1)} with eta = (+1, -1, +1, -1)
def f9_f1 (x : Nat × Nat) : Int :=
  if x == (1, 0) || x == (2, 0) then 1
  else if x == (0, 2) || x == (0, 1) then -1
  else 0

def f9_h (x : Nat × Nat) : Int := f9_f1 (f9Add x (1, 0))

-- H_nz[i, j] = h(g^{(i - j) mod 8}) for i, j in 0..7
def H9nz (i j : Nat) : Int := f9_h (f9Pow ((i + 8 - j) % 8))

-- T[j, i] = 1 iff Tr(g^{j - i}) = 0 iff first coord of g^{(j - i) mod 8} is 0
def T9 (j i : Nat) : Int :=
  if (f9Pow ((j + 8 - i) % 8)).1 == 0 then 1 else 0

-- Paley graph P(9) adjacency: x - y is a square in F_9^* = {(1,0),(0,2),(2,0),(0,1)}
def f9Elem (idx : Nat) : Nat × Nat :=
  if idx == 0 then (0, 0) else f9Pow (idx - 1)

def isSqF9 (x : Nat × Nat) : Bool :=
  x == (1, 0) || x == (0, 2) || x == (2, 0) || x == (0, 1)

def A9 (u v : Nat) : Int :=
  if isSqF9 (f9Sub (f9Elem u) (f9Elem v)) then 1 else 0

def H9full (u j : Nat) : Int :=
  if u == 0 then 1 else H9nz (u - 1) j

def checkP9Complete : Bool :=
  let idx8 := [0, 1, 2, 3, 4, 5, 6, 7]
  let idx9 := [0, 1, 2, 3, 4, 5, 6, 7, 8]
  -- (1) Disjoint support of H9nz^T and T9, and exact sparse ternary inverse (H^T - T) H = 3 I_8
  let invOk := idx8.all fun a => idx8.all fun b =>
    let disj := eqInt (H9nz b a * T9 a b) 0
    let prod := idx8.foldl (fun acc x => acc + (H9nz x a - T9 a x) * H9nz x b) 0
    disj && eqInt prod (if a == b then 3 else 0)
  -- (2) Exact Gram on both eigenspaces + orthogonality H_sq^T H_nsq = 0
  let gramOk := [0, 1, 2, 3].all fun a => [0, 1, 2, 3].all fun b =>
    let gsq := idx9.foldl (fun acc u => acc + H9full u (2 * a) * H9full u (2 * b)) 0
    let gnsq := idx9.foldl (fun acc u => acc + H9full u (2 * a + 1) * H9full u (2 * b + 1)) 0
    let cross := idx9.foldl (fun acc u => acc + H9full u (2 * a) * H9full u (2 * b + 1)) 0
    let exp := if a == b then 4 else if (a + 4 - b) % 2 == 0 then 1 else 2
    eqInt gsq exp && eqInt gnsq exp && eqInt cross 0
  -- (3) Exact Paley P(9) eigenspace equations: A9 H_sq = (+1) H_sq and A9 H_nsq = (-2) H_nsq
  let eigOk := idx9.all fun u => [0, 1, 2, 3].all fun a =>
    let lhsSq := idx9.foldl (fun acc v => acc + A9 u v * H9full v (2 * a)) 0
    let lhsNsq := idx9.foldl (fun acc v => acc + A9 u v * H9full v (2 * a + 1)) 0
    eqInt lhsSq (H9full u (2 * a)) && eqInt lhsNsq ((-2) * H9full u (2 * a + 1))
  invOk && gramOk && eigOk

/-- Theorem 4 (Exact Constructive Certificate on P(9) = P(3^2), q = 3 mod 4):
    Verifies disjoint supports of H^T and T, exact sparse ternary inverse (H^T - T)H = 3 I_8,
    exact Gram matrices G_sq = G_nsq = 3 I_4 - B + 2 J_4, orthogonality H_sq^T H_nsq = 0,
    and exact P(9) eigenspace equations A H_sq = (+1) H_sq and A H_nsq = (-2) H_nsq. -/
theorem thm4_P9_exact_ternary_inverse_and_eigenspaces :
    checkP9Complete = true := rfl

-- F_25 = F_5[t] / (t^2 - 2), generator g = (2, 1) has order 24
def f25Mul (x y : Nat × Nat) : Nat × Nat :=
  ((x.1 * y.1 + 2 * x.2 * y.2) % 5, (x.1 * y.2 + x.2 * y.1) % 5)

def f25Pow : Nat → Nat × Nat
  | 0 => (1, 0)
  | n + 1 => f25Mul (f25Pow n) (2, 1)

def f25Add (x y : Nat × Nat) : Nat × Nat := ((x.1 + y.1) % 5, (x.2 + y.2) % 5)

-- N_1 in F_25^* = {g^{4k} : k=0..5}, eta(g^{4k}) = (-1)^k
def f25_f1 (x : Nat × Nat) : Int :=
  if x == f25Pow 0 || x == f25Pow 8 || x == f25Pow 16 then 1
  else if x == f25Pow 4 || x == f25Pow 12 || x == f25Pow 20 then -1
  else 0

def f25_h (x : Nat × Nat) : Int := f25_f1 (f25Add x (1, 0))
def H25nz (i j : Nat) : Int := f25_h (f25Pow ((i + 24 - j) % 24))
def T25 (j i : Nat) : Int := if (f25Pow ((j + 24 - i) % 24)).1 == 0 then 1 else 0

-- By multiplicative circulant symmetry on F_25^*, Row 0 of (H^T - T)H = 5 e_0 proves all 24 rows!
def checkP25CirculantRow0 : Bool :=
  let idx24 := List.range 24
  let ordOk := (f25Pow 24 == (1, 0)) && !(f25Pow 12 == (1, 0)) && !(f25Pow 8 == (1, 0))
  let invRow0 := idx24.all fun b =>
    let disj := eqInt (H25nz b 0 * T25 0 b) 0
    let prod := idx24.foldl (fun acc x => acc + (H25nz x 0 - T25 0 x) * H25nz x b) 0
    disj && eqInt prod (if b == 0 then 5 else 0)
  -- Check exact circulant first row of G_sq on F_25 (add +1 from x=0) for all 12 square shifts 2b:
  let gramRow0 := (List.range 12).all fun b =>
    let ip := 1 + idx24.foldl (fun acc x => acc + H25nz x 0 * H25nz x (2 * b)) 0
    let exp := if b == 0 then 6 else if b % 3 == 0 then 1 else 2
    eqInt ip exp
  -- Check cross orthogonality row 0 (alpha=1 vs all 12 nonsquare shifts 2b+1):
  let crossRow0 := (List.range 12).all fun b =>
    let ip := 1 + idx24.foldl (fun acc x => acc + H25nz x 0 * H25nz x (2 * b + 1)) 0
    eqInt ip 0
  ordOk && invRow0 && gramRow0 && crossRow0

/-- Theorem 5 (Exact Constructive Certificate on P(25) = P(5^2), q = 1 mod 4):
    Verifies primitive order 24 of g = (2,1) in F_25^*, disjoint supports, exact circulant
    row-0 sparse ternary inverse (H^T - T)H = 5 I_24, exact Gram G_sq = 5 I_12 - B + 2 J_12,
    and exact cross-eigenspace orthogonality H_sq^T H_nsq = 0. -/
theorem thm5_P25_exact_ternary_inverse_and_gram :
    checkP25CirculantRow0 = true := rfl

-- ============================================================================
-- Section 3: Exact Multiplicity, Trace, and Determinant-Exponent Identities
-- ============================================================================

/-- Theorem 6 (Exact Universal Multiplicity, Trace, and Determinant Identities):
    For every odd integer q = 2t + 1 (m = (q^2 - 1)/2 = 2t(t+1)):
      - Eigenspace multiplicities sum to m and weighted trace equals m(q + 1);
      - Full-group multiplicities sum to q^2 - 1 and weighted trace equals q(q^2 - 1);
      - Determinant exponent identity: 2 * binom(q, 2) = (q^2 - q - 2) + 2 = q(q - 1). -/
theorem thm6_spectral_multiplicity_trace_and_det_identities (t : Int) :
    let q : Int := 2 * t + 1
    let m : Int := 2 * t * (t + 1)
    let m1 : Int := t
    let mq : Int := 2 * t * t + t - 1
    let mq2 : Int := 1
    m1 + mq + mq2 = m ∧
    1 * m1 + q * mq + (q * q) * mq2 = m * (q + 1) ∧
    q + (q * q - q - 2) + 1 = q * q - 1 ∧
    1 * q + q * (q * q - q - 2) + (q * q) * 1 = q * (q * q - 1) ∧
    (q * q - q - 2) + 2 = q * (q - 1) := by
  intro q m m1 mq mq2
  have h2m : 2 * m = q * q - 1 := by
    simp only [m, q, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    have h4 : 2 * (2 * t * t) = 2 * t * (2 * t) := by
      rw [Int.mul_comm (2 * t) t, ← Int.mul_assoc]
    omega
  have hm1 : 2 * m1 = q - 1 := by simp only [m1, q]; omega
  have hmq : 2 * mq = q * q - q - 2 := by
    simp only [mq, q, Int.add_mul, Int.mul_add, Int.mul_sub, Int.one_mul, Int.mul_one]
    have h4 : 2 * (2 * t * t) = 2 * t * (2 * t) := by
      rw [Int.mul_comm (2 * t) t, ← Int.mul_assoc]
    omega
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · omega
  · have htr2 : 2 * (1 * m1 + q * mq + (q * q) * mq2) = 2 * (m * (q + 1)) := by
      calc 2 * (1 * m1 + q * mq + (q * q) * mq2)
          = 2 * m1 + q * (2 * mq) + 2 * (q * q) := by
            simp only [mq2, Int.one_mul, Int.mul_one, Int.mul_add]
            rw [← Int.mul_assoc 2 q mq, Int.mul_comm 2 q, Int.mul_assoc q 2 mq]
        _ = (q - 1) + q * (q * q - q - 2) + 2 * (q * q) := by rw [hm1, hmq]
        _ = (q * q - 1) * (q + 1) := by
            simp only [Int.sub_mul, Int.mul_add, Int.mul_sub, Int.one_mul, Int.mul_one, Int.mul_assoc]
            omega
        _ = (2 * m) * (q + 1) := by rw [h2m]
        _ = 2 * (m * (q + 1)) := Int.mul_assoc 2 m (q + 1)
    omega
  · omega
  · simp only [Int.one_mul, Int.mul_one, Int.mul_sub]; omega
  · simp only [Int.mul_sub, Int.mul_one]; omega

end F70PaleyBasis

#print axioms F70PaleyBasis.thm1_universal_eigenspace_gram_inverse_and_minpoly
#print axioms F70PaleyBasis.thm2_universal_full_nz_gram_inverse_and_minpoly
#print axioms F70PaleyBasis.thm3_universal_rational_lowdin_odd_squares
#print axioms F70PaleyBasis.thm4_P9_exact_ternary_inverse_and_eigenspaces
#print axioms F70PaleyBasis.thm5_P25_exact_ternary_inverse_and_gram
#print axioms F70PaleyBasis.thm6_spectral_multiplicity_trace_and_det_identities
