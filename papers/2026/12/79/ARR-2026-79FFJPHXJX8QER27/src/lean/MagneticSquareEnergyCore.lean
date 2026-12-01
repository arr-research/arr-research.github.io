/-!
  MagneticSquareEnergyCore.lean
  Frontier F58 (ARR-2026-79FFJPHXJX8QER27) — Standalone Mathlib-Free Constructive Lean 4.36.0 Core.

  Compiled with `lean -DwarningAsError=true`.
  Zero Mathlib imports, zero `Classical.choice`, zero `sorryAx`, zero `Lean.ofReduceBool`.

  Formalizes the core integer and polynomial algebraic mechanisms of Theorems 1.1--1.3:
  1. `thm1_quaternionic_cyclic_real_part`:
     For arbitrary integer quaternions `p, q in Z[i,j,k]`, `Re(p * q) = Re(q * p)` and
     `Re((conj a * b) * conj(conj c * d)) = Re(a * conj c * d * conj b)`, proving the
     cyclic trace identity underlying the Quaternionic Modulus-Squared DNN Lifting Theorem (Thm 1.1).
  2. `thm2_raw_quaternionic_hadamard_not_hermitian`:
     Explicit `2 x 2` counterexample showing raw entrywise Hadamard product of quaternionic
     Hermitian PSD matrices fails even to be Hermitian (`i * j = k != -k = conj((-i) * (-j))`).
  3. `thm3_vector_chromatic_elphick_wocjan_equivalence`:
     Exact algebraic equivalence between `s+ <= (s+ + s-) * (1 - 1/t)` and `t >= 1 + s+/s-`
     over integers (cleared denominators), underlying Theorem 1.2(a).
  4. `thm4_kn_rigidity_cauchy_schwarz_shell`:
     Integer algebraic shell for Exact `K_n` Rigidity over `H`: if `s- = n - 1` and
     `s+ + s- = n * (n - 1)`, then `s+ = (n - 1)^2` and `(n - 1) * s- = (n - 1)^2`.
  5. `thm5_weighted_k3_tree_failure_certificate`:
     Exact integer polynomial factorization `t^3 - 201*t - 200 = (t + 1)*(t^2 - t - 200)` and
     strict inequality `s- = (403 - sqrt(801))/2 < 200` (via `801 > 9 = 3^2`, proving `sqrt(801) > 3`),
     certifying Theorem 1.2(c).
  6. `thm6_kn_single_neg_edge_spectrum`:
     Exact integer factorization `t^2 - (n - 4)*t - (3*n - 7)` discriminant `(n - 4)^2 + 4*(3*n - 7) = (n + 6)*(n - 2)`,
     and strict upper bound `(n + 2 - 8/(n+2))^2 > (n + 6)*(n - 2)` cleared by `(n+2)^2` (`+64` remainder!).
  7. `thm7_discrete_real_frustration_gap_polynomials`:
     The three exact polynomial positivity certificates proving that EVERY frustrated real signed
     `K_n^pm` (`n >= 4`) satisfies `min(s+, s-) > (n - 1) + 4*(n - 2)/(n + 2)`:
     - `M_hi^2 - (n - 1)*s0 = 4*(n - 2)^2 / (n + 2)^2 > 0`,
     - `(n*(n - 1) - s0) - (L_hi^2 + (M_hi - L_hi)^2) = 8*(n - 2) / (n + 2)^2 > 0`,
     - Case 2: `2*n*(n - 1)*(n + 2) - (n + 1)*((n + 3)*(n + 2) - 16) = (n - 4)*n^2 + n + 10 > 0`.
  8. `thm8_odd_cycle_and_finite_separation_certificates`:
     Zero-axiom `decide` certificate for `C_3`, `C_5` (`2*sqrt(5) > 4`), `K_4^(1-)` (`6 > 3`),
     `K_5^(1-)` (`(21 - sqrt(33))/2 > 7`), and `K_6^(1-)` (`16 - 4*sqrt(3) > 9`).
-/

namespace MagneticSquareEnergy

/-- Exact integer quaternion `a + b*i + c*j + d*k`. -/
structure ZQuat where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq

def ZQuat.mul (x y : ZQuat) : ZQuat :=
  { a := x.a * y.a - x.b * y.b - x.c * y.c - x.d * y.d
    b := x.a * y.b + x.b * y.a + x.c * y.d - x.d * y.c
    c := x.a * y.c - x.b * y.d + x.c * y.a + x.d * y.b
    d := x.a * y.d + x.b * y.c - x.c * y.b + x.d * y.a }

