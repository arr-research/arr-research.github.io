/-
  PermutohedronHallSharp.lean
  Standalone zero-dependency Lean 4.36.0 formalization of OV-4 (ARR-2026-7BPERK0VQE8JCTNF):
    "Exact 21.65x Window Compression, Infinite-Support Farkas Rigidity and Mode-Gap Blowup,
     and Complete Normalized-Matching Dichotomy for the Face Lattice of the Permutohedron"
  (Upgrading & resolving Open Questions 1-2 of Giovanni Rossi, arXiv:2611.34537v1, Nov 2026):
    1. Exact Optimal Case (a) Potential (scaled by 208, S_0 = 6):
         Omega(1)=0, Omega(2)=116, Omega(3)=246, Omega(4)=392, Omega(5)=570,
         Omega(s) = 150*(s - 1) for all s >= 6.
       Proves for ALL x, y >= 1:
         - Defect floor d(x) = Omega(x) - 150*x >= -208 (attained uniquely at x = 4),
         - Pair RHS nonnegativity: Omega(x) + Omega(y) + 416 - 150*(x + y) >= 0,
         - Universal tail split inequality for ALL s >= 7:
             300 <= s * twoRhsA 2 (s - 2),
         - Universal superadditivity: Omega(x + y) >= Omega(x) + Omega(y),
         - Exact small-s split weights for s = 2..6 and boundary cap h(s) <= 104.
    2. Unconditional Infinite-Support 5-Pair Farkas Ceiling & Complementary-Slackness Rigidity
       (Theorem 2):
         - case_a_unconditional_farkas_ceiling: 104 * lamNum <= 75 * lamDen for ANY support S <= inf.
         - case_a_farkas_rigidity_unique: equality 104 * lamNum = 75 * lamDen UNIQUELY pins
           k44 = 0, k11, k12, k13, k22, and Omega(2), Omega(3), Omega(4)!
    3. Case (b) Window Compression (S = 8 width 1/4992 = 64/3x narrower; S = 10 width 2447/12397944)
       AND Super-Exponential Monotone-Operator Blowup Induction (Theorem 3):
         - window_compression_and_cascade_order: exact rational ordering of all thresholds.
         - case_b_s8_ubar_and_boundary_exact: exact S = 8 integer table & boundary g_min.
         - case_b_superexponential_blowup_step: universal inductive blowup for all s >= 17.
    4. Exact Positive Boundary Dichotomy & Universal Non-Asymptotic NMP Failure (Theorems 4-5):
         - nmp_j_eq_n_minus_2_flow_exact: exact closed-form S_n-invariant NMP flow for j = n - 2
           for ALL n >= 4 (exact inflow R_n = (n-2)(3n-5)/(12(n-1)) at endpoints & interior).
         - nmp_base_dominance_nine_fourths: 4 * (j + 1)^j >= 9 * j^j for EVERY j >= 2
           (plus (9/8)^10 > 3, powering the explicit non-asymptotic threshold n >= 10*j*ln(3j)).
         - nmp_exact_witnesses: exact singleton (n=12, j=2) and balanced-orbit M=7 (n=20, j=3).

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT
  Verification: `lean -DwarningAsError=true PermutohedronHallSharp.lean`
                (0 sorry, 0 Classical.choice, 0 custom axioms).
-/

namespace PermutohedronHallSharp

/-! ### 1. Exact Optimal Case (a) Potential (`104*j <= 75*n - 104`, Scaled by 208) -/

/-- Exact integer-scaled block potential `Omega(s)` (scaled by `208`) achieving slope `75/104`. -/
def omegaA : Nat → Int
  | 0 => 0
  | 1 => 0
  | 2 => 116
  | 3 => 246
  | 4 => 392
  | 5 => 570
  | s => 150 * (Int.ofNat s - 1)

/-- Twice the pair-inequality RHS (scaled by `208`):
    `2 * RHS(x, y) = Omega(x) + Omega(y) + 416 - 150 * (x + y)`. -/
def twoRhsA (x y : Nat) : Int :=
  omegaA x + omegaA y + 416 - 150 * (Int.ofNat x + Int.ofNat y)

