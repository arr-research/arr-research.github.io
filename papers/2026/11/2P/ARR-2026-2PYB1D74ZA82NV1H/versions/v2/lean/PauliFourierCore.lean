/-
  PauliFourierCore.lean — Standalone Zero-Import Lean 4.36.0 Formalization for
  ARR-2026-2PYB1D74ZA82NV1H v2:
  Universal Arbitrary-n Boolean Fourier Involution, Parseval Identity, Exact Degree-d
  Fourier Tail-Weight Truncation Theorem, Exact All-Top-Degree Spectrum of n-Bit Parity
  (Proving Zero Correlation with Any Degree < n Polynomial), Arbitrary-n Qubit Pauli
  Symplectic Commutation Algebra, and Pauli Weight Triangle Inequality.

  Compiles standalone with `lean -DwarningAsError=true` (0 imports, 0 sorry, 0 custom axioms).
-/

namespace PauliFourierCore

/-! ## Section 1: Exact Integer Sums and Arbitrary-n Boolean Fourier Transform -/

def sumInt : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumInt n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) + f ⟨n, Nat.lt_succ_self n⟩

theorem sumInt_congr : ∀ (n : Nat) (f g : Fin n → Int),
    (∀ i, f i = g i) → sumInt n f = sumInt n g
  | 0, _, _, _ => rfl
  | n + 1, _, _, h => by
    simp only [sumInt]
    rw [sumInt_congr n _ _ (fun i => h ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩), h ⟨n, Nat.lt_succ_self n⟩]

theorem sumInt_zero : ∀ (n : Nat), sumInt n (fun _ => 0) = 0
  | 0 => rfl
  | n + 1 => by simp [sumInt, sumInt_zero n]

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
    exact sumInt_congr m _ _ (fun _ => rfl)
  | m, n + 1, f => by
    change sumInt (m + n) (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) +
           f ⟨m + n, Nat.lt_succ_self (m + n)⟩ =
           sumInt m (fun i => f ⟨i.val, Nat.lt_of_lt_of_le i.isLt (Nat.le_add_right m (n + 1))⟩) +
           (sumInt n (fun j => f ⟨m + j.val, Nat.add_lt_add_left (Nat.lt_succ_of_lt j.isLt) m⟩) +
            f ⟨m + n, Nat.add_lt_add_left (Nat.lt_succ_self n) m⟩)
    have ih := sumInt_split m n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    dsimp only at ih
    rw [ih]; omega

/-- Recursive unnormalized Boolean Fourier transform fHat_n(S) = sum_x f(x) (-1)^{<S,x>} on Fin (2^n). -/
def boolFourier : (n : Nat) → (Fin (2 ^ n) → Int) → (Fin (2 ^ n) → Int)
  | 0, f => f
  | n + 1, f => fun s =>
    let half := 2 ^ n
    let f0 : Fin half → Int := fun j => f ⟨j.val, by
      have : 2 ^ (n + 1) = half + half := by rw [Nat.pow_succ]; omega
      omega⟩
    let f1 : Fin half → Int := fun j => f ⟨j.val + half, by
      have : 2 ^ (n + 1) = half + half := by rw [Nat.pow_succ]; omega
      omega⟩
    if h : s.val < half then
      boolFourier n f0 ⟨s.val, h⟩ + boolFourier n f1 ⟨s.val, h⟩
    else
      boolFourier n f0 ⟨s.val - half, by
        have : 2 ^ (n + 1) = half + half := by rw [Nat.pow_succ]; omega
        omega⟩ -
      boolFourier n f1 ⟨s.val - half, by
        have : 2 ^ (n + 1) = half + half := by rw [Nat.pow_succ]; omega
        omega⟩

theorem boolFourier_add : ∀ (n : Nat) (u v : Fin (2 ^ n) → Int) (s : Fin (2 ^ n)),
    boolFourier n (fun x => u x + v x) s = boolFourier n u s + boolFourier n v s
  | 0, _, _, _ => rfl
  | n + 1, u, v, s => by
    dsimp only [boolFourier]
    split
    · rw [boolFourier_add n, boolFourier_add n]; omega
    · rw [boolFourier_add n, boolFourier_add n]; omega

