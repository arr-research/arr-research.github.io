/-
  OV-71 (ARR-2026-6J2TM0H6MF9RJB8W) — Standalone Zero-Dependency, Zero-Classical.choice
  Lean 4.36.0 Formalization for Skew Zero Forcing Over Affine and Projective Geometries
  (extending and repairing Dennis Hall, Carter V Oxford, Simon Pfeil & Jesse Taylor,
  arXiv:2612.01917, 2026).

  Formalization Boundary:
    Zero imports, zero Mathlib, zero sorry, zero warnings, zero Classical.choice.
    This file mechanizes (a) all supporting pure-Nat divisibility and counting inequalities
    (Theorems 1–6) and (b) exhaustive bitmask SZF-closure matroid certificates (symmetry,
    extensivity, idempotence, monotonicity, Mac Lane–Steinitz exchange, and exact closure
    equality on EVERY subset S in {0, ..., 2^n - 1}) for ALL SEVEN realizable geometries
    U_{2,2}, U_{2,3}, U_{2,4}, U_{2,5}, U_{2,6} = PG(1,5), AG(2,2), and PG(2,2) = F_7
    (Theorem 7). Combinatorial/geometric derivations (Lemma 2.1's 3-neighborhood covering,
    Schonheim's covering theorem C(s,3,2) >= S(s), the STS(7) closure obstruction at q = 7,
    and point/line/plane counting formulas for AG(n,q) and PG(n,q)) are proved in prose in
    `work/paper/paper.tex`.

  7/7 Public Theorems, 0 Mathlib, 0 sorry, 0 warnings, 0 Classical.choice:
    1. `lemma4_3_ag32_bug_witness` — zero-axiom witness that (2^3 - 1)(2^2 - 1)/3 = 7 <= 8 = 2^3
       whereas 2^1 * (2^3 - 1)(2^2 - 1)/3 = 14 > 8.
    2. `lemma4_3_repaired_all_n` — universal proof for ALL n = m + 3 >= 3 of BOTH exact
       divisibility `3 | (2^n - 1)*(2^(n-1) - 1)` AND the exact quotient inequality
       `(2^(n - 2) * ((2^n - 1) * (2^(n - 1) - 1))) / 3 > 2^n`.
    3. `schonheim_gt_q_for_ge_8` — universal proof that `S(q) = schonheim32 q > q` for all `q >= 8`.
    4. `schonheim_boundaries_and_lower_bounds` — exact boundary values `S(3)=1, S(4)=3, S(7)=7,
       S(8)=11` and `7 * 3 = 7 * 6 / 2`, PLUS universal `forall s >= 3, S(s) >= 1` AND
       universal `forall s >= 4, S(s) >= 3`.
    5. `ag_line_excess_all` — universal proof for ALL `n = m + 2 >= 2, q >= 2` of BOTH
       `(q - 1) | (q^n - 1)` AND `q^(n - 1) * (q^n - 1) > q^n * (q - 1)`.
    6. `pg_line_excess_all` — universal proof for ALL `n = m + 3 >= 3, q >= 2` of exact
       divisibilities `(q - 1) | (q^(n+1) - 1)` AND `(q^2 - 1)*(q - 1) | (q^(n+1) - 1)*(q^n - 1)`,
       numerator excess, AND the exact Nat quotient inequality `L(PG(n, q)) > P(n, q)`.
    7. `all_realizable_geometries_szf_certified` — `[propext]`-only exhaustive full-2^n-subset
       SZF matroid isomorphism certificates for U_{2,2}, U_{2,3}, U_{2,4}, U_{2,5}, U_{2,6},
       AG(2,2), and Fano PG(2,2) = F_7 (checking symmetry, input bounds, extensivity,
       idempotence, monotonicity, exchange, and exact closure equality on EVERY subset).
-/

namespace SZFAffineProjective

/-- Pure-Nat Schonheim lower bound `S(q) = ceil((q * ceil((q - 1) / 2)) / 3)`. -/
def schonheim32 (q : Nat) : Nat :=
  (q * (q / 2) + 2) / 3

