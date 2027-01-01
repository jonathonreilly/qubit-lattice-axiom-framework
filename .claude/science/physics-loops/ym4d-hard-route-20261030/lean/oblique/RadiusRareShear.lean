import RadiusRareSquare

/-! Delete a rare event from a signed two-point function without assuming independence from the insertions. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

def retained (S : Set (Field G N)) (t : ℕ) :=
  -(∫ U in Sᶜ, slide 2 (t:ZMod N) (scaled β N) U * scaled β N U ∂law G N β)

theorem route_meas (x : Site N) (k m : ℕ) (r : ℝ) : MeasurableSet (hotRoute β x k m r) := by
  refine MeasurableSet.iUnion (fun w => ?_)
  unfold excess
  by_cases h : m ≤ (track x w).card
  · simp only [h,true_and]
    exact measurableSet_le measurable_const (measurable_const.mul (portion_cont _).measurable)
  simp [h]

variable (per : N = 2*B) (bp : 0 ≤ β) (side : β/2 ≤ 2^N)
include per bp side

theorem shifted_shear (t : ZMod N) : ExpBound β (slide 2 t (scaled β N)) := by
  refine ⟨(slide 2 t (scaled β N)).continuous,?_⟩
  exact (translate_int (Pi.single 2 t) ct β (fun U => Real.exp |scaled β N U|)).trans_le
    (shear_exp β bp side per).2

theorem delete_event {u : ℝ} {S : Set (Field G N)} (ms : MeasurableSet S)
    (rare : (law G N β).real S ≤ Real.exp (-u)) (t : ℕ) :
    |(β/128)^2 * V β (clover N) t - retained β S t| ≤ loss u := by
  let X := scaled β N
  let Y := slide 2 (t:ZMod N) X
  have a : ExpBound β X := shear_exp β bp side per
  have b : ExpBound β Y := shifted_shear β per bp side _
  rw [← V_scaled]
  change |-(∫ U, Y U * X U ∂law G N β) - -(∫ U in Sᶜ, Y U * X U ∂law G N β)| ≤ _
  rw [← integral_add_compl ms (mul_int _ Y X),neg_add,add_sub_cancel_right,abs_neg]
  exact abs_integral_le_integral_abs.trans (b.rare_product rare a)

theorem delete_routes (x : Site N) (k t : ℕ) {r : ℝ} (rp : 0 ≤ r) :
    |(β/128)^2 * V β (clover N) t - retained β (hotRoute β x k (k+1) (3+r)) t| ≤
      loss (r*(k+1)) := by
  apply delete_event β per bp side (route_meas β _ _ _ _)
  rw [← neg_mul]
  exact simple_average β x per bp side k rp

#print axioms route_meas
#print axioms shifted_shear
#print axioms delete_event
#print axioms delete_routes
end Board
end ObliqueWilson.Time.Staple.Radius
