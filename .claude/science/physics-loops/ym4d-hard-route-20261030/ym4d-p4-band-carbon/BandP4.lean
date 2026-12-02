import Init

/- Kernel-checked finite and inductive lemmas for FINISH row 2078
   (`library/gap-p4-band-carbon.md`).
   Toolchain target: Lean 4.36.0, `Init` only, no `native_decide`, all binder types annotated. -/

set_option autoImplicit false

namespace BandP4Carbon

/-- Explicit rational list sum (uses no library sum typeclasses). -/
def sumRat : List Rat → Rat
  | [] => (0 : Rat)
  | (x : Rat) :: (xs : List Rat) => x + sumRat xs

/-- Scaled multi-slab Weyl classical sum:
    sum_{r=0}^{M-1} ((2r - M)^2 + (2r + 2 - M)^2) = 4 * sum [(r - M/2)^2 + (r + 1 - M/2)^2]. -/
def multiSlabSum4 (mSlabs : Nat) : Int :=
  (List.range mSlabs).foldl (fun (acc : Int) (r : Nat) =>
    let mInt : Int := Int.ofNat mSlabs
    let rInt : Int := Int.ofNat r
    let d1 : Int := 2 * rInt - mInt
    let d2 : Int := 2 * rInt + 2 - mInt
    acc + d1 * d1 + d2 * d2) 0

/-- Proposition 2.1 and Theorem 3.1: multi-slab Weyl classical limit (M^2 + 2)/6
    and exact factor-of-2 one-wall vs two-wall chain-rule identity. -/
theorem multiSlabWeylAndOneWall :
    multiSlabSum4 1 = 2 ∧
    multiSlabSum4 2 = 8 ∧
    multiSlabSum4 4 = 48 ∧
    ((List.range 32).all (fun (idx : Nat) =>
      let m : Nat := idx + 1
      let mInt : Int := Int.ofNat m
      decide (3 * multiSlabSum4 m = 2 * mInt * (mInt * mInt + 2)))) = true ∧
    ((1 * 1 + 2 : Rat) / 6 = 1 / 2) ∧
    ((2 * 2 + 2 : Rat) / 6 = 1) ∧
    ((4 * 4 + 2 : Rat) / 6 = 3) ∧
    ((1 : Rat) = 2 * (1/4 + 1/4)) := by
  decide +kernel

/-- Scaled internal-plane speed-square sum:
    sum_{k=1}^{N_t - 1} (2k - N_t)^2 = 4 * sum_{k=1}^{N_t - 1} (k - N_t/2)^2. -/
def internalSpeedSum4 (nT : Nat) : Int :=
  (List.range (nT - 1)).foldl (fun (acc : Int) (idx : Nat) =>
    let k : Nat := idx + 1
    let v : Int := 2 * Int.ofNat k - Int.ofNat nT
    acc + v * v) 0

/-- Theorem 2.2: internal speed sum 3 * sum (2k - N_t)^2 = N_t * (N_t - 1) * (N_t - 2)
    and rough-pin magnetic coefficient (N_t - 1)*(N_t - 2)/36. -/
theorem roughPinMagneticInflation :
    internalSpeedSum4 2 = 0 ∧
    internalSpeedSum4 3 = 2 ∧
    internalSpeedSum4 4 = 8 ∧
    ((List.range 30).all (fun (idx : Nat) =>
      let nT : Nat := idx + 2
      let nInt : Int := Int.ofNat nT
      decide (3 * internalSpeedSum4 nT = nInt * (nInt - 1) * (nInt - 2)))) = true ∧
    ((4 : Rat) * (1 / 12) * (1 / 12) = 1 / 36) := by
  decide +kernel

/-- Theorem 2.2: for every transverse period p2 = 2*q + r >= 2 (r in {0, 1}),
    at least 2/3 of the p2 rows carry holonomy plus or minus j. -/
theorem evenRowPlaquetteCount (q : Nat) (r : Nat) (hr : r ≤ 1) (hp : 2 ≤ 2 * q + r) :
    2 * (2 * q + r) ≤ 3 * (2 * q) := by
  omega

/-- Theorem 4.1: Frullani UV-cutoff step sum and rational margins at m = 0 and m = 1. -/
def frullaniTailSum (lFac : Nat) (jSteps : Nat) : Rat :=
  sumRat ((List.range jSteps).map (fun (m : Nat) =>
    (9 * ((lFac - 1 : Nat) : Rat)) / (44 * ((lFac : Rat) ^ (m + 1)))))

theorem frullaniZeroWallLossBounds :
    (2 : Rat) * (1/3 + 1/81) = 56/81 ∧
    (1 : Rat) - (9/88 : Rat) / (56/81) = 4199/4928 ∧
    (4199/4928 : Rat) - 2/3 = 2741/14784 ∧
    (11/60 : Rat) < 2741/14784 ∧
    (1 : Rat) - (9/176 : Rat) / (56/81) = 9127/9856 ∧
    (37/40 : Rat) < 9127/9856 ∧
    (9127/9856 : Rat) - 2/3 = 7669/29568 ∧
    (1/4 : Rat) < 7669/29568 ∧
    (([2, 3, 13] : List Nat).all (fun (lFac : Nat) =>
      ([1, 2, 3, 4, 5, 6] : List Nat).all (fun (jSteps : Nat) =>
        decide (frullaniTailSum lFac jSteps =
          (9/44 : Rat) * ((1 : Rat) - 1 / ((lFac : Rat) ^ jSteps)))))) = true := by
  decide +kernel

