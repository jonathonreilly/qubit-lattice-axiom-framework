import Init

-- On replay the Lean 4.36.0 kernel checks the six inclusion-exclusion
-- evaluations, Haar moment products, the rational bounds on the cube
-- root, the three cost intervals and the endpoint comparisons.
-- The arithmetic takes the cycle formula and Bessel recurrence from
-- the written proof. The Wilson integral and the cubic inequality
-- are outside the statements in this file.

namespace Seed1D

private def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

private def chooseNat (n k : Nat) : Nat :=
  if k ≤ n then fact n / (fact k * fact (n - k)) else 0

private def arrangements (k pairs ends : Nat) : Nat :=
  if ends + 2 * pairs ≤ k then
    chooseNat (6 - ends - 2 * pairs) (k - ends - 2 * pairs) *
      fact (k - ends - pairs)
  else 0

private def goodEnds (k pairs : Nat) : Nat :=
  arrangements k pairs 0 + arrangements k pairs 2 - 2 * arrangements k pairs 1

private def cycleCount (k : Nat) : Nat :=
  goodEnds k 0 + 4 * goodEnds k 2 - 4 * goodEnds k 1

theorem countsFromInclusionExclusion :
    (List.range 6).map (fun (i : Nat) => cycleCount (i + 1)) =
      [4, 17, 60, 160, 280, 248] := by decide

theorem momentProducts :
    4 * 1 = 4 ∧
    512 * (1 * 3 * 5 * 7 * 9) = 21 * (4 * 6 * 8 * 10 * 12) := by decide

theorem cubedBudgetBounds :
    2 * 793700525 ^ 3 < 1000000000 ^ 3 ∧
    1000000000 ^ 3 < 2 * 793700526 ^ 3 := by decide

theorem handLowerBound :
    2 * 50 ^ 3 < 63 ^ 3 ∧ 16 * 536 = 8576 ∧
    175 * 49 = 8575 ∧ 8575 < 8576 := by decide

private abbrev Fraction := Nat × Nat

-- The supplied tail is R_7. Apply the six decreasing maps in reverse
-- order, so that the resulting pair represents the bound on R_1.
private def ratio (s t : Nat) (tail : Fraction) : Fraction :=
  ([1, 2, 3, 4, 5, 6] : List Nat).foldr
    (fun (n : Nat) (x : Fraction) =>
      (s * x.2, 2 * (n + 1) * t * x.2 + s * x.1)) tail

private def homogeneousPolynomial (z w : Nat) : Nat :=
  4 * w ^ 5 + 17 * z * w ^ 4 + 60 * z ^ 2 * w ^ 3 +
    160 * z ^ 3 * w ^ 2 + 280 * z ^ 4 * w + 248 * z ^ 5

private def cost (r m : Fraction) : Fraction :=
  let z : Nat := r.1 * m.1
  let w : Nat := r.2 * m.2
  (2 * r.1 ^ 2 * m.1 * homogeneousPolynomial z w,
    r.2 ^ 2 * m.2 * w ^ 5)

private def lowerCost (s t : Nat) : Fraction :=
  cost (ratio s t (0, 1)) (793700525, 1000000000)

private def upperCost (s t : Nat) : Fraction :=
  cost (ratio s t (s, 16 * t)) (793700526, 1000000000)

private def less (a b : Fraction) : Bool :=
  decide (a.1 * b.2 < b.1 * a.2)

private def inside (s t left right : Nat) : Bool :=
  less (left, 1000000) (lowerCost s t) &&
    less (upperCost s t) (right, 1000000)

theorem atSevenTenths : inside 7 10 370769 370770 = true := by decide

theorem atFourFifths : inside 4 5 532822 532823 = true := by decide

theorem atOne : inside 1 1 1003965 1003966 = true := by decide

theorem lowerEndpoint :
    less (upperCost 998644 1000000) (1, 1) = true := by decide

theorem upperEndpoint :
    less (1, 1) (lowerCost 998645 1000000) = true := by decide

end Seed1D
