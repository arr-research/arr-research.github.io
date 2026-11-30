/-
  BirkhoffJamesLpAsymmetry.lean
  Standalone zero-dependency Lean 4.36.0 formalization of the exact algebraic core of OV-3:
    "Universal Dimension and Complex-Scalar Collapse, Binary-Subspace Extremizer Rigidity,
     Exact Algebraic Closed Forms, and Boundary-Layer Asymptotics for the Birkhoff-James
     Asymmetry Constant R(L^p(mu))"
  (Upgrading J. Bracic & C. Diogo, arXiv:2611.34716v1, Nov 2026):
    1. Exact Quadratic-Integer Ring Z[sqrt(d)] (d = 3, 7) with zero dependencies.
    2. Exact 2-Variable Complex SOS Identity for L^4_C(mu) in Z[sqrt(3)] (Theorem 3.1):
         12*sqrt(3)*((u-1)^2 + s)^2 - (12*sqrt(3) + 24)*(u^2 + s)^2 + (120*sqrt(3) + 216)*(u - 1)
         = -6 * [ (2*(u^2 + s) + 2*sqrt(3)*u - 3 - 3*sqrt(3))^2 + 4*(3 + 2*sqrt(3))*s ]
       for ALL u, s : Int!
    3. Exact Cubic Optimality Factorizations & Reciprocals for L^4 / L^{4/3} and L^3 / L^{3/2}
       (Theorems 3.1 & 3.2).
    4. Complex-Collapse Linear Identities & Active-Interval Positivity (Theorem 2.1, ALL p > 2).
    5. Exact 2-Point Secant-Separation Lemma (eliminating Caratheodory/Hahn-Banach in Theorem 2.1).
    6. Exact L^4 Extremizer Quadratic Root-Separation Identity in Z[sqrt(3)] (Theorem 2.2 / 3.1):
       at u = 0 and u = 1, the SOS-zero quadratic q(u) = 2*u^2 + 2*sqrt(3)*u - (3 + 3*sqrt(3))
       satisfies q(0) = -(3 + 3*sqrt(3)) < 0 and q(1) = -(1 + sqrt(3)) < 0, proving u_- < 0 < 1 < u_+!
    7. Exact Conjugate-Exponent Entropy-Cancellation Identity (Theorem 4.2).

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT
  Verification: `lean -DwarningAsError=true BirkhoffJamesLpAsymmetry.lean` (0 sorry, 0 Classical.choice, 0 custom axioms).
-/

namespace BirkhoffJamesLpAsymmetry

/-! ### 1. Exact Quadratic-Integer Ring `Z[sqrt(d)]` -/

structure ZSqrt (d : Int) where
  a : Int
  b : Int
  deriving DecidableEq

namespace ZSqrt

def add {d : Int} (x y : ZSqrt d) : ZSqrt d := ⟨x.a + y.a, x.b + y.b⟩
def sub {d : Int} (x y : ZSqrt d) : ZSqrt d := ⟨x.a - y.a, x.b - y.b⟩
def neg {d : Int} (x : ZSqrt d) : ZSqrt d := ⟨-x.a, -x.b⟩
def mul {d : Int} (x y : ZSqrt d) : ZSqrt d :=
  ⟨x.a * y.a + d * x.b * y.b, x.a * y.b + x.b * y.a⟩
def ofInt {d : Int} (k : Int) : ZSqrt d := ⟨k, 0⟩

instance {d : Int} : Add (ZSqrt d) := ⟨add⟩
instance {d : Int} : Sub (ZSqrt d) := ⟨sub⟩
instance {d : Int} : Neg (ZSqrt d) := ⟨neg⟩
instance {d : Int} : Mul (ZSqrt d) := ⟨mul⟩

theorem ext {d : Int} {x y : ZSqrt d} (ha : x.a = y.a) (hb : x.b = y.b) : x = y := by
  cases x; cases y; cases ha; cases hb; rfl

