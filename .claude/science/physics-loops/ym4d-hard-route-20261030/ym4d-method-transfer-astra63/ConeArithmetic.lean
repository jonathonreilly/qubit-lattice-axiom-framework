namespace R2456

theorem coneRadius :
    2 * 5 < 32 ∧ 2 * 16 < 64 ∧ 5 * 5 < 2 * 4 * 4 ∧
    2 * 5 * 4 + 16 * 4 * 4 < 16 * 5 * 5 := by decide
#print axioms coneRadius

theorem coneArea :
    2 * 2 = 4 ∧ 4 + 1 < 2 * 3 ∧
    8 * 3 ≤ 32 ∧ 4 * 3 < 16 := by decide
#print axioms coneArea

end R2456