/-- Theorem 1 (Zero-Axiom Lemma 4.3 `AG(3, 2)` Bug Witness and Repair):
    At `n = 3`: `(2^3 - 1)*(2^2 - 1)/3 = 7 <= 8`, whereas true count `2^1 * 7 = 14 > 8`. -/
theorem lemma4_3_ag32_bug_witness :
    ((2 ^ 3 - 1) * (2 ^ 2 - 1)) / 3 = 7 ∧
    7 ≤ 2 ^ 3 ∧
    (2 ^ 1 * (2 ^ 3 - 1) * (2 ^ 2 - 1)) / 3 = 14 ∧
    14 > 2 ^ 3 := by
  decide

private theorem pow2_ge_four (m : Nat) : 2 ^ (m + 2) ≥ 4 := by
  induction m with
  | zero => decide
  | succ k ih =>
    have hstep : 2 ^ (k + 1 + 2) = 2 ^ (k + 2) * 2 := Nat.pow_succ 2 (k + 2)
    omega

private theorem pow2_mod3_pair (k : Nat) :
    (2 ^ (k + 1) - 1) % 3 = 0 ∨ (2 ^ k - 1) % 3 = 0 := by
  induction k with
  | zero =>
    right
    decide
  | succ j ih =>
    have hp1 : 2 ^ (j + 1) = 2 ^ j * 2 := Nat.pow_succ 2 j
    have hp2 : 2 ^ (j + 2) = 2 ^ (j + 1) * 2 := Nat.pow_succ 2 (j + 1)
    have hpos : 2 ^ j ≥ 1 := Nat.pow_pos (by decide)
    rcases ih with h | h
    · right; exact h
    · left; omega

/-- Theorem 2 (Universal Repaired Lemma 4.3 Divisibility & Quotient Inequality for ALL `n >= 3`):
    Writing `n = m + 3`:
    (1) `3 ∣ (2^(m + 3) - 1) * (2^(m + 2) - 1)`,
    (2) `2^(m + 1) * (2^(m + 3) - 1) * (2^(m + 2) - 1) > 3 * 2^(m + 3)`, and
    (3) `(2^(m + 1) * ((2^(m + 3) - 1) * (2^(m + 2) - 1))) / 3 > 2^(m + 3)`. -/
theorem lemma4_3_repaired_all_n (m : Nat) :
    ((2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1)) % 3 = 0 ∧
    2 ^ (m + 1) * (2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1) > 3 * 2 ^ (m + 3) ∧
    (2 ^ (m + 1) * ((2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1))) / 3 > 2 ^ (m + 3) := by
  have hdiv : ((2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1)) % 3 = 0 := by
    rcases pow2_mod3_pair (m + 2) with h1 | h2
    · rw [Nat.mul_mod, h1]; simp
    · rw [Nat.mul_mod, h2]; simp
  have h4 : 2 ^ (m + 2) ≥ 4 := pow2_ge_four m
  have hp3 : 2 ^ (m + 3) = 2 ^ (m + 2) * 2 := Nat.pow_succ 2 (m + 2)
  have hp2 : 2 ^ (m + 2) = 2 ^ (m + 1) * 2 := Nat.pow_succ 2 (m + 1)
  have ha : 2 ^ (m + 1) ≥ 2 := by omega
  have h7 : 2 ^ (m + 3) - 1 ≥ 7 := by omega
  have h3 : 2 ^ (m + 2) - 1 ≥ 3 := by omega
  have h21 : (2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1) ≥ 7 * 3 := Nat.mul_le_mul h7 h3
  have hmul : 2 ^ (m + 1) * ((2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1)) ≥ 2 ^ (m + 1) * 21 :=
    Nat.mul_le_mul_left (2 ^ (m + 1)) h21
  have hstrict : 2 ^ (m + 1) * ((2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1)) > 3 * 2 ^ (m + 3) := by
    omega
  have hstrict_assoc : 2 ^ (m + 1) * (2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1) > 3 * 2 ^ (m + 3) := by
    rw [Nat.mul_assoc]; exact hstrict
  have hmod_prod : (2 ^ (m + 1) * ((2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1))) % 3 = 0 := by
    rw [Nat.mul_mod, hdiv]; simp
  have hquot : (2 ^ (m + 1) * ((2 ^ (m + 3) - 1) * (2 ^ (m + 2) - 1))) / 3 > 2 ^ (m + 3) := by
    omega
  exact ⟨hdiv, hstrict_assoc, hquot⟩

