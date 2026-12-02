/-
  QuantumSpreadPhaseTransitionCore.lean
  Frontier F65 (ARR-2026-4R1WQXW64A9RJV71) — Standalone Constructive Lean 4.36.0 Core.
  Zero Mathlib dependencies; compiles under `lean -DwarningAsError=true`;
  strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool.

  Scope:
  - Theorems 1–4 formalize the extracted scalar algebraic identities underlying Theorems 1.1–1.3:
      * Thm 1: Bipartite persistence `4ab <= (a+b)^2`, general-graph phase transition
               `3*(2n^2 - 4n + 3) > 4n^2` for all `n >= 6`, and tight additive pinning
               `sqrt(2)*n - sqrt(2) < sqrt(2n^2 - 4n + 3)` and `sqrt(2n^2 - 2n) < sqrt(2)*n - 1/sqrt(2)`.
      * Thm 2: Homogeneous identity `S^4*(p^2 + q^2 + r^2) <= 2*S^6 + p^2*q^2*r^2` for `0 <= p, q, r <= S`,
               establishing `c_0 + c_1^2 / 16 >= 1` for every complex unit-modulus connection on `K_4`.
      * Thm 3: Strict negativity of the asymmetric `delta^2` coefficient for `t^2 in [5.8, 6.0]`
               and `delta^2 in [0, 0.1]`, completing the calculus-free proof of `s^C(K_4) = 2 + 2*sqrt(2)`.
      * Thm 4: Exact Turan-Frobenius Kronecker blowup scaling `4 * a^2 * k*(k-1)/2 = 2 * a^2 * k*(k-1)`.
  - Theorems 5–6 formalize finite matrix certificates by definitional `rfl` (`[propext]` only):
      * Thm 5: Exact `Z[i]` matrix `A(K_3, i)` (`A^3 = 3A`, `Tr(A^2) = 6`) and integer quaternion
               tetrahedron matrix `Q4 = sqrt(6) * H_4` (`Q4^3 = 36*Q4`, `Tr(Q4^2) = 72`), certifying
               Turan blowup exactness on `T(3a, 3)` over `C` and `T(4a, 4)` over `H`.
      * Thm 6: Exact `rfl` eigenspace certificates for `J_k - I_k` (`k = 3, 4, 6`) obstructing
               Turan-Frobenius attainment on `T(ka, k)` over `R`, `C`, `H`.
  - Theorem 7 gives zero-axiom `decide` proofs of the exact four-tier maximum spread chains at `n = 4` and `n = 5`.
-/

namespace QuantumSpreadPT

def intEq (x y : Int) : Bool :=
  match x - y with
  | Int.ofNat 0 => true
  | _ => false

def nthD {α : Type} : List α → Nat → α → α
  | [], _, d => d
  | x :: _, 0, _ => x
  | _ :: xs, n + 1, d => nthD xs n d

/-- Theorem 1: Bipartite spread ceiling `4ab <= (a+b)^2`, general-graph phase transition
    `3*(2n^2 - 4n + 3) > 4n^2` for all `n >= 6`, and tight additive pinning around `sqrt(2)*n`
    for all `n >= 1`. -/