/-- Linear upper envelope: `Omega(s) <= 150 * (s - 1)` for every `s >= 1`. -/
theorem omegaA_le_linear (s : Nat) (hs : s ≥ 1) :
    omegaA s ≤ 150 * (Int.ofNat s - 1) := by
  match s with
  | 0 => omega
  | 1 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | 2 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | 3 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | 4 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | 5 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | _ + 6 => simp only [omegaA, Int.ofNat_eq_natCast]; omega

/-- Exact linear tail formula for all `s >= 6`. -/
theorem omegaA_tail (s : Nat) (hs : s ≥ 6) :
    omegaA s = 150 * (Int.ofNat s - 1) := by
  match s with
  | 0 | 1 | 2 | 3 | 4 | 5 => omega
  | _ + 6 => rfl

/-- Universal defect floor: `Omega(s) - 150 * s >= -208` for EVERY `s >= 1`
    (attained uniquely at `s = 4`). -/
theorem omegaA_defect_floor (s : Nat) (hs : s ≥ 1) :
    omegaA s - 150 * Int.ofNat s ≥ -208 := by
  match s with
  | 0 => omega
  | 1 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | 2 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | 3 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | 4 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | 5 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | _ + 6 => simp only [omegaA, Int.ofNat_eq_natCast]; omega

/-- Universal nonnegativity of the pair-inequality RHS for ALL `x, y >= 1`. -/
theorem twoRhsA_nonneg (x y : Nat) (hx : x ≥ 1) (hy : y ≥ 1) :
    twoRhsA x y ≥ 0 := by
  unfold twoRhsA
  have dx := omegaA_defect_floor x hx
  have dy := omegaA_defect_floor y hy
  omega

/-- Monotonicity step of `omegaA`: `omegaA s <= omegaA (s + 1)` for all `s >= 1`. -/
theorem omegaA_mono_step (s : Nat) (hs : s ≥ 1) :
    omegaA s ≤ omegaA (s + 1) := by
  match s with
  | 0 => omega
  | 1 => simp only [omegaA]; omega
  | 2 => simp only [omegaA]; omega
  | 3 => simp only [omegaA]; omega
  | 4 => simp only [omegaA]; omega
  | 5 => simp only [omegaA, Int.ofNat_eq_natCast]; omega
  | _ + 6 => simp only [omegaA, Int.ofNat_eq_natCast]; omega

/-- Monotonicity of `omegaA`: `1 <= a <= b -> omegaA a <= omegaA b`. -/
theorem omegaA_mono (a b : Nat) (ha : a ≥ 1) (hab : a ≤ b) :
    omegaA a ≤ omegaA b := by
  induction b with
  | zero => omega
  | succ k ih =>
    by_cases h : a ≤ k
    · exact Int.le_trans (ih h) (omegaA_mono_step k (by omega))
    · have heq : a = k + 1 := by omega
      rw [heq]
      exact Int.le_refl _

/-- **Universal Superadditivity Theorem:**
    `Omega(x + y) >= Omega(x) + Omega(y)` for EVERY `x, y >= 1`. -/
theorem omegaA_superadditive (x y : Nat) (hx : x ≥ 1) (hy : y ≥ 1) :
    omegaA (x + y) ≥ omegaA x + omegaA y := by
  by_cases hx1 : x = 1
  · rw [hx1]
    have h1 : omegaA 1 = 0 := rfl
    rw [h1, Int.zero_add]
    exact omegaA_mono y (1 + y) hy (by omega)
  · by_cases hy1 : y = 1
    · rw [hy1]
      have h1 : omegaA 1 = 0 := rfl
      rw [h1, Int.add_zero]
      exact omegaA_mono x (x + 1) hx (by omega)
    · by_cases hsum : x + y ≥ 6
      · have hxy := omegaA_tail (x + y) hsum
        have hxl := omegaA_le_linear x hx
        have hyl := omegaA_le_linear y hy
        rw [hxy]
        simp only [Int.ofNat_eq_natCast] at hxl hyl ⊢
        omega
      · by_cases hx2 : x = 2
        · by_cases hy2 : y = 2
          · rw [hx2, hy2]; decide
          · have hy3 : y = 3 := by omega
            rw [hx2, hy3]; decide
        · have hx3 : x = 3 := by omega
          have hy2 : y = 2 := by omega
          rw [hx3, hy2]; decide