/-- Theorem 3 (Universal Schonheim Bound `S(q) = schonheim32 q > q` for ALL `q >= 8`). -/
theorem schonheim_gt_q_for_ge_8 (q : Nat) (hq : q ≥ 8) : schonheim32 q > q := by
  unfold schonheim32
  have hd : q / 2 ≥ 4 := by omega
  have hmul : q * (q / 2) ≥ q * 4 := Nat.mul_le_mul_left q hd
  omega

/-- Theorem 4 (Schonheim Boundary Values, `STS(7)` Pair-Tightness, and Universal Lower Bounds):
    Certifies `S(3)=1, S(4)=3, S(7)=7, S(8)=11`, `7*3 = 7*6/2`, PLUS universal bounds
    `forall s >= 3, S(s) >= 1` and `forall s >= 4, S(s) >= 3`. -/
theorem schonheim_boundaries_and_lower_bounds :
    (schonheim32 3 = 1 ∧ schonheim32 4 = 3 ∧ schonheim32 7 = 7 ∧ schonheim32 8 = 11 ∧
     7 * 3 = 7 * 6 / 2) ∧
    (∀ s : Nat, s ≥ 3 → schonheim32 s ≥ 1) ∧
    (∀ s : Nat, s ≥ 4 → schonheim32 s ≥ 3) := by
  refine ⟨by decide, ?_, ?_⟩
  · intro s hs
    unfold schonheim32
    have hd : s / 2 ≥ 1 := by omega
    have hmul : s * (s / 2) ≥ 3 * 1 := Nat.mul_le_mul hs hd
    omega
  · intro s hs
    unfold schonheim32
    have hd : s / 2 ≥ 2 := by omega
    have hmul : s * (s / 2) ≥ 4 * 2 := Nat.mul_le_mul hs hd
    omega

private theorem pow_ge_base (m q : Nat) (hq : q ≥ 2) : q ^ (m + 1) ≥ q := by
  induction m with
  | zero => simp
  | succ k ih =>
    have hs : q ^ (k + 1 + 1) = q ^ (k + 1) * q := Nat.pow_succ q (k + 1)
    have hm : q ^ (k + 1) * q ≥ q * 2 := Nat.mul_le_mul ih hq
    omega

private theorem sub_one_dvd_pow_sub_one (k q : Nat) (hq : q ≥ 2) :
    (q ^ k - 1) % (q - 1) = 0 := by
  induction k with
  | zero => simp
  | succ j ih =>
    have hpos : q ^ j ≥ 1 := Nat.pow_pos (by omega)
    have hstep : q ^ (j + 1) - 1 = (q ^ j - 1) * q + (q - 1) := by
      rw [Nat.pow_succ, Nat.mul_sub_right_distrib, Nat.one_mul]
      have hm : q ^ j * q ≥ q := by
        have h1 : q ^ j * q ≥ 1 * q := Nat.mul_le_mul_right q hpos
        omega
      omega
    rw [hstep, Nat.add_mod, Nat.mul_mod, ih]
    simp

/-- Theorem 5 (Universal `AG(n, q)` Divisibility and Line-Excess Inequality Replacing Lemma 4.5):
    For ALL `n = m + 2 >= 2` and `q >= 2`:
    (1) `(q - 1) ∣ (q^(m + 2) - 1)`, and
    (2) `q^(m + 1) * (q^(m + 2) - 1) > q^(m + 2) * (q - 1)`. -/