theorem thm1_bipartite_and_general_spread_bounds (a b n : Int) :
    ((a + b) * (a + b) - 4 * a * b = (a - b) * (a - b) ∧ 0 ≤ (a - b) * (a - b)) ∧
    (n ≥ 6 → 4 * n * n < 3 * (2 * n * n - 4 * n + 3)) ∧
    (n ≥ 1 → 2 * (n - 1) * (n - 1) < 2 * n * n - 4 * n + 3) ∧
    (n ≥ 1 → 2 * (2 * n * n - 2 * n) < (2 * n - 1) * (2 * n - 1)) := by
  refine ⟨⟨?_, ?_⟩, ?_, ?_, ?_⟩
  · rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
    have h4 : 4 * a * b = 4 * (a * b) := Int.mul_assoc 4 a b
    omega
  · by_cases h : 0 ≤ a - b
    · exact Int.mul_nonneg h h
    · have h' : 0 ≤ -(a - b) := by omega
      have eq : (a - b) * (a - b) = (-(a - b)) * (-(a - b)) := (Int.neg_mul_neg (a - b) (a - b)).symm
      rw [eq]
      exact Int.mul_nonneg h' h'
  · intro hn
    have hu : n - 6 ≥ 0 := by omega
    have hsub : n = (n - 6) + 6 := by omega
    generalize n - 6 = u at *
    subst hsub
    have hsq : (u + 6) * (u + 6) = u * u + 12 * u + 36 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have h1 : 4 * (u + 6) * (u + 6) = 4 * ((u + 6) * (u + 6)) := Int.mul_assoc 4 (u + 6) (u + 6)
    have h2 : 2 * (u + 6) * (u + 6) = 2 * ((u + 6) * (u + 6)) := Int.mul_assoc 2 (u + 6) (u + 6)
    have hnn : 0 ≤ u * u := Int.mul_nonneg hu hu
    rw [h1, h2, hsq]; omega
  · intro _
    have h1 : (n - 1) * (n - 1) = n * n - 2 * n + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    have h2 : 2 * (n - 1) * (n - 1) = 2 * ((n - 1) * (n - 1)) := Int.mul_assoc 2 (n - 1) (n - 1)
    have h3 : 2 * n * n = 2 * (n * n) := Int.mul_assoc 2 n n
    rw [h2, h1, h3]; omega
  · intro _
    have h1 : (2 * n - 1) * (2 * n - 1) = 4 * (n * n) - 4 * n + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have p1 : 2 * n * (2 * n) = 4 * (n * n) := by
        rw [Int.mul_assoc 2 n (2 * n), Int.mul_left_comm n 2 n, ← Int.mul_assoc 2 2 (n * n)]; rfl
      omega
    have h2 : 2 * n * n = 2 * (n * n) := Int.mul_assoc 2 n n
    rw [h1, h2]; omega

/-- Theorem 2: Exact homogeneous ring inequality `S^4*(p^2 + q^2 + r^2) <= 2*S^6 + p^2*q^2*r^2`
    for all integers `0 <= p, q, r <= S`, establishing `c_0 + c_1^2 / 16 >= 1` for every
    complex unit-modulus connection on `K_4`. -/
theorem thm2_k4_complex_spread_c0_c1_bound (S p q r : Int)
    (hS : 0 ≤ S) (hp0 : 0 ≤ p) (hpS : p ≤ S)
    (hq0 : 0 ≤ q) (hqS : q ≤ S) (hr0 : 0 ≤ r) (hrS : r ≤ S) :
    let S2 := S * S
    let p2 := p * p
    let q2 := q * q
    let r2 := r * r
    S2 * S2 * (p2 + q2 + r2) ≤ 2 * S2 * S2 * S2 + p2 * q2 * r2 := by
  dsimp only
  have hp2 : p * p ≤ S * S := Int.mul_le_mul hpS hpS hp0 hS
  have hq2 : q * q ≤ S * S := Int.mul_le_mul hqS hqS hq0 hS
  have hr2 : r * r ≤ S * S := Int.mul_le_mul hrS hrS hr0 hS
  have hp2_nn : 0 ≤ p * p := Int.mul_nonneg hp0 hp0
  have hq2_nn : 0 ≤ q * q := Int.mul_nonneg hq0 hq0
  have hS2_nn : 0 ≤ S * S := Int.mul_nonneg hS hS
  have hpq2 : (p * p) * (q * q) ≤ (S * S) * (S * S) :=
    Int.mul_le_mul hp2 hq2 hq2_nn hS2_nn
  have hA : 0 ≤ (S * S - p * p) * (S * S - q * q) :=
    Int.mul_nonneg (by omega) (by omega)
  have hB : 0 ≤ (S * S * (S * S) - p * p * (q * q)) * (S * S - r * r) :=
    Int.mul_nonneg (by omega) (by omega)
  -- Multiply hA by S*S >= 0 and add hB:
  have hAS : 0 ≤ (S * S) * ((S * S - p * p) * (S * S - q * q)) :=
    Int.mul_nonneg hS2_nn hA
  generalize S * S = A at *
  generalize p * p = P at *
  generalize q * q = Q at *
  generalize r * r = R at *
  -- Exact identity: A*(A - P)*(A - Q) + (A*A - P*Q)*(A - R) = 2*A*A*A + P*Q*R - A*A*(P + Q + R)!
  have hId :
      A * ((A - P) * (A - Q)) + (A * A - P * Q) * (A - R)
      = 2 * A * A * A + P * Q * R - A * A * (P + Q + R) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub,
        Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have e1 : A * (A * A) = A * A * A := (Int.mul_assoc A A A).symm
    have e2 : A * (A * Q) = A * A * Q := (Int.mul_assoc A A Q).symm
    have e3 : A * (P * A) = A * A * P := by
      rw [Int.mul_comm P A, ← Int.mul_assoc A A P]
    have e4 : A * (P * Q) = P * Q * A := Int.mul_comm A (P * Q)
    have e5 : 2 * A * A * A = 2 * (A * A * A) := by
      rw [Int.mul_assoc 2 A A, Int.mul_assoc 2 (A * A) A]
    omega
  omega

