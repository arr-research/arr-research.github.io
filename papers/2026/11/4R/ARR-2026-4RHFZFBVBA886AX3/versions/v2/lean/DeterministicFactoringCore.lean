/-
  DeterministicFactoringCore.lean — Standalone Zero-Import Lean 4.36.0 Formalization for
  ARR-2026-4RHFZFBVBA886AX3 v2:
  Square-Root-of-Unity GCD Divisor Extraction, Conditional CRT Square-Root Factor Recovery,
  Quadratic Residue / QNR Multiplicativity & Euler QNR Direction (Given FLT), Arbitrary-Dimension
  2^k Walsh-Hadamard Involution & Parseval Identity, and SL_2(Z) Generator (S, T_m)
  Quadratic-Form Discriminant Invariance & Reduced-Form Bound 3a^2 <= |Delta|.

  Compiles standalone with `lean -DwarningAsError=true` (0 imports, 0 sorry, 0 custom axioms).
-/

namespace DeterministicFactoringCore

/-! ## Section 1: Square-Root-of-Unity GCD Divisor Extraction & Conditional CRT Recovery -/

/-- Helper: if N divides a*b, then N divides gcd(a, N) * gcd(b, N). -/
theorem dvd_gcd_mul_gcd (N a b : Nat) (hN : N ∣ a * b) :
    N ∣ Nat.gcd a N * Nat.gcd b N := by
  have hd1 : N ∣ a * b := hN
  have hd2 : N ∣ a * N := Nat.dvd_mul_left N a
  have hd3 : N ∣ N * b := Nat.dvd_mul_right N b
  have hd4 : N ∣ N * N := Nat.dvd_mul_right N N
  have hga : Nat.gcd a N * b = Nat.gcd (a * b) (N * b) := (Nat.gcd_mul_right a b N).symm
  have hgn : Nat.gcd a N * N = Nat.gcd (a * N) (N * N) := (Nat.gcd_mul_right a N N).symm
  have hprod : Nat.gcd a N * Nat.gcd b N = Nat.gcd (Nat.gcd a N * b) (Nat.gcd a N * N) :=
    (Nat.gcd_mul_left (Nat.gcd a N) b N).symm
  rw [hprod, hga, hgn]
  exact Nat.dvd_gcd (Nat.dvd_gcd hd1 hd3) (Nat.dvd_gcd hd2 hd4)

/-- Theorem 1 (Square-Root-of-Unity GCD Divisor Extraction):
    For EVERY integer N >= 2 and EVERY x:
    if N | (x - 1) * (x + 1) (equivalently x^2 === 1 mod N) while N does NOT divide (x - 1)
    and N does NOT divide (x + 1), then BOTH g_- = gcd(x - 1, N) and g_+ = gcd(x + 1, N)
    are strict nontrivial divisors of N:
      1 < g_- < N,  1 < g_+ < N,  g_- | N,  g_+ | N,  and  N | g_- * g_+! -/