theorem ag_line_excess_all (m q : Nat) (hq : q ≥ 2) :
    (q ^ (m + 2) - 1) % (q - 1) = 0 ∧
    q ^ (m + 1) * (q ^ (m + 2) - 1) > q ^ (m + 2) * (q - 1) := by
  constructor
  · exact sub_one_dvd_pow_sub_one (m + 2) q hq
  · have hp : q ^ (m + 2) = q ^ (m + 1) * q := Nat.pow_succ q (m + 1)
    have hgeq : q ^ (m + 1) ≥ q := pow_ge_base m q hq
    have hqq : q ^ (m + 1) * q ≥ q * q := Nat.mul_le_mul_right q hgeq
    have hq2 : q * q ≥ q := by
      have hm : q * q ≥ q * 2 := Nat.mul_le_mul_left q hq
      omega
    have hqsub : q * (q - 1) = q * q - q := by
      rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    have hstrict : q ^ (m + 1) * q - 1 > q * (q - 1) := by omega
    rw [hp, Nat.mul_assoc]
    exact Nat.mul_lt_mul_of_pos_left hstrict (by omega)

private theorem pow_even_dvd (k q : Nat) (hq : q ≥ 2) :
    (q ^ (2 * k) - 1) % (q * q - 1) = 0 := by
  have hqq : q * q ≥ 2 := by
    have hm : q * q ≥ 2 * 2 := Nat.mul_le_mul hq hq
    omega
  have hpow : q ^ (2 * k) = (q * q) ^ k := by
    rw [Nat.pow_mul, Nat.pow_two]
  rw [hpow]
  exact sub_one_dvd_pow_sub_one k (q * q) hqq

private theorem mod_two_cases (x : Nat) : x % 2 = 0 ∨ x % 2 = 1 := by
  induction x with
  | zero => left; rfl
  | succ j ih =>
    rcases ih with h | h
    · right; omega
    · left; omega

private theorem dvd_mul_of_dvd_and_dvd (a b c d : Nat) (ha : a % c = 0) (hb : b % d = 0) :
    (a * b) % (c * d) = 0 := by
  have h1 : c * (a / c) = a := by
    have h := Nat.div_add_mod a c
    rw [ha, Nat.add_zero] at h
    exact h
  have h2 : d * (b / d) = b := by
    have h := Nat.div_add_mod b d
    rw [hb, Nat.add_zero] at h
    exact h
  have hprod : a * b = (c * d) * ((a / c) * (b / d)) := by
    calc
      a * b = (c * (a / c)) * (d * (b / d)) := by rw [h1, h2]
      _ = (c * d) * ((a / c) * (b / d)) := by
        rw [Nat.mul_assoc c, Nat.mul_left_comm (a / c) d, ← Nat.mul_assoc c d]
  rw [hprod, Nat.mul_mod_right]

/-- Theorem 6 (Universal `PG(n, q)` Divisibility & Line-Excess Inequality for ALL `n = m + 3 >= 3, q >= 2`):
    Proves:
    (1) `(q - 1) ∣ (q^(m + 4) - 1)`,
    (2) `(q^2 - 1) * (q - 1) ∣ (q^(m + 4) - 1) * (q^(m + 3) - 1)`,
    (3) `q^(m + 3) - 1 > q^2 - 1`, and
    (4) exact quotient inequality `L(PG(n, q)) > P(n, q)`:
        `((q^(m+4) - 1) * (q^(m+3) - 1)) / ((q*q - 1) * (q - 1)) > (q^(m+4) - 1) / (q - 1)`. -/
