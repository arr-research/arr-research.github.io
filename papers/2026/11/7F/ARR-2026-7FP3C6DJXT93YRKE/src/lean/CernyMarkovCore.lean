/-
  CernyMarkovCore.lean — Standalone Lean 4.36.0 Algebraic Core for Frontier F7
  "Exact Harmonic Potentials, Palindromic Invariance, and Bias Phase Transitions
   for Stochastic Synchronization of Cyclic Defect-1 and Ratchet Automata"
  Author: Lluis Eriksson (editor@airr.science), AIRR.SCIENCE.
  Zero Mathlib, zero sorry, zero grind, zero custom axioms, -DwarningAsError=true.
-/

namespace CernyMarkovCore

-- ============================================================================
-- Section 1: Exact Cleared-Denominator Integer Definitions
-- ============================================================================

/-- 6 * C(k, 3) = k * (k - 1) * (k - 2) over Int. -/
def binom3x6 (k : Int) : Int :=
  k * (k - 1) * (k - 2)

/-- 2 * C(k, 2) = k * (k - 1) over Int. -/
def binom2x2 (k : Int) : Int :=
  k * (k - 1)

/-- 6 * Q^2 * [p^2 * q * T_full(C_n; p/Q)] with Q = p + q:
    6 * (C(n,3)*Q^2 + C(n-1,2)*p*Q + (n-1)*p^2). -/
def cernyFullNum6 (n p Q : Int) : Int :=
  binom3x6 n * Q * Q + 3 * binom2x2 (n - 1) * p * Q + 6 * (n - 1) * p * p

/-- 6 * Q^2 * psi(rL, rR; p/Q) with Q = p + q and g = rL + rR + 1:
    6 * [C(g,3)*Q^2 + (C(g,2) - rR)*p*Q + rR*p^2]. -/
def cernyWrapPsi6 (rL rR p Q : Int) : Int :=
  let g := rL + rR + 1
  binom3x6 g * Q * Q + 3 * (binom2x2 g - 2 * rR) * p * Q + 6 * rR * p * p

/-- 6 * Q^3 * P_{n, d}(p/Q) with Q = p + q and m = n - 1 - d:
    6 * [C(m+1,3)*Q^3 + ((m(m-1) + d(m^2+1))/2)*p*Q^2
         + ((m(d^2+2d+2) - d)/2)*p^2*Q + C(d+2,3)*p^3]. -/
def masterPoly6 (m d p Q : Int) : Int :=
  binom3x6 (m + 1) * Q * Q * Q
  + 3 * (m * (m - 1) + d * (m * m + 1)) * p * Q * Q
  + 3 * (m * (d * d + 2 * d + 2) - d) * p * p * Q
  + binom3x6 (d + 2) * p * p * p

/-- 2 * Q^2 * Q_{m, d}(p/Q) where P_{n,d} - P_{n,d+1} = (Q - p) * Q_{m,d}:
    2 * [C(m,2)*Q^2 + (m(d+2) - (m+d+4)/2)*p*Q + C(d+2,2)*p^2]. -/
def monotoneQuot2 (m d p Q : Int) : Int :=
  binom2x2 m * Q * Q + (2 * m * (d + 2) - (m + d + 4)) * p * Q + binom2x2 (d + 2) * p * p

-- ============================================================================
-- Private Helper Lemmas (Elementary Ring & Binomial Identities)
-- ============================================================================

private theorem binom3_pascal (g : Int) :
    binom3x6 (g + 1) - binom3x6 g = 3 * binom2x2 g := by
  dsimp only [binom3x6, binom2x2]
  have h1 : g + 1 - 1 = g := by omega
  have h2 : g + 1 - 2 = g - 1 := by omega
  rw [h1, h2]
  have h3 : (g + 1) * g * (g - 1) = (g + 1) * (g * (g - 1)) := Int.mul_assoc _ _ _
  have h4 : g * (g - 1) * (g - 2) = (g - 2) * (g * (g - 1)) := Int.mul_comm _ _
  rw [h3, h4, ← Int.sub_mul]
  have h5 : g + 1 - (g - 2) = 3 := by omega
  rw [h5]

private theorem binom2_pascal (g : Int) :
    binom2x2 (g + 1) - binom2x2 g = 2 * g := by
  dsimp only [binom2x2]
  have h1 : g + 1 - 1 = g := by omega
  rw [h1]
  have h2 : (g + 1) * g - g * (g - 1) = g * (g + 1) - g * (g - 1) := by
    rw [Int.mul_comm (g + 1) g]
  rw [h2, ← Int.mul_sub]
  have h3 : g + 1 - (g - 1) = 2 := by omega
  rw [h3, Int.mul_comm]

