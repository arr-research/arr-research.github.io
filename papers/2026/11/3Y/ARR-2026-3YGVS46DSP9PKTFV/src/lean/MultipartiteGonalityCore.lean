/-
  MultipartiteGonalityCore.lean
  Standalone Mathlib-free Lean 4.36.0 formalization of the four algebraic and
  combinatorial cores of:
    "Exact Divisorial Gonality Sequences of Complete Split Graphs, Hirzebruch F_1
     Duality, Gonality-Tightness Classification, and Universal Blow-Up Bounds for
     Complete Multipartite Graphs"

  Sections:
    1. Hirzebruch F_1 rank function, exact Serre involution, and box reduction (Lemma 3.2, Theorem 3.5).
    2. Complete inductive proof of the Fixed-S Master Inequality (Lemma 3.3) and
       the k < u direct bound (Lemma 3.4).
    3. Piecewise structure, exact initial linear regime r_lin(a,b), exact low-rank
       values, gonality-tightness characterization, and Brill-Noether slope violations
       on complete split graphs S_{a,b} (Theorem 4.1).
    4. Universal blow-up rank lower bound Phi and its borrowing-step induction
       for all complete multipartite graphs K_{n_1,...,n_l} (Lemma 5.1, Theorem 5.2).
    5. Complete multipartite second-gonality cut lower bound and equality rigidity
       for all l >= 3 (Lemma 6.1, Theorem 6.2).

  Zero external dependencies, zero sorry, zero grind, zero custom axioms.
-/

namespace MultipartiteGonalityCore

-- ============================================================================
-- SECTION 1: HIRZEBRUCH F_1 RANK FUNCTION, SERRE DUALITY & BOX REDUCTION
-- ============================================================================

/-- Triangular number `n(n+1)/2`. -/
def tri (n : Nat) : Nat := n * (n + 1) / 2

theorem two_mul_tri (n : Nat) : 2 * tri n = n * (n + 1) := by
  unfold tri
  have h : 2 ∣ n * (n + 1) := by
    rcases Nat.mod_two_eq_zero_or_one n with h0 | h1
    · refine ⟨(n / 2) * (n + 1), ?_⟩
      have hn : n = 2 * (n / 2) := by omega
      calc n * (n + 1) = (2 * (n / 2)) * (n + 1) := by rw [← hn]
      _ = 2 * ((n / 2) * (n + 1)) := Nat.mul_assoc 2 _ _
    · refine ⟨n * ((n + 1) / 2), ?_⟩
      have hn : n + 1 = 2 * ((n + 1) / 2) := by omega
      calc n * (n + 1) = n * (2 * ((n + 1) / 2)) := by rw [← hn]
      _ = (n * 2) * ((n + 1) / 2) := (Nat.mul_assoc n 2 _).symm
      _ = (2 * n) * ((n + 1) / 2) := by rw [Nat.mul_comm n 2]
      _ = 2 * (n * ((n + 1) / 2)) := Nat.mul_assoc 2 n _
  exact Nat.mul_div_cancel' h

theorem tri_zero : tri 0 = 0 := rfl
theorem tri_one : tri 1 = 1 := rfl

theorem tri_succ (n : Nat) : tri (n + 1) = tri n + (n + 1) := by
  have h1 := two_mul_tri (n + 1)
  have h2 := two_mul_tri n
  have hmul : (n + 1) * (n + 1 + 1) = n * (n + 1) + 2 * (n + 1) := by
    rw [Nat.mul_add, Nat.add_mul]
    have c1 : n * 2 = 2 * n := Nat.mul_comm n 2
    omega
  omega

/-- Hirzebruch F_1 expected rank `R(u, m) = (u+1)m + C(u+2, 2) - 1`. -/
def hirzebruchR (u m : Nat) : Nat := (u + 1) * m + tri (u + 1) - 1

/-- Hirzebruch F_1 degree `d_{a,b}(u, m) = m*a + u*(a + b)`. -/
def hirzebruchDeg (a b u m : Nat) : Nat := m * a + u * (a + b)

/-- Genus of the complete split graph `S_{a,b} = K_a \vee \overline{K_b}`. -/
def splitGenus (a b : Nat) : Nat := (a - 1) * (a + 2 * b - 2) / 2

theorem two_mul_splitGenus (a b : Nat) (ha : a ≥ 1) :
    2 * splitGenus a b = (a - 1) * (a + 2 * b - 2) := by
  unfold splitGenus
  have h : 2 ∣ (a - 1) * (a + 2 * b - 2) := by
    rcases Nat.mod_two_eq_zero_or_one (a - 1) with h0 | h1
    · refine ⟨((a - 1) / 2) * (a + 2 * b - 2), ?_⟩
      have he : a - 1 = 2 * ((a - 1) / 2) := by omega
      calc (a - 1) * (a + 2 * b - 2) = (2 * ((a - 1) / 2)) * (a + 2 * b - 2) := by rw [← he]
      _ = 2 * (((a - 1) / 2) * (a + 2 * b - 2)) := Nat.mul_assoc 2 _ _
    · refine ⟨(a - 1) * ((a + 2 * b - 2) / 2), ?_⟩
      have he : a + 2 * b - 2 = 2 * ((a + 2 * b - 2) / 2) := by omega
      calc (a - 1) * (a + 2 * b - 2) = (a - 1) * (2 * ((a + 2 * b - 2) / 2)) := by rw [← he]
      _ = ((a - 1) * 2) * ((a + 2 * b - 2) / 2) := (Nat.mul_assoc _ 2 _).symm
      _ = (2 * (a - 1)) * ((a + 2 * b - 2) / 2) := by rw [Nat.mul_comm (a - 1) 2]
      _ = 2 * ((a - 1) * ((a + 2 * b - 2) / 2)) := Nat.mul_assoc 2 _ _
  exact Nat.mul_div_cancel' h

theorem tri_ge_one_of_pos (n : Nat) (hn : n ≥ 1) : tri n ≥ 1 := by
  have h := two_mul_tri n
  have h2 : n * (n + 1) ≥ 2 := by
    calc n * (n + 1) ≥ 1 * 2 := Nat.mul_le_mul hn (by omega)
    _ = 2 := by omega
  omega

/-- Exact identity for `2 * hirzebruchR u m`. -/
theorem two_mul_hirzebruchR (u m : Nat) :
    2 * hirzebruchR u m = 2 * (u + 1) * m + (u + 1) * (u + 2) - 2 := by
  unfold hirzebruchR
  have ht := two_mul_tri (u + 1)
  have ht1 : tri (u + 1) ≥ 1 := tri_ge_one_of_pos (u + 1) (by omega)
  have hstep : 2 * ((u + 1) * m + tri (u + 1) - 1) + 2 =
      2 * ((u + 1) * m) + 2 * tri (u + 1) := by omega
  have hassoc : 2 * ((u + 1) * m) = 2 * (u + 1) * m := (Nat.mul_assoc 2 (u + 1) m).symm
  have hcomb : 2 * ((u + 1) * m + tri (u + 1) - 1) + 2 =
      2 * (u + 1) * m + (u + 1) * (u + 2) := by
    rw [hstep, hassoc, ht]
  omega

/-- Shift identity: moving `(u, m+1)` to `(u+1, m)` raises `R` by `m+1`. -/
theorem hirzebruchR_shift (u m : Nat) :
    hirzebruchR (u + 1) m = hirzebruchR u (m + 1) + (m + 1) := by
  have h1 := two_mul_hirzebruchR (u + 1) m
  have h2 := two_mul_hirzebruchR u (m + 1)
  have p1 : (u + 1 + 1) * (u + 1 + 2) = (u + 1) * (u + 2) + 2 * (u + 2) := by
    simp only [Nat.add_mul, Nat.mul_add]
    have c1 : u * 2 = 2 * u := Nat.mul_comm u 2
    omega
  have p2 : 2 * (u + 1 + 1) * m = 2 * (u + 1) * m + 2 * m := by
    simp only [Nat.mul_add, Nat.add_mul]
  have p3 : 2 * (u + 1) * (m + 1) = 2 * (u + 1) * m + 2 * (u + 1) := by
    rw [Nat.mul_add, Nat.mul_one]
  have hge : (u + 1) * (u + 2) ≥ 2 := by
    calc (u + 1) * (u + 2) ≥ 1 * 2 := Nat.mul_le_mul (by omega) (by omega)
    _ = 2 := by omega
  omega

/-- Shift identity for degree: moving `(u, m+1)` to `(u+1, m)` raises `deg` by `b`. -/
theorem hirzebruchDeg_shift (a b u m : Nat) :
    hirzebruchDeg a b (u + 1) m = hirzebruchDeg a b u (m + 1) + b := by
  unfold hirzebruchDeg
  have h1 : (m + 1) * a = m * a + a := by rw [Nat.add_mul, Nat.one_mul]
  have h2 : (u + 1) * (a + b) = u * (a + b) + (a + b) := by rw [Nat.add_mul, Nat.one_mul]
  omega

/-- Key boundary identity: at `u = a - 1`, `deg - R = g` for EVERY `m >= 0`. -/
theorem hirzebruch_top_u_diff (a b m : Nat) (ha : a ≥ 2) :
    hirzebruchDeg a b (a - 1) m = hirzebruchR (a - 1) m + splitGenus a b := by
  have hR := two_mul_hirzebruchR (a - 1) m
  have hg := two_mul_splitGenus a b (by omega)
  have hu : a - 1 + 1 = a := by omega
  have hu2 : a - 1 + 2 = a + 1 := by omega
  rw [hu, hu2] at hR
  unfold hirzebruchDeg
  have hdeg : 2 * (m * a + (a - 1) * (a + b)) =
      2 * a * m + 2 * (a - 1) * (a + b) := by
    have p1 : 2 * (m * a) = 2 * a * m := by rw [Nat.mul_comm m a, ← Nat.mul_assoc]
    have p2 : 2 * ((a - 1) * (a + b)) = 2 * (a - 1) * (a + b) := (Nat.mul_assoc 2 (a - 1) (a + b)).symm
    rw [Nat.mul_add, p1, p2]
  have p1 : (a - 1) * (a + 2 * b - 2) + (a - 1) = (a - 1) * (a + 2 * b - 1) := by
    calc (a - 1) * (a + 2 * b - 2) + (a - 1)
      _ = (a - 1) * (a + 2 * b - 2) + (a - 1) * 1 := by rw [Nat.mul_one]
      _ = (a - 1) * ((a + 2 * b - 2) + 1) := (Nat.mul_add _ _ _).symm
      _ = (a - 1) * (a + 2 * b - 1) := by congr 1; omega
  have p2 : a * (a + 1) = (a - 1) * (a + 1) + (a + 1) := by
    have e1 : a = (a - 1) + 1 := by omega
    calc a * (a + 1) = ((a - 1) + 1) * (a + 1) := by rw [← e1]
    _ = (a - 1) * (a + 1) + 1 * (a + 1) := Nat.add_mul _ _ _
    _ = (a - 1) * (a + 1) + (a + 1) := by rw [Nat.one_mul]
  have p3 : (a - 1) * (a + 1) + (a - 1) * (a + 2 * b - 1) = 2 * (a - 1) * (a + b) := by
    rw [← Nat.mul_add]
    have s : (a + 1) + (a + 2 * b - 1) = 2 * (a + b) := by omega
    rw [s, ← Nat.mul_assoc, Nat.mul_comm (a - 1) 2]
  have hge : 2 ≤ a * (a + 1) := by
    calc 2 ≤ 2 * 3 := by omega
    _ ≤ a * (a + 1) := Nat.mul_le_mul ha (by omega)
  omega

/-- Exact Hirzebruch F_1 Serre involution on `[0..a-2] x [0..b-1]`: degree sum = `2g - 2`. -/
theorem hirzebruch_serre_deg (a b u m : Nat)
    (ha : a ≥ 2) (hb : b ≥ 1) (hu : u ≤ a - 2) (hm : m ≤ b - 1) :
    hirzebruchDeg a b u m + hirzebruchDeg a b (a - 2 - u) (b - 1 - m) =
      2 * splitGenus a b - 2 := by
  unfold hirzebruchDeg
  have hg := two_mul_splitGenus a b (by omega)
  have h1 : m * a + (b - 1 - m) * a = (b - 1) * a := by
    rw [← Nat.add_mul]; congr 1; omega
  have h2 : u * (a + b) + (a - 2 - u) * (a + b) = (a - 2) * (a + b) := by
    rw [← Nat.add_mul]; congr 1; omega
  have q1 : (b - 1) * a + a = b * a := by
    have e : b = (b - 1) + 1 := by omega
    calc (b - 1) * a + a = (b - 1) * a + 1 * a := by rw [Nat.one_mul]
    _ = ((b - 1) + 1) * a := (Nat.add_mul _ _ _).symm
    _ = b * a := by rw [← e]
  have q2 : (a - 2) * (a + b) = (a - 2) * a + (a - 2) * b := Nat.mul_add _ _ _
  have q3 : (a - 1) * (a + 2 * b - 2) = (a - 1) * (a - 2) + (a - 1) * (2 * b) := by
    have e : a + 2 * b - 2 = (a - 2) + 2 * b := by omega
    rw [e, Nat.mul_add]
  have q4 : (a - 1) * (a - 2) + (a - 2) = (a - 2) * a := by
    have e : a = (a - 1) + 1 := by omega
    calc (a - 1) * (a - 2) + (a - 2)
      _ = (a - 2) * (a - 1) + (a - 2) * 1 := by rw [Nat.mul_comm (a - 1) (a - 2), Nat.mul_one]
      _ = (a - 2) * ((a - 1) + 1) := (Nat.mul_add _ _ _).symm
      _ = (a - 2) * a := by rw [← e]
  have q5 : (a - 1) * (2 * b) = 2 * ((a - 1) * b) := by
    rw [Nat.mul_comm 2 b, ← Nat.mul_assoc, Nat.mul_comm _ 2]
  have q6 : (a - 1) * b = (a - 2) * b + b := by
    have e : a - 1 = (a - 2) + 1 := by omega
    calc (a - 1) * b = ((a - 2) + 1) * b := by rw [← e]
    _ = (a - 2) * b + 1 * b := Nat.add_mul _ _ _
    _ = (a - 2) * b + b := by rw [Nat.one_mul]
  have q7 : b * a = (a - 2) * b + 2 * b := by
    have e : a = (a - 2) + 2 := by omega
    calc b * a = a * b := Nat.mul_comm b a
    _ = ((a - 2) + 2) * b := by rw [← e]
    _ = (a - 2) * b + 2 * b := Nat.add_mul _ _ _
  omega

/-- Exact Hirzebruch F_1 Serre involution rank identity:
    `R(u, m) + g = R(a - 2 - u, b - 1 - m) + d(u, m) + 1`. -/