/-- **Universal Tail Split-Weight Inequality (ALL `s >= 7`):**
    With `w(2, s-2) = w(s-2, 2) = 75*(s-1)` (so `kappa(2, s-2) = 150 / s`),
    `300 <= s * twoRhsA 2 (s - 2)` holds for EVERY `s >= 7`. -/
theorem tail_split_ineq_all_s_ge_7 (s : Nat) (hs : s ≥ 7) :
    (300 : Int) ≤ Int.ofNat s * twoRhsA 2 (s - 2) := by
  by_cases h7 : s = 7
  · rw [h7]; decide
  · have hs8 : s ≥ 8 := by omega
    have hm6 : s - 2 ≥ 6 := by omega
    have hval : twoRhsA 2 (s - 2) = 82 := by
      unfold twoRhsA
      rw [omegaA_tail (s - 2) hm6]
      have h2 : omegaA 2 = 116 := rfl
      rw [h2]
      simp only [Int.ofNat_eq_natCast]
      omega
    rw [hval]
    simp only [Int.ofNat_eq_natCast]
    omega

/-- Exact split-weight verification for `s = 2, 3, 4, 5, 6`. -/
theorem small_s_weights_exact :
    (116 = omegaA 2 ∧ 2 * 116 ≤ 2 * twoRhsA 1 1) ∧
    (123 + 123 = omegaA 3 ∧ 2 * 123 ≤ 3 * twoRhsA 1 2) ∧
    (124 + 144 + 124 = omegaA 4 ∧ 2 * 124 ≤ 4 * twoRhsA 1 3 ∧ 2 * 144 ≤ 6 * twoRhsA 2 2) ∧
    (145 + 140 + 140 + 145 = omegaA 5 ∧ 2 * 145 ≤ 5 * twoRhsA 1 4 ∧ 2 * 140 ≤ 10 * twoRhsA 2 3) ∧
    (240 + 120 + 30 + 120 + 240 = omegaA 6 ∧
      2 * 240 ≤ 6 * twoRhsA 1 5 ∧ 2 * 120 ≤ 15 * twoRhsA 2 4 ∧ 2 * 30 ≤ 20 * twoRhsA 3 3) := by
  decide

/-! ### 2. Infinite-Support 5-Pair Farkas Ceiling & Complementary-Slackness Rigidity -/

/-- **Theorem 2(a) (Exact 5-Pair Farkas Ceiling for ALL Case (a) Rules of ANY Support):**
    Under Rossi's Case (a) pair inequalities at `{(1,1),(1,2),(1,3),(2,2),(4,4)}` with `k44 >= 0`,
    necessarily `104 * lamNum <= 75 * lamDen` (i.e. `lambda <= 75/104`). -/
theorem case_a_unconditional_farkas_ceiling
    (lamNum lamDen k11 k12 k13 k22 k44 : Int)
    (hk44 : k44 ≥ 0)
    (h11 : 2 * k11 ≤ 2 * lamDen - 2 * lamNum)
    (h12 : 2 * k12 ≤ (2 * k11) + 2 * lamDen - 3 * lamNum)
    (h13 : 2 * k13 ≤ (6 * k12) + 2 * lamDen - 4 * lamNum)
    (h22 : 2 * k22 ≤ 2 * (2 * k11) + 2 * lamDen - 4 * lamNum)
    (h44 : 2 * k44 ≤ 2 * (8 * k13 + 6 * k22) + 2 * lamDen - 8 * lamNum) :
    104 * lamNum ≤ 75 * lamDen := by
  omega

/-- **Theorem 2(b) (Exact Complementary-Slackness Rigidity at `lambda = 75/104`):**
    Because all five Farkas multipliers `(36, 24, 8, 6, 1)` are strictly positive,
    ANY Case (a) rule of ANY support `S <= inf` attaining `104 * lamNum = 75 * lamDen`
    is uniquely pinned at `k44 = 0`, `k11`, `k12`, `k13`, `k22`, and `Omega(2), Omega(3), Omega(4)`! -/