/-- Theorem 5.1 and Theorem 5.2: four-step spectral purity telescope budgets at q = 256
    and q = 13^3 = 2197, and Form-A carry exponent 4 / (2/3 + eta) - 6 < 0. -/
def carryExp (eta : Rat) : Rat :=
  (4 : Rat) / (2/3 + eta) - 6

theorem dualSectorExitAndCarry :
    (1 : Rat) + 1/256 + 1/(256 ^ 2) + 1/(256 ^ 3) = 16843009/16777216 ∧
    (16843009/16777216 : Rat) < (256 - 1 : Rat) / 162 ∧
    ((256 - 1 : Rat) / 162 = 85/54) ∧
    13 ^ 3 = 2197 ∧
    256 ≤ 13 ^ 3 ∧
    (1 : Rat) + 1/2197 + 1/(2197 ^ 2) + 1/(2197 ^ 3) < 2 ∧
    (2 : Rat) < (2197 - 1 : Rat) / 162 ∧
    ((2197 - 1 : Rat) / 162 = 122/9) ∧
    carryExp (1/3) = -2 ∧
    carryExp (7669/29568) = -15338/9127 ∧
    (-15338/9127 : Rat) < -1 ∧
    carryExp (2741/14784) = -5482/4199 ∧
    (-5482/4199 : Rat) < -1 ∧
    carryExp (1/12) = -2/3 ∧
    (-2/3 : Rat) < 0 := by
  decide +kernel

/-- Universal stopped-recurrence induction and C12 even-side rounding (Theorem 5.2). -/
def maxInt (a : Int) (b : Int) : Int :=
  if a ≤ b then b else a

theorem maxInt_spec (a : Int) (b : Int) :
    (b ≤ a ∧ maxInt a b = a) ∨ (a ≤ b ∧ maxInt a b = b) := by
  unfold maxInt
  by_cases h : a ≤ b
  · exact Or.inr ⟨h, if_pos h⟩
  · exact Or.inl ⟨by omega, if_neg h⟩

theorem stoppedRecurrenceStep (hExit : Int) (delta : Int) (hPrev : Int) (hNext : Int) (b : Int)
    (hStep : hNext ≤ maxInt hExit (hPrev - delta))
    (hInd : hPrev ≤ maxInt hExit b)
    (hPos : 0 ≤ delta) :
    hNext ≤ maxInt hExit (b - delta) := by
  cases maxInt_spec hExit (hPrev - delta) with
  | inl hs =>
    cases maxInt_spec hExit (b - delta) with
    | inl hg =>
      have e1 : maxInt hExit (hPrev - delta) = hExit := hs.2
      have e2 : maxInt hExit (b - delta) = hExit := hg.2
      omega
    | inr hg =>
      have e1 : maxInt hExit (hPrev - delta) = hExit := hs.2
      have e2 : maxInt hExit (b - delta) = b - delta := hg.2
      have g1 : hExit ≤ b - delta := hg.1
      omega
  | inr hs =>
    cases maxInt_spec hExit b with
    | inl hi =>
      have e1 : maxInt hExit (hPrev - delta) = hPrev - delta := hs.2
      have s1 : hExit ≤ hPrev - delta := hs.1
      have e2 : maxInt hExit b = hExit := hi.2
      cases maxInt_spec hExit (b - delta) with
      | inl hg =>
        have e3 : maxInt hExit (b - delta) = hExit := hg.2
        omega
      | inr hg =>
        have e3 : maxInt hExit (b - delta) = b - delta := hg.2
        have g1 : hExit ≤ b - delta := hg.1
        omega
    | inr hi =>
      have e1 : maxInt hExit (hPrev - delta) = hPrev - delta := hs.2
      have e2 : maxInt hExit b = b := hi.2
      cases maxInt_spec hExit (b - delta) with
      | inl hg =>
        have e3 : maxInt hExit (b - delta) = hExit := hg.2
        have g1 : b - delta ≤ hExit := hg.1
        omega
      | inr hg =>
        have e3 : maxInt hExit (b - delta) = b - delta := hg.2
        omega

def subSteps (delta : Int) : Nat → Int → Int
  | 0, b => b
  | m + 1, b => subSteps delta m b - delta

def iterMax (f : Nat → Int) (hExit : Int) (delta : Int) (h0 : Int) : Nat → Prop
  | 0 => f 0 ≤ maxInt hExit h0
  | m + 1 => iterMax f hExit delta h0 m ∧ f (m + 1) ≤ maxInt hExit (f m - delta)

theorem stoppedRecurrenceIter (f : Nat → Int) (hExit : Int) (delta : Int) (h0 : Int)
    (hPos : 0 ≤ delta) :
    ∀ (m : Nat), iterMax f hExit delta h0 m →
      f m ≤ maxInt hExit (subSteps delta m h0)
  | 0, h0_step => h0_step
  | m + 1, ⟨hm, hnext⟩ =>
      stoppedRecurrenceStep hExit delta (f m) (f (m + 1)) (subSteps delta m h0)
        hnext (stoppedRecurrenceIter f hExit delta h0 hPos m hm) hPos

theorem c12EvenSide (k : Nat) (hk : 1 ≤ k) :
    0 < 2 * k ∧ (2 * k) % 2 = 0 ∧ 2 ≤ 2 * k := by
  omega

#print axioms multiSlabWeylAndOneWall
#print axioms roughPinMagneticInflation
#print axioms evenRowPlaquetteCount
#print axioms frullaniZeroWallLossBounds
#print axioms dualSectorExitAndCarry
#print axioms maxInt_spec
#print axioms stoppedRecurrenceStep
#print axioms stoppedRecurrenceIter
#print axioms c12EvenSide

end BandP4Carbon
