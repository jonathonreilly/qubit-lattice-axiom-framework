namespace R2456

theorem thetaCaps :
    2 * 2 = 4 ∧ 4 * 2 = 8 ∧
    2 * 2^4 = 32 ∧ 2^4 * 4 = 64 ∧
    4 * 2 ≤ 8 ∧ 4 / 2 ≥ 1 := by decide
#print axioms thetaCaps

theorem arcSlab :
    1 + 1 ≤ 4 ∧ 1 + 1 + 1 < 4 ∧
    1 * 4 = 4 ∧ 2 * 4 = 8 ∧ 8 - 4 ≥ 4 := by decide
#print axioms arcSlab

theorem holMargins :
    2 * 2 + 16 ≤ 32 ∧ 2 * 2 + 4 ≤ 8 ∧
    1 + 1 ≤ 2 ∧ 2 * 4 = 8 ∧ 2 * 8 = 16 ∧
    2 * 16 = 32 := by decide
#print axioms holMargins

end R2456
