/-!
# OV-83 Standalone Lean 4.36.0 Verification Kernel
Paper: "Parity-Splitting Duality, Exact Mod-8 Tetrachotomy, Universal Kummer
Unboundedness, and Complete Cartier-Automaton Classification of p^2-Avoiding
Generalized Motzkin Numbers"
ARR ID: ARR-2026-50P2CD4BBB8BHB29

Zero external imports, zero `sorry`, zero custom axioms.
Every theorem below is verified by the Lean 4.36.0 kernel under `-DwarningAsError=true`,
and its exact axiom footprint is recorded verbatim in `data/lean_axioms_audit.txt`.
-/

namespace OV83

/-- Theorem 1 (Universal Zero-Borrow Kummer Inequality, Theorem 2.1(c)):
For every integer `p ≥ 2` and every `k : Nat`, `p^k ≥ k + 1`.
Consequently, for `ℓ ≥ 1` and `d + 1 ≥ p^(ℓ - 1)`, `2 * d + r + 1 ≥ (r - 1) + 2 * ℓ`,
which is the exact arithmetic core of `v_p(M_{2(p^r - 2)}(b, c)) ≥ r - 1` when `p ∣ b`. -/
theorem pow_ge_succ (p : Nat) (hp : p ≥ 2) : ∀ k : Nat, p ^ k ≥ k + 1
  | 0 => by simp
  | k + 1 => by
    have ih := pow_ge_succ p hp k
    have h1 : p ^ (k + 1) = p ^ k * p := Nat.pow_succ p k
    have h2 : (k + 1) * 2 ≤ p ^ k * p := Nat.mul_le_mul ih hp
    omega

theorem zero_borrow_kummer_bound (p r l d : Nat) (hp : p ≥ 2) (hr : r ≥ 1) (hl : l ≥ 1)
    (hd : d + 1 ≥ p ^ (l - 1)) :
    2 * d + r + 1 ≥ (r - 1) + 2 * l := by
  have hpow := pow_ge_succ p hp (l - 1)
  have hle : l - 1 + 1 ≤ d + 1 := Nat.le_trans hpow hd
  omega

/-- Theorem 2 (Projective Collapse Modulo 8 for Odd `b`, Theorem 3.1):
Every odd integer `b` satisfies `b^2 % 8 = 1`, so `c / b^2 ≡ c (mod 8)` is independent of `b`. -/
theorem odd_sq_mod8 (b : Nat) (hb : b % 2 = 1) : (b * b) % 8 = 1 := by
  have hr : b % 8 = 1 ∨ b % 8 = 3 ∨ b % 8 = 5 ∨ b % 8 = 7 := by omega
  rw [Nat.mul_mod]
  rcases hr with h | h | h | h <;> rw [h]

/-- Theorem 3 (Cubic Cancellation & Duality Square Identity in `Z/8Z`, Theorem 3.1):
(a) For every odd `c`, `4 * (1 + c^2) ≡ 0 (mod 8)` (the exact `A(t)^3` cancellation in the
    even parity-splitting equation modulo 8).
(b) For all `A, S : Nat`, `(3 * A + 6 * S)^2 ≡ A^2 + 4 * A * S + 4 * S^2 (mod 8)`
    (since `-2 ≡ 6 (mod 8)`, establishing the exact square identity in the `c ↦ 3c` duality proof). -/
theorem cubic_cancellation_mod8 (c : Nat) (hc : c % 2 = 1) :
    (4 * (1 + c * c)) % 8 = 0 := by
  have hsq := odd_sq_mod8 c hc
  omega

