import Thermal.Energy

/-! Pay for the sum of squared test increments inside the gauge
integral. The threshold c will be a bound on minus log of the top. -/

namespace GapChain.Thermal
open MeasureTheory Wilson
noncomputable section
variable {R : Box}

theorem kernel_budget {β a x : ℝ} (hb : 0 ≤ β) (ha : 0 ≤ a)
    (c : ℝ) (u v : Slice R)
    (h : ∀ g, x ≤ a * temporalAction (u,gaugeAction R (v,g))) :
    β * x * transferKernel β R (u,v) ≤
      a * (c * transferKernel β R (u,v) + Real.exp (-c)) := by
  let μ := gaugeHaar R
  let w := halfWeight β R u * halfWeight β R v
  let f (g : Gauges R) := temporal β R (u,gaugeAction R (v,g))
  have hi : Integrable f μ :=
    Continuous.integrable_of_hasCompactSupport (by unfold f; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have hw : 0 ≤ w := mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le
  have hl : w ≤ 1 := by
    change Real.exp (-β * spatialAction u / 2) * Real.exp (-β * spatialAction v / 2) ≤ 1
    rw [← Real.exp_add,Real.exp_le_one_iff]
    linarith only [mul_nonneg hb (spatialAction_nonneg u),mul_nonneg hb (spatialAction_nonneg v)]
  have hs : (∫ g, β * x * f g ∂μ) ≤ ∫ g, a * (c * f g + Real.exp (-c)) ∂μ :=
    integral_mono (hi.const_mul _) (((hi.const_mul _).add (integrable_const _)).const_mul _)
      fun g => scalar_budget hb ha (h g)
  rw [integral_const_mul,integral_const_mul,
    integral_add (hi.const_mul _) (integrable_const _),integral_const_mul,
    integral_const,probReal_univ,one_smul] at hs
  change β * x * (w * ∫ g, f g ∂μ) ≤ a * (c * (w * ∫ g, f g ∂μ) + Real.exp (-c))
  linarith only [mul_le_mul_of_nonneg_left hs hw,
    mul_le_mul_of_nonneg_right hl (mul_nonneg ha (Real.exp_pos (-c)).le)]

theorem product_bound (u : C(Slice R, ℝ)) :
    (∫ z, u z.1 * u z.2 ∂(sliceHaar R).prod (sliceHaar R)) ≤ ‖trial u‖^2 := by
  let μ := sliceHaar R
  have hi : Integrable (fun x => u x ^ 2) μ :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have h₁ : Integrable (fun z : Slice R × Slice R => u z.1 ^ 2) (μ.prod μ) :=
    (measurePreserving_fst (μ := μ) (ν := μ)).integrable_comp_of_integrable hi
  have h₂ : Integrable (fun z : Slice R × Slice R => u z.2 ^ 2) (μ.prod μ) :=
    (measurePreserving_snd (μ := μ) (ν := μ)).integrable_comp_of_integrable hi
  have h : (∫ z, 2 * (u z.1 * u z.2) ∂μ.prod μ) ≤
      ∫ z, u z.1 ^ 2 + u z.2 ^ 2 ∂μ.prod μ :=
    integral_mono (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _)) (h₁.add h₂)
      (fun z => by dsimp; linarith only [sq_nonneg (u z.1 - u z.2)])
  rw [integral_const_mul,integral_add h₁ h₂] at h
  have he₁ : (∫ z, u z.1 ^ 2 ∂μ.prod μ) = ∫ x, u x ^ 2 ∂μ := by
    rw [integral_prod _ h₁]
    simp
  have he₂ : (∫ z, u z.2 ^ 2 ∂μ.prod μ) = ∫ x, u x ^ 2 ∂μ := by
    rw [integral_prod_symm _ h₂]
    simp
  rw [trial_norm]
  linarith only [h,he₁,he₂]

#print axioms kernel_budget
#print axioms product_bound
end
end GapChain.Thermal