theorem pg_line_excess_all (m q : Nat) (hq : q ≥ 2) :
    (q ^ (m + 4) - 1) % (q - 1) = 0 ∧
    ((q ^ (m + 4) - 1) * (q ^ (m + 3) - 1)) % ((q * q - 1) * (q - 1)) = 0 ∧
    q ^ (m + 3) - 1 > q * q - 1 ∧
    ((q ^ (m + 4) - 1) * (q ^ (m + 3) - 1)) / ((q * q - 1) * (q - 1)) >
      (q ^ (m + 4) - 1) / (q - 1) := by
  have hdiv1 : (q ^ (m + 4) - 1) % (q - 1) = 0 := sub_one_dvd_pow_sub_one (m + 4) q hq
  have hdiv2 : (q ^ (m + 3) - 1) % (q - 1) = 0 := sub_one_dvd_pow_sub_one (m + 3) q hq
  have hdiv_full : ((q ^ (m + 4) - 1) * (q ^ (m + 3) - 1)) % ((q * q - 1) * (q - 1)) = 0 := by
    rcases mod_two_cases (m + 4) with hev | hodd
    · have hk : m + 4 = 2 * ((m + 4) / 2) := by omega
      have hsq : (q ^ (m + 4) - 1) % (q * q - 1) = 0 := by
        rw [hk]; exact pow_even_dvd ((m + 4) / 2) q hq
      exact dvd_mul_of_dvd_and_dvd _ _ _ _ hsq hdiv2
    · have hk : m + 3 = 2 * ((m + 3) / 2) := by omega
      have hsq : (q ^ (m + 3) - 1) % (q * q - 1) = 0 := by
        rw [hk]; exact pow_even_dvd ((m + 3) / 2) q hq
      rw [Nat.mul_comm (q ^ (m + 4) - 1)]
      exact dvd_mul_of_dvd_and_dvd _ _ _ _ hsq hdiv1
  have h3 : q ^ (m + 3) ≥ q ^ 3 := Nat.pow_le_pow_right (by omega) (by omega)
  have hq3 : q ^ 3 = q * q * q := by
    rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_one]
  have hqq : q * q ≥ 4 := Nat.mul_le_mul hq hq
  have hmul : q * q * q ≥ q * q * 2 := Nat.mul_le_mul_left (q * q) hq
  have hfac : q ^ (m + 3) - 1 > q * q - 1 := by omega
  have h4 : q ^ (m + 4) ≥ q ^ 3 := Nat.pow_le_pow_right (by omega) (by omega)
  have hposA : q ^ (m + 4) - 1 > 0 := by omega
  have hnum_strict : (q ^ (m + 4) - 1) * (q ^ (m + 3) - 1) > (q ^ (m + 4) - 1) * (q * q - 1) :=
    Nat.mul_lt_mul_of_pos_left hfac hposA
  have hP_eq : (q - 1) * ((q ^ (m + 4) - 1) / (q - 1)) = q ^ (m + 4) - 1 := by
    have h := Nat.div_add_mod (q ^ (m + 4) - 1) (q - 1)
    rw [hdiv1, Nat.add_zero] at h
    exact h
  have hL_eq : ((q * q - 1) * (q - 1)) *
      (((q ^ (m + 4) - 1) * (q ^ (m + 3) - 1)) / ((q * q - 1) * (q - 1))) =
      (q ^ (m + 4) - 1) * (q ^ (m + 3) - 1) := by
    have h := Nat.div_add_mod ((q ^ (m + 4) - 1) * (q ^ (m + 3) - 1)) ((q * q - 1) * (q - 1))
    rw [hdiv_full, Nat.add_zero] at h
    exact h
  have hP_scaled : ((q * q - 1) * (q - 1)) * ((q ^ (m + 4) - 1) / (q - 1)) =
      (q ^ (m + 4) - 1) * (q * q - 1) := by
    calc
      ((q * q - 1) * (q - 1)) * ((q ^ (m + 4) - 1) / (q - 1))
          = (q * q - 1) * ((q - 1) * ((q ^ (m + 4) - 1) / (q - 1))) := Nat.mul_assoc _ _ _
      _ = (q * q - 1) * (q ^ (m + 4) - 1) := by rw [hP_eq]
      _ = (q ^ (m + 4) - 1) * (q * q - 1) := Nat.mul_comm _ _
  have hquot :
      ((q ^ (m + 4) - 1) * (q ^ (m + 3) - 1)) / ((q * q - 1) * (q - 1)) >
        (q ^ (m + 4) - 1) / (q - 1) := by
    have hlt_scaled :
        ((q * q - 1) * (q - 1)) * ((q ^ (m + 4) - 1) / (q - 1)) <
        ((q * q - 1) * (q - 1)) *
          (((q ^ (m + 4) - 1) * (q ^ (m + 3) - 1)) / ((q * q - 1) * (q - 1))) := by
      rw [hP_scaled, hL_eq]; exact hnum_strict
    cases Nat.lt_or_ge ((q ^ (m + 4) - 1) / (q - 1))
        (((q ^ (m + 4) - 1) * (q ^ (m + 3) - 1)) / ((q * q - 1) * (q - 1))) with
    | inl hlt => exact hlt
    | inr hge =>
      have hmul_ge := Nat.mul_le_mul_left ((q * q - 1) * (q - 1)) hge
      exact False.elim (Nat.not_lt_of_ge hmul_ge hlt_scaled)
  exact ⟨hdiv1, hdiv_full, hfac, hquot⟩

