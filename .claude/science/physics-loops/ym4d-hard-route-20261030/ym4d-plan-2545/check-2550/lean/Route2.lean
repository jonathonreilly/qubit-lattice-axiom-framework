import Std
/-! Constants and finite algebra of the checker's second route to the paid band (time cut only, exponential spatial weights).
    The analysis (Kato inequality, weak maximum principle, limits) is written by hand and is not checked here. -/
namespace Route2
/-- 32 bounds the correction, 14h the part from good plaquettes, h = s/56, 96 the off-diagonal row sum, 8*56^2 the exponent -/
theorem constants : 4*7+2*2 = 32 ∧ 4*3+2*1 = 14 ∧ 14*4 = 56 ∧ (1+7)*(4*3) = 96 ∧ 8*56^2 = 25088 ∧
    25088*10 < 262144 ∧ 96*51*4 ≤ 100*225 ∧ 4+1 = (5 : Nat) ∧ 5 ≤ 449 ∧ 32*(1+32) = (1056 : Nat) := by decide +kernel
#print axioms constants
/-- conjugating one symmetric mixed term by weights g, 1/g gives the average of the two ratios:
    (a/b + b/a) = 2 + (a-b)^2/(a b), stated without division -/
theorem weights (a b t : Rat) : a^2*t + b^2*t = 2*(a*b)*t + (a-b)^2*t := by grind
#print axioms weights
/-- time cut: the two multipliers (c,s) on neighbouring layers; cross terms change by the squared difference -/
theorem timeCut (c s d e x y : Rat) (h1 : c^2+s^2 = 1) (h2 : d^2+e^2 = 1) :
    2*(c*x)*(d*y) + 2*(s*x)*(e*y) = 2*x*y - ((c-d)^2+(s-e)^2)*(x*y) := by
  have : (c-d)^2+(s-e)^2 = 2 - 2*(c*d+s*e) := by grind
  rw [this]; grind
#print axioms timeCut
/-- shift budget: s - s/4 (good plaquettes) - s/4 (weights) = s/2 -/
theorem budget (s : Rat) : s - s/4 - s/4 = s/2 ∧ 14*(s/56) = s/4 := by grind
#print axioms budget
end Route2