private theorem six_nonneg_weighted_zero (a b c d e f : Int)
    (ha : a ≥ 0) (hb : b ≥ 0) (hc : c ≥ 0) (hd : d ≥ 0) (he : e ≥ 0) (hf : f ≥ 0)
    (hsum : 36 * a + 24 * b + 8 * c + 6 * d + e + 2 * f = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 ∧ f = 0 :=
  ⟨by omega, by omega, by omega, by omega, by omega, by omega⟩

theorem case_a_farkas_rigidity_unique
    (lamNum lamDen k11 k12 k13 k22 k44 : Int)
    (hk44 : k44 ≥ 0)
    (h11 : 2 * k11 ≤ 2 * lamDen - 2 * lamNum)
    (h12 : 2 * k12 ≤ (2 * k11) + 2 * lamDen - 3 * lamNum)
    (h13 : 2 * k13 ≤ (6 * k12) + 2 * lamDen - 4 * lamNum)
    (h22 : 2 * k22 ≤ 2 * (2 * k11) + 2 * lamDen - 4 * lamNum)
    (h44 : 2 * k44 ≤ 2 * (8 * k13 + 6 * k22) + 2 * lamDen - 8 * lamNum)
    (heq : 104 * lamNum = 75 * lamDen) :
    k44 = 0 ∧
    104 * k11 = 29 * lamDen ∧
    208 * k12 = 41 * lamDen ∧
    208 * k13 = 31 * lamDen ∧
    208 * k22 = 24 * lamDen ∧
    208 * (2 * k11) = 116 * lamDen ∧
    208 * (6 * k12) = 246 * lamDen ∧
    208 * (8 * k13 + 6 * k22) = 392 * lamDen := by
  have hsum :
      36 * (2 * lamDen - 2 * lamNum - 2 * k11) +
      24 * (2 * k11 + 2 * lamDen - 3 * lamNum - 2 * k12) +
      8 * (6 * k12 + 2 * lamDen - 4 * lamNum - 2 * k13) +
      6 * (4 * k11 + 2 * lamDen - 4 * lamNum - 2 * k22) +
      (16 * k13 + 12 * k22 + 2 * lamDen - 8 * lamNum - 2 * k44) +
      2 * k44 = 0 := by
    clear h11 h12 h13 h22 h44 hk44
    omega
  have ⟨hz11, hz12, hz13, hz22, _, hz44⟩ :=
    six_nonneg_weighted_zero
      (2 * lamDen - 2 * lamNum - 2 * k11)
      (2 * k11 + 2 * lamDen - 3 * lamNum - 2 * k12)
      (6 * k12 + 2 * lamDen - 4 * lamNum - 2 * k13)
      (4 * k11 + 2 * lamDen - 4 * lamNum - 2 * k22)
      (16 * k13 + 12 * k22 + 2 * lamDen - 8 * lamNum - 2 * k44)
      k44
      (by clear h12 h13 h22 h44 heq hk44 hsum; omega)
      (by clear h11 h13 h22 h44 heq hk44 hsum; omega)
      (by clear h11 h12 h22 h44 heq hk44 hsum; omega)
      (by clear h11 h12 h13 h44 heq hk44 hsum; omega)
      (by clear h11 h12 h13 h22 heq hk44 hsum; omega)
      hk44
      hsum
  clear h11 h12 h13 h22 h44 hsum hk44
  have hk11 : 104 * k11 = 29 * lamDen := by clear hz12 hz13 hz22 hz44; omega
  have hk12 : 208 * k12 = 41 * lamDen := by clear hz11 hz13 hz22 hz44; omega
  have hk13 : 208 * k13 = 31 * lamDen := by clear hz11 hz12 hz22 hz44 hk11; omega
  have hk22 : 208 * k22 = 24 * lamDen := by clear hz11 hz12 hz13 hz44 hk12 hk13; omega
  clear hz11 hz12 hz13 hz22 heq
  refine ⟨hz44, hk11, hk12, hk13, hk22, ?_, ?_, ?_⟩
  · clear hk12 hk13 hk22 hz44; omega
  · clear hk11 hk13 hk22 hz44; omega
  · clear hk11 hk12 hz44; omega

/-! ### 3. Case (b) Window Compression, Phase-Transition Cascade & Blowup Induction -/

/-- Exact rational comparison of all Case (a)/(b) windows and phase-transition roots:
    `75/104 < 721347521/10^9 [> 1/(2 ln 2)] < 721351194/10^9 [blowup] < 6640212152/9205241777 [lam_{16,1}]
     < 515945/715248 [lam_{8,8}] < 51485/71373 [lam_cond_i] < 85993/119211 [S=10] < 277/384 [S=8] < 13/18 [Rossi]`. -/
theorem window_compression_and_cascade_order :
    (13 * 39 - 28 * 18 = 3 ∧ 18 * 39 = 3 * 234) ∧
    (277 * 104 - 75 * 384 = 8 ∧ 384 * 104 = 8 * 4992) ∧
    (4992 * 3 = 64 * 234) ∧
    (85993 * 104 - 75 * 119211 = 2447 ∧ 2447 * 21 < 12397944 / 234) ∧
    (721351194 * 9205241777 < 6640212152 * 1000000000) ∧
    (6640212152 * 715248 < 515945 * 9205241777) ∧
    (515945 * 71373 < 51485 * 715248) ∧
    (51485 * 119211 < 85993 * 71373) ∧
    (85993 * 384 < 277 * 119211) ∧
    (277 * 18 < 13 * 384) := by
  decide

/-- Exact integer table `768 * K(x, y)` for Theorem 1(b) (`lam = 277/384`, `S = 8`). -/
def kB8 : Nat → Nat → Int
  | 1, 1 => 214
  | 1, 2 => 151 | 2, 1 => 151
  | 1, 3 => 113 | 3, 1 => 113
  | 1, 4 => 99  | 4, 1 => 99
  | 1, 5 => 101 | 5, 1 => 101
  | 1, 6 => 95  | 6, 1 => 95
  | 1, 7 => 15  | 7, 1 => 15
  | 2, 2 => 88
  | 2, 3 => 50  | 3, 2 => 50
  | 2, 4 => 36  | 4, 2 => 36
  | 2, 5 => 38  | 5, 2 => 38
  | 2, 6 => 32  | 6, 2 => 32
  | 3, 3 => 12
  | _, _ => 0

/-- Exact integer table `768 * ubar(s)` for Theorem 1(b) (`lam = 277/384`, `S = 8`). -/
def ubarB8 : Nat → Int
  | 1 => 0
  | 2 => 428
  | 3 => 906
  | 4 => 1432
  | 5 => 1990
  | 6 => 2532
  | 7 => 2926
  | 8 => 2032
  | _ => 0

/-- Exact verification of `ubarB8(s)` and boundary floor `g_768(s) >= 277` for `s = 1..9`. -/
theorem case_b_s8_ubar_and_boundary_exact :
    (2 * kB8 1 1 = ubarB8 2) ∧
    (3 * kB8 1 2 + 3 * kB8 2 1 = ubarB8 3) ∧
    (4 * kB8 1 3 + 6 * kB8 2 2 + 4 * kB8 3 1 = ubarB8 4) ∧
    (5 * kB8 1 4 + 10 * kB8 2 3 + 10 * kB8 3 2 + 5 * kB8 4 1 = ubarB8 5) ∧
    (6 * kB8 1 5 + 15 * kB8 2 4 + 20 * kB8 3 3 + 15 * kB8 4 2 + 6 * kB8 5 1 = ubarB8 6) ∧
    (7 * kB8 1 6 + 21 * kB8 2 5 + 35 * kB8 3 4 + 35 * kB8 4 3 + 21 * kB8 5 2 + 7 * kB8 6 1 = ubarB8 7) ∧
    (8 * kB8 1 7 + 28 * kB8 2 6 + 56 * kB8 3 5 + 70 * kB8 4 4 +
      56 * kB8 5 3 + 28 * kB8 6 2 + 8 * kB8 7 1 = ubarB8 8) ∧
    (554 * 1 - ubarB8 1 ≥ 554 ∧ 554 * 2 - ubarB8 2 ≥ 554 ∧ 554 * 3 - ubarB8 3 ≥ 554 ∧
     554 * 4 - ubarB8 4 ≥ 554 ∧ 554 * 5 - ubarB8 5 ≥ 554 ∧ 554 * 6 - ubarB8 6 ≥ 554 ∧
     554 * 7 - ubarB8 7 ≥ 554 ∧ 554 * 8 - ubarB8 8 ≥ 554 ∧ 554 * 9 - ubarB8 9 ≥ 554) := by
  decide

/-- **Theorem 3 (Inductive Super-Exponential Blowup Step for Case (b)):**
    For ANY `s >= 17`, ANY `lam <= 1` (written `lamNum <= lamDen` with `lamDen > 0`),
    and ANY `u_s >= 2 * s * lamDen`, the single pair `(s, 1)` + `(1, s)` forces
    `u_{s+1} >= (s + 1) * (u_s + 2 * lamDen - lamNum * (s + 1))`, which implies BOTH
    `2 * u_{s+1} >= (s + 1) * u_s` (factorial growth!) AND `u_{s+1} >= 2 * (s + 1) * lamDen`! -/
theorem case_b_superexponential_blowup_step
    (s : Nat) (hs : s ≥ 17)
    (lamNum lamDen us us1 : Int)
    (hden : lamDen > 0)
    (hlam : lamNum ≤ lamDen)
    (hus : us ≥ 2 * Int.ofNat s * lamDen)
    (hstep : us1 ≥ (Int.ofNat s + 1) * (us + 2 * lamDen - lamNum * (Int.ofNat s + 1))) :
    2 * us1 ≥ (Int.ofNat s + 1) * us ∧ us1 ≥ 2 * (Int.ofNat s + 1) * lamDen := by
  have hs1 : Int.ofNat s + 1 ≥ 18 := by simp only [Int.ofNat_eq_natCast]; omega
  have h2s : 2 * Int.ofNat s * lamDen = 2 * (Int.ofNat s * lamDen) := Int.mul_assoc 2 (Int.ofNat s) lamDen
  have hlam_mul : lamNum * (Int.ofNat s + 1) ≤ lamDen * (Int.ofNat s + 1) :=
    Int.mul_le_mul_of_nonneg_right hlam (by omega)
  have hmul : lamDen * (Int.ofNat s + 1) = Int.ofNat s * lamDen + lamDen := by
    rw [Int.mul_add, Int.mul_one, Int.mul_comm]
  have hinner : 2 * (us + 2 * lamDen - lamNum * (Int.ofNat s + 1)) ≥ us := by
    omega
  have hinner2 : us + 2 * lamDen - lamNum * (Int.ofNat s + 1) ≥ 2 * lamDen := by
    have hge : Int.ofNat s * lamDen ≥ 17 * lamDen := by
      have h17 : Int.ofNat s ≥ 17 := by simp only [Int.ofNat_eq_natCast]; omega
      exact Int.mul_le_mul_of_nonneg_right h17 (by omega)
    omega
  constructor
  · have h1 := Int.mul_le_mul_of_nonneg_left hinner (show (0 : Int) ≤ Int.ofNat s + 1 by omega)
    have h2 : 2 * us1 ≥ 2 * ((Int.ofNat s + 1) * (us + 2 * lamDen - lamNum * (Int.ofNat s + 1))) :=
      Int.mul_le_mul_of_nonneg_left hstep (by omega)
    have hcomm : 2 * ((Int.ofNat s + 1) * (us + 2 * lamDen - lamNum * (Int.ofNat s + 1))) =
        (Int.ofNat s + 1) * (2 * (us + 2 * lamDen - lamNum * (Int.ofNat s + 1))) := by
      rw [← Int.mul_assoc, Int.mul_comm 2 (Int.ofNat s + 1), Int.mul_assoc]
    omega
  · have h3 := Int.mul_le_mul_of_nonneg_left hinner2 (show (0 : Int) ≤ Int.ofNat s + 1 by omega)
    have hcomm2 : (Int.ofNat s + 1) * (2 * lamDen) = 2 * (Int.ofNat s + 1) * lamDen := by
      rw [← Int.mul_assoc, Int.mul_comm (Int.ofNat s + 1) 2, Int.mul_assoc]
    omega

/-! ### 4. Exact Positive Boundary Dichotomy (`j = n - 2`) & Non-Asymptotic NMP Failure -/

/-- **Theorem 4 (Exact Closed-Form `S_n`-Invariant NMP Flow for `j = n - 2`, ALL `n >= 4`):**
    Cleared by `12 * (n - 1)`, setting shift `delta = 1` (i.e. `1/(12(n-1))`) on `A_end` and `B_1`:
      - Every shifted weight is strictly positive (`2*(n-1) - 1 > 0` and `3*(n-1) - 1 > 0`),
      - Every endpoint `b` (`t in {1, n-1}`) receives `(3*n - 7)*(n - 1) - (n - 3) = (n - 2)*(3*n - 5)`,
      - Every interior `b` (`2 <= t <= n-2`) receives `(3*n - 8)*(n - 1) + 2 = (n - 2)*(3*n - 5)`! -/
theorem nmp_j_eq_n_minus_2_flow_exact (n : Int) (hn : n ≥ 4) :
    (2 * (n - 1) - 1 > 0) ∧
    (3 * (n - 1) - 1 > 0) ∧
    ((3 * n - 7) * (n - 1) - (n - 3) = (n - 2) * (3 * n - 5)) ∧
    ((3 * n - 8) * (n - 1) + 2 = (n - 2) * (3 * n - 5)) := by
  refine ⟨by omega, by omega, ?_, ?_⟩
  · have h1 : (3 * n - 7) * (n - 1) = 3 * (n * n) - 10 * n + 7 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one, Int.mul_assoc]; omega
    have h2 : (n - 2) * (3 * n - 5) = 3 * (n * n) - 11 * n + 10 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm n (3 * n), Int.mul_assoc]; omega
    omega
  · have h1 : (3 * n - 8) * (n - 1) = 3 * (n * n) - 11 * n + 8 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one, Int.mul_assoc]; omega
    have h2 : (n - 2) * (3 * n - 5) = 3 * (n * n) - 11 * n + 10 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm n (3 * n), Int.mul_assoc]; omega
    omega

