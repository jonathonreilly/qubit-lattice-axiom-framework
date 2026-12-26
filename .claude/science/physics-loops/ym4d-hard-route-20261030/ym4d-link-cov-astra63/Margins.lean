-- Arithmetic margins in FINISH 2474. Pure kernel reduction.
theorem colorCasimirFactor : (3 : Nat) * 2 * 2^2 = 3 * 8 := by decide
#print axioms colorCasimirFactor

theorem slopeFactor : (2 : Nat) * 11 * 8 * 3 = 48 * 11 := by decide
#print axioms slopeFactor

theorem plateMargin : (8 : Nat) * (5 * 4 + 1) * 3 > 25 * (5 * 4) := by decide
#print axioms plateMargin

theorem concentrationMargin :
    (11 : Nat) * 7^2 * 25 * 16 > (3 * 16 + 1) * 3 * 22^2 * 3 := by decide
#print axioms concentrationMargin
