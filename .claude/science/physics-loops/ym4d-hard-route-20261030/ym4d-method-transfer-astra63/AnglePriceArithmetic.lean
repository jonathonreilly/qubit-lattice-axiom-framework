namespace R2456

theorem angularThickness :
    (4 : Nat) * 4 + 4 < 3 * 8 ∧
    8 > 2 * 1 ∧ 8 * 3 = 4 * 6 ∧ 8 * 5 = 4 * 10 ∧
    4 * 4 < 4 * 3 * 3 ∧
    2 * 4 = 8 ∧ 8 - 2 = 6 ∧ 8 + 2 = 10 := by decide
#print axioms angularThickness

theorem curvatureMargins :
    4^2 * 2 < 4 * 3^2 ∧ (1 : Nat) * 2 < 3 ∧
    2 * 4 + 4 < 3 * 8 ∧ 2 * 8 + 4 < 3 * 8 ∧
    1 + 3 = 4 ∧ 2 + 2 = 4 ∧
    3 * 4 = 12 ∧ 4 * 8 = 32 := by decide
#print axioms curvatureMargins

theorem angleCosts :
    4 * (8 + 1) - 2 * 8 < 3 * 8 ∧
    4 * 2 = 8 ∧ 2 * 1 = 2 ∧ 4 - 3 = 1 ∧
    3 < 4 ∧ 4 + 4 = 8 := by decide
#print axioms angleCosts

end R2456