private theorem mul_nonneg_of_nonneg {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b :=
  Int.mul_nonneg ha hb

-- ============================================================================
-- Section 2: Exact Harmonic Potential Poisson Identities for Cerny C_n (Thm 1)
-- ============================================================================

/-- Theorem 1 (Case 1): When n-1 is not in S (rR >= 1), b fixes S while a shifts
    (rL, rR) -> (rL + 1, rR - 1). Cleared Poisson drop p*(Psi(a(S)) - Psi(S)) = 6*p^2*q. -/
theorem cerny_potential_case1_poisson (rL rR p q : Int) :
    let Q := p + q
    p * (cernyWrapPsi6 (rL + 1) (rR - 1) p Q - cernyWrapPsi6 rL rR p Q)
    = 6 * p * p * q := by
  dsimp only [cernyWrapPsi6]
  have hg : rL + 1 + (rR - 1) + 1 = rL + rR + 1 := by omega
  rw [hg]
  generalize binom3x6 (rL + rR + 1) * (p + q) * (p + q) = A
  generalize binom2x2 (rL + rR + 1) = B
  have e : (A + 3 * (B - 2 * (rR - 1)) * p * (p + q) + 6 * (rR - 1) * p * p)
           - (A + 3 * (B - 2 * rR) * p * (p + q) + 6 * rR * p * p)
           = 6 * p * q := by
    have s1 : B - 2 * (rR - 1) = (B - 2 * rR) + 2 := by omega
    rw [s1]
    have s2 : 3 * (B - 2 * rR + 2) * p * (p + q) - 3 * (B - 2 * rR) * p * (p + q)
        = 6 * p * (p + q) := by
      rw [← Int.sub_mul, ← Int.sub_mul]
      have : 3 * (B - 2 * rR + 2) - 3 * (B - 2 * rR) = 6 := by omega
      rw [this]
    have s3 : 6 * (rR - 1) * p * p - 6 * rR * p * p = -(6 * p * p) := by
      rw [← Int.sub_mul, ← Int.sub_mul]
      have : 6 * (rR - 1) - 6 * rR = -6 := by omega
      rw [this, Int.neg_mul, Int.neg_mul]
    have s4 : 6 * p * (p + q) + -(6 * p * p) = 6 * p * q := by
      rw [Int.mul_add]; omega
    omega
  rw [e]
  calc p * (6 * p * q) = (p * (6 * p)) * q := (Int.mul_assoc _ _ _).symm
    _ = (6 * p * p) * q := by
        have : p * (6 * p) = 6 * p * p := by
          rw [Int.mul_comm p (6 * p), Int.mul_assoc]
        rw [this]

/-- Theorem 2 (Case 2): When n-1 in S, 0 not in S (rR = 0, g0 = rL + 1 >= 2, last internal gap gl >= 1).
    Under a: internal gap sum changes by +(C(g0+1,3) - C(gl+1,3)), wrap gap becomes (0, gl-1).
    Under b: internal gap sum changes by +(C(g0,3) - C(gl+1,3)), wrap gap becomes (0, gl).
    The weighted drift p*Delta_a + q*Delta_b equals 6*p^2*q identically! -/
theorem cerny_potential_case2_poisson (g0 gl p q : Int) :
    let Q := p + q
    let deltaA := (binom3x6 (g0 + 1) - binom3x6 (gl + 1)) * Q * Q
                  + cernyWrapPsi6 0 (gl - 1) p Q - cernyWrapPsi6 (g0 - 1) 0 p Q
    let deltaB := (binom3x6 g0 - binom3x6 (gl + 1)) * Q * Q
                  + cernyWrapPsi6 0 gl p Q - cernyWrapPsi6 (g0 - 1) 0 p Q
    p * deltaA + q * deltaB = 6 * p * p * q := by
  dsimp only [cernyWrapPsi6]
  have h1 : 0 + (gl - 1) + 1 = gl := by omega
  have h2 : g0 - 1 + 0 + 1 = g0 := by omega
  have h3 : 0 + gl + 1 = gl + 1 := by omega
  rw [h1, h2, h3]
  have hp1 := binom3_pascal g0
  have hp2 := binom3_pascal gl
  have hp3 := binom2_pascal gl
  -- Simplify deltaA in terms of binom2x2 g0, binom2x2 gl, gl, p, q
  have hda : (binom3x6 (g0 + 1) - binom3x6 (gl + 1)) * (p + q) * (p + q)
      + (binom3x6 gl * (p + q) * (p + q) + 3 * (binom2x2 gl - 2 * (gl - 1)) * p * (p + q) + 6 * (gl - 1) * p * p)
      - (binom3x6 g0 * (p + q) * (p + q) + 3 * (binom2x2 g0 - 2 * 0) * p * (p + q) + 6 * 0 * p * p)
      = 3 * (binom2x2 g0 - binom2x2 gl) * q * (p + q) - 6 * (gl - 1) * p * q := by
    have step1 : (binom3x6 (g0 + 1) - binom3x6 (gl + 1)) * (p + q) * (p + q)
        + binom3x6 gl * (p + q) * (p + q) - binom3x6 g0 * (p + q) * (p + q)
        = (3 * binom2x2 g0 - 3 * binom2x2 gl) * (p + q) * (p + q) := by
      have c0 : binom3x6 (g0 + 1) - binom3x6 (gl + 1) + binom3x6 gl - binom3x6 g0
          = 3 * binom2x2 g0 - 3 * binom2x2 gl := by omega
      calc (binom3x6 (g0 + 1) - binom3x6 (gl + 1)) * (p + q) * (p + q)
           + binom3x6 gl * (p + q) * (p + q) - binom3x6 g0 * (p + q) * (p + q)
          = (binom3x6 (g0 + 1) - binom3x6 (gl + 1) + binom3x6 gl - binom3x6 g0) * (p + q) * (p + q) := by
            simp only [Int.add_mul, Int.sub_mul]
        _ = (3 * binom2x2 g0 - 3 * binom2x2 gl) * (p + q) * (p + q) := by rw [c0]
    have z0 : 6 * 0 * p * p = 0 := by simp
    have z1 : binom2x2 g0 - 2 * 0 = binom2x2 g0 := by omega
    rw [z0, z1]
    -- Use step1 and collect terms cleanly
    have eA : (3 * binom2x2 g0 - 3 * binom2x2 gl) * (p + q) * (p + q)
        + 3 * (binom2x2 gl - 2 * (gl - 1)) * p * (p + q)
        - 3 * binom2x2 g0 * p * (p + q)
        + 6 * (gl - 1) * p * p
        = 3 * (binom2x2 g0 - binom2x2 gl) * q * (p + q) - 6 * (gl - 1) * p * q := by
      generalize binom2x2 g0 = B0
      generalize binom2x2 gl = Bl
      have t1 : (3 * B0 - 3 * Bl) * (p + q) * (p + q)
          + 3 * (Bl - 2 * (gl - 1)) * p * (p + q) - 3 * B0 * p * (p + q)
          = (3 * (B0 - Bl) * q - 6 * (gl - 1) * p) * (p + q) := by
        calc (3 * B0 - 3 * Bl) * (p + q) * (p + q)
             + 3 * (Bl - 2 * (gl - 1)) * p * (p + q) - 3 * B0 * p * (p + q)
            = ((3 * B0 - 3 * Bl) * (p + q) + 3 * (Bl - 2 * (gl - 1)) * p - 3 * B0 * p) * (p + q) := by
              simp only [Int.add_mul, Int.sub_mul]
          _ = (3 * (B0 - Bl) * q - 6 * (gl - 1) * p) * (p + q) := by
              have inner : (3 * B0 - 3 * Bl) * (p + q) + 3 * (Bl - 2 * (gl - 1)) * p - 3 * B0 * p
                  = 3 * (B0 - Bl) * q - 6 * (gl - 1) * p := by
                have a1 : 3 * (Bl - 2 * (gl - 1)) * p = 3 * Bl * p - 6 * (gl - 1) * p := by
                  rw [Int.mul_sub, Int.sub_mul]
                  have : 3 * (2 * (gl - 1)) = 6 * (gl - 1) := by
                    rw [← Int.mul_assoc]; rfl
                  rw [this]
                rw [a1]
                simp only [Int.mul_add, Int.mul_sub, Int.sub_mul]
                omega
              rw [inner]
      rw [t1]
      simp only [Int.sub_mul, Int.mul_add]
      omega
    omega
  -- Simplify deltaB similarly
  have hdb : (binom3x6 g0 - binom3x6 (gl + 1)) * (p + q) * (p + q)
      + (binom3x6 (gl + 1) * (p + q) * (p + q) + 3 * (binom2x2 (gl + 1) - 2 * gl) * p * (p + q) + 6 * gl * p * p)
      - (binom3x6 g0 * (p + q) * (p + q) + 3 * (binom2x2 g0 - 2 * 0) * p * (p + q) + 6 * 0 * p * p)
      = 3 * (binom2x2 gl - binom2x2 g0) * p * (p + q) + 6 * gl * p * p := by
    have z0 : 6 * 0 * p * p = 0 := by simp
    have z1 : binom2x2 g0 - 2 * 0 = binom2x2 g0 := by omega
    have z2 : binom2x2 (gl + 1) - 2 * gl = binom2x2 gl := by omega
    rw [z0, z1, z2]
    have c0 : (binom3x6 g0 - binom3x6 (gl + 1)) * (p + q) * (p + q)
        + binom3x6 (gl + 1) * (p + q) * (p + q) - binom3x6 g0 * (p + q) * (p + q) = 0 := by
      simp only [Int.sub_mul]; omega
    have c1 : 3 * binom2x2 gl * p * (p + q) - 3 * binom2x2 g0 * p * (p + q)
        = 3 * (binom2x2 gl - binom2x2 g0) * p * (p + q) := by
      simp only [Int.sub_mul, Int.mul_sub]
    omega
  rw [hda, hdb]
  generalize binom2x2 g0 = B0
  generalize binom2x2 gl = Bl
  have m1 : p * (3 * (B0 - Bl) * q * (p + q) - 6 * (gl - 1) * p * q)
      = 3 * (B0 - Bl) * p * q * (p + q) - 6 * (gl - 1) * p * p * q := by
    rw [Int.mul_sub]
    have r1 : p * (3 * (B0 - Bl) * q * (p + q)) = 3 * (B0 - Bl) * p * q * (p + q) := by
      calc p * (3 * (B0 - Bl) * q * (p + q))
          = (p * (3 * (B0 - Bl) * q)) * (p + q) := (Int.mul_assoc _ _ _).symm
        _ = ((3 * (B0 - Bl)) * p * q) * (p + q) := by
            have : p * (3 * (B0 - Bl) * q) = 3 * (B0 - Bl) * p * q := by
              rw [← Int.mul_assoc, Int.mul_comm p (3 * (B0 - Bl))]
            rw [this]
    have r2 : p * (6 * (gl - 1) * p * q) = 6 * (gl - 1) * p * p * q := by
      calc p * (6 * (gl - 1) * p * q)
          = (p * (6 * (gl - 1) * p)) * q := (Int.mul_assoc _ _ _).symm
        _ = (6 * (gl - 1) * p * p) * q := by
            have : p * (6 * (gl - 1) * p) = 6 * (gl - 1) * p * p := by
              rw [Int.mul_comm p (6 * (gl - 1) * p)]
            rw [this]
    rw [r1, r2]
  have m2 : q * (3 * (Bl - B0) * p * (p + q) + 6 * gl * p * p)
      = -(3 * (B0 - Bl) * p * q * (p + q)) + 6 * gl * p * p * q := by
    rw [Int.mul_add]
    have r1 : q * (3 * (Bl - B0) * p * (p + q)) = -(3 * (B0 - Bl) * p * q * (p + q)) := by
      have s0 : Bl - B0 = -(B0 - Bl) := by omega
      rw [s0]
      simp only [Int.mul_neg, Int.neg_mul]
      apply congrArg Neg.neg
      calc q * (3 * (B0 - Bl) * p * (p + q))
          = (q * (3 * (B0 - Bl) * p)) * (p + q) := (Int.mul_assoc _ _ _).symm
        _ = (3 * (B0 - Bl) * p * q) * (p + q) := by
            rw [Int.mul_comm q (3 * (B0 - Bl) * p)]
    have r2 : q * (6 * gl * p * p) = 6 * gl * p * p * q := Int.mul_comm _ _
    rw [r1, r2]
  rw [m1, m2]
  have m3 : 6 * gl * p * p * q - 6 * (gl - 1) * p * p * q = 6 * p * p * q := by
    calc 6 * gl * p * p * q - 6 * (gl - 1) * p * p * q
        = (6 * gl - 6 * (gl - 1)) * p * p * q := by
          simp only [Int.sub_mul]
      _ = 6 * p * p * q := by
          have : 6 * gl - 6 * (gl - 1) = 6 := by omega
          rw [this]
  omega

/-- Theorem 3 (Case 3): Merger step when n-1 in S and 0 in S (rL = rR = 0, g0 = 1).
    Specializes Case 2 to g0 = 1 (since C(2,3)=C(1,3)=C(1,2)=0, covering both |S| >= 3
    and |S| = 2 merging to singleton {0}). -/
theorem cerny_potential_case3_poisson (gl p q : Int) :
    let Q := p + q
    let deltaA := (-binom3x6 (gl + 1)) * Q * Q + cernyWrapPsi6 0 (gl - 1) p Q
    let deltaB := (-binom3x6 (gl + 1)) * Q * Q + cernyWrapPsi6 0 gl p Q
    p * deltaA + q * deltaB = 6 * p * p * q := by
  have h := cerny_potential_case2_poisson 1 gl p q
  have b1 : binom3x6 1 = 0 := rfl
  have b2 : binom3x6 (1 + 1) = 0 := rfl
  have p0 : cernyWrapPsi6 (1 - 1) 0 p (p + q) = 0 := by
    dsimp only [cernyWrapPsi6, binom3x6, binom2x2]; simp
  simpa only [b1, b2, p0, Int.zero_sub, Int.sub_zero] using h

/-- Theorem 4: Singleton boundary condition Phi({0}; p) = 0 identically.
    At S = {0}, rL = 0, rR = n - 1, wrap gap g = n, and cernyWrapPsi6 equals cernyFullNum6. -/
theorem cerny_singleton_boundary_zero (n p Q : Int) :
    cernyWrapPsi6 0 (n - 1) p Q = cernyFullNum6 n p Q := by
  dsimp only [cernyWrapPsi6, cernyFullNum6, binom2x2]
  have h1 : 0 + (n - 1) + 1 = n := by omega
  have h2 : n * (n - 1) - 2 * (n - 1) = (n - 1) * (n - 1 - 1) := by
    calc n * (n - 1) - 2 * (n - 1)
        = (n - 2) * (n - 1) := (Int.sub_mul n 2 (n - 1)).symm
      _ = (n - 1) * (n - 2) := Int.mul_comm _ _
      _ = (n - 1) * (n - 1 - 1) := by
          have : n - 2 = n - 1 - 1 := by omega
          rw [this]
  rw [h1, h2]

/-- Theorem 5: Exact cubic factorization of Cerny synchronization time at p = 1/2 (p = 1, Q = 2):
    3 * T_n(1/2) = 2 * (n - 1) * (n + 1) * (2 * n - 3), cleared as cernyFullNum6 n 1 2. -/
theorem cerny_uniform_cubic_factorization (n : Int) :
    cernyFullNum6 n 1 2 = (n - 1) * (n + 1) * (2 * n - 3) * 2 := by
  dsimp only [cernyFullNum6, binom3x6, binom2x2]
  have h1 : n * (n - 1) * (n - 2) * 2 * 2 = (n - 1) * (4 * n * (n - 2)) := by
    calc n * (n - 1) * (n - 2) * 2 * 2
        = (n - 1) * n * (n - 2) * 4 := by
          rw [Int.mul_comm n (n - 1), Int.mul_assoc ((n - 1) * n * (n - 2)) 2 2]; rfl
      _ = (n - 1) * (n * (n - 2) * 4) := by
          rw [Int.mul_assoc (n - 1) n (n - 2), Int.mul_assoc (n - 1) (n * (n - 2)) 4]
      _ = (n - 1) * (4 * n * (n - 2)) := by
          apply congrArg (fun x => (n - 1) * x)
          rw [Int.mul_comm (n * (n - 2)) 4, ← Int.mul_assoc]
  have h2 : 3 * ((n - 1) * (n - 1 - 1)) * 1 * 2 = (n - 1) * (6 * (n - 2)) := by
    have : n - 1 - 1 = n - 2 := by omega
    rw [this, Int.mul_one, Int.mul_comm _ 2, ← Int.mul_assoc]
    have h23 : (2 : Int) * 3 = 6 := rfl
    rw [h23, ← Int.mul_assoc, Int.mul_comm 6 (n - 1), Int.mul_assoc]
  have h3 : 6 * (n - 1) * 1 * 1 = (n - 1) * 6 := by
    rw [Int.mul_one, Int.mul_one, Int.mul_comm]
  rw [h1, h2, h3, ← Int.mul_add, ← Int.mul_add]
  have h4 : (n - 1) * (n + 1) * (2 * n - 3) * 2 = (n - 1) * ((n + 1) * (2 * n - 3) * 2) := by
    rw [Int.mul_assoc (n - 1) (n + 1) (2 * n - 3), Int.mul_assoc (n - 1) ((n + 1) * (2 * n - 3)) 2]
  rw [h4]
  apply congrArg (fun x => (n - 1) * x)
  have r1 : 4 * n * (n - 2) = 4 * (n * n) - 8 * n := by
    rw [Int.mul_sub, Int.mul_assoc]
    have : 4 * n * 2 = 8 * n := by rw [Int.mul_comm (4 * n) 2, ← Int.mul_assoc]; rfl
    rw [this]
  have r2 : (n + 1) * (2 * n - 3) * 2 = 4 * (n * n) - 2 * n - 6 := by
    have a0 : (n + 1) * (2 * n - 3) = 2 * (n * n) - n - 3 := by
      simp only [Int.add_mul, Int.mul_sub, Int.one_mul]
      have : n * (2 * n) = 2 * (n * n) := by rw [← Int.mul_assoc, Int.mul_comm n 2, Int.mul_assoc]
      omega
    rw [a0, Int.sub_mul, Int.sub_mul]
    have a1 : 2 * (n * n) * 2 = 4 * (n * n) := by
      rw [Int.mul_comm (2 * (n * n)) 2, ← Int.mul_assoc]; rfl
    omega
  rw [r1, r2]
  omega

-- ============================================================================
-- Section 3: Adjacent-Swap Invariance & Universal Master Formula for C_{n, d}
-- ============================================================================

/-- Theorem 6: Core 4-term polynomial identity driving adjacent-swap invariance of S_sum
    for arbitrary cyclic defect-1 automata C_{n, d} (homogenized with Q = p + q). -/
theorem adjacent_swap_invariance_identity (U V p q : Int) :
    let Q := p + q
    (U - p) * (V + p) * Q + p * (U + q) * V
    = U * V * Q + p * (U - p) * (V + Q) := by
  dsimp only
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
  -- Normalize every product to canonical left-associated order with variables sorted (U, V, p, q)
  have e1 : U * p * q = p * (U * q) := by
    rw [Int.mul_comm U p, Int.mul_assoc]
  have e2 : p * U * V = U * V * p := by
    rw [Int.mul_comm p U, Int.mul_assoc, Int.mul_comm p V, ← Int.mul_assoc]
  have e3 : p * q * V = V * p * q := by
    rw [Int.mul_comm (p * q) V, ← Int.mul_assoc]
  have e4 : p * U * p = U * p * p := by
    rw [Int.mul_comm p U]
  have e5 : p * U * q = U * p * q := by
    rw [Int.mul_comm p U]
  have e6 : p * p * V = V * p * p := by
    rw [Int.mul_comm (p * p) V, ← Int.mul_assoc]
  have e7 : p * V * p = V * p * p := by
    rw [Int.mul_comm p V]
  have e8 : p * V * q = V * p * q := by
    rw [Int.mul_comm p V]
  have e9 : p * p * p = p * p * p := rfl
  rw [e2, e3, e4, e5, e6, e7, e8]
  omega

/-- Theorem 7: Specialization of adjacent_swap_invariance_identity directly to the
    exact weighted flux terms W(r) * Delta_r at adjacent indices x and x+1! -/
theorem palindromic_flux_swap_invariance (n m x k p q : Int) :
    let Q := p + q
    let term := fun (r ar Mr : Int) =>
      if ar = 1 then
        (p * (n - r) + q * (m - 1 - Mr)) * (p * (r + 1) + q * (1 + Mr)) * Q
      else
        p * (p * (n - r) + q * (m - Mr)) * (p * (r + 1) + q * (1 + Mr))
    term x 0 k + term (x + 1) 1 k = term x 1 k + term (x + 1) 0 (k + 1) := by
  dsimp only
  simp only [ite_true, show (0 : Int) ≠ 1 by omega, ite_false]
  have h1 : p * (n - (x + 1)) + q * (m - 1 - k) = (p * (n - x) + q * (m - 1 - k)) - p := by
    have : n - (x + 1) = (n - x) - 1 := by omega
    rw [this, Int.mul_sub, Int.mul_one]; omega
  have h2 : p * (n - x) + q * (m - k) = (p * (n - x) + q * (m - 1 - k)) + q := by
    have : m - k = (m - 1 - k) + 1 := by omega
    rw [this, Int.mul_add, Int.mul_one]; omega
  have h3 : p * (x + 1 + 1) + q * (1 + k) = (p * (x + 1) + q * (1 + k)) + p := by
    rw [Int.mul_add, Int.mul_one]; omega
  have h4 : p * (x + 1 + 1) + q * (1 + (k + 1)) = (p * (x + 1) + q * (1 + k)) + (p + q) := by
    have a1 : 1 + (k + 1) = (1 + k) + 1 := by omega
    rw [a1, Int.mul_add p (x + 1) 1, Int.mul_one p, Int.mul_add q (1 + k) 1, Int.mul_one q]
    omega
  have h5 : p * (n - (x + 1)) + q * (m - (k + 1)) = (p * (n - x) + q * (m - 1 - k)) - p := by
    have a1 : n - (x + 1) = (n - x) - 1 := by omega
    have a2 : m - (k + 1) = m - 1 - k := by omega
    rw [a1, a2, Int.mul_sub, Int.mul_one]; omega
  rw [h1, h2, h3, h4, h5]
  have hswap := adjacent_swap_invariance_identity
      (p * (n - x) + q * (m - 1 - k))
      (p * (x + 1) + q * (1 + k)) p q
  dsimp only at hswap
  omega

/-- Theorem 8: Master formula specializes at d = 0 (m = n - 1) identically to Cerny's
    three-term binomial polynomial Q * cernyFullNum6 n p Q! -/
theorem master_formula_cerny_specialization (n p Q : Int) :
    masterPoly6 (n - 1) 0 p Q = Q * cernyFullNum6 n p Q := by
  dsimp only [masterPoly6, cernyFullNum6, binom3x6, binom2x2]
  have h1 : n - 1 + 1 = n := by omega
  have h2 : ((0 : Int) + 2) * (0 + 2 - 1) * (0 + 2 - 2) = 0 := rfl
  have h3 : (0 : Int) * ((n - 1) * (n - 1) + 1) = 0 := Int.zero_mul _
  have h4 : (0 : Int) * 0 + 2 * 0 + 2 = 2 := rfl
  rw [h1, h2, h3, h4]
  simp only [Int.zero_mul, Int.add_zero, Int.sub_zero, Int.mul_add]
  have t1 : Q * (n * (n - 1) * (n - 2) * Q * Q) = n * (n - 1) * (n - 2) * Q * Q * Q := by
    rw [Int.mul_comm Q]
  have t2 : Q * (3 * ((n - 1) * (n - 1 - 1)) * p * Q) = 3 * ((n - 1) * (n - 1 - 1)) * p * Q * Q := by
    rw [Int.mul_comm Q]
  have t3 : Q * (6 * (n - 1) * p * p) = 3 * ((n - 1) * 2) * p * p * Q := by
    rw [Int.mul_comm Q]
    have : 3 * ((n - 1) * 2) = 6 * (n - 1) := by
      rw [Int.mul_comm (n - 1) 2, ← Int.mul_assoc]; rfl
    rw [this]
  rw [t1, t2, t3]

/-- Theorem 9: Reverse-jump pole collapse at d = n - 2 (m = 1):
    the Q^3 constant term vanishes identically, and masterPoly6 1 (n-2) p Q
    factors cleanly with an overall factor of p! -/
theorem master_formula_reverse_pole_collapse (n p Q : Int) :
    masterPoly6 1 (n - 2) p Q
    = p * (6 * (n - 2) * Q * Q + 3 * (binom2x2 (n - 1) + 2) * p * Q + binom3x6 n * p * p) := by
  dsimp only [masterPoly6, binom3x6, binom2x2]
  have h0 : ((1 : Int) + 1) * (1 + 1 - 1) * (1 + 1 - 2) = 0 := rfl
  have h1 : (1 : Int) * (1 - 1) + (n - 2) * (1 * 1 + 1) = 2 * (n - 2) := by omega
  have h2 : n - 2 + 2 = n := by omega
  have h3 : (1 : Int) * ((n - 2) * (n - 2) + 2 * (n - 2) + 2) - (n - 2)
      = (n - 1) * (n - 1 - 1) + 2 := by
    have a1 : n - 1 - 1 = n - 2 := by omega
    rw [a1]
    have a2 : (n - 1) * (n - 2) = (n - 2) * (n - 2) + (n - 2) := by
      calc (n - 1) * (n - 2) = ((n - 2) + 1) * (n - 2) := by
            have : n - 1 = (n - 2) + 1 := by omega
            rw [this]
        _ = (n - 2) * (n - 2) + (n - 2) := by rw [Int.add_mul, Int.one_mul]
    omega
  rw [h0, h1, h2, h3]
  simp only [Int.zero_mul, Int.zero_add]
  have e1 : 3 * (2 * (n - 2)) * p * Q * Q = p * (6 * (n - 2) * Q * Q) := by
    have : 3 * (2 * (n - 2)) = 6 * (n - 2) := by rw [← Int.mul_assoc]; rfl
    rw [this, Int.mul_comm (6 * (n - 2)) p]
    simp only [Int.mul_assoc]
  have e2 : 3 * ((n - 1) * (n - 1 - 1) + 2) * p * p * Q
      = p * (3 * ((n - 1) * (n - 1 - 1) + 2) * p * Q) := by
    generalize 3 * ((n - 1) * (n - 1 - 1) + 2) = A
    calc A * p * p * Q = (p * (A * p)) * Q := by rw [Int.mul_comm (A * p) p]
      _ = p * (A * p * Q) := Int.mul_assoc p (A * p) Q
  have e3 : n * (n - 1) * (n - 2) * p * p * p = p * (n * (n - 1) * (n - 2) * p * p) := by
    generalize n * (n - 1) * (n - 2) = B
    calc B * p * p * p = (p * (B * p)) * p := by rw [Int.mul_comm (B * p) p]
      _ = p * (B * p * p) := Int.mul_assoc p (B * p) p
  rw [e1, e2, e3, ← Int.mul_add, ← Int.mul_add]

/-- Theorem 10: Universal rare-defect conjugacy collapse at p = Q = 1:
    for EVERY m and d (with m + d + 1 = n), masterPoly6 m d 1 1 = 6 * C(m + d + 2, 3),
    completely independent of d! -/
theorem master_formula_universal_residue_at_1 (m d : Int) :
    masterPoly6 m d 1 1 = binom3x6 (m + d + 2) := by
  dsimp only [masterPoly6, binom3x6]
  simp only [Int.mul_one]
  have a1 : m + d + 2 - 1 = m + d + 1 := by omega
  have a2 : m + d + 2 - 2 = m + d := by omega
  have a3 : m + 1 - 1 = m := by omega
  have a4 : m + 1 - 2 = m - 1 := by omega
  have a5 : d + 2 - 1 = d + 1 := by omega
  have a6 : d + 2 - 2 = d := by omega
  rw [a1, a2, a3, a4, a5, a6]
  have lhs_exp :
      (m + 1) * m * (m - 1) + 3 * (m * (m - 1) + d * (m * m + 1))
      + 3 * (m * (d * d + 2 * d + 2) - d) + (d + 2) * (d + 1) * d
      = m * m * m + 3 * (m * m * d) + 3 * (m * d * d) + d * d * d
        + 3 * (m * m) + 6 * (m * d) + 3 * (d * d) + 2 * m + 2 * d := by
    have t1 : (m + 1) * m * (m - 1) = m * m * m - m := by
      simp only [Int.add_mul, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
    have t2 : 3 * (m * (m - 1) + d * (m * m + 1)) = 3 * (m * m) - 3 * m + 3 * (m * m * d) + 3 * d := by
      have c0 : d * (m * m) = m * m * d := Int.mul_comm _ _
      simp only [Int.mul_add, Int.mul_sub, Int.mul_one, c0]; omega
    have t3 : 3 * (m * (d * d + 2 * d + 2) - d) = 3 * (m * d * d) + 6 * (m * d) + 6 * m - 3 * d := by
      have c0 : m * (d * d) = m * d * d := (Int.mul_assoc _ _ _).symm
      have c1 : 3 * (m * (2 * d)) = 6 * (m * d) := by
        rw [Int.mul_comm 2 d, ← Int.mul_assoc m d 2, Int.mul_comm (m * d) 2, ← Int.mul_assoc]; rfl
      have c2 : 3 * (m * 2) = 6 * m := by
        rw [Int.mul_comm m 2, ← Int.mul_assoc]; rfl
      simp only [Int.mul_add, Int.mul_sub, c0, c1, c2]
    have t4 : (d + 2) * (d + 1) * d = d * d * d + 3 * (d * d) + 2 * d := by
      simp only [Int.add_mul, Int.mul_add, Int.mul_one]
      have : 2 * d * d = 2 * (d * d) := Int.mul_assoc _ _ _
      omega
    omega
  have rhs_exp :
      (m + d + 2) * (m + d + 1) * (m + d)
      = m * m * m + 3 * (m * m * d) + 3 * (m * d * d) + d * d * d
        + 3 * (m * m) + 6 * (m * d) + 3 * (d * d) + 2 * m + 2 * d := by
    have s0 : (m + d + 2) * (m + d + 1) = (m + d) * (m + d) + 3 * (m + d) + 2 := by
      simp only [Int.add_mul, Int.mul_add, Int.mul_one]; omega
    have s1 : (m + d) * (m + d) = m * m + 2 * (m * d) + d * d := by
      simp only [Int.add_mul, Int.mul_add]
      have : d * m = m * d := Int.mul_comm _ _
      omega
    rw [s0, s1]
    have s2 : (m * m + 2 * (m * d) + d * d) * (m + d)
        = m * m * m + 3 * (m * m * d) + 3 * (m * d * d) + d * d * d := by
      simp only [Int.add_mul, Int.mul_add]
      have e1 : 2 * (m * d) * m = 2 * (m * m * d) := by
        rw [Int.mul_assoc, Int.mul_assoc m d m, Int.mul_comm d m, ← Int.mul_assoc m m d]
      have e2 : d * d * m = m * d * d := by rw [Int.mul_comm (d * d) m, ← Int.mul_assoc]
      have e3 : 2 * (m * d) * d = 2 * (m * d * d) := Int.mul_assoc 2 (m * d) d
      omega
    have s3 : 3 * (m + d) * (m + d) = 3 * (m * m) + 6 * (m * d) + 3 * (d * d) := by
      rw [Int.mul_assoc 3, s1]
      have c1 : 3 * (2 * (m * d)) = 6 * (m * d) := by rw [← Int.mul_assoc]; rfl
      simp only [Int.mul_add, c1]
    simp only [Int.add_mul, s2, s3]
    omega
  rw [lhs_exp, rhs_exp]

/-- Theorem 11: Exact finite-difference factorization in d:
    masterPoly6 m d p Q - masterPoly6 (m - 1) (d + 1) p Q = 3 * (Q - p) * monotoneQuot2 m d p Q!
    The (Q - p) = q factor cancels the denominator (1 - p) of T(C_{n,d}; p)! -/
theorem master_formula_monotone_quotient_identity (m d p Q : Int) :
    masterPoly6 m d p Q - masterPoly6 (m - 1) (d + 1) p Q
    = 3 * (Q - p) * monotoneQuot2 m d p Q := by
  dsimp only [masterPoly6, monotoneQuot2, binom3x6, binom2x2]
  have a1 : m + 1 - 1 = m := by omega
  have a2 : m + 1 - 2 = m - 1 := by omega
  have a3 : m - 1 + 1 = m := by omega
  have a6 : d + 2 - 1 = d + 1 := by omega
  have a7 : d + 2 - 2 = d := by omega
  have a8 : d + 1 + 2 = d + 3 := by omega
  have a9 : d + 3 - 1 = d + 2 := by omega
  have a10 : d + 3 - 2 = d + 1 := by omega
  rw [a1, a2, a3, a6, a7, a8, a9, a10]
  -- Match coefficients of Q^3, p*Q^2, p^2*Q, p^3!
  have kQ3 : (m + 1) * m * (m - 1) - m * (m - 1) * (m - 2) = 3 * (m * (m - 1)) := by
    have := binom3_pascal m
    dsimp only [binom3x6, binom2x2] at this
    have z1 : m + 1 - 1 = m := by omega
    have z2 : m + 1 - 2 = m - 1 := by omega
    rw [z1, z2] at this
    exact this
  have kp3 : (d + 2) * (d + 1) * d - (d + 3) * (d + 2) * (d + 1) = -(3 * ((d + 2) * (d + 1))) := by
    have := binom3_pascal (d + 2)
    dsimp only [binom3x6, binom2x2] at this
    have z1 : d + 2 + 1 = d + 3 := by omega
    have z2 : d + 3 - 1 = d + 2 := by omega
    have z3 : d + 3 - 2 = d + 1 := by omega
    have z4 : d + 2 - 1 = d + 1 := by omega
    have z5 : d + 2 - 2 = d := by omega
    rw [z1, z2, z3, z4, z5] at this
    omega
  have kpQ2 : (m * (m - 1) + d * (m * m + 1)) - ((m - 1) * (m - 1 - 1) + (d + 1) * ((m - 1) * (m - 1) + 1))
      = (2 * m * (d + 2) - (m + d + 4)) - m * (m - 1) := by
    have s1 : m - 1 - 1 = m - 2 := by omega
    rw [s1]
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul]
    have u1 : d * (m * m) = m * m * d := Int.mul_comm _ _
    have u2 : d * m = m * d := Int.mul_comm _ _
    have u3 : 2 * m * d = 2 * (m * d) := Int.mul_assoc _ _ _
    rw [u1, u2, u3]
    omega
  have kp2Q : (m * (d * d + 2 * d + 2) - d) - ((m - 1) * ((d + 1) * (d + 1) + 2 * (d + 1) + 2) - (d + 1))
      = (d + 2) * (d + 1) - (2 * m * (d + 2) - (m + d + 4)) := by
    simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_one, Int.one_mul]
    have u1 : m * (d * d) = m * d * d := (Int.mul_assoc m d d).symm
    have u2 : m * (2 * d) = 2 * (m * d) := by
      rw [← Int.mul_assoc, Int.mul_comm m 2, Int.mul_assoc]
    have u3 : 2 * m * d = 2 * (m * d) := Int.mul_assoc _ _ _
    rw [u1, u2, u3]
    omega
  -- Now recombine both sides by coefficients of Q^3, p*Q^2, p^2*Q, p^3!
  have lhs_eq :
      ((m + 1) * m * (m - 1) * Q * Q * Q
       + 3 * (m * (m - 1) + d * (m * m + 1)) * p * Q * Q
       + 3 * (m * (d * d + 2 * d + 2) - d) * p * p * Q
       + (d + 2) * (d + 1) * d * p * p * p)
      - (m * (m - 1) * (m - 2) * Q * Q * Q
         + 3 * ((m - 1) * (m - 1 - 1) + (d + 1) * ((m - 1) * (m - 1) + 1)) * p * Q * Q
         + 3 * ((m - 1) * ((d + 1) * (d + 1) + 2 * (d + 1) + 2) - (d + 1)) * p * p * Q
         + (d + 3) * (d + 2) * (d + 1) * p * p * p)
      = 3 * (m * (m - 1)) * Q * Q * Q
        + 3 * ((2 * m * (d + 2) - (m + d + 4)) - m * (m - 1)) * p * Q * Q
        + 3 * ((d + 2) * (d + 1) - (2 * m * (d + 2) - (m + d + 4))) * p * p * Q
        + (-(3 * ((d + 2) * (d + 1)))) * p * p * p := by
    rw [← kQ3, ← kpQ2, ← kp2Q, ← kp3]
    simp only [Int.sub_mul, Int.mul_sub]
    omega
  rw [lhs_eq]
  generalize m * (m - 1) = C0
  generalize 2 * m * (d + 2) - (m + d + 4) = C1
  generalize (d + 2) * (d + 1) = C2
  simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.neg_mul]
  have e1 : 3 * Q * (C0 * Q * Q) = 3 * C0 * Q * Q * Q := by
    calc 3 * Q * (C0 * Q * Q) = (3 * Q * C0) * Q * Q := by simp only [Int.mul_assoc]
      _ = 3 * C0 * Q * Q * Q := by
          have : 3 * Q * C0 = 3 * C0 * Q := by rw [Int.mul_assoc, Int.mul_comm Q C0, ← Int.mul_assoc]
          rw [this]
  have e2 : 3 * Q * (C1 * p * Q) = 3 * C1 * p * Q * Q := by
    calc 3 * Q * (C1 * p * Q) = (3 * Q * (C1 * p)) * Q := by simp only [Int.mul_assoc]
      _ = 3 * C1 * p * Q * Q := by
          have : 3 * Q * (C1 * p) = 3 * C1 * p * Q := by
            rw [Int.mul_assoc 3 Q, Int.mul_comm Q (C1 * p), ← Int.mul_assoc, ← Int.mul_assoc]
          rw [this]
  have e3 : 3 * Q * (C2 * p * p) = 3 * C2 * p * p * Q := by
    rw [Int.mul_assoc 3 Q, Int.mul_comm Q (C2 * p * p), ← Int.mul_assoc, ← Int.mul_assoc, ← Int.mul_assoc]
  have e4 : 3 * p * (C0 * Q * Q) = 3 * C0 * p * Q * Q := by
    calc 3 * p * (C0 * Q * Q) = (3 * p * C0) * Q * Q := by simp only [Int.mul_assoc]
      _ = 3 * C0 * p * Q * Q := by
          have : 3 * p * C0 = 3 * C0 * p := by rw [Int.mul_assoc, Int.mul_comm p C0, ← Int.mul_assoc]
          rw [this]
  have e5 : 3 * p * (C1 * p * Q) = 3 * C1 * p * p * Q := by
    calc 3 * p * (C1 * p * Q) = (3 * p * C1 * p) * Q := by simp only [Int.mul_assoc]
      _ = 3 * C1 * p * p * Q := by
          have : 3 * p * C1 = 3 * C1 * p := by rw [Int.mul_assoc, Int.mul_comm p C1, ← Int.mul_assoc]
          rw [this]
  have e6 : 3 * p * (C2 * p * p) = 3 * C2 * p * p * p := by
    calc 3 * p * (C2 * p * p) = (3 * p * C2) * p * p := by simp only [Int.mul_assoc]
      _ = 3 * C2 * p * p * p := by
          have : 3 * p * C2 = 3 * C2 * p := by rw [Int.mul_assoc, Int.mul_comm p C2, ← Int.mul_assoc]
          rw [this]
  rw [e1, e2, e3, e4, e5, e6]
  omega

