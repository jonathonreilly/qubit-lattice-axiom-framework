import RadiusEraseOrigins

/-! Transfer the exact cancellation to the Wilson law using a bounded local density ratio. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

def adjustment (U : Field G N) := weight β (erase U) / weight β U

theorem adjust_cont : Continuous (adjustment (N:=N) β) :=
  ((weight_cont ct β).comp erase_cont).div (weight_cont ct β) (fun _ => (Real.exp_pos _).ne')

theorem adjust_bound (small : 640 * |β| ≤ 1) (U : Field G N) :
    |1 - adjustment β U| ≤ 1280 * |β| := by
  have h : |β * (action G U - action G (erase U))| ≤ 640 * |β| := by
    rw [abs_mul,mul_comm 640]
    exact mul_le_mul_of_nonneg_left (erase_diff U) (abs_nonneg _)
  rw [abs_sub_comm,adjustment,weight,weight,← Real.exp_sub,
    show -β * action G (erase U) - -β * action G U = β * (action G U - action G (erase U)) by ring]
  linarith only [Real.abs_exp_sub_one_le (h.trans small),h]

theorem adjusted_zero (hn : 4 ≤ N) :
    (∫ U, (insertion U + 3/16384) * adjustment β U ∂law G N β) = 0 := by
  let W := fun U : Field G N => weight β (erase U)
  have c : Continuous W := (weight_cont ct β).comp erase_cont
  have h := haar_coefficient hn c (by intro U i j k u t; unfold W; rw [erase_same])
  have e (U : Field G N) : weight β U * ((insertion U + 3/16384) * adjustment β U) =
      insertion U * W U + 3/16384 * W U := by
    have wp : 0 < weight β U := Real.exp_pos _
    unfold adjustment W
    field_simp
  have i : Integrable W (base G N) :=
    c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [law_int ct]
  simp_rw [e]
  have j : Integrable (fun U => insertion U * W U) (base G N) :=
    (insertion_cont.mul c).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [integral_add j (i.const_mul _),integral_const_mul,h]
  rw [show -3 / (16384:ℝ) = -(3/16384) by ring,neg_mul,neg_add_cancel,zero_div]

#print axioms adjust_cont
#print axioms adjust_bound
#print axioms adjusted_zero
end Tube
end ObliqueWilson.Time.Staple.Radius