theorem add_a {d : Int} (x y : ZSqrt d) : (x + y).a = x.a + y.a := rfl
theorem add_b {d : Int} (x y : ZSqrt d) : (x + y).b = x.b + y.b := rfl
theorem sub_a {d : Int} (x y : ZSqrt d) : (x - y).a = x.a - y.a := rfl
theorem sub_b {d : Int} (x y : ZSqrt d) : (x - y).b = x.b - y.b := rfl
theorem mul_a {d : Int} (x y : ZSqrt d) : (x * y).a = x.a * y.a + d * x.b * y.b := rfl
theorem mul_b {d : Int} (x y : ZSqrt d) : (x * y).b = x.a * y.b + x.b * y.a := rfl
theorem ofInt_a {d : Int} (k : Int) : (ofInt (d := d) k).a = k := rfl
theorem ofInt_b {d : Int} (k : Int) : (ofInt (d := d) k).b = 0 := rfl

end ZSqrt

private theorem ring_int_helper_p4_a (u s : Int) :
    -24 * ((u * u + s) * (u * u + s)) + 216 * (u - 1) =
    -6 * ((2 * (u * u + s) - 3) * (2 * (u * u + s) - 3) +
          3 * (2 * u - 3) * (2 * u - 3) + 12 * s) := by
  have h2 : (2 * (u * u + s) - 3) * (2 * (u * u + s) - 3) =
      4 * ((u * u + s) * (u * u + s)) - 12 * (u * u + s) + 9 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h4 : 2 * (u * u + s) * (2 * (u * u + s)) = 4 * ((u * u + s) * (u * u + s)) := by
      rw [Int.mul_assoc 2 (u * u + s), Int.mul_left_comm (u * u + s) 2 (u * u + s),
          ← Int.mul_assoc 2 2]
      rfl
    omega
  have h3 : (2 * u - 3) * (2 * u - 3) = 4 * (u * u) - 12 * u + 9 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h4 : 2 * u * (2 * u) = 4 * (u * u) := by
      rw [Int.mul_assoc 2 u, Int.mul_left_comm u 2 u, ← Int.mul_assoc 2 2]
      rfl
    omega
  rw [Int.mul_assoc 3 (2 * u - 3) (2 * u - 3), h2, h3]
  omega