theorem miller_order_splitting_exact (N x : Nat) (_hN : 2 ≤ N)
    (hdvd : N ∣ (x - 1) * (x + 1))
    (hnd1 : ¬ (N ∣ x - 1)) (hnd2 : ¬ (N ∣ x + 1)) :
    let gm := Nat.gcd (x - 1) N
    let gp := Nat.gcd (x + 1) N
    1 < gm ∧ gm < N ∧ gm ∣ N ∧
    1 < gp ∧ gp < N ∧ gp ∣ N ∧
    N ∣ gm * gp := by
  dsimp only
  have hm_dvd : Nat.gcd (x - 1) N ∣ N := Nat.gcd_dvd_right (x - 1) N
  have hp_dvd : Nat.gcd (x + 1) N ∣ N := Nat.gcd_dvd_right (x + 1) N
  have hprod_dvd : N ∣ Nat.gcd (x - 1) N * Nat.gcd (x + 1) N := dvd_gcd_mul_gcd N (x - 1) (x + 1) hdvd
  have hm_le : Nat.gcd (x - 1) N ≤ N := Nat.le_of_dvd (by omega) hm_dvd
  have hp_le : Nat.gcd (x + 1) N ≤ N := Nat.le_of_dvd (by omega) hp_dvd
  have hm_ne_N : Nat.gcd (x - 1) N ≠ N := by
    intro heq
    have : N ∣ x - 1 := heq ▸ Nat.gcd_dvd_left (x - 1) N
    exact hnd1 this
  have hp_ne_N : Nat.gcd (x + 1) N ≠ N := by
    intro heq
    have : N ∣ x + 1 := heq ▸ Nat.gcd_dvd_left (x + 1) N
    exact hnd2 this
  have hm_lt : Nat.gcd (x - 1) N < N := by omega
  have hp_lt : Nat.gcd (x + 1) N < N := by omega
  have hm_gt1 : 1 < Nat.gcd (x - 1) N := by
    by_cases hle1 : Nat.gcd (x - 1) N ≤ 1
    · have h0 : Nat.gcd (x - 1) N ≠ 0 := by
        intro hz
        have := Nat.eq_zero_of_gcd_eq_zero_right hz
        omega
      have h1 : Nat.gcd (x - 1) N = 1 := by omega
      rw [h1, Nat.one_mul] at hprod_dvd
      have := Nat.le_of_dvd (by
        have : Nat.gcd (x + 1) N ≠ 0 := by
          intro hz; have := Nat.eq_zero_of_gcd_eq_zero_right hz; omega
        omega) hprod_dvd
      omega
    · omega
  have hp_gt1 : 1 < Nat.gcd (x + 1) N := by
    by_cases hle1 : Nat.gcd (x + 1) N ≤ 1
    · have h0 : Nat.gcd (x + 1) N ≠ 0 := by
        intro hz; have := Nat.eq_zero_of_gcd_eq_zero_right hz; omega
      have h1 : Nat.gcd (x + 1) N = 1 := by omega
      rw [h1, Nat.mul_one] at hprod_dvd
      have := Nat.le_of_dvd (by omega) hprod_dvd
      omega
    · omega
  exact ⟨hm_gt1, hm_lt, hm_dvd, hp_gt1, hp_lt, hp_dvd, hprod_dvd⟩

/-- Theorem 2 (Conditional CRT Square-Root Factor Recovery for Odd Factors p, q):
    Given odd integers p, q (gcd(2, p) = 1, gcd(2, q) = 1) and any x >= 1 satisfying
    p | (x - 1) and q | (x + 1) (which automatically forces gcd(p, q) = 1), we obtain:
      p * q | (x - 1) * (x + 1),  gcd(x - 1, p * q) = p,  and  gcd(x + 1, p * q) = q! -/
