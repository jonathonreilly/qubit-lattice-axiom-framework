import Init

set_option autoImplicit false
set_option maxRecDepth 12000

namespace NeutralSeed

-- Lean 4.36.0. On replay, the kernel checks only the closed Nat
-- comparisons below. They concern the interval for the two directions,
-- the conditional variance constant, the spin and endpoint tails, the
-- four fixed-tile budgets, the one-step prices, and the two-square count.
-- The transfer operator, its vacuum, and the Wilson integrals are pen-and-paper steps.

private abbrev xNum : Nat := 77^6
private def xDen (b : Nat) : Nat := xNum + 4 * b * 15^6

theorem pairComparisons :
    (5 : Nat) * 19^5 * 5000 > 6 * 100^5 ∧
    (5 : Nat) * 15^5 * 4300 > 6 * 77^5 ∧
    5000 * (625 + 4 * 648) = 25736 * (625 : Nat) ∧
    10 * (xDen 648 + xNum) < 19 * xDen 648 ∧
    10^9 * (xDen 648 + xNum) < 1875919786 * xDen 648 ∧
    (4300 : Nat) < 5041 := by decide

theorem varianceComparisons :
    (20 : Nat) * 64^2 < 11 * 12 * 25^2 ∧
    (25 : Nat) * 64^3 < 3 * 144 * 25^3 ∧
    7 * (64 : Nat) < 20 * 25 ∧
    (100 + 128 + 55 + 14 : Nat) < 300 ∧
    (9 : Nat) * 25 < 4 * 25 + 128 := by decide

theorem spinChargeComparisons :
    11 * 256 * (1128 : Nat) < 16 * (150 * 1128 + 125 * 256) ∧
    (9 : Nat) * 2^4 * 1000 < 4 * 15^4 ∧
    (100000 : Nat) * (9 * 39^4 * 999 * 500^4 + 9 * 13^4 * 1000 * 5 * 200^4)
      < 261 * 5 * 200^4 * 999 * 500^4 ∧
    (261 : Nat) * 380 < 100000 := by decide

theorem uniformEndpointTail :
    (2 : Nat)^8 * 500000000 < 5^8 * 362880 ∧
    (18 : Nat) * 10^12 < 24 * 3^25 ∧
    (4 : Nat) * 5184 * 81 * 3^14 * 10^12 < 500000000^4 ∧
    (5184 : Nat) < 14 * 380 := by decide

-- The fixed-tile upper bound is x_*^h times t divided by 95^h - t,
-- with t equal to b / 4. The one-step price lower bound is x_* b r_lo^4 / 16.
private abbrev sideCheck (h b n upperDigits upperScale lowerDigits : Nat) : Prop :=
  9 * b < 380 * (n + 1) ∧
  b / 4 < 95^h ∧
  upperScale * xNum^h * (b / 4) <
    upperDigits * (xDen b)^h * (95^h - b / 4) ∧
  5041 * upperDigits < upperScale ∧
  lowerDigits * 16 * xDen b * 77^4 < 10^6 * xNum * b * 15^4 ∧
  10^6 < 5041 * lowerDigits

theorem sideThree : sideCheck 3 648 24 1271 (10^7) 51088 := by decide
theorem sideFour : sideCheck 4 1536 48 1481 (10^9) 103499 := by decide
theorem sideFive : sideCheck 5 3000 80 7788 (10^12) 163076 := by decide
theorem sideSix : sideCheck 6 5184 128 1871 (10^14) 218727 := by decide

theorem pairExcursionComparisons :
    7 * (77 : Nat) < 15 * 36 ∧
    (54 * 53 / 2 * 12 : Nat) = 17172 ∧
    3 * (1590 : Nat) < 25 * 191 ∧
    (36 : Nat)^4 < 700 * 7^4 ∧
    625 * (700 : Nat)^2 < 2000 * 17172 * 9 := by decide

#print axioms pairComparisons
#print axioms varianceComparisons
#print axioms spinChargeComparisons
#print axioms uniformEndpointTail
#print axioms sideThree
#print axioms sideFour
#print axioms sideFive
#print axioms sideSix
#print axioms pairExcursionComparisons

end NeutralSeed