/-- Theorem 12: Strict positivity of monotoneQuot2 m d p Q for all m >= 2, d >= 0, p > 0, Q > 0,
    certifying strict monotonicity T(C_{n,d}; p) > T(C_{n,d+1}; p) and Cerny extremality! -/
theorem master_formula_monotone_quotient_pos (m d p Q : Int)
    (hm : 2 ≤ m) (hd : 0 ≤ d) (hp : 0 < p) (hQ : 0 < Q) :
    0 < monotoneQuot2 m d p Q := by
  dsimp only [monotoneQuot2, binom2x2]
  have hd1 : d + 2 - 1 = d + 1 := by omega
  rw [hd1]
  have c0 : 2 ≤ m * (m - 1) := by
    have h1 : 1 ≤ m - 1 := by omega
    have h2 : 2 * 1 ≤ m * (m - 1) := Int.mul_le_mul hm h1 (by omega) (by omega)
    omega
  have c1 : 2 ≤ 2 * m * (d + 2) - (m + d + 4) := by
    have h1 : 0 ≤ (m - 2) * (2 * d + 3) := mul_nonneg_of_nonneg (by omega) (by omega)
    have h2 : 2 * m * (d + 2) - (m + d + 4) = (m - 2) * (2 * d + 3) + 3 * d + 2 := by
      simp only [Int.mul_add, Int.sub_mul]
      have : 2 * m * d = m * (2 * d) := by rw [Int.mul_comm 2 m, Int.mul_assoc]
      omega
    omega
  have c2 : 2 ≤ (d + 2) * (d + 1) := by
    have h1 : 2 * 1 ≤ (d + 2) * (d + 1) := Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
    omega
  have t0 : 0 < m * (m - 1) * Q * Q :=
    Int.mul_pos (Int.mul_pos (by omega) hQ) hQ
  have t1 : 0 < (2 * m * (d + 2) - (m + d + 4)) * p * Q :=
    Int.mul_pos (Int.mul_pos (by omega) hp) hQ
  have t2 : 0 < (d + 2) * (d + 1) * p * p :=
    Int.mul_pos (Int.mul_pos (by omega) hp) hp
  omega