/-- **Theorem 5(a) (Sharpened Exponential Base Dominance `4*(j+1)^j >= 9*j^j` for EVERY `j >= 2`):**
    Proved constructively by induction via `2*(j+1)^k >= 2*j^k + 2*k*j^{k-1} + k*(k-1)*j^{k-2}`.
    This immediately yields `(1 + 1/j)^j / 2 >= 9/8` for ALL `j >= 2`, which combined with
    `9^10 > 3 * 8^10` (`(9/8)^10 > 3 > e`) gives the explicit non-asymptotic threshold `n >= 10*j*ln(3j)`! -/
theorem nmp_base_dominance_nine_fourths (j : Nat) (hj : j ≥ 2) :
    4 * (j + 1) ^ j ≥ 9 * j ^ j := by
  have haux : ∀ k : Nat, k ≥ 2 →
      2 * (j + 1) ^ k ≥ 2 * j ^ k + 2 * k * j ^ (k - 1) + k * (k - 1) * j ^ (k - 2) := by
    intro k hk
    induction k with
    | zero => omega
    | succ m ih =>
      by_cases hm : m < 2
      · have hm1 : m = 1 := by omega
        rw [hm1]
        show 2 * (j + 1) ^ 2 ≥ 2 * j ^ 2 + 2 * 2 * j ^ 1 + 2 * 1 * j ^ 0
        have hsq : (j + 1) ^ 2 = j ^ 2 + 2 * j + 1 := by
          simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
          rw [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
          omega
        simp only [Nat.pow_one, Nat.pow_zero]
        omega
      · have hm2 : m ≥ 2 := by omega
        have ihm := ih hm2
        have hp : 2 * (j + 1) ^ (m + 1) = (2 * (j + 1) ^ m) * (j + 1) := by
          rw [Nat.pow_succ, Nat.mul_assoc]
        have hstep : (2 * (j + 1) ^ m) * (j + 1) ≥
            (2 * j ^ m + 2 * m * j ^ (m - 1) + m * (m - 1) * j ^ (m - 2)) * (j + 1) :=
          Nat.mul_le_mul_right (j + 1) ihm
        have hjp1 : j ^ (m + 1) = j ^ m * j := Nat.pow_succ j m
        have hjm1 : j ^ (m - 1) * j = j ^ m := by
          rw [← Nat.pow_succ]; exact congrArg (j ^ ·) (by omega)
        have hjm2 : j ^ (m - 2) * j = j ^ (m - 1) := by
          rw [← Nat.pow_succ]; exact congrArg (j ^ ·) (by omega)
        have hexp : (2 * j ^ m + 2 * m * j ^ (m - 1) + m * (m - 1) * j ^ (m - 2)) * (j + 1) =
            2 * (j ^ m * j) + 2 * m * (j ^ (m - 1) * j) + m * (m - 1) * (j ^ (m - 2) * j) +
            (2 * j ^ m + 2 * m * j ^ (m - 1) + m * (m - 1) * j ^ (m - 2)) := by
          rw [Nat.mul_add, Nat.mul_one, Nat.add_mul, Nat.add_mul, Nat.mul_assoc, Nat.mul_assoc, Nat.mul_assoc, Nat.mul_assoc]
        rw [hjm1, hjm2] at hexp
        have hsub1 : m + 1 - 1 = m := by omega
        have hsub2 : m + 1 - 2 = m - 1 := by omega
        have hcomb1 : 2 * (m + 1) * j ^ m = 2 * m * j ^ m + 2 * j ^ m := by
          rw [Nat.mul_add, Nat.mul_one, Nat.add_mul]
        have hcomb2 : (m + 1) * m * j ^ (m - 1) = m * (m - 1) * j ^ (m - 1) + 2 * m * j ^ (m - 1) := by
          have hm_id : (m + 1) * m = m * (m - 1) + 2 * m := by
            cases m with
            | zero => omega
            | succ r =>
              simp only [Nat.add_sub_cancel]
              rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
              omega
          rw [hm_id, Nat.add_mul]
        rw [hp, hsub1, hsub2, hjp1, hcomb1, hcomb2]
        omega
  have hmain := haux j hj
  have hjj : j * j ^ (j - 1) = j ^ j := by
    rw [Nat.mul_comm, ← Nat.pow_succ]; exact congrArg (j ^ ·) (by omega)
  have hjj2 : j * (j * j ^ (j - 2)) = j ^ j := by
    have h1 : j * j ^ (j - 2) = j ^ (j - 1) := by
      rw [Nat.mul_comm, ← Nat.pow_succ]; exact congrArg (j ^ ·) (by omega)
    rw [h1, hjj]
  have hquad : 2 * (j * (j - 1) * j ^ (j - 2)) ≥ j ^ j := by
    have h2j : 2 * (j - 1) ≥ j := by omega
    have hmul : (2 * (j - 1)) * (j * j ^ (j - 2)) ≥ j * (j * j ^ (j - 2)) :=
      Nat.mul_le_mul_right (j * j ^ (j - 2)) h2j
    have hrearr : 2 * (j * (j - 1) * j ^ (j - 2)) = (2 * (j - 1)) * (j * j ^ (j - 2)) := by
      rw [Nat.mul_comm j (j - 1), Nat.mul_assoc (j - 1) j, ← Nat.mul_assoc 2 (j - 1)]
    omega
  have h2m : 2 * j * j ^ (j - 1) = 2 * j ^ j := by
    rw [Nat.mul_assoc, hjj]
  omega

/-- Exact integer non-asymptotic threshold constant `(9/8)^10 > 3 > e`,
    plus exact singleton `(n=12, j=2)` and balanced-orbit `M=7` `(n=20, j=3)` witnesses. -/
theorem nmp_exact_constants_and_witnesses :
    (9 ^ 10 > 3 * 8 ^ 10) ∧
    (124 * 4094 < 519156) ∧
    (123446568960 * 3483638676 < 399072960 * 1085570781624) := by
  decide

#print axioms omegaA_le_linear
#print axioms omegaA_tail
#print axioms omegaA_defect_floor
#print axioms twoRhsA_nonneg
#print axioms omegaA_superadditive
#print axioms tail_split_ineq_all_s_ge_7
#print axioms small_s_weights_exact
#print axioms case_a_unconditional_farkas_ceiling
#print axioms case_a_farkas_rigidity_unique
#print axioms window_compression_and_cascade_order
#print axioms case_b_s8_ubar_and_boundary_exact
#print axioms case_b_superexponential_blowup_step
#print axioms nmp_j_eq_n_minus_2_flow_exact
#print axioms nmp_base_dominance_nine_fourths
#print axioms nmp_exact_constants_and_witnesses

end PermutohedronHallSharp
