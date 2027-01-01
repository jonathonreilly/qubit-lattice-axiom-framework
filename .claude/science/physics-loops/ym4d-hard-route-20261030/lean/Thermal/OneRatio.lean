import Thermal.OneLink

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {R : Box}

theorem kernel_single {β : ℝ} (hb : 0 ≤ β) (e : Edge R) {x y : Slice R}
    (h : ∀ k, k ≠ e → y k = x k) (z : Slice R) :
    Real.exp (-6*β) * transferKernel β R (x,z) ≤ transferKernel β R (y,z) := by
  let a := gaugeAction R
  let w := halfWeight β R
  let k := temporal β R
  change _ * (w x * w z * ∫ g, k (x,a (z,g)) ∂gaugeHaar R) ≤
    w y * w z * ∫ g, k (y,a (z,g)) ∂gaugeHaar R
  rw [← integral_const_mul,← integral_const_mul,← integral_const_mul]
  refine integral_mono (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop)
      (HasCompactSupport.of_compactSpace _)) fun g => ?_
  simp only [w,k,temporal,halfWeight,ContinuousMap.coe_mk,← Real.exp_add,Real.exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_left (spatial_single e h) hb,
    mul_le_mul_of_nonneg_left (temporal_single e h (a (z,g))) hb]

def rotateLink (e : Edge R) (g : SU2) : Slice R := fun k => if k = e then g else 1

theorem rotate_apply (e : Edge R) (g : SU2) (x : Slice R) (k : Edge R) (h : k ≠ e) :
    (rotateLink e g * x) k = x k := by simp [rotateLink,h]

theorem rotate_continuous (e : Edge R) : Continuous (rotateLink e) := by
  apply continuous_pi
  intro k
  by_cases hk : k = e <;> simp only [rotateLink,hk,if_true,if_false] <;> fun_prop

#print axioms kernel_single
#print axioms rotate_apply
#print axioms rotate_continuous
end
end GapChain.Thermal