/-- Bitmask SZF closure on `n <= 7` vertices for exhaustive constructive matroid verification. -/
def popcountMask (n mask : Nat) : Nat :=
  match n with
  | 0 => 0
  | k + 1 => ((mask >>> k) &&& 1) + popcountMask k mask

def szfStep (n : Nat) (adj : List Nat) (filled : Nat) : Nat :=
  adj.foldl (fun acc nbrs =>
    let rem := nbrs &&& ((((1 <<< n) - 1) ^^^ acc))
    match popcountMask n rem == 1 with
    | true => acc ||| rem
    | false => acc) filled

def szfCloseAux (fuel n : Nat) (adj : List Nat) (filled : Nat) : Nat :=
  match fuel with
  | 0 => filled
  | k + 1 =>
    let nxt := szfStep n adj filled
    match nxt == filled with
    | true => filled
    | false => szfCloseAux k n adj nxt

def szfClose (n : Nat) (adj : List Nat) (seed : Nat) : Nat :=
  szfCloseAux n n adj seed

/-- Check graph well-formedness (`adj.length == n`, all bitmasks `< 2^n`) and symmetry (`u in N(v) <-> v in N(u)`). -/
def checkSymmetric (n : Nat) (adj : List Nat) : Bool :=
  (adj.length == n) &&
  adj.all (fun mask => Nat.blt mask (1 <<< n)) &&
  (List.range n).all fun u =>
    (List.range n).all fun v =>
      let au := adj.getD u 0
      let av := adj.getD v 0
      (((au >>> v) &&& 1) == ((av >>> u) &&& 1))

/-- Full `2^n`-subset matroid-closure verification against an explicit target closure `expected`:
    verifies (1) graph symmetry, (2) exact closure equality `cl(S) == expected(S)` on EVERY
    subset `S in [0, 2^n)`, (3) extensivity `S ⊆ cl(S)`, (4) idempotence `cl(cl(S)) == cl(S)`,
    (5) monotonicity `cl(S) ⊆ cl(S ∪ {u})`, and (6) Mac Lane–Steinitz exchange on all `2^n` subsets! -/
def checkMatroidExact (n : Nat) (adj : List Nat) (expected : Nat → Nat) : Bool :=
  let tbl := (List.range (1 <<< n)).map (szfClose n adj)
  checkSymmetric n adj &&
  (List.range (1 <<< n)).all fun S =>
    let cS := tbl.getD S 0
    (cS == expected S) &&
    ((S &&& cS) == S) &&
    (tbl.getD cS 0 == cS) &&
    (List.range n).all fun u =>
      let cSu := tbl.getD (S ||| (1 <<< u)) 0
      ((cS &&& cSu) == cS) &&
      (match ((cS >>> u) &&& 1) == 1 with
       | true => true
       | false =>
         (List.range n).all fun v =>
           match (((cSu >>> v) &&& 1) == 1) && (((cS >>> v) &&& 1) == 0) with
           | true =>
             let cSv := tbl.getD (S ||| (1 <<< v)) 0
             (((cSv >>> u) &&& 1) == 1)
           | false => true)

/-- Target closure of uniform matroid `U_{r, n}`: subsets of size `< r` are closed, others close to `2^n - 1`. -/
def expectedUniform (r n S : Nat) : Nat :=
  match Nat.blt (popcountMask n S) r with
  | true => S
  | false => (1 <<< n) - 1

/-- The 7 Fano lines of `PG(2,2) = F_7` (0-based bitmasks for nonzero vectors `1..7` in `F_2^3`):
    `{1,2,3}, {1,4,5}, {1,6,7}, {2,4,6}, {2,5,7}, {3,4,7}, {3,5,6}` (each closed under XOR). -/
def fanoLines : List Nat := [7, 25, 97, 42, 82, 76, 52]