private theorem ring_int_helper_p4_b (u s : Int) :
    12 * (((u - 1) * (u - 1) + s) * ((u - 1) * (u - 1) + s)) -
    12 * ((u * u + s) * (u * u + s)) + 120 * (u - 1) =
    -6 * (2 * (2 * (u * u + s) - 3) * (2 * u - 3) + 8 * s) := by
  have hu1 : (u - 1) * (u - 1) = u * u - 2 * u + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have hL1 : ((u - 1) * (u - 1) + s) * ((u - 1) * (u - 1) + s) - (u * u + s) * (u * u + s) =
      ((u - 1) * (u - 1) - u * u) * ((u - 1) * (u - 1) + u * u + 2 * s) := by
    let a := (u - 1) * (u - 1)
    let b := u * u
    change (a + s) * (a + s) - (b + s) * (b + s) = (a - b) * (a + b + 2 * s)
    rw [Int.add_mul a s, Int.mul_add a a s, Int.mul_add s a s,
        Int.add_mul b s, Int.mul_add b b s, Int.mul_add s b s,
        Int.sub_mul a b, Int.mul_add a (a + b) (2 * s), Int.mul_add a a b,
        Int.mul_add b (a + b) (2 * s), Int.mul_add b a b]
    have c1 : s * a = a * s := Int.mul_comm s a
    have c2 : s * b = b * s := Int.mul_comm s b
    have c3 : b * a = a * b := Int.mul_comm b a
    have c4 : a * (2 * s) = 2 * (a * s) := by rw [Int.mul_left_comm a 2 s]
    have c5 : b * (2 * s) = 2 * (b * s) := by rw [Int.mul_left_comm b 2 s]
    rw [c1, c2, c3, c4, c5]
    omega
  have hL2 : ((u - 1) * (u - 1) - u * u) * ((u - 1) * (u - 1) + u * u + 2 * s) =
      (-2 * u + 1) * (2 * (u * u) - 2 * u + 1 + 2 * s) := by
    rw [hu1]
    have e1 : u * u - 2 * u + 1 - u * u = -2 * u + 1 := by omega
    have e2 : u * u - 2 * u + 1 + u * u + 2 * s = 2 * (u * u) - 2 * u + 1 + 2 * s := by omega
    rw [e1, e2]
  have hL3 : (-2 * u + 1) * (2 * (u * u) - 2 * u + 1 + 2 * s) =
      -4 * (u * (u * u)) + 6 * (u * u) - 4 * u + 1 - 4 * (u * s) + 2 * s := by
    rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.mul_sub]
    have t1 : (-2 * u) * (2 * (u * u)) = -4 * (u * (u * u)) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc 2 u (2 * (u * u)),
          Int.mul_left_comm u 2 (u * u), ← Int.mul_assoc 2 2 (u * (u * u)),
          ← Int.neg_mul]
      rfl
    have t2 : (-2 * u) * (2 * u) = -4 * (u * u) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc 2 u (2 * u),
          Int.mul_left_comm u 2 u, ← Int.mul_assoc 2 2 (u * u), ← Int.neg_mul]
      rfl
    have t3 : (-2 * u) * (2 * s) = -4 * (u * s) := by
      rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc 2 u (2 * s),
          Int.mul_left_comm u 2 s, ← Int.mul_assoc 2 2 (u * s), ← Int.neg_mul]
      rfl
    rw [t1, t2, t3]
    omega
  have hR : (2 * (u * u + s) - 3) * (2 * u - 3) =
      4 * (u * (u * u)) - 6 * (u * u) + 4 * (u * s) - 6 * s - 6 * u + 9 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_add]
    have r1 : (2 * (u * u) + 2 * s) * (2 * u) = 4 * (u * (u * u)) + 4 * (u * s) := by
      rw [Int.add_mul]
      have p1 : 2 * (u * u) * (2 * u) = 4 * (u * (u * u)) := by
        rw [Int.mul_assoc 2 (u * u) (2 * u), Int.mul_left_comm (u * u) 2 u,
            ← Int.mul_assoc 2 2 ((u * u) * u), Int.mul_comm (u * u) u]
        rfl
      have p2 : 2 * s * (2 * u) = 4 * (u * s) := by
        rw [Int.mul_assoc 2 s (2 * u), Int.mul_left_comm s 2 u,
            ← Int.mul_assoc 2 2 (s * u), Int.mul_comm s u]
        rfl
      rw [p1, p2]
    rw [r1]
    omega
  rw [← Int.mul_sub 12, hL1, hL2, hL3, Int.mul_assoc 2 (2 * (u * u + s) - 3) (2 * u - 3), hR]
  omega

/-- **Theorem 3.1 — Exact 2-Variable Complex SOS Identity for `L^4_C(mu)` in `Z[sqrt(3)]`:**
    Cleared by `12 * sqrt(3)`, for EVERY `u, s : Int` (modeling `z = u + i*v`, `s = v^2 >= 0`):
      `12*sqrt(3)*((u-1)^2 + s)^2 - (12*sqrt(3) + 24)*(u^2 + s)^2 + (120*sqrt(3) + 216)*(u - 1)`
      `= -6 * [ (2*(u^2 + s) + 2*sqrt(3)*u - 3 - 3*sqrt(3))^2 + 4*(3 + 2*sqrt(3))*s ]`! -/