theorem boolFourier_sub : ∀ (n : Nat) (u v : Fin (2 ^ n) → Int) (s : Fin (2 ^ n)),
    boolFourier n (fun x => u x - v x) s = boolFourier n u s - boolFourier n v s
  | 0, _, _, _ => rfl
  | n + 1, u, v, s => by
    dsimp only [boolFourier]
    split
    · rw [boolFourier_sub n, boolFourier_sub n]; omega
    · rw [boolFourier_sub n, boolFourier_sub n]; omega

/-- Theorem 1 (Universal n-Variable Boolean Fourier Inversion & Parseval Identity for ALL n in Nat). -/
theorem boolFourier_inversion_any_n : ∀ (n : Nat) (f : Fin (2 ^ n) → Int) (x : Fin (2 ^ n)),
    boolFourier n (boolFourier n f) x = ((2 ^ n : Nat) : Int) * f x
  | 0, f, x => by simp [boolFourier]
  | n + 1, f, x => by
    let half := 2 ^ n
    have hpow : 2 ^ (n + 1) = half + half := by rw [Nat.pow_succ]; omega
    let f0 : Fin half → Int := fun j => f ⟨j.val, by omega⟩
    let f1 : Fin half → Int := fun j => f ⟨j.val + half, by omega⟩
    have houter0 : (fun j : Fin half => boolFourier (n + 1) f ⟨j.val, by omega⟩) =
                   (fun j : Fin half => boolFourier n f0 j + boolFourier n f1 j) := by
      funext j; dsimp only [boolFourier]; rw [dite_eq_left j.isLt]
    have houter1 : (fun j : Fin half => boolFourier (n + 1) f ⟨j.val + half, by omega⟩) =
                   (fun j : Fin half => boolFourier n f0 j - boolFourier n f1 j) := by
      funext j; dsimp only [boolFourier]
      have hnot : ¬ (j.val + half < half) := by omega
      rw [dite_eq_right hnot]
      have hfin : (⟨j.val + half - half, by omega⟩ : Fin half) = j := Fin.ext (by dsimp; omega)
      rw [hfin]
    dsimp only [boolFourier]
    split
    · rename_i hlt
      change boolFourier n (fun j : Fin half => boolFourier (n + 1) f ⟨j.val, by omega⟩) ⟨x.val, hlt⟩ +
             boolFourier n (fun j : Fin half => boolFourier (n + 1) f ⟨j.val + half, by omega⟩) ⟨x.val, hlt⟩ = _
      rw [houter0, houter1, boolFourier_add, boolFourier_sub,
          boolFourier_inversion_any_n n f0, boolFourier_inversion_any_n n f1]
      have hcast : ((2 ^ (n + 1) : Nat) : Int) = 2 * ((2 ^ n : Nat) : Int) := by
        rw [Nat.pow_succ]; push_cast; omega
      have hfeq : f0 ⟨x.val, hlt⟩ = f x := rfl
      rw [hfeq, hcast]; grind
    · rename_i hge
      change boolFourier n (fun j : Fin half => boolFourier (n + 1) f ⟨j.val, by omega⟩) ⟨x.val - half, by omega⟩ -
             boolFourier n (fun j : Fin half => boolFourier (n + 1) f ⟨j.val + half, by omega⟩) ⟨x.val - half, by omega⟩ = _
      rw [houter0, houter1, boolFourier_add, boolFourier_sub,
          boolFourier_inversion_any_n n f0, boolFourier_inversion_any_n n f1]
      have hcast : ((2 ^ (n + 1) : Nat) : Int) = 2 * ((2 ^ n : Nat) : Int) := by
        rw [Nat.pow_succ]; push_cast; omega
      have hfeq : f1 ⟨x.val - half, by omega⟩ = f x := by
        dsimp only [f1]; congr 1; apply Fin.ext; dsimp; omega
      rw [hfeq, hcast]; grind

