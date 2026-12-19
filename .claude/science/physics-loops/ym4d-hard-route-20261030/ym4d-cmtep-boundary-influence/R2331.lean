namespace R2331
/-- (1/2)(8+4+2+1)(1/1000) < 1/100, denominators cleared: (8+4+2+1)*100 < 2*1000. -/
theorem budget : (8 + 4 + 2 + 1) * 100 < 2 * 1000 := by decide
#print axioms budget
end R2331