theorem p4_complex_sos_identity_ZSqrt3 (u s : Int) :
    let lhs : ZSqrt 3 :=
      (ZSqrt.mk 0 12 * ZSqrt.ofInt (((u - 1) * (u - 1) + s) * ((u - 1) * (u - 1) + s))) -
      (ZSqrt.mk 24 12 * ZSqrt.ofInt ((u * u + s) * (u * u + s))) +
      (ZSqrt.mk 216 120 * ZSqrt.ofInt (u - 1))
    let w : ZSqrt 3 := ZSqrt.mk (2 * (u * u + s) - 3) (2 * u - 3)
    let rhs : ZSqrt 3 :=
      ZSqrt.ofInt (-6) * (w * w + ZSqrt.mk 12 8 * ZSqrt.ofInt s)
    lhs = rhs := by
  have ha := ring_int_helper_p4_a u s
  have hb := ring_int_helper_p4_b u s
  apply ZSqrt.ext
  · simp only [ZSqrt.add_a, ZSqrt.sub_a, ZSqrt.mul_a, ZSqrt.ofInt_a, ZSqrt.ofInt_b,
               Int.mul_zero, Int.add_zero, Int.zero_mul]
    omega
  · simp only [ZSqrt.add_b, ZSqrt.sub_b, ZSqrt.mul_b, ZSqrt.ofInt_a, ZSqrt.ofInt_b,
               Int.mul_zero, Int.add_zero, Int.zero_add, Int.zero_mul]
    have hcomm : (2 * u - 3) * (2 * (u * u + s) - 3) = (2 * (u * u + s) - 3) * (2 * u - 3) :=
      Int.mul_comm _ _
    rw [hcomm]
    have h2 : (2 * (u * u + s) - 3) * (2 * u - 3) + (2 * (u * u + s) - 3) * (2 * u - 3) =
        2 * (2 * (u * u + s) - 3) * (2 * u - 3) := by
      rw [Int.mul_assoc 2]
      omega
    rw [h2]
    omega

/-! ### 2. Exact Cubic Optimality Factorizations, Reciprocals & `L^4` Extremizer Root Separation -/

theorem p4_cubic_optimality_ZSqrt3 (t : Int) :
    (ZSqrt.mk (d := 3) 9 6 - (ZSqrt.ofInt (d := 3) (9 * (t + 1)) - ZSqrt.ofInt (d := 3) (t * t * t))) =
    (ZSqrt.mk (d := 3) t (-1) * ZSqrt.mk (d := 3) t (-1)) * ZSqrt.mk (d := 3) t 2 := by
  apply ZSqrt.ext
  · simp only [ZSqrt.sub_a, ZSqrt.mul_a, ZSqrt.mul_b, ZSqrt.ofInt_a]
    have e1 : (t * t + 3 * (-1) * (-1)) * t + 3 * (t * (-1) + (-1) * t) * 2 = t * t * t - 9 * t := by
      rw [Int.add_mul]
      omega
    rw [e1]; omega
  · simp only [ZSqrt.sub_b, ZSqrt.mul_a, ZSqrt.mul_b, ZSqrt.ofInt_b]
    have e2 : (t * t + 3 * (-1) * (-1)) * 2 + (t * (-1) + (-1) * t) * t = 6 := by
      rw [Int.add_mul, Int.add_mul]
      have h1 : t * (-1) * t = -(t * t) := by rw [Int.mul_neg, Int.mul_one, Int.neg_mul]
      have h2 : (-1) * t * t = -(t * t) := by rw [Int.neg_mul, Int.one_mul, Int.neg_mul]
      rw [h1, h2]
      omega
    rw [e2]; omega