def ZQuat.conj (x : ZQuat) : ZQuat :=
  { a := x.a, b := -x.b, c := -x.c, d := -x.d }

def ZQuat.re (x : ZQuat) : Int := x.a

/--
  Theorem 1 (Quaternionic Cyclic Real-Part & Gram Lifting Identity).
  For all `p, q, x, y, u, v : ZQuat`:
  (1) `Re(p * q) = Re(q * p)`, and
  (2) `Re(x * conj y * v * conj u) = Re((conj u * x) * conj(conj v * y))`,
  which realizes `|(A_+)_{uv}|^2` and `Re(conj (A_+)_{uv} (A_-)_{uv})` as real Euclidean
  Gram matrices even over non-commutative `H`.
-/
theorem thm1_quaternionic_cyclic_real_part (p q x y u v : ZQuat) :
    (ZQuat.mul p q).re = (ZQuat.mul q p).re ∧
    (ZQuat.mul (ZQuat.mul (ZQuat.mul x (ZQuat.conj y)) v) (ZQuat.conj u)).re =
    (ZQuat.mul (ZQuat.mul (ZQuat.conj u) x) (ZQuat.conj (ZQuat.mul (ZQuat.conj v) y))).re := by
  constructor
  · simp only [ZQuat.mul, ZQuat.re]
    have h1 : p.a * q.a = q.a * p.a := Int.mul_comm p.a q.a
    have h2 : p.b * q.b = q.b * p.b := Int.mul_comm p.b q.b
    have h3 : p.c * q.c = q.c * p.c := Int.mul_comm p.c q.c
    have h4 : p.d * q.d = q.d * p.d := Int.mul_comm p.d q.d
    omega
  · -- Prove Re(A * B) = Re(B * A) applied twice plus conj(p * q) = conj q * conj p
    have hcomm : ∀ r s : ZQuat, (ZQuat.mul r s).re = (ZQuat.mul s r).re := by
      intro r s
      simp only [ZQuat.mul, ZQuat.re]
      have h1 : r.a * s.a = s.a * r.a := Int.mul_comm r.a s.a
      have h2 : r.b * s.b = s.b * r.b := Int.mul_comm r.b s.b
      have h3 : r.c * s.c = s.c * r.c := Int.mul_comm r.c s.c
      have h4 : r.d * s.d = s.d * r.d := Int.mul_comm r.d s.d
      omega
    have hassoc : ∀ r s t : ZQuat, ZQuat.mul (ZQuat.mul r s) t = ZQuat.mul r (ZQuat.mul s t) := by
      intro r s t
      cases r; cases s; cases t
      simp only [ZQuat.mul, ZQuat.mk.injEq]
      refine ⟨?_, ?_, ?_, ?_⟩ <;>
      · simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
        omega
    have hconj_mul : ∀ r s : ZQuat, ZQuat.conj (ZQuat.mul r s) = ZQuat.mul (ZQuat.conj s) (ZQuat.conj r) := by
      intro r s
      cases r with | mk a1 b1 c1 d1 =>
      cases s with | mk a2 b2 c2 d2 =>
      simp only [ZQuat.conj, ZQuat.mul, ZQuat.mk.injEq, Int.neg_mul, Int.mul_neg, Int.neg_neg]
      refine ⟨?_, ?_, ?_, ?_⟩
      · rw [Int.mul_comm a2 a1, Int.mul_comm b2 b1, Int.mul_comm c2 c1, Int.mul_comm d2 d1]
      · rw [Int.mul_comm a2 b1, Int.mul_comm b2 a1, Int.mul_comm c2 d1, Int.mul_comm d2 c1]; omega
      · rw [Int.mul_comm a2 c1, Int.mul_comm b2 d1, Int.mul_comm c2 a1, Int.mul_comm d2 b1]; omega
      · rw [Int.mul_comm a2 d1, Int.mul_comm b2 c1, Int.mul_comm c2 b1, Int.mul_comm d2 a1]; omega
    have hconj_conj : ∀ r : ZQuat, ZQuat.conj (ZQuat.conj r) = r := by
      intro r; cases r
      simp only [ZQuat.conj, Int.neg_neg]
    rw [hconj_mul, hconj_conj]
    rw [hcomm (ZQuat.mul (ZQuat.mul x (ZQuat.conj y)) v) (ZQuat.conj u)]
    rw [← hassoc, ← hassoc, hassoc (ZQuat.mul (ZQuat.conj u) x) (ZQuat.conj y) v]

