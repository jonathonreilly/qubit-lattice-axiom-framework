import Init

namespace TwistChecks

theorem haarMomentArithmetic :
    4 * 1 = 4 ∧
    512 * (1 * 3 * 5 * 7 * 9) = 21 * (4 * 6 * 8 * 10 * 12) := by
  decide

theorem sheetCoefficients :
    2 * 4 * 32 = 4 ^ 4 ∧
    2 * 8 * 16 = 4 ^ 4 ∧
    2 * 4 * 8192 = 4 ^ 8 := by
  decide

theorem projectedTraces :
    (49 + 41) * 4 = 2 * 36 * 5 ∧
    (1393 + 1361) * 16 = 2 * 1296 * 17 ∧
    5 ^ 2 * 16 * 17 = 25 * 4 ^ 2 * 17 ∧
    17 < 4 * (25 - 17) := by
  decide

theorem coverConstants :
    2 * 3 + 6 = 12 ∧ 8 * 3 ≤ 26 ∧ 13 * 73 = 949 := by
  decide

theorem magneticBox :
    2 * 73 * 26 < 5000 ∧ 12 * 4000 < 3 * 128 ^ 2 ∧
    2000 < 2 ^ 12 ∧ 353 * 100 < 71 * 500 := by
  decide

end TwistChecks

#print axioms TwistChecks.haarMomentArithmetic
#print axioms TwistChecks.sheetCoefficients
#print axioms TwistChecks.projectedTraces
#print axioms TwistChecks.coverConstants
#print axioms TwistChecks.magneticBox
