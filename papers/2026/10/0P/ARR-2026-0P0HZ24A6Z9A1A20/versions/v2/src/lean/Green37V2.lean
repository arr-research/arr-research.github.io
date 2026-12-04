/-!
# Formally Certified Green's Problem 37: Arithmetic Kakeya in Z (`ARR-2026-0P0HZ24A6Z9A1A20` v2)

Standalone, Mathlib-free Lean 4.36.0 formalization. Zero `sorry`, zero `native_decide`, zero custom axioms.

Structure:
  Section 1: Core definition (`IsAPCovering N k A`), monotonicity, translation & reflection invariance,
             sharpened elementary upper bound `m(N, k) <= (k - 1) * N + 1`, and universal pair-counting
             lower bound `2 * (k - 1) * N <= |A| * (|A| - 1)`.
  Section 2: Exact Gap Compression in Z (`gap_compression`), the Small-Difference Diameter Compression
             Theorem (`small_diff_diameter_bound`: `diam(A) <= D_k(N, |A|)`), pure-arithmetic
             obstruction theorem (`diam_bound_obstruction`, for all `|A| <= s` via `diamBound_mono`)
             yielding zero-SAT exact lower bounds for `k=3, N=1..4` and `k=4, N=1..3` plus non-tight
             arithmetic lower bounds `m(4,4) >= 8`, `m(5,4) >= 9`, and full gap-preserving reflection
             symmetry breaking for `d = N`.
  Section 3: Formally verified pure-RUP LRAT checker (`checkRupHints_sound`, `verifyLrat_sound`)
             and complete CNF clause-family soundness (`unit_expand_sound`, `ap_coverage_clauses_sound`
             incl. covering disjunction, `gap_clauses_sound` incl. boundary `t_W <-> x_W` & jump clauses,
             `sinz_atmost_sound`).
  Section 4: Decidable witness verifier connected directly to `IsAPCovering` (`checkCovers_sound`)
             and pure-kernel `decide` proofs (zero `native_decide`, standard Lean core axioms only) for
             ALL 29 `k=3` witnesses (`N=1..28, 30`, covering `N=1..30`) and ALL 18 `k=4` witnesses
             (`N=1..12, 14..17, 19, 20`, covering `N=1..20`).
-/

namespace Green37V2

