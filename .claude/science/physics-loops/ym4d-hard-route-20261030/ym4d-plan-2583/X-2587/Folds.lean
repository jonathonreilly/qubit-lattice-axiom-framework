import Std

-- For a shared bit or two fresh bits, pass through the same binary
-- symmetric channels. The denominator for each entry here is 64.
def wt (s y : Bool) : Nat := if s = y then 3 else 1
def shared (x y : Bool) : Nat :=
  2 * (wt true x * wt true y + wt false x * wt false y)
def fresh (x y : Bool) : Nat :=
  (wt true x + wt false x) * (wt true y + wt false y)

theorem hidden : (∀ x : Bool, shared x true + shared x false = 32 ∧
    fresh x true + fresh x false = 32 ∧
    shared true x + shared false x = 32 ∧ fresh true x + fresh false x = 32) ∧
    shared true true = 20 ∧ fresh true true = 16 ∧
    shared false true = 12 ∧ fresh false true = 16 := by decide +kernel
#print axioms hidden

-- Eliminate a seam term on one axis, regardless of the other axes.
theorem cancelTurns (bulk seam two four : Int)
    (h : two = bulk + 2 * seam) (g : four = bulk + 4 * seam) :
    2 * two - four = bulk := by omega
#print axioms cancelTurns

theorem oneAxisCost (lo hi two four : Int)
    (a : lo ≤ two) (b : two ≤ hi) (c : lo ≤ four) (d : four ≤ hi) :
    2 * lo - hi ≤ 2 * two - four ∧ 2 * two - four ≤ 2 * hi - lo := by omega
#print axioms oneAxisCost

theorem fourAxes :
    (2+1 : Nat)^4 = 81 ∧ (2:Nat)^4 = 16 ∧
    2 * 16 < 40 ∧ 4 * 2 * 16 < 1000 * 40 := by decide +kernel
#print axioms fourAxes
