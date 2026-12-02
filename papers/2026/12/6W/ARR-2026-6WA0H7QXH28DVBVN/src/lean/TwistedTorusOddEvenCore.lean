/-
  TwistedTorusOddEvenCore.lean
  Standalone Mathlib-free Lean 4.36.0 formalization for Frontier F91 (ARR-2026-6WA0H7QXH28DVBVN):
  Odd-Stride Even-Ring Twisted Tori T(2p + 1, 2r).

  Strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool,
  compiled with -DwarningAsError=true.
-/

namespace TwistedTorusOddEven

/-- Perron eigenvalue of D(T(2p + 1, 2r)). -/
def lam0 (p r : Int) : Int :=
  r * (2 * p * p + 2 * p * r + 2 * p + r) - p

/-- Natural-number Perron eigenvalue of D(T(2p + 1, 2r)). -/
def lam0Nat (p r : Nat) : Nat :=
  r * (2 * p * p + 2 * p * r + 2 * p + r) - p

/-- Unified Chebyshev-Pell linear recurrence X_{s+2} = (6p + 4) X_{s+1} - p^2 X_s. -/
def chebSeq (p x1 : Int) : Nat -> Int
  | 0 => 1
  | 1 => x1
  | s + 2 => (6 * p + 4) * chebSeq p x1 (s + 1) - p * p * chebSeq p x1 s

/-- Even-r Chebyshev-Pell sequence A_s(p): A_0 = 1, A_1 = 3p + 2. -/
def chebA (p : Int) (s : Nat) : Int := chebSeq p (3 * p + 2) s

/-- Odd-r Chebyshev-Pell sequence B_s(p): B_0 = 1, B_1 = 7p + 4. -/
def chebB (p : Int) (s : Nat) : Int := chebSeq p (7 * p + 4) s

/-- Theorem 1a: Exact polynomial identity 4*lam0 + (2r - 2) = (2p + 1) * (2r*(2p + 1 + 2r) - 2). -/
theorem thm1_lam0_mod_q_identity (p r : Int) :
    4 * lam0 p r + (2 * r - 2) =
      (2 * p + 1) * (2 * r * (2 * p + 1 + 2 * r) - 2) := by
  unfold lam0
  have hL : 4 * (r * (2 * p * p + 2 * p * r + 2 * p + r) - p) + (2 * r - 2) =
      8 * (p * (p * r)) + 8 * (p * (r * r)) + 8 * (p * r) + 4 * (r * r) - 4 * p + 2 * r - 2 := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_add, Int.mul_add,
        Int.mul_add, Int.mul_add, Int.mul_add]
    have h1 : 4 * (r * (2 * p * p)) = 8 * (p * (p * r)) := by
      calc 4 * (r * (2 * p * p)) = 4 * (2 * (p * (p * r))) := by
            congr 1
            rw [Int.mul_assoc 2 p p, Int.mul_comm r, Int.mul_assoc 2, Int.mul_comm (p * p) r,
                ← Int.mul_assoc r p p, Int.mul_comm r p, Int.mul_assoc p r p, Int.mul_comm r p]
        _ = 8 * (p * (p * r)) := by rw [← Int.mul_assoc]; rfl
    have h2 : 4 * (r * (2 * p * r)) = 8 * (p * (r * r)) := by
      calc 4 * (r * (2 * p * r)) = 4 * (2 * (p * (r * r))) := by
            congr 1
            rw [Int.mul_assoc 2 p r, Int.mul_comm r (2 * (p * r)), Int.mul_assoc 2,
                Int.mul_assoc p r r]
        _ = 8 * (p * (r * r)) := by rw [← Int.mul_assoc]; rfl
    have h3 : 4 * (r * (2 * p)) = 8 * (p * r) := by
      calc 4 * (r * (2 * p)) = 4 * (2 * (p * r)) := by
            congr 1; rw [Int.mul_comm r (2 * p), Int.mul_assoc 2 p r]
        _ = 8 * (p * r) := by rw [← Int.mul_assoc]; rfl
    rw [h1, h2, h3]
    omega
  have hR : (2 * p + 1) * (2 * r * (2 * p + 1 + 2 * r) - 2) =
      8 * (p * (p * r)) + 8 * (p * (r * r)) + 8 * (p * r) + 4 * (r * r) - 4 * p + 2 * r - 2 := by
    have hinner : 2 * r * (2 * p + 1 + 2 * r) - 2 =
        4 * (p * r) + 4 * (r * r) + 2 * r - 2 := by
      rw [Int.mul_add, Int.mul_add]
      have a1 : 2 * r * (2 * p) = 4 * (p * r) := by
        calc 2 * r * (2 * p) = 2 * (2 * (p * r)) := by
              rw [Int.mul_assoc 2 r (2 * p), Int.mul_comm r (2 * p), Int.mul_assoc 2 p r]
          _ = 4 * (p * r) := by rw [← Int.mul_assoc]; rfl
      have a2 : 2 * r * (2 * r) = 4 * (r * r) := by
        calc 2 * r * (2 * r) = 2 * (2 * (r * r)) := by
              rw [Int.mul_assoc 2 r (2 * r), Int.mul_comm r (2 * r), Int.mul_assoc 2 r r]
          _ = 4 * (r * r) := by rw [← Int.mul_assoc]; rfl
      have a3 : 2 * r * 1 = 2 * r := Int.mul_one _
      rw [a1, a2, a3]
      omega
    rw [hinner, Int.add_mul, Int.one_mul, Int.mul_sub, Int.mul_add, Int.mul_add]
    have b1 : 2 * p * (4 * (p * r)) = 8 * (p * (p * r)) := by
      calc 2 * p * (4 * (p * r)) = 2 * (4 * (p * (p * r))) := by
            rw [Int.mul_assoc 2 p, Int.mul_comm p (4 * (p * r)), Int.mul_assoc 4, Int.mul_comm (p * r) p]
        _ = 8 * (p * (p * r)) := by rw [← Int.mul_assoc]; rfl
    have b2 : 2 * p * (4 * (r * r)) = 8 * (p * (r * r)) := by
      calc 2 * p * (4 * (r * r)) = 2 * (4 * (p * (r * r))) := by
            rw [Int.mul_assoc 2 p, Int.mul_comm p (4 * (r * r)), Int.mul_assoc 4, Int.mul_comm (r * r) p]
        _ = 8 * (p * (r * r)) := by rw [← Int.mul_assoc]; rfl
    have b3 : 2 * p * (2 * r) = 4 * (p * r) := by
      calc 2 * p * (2 * r) = 2 * (2 * (p * r)) := by
            rw [Int.mul_assoc 2 p, Int.mul_comm p (2 * r), Int.mul_assoc 2 r p, Int.mul_comm r p]
        _ = 4 * (p * r) := by rw [← Int.mul_assoc]; rfl
    have b4 : 2 * p * 2 = 4 * p := by omega
    rw [b1, b2, b3, b4]
    omega
  rw [hL, hR]

