/-!
# Frontier F81 (ARR-2026-2SQKCMA3XW8KRBX4) — Constructive Lean 4.36.0 Core

Standalone, Mathlib-free, strictly constructive (`0 Classical.choice`, `0 sorryAx`,
`0 Lean.ofReduceBool`, `-DwarningAsError=true`) formalization of:
1. `thm1_odd_k_symmetric_crt_universal`: Universal odd-`k` (`k = 2d + 1`, `d >= 1`)
   border CRT vanishing `G^+_b(P_k) = 0` and core CRT identity `F^+_{a,b}(P_k) = -2 delta_{a,b}`
   for all `p in {0, 1}` and `0 <= a, b < d`.
2. `thm2a_even_k_p1_crt_universal` & `thm2b_even_k_p0_crt_universal`: Universal even-`k`
   (`k = 2r`) half-period CRT matrix identities for both `p = 1` (zero rank-1 shift on
   cols `b < r - 1`) and `p = 0` (exact rank-1 shift `w_r^+ (z_r^+)^T` on cols `b < r`).
3. `thm3_sign_parities_and_k4_snf_universal`: Universal even-`k` symmetric sign-parity
   identities and complete closed-form `k = 4`, even-`n` `2 x 2` determinant & Bezout laws.
4. `thm4_finite_symmetric_and_snf_certificates`: Zero-axiom kernel certificates (`decide`).
-/

namespace AirrF81

/-- Parity sign `(-1)^m` in `Int`. -/
def sgnNat (m : Nat) : Int :=
  match m % 2 with
  | 0 => 1
  | _ => -1

private theorem sgnNat_even (m : Nat) (h : m % 2 = 0) : sgnNat m = 1 := by
  unfold sgnNat; rw [h]; rfl

private theorem sgnNat_odd (m : Nat) (h : m % 2 = 1) : sgnNat m = -1 := by
  unfold sgnNat; rw [h]; rfl

private theorem sgnNat_opp_sum (x y : Nat) (h : (x + y) % 2 = 1) :
    sgnNat x + sgnNat y = 0 := by
  rcases Nat.mod_two_eq_zero_or_one x with hx | hx
  · rw [sgnNat_even x hx, sgnNat_odd y (by omega)]; rfl
  · rw [sgnNat_odd x hx, sgnNat_even y (by omega)]; rfl

private theorem sgnNat_eq_of_mod2 (x y : Nat) (h : x % 2 = y % 2) :
    sgnNat x = sgnNat y := by
  unfold sgnNat; rw [h]

private theorem sgnNat_neg_of_mod2 (x y : Nat) (h : (x + y) % 2 = 1) :
    sgnNat x = 0 - sgnNat y := by
  have hs := sgnNat_opp_sum x y h
  omega

/-- Kronecker delta on `Nat` in `Int`. -/
def kron (x y : Nat) : Int :=
  if x = y then 1 else 0

/-- CRT quotient `q = (v - u) mod k` for `0 <= u < k`, `0 <= v < k - 1`. -/
def crtQ (k u v : Nat) : Nat :=
  if u <= v then v - u else k + v - u

/-- Full-period CRT sign `(-1)^q`. -/
def crtSgn (k u v : Nat) : Int :=
  sgnNat (crtQ k u v)

/-- Half-period CRT sign for even `k = 2r`: `(-1)^q` if `q < r`, else `0`. -/
def halfCrtSgn (r u v : Nat) : Int :=
  if crtQ (2 * r) u v < r then sgnNat (crtQ (2 * r) u v) else 0

private theorem crtSgn_le (k u v : Nat) (h : u <= v) :
    crtSgn k u v = sgnNat (v - u) := by
  unfold crtSgn crtQ; split <;> omega

private theorem crtSgn_gt (k u v : Nat) (h : v < u) :
    crtSgn k u v = sgnNat (k + v - u) := by
  unfold crtSgn crtQ; split <;> omega

private theorem crtQ_le (k u v : Nat) (h : u <= v) : crtQ k u v = v - u := by
  unfold crtQ; split <;> omega

private theorem crtQ_gt (k u v : Nat) (h : v < u) : crtQ k u v = k + v - u := by
  unfold crtQ; split <;> omega

private theorem halfCrtSgn_le_lt (r u v : Nat) (h1 : u <= v) (h2 : v - u < r) :
    halfCrtSgn r u v = sgnNat (v - u) := by
  unfold halfCrtSgn; rw [crtQ_le (2 * r) u v h1]; split <;> omega

private theorem halfCrtSgn_le_ge (r u v : Nat) (h1 : u <= v) (h2 : r <= v - u) :
    halfCrtSgn r u v = 0 := by
  unfold halfCrtSgn; rw [crtQ_le (2 * r) u v h1]; split <;> omega

private theorem halfCrtSgn_gt_lt (r u v : Nat) (h1 : v < u) (h2 : 2 * r + v - u < r) :
    halfCrtSgn r u v = sgnNat (2 * r + v - u) := by
  unfold halfCrtSgn; rw [crtQ_gt (2 * r) u v h1]; split <;> omega

