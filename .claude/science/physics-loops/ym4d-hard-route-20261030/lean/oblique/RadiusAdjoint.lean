import RadiusWitness
import WilsonScreenCross
import WilsonResponsePredict

/-! Use arbitrary continuous multipliers, including those depending
on the changed links. The symmetric action estimate controls the
adjoint square in terms of the forward displacement. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

def divAt (h : Obs G N) := h - Screen.push β p i h

theorem dual (h g : Obs G N) :
    bil β g (Screen.push β p i h) = bil β (moved β p i g) h := by
  have t := move_pair β p i h g (g:=1) (fun _ _ _ => rfl)
  rwa [mul_one,mul_one] at t

theorem adjoint (h g : Obs G N) :
    bil β (divAt β p i h) g = bil β h (Screen.jump β p i g) := by
  rw [Columns.sym,divAt,map_sub,dual,Screen.jump,map_sub,Columns.sym β g h,Columns.sym β _ h]

theorem square_push (hn : 2 ≤ N) (h : Obs G N) :
    Q β (Screen.push β p i h) ≤ Response.price β (Response.choose β) * Q β (moved β p i h) := by
  let d := Response.choose β
  let μ := law G N β
  have e : bil β (h*h) (Screen.push β p i 1) = Q β (moved β p i h) := by
    rw [dual]
    change (∫ U, 1 * (h (rot β p i U) * h (rot β p i U)) ∂μ) = _
    simp only [one_mul]
    rfl
  rw [← e,Q,dual]
  let u := moved β p i (Screen.push β p i h)
  refine integral_mono (mul_int μ h u)
    ((mul_int μ (Screen.push β p i 1) (h*h)).const_mul (Response.price β d)) ?_ |>.trans_eq ?_
  · intro U
    have hp : 0 < weight β U := Real.exp_pos _
    have k : weight β U / weight β (rot β p i U) ≤
        Response.price β d * (weight β (rot β p (Screen.reverse i) U) / weight β U) := by
      rw [← mul_div_assoc,le_div_iff₀ hp,mul_comm _ (weight β U)]
      exact Response.density β d p i.1.castSucc i.2 i.2 hn U
    change h U * u U ≤ Response.price β d * ((Screen.push β p i 1) U * (h*h) U)
    simp only [u,moved,Screen.push,rel,ContinuousMap.coe_mk,ContinuousMap.mul_apply,
      ContinuousMap.one_apply,unrot]
    linarith only [mul_le_mul_of_nonneg_right k (sq_nonneg (h U))]
  · rw [integral_const_mul]
    rfl

#print axioms dual
#print axioms adjoint
#print axioms square_push
end Spatial
end ObliqueWilson.Time.Staple.Radius