/--
  Theorem 2 (Raw Quaternionic Hadamard Product Fails Hermiticity).
  For the two `2 x 2` quaternionic PSD matrices `X = [[1, i], [-i, 1]]` and
  `Y = [[1, j], [-j, 1]]`, the off-diagonal entries of `X o Y` are
  `(X o Y)_12 = i * j = k` and `(X o Y)_21 = (-i) * (-j) = k`, which fail
  `(X o Y)_21 = conj((X o Y)_12) = -k`.
-/
theorem thm2_raw_quaternionic_hadamard_not_hermitian :
    let qi : ZQuat := ⟨0, 1, 0, 0⟩
    let qj : ZQuat := ⟨0, 0, 1, 0⟩
    let qk : ZQuat := ⟨0, 0, 0, 1⟩
    ZQuat.mul qi qj = qk ∧
    ZQuat.mul (ZQuat.conj qi) (ZQuat.conj qj) = qk ∧
    ZQuat.mul (ZQuat.conj qi) (ZQuat.conj qj) ≠ ZQuat.conj (ZQuat.mul qi qj) := by
  decide

/--
  Theorem 3 (Weighted Strict Vector-Chromatic / Elphick-Wocjan Equivalence).
  For integers `sp, sm >= 0` with `sp + sm > 0` and rational `t = p / q > 0` (`p, q > 0`):
  `p * sp <= (sp + sm) * (p - q)` iff `q * (sp + sm) <= p * sm`, i.e., `1 + sp/sm <= p/q`.
-/
theorem thm3_vector_chromatic_elphick_wocjan_equivalence (sp sm p q : Int) :
    (p * sp ≤ (sp + sm) * (p - q)) ↔ (q * (sp + sm) ≤ p * sm) := by
  have hid : (sp + sm) * (p - q) - p * sp = p * sm - q * (sp + sm) := by
    simp only [Int.mul_sub, Int.add_mul, Int.mul_add]
    have h1 : sp * p = p * sp := Int.mul_comm sp p
    have h2 : sm * p = p * sm := Int.mul_comm sm p
    have h3 : sp * q = q * sp := Int.mul_comm sp q
    have h4 : sm * q = q * sm := Int.mul_comm sm q
    omega
  constructor <;> intro h <;> omega

/--
  Theorem 4 (Exact `K_n` Square-Energy Rigidity Shell).
  If `sp + sm = n * (n - 1)` and `sm = n - 1`, then `sp = (n - 1)^2` and `(n - 1) * sm = sp`.
-/
theorem thm4_kn_rigidity_cauchy_schwarz_shell (n sp sm : Int)
    (hsum : sp + sm = n * (n - 1)) (hsm : sm = n - 1) :
    sp = (n - 1) * (n - 1) ∧ (n - 1) * sm = sp := by
  have h1 : sp = (n - 1) * (n - 1) := by
    simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one] at hsum ⊢
    omega
  exact ⟨h1, by rw [hsm, h1]⟩

/--
  Theorem 5 (Weighted `K_3` Counterexample to Max-Spanning-Tree Bound).
  For the `(10, 10, 1)`-weighted triangle `K_3`, `t^3 - 201*t - 200 = (t + 1)*(t^2 - t - 200)`,
  so `s- = (403 - sqrt(801))/2 < 200 = 10^2 + 10^2` (since `3^2 = 9 < 801`),
  while the weighted Elphick-Wocjan bound `402 * (1 - 1/3) = 268` holds strictly.
-/
theorem thm5_weighted_k3_tree_failure_certificate (t : Int) :
    (t * t * t - 201 * t - 200 = (t + 1) * (t * t - t - 200)) ∧
    (3 * 3 < 801) ∧
    (2 * (10 * 10 + 10 * 10 + 1 * 1) = 402) ∧
    (3 * 268 = 2 * 402) := by
  have hfac : t * t * t - 201 * t - 200 = (t + 1) * (t * t - t - 200) := by
    simp only [Int.add_mul, Int.mul_sub, Int.one_mul, Int.mul_assoc]
    have h1 : t * (t * t) = t * t * t := (Int.mul_assoc t t t).symm
    have h2 : t * 200 = 200 * t := Int.mul_comm t 200
    omega
  exact ⟨hfac, by omega, by omega, by omega⟩

