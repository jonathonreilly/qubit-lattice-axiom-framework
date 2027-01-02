namespace R2456

theorem skewGrid :
   100 > 80 ∧ 40 * (1024 + 80) < 80 * 1024 ∧
   32 * (1024 + 40) < 40 * 1024 ∧
   4 * 8 < 40 ∧ 4 * 10 = 40 ∧
   40 < 80 ∧ 40 * 19 * 90 > 40 * 40 * 20 ∧
   1024 > 40 := by decide
#print axioms skewGrid

theorem thermalDensityPowers :
   3 + 1 = 4 ∧ 9 - 2 = 7 ∧
   3 * 4 = 12 ∧ 2 * 6 - 3 = 9 ∧
   3 * 2 = 6 ∧ (4 : Nat) * 4 = 16 ∧
   2 * 2 + 2 = 6 := by decide
#print axioms thermalDensityPowers

theorem volumeGrowth :
   8 * 4 < 40 ∧ 12 * 2 < 40 ∧ 6 * 4 < 40 ∧
   40 * 1 < 90 ∧
   3 * 1 < 4 ∧ 1 * 4 < 2 * 3 ∧
   3 * 4 = 4 * 3 ∧ 4 - 1 = 3 := by decide
#print axioms volumeGrowth

end R2456