private theorem halfCrtSgn_gt_ge (r u v : Nat) (h1 : v < u) (h2 : r <= 2 * r + v - u) :
    halfCrtSgn r u v = 0 := by
  unfold halfCrtSgn; rw [crtQ_gt (2 * r) u v h1]; split <;> omega

/-! ### Part 1: Universal Odd-`k` Symmetric CRT Identities -/

/-- Odd-`k` border CRT sum `G^+_b(P_k)`. -/
def oddBorderCrt (d p b : Nat) : Int :=
  match p with
  | 0 => crtSgn (2 * d + 1) 0 b + crtSgn (2 * d + 1) 0 (2 * d - 1 - b)
  | _ + 1 =>
    if b + 1 = 2 * d - 1 - b then
      crtSgn (2 * d + 1) 0 (b + 1) + crtSgn (2 * d + 1) 1 (b + 1)
    else
      crtSgn (2 * d + 1) 0 (b + 1) + crtSgn (2 * d + 1) 1 (b + 1) +
      crtSgn (2 * d + 1) 0 (2 * d - 1 - b) + crtSgn (2 * d + 1) 1 (2 * d - 1 - b)

/-- Odd-`k` core CRT sum `F^+_{a,b}(P_k)` (minus vanishing border part). -/
def oddCoreCrt (d p a b : Nat) : Int :=
  match p with
  | 0 =>
    0 - (crtSgn (2 * d + 1) (a + 1) b + crtSgn (2 * d + 1) (2 * d - a) (2 * d - 1 - b))
      - (crtSgn (2 * d + 1) (2 * d - a) b + crtSgn (2 * d + 1) (a + 1) (2 * d - 1 - b))
  | _ + 1 =>
    if b + 1 = 2 * d - 1 - b then
      0 - (crtSgn (2 * d + 1) (a + 2) (b + 1) + crtSgn (2 * d + 1) (2 * d - a) (b + 1))
    else
      0 - (crtSgn (2 * d + 1) (a + 2) (b + 1) + crtSgn (2 * d + 1) (2 * d - a) (2 * d - 1 - b))
        - (crtSgn (2 * d + 1) (2 * d - a) (b + 1) + crtSgn (2 * d + 1) (a + 2) (2 * d - 1 - b))

private theorem odd_G0_zero (d v : Nat) (hv : v < 2 * d) :
    crtSgn (2 * d + 1) 0 v + crtSgn (2 * d + 1) 0 (2 * d - 1 - v) = 0 := by
  rw [crtSgn_le _ _ _ (Nat.zero_le _), crtSgn_le _ _ _ (Nat.zero_le _)]
  exact sgnNat_opp_sum _ _ (by omega)

private theorem odd_G1_pair (d v : Nat) (hv1 : 1 <= v) :
    crtSgn (2 * d + 1) 0 v + crtSgn (2 * d + 1) 1 v = 0 := by
  rw [crtSgn_le _ _ _ (Nat.zero_le _), crtSgn_le _ _ _ hv1]
  exact sgnNat_opp_sum _ _ (by omega)

private theorem odd_p0_pair (d x v : Nat) (hx1 : 1 <= x) (hx2 : x <= 2 * d) (hv : v < 2 * d) :
    crtSgn (2 * d + 1) x v + crtSgn (2 * d + 1) (2 * d + 1 - x) (2 * d - 1 - v) =
      if x = v + 1 then 2 else 0 := by
  rcases Nat.lt_trichotomy x (v + 1) with hlt | heq | hgt
  · rw [crtSgn_le _ _ _ (by omega), crtSgn_gt _ _ _ (by omega)]
    have hs := sgnNat_opp_sum (v - x) (2 * d + 1 + (2 * d - 1 - v) - (2 * d + 1 - x)) (by omega)
    split <;> omega
  · subst heq
    rw [crtSgn_gt _ _ _ (by omega), crtSgn_gt _ _ _ (by omega)]
    have ha : 2 * d + 1 + v - (v + 1) = 2 * d := by omega
    have hb : 2 * d + 1 + (2 * d - 1 - v) - (2 * d + 1 - (v + 1)) = 2 * d := by omega
    rw [ha, hb, sgnNat_even (2 * d) (by omega)]
    split <;> omega
  · rw [crtSgn_gt _ _ _ (by omega), crtSgn_le _ _ _ (by omega)]
    have hs := sgnNat_opp_sum (2 * d + 1 + v - x) (2 * d - 1 - v - (2 * d + 1 - x)) (by omega)
    split <;> omega