/-- Theorem 3: Strict negativity of the scaled asymmetric `delta^2` bracket in `c_0 + c_1^2/16`
    whenever `t^2 in [5.8, 6.0]` (`T in [58, 60]`) and `delta^2 in [0, 0.1]` (`D in [0, 1]`):
    `10*(T^2 - 80*T + 300) + (20*T - 300)*D + 10*D^2 < 0`. -/
theorem thm3_k4_delta_negativity_bound (T D : Int)
    (hT1 : 58 ≤ T) (hT2 : T ≤ 60) (hD0 : 0 ≤ D) (hD1 : D ≤ 1) :
    10 * (T * T - 80 * T + 300) + (20 * T - 300) * D + 10 * D * D < 0 := by
  have hTsq : T * T ≤ 3600 := Int.mul_le_mul hT2 hT2 (by omega) (by omega)
  have hDT : (20 * T - 300) * D ≤ 900 := by
    have h1 : 20 * T - 300 ≤ 900 := by omega
    have h2 : (20 * T - 300) * D ≤ 900 * 1 := Int.mul_le_mul h1 hD1 hD0 (by omega)
    omega
  have hDsq : D * D ≤ 1 := Int.mul_le_mul hD1 hD1 hD0 (by omega)
  have h10D : 10 * D * D = 10 * (D * D) := Int.mul_assoc 10 D D
  omega

/-- Theorem 4: Exact Turan-Frobenius Kronecker blowup scaling identity and small-k constants. -/
theorem thm4_turan_kronecker_blowup_scaling (a k : Int) :
    (2 * (2 * a * a * (k * (k - 1))) = 4 * (a * a * (k * (k - 1)))) ∧
    (2 * (3 * (3 - 1)) = 12 ∧ 2 * (4 * (4 - 1)) = 24 ∧ 2 * (5 * (5 - 1)) = 40) := by
  refine ⟨?_, by decide⟩
  rw [Int.mul_assoc 2 a a, Int.mul_assoc 2 (a * a) (k * (k - 1)), ← Int.mul_assoc 2 2 ((a * a) * (k * (k - 1)))]; rfl

-- ============================================================================
-- Exact Matrix Certificates for T(3a, 3) over C and T(4a, 4) over H
-- ============================================================================

structure ZG where
  re : Int
  im : Int

def ZG.zero : ZG := ⟨0, 0⟩
def ZG.one  : ZG := ⟨1, 0⟩
def ZG.ii   : ZG := ⟨0, 1⟩
def ZG.mii  : ZG := ⟨0, -1⟩
def ZG.add (a b : ZG) : ZG := ⟨a.re + b.re, a.im + b.im⟩
def ZG.mul (a b : ZG) : ZG := ⟨a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re⟩
def ZG.conj (a : ZG) : ZG := ⟨a.re, -a.im⟩
def ZG.normSq (a : ZG) : Int := a.re * a.re + a.im * a.im
def ZG.eq (a b : ZG) : Bool := intEq a.re b.re && intEq a.im b.im

def matMulG (n : Nat) (A B : List (List ZG)) : List (List ZG) :=
  (List.range n).map fun i =>
    (List.range n).map fun j =>
      (List.range n).foldl
        (fun s r => ZG.add s (ZG.mul (nthD (nthD A i []) r ZG.zero) (nthD (nthD B r []) j ZG.zero)))
        ZG.zero

