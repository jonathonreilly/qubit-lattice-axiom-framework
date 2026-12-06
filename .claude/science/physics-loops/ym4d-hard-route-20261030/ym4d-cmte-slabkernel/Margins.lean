import Init

/- Row 2212. Optional rational endpoints for the written comparison of
   the wide and cube-ending doublings. The note supplies the analytic
   estimates for the Wilson determinant and the compact trial. -/
namespace SlabKernelMargins

private def piLower : Rat := 31 / 10
private def piUpper : Rat := 22 / 7

theorem wideTruncationConstant :
    512 * (5/4 : Rat) / (9 * piLower^4) + 512 / (45 * piLower^2) < 2 := by
  decide
#print axioms wideTruncationConstant

theorem wideDoublingLoss :
    (2 * piUpper / 3 + 3 * piUpper^2 / 128) / (11 * (2/3 : Rat)) < 1/3 := by
  decide
#print axioms wideDoublingLoss

private def windingUpper : Rat := 1 / 361

theorem cubeTermBounds :
    (22/3 : Rat) * 37 / (2 * piLower)^4 < 37/200 ∧
    25/576 - (1/350 : Rat) / 2 > 1/24 ∧
    (26/9 : Rat) * windingUpper * (1+windingUpper) / (1-windingUpper)^5 < 1/100 := by
  decide
#print axioms cubeTermBounds

theorem cubeDoublingBudget :
    (17/90 + 37/200 + 1/100 - 2/9 : Rat) < 13/80 ∧
    (13/80 : Rat) < 44 / (27 * piUpper^2) := by
  decide
#print axioms cubeDoublingBudget

end SlabKernelMargins