theorem duality_square_mod8 (A S : Nat) :
    ((3 * A + 6 * S) * (3 * A + 6 * S)) % 8 = (A * A + 4 * A * S + 4 * S * S) % 8 := by
  have hexp : (3 * A + 6 * S) * (3 * A + 6 * S) =
      9 * (A * A) + 36 * (A * S) + 36 * (S * S) := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have h1 : 3 * A * (3 * A) = 9 * (A * A) := by
      calc 3 * A * (3 * A) = 3 * (A * (3 * A)) := Nat.mul_assoc 3 A (3 * A)
        _ = 3 * (3 * (A * A)) := by rw [Nat.mul_left_comm A 3 A]
        _ = (3 * 3) * (A * A) := (Nat.mul_assoc 3 3 (A * A)).symm
        _ = 9 * (A * A) := rfl
    have h2 : 3 * A * (6 * S) = 18 * (A * S) := by
      calc 3 * A * (6 * S) = 3 * (A * (6 * S)) := Nat.mul_assoc 3 A (6 * S)
        _ = 3 * (6 * (A * S)) := by rw [Nat.mul_left_comm A 6 S]
        _ = (3 * 6) * (A * S) := (Nat.mul_assoc 3 6 (A * S)).symm
        _ = 18 * (A * S) := rfl
    have h3 : 6 * S * (3 * A) = 18 * (A * S) := by
      calc 6 * S * (3 * A) = 6 * (S * (3 * A)) := Nat.mul_assoc 6 S (3 * A)
        _ = 6 * (3 * (S * A)) := by rw [Nat.mul_left_comm S 3 A]
        _ = (6 * 3) * (S * A) := (Nat.mul_assoc 6 3 (S * A)).symm
        _ = 18 * (A * S) := by rw [Nat.mul_comm S A]
    have h4 : 6 * S * (6 * S) = 36 * (S * S) := by
      calc 6 * S * (6 * S) = 6 * (S * (6 * S)) := Nat.mul_assoc 6 S (6 * S)
        _ = 6 * (6 * (S * S)) := by rw [Nat.mul_left_comm S 6 S]
        _ = (6 * 6) * (S * S) := (Nat.mul_assoc 6 6 (S * S)).symm
        _ = 36 * (S * S) := rfl
    rw [h1, h2, h3, h4]
    omega
  rw [hexp]
  have hmod : 9 * (A * A) + 36 * (A * S) + 36 * (S * S) =
      (A * A + 4 * (A * S) + 4 * (S * S)) + 8 * (A * A + 4 * (A * S) + 4 * (S * S)) := by
    omega
  have ha : 4 * A * S = 4 * (A * S) := Nat.mul_assoc 4 A S
  have hs : 4 * S * S = 4 * (S * S) := Nat.mul_assoc 4 S S
  rw [ha, hs, hmod, Nat.add_mul_mod_self_left]

/-- Theorem 4 (Exact Mod-8 Tetrachotomy Algebra on `(E_n, O_n)`, Theorem 3.1):
For any odd `e, o`:
- Type I (`e % 8 = o % 8`): `e + 1*o ≡ 2 or 6`, `e + 3*o ≡ 4`, `e + 5*o ≡ 2 or 6`, `e + 7*o ≡ 0 (mod 8)`.
- Type II (`(e + o) % 8 = 4`): `e + 1*o ≡ 4`, `e + 3*o ≡ 2 or 6`, `e + 5*o ≡ 0`, `e + 7*o ≡ 2 or 6 (mod 8)`. -/
theorem mod8_tetrachotomy_typeI (e o : Nat) (he : e % 2 = 1) (heo : e % 8 = o % 8) :
    ((e + o) % 4 = 2) ∧ ((e + 3 * o) % 8 = 4) ∧ ((e + 5 * o) % 4 = 2) ∧ ((e + 7 * o) % 8 = 0) := by
  omega

theorem mod8_tetrachotomy_typeII (e o : Nat) (he : e % 2 = 1) (hsum : (e + o) % 8 = 4) :
    ((e + o) % 8 = 4) ∧ ((e + 3 * o) % 4 = 2) ∧ ((e + 5 * o) % 8 = 0) ∧ ((e + 7 * o) % 4 = 2) := by
  omega

/-- Theorem 5 (Mod-2 Parity Law via Dyadic Recurrence, Theorem 3.1):
Define `aMod2 : Nat → Bool` by the mod-2 master recurrence `A_{2k} = 1`, `A_{2k+1} = 1 - A_k`,
and `v2Odd : Nat → Bool` testing whether `v_2(k)` is odd. Then `aMod2 m = !v2Odd (m + 1)` for all `m`. -/
def aMod2 (m : Nat) : Bool :=
  if h : m % 2 = 0 then true else !(aMod2 (m / 2))
termination_by m
decreasing_by omega

def v2Odd (k : Nat) : Bool :=
  if h0 : k = 0 then false
  else if h1 : k % 2 = 1 then false
  else !(v2Odd (k / 2))
termination_by k
decreasing_by omega

theorem mod2_parity_law (m : Nat) : aMod2 m = !(v2Odd (m + 1)) := by
  induction m using Nat.strongRecOn with
  | ind n ih =>
    unfold aMod2 v2Odd
    by_cases hev : n % 2 = 0
    · have h1 : (n + 1) % 2 = 1 := by omega
      simp [hev, h1]
    · have h1 : (n + 1) % 2 ≠ 1 := by omega
      have hlt : n / 2 < n := by omega
      have hdiv : (n + 1) / 2 = n / 2 + 1 := by omega
      simp [hev, h1, hdiv, ih (n / 2) hlt]