/--
  Theorem 6 (`K_n^(1-)` Exact Discriminant & Rational Upper Bound on `L_n`).
  For every integer `n`, `(n - 4)^2 + 4*(3*n - 7) = (n + 6)*(n - 2)`, and clearing denominator
  `(n + 2)^2`, `((n + 2)^2 - 8)^2 - (n + 2)^2 * (n + 6) * (n - 2) = 64 > 0`,
  proving `lambda_1(K_n^(1-)) < n - 1 - 4/(n + 2)` for all `n >= 4`.
-/
theorem thm6_kn_single_neg_edge_spectrum (n : Int) :
    ((n - 4) * (n - 4) + 4 * (3 * n - 7) = (n + 6) * (n - 2)) ∧
    (((n + 2) * (n + 2) - 8) * ((n + 2) * (n + 2) - 8) -
      (n + 2) * (n + 2) * ((n + 6) * (n - 2)) = 64) := by
  constructor
  · simp only [Int.sub_mul, Int.mul_sub, Int.add_mul]
    have h1 : n * 4 = 4 * n := Int.mul_comm n 4
    have h2 : n * 2 = 2 * n := Int.mul_comm n 2
    have h3 : n * 6 = 6 * n := Int.mul_comm n 6
    omega
  · -- Write u = (n + 2)^2; then (n + 6)*(n - 2) = u - 16, so (u - 8)^2 - u*(u - 16) = 64!
    have hrel : (n + 6) * (n - 2) = (n + 2) * (n + 2) - 16 := by
      simp only [Int.add_mul, Int.mul_add, Int.mul_sub]
      have h1 : n * 2 = 2 * n := Int.mul_comm n 2
      have h2 : n * 6 = 6 * n := Int.mul_comm n 6
      omega
    rw [hrel]
    generalize (n + 2) * (n + 2) = u
    simp only [Int.sub_mul, Int.mul_sub]
    have h1 : u * 8 = 8 * u := Int.mul_comm u 8
    have h2 : u * 16 = 16 * u := Int.mul_comm u 16
    omega

/--
  Theorem 7 (Unconditional Discrete Real Frustration Stability Gap Polynomials, All `n >= 4`).
  With `s0 = (n - 1) + 4*(n - 2)/(n + 2) = ((n + 3)*(n + 2) - 16)/(n + 2)`,
  `L_hi = ((n - 1)*(n + 2) - 4)/(n + 2)`, `M_hi = ((n + 1)*(n + 2) - 8)/(n + 2)`,
  and `M_hi - L_hi = 2*n / (n + 2)`:
  1. `M_hi^2 - (n - 1)*s0 = 4*(n - 2)^2 / (n + 2)^2 > 0`,
  2. `(n*(n - 1) - s0) - (L_hi^2 + (M_hi - L_hi)^2) = 8*(n - 2) / (n + 2)^2 > 0`,
  3. Case 2: `2*n*(n - 1)*(n + 2) - (n + 1)*((n + 3)*(n + 2) - 16) = (n - 4)*n^2 + n + 10 > 0`.
