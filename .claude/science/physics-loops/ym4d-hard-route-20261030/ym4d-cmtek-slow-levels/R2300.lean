/-! Row 2300: cleared-denominator facts used in the note. Init only, plain decide. -/
namespace Row2300

/-- With pi > 314/100: 114 * pi^2 > 1100, i.e. 11/(3 pi^2) < 38/100. -/
theorem slopeBound : 1100 * 100 * 100 < 114 * 314 * 314 := by decide

/-- With e < 272/100: 2 e (38/100) < 21/10. -/
theorem poissonBase : 2 * 272 * 38 < 21000 := by decide

/-- Gaussian margin at D >= 8: 8/(3 D^2) <= 1/24 and 4 - 1/24 = 95/24 > 1. -/
theorem gaussMargin : 8 * 24 ≤ 3 * 64 ∧ 24 < 95 := by decide

/-- Weights of the four shapes: 8+4+2+1 = 15. -/
theorem shapeWeights : 8 + 4 + 2 + 1 = 15 := by decide

end Row2300

#print axioms Row2300.slopeBound
#print axioms Row2300.poissonBase
#print axioms Row2300.gaussMargin
#print axioms Row2300.shapeWeights
