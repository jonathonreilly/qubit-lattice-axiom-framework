import Lean

namespace SparseCheck

theorem powers :
    (1 : Rat)/200 * (1/6) = 1/1200 ∧
    (1 : Rat)/6 * 3 = 1/2 ∧
    (1 : Rat)/6 * (3/2) = 1/4 ∧
    (1 : Rat)/6 - 2 < 0 ∧
    (1 : Rat)/6 - 1 < 0 := by
  decide +kernel
#print axioms powers

theorem testConstants :
    (1 : Rat) - 2 * (1/4) = 1/2 ∧
    (1 : Rat) / 2 * (1/2)^2 = 1/8 := by
  decide +kernel
#print axioms testConstants

end SparseCheck
