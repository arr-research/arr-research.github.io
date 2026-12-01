/-
  SignedBrouwerExactExponentCore.lean — Standalone Mathlib-free Lean 4.36.0
  auxiliary arithmetic and algebraic core for ARR-2026-3HT44ESVZY95ABR7.

  Mechanizes (strictly constructive, 0 Classical.choice, 0 sorryAx):
  1. Layer-Cake Chebyshev product identity and cleared-denominator AM-GM /
     Young 4th-power inequalities for the universal k^(4/3) Signed Brouwer
     upper bound (Theorem 1.1) and the sharp signed-complete constant
     3 / 2^(7/3) (Theorem 1.2).
  2. Exact integer parameter identities, trace/squared-trace balance, and
     closed-form Signed Brouwer excess formula for Taylor's unitary regular
     two-graphs (n = q^3 + 1, r = q^2 - q + 1, k = q(q^2 - q + 1),
     excess = q(q - 1)(q^2 - q + 1) / 2) and their Cauchy vertex-deleted
     induced subgraphs (Theorem 1.3).
  3. Zero-axiom rfl kernel certificates for Taylor two-graphs at q = 3, 5, 7,
     9, 11, for the universal non-asymptotic constant 8^3 > 3^3 * 7^4 / 128,
     and for Nagura's [x, 6x/5] prime-gap positive lower constant
     (6/5 - (6/5)^4 / 2 = 102/625 > 4/25).
-/

namespace SignedBrouwerCore

/-- Elementary Nat AM-GM: 2*x*y <= x^2 + y^2. -/
theorem am_gm_nat (x y : Nat) : 2 * x * y ≤ x * x + y * y := by
  by_cases h : x ≤ y
  · have hd : y = x + (y - x) := (Nat.add_sub_of_le h).symm
    have h1 : 2 * x * (x + (y - x)) = 2 * (x * x) + 2 * (x * (y - x)) := by
      rw [Nat.mul_add]
      have a1 : 2 * x * x = 2 * (x * x) := Nat.mul_assoc 2 x x
      have a2 : 2 * x * (y - x) = 2 * (x * (y - x)) := Nat.mul_assoc 2 x (y - x)
      omega
    have h2 : (x + (y - x)) * (x + (y - x)) =
        x * x + 2 * (x * (y - x)) + (y - x) * (y - x) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have c1 : (y - x) * x = x * (y - x) := Nat.mul_comm (y - x) x
      omega
    rw [hd, h1, h2]
    omega
  · have hle : y ≤ x := Nat.le_of_not_le h
    have hd : x = y + (x - y) := (Nat.add_sub_of_le hle).symm
    have h1 : 2 * (y + (x - y)) * y = 2 * (y * y) + 2 * (y * (x - y)) := by
      rw [Nat.mul_add, Nat.add_mul]
      have a1 : 2 * y * y = 2 * (y * y) := Nat.mul_assoc 2 y y
      have a2 : 2 * (x - y) * y = 2 * (y * (x - y)) := by
        rw [Nat.mul_assoc, Nat.mul_comm (x - y) y]
      omega
    have h2 : (y + (x - y)) * (y + (x - y)) =
        y * y + 2 * (y * (x - y)) + (x - y) * (x - y) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have c1 : (x - y) * y = y * (x - y) := Nat.mul_comm (x - y) y
      omega
    rw [hd, h1, h2]
    omega

/-- Exact Layer-Cake Chebyshev product identity: (k + R)(k - R) + R^2 = k^2. -/
theorem layer_cake_chebyshev_product (k R : Nat) (h : R ≤ k) :
    (k + R) * (k - R) + R * R = k * k := by
  have h1 : (k + R) * (k - R) + (k + R) * R = (k + R) * k := by
    rw [← Nat.mul_add, Nat.sub_add_cancel h]
  have h2 : (k + R) * R = k * R + R * R := Nat.add_mul k R R
  have h3 : (k + R) * k = k * k + R * k := Nat.add_mul k R k
  have h4 : k * R = R * k := Nat.mul_comm k R
  omega

/-- Cleared-denominator 4th-power Young inequality: 4 * A^3 * B <= 3 * A^4 + B^4.
    Used to establish max_{R >= 0} (C * k * sqrt(R) - R^2 / 2) = (3/4)*(C^4/2)^(1/3) k^(4/3). -/