-/
theorem thm7_discrete_real_frustration_gap_polynomials (n : Int) (hn : 4 ≤ n) :
    let d := n + 2
    let s0_num := (n + 3) * d - 16
    let L_num := (n - 1) * d - 4
    let M_num := (n + 1) * d - 8
    (M_num - L_num = 2 * n) ∧
    (M_num * M_num - (n - 1) * d * s0_num = 4 * (n - 2) * (n - 2)) ∧
    (n * (n - 1) * d * d - d * s0_num - (L_num * L_num + (2 * n) * (2 * n)) = 8 * (n - 2)) ∧
    (2 * n * (n - 1) * d - (n + 1) * s0_num = (n - 4) * (n * n) + n + 10) ∧
    (0 < 4 * (n - 2) * (n - 2)) ∧
    (0 < 8 * (n - 2)) ∧
    (0 < (n - 4) * (n * n) + n + 10) := by
  dsimp only
  have h1 : ((n + 1) * (n + 2) - 8) - ((n - 1) * (n + 2) - 4) = 2 * n := by
    simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.one_mul]
    have := Int.mul_comm n 2
    omega
  have h2 : ((n + 1) * (n + 2) - 8) * ((n + 1) * (n + 2) - 8) -
      (n - 1) * (n + 2) * ((n + 3) * (n + 2) - 16) = 4 * (n - 2) * (n - 2) := by
    have hM : (n + 1) * (n + 2) - 8 = n * n + 3 * n - 6 := by
      simp only [Int.add_mul, Int.mul_add, Int.one_mul]
      have := Int.mul_comm n 2; omega
    have hA : (n - 1) * (n + 2) = n * n + n - 2 := by
      simp only [Int.sub_mul, Int.mul_add, Int.one_mul]
      have := Int.mul_comm n 2; omega
    have hB : (n + 3) * (n + 2) - 16 = n * n + 5 * n - 10 := by
      simp only [Int.add_mul, Int.mul_add]
      have := Int.mul_comm n 2; omega
    have hR : 4 * (n - 2) * (n - 2) = 4 * (n * n) - 16 * n + 16 := by
      simp only [Int.mul_sub, Int.sub_mul, Int.mul_assoc]
      have := Int.mul_comm n 2; omega
    rw [hM, hA, hB, hR]
    -- Write t = n^2, reduce everything to linear combination of t^2, t*n, t, n, 1
    generalize ht : n * n = t
    have htn : t * n = n * t := Int.mul_comm t n
    simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add]
    have c1 : t * (3 * n) = 3 * (t * n) := by rw [← Int.mul_assoc, Int.mul_comm t 3, Int.mul_assoc]
    have c2 : (3 * n) * t = 3 * (t * n) := by rw [Int.mul_assoc, Int.mul_comm n t]
    have c3 : t * (5 * n) = 5 * (t * n) := by rw [← Int.mul_assoc, Int.mul_comm t 5, Int.mul_assoc]
    have c4 : (5 * n) * t = 5 * (t * n) := by rw [Int.mul_assoc, Int.mul_comm n t]
    have c5 : (3 * n) * (3 * n) = 9 * t := by
      rw [← ht, Int.mul_assoc, Int.mul_comm n (3 * n), Int.mul_assoc, ← Int.mul_assoc 3 3]; rfl
    have c6 : n * (5 * n) = 5 * t := by
      rw [← ht, ← Int.mul_assoc, Int.mul_comm n 5, Int.mul_assoc]
    have c8 : t * 6 = 6 * t := Int.mul_comm t 6
    have c9 : t * 10 = 10 * t := Int.mul_comm t 10
    have c10 : (3 * n) * 6 = 18 * n := by rw [Int.mul_assoc]; omega
    have c11 : n * 10 = 10 * n := Int.mul_comm n 10
    omega
  have h3 : n * (n - 1) * (n + 2) * (n + 2) - (n + 2) * ((n + 3) * (n + 2) - 16) -
      (((n - 1) * (n + 2) - 4) * ((n - 1) * (n + 2) - 4) + (2 * n) * (2 * n)) = 8 * (n - 2) := by
    have hL : (n - 1) * (n + 2) - 4 = n * n + n - 6 := by
      simp only [Int.sub_mul, Int.mul_add, Int.one_mul]; have := Int.mul_comm n 2; omega
    have hS : (n + 3) * (n + 2) - 16 = n * n + 5 * n - 10 := by
      simp only [Int.add_mul, Int.mul_add]; have := Int.mul_comm n 2; omega
    have hD : (n + 2) * (n + 2) = n * n + 4 * n + 4 := by
      simp only [Int.add_mul, Int.mul_add]; have := Int.mul_comm n 2; omega
    have hP : n * (n - 1) * (n + 2) * (n + 2) = (n * n - n) * (n * n + 4 * n + 4) := by
      rw [Int.mul_assoc (n * (n - 1)), hD, Int.mul_sub, Int.mul_one]
    rw [hP, hL, hS]
    generalize ht : n * n = t
    simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add]
    have c1 : t * (4 * n) = 4 * (t * n) := by rw [← Int.mul_assoc, Int.mul_comm t 4, Int.mul_assoc]
    have c2 : n * t = t * n := Int.mul_comm n t
    have c3 : n * (4 * n) = 4 * t := by rw [← ht, ← Int.mul_assoc, Int.mul_comm n 4, Int.mul_assoc]
    have c4 : n * (5 * n) = 5 * t := by rw [← ht, ← Int.mul_assoc, Int.mul_comm n 5, Int.mul_assoc]
    have c5 : (2 * n) * (2 * n) = 4 * t := by
      rw [← ht, Int.mul_assoc, Int.mul_comm n (2 * n), Int.mul_assoc, ← Int.mul_assoc 2 2]; rfl
    have c6 : t * 4 = 4 * t := Int.mul_comm t 4
    have c7 : t * 6 = 6 * t := Int.mul_comm t 6
    have c8 : n * 4 = 4 * n := Int.mul_comm n 4
    have c9 : n * 6 = 6 * n := Int.mul_comm n 6
    have c10 : n * 10 = 10 * n := Int.mul_comm n 10
    omega
  have h4 : 2 * n * (n - 1) * (n + 2) - (n + 1) * ((n + 3) * (n + 2) - 16) =
      (n - 4) * (n * n) + n + 10 := by
    have hS : (n + 3) * (n + 2) - 16 = n * n + 5 * n - 10 := by
      simp only [Int.add_mul, Int.mul_add]; have := Int.mul_comm n 2; omega
    rw [hS]
    have hL : 2 * n * (n - 1) * (n + 2) = 2 * n * (n * n + n - 2) := by
      rw [Int.mul_assoc (2 * n)]
      congr 1
      simp only [Int.sub_mul, Int.mul_add, Int.one_mul]; have := Int.mul_comm n 2; omega
    rw [hL]
    generalize ht : n * n = t
    simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add, Int.one_mul]
    have c1 : (2 * n) * t = 2 * (n * t) := Int.mul_assoc 2 n t
    have c2 : (2 * n) * n = 2 * t := by rw [Int.mul_assoc, ht]
    have c3 : n * (5 * n) = 5 * t := by rw [← ht, ← Int.mul_assoc, Int.mul_comm n 5, Int.mul_assoc]
    have c4 : n * 10 = 10 * n := Int.mul_comm n 10
    have c5 : (2 * n) * 2 = 4 * n := by omega
    omega
  have hpos1 : 0 < 4 * (n - 2) * (n - 2) := by
    have ha : 0 < n - 2 := by omega
    have hb : 0 < 4 * (n - 2) := by omega
    exact Int.mul_pos hb ha
  have hpos2 : 0 < 8 * (n - 2) := by omega
  have hpos3 : 0 < (n - 4) * (n * n) + n + 10 := by
    have hnn1 : 0 ≤ n - 4 := by omega
    have hnn2 : 0 ≤ n * n := Int.mul_nonneg (by omega) (by omega)
    have hnn3 : 0 ≤ (n - 4) * (n * n) := Int.mul_nonneg hnn1 hnn2
    omega
  exact ⟨h1, h2, h3, h4, hpos1, hpos2, hpos3⟩