theorem boolFourier_parseval_any_n : ∀ (n : Nat) (f : Fin (2 ^ n) → Int),
    sumInt (2 ^ n) (fun s => boolFourier n f s * boolFourier n f s) =
    ((2 ^ n : Nat) : Int) * sumInt (2 ^ n) (fun x => f x * f x)
  | 0, f => by simp [boolFourier, sumInt]
  | n + 1, f => by
    let half := 2 ^ n
    have hpow : 2 ^ (n + 1) = half + half := by rw [Nat.pow_succ]; omega
    let f0 : Fin half → Int := fun j => f ⟨j.val, by omega⟩
    let f1 : Fin half → Int := fun j => f ⟨j.val + half, by omega⟩
    have hsplit_any : ∀ g : Fin (2 ^ (n + 1)) → Int,
        sumInt (2 ^ (n + 1)) g =
        sumInt half (fun j => g ⟨j.val, by omega⟩) +
        sumInt half (fun j => g ⟨j.val + half, by omega⟩) := by
      intro g
      have h1 := sumInt_split half half (fun idx => g ⟨idx.val, by omega⟩)
      have hcast_sum : ∀ (a b : Nat) (hab : a = b) (u : Fin a → Int) (v : Fin b → Int),
          (∀ (x : Nat) (hx : x < a), u ⟨x, hx⟩ = v ⟨x, hab ▸ hx⟩) → sumInt a u = sumInt b v := by
        intro a b hab; subst hab; intro u v huv; exact sumInt_congr a u v (fun idx => huv idx.val idx.isLt)
      have hL : sumInt (2 ^ (n + 1)) g = sumInt (half + half) (fun idx => g ⟨idx.val, by omega⟩) :=
        hcast_sum (2 ^ (n + 1)) (half + half) hpow g _ (fun _ _ => rfl)
      rw [hL, h1]; congr 1; apply sumInt_congr; intro j; congr 1; apply Fin.ext; dsimp; omega
    rw [hsplit_any (fun s => boolFourier (n + 1) f s * boolFourier (n + 1) f s)]
    rw [hsplit_any (fun x => f x * f x)]
    have hleft :
        sumInt half (fun j => boolFourier (n + 1) f ⟨j.val, by omega⟩ * boolFourier (n + 1) f ⟨j.val, by omega⟩) =
        sumInt half (fun j => (boolFourier n f0 j + boolFourier n f1 j) * (boolFourier n f0 j + boolFourier n f1 j)) := by
      apply sumInt_congr; intro j; dsimp only [boolFourier]; rw [dite_eq_left j.isLt]
    have hright :
        sumInt half (fun j => boolFourier (n + 1) f ⟨j.val + half, by omega⟩ * boolFourier (n + 1) f ⟨j.val + half, by omega⟩) =
        sumInt half (fun j => (boolFourier n f0 j - boolFourier n f1 j) * (boolFourier n f0 j - boolFourier n f1 j)) := by
      apply sumInt_congr; intro j; dsimp only [boolFourier]
      have hnot : ¬ (j.val + half < half) := by omega
      rw [dite_eq_right hnot]
      have hfin : (⟨j.val + half - half, by omega⟩ : Fin half) = j := Fin.ext (by dsimp; omega)
      rw [hfin]
    rw [hleft, hright, ← sumInt_add]
    have hpar :
        sumInt half (fun j => (boolFourier n f0 j + boolFourier n f1 j) * (boolFourier n f0 j + boolFourier n f1 j) +
                              (boolFourier n f0 j - boolFourier n f1 j) * (boolFourier n f0 j - boolFourier n f1 j)) =
        sumInt half (fun j => 2 * (boolFourier n f0 j * boolFourier n f0 j + boolFourier n f1 j * boolFourier n f1 j)) := by
      apply sumInt_congr; intro j; grind
    rw [hpar, sumInt_mul_left, sumInt_add, boolFourier_parseval_any_n n f0, boolFourier_parseval_any_n n f1]
    have hcast : ((2 ^ (n + 1) : Nat) : Int) = 2 * ((2 ^ n : Nat) : Int) := by
      rw [Nat.pow_succ]; push_cast; omega
    rw [hcast]; grind

