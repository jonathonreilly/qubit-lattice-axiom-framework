import RadiusPinBox

/-! If no clover and no individual action term sees both sites, removing one gives a residual that ignores the other. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

def nearSet (N : ℕ) [NeZero N] := Local.nbr (0:Site N) ∪
  ((box N) ×ˢ (box N)).image (fun p => p.1-p.2)

theorem radius_count : (nearSet N).card ≤ 6586 := by
  have k : ((box N) ×ˢ (box N)).card ≤ 6561 := by
    rw [card_product]
    exact Nat.mul_le_mul box_card box_card
  exact (card_union_le _ _).trans (Nat.add_le_add (Local.count_nbr _) (card_image_le.trans k))

variable {x y : Site N} (far : y-x ∉ nearSet N)
include far

theorem remote_diff (h : blind y f) : blind y (diff β x f) := by
  have m : y-x ∉ Local.nbr (0:Site N) := fun v => far (mem_union_left _ v)
  have e : blind (y-x) (tr (-x) f) := by
    rw [sub_eq_neg_add]
    exact translated_blind (-x) y h
  have t : blind (y-x) (tr (-x) f - (retained N).given ct β (tr (-x) f)) :=
    fun U V d => congrArg₂ (· - ·) (e U V d) (local_omit β _ m e U V d)
  rw [diff_formula]
  simpa only [add_sub_cancel] using translated_blind x (y-x) t

theorem remote_sum (c : Site N → ℝ) :
    blind y (diff β x (Columns.expand c (clover N))) := by
  have a (z : Site N) : blind y (diff β x (tr z (clover N))) := by
    by_cases h : ∀ w ∈ box N, z+w ≠ x
    · rw [diff_vanish β x _ (at_base z x h)]
      exact fun _ _ _ => rfl
    push Not at h
    obtain ⟨w,cw,r⟩ := h
    apply remote_diff β far
    apply at_base
    intro v cv eq
    apply far
    apply mem_union_right
    exact mem_image.mpr ⟨(v,w),mem_product.mpr ⟨cv,cw⟩,by dsimp; rw [← r,← eq]; abel⟩
  intro U V h
  simp only [Columns.expand,map_sum,map_smul,ContinuousMap.sum_apply,ContinuousMap.smul_apply]
  exact sum_congr rfl fun z _ => congrArg (c z • ·) (a z U V h)

theorem orthogonal (c : Site N → ℝ) :
    bil β (diff β x (Columns.expand c (clover N))) (diff β y (Columns.expand c (clover N))) = 0 := by
  rw [Columns.sym]
  exact proj_off β y _ (remote_sum β far c)

#print axioms radius_count
#print axioms remote_diff
#print axioms remote_sum
#print axioms orthogonal
end Pin
end ObliqueWilson.Time.Staple.Radius
