import Init

/- Kernel-checked finite and inductive lemmas for FINISH row 2068
   (`library/gap-p4-slab-carbon.md`).
   Toolchain target: Lean 4.36.0, `Init` only, no `native_decide`, all binder types annotated. -/

set_option autoImplicit false

namespace P4SlabCarbon

/-- Integer quaternion for the Weyl flat-connection certificate (Proposition 2.1). -/
structure Quat where
  r : Int
  i : Int
  j : Int
  k : Int
  deriving DecidableEq

def qMul (a : Quat) (b : Quat) : Quat :=
  ⟨a.r * b.r - a.i * b.i - a.j * b.j - a.k * b.k,
   a.r * b.i + a.i * b.r + a.j * b.k - a.k * b.j,
   a.r * b.j - a.i * b.k + a.j * b.r + a.k * b.i,
   a.r * b.k + a.i * b.j - a.j * b.i + a.k * b.r⟩

/-- Truncated rational Taylor jet at orders 0, 1, 2 in E. -/
structure Jet where
  c0 : Rat
  c1 : Rat
  c2 : Rat
  deriving DecidableEq

def jetConst (x : Rat) : Jet := ⟨x, 0, 0⟩

instance : Add Jet where
  add := fun (a : Jet) (b : Jet) => ⟨a.c0 + b.c0, a.c1 + b.c1, a.c2 + b.c2⟩

instance : Sub Jet where
  sub := fun (a : Jet) (b : Jet) => ⟨a.c0 - b.c0, a.c1 - b.c1, a.c2 - b.c2⟩

instance : Mul Jet where
  mul := fun (a : Jet) (b : Jet) =>
    ⟨a.c0 * b.c0,
     a.c0 * b.c1 + a.c1 * b.c0,
     a.c0 * b.c2 + a.c1 * b.c1 + a.c2 * b.c0⟩

/-- Quaternion valued in degree-2 rational E-jets. -/
structure QuatJet where
  r : Jet
  i : Jet
  j : Jet
  k : Jet
  deriving DecidableEq

def qjMul (a : QuatJet) (b : QuatJet) : QuatJet :=
  ⟨a.r * b.r - a.i * b.i - a.j * b.j - a.k * b.k,
   a.r * b.i + a.i * b.r + a.j * b.k - a.k * b.j,
   a.r * b.j - a.i * b.k + a.j * b.r + a.k * b.i,
   a.r * b.k + a.i * b.j - a.j * b.i + a.k * b.r⟩

def expHalfEH : QuatJet :=
  ⟨⟨1, 0, -1/8⟩, ⟨0, 1/2, 0⟩, jetConst 0, jetConst 0⟩

def weylJ : QuatJet :=
  ⟨jetConst 0, jetConst 0, jetConst 1, jetConst 0⟩

def weylJInv : QuatJet :=
  ⟨jetConst 0, jetConst 0, jetConst (-1), jetConst 0⟩

/-- Proposition 2.1: Weyl conjugation flips H = i -> -i and makes the top s-plaquette flat. -/
theorem weylFlatConnection :
    qMul ⟨0, 0, 1, 0⟩ ⟨0, 0, -1, 0⟩ = ⟨1, 0, 0, 0⟩ ∧
    qMul ⟨0, 0, 1, 0⟩ (qMul ⟨0, 1, 0, 0⟩ ⟨0, 0, -1, 0⟩) = ⟨0, -1, 0, 0⟩ ∧
    qjMul (qjMul weylJ expHalfEH) (qjMul weylJInv expHalfEH) =
      ⟨jetConst 1, jetConst 0, jetConst 0, jetConst 0⟩ := by
  decide +kernel

/-- Anchor layer sum: 3 * sum_{j=0}^{N-1} (2j + 1 - N)^2 = N * (N^2 - 1), and 1-loop T_2^3 data. -/
def anchorSumScaled (n : Nat) : Int :=
  ((List.range n).map fun (j : Nat) =>
    let d : Int := (2 : Int) * Int.ofNat j + (1 : Int) - Int.ofNat n
    d * d).sum

theorem anchorAndUnitSlab :
    ((List.range 32).all fun (k : Nat) =>
      let n : Nat := k + 1
      let nInt : Int := Int.ofNat n
      (3 : Int) * anchorSumScaled n == nInt * (nInt * nInt - (1 : Int))) = true ∧
    ((-7/6 : Rat) - 2 * (3 * (1/4) + 3 * (1/8) + (1/12))) / 8 = -43/96 ∧
    (-28606381/38784480 : Rat) < -1021499/1441440 ∧
    (-1021499/1441440 : Rat) < -1079/1680 ∧
    (-1079/1680 : Rat) < -43/96 ∧
    (-43/96 : Rat) < 0 := by
  decide +kernel

/-- Explicit rational list sum (independent of List.sum typeclasses). -/
def sumRat : List Rat → Rat
  | [] => (0 : Rat)
  | (x : Rat) :: (xs : List Rat) => x + sumRat xs

/-- Theorem 3.3: sharpened L=2 wall fraction and J-step geometric telescoping. -/
def geomWallSum (lFac : Nat) (jSteps : Nat) : Rat :=
  sumRat ((List.range jSteps).map fun (idx : Nat) =>
    let m : Nat := idx + 1
    ((lFac - 1 : Nat) : Rat) / ((lFac : Rat) ^ (jSteps + 1 - m)))

theorem wallTelescopingAndMargins :
    (2 : Rat) * (1/3 + 1/81) = 56/81 ∧
    (9/44 : Rat) / (2 * (56/81)) = 729/4928 ∧
    (1 : Rat) - 729/4928 = 4199/4928 ∧
    (4199/4928 : Rat) - 2/3 = 2741/14784 ∧
    (17/132 : Rat) < 11/60 ∧
    (11/60 : Rat) < 2741/14784 ∧
    (([2, 3, 13] : List Nat).all fun (lFac : Nat) =>
      ([1, 2, 3, 4, 5, 6] : List Nat).all fun (jSteps : Nat) =>
        decide (geomWallSum lFac jSteps = (1 : Rat) - 1 / ((lFac : Rat) ^ jSteps))) = true := by
  decide +kernel

/-- Theorem 4.1 (C12/C15): carry exponent 4/(2/3 + eta) - 6 = -18*eta/(2 + 3*eta) < 0 and q = 13^3. -/
def carryExp (eta : Rat) : Rat :=
  (4 : Rat) / (2/3 + eta) - 6

theorem cubicConsumerCarryBudget :
    13 ^ 3 = 2197 ∧
    256 ≤ 13 ^ 3 ∧
    ((2197 - 1 : Rat) / 162) + ((2197 - 1 : Rat) / 162) = (2197 - 1 : Rat) / 81 ∧
    carryExp (1/3) = -2 ∧
    carryExp (2741/14784) = -5482/4199 ∧
    (-5482/4199 : Rat) < -1 ∧
    carryExp (17/132) = -34/35 ∧
    (-34/35 : Rat) < 0 ∧
    carryExp (5/132) = -10/31 ∧
    (-10/31 : Rat) < 0 := by
  decide +kernel

/-- Universal stopped-recurrence induction and C12 even-side rounding (Theorem 4.1). -/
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

#print axioms weylFlatConnection
#print axioms anchorAndUnitSlab
#print axioms wallTelescopingAndMargins
#print axioms cubicConsumerCarryBudget
#print axioms maxInt_spec
#print axioms stoppedRecurrenceStep
#print axioms stoppedRecurrenceIter
#print axioms c12EvenSide

end P4SlabCarbon