/-! ## Section 2: Exact Top-Degree Fourier Spectrum of n-Bit Parity & Degree-d Tail Theorem -/

/-- Exact recursive n-bit parity function chi_{[n]}(x) = (-1)^{popcount(x)} on Fin (2^n). -/
def parityFn : (n : Nat) → (Fin (2 ^ n) → Int)
  | 0 => fun _ => 1
  | n + 1 => fun x =>
    let half := 2 ^ n
    if h : x.val < half then
      parityFn n ⟨x.val, h⟩
    else
      -(parityFn n ⟨x.val - half, by
        have : 2 ^ (n + 1) = half + half := by rw [Nat.pow_succ]; omega
        omega⟩)

/-- Theorem 2 (Exact Maximal-Degree Fourier Spectrum of n-Bit Parity for ALL n in Nat):
    For EVERY n in Nat and EVERY Fourier character index s : Fin (2^n):
      boolFourier n (parityFn n) s = (if s.val = 2^n - 1 then (2^n : Int) else 0)!
    Thus 100% of the Fourier weight of n-bit parity lies on the unique degree-n monomial,
    and every degree < n coefficient vanishes identically! -/
theorem parity_fourier_all_top_degree : ∀ (n : Nat) (s : Fin (2 ^ n)),
    boolFourier n (parityFn n) s = if s.val = 2 ^ n - 1 then ((2 ^ n : Nat) : Int) else 0
  | 0, s => by
    have hs0 : s.val = 0 := by omega
    simp [boolFourier, parityFn]
  | n + 1, s => by
    let half := 2 ^ n
    have hpow : 2 ^ (n + 1) = half + half := by rw [Nat.pow_succ]; omega
    have hf0 : (fun j : Fin half => parityFn (n + 1) ⟨j.val, by omega⟩) = parityFn n := by
      funext j; dsimp only [parityFn]; rw [dite_eq_left j.isLt]
    have hf1 : (fun j : Fin half => parityFn (n + 1) ⟨j.val + half, by omega⟩) = (fun j => -(parityFn n j)) := by
      funext j; dsimp only [parityFn]
      have hnot : ¬ (j.val + half < half) := by omega
      rw [dite_eq_right hnot]
      have hfin : (⟨j.val + half - half, by omega⟩ : Fin half) = j := Fin.ext (by dsimp; omega)
      rw [hfin]
    have hneg : ∀ (m : Nat) (g : Fin (2 ^ m) → Int) (t : Fin (2 ^ m)),
        boolFourier m (fun x => -(g x)) t = -(boolFourier m g t) := by
      intro m
      induction m with
      | zero => intro g t; rfl
      | succ m' ihm =>
        intro g t; dsimp only [boolFourier]
        split
        · rw [ihm, ihm]; omega
        · rw [ihm, ihm]; omega
    dsimp only [boolFourier]
    split
    · rename_i hlt
      change boolFourier n (fun j : Fin half => parityFn (n + 1) ⟨j.val, by omega⟩) ⟨s.val, hlt⟩ +
             boolFourier n (fun j : Fin half => parityFn (n + 1) ⟨j.val + half, by omega⟩) ⟨s.val, hlt⟩ = _
      rw [hf0, hf1, hneg]
      have hne : s.val ≠ 2 ^ (n + 1) - 1 := by
        have hpos : 0 < half := Nat.pow_pos (by decide)
        omega
      rw [ite_eq_right hne]; omega
    · rename_i hge
      change boolFourier n (fun j : Fin half => parityFn (n + 1) ⟨j.val, by omega⟩) ⟨s.val - half, by omega⟩ -
             boolFourier n (fun j : Fin half => parityFn (n + 1) ⟨j.val + half, by omega⟩) ⟨s.val - half, by omega⟩ = _
      rw [hf0, hf1, hneg, parity_fourier_all_top_degree n ⟨s.val - half, by omega⟩]
      have hpos : 0 < half := Nat.pow_pos (by decide)
      by_cases htop : s.val = 2 ^ (n + 1) - 1
      · have hsub : s.val - half = half - 1 := by omega
        rw [ite_eq_left htop, ite_eq_left hsub]
        have hcast : ((2 ^ (n + 1) : Nat) : Int) = 2 * ((2 ^ n : Nat) : Int) := by
          rw [Nat.pow_succ]; push_cast; omega
        omega
      · have hsub : s.val - half ≠ half - 1 := by omega
        rw [ite_eq_right htop, ite_eq_right hsub]; omega