-- ============================================================================
-- Section 4: Deterministic Reset Spectrum & Pairwise Coalescence Identities
-- ============================================================================

/-- Theorem 13: Exact deterministic reset threshold word-length identity for C_{n, d}:
    length of b(a^m b)^{n-2} equals 1 + (n-2)(n-d) = (n-1)^2 - d(n-2),
    specializing to (n-1)^2 at d = 0 and 2n - 3 at d = n - 2. -/
theorem deterministic_reset_threshold_identity (n d : Int) :
    1 + (n - 2) * (n - d) = (n - 1) * (n - 1) - d * (n - 2)
    ∧ (n - 1) * (n - 1) - (n - 2) * (n - 2) = 2 * n - 3 := by
  constructor
  · simp only [Int.mul_sub, Int.sub_mul]
    have : (n - 2) * d = d * (n - 2) := Int.mul_comm _ _
    simp only [Int.sub_mul, Int.mul_sub] at this
    omega
  · simp only [Int.mul_sub, Int.sub_mul]
    omega

/-- Theorem 14: Exact pairwise expected coalescence time on Cerny C_n for S = {0, n - 1}
    at p = 1/2 (p = 1, Q = 2): cleared numerator equals 6 * (n-1)^2 * 2 / 4?
    More precisely, cernyFullNum6 n 1 2 - binom3x6 n * 4 = 2 * (n-1)^2 * 3 (i.e. T({0, n-1}, 1/2) = 2*(n-1)^2!). -/