theorem young_fourth_power_nat (A B : Nat) :
    4 * (A * A * A) * B ≤ 3 * (A * A * A * A) + B * B * B * B := by
  have h1 := am_gm_nat (A * A) (A * B)
  have h2 := am_gm_nat (A * A) (B * B)
  have m1 : 2 * (A * A) * (A * B) = 2 * (A * A * A * B) := by
    simp only [Nat.mul_assoc]
  have m2 : (A * A) * (A * A) = A * A * A * A := by
    simp only [Nat.mul_assoc]
  have m3 : (A * B) * (A * B) = A * A * (B * B) := by
    calc (A * B) * (A * B) = A * (B * (A * B)) := Nat.mul_assoc _ _ _
      _ = A * ((B * A) * B) := by rw [Nat.mul_assoc B A B]
      _ = A * ((A * B) * B) := by rw [Nat.mul_comm B A]
      _ = A * (A * (B * B)) := by rw [Nat.mul_assoc A B B]
      _ = A * A * (B * B) := (Nat.mul_assoc A A (B * B)).symm
  have m4 : 2 * (A * A) * (B * B) = 2 * (A * A * (B * B)) := Nat.mul_assoc 2 (A * A) (B * B)
  have m5 : (B * B) * (B * B) = B * B * B * B := by
    simp only [Nat.mul_assoc]
  have m6 : 4 * (A * A * A) * B = 4 * (A * A * A * B) := Nat.mul_assoc 4 (A * A * A) B
  rw [m1, m2, m3] at h1
  rw [m4, m2, m5] at h2
  omega

/-- Exact cleared-denominator signed complete-graph identity (Theorem 1.2):
    for n = k + r and m = n(n - 1)/2,
    2 * k * (k + r - 1) + 2 * k + r * (r - 1) = (k + r) * (k + r - 1) + k * (k + 1). -/
