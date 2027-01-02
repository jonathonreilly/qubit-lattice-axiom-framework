/- Negative control for Check2556.lean: both statements are FALSE; `decide` must refute them (expected exit code 1). -/
theorem four_nonresidue_mod_13_FALSE : ((List.range 13).all fun x => (x * x) % 13 != 4) = true := by decide
theorem event_arithmetic_FALSE : (6 - 1 - 1) * 3 = 2 * 7 := by decide