theorem crt_square_root_exact_recovery (p q x : Nat)
    (hx : 1 ≤ x)
    (hodd_p : Nat.gcd 2 p = 1) (hodd_q : Nat.gcd 2 q = 1)
    (hpx : p ∣ x - 1) (hqx : q ∣ x + 1) :
    (p * q ∣ (x - 1) * (x + 1)) ∧
    Nat.gcd (x - 1) (p * q) = p ∧
    Nat.gcd (x + 1) (p * q) = q := by
  have hdvd : p * q ∣ (x - 1) * (x + 1) := Nat.mul_dvd_mul hpx hqx
  have hcop_xm_q : Nat.gcd (x - 1) q = 1 := by
    -- x + 1 = (x - 1) + 2, q | (x + 1), so gcd(x-1, q) | 2 and | q => divides gcd(2, q) = 1
    have hg1 : Nat.gcd (x - 1) q ∣ x - 1 := Nat.gcd_dvd_left _ _
    have hg2 : Nat.gcd (x - 1) q ∣ q := Nat.gcd_dvd_right _ _
    have hg3 : Nat.gcd (x - 1) q ∣ x + 1 := Nat.dvd_trans hg2 hqx
    have hdiff : x + 1 - (x - 1) = 2 := by omega
    have hg_two : Nat.gcd (x - 1) q ∣ 2 := by
      have := Nat.dvd_sub hg3 hg1
      rw [hdiff] at this; exact this
    have hg_one : Nat.gcd (x - 1) q ∣ Nat.gcd 2 q := Nat.dvd_gcd hg_two hg2
    rw [hodd_q] at hg_one
    exact Nat.dvd_one.mp hg_one
  have hcop_xp_p : Nat.gcd (x + 1) p = 1 := by
    have hg1 : Nat.gcd (x + 1) p ∣ x + 1 := Nat.gcd_dvd_left _ _
    have hg2 : Nat.gcd (x + 1) p ∣ p := Nat.gcd_dvd_right _ _
    have hg3 : Nat.gcd (x + 1) p ∣ x - 1 := Nat.dvd_trans hg2 hpx
    have hdiff : x + 1 - (x - 1) = 2 := by omega
    have hg_two : Nat.gcd (x + 1) p ∣ 2 := by
      have := Nat.dvd_sub hg1 hg3
      rw [hdiff] at this; exact this
    have hg_one : Nat.gcd (x + 1) p ∣ Nat.gcd 2 p := Nat.dvd_gcd hg_two hg2
    rw [hodd_p] at hg_one
    exact Nat.dvd_one.mp hg_one
  -- Helper: if p | a and gcd(a, q) = 1 and gcd(p, q) = 1 then gcd(a, p*q) = p
  have hgcd_split : ∀ a u v : Nat, u ∣ a → Nat.gcd a v = 1 → Nat.gcd a (u * v) = u := by
    intro a u v hua hav
    have hd_l : u ∣ Nat.gcd a (u * v) := Nat.dvd_gcd hua (Nat.dvd_mul_right u v)
    have hd_r : Nat.gcd a (u * v) ∣ u := by
      have h1 : Nat.gcd a (u * v) ∣ u * v := Nat.gcd_dvd_right a (u * v)
      have hcop_gv : Nat.gcd (Nat.gcd a (u * v)) v = 1 := by
        have hga : Nat.gcd (Nat.gcd a (u * v)) v ∣ a := Nat.dvd_trans (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_left _ _)
        have hgv : Nat.gcd (Nat.gcd a (u * v)) v ∣ v := Nat.gcd_dvd_right _ _
        have h1' : Nat.gcd (Nat.gcd a (u * v)) v ∣ Nat.gcd a v := Nat.dvd_gcd hga hgv
        rw [hav] at h1'; exact Nat.dvd_one.mp h1'
      have hcomm : Nat.gcd a (u * v) ∣ v * u := by rw [Nat.mul_comm v u]; exact h1
      exact (Nat.Coprime.dvd_of_dvd_mul_left hcop_gv hcomm)
    exact Nat.dvd_antisymm hd_r hd_l
  refine ⟨hdvd, hgcd_split (x - 1) p q hpx hcop_xm_q, ?_⟩
  rw [Nat.mul_comm p q]
  exact hgcd_split (x + 1) q p hqx hcop_xp_p

/-! ## Section 2: Quadratic Residues, QNR Multiplicativity & Euler Criterion Certificate -/

def IsQR (p a : Nat) : Prop := ∃ u : Nat, (u * u) % p = a % p
def IsQNR (p a : Nat) : Prop := ¬ IsQR p a

/-- Theorem 3 (Universal QR Multiplicativity and QR * QNR = QNR Closure):
    For every modulus p >= 2:
    (i)  The product of any two quadratic residues mod p is a quadratic residue mod p.
    (ii) If a === u^2 (mod p) with u invertible mod p (u * u_inv === 1 mod p) and b is a QNR mod p,
         then a * b is also a QNR mod p! -/
theorem qr_qnr_multiplicative_closure (p a b u u_inv : Nat)
    (hu : (u * u) % p = a % p) (hinv : (u * u_inv) % p = 1 % p) :
    (∀ c : Nat, IsQR p c → IsQR p (a * c)) ∧
    (IsQNR p b → IsQNR p (a * b)) := by
  constructor
  · intro c ⟨v, hv⟩
    refine ⟨u * v, ?_⟩
    have h1 : (u * v) * (u * v) = (u * u) * (v * v) := by grind
    rw [h1, Nat.mul_mod, hu, hv, ← Nat.mul_mod]
  · intro hqnr ⟨w, hw⟩
    apply hqnr
    refine ⟨u_inv * w, ?_⟩
    have h1 : (u_inv * w) * (u_inv * w) % p = ((u_inv * u_inv) % p * ((w * w) % p)) % p := by
      have : (u_inv * w) * (u_inv * w) = (u_inv * u_inv) * (w * w) := by grind
      rw [this, Nat.mul_mod]
    rw [h1, hw]
    have h2 : ((u_inv * u_inv) % p * ((a * b) % p)) % p = ((u_inv * u_inv) * (a * b)) % p :=
      (Nat.mul_mod _ _ _).symm
    rw [h2]
    have h3 : ((u_inv * u_inv) * (a * b)) % p = (((u_inv * u_inv) * a) % p * (b % p)) % p := by
      have : (u_inv * u_inv) * (a * b) = ((u_inv * u_inv) * a) * b := by grind
      rw [this, Nat.mul_mod]
    rw [h3]
    have h4 : ((u_inv * u_inv) * a) % p = 1 % p := by
      rw [Nat.mul_mod, ← hu, ← Nat.mul_mod]
      have : (u_inv * u_inv) * (u * u) = (u * u_inv) * (u * u_inv) := by grind
      rw [this, Nat.mul_mod, hinv, ← Nat.mul_mod, Nat.one_mul]
    rw [h4, ← Nat.mul_mod, Nat.one_mul]