theorem pairwise_adjacent_cerny_half (n : Int) :
    cernyFullNum6 n 1 2 - binom3x6 n * 2 * 2 = 6 * (n - 1) * (n - 1) := by
  dsimp only [cernyFullNum6, binom3x6, binom2x2]
  have h1 : 3 * ((n - 1) * (n - 1 - 1)) * 1 * 2 = 6 * (n - 1) * (n - 2) := by
    have : n - 1 - 1 = n - 2 := by omega
    rw [this, Int.mul_one, Int.mul_comm _ 2, ← Int.mul_assoc]
    have h23 : (2 : Int) * 3 = 6 := rfl
    rw [h23, ← Int.mul_assoc]
  have h2 : 6 * (n - 1) * 1 * 1 = 6 * (n - 1) := by rw [Int.mul_one, Int.mul_one]
  rw [h1, h2]
  have h3 : 6 * (n - 1) * (n - 2) + 6 * (n - 1) = 6 * (n - 1) * (n - 1) := by
    calc 6 * (n - 1) * (n - 2) + 6 * (n - 1)
        = 6 * (n - 1) * (n - 2) + 6 * (n - 1) * 1 := by rw [Int.mul_one]
      _ = 6 * (n - 1) * ((n - 2) + 1) := (Int.mul_add _ _ _).symm
      _ = 6 * (n - 1) * (n - 1) := by
          have : n - 2 + 1 = n - 1 := by omega
          rw [this]
  omega