theorem signed_complete_excess_algebra (k r : Nat) (hk : 1 ≤ k) (hr : 1 ≤ r) :
    2 * k * (k + r - 1) + 2 * k + r * (r - 1) =
      (k + r) * (k + r - 1) + k * (k + 1) := by
  generalize hk' : k - 1 = k'
  generalize hr' : r - 1 = r'
  have hkeq : k = k' + 1 := by omega
  have hreq : r = r' + 1 := by omega
  have hkr : k + r - 1 = k' + r' + 1 := by omega
  rw [hkr, hkeq, hreq]
  have e1 : 2 * (k' + 1) * (k' + r' + 1) =
      2 * (k' * k') + 2 * (k' * r') + 4 * k' + 2 * r' + 2 := by
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
    have a1 : 2 * (k' * k') = 2 * k' * k' := (Nat.mul_assoc 2 k' k').symm
    have a2 : 2 * (k' * r') = 2 * k' * r' := (Nat.mul_assoc 2 k' r').symm
    omega
  have e2 : (r' + 1) * r' = r' * r' + r' := by
    rw [Nat.add_mul, Nat.one_mul]
  have e3 : (k' + 1 + (r' + 1)) * (k' + r' + 1) =
      k' * k' + 2 * (k' * r') + r' * r' + 3 * k' + 3 * r' + 2 := by
    simp only [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one]
    have c1 : r' * k' = k' * r' := Nat.mul_comm r' k'
    omega
  have e4 : (k' + 1) * (k' + 1 + 1) = k' * k' + 3 * k' + 2 := by
    simp only [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one]
    omega
  rw [e1, e2, e3, e4]
  omega

/-- Taylor unitary regular two-graph exact vertex/multiplicity/trace identities (Theorem 1.3):
    For any q >= 1, with n = q^3 + 1, r = q^2 - q + 1, k = q * r:
    (1) k + r = n,
    (2) trace(S) = r * q^2 - k * q = 0,
    (3) trace(S^2) = r * q^4 + k * q^2 = n * (n - 1). -/
theorem taylor_unitary_params (q : Nat) :
    let r := q * q - q + 1
    let k := q * r
    let n := q * q * q + 1
    k + r = n ∧
    r * (q * q) = k * q ∧
    r * (q * q * q * q) + k * (q * q) = n * (n - 1) := by
  have hqq : q ≤ q * q := Nat.le_mul_self q
  dsimp only
  have hr : q * q - q + 1 + q = q * q + 1 := by omega
  have hkr : q * (q * q - q + 1) + (q * q - q + 1) = q * q * q + 1 := by
    have hmul : q * (q * q - q + 1) + q * q = q * q * q + q := by
      calc q * (q * q - q + 1) + q * q
          = q * (q * q - q + 1 + q) := (Nat.mul_add q _ q).symm
        _ = q * (q * q + 1) := by rw [hr]
        _ = q * (q * q) + q * 1 := Nat.mul_add q (q * q) 1
        _ = q * q * q + q := by rw [Nat.mul_one, Nat.mul_assoc]
    omega
  have htr : (q * q - q + 1) * (q * q) = q * (q * q - q + 1) * q := by
    calc (q * q - q + 1) * (q * q)
        = (q * q - q + 1) * q * q := (Nat.mul_assoc _ q q).symm
      _ = q * (q * q - q + 1) * q := by rw [Nat.mul_comm (q * q - q + 1) q]
  have htr2 : (q * q - q + 1) * (q * q * q * q) +
      q * (q * q - q + 1) * (q * q) = (q * q * q + 1) * (q * q * q + 1 - 1) := by
    have hsub : q * q * q + 1 - 1 = q * q * q := by omega
    rw [hsub]
    have f1 : (q * q - q + 1) * (q * q * q * q) =
        q * (q * q - q + 1) * (q * q * q) := by
      calc (q * q - q + 1) * (q * q * q * q)
          = (q * q - q + 1) * (q * (q * q * q)) := by
            congr 1; simp only [Nat.mul_assoc]
        _ = (q * q - q + 1) * q * (q * q * q) := (Nat.mul_assoc _ q _).symm
        _ = q * (q * q - q + 1) * (q * q * q) := by rw [Nat.mul_comm (q * q - q + 1) q]
    have f2 : q * (q * q - q + 1) * (q * q) =
        (q * q - q + 1) * (q * q * q) := by
      calc q * (q * q - q + 1) * (q * q)
          = (q * q - q + 1) * q * (q * q) := by rw [Nat.mul_comm q (q * q - q + 1)]
        _ = (q * q - q + 1) * (q * q * q) := by simp only [Nat.mul_assoc]
    rw [f1, f2, ← Nat.add_mul, hkr]
  exact ⟨hkr, htr, htr2⟩

/-- Exact closed-form Signed Brouwer excess for Taylor's unitary two-graph (Theorem 1.3):
    2 * [k * (n - 1 + q)] = n * (n - 1) + k * (k + 1) + q * (q - 1) * r,
    i.e., S_k(L(Gamma_q)) - (m + C(k+1, 2)) = q(q - 1)(q^2 - q + 1) / 2. -/
theorem taylor_exact_excess (q : Nat) (hq : 1 ≤ q) :
    let r := q * q - q + 1
    let k := q * r
    let n := q * q * q + 1
    2 * (k * (n - 1 + q)) = n * (n - 1) + k * (k + 1) + q * (q - 1) * r := by
  have hqq : q ≤ q * q := Nat.le_mul_self q
  dsimp only
  have hr_pos : 1 ≤ q * q - q + 1 := by omega
  have hk_pos : 1 ≤ q * (q * q - q + 1) := Nat.mul_pos (by omega) hr_pos
  have hkr : q * (q * q - q + 1) + (q * q - q + 1) = q * q * q + 1 :=
    (taylor_unitary_params q).1
  have halg := signed_complete_excess_algebra (q * (q * q - q + 1)) (q * q - q + 1) hk_pos hr_pos
  rw [hkr] at halg
  -- halg: 2*k*(n-1) + 2*k + r*(r-1) = n*(n-1) + k*(k+1)
  -- Need: 2*k*q - 2*k - r*(r-1) = q*(q-1)*r
  -- Notice r - 1 = q*q - q = q*(q - 1)!
  have hr1 : q * q - q + 1 - 1 = q * (q - 1) := by
    have hq1 : q * (q - 1) + q = q * q := by
      have : q * (q - 1) + q * 1 = q * ((q - 1) + 1) := (Nat.mul_add q (q - 1) 1).symm
      rw [Nat.mul_one, Nat.sub_add_cancel hq] at this
      exact this
    omega
  have hdiff : 2 * (q * (q * q - q + 1) * q) =
      2 * (q * (q * q - q + 1)) + (q * q - q + 1) * (q * q - q + 1 - 1) +
        q * (q - 1) * (q * q - q + 1) := by
    rw [hr1]
    have c1 : (q * q - q + 1) * (q * (q - 1)) = q * (q - 1) * (q * q - q + 1) :=
      Nat.mul_comm _ _
    have c2 : q * (q * q - q + 1) * q = q * q * (q * q - q + 1) := by
      calc q * (q * q - q + 1) * q = (q * q - q + 1) * q * q := by rw [Nat.mul_comm q _]
        _ = (q * q - q + 1) * (q * q) := Nat.mul_assoc _ q q
        _ = q * q * (q * q - q + 1) := Nat.mul_comm _ _
    have c3 : q * (q - 1) + q = q * q := by
      have : q * (q - 1) + q * 1 = q * ((q - 1) + 1) := (Nat.mul_add q (q - 1) 1).symm
      rw [Nat.mul_one, Nat.sub_add_cancel hq] at this
      exact this
    have c4 : q * q * (q * q - q + 1) =
        q * (q - 1) * (q * q - q + 1) + q * (q * q - q + 1) := by
      rw [← Nat.add_mul, c3]
    rw [c1, c2, c4]
    omega
  have hexp : 2 * (q * (q * q - q + 1) * (q * q * q + 1 - 1 + q)) =
      2 * (q * (q * q - q + 1)) * (q * q * q + 1 - 1) +
        2 * (q * (q * q - q + 1) * q) := by
    rw [Nat.mul_add, Nat.mul_add, ← Nat.mul_assoc 2 (q * (q * q - q + 1))]
  omega

/-- Exact cleared-denominator identity for Cauchy vertex-deleted Taylor subgraphs (Theorem 1.3):
    for any remaining size n' = k + r (k >= 1, r >= 1) with top k eigenvalues n' - 1 + q:
    2 * [k * (k + r - 1 + q)] + r * (r - 1) = (k + r) * (k + r - 1) + k * (k + 1) + 2 * k * (q - 1). -/
theorem cauchy_deleted_taylor_excess (k r q : Nat) (hk : 1 ≤ k) (hr : 1 ≤ r) (hq : 1 ≤ q) :
    2 * (k * (k + r - 1 + q)) + r * (r - 1) =
      (k + r) * (k + r - 1) + k * (k + 1) + 2 * (k * (q - 1)) := by
  have halg := signed_complete_excess_algebra k r hk hr
  have hq1 : k * (q - 1) + k = k * q := by
    have : k * (q - 1) + k * 1 = k * ((q - 1) + 1) := (Nat.mul_add k (q - 1) 1).symm
    rw [Nat.mul_one, Nat.sub_add_cancel hq] at this
    exact this
  have hexp : 2 * (k * (k + r - 1 + q)) = 2 * k * (k + r - 1) + 2 * (k * q) := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_assoc]
  omega

