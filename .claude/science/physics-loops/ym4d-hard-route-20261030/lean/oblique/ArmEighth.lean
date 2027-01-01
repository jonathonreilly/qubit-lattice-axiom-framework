import ArmPhysical
import CircleTest

/-! The exponent eight alone allows the existing gapless
comparison. The point-source entries below are comparison
covariances. No equality to Wilson entries is claimed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Topology
variable (L : Mesh)

theorem eighth (j : ℕ) : R j^8 * (Control.data.u (R j)).V = 1/3 := by
  change R j^8 * (Control.column (R j)).V = _
  rw [Control.value]
  have := R_pos j
  field_simp

theorem scaled_limit (j : ℕ) :
    Tendsto (fun n => Circle.rescale L n * (R j^8 * Circle.sample L n j))
      atTop (𝓝 (1/3)) := by
  have t := (Circle.long L j).const_mul (R j^8)
  rw [eighth] at t
  exact t.congr' (.of_forall fun n => by ring)

theorem critical : (¬ Gap StressControl.model) ∧
    (∀ j : ℕ, ∀ᶠ n in atTop, R j^8 * Circle.sample L n j < 2 * Circle.sample L n 0) := by
  refine ⟨StressControl.gapless,fun j => ?_⟩
  have a := (scaled_limit L 0).const_mul 2
  simp only [R,pow_zero,one_pow,one_mul] at a
  filter_upwards [(scaled_limit L j).eventually_lt a (by norm_num)] with n h
  rw [mul_left_comm (2:ℝ)] at h
  have p := L.pos n
  exact lt_of_mul_lt_mul_left h (by unfold Circle.rescale; positivity)

theorem cost_limit (r j : ℕ) :
    Tendsto (fun n => Circle.rescale L n * (multiplier r j * Circle.sample L n j))
      atTop (𝓝 (4^(j/r) / 3)) := by
  have t := (scaled_limit L j).const_mul (4^(j/r):ℝ)
  rw [← mul_div_assoc,mul_one] at t
  exact t.congr' (.of_forall fun n => by unfold multiplier; ring)

#print axioms eighth
#print axioms scaled_limit
#print axioms critical
#print axioms cost_limit
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
