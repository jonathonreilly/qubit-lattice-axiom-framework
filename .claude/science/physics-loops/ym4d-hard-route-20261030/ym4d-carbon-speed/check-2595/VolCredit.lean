/- Row 2595, checker's own addition: numerals behind the climb with a volume credit (check.md, section 8.1).
   Used by hand with e < 272/100 and 18*exp(-u) <= 9/100 for exp(-u) <= 1/200. No Mathlib, no native_decide. -/
theorem e_five : 272 ^ 5 < 200 * 100 ^ 5 := by decide          -- e^5 < 200, so log 200 > 5
theorem contact : 272 ^ 3 * (8 * 109) < 200 * (100 ^ 3 * 100) := by decide   -- e^3 * 8 * 1.09 < 200: contact depth > 3
theorem root_at_five : 2 * 9 * (5 + 3) < 100 * (5 - 3) ^ 2 := by decide      -- 2 c (u+3) < (u-3)^2 at u=5, c=9/100
theorem slope : 2 * 9 < 100 * (2 * (5 - 3)) := by decide        -- d/du of both sides at u>=5: 2c < 2(u-3)
theorem dobrushin_u : 2 * 200 < 5041 := by decide               -- 1/5041 < 1/200: old threshold is covered
#print axioms e_five
#print axioms contact
#print axioms root_at_five
#print axioms slope
#print axioms dobrushin_u