/-- Theorem 1b: If g divides 2p + 1 and g divides 2r - 2, then g divides 4*lam0(p, r). -/
theorem thm1_g_divides_four_lam0 (p r g : Int)
    (hq : g ∣ (2 * p + 1)) (hm : g ∣ (2 * r - 2)) :
    g ∣ (4 * lam0 p r) := by
  rcases hq with ⟨kq, hkq⟩
  rcases hm with ⟨km, hkm⟩
  refine ⟨kq * (2 * r * (2 * p + 1 + 2 * r) - 2) - km, ?_⟩
  have hid := thm1_lam0_mod_q_identity p r
  have h1 : 4 * lam0 p r = (2 * p + 1) * (2 * r * (2 * p + 1 + 2 * r) - 2) - (2 * r - 2) := by
    omega
  rw [h1, hkq, hkm, Int.mul_assoc g kq, ← Int.mul_sub]

/-- Helper cast from Nat to Int for lam0Nat when r >= 1. -/
theorem thm1_lam0Nat_eq (p r : Nat) (hr : r ≥ 1) :
    (lam0Nat p r : Int) = lam0 (p : Int) (r : Int) := by
  unfold lam0Nat lam0
  have hge : p ≤ r * (2 * p * p + 2 * p * r + 2 * p + r) := by
    have h1 : 1 * (2 * p * p + 2 * p * r + 2 * p + r) ≤
        r * (2 * p * p + 2 * p * r + 2 * p + r) :=
      Nat.mul_le_mul_right _ hr
    omega
  rw [Int.ofNat_sub hge]
  push_cast
  rfl

