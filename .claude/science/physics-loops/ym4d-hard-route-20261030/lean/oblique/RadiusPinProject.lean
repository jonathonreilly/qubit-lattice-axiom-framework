import RadiusPinErase

/-! The translated residual is orthogonal in the Wilson law to every test that ignores the chosen site. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

variable (x : Site N) (F : Obs G N)

theorem diff_formula :
    diff β x F = tr x (tr (-x) F - (retained N).given ct β (tr (-x) F)) := by
  rw [map_sub,← tr_add,add_neg_cancel,tr_zero]
  rfl

theorem proj_off (h : blind x f) : bil β (diff β x F) f = 0 := by
  have a : (retained N).reads (tr (-x) f) := omission.mpr
    (by simpa only [neg_add_cancel] using translated_blind (-x) x h)
  have k : bil β (tr (-x) f) ((retained N).given ct β (tr (-x) F)) =
      bil β (tr (-x) f) (tr (-x) F) := project_test _ _ _ _ _ _ a
  rw [diff_formula,← tr_zero f,← add_neg_cancel x,tr_add]
  rw [invariant,Columns.sym,map_sub,k,sub_self]

theorem own :
    bil β (diff β x F) F = Q β (diff β x F) := by
  change _ = bil β (diff β x F) (F - prediction β x F)
  rw [map_sub,proj_off β _ _ (predicted_blind β _ _),sub_zero]

theorem diff_vanish (h : blind x F) : diff β x F = 0 := by
  have e : (retained N).reads (tr (-x) F) := omission.mpr
    (by simpa only [neg_add_cancel] using translated_blind (-x) x h)
  rw [diff_formula,Cylinder.self_given β _ _ e,sub_self,map_zero]

#print axioms diff_formula
#print axioms proj_off
#print axioms own
#print axioms diff_vanish
end Pin
end ObliqueWilson.Time.Staple.Radius