/-- Theorem 4 (Universal Euler Criterion QNR Certificate):
    For any odd modulus p = 2*k + 1 and any integer a:
    if a is a quadratic residue a === u^2 (mod p) and u satisfies Fermat's Little Theorem
    u^(2*k) === 1 (mod p), then a^k === 1 (mod p).
    Contrapositively, whenever every nonzero residue satisfies Fermat's Little Theorem (e.g. p prime)
    and p does not divide a, observing a^k != 1 (mod p) certifies unconditionally that a is a QNR! -/
theorem euler_criterion_qnr_certificate (p k a : Nat)
    (hfermat : ∀ u : Nat, u % p ≠ 0 → (u ^ (2 * k)) % p = 1 % p)
    (hpa : a % p ≠ 0) :
    (IsQR p a → (a ^ k) % p = 1 % p) ∧
    ((a ^ k) % p ≠ 1 % p → IsQNR p a) := by
  have hfwd : IsQR p a → (a ^ k) % p = 1 % p := by
    intro ⟨u, hu⟩
    have hu_nz : u % p ≠ 0 := by
      intro hz
      have hsq0 : (u * u) % p = 0 := by rw [Nat.mul_mod, hz]; simp
      rw [hsq0] at hu
      exact hpa hu.symm
    have hpow_mod : ∀ n x y : Nat, x % p = y % p → (x ^ n) % p = (y ^ n) % p := by
      intro n x y hxy
      induction n with
      | zero => rfl
      | succ m ihm =>
        rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_mod, ihm, hxy, ← Nat.mul_mod]
    have h1 : (a ^ k) % p = ((u * u) ^ k) % p := hpow_mod k a (u * u) hu.symm
    have h2 : (u * u) ^ k = u ^ (2 * k) := by
      have : u * u = u ^ 2 := by rw [Nat.pow_succ, Nat.pow_one]
      rw [this, ← Nat.pow_mul]
    rw [h1, h2]
    exact hfermat u hu_nz
  exact ⟨hfwd, fun hne hqr => hne (hfwd hqr)⟩

/-! ## Section 3: Universal Arbitrary-k (2^k-Point) Walsh-Hadamard Involution & Parseval Identity -/

/-- Recursive Walsh-Hadamard transform on length-2^k integer vectors (Fin (2^k) -> Int). -/
def wht : (k : Nat) → (Fin (2 ^ k) → Int) → (Fin (2 ^ k) → Int)
  | 0, f => f
  | k + 1, f => fun i =>
    let half := 2 ^ k
    let f0 : Fin half → Int := fun j => f ⟨j.val, by
      have : 2 ^ (k + 1) = half + half := by rw [Nat.pow_succ]; omega
      omega⟩
    let f1 : Fin half → Int := fun j => f ⟨j.val + half, by
      have : 2 ^ (k + 1) = half + half := by rw [Nat.pow_succ]; omega
      omega⟩
    if h : i.val < half then
      wht k f0 ⟨i.val, h⟩ + wht k f1 ⟨i.val, h⟩
    else
      wht k f0 ⟨i.val - half, by
        have : 2 ^ (k + 1) = half + half := by rw [Nat.pow_succ]; omega
        omega⟩ -
      wht k f1 ⟨i.val - half, by
        have : 2 ^ (k + 1) = half + half := by rw [Nat.pow_succ]; omega
        omega⟩

/-- Integer sum over Fin n. -/
def sumInt : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumInt n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) + f ⟨n, Nat.lt_succ_self n⟩