/-- Target closure of Fano plane `PG(2,2) = F_7`: exact `F_2^3` linear span of `S`:
    subsets of size <= 1 are closed; subsets of size >= 2 inside a unique Fano line `L`
    span `L`; all other subsets contain a basis of `F_2^3` and span all 7 points (`127`). -/
def expectedFanoSpan (S : Nat) : Nat :=
  match Nat.blt (popcountMask 7 S) 2 with
  | true => S
  | false =>
    match fanoLines.find? (fun L => (S &&& L) == S) with
    | some L => L
    | none => 127

/-- Loopy cycle `C_q^circ` on `q >= 3` vertices (`N(i) = {i-1, i, i+1} mod q`). -/
def adjLoopyCycle (q : Nat) : List Nat :=
  (List.range q).map fun i =>
    let prev := (i + q - 1) % q
    let next := (i + 1) % q
    (1 <<< prev) ||| (1 <<< i) ||| (1 <<< next)

/-- Explicit 6-vertex loopy graph `G_{2,6}` realizing `U_{2,6} = PG(1,5)`:
    neighborhoods `{3,4,5},{2,4,5},{1,2,3},{0,2,3},{0,1,4},{0,1,5}`. -/
def adjU26 : List Nat := [56, 52, 14, 13, 19, 35]

/-- Loopy complete graph `K_4^circ` realizing `AG(2,2) = U_{3,4}`. -/
def adjAG22 : List Nat := [15, 15, 15, 15]

/-- Fano plane `PG(2,2) = F_7` dot-product polarity graph (`u ~ v` iff `(u+1).(v+1) = 0 mod 2`). -/
def dotF2 (a b : Nat) : Nat :=
  let x := a &&& b
  ((x &&& 1) + ((x >>> 1) &&& 1) + ((x >>> 2) &&& 1)) % 2

def adjFano : List Nat :=
  (List.range 7).map fun u =>
    (List.range 7).foldl (fun acc v =>
      match dotF2 (u + 1) (v + 1) == 0 with
      | true => acc ||| (1 <<< v)
      | false => acc) 0

/-- Theorem 7 (`[propext]`-Only Exhaustive Full-2^n-Subset Certificates for ALL 7 Realizable Geometries):
    Certifies complete matroid isomorphism (well-formed symmetry, extensivity, idempotence, monotonicity,
    Mac Lane–Steinitz exchange, and exact closure equality on EVERY subset S in [0, 2^n)) for:
    `U_{2,2}` (K2_bar), `U_{2,3}` (C_3^circ), `U_{2,4}` (C_4^circ), `U_{2,5}` (C_5^circ),
    `U_{2,6} = PG(1,5)` (G_{2,6}), `AG(2,2) = U_{3,4}` (K_4^circ), and `PG(2,2) = F_7` (G_{F_7})! -/
theorem all_realizable_geometries_szf_certified :
    checkMatroidExact 2 [0, 0] (expectedUniform 2 2) = true ∧
    checkMatroidExact 3 (adjLoopyCycle 3) (expectedUniform 2 3) = true ∧
    checkMatroidExact 4 (adjLoopyCycle 4) (expectedUniform 2 4) = true ∧
    checkMatroidExact 5 (adjLoopyCycle 5) (expectedUniform 2 5) = true ∧
    checkMatroidExact 6 adjU26 (expectedUniform 2 6) = true ∧
    checkMatroidExact 4 adjAG22 (expectedUniform 3 4) = true ∧
    checkMatroidExact 7 adjFano expectedFanoSpan = true := by
  decide

end SZFAffineProjective

-- Axiom audit across ALL 7 theorems (must show ZERO sorryAx and ZERO Classical.choice!)
#print axioms SZFAffineProjective.lemma4_3_ag32_bug_witness
#print axioms SZFAffineProjective.lemma4_3_repaired_all_n
#print axioms SZFAffineProjective.schonheim_gt_q_for_ge_8
#print axioms SZFAffineProjective.schonheim_boundaries_and_lower_bounds
#print axioms SZFAffineProjective.ag_line_excess_all
#print axioms SZFAffineProjective.pg_line_excess_all
#print axioms SZFAffineProjective.all_realizable_geometries_szf_certified
