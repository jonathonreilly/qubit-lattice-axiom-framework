/-
Direction1201.lean
Arithmetic steps of library/gap-direction-1201-fable.md (FINISH row 2033).
Lean 4, `import Init` only (the default prelude). No `native_decide`.
Each theorem is a closed statement on natural numbers, proved by `decide`.
Not run on the laptop (no Lean there). The lead replays it on the Mac mini.
-/

/-- Corollary PUR: (1 + 1/6)^2 = 49/36 <= 625/457, cross-multiplied.
So a neutral excited sum s <= 1/6 gives purity >= 1/(1+s)^2 >= 36/49 >= 457/625. -/
theorem purity_sixth : 49 * 457 ≤ 36 * 625 := by decide

/-- Example CHART at r = 1/2: the flat constant squared is c^2 = 4/25 < 1/4. -/
theorem chart_flat_below_quarter : 4 * 4 < 25 := by decide

/-- Example CHART at r = 1/2, weight W = 1 + y^2, pair (y, z) = (0, 5):
the weighted constant squared is (4/25) * (28/5) = 112/125 > 1/4. -/
theorem chart_weighted_above_quarter : 125 < 4 * 112 := by decide

/-- Example CHART: (4/25) * (28/5) = 112/125, cross-multiplied. -/
theorem chart_weighted_value : 4 * 28 * 125 = 112 * (25 * 5) := by decide

/-- Theorem MET, Step 4, sample (alpha_far, alpha_near) = (3/8, 1/2):
k = 1/2 solves (1/2) k^2 - k + 3/8 = 0. Multiply by 8: 4 k^2 + 3 = 8 k at k = 1/2,
that is 1 + 3 = 4. -/
theorem fixed_point_sample : 1 + 3 = 4 := by decide

/-- Theorem MET, Step 4, sample (3/8, 1/2): the product is below 1/4: 3 * 4 < 16. -/
theorem product_sample : 3 * 4 < 16 := by decide