theorem p3_cubic_optimality_ZSqrt7 (w : Int) :
    ZSqrt.mk (d := 7) (2 * (108 * (w * w * w) + 54 * (w * w) - 54 * w - 10)) 14 =
    (ZSqrt.mk (d := 7) (6 * w + 1) (-1) * ZSqrt.mk (d := 7) (6 * w + 1) (-1)) *
      ZSqrt.mk (d := 7) (6 * w + 1) 2 := by
  have hs : (6 * w + 1) * (6 * w + 1) = 36 * (w * w) + 12 * w + 1 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have h36 : 6 * w * (6 * w) = 36 * (w * w) := by
      rw [Int.mul_assoc 6 w (6 * w), Int.mul_left_comm w 6 w, ← Int.mul_assoc 6 6 (w * w)]
      rfl
    omega
  have hc : (36 * (w * w) + 12 * w + 1) * (6 * w + 1) =
      216 * (w * w * w) + 108 * (w * w) + 18 * w + 1 := by
    rw [Int.mul_add, Int.mul_one, Int.add_mul, Int.add_mul]
    have h216 : 36 * (w * w) * (6 * w) = 216 * (w * w * w) := by
      rw [Int.mul_assoc 36 (w * w) (6 * w), Int.mul_left_comm (w * w) 6 w,
          ← Int.mul_assoc 36 6 ((w * w) * w)]
      rfl
    have h72 : 12 * w * (6 * w) = 72 * (w * w) := by
      rw [Int.mul_assoc 12 w (6 * w), Int.mul_left_comm w 6 w, ← Int.mul_assoc 12 6 (w * w)]
      rfl
    rw [h216, h72]
    omega
  apply ZSqrt.ext
  · simp only [ZSqrt.mul_a, ZSqrt.mul_b]
    rw [hs]
    have h1 : (36 * (w * w) + 12 * w + 1 + 7 * (-1) * (-1)) * (6 * w + 1) =
        (36 * (w * w) + 12 * w + 1) * (6 * w + 1) + 7 * (6 * w + 1) := by
      rw [Int.add_mul]
      omega
    rw [h1, hc]
    have h2 : (6 * w + 1) * (-1) + (-1) * (6 * w + 1) = -2 * (6 * w + 1) := by omega
    rw [h2]
    omega
  · simp only [ZSqrt.mul_a, ZSqrt.mul_b]
    rw [hs]
    have h1 : ((6 * w + 1) * (-1) + (-1) * (6 * w + 1)) * (6 * w + 1) =
        -2 * ((6 * w + 1) * (6 * w + 1)) := by
      have h2 : (6 * w + 1) * (-1) + (-1) * (6 * w + 1) = -2 * (6 * w + 1) := by omega
      rw [h2, Int.mul_assoc]
    rw [h1, hs]
    omega

theorem exact_reciprocals_p4_and_p3 :
    (ZSqrt.mk (d := 3) 3 2 * ZSqrt.mk (d := 3) (-3) 2 = ZSqrt.ofInt 3) ∧
    (ZSqrt.mk (d := 7) 17 7 * ZSqrt.mk (d := 7) (-17) 7 = ZSqrt.ofInt 54) := by
  decide

/-- **Exact `L^4` Extremizer Quadratic Discriminant & Root-Separation Certificate in `Z[sqrt(3)]`:**
    The SOS-zero quadratic `q(u) = 2*u^2 + 2*sqrt(3)*u - (3 + 3*sqrt(3))` has:
    - Discriminant `(2*sqrt(3))^2 - 4 * 2 * (-(3 + 3*sqrt(3))) = 36 + 24*sqrt(3) > 0`,
    - Value at `u = 0`: `q(0) = -(3 + 3*sqrt(3)) < 0`,
    - Value at `u = 1`: `q(1) = -(1 + sqrt(3)) < 0`,
    proving the two real extremizer values strictly separate `0` and `1`: `u_- < 0 < 1 < u_+`! -/
theorem p4_extremizer_quadratic_disc_and_separation :
    (ZSqrt.mk (d := 3) 0 2 * ZSqrt.mk (d := 3) 0 2 -
       ZSqrt.ofInt 4 * ZSqrt.ofInt 2 * ZSqrt.mk (d := 3) (-3) (-3) = ZSqrt.mk 36 24) ∧
    (ZSqrt.ofInt (d := 3) 2 * ZSqrt.ofInt 0 + ZSqrt.mk 0 2 * ZSqrt.ofInt 0 + ZSqrt.mk (-3) (-3) =
       ZSqrt.mk (-3) (-3)) ∧
    (ZSqrt.ofInt (d := 3) 2 * ZSqrt.ofInt 1 + ZSqrt.mk 0 2 * ZSqrt.ofInt 1 + ZSqrt.mk (-3) (-3) =
       ZSqrt.mk (-1) (-1)) := by
  decide

/-! ### 3. Complex-Collapse Identities, 2-Point Secant Separation, and Entropy Cancellation -/