theorem sumInt_congr : ∀ (n : Nat) (f g : Fin n → Int),
    (∀ i, f i = g i) → sumInt n f = sumInt n g
  | 0, _, _, _ => rfl
  | n + 1, _, _, h => by
    simp only [sumInt]
    rw [sumInt_congr n _ _ (fun i => h ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩), h ⟨n, Nat.lt_succ_self n⟩]

theorem sumInt_add : ∀ (n : Nat) (f g : Fin n → Int),
    sumInt n (fun i => f i + g i) = sumInt n f + sumInt n g
  | 0, _, _ => rfl
  | n + 1, f, g => by
    simp only [sumInt]
    rw [sumInt_add n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
                     (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)]
    omega

theorem sumInt_mul_left : ∀ (n : Nat) (c : Int) (f : Fin n → Int),
    sumInt n (fun i => c * f i) = c * sumInt n f
  | 0, _, _ => by simp [sumInt]
  | n + 1, c, f => by
    simp only [sumInt]
    rw [sumInt_mul_left n c (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)]
    grind

theorem sumInt_split : ∀ (m n : Nat) (f : Fin (m + n) → Int),
    sumInt (m + n) f =
    sumInt m (fun i => f ⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right m n)⟩) +
    sumInt n (fun j => f ⟨m + j.val, Nat.add_lt_add_left j.isLt m⟩)
  | m, 0, f => by
    simp only [Nat.add_zero, sumInt, Int.add_zero]
    exact sumInt_congr m _ _ (fun i => rfl)
  | m, n + 1, f => by
    change sumInt (m + n) (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) +
           f ⟨m + n, Nat.lt_succ_self (m + n)⟩ =
           sumInt m (fun i => f ⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right m (n + 1))⟩) +
           (sumInt n (fun j => f ⟨m + j.val, Nat.add_lt_add_left (Nat.lt_succ_of_lt j.isLt) m⟩) +
            f ⟨m + n, Nat.add_lt_add_left (Nat.lt_succ_self n) m⟩)
    have ih := sumInt_split m n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    dsimp only at ih
    rw [ih]
    omega

/-- Theorem 5 (Universal 2^k Walsh-Hadamard Involution for ALL k in Nat):
    For EVERY k in Nat, EVERY vector f : Fin (2^k) -> Int, and EVERY index i : Fin (2^k),
      WHT_k (WHT_k f) i = (2^k : Int) * f i! -/