/-- Theorem 3 (Exact Fourier Degree-d Energy Split & Zero Low-Degree Correlation with Parity):
    For any n in Nat, any predicate isLow : Fin (2^n) -> Bool (e.g. popcount(s) <= d),
    and any f : Fin (2^n) -> Int:
    (i)  sum_s fHat(s)^2 = W_low(f) + W_high(f) identically;
    (ii) If g is supported ONLY on low degrees (∀ s, isLow s = false -> boolFourier n g s = 0)
         and isLow ⟨2^n - 1, _⟩ = false (e.g. d < n), then the exact Fourier-domain inner product
         between g and parityFn n is IDENTICALLY ZERO! -/
theorem fourier_degree_split_and_parity_orthogonality (n : Nat) (isLow : Fin (2 ^ n) → Bool)
    (f g : Fin (2 ^ n) → Int)
    (hg_low : ∀ s, isLow s = false → boolFourier n g s = 0)
    (htop_high : isLow ⟨2 ^ n - 1, Nat.sub_lt (Nat.pow_pos (by decide)) Nat.zero_lt_one⟩ = false) :
    (sumInt (2 ^ n) (fun s => boolFourier n f s * boolFourier n f s) =
      sumInt (2 ^ n) (fun s => if isLow s then boolFourier n f s * boolFourier n f s else 0) +
      sumInt (2 ^ n) (fun s => if isLow s then 0 else boolFourier n f s * boolFourier n f s)) ∧
    (sumInt (2 ^ n) (fun s => boolFourier n g s * boolFourier n (parityFn n) s) = 0) := by
  constructor
  · rw [← sumInt_add]
    apply sumInt_congr; intro s
    cases isLow s <;> simp
  · have hzero : ∀ s : Fin (2 ^ n), boolFourier n g s * boolFourier n (parityFn n) s = 0 := by
      intro s
      rw [parity_fourier_all_top_degree n s]
      by_cases htop : s.val = 2 ^ n - 1
      · have hfin : s = ⟨2 ^ n - 1, Nat.sub_lt (Nat.pow_pos (by decide)) Nat.zero_lt_one⟩ := Fin.ext htop
        rw [hfin, hg_low _ htop_high]; simp
      · rw [ite_eq_right htop]; simp
    rw [sumInt_congr (2 ^ n) _ _ hzero, sumInt_zero]

/-! ## Section 3: Universal n-Qubit Pauli Symplectic Commutation Algebra & Weight Triangle Inequality -/

/-- An n-qubit Pauli string (without phase) represented by its X- and Z-bitmasks on Fin n. -/
structure PauliStr (n : Nat) where
  xbit : Fin n → Bool
  zbit : Fin n → Bool

def pauliMul {n : Nat} (P Q : PauliStr n) : PauliStr n :=
  ⟨fun i => xor (P.xbit i) (Q.xbit i), fun i => xor (P.zbit i) (Q.zbit i)⟩

/-- Exact mod-2 symplectic inner product omega(P, Q) = sum_i (x_i z'_i + z_i x'_i) mod 2. -/
def sympParity : (n : Nat) → PauliStr n → PauliStr n → Bool
  | 0, _, _ => false
  | n + 1, P, Q =>
    let P' : PauliStr n := ⟨fun i => P.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩,
                            fun i => P.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩⟩
    let Q' : PauliStr n := ⟨fun i => Q.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩,
                            fun i => Q.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩⟩
    let last : Fin (n + 1) := ⟨n, Nat.lt_succ_self n⟩
    xor (sympParity n P' Q')
        (xor (P.xbit last && Q.zbit last) (P.zbit last && Q.xbit last))