-- ============================================================================
-- Section 5: Biased Ratchet Automaton R_n Exact Phase Transition (Theorem 4)
-- ============================================================================

/-- Theorem 15: Exact critical mean recursion for R_n at p = 1/2:
    T_k = k*(2n - 1 - k) satisfies T_0 = 0, T_k = 1 + (1/2)T_{k-1} + (1/2)T_{k+1} (1 <= k <= n-2),
    T_{n-1} = 1 + (1/2)T_{n-2} + (1/2)T_{n-1}, and T_{n-1} = n*(n - 1). -/
theorem ratchet_critical_mean_poisson (n k : Int) :
    let T := fun j => j * (2 * n - 1 - j)
    2 * T k = 2 + T (k - 1) + T (k + 1)
    ∧ 2 * T (n - 1) = 2 + T (n - 2) + T (n - 1)
    ∧ T (n - 1) = n * (n - 1) := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
    omega
  · simp only [Int.mul_sub, Int.sub_mul]
    omega
  · have : 2 * n - 1 - (n - 1) = n := by omega
    rw [this, Int.mul_comm]

/-- Theorem 16: Exact critical variance telescoping identity for R_n at p = 1/2:
    Setting G(r) := 3 * Var(R_{r+1}; 1/2) = r*(r+1)*(2*r^2 + 2*r - 1) and
    Vstep(r) := 2*r*(4*r^2 - 1), both first and second differences match the exact
    compound-geometric increment 6 * (2*m - 1)^2! -/