theorem wht_involution_any_k : ∀ (k : Nat) (f : Fin (2 ^ k) → Int) (i : Fin (2 ^ k)),
    wht k (wht k f) i = ((2 ^ k : Nat) : Int) * f i
  | 0, f, i => by simp [wht]
  | k + 1, f, i => by
    let half := 2 ^ k
    have hpow : 2 ^ (k + 1) = half + half := by rw [Nat.pow_succ]; omega
    let f0 : Fin half → Int := fun j => f ⟨j.val, by omega⟩
    let f1 : Fin half → Int := fun j => f ⟨j.val + half, by omega⟩
    have hlin_add : ∀ (m : Nat) (u v : Fin (2 ^ m) → Int) (idx : Fin (2 ^ m)),
        wht m (fun t => u t + v t) idx = wht m u idx + wht m v idx := by
      intro m
      induction m with
      | zero => intro u v idx; rfl
      | succ m' ihm =>
        intro u v idx
        dsimp only [wht]
        split
        · rename_i hlt
          rw [ihm, ihm]; omega
        · rename_i hge
          rw [ihm, ihm]; omega
    have hlin_sub : ∀ (m : Nat) (u v : Fin (2 ^ m) → Int) (idx : Fin (2 ^ m)),
        wht m (fun t => u t - v t) idx = wht m u idx - wht m v idx := by
      intro m
      induction m with
      | zero => intro u v idx; rfl
      | succ m' ihm =>
        intro u v idx
        dsimp only [wht]
        split
        · rename_i hlt
          rw [ihm, ihm]; omega
        · rename_i hge
          rw [ihm, ihm]; omega
    -- Unfold outer wht (k + 1) on (wht (k + 1) f)
    have houter0 : (fun j : Fin half => wht (k + 1) f ⟨j.val, by omega⟩) =
                   (fun j : Fin half => wht k f0 j + wht k f1 j) := by
      funext j
      dsimp only [wht]
      rw [dite_eq_left j.isLt]
    have houter1 : (fun j : Fin half => wht (k + 1) f ⟨j.val + half, by omega⟩) =
                   (fun j : Fin half => wht k f0 j - wht k f1 j) := by
      funext j
      dsimp only [wht]
      have hnot : ¬ (j.val + half < half) := by omega
      rw [dite_eq_right hnot]
      have hsub : j.val + half - half = j.val := by omega
      have hfin : (⟨j.val + half - half, by omega⟩ : Fin half) = j := Fin.ext hsub
      rw [hfin]
    dsimp only [wht]
    split
    · rename_i hlt
      change wht k (fun j : Fin half => wht (k + 1) f ⟨j.val, by omega⟩) ⟨i.val, hlt⟩ +
             wht k (fun j : Fin half => wht (k + 1) f ⟨j.val + half, by omega⟩) ⟨i.val, hlt⟩ = _
      rw [houter0, houter1, hlin_add, hlin_sub, wht_involution_any_k k f0, wht_involution_any_k k f1]
      have hcast : ((2 ^ (k + 1) : Nat) : Int) = 2 * ((2 ^ k : Nat) : Int) := by
        rw [Nat.pow_succ]; push_cast; omega
      have hfeq : f0 ⟨i.val, hlt⟩ = f i := rfl
      rw [hfeq, hcast]; grind
    · rename_i hge
      change wht k (fun j : Fin half => wht (k + 1) f ⟨j.val, by omega⟩) ⟨i.val - half, by omega⟩ -
             wht k (fun j : Fin half => wht (k + 1) f ⟨j.val + half, by omega⟩) ⟨i.val - half, by omega⟩ = _
      rw [houter0, houter1, hlin_add, hlin_sub, wht_involution_any_k k f0, wht_involution_any_k k f1]
      have hcast : ((2 ^ (k + 1) : Nat) : Int) = 2 * ((2 ^ k : Nat) : Int) := by
        rw [Nat.pow_succ]; push_cast; omega
      have hfeq : f1 ⟨i.val - half, by omega⟩ = f i := by
        dsimp only [f1]
        congr 1; apply Fin.ext; dsimp; omega
      rw [hfeq, hcast]; grind

/-- Theorem 6 (Universal 2^k Walsh-Hadamard Parseval Identity for ALL k in Nat):
    For EVERY k in Nat and EVERY vector f : Fin (2^k) -> Int,
      sum_i (WHT_k f i)^2 = (2^k : Int) * sum_i (f i)^2! -/