/-- Theorem 1c: Universal divisibility g = gcd(2p + 1, 2r - 2) | lam0(p, r) for all r >= 1. -/
theorem thm1_gcd_divides_lam0Nat (p r : Nat) (hr : r ≥ 1) :
    let g := Nat.gcd (2 * p + 1) (2 * (r - 1))
    g ∣ lam0Nat p r := by
  intro g
  have hg_dvd_q : g ∣ (2 * p + 1) := Nat.gcd_dvd_left _ _
  have hg_dvd_m : g ∣ (2 * (r - 1)) := Nat.gcd_dvd_right _ _
  have hg_odd : Nat.Coprime g 2 := by
    have hq_odd : Nat.Coprime (2 * p + 1) 2 := by
      rw [Nat.Coprime, Nat.gcd_comm, Nat.gcd_rec]
      have hmod : (2 * p + 1) % 2 = 1 := by omega
      rw [hmod]
      rfl
    exact hq_odd.coprime_dvd_left hg_dvd_q
  have hg_cop4 : Nat.Coprime g 4 := by
    have h4 : (4 : Nat) = 2 * 2 := rfl
    rw [h4]
    exact hg_odd.mul_right hg_odd
  have h4_dvd_int : (g : Int) ∣ (4 * lam0 (p : Int) (r : Int)) := by
    apply thm1_g_divides_four_lam0 (p : Int) (r : Int) (g : Int)
    · exact Int.ofNat_dvd.mpr hg_dvd_q
    · have hint : ((2 * (r - 1) : Nat) : Int) = 2 * (r : Int) - 2 := by omega
      rw [← hint]
      exact Int.ofNat_dvd.mpr hg_dvd_m
  have h4_dvd_nat : g ∣ (4 * lam0Nat p r) := by
    rw [← Int.ofNat_dvd]
    have hcast : ((4 * lam0Nat p r : Nat) : Int) = 4 * lam0 (p : Int) (r : Int) := by
      rw [Int.natCast_mul, thm1_lam0Nat_eq p r hr]
      rfl
    rw [hcast]
    exact h4_dvd_int
  exact hg_cop4.dvd_of_dvd_mul_left h4_dvd_nat

/-- Theorem 2a: Universal modular invariance 2^s * chebSeq p x1 s ≡ 1 (mod 2p + 1)
    whenever (2p + 1) | (2 * x1 - 1). -/
theorem thm2_pow2_chebSeq_mod_q (p x1 : Int) (hx1_base : (2 * p + 1) ∣ (2 * x1 - 1)) :
    ∀ s : Nat, (2 * p + 1) ∣ ((2 : Int) ^ s * chebSeq p x1 s - 1) := by
  intro s
  induction s using Nat.strongRecOn with
  | ind n ih =>
    match n with
    | 0 =>
      refine ⟨0, by simp [chebSeq]⟩
    | 1 =>
      simpa [chebSeq] using hx1_base
    | k + 2 =>
      rcases ih (k + 1) (by omega) with ⟨c1, hc1⟩
      rcases ih k (by omega) with ⟨c0, hc0⟩
      let q : Int := 2 * p + 1
      have hx1 : (2 : Int) ^ (k + 1) * chebSeq p x1 (k + 1) = q * c1 + 1 := by
        change (2 : Int) ^ (k + 1) * chebSeq p x1 (k + 1) - 1 = q * c1 at hc1
        omega
      have hx0 : (2 : Int) ^ k * chebSeq p x1 k = q * c0 + 1 := by
        change (2 : Int) ^ k * chebSeq p x1 k - 1 = q * c0 at hc0
        omega
      have hstep :
          (2 : Int) ^ (k + 2) * chebSeq p x1 (k + 2) =
          (6 * q + 2) * ((2 : Int) ^ (k + 1) * chebSeq p x1 (k + 1)) -
          (q - 1) * (q - 1) * ((2 : Int) ^ k * chebSeq p x1 k) := by
        simp only [chebSeq, q]
        have hp2 : (2 : Int) ^ (k + 2) = 2 * (2 : Int) ^ (k + 1) := by
          rw [Int.pow_succ, Int.mul_comm]
        have hp1 : (2 : Int) ^ (k + 1) = 2 * (2 : Int) ^ k := by
          rw [Int.pow_succ, Int.mul_comm]
        rw [hp2, Int.mul_sub]
        congr 1
        · have h6 : 2 * (6 * p + 4) = 6 * (2 * p + 1) + 2 := by omega
          rw [← h6]
          calc
            2 * (2 : Int) ^ (k + 1) * ((6 * p + 4) * chebSeq p x1 (k + 1))
                = 2 * ((6 * p + 4) * ((2 : Int) ^ (k + 1) * chebSeq p x1 (k + 1))) := by
                  rw [Int.mul_assoc 2, ← Int.mul_assoc ((2 : Int) ^ (k + 1)),
                      Int.mul_comm ((2 : Int) ^ (k + 1)) (6 * p + 4), Int.mul_assoc (6 * p + 4)]
            _ = (2 * (6 * p + 4)) * ((2 : Int) ^ (k + 1) * chebSeq p x1 (k + 1)) := by
                  rw [← Int.mul_assoc]
        · have h2p : 2 * p + 1 - 1 = 2 * p := by omega
          rw [h2p, hp1]
          have h4p : (2 * p) * (2 * p) = 4 * (p * p) := by
            calc (2 * p) * (2 * p) = 2 * (2 * (p * p)) := by
                  rw [Int.mul_assoc 2 p (2 * p), Int.mul_comm p (2 * p), Int.mul_assoc 2 p p]
              _ = 4 * (p * p) := by rw [← Int.mul_assoc]; rfl
          rw [h4p]
          have h4pow : 2 * (2 * (2 : Int) ^ k) = 4 * (2 : Int) ^ k := by
            rw [← Int.mul_assoc]; rfl
          rw [h4pow]
          calc
            4 * (2 : Int) ^ k * (p * p * chebSeq p x1 k)
                = 4 * ((p * p) * ((2 : Int) ^ k * chebSeq p x1 k)) := by
                  rw [Int.mul_assoc 4, ← Int.mul_assoc ((2 : Int) ^ k),
                      Int.mul_comm ((2 : Int) ^ k) (p * p), Int.mul_assoc (p * p)]
            _ = 4 * (p * p) * ((2 : Int) ^ k * chebSeq p x1 k) := by
                  rw [← Int.mul_assoc]
      have he1 : (6 * q + 2) * (q * c1 + 1) = q * (6 * (q * c1 + 1) + 2 * c1) + 2 := by
        rw [Int.add_mul, Int.mul_add 2, Int.mul_add q]
        have t1 : 6 * q * (q * c1 + 1) = q * (6 * (q * c1 + 1)) := by
          rw [Int.mul_comm 6 q, Int.mul_assoc q 6]
        have t2 : 2 * (q * c1) = q * (2 * c1) := by
          rw [← Int.mul_assoc 2 q c1, Int.mul_comm 2 q, Int.mul_assoc q 2 c1]
        rw [t1, t2]
        omega
      have he2 : (q - 1) * (q - 1) * (q * c0 + 1) = q * ((q - 2) * (q * c0 + 1) + c0) + 1 := by
        have hsq : (q - 1) * (q - 1) = q * (q - 2) + 1 := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub]
          omega
        rw [hsq, Int.add_mul, Int.one_mul, Int.mul_assoc q (q - 2), Int.mul_add q]
        omega
      refine ⟨6 * (q * c1 + 1) + 2 * c1 - ((q - 2) * (q * c0 + 1) + c0), ?_⟩
      change (2 : Int) ^ (k + 2) * chebSeq p x1 (k + 2) - 1 =
        q * (6 * (q * c1 + 1) + 2 * c1 - ((q - 2) * (q * c0 + 1) + c0))
      rw [hstep, hx1, hx0, he1, he2, Int.mul_sub]
      omega

