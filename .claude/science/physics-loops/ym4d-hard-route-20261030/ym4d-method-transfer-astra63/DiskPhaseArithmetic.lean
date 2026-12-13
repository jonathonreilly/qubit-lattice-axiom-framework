namespace R2456

theorem diskMargins :
    2 * 3 + 1 < 10 ∧ 2 * 3 + 1 < 12 ∧
    3 < 2 * 2 ∧ 2 * 12 < 30 ∧ 4 > 2 := by decide
#print axioms diskMargins

theorem diagonalPositive (t b : Int) :
    b * (2 * t - (t + b)) - t * (t + b) = -(t*t + b*b) := by
  grind
#print axioms diagonalPositive

theorem diagonalNegative (t b : Int) :
    b * (2 * t - (t - b)) + t * (t - b) = t*t + b*b := by
  grind
#print axioms diagonalNegative

theorem diskDirectionBasis (a t : Int) :
    a * (-t) - t * a = -(2*a*t) := by
  grind
#print axioms diskDirectionBasis

theorem orientationCost (a t b : Int) :
    a * b * (-2*t) * (t - b) + (2 * a * t) * (t * (t + b)) =
      2 * a * t * (t*t + b*b) := by
  grind
#print axioms orientationCost

end R2456