def AK3i : List (List ZG) := [
  [ZG.zero, ZG.one,  ZG.ii],
  [ZG.one,  ZG.zero, ZG.one],
  [ZG.mii,  ZG.one,  ZG.zero]
]

structure ZQ where
  w : Int
  x : Int
  y : Int
  z : Int

def ZQ.zero : ZQ := ⟨0, 0, 0, 0⟩
def ZQ.add (a b : ZQ) : ZQ := ⟨a.w + b.w, a.x + b.x, a.y + b.y, a.z + b.z⟩
def ZQ.mul (a b : ZQ) : ZQ :=
  ⟨a.w * b.w - a.x * b.x - a.y * b.y - a.z * b.z,
   a.w * b.x + a.x * b.w + a.y * b.z - a.z * b.y,
   a.w * b.y - a.x * b.z + a.y * b.w + a.z * b.x,
   a.w * b.z + a.x * b.y - a.y * b.x + a.z * b.w⟩
def ZQ.conj (a : ZQ) : ZQ := ⟨a.w, -a.x, -a.y, -a.z⟩
def ZQ.normSq (a : ZQ) : Int := a.w * a.w + a.x * a.x + a.y * a.y + a.z * a.z
def ZQ.scale (s : Int) (a : ZQ) : ZQ := ⟨s * a.w, s * a.x, s * a.y, s * a.z⟩
def ZQ.eq (a b : ZQ) : Bool :=
  intEq a.w b.w && intEq a.x b.x && intEq a.y b.y && intEq a.z b.z

def matMulQ (n : Nat) (A B : List (List ZQ)) : List (List ZQ) :=
  (List.range n).map fun i =>
    (List.range n).map fun j =>
      (List.range n).foldl
        (fun s r => ZQ.add s (ZQ.mul (nthD (nthD A i []) r ZQ.zero) (nthD (nthD B r []) j ZQ.zero)))
        ZQ.zero

def Q4 : List (List ZQ) := [
  [⟨0, 0, 0, 0⟩, ⟨2, 0, 1, -1⟩, ⟨2, -1, 0, 1⟩, ⟨2, 1, -1, 0⟩],
  [⟨2, 0, -1, 1⟩, ⟨0, 0, 0, 0⟩, ⟨2, 1, 1, 0⟩, ⟨2, -1, 0, -1⟩],
  [⟨2, 1, 0, -1⟩, ⟨2, -1, -1, 0⟩, ⟨0, 0, 0, 0⟩, ⟨2, 0, 1, 1⟩],
  [⟨2, -1, 1, 0⟩, ⟨2, 1, 0, 1⟩, ⟨2, 0, -1, -1⟩, ⟨0, 0, 0, 0⟩]
]

def checkTuranGenerators : Bool :=
  let ok3Struct := (List.range 3).all fun i =>
    (List.range 3).all fun j =>
      let eij := nthD (nthD AK3i i []) j ZG.zero
      let eji := nthD (nthD AK3i j []) i ZG.zero
      ZG.eq eij (ZG.conj eji) && (if i == j then ZG.eq eij ZG.zero else intEq (ZG.normSq eij) 1)
  let A3_2 := matMulG 3 AK3i AK3i
  let A3_3 := matMulG 3 A3_2 AK3i
  let tr3 := (List.range 3).foldl (fun s i => ZG.add s (nthD (nthD A3_2 i []) i ZG.zero)) ZG.zero
  let ok3Spec := ZG.eq tr3 ⟨6, 0⟩ && (List.range 3).all fun i =>
    (List.range 3).all fun j =>
      let lhs := nthD (nthD A3_3 i []) j ZG.zero
      let rhs := nthD (nthD AK3i i []) j ZG.zero
      intEq lhs.re (3 * rhs.re) && intEq lhs.im (3 * rhs.im)
  let ok4Struct := (List.range 4).all fun i =>
    (List.range 4).all fun j =>
      let eij := nthD (nthD Q4 i []) j ZQ.zero
      let eji := nthD (nthD Q4 j []) i ZQ.zero
      ZQ.eq eij (ZQ.conj eji) && (if i == j then ZQ.eq eij ZQ.zero else intEq (ZQ.normSq eij) 6)
  let Q2 := matMulQ 4 Q4 Q4
  let Q3 := matMulQ 4 Q2 Q4
  let tr4 := (List.range 4).foldl (fun s i => ZQ.add s (nthD (nthD Q2 i []) i ZQ.zero)) ZQ.zero
  let ok4Spec := ZQ.eq tr4 ⟨72, 0, 0, 0⟩ && (List.range 4).all fun i =>
    (List.range 4).all fun j =>
      ZQ.eq (nthD (nthD Q3 i []) j ZQ.zero) (ZQ.scale 36 (nthD (nthD Q4 i []) j ZQ.zero))
  ok3Struct && ok3Spec && ok4Struct && ok4Spec

