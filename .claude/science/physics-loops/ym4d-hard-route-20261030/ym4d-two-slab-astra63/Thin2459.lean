/- Scalar comparisons in (674), (678) and (679), with
   denominators cleared by 3*256, 20 or 5. -/
namespace Thin2459

theorem offsets :
    128 + 6 < 144 ∧ 128 + 12 + 3 < 144 := by decide
#print axioms offsets

theorem oldCount :
    4 * 5 = 14 + 4 + 2 ∧ 2 * 5 + 14 = 4 * 5 + 4 := by decide
#print axioms oldCount

theorem scaleBounds :
    5 ≤ 8 ∧ 8 < 9 ∧ 2 * 9 + 2 = 20 ∧ 14 + 1 < 20 ∧
    2 * (14 + 1) + 4 = 18 + 2 * 8 ∧
    2 * 20 + 6 = 18 + 2 * 14 := by decide
#print axioms scaleBounds

end Thin2459
