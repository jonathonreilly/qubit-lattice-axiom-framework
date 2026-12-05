-- Row 2207: rational arithmetic used in the verdicts (cross-multiplied, Nat only).
-- 2060: fractions 2/11 and 8/11 of g_1 against 1/2 and 2/3; margin 8/11 - 2/3 = 2/33.
theorem f2060_I_fails : 2 * 2 < 11 ∧ 3 * 2 < 2 * 11 := by decide
theorem f2060_II_passes : 2 * 8 > 11 ∧ 3 * 8 > 2 * 11 := by decide
theorem f2060_margin : (8 * 3 - 2 * 11) * 33 = 2 * (11 * 3) := by decide
-- raw fraction 4 w (1+r)^2 / 11: w = 1/2: r=0 -> 2/11, r=1 -> 8/11; w = 3/4, r=1 -> 12/11; w = 1, r=1 -> 16/11
theorem f2060_window : 4 * 1 * 1 * 11 = 2 * 11 * 2 ∧ 4 * 1 * 4 * 11 = 8 * 11 * 2 ∧ 4 * 3 * 4 * 11 = 12 * 11 * 4 ∧ 4 * 4 = 16 := by decide
-- 2064 (7b): 1 - 9/44 = 35/44; 35/44 - 2/3 = 17/132; 4*21 + 3*121 < 512 (line 125); 17/132 - 1/132 = 4/33
theorem f2064_7b : 44 - 9 = 35 ∧ 35 * 3 - 2 * 44 = 17 ∧ 44 * 3 = 132 ∧ 4 * 21 + 3 * 121 < 512 ∧ (17 - 1) * 33 = 4 * 132 := by decide
-- wall coefficient: -1/4 + 1/64 = -15/64 (per wall, before 1/(2 pi) * pi/... ); 15/64 < 3/8
theorem f2064_wall : 64 / 4 - 1 = 15 ∧ 15 * 8 < 3 * 64 := by decide
#print axioms f2060_I_fails
#print axioms f2060_II_passes
#print axioms f2060_margin
#print axioms f2060_window
#print axioms f2064_7b
#print axioms f2064_wall