theorem wht_parseval_any_k : ∀ (k : Nat) (f : Fin (2 ^ k) → Int),
    sumInt (2 ^ k) (fun i => wht k f i * wht k f i) =
    ((2 ^ k : Nat) : Int) * sumInt (2 ^ k) (fun i => f i * f i)
  | 0, f => by simp [wht, sumInt]
  | k + 1, f => by
    let half := 2 ^ k
    have hpow : 2 ^ (k + 1) = half + half := by rw [Nat.pow_succ]; omega
    let f0 : Fin half → Int := fun j => f ⟨j.val, by omega⟩
    let f1 : Fin half → Int := fun j => f ⟨j.val + half, by omega⟩
    -- Rewrite sumInt (2^(k+1)) via sumInt_split half half
    have hsplit_any : ∀ g : Fin (2 ^ (k + 1)) → Int,
        sumInt (2 ^ (k + 1)) g =
        sumInt half (fun j => g ⟨j.val, by omega⟩) +
        sumInt half (fun j => g ⟨j.val + half, by omega⟩) := by
      intro g
      have h1 := sumInt_split half half (fun idx => g ⟨idx.val, by omega⟩)
      have hcast_sum : ∀ (a b : Nat) (hab : a = b) (u : Fin a → Int) (v : Fin b → Int),
          (∀ (x : Nat) (hx : x < a), u ⟨x, hx⟩ = v ⟨x, hab ▸ hx⟩) → sumInt a u = sumInt b v := by
        intro a b hab
        subst hab
        intro u v huv
        exact sumInt_congr a u v (fun idx => huv idx.val idx.isLt)
      have hL : sumInt (2 ^ (k + 1)) g = sumInt (half + half) (fun idx => g ⟨idx.val, by omega⟩) :=
        hcast_sum (2 ^ (k + 1)) (half + half) hpow g _ (fun x hx => rfl)
      rw [hL, h1]
      congr 1
      apply sumInt_congr
      intro j
      congr 1; apply Fin.ext; dsimp; omega
    rw [hsplit_any (fun i => wht (k + 1) f i * wht (k + 1) f i)]
    rw [hsplit_any (fun i => f i * f i)]
    have hleft :
        sumInt half (fun j => wht (k + 1) f ⟨j.val, by omega⟩ * wht (k + 1) f ⟨j.val, by omega⟩) =
        sumInt half (fun j => (wht k f0 j + wht k f1 j) * (wht k f0 j + wht k f1 j)) := by
      apply sumInt_congr; intro j; dsimp only [wht]; rw [dite_eq_left j.isLt]
    have hright :
        sumInt half (fun j => wht (k + 1) f ⟨j.val + half, by omega⟩ * wht (k + 1) f ⟨j.val + half, by omega⟩) =
        sumInt half (fun j => (wht k f0 j - wht k f1 j) * (wht k f0 j - wht k f1 j)) := by
      apply sumInt_congr; intro j; dsimp only [wht]
      have hnot : ¬ (j.val + half < half) := by omega
      rw [dite_eq_right hnot]
      have hfin : (⟨j.val + half - half, by omega⟩ : Fin half) = j := Fin.ext (by dsimp; omega)
      rw [hfin]
    rw [hleft, hright, ← sumInt_add]
    have hpar :
        sumInt half (fun j => (wht k f0 j + wht k f1 j) * (wht k f0 j + wht k f1 j) +
                              (wht k f0 j - wht k f1 j) * (wht k f0 j - wht k f1 j)) =
        sumInt half (fun j => 2 * (wht k f0 j * wht k f0 j + wht k f1 j * wht k f1 j)) := by
      apply sumInt_congr; intro j; grind
    rw [hpar, sumInt_mul_left, sumInt_add, wht_parseval_any_k k f0, wht_parseval_any_k k f1]
    have hcast : ((2 ^ (k + 1) : Nat) : Int) = 2 * ((2 ^ k : Nat) : Int) := by
      rw [Nat.pow_succ]; push_cast; omega
    rw [hcast]
    grind

/-! ## Section 4: Universal SL_2(Z) Gauss Quadratic-Form Reduction & 3a^2 <= |Delta| Bound -/

/-- Discriminant Delta(a, b, c) = b^2 - 4ac of binary quadratic form a x^2 + b x y + c y^2. -/
def qfDisc (a b c : Int) : Int := b * b - 4 * a * c

/-- Theorem 7 (Universal SL_2(Z) Discriminant Invariance & Gauss Reduction Bound 3a^2 <= |Delta|):
    For ALL integers a, b, c, m in Z:
    (i)   Unimodular inversion S : (a, b, c) -> (c, -b, a) preserves Delta identically;
    (ii)  Unimodular shear T_m : (a, b, c) -> (a, b + 2am, am^2 + bm + c) preserves Delta identically;
    (iii) For any Gauss-reduced positive-definite form (0 < a <= c and -a <= b <= a),
            3 * a * a <= 4 * a * c - b * b = -Delta(a, b, c)! -/
theorem gauss_reduction_discriminant_and_bound (a b c m : Int) :
    qfDisc c (-b) a = qfDisc a b c ∧
    qfDisc a (b + 2 * a * m) (a * m * m + b * m + c) = qfDisc a b c ∧
    (0 < a → a ≤ c → -a ≤ b → b ≤ a → 3 * a * a ≤ -qfDisc a b c) := by
  refine ⟨?_, ?_, ?_⟩
  · unfold qfDisc; grind
  · unfold qfDisc; grind
  · intro ha hac hbl hbh
    unfold qfDisc
    have hab1 : 0 ≤ (a - b) * (a + b) := Int.mul_nonneg (by omega) (by omega)
    have hac1 : 0 ≤ 4 * a * (c - a) := Int.mul_nonneg (by omega) (by omega)
    have hEq : (4 * a * c - b * b) - 3 * a * a = 4 * a * (c - a) + (a - b) * (a + b) := by grind
    omega

end DeterministicFactoringCore