private theorem odd_p1_diag_pair (d a b : Nat) (ha : a < d) (hb : b < d) :
    crtSgn (2 * d + 1) (a + 2) (b + 1) + crtSgn (2 * d + 1) (2 * d - a) (2 * d - 1 - b) =
      if a = b then 2 else 0 := by
  rcases Nat.lt_trichotomy a b with hlt | heq | hgt
  · rw [crtSgn_le _ _ _ (by omega), crtSgn_gt _ _ _ (by omega)]
    have hs := sgnNat_opp_sum (b + 1 - (a + 2)) (2 * d + 1 + (2 * d - 1 - b) - (2 * d - a)) (by omega)
    split <;> omega
  · subst heq
    rw [crtSgn_gt _ _ _ (by omega), crtSgn_gt _ _ _ (by omega)]
    have ha1 : 2 * d + 1 + (a + 1) - (a + 2) = 2 * d := by omega
    have hb1 : 2 * d + 1 + (2 * d - 1 - a) - (2 * d - a) = 2 * d := by omega
    rw [ha1, hb1, sgnNat_even (2 * d) (by omega)]
    split <;> omega
  · rw [crtSgn_gt _ _ _ (by omega), crtSgn_le _ _ _ (by omega)]
    have hs := sgnNat_opp_sum (2 * d + 1 + (b + 1) - (a + 2)) (2 * d - 1 - b - (2 * d - a)) (by omega)
    split <;> omega

private theorem odd_p1_cross_pair (d a b : Nat) (ha : a < d) (hb : b < d)
    (hne : b + 1 ≠ 2 * d - 1 - b) :
    crtSgn (2 * d + 1) (2 * d - a) (b + 1) + crtSgn (2 * d + 1) (a + 2) (2 * d - 1 - b) = 0 := by
  rw [crtSgn_gt _ _ _ (by omega), crtSgn_le _ _ _ (by omega)]
  exact sgnNat_opp_sum _ _ (by omega)

theorem thm1_odd_k_symmetric_crt_universal (d p a b : Nat)
    (hd : 1 <= d) (ha : a < d) (hb : b < d) :
    oddBorderCrt d p b = 0 ∧ oddCoreCrt d p a b = -2 * kron a b := by
  cases p with
  | zero =>
    constructor
    · unfold oddBorderCrt; exact odd_G0_zero d b (by omega)
    · unfold oddCoreCrt kron
      have hp1 := odd_p0_pair d (a + 1) b (by omega) (by omega) (by omega)
      have hp2 := odd_p0_pair d (2 * d - a) b (by omega) (by omega) (by omega)
      have h1 : 2 * d + 1 - (a + 1) = 2 * d - a := by omega
      have h2 : 2 * d + 1 - (2 * d - a) = a + 1 := by omega
      rw [h1] at hp1
      rw [h2] at hp2
      rw [hp1, hp2]
      split <;> split <;> split <;> omega
  | succ _ =>
    constructor
    · simp only [oddBorderCrt]
      split
      · exact odd_G1_pair d (b + 1) (by omega)
      · have g1 := odd_G1_pair d (b + 1) (by omega)
        have g2 := odd_G1_pair d (2 * d - 1 - b) (by omega)
        omega
    · simp only [oddCoreCrt, kron]
      split
      · next hmid =>
        have hb_eq : b = d - 1 := by omega
        subst hb_eq
        have hd_eq : d - 1 + 1 = d := by omega
        rw [hd_eq]
        split
        · next ha_eq =>
          subst ha_eq
          have hu1 : d - 1 + 2 = d + 1 := by omega
          have hu2 : 2 * d - (d - 1) = d + 1 := by omega
          rw [hu1, hu2, crtSgn_gt _ _ _ (by omega)]
          have hq : 2 * d + 1 + d - (d + 1) = 2 * d := by omega
          rw [hq, sgnNat_even (2 * d) (by omega)]; rfl
        · next ha_ne =>
          rw [crtSgn_le _ _ _ (by omega), crtSgn_gt _ _ _ (by omega)]
          have hs := sgnNat_opp_sum (d - (a + 2)) (2 * d + 1 + d - (2 * d - a)) (by omega)
          omega
      · next hnmid =>
        have hd1 := odd_p1_diag_pair d a b ha hb
        have hc1 := odd_p1_cross_pair d a b ha hb hnmid
        rw [hd1, hc1]
        split <;> omega

/-! ### Part 2: Universal Even-`k` (`k = 2r`) Symmetric Half-Period CRT Identities -/

/-- Even-`k` (`k = 2r`), `p = 1` (even `n`): reversed-row half-period CRT sum
    `S^{rev}_{p=1}(r, i, b)` for `0 <= i < r`, `0 <= b < r - 1`. -/
def evenP1HalfCrt (r i b : Nat) : Int :=
  halfCrtSgn r (r - i) (b + 1) + halfCrtSgn r (r - i) (2 * r - 2 - b) +
  halfCrtSgn r ((r + 1 + i) % (2 * r)) (b + 1) + halfCrtSgn r ((r + 1 + i) % (2 * r)) (2 * r - 2 - b)

/-- Even-`k` (`k = 2r`), `p = 0` (odd `n`): reversed-row half-period CRT sum
    `S^{rev}_{p=0}(r, i, b)` for `0 <= i <= r`, `0 <= b < r`. -/