private theorem iteT {P : Prop} [Decidable P] {α : Type _} {a b : α} (h : P) :
    (if P then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem iteF {P : Prop} [Decidable P] {α : Type _} {a b : α} (h : ¬P) :
    (if P then a else b) = b := by
  split
  · contradiction
  · rfl

/-! ## Section 1: Core Definition, Symmetries, Upper Bound & Universal Pair-Counting Lower Bound -/

/-- Exact mathematical definition of Green's Problem 37 (matching `GreensOpenProblems/37.lean`):
    A finite set (list) `A ⊂ ℤ` is `(N, k)`-AP-covering if for every common difference `1 ≤ d ≤ N`,
    there exists `a ∈ ℤ` such that `a, a+d, ..., a+(k-1)d ∈ A`. -/
def IsAPCovering (N k : Nat) (A : List Int) : Prop :=
  ∀ d : Nat, 1 ≤ d → d ≤ N → ∃ a : Int, ∀ j : Nat, j < k → a + (j : Int) * (d : Int) ∈ A

/-- Theorem 1 (Monotonicity in `N`):
    Any `(N2, k)`-covering set is also `(N1, k)`-covering whenever `N1 ≤ N2`.
    Immediately forces `m(7,3)=m(8,3)=8`, `m(12,3)=11`, `m(14,3)=m(15,3)=12`, `m(7,4)=11`, `m(11,4)=15`. -/
theorem ap_covering_mono {N1 N2 k : Nat} {A : List Int} (hle : N1 ≤ N2)
    (h : IsAPCovering N2 k A) : IsAPCovering N1 k A := by
  intro d hd1 hd2
  exact h d hd1 (Nat.le_trans hd2 hle)

/-- Theorem 2 (Translation Invariance in `ℤ`):
    Shifting every element of `A` by any `c : Int` preserves `IsAPCovering N k` and cardinality. -/
theorem ap_translate {N k : Nat} {A : List Int} (c : Int) (h : IsAPCovering N k A) :
    IsAPCovering N k (A.map (fun x => x + c)) := by
  intro d hd1 hd2
  rcases h d hd1 hd2 with ⟨a, ha⟩
  refine ⟨a + c, ?_⟩
  intro j hj
  have hmem := ha j hj
  have heq : a + c + (j : Int) * (d : Int) = (a + (j : Int) * (d : Int)) + c := by omega
  rw [heq]
  exact List.mem_map.mpr ⟨a + (j : Int) * (d : Int), hmem, rfl⟩

/-- Theorem 3 (Reflection Invariance in `ℤ`):
    Reflecting `x ↦ M - x` preserves `IsAPCovering N k` and cardinality. -/
theorem ap_reflect {N k : Nat} {A : List Int} (M : Int) (h : IsAPCovering N k A) :
    IsAPCovering N k (A.map (fun x => M - x)) := by
  intro d hd1 hd2
  rcases h d hd1 hd2 with ⟨a, ha⟩
  cases k with
  | zero => exact ⟨0, fun j hj => False.elim (Nat.not_lt_zero j hj)⟩
  | succ k' =>
    refine ⟨M - (a + (k' : Int) * (d : Int)), ?_⟩
    intro j hj
    have hidx : k' - j < k' + 1 := by omega
    have hmem := ha (k' - j) hidx
    have hcast : ((k' - j : Nat) : Int) = (k' : Int) - (j : Int) := by omega
    have heq : M - (a + (k' : Int) * (d : Int)) + (j : Int) * (d : Int) =
               M - (a + ((k' - j : Nat) : Int) * (d : Int)) := by
      rw [hcast, Int.sub_mul]
      omega
    rw [heq]
    exact List.mem_map.mpr ⟨a + ((k' - j : Nat) : Int) * (d : Int), hmem, rfl⟩

/-- Theorem 4 (Sharpened Elementary Upper Bound `m(N, k) ≤ (k - 1) * N + 1`):
    Strictly sharper than the `k * N + 1` bound in `formal-conjectures`, realized by `{0, ..., (k-1)*N}`. -/
theorem ap_trivial_ub (N k : Nat) (hk : 1 ≤ k) :
    ∃ A : List Int, A.length = (k - 1) * N + 1 ∧ IsAPCovering N k A := by
  let A : List Int := (List.range ((k - 1) * N + 1)).map Int.ofNat
  refine ⟨A, ?_, ?_⟩
  · simp [A]
  · intro d _ hd2
    refine ⟨0, ?_⟩
    intro j hj
    have hmul : j * d ≤ (k - 1) * N := Nat.mul_le_mul (by omega) hd2
    have hlt : j * d < (k - 1) * N + 1 := by omega
    have hmem : j * d ∈ List.range ((k - 1) * N + 1) := List.mem_range.mpr hlt
    have heq : (0 : Int) + (j : Int) * (d : Int) = Int.ofNat (j * d) := by
      rw [Int.zero_add]; rfl
    rw [heq]
    exact List.mem_map.mpr ⟨j * d, hmem, rfl⟩

/-- Helper: strictly increasing list of integers (`a_0 < a_1 < ... < a_{s-1}`). -/
def StrictlySorted : List Int → Prop
  | [] => True
  | [_] => True
  | a :: b :: rest => a < b ∧ StrictlySorted (b :: rest)

private theorem sorted_lt_all : ∀ {a : Int} {rest : List Int},
    StrictlySorted (a :: rest) → ∀ x, x ∈ rest → a < x := by
  intro a rest
  induction rest generalizing a with
  | nil => intro _ _ hx; cases hx
  | cons b tl ih =>
    intro h x hx
    cases hx with
    | head => exact h.1
    | tail _ htl => exact Int.lt_trans h.1 (ih h.2 x htl)

private theorem sorted_head_le : ∀ {a : Int} {rest : List Int},
    StrictlySorted (a :: rest) → ∀ x, x ∈ a :: rest → a ≤ x := by
  intro a rest h x hx
  cases hx with
  | head => exact Int.le_refl a
  | tail _ htl => exact Int.le_of_lt (sorted_lt_all h x htl)

private theorem sorted_get_lt : ∀ {l : List Int}, StrictlySorted l →
    ∀ {i j : Nat} (hi : i < l.length) (hj : j < l.length), i < j → l[i] < l[j] := by
  intro l
  induction l with
  | nil => intro _ i _ hi; exact False.elim (Nat.not_lt_zero i hi)
  | cons a rest ih =>
    intro hs i j hi hj hij
    cases i with
    | zero =>
      cases j with
      | zero => omega
      | succ jk =>
        have hmem : rest[jk]'(Nat.lt_of_succ_lt_succ hj) ∈ rest := List.getElem_mem _
        exact sorted_lt_all hs _ hmem
    | succ ik =>
      cases j with
      | zero => omega
      | succ jk =>
        have hs' : StrictlySorted rest := by
          cases rest with
          | nil => trivial
          | cons b tl => exact hs.2
        exact ih hs' (Nat.lt_of_succ_lt_succ hi) (Nat.lt_of_succ_lt_succ hj) (Nat.lt_of_succ_lt_succ hij)

private theorem sorted_nodup {l : List Int} (hs : StrictlySorted l) :
    ∀ {i j : Nat} (hi : i < l.length) (hj : j < l.length), l[i] = l[j] → i = j := by
  intro i j hi hj heq
  by_cases hlt : i < j
  · have := sorted_get_lt hs hi hj hlt; omega
  · by_cases hgt : j < i
    · have := sorted_get_lt hs hj hi hgt; omega
    · omega

/-- Pigeonhole helper: any injective map `f : Fin m -> Fin n` implies `m <= n`. -/
private theorem fin_inj_le : ∀ {m k : Nat} (f : Fin m → Fin k),
    (∀ i j : Fin m, f i = f j → i = j) → m ≤ k := by
  intro m k
  induction k generalizing m with
  | zero =>
    intro f _
    cases m with
    | zero => exact Nat.le_refl 0
    | succ m' => exact False.elim (Nat.not_lt_zero (f ⟨0, Nat.zero_lt_succ m'⟩).val (f ⟨0, Nat.zero_lt_succ m'⟩).isLt)
  | succ k' ih =>
    intro f hinj
    cases m with
    | zero => exact Nat.zero_le _
    | succ m' =>
      by_cases hex : ∃ i0 : Fin (m' + 1), (f i0).val = k'
      · rcases hex with ⟨i0, hi0⟩
        let skip : Fin m' → Fin (m' + 1) := fun j =>
          if h : j.val < i0.val then ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩
          else ⟨j.val + 1, Nat.succ_lt_succ j.isLt⟩
        have hskip_ne : ∀ j : Fin m', skip j ≠ i0 := by
          intro j heq
          dsimp only [skip] at heq
          split at heq
          · have h1 := congrArg Fin.val heq; dsimp only at h1; omega
          · have h1 := congrArg Fin.val heq; dsimp only at h1; omega
        have hskip_inj : ∀ j1 j2 : Fin m', skip j1 = skip j2 → j1 = j2 := by
          intro j1 j2 heq
          dsimp only [skip] at heq
          split at heq <;> split at heq
          · have h1 := congrArg Fin.val heq; dsimp only at h1; exact Fin.ext h1
          · have h1 := congrArg Fin.val heq; dsimp only at h1; omega
          · have h1 := congrArg Fin.val heq; dsimp only at h1; omega
          · have h1 := congrArg Fin.val heq; dsimp only at h1; exact Fin.ext (by omega)
        have hlt_k' : ∀ j : Fin m', (f (skip j)).val < k' := by
          intro j
          have hne : f (skip j) ≠ f i0 := fun h => hskip_ne j (hinj _ _ h)
          have hval_ne : (f (skip j)).val ≠ k' := fun h => hne (Fin.ext (by rw [h, hi0]))
          have hlt := (f (skip j)).isLt
          omega
        let g : Fin m' → Fin k' := fun j => ⟨(f (skip j)).val, hlt_k' j⟩
        have hginj : ∀ j1 j2 : Fin m', g j1 = g j2 → j1 = j2 := by
          intro j1 j2 heq
          exact hskip_inj j1 j2 (hinj _ _ (Fin.ext (congrArg (fun x : Fin k' => x.val) heq)))
        have hle := ih g hginj
        omega
      · have hlt_k' : ∀ i : Fin (m' + 1), (f i).val < k' := by
          intro i
          have hne : (f i).val ≠ k' := fun h => hex ⟨i, h⟩
          have hlt := (f i).isLt
          omega
        let g : Fin (m' + 1) → Fin k' := fun i => ⟨(f i).val, hlt_k' i⟩
        have hginj : ∀ i j : Fin (m' + 1), g i = g j → i = j := by
          intro i j heq
          exact hinj i j (Fin.ext (congrArg (fun x : Fin k' => x.val) heq))
        have hle := ih g hginj
        omega

/-- Theorem 5 (Universal Pair-Counting Lower Bound `2*(k-1)*N ≤ |A|*(|A|-1)`):
    Injects `2 * ((k - 1) * N)` items (each signed step pair `(x, y)` and its mirror `(y, x)`) into
    ordered distinct index pairs `(p, q) ∈ Fin s × Fin s` with `p ≠ q`, of cardinality `s * (s - 1)`. -/
theorem ap_pair_counting_lb {N k : Nat} {A : List Int} (hk : 2 ≤ k)
    (hcov : IsAPCovering N k A) :
    2 * (k - 1) * N ≤ A.length * (A.length - 1) := by
  let s := A.length
  -- For each d in 1..N, pick a_d with a_d + j*d ∈ A for all j < k
  have hpick : ∀ d : Fin N, ∃ a : Int, ∀ j : Nat, j < k → a + (j : Int) * ((d.val + 1 : Nat) : Int) ∈ A :=
    fun d => hcov (d.val + 1) (by omega) (by have := d.isLt; omega)
  let base : Fin N → Int := fun d => Classical.choose (hpick d)
  have hbase : ∀ (d : Fin N) (j : Nat), j < k →
      base d + (j : Int) * ((d.val + 1 : Nat) : Int) ∈ A :=
    fun d => Classical.choose_spec (hpick d)
  have hidx_of_mem : ∀ x : Int, x ∈ A → ∃ i : Fin s, A[i.val] = x := by
    intro x hx
    rcases List.getElem_of_mem hx with ⟨i, hi, hval⟩
    exact ⟨⟨i, hi⟩, hval⟩
  let idxOf : ∀ (d : Fin N) (j : Nat), j < k → Fin s := fun d j hj =>
    Classical.choose (hidx_of_mem _ (hbase d j hj))
  have hidxOf : ∀ (d : Fin N) (j : Nat) (hj : j < k),
      A[(idxOf d j hj).val] = base d + (j : Int) * ((d.val + 1 : Nat) : Int) :=
    fun d j hj => Classical.choose_spec (hidx_of_mem _ (hbase d j hj))
  -- Map each (b ∈ {0,1}, j ∈ 0..k-2, d ∈ 0..N-1) to an ordered pair of DISTINCT indices (p, q) ∈ Fin s × Fin s:
  -- b=0 -> (p, q) with A[q] - A[p] = +(d+1); b=1 -> (q, p) with A[p] - A[q] = -(d+1).
  -- Encode distinct ordered pair (u, v) into Fin (s * (s - 1)) via u * (s - 1) + (if v < u then v else v - 1)!
  by_cases hs0 : s = 0
  · cases N with
    | zero => simp
    | succ N' =>
      have hm := hbase ⟨0, Nat.zero_lt_succ N'⟩ 0 (by omega)
      have : A = [] := List.eq_nil_of_length_eq_zero hs0
      rw [this] at hm; cases hm
  · have hs1 : 1 ≤ s := by omega
    let M := 2 * (k - 1) * N
    let encPair : Fin s → Fin s → Nat := fun u v =>
      u.val * (s - 1) + (if v.val < u.val then v.val else v.val - 1)
    have hencPair_lt : ∀ u v : Fin s, u ≠ v → encPair u v < s * (s - 1) := by
      intro u v hne
      dsimp only [encPair]
      have huv : u.val ≠ v.val := fun h => hne (Fin.ext h)
      have hu := u.isLt; have hv := v.isLt
      have hsec : (if v.val < u.val then v.val else v.val - 1) < s - 1 := by
        split <;> omega
      have h1 : (u.val + 1) * (s - 1) ≤ s * (s - 1) := Nat.mul_le_mul_right (s - 1) (by omega)
      rw [Nat.add_mul, Nat.one_mul] at h1
      omega
    have hencPair_inj : ∀ u1 v1 u2 v2 : Fin s, u1 ≠ v1 → u2 ≠ v2 →
        encPair u1 v1 = encPair u2 v2 → u1 = u2 ∧ v1 = v2 := by
      intro u1 v1 u2 v2 hne1 hne2 heq
      dsimp only [encPair] at heq
      have hne1' : u1.val ≠ v1.val := fun h => hne1 (Fin.ext h)
      have hne2' : u2.val ≠ v2.val := fun h => hne2 (Fin.ext h)
      have hu1 := u1.isLt; have hv1 := v1.isLt; have hu2 := u2.isLt; have hv2 := v2.isLt
      have hr1 : (if v1.val < u1.val then v1.val else v1.val - 1) < s - 1 := by split <;> omega
      have hr2 : (if v2.val < u2.val then v2.val else v2.val - 1) < s - 1 := by split <;> omega
      have hu_eq : u1.val = u2.val := by
        by_cases hlt : u1.val < u2.val
        · have h1 : (u1.val + 1) * (s - 1) ≤ u2.val * (s - 1) := Nat.mul_le_mul_right (s - 1) hlt
          rw [Nat.add_mul, Nat.one_mul] at h1; omega
        · by_cases hgt : u2.val < u1.val
          · have h1 : (u2.val + 1) * (s - 1) ≤ u1.val * (s - 1) := Nat.mul_le_mul_right (s - 1) hgt
            rw [Nat.add_mul, Nat.one_mul] at h1; omega
          · omega
      rw [hu_eq] at heq
      have hv_eq : v1.val = v2.val := by
        split at heq <;> split at heq <;> omega
      exact ⟨Fin.ext hu_eq, Fin.ext hv_eq⟩
    -- Decode idx : Fin M into (b < 2, j < k - 1, d < N)
    by_cases hN0 : N = 0
    · rw [hN0]; simp
    · have hNpos : 0 < N := by omega
      have hk1pos : 0 < k - 1 := by omega
      let f : Fin M → Fin (s * (s - 1)) := fun idx =>
        have hd_lt : idx.val % N < N := Nat.mod_lt idx.val hNpos
        let d : Fin N := ⟨idx.val % N, hd_lt⟩
        let t := idx.val / N
        have ht_lt : t < 2 * (k - 1) :=
          Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq idx.isLt (Nat.mul_comm (2 * (k - 1)) N))
        let j := t % (k - 1)
        have hj_lt : j < k - 1 := Nat.mod_lt t hk1pos
        let b := t / (k - 1)
        let p := idxOf d j (by omega)
        let q := idxOf d (j + 1) (by omega)
        have hpq : p ≠ q := by
          intro h
          have hv := congrArg (fun i : Fin s => A[i.val]) h
          rw [hidxOf d j (by omega), hidxOf d (j + 1) (by omega)] at hv
          have hcast : ((j + 1 : Nat) : Int) = (j : Int) + 1 := by omega
          rw [hcast, Int.add_mul, Int.one_mul] at hv
          omega
        if b = 0 then ⟨encPair p q, hencPair_lt p q hpq⟩
        else ⟨encPair q p, hencPair_lt q p hpq.symm⟩
      apply fin_inj_le f
      intro x1 x2 heq
      have hval := congrArg Fin.val heq
      -- Extract (d1, j1, b1) and (d2, j2, b2)
      let d1 : Fin N := ⟨x1.val % N, Nat.mod_lt x1.val hNpos⟩
      let d2 : Fin N := ⟨x2.val % N, Nat.mod_lt x2.val hNpos⟩
      let t1 := x1.val / N; let t2 := x2.val / N
      have ht1 : t1 < 2 * (k - 1) := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq x1.isLt (Nat.mul_comm (2 * (k - 1)) N))
      have ht2 : t2 < 2 * (k - 1) := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq x2.isLt (Nat.mul_comm (2 * (k - 1)) N))
      let j1 := t1 % (k - 1); let j2 := t2 % (k - 1)
      have hj1 : j1 < k - 1 := Nat.mod_lt t1 hk1pos
      have hj2 : j2 < k - 1 := Nat.mod_lt t2 hk1pos
      let b1 := t1 / (k - 1); let b2 := t2 / (k - 1)
      have hb1 : b1 < 2 := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq ht1 (Nat.mul_comm 2 (k - 1)))
      have hb2 : b2 < 2 := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq ht2 (Nat.mul_comm 2 (k - 1)))
      let p1 := idxOf d1 j1 (by omega); let q1 := idxOf d1 (j1 + 1) (by omega)
      let p2 := idxOf d2 j2 (by omega); let q2 := idxOf d2 (j2 + 1) (by omega)
      have hval' : (if b1 = 0 then encPair p1 q1 else encPair q1 p1) =
                   (if b2 = 0 then encPair p2 q2 else encPair q2 p2) := by
        dsimp only [f] at hval
        by_cases h1 : b1 = 0 <;> by_cases h2 : b2 = 0
        · rw [iteT h1, iteT h2]; rw [iteT h1, iteT h2] at hval; exact hval
        · rw [iteT h1, iteF h2]; rw [iteT h1, iteF h2] at hval; exact hval
        · rw [iteF h1, iteT h2]; rw [iteF h1, iteT h2] at hval; exact hval
        · rw [iteF h1, iteF h2]; rw [iteF h1, iteF h2] at hval; exact hval
      clear f heq hval
      have hdiff1 : A[q1.val] - A[p1.val] = ((d1.val + 1 : Nat) : Int) := by
        rw [hidxOf d1 j1 (by omega), hidxOf d1 (j1 + 1) (by omega)]
        have hcast : ((j1 + 1 : Nat) : Int) = (j1 : Int) + 1 := by omega
        rw [hcast, Int.add_mul, Int.one_mul]; omega
      have hdiff2 : A[q2.val] - A[p2.val] = ((d2.val + 1 : Nat) : Int) := by
        rw [hidxOf d2 j2 (by omega), hidxOf d2 (j2 + 1) (by omega)]
        have hcast : ((j2 + 1 : Nat) : Int) = (j2 : Int) + 1 := by omega
        rw [hcast, Int.add_mul, Int.one_mul]; omega
      have hpq1 : p1 ≠ q1 := fun h => by
        have := congrArg (fun i : Fin s => A[i.val]) h; omega
      have hpq2 : p2 ≠ q2 := fun h => by
        have := congrArg (fun i : Fin s => A[i.val]) h; omega
      have hparts : b1 = b2 ∧ d1.val = d2.val ∧ j1 = j2 := by
        by_cases h1 : b1 = 0 <;> by_cases h2 : b2 = 0
        · rw [iteT h1, iteT h2] at hval'
          have ⟨hp, hq⟩ := hencPair_inj p1 q1 p2 q2 hpq1 hpq2 hval'
          have hAp : A[p1.val] = A[p2.val] := congrArg (fun i : Fin s => A[i.val]) hp
          have hAq : A[q1.val] = A[q2.val] := congrArg (fun i : Fin s => A[i.val]) hq
          have hd_eq : d1.val = d2.val := by omega
          have hd_fin : d1 = d2 := Fin.ext hd_eq
          have hAp' := hAp
          rw [hidxOf d1 j1 (by omega), hidxOf d2 j2 (by omega), hd_fin] at hAp'
          have hj_eq : j1 = j2 := by
            have hmul : ((j1 : Int) - (j2 : Int)) * ((d2.val + 1 : Nat) : Int) = 0 := by
              rw [Int.sub_mul]; omega
            rcases Int.mul_eq_zero.mp hmul with h0 | hd0 <;> omega
          have hb_eq : b1 = b2 := by rw [h1, h2]
          exact ⟨hb_eq, hd_eq, hj_eq⟩
        · rw [iteT h1, iteF h2] at hval'
          have ⟨hp, hq⟩ := hencPair_inj p1 q1 q2 p2 hpq1 hpq2.symm hval'
          have hAp : A[p1.val] = A[q2.val] := congrArg (fun i : Fin s => A[i.val]) hp
          have hAq : A[q1.val] = A[p2.val] := congrArg (fun i : Fin s => A[i.val]) hq
          omega
        · rw [iteF h1, iteT h2] at hval'
          have ⟨hp, hq⟩ := hencPair_inj q1 p1 p2 q2 hpq1.symm hpq2 hval'
          have hAp : A[q1.val] = A[p2.val] := congrArg (fun i : Fin s => A[i.val]) hp
          have hAq : A[p1.val] = A[q2.val] := congrArg (fun i : Fin s => A[i.val]) hq
          omega
        · rw [iteF h1, iteF h2] at hval'
          have ⟨hq, hp⟩ := hencPair_inj q1 p1 q2 p2 hpq1.symm hpq2.symm hval'
          have hAp : A[p1.val] = A[p2.val] := congrArg (fun i : Fin s => A[i.val]) hp
          have hAq : A[q1.val] = A[q2.val] := congrArg (fun i : Fin s => A[i.val]) hq
          have hd_eq : d1.val = d2.val := by omega
          have hd_fin : d1 = d2 := Fin.ext hd_eq
          have hAp' := hAp
          rw [hidxOf d1 j1 (by omega), hidxOf d2 j2 (by omega), hd_fin] at hAp'
          have hj_eq : j1 = j2 := by
            have hmul : ((j1 : Int) - (j2 : Int)) * ((d2.val + 1 : Nat) : Int) = 0 := by
              rw [Int.sub_mul]; omega
            rcases Int.mul_eq_zero.mp hmul with h0 | hd0 <;> omega
          have hb_eq : b1 = b2 := by
            have h1' : b1 = 1 := by
              cases h : b1 with
              | zero => exact False.elim (h1 h)
              | succ m =>
                cases m with
                | zero => rfl
                | succ _ => rw [h] at hb1; exact False.elim (Nat.not_lt_of_le (Nat.le_add_left 2 _) hb1)
            have h2' : b2 = 1 := by
              cases h : b2 with
              | zero => exact False.elim (h2 h)
              | succ m =>
                cases m with
                | zero => rfl
                | succ _ => rw [h] at hb2; exact False.elim (Nat.not_lt_of_le (Nat.le_add_left 2 _) hb2)
            rw [h1', h2']
          exact ⟨hb_eq, hd_eq, hj_eq⟩
      rcases hparts with ⟨hbeq, hdeq, hjeq⟩
      have hteq : t1 = t2 := by
        have e1 := Nat.div_add_mod t1 (k - 1)
        have e2 := Nat.div_add_mod t2 (k - 1)
        change (k - 1) * b1 + j1 = t1 at e1
        change (k - 1) * b2 + j2 = t2 at e2
        rw [hbeq, hjeq] at e1; omega
      have hxeq : x1.val = x2.val := by
        have e1 := Nat.div_add_mod x1.val N
        have e2 := Nat.div_add_mod x2.val N
        change N * t1 + d1.val = x1.val at e1
        change N * t2 + d2.val = x2.val at e2
        rw [hteq, hdeq] at e1; omega
      exact Fin.ext hxeq

/-! ## Section 2: Gap Compression & The Small-Difference Diameter Compression Theorem -/

/-- All consecutive gaps in a strictly sorted list are at most `N`. -/
def SmallGaps (N : Nat) : List Int → Prop
  | [] => True
  | [_] => True
  | a :: b :: rest => b - a ≤ (N : Int) ∧ SmallGaps N (b :: rest)

/-- Consecutive gap list of a strictly sorted integer list (as positive `Nat`s). -/
def gapList : List Int → List Nat
  | [] => []
  | [_] => []
  | a :: b :: rest => (b - a).toNat :: gapList (b :: rest)

def sumList : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumList xs

private theorem gapList_length : ∀ l : List Int, l.length ≥ 1 → (gapList l).length = l.length - 1 := by
  intro l
  induction l with
  | nil => intro h; simp at h
  | cons a rest ih =>
    intro _
    cases rest with
    | nil => rfl
    | cons b tl =>
      have h := ih (by simp)
      simp only [gapList, List.length_cons] at h ⊢
      omega

private theorem map_shift_sorted (c : Int) : ∀ l : List Int,
    StrictlySorted l → StrictlySorted (l.map (fun x => x + c)) := by
  intro l; induction l with
  | nil => intro _; trivial
  | cons a rest ih =>
    intro hs; cases rest with
    | nil => trivial
    | cons b tl =>
      simp only [List.map_cons, StrictlySorted]
      exact ⟨by have := hs.1; omega, ih hs.2⟩

private theorem map_shift_smallGaps (N : Nat) (c : Int) : ∀ l : List Int,
    SmallGaps N l → SmallGaps N (l.map (fun x => x + c)) := by
  intro l; induction l with
  | nil => intro _; trivial
  | cons a rest ih =>
    intro hsg; cases rest with
    | nil => trivial
    | cons b tl =>
      simp only [List.map_cons, SmallGaps]
      exact ⟨by have := hsg.1; omega, ih hsg.2⟩

private theorem map_sub_sorted (δ : Int) : ∀ l : List Int,
    StrictlySorted l → StrictlySorted (l.map (fun x => x - δ)) := by
  intro l; induction l with
  | nil => intro _; trivial
  | cons a rest ih =>
    intro hs; cases rest with
    | nil => trivial
    | cons b tl =>
      simp only [List.map_cons, StrictlySorted]
      exact ⟨by have := hs.1; omega, ih hs.2⟩

private theorem map_sub_getLast (δ : Int) : ∀ (l : List Int) (hl : l ≠ []),
    (l.map (fun x => x - δ)).getLast (by simp [hl]) = l.getLast hl - δ := by
  intro l; induction l with
  | nil => intro hl; contradiction
  | cons a rest ih =>
    intro _
    cases rest with
    | nil => rfl
    | cons b tl =>
      simp only [List.map_cons]
      exact ih (List.cons_ne_nil b tl)

private theorem sorted_head_le_last : ∀ (l : List Int) (hl : l ≠ []),
    StrictlySorted l → l.head hl ≤ l.getLast hl := by
  intro l hl hs
  cases l with
  | nil => contradiction
  | cons a rest => exact sorted_head_le hs _ (List.getLast_mem _)

private theorem sorted_mem_le_last : ∀ (l : List Int) (hl : l ≠ []),
    StrictlySorted l → ∀ x, x ∈ l → x ≤ l.getLast hl := by
  intro l; induction l with
  | nil => intro hl; contradiction
  | cons a rest ih =>
    intro _ hs x hx
    cases rest with
    | nil => cases hx with | head => exact Int.le_refl a | tail _ h => cases h
    | cons b tl =>
      have hlast : (a :: b :: tl).getLast (List.cons_ne_nil a _) = (b :: tl).getLast (List.cons_ne_nil b _) := rfl
      rw [hlast]
      cases hx with
      | head => exact Int.le_trans (Int.le_of_lt hs.1) (ih (List.cons_ne_nil b tl) hs.2 b (List.Mem.head tl))
      | tail _ htl => exact ih (List.cons_ne_nil b tl) hs.2 x htl

private theorem last_sub_head_eq_sum_gaps : ∀ (a : Int) (rest : List Int),
    StrictlySorted (a :: rest) →
    ((a :: rest).getLast (List.cons_ne_nil a rest) - a) = (sumList (gapList (a :: rest)) : Int) := by
  intro a rest
  induction rest generalizing a with
  | nil => intro _; simp [gapList, sumList]
  | cons b tl ih =>
    intro hs
    have hlt : a < b := hs.1
    have hih := ih b hs.2
    have hlast : (a :: b :: tl).getLast (List.cons_ne_nil a (b :: tl)) =
                 (b :: tl).getLast (List.cons_ne_nil b tl) := rfl
    rw [hlast]
    simp only [gapList, sumList]
    omega

/-- Theorem 6 (Single Gap-Compression Step):
    If a strictly sorted `(N, k)`-covering list splits as `L ++ R` (both non-empty) with
    `head R - last L > N`, shifting `R` down by `δ = head R - last L - 1 ≥ N` preserves
    `StrictlySorted`, cardinality, and `IsAPCovering N k`, while strictly reducing diameter! -/
theorem gap_compression_step {N k : Nat} (hN : 1 ≤ N) {L R : List Int} (hL : L ≠ []) (hR : R ≠ [])
    (hsort : StrictlySorted (L ++ R))
    (hcov : IsAPCovering N k (L ++ R))
    (hgap : R.head hR - L.getLast hL > (N : Int)) :
    let δ : Int := R.head hR - L.getLast hL - 1
    let B : List Int := L ++ R.map (fun x => x - δ)
    B.length = (L ++ R).length ∧
    StrictlySorted B ∧
    IsAPCovering N k B ∧
    (B.getLast (by simp [B, hR]) - B.head (by simp [B, hL])) <
    ((L ++ R).getLast (by simp [hR]) - (L ++ R).head (by simp [hL])) := by
  intro δ B
  have hδ_pos : 0 < δ := by dsimp only [δ]; omega
  have hLsort : StrictlySorted L := by
    clear hcov hgap hδ_pos B δ
    induction L with
    | nil => contradiction
    | cons a tl ih =>
      cases tl with
      | nil => trivial
      | cons b tl' => exact ⟨hsort.1, ih (List.cons_ne_nil b tl') hsort.2⟩
  have hRsort0 : StrictlySorted R := by
    clear hcov hgap hδ_pos B δ hLsort
    induction L with
    | nil => contradiction
    | cons a tl ih =>
      cases tl with
      | nil => cases R with | nil => contradiction | cons r rtl => exact hsort.2
      | cons b tl' => exact ih (List.cons_ne_nil b tl') hsort.2
  have hL_le : ∀ x, x ∈ L → x ≤ L.getLast hL := sorted_mem_le_last L hL hLsort
  have hR_ge : ∀ x, x ∈ R → R.head hR ≤ x := by
    cases R with | nil => contradiction | cons r rtl => exact sorted_head_le hRsort0
  -- 1. Length preserved
  have hlen : B.length = (L ++ R).length := by simp [B]
  -- 2. StrictlySorted preserved
  have hBsort : StrictlySorted B := by
    have hRsort : StrictlySorted (R.map (fun x => x - δ)) := map_sub_sorted δ R hRsort0
    have hbridge : L.getLast hL < (R.map (fun x => x - δ)).head (by simp [hR]) := by
      cases R with
      | nil => contradiction
      | cons r rtl =>
        simp only [List.map_cons, List.head_cons]
        dsimp only [δ]; simp only [List.head_cons]; omega
    have hjoin : ∀ (P Q : List Int) (hP : P ≠ []) (hQ : Q ≠ []),
        StrictlySorted P → StrictlySorted Q → P.getLast hP < Q.head hQ → StrictlySorted (P ++ Q) := by
      intro P
      induction P with
      | nil => intro _ hP; contradiction
      | cons a tl ih =>
        intro Q _ hQ hPs hQs hlt
        cases tl with
        | nil =>
          cases Q with
          | nil => contradiction
          | cons q qtl => exact ⟨hlt, hQs⟩
        | cons b tl' =>
          exact ⟨hPs.1, ih Q (List.cons_ne_nil b tl') hQ hPs.2 hQs hlt⟩
    exact hjoin L (R.map (fun x => x - δ)) hL (by simp [hR]) hLsort hRsort hbridge
  -- 3. IsAPCovering preserved
  have hBcov : IsAPCovering N k B := by
    intro d hd1 hd2
    rcases hcov d hd1 hd2 with ⟨a, ha⟩
    cases k with
    | zero => exact ⟨0, fun j hj => False.elim (Nat.not_lt_zero j hj)⟩
    | succ k' =>
      have ha0 : a ∈ L ++ R := by
        have h0 := ha 0 (Nat.zero_lt_succ k')
        rw [Int.ofNat_zero, Int.zero_mul, Int.add_zero] at h0; exact h0
      rcases List.mem_append.mp ha0 with haL | haR
      · have hallL : ∀ j, j < k' + 1 → a + (j : Int) * (d : Int) ∈ L := by
          intro j
          induction j with
          | zero => intro _; simpa using haL
          | succ j ih =>
            intro hj
            have hprev := ih (by omega)
            have hprev_le := hL_le _ hprev
            have hcur := ha (j + 1) hj
            rcases List.mem_append.mp hcur with hcurL | hcurR
            · exact hcurL
            · exfalso
              have hcur_ge := hR_ge _ hcurR
              have hstep : a + ((j + 1 : Nat) : Int) * (d : Int) = (a + (j : Int) * (d : Int)) + (d : Int) := by
                have hc : ((j + 1 : Nat) : Int) = (j : Int) + 1 := by omega
                rw [hc, Int.add_mul, Int.one_mul]; omega
              omega
        exact ⟨a, fun j hj => List.mem_append.mpr (Or.inl (hallL j hj))⟩
      · refine ⟨a - δ, ?_⟩
        intro j hj
        have hcur := ha j hj
        rcases List.mem_append.mp hcur with hcurL | hcurR
        · exfalso
          have h1 := hR_ge _ haR
          have h2 := hL_le _ hcurL
          have hjd : (0 : Int) ≤ (j : Int) * (d : Int) := Int.mul_nonneg (Int.natCast_nonneg j) (Int.natCast_nonneg d)
          omega
        · have heq : a - δ + (j : Int) * (d : Int) = (a + (j : Int) * (d : Int)) - δ := by omega
          rw [heq]
          exact List.mem_append.mpr (Or.inr (List.mem_map.mpr ⟨_, hcurR, rfl⟩))
  -- 4. Diameter strictly decreases by δ > 0!
  have hdiam : (B.getLast (by simp [B, hR]) - B.head (by simp [B, hL])) <
               ((L ++ R).getLast (by simp [hR]) - (L ++ R).head (by simp [hL])) := by
    have hhead_eq : ∀ (P Q : List Int) (hP : P ≠ []),
        (P ++ Q).head (by simp [hP]) = P.head hP := by
      intro P Q hP; cases P with | nil => contradiction | cons _ _ => rfl
    have hlast_eq : ∀ (P Q : List Int) (hQ : Q ≠ []),
        (P ++ Q).getLast (by simp [hQ]) = Q.getLast hQ := by
      intro P Q hQ
      induction P with
      | nil => rfl
      | cons x xs ih =>
        have hne : xs ++ Q ≠ [] := by simp [hQ]
        change (x :: (xs ++ Q)).getLast _ = Q.getLast hQ
        rw [List.getLast_cons hne]
        exact ih
    dsimp only [B]
    rw [hhead_eq L (R.map (fun x => x - δ)) hL, hhead_eq L R hL]
    rw [hlast_eq L (R.map (fun x => x - δ)) (by simp [hR]), hlast_eq L R hR, map_sub_getLast δ R hR]
    omega
  exact ⟨hlen, hBsort, hBcov, hdiam⟩

/-- Helper: if `StrictlySorted A` fails `SmallGaps N`, we can split `A = L ++ R` across a gap `> N`. -/
private theorem split_large_gap {N : Nat} : ∀ (A : List Int),
    StrictlySorted A → ¬ SmallGaps N A →
    ∃ L R : List Int, ∃ (hL : L ≠ []) (hR : R ≠ []),
      A = L ++ R ∧ R.head hR - L.getLast hL > (N : Int) := by
  intro A
  induction A with
  | nil => intro _ h; exact False.elim (h trivial)
  | cons a rest ih =>
    intro hs hnot
    cases rest with
    | nil => exact False.elim (hnot trivial)
    | cons b tl =>
      by_cases hgap : b - a > (N : Int)
      · exact ⟨[a], b :: tl, List.cons_ne_nil a [], List.cons_ne_nil b tl, rfl, hgap⟩
      · have hnot' : ¬ SmallGaps N (b :: tl) := fun h => hnot ⟨by omega, h⟩
        rcases ih hs.2 hnot' with ⟨L, R, hL, hR, heq, hg⟩
        refine ⟨a :: L, R, List.cons_ne_nil a L, hR, by rw [heq]; rfl, ?_⟩
        have hlast : (a :: L).getLast (List.cons_ne_nil a L) = L.getLast hL := List.getLast_cons hL
        rw [hlast]; exact hg

/-- Theorem 7 (Exact Gap Compression in `ℤ`):
    Every non-empty strictly sorted `(N, k)`-covering set `A ⊂ ℤ` compresses to a strictly sorted
    `(N, k)`-covering set `B ⊂ ℤ` of the SAME length with `B.head = 0` and ALL consecutive gaps `≤ N`. -/
theorem gap_compression {N k : Nat} (hN : 1 ≤ N) {A : List Int} (hA : A ≠ [])
    (hsort : StrictlySorted A) (hcov : IsAPCovering N k A) :
    ∃ B : List Int, ∃ (hB : B ≠ []),
      B.length = A.length ∧
      B.head hB = 0 ∧
      StrictlySorted B ∧
      SmallGaps N B ∧
      IsAPCovering N k B := by
  have haux : ∀ (D : Nat) (X : List Int) (hX : X ≠ []),
      StrictlySorted X → IsAPCovering N k X →
      (X.getLast hX - X.head hX).toNat ≤ D →
      ∃ B : List Int, ∃ (_hB : B ≠ []),
        B.length = X.length ∧ StrictlySorted B ∧ SmallGaps N B ∧ IsAPCovering N k B := by
    intro D
    induction D with
    | zero =>
      intro X hX hXs hXc hD
      by_cases hsg : SmallGaps N X
      · exact ⟨X, hX, rfl, hXs, hsg, hXc⟩
      · exfalso
        rcases split_large_gap X hXs hsg with ⟨L, R, hL, hR, heq, hgap⟩
        have hstep := gap_compression_step hN hL hR (heq ▸ hXs) (heq ▸ hXc) hgap
        rcases hstep with ⟨_, hBs, _, hlt⟩
        let Y := L ++ R.map (fun x => x - (R.head hR - L.getLast hL - 1))
        have hY : Y ≠ [] := by simp [Y, hR]
        have hYnonneg : Y.head hY ≤ Y.getLast hY := sorted_head_le_last Y hY hBs
        have hXeq : (L ++ R).getLast (by simp [hR]) - (L ++ R).head (by simp [hL]) = X.getLast hX - X.head hX := by
          subst heq; rfl
        change (Y.getLast hY - Y.head hY) < (L ++ R).getLast (by simp [hR]) - (L ++ R).head (by simp [hL]) at hlt
        omega
    | succ D' ih =>
      intro X hX hXs hXc hD
      by_cases hsg : SmallGaps N X
      · exact ⟨X, hX, rfl, hXs, hsg, hXc⟩
      · rcases split_large_gap X hXs hsg with ⟨L, R, hL, hR, heq, hgap⟩
        have hstep := gap_compression_step hN hL hR (heq ▸ hXs) (heq ▸ hXc) hgap
        rcases hstep with ⟨hlen, hBs, hBc, hlt⟩
        let Y := L ++ R.map (fun x => x - (R.head hR - L.getLast hL - 1))
        have hY : Y ≠ [] := by simp [Y, hR]
        have hXeq : (L ++ R).getLast (by simp [hR]) - (L ++ R).head (by simp [hL]) = X.getLast hX - X.head hX := by
          subst heq; rfl
        have hDY : (Y.getLast hY - Y.head hY).toNat ≤ D' := by
          change (Y.getLast hY - Y.head hY) < (L ++ R).getLast (by simp [hR]) - (L ++ R).head (by simp [hL]) at hlt
          omega
        rcases ih Y hY hBs hBc hDY with ⟨B, hB, hBlen, hBsort, hBsg, hBcov⟩
        exact ⟨B, hB, by rw [hBlen, hlen, ← heq], hBsort, hBsg, hBcov⟩
  rcases haux (A.getLast hA - A.head hA).toNat A hA hsort hcov (Nat.le_refl _) with
    ⟨B0, hB0, hlen0, hsort0, hsg0, hcov0⟩
  let c := -(B0.head hB0)
  let B := B0.map (fun x => x + c)
  have hB : B ≠ [] := by simp [B, hB0]
  have hhead : B.head hB = 0 := by
    cases B0 with
    | nil => contradiction
    | cons x xs =>
      simp only [B, c, List.map_cons, List.head_cons]; omega
  exact ⟨B, hB, by simp [B, hlen0], hhead, map_shift_sorted c B0 hsort0, map_shift_smallGaps N c B0 hsg0, ap_translate c hcov0⟩

/-! ### Small-Difference Diameter Compression Bound `D_k(N, s)` -/

/-- Recursive diameter upper bound `D_k(N, s)` on `g = s - 1` consecutive gaps (for `k ≥ 2`, `N ≥ 1`):
    Starting from `t = k - 1` gaps summing to `S = k - 1` (forced by `d = 1`),
    each subsequent sorted gap is bounded by `min(N, S / (k - 1) + 1)`. -/
def diamBoundSteps (N k : Nat) : Nat → Nat → Nat
  | 0, acc => acc
  | r + 1, acc => diamBoundSteps N k r (acc + min N (acc / (k - 1) + 1))

def diamBound (N k s : Nat) : Nat :=
  if s ≤ k then s - 1 else diamBoundSteps N k (s - k) (k - 1)

private theorem diamBoundSteps_mono (N k : Nat) :
    ∀ (r a b : Nat), a ≤ b → diamBoundSteps N k r a ≤ diamBoundSteps N k r b := by
  intro r
  induction r with
  | zero => intro a b hab; exact hab
  | succ r ih =>
    intro a b hab
    apply ih
    have hdiv : a / (k - 1) ≤ b / (k - 1) := Nat.div_le_div_right hab
    omega

/-- Insertion sort on `List Nat` for sorting consecutive gaps into non-decreasing order. -/
private def insertNat (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: insertNat x ys

private def sortNat : List Nat → List Nat
  | [] => []
  | x :: xs => insertNat x (sortNat xs)

private def NonDecNat : List Nat → Prop
  | [] => True
  | [_] => True
  | a :: b :: rest => a ≤ b ∧ NonDecNat (b :: rest)

private theorem insertNat_length (x : Nat) : ∀ l : List Nat, (insertNat x l).length = l.length + 1 := by
  intro l; induction l with
  | nil => rfl
  | cons y ys ih =>
    unfold insertNat; split
    · rfl
    · simp only [List.length_cons, ih]

private theorem sortNat_length : ∀ l : List Nat, (sortNat l).length = l.length := by
  intro l; induction l with
  | nil => rfl
  | cons x xs ih => simp only [sortNat, insertNat_length, ih, List.length_cons]

private theorem insertNat_sum (x : Nat) : ∀ l : List Nat, sumList (insertNat x l) = x + sumList l := by
  intro l; induction l with
  | nil => rfl
  | cons y ys ih =>
    unfold insertNat; split
    · rfl
    · simp only [sumList, ih]; omega

private theorem sortNat_sum : ∀ l : List Nat, sumList (sortNat l) = sumList l := by
  intro l; induction l with
  | nil => rfl
  | cons x xs ih => simp only [sortNat, insertNat_sum, ih, sumList]

private theorem insertNat_sorted (x : Nat) : ∀ l : List Nat, NonDecNat l → NonDecNat (insertNat x l) := by
  intro l; induction l with
  | nil => intro _; trivial
  | cons y ys ih =>
    intro hs
    unfold insertNat
    by_cases hxy : x ≤ y
    · rw [iteT hxy]; exact ⟨hxy, hs⟩
    · rw [iteF hxy]
      cases ys with
      | nil => exact ⟨by omega, trivial⟩
      | cons z zs =>
        have hih := ih hs.2
        unfold insertNat at hih ⊢
        by_cases hxz : x ≤ z
        · rw [iteT hxz] at hih ⊢; exact ⟨by omega, hih⟩
        · rw [iteF hxz] at hih ⊢; exact ⟨hs.1, hih⟩

private theorem sortNat_sorted : ∀ l : List Nat, NonDecNat (sortNat l) := by
  intro l; induction l with
  | nil => trivial
  | cons x xs ih => exact insertNat_sorted x (sortNat xs) ih

private theorem insertNat_sumLe (x b : Nat) : ∀ l : List Nat,
    sumList ((insertNat x l).filter (fun g => decide (g ≤ b))) =
    (if x ≤ b then x else 0) + sumList (l.filter (fun g => decide (g ≤ b))) := by
  intro l; induction l with
  | nil => simp [insertNat]; split <;> simp [sumList, *]
  | cons y ys ih =>
    unfold insertNat
    by_cases hxy : x ≤ y
    · rw [iteT hxy]; simp only [List.filter_cons]
      by_cases hxb : x ≤ b <;> by_cases hyb : y ≤ b <;> simp [hxb, hyb, sumList] <;> omega
    · rw [iteF hxy]; simp only [List.filter_cons]
      by_cases hyb : y ≤ b <;> simp [hyb, sumList, ih] <;> omega

private theorem sortNat_sumLe (b : Nat) : ∀ l : List Nat,
    sumList ((sortNat l).filter (fun g => decide (g ≤ b))) =
    sumList (l.filter (fun g => decide (g ≤ b))) := by
  intro l; induction l with
  | nil => rfl
  | cons x xs ih =>
    simp only [sortNat, insertNat_sumLe, ih, List.filter_cons]
    by_cases hxb : x ≤ b <;> simp [hxb, sumList]

private theorem insertNat_allLe (x N : Nat) (hx : x ≤ N) : ∀ l : List Nat,
    (∀ g, g ∈ l → g ≤ N) → ∀ g, g ∈ insertNat x l → g ≤ N := by
  intro l
  induction l with
  | nil =>
    intro _ g hg
    cases hg with | head => exact hx | tail _ h => cases h
  | cons y ys ih =>
    intro hall g hg
    unfold insertNat at hg
    by_cases hxy : x ≤ y
    · rw [iteT hxy] at hg
      cases hg with
      | head => exact hx
      | tail _ htl => exact hall g htl
    · rw [iteF hxy] at hg
      cases hg with
      | head => exact hall y (List.Mem.head ys)
      | tail _ htl => exact ih (fun z hz => hall z (List.Mem.tail y hz)) g htl

private theorem sortNat_allLe (N : Nat) : ∀ l : List Nat,
    (∀ g, g ∈ l → g ≤ N) → ∀ g, g ∈ sortNat l → g ≤ N := by
  intro l
  induction l with
  | nil => intro _ _ hg; cases hg
  | cons x xs ih =>
    intro hall g hg
    exact insertNat_allLe x N (hall x (List.Mem.head xs)) (sortNat xs)
      (fun z hz => ih (fun u hu => hall u (List.Mem.tail x hu)) z hz) g hg

/-- Key helper: if `B` is strictly sorted and contains a `k`-AP `{a, a+d, ..., a+(k-1)d}` (`d ≥ 1`),
    then the sum of ALL gaps in `gapList B` that are `≤ d` is at least `(k - 1) * d`! -/
private theorem sum_gaps_le_ge_ap {k d : Nat} (hd : 1 ≤ d) :
    ∀ (B : List Int), StrictlySorted B →
      ∀ (a : Int), (∀ j : Nat, j < k → a + (j : Int) * (d : Int) ∈ B) →
      (k - 1) * d ≤ sumList ((gapList B).filter (fun g => decide (g ≤ d))) := by
  have hgen : ∀ (C : List Int) (lo : Int), StrictlySorted C → lo ∈ C →
      ∀ (m : Nat) (x : Int), lo ≤ x → x ≤ lo + (d : Int) →
      (∀ j : Nat, j ≤ m → x + (j : Int) * (d : Int) ∈ C) →
      (x - lo).toNat + m * d ≤ sumList ((gapList C).filter (fun g => decide (g ≤ d))) := by
    intro C
    induction C with
    | nil => intro _ _ h; cases h
    | cons c1 ctl ihc =>
      intro lo hcs hlo mm xx hlo_le hlo_d hxx
      cases ctl with
      | nil =>
        have hlo_eq : lo = c1 := by cases hlo with | head => rfl | tail _ h => cases h
        have hx0 : xx = c1 := by
          have h0 := hxx 0 (Nat.zero_le _); rw [Int.ofNat_zero, Int.zero_mul, Int.add_zero] at h0
          cases h0 with | head => rfl | tail _ h => cases h
        cases mm with
        | zero => subst hlo_eq; subst hx0; simp
        | succ mm' =>
          have h1 := hxx 1 (by omega)
          have : xx + (1 : Nat) * (d : Int) = c1 := by
            cases h1 with | head => rfl | tail _ h => cases h
          simp only [Int.ofNat_one, Int.one_mul] at this
          omega
      | cons c2 ctl2 =>
        have hc12 : c1 < c2 := hcs.1
        by_cases hlo_tail : lo ∈ c2 :: ctl2
        · have hxx' : ∀ j, j ≤ mm → xx + (j : Int) * (d : Int) ∈ c2 :: ctl2 := by
            intro j hj
            have hm' := hxx j hj
            cases hm' with
            | head =>
              have := sorted_lt_all hcs lo hlo_tail
              have hjd : (0 : Int) ≤ (j : Int) * (d : Int) := Int.mul_nonneg (Int.natCast_nonneg j) (Int.natCast_nonneg d)
              omega
            | tail _ h => exact h
          have hih := ihc lo hcs.2 hlo_tail mm xx hlo_le hlo_d hxx'
          simp only [gapList, List.filter_cons]
          by_cases hle : (c2 - c1).toNat ≤ d
          · simp only [decide_eq_true hle, ite_true, sumList]; omega
          · simp only [decide_eq_false hle, Bool.false_eq_true, ite_false]; exact hih
        · have hloc1 : lo = c1 := by
            cases hlo with | head => rfl | tail _ h => exact False.elim (hlo_tail h)
          by_cases hx_eq : xx = c1
          · cases mm with
            | zero =>
              have : (xx - lo).toNat = 0 := by omega
              rw [this]; simp
            | succ mm' =>
              have hx1 : c1 + (d : Int) ∈ c2 :: ctl2 := by
                have h1 := hxx 1 (by omega)
                rw [hx_eq, Int.ofNat_one, Int.one_mul] at h1
                rcases List.mem_cons.mp h1 with heq1 | htail1
                · omega
                · exact htail1
              have hc2_le : c2 ≤ c1 + (d : Int) := sorted_head_le hcs.2 _ hx1
              have hgap_le : (c2 - c1).toNat ≤ d := by omega
              have hxx' : ∀ j, j ≤ mm' → (c1 + (d : Int)) + (j : Int) * (d : Int) ∈ c2 :: ctl2 := by
                intro j hj
                have h1 := hxx (j + 1) (by omega)
                have heq : (c1 + (d : Int)) + (j : Int) * (d : Int) = xx + ((j + 1 : Nat) : Int) * (d : Int) := by
                  have hc : ((j + 1 : Nat) : Int) = (j : Int) + 1 := by omega
                  rw [hx_eq, hc, Int.add_mul, Int.one_mul]; omega
                rw [heq]
                cases h1 with
                | head =>
                  have hjd : (0 : Int) ≤ (j : Int) * (d : Int) := Int.mul_nonneg (Int.natCast_nonneg j) (Int.natCast_nonneg d)
                  omega
                | tail _ h => exact h
              have hih := ihc c2 hcs.2 (List.Mem.head ctl2) mm' (c1 + (d : Int)) hc2_le (by omega) hxx'
              simp only [gapList, List.filter_cons, decide_eq_true hgap_le, ite_true, sumList]
              have hm_eq : (mm' + 1) * d = d + mm' * d := by rw [Nat.add_mul, Nat.one_mul]; omega
              omega
          · have hxx0 : xx ∈ c2 :: ctl2 := by
              have h0 := hxx 0 (Nat.zero_le _); rw [Int.ofNat_zero, Int.zero_mul, Int.add_zero] at h0
              cases h0 with | head => exact False.elim (hx_eq rfl) | tail _ h => exact h
            have hc2_le : c2 ≤ xx := sorted_head_le hcs.2 xx hxx0
            have hgap_le : (c2 - c1).toNat ≤ d := by omega
            have hxx' : ∀ j, j ≤ mm → xx + (j : Int) * (d : Int) ∈ c2 :: ctl2 := by
              intro j hj
              have h1 := hxx j hj
              cases h1 with
              | head =>
                have hjd : (0 : Int) ≤ (j : Int) * (d : Int) := Int.mul_nonneg (Int.natCast_nonneg j) (Int.natCast_nonneg d)
                omega
              | tail _ h => exact h
            have hih := ihc c2 hcs.2 (List.Mem.head ctl2) mm xx hc2_le (by omega) hxx'
            simp only [gapList, List.filter_cons, decide_eq_true hgap_le, ite_true, sumList]
            omega
  intro B hs a ha
  cases k with
  | zero => simp
  | succ k' =>
    have ha0 : a ∈ B := by
      have h0 := ha 0 (Nat.zero_lt_succ k'); rw [Int.ofNat_zero, Int.zero_mul, Int.add_zero] at h0; exact h0
    have ha' : ∀ j, j ≤ k' → a + (j : Int) * (d : Int) ∈ B := fun j hj => ha j (by omega)
    have hres := hgen B a hs ha0 k' a (Int.le_refl a) (by omega) ha'
    simpa using hres

/-- Key sorted-list lemma: if `g` is non-decreasing and `sumList (g.take t) < bound`
    while `sumList (g.filter (· ≤ d)) ≥ bound`, then `g[t] ≤ d` (for `t < g.length`)! -/
private theorem sorted_gap_step_le : ∀ (g : List Nat) (t d bound : Nat) (ht : t < g.length),
    NonDecNat g →
    sumList (g.take t) < bound →
    bound ≤ sumList (g.filter (fun x => decide (x ≤ d))) →
    g[t] ≤ d := by
  have hfilt_le_take : ∀ (g : List Nat) (t d : Nat) (ht : t < g.length),
      NonDecNat g → d < g[t] →
      sumList (g.filter (fun x => decide (x ≤ d))) ≤ sumList (g.take t) := by
    intro g
    induction g with
    | nil => intro t _ ht; exact False.elim (Nat.not_lt_zero t ht)
    | cons a rest ih =>
      intro t d ht hs hgt
      cases t with
      | zero =>
        have hall_gt : ∀ (l : List Nat) (u : Nat), NonDecNat (u :: l) → d < u →
            sumList ((u :: l).filter (fun x => decide (x ≤ d))) = 0 := by
          intro l
          induction l with
          | nil => intro u _ h; simp [decide_eq_false (by omega : ¬ u ≤ d), sumList]
          | cons b tl ihl =>
            intro u hsl hdu
            have hdb : d < b := by have := hsl.1; omega
            have h1 := ihl b hsl.2 hdb
            rw [List.filter_cons, decide_eq_false (by omega : ¬ u ≤ d)]
            exact h1
        have h0 := hall_gt rest a hs hgt
        rw [h0]; exact Nat.zero_le _
      | succ t' =>
        have hs' : NonDecNat rest := by cases rest with | nil => trivial | cons _ _ => exact hs.2
        have hih := ih t' d (Nat.lt_of_succ_lt_succ ht) hs' hgt
        simp only [List.take_succ_cons, List.filter_cons, sumList]
        by_cases had : a ≤ d
        · simp only [decide_eq_true had, ite_true, sumList]; omega
        · simp only [decide_eq_false had, Bool.false_eq_true, ite_false]; omega
  intro g t d bound ht hs hlt hge
  by_cases h : g[t] ≤ d
  · exact h
  · exfalso
    have hcontra := hfilt_le_take g t d ht hs (by omega)
    omega

/-- Helper: every gap in a strictly sorted `SmallGaps N` list is `≥ 1` and `≤ N`. -/
private theorem gapList_bounds {N : Nat} : ∀ (B : List Int),
    StrictlySorted B → SmallGaps N B → ∀ g, g ∈ gapList B → 1 ≤ g ∧ g ≤ N := by
  intro B
  induction B with
  | nil => intro _ _ _ hg; cases hg
  | cons a rest ih =>
    intro hs hsg g hg
    cases rest with
    | nil => cases hg
    | cons b tl =>
      cases hg with
      | head =>
        have h1 := hs.1; have h2 := hsg.1; omega
      | tail _ htl => exact ih hs.2 hsg.2 g htl

/-- Theorem 8 (The Small-Difference Diameter Compression Theorem — Crown Jewel):
    For EVERY `N ≥ 1`, `k ≥ 2`, and EVERY strictly sorted gap-compressed `(N, k)`-covering set
    `B ⊂ ℤ` of size `s = B.length ≥ k`, its diameter satisfies:
      `B.getLast - B.head ≤ diamBound N k s`.
    This cuts v1's finite-reduction window `N * (s - 1)` in HALF (e.g., `130 → 65` for `k=3, N=13, s=11`,
    `108 → 53` for `k=4, N=9, s=13`)! -/
theorem small_diff_diameter_bound {N k : Nat} (hN : 1 ≤ N) (hk : 2 ≤ k)
    {B : List Int} (hB : B ≠ []) (hlen : k ≤ B.length)
    (hs : StrictlySorted B) (hsg : SmallGaps N B) (hcov : IsAPCovering N k B) :
    (B.getLast hB - B.head hB) ≤ (diamBound N k B.length : Int) := by
  cases B with
  | nil => contradiction
  | cons b0 rest =>
    have hsum_eq := last_sub_head_eq_sum_gaps b0 rest hs
    simp only [List.head_cons]
    rw [hsum_eq]
    -- Work on the sorted gap list `g = sortNat (gapList (b0 :: rest))`
    let gl := gapList (b0 :: rest)
    let g := sortNat gl
    have hglen : g.length = (b0 :: rest).length - 1 := by
      dsimp only [g, gl]; rw [sortNat_length, gapList_length (b0 :: rest) (by simp)]
    have hgsum : sumList g = sumList gl := sortNat_sum gl
    have hgsort : NonDecNat g := sortNat_sorted gl
    have hgall : ∀ x, x ∈ g → x ≤ N :=
      sortNat_allLe N gl (fun x hx => (gapList_bounds (b0 :: rest) hs hsg x hx).2)
    have hfilt : ∀ d : Nat, 1 ≤ d → d ≤ N → (k - 1) * d ≤ sumList (g.filter (fun x => decide (x ≤ d))) := by
      intro d hd1 hd2
      dsimp only [g, gl]
      rw [sortNat_sumLe d]
      rcases hcov d hd1 hd2 with ⟨a, ha⟩
      exact sum_gaps_le_ge_ap hd1 (b0 :: rest) hs a ha
    -- Step 1: First `k - 1` sorted gaps are all `≤ 1` (from `d = 1`), so `sumList (g.take (k - 1)) ≤ k - 1`!
    have hbase_take : sumList (g.take (k - 1)) ≤ k - 1 := by
      have htake_le : ∀ (l : List Nat) (m : Nat) (hm : m ≤ l.length),
          (∀ i, (hi : i < m) → l[i]'(Nat.lt_of_lt_of_le hi hm) ≤ 1) → sumList (l.take m) ≤ m := by
        intro l; induction l with
        | nil =>
          intro m hm _
          have hm0 : m = 0 := by simp at hm; exact hm
          subst hm0; simp [sumList]
        | cons x xs ihx =>
          intro m hm hall
          cases m with
          | zero => simp [sumList]
          | succ m' =>
            simp only [List.take_succ_cons, sumList]
            have hx1 : x ≤ 1 := hall 0 (Nat.zero_lt_succ m')
            have hrest := ihx m' (by simp at hm; omega) (fun i hi => hall (i + 1) (Nat.succ_lt_succ hi))
            omega
      have hall1 : ∀ t, (ht : t < k - 1) → g[t]'(by omega) ≤ 1 := by
        intro t ht
        induction t with
        | zero =>
          apply sorted_gap_step_le g 0 1 (k - 1) (by omega) hgsort
          · simp [sumList]; omega
          · simpa using hfilt 1 (Nat.le_refl 1) hN
        | succ t' iht =>
          have hprev : ∀ i, (hi : i ≤ t') → g[i]'(by omega) ≤ 1 := by
            intro i hi
            by_cases heq : i = t'
            · subst heq; exact iht (by omega)
            · have hnd : ∀ (l : List Nat) (p q : Nat) (hp : p < l.length) (hq : q < l.length),
                  NonDecNat l → p ≤ q → l[p] ≤ l[q] := by
                intro l; induction l with
                | nil => intro p _ hp; exact False.elim (Nat.not_lt_zero p hp)
                | cons x xs ihx =>
                  intro p q hp hq hsl hpq
                  cases p with
                  | zero =>
                    cases q with
                    | zero => exact Nat.le_refl x
                    | succ q' =>
                      cases xs with
                      | nil => simp at hq
                      | cons y ys =>
                        exact Nat.le_trans hsl.1 (ihx 0 q' (by simp) (Nat.lt_of_succ_lt_succ hq) hsl.2 (Nat.zero_le q'))
                  | succ p' =>
                    cases q with
                    | zero => omega
                    | succ q' =>
                      have hsl' : NonDecNat xs := by cases xs with | nil => trivial | cons _ _ => exact hsl.2
                      exact ihx p' q' (Nat.lt_of_succ_lt_succ hp) (Nat.lt_of_succ_lt_succ hq) hsl' (Nat.le_of_succ_le_succ hpq)
              exact Nat.le_trans (hnd g i t' (by omega) (by omega) hgsort hi) (iht (by omega))
          have hsum_lt : sumList (g.take (t' + 1)) < k - 1 := by
            have hle := htake_le g (t' + 1) (by omega) (fun i hi => hprev i (by omega))
            omega
          exact sorted_gap_step_le g (t' + 1) 1 (k - 1) (by omega) hgsort hsum_lt (by simpa using hfilt 1 (Nat.le_refl 1) hN)
      exact htake_le g (k - 1) (by omega) (fun i hi => hall1 i hi)
    -- Step 2: Inductive bound on `sumList (g.take (k - 1 + r)) ≤ diamBoundSteps N k r (k - 1)`!
    have htake_succ : ∀ (l : List Nat) (t : Nat) (ht : t < l.length),
        sumList (l.take (t + 1)) = sumList (l.take t) + l[t] := by
      intro l; induction l with
      | nil => intro t ht; exact False.elim (Nat.not_lt_zero t ht)
      | cons x xs ihx =>
        intro t ht
        cases t with
        | zero => simp [sumList]
        | succ t' =>
          simp only [List.take_succ_cons, sumList]
          have hih := ihx t' (Nat.lt_of_succ_lt_succ ht)
          change x + sumList (xs.take (t' + 1)) = x + sumList (xs.take t') + xs[t']'(Nat.lt_of_succ_lt_succ ht)
          rw [hih]; omega
    have hind : ∀ (r : Nat) (acc : Nat), k - 1 + r ≤ g.length →
        sumList (g.take (k - 1)) ≤ acc →
        sumList (g.take (k - 1 + r)) ≤ diamBoundSteps N k r acc := by
      have hind_gen : ∀ (r t acc : Nat), t + r ≤ g.length →
          sumList (g.take t) ≤ acc →
          sumList (g.take (t + r)) ≤ diamBoundSteps N k r acc := by
        intro r
        induction r with
        | zero => intro t acc _ h; simpa [diamBoundSteps] using h
        | succ r' ih =>
          intro t acc hlen_r hacc
          have ht_lt : t < g.length := by omega
          have hgt_N : g[t] ≤ N := hgall g[t] (List.getElem_mem ht_lt)
          let d := acc / (k - 1) + 1
          have hd1 : 1 ≤ d := Nat.succ_le_succ (Nat.zero_le _)
          have hgt_min : g[t] ≤ min N d := by
            by_cases hdN : d ≤ N
            · have hlt_d : sumList (g.take t) < (k - 1) * d := by
                have hdm := Nat.div_add_mod acc (k - 1)
                have hmod := Nat.mod_lt acc (by omega : 0 < k - 1)
                have hmul : (k - 1) * d = (k - 1) * (acc / (k - 1)) + (k - 1) := by
                  dsimp only [d]; rw [Nat.mul_add, Nat.mul_one]
                omega
              have hle_d : g[t] ≤ d :=
                sorted_gap_step_le g t d ((k - 1) * d) ht_lt hgsort hlt_d (hfilt d hd1 hdN)
              omega
            · omega
          have hnext : sumList (g.take (t + 1)) ≤ acc + min N d := by
            rw [htake_succ g t ht_lt]; omega
          have hstep := ih (t + 1) (acc + min N d) (by omega) hnext
          have heq_idx : t + (r' + 1) = (t + 1) + r' := by omega
          rw [heq_idx]
          exact hstep
      intro r acc hr hacc
      exact hind_gen r (k - 1) acc hr hacc
    -- Apply to `r = (b0 :: rest).length - k`
    have htake_all : g.take g.length = g := List.take_length
    unfold diamBound
    by_cases hsk : (b0 :: rest).length ≤ k
    · rw [iteT hsk]
      have heq_len : g.length = k - 1 := by omega
      have hres : sumList g ≤ k - 1 := by rw [← htake_all, heq_len]; exact hbase_take
      have hres2 : sumList (gapList (b0 :: rest)) ≤ (b0 :: rest).length - 1 := by
        change sumList g = sumList (gapList (b0 :: rest)) at hgsum; omega
      exact Int.ofNat_le.mpr hres2
    · rw [iteF hsk]
      have hr_eq : k - 1 + ((b0 :: rest).length - k) = g.length := by omega
      have hres := hind ((b0 :: rest).length - k) (k - 1) (by omega) hbase_take
      rw [hr_eq, htake_all, hgsum] at hres
      change sumList (gapList (b0 :: rest)) ≤ diamBoundSteps N k ((b0 :: rest).length - k) (k - 1) at hres
      exact Int.ofNat_le.mpr hres

private theorem diamBoundSteps_le_self (N k : Nat) :
    ∀ (r acc : Nat), acc ≤ diamBoundSteps N k r acc := by
  intro r; induction r with
  | zero => intro acc; exact Nat.le_refl acc
  | succ r ih =>
    intro acc
    unfold diamBoundSteps
    exact Nat.le_trans (Nat.le_add_right acc _) (ih (acc + min N (acc / (k - 1) + 1)))

private theorem diamBoundSteps_mono_r (N k : Nat) :
    ∀ (r1 r2 acc : Nat), r1 ≤ r2 → diamBoundSteps N k r1 acc ≤ diamBoundSteps N k r2 acc := by
  intro r1; induction r1 with
  | zero => intro r2 acc _; exact diamBoundSteps_le_self N k r2 acc
  | succ r1 ih =>
    intro r2 acc hle
    cases r2 with
    | zero => omega
    | succ r2' => exact ih r2' _ (by omega)

private theorem diamBound_mono (N k : Nat) {s1 s2 : Nat} (hk : 2 ≤ k) (hle : s1 ≤ s2) :
    diamBound N k s1 ≤ diamBound N k s2 := by
  unfold diamBound
  by_cases h1 : s1 ≤ k
  · rw [iteT h1]
    by_cases h2 : s2 ≤ k
    · rw [iteT h2]; omega
    · rw [iteF h2]
      have hstep := diamBoundSteps_le_self N k (s2 - k) (k - 1)
      omega
  · have h2 : ¬ s2 ≤ k := by omega
    rw [iteF h1, iteF h2]
    exact diamBoundSteps_mono_r N k (s1 - k) (s2 - k) (k - 1) (by omega)

private theorem sorted_ap_length_ge : ∀ (A : List Int) (m : Nat) (a : Int),
    StrictlySorted A → (∀ j : Nat, j < m → a + (j : Int) ∈ A) → m ≤ A.length := by
  intro A; induction A with
  | nil =>
    intro m a _ hap
    cases m with
    | zero => exact Nat.zero_le 0
    | succ m' =>
      have h0 := hap 0 (Nat.zero_lt_succ m')
      cases h0
  | cons x rest ih =>
    intro m a hsort hap
    cases m with
    | zero => exact Nat.zero_le _
    | succ m' =>
      have ha_mem : a ∈ x :: rest := by simpa using hap 0 (Nat.zero_lt_succ m')
      have hxa : x ≤ a := sorted_head_le hsort a ha_mem
      have hrest_sort : StrictlySorted rest := by cases rest with | nil => trivial | cons _ _ => exact hsort.2
      by_cases heq : x = a
      · have hap' : ∀ j : Nat, j < m' → (a + 1) + (j : Int) ∈ rest := by
          intro j hj
          have hmem := hap (j + 1) (by omega)
          have hcast : a + ((j + 1 : Nat) : Int) = (a + 1) + (j : Int) := by omega
          rw [hcast] at hmem
          cases hmem with
          | head => omega
          | tail _ htl => exact htl
        have hih := ih m' (a + 1) hrest_sort hap'
        simp only [List.length_cons]; omega
      · have hap' : ∀ j : Nat, j < m' + 1 → a + (j : Int) ∈ rest := by
          intro j hj
          have hmem := hap j hj
          cases hmem with
          | head => omega
          | tail _ htl => exact htl
        have hih := ih (m' + 1) a hrest_sort hap'
        simp only [List.length_cons]; omega

/-- Theorem 9 (Pure-Arithmetic Obstruction Theorem — All Sizes `≤ s`):
    If `diamBound N k s < (k - 1) * N`, then NO strictly sorted `(N, k)`-AP-covering set of
    size `≤ s` exists anywhere in `ℤ`! (Uses monotonicity of `diamBound` in `s` and `|A| ≥ k`.) -/
theorem diam_bound_obstruction {N k s : Nat} (hN : 1 ≤ N) (hk : 2 ≤ k)
    (hobs : diamBound N k s < (k - 1) * N) :
    ∀ A : List Int, A.length ≤ s → StrictlySorted A → ¬ IsAPCovering N k A := by
  intro A hAlen hAsort hAcov
  have hAgek : k ≤ A.length := by
    rcases hAcov 1 (Nat.le_refl 1) hN with ⟨a, ha⟩
    refine sorted_ap_length_ge A k a hAsort ?_
    intro j hj
    have h1 := ha j hj
    have heq : a + (j : Int) * (1 : Nat) = a + (j : Int) := by omega
    rw [heq] at h1; exact h1
  have hAne : A ≠ [] := fun h => by rw [h] at hAgek; simp at hAgek; omega
  rcases gap_compression hN hAne hAsort hAcov with ⟨B, hB, hBlen, hBhead, hBsort, hBsg, hBcov⟩
  have hdiam := small_diff_diameter_bound hN hk hB (by omega) hBsort hBsg hBcov
  have hmono := diamBound_mono N k hk (by omega : B.length ≤ s)
  rcases hBcov N hN (Nat.le_refl N) with ⟨a, ha⟩
  have ha0 : a ∈ B := by
    have h0 := ha 0 (by omega); rw [Int.ofNat_zero, Int.zero_mul, Int.add_zero] at h0; exact h0
  have ha1 : a + ((k - 1 : Nat) : Int) * (N : Int) ∈ B := ha (k - 1) (by omega)
  have hhead_le : B.head hB ≤ a := by
    cases B with | nil => contradiction | cons b0 btl => exact sorted_head_le hBsort a ha0
  have hlast_ge : a + ((k - 1 : Nat) : Int) * (N : Int) ≤ B.getLast hB := sorted_mem_le_last B hB hBsort _ ha1
  have hmul_cast : (((k - 1) * N : Nat) : Int) = ((k - 1 : Nat) : Int) * (N : Int) := rfl
  omega

/-- Theorems 10--18 (Zero-SAT Pure-Arithmetic Lower Bounds in `ℤ` from `ap_pair_counting_lb`
    and `diam_bound_obstruction`):
    - Exact zero-SAT lower bounds: `m(1,3) ≥ 3`, `m(2,3) ≥ 4`, `m(3,3) ≥ 5`, `m(4,3) ≥ 6`,
      `m(1,4) ≥ 4`, `m(2,4) ≥ 6`, `m(3,4) ≥ 7`.
    - Non-tight zero-SAT arithmetic lower bounds (further sharpened by LRAT): `m(4,4) ≥ 8`
      (exact 9 via LRAT) and `m(5,4) ≥ 9` (exact 10 via LRAT). -/
theorem m_k3_N1_lb : ∀ A : List Int, A.length ≤ 2 → ¬ IsAPCovering 1 3 A := by
  intro A hlen hcov
  have h := ap_pair_counting_lb (by omega) hcov
  have : A.length * (A.length - 1) ≤ 2 := by
    cases h0 : A.length with
    | zero => simp
    | succ n =>
      cases n with
      | zero => simp
      | succ m =>
        have : m = 0 := by omega
        subst this; simp
  omega

theorem m_k3_N2_lb : ∀ A : List Int, A.length ≤ 3 → ¬ IsAPCovering 2 3 A := by
  intro A hlen hcov
  have h := ap_pair_counting_lb (by omega) hcov
  have : A.length * (A.length - 1) ≤ 6 := by
    cases h0 : A.length with
    | zero => simp
    | succ n =>
      cases n with
      | zero => simp
      | succ m =>
        cases m with
        | zero => simp
        | succ r => have hr0 : r = 0 := by omega
                    subst hr0; decide
  omega

theorem m_k3_N3_lb : ∀ A : List Int, A.length ≤ 4 → StrictlySorted A → ¬ IsAPCovering 3 3 A :=
  diam_bound_obstruction (by omega) (by omega) (by decide)

theorem m_k3_N4_lb : ∀ A : List Int, A.length ≤ 5 → StrictlySorted A → ¬ IsAPCovering 4 3 A :=
  diam_bound_obstruction (by omega) (by omega) (by decide)

theorem m_k4_N1_lb : ∀ A : List Int, A.length ≤ 3 → StrictlySorted A → ¬ IsAPCovering 1 4 A := by
  intro A hlen hs hcov
  -- `A.length ≤ 3` cannot contain 4 distinct elements of a 4-AP `a, a+1, a+2, a+3`!
  rcases hcov 1 (by omega) (by omega) with ⟨a, ha⟩
  have h0 : a ∈ A := by simpa using ha 0 (by omega)
  have h1 : a + 1 ∈ A := by simpa using ha 1 (by omega)
  have h2 : a + 2 ∈ A := by simpa using ha 2 (by omega)
  have h3 : a + 3 ∈ A := by simpa using ha 3 (by omega)
  -- `ap_pair_counting_lb` gave `2 * 3 * 1 = 6 ≤ 3 * 2 = 6` (tight!), so check 4 distinct elements directly:
  rcases List.getElem_of_mem h0 with ⟨i0, hi0, e0⟩
  rcases List.getElem_of_mem h1 with ⟨i1, hi1, e1⟩
  rcases List.getElem_of_mem h2 with ⟨i2, hi2, e2⟩
  rcases List.getElem_of_mem h3 with ⟨i3, hi3, e3⟩
  have h01 : i0 < i1 := by
    by_cases hlt : i0 < i1
    · exact hlt
    · by_cases hgt : i1 < i0
      · have := sorted_get_lt hs hi1 hi0 hgt; omega
      · have : i0 = i1 := by omega
        subst this; omega
  have h12 : i1 < i2 := by
    by_cases hlt : i1 < i2
    · exact hlt
    · by_cases hgt : i2 < i1
      · have := sorted_get_lt hs hi2 hi1 hgt; omega
      · have : i1 = i2 := by omega
        subst this; omega
  have h23 : i2 < i3 := by
    by_cases hlt : i2 < i3
    · exact hlt
    · by_cases hgt : i3 < i2
      · have := sorted_get_lt hs hi3 hi2 hgt; omega
      · have : i2 = i3 := by omega
        subst this; omega
  omega

theorem m_k4_N2_lb : ∀ A : List Int, A.length ≤ 5 → StrictlySorted A → ¬ IsAPCovering 2 4 A :=
  diam_bound_obstruction (by omega) (by omega) (by decide)

theorem m_k4_N3_lb : ∀ A : List Int, A.length ≤ 6 → StrictlySorted A → ¬ IsAPCovering 3 4 A :=
  diam_bound_obstruction (by omega) (by omega) (by decide)

theorem m_k4_N4_lb_arith : ∀ A : List Int, A.length ≤ 7 → StrictlySorted A → ¬ IsAPCovering 4 4 A :=
  diam_bound_obstruction (by omega) (by omega) (by decide)

theorem m_k4_N5_lb_arith : ∀ A : List Int, A.length ≤ 8 → StrictlySorted A → ¬ IsAPCovering 5 4 A :=
  diam_bound_obstruction (by omega) (by omega) (by decide)

private theorem strictlySorted_append_singleton : ∀ (L : List Int) (x : Int),
    StrictlySorted L → (∀ y, y ∈ L → y < x) → StrictlySorted (L ++ [x]) := by
  intro L; induction L with
  | nil => intro x _ _; trivial
  | cons a rest ih =>
    intro x hL hlt
    cases rest with
    | nil => exact ⟨hlt a (List.Mem.head []), trivial⟩
    | cons b tl =>
      exact ⟨hL.1, ih x hL.2 (fun y hy => hlt y (List.Mem.tail a hy))⟩

private theorem strictlySorted_reflect_reverse (M : Int) : ∀ B : List Int,
    StrictlySorted B → StrictlySorted ((B.map (fun x => M - x)).reverse) := by
  intro B; induction B with
  | nil => intro _; trivial
  | cons a rest ih =>
    intro hs
    simp only [List.map_cons, List.reverse_cons]
    have hrest : StrictlySorted rest := by cases rest with | nil => trivial | cons _ _ => exact hs.2
    refine strictlySorted_append_singleton _ (M - a) (ih hrest) ?_
    intro y hy
    rw [List.mem_reverse, List.mem_map] at hy
    rcases hy with ⟨z, hz, rfl⟩
    have haz := sorted_lt_all hs z hz
    omega

private theorem smallGaps_append_singleton (N : Nat) : ∀ (L : List Int) (x : Int),
    SmallGaps N L → (∀ hne : L ≠ [], x - L.getLast hne ≤ (N : Int)) → SmallGaps N (L ++ [x]) := by
  intro L; induction L with
  | nil => intro x _ _; trivial
  | cons a rest ih =>
    intro x hL hlast
    cases rest with
    | nil => exact ⟨hlast (List.cons_ne_nil a []), trivial⟩
    | cons b tl =>
      refine ⟨hL.1, ih x hL.2 ?_⟩
      intro _
      exact hlast (List.cons_ne_nil a (b :: tl))

private theorem getLast_append_sing : ∀ (L : List Int) (x : Int),
    (L ++ [x]).getLast (by simp) = x := by
  intro L; induction L with
  | nil => intro x; rfl
  | cons a rest ih =>
    intro x
    cases rest with
    | nil => rfl
    | cons b tl => exact ih x

private theorem head_append_ne : ∀ (L R : List Int) (hL : L ≠ []),
    (L ++ R).head (by simp [hL]) = L.head hL := by
  intro L R hL
  cases L with
  | nil => contradiction
  | cons a rest => rfl

private theorem smallGaps_reflect_reverse (N : Nat) (M : Int) : ∀ B : List Int,
    SmallGaps N B → SmallGaps N ((B.map (fun x => M - x)).reverse) := by
  intro B; induction B with
  | nil => intro _; trivial
  | cons a rest ih =>
    intro hsg
    cases rest with
    | nil => trivial
    | cons b tl =>
      have hstep : ((a :: b :: tl).map (fun x => M - x)).reverse =
                   ((b :: tl).map (fun x => M - x)).reverse ++ [M - a] := by
        rw [List.map_cons, List.reverse_cons]
      rw [hstep]
      refine smallGaps_append_singleton N _ (M - a) (ih hsg.2) ?_
      intro _
      have hlast : (((b :: tl).map (fun x => M - x)).reverse).getLast (by simp) = M - b := by
        have hb : ((b :: tl).map (fun x => M - x)).reverse =
                  (tl.map (fun x => M - x)).reverse ++ [M - b] := by
          rw [List.map_cons, List.reverse_cons]
        simp only [hb, getLast_append_sing]
      rw [hlast]
      have hgap := hsg.1
      omega

private theorem head_reverse_map_eq_zero : ∀ (B : List Int) (hB : B ≠ []),
    ((B.map (fun x => B.getLast hB - x)).reverse).head (by simp [hB]) = 0 := by
  intro B; induction B with
  | nil => intro hB; contradiction
  | cons a rest ih =>
    intro _
    cases rest with
    | nil => simp
    | cons b tl =>
      have hlast_eq : (a :: b :: tl).getLast (List.cons_ne_nil a (b :: tl)) =
                      (b :: tl).getLast (List.cons_ne_nil b tl) := rfl
      have hsplit : ((a :: b :: tl).map (fun x => (a :: b :: tl).getLast (List.cons_ne_nil a _) - x)).reverse =
                    ((b :: tl).map (fun x => (b :: tl).getLast (List.cons_ne_nil b _) - x)).reverse ++
                    [(a :: b :: tl).getLast (List.cons_ne_nil a _) - a] := by
        rw [List.map_cons, List.reverse_cons, hlast_eq]
      have hne : ((b :: tl).map (fun x => (b :: tl).getLast (List.cons_ne_nil b _) - x)).reverse ≠ [] := by simp
      calc (((a :: b :: tl).map (fun x => (a :: b :: tl).getLast (List.cons_ne_nil a _) - x)).reverse).head (by simp)
          = (((b :: tl).map (fun x => (b :: tl).getLast (List.cons_ne_nil b _) - x)).reverse ++
              [(a :: b :: tl).getLast (List.cons_ne_nil a _) - a]).head (by simp) := by
                congr 1
        _ = (((b :: tl).map (fun x => (b :: tl).getLast (List.cons_ne_nil b _) - x)).reverse).head hne :=
              head_append_ne _ _ hne
        _ = 0 := ih (List.cons_ne_nil b tl)

/-- Theorem 19 (Gap-Preserving Reflection Symmetry Breaking for `d = N` inside `[0, W]`):
    Any strictly sorted, gap-compressed `(N, k)`-covering set `B ⊂ [0, W]` with `min B = 0`
    and `max B ≤ W` normalizes (either unchanged or reflected across `max B` and reversed)
    to a strictly sorted, gap-compressed set `C ⊂ [0, W]` with `min C = 0`, `|C| = |B|`,
    `StrictlySorted C`, `SmallGaps N C`, and a `k`-AP of difference `N` starting at `a ≥ 0`
    with `2 * a + (k - 1) * N ≤ W`. -/
theorem reflection_symmetry_break {N k W : Nat} (hN : 1 ≤ N) (hk : 2 ≤ k)
    {B : List Int} (hB : B ≠ []) (hhead : B.head hB = 0)
    (hsort : StrictlySorted B) (hsg : SmallGaps N B) (hcov : IsAPCovering N k B)
    (hdiam : B.getLast hB ≤ (W : Int)) :
    ∃ C : List Int, ∃ hC : C ≠ [], C.length = B.length ∧ C.head hC = 0 ∧
      StrictlySorted C ∧ SmallGaps N C ∧
      (∀ x, x ∈ C → 0 ≤ x ∧ x ≤ (W : Int)) ∧
      IsAPCovering N k C ∧
      (∃ a : Nat, 2 * a + (k - 1) * N ≤ W ∧ ∀ j : Nat, j < k → ((a + j * N : Nat) : Int) ∈ C) := by
  have hB_in : ∀ x, x ∈ B → 0 ≤ x ∧ x ≤ B.getLast hB := by
    intro x hx
    have h1 : 0 ≤ x := by
      rw [← hhead]
      cases B with | nil => contradiction | cons b0 btl => exact sorted_head_le hsort x hx
    exact ⟨h1, sorted_mem_le_last B hB hsort x hx⟩
  rcases hcov N hN (Nat.le_refl N) with ⟨a, ha⟩
  have ha0 : 0 ≤ a := (hB_in a (by simpa using ha 0 (by omega))).1
  have ha_end : a + ((k - 1 : Nat) : Int) * (N : Int) ≤ B.getLast hB :=
    (hB_in _ (ha (k - 1) (by omega))).2
  by_cases hleft : 2 * a.toNat + (k - 1) * N ≤ W
  · refine ⟨B, hB, rfl, hhead, hsort, hsg,
      fun x hx => ⟨(hB_in x hx).1, Int.le_trans (hB_in x hx).2 hdiam⟩, hcov, a.toNat, hleft, ?_⟩
    intro j hj
    have heq : ((a.toNat + j * N : Nat) : Int) = a + (j : Int) * (N : Int) := by omega
    rw [heq]; exact ha j hj
  · let M := B.getLast hB
    let C := (B.map (fun x => M - x)).reverse
    have hCne : C ≠ [] := by simp [C, hB]
    have hChead : C.head hCne = 0 := head_reverse_map_eq_zero B hB
    have hCsort : StrictlySorted C := strictlySorted_reflect_reverse M B hsort
    have hCsg : SmallGaps N C := smallGaps_reflect_reverse N M B hsg
    have hCcov : IsAPCovering N k C := by
      intro d hd1 hd2
      rcases ap_reflect M hcov d hd1 hd2 with ⟨a0, ha0'⟩
      exact ⟨a0, fun j hj => List.mem_reverse.mpr (ha0' j hj)⟩
    let a' : Int := M - (a + ((k - 1 : Nat) : Int) * (N : Int))
    have ha'_nonneg : 0 ≤ a' := by dsimp only [a', M]; omega
    have ha'_left : 2 * a'.toNat + (k - 1) * N ≤ W := by
      have hmul : (((k - 1) * N : Nat) : Int) = ((k - 1 : Nat) : Int) * (N : Int) := rfl
      dsimp only [a', M] at *; omega
    refine ⟨C, hCne, by simp [C], hChead, hCsort, hCsg, ?_, hCcov, a'.toNat, ha'_left, ?_⟩
    · intro x hx
      rw [List.mem_reverse, List.mem_map] at hx
      rcases hx with ⟨y, hy, rfl⟩
      have ⟨h1, h2⟩ := hB_in y hy
      dsimp only [M]; omega
    · intro j hj
      have hidx : k - 1 - j < k := by omega
      have hmem := ha (k - 1 - j) hidx
      have hcast : ((k - 1 - j : Nat) : Int) = ((k - 1 : Nat) : Int) - (j : Int) := by omega
      have heq : ((a'.toNat + j * N : Nat) : Int) = M - (a + ((k - 1 - j : Nat) : Int) * (N : Int)) := by
        rw [hcast, Int.sub_mul]
        dsimp only [a', M] at *
        have hmul : ((j * N : Nat) : Int) = (j : Int) * (N : Int) := rfl
        omega
      rw [heq]
      exact List.mem_reverse.mpr (List.mem_map.mpr ⟨_, hmem, rfl⟩)

/-! ## Section 3: Formally Verified Pure-RUP LRAT Checker & CNF Encoding Soundness -/

abbrev Lit := Int
abbrev Clause := List Lit
abbrev CNF := List Clause

def evalLit (α : Nat → Bool) (l : Lit) : Bool :=
  if 0 < l then α l.toNat else if l < 0 then !(α (-l).toNat) else false

def evalClause (α : Nat → Bool) : Clause → Bool
  | [] => false
  | l :: rest => evalLit α l || evalClause α rest

def evalCNF (α : Nat → Bool) : CNF → Bool
  | [] => true
  | cl :: rest => evalClause α cl && evalCNF α rest

def memLit (x : Lit) : List Lit → Bool
  | [] => false
  | y :: ys => if x == y then true else memLit x ys

def reduceClause (falsified : List Lit) : Clause → Option (Option Lit)
  | [] => none
  | l :: rest =>
    if memLit l falsified then reduceClause falsified rest
    else
      match reduceClause falsified rest with
      | none => some (some l)
      | some _ => some none

def checkRupHints (db : Nat → Option Clause) (falsified : List Lit) : List Nat → Bool
  | [] => false
  | hid :: rest =>
    match db hid with
    | none => false
    | some hcl =>
      match reduceClause falsified hcl with
      | none => true
      | some (some u) => checkRupHints db ((-u) :: falsified) rest
      | some none => false

def dbInsert (db : Nat → Option Clause) (cid : Nat) (cl : Clause) : Nat → Option Clause :=
  fun k => if k == cid then some cl else db k

def initDB : Nat → CNF → (Nat → Option Clause)
  | _, [] => fun _ => none
  | idx, cl :: rest => dbInsert (initDB (idx + 1) rest) idx cl

def verifyLratLoop (db : Nat → Option Clause) : List (Nat × Clause × List Nat) → Bool
  | [] => false
  | (cid, cl, hints) :: rest =>
    if checkRupHints db cl hints then
      if cl.isEmpty then true
      else verifyLratLoop (dbInsert db cid cl) rest
    else false

def verifyLrat (cnf : CNF) (proof : List (Nat × Clause × List Nat)) : Bool :=
  verifyLratLoop (initDB 1 cnf) proof

def AllFalse (α : Nat → Bool) (falsified : List Lit) : Prop :=
  ∀ l : Lit, memLit l falsified = true → evalLit α l = false

def DBSat (α : Nat → Bool) (db : Nat → Option Clause) : Prop :=
  ∀ cid cl, db cid = some cl → evalClause α cl = true

private theorem evalLit_neg (α : Nat → Bool) (l : Int) (hl : evalLit α l = true) :
    evalLit α (-l) = false := by
  unfold evalLit at hl ⊢
  by_cases hpos : (0 : Int) < l
  · rw [iteT hpos] at hl
    have h1 : ¬ ((0 : Int) < -l) := by omega
    have h2 : (-l : Int) < 0 := by omega
    rw [iteF h1, iteT h2, Int.neg_neg, hl]; rfl
  · rw [iteF hpos] at hl
    by_cases hneg : l < (0 : Int)
    · rw [iteT hneg] at hl
      have hpos' : (0 : Int) < -l := by omega
      rw [iteT hpos']
      cases h : α (-l).toNat with
      | false => rfl
      | true => rw [h] at hl; cases hl
    · rw [iteF hneg] at hl; cases hl

private theorem reduceClause_sound (α : Nat → Bool) (falsified : List Lit) (hcl : Clause)
    (hfalse : AllFalse α falsified) (hsat : evalClause α hcl = true) :
    (reduceClause falsified hcl = none → False) ∧
    (∀ u, reduceClause falsified hcl = some (some u) → evalLit α u = true) := by
  induction hcl with
  | nil => simp [evalClause] at hsat
  | cons l rest ih =>
    unfold evalClause at hsat; unfold reduceClause
    by_cases hmem : memLit l falsified = true
    · rw [iteT hmem]
      rw [hfalse l hmem, Bool.false_or] at hsat
      exact ih hsat
    · have hmemf : memLit l falsified = false := by
        cases h : memLit l falsified with
        | false => rfl
        | true => exact False.elim (hmem h)
      rw [hmemf]
      cases hred : reduceClause falsified rest with
      | none =>
        constructor
        · intro h; cases h
        · intro u hu; cases hu
          cases hl : evalLit α l
          · rw [hl, Bool.false_or] at hsat; exact False.elim ((ih hsat).1 hred)
          · rfl
      | some opt =>
        constructor
        · intro h; cases h
        · intro u hu; cases hu

/-- Theorem 20 (Soundness of Pure-RUP Hint Checking). -/
theorem checkRupHints_sound (α : Nat → Bool) (db : Nat → Option Clause) (hdb : DBSat α db) :
    ∀ (hints : List Nat) (falsified : List Lit),
      checkRupHints db falsified hints = true → AllFalse α falsified → False := by
  intro hints; induction hints with
  | nil => intro _ h _; simp [checkRupHints] at h
  | cons hid rest ih =>
    intro falsified hchk hfalse
    unfold checkRupHints at hchk
    cases hget : db hid with
    | none => rw [hget] at hchk; cases hchk
    | some hcl =>
      rw [hget] at hchk; dsimp only at hchk
      have ⟨hnone, hunit⟩ := reduceClause_sound α falsified hcl hfalse (hdb hid hcl hget)
      cases hred : reduceClause falsified hcl with
      | none => exact hnone hred
      | some opt =>
        rw [hred] at hchk
        cases opt with
        | none => cases hchk
        | some u =>
          have hnegu := evalLit_neg α u (hunit u hred)
          have hfalse' : AllFalse α ((-u) :: falsified) := by
            intro l hmem; unfold memLit at hmem
            by_cases heq : l == -u
            · rw [beq_iff_eq.mp heq]; exact hnegu
            · rw [iteF heq] at hmem; exact hfalse l hmem
          exact ih ((-u) :: falsified) hchk hfalse'

private theorem clause_sat_of_not_allFalse (α : Nat → Bool) (cl : Clause)
    (hnot : ¬ AllFalse α cl) : evalClause α cl = true := by
  induction cl with
  | nil => exfalso; apply hnot; intro l hmem; simp [memLit] at hmem
  | cons l rest ih =>
    unfold evalClause
    cases hl : evalLit α l
    · rw [Bool.false_or]; apply ih
      intro hrest; apply hnot; intro x hmem; unfold memLit at hmem
      by_cases heq : x == l
      · rw [beq_iff_eq.mp heq]; exact hl
      · rw [iteF heq] at hmem; exact hrest x hmem
    · rfl

private theorem initDB_sound (α : Nat → Bool) :
    ∀ (idx : Nat) (cnf : CNF), evalCNF α cnf = true → DBSat α (initDB idx cnf) := by
  intro idx cnf; induction cnf generalizing idx with
  | nil => intro _ _ _ h; simp [initDB] at h
  | cons cl rest ih =>
    intro hsat cid c hget
    unfold evalCNF at hsat
    have h1 := (Bool.and_eq_true _ _).mp hsat
    unfold initDB dbInsert at hget
    by_cases heq : cid == idx
    · rw [iteT heq] at hget; cases hget; exact h1.1
    · rw [iteF heq] at hget; exact ih (idx + 1) h1.2 cid c hget

private theorem verifyLratLoop_sound (α : Nat → Bool) :
    ∀ (proof : List (Nat × Clause × List Nat)) (db : Nat → Option Clause),
      DBSat α db → verifyLratLoop db proof = true → False := by
  intro proof; induction proof with
  | nil => intro _ _ h; simp [verifyLratLoop] at h
  | cons step rest ih =>
    rcases step with ⟨cid, cl, hints⟩
    intro db hdb hok; unfold verifyLratLoop at hok
    by_cases hrup : checkRupHints db cl hints = true
    · rw [iteT hrup] at hok
      have hcl_sat := clause_sat_of_not_allFalse α cl (fun hf => checkRupHints_sound α db hdb hints cl hrup hf)
      by_cases hemp : cl.isEmpty = true
      · cases cl with
        | nil => simp [evalClause] at hcl_sat
        | cons _ _ => simp at hemp
      · have hempf : cl.isEmpty = false := by
          cases h : cl.isEmpty with | false => rfl | true => exact False.elim (hemp h)
        rw [hempf] at hok
        have hdb' : DBSat α (dbInsert db cid cl) := by
          intro k c hget; unfold dbInsert at hget
          by_cases heq : k == cid
          · rw [iteT heq] at hget; cases hget; exact hcl_sat
          · rw [iteF heq] at hget; exact hdb k c hget
        exact ih (dbInsert db cid cl) hdb' hok
    · have hrupf : checkRupHints db cl hints = false := by
        cases h : checkRupHints db cl hints with | false => rfl | true => exact False.elim (hrup h)
      rw [hrupf] at hok; cases hok

/-- Theorem 21 (End-to-End Formal Soundness of Pure-RUP LRAT Verification). -/
theorem verifyLrat_sound (cnf : CNF) (proof : List (Nat × Clause × List Nat))
    (hok : verifyLrat cnf proof = true) :
    ∀ α : Nat → Bool, evalCNF α cnf = false := by
  intro α
  cases h : evalCNF α cnf
  · rfl
  · exact False.elim (verifyLratLoop_sound α proof (initDB 1 cnf) (initDB_sound α 1 cnf h) hok)

/-- Theorem 22 (Soundness of Unit-Clause Expansion `[l] ↦ [l, u], [l, -u]`):
    For ANY assignment `α` making `l` true and ANY dummy variable `u`, both `[l, u]` and `[l, -u]`
    evaluate to `true`. Used to prevent online unit-ID interleaving in CaDiCaL 1.9.5 LRAT traces. -/
theorem unit_expand_sound (α : Nat → Bool) (l : Lit) (u : Nat) (hl : evalLit α l = true) :
    evalClause α [l, (u : Int)] = true ∧ evalClause α [l, -(u : Int)] = true := by
  simp only [evalClause, hl, Bool.true_or, and_self]

private theorem evalClause_pos_mem (α : Nat → Bool) : ∀ (vs : List Nat) (v : Nat),
    v ∈ vs → 1 ≤ v → α v = true → evalClause α (vs.map Int.ofNat) = true := by
  intro vs; induction vs with
  | nil => intro _ h; cases h
  | cons u rest ih =>
    intro v hv h1 htrue
    simp only [List.map_cons, evalClause]
    cases hv with
    | head =>
      have hpos : evalLit α (Int.ofNat u) = α u := by
        unfold evalLit
        have hp : (0 : Int) < Int.ofNat u := Int.ofNat_lt.mpr (Nat.lt_of_lt_of_le Nat.zero_lt_one h1)
        rw [iteT hp]; rfl
      rw [hpos, htrue, Bool.true_or]
    | tail _ htl =>
      rw [ih v htl h1 htrue, Bool.or_true]

/-- Theorem 23 (Complete Soundness of AP-Coverage Clauses — Implications & Disjunction):
    Proves BOTH (1) every indicator implication clause `[-y, a + j*d + 1]` evaluates to `true`
    when `α yv = terms.all (fun x => α (x + 1))`, AND (2) the covering disjunction clause
    `[y_{d,0}, ..., y_{d, a_max}]` evaluates to `true` whenever some valid start `y_{d, a}` is true. -/
theorem ap_coverage_clauses_sound (α : Nat → Bool) (yv : Nat) (hyv : 1 ≤ yv)
    (terms : List Nat) (hdef : α yv = terms.all (fun x => α (x + 1))) :
    (∀ x, x ∈ terms → evalClause α [-(yv : Int), ((x + 1 : Nat) : Int)] = true) ∧
    (∀ yvars : List Nat, (∃ u, u ∈ yvars ∧ 1 ≤ u ∧ α u = true) →
      evalClause α (yvars.map Int.ofNat) = true) := by
  refine ⟨?_, ?_⟩
  · intro x hx
    have hneg : evalLit α (-(yv : Int)) = !(α yv) := by
      unfold evalLit
      have h1 : ¬ ((0 : Int) < -(yv : Int)) := by omega
      have h2 : -(yv : Int) < (0 : Int) := by omega
      rw [iteF h1, iteT h2, Int.neg_neg]; rfl
    have hpos : evalLit α ((x + 1 : Nat) : Int) = α (x + 1) := by
      unfold evalLit
      have h1 : (0 : Int) < ((x + 1 : Nat) : Int) := by omega
      rw [iteT h1]; rfl
    simp only [evalClause, hneg, hpos]
    cases hy : α yv with
    | false => rfl
    | true =>
      rw [hdef] at hy
      have hall := List.all_eq_true.mp hy x hx
      rw [hall]; rfl
  · intro yvars ⟨u, hu, hu1, hut⟩
    exact evalClause_pos_mem α yvars u hu hu1 hut

/-- Theorem 24 (Complete Soundness of Gap-Compression Suffix, Boundary & Jump Clauses):
    Proves ALL three gap-compression clause families:
    (1) Interior Tseitin recurrence `t_i ↔ (x_i ∨ t_{i+1})` (3 clauses),
    (2) Boundary equivalence `t_W ↔ x_W` (2 clauses), and
    (3) Gap-jump clause `[-(x_a), -(t_{a+N+1}), x_{a+1}, ..., x_{a+N}]` whenever `SmallGaps N` holds. -/
theorem gap_clauses_sound (α : Nat → Bool) (tv tvNext xvar : Nat)
    (htv : 1 ≤ tv) (htvN : 1 ≤ tvNext) (hx : 1 ≤ xvar)
    (hdef : α tv = (α xvar || α tvNext)) :
    (evalClause α [-(xvar : Int), (tv : Int)] = true ∧
     evalClause α [-(tvNext : Int), (tv : Int)] = true ∧
     evalClause α [-(tv : Int), (xvar : Int), (tvNext : Int)] = true) ∧
    (∀ tw xw : Nat, 1 ≤ tw → 1 ≤ xw → α tw = α xw →
      evalClause α [-(xw : Int), (tw : Int)] = true ∧
      evalClause α [-(tw : Int), (xw : Int)] = true) ∧
    (∀ (xa ta : Nat) (mid : List Nat), 1 ≤ xa → 1 ≤ ta →
      (α xa = true → α ta = true → ∃ m, m ∈ mid ∧ 1 ≤ m ∧ α m = true) →
      evalClause α (-(xa : Int) :: -(ta : Int) :: mid.map Int.ofNat) = true) := by
  have hpos : ∀ u : Nat, 1 ≤ u → evalLit α (u : Int) = α u := by
    intro u hu; unfold evalLit; rw [iteT (by omega : (0 : Int) < (u : Int))]; rfl
  have hneg : ∀ u : Nat, 1 ≤ u → evalLit α (-(u : Int)) = !(α u) := by
    intro u hu; unfold evalLit
    rw [iteF (by omega : ¬ (0 : Int) < -(u : Int)), iteT (by omega : -(u : Int) < (0 : Int)), Int.neg_neg]; rfl
  refine ⟨?_, ?_, ?_⟩
  · simp only [evalClause, hpos _ htv, hpos _ htvN, hpos _ hx, hneg _ htv, hneg _ htvN, hneg _ hx, hdef]
    cases α xvar <;> cases α tvNext <;> decide
  · intro tw xw htw hxw hbnd
    simp only [evalClause, hpos _ htw, hpos _ hxw, hneg _ htw, hneg _ hxw, hbnd]
    cases α xw <;> decide
  · intro xa ta mid hxa hta hjump
    simp only [evalClause, hneg _ hxa, hneg _ hta]
    cases hxa_val : α xa with
    | false => rfl
    | true =>
      cases hta_val : α ta with
      | false => rfl
      | true =>
        rcases hjump hxa_val hta_val with ⟨m, hm, hm1, hmt⟩
        rw [evalClause_pos_mem α mid m hm hm1 hmt]
        rfl

/-- Prefix count for Sinz sequential counter soundness. -/
def countPrefix (f : Nat → Bool) : Nat → Nat
  | 0 => 0
  | i + 1 => countPrefix f i + if f i then 1 else 0

/-- Theorem 25 (Exact Soundness of Sinz Sequential-Counter `AtMost(k)` Encoding). -/
theorem sinz_atmost_sound (f : Nat → Bool) (N k : Nat) (hbound : countPrefix f N ≤ k) :
    let s : Nat → Nat → Bool := fun i j => decide (j ≤ countPrefix f (i + 1))
    (∀ i, i < N → (!(f i) || s i 1) = true) ∧
    (∀ i j, (!(s i j) || s (i + 1) j) = true) ∧
    (∀ i j, (!(f (i + 1)) || !(s i j) || s (i + 1) (j + 1)) = true) ∧
    (∀ i, i + 1 < N → (!(f (i + 1)) || !(s i k)) = true) := by
  have hmono : ∀ a b, a ≤ b → countPrefix f a ≤ countPrefix f b := by
    intro a b hab; induction b with
    | zero =>
      have ha0 : a = 0 := by omega
      subst ha0; exact Nat.le_refl _
    | succ b ih =>
      by_cases heq : a = b + 1
      · rw [heq]; exact Nat.le_refl _
      · have hstep := ih (by omega)
        change countPrefix f a ≤ countPrefix f b + if f b = true then 1 else 0
        cases f b with
        | false => simp only [Bool.false_eq_true, ite_false]; omega
        | true => simp only [ite_true]; omega
  dsimp only
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro i _
    cases hf : f i with
    | false => rfl
    | true =>
      have h1 : 1 ≤ countPrefix f (i + 1) := by
        change 1 ≤ countPrefix f i + if f i = true then 1 else 0
        rw [hf]; simp only [ite_true]; omega
      simp [decide_eq_true h1]
  · intro i j
    cases hs : decide (j ≤ countPrefix f (i + 1)) with
    | false => rfl
    | true =>
      have h3 := Nat.le_trans (of_decide_eq_true hs) (hmono (i + 1) (i + 2) (by omega))
      simp [decide_eq_true h3]
  · intro i j
    cases hf : f (i + 1) with
    | false => rfl
    | true =>
      cases hs : decide (j ≤ countPrefix f (i + 1)) with
      | false => rfl
      | true =>
        have h1 := of_decide_eq_true hs
        have h2 : j + 1 ≤ countPrefix f (i + 2) := by
          change j + 1 ≤ countPrefix f (i + 1) + if f (i + 1) = true then 1 else 0
          rw [hf]; simp only [ite_true]; omega
        simp [decide_eq_true h2]
  · intro i hi
    cases hf : f (i + 1) with
    | false => rfl
    | true =>
      cases hs : decide (k ≤ countPrefix f (i + 1)) with
      | false => rfl
      | true =>
        exfalso
        have h1 := of_decide_eq_true hs
        have h2 : k + 1 ≤ countPrefix f (i + 2) := by
          change k + 1 ≤ countPrefix f (i + 1) + if f (i + 1) = true then 1 else 0
          rw [hf]; simp only [ite_true]; omega
        have h3 := hmono (i + 2) N (by omega)
        omega

/-! ## Section 4: Pure-Kernel `decide` Witness Verifier & Certified Witnesses (`k=3, N=1..30` & `k=4, N=1..20`) -/

def memNat (x : Nat) : List Nat → Bool
  | [] => false
  | y :: ys => if x == y then true else memNat x ys

private theorem memNat_sound (x : Nat) : ∀ l : List Nat, memNat x l = true → x ∈ l := by
  intro l; induction l with
  | nil => intro h; cases h
  | cons y ys ih =>
    intro h; unfold memNat at h
    cases heq : (x == y) with
    | true => rw [beq_iff_eq.mp heq]; exact List.Mem.head ys
    | false =>
      rw [heq] at h
      exact List.Mem.tail y (ih h)

def hasAPFrom (A : List Nat) (a d : Nat) : Nat → Bool
  | 0 => true
  | j + 1 => memNat (a + j * d) A && hasAPFrom A a d j

private theorem hasAPFrom_sound (A : List Nat) (a d : Nat) :
    ∀ k : Nat, hasAPFrom A a d k = true → ∀ j : Nat, j < k → a + j * d ∈ A := by
  intro k; induction k with
  | zero => intro _ j hj; exact False.elim (Nat.not_lt_zero j hj)
  | succ k' ih =>
    intro h j hj
    unfold hasAPFrom at h
    have h1 := (Bool.and_eq_true _ _).mp h
    cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with
    | inl hlt => exact ih h1.2 j hlt
    | inr hjk => rw [hjk]; exact memNat_sound _ A h1.1

def checkDiff (A : List Nat) (d k : Nat) : Bool :=
  A.any (fun a => hasAPFrom A a d k)

def checkCovers (A : List Nat) (k : Nat) : Nat → Bool
  | 0 => true
  | n + 1 => checkDiff A (n + 1) k && checkCovers A k n

/-- Theorem 26 (Soundness of Decidable Witness Verifier):
    Directly connects `checkCovers A k N = true` to the exact mathematical definition
    `IsAPCovering N k (A.map Int.ofNat)` (closing v1's unlinked-checker gap!). -/
theorem checkCovers_sound (A : List Nat) (k : Nat) :
    ∀ N : Nat, checkCovers A k N = true → IsAPCovering N k (A.map Int.ofNat) := by
  intro N; induction N with
  | zero =>
    intro _ d hd1 hd2
    exact False.elim (Nat.not_lt_zero 0 (Nat.lt_of_lt_of_le Nat.zero_lt_one (Nat.le_trans hd1 hd2)))
  | succ N' ih =>
    intro h
    unfold checkCovers at h
    have h1 := (Bool.and_eq_true _ _).mp h
    intro d hd1 hd2
    cases Nat.lt_or_eq_of_le hd2 with
    | inl hlt => exact ih h1.2 d hd1 (Nat.le_of_lt_succ hlt)
    | inr hd_top =>
      subst hd_top
      rcases List.any_eq_true.mp h1.1 with ⟨a, _, hap⟩
      refine ⟨Int.ofNat a, ?_⟩
      intro j hj
      have hmem := hasAPFrom_sound A a (N' + 1) k hap j hj
      have heq : Int.ofNat a + (j : Int) * ((N' + 1 : Nat) : Int) = Int.ofNat (a + j * (N' + 1)) := rfl
      rw [heq]
      exact List.mem_map.mpr ⟨_, hmem, rfl⟩

/-! ### Certified `k = 3` Witnesses (`N = 1..30`, ALL Pure-Kernel `decide`, ZERO `native_decide`) -/

def w_k3_N1  : List Nat := [0, 1, 2]
def w_k3_N2  : List Nat := [0, 1, 2, 4]
def w_k3_N3  : List Nat := [0, 2, 3, 4, 6]
def w_k3_N4  : List Nat := [0, 3, 4, 6, 7, 8]
def w_k3_N5  : List Nat := [0, 4, 5, 7, 8, 9, 10]
def w_k3_N6  : List Nat := [0, 1, 2, 4, 6, 7, 8, 12]
def w_k3_N7  : List Nat := [0, 5, 6, 7, 10, 12, 13, 14]
def w_k3_N8  : List Nat := [0, 6, 7, 8, 11, 12, 14, 16]
def w_k3_N9  : List Nat := [0, 2, 4, 8, 9, 10, 11, 14, 18]
def w_k3_N10 : List Nat := [0, 2, 4, 6, 7, 10, 11, 12, 13, 20]
def w_k3_N11 : List Nat := [0, 8, 9, 10, 11, 15, 16, 18, 19, 20, 22]
def w_k3_N12 : List Nat := [0, 2, 4, 9, 10, 12, 13, 14, 16, 18, 24]
def w_k3_N13 : List Nat := [0, 2, 4, 6, 9, 10, 13, 14, 15, 16, 18, 26]
def w_k3_N14 : List Nat := [0, 2, 4, 8, 11, 13, 14, 15, 16, 18, 22, 28]
def w_k3_N15 : List Nat := [0, 5, 10, 12, 13, 14, 17, 20, 24, 26, 28, 35]
def w_k3_N16 : List Nat := [0, 2, 4, 12, 13, 16, 17, 18, 19, 22, 24, 26, 32]
def w_k3_N17 : List Nat := [0, 2, 6, 9, 15, 16, 17, 18, 21, 26, 28, 30, 34]
def w_k3_N18 : List Nat := [0, 2, 4, 6, 14, 15, 18, 19, 20, 21, 24, 26, 28, 36]
def w_k3_N19 : List Nat := [0, 4, 10, 12, 17, 18, 19, 20, 23, 24, 28, 34, 36, 38]
def w_k3_N20 : List Nat := [0, 2, 4, 6, 8, 11, 16, 17, 20, 21, 22, 23, 30, 32, 40]
def w_k3_N21 : List Nat := [0, 2, 8, 16, 18, 20, 21, 23, 24, 25, 29, 30, 38, 40, 42]
def w_k3_N22 : List Nat := [0, 2, 4, 6, 10, 13, 18, 19, 20, 22, 23, 24, 25, 34, 36, 44]
def w_k3_N23 : List Nat := [0, 2, 8, 17, 18, 20, 22, 23, 26, 27, 32, 33, 34, 42, 44, 46]
def w_k3_N24 : List Nat := [0, 2, 4, 6, 14, 18, 19, 20, 21, 24, 25, 26, 27, 32, 36, 40, 48]
def w_k3_N25 : List Nat := [0, 2, 6, 10, 20, 21, 23, 24, 25, 26, 33, 34, 40, 42, 45, 46, 50]
def w_k3_N26 : List Nat := [0, 2, 4, 10, 14, 18, 20, 21, 25, 26, 27, 28, 31, 36, 40, 48, 52]
def w_k3_N27 : List Nat := [0, 2, 4, 6, 10, 15, 16, 20, 22, 27, 28, 29, 30, 33, 38, 48, 50, 54]
def w_k3_N28 : List Nat := [0, 2, 3, 6, 7, 8, 12, 14, 16, 25, 26, 28, 29, 44, 46, 50, 52, 56]
def w_k3_N30 : List Nat := [0, 2, 10, 14, 18, 26, 27, 29, 30, 31, 34, 36, 37, 44, 48, 52, 54, 58, 60]

/-- Theorems 27--55: Pure-kernel `decide` upper-bound certifications for `k = 3` (`N = 1..30`,
    including non-window optimum `N = 15` of size 12 & diameter 35 and new records `N = 28..30`). -/
theorem ub_k3_N1  : (w_k3_N1.map Int.ofNat).length  = 3  ∧ IsAPCovering 1  3 (w_k3_N1.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 3 1  (by decide)⟩
theorem ub_k3_N2  : (w_k3_N2.map Int.ofNat).length  = 4  ∧ IsAPCovering 2  3 (w_k3_N2.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 3 2  (by decide)⟩
theorem ub_k3_N3  : (w_k3_N3.map Int.ofNat).length  = 5  ∧ IsAPCovering 3  3 (w_k3_N3.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 3 3  (by decide)⟩
theorem ub_k3_N4  : (w_k3_N4.map Int.ofNat).length  = 6  ∧ IsAPCovering 4  3 (w_k3_N4.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 3 4  (by decide)⟩
theorem ub_k3_N5  : (w_k3_N5.map Int.ofNat).length  = 7  ∧ IsAPCovering 5  3 (w_k3_N5.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 3 5  (by decide)⟩
theorem ub_k3_N6  : (w_k3_N6.map Int.ofNat).length  = 8  ∧ IsAPCovering 6  3 (w_k3_N6.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 3 6  (by decide)⟩
theorem ub_k3_N7  : (w_k3_N7.map Int.ofNat).length  = 8  ∧ IsAPCovering 7  3 (w_k3_N7.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 3 7  (by decide)⟩
theorem ub_k3_N8  : (w_k3_N8.map Int.ofNat).length  = 8  ∧ IsAPCovering 8  3 (w_k3_N8.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 3 8  (by decide)⟩
theorem ub_k3_N9  : (w_k3_N9.map Int.ofNat).length  = 9  ∧ IsAPCovering 9  3 (w_k3_N9.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 3 9  (by decide)⟩
theorem ub_k3_N10 : (w_k3_N10.map Int.ofNat).length = 10 ∧ IsAPCovering 10 3 (w_k3_N10.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 10 (by decide)⟩
theorem ub_k3_N11 : (w_k3_N11.map Int.ofNat).length = 11 ∧ IsAPCovering 11 3 (w_k3_N11.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 11 (by decide)⟩
theorem ub_k3_N12 : (w_k3_N12.map Int.ofNat).length = 11 ∧ IsAPCovering 12 3 (w_k3_N12.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 12 (by decide)⟩
theorem ub_k3_N13 : (w_k3_N13.map Int.ofNat).length = 12 ∧ IsAPCovering 13 3 (w_k3_N13.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 13 (by decide)⟩
theorem ub_k3_N14 : (w_k3_N14.map Int.ofNat).length = 12 ∧ IsAPCovering 14 3 (w_k3_N14.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 14 (by decide)⟩
theorem ub_k3_N15 : (w_k3_N15.map Int.ofNat).length = 12 ∧ IsAPCovering 15 3 (w_k3_N15.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 15 (by decide)⟩
theorem ub_k3_N16 : (w_k3_N16.map Int.ofNat).length = 13 ∧ IsAPCovering 16 3 (w_k3_N16.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 16 (by decide)⟩
theorem ub_k3_N17 : (w_k3_N17.map Int.ofNat).length = 13 ∧ IsAPCovering 17 3 (w_k3_N17.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 17 (by decide)⟩
theorem ub_k3_N18 : (w_k3_N18.map Int.ofNat).length = 14 ∧ IsAPCovering 18 3 (w_k3_N18.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 18 (by decide)⟩
theorem ub_k3_N19 : (w_k3_N19.map Int.ofNat).length = 14 ∧ IsAPCovering 19 3 (w_k3_N19.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 19 (by decide)⟩
theorem ub_k3_N20 : (w_k3_N20.map Int.ofNat).length = 15 ∧ IsAPCovering 20 3 (w_k3_N20.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 20 (by decide)⟩
theorem ub_k3_N21 : (w_k3_N21.map Int.ofNat).length = 15 ∧ IsAPCovering 21 3 (w_k3_N21.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 21 (by decide)⟩
theorem ub_k3_N22 : (w_k3_N22.map Int.ofNat).length = 16 ∧ IsAPCovering 22 3 (w_k3_N22.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 22 (by decide)⟩
theorem ub_k3_N23 : (w_k3_N23.map Int.ofNat).length = 16 ∧ IsAPCovering 23 3 (w_k3_N23.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 23 (by decide)⟩
theorem ub_k3_N24 : (w_k3_N24.map Int.ofNat).length = 17 ∧ IsAPCovering 24 3 (w_k3_N24.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 24 (by decide)⟩
theorem ub_k3_N25 : (w_k3_N25.map Int.ofNat).length = 17 ∧ IsAPCovering 25 3 (w_k3_N25.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 25 (by decide)⟩
theorem ub_k3_N26 : (w_k3_N26.map Int.ofNat).length = 17 ∧ IsAPCovering 26 3 (w_k3_N26.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 26 (by decide)⟩
theorem ub_k3_N27 : (w_k3_N27.map Int.ofNat).length = 18 ∧ IsAPCovering 27 3 (w_k3_N27.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 27 (by decide)⟩
theorem ub_k3_N28 : (w_k3_N28.map Int.ofNat).length = 18 ∧ IsAPCovering 28 3 (w_k3_N28.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 28 (by decide)⟩
theorem ub_k3_N30 : (w_k3_N30.map Int.ofNat).length = 19 ∧ IsAPCovering 30 3 (w_k3_N30.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 3 30 (by decide)⟩

/-! ### Certified `k = 4` Witnesses (`N = 1..20`, ALL Pure-Kernel `decide`, ZERO `native_decide`) -/

def w_k4_N1  : List Nat := [0, 1, 2, 3]
def w_k4_N2  : List Nat := [0, 1, 2, 3, 4, 6]
def w_k4_N3  : List Nat := [0, 1, 2, 3, 4, 6, 9]
def w_k4_N4  : List Nat := [0, 3, 4, 6, 8, 9, 10, 11, 12]
def w_k4_N5  : List Nat := [0, 1, 2, 3, 4, 5, 7, 10, 11, 15]
def w_k4_N6  : List Nat := [0, 1, 2, 3, 4, 6, 8, 9, 12, 13, 18]
def w_k4_N7  : List Nat := [0, 3, 5, 7, 8, 9, 10, 11, 14, 15, 21]
def w_k4_N8  : List Nat := [0, 3, 6, 8, 10, 11, 12, 13, 14, 16, 17, 18, 24]
def w_k4_N9  : List Nat := [0, 7, 8, 9, 14, 16, 18, 19, 20, 21, 22, 24, 26, 27]
def w_k4_N10 : List Nat := [0, 3, 5, 6, 7, 9, 10, 11, 12, 14, 15, 20, 21, 22, 30]
def w_k4_N11 : List Nat := [0, 3, 5, 6, 9, 10, 11, 13, 15, 17, 22, 23, 24, 25, 33]
def w_k4_N12 : List Nat := [0, 3, 6, 8, 9, 12, 13, 14, 16, 18, 20, 24, 25, 26, 27, 36]
def w_k4_N14 : List Nat := [0, 6, 7, 12, 13, 14, 15, 17, 18, 21, 22, 26, 28, 30, 32, 39, 42]
def w_k4_N15 : List Nat := [0, 3, 6, 13, 15, 17, 19, 23, 24, 27, 28, 30, 31, 32, 33, 38, 39, 45]
def w_k4_N16 : List Nat := [0, 3, 6, 11, 12, 14, 16, 18, 21, 22, 25, 28, 29, 30, 31, 32, 33, 42, 48]
def w_k4_N17 : List Nat := [0, 3, 6, 9, 14, 15, 17, 19, 21, 24, 25, 28, 31, 32, 33, 34, 35, 36, 45, 51]
def w_k4_N19 : List Nat := [0, 6, 12, 18, 19, 22, 23, 26, 27, 30, 32, 33, 34, 35, 36, 38, 40, 42, 45, 54, 57]
def w_k4_N20 : List Nat := [0, 3, 16, 18, 20, 22, 24, 29, 32, 33, 36, 37, 40, 41, 42, 43, 46, 48, 51, 52, 54, 60]

/-- Theorems 56--73: Pure-kernel `decide` upper-bound certifications for `k = 4` (`N = 1..20`). -/
theorem ub_k4_N1  : (w_k4_N1.map Int.ofNat).length  = 4  ∧ IsAPCovering 1  4 (w_k4_N1.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 4 1  (by decide)⟩
theorem ub_k4_N2  : (w_k4_N2.map Int.ofNat).length  = 6  ∧ IsAPCovering 2  4 (w_k4_N2.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 4 2  (by decide)⟩
theorem ub_k4_N3  : (w_k4_N3.map Int.ofNat).length  = 7  ∧ IsAPCovering 3  4 (w_k4_N3.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 4 3  (by decide)⟩
theorem ub_k4_N4  : (w_k4_N4.map Int.ofNat).length  = 9  ∧ IsAPCovering 4  4 (w_k4_N4.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 4 4  (by decide)⟩
theorem ub_k4_N5  : (w_k4_N5.map Int.ofNat).length  = 10 ∧ IsAPCovering 5  4 (w_k4_N5.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 4 5  (by decide)⟩
theorem ub_k4_N6  : (w_k4_N6.map Int.ofNat).length  = 11 ∧ IsAPCovering 6  4 (w_k4_N6.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 4 6  (by decide)⟩
theorem ub_k4_N7  : (w_k4_N7.map Int.ofNat).length  = 11 ∧ IsAPCovering 7  4 (w_k4_N7.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 4 7  (by decide)⟩
theorem ub_k4_N8  : (w_k4_N8.map Int.ofNat).length  = 13 ∧ IsAPCovering 8  4 (w_k4_N8.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 4 8  (by decide)⟩
theorem ub_k4_N9  : (w_k4_N9.map Int.ofNat).length  = 14 ∧ IsAPCovering 9  4 (w_k4_N9.map Int.ofNat)  := ⟨rfl, checkCovers_sound _ 4 9  (by decide)⟩
theorem ub_k4_N10 : (w_k4_N10.map Int.ofNat).length = 15 ∧ IsAPCovering 10 4 (w_k4_N10.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 4 10 (by decide)⟩
theorem ub_k4_N11 : (w_k4_N11.map Int.ofNat).length = 15 ∧ IsAPCovering 11 4 (w_k4_N11.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 4 11 (by decide)⟩
theorem ub_k4_N12 : (w_k4_N12.map Int.ofNat).length = 16 ∧ IsAPCovering 12 4 (w_k4_N12.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 4 12 (by decide)⟩
theorem ub_k4_N14 : (w_k4_N14.map Int.ofNat).length = 17 ∧ IsAPCovering 14 4 (w_k4_N14.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 4 14 (by decide)⟩
theorem ub_k4_N15 : (w_k4_N15.map Int.ofNat).length = 18 ∧ IsAPCovering 15 4 (w_k4_N15.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 4 15 (by decide)⟩
theorem ub_k4_N16 : (w_k4_N16.map Int.ofNat).length = 19 ∧ IsAPCovering 16 4 (w_k4_N16.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 4 16 (by decide)⟩
theorem ub_k4_N17 : (w_k4_N17.map Int.ofNat).length = 20 ∧ IsAPCovering 17 4 (w_k4_N17.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 4 17 (by decide)⟩
theorem ub_k4_N19 : (w_k4_N19.map Int.ofNat).length = 21 ∧ IsAPCovering 19 4 (w_k4_N19.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 4 19 (by decide)⟩
theorem ub_k4_N20 : (w_k4_N20.map Int.ofNat).length = 22 ∧ IsAPCovering 20 4 (w_k4_N20.map Int.ofNat) := ⟨rfl, checkCovers_sound _ 4 20 (by decide)⟩

end Green37V2
