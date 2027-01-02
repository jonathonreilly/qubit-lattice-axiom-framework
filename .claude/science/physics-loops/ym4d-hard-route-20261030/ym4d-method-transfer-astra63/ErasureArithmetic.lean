namespace R2456

theorem chartRadii :
    250 - 1 ≥ 200 ∧ 1 + 50 < 250 ∧
    250 + 500 < 1000 ∧ 100 + 50 + 1 < 250 := by decide
#print axioms chartRadii

theorem eraseRadii :
    2 * 100 * 10 ≤ 100 * 20 ∧
    2 * 16 * 32 * 16 < 100000 * (32 - 16) ∧
    2 * 16 * 8 * 17 < 100000 * (16 - 8) ∧
    2 * (10 + 1 + 3) < 100 ∧ 1 + 3 + 1 + 4 < 10 := by decide
#print axioms eraseRadii

theorem halfTile :
    2 * 2 * 2 * 2 * 2 = 32 ∧ 2 * 2 < 8 ∧
    1 + 256 / 128 < 256 / 32 ∧ 3 * 8 + 1 < 5 * 8 := by decide
#print axioms halfTile

end R2456