/-- Theorem 2b: Every common divisor of (2p + 1) and A_s(p) divides 1 (hence gcd = 1). -/
theorem thm2_chebA_coprime_q (p d : Int) (s : Nat)
    (hq : d ∣ (2 * p + 1)) (ha : d ∣ chebA p s) : d ∣ 1 := by
  have hbase : (2 * p + 1) ∣ (2 * (3 * p + 2) - 1) := ⟨3, by omega⟩
  have h1 : d ∣ ((2 : Int) ^ s * chebA p s - 1) :=
    Int.dvd_trans hq (thm2_pow2_chebSeq_mod_q p (3 * p + 2) hbase s)
  have h2 : d ∣ ((2 : Int) ^ s * chebA p s) := Int.dvd_mul_of_dvd_right ha
  have h3 : d ∣ (((2 : Int) ^ s * chebA p s) - ((2 : Int) ^ s * chebA p s - 1)) :=
    Int.dvd_sub h2 h1
  have h4 : ((2 : Int) ^ s * chebA p s) - ((2 : Int) ^ s * chebA p s - 1) = 1 := by omega
  rw [h4] at h3
  exact h3

/-- Theorem 2c: Every common divisor of (2p + 1) and B_s(p) divides 1 (hence gcd = 1). -/
theorem thm2_chebB_coprime_q (p d : Int) (s : Nat)
    (hq : d ∣ (2 * p + 1)) (hb : d ∣ chebB p s) : d ∣ 1 := by
  have hbase : (2 * p + 1) ∣ (2 * (7 * p + 4) - 1) := ⟨7, by omega⟩
  have h1 : d ∣ ((2 : Int) ^ s * chebB p s - 1) :=
    Int.dvd_trans hq (thm2_pow2_chebSeq_mod_q p (7 * p + 4) hbase s)
  have h2 : d ∣ ((2 : Int) ^ s * chebB p s) := Int.dvd_mul_of_dvd_right hb
  have h3 : d ∣ (((2 : Int) ^ s * chebB p s) - ((2 : Int) ^ s * chebB p s - 1)) :=
    Int.dvd_sub h2 h1
  have h4 : ((2 : Int) ^ s * chebB p s) - ((2 : Int) ^ s * chebB p s - 1) = 1 := by omega
  rw [h4] at h3
  exact h3

