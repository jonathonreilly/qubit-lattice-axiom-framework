import Init

namespace Row2325

-- At x = 99/100 the exact fold exceeds 19/10.
theorem slowLabel : 19 * (100^2 + 99^2) < 10 * (100 + 99)^2 := by decide
#print axioms slowLabel

-- A common connected-component normalization is counted once per trace.
theorem componentCount : (16 : Int) - 1 = 15 := by decide
#print axioms componentCount

-- A trace budget of 1/4096 on each shape pays the factor 2 in the logarithm.
theorem shapeBudget : 100 * 2 * (8 + 4 + 2 + 1) ≤ 4096 := by decide
#print axioms shapeBudget

end Row2325
