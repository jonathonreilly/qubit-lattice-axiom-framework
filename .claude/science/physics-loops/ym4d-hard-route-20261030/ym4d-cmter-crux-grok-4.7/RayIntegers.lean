-- Integer steps used in the cold-ray fold comparison.
-- No Mathlib. No sorry. No native_decide.

theorem three_seven_nine_nine : 3 * 799 = 2397 := by
  decide

theorem sixteen_hundred_lt : 1600 < 2397 := by
  decide

theorem eight_hundred_over_seven_nine_nine :
    800 * 2 < 799 * 3 := by
  decide

theorem wall_two : 2 ^ 23 / 2 ^ 23 = 1 ∧ 2 ^ 23 * 2 = 2 ^ 24 := by
  decide

theorem wall_three : 3 ^ 23 / 3 ^ 23 = 1 ∧ 3 ^ 23 * 3 = 3 ^ 24 := by
  decide

theorem wall_ten : 10 ^ 23 / 10 ^ 23 = 1 ∧ 10 ^ 23 * 10 = 10 ^ 24 := by
  decide

#print axioms three_seven_nine_nine
#print axioms sixteen_hundred_lt
#print axioms eight_hundred_over_seven_nine_nine
#print axioms wall_two
#print axioms wall_three
#print axioms wall_ten
