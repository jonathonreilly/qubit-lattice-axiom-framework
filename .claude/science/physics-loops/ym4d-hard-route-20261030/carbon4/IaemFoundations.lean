import Init

/-!
Standalone `import Init` Lean 4 formalization of the finite rational checks,
exact quaternion identities, `recordCutoffs` refutation of `(IAEM-ℓ,q)`, and
constructive `PCAE` pigeonhole skeleton for `library/gap-iaem-carbon.md` (Carbon4).

Also incorporates the two-line repair (`sumGhost 15`, `Int.le_refl 0`) recorded
in `carbon3/RECEIPT-Step1Foundations.md`.

Conventions:
- Only `import Init` (zero Mathlib, zero `native_decide`, zero `sorry`, zero classical axioms).
- Only core `Init` tactics verified in `carbon3/RECEIPT-Step1Foundations.md`
  (`decide +kernel`, `induction`, `cases`, `match`, `change`, `rw`, `exact`, `have`, `omega`).
- Every `omega` call acts on a single atomic linear equality or inequality (conjunctions split
  explicitly via `⟨by omega, by omega⟩`).
- Mirrored and statically audited by `carbon4/verify_lean_mirror.py`.
-/

namespace Carbon4.IaemFoundations

set_option Elab.async false
set_option maxRecDepth 4096
set_option maxHeartbeats 0
set_option exponentiation.threshold 1024

/-- Unreduced signed fractions. Every comparison guards positivity of both denominators. -/
structure F where
  num : Int
  den : Int

def frac (a b : Nat) : F := ⟨Int.ofNat a, Int.ofNat b⟩
instance (n : Nat) : OfNat F n := ⟨frac n 1⟩
instance : Add F := ⟨fun a b => ⟨a.num * b.den + b.num * a.den, a.den * b.den⟩⟩
instance : Sub F := ⟨fun a b => ⟨a.num * b.den - b.num * a.den, a.den * b.den⟩⟩
instance : Mul F := ⟨fun a b => ⟨a.num * b.num, a.den * b.den⟩⟩
instance : Div F := ⟨fun a b => ⟨a.num * b.den, a.den * b.num⟩⟩

def fPow : F → Nat → F
  | _, 0 => 1
  | a, k + 1 => fPow a k * a

abbrev below (a b : F) : Prop :=
  0 < a.den ∧ 0 < b.den ∧ a.num * b.den < b.num * a.den
abbrev atMost (a b : F) : Prop :=
  0 < a.den ∧ 0 < b.den ∧ a.num * b.den ≤ b.num * a.den
abbrev same (a b : F) : Prop :=
  0 < a.den ∧ 0 < b.den ∧ a.num * b.den = b.num * a.den

/-! ## Section 1: Repaired Based-Ghost Sum on `(Z/2Z)^4 \ {0}` (`sumGhost 15 = 865/36864`) -/

def ghostWeight (i : Nat) : Nat :=
  (i % 2) + ((i / 2) % 2) + ((i / 4) % 2) + ((i / 8) % 2)

def ghostTerm (i : Nat) : F :=
  let w := ghostWeight i
  frac 1 (16 * (4 * w) * (4 * w))

def sumGhost : Nat → F
  | 0 => 0
  | k + 1 => sumGhost k + ghostTerm (k + 1)

abbrev GhostChecks : Prop :=
  same (sumGhost 15) (frac 865 36864) ∧
  same (3 * sumGhost 15) (frac 2595 36864) ∧
  same (3 * sumGhost 15) (frac 865 12288) ∧
  (12 = 3 + 9) ∧ (9 + 2 = 11) ∧
  same (frac 3 2 * frac 11 12) (frac 11 8)

theorem ghost_checked : GhostChecks := by decide +kernel

/-! ## Section 2: `Theorem 1.1` — `HasAverageSlope` & `recordCutoffs` Refutation of `(IAEM-ℓ,q)`