/-- Exact Hamming/Pauli weight (number of non-identity qubits) of an n-qubit Pauli string. -/
def pauliWeight : (n : Nat) → PauliStr n → Nat
  | 0, _ => 0
  | n + 1, P =>
    let P' : PauliStr n := ⟨fun i => P.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩,
                            fun i => P.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩⟩
    let last : Fin (n + 1) := ⟨n, Nat.lt_succ_self n⟩
    pauliWeight n P' + (if P.xbit last || P.zbit last then 1 else 0)

/-- Theorem 4 (Universal n-Qubit Pauli Symplectic Commutation Laws & Weight Triangle Inequality):
    For EVERY qubit count n in Nat and ALL n-qubit Pauli strings P, Q, R:
    (i)   Self-commutation: sympParity n P P = false;
    (ii)  Symmetry: sympParity n P Q = sympParity n Q P;
    (iii) Bilinearity: sympParity n (pauliMul P Q) R = xor (sympParity n P R) (sympParity n Q R);
    (iv)  Weight triangle inequality: pauliWeight n (pauliMul P Q) <= pauliWeight n P + pauliWeight n Q! -/
theorem pauli_symplectic_and_weight_laws : ∀ (n : Nat) (P Q R : PauliStr n),
    sympParity n P P = false ∧
    sympParity n P Q = sympParity n Q P ∧
    sympParity n (pauliMul P Q) R = xor (sympParity n P R) (sympParity n Q R) ∧
    pauliWeight n (pauliMul P Q) ≤ pauliWeight n P + pauliWeight n Q
  | 0, _, _, _ => by simp [sympParity, pauliWeight]
  | n + 1, P, Q, R => by
    let P' : PauliStr n := ⟨fun i => P.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩,
                            fun i => P.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩⟩
    let Q' : PauliStr n := ⟨fun i => Q.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩,
                            fun i => Q.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩⟩
    let R' : PauliStr n := ⟨fun i => R.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩,
                            fun i => R.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩⟩
    rcases pauli_symplectic_and_weight_laws n P' Q' R' with ⟨hself, hsym, hbil, hwt⟩
    let last : Fin (n + 1) := ⟨n, Nat.lt_succ_self n⟩
    simp only [sympParity, pauliMul, pauliWeight]
    refine ⟨?_, ?_, ?_, ?_⟩
    · rw [hself]; cases P.xbit last <;> cases P.zbit last <;> rfl
    · rw [hsym]; cases P.xbit last <;> cases P.zbit last <;> cases Q.xbit last <;> cases Q.zbit last <;> rfl
    · have hmul_sub : (⟨fun i => xor (P.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (Q.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩),
                        fun i => xor (P.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (Q.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)⟩ : PauliStr n) =
                      pauliMul P' Q' := rfl
      rw [hmul_sub, hbil]
      cases sympParity n P' R' <;> cases sympParity n Q' R' <;>
      cases P.xbit last <;> cases P.zbit last <;> cases Q.xbit last <;> cases Q.zbit last <;>
      cases R.xbit last <;> cases R.zbit last <;> rfl
    · have hmul_sub : (⟨fun i => xor (P.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (Q.xbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩),
                        fun i => xor (P.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (Q.zbit ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)⟩ : PauliStr n) =
                      pauliMul P' Q' := rfl
      rw [hmul_sub]
      have hbit : ∀ a b c d : Bool,
          (if xor a c || xor b d then 1 else 0) ≤
          (if a || b then 1 else 0) + (if c || d then 1 else 0) := by
        intro a b c d; cases a <;> cases b <;> cases c <;> cases d <;> decide
      have hlast := hbit (P.xbit last) (P.zbit last) (Q.xbit last) (Q.zbit last)
      change pauliWeight n (pauliMul P' Q') + (if xor (P.xbit last) (Q.xbit last) || xor (P.zbit last) (Q.zbit last) then 1 else 0) ≤
             (pauliWeight n P' + (if P.xbit last || P.zbit last then 1 else 0)) +
             (pauliWeight n Q' + (if Q.xbit last || Q.zbit last then 1 else 0))
      omega

end PauliFourierCore