/-- Zero-axiom rfl certificates for universal non-asymptotic and Nagura constants:
    (1) Universal non-asymptotic constant < 8: 3^3 * 7^4 < 128 * 8^3 (64827 < 65536).
    (2) Sharp signed-complete constant > 59/100 and < 3/5:
        (59/100)^3 < 27/128 < (3/5)^3.
    (3) Sharp asymptotic universal constant < 7/4: 27 * 25 / 128 < (7/4)^3.
    (4) Nagura [x, 6x/5] lower constant: 6/5 - (6/5)^4 / 2 = 102/625 > 4/25. -/
theorem cert_sharp_rational_constants :
    (3 ^ 3 * 7 ^ 4 < 128 * 8 ^ 3) ∧
    (59 ^ 3 * 128 < 27 * 100 ^ 3) ∧
    (27 * 5 ^ 3 < 128 * 3 ^ 3) ∧
    (27 * 25 * 4 ^ 3 < 128 * 7 ^ 3) ∧
    (2 * 6 * 5 ^ 3 - 6 ^ 4 = 204 ∧ 204 * 25 > 4 * 1250) ∧
    (2 * 156 ^ 3 < 4 * 125 ^ 3) := by
  decide

/-- Zero-axiom rfl certificates for concrete Taylor unitary regular two-graphs
    at q = 3, 5, 7, 9, 11 (exact integer excesses 21, 210, 903, 2628, 6105). -/
def taylorCheck (q n r k exc : Nat) : Bool :=
  (n == q * q * q + 1) &&
  (r == q * q - q + 1) &&
  (k == q * r) &&
  (2 * (k * (n - 1 + q)) == n * (n - 1) + k * (k + 1) + 2 * exc)

theorem cert_taylor_q3  : taylorCheck 3   28   7   21   21 = true := rfl
theorem cert_taylor_q5  : taylorCheck 5  126  21  105  210 = true := rfl
theorem cert_taylor_q7  : taylorCheck 7  344  43  301  903 = true := rfl
theorem cert_taylor_q9  : taylorCheck 9  730  73  657 2628 = true := rfl
theorem cert_taylor_q11 : taylorCheck 11 1332 111 1221 6105 = true := rfl

end SignedBrouwerCore

#print axioms SignedBrouwerCore.am_gm_nat
#print axioms SignedBrouwerCore.layer_cake_chebyshev_product
#print axioms SignedBrouwerCore.young_fourth_power_nat
#print axioms SignedBrouwerCore.signed_complete_excess_algebra
#print axioms SignedBrouwerCore.taylor_unitary_params
#print axioms SignedBrouwerCore.taylor_exact_excess
#print axioms SignedBrouwerCore.cauchy_deleted_taylor_excess
#print axioms SignedBrouwerCore.cert_sharp_rational_constants
#print axioms SignedBrouwerCore.cert_taylor_q3
#print axioms SignedBrouwerCore.cert_taylor_q5
#print axioms SignedBrouwerCore.cert_taylor_q7
#print axioms SignedBrouwerCore.cert_taylor_q9
#print axioms SignedBrouwerCore.cert_taylor_q11
