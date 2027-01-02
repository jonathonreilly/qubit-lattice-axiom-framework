import Init

set_option autoImplicit false

namespace NeutralTests

-- For Lean 4.36.0. On replay the kernel checks the closed integer
-- comparisons stated below, with Init and decide. They give coarse
-- margins for the three rejection decisions, the two controls, the
-- circuit budget and the true trace on the two-pair witness.
-- The group integrals, spectral arguments and fine decimal endpoints
-- are separate from these predicates.

theorem circuitMultiplicityAndFreeControls :
    (1 : Nat)^2 + 1^2 = 2 ∧
    10^18 * (6 : Nat)^24 > 1333 * 25^24 ∧
    5041 * 7776 * (6 : Nat)^12 > 25^12 ∧
    5041 * 1296 * (4 : Nat)^12 > 9^12 := by decide

private abbrev walkDen : Nat := 64^2 - 25
private abbrev freeNum : Nat := 648 * walkDen + 216 * 6 * 5^5
private abbrev freeDen : Nat := walkDen * (64^4 - 1)

theorem threeDimensionalBudgets :
    5042 * freeNum < freeDen ∧
    2000 * (9 * 24^4 + 6 * 8 * 4^4) < 9 * (8 * 4^4 * (24 : Nat)^4) ∧
    16000 * 648 * (9 : Nat)^3 < 2000^3 ∧
    16000 * 216 * 6 * 5^5 * 6^18 < 64^4 * walkDen * (6^18 - 1) ∧
    (5041 : Nat) < 7999 := by decide

private abbrev rL : Nat := 24019
private abbrev rU : Nat := 24020
private abbrev grid : Nat := 100000
-- Lower bound for the active SU(2) square from its first two characters.
-- Both Bessel endpoints use the same grid. The last factor divides by
-- the square of the upper bound 1001 over 1000 on the physical vacuum.
private abbrev squareNum : Nat :=
  rL^4 * (4 * grid^2 - 12 * rU * grid - 4 * rU^2) * 1000^2
private abbrev squareDen : Nat := grid^6 * 1001^2

theorem activeControlBounds :
    rL * 2065 < 496 * grid ∧ 545 * grid < rU * 2269 ∧
    1000 * 256 * (4 * rU^6 * 24^6 + 18 * grid^6) <
      253 * grid^6 * 24^6 ∧
    5041 * 7776 * squareNum^3 > squareDen^3 ∧
    5041 * 648 * (7 * (4 : Nat)^4)^3 > (24 * 9^4)^3 := by decide

theorem evenFaceBeatsFlat :
    10 * 24^4 * (1225 + 3 * 48) > 11 * 1225 * ((24 : Nat)^4 + 6) ∧
    (11 : Nat)^3 * (6^12 - 1) > 10^3 * 6^12 := by decide

theorem capTailBounds :
    60 * (4 * 24^4 + 18 * 4^4) < (4 : Nat)^4 * 24^4 ∧
    9 * 100 * (10000 : Nat) < 7 * 99 * 24^3 ∧
    16 * 100 * (400000 : Nat) < 99 * 192^3 ∧
    500 * 6^3 * (12 * 30 - 25) * 60 > 3 * (25 : Nat)^3 * 25 * 30 * 61 := by decide

theorem sharedEdgeBudget :
    (39 : Nat)^2 * 24 < 23 * 40^2 ∧
    (2339 : Nat) * 100000 > 584 * 400000 ∧
    (584 : Nat)^2 * 10^7 > 341 * 100000^2 ∧
    10007^2 * (1000 : Nat) < 1002 * 10000^2 ∧
    (30000 : Nat) * (3410 - 49) * 1000 > 10^8 * 1002 ∧
    (6 : Nat) * 5041 > 30000 := by decide

private abbrev oneOuterPath : Nat := 4^12 - 1
private abbrev twoOuterPaths : Nat := (4^9 - 1)^2 * 63

theorem actualPairTraceFits :
    11000 * 9^3 * (2 * twoOuterPaths + 64 * oneOuterPath) <
      oneOuterPath * twoOuterPaths ∧
    5041 * (2 * (11000 : Nat) + 1) < 11000^2 := by decide

#print axioms circuitMultiplicityAndFreeControls
#print axioms threeDimensionalBudgets
#print axioms activeControlBounds
#print axioms evenFaceBeatsFlat
#print axioms capTailBounds
#print axioms sharedEdgeBudget
#print axioms actualPairTraceFits

end NeutralTests