theorem hirzebruch_serre_rank (a b u m : Nat)
    (ha : a ≥ 2) (hb : b ≥ 1) (hu : u ≤ a - 2) (hm : m ≤ b - 1) :
    hirzebruchR u m + splitGenus a b =
      hirzebruchR (a - 2 - u) (b - 1 - m) + hirzebruchDeg a b u m + 1 := by
  have haux : ∀ u' m', a = u + u' + 2 → b = m + m' + 1 →
      hirzebruchR u m + splitGenus a b =
        hirzebruchR u' m' + hirzebruchDeg a b u m + 1 := by
    intro u' m' hau hbm
    have hR1 := two_mul_hirzebruchR u m
    have hR2 := two_mul_hirzebruchR u' m'
    have hg := two_mul_splitGenus a b (by omega)
    unfold hirzebruchDeg
    have hge1 : 2 ≤ (u + 1) * (u + 2) := by
      calc 2 = 1 * 2 := rfl
      _ ≤ (u + 1) * (u + 2) := Nat.mul_le_mul (by omega) (by omega)
    have hge2 : 2 ≤ (u' + 1) * (u' + 2) := by
      calc 2 = 1 * 2 := rfl
      _ ≤ (u' + 1) * (u' + 2) := Nat.mul_le_mul (by omega) (by omega)
    have hg' : 2 * splitGenus a b = (u + u' + 1) * (u + u' + 2 * m + 2 * m' + 2) := by
      rw [hg]; congr 1 <;> omega
    have hdeg' : 2 * (m * a + u * (a + b)) =
        2 * m * (u + u' + 2) + 2 * u * (u + u' + m + m' + 3) := by
      have e2 : a + b = u + u' + m + m' + 3 := by omega
      calc 2 * (m * a + u * (a + b))
        _ = 2 * (m * (u + u' + 2) + u * (u + u' + m + m' + 3)) := by rw [← hau, ← e2]
        _ = 2 * (m * (u + u' + 2)) + 2 * (u * (u + u' + m + m' + 3)) := Nat.mul_add _ _ _
        _ = 2 * m * (u + u' + 2) + 2 * u * (u + u' + m + m' + 3) := by
            rw [← Nat.mul_assoc, ← Nat.mul_assoc]
    have p1 : (u + 1) * (u + 2) = u * u + 3 * u + 2 := by
      simp only [Nat.add_mul, Nat.mul_add]; omega
    have p2 : (u' + 1) * (u' + 2) = u' * u' + 3 * u' + 2 := by
      simp only [Nat.add_mul, Nat.mul_add]; omega
    have p3 : 2 * (u + 1) * m = 2 * u * m + 2 * m := by
      simp only [Nat.mul_add, Nat.add_mul]
    have p4 : 2 * (u' + 1) * m' = 2 * u' * m' + 2 * m' := by
      simp only [Nat.mul_add, Nat.add_mul]
    have p5 : (u + u' + 1) * (u + u' + 2 * m + 2 * m' + 2) =
        u * u + 2 * u * u' + u' * u' + 3 * u + 3 * u' + 2 +
        2 * u * m + 2 * u' * m + 2 * m + 2 * u * m' + 2 * u' * m' + 2 * m' := by
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul]
      have c1 : u' * u = u * u' := Nat.mul_comm u' u
      have c2 : u * (2 * m) = 2 * u * m := by rw [← Nat.mul_assoc, Nat.mul_comm u 2]
      have c3 : u' * (2 * m) = 2 * u' * m := by rw [← Nat.mul_assoc, Nat.mul_comm u' 2]
      have c4 : u * (2 * m') = 2 * u * m' := by rw [← Nat.mul_assoc, Nat.mul_comm u 2]
      have c5 : u' * (2 * m') = 2 * u' * m' := by rw [← Nat.mul_assoc, Nat.mul_comm u' 2]
      have c6 : 2 * u * u' = u * u' + u * u' := by rw [Nat.mul_assoc]; omega
      omega
    have p6 : 2 * m * (u + u' + 2) = 2 * u * m + 2 * u' * m + 4 * m := by
      simp only [Nat.mul_add]
      have c1 : 2 * m * u = 2 * u * m := by rw [Nat.mul_assoc, Nat.mul_comm m u, ← Nat.mul_assoc]
      have c2 : 2 * m * u' = 2 * u' * m := by rw [Nat.mul_assoc, Nat.mul_comm m u', ← Nat.mul_assoc]
      omega
    have p7 : 2 * u * (u + u' + m + m' + 3) =
        2 * (u * u) + 2 * u * u' + 2 * u * m + 2 * u * m' + 6 * u := by
      simp only [Nat.mul_add]
      have c1 : 2 * u * u = 2 * (u * u) := Nat.mul_assoc 2 u u
      omega
    omega
  exact haux (a - 2 - u) (b - 1 - m) (by omega) (by omega)

/-- Box reduction for Serre duality: any `(u, m)` witnessing `d' >= d(u,m) - (R(u,m) - r')`
    with `d' <= g - 2` and `R(u,m) >= r'` reduces to `[0..a-2] x [0..b-1]`. -/
theorem hirzebruch_box_reduction (a b d' r' : Nat) (ha : a ≥ 3) (hb : b ≥ 1)
    (hd' : d' + 2 ≤ splitGenus a b) :
    ∀ m u, u ≤ a - 1 →
      hirzebruchR u m ≥ r' →
      d' + hirzebruchR u m ≥ hirzebruchDeg a b u m + r' →
      ∃ u' m', u' ≤ a - 2 ∧ m' ≤ b - 1 ∧
        hirzebruchR u' m' ≥ r' ∧
        d' + hirzebruchR u' m' ≥ hirzebruchDeg a b u' m' + r' := by
  intro m
  induction m with
  | zero =>
    intro u hu hR hD
    have hu_lt : u ≤ a - 2 := by
      by_cases h : u ≤ a - 2
      · exact h
      · have hueq : u = a - 1 := by omega
        subst hueq
        have htop := hirzebruch_top_u_diff a b 0 (by omega)
        omega
    exact ⟨u, 0, hu_lt, by omega, hR, hD⟩
  | succ m ih =>
    intro u hu hR hD
    have hu_lt : u ≤ a - 2 := by
      by_cases h : u ≤ a - 2
      · exact h
      · have hueq : u = a - 1 := by omega
        subst hueq
        have htop := hirzebruch_top_u_diff a b (m + 1) (by omega)
        omega
    by_cases hm : m + 1 ≤ b - 1
    · exact ⟨u, m + 1, hu_lt, hm, hR, hD⟩
    · have hm_ge : m + 1 ≥ b := by omega
      have hRs := hirzebruchR_shift u m
      have hDs := hirzebruchDeg_shift a b u m
      exact ih (u + 1) (by omega) (by omega) (by omega)

/-- Complete Serre duality step for `d in [g, 2g - 2]` in Lemma 3.2(d) / Theorem 3.5. -/
theorem hirzebruch_serre_dual_witness (a b d r u0 m0 : Nat)
    (ha : a ≥ 3) (hb : b ≥ 1)
    (hd_lo : d ≥ splitGenus a b) (hd_hi : d + 2 ≤ 2 * splitGenus a b)
    (hr_spec : r + splitGenus a b ≥ d + 1)
    (hu0 : u0 ≤ a - 1)
    (hR0 : hirzebruchR u0 m0 ≥ r + splitGenus a b - d - 1)
    (hD0 : (2 * splitGenus a b - 2 - d) + hirzebruchR u0 m0 ≥
            hirzebruchDeg a b u0 m0 + (r + splitGenus a b - d - 1)) :
    ∃ u m, u ≤ a - 2 ∧ m ≤ b - 1 ∧
      hirzebruchR u m ≥ r ∧
      d + hirzebruchR u m ≥ hirzebruchDeg a b u m + r := by
  let d' := 2 * splitGenus a b - 2 - d
  let r' := r + splitGenus a b - d - 1
  have hd'_bound : d' + 2 ≤ splitGenus a b := by omega
  rcases hirzebruch_box_reduction a b d' r' ha hb hd'_bound m0 u0 hu0 hR0 hD0 with
    ⟨u', m', hu', hm', hR', hD'⟩
  refine ⟨a - 2 - u', b - 1 - m', by omega, by omega, ?_, ?_⟩
  · have hsd := hirzebruch_serre_deg a b u' m' (by omega) hb hu' hm'
    have hsr := hirzebruch_serre_rank a b u' m' (by omega) hb hu' hm'
    omega
  · have hsd := hirzebruch_serre_deg a b u' m' (by omega) hb hu' hm'
    have hsr := hirzebruch_serre_rank a b u' m' (by omega) hb hu' hm'
    omega

-- ============================================================================
-- SECTION 2: LEMMA 3.3 — COMPLETE INDUCTIVE FIXED-S MASTER INEQUALITY
-- ============================================================================

/-- Sum of `f 0 + f 1 + ... + f (n - 1)`. -/
def sumRange (n : Nat) (f : Nat → Nat) : Nat :=
  match n with
  | 0 => 0
  | n + 1 => sumRange n f + f n

theorem sumRange_zero (f : Nat → Nat) : sumRange 0 f = 0 := rfl
theorem sumRange_succ (n : Nat) (f : Nat → Nat) :
    sumRange (n + 1) f = sumRange n f + f n := rfl

theorem sumRange_sub_one (n : Nat) (hn : n ≥ 1) (f : Nat → Nat) :
    sumRange n f = sumRange (n - 1) f + f (n - 1) := by
  have e : n = (n - 1) + 1 := by omega
  calc sumRange n f = sumRange ((n - 1) + 1) f := by rw [← e]
  _ = sumRange (n - 1) f + f (n - 1) := rfl

theorem sumRange_congr (n : Nat) (f g : Nat → Nat) (h : ∀ i < n, f i = g i) :
    sumRange n f = sumRange n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [sumRange_succ, sumRange_succ, ih (fun i hi => h i (by omega)), h n (by omega)]

theorem sumRange_le (n : Nat) (f g : Nat → Nat) (h : ∀ i < n, f i ≤ g i) :
    sumRange n f ≤ sumRange n g := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ n ih =>
    rw [sumRange_succ, sumRange_succ]
    exact Nat.add_le_add (ih (fun i hi => h i (by omega))) (h n (by omega))

theorem sumRange_add (n : Nat) (f g : Nat → Nat) :
    sumRange n (fun i => f i + g i) = sumRange n f + sumRange n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [sumRange_succ, sumRange_succ, sumRange_succ, ih]; omega

theorem sumRange_const (n c : Nat) : sumRange n (fun _ => c) = n * c := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    rw [sumRange_succ, ih, Nat.add_mul, Nat.one_mul]

/-- Indicator `1` if `p = true`, `0` otherwise. -/
def b2n (b : Bool) : Nat := if b then 1 else 0

theorem b2n_true : b2n true = 1 := rfl
theorem b2n_false : b2n false = 0 := rfl

/-- Count of indices `i in {0, ..., n-1}` with `P i = true`. -/
def countRange (n : Nat) (P : Nat → Bool) : Nat :=
  sumRange n (fun i => b2n (P i))

theorem countRange_zero (P : Nat → Bool) : countRange 0 P = 0 := rfl
theorem countRange_succ (n : Nat) (P : Nat → Bool) :
    countRange (n + 1) P = countRange n P + b2n (P n) := rfl

theorem countRange_sub_one (n : Nat) (hn : n ≥ 1) (P : Nat → Bool) :
    countRange n P = countRange (n - 1) P + b2n (P (n - 1)) :=
  sumRange_sub_one n hn (fun i => b2n (P i))

theorem countRange_le (n : Nat) (P : Nat → Bool) : countRange n P ≤ n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ n ih =>
    rw [countRange_succ]
    cases P n <;> simp only [b2n_true, b2n_false] <;> omega

theorem countRange_mono_len (n1 n2 : Nat) (P : Nat → Bool) (h : n1 ≤ n2) :
    countRange n1 P ≤ countRange n2 P := by
  induction n2 with
  | zero =>
    have : n1 = 0 := by omega
    subst this; exact Nat.le_refl 0
  | succ n2 ih =>
    by_cases h1 : n1 ≤ n2
    · rw [countRange_succ]
      have := ih h1; omega
    · have : n1 = n2 + 1 := by omega
      rw [this]; exact Nat.le_refl _

theorem countRange_add_compl (n : Nat) (P : Nat → Bool) :
    countRange n P + countRange n (fun i => !P i) = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [countRange_succ, countRange_succ]
    cases P n <;> simp only [Bool.not_true, Bool.not_false, b2n_true, b2n_false] <;> omega

theorem countRange_mul_const (n c : Nat) (P : Nat → Bool) :
    countRange n P * c = sumRange n (fun t => if P t then c else 0) := by
  induction n with
  | zero => simp [countRange, sumRange]
  | succ n ih =>
    rw [countRange_succ, sumRange_succ]
    cases P n
    · simp only [b2n_false, Nat.add_zero, Bool.false_eq_true, ite_false]; exact ih
    · simp only [b2n_true, ite_true]
      rw [Nat.add_mul, Nat.one_mul, ih]

/-- Inversion identity: `sum_{t < n, S t} t = tri (|S| - 1) + sum_{t < n, S t} #{j < t : !S j}`. -/
theorem sumIdx_eq_tri_add_inversions (n : Nat) (S : Nat → Bool) :
    sumRange n (fun t => if S t then t else 0) =
      tri (countRange n S - 1) +
      sumRange n (fun t => if S t then countRange t (fun j => !S j) else 0) := by
  have h1 : ∀ m, sumRange m (fun t => if S t then countRange t S else 0) =
      tri (countRange m S - 1) := by
    intro m
    induction m with
    | zero => simp [sumRange, countRange, tri]
    | succ m ih =>
      rw [sumRange_succ, countRange_succ]
      cases S m
      · simp only [b2n_false, Nat.add_zero, Bool.false_eq_true, ite_false]; exact ih
      · simp only [b2n_true, ite_true]
        cases hc0 : countRange m S with
        | zero =>
          rw [hc0] at ih
          have htri0 : tri (0 - 1) = 0 := rfl
          simp only [Nat.zero_add, Nat.sub_self, tri_zero] at ih ⊢
          omega
        | succ k =>
          rw [hc0] at ih
          have hsub1 : k + 1 - 1 = k := by omega
          have hsub2 : k + 1 + 1 - 1 = k + 1 := by omega
          rw [hsub1] at ih
          rw [hsub2, tri_succ k]
          omega
  rw [← h1 n, ← sumRange_add]
  apply sumRange_congr
  intro t _
  cases S t
  · simp
  · simp only [ite_true]
    exact (countRange_add_compl t S).symm

/-- Superstable threshold `c_{t+1} = t + #{j < b : y j <= t}` (0-indexed `t` for `i = t + 1`). -/
def superCap (b : Nat) (y : Nat → Nat) (t : Nat) : Nat :=
  t + countRange b (fun j => decide (y j ≤ t))

/-- Cardinality `u = |S|` where `S` encodes a subset of `{1, ..., a - 1}` on `0 .. a - 2`. -/
def cardS (a : Nat) (S : Nat → Bool) : Nat := countRange (a - 1) S

/-- Excess `Psi_S = x 0 + sum_{t < a - 1, S t} (x (t + 1) - c_{t+1})`. -/
def psiS (a b : Nat) (x y : Nat → Nat) (S : Nat → Bool) : Nat :=
  x 0 + sumRange (a - 1) (fun t => if S t then x (t + 1) - superCap b y t else 0)

/-- Sum of indices in `S`: `sum_{t < a-1, S t} t`. -/
def sumIdxS (a : Nat) (S : Nat → Bool) : Nat :=
  sumRange (a - 1) (fun t => if S t then t else 0)

/-- Sum of `x_j` for `j in {1, ..., a-1} \ S`. -/
def sumNonS (a : Nat) (x : Nat → Nat) (S : Nat → Bool) : Nat :=
  sumRange (a - 1) (fun t => if S t then 0 else x (t + 1))

/-- Total `y`-term `sum_{j < b} (y j + #{t < a-1 : S t && t >= y j})`. -/
def sumYTerm (a b : Nat) (y : Nat → Nat) (S : Nat → Bool) : Nat :=
  sumRange b (fun j => y j + countRange (a - 1) (fun t => S t && decide (t ≥ y j)))

/-- Non-negativity of each `Delta_Y` summand. -/
theorem yTerm_ge_cardS (a : Nat) (S : Nat → Bool) (yj : Nat) :
    yj + countRange (a - 1) (fun t => S t && decide (t ≥ yj)) ≥ cardS a S := by
  unfold cardS
  have hsum : countRange (a - 1) S =
      countRange (a - 1) (fun t => S t && decide (t < yj)) +
      countRange (a - 1) (fun t => S t && decide (t ≥ yj)) := by
    unfold countRange
    rw [← sumRange_add]
    apply sumRange_congr
    intro i _
    by_cases hi : i < yj
    · have hge : ¬(i ≥ yj) := by omega
      cases hSi : S i <;> simp [b2n, hi, hge, hSi]
    · have hge : i ≥ yj := by omega
      cases hSi : S i <;> simp [b2n, hi, hge, hSi]
  have hgen : ∀ m, countRange m (fun t => S t && decide (t < yj)) ≤ min m yj := by
    intro m
    induction m with
    | zero => simp [countRange, sumRange]
    | succ m ihm =>
      rw [countRange_succ]
      by_cases hm : m < yj
      · cases S m <;> simp [b2n, hm] <;> omega
      · simp [b2n, hm]; omega
  have hlt : countRange (a - 1) (fun t => S t && decide (t < yj)) ≤ yj :=
    Nat.le_trans (hgen (a - 1)) (Nat.min_le_right _ _)
  omega

theorem sumYTerm_ge_b_mul_cardS (a b : Nat) (y : Nat → Nat) (S : Nat → Bool) :
    sumYTerm a b y S ≥ b * cardS a S := by
  unfold sumYTerm
  rw [← sumRange_const b (cardS a S)]
  apply sumRange_le
  intro j _
  exact yTerm_ge_cardS a S (y j)

theorem sumIdxS_ge_choose2 (n : Nat) (S : Nat → Bool) :
    sumRange n (fun t => if S t then t else 0) ≥ tri (countRange n S - 1) := by
  rw [sumIdx_eq_tri_add_inversions]
  omega

/-- Ceiling quotient `k = ceil((Psi_S + C(u, 2)) / (u + 1))`. -/
def ceilK (a b : Nat) (x y : Nat → Nat) (S : Nat → Bool) : Nat :=
  let u := cardS a S
  let num := psiS a b x y S + tri (u - 1)
  (num + u) / (u + 1)

theorem ceilK_spec_le (u num : Nat) :
    num ≤ (u + 1) * ((num + u) / (u + 1)) := by
  have hmod := Nat.div_add_mod (num + u) (u + 1)
  have hlt := Nat.mod_lt (num + u) (by omega : 0 < u + 1)
  omega

theorem ceilK_spec_lt (u num k : Nat) (hk : k = (num + u) / (u + 1)) (hkpos : k ≥ 1) :
    (u + 1) * (k - 1) + 1 ≤ num := by
  have hmod := Nat.div_add_mod (num + u) (u + 1)
  have hlt := Nat.mod_lt (num + u) (by omega : 0 < u + 1)
  rw [← hk] at hmod
  have hmul : (u + 1) * k = (u + 1) * (k - 1) + (u + 1) := by
    have e : k = (k - 1) + 1 := by omega
    calc (u + 1) * k = (u + 1) * ((k - 1) + 1) := by rw [← e]
    _ = (u + 1) * (k - 1) + (u + 1) * 1 := Nat.mul_add _ _ _
    _ = (u + 1) * (k - 1) + (u + 1) := by rw [Nat.mul_one]
  omega

theorem ceilK_le_of_le (u num B : Nat) (h : num ≤ (u + 1) * B) :
    (num + u) / (u + 1) ≤ B := by
  have hmod := Nat.div_add_mod (num + u) (u + 1)
  by_cases hle : (num + u) / (u + 1) ≤ B
  · exact hle
  · have hge : (num + u) / (u + 1) ≥ B + 1 := by omega
    have hmul : (u + 1) * ((num + u) / (u + 1)) ≥ (u + 1) * (B + 1) :=
      Nat.mul_le_mul_left (u + 1) hge
    have hexp : (u + 1) * (B + 1) = (u + 1) * B + (u + 1) := by rw [Nat.mul_add, Nat.mul_one]
    omega

theorem ceilK_ge_of_gt (u num B : Nat) (h : (u + 1) * B + 1 ≤ num) :
    B + 1 ≤ (num + u) / (u + 1) := by
  have hmod := Nat.div_add_mod (num + u) (u + 1)
  have hlt := Nat.mod_lt (num + u) (by omega : 0 < u + 1)
  by_cases hge : B + 1 ≤ (num + u) / (u + 1)
  · exact hge
  · have hq : (num + u) / (u + 1) ≤ B := by omega
    have hmul : (u + 1) * ((num + u) / (u + 1)) ≤ (u + 1) * B :=
      Nat.mul_le_mul_left (u + 1) hq
    omega

/-- Next-Non-S Bound (Case 2a helper): when `a - 1 not in S`, `ceilK <= u + b`. -/
theorem next_nonS_bound (a b : Nat) (x y : Nat → Nat) (S : Nat → Bool)
    (ha : a ≥ 2)
    (hsort : ∀ i j, i ≤ j → j < a → x i ≤ x j)
    (hnonS : ∀ t < a - 1, S t = false → x (t + 1) ≤ superCap b y t)
    (hlast : S (a - 2) = false) :
    psiS a b x y S + tri (cardS a S - 1) ≤ (cardS a S + 1) * (cardS a S + b) := by
  have hterm : ∀ t < a - 1, S t = true →
      (x (t + 1) - superCap b y t) + countRange t S ≤ cardS a S + b := by
    intro t ht hSt
    have hlt_last : t < a - 2 := by
      by_cases h : t < a - 2
      · exact h
      · have heq : t = a - 2 := by omega
        rw [heq, hlast] at hSt
        cases hSt
    have hmin : ∀ fuel k, k ≤ fuel → t < k → k ≤ a - 2 → S k = false →
        ∃ j, t < j ∧ j ≤ a - 2 ∧ S j = false ∧ (∀ w, t < w → w < j → S w = true) := by
      intro fuel
      induction fuel with
      | zero => intro k hk htk; omega
      | succ fuel ihf =>
        intro k hk htk hka hSk
        have hfind : ∀ m, m ≤ k →
            (∀ w, t < w → w < m → S w = true) ∨ (∃ w, t < w ∧ w < m ∧ S w = false) := by
          intro m
          induction m with
          | zero => intro _; left; intro w hw1 hw2; omega
          | succ m ihm =>
            intro hmk
            rcases ihm (by omega) with hall | hex
            · by_cases htm : t < m
              · cases hSm : S m
                · right; exact ⟨m, htm, by omega, hSm⟩
                · left; intro w hw1 hw2
                  by_cases heq : w = m
                  · rw [heq]; exact hSm
                  · exact hall w hw1 (by omega)
              · left; intro w hw1 hw2; omega
            · rcases hex with ⟨w, hw1, hw2, hSw⟩
              right; exact ⟨w, hw1, by omega, hSw⟩
        rcases hfind k (Nat.le_refl k) with hprev | ⟨w, hw1, hw2, hSw⟩
        · exact ⟨k, htk, hka, hSk, hprev⟩
        · exact ihf w (by omega) hw1 (by omega) hSw
    rcases hmin (a - 2) (a - 2) (Nat.le_refl _) hlt_last (Nat.le_refl _) hlast with
      ⟨j, htj, hja, hSj, hmid⟩
    have hcnt : countRange j S = countRange t S + (j - t) := by
      have hgen : ∀ k, t ≤ k → k ≤ j → countRange k S = countRange t S + (k - t) := by
        intro k htk hkj
        induction k with
        | zero =>
          have ht0 : t = 0 := by omega
          subst ht0; simp [countRange, sumRange]
        | succ k ihk =>
          by_cases htk' : t ≤ k
          · rw [countRange_succ]
            have hSk : S k = true := by
              by_cases heq : k = t
              · rw [heq]; exact hSt
              · exact hmid k (by omega) (by omega)
            rw [hSk, b2n_true]
            have := ihk htk' (by omega)
            omega
          · have heq : k + 1 = t := by omega
            rw [heq]; omega
      exact hgen j (by omega) (Nat.le_refl j)
    have hcnt_le : countRange j S ≤ cardS a S := countRange_mono_len j (a - 1) S (by omega)
    have hx_le : x (t + 1) ≤ superCap b y j :=
      Nat.le_trans (hsort (t + 1) (j + 1) (by omega) (by omega)) (hnonS j (by omega) hSj)
    have hcap_hi : superCap b y j ≤ j + b := by
      unfold superCap
      have := countRange_le b (fun r => decide (y r ≤ j))
      omega
    have hcap_lo : superCap b y t ≥ t := by unfold superCap; omega
    omega
  have hx0 : x 0 ≤ cardS a S + b := by
    have hmin0 : ∀ fuel k, k ≤ fuel → k ≤ a - 2 → S k = false →
        ∃ j, j ≤ a - 2 ∧ S j = false ∧ (∀ w < j, S w = true) := by
      intro fuel
      induction fuel with
      | zero =>
        intro k hk hka hSk
        have hk0 : k = 0 := by omega
        subst hk0
        exact ⟨0, hka, hSk, fun w hw => by omega⟩
      | succ fuel ihf =>
        intro k hk hka hSk
        have hfind : ∀ m, (∀ w < m, S w = true) ∨ (∃ w < m, S w = false) := by
          intro m
          induction m with
          | zero => left; intro w hw; omega
          | succ m ihm =>
            rcases ihm with hall | ⟨w, hw, hSw⟩
            · cases hSm : S m
              · right; exact ⟨m, by omega, hSm⟩
              · left; intro w hw
                by_cases heq : w = m
                · rw [heq]; exact hSm
                · exact hall w (by omega)
            · right; exact ⟨w, by omega, hSw⟩
        rcases hfind k with hall | ⟨w, hw, hSw⟩
        · exact ⟨k, hka, hSk, hall⟩
        · exact ihf w (by omega) (by omega) hSw
    rcases hmin0 (a - 2) (a - 2) (Nat.le_refl _) (Nat.le_refl _) hlast with ⟨j, hja, hSj, hpre⟩
    have hcnt : countRange j S = j := by
      have hgen : ∀ k, k ≤ j → countRange k S = k := by
        intro k hkj
        induction k with
        | zero => rfl
        | succ k ihk =>
          rw [countRange_succ, hpre k (by omega), b2n_true]
          have := ihk (by omega); omega
      exact hgen j (Nat.le_refl j)
    have hcnt_le : j ≤ cardS a S := by
      rw [← hcnt]; exact countRange_mono_len j (a - 1) S (by omega)
    have h1 : x 0 ≤ x (j + 1) := hsort 0 (j + 1) (by omega) (by omega)
    have h2 : x (j + 1) ≤ superCap b y j := hnonS j (by omega) hSj
    have h3 : superCap b y j ≤ j + b := by
      unfold superCap; have := countRange_le b (fun r => decide (y r ≤ j)); omega
    omega
  have hsum_r : sumRange (a - 1) (fun t => if S t then countRange t S else 0) =
      tri (cardS a S - 1) := by
    have hgen : ∀ n, sumRange n (fun t => if S t then countRange t S else 0) =
        tri (countRange n S - 1) := by
      intro n
      induction n with
      | zero => simp [sumRange, countRange, tri]
      | succ n ih =>
        rw [sumRange_succ, countRange_succ]
        cases S n
        · simp only [b2n_false, Nat.add_zero, Bool.false_eq_true, ite_false]; exact ih
        · simp only [b2n_true, ite_true]
          cases hc0 : countRange n S with
          | zero =>
            rw [hc0] at ih
            have htri0 : tri (0 - 1) = 0 := rfl
            simp only [Nat.zero_add, Nat.sub_self, tri_zero] at ih ⊢
            omega
          | succ k =>
            rw [hc0] at ih
            have hsub1 : k + 1 - 1 = k := by omega
            have hsub2 : k + 1 + 1 - 1 = k + 1 := by omega
            rw [hsub1] at ih
            rw [hsub2, tri_succ k]
            omega
    exact hgen (a - 1)
  have hsum_tot :
      sumRange (a - 1) (fun t => if S t then x (t + 1) - superCap b y t else 0) +
      sumRange (a - 1) (fun t => if S t then countRange t S else 0) ≤
      cardS a S * (cardS a S + b) := by
    rw [← sumRange_add, cardS, countRange_mul_const]
    apply sumRange_le
    intro t ht
    cases hSt : S t
    · simp
    · simp only [ite_true]
      exact hterm t ht hSt
  rw [hsum_r] at hsum_tot
  unfold psiS
  have hmul : (cardS a S + 1) * (cardS a S + b) =
      cardS a S * (cardS a S + b) + (cardS a S + b) := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

/-- Cap function `min v M`. -/
def capVal (M v : Nat) : Nat := if v ≤ M then v else M

theorem capVal_le (M v : Nat) : capVal M v ≤ M := by
  unfold capVal; split <;> omega

theorem capVal_eq_of_le (M v : Nat) (h : v ≤ M) : capVal M v = v := by
  unfold capVal; simp [h]

theorem capVal_mono (M v1 v2 : Nat) (h : v1 ≤ v2) : capVal M v1 ≤ capVal M v2 := by
  unfold capVal; split <;> split <;> omega

theorem capVal_sub_one (M v : Nat) (hv : v ≤ M + 1) : v ≤ capVal M v + 1 := by
  unfold capVal; split <;> omega

theorem capVal_ge_of_ge (M v c : Nat) (hv : c ≤ v) (hc : c ≤ M) : c ≤ capVal M v := by
  unfold capVal; split <;> omega

/-- Existence of a non-`S` element when `countRange n S < n`. -/
theorem exists_false_of_count_lt (n : Nat) (S : Nat → Bool) (h : countRange n S < n) :
    ∃ j, j < n ∧ S j = false := by
  induction n with
  | zero => omega
  | succ n ih =>
    cases hSn : S n
    · exact ⟨n, by omega, hSn⟩
    · rw [countRange_succ, hSn, b2n_true] at h
      rcases ih (by omega) with ⟨j, hj, hSj⟩
      exact ⟨j, by omega, hSj⟩

/-- **Lemma 3.3 (Fixed-S Master Inequality)** — Complete inductive proof on `a + b`
    for ALL `a >= 2`, `b >= 0`, sorted `x` bounded by `a + b - 2`, sorted `y`
    bounded by `a - 1`, and subset `S` of `{1, ..., a - 1}` with `x_j <= c_j` for
    `j not in S` and `x_s >= c_s` for `s in S`. -/
theorem fixedS_master_ineq :
    ∀ n a b (x y : Nat → Nat) (S : Nat → Bool),
      a + b = n →
      a ≥ 2 →
      (∀ i j, i ≤ j → j < a → x i ≤ x j) →
      (∀ i < a, x i ≤ a + b - 2) →
      (∀ i j, i ≤ j → j < b → y i ≤ y j) →
      (∀ j < b, y j ≤ a - 1) →
      (∀ t < a - 1, S t = false → x (t + 1) ≤ superCap b y t) →
      (∀ t < a - 1, S t = true → superCap b y t ≤ x (t + 1)) →
      (a - 1 - cardS a S) * ceilK a b x y S + tri (cardS a S - 1) + b * cardS a S ≤
        sumNonS a x S + sumIdxS a S + sumYTerm a b y S := by
  intro n
  induction n with
  | zero => intro a b _ _ _ hsum ha; omega
  | succ n ih =>
    intro a b x y S hsum ha hxsort hxcap hysort hycap hnonS hSge
    let u := cardS a S
    let k := ceilK a b x y S
    have hu_le : u ≤ a - 1 := countRange_le (a - 1) S
    have hDeltaS : tri (u - 1) ≤ sumIdxS a S := sumIdxS_ge_choose2 (a - 1) S
    have hDeltaY : b * u ≤ sumYTerm a b y S := sumYTerm_ge_b_mul_cardS a b y S
    -- Base case u = a - 1
    by_cases hu_top : u = a - 1
    · change (a - 1 - u) * k + tri (u - 1) + b * u ≤ sumNonS a x S + sumIdxS a S + sumYTerm a b y S
      have hz : a - 1 - u = 0 := by omega
      rw [hz, Nat.zero_mul, Nat.zero_add]
      omega
    -- Base case u = 0
    by_cases hu_zero : u = 0
    · change (a - 1 - u) * k + tri (u - 1) + b * u ≤ sumNonS a x S + sumIdxS a S + sumYTerm a b y S
      have hSall : ∀ t < a - 1, S t = false := by
        intro t ht
        cases hSt : S t
        · rfl
        · exfalso
          have hpos : ∀ m, t < m → countRange m S ≥ 1 := by
            intro m
            induction m with
            | zero => intro h; omega
            | succ m ihm =>
              intro htm
              rw [countRange_succ]
              by_cases heq : t = m
              · rw [← heq, hSt, b2n_true]; omega
              · have := ihm (by omega); omega
          have := hpos (a - 1) ht
          change u ≥ 1 at this
          omega
      have hpsi : psiS a b x y S = x 0 := by
        unfold psiS
        have hzero : sumRange (a - 1) (fun t => if S t then x (t + 1) - superCap b y t else 0) = 0 := by
          have : sumRange (a - 1) (fun t => if S t then x (t + 1) - superCap b y t else 0) =
              sumRange (a - 1) (fun _ => 0) := by
            apply sumRange_congr; intro t ht; rw [hSall t ht]; simp
          rw [this, sumRange_const]; omega
        omega
      have hk_eq : k = x 0 := by
        change ceilK a b x y S = x 0
        unfold ceilK
        change (psiS a b x y S + tri (u - 1) + u) / (u + 1) = x 0
        rw [hpsi, hu_zero]; simp [tri]
      have hsumNonS : sumNonS a x S ≥ (a - 1) * x 0 := by
        unfold sumNonS
        rw [← sumRange_const (a - 1) (x 0)]
        apply sumRange_le
        intro t ht
        rw [hSall t ht]; simp only [Bool.false_eq_true, ite_false]
        exact hxsort 0 (t + 1) (by omega) (by omega)
      rw [hk_eq, hu_zero]
      have htri0 : tri (0 - 1) = 0 := rfl
      simp only [Nat.sub_zero, Nat.mul_zero, Nat.add_zero]
      omega
    -- Now 1 <= u <= a - 2, so a >= 3!
    have ha3 : a ≥ 3 := by omega
    -- CASE 1: b >= 1 and y (b - 1) = a - 1
    by_cases hcase1 : b ≥ 1 ∧ y (b - 1) = a - 1
    · rcases hcase1 with ⟨hb1, hytop⟩
      let x' : Nat → Nat := fun i => capVal (a + (b - 1) - 2) (x i)
      have hcap_eq : ∀ t < a - 1, superCap (b - 1) y t = superCap b y t := by
        intro t ht
        unfold superCap
        rw [countRange_sub_one b hb1]
        have hgt : ¬(y (b - 1) ≤ t) := by omega
        simp [b2n, hgt]
      have hcap_le : ∀ t < a - 1, superCap (b - 1) y t ≤ a + (b - 1) - 2 := by
        intro t ht
        unfold superCap
        have := countRange_le (b - 1) (fun j => decide (y j ≤ t))
        omega
      have hnonS' : ∀ t < a - 1, S t = false → x' (t + 1) ≤ superCap (b - 1) y t := by
        intro t ht hSt
        have h1 := hnonS t ht hSt
        rw [← hcap_eq t ht] at h1
        have h2 : x' (t + 1) = x (t + 1) := capVal_eq_of_le _ _ (Nat.le_trans h1 (hcap_le t ht))
        omega
      have hSge' : ∀ t < a - 1, S t = true → superCap (b - 1) y t ≤ x' (t + 1) := by
        intro t ht hSt
        have h1 := hSge t ht hSt
        rw [← hcap_eq t ht] at h1
        exact capVal_ge_of_ge _ _ _ h1 (hcap_le t ht)
      have hsumNonS_eq : sumNonS a x' S = sumNonS a x S := by
        unfold sumNonS
        apply sumRange_congr
        intro t ht
        cases hSt : S t
        · simp only [Bool.false_eq_true, ite_false]
          have h1 := hnonS t ht hSt
          rw [← hcap_eq t ht] at h1
          exact capVal_eq_of_le _ _ (Nat.le_trans h1 (hcap_le t ht))
        · rfl
      have hpsi_drop : psiS a (b - 1) x' y S + (u + 1) ≥ psiS a b x y S := by
        unfold psiS
        have hx0_drop : x 0 ≤ x' 0 + 1 := capVal_sub_one _ (x 0) (by have := hxcap 0 (by omega); omega)
        have hsum_drop :
            sumRange (a - 1) (fun t => if S t then x (t + 1) - superCap b y t else 0) ≤
            sumRange (a - 1) (fun t => if S t then x' (t + 1) - superCap (b - 1) y t else 0) + u := by
          have hu_sum : u = sumRange (a - 1) (fun t => if S t then 1 else 0) := by
            change countRange (a - 1) S = _
            have := countRange_mul_const (a - 1) 1 S
            omega
          rw [hu_sum, ← sumRange_add]
          apply sumRange_le
          intro t ht
          cases hSt : S t
          · simp
          · simp only [ite_true]
            rw [hcap_eq t ht]
            have hcapx : x (t + 1) ≤ x' (t + 1) + 1 :=
              capVal_sub_one (a + (b - 1) - 2) (x (t + 1)) (by have := hxcap (t + 1) (by omega); omega)
            omega
        omega
      let k' := ceilK a (b - 1) x' y S
      have hk_le : k ≤ k' + 1 := by
        change (psiS a b x y S + tri (u - 1) + u) / (u + 1) ≤ k' + 1
        apply ceilK_le_of_le
        have hspec : psiS a (b - 1) x' y S + tri (u - 1) ≤ (u + 1) * k' := ceilK_spec_le u _
        have hexp : (u + 1) * (k' + 1) = (u + 1) * k' + (u + 1) := by rw [Nat.mul_add, Nat.mul_one]
        omega
      have hY_eq : sumYTerm a b y S = sumYTerm a (b - 1) y S + (a - 1) := by
        unfold sumYTerm
        rw [sumRange_sub_one b hb1]
        have hcnt0 : countRange (a - 1) (fun t => S t && decide (t ≥ y (b - 1))) = 0 := by
          unfold countRange
          have : sumRange (a - 1) (fun t => b2n (S t && decide (t ≥ y (b - 1)))) =
              sumRange (a - 1) (fun _ => 0) := by
            apply sumRange_congr; intro t ht
            have hlt : ¬(t ≥ y (b - 1)) := by omega
            simp [b2n, hlt]
          rw [this, sumRange_const]; omega
        rw [hcnt0, hytop]; omega
      have hIH := ih a (b - 1) x' y S (by omega) ha
        (fun i j hij hj => capVal_mono _ _ _ (hxsort i j hij hj))
        (fun i hi => capVal_le _ _)
        (fun i j hij hj => hysort i j hij (by omega))
        (fun j hj => hycap j (by omega))
        hnonS' hSge'
      change (a - 1 - u) * k' + tri (u - 1) + (b - 1) * u ≤
        sumNonS a x' S + sumIdxS a S + sumYTerm a (b - 1) y S at hIH
      rw [hsumNonS_eq] at hIH
      have hmul_k : (a - 1 - u) * k ≤ (a - 1 - u) * k' + (a - 1 - u) := by
        calc (a - 1 - u) * k ≤ (a - 1 - u) * (k' + 1) := Nat.mul_le_mul_left _ hk_le
        _ = (a - 1 - u) * k' + (a - 1 - u) := by rw [Nat.mul_add, Nat.mul_one]
      have hbu : b * u = (b - 1) * u + u := by
        have e : b = (b - 1) + 1 := by omega
        calc b * u = ((b - 1) + 1) * u := by rw [← e]
        _ = (b - 1) * u + 1 * u := Nat.add_mul _ _ _
        _ = (b - 1) * u + u := by rw [Nat.one_mul]
      change (a - 1 - u) * k + tri (u - 1) + b * u ≤ sumNonS a x S + sumIdxS a S + sumYTerm a b y S
      omega
    -- CASE 2: either b = 0 or y (b - 1) <= a - 2, so ALL y j <= a - 2!
    · have hycap' : ∀ j < b, y j ≤ (a - 1) - 1 := by
        intro j hj
        by_cases hb0 : b = 0
        · omega
        · have hyb : y (b - 1) ≤ a - 2 := by
            have := hycap (b - 1) (by omega)
            omega
          have := hysort j (b - 1) (by omega) (by omega)
          omega
      have hcap_le' : ∀ t < (a - 1) - 1, superCap b y t ≤ (a - 1) + b - 2 := by
        intro t ht
        unfold superCap
        have := countRange_le b (fun j => decide (y j ≤ t))
        omega
      let x' : Nat → Nat := fun i => capVal ((a - 1) + b - 2) (x i)
      have hnonS' : ∀ t < (a - 1) - 1, S t = false → x' (t + 1) ≤ superCap b y t := by
        intro t ht hSt
        have h1 := hnonS t (by omega) hSt
        have h2 : x' (t + 1) = x (t + 1) := capVal_eq_of_le _ _ (Nat.le_trans h1 (hcap_le' t ht))
        omega
      have hSge' : ∀ t < (a - 1) - 1, S t = true → superCap b y t ≤ x' (t + 1) := by
        intro t ht hSt
        exact capVal_ge_of_ge _ _ _ (hSge t (by omega) hSt) (hcap_le' t ht)
      -- Subcase 2a: a - 1 not in S (i.e. S (a - 2) = false)
      by_cases hlast : S (a - 2) = false
      · have hu' : cardS (a - 1) S = u := by
          change countRange (a - 2) S = countRange (a - 1) S
          rw [countRange_sub_one (a - 1) (by omega)]
          have hsub : a - 1 - 1 = a - 2 := by omega
          rw [hsub, hlast, b2n_false, Nat.add_zero]
        have hidx' : sumIdxS (a - 1) S = sumIdxS a S := by
          unfold sumIdxS
          rw [sumRange_sub_one (a - 1) (by omega)]
          have hsub : a - 1 - 1 = a - 2 := by omega
          rw [hsub, hlast]; simp
        have hY' : sumYTerm (a - 1) b y S = sumYTerm a b y S := by
          unfold sumYTerm
          apply sumRange_congr
          intro j _
          rw [countRange_sub_one (a - 1) (by omega)]
          have hsub : a - 1 - 1 = a - 2 := by omega
          rw [hsub, hlast, Bool.false_and, b2n_false, Nat.add_zero]
        have hsumNonS_eq : sumNonS a x S = sumNonS (a - 1) x' S + x (a - 1) := by
          unfold sumNonS
          rw [sumRange_sub_one (a - 1) (by omega)]
          have hsub : a - 1 - 1 = a - 2 := by omega
          have hsub2 : a - 2 + 1 = a - 1 := by omega
          rw [hsub, hlast, hsub2]
          simp only [Bool.false_eq_true, ite_false]
          congr 1
          apply sumRange_congr
          intro t ht
          cases hSt : S t
          · simp only [Bool.false_eq_true, ite_false]
            have h1 := hnonS t (by omega) hSt
            exact (capVal_eq_of_le _ _ (Nat.le_trans h1 (hcap_le' t (by omega)))).symm
          · rfl
        let k' := ceilK (a - 1) b x' y S
        have hIH := ih (a - 1) b x' y S (by omega) (by omega)
          (fun i j hij hj => capVal_mono _ _ _ (hxsort i j hij (by omega)))
          (fun i hi => capVal_le _ _)
          hysort hycap' hnonS' hSge'
        change ((a - 1) - 1 - cardS (a - 1) S) * k' + tri (cardS (a - 1) S - 1) + b * cardS (a - 1) S ≤
          sumNonS (a - 1) x' S + sumIdxS (a - 1) S + sumYTerm (a - 1) b y S at hIH
        rw [hu', hidx', hY'] at hIH
        by_cases hxlast : x (a - 1) ≤ (a - 1) + b - 2
        · have hx'_eq : ∀ i < a - 1, x' i = x i := fun i hi =>
            capVal_eq_of_le _ _ (Nat.le_trans (hxsort i (a - 1) (by omega) (by omega)) hxlast)
          have hpsi_eq : psiS (a - 1) b x' y S = psiS a b x y S := by
            unfold psiS
            rw [sumRange_sub_one (a - 1) (by omega)]
            have hsub : a - 1 - 1 = a - 2 := by omega
            rw [hsub, hlast]; simp only [Bool.false_eq_true, ite_false, Nat.add_zero]
            rw [hx'_eq 0 (by omega)]
            congr 1
            apply sumRange_congr
            intro t ht
            rw [hx'_eq (t + 1) (by omega)]
          have hk_eq : k' = k := by
            change ceilK (a - 1) b x' y S = ceilK a b x y S
            unfold ceilK
            rw [hu', hpsi_eq]
          have hx_ge_k : k ≤ x (a - 1) := by
            change (psiS a b x y S + tri (u - 1) + u) / (u + 1) ≤ x (a - 1)
            apply ceilK_le_of_le
            have h0 : x 0 ≤ x (a - 1) := hxsort 0 (a - 1) (by omega) (by omega)
            have hsum_ub :
                sumRange (a - 1) (fun t => if S t then x (t + 1) - superCap b y t else 0) +
                sumIdxS a S ≤ u * x (a - 1) := by
              unfold sumIdxS
              rw [← sumRange_add]
              change _ ≤ countRange (a - 1) S * x (a - 1)
              rw [countRange_mul_const]
              apply sumRange_le
              intro t ht
              cases hSt : S t
              · simp
              · simp only [ite_true]
                have hle1 : x (t + 1) ≤ x (a - 1) := hxsort (t + 1) (a - 1) (by omega) (by omega)
                have hge1 : superCap b y t ≤ x (t + 1) := hSge t ht hSt
                have hcap_ge : superCap b y t ≥ t := by unfold superCap; omega
                omega
            unfold psiS
            have hmul : (u + 1) * x (a - 1) = u * x (a - 1) + x (a - 1) := by rw [Nat.add_mul, Nat.one_mul]
            omega
          have hmul_split : (a - 1 - u) * k = ((a - 1) - 1 - u) * k + k := by
            have e : a - 1 - u = ((a - 1) - 1 - u) + 1 := by omega
            calc (a - 1 - u) * k = (((a - 1) - 1 - u) + 1) * k := by rw [← e]
            _ = ((a - 1) - 1 - u) * k + 1 * k := Nat.add_mul _ _ _
            _ = ((a - 1) - 1 - u) * k + k := by rw [Nat.one_mul]
          rw [hk_eq] at hIH
          change (a - 1 - u) * k + tri (u - 1) + b * u ≤ sumNonS a x S + sumIdxS a S + sumYTerm a b y S
          omega
        · have hxlast_eq : x (a - 1) = a + b - 2 := by
            have := hxcap (a - 1) (by omega); omega
          have hpsi_drop : psiS (a - 1) b x' y S + (u + 1) ≥ psiS a b x y S := by
            unfold psiS
            rw [sumRange_sub_one (a - 1) (by omega)]
            have hsub : a - 1 - 1 = a - 2 := by omega
            rw [hsub, hlast]; simp only [Bool.false_eq_true, ite_false, Nat.add_zero]
            have hx0_drop : x 0 ≤ x' 0 + 1 := capVal_sub_one _ (x 0) (by have := hxcap 0 (by omega); omega)
            have hsum_drop :
                sumRange (a - 2) (fun t => if S t then x (t + 1) - superCap b y t else 0) ≤
                sumRange (a - 2) (fun t => if S t then x' (t + 1) - superCap b y t else 0) + u := by
              have hu_sum : u = sumRange (a - 2) (fun t => if S t then 1 else 0) := by
                rw [← hu']
                change countRange (a - 2) S = _
                have := countRange_mul_const (a - 2) 1 S
                omega
              rw [hu_sum, ← sumRange_add]
              apply sumRange_le
              intro t ht
              cases hSt : S t
              · simp
              · simp only [ite_true]
                have hcapx : x (t + 1) ≤ x' (t + 1) + 1 :=
                  capVal_sub_one ((a - 1) + b - 2) (x (t + 1)) (by have := hxcap (t + 1) (by omega); omega)
                omega
            omega
          have hk_le : k ≤ k' + 1 := by
            change (psiS a b x y S + tri (u - 1) + u) / (u + 1) ≤ k' + 1
            apply ceilK_le_of_le
            have hspec : psiS (a - 1) b x' y S + tri (u - 1) ≤ (u + 1) * k' := by
              change psiS (a - 1) b x' y S + tri (u - 1) ≤
                (u + 1) * ((psiS (a - 1) b x' y S + tri (cardS (a - 1) S - 1) + cardS (a - 1) S) / (cardS (a - 1) S + 1))
              rw [hu']
              exact ceilK_spec_le u _
            have hexp : (u + 1) * (k' + 1) = (u + 1) * k' + (u + 1) := by rw [Nat.mul_add, Nat.mul_one]
            omega
          have hk_ub : k ≤ u + b := by
            change (psiS a b x y S + tri (u - 1) + u) / (u + 1) ≤ u + b
            apply ceilK_le_of_le
            exact next_nonS_bound a b x y S ha hxsort hnonS hlast
          have hmul_split : (a - 1 - u) * k ≤ ((a - 1) - 1 - u) * k' + ((a - 1) - 1 - u) + k := by
            have e : a - 1 - u = ((a - 1) - 1 - u) + 1 := by omega
            have h1 : (a - 1 - u) * k = ((a - 1) - 1 - u) * k + k := by
              calc (a - 1 - u) * k = (((a - 1) - 1 - u) + 1) * k := by rw [← e]
              _ = ((a - 1) - 1 - u) * k + 1 * k := Nat.add_mul _ _ _
              _ = ((a - 1) - 1 - u) * k + k := by rw [Nat.one_mul]
            have h2 : ((a - 1) - 1 - u) * k ≤ ((a - 1) - 1 - u) * k' + ((a - 1) - 1 - u) := by
              calc ((a - 1) - 1 - u) * k ≤ ((a - 1) - 1 - u) * (k' + 1) := Nat.mul_le_mul_left _ hk_le
              _ = ((a - 1) - 1 - u) * k' + ((a - 1) - 1 - u) := by rw [Nat.mul_add, Nat.mul_one]
            omega
          change (a - 1 - u) * k + tri (u - 1) + b * u ≤ sumNonS a x S + sumIdxS a S + sumYTerm a b y S
          omega
      -- Subcase 2b: a - 1 in S (i.e. S (a - 2) = true)
      · have hlast_true : S (a - 2) = true := by
          cases h : S (a - 2)
          · exfalso; exact hlast h
          · rfl
        have hu' : cardS (a - 1) S = u - 1 := by
          have hcnt : cardS a S = cardS (a - 1) S + 1 := by
            unfold cardS
            rw [countRange_sub_one (a - 1) (by omega)]
            have hsub : a - 1 - 1 = a - 2 := by omega
            rw [hsub, hlast_true, b2n_true]
          omega
        let Tpred : Nat → Bool := fun i => S i && decide (x (i + 1) = a + b - 2)
        let t := countRange (a - 2) Tpred
        have hnonS_lt_top : ∀ j < a - 1, S j = false → x (j + 1) ≤ a + b - 3 := by
          intro j hj hSj
          have hlt : j < a - 2 := by
            by_cases h : j < a - 2
            · exact h
            · have : j = a - 2 := by omega
              rw [this, hlast_true] at hSj; cases hSj
          exact Nat.le_trans (hnonS j hj hSj) (by have := hcap_le' j (by omega); omega)
        have hinv_all : ∀ i < a - 1, (i = a - 2 ∨ Tpred i = true) →
            countRange i (fun j => !S j) = a - 1 - u := by
          intro i hi hcond
          have hall_below : ∀ j, i ≤ j → j < a - 1 → S j = true := by
            intro j hij hj
            cases hSj : S j
            · exfalso
              rcases hcond with rfl | hTi
              · have : j = a - 2 := by omega
                rw [this, hlast_true] at hSj; cases hSj
              · have hxe : x (i + 1) = a + b - 2 := by
                  simp only [Tpred, Bool.and_eq_true, decide_eq_true_eq] at hTi
                  exact hTi.2
                have hle1 : x (i + 1) ≤ x (j + 1) := hxsort (i + 1) (j + 1) (by omega) (by omega)
                have hle2 : x (j + 1) ≤ a + b - 3 := hnonS_lt_top j hj hSj
                omega
            · rfl
          have hrest : ∀ m, i ≤ m → m ≤ a - 1 →
              countRange m (fun j => !S j) = countRange i (fun j => !S j) := by
            intro m him hm
            induction m with
            | zero =>
              have hi0 : i = 0 := by omega
              rw [hi0]
            | succ m ihm =>
              by_cases him' : i ≤ m
              · rw [countRange_succ, hall_below m him' (by omega)]
                simp only [Bool.not_true, b2n_false, Nat.add_zero]
                exact ihm him' (by omega)
              · have hmi : m + 1 = i := by omega
                rw [hmi]
          have heq_full := hrest (a - 1) (by omega) (Nat.le_refl _)
          have hcompl := countRange_add_compl (a - 1) S
          change u + countRange (a - 1) (fun j => !S j) = a - 1 at hcompl
          omega
        have hDeltaS_lb : tri (u - 1) + (t + 1) * (a - 1 - u) ≤ sumIdxS a S := by
          unfold sumIdxS
          rw [sumIdx_eq_tri_add_inversions (a - 1) S]
          change tri (u - 1) + (t + 1) * (a - 1 - u) ≤
            tri (u - 1) + sumRange (a - 1) (fun i => if S i then countRange i (fun j => !S j) else 0)
          have hinv_lb : (t + 1) * (a - 1 - u) ≤
              sumRange (a - 1) (fun i => if S i then countRange i (fun j => !S j) else 0) := by
            rw [sumRange_sub_one (a - 1) (by omega)]
            have hsub : a - 1 - 1 = a - 2 := by omega
            rw [hsub, hlast_true]
            simp only [ite_true]
            rw [hinv_all (a - 2) (by omega) (Or.inl rfl)]
            have hmul : (t + 1) * (a - 1 - u) = t * (a - 1 - u) + (a - 1 - u) := by
              rw [Nat.add_mul, Nat.one_mul]
            rw [hmul]
            have hpre : t * (a - 1 - u) ≤
                sumRange (a - 2) (fun i => if S i then countRange i (fun j => !S j) else 0) := by
              change countRange (a - 2) Tpred * (a - 1 - u) ≤ _
              rw [countRange_mul_const]
              apply sumRange_le
              intro i hi
              cases hTi : Tpred i
              · simp
              · have hSi : S i = true := by
                  simp only [Tpred, Bool.and_eq_true] at hTi; exact hTi.1
                simp only [ite_true, hSi]
                rw [hinv_all i (by omega) (Or.inr hTi)]
                exact Nat.le_refl _
            omega
          omega
        by_cases hkt : k ≤ t + 1
        · have hmul : (a - 1 - u) * k ≤ (t + 1) * (a - 1 - u) := by
            rw [Nat.mul_comm (t + 1) (a - 1 - u)]
            exact Nat.mul_le_mul_left (a - 1 - u) hkt
          change (a - 1 - u) * k + tri (u - 1) + b * u ≤ sumNonS a x S + sumIdxS a S + sumYTerm a b y S
          omega
        · have hk_ge2 : k ≥ t + 2 := by omega
          have hx0_le : x 0 ≤ (a - 1) + b - 2 := by
            have hlt : countRange (a - 1) S < a - 1 := by change u < a - 1; omega
            rcases exists_false_of_count_lt (a - 1) S hlt with ⟨j, hj, hSj⟩
            have h1 : x 0 ≤ x (j + 1) := hxsort 0 (j + 1) (by omega) (by omega)
            have h2 : x (j + 1) ≤ a + b - 3 := hnonS_lt_top j hj hSj
            omega
          have hx'0 : x' 0 = x 0 := capVal_eq_of_le _ _ hx0_le
          have hcap_last : superCap b y (a - 2) = a + b - 2 := by
            unfold superCap
            have hall_y : countRange b (fun j => decide (y j ≤ a - 2)) = b := by
              unfold countRange
              have : sumRange b (fun j => b2n (decide (y j ≤ a - 2))) = sumRange b (fun _ => 1) := by
                apply sumRange_congr; intro j hj
                have hy : y j ≤ a - 2 := by have := hycap' j hj; omega
                simp [b2n, hy]
              rw [this, sumRange_const]; omega
            rw [hall_y]; omega
          have hpsi_drop : psiS a b x y S ≤ psiS (a - 1) b x' y S + t := by
            unfold psiS
            rw [sumRange_sub_one (a - 1) (by omega)]
            have hsub : a - 1 - 1 = a - 2 := by omega
            rw [hsub, hlast_true]
            simp only [ite_true]
            have hlast_zero : x (a - 2 + 1) - superCap b y (a - 2) = 0 := by
              have hsub2 : a - 2 + 1 = a - 1 := by omega
              rw [hsub2, hcap_last]
              have := hxcap (a - 1) (by omega)
              omega
            rw [hlast_zero, Nat.add_zero, hx'0]
            have hsum_drop :
                sumRange (a - 2) (fun i => if S i then x (i + 1) - superCap b y i else 0) ≤
                sumRange (a - 2) (fun i => if S i then x' (i + 1) - superCap b y i else 0) + t := by
              have ht_sum : t = sumRange (a - 2) (fun i => if Tpred i then 1 else 0) := by
                change countRange (a - 2) Tpred = _
                have := countRange_mul_const (a - 2) 1 Tpred
                omega
              rw [ht_sum, ← sumRange_add]
              apply sumRange_le
              intro i hi
              cases hSi : S i
              · simp [Tpred, hSi]
              · by_cases hxi : x (i + 1) = a + b - 2
                · have hTi : Tpred i = true := by simp [Tpred, hSi, hxi]
                  simp only [ite_true, hTi]
                  have hcapx : x (i + 1) ≤ x' (i + 1) + 1 :=
                    capVal_sub_one ((a - 1) + b - 2) (x (i + 1)) (by omega)
                  omega
                · have hTi : Tpred i = false := by simp [Tpred, hSi, hxi]
                  simp only [ite_true, hTi, Bool.false_eq_true, ite_false, Nat.add_zero]
                  have hle : x (i + 1) ≤ (a - 1) + b - 2 := by
                    have := hxcap (i + 1) (by omega); omega
                  have hxeq : x' (i + 1) = x (i + 1) := capVal_eq_of_le _ _ hle
                  rw [hxeq]
                  exact Nat.le_refl _
            omega
          let k' := ceilK (a - 1) b x' y S
          have hk_le : k ≤ k' + 1 := by
            have hspec : (u + 1) * (k - 1) + 1 ≤ psiS a b x y S + tri (u - 1) :=
              ceilK_spec_lt u (psiS a b x y S + tri (u - 1)) k rfl (by omega)
            have htri_step : tri (u - 1) = tri (u - 2) + (u - 1) := by
              by_cases hu1 : u = 1
              · rw [hu1]; simp [tri]
              · have e : u - 1 = (u - 2) + 1 := by omega
                rw [e, tri_succ (u - 2)]
            have hgt' : ((u - 1) + 1) * (k - 2) + 1 ≤ psiS (a - 1) b x' y S + tri ((u - 1) - 1) := by
              have hu_eq : (u - 1) + 1 = u := by omega
              have hu2 : (u - 1) - 1 = u - 2 := by omega
              rw [hu_eq, hu2]
              have hexp1 : (u + 1) * (k - 1) = u * (k - 1) + (k - 1) := by rw [Nat.add_mul, Nat.one_mul]
              have hexp2 : u * (k - 1) = u * (k - 2) + u := by
                have e : k - 1 = (k - 2) + 1 := by omega
                calc u * (k - 1) = u * ((k - 2) + 1) := by rw [← e]
                _ = u * (k - 2) + u * 1 := Nat.mul_add _ _ _
                _ = u * (k - 2) + u := by rw [Nat.mul_one]
              omega
            have hk'_ge : (k - 2) + 1 ≤ k' := by
              change (k - 2) + 1 ≤ (psiS (a - 1) b x' y S + tri (cardS (a - 1) S - 1) + cardS (a - 1) S) / (cardS (a - 1) S + 1)
              rw [hu']
              exact ceilK_ge_of_gt (u - 1) _ (k - 2) hgt'
            omega
          have hsumNonS_eq : sumNonS (a - 1) x' S = sumNonS a x S := by
            unfold sumNonS
            rw [sumRange_sub_one (a - 1) (by omega)]
            have hsub : a - 1 - 1 = a - 2 := by omega
            rw [hsub, hlast_true]; simp only [ite_true, Nat.add_zero]
            apply sumRange_congr
            intro i hi
            cases hSi : S i
            · simp only [Bool.false_eq_true, ite_false]
              exact capVal_eq_of_le _ _ (by have := hnonS_lt_top i (by omega) hSi; omega)
            · rfl
          have hidx_eq : sumIdxS a S = sumIdxS (a - 1) S + (a - 2) := by
            unfold sumIdxS
            rw [sumRange_sub_one (a - 1) (by omega)]
            have hsub : a - 1 - 1 = a - 2 := by omega
            rw [hsub, hlast_true]; simp only [ite_true]
          have hY_eq : sumYTerm a b y S = sumYTerm (a - 1) b y S + b := by
            unfold sumYTerm
            have hb_const : sumRange b (fun _ => 1) = b := by rw [sumRange_const]; omega
            calc sumRange b (fun j => y j + countRange (a - 1) (fun t => S t && decide (t ≥ y j)))
              _ = sumRange b (fun j => (y j + countRange (a - 1 - 1) (fun t => S t && decide (t ≥ y j))) + 1) := by
                  apply sumRange_congr
                  intro j hj
                  rw [countRange_sub_one (a - 1) (by omega)]
                  have hsub : a - 1 - 1 = a - 2 := by omega
                  rw [hsub, hlast_true, Bool.true_and]
                  have hge : a - 2 ≥ y j := by have := hycap' j hj; omega
                  simp [b2n, hge]
                  omega
              _ = sumRange b (fun j => y j + countRange (a - 1 - 1) (fun t => S t && decide (t ≥ y j))) +
                  sumRange b (fun _ => 1) := sumRange_add _ _ _
              _ = sumRange b (fun j => y j + countRange (a - 1 - 1) (fun t => S t && decide (t ≥ y j))) + b := by
                  rw [hb_const]
          have hIH := ih (a - 1) b x' y S (by omega) (by omega)
            (fun i j hij hj => capVal_mono _ _ _ (hxsort i j hij (by omega)))
            (fun i hi => capVal_le _ _)
            hysort hycap' hnonS' hSge'
          change ((a - 1) - 1 - cardS (a - 1) S) * k' + tri (cardS (a - 1) S - 1) + b * cardS (a - 1) S ≤
            sumNonS (a - 1) x' S + sumIdxS (a - 1) S + sumYTerm (a - 1) b y S at hIH
          rw [hu', hsumNonS_eq] at hIH
          have hcoeff : (a - 1) - 1 - (u - 1) = a - 1 - u := by omega
          rw [hcoeff] at hIH
          have hmul_k : (a - 1 - u) * k ≤ (a - 1 - u) * k' + (a - 1 - u) := by
            calc (a - 1 - u) * k ≤ (a - 1 - u) * (k' + 1) := Nat.mul_le_mul_left _ hk_le
            _ = (a - 1 - u) * k' + (a - 1 - u) := by rw [Nat.mul_add, Nat.mul_one]
          have htri_step : tri (u - 1) = tri (u - 1 - 1) + (u - 1) := by
            by_cases hu1 : u = 1
            · rw [hu1]; rfl
            · have e : (u - 1 - 1) + 1 = u - 1 := by omega
              calc tri (u - 1) = tri ((u - 1 - 1) + 1) := by rw [e]
              _ = tri (u - 1 - 1) + ((u - 1 - 1) + 1) := tri_succ _
              _ = tri (u - 1 - 1) + (u - 1) := by rw [e]
          have hbu : b * u = b * (u - 1) + b := by
            have e : u = (u - 1) + 1 := by omega
            calc b * u = b * ((u - 1) + 1) := by rw [← e]
            _ = b * (u - 1) + b * 1 := Nat.mul_add _ _ _
            _ = b * (u - 1) + b := by rw [Nat.mul_one]
          change (a - 1 - u) * k + tri (u - 1) + b * u ≤ sumNonS a x S + sumIdxS a S + sumYTerm a b y S
          omega

/-- Bridge `k >= u` rank upper bound: `Psi <= R(u, k - u)`. -/
theorem hirzebruch_bridge_k_ge_u (u k Psi : Nat)
    (hku : k ≥ u)
    (hPsi_le : Psi + tri (u - 1) ≤ (u + 1) * k) :
    Psi ≤ hirzebruchR u (k - u) := by
  have h1 := two_mul_hirzebruchR u (k - u)
  have h2 := two_mul_tri (u - 1)
  have hmk : k = (k - u) + u := by omega
  have htri_u : (u - 1) * (u - 1 + 1) = (u - 1) * u := by
    cases u with
    | zero => simp
    | succ u' => rfl
  rw [htri_u] at h2
  have p1 : 2 * (u + 1) * k = 2 * (u + 1) * (k - u) + 2 * (u + 1) * u := by
    calc 2 * (u + 1) * k = 2 * (u + 1) * ((k - u) + u) := by rw [← hmk]
    _ = 2 * (u + 1) * (k - u) + 2 * (u + 1) * u := Nat.mul_add _ _ _
  have p2 : 2 * (u + 1) * u + 2 = (u + 1) * (u + 2) + (u - 1) * u := by
    cases u with
    | zero => simp
    | succ u' =>
      simp only [Nat.add_sub_cancel]
      have q1 : 2 * (u' + 1 + 1) * (u' + 1) = 2 * (u' * u') + 6 * u' + 4 := by
        simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
        have c1 : 2 * u' * u' = 2 * (u' * u') := Nat.mul_assoc 2 u' u'
        omega
      have q2 : (u' + 1 + 1) * (u' + 1 + 2) = u' * u' + 5 * u' + 6 := by
        simp only [Nat.mul_add, Nat.add_mul]; omega
      have q3 : u' * (u' + 1) = u' * u' + u' := by rw [Nat.mul_add, Nat.mul_one]
      omega
  have hmul2 : 2 * Psi + (u - 1) * u ≤ 2 * (u + 1) * k := by
    have : 2 * (Psi + tri (u - 1)) ≤ 2 * ((u + 1) * k) := Nat.mul_le_mul_left 2 hPsi_le
    rw [Nat.mul_add, h2, ← Nat.mul_assoc] at this
    exact this
  have hge : 2 ≤ (u + 1) * (u + 2) := by
    calc 2 = 1 * 2 := rfl
    _ ≤ (u + 1) * (u + 2) := Nat.mul_le_mul (by omega) (by omega)
  omega

/-- Bridge `k >= u` degree-excess bound: `d + R(u, k - u) >= deg(u, k - u) + Psi`. -/
theorem hirzebruch_deg_excess_k_ge_u (a b u k Psi d : Nat)
    (ha : a ≥ 1) (hu : u ≤ a - 1) (hku : k ≥ u)
    (hdeg_ineq : (a - 1 - u) * k + tri (u - 1) + b * u + Psi ≤ d) :
    d + hirzebruchR u (k - u) ≥ hirzebruchDeg a b u (k - u) + Psi := by
  have hR := two_mul_hirzebruchR u (k - u)
  have htri := two_mul_tri (u - 1)
  have htri_u : (u - 1) * (u - 1 + 1) = (u - 1) * u := by
    cases u with
    | zero => simp
    | succ u' => rfl
  rw [htri_u] at htri
  unfold hirzebruchDeg
  have hkm : k = (k - u) + u := by omega
  have ha_eq : a = (a - 1 - u) + (u + 1) := by omega
  have p1 : 2 * ((k - u) * a) = 2 * ((a - 1 - u) * (k - u)) + 2 * (u + 1) * (k - u) := by
    have c1 : 2 * ((k - u) * (a - 1 - u)) = 2 * ((a - 1 - u) * (k - u)) := by
      rw [Nat.mul_comm (k - u) (a - 1 - u)]
    have c2 : 2 * ((k - u) * (u + 1)) = 2 * (u + 1) * (k - u) := by
      rw [Nat.mul_comm (k - u) (u + 1), ← Nat.mul_assoc]
    calc 2 * ((k - u) * a)
      _ = 2 * ((k - u) * ((a - 1 - u) + (u + 1))) := by rw [← ha_eq]
      _ = 2 * ((k - u) * (a - 1 - u) + (k - u) * (u + 1)) := by rw [Nat.mul_add]
      _ = 2 * ((k - u) * (a - 1 - u)) + 2 * ((k - u) * (u + 1)) := Nat.mul_add _ _ _
      _ = 2 * ((a - 1 - u) * (k - u)) + 2 * (u + 1) * (k - u) := by rw [c1, c2]
  have p2 : 2 * ((a - 1 - u) * k) = 2 * ((a - 1 - u) * (k - u)) + 2 * ((a - 1 - u) * u) := by
    calc 2 * ((a - 1 - u) * k) = 2 * ((a - 1 - u) * ((k - u) + u)) := by rw [← hkm]
    _ = 2 * ((a - 1 - u) * (k - u) + (a - 1 - u) * u) := by rw [Nat.mul_add]
    _ = 2 * ((a - 1 - u) * (k - u)) + 2 * ((a - 1 - u) * u) := Nat.mul_add _ _ _
  have p3 : 2 * (u * (a + b)) = 2 * ((a - 1 - u) * u) + 2 * ((u + 1) * u) + 2 * (b * u) := by
    have s1 : u * (((a - 1 - u) + (u + 1)) + b) = u * (a - 1 - u) + u * (u + 1) + u * b := by
      rw [Nat.mul_add, Nat.mul_add]
    have s2 : 2 * (u * (a - 1 - u) + u * (u + 1) + u * b) =
        2 * (u * (a - 1 - u)) + 2 * (u * (u + 1)) + 2 * (u * b) := by
      rw [Nat.mul_add, Nat.mul_add]
    calc 2 * (u * (a + b))
      _ = 2 * (u * (((a - 1 - u) + (u + 1)) + b)) := by rw [← ha_eq]
      _ = 2 * (u * (a - 1 - u) + u * (u + 1) + u * b) := by rw [s1]
      _ = 2 * (u * (a - 1 - u)) + 2 * (u * (u + 1)) + 2 * (u * b) := s2
      _ = 2 * ((a - 1 - u) * u) + 2 * ((u + 1) * u) + 2 * (b * u) := by
          rw [Nat.mul_comm u (a - 1 - u), Nat.mul_comm u (u + 1), Nat.mul_comm u b]
  have p4 : 2 * ((u + 1) * u) + 2 = (u - 1) * u + (u + 1) * (u + 2) := by
    cases u with
    | zero => simp
    | succ u' =>
      simp only [Nat.add_sub_cancel]
      have q1 : 2 * ((u' + 1 + 1) * (u' + 1)) = 2 * (u' * u') + 6 * u' + 4 := by
        simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]; omega
      have q2 : (u' + 1 + 1) * (u' + 1 + 2) = u' * u' + 5 * u' + 6 := by
        simp only [Nat.mul_add, Nat.add_mul]; omega
      have q3 : u' * (u' + 1) = u' * u' + u' := by rw [Nat.mul_add, Nat.mul_one]
      omega
  have hge : 2 ≤ (u + 1) * (u + 2) := by
    calc 2 = 1 * 2 := rfl
    _ ≤ (u + 1) * (u + 2) := Nat.mul_le_mul (by omega) (by omega)
  omega

/-- Direct `k < u` bound (Lemma 3.4 / Theorem 3.5): when `S = {i : x_i > c_i}`,
    `sumNonS + sumIdxS >= (a - 1 - u) * u + tri (u - 1)`. -/
theorem k_lt_u_direct_bound (a b : Nat) (x y : Nat → Nat) (S : Nat → Bool)
    (ha : a ≥ 2)
    (hxsort : ∀ i j, i ≤ j → j < a → x i ≤ x j)
    (hSgt : ∀ t < a - 1, S t = true → superCap b y t + 1 ≤ x (t + 1)) :
    (a - 1 - cardS a S) * cardS a S + tri (cardS a S - 1) ≤ sumNonS a x S + sumIdxS a S := by
  have hdouble : ∀ n,
      sumRange n (fun t => if S t then countRange t (fun j => !S j) else 0) =
      sumRange n (fun j => if S j then 0 else countRange n S - countRange j S) := by
    intro n
    induction n with
    | zero => simp [sumRange]
    | succ n ih =>
      rw [sumRange_succ, sumRange_succ]
      cases hSn : S n
      · simp only [Bool.false_eq_true, ite_false, Nat.add_zero]
        have hcnt : countRange (n + 1) S = countRange n S := by
          rw [countRange_succ, hSn, b2n_false, Nat.add_zero]
        rw [hcnt, Nat.sub_self, Nat.add_zero, ih]
      · simp only [ite_true, Nat.add_zero]
        have hcnt : countRange (n + 1) S = countRange n S + 1 := by
          rw [countRange_succ, hSn, b2n_true]
        rw [hcnt, ih]
        have hinc :
            sumRange n (fun j => if S j then 0 else countRange n S + 1 - countRange j S) =
            sumRange n (fun j => if S j then 0 else countRange n S - countRange j S) +
            countRange n (fun j => !S j) := by
          have hcompl_sum : countRange n (fun j => !S j) =
              sumRange n (fun j => if S j then 0 else 1) := by
            unfold countRange
            apply sumRange_congr; intro j _; cases hSj : S j <;> simp [b2n, hSj]
          rw [hcompl_sum, ← sumRange_add]
          apply sumRange_congr
          intro j hj
          cases S j
          · simp only [Bool.false_eq_true, ite_false]
            have hle := countRange_mono_len j n S (by omega)
            omega
          · simp
        rw [hinc]
  have hxj_ge : ∀ j < a - 1, S j = false → countRange j S ≤ x (j + 1) := by
    intro j hj hSj
    by_cases h0 : countRange j S = 0
    · omega
    · have hmax : ∀ m, countRange m S ≥ 1 → ∃ s < m, S s = true ∧ countRange m S ≤ s + 1 := by
        intro m
        induction m with
        | zero => simp [countRange, sumRange]
        | succ m ihm =>
          intro hpos
          cases hSm : S m
          · rw [countRange_succ, hSm, b2n_false, Nat.add_zero] at hpos ⊢
            rcases ihm hpos with ⟨s, hs, hSs, hle⟩
            exact ⟨s, by omega, hSs, hle⟩
          · have hle : countRange (m + 1) S ≤ m + 1 := countRange_le (m + 1) S
            exact ⟨m, by omega, hSm, hle⟩
      rcases hmax j (by omega) with ⟨s, hsj, hSs, hcnt_le⟩
      have h1 : superCap b y s + 1 ≤ x (s + 1) := hSgt s (by omega) hSs
      have h2 : x (s + 1) ≤ x (j + 1) := hxsort (s + 1) (j + 1) (by omega) (by omega)
      have h3 : superCap b y s ≥ s := by unfold superCap; omega
      omega
  unfold sumNonS sumIdxS cardS
  rw [sumIdx_eq_tri_add_inversions (a - 1) S, hdouble (a - 1)]
  have hnonS_cnt : countRange (a - 1) (fun j => !S j) = a - 1 - countRange (a - 1) S := by
    have := countRange_add_compl (a - 1) S
    omega
  have hmul : (a - 1 - countRange (a - 1) S) * countRange (a - 1) S =
      sumRange (a - 1) (fun j => if S j then 0 else countRange (a - 1) S) := by
    rw [← hnonS_cnt, countRange_mul_const]
    apply sumRange_congr; intro j _; cases S j <;> simp
  have hsum_ge :
      sumRange (a - 1) (fun j => if S j then 0 else countRange (a - 1) S) ≤
      sumRange (a - 1) (fun j => if S j then 0 else x (j + 1)) +
      sumRange (a - 1) (fun j => if S j then 0 else countRange (a - 1) S - countRange j S) := by
    rw [← sumRange_add]
    apply sumRange_le
    intro j hj
    cases hSj : S j
    · simp only [Bool.false_eq_true, ite_false]
      have h1 := hxj_ge j hj hSj
      have h2 := countRange_mono_len j (a - 1) S (by omega)
      omega
    · simp
  omega

-- ============================================================================
-- SECTION 3: THEOREM 4.1 — SPLIT-GRAPH LINEAR REGIME, LOW RANKS & SLOPE VIOLATIONS
-- ============================================================================

/-- Exact initial linear regime lower bound (Theorem 4.1(iii)):
    for all `a >= 3`, `b >= 1`, `u <= a - 1`, `R(u, m) >= r`, and
    `r <= floor(b/a) + ceil(b/a)`, every Hirzebruch candidate satisfies
    `deg(u, m) - (R(u, m) - r) >= r * a`. -/
theorem split_linear_regime_lb (a b u m r : Nat)
    (ha : a ≥ 3) (hb : b ≥ 1) (hu : u ≤ a - 1) (hR : hirzebruchR u m ≥ r)
    (hr : r ≤ b / a + (b + a - 1) / a) :
    hirzebruchDeg a b u m + r ≥ r * a + hirzebruchR u m := by
  by_cases hu0 : u = 0
  · subst hu0
    unfold hirzebruchR at hR
    unfold hirzebruchDeg hirzebruchR
    simp only [Nat.zero_add, Nat.one_mul, tri_one, Nat.add_sub_cancel, Nat.zero_mul, Nat.add_zero] at hR ⊢
    have hmul : m * a = r * a + (m - r) * a := by
      rw [← Nat.add_mul]; congr 1; omega
    have hge : (m - r) * a ≥ m - r := by
      calc (m - r) * a ≥ (m - r) * 1 := Nat.mul_le_mul_left _ (by omega)
      _ = m - r := Nat.mul_one _
    omega
  · -- u >= 1: write b = q * a + t with 1 <= t <= a
    let q := (b - 1) / a
    let t := (b - 1) % a + 1
    have hbt : b = q * a + t := by
      have hdiv : a * q + (b - 1) % a = b - 1 := Nat.div_add_mod (b - 1) a
      have hcomm : a * q = q * a := Nat.mul_comm a q
      omega
    have ht_lo : t ≥ 1 := by omega
    have ht_hi : t ≤ a := by
      have hmod := Nat.mod_lt (b - 1) (by omega : 0 < a)
      omega
    have hr0_case : (t < a ∧ b / a + (b + a - 1) / a = 2 * q + 1) ∨
                    (t = a ∧ b / a + (b + a - 1) / a = 2 * q + 2) := by
      by_cases hta : t < a
      · left
        refine ⟨hta, ?_⟩
        have h1 : b / a = q := by
          have : b = a * q + t := by rw [Nat.mul_comm]; exact hbt
          rw [this, Nat.mul_add_div (by omega : 0 < a), Nat.div_eq_of_lt hta]; omega
        have h2 : (b + a - 1) / a = q + 1 := by
          have : b + a - 1 = a * (q + 1) + (t - 1) := by
            rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm a q]; omega
          rw [this, Nat.mul_add_div (by omega : 0 < a), Nat.div_eq_of_lt (by omega : t - 1 < a)]
        omega
      · right
        have hteq : t = a := by omega
        refine ⟨hteq, ?_⟩
        have hb_eq : b = a * (q + 1) := by
          rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm a q]; omega
        have h1 : b / a = q + 1 := by
          rw [hb_eq, Nat.mul_div_right _ (by omega : 0 < a)]
        have h2 : (b + a - 1) / a = q + 1 := by
          have : b + a - 1 = a * (q + 1) + (a - 1) := by omega
          rw [this, Nat.mul_add_div (by omega : 0 < a), Nat.div_eq_of_lt (by omega : a - 1 < a)]
        omega
    let s := 2 * m + u + 1
    let h := hirzebruchR u m - r
    have hR2 := two_mul_hirzebruchR u m
    have hR_s : 2 * hirzebruchR u m + 2 = (u + 1) * s + u + 1 := by
      have hge : 2 ≤ (u + 1) * (u + 2) := by
        calc 2 = 1 * 2 := rfl
        _ ≤ (u + 1) * (u + 2) := Nat.mul_le_mul (by omega) (by omega)
      have hexp : (u + 1) * (2 * m + u + 1) + u + 1 = 2 * (u + 1) * m + (u + 1) * (u + 2) := by
        simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
        have c1 : (u + 1) * (2 * m) = 2 * (u + 1) * m := by
          rw [← Nat.mul_assoc, Nat.mul_comm (u + 1) 2]
        have c2 : u * (2 * m) = 2 * u * m := by rw [← Nat.mul_assoc, Nat.mul_comm u 2]
        omega
      change 2 * hirzebruchR u m + 2 = (u + 1) * (2 * m + u + 1) + u + 1
      omega
    have hgap_id : 2 * (hirzebruchDeg a b u m + r) + u * s * a =
        2 * (r * a + hirzebruchR u m) + 2 * u * b + 2 * (a - 1) * h := by
      unfold hirzebruchDeg
      have hrh : r + h = hirzebruchR u m := by omega
      have hcoeff : 2 * (m + u) + u * s = 2 * hirzebruchR u m := by
        have hge : 2 ≤ (u + 1) * (u + 2) := by
          calc 2 = 1 * 2 := rfl
          _ ≤ (u + 1) * (u + 2) := Nat.mul_le_mul (by omega) (by omega)
        have h1 : u * (2 * m + u + 1) = 2 * u * m + u * u + u := by
          simp only [Nat.mul_add, Nat.mul_one]
          have c1 : u * (2 * m) = 2 * u * m := by rw [← Nat.mul_assoc, Nat.mul_comm u 2]
          omega
        have h2 : 2 * (u + 1) * m = 2 * u * m + 2 * m := by
          simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
        have h3 : (u + 1) * (u + 2) = u * u + 3 * u + 2 := by
          simp only [Nat.mul_add, Nat.add_mul]; omega
        change 2 * (m + u) + u * (2 * m + u + 1) = 2 * hirzebruchR u m
        omega
      have hmul_a : (2 * (m + u) + u * s) * a = 2 * hirzebruchR u m * a := by rw [hcoeff]
      have hleft : 2 * (m * a + u * (a + b)) + u * s * a = (2 * (m + u) + u * s) * a + 2 * u * b := by
        simp only [Nat.mul_add, Nat.add_mul]
        have c1 : 2 * (m * a) = 2 * m * a := (Nat.mul_assoc 2 m a).symm
        have c2 : 2 * (u * a) = 2 * u * a := (Nat.mul_assoc 2 u a).symm
        have c3 : 2 * (u * b) = 2 * u * b := (Nat.mul_assoc 2 u b).symm
        omega
      have hright : 2 * (r * a + hirzebruchR u m) + 2 * (a - 1) * h =
          2 * hirzebruchR u m * a + 2 * r := by
        have h1 : 2 * (a - 1) * h + 2 * h = 2 * h * a := by
          have e : (a - 1) + 1 = a := by omega
          have p1 : 2 * (a - 1) * h + 2 * h = 2 * ((a - 1) + 1) * h := by
            simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
          rw [p1, e, Nat.mul_assoc, Nat.mul_comm a h, ← Nat.mul_assoc]
        have h2 : 2 * (r * a) + 2 * h * a = 2 * hirzebruchR u m * a := by
          rw [← Nat.mul_assoc, ← Nat.add_mul, ← Nat.mul_add, hrh]
        omega
      omega
    -- It suffices to prove u * s * a <= 2 * u * b + 2 * (a - 1) * h!
    suffices hkey : u * s * a ≤ 2 * u * b + 2 * (a - 1) * h by omega
    -- Subcase 1: s * a <= 2 * b -> immediate!
    by_cases hsa : s * a ≤ 2 * b
    · have : u * (s * a) ≤ u * (2 * b) := Nat.mul_le_mul_left u hsa
      have c1 : u * (s * a) = u * s * a := (Nat.mul_assoc u s a).symm
      have c2 : u * (2 * b) = 2 * u * b := by rw [← Nat.mul_assoc, Nat.mul_comm u 2]
      omega
    · -- s * a > 2 * b, so s >= 2 * q + 1 (since 2 * b >= 2 * q * a + 2 > (2*q) * a)
      have hs_ge1 : s ≥ 2 * q + 1 := by
        by_cases hle : s ≤ 2 * q
        · have h1 : s * a ≤ (2 * q) * a := Nat.mul_le_mul_right a hle
          have h2 : 2 * b = (2 * q) * a + 2 * t := by
            rw [hbt, Nat.mul_add, ← Nat.mul_assoc]
          omega
        · omega
      rcases hr0_case with ⟨hta, hr0⟩ | ⟨hteq, hr0⟩
      · -- Case t < a, r0 = 2*q + 1
        have h2h : 2 * h + 2 * (2 * q + 1) + 1 ≥ (u + 1) * s + u := by omega
        by_cases hs_eq : s = 2 * q + 1
        · -- s = 2*q + 1: u = 1 is impossible by parity (s = 2*m + 2 is even), so u >= 2!
          have hu2 : u ≥ 2 := by
            have hs_def : s = 2 * m + u + 1 := rfl
            omega
          have h2h_lb : 2 * h ≥ 2 * (u - 1) := by
            have h1 : (u + 1) * (2 * q + 1) + u = 2 * (2 * q + 1) + (u - 1) * (2 * q + 2) + 1 := by
              have e : u + 1 = 2 + (u - 1) := by omega
              calc (u + 1) * (2 * q + 1) + u
                _ = (2 + (u - 1)) * (2 * q + 1) + u := by rw [← e]
                _ = 2 * (2 * q + 1) + (u - 1) * (2 * q + 1) + u := by rw [Nat.add_mul]
                _ = 2 * (2 * q + 1) + ((u - 1) * (2 * q + 1) + (u - 1)) + 1 := by omega
                _ = 2 * (2 * q + 1) + (u - 1) * (2 * q + 2) + 1 := by
                    rw [← Nat.mul_add_one]
            have h2 : (u - 1) * (2 * q + 2) ≥ 2 * (u - 1) := by
              calc (u - 1) * (2 * q + 2) ≥ (u - 1) * 2 := Nat.mul_le_mul_left _ (by omega)
              _ = 2 * (u - 1) := Nat.mul_comm _ 2
            rw [hs_eq] at h2h
            omega
          have hmul_h : (a - 1) * (2 * h) ≥ (a - 1) * (2 * (u - 1)) := Nat.mul_le_mul_left _ h2h_lb
          have h2h_comm : 2 * (a - 1) * h = (a - 1) * (2 * h) := by
            rw [Nat.mul_assoc, Nat.mul_comm (a - 1) h, ← Nat.mul_assoc, Nat.mul_comm (2 * h) (a - 1)]
          have husa : u * s * a = 2 * u * (q * a) + u * a := by
            rw [hs_eq, Nat.mul_add, Nat.add_mul, Nat.mul_one]
            have c1 : u * (2 * q) * a = 2 * u * (q * a) := by
              calc u * (2 * q) * a = (u * 2 * q) * a := by rw [← Nat.mul_assoc]
              _ = (2 * u * q) * a := by rw [Nat.mul_comm u 2]
              _ = 2 * u * (q * a) := Nat.mul_assoc (2 * u) q a
            omega
          have h2ub : 2 * u * b = 2 * u * (q * a) + 2 * u * t := by
            rw [hbt, Nat.mul_add]
          have h2ut : 2 * u * t ≥ 2 * u := by
            calc 2 * u * t ≥ 2 * u * 1 := Nat.mul_le_mul_left _ ht_lo
            _ = 2 * u := Nat.mul_one _
          have hmain : (a - 1) * (2 * (u - 1)) + 2 * u ≥ u * a := by
            have p1 : (a - 1) * (2 * (u - 1)) = 2 * ((a - 1) * (u - 1)) := by
              rw [← Nat.mul_assoc, Nat.mul_comm (a - 1) 2, Nat.mul_assoc]
            have p2 : (a - 1) * (u - 1) + (a - 1) + u = u * a := by
              have eu : u = (u - 1) + 1 := by omega
              have ea : a = (a - 1) + 1 := by omega
              calc (a - 1) * (u - 1) + (a - 1) + u
                _ = (a - 1) * (u - 1) + (a - 1) * 1 + u := by rw [Nat.mul_one]
                _ = (a - 1) * ((u - 1) + 1) + u := by rw [← Nat.mul_add]
                _ = (a - 1) * u + u := by rw [← eu]
                _ = (a - 1) * u + 1 * u := by rw [Nat.one_mul]
                _ = ((a - 1) + 1) * u := (Nat.add_mul _ _ _).symm
                _ = a * u := by rw [← ea]
                _ = u * a := Nat.mul_comm a u
            have p3 : (a - 1) * (u - 1) ≥ a - 1 := by
              calc (a - 1) * (u - 1) ≥ (a - 1) * 1 := Nat.mul_le_mul_left _ (by omega)
              _ = a - 1 := Nat.mul_one _
            omega
          omega
        · -- s >= 2*q + 2: write s = (2*q + 2) + d
          let d := s - (2 * q + 2)
          have hsd : s = (2 * q + 2) + d := by omega
          have h2h_lb : 2 * h ≥ 3 * u - 1 + (u + 1) * d := by
            have hexp : (u + 1) * s + u = 2 * (2 * q + 1) + 2 * (u - 1) * q + (3 * u - 1) + (u + 1) * d + 1 := by
              have e : u + 1 = (u - 1) + 2 := by omega
              rw [hsd, Nat.mul_add]
              have p1 : (u + 1) * (2 * q + 2) = 2 * (u - 1) * q + 4 * q + 2 * u + 2 := by
                calc (u + 1) * (2 * q + 2)
                  _ = ((u - 1) + 2) * (2 * q + 2) := by rw [← e]
                  _ = (u - 1) * (2 * q) + (u - 1) * 2 + 2 * (2 * q) + 4 := by
                      simp only [Nat.add_mul, Nat.mul_add]; omega
                  _ = 2 * (u - 1) * q + 4 * q + 2 * u + 2 := by
                      have c1 : (u - 1) * (2 * q) = 2 * (u - 1) * q := by
                        rw [← Nat.mul_assoc, Nat.mul_comm (u - 1) 2]
                      omega
              omega
            omega
          have h2h_comm : 2 * (a - 1) * h = (a - 1) * (2 * h) := by
            rw [Nat.mul_assoc, Nat.mul_comm (a - 1) h, ← Nat.mul_assoc, Nat.mul_comm (2 * h) (a - 1)]
          have hmul_h : (a - 1) * (2 * h) ≥ (a - 1) * (3 * u - 1) + (a - 1) * ((u + 1) * d) := by
            rw [← Nat.mul_add]; exact Nat.mul_le_mul_left _ h2h_lb
          -- Coefficient of d: (a - 1) * (u + 1) >= u * a since u <= a - 1!
          have hd_part : (a - 1) * ((u + 1) * d) ≥ u * d * a := by
            have hc : (a - 1) * (u + 1) ≥ u * a := by
              have ea : a = (a - 1) + 1 := by omega
              calc u * a = u * ((a - 1) + 1) := by rw [← ea]
              _ = (a - 1) * u + u := by rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm u (a - 1)]
              _ ≤ (a - 1) * u + (a - 1) := by omega
              _ = (a - 1) * (u + 1) := by rw [Nat.mul_add, Nat.mul_one]
            calc (a - 1) * ((u + 1) * d) = ((a - 1) * (u + 1)) * d := (Nat.mul_assoc _ _ _).symm
            _ ≥ (u * a) * d := Nat.mul_le_mul_right d hc
            _ = u * d * a := by rw [Nat.mul_assoc, Nat.mul_comm a d, ← Nat.mul_assoc]
          have husa : u * s * a = 2 * u * (q * a) + 2 * u * a + u * d * a := by
            rw [hsd, Nat.mul_add, Nat.add_mul, Nat.mul_add, Nat.add_mul]
            have c1 : u * (2 * q) * a = 2 * u * (q * a) := by
              calc u * (2 * q) * a = (u * 2 * q) * a := by rw [← Nat.mul_assoc]
              _ = (2 * u * q) * a := by rw [Nat.mul_comm u 2]
              _ = 2 * u * (q * a) := Nat.mul_assoc (2 * u) q a
            have c2 : u * 2 * a = 2 * u * a := by rw [Nat.mul_comm u 2]
            omega
          have h2ub : 2 * u * b = 2 * u * (q * a) + 2 * u * t := by rw [hbt, Nat.mul_add]
          have h2ut : 2 * u * t ≥ 2 * u := by
            calc 2 * u * t ≥ 2 * u * 1 := Nat.mul_le_mul_left _ ht_lo
            _ = 2 * u := Nat.mul_one _
          -- Remaining constant: (a - 1) * (3*u - 1) + 2*u >= 2*u*a!
          have hconst : (a - 1) * (3 * u - 1) + 2 * u ≥ 2 * u * a := by
            have ea : a = (a - 1) + 1 := by omega
            have h1 : 2 * u * a = (a - 1) * (2 * u) + 2 * u := by
              calc 2 * u * a = 2 * u * ((a - 1) + 1) := by rw [← ea]
              _ = 2 * u * (a - 1) + 2 * u := by rw [Nat.mul_add, Nat.mul_one]
              _ = (a - 1) * (2 * u) + 2 * u := by rw [Nat.mul_comm (2 * u) (a - 1)]
            have h2 : (a - 1) * (3 * u - 1) ≥ (a - 1) * (2 * u) :=
              Nat.mul_le_mul_left _ (by omega)
            omega
          omega
      · -- Case t = a (b = (q+1)*a, r0 = 2*q + 2): since s*a > 2*b = (2*q+2)*a, s >= 2*q + 3!
        have hs_ge3 : s ≥ 2 * q + 3 := by
          by_cases hle : s ≤ 2 * q + 2
          · have h1 : s * a ≤ (2 * q + 2) * a := Nat.mul_le_mul_right a hle
            have h2 : 2 * b = (2 * q + 2) * a := by
              rw [hbt, hteq, Nat.mul_add, Nat.add_mul, ← Nat.mul_assoc]
            omega
          · omega
        have h2h : 2 * h + 2 * (2 * q + 2) + 1 ≥ (u + 1) * s + u := by omega
        let d := s - (2 * q + 3)
        have hsd : s = (2 * q + 3) + d := by omega
        have h2h_lb : 2 * h ≥ 4 * u - 2 + (u + 1) * d := by
          have hexp : (u + 1) * s + u = 2 * (2 * q + 2) + 2 * (u - 1) * q + (4 * u - 2) + (u + 1) * d + 1 := by
            have e : u + 1 = (u - 1) + 2 := by omega
            rw [hsd, Nat.mul_add]
            have p1 : (u + 1) * (2 * q + 3) = 2 * (u - 1) * q + 4 * q + 3 * u + 3 := by
              calc (u + 1) * (2 * q + 3)
                _ = ((u - 1) + 2) * (2 * q + 3) := by rw [← e]
                _ = (u - 1) * (2 * q) + (u - 1) * 3 + 2 * (2 * q) + 6 := by
                    simp only [Nat.add_mul, Nat.mul_add]; omega
                _ = 2 * (u - 1) * q + 4 * q + 3 * u + 3 := by
                    have c1 : (u - 1) * (2 * q) = 2 * (u - 1) * q := by
                      rw [← Nat.mul_assoc, Nat.mul_comm (u - 1) 2]
                    omega
            omega
          omega
        have h2h_comm : 2 * (a - 1) * h = (a - 1) * (2 * h) := by
          rw [Nat.mul_assoc, Nat.mul_comm (a - 1) h, ← Nat.mul_assoc, Nat.mul_comm (2 * h) (a - 1)]
        have hmul_h : (a - 1) * (2 * h) ≥ (a - 1) * (4 * u - 2) + (a - 1) * ((u + 1) * d) := by
          rw [← Nat.mul_add]; exact Nat.mul_le_mul_left _ h2h_lb
        have hd_part : (a - 1) * ((u + 1) * d) ≥ u * d * a := by
          have hc : (a - 1) * (u + 1) ≥ u * a := by
            have ea : a = (a - 1) + 1 := by omega
            calc u * a = u * ((a - 1) + 1) := by rw [← ea]
            _ = (a - 1) * u + u := by rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm u (a - 1)]
            _ ≤ (a - 1) * u + (a - 1) := by omega
            _ = (a - 1) * (u + 1) := by rw [Nat.mul_add, Nat.mul_one]
          calc (a - 1) * ((u + 1) * d) = ((a - 1) * (u + 1)) * d := (Nat.mul_assoc _ _ _).symm
          _ ≥ (u * a) * d := Nat.mul_le_mul_right d hc
          _ = u * d * a := by rw [Nat.mul_assoc, Nat.mul_comm a d, ← Nat.mul_assoc]
        have husa : u * s * a = 2 * u * b + u * a + u * d * a := by
          have h2b_eq : 2 * b = (2 * q + 2) * a := by
            rw [hbt, hteq, Nat.mul_add, Nat.add_mul, ← Nat.mul_assoc]
          have h2ub_eq : 2 * u * b = u * ((2 * q + 2) * a) := by
            rw [← h2b_eq, ← Nat.mul_assoc, Nat.mul_comm u 2, Nat.mul_assoc]
          have hsd2 : s = (2 * q + 2) + 1 + d := by omega
          rw [hsd2, Nat.mul_add, Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.mul_one, Nat.mul_assoc u (2 * q + 2) a, h2ub_eq]
        have hconst : (a - 1) * (4 * u - 2) ≥ u * a := by
          have ea : a = (a - 1) + 1 := by omega
          have h1 : u * a = (a - 1) * u + u := by
            calc u * a = u * ((a - 1) + 1) := by rw [← ea]
            _ = (a - 1) * u + u := by rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm u (a - 1)]
          have h2 : (a - 1) * (4 * u - 2) = (a - 1) * u + (a - 1) * (3 * u - 2) := by
            rw [← Nat.mul_add]; congr 1; omega
          have h3 : (a - 1) * (3 * u - 2) ≥ 2 * (3 * u - 2) := Nat.mul_le_mul_right _ (by omega)
          omega
        omega

/-- Exact `r = 2` Brill-Noether slope violation criterion on `S_{a,b}` (`a >= 4, b >= 1`):
    `gamma_3 / 3 > gamma_2 / 2` (i.e. `2 * min(3a, 2a + b - 1) > 3 * min(2a, a + b)`)
    holds if and only if `a >= b + 3`. -/
theorem split_bn_slope_violation_r2 (a b : Nat) (ha : a ≥ 4) (hb : b ≥ 1) :
    2 * min (3 * a) (2 * a + b - 1) > 3 * min (2 * a) (a + b) ↔ a ≥ b + 3 := by
  omega

/-- Exact gonality-tightness criterion for `S_{a,b}` (`a >= 3, b >= 1`):
    `gamma_2(S_{a,b}) = gamma_1(S_{a,b}) + 1` holds iff `b = 1` (i.e. `S_{a,b} = K_{a+1}`). -/
theorem split_gonality_tight_iff (a b : Nat) (ha : a ≥ 3) (_hb : b ≥ 1) :
    min (2 * a) (a + b) = a + 1 ↔ b = 1 := by
  omega

-- ============================================================================
-- SECTION 4: THEOREM 5.2 — UNIVERSAL BLOW-UP RANK LOWER BOUND PHI & BORROWING
-- ============================================================================

/-- Sum of `tri (k - c)` over all parts `c` in `cs`. -/
def phiExcess (cs : List Nat) (k : Nat) : Nat :=
  match cs with
  | [] => 0
  | c :: rest => tri (k - c) + phiExcess rest k

/-- Single-`k` blow-up rank term `tri (k + 1) - 1 - sum_j tri (k - c_j)`. -/
def phiVal (cs : List Nat) (k : Nat) : Nat :=
  tri (k + 1) - 1 - phiExcess cs k

/-- Decrement every entry of `cs` EXCEPT index `i` (modeling borrowing at `v in P_i`). -/
def borrowList (cs : List Nat) (i : Nat) : List Nat :=
  match cs, i with
  | [], _ => []
  | c :: rest, 0 => c :: rest.map (fun x => x - 1)
  | c :: rest, i + 1 => (c - 1) :: borrowList rest i

theorem tri_ge_self (n : Nat) : tri n ≥ n := by
  have h := two_mul_tri n
  cases n with
  | zero => simp [tri]
  | succ n =>
    have hmul : (n + 1) * (n + 1 + 1) ≥ (n + 1) * 2 := Nat.mul_le_mul_left _ (by omega)
    omega

theorem phiExcess_ge_two_distinct (cs : List Nat) (k i j : Nat)
    (hi : i < cs.length) (hj : j < cs.length) (hne : i ≠ j) :
    phiExcess cs k ≥ tri (k - cs[i]) + tri (k - cs[j]) := by
  induction cs generalizing i j with
  | nil => simp at hi
  | cons c rest ih =>
    cases i with
    | zero =>
      cases j with
      | zero => exact absurd rfl hne
      | succ j' =>
        simp only [phiExcess, List.getElem_cons_zero, List.getElem_cons_succ]
        have hmem : ∀ (l : List Nat) (p : Nat) (hp : p < l.length), phiExcess l k ≥ tri (k - l[p]) := by
          intro l
          induction l with
          | nil => intro p hp; simp at hp
          | cons x xs ihx =>
            intro p hp
            cases p with
            | zero => simp [phiExcess]
            | succ p' =>
              simp only [phiExcess, List.getElem_cons_succ]
              have := ihx p' (by simp at hp; omega)
              omega
        have := hmem rest j' (by simp at hj; omega)
        omega
    | succ i' =>
      cases j with
      | zero =>
        simp only [phiExcess, List.getElem_cons_zero, List.getElem_cons_succ]
        have hmem : ∀ (l : List Nat) (p : Nat) (hp : p < l.length), phiExcess l k ≥ tri (k - l[p]) := by
          intro l
          induction l with
          | nil => intro p hp; simp at hp
          | cons x xs ihx =>
            intro p hp
            cases p with
            | zero => simp [phiExcess]
            | succ p' =>
              simp only [phiExcess, List.getElem_cons_succ]
              have := ihx p' (by simp at hp; omega)
              omega
        have := hmem rest i' (by simp at hi; omega)
        omega
      | succ j' =>
        simp only [phiExcess, List.getElem_cons_succ]
        have := ih i' j' (by simp at hi; omega) (by simp at hj; omega) (by omega)
        omega

/-- **Lemma 5.1(b) (Borrowing Positivity):** if some part `j != i` has `c_j = 0`,
    then for EVERY `k`, `phiVal cs k <= cs[i]`. Consequently, whenever
    `cs[i] + 1 <= phiVal cs k`, EVERY part `j != i` satisfies `cs[j] >= 1`! -/
theorem phi_borrowing_pos (cs : List Nat) (k i j : Nat)
    (hi : i < cs.length) (hj : j < cs.length) (hne : i ≠ j)
    (hpos : cs[i] + 1 ≤ phiVal cs k) :
    cs[j] ≥ 1 := by
  by_cases h0 : cs[j] = 0
  · exfalso
    have hex := phiExcess_ge_two_distinct cs k i j hi hj hne
    rw [h0, Nat.sub_zero] at hex
    have hts := tri_succ k
    have hge := tri_ge_self (k - cs[i])
    unfold phiVal at hpos
    omega
  · omega

theorem phiExcess_map_dec (l : List Nat) (k : Nat) (_hk : k ≥ 1)
    (hpos : ∀ x ∈ l, x ≥ 1) :
    phiExcess (l.map (fun x => x - 1)) (k - 1) = phiExcess l k := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons, phiExcess]
    have hx : x ≥ 1 := hpos x (List.mem_cons_self ..)
    have hsub : k - 1 - (x - 1) = k - x := by omega
    rw [hsub, ih (fun y hy => hpos y (List.mem_cons_of_mem x hy))]

/-- Exact shift of `phiExcess` under borrowing at part `i`:
    `phiExcess (borrowList cs i) (k - 1) + (k - cs[i]) = phiExcess cs k`. -/
theorem phiExcess_borrow_shift (cs : List Nat) (k i : Nat) (hk : k ≥ 1)
    (hi : i < cs.length)
    (hother : ∀ j (hj : j < cs.length), j ≠ i → cs[j] ≥ 1) :
    phiExcess (borrowList cs i) (k - 1) + (k - cs[i]) = phiExcess cs k := by
  induction cs generalizing i with
  | nil => simp at hi
  | cons c rest ih =>
    cases i with
    | zero =>
      simp only [borrowList, phiExcess, List.getElem_cons_zero]
      have hrest : ∀ x ∈ rest, x ≥ 1 := by
        intro x hx
        rcases List.getElem_of_mem hx with ⟨p, hp, rfl⟩
        exact hother (p + 1) (by simp; omega) (by omega)
      rw [phiExcess_map_dec rest k hk hrest]
      by_cases hkc : k > c
      · have e : (k - 1 - c) + 1 = k - c := by omega
        calc tri (k - 1 - c) + phiExcess rest k + (k - c)
          _ = (tri (k - 1 - c) + ((k - 1 - c) + 1)) + phiExcess rest k := by omega
          _ = tri ((k - 1 - c) + 1) + phiExcess rest k := by rw [tri_succ]
          _ = tri (k - c) + phiExcess rest k := by rw [e]
      · have h1 : k - c = 0 := by omega
        have h2 : k - 1 - c = 0 := by omega
        rw [h1, h2]; omega
    | succ i' =>
      simp only [borrowList, phiExcess, List.getElem_cons_succ]
      have hc : c ≥ 1 := hother 0 (by simp) (by omega)
      have hsub : k - 1 - (c - 1) = k - c := by omega
      have hrec := ih i' (by simp at hi; omega)
        (fun j hj hne => hother (j + 1) (by simp; omega) (by omega))
      rw [hsub]
      omega

/-- **Lemma 5.1(c) (Universal Multipartite Borrowing Step — Theorem 5.2):**
    if every part `j != i` has `cs[j] >= 1`, then borrowing at a vertex of part `i`
    drops `phiVal` by AT MOST `cs[i] + 1` (using `k' = k - 1`)! -/
theorem multipartite_borrowing_step (cs : List Nat) (k i : Nat)
    (hi : i < cs.length)
    (hother : ∀ j (hj : j < cs.length), j ≠ i → cs[j] ≥ 1) :
    phiVal cs k ≤ phiVal (borrowList cs i) (k - 1) + cs[i] + 1 := by
  by_cases hk0 : k = 0
  · subst hk0
    unfold phiVal
    simp [tri]
  · have hk1 : k ≥ 1 := by omega
    have hsh := phiExcess_borrow_shift cs k i hk1 hi hother
    have hts : tri (k + 1) = tri (k - 1 + 1) + (k + 1) := by
      have e : k - 1 + 1 = k := by omega
      rw [e, tri_succ]
    have htk1 : tri (k - 1 + 1) ≥ 1 := tri_ge_one_of_pos (k - 1 + 1) (by omega)
    unfold phiVal
    omega

/-- Peak-cutoff theorem for `phiVal`: whenever two distinct parts satisfy `cs[p] + cs[q] <= k`,
    `phiVal cs (k + 1) <= phiVal cs k`. Thus `max_{k >= 0} phiVal cs k` is attained on
    `0 <= k <= c_{(1)} + c_{(2)}`! -/
theorem phiVal_noninc_above_top2 (cs : List Nat) (k p q : Nat)
    (hp : p < cs.length) (hq : q < cs.length) (hne : p ≠ q)
    (hk : cs[p] + cs[q] ≤ k) :
    phiVal cs (k + 1) ≤ phiVal cs k := by
  have hstep : ∀ (l : List Nat) (a b : Nat) (ha : a < l.length) (hb : b < l.length),
      a ≠ b → l[a] + l[b] ≤ k →
      phiExcess l (k + 1) ≥ phiExcess l k + (k + 1 - l[a]) + (k + 1 - l[b]) := by
    intro l
    induction l with
    | nil => intro a _ ha; simp at ha
    | cons x xs ih =>
      intro a b ha hb hab hle
      have hterm_inc : ∀ y, tri (k + 1 - y) = tri (k - y) + (if y ≤ k then k + 1 - y else 0) := by
        intro y
        by_cases hy : y ≤ k
        · simp only [hy, ite_true]
          have e : (k - y) + 1 = k + 1 - y := by omega
          rw [← e, tri_succ]
        · simp only [hy, ite_false, Nat.add_zero]
          have h1 : k + 1 - y = 0 := by omega
          have h2 : k - y = 0 := by omega
          rw [h1, h2]
      have hmono : ∀ (ys : List Nat), phiExcess ys (k + 1) ≥ phiExcess ys k := by
        intro ys
        induction ys with
        | nil => exact Nat.le_refl 0
        | cons z zs ihz =>
          simp only [phiExcess]
          have := hterm_inc z
          omega
      have hone : ∀ (ys : List Nat) (idx : Nat) (hidx : idx < ys.length),
          ys[idx] ≤ k → phiExcess ys (k + 1) ≥ phiExcess ys k + (k + 1 - ys[idx]) := by
        intro ys
        induction ys with
        | nil => intro idx hidx; simp at hidx
        | cons z zs ihz =>
          intro idx hidx hzle
          cases idx with
          | zero =>
            simp only [phiExcess, List.getElem_cons_zero] at hzle ⊢
            have h1 := hterm_inc z
            simp only [hzle, ite_true] at h1
            have h2 := hmono zs
            omega
          | succ idx' =>
            simp only [phiExcess, List.getElem_cons_succ] at hzle ⊢
            have h1 := hterm_inc z
            have h2 := ihz idx' (by simp at hidx; omega) hzle
            omega
      cases a with
      | zero =>
        cases b with
        | zero => exact absurd rfl hab
        | succ b' =>
          simp only [phiExcess, List.getElem_cons_zero, List.getElem_cons_succ] at hle ⊢
          have h1 := hterm_inc x
          have hxle : x ≤ k := by omega
          simp only [hxle, ite_true] at h1
          have h2 := hone xs b' (by simp at hb; omega) (by omega)
          omega
      | succ a' =>
        cases b with
        | zero =>
          simp only [phiExcess, List.getElem_cons_zero, List.getElem_cons_succ] at hle ⊢
          have h1 := hterm_inc x
          have hxle : x ≤ k := by omega
          simp only [hxle, ite_true] at h1
          have h2 := hone xs a' (by simp at ha; omega) (by omega)
          omega
        | succ b' =>
          simp only [phiExcess, List.getElem_cons_succ] at hle ⊢
          have h1 := hterm_inc x
          have h2 := ih a' b' (by simp at ha; omega) (by simp at hb; omega) (by omega) hle
          omega
  have hex := hstep cs p q hp hq hne hk
  have hts := tri_succ (k + 1)
  have htk : tri (k + 1) ≥ 1 := tri_ge_one_of_pos (k + 1) (by omega)
  unfold phiVal
  omega

-- ============================================================================
-- SECTION 5: LEMMA 6.1 & THEOREM 6.2 — MULTIPARTITE SECOND-GONALITY CUT BOUND & RIGIDITY
-- ============================================================================

/-- Cut size `sum_{t < l} u_t * (b_tot - b_t)` in Dhar's burning algorithm on `K_{n_1,...,n_l}`. -/
def multipartiteCut (l : Nat) (n b : Nat → Nat) : Nat :=
  let btot := sumRange l b
  sumRange l (fun t => (n t - b t) * (btot - b t))

theorem sumRange_split_idx (l p : Nat) (hp : p < l) (f : Nat → Nat) :
    sumRange l f = f p + sumRange l (fun t => if t = p then 0 else f t) := by
  induction l with
  | zero => omega
  | succ l ih =>
    rw [sumRange_succ, sumRange_succ]
    by_cases heq : l = p
    · subst heq
      simp only [ite_true, Nat.add_zero]
      have hrest : sumRange l (fun t => if t = l then 0 else f t) = sumRange l f := by
        apply sumRange_congr; intro t ht
        have hne : t ≠ l := by omega
        simp [hne]
      rw [hrest]; omega
    · simp only [heq, ite_false]
      rw [ih (by omega)]; omega

theorem sumRange_ge_elem (l p : Nat) (hp : p < l) (f : Nat → Nat) :
    f p ≤ sumRange l f := by
  rw [sumRange_split_idx l p hp f]; omega

theorem sumRange_mul_right (n c : Nat) (f : Nat → Nat) :
    sumRange n f * c = sumRange n (fun t => f t * c) := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih => rw [sumRange_succ, sumRange_succ, Nat.add_mul, ih]

theorem sumRange_mul_left (n c : Nat) (f : Nat → Nat) :
    c * sumRange n f = sumRange n (fun t => c * f t) := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih => rw [sumRange_succ, sumRange_succ, Nat.mul_add, ih]

theorem exists_argmax (l : Nat) (hl : l ≥ 1) (f : Nat → Nat) :
    ∃ p < l, ∀ t < l, f t ≤ f p := by
  induction l with
  | zero => omega
  | succ l ih =>
    by_cases hl0 : l = 0
    · subst hl0
      refine ⟨0, by omega, fun t ht => ?_⟩
      have ht0 : t = 0 := by omega
      rw [ht0]; exact Nat.le_refl _
    · rcases ih (by omega) with ⟨p, hp, hmax⟩
      by_cases hcmp : f l ≤ f p
      · refine ⟨p, by omega, fun t ht => ?_⟩
        by_cases ht' : t = l
        · rw [ht']; exact hcmp
        · exact hmax t (by omega)
      · refine ⟨l, by omega, fun t ht => ?_⟩
        by_cases ht' : t = l
        · rw [ht']; exact Nat.le_refl _
        · have := hmax t (by omega); omega

/-- **Lemma 6.1(b) Core Cut Inequality (`l >= 3`, `u_tot >= 3`, `b_tot >= 3`):**
    For every complete multipartite graph with `l >= 3` parts of sizes `n_t >= 1`,
    total vertices `N = sum n_t`, max part size `n_max >= n_t`, and any multi-part
    Dhar burn (`b_t <= n_t`, `b_tot >= 3`, `b_t < b_tot` for all `t`, `u_tot = N - b_tot >= 3`),
    `multipartiteCut l n b >= min (2 * (N - n_max)) N` (strictly excluding `N - 1`!). -/
theorem multipartite_burn_cut_strict_3x3 (l n_max : Nat) (n b : Nat → Nat)
    (hl : l ≥ 3)
    (hn_pos : ∀ t < l, n t ≥ 1)
    (hn_max : ∀ t < l, n t ≤ n_max)
    (hb_le : ∀ t < l, b t ≤ n t)
    (hb_ge3 : sumRange l b ≥ 3)
    (hb_multi : ∀ t < l, b t < sumRange l b)
    (hu_ge3 : sumRange l (fun t => n t - b t) ≥ 3) :
    multipartiteCut l n b ≥ min (2 * (sumRange l n - n_max)) (sumRange l n) := by
  let N := sumRange l n
  let btot := sumRange l b
  let u : Nat → Nat := fun t => n t - b t
  let utot := sumRange l u
  have hutot_ge3 : utot ≥ 3 := hu_ge3
  have hbtot_ge3 : btot ≥ 3 := hb_ge3
  have hN_eq : utot + btot = N := by
    change sumRange l (fun t => n t - b t) + sumRange l b = sumRange l n
    rw [← sumRange_add]
    apply sumRange_congr; intro t ht; have := hb_le t ht; omega
  rcases exists_argmax l (by omega) b with ⟨p, hp, hbp_max⟩
  -- Case A: b p <= 1 => every b t <= 1 => cut >= utot * (btot - 1) >= N!
  by_cases hbp1 : b p ≤ 1
  · have hcut : multipartiteCut l n b ≥ utot * (btot - 1) := by
      unfold multipartiteCut
      change sumRange l (fun t => u t * (btot - b t)) ≥ sumRange l u * (btot - 1)
      rw [sumRange_mul_right]
      apply sumRange_le; intro t ht
      have hbt1 : b t ≤ 1 := Nat.le_trans (hbp_max t ht) hbp1
      exact Nat.mul_le_mul_left (u t) (by omega)
    have hgeN : utot * (btot - 1) ≥ N := by
      have h3 : (utot - 1) * (btot - 2) ≥ 2 * 1 := Nat.mul_le_mul (by omega) (by omega)
      have hexp : utot * (btot - 1) = (utot - 1) * (btot - 2) + utot + btot - 2 := by
        have eu : utot = (utot - 1) + 1 := by omega
        have eb : btot - 1 = (btot - 2) + 1 := by omega
        calc utot * (btot - 1) = ((utot - 1) + 1) * ((btot - 2) + 1) := by rw [← eu, ← eb]
        _ = (utot - 1) * (btot - 2) + (utot - 1) + (btot - 2) + 1 := by
            simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
        _ = (utot - 1) * (btot - 2) + utot + btot - 2 := by omega
      omega
    omega
  · -- Case B: b p >= 2! Split around p: U' = utot - u p, B' = btot - b p >= 1!
    have hbp2 : b p ≥ 2 := by omega
    let U' := sumRange l (fun t => if t = p then 0 else u t)
    let B' := sumRange l (fun t => if t = p then 0 else b t)
    have hU_split : utot = u p + U' := sumRange_split_idx l p hp u
    have hB_split : btot = b p + B' := sumRange_split_idx l p hp b
    have hB'_pos : B' ≥ 1 := by have := hb_multi p hp; omega
    have hnp_eq : n p = u p + b p := by
      change n p = (n p - b p) + b p
      have := hb_le p hp; omega
    have hN_split : N - n p = U' + B' := by omega
    have hUB_lb : U' + B' ≥ N - n_max := by have := hn_max p hp; omega
    have hcut_decomp : multipartiteCut l n b =
        u p * B' + U' * b p +
        sumRange l (fun t => if t = p then 0 else u t * (B' - b t)) := by
      unfold multipartiteCut
      rw [sumRange_split_idx l p hp]
      have hterm_p : (n p - b p) * (btot - b p) = u p * B' := by
        have : btot - b p = B' := by omega
        rw [this]
      rw [hterm_p]
      have hmul_U : U' * b p = sumRange l (fun t => if t = p then 0 else u t * b p) := by
        change sumRange l (fun t => if t = p then 0 else u t) * b p = _
        rw [sumRange_mul_right]
        apply sumRange_congr; intro t _
        by_cases htp : t = p <;> simp [htp]
      rw [Nat.add_assoc, hmul_U, ← sumRange_add]
      congr 1
      apply sumRange_congr; intro t ht
      by_cases htp : t = p
      · simp [htp]
      · simp only [htp, ite_false]
        have hbt_le : b t ≤ B' := by
          have := sumRange_ge_elem l t ht (fun j => if j = p then 0 else b j)
          simp only [htp, ite_false] at this
          exact this
        have hsub : btot - b t = b p + (B' - b t) := by omega
        rw [hsub, Nat.mul_add]
    -- Subcase B1: u p >= 2 -> u p * B' + U' * b p >= 2 * (U' + B') >= 2 * (N - n_max)!
    by_cases hup2 : u p ≥ 2
    · have h1 : u p * B' ≥ 2 * B' := Nat.mul_le_mul_right B' hup2
      have h2 : U' * b p ≥ U' * 2 := Nat.mul_le_mul_left U' hbp2
      have h3 : U' * 2 = 2 * U' := Nat.mul_comm U' 2
      omega
    -- Subcase B2: u p = 1 -> U' >= 2, b p >= 2!
    by_cases hup1 : u p = 1
    · have hU'2 : U' ≥ 2 := by omega
      by_cases hbig : U' ≥ 3 ∨ b p ≥ 3
      · have hprod : (U' - 1) * (b p - 1) ≥ 2 := by
          rcases hbig with hU3 | hb3
          · calc (U' - 1) * (b p - 1) ≥ 2 * 1 := Nat.mul_le_mul (by omega) (by omega)
            _ = 2 := rfl
          · calc (U' - 1) * (b p - 1) ≥ 1 * 2 := Nat.mul_le_mul (by omega) (by omega)
            _ = 2 := rfl
        have hexp : U' * b p = (U' - 1) * (b p - 1) + U' + b p - 1 := by
          have eU : U' = (U' - 1) + 1 := by omega
          have eb : b p = (b p - 1) + 1 := by omega
          calc U' * b p = ((U' - 1) + 1) * ((b p - 1) + 1) := by rw [← eU, ← eb]
          _ = (U' - 1) * (b p - 1) + (U' - 1) + (b p - 1) + 1 := by
              simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
          _ = (U' - 1) * (b p - 1) + U' + b p - 1 := by omega
        have hupB : u p * B' = B' := by rw [hup1, Nat.one_mul]
        omega
      · have hU'eq : U' = 2 := by omega
        have hbpeq : b p = 2 := by omega
        have hextra : sumRange l (fun t => if t = p then 0 else u t * (B' - b t)) ≥ 1 := by
          have hex_q : ∃ q < l, q ≠ p ∧ b q ≥ 1 := by
            have hfind : ∀ m, m ≤ l →
                (∀ q < m, q ≠ p → b q = 0) ∨ (∃ q < m, q ≠ p ∧ b q ≥ 1) := by
              intro m
              induction m with
              | zero => intro _; left; intro q hq; omega
              | succ m ihm =>
                intro hml
                rcases ihm (by omega) with hall' | ⟨q, hq, hqp, hbq⟩
                · by_cases hmp : m = p
                  · left; intro q hq hqp; exact hall' q (by omega) hqp
                  · by_cases hbm : b m = 0
                    · left; intro q hq hqp
                      by_cases hqm : q = m
                      · rw [hqm]; exact hbm
                      · exact hall' q (by omega) hqp
                    · right; exact ⟨m, by omega, hmp, by omega⟩
                · right; exact ⟨q, by omega, hqp, hbq⟩
            rcases hfind l (Nat.le_refl l) with hall0 | h1
            · exfalso
              have hB0 : B' = 0 := by
                change sumRange l (fun t => if t = p then 0 else b t) = 0
                have : sumRange l (fun t => if t = p then 0 else b t) = sumRange l (fun _ => 0) := by
                  apply sumRange_congr; intro t ht
                  by_cases htp : t = p
                  · simp [htp]
                  · simp [htp, hall0 t ht htp]
                rw [this, sumRange_const]; omega
              omega
            · exact h1
          rcases hex_q with ⟨q, hq, hqp, hbq1⟩
          have hex_r : ∃ r < l, r ≠ p ∧ r ≠ q := by
            by_cases h0 : 0 ≠ p ∧ 0 ≠ q
            · exact ⟨0, by omega, h0.1, h0.2⟩
            · by_cases h1 : 1 ≠ p ∧ 1 ≠ q
              · exact ⟨1, by omega, h1.1, h1.2⟩
              · exact ⟨2, by omega, by omega, by omega⟩
          rcases hex_r with ⟨r, hr, hrp, hrq⟩
          by_cases hur : u r ≥ 1
          · have hbr_lt : b r + b q ≤ B' := by
              have hs1 := sumRange_split_idx l q hq (fun t => if t = p then 0 else b t)
              simp only [hqp, ite_false] at hs1
              have hge_r := sumRange_ge_elem l r hr
                (fun t => if t = q then 0 else if t = p then 0 else b t)
              simp only [hrq, hrp, ite_false] at hge_r
              omega
            have hge := sumRange_ge_elem l r hr (fun t => if t = p then 0 else u t * (B' - b t))
            simp only [hrp, ite_false] at hge
            have hmul : u r * (B' - b r) ≥ 1 * 1 := Nat.mul_le_mul hur (by omega)
            omega
          · have hbr1 : b r ≥ 1 := by
              change ¬(n r - b r ≥ 1) at hur
              have := hn_pos r hr; have := hb_le r hr; omega
            have hex_u : ∃ t < l, t ≠ p ∧ u t ≥ 1 := by
              have hfind : ∀ m, m ≤ l →
                  (∀ t < m, t ≠ p → u t = 0) ∨ (∃ t < m, t ≠ p ∧ u t ≥ 1) := by
                intro m
                induction m with
                | zero => intro _; left; intro t ht; omega
                | succ m ihm =>
                  intro hml
                  rcases ihm (by omega) with hall' | ⟨t, ht, htp, hut⟩
                  · by_cases hmp : m = p
                    · left; intro t ht htp; exact hall' t (by omega) htp
                    · by_cases hum : u m = 0
                      · left; intro t ht htp
                        by_cases htm : t = m
                        · rw [htm]; exact hum
                        · exact hall' t (by omega) htp
                      · right; exact ⟨m, by omega, hmp, by omega⟩
                  · right; exact ⟨t, by omega, htp, hut⟩
              rcases hfind l (Nat.le_refl l) with hall0 | hex1
              · exfalso
                have hU0 : U' = 0 := by
                  change sumRange l (fun t => if t = p then 0 else u t) = 0
                  have : sumRange l (fun t => if t = p then 0 else u t) = sumRange l (fun _ => 0) := by
                    apply sumRange_congr; intro t ht
                    by_cases htp : t = p
                    · simp [htp]
                    · simp [htp, hall0 t ht htp]
                  rw [this, sumRange_const]; omega
                omega
              · exact hex1
            rcases hex_u with ⟨t, ht, htp, hut1⟩
            have hbt_lt : b t + 1 ≤ B' := by
              by_cases htr : t = r
              · subst htr; omega
              · have hs1 := sumRange_split_idx l t ht (fun j => if j = p then 0 else b j)
                simp only [htp, ite_false] at hs1
                have hge_r := sumRange_ge_elem l r hr
                  (fun j => if j = t then 0 else if j = p then 0 else b j)
                simp only [show r ≠ t from fun h => htr h.symm, hrp, ite_false] at hge_r
                omega
            have hge := sumRange_ge_elem l t ht (fun j => if j = p then 0 else u j * (B' - b j))
            simp only [htp, ite_false] at hge
            have hmul : u t * (B' - b t) ≥ 1 * 1 := Nat.mul_le_mul hut1 (by omega)
            omega
        have hupB : u p * B' = B' := by rw [hup1, Nat.one_mul]
        have hUbp : U' * b p = 4 := by rw [hU'eq, hbpeq]
        omega
    -- Subcase B3: u p = 0 -> U' = utot >= 3, b p >= 2!
    · have hup0 : u p = 0 := by omega
      have hU'eq : U' = utot := by omega
      rcases exists_argmax l (by omega) u with ⟨q, hq, huq_max⟩
      by_cases huq_all : u q = utot
      · have hbt_rest : btot - b q = N - n q := by
          have hu_zero_other : ∀ t < l, t ≠ q → u t = 0 := by
            intro t ht htq
            have hs := sumRange_split_idx l q hq u
            have hge := sumRange_ge_elem l t ht (fun j => if j = q then 0 else u j)
            simp only [htq, ite_false] at hge
            omega
          have hsum_eq : sumRange l (fun t => if t = q then 0 else b t) =
              sumRange l (fun t => if t = q then 0 else n t) := by
            apply sumRange_congr; intro t ht
            by_cases htq : t = q
            · simp [htq]
            · simp only [htq, ite_false]
              have h1 : n t - b t = 0 := hu_zero_other t ht htq
              have h2 := hb_le t ht
              omega
          have hs_b := sumRange_split_idx l q hq b
          have hs_n := sumRange_split_idx l q hq n
          omega
        have hcut_q : multipartiteCut l n b ≥ utot * (N - n q) := by
          unfold multipartiteCut
          have hge := sumRange_ge_elem l q hq (fun t => (n t - b t) * (btot - b t))
          change u q * (btot - b q) ≤ _ at hge
          rw [huq_all, hbt_rest] at hge
          exact hge
        have hnq_le : N - n_max ≤ N - n q := by have := hn_max q hq; omega
        have hge2 : 2 * (N - n_max) ≤ utot * (N - n q) := by
          calc 2 * (N - n_max) ≤ 2 * (N - n q) := Nat.mul_le_mul_left 2 hnq_le
          _ ≤ utot * (N - n q) := Nat.mul_le_mul_right _ (by omega)
        omega
      · have huq_lt : u q ≤ utot - 1 := by
          have := sumRange_ge_elem l q hq u; omega
        have hsum_ub_le : sumRange l (fun t => if t = p then 0 else u t * b t) ≤ u q * B' := by
          have hmul : u q * B' = sumRange l (fun t => if t = p then 0 else u q * b t) := by
            change u q * sumRange l (fun t => if t = p then 0 else b t) = _
            rw [sumRange_mul_left]
            apply sumRange_congr; intro t _
            by_cases htp : t = p <;> simp [htp]
          rw [hmul]
          apply sumRange_le; intro t ht
          by_cases htp : t = p
          · simp [htp]
          · simp only [htp, ite_false]
            exact Nat.mul_le_mul_right (b t) (huq_max t ht)
        have hsum_add :
            sumRange l (fun t => if t = p then 0 else u t * (B' - b t)) +
            sumRange l (fun t => if t = p then 0 else u t * b t) = U' * B' := by
          rw [← sumRange_add]
          have hmul : U' * B' = sumRange l (fun t => if t = p then 0 else u t * B') := by
            change sumRange l (fun t => if t = p then 0 else u t) * B' = _
            rw [sumRange_mul_right]
            apply sumRange_congr; intro t _
            by_cases htp : t = p <;> simp [htp]
          rw [hmul]
          apply sumRange_congr; intro t ht
          by_cases htp : t = p
          · simp [htp]
          · simp only [htp, ite_false]
            have hbt_le : b t ≤ B' := by
              have := sumRange_ge_elem l t ht (fun j => if j = p then 0 else b j)
              simp only [htp, ite_false] at this
              exact this
            rw [← Nat.mul_add]
            congr 1; omega
        have hextra_ge : sumRange l (fun t => if t = p then 0 else u t * (B' - b t)) ≥ B' := by
          have hmul_sub : U' * B' ≥ u q * B' + B' := by
            calc U' * B' ≥ (u q + 1) * B' := Nat.mul_le_mul_right B' (by omega)
            _ = u q * B' + B' := by rw [Nat.add_mul, Nat.one_mul]
          omega
        have hprod : (U' - 1) * (b p - 1) ≥ 2 * 1 := Nat.mul_le_mul (by omega) (by omega)
        have hexp : U' * b p = (U' - 1) * (b p - 1) + U' + b p - 1 := by
          have eU : U' = (U' - 1) + 1 := by omega
          have eb : b p = (b p - 1) + 1 := by omega
          calc U' * b p = ((U' - 1) + 1) * ((b p - 1) + 1) := by rw [← eU, ← eb]
          _ = (U' - 1) * (b p - 1) + (U' - 1) + (b p - 1) + 1 := by
              simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
          _ = (U' - 1) * (b p - 1) + U' + b p - 1 := by omega
        omega

/-- **Theorem 6.2 Gonality-Tightness Rigidity for Complete Multipartite Graphs (`l >= 3`, `N >= 4`):**
    `min (2 * (N - n_max)) N = (N - n_max) + 1` holds if and only if `n_max = 1`
    (i.e. `K_{n_1, ..., n_l} = K_N`). -/
theorem multipartite_gonality_tight_iff (N n_max : Nat)
    (hN : N ≥ 4) (hn_pos : n_max ≥ 1) (hgap : N - n_max ≥ 2) :
    min (2 * (N - n_max)) N = (N - n_max) + 1 ↔ n_max = 1 := by
  omega

end MultipartiteGonalityCore