/-- Theorem 6 (Finite-State Cartier Module Degree Closure over `Z/p^2Z`, Theorem 4.1):
For every odd prime `p ≥ 3`:
- `(2 + (p - 1)) / p ≤ 2` (in fact `≤ 1`), so `deg(A') ≤ 2` whenever `deg(A) ≤ 2`.
- `(4 + 3 * p - 3) / p ≤ 4` (in fact `≤ 3`), so `deg(B') ≤ 4` whenever `deg(B) ≤ 4` and `deg(A) ≤ 2`. -/
theorem cartier_degree_closure (p : Nat) (hp : p ≥ 3) :
    (2 + (p - 1)) / p ≤ 2 ∧ (4 + (3 * p - 3)) / p ≤ 4 := by
  constructor
  · have h1 : 2 + (p - 1) < p * 2 := by omega
    have h2 : (2 + (p - 1)) / p < 2 := Nat.div_lt_of_lt_mul h1
    omega
  · have h1 : 4 + (3 * p - 3) < p * 4 := by omega
    have h2 : (4 + (3 * p - 3)) / p < 4 := Nat.div_lt_of_lt_mul h1
    omega

/-- Exact combinatorial weighted Motzkin path DP modulo `m` on `Nat` (pure linear list scan,
zero division, zero indexing, instant kernel reduction). -/
def motzkinStepModAux (m b c : Nat) : Nat → List Nat → List Nat
  | prev, [] => [prev % m]
  | prev, [x] => [(prev + b * x) % m, x % m]
  | prev, x :: y :: rest => ((prev + b * x + c * y) % m) :: motzkinStepModAux m b c x (y :: rest)

def motzkinDPModGo (m b c : Nat) : Nat → List Nat → List Nat
  | 0, dp => dp
  | k + 1, dp => motzkinDPModGo m b c k (motzkinStepModAux m b c 0 dp)

def motzkinDPMod (m n b c : Nat) : Nat :=
  match motzkinDPModGo m b c n [1 % m] with
  | x :: _ => x
  | [] => 0

/-- Theorem 7 (Kernel Verification of All 6 Non-Avoiding `p = 3` Classes Mod 9, Theorem 4.1):
Every unit class `c ∈ {1, 2, 4, 5, 7, 8} (mod 9)` has an explicit `n ≤ 14` with `9 ∣ M_n(1, c)`.
Proved by pure kernel reduction (`rfl`), zero `sorryAx`. -/
theorem witness_p3_all6_nonavoiding :
    (motzkinDPMod 9 4 1 1 == 0 &&
     motzkinDPMod 9 7 1 2 == 0 &&
     motzkinDPMod 9 14 1 4 == 0 &&
     motzkinDPMod 9 4 1 5 == 0 &&
     motzkinDPMod 9 13 1 7 == 0 &&
     motzkinDPMod 9 2 1 8 == 0) = true := by rfl

/-- Theorem 8 (Kernel Verification of Sharp Kummer Unboundedness Witnesses at `p = 2, 3, 5`,
Theorem 2.1(c)):
Confirms exact `v_2(M_4(2, 1)) ≥ 1`, `v_2(M_{12}(2, 1)) ≥ 2`, `v_2(M_{28}(2, 1)) ≥ 3`,
`v_3(M_{14}(3, 1)) ≥ 1`, and `v_5(M_6(5, 1)) ≥ 1` by pure kernel reduction (`rfl`). -/
theorem witness_kummer_sharp_examples :
    (motzkinDPMod 2 4 2 1 == 0 &&
     motzkinDPMod 4 12 2 1 == 0 &&
     motzkinDPMod 8 28 2 1 == 0 &&
     motzkinDPMod 3 14 3 1 == 0 &&
     motzkinDPMod 5 6 5 1 == 0) = true := by rfl

#print axioms pow_ge_succ
#print axioms zero_borrow_kummer_bound
#print axioms odd_sq_mod8
#print axioms cubic_cancellation_mod8
#print axioms duality_square_mod8
#print axioms mod8_tetrachotomy_typeI
#print axioms mod8_tetrachotomy_typeII
#print axioms mod2_parity_law
#print axioms cartier_degree_closure
#print axioms witness_p3_all6_nonavoiding
#print axioms witness_kummer_sharp_examples

end OV83