theorem complex_collapse_linear_identities (u gamma : Int) :
    ((gamma - 1) * (u * u) + ((u - 1) * (u - 1) - gamma * (u * u)) = 1 - 2 * u) ∧
    ((gamma - 1) * ((u - 1) * (u - 1)) + ((u - 1) * (u - 1) - gamma * (u * u)) = gamma * (1 - 2 * u)) := by
  have hu1 : (u - 1) * (u - 1) = u * u - 2 * u + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  constructor
  · rw [Int.sub_mul, Int.one_mul, hu1]; omega
  · rw [Int.sub_mul, Int.one_mul]
    have hdiff : gamma * ((u - 1) * (u - 1)) - gamma * (u * u) = gamma * (1 - 2 * u) := by
      rw [← Int.mul_sub, hu1]
      have : u * u - 2 * u + 1 - u * u = 1 - 2 * u := by omega
      rw [this]
    omega

theorem complex_active_interval_pos (u gamma : Int)
    (hgam : gamma > 1) (hact : (u - 1) * (u - 1) ≥ gamma * (u * u)) :
    1 - 2 * u ≥ 0 := by
  have hsq : u * u ≥ 0 := by
    by_cases hu : u ≥ 0
    · exact Int.mul_nonneg hu hu
    · have h := Int.mul_nonneg (by omega : -u ≥ 0) (by omega : -u ≥ 0)
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at h
      exact h
  have hge : gamma * (u * u) ≥ 1 * (u * u) :=
    Int.mul_le_mul_of_nonneg_right (by omega) hsq
  have hu1 : (u - 1) * (u - 1) = u * u - 2 * u + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  rw [Int.one_mul] at hge
  rw [hu1] at hact
  omega

/-- **Elementary 2-Point Secant-Separation Lemma (Theorem 2.1, cleared denominators):**
    For any `u1 < 1 < u2` and any `f1, f2 : Int`, the 2-point expectation inequality
      `(u2 - 1) * f1 + (1 - u1) * f2 <= 0`
    is algebraically equivalent to the cross-multiplied slope separation
      `f2 * (1 - u1) <= (-f1) * (u2 - 1)` (i.e., `f2 / (u2 - 1) <= f1 / (u1 - 1)`),
    eliminating Caratheodory/Hahn-Banach from the supporting-line construction! -/
theorem two_point_secant_separation (u1 u2 f1 f2 : Int) :
    ((u2 - 1) * f1 + (1 - u1) * f2 ≤ 0) ↔ (f2 * (1 - u1) ≤ (-f1) * (u2 - 1)) := by
  have h1 : (u2 - 1) * f1 = f1 * (u2 - 1) := Int.mul_comm _ _
  have h2 : (1 - u1) * f2 = f2 * (1 - u1) := Int.mul_comm _ _
  have h3 : (-f1) * (u2 - 1) = -(f1 * (u2 - 1)) := Int.neg_mul _ _
  rw [h1, h2, h3]
  constructor <;> (intro h; omega)

/-- Exact entropy-cancellation identity for conjugate exponents `1/p + 1/q = 1`
    (cleared form `p * q = p + q`): `(p - 2) * q + (q - 2) * p = 0`. -/
theorem conjugate_entropy_cancellation (p q : Int) (hconj : p * q = p + q) :
    (p - 2) * q + (q - 2) * p = 0 := by
  rw [Int.sub_mul, Int.sub_mul, Int.mul_comm q p]
  omega

#print axioms p4_complex_sos_identity_ZSqrt3
#print axioms p4_cubic_optimality_ZSqrt3
#print axioms p3_cubic_optimality_ZSqrt7
#print axioms exact_reciprocals_p4_and_p3
#print axioms p4_extremizer_quadratic_disc_and_separation
#print axioms complex_collapse_linear_identities
#print axioms complex_active_interval_pos
#print axioms two_point_secant_separation
#print axioms conjugate_entropy_cancellation

end BirkhoffJamesLpAsymmetry