theorem ratchet_critical_variance_identity (m : Int) :
    let G := fun r => r * (r + 1) * (2 * r * r + 2 * r - 1)
    let Vstep := fun r => 2 * r * (4 * r * r - 1)
    G m - G (m - 1) = Vstep m
    ∧ Vstep m - Vstep (m - 1) = 6 * (2 * m - 1) * (2 * m - 1) := by
  dsimp only
  have gm_exp : m * (m + 1) * (2 * m * m + 2 * m - 1)
      = 2 * (m * m * m * m) + 4 * (m * m * m) + (m * m) - m := by
    have a0 : m * (m + 1) = m * m + m := by rw [Int.mul_add, Int.mul_one]
    rw [a0]
    have a1 : (m * m) * (2 * m * m) = 2 * (m * m * m * m) := by
      calc (m * m) * (2 * m * m) = (m * m) * (2 * (m * m)) := by rw [Int.mul_assoc 2 m m]
        _ = 2 * ((m * m) * (m * m)) := by rw [Int.mul_comm (m * m) (2 * (m * m)), Int.mul_assoc, Int.mul_comm (m * m)]
        _ = 2 * (m * m * m * m) := by rw [← Int.mul_assoc (m * m) m m]
    have a2 : (m * m) * (2 * m) = 2 * (m * m * m) := by
      rw [Int.mul_comm (m * m) (2 * m), Int.mul_assoc 2, Int.mul_comm m (m * m)]
    have a3 : m * (2 * m * m) = 2 * (m * m * m) := by
      rw [Int.mul_assoc 2 m m, Int.mul_comm m (2 * (m * m)), Int.mul_assoc 2, Int.mul_comm (m * m) m, ← Int.mul_assoc m m m]
    have a4 : m * (2 * m) = 2 * (m * m) := by rw [← Int.mul_assoc, Int.mul_comm m 2, Int.mul_assoc]
    simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_one, a1, a2, a3, a4]
    omega
  have gm1_exp : (m - 1) * (m - 1 + 1) * (2 * (m - 1) * (m - 1) + 2 * (m - 1) - 1)
      = 2 * (m * m * m * m) - 4 * (m * m * m) + (m * m) + m := by
    have h0 : m - 1 + 1 = m := by omega
    rw [h0]
    have a0 : (m - 1) * m = m * m - m := by rw [Int.sub_mul, Int.one_mul]
    have b0 : 2 * (m - 1) * (m - 1) + 2 * (m - 1) - 1 = 2 * (m * m) - 2 * m - 1 := by
      simp only [Int.mul_sub, Int.sub_mul, Int.mul_one]
      have : 2 * m * m = 2 * (m * m) := Int.mul_assoc _ _ _
      omega
    rw [a0, b0]
    have a1 : (m * m) * (2 * (m * m)) = 2 * (m * m * m * m) := by
      rw [Int.mul_comm (m * m) (2 * (m * m)), Int.mul_assoc 2, ← Int.mul_assoc (m * m) m m]
    have a2 : (m * m) * (2 * m) = 2 * (m * m * m) := by
      rw [Int.mul_comm (m * m) (2 * m), Int.mul_assoc 2, Int.mul_comm m (m * m)]
    have a3 : m * (2 * (m * m)) = 2 * (m * m * m) := by
      rw [Int.mul_comm m (2 * (m * m)), Int.mul_assoc 2, Int.mul_comm (m * m) m, ← Int.mul_assoc m m m]
    have a4 : m * (2 * m) = 2 * (m * m) := by rw [← Int.mul_assoc, Int.mul_comm m 2, Int.mul_assoc]
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_one, a1, a2, a3, a4]
    omega
  have vm_exp : 2 * m * (4 * m * m - 1) = 8 * (m * m * m) - 2 * m := by
    rw [Int.mul_sub, Int.mul_one]
    have : 2 * m * (4 * m * m) = 8 * (m * m * m) := by
      calc 2 * m * (4 * m * m) = 2 * m * (4 * (m * m)) := by rw [Int.mul_assoc 4 m m]
        _ = (2 * 4) * (m * (m * m)) := by
            rw [Int.mul_assoc 2 m, Int.mul_comm m (4 * (m * m)), Int.mul_assoc 4, ← Int.mul_assoc 2 4, Int.mul_comm (m * m) m]
        _ = 8 * (m * m * m) := by rw [← Int.mul_assoc m m m]; rfl
    rw [this]
  have vm1_exp : 2 * (m - 1) * (4 * (m - 1) * (m - 1) - 1)
      = 8 * (m * m * m) - 24 * (m * m) + 22 * m - 6 := by
    have b0 : 4 * (m - 1) * (m - 1) - 1 = 4 * (m * m) - 8 * m + 3 := by
      simp only [Int.mul_sub, Int.sub_mul, Int.mul_one]
      have : 4 * m * m = 4 * (m * m) := Int.mul_assoc _ _ _
      omega
    rw [b0]
    have a1 : 2 * m * (4 * (m * m)) = 8 * (m * m * m) := by
      calc 2 * m * (4 * (m * m)) = (2 * 4) * (m * (m * m)) := by
            rw [Int.mul_assoc 2 m, Int.mul_comm m (4 * (m * m)), Int.mul_assoc 4, ← Int.mul_assoc 2 4, Int.mul_comm (m * m) m]
        _ = 8 * (m * m * m) := by rw [← Int.mul_assoc m m m]; rfl
    have a2 : 2 * m * (8 * m) = 16 * (m * m) := by
      calc 2 * m * (8 * m) = (2 * 8) * (m * m) := by
            rw [Int.mul_assoc 2 m, Int.mul_comm m (8 * m), Int.mul_assoc 8, ← Int.mul_assoc 2 8]
        _ = 16 * (m * m) := rfl
    have a3 : 2 * (4 * (m * m)) = 8 * (m * m) := by rw [← Int.mul_assoc]; rfl
    have a4 : 2 * (8 * m) = 16 * m := by rw [← Int.mul_assoc]; rfl
    have a5 : 2 * (m - 1) = 2 * m - 2 := by rw [Int.mul_sub, Int.mul_one]
    rw [a5]
    simp only [Int.sub_mul, Int.mul_add, Int.mul_sub, a1, a2, a3, a4]
    omega
  have rhs2_exp : 6 * (2 * m - 1) * (2 * m - 1) = 24 * (m * m) - 24 * m + 6 := by
    have a1 : (2 * m - 1) * (2 * m - 1) = 4 * (m * m) - 4 * m + 1 := by
      simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
      have : 2 * m * (2 * m) = 4 * (m * m) := by
        calc 2 * m * (2 * m) = (2 * 2) * (m * m) := by
              rw [Int.mul_assoc 2 m, Int.mul_comm m (2 * m), Int.mul_assoc 2, ← Int.mul_assoc 2 2]
          _ = 4 * (m * m) := rfl
      omega
    rw [Int.mul_assoc 6, a1]
    have c1 : 6 * (4 * (m * m)) = 24 * (m * m) := by rw [← Int.mul_assoc]; rfl
    have c2 : 6 * (4 * m) = 24 * m := by rw [← Int.mul_assoc]; rfl
    simp only [Int.mul_add, Int.mul_sub, Int.mul_one, c1, c2]
  constructor
  · rw [gm_exp, gm1_exp, vm_exp]; omega
  · rw [vm_exp, vm1_exp, rhs2_exp]; omega