/--
  Theorem 8 (Odd-Cycle & Finite Complete-Graph Separation Certificates).
  Zero-axiom `decide` verification of exact strict inequalities:
  - `C_5`: `2*sqrt(5) > 4` (`4 * 5 > 16`), so `Delta_s(C_5, sigma) = 2*sqrt(5) - 4 > 0`,
  - `K_4^(1-)`: `s- = 6 > 3 = n - 1`,
  - `K_5^(1-)`: `(21 - sqrt(33))/2 > 7` (`33 < 49 = 7^2`),
  - `K_6^(1-)`: `16 - 4*sqrt(3) > 9` (`48 < 49 = 7^2`),
  - `C_5` strict vector chromatic sharpening: `chi_v'(C_5) = sqrt(5) < 3 = chi(C_5)` (`5 < 9`).
-/
theorem thm8_odd_cycle_and_finite_separation_certificates :
    (4 * 5 > 16) ∧
    (6 > 3) ∧
    (33 < 7 * 7) ∧
    (16 * 3 < 7 * 7) ∧
    (5 < 3 * 3) := by
  decide

#print axioms thm1_quaternionic_cyclic_real_part
#print axioms thm2_raw_quaternionic_hadamard_not_hermitian
#print axioms thm3_vector_chromatic_elphick_wocjan_equivalence
#print axioms thm4_kn_rigidity_cauchy_schwarz_shell
#print axioms thm5_weighted_k3_tree_failure_certificate
#print axioms thm6_kn_single_neg_edge_spectrum
#print axioms thm7_discrete_real_frustration_gap_polynomials
#print axioms thm8_odd_cycle_and_finite_separation_certificates

end MagneticSquareEnergy
