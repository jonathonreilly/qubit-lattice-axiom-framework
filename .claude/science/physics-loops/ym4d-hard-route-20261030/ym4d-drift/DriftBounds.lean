import Init

/- Exact endpoint arithmetic for the two-well test in FINISH row 2039.
   The bridge, conditional probability and spectral estimates are hand proofs. -/
namespace ThreeSliceDrift

/-- At t = 200 the standardized well separation exceeds eight.
    Both probability bounds in the proof are monotone above this endpoint. -/
theorem obsProbabilityBounds :
    (8 : Rat)^2 < 2 * 200 / 5 ∧
    (1 : Rat)/4 ≤ 1/2 - 1/(2 * 200) ∧
    (3 : Rat)/8 ≤ 1/2 - 1/8^2 := by decide +kernel

/-- Lower bounds for the saddle velocity and its squared conditional mean. -/
theorem obsSaddleBounds :
    (2 : Rat)/5 * (1 + 8 * (3/8)) = 8/5 ∧
    (1 : Rat)/4 * (8/5)^2 = (4/5)^2 := by decide +kernel

/-- These two necessary bounds violate the strict product test. -/
theorem obsProduct :
    (4 : Rat) * (4/5) * (2/5) = 32/25 ∧ (1 : Rat) < 32/25 := by decide +kernel

#print axioms obsProbabilityBounds
#print axioms obsSaddleBounds
#print axioms obsProduct

end ThreeSliceDrift