/-- Theorem 17: Exact non-critical Poisson system for the Biased Ratchet Automaton R_n (p != q):
    With Q := p + q, D := p - q (so 2p - 1 = D/Q), and cleared mean
    U_k := D^2 * T_k = D*Q*k - q*Q*(R_{n-1-k} - R_{n-1}), where R_j represents rho^j = (q/p)^j
    (so R_0 = 1, p*R_1 = q, and p*R_{j+1} = q*R_j).
    Formally verifies ALL THREE equations simultaneously:
      (1) Absorbing boundary U_0 = 0 (at R_{n-1}),
      (2) Interior Poisson equation Q*U_k = D^2*Q + p*U_{k-1} + q*U_{k+1},
      (3) Reflecting barrier equation Q*U_{n-1} = D^2*Q + p*U_{n-2} + q*U_{n-1}. -/
theorem ratchet_noncritical_poisson_identity (p q n k Rn Rprev Rcurr Rnext R1 : Int)
    (h1 : p * Rcurr = q * Rprev)
    (h2 : p * Rnext = q * Rcurr)
    (hb : p * R1 = q) :
    let Q := p + q
    let D := p - q
    let U := fun j Rj => D * Q * j - q * Q * (Rj - Rn)
    U 0 Rn = 0 ∧
    Q * U k Rcurr = D * D * Q + p * U (k - 1) Rnext + q * U (k + 1) Rprev ∧
    Q * U (n - 1) 1 = D * D * Q + p * U (n - 2) R1 + q * U (n - 1) 1 := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · simp only [Int.mul_zero, Int.sub_self]
  · have hgeom : (p + q) * Rcurr - p * Rnext - q * Rprev = 0 := by
      rw [Int.add_mul]; omega
    have hlin : (p + q) * ((p - q) * (p + q) * k)
        - p * ((p - q) * (p + q) * (k - 1))
        - q * ((p - q) * (p + q) * (k + 1))
        = (p - q) * (p - q) * (p + q) := by
      have s1 : ∀ A : Int, (p + q) * (A * k) - p * (A * (k - 1)) - q * (A * (k + 1))
          = (p - q) * A := by
        intro A
        simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
        have e1 : p * (A * k) = A * p * k := by rw [← Int.mul_assoc, Int.mul_comm p A]
        have e2 : q * (A * k) = A * q * k := by rw [← Int.mul_assoc, Int.mul_comm q A]
        have e3 : p * (A * 1) = p * A := by rw [Int.mul_one]
        have e4 : q * (A * 1) = q * A := by rw [Int.mul_one]
        rw [e1, e2, e3, e4]
        omega
      rw [s1 ((p - q) * (p + q)), ← Int.mul_assoc]
    have hrn : (p + q) * (q * (p + q) * Rn) - p * (q * (p + q) * Rn) - q * (q * (p + q) * Rn) = 0 := by
      rw [Int.add_mul]; omega
    have hrr : (p + q) * (q * (p + q) * Rcurr) - p * (q * (p + q) * Rnext) - q * (q * (p + q) * Rprev) = 0 := by
      generalize q * (p + q) = B
      calc (p + q) * (B * Rcurr) - p * (B * Rnext) - q * (B * Rprev)
          = B * ((p + q) * Rcurr - p * Rnext - q * Rprev) := by
            simp only [Int.mul_sub]
            have a1 : (p + q) * (B * Rcurr) = B * ((p + q) * Rcurr) := by
              rw [← Int.mul_assoc, Int.mul_comm (p + q) B, Int.mul_assoc]
            have a2 : p * (B * Rnext) = B * (p * Rnext) := by
              rw [← Int.mul_assoc, Int.mul_comm p B, Int.mul_assoc]
            have a3 : q * (B * Rprev) = B * (q * Rprev) := by
              rw [← Int.mul_assoc, Int.mul_comm q B, Int.mul_assoc]
            rw [a1, a2, a3]
        _ = B * 0 := by rw [hgeom]
        _ = 0 := Int.mul_zero B
    have exp1 : (p + q) * ((p - q) * (p + q) * k - q * (p + q) * (Rcurr - Rn))
        = (p + q) * ((p - q) * (p + q) * k) - (p + q) * (q * (p + q) * Rcurr) + (p + q) * (q * (p + q) * Rn) := by
      simp only [Int.mul_sub]; omega
    have exp2 : p * ((p - q) * (p + q) * (k - 1) - q * (p + q) * (Rnext - Rn))
        = p * ((p - q) * (p + q) * (k - 1)) - p * (q * (p + q) * Rnext) + p * (q * (p + q) * Rn) := by
      simp only [Int.mul_sub]; omega
    have exp3 : q * ((p - q) * (p + q) * (k + 1) - q * (p + q) * (Rprev - Rn))
        = q * ((p - q) * (p + q) * (k + 1)) - q * (q * (p + q) * Rprev) + q * (q * (p + q) * Rn) := by
      simp only [Int.mul_sub]; omega
    rw [exp1, exp2, exp3]
    omega
  · -- Reflecting barrier: (p+q)*U(n-1, 1) - q*U(n-1, 1) - p*U(n-2, R1) = p*(U(n-1, 1) - U(n-2, R1))
    -- = p*(D*Q - q*Q*(1 - R1)) = p*D*Q - q*Q*(p - p*R1) = p*D*Q - q*Q*(p - q) = D^2*Q!
    have hsplit : (p + q) * ((p - q) * (p + q) * (n - 1) - q * (p + q) * (1 - Rn))
        - q * ((p - q) * (p + q) * (n - 1) - q * (p + q) * (1 - Rn))
        = p * ((p - q) * (p + q) * (n - 1) - q * (p + q) * (1 - Rn)) := by
      rw [Int.add_mul]; omega
    have hdiff : ((p - q) * (p + q) * (n - 1) - q * (p + q) * (1 - Rn))
        - ((p - q) * (p + q) * (n - 2) - q * (p + q) * (R1 - Rn))
        = (p - q) * (p + q) - q * (p + q) * (1 - R1) := by
      have hn : (n - 1) - (n - 2) = 1 := by omega
      have h1' : (p - q) * (p + q) * (n - 1) - (p - q) * (p + q) * (n - 2) = (p - q) * (p + q) := by
        rw [← Int.mul_sub, hn, Int.mul_one]
      have h2' : q * (p + q) * (1 - Rn) - q * (p + q) * (R1 - Rn) = q * (p + q) * (1 - R1) := by
        rw [← Int.mul_sub]
        have hr : (1 - Rn) - (R1 - Rn) = 1 - R1 := by omega
        rw [hr]
      omega
    have hmul : p * ((p - q) * (p + q) - q * (p + q) * (1 - R1))
        = (p - q) * (p - q) * (p + q) := by
      rw [Int.mul_sub]
      have ha : p * (q * (p + q) * (1 - R1)) = q * (p + q) * (p - q) := by
        calc p * (q * (p + q) * (1 - R1))
            = (q * (p + q)) * (p * (1 - R1)) := by
              rw [← Int.mul_assoc, Int.mul_comm p (q * (p + q)), Int.mul_assoc]
          _ = (q * (p + q)) * (p - p * R1) := by rw [Int.mul_sub, Int.mul_one]
          _ = (q * (p + q)) * (p - q) := by rw [hb]
      rw [ha]
      have hb1 : p * ((p - q) * (p + q)) = p * (p - q) * (p + q) := by rw [← Int.mul_assoc]
      have hb2 : q * (p + q) * (p - q) = q * (p - q) * (p + q) := by
        rw [Int.mul_assoc, Int.mul_comm (p + q) (p - q), ← Int.mul_assoc]
      rw [hb1, hb2, ← Int.sub_mul, ← Int.sub_mul]
    have hcomb : p * ((p - q) * (p + q) * (n - 1) - q * (p + q) * (1 - Rn))
        - p * ((p - q) * (p + q) * (n - 2) - q * (p + q) * (R1 - Rn))
        = (p - q) * (p - q) * (p + q) := by
      rw [← Int.mul_sub, hdiff, hmul]
    omega

end CernyMarkovCore