/-- Theorem 3a: Exact Schur-coupling identity for lam0(p, r). -/
theorem thm3_lam0_schur_identity (p r : Int) :
    lam0 p r = 2 * r * (p + 1) * (p + r) - (p + 1) - (r * r - 1) := by
  unfold lam0
  have h1 : 2 * r * (p + 1) * (p + r) =
      r * (2 * p * p + 2 * p * r + 2 * p + r) + r * r := by
    have ha : 2 * r * (p + 1) * (p + r) = r * (2 * ((p + 1) * (p + r))) := by
      rw [Int.mul_comm 2 r, Int.mul_assoc r 2 (p + 1), Int.mul_assoc r (2 * (p + 1)),
          Int.mul_assoc 2 (p + 1) (p + r)]
    have hb : 2 * ((p + 1) * (p + r)) = (2 * p * p + 2 * p * r + 2 * p + r) + r := by
      rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add,
          Int.mul_assoc 2 p p, Int.mul_assoc 2 p r]
      omega
    rw [ha, hb, Int.mul_add]
  rw [h1]
  omega

/-- Theorem 3b: Exact Schur-coupling identity for 2 * (1^T Y a) on odd r = 2s + 1. -/
theorem thm3_coupling_identity (p r : Int) :
    2 * (r * p * p + r * (r + 1) * p) + (r * r + 1) =
      2 * r * (p + 1) * (p + r) - (r * r - 1) := by
  have h1 : 2 * r * (p + 1) * (p + r) =
      2 * (r * p * p + r * (r + 1) * p) + 2 * (r * r) := by
    have ha : 2 * r * (p + 1) * (p + r) = 2 * (r * ((p + 1) * (p + r))) := by
      rw [Int.mul_assoc 2 r (p + 1), Int.mul_assoc 2 (r * (p + 1)), Int.mul_assoc r (p + 1)]
    have hb : (p + 1) * (p + r) = p * p + (r + 1) * p + r := by
      rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.add_mul, Int.one_mul]
      have hc : p * r = r * p := Int.mul_comm p r
      omega
    rw [ha, hb, Int.mul_add, Int.mul_add, Int.mul_add,
        ← Int.mul_assoc r p p, ← Int.mul_assoc r (r + 1) p]
  rw [h1]
  omega

/-- Gauss's Lemma half-interval count mu(a, q) for odd q = 2p + 1. -/
def gaussMu (a q : Nat) : Nat :=
  let p := (q - 1) / 2
  (List.range p).foldl (fun acc i =>
    let u := i + 1
    if (u * a) % q > p then acc + 1 else acc) 0

/-- Theorem 4: Exact finite witness certificates (0 axioms, pure decide). -/
theorem thm4_finite_witnesses :
    lam0 1 4 = 63 ∧
    chebA 1 2 = 49 ∧
    chebB 1 2 = 109 ∧
    lam0 2 6 = 250 ∧
    chebA 2 3 = 1952 ∧
    lam0 4 10 = 1296 ∧
    gaussMu 3 9 = 1 ∧
    gaussMu 6 9 = 2 ∧
    gaussMu 4 5 = 2 ∧
    (1 + 2 * 4 * 3 + 2 * gaussMu 3 9 = 27) ∧
    (1 + 2 * 4 * 6 + 2 * gaussMu 6 9 = 53) ∧
    (1 + 2 * 2 * 4 + 2 * gaussMu 4 5 = 21) := by
  decide

end TwistedTorusOddEven

#print axioms TwistedTorusOddEven.thm1_lam0_mod_q_identity
#print axioms TwistedTorusOddEven.thm1_g_divides_four_lam0
#print axioms TwistedTorusOddEven.thm1_gcd_divides_lam0Nat
#print axioms TwistedTorusOddEven.thm2_pow2_chebSeq_mod_q
#print axioms TwistedTorusOddEven.thm2_chebA_coprime_q
#print axioms TwistedTorusOddEven.thm2_chebB_coprime_q
#print axioms TwistedTorusOddEven.thm3_lam0_schur_identity
#print axioms TwistedTorusOddEven.thm3_coupling_identity
#print axioms TwistedTorusOddEven.thm4_finite_witnesses