def evenP0HalfCrt (r i b : Nat) : Int :=
  if b = r - 1 then
    halfCrtSgn r (r - i) b + halfCrtSgn r ((r + i) % (2 * r)) b
  else
    halfCrtSgn r (r - i) b + halfCrtSgn r (r - i) (2 * r - 2 - b) +
    halfCrtSgn r ((r + i) % (2 * r)) b + halfCrtSgn r ((r + i) % (2 * r)) (2 * r - 2 - b)

/-- Rank-1 update vector `(z_r^+)_b` for even `k = 2r`, `p = 0`. -/
def zPlusEven (r b : Nat) : Int :=
  if b = r - 1 then sgnNat r else 2 * sgnNat (b + 1)

private theorem even_p1_diag_A (r i b : Nat) (hi : i + 1 < r) (hb : b + 1 < r) :
    halfCrtSgn r (r - i) (b + 1) + halfCrtSgn r (r + 1 + i) (2 * r - 2 - b) =
      if i + b + 2 < r then sgnNat (r - 3 - b - i)
      else if i + b + 2 = r then 0
      else sgnNat (i + b + 1 - r) := by
  rcases Nat.lt_trichotomy (i + b + 2) r with hlt | heq | hgt
  · rw [halfCrtSgn_gt_ge r _ _ (by omega) (by omega), halfCrtSgn_le_lt r _ _ (by omega) (by omega)]
    have hq : 2 * r - 2 - b - (r + 1 + i) = r - 3 - b - i := by omega
    rw [hq]; split <;> omega
  · rw [halfCrtSgn_gt_ge r _ _ (by omega) (by omega), halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
    split
    · omega
    · omega
  · rw [halfCrtSgn_le_lt r _ _ (by omega) (by omega), halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
    have hq : b + 1 - (r - i) = i + b + 1 - r := by omega
    rw [hq]
    split
    · omega
    · split <;> omega

private theorem even_p1_cross_B (r i b : Nat) (hi : i + 1 < r) (hb : b + 1 < r) :
    halfCrtSgn r (r - i) (2 * r - 2 - b) + halfCrtSgn r (r + 1 + i) (b + 1) =
      if i < b + 1 then sgnNat (r - 2 - b + i)
      else if i = b + 1 then 2 * sgnNat (r - 1)
      else sgnNat (r + b - i) := by
  rcases Nat.lt_trichotomy i (b + 1) with hlt | heq | hgt
  · rw [halfCrtSgn_le_lt r _ _ (by omega) (by omega), halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
    have hq : 2 * r - 2 - b - (r - i) = r - 2 - b + i := by omega
    rw [hq]; split <;> omega
  · rw [halfCrtSgn_le_lt r _ _ (by omega) (by omega), halfCrtSgn_gt_lt r _ _ (by omega) (by omega)]
    have hq1 : 2 * r - 2 - b - (r - i) = r - 1 := by omega
    have hq2 : 2 * r + (b + 1) - (r + 1 + i) = r - 1 := by omega
    rw [hq1, hq2]
    split
    · omega
    · omega
  · rw [halfCrtSgn_le_ge r _ _ (by omega) (by omega), halfCrtSgn_gt_lt r _ _ (by omega) (by omega)]
    have hq : 2 * r + (b + 1) - (r + 1 + i) = r + b - i := by omega
    rw [hq]
    split
    · omega
    · split <;> omega

private theorem even_p1_last_row (r b : Nat) (hr : 2 <= r) (hb : b + 1 < r) :
    evenP1HalfCrt r (r - 1) b = kron (r - 1 - (r - 1)) (b + 1) - sgnNat r * kron (r - 1) (b + 1) := by
  unfold evenP1HalfCrt kron
  have hu1 : r - (r - 1) = 1 := by omega
  have hu2 : (r + 1 + (r - 1)) % (2 * r) = 0 := by
    have hsum : r + 1 + (r - 1) = 2 * r := by omega
    rw [hsum, Nat.mod_self]
  rw [hu1, hu2]
  rw [halfCrtSgn_le_lt r 1 (b + 1) (by omega) (by omega)]
  rw [halfCrtSgn_le_lt r 0 (b + 1) (by omega) (by omega)]
  have h01 : sgnNat (b + 1 - 1) + sgnNat (b + 1 - 0) = 0 := sgnNat_opp_sum _ _ (by omega)
  split
  · omega
  · split
    · next hbe =>
      rw [halfCrtSgn_le_lt r 1 (2 * r - 2 - b) (by omega) (by omega)]
      rw [halfCrtSgn_le_ge r 0 (2 * r - 2 - b) (by omega) (by omega)]
      have hs : sgnNat (2 * r - 2 - b - 1) = 0 - sgnNat r := sgnNat_neg_of_mod2 _ _ (by omega)
      omega
    · next hbne =>
      rw [halfCrtSgn_le_ge r 1 (2 * r - 2 - b) (by omega) (by omega)]
      rw [halfCrtSgn_le_ge r 0 (2 * r - 2 - b) (by omega) (by omega)]
      omega

private theorem even_p1_inner (r i b : Nat) (hi : i + 1 < r) (hb : b + 1 < r) :
    (if i + b + 2 < r then sgnNat (r - 3 - b - i)
     else if i + b + 2 = r then 0
     else sgnNat (i + b + 1 - r)) +
    (if i < b + 1 then sgnNat (r - 2 - b + i)
     else if i = b + 1 then 2 * sgnNat (r - 1)
     else sgnNat (r + b - i)) =
    (if r - 1 - i = b + 1 then 1 else 0) - sgnNat r * (if i = b + 1 then 1 else 0) := by
  rcases Nat.lt_trichotomy (i + b + 2) r with hltA | heqA | hgtA <;>
  rcases Nat.lt_trichotomy i (b + 1) with hltB | heqB | hgtB
  · have hs := sgnNat_opp_sum (r - 3 - b - i) (r - 2 - b + i) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_eq_of_mod2 (r - 3 - b - i) r (by omega)
    have h2 := sgnNat_neg_of_mod2 (r - 1) r (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have hs := sgnNat_opp_sum (r - 3 - b - i) (r + b - i) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_even (r - 2 - b + i) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_even (r - 1) (by omega)
    have h2 := sgnNat_odd r (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_even (r + b - i) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have hs := sgnNat_opp_sum (i + b + 1 - r) (r - 2 - b + i) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_eq_of_mod2 (i + b + 1 - r) r (by omega)
    have h2 := sgnNat_neg_of_mod2 (r - 1) r (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have hs := sgnNat_opp_sum (i + b + 1 - r) (r + b - i) (by omega)
    repeat first | (split; omega) | split
    all_goals omega

theorem thm2a_even_k_p1_crt_universal (r i b : Nat) (hr : 2 <= r) (hi : i < r) (hb : b + 1 < r) :
    evenP1HalfCrt r i b = kron (r - 1 - i) (b + 1) - sgnNat r * kron i (b + 1) := by
  rcases Nat.lt_trichotomy i (r - 1) with hi' | hil | himp
  · unfold evenP1HalfCrt kron
    have hmod : (r + 1 + i) % (2 * r) = r + 1 + i := Nat.mod_eq_of_lt (by omega)
    rw [hmod]
    have hrearr :
        halfCrtSgn r (r - i) (b + 1) + halfCrtSgn r (r - i) (2 * r - 2 - b) +
        halfCrtSgn r (r + 1 + i) (b + 1) + halfCrtSgn r (r + 1 + i) (2 * r - 2 - b) =
        (halfCrtSgn r (r - i) (b + 1) + halfCrtSgn r (r + 1 + i) (2 * r - 2 - b)) +
        (halfCrtSgn r (r - i) (2 * r - 2 - b) + halfCrtSgn r (r + 1 + i) (b + 1)) := by omega
    rw [hrearr, even_p1_diag_A r i b (by omega) hb, even_p1_cross_B r i b (by omega) hb]
    exact even_p1_inner r i b (by omega) hb
  · subst hil; exact even_p1_last_row r b hr hb
  · omega

private theorem even_p0_diag_A (r i b : Nat) (hi : i < r) (hb : b + 1 < r) :
    halfCrtSgn r (r - i) b + halfCrtSgn r (r + i) (2 * r - 2 - b) =
      if i + b + 1 < r then sgnNat (r - 2 - b - i)
      else if i + b + 1 = r then 0
      else sgnNat (i + b - r) := by
  rcases Nat.lt_trichotomy (i + b + 1) r with hlt | heq | hgt
  · rw [halfCrtSgn_gt_ge r _ _ (by omega) (by omega), halfCrtSgn_le_lt r _ _ (by omega) (by omega)]
    have hq : 2 * r - 2 - b - (r + i) = r - 2 - b - i := by omega
    rw [hq]; split <;> omega
  · rw [halfCrtSgn_gt_ge r _ _ (by omega) (by omega), halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
    split
    · omega
    · omega
  · rw [halfCrtSgn_le_lt r _ _ (by omega) (by omega), halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
    have hq : b - (r - i) = i + b - r := by omega
    rw [hq]
    split
    · omega
    · split <;> omega

private theorem even_p0_cross_B (r i b : Nat) (hi : i < r) (hb : b + 1 < r) :
    halfCrtSgn r (r - i) (2 * r - 2 - b) + halfCrtSgn r (r + i) b =
      if i < b + 1 then sgnNat (r - 2 - b + i)
      else if i = b + 1 then 2 * sgnNat (r - 1)
      else sgnNat (r + b - i) := by
  rcases Nat.lt_trichotomy i (b + 1) with hlt | heq | hgt
  · rw [halfCrtSgn_le_lt r _ _ (by omega) (by omega), halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
    have hq : 2 * r - 2 - b - (r - i) = r - 2 - b + i := by omega
    rw [hq]; split <;> omega
  · rw [halfCrtSgn_le_lt r _ _ (by omega) (by omega), halfCrtSgn_gt_lt r _ _ (by omega) (by omega)]
    have hq1 : 2 * r - 2 - b - (r - i) = r - 1 := by omega
    have hq2 : 2 * r + b - (r + i) = r - 1 := by omega
    rw [hq1, hq2]
    split
    · omega
    · omega
  · rw [halfCrtSgn_le_ge r _ _ (by omega) (by omega), halfCrtSgn_gt_lt r _ _ (by omega) (by omega)]
    have hq : 2 * r + b - (r + i) = r + b - i := by omega
    rw [hq]
    split
    · omega
    · split <;> omega

private theorem sgnNat_mul_self_pair (r i b : Nat) :
    sgnNat (r + i) * sgnNat (b + 1) = sgnNat (r + i + b + 1) := by
  rcases Nat.mod_two_eq_zero_or_one (r + i) with h1 | h1 <;>
  rcases Nat.mod_two_eq_zero_or_one (b + 1) with h2 | h2
  · rw [sgnNat_even _ h1, sgnNat_even _ h2, sgnNat_even _ (by omega)]; rfl
  · rw [sgnNat_even _ h1, sgnNat_odd _ h2, sgnNat_odd _ (by omega)]; rfl
  · rw [sgnNat_odd _ h1, sgnNat_even _ h2, sgnNat_odd _ (by omega)]; rfl
  · rw [sgnNat_odd _ h1, sgnNat_odd _ h2, sgnNat_even _ (by omega)]; rfl

private theorem sgnNat_mul_r (r i : Nat) :
    sgnNat (r + i) * sgnNat r = sgnNat i := by
  rcases Nat.mod_two_eq_zero_or_one r with h1 | h1 <;>
  rcases Nat.mod_two_eq_zero_or_one i with h2 | h2
  · rw [sgnNat_even _ (by omega), sgnNat_even _ h1, sgnNat_even _ h2]; rfl
  · rw [sgnNat_odd _ (by omega), sgnNat_even _ h1, sgnNat_odd _ h2]; rfl
  · rw [sgnNat_odd _ (by omega), sgnNat_odd _ h1, sgnNat_even _ h2]; rfl
  · rw [sgnNat_even _ (by omega), sgnNat_odd _ h1, sgnNat_odd _ h2]; rfl

private theorem even_p0_inner (r i b : Nat) (hi : i < r) (hb : b + 1 < r) :
    (if i + b + 1 < r then sgnNat (r - 2 - b - i)
     else if i + b + 1 = r then 0
     else sgnNat (i + b - r)) +
    (if i < b + 1 then sgnNat (r - 2 - b + i)
     else if i = b + 1 then 2 * sgnNat (r - 1)
     else sgnNat (r + b - i)) =
    (if r - i = b + 1 then 1 else 0) - sgnNat r * (if i = b + 1 then 1 else 0) -
      2 * sgnNat (r + i + b + 1) := by
  rcases Nat.lt_trichotomy (i + b + 1) r with hltA | heqA | hgtA <;>
  rcases Nat.lt_trichotomy i (b + 1) with hltB | heqB | hgtB
  · have h1 := sgnNat_neg_of_mod2 (r - 2 - b - i) (r + i + b + 1) (by omega)
    have h2 := sgnNat_neg_of_mod2 (r - 2 - b + i) (r + i + b + 1) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_neg_of_mod2 (r - 2 - b - i) r (by omega)
    have h2 := sgnNat_neg_of_mod2 (r - 1) r (by omega)
    have h3 := sgnNat_eq_of_mod2 (r + i + b + 1) r (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_neg_of_mod2 (r - 2 - b - i) (r + i + b + 1) (by omega)
    have h2 := sgnNat_neg_of_mod2 (r + b - i) (r + i + b + 1) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_odd (r - 2 - b + i) (by omega)
    have h2 := sgnNat_even (r + i + b + 1) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_odd (r - 1) (by omega)
    have h2 := sgnNat_even r (by omega)
    have h3 := sgnNat_even (r + i + b + 1) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_odd (r + b - i) (by omega)
    have h2 := sgnNat_even (r + i + b + 1) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_neg_of_mod2 (i + b - r) (r + i + b + 1) (by omega)
    have h2 := sgnNat_neg_of_mod2 (r - 2 - b + i) (r + i + b + 1) (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_neg_of_mod2 (i + b - r) r (by omega)
    have h2 := sgnNat_neg_of_mod2 (r - 1) r (by omega)
    have h3 := sgnNat_eq_of_mod2 (r + i + b + 1) r (by omega)
    repeat first | (split; omega) | split
    all_goals omega
  · have h1 := sgnNat_neg_of_mod2 (i + b - r) (r + i + b + 1) (by omega)
    have h2 := sgnNat_neg_of_mod2 (r + b - i) (r + i + b + 1) (by omega)
    repeat first | (split; omega) | split
    all_goals omega

theorem thm2b_even_k_p0_crt_universal (r i b : Nat) (hr : 1 <= r) (hi : i <= r) (hb : b < r) :
    evenP0HalfCrt r i b =
      kron (r - i) (b + 1) - sgnNat r * kron i (b + 1) - sgnNat (r + i) * zPlusEven r b := by
  unfold evenP0HalfCrt zPlusEven
  split
  · next hbm =>
    simp only [hbm]
    rw [sgnNat_mul_r r i]
    unfold kron
    rcases Nat.lt_trichotomy i r with hi' | hir | himp
    · have hmod : (r + i) % (2 * r) = r + i := Nat.mod_eq_of_lt (by omega)
      rw [hmod]
      rcases Nat.lt_trichotomy i 1 with hi0 | hi1 | hi_gt
      · have hiz : i = 0 := by omega
        subst hiz
        rw [halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
        rw [halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
        rw [sgnNat_even 0 (by omega)]
        split <;> split <;> omega
      · rw [halfCrtSgn_le_lt r _ _ (by omega) (by omega)]
        rw [halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
        have h1 := sgnNat_neg_of_mod2 (r - 1 - (r - i)) i (by omega)
        split <;> split <;> omega
      · rw [halfCrtSgn_le_lt r _ _ (by omega) (by omega)]
        rw [halfCrtSgn_gt_ge r _ _ (by omega) (by omega)]
        have h1 := sgnNat_neg_of_mod2 (r - 1 - (r - i)) i (by omega)
        split <;> split <;> omega
    · rw [hir]
      have hu1 : r - r = 0 := by omega
      have hu2 : (r + r) % (2 * r) = 0 := by
        have hs : r + r = 2 * r := by omega
        rw [hs, Nat.mod_self]
      rw [hu1, hu2, halfCrtSgn_le_lt r 0 (r - 1) (by omega) (by omega)]
      have h1 := sgnNat_neg_of_mod2 (r - 1 - 0) r (by omega)
      split <;> split <;> omega
    · omega
  · next hbnm =>
    have hb' : b + 1 < r := by omega
    have hmul : sgnNat (r + i) * (2 * sgnNat (b + 1)) = 2 * sgnNat (r + i + b + 1) := by
      rw [← Int.mul_assoc, Int.mul_comm (sgnNat (r + i)) 2, Int.mul_assoc, sgnNat_mul_self_pair]
    rw [hmul]
    unfold kron
    rcases Nat.lt_trichotomy i r with hi' | hir | himp
    · have hmod : (r + i) % (2 * r) = r + i := Nat.mod_eq_of_lt (by omega)
      rw [hmod]
      have hrearr :
          halfCrtSgn r (r - i) b + halfCrtSgn r (r - i) (2 * r - 2 - b) +
          halfCrtSgn r (r + i) b + halfCrtSgn r (r + i) (2 * r - 2 - b) =
          (halfCrtSgn r (r - i) b + halfCrtSgn r (r + i) (2 * r - 2 - b)) +
          (halfCrtSgn r (r - i) (2 * r - 2 - b) + halfCrtSgn r (r + i) b) := by omega
      rw [hrearr, even_p0_diag_A r i b hi' hb', even_p0_cross_B r i b hi' hb']
      exact even_p0_inner r i b hi' hb'
    · rw [hir]
      have hu1 : r - r = 0 := by omega
      have hu2 : (r + r) % (2 * r) = 0 := by
        have hs : r + r = 2 * r := by omega
        rw [hs, Nat.mod_self]
      rw [hu1, hu2]
      rw [halfCrtSgn_le_lt r 0 b (by omega) (by omega)]
      rw [halfCrtSgn_le_ge r 0 (2 * r - 2 - b) (by omega) (by omega)]
      have h1 := sgnNat_neg_of_mod2 (b - 0) (r + r + b + 1) (by omega)
      split <;> split <;> omega
    · omega

/-! ### Part 3: Universal Sign-Parity Identities & `k = 4` Even-`n` Closed-Form SNF Laws -/

/-- Determinant of a `2 x 2` integer matrix. -/
def det2 (a b c d : Int) : Int := a * d - b * c

private theorem k4_det_identities (z : Int) :
    det2 (1 + z) (-2 * z) (-z) (1 + 2 * z) = 3 * z + 1 ∧
    det2 (1 + z) (-1 - 2 * z) (-z) (1 + 2 * z) = 2 * z + 1 ∧
    det2 (1 + z) (-1 - 2 * z) (-z) (2 + 2 * z) = 3 * z + 2 ∧
    det2 (1 + z) (-1 - 2 * z) (-1 - z) (2 + 2 * z) = z + 1 ∧
    det2 (1 + z) (-2 - 2 * z) (-1 - z) (2 + 2 * z) = 0 ∧
    det2 (1 + z) (-3 - 2 * z) (-1 - z) (2 + 2 * z) = -(z + 1) := by
  unfold det2
  have h2z : z * (2 * z) = 2 * (z * z) := by
    rw [← Int.mul_assoc, Int.mul_comm z 2, Int.mul_assoc]
  have h2z' : 2 * z * z = 2 * (z * z) := Int.mul_assoc 2 z z
  have h1 : (1 + z) * (1 + 2 * z) = 1 + 3 * z + 2 * (z * z) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, h2z]; omega
  have h2 : (-2 * z) * (-z) = 2 * (z * z) := by
    rw [Int.mul_neg, Int.neg_mul, Int.neg_mul, Int.neg_neg, h2z']
  have h3 : (-1 - 2 * z) * (-z) = z + 2 * (z * z) := by
    rw [Int.sub_mul, Int.mul_neg, Int.neg_mul, Int.one_mul, Int.neg_neg, Int.mul_neg, h2z']; omega
  have h4 : (1 + z) * (2 + 2 * z) = 2 + 4 * z + 2 * (z * z) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, h2z]; omega
  have h5 : (-1 - 2 * z) * (-1 - z) = 1 + 3 * z + 2 * (z * z) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, h2z']; omega
  have h6 : (-2 - 2 * z) * (-1 - z) = 2 + 4 * z + 2 * (z * z) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, h2z']; omega
  have h7 : (-3 - 2 * z) * (-1 - z) = 3 + 5 * z + 2 * (z * z) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, h2z']; omega
  refine ⟨by omega, by omega, by omega, by omega, by omega, by omega⟩

theorem thm3_sign_parities_and_k4_snf_universal (r t : Nat) :
    (r + r * (r - 1) / 2) % 2 = (r * (r + 1) / 2) % 2 ∧
    (r + r * r + r * (r + 1) / 2) % 2 = (r * (r + 1) / 2) % 2 ∧
    det2 (1 + t) (-2 * (t : Int)) (-(t : Int)) (1 + 2 * (t : Int)) = 3 * (t : Int) + 1 ∧
    det2 (1 + t) (-1 - 2 * (t : Int)) (-(t : Int)) (1 + 2 * (t : Int)) = 2 * (t : Int) + 1 ∧
    det2 (1 + t) (-1 - 2 * (t : Int)) (-(t : Int)) (2 + 2 * (t : Int)) = 3 * (t : Int) + 2 ∧
    det2 (1 + t) (-1 - 2 * (t : Int)) (-1 - (t : Int)) (2 + 2 * (t : Int)) = (t : Int) + 1 ∧
    det2 (1 + t) (-2 - 2 * (t : Int)) (-1 - (t : Int)) (2 + 2 * (t : Int)) = 0 ∧
    det2 (1 + t) (-3 - 2 * (t : Int)) (-1 - (t : Int)) (2 + 2 * (t : Int)) = -((t : Int) + 1) ∧
    ((1 + (t : Int)) + (-(t : Int)) = 1) ∧
    ((-1 - 2 * (t : Int)) + (2 + 2 * (t : Int)) = 1) ∧
    ((-3 - 2 * (t : Int)) + (2 + 2 * (t : Int)) = -1) ∧
    ((-2 - 2 * (t : Int)) = -2 * ((t : Int) + 1) ∧ (2 + 2 * (t : Int)) = 2 * ((t : Int) + 1)) := by
  have hk := k4_det_identities (t : Int)
  refine ⟨?_, ?_, hk.1, hk.2.1, hk.2.2.1, hk.2.2.2.1, hk.2.2.2.2.1, hk.2.2.2.2.2,
          by omega, by omega, by omega, ⟨by omega, by omega⟩⟩
  · have h1 : r * (r + 1) = r * (r - 1) + 2 * r := by
      cases r with
      | zero => rfl
      | succ m =>
        have h : (m + 1) * (m + 2) = (m + 1) * m + 2 * (m + 1) := by
          rw [Nat.mul_add, Nat.mul_add]; omega
        simpa [Nat.succ_sub_one] using h
    omega
  · have hev : (r + r * r) % 2 = 0 := by
      rcases Nat.mod_two_eq_zero_or_one r with h | h
      · have h2 : (r * r) % 2 = 0 := by rw [Nat.mul_mod, h]
        omega
      · have h2 : (r * r) % 2 = 1 := by rw [Nat.mul_mod, h]
        omega
    omega

/-! ### Part 4: Zero-Axiom Kernel Certificates -/

theorem thm4_finite_symmetric_and_snf_certificates :
    oddBorderCrt 1 0 0 = 0 ∧
    oddCoreCrt 1 0 0 0 = -2 ∧
    oddCoreCrt 2 1 1 1 = -2 ∧
    evenP1HalfCrt 2 0 0 = 1 ∧
    evenP1HalfCrt 2 1 0 = -1 ∧
    evenP0HalfCrt 2 0 0 = 2 ∧
    evenP0HalfCrt 2 0 1 = 0 ∧
    evenP0HalfCrt 3 1 0 = 3 := by
  decide

#print axioms thm1_odd_k_symmetric_crt_universal
#print axioms thm2a_even_k_p1_crt_universal
#print axioms thm2b_even_k_p0_crt_universal
#print axioms thm3_sign_parities_and_k4_snf_universal
#print axioms thm4_finite_symmetric_and_snf_certificates

end AirrF81