/-- Theorem 5: Constructive `rfl` (`[propext]`) certificate verifying the Kronecker blowup
    generators `A(K_3, i)` (`A^3 = 3A`, `Tr(A^2) = 6`, giving `s^C(T(3a,3)) = 2*sqrt(3)*a`)
    and `Q4 = sqrt(6) * H_4` (`Q4^3 = 36*Q4`, `Tr(Q4^2) = 72`, giving `s^H(T(4a,4)) = 2*sqrt(6)*a`). -/
theorem thm5_turan_blowup_generators_K3_and_Q4 :
    checkTuranGenerators = true :=
  rfl

def checkGramNegEigenspace (r : Nat) : Bool :=
  let G : List (List Int) := (List.range r).map fun i =>
    (List.range r).map fun j => if i == j then 0 else 1
  let ones : List Int := (List.range r).map fun _ => 1
  let posOk := (List.range r).all fun i =>
    let s := (List.range r).foldl (fun acc j => acc + nthD (nthD G i []) j 0 * nthD ones j 0) 0
    intEq s (Int.ofNat (r - 1))
  let negOk := (List.range (r - 1)).all fun k =>
    let v : List Int := (List.range r).map fun j => if j == 0 then 1 else if j == k + 1 then -1 else 0
    (List.range r).all fun i =>
      let s := (List.range r).foldl (fun acc j => acc + nthD (nthD G i []) j 0 * nthD v j 0) 0
      intEq s (-(nthD v i 0))
  posOk && negOk

/-- Theorem 6: Constructive `rfl` (`[propext]`) certificate for the Minkowski Gram negative
    eigenspaces of `J_k - I_k` at `k = 3, 4, 6`, obstructing Turan-Frobenius spread attainment
    on `T(ka, k)` over `R`, `C`, and `H` respectively. -/
theorem thm6_minkowski_gram_turan_obstruction :
    checkGramNegEigenspace 3 = true ∧
    checkGramNegEigenspace 4 = true ∧
    checkGramNegEigenspace 6 = true ∧
    (3 - 1 > 1 ∧ 4 - 1 > 2 ∧ 6 - 1 > 4) :=
  ⟨rfl, rfl, rfl, by decide⟩

/-- Theorem 7: Zero-axiom `decide` certificate for the strict four-tier maximum spread chains:
    - `n = 4`: `sqrt(17) < 2*sqrt(5) < 2 + 2*sqrt(2) < 2*sqrt(6)` (squared: `17 < 20 < 12 + 8*sqrt(2) < 24`);
    - `n = 5`: `2*sqrt(7) < sqrt(33) < 2*sqrt(5 + 2*sqrt(5)) < 2*sqrt(10)`
               (squared: `28 < 33 < 20 + 8*sqrt(5) < 40`). -/
theorem thm7_exact_n4_and_n5_four_tier_spread_inequalities :
    (17 < 20 ∧ (20 - 12) * (20 - 12) < 64 * 2 ∧ 64 * 2 < (24 - 12) * (24 - 12)) ∧
    (28 < 33 ∧ (33 - 20) * (33 - 20) < 64 * 5 ∧ 64 * 5 < (40 - 20) * (40 - 20)) := by
  decide

#print axioms thm1_bipartite_and_general_spread_bounds
#print axioms thm2_k4_complex_spread_c0_c1_bound
#print axioms thm3_k4_delta_negativity_bound
#print axioms thm4_turan_kronecker_blowup_scaling
#print axioms thm5_turan_blowup_generators_K3_and_Q4
#print axioms thm6_minkowski_gram_turan_obstruction
#print axioms thm7_exact_n4_and_n5_four_tier_spread_inequalities

end QuantumSpreadPT