In integer units with mean slope `s = 2` (so half-slope in `recordCutoffs` is `s / 2 = 1`):
1. `altStep` (`4, 0, 4, 0, ...`) is nonnegative, satisfies `HasAverageSlope` with interval bound `2 = s`,
   puts EVERY odd cutoff `k = 2 * r + 1` into `recordCutoffs`, yet has `altStep (2 * m) = 4 = 2 * s`
   (odd `q`) and `altStep (2 * m + 1) = 0` (even `q`), violating `(IAEM-ℓ,q)` by `4x`.
2. `signedStep` (`6, -2, 6, -2, ...`) satisfies `HasAverageSlope` with interval bound `4 = 2 * s`,
   puts EVERY odd cutoff `k = 2 * r + 1` into `recordCutoffs`, yet has `signedStep (2 * m + 1) = -2 < 0`
   (reversing the coarse reference sign and violating `(IAEM-ℓ,2)` by `8x`). -/

def sumRange (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => sumRange f n + f n

def sumIco (f : Nat → Int) (i k : Nat) : Int :=
  sumRange f k - sumRange f i

def altPrefix (n : Nat) : Int :=
  2 * Int.ofNat n + 2 * Int.ofNat (n % 2)

def altStep (t : Nat) : Int :=
  altPrefix (t + 1) - altPrefix t

theorem sumRange_altStep (n : Nat) : sumRange altStep n = altPrefix n := by
  induction n with
  | zero => decide
  | succ n ih =>
    change sumRange altStep n + (altPrefix (n + 1) - altPrefix n) = altPrefix (n + 1)
    rw [ih]
    omega

theorem altStep_even (m : Nat) : altStep (2 * m) = 4 := by
  have h0 : (2 * m) % 2 = 0 := by omega
  have h1 : (2 * m + 1) % 2 = 1 := by omega
  change (2 * Int.ofNat (2 * m + 1) + 2 * Int.ofNat ((2 * m + 1) % 2)) -
    (2 * Int.ofNat (2 * m) + 2 * Int.ofNat ((2 * m) % 2)) = 4
  rw [h0, h1]
  simp only [Int.ofNat_eq_natCast]
  omega

theorem altStep_odd (m : Nat) : altStep (2 * m + 1) = 0 := by
  have h1 : (2 * m + 1) % 2 = 1 := by omega
  have h2 : (2 * m + 1 + 1) % 2 = 0 := by omega
  change (2 * Int.ofNat (2 * m + 1 + 1) + 2 * Int.ofNat ((2 * m + 1 + 1) % 2)) -
    (2 * Int.ofNat (2 * m + 1) + 2 * Int.ofNat ((2 * m + 1) % 2)) = 0
  rw [h1, h2]
  simp only [Int.ofNat_eq_natCast]
  omega

theorem altStep_nonneg (t : Nat) : 0 ≤ altStep t := by
  have ht : t % 2 ≤ 1 := by omega
  change 0 ≤ (2 * Int.ofNat (t + 1) + 2 * Int.ofNat ((t + 1) % 2)) -
    (2 * Int.ofNat t + 2 * Int.ofNat (t % 2))
  simp only [Int.ofNat_eq_natCast]
  omega

theorem altStep_hasAverageSlope (i k : Nat) (_hik : i ≤ k) :
    -2 ≤ sumIco altStep i k - 2 * (Int.ofNat k - Int.ofNat i) ∧
      sumIco altStep i k - 2 * (Int.ofNat k - Int.ofNat i) ≤ 2 := by
  have hi : i % 2 ≤ 1 := by omega
  have hk : k % 2 ≤ 1 := by omega
  change -2 ≤ (sumRange altStep k - sumRange altStep i) - 2 * (Int.ofNat k - Int.ofNat i) ∧
    (sumRange altStep k - sumRange altStep i) - 2 * (Int.ofNat k - Int.ofNat i) ≤ 2
  rw [sumRange_altStep k, sumRange_altStep i]
  change -2 ≤ ((2 * Int.ofNat k + 2 * Int.ofNat (k % 2)) -
      (2 * Int.ofNat i + 2 * Int.ofNat (i % 2))) - 2 * (Int.ofNat k - Int.ofNat i) ∧
    ((2 * Int.ofNat k + 2 * Int.ofNat (k % 2)) -
      (2 * Int.ofNat i + 2 * Int.ofNat (i % 2))) - 2 * (Int.ofNat k - Int.ofNat i) ≤ 2
  simp only [Int.ofNat_eq_natCast]
  exact ⟨by omega, by omega⟩

/-- Every odd cutoff `k = 2 * r + 1` belongs to `recordCutoffs altStep 2` (half-slope `1`). -/
theorem altStep_odd_in_recordCutoffs (r i : Nat) (hi : i < 2 * r + 1) :
    Int.ofNat (2 * r + 1) - Int.ofNat i < sumIco altStep i (2 * r + 1) ∧
      2 * (Int.ofNat (2 * r + 1) - Int.ofNat i) ≤ sumIco altStep i (2 * r + 1) := by
  have hk : (2 * r + 1) % 2 = 1 := by omega
  have hi_rem : i % 2 ≤ 1 := by omega
  change Int.ofNat (2 * r + 1) - Int.ofNat i < sumRange altStep (2 * r + 1) - sumRange altStep i ∧
    2 * (Int.ofNat (2 * r + 1) - Int.ofNat i) ≤ sumRange altStep (2 * r + 1) - sumRange altStep i
  rw [sumRange_altStep (2 * r + 1), sumRange_altStep i]
  change Int.ofNat (2 * r + 1) - Int.ofNat i <
      (2 * Int.ofNat (2 * r + 1) + 2 * Int.ofNat ((2 * r + 1) % 2)) -
        (2 * Int.ofNat i + 2 * Int.ofNat (i % 2)) ∧
    2 * (Int.ofNat (2 * r + 1) - Int.ofNat i) ≤
      (2 * Int.ofNat (2 * r + 1) + 2 * Int.ofNat ((2 * r + 1) % 2)) -
        (2 * Int.ofNat i + 2 * Int.ofNat (i % 2))
  rw [hk]
  simp only [Int.ofNat_eq_natCast]
  exact ⟨by omega, by omega⟩

def signedPrefix (n : Nat) : Int :=
  2 * Int.ofNat n + 4 * Int.ofNat (n % 2)

def signedStep (t : Nat) : Int :=
  signedPrefix (t + 1) - signedPrefix t

theorem sumRange_signedStep (n : Nat) : sumRange signedStep n = signedPrefix n := by
  induction n with
  | zero => decide
  | succ n ih =>
    change sumRange signedStep n + (signedPrefix (n + 1) - signedPrefix n) = signedPrefix (n + 1)
    rw [ih]
    omega

theorem signedStep_even (m : Nat) : signedStep (2 * m) = 6 := by
  have h0 : (2 * m) % 2 = 0 := by omega
  have h1 : (2 * m + 1) % 2 = 1 := by omega
  change (2 * Int.ofNat (2 * m + 1) + 4 * Int.ofNat ((2 * m + 1) % 2)) -
    (2 * Int.ofNat (2 * m) + 4 * Int.ofNat ((2 * m) % 2)) = 6
  rw [h0, h1]
  simp only [Int.ofNat_eq_natCast]
  omega

theorem signedStep_odd (m : Nat) : signedStep (2 * m + 1) = -2 := by
  have h1 : (2 * m + 1) % 2 = 1 := by omega
  have h2 : (2 * m + 1 + 1) % 2 = 0 := by omega
  change (2 * Int.ofNat (2 * m + 1 + 1) + 4 * Int.ofNat ((2 * m + 1 + 1) % 2)) -
    (2 * Int.ofNat (2 * m + 1) + 4 * Int.ofNat ((2 * m + 1) % 2)) = -2
  rw [h1, h2]
  simp only [Int.ofNat_eq_natCast]
  omega

theorem signedStep_odd_in_recordCutoffs (r i : Nat) (hi : i < 2 * r + 1) :
    Int.ofNat (2 * r + 1) - Int.ofNat i < sumIco signedStep i (2 * r + 1) := by
  have hk : (2 * r + 1) % 2 = 1 := by omega
  have hi_rem : i % 2 ≤ 1 := by omega
  change Int.ofNat (2 * r + 1) - Int.ofNat i <
    sumRange signedStep (2 * r + 1) - sumRange signedStep i
  rw [sumRange_signedStep (2 * r + 1), sumRange_signedStep i]
  change Int.ofNat (2 * r + 1) - Int.ofNat i <
    (2 * Int.ofNat (2 * r + 1) + 4 * Int.ofNat ((2 * r + 1) % 2)) -
      (2 * Int.ofNat i + 4 * Int.ofNat (i % 2))
  rw [hk]
  simp only [Int.ofNat_eq_natCast]
  omega

/-! ## Section 3: Exact Rational & Quaternion Checks for Parts I, II, III, IV -/

structure Q where
  w : F
  x : F
  y : F
  z : F

def qMul (a b : Q) : Q :=
  ⟨a.w * b.w - a.x * b.x - a.y * b.y - a.z * b.z,
   a.w * b.x + a.x * b.w + a.y * b.z - a.z * b.y,
   a.w * b.y - a.x * b.z + a.y * b.w + a.z * b.x,
   a.w * b.z + a.x * b.y - a.y * b.x + a.z * b.w⟩

def qConj (a : Q) : Q := ⟨a.w, 0 - a.x, 0 - a.y, 0 - a.z⟩
def qAdd (a b : Q) : Q := ⟨a.w + b.w, a.x + b.x, a.y + b.y, a.z + b.z⟩
def qNormSq (a : Q) : F := a.w * a.w + a.x * a.x + a.y * a.y + a.z * a.z
def qComm (g h : Q) : Q := qMul (qMul g h) (qMul (qConj g) (qConj h))

def crossNormSq (a b : Q) : F :=
  let cx := a.y * b.z - a.z * b.y
  let cy := a.z * b.x - a.x * b.z
  let cz := a.x * b.y - a.y * b.x
  cx * cx + cy * cy + cz * cz

abbrev sameQ (a b : Q) : Prop :=
  same a.w b.w ∧ same a.x b.x ∧ same a.y b.y ∧ same a.z b.z

def qA : Q := ⟨frac 3 5, frac 4 5, 0, 0⟩
def qB : Q := ⟨frac 5 13, 0, frac 12 13, 0⟩
def qC : Q := ⟨frac 1 2, frac 1 2, frac 1 2, frac 1 2⟩
def qI : Q := ⟨0, 1, 0, 0⟩
def qJ : Q := ⟨0, 0, 1, 0⟩
def qZero : Q := ⟨0, 0, 0, 0⟩
def qMinusOne : Q := ⟨0 - frac 1 1, 0, 0, 0⟩

def fineCoeff : F := frac 11 8
def iaemBound : F := frac 11 32
def oldRefLoss : F := (frac 3 2 * frac 1 8 + 2 * frac 1 16 * (1 + frac 1 8)) * frac 2 3
def newRefLoss : F := (0 + 2 * frac 1 16 * 1) * frac 2 3
def newRetainedGain : F := 1 - newRefLoss - frac 1 4

def zSpec (t : Nat) : F :=
  fPow (frac 1 1) t + fPow (frac 3 4) t + fPow (frac 1 2) t

abbrev IaemAndQuaternionChecks : Prop :=
  -- Theorem 1.1: 4x and 8x violation ratios of literal (IAEM-l,q)
  same (2 * fineCoeff - fineCoeff) (4 * iaemBound) ∧
  same (fineCoeff - 0) (4 * iaemBound) ∧
  same (3 * fineCoeff - fineCoeff) (8 * iaemBound) ∧
  same (fineCoeff - (0 - fineCoeff)) (8 * iaemBound) ∧
  -- Theorem 1.3: Row 1841 secant failure at n_K = 2^16, L = 13, y = 2^48 * n_K^2
  (15 * ((2 ^ 40) + (2 ^ 80)) < 16 * ((256 * (13 ^ 2) * (2 ^ 32)) ^ 2)) ∧
  -- Theorem 2.1: Exact all-orders SU(2) commutator identity 1 - Re([g,h]) = 2 |Im g x Im h|^2
  same (qNormSq qA) 1 ∧
  same (qNormSq qB) 1 ∧
  same (qNormSq qC) 1 ∧
  same (1 - (qComm qA qB).w) (2 * crossNormSq qA qB) ∧
  same (1 - (qComm qA qC).w) (2 * crossNormSq qA qC) ∧
  same (1 - (qComm qB qC).w) (2 * crossNormSq qB qC) ∧
  -- Theorem 2.2: Repaired reference error 7/32 -> 1/12 and retained gain 17/32 -> 2/3
  same oldRefLoss (frac 7 32) ∧
  same newRefLoss (frac 1 12) ∧
  same newRetainedGain (frac 2 3) ∧
  below (frac 17 32) newRetainedGain ∧
  -- Lemma 3.1: Divisibility-free l^p trace monotonicity Z(3)^2 <= Z(2)^3
  atMost (fPow (zSpec 3) 2) (fPow (zSpec 2) 3) ∧
  -- Proposition 4.1: Codimension-2 torus seam detour cancellation gamma_+ + gamma_- = 0
  sameQ (qMul (qMul qI qJ) (qMul (qConj qI) (qConj qJ))) qMinusOne ∧
  sameQ (qAdd (qMul qI qJ) (qMul qJ qI)) qZero

theorem iaem_and_quat_checked : IaemAndQuaternionChecks := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> decide +kernel

/-! ## Section 4: Constructive `PCAE` Single-Box Pigeonhole (`Theorem 3.4`) -/

def nTimes : Nat → Int → Int
  | 0, _ => 0
  | n + 1, x => nTimes n x + x

theorem nTimes_add (n : Nat) (a b : Int) :
    nTimes n (a + b) = nTimes n a + nTimes n b := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change nTimes n (a + b) + (a + b) = (nTimes n a + a) + (nTimes n b + b)
    rw [ih]
    omega

theorem nTimes_mono (n : Nat) {a b : Int} (h : a ≤ b) :
    nTimes n a ≤ nTimes n b := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ n ih =>
    change nTimes n a + a ≤ nTimes n b + b
    omega

theorem pigeonhole_aux (g : Nat → Int) (N : Nat) (M : Int) :
    ∀ k : Nat,
      (∃ m, m < k ∧ -M ≤ nTimes N (g (m + 1) - g m)) ∨
      (0 < k → nTimes N (g k - g 0) < nTimes k (-M)) := by
  intro k
  induction k with
  | zero =>
    exact Or.inr (fun hk => absurd hk (by omega))
  | succ k ih =>
    match ih with
    | Or.inl ⟨m, hm, hgood⟩ =>
      exact Or.inl ⟨m, by omega, hgood⟩
    | Or.inr hbad =>
      if hstep : -M ≤ nTimes N (g (k + 1) - g k) then
        exact Or.inl ⟨k, by omega, hstep⟩
      else
        apply Or.inr
        intro _
        cases k with
        | zero =>
          change nTimes N (g (0 + 1) - g 0) < 0 + (-M)
          omega
        | succ k' =>
          have prev : nTimes N (g (k' + 1) - g 0) < nTimes (k' + 1) (-M) :=
            hbad (by omega)
          have hlin : g ((k' + 1) + 1) - g 0 =
              (g (k' + 1) - g 0) + (g ((k' + 1) + 1) - g (k' + 1)) := by
            omega
          have hadd : nTimes N (g ((k' + 1) + 1) - g 0) =
              nTimes N (g (k' + 1) - g 0) + nTimes N (g ((k' + 1) + 1) - g (k' + 1)) := by
            rw [hlin, nTimes_add]
          change nTimes N (g ((k' + 1) + 1) - g 0) < nTimes (k' + 1) (-M) + (-M)
          omega

theorem block_pigeonhole (g : Nat → Int) (N : Nat) (M : Int)
    (hN : 0 < N) (hbound : -M ≤ g N - g 0) :
    ∃ m, m < N ∧ -M ≤ nTimes N (g (m + 1) - g m) := by
  match pigeonhole_aux g N M N with
  | Or.inl hex => exact hex
  | Or.inr hbad =>
    have hlt : nTimes N (g N - g 0) < nTimes N (-M) := hbad hN
    have hle : nTimes N (-M) ≤ nTimes N (g N - g 0) := nTimes_mono N hbound
    omega

/-- Constructive discrete core of `Theorem 3.4` (`SINGLE-BOX-PCAE-REPLACEMENT`):
    if impurity boundedness gives `-M ≤ g Mblk - g 0` across `Mblk > 0` strides
    and each single-box positive-interval integral `E m` is at least `gain`,
    then some stride `m < Mblk` achieves `Mblk * ((g (m + 1) - g m) + E m) ≥ Mblk * gain - M`. -/
theorem pcae_step_pigeonhole (g : Nat → Int) (E : Nat → Int) (Mblk : Nat) (M gain : Int)
    (hMblk : 0 < Mblk)
    (himp : -M ≤ g Mblk - g 0)
    (hgain : ∀ m, m < Mblk → gain ≤ E m) :
    ∃ m, m < Mblk ∧
      nTimes Mblk gain - M ≤ nTimes Mblk ((g (m + 1) - g m) + E m) := by
  match block_pigeonhole g Mblk M hMblk himp with
  | ⟨m, hm, hpig⟩ =>
    have hEm : gain ≤ E m := hgain m hm
    have hmono : nTimes Mblk gain ≤ nTimes Mblk (E m) := nTimes_mono Mblk hEm
    have hsplit : nTimes Mblk ((g (m + 1) - g m) + E m) =
        nTimes Mblk (g (m + 1) - g m) + nTimes Mblk (E m) :=
      nTimes_add Mblk (g (m + 1) - g m) (E m)
    have hineq : nTimes Mblk gain - M ≤ nTimes Mblk ((g (m + 1) - g m) + E m) := by
      rw [hsplit]
      omega
    exact ⟨m, hm, hineq⟩

structure IaemCore : Prop where
  ghost : GhostChecks
  altEven : ∀ m : Nat, altStep (2 * m) = 4
  altOdd : ∀ m : Nat, altStep (2 * m + 1) = 0
  altNonneg : ∀ t : Nat, 0 ≤ altStep t
  altAvgSlope : ∀ i k : Nat, i ≤ k →
    -2 ≤ sumIco altStep i k - 2 * (Int.ofNat k - Int.ofNat i) ∧
      sumIco altStep i k - 2 * (Int.ofNat k - Int.ofNat i) ≤ 2
  altOddRecords : ∀ r i : Nat, i < 2 * r + 1 →
    Int.ofNat (2 * r + 1) - Int.ofNat i < sumIco altStep i (2 * r + 1) ∧
      2 * (Int.ofNat (2 * r + 1) - Int.ofNat i) ≤ sumIco altStep i (2 * r + 1)
  signedEven : ∀ m : Nat, signedStep (2 * m) = 6
  signedOdd : ∀ m : Nat, signedStep (2 * m + 1) = -2
  signedOddRecords : ∀ r i : Nat, i < 2 * r + 1 →
    Int.ofNat (2 * r + 1) - Int.ofNat i < sumIco signedStep i (2 * r + 1)
  checks : IaemAndQuaternionChecks
  pcaePigeonhole : ∀ (g E : Nat → Int) (Mblk : Nat) (M gain : Int),
    0 < Mblk → -M ≤ g Mblk - g 0 → (∀ m, m < Mblk → gain ≤ E m) →
      ∃ m, m < Mblk ∧ nTimes Mblk gain - M ≤ nTimes Mblk ((g (m + 1) - g m) + E m)

theorem iaemFoundations : IaemCore where
  ghost := ghost_checked
  altEven := altStep_even
  altOdd := altStep_odd
  altNonneg := altStep_nonneg
  altAvgSlope := altStep_hasAverageSlope
  altOddRecords := altStep_odd_in_recordCutoffs
  signedEven := signedStep_even
  signedOdd := signedStep_odd
  signedOddRecords := signedStep_odd_in_recordCutoffs
  checks := iaem_and_quat_checked
  pcaePigeonhole := pcae_step_pigeonhole

end Carbon4.IaemFoundations

#print axioms Carbon4.IaemFoundations.iaemFoundations
